#!/usr/bin/env python3
"""Build a bounded reconstruction queue from verified family anchors.

This report intentionally combines generated family metadata with a small,
auditable selection table.  It does not infer a match from family membership:
each selected row still requires independent boundary, raw-byte, SHA-256, and
relocation verification downstream.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIPELINE = ROOT / "analysis" / "reconstruction_pipeline"
COMPARISON = ROOT / "analysis" / "overlay_comparison"
OUT = PIPELINE / "verified_family_expansion_001"

FIELDS = [
    "function_key", "module", "address", "source", "matrix_source_path",
    "matrix_source_type", "family_id", "source_provenance", "selection_basis",
    "modern_canonical_status", "modern_raw_status", "historical_status",
]

# These are the only members that passed the current evidence gate.  The
# first four are direct normalized family/control-flow adaptations.  The last
# two are short, readable extensions of those same verified routines and are
# retained because their target call/field evidence is explicit in assembly.
SELECTIONS = [
    {
        "function_key": "overlay:STAGE03:801da148", "family_id": "F0058",
        "anchor_keys": "overlay:STAGE0C:801e9994",
        "basis": "F0058 animation initializer; identical 26-instruction target shape across STAGE03/STAGE0B/STAGE01, with stage-local callback and explicit byte state reset.",
    },
    {
        "function_key": "overlay:STAGE0B:801d9168", "family_id": "F0058",
        "anchor_keys": "overlay:STAGE0C:801e9994",
        "basis": "F0058 animation initializer; identical normalized control flow to the two sibling targets and verified 8010488c state increment.",
    },
    {
        "function_key": "overlay:STAGE01:801dd994", "family_id": "F0058",
        "anchor_keys": "overlay:STAGE0C:801e9994",
        "basis": "F0058 animation initializer; identical normalized control flow to the two sibling targets and verified 8010488c state increment.",
    },
    {
        "function_key": "main:MAIN:8012f5e4", "family_id": "F0523",
        "anchor_keys": "overlay:STAGE07:801dc1f8;overlay:STAGE0D:801f21b0;main:MAIN:80105864",
        "basis": "F0523 movement/animation helper; exact signed-halfword branch and verified resident 80105864 call, with independent MAIN boundary.",
    },
    {
        "function_key": "overlay:STAGE05:801da538", "family_id": "F0058",
        "anchor_keys": "overlay:STAGE0C:801e9994",
        "basis": "Verified F0058 initializer prefix plus explicit lbu global test and four byte stores; global width is constrained to unsigned byte by target lbu.",
    },
    {
        "function_key": "overlay:STAGE03:801e04f0", "family_id": "F0523",
        "anchor_keys": "overlay:STAGE07:801dc1f8;overlay:STAGE0D:801f21b0;main:MAIN:80105864",
        "basis": "Verified F0523 signed-halfword path plus explicit 0x32 byte guard and verified 801072a0 call; no guessed boundary or discarded instruction.",
    },
]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def key(row: dict[str, str]) -> str:
    address = row.get("address", "").lower().removeprefix("0x")
    source = row.get("source", "") or ("main" if row.get("module") == "MAIN" else "overlay")
    return f"{source}:{row.get('module', '')}:{address}"


def write_csv(path: Path, rows: list[dict[str, str]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def source_path_for(row: dict[str, str]) -> str:
    paths = [p for p in row.get("source_paths", "").split(";") if p]
    return next((p for p in paths if (ROOT / p).is_file()), paths[0] if paths else "")


def main() -> int:
    inventory_rows = {key(row): row for row in read_csv(PIPELINE / "function_inventory" / "function_inventory_master_classification.csv")}
    ledger = read_csv(PIPELINE / "ledger" / "historical_verified_functions.csv")
    verified = {key(row) for row in ledger}
    attempts = {row["function_key"] for row in read_csv(PIPELINE / "function_inventory" / "function_inventory_master_classification.csv") if int(row.get("previous_attempt_count", "0") or 0) > 0}
    family_rows = read_csv(COMPARISON / "function_families.csv")
    member_rows = read_csv(COMPARISON / "family_members.csv")
    match_rows = read_csv(COMPARISON / "function_matches.csv")
    fingerprint_rows = read_csv(COMPARISON / "function_fingerprints.csv")
    fingerprints = {key(row): row for row in fingerprint_rows}
    members_by_family: dict[str, list[dict[str, str]]] = {}
    for row in member_rows:
        members_by_family.setdefault(row["family_id"], []).append(row)

    selected_rows: list[dict[str, str]] = []
    for selection in SELECTIONS:
        inventory = inventory_rows.get(selection["function_key"])
        if not inventory:
            raise SystemExit(f"selected function missing from inventory: {selection['function_key']}")
        if selection["function_key"] in verified:
            raise SystemExit(f"selected function already verified: {selection['function_key']}")
        existing_source = ROOT / "reconstruction" / "manual_candidates" / "verified_family_expansion_001" / (selection["function_key"].replace(":", "__") + ".c")
        if selection["function_key"] in attempts and not existing_source.is_file():
            raise SystemExit(f"selected function has a prior attempt: {selection['function_key']}")
        source = "main" if inventory["module"] == "MAIN" else "overlay"
        filename = selection["function_key"].replace(":", "__") + ".c"
        selected_rows.append({
            "function_key": selection["function_key"],
            "module": inventory["module"],
            "address": inventory["address"],
            "source": source,
            "matrix_source_path": f"reconstruction/manual_candidates/verified_family_expansion_001/{filename}",
            "matrix_source_type": "assembly-guided-verified-family-adaptation",
            "family_id": selection["family_id"],
            "source_provenance": "Assembly-guided manual reconstruction; verified-family expansion 001",
            "selection_basis": selection["basis"],
            "modern_canonical_status": "pending",
            "modern_raw_status": "pending",
            "historical_status": "queued-after-modern-check",
        })

    # One row per selected anchor relationship is the reusable, searchable
    # extension of the generated family database.
    anchor_rows: list[dict[str, str]] = []
    for selection in SELECTIONS:
        target = fingerprints.get(selection["function_key"], {})
        for anchor in selection["anchor_keys"].split(";"):
            anchor_data = fingerprints.get(anchor, {})
            anchor_rows.append({
                "family_id": selection["family_id"],
                "target_key": selection["function_key"],
                "anchor_key": anchor,
                "target_structural_sha256": target.get("structural_sha256", ""),
                "anchor_structural_sha256": anchor_data.get("structural_sha256", ""),
                "target_instruction_count": target.get("instruction_count", ""),
                "anchor_instruction_count": anchor_data.get("instruction_count", ""),
                "relationship": "verified-anchor-adaptation",
                "evidence": next(s["basis"] for s in SELECTIONS if s["function_key"] == selection["function_key"]),
            })
    write_csv(COMPARISON / "verified_family_anchors.csv", anchor_rows, list(anchor_rows[0]))

    family_database: list[dict[str, str]] = []
    selected_by_family: dict[str, list[str]] = {}
    for selection in SELECTIONS:
        selected_by_family.setdefault(selection["family_id"], []).append(selection["function_key"])
    for family in family_rows:
        family_id = family["family_id"]
        family_members = members_by_family.get(family_id, [])
        member_keys = {key(member) for member in family_members}
        verified_members = sorted(member_keys & verified)
        selected_members = sorted(selected_by_family.get(family_id, []))
        family_database.append({
            **family,
            "verified_member_count": str(len(verified_members)),
            "verified_anchor_keys": ";".join(verified_members),
            "unverified_member_count": str(len(member_keys - verified)),
            "selected_unattempted_count": str(len(selected_members)),
            "selected_unattempted_keys": ";".join(selected_members),
            "anchor_source_paths": ";".join(source_path_for(row) for row in ledger if key(row) in verified_members),
        })
    db_fields = list(family_rows[0]) + ["verified_member_count", "verified_anchor_keys", "unverified_member_count", "selected_unattempted_count", "selected_unattempted_keys", "anchor_source_paths"]
    write_csv(OUT / "verified_family_database.csv", family_database, db_fields)

    write_csv(OUT / "verified_family_candidates.csv", selected_rows, FIELDS)
    manifest_path = PIPELINE / "verified_family_expansion_001_manifest.csv"
    queue_path = PIPELINE / "historical_verification_queue_verified_family_expansion_001.csv"
    write_csv(manifest_path, selected_rows, FIELDS)
    write_csv(queue_path, selected_rows, FIELDS)
    write_csv(OUT / "prioritized_verified_family_reconstruction_queue.csv", [
        {
            "priority_rank": str(index),
            "function_key": row["function_key"],
            "module": row["module"],
            "address": row["address"],
            "family_id": row["family_id"],
            "classification": inventory_rows[row["function_key"]].get("classification", ""),
            "instruction_count": inventory_rows[row["function_key"]].get("instruction_count", ""),
            "previous_attempt_count": inventory_rows[row["function_key"]].get("previous_attempt_count", ""),
            "anchor_keys": next(s["anchor_keys"] for s in SELECTIONS if s["function_key"] == row["function_key"]),
            "selection_basis": row["selection_basis"],
        }
        for index, row in enumerate(selected_rows, 1)
    ], ["priority_rank", "function_key", "module", "address", "family_id", "classification", "instruction_count", "previous_attempt_count", "anchor_keys", "selection_basis"])

    summary = {
        "schema": 1,
        "baseline_verified_unique": len(verified),
        "family_rows": len(family_rows),
        "family_member_rows": len(member_rows),
        "fingerprint_rows": len(fingerprint_rows),
        "match_rows": len(match_rows),
        "selected_high_confidence_candidates": len(selected_rows),
        "selected_families": sorted(selected_by_family),
        "pilot004_queue": "analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_008_pilot_004.csv",
        "pilot004_sources_preserved": 7,
        "manifest": str(manifest_path.relative_to(ROOT)),
        "historical_queue": str(queue_path.relative_to(ROOT)),
        "excluded_weak_candidate": "overlay:STAGE03:801dd1f8; near-structural only, longer dispatch chain, omitted rather than padding the queue",
        "strict_verification": ["independent ELF boundary", "SHA-256 equality", "strict raw bytes", "fully resolved relocations"],
        "unattempted_candidate_count_after_selection": len([r for r in inventory_rows.values() if int(r.get("previous_attempt_count", "0") or 0) == 0 and r.get("verified_ledger") != "true"]),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "verified_family_expansion_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    report = [
        "# Verified-family expansion 001",
        "",
        f"The baseline contains {len(verified)} unique historically verified `(module,address)` identities.",
        f"The family database contains {len(family_rows)} generated families and {len(member_rows)} member rows. Six previously unattempted candidates pass the current high-confidence gate; the queue is intentionally not padded to 100.",
        "",
        "## Reusable anchor patterns",
        "",
        "- F0058: byte state at offsets 1/2, verified `FUN_8010488c` initialization, and stage-local completion callback/reset behavior.",
        "- F0523: `FUN_801049c0`, signed halfword at offset 0x2e, and verified `FUN_80105864`; the STAGE03 extension adds an explicit byte guard at 0x32 before `FUN_801072a0`.",
        "- `DAT_801b29a6` is declared as an unsigned byte only because the target uses `lbu`; no wider global declaration was found in the readable candidate tree.",
        "",
        "## Selection and exclusions",
        "",
        "The three F0058 siblings, MAIN:8012f5e4, STAGE05:801da538, and STAGE03:801e04f0 are listed in `verified_family_candidates.csv`. STAGE03:801dd1f8 was excluded: its near-structural relationship includes a longer table-dispatch/call chain and is not strong enough for this bounded queue.",
        "",
        "The seven pilot-004 sources remain in their existing separate manifest and historical queue. No verified ledger row is modified by this report.",
        "",
        f"The new six-source historical queue is `{queue_path.relative_to(ROOT)}`. It is intentionally separate from pilot-004 and is ready for the external historical runner only after modern and compatibility reports are complete.",
    ]
    (OUT / "verified_family_expansion.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
