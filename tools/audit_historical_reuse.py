#!/usr/bin/env python3
"""Audit reused historical compile artifacts against current fingerprints."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def resolve_path(value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else ROOT / path


def check_fingerprint(record: dict[str, object], label: str, mismatches: list[str]) -> None:
    path_value = str(record.get("path", ""))
    path = resolve_path(path_value)
    expected = str(record.get("sha256", ""))
    if not path.is_file():
        mismatches.append(f"{label}:missing:{path_value}")
    elif expected != sha256(path):
        mismatches.append(f"{label}:sha256:{path_value}")


def audit(results_dir: Path) -> dict[str, object]:
    rows_checked = 0
    reused_rows = 0
    artifact_failures = 0
    dependency_failures = 0
    toolchain_failures = 0
    records: list[dict[str, object]] = []
    status_paths = sorted(results_dir.glob("profiles/*/historical_status.csv"))
    for status_path in status_paths:
        with status_path.open(newline="", encoding="utf-8-sig") as stream:
            rows = list(csv.DictReader(stream))
        for row in rows:
            rows_checked += 1
            if row.get("compile_reused") != "true":
                continue
            reused_rows += 1
            mismatches: list[str] = []
            source = resolve_path(row["source_path"])
            expected_source = row.get("source_sha256", "")
            if not source.is_file():
                mismatches.append(f"source:missing:{source}")
            else:
                current_source = sha256(source)
                if current_source != expected_source:
                    mismatches.append(f"source:sha256:{source}")

            try:
                fingerprint = json.loads(row["compile_fingerprint"])
            except (KeyError, json.JSONDecodeError):
                mismatches.append("compile_fingerprint:invalid")
                fingerprint = {}
            if fingerprint.get("source_path") != str(source.resolve()):
                mismatches.append("compile_fingerprint:source_path")
            if fingerprint.get("source_sha256") != expected_source:
                mismatches.append("compile_fingerprint:source_sha256")

            for dependency in fingerprint.get("source_dependencies", []):
                dep_path = resolve_path(str(dependency.get("path", "")))
                expected = str(dependency.get("sha256", ""))
                if not dep_path.is_file() or sha256(dep_path) != expected:
                    dependency_failures += 1
                    mismatches.append(f"dependency:{dep_path}")

            for label in ("compiler", "assembler", "maspsx"):
                record = fingerprint.get(label)
                if isinstance(record, dict):
                    before = len(mismatches)
                    check_fingerprint(record, label, mismatches)
                    if len(mismatches) != before:
                        toolchain_failures += 1

            if str(fingerprint.get("profile_id", "")) != row.get("profile_id", ""):
                mismatches.append("compile_fingerprint:profile_id")
            if list(fingerprint.get("flags", [])) != row.get("flags", "").split():
                mismatches.append("compile_fingerprint:flags")

            for artifact_label in ("compile_log", "assembly_path", "object_path"):
                artifact = resolve_path(row.get(artifact_label, ""))
                if not artifact.is_file():
                    artifact_failures += 1
                    mismatches.append(f"artifact:missing:{artifact_label}")
            if mismatches:
                artifact_failures += 1
            records.append({
                "function_key": row.get("function_key", ""),
                "profile_id": row.get("profile_id", ""),
                "reused": True,
                "valid": not mismatches,
                "mismatches": mismatches,
            })
    valid = reused_rows == 80 and not any(not bool(r["valid"]) for r in records)
    return {
        "schema": 1,
        "results_dir": str(results_dir),
        "status_files": len(status_paths),
        "rows_checked": rows_checked,
        "reused_rows": reused_rows,
        "expected_reused_rows": 80,
        "valid": valid,
        "artifact_failures": artifact_failures,
        "dependency_failures": dependency_failures,
        "toolchain_failures": toolchain_failures,
        "records": records,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--results-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = audit(args.results_dir.resolve())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({key: value for key, value in result.items() if key != "records"}, indent=2, sort_keys=True))
    if not result["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
