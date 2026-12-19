#!/usr/bin/env python3
"""Build an evidence-only retrospective and ranking for verified reconstructions."""

from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis/reconstruction_pipeline/verified_reconstruction_retrospective_001"
LEDGER = ROOT / "analysis/reconstruction_pipeline/ledger/historical_verified_functions.csv"
COMPLEXITY = ROOT / "analysis/reconstruction_pipeline/function_complexity.csv"
FINGERPRINTS = ROOT / "analysis/overlay_comparison/function_fingerprints.csv"
FAMILIES = ROOT / "analysis/overlay_comparison/function_families.csv"
FAMILY_DB = ROOT / "analysis/reconstruction_pipeline/verified_family_expansion_001/verified_family_database.csv"
ALL_AUDIT = ROOT / "analysis/reconstruction_pipeline/historical_all_objects_raw_audit.csv"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def key(value: str) -> str:
    return value.replace(":0x", ":").lower()


def source_for(row: dict[str, str]) -> tuple[Path | None, str]:
    paths = [Path(item) for item in row.get("source_paths", "").split(";") if item]
    existing = [path for path in paths if path.is_file()]
    if not existing:
        return None, "unavailable"
    # Prefer the current hand-authored/manual source when a ledger row keeps
    # historical provenance alternatives.
    manual = [path for path in existing if "manual_candidates" in path.as_posix()]
    path = manual[-1] if manual else existing[-1]
    text = path.read_text(encoding="utf-8", errors="replace")
    if "Generated reconstruction candidate from an existing C export" in text:
        if "type correction" in text or "switch-dispatch" in text:
            method = "generated-export-with-typed-correction"
        else:
            method = "generated-export-adaptation"
    elif "Diagnosis-driven" in text or "pattern batch" in text or "iterative C matching" in text:
        method = "diagnosis-driven-manual-correction"
    elif "Assembly-guided manual reconstruction" in text or "Assembly-guided" in text:
        method = "assembly-guided-manual"
    else:
        method = "hand-authored-minimal"
    return path, method


def normalize_type(text: str) -> str:
    if re.search(r"(?:u8|byte|undefined1|char)\s*\*", text):
        return "byte"
    if re.search(r"(?:u16|undefined2|short)\s*\*", text):
        return "halfword"
    if re.search(r"(?:u32|undefined4|int)\s*\*", text):
        return "word"
    return "other"


def source_features(path: Path | None) -> dict[str, object]:
    if not path:
        return {"field_widths": Counter(), "offsets": Counter(), "globals": 0, "source_lines": 0}
    text = path.read_text(encoding="utf-8", errors="replace")
    widths = Counter()
    for cast in re.findall(r"\*\s*\(([^)]*)\)", text):
        widths[normalize_type(cast)] += 1
    offsets = Counter(item.lower() for item in re.findall(r"\+\s*(0x[0-9a-fA-F]+|[0-9]+)", text))
    return {"field_widths": widths, "offsets": offsets, "globals": len(re.findall(r"\bDAT_[0-9A-Fa-f]+\b", text)), "source_lines": len(text.splitlines())}


def load_attempts() -> dict[str, dict[str, object]]:
    attempts: dict[str, dict[str, object]] = {}
    for row in read_csv(ALL_AUDIT):
        k = key(row["function_key"])
        item = attempts.setdefault(k, {"raw_exact": False, "objects": 0, "profiles": set(), "source_path": row.get("source_path", "")})
        item["objects"] += 1
        item["profiles"].add(row.get("profile_id", ""))
        item["raw_exact"] = item["raw_exact"] or row.get("raw_strict_exact") == "true"
    return attempts


def load_queued_keys() -> set[str]:
    queued: set[str] = set()
    for path in (ROOT / "analysis/reconstruction_pipeline").glob("*queue*.csv"):
        try:
            for row in read_csv(path):
                if row.get("function_key"):
                    queued.add(key(row["function_key"]))
        except (OSError, csv.Error):
            continue
    return queued


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    ledger_rows = read_csv(LEDGER)
    verified = {key(row["function_key"]): row for row in ledger_rows}
    complexity = {key(row["function_key"]): row for row in read_csv(COMPLEXITY)}
    fingerprints = {key(row["function_key"]): row for row in read_csv(FINGERPRINTS)}
    family_rows = read_csv(FAMILIES)
    family_db = {row["family_id"]: row for row in read_csv(FAMILY_DB)}
    attempts = load_attempts()

    retrospective_rows: list[dict[str, object]] = []
    mechanism_success = Counter()
    mechanism_attempted = Counter()
    profile_distribution = Counter()
    family_distribution = Counter()
    subsystem_distribution = Counter()
    width_distribution = Counter()
    offset_distribution = Counter()
    method_distribution = Counter()
    instruction_counts: list[int] = []
    branch_counts: list[int] = []
    call_counts: list[int] = []
    source_lines: list[int] = []

    for row in ledger_rows:
        k = key(row["function_key"])
        fp = fingerprints.get(k, {})
        cx = complexity.get(k, {})
        path, method = source_for(row)
        features = source_features(path)
        mechanism = "unknown"
        text = path.read_text(encoding="utf-8", errors="replace") if path else ""
        mechanism_match = re.search(r"Mechanism:\s*([^\n*]+)", text, re.IGNORECASE)
        if mechanism_match:
            mechanism = mechanism_match.group(1).strip()
        elif "switch-dispatch" in text:
            mechanism = "typed-switch-dispatch"
        elif "parent pointer" in text.lower():
            mechanism = "parent-pointer-lifetime"
        elif "object" in text.lower() and "field" in text.lower():
            mechanism = "typed-object-field-translation"
        else:
            mechanism = method
        family_id = fp.get("family_id", "")
        subsystem = fp.get("subsystem", "unclassified")
        profile_distribution.update(filter(None, row.get("profiles", "").split(";")))
        family_distribution[family_id or "independent"] += 1
        subsystem_distribution[subsystem] += 1
        method_distribution[method] += 1
        width_distribution.update(features["field_widths"])
        offset_distribution.update(features["offsets"])
        instruction = int(fp.get("instruction_count") or cx.get("instruction_count") or 0)
        branches = int(fp.get("branch_count") or cx.get("branch_count") or 0)
        calls = int(fp.get("call_count") or cx.get("call_count") or 0)
        instruction_counts.append(instruction)
        branch_counts.append(branches)
        call_counts.append(calls)
        source_lines.append(int(features["source_lines"]))
        retrospective_rows.append({
            "function_key": row["function_key"],
            "module": row["module"],
            "address": row["address"],
            "instruction_count": instruction,
            "branch_count": branches,
            "call_count": calls,
            "load_count": int(fp.get("load_count") or cx.get("load_count") or 0),
            "store_count": int(fp.get("store_count") or cx.get("store_count") or 0),
            "family_id": family_id,
            "family_type": family_db.get(family_id, {}).get("family_type", "independent"),
            "subsystem": subsystem,
            "subsystem_confidence": fp.get("subsystem_confidence", ""),
            "profile_set": row.get("profiles", ""),
            "source_method": method,
            "mechanism": mechanism,
            "source_path": str(path) if path else "",
            "global_reference_count": features["globals"],
            "field_widths": ";".join(f"{k}:{v}" for k, v in sorted(features["field_widths"].items())),
            "field_offsets": ";".join(f"{k}:{v}" for k, v in sorted(features["offsets"].items())),
        })

    # Historical rate by source method is calculated over unique attempted
    # identities with available object reports; the verified ledger is the
    # authoritative success numerator for the current project state.
    attempt_methods: dict[str, set[str]] = defaultdict(set)
    success_methods: dict[str, set[str]] = defaultdict(set)
    for k, item in attempts.items():
        path = Path(str(item.get("source_path", "")))
        if path.is_file():
            text = path.read_text(encoding="utf-8", errors="replace")
            if "Generated reconstruction candidate from an existing C export" in text:
                method = "generated-export-adaptation"
            elif "Diagnosis-driven" in text or "pattern batch" in text:
                method = "diagnosis-driven-manual-correction"
            elif "Assembly-guided" in text:
                method = "assembly-guided-manual"
            else:
                method = "other"
        else:
            method = "unavailable"
        attempt_methods[method].add(k)
        if item["raw_exact"] and k in verified:
            success_methods[method].add(k)
    rate_rows = []
    for method in sorted(attempt_methods):
        attempted = len(attempt_methods[method])
        successful = len(success_methods[method])
        rate_rows.append({"method": method, "attempted_identities": attempted, "verified_successes": successful, "success_rate": round(successful / attempted, 4) if attempted else 0})

    # Conservative ranking over untouched eligible identities. All historical
    # artifacts and the verified ledger are excluded before scoring.
    attempted_keys = set(attempts) | set(verified) | load_queued_keys()
    ranking: list[dict[str, object]] = []
    for raw_key, cx in complexity.items():
        if raw_key in attempted_keys:
            continue
        fp = fingerprints.get(raw_key, {})
        if fp.get("classification") not in ("", "confirmed_game", "unidentified_game"):
            continue
        instruction = int(fp.get("instruction_count") or cx.get("instruction_count") or 0)
        branches = int(fp.get("branch_count") or cx.get("branch_count") or 0)
        calls = int(fp.get("call_count") or cx.get("call_count") or 0)
        loads = int(fp.get("load_count") or cx.get("load_count") or 0)
        stores = int(fp.get("store_count") or cx.get("store_count") or 0)
        family_id = fp.get("family_id", "")
        subsystem = fp.get("subsystem", "unclassified")
        confidence = fp.get("subsystem_confidence", "none")
        family_verified = int(family_db.get(family_id, {}).get("verified_member_count", 0) or 0) if family_id else 0
        score = 100.0
        score -= min(instruction, 60) * 0.9
        score -= branches * 2.8
        score -= calls * 2.2
        score -= max(loads + stores - 10, 0) * 0.35
        if calls == 0:
            score += 12
        if branches <= 1:
            score += 8
        if instruction <= 18 and (confidence == "high" or family_verified or (calls == 0 and branches <= 1)):
            score += 10
        if confidence == "high":
            score += 8
        elif confidence == "medium":
            score += 4
        if family_verified:
            score += min(family_verified, 8) * 1.5
        if family_id:
            score += 2
        # Negative pilot evidence: low instruction count with unclassified
        # global/table semantics is not sufficient. Penalize ambiguity and
        # unanchored structural families explicitly.
        if confidence == "none" and not family_id:
            score -= 8
        if family_id and not family_verified:
            score -= 5
        if branches >= 3:
            score -= 3
        if calls >= 2:
            score -= 3
        mechanism_hint = "proven-low-complexity-direct-semantics"
        if family_verified:
            mechanism_hint = "verified-family-anchor-with-direct-semantics"
        if subsystem in {"animation", "object_management", "movement", "collision"} and confidence == "high":
            mechanism_hint = "high-confidence-subsystem-direct-semantics"
        ranking.append({
            "function_key": cx["function_key"],
            "module": cx["module"],
            "address": cx["address"],
            "score": round(score, 3),
            "instruction_count": instruction,
            "branch_count": branches,
            "call_count": calls,
            "load_count": loads,
            "store_count": stores,
            "family_id": family_id,
            "verified_family_members": family_verified,
            "subsystem": subsystem,
            "subsystem_confidence": confidence,
            "mechanism_hint": mechanism_hint,
            "ranking_basis": "low complexity + independent control flow + proven family/mechanism evidence; structural similarity is not sufficient",
        })
    ranking.sort(key=lambda row: (-float(row["score"]), int(row["instruction_count"]), str(row["function_key"])))
    for index, row in enumerate(ranking, 1):
        row["rank"] = index

    summary = {
        "schema": 1,
        "verified_identities": len(ledger_rows),
        "joined_complexity_rows": sum(bool(complexity.get(key(row["function_key"]))) for row in ledger_rows),
        "joined_fingerprint_rows": sum(bool(fingerprints.get(key(row["function_key"]))) for row in ledger_rows),
        "instruction_count": {"min": min(instruction_counts), "median": sorted(instruction_counts)[len(instruction_counts) // 2], "max": max(instruction_counts)},
        "branch_count": {"min": min(branch_counts), "median": sorted(branch_counts)[len(branch_counts) // 2], "max": max(branch_counts)},
        "call_count": {"min": min(call_counts), "median": sorted(call_counts)[len(call_counts) // 2], "max": max(call_counts)},
        "simple_verified": {"instructions_le_18": sum(value <= 18 for value in instruction_counts), "calls_eq_0": sum(value == 0 for value in call_counts), "branches_le_1": sum(value <= 1 for value in branch_counts)},
        "profile_distribution": dict(profile_distribution.most_common()),
        "source_method_distribution": dict(method_distribution.most_common()),
        "family_distribution_top": dict(family_distribution.most_common(30)),
        "subsystem_distribution": dict(subsystem_distribution.most_common()),
        "field_width_distribution": dict(width_distribution.most_common()),
        "common_field_offsets": dict(offset_distribution.most_common(25)),
        "historical_success_rates": rate_rows,
        "untouched_ranked_candidates": len(ranking),
        "pilot_limit": 25,
        "ranking_formula": "100 - 0.9*instructions - 2.8*branches - 2.2*calls - 0.35*excess_memory_ops - ambiguity/unanchored-family/control-flow penalties + bonuses for call-free, low-branch, evidence-qualified short functions, high subsystem confidence, and verified family anchors",
    }
    (OUT / "retrospective_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_csv(OUT / "verified_identity_retrospective.csv", retrospective_rows)
    write_csv(OUT / "historical_success_rates_by_method.csv", rate_rows)
    write_csv(OUT / "untouched_candidate_ranking.csv", ranking)

    md = [
        "# Verified reconstruction retrospective 001",
        "",
        f"The retrospective covers all {len(ledger_rows)} ledger identities. It uses original function complexity/fingerprint metadata, source provenance, historical profile records, and strict ledger membership; it does not infer success from family membership or modern matching.",
        "",
        "## Verified population",
        "",
        f"- Instruction counts: {summary['instruction_count']}; branches: {summary['branch_count']}; calls: {summary['call_count']}.",
        f"- Simple anchors: {summary['simple_verified']['instructions_le_18']} at <=18 instructions, {summary['simple_verified']['calls_eq_0']} call-free, {summary['simple_verified']['branches_le_1']} with <=1 branch.",
        f"- Compiler profiles: {dict(profile_distribution.most_common())}.",
        f"- Source methods: {dict(method_distribution.most_common())}.",
        "",
        "## Mechanism and source-generation conclusions",
        "",
        "Successful sources are predominantly hand-authored from exact target instruction sequences, with explicit C types, reviewed field widths, preserved evaluation order, and bounded helper/global declarations. Typed switch dispatch, parent-pointer lifetime, compact object field translation, direct global initialization, and simple movement arithmetic have independent verified anchors. Generated decompiler exports without a source-level correction are not treated as equivalent evidence.",
        "",
        "## Ranking policy",
        "",
        f"The ranking contains {len(ranking)} untouched eligible identities. It prioritizes low instruction count, call-free/simple control flow, high-confidence subsystem evidence, and verified family anchors. It excludes all ledger identities and all identities present in historical object artifacts. Structural similarity alone contributes only a small family-anchor bonus.",
        f"Formula: `{summary['ranking_formula']}`.",
        "",
        "The constant-materialization correction experiment is closed separately as a negative result: 40 objects, zero strict matches, 26 boundary failures, 14 boundary-qualified nonmatches, unchanged candidate bytes in all 40 cases, and 188 total raw mismatches before and after.",
        "",
        "Retrospective pilot 001 is closed with one promoted strict raw-exact identity and eight unsuccessful identities. The next bounded pilot contains five new candidates, not 25: STAGE01:801e02ac, STAGE0D:801da3ec, STAGE05:801e7b58, STAGE05:801e5340, and STAGE05:801e5464. All five pass C89 compatibility and modern compilation; historical verification remains pending external execution.",
        "",
        "Detailed rows are in `verified_identity_retrospective.csv`, `historical_success_rates_by_method.csv`, and `untouched_candidate_ranking.csv`.",
    ]
    (OUT / "retrospective.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(json.dumps({"verified": len(ledger_rows), "ranked_untouched": len(ranking), "output": str(OUT / "retrospective.md")}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
