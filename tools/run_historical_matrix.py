#!/usr/bin/env python3
"""Run the bounded 30-function matrix for every installed historical profile.

The matrix is intentionally limited to the pilot plus the additional
compile-only fixtures selected by ``compiler_matrix.py``.  It never accepts a
top100 manifest and does not alter candidate C status.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import platform
import shutil
import signal
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "reconstruction_pipeline"


def profiles() -> list[dict[str, object]]:
    config = json.loads((ROOT / "config" / "compiler_profiles.json").read_text(encoding="utf-8"))
    return [profile for profile in config["profiles"] if profile.get("role") == "historical-candidate"]


def output_prefix(profile_id: str) -> str:
    suffix = profile_id.removeprefix("gcc-").split("-psx", 1)[0].replace(".", "")
    return f"historical_{suffix}_matrix30"


def configured_compiler(profile: dict[str, object]) -> str:
    compiler = str(profile.get("compiler_path", profile.get("compiler", "")))
    env_name = profile.get("compiler_env")
    if env_name:
        compiler = os.environ.get(str(env_name), compiler)
    candidate = Path(compiler)
    if not candidate.is_absolute():
        rooted = ROOT / candidate
        if rooted.is_file():
            return str(rooted)
    if candidate.is_file():
        return str(candidate)
    return shutil.which(compiler) or compiler


def seccomp_state() -> dict[str, str]:
    state: dict[str, str] = {}
    status_path = Path("/proc/self/status")
    if status_path.is_file():
        for line in status_path.read_text(encoding="utf-8", errors="replace").splitlines():
            key, separator, value = line.partition(":")
            if separator and key in {"NoNewPrivs", "Seccomp", "Seccomp_filters"}:
                state[key] = value.strip()
    return state


def preserved_matrix_artifacts() -> list[dict[str, object]]:
    """Describe existing historical outputs without copying or rewriting them."""
    paths = []
    for profile in profiles():
        prefix = output_prefix(str(profile["id"]))
        paths.extend([
            OUT / f"{prefix}_status.csv",
            OUT / f"{prefix}_family_tests.csv",
            OUT / f"{prefix.removesuffix('_matrix30')}_pilot10_status.csv",
            OUT / f"{prefix.removesuffix('_matrix30')}_pilot10_family_tests.csv",
        ])
    paths.append(OUT / "compiler_matrix_results.csv")
    artifacts = []
    for path in paths:
        if not path.is_file():
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        artifacts.append({
            "path": str(path.relative_to(ROOT)),
            "bytes": path.stat().st_size,
            "sha256": digest,
        })
    return artifacts


def runtime_preflight() -> dict[str, object]:
    """Probe historical binaries before the runner can overwrite prior results."""
    probes = []
    for profile in profiles():
        profile_id = str(profile["id"])
        compiler = configured_compiler(profile)
        probe: dict[str, object] = {"profile_id": profile_id, "compiler": compiler}
        if not Path(compiler).is_file() and shutil.which(compiler) is None:
            probe.update({"status": "unavailable", "returncode": None})
            probes.append(probe)
            continue
        try:
            result = subprocess.run(
                [compiler, "--version"],
                cwd=ROOT,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=5,
            )
            returncode = result.returncode
            probe["returncode"] = returncode
            probe["stdout_first_line"] = result.stdout.splitlines()[0] if result.stdout.splitlines() else ""
            probe["stderr_first_line"] = result.stderr.splitlines()[0] if result.stderr.splitlines() else ""
            if returncode == -signal.SIGSYS:
                probe.update({
                    "status": "sandbox-runtime-blocked",
                    "signal": "SIGSYS",
                    "compat_syscall": 384,
                    "reason": "historical 32-bit compiler was rejected by the host seccomp policy on compat syscall 384",
                })
            elif returncode == 0:
                probe["status"] = "runnable"
            else:
                probe.update({"status": "runtime-failed", "signal": signal.Signals(-returncode).name if returncode < 0 else ""})
        except subprocess.TimeoutExpired:
            probe.update({"status": "runtime-timeout", "returncode": None})
        probes.append(probe)

    blocked = [probe for probe in probes if probe.get("status") == "sandbox-runtime-blocked"]
    report: dict[str, object] = {
        "schema": 1,
        "tool": "run_historical_matrix",
        "status": "sandbox-runtime-blocked" if blocked else "ready",
        "host": {
            "system": platform.system(),
            "release": platform.release(),
            "machine": platform.machine(),
            "python": platform.python_version(),
            "seccomp": seccomp_state(),
        },
        "probes": probes,
        "preserved_artifacts": preserved_matrix_artifacts(),
    }
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skip-manifest", action="store_true", help="use the existing bounded matrix manifest")
    args = parser.parse_args()

    preflight = runtime_preflight()
    runtime_report_path = OUT / "historical_runtime.json"
    runtime_report_path.write_text(json.dumps(preflight, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if preflight["status"] == "sandbox-runtime-blocked":
        print(json.dumps({
            "status": preflight["status"],
            "report": str(runtime_report_path.relative_to(ROOT)),
            "preserved_artifacts": len(preflight["preserved_artifacts"]),
        }, indent=2))
        print("historical matrix not run: all affected status/build outputs were preserved")
        return 2

    if not args.skip_manifest:
        generated = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "compiler_matrix.py")],
            cwd=ROOT,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )
        print(generated.stdout, end="")
        if generated.returncode != 0:
            return generated.returncode

    manifest = OUT / "compiler_matrix_manifest.csv"
    failures = 0
    for profile in profiles():
        profile_id = str(profile["id"])
        prefix = output_prefix(profile_id)
        command = [
            sys.executable,
            str(ROOT / "tools" / "reconstruct_pipeline.py"),
            "--manifest",
            str(manifest),
            "--source-root",
            str(ROOT / "reconstruction" / "candidates"),
            "--profile",
            profile_id,
            "--output-prefix",
            prefix,
            "--compare",
        ]
        print(f"=== {profile_id} ===")
        result = subprocess.run(command, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        print(result.stdout, end="")
        result_path = OUT / f"{prefix}_status.csv"
        compiled = 0
        if result_path.is_file():
            with result_path.open(newline="", encoding="utf-8-sig") as stream:
                rows = list(csv.DictReader(stream))
            compiled = sum(row.get("compile_returncode") == "0" and row.get("object_returncode") == "0" for row in rows)
        if result.returncode != 0 or compiled != 30:
            print(f"matrix compile gate failed for {profile_id}: {compiled}/30 object-ready")
            failures += 1

    report = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "matrix_report.py")],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    print(report.stdout, end="")
    if report.returncode != 0:
        failures += 1
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
