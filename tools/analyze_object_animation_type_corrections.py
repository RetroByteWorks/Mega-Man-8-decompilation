#!/usr/bin/env python3
"""Audit the 26 confirmed type conflicts against prior generated instructions."""

from __future__ import annotations

import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RANKED = ROOT / "analysis/object_animation_subsystem_001/ranked_270_candidates.csv"
PILOT_AUDIT = ROOT / "analysis/reconstruction_pipeline/historical_runs/object_animation_subsystem_001/independent_sha_boundary_audit.csv"
OUT = ROOT / "analysis/object_animation_subsystem_001/type_correction_analysis.csv"
SUMMARY = ROOT / "analysis/object_animation_subsystem_001/type_correction_analysis.json"
REPORT = ROOT / "analysis/object_animation_subsystem_001/type_correction_analysis.md"
OP_RE = re.compile(r"^(lbu|lb|lhu|lh|lw|sb|sh|sw|lwc2|swc2)[^,]*,(?:0x)?([0-9a-f]+)\(")
PROFILE = "gcc-2.7.2-psx-o2-g0"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def extract_ops(tokens: str) -> dict[int, list[str]]:
    result: dict[int, list[str]] = {}
    for token in tokens.split(" | "):
        match = OP_RE.search(token)
        if match:
            result.setdefault(int(match.group(2), 16), []).append(match.group(1))
    return result


def source_status_path(source_path: str) -> list[Path]:
    marker = "reconstruction/manual_candidates/"
    if marker not in source_path:
        return [ROOT / "analysis/reconstruction_pipeline/historical_272_matrix30_status.csv"]
    relative = source_path.split(marker, 1)[1]
    folder = relative.split("/", 1)[0]
    return [
        ROOT / "analysis/reconstruction_pipeline/historical_runs" / folder / "profiles" / PROFILE / "historical_status.csv",
        ROOT / "analysis/reconstruction_pipeline" / folder / f"{folder}_status.csv",
    ]


def find_status(row: dict[str, str]) -> dict[str, str] | None:
    for path in source_status_path(row.get("candidate_source_path", "")):
        if not path.is_file():
            continue
        for candidate in read_csv(path):
            if candidate.get("function_key") == row["function_key"] and candidate.get("source_path", "") == row.get("candidate_source_path", ""):
                return candidate
        for candidate in read_csv(path):
            if candidate.get("function_key") == row["function_key"]:
                return candidate
    return None


def main() -> int:
    ranked = [
        row for row in read_csv(RANKED)
        if row["confirmed_width_correction_count"] != "0" or row["confirmed_signedness_correction_count"] != "0"
    ]
    pilot_audit = {(row["function_key"], row["profile_id"]): row for row in read_csv(PILOT_AUDIT)}
    output = []
    for row in ranked:
        offsets = sorted({
            int(value, 16)
            for field in ("confirmed_width_correction_offsets", "confirmed_signedness_correction_offsets")
            for value in row[field].split(";") if value
        })
        status = find_status(row)
        target_ops = extract_ops(status.get("target_tokens", "")) if status else {}
        candidate_ops = extract_ops(status.get("candidate_tokens", "")) if status else {}
        comparisons = []
        for offset in offsets:
            target = "/".join(target_ops.get(offset, [])) or "missing"
            previous = "/".join(candidate_ops.get(offset, [])) or "missing"
            comparisons.append(f"0x{offset:02x}:{target}>{previous}")
        operation_conflict = any(
            target_ops.get(offset) and candidate_ops.get(offset) and target_ops[offset] != candidate_ops[offset]
            for offset in offsets
        )
        source_kind = "matrix-stub" if "reconstruction/matrix_sources/" in row.get("candidate_source_path", "") else "readable-c"
        if source_kind == "matrix-stub":
            cause_class = "unreadable-source-stub"
            expected = "No source correction justified; replace compile-only stub only after independent readable C evidence."
        elif status is None:
            cause_class = "prior-instruction-evidence-unavailable"
            expected = "Do not modify source until a prior instruction report is available."
        elif operation_conflict:
            cause_class = "type-operation-correction-justified"
            expected = "Correct only the field/global declaration or cast that changes the reported load/store opcode; then compare register allocation and delay slots."
        else:
            cause_class = "catalogue-conflict-not-source-opcode"
            expected = "The target uses the catalogued width/sign operation already emitted by the prior source; investigate structure role, control flow, registers, and scheduling instead."
        pilot_rows = [row2 for (key, _), row2 in pilot_audit.items() if key == row["function_key"]]
        boundary_profiles = ";".join(sorted({r["profile_id"] for r in pilot_rows if r["identity_and_boundary_ok"] != "true"}))
        output.append({
            "function_key": row["function_key"],
            "source": row["candidate_source_path"],
            "source_kind": source_kind,
            "conflict_priority": "width" if row["confirmed_width_correction_count"] != "0" else "signedness",
            "confirmed_width_offsets": row["confirmed_width_correction_offsets"],
            "confirmed_signedness_offsets": row["confirmed_signedness_correction_offsets"],
            "prior_profile": PROFILE if status else "unavailable",
            "target_ops_at_conflict": ";".join(comparisons),
            "operation_conflict_with_prior_candidate": str(operation_conflict).lower(),
            "historical_best_raw_mismatches": row.get("historical_min_raw_mismatches", ""),
            "pilot_boundary_failure_profiles": boundary_profiles,
            "cause_class": cause_class,
            "expected_instruction_improvement": expected,
        })
    output.sort(key=lambda row: (row["conflict_priority"] != "width", row["function_key"]))
    with OUT.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(output[0]))
        writer.writeheader()
        writer.writerows(output)
    summary = {
        "confirmed_conflicts": len(output),
        "width_conflict_candidates": sum(row["conflict_priority"] == "width" for row in output),
        "signedness_conflict_candidates": sum(row["conflict_priority"] == "signedness" for row in output),
        "readable_c_candidates": sum(row["source_kind"] == "readable-c" for row in output),
        "matrix_stubs": sum(row["source_kind"] == "matrix-stub" for row in output),
        "prior_instruction_evidence_available": sum(row["prior_profile"] != "unavailable" for row in output),
        "source_opcode_corrections_justified": sum(row["cause_class"] == "type-operation-correction-justified" for row in output),
        "catalogue_conflicts_not_source_opcode": sum(row["cause_class"] == "catalogue-conflict-not-source-opcode" for row in output),
        "unreadable_source_stubs": sum(row["cause_class"] == "unreadable-source-stub" for row in output),
        "pilot_objects_audited": 20,
        "pilot_exact_objects": 0,
        "pilot_boundary_failures": 15,
        "pilot_sha256_failures": 0,
        "pilot_relocation_failures": 0,
        "pilot_unresolved_relocations": 0,
        "strict_policy": "type evidence never waives raw bytes, independent boundaries, SHA-256 equality, or relocation resolution",
    }
    SUMMARY.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    report = [
        "# Object-animation pilot and type-correction audit 001",
        "",
        "The external pilot produced 20/20 compile-ready and object-ready historical objects across GCC 2.7.2, 2.8.0, 2.8.1, and 2.95.2. It produced zero exact objects, zero SHA-256 failures, zero relocation failures, and zero unresolved relocations.",
        "",
        "Fifteen objects fail independent boundary qualification because their ELF `FUNC` size metadata differs from the target byte length; these are metadata failures, not waived matches. The remaining five have target-sized function metadata, but all 20 remain strict raw nonmatches.",
        "",
        f"The 26 confirmed field conflicts contain {summary['width_conflict_candidates']} width-priority and {summary['signedness_conflict_candidates']} signedness-priority candidates. The per-candidate table compares target and prior generated memory operations. Only rows classified `type-operation-correction-justified` are eligible for a source correction; catalogue conflicts that the previous source already emits are not rewritten.",
        "",
        "No compile-only matrix stub is treated as readable C evidence. All source versions remain in their original paths; any corrected source must be placed in a separate campaign directory.",
    ]
    REPORT.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
