#!/usr/bin/env python3
"""Create a per-overlay compile/link plan without linking original or SDK bytes."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--module", required=True)
    parser.add_argument("--objects", nargs="+", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = []
    with (ROOT / "reference" / "overlay_entry_points.csv").open(newline="", encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream))
    row = next((item for item in rows if Path(item["file"]).stem.upper() == args.module.upper()), None)
    if row is None:
        raise SystemExit(f"unknown overlay module: {args.module}")
    plan = {
        "module": args.module.upper(),
        "identity": f"{args.module.upper()}@{row['load_base']}",
        "load_base": row["load_base"],
        "entry_address": row["entry_address"],
        "compile_policy": "compile objects independently; preserve MIPS I ABI and GP policy from the selected compiler profile",
        "link_policy": "link this module independently; overlays are not simultaneous and must not be combined at one virtual address",
        "objects": args.objects,
        "relocatable_command": ["mipsel-linux-gnu-ld", "-r", "-o", f"{args.module.upper()}.reloc.o", *args.objects],
        "final_link_note": "Resolve all symbols before final binary emission; unresolved references remain blockers.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(plan, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"module": plan["module"], "load_base": plan["load_base"], "output": str(args.output)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
