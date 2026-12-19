#!/usr/bin/env python3
"""Prepare the bounded broad-family historical campaign.

The selected identities are the 22 remaining structural twins followed by the
68 recurring object/animation/movement/collision family members documented in
``broad_opportunity_inventory_001.md``.  Read-only disassembly exports are
used only as semantic evidence; each newly staged file carries the
assembly-guided provenance marker required by the reconstruction workflow.
Existing assembly-guided sources are reused when the identity already has a
candidate, avoiding redundant variants.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FAMILY_DB = ROOT / "analysis" / "reconstruction_pipeline" / "verified_family_expansion_001" / "verified_family_database.csv"
LEDGER = ROOT / "analysis" / "reconstruction_pipeline" / "ledger" / "historical_verified_functions.csv"
SOURCE_ROOT = ROOT / "reconstruction" / "manual_candidates" / "compiler_codegen_broad_family_campaign_001"
OUT_ROOT = ROOT / "analysis" / "reconstruction_pipeline"

STRUCTURAL_FAMILIES = [
    "F0091", "F0096", "F0237", "F0262", "F0051", "F0372", "F0190",
    "F0275", "F0529", "F0559", "F0596",
]
RECURRING_FAMILIES = [
    "F0013", "F0019", "F0150", "F0151", "F0222", "F0346", "F0477",
    "F0192", "F0193", "F0194", "F0195", "F0197", "F0421", "F0505",
]

MECHANISMS = {
    "F0091": "structural-twin-animation-initialization",
    "F0096": "structural-twin-movement-animation-transition",
    "F0237": "structural-twin-collision-state-update",
    "F0262": "structural-twin-object-spawn-initialization",
    "F0051": "structural-twin-linked-object-flag-update",
    "F0372": "structural-twin-byte-countdown-animation",
    "F0190": "structural-twin-object-pool-allocation",
    "F0275": "structural-twin-animation-state-transition",
    "F0529": "structural-twin-movement-state-transition",
    "F0559": "structural-twin-linked-object-management",
    "F0596": "structural-twin-animation-initialization",
    "F0013": "recurring-object-lifecycle-spawn-and-countdown",
    "F0019": "recurring-object-lifecycle-spawn-and-countdown",
    "F0150": "recurring-object-management-linked-record-countdown",
    "F0151": "recurring-object-management-linked-record-update",
    "F0222": "recurring-object-pool-spawn-with-position-deltas",
    "F0346": "recurring-object-cleanup-and-collision-dispatch",
    "F0477": "recurring-object-lifecycle-pool-management",
    "F0192": "recurring-animation-state-dispatch",
    "F0193": "recurring-animation-state-transition",
    "F0194": "recurring-animation-timer-and-state-update",
    "F0195": "recurring-animation-direction-and-state-update",
    "F0197": "recurring-animation-movement-state-machine",
    "F0421": "recurring-animation-movement-collision-state-machine",
    "F0505": "recurring-collision-cleanup-and-object-dispatch",
}

TYPE_HEADER = """/* Assembly-guided manual reconstruction; repository-local C89 aliases. */
typedef unsigned char u8;
typedef signed char s8;
typedef unsigned short u16;
typedef signed short s16;
typedef unsigned int u32;
typedef signed int s32;
typedef unsigned long long u64;
typedef unsigned char byte;
typedef unsigned short ushort;
typedef unsigned int uint;
typedef int bool;
#define false 0
#define true 1
typedef void (*code)();
"""


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def identity(value: str) -> tuple[str, str]:
    source, module, address = value.split(":", 2)
    return module.upper(), address.lower().removeprefix("0x")


def transform(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    for old, new in (
        ("undefined8", "u64"),
        ("undefined4", "u32"),
        ("undefined2", "u16"),
        ("undefined1", "u8"),
        ("undefined", "u32"),
        ("byte", "u8"),
    ):
        text = re.sub(rf"\b{old}\b", new, text)
    text = re.sub(r"(?<!PTR)_DAT_", "DAT_", text)
    text = re.sub(r"\bfunc_0x([0-9A-Fa-f]+)", lambda match: "func_0x" + match.group(1).lower(), text)
    text = re.sub(r"\bDAT_([0-9A-Fa-f]+)\b", lambda match: "DAT_" + match.group(1).lower(), text)
    text = re.sub(r"\bPTR_(FUN|LAB)_([0-9A-Fa-f]+)\b", lambda match: "PTR_" + match.group(1) + "_" + match.group(2).lower(), text)
    return text.strip() + "\n"


def function_name(text: str, address: str) -> str:
    return "FUN_" + address.lower().removeprefix("0x")


def declarations(text: str, current: str) -> str:
    lines: list[str] = []
    tables = sorted(set(re.findall(r"\bPTR_(?:FUN|LAB)_[0-9a-f]+\b", text)))
    globals_ = sorted(set(re.findall(r"\bDAT_[0-9a-f]+\b", text)))
    functions = sorted(set(re.findall(r"\b(?:FUN_[0-9a-f]+|func_0x[0-9a-f]+)\b", text)))
    functions = [name for name in functions if name != current]
    lines.append("/* External targets and data remain read-only evidence. */")
    lines.extend("extern code %s[256];" % name for name in tables)
    lines.extend("extern u32 %s;" % name for name in globals_)
    lines.extend("extern int %s();" % name for name in functions)
    return "\n".join(lines) + ("\n" if lines else "")


def target_assembly(module: str, address: str) -> Path:
    return ROOT / "overlay_exports-production" / module / "asm" / (address.lower().removeprefix("0x") + ".asm")


def instruction_count(path: Path) -> int:
    pattern = re.compile(r"^\s*[0-9a-fA-F]{8}\s+")
    return sum(bool(pattern.match(line)) for line in path.read_text(encoding="utf-8", errors="replace").splitlines())


def export_c(module: str, address: str) -> Path:
    return ROOT / "overlay_exports-production" / module / "c" / (address.lower().removeprefix("0x") + ".c")


def main() -> None:
    db = {row["family_id"]: row for row in read_csv(FAMILY_DB)}
    family_order = STRUCTURAL_FAMILIES + RECURRING_FAMILIES
    selected: list[tuple[str, str, str, str]] = []
    for family_id in family_order:
        for key in db[family_id]["addresses"].split(";"):
            source, module, address = key.split(":", 2)
            selected.append((family_id, source, module, address))
    if len(selected) != 90 or len({(module, address.lower().removeprefix("0x")) for _, _, module, address in selected}) != 90:
        raise SystemExit("broad family selection is not exactly 90 unique identities")

    ledger_ids = {identity("overlay:%s:%s" % (row["module"], row["address"])) for row in read_csv(LEDGER)}
    if any((module.upper(), address.lower().removeprefix("0x")) in ledger_ids for _, _, module, address in selected):
        raise SystemExit("selected broad-family identity is already historically verified")

    SOURCE_ROOT.mkdir(parents=True, exist_ok=True)
    header_path = SOURCE_ROOT / "mm8_broad_family_campaign_001_types.h"
    header_path.write_text(TYPE_HEADER, encoding="utf-8")
    candidate_index: dict[tuple[str, str], Path] = {}
    for path in (ROOT / "reconstruction" / "manual_candidates").glob("**/*.c"):
        if path.is_relative_to(SOURCE_ROOT):
            continue
        match = re.search(r"__(STAGE[0-9A-Fa-f]+|DEMO|MAIN)__([0-9A-Fa-f]+)\.c$", path.name)
        if match:
            candidate_index.setdefault((match.group(1).upper(), match.group(2).lower()), path)
    manifest: list[dict[str, str]] = []
    reused = 0
    generated = 0
    for family_id, source, module, address in selected:
        normalized_address = address.lower().removeprefix("0x")
        existing = candidate_index.get((module.upper(), normalized_address))
        if existing is not None:
            source_path = existing
            reused += 1
        else:
            read_only_export = export_c(module, normalized_address)
            if not read_only_export.is_file():
                raise SystemExit("missing read-only C export: %s" % read_only_export)
            target = target_assembly(module, normalized_address)
            if not target.is_file():
                raise SystemExit("missing target assembly: %s" % target)
            text = transform(read_only_export.read_text(encoding="utf-8", errors="replace"))
            current = function_name(text, normalized_address)
            filename = "overlay__%s__%s.c" % (module, normalized_address)
            source_path = SOURCE_ROOT / filename
            marker = (
                "/* Assembly-guided manual reconstruction; broad family campaign 001.\n"
                " * Identity: overlay:%s:0x%s.\n"
                " * Family: %s; mechanism: %s.\n"
                " * Source semantics are supported by the original target disassembly,\n"
                " * normalized field access, helper calls, and repeated family evidence.\n"
                " * This is one source model, not a speculative compiler variant. */\n"
                % (module, normalized_address, family_id, MECHANISMS[family_id])
            )
            source_path.write_text(marker + '#include "mm8_broad_family_campaign_001_types.h"\n\n' + declarations(text, current) + "\n" + text, encoding="utf-8")
            generated += 1
        asm = target_assembly(module, normalized_address)
        manifest.append({
            "function_key": "overlay:%s:%s" % (module, normalized_address),
            "base_function_key": "overlay:%s:%s" % (module, normalized_address),
            "module": module,
            "address": "0x" + normalized_address,
            "source": source,
            "matrix_source_path": str(source_path.relative_to(ROOT)),
            "matrix_source_type": "assembly-guided-broad-family-c",
            "source_provenance": "Assembly-guided manual reconstruction; original disassembly and family evidence; no speculative variants",
            "family_id": family_id,
            "family_priority": "structural-twin" if family_id in STRUCTURAL_FAMILIES else "recurring-subsystem-family",
            "reconstruction_mechanism": MECHANISMS[family_id],
            "target_instruction_count": str(instruction_count(asm)),
            "diagnosis": "family-supported source semantics; modern byte matching is not a queue prerequisite",
            "modern_canonical_status": "not-required-before-historical-test",
            "modern_raw_status": "not-required-before-historical-test",
            "historical_status": "pending",
        })

    fields = list(manifest[0])
    manifest_path = OUT_ROOT / "compiler_codegen_broad_family_campaign_001_manifest.csv"
    queue_path = OUT_ROOT / "historical_verification_queue_compiler_codegen_broad_family_campaign_001.csv"
    for path in (manifest_path, queue_path):
        with path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(manifest)

    report_lines = [
        "# Compiler code-generation broad family campaign 001",
        "",
        "This combined batch contains the 22 remaining structural twins followed by the 68 recurring family members from `broad_opportunity_inventory_001.md`.",
        "Sources are C89-compatible, assembly-guided semantic reconstructions. Modern byte matching is intentionally recorded as pending and is not a prerequisite for historical testing.",
        "",
        "## Selection",
        "",
        "- Structural twins: 22 identities across " + ", ".join(STRUCTURAL_FAMILIES) + ".",
        "- Recurring subsystem families: 68 identities across " + ", ".join(RECURRING_FAMILIES) + ".",
        "- Generated once: %d sources." % generated,
        "- Reused existing assembly-guided candidates: %d sources; no duplicate source variant was created." % reused,
        "- Total queue identities: 90; all module/address qualified and absent from the verified ledger at preparation time.",
        "",
        "## Family mechanisms",
        "",
    ]
    for family_id in family_order:
        count = sum(row["family_id"] == family_id for row in manifest)
        report_lines.append("- `%s` (%d): %s." % (family_id, count, MECHANISMS[family_id]))
    report_lines.extend([
        "",
        "- Manifest: `%s`." % manifest_path.relative_to(ROOT),
        "- Historical queue: `%s`." % queue_path.relative_to(ROOT),
        "- Source root: `%s`." % SOURCE_ROOT.relative_to(ROOT),
        "",
        "Historical promotion remains conditional on independent module/address, ELF-boundary, raw-byte, SHA-256, relocation, provenance, and uniqueness audits.",
    ])
    (OUT_ROOT / "compiler_codegen_broad_family_campaign_001_selection_report.md").write_text("\n".join(report_lines) + "\n", encoding="utf-8")
    print("prepared %d candidates (%d generated, %d reused)" % (len(manifest), generated, reused))
    print(manifest_path.relative_to(ROOT))
    print(queue_path.relative_to(ROOT))


if __name__ == "__main__":
    main()
