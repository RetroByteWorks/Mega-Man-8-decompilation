#!/usr/bin/env python3
"""Prepare an evidence-bounded dispatch-table and residual-correction pilot."""

from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = ROOT / "reconstruction" / "manual_candidates" / "subsystem_simple_object_007"
PILOT_ROOT = ROOT / "reconstruction" / "manual_candidates" / "subsystem_simple_object_008_pilot_003"
STATUS = ROOT / "analysis" / "reconstruction_pipeline" / "historical_runs" / "subsystem_simple_object_007" / "profiles" / "gcc-2.7.2-psx-o2-g0" / "historical_status.csv"
PILOT002_ROOT = ROOT / "reconstruction" / "manual_candidates" / "subsystem_simple_object_008_pilot_002"
MANIFEST = ROOT / "analysis" / "reconstruction_pipeline" / "subsystem_simple_object_008_pilot_003_manifest.csv"
QUEUE = ROOT / "analysis" / "reconstruction_pipeline" / "historical_verification_queue_subsystem_simple_object_008_pilot_003.csv"
PROPAGATION = ROOT / "analysis" / "reconstruction_pipeline" / "subsystem_simple_object_008_pilot_003_family_propagation.json"

RESIDUALS = {
    "overlay:STAGE06:801e4354": "unsigned-constant-ori",
    "overlay:STAGE00:801da65c": "unsigned-byte-wrap-constant",
    "overlay:STAGE00:801da9b0": "unsigned-byte-wrap-constant",
    "overlay:STAGE03:801e7ae4": "signed-halfword-global",
    "overlay:STAGE03:801db864": "unsigned-constant-ori",
    "overlay:STAGE06:801e130c": "unsigned-constant-ori",
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def key_from_source(source: Path) -> tuple[str, str]:
    match = re.search(r"(?:overlay|main)__([^_]+)__([0-9A-Fa-f]+)\.c$", source.name)
    if not match:
        raise RuntimeError(f"cannot infer identity from {source}")
    return match.group(1).upper(), "0x" + match.group(2).lower()


def ledger_keys() -> set[tuple[str, str]]:
    rows = read_csv(ROOT / "analysis" / "reconstruction_pipeline" / "ledger" / "historical_verified_functions.csv")
    return {(row["module"], row["address"].lower()) for row in rows}


def direct_table(text: str) -> tuple[str, int]:
    text = text.replace(
        '#include "mm8_simple_object_007_types.h"',
        '#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"',
    )
    total = 0
    text, changed = re.subn(
        r"\(\*\(code \*\)\(&(?P<table>PTR_(?:FUN|LAB)_[0-9a-fA-F]+)\)\[(?P<index>[^\[\]]+)\]\)\(",
        r"\g<table>[\g<index>](",
        text,
    )
    total += changed
    text, changed = re.subn(
        r"\(\*\(code \*\)\(&(?P<table>PTR_(?:FUN|LAB)_[0-9a-fA-F]+)\)\[(?P<index>[^]]*\[[^]]+\])\]\)\(",
        r"\g<table>[\g<index>](",
        text,
    )
    total += changed
    return text, total


def residual_variant(function_key: str, text: str) -> tuple[str, str]:
    if function_key == "overlay:STAGE06:801e4354":
        return text.replace("== '\\x04'", "== 4u"), "unsigned-constant-ori"
    if function_key in {"overlay:STAGE00:801da65c", "overlay:STAGE00:801da9b0"}:
        return text.replace(") - 8;", ") + 0xf8u;"), "unsigned-byte-wrap-constant"
    if function_key == "overlay:STAGE03:801e7ae4":
        return text.replace("extern u32 DAT_801d291a;", "extern short DAT_801d291a;"), "signed-halfword-global"
    if function_key in {"overlay:STAGE03:801db864", "overlay:STAGE06:801e130c"}:
        return text.replace("0x40", "0x40u"), "unsigned-constant-ori"
    raise RuntimeError(f"unknown residual {function_key}")


def main() -> None:
    ledger = ledger_keys()
    status_rows = {row["function_key"]: row for row in read_csv(STATUS)}
    attempted = set(status_rows)
    selected: list[tuple[str, Path, str, str, str]] = []
    for source in sorted(SOURCE_ROOT.glob("*.c")):
        if "(*(code *)(&PTR_" not in source.read_text(encoding="utf-8", errors="replace"):
            continue
        module, address = key_from_source(source)
        function_key = f"overlay:{module}:{address.removeprefix('0x')}"
        identity = (module, address)
        if identity in ledger or function_key in RESIDUALS:
            continue
        text = source.read_text(encoding="utf-8", errors="replace")
        if text.count("(*(code *)(&PTR_") != 1:
            continue
        row = status_rows.get(function_key)
        if row is None:
            selected.append((function_key, source, "table-index-scale", "unattempted exact-shape single dispatch", ""))
            continue
        if int(row.get("raw_mismatch_count", "999")) <= 5:
            selected.append((function_key, source, "table-index-scale", "previously attempted GCC 2.7.2 near match", row["raw_mismatch_count"]))

    residual_sources = {
        key: PILOT002_ROOT / f"{key.replace(':', '__')}.c" for key in RESIDUALS
    }
    for function_key, source in residual_sources.items():
        if not source.is_file():
            raise RuntimeError(f"missing residual source {source}")
        selected.append((function_key, source, RESIDUALS[function_key], "pilot-002 residual with exact raw-word evidence", ""))

    selected.sort(key=lambda item: (0 if item[2] != "table-index-scale" else 1, item[0]))
    if len(selected) > 100:
        selected = selected[:100]
    if len(selected) < 1:
        raise RuntimeError("pilot 003 selection is empty")

    PILOT_ROOT.mkdir(parents=True, exist_ok=True)
    manifest_rows: list[dict[str, str]] = []
    propagation: dict[str, list[str]] = defaultdict(list)
    for function_key, source, correction, basis, raw_distance in selected:
        original = source.read_text(encoding="utf-8", errors="replace")
        if correction == "table-index-scale":
            text, changed = direct_table(original)
            if changed != 1:
                raise RuntimeError(f"expected one table transform for {function_key}, got {changed}")
        else:
            text = original.replace(
                '#include "mm8_simple_object_007_types.h"',
                '#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"',
            )
            text, _ = residual_variant(function_key, text)
        marker = (
            "/* Assembly-guided iterative C matching pilot 003.\n"
            f" * Identity: {function_key}.\n"
            f" * Evidence correction: {correction}; {basis}.\n"
            + (f" * GCC 2.7.2 prior raw distance: {raw_distance} words.\n" if raw_distance else "")
            + " * No assembly instructions; strict raw verification remains required. */\n"
        )
        destination = PILOT_ROOT / f"{function_key.replace(':', '__')}.c"
        destination.write_text(marker + text, encoding="utf-8")
        propagation[correction].append(function_key)
        row = status_rows.get(function_key, {})
        manifest_rows.append({
            "function_key": function_key,
            "module": function_key.split(":")[1],
            "address": "0x" + function_key.rsplit(":", 1)[1],
            "source": "overlay",
            "matrix_source_path": str(destination.relative_to(ROOT)),
            "matrix_source_type": "assembly-guided-c-variant",
            "family_id": "",
            "source_provenance": "Assembly-guided iterative C matching pilot; original preserved",
            "selection_basis": basis + (f"; raw mismatches={raw_distance}" if raw_distance else ""),
            "modern_canonical_status": "pending",
            "modern_raw_status": "pending",
            "historical_status": "pending",
        })
    fields = list(manifest_rows[0])
    for path in (MANIFEST, QUEUE):
        with path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(manifest_rows)
    PROPAGATION.write_text(json.dumps({
        "families": propagation,
        "independent_verification_required": True,
        "dispatch_pattern": "Replace typed Ghidra function-pointer indexing with direct PTR_FUN/PTR_LAB table indexing.",
        "residual_patterns_are_hypotheses": True,
    }, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "selected": len(selected),
        "unattempted_or_near_match_dispatch": sum(item[2] == "table-index-scale" for item in selected),
        "residual_hypotheses": sum(item[2] != "table-index-scale" for item in selected),
        "manifest": str(MANIFEST),
        "queue": str(QUEUE),
        "propagation": str(PROPAGATION),
    }, indent=2))


if __name__ == "__main__":
    main()
