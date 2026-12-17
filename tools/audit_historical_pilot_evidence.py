#!/usr/bin/env python3
"""Verify pilot provenance and ledger identity uniqueness independently.

The object audit owns bytes, ELF boundaries, SHA-256 values, and relocations.
This companion audit owns the evidence that those objects came from the queued
assembly-guided source and that promotion is keyed by ``(module,address)``.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MARKER = "Assembly-guided manual reconstruction"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def identity(module: str, address: str) -> tuple[str, str]:
    return module.upper(), address.lower().removeprefix("0x")


def resolve_path(value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else ROOT / path


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=Path, required=True)
    parser.add_argument("--results-dir", type=Path, required=True)
    parser.add_argument("--ledger", type=Path, default=ROOT / "analysis/reconstruction_pipeline/ledger/historical_verified_functions.csv")
    args = parser.parse_args()

    queue = read_csv(args.queue.resolve())
    results = args.results_dir.resolve()
    audit = read_csv(results / "independent_sha_boundary_audit.csv")
    ledger = read_csv(args.ledger.resolve())
    queued_by_key = {row["function_key"]: row for row in queue}
    ledger_ids = [identity(row.get("module", ""), row.get("address", "")) for row in ledger]
    ledger_counts = Counter(ledger_ids)
    queue_ids = [identity(row.get("module", ""), row.get("address", "")) for row in queue]
    queue_counts = Counter(queue_ids)
    profile_summary: dict[str, dict[str, int]] = {}
    for profile_path in sorted((results / "profiles").glob("*/historical_status.csv")):
        profile_rows = read_csv(profile_path)
        profile_id = profile_rows[0].get("profile_id", profile_path.parent.name) if profile_rows else profile_path.parent.name
        profile_summary[profile_id] = {
            "rows": len(profile_rows),
            "canonical_matching": sum(row.get("matching_status") == "matching" for row in profile_rows),
            "canonical_nonmatching": sum(row.get("matching_status") != "matching" for row in profile_rows),
            "raw_exact_reported": sum(row.get("raw_match_status") in {"exact", "exact_with_relocations", "exact_with_resolved_relocations"} for row in profile_rows),
        }

    rows: list[dict[str, object]] = []
    for row in audit:
        queued = queued_by_key.get(row.get("function_key", ""), {})
        source_value = queued.get("matrix_source_path", "")
        source = resolve_path(source_value)
        source_text = source.read_text(encoding="utf-8", errors="replace") if source.is_file() else ""
        source_hash = sha256(source) if source.is_file() else ""
        source_hash_reported = ""
        for profile_path in sorted((results / "profiles").glob("*/historical_status.csv")):
            for historical in read_csv(profile_path):
                if historical.get("function_key") == row.get("function_key"):
                    source_hash_reported = historical.get("source_sha256", "")
                    break
            if source_hash_reported:
                break
        provenance_ok = bool(source.is_file() and MARKER in source_text and source_hash and source_hash == source_hash_reported)
        queue_identity_ok = identity(row.get("module", ""), row.get("address", "")) == identity(queued.get("module", ""), queued.get("address", ""))
        rows.append({
            "function_key": row.get("function_key", ""),
            "profile_id": row.get("profile_id", ""),
            "module": row.get("module", ""),
            "address": row.get("address", ""),
            "source_path": source_value,
            "source_exists": str(source.is_file()).lower(),
            "source_marker": MARKER,
            "source_marker_present": str(MARKER in source_text).lower(),
            "source_sha256_independent": source_hash,
            "source_sha256_reported": source_hash_reported,
            "source_sha256_ok": str(bool(source_hash and source_hash == source_hash_reported)).lower(),
            "queue_identity_ok": str(queue_identity_ok).lower(),
            "provenance_ok": str(provenance_ok).lower(),
            "identity_ledger_count": ledger_counts[identity(row.get("module", ""), row.get("address", ""))],
            "independent_raw_exact": row.get("independent_raw_exact", "false"),
        })

    exact_ids = {identity(row["module"], row["address"]) for row in rows if row["independent_raw_exact"] == "true"}
    reconciliation_path = results / "ledger_reconciliation.json"
    reconciliation = json.loads(reconciliation_path.read_text(encoding="utf-8")) if reconciliation_path.is_file() else {}
    report = {
        "schema": 1,
        "queue": str(args.queue.resolve()),
        "results_dir": str(results),
        "audit_rows": len(rows),
        "queue_rows": len(queue),
        "queue_unique_identities": len(queue_counts),
        "queue_duplicate_identities": {f"{m}:{a}": count for (m, a), count in queue_counts.items() if count > 1},
        "ledger_rows": len(ledger),
        "ledger_unique_identities": len(ledger_counts),
        "ledger_duplicate_identities": {f"{m}:{a}": count for (m, a), count in ledger_counts.items() if count > 1},
        "provenance_ok_rows": sum(row["provenance_ok"] == "true" for row in rows),
        "provenance_failures": sum(row["provenance_ok"] != "true" for row in rows),
        "queue_identity_failures": sum(row["queue_identity_ok"] != "true" for row in rows),
        "independent_raw_exact_rows": sum(row["independent_raw_exact"] == "true" for row in rows),
        "independent_raw_exact_functions": len(exact_ids),
        "independent_raw_exact_profiles": dict(sorted(Counter(row["profile_id"] for row in rows if row["independent_raw_exact"] == "true").items())),
        "profile_summary": profile_summary,
        "aggregate_raw_matching_functions": len(exact_ids),
        "aggregate_vs_profile_discrepancy": "aggregate uses raw_match_status; profile matching_status is the independent canonical-token lane and remains nonmatching for this dispatch representation",
        "strict_unique_ledger_identities_after_promotion": sum(
            row["independent_raw_exact"] == "true" and row["provenance_ok"] == "true" and row["identity_ledger_count"] == 1
            for row in rows
        ),
        "new_ledger_rows_from_reconciliation": reconciliation.get("new_ledger_rows", "not-recorded"),
        "policy": "promotion requires independent raw audit plus queued assembly-guided source provenance; ledger identity is module/address, never profile or variant",
    }
    output_csv = results / "provenance_identity_audit.csv"
    fields = list(rows[0]) if rows else []
    with output_csv.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    (results / "provenance_identity_audit.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["provenance_failures"] == report["queue_identity_failures"] == 0 and not report["queue_duplicate_identities"] and not report["ledger_duplicate_identities"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
