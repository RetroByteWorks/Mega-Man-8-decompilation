#!/usr/bin/env python3
"""Prepare bounded table-dispatch C variants for iterative pilot 002."""

from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STATUS = ROOT / "analysis" / "reconstruction_pipeline" / "historical_runs" / "subsystem_simple_object_007" / "profiles" / "gcc-2.7.2-psx-o2-g0" / "historical_status.csv"
PILOT_ROOT = ROOT / "reconstruction" / "manual_candidates" / "subsystem_simple_object_008_pilot_002"
MANIFEST = ROOT / "analysis" / "reconstruction_pipeline" / "subsystem_simple_object_008_pilot_002_manifest.csv"
QUEUE = ROOT / "analysis" / "reconstruction_pipeline" / "historical_verification_queue_subsystem_simple_object_008_pilot_002.csv"
PROPAGATION = ROOT / "analysis" / "reconstruction_pipeline" / "subsystem_simple_object_008_pilot_002_family_propagation.json"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def ledger_keys() -> set[tuple[str, str]]:
    rows = read_csv(ROOT / "analysis" / "reconstruction_pipeline" / "ledger" / "historical_verified_functions.csv")
    return {(row["module"], row["address"].lower()) for row in rows}


def transform(text: str) -> tuple[str, int]:
    text = text.replace(
        '#include "mm8_simple_object_007_types.h"',
        '#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"',
    )
    transformed, count = re.subn(
        r"\(\*\(code \*\)\(&(?P<table>PTR_(?:FUN|LAB)_[0-9a-fA-F]+)\)\[(?P<index>[^]]+)\]\)\(\)",
        r"\g<table>[\g<index>]()",
        text,
    )
    return transformed, count


def main() -> None:
    rows = read_csv(STATUS)
    excluded = ledger_keys()
    candidates: list[dict[str, str]] = []
    for row in rows:
        source = ROOT / row["source_path"]
        identity = (row["module"], row["address"].lower())
        if row.get("raw_match_status") == "exact_with_resolved_relocations" or identity in excluded:
            continue
        if int(row.get("raw_mismatch_count", "999")) > 3 or not source.is_file():
            continue
        original = source.read_text(encoding="utf-8", errors="replace")
        if "(*(code *)(&PTR_" not in original:
            continue
        _, changed = transform(original)
        if changed != 1:
            continue
        candidates.append(row)
    candidates.sort(key=lambda row: (int(row["raw_mismatch_count"]), -float(row["sequence_ratio"]), row["function_key"]))
    candidates = candidates[:50]
    if not candidates:
        raise RuntimeError("no evidence-backed table-dispatch candidates found")

    PILOT_ROOT.mkdir(parents=True, exist_ok=True)
    manifest_rows: list[dict[str, str]] = []
    propagation: dict[str, list[str]] = defaultdict(list)
    for row in candidates:
        source = ROOT / row["source_path"]
        original = source.read_text(encoding="utf-8", errors="replace")
        text, changed = transform(original)
        if changed != 1:
            raise RuntimeError(f"unexpected table transform count for {row['function_key']}: {changed}")
        marker = (
            "/* Assembly-guided iterative C matching pilot 002.\n"
            f" * Identity: {row['function_key']}.\n"
            " * Evidence variant: proven table-index scale correction; "
            f"GCC 2.7.2 raw distance {row['raw_mismatch_count']} words.\n"
            " * No assembly instructions; strict raw verification remains required. */\n"
        )
        destination = PILOT_ROOT / f"{row['function_key'].replace(':', '__')}.c"
        destination.write_text(marker + text, encoding="utf-8")
        propagation["table-index-scale"].append(row["function_key"])
        manifest_rows.append({
            "function_key": row["function_key"],
            "module": row["module"],
            "address": row["address"],
            "source": "overlay",
            "matrix_source_path": str(destination.relative_to(ROOT)),
            "matrix_source_type": "assembly-guided-c-variant",
            "family_id": "",
            "source_provenance": "Assembly-guided iterative C matching pilot; original preserved",
            "selection_basis": f"GCC 2.7.2 raw mismatches={row['raw_mismatch_count']}; sequence={row['sequence_ratio']}; proven table-index scale correction",
            "modern_canonical_status": "pending",
            "modern_raw_status": "pending",
            "historical_status": "pending",
        })
    fields = list(manifest_rows[0])
    for path in (MANIFEST, QUEUE):
        with path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(manifest_rows)
    PROPAGATION.write_text(json.dumps({
        "families": propagation,
        "independent_verification_required": True,
        "source_correction": "Replace typed Ghidra function-pointer indexing with direct PTR_FUN/PTR_LAB table indexing.",
    }, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"selected": len(candidates), "manifest": str(MANIFEST), "queue": str(QUEUE), "propagation": str(PROPAGATION)}, indent=2))


if __name__ == "__main__":
    main()
