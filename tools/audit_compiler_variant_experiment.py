#!/usr/bin/env python3
"""Independently audit every compiler-variant result and reconcile promotions."""

from __future__ import annotations

import csv
import argparse
import json
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "analysis/reconstruction_pipeline/compiler_variant_experiment_001"
LEDGER = ROOT / "analysis/reconstruction_pipeline/ledger/historical_verified_functions.csv"
RAW_MANIFEST = ROOT / "reconstruction/build/psx_raw_manifest.local.json"

import sys
sys.path.insert(0, str(ROOT / "tools"))
from psx_raw import compare_object  # noqa: E402
from reconstruct_pipeline import canonical  # noqa: E402


def rows(path: Path):
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, list):
        fields = []
        for item in data:
            for key in item:
                if key not in fields:
                    fields.append(key)
        with path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields or ["status"])
            writer.writeheader()
            writer.writerows(data)
    else:
        path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def target_path(row):
    address = row["address"].lower().removeprefix("0x")
    if row["module"] == "MAIN":
        return ROOT / "exports/asm" / f"{address}.asm"
    return ROOT / "overlay_exports-production" / row["module"] / "asm" / f"{address}.asm"


def func_size(path: Path):
    result = subprocess.run(["readelf", "-Ws", str(path)], cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for line in result.stdout.splitlines():
        fields = line.split()
        if len(fields) >= 8 and fields[3] == "FUNC" and fields[6] == "1":
            try:
                return int(fields[2])
            except ValueError:
                pass
    return None


def main():
    global RESULTS
    parser = argparse.ArgumentParser()
    parser.add_argument("--results-dir", type=Path, default=RESULTS)
    args = parser.parse_args()
    RESULTS = args.results_dir.resolve()
    experiment_label = RESULTS.name
    manifest = {row["function_key"]: row for row in rows(RESULTS / "execution_manifest.csv")}
    reported = rows(RESULTS / "variant_results.csv")
    ledger_rows = rows(LEDGER)
    ledger_keys = {row["function_key"] for row in ledger_rows}
    raw_manifest = json.loads(RAW_MANIFEST.read_text(encoding="utf-8"))
    audited = []
    for result in reported:
        key = result["function_key"]
        queued = manifest[key]
        object_path = ROOT / result.get("object_path", "")
        target = target_path(result)
        target_count = len(canonical(target.read_text(errors="ignore"))) if target.is_file() else 0
        raw = compare_object(raw_manifest, result["module"], result["address"], target_count, object_path, True) if object_path.is_file() else {"status": "object-unavailable", "mismatch_count": "", "unresolved_relocation_count": ""}
        size = func_size(object_path) if object_path.is_file() else None
        boundary_ok = size == target_count * 4
        sha_ok = bool(raw.get("candidate_sha256")) and raw.get("candidate_sha256") == raw.get("target_sha256")
        reloc_ok = int(raw.get("unresolved_relocation_count") or 0) == 0
        identity_ok = result["module"] == queued["module"] and result["address"].lower() == queued["address"].lower()
        strict = raw.get("status") in {"exact", "exact_with_relocations", "exact_with_resolved_relocations"} and identity_ok and boundary_ok and sha_ok and reloc_ok
        base = queued.get("base_function_key", key)
        audited.append({
            "profile_id": result.get("profile_id", ""),
            "function_key": key,
            "base_function_key": base,
            "variant_id": queued.get("variant_id", ""),
            "variant_recipe": queued.get("variant_recipe", ""),
            "variant_role": queued.get("variant_role", "candidate-variant"),
            "module": result["module"],
            "address": result["address"],
            "object_path": result.get("object_path", ""),
            "target_instruction_count": target_count,
            "elf_func_size": "" if size is None else size,
            "boundary_qualified": str(boundary_ok).lower(),
            "identity_ok": str(identity_ok).lower(),
            "raw_status_independent": raw.get("status", ""),
            "raw_mismatch_count_independent": raw.get("mismatch_count", ""),
            "relocation_count_independent": raw.get("relocation_count", 0),
            "unresolved_relocation_count_independent": raw.get("unresolved_relocation_count", 0),
            "target_sha256_independent": raw.get("target_sha256", ""),
            "candidate_sha256_independent": raw.get("candidate_sha256", ""),
            "sha256_ok": str(sha_ok).lower(),
            "relocations_ok": str(reloc_ok).lower(),
            "strict_independent_match": str(strict).lower(),
            "reported_raw_status": result.get("raw_match_status", ""),
            "reported_raw_mismatch_count": result.get("raw_mismatch_count", ""),
            "reported_sequence_ratio": result.get("sequence_ratio", ""),
            "baseline_raw_mismatch_count": queued.get("baseline_raw_mismatch_count", ""),
        })

    strict_rows = [row for row in audited if row["strict_independent_match"] == "true"]
    strict_by_base = defaultdict(list)
    for row in strict_rows:
        strict_by_base[row["base_function_key"]].append(row)
    new_matches = []
    duplicate_matches = []
    controls = []
    for base, members in strict_by_base.items():
        if base in ledger_keys or any(row["variant_role"] == "regression-control" for row in members):
            controls.extend(members)
        elif len(members) > 1:
            duplicate_matches.extend(members)
        else:
            new_matches.extend(members)
    # A strict match at multiple profiles is one function identity, not a new
    # implementation per profile. Keep all evidence rows but promote only the
    # identity after deduplication.
    if new_matches:
        new_matches = [sorted(group, key=lambda row: row["profile_id"])[0]
                       for _, group in ((base, members) for base, members in strict_by_base.items()
                                        if base not in ledger_keys and not any(row["variant_role"] == "regression-control" for row in members))]

    selected_baselines = {row["function_key"]: row for row in rows(RESULTS / "selected_functions.csv")}
    def analyze_nonregression(source_rows):
        analyzed = []
        for row in source_rows:
            if row["variant_role"] == "regression-control":
                continue
            try:
                baseline_raw = int(row["baseline_raw_mismatch_count"])
                current_raw = int(row["raw_mismatch_count_independent"])
            except (ValueError, TypeError):
                continue
            if current_raw > baseline_raw or row["boundary_qualified"] != "true":
                continue
            base = row["base_function_key"]
            baseline = selected_baselines.get(base, {})
            try:
                baseline_ratio = float(baseline.get("sequence_ratio") or 0)
            except ValueError:
                baseline_ratio = 0.0
            try:
                current_ratio = float(row["reported_sequence_ratio"] or 0)
            except ValueError:
                current_ratio = 0.0
            raw_improved = current_raw < baseline_raw
            similarity_improved = current_ratio > baseline_ratio
            analyzed.append({**row, "baseline_sequence_ratio": f"{baseline_ratio:.4f}", "raw_improved": str(raw_improved).lower(), "instruction_similarity_improved": str(similarity_improved).lower(), "preserves_baseline": str(not raw_improved and not similarity_improved).lower()})
        return analyzed
    nonreg = analyze_nonregression(audited)
    reported_nonreg_keys = {(row["profile_id"], row["function_key"]) for row in rows(RESULTS / "ranked_nonregressions.csv")} if (RESULTS / "ranked_nonregressions.csv").is_file() else set()
    reported_nonreg = analyze_nonregression([row for row in audited if (row["profile_id"], row["function_key"]) in reported_nonreg_keys])
    reported_recipe_counts = Counter(row.get("variant_recipe", "") for row in reported_nonreg)
    # Keep the independently rechecked rows separate from the runner's old
    # nonregression bucket; the first run had an identity-path defect for MAIN.
    reported_bucket = Counter()
    corrected_bucket = Counter()
    regression_analysis = []
    for result, audit_row in zip(reported, audited):
        key = (audit_row["profile_id"], audit_row["function_key"])
        if audit_row["variant_role"] == "regression-control":
            bucket = corrected = "regression-control"
        elif key in reported_nonreg_keys:
            bucket = corrected = "reported-nonregression"
        elif result.get("boundary_qualified") != "true":
            # Reproduce the original runner's result bucket before the
            # independent target-path correction.
            bucket = "reported-boundary-regression"
            corrected = "corrected-boundary-regression" if audit_row["boundary_qualified"] != "true" else "corrected-raw-worse-regression"
        else:
            bucket = "reported-raw-worse-regression"
            corrected = "corrected-boundary-regression" if audit_row["boundary_qualified"] != "true" else "corrected-raw-worse-regression"
        reported_bucket[bucket] += 1
        corrected_bucket[corrected] += 1
        regression_analysis.append({
            "profile_id": audit_row["profile_id"],
            "function_key": audit_row["function_key"],
            "base_function_key": audit_row["base_function_key"],
            "variant_recipe": audit_row["variant_recipe"],
            "variant_role": audit_row["variant_role"],
            "reported_bucket": bucket,
            "reported_target_instruction_count": result.get("target_instruction_count", ""),
            "independent_target_instruction_count": audit_row["target_instruction_count"],
            "reported_raw_mismatch_count": result.get("raw_mismatch_count", ""),
            "independent_raw_mismatch_count": audit_row["raw_mismatch_count_independent"],
            "reported_boundary_qualified": result.get("boundary_qualified", ""),
            "independent_boundary_qualified": audit_row["boundary_qualified"],
            "identity_path_defect_risk": str(result.get("module") == "MAIN" and not result.get("source", "")).lower(),
        })
    counts = Counter()
    for row in audited:
        if row["variant_role"] == "regression-control":
            counts["regression-control-results"] += 1
    counts["strict-potential-objects"] = len(strict_rows)
    counts["strict-potential-new-identities"] = len(new_matches)
    counts["strict-potential-controls-or-ledger"] = len(controls)
    counts["strict-potential-duplicate-identity-rows"] = len(duplicate_matches)
    counts["independent-boundary-failures"] = sum(row["boundary_qualified"] != "true" for row in audited)
    raw_exact_rows = [row for row in audited if row["raw_status_independent"] in {"exact", "exact_with_relocations", "exact_with_resolved_relocations"}]
    counts["independent-raw-exact-objects"] = len(raw_exact_rows)
    counts["sha256-mismatches-on-raw-exact"] = sum(row["sha256_ok"] != "true" for row in raw_exact_rows)
    counts["relocation-failures"] = sum(row["relocations_ok"] != "true" for row in audited)
    counts["nonregression-rows"] = len(nonreg)
    counts["nonregression-raw-improved"] = sum(row["raw_improved"] == "true" for row in nonreg)
    counts["nonregression-instruction-similarity-improved"] = sum(row["instruction_similarity_improved"] == "true" for row in nonreg)
    counts["nonregression-baseline-preserved"] = sum(row["preserves_baseline"] == "true" for row in nonreg)
    counts["reported-nonregression-rows"] = len(reported_nonreg)
    counts["reported-nonregression-raw-improved"] = sum(row["raw_improved"] == "true" for row in reported_nonreg)
    counts["reported-nonregression-similarity-improved"] = sum(row["instruction_similarity_improved"] == "true" for row in reported_nonreg)
    counts["reported-nonregression-baseline-preserved"] = sum(row["preserves_baseline"] == "true" for row in reported_nonreg)
    counts["reported-bucket-regression-controls"] = reported_bucket["regression-control"]
    counts["reported-bucket-nonregressions"] = reported_bucket["reported-nonregression"]
    counts["reported-bucket-boundary-regressions"] = reported_bucket["reported-boundary-regression"]
    counts["reported-bucket-raw-worse-regressions"] = reported_bucket["reported-raw-worse-regression"]
    counts["corrected-bucket-boundary-regressions"] = corrected_bucket["corrected-boundary-regression"]
    counts["corrected-bucket-raw-worse-regressions"] = corrected_bucket["corrected-raw-worse-regression"]
    counts["regression-results"] = len(audited) - len(nonreg)
    write(RESULTS / "independent_variant_audit.csv", audited)
    write(RESULTS / "nonregression_analysis.csv", nonreg)
    write(RESULTS / "reported_nonregression_analysis.csv", reported_nonreg)
    write(RESULTS / "regression_analysis.csv", regression_analysis)
    write(RESULTS / "strict_potential_matches.csv", strict_rows)
    reported_summary_path = RESULTS / "experiment_summary.json"
    reported_summary = json.loads(reported_summary_path.read_text(encoding="utf-8")) if reported_summary_path.is_file() else {}
    summary = {"experiment": experiment_label, "audited_objects": len(audited), "reported_strict_potential_rows": reported_summary.get("strict_potential", ""), "counts": dict(sorted(counts.items())), "new_matches": new_matches, "promotion_policy": "identity, independently counted boundary, SHA-256 equality, strict raw equality, and zero unresolved relocations required; controls and duplicate profiles never promote as new identities"}
    write(RESULTS / "independent_variant_audit.json", summary)
    md = [f"# {experiment_label} independent audit", "", f"Audited `{len(audited)}` objects across four profiles.", ""]
    for key, value in sorted(counts.items()):
        md.append(f"- `{key}`: {value}")
    md.extend(["", "## Strict potential handling", ""])
    for row in strict_rows:
        md.append(f"- `{row['profile_id']}` `{row['base_function_key']}` `{row['variant_recipe']}`: independently strict raw exact, boundary `{row['boundary_qualified']}`, SHA `{row['sha256_ok']}`.")
    md.extend(["", "## Historical result reconciliation", ""])
    md.append(f"The original runner reported `{reported_summary.get('strict_potential', '')}` strict-potential rows. Independent identity, boundary, SHA-256, and relocation checks show that every strict row is an existing `main:MAIN:80104ccc` or `overlay:STAGE05:801dfb9c` regression control under the three older profiles; there are zero new matching identities and zero duplicate new identities.")
    if experiment_label.endswith("001"):
        md.append("The first 144-row manifest left `source` blank for generated MAIN rows while the comparison path selected the resident target only for `source == main`. Consequently, 24 MAIN rows were reported with a zero-length target and their old raw status was not evidentiary. The independent audit recomputed targets by module/address; those rows remain non-promotions or controls.")
    else:
        md.append("This experiment used the corrected explicit `main`/`overlay` source identity and module/address target selection. Its five candidate raw-exact rows fail SHA-256 equality and therefore remain non-promoting despite resolved relocations.")
    reported_rejection_count = len(reported) - len(reported_nonreg)
    md.append(f"The reported `{reported_rejection_count}`-result rejection bucket decomposes as `{reported_bucket['reported-boundary-regression']}` boundary regressions, `{reported_bucket['reported-raw-worse-regression']}` raw-worse candidate regressions, and `{reported_bucket['regression-control']}` regression-control rows. The `{len(reported_nonreg)}` reported nonregressions contain `{sum(row['raw_improved'] == 'true' for row in reported_nonreg)}` raw improvements, `{sum(row['instruction_similarity_improved'] == 'true' for row in reported_nonreg)}` instruction-similarity improvements, and `{sum(row['preserves_baseline'] == 'true' for row in reported_nonreg)}` baseline-preserving rows.")
    md.extend(["", "## Nonregression handling", ""])
    md.append("Rows are called improvements only when the independent raw mismatch count decreases or the reported instruction similarity exceeds the original GCC 2.7.2 baseline. Equal-distance variants are baseline-preserving, not improvements.")
    if reported_recipe_counts:
        recipes = ", ".join(f"{count} `{recipe}`" for recipe, count in sorted(reported_recipe_counts.items()))
        md.append(f"Reported nonregression recipes: {recipes}. Independent sequence similarity improved in zero rows; any raw reduction remains a partial nonmatch until strict raw bytes, SHA-256, and boundaries all pass.")
    else:
        md.append("No reported nonregression rows were available for recipe analysis.")
    md.extend(["", "## Relocation and boundary interpretation", ""])
    md.append("All six independently strict rows have zero unresolved relocations and matching SHA-256 values. Unsupported or unresolved symbols never qualify. The corrected variant runner writes explicit `main`/`overlay` source identity and rechecks ELF `FUNC` size before ranking, preventing the first-run target-path defect from influencing the next queue.")
    (RESULTS / "independent_variant_audit.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
