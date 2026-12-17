#!/usr/bin/env python3
"""Preflight the historical compiler, maspsx, assembler, and input staging.

This is a smoke test, not a reconstruction or matching pass. It compiles one
already verified source through each configured historical profile and stops
before a queue can spend a full batch on a systemic tool failure.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import signal
import subprocess
import sys
from pathlib import Path

from reconstruct_pipeline import ROOT, historical_stage_root, stage_historical_source
from run_historical_matrix import configured_compiler, profiles


DEFAULT_SMOKE_SOURCE = (
    ROOT / "reconstruction" / "manual_candidates" / "subsystem_simple_object_002"
    / "main__MAIN__800f7fc4.c"
)


def resolve_tool(value: str) -> str:
    candidate = Path(value).expanduser()
    if candidate.is_file():
        return str(candidate.resolve())
    return shutil.which(value) or value


def profile_selection(spec: str) -> list[dict[str, object]]:
    selected = {item.strip() for item in spec.split(",") if item.strip()}
    available = profiles()
    if not selected:
        return available
    unknown = selected - {str(profile["id"]) for profile in available}
    if unknown:
        raise ValueError("unknown historical profile(s): " + ", ".join(sorted(unknown)))
    return [profile for profile in available if str(profile["id"]) in selected]


def run_logged(command: list[str], cwd: Path, log_path: Path, env: dict[str, str]) -> dict[str, object]:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        result = subprocess.run(
            command, cwd=cwd, env=env, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=15,
        )
    except subprocess.TimeoutExpired as error:
        output = error.stdout or ""
        if isinstance(output, bytes):
            output = output.decode(errors="replace")
        log_path.write_text(output, encoding="utf-8")
        return {
            "command": command,
            "returncode": None,
            "log": str(log_path),
            "output_first_line": output.splitlines()[0] if output.splitlines() else "",
            "failure_class": "tool-timeout",
        }
    log_path.write_text(result.stdout, encoding="utf-8")
    result_report = {
        "command": command,
        "returncode": result.returncode,
        "log": str(log_path),
        "output_first_line": result.stdout.splitlines()[0] if result.stdout.splitlines() else "",
    }
    if result.returncode == -signal.SIGSYS:
        result_report["failure_class"] = "sandbox-runtime-blocked"
    elif result.returncode != 0:
        result_report["failure_class"] = "tool-failed"
    return result_report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--smoke-source", type=Path, default=DEFAULT_SMOKE_SOURCE)
    parser.add_argument("--profiles", default="", help="comma-separated profile IDs; default is all historical profiles")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    source = args.smoke_source.resolve()
    output = args.output.resolve()
    selected = profile_selection(args.profiles)
    output.parent.mkdir(parents=True, exist_ok=True)
    probe_root = output.parent / "toolchain_preflight"
    stage_root = historical_stage_root()
    report: dict[str, object] = {
        "schema": 1,
        "tool": "historical_toolchain_preflight",
        "status": "ready",
        "smoke_source": str(source),
        "stage_root": str(stage_root),
        "relocation_check": {
            "project_root": str(ROOT),
            "project_root_source": str(Path(__file__).resolve()),
            "project_root_exists": ROOT.is_dir(),
            "stage_root_is_external": not stage_root.is_relative_to(ROOT),
        },
        "profiles": [],
    }
    if not source.is_file():
        report["status"] = "failed"
        report["failure"] = f"smoke source unavailable: {source}"
        output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps(report, indent=2, sort_keys=True))
        return 2

    for profile in selected:
        profile_id = str(profile["id"])
        compiler = configured_compiler(profile)
        maspsx_root = Path(str(profile.get("maspsx_path", "")))
        if not maspsx_root.is_absolute():
            maspsx_root = ROOT / maspsx_root
        maspsx = maspsx_root / "maspsx.py"
        assembler = resolve_tool(str(profile.get("assembler_path", "mipsel-linux-gnu-as")))
        profile_report: dict[str, object] = {
            "profile_id": profile_id,
            "compiler": compiler,
            "compiler_exists": Path(compiler).is_file(),
            "maspsx": str(maspsx.resolve()),
            "maspsx_exists": maspsx.is_file(),
            "assembler": assembler,
            "assembler_exists": Path(assembler).is_file() or shutil.which(assembler) is not None,
            "staging_placeholder_free": "<" not in str(stage_root) and ">" not in str(stage_root),
        }
        profile_dir = probe_root / profile_id
        key = "historical_preflight__" + profile_id
        if not profile_report["compiler_exists"] or not profile_report["maspsx_exists"] or not profile_report["assembler_exists"]:
            profile_report["status"] = "failed"
            profile_report["failure_class"] = "toolchain-path-unavailable"
            report["status"] = "failed"
            report["profiles"].append(profile_report)
            continue
        try:
            staged = stage_historical_source(source, key, profile_id)
            profile_report["staged_source"] = str(staged)
        except (OSError, ValueError) as error:
            profile_report["status"] = "failed"
            profile_report["staging_error"] = str(error)
            report["status"] = "failed"
            report["profiles"].append(profile_report)
            continue

        env = os.environ.copy()
        env["PATH"] = str(Path(compiler).resolve().parent) + os.pathsep + env.get("PATH", "")
        asm = profile_dir / (key + ".s")
        obj = profile_dir / (key + ".o")
        compile_result = run_logged(
            [compiler, *[str(flag) for flag in profile.get("flags", ["-O2", "-G0"])], "-S", "-o", str(asm), str(staged)],
            ROOT, profile_dir / "compile.log", env,
        )
        profile_report["compile"] = compile_result
        if compile_result["returncode"] != 0:
            profile_report["status"] = "failed"
            report["status"] = "failed"
            report["profiles"].append(profile_report)
            continue

        processed = profile_dir / (key + ".maspsx.s")
        maspsx_log = profile_dir / "maspsx.log"
        maspsx_command = [sys.executable, str(maspsx), "--aspsx-version", str(profile.get("aspsx_version", "2.86"))]
        if profile.get("expand_div"):
            maspsx_command.append("--expand-div")
        maspsx_command.append(str(asm))
        maspsx_run = subprocess.run(
            maspsx_command, cwd=ROOT, env=env, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )
        processed.write_text(maspsx_run.stdout, encoding="utf-8")
        maspsx_log.write_text(maspsx_run.stderr, encoding="utf-8")
        profile_report["maspsx_run"] = {
            "command": maspsx_command,
            "returncode": maspsx_run.returncode,
            "log": str(maspsx_log),
            "output_first_line": maspsx_run.stdout.splitlines()[0] if maspsx_run.stdout.splitlines() else "",
        }
        if maspsx_run.returncode != 0:
            profile_report["status"] = "failed"
            report["status"] = "failed"
            report["profiles"].append(profile_report)
            continue

        object_result = run_logged(
            [assembler, *[str(flag) for flag in profile.get("assembler_flags", ["-mips1", "-G0"])], "-o", str(obj), str(processed)],
            ROOT, profile_dir / "assembler.log", env,
        )
        profile_report["assembler_run"] = object_result
        profile_report["status"] = "ready" if object_result["returncode"] == 0 else "failed"
        if object_result["returncode"] != 0:
            report["status"] = "failed"
        report["profiles"].append(profile_report)

    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["status"] == "ready" else 2


if __name__ == "__main__":
    raise SystemExit(main())
