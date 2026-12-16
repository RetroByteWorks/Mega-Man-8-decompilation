#!/usr/bin/env python3
"""Audit an isolated incremental historical run against raw target metadata."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

from psx_raw import compare_object


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RAW_MANIFEST = ROOT / "reconstruction" / "build" / "psx_raw_manifest.local.json"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def is_raw_exact(status: str) -> bool:
    # Unresolved relocation fields remain visible and are not verification.
    return status in {"exact", "exact_with_relocations", "exact_with_resolved_relocations"}


def token_list(value: str) -> list[str]:
    return [item for item in value.split(" | ") if item]


def compare_classification(row: dict[str, str], raw: dict[str, object]) -> str:
    raw_status = str(raw.get("status", "blocked"))
    if raw_status == "blocked":
        return "raw-blocked"
    target = token_list(row.get("target_tokens", ""))
    candidate = token_list(row.get("candidate_tokens", ""))
    if is_raw_exact(raw_status):
        if row.get("matching_status") == "matching":
            return "exact-canonical-and-raw"
        suffix = candidate[len(target):] if len(candidate) >= len(target) and candidate[:len(target)] == target else []
        if suffix and all(token.split(",", 1)[0] == "nop" for token in suffix):
            return "raw-exact-trailing-nop-boundary"
        if int(raw.get("relocation_count", 0) or 0):
            return "raw-exact-relocation-or-canonical-only"
        return "raw-exact-canonical-only"
    if int(raw.get("relocation_count", 0) or 0):
        return "genuine-instruction-mismatch-with-relocations"
    return "genuine-instruction-mismatch"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results-dir", type=Path, required=True)
    parser.add_argument("--modern-status", type=Path, nargs="+", required=True)
    parser.add_argument("--raw-manifest", type=Path, default=DEFAULT_RAW_MANIFEST)
    parser.add_argument("--resolve-symbols", action="store_true", help="resolve address-suffixed MIPS relocations during the independent raw audit")
    args = parser.parse_args()

    results_dir = args.results_dir.resolve()
    modern_rows = {
        row["function_key"]: row
        for modern_path in args.modern_status
        for row in read_csv(modern_path.resolve())
    }
    summary_rows = read_csv(results_dir / "historical_verification_results.csv")
    profile_paths = sorted((results_dir / "profiles").glob("*/historical_status.csv"))
    raw_manifest = json.loads(args.raw_manifest.resolve().read_text(encoding="utf-8"))
    audit_rows: list[dict[str, object]] = []

    for profile_path in profile_paths:
        profile_rows = read_csv(profile_path)
        profile_id = profile_rows[0].get("profile_id", profile_path.parent.name) if profile_rows else profile_path.parent.name
        for historical in profile_rows:
            key = historical["function_key"]
            modern = modern_rows.get(key, {})
            object_path = ROOT / historical.get("object_path", "")
            if historical.get("compile_returncode") == "0" and historical.get("object_returncode") == "0" and object_path.is_file():
                raw = compare_object(
                    raw_manifest,
                    historical["module"],
                    historical["address"],
                    int(historical.get("target_instruction_count", "0")),
                    object_path,
                    args.resolve_symbols,
                )
            else:
                raw = {"status": "blocked", "reason": "historical object unavailable"}
            historical_raw = str(raw.get("status", "blocked"))
            historical_match = historical.get("matching_status") == "matching"
            modern_raw = modern.get("raw_match_status", "")
            audit_rows.append({
                "function_key": key,
                "module": historical.get("module", ""),
                "address": historical.get("address", ""),
                "profile_id": profile_id,
                "source_path": modern.get("source_path", historical.get("source_path", "")),
                "source_provenance": modern.get("matrix_source_type", ""),
                "modern_canonical_status": modern.get("matching_status", modern.get("modern_matching_status", "")),
                "modern_raw_status": modern_raw,
                "historical_canonical_status": historical.get("matching_status", ""),
                "historical_raw_status": historical_raw,
                "comparison_classification": compare_classification(historical, raw),
                "target_instruction_count": historical.get("target_instruction_count", ""),
                "candidate_instruction_count": historical.get("candidate_instruction_count", ""),
                "candidate_extra_instruction_count": max(0, int(historical.get("candidate_instruction_count", "0") or 0) - int(historical.get("target_instruction_count", "0") or 0)),
                "historical_match_raw_exact": str(historical_match and is_raw_exact(historical_raw)).lower(),
                "modern_raw_exact_historical_nonmatch": str(is_raw_exact(modern_raw) and not historical_match).lower(),
                "historical_first_difference": historical.get("first_difference", ""),
                "raw_mismatch_count": raw.get("mismatch_count", ""),
                "raw_relocation_count": raw.get("relocation_count", ""),
                "raw_unresolved_relocation_count": raw.get("unresolved_relocation_count", ""),
                "raw_target_sha256": raw.get("target_sha256", ""),
                "raw_candidate_sha256": raw.get("candidate_sha256", ""),
                "object_path": str(object_path.relative_to(ROOT)) if object_path.is_relative_to(ROOT) else str(object_path),
            })

    fields = [
        "function_key", "module", "address", "profile_id", "source_path", "source_provenance",
        "modern_canonical_status", "modern_raw_status", "historical_canonical_status", "historical_raw_status",
        "comparison_classification", "target_instruction_count", "candidate_instruction_count", "candidate_extra_instruction_count",
        "historical_match_raw_exact", "modern_raw_exact_historical_nonmatch", "historical_first_difference",
        "raw_mismatch_count", "raw_relocation_count", "raw_unresolved_relocation_count",
        "raw_target_sha256", "raw_candidate_sha256", "object_path",
    ]
    audit_path = results_dir / "historical_raw_audit.csv"
    write_csv(audit_path, audit_rows, fields)

    by_key: dict[str, list[dict[str, object]]] = {}
    for row in audit_rows:
        by_key.setdefault(str(row["function_key"]), []).append(row)
    # The imported queue summary predates the resolved-relocation status and
    # can leave definitive_status at profile-nonmatching even when an
    # independently recomputed raw row is exact.  Raw exactness is the
    # authority for this audit; canonical matching remains a separate field.
    verified_keys = sorted({
        str(row["function_key"])
        for row in audit_rows
        if is_raw_exact(str(row["historical_raw_status"]))
    })
    modern_raw_exact_nonmatches = sorted({
        str(row["function_key"])
        for row in audit_rows
        if row["modern_raw_exact_historical_nonmatch"] == "true"
    })
    verified_raw_statuses = [
        str(row["historical_raw_status"])
        for row in audit_rows
        if row["function_key"] in verified_keys and is_raw_exact(str(row["historical_raw_status"]))
    ]
    classification_counts = Counter(str(row["comparison_classification"]) for row in audit_rows)
    canonical_verified_keys = sorted({
        str(row["function_key"])
        for row in audit_rows
        if row["historical_canonical_status"] == "matching"
    })
    run_metrics_path = results_dir / "run_metrics.json"
    run_metrics = json.loads(run_metrics_path.read_text(encoding="utf-8")) if run_metrics_path.is_file() else {}
    report = {
        "schema": 1,
        "results_dir": str(results_dir),
        "functions": len(summary_rows),
        "profiles": len(profile_paths),
        "profile_rows": len(audit_rows),
        "historically_verified_functions": len(verified_keys),
        "historical_canonical_matching_functions": len(canonical_verified_keys),
        "historical_raw_matching_functions": len(verified_keys),
        "historical_verified_raw_status_counts": dict(Counter(verified_raw_statuses)),
        "comparison_classification_counts": dict(sorted(classification_counts.items())),
        "modern_raw_exact_historical_nonmatch_count": len(modern_raw_exact_nonmatches),
        "modern_raw_exact_historical_nonmatches": modern_raw_exact_nonmatches,
        "all_historical_matches_raw_exact": all(is_raw_exact(status) for status in verified_raw_statuses),
        "raw_policy": "metadata only; target bytes are read from the external manifest and never copied",
        "baseline_elapsed_seconds": run_metrics.get("elapsed_seconds", ""),
        "baseline_functions_per_second": (len(summary_rows) / float(run_metrics["elapsed_seconds"]) if run_metrics.get("elapsed_seconds") else ""),
        "raw_audit_csv": str(audit_path.relative_to(ROOT)) if audit_path.is_relative_to(ROOT) else str(audit_path),
    }
    report_path = results_dir / "historical_raw_audit.json"
    report_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "historically_verified_functions": len(verified_keys),
        "historical_canonical_matching_functions": len(canonical_verified_keys),
        "historical_raw_matching_functions": len(verified_keys),
        "verified_raw_status_counts": dict(Counter(verified_raw_statuses)),
        "modern_raw_exact_historical_nonmatches": modern_raw_exact_nonmatches,
        "baseline_elapsed_seconds": report["baseline_elapsed_seconds"],
        "baseline_functions_per_second": report["baseline_functions_per_second"],
        "output": str(report_path.relative_to(ROOT)) if report_path.is_relative_to(ROOT) else str(report_path),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
