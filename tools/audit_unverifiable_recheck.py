#!/usr/bin/env python3
"""Audit source provenance for an independently raw-audited recheck queue."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXACT = {"exact", "exact_with_relocations", "exact_with_resolved_relocations"}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig", errors="replace") as stream:
        return list(csv.DictReader(stream))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def resolve(value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else ROOT / path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=Path, required=True)
    parser.add_argument("--results-dir", type=Path, required=True)
    args = parser.parse_args()
    queue = read_csv(args.queue.resolve())
    queue_by_key = {row["function_key"]: row for row in queue}
    results = args.results_dir.resolve()
    audit = read_csv(results / "independent_sha_boundary_audit.csv")
    statuses = []
    for path in sorted((results / "profiles").glob("*/historical_status.csv")):
        statuses.extend(read_csv(path))

    rows: list[dict[str, object]] = []
    for status in statuses:
        key = status.get("function_key", "")
        queued = queue_by_key.get(key)
        issues: list[str] = []
        queued_source = queued.get("matrix_source_path", "") if queued else ""
        status_source = status.get("source_path", "")
        source = resolve(status_source) if status_source else Path("/") / "missing-source"
        if queued is None:
            issues.append("function-not-in-queue")
        if queued and status_source != queued_source:
            issues.append("status-source-disagrees-with-queue")
        if not source.is_file():
            issues.append("source-missing")
        current_sha = sha256(source) if source.is_file() else ""
        if current_sha and current_sha != status.get("source_sha256", ""):
            issues.append("source-sha256-changed")
        fingerprint = {}
        try:
            fingerprint = json.loads(status.get("compile_fingerprint", "{}"))
        except json.JSONDecodeError:
            issues.append("compile-fingerprint-invalid")
        fp_source = str(fingerprint.get("source_path", ""))
        if fp_source and Path(fp_source).resolve() != source.resolve():
            issues.append("fingerprint-source-path-disagrees")
        if fp_source and current_sha and str(fingerprint.get("source_sha256", "")) != current_sha:
            issues.append("fingerprint-source-sha256-disagrees")
        for dependency in fingerprint.get("source_dependencies", []) if isinstance(fingerprint.get("source_dependencies", []), list) else []:
            dependency_path = resolve(str(dependency.get("path", "")))
            if not dependency_path.is_file():
                issues.append(f"dependency-missing:{dependency_path}")
            elif sha256(dependency_path) != str(dependency.get("sha256", "")):
                issues.append(f"dependency-sha256-changed:{dependency_path}")
        rows.append({
            "function_key": key,
            "profile_id": status.get("profile_id", ""),
            "source_path": status_source,
            "queue_source_path": queued_source,
            "source_sha256_current": current_sha,
            "source_sha256_reported": status.get("source_sha256", ""),
            "provenance_ok": "true" if not issues else "false",
            "issues": ";".join(issues),
        })

    audit_by_key = {}
    for row in audit:
        if row.get("independent_raw_exact") == "true":
            audit_by_key.setdefault(row["function_key"], []).append(row)
    exact_keys = sorted(audit_by_key)
    exact_provenance = [row for row in rows if row["function_key"] in audit_by_key and row["profile_id"] == "gcc-2.7.2-psx-o2-g0" and row["provenance_ok"] == "true"]
    profile_counts = Counter(row["profile_id"] for row in rows)
    report = {
        "schema": 1,
        "queue": str(args.queue.resolve()),
        "results_dir": str(results),
        "queue_functions": len(queue),
        "status_rows": len(rows),
        "expected_status_rows": len(queue) * 4,
        "profile_counts": dict(sorted(profile_counts.items())),
        "provenance_ok_rows": sum(row["provenance_ok"] == "true" for row in rows),
        "provenance_failures": sum(row["provenance_ok"] != "true" for row in rows),
        "independent_exact_functions": len(exact_keys),
        "exact_functions_with_gcc272_provenance": len({row["function_key"] for row in exact_provenance}),
        "strict_source_provenance_ok": len(exact_keys) == len({row["function_key"] for row in exact_provenance}),
        "policy": "source and quoted dependency SHA-256 fingerprints must still match; source provenance is separate from raw-byte exactness",
    }
    output_csv = results / "source_provenance_audit.csv"
    with output_csv.open("w", newline="", encoding="utf-8") as stream:
        fields = list(rows[0]) if rows else ["function_key"]
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    (results / "source_provenance_audit.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["strict_source_provenance_ok"] and report["provenance_failures"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
