#!/usr/bin/env python3
"""Prepare the evidence-bounded correction queue for broad campaign 001.

The correction is intentionally narrow: preserve each campaign source and
change only the literal spelling implicated by the ten closest boundary-
qualified objects.  No alternate source variants are generated.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CORRECTION = "compiler_codegen_broad_family_campaign_001_correction_001"


REPLACEMENTS = {
    "F0051": [
        ("pcVar1[6] == '\\x0e'", "pcVar1[6] == 0x0eU"),
    ],
    "F0372": [
        ("*(u8 *)(param_1 + 0x52) = 0x18;", "*(u8 *)(param_1 + 0x52) = 0x18U;"),
    ],
    "F0559": [
        ("*(u8 *)(param_1 + 3) = 1;", "*(u8 *)(param_1 + 3) = 1U;"),
    ],
    "F0505": [
        ("cVar1 == '\\x04'", "cVar1 == 0x04U"),
        ("0x33)", "0x33U)"),
    ],
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    fields = list(rows[0])
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--manifest",
        type=Path,
        default=ROOT / "analysis/reconstruction_pipeline/compiler_codegen_broad_family_campaign_001_manifest.csv",
    )
    parser.add_argument(
        "--output-root",
        type=Path,
        default=ROOT / "reconstruction/manual_candidates" / CORRECTION,
    )
    parser.add_argument(
        "--output-manifest",
        type=Path,
        default=ROOT / "analysis/reconstruction_pipeline" / f"{CORRECTION}_manifest.csv",
    )
    parser.add_argument(
        "--output-queue",
        type=Path,
        default=ROOT / "analysis/reconstruction_pipeline" / f"historical_verification_queue_{CORRECTION}.csv",
    )
    args = parser.parse_args()

    source_root = ROOT / "reconstruction/manual_candidates/compiler_codegen_broad_family_campaign_001"
    selected = [row for row in read_csv(args.manifest.resolve()) if row["family_id"] in REPLACEMENTS]
    selected.sort(key=lambda row: row["function_key"])
    if len(selected) != 10:
        raise SystemExit(f"expected 10 evidence-bounded candidates, found {len(selected)}")

    args.output_root.resolve().mkdir(parents=True, exist_ok=True)
    output_rows: list[dict[str, str]] = []
    for row in selected:
        source = source_root / Path(row["matrix_source_path"]).name
        text = source.read_text(encoding="utf-8")
        changes = REPLACEMENTS[row["family_id"]]
        for old, new in changes:
            count = text.count(old)
            if count != 1:
                raise SystemExit(f"{row['function_key']}: expected one {old!r}, found {count}")
            text = text.replace(old, new)
        text = text.replace(
            "broad family campaign 001.",
            "broad family campaign 001 correction 001.",
        )
        text = text.replace(
            "This is one source model, not a speculative compiler variant.",
            "Correction 001 changes only evidence-backed unsigned literal spellings; it is not a speculative compiler variant.",
        )
        text = text.replace(
            '#include "mm8_broad_family_campaign_001_types.h"',
            '#include "../compiler_codegen_broad_family_campaign_001/mm8_broad_family_campaign_001_types.h"',
        )
        destination = args.output_root.resolve() / source.name
        destination.write_text(text, encoding="utf-8")

        updated = dict(row)
        relative = destination.relative_to(ROOT).as_posix()
        updated["matrix_source_path"] = relative
        updated["source_provenance"] = (
            "Assembly-guided manual reconstruction; broad campaign 001 correction 001; "
            "constant materialization correction justified by target/candidate raw words; no speculative variants"
        )
        updated["matrix_source_type"] = "assembly-guided-correction-constant-materialization"
        updated["diagnosis"] = (
            "Boundary-qualified closest candidate: target uses ORI reg,zero,const while "
            "campaign source produced LI/ADDIU reg,zero,const; explicit unsigned literal spelling is the sole correction"
        )
        updated["historical_status"] = "pending-correction-queue"
        output_rows.append(updated)

    write_csv(args.output_manifest.resolve(), output_rows)
    write_csv(args.output_queue.resolve(), output_rows)
    report = args.output_manifest.with_name(f"{CORRECTION}_selection_report.md")
    report.write_text(
        "# Broad family campaign 001 correction 001\n\n"
        "This isolated ten-function queue is justified by the independent 360-object audit. "
        "Every selected object is boundary-qualified under at least one historical profile, "
        "and the closest raw differences repeat the same target `ori reg,zero,const` versus "
        "candidate `li`/`addiu reg,zero,const` materialization. The only source change is an "
        "explicit unsigned integer suffix on the implicated literal; no alternate variants or "
        "family-member substitutions are included. Historical matching remains pending.\n\n"
        "Families: F0051 (2), F0372 (2), F0559 (2), F0505 (4).\n",
        encoding="utf-8",
    )
    print(f"prepared {len(output_rows)} correction sources")
    print(args.output_manifest.resolve())
    print(args.output_queue.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
