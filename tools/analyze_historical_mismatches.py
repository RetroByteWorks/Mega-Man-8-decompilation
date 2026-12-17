#!/usr/bin/env python3
"""Emit instruction-level evidence for an existing historical result set."""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def tokens(value: str) -> list[str]:
    return [item.strip() for item in value.split("|") if item.strip()]


def first_token_difference(target: list[str], candidate: list[str]) -> tuple[int, str, str]:
    limit = min(len(target), len(candidate))
    for index in range(limit):
        if target[index] != candidate[index]:
            return index, target[index], candidate[index]
    return limit, target[limit] if len(target) > limit else "", candidate[limit] if len(candidate) > limit else ""


def offsets(value: str) -> list[str]:
    return sorted(set(re.findall(r"(?:^|,)\s*(-?0x[0-9a-f]+|-?[0-9]+)\(", value.lower())))


def mismatch_categories(target_token: str, candidate_token: str, row: dict[str, str]) -> list[str]:
    categories: list[str] = []
    if row.get("register_allocation_match") == "false":
        categories.append("register-allocation")
    if row.get("branch_delay_slot_match") == "false":
        categories.append("delay-slot-scheduling")
    if row.get("calling_convention_match") == "false":
        categories.append("signature-abi")
    if target_token and candidate_token:
        target_op = target_token.split(",", 1)[0]
        candidate_op = candidate_token.split(",", 1)[0]
        if {target_op, candidate_op} & {"lb", "lbu", "lh", "lhu", "lw", "sb", "sh", "sw"}:
            if target_op != candidate_op:
                categories.append("signedness-width")
        if target_op != candidate_op and {target_op, candidate_op} & {"ori", "andi", "addiu", "addiu", "li"}:
            categories.append("constant-materialization")
        if target_op in {"beq", "bne", "beqz", "bnez", "j", "jal", "jalr", "jr"} or candidate_op in {"beq", "bne", "beqz", "bnez", "j", "jal", "jalr", "jr"}:
            if target_op != candidate_op:
                categories.append("control-flow")
        if re.search(r"-?0x[0-9a-f]+|\b\d+\b", target_token) and re.search(r"-?0x[0-9a-f]+|\b\d+\b", candidate_token):
            if target_token != candidate_token:
                categories.append("constant-expression-order")
    if not categories:
        categories.append("instruction-scheduling-or-expression-order")
    return sorted(set(categories))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results-dir", type=Path, required=True)
    parser.add_argument("--profile", default="gcc-2.7.2-psx-o2-g0")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    status_path = args.results_dir / "profiles" / args.profile / "historical_status.csv"
    rows = read_csv(status_path)
    output = []
    for row in rows:
        target = tokens(row.get("target_tokens", ""))
        candidate = tokens(row.get("candidate_tokens", ""))
        index, target_token, candidate_token = first_token_difference(target, candidate)
        raw_path = Path(row["raw_details_path"])
        raw = json.loads(raw_path.read_text(encoding="utf-8")) if raw_path.is_file() else {}
        categories = mismatch_categories(target_token, candidate_token, row)
        output.append({
            "function_key": row["function_key"],
            "module": row["module"],
            "address": row["address"],
            "profile_id": row["profile_id"],
            "historical_status": row["status"],
            "raw_match_status": row.get("raw_match_status", ""),
            "raw_mismatch_count": row.get("raw_mismatch_count", ""),
            "raw_relocation_count": row.get("raw_relocation_count", ""),
            "raw_unresolved_relocation_count": row.get("raw_unresolved_relocation_count", ""),
            "sequence_ratio": row.get("sequence_ratio", ""),
            "first_difference_index": str(index),
            "target_first_token": target_token,
            "candidate_first_token": candidate_token,
            "target_instruction_count": row.get("target_instruction_count", ""),
            "candidate_instruction_count": row.get("candidate_instruction_count", ""),
            "register_allocation_match": row.get("register_allocation_match", ""),
            "branch_delay_slot_match": row.get("branch_delay_slot_match", ""),
            "calling_convention_match": row.get("calling_convention_match", ""),
            "candidate_offsets": ";".join(offsets(row.get("candidate_tokens", ""))),
            "target_offsets": ";".join(offsets(row.get("target_tokens", ""))),
            "mismatch_categories": ";".join(categories),
            "raw_mismatches": json.dumps(raw.get("mismatches", []), sort_keys=True),
            "source_path": row["source_path"],
        })
    output.sort(key=lambda row: (int(row["raw_mismatch_count"] or 999999), -float(row["sequence_ratio"] or 0), row["function_key"]))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as stream:
        fields = list(output[0]) if output else []
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(output)
    print(json.dumps({"profile": args.profile, "rows": len(output), "output": str(args.output)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
