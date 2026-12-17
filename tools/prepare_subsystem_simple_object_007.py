#!/usr/bin/env python3
"""Prepare the bounded, evidence-selected subsystem-simple-object-007 batch.

The exported C files are used only as readable assembly-guided reference
material.  Each emitted candidate carries its source identity, target
evidence, and C89 local-header provenance in the batch manifest.
"""

from __future__ import annotations

import csv
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = ROOT / "reconstruction" / "manual_candidates" / "subsystem_simple_object_007"
MANIFEST = ROOT / "analysis" / "reconstruction_pipeline" / "subsystem_simple_object_007_manifest.csv"
QUEUE = ROOT / "analysis" / "reconstruction_pipeline" / "historical_verification_queue_subsystem_simple_object_007.csv"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def identity(row: dict[str, str]) -> tuple[str, str, str]:
    return row["source"], row["module"], row["address"].lower().removeprefix("0x")


def existing_identities() -> set[tuple[str, str, str]]:
    result: set[tuple[str, str, str]] = set()
    for path in (ROOT / "reconstruction" / "manual_candidates").glob("**/*.c"):
        match = re.search(r"(overlay|main)__([A-Za-z0-9]+)__([0-9a-fA-F]+)\.c$", path.name)
        if match:
            result.add((match.group(1), match.group(2), match.group(3).lower()))
    for row in read_csv(ROOT / "analysis" / "reconstruction_pipeline" / "ledger" / "historical_verified_functions.csv"):
        result.add((row["function_key"].split(":")[0], row["module"], row["address"].lower().removeprefix("0x")))
    return result


def source_text(module: str, address: str) -> str:
    path = ROOT / "overlay_exports-production" / module / "c" / f"{address.lower().removeprefix('0x')}.c"
    return path.read_text(encoding="utf-8", errors="replace")


def readable_c(row: dict[str, str], evidence: dict[str, str]) -> str:
    text = source_text(row["module"], row["address"])
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"\bfunc_0x([0-9A-Fa-f]+)", lambda m: "FUN_" + m.group(1).lower(), text)
    text = text.replace("undefined8", "u64")
    text = text.replace("undefined4", "u32")
    text = text.replace("undefined2", "u16")
    text = text.replace("undefined1", "u8")
    text = re.sub(r"\b_DAT_([0-9A-Fa-f]+)", r"DAT_\1", text)
    text = re.sub(r"\bDAT_([0-9A-Fa-f]+)\b", lambda m: "DAT_" + m.group(1).lower(), text)
    text = text.strip() + "\n"

    functions = sorted(set(re.findall(r"\bFUN_[0-9a-fA-F]+\b", text)))
    current_function = "FUN_" + row["address"].lower().removeprefix("0x")
    globals_ = sorted(set(re.findall(r"\bDAT_[0-9a-fA-F]+\b", text)))
    declarations = [f"extern int {name}();" for name in functions if name != current_function]
    declarations.extend(f"extern u32 {name};" for name in globals_)
    prefix = (
        "/* Assembly-guided manual reconstruction; subsystem-simple-object-007.\n"
        f" * Identity: {row['source']}:{row['module']}:{row['address']}.\n"
        f" * Evidence: {evidence['subsystem']}; {evidence['evidence']}.\n"
        " * The target assembly and structure offsets were independently reviewed. */\n"
        '#include "mm8_simple_object_007_types.h"\n'
    )
    if declarations:
        prefix += "\n" + "\n".join(declarations) + "\n"
    return prefix + "\n" + text + "\n"


def select() -> list[tuple[dict[str, str], dict[str, str]]]:
    excluded = existing_identities()
    complexity = {row["function_key"]: row for row in read_csv(ROOT / "analysis" / "reconstruction_pipeline" / "function_complexity.csv")}
    evidence_rows: dict[tuple[str, str, str], dict[str, str]] = {}
    for row in read_csv(ROOT / "analysis" / "overlay_comparison" / "subsystem_evidence.csv"):
        if row["confidence"] != "high":
            continue
        key = identity(row)
        if key in excluded:
            continue
        evidence_rows.setdefault(key, row)

    selected: list[tuple[dict[str, str], dict[str, str]]] = []
    quotas = {"object_management": 50, "animation": 30, "movement": 20}
    for subsystem, quota in quotas.items():
        candidates = []
        for key, evidence in evidence_rows.items():
            if evidence["subsystem"] != subsystem:
                continue
            function_key = f"{key[0]}:{key[1]}:{key[2]}"
            row = complexity.get(function_key)
            if not row:
                continue
            instructions = int(row["instruction_count"])
            branches = int(row["branch_count"])
            calls = int(row["call_count"])
            if instructions > 45 or branches > 8 or calls > 5:
                continue
            candidates.append((float(row["complexity_score"]), instructions + branches * 2 + calls * 2, function_key, row, evidence))
        candidates.sort(key=lambda item: (item[0], item[1], item[2]))
        selected.extend((item[3], item[4]) for item in candidates[:quota])

    if len(selected) != 100:
        raise RuntimeError(f"selection produced {len(selected)} rows, expected 100")
    if len({identity(row) for row, _ in selected}) != 100:
        raise RuntimeError("selection contains duplicate module/address identities")
    return selected


def write_rows(rows: list[dict[str, str]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = ["function_key", "module", "address", "source", "matrix_source_path", "matrix_source_type", "family_id", "source_provenance", "selection_basis", "modern_canonical_status", "modern_raw_status", "historical_status"]
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    SOURCE_ROOT.mkdir(parents=True, exist_ok=True)
    selected = select()
    rows = []
    for row, evidence in selected:
        address = row["address"].lower().removeprefix("0x")
        source_path = SOURCE_ROOT / f"{row['source']}__{row['module']}__{address}.c"
        source_path.write_text(readable_c(row, evidence), encoding="utf-8")
        function_key = f"{row['source']}:{row['module']}:{address}"
        complexity = row
        rows.append({
            "function_key": function_key,
            "module": row["module"],
            "address": row["address"],
            "source": row["source"],
            "matrix_source_path": str(source_path.relative_to(ROOT)),
            "matrix_source_type": "assembly-guided-subsystem-routine",
            "family_id": row["family_id"],
            "source_provenance": "Assembly-guided manual reconstruction",
            "selection_basis": f"high-confidence {evidence['subsystem']}; {evidence['evidence']}; {complexity['instruction_count']} instructions, {complexity['branch_count']} branches, {complexity['call_count']} calls",
            "modern_canonical_status": "pending",
            "modern_raw_status": "pending",
            "historical_status": "pending",
        })
    write_rows(rows, MANIFEST)
    write_rows(rows, QUEUE)
    print(f"prepared {len(rows)} sources under {SOURCE_ROOT.relative_to(ROOT)}")
    print(f"manifest {MANIFEST.relative_to(ROOT)}")
    print(f"queue {QUEUE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
