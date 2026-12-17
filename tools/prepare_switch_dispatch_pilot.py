#!/usr/bin/env python3
"""Prepare a bounded, type-driven indirect-dispatch reconstruction pilot.

The inventory's 182 ``jalr``/indexed-load rows are not assumed to be C switch
statements.  This tool classifies their observable dispatch mechanism, selects
only readable scalar-table declarations with a direct source correction, and
emits a separate incremental historical queue.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RANKINGS = ROOT / "analysis/reconstruction_pipeline/compiler_codegen_investigation_002/candidate_rankings.csv"
LEDGER = ROOT / "analysis/reconstruction_pipeline/ledger/historical_verified_functions.csv"
PATTERN_ID = "indexed-function-pointer-table-type"
CALLBACK_SIGNATURE = "void (*)(void)"
INDEX_WIDTH_BITS = 8
TABLE_ELEMENT_WIDTH_BYTES = 4


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields: list[str] = []
    for row in rows:
        for field in row:
            if field not in fields:
                fields.append(field)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def base_key(value: str) -> str:
    return value.split(":variant:", 1)[0].split(":control:", 1)[0]


def identity(value: str) -> tuple[str, str]:
    bits = base_key(value).split(":")
    return (bits[1].upper(), bits[2].lower().removeprefix("0x")) if len(bits) >= 3 else ("", "")


def excluded_keys(paths: list[Path]) -> set[tuple[str, str]]:
    excluded = {
        identity(row.get("function_key", ""))
        for row in read_csv(LEDGER)
        if identity(row.get("function_key", "")) != ("", "")
    }
    for path in paths:
        if not path.is_file():
            continue
        for row in read_csv(path):
            for field in ("function_key", "base_function_key"):
                key = identity(row.get(field, ""))
                if key != ("", ""):
                    excluded.add(key)
    return excluded


def classify(row: dict[str, str], source: str) -> tuple[str, str]:
    target = row.get("target_tokens", "")
    candidate = row.get("candidate_tokens", "")
    combined = target + " " + candidate
    has_indirect_call = "jalr" in target
    has_switch_jump = "jr" in target and "jalr" not in target
    if has_switch_jump:
        return "compiler-generated switch jump table", "target uses an indirect jump rather than jalr"
    if not has_indirect_call:
        return "incorrectly reconstructed conditional branch", "indexed-load heuristic is not supported by target jalr/jr evidence"
    if re.search(r"\b(switch)\s*\(", source):
        return "state-machine dispatch", "source switch and indirect target are both present"
    jalr_index = target.split(" | ").index(next(token for token in target.split(" | ") if token.startswith("jalr")))
    after = target.split(" | ")[jalr_index + 1 :]
    post_dispatch = [
        token for token in after
        if not token.startswith(("nop", "lwra", "lws", "addiusp", "jrra"))
    ]
    if any(token.startswith(("lha", "lhu", "lw", "sw", "beq", "bne", "j")) for token in post_dispatch):
        return "state-machine dispatch", "object-field work or a conditional follows the selected handler"
    if "jalr" in combined and ("PTR_FUN_" in source or "PTR_LAB_" in source or "DAT_" in source):
        return "direct indexed callback table", "byte/parameter index, four-byte table stride, and indirect call are visible"
    return "function-pointer dispatch table", "indirect call through an indexed word table is visible"


def table_symbols(source: str) -> list[str]:
    return re.findall(r"^\s*volatile\s+unsigned\s+char\s+((?:PTR_FUN|PTR_LAB|DAT)_[A-Za-z0-9_]+)\s*;\s*$", source, re.MULTILINE)


def pattern_evidence(source: str, target: str, symbols: list[str]) -> dict[str, object]:
    """Recognize only the mechanically correct scalar-table shape.

    The correction is deliberately narrower than the indexed-load heuristic:
    the target must load a word after a four-byte index scale and call it with
    ``jalr``; the source must expose a scalar byte declaration, a void/no-arg
    callback typedef, and a casted indexed call through that same symbol.
    State-machine callers are reported but never selected because work after
    the callback is outside this source-only correction.
    """
    target_tokens = target.split(" | ")
    target_has_dispatch = "jalr" in target and "lw" in target and "sll" in target
    target_has_word_stride = bool(re.search(r"sll[^|]*,0x2", target))
    source_has_signature = "typedef void (*code)(void);" in source
    indexed_calls = []
    for symbol in symbols:
        if re.search(rf"\(\*\s*\(code\s*\*\)\s*\(&{re.escape(symbol)}\)\s*\[[^\]]+\]\s*\)\s*\(\s*\)\s*;", source):
            indexed_calls.append(symbol)
        elif re.search(rf"\(\*\*\(code\s*\*\*\)\(&{re.escape(symbol)}\s*\+\s*[^\)]+\)\)\(\s*\)\s*;", source):
            indexed_calls.append(symbol)
    reasons = []
    if not target_has_dispatch:
        reasons.append("target lacks jalr/lw/sll dispatch evidence")
    if not target_has_word_stride:
        reasons.append("target lacks four-byte index scale")
    if not source_has_signature:
        reasons.append("void/no-argument callback typedef is absent")
    if not symbols:
        reasons.append("scalar function-table declaration is absent")
    if not indexed_calls:
        reasons.append("casted indexed callback expression is absent")
    return {
        "recognized": not reasons,
        "reason": "evidence-backed scalar byte table and void callback array" if not reasons else "; ".join(reasons),
        "pattern_id": PATTERN_ID,
        "callback_signature": CALLBACK_SIGNATURE,
        "index_width_bits": INDEX_WIDTH_BITS,
        "table_element_width_bytes": TABLE_ELEMENT_WIDTH_BYTES,
        "index_scale_bytes": TABLE_ELEMENT_WIDTH_BYTES if target_has_word_stride else 0,
        "table_symbols": indexed_calls,
        "target_dispatch": target_has_dispatch,
        "target_tokens": target_tokens,
    }


def transform_source(source: str, symbols: list[str], evidence: dict[str, object] | None = None) -> tuple[str, list[str]] | None:
    evidence = evidence or pattern_evidence(source, "", symbols)
    if not symbols or not evidence.get("recognized"):
        return None
    changed = source
    for symbol in symbols:
        changed = re.sub(
            rf"^\s*volatile\s+unsigned\s+char\s+{re.escape(symbol)}\s*;\s*$",
            f"extern code {symbol}[];",
            changed,
            flags=re.MULTILINE,
        )
        # The decompiler export represents a function-pointer table as byte
        # arithmetic.  Once the table has its evidence-backed element type,
        # remove the redundant four-byte arithmetic so GCC sees one array
        # element, not a byte object.
        changed = re.sub(
            rf"\(\*\*\(code \*\*\)\(&{re.escape(symbol)} \+ (.*?) \* 4\)\)\(\);",
            lambda match: f"{symbol}[{match.group(1)}]();",
            changed,
        )
        changed = re.sub(
            rf"\(\*\(code \*\)\(&{re.escape(symbol)}\)\[(.*?)\]\)\(\);",
            lambda match: f"{symbol}[{match.group(1)}]();",
            changed,
        )
    if changed == source or "extern code" not in changed:
        return None
    return changed, symbols


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=ROOT / "analysis/reconstruction_pipeline/compiler_switch_dispatch_pilot_001")
    parser.add_argument("--generated-root", type=Path, default=ROOT / "reconstruction/manual_candidates/compiler_switch_dispatch_pilot_001")
    parser.add_argument("--max-candidates", type=int, default=25)
    parser.add_argument("--exclude-manifest", action="append", type=Path, default=[])
    args = parser.parse_args()
    output = args.output_dir.resolve()
    generated = args.generated_root.resolve()
    output.mkdir(parents=True, exist_ok=True)
    generated.mkdir(parents=True, exist_ok=True)

    excluded = excluded_keys(args.exclude_manifest)
    inventory: list[dict[str, object]] = []
    for row in read_csv(RANKINGS):
        key = base_key(row.get("function_key", ""))
        source_path = ROOT / row.get("source_path", "")
        if identity(key) in excluded or not source_path.is_file():
            continue
        try:
            mismatch = int(row.get("raw_mismatch_count", "-1"))
            difference = int(row.get("instruction_difference_estimate", "99"))
        except ValueError:
            continue
        if mismatch < 0 or mismatch > 8 or difference > 14:
            continue
        if row.get("category") in {"constant-materialization", "insufficient-token-evidence", "local-branch-relocation"}:
            continue
        target = row.get("target_tokens", "")
        candidate = row.get("candidate_tokens", "")
        combined = target + " " + candidate
        if "jalr" not in target or "sll" not in combined or "lw" not in combined:
            continue
        source = source_path.read_text(encoding="utf-8", errors="ignore")
        symbols = table_symbols(source)
        category, evidence = classify(row, source)
        pattern = pattern_evidence(source, target, symbols)
        relocation_gap = bool(re.search(r"luiat,0x0|lwv[0-3],0x0\(", candidate)) and bool(re.search(r"luiat,0x8|lwv[0-3],[-0-9a-fx]+\(at\)", target))
        if category != "direct indexed callback table":
            pattern = dict(pattern)
            pattern["recognized"] = False
            pattern["reason"] = "state-machine post-dispatch work requires a separate callback/state model"
        transform = transform_source(source, symbols, pattern)
        inventory.append({
            **row,
            "base_function_key": key,
            "mechanism_category": category,
            "dispatch_family": "function-pointer dispatch table" if "jalr" in target else "compiler switch/jump table",
            "evidence_basis": evidence,
            "table_symbols": ";".join(symbols),
            "recognized_table_symbols": ";".join(str(item) for item in pattern["table_symbols"]),
            "pattern_id": pattern["pattern_id"],
            "callback_signature": pattern["callback_signature"],
            "index_width_bits": pattern["index_width_bits"],
            "table_element_width_bytes": pattern["table_element_width_bytes"],
            "index_scale_bytes": pattern["index_scale_bytes"],
            "recognition_reason": pattern["reason"],
            "table_address_or_relocation_gap": str(relocation_gap).lower(),
            "source_correction_available": str(transform is not None).lower(),
            "evidence_strength": 8 if transform is not None and mismatch == 0 and difference <= 7 else 6 if transform is not None else 3,
            "estimated_difficulty": "low" if transform is not None and difference <= 7 else "medium",
            "potential_reuse": "high" if transform is not None else "medium",
        })
    inventory.sort(key=lambda row: (-int(row["evidence_strength"]), int(row["raw_mismatch_count"]), int(row["instruction_difference_estimate"]), str(row["function_key"])))
    selected: list[dict[str, object]] = []
    selected_ids: set[tuple[str, str]] = set()
    for row in inventory:
        if len(selected) >= max(1, args.max_candidates):
            break
        if row["source_correction_available"] != "true":
            continue
        source = (ROOT / str(row["source_path"])).read_text(encoding="utf-8", errors="ignore")
        pattern = pattern_evidence(source, str(row["target_tokens"]), str(row["table_symbols"]).split(";"))
        transformed = transform_source(source, str(row["table_symbols"]).split(";"), pattern)
        if transformed is None:
            continue
        row_identity = identity(str(row["base_function_key"]))
        if row_identity in selected_ids:
            continue
        selected_ids.add(row_identity)
        key = str(row["base_function_key"])
        module = str(row["module"])
        address = str(row["address"]).lower()
        source_name = f"{module}__{address.removeprefix('0x')}.c"
        dest = generated / source_name
        text = "/* Assembly-guided manual reconstruction; switch-dispatch type correction. */\n" + transformed[0]
        dest.write_text(text, encoding="utf-8")
        function_key = f"{key}:variant:switch_dispatch_table_001"
        selected.append({
            "function_key": function_key,
            "base_function_key": key,
            "module": module,
            "address": row["address"],
            "source": "main" if module.upper() == "MAIN" else "overlay",
            "matrix_source_path": str(dest.relative_to(ROOT)) if dest.is_relative_to(ROOT) else str(dest),
            "matrix_source_type": "switch-dispatch-type-correction",
            "source_provenance": "Assembly-guided manual reconstruction; original source preserved; evidence-backed function-pointer table type correction",
        "variant_recipe": PATTERN_ID,
            "baseline_raw_mismatch_count": row["raw_mismatch_count"],
            "target_instruction_count": row["target_instruction_count"],
            "diagnosis": "replace scalar byte table declaration with code-pointer array and remove decompiler byte arithmetic",
            "mismatch_positions": row.get("known_instruction_differences", ""),
            "header_rewrite": str(row["table_symbols"]),
            "validated_pattern": PATTERN_ID,
            "mechanism_category": row["mechanism_category"],
            "evidence_basis": row["evidence_basis"],
            "pattern_id": PATTERN_ID,
            "callback_signature": CALLBACK_SIGNATURE,
            "index_width_bits": INDEX_WIDTH_BITS,
            "table_element_width_bytes": TABLE_ELEMENT_WIDTH_BYTES,
            "index_scale_bytes": TABLE_ELEMENT_WIDTH_BYTES,
            "correction_guard": "target jalr + lw + sll(index,2); scalar byte table; void/no-arg callback; no state-machine post-dispatch correction",
        })

    write_csv(output / "switch_dispatch_inventory.csv", inventory)
    write_csv(output / "pilot_manifest.csv", selected)
    write_csv(output / "historical_queue.csv", selected)
    summary = {
        "eligible_switch_rows": len(inventory),
        "unique_eligible_identities": len({identity(str(row["base_function_key"])) for row in inventory}),
        "selected_candidates": len(selected),
        "selected_unique_identities": len(selected_ids),
        "selected_categories": dict(Counter(str(row["mechanism_category"]) for row in selected)),
        "inventory_categories": dict(Counter(str(row["mechanism_category"]) for row in inventory)),
        "function_pointer_dispatch_rows": sum(row["dispatch_family"] == "function-pointer dispatch table" for row in inventory),
        "table_address_or_relocation_gap_rows": sum(row["table_address_or_relocation_gap"] == "true" for row in inventory),
        "conditional_branch_reconstruction_rows": sum(row["mechanism_category"] == "incorrectly reconstructed conditional branch" for row in inventory),
        "compiler_switch_jump_table_rows": sum(row["mechanism_category"] == "compiler-generated switch jump table" for row in inventory),
        "source_correction_policy": "Only scalar byte declarations with a visible indexed jalr table and a mechanical code-pointer-array correction are selected; no unresolved relocation is ignored.",
        "historical_queue": str((output / "historical_queue.csv").relative_to(ROOT)),
    }
    (output / "pilot_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    lines = [
        "# Switch and indirect-dispatch investigation",
        "",
        f"The filtered inventory contains {len(inventory)} of the 182 recurring indexed-dispatch rows. It is a subset of the remaining eligible inventory, not the complete function inventory.",
        "",
        "## Mechanism classification",
        "",
    ]
    for category, count in sorted(summary["inventory_categories"].items()):
        lines.append(f"- `{category}`: {count} rows.")
    lines.extend([
        "",
        f"{summary['table_address_or_relocation_gap_rows']} rows expose a target table address while the candidate retains a zero-base or unresolved table representation. These are recorded as address/type evidence, not silently normalized.",
        f"Function-pointer dispatch family: {summary['function_pointer_dispatch_rows']} rows; direct indexed callback subtype: {summary['inventory_categories'].get('direct indexed callback table', 0)}; state-machine-like subtype: {summary['inventory_categories'].get('state-machine dispatch', 0)}.",
        f"Compiler-generated switch jump tables: {summary['compiler_switch_jump_table_rows']}; no target `jr` table dispatch was present in this filtered 182-row set. The observed targets use `jalr`, indicating function-pointer or callback dispatch.",
        "",
        f"The bounded pilot contains {len(selected)} candidates. Each source preserves its original file separately and changes only the table declaration/expression supported by the indexed `sll`/`lw`/`jalr` sequence.",
    ])
    (output / "switch_dispatch_investigation.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
