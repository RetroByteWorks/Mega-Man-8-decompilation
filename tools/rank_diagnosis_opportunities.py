#!/usr/bin/env python3
"""Rank remaining readable candidates by reusable instruction-level evidence."""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RANKINGS = ROOT / "analysis/reconstruction_pipeline/compiler_codegen_investigation_002/candidate_rankings.csv"
LEDGER = ROOT / "analysis/reconstruction_pipeline/ledger/historical_verified_functions.csv"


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


def base_key(value: str) -> str:
    return value.split(":variant:", 1)[0].split(":control:", 1)[0]


def classify(row: dict[str, str]) -> tuple[str, str]:
    target = row.get("target_tokens", "")
    candidate = row.get("candidate_tokens", "")
    combined = target + " " + candidate
    if ("jalr" in target or "jalr" in candidate) and ("sll" in combined or "lw" in combined):
        return "switch/jump-table dispatch", "indirect call/table address and index formation are both visible"
    if (
        re.search(r"\b(?:lh|lhu|lb|lbu|lw)", target)
        and re.search(r"\b(?:lh|lhu|lb|lbu|lw)", candidate)
        and any(value in target for value in ("0x291c", "0x2928", "0x574", "0x29a4", "0x29a0"))
    ):
        return "global/field width and signedness", "target and candidate expose a comparable memory access with an evidence-backed width/address discrepancy"
    if ("jal" in target or "jal" in candidate) and any(value in combined for value in ("movea0", "movea1", "movev0", "swa0", "swv0")):
        return "prototype/argument/return ABI", "call boundary and argument/return register preparation differ"
    if any(value in combined for value in ("sll", "sra", "srl")) and any(value in combined for value in ("addu", "addiu", "subu")):
        return "pointer arithmetic/array indexing", "shift/add/sub address formation is visible in both sequences"
    if combined.count("lw") >= 2 or combined.count("move") >= 2:
        return "register lifetime/temporary reuse", "repeated loads or temporary moves expose a lifetime/register decision"
    if any(value in combined for value in ("beq", "bne", "bgez", "bltz")) and any(value in combined for value in ("j", "jal")):
        return "loop/branch/delay scheduling", "branch and control-transfer ordering are directly observable"
    return "other evidence-backed codegen", "readable source and ordered token differences remain available for manual diagnosis"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--limit", type=int, default=50)
    parser.add_argument("--per-category-cap", type=int, default=10)
    parser.add_argument("--exclude-manifest", action="append", type=Path, default=[])
    args = parser.parse_args()
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)

    excluded = {base_key(row.get("function_key", "")) for row in read_csv(LEDGER)}
    for path in args.exclude_manifest:
        if not path.is_file():
            continue
        for row in read_csv(path):
            excluded.add(base_key(row.get("function_key", "")))
            excluded.add(base_key(row.get("base_function_key", "")))

    candidates = []
    for row in read_csv(RANKINGS):
        key = base_key(row.get("function_key", ""))
        source = ROOT / row.get("source_path", "")
        if key in excluded or not source.is_file():
            continue
        if row.get("category") in {"constant-materialization", "insufficient-token-evidence", "local-branch-relocation"}:
            continue
        try:
            mismatch = int(row.get("raw_mismatch_count", "-1"))
            difference = int(row.get("instruction_difference_estimate", "99"))
            candidate_count = int(row.get("candidate_instruction_count", "-1"))
            target_count = int(row.get("target_instruction_count", "-2"))
        except ValueError:
            continue
        if mismatch < 0 or mismatch > 8 or difference > 14:
            continue
        category, evidence = classify(row)
        source_text = source.read_text(encoding="utf-8", errors="ignore")
        source_lines = len(source_text.splitlines())
        equal_count = candidate_count == target_count
        strength = 4
        if mismatch <= 3:
            strength += 3
        if difference <= 4:
            strength += 2
        if equal_count:
            strength += 2
        if source_text and source_lines < 180:
            strength += 1
        difficulty = "low" if mismatch <= 2 and difference <= 4 else "medium" if mismatch <= 5 and difference <= 8 else "high"
        difficulty_penalty = {"low": 0, "medium": 4, "high": 9}[difficulty]
        candidates.append({
            **row,
            "base_function_key": key,
            "opportunity_category": category,
            "evidence_basis": evidence,
            "evidence_strength": strength,
            "recurrence_placeholder": 0,
            "estimated_difficulty": difficulty,
            "instruction_count_equal": str(equal_count).lower(),
            "potential_reuse": 0,
            "diagnosis_score": 0,
            "source_readable": "true",
            "_difficulty_penalty": difficulty_penalty,
        })

    recurrence = Counter(row["opportunity_category"] for row in candidates)
    for row in candidates:
        row["recurrence"] = recurrence[row["opportunity_category"]]
        row["potential_reuse"] = min(20, recurrence[row["opportunity_category"]])
        row["recurrence_placeholder"] = recurrence[row["opportunity_category"]]
        row["diagnosis_score"] = (
            row["evidence_strength"] * 10
            + min(20, recurrence[row["opportunity_category"]])
            - row["_difficulty_penalty"]
            - int(row["raw_mismatch_count"])
        )
    candidates.sort(key=lambda row: (-int(row["diagnosis_score"]), -int(row["evidence_strength"]), int(row["raw_mismatch_count"]), row["function_key"]))

    # Keep the top ranked evidence from at least five categories when available,
    # then fill the remaining slots globally. This is ranking, not promotion.
    selected = []
    used = set()
    for category in sorted(recurrence, key=lambda value: (-recurrence[value], value)):
        first = next((row for row in candidates if row["opportunity_category"] == category), None)
        if first and first["function_key"] not in used:
            selected.append(first)
            used.add(first["function_key"])
    selected_counts = Counter(row["opportunity_category"] for row in selected)
    for row in candidates:
        if len(selected) >= max(1, args.limit):
            break
        if row["function_key"] in used:
            continue
        if selected_counts[row["opportunity_category"]] >= max(1, args.per_category_cap):
            continue
        selected.append(row)
        used.add(row["function_key"])
        selected_counts[row["opportunity_category"]] += 1
    selected = selected[:max(1, args.limit)]
    for index, row in enumerate(selected, 1):
        row["rank"] = index
        row.pop("_difficulty_penalty", None)
    write_csv(output / "opportunity_inventory.csv", selected)
    summary = {
        "eligible_candidates_scanned": len(candidates),
        "selected_candidates": len(selected),
        "selected_categories": dict(Counter(row["opportunity_category"] for row in selected)),
        "recurrence_by_category": dict(sorted(recurrence.items())),
        "selection_policy": "Readable C, nonconstant/nontooling evidence, raw mismatch <=8, instruction-difference estimate <=14, recurrence and reusable source evidence ranked; no source is promoted by ranking.",
    }
    (output / "opportunity_inventory.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    md = [
        "# Remaining diagnosis opportunity inventory",
        "",
        f"Scanned {len(candidates)} eligible readable candidates after excluding the 426-row ledger and active queues. Selected {len(selected)} ranked candidates across {len(summary['selected_categories'])} evidence categories.",
        "",
    ]
    for category, count in sorted(summary["selected_categories"].items(), key=lambda item: (-item[1], item[0])):
        md.append(f"- `{category}`: {count} selected; recurrence in eligible inventory `{recurrence[category]}`.")
    md.extend(["", "Ranking is diagnostic only. Constant-materialization bulk generation, unresolved-relocation rows, and insufficient-token rows were excluded."])
    (output / "opportunity_inventory.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
