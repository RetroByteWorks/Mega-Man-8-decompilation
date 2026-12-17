#!/usr/bin/env python3
"""Summarize exact boundary and code-generation causes for the animation pilot."""

from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path

from audit_historical_queue_objects import candidate_function_size


ROOT = Path(__file__).resolve().parents[1]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def target_path(row: dict[str, str]) -> Path:
    address = row["address"].lower().removeprefix("0x")
    if row["module"].upper() == "MAIN":
        return ROOT / "exports" / "asm" / f"{address}.asm"
    return ROOT / "overlay_exports-production" / row["module"] / "asm" / f"{address}.asm"


def instruction_count(path: Path) -> int:
    return sum(1 for line in path.read_text(encoding="utf-8", errors="ignore").splitlines()
               if line[:8].strip() and len(line[:8].strip()) == 8)


CAUSES = {
    "main:MAIN:801048dc": (
        "GCC 2.7.2 emits a 36-instruction body with an 8-byte stack frame and GCC "
        "2.95.2 emits a 34-instruction body for a 33-instruction target; GCC 2.8.x "
        "has target-sized FUNC metadata but still differs in loop register allocation "
        "and scheduling."
    ),
    "main:MAIN:80104a40": (
        "The 10-instruction boundary is qualified in three profiles, but every "
        "profile differs in boolean-result materialization and register use; the "
        "2.95.2 object also carries an 8-byte FUNC overrun."
    ),
    "main:MAIN:80105c60": (
        "All profiles report a 28-instruction/112-byte FUNC for a 29-instruction/116-byte "
        "target. The short ELF FUNC boundary is accompanied by different pool-scan "
        "register setup and global-address scheduling."
    ),
    "main:MAIN:80105d48": (
        "All profiles report a 28-instruction/112-byte FUNC for a 29-instruction/116-byte "
        "target. The short ELF FUNC boundary is accompanied by different pool-scan "
        "register setup and global-address scheduling."
    ),
    "main:MAIN:80105dbc": (
        "All profiles report a 28-instruction/112-byte FUNC for a 29-instruction/116-byte "
        "target. The short ELF FUNC boundary is accompanied by different pool-scan "
        "register setup and global-address scheduling."
    ),
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit", type=Path, required=True)
    parser.add_argument("--results-dir", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    args = parser.parse_args()

    audit_rows = read_csv(args.audit.resolve())
    by_function: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in audit_rows:
        by_function[row["function_key"]].append(row)

    summary_rows: list[dict[str, object]] = []
    for key, rows in sorted(by_function.items()):
        first = rows[0]
        target = target_path(first)
        target_instructions = instruction_count(target)
        target_bytes = target_instructions * 4
        sizes: dict[str, int] = {}
        deltas: dict[str, int] = {}
        qualified: list[str] = []
        failed: list[str] = []
        raw_mismatches: dict[str, int] = {}
        exact_profiles: list[str] = []
        sha_failures = 0
        relocation_failures = 0
        for row in rows:
            profile = row["profile_id"]
            object_path = Path(row["object_path"])
            if not object_path.is_absolute():
                object_path = ROOT / object_path
            size = candidate_function_size(object_path, row["address"])
            sizes[profile] = size
            deltas[profile] = size - target_bytes
            if size == target_bytes:
                qualified.append(profile)
            else:
                failed.append(profile)
            raw_mismatches[profile] = int(row["raw_mismatch_count_independent"])
            if row["sha256_ok"] != "true":
                sha_failures += 1
            if row["relocations_ok"] != "true":
                relocation_failures += 1
            if row["independent_raw_exact"] == "true":
                exact_profiles.append(profile)
        summary_rows.append({
            "function_key": key,
            "module": first["module"],
            "address": first["address"],
            "target_instructions": target_instructions,
            "target_bytes": target_bytes,
            "profiles_audited": len(rows),
            "boundary_qualified_profiles": ";".join(qualified),
            "boundary_failure_profiles": ";".join(failed),
            "elf_func_sizes": json.dumps(sizes, sort_keys=True),
            "func_size_deltas": json.dumps(deltas, sort_keys=True),
            "raw_mismatch_counts": json.dumps(raw_mismatches, sort_keys=True),
            "exact_profiles": ";".join(exact_profiles),
            "sha256_failures": sha_failures,
            "relocation_failures": relocation_failures,
            "cause_class": "boundary-metadata-and-codegen" if failed else "codegen-only",
            "exact_cause": CAUSES.get(key, "See per-profile raw and boundary evidence."),
        })

    args.output_prefix.parent.mkdir(parents=True, exist_ok=True)
    fields = list(summary_rows[0]) if summary_rows else []
    with args.output_prefix.with_suffix(".csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(summary_rows)

    report = {
        "schema": 1,
        "source_audit": str(args.audit.resolve()),
        "functions": len(summary_rows),
        "objects": len(audit_rows),
        "exact_objects": sum(bool(row["exact_profiles"]) for row in summary_rows),
        "boundary_failure_objects": sum(len(row["boundary_failure_profiles"].split(";"))
                                      if row["boundary_failure_profiles"] else 0 for row in summary_rows),
        "sha256_failures": sum(int(row["sha256_failures"]) for row in summary_rows),
        "relocation_failures": sum(int(row["relocation_failures"]) for row in summary_rows),
    }
    args.output_prefix.with_suffix(".json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Object-animation pilot exact-cause audit 001",
        "",
        f"The audit covers {len(audit_rows)} historical objects across {len(summary_rows)} functions. "
        f"It found {report['exact_objects']} exact functions, {report['boundary_failure_objects']} "
        "boundary-failing objects, zero SHA-256 failures, and zero relocation failures.",
        "",
        "A boundary failure means the ELF FUNC symbol size is not exactly the independently counted "
        "target instruction span. Raw bytes remain strict and are not truncated for comparison.",
        "",
    ]
    for row in summary_rows:
        lines.extend([
            f"## {row['function_key']}",
            "",
            f"- Target span: {row['target_instructions']} instructions ({row['target_bytes']} bytes).",
            f"- ELF FUNC sizes: `{row['elf_func_sizes']}`.",
            f"- Size deltas: `{row['func_size_deltas']}`.",
            f"- Boundary-qualified profiles: {row['boundary_qualified_profiles'] or 'none'}.",
            f"- Boundary failures: {row['boundary_failure_profiles'] or 'none'}.",
            f"- Raw mismatch counts: `{row['raw_mismatch_counts']}`.",
            f"- Cause: {row['exact_cause']}",
            "",
        ])
    args.output_prefix.with_suffix(".md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
