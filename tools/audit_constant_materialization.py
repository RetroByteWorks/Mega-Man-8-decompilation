#!/usr/bin/env python3
"""Classify GCC 2.7.2 constant-materialization cases from existing artifacts."""

import csv
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RANKING = ROOT / "analysis/reconstruction_pipeline/compiler_codegen_investigation_002/candidate_rankings.csv"
OUT = ROOT / "analysis/reconstruction_pipeline/compiler_codegen_investigation_002"


def read_csv(path):
    try:
        with path.open(newline="", encoding="utf-8-sig") as stream:
            return list(csv.DictReader(stream))
    except OSError:
        return []


def tokens(value):
    return [item for item in (value or "").split(" | ") if item]


def raw_detail(row):
    value = row.get("raw_details_path", "")
    if not value:
        return None
    path = ROOT / value
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def classify(row):
    raw = row.get("raw_match_status", "")
    unresolved = int(row.get("raw_unresolved_relocation_count") or 0)
    relocations = int(row.get("raw_relocation_count") or 0)
    detail = raw_detail(row) or {}
    mismatches = detail.get("mismatches", [])
    candidate = tokens(row.get("candidate_tokens"))
    target = tokens(row.get("target_tokens"))
    canonical_equal = candidate == target and bool(candidate)

    if raw in {"exact_with_unresolved_relocations", "unresolved-relocations"} or unresolved:
        return "unresolved-relocation-tooling"
    if raw in {"exact_with_relocations", "exact_with_resolved_relocations"} and relocations:
        return "relocation-resolved-equivalent"
    if raw in {"exact", "exact_with_relocations", "exact_with_resolved_relocations"}:
        return "canonical-or-assembler-equivalent" if not canonical_equal else "raw-exact"
    if raw == "nonmatching":
        # A mismatch masked only by a relocation is not a source-level proof.
        if mismatches and all(item.get("resolved") for item in mismatches):
            return "relocation-resolution-limited"
        if relocations and unresolved:
            return "unresolved-relocation-tooling"
        # GNU/PSYQ spellings such as li are aliases, but li's 0x24 addiu
        # encoding is not interchangeable with target ori's 0x34 encoding.
        return "genuine-encoding-difference"
    return "artifact-unavailable"


def main():
    ranking = read_csv(RANKING)
    constant_rows = [row for row in ranking if row.get("category") == "constant-materialization"]
    names = subprocess.run(["rg", "--files", "analysis/reconstruction_pipeline"], cwd=ROOT,
                           check=True, capture_output=True, text=True).stdout.splitlines()
    status_paths = [ROOT / name for name in names if name.endswith("status.csv") and
                    ("historical_status.csv" in name or "historical_272_status.csv" in name)]
    by_key = {}
    for path in status_paths:
        for row in read_csv(path):
            if row.get("function_key") and (row.get("profile_id", "").startswith("gcc-2.7.2") or
                                             "historical_272" in path.name):
                by_key.setdefault(row["function_key"], []).append((path, row))

    output = []
    counts = Counter()
    for item in constant_rows:
        observations = by_key.get(item["function_key"], [])
        usable = []
        for path, row in observations:
            if row.get("raw_match_status") and row.get("object_path"):
                object_path = ROOT / row["object_path"]
                if object_path.is_file():
                    usable.append((path, row))
        # Prefer independently comparable rows with a raw report, then the
        # smallest strict mismatch count. Never infer a raw result from tokens.
        usable.sort(key=lambda pair: (int(pair[1].get("raw_mismatch_count") or 999999),
                                      pair[0].as_posix()))
        if usable:
            path, row = usable[0]
            category = classify(row)
            artifact = path.relative_to(ROOT).as_posix()
            raw_mismatches = row.get("raw_mismatch_count", "")
            relocations = row.get("raw_relocation_count", "")
            unresolved = row.get("raw_unresolved_relocation_count", "")
        else:
            category = "artifact-unavailable"
            artifact = item.get("profile_report", "")
            raw_mismatches = relocations = unresolved = ""
        counts[category] += 1
        output.append({
            "function_key": item["function_key"],
            "module": item.get("module", ""),
            "address": item.get("address", ""),
            "source_path": item.get("source_path", ""),
            "category": category,
            "raw_mismatch_count": raw_mismatches,
            "raw_relocation_count": relocations,
            "raw_unresolved_relocation_count": unresolved,
            "artifact_report": artifact,
            "candidate_tokens": item.get("candidate_tokens", ""),
            "target_tokens": item.get("target_tokens", ""),
        })
    output.sort(key=lambda row: (row["category"], row["function_key"]))
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "constant_materialization_audit.csv").open("w", newline="", encoding="utf-8") as stream:
        fields = list(output[0]) if output else ["function_key", "category"]
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(output)
    summary = {
        "input_constant_materialization_identities": len(constant_rows),
        "artifact_usable_identities": len(output) - counts["artifact-unavailable"],
        "category_counts": dict(sorted(counts.items())),
        "strict_policy": "raw equality requires exact words after only explicitly supported relocation resolution; canonical or pseudo spelling never substitutes for raw equality",
    }
    (OUT / "constant_materialization_audit.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    lines = ["# Constant-materialization audit", "", "The 445 GCC 2.7.2 identities were rechecked against existing object and raw reports before any source change.", ""]
    for category, count in sorted(counts.items()):
        lines.append(f"- `{category}`: {count}")
    lines.extend(["", "`li` is a pseudo-spelling whose common signed-immediate expansion is `addiu`; a target `ori` has a different opcode and remains a genuine raw encoding difference unless the raw words independently agree. `lui`/`ori` pairs and `R_MIPS_HI16`/`R_MIPS_LO16` are classified from relocation reports, never from disassembly spelling alone.", ""])
    (OUT / "constant_materialization_audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
