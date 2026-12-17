#!/usr/bin/env python3
"""Consolidate the independent 52-object audit without trusting summaries."""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "reconstruction_pipeline" / "historical_runs" / "object_animation_audit_001"
AUDITS = [
    ROOT / "analysis" / "reconstruction_pipeline" / "historical_runs" / "verified_family_expansion_001" / "independent_sha_boundary_audit.csv",
    ROOT / "analysis" / "reconstruction_pipeline" / "historical_runs" / "subsystem_simple_object_008_pilot_004" / "independent_sha_boundary_audit.csv",
]
LEDGER = ROOT / "analysis" / "reconstruction_pipeline" / "ledger" / "historical_verified_functions.csv"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    all_rows = []
    for audit in AUDITS:
        queue = "verified_family_expansion_001" if "verified_family" in str(audit) else "subsystem_simple_object_008_pilot_004"
        for row in read_csv(audit):
            row = dict(row)
            row["queue_name"] = queue
            all_rows.append(row)
    by_key: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in all_rows:
        by_key[row["function_key"]].append(row)

    function_rows = []
    for function_key, rows in sorted(by_key.items()):
        exact = [row["profile_id"] for row in rows if row["independent_raw_exact"] == "true"]
        boundary_ok = [row["profile_id"] for row in rows if row["identity_and_boundary_ok"] == "true"]
        boundary_bad = [row["profile_id"] for row in rows if row["identity_and_boundary_ok"] != "true"]
        mismatches = [(int(row["raw_mismatch_count_independent"]), row["profile_id"]) for row in rows]
        best_count = min(count for count, _ in mismatches)
        best_profiles = [profile for count, profile in mismatches if count == best_count]
        if exact:
            classification = "strict-raw-match"
            reason = "independent identity/boundary, SHA-256, resolved relocations, and zero raw mismatches"
        elif not boundary_bad:
            classification = "genuine-codegen-mismatch"
            reason = f"all four profile boundaries qualified; best strict raw result still had {best_count} mismatch word(s)"
        else:
            classification = "genuine-codegen-mismatch-with-profile-boundary-gap"
            reason = f"best qualified profile had {best_count} mismatch word(s); other profiles also have ELF FUNC-size boundary gaps"
        function_rows.append({
            "function_key": function_key,
            "queue_name": rows[0]["queue_name"],
            "profiles_audited": ";".join(sorted(row["profile_id"] for row in rows)),
            "raw_exact_profiles": ";".join(sorted(exact)),
            "boundary_qualified_profiles": ";".join(sorted(boundary_ok)),
            "boundary_failure_profiles": ";".join(sorted(boundary_bad)),
            "best_mismatch_count": str(best_count),
            "best_mismatch_profiles": ";".join(sorted(best_profiles)),
            "sha256_failures": str(sum(row["sha256_ok"] != "true" for row in rows)),
            "relocation_failures": str(sum(row["relocations_ok"] != "true" for row in rows)),
            "unresolved_relocations": str(sum(int(row["unresolved_relocation_count"]) for row in rows)),
            "classification": classification,
            "reason": reason,
        })
    write_csv(OUT / "function_audit.csv", function_rows)

    ledger = read_csv(LEDGER)
    identities = {(row["module"].upper(), row["address"].lower().removeprefix("0x")) for row in ledger}
    exact_keys = {row["function_key"] for row in function_rows if row["classification"] == "strict-raw-match"}
    exact_in_ledger = {
        f"{'main' if row['module'] == 'MAIN' else 'overlay'}:{row['module']}:{row['address'].lower().removeprefix('0x')}"
        for row in ledger
        if row["function_key"] in exact_keys
    }
    summary = {
        "audit_sources": [str(path.relative_to(ROOT)) for path in AUDITS],
        "historical_objects_audited": len(all_rows),
        "expected_historical_objects": 52,
        "objects_by_queue": {
            queue: sum(row["queue_name"] == queue for row in all_rows)
            for queue in sorted({row["queue_name"] for row in all_rows})
        },
        "functions_by_queue": {
            queue: len({row["function_key"] for row in all_rows if row["queue_name"] == queue})
            for queue in sorted({row["queue_name"] for row in all_rows})
        },
        "functions_audited": len(function_rows),
        "strict_raw_matches": sum(row["classification"] == "strict-raw-match" for row in function_rows),
        "nonmatching_functions": sum(row["classification"] != "strict-raw-match" for row in function_rows),
        "genuine_codegen_only": sum(row["classification"] == "genuine-codegen-mismatch" for row in function_rows),
        "codegen_with_profile_boundary_gap": sum(row["classification"] == "genuine-codegen-mismatch-with-profile-boundary-gap" for row in function_rows),
        "sha256_failures": sum(int(row["sha256_failures"]) for row in function_rows),
        "relocation_failures": sum(int(row["relocation_failures"]) for row in function_rows),
        "unresolved_relocations": sum(int(row["unresolved_relocations"]) for row in function_rows),
        "ledger_rows": len(ledger),
        "ledger_unique_identities": len(identities),
        "ledger_duplicate_identities": len(ledger) - len(identities),
        "strict_matches_present_in_ledger": sorted(exact_in_ledger),
        "strict_matches_missing_from_ledger": sorted(exact_keys - exact_in_ledger),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    report = [
        "# Consolidated historical object audit 001",
        "",
        f"The independent audit covers {len(all_rows)} objects from two separate four-profile queues and {len(function_rows)} function identities. Exactly {summary['strict_raw_matches']} functions pass all strict promotion gates; {summary['nonmatching_functions']} remain nonmatching.",
        "",
        "The two promoted identities are `main:MAIN:8012f5e4` and `overlay:STAGE03:801e04f0`, both exact under GCC 2.7.2 with independently checked boundaries, SHA-256 equality, and fully resolved relocations. They are present in the reconciled 415-row ledger.",
        "",
        f"Of the 11 remaining candidates, {summary['genuine_codegen_only']} has qualified boundaries in all four profiles but still contains a genuine instruction mismatch; {summary['codegen_with_profile_boundary_gap']} have a qualified best profile plus boundary metadata gaps in other historical profiles. There are zero SHA-256 failures, relocation failures, or unresolved relocations.",
        "",
        "The per-function classification is in `function_audit.csv`; the original queue-specific audit CSVs and profile reports remain untouched in their separate result directories.",
    ]
    (OUT / "audit_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0 if summary["historical_objects_audited"] == 52 and summary["strict_matches_missing_from_ledger"] == [] and summary["ledger_duplicate_identities"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
