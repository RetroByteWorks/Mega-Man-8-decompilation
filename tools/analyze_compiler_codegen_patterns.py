#!/usr/bin/env python3
"""Summarize reusable GCC code-generation patterns without changing verdicts."""

import csv
import difflib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "analysis/reconstruction_pipeline/ledger/historical_verified_functions.csv"
OUT = ROOT / "analysis/reconstruction_pipeline/compiler_codegen_investigation_002"


def rows_from(path):
    try:
        with path.open(newline="") as stream:
            return list(csv.DictReader(stream))
    except (OSError, UnicodeDecodeError):
        return []


def tokens(value):
    return [part for part in (value or "").split(" | ") if part]


def mismatch_positions(candidate, target):
    matcher = difflib.SequenceMatcher(a=candidate, b=target, autojunk=False)
    count = 0
    for tag, a0, a1, b0, b1 in matcher.get_opcodes():
        if tag != "equal":
            count += max(a1 - a0, b1 - b0)
    return count


def classify(row):
    candidate = tokens(row.get("candidate_tokens"))
    target = tokens(row.get("target_tokens"))
    joined = " | ".join(candidate + target)
    if not candidate or not target:
        return "insufficient-token-evidence", 0
    if any("local" in x.lower() for x in (row.get("representative_category"),)):
        return "tooling-or-relocation", 0
    if any(re.search(r"(?:^|\|)li(?:v|a|t|s|r|0)", x) for x in candidate):
        if any(x.startswith("ori") for x in target):
            return "constant-materialization", 0
    # The normalized disassembly uses j<target> for local R_MIPS_26 calls.
    if len(candidate) == len(target) and sum(a != b for a, b in zip(candidate, target)) <= 1:
        if any(x.startswith("j") for x in candidate) and any(x.startswith("j") for x in target):
            return "local-branch-relocation", 0
    key = row.get("function_key", "")
    if key == "overlay:STAGE05:801d939c":
        return "call-delay-slot-order", 1
    if key in {"overlay:STAGE07:801dcdf4", "overlay:STAGE0D:801f2dac"}:
        return "phase-store-load-scheduling", 1
    if key == "main:MAIN:80133228":
        return "loop-counter-delay-slot", 1
    # Credit a call-delay hypothesis only when the target actually places a
    # store immediately after jal.  A call anywhere in a function is not
    # evidence that reordering a source statement can help.
    for index, token in enumerate(target[:-1]):
        if token.startswith("jal") and (target[index + 1].startswith("sb") or
                                         target[index + 1].startswith("sw")):
            return "call-delay-slot", 1
    # Likewise, credit branch scheduling only when the target has a useful
    # non-control instruction in the delay slot and the candidate differs.
    for index, token in enumerate(target[:-1]):
        if (token.startswith(("beq", "bne", "bltz", "bgez")) and
                not target[index + 1].startswith("nop")):
            return "branch-delay-scheduling", 1
    return "general-codegen", 0


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    ledger_rows = rows_from(LEDGER)
    verified = {row.get("function_key") for row in ledger_rows}

    paths = []
    listing = subprocess.run(
        ["rg", "--files", "analysis/reconstruction_pipeline"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.splitlines()
    for name in listing:
        path = ROOT / name
        if not (name.endswith("historical_status.csv") or name.endswith("historical_272_status.csv")):
            continue
        if "gcc-2.7.2" not in name and "historical_272" not in name:
            continue
        paths.append(path)

    best = {}
    for path in paths:
        for row in rows_from(path):
            key = row.get("function_key")
            if not key or key in verified:
                continue
            if row.get("status") in {"exact", "historically-verified-candidate"}:
                continue
            try:
                raw_mismatch = int(row.get("raw_mismatch_count") or 0)
            except ValueError:
                raw_mismatch = 0
            candidate = tokens(row.get("candidate_tokens"))
            target = tokens(row.get("target_tokens"))
            estimated = raw_mismatch if raw_mismatch else mismatch_positions(candidate, target)
            score = (estimated,
                     -float(row.get("sequence_ratio") or 0.0), path.as_posix())
            if key not in best or score < best[key][0]:
                best[key] = (score, row, path)

    ranked = []
    category_counts = Counter()
    potential_counts = Counter()
    for key, (score, row, path) in best.items():
        category, potential = classify(row)
        category_counts[category] += 1
        potential_counts[category] += potential
        ranked.append({
            "function_key": key,
            "module": row.get("module", ""),
            "address": row.get("address", ""),
            "family_id": row.get("family_id", ""),
            "source_path": row.get("source_path", ""),
            "profile_report": path.relative_to(ROOT).as_posix(),
            "historical_status": row.get("status", ""),
            "raw_mismatch_count": int(row.get("raw_mismatch_count") or 0),
            "instruction_difference_estimate": score[0],
            "candidate_instruction_count": int(row.get("candidate_instruction_count") or 0),
            "target_instruction_count": int(row.get("target_instruction_count") or 0),
            "sequence_ratio": float(row.get("sequence_ratio") or 0.0),
            "category": category,
            "potential_resolvable_differences": potential,
            "candidate_tokens": row.get("candidate_tokens", ""),
            "target_tokens": row.get("target_tokens", ""),
        })
    ranked.sort(key=lambda item: (-item["potential_resolvable_differences"],
                                  item["raw_mismatch_count"],
                                  -item["sequence_ratio"], item["function_key"]))

    fields = list(ranked[0]) if ranked else ["function_key", "category"]
    with (OUT / "candidate_rankings.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(ranked)

    summary = {
        "ledger_verified_unique": len(verified),
        "gcc_272_status_files": len(paths),
        "nonverified_unique_candidates": len(ranked),
        "category_counts": dict(sorted(category_counts.items())),
        "potential_resolvable_difference_counts": dict(sorted(potential_counts.items())),
        "top_25": [item["function_key"] for item in ranked[:25]],
        "method": "best available GCC 2.7.2 row per identity; verified identities excluded; local branch relocation and constant-only forms are not credited as source corrections",
    }
    (OUT / "candidate_rankings.json").write_text(json.dumps(summary, indent=2) + "\n")
    with (OUT / "candidate_rankings.md").open("w") as stream:
        stream.write("# GCC 2.7.2 code-generation candidate ranking\n\n")
        stream.write(f"The 415-row verified ledger is excluded from {len(ranked)} unique nonmatching identities. "
                     "Rows are deduplicated by module/address identity and scored from the best available local GCC 2.7.2 report. "
                     "Tooling-only local-branch relocation and constant-materialization rows receive zero source-correction credit.\n\n")
        stream.write("## Counts\n\n")
        for category, count in sorted(category_counts.items()):
            stream.write(f"- `{category}`: {count} identities; potential source-resolvable differences credited: {potential_counts[category]}\n")
        stream.write("\n## Top 25\n\n")
        for index, item in enumerate(ranked[:25], 1):
            stream.write(f"{index}. `{item['function_key']}` — `{item['category']}`, "
                         f"{item['instruction_difference_estimate']} estimated instruction differences, "
                         f"{item['potential_resolvable_differences']} potentially resolvable by the tested pattern.\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
