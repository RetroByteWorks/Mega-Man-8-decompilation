#!/usr/bin/env python3
"""Audit historical matches without copying original executable bytes.

The historical queue reports canonical instruction matches.  This audit adds
metadata-only raw object comparisons and distinguishes hand-authored C from
generated decompiler adaptations.  Target bytes are read from the external
paths in ``psx_raw_manifest.local.json`` and are never written to the tree.
"""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

from psx_raw import compare_object


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "reconstruction_pipeline"
RAW_MANIFEST = ROOT / "reconstruction" / "build" / "psx_raw_manifest.local.json"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def source_class(path: Path) -> tuple[str, str]:
    if not path.is_file():
        return "missing-source", "source path is missing"
    text = path.read_text(encoding="utf-8", errors="replace")
    if "Assembly-guided manual reconstruction" in text:
        return "manual-assembly-guided", "hand-authored from the target instruction sequence"
    if "Generated reconstruction candidate" in text:
        return "generated-export-adaptation", "derived from an existing decompiler export"
    return "unclassified", "source provenance marker is absent"


def main() -> int:
    results = read_csv(OUT / "historical_verification_results.csv")
    verified = [row for row in results if row.get("definitive_status") == "historically-verified-candidate"]
    profiles: dict[str, list[dict[str, str]]] = {}
    for path in sorted(OUT.glob("historical_historical_*_status.csv")):
        rows = read_csv(path)
        if rows:
            profiles[rows[0]["profile_id"]] = rows

    audit_rows: list[dict[str, object]] = []
    for key in {row["function_key"] for row in verified}:
        source = ROOT / next(
            row["source_path"]
            for rows in profiles.values()
            for row in rows
            if row["function_key"] == key
        )
        source_kind, source_reason = source_class(source)
        for profile_id, rows in sorted(profiles.items()):
            row = next(item for item in rows if item["function_key"] == key)
            raw: dict[str, object]
            object_path = ROOT / row["object_path"]
            if row.get("compile_returncode") == "0" and row.get("object_returncode") == "0" and object_path.is_file():
                raw = compare_object(
                    json.loads(RAW_MANIFEST.read_text(encoding="utf-8")),
                    row["module"],
                    row["address"],
                    int(row["target_instruction_count"]),
                    object_path,
                )
            else:
                raw = {"status": "blocked", "reason": "historical object was not produced"}
            raw_status = str(raw.get("status", "blocked"))
            source_mtime = source.stat().st_mtime if source.is_file() else 0
            object_mtime = object_path.stat().st_mtime if object_path.is_file() else 0
            current_source_object = bool(object_mtime and source_mtime and object_mtime >= source_mtime)
            audit_rows.append({
                "function_key": key,
                "module": row["module"],
                "address": row["address"],
                "profile_id": profile_id,
                "canonical_status": row.get("matching_status", ""),
                "compile_returncode": row.get("compile_returncode", ""),
                "object_returncode": row.get("object_returncode", ""),
                "raw_match_status": raw_status,
                "raw_mismatch_count": raw.get("mismatch_count", ""),
                "raw_relocation_count": raw.get("relocation_count", ""),
                "raw_unresolved_relocation_count": raw.get("unresolved_relocation_count", ""),
                "raw_target_sha256": raw.get("target_sha256", ""),
                "raw_candidate_sha256": raw.get("candidate_sha256", ""),
                "source_object_fresh": str(current_source_object).lower(),
                "source_path": str(source.relative_to(ROOT)),
                "source_class": source_kind,
                "source_class_reason": source_reason,
            })

    fields = [
        "function_key", "module", "address", "profile_id", "canonical_status",
        "compile_returncode", "object_returncode", "raw_match_status",
        "raw_mismatch_count", "raw_relocation_count", "raw_unresolved_relocation_count",
        "raw_target_sha256", "raw_candidate_sha256", "source_path", "source_class",
        "source_class_reason", "source_object_fresh",
    ]
    csv_path = OUT / "historical_verified_raw_audit.csv"
    write_csv(csv_path, audit_rows, fields)

    profile_summary = []
    for profile_id, rows in sorted(profiles.items()):
        failures = [row for row in rows if row.get("compile_returncode") != "0" or row.get("object_returncode") != "0"]
        profile_summary.append({
            "profile_id": profile_id,
            "comparisons": len(rows),
            "compile_ready": sum(row.get("compile_returncode") == "0" and row.get("object_returncode") == "0" for row in rows),
            "canonical_matches": sum(row.get("matching_status") == "matching" for row in rows),
            "failures": [
                {"function_key": row["function_key"], "compile_log": row.get("compile_log", "")}
                for row in failures
            ],
        })
    source_counts = Counter(row["source_class"] for row in audit_rows)
    raw_counts = Counter(row["raw_match_status"] for row in audit_rows)
    freshness_counts = Counter(row["source_object_fresh"] for row in audit_rows)
    report = {
        "schema": 1,
        "verified_function_count": len(verified),
        "profiles": profile_summary,
        "raw_comparisons": len(audit_rows),
        "raw_status_counts": dict(sorted(raw_counts.items())),
        "source_class_counts": dict(sorted(source_counts.items())),
        "all_verified_raw_exact": all(status in {"exact", "exact_with_relocations", "exact_with_resolved_relocations", "exact_with_unresolved_relocations"} for status in raw_counts),
        "source_object_freshness": dict(sorted(freshness_counts.items())),
        "raw_evidence_scope": "completed-queue object artifacts; current manual sources require a fresh historical recheck",
        "all_verified_sources_manual": source_counts == Counter({"manual-assembly-guided": len(audit_rows)}),
        "raw_policy": "metadata only; external target bytes are read in place and not copied",
    }
    (OUT / "historical_verified_audit.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"verified_functions": len(verified), "raw_comparisons": len(audit_rows), "raw_status_counts": dict(raw_counts), "source_class_counts": dict(source_counts)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
