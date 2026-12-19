#!/usr/bin/env python3
"""Prepare the bounded evidence-ranked retrospective pilot.

The source files are hand-authored beside this script from their original
disassemblies. This script only validates the explicit selection and writes
metadata; it does not generate source variants.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PILOT = "verified_retrospective_pilot_001"

SELECTED = {
    "main:MAIN:8010f300": "independent-object-flag-update",
    "main:MAIN:80113dfc": "fixed-stride-byte-pool-scan",
    "main:MAIN:801055e4": "fixed-stride-object-pool-scan",
    "main:MAIN:8011eed8": "bounded-byte-table-search",
    "main:MAIN:8010bbe4": "signed-byte-scale-global-update",
    "main:MAIN:80127ec4": "unsigned-byte-counter-movement",
    "main:MAIN:80101488": "global-latch-byte-reset",
    "main:MAIN:801105c8": "byte-counter-clamp",
    "overlay:STAGE05:801dfb48": "signed-halfword-state-mapping",
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def key(value: str) -> str:
    return value.replace(":0x", ":").lower()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=ROOT / "analysis/reconstruction_pipeline")
    args = parser.parse_args()

    ledger = {key(row["function_key"]) for row in read_csv(ROOT / "analysis/reconstruction_pipeline/ledger/historical_verified_functions.csv")}
    complexity = {key(row["function_key"]): row for row in read_csv(ROOT / "analysis/reconstruction_pipeline/function_complexity.csv")}
    fingerprints = {key(row["function_key"]): row for row in read_csv(ROOT / "analysis/overlay_comparison/function_fingerprints.csv")}
    source_dir = ROOT / "reconstruction/manual_candidates" / PILOT

    if len(SELECTED) > 25:
        raise SystemExit("pilot exceeds 25 identities")

    rows: list[dict[str, str]] = []
    for function_key, mechanism in SELECTED.items():
        normalized = key(function_key)
        if normalized in ledger:
            raise SystemExit(f"already verified: {function_key}")
        c = complexity.get(normalized)
        f = fingerprints.get(normalized, {})
        if not c:
            raise SystemExit(f"missing complexity row: {function_key}")
        module = c["module"]
        address = c["address"]
        prefix = "main" if module == "MAIN" else "overlay"
        filename = f"{prefix}__{module}__{address.lower().replace('0x', '')}.c"
        source_path = source_dir / filename
        if not source_path.is_file():
            raise SystemExit(f"missing hand-authored source: {source_path}")
        family_id = f.get("family_id", "")
        family_priority = "proven-mechanism" if mechanism == "proven-movement-arithmetic" else "simple-independent"
        source_rel = source_path.relative_to(ROOT).as_posix()
        provenance = (
            "Assembly-guided manual reconstruction; verified retrospective pilot 001; "
            "original disassembly and explicit field/global semantics; no speculative variants"
        )
        row = {
            "function_key": function_key,
            "base_function_key": function_key,
            "module": module,
            "address": address,
            "source": prefix,
            "matrix_source_path": source_rel,
            "matrix_source_type": "assembly-guided-retrospective-pilot",
            "source_provenance": provenance,
            "family_id": family_id,
            "family_priority": family_priority,
            "reconstruction_mechanism": mechanism,
            "target_instruction_count": c["instruction_count"],
            "diagnosis": (
                f"evidence-ranked low-complexity candidate; {mechanism}; "
                "direct target field/global semantics reviewed"
            ),
            "modern_canonical_status": "not-required-before-historical-test",
            "modern_raw_status": "not-required-before-historical-test",
            "historical_status": "pending",
        }
        rows.append(row)

    rows.sort(key=lambda row: (row["family_priority"], int(row["target_instruction_count"]), row["function_key"]))
    manifest = args.output_dir.resolve() / f"{PILOT}_manifest.csv"
    queue = args.output_dir.resolve() / f"historical_verification_queue_{PILOT}.csv"
    write_csv(manifest, rows)
    write_csv(queue, rows)
    report = args.output_dir.resolve() / f"{PILOT}_selection_report.md"
    report.write_text(
        "# Verified reconstruction retrospective pilot 001\n\n"
        f"Prepared {len(rows)} untouched identities using low complexity, direct target semantics, "
        "and proven simple control-flow/field-access mechanisms. Candidates with prior historical "
        "objects and the harder table-bit lookup pair were excluded. No source variants were generated.\n\n"
        "The pilot remains pending C89, modern, historical, boundary, relocation, SHA-256, and "
        "strict raw-byte verification.\n",
        encoding="utf-8",
    )
    print(f"prepared {len(rows)} candidates")
    print(manifest)
    print(queue)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
