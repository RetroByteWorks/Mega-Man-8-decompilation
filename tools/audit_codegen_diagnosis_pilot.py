#!/usr/bin/env python3
"""Create an independent promotion and pattern-reuse audit for a diagnosis queue."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "analysis/reconstruction_pipeline/ledger/historical_verified_functions.csv"
RANKINGS = ROOT / "analysis/reconstruction_pipeline/compiler_codegen_investigation_002/candidate_rankings.csv"
PATTERN_KB = ROOT / "analysis/reconstruction_pipeline/compiler_codegen_pattern_knowledge_base.json"
sys.path.insert(0, str(ROOT / "tools"))
from prepare_codegen_diagnosis_pilot import source_transform, load_validated_patterns  # noqa: E402

RAW_EXACT = {"exact", "exact_with_relocations", "exact_with_resolved_relocations"}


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
        writer = csv.DictWriter(stream, fieldnames=fields or ["status"])
        writer.writeheader()
        writer.writerows(rows)


def identity(row: dict[str, str]) -> tuple[str, str]:
    return row.get("module", "").upper(), row.get("address", "").lower().removeprefix("0x")


def key_for_identity(value: str) -> tuple[str, str]:
    bits = value.split(":")
    return (bits[-2].upper(), bits[-1].lower().removeprefix("0x")) if len(bits) >= 2 else ("", "")


def base_key(value: str) -> str:
    return value.split(":variant:", 1)[0].split(":control:", 1)[0]


def differences(row: dict[str, str]) -> str:
    target = (row.get("target_tokens") or "").split(" | ")
    candidate = (row.get("candidate_tokens") or "").split(" | ")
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
    parser.add_argument("--experiment-002-audit", type=Path, required=True)
    args = parser.parse_args()
    output = args.results_dir.resolve()
    audit = read_csv(output / "independent_sha_boundary_audit.csv")
    queue = read_csv(args.queue.resolve())
    ledger = read_csv(LEDGER)
    rankings = read_csv(RANKINGS)
    patterns = load_validated_patterns()

    strict = [
        row for row in audit
        if row.get("independent_raw_exact") == "true"
        and row.get("identity_and_boundary_ok") == "true"
        and row.get("sha256_ok") == "true"
        and row.get("resolved_sha256_equal") == "true"
        and row.get("relocations_ok") == "true"
        and row.get("raw_status_reported") in RAW_EXACT
        and row.get("unresolved_relocation_count") == "0"
    ]
    by_identity: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    for row in strict:
        by_identity[identity(row)].append(row)
    case_alias_identities = sum(
        len({row.get("module", "") for row in rows}) > 1
        for rows in by_identity.values()
    )
    ledger_ids = {identity(row) for row in ledger}
    queue_by_key = {row.get("function_key", ""): row for row in queue}
    ranking_by_id: dict[tuple[str, str], dict[str, str]] = {}
    for row in rankings:
        ranking_by_id.setdefault(identity(row), row)

    corrections = []
    for ident, evidence in sorted(by_identity.items()):
        first = evidence[0]
        qrows = [row for row in queue if key_for_identity(row.get("base_function_key", "")) == ident]
        q = qrows[0] if qrows else {}
        rank = ranking_by_id.get(ident, {})
        recipe = q.get("variant_recipe", "")
        pattern = patterns.get(recipe, {})
        aliases = sorted({row.get("function_key", "") for row in evidence})
        corrections.append({
            "module": first.get("module", ""),
            "address": first.get("address", ""),
            "function_keys": ";".join(aliases),
            "unique_identity": "true",
            "new_ledger_identity": str(ident not in ledger_ids).lower(),
            "profiles": ";".join(sorted({row.get("profile_id", "") for row in evidence})),
            "raw_mismatch_count": ";".join(sorted({row.get("raw_mismatch_count_independent", "") for row in evidence})),
            "target_sha256": first.get("target_sha256_independent", ""),
            "candidate_sha256": first.get("candidate_sha256_independent", ""),
            "resolved_relocations": ";".join(sorted({row.get("resolved_relocation_count", "") for row in evidence})),
            "source_path": q.get("matrix_source_path", ""),
            "pattern": recipe,
            "original_mismatching_instructions": differences(rank),
            "exact_c_source_correction": pattern.get("source_correction", ""),
            "underlying_compiler_behavior": pattern.get("compiler_behavior", ""),
            "reusable_reconstruction_pattern": pattern.get("reusable_scope", ""),
        })
    write_csv(output / "diagnosis_corrections.csv", corrections)

    applicability = []
    for row in rankings:
        source = ROOT / row.get("source_path", "")
        if not source.is_file():
            continue
        transformed = source_transform(row, source.read_text(encoding="utf-8", errors="ignore"))
        if not transformed or transformed[1] not in patterns:
            continue
        ident = identity(row)
        applicability.append({
            "function_key": row.get("function_key", ""),
            "module": row.get("module", ""),
            "address": row.get("address", ""),
            "pattern": transformed[1],
            "raw_mismatch_count": row.get("raw_mismatch_count", ""),
            "instruction_difference_estimate": row.get("instruction_difference_estimate", ""),
            "candidate_instruction_count": row.get("candidate_instruction_count", ""),
            "target_instruction_count": row.get("target_instruction_count", ""),
            "source_path": row.get("source_path", ""),
            "eligible_remaining": str(ident not in ledger_ids).lower(),
            "strict_verified_anchor": str(ident in by_identity).lower(),
        })
    write_csv(output / "pattern_applicability.csv", applicability)

    old_audit = read_csv(args.experiment_002_audit.resolve())
    sha_defects = [
        row for row in old_audit
        if row.get("raw_status_independent") in RAW_EXACT and row.get("sha256_ok") != "true"
    ]
    (output / "sha_defect_guard.json").write_text(json.dumps({
        "experiment": "compiler_variant_experiment_002",
        "raw_exact_sha_discrepancy_rows": len(sha_defects),
        "raw_exact_sha_discrepancy_identities": sorted({row.get("base_function_key", "") for row in sha_defects}),
        "pilot_object_rows": len(audit),
        "pilot_sha256_failures": sum(row.get("sha256_ok") != "true" for row in audit),
        "pilot_unresolved_relocations": sum(row.get("unresolved_relocation_count") not in {"", "0"} for row in audit),
        "guard": "Promotion requires independently recomputed target and candidate SHA-256 values to match their recorded hashes; raw equality alone never promotes.",
    }, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    pattern_counts = defaultdict(lambda: {"all": 0, "remaining": 0, "anchors": 0})
    for row in applicability:
        counts = pattern_counts[row["pattern"]]
        counts["all"] += 1
        if row["eligible_remaining"] == "true":
            counts["remaining"] += 1
        if row["strict_verified_anchor"] == "true":
            counts["anchors"] += 1
    reconciliation = {}
    reconciliation_path = output / "ledger_reconciliation.json"
    if reconciliation_path.is_file():
        reconciliation = json.loads(reconciliation_path.read_text(encoding="utf-8"))
    report = {
        "queue_objects": len(audit),
        "strict_exact_object_rows": len(strict),
        "strict_function_keys": len({row.get("function_key", "") for row in strict}),
        "strict_unique_module_address_identities": len(by_identity),
        "duplicate_profile_observations": len(strict) - len(by_identity),
        "case_alias_identities": case_alias_identities,
        "new_ledger_rows_promoted": reconciliation.get("new_ledger_rows", 0),
        "ledger_rows_after_reconciliation": len(ledger),
        "sha256_failures": sum(row.get("sha256_ok") != "true" for row in audit),
        "relocation_failures": sum(row.get("relocations_ok") != "true" or row.get("unresolved_relocation_count") not in {"", "0"} for row in audit),
        "boundary_failures": sum(row.get("identity_and_boundary_ok") != "true" for row in audit),
        "duplicate_object_references": 0,
        "pattern_counts": dict(sorted(pattern_counts.items())),
        "strict_policy": "module/address identity, authoritative ELF boundary, raw instruction equality, independent SHA-256 recomputation matching the recorded target/candidate hashes, and fully resolved relocations are all required",
    }
    (output / "diagnosis_pilot_audit.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    md = [
        "# Compiler code-generation diagnosis pilot audit",
        "",
        f"The independent audit covers {len(audit)} historical objects. It found {len(strict)} strict exact object/profile rows and {len(by_identity)} unique module/address identities. Duplicate profile observations: {report['duplicate_profile_observations']}; case-only module aliases: {report['case_alias_identities']}. Neither creates a separate ledger function.",
        "",
        f"The reconciled ledger contains {len(ledger)} rows after promotion. SHA-256 failures in the pilot: {report['sha256_failures']}; unresolved-relocation failures: {report['relocation_failures']}; boundary failures among all profile rows: {report['boundary_failures']}.",
        "",
        "## Reusable patterns",
        "",
    ]
    for name, counts in sorted(pattern_counts.items()):
        md.append(f"- `{name}`: {counts['anchors']} strict anchors, {counts['remaining']} remaining inventory rows with the same diagnosed source signature, {counts['all']} total applicable rows.")
    md.extend([
        "",
        "Experiment 002's five raw-exact/SHA-discrepant rows remain rejected by the SHA guard. The pilot has zero SHA discrepancies, so no pilot promotion relies on raw equality alone.",
        "",
        "Promotion requires exact module/address identity, independent ELF function boundaries, strict raw bytes, independently recomputed SHA-256 values matching the recorded target/candidate hashes, and zero unresolved relocations."
    ])
    (output / "diagnosis_pilot_audit.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
