#!/usr/bin/env python3
"""Compile, compare, and register candidate MM8 MIPS reconstructions.

The pipeline only writes under reconstruction/build and
analysis/reconstruction_pipeline. Original exports, binaries, and Ghidra
projects are read-only inputs.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

try:
    from psx_raw import compare_object
except ImportError:  # pragma: no cover - allows importing from the repository root
    from tools.psx_raw import compare_object


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "reconstruction_pipeline"
BUILD = ROOT / "reconstruction" / "build"
ASM_LINE = re.compile(r"^\s*([0-9a-fA-F]{8})\s+(.+?)\s*$")
OBJDUMP_LINE = re.compile(r"^\s*[0-9a-fA-F]+:\s+(?:[0-9a-fA-F]{2,8}\s+)+\s*(.+?)\s*$")
TARGET_ASM_LINE = re.compile(r"^\s*[0-9a-fA-F]{8}\s+(.+?)\s*$")
REGISTER_NAMES = {
    "0": "zero", "1": "at", "2": "v0", "3": "v1", "4": "a0", "5": "a1", "6": "a2", "7": "a3",
    "8": "t0", "9": "t1", "10": "t2", "11": "t3", "12": "t4", "13": "t5", "14": "t6", "15": "t7",
    "16": "s0", "17": "s1", "18": "s2", "19": "s3", "20": "s4", "21": "s5", "22": "s6", "23": "s7",
    "24": "t8", "25": "t9", "26": "k0", "27": "k1", "28": "gp", "29": "sp", "30": "fp", "31": "ra",
}
KNOWN_OPS = {
    "add", "addu", "addiu", "and", "andi", "b", "bal", "beq", "beql", "beqz", "bgez", "bgezal", "bgtz", "blez", "bltz", "bltzal", "bne", "bnel", "bnez",
    "div", "divu", "j", "jal", "jalr", "jr", "lb", "lbu", "lh", "lhu", "lui", "lw", "mfhi", "mflo", "mult", "multu", "nor", "or", "ori",
    "sb", "sh", "sll", "sllv", "slt", "slti", "sltiu", "sltu", "sra", "srav", "srl", "srlv", "sub", "subu", "sw", "xor", "xori", "nop", "move", "clear", "li", "negu",
}
CONTROL_OPS = {"b", "bal", "beq", "beql", "beqz", "bgez", "bgezal", "bgtz", "blez", "bltz", "bltzal", "bne", "bnel", "bnez", "j", "jal", "jalr", "jr"}
CONDITIONAL_BRANCHES = {"beq", "beql", "bgez", "bgezal", "bgtz", "blez", "bltz", "bltzal", "bne", "bnel"}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def file_fingerprint(path: Path) -> str:
    """Return a stable content fingerprint for cache validation."""
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def executable_fingerprint(command: str) -> dict[str, str]:
    resolved = shutil.which(command) or command
    path = Path(resolved)
    output = {"path": str(path)}
    if path.is_file():
        output["sha256"] = file_fingerprint(path)
    else:
        output["sha256"] = "unavailable"
    return output


def local_include_fingerprints(source: Path) -> list[dict[str, str]]:
    """Fingerprint quoted local includes so header edits invalidate reuse."""
    include_pattern = re.compile(r'^\s*#\s*include\s+"([^"]+)"')
    pending = [source.resolve()]
    visited: set[Path] = set()
    output: list[dict[str, str]] = []
    while pending:
        current = pending.pop()
        if current in visited:
            continue
        visited.add(current)
        for line in current.read_text(encoding="utf-8", errors="ignore").splitlines():
            match = include_pattern.match(line)
            if not match:
                continue
            dependency = (current.parent / match.group(1)).resolve()
            record = {"path": str(dependency), "sha256": file_fingerprint(dependency) if dependency.is_file() else "missing"}
            output.append(record)
            if dependency.is_file():
                pending.append(dependency)
    return sorted(output, key=lambda item: item["path"])


def compile_fingerprint(
    source: Path,
    compiler: str,
    flags: list[str],
    profile_id: str,
    profile: dict[str, object] | None,
) -> dict[str, object]:
    fingerprint: dict[str, object] = {
        "source_path": str(source.resolve()),
        "source_sha256": file_fingerprint(source),
        "source_dependencies": local_include_fingerprints(source),
        "compiler": executable_fingerprint(compiler),
        "flags": list(flags),
        "profile_id": profile_id,
    }
    if profile:
        maspsx_root = ROOT / str(profile.get("maspsx_path", ""))
        maspsx = maspsx_root / "maspsx.py"
        fingerprint["maspsx"] = executable_fingerprint(str(maspsx)) if maspsx.is_file() else {"path": str(maspsx), "sha256": "unavailable"}
        fingerprint["assembler"] = executable_fingerprint(str(profile.get("assembler_path", "mipsel-linux-gnu-as")))
        fingerprint["assembler_flags"] = [str(flag) for flag in profile.get("assembler_flags", ["-mips1", "-G0"])]
        fingerprint["aspsx_version"] = str(profile.get("aspsx_version", "2.86"))
        if profile_id != "modern-gcc-12.4.0":
            fingerprint["historical_input_staging"] = {
                "schema": 2,
                "root": str(historical_stage_root()),
            }
    return fingerprint


def canonical(text: str) -> list[str]:
    tokens: list[str] = []
    for line in text.splitlines():
        match = TARGET_ASM_LINE.match(line) or OBJDUMP_LINE.match(line)
        if match:
            instruction = match.group(1).strip().lower()
            if instruction.endswith(":"):
                continue
        else:
            stripped = line.strip()
            if not stripped or stripped.startswith((".", "#")) or stripped.endswith(":"):
                continue
            parts = stripped.split(None, 1)
            if not parts or parts[0].lower().lstrip("_") not in KNOWN_OPS:
                continue
            instruction = stripped.lower()
        # Source listings may retain the assembler's immediate-value comment;
        # it is diagnostic text, not an operand.  Keep the target and
        # candidate lanes comparable without discarding instruction fields.
        instruction = instruction.split("#", 1)[0].rstrip()
        # Remove objdump byte words where they precede the mnemonic.
        parts = instruction.split()
        while parts and re.fullmatch(r"[0-9a-f]{2,8}", parts[0]) and len(parts) > 1:
            parts.pop(0)
        if not parts:
            continue
        parts[0] = parts[0].lstrip("_")
        # Keep register names, immediates, memory offsets, and delay slots.
        # Strip local labels/symbol annotations but retain instruction order.
        instruction = " ".join(parts)
        for number, name in REGISTER_NAMES.items():
            instruction = re.sub(rf"\${number}(?!\d)", name, instruction)
        instruction = re.sub(r"(?<![A-Za-z0-9_])([0-9]+)\(", lambda match: f"0x{int(match.group(1)):x}(", instruction)
        instruction = re.sub(r"(?<![A-Za-z0-9_])([0-9]+)(?![A-Za-z0-9_])", lambda match: f"0x{int(match.group(1)):x}", instruction)

        # Canonical comparison must not depend on the assembler's spelling of
        # a conditional branch.  GCC source commonly uses ``beq reg,zero,L``
        # while the target export may use ``beqz reg,address``.  The raw lane
        # still compares the encoded bytes and therefore remains strict.
        branch_parts = instruction.split(None, 1)
        if len(branch_parts) == 2 and branch_parts[0] in {"beqz", "bnez"}:
            branch_op = "beq" if branch_parts[0] == "beqz" else "bne"
            operands = [item.strip() for item in branch_parts[1].split(",")]
            if len(operands) == 2:
                instruction = f"{branch_op} {operands[0]},zero,{operands[1]}"
        branch_parts = instruction.split(None, 1)
        if len(branch_parts) == 2 and branch_parts[0] in CONDITIONAL_BRANCHES:
            operands = [item.strip() for item in branch_parts[1].split(",")]
            if operands:
                # Absolute target addresses and local labels carry no semantic
                # information once instruction order is being compared.  A
                # shared placeholder preserves branch polarity and operands.
                operands[-1] = "<branch>"
                instruction = f"{branch_parts[0]} {','.join(operands)}"
        instruction = instruction.replace(" ", "")
        instruction = re.sub(r"<[^>]+>", "<symbol>", instruction)
        # GNU emits the immediate form as the assembler alias ``sltu`` in
        # source listings; the assembled R3000 instructions are ``slti`` and
        # ``sltiu``. Normalize only the unambiguous immediate forms.
        instruction = re.sub(r"^slt(?!i|u)([^,]+),([^,]+),(0x[0-9a-f]+)$", r"slti\1,\2,\3", instruction)
        instruction = re.sub(r"^sltu([^,]+),([^,]+),(0x[0-9a-f]+)$", r"sltiu\1,\2,\3", instruction)
        # GCC spells a high-half constant load as ``li reg,-0x60000`` in its
        # source listing, while the target export spells the same encoding
        # ``lui reg,0xfffa``.  Normalize only the unambiguous zero-low-half
        # form; ordinary ``li`` values retain their distinct encoding.
        li_match = re.fullmatch(r"li([^,]+),(-?(?:0x[0-9a-f]+|[0-9]+))", instruction)
        if li_match:
            immediate = int(li_match.group(2), 0)
            if immediate < 0:
                immediate &= 0xffffffff
            if immediate & 0xffff == 0:
                instruction = f"lui{li_match.group(1)},0x{(immediate >> 16) & 0xffff:x}"
        # ``negu rd,rs`` is the assembler alias for the exact R3000
        # instruction ``subu rd,zero,rs``.  Keep the canonical lane semantic
        # while the raw lane continues to compare encoded bytes strictly.
        negu_match = re.fullmatch(r"negu([^,]+),([^,]+)", instruction)
        if negu_match:
            instruction = f"subu{negu_match.group(1)},zero,{negu_match.group(2)}"
        tokens.append(instruction)
    return tokens


def structural_features(text: str, tokens: list[str]) -> dict[str, object]:
    normalized_text = " ".join(tokens).lower()
    registers = [name for name in REGISTER_NAMES.values() if re.search(rf"\b{name}\b", normalized_text)]
    register_counts = {name: len(re.findall(rf"\b{name}\b", normalized_text)) for name in sorted(set(registers))}
    op_names = [token.split(",", 1)[0] for token in tokens]
    control_count = sum(op in CONTROL_OPS for op in op_names)
    frame = re.search(r"\.frame\s+([^\n]+)", text, re.IGNORECASE)
    frame_value = frame.group(1).strip() if frame else "unavailable"
    convention = sorted(name for name in ("a0", "a1", "a2", "a3", "sp", "gp", "ra") if name in register_counts)
    return {
        "register_counts": register_counts,
        "control_instruction_count": control_count,
        "delay_slot_count": control_count,
        "stack_frame": frame_value,
        "calling_convention_registers": convention,
    }


def target_asm(row: dict[str, str]) -> Path:
    address = row["address"].lower().removeprefix("0x")
    if row["source"] == "main":
        return ROOT / "exports" / "asm" / f"{address}.asm"
    return ROOT / "overlay_exports-production" / row["module"] / "asm" / f"{address}.asm"


def candidate_source(row: dict[str, str], source_root: Path) -> Path:
    if row.get("matrix_source_path"):
        return ROOT / row["matrix_source_path"]
    key = row["function_key"].replace(":", "__")
    return source_root / f"{key}.c"


def run(command: list[str], log_path: Path, env: dict[str, str] | None = None) -> tuple[int, str]:
    result = subprocess.run(command, cwd=ROOT, env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    log_path.write_text(result.stdout, encoding="utf-8")
    return result.returncode, result.stdout


def historical_stage_root() -> Path:
    configured_root = os.environ.get("MM8_HISTORICAL_STAGE_ROOT", "")
    if configured_root:
        stage_root = Path(configured_root).expanduser()
        if not stage_root.is_absolute():
            stage_root = ROOT / stage_root
    else:
        # Old cc1/cpp binaries cannot stat source files through the /mnt/c 9P
        # mount. Keep input-only staging in the real WSL temporary filesystem.
        stage_root = Path(tempfile.gettempdir()) / "mm8-historical-stage"
    stage_root = stage_root.resolve()
    if any(part in {"<", ">"} for part in stage_root.parts):
        raise ValueError(f"historical staging root contains placeholder path syntax: {stage_root}")
    return stage_root


def stage_historical_source(source: Path, key: str, profile_id: str) -> Path:
    """Stage a source and its quoted local includes outside the WSL 9P mount."""
    staged_root = historical_stage_root() / profile_id / key
    staged_root.mkdir(parents=True, exist_ok=True)
    staged_source = staged_root / f"{key}.c"
    pending = [(source, staged_source)]
    copied: set[Path] = set()
    destinations: dict[Path, Path] = {source.resolve(): staged_source}
    include_pattern = re.compile(r'^\s*#\s*include\s+"([^"]+)"')
    while pending:
        current, destination = pending.pop()
        current = current.resolve()
        if current in copied:
            continue
        copied.add(current)
        destination.parent.mkdir(parents=True, exist_ok=True)
        text = current.read_text(encoding="utf-8", errors="ignore")
        rewritten: list[str] = []
        for line in text.splitlines(keepends=True):
            match = include_pattern.match(line)
            if not match:
                rewritten.append(line)
                continue
            include = match.group(1)
            dependency = (current.parent / include).resolve()
            if not dependency.is_file():
                raise FileNotFoundError(f"historical include not found: {include} from {current}")
            dependency_destination = destinations.get(dependency)
            if dependency_destination is None:
                # Flatten the quoted-include graph into this function's
                # private staging directory.  The prior implementation used
                # `staged_root / Path(include)`, so `../header.h` escaped the
                # isolation root and GCC 2.8.1 saw an incomplete header.
                safe_name = f"{dependency.parent.name}__{dependency.name}"
                dependency_destination = staged_root / safe_name
                destinations[dependency] = dependency_destination
                pending.append((dependency, dependency_destination))
            replacement = f'#include "{dependency_destination.name}"'
            newline = "\n" if line.endswith("\n") else ""
            rewritten.append(replacement + newline)
        destination.write_text("".join(rewritten), encoding="utf-8")
    return staged_source


def compile_one(
    row: dict[str, str],
    source_root: Path,
    compiler: str,
    flags: list[str],
    work_root: Path = BUILD / "pilot",
    profile_id: str = "modern-gcc-12.4.0",
    profile: dict[str, object] | None = None,
    reuse: bool = False,
) -> dict[str, object]:
    key = row["function_key"].replace(":", "__")
    source = candidate_source(row, source_root)
    work = work_root / key
    work.mkdir(parents=True, exist_ok=True)
    asm_out = work / f"{key}.s"
    obj_out = work / f"{key}.o"
    compile_log = work / "compile.log"
    cache_path = work / "compile_result.json"
    started = time.perf_counter()
    result: dict[str, object] = {
        "function_key": row["function_key"],
        "address": row["address"],
        "module": row["module"],
        "family_id": row.get("family_id", ""),
        "matrix_scope": row.get("matrix_scope", ""),
        "representative_category": row.get("representative_category", ""),
        "matrix_source_type": row.get("matrix_source_type", ""),
        "source_path": str(source.relative_to(ROOT)) if source.exists() else str(source),
        "status": "reconstructed" if source.exists() else "unreconstructed",
        "modern_matching_status": "not-run",
        "historical_verification_status": "queued" if source.exists() else "not-queued",
        "definitive_status": "not-historically-verified",
        "compiler": compiler,
        "profile_id": profile_id,
        "flags": " ".join(flags),
        "compile_returncode": "",
        "object_returncode": "",
        "compile_reused": "false",
        "compile_seconds": "",
        "object_seconds": "",
        "total_seconds": "",
        "compile_log": str(compile_log.relative_to(ROOT)),
        "assembly_path": str(asm_out.relative_to(ROOT)),
        "object_path": str(obj_out.relative_to(ROOT)),
    }
    if not source.exists():
        result["status"] = "unreconstructed"
        return result
    fingerprint = compile_fingerprint(source, compiler, flags, profile_id, profile)
    result["source_sha256"] = fingerprint["source_sha256"]
    result["compiler_fingerprint"] = json.dumps(fingerprint["compiler"], sort_keys=True)
    result["compile_fingerprint"] = json.dumps(fingerprint, sort_keys=True)
    if reuse and cache_path.is_file():
        try:
            cached = json.loads(cache_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            cached = None
        if isinstance(cached, dict) and cached.get("compile_fingerprint") == json.dumps(fingerprint, sort_keys=True):
            required = [compile_log]
            if str(cached.get("compile_returncode")) == "0":
                required.extend([asm_out, obj_out])
            if all(path.is_file() for path in required):
                cached["compile_reused"] = "true"
                cached["reuse_reason"] = "source-and-toolchain-fingerprint-match"
                cached["total_seconds"] = f"{time.perf_counter() - started:.6f}"
                return cached
    env = os.environ.copy()
    historical = profile_id != "modern-gcc-12.4.0"
    source_for_compile = source
    if historical:
        # Old 32-bit cc1/cpp binaries cannot stat files on WSL's /mnt/c 9P
        # mount. Stage only candidate source text through /tmp; outputs remain
        # in the project-local build tree.
        source_for_compile = stage_historical_source(source, key, profile_id)
        compiler_dir = str(Path(compiler).resolve().parent)
        env["PATH"] = compiler_dir + os.pathsep + env.get("PATH", "")
    command = [compiler, *flags, "-S", "-o", str(asm_out), str(source_for_compile)]
    compile_started = time.perf_counter()
    code, _ = run(command, compile_log, env=env)
    result["compile_seconds"] = f"{time.perf_counter() - compile_started:.6f}"
    result["compile_returncode"] = code
    if code != 0:
        result["status"] = "compile-failed"
        result["total_seconds"] = f"{time.perf_counter() - started:.6f}"
        cache_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return result
    # Also create an object for objdump and later toolchain experiments.
    object_log = work / "object_compile.log"
    if historical and profile and profile.get("maspsx_path"):
        maspsx_root = ROOT / str(profile["maspsx_path"])
        maspsx = maspsx_root / "maspsx.py"
        processed = work / f"{key}.maspsx.s"
        maspsx_log = work / "maspsx.log"
        maspsx_args = [sys.executable, str(maspsx), "--aspsx-version", str(profile.get("aspsx_version", "2.86"))]
        if profile.get("expand_div"):
            maspsx_args.append("--expand-div")
        maspsx_args.append(str(asm_out))
        processed_run = subprocess.run(maspsx_args, cwd=ROOT, env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        processed.write_text(processed_run.stdout, encoding="utf-8")
        maspsx_log.write_text(processed_run.stderr, encoding="utf-8")
        as_path = str(profile.get("assembler_path", "mipsel-linux-gnu-as"))
        as_flags = [str(flag) for flag in profile.get("assembler_flags", ["-mips1", "-G0"])]
        object_started = time.perf_counter()
        object_code, _ = run([as_path, *as_flags, "-o", str(obj_out), str(processed)], object_log, env=env)
        result["object_seconds"] = f"{time.perf_counter() - object_started:.6f}"
        result["maspsx_path"] = str(maspsx.relative_to(ROOT))
        result["maspsx_version"] = str(profile.get("aspsx_version", "2.86"))
        result["assembler"] = as_path
        result["processed_assembly_path"] = str(processed.relative_to(ROOT))
    else:
        object_started = time.perf_counter()
        object_code, _ = run([compiler, *flags, "-c", "-o", str(obj_out), str(source_for_compile)], object_log, env=env)
        result["object_seconds"] = f"{time.perf_counter() - object_started:.6f}"
    result["object_returncode"] = object_code
    result["object_log"] = str(object_log.relative_to(ROOT))
    result["status"] = "compilable" if object_code == 0 else "object-failed"
    result["total_seconds"] = f"{time.perf_counter() - started:.6f}"
    cache_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return result


def compare_one(result: dict[str, object], row: dict[str, str]) -> dict[str, object]:
    # Never compare an artifact left by an earlier attempt.  This matters for
    # the historical 32-bit compiler lane: a host can terminate cc1 before it
    # writes assembly, while the previous run's .s/.o files remain present.
    # Such a row is blocked, not matching.
    try:
        compile_returncode = int(str(result.get("compile_returncode", "")))
    except ValueError:
        compile_returncode = -1
    try:
        object_returncode = int(str(result.get("object_returncode", "")))
    except ValueError:
        object_returncode = -1
    if compile_returncode != 0 or object_returncode != 0:
        result.update({
            "matching_status": "not-run",
            "modern_matching_status": "not-run",
            "status": "nonmatching",
            "sequence_ratio": "0.0000",
            "first_difference": "",
        })
        return result
    target = target_asm(row)
    source_asm = ROOT / str(result["assembly_path"])
    target_tokens = canonical(target.read_text(errors="ignore")) if target.exists() else []
    candidate_text = source_asm.read_text(errors="ignore") if source_asm.exists() else ""
    # Historical GCC emits PSX-era aliases (for example `j $31`) that are
    # encoded correctly but are not textually identical to GNU's `jr ra`.
    # Compare its assembled object disassembly canonically while retaining the
    # original assembly for diagnostics.
    if str(result.get("profile_id", "")).startswith("gcc-") and Path(ROOT / str(result["object_path"])).is_file():
        objdump = shutil.which("mipsel-linux-gnu-objdump") or "mipsel-linux-gnu-objdump"
        disassembly = subprocess.run([objdump, "-dr", str(ROOT / str(result["object_path"]))], cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout
        disassembly_path = ROOT / str(result["object_path"]).replace(".o", ".objdump.txt")
        disassembly_path.write_text(disassembly, encoding="utf-8")
        candidate_text = disassembly
        result["candidate_disassembly_path"] = str(disassembly_path.relative_to(ROOT))
    source_tokens = canonical(candidate_text)
    target_features = structural_features(target.read_text(errors="ignore") if target.exists() else "", target_tokens)
    candidate_features = structural_features(source_asm.read_text(errors="ignore") if source_asm.exists() else candidate_text, source_tokens)
    matcher = difflib.SequenceMatcher(a=target_tokens, b=source_tokens)
    ratio = matcher.ratio()
    exact = bool(target_tokens) and target_tokens == source_tokens
    result.update({
        "target_assembly_path": str(target.relative_to(ROOT)) if target.exists() else str(target),
        "target_instruction_count": len(target_tokens),
        "candidate_instruction_count": len(source_tokens),
        "sequence_ratio": f"{ratio:.4f}",
        "matching_status": "matching" if exact else "nonmatching",
        "modern_matching_status": "matching" if exact else "nonmatching",
        "first_difference": "" if exact else next((i for i, pair in enumerate(zip(target_tokens, source_tokens)) if pair[0] != pair[1]), min(len(target_tokens), len(source_tokens))),
        "target_tokens": " | ".join(target_tokens),
        "candidate_tokens": " | ".join(source_tokens),
        "target_register_counts": json.dumps(target_features["register_counts"], sort_keys=True),
        "candidate_register_counts": json.dumps(candidate_features["register_counts"], sort_keys=True),
        "register_allocation_match": str(target_features["register_counts"] == candidate_features["register_counts"]).lower(),
        "branch_delay_slot_match": str(target_features["delay_slot_count"] == candidate_features["delay_slot_count"]).lower(),
        "stack_frame_match": str(target_features["stack_frame"] == candidate_features["stack_frame"]).lower(),
        "calling_convention_match": str(target_features["calling_convention_registers"] == candidate_features["calling_convention_registers"]).lower(),
        "target_stack_frame": target_features["stack_frame"],
        "candidate_stack_frame": candidate_features["stack_frame"],
    })
    result["status"] = "matching" if exact else "nonmatching"
    if str(result.get("profile_id", "")).startswith("gcc-"):
        result["historical_verification_status"] = "profile-matching" if exact else "profile-nonmatching"
        if exact:
            result["definitive_status"] = "historically-verified-candidate"
    return result


def load_profile(profile_id: str) -> dict[str, object]:
    config = ROOT / "config" / "compiler_profiles.json"
    profiles = json.loads(config.read_text(encoding="utf-8"))["profiles"]
    for profile in profiles:
        if profile.get("id") == profile_id:
            return profile
    variants_path = ROOT / "config" / "compiler_matrix_variants.json"
    if variants_path.is_file():
        for variant in json.loads(variants_path.read_text(encoding="utf-8")).get("variants", []):
            if variant.get("id") != profile_id:
                continue
            base_id = variant["base_profile"]
            base = next((item for item in profiles if item.get("id") == base_id), None)
            if base is None:
                break
            merged = dict(base)
            merged.update(variant)
            merged["id"] = profile_id
            return merged
    raise ValueError(f"unknown compiler profile: {profile_id}")


def family_tests(results: list[dict[str, object]], all_fingerprints: list[dict[str, str]]) -> list[dict[str, object]]:
    by_family: dict[str, list[dict[str, str]]] = {}
    for row in all_fingerprints:
        if row.get("family_id"):
            by_family.setdefault(row["family_id"], []).append(row)
    output = []
    for result in results:
        family = str(result.get("family_id", ""))
        if not family:
            continue
        source_asm = ROOT / str(result["assembly_path"])
        candidate_tokens = canonical(source_asm.read_text(errors="ignore")) if source_asm.exists() else []
        for member in by_family.get(family, []):
            member_path = target_asm(member)
            member_tokens = canonical(member_path.read_text(errors="ignore")) if member_path.exists() else []
            output.append({
                "candidate_key": result["function_key"],
                "family_id": family,
                "member_key": member["function_key"],
                "member_address": member["address"],
                "exact_match": str(candidate_tokens == member_tokens and bool(member_tokens)).lower(),
                "sequence_ratio": f"{difflib.SequenceMatcher(a=candidate_tokens, b=member_tokens).ratio():.4f}",
                "candidate_instruction_count": len(candidate_tokens),
                "member_instruction_count": len(member_tokens),
                "status": "matching" if candidate_tokens == member_tokens and bool(member_tokens) else "nonmatching",
            })
    return output


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, default=OUT / "pilot10_manifest.csv")
    parser.add_argument("--source-root", type=Path, default=ROOT / "reconstruction" / "candidates")
    parser.add_argument("--compiler", default="mipsel-linux-gnu-gcc")
    parser.add_argument("--flags", nargs="+", default=["-mips1", "-mfp32", "-mabi=32", "-mno-abicalls", "-fno-pic", "-G0", "-O2", "-fno-builtin", "-fno-stack-protector", "-mno-mips16"])
    parser.add_argument("--profile", help="optional pinned profile from config/compiler_profiles.json")
    parser.add_argument("--raw-manifest", type=Path, help="optional metadata-only manifest of external original inputs")
    parser.add_argument("--resolve-symbols", action="store_true", help="opt-in relocation comparison using address-suffixed or manifest-mapped symbols")
    parser.add_argument("--campaign", action="store_true", help="authorize a manifest larger than the bounded integration matrix")
    parser.add_argument("--output-prefix", default="pilot10", help="output CSV prefix under analysis/reconstruction_pipeline")
    parser.add_argument("--output-dir", type=Path, default=OUT, help="directory for status and family reports")
    parser.add_argument("--raw-root", type=Path, default=BUILD / "raw", help="directory for raw comparison details")
    parser.add_argument("--build-root", type=Path, help="isolated build directory for this campaign")
    parser.add_argument("--workers", type=int, default=1, help="bounded parallel compiler workers")
    parser.add_argument("--reuse", action="store_true", help="reuse a compile only when source and toolchain fingerprints match")
    parser.add_argument("--compare", action="store_true")
    args = parser.parse_args()
    # Accept the documented repository-relative default as well as an
    # absolute path.  compile_one records paths relative to ROOT, so keeping
    # this path absolute avoids a crash before the compiler is invoked.
    args.source_root = args.source_root.resolve()
    profile_id = args.profile or "modern-gcc-12.4.0"
    work_root = args.build_root.resolve() if args.build_root else BUILD / "pilot"
    if args.profile:
        profile = load_profile(args.profile)
        compiler = str(profile.get("compiler_path", profile.get("compiler", args.compiler)))
        compiler_env = profile.get("compiler_env")
        if compiler_env:
            compiler = os.environ.get(str(compiler_env), compiler)
        flags = [str(flag) for flag in profile.get("flags", args.flags)]
        args.compiler, args.flags = compiler, flags
        if not args.build_root:
            work_root = BUILD / "profiles" / args.profile / "pilot"
    manifest = read_csv(args.manifest)
    args.output_dir = args.output_dir.resolve()
    args.raw_root = args.raw_root.resolve()
    work_root.mkdir(parents=True, exist_ok=True)
    workers = max(1, args.workers)
    bounded_matrix = "compiler_matrix" in args.manifest.name.lower() and len(manifest) <= 30
    if (len(manifest) > 30 and not bounded_matrix) or "top100" in args.manifest.name.lower():
        gate = OUT / "integration_status.json"
        gate_data = json.loads(gate.read_text(encoding="utf-8")) if gate.is_file() else {}
        authorized = gate_data.get("modern_campaign_authorized", gate_data.get("campaign_authorized")) is True
        if not args.campaign or not authorized:
            print("campaign blocked: integration gate has not authorized a full reconstruction run")
            return 3
    fingerprints = read_csv(ROOT / "analysis" / "overlay_comparison" / "function_fingerprints.csv")
    if shutil.which(args.compiler) is None:
        print(f"compiler unavailable: {args.compiler}")
        return 2
    profile_data = load_profile(profile_id) if args.profile else None
    run_started = time.perf_counter()
    compile_args = [(row, args.source_root, args.compiler, args.flags, work_root, profile_id, profile_data, args.reuse) for row in manifest]
    if workers == 1 or len(compile_args) <= 1:
        results = [compile_one(*item) for item in compile_args]
    else:
        # Each function has an isolated work directory and subprocess, so a
        # bounded thread pool safely overlaps compiler processes while
        # preserving manifest order and deterministic report rows.
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
            results = list(executor.map(lambda item: compile_one(*item), compile_args))
    if args.compare:
        results = [compare_one(result, row) for result, row in zip(results, manifest)]
        if args.raw_manifest:
            raw_manifest = json.loads(args.raw_manifest.read_text(encoding="utf-8"))
            for result, row in zip(results, manifest):
                raw_path = args.raw_root / profile_id / (row["function_key"].replace(":", "__") + ".json")
                raw = compare_object(raw_manifest, row["module"], row["address"], int(result.get("target_instruction_count", 0)), ROOT / str(result["object_path"]), args.resolve_symbols)
                raw_path.parent.mkdir(parents=True, exist_ok=True)
                raw_path.write_text(json.dumps(raw, indent=2, sort_keys=True) + "\n", encoding="utf-8")
                result.update({
                    "raw_match_status": raw.get("status", "blocked"),
                    "raw_relocation_count": raw.get("relocation_count", 0),
                    "raw_unresolved_relocation_count": raw.get("unresolved_relocation_count", 0),
                    "raw_mismatch_count": raw.get("mismatch_count", ""),
                    "raw_details_path": str(raw_path.relative_to(ROOT)),
                })
        family_rows = family_tests(results, fingerprints)
        write_csv(args.output_dir / f"{args.output_prefix}_family_tests.csv", family_rows, ["candidate_key", "family_id", "member_key", "member_address", "exact_match", "sequence_ratio", "candidate_instruction_count", "member_instruction_count", "status"])
    fields = sorted({key for result in results for key in result}, key=lambda key: (key not in {"function_key", "address", "module", "family_id", "status"}, key))
    status_path = args.output_dir / f"{args.output_prefix}_status.csv"
    write_csv(status_path, results, fields)
    elapsed = time.perf_counter() - run_started
    metrics = {
        "manifest": str(args.manifest.resolve()),
        "profile_id": profile_id,
        "workers": workers,
        "reuse_enabled": args.reuse,
        "resolve_symbols": args.resolve_symbols,
        "functions": len(results),
        "compile_reused": sum(row.get("compile_reused") == "true" for row in results),
        "compile_work_seconds": round(sum(float(row.get("compile_seconds") or 0.0) for row in results), 6),
        "object_work_seconds": round(sum(float(row.get("object_seconds") or 0.0) for row in results), 6),
        "elapsed_seconds": round(elapsed, 6),
        "functions_per_second": round(len(results) / elapsed, 6) if elapsed else 0.0,
        "status": {status: sum(row.get("status") == status for row in results) for status in {row.get("status") for row in results}},
    }
    metrics_path = args.output_dir / f"{args.output_prefix}_metrics.json"
    metrics_path.parent.mkdir(parents=True, exist_ok=True)
    metrics_path.write_text(json.dumps(metrics, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"statuses": metrics["status"], "output": str(status_path.relative_to(ROOT)), "metrics": str(metrics_path.relative_to(ROOT))}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
