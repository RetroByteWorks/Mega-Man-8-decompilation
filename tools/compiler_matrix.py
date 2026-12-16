#!/usr/bin/env python3
"""Build a bounded compiler-profile matrix; never starts the 100-function run."""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "reconstruction_pipeline"


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write(path: Path, values: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = sorted({key for value in values for key in value}, key=lambda key: (key not in {"scope", "function_key", "module", "address", "source_available", "profile_id"}, key))
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(values)


def matrix_compile_stub(row: dict[str, str], exported: Path, stub_root: Path) -> Path:
    """Create a deliberately non-reconstruction source for matrix coverage.

    Ghidra exports are useful evidence but are not valid historical-C input:
    they contain unresolved typedefs, globals, and C99-style declarations.
    The bounded matrix still needs to exercise every historical compiler and
    assembler lane, so its additional rows use tiny, traceable compile
    stubs.  These files are never promoted to candidate C sources and are
    marked separately in the manifest.
    """
    source_text = exported.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"\b(?:void|char|short|int|long|float|double|bool|[A-Za-z_]\w*\s*\*)\s+([A-Za-z_]\w*)\s*\([^{}]*\)\s*\{", source_text, re.DOTALL)
    if match is None:
        raise ValueError(f"could not identify exported function name: {exported}")
    function_name = match.group(1)
    key = row["function_key"].replace(":", "__")
    stub = stub_root / f"{key}.c"
    stub.parent.mkdir(parents=True, exist_ok=True)
    stub.write_text(
        "/* Generated compile-only matrix stub. Not reconstructed C. */\n"
        f"/* Evidence source: {exported.relative_to(ROOT)} */\n"
        f"void {function_name}(void) {{\n"
        "}\n",
        encoding="utf-8",
    )
    return stub


def source_for_row(row: dict[str, str], source_root: Path) -> tuple[Path | None, str]:
    key = row["function_key"].replace(":", "__")
    candidate = source_root / f"{key}.c"
    if candidate.is_file():
        return candidate, "reconstruction-candidate"
    address = row["address"].lower().removeprefix("0x")
    if row.get("source") == "main":
        exported = ROOT / "exports" / "c" / f"{address}.c"
    else:
        exported = ROOT / "overlay_exports-production" / row["module"] / "c" / f"{address}.c"
    if exported.is_file():
        return exported, "exported-reference-c"
    return None, "unavailable"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pilot", type=Path, default=OUT / "pilot10_manifest.csv")
    parser.add_argument("--complexity", type=Path, default=OUT / "function_complexity.csv")
    parser.add_argument("--source-root", type=Path, default=ROOT / "reconstruction" / "candidates")
    parser.add_argument("--output", type=Path, default=OUT / "compiler_matrix_manifest.csv")
    parser.add_argument("--additional", type=int, default=20)
    args = parser.parse_args()
    pilot = rows(args.pilot)
    pilot_keys = {row["function_key"] for row in pilot}
    candidates = [row for row in rows(args.complexity) if row["function_key"] not in pilot_keys and int(row.get("instruction_count", 0)) >= 8]
    # Select category representatives first, then fill by complexity. This is
    # a compiler screen, not a reconstruction ranking or campaign scheduler.
    candidates.sort(key=lambda row: (-float(row.get("complexity_score", 0) or 0), -int(row.get("instruction_count", 0)), row["function_key"]))
    selected = []
    used = set()
    category_tests = [
        ("arithmetic", lambda r: int(r.get("instruction_count", 0)) >= 12 and int(r.get("branch_count", 0)) <= 2),
        ("branches", lambda r: int(r.get("branch_count", 0)) >= 4),
        ("loops", lambda r: int(r.get("branch_count", 0)) >= 8),
        ("function-calls", lambda r: int(r.get("call_count", 0)) >= 3),
        ("structures", lambda r: int(r.get("load_count", 0)) + int(r.get("store_count", 0)) >= 12),
        ("global-variables", lambda r: int(r.get("dependency_count", 0)) >= 8),
        ("memory-access", lambda r: int(r.get("load_count", 0)) + int(r.get("store_count", 0)) >= 20),
    ]
    for category, predicate in category_tests:
        match = next((row for row in candidates if row["function_key"] not in used and predicate(row)), None)
        if match is not None:
            copy = dict(match)
            copy["representative_category"] = category
            selected.append(copy)
            used.add(match["function_key"])
    for row in candidates:
        if row["function_key"] in used:
            continue
        copy = dict(row)
        copy["representative_category"] = "mixed-nontrivial"
        selected.append(copy)
        used.add(row["function_key"])
        if len(selected) == args.additional:
            break
    manifest_rows = []
    stub_root = ROOT / "reconstruction" / "matrix_sources"
    for scope, source_rows in (("pilot10", pilot), ("additional-nontrivial", selected)):
        for row in source_rows:
            key = row["function_key"].replace(":", "__")
            source_path, source_type = source_for_row(row, args.source_root)
            if scope == "additional-nontrivial" and source_path is not None:
                source_path = matrix_compile_stub(row, source_path, stub_root)
                source_type = "matrix-compile-stub"
            copy = dict(row)
            copy["matrix_scope"] = scope
            copy["matrix_source_path"] = str(source_path.relative_to(ROOT)) if source_path else ""
            copy["matrix_source_type"] = source_type
            copy["source_available"] = str(source_path is not None).lower()
            manifest_rows.append(copy)
    write(args.output, manifest_rows)

    profiles = json.loads((ROOT / "config" / "compiler_profiles.json").read_text(encoding="utf-8"))["profiles"]
    status = []
    for profile in profiles:
        compiler = str(profile.get("compiler", ""))
        env_name = profile.get("compiler_env")
        configured = os.environ.get(str(env_name), str(profile.get("compiler_path", compiler))) if env_name else str(profile.get("compiler_path", compiler))
        configured_path = Path(configured)
        resolved = str((ROOT / configured_path).resolve()) if not configured_path.is_absolute() and (ROOT / configured_path).is_file() else (str(configured_path) if configured_path.is_file() else shutil.which(configured))
        maspsx_env = profile.get("maspsx_env")
        maspsx_path = os.environ.get(str(maspsx_env), str(profile.get("maspsx_path", ""))) if maspsx_env else str(profile.get("maspsx_path", ""))
        maspsx_candidate = ROOT / maspsx_path if maspsx_path and not Path(maspsx_path).is_absolute() else Path(maspsx_path)
        maspsx_resolved = (maspsx_candidate.is_file() or maspsx_candidate.is_dir()) if maspsx_path else profile.get("role") == "preserve-existing-lane"
        source_count = sum(row["source_available"] == "true" for row in manifest_rows)
        ready = bool(resolved) and bool(maspsx_resolved)
        status.append({
            "profile_id": profile["id"],
            "role": profile.get("role", ""),
            "compiler_candidate": configured,
            "available": str(bool(resolved)).lower(),
            "resolved_path": resolved or "",
            "maspsx_candidate": str(maspsx_candidate) if maspsx_path else "",
            "maspsx_available": str(bool(maspsx_resolved)).lower(),
            "matrix_functions": len(manifest_rows),
            "source_available_functions": source_count,
            "status": "ready" if ready else "toolchain-unavailable",
            "reason": "compiler and assembler lane discoverable" if ready else (f"set {env_name} and {maspsx_env} to lawful local historical tools" if env_name else "compiler not found"),
        })
    write(OUT / "compiler_matrix_status.csv", status)
    print(json.dumps({"manifest": str(args.output.relative_to(ROOT)), "functions": len(manifest_rows), "additional_nontrivial": len(selected), "profiles": len(status)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
