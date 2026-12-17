#!/usr/bin/env python3
"""Prepare a small diagnosis-driven compiler-codegen pilot.

The pilot applies a transformation only when the target/candidate token
difference identifies the corresponding source-level cause: repeated pointer
loads, branch polarity, store ordering, or an independently evidenced global
width. It never alters the original source and never infers a match from a
canonical or relocation-only comparison.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RANKINGS = ROOT / "analysis/reconstruction_pipeline/compiler_codegen_investigation_002/candidate_rankings.csv"
LEDGER = ROOT / "analysis/reconstruction_pipeline/ledger/historical_verified_functions.csv"
PATTERN_KB = ROOT / "analysis/reconstruction_pipeline/compiler_codegen_pattern_knowledge_base.json"
sys.path.insert(0, str(ROOT / "tools"))
from reconstruct_pipeline import compile_one, compare_one, load_profile  # noqa: E402
from run_compiler_variant_experiment import copy_include_graph, read_csv, sha256, readelf_func_size  # noqa: E402
from psx_raw import compare_object, read_manifest  # noqa: E402


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = []
    for row in rows:
        for field in row:
            if field not in fields:
                fields.append(field)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields or ["status"])
        writer.writeheader()
        writer.writerows(rows)


def load_validated_patterns() -> dict[str, dict[str, object]]:
    data = json.loads(PATTERN_KB.read_text(encoding="utf-8"))
    return {
        str(item["pattern_id"]): item
        for item in data.get("patterns", [])
        if item.get("status") == "validated"
    }


def base_identity(key: str) -> str:
    return key.split(":variant:", 1)[0].split(":control:", 1)[0]


def token_mismatches(row: dict[str, str]) -> list[tuple[int, str, str]]:
    target = (row.get("target_tokens") or "").split(" | ")
    candidate = (row.get("candidate_tokens") or "").split(" | ")
    return [(index, target[index], candidate[index]) for index in range(min(len(target), len(candidate))) if target[index] != candidate[index]]


def invert_inner_branch(text: str) -> str | None:
    pattern = re.compile(r"(if\s*\(.+?\)\s*\{\s*)if\s*\(\s*\(([^()]+)\)\s*==\s*0\s*\)\s*\{([^{}]*)\}\s*else\s*\{([^{}]*)\}", re.S)
    match = pattern.search(text)
    if not match:
        return None
    condition, then_body, else_body = match.group(2).strip(), match.group(3), match.group(4)
    replacement = f"{match.group(1)}if (({condition}) != 0) {{{else_body}}} else {{{then_body}}}"
    return text[:match.start()] + replacement + text[match.end():]


def invert_simple_branch(text: str) -> str | None:
    """Apply the validated polarity transform to a flat if/else family member."""
    pattern = re.compile(
        r"if\s*\((?P<condition>.*?)\s*==\s*0\s*\)\s*"
        r"\{(?P<then>[^{}]*)\}\s*else\s*\{(?P<otherwise>[^{}]*)\}",
        re.S,
    )
    match = pattern.search(text)
    if not match:
        return None
    condition = match.group("condition").strip()
    replacement = (
        f"if (({condition}) != 0) {{{match.group('otherwise')}}} "
        f"else {{{match.group('then')}}}"
    )
    return text[:match.start()] + replacement + text[match.end():]


def swap_store_bodies(text: str) -> str | None:
    pattern = re.compile(r"if\s*\(\s*\(\*\(byte \*\)\([^\n]+\+ 0x25\)\) & 0x40\) == 0\s*\)\s*\{([^{}]*)\}\s*else\s*\{([^{}]*)\}", re.S)
    match = pattern.search(text)
    if not match:
        return None
    replacement = f"if ((*(byte *)(param_1 + 0x25) & 0x40) == 0) {{{match.group(2)}}} else {{{match.group(1)}}}"
    return text[:match.start()] + replacement + text[match.end():]


def reuse_parent_pointer(text: str) -> str | None:
    needle = "*(int *)(param_1 + 0x4c)"
    if text.count(needle) < 2:
        return None
    changed = text.replace(needle, "parent_1")
    brace = changed.find("{")
    if brace < 0:
        return None
    declaration = "\n  int parent_1;\n  parent_1 = *(int *)(param_1 + 0x4c);"
    return changed[:brace + 1] + declaration + changed[brace + 1:]


def source_transform(row: dict[str, str], text: str) -> tuple[str, str, dict[str, str]] | None:
    mismatches = token_mismatches(row)
    target = row.get("target_tokens", "")
    candidate = row.get("candidate_tokens", "")
    if "lwv1,0x4c(a0)" in target and "lwv0,0x4c(a0) | lwv1,0x4c(a0)" in candidate:
        changed = reuse_parent_pointer(text)
        if changed:
            return changed, "pointer-lifetime-reuse", {"diagnosis": "duplicate parent-pointer load; target keeps one loaded pointer live", "mismatch_positions": str([item[0] for item in mismatches])}
    if (
        any(a.startswith("beq") and b.startswith("bne") for _, a, b in mismatches)
        or ("beq" in target and "bne" in candidate)
    ) and "if" in text:
        try:
            branch_difference_estimate = int(row.get("instruction_difference_estimate", "99"))
        except ValueError:
            branch_difference_estimate = 99
        if branch_difference_estimate <= 4:
            changed = invert_inner_branch(text)
            if changed is None:
                changed = invert_simple_branch(text)
            if changed:
                return changed, "branch-polarity-and-delay", {"diagnosis": "target branch polarity differs while body order is equivalent", "mismatch_positions": str([item[0] for item in mismatches])}
    if "sba1,0x57(v1)" in target and "sba1,0x56(v1)" in candidate:
        changed = swap_store_bodies(text)
        if changed:
            return changed, "branch-store-order", {"diagnosis": "target delay/branch path stores the two byte fields in the opposite order", "mismatch_positions": str([item[0] for item in mismatches])}
    if "lhv1,-0x1db2(v1)" in target and "lwv1,0x0(v1)" in candidate:
        try:
            signed_global_difference_estimate = int(row.get("instruction_difference_estimate", "99"))
        except ValueError:
            signed_global_difference_estimate = 99
        if signed_global_difference_estimate <= 4:
            return text, "global-signed-halfword", {"diagnosis": "target uses signed halfword global load; copied header declaration will be narrowed", "header_rewrite": "DAT_8015e24e:u32->s16", "mismatch_positions": str([item[0] for item in mismatches])}
    if "lwv0,-0x4118(at)" in target and "lwv0,0x0(at)" in candidate:
        return text, "dispatch-table-address-type", {"diagnosis": "target table address is known but candidate retained unresolved table representation", "header_rewrite": "manual-global-table-review", "mismatch_positions": str([item[0] for item in mismatches])}
    if "lbuv0,0x29a4(v0)" in target and "lwv0,0x0(v0)" in candidate:
        return text, "global-byte-width", {"diagnosis": "target reads byte globals while candidate header declares a word-sized object", "header_rewrite": "DAT_801b29a4,DAT_801b29a0:u32->u8", "mismatch_positions": str([item[0] for item in mismatches])}
    if "lwv0,0x574(v0)" in target and "lbuv0,0x0(v0)" in candidate and "_DAT_80170574" in text:
        changed = text.replace("volatile unsigned char _DAT_80170574;", "volatile unsigned int _DAT_80170574;")
        return changed, "global-word-width", {"diagnosis": "target global access is lw at the established address; source declaration is byte-sized", "mismatch_positions": str([item[0] for item in mismatches])}
    if (
        re.search(r"lhv[0-3],0x291c\([a-z0-9]+\)", target)
        and re.search(r"lwv[0-3],0x0\([a-z0-9]+\)", candidate)
    ):
        try:
            signed_halfword_difference_estimate = int(row.get("instruction_difference_estimate", "99"))
        except ValueError:
            signed_halfword_difference_estimate = 99
        if "0x292c" not in target and signed_halfword_difference_estimate <= 4:
            return text, "global-signed-halfword", {"diagnosis": "target uses signed halfword global comparison; copied header declaration requires evidence-backed narrowing", "header_rewrite": "DAT_801d291c:s16", "mismatch_positions": str([item[0] for item in mismatches])}
    if (
        re.search(r"lhv[0-3],0x2928\([a-z0-9]+\)", target)
        and re.search(r"lwv[0-3],0x0\([a-z0-9]+\)", candidate)
    ):
        changed = invert_inner_branch(text)
        if changed is None:
            changed = invert_simple_branch(text)
        if changed and "beq" in target and "bne" in candidate:
            return changed, "global-signed-halfword+branch-polarity-and-delay", {"diagnosis": "compose the independently evidenced DAT_801d2928 width correction with the remaining branch-polarity/body-order correction", "header_rewrite": "DAT_801d2928:s16", "mismatch_positions": str([item[0] for item in mismatches])}
        return text, "global-signed-halfword", {"diagnosis": "two cross-module siblings read the established DAT_801d2928 global with lh while the source declaration emits lw", "header_rewrite": "DAT_801d2928:s16", "mismatch_positions": str([item[0] for item in mismatches])}
    return None


def rewrite_headers(directory: Path, rewrite: str) -> None:
    if not rewrite:
        return
    for header in list(directory.glob("*.h")) + list(directory.glob("*.c")):
        text = header.read_text(encoding="utf-8", errors="ignore")
        if rewrite == "DAT_8015e24e:u32->s16":
            text = re.sub(r"extern\s+u32\s+DAT_8015e24e\s*;", "extern short DAT_8015e24e;", text)
        elif rewrite == "DAT_801b29a4,DAT_801b29a0:u32->u8":
            text = re.sub(r"extern\s+u32\s+(DAT_801b29a4|DAT_801b29a0)\s*;", r"extern u8 \1;", text)
        elif rewrite == "DAT_801d291c:s16":
            text = re.sub(r"extern\s+u32\s+DAT_801d291c\s*;", "extern short DAT_801d291c;", text)
        elif rewrite == "DAT_801d2928:s16":
            text = re.sub(r"extern\s+u32\s+DAT_801d2928\s*;", "extern short DAT_801d2928;", text)
        header.write_text(text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=ROOT / "analysis/reconstruction_pipeline/compiler_codegen_diagnosis_pilot_001")
    parser.add_argument("--generated-root", type=Path, default=ROOT / "reconstruction/manual_candidates/compiler_codegen_diagnosis_pilot_001")
    parser.add_argument("--max-candidates", type=int, default=25)
    parser.add_argument("--max-mismatch", type=int, default=15)
    parser.add_argument("--exclude-manifest", action="append", type=Path, default=[])
    parser.add_argument("--batch-name", default="compiler_codegen_diagnosis_pilot_001")
    args = parser.parse_args()
    output = args.output_dir.resolve()
    generated = args.generated_root.resolve()
    output.mkdir(parents=True, exist_ok=True)
    generated.mkdir(parents=True, exist_ok=True)
    validated_patterns = load_validated_patterns()
    verified = {row.get("function_key", "") for row in read_csv(LEDGER)}
    excluded = set(verified)
    for experiment in ("001", "002"):
        path = ROOT / f"analysis/reconstruction_pipeline/compiler_variant_experiment_{experiment}/selected_functions.csv"
        if path.is_file():
            excluded.update(row.get("function_key", "") for row in read_csv(path))
    for manifest_path in args.exclude_manifest:
        if manifest_path.is_file():
            for row in read_csv(manifest_path):
                excluded.add(base_identity(row.get("function_key", "")))
                excluded.add(base_identity(row.get("base_function_key", "")))
    rankings = read_csv(RANKINGS)
    candidates = []
    seen = set()
    for row in rankings:
        key = row.get("function_key", "")
        source = ROOT / row.get("source_path", "")
        if key in excluded or key in seen or not source.is_file():
            continue
        if row.get("category") not in {"branch-delay-scheduling", "call-delay-slot", "general-codegen"}:
            continue
        try:
            if not 0 <= int(row.get("raw_mismatch_count", "-1")) <= args.max_mismatch:
                continue
        except ValueError:
            continue
        text = source.read_text(encoding="utf-8", errors="ignore")
        transformed = source_transform(row, text)
        if transformed is None:
            continue
        if transformed[1] not in validated_patterns:
            continue
        candidates.append((row, source, transformed))
        seen.add(key)
        if len(candidates) >= max(1, min(args.max_candidates, 25)):
            break
    manifest = []
    for row, source, (text, recipe, evidence) in candidates:
        key = row["function_key"]
        directory = generated / key.replace(":", "__")
        directory.mkdir(parents=True, exist_ok=True)
        template = directory / "_template.c"
        rewritten = copy_include_graph(source, template)
        # Reapply the transformation to the include-rewritten source text.
        transformed = source_transform(row, rewritten)
        if transformed is None:
            continue
        text, recipe, evidence = transformed
        if recipe not in validated_patterns:
            continue
        destination = directory / "v00_diagnosed.c"
        destination.write_text("/* Diagnosis-driven pilot; original source preserved. */\n" + text, encoding="utf-8")
        rewrite_headers(directory, evidence.get("header_rewrite", ""))
        manifest.append({
            "function_key": f"{key}:variant:v00_diagnosed",
            "base_function_key": key,
            "module": row["module"],
            "address": row["address"],
            "source": "main" if row["module"] == "MAIN" else "overlay",
            "matrix_source_path": destination.relative_to(ROOT).as_posix(),
            "matrix_source_type": f"diagnosis-driven:{recipe}",
            "source_provenance": "Assembly-guided manual reconstruction; diagnosis-driven C transformation; original source preserved",
            "variant_recipe": recipe,
            "baseline_raw_mismatch_count": row.get("raw_mismatch_count", ""),
            "target_instruction_count": row.get("target_instruction_count", ""),
            "diagnosis": evidence.get("diagnosis", ""),
            "mismatch_positions": evidence.get("mismatch_positions", ""),
            "header_rewrite": evidence.get("header_rewrite", ""),
            "validated_pattern": recipe,
        })
    write_csv(output / "pilot_manifest.csv", manifest)
    write_csv(output / "candidate_inventory.csv", manifest)
    write_csv(output / "historical_queue.csv", manifest)
    controls = []
    ledger_rows = read_csv(LEDGER)
    for identity, role in (("main:MAIN:80104ccc", "positive-control"), ("overlay:STAGE05:801dfb9c", "positive-control")):
        match = next((row for row in ledger_rows if row.get("function_key") == identity), None)
        if not match:
            continue
        source = next((ROOT / item for item in match.get("source_paths", "").split(";") if (ROOT / item).is_file()), None)
        if source:
            controls.append({"function_key": identity, "module": match["module"], "address": match["address"], "source": "main" if match["module"] == "MAIN" else "overlay", "matrix_source_path": source.relative_to(ROOT).as_posix(), "control_role": role})
    for identity, module, address, source_path in (("main:MAIN:80104a40", "MAIN", "0x80104a40", "reconstruction/campaign_candidates/top100_wave_001/main__MAIN__80104a40.c"), ("overlay:STAGE08:801da2ec", "STAGE08", "0x801da2ec", "reconstruction/manual_candidates/easy_campaign_single_801da2ec_001/overlay__STAGE08__801da2ec.c")):
        if (ROOT / source_path).is_file():
            controls.append({"function_key": identity, "module": module, "address": address, "source": "main" if module == "MAIN" else "overlay", "matrix_source_path": source_path, "control_role": "known-nonmatching-control"})
    write_csv(output / "controls.csv", controls)
    # Modern compile/object checks use the existing harness and retain raw
    # comparison diagnostics; historical execution is intentionally separate.
    profile = load_profile("modern-gcc-12.4.0")
    compiler = str(profile.get("compiler", "mipsel-linux-gnu-gcc"))
    flags = [str(flag) for flag in profile.get("flags", [])]
    modern = []
    raw_manifest = read_manifest(ROOT / "reconstruction/build/psx_raw_manifest.local.json")
    for row in manifest + controls:
        result = compile_one(row, generated if row in manifest else ROOT, compiler, flags, output / "build" / "modern-gcc-12.4.0", "modern-gcc-12.4.0", profile, reuse=True)
        result = compare_one(result, row)
        object_path = ROOT / str(result.get("object_path", ""))
        if result.get("object_returncode") == 0 and object_path.is_file():
            raw = compare_object(raw_manifest, row["module"], row["address"], int(result.get("target_instruction_count", 0)), object_path, True)
            result.update({"raw_match_status": raw.get("status", ""), "raw_mismatch_count": raw.get("mismatch_count", ""), "raw_unresolved_relocation_count": raw.get("unresolved_relocation_count", ""), "candidate_sha256": raw.get("candidate_sha256", ""), "target_sha256": raw.get("target_sha256", ""), "elf_func_size": readelf_func_size(object_path) or "", "boundary_qualified": str((readelf_func_size(object_path) or 0) == int(result.get("target_instruction_count", 0)) * 4).lower()})
        modern.append(result)
    write_csv(output / "modern_results.csv", modern)
    compatible = sum(1 for row in modern if row.get("compile_returncode") == 0 and row.get("object_returncode") == 0)
    summary = {"batch_name": args.batch_name, "selected_candidates": len(manifest), "controls": len(controls), "modern_compile_ready": compatible, "modern_rows": len(modern), "validated_patterns": sorted({row["variant_recipe"] for row in manifest}), "historical_execution": "pending-external", "strict_policy": "independent boundary, strict raw bytes, SHA-256 equality, and fully resolved relocations remain mandatory"}
    (output / "pilot_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0 if compatible == len(modern) else 1


if __name__ == "__main__":
    raise SystemExit(main())
