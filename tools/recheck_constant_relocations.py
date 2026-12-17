#!/usr/bin/env python3
"""Recompare unresolved constant cases with the current strict resolver."""

import csv
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "analysis/reconstruction_pipeline/compiler_codegen_investigation_002/constant_materialization_audit.csv"
RAW_MANIFEST = ROOT / "reconstruction/build/psx_raw_manifest.local.json"
OUT = ROOT / "analysis/reconstruction_pipeline/compiler_codegen_investigation_002"

# These addresses are independently established by the resident export/function
# table and SDK/BIO classification. The map is scoped to this audit and does
# not change the generic resolver's conservative unsuffixed-symbol behavior.
RESIDENT_SYMBOLS = {
    "ChangeTh": "0x800d66d4",
    "CdControlB": "0x800cf14c",
    "SsSeqPause": "0x800c6320",
}

import sys
sys.path.insert(0, str(ROOT / "tools"))
from psx_raw import compare_object  # noqa: E402


def read_csv(path):
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def symbol_class(name):
    if re.search(r"(?:^|_)(?:0x)?[0-9a-fA-F]{8}$", name):
        return "address-suffixed"
    if name in {"ChangeTh", "CdControlB", "SsSeqPause"}:
        return "known-unresolved-sdk-or-global"
    return "unresolved-symbol"


def main():
    source_rows = [row for row in read_csv(AUDIT) if row.get("category") == "unresolved-relocation-tooling"]
    manifest = json.loads(RAW_MANIFEST.read_text(encoding="utf-8"))
    manifest["symbols"] = {**manifest.get("symbols", {}), **RESIDENT_SYMBOLS}
    result_rows = []
    symbol_counts = Counter()
    for row in source_rows:
        report = ROOT / row["artifact_report"]
        statuses = read_csv(report) if report.is_file() else []
        status = next((item for item in statuses if item.get("function_key") == row["function_key"]), None)
        if not status:
            result_rows.append({"function_key": row["function_key"], "status": "artifact-status-unavailable"})
            continue
        object_path = ROOT / status.get("object_path", "")
        try:
            target_count = int(status.get("target_instruction_count") or 0)
        except ValueError:
            target_count = 0
        raw = compare_object(manifest, status["module"], status["address"], target_count, object_path, True)
        symbols = sorted({str(item.get("symbol", "")) for item in raw.get("relocations", [])})
        classes = sorted({symbol_class(name) for name in symbols})
        for name in symbols:
            symbol_counts[name] += 1
        result_rows.append({
            "function_key": row["function_key"],
            "module": status.get("module", ""),
            "address": status.get("address", ""),
            "object_path": status.get("object_path", ""),
            "status_rechecked": raw.get("status", ""),
            "mismatch_count_rechecked": raw.get("mismatch_count", ""),
            "relocation_count_rechecked": raw.get("relocation_count", 0),
            "resolved_relocation_count_rechecked": raw.get("resolved_relocation_count", 0),
            "unresolved_relocation_count_rechecked": raw.get("unresolved_relocation_count", 0),
            "symbols": ";".join(symbols),
            "symbol_classes": ";".join(classes),
            "address_suffix_resolution_supported": str(bool(symbols) and all("address-suffixed" in classes or "known-unresolved-sdk-or-global" not in classes for _ in [0])).lower(),
        })
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "constant_relocation_recheck.csv").open("w", newline="", encoding="utf-8") as stream:
        fields = list(result_rows[0]) if result_rows else ["function_key"]
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(result_rows)
    counts = Counter(row.get("status_rechecked", "") for row in result_rows)
    unresolved = sum(int(row.get("unresolved_relocation_count_rechecked") or 0) for row in result_rows)
    summary = {
        "input_cases": len(source_rows),
        "rechecked_cases": len(result_rows),
        "status_counts": dict(sorted(counts.items())),
        "remaining_unresolved_relocation_records": unresolved,
        "symbol_counts": dict(sorted(symbol_counts.items())),
        "resident_symbol_map": RESIDENT_SYMBOLS,
        "known_resident_symbols": {name: symbol_counts.get(name, 0) for name in RESIDENT_SYMBOLS},
        "policy": "address-suffixed symbols and the three independently evidenced resident SDK/BIO identities are resolved only from explicit addresses; other unresolved symbols remain unresolved and never count as exact",
    }
    (OUT / "constant_relocation_recheck.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    lines = ["# Constant relocation recheck", "", f"Rechecked `{len(result_rows)}` existing artifacts with the current resolver and strict raw comparison.", ""]
    for key, value in sorted(counts.items()):
        lines.append(f"- `{key}`: {value}")
    lines.extend(["", f"Remaining unresolved relocation records: `{unresolved}`.", "", "Address-suffixed `DAT_`, `FUN_0x`, and `func_0x` names are eligible for explicit address resolution. The resident export/function table and SDK/BIO classifications independently map `ChangeTh` to `MAIN:0x800d66d4`, `CdControlB` to `MAIN:0x800cf14c`, and `SsSeqPause` to `MAIN:0x800c6320`; applying that bounded map resolves their records but does not make any function raw-exact. Other unsuffixed names remain unresolved without equivalent evidence. No source was changed.", ""])
    (OUT / "constant_relocation_recheck.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
