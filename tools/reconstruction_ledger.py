#!/usr/bin/env python3
"""Maintain metadata-only campaign, bank, retry, blocker, and progress ledgers."""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "analysis" / "reconstruction_pipeline" / "ledger"


def read(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def init(manifest: Path) -> None:
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    source_rows = read(manifest)
    gate_path = ROOT / "analysis" / "reconstruction_pipeline" / "integration_status.json"
    gate = json.loads(gate_path.read_text(encoding="utf-8")) if gate_path.is_file() else {}
    modern_authorized = gate.get("modern_campaign_authorized", gate.get("campaign_authorized")) is True
    status_rows = {row["function_key"]: row for row in read(ROOT / "analysis" / "reconstruction_pipeline" / "pilot10_status.csv")} if (ROOT / "analysis" / "reconstruction_pipeline" / "pilot10_status.csv").is_file() else {}
    functions = []
    for row in source_rows:
        observed = status_rows.get(row["function_key"], {})
        matching = observed.get("matching_status", "")
        functions.append({
            "function_key": row["function_key"],
            "module": row["module"],
            "address": row["address"],
            "family_id": row.get("family_id", ""),
            "bank": row["module"],
            "wave": "pilot10",
            "status": "matching" if matching == "matching" else "queued",
            "attempts": 1 if observed else 0,
            "retry_reason": "" if matching == "matching" else "",
            "blocker": "",
            "fallback_mode": "none",
            "canonical_status": matching,
            "raw_status": observed.get("raw_match_status", ""),
            "updated_utc": now,
        })
    write(LEDGER / "functions.csv", functions, ["function_key", "module", "address", "family_id", "bank", "wave", "status", "attempts", "retry_reason", "blocker", "fallback_mode", "canonical_status", "raw_status", "updated_utc"])
    base_waves = [
        {"wave": "pilot10", "scope": "10 existing pilot functions", "status": "verified-by-modern-lane", "gate": "canonical and family regression"},
        {"wave": "matrix-additional", "scope": "20 representative nontrivial functions plus compile-only stubs", "status": "compile-gate-covered", "gate": "historical profiles and source-stub provenance"},
        {"wave": "top100", "scope": "100 reconstruction candidates", "status": "modern-campaign-authorized" if modern_authorized else "locked", "gate": "modern campaign gate; historical verification required for definitive status" if modern_authorized else "modern integration gate must pass first"},
    ]
    existing_waves = read(LEDGER / "waves.csv") if (LEDGER / "waves.csv").is_file() else []
    preserved_waves = [row for row in existing_waves if row.get("wave") not in {"pilot10", "matrix-additional", "top100"}]
    write(LEDGER / "waves.csv", base_waves + preserved_waves, ["wave", "scope", "status", "gate"])
    write(LEDGER / "blockers.csv", [
        {"id": "HISTORICAL_TOOLCHAIN", "severity": "high", "status": "resolved", "owner": "integration", "description": "Old GCC 2.95.2/2.8.1/2.8.0/2.7.2 PSX assets, maspsx, and splat64 are installed and verified locally."},
        {"id": "HISTORICAL_RUNTIME", "severity": "high", "status": "open", "owner": "integration", "description": "Fresh old-GCC invocations are terminated by the current WSL host with SIGSYS on compat syscall 384 before assembly output; prior successful pilot artifacts remain preserved as historical evidence."},
        {"id": "COMPILER_IDENTIFICATION", "severity": "high", "status": "open", "owner": "integration", "description": "Baseline historical profiles tie at 5/10 canonical pilot matches; exact raw bytes on simple functions do not identify the original compiler."},
        {"id": "MATRIX_SOURCES", "severity": "high", "status": "resolved", "owner": "integration", "description": "The bounded 20-row matrix uses traceable compile-only stubs; original Ghidra exports remain read-only evidence and are not counted as reconstructed C."},
        {"id": "EXPORTED_SOURCE_SEMANTICS", "severity": "high", "status": "open", "owner": "reconstruction", "description": "The 20 exported-reference functions still need real candidate C and dependency recovery; compile-only matrix stubs provide no semantic or compiler-identification evidence."},
        {"id": "INTEGRATION_GATE", "severity": "high", "status": "resolved" if modern_authorized else "pending", "owner": "integration", "description": "Modern campaign gate is authorized; historical compiler verification remains a separate final-status requirement." if modern_authorized else "Do not begin the top100 campaign until the modern reconstruction gate passes."},
    ], ["id", "severity", "status", "owner", "description"])
    print(f"initialized {len(functions)} function ledger rows under {LEDGER.relative_to(ROOT)}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    init_parser = sub.add_parser("init")
    init_parser.add_argument("--manifest", type=Path, default=ROOT / "analysis" / "reconstruction_pipeline" / "pilot10_manifest.csv")
    args = parser.parse_args()
    if args.command == "init":
        init(args.manifest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
