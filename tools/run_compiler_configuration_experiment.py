#!/usr/bin/env python3
"""Run an isolated historical compiler/assembler configuration experiment.

This is a calibration tool, not a reconstruction campaign. It compiles one
small manifest under explicitly named configurations and records canonical,
raw, register, delay-slot, frame, relocation, and similarity evidence.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import copy
import json
import os
import shutil
import sys
import time
from pathlib import Path

from reconstruct_pipeline import ROOT, compile_one, compare_one, read_csv, write_csv
from psx_raw import compare_object


def load_json(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def profile_map(path: Path) -> dict[str, dict[str, object]]:
    data = load_json(path)
    return {str(row["id"]): row for row in data.get("profiles", []) if isinstance(row, dict) and row.get("id")}


def resolve_compiler(profile: dict[str, object]) -> str:
    env_name = str(profile.get("compiler_env", ""))
    configured = os.environ.get(env_name, str(profile.get("compiler_path", profile.get("compiler", ""))) if env_name else str(profile.get("compiler_path", profile.get("compiler", ""))))
    path = Path(configured)
    if not path.is_absolute():
        candidate = ROOT / path
        if candidate.is_file():
            return str(candidate)
    return str(path) if path.is_file() else (shutil.which(configured) or configured)


def make_profile(config: dict[str, object], bases: dict[str, dict[str, object]]) -> tuple[str, dict[str, object], str, list[str]]:
    base_id = str(config["base_profile"])
    if base_id not in bases:
        raise ValueError(f"unknown base profile: {base_id}")
    profile = copy.deepcopy(bases[base_id])
    config_id = str(config["id"])
    profile["id"] = config_id
    if "flags" in config:
        profile["flags"] = [str(flag) for flag in config["flags"]]
    if "assembler_flags" in config:
        profile["assembler_flags"] = [str(flag) for flag in config["assembler_flags"]]
    if "aspsx_version" in config:
        profile["aspsx_version"] = str(config["aspsx_version"])
    if "expand_div" in config:
        profile["expand_div"] = bool(config["expand_div"])
    compiler = resolve_compiler(profile)
    flags = [str(flag) for flag in profile.get("flags", [])]
    return config_id, profile, compiler, flags


def strict_raw_exact(status: str) -> bool:
    """Count only byte-exact rows with no unresolved relocation ambiguity."""
    return status in {"exact", "exact_with_resolved_relocations"}


def any_raw_exact(status: str) -> bool:
    """Retain the broader diagnostic class without using it for promotion."""
    return status in {"exact", "exact_with_relocations", "exact_with_resolved_relocations", "exact_with_unresolved_relocations"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--configs", type=Path, required=True)
    parser.add_argument("--profiles", type=Path, default=ROOT / "config" / "compiler_profiles.json")
    parser.add_argument("--source-root", type=Path, default=ROOT / "reconstruction" / "manual_candidates")
    parser.add_argument("--raw-manifest", type=Path, default=ROOT / "reconstruction" / "build" / "psx_raw_manifest.local.json")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--reuse", action="store_true")
    parser.add_argument("--resolve-symbols", action="store_true")
    args = parser.parse_args()

    manifest = read_csv(args.manifest.resolve())
    config_data = load_json(args.configs.resolve())
    configs = config_data.get("configurations", [])
    bases = profile_map(args.profiles.resolve())
    raw_manifest = load_json(args.raw_manifest.resolve())
    source_root = args.source_root.resolve()
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    workers = max(1, args.workers)
    all_rows: list[dict[str, object]] = []
    config_reports: list[dict[str, object]] = []
    experiment_started = time.perf_counter()

    for config in configs:
        config_id, profile, compiler, flags = make_profile(config, bases)
        config_dir = output_dir / config_id
        build_root = config_dir / "build"
        raw_root = config_dir / "raw"
        config_dir.mkdir(parents=True, exist_ok=True)
        started = time.perf_counter()
        items = [(row, source_root, compiler, flags, build_root, config_id, profile, args.reuse) for row in manifest]
        if workers == 1:
            results = [compile_one(*item) for item in items]
        else:
            with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
                results = list(executor.map(lambda item: compile_one(*item), items))
        compared: list[dict[str, object]] = []
        for result, row in zip(results, manifest):
            result = compare_one(result, row)
            result.update({"configuration_id": config_id, "base_profile": str(config["base_profile"]), "configuration_change": str(config.get("change", "baseline"))})
            object_path = ROOT / str(result.get("object_path", ""))
            if result.get("compile_returncode") == "0" and result.get("object_returncode") == "0" and object_path.is_file():
                raw = compare_object(raw_manifest, row["module"], row["address"], int(result.get("target_instruction_count", 0)), object_path, args.resolve_symbols)
                raw_path = raw_root / (row["function_key"].replace(":", "__") + ".json")
                raw_path.parent.mkdir(parents=True, exist_ok=True)
                raw_path.write_text(json.dumps(raw, indent=2, sort_keys=True) + "\n", encoding="utf-8")
                raw_status = str(raw.get("status", "blocked"))
                result.update({"raw_match_status": raw_status, "raw_strict_exact": str(strict_raw_exact(raw_status)).lower(), "raw_match_with_unresolved_relocations": str(raw_status == "exact_with_unresolved_relocations").lower(), "raw_mismatch_count": raw.get("mismatch_count", ""), "raw_relocation_count": raw.get("relocation_count", 0), "raw_resolved_relocation_count": raw.get("resolved_relocation_count", 0), "raw_unresolved_relocation_count": raw.get("unresolved_relocation_count", 0), "raw_details_path": str(raw_path.relative_to(ROOT))})
            compared.append(result)
        fields = sorted({key for row in compared for key in row}, key=lambda key: (key not in {"configuration_id", "function_key", "module", "address"}, key))
        status_path = config_dir / "status.csv"
        write_csv(status_path, compared, fields)
        all_rows.extend(compared)
        ready = [row for row in compared if str(row.get("compile_returncode")) == "0" and str(row.get("object_returncode")) == "0"]
        resident = [row for row in ready if str(row.get("module", "")).lower() == "main"]
        overlays = [row for row in ready if str(row.get("module", "")).lower() == "overlay"]
        report = {
            "configuration_id": config_id,
            "base_profile": str(config["base_profile"]),
            "change": str(config.get("change", "baseline")),
            "compiler": compiler,
            "compiler_flags": flags,
            "assembler_flags": profile.get("assembler_flags", []),
            "aspsx_version": profile.get("aspsx_version", ""),
            "expand_div": bool(profile.get("expand_div", False)),
            "gp_mode": str(config.get("gp_mode", profile.get("gp_mode", ""))),
            "abi_mode": str(config.get("abi_mode", profile.get("abi_mode", ""))),
            "functions": len(compared),
            "compile_ready": len(ready),
            "canonical_exact": sum(row.get("matching_status") == "matching" for row in ready),
            "raw_exact": sum(strict_raw_exact(str(row.get("raw_match_status", ""))) for row in ready),
            "raw_exact_any": sum(any_raw_exact(str(row.get("raw_match_status", ""))) for row in ready),
            "raw_exact_with_unresolved_relocations": sum(str(row.get("raw_match_status", "")) == "exact_with_unresolved_relocations" for row in ready),
            "resident_functions": len(resident),
            "resident_canonical_exact": sum(row.get("matching_status") == "matching" for row in resident),
            "resident_raw_exact": sum(strict_raw_exact(str(row.get("raw_match_status", ""))) for row in resident),
            "overlay_functions": len(overlays),
            "overlay_canonical_exact": sum(row.get("matching_status") == "matching" for row in overlays),
            "overlay_raw_exact": sum(strict_raw_exact(str(row.get("raw_match_status", ""))) for row in overlays),
            "raw_nonmatching": sum(row.get("raw_match_status") == "nonmatching" for row in ready),
            "average_sequence_ratio": round(sum(float(row.get("sequence_ratio") or 0.0) for row in ready) / len(ready), 6) if ready else 0.0,
            "average_instruction_delta": round(sum(int(row.get("candidate_instruction_count") or 0) - int(row.get("target_instruction_count") or 0) for row in ready) / len(ready), 6) if ready else 0.0,
            "branch_delay_slot_matches": sum(row.get("branch_delay_slot_match") == "true" for row in ready),
            "register_allocation_matches": sum(row.get("register_allocation_match") == "true" for row in ready),
            "stack_frame_matches": sum(row.get("stack_frame_match") == "true" for row in ready),
            "relocation_rows": sum(int(row.get("raw_relocation_count") or 0) > 0 for row in ready),
            "elapsed_seconds": round(time.perf_counter() - started, 6),
            "status_path": str(status_path.relative_to(ROOT)),
        }
        (config_dir / "metrics.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        config_reports.append(report)

    combined_fields = sorted({key for row in all_rows for key in row}, key=lambda key: (key not in {"configuration_id", "function_key", "module", "address"}, key))
    write_csv(output_dir / "configuration_results.csv", all_rows, combined_fields)
    rankings = sorted(config_reports, key=lambda row: (-int(row["raw_exact"]), -int(row["canonical_exact"]), -float(row["average_sequence_ratio"]), abs(float(row["average_instruction_delta"]))))
    ranking_fields = ["configuration_id", "base_profile", "change", "compile_ready", "canonical_exact", "raw_exact", "raw_exact_any", "raw_exact_with_unresolved_relocations", "resident_functions", "resident_canonical_exact", "resident_raw_exact", "overlay_functions", "overlay_canonical_exact", "overlay_raw_exact", "raw_nonmatching", "average_sequence_ratio", "average_instruction_delta", "branch_delay_slot_matches", "register_allocation_matches", "stack_frame_matches", "relocation_rows", "elapsed_seconds"]
    write_csv(output_dir / "configuration_rankings.csv", rankings, ranking_fields)
    summary = {
        "schema": 1,
        "manifest": str(args.manifest.resolve()),
        "configs": str(args.configs.resolve()),
        "functions": len(manifest),
        "configurations": len(config_reports),
        "workers": workers,
        "reuse": args.reuse,
        "resolve_symbols": args.resolve_symbols,
        "elapsed_seconds": round(time.perf_counter() - experiment_started, 6),
        "configuration_reports": config_reports,
        "rankings": str((output_dir / "configuration_rankings.csv").relative_to(ROOT)),
    }
    (output_dir / "experiment_metrics.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"functions": len(manifest), "configurations": len(config_reports), "output": str(output_dir.relative_to(ROOT)), "elapsed_seconds": summary["elapsed_seconds"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
