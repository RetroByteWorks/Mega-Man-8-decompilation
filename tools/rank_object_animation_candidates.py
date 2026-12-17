#!/usr/bin/env python3
"""Rank previously attempted object/animation candidates using field evidence.

This is an evidence-ranking report generator. It does not regenerate sources,
change candidate C, or weaken any verification gate.
"""

from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "analysis/reconstruction_pipeline/function_inventory/function_inventory_master_classification.csv"
RELATED = ROOT / "analysis/object_animation_subsystem_001/related_function_field_access.csv"
FIELDS = ROOT / "analysis/object_animation_subsystem_001/object_animation_field_access.csv"
OUT = ROOT / "analysis/object_animation_subsystem_001"
ACCESS_RE = re.compile(r"0x([0-9a-f]+):([a-z0-9]+):")
OP_WIDTH = {"lb": 1, "lbu": 1, "sb": 1, "lh": 2, "lhu": 2, "sh": 2, "lw": 4, "sw": 4, "lwc2": 4, "swc2": 4}
SIGNED_OPS = {"lb", "lh"}
UNSIGNED_OPS = {"lbu", "lhu"}
SIGNED_CONFIRMED = {0x0E, 0x12, 0x2E}
UNSIGNED_CONFIRMED = {0x00, 0x06, 0x27, 0x30, 0x31, 0x34, 0x36, 0x48, 0x54}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def number(value: str, default: int = 999) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def main() -> int:
    inventory = {row["function_key"]: row for row in read_csv(INVENTORY)}
    fields = {int(row["offset"], 16): row for row in read_csv(FIELDS)}
    related = read_csv(RELATED)
    related_by_key = {row["function_key"]: row for row in related}
    candidate_keys = [
        key for key, row in inventory.items()
        if row.get("verified_ledger", "false").lower() != "true"
        and number(row.get("previous_attempt_count", "0"), 0) > 0
        and any(token in row.get("subsystem", "") for token in ("animation", "object_management", "movement"))
    ]
    candidates = []
    for key in candidate_keys:
        row = inventory[key]
        relation = related_by_key.get(key, {"function_key": key, "field_accesses": "", "field_access_count": "0", "previous_attempt_count": row.get("previous_attempt_count", "0")})
        accesses = [(int(offset, 16), op) for offset, op in ACCESS_RE.findall(relation.get("field_accesses", ""))]
        confirmed = sorted({offset for offset, _ in accesses if fields.get(offset, {}).get("evidence_status") == "confirmed"})
        inferred = sorted({offset for offset, _ in accesses if fields.get(offset, {}).get("evidence_status") == "inferred"})
        unknown = sorted({offset for offset, _ in accesses if fields.get(offset, {}).get("evidence_status") == "unknown"})
        width_corrections = sorted({offset for offset, op in accesses if offset in fields and OP_WIDTH.get(op) != number(fields[offset]["width_bytes"], 0)})
        signedness_corrections = sorted({
            offset for offset, op in accesses
            if (offset in SIGNED_CONFIRMED and op in UNSIGNED_OPS)
            or (offset in UNSIGNED_CONFIRMED and op in SIGNED_OPS)
        })
        confirmed_width_corrections = sorted({offset for offset in width_corrections if fields[offset].get("evidence_status") == "confirmed"})
        confirmed_signedness_corrections = sorted({offset for offset in signedness_corrections if fields[offset].get("evidence_status") == "confirmed"})
        nonconfirmed_type_corrections = sorted({offset for offset in width_corrections + signedness_corrections if fields[offset].get("evidence_status") != "confirmed"})
        signature = ";".join(f"{offset:02x}:{OP_WIDTH.get(op, 0)}" for offset, op in sorted(set(accesses)))
        historical_min = number(row.get("historical_min_raw_mismatches", ""))
        patterns = [p.strip() for p in row.get("applicable_verified_patterns", "").split(";") if p.strip()]
        mismatch_text = row.get("known_instruction_differences", "")
        direct = bool(confirmed_width_corrections or confirmed_signedness_corrections)
        if not accesses:
            field_explanation = "no-object-relative-field-evidence"
        elif direct:
            field_explanation = "direct-field-width-or-signedness-suspect"
        elif confirmed:
            field_explanation = "field-layout-relevant-but-not-directly-proven"
        else:
            field_explanation = "not-explained-by-confirmed-field-width"
        candidate = dict(row)
        candidate.update({
            "confirmed_field_count": len(confirmed),
            "confirmed_field_offsets": ";".join(f"0x{x:02x}" for x in confirmed),
            "inferred_field_count": len(inferred),
            "inferred_field_offsets": ";".join(f"0x{x:02x}" for x in inferred),
            "unknown_field_count": len(unknown),
            "unknown_field_offsets": ";".join(f"0x{x:02x}" for x in unknown),
            "field_access_count_recounted": len(accesses),
            "width_correction_count": len(width_corrections),
            "width_correction_offsets": ";".join(f"0x{x:02x}" for x in width_corrections),
            "signedness_correction_count": len(signedness_corrections),
            "signedness_correction_offsets": ";".join(f"0x{x:02x}" for x in signedness_corrections),
            "confirmed_width_correction_count": len(confirmed_width_corrections),
            "confirmed_width_correction_offsets": ";".join(f"0x{x:02x}" for x in confirmed_width_corrections),
            "confirmed_signedness_correction_count": len(confirmed_signedness_corrections),
            "confirmed_signedness_correction_offsets": ";".join(f"0x{x:02x}" for x in confirmed_signedness_corrections),
            "nonconfirmed_type_correction_count": len(nonconfirmed_type_corrections),
            "nonconfirmed_type_correction_offsets": ";".join(f"0x{x:02x}" for x in nonconfirmed_type_corrections),
            "field_signature": signature,
            "field_explanation_class": field_explanation,
            "object_relative_field_evidence": "yes" if accesses else "no",
            "tooling_exclusion_reason": "" if accesses else "refreshed scanner found no non-stack object-relative memory access",
            "existing_source": "yes" if row.get("candidate_source_path") else "no",
            "existing_pending_queue": "yes" if row.get("pending_queue", "false").lower() == "true" else "no",
            "historical_mismatch_count_numeric": historical_min if historical_min != 999 else "",
            "pattern_count": len(patterns),
            "historical_behavior_evidence": "GCC2.7.2 profile present" if "gcc-2.7.2" in row.get("historical_profiles", "") else "no GCC2.7.2 observation",
        })
        candidate["field_score"] = 12 * len(confirmed) + 3 * len(inferred) + len(unknown) + min(len(accesses), 12) / 2
        candidate["type_correction_score"] = 10 * len(confirmed_width_corrections) + 8 * len(confirmed_signedness_corrections) + 3 * len(nonconfirmed_type_corrections)
        candidate["signature_reuse_score"] = (6 if row.get("family_type") == "shared_engine" else 0) + (3 if row.get("family_id") else 0)
        candidate["raw_similarity_score"] = max(0, 20 - historical_min) if historical_min != 999 else 0
        candidate["compiler_score"] = (4 if "gcc-2.7.2" in row.get("closest_historical_profile", "") else 0) + (2 if "gcc-2.7.2" in row.get("historical_profiles", "") else 0)
        candidate["pattern_reuse_score"] = 4 * len(patterns)
        candidate["complexity_penalty"] = max(0, number(row.get("complexity_score", "0"), 0) - 45) / 10
        candidates.append(candidate)

    signature_counts = Counter(row["field_signature"] for row in candidates)
    family_counts = Counter((row.get("family_id", ""), row.get("family_type", "")) for row in candidates if row.get("family_id") or row.get("family_type"))
    for row in candidates:
        row["field_signature_reuse_count"] = signature_counts[row["field_signature"]]
        row["family_reuse_count"] = family_counts[(row.get("family_id", ""), row.get("family_type", ""))]
        row["reusable_correction_score"] = min(12, row["field_signature_reuse_count"] * 2) + min(10, row["family_reuse_count"])
        row["rank_score"] = round(
            row["field_score"] + row["type_correction_score"] + row["signature_reuse_score"]
            + row["raw_similarity_score"] + row["compiler_score"] + row["pattern_reuse_score"]
            + row["reusable_correction_score"] - row["complexity_penalty"], 2
        )
    candidates.sort(key=lambda row: (-row["rank_score"], -row["confirmed_field_count"], -row["type_correction_score"], number(row.get("historical_min_raw_mismatches", "")), row["function_key"]))
    for index, row in enumerate(candidates, 1):
        row["rank"] = index
        row["targeted_reconstruction_eligible"] = "yes" if row["existing_pending_queue"] == "no" and row["candidate_source_path"] else "no"
        row["rank_basis"] = ";".join(filter(None, [
            "confirmed-fields" if row["confirmed_field_count"] else "",
            "width/sign-correction" if row["type_correction_score"] else "",
            "shared-family" if row["signature_reuse_score"] else "",
            "low-raw-mismatch" if row["raw_similarity_score"] else "",
            "reusable-pattern" if row["pattern_reuse_score"] else "",
        ]))

    fields_out = list(candidates[0]) + []
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "ranked_270_candidates.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields_out, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(candidates)
    top25 = [row for row in candidates if row["targeted_reconstruction_eligible"] == "yes"][:25]
    with (OUT / "top25_targeted_reconstruction.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields_out, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(top25)
    direct = [row for row in candidates if row["field_explanation_class"] == "direct-field-width-or-signedness-suspect"]
    summary = {
        "candidate_count": len(candidates),
        "object_relative_field_candidates": sum(row["object_relative_field_evidence"] == "yes" for row in candidates),
        "no_object_relative_field_evidence_candidates": sum(row["object_relative_field_evidence"] == "no" for row in candidates),
        "targeted_top25_count": len(top25),
        "pending_existing_count": sum(row["existing_pending_queue"] == "yes" for row in candidates),
        "direct_field_width_or_signedness_suspects": len(direct),
        "confirmed_width_correction_candidates": sum(row["confirmed_width_correction_count"] > 0 for row in candidates),
        "confirmed_signedness_correction_candidates": sum(row["confirmed_signedness_correction_count"] > 0 for row in candidates),
        "nonconfirmed_type_correction_candidates": sum(row["nonconfirmed_type_correction_count"] > 0 for row in candidates),
        "field_layout_relevant_candidates": sum(row["field_explanation_class"] in {"direct-field-width-or-signedness-suspect", "field-layout-relevant-but-not-directly-proven"} for row in candidates),
        "not_directly_explained_by_confirmed_width": sum(row["field_explanation_class"] == "not-explained-by-confirmed-field-width" for row in candidates),
        "confirmed_field_hit_candidates": sum(row["confirmed_field_count"] > 0 for row in candidates),
        "inferred_field_hit_candidates": sum(row["inferred_field_count"] > 0 for row in candidates),
        "width_correction_candidates": sum(row["width_correction_count"] > 0 for row in candidates),
        "signedness_correction_candidates": sum(row["signedness_correction_count"] > 0 for row in candidates),
        "shared_engine_candidates": sum(row.get("family_type") == "shared_engine" for row in candidates),
        "historical_gcc_2_7_2_candidates": sum("gcc-2.7.2" in row.get("historical_profiles", "") for row in candidates),
        "field_status_candidate_hits": {
            status: sum(row[f"{status}_field_count"] > 0 for row in candidates)
            for status in ("confirmed", "inferred", "unknown")
        },
        "strict_policy": "ranking only; no source regeneration, boundary waiver, relocation masking, or promotion",
        "top25_function_keys": [row["function_key"] for row in top25],
    }
    (OUT / "candidate_ranking_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    report = [
        "# Object/animation candidate ranking 001",
        "",
        f"The ranked inventory covers {len(candidates)} previously attempted, non-verified functions in the object/animation candidate universe. {summary['object_relative_field_candidates']} have genuine non-stack object-relative field accesses after the scanner correction; {summary['no_object_relative_field_evidence_candidates']} are retained as tooling-limited no-evidence rows rather than silently discarded.",
        "",
        f"Confirmed fields are accessed by {summary['confirmed_field_hit_candidates']} candidates; inferred fields by {summary['inferred_field_hit_candidates']}. {summary['width_correction_candidates']} candidates show an operation-width discrepancy against a catalogued field, and {summary['signedness_correction_candidates']} show a confirmed signedness discrepancy. These are suspects for source/type corrections, not proof that the current C caused the target mismatch.",
        "",
        f"The catalogue directly explains an existing mismatch only where a candidate's observed load/store width or signedness conflicts with an independently supported field type: {summary['direct_field_width_or_signedness_suspects']} candidates ({summary['confirmed_width_correction_candidates']} width, {summary['confirmed_signedness_correction_candidates']} signedness). A further {summary['nonconfirmed_type_correction_candidates']} have type-operation suspects on inferred/unknown fields and require independent confirmation. The remaining object-relative candidates require control-flow, register-allocation, delay-slot, global-address, or compiler investigation; field overlap alone does not explain their bytes.",
        "",
        f"The top 25 new targeted-reconstruction entries are in `top25_targeted_reconstruction.csv`. Existing pending queues are excluded from that new-source list; all {summary['pending_existing_count']} pending candidates remain marked in the full ranked inventory and are not duplicated.",
        "",
        "The ranking is advisory. It never substitutes for independent module/address identity, ELF boundaries, SHA-256 equality, fully resolved relocations, or strict raw-byte equality.",
    ]
    (OUT / "candidate_ranking_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
