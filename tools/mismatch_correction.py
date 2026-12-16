#!/usr/bin/env python3
"""Turn canonical/raw mismatches into deterministic retry work, without rewriting C."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--status", type=Path, default=ROOT / "analysis" / "reconstruction_pipeline" / "pilot10_status.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "analysis" / "reconstruction_pipeline" / "mismatch_corrections.csv")
    args = parser.parse_args()
    corrections = []
    for row in read(args.status):
        if row.get("matching_status") == "matching" and row.get("raw_match_status", "exact") in {"exact", "exact_with_relocations", "exact_with_resolved_relocations"}:
            category, action, retry = "none", "retain matching candidate", "none"
        elif row.get("raw_match_status") in {"exact", "exact_with_relocations", "exact_with_resolved_relocations", "exact_with_unresolved_relocations"}:
            category, action, retry = "raw-exact-canonical-mismatch", "retain raw-byte evidence; inspect canonical alias, label, or scheduling difference", "historical-candidate"
        elif row.get("status") in {"unreconstructed", "reconstructed"}:
            category, action, retry = "source-missing", "add or repair candidate C; do not count assembly fallback as C", "source-authoring"
        elif row.get("compile_returncode") not in {None, "", "0"}:
            category, action, retry = "compile-error", "inspect compile.log and retry with the next available profile", "historical-candidate"
        elif row.get("raw_match_status") == "blocked":
            category, action, retry = "raw-input-blocked", "repair external raw manifest or object availability", "raw-lane"
        else:
            category, action, retry = "instruction-mismatch", "inspect first_difference and relocation report; adjust C or retry profile", "historical-candidate"
        corrections.append({"function_key": row.get("function_key", ""), "module": row.get("module", ""), "category": category, "next_action": action, "retry_profile": retry, "first_difference": row.get("first_difference", ""), "raw_status": row.get("raw_match_status", "")})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fields = ["function_key", "module", "category", "next_action", "retry_profile", "first_difference", "raw_status"]
    with args.output.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(corrections)
    print(f"wrote {len(corrections)} mismatch correction rows")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
