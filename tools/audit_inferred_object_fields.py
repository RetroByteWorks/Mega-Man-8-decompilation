#!/usr/bin/env python3
"""Audit inferred object fields against independent cross-references."""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELD_DB = ROOT / "analysis/object_animation_subsystem_001/object_animation_field_access.csv"
RELATED = ROOT / "analysis/object_animation_subsystem_001/related_function_field_access.csv"
OUT = ROOT / "analysis/object_animation_subsystem_001/inferred_field_audit.csv"

PROMOTIONS = {
    "0x1c": ("promote-confirmed", "main:MAIN:80104c58;overlay:DEMO:801d8fd8", "verified movement helper adds this word to x velocity; role and width agree across independent callers"),
    "0x20": ("promote-confirmed", "main:MAIN:80104c58;main:MAIN:80104ccc;overlay:STAGE03:801db024;overlay:STAGE0B:801db5e0", "four verified movement helpers subtract this word from y velocity; role and width agree across independent callers"),
}


def read(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def main() -> int:
    # Include the two fields promoted by this audit so the report records the
    # full original 18-field review rather than silently dropping them after
    # the shared database is regenerated.
    fields = [row for row in read(FIELD_DB) if row["evidence_status"] == "inferred" or row["offset"] in PROMOTIONS]
    related = read(RELATED)
    rows = []
    for field in fields:
        offset = field["offset"]
        hits = [
            row for row in related
            if any(int(access.split(":", 1)[0], 16) == int(offset, 16) for access in row.get("field_accesses", "").split(";") if access)
        ]
        subsystems = Counter(row.get("subsystem", "") for row in hits)
        modules = sorted({row.get("module", "") for row in hits})
        verified = sorted(row["function_key"] for row in hits if row.get("verified_ledger") == "true")
        nonmatching = sorted(row["function_key"] for row in hits if row.get("verified_ledger") != "true")
        recommendation, anchors, basis = PROMOTIONS.get(
            offset,
            ("retain-inferred", ";".join(verified[:8]), "cross-references establish repeated access but not a universal semantic or pool-independent contract"),
        )
        rows.append({
            "offset": offset,
            "field": field["provisional_field"],
            "declared_width_bytes": field["width_bytes"],
            "accessing_functions": str(len(hits)),
            "verified_anchor_count": str(len(verified)),
            "verified_anchor_keys": ";".join(verified),
            "nonmatching_function_count": str(len(nonmatching)),
            "distinct_modules": str(len(modules)),
            "modules": ";".join(modules),
            "distinct_subsystem_labels": str(len(subsystems)),
            "subsystem_labels": ";".join(f"{name}:{count}" for name, count in subsystems.most_common()),
            "observed_widths": field["observed_widths"],
            "recommendation": recommendation,
            "independent_evidence": anchors,
            "basis": basis,
        })
    rows.sort(key=lambda row: (row["recommendation"] != "promote-confirmed", row["offset"]))
    with OUT.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    summary = {
        "inferred_fields_audited": len(rows),
        "promoted_to_confirmed": [row["offset"] for row in rows if row["recommendation"] == "promote-confirmed"],
        "retained_inferred": [row["offset"] for row in rows if row["recommendation"] == "retain-inferred"],
        "independent_cross_reference_policy": "verified anchors and cross-module/cross-subsystem recurrence required; repeated access alone does not promote a universal field meaning",
    }
    (OUT.with_suffix(".json")).write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
