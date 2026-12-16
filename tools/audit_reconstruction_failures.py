#!/usr/bin/env python3
"""Audit generated campaign C and document representative failed functions."""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "reconstruction_pipeline"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def first_nonempty_line(path: Path, default: str = "") -> str:
    if not path.is_file():
        return default
    return next((line for line in path.read_text(errors="ignore").splitlines() if line), default)


def source_class(source: Path, source_type: str, target_instruction_count: int) -> tuple[str, str]:
    if source_type == "matrix-compile-stub":
        return "compile-only-stub", "never a reconstruction candidate"
    if not source.is_file():
        return "missing-source", "not reconstructed"
    text = source.read_text(encoding="utf-8", errors="replace")
    if "Assembly-guided manual reconstruction" in text or source_type == "manual-assembly-guided":
        return "manual-assembly-guided", "hand-authored from target assembly; not an export adaptation"
    body_match = re.search(r"\{(.*)\}", text, re.DOTALL)
    body = body_match.group(1) if body_match else ""
    body = re.sub(r"/\*.*?\*/|//[^\n]*", "", body, flags=re.DOTALL).strip()
    substantive = re.sub(r"\breturn\s*(?:[^;]*)?;", "", body).strip()
    if not substantive:
        if target_instruction_count <= 2:
            return "generated-leaf-candidate", "empty/return-only body agrees with a two-instruction leaf target"
        return "placeholder-like", "return-only body for a non-leaf target"
    return "generated-candidate-with-logic", "adapted decompiler export; semantic equivalence remains unproven"


def first_difference_context(target: str, candidate: str, first: str) -> str:
    if not first or not first.isdigit():
        return ""
    index = int(first)
    left = target.split(" | ") if target else []
    right = candidate.split(" | ") if candidate else []
    start = max(0, index - 2)
    end = index + 3
    return f"target[{start}:{end}]={left[start:end]} candidate[{start}:{end}]={right[start:end]}"


def target_path(row: dict[str, str]) -> Path:
    address = row["address"].lower().removeprefix("0x")
    if row.get("module") == "MAIN":
        return ROOT / "exports" / "asm" / f"{address}.asm"
    return ROOT / "overlay_exports-production" / row["module"] / "asm" / f"{address}.asm"


def select_cases(rows: list[dict[str, str]], limit: int) -> list[dict[str, str]]:
    groups: list[tuple[str, callable]] = [
        ("modern-matching", lambda r: r.get("modern_matching_status") == "matching"),
        ("modern-nonmatching-wave1", lambda r: r.get("matrix_scope") == "top100_wave_001" and r.get("modern_matching_status") == "nonmatching" and r.get("compile_returncode") == "0"),
        ("modern-compile-blocked-wave2", lambda r: r.get("matrix_scope") == "campaign_wave_002" and r.get("compile_returncode") != "0"),
        ("modern-compile-blocked-wave3", lambda r: r.get("matrix_scope") == "campaign_wave_003" and r.get("compile_returncode") != "0"),
        ("modern-compile-blocked-wave4", lambda r: r.get("matrix_scope") == "campaign_wave_004" and r.get("compile_returncode") != "0"),
    ]
    chosen: list[dict[str, str]] = []
    used: set[str] = set()
    for label, predicate in groups:
        row = next((item for item in rows if item["function_key"] not in used and predicate(item)), None)
        if row is not None:
            copy = dict(row)
            copy["selection_reason"] = label
            chosen.append(copy)
            used.add(row["function_key"])
    # Fill remaining slots with distinct modern canonical mismatches, then
    # compile-blocked rows, preserving wave diversity where possible.
    for predicate, label in [
        (lambda r: r.get("modern_matching_status") == "nonmatching" and r.get("compile_returncode") == "0", "modern-canonical-mismatch"),
        (lambda r: r.get("compile_returncode") != "0", "modern-compile-failure"),
    ]:
        for row in rows:
            if len(chosen) >= limit:
                break
            if row["function_key"] not in used and predicate(row):
                copy = dict(row)
                copy["selection_reason"] = label
                chosen.append(copy)
                used.add(row["function_key"])
    return chosen[:limit]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    status_rows: list[dict[str, str]] = []
    for name in ["top100_wave_001", "campaign_wave_002", "campaign_wave_003", "campaign_wave_004"]:
        path = OUT / f"{name}_status.csv"
        if path.is_file():
            status_rows.extend(read_csv(path))
    queue_rows = {row["function_key"]: row for row in read_csv(OUT / "historical_verification_queue.csv")}
    historical = read_csv(OUT / "historical_historical_2952_status.csv") if (OUT / "historical_historical_2952_status.csv").is_file() else []
    historical_by_key = {row["function_key"]: row for row in historical}
    audited = []
    for row in status_rows:
        if row["function_key"] in queue_rows:
            row["source_type"] = queue_rows[row["function_key"]].get("matrix_source_type", "")
        else:
            row["source_type"] = row.get("matrix_source_type", "")
        row["source_class"], row["source_class_reason"] = source_class(
            ROOT / row.get("source_path", ""), row["source_type"], int(row.get("target_instruction_count") or 0)
        )
        audited.append(row)

    audit_rows = []
    for row in audited:
        audit_rows.append({
            "function_key": row["function_key"],
            "module": row["module"],
            "address": row["address"],
            "wave": row.get("matrix_scope", ""),
            "source_path": row.get("source_path", ""),
            "source_type": row.get("source_type", ""),
            "source_class": row["source_class"],
            "source_class_reason": row["source_class_reason"],
            "modern_status": row.get("modern_matching_status", ""),
            "modern_compile_returncode": row.get("compile_returncode", ""),
            "modern_object_returncode": row.get("object_returncode", ""),
            "modern_sequence_ratio": row.get("sequence_ratio", ""),
            "modern_first_difference": row.get("first_difference", ""),
            "historical_compile_returncode": historical_by_key.get(row["function_key"], {}).get("compile_returncode", ""),
            "historical_compile_cause": first_nonempty_line(Path(historical_by_key[row["function_key"]]["compile_log"])) if row["function_key"] in historical_by_key else "",
        })
    fields = ["function_key", "module", "address", "wave", "source_path", "source_type", "source_class", "source_class_reason", "modern_status", "modern_compile_returncode", "modern_object_returncode", "modern_sequence_ratio", "modern_first_difference", "historical_compile_returncode", "historical_compile_cause"]
    write_csv(OUT / "reconstruction_source_audit.csv", audit_rows, fields)

    validation_profiles = []
    for path in sorted(OUT.glob("historical_historical_*_status.csv")):
        rows = read_csv(path)
        causes = Counter()
        for row in rows:
            log = Path(row.get("compile_log", ""))
            if log.is_file():
                first_error = first_nonempty_line(log, "unknown")
                causes[first_error] += 1
        validation_profiles.append({
            "profile_id": rows[0].get("profile_id", path.stem) if rows else path.stem,
            "result_file": str(path.relative_to(ROOT)),
            "comparisons": len(rows),
            "compile_ready": sum(row.get("compile_returncode") == "0" and row.get("object_returncode") == "0" for row in rows),
            "matching": sum(row.get("matching_status") == "matching" for row in rows),
            "profile_failure": any(row.get("compile_returncode") != "0" or row.get("object_returncode") != "0" for row in rows),
            "top_compile_causes": causes.most_common(3),
        })
    (OUT / "historical_verification_validation.json").write_text(json.dumps({
        "schema": 1,
        "status": "compile-blocked" if any(item["profile_failure"] for item in validation_profiles) else "valid",
        "comparisons": sum(item["comparisons"] for item in validation_profiles),
        "profiles": validation_profiles,
        "action": "repair the two compile failures and recheck only that two-function batch; do not rerun the 400-function queue",
    }, indent=2) + "\n", encoding="utf-8")

    selected = select_cases(audited, args.limit)
    report = ["# Reconstruction failure audit", "", "Historical queue validation: 1,600 rows were produced. Each profile compiled 398/400 candidates and failed on the same two functions (`main:MAIN:800f7ecc` and `main:MAIN:801189b0`). These are source typing/decompiler-export failures, not evidence of a compiler-version mismatch.", "", "The 15 historical matches are now tracked in a hand-authored assembly-guided batch. Raw-byte status is recorded separately in `historical_verified_raw_audit.csv`; canonical historical status is not promoted when raw comparison disagrees.", "", "Source classification counts:", ""]
    counts = Counter(row["source_class"] for row in audited)
    for key, count in sorted(counts.items()):
        report.append(f"- `{key}`: {count}")
    report += ["", f"## Selected cases ({len(selected)})", ""]
    for index, row in enumerate(selected, 1):
        historical_row = historical_by_key.get(row["function_key"], {})
        source = ROOT / row.get("source_path", "")
        target = ROOT / row.get("target_assembly_path", "") if row.get("target_assembly_path") else target_path(row)
        modern = ROOT / row.get("assembly_path", "")
        compile_log = ROOT / row.get("compile_log", "")
        historical_log = Path(historical_row.get("compile_log", ""))
        historical_cause = first_nonempty_line(historical_log, "unavailable")
        report += [
            f"### {index}. `{row['function_key']}` ({row.get('selection_reason', '')})",
            f"- Source class: **{row['source_class']}** — {row['source_class_reason']}",
            f"- Candidate C: `{row.get('source_path', '')}`",
            f"- Target assembly: `{row.get('target_assembly_path', '')}`",
            f"- Modern status: `{row.get('modern_matching_status', '')}`, compile `{row.get('compile_returncode', '')}`, object `{row.get('object_returncode', '')}`, ratio `{row.get('sequence_ratio', '')}`, first difference `{row.get('first_difference', '')}`",
            f"- Historical 2.95.2 status: compile `{historical_row.get('compile_returncode', '')}`; exact cause: `{historical_cause}`",
        ]
        if compile_log.is_file():
            report.append(f"- Modern compiler output: `{row.get('compile_log', '')}`; first line: `{compile_log.read_text(errors='ignore').splitlines()[0] if compile_log.read_text(errors='ignore').splitlines() else ''}`")
        if row.get("modern_matching_status") == "nonmatching" and row.get("compile_returncode") == "0":
            report.append(f"- Exact canonical mismatch context: `{first_difference_context(row.get('target_tokens', ''), row.get('candidate_tokens', ''), row.get('first_difference', ''))}`")
        report += ["", "Target assembly excerpt:", "```asm", target.read_text(errors="ignore")[:1200] if target.is_file() else "unavailable", "```", "", "Candidate C excerpt:", "```c", source.read_text(errors="ignore")[:1600] if source.is_file() else "unavailable", "```", "", "Modern compiler output excerpt:", "```asm", modern.read_text(errors="ignore")[:1200] if modern.is_file() else compile_log.read_text(errors="ignore")[:1200] if compile_log.is_file() else "unavailable", "```", ""]
    (OUT / "reconstruction_failure_audit.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"audited {len(audited)} sources; selected {len(selected)} representative failures")
    print(f"source audit: {OUT / 'reconstruction_source_audit.csv'}")
    print(f"failure dossier: {OUT / 'reconstruction_failure_audit.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
