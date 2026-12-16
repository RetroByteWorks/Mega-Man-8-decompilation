#!/usr/bin/env python3
"""Import completed profile reports into an incremental queue status view."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RAW_EXACT_STATUSES = {
    "exact",
    "exact_with_relocations",
    "exact_with_resolved_relocations",
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=Path, required=True)
    parser.add_argument("--results-dir", type=Path, required=True)
    parser.add_argument("--output-queue", type=Path, help="completed queue view; defaults to <queue>_completed.csv")
    args = parser.parse_args()

    queue_path = args.queue.resolve()
    results_dir = args.results_dir.resolve()
    queue_rows = read_csv(queue_path)
    profile_paths = sorted((results_dir / "profiles").glob("*/historical_status.csv"))
    profile_rows: dict[str, list[dict[str, str]]] = {}
    for path in profile_paths:
        rows = read_csv(path)
        if rows:
            profile_rows[rows[0]["profile_id"]] = rows

    by_key: dict[str, list[tuple[str, dict[str, str]]]] = {}
    for profile_id, rows in profile_rows.items():
        for row in rows:
            by_key.setdefault(row["function_key"], []).append((profile_id, row))

    output_rows = []
    for queued in queue_rows:
        observations = by_key.get(queued["function_key"], [])
        canonical_matching = [profile_id for profile_id, row in observations if row.get("matching_status") == "matching"]
        raw_matching = [profile_id for profile_id, row in observations if row.get("raw_match_status") in RAW_EXACT_STATUSES and row.get("raw_unresolved_relocation_count", "0") in {"", "0"}]
        ready = [profile_id for profile_id, row in observations if row.get("compile_returncode") == "0" and row.get("object_returncode") == "0"]
        compile_failed = [profile_id for profile_id, row in observations if row.get("compile_returncode") not in {"0", ""}]
        object_failed = [profile_id for profile_id, row in observations if row.get("compile_returncode") == "0" and row.get("object_returncode") not in {"0", ""}]
        row = dict(queued)
        row.update({
            "historical_status": "profile-raw-matching" if raw_matching else "profile-matching" if canonical_matching else "profile-nonmatching" if ready else "source-compile-failed" if compile_failed else "object-compile-failed" if object_failed else "missing-profile-result",
            "definitive_status": "historically-verified-candidate" if raw_matching else "not-historically-verified",
            "historical_matching_profiles": ";".join(canonical_matching),
            "historical_canonical_matching_profiles": ";".join(canonical_matching),
            "historical_raw_matching_profiles": ";".join(raw_matching),
            "historical_compile_ready_profiles": ";".join(ready),
            "historical_failure_profiles": ";".join(compile_failed + object_failed),
            "historical_failure_class": "source-compile-failure" if compile_failed else "object-compile-failure" if object_failed else "",
        })
        output_rows.append(row)

    queue_fields = list(queue_rows[0]) if queue_rows else []
    for field in ("historical_matching_profiles", "historical_canonical_matching_profiles", "historical_raw_matching_profiles", "historical_compile_ready_profiles", "historical_failure_profiles", "historical_failure_class"):
        if field not in queue_fields:
            queue_fields.append(field)
    completed_queue = (args.output_queue or queue_path.with_name(queue_path.stem + "_completed.csv")).resolve()
    write_csv(completed_queue, output_rows, queue_fields)

    summary_rows = []
    for row in output_rows:
        summary_rows.append({
            "function_key": row.get("function_key", ""),
            "module": row.get("module", ""),
            "address": row.get("address", ""),
            "source": row.get("source", ""),
            "matrix_source_path": row.get("matrix_source_path", ""),
            "source_provenance": row.get("source_provenance", row.get("matrix_source_type", "")),
            "family_id": row.get("family_id", ""),
            "modern_canonical_status": row.get("modern_canonical_status", ""),
            "modern_raw_status": row.get("modern_raw_status", ""),
            "historical_status": row.get("historical_status", ""),
            "historical_matching_profiles": row.get("historical_matching_profiles", ""),
            "historical_canonical_matching_profiles": row.get("historical_canonical_matching_profiles", ""),
            "historical_raw_matching_profiles": row.get("historical_raw_matching_profiles", ""),
            "historical_compile_ready_profiles": row.get("historical_compile_ready_profiles", ""),
            "historical_failure_profiles": row.get("historical_failure_profiles", ""),
            "historical_failure_class": row.get("historical_failure_class", ""),
            "definitive_status": row.get("definitive_status", ""),
        })
    summary_path = results_dir / "historical_verification_results.csv"
    write_csv(summary_path, summary_rows, [
        "function_key", "module", "address", "source", "matrix_source_path", "source_provenance", "family_id",
        "modern_canonical_status", "modern_raw_status", "historical_status", "historical_matching_profiles",
        "historical_canonical_matching_profiles", "historical_raw_matching_profiles", "historical_compile_ready_profiles", "historical_failure_profiles", "historical_failure_class", "definitive_status",
    ])

    metrics_path = results_dir / "run_metrics.json"
    metrics = json.loads(metrics_path.read_text(encoding="utf-8")) if metrics_path.is_file() else {}
    complete_profile_failures = sum(1 for rows in profile_rows.values() if len(rows) != len(queue_rows))
    classified_compile_failures = sum(1 for rows in profile_rows.values() for row in rows if row.get("compile_returncode") not in {"0", ""})
    classified_object_failures = sum(1 for rows in profile_rows.values() for row in rows if row.get("compile_returncode") == "0" and row.get("object_returncode") not in {"0", ""})
    import_report = {
        "queue": str(queue_path),
        "results_dir": str(results_dir),
        "completed_queue": str(completed_queue),
        "functions": len(output_rows),
        "historically_verified": sum(row["definitive_status"] == "historically-verified-candidate" for row in output_rows),
        "historical_canonical_matches": sum(bool(row.get("historical_canonical_matching_profiles")) for row in output_rows),
        "historical_raw_matches": sum(bool(row.get("historical_raw_matching_profiles")) for row in output_rows),
        "historical_status_counts": dict(sorted(Counter(row.get("historical_status", "") for row in output_rows).items())),
        "profile_count": len(profile_rows),
        "profile_failures": complete_profile_failures,
        "compile_failures": classified_compile_failures,
        "object_failures": classified_object_failures,
        "unique_source_compile_failures": sorted({row["function_key"] for rows in profile_rows.values() for row in rows if row.get("compile_returncode") not in {"0", ""}}),
        "elapsed_seconds": metrics.get("elapsed_seconds", ""),
        "throughput_functions_per_second": (len(output_rows) / float(metrics["elapsed_seconds"]) if metrics.get("elapsed_seconds") else ""),
        "preserves_profile_reports": True,
    }
    (results_dir / "historical_import.json").write_text(json.dumps(import_report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(import_report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
