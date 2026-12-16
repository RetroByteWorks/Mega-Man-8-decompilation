#!/usr/bin/env python3
"""Recompute strict raw verification for every retained historical object.

This audit scans completed historical status reports, deduplicates repeated
references to the same compiled artifact, and recomputes raw words from the
external metadata-only manifest. Canonical status and historical summary CSVs
are never used as proof of a raw match. Unresolved relocations are excluded
from verification.
"""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

from psx_raw import compare_object, read_manifest


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "reconstruction_pipeline"
RAW_EXACT_STATUSES = {"exact", "exact_with_relocations", "exact_with_resolved_relocations"}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def status_paths() -> list[Path]:
    paths = set(OUT.glob("*historical*status.csv"))
    paths.update(OUT.glob("historical_runs/**/historical_status.csv"))
    paths.update(OUT.glob("historical_runs/**/status.csv"))
    return sorted(path for path in paths if path.is_file())


def object_path(value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else ROOT / path


def main() -> int:
    raw_manifest_path = ROOT / "reconstruction" / "build" / "psx_raw_manifest.local.json"
    raw_manifest = read_manifest(raw_manifest_path)
    reports = status_paths()
    unique: dict[tuple[str, str, str], dict[str, object]] = {}
    duplicate_references = 0

    for report_path in reports:
        for row in read_csv(report_path):
            function_key = row.get("function_key", "")
            profile_id = row.get("profile_id", "")
            object_name = row.get("object_path", "")
            if not function_key or not profile_id or not object_name:
                continue
            key = (function_key, profile_id, object_name)
            if key in unique:
                duplicate_references += 1
                unique[key]["report_paths"] = sorted(set(unique[key]["report_paths"]) | {str(report_path.relative_to(ROOT))})
                continue
            unique[key] = {
                "function_key": function_key,
                "module": row.get("module", ""),
                "address": row.get("address", ""),
                "profile_id": profile_id,
                "object_path": object_name,
                "target_instruction_count": row.get("target_instruction_count", ""),
                "compile_returncode": row.get("compile_returncode", ""),
                "object_returncode": row.get("object_returncode", ""),
                "canonical_status_reported": row.get("matching_status", ""),
                "source_path": row.get("source_path", ""),
                "report_paths": [str(report_path.relative_to(ROOT))],
            }

    audit_rows: list[dict[str, object]] = []
    for item in unique.values():
        full_object = object_path(str(item["object_path"]))
        available = item["compile_returncode"] == "0" and item["object_returncode"] == "0" and full_object.is_file()
        if available:
            try:
                raw = compare_object(
                    raw_manifest,
                    str(item["module"]),
                    str(item["address"]),
                    int(float(str(item["target_instruction_count"]))),
                    full_object,
                    True,
                )
            except (OSError, KeyError, TypeError, ValueError) as error:
                raw = {"status": "blocked", "reason": str(error)}
        else:
            raw = {"status": "blocked", "reason": "compiled object unavailable"}
        raw_status = str(raw.get("status", "blocked"))
        unresolved = int(raw.get("unresolved_relocation_count", 0) or 0)
        strict_exact = raw_status in RAW_EXACT_STATUSES and unresolved == 0
        audit_rows.append({
            "function_key": item["function_key"],
            "module": item["module"],
            "address": item["address"],
            "profile_id": item["profile_id"],
            "object_path": item["object_path"],
            "source_path": item["source_path"],
            "report_paths": ";".join(item["report_paths"]),
            "canonical_status_reported": item["canonical_status_reported"],
            "compile_returncode": item["compile_returncode"],
            "object_returncode": item["object_returncode"],
            "object_available": str(available).lower(),
            "raw_match_status": raw_status,
            "raw_strict_exact": str(strict_exact).lower(),
            "raw_mismatch_count": raw.get("mismatch_count", ""),
            "raw_relocation_count": raw.get("relocation_count", ""),
            "raw_unresolved_relocation_count": unresolved,
            "raw_reason": raw.get("reason", ""),
        })

    verified_by_function: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in audit_rows:
        if row["raw_strict_exact"] == "true":
            verified_by_function[str(row["function_key"])].append(row)

    ledger_rows = []
    for function_key in sorted(verified_by_function):
        evidence = verified_by_function[function_key]
        first = evidence[0]
        ledger_rows.append({
            "function_key": function_key,
            "module": first["module"],
            "address": first["address"],
            "historical_status": "historically-verified-candidate",
            "verification_artifacts": len(evidence),
            "profiles": ";".join(sorted({str(row["profile_id"]) for row in evidence})),
            "raw_statuses": ";".join(sorted({str(row["raw_match_status"]) for row in evidence})),
            "source_paths": ";".join(sorted({str(row["source_path"]) for row in evidence})),
            "next_action": "preserve strict raw anchor; canonical status remains separate",
        })

    audit_path = OUT / "historical_all_objects_raw_audit.csv"
    write_csv(audit_path, audit_rows, [
        "function_key", "module", "address", "profile_id", "object_path", "source_path", "report_paths",
        "canonical_status_reported", "compile_returncode", "object_returncode", "object_available",
        "raw_match_status", "raw_strict_exact", "raw_mismatch_count", "raw_relocation_count",
        "raw_unresolved_relocation_count", "raw_reason",
    ])
    ledger_path = OUT / "ledger" / "historical_verified_functions.csv"
    write_csv(ledger_path, ledger_rows, [
        "function_key", "module", "address", "historical_status", "verification_artifacts",
        "profiles", "raw_statuses", "source_paths", "next_action",
    ])

    report = {
        "schema": 1,
        "status_reports": len(reports),
        "unique_status_artifacts": len(unique),
        "duplicate_status_references": duplicate_references,
        "object_available_artifacts": sum(row["object_available"] == "true" for row in audit_rows),
        "raw_compared_artifacts": sum(row["raw_match_status"] != "blocked" for row in audit_rows),
        "raw_blocked_artifacts": sum(row["raw_match_status"] == "blocked" for row in audit_rows),
        "raw_status_counts": dict(sorted(Counter(str(row["raw_match_status"]) for row in audit_rows).items())),
        "strict_raw_exact_artifacts": sum(row["raw_strict_exact"] == "true" for row in audit_rows),
        "unique_verified_functions": len(verified_by_function),
        "verified_function_keys": sorted(verified_by_function),
        "unresolved_relocations_accepted": 0,
        "raw_policy": "strict raw words; only exact statuses with zero unresolved relocations count; target bytes remain external",
        "audit_csv": str(audit_path.relative_to(ROOT)),
        "reconciled_ledger": str(ledger_path.relative_to(ROOT)),
    }
    report_path = OUT / "historical_all_objects_raw_audit.json"
    report_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({key: report[key] for key in ["status_reports", "unique_status_artifacts", "duplicate_status_references", "object_available_artifacts", "raw_compared_artifacts", "raw_blocked_artifacts", "strict_raw_exact_artifacts", "unique_verified_functions", "unresolved_relocations_accepted"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
