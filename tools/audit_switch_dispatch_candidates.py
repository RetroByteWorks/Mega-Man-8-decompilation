#!/usr/bin/env python3
"""Audit indexed-dispatch candidates and enforce the reusable correction guard.

This report is metadata-only.  It keeps the original 182-row dispatch
inventory visible, removes the completed pilot by ``(module, virtual address)``
identity, and marks only direct callback tables as eligible for the typed-array
source correction.  State-machine callbacks and address-only/relocation-only
near matches remain deferred.
"""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields: list[str] = []
    for row in rows:
        for field in row:
            if field not in fields:
                fields.append(field)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def identity(row: dict[str, str]) -> tuple[str, str]:
    return row.get("module", "").upper(), row.get("address", "").lower().removeprefix("0x")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", type=Path, required=True)
    parser.add_argument("--pilot-manifest", type=Path, required=True)
    parser.add_argument("--ledger", type=Path, default=ROOT / "analysis/reconstruction_pipeline/ledger/historical_verified_functions.csv")
    parser.add_argument("--selection", type=Path)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    inventory = read_csv(args.inventory.resolve())
    pilot = read_csv(args.pilot_manifest.resolve())
    ledger = read_csv(args.ledger.resolve())
    selection = read_csv(args.selection.resolve()) if args.selection and args.selection.resolve().is_file() else []
    pilot_ids = {identity(row) for row in pilot}
    ledger_ids = {identity(row) for row in ledger}
    selection_ids = {identity(row) for row in selection}

    duplicate_groups: defaultdict[tuple[str, str], list[str]] = defaultdict(list)
    for row in inventory:
        duplicate_groups[identity(row)].append(row.get("function_key", ""))

    audited: list[dict[str, object]] = []
    for row in inventory:
        key = identity(row)
        is_pilot = key in pilot_ids
        category = row.get("mechanism_category", "")
        correction = row.get("source_correction_available") == "true"
        if is_pilot:
            status = "pilot-completed"
            reason = "identity is in compiler_switch_dispatch_pilot_001"
        elif category == "state-machine dispatch":
            status = "deferred-state-machine-dispatch"
            reason = "callback is followed by state/object work; typed void callback correction is insufficient"
        elif not correction:
            status = "deferred-structurally-incompatible"
            reason = row.get("recognition_reason", "mechanical table correction is unavailable")
        elif key in ledger_ids:
            status = "already-historically-verified"
            reason = "identity is already present in the verified ledger"
        elif key in selection_ids:
            status = "selected-next-bounded-batch"
            reason = "direct callback table passed the reusable correction guard"
        else:
            status = "unselected-correction-eligible"
            reason = "eligible but beyond the bounded selection limit"
        audited.append({
            **row,
            "identity_module": key[0],
            "identity_address": key[1],
            "pilot_status": "completed" if is_pilot else "remaining",
            "ledger_status": "verified" if key in ledger_ids else "unverified",
            "identity_duplicate_count": len(duplicate_groups[key]),
            "candidate_recognition_status": status,
            "candidate_recognition_reason": reason,
            "selected_next_batch": str(key in selection_ids).lower(),
        })

    output = args.output_dir.resolve()
    csv_path = output / "remaining_dispatch_analysis.csv"
    write_csv(csv_path, audited)
    remaining = [row for row in audited if row["pilot_status"] == "remaining"]
    remaining_ids = {(str(row["identity_module"]), str(row["identity_address"])) for row in remaining}
    unverified_ids = {
        (str(row["identity_module"]), str(row["identity_address"]))
        for row in remaining
        if row["ledger_status"] == "unverified"
    }
    selected_rows = [row for row in audited if row["selected_next_batch"] == "true"]
    report = {
        "schema": 1,
        "inventory": str(args.inventory.resolve()),
        "pilot_manifest": str(args.pilot_manifest.resolve()),
        "selection": str(args.selection.resolve()) if args.selection else "",
        "total_inventory_rows": len(inventory),
        "total_inventory_unique_identities": len({identity(row) for row in inventory}),
        "pilot_rows": len(pilot),
        "remaining_rows": len(remaining),
        "remaining_unique_identities": len(remaining_ids),
        "remaining_category_counts": dict(sorted(Counter(str(row.get("mechanism_category", "")) for row in remaining).items())),
        "remaining_correction_counts": dict(sorted(Counter(str(row.get("source_correction_available", "")) for row in remaining).items())),
        "remaining_unverified_unique_identities": len(unverified_ids),
        "remaining_unverified_correction_eligible_unique_identities": len({
            (str(row["identity_module"]), str(row["identity_address"]))
            for row in remaining
            if row["ledger_status"] == "unverified" and row.get("source_correction_available") == "true"
        }),
        "selection_rows": len(selected_rows),
        "selection_unique_identities": len({(str(row["identity_module"]), str(row["identity_address"])) for row in selected_rows}),
        "selection_category_counts": dict(sorted(Counter(str(row.get("mechanism_category", "")) for row in selected_rows).items())),
        "recognition_status_counts": dict(sorted(Counter(str(row["candidate_recognition_status"]) for row in remaining).items())),
        "duplicate_identity_groups": {
            f"{module}:{address}": keys
            for (module, address), keys in sorted(duplicate_groups.items())
            if len(keys) > 1
        },
        "pattern_guard": {
            "id": "indexed-function-pointer-table-type",
            "callback_signature": "void (*)(void)",
            "index_width_bits": 8,
            "table_element_width_bytes": 4,
            "required_target_evidence": ["jalr", "lw", "sll index,2"],
            "required_source_evidence": ["scalar volatile unsigned char table", "casted indexed callback expression"],
            "excluded_structures": ["state-machine post-dispatch work", "switch/jump-table jr", "unresolved or address-only correction"],
            "promotion_policy": "historical raw exactness still requires independent module/address, FUNC boundary, SHA-256, and resolved-relocation audit",
        },
        "analysis_csv": str(csv_path),
    }
    (output / "remaining_dispatch_analysis.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
