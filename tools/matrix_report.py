#!/usr/bin/env python3
"""Summarize every bounded historical compiler-profile result into one ledger."""

from __future__ import annotations

import argparse
import csv
import glob
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "reconstruction_pipeline"


def read(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUT / "compiler_matrix_results.csv")
    args = parser.parse_args()
    output = []
    for path_string in sorted(glob.glob(str(OUT / "historical_*_status.csv")) + glob.glob(str(OUT / "matrix_variant_*_status.csv"))):
        path = Path(path_string)
        rows = read(path)
        if not rows:
            continue
        profile_id = rows[0].get("profile_id", path.stem.removesuffix("_status"))
        scope = "matrix30" if "matrix30" in path.name else "pilot10" if "pilot10" in path.name else "dimension-pilot10"
        compile_ok = sum(row.get("compile_returncode") == "0" and row.get("object_returncode") == "0" for row in rows)
        canonical = sum(row.get("matching_status") == "matching" for row in rows)
        raw = Counter(row.get("raw_match_status", "not-run") for row in rows)
        unresolved = sum(int(row.get("raw_unresolved_relocation_count", 0) or 0) for row in rows)
        if compile_ok < len(rows):
            category = "compile-or-object-blocked"
        elif raw.get("blocked", 0):
            category = "compile-or-object-blocked"
        elif raw.get("nonmatching", 0):
            category = "raw-byte-mismatch"
        elif canonical < len(rows):
            category = "canonical-only-mismatch"
        else:
            category = "exact"
        output.append({
            "profile_id": profile_id,
            "result_file": str(path.relative_to(ROOT)),
            "scope": scope,
            "functions": len(rows),
            "compile_ok": compile_ok,
            "canonical_exact": canonical,
            "raw_exact": raw.get("exact", 0) + raw.get("exact_with_relocations", 0) + raw.get("exact_with_resolved_relocations", 0),
            "raw_nonmatching": raw.get("nonmatching", 0),
            "raw_blocked": raw.get("blocked", 0),
            "unresolved_relocations": unresolved,
            "mismatch_category": category,
        })
    fields = ["profile_id", "result_file", "scope", "functions", "compile_ok", "canonical_exact", "raw_exact", "raw_nonmatching", "raw_blocked", "unresolved_relocations", "mismatch_category"]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(output)
    print(f"wrote {len(output)} compiler matrix summaries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
