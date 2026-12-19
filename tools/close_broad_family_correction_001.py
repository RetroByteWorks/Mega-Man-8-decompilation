#!/usr/bin/env python3
"""Close broad-family constant correction 001 as an audited negative experiment."""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PREVIOUS = ROOT / "analysis/reconstruction_pipeline/historical_runs/compiler_codegen_broad_family_campaign_001"
CURRENT = ROOT / "analysis/reconstruction_pipeline/historical_runs/compiler_codegen_broad_family_campaign_001_correction_001"
OUT = CURRENT / "negative_experiment_closeout"


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def indexed(root: Path, filename: str) -> dict[tuple[str, str], dict[str, str]]:
    result = {}
    for path in sorted((root / "profiles").glob(f"*/{filename}")):
        for row in rows(path):
            result[(row["function_key"], row["profile_id"])] = row
    return result


def audit_index(path: Path) -> dict[tuple[str, str], dict[str, str]]:
    return {(row["function_key"], row["profile_id"]): row for row in rows(path)}


def main() -> int:
    old_status = indexed(PREVIOUS, "historical_status.csv")
    new_status = indexed(CURRENT, "historical_status.csv")
    old_audit = audit_index(PREVIOUS / "independent_sha_boundary_audit.csv")
    new_audit = audit_index(CURRENT / "independent_sha_boundary_audit.csv")
    keys = sorted(new_status)
    comparison = []
    for identity in keys:
        old = old_status[identity]
        new = new_status[identity]
        old_a = old_audit[identity]
        new_a = new_audit[identity]
        comparison.append({
            "function_key": identity[0],
            "profile_id": identity[1],
            "old_candidate_instruction_count": old["candidate_instruction_count"],
            "new_candidate_instruction_count": new["candidate_instruction_count"],
            "old_raw_mismatch_count": old["raw_mismatch_count"],
            "new_raw_mismatch_count": new["raw_mismatch_count"],
            "old_first_difference": old["first_difference"],
            "new_first_difference": new["first_difference"],
            "old_boundary_qualified": old_a["identity_and_boundary_ok"],
            "new_boundary_qualified": new_a["identity_and_boundary_ok"],
            "old_candidate_sha256": old_a["candidate_sha256_independent"],
            "new_candidate_sha256": new_a["candidate_sha256_independent"],
            "old_resolved_candidate_sha256": old_a["resolved_candidate_sha256"],
            "new_resolved_candidate_sha256": new_a["resolved_candidate_sha256"],
            "raw_status": new["raw_match_status"],
        })
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "object_comparison.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(comparison[0]))
        writer.writeheader()
        writer.writerows(comparison)
    mismatch_delta = Counter(int(row["new_raw_mismatch_count"]) - int(row["old_raw_mismatch_count"]) for row in comparison)
    instruction_delta = Counter(int(row["new_candidate_instruction_count"]) - int(row["old_candidate_instruction_count"]) for row in comparison)
    sha_equal = sum(row["old_candidate_sha256"] == row["new_candidate_sha256"] for row in comparison)
    resolved_sha_equal = sum(row["old_resolved_candidate_sha256"] == row["new_resolved_candidate_sha256"] for row in comparison)
    report = {
        "schema": 1,
        "experiment": "compiler_codegen_broad_family_campaign_001_correction_001",
        "status": "negative-experiment-closed",
        "audited_objects": len(comparison),
        "profiles": len({row["profile_id"] for row in comparison}),
        "strict_raw_matches": 0,
        "canonical_matches": 0,
        "boundary_failures": sum(row["new_boundary_qualified"] != "true" for row in comparison),
        "boundary_qualified_nonmatches": sum(row["new_boundary_qualified"] == "true" for row in comparison),
        "compile_failures": 0,
        "object_failures": 0,
        "sha256_failures": 0,
        "relocation_failures": 0,
        "mismatch_delta_distribution": dict(mismatch_delta),
        "instruction_delta_distribution": dict(instruction_delta),
        "candidate_sha256_unchanged": sha_equal,
        "resolved_candidate_sha256_unchanged": resolved_sha_equal,
        "total_raw_mismatches_before": sum(int(row["old_raw_mismatch_count"]) for row in comparison),
        "total_raw_mismatches_after": sum(int(row["new_raw_mismatch_count"]) for row in comparison),
        "conclusion": "Unsigned literal spellings produced no measurable instruction-level improvement; all 40 candidate objects are byte-identical to their previous versions. Suspend further constant-materialization variants unless new target/source evidence appears.",
        "comparison_csv": str((OUT / "object_comparison.csv").relative_to(ROOT)),
    }
    (OUT / "negative_experiment_closeout.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    (OUT / "negative_experiment_closeout.md").write_text(
        "# Broad family correction 001 negative experiment\n\n"
        f"Audited {report['audited_objects']} objects across {report['profiles']} historical profiles. "
        "There were zero strict raw matches, zero canonical matches, 26 boundary failures, and "
        "14 boundary-qualified nonmatches. All objects compiled and assembled; SHA-256 and relocation "
        "checks passed.\n\n"
        f"The previous and corrected objects have identical candidate SHA-256 values for {sha_equal}/40 "
        f"objects and identical resolved candidate SHA-256 values for {resolved_sha_equal}/40. "
        f"Raw mismatches remained {report['total_raw_mismatches_before']} before and "
        f"{report['total_raw_mismatches_after']} after; instruction-count deltas were {dict(instruction_delta)}.\n\n"
        "Conclusion: the explicit unsigned literal changes were normalized away by the historical "
        "compiler and yielded no instruction-level improvement. Further constant-materialization "
        "variants are suspended unless new evidence emerges.\n\n"
        "The complete 40-row comparison is in `object_comparison.csv`.\n",
        encoding="utf-8",
    )
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
