#!/usr/bin/env python3
"""Prepare a bounded, evidence-backed subsystem-008 C-variant pilot."""

from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PILOT_ROOT = ROOT / "reconstruction" / "manual_candidates" / "subsystem_simple_object_008_pilot_001"
MANIFEST = ROOT / "analysis" / "reconstruction_pipeline" / "subsystem_simple_object_008_pilot_001_manifest.csv"
QUEUE = ROOT / "analysis" / "reconstruction_pipeline" / "historical_verification_queue_subsystem_simple_object_008_pilot_001.csv"
PROPAGATION = ROOT / "analysis" / "reconstruction_pipeline" / "subsystem_simple_object_008_pilot_001_family_propagation.json"
ANALYSIS = ROOT / "analysis" / "reconstruction_pipeline" / "historical_runs" / "subsystem_simple_object_008" / "subsystem_simple_object_008_gcc272_mismatch_analysis.csv"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def category(function_key: str) -> str:
    address = function_key.rsplit(":", 1)[1].lower().removeprefix("0x")
    if address in {"801e1e18", "801df950", "801dfbf0", "801dd558"}:
        return "table-index-scale"
    if address == "801e0f80":
        return "early-return-control-flow"
    if address in {"801ef934", "801e1698", "801e99e0", "801e279c", "801e3158", "801ecdd0", "801de1b0", "801dea48", "801deb0c"}:
        return "unsigned-state-and-constant-materialization"
    if address in {"801dd378", "801da440", "801e52dc", "801e584c", "801daf30", "801e0df0"}:
        return "unsigned-constant-materialization"
    return "evidence-backed-expression-order"


def transform(text: str, variant: str) -> str:
    text = text.replace('#include "mm8_simple_object_008_types.h"', '#include "../subsystem_simple_object_008/mm8_simple_object_008_types.h"')
    if variant == "table-index-scale":
        text = re.sub(
            r"\(\*\(code \*\)\(&(?P<table>PTR_(?:FUN|LAB)_[0-9a-fA-F]+)\)\[(?P<index>[^]]+)\]\)\(\)",
            r"\g<table>[\g<index>]()",
            text,
        )
    elif variant == "early-return-control-flow":
        text = text.replace("char FUN_", "u8 FUN_")
        text = text.replace("  char cVar1;", "  u8 cVar1;")
        text = text.replace(
            "  if (cVar1 == '\\x02') {\n    *(u8 *)(param_1 + 0x24) = 0;\n  }\n  else {\n    *(u8 *)(param_1 + 0x24) = DAT_80159fb1;\n  }\n  return cVar1;",
            "  if (cVar1 == 2u) {\n    *(u8 *)(param_1 + 0x24) = 0u;\n    return cVar1;\n  }\n  *(u8 *)(param_1 + 0x24) = (u8)DAT_80159fb1;\n  return cVar1;",
        )
    elif variant in {"unsigned-state-and-constant-materialization", "unsigned-constant-materialization"}:
        text = text.replace("char cVar1;", "u8 cVar1;")
        text = text.replace("char FUN_", "u8 FUN_")
        text = text.replace("*(char *)", "*(u8 *)")
        text = text.replace("*(char **", "*(u8 **")
        text = text.replace("'\\x00'", "0u").replace("'\\x01'", "1u").replace("'\\x02'", "2u")
        text = re.sub(r"(?<![A-Za-z0-9_])0x(1|2|3|12|20|2e|40|11e)(?![A-Za-z0-9_])", r"0x\1u", text, flags=re.IGNORECASE)
    else:
        text = text.replace("*(short *)", "*(u16 *)")
    return text


def main() -> None:
    rows = read_csv(ANALYSIS)
    selected = [r for r in rows if r["raw_match_status"] != "exact_with_resolved_relocations"][:20]
    if len(selected) != 20:
        raise RuntimeError(f"expected 20 nonmatching pilot rows, got {len(selected)}")
    PILOT_ROOT.mkdir(parents=True, exist_ok=True)
    manifest_rows = []
    propagation: dict[str, list[str]] = defaultdict(list)
    for row in selected:
        source = ROOT / row["source_path"]
        variant = category(row["function_key"])
        text = transform(source.read_text(encoding="utf-8", errors="replace"), variant)
        identity = row["function_key"].replace(":", "__")
        marker = (
            "/* Assembly-guided iterative C matching pilot 001.\n"
            f" * Identity: {row['function_key']}.\n"
            f" * Evidence variant: {variant}; preferred GCC 2.7.2 raw distance {row['raw_mismatch_count']} words.\n"
            " * No assembly instructions; strict raw verification remains required. */\n"
        )
        destination = PILOT_ROOT / f"{identity}.c"
        destination.write_text(marker + text, encoding="utf-8")
        propagation[variant].append(row["function_key"])
        manifest_rows.append({
            "function_key": row["function_key"],
            "module": row["module"],
            "address": row["address"],
            "source": "overlay",
            "matrix_source_path": str(destination.relative_to(ROOT)),
            "matrix_source_type": "assembly-guided-c-variant",
            "family_id": "",
            "source_provenance": "Assembly-guided iterative C matching pilot; variant preserved beside original",
            "selection_basis": f"GCC 2.7.2 raw mismatches={row['raw_mismatch_count']}; sequence={row['sequence_ratio']}; variant={variant}",
            "modern_canonical_status": "pending",
            "modern_raw_status": "pending",
            "historical_status": "pending",
        })
    fields = list(manifest_rows[0])
    for path in (MANIFEST, QUEUE):
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(manifest_rows)
    PROPAGATION.write_text(json.dumps({"families": propagation, "independent_verification_required": True}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"selected": len(selected), "manifest": str(MANIFEST), "queue": str(QUEUE), "propagation": str(PROPAGATION)}, indent=2))


if __name__ == "__main__":
    main()
