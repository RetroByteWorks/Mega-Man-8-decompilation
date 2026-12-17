#!/usr/bin/env python3
"""Run queued modern candidates through historical profiles when available.

This command is intentionally separate from the modern reconstruction
campaign.  In the Codex sandbox it performs the historical runtime preflight
and exits without modifying the queue when the host blocks the old binaries;
the same command can be run in an approved external environment.
"""

from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

from run_historical_matrix import profiles, runtime_preflight


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "reconstruction_pipeline"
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


def default_results_dir(queue: Path) -> Path:
    """Keep every queue run in its own namespace, including the full queue."""
    return OUT / "historical_runs" / queue.stem


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--queue", type=Path, required=True,
        help="explicit queue CSV; refusing an implicit default prevents accidental full-queue reruns",
    )
    parser.add_argument(
        "--source-root",
        type=Path,
        default=ROOT / "reconstruction" / "campaign_candidates",
        help="root used for queued sources when matrix_source_path is absent",
    )
    parser.add_argument("--results-dir", type=Path, help="isolated output directory for this queue run")
    parser.add_argument("--raw-manifest", type=Path, default=ROOT / "reconstruction" / "build" / "psx_raw_manifest.local.json")
    parser.add_argument("--workers", type=int, default=1, help="bounded compiler workers per historical profile")
    parser.add_argument("--reuse", action="store_true", help="reuse unchanged sources with matching toolchain fingerprints")
    parser.add_argument("--resolve-symbols", action="store_true", help="opt-in relocation comparison using address-suffixed or manifest-mapped symbols")
    parser.add_argument("--dry-run", action="store_true", help="validate selection and print the planned commands")
    args = parser.parse_args()
    queue = args.queue.resolve()
    if not queue.is_file():
        print(f"historical queue unavailable: {queue}")
        return 2
    rows = read_csv(queue)
    if not rows:
        print(f"historical queue is empty: {queue}")
        return 2
    results_dir = (args.results_dir or default_results_dir(queue)).resolve()
    if results_dir == OUT.resolve():
        print("refusing to write historical queue results directly into the shared report directory; use --results-dir")
        return 2
    results_dir.mkdir(parents=True, exist_ok=True)
    source_root = args.source_root.resolve()
    workers = max(1, args.workers)
    compatibility_path = results_dir / "historical_compatibility.json"
    compatibility = subprocess.run([
        sys.executable,
        str(ROOT / "tools" / "check_historical_compatibility.py"),
        "--queue", str(queue),
        "--source-root", str(source_root),
        "--output", str(compatibility_path),
    ], cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(compatibility.stdout, end="")
    if compatibility.returncode != 0:
        print(f"historical compatibility check failed; no compiler profiles run ({compatibility_path})")
        return 2
    planned = []
    for profile in profiles():
        profile_id = str(profile["id"])
        profile_dir = results_dir / "profiles" / profile_id
        planned.append({
            "profile_id": profile_id,
            "status": str(profile_dir / "historical_status.csv"),
            "build_root": str(results_dir / "build" / profile_id),
        })
    plan = {
        "queue": str(queue),
        "source_root": str(source_root),
        "results_dir": str(results_dir),
        "functions": len(rows),
        "workers": workers,
        "reuse": args.reuse,
        "resolve_symbols": args.resolve_symbols,
        "profiles": planned,
    }
    (results_dir / "run_plan.json").write_text(json.dumps(plan, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if args.dry_run:
        print(json.dumps(plan, indent=2, sort_keys=True))
        return 0
    preflight = runtime_preflight()
    (results_dir / "historical_runtime.json").write_text(json.dumps(preflight, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if preflight["status"] != "ready":
        print(f"historical queue not run: host runtime blocked; queue preserved ({queue})")
        return 2
    toolchain_preflight_path = results_dir / "historical_toolchain_preflight.json"
    toolchain_preflight = subprocess.run([
        sys.executable,
        str(ROOT / "tools" / "historical_toolchain_preflight.py"),
        "--output", str(toolchain_preflight_path),
    ], cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(toolchain_preflight.stdout, end="")
    if toolchain_preflight.returncode != 0:
        print(f"historical queue not run: toolchain preflight failed; queue preserved ({queue})")
        return 2

    run_started = time.perf_counter()
    results_by_profile: dict[str, list[dict[str, str]]] = {}
    profile_failures = 0
    compile_failures = 0
    object_failures = 0
    profile_reports = []
    for profile in profiles():
        profile_id = str(profile["id"])
        profile_dir = results_dir / "profiles" / profile_id
        build_root = results_dir / "build" / profile_id
        raw_root = results_dir / "raw"
        command = [
            sys.executable,
            str(ROOT / "tools" / "reconstruct_pipeline.py"),
            "--manifest", str(queue),
            "--source-root", str(args.source_root.resolve()),
            "--profile", profile_id,
            "--campaign",
            "--compare",
            "--output-prefix", "historical",
            "--output-dir", str(profile_dir),
            "--raw-root", str(raw_root),
            "--raw-manifest", str(args.raw_manifest.resolve()),
            "--build-root", str(build_root),
            "--workers", str(workers),
        ]
        if args.resolve_symbols:
            command.append("--resolve-symbols")
        if args.reuse:
            command.append("--reuse")
        profile_started = time.perf_counter()
        result = subprocess.run(command, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        print(f"=== {profile_id} ===")
        print(result.stdout, end="")
        status_path = profile_dir / "historical_status.csv"
        profile_rows = read_csv(status_path) if status_path.is_file() else []
        results_by_profile[profile_id] = profile_rows
        compile_ready = sum(row.get("compile_returncode") == "0" and row.get("object_returncode") == "0" for row in profile_rows)
        profile_compile_failures = sum(row.get("compile_returncode") != "0" for row in profile_rows)
        profile_object_failures = sum(row.get("compile_returncode") == "0" and row.get("object_returncode") != "0" for row in profile_rows)
        metrics_path = profile_dir / "historical_metrics.json"
        profile_metrics = json.loads(metrics_path.read_text(encoding="utf-8")) if metrics_path.is_file() else {}
        report_complete = len(profile_rows) == len(rows) and bool(metrics_path.is_file())
        profile_reports.append({"profile_id": profile_id, "pipeline_exit": result.returncode, "rows": len(profile_rows), "compile_ready": compile_ready, "expected": len(rows), "compile_failures": profile_compile_failures, "object_failures": profile_object_failures, "report_complete": report_complete, "elapsed_seconds": round(time.perf_counter() - profile_started, 6), "pipeline_metrics": profile_metrics})
        compile_failures += profile_compile_failures
        object_failures += profile_object_failures
        if not report_complete:
            profile_failures += 1

    by_key: dict[str, list[tuple[str, dict[str, str]]]] = {}
    for profile_id, profile_rows in results_by_profile.items():
        for row in profile_rows:
            by_key.setdefault(row["function_key"], []).append((profile_id, row))
    summary = []
    for queued in rows:
        observations = by_key.get(queued["function_key"], [])
        canonical_matching_profiles = [profile_id for profile_id, row in observations if row.get("matching_status") == "matching"]
        raw_matching_profiles = [profile_id for profile_id, row in observations if row.get("raw_match_status") in RAW_EXACT_STATUSES and row.get("raw_unresolved_relocation_count", "0") in {"", "0"}]
        ready_profiles = [profile_id for profile_id, row in observations if row.get("compile_returncode") == "0" and row.get("object_returncode") == "0"]
        compile_failed_profiles = [profile_id for profile_id, row in observations if row.get("compile_returncode") not in {"0", ""}]
        object_failed_profiles = [profile_id for profile_id, row in observations if row.get("compile_returncode") == "0" and row.get("object_returncode") not in {"0", ""}]
        summary.append({
            "function_key": queued["function_key"],
            "module": queued["module"],
            "address": queued["address"],
            "source": queued.get("source", ""),
            "matrix_source_path": queued.get("matrix_source_path", ""),
            "source_provenance": queued.get("source_provenance", queued.get("matrix_source_type", "")),
            "family_id": queued.get("family_id", ""),
            "modern_canonical_status": queued.get("modern_canonical_status", queued.get("modern_status", "")),
            "modern_raw_status": queued.get("modern_raw_status", ""),
            "historical_status": "profile-raw-matching" if raw_matching_profiles else "profile-matching" if canonical_matching_profiles else "profile-nonmatching" if ready_profiles else "source-compile-failed" if compile_failed_profiles else "object-compile-failed" if object_failed_profiles else "missing-profile-result",
            "historical_compile_ready_profiles": ";".join(ready_profiles),
            "historical_failure_profiles": ";".join(compile_failed_profiles + object_failed_profiles),
            "historical_failure_class": "source-compile-failure" if compile_failed_profiles else "object-compile-failure" if object_failed_profiles else "",
            "historical_matching_profiles": ";".join(canonical_matching_profiles),
            "historical_canonical_matching_profiles": ";".join(canonical_matching_profiles),
            "historical_raw_matching_profiles": ";".join(raw_matching_profiles),
            "definitive_status": "historically-verified-candidate" if raw_matching_profiles else "not-historically-verified",
        })
    summary_path = results_dir / "historical_verification_results.csv"
    write_csv(summary_path, summary, [
        "function_key", "module", "address", "source", "matrix_source_path", "source_provenance", "family_id",
        "modern_canonical_status", "modern_raw_status", "historical_status",
        "historical_matching_profiles", "historical_canonical_matching_profiles", "historical_raw_matching_profiles", "historical_compile_ready_profiles", "historical_failure_profiles", "historical_failure_class", "definitive_status",
    ])
    run_elapsed = time.perf_counter() - run_started
    canonical_verified = sum(bool(row["historical_canonical_matching_profiles"]) for row in summary)
    raw_verified = sum(bool(row["historical_raw_matching_profiles"]) for row in summary)
    historical_status_counts = dict(sorted(Counter(row["historical_status"] for row in summary).items()))
    print(json.dumps({
        "queue": str(queue.relative_to(ROOT)) if queue.is_relative_to(ROOT) else str(queue),
        "profiles": len(results_by_profile),
        "functions": len(rows),
        "historically_verified": sum(row["definitive_status"] == "historically-verified-candidate" for row in summary),
        "historical_canonical_matches": canonical_verified,
        "historical_raw_matches": raw_verified,
        "historical_status_counts": historical_status_counts,
        "profile_reports": profile_reports,
        "summary": str(summary_path.relative_to(ROOT)) if summary_path.is_relative_to(ROOT) else str(summary_path),
        "profile_failures": profile_failures,
        "compile_failures": compile_failures,
        "object_failures": object_failures,
        "workers": workers,
        "reuse": args.reuse,
        "resolve_symbols": args.resolve_symbols,
        "elapsed_seconds": round(run_elapsed, 6),
        "functions_per_second": round(len(rows) / run_elapsed, 6) if run_elapsed else 0.0,
    }, indent=2))
    run_metrics = {
        "queue": str(queue),
        "results_dir": str(results_dir),
        "functions": len(rows),
        "workers": workers,
        "reuse": args.reuse,
        "profile_reports": profile_reports,
        "profile_failures": profile_failures,
        "compile_failures": compile_failures,
        "object_failures": object_failures,
        "historical_canonical_matches": canonical_verified,
        "historical_raw_matches": raw_verified,
        "historical_status_counts": historical_status_counts,
        "elapsed_seconds": round(run_elapsed, 6),
    }
    (results_dir / "run_metrics.json").write_text(json.dumps(run_metrics, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 1 if (profile_failures or compile_failures or object_failures) else 0


if __name__ == "__main__":
    raise SystemExit(main())
