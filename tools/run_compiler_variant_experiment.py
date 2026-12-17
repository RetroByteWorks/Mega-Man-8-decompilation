#!/usr/bin/env python3
"""Generate, compile, compare, and rank bounded semantics-preserving C variants.

The runner never edits an original candidate. It selects only existing
historical GCC 2.7.2 artifacts with an independent ELF FUNC boundary and one
to five strict raw differences, then writes variants into an isolated
experiment directory. Historical compilation uses the normal pinned profile,
MASPSX, the strict raw matcher, explicit relocation resolution, and the same
per-function cache fingerprints as the regular pipeline.
"""

from __future__ import annotations

import argparse
import csv
import concurrent.futures
import difflib
import hashlib
import json
import re
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIPELINE = ROOT / "tools" / "reconstruct_pipeline.py"
OUT = ROOT / "analysis" / "reconstruction_pipeline" / "compiler_variant_experiment_001"
GEN = ROOT / "reconstruction" / "manual_candidates" / "compiler_variant_experiment_001"
RAW_MANIFEST = ROOT / "reconstruction" / "build" / "psx_raw_manifest.local.json"
LEDGER = ROOT / "analysis" / "reconstruction_pipeline" / "ledger" / "historical_verified_functions.csv"

sys.path.insert(0, str(ROOT / "tools"))
from reconstruct_pipeline import compile_one, compare_one, load_profile  # noqa: E402
from psx_raw import compare_object  # noqa: E402


def read_csv(path: Path) -> list[dict[str, str]]:
    try:
        with path.open(newline="", encoding="utf-8-sig") as stream:
            return list(csv.DictReader(stream))
    except OSError:
        return []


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


def token_list(value: str) -> list[str]:
    return [item for item in (value or "").split(" | ") if item]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def source_path(row: dict[str, str]) -> Path:
    value = row.get("source_path", "")
    return (ROOT / value).resolve() if value else Path()


def readelf_func_size(object_path: Path) -> int | None:
    if not object_path.is_file():
        return None
    result = subprocess.run(["readelf", "-Ws", str(object_path)], cwd=ROOT,
                            text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for line in result.stdout.splitlines():
        fields = line.split()
        if len(fields) >= 8 and fields[3] == "FUNC" and fields[6] == "1":
            try:
                return int(fields[2], 10)
            except ValueError:
                continue
    return None


def status_paths() -> list[Path]:
    listing = subprocess.run(["rg", "--files", "analysis/reconstruction_pipeline"], cwd=ROOT,
                            check=True, capture_output=True, text=True).stdout.splitlines()
    return [ROOT / name for name in listing if name.endswith("status.csv") and
            ("historical_status.csv" in name or "historical_272_status.csv" in name)]


def load_candidates(excluded: set[str] | None = None) -> list[dict[str, str]]:
    excluded = excluded or set()
    verified = {row.get("function_key") for row in read_csv(LEDGER)}
    by_key: dict[str, list[dict[str, str]]] = {}
    for path in status_paths():
        for row in read_csv(path):
            if not row.get("function_key") or row.get("function_key") in verified:
                continue
            if row.get("function_key") in excluded:
                continue
            if not row.get("profile_id", "").startswith("gcc-2.7.2") and "historical_272" not in path.name:
                continue
            if row.get("raw_match_status") != "nonmatching":
                continue
            try:
                mismatches = int(row.get("raw_mismatch_count") or -1)
                target_count = int(row.get("target_instruction_count") or 0)
                candidate_count = int(row.get("candidate_instruction_count") or 0)
            except ValueError:
                continue
            if not 1 <= mismatches <= 5 or not target_count or candidate_count != target_count:
                continue
            object_path = ROOT / row.get("object_path", "")
            if not object_path.is_file():
                continue
            # ELF FUNC size is authoritative for this selection. Equal
            # instruction count alone is insufficient evidence.
            if readelf_func_size(object_path) != target_count * 4:
                continue
            source = source_path(row)
            if not source.is_file():
                continue
            row["_report_path"] = str(object_path)
            row["_source_sha256"] = sha256(source)
            by_key.setdefault(row["function_key"], []).append(row)
    selected = []
    for key, rows in by_key.items():
        rows.sort(key=lambda row: (int(row.get("raw_mismatch_count") or 999),
                                   -float(row.get("sequence_ratio") or 0), row.get("source_path", "")))
        row = dict(rows[0])
        target = token_list(row.get("target_tokens", ""))
        if any(target[i].startswith(("beq", "bne", "bltz", "bgez", "bgtz", "blez")) and
               i + 1 < len(target) and not target[i + 1].startswith("nop")
               for i in range(len(target))):
            row["evidence_pattern"] = "branch-delay"
        elif any(target[i].startswith("jal") and i + 1 < len(target) and
                 target[i + 1].startswith(("sb", "sh", "sw")) for i in range(len(target))):
            row["evidence_pattern"] = "call-delay"
        else:
            row["evidence_pattern"] = "near-match"
        selected.append(row)
    selected.sort(key=lambda row: (int(row.get("raw_mismatch_count") or 999),
                                   0 if row.get("evidence_pattern") in {"branch-delay", "call-delay"} else 1,
                                   -float(row.get("sequence_ratio") or 0), row["function_key"]))
    return selected


def copy_include_graph(source: Path, destination: Path) -> str:
    """Copy quoted headers beside a generated source and rewrite includes."""
    include_pattern = re.compile(r'^(\s*#\s*include\s+")([^"]+)(".*)$')
    pending = [(source.resolve(), destination.resolve())]
    copied: set[Path] = set()
    destinations: dict[Path, Path] = {source.resolve(): destination.resolve()}
    root_text = ""
    while pending:
        current, target = pending.pop()
        if current in copied:
            continue
        copied.add(current)
        text = current.read_text(encoding="utf-8", errors="ignore")
        lines = []
        for line in text.splitlines(keepends=True):
            match = include_pattern.match(line)
            if not match:
                lines.append(line)
                continue
            dependency = (current.parent / match.group(2)).resolve()
            if not dependency.is_file():
                lines.append(line)
                continue
            dep_target = destinations.get(dependency)
            if dep_target is None:
                dep_target = destination.parent / (dependency.parent.name + "__" + dependency.name)
                destinations[dependency] = dep_target
                pending.append((dependency, dep_target))
            newline = "\n" if line.endswith("\n") else ""
            lines.append(f'{match.group(1)}{dep_target.name}{match.group(3).rstrip(chr(10))}{newline}')
        target.parent.mkdir(parents=True, exist_ok=True)
        rewritten_text = "".join(lines)
        target.write_text(rewritten_text, encoding="utf-8")
        if current == source.resolve():
            root_text = rewritten_text
    return root_text


def transformations(text: str, include_baseline_copy: bool = False) -> list[tuple[str, str]]:
    """Return conservative, independently applied source transformations."""
    variants: list[tuple[str, str]] = []
    if include_baseline_copy:
        variants.append(("baseline-copy", text))
    # Parenthesizing an existing expression is semantics-preserving and can
    # alter old front-end tree shape without changing evaluation order.
    for match in re.finditer(r"(?m)^(\s*[^/\n;{}]+?=\s*)([^;\n]+)(;\s*)$", text):
        rhs = match.group(2).strip()
        if any(op in rhs for op in (" + ", " - ", " & ", " | ", " << ", " >> ")) and not rhs.startswith("("):
            replacement = text[:match.start(2)] + "(" + rhs + ")" + text[match.end(2):]
            variants.append(("parenthesize-rhs", replacement))
            break
    # `x = x + C` and `x = x - C` have the same scalar semantics as the
    # compound form when x is a non-volatile lvalue. Restrict to a simple
    # identifier or field expression and do not touch pointer arithmetic.
    compound = re.compile(r"(?m)^(\s*)([A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)?)\s*=\s*\2\s*([+-])\s*([0-9]+)\s*;\s*$")
    match = compound.search(text)
    if match and "volatile" not in text:
        replacement = text[:match.start()] + f"{match.group(1)}{match.group(2)} {match.group(3)}= {match.group(4)};" + text[match.end():]
        variants.append(("compound-assignment", replacement))
    # Explicitly suffix small positive literals only when the source already
    # uses an unsigned repository type. This avoids broad signedness changes.
    if re.search(r"\b(?:u8|u16|u32|uint|undefined[124])\b", text):
        match = re.search(r"(?m)^(\s*(?:u8|u16|u32|uint|undefined[124])\s+[A-Za-z_][A-Za-z0-9_]*\s*=\s*)([0-9]+)(;\s*)$", text)
        if match and int(match.group(2)) <= 32767:
            replacement = text[:match.start(2)] + match.group(2) + "U" + text[match.end(2):]
            variants.append(("small-literal-unsigned", replacement))
    # Swap a simple if/else block and negate its scalar condition. This keeps
    # condition evaluation count/order and branch semantics unchanged while
    # exposing the opposite branch polarity to the historical optimizer.
    block = re.compile(r"if\s*\(([^()]+)\)\s*\{([^{}]*)\}\s*else\s*\{([^{}]*)\}", re.S)
    match = block.search(text)
    if match and "volatile" not in text:
        condition = match.group(1).strip()
        swapped = f"if (!({condition})) {{{match.group(3)}}} else {{{match.group(2)}}}"
        variants.append(("swap-if-branches", text[:match.start()] + swapped + text[match.end():]))
    # Preserve a call's argument value in a temporary only for a single plain
    # scalar argument. It is safe for this experiment because no call or
    # comma expression is rewritten, and it can change old register lifetime.
    call = re.search(r"(?m)^([ \t]*)([A-Za-z_][A-Za-z0-9_]*)\(([^(),]+)\);", text)
    if call and "volatile" not in text and re.search(r"\b(?:int|u32|uint)\s+[A-Za-z_]", text):
        expression = call.group(3).strip()
        if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*|[0-9]+", expression):
            prefix = call.group(1)
            temp_name = "mm8_codegen_temp"
            declaration = f"    int {temp_name};\n"
            body = f"{prefix}{temp_name} = {expression};\n{prefix}{call.group(2)}({temp_name});"
            variant = text[:call.start()] + body + text[call.end():]
            variant = re.sub(r"(\{\s*\n)", r"\1" + declaration, variant, count=1)
            variants.append(("single-argument-temporary", variant))
    # Deduplicate by exact source content; the caller adds up to the requested
    # variant limit after this semantics-preserving filter.
    unique = []
    seen = set()
    for name, variant in variants:
        digest = hashlib.sha256(variant.encode()).hexdigest()
        if digest not in seen:
            seen.add(digest)
            unique.append((name, variant))
    return unique


def materialize_variants(selected: list[dict[str, str]], limit: int, include_baseline_copy: bool = False) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    GEN.mkdir(parents=True, exist_ok=True)
    manifest = []
    rejected = []
    seen_source_hashes: set[str] = set()
    for row in selected:
        source = source_path(row)
        base_key = row["function_key"]
        rewritten_source = copy_include_graph(source, GEN / base_key.replace(":", "__") / "_template.c")
        variants = transformations(rewritten_source, include_baseline_copy=include_baseline_copy)[:limit]
        for index, (recipe, text) in enumerate(variants):
            digest = hashlib.sha256(text.encode()).hexdigest()
            if digest in seen_source_hashes:
                rejected.append({"function_key": base_key, "recipe": recipe, "reason": "duplicate-source-fingerprint"})
                continue
            seen_source_hashes.add(digest)
            variant_id = f"v{index:02d}_{recipe.replace('-', '_')}"
            directory = GEN / base_key.replace(":", "__")
            destination = directory / f"{variant_id}.c"
            # Apply the transformed source after copying the include graph;
            # use rewritten quoted includes so historical staging remains
            # isolated from the original source directory.
            destination.write_text(text, encoding="utf-8")
            relative = destination.relative_to(ROOT).as_posix()
            variant_key = f"{base_key}:variant:{variant_id}"
            manifest.append({
                "function_key": variant_key,
                "base_function_key": base_key,
                "module": row["module"],
                "address": row["address"],
            "source": "main" if row["module"] == "MAIN" else "overlay",
                "matrix_source_path": relative,
                "matrix_source_type": f"automated-codegen-variant:{recipe}",
                "family_id": row.get("family_id", ""),
                "source_provenance": "Automated semantics-preserving compiler variant; original source preserved",
                "selection_basis": f"boundary-qualified GCC 2.7.2 near match; baseline raw mismatches={row.get('raw_mismatch_count')}; recipe={recipe}",
                "variant_id": variant_id,
                "variant_recipe": recipe,
                "variant_sha256": digest,
                "baseline_raw_mismatch_count": row.get("raw_mismatch_count", ""),
                "modern_canonical_status": "pending",
                "modern_raw_status": "pending",
                "historical_status": "pending",
            })
    return manifest, rejected


def regression_controls() -> list[dict[str, str]]:
    """Return preserved exact anchors as separate, non-candidate controls."""
    wanted = {"main:MAIN:80104ccc", "overlay:STAGE05:801dfb9c"}
    controls = []
    for row in read_csv(LEDGER):
        if row.get("function_key") not in wanted:
            continue
        source_values = [item for item in row.get("source_paths", "").split(";") if item]
        source = next((ROOT / item for item in source_values if (ROOT / item).is_file()), None)
        if source is None:
            continue
        key = row["function_key"]
        controls.append({
            "function_key": key + ":control:baseline",
            "base_function_key": key,
            "module": row["module"],
            "address": row["address"],
            "source": "main" if row["module"] == "MAIN" else "overlay",
            "matrix_source_path": source.relative_to(ROOT).as_posix(),
            "matrix_source_type": "verified-regression-control",
            "family_id": "",
            "source_provenance": "Preserved historically verified implementation; regression control only",
            "selection_basis": "415-function verified ledger positive control",
            "variant_id": "control_baseline",
            "variant_recipe": "regression-control",
            "variant_sha256": sha256(source),
            "baseline_raw_mismatch_count": "0",
            "variant_role": "regression-control",
            "modern_canonical_status": "pending",
            "modern_raw_status": "pending",
            "historical_status": "pending",
        })
    return controls


def run_variants(manifest: list[dict[str, str]], args: argparse.Namespace, profile_id: str) -> list[dict[str, object]]:
    profile = load_profile(profile_id)
    compiler = str(profile.get("compiler_path", profile.get("compiler", "mipsel-linux-gnu-gcc")))
    compiler_env = profile.get("compiler_env")
    if compiler_env:
        compiler = __import__("os").environ.get(str(compiler_env), compiler)
    flags = [str(flag) for flag in profile.get("flags", [])]
    build = OUT / "build" / profile_id
    raw_root = OUT / "raw"
    results = []
    raw_manifest = json.loads(RAW_MANIFEST.read_text(encoding="utf-8"))
    def run_one(row: dict[str, str]) -> dict[str, object]:
        result = compile_one(row, GEN, compiler, flags, build, profile_id, profile, args.reuse)
        result = compare_one(result, row)
        if result.get("object_returncode") == 0 and result.get("compile_returncode") == 0:
            raw = compare_object(raw_manifest, row["module"], row["address"], int(result.get("target_instruction_count", 0)), ROOT / str(result["object_path"]), True)
            raw_path = raw_root / profile_id / (row["function_key"].replace(":", "__") + ".json")
            raw_path.parent.mkdir(parents=True, exist_ok=True)
            raw_path.write_text(json.dumps(raw, indent=2, sort_keys=True) + "\n", encoding="utf-8")
            result.update({"raw_match_status": raw.get("status", "blocked"), "raw_mismatch_count": raw.get("mismatch_count", ""), "raw_relocation_count": raw.get("relocation_count", 0), "raw_unresolved_relocation_count": raw.get("unresolved_relocation_count", 0), "target_sha256": raw.get("target_sha256", ""), "candidate_sha256": raw.get("candidate_sha256", ""), "raw_details_path": str(raw_path.relative_to(ROOT))})
        result["variant_id"] = row["variant_id"]
        result["base_function_key"] = row["base_function_key"]
        result["variant_recipe"] = row["variant_recipe"]
        result["variant_role"] = row.get("variant_role", "candidate-variant")
        result["baseline_raw_mismatch_count"] = row["baseline_raw_mismatch_count"]
        try:
            result["boundary_func_size"] = readelf_func_size(ROOT / str(result.get("object_path", ""))) or ""
            result["boundary_qualified"] = str(int(result["boundary_func_size"]) == int(result.get("target_instruction_count", 0)) * 4).lower()
        except (ValueError, TypeError):
            result["boundary_func_size"] = ""
            result["boundary_qualified"] = "false"
        return result
    if args.workers > 1 and len(manifest) > 1:
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as executor:
            results = list(executor.map(run_one, manifest))
    else:
        results = [run_one(row) for row in manifest]
    return results


def main() -> int:
    global OUT, GEN
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", default="gcc-2.7.2-psx-o2-g0")
    parser.add_argument("--comparison-profile", action="append", default=[], help="additional historical profile; may be repeated")
    parser.add_argument("--max-functions", type=int, default=20)
    parser.add_argument("--max-variants", type=int, default=16)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--reuse", action="store_true")
    parser.add_argument("--include-baseline-copies", action="store_true", help="stage no-op per-function baseline copies as diagnostics")
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument("--output-dir", type=Path, default=OUT)
    parser.add_argument("--generated-root", type=Path, default=GEN)
    parser.add_argument("--exclude-results-dir", type=Path, help="prior automated experiment directory whose base identities must be skipped")
    args = parser.parse_args()
    OUT = args.output_dir.resolve()
    GEN = args.generated_root.resolve()
    args.max_functions = max(1, min(args.max_functions, 100))
    args.max_variants = max(1, min(args.max_variants, 16))
    audit = subprocess.run([sys.executable, str(ROOT / "tools" / "audit_constant_materialization.py")],
                           cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(audit.stdout, end="")
    if audit.returncode != 0:
        print("constant-materialization audit failed; no variants generated")
        return 2
    excluded = set()
    if args.exclude_results_dir:
        prior = args.exclude_results_dir.resolve()
        for name in ("selected_functions.csv", "execution_manifest.csv"):
            path = prior / name
            if path.is_file():
                for prior_row in read_csv(path):
                    excluded.add(prior_row.get("function_key", "").split(":variant:", 1)[0].split(":control:", 1)[0])
    all_candidates = load_candidates(excluded)
    selected = all_candidates[:args.max_functions]
    # Keep both experimentally relevant control-flow classes in the bounded
    # pilot whenever the independently qualified inventory contains them.
    patterns = {row.get("evidence_pattern") for row in selected}
    for required in ("branch-delay", "call-delay"):
        if required not in patterns:
            replacement = next((row for row in all_candidates if row.get("evidence_pattern") == required and
                                row["function_key"] not in {item["function_key"] for item in selected}), None)
            if replacement is not None:
                selected[-1] = replacement
                patterns = {row.get("evidence_pattern") for row in selected}
    selected.sort(key=lambda row: (int(row.get("raw_mismatch_count") or 999),
                                   0 if row.get("evidence_pattern") in {"branch-delay", "call-delay"} else 1,
                                   -float(row.get("sequence_ratio") or 0), row["function_key"]))
    manifest, rejected = materialize_variants(selected, args.max_variants, args.include_baseline_copies)
    controls = regression_controls()
    execution_manifest = manifest + controls
    OUT.mkdir(parents=True, exist_ok=True)
    write_csv(OUT / "selected_functions.csv", selected)
    write_csv(OUT / "duplicate_variants.csv", rejected)
    write_csv(OUT / "variant_manifest.csv", manifest)
    write_csv(OUT / "regression_controls.csv", controls)
    write_csv(OUT / "execution_manifest.csv", execution_manifest)
    plan = {
        "profile": args.profile,
        "comparison_profiles": list(args.comparison_profile),
        "max_functions": args.max_functions,
        "max_variants_per_function": args.max_variants,
        "selected_functions": len(selected),
        "generated_variants": len(manifest),
        "regression_controls": len(controls),
        "duplicate_variants_rejected": len(rejected),
        "strict_requirements": ["independent ELF FUNC boundary", "strict raw bytes", "SHA-256", "fully resolved relocations"],
        "selection_policy": "existing GCC 2.7.2 artifacts; nonverified; raw mismatch count 1..5; source exists; ELF FUNC size equals target instruction bytes; no-op baseline copies excluded unless explicitly requested",
        "baseline_copies_included": args.include_baseline_copies,
        "excluded_prior_identities": len(excluded),
    }
    (OUT / "run_plan.json").write_text(json.dumps(plan, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    recipe_counts = Counter(item["variant_recipe"] for item in manifest)
    report_lines = [
        "# Automated compiler variant experiment 001",
        "",
        f"Profile: `{args.profile}`. Selected `{len(selected)}` existing boundary-qualified GCC 2.7.2 near matches and generated `{len(manifest)}` unique variants. Added `{len(controls)}` preserved verified regression controls.",
        "",
        "The runner preserves original source files, fingerprints generated source and local headers, rejects duplicate source hashes, compiles in isolated per-variant work directories, and applies strict raw comparison with explicit relocation resolution.",
        "",
        "## Selection",
        "",
        "- Existing nonverified artifact only.",
        "- GCC 2.7.2 raw mismatch count from 1 through 5.",
        "- Candidate instruction count equals target count.",
        "- ELF `FUNC` size equals the independently counted target byte length.",
        "- No-op baseline copies are excluded from the variant budget; use `--include-baseline-copies` only for diagnostic reproducibility checks.",
        "- Verified ledger identities are excluded.",
        "",
        "## Generated recipes",
        "",
    ]
    report_lines.extend(f"- `{recipe}`: {count}" for recipe, count in sorted(recipe_counts.items()))
    report_lines.extend(["", "The queue contains branch-delay and call-delay evidence classes where available. Two preserved verified implementations run separately as regression controls. A result is a strict potential only if raw words match after supported relocation resolution, candidate and target SHA-256 values agree, and the generated ELF `FUNC` boundary is independently qualified.", ""])
    (OUT / "variant_experiment_001_report.md").write_text("\n".join(report_lines), encoding="utf-8")
    if args.prepare_only:
        print(json.dumps(plan, indent=2))
        return 0
    compatibility = subprocess.run([
        sys.executable, str(ROOT / "tools" / "check_historical_compatibility.py"),
        "--queue", str(OUT / "execution_manifest.csv"),
        "--source-root", str(GEN),
        "--output", str(OUT / "compatibility.json"),
    ], cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(compatibility.stdout, end="")
    if compatibility.returncode != 0:
        print("variant compatibility failed; no historical compiler execution")
        return 2
    from run_historical_matrix import runtime_preflight
    runtime = runtime_preflight()
    (OUT / "historical_runtime.json").write_text(json.dumps(runtime, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if runtime.get("status") != "ready":
        print("historical runtime blocked; variants and manifest preserved for external execution")
        return 2
    toolchain = subprocess.run([
        sys.executable, str(ROOT / "tools" / "historical_toolchain_preflight.py"),
        "--output", str(OUT / "historical_toolchain_preflight.json"),
    ], cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(toolchain.stdout, end="")
    if toolchain.returncode != 0:
        print("historical toolchain preflight failed; variants and manifest preserved")
        return 2
    profiles_to_run = [args.profile] + [item for item in args.comparison_profile if item != args.profile]
    results = []
    for profile_id in profiles_to_run:
        print(f"=== {profile_id} ===")
        results.extend(run_variants(execution_manifest, args, profile_id))
    ranked = []
    for result in results:
        try:
            baseline = int(result.get("baseline_raw_mismatch_count") or 999999)
            current = int(result.get("raw_mismatch_count") or 999999)
        except ValueError:
            baseline = current = 999999
        result["regression"] = str(current > baseline or result.get("boundary_qualified") != "true").lower()
        result["strict_potential"] = str(result.get("raw_match_status") in {"exact", "exact_with_relocations", "exact_with_resolved_relocations"} and result.get("raw_unresolved_relocation_count", 0) in {0, "0", ""} and result.get("boundary_qualified") == "true" and result.get("candidate_sha256") == result.get("target_sha256") and bool(result.get("candidate_sha256"))).lower()
        if result["regression"] == "false":
            ranked.append(result)
    ranked.sort(key=lambda row: (int(row.get("raw_mismatch_count") or 999999), -float(row.get("sequence_ratio") or 0), row.get("function_key", "")))
    write_csv(OUT / "variant_results.csv", results)
    write_csv(OUT / "ranked_nonregressions.csv", ranked)
    summary = {"plan": plan, "results": len(results), "compile_ready": sum(r.get("compile_returncode") == 0 and r.get("object_returncode") == 0 for r in results), "strict_potential": sum(r.get("strict_potential") == "true" for r in results), "nonregressions": len(ranked), "regressions_rejected": len(results) - len(ranked)}
    (OUT / "experiment_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    with (OUT / "variant_experiment_001_report.md").open("a", encoding="utf-8") as stream:
        stream.write("\n## Execution summary\n\n")
        stream.write(f"- Compile/object ready: `{summary['compile_ready']}/{summary['results']}`.\n")
        stream.write(f"- Strict-potential rows: `{summary['strict_potential']}`.\n")
        stream.write(f"- Nonregressions retained for ranking: `{summary['nonregressions']}`.\n")
        stream.write(f"- Regressions rejected: `{summary['regressions_rejected']}`.\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
