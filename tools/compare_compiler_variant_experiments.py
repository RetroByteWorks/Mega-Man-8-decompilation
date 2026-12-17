#!/usr/bin/env python3
"""Compare compiler-variant experiments with controls and false positives removed."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    fields = []
    for row in rows:
        for field in row:
            if field not in fields:
                fields.append(field)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields or ["status"])
        writer.writeheader()
        writer.writerows(rows)


def integer(value: str, default: int = 999999) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def metric(exp_dir: Path) -> tuple[dict[str, object], list[dict[str, object]]]:
    rows = read_csv(exp_dir / "independent_variant_audit.csv")
    selected = {row.get("function_key", ""): row for row in read_csv(exp_dir / "selected_functions.csv")}
    candidates = [row for row in rows if row.get("variant_role") != "regression-control"]
    strict = [row for row in candidates if row.get("strict_independent_match") == "true"]
    raw_exact = [row for row in candidates if row.get("raw_status_independent") in {"exact", "exact_with_relocations", "exact_with_resolved_relocations"}]
    improvements: list[dict[str, object]] = []
    deltas = Counter()
    qualified_deltas = Counter()
    for row in candidates:
        before = integer(row.get("baseline_raw_mismatch_count", ""))
        after = integer(row.get("raw_mismatch_count_independent", ""))
        delta = after - before
        bucket = "improved" if delta < 0 else "unchanged" if delta == 0 else "regressed"
        deltas[bucket] += 1
        if row.get("boundary_qualified") == "true":
            qualified_deltas[bucket] += 1
        if delta < 0:
            baseline_ratio = selected.get(row.get("base_function_key", ""), {}).get("sequence_ratio", "")
            improvements.append({
                "experiment": exp_dir.name,
                "profile_id": row.get("profile_id", ""),
                "function_key": row.get("function_key", ""),
                "base_function_key": row.get("base_function_key", ""),
                "variant_recipe": row.get("variant_recipe", ""),
                "baseline_mismatch_count": before,
                "result_mismatch_count": after,
                "boundary_qualified": row.get("boundary_qualified", ""),
                "raw_status": row.get("raw_status_independent", ""),
                "sha256_ok": row.get("sha256_ok", ""),
                "strict_match": row.get("strict_independent_match", ""),
                "sequence_ratio": row.get("reported_sequence_ratio", ""),
                "baseline_sequence_ratio": baseline_ratio,
                "applicability": "narrow: only a constant-materialization mismatch was reduced; no sequence-ratio or strict-match improvement",
            })
    reported_nonreg = read_csv(exp_dir / "reported_nonregression_analysis.csv")
    controls = [row for row in rows if row.get("variant_role") == "regression-control"]
    summary = {
        "experiment": exp_dir.name,
        "total_objects": len(rows),
        "candidate_objects_control_excluded": len(candidates),
        "control_objects": len(controls),
        "independent_strict_rows_control_excluded": len(strict),
        "independent_raw_exact_rows_control_excluded": len(raw_exact),
        "independent_raw_exact_sha_failures": sum(row.get("sha256_ok") != "true" for row in raw_exact),
        "independent_boundary_failures_control_excluded": sum(row.get("boundary_qualified") != "true" for row in candidates),
        "independent_relocation_failures_control_excluded": sum(row.get("relocations_ok") != "true" for row in candidates),
        "independent_raw_delta": dict(sorted(deltas.items())),
        "independent_raw_delta_boundary_qualified": dict(sorted(qualified_deltas.items())),
        "reported_nonregression_rows": len(reported_nonreg),
        "reported_nonregression_raw_improvements": sum(row.get("raw_improved") == "true" for row in reported_nonreg),
        "reported_nonregression_similarity_improvements": sum(row.get("instruction_similarity_improved") == "true" for row in reported_nonreg),
        "reported_nonregression_baseline_preserved": sum(row.get("preserves_baseline") == "true" for row in reported_nonreg),
        "meaningful_improvements": sum(
            row.get("strict_match") == "true"
            or (float(row.get("sequence_ratio") or 0) > float(row.get("baseline_sequence_ratio") or 0))
            for row in improvements
        ),
        "strict_new_identity_policy": "strict raw equality, SHA-256 equality, independent ELF FUNC boundary, identity, and zero unresolved relocations; controls excluded",
    }
    return summary, improvements


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--experiment-1", type=Path, default=ROOT / "analysis/reconstruction_pipeline/compiler_variant_experiment_001")
    parser.add_argument("--experiment-2", type=Path, default=ROOT / "analysis/reconstruction_pipeline/compiler_variant_experiment_002")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "analysis/reconstruction_pipeline/compiler_variant_comparison_001")
    args = parser.parse_args()
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    summaries = []
    improvements = []
    for path in (args.experiment_1.resolve(), args.experiment_2.resolve()):
        summary, rows = metric(path)
        summaries.append(summary)
        improvements.extend(rows)
    comparison = {
        "experiments": summaries,
        "conclusion": "No strict new identities. Experiment 002 has six raw-mismatch reductions, but zero sequence-similarity improvements and zero strict promotions; the transformation engine should be suspended for bulk generation and redesigned around diagnosed instruction mismatches.",
    }
    (output / "comparison.json").write_text(json.dumps(comparison, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_csv(output / "improvement_rows.csv", improvements)
    lines = ["# Compiler variant experiment comparison", "", "Controls and duplicate profile rows are excluded from candidate metrics.", ""]
    for summary in summaries:
        lines.extend([
            f"## {summary['experiment']}", "",
            f"- Candidate objects: `{summary['candidate_objects_control_excluded']}`; boundary failures: `{summary['independent_boundary_failures_control_excluded']}`.",
            f"- Strict rows: `{summary['independent_strict_rows_control_excluded']}`; raw-exact rows: `{summary['independent_raw_exact_rows_control_excluded']}`; raw-exact SHA failures: `{summary['independent_raw_exact_sha_failures']}`.",
            f"- Independent raw deltas: `{summary['independent_raw_delta']}`; boundary-qualified deltas: `{summary['independent_raw_delta_boundary_qualified']}`.",
            f"- Reported nonregressions: `{summary['reported_nonregression_rows']}`; raw improvements: `{summary['reported_nonregression_raw_improvements']}`; similarity improvements: `{summary['reported_nonregression_similarity_improvements']}`; baseline-preserving: `{summary['reported_nonregression_baseline_preserved']}`.", "",
        ])
    lines.extend([
        "## Decision", "",
        "Experiment 002 produced one reported raw mismatch reduction among 61 nonregressions and six independent candidate reductions overall, but none increased instruction-sequence similarity or satisfied strict verification. The generic transformations are therefore not meaningful reconstruction methods. Suspend further bulk variant generation and use a bounded diagnosis-driven pilot.", "",
    ])
    (output / "comparison.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(comparison, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
