#!/usr/bin/env python3
"""Classify the complete MM8 resident/overlay reconstruction inventory.

The output is deliberately evidence-derived and regenerable. It never infers
strict matching from modern/canonical status; only the historical verified
ledger is treated as verified.
"""

from __future__ import annotations

import csv
import json
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PIPELINE = ROOT / "analysis" / "reconstruction_pipeline"
OUTPUT = PIPELINE / "function_inventory"
LEDGER = PIPELINE / "ledger" / "historical_verified_functions.csv"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig", errors="replace") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def key(row: dict[str, str]) -> str:
    raw = row.get("function_key", "")
    parts = raw.split(":")
    if len(parts) >= 3:
        address = parts[-1].lower().removeprefix("0x")
        return ":".join(parts[:-1] + [address])
    return raw


def identity(row: dict[str, str]) -> tuple[str, str]:
    return row.get("module", ""), row.get("address", "").lower()


def int_value(value: object, default: int = 0) -> int:
    try:
        return int(str(value))
    except (TypeError, ValueError):
        return default


def float_value(value: object, default: float = 0.0) -> float:
    try:
        return float(str(value))
    except (TypeError, ValueError):
        return default


def load_inventory() -> list[dict[str, str]]:
    rows = read_csv(PIPELINE / "function_complexity.csv")
    eligible = [row for row in rows if row.get("classification") == "unidentified_game" or row.get("source") == "overlay"]
    known = {key(row) for row in eligible}
    fingerprints = read_csv(ROOT / "analysis" / "overlay_comparison" / "function_fingerprints.csv")
    for fingerprint in fingerprints:
        if fingerprint.get("classification") != "confirmed_game":
            continue
        function_key = key(fingerprint)
        if function_key in known:
            continue
        address = fingerprint.get("address", "")
        basename = address.lower().removeprefix("0x")
        eligible.append({
            "rank": "",
            "function_key": function_key,
            "source": fingerprint.get("source", "main"),
            "module": fingerprint.get("module", "MAIN"),
            "address": address,
            "name": fingerprint.get("name", ""),
            "classification": fingerprint.get("classification", ""),
            "family_id": fingerprint.get("family_id", ""),
            "family_size": "1",
            "candidate_group": function_key,
            "instruction_count": fingerprint.get("instruction_count", "0"),
            "branch_count": fingerprint.get("branch_count", "0"),
            "call_count": fingerprint.get("call_count", "0"),
            "load_count": fingerprint.get("load_count", "0"),
            "store_count": fingerprint.get("store_count", "0"),
            "dependency_count": "0",
            "c_dependency_count": "0",
            "complexity_score": "0",
            "assembly_path": f"exports/asm/{basename}.asm",
            "c_export_path": f"exports/c/{basename}.c",
            "status": "unreconstructed",
        })
    return eligible


def load_fingerprints() -> dict[str, dict[str, str]]:
    return {key(row): row for row in read_csv(ROOT / "analysis" / "overlay_comparison" / "function_fingerprints.csv")}


def load_families() -> dict[str, dict[str, str]]:
    return {row["family_id"]: row for row in read_csv(ROOT / "analysis" / "overlay_comparison" / "function_families.csv")}


def load_ledger() -> tuple[set[str], set[tuple[str, str]]]:
    rows = read_csv(LEDGER)
    return {key(row) for row in rows}, {identity(row) for row in rows}


def load_excluded() -> list[dict[str, str]]:
    excluded_classes = {
        "sony_psyq_sdk", "bios_wrapper", "synthetic_gte", "unidentified_sdk_internal",
        "ram_noncode", "startup", "compiler_runtime", "malformed_noncode",
    }
    rows = read_csv(ROOT / "reference" / "function_classification.csv")
    return [row for row in rows if row.get("classification") in excluded_classes]


def historical_files() -> list[Path]:
    output: set[Path] = set()
    output.update(PIPELINE.glob("historical_*_status.csv"))
    output.update(PIPELINE.glob("historical_runs/*/profiles/*/historical_status.csv"))
    return sorted(output)


def load_historical() -> dict[str, dict[str, object]]:
    result: dict[str, dict[str, object]] = defaultdict(lambda: {
        "rows": [], "profiles": set(), "exact_profiles": set(), "nonmatching_profiles": set(),
        "compile_failures": 0, "object_failures": 0, "unresolved_relocations": 0,
        "min_raw_mismatch": None, "best_profile": "", "best_row": None,
    })
    for path in historical_files():
        try:
            rows = read_csv(path)
        except OSError:
            continue
        if not rows or "function_key" not in rows[0] or "raw_match_status" not in rows[0]:
            continue
        for row in rows:
            function_key = key(row)
            if not function_key:
                continue
            record = result[function_key]
            profile = row.get("profile_id", "")
            record["rows"].append(row)
            if profile:
                record["profiles"].add(profile)
            status = row.get("raw_match_status", "")
            if status == "exact_with_resolved_relocations" or status == "exact":
                record["exact_profiles"].add(profile)
            elif status == "nonmatching":
                record["nonmatching_profiles"].add(profile)
            if row.get("status") == "compile-failed":
                record["compile_failures"] += 1
            if row.get("status") == "object-failed":
                record["object_failures"] += 1
            record["unresolved_relocations"] += int_value(row.get("raw_unresolved_relocation_count"))
            mismatch = int_value(row.get("raw_mismatch_count"), 10**9)
            if mismatch < (record["min_raw_mismatch"] if record["min_raw_mismatch"] is not None else 10**9):
                record["min_raw_mismatch"] = mismatch
                record["best_profile"] = profile
                record["best_row"] = row
    return result


def manifest_files() -> list[Path]:
    paths = set(PIPELINE.glob("*manifest.csv"))
    paths.update(PIPELINE.glob("historical_verification_queue*.csv"))
    return sorted(paths)


def load_attempts() -> tuple[dict[str, dict[str, object]], set[str]]:
    result: dict[str, dict[str, object]] = defaultdict(lambda: {
        "sources": set(), "manifests": set(), "attempt_count": 0, "provenance": set(),
        "patterns": set(), "latest_source": "",
    })
    pending: set[str] = set()
    source_cache: dict[Path, str] = {}
    current_pending_names = {
        "subsystem_simple_object_008_pilot_004_manifest.csv",
        "historical_verification_queue_subsystem_simple_object_008_pilot_004.csv",
    }
    for manifest_path in manifest_files():
        try:
            rows = read_csv(manifest_path)
        except OSError:
            continue
        if not rows or "function_key" not in rows[0]:
            continue
        for row in rows:
            function_key = key(row)
            if not function_key:
                continue
            record = result[function_key]
            record["manifests"].add(manifest_path.name)
            record["attempt_count"] += 1
            if row.get("source_provenance"):
                record["provenance"].add(row["source_provenance"])
            source = row.get("matrix_source_path") or row.get("source_path") or ""
            if source:
                record["sources"].add(source)
                source_path = ROOT / source
                if source_path.is_file():
                    if source_path not in source_cache:
                        try:
                            source_cache[source_path] = source_path.read_text(encoding="utf-8", errors="replace")
                        except OSError:
                            source_cache[source_path] = ""
                    text = source_cache[source_path]
                    if "PTR_FUN_" in text or "PTR_LAB_" in text:
                        record["patterns"].add("dispatch-table sibling candidate" if "(*(code *)(&PTR_" in text else "direct dispatch-table indexing")
                    if "0xf8u" in text:
                        record["patterns"].add("unsigned byte-wrap constant")
                    if re.search(r"extern\s+short\s+DAT_", text):
                        record["patterns"].add("signed halfword global")
                    if "pilot 004" in text:
                        record["patterns"].add("pilot-004 targeted residual correction")
                    if "table-index-scale" in text:
                        record["patterns"].add("direct dispatch-table indexing")
                    record["latest_source"] = source
            if manifest_path.name in current_pending_names and row.get("historical_status") in {"pending", "queued"}:
                pending.add(function_key)
    return result, pending


def load_unresolved_callers() -> dict[str, list[dict[str, str]]]:
    result: dict[str, list[dict[str, str]]] = defaultdict(list)
    path = ROOT / "analysis" / "overlay_comparison" / "unresolved_call_classification.csv"
    for row in read_csv(path):
        module = row.get("module", "")
        caller = row.get("caller", "").lower()
        if module and caller:
            result[f"overlay:{module}:{caller}"].append(row)
    return result


def load_modern_statuses() -> dict[str, Counter[str]]:
    result: dict[str, Counter[str]] = defaultdict(Counter)
    paths = set(PIPELINE.glob("*_status.csv"))
    paths.update(PIPELINE.glob("*/*_status.csv"))
    for path in sorted(paths):
        try:
            rows = read_csv(path)
        except OSError:
            continue
        if not rows or "function_key" not in rows[0] or "modern_matching_status" not in rows[0]:
            continue
        for row in rows:
            if row.get("function_key") and row.get("modern_matching_status"):
                result[row["function_key"]][row["modern_matching_status"]] += 1
    return result


def source_evidence(function_key: str, attempts: dict[str, dict[str, object]]) -> tuple[set[str], str]:
    record = attempts.get(function_key, {})
    return set(record.get("patterns", set())), str(record.get("latest_source", ""))


def classify(row: dict[str, str], fingerprint: dict[str, str], family: dict[str, str], ledger: set[str], historical: dict[str, dict[str, object]], attempts: dict[str, dict[str, object]], pending: set[str], unresolved: dict[str, list[dict[str, str]]], modern: dict[str, Counter[str]]) -> dict[str, object]:
    function_key = key(row)
    evidence_patterns, latest_source = source_evidence(function_key, attempts)
    history = historical.get(function_key, {})
    best_row = history.get("best_row") or {}
    blockers: list[str] = []
    instruction_count = int_value(row.get("instruction_count"))
    branch_count = int_value(row.get("branch_count"))
    call_count = int_value(row.get("call_count"))
    dependency_count = int_value(row.get("dependency_count"))
    family_confidence = family.get("match_confidence", "")
    family_type = family.get("family_type", "")
    unresolved_rows = unresolved.get(function_key, [])

    if instruction_count <= 0 or not row.get("assembly_path") or not (ROOT / row["assembly_path"]).is_file():
        blockers.append("missing or invalid function boundary/assembly export")
    if history.get("unresolved_relocations", 0):
        blockers.append("historical object has unresolved relocation fields")
    if history.get("compile_failures", 0) or history.get("object_failures", 0):
        blockers.append("historical compile/object failure requires infrastructure or source review")
    if any(item.get("classification") == "unresolved_resident_code_target" for item in unresolved_rows):
        blockers.append("unresolved resident code target")
    elif unresolved_rows:
        blockers.append("repeated unresolved resident call target")
    if best_row and best_row.get("target_instruction_count") and best_row.get("candidate_instruction_count") and best_row.get("target_instruction_count") != best_row.get("candidate_instruction_count"):
        blockers.append("historical candidate boundary/instruction-count discrepancy")

    verified = function_key in ledger
    min_raw = history.get("min_raw_mismatch")
    near_match = min_raw is not None and min_raw <= 5 and not any("unresolved" in b or "boundary" in b for b in blockers)
    simple = instruction_count <= 18 and branch_count <= 3 and call_count <= 2 and dependency_count <= 3
    object_simple = row.get("module") != "MAIN" and instruction_count <= 28 and branch_count <= 5 and call_count <= 3
    proven_pattern = any(p in evidence_patterns for p in {"direct dispatch-table indexing", "unsigned byte-wrap constant", "signed halfword global"})
    exact_family_simple = family_confidence == "exact" and instruction_count <= 24 and branch_count <= 4 and call_count <= 3
    unresolved_unverifiable = any("unresolved resident code target" in b or "missing or invalid" in b or "unresolved relocation" in b for b in blockers)
    historical_nonmatch_deferred = bool(history.get("nonmatching_profiles")) and not history.get("exact_profiles") and not verified and function_key not in pending

    if verified:
        classification = "EASY"
        confidence = "verified"
        next_action = "preserve strict verified anchor; use as family calibration"
    elif function_key in pending:
        classification = "EASY"
        confidence = "high"
        next_action = "preserve pending bounded queue; do not duplicate"
    elif unresolved_unverifiable:
        classification = "UNVERIFIABLE"
        confidence = "high"
        next_action = "resolve boundary, relocation, or external-symbol evidence before reconstruction"
    elif historical_nonmatch_deferred:
        classification = "NEEDS_RESEARCH"
        confidence = "high" if min_raw is not None and min_raw <= 5 else "medium"
        next_action = "defer after historical nonmatch; inspect register allocation, scheduling, types, and control-flow differences"
    elif near_match or proven_pattern or exact_family_simple or simple or object_simple:
        classification = "EASY"
        confidence = "high" if near_match or proven_pattern else "medium"
        next_action = "prepare a new assembly-guided C attempt using the applicable verified pattern"
    else:
        classification = "NEEDS_RESEARCH"
        confidence = "medium" if family_confidence in {"exact", "structural"} else "low"
        next_action = "inspect target assembly, structure fields, signatures, scheduling, and relocation evidence"

    if classification == "NEEDS_RESEARCH" and unresolved_rows:
        next_action = "resolve repeated resident call targets and validate structure/signature before attempting"
    known_differences: list[str] = []
    if best_row:
        if best_row.get("raw_match_status") == "nonmatching":
            known_differences.append(f"historical raw mismatches={best_row.get('raw_mismatch_count', '')}")
        for field, label in (("representative_category", "category"), ("first_difference", "first difference"), ("register_allocation_match", "register allocation"), ("branch_delay_slot_match", "delay-slot scheduling")):
            if best_row.get(field):
                known_differences.append(f"{label}={best_row[field]}")
    if modern.get(function_key):
        known_differences.append("modern=" + ",".join(f"{k}:{v}" for k, v in modern[function_key].items()))

    source = row.get("source", "")
    family_id = row.get("family_id", "")
    return {
        "function_key": function_key,
        "source": source,
        "module": row.get("module", ""),
        "address": row.get("address", ""),
        "name": row.get("name", ""),
        "family_id": family_id,
        "family_type": family_type,
        "family_confidence": family_confidence,
        "subsystem": fingerprint.get("subsystem", "unclassified"),
        "subsystem_confidence": fingerprint.get("subsystem_confidence", "none"),
        "instruction_count": instruction_count,
        "branch_count": branch_count,
        "call_count": call_count,
        "load_count": int_value(row.get("load_count")),
        "store_count": int_value(row.get("store_count")),
        "complexity_score": row.get("complexity_score", ""),
        "classification": classification,
        "confidence": confidence,
        "previous_attempt_count": int_value(attempts.get(function_key, {}).get("attempt_count", 0)),
        "previous_manifest_count": len(attempts.get(function_key, {}).get("manifests", set())),
        "candidate_source_path": latest_source,
        "closest_historical_profile": history.get("best_profile", ""),
        "historical_profiles": ";".join(sorted(history.get("profiles", set()))),
        "historical_exact_profiles": ";".join(sorted(history.get("exact_profiles", set()))),
        "historical_min_raw_mismatches": "" if min_raw is None or min_raw >= 10**9 else min_raw,
        "known_instruction_differences": "; ".join(known_differences),
        "applicable_verified_patterns": "; ".join(sorted(evidence_patterns)),
        "verification_blockers": "; ".join(sorted(set(blockers))),
        "recommended_next_action": next_action,
        "pending_queue": "true" if function_key in pending else "false",
        "verified_ledger": "true" if verified else "false",
    }


def main() -> None:
    inventory = load_inventory()
    fingerprints = load_fingerprints()
    families = load_families()
    ledger, ledger_identities = load_ledger()
    historical = load_historical()
    attempts, pending = load_attempts()
    unresolved = load_unresolved_callers()
    modern = load_modern_statuses()

    rows = []
    seen: set[str] = set()
    for source_row in inventory:
        function_key = key(source_row)
        if not function_key or function_key in seen:
            continue
        seen.add(function_key)
        fingerprint = fingerprints.get(function_key, {})
        family_id = source_row.get("family_id", "") or fingerprint.get("family_id", "")
        family = families.get(family_id, {})
        row = dict(source_row)
        row["family_id"] = family_id
        rows.append(classify(row, fingerprint, family, ledger, historical, attempts, pending, unresolved, modern))

    rows.sort(key=lambda row: (row["classification"], -int_value(row["instruction_count"]), row["module"], row["address"]))
    fields = [
        "function_key", "source", "module", "address", "name", "family_id", "family_type", "family_confidence",
        "subsystem", "subsystem_confidence", "instruction_count", "branch_count", "call_count", "load_count",
        "store_count", "complexity_score", "classification", "confidence", "previous_attempt_count",
        "previous_manifest_count", "candidate_source_path", "closest_historical_profile", "historical_profiles",
        "historical_exact_profiles", "historical_min_raw_mismatches", "known_instruction_differences",
        "applicable_verified_patterns", "verification_blockers", "recommended_next_action", "pending_queue", "verified_ledger",
    ]
    write_csv(OUTPUT / "function_inventory_master_classification.csv", rows, fields)

    excluded_rows = []
    for row in load_excluded():
        excluded_rows.append({
            "function_key": f"main:MAIN:0x{row['address'].lower().removeprefix('0x')}",
            "module": "MAIN", "address": row["address"], "name": row["name"], "size": row["size"],
            "classification": row["classification"], "status": row["status"],
            "classification_evidence": row["classification_evidence"], "export_assessment": row["export_assessment"],
        })
    write_csv(OUTPUT / "function_inventory_excluded_artifacts.csv", excluded_rows, list(excluded_rows[0]) if excluded_rows else ["function_key"])

    summary = []
    for category, count in sorted(Counter(row["classification"] for row in rows).items()):
        members = [row for row in rows if row["classification"] == category]
        summary.append({
            "classification": category, "function_count": count,
            "high_confidence": sum(row["confidence"] in {"high", "verified"} for row in members),
            "medium_confidence": sum(row["confidence"] == "medium" for row in members),
            "low_confidence": sum(row["confidence"] == "low" for row in members),
            "verified_ledger_count": sum(row["verified_ledger"] == "true" for row in members),
            "pending_queue_count": sum(row["pending_queue"] == "true" for row in members),
        })
    write_csv(OUTPUT / "function_inventory_category_summary.csv", summary, list(summary[0]) if summary else ["classification"])

    module_rows = []
    for module in sorted({row["module"] for row in rows}):
        members = [row for row in rows if row["module"] == module]
        counts = Counter(row["classification"] for row in members)
        module_rows.append({
            "module": module, "eligible_function_count": len(members),
            "easy_count": counts["EASY"], "needs_research_count": counts["NEEDS_RESEARCH"],
            "unverifiable_count": counts["UNVERIFIABLE"],
            "verified_count": sum(row["verified_ledger"] == "true" for row in members),
            "pending_count": sum(row["pending_queue"] == "true" for row in members),
            "average_instruction_count": f"{sum(int_value(row['instruction_count']) for row in members) / max(1, len(members)):.2f}",
            "pattern_candidate_count": sum(bool(row["applicable_verified_patterns"]) for row in members),
        })
    write_csv(OUTPUT / "function_inventory_module_statistics.csv", module_rows, list(module_rows[0]) if module_rows else ["module"])

    queue_candidates = [
        row for row in rows
        if row["classification"] == "EASY" and row["pending_queue"] != "true" and row["verified_ledger"] != "true" and int_value(row["previous_attempt_count"]) == 0
    ]
    queue_candidates.sort(key=lambda row: (
        0 if row["confidence"] == "high" else 1,
        0 if row["applicable_verified_patterns"] else 1,
        int_value(row["instruction_count"], 9999),
        float_value(row["complexity_score"], 9999),
        row["module"], row["address"],
    ))
    queue_rows = []
    for rank, row in enumerate(queue_candidates[:100], 1):
        queue_rows.append({
            "priority_rank": rank, "function_key": row["function_key"], "module": row["module"], "address": row["address"],
            "family_id": row["family_id"], "instruction_count": row["instruction_count"],
            "classification": row["classification"], "confidence": row["confidence"],
            "applicable_verified_patterns": row["applicable_verified_patterns"],
            "previous_attempt_count": row["previous_attempt_count"],
            "recommended_next_action": row["recommended_next_action"],
        })
    write_csv(OUTPUT / "prioritized_easy_reconstruction_queue.csv", queue_rows, list(queue_rows[0]) if queue_rows else ["priority_rank", "function_key"])

    ledger_identity_counts = Counter()
    for row in read_csv(LEDGER):
        ledger_identity_counts[identity(row)] += 1
    report = {
        "schema": 1,
        "eligible_inventory_count": len(rows),
        "excluded_artifact_count": len(excluded_rows),
        "resident_eligible_count": sum(row["source"] == "main" for row in rows),
        "overlay_eligible_count": sum(row["source"] == "overlay" for row in rows),
        "verified_ledger_count": len(ledger),
        "verified_ledger_duplicate_identity_count": sum(count > 1 for count in ledger_identity_counts.values()),
        "verified_ledger_inventory_reconciled_count": sum(row["verified_ledger"] == "true" for row in rows),
        "category_counts": dict(Counter(row["classification"] for row in rows)),
        "excluded_category_counts": dict(Counter(row["classification"] for row in excluded_rows)),
        "pending_pilot_004_preserved": sum(row["pending_queue"] == "true" for row in rows),
        "priority_easy_queue_count": len(queue_rows),
        "dynamic_inputs": [
            "analysis/reconstruction_pipeline/function_complexity.csv",
            "analysis/overlay_comparison/function_fingerprints.csv",
            "analysis/overlay_comparison/function_families.csv",
            "analysis/reconstruction_pipeline/ledger/historical_verified_functions.csv",
            "analysis/reconstruction_pipeline/historical_verification_queue_*.csv",
            "analysis/reconstruction_pipeline/*manifest.csv",
        ],
    }
    (OUTPUT / "function_inventory_classification_summary.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
