#!/usr/bin/env python3
"""Run the bounded PSXDecomp compatibility gate for Mega Man 8."""

from __future__ import annotations

import argparse
import csv
import json
import os
import subprocess
import sys
from pathlib import Path

from psx_probe import exe_header, overlay_rows, probe


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "reconstruction_pipeline"
BUILD = ROOT / "reconstruction" / "build"


def csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def run(command: list[str]) -> tuple[int, str]:
    result = subprocess.run(command, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return result.returncode, result.stdout


def make_raw_manifest(main: Path, overlay_dir: Path) -> Path:
    entry_path = ROOT / "reference" / "overlay_entry_points.csv"
    entries = csv_rows(entry_path)
    header = exe_header(main.read_bytes()[:0x800])
    modules = [{"module": "MAIN", "kind": "psx_exe", "path": str(main), "virtual_base": header["text_address"], "file_offset": "0x800"}]
    by_name = {row["file"].upper(): row for row in entries}
    for path in sorted(overlay_dir.glob("*.BIN")):
        entry = by_name.get(path.name.upper(), {})
        modules.append({"module": path.stem, "kind": "overlay", "path": str(path), "virtual_base": entry.get("load_base", "0x801d8000"), "file_offset": "0x0"})
    output = BUILD / "psx_raw_manifest.local.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({"schema": 1, "identity_policy": "module plus virtual address", "modules": modules}, indent=2) + "\n", encoding="utf-8")
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--main", type=Path, help="external SLUS_004.53; enables the raw lane")
    parser.add_argument("--overlay-dir", type=Path, help="external OVL directory; enables the raw lane")
    args = parser.parse_args()
    report: dict[str, object] = {
        "tool": "integration_gate",
        "schema": 2,
        "campaign_authorized": False,
        "modern_campaign_authorized": False,
        "historical_verification_authorized": False,
        "checks": [],
    }
    raw_manifest = None
    if args.main and args.overlay_dir:
        probe_args = argparse.Namespace(main=str(args.main), overlay_dir=str(args.overlay_dir), entry_csv=str(ROOT / "reference" / "overlay_entry_points.csv"), classification=str(ROOT / "reference" / "function_classification.csv"))
        probe_report = probe(probe_args)
        (OUT / "psx_probe.json").write_text(json.dumps(probe_report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        raw_manifest = make_raw_manifest(args.main, args.overlay_dir)
        report["probe"] = {"pc0": probe_report["main"]["header"]["pc0"], "gp0": probe_report["main"]["header"]["gp0"], "psyq_stamps": len(probe_report["main"]["psyq_stamps"]), "sdk_classified": probe_report["sdk_evidence"].get("total_sdk_classified", 0), "overlays": len(probe_report["overlays"])}
        report["checks"].append({"name": "overlay_identity", "passed": len(probe_report["overlays"]) == 15, "detail": "15 modules at shared load base are kept separate"})
    else:
        report["checks"].append({"name": "raw_inputs", "passed": False, "detail": "external main and overlay paths not supplied; raw lane not run"})

    command = [sys.executable, str(ROOT / "tools" / "reconstruct_pipeline.py"), "--manifest", str(OUT / "pilot10_manifest.csv"), "--source-root", str(ROOT / "reconstruction" / "candidates"), "--compare"]
    if raw_manifest:
        command += ["--raw-manifest", str(raw_manifest)]
    code, output = run(command)
    (BUILD / "integration_gate_reconstruct.log").write_text(output, encoding="utf-8")
    correction_code, correction_output = run([sys.executable, str(ROOT / "tools" / "mismatch_correction.py")])
    report["mismatch_correction"] = {"exit": correction_code, "output": correction_output.strip()}
    statuses = csv_rows(OUT / "pilot10_status.csv") if (OUT / "pilot10_status.csv").is_file() else []
    families = csv_rows(OUT / "pilot10_family_tests.csv") if (OUT / "pilot10_family_tests.csv").is_file() else []
    canonical_pass = len(statuses) == 10 and all(row.get("matching_status") == "matching" for row in statuses)
    family_pass = len(families) == 9 and all(row.get("exact_match") == "true" for row in families)
    report["checks"].extend([
        {"name": "pilot10_canonical", "passed": canonical_pass, "detail": f"{sum(row.get('matching_status') == 'matching' for row in statuses)}/{len(statuses)} exact"},
        {"name": "family9", "passed": family_pass, "detail": f"{sum(row.get('exact_match') == 'true' for row in families)}/{len(families)} exact"},
        {"name": "modern_pipeline_exit", "passed": code == 0, "detail": f"exit {code}"},
    ])
    raw_statuses = {row.get("raw_match_status", "not-run") for row in statuses}
    report["raw"] = {"statuses": sorted(raw_statuses), "matches": sum(row.get("raw_match_status") in {"exact", "exact_with_relocations", "exact_with_resolved_relocations"} for row in statuses), "unresolved_relocations": sum(int(row.get("raw_unresolved_relocation_count", 0) or 0) for row in statuses)}
    matrix_code, matrix_output = run([sys.executable, str(ROOT / "tools" / "compiler_matrix.py")])
    historical_matrix_code, historical_matrix_output = run([
        sys.executable,
        str(ROOT / "tools" / "run_historical_matrix.py"),
        "--skip-manifest",
    ])
    matrix_report_code, matrix_report_output = run([sys.executable, str(ROOT / "tools" / "matrix_report.py")])
    ledger_code, ledger_output = run([sys.executable, str(ROOT / "tools" / "reconstruction_ledger.py"), "init"])
    report["matrix"] = {"exit": matrix_code, "output": matrix_output.strip()}
    report["historical_matrix"] = {"exit": historical_matrix_code, "output": historical_matrix_output.strip()}
    runtime_report = OUT / "historical_runtime.json"
    if runtime_report.is_file():
        report["historical_runtime"] = json.loads(runtime_report.read_text(encoding="utf-8"))
    report["matrix_report"] = {"exit": matrix_report_code, "output": matrix_report_output.strip()}
    report["ledger"] = {"exit": ledger_code, "output": ledger_output.strip()}
    matrix_rows = csv_rows(OUT / "compiler_matrix_status.csv") if (OUT / "compiler_matrix_status.csv").is_file() else []
    historical_ready = any(row.get("role") == "historical-candidate" and row.get("status") == "ready" for row in matrix_rows)
    report["checks"].append({"name": "historical_lane", "passed": historical_ready, "detail": "at least one old-GCC candidate plus maspsx is discoverable" if historical_ready else "old-GCC/maspsx local lane is not installed"})
    matrix_results = csv_rows(OUT / "compiler_matrix_results.csv") if (OUT / "compiler_matrix_results.csv").is_file() else []
    matrix30 = [row for row in matrix_results if row.get("scope") == "matrix30"]
    representative = [row for row in matrix30 if row.get("functions") == "30"]
    representative_compile_ok = sum(int(row.get("compile_ok", 0)) >= 30 for row in representative)
    matrix_complete = historical_matrix_code == 0 and len(representative) >= 4 and representative_compile_ok == len(representative)
    historical_matrix_check = {"name": "historical_matrix30", "passed": matrix_complete, "detail": f"{len(representative)} profiles ran; 30-function compile gate {'passed' if matrix_complete else 'not passed'}"}
    report["checks"].append(historical_matrix_check)

    modern_names = {"overlay_identity", "pilot10_canonical", "family9", "modern_pipeline_exit"}
    modern_checks = [check for check in report["checks"] if check["name"] in modern_names]
    modern_authorized = bool(modern_checks) and all(check["passed"] for check in modern_checks)
    historical_names = {"historical_lane", "historical_matrix30"}
    historical_checks = [check for check in report["checks"] if check["name"] in historical_names]
    historical_authorized = bool(historical_checks) and all(check["passed"] for check in historical_checks)
    report["modern_campaign_authorized"] = modern_authorized
    report["historical_verification_authorized"] = historical_authorized
    # Keep the original field as a compatibility alias for callers that only
    # understand one gate. New campaign code must use the explicit modern key.
    report["campaign_authorized"] = modern_authorized
    if modern_authorized and historical_authorized:
        report["decision"] = "PASS: modern campaign and historical verification gates passed"
    elif modern_authorized:
        report["decision"] = "PASS: modern campaign authorized; historical verification remains pending"
    else:
        report["decision"] = "BLOCKED: modern campaign prerequisites are not satisfied"
    output_path = OUT / "integration_status.json"
    output_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"decision": report["decision"], "modern_campaign_authorized": modern_authorized, "historical_verification_authorized": historical_authorized, "pilot10": f"{sum(row.get('matching_status') == 'matching' for row in statuses)}/{len(statuses)}", "family9": f"{sum(row.get('exact_match') == 'true' for row in families)}/{len(families)}", "raw_statuses": sorted(raw_statuses), "output": str(output_path.relative_to(ROOT))}, indent=2))
    return 0 if modern_authorized else 1


if __name__ == "__main__":
    raise SystemExit(main())
