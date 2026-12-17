#!/usr/bin/env python3
"""Classify ELF FUNC boundary gaps without weakening byte verification.

The historical audit intentionally treats an ELF FUNC size as a hard boundary.
This report adds an evidence-only secondary classification for the known MIPS
delay-slot metadata shape: the object section reaches the target length, the
candidate disassembly has the target instruction count, the FUNC symbol is one
word short, and the target ends in ``jr ra`` plus its delay-slot instruction.
That shape can recover boundary evidence for a later strict comparison; it
never turns a nonmatching object into an exact match and never truncates bytes.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INSTRUCTION = re.compile(r"^\s*([0-9a-fA-F]{8})\s+(.+?)\s*$")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig", errors="replace") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = list(rows[0]) if rows else ["function_key"]
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def target_path(module: str, address: str) -> Path:
    name = address.lower().removeprefix("0x")
    if module.upper() == "MAIN":
        return ROOT / "exports" / "asm" / f"{name}.asm"
    return ROOT / "overlay_exports-production" / module.upper() / "asm" / f"{name}.asm"


def target_instructions(path: Path, address: str) -> tuple[list[tuple[int, str]], list[str]]:
    if not path.is_file():
        return [], ["target-assembly-missing"]
    rows: list[tuple[int, str]] = []
    issues: list[str] = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        match = INSTRUCTION.match(line)
        if match:
            rows.append((int(match.group(1), 16), match.group(2)))
    expected = int(address, 16)
    if not rows:
        issues.append("target-instruction-list-empty")
        return rows, issues
    if rows[0][0] != expected:
        issues.append("target-start-address-disagrees")
    if any(current != previous + 4 for previous, (current, _) in zip((a for a, _ in rows), rows[1:])):
        issues.append("target-instruction-addresses-not-contiguous")
    if len(rows) < 2 or "jr ra" not in rows[-2][1].lower() or "nop" not in rows[-1][1].lower():
        issues.append("target-tail-is-not-jr-delay-slot")
    return rows, issues


def integer(row: dict[str, str], field: str, default: int = -1) -> int:
    try:
        return int(row.get(field, ""))
    except (TypeError, ValueError):
        return default


def classify(row: dict[str, str], target_count: int, target_issues: list[str]) -> tuple[str, str]:
    if target_issues:
        return "target-boundary-extraction-error", ";".join(target_issues)
    function_size = integer(row, "elf_function_size")
    text_size = integer(row, "elf_text_size")
    candidate_count = integer(row, "candidate_instruction_count")
    target_bytes = target_count * 4
    if row.get("boundary_class") == "elf-symbol-missing" or function_size < 0:
        return "missing-symbol-metadata", "ELF FUNC symbol absent or size unavailable"
    if row.get("boundary_class") == "boundary-qualified" and function_size == target_bytes:
        return "section-padding-only", f"FUNC={function_size};text={text_size};target={target_bytes}"
    if text_size < target_bytes:
        return "candidate-text-short", f"FUNC={function_size};text={text_size};target={target_bytes}"
    if function_size == target_bytes - 4 and candidate_count == target_count:
        padding = text_size - target_bytes
        return "assembler-metadata-delay-slot", f"FUNC={function_size};text={text_size};target={target_bytes};padding={padding}"
    return "genuine-size-or-codegen-difference", f"FUNC={function_size};text={text_size};candidate_count={candidate_count};target={target_count}"


def source_choice(paths: str) -> str:
    candidates = [value for value in paths.split(";") if value and (ROOT / value).is_file()]
    candidates.sort(key=lambda value: (0 if "/manual_candidates/" in value else 1, value))
    return candidates[0] if candidates else ""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--functions", type=Path, required=True)
    parser.add_argument("--artifacts", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    functions = {
        row["function_key"]: row
        for row in read_csv(args.functions.resolve())
        if row.get("evidence_disposition") == "boundary-evidence-gap"
    }
    artifacts = [row for row in read_csv(args.artifacts.resolve()) if row.get("function_key") in functions]
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in artifacts:
        grouped[row["function_key"]].append(row)

    artifact_rows: list[dict[str, object]] = []
    function_rows: list[dict[str, object]] = []
    queue: list[dict[str, object]] = []
    artifact_classes: Counter[str] = Counter()
    function_classes: Counter[str] = Counter()
    target_cache: dict[str, tuple[list[tuple[int, str]], list[str]]] = {}

    for key, function in sorted(functions.items()):
        members = grouped.get(key, [])
        if not members:
            function_rows.append({"function_key": key, "classification": "missing-artifact-observation", "artifact_count": 0})
            function_classes["missing-artifact-observation"] += 1
            continue
        per_function: list[tuple[str, dict[str, str], str]] = []
        for row in members:
            cache_key = f"{row.get('module','')}:{row.get('address','')}"
            if cache_key not in target_cache:
                target_cache[cache_key] = target_instructions(target_path(row["module"], row["address"]), row["address"])
            instructions, target_issues = target_cache[cache_key]
            category, evidence = classify(row, len(instructions), target_issues)
            artifact_classes[category] += 1
            per_function.append((category, row, evidence))
            artifact_rows.append({
                "function_key": key,
                "module": row.get("module", ""),
                "address": row.get("address", ""),
                "profile_id": row.get("profile_id", ""),
                "object_path": row.get("object_path", ""),
                "source_path": row.get("source_path", ""),
                "target_instruction_count": len(instructions),
                "target_boundary_issues": ";".join(target_issues),
                "elf_function_size": row.get("elf_function_size", ""),
                "elf_text_size": row.get("elf_text_size", ""),
                "candidate_instruction_count": row.get("candidate_instruction_count", ""),
                "section_padding_bytes": row.get("section_padding_bytes", ""),
                "historical_raw_status": row.get("recheck_status", ""),
                "recheck_mismatch_count": row.get("recheck_mismatch_count", ""),
                "unresolved_after_suffix_resolution": row.get("unresolved_after_suffix_resolution", ""),
                "classification": category,
                "evidence": evidence,
            })

        recoverable = [row for category, row, _ in per_function if category == "assembler-metadata-delay-slot" and integer(row, "unresolved_after_suffix_resolution", 1) == 0]
        sources = source_choice(function.get("source_paths", ""))
        has_target_error = any(category == "target-boundary-extraction-error" for category, _, _ in per_function)
        if recoverable and sources and not has_target_error:
            representative = sorted(recoverable, key=lambda row: (row.get("profile_id", ""), row.get("object_path", "")))[0]
            queue.append({
                "function_key": key,
                "module": function.get("module", representative.get("module", "")),
                "address": function.get("address", representative.get("address", "")),
                # The historical pipeline uses this field to locate target
                # assembly.  Derive it from module identity so a generic or
                # legacy source label cannot route MAIN through an overlay
                # namespace.
                "source": "main" if function.get("module", representative.get("module", "")).upper() == "MAIN" else "overlay",
                "matrix_source_path": sources,
                "matrix_source_type": "existing-candidate-boundary-recovery-recheck",
                "family_id": function.get("family_id", ""),
                "source_provenance": "Existing readable C; no source generated by boundary audit",
                "selection_basis": "Target addresses contiguous; target ends jr ra plus delay slot; object .text reaches target length; ELF FUNC is exactly one word short; unresolved relocations are zero",
                "boundary_evidence": "assembler-metadata-delay-slot",
                "current_raw_status": "nonmatching; strict raw comparison remains required",
                "historical_profiles_observed": ";".join(sorted({row.get("profile_id", "") for row in recoverable})),
                "unresolved_relocations": "0",
                "modern_canonical_status": "pending-recheck",
                "modern_raw_status": "pending-recheck",
                "historical_status": "pending",
            })
            function_class = "recoverable-delay-slot-metadata"
        elif any(category == "genuine-size-or-codegen-difference" for category, _, _ in per_function):
            function_class = "genuine-size-or-codegen-evidence"
        elif any(category == "missing-symbol-metadata" for category, _, _ in per_function):
            function_class = "missing-symbol-metadata-evidence"
        else:
            function_class = "mixed-or-padding-boundary-evidence"
        function_classes[function_class] += 1
        function_rows.append({
            "function_key": key,
            "module": function.get("module", ""),
            "address": function.get("address", ""),
            "artifact_count": len(per_function),
            "classification": function_class,
            "artifact_class_counts": ";".join(f"{name}:{count}" for name, count in sorted(Counter(category for category, _, _ in per_function).items())),
            "source_path": sources,
            "queue_candidate": "true" if any(item["function_key"] == key for item in queue) else "false",
        })

    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    write_csv(output / "boundary_gap_artifacts.csv", artifact_rows)
    write_csv(output / "boundary_gap_functions.csv", function_rows)
    write_csv(output / "historical_verification_queue_boundary_recovery_001.csv", queue)
    summary = {
        "schema": 1,
        "functions_audited": len(functions),
        "artifact_observations_audited": len(artifacts),
        "target_assembly_errors": sum(1 for row in artifact_rows if row["target_boundary_issues"]),
        "artifact_class_counts": dict(sorted(artifact_classes.items())),
        "function_class_counts": dict(sorted(function_classes.items())),
        "boundary_recovery_queue_functions": len(queue),
        "boundary_recovery_queue_policy": "Queue only existing readable C sources with explicit delay-slot metadata evidence and zero unresolved relocations; current raw nonmatches remain nonmatches until full target-byte comparison succeeds.",
        "strict_matching_policy": "No truncation, ignored bytes, inferred boundaries, or promotion from boundary evidence alone.",
    }
    (output / "boundary_gap_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
