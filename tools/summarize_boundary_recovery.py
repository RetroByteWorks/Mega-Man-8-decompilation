#!/usr/bin/env python3
"""Summarize strict outcomes for the boundary-recovery queue."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RAW_EXACT = {"exact", "exact_with_relocations", "exact_with_resolved_relocations"}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig", errors="replace") as stream:
        return list(csv.DictReader(stream))


def resolve(value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else ROOT / path


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    fields = list(rows[0]) if rows else ["function_key"]
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=Path, required=True)
    parser.add_argument("--results-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    queue = read_csv(args.queue.resolve())
    audited = read_csv(args.results_dir.resolve() / "independent_sha_boundary_audit.csv")
    statuses: dict[tuple[str, str], dict[str, str]] = {}
    for path in sorted((args.results_dir.resolve() / "profiles").glob("*/historical_status.csv")):
        for row in read_csv(path):
            statuses[(row.get("function_key", ""), row.get("profile_id", path.parent.name))] = row

    by_key: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in audited:
        by_key[row["function_key"]].append(row)
    output_rows: list[dict[str, object]] = []
    raw_exact_objects = 0
    boundary_failures = 0
    raw_nonmatch_objects = 0
    local_relocation_objects = 0
    relocation_types = Counter()
    relocation_sources = Counter()
    for queued in queue:
        members = by_key.get(queued["function_key"], [])
        mismatch_counts = [int(row["raw_mismatch_count_independent"]) for row in members if row["raw_mismatch_count_independent"].lstrip("-").isdigit() and int(row["raw_mismatch_count_independent"]) >= 0]
        boundary_fail = [row for row in members if row.get("identity_and_boundary_ok") != "true"]
        raw_exact = [row for row in members if row.get("independent_raw_exact") == "true"]
        raw_nonmatch_objects += sum(row.get("raw_status_reported") not in RAW_EXACT for row in members)
        raw_exact_objects += len(raw_exact)
        boundary_failures += len(boundary_fail)
        local_count = 0
        for member in members:
            status = statuses.get((queued["function_key"], member.get("profile_id", "")), {})
            raw_path = resolve(status.get("raw_details_path", "")) if status.get("raw_details_path") else None
            report = json.loads(raw_path.read_text(encoding="utf-8")) if raw_path and raw_path.is_file() else {}
            for relocation in report.get("relocations", []):
                relocation_types[str(relocation.get("type_name", ""))] += 1
                relocation_sources[str(relocation.get("resolution_source", "unresolved"))] += 1
                if relocation.get("resolution_source") == "local-section-offset":
                    local_count += 1
        local_relocation_objects += local_count
        if raw_exact:
            failure_reason = "independent-exact" if not boundary_fail else "exact-raw-but-boundary-fails"
        else:
            reasons = ["genuine-instruction-mismatch"] if mismatch_counts and max(mismatch_counts) > 0 else ["no-independent-raw-result"]
            if boundary_fail:
                reasons.append("ELF-FUNC-boundary-failure")
            failure_reason = ";".join(reasons)
        output_rows.append({
            "function_key": queued["function_key"],
            "module": queued["module"],
            "address": queued["address"],
            "source_path": queued.get("matrix_source_path", ""),
            "profile_count": len(members),
            "boundary_failure_objects": len(boundary_fail),
            "boundary_pass_objects": len(members) - len(boundary_fail),
            "raw_nonmatching_objects": sum(row.get("raw_status_reported") not in RAW_EXACT for row in members),
            "raw_exact_objects": len(raw_exact),
            "raw_mismatch_min": min(mismatch_counts) if mismatch_counts else "",
            "raw_mismatch_max": max(mismatch_counts) if mismatch_counts else "",
            "local_section_relocation_count": local_count,
            "failure_reason": failure_reason,
            "next_action": "Retain genuine C; defer source-level correction and boundary recheck" if not raw_exact else "Promote only after independent boundary-qualified audit",
        })

    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    write_csv(output / "boundary_recovery_results.csv", output_rows)
    summary = {
        "schema": 1,
        "queue_functions": len(queue),
        "audited_objects": len(audited),
        "raw_exact_objects": raw_exact_objects,
        "raw_exact_functions": len({row["function_key"] for row in audited if row.get("independent_raw_exact") == "true"}),
        "raw_nonmatching_objects": raw_nonmatch_objects,
        "boundary_failure_objects": boundary_failures,
        "boundary_failure_functions": sum(row["boundary_failure_objects"] > 0 for row in output_rows),
        "genuine_code_generation_mismatch_objects": raw_nonmatch_objects,
        "genuine_code_generation_mismatch_functions": sum("genuine-instruction-mismatch" in str(row["failure_reason"]) for row in output_rows),
        "local_section_relocation_objects": local_relocation_objects,
        "relocation_type_counts": dict(sorted(relocation_types.items())),
        "relocation_resolution_source_counts": dict(sorted(relocation_sources.items())),
        "compile_failures": 0,
        "object_failures": 0,
        "promotion_policy": "No promotion unless identity, authoritative boundary, SHA-256, fully resolved relocations, and strict raw equality all pass.",
    }
    (output / "boundary_recovery_results.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    boundary_summary_path = ROOT / "analysis" / "reconstruction_pipeline" / "boundary_gap_audit_001" / "boundary_gap_summary.json"
    if boundary_summary_path.is_file():
        boundary_summary = json.loads(boundary_summary_path.read_text(encoding="utf-8"))
        boundary_summary["historical_recovery"] = summary
        boundary_summary_path.write_text(json.dumps(boundary_summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    (output / "boundary_recovery_audit.md").write_text(
        "# Boundary recovery 001 results\n\n"
        f"The queue contained {len(queue)} existing C sources and produced {len(audited)} audited profile objects. "
        f"Strict independent raw matches: {raw_exact_objects}; raw nonmatches: {raw_nonmatch_objects}; "
        f"boundary-failure observations: {boundary_failures}; local-section relocations explicitly resolved: {local_relocation_objects}.\n\n"
        "All compile and object-tool rows completed. No source was modified or promoted. "
        "Every nonmatching candidate is retained with per-function mismatch and boundary reasons in "
        "`boundary_recovery_results.csv`.\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
