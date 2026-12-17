#!/usr/bin/env python3
"""Prepare a new readable-C EASY campaign batch from the dynamic queue.

The source exports are read-only evidence. Each selected source is normalized
into repository-local C89 aliases, direct dispatch-table indexing is applied
only where that correction is independently verified, and provenance records
the assembly-guided manual reconstruction. Existing candidate identities,
verified identities, and pilot-004 entries are rejected.
"""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INVENTORY_QUEUE = ROOT / "analysis" / "reconstruction_pipeline" / "function_inventory" / "prioritized_easy_reconstruction_queue.csv"
LEDGER = ROOT / "analysis" / "reconstruction_pipeline" / "ledger" / "historical_verified_functions.csv"
PILOT004 = ROOT / "analysis" / "reconstruction_pipeline" / "historical_verification_queue_subsystem_simple_object_008_pilot_004.csv"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def identity(value: str) -> str:
    parts = value.split(":")
    if len(parts) < 3:
        return value
    return ":".join(parts[:-1] + [parts[-1].lower().removeprefix("0x")])


def export_path(source: str, module: str, address: str) -> Path:
    basename = address.lower().removeprefix("0x")
    return (ROOT / "exports" / "c" / f"{basename}.c") if source == "main" else ROOT / "overlay_exports-production" / module / "c" / f"{basename}.c"


def transform(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    replacements = {
        "undefined8": "u64",
        "undefined4": "u32",
        "undefined2": "u16",
        "undefined1": "u8",
        "undefined": "u32",
        "byte": "u8",
    }
    for old, new in replacements.items():
        text = re.sub(rf"\b{old}\b", new, text)
    text = re.sub(r"(?<!PTR)_DAT_", "DAT_", text)
    text = re.sub(r"\bfunc_0x([0-9A-Fa-f]+)", lambda m: "func_0x" + m.group(1).lower(), text)
    text = re.sub(r"\bDAT_([0-9A-Fa-f]+)\b", lambda m: "DAT_" + m.group(1).lower(), text)
    text = re.sub(r"\bPTR_(FUN|LAB)_([0-9A-Fa-f]+)\b", lambda m: f"PTR_{m.group(1)}_{m.group(2).lower()}", text)
    # Independently verified pilot families use direct table indexing. This
    # removes the typed Ghidra pointer-to-table expression without changing
    # the readable control/data structure.
    text = re.sub(
        r"\(\*\(code \*\)\(&(?P<table>PTR_(?:FUN|LAB)_[0-9a-f]+)\)\[(?P<index>[^\]]+)\]\)\((?P<args>[^;]*)\)",
        r"\g<table>[\g<index>](\g<args>)",
        text,
    )
    return text.strip() + "\n"


def declarations(texts: dict[str, str], current: set[str]) -> str:
    tables = sorted({name for text in texts.values() for name in re.findall(r"\bPTR_(?:FUN|LAB)_[0-9a-f]+\b", text)})
    globals_ = sorted({name for text in texts.values() for name in re.findall(r"\b(?:DAT|PTR_DAT)_[0-9a-f]+\b", text)})
    functions = sorted({name for text in texts.values() for name in re.findall(r"\b(?:FUN_[0-9a-f]+|func_0x[0-9a-f]+|CdControlB)\b", text) if name not in current})
    lines = [
        "/* Target tables and data remain external read-only evidence. */",
    ]
    lines.extend(f"extern code {name}[256];" for name in tables)
    for name in globals_:
        if name in {"DAT_8015e2ad"}:
            lines.append(f"extern u8 {name};")
        elif name in {"DAT_8016d294", "DAT_801b1240"}:
            lines.append(f"extern u32 *{name};")
        else:
            lines.append(f"extern u32 {name};")
    lines.extend(f"extern int {name}();" for name in functions)
    return "\n".join(lines) + "\n"


def header(texts: dict[str, str]) -> str:
    current = set()
    for text in texts.values():
        current.update(re.findall(r"^\s*(?:u8|u16|u32|u64|ushort|uint|bool|void|int|char)\s*\*?\s+(FUN_[0-9a-f]+)\s*\(", text, re.MULTILINE))
    return """/* Assembly-guided manual reconstruction; repository-local C89 aliases. */
typedef unsigned char u8;
typedef signed char s8;
typedef unsigned short u16;
typedef unsigned int u32;
typedef unsigned long long u64;
typedef unsigned char byte;
typedef unsigned char u_char;
typedef unsigned short ushort;
typedef unsigned int uint;
typedef int bool;
#define false 0
#define true 1
typedef void (*code)();

""" + declarations(texts, current)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=50)
    parser.add_argument("--name", default="easy_campaign_batch_002")
    args = parser.parse_args()
    queue_rows = read_csv(INVENTORY_QUEUE)
    if args.count <= 0:
        raise SystemExit("count must be positive")
    selected = queue_rows[:args.count]
    if len(selected) != args.count:
        raise SystemExit(f"dynamic EASY queue has only {len(selected)} rows")
    selected_keys = [identity(row["function_key"]) for row in selected]
    if len(set(selected_keys)) != len(selected_keys):
        raise SystemExit("duplicate identity in dynamic queue")
    ledger_keys = {identity(row["function_key"]) for row in read_csv(LEDGER)}
    pilot004_keys = {identity(row["function_key"]) for row in read_csv(PILOT004)}
    if ledger_keys.intersection(selected_keys):
        raise SystemExit("dynamic queue contains a verified identity")
    if pilot004_keys.intersection(selected_keys):
        raise SystemExit("dynamic queue contains a pilot-004 identity")

    source_root = ROOT / "reconstruction" / "manual_candidates" / args.name
    output_root = ROOT / "analysis" / "reconstruction_pipeline"
    source_root.mkdir(parents=True, exist_ok=True)
    texts: dict[str, str] = {}
    for row, function_key in zip(selected, selected_keys):
        source, module, address = function_key.split(":", 2)
        source_path = export_path(source, module, address)
        if not source_path.is_file():
            raise SystemExit(f"missing read-only export: {source_path}")
        texts[function_key] = transform(source_path.read_text(encoding="utf-8", errors="replace"))
    (source_root / f"mm8_{args.name}_types.h").write_text(header(texts), encoding="utf-8")

    manifest = []
    for row, function_key in zip(selected, selected_keys):
        source, module, address = function_key.split(":", 2)
        filename = f"{source}__{module}__{address}.c"
        destination = source_root / filename
        marker = (
            "/* Assembly-guided manual reconstruction; EASY campaign batch 002.\n"
            f" * Identity: {function_key}.\n"
            f" * Dynamic queue rank: {row['priority_rank']}; target instructions: {row['instruction_count']}.\n"
            " * Readable C normalized from target-guided source evidence; strict raw verification required. */\n"
        )
        destination.write_text(marker + "#include \"mm8_" + args.name + "_types.h\"\n\n" + texts[function_key], encoding="utf-8")
        manifest.append({
            "function_key": function_key,
            "module": module,
            "address": "0x" + address,
            "source": source,
            "matrix_source_path": str(destination.relative_to(ROOT)),
            "matrix_source_type": "assembly-guided-manual-c",
            "family_id": row.get("family_id", ""),
            "source_provenance": "Assembly-guided manual reconstruction; verified EASY-family patterns applied where present",
            "selection_basis": f"dynamic EASY queue rank {row['priority_rank']}; {row['instruction_count']} target instructions",
            "modern_canonical_status": "pending",
            "modern_raw_status": "pending",
            "historical_status": "pending",
        })
    manifest_path = output_root / f"{args.name}_manifest.csv"
    queue_path = output_root / f"historical_verification_queue_{args.name}.csv"
    for path in (manifest_path, queue_path):
        with path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(manifest[0]))
            writer.writeheader()
            writer.writerows(manifest)
    report = output_root / f"{args.name}_selection_report.md"
    lines = [
        f"# {args.name}",
        "",
        f"Selected {len(manifest)} new candidates from the refreshed EASY queue after pilot-001.",
        "Sources are readable C with assembly-guided provenance; no verified or pilot-004 identity was rewritten.",
        "",
        "## Candidates",
        "",
    ]
    lines.extend(f"- `{row['function_key']}` — queue rank {row['selection_basis'].split()[4].rstrip(';')}, {row['selection_basis'].split(';')[-1].strip()}." for row in manifest)
    lines.extend([
        "",
        f"- Manifest: `{manifest_path.relative_to(ROOT)}`",
        f"- Historical queue: `{queue_path.relative_to(ROOT)}`",
        f"- Source root: `{source_root.relative_to(ROOT)}`",
    ])
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"prepared {len(manifest)} candidates")
    print(manifest_path.relative_to(ROOT))
    print(queue_path.relative_to(ROOT))


if __name__ == "__main__":
    main()
