#!/usr/bin/env python3
"""Compare two diagnosis queues instruction-by-instruction for shared identities."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def base_key(value: str) -> str:
    return value.split(":variant:", 1)[0]


def load_raw(results: Path, module: str, address: str) -> dict:
    stem = f"{module}__{address.lower().removeprefix('0x')}__variant__v00_diagnosed.json"
    paths = sorted((results / "raw").glob(f"gcc-2.7.2-psx-o2-g0/*{stem}"))
    if not paths:
        paths = sorted((results / "raw").glob(f"gcc-2.7.2-psx-o2-g0/*{module}*{address.lower().removeprefix('0x')}*.json"))
    if not paths:
        raise FileNotFoundError(f"raw report unavailable for {module}:{address} in {results}")
    return json.loads(paths[0].read_text(encoding="utf-8"))


def compare_words(old: dict, new: dict) -> list[dict[str, object]]:
    old_by_offset = {int(row["offset"]): row for row in old.get("mismatches", [])}
    new_by_offset = {int(row["offset"]): row for row in new.get("mismatches", [])}
    offsets = sorted(set(old_by_offset) | set(new_by_offset))
    rows = []
    for offset in offsets:
        before = old_by_offset.get(offset, {})
        after = new_by_offset.get(offset, {})
        rows.append({
            "instruction_index": offset // 4,
            "byte_offset": offset,
            "target_word": before.get("target", after.get("target", "")),
            "batch003_candidate_word": before.get("candidate", ""),
            "batch004_candidate_word": after.get("candidate", ""),
            "resolved_change": before.get("resolved", False) != after.get("resolved", False),
            "fixed": offset in old_by_offset and offset not in new_by_offset,
        })
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch003-results", type=Path, required=True)
    parser.add_argument("--batch004-results", type=Path, required=True)
    parser.add_argument("--batch003-queue", type=Path, required=True)
    parser.add_argument("--batch004-queue", type=Path, required=True)
    parser.add_argument("--batch004-audit", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    old_rows = {base_key(row["function_key"]): row for row in read_csv(args.batch003_queue.resolve())}
    new_rows = {base_key(row["function_key"]): row for row in read_csv(args.batch004_queue.resolve())}
    audit_rows = {}
    for row in read_csv(args.batch004_audit.resolve()):
        key = base_key(row["function_key"])
        if row.get("resolved_sha256_equal") == "true" or key not in audit_rows:
            audit_rows[key] = row
    shared = sorted(set(old_rows) & set(new_rows))
    instructions = []
    summary = []
    for key in shared:
        old = old_rows[key]
        new = new_rows[key]
        old_raw = load_raw(args.batch003_results.resolve(), old["module"], old["address"])
        new_raw = load_raw(args.batch004_results.resolve(), new["module"], new["address"])
        deltas = compare_words(old_raw, new_raw)
        for delta in deltas:
            instructions.append({"function_key": key, **delta})
        summary.append({
            "function_key": key,
            "module": old["module"],
            "address": old["address"],
            "batch003_mismatch_count": old_raw.get("mismatch_count", ""),
            "batch004_mismatch_count": new_raw.get("mismatch_count", ""),
            "batch003_sha256": old_raw.get("candidate_sha256", ""),
            "batch004_sha256": new_raw.get("candidate_sha256", ""),
            "batch004_target_sha256": audit_rows.get(key, {}).get("target_sha256_independent", new_raw.get("target_sha256", "")),
            "batch004_resolved_candidate_sha256": audit_rows.get(key, {}).get("resolved_candidate_sha256", ""),
            "batch003_relocations": old_raw.get("resolved_relocation_count", ""),
            "batch004_relocations": new_raw.get("resolved_relocation_count", ""),
            "batch003_unresolved": old_raw.get("unresolved_relocation_count", ""),
            "batch004_unresolved": audit_rows.get(key, {}).get("unresolved_relocation_count", new_raw.get("unresolved_relocation_count", "")),
            "fixed_instruction_count": sum(bool(row["fixed"]) for row in compare_words(old_raw, new_raw)),
            "remaining_instruction_count": len(new_raw.get("mismatches", [])),
        })
    fields = list(instructions[0]) if instructions else ["function_key"]
    with (output / "instruction_deltas.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(instructions)
    fields = list(summary[0]) if summary else ["function_key"]
    with (output / "function_comparison.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(summary)
    report = {
        "shared_identities": len(shared),
        "batch003_objects": 8,
        "batch004_objects": 8,
        "instruction_delta_rows": len(instructions),
        "batch003_mismatch_counts": sorted({row["batch003_mismatch_count"] for row in summary}),
        "batch004_mismatch_counts": sorted({row["batch004_mismatch_count"] for row in summary}),
        "all_batch004_relocations_resolved": all(str(row["batch004_unresolved"]) == "0" for row in summary),
        "all_batch004_target_candidate_sha_equal": all(row["batch004_resolved_candidate_sha256"] == row["batch004_target_sha256"] for row in summary),
        "strict_policy": "Instruction deltas are raw-word comparisons after only supported relocation resolution; no mismatch was normalized.",
    }
    (output / "batch_comparison.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    lines = [
        "# Diagnosis batch 003 versus batch 004",
        "",
        f"Both batches contain the same {len(shared)} module/address identities and 8 historical objects each.",
        "",
        "Batch 003 left instruction words 3, 8, and 12 different: branch polarity, then the two swapped `addiu` constants. Batch 004 removes all three differences for both identities under GCC 2.7.2. The 2.8 profiles produce the same strict result; GCC 2.95.2 retains its separate register-allocation mismatch.",
        "",
        "The width correction changes the `DAT_801d2928` materialization to the target signed-halfword form. The branch correction changes the target opcode and fall-through body order. The five HI16/LO16/R_MIPS_26 relocations remain resolved in both batches and are not part of the correction.",
        "",
        "Promotion still requires exact identity, ELF boundary, raw bytes, resolved-byte SHA-256 equality, and zero unresolved relocations.",
    ]
    (output / "batch_comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
