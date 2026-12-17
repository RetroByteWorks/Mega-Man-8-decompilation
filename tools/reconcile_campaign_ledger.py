#!/usr/bin/env python3
"""Promote only independently audited strict raw matches from one queue.

Existing ledger rows are preserved byte-for-byte in content and no duplicate
module/address identity is added. The audit CSV, not the aggregate historical
summary, is the source of promotion evidence.
"""

from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "analysis" / "reconstruction_pipeline" / "ledger" / "historical_verified_functions.csv"
EXACT = {"exact", "exact_with_relocations", "exact_with_resolved_relocations"}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, str]], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def identity(row: dict[str, str]) -> tuple[str, str]:
    return row.get("module", "").upper(), row.get("address", "").lower().removeprefix("0x")


def base_function_key(function_key: str) -> str:
    """Map generated queue identities back to the resident function identity.

    Diagnosis and variant queues deliberately suffix the identity so their
    objects remain independently auditable.  The verified ledger is keyed by
    module/address, however, and must never acquire one row per generated
    variant or compiler profile.
    """
    return function_key.split(":variant:", 1)[0]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results-dir", type=Path, required=True)
    parser.add_argument("--audit", type=Path)
    parser.add_argument("--queue", type=Path)
    args = parser.parse_args()
    results_dir = args.results_dir.resolve()
    audit_path = (args.audit or results_dir / "independent_sha_boundary_audit.csv").resolve()
    audit = read_csv(audit_path)
    audit_report_path = results_dir / "independent_sha_boundary_audit.json"
    audit_report = json.loads(audit_report_path.read_text(encoding="utf-8")) if audit_report_path.is_file() else {}
    queue_path = (args.queue or Path(str(audit_report.get("queue", "")))).resolve()
    queue_rows = read_csv(queue_path) if queue_path.is_file() else []
    queue_sources = {
        row["function_key"]: row.get("matrix_source_path", "")
        for row in queue_rows
    }
    existing = read_csv(LEDGER)
    existing_ids = {identity(row) for row in existing}

    by_key: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in audit:
        by_key[row["function_key"]].append(row)

    strict_rows = [
        row for row in audit
        if row.get("independent_raw_exact") == "true"
        and row.get("identity_and_boundary_ok") == "true"
        and row.get("sha256_ok") == "true"
        and row.get("resolved_sha256_equal") == "true"
        and row.get("relocations_ok") == "true"
        and row.get("raw_status_reported") in EXACT
        and row.get("unresolved_relocation_count") == "0"
        and row.get("target_sha256_independent")
        and row.get("candidate_sha256_independent")
    ]
    strict_keys = sorted({row["function_key"] for row in strict_rows})
    additions: list[dict[str, str]] = []
    duplicate_existing: list[str] = []
    duplicate_audit: list[str] = []
    for function_key in strict_keys:
        evidence = [row for row in strict_rows if row["function_key"] == function_key]
        evidence_ids = {identity(row) for row in evidence}
        if len(evidence_ids) != 1:
            duplicate_audit.append(function_key)
            continue
        first = evidence[0]
        key = identity(first)
        if key in existing_ids:
            duplicate_existing.append(function_key)
            continue
        additions.append({
            "function_key": base_function_key(function_key),
            "module": first["module"],
            "address": first["address"],
            "historical_status": "historically-verified-candidate",
            "verification_artifacts": str(len(evidence)),
            "profiles": ";".join(sorted({row["profile_id"] for row in evidence})),
            "raw_statuses": ";".join(sorted({row["raw_status_reported"] for row in evidence})),
            "source_paths": queue_sources.get(function_key, ""),
            "next_action": "preserve strict raw anchor; canonical status remains separate",
        })
        existing_ids.add(key)

    fields = list(existing[0]) if existing else [
        "function_key", "module", "address", "historical_status", "verification_artifacts",
        "profiles", "raw_statuses", "source_paths", "next_action",
    ]
    write_csv(LEDGER, existing + additions, fields)
    deferred = sorted(set(by_key) - set(strict_keys))
    report = {
        "schema": 1,
        "results_dir": str(results_dir),
        "audit": str(audit_path),
        "audit_rows": len(audit),
        "strict_audited_rows": len(strict_rows),
        "strict_function_count": len(strict_keys),
        "new_ledger_rows": len(additions),
        "duplicate_existing_rows": sorted(duplicate_existing),
        "duplicate_audit_identities": sorted(duplicate_audit),
        "deferred_nonmatching_function_keys": deferred,
        "ledger_rows_after": len(existing) + len(additions),
        "strict_policy": "identity/boundary, independent SHA-256, supported resolved relocations, and zero unresolved relocations required",
    }
    output = results_dir / "ledger_reconciliation.json"
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
