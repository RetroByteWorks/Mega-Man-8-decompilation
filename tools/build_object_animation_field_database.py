#!/usr/bin/env python3
"""Build an evidence-labelled object/pool/animation field-access database."""

from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "object_animation_subsystem_001"
INVENTORY = ROOT / "analysis" / "reconstruction_pipeline" / "function_inventory" / "function_inventory_master_classification.csv"

MEMORY = re.compile(r"\b(lbu|lb|lhu|lh|lw|lwc2|sb|sh|sw|swc2)\s+[^,]+,\s*(-?(?:0x)?[0-9a-fA-F]+)\((?:\$)?([a-zA-Z0-9]+)\)")
RELATED = ("animation", "object_management", "movement")

FIELD_CLAIMS = {
    0x00: (1, "active/occupied", "confirmed", "all recovered pool scans and cleanup anchors use byte occupancy"),
    0x01: (1, "state/flag", "inferred", "state transitions write/read this byte; one universal semantic name is not proven"),
    0x02: (1, "substate/animation state", "inferred", "animation and stage transitions use byte 2 with family-dependent meaning"),
    0x03: (1, "lifecycle state", "inferred", "state-machine routines test/write it; pool occupancy is independently at byte 0"),
    0x04: (1, "physics/transition flag", "inferred", "movement and collision routines access the byte"),
    0x05: (1, "visibility/mode or pool-local type", "inferred", "common object uses visibility; pool A/D query sources use record-relative byte 6"),
    0x06: (1, "type/dispatch id", "confirmed", "pool-B/E dispatch and query families index or filter byte 6"),
    0x07: (1, "subtype/orientation extension", "inferred", "constructors and collision/render routines use byte 7"),
    0x08: (4, "owner/back-reference", "inferred", "owner-aware cleanup and creators use a pointer here; not universal"),
    0x0c: (4, "x position Q16.16", "confirmed", "verified movement helper integrates the word"),
    0x0e: (2, "x integer/high half", "confirmed", "constructors, movement, collision, and rendering use signed halfword"),
    0x10: (4, "y position Q16.16", "confirmed", "verified movement helper integrates the word"),
    0x12: (2, "y integer/high half", "confirmed", "constructors, movement, collision, and rendering use signed halfword"),
    0x14: (4, "x velocity/delta", "confirmed", "movement helpers add the word to x"),
    0x18: (4, "y velocity/delta", "confirmed", "movement helpers subtract the word from y"),
    0x1c: (4, "x acceleration", "confirmed", "verified movement helpers add the word to x velocity; independent movement and animation callers agree"),
    0x20: (4, "y acceleration/gravity", "confirmed", "multiple verified movement helpers subtract the word from y velocity; independent movement and animation callers agree"),
    0x24: (1, "collision/render flag", "inferred", "object and stage routines access it with family-dependent meaning"),
    0x25: (1, "orientation/flip flags", "inferred", "bit tests and parent-to-child copies are observed"),
    0x27: (1, "animation group/index", "confirmed", "8010488c selects a pointer group using byte 0x27"),
    0x28: (4, "animation data cursor", "confirmed", "8010488c stores a table-derived pointer and 801049c0 advances it"),
    0x2e: (2, "current animation/frame marker", "confirmed", "animation selection/advance and completion tests use signed halfword"),
    0x30: (1, "animation sequence index", "confirmed", "8010488c/801048dc store the selected byte index"),
    0x31: (1, "animation frame duration", "confirmed", "8010488c/801049c0 load and decrement the byte"),
    0x32: (1, "animation phase/subtimer or flags", "inferred", "byte is accessed by animation-capable routines; command semantics remain open"),
    0x34: (2, "pool-E x shadow", "confirmed", "pool-E dispatcher copies object integer x before dispatch"),
    0x36: (2, "pool-E y shadow", "confirmed", "pool-E dispatcher copies object integer y before dispatch"),
    0x38: (4, "pool-specific pointer/allocator word", "inferred", "pool-B cleanup and object constructors use the word"),
    0x3c: (4, "owner or stage-data pointer", "inferred", "stage/object ownership evidence uses the pointer"),
    0x43: (1, "physics/lifecycle latch", "inferred", "player-candidate constructor and handler evidence"),
    0x44: (1, "collision/lifecycle byte", "unknown", "constructor writes it but no stable semantic consumer is isolated"),
    0x46: (1, "collision/lifecycle byte", "unknown", "constructor writes it; exact consumer contract is unresolved"),
    0x47: (1, "interaction/lifecycle byte", "unknown", "nearby interaction routines access related fields"),
    0x48: (1, "pool-A selected-record clear byte", "confirmed", "pool-A allocator/cleanup target writes byte 0x48"),
    0x4c: (1, "velocity-direction/collision latch", "inferred", "stage movement evidence derives branch direction from it"),
    0x4d: (1, "transition latch", "inferred", "stage transition logic clears and sets the byte"),
    0x50: (4, "pool/object pointer or timer area", "unknown", "multiple families use the region with different contracts"),
    0x52: (1, "interaction/animation state byte", "unknown", "writes are observed but ownership and semantic domain vary"),
    0x54: (1, "externally injected interaction state", "confirmed", "resident interaction writers and handler switch on the byte"),
    0x5c: (1, "state timer", "inferred", "player-candidate constructor initializes it and handler decrements it"),
    0x6a: (1, "target/handler timer", "unknown", "target selector caller uses the offset; type is not generalized"),
}

POOL_ROWS = [
    ["A", "DAT_8015b174", "0x1800", "0x60", "64", "lbu +0", "first inactive", "clear +0x48", "+0x00 active; +0x06 type; +0x48 clear", "tail fields not generalized", "confirmed", "allocator 8010559c; query 80105d48"],
    ["B", "DAT_801b12ac", "0xc00", "0x60", "32", "lbu +0", "first inactive", "clear +0x38", "+0x00 active; +0x06 type; +0x38 allocator/cleanup", "other tail fields pool-specific", "confirmed", "allocator 80105628; dispatcher 801d81b4; query 80105c60"],
    ["C", "DAT_801d184c", "0x1000", "0x40", "64", "lbu +0", "first inactive", "none established", "+0x00 active", "tail fields unknown", "confirmed", "allocator/scan 801056b4 and child creator 80116884"],
    ["D", "DAT_801b1eec", "0xa00", "0x50", "32", "lbu +0", "first inactive", "none established", "+0x00 active; +0x06 type", "tail fields not generalized", "confirmed", "scan 801056f4; query 80105dbc"],
    ["E", "DAT_801cf848", "0x2000", "0x40", "128", "lbu +0", "first inactive", "none established", "+0x00 active; +0x06 dispatch; +0x34/+0x36 shadows", "tail fields pool-specific", "confirmed", "scan 80105770; dispatcher 8011ef28"],
]

ANIMATION_ROWS = [
    ["DAT_8014ff74", "two-level pointer table", "group byte 0x27 -> sequence index byte -> 4-byte record", "confirmed", "8010488c, 801048dc, 801049c0"],
    ["MM8AnimationRecord", "4-byte sequence record", "s16 frame/command; u8 duration; u8 phase/subtimer", "confirmed-widths/partial-semantics", "8010488c and 801049c0"],
    ["object +0x28", "cursor pointer", "points at current 4-byte animation record", "confirmed", "8010488c stores; 801049c0 advances"],
    ["object +0x2e", "frame marker", "signed marker; high bit selects backward command path", "confirmed", "801049c0 and 80104a40"],
    ["object +0x30", "sequence index", "selected byte index", "confirmed", "8010488c and 801048dc"],
    ["object +0x31", "duration timer", "decrement/reload byte", "confirmed", "801049c0"],
    ["object +0x32", "phase/subtimer or flags", "byte value is consumed by related routines; command encoding unknown", "inferred", "animation-family cross-references"],
]

DISPATCH_ROWS = [
    ["MAIN", "0x8015222c", "pool-B state/type table", "object +0x06 selects handler", "confirmed", "STAGE00 801d81b4 and pool-B evidence"],
    ["MAIN", "0x8015029c", "pool-E state/type table", "object +0x06 selects handler", "confirmed", "resident pool-E dispatcher 8011ef28"],
    ["overlay", "stage-local PTR_FUN tables", "overlay object state dispatch", "byte state/substate selects local handler", "inferred", "related overlay exports; individual table identities remain module-specific"],
]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def asm_path(row: dict[str, str]) -> Path:
    address = row["address"].lower().removeprefix("0x")
    if row["module"] == "MAIN":
        return ROOT / "exports" / "asm" / f"{address}.asm"
    return ROOT / "overlay_exports-production" / row["module"] / "asm" / f"{address}.asm"


def main() -> int:
    inventory = read_csv(INVENTORY)
    related = [row for row in inventory if any(token in row.get("subsystem", "") for token in RELATED)]
    accesses: dict[int, dict[str, object]] = defaultdict(lambda: {"functions": set(), "reads": 0, "writes": 0, "widths": Counter(), "examples": []})
    function_rows = []
    for row in related:
        path = asm_path(row)
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        found = []
        for match in MEMORY.finditer(text):
            op, raw_offset, base = match.groups()
            # Stack-frame loads/stores are not object fields.  The exported
            # assembly uses both `$sp` and `sp` spellings, while object bases
            # are carried in argument/saved/temporary registers.
            if base.lower() in {"sp", "fp"}:
                continue
            offset = int(raw_offset, 0)
            if offset < 0 or offset > 0x100:
                continue
            width = {"lb": 1, "lbu": 1, "sb": 1, "lh": 2, "lhu": 2, "sh": 2, "lw": 4, "sw": 4, "lwc2": 4, "swc2": 4}[op]
            access = "write" if op.startswith(("s", "swc")) else "read"
            item = accesses[offset]
            item["functions"].add(row["function_key"])
            item["widths"][width] += 1
            item["reads"] += access == "read"
            item["writes"] += access == "write"
            if len(item["examples"]) < 6:
                item["examples"].append(f"{row['function_key']}:{op}({base})")
            found.append(f"0x{offset:x}:{op}:{base}")
        if found:
            function_rows.append({
                "function_key": row["function_key"],
                "module": row["module"],
                "address": row["address"],
                "subsystem": row.get("subsystem", ""),
                "classification": row.get("classification", ""),
                "verified_ledger": row.get("verified_ledger", "false"),
                "previous_attempt_count": row.get("previous_attempt_count", "0"),
                "field_access_count": len(found),
                "field_accesses": ";".join(found),
                "assembly_path": str(path.relative_to(ROOT)),
            })

    field_rows = []
    for offset, claim in sorted(FIELD_CLAIMS.items()):
        width, name, confidence, evidence = claim
        item = accesses.get(offset, {"functions": set(), "reads": 0, "writes": 0, "widths": Counter(), "examples": []})
        field_rows.append({
            "offset": f"0x{offset:02x}", "width_bytes": width, "provisional_field": name,
            "evidence_status": confidence, "read_count": item["reads"], "write_count": item["writes"],
            "function_count": len(item["functions"]), "observed_widths": ";".join(f"{k}:{v}" for k, v in sorted(item["widths"].items())),
            "examples": ";".join(item["examples"]), "evidence": evidence,
        })
    write_csv(OUT / "object_animation_field_access.csv", field_rows, list(field_rows[0]))
    write_csv(OUT / "related_function_field_access.csv", function_rows, list(function_rows[0]) if function_rows else ["function_key"])
    write_csv(OUT / "pool_structure_inventory.csv", [
        {"pool": r[0], "base_symbol": r[1], "range_bytes": r[2], "stride_bytes": r[3], "capacity": r[4], "active_test": r[5], "allocation_policy": r[6], "selected_record_action": r[7], "confirmed_field_offsets": r[8], "inferred_field_offsets": r[9], "evidence_status": r[10], "evidence": r[11]}
        for r in POOL_ROWS
    ], ["pool", "base_symbol", "range_bytes", "stride_bytes", "capacity", "active_test", "allocation_policy", "selected_record_action", "confirmed_field_offsets", "inferred_field_offsets", "evidence_status", "evidence"])
    write_csv(OUT / "animation_format_inventory.csv", [{"table_or_field": r[0], "format": r[1], "relationship": r[2], "evidence_status": r[3], "evidence": r[4]} for r in ANIMATION_ROWS], ["table_or_field", "format", "relationship", "evidence_status", "evidence"])
    write_csv(OUT / "state_dispatch_inventory.csv", [{"module": r[0], "address_or_symbol": r[1], "role": r[2], "relationship": r[3], "evidence_status": r[4], "evidence": r[5]} for r in DISPATCH_ROWS], ["module", "address_or_symbol", "role", "relationship", "evidence_status", "evidence"])

    attempted_nonmatching = [row for row in related if row.get("verified_ledger") != "true" and int(row.get("previous_attempt_count", "0") or 0) > 0]
    accessed_keys = {row["function_key"] for row in function_rows}
    benefit = [row for row in attempted_nonmatching if row["function_key"] in accessed_keys]
    summary = {
        "schema": 1,
        "related_inventory_functions": len(related),
        "related_functions_with_assembly_field_access": len(function_rows),
        "field_offsets_catalogued": len(field_rows),
        "confirmed_field_offsets": sum(row["evidence_status"] == "confirmed" for row in field_rows),
        "inferred_field_offsets": sum(row["evidence_status"] == "inferred" for row in field_rows),
        "unknown_field_offsets": sum(row["evidence_status"] == "unknown" for row in field_rows),
        "previously_attempted_nonmatching_related_functions": len(attempted_nonmatching),
        "previously_nonmatching_functions_benefiting_from_catalogued_fields": len(benefit),
        "benefit_function_keys": sorted(row["function_key"] for row in benefit),
        "pool_count": 5,
        "animation_record_bytes": 4,
        "strict_policy": "field evidence never substitutes for independent boundary, SHA-256, strict raw-byte, and resolved-relocation verification",
    }
    (OUT / "field_database_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    report = [
        "# Object management and animation subsystem investigation 001",
        "",
        f"The field-access scan covers {len(related)} related inventory functions and {len(function_rows)} functions with parseable object-relative memory accesses. It catalogs {len(field_rows)} offsets: {summary['confirmed_field_offsets']} confirmed, {summary['inferred_field_offsets']} inferred, and {summary['unknown_field_offsets']} unknown.",
        "",
        "## Confirmed pool contracts",
        "",
        "- Pool A: `DAT_8015b174`, 0x1800 bytes, 0x60 stride, 64 records; first inactive selection and +0x48 selected-record clear.",
        "- Pool B: `DAT_801b12ac`, 0xc00 bytes, 0x60 stride, 32 records; first inactive selection and +0x38 allocator/cleanup word.",
        "- Pool C: `DAT_801d184c`, 0x1000 bytes, 0x40 stride, 64 records; first inactive selection.",
        "- Pool D: `DAT_801b1eec`, 0xa00 bytes, 0x50 stride, 32 records; first inactive selection.",
        "- Pool E: `DAT_801cf848`, 0x2000 bytes, 0x40 stride, 128 records; first inactive selection.",
        "",
        "All five use a byte active flag at offset zero. The pool-specific tails must not be collapsed into one universal structure merely because C/E share a stride.",
        "",
        "## Animation and dispatch evidence",
        "",
        "`DAT_8014ff74` is a two-level animation pointer table. A selected entry points to a four-byte record containing a signed halfword frame/command marker, a duration byte, and a second phase/subtimer byte. Object offsets 0x27, 0x28, 0x2e, 0x30, 0x31, and 0x32 form the reusable animation state surface; only the exact semantics of 0x32 remain unresolved. Pool-B and pool-E dispatch tables are independently identified at `0x8015222c` and `0x8015029c`, indexed through object type at +0x06. Overlay state tables remain module-specific until each table pointer is independently identified.",
        "",
        f"{summary['previously_nonmatching_functions_benefiting_from_catalogued_fields']} previously attempted nonmatching related functions have accesses covered by this catalog. This is a prioritization count, not a claim that any will match after a type change.",
        "",
        "The five-function pilot is kept separate and uses existing readable sources for animation offset/completion and pool A/B/D query families; its manifest records the evidence basis and does not alter the verified ledger.",
    ]
    (OUT / "investigation_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
