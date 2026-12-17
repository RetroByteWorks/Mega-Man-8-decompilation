#!/usr/bin/env python3
"""Evidence-based triage for the nonmatching subsystem-simple-object-006 rows.

This report is deliberately a triage aid, not a matcher.  It consumes the
completed historical rows and independent raw audit, keeps all profile
observations, and emits multi-label evidence without promoting any source.
"""

import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path


PROFILES = (
    "gcc-2.7.2-psx-o2-g0",
    "gcc-2.8.0-psx-o2-g0",
    "gcc-2.8.1-psx-o2-g0",
    "gcc-2.95.2-psx-o2-g0",
)
MEMORY_OPS = {"lw", "lh", "lhu", "lb", "lbu", "sw", "sh", "sb"}
CONTROL_OPS = {"beq", "bne", "bgez", "bgtz", "blez", "bltz", "jal", "jalr", "jr", "j"}


def csv_rows(path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def tokens(value):
    return [item.strip() for item in value.split("|") if item.strip()]


def op_token(value):
    # The historical token printer concatenates the mnemonic and operands.
    # These prefixes are sufficient for classification and are never used for
    # an equality decision.
    for prefix in (
        "addiu", "ori", "lui", "lw", "lh", "lhu", "lb", "lbu", "sw",
        "sh", "sb", "sll", "srl", "sra", "slt", "slti", "addu", "subu",
        "and", "or", "xor", "move", "clear", "li", "jalr", "jal", "jr", "beq",
        "bne", "bgez", "bgtz", "blez", "bltz", "j", "nop", "mult", "div",
    ):
        if value.startswith(prefix):
            return prefix
    return value.split(",", 1)[0]


def parse_register_counts(value):
    try:
        return json.loads(value or "{}")
    except json.JSONDecodeError:
        return {}


def audit_by_key(rows):
    result = defaultdict(list)
    for row in rows:
        result[row["function_key"]].append(row)
    return result


def profile_evidence(row, raw):
    target = tokens(row["target_tokens"])
    candidate = tokens(row["candidate_tokens"])
    labels = set()
    evidence = []

    if row["register_allocation_match"].lower() != "true":
        labels.add("register-allocation-and-scheduling")
        evidence.append("preferred profile register-allocation flag is false")

    target_ops = [op_token(item) for item in target]
    candidate_ops = [op_token(item) for item in candidate]
    if len(target) != len(candidate):
        labels.add("control-flow-difference")
        evidence.append("target/candidate instruction counts differ")

    mismatch_words = []
    if raw:
        mismatch_words = raw.get("mismatches", [])
    if mismatch_words:
        same_opcode_immediates = 0
        for item in mismatch_words:
            target_word = int(item["target"], 16)
            candidate_word = int(item["candidate"], 16)
            if (target_word & 0xfc000000) == (candidate_word & 0xfc000000):
                same_opcode_immediates += 1
        if same_opcode_immediates:
            labels.add("incorrect-constants-or-call-targets")
            evidence.append("mismatch words retain opcode class but change immediate/target bits")

    target_control = [item for item in target_ops if item in CONTROL_OPS]
    candidate_control = [item for item in candidate_ops if item in CONTROL_OPS]
    if target_control != candidate_control:
        labels.add("control-flow-difference")
        evidence.append("branch/jump/return opcode sequence differs")

    target_memory = [item for item in target if op_token(item) in MEMORY_OPS]
    candidate_memory = [item for item in candidate if op_token(item) in MEMORY_OPS]
    if [op_token(item) for item in target_memory] != [op_token(item) for item in candidate_memory]:
        labels.add("structure-layout-discrepancy")
        evidence.append("memory access width sequence differs")
    elif any(left != right for left, right in zip(target_memory, candidate_memory)):
        labels.add("structure-layout-discrepancy")
        evidence.append("memory access base/offset differs at an aligned access")

    # The recurring ori-vs-li/addiu form is a source-level constant typing
    # signal, even when the raw mismatch mask does not preserve an opcode.
    if any(item.startswith("ori") for item in target) and any(item.startswith("li") for item in candidate):
        labels.add("incorrect-constants-or-call-targets")
        evidence.append("target uses ori zero materialization where candidate uses li/addiu")

    if row["calling_convention_match"].lower() != "true":
        labels.add("incorrect-function-signatures-or-types")
        evidence.append("profile calling-convention flag is false")

    return labels, evidence


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--queue", type=Path, required=True)
    parser.add_argument("--results-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    queue = {row["function_key"]: row for row in csv_rows(args.queue)}
    profile_rows = {}
    for profile in PROFILES:
        profile_rows[profile] = {
            row["function_key"]: row
            for row in csv_rows(args.results_dir / "profiles" / profile / "historical_status.csv")
        }
    audit_rows = audit_by_key(csv_rows(args.results_dir / "independent_sha_boundary_audit.csv"))

    nonmatching = []
    for key, queue_row in queue.items():
        preferred = profile_rows[PROFILES[0]][key]
        if any(
            row["raw_match_status"] == "exact_with_resolved_relocations"
            for row in (profile_rows[profile][key] for profile in PROFILES)
        ):
            continue

        labels, evidence = profile_evidence(
            preferred,
            json.loads((args.results_dir / "raw" / PROFILES[0] /
                        ("overlay__%s__%s.json" %
                         (preferred["module"], preferred["address"].removeprefix("0x")))).read_text())
            if (args.results_dir / "raw" / PROFILES[0] /
                ("overlay__%s__%s.json" %
                 (preferred["module"], preferred["address"].removeprefix("0x")))).exists()
            else None,
        )

        audits = audit_rows[key]
        if any(row["relocations_ok"].lower() != "true" for row in audits):
            labels.add("relocation-resolution-limitation")
            evidence.append("independent audit cannot fully validate one or more relocation fields")

        profile_variation = any(
            (profile_rows[profile][key]["candidate_tokens"] != preferred["candidate_tokens"] or
             profile_rows[profile][key]["candidate_instruction_count"] != preferred["candidate_instruction_count"] or
             profile_rows[profile][key]["calling_convention_match"] != preferred["calling_convention_match"])
            for profile in PROFILES[1:]
        )
        if profile_variation:
            labels.add("compiler-configuration-difference")
            evidence.append("historical profiles vary in emitted sequence, boundary, or ABI flags")

        source = Path(queue_row["matrix_source_path"])
        source_text = source.read_text(errors="replace") if source.exists() else ""
        if "DAT_801b296e" in source_text or "DAT_80158f5c" in source_text:
            labels.add("incorrect-function-signatures-or-types")
            labels.add("structure-layout-discrepancy")
            evidence.append("absolute/global declaration type does not reproduce target byte/halfword access")
        if "u8 *" in source_text or "u16 *" in source_text:
            labels.add("incorrect-function-signatures-or-types")
            evidence.append("pointer width/signedness is a live source-model variable")

        priority = "defer"
        if "F0187" == queue_row.get("family_id"):
            priority = "high-confidence-constant-correction"
            evidence.append("eight-member family shares the -0x5bfff threshold; target evidence indicates -0x5c000")
        elif "incorrect-constants-or-call-targets" in labels and len(labels) <= 3:
            priority = "high-confidence-constant-family"
        elif "relocation-resolution-limitation" in labels and len(labels) == 2:
            priority = "relocation-control-only"

        nonmatching.append({
            "function_key": key,
            "module": queue_row["module"],
            "address": queue_row["address"],
            "family_id": queue_row.get("family_id", ""),
            "source": queue_row["matrix_source_path"],
            "labels": ";".join(sorted(labels)),
            "preferred_profile": PROFILES[0],
            "preferred_raw_mismatch_count": preferred["raw_mismatch_count"],
            "preferred_relocation_count": preferred["raw_relocation_count"],
            "preferred_target_instruction_count": preferred["target_instruction_count"],
            "preferred_candidate_instruction_count": preferred["candidate_instruction_count"],
            "preferred_register_allocation_match": preferred["register_allocation_match"],
            "preferred_calling_convention_match": preferred["calling_convention_match"],
            "audit_relocation_failures": str(sum(row["relocations_ok"].lower() != "true" for row in audits)),
            "audit_boundary_failures": str(sum(row["identity_and_boundary_ok"].lower() != "true" for row in audits)),
            "evidence": " | ".join(dict.fromkeys(evidence)),
            "correction_priority": priority,
            "next_action": "correct-and-queue" if priority.startswith("high-confidence") else "retain-and-defer",
        })

    args.output_dir.mkdir(parents=True, exist_ok=True)
    fieldnames = list(nonmatching[0]) if nonmatching else ["function_key"]
    with (args.output_dir / "nonmatching_classification.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(sorted(nonmatching, key=lambda row: (row["family_id"], row["function_key"])))

    label_counts = Counter()
    family_counts = defaultdict(Counter)
    priority_counts = Counter()
    for row in nonmatching:
        for label in filter(None, row["labels"].split(";")):
            label_counts[label] += 1
            family_counts[row["family_id"]][label] += 1
        priority_counts[row["correction_priority"]] += 1

    summary = {
        "queue": str(args.queue),
        "candidate_count": len(queue),
        "verified_excluded": len(queue) - len(nonmatching),
        "nonmatching_candidate_count": len(nonmatching),
        "label_counts_multi_label": dict(sorted(label_counts.items())),
        "priority_counts": dict(sorted(priority_counts.items())),
        "family_label_counts": {key: dict(sorted(value.items())) for key, value in sorted(family_counts.items())},
        "interpretation": {
            "stack_frame_match": "not used; target stack metadata is unavailable for this queue",
            "labels": "multi-label evidence triage, not an exact-match decision",
            "relocations": "relocation-resolution-limitation never promotes a candidate",
            "compiler_configuration": "profile variation is retained as a compiler/backend signal",
        },
    }
    (args.output_dir / "nonmatching_classification.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
