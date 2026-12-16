#!/usr/bin/env python3
"""Import and audit a completed compiler configuration experiment.

The external configuration runner may predate the raw-comparison fields in the
local runner.  This tool therefore treats returned status CSVs as immutable
evidence, recomputes the strict raw lane from their objects, and writes a
separate audit namespace.  Original binaries and imported reports are never
modified.
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
from collections import Counter
from pathlib import Path

from psx_raw import compare_object, read_manifest


ROOT = Path(__file__).resolve().parents[1]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = sorted({key for row in rows for key in row}, key=lambda key: (key not in {"configuration_id", "function_key", "module", "address"}, key))
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def strict_raw_exact(status: str) -> bool:
    return status in {"exact", "exact_with_resolved_relocations"}


def diagnostic_raw_exact(status: str) -> bool:
    return status in {"exact", "exact_with_relocations", "exact_with_resolved_relocations", "exact_with_unresolved_relocations"}


def module_class(module: str) -> str:
    return "resident" if module.upper() == "MAIN" else "overlay"


def numeric(row: dict[str, str], key: str, default: float = 0.0) -> float:
    try:
        return float(row.get(key, ""))
    except (TypeError, ValueError):
        return default


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--experiment-dir", type=Path, required=True)
    parser.add_argument("--raw-manifest", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--resolve-symbols", action="store_true")
    args = parser.parse_args()

    experiment_dir = args.experiment_dir.resolve()
    output_dir = (args.output_dir or experiment_dir / "import_audit").resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    raw_manifest = read_manifest(args.raw_manifest.resolve())
    status_paths = sorted(experiment_dir.glob("*/status.csv"))
    if not status_paths:
        raise SystemExit(f"no configuration status CSVs found under {experiment_dir}")

    audit_rows: list[dict[str, object]] = []
    reports: list[dict[str, object]] = []
    raw_dir = output_dir / "raw"
    for status_path in status_paths:
        configuration_id = status_path.parent.name
        rows = read_csv(status_path)
        ready = 0
        raw_compared = 0
        raw_blocked = 0
        config_audit: list[dict[str, object]] = []
        for row in rows:
            output: dict[str, object] = {
                "configuration_id": configuration_id,
                "function_key": row.get("function_key", ""),
                "module": row.get("module", ""),
                "address": row.get("address", ""),
                "module_class": module_class(row.get("module", "")),
                "compile_returncode": row.get("compile_returncode", ""),
                "object_returncode": row.get("object_returncode", ""),
                "canonical_status": row.get("matching_status", "not-run"),
                "sequence_ratio": row.get("sequence_ratio", "0.0000"),
                "target_instruction_count": row.get("target_instruction_count", ""),
                "candidate_instruction_count": row.get("candidate_instruction_count", ""),
                "register_allocation_match": row.get("register_allocation_match", ""),
                "branch_delay_slot_match": row.get("branch_delay_slot_match", ""),
                "stack_frame_match": row.get("stack_frame_match", ""),
                "source_path": row.get("source_path", ""),
                "source_sha256": row.get("source_sha256", ""),
                "object_path": row.get("object_path", ""),
                "target_assembly_path": row.get("target_assembly_path", ""),
            }
            object_path = ROOT / row.get("object_path", "")
            try:
                compile_ready = row.get("compile_returncode") == "0" and row.get("object_returncode") == "0" and object_path.is_file()
                if compile_ready:
                    ready += 1
                    raw = compare_object(
                        raw_manifest,
                        row["module"],
                        row["address"],
                        int(float(row.get("target_instruction_count", "0"))),
                        object_path,
                        args.resolve_symbols,
                    )
                    raw_path = raw_dir / configuration_id / f"{row['function_key'].replace(':', '__')}.json"
                    raw_path.parent.mkdir(parents=True, exist_ok=True)
                    raw_path.write_text(json.dumps(raw, indent=2, sort_keys=True) + "\n", encoding="utf-8")
                    raw_status = str(raw.get("status", "blocked"))
                    raw_compared += 1
                    if raw_status == "blocked":
                        raw_blocked += 1
                    output.update({
                        "raw_status": raw_status,
                        "raw_strict_exact": str(strict_raw_exact(raw_status)).lower(),
                        "raw_diagnostic_exact": str(diagnostic_raw_exact(raw_status)).lower(),
                        "raw_mismatch_count": raw.get("mismatch_count", ""),
                        "raw_relocation_count": raw.get("relocation_count", 0),
                        "raw_resolved_relocation_count": raw.get("resolved_relocation_count", 0),
                        "raw_unresolved_relocation_count": raw.get("unresolved_relocation_count", 0),
                        "raw_details_path": str(raw_path.relative_to(ROOT)),
                    })
                else:
                    output.update({"raw_status": "not-run", "raw_strict_exact": "false", "raw_diagnostic_exact": "false"})
            except (OSError, KeyError, ValueError, TypeError) as error:
                raw_blocked += 1
                output.update({"raw_status": "blocked", "raw_strict_exact": "false", "raw_diagnostic_exact": "false", "raw_reason": str(error)})
            config_audit.append(output)
            audit_rows.append(output)

        def subset(predicate):
            return [row for row in config_audit if predicate(row)]

        ready_rows = subset(lambda row: row["raw_status"] != "not-run")
        resident_rows = subset(lambda row: row["module_class"] == "resident")
        overlay_rows = subset(lambda row: row["module_class"] == "overlay")
        report = {
            "configuration_id": configuration_id,
            "functions": len(rows),
            "compile_ready": ready,
            "raw_compared": raw_compared,
            "raw_blocked": raw_blocked,
            "canonical_exact": sum(row["canonical_status"] == "matching" for row in config_audit),
            "raw_exact": sum(row.get("raw_strict_exact") == "true" for row in config_audit),
            "raw_diagnostic_exact": sum(row.get("raw_diagnostic_exact") == "true" for row in config_audit),
            "raw_nonmatching": sum(row.get("raw_status") == "nonmatching" for row in config_audit),
            "average_sequence_ratio": round(statistics.mean(numeric(row, "sequence_ratio") for row in ready_rows), 6) if ready_rows else 0.0,
            "average_instruction_delta": round(statistics.mean(numeric(row, "candidate_instruction_count") - numeric(row, "target_instruction_count") for row in ready_rows), 6) if ready_rows else 0.0,
            "register_allocation_matches": sum(row.get("register_allocation_match") == "true" for row in config_audit),
            "branch_delay_slot_matches": sum(row.get("branch_delay_slot_match") == "true" for row in config_audit),
            "stack_frame_matches": sum(row.get("stack_frame_match") == "true" for row in config_audit),
            "relocation_rows": sum(numeric(row, "raw_relocation_count") > 0 for row in config_audit),
            "resident_functions": len(resident_rows),
            "resident_canonical_exact": sum(row["canonical_status"] == "matching" for row in resident_rows),
            "resident_raw_exact": sum(row.get("raw_strict_exact") == "true" for row in resident_rows),
            "overlay_functions": len(overlay_rows),
            "overlay_canonical_exact": sum(row["canonical_status"] == "matching" for row in overlay_rows),
            "overlay_raw_exact": sum(row.get("raw_strict_exact") == "true" for row in overlay_rows),
            "source_hashes_present": sum(bool(row.get("source_sha256")) for row in config_audit),
            "status_path": str(status_path.relative_to(ROOT)),
        }
        reports.append(report)

    write_csv(output_dir / "configuration_raw_audit.csv", audit_rows)
    rankings = sorted(reports, key=lambda row: (-int(row["raw_exact"]), -int(row["canonical_exact"]), -float(row["average_sequence_ratio"]), abs(float(row["average_instruction_delta"]))))
    write_csv(output_dir / "configuration_recomputed_rankings.csv", rankings)
    summary = {
        "schema": 1,
        "experiment_dir": str(experiment_dir),
        "raw_manifest": str(args.raw_manifest.resolve()),
        "resolve_symbols": args.resolve_symbols,
        "configuration_count": len(reports),
        "expected_rows": sum(int(row["functions"]) for row in reports),
        "actual_rows": len(audit_rows),
        "all_expected_rows_present": len(audit_rows) == sum(int(row["functions"]) for row in reports),
        "compile_ready_rows": sum(int(row["compile_ready"]) for row in reports),
        "raw_compared_rows": sum(int(row["raw_compared"]) for row in reports),
        "raw_blocked_rows": sum(int(row["raw_blocked"]) for row in reports),
        "canonical_exact_rows": sum(int(row["canonical_exact"]) for row in reports),
        "strict_raw_exact_rows": sum(int(row["raw_exact"]) for row in reports),
        "reports": reports,
        "rankings": str((output_dir / "configuration_recomputed_rankings.csv").relative_to(ROOT)),
        "audit_csv": str((output_dir / "configuration_raw_audit.csv").relative_to(ROOT)),
    }
    (output_dir / "configuration_import_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({key: summary[key] for key in ["configuration_count", "expected_rows", "actual_rows", "compile_ready_rows", "raw_compared_rows", "raw_blocked_rows", "canonical_exact_rows", "strict_raw_exact_rows"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
