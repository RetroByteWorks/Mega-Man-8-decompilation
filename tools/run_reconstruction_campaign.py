#!/usr/bin/env python3
"""Generate and verify a bounded modern-GCC reconstruction campaign.

Existing decompiler exports are treated as candidate-source evidence.  They
are adapted into standalone C files only when needed; the exports themselves
remain read-only.  Modern matches are always emitted into a historical
verification queue and are never marked definitive by this tool.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "reconstruction_pipeline"
LEDGER = OUT / "ledger"
CAMPAIGN_ROOT = ROOT / "reconstruction" / "campaign_candidates"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def export_path(row: dict[str, str]) -> Path:
    address = row["address"].lower().removeprefix("0x")
    if row["source"] == "main":
        return ROOT / "exports" / "c" / f"{address}.c"
    return ROOT / "overlay_exports-production" / row["module"] / "c" / f"{address}.c"


def candidate_path(row: dict[str, str], wave_name: str) -> Path:
    key = row["function_key"].replace(":", "__")
    return CAMPAIGN_ROOT / wave_name / f"{key}.c"


def adapt_export(source: Path, destination: Path) -> str:
    """Make a compile-oriented candidate from a Ghidra C export.

    This is intentionally a source adaptation, not a semantic claim.  Missing
    Ghidra primitive aliases and unresolved data/function symbols are declared
    locally so the modern compiler can test the exported control/data shape.
    """
    text = source.read_text(encoding="utf-8", errors="replace")
    aliases = sorted(set(re.findall(r"\bundefined\d*\b", text)))
    symbols = sorted(set(re.findall(r"\b_?(?:(?:DAT|UNK)_[0-9A-Fa-f]+|PTR_[A-Za-z]+_[0-9A-Fa-f]+)\b", text)))
    functions = sorted(set(re.findall(r"\b(?:FUN|func_0x)_[0-9A-Fa-f]+\b", text)))
    defined = set(re.findall(r"^\s*[A-Za-z_][A-Za-z0-9_ *]*\b((?:FUN|func_0x)_[0-9A-Fa-f]+)\s*\(", text, re.MULTILINE))
    functions = [function for function in functions if function not in defined]
    prologue = [
        "/* Generated reconstruction candidate from an existing C export. */",
        f"/* Evidence source: {source.relative_to(ROOT)} */",
        "#define false 0",
        "#define true 1",
        "typedef unsigned char byte;",
        "typedef unsigned char bool;",
        "typedef unsigned char undefined;",
        "typedef unsigned char undefined1;",
        "typedef unsigned short undefined2;",
        "typedef unsigned int undefined4;",
        "typedef unsigned long long undefined8;",
        "typedef unsigned short ushort;",
        "typedef unsigned int uint;",
        "typedef unsigned long ulong;",
        "typedef unsigned long long ulonglong;",
        "typedef void (*code)(void);",
    ]
    for alias in aliases:
        if alias not in {"undefined", "undefined1", "undefined2", "undefined4", "undefined8"}:
            prologue.append(f"typedef unsigned int {alias};")
    for symbol in symbols:
        prologue.append(f"volatile unsigned char {symbol};")
    for function in functions:
        prologue.append(f"extern int {function}();")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text("\n".join(prologue) + "\n\n" + text.lstrip() + "\n", encoding="utf-8")
    return "generated-export-adaptation"


def campaign_manifest(source_rows: list[dict[str, str]], wave_name: str) -> list[dict[str, str]]:
    rows = []
    for source_row in source_rows:
        source = export_path(source_row)
        destination = candidate_path(source_row, wave_name)
        if source.is_file():
            source_type = adapt_export(source, destination)
        else:
            source_type = "unavailable"
        row = dict(source_row)
        row.update({
            "matrix_scope": wave_name,
            "matrix_source_path": str(destination.relative_to(ROOT)) if destination.is_file() else "",
            "matrix_source_type": source_type,
            "source_available": str(destination.is_file()).lower(),
        })
        rows.append(row)
    return rows


def merge_fields(rows: list[dict[str, object]], preferred: list[str]) -> list[str]:
    return preferred + sorted({key for row in rows for key in row if key not in preferred})


def update_ledger(wave_name: str, manifest: list[dict[str, str]], statuses: list[dict[str, str]]) -> None:
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    by_key = {row["function_key"]: row for row in statuses}
    rows = []
    for row in manifest:
        status = by_key.get(row["function_key"], {})
        modern = status.get("modern_matching_status", status.get("matching_status", "not-run"))
        rows.append({
            "function_key": row["function_key"],
            "module": row["module"],
            "address": row["address"],
            "family_id": row.get("family_id", ""),
            "bank": row["module"],
            "wave": wave_name,
            "status": "modern-matching-awaiting-history" if modern == "matching" else "modern-nonmatching-awaiting-history",
            "attempts": 1,
            "retry_reason": "" if modern == "matching" else "modern canonical mismatch",
            "blocker": "historical compiler queue" if modern == "matching" else "modern canonical mismatch",
            "fallback_mode": "none",
            "canonical_status": modern,
            "historical_status": "queued",
            "definitive_status": "not-historically-verified",
            "updated_utc": now,
        })
    write_csv(LEDGER / f"{wave_name}_functions.csv", rows, [
        "function_key", "module", "address", "family_id", "bank", "wave", "status", "attempts",
        "retry_reason", "blocker", "fallback_mode", "canonical_status", "historical_status",
        "definitive_status", "updated_utc",
    ])


def update_waves(wave_name: str, count: int, matching: int) -> None:
    path = LEDGER / "waves.csv"
    rows = read_csv(path) if path.is_file() else []
    rows = [row for row in rows if row.get("wave") != wave_name]
    rows.append({
        "wave": wave_name,
        "scope": f"{count} ranked reconstruction candidates",
        "status": "modern-verified-awaiting-historical" if matching else "modern-processed-awaiting-historical",
        "gate": "modern campaign gate; historical verification queue required for definitive status",
    })
    write_csv(path, rows, ["wave", "scope", "status", "gate"])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=OUT / "top100_reconstruction_candidates.csv")
    parser.add_argument("--offset", type=int, default=0, help="skip this many ranked rows from the manifest")
    parser.add_argument("--count", type=int, help="maximum rows in this campaign wave")
    parser.add_argument("--wave", default="top100_wave_001")
    parser.add_argument("--output-prefix", default="top100_wave_001")
    args = parser.parse_args()

    gate_path = OUT / "integration_status.json"
    gate = json.loads(gate_path.read_text(encoding="utf-8")) if gate_path.is_file() else {}
    if gate.get("modern_campaign_authorized", gate.get("campaign_authorized")) is not True:
        print("modern campaign blocked: integration gate has not authorized modern reconstruction")
        return 3
    control_path = OUT / "campaign_control.json"
    control = json.loads(control_path.read_text(encoding="utf-8")) if control_path.is_file() else {}
    if control.get("status") == "suspended" and not (OUT / f"{args.wave}_summary.json").is_file():
        print("campaign expansion suspended: accuracy audit must complete before a new wave")
        return 4

    selected = read_csv(args.manifest)
    if args.offset:
        selected = selected[args.offset:]
    if args.count is not None:
        selected = selected[:args.count]
    manifest = campaign_manifest(selected, args.wave)
    manifest_path = OUT / f"{args.wave}_manifest.csv"
    manifest_fields = merge_fields(manifest, ["rank", "function_key", "source", "module", "address", "matrix_scope", "matrix_source_path", "matrix_source_type", "source_available"])
    write_csv(manifest_path, manifest, manifest_fields)

    command = [
        sys.executable,
        str(ROOT / "tools" / "reconstruct_pipeline.py"),
        "--manifest", str(manifest_path),
        "--source-root", str(CAMPAIGN_ROOT / args.wave),
        "--build-root", str(ROOT / "reconstruction" / "build" / "campaigns" / args.wave),
        "--campaign",
        "--compare",
        "--output-prefix", args.output_prefix,
    ]
    result = subprocess.run(command, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(result.stdout, end="")
    status_path = OUT / f"{args.output_prefix}_status.csv"
    statuses = read_csv(status_path) if status_path.is_file() else []
    by_key = {row["function_key"]: row for row in statuses}
    queue = []
    for row in manifest:
        status = by_key.get(row["function_key"], {})
        modern = status.get("modern_matching_status", status.get("matching_status", "not-run"))
        queue_row = dict(row)
        queue_row.update({
            "modern_status": modern,
            "modern_compile_returncode": status.get("compile_returncode", ""),
            "modern_object_returncode": status.get("object_returncode", ""),
            "historical_status": "queued",
            "historical_profiles": "gcc-2.95.2-psx-o2-g0;gcc-2.8.1-psx-o2-g0;gcc-2.8.0-psx-o2-g0;gcc-2.7.2-psx-o2-g0",
            "definitive_status": "not-historically-verified",
            "queue_priority": "high" if modern == "matching" else "normal",
        })
        queue.append(queue_row)
    queue_path = OUT / "historical_verification_queue.csv"
    existing_queue = read_csv(queue_path) if queue_path.is_file() else []
    merged_queue = {row["function_key"]: row for row in existing_queue}
    merged_queue.update({row["function_key"]: row for row in queue})
    queue = list(merged_queue.values())
    queue_fields = merge_fields(queue, ["function_key", "module", "address", "matrix_source_path", "matrix_source_type", "modern_status", "historical_status", "definitive_status", "queue_priority"])
    write_csv(queue_path, queue, queue_fields)
    matching = sum(row.get("modern_matching_status", row.get("matching_status")) == "matching" for row in statuses)
    update_ledger(args.wave, manifest, statuses)
    update_waves(args.wave, len(manifest), matching)
    summary = {
        "wave": args.wave,
        "manifest": str(manifest_path.relative_to(ROOT)),
        "status": str(status_path.relative_to(ROOT)),
        "historical_queue": str(queue_path.relative_to(ROOT)),
        "functions": len(manifest),
        "modern_matching": matching,
        "modern_nonmatching": len(manifest) - matching,
        "historical_status": "queued",
        "definitive_status": "not-historically-verified",
        "pipeline_exit": result.returncode,
    }
    (OUT / f"{args.wave}_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
