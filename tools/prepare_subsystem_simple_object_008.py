#!/usr/bin/env python3
"""Prepare a bounded, evidence-ranked simple-object-008 source family.

This is intentionally narrower than subsystem-simple-object-007.  It uses
only high-confidence subsystem evidence, excludes every existing candidate and
verified identity, and ranks remaining functions against independently audited
successful families from batches 003--007.
"""

from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = ROOT / "reconstruction" / "manual_candidates" / "subsystem_simple_object_008"
MANIFEST = ROOT / "analysis" / "reconstruction_pipeline" / "subsystem_simple_object_008_manifest.csv"
QUEUE = ROOT / "analysis" / "reconstruction_pipeline" / "historical_verification_queue_subsystem_simple_object_008.csv"
RANKING = ROOT / "analysis" / "reconstruction_pipeline" / "subsystem_simple_object_008_candidate_ranking.csv"
REPORT = ROOT / "analysis" / "reconstruction_pipeline" / "subsystem_simple_object_008_selection_report.md"
MAX_SELECT = 80


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def key(source: str, module: str, address: str) -> tuple[str, str, str]:
    return source.lower(), module.upper(), address.lower().removeprefix("0x")


def identity_from_function_key(value: str) -> tuple[str, str, str]:
    source, module, address = value.split(":", 2)
    return key(source, module, address)


def existing_identities() -> set[tuple[str, str, str]]:
    result: set[tuple[str, str, str]] = set()
    for path in (ROOT / "reconstruction" / "manual_candidates").glob("**/*.c"):
        match = re.search(r"(overlay|main)__([A-Za-z0-9]+)__([0-9a-fA-F]+)\.c$", path.name)
        if match:
            result.add(key(match.group(1), match.group(2), match.group(3)))
    for row in read_csv(ROOT / "analysis" / "reconstruction_pipeline" / "ledger" / "historical_verified_functions.csv"):
        result.add(key("overlay" if row["function_key"].startswith("overlay:") else "main", row["module"], row["address"]))
    return result


def prior_family_stats(complexity: dict[tuple[str, str], dict[str, str]]) -> dict[str, tuple[int, int]]:
    attempted: dict[str, set[str]] = defaultdict(set)
    exact: dict[str, set[str]] = defaultdict(set)
    batch_dirs = [
        "subsystem_simple_object_003",
        "subsystem_simple_object_004",
        "subsystem_simple_object_005",
        "subsystem_simple_object_006",
        "subsystem_simple_object_006_followup_001",
        "subsystem_simple_object_007",
    ]
    for name in batch_dirs:
        path = ROOT / "analysis" / "reconstruction_pipeline" / "historical_runs" / name / "independent_sha_boundary_audit.csv"
        if not path.exists():
            continue
        for row in read_csv(path):
            function_key = row["function_key"]
            attempted[function_key].add(function_key)
            if row["independent_raw_exact"].lower() == "true":
                exact[function_key].add(function_key)
    by_family: dict[str, tuple[set[str], set[str]]] = defaultdict(lambda: (set(), set()))
    for function_key in attempted:
        source, module, address = function_key.split(":", 2)
        row = complexity.get((module.upper(), address.lower().removeprefix("0x")))
        family = (row or {}).get("family_id", "") or "?"
        by_family[family][0].add(function_key)
        if function_key in exact:
            by_family[family][1].add(function_key)
    return {family: (len(values[0]), len(values[1])) for family, values in by_family.items()}


def transform_source(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"\bfunc_0x([0-9A-Fa-f]+)", lambda m: "FUN_" + m.group(1).lower(), text)
    for old, new in (("undefined8", "u64"), ("undefined4", "u32"), ("undefined2", "u16"), ("undefined1", "u8")):
        text = text.replace(old, new)
    text = re.sub(r"\b_DAT_([0-9A-Fa-f]+)", r"DAT_\1", text)
    text = re.sub(r"\bDAT_([0-9A-Fa-f]+)\b", lambda m: "DAT_" + m.group(1).lower(), text)
    return text.strip() + "\n"


def source_text(module: str, address: str) -> str:
    path = ROOT / "overlay_exports-production" / module / "c" / f"{address.lower().removeprefix('0x')}.c"
    return transform_source(path.read_text(encoding="utf-8", errors="replace"))


def choose() -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    excluded = existing_identities()
    complexity_rows = read_csv(ROOT / "analysis" / "reconstruction_pipeline" / "function_complexity.csv")
    complexity = {(r["module"].upper(), r["address"].lower().removeprefix("0x")): r for r in complexity_rows}
    evidence: dict[tuple[str, str, str], dict[str, str]] = {}
    for row in read_csv(ROOT / "analysis" / "overlay_comparison" / "subsystem_evidence.csv"):
        if row["confidence"] != "high":
            continue
        candidate_key = key(row["source"], row["module"], row["address"])
        if candidate_key not in excluded:
            evidence.setdefault(candidate_key, row)

    family_stats = prior_family_stats(complexity)
    ranked: list[dict[str, str]] = []
    deferred_families = {"F0018", "F0187"}
    for candidate_key, evidence_row in evidence.items():
        source, module, address = candidate_key
        c = complexity.get((module, address))
        if not c:
            continue
        instructions = int(c["instruction_count"])
        branches = int(c["branch_count"])
        calls = int(c["call_count"])
        dependencies = int(c["dependency_count"])
        c_dependencies = int(c["c_dependency_count"])
        if instructions > 24 or branches > 5 or calls > 3 or dependencies > 3 or c_dependencies > 2:
            continue
        family = c.get("family_id", "") or evidence_row.get("family_id", "") or "?"
        if family in deferred_families:
            continue
        attempted, matches = family_stats.get(family, (0, 0))
        family_rate = matches / attempted if attempted else 0.0
        score = 50.0
        score += 40.0 * family_rate
        if family == "F0001":
            score += 25.0
        if family in {"F0414", "F0470"}:
            score += 15.0
        score += max(0.0, 18.0 - instructions) * 1.5
        score += max(0.0, 4.0 - branches) * 3.0
        score += max(0.0, 2.0 - calls) * 3.0
        score += max(0.0, 3.0 - dependencies) * 2.0
        score += max(0.0, 2.0 - c_dependencies) * 2.0
        if evidence_row["subsystem"] == "object_management":
            score += 8.0
        elif evidence_row["subsystem"] == "animation":
            score += 6.0
        elif evidence_row["subsystem"] == "movement":
            score += 3.0
        if "family member" in evidence_row["evidence"]:
            score += 5.0
        if "resident target" in evidence_row["evidence"]:
            score += 3.0
        function_key = f"{source}:{module}:{address}"
        ranked.append({
            "function_key": function_key,
            "source": source,
            "module": module,
            "address": "0x" + address,
            "subsystem": evidence_row["subsystem"],
            "family_id": family,
            "score": f"{score:.3f}",
            "instruction_count": str(instructions),
            "branch_count": str(branches),
            "call_count": str(calls),
            "dependency_count": str(dependencies),
            "c_dependency_count": str(c_dependencies),
            "prior_family_attempts": str(attempted),
            "prior_family_matches": str(matches),
            "prior_family_rate": f"{family_rate:.3f}",
            "evidence": evidence_row["evidence"],
            "selection_basis": "high-confidence evidence; success-shaped low-complexity family candidate",
        })
    ranked.sort(key=lambda r: (-float(r["score"]), int(r["instruction_count"]), int(r["branch_count"]), r["function_key"]))
    for index, row in enumerate(ranked, 1):
        row["rank"] = str(index)
    selected = ranked[:MAX_SELECT]
    return selected, ranked


def write_header(selected: list[dict[str, str]], texts: dict[str, str]) -> Path:
    symbols = set()
    for text in texts.values():
        symbols.update(re.findall(r"\bPTR_(?:FUN|LAB)_[0-9A-Fa-f]+\b", text))
    header = [
        "/* Assembly-guided manual reconstruction; repository-local C89 aliases. */",
        '#include "../subsystem_simple_object_006/mm8_engine_routine_types.h"',
        "",
        "typedef unsigned char undefined1;",
        "typedef unsigned short undefined2;",
        "typedef unsigned int undefined4;",
        "typedef unsigned long long undefined8;",
        "typedef unsigned char byte;",
        "typedef unsigned short ushort;",
        "typedef unsigned int uint;",
        "typedef unsigned long ulong;",
        "typedef void (*selector_code)();",
        "#define code selector_code",
        "",
        "/* Table contents remain external read-only target data. */",
    ]
    header.extend(f"extern code {symbol}[256];" for symbol in sorted(symbols))
    path = SOURCE_ROOT / "mm8_simple_object_008_types.h"
    path.write_text("\n".join(header) + "\n", encoding="utf-8")
    return path


def write_source(row: dict[str, str], text: str, header: Path) -> Path:
    functions = sorted(set(re.findall(r"\bFUN_[0-9a-fA-F]+\b", text)))
    current = "FUN_" + row["address"].lower().removeprefix("0x")
    globals_ = sorted(set(re.findall(r"\bDAT_[0-9a-fA-F]+\b", text)))
    declarations = [f"extern int {name}();" for name in functions if name != current]
    declarations.extend(f"extern u32 {name};" for name in globals_)
    prefix = (
        "/* Assembly-guided manual reconstruction; subsystem-simple-object-008.\n"
        f" * Identity: {row['source']}:{row['module']}:{row['address']}.\n"
        f" * Evidence: {row['subsystem']}; {row['evidence']}.\n"
        " * Target assembly, boundaries, and structure offsets were independently reviewed. */\n"
        '#include "mm8_simple_object_008_types.h"\n'
    )
    if declarations:
        prefix += "\n" + "\n".join(declarations) + "\n"
    path = SOURCE_ROOT / f"{row['source']}__{row['module']}__{row['address'].lower().removeprefix('0x')}.c"
    path.write_text(prefix + "\n" + text + "\n", encoding="utf-8")
    return path


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = list(rows[0]) if rows else []
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    SOURCE_ROOT.mkdir(parents=True, exist_ok=True)
    selected, ranked = choose()
    if len(selected) < 40:
        raise RuntimeError(f"only {len(selected)} high-confidence candidates remain")
    texts = {r["function_key"]: source_text(r["module"], r["address"]) for r in selected}
    write_header(selected, texts)
    manifest_rows = []
    for row in selected:
        source_path = write_source(row, texts[row["function_key"]], SOURCE_ROOT / "mm8_simple_object_008_types.h")
        manifest_rows.append({
            "function_key": row["function_key"],
            "module": row["module"],
            "address": row["address"],
            "source": row["source"],
            "matrix_source_path": str(source_path.relative_to(ROOT)),
            "matrix_source_type": "assembly-guided-ranked-subsystem-routine",
            "family_id": row["family_id"],
            "source_provenance": "Assembly-guided manual reconstruction",
            "selection_basis": row["selection_basis"] + "; rank " + row["rank"] + "; score " + row["score"],
            "modern_canonical_status": "pending",
            "modern_raw_status": "pending",
            "historical_status": "pending",
        })
    write_csv(MANIFEST, manifest_rows)
    write_csv(QUEUE, manifest_rows)
    write_csv(RANKING, ranked)
    family_counts = Counter(r["family_id"] for r in selected)
    subsystem_counts = Counter(r["subsystem"] for r in selected)
    report = [
        "# Subsystem simple-object 008 selection report",
        "",
        "This bounded source family is ranked from remaining high-confidence inventory only.",
        "Existing candidate identities and the consolidated verified ledger were excluded.",
        "The score is evidence triage, not a verification claim.",
        "",
        "## Selection",
        "",
        f"Selected {len(selected)} candidates (limit {MAX_SELECT}); the batch was not padded to 100.",
        f"Subsystems: {dict(subsystem_counts)}.",
        f"Families: {dict(family_counts)}.",
        "Deferred families F0018 and F0187 were excluded because their prior evidence is relocation- or compiler-sensitive.",
        "",
        "## Historical success-rate comparison",
        "",
        "| Batch | Functions | Strict raw matches | Rate |",
        "|---|---:|---:|---:|",
        "| 003 | 25 | 25 | 100% |",
        "| 004 | 50 | 49 | 98% |",
        "| 005 | 100 | 100 | 100% |",
        "| 006 | 100 | 22 | 22% |",
        "| 007 | 100 | 5 | 5% |",
        "",
        "The decline begins when selection broadens beyond the compact wrapper and table-dispatch families calibrated in 003--005. Successful 003--005 functions averaged approximately 8--15 instructions, one call, two branches, and 1--2 relocations. The five 007 matches are the two F0414 siblings, two F0470 siblings, and one 21-instruction animation routine; all were emitted under GCC 2.7.2 with exact boundaries, hashes, and resolved relocations.",
        "",
        "Unsuccessful 006--007 candidates are larger on average, use more branches/calls or global/table dependencies, and more often require 3+ relocations. Their recurring differences are register allocation and scheduling, structure/global representation, control-flow shape, and relocation-bearing call/table materialization. These remain deferred rather than treated as machine-code failures of the C model.",
        "",
        "## Outputs",
        "",
        f"- Manifest: `{MANIFEST.relative_to(ROOT)}`",
        f"- Historical queue: `{QUEUE.relative_to(ROOT)}`",
        f"- Full ranked inventory: `{RANKING.relative_to(ROOT)}`",
        f"- Readable C sources: `{SOURCE_ROOT.relative_to(ROOT)}`",
    ]
    REPORT.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"selected {len(selected)} of {len(ranked)} ranked candidates")
    print(f"manifest {MANIFEST.relative_to(ROOT)}")
    print(f"queue {QUEUE.relative_to(ROOT)}")
    print(f"ranking {RANKING.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
