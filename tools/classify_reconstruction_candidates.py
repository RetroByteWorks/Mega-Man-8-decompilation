#!/usr/bin/env python3
"""Classify and select simple unidentified MM8 functions.

This is a read-only consumer of the existing fingerprint/export inventories. It
does not change Ghidra projects, binaries, or exported C/assembly files.
"""

from __future__ import annotations

import argparse
import csv
import re
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FINGERPRINTS = ROOT / "analysis" / "overlay_comparison" / "function_fingerprints.csv"
FAMILIES = ROOT / "analysis" / "overlay_comparison" / "function_families.csv"
OUT = ROOT / "analysis" / "reconstruction_pipeline"
ASM_LINE = re.compile(r"^\s*([0-9a-fA-F]{8})\s+(.+?)\s*$")
ADDRESS = re.compile(r"(?<![A-Za-z0-9_])(?:0x)?[0-9a-fA-F]{6,8}(?![A-Za-z0-9_])")
CALL_OPS = {"jal", "jalr", "bal", "bgezal", "bltzal"}
BRANCH_OPS = {"beq", "bne", "beql", "bnel", "beqz", "bnez", "bgez", "bgtz", "blez", "bltz", "bgezal", "bltzal", "b", "bal", "j", "jal"}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def asm_path(row: dict[str, str]) -> Path:
    address = row["address"].lower().removeprefix("0x")
    if row["source"] == "main":
        return ROOT / "exports" / "asm" / f"{address}.asm"
    return ROOT / "overlay_exports-production" / row["module"] / "asm" / f"{address}.asm"


def c_path(row: dict[str, str]) -> Path:
    address = row["address"].lower().removeprefix("0x")
    if row["source"] == "main":
        return ROOT / "exports" / "c" / f"{address}.c"
    return ROOT / "overlay_exports-production" / row["module"] / "c" / f"{address}.c"


def parse_asm(path: Path, function_address: int) -> tuple[int, int, int, int, int, int, int]:
    instructions = branches = calls = loads = stores = dependencies = 0
    if not path.is_file():
        return (0, 0, 0, 0, 0, 0, 0)
    seen_dependencies: set[int] = set()
    for line in path.read_text(errors="ignore").splitlines():
        match = ASM_LINE.match(line)
        if not match:
            continue
        instructions += 1
        text = match.group(2).strip().lower()
        parts = text.split(None, 1)
        op = parts[0].lstrip("_")
        operands = parts[1] if len(parts) > 1 else ""
        if op in BRANCH_OPS or op in {"jr", "jalr"}:
            branches += 1
        if op in CALL_OPS:
            calls += 1
        if op.startswith("l") and op not in {"lui", "li"}:
            loads += 1
        if op.startswith("s") and op not in {"sll", "srl", "sra", "slt", "slti"}:
            stores += 1
        for token in ADDRESS.findall(operands):
            value_text = token.lower().removeprefix("0x")
            try:
                value = int(value_text, 16)
            except ValueError:
                continue
            if 0x80000000 <= value <= 0x80FFFFFF and value != function_address:
                seen_dependencies.add(value)
    dependencies = len(seen_dependencies)
    return (instructions, branches, calls, loads, stores, dependencies, instructions + branches + calls + loads + stores + dependencies)


def c_dependencies(path: Path) -> int:
    if not path.is_file():
        return 0
    text = path.read_text(errors="ignore")
    names = set(re.findall(r"\b(?:FUN_|func_0x|DAT_|PTR_|UNK_)[A-Za-z0-9_]+", text))
    return len(names)


def is_unidentified(row: dict[str, str]) -> bool:
    classification = row.get("classification", "")
    return classification in {"", "unidentified_game"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--top", type=int, default=100)
    parser.add_argument("--pilot", type=int, default=10)
    args = parser.parse_args()

    fingerprints = read_csv(FINGERPRINTS)
    family_rows = read_csv(FAMILIES)
    family_sizes = {row["family_id"]: int(row["member_count"]) for row in family_rows}
    rows: list[dict[str, object]] = []
    for source_row in fingerprints:
        if not is_unidentified(source_row):
            continue
        instruction_count = int(source_row.get("instruction_count") or 0)
        if instruction_count <= 0:
            continue
        address = int(source_row["address"], 16)
        # The fingerprint inventory already contains the expensive-to-count
        # instruction/control-flow/memory metrics. Use call_count as a
        # dependency lower bound for the whole corpus, then refine only a
        # bounded shortlist by opening C/ASM files. This keeps the classifier
        # usable on Windows/WSL filesystems with high per-file open latency.
        instructions = int(source_row.get("instruction_count") or 0)
        branches = int(source_row.get("branch_count") or 0)
        calls = int(source_row.get("call_count") or 0)
        loads = int(source_row.get("load_count") or 0)
        stores = int(source_row.get("store_count") or 0)
        asm_deps = calls
        c_deps = 0
        dependencies = asm_deps
        family_id = source_row.get("family_id", "")
        # Lower is simpler. Call and branch structure are weighted more heavily
        # than data movement because they are the main sources of reconstruction
        # ambiguity. Family size is retained as metadata, not a penalty.
        complexity = (
            instructions
            + branches * 2
            + calls * 3
            + (loads + stores) * 0.5
            + dependencies * 0.25
        )
        rows.append({
            "function_key": source_row["function_key"],
            "source": source_row["source"],
            "module": source_row["module"],
            "address": source_row["address"],
            "name": source_row["name"],
            "classification": source_row.get("classification", ""),
            "family_id": family_id,
            "family_size": family_sizes.get(family_id, 1),
            "instruction_count": instructions,
            "branch_count": branches,
            "call_count": calls,
            "load_count": loads,
            "store_count": stores,
            "dependency_count": dependencies,
            "c_dependency_count": c_deps,
            "complexity_score": f"{complexity:.2f}",
            "assembly_path": str(asm_path(source_row).relative_to(ROOT)),
            "c_export_path": str(c_path(source_row).relative_to(ROOT)),
            "status": "unreconstructed",
        })

    rows.sort(key=lambda row: (
        float(row["complexity_score"]),
        int(row["instruction_count"]),
        row["function_key"],
    ))
    # Refine only a bounded prefix. The prefix is deliberately larger than the
    # requested result so dependency counts can reorder nearby candidates.
    refine_limit = min(len(rows), max(args.top * 3, args.pilot * 10, 300))
    for row in rows[:refine_limit]:
        source_row = {
            "source": row["source"],
            "module": row["module"],
            "address": row["address"],
        }
        address = int(str(row["address"]), 16)
        _, _, _, _, _, asm_deps, _ = parse_asm(asm_path(source_row), address)
        c_deps = c_dependencies(c_path(source_row))
        row["dependency_count"] = asm_deps + c_deps
        row["c_dependency_count"] = c_deps
        row["complexity_score"] = f"{int(row['instruction_count']) + int(row['branch_count']) * 2 + int(row['call_count']) * 3 + (int(row['load_count']) + int(row['store_count'])) * 0.5 + (asm_deps + c_deps) * 0.25:.2f}"
    rows.sort(key=lambda row: (float(row["complexity_score"]), int(row["instruction_count"]), row["function_key"]))
    top_rows = rows[: args.top]
    pilot_rows = [dict(row) for row in top_rows[: args.pilot]]
    for index, row in enumerate(top_rows, 1):
        row["rank"] = index
        row["candidate_group"] = row["family_id"] or row["function_key"]
    for index, row in enumerate(pilot_rows, 1):
        row["pilot_rank"] = index

    fields = [
        "rank", "function_key", "source", "module", "address", "name",
        "classification", "family_id", "family_size", "candidate_group",
        "instruction_count", "branch_count", "call_count", "load_count",
        "store_count", "dependency_count", "c_dependency_count",
        "complexity_score", "assembly_path", "c_export_path", "status",
    ]
    for row in rows:
        row.setdefault("rank", "")
        row.setdefault("candidate_group", row["family_id"] or row["function_key"])
    write_csv(OUT / "function_complexity.csv", rows, fields)
    write_csv(OUT / "top100_reconstruction_candidates.csv", top_rows, fields)
    pilot_fields = ["pilot_rank"] + [field for field in fields if field != "rank"]
    write_csv(OUT / "pilot10_manifest.csv", pilot_rows, pilot_fields)

    groups: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in top_rows:
        groups[str(row["candidate_group"])].append(row)
    group_rows = []
    for group, members in sorted(groups.items()):
        group_rows.append({
            "candidate_group": group,
            "family_id": members[0]["family_id"],
            "member_count_in_top100": len(members),
            "all_family_members": members[0]["family_size"],
            "representative": members[0]["function_key"],
            "members": ";".join(str(member["function_key"]) for member in members),
            "status": "unreconstructed",
        })
    write_csv(OUT / "candidate_groups.csv", group_rows, ["candidate_group", "family_id", "member_count_in_top100", "all_family_members", "representative", "members", "status"])

    print(f"eligible unidentified functions: {len(rows)}")
    print(f"top candidates: {len(top_rows)}")
    print(f"pilot candidates: {len(pilot_rows)}")
    print("pilot:")
    for row in pilot_rows:
        print(f"  {row['function_key']} score={row['complexity_score']} instructions={row['instruction_count']} family={row['family_id'] or '-'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
