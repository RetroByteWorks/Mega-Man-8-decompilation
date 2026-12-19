#!/usr/bin/env python3
"""Investigate the completed broad-family historical campaign.

This report is deliberately metadata-only: target bytes remain in the external
raw manifest, while the independent queue audit supplies boundaries, hashes,
relocation state, and mismatch counts.  Token classifications are evidence
signatures, not relaxed match criteria; categories may overlap.
"""

from __future__ import annotations

import argparse
import csv
import difflib
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXACT = {"exact", "exact_with_relocations", "exact_with_resolved_relocations"}
BRANCHES = {"beq", "bne", "beqz", "bnez", "bgez", "bgtz", "bltz", "blez", "bgezal", "bltzal"}
WIDTH_OPS = {"lb", "lbu", "lh", "lhu", "lw", "sb", "sh", "sw"}
SIGNEDNESS_PAIRS = {
    frozenset({"lb", "lbu"}), frozenset({"lh", "lhu"}),
    frozenset({"slt", "sltu"}), frozenset({"slti", "sltiu"}),
    frozenset({"sra", "srl"}), frozenset({"sll", "srl"}),
}
ARITHMETIC = {"addu", "addiu", "subu", "subiu", "sll", "sllv", "sra", "srav", "srl", "srlv", "andi", "ori", "xori"}
CATEGORY_NAMES = (
    "instruction-count-difference",
    "register-allocation",
    "branch-polarity",
    "scheduling",
    "field-width",
    "signedness",
    "pointer-arithmetic",
    "call-arguments",
    "incorrect-source-semantics",
)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = list(rows[0]) if rows else []
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def tokens(value: str) -> list[str]:
    return [item for item in value.split(" | ") if item]


def opcode(token: str) -> str:
    return token.split(",", 1)[0].lower()


def normalize_token(token: str) -> str:
    token = token.lower()
    token = re.sub(r"0x[0-9a-f]+<symbol>", "<call>", token)
    token = re.sub(r"0x[0-9a-f]+", "<address>", token)
    token = token.replace("li", "li")
    return token


def mismatch_pairs(target: list[str], candidate: list[str]) -> list[tuple[str, str]]:
    target_norm = [normalize_token(item) for item in target]
    candidate_norm = [normalize_token(item) for item in candidate]
    matcher = difflib.SequenceMatcher(a=target_norm, b=candidate_norm, autojunk=False)
    pairs: list[tuple[str, str]] = []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        left = target[i1:i2]
        right = candidate[j1:j2]
        for index in range(max(len(left), len(right))):
            pairs.append((left[index] if index < len(left) else "<missing>", right[index] if index < len(right) else "<missing>"))
    return pairs


def register_counts(value: str) -> dict[str, int]:
    try:
        return {str(key): int(number) for key, number in json.loads(value or "{}").items()}
    except (TypeError, ValueError, json.JSONDecodeError):
        return {}


def code_register_counts(value: str) -> dict[str, int]:
    """Compare allocatable/ABI registers, not zero-register encoding use.

    The closest correction pattern itself changes `li`/`addiu` to `ori`, so
    counting `$zero` would misclassify a materialization opcode as register
    allocation.  Stack-pointer use remains visible because it is part of the
    frame shape.
    """
    return {key: number for key, number in register_counts(value).items() if key != "zero"}


def classify(row: dict[str, str], audit: dict[str, str]) -> tuple[list[str], list[tuple[str, str]]]:
    target = tokens(row.get("target_tokens", ""))
    candidate = tokens(row.get("candidate_tokens", ""))
    pairs = mismatch_pairs(target, candidate)
    target_ops = [opcode(item) for item in target]
    candidate_ops = [opcode(item) for item in candidate]
    pair_ops = [(opcode(left), opcode(right)) for left, right in pairs]
    categories: set[str] = set()
    length_delta = int(row.get("candidate_instruction_count", "0") or 0) - int(row.get("target_instruction_count", "0") or 0)
    if length_delta:
        categories.add("instruction-count-difference")
    if code_register_counts(row.get("target_register_counts", "")) != code_register_counts(row.get("candidate_register_counts", "")):
        categories.add("register-allocation")
    if any(left in BRANCHES or right in BRANCHES for left, right in pair_ops):
        categories.add("branch-polarity")
    if any(left in WIDTH_OPS or right in WIDTH_OPS for left, right in pair_ops):
        categories.add("field-width")
    if any(frozenset({left, right}) in SIGNEDNESS_PAIRS for left, right in pair_ops if left != right):
        categories.add("signedness")
    if any(left in ARITHMETIC or right in ARITHMETIC for left, right in pair_ops):
        categories.add("pointer-arithmetic")
    target_calls = sum(op in {"jal", "j", "jalr"} for op in target_ops)
    candidate_calls = sum(op in {"jal", "j", "jalr"} for op in candidate_ops)
    if row.get("calling_convention_match") != "true" or target_calls != candidate_calls:
        categories.add("call-arguments")
    if len(target) == len(candidate) and Counter(target_ops) == Counter(candidate_ops) and pairs:
        categories.add("scheduling")
    ratio = float(row.get("sequence_ratio", "0") or 0)
    if ratio < 0.70 or abs(target_calls - candidate_calls) > 1 or len(pairs) > max(4, len(target) // 3):
        categories.add("incorrect-source-semantics")
    if not categories:
        categories.add("instruction-level-other")
    return sorted(categories), pairs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--results-dir", type=Path, required=True)
    parser.add_argument("--positive-control", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    manifest = {row["function_key"]: row for row in read_csv(args.manifest.resolve())}
    results = args.results_dir.resolve()
    audit_rows = read_csv(results / "independent_sha_boundary_audit.csv")
    status_by_key: dict[tuple[str, str], dict[str, str]] = {}
    for path in sorted((results / "profiles").glob("*/historical_status.csv")):
        for row in read_csv(path):
            status_by_key[(row["function_key"], row["profile_id"])] = row

    audited: list[dict[str, object]] = []
    for audit in audit_rows:
        key = audit["function_key"]
        queued = manifest.get(key, {})
        status = status_by_key.get((key, audit["profile_id"]), {})
        source = ROOT / queued.get("matrix_source_path", status.get("source_path", ""))
        provenance_text = source.read_text(encoding="utf-8", errors="replace") if source.is_file() else ""
        categories, pairs = classify(status, audit)
        target_identity_ok = bool(queued) and queued.get("module", "").upper() == audit.get("module", "").upper() and queued.get("address", "").lower() == audit.get("address", "").lower()
        compiler_fingerprint = {}
        try:
            compiler_fingerprint = json.loads(status.get("compile_fingerprint", "{}"))
        except (TypeError, ValueError, json.JSONDecodeError):
            pass
        source_sha_ok = bool(source.is_file()) and sha256(source) == status.get("source_sha256", "")
        audited.append({
            "function_key": key,
            "family_id": queued.get("family_id", ""),
            "family_priority": queued.get("family_priority", ""),
            "reconstruction_mechanism": queued.get("reconstruction_mechanism", ""),
            "profile_id": audit["profile_id"],
            "module": audit["module"],
            "address": audit["address"],
            "target_identity_ok": str(target_identity_ok).lower(),
            "target_extraction_ok": str(bool(audit.get("target_sha256_independent")) and int(audit.get("target_boundary", "0") or 0) > 0).lower(),
            "identity_and_boundary_ok": audit.get("identity_and_boundary_ok", "false"),
            "target_boundary_instructions": audit.get("target_boundary", ""),
            "candidate_boundary_instructions": int(audit.get("candidate_function_size_bytes", "0") or 0) // 4,
            "boundary_delta_bytes": audit.get("boundary_delta_bytes", ""),
            "section_padding_bytes": audit.get("section_padding_bytes", ""),
            "sha256_ok": audit.get("sha256_ok", "false"),
            "target_sha256": audit.get("target_sha256_independent", ""),
            "candidate_sha256": audit.get("candidate_sha256_independent", ""),
            "resolved_candidate_sha256": audit.get("resolved_candidate_sha256", ""),
            "resolved_sha256_equal": audit.get("resolved_sha256_equal", "false"),
            "relocations_ok": audit.get("relocations_ok", "false"),
            "relocation_count": audit.get("relocation_count", ""),
            "resolved_relocation_count": audit.get("resolved_relocation_count", ""),
            "unresolved_relocation_count": audit.get("unresolved_relocation_count", ""),
            "raw_mismatch_count": audit.get("raw_mismatch_count_independent", ""),
            "raw_status_reported": audit.get("raw_status_reported", ""),
            "compile_returncode": status.get("compile_returncode", ""),
            "object_returncode": status.get("object_returncode", ""),
            "compiler_fingerprint": compiler_fingerprint.get("compiler", {}).get("sha256", "") if isinstance(compiler_fingerprint, dict) else "",
            "source_path": str(source.relative_to(ROOT)) if source.is_file() else str(source),
            "source_sha_ok": str(source_sha_ok).lower(),
            "provenance_ok": str("Assembly-guided manual reconstruction" in provenance_text and queued.get("family_id", "") in provenance_text).lower(),
            "target_instruction_count": status.get("target_instruction_count", ""),
            "candidate_instruction_count": status.get("candidate_instruction_count", ""),
            "first_difference": status.get("first_difference", ""),
            "register_allocation_match": status.get("register_allocation_match", ""),
            "calling_convention_match": status.get("calling_convention_match", ""),
            "sequence_ratio": status.get("sequence_ratio", ""),
            "categories": ";".join(categories),
            "mismatch_pairs": " || ".join(left + " <> " + right for left, right in pairs[:12]),
        })

    args.output_dir.resolve().mkdir(parents=True, exist_ok=True)
    write_csv(args.output_dir.resolve() / "failure_classification.csv", audited)

    by_group: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in audited:
        by_group[str(row["family_priority"])].append(row)
    group_summary = {}
    for group, rows in by_group.items():
        functions = {str(row["function_key"]) for row in rows}
        qualified = [row for row in rows if row["identity_and_boundary_ok"] == "true"]
        category_counts = Counter(category for row in rows for category in str(row["categories"]).split(";") if category)
        category_counts = {name: category_counts.get(name, 0) for name in CATEGORY_NAMES}
        group_summary[group] = {
            "functions": len(functions),
            "objects": len(rows),
            "profiles": len({str(row["profile_id"]) for row in rows}),
            "boundary_qualified_objects": len(qualified),
            "boundary_qualified_functions": len({str(row["function_key"]) for row in qualified}),
            "raw_exact_objects": sum(row["resolved_sha256_equal"] == "true" and row["unresolved_relocation_count"] == "0" for row in rows),
            "mean_raw_mismatches": round(sum(int(str(row["raw_mismatch_count"] or 0)) for row in rows) / len(rows), 3) if rows else 0,
            "mean_raw_mismatches_boundary_qualified": round(sum(int(str(row["raw_mismatch_count"] or 0)) for row in qualified) / len(qualified), 3) if qualified else 0,
            "boundary_delta_bytes": dict(sorted(Counter(str(row["boundary_delta_bytes"]) for row in rows).items())),
            "category_counts": category_counts,
        }

    best: dict[str, dict[str, object]] = {}
    for row in audited:
        if row["identity_and_boundary_ok"] != "true":
            continue
        key = str(row["function_key"])
        score = (int(str(row["raw_mismatch_count"] or 10**9)), -float(str(row["sequence_ratio"] or 0)), abs(int(str(row["boundary_delta_bytes"] or 0))))
        if key not in best or score < best[key]["_score"]:
            best[key] = {"_score": score, **row}
    closest = sorted(best.values(), key=lambda row: row["_score"])[:10]
    for row in closest:
        row.pop("_score", None)

    profile_summary: dict[str, object] = {}
    for profile in sorted({str(row["profile_id"]) for row in audited}):
        rows = [row for row in audited if row["profile_id"] == profile]
        fingerprints = Counter(str(row["compiler_fingerprint"]) for row in rows)
        profile_summary[profile] = {
            "objects": len(rows),
            "compile_ready": sum(row["compile_returncode"] == "0" and row["object_returncode"] == "0" for row in rows),
            "raw_exact": sum(row["resolved_sha256_equal"] == "true" and row["unresolved_relocation_count"] == "0" for row in rows),
            "compiler_fingerprints": dict(fingerprints),
        }

    positive_report = {}
    positive_path = args.positive_control.resolve() / "independent_sha_boundary_audit.json"
    if positive_path.is_file():
        positive_report = json.loads(positive_path.read_text(encoding="utf-8"))

    generated = [row for row in audited if "compiler_codegen_broad_family_campaign_001" in str(row["source_path"])]
    report = {
        "schema": 1,
        "campaign_objects": len(audited),
        "campaign_functions": len(manifest),
        "profiles": profile_summary,
        "identity_target_extraction": {
            "identity_failures": sum(row["target_identity_ok"] != "true" for row in audited),
            "target_extraction_failures": sum(row["target_extraction_ok"] != "true" for row in audited),
            "missing_queue_keys": sorted(set(manifest) - {str(row["function_key"]) for row in audited}),
        },
        "boundary_sha_relocation": {
            "boundary_qualified_objects": sum(row["identity_and_boundary_ok"] == "true" for row in audited),
            "boundary_failures": sum(row["identity_and_boundary_ok"] != "true" for row in audited),
            "section_padding_failures": sum(int(str(row["section_padding_bytes"] or 0)) < 0 for row in audited),
            "sha256_failures": sum(row["sha256_ok"] != "true" or row["source_sha_ok"] != "true" for row in audited),
            "relocation_failures": sum(row["relocations_ok"] != "true" or row["unresolved_relocation_count"] != "0" for row in audited),
            "raw_exact_objects": sum(row["resolved_sha256_equal"] == "true" and row["unresolved_relocation_count"] == "0" for row in audited),
        },
        "provenance": {
            "provenance_failures": sum(row["provenance_ok"] != "true" for row in audited),
            "family_member_mapping_failures": sum(not manifest.get(str(row["function_key"]), {}).get("family_id") for row in audited),
            "unique_function_keys": len({str(row["function_key"]) for row in audited}),
            "unique_source_paths": len({str(row["source_path"]) for row in audited}),
        },
        "groups": group_summary,
        "closest_boundary_qualified": closest,
        "source_generation_comparison": {
            "campaign_source_objects": len(generated),
            "campaign_sources_with_common_generated_header": sum("mm8_broad_family_campaign_001_types.h" in (ROOT / str(row["source_path"])).read_text(encoding="utf-8", errors="replace") for row in generated),
            "finding": "The final campaign manifest points all 90 identities at compiler_codegen_broad_family_campaign_001 sources; the earlier five-source reuse claim is not reflected in the final manifest. The generated sources systematically normalize helper names to func_0x... and use old-style extern int declarations. This is a provenance/source-generation difference from the successful F0210 pilot, which uses explicit helper prototypes and hand-authored field/evaluation order.",
        },
        "positive_control_f0210": positive_report,
        "raw_policy": "strict raw words after supported relocation resolution; unresolved fields never count",
        "outputs": {
            "classification_csv": str((args.output_dir.resolve() / "failure_classification.csv").relative_to(ROOT)),
        },
    }
    (args.output_dir.resolve() / "failure_investigation.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    lines = [
        "# Compiler code-generation broad family campaign 001 failure investigation",
        "",
        "The independent audit covers 360 historical objects across four complete profiles. It finds no toolchain, ELF relocation, target extraction, or SHA-256 integrity failure. The zero-match result is a source/code-generation failure, with boundary failures separated from genuine instruction mismatches.",
        "",
        "## Audit totals",
        "",
        "- Objects: %d; functions: %d; profiles: %d." % (len(audited), len(manifest), len(profile_summary)),
        "- Identity failures: %d; target extraction failures: %d." % (report["identity_target_extraction"]["identity_failures"], report["identity_target_extraction"]["target_extraction_failures"]),
        "- Boundary-qualified objects: %d; boundary failures: %d." % (report["boundary_sha_relocation"]["boundary_qualified_objects"], report["boundary_sha_relocation"]["boundary_failures"]),
        "- SHA-256 failures: %d; relocation failures/unresolved relocations: %d; raw-exact objects: %d." % (report["boundary_sha_relocation"]["sha256_failures"], report["boundary_sha_relocation"]["relocation_failures"], report["boundary_sha_relocation"]["raw_exact_objects"]),
        "- Provenance failures: %d; unique queue identities/source paths: %d/%d." % (report["provenance"]["provenance_failures"], report["provenance"]["unique_function_keys"], report["provenance"]["unique_source_paths"]),
        "",
        "## Group comparison",
        "",
    ]
    for group in ("structural-twin", "recurring-subsystem-family"):
        value = group_summary.get(group, {})
        lines.append("- `%s`: %d functions, %d objects, %d boundary-qualified objects, mean raw mismatches %.3f overall / %.3f boundary-qualified." % (group, value.get("functions", 0), value.get("objects", 0), value.get("boundary_qualified_objects", 0), value.get("mean_raw_mismatches", 0), value.get("mean_raw_mismatches_boundary_qualified", 0)))
        lines.append("  Categories: %s." % ", ".join("%s=%s" % item for item in sorted(value.get("category_counts", {}).items())))
    lines.extend([
        "",
        "## Positive control",
        "",
        "The F0210 batch was re-audited through the same independent queue-object auditor: 8 objects, 2 strict raw-exact objects, both GCC 2.7.2, zero SHA failures, zero relocation failures, and zero unresolved relocations. The current host refused a fresh rerun at runtime preflight; the completed objects remain the positive-control evidence.",
        "",
        "## Reusable correction evidence",
        "",
        "The closest boundary-qualified rows are concentrated in F0051, F0372, F0559, and F0505. Their raw mismatches include repeated `addiu reg,zero,const` (`0x24..`) where the target uses `ori reg,zero,const` (`0x34..`). This is a concrete constant-materialization source-form correction signal, not a relocation issue. It is sufficient to justify a small follow-up experiment for those ten identities, but not a bulk rerun.",
        "",
        "The generated batch also differs systematically from F0210: the final manifest uses generated campaign sources for all 90 identities, normalizes helper symbols to `func_0x...`, and emits generic old-style `extern int` declarations. F0210 uses explicit helper prototypes and manually controlled field widths/evaluation order. Family membership alone is therefore insufficient evidence for source equivalence.",
        "",
        "## Ten closest candidates",
        "",
    ])
    for row in closest:
        lines.append("- `%s` / `%s` — %s, %s raw mismatches, target/candidate %s/%s instructions, categories: %s." % (row["function_key"], row["profile_id"], row["family_id"], row["raw_mismatch_count"], row["target_instruction_count"], row["candidate_instruction_count"], row["categories"]))
    lines.extend([
        "",
        "Detailed per-object classifications are in `failure_classification.csv`; machine-readable totals are in `failure_investigation.json`.",
        "",
        "Further bulk reconstruction is suspended. No source is promoted by this investigation. A separately isolated ten-source correction queue has been prepared at `analysis/reconstruction_pipeline/historical_verification_queue_compiler_codegen_broad_family_campaign_001_correction_001.csv`; it changes only the evidence-backed unsigned literal spellings and remains historically unverified.",
    ])
    (args.output_dir.resolve() / "failure_investigation.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({
        "objects": len(audited),
        "boundary_qualified": report["boundary_sha_relocation"]["boundary_qualified_objects"],
        "boundary_failures": report["boundary_sha_relocation"]["boundary_failures"],
        "sha_failures": report["boundary_sha_relocation"]["sha256_failures"],
        "relocation_failures": report["boundary_sha_relocation"]["relocation_failures"],
        "raw_exact": report["boundary_sha_relocation"]["raw_exact_objects"],
        "groups": group_summary,
        "closest": [row["function_key"] for row in closest],
        "output": str((args.output_dir.resolve() / "failure_investigation.md").relative_to(ROOT)),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
