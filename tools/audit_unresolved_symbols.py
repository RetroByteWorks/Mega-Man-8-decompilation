#!/usr/bin/env python3
"""Audit unresolved resident symbols with explicit executable evidence.

The symbol map is built only from the resident function export and the SDK/BIO
classification export.  It is used to strengthen relocation resolution for an
audit; it does not promote a function unless identity, boundary, SHA, and all
resolved raw words also pass independently.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

from psx_raw import compare_object, read_manifest, target_bytes


ROOT = Path(__file__).resolve().parents[1]
TARGET_SYMBOLS = {"ChangeTh": "0x800d66d4", "CdControlB": "0x800cf14c", "SsSeqPause": "0x800c6320"}
SOURCE_C = {name: f"exports/c/{address.removeprefix('0x')}.c" for name, address in TARGET_SYMBOLS.items()}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig", errors="replace") as stream:
        return list(csv.DictReader(stream))


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def resolve(path_value: str) -> Path:
    path = Path(path_value)
    return path if path.is_absolute() else ROOT / path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--artifacts", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    manifest = read_manifest(args.manifest.resolve())
    manifest = dict(manifest)
    manifest["symbols"] = dict(TARGET_SYMBOLS)
    functions = {row["name"]: row for row in read_csv(ROOT / "exports" / "functions.csv")}
    classifications = {row["name"]: row for row in read_csv(ROOT / "reference" / "function_classification.csv")}
    artifacts = [
        row for row in read_csv(args.artifacts.resolve())
        if any(symbol in row.get("unresolved_symbols", "").split(";") for symbol in TARGET_SYMBOLS)
    ]
    rows: list[dict[str, object]] = []
    by_symbol: dict[str, list[dict[str, object]]] = defaultdict(list)
    for artifact in artifacts:
        symbols = [symbol for symbol in artifact.get("unresolved_symbols", "").split(";") if symbol in TARGET_SYMBOLS]
        object_path = resolve(artifact.get("object_path", ""))
        result = compare_object(
            manifest,
            artifact["module"],
            artifact["address"],
            int(artifact["target_instruction_count"]),
            object_path,
            resolve_symbols=True,
        )
        for symbol in symbols:
            row = {
                "function_key": artifact["function_key"],
                "module": artifact["module"],
                "address": artifact["address"],
                "profile_id": artifact["profile_id"],
                "object_path": artifact["object_path"],
                "symbol": symbol,
                "resident_address": TARGET_SYMBOLS[symbol],
                "resident_export_size": functions.get(symbol, {}).get("size", ""),
                "resident_classification": classifications.get(symbol, {}).get("classification", ""),
                "candidate_boundary_class": artifact.get("boundary_class", ""),
                "candidate_function_size": artifact.get("elf_function_size", ""),
                "target_instruction_count": artifact.get("target_instruction_count", ""),
                "resolved_status": result.get("status", ""),
                "resolved_mismatch_count": result.get("mismatch_count", ""),
                "resolved_relocation_count": result.get("relocation_count", ""),
                "resolved_relocation_count_checked": result.get("resolved_relocation_count", ""),
                "resolved_unresolved_relocation_count": result.get("unresolved_relocation_count", ""),
                "resident_source_c": SOURCE_C[symbol],
                "evidence_sources": "exports/functions.csv;reference/function_classification.csv;resident executable via raw manifest",
            }
            rows.append(row)
            by_symbol[symbol].append(row)

    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    csv_path = output / "unresolved_symbol_recheck.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        fields = list(rows[0]) if rows else ["symbol"]
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    map_rows = []
    for symbol, address in TARGET_SYMBOLS.items():
        function = functions.get(symbol, {})
        classification = classifications.get(symbol, {})
        target, target_meta = target_bytes(manifest, "MAIN", int(address, 0), int(function.get("size", 0)))
        map_rows.append({
            "symbol": symbol,
            "resident_address": address,
            "resident_size_bytes": function.get("size", ""),
            "resident_export_status": function.get("status", ""),
            "classification": classification.get("classification", ""),
            "classification_evidence": classification.get("evidence", ""),
            "resident_target_sha256": target_meta["sha256"],
            "resident_source_c": SOURCE_C[symbol],
            "mapping_policy": "Explicit resident executable address; SDK/BIO class is corroborating identity, not compiler evidence",
        })
    with (output / "resident_symbol_map.csv").open("w", newline="", encoding="utf-8") as stream:
        fields = list(map_rows[0])
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(map_rows)

    summary = {
        "schema": 1,
        "symbols": len(TARGET_SYMBOLS),
        "artifact_rows_with_unresolved_symbols": len(artifacts),
        "symbol_observations": len(rows),
        "symbol_map": TARGET_SYMBOLS,
        "symbol_observation_counts": dict(sorted((symbol, len(values)) for symbol, values in by_symbol.items())),
        "resolved_unresolved_relocation_count": sum(int(row["resolved_unresolved_relocation_count"] or 0) for row in rows),
        "strict_raw_exact_observations_after_explicit_map": sum(row["resolved_status"] in {"exact", "exact_with_relocations", "exact_with_resolved_relocations"} and row["resolved_unresolved_relocation_count"] == 0 for row in rows),
        "strict_raw_exact_functions_after_explicit_map": len({row["function_key"] for row in rows if row["resolved_status"] in {"exact", "exact_with_relocations", "exact_with_resolved_relocations"} and row["resolved_unresolved_relocation_count"] == 0}),
        "policy": "Explicit resident mappings remove only the named relocation ambiguity; boundary, SHA-256, and full raw-byte checks remain mandatory. No mapping promotes a result.",
    }
    (output / "unresolved_symbol_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
