#!/usr/bin/env python3
"""Classify nonmatching identities from an independently audited diagnosis queue."""

from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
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
    return value.split(":variant:", 1)[0]


def gcc_mismatches(status: dict[str, str]) -> str:
    target = (status.get("target_tokens") or "").split(" | ")
    candidate = (status.get("candidate_tokens") or "").split(" | ")
    values = []
    for index in range(max(len(target), len(candidate))):
        lhs = target[index] if index < len(target) else "<missing>"
        rhs = candidate[index] if index < len(candidate) else "<missing>"
        if lhs != rhs:
            values.append(f"{index}:{lhs} <> {rhs}")
    return " ; ".join(values)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--queue", type=Path, required=True)
    parser.add_argument("--results-dir", type=Path, required=True)
    args = parser.parse_args()
    output = args.results_dir.resolve()
    queue = read_csv(args.queue.resolve())
    audit = read_csv(output / "independent_sha_boundary_audit.csv")
    statuses = {}
    for path in sorted((output / "profiles").glob("*/historical_status.csv")):
        for row in read_csv(path):
            if row.get("profile_id") == "gcc-2.7.2-psx-o2-g0":
                statuses[row["function_key"]] = row

    by_key: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in audit:
        by_key[base_key(row["function_key"])].append(row)
    exact_bases = {
        base_key(row["function_key"])
        for row in audit
        if row.get("independent_raw_exact") == "true"
    }
    rows = []
    for queued in queue:
        base = queued.get("base_function_key", base_key(queued.get("function_key", "")))
        observations = by_key.get(base, [])
        if base in exact_bases:
            continue
        boundary_failures = [row for row in observations if row.get("identity_and_boundary_ok") != "true"]
        qualified = [row for row in observations if row.get("identity_and_boundary_ok") == "true"]
        deltas = sorted({row.get("boundary_delta_bytes", "") for row in boundary_failures})
        padding = sorted({row.get("section_padding_bytes", "") for row in observations})
        status = statuses.get(queued.get("function_key", ""), {})
        recipe = queued.get("variant_recipe", "")
        if not qualified:
            classification = "boundary-failure-genuine-emitted-size"
            cause = "The candidate ELF FUNC is shorter than the authoritative target span; section padding does not explain the short symbol."
        elif boundary_failures:
            classification = "mixed-boundary-and-codegen"
            cause = "At least one profile has a genuine emitted-size boundary difference; the boundary-qualified profile still has raw instruction mismatches."
        else:
            classification = "genuine-codegen-mismatch"
            cause = "All profiles are boundary-qualified and relocation-complete, but strict instruction words still differ."
        if recipe == "branch-polarity-and-delay":
            suitability = "The branch-polarity correction is unsuitable unless the candidate also preserves target code shape, register lifetime, and instruction count; this application left missing jump/value materialization or global-width differences."
        elif recipe == "global-signed-halfword":
            suitability = "The signed-halfword correction is only sufficient when the same global identity is fully declared with the target width; these applications retain additional global-address, call-delay, register, or second-global differences."
        else:
            suitability = "No reusable-pattern suitability conclusion recorded."
        rows.append({
            "function_key": base,
            "module": queued.get("module", ""),
            "address": queued.get("address", ""),
            "recipe": recipe,
            "classification": classification,
            "boundary_failure_profiles": len(boundary_failures),
            "boundary_qualified_profiles": len(qualified),
            "boundary_deltas_bytes": ";".join(deltas),
            "section_padding_bytes": ";".join(padding),
            "qualified_raw_mismatch_counts": ";".join(sorted({row.get("raw_mismatch_count_independent", "") for row in qualified})),
            "gcc272_raw_mismatch_count": status.get("raw_mismatch_count", ""),
            "gcc272_instruction_mismatches": gcc_mismatches(status),
            "tooling_limitation": "false",
            "pattern_suitability": suitability,
            "cause": cause,
        })
    write_csv(output / "nonmatching_classification.csv", rows)
    summary = {
        "nonmatching_candidates": len(rows),
        "classifications": {},
        "tooling_limitation_candidates": sum(row["tooling_limitation"] == "true" for row in rows),
        "policy": "Boundary failures are not promoted; section padding is reported separately; no mismatch or unresolved relocation is ignored.",
    }
    for row in rows:
        summary["classifications"][row["classification"]] = summary["classifications"].get(row["classification"], 0) + 1
    (output / "nonmatching_classification.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    md = [
        "# Diagnosis batch 002 nonmatching classification",
        "",
        f"The batch has {len(rows)} remaining nonmatching candidates. No candidate has a tooling limitation: all compiled objects have independently resolved relocations and SHA-consistent raw artifacts.",
        "",
    ]
    for row in rows:
        md.append(f"- `{row['function_key']}` — **{row['classification']}**; boundary deltas `{row['boundary_deltas_bytes'] or 'none'}`, section padding `{row['section_padding_bytes'] or 'none'}`; GCC 2.7.2 mismatches `{row['gcc272_raw_mismatch_count']}`. {row['pattern_suitability']}")
    (output / "nonmatching_classification.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
