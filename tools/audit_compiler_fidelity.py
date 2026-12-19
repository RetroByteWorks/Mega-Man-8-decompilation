#!/usr/bin/env python3
"""Audit old-GCC assembly, MASPSX output, GNU-as objects, and replay variants."""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OPS = {
    "add", "addu", "addiu", "and", "andi", "b", "beq", "beqz", "bgez",
    "bne", "bnez", "break", "div", "divu", "j", "jal", "jalr", "jr",
    "lb", "lbu", "lh", "lhu", "li", "lui", "lw", "mfhi", "mflo", "move",
    "mult", "multu", "nop", "or", "ori", "sb", "sh", "sll", "slt", "slti",
    "sltu", "sltiu", "sra", "srl", "sub", "subu", "sw", "xor", "xori",
}
REGS = {str(i): name for i, name in enumerate((
    "zero", "at", "v0", "v1", "a0", "a1", "a2", "a3", "t0", "t1", "t2", "t3",
    "t4", "t5", "t6", "t7", "s0", "s1", "s2", "s3", "s4", "s5", "s6", "s7",
    "t8", "t9", "k0", "k1", "gp", "sp", "fp", "ra",
))}


def normalize(text: str) -> str:
    text = text.split("#", 1)[0].split(";", 1)[0].strip().lower()
    text = re.sub(r"\$(\d+)", lambda match: REGS.get(match.group(1), match.group(1)), text)
    text = text.replace("$", "")
    text = re.sub(r"\s+", "", text)
    return text


def source_tokens(path: Path) -> list[str]:
    tokens: list[str] = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith((".", "#")):
            continue
        parts = stripped.split(None, 1)
        if len(parts) == 2 and re.fullmatch(r"[0-9a-fA-F]+", parts[0]):
            parts = parts[1].split(None, 1)
        if parts and parts[0].lower().lstrip("_") in OPS:
            tokens.append(normalize(" ".join(parts)))
    return tokens


def objdump_tokens(path: Path) -> list[str]:
    tokens: list[str] = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        match = re.match(r"^\s*[0-9a-f]+:\s+(?:(?:[0-9a-f]{8})\s+)+(.*)$", line.lower())
        if not match:
            continue
        parts = match.group(1).split(None, 1)
        if parts and parts[0].lstrip("_") in OPS:
            tokens.append(normalize(match.group(1)))
    return tokens


def diff_stats(left: list[str], right: list[str]) -> dict[str, object]:
    matcher = difflib.SequenceMatcher(a=left, b=right, autojunk=False)
    opcodes = matcher.get_opcodes()
    return {
        "left_count": len(left),
        "right_count": len(right),
        "equal_count": sum(size for tag, _a, _b, _c, _d in opcodes if tag == "equal" for size in [_b - _a]),
        "replace_count": sum(max(_b - _a, _d - _c) for tag, _a, _b, _c, _d in opcodes if tag == "replace"),
        "insert_count": sum(_d - _c for tag, _a, _b, _c, _d in opcodes if tag == "insert"),
        "delete_count": sum(_b - _a for tag, _a, _b, _c, _d in opcodes if tag == "delete"),
        "first_difference": next((index for index, (a, b) in enumerate(zip(left, right)) if a != b), min(len(left), len(right)) if left != right else None),
        "opcodes": [list(item) for item in opcodes if item[0] != "equal"],
    }


def run_replay(control: dict[str, str], version: str, output: Path, expand_div: bool, assembler: str, flags: list[str]) -> dict[str, object]:
    build = ROOT / control["historical_run"] / "build" / control["profile"] / control["build_subdir"]
    compiler_asm = build / f"{control['prefix']}.s"
    replay_dir = output / control["name"] / f"aspsx-{version}-{'expanddiv' if expand_div else 'noexpand'}"
    replay_dir.mkdir(parents=True, exist_ok=True)
    replay_object = replay_dir / f"{control['prefix']}.o"
    replay_disassembly = replay_dir / f"{control['prefix']}.objdump.txt"
    command = [
        "python3", str(ROOT / ".toolchain/src/maspsx/maspsx.py"),
        "--run-assembler", "--aspsx-version", version,
        "--gnu-as-path", assembler,
    ]
    if expand_div:
        command.append("--expand-div")
    command += flags + ["-o", str(replay_object), str(compiler_asm)]
    result = subprocess.run(command, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    object_bytes = replay_object.read_bytes() if replay_object.is_file() else b""
    if result.returncode == 0:
        replay_disassembly.write_bytes(subprocess.check_output(["mipsel-linux-gnu-objdump", "-dr", str(replay_object)], cwd=ROOT))
    return {
        "version": version,
        "expand_div": expand_div,
        "command": command,
        "returncode": result.returncode,
        "stderr": result.stderr.decode("utf-8", errors="replace"),
        "object": str(replay_object.relative_to(ROOT)),
        "object_sha256": hashlib.sha256(object_bytes).hexdigest(),
        "tokens": objdump_tokens(replay_disassembly) if replay_disassembly.is_file() else [],
        "disassembly": str(replay_disassembly.relative_to(ROOT)),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--controls", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    config = json.loads(args.controls.read_text(encoding="utf-8"))
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    report: dict[str, object] = {"schema": 1, "controls": [], "toolchain": {"assembler": config["assembler"], "assembler_flags": config["assembler_flags"]}}
    for control in config["controls"]:
        build = ROOT / control["historical_run"] / "build" / control["profile"] / control["build_subdir"]
        compiler_asm = build / f"{control['prefix']}.s"
        maspsx_asm = build / f"{control['prefix']}.maspsx.s"
        objdump = build / f"{control['prefix']}.objdump.txt"
        target = ROOT / control["target_assembly"]
        recorded_object = build / f"{control['prefix']}.o"
        stage = {
            "name": control["name"],
            "function_key": control["function_key"],
            "profile": control["profile"],
            "target_status": control["target_status"],
            "paths": {
                "target": str(target.relative_to(ROOT)),
                "compiler_assembly": str(compiler_asm.relative_to(ROOT)),
                "maspsx_assembly": str(maspsx_asm.relative_to(ROOT)),
                "object_disassembly": str(objdump.relative_to(ROOT)),
            },
            "recorded_object_sha256": hashlib.sha256(recorded_object.read_bytes()).hexdigest(),
            "target_tokens": source_tokens(target),
            "compiler_tokens": source_tokens(compiler_asm),
            "maspsx_tokens": source_tokens(maspsx_asm),
            "object_tokens": objdump_tokens(objdump),
        }
        stage["target_to_compiler"] = diff_stats(stage["target_tokens"], stage["compiler_tokens"])
        stage["compiler_to_maspsx"] = diff_stats(stage["compiler_tokens"], stage["maspsx_tokens"])
        stage["maspsx_to_object"] = diff_stats(stage["maspsx_tokens"], stage["object_tokens"])
        stage["replays"] = []
        for version in config["maspsx_replay_versions"]:
            stage["replays"].append(run_replay(control, version, output / "replays", version in config["expand_div_versions"], config["assembler"], config["assembler_flags"]))
        for replay in stage["replays"]:
            replay["replay_vs_recorded_object"] = diff_stats(stage["object_tokens"], replay["tokens"])
            replay["object_sha256_equal_recorded"] = replay["object_sha256"] == stage["recorded_object_sha256"]
        report["controls"].append(stage)
    (output / "compiler_fidelity_audit.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "output": str((output / "compiler_fidelity_audit.json").relative_to(ROOT)),
        "controls": len(report["controls"]),
        "replays": sum(len(item["replays"]) for item in report["controls"]),
        "returncodes": [replay["returncode"] for item in report["controls"] for replay in item["replays"]],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
