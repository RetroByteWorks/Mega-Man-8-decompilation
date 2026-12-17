#!/usr/bin/env python3
"""Classify the bounded verified-family expansion without promoting rows."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "reconstruction_pipeline" / "verified_family_expansion_001"
STATUS = OUT / "verified_family_expansion_001_status.csv"
RAW = ROOT / "reconstruction" / "build" / "raw" / "verified_family_expansion_001" / "modern-gcc-12.4.0"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    fields = list(rows[0])
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def raw_path(function_key: str) -> Path:
    return RAW / (function_key.replace(":", "__") + ".json")


def main() -> int:
    rows = read_csv(STATUS)
    audit = []
    for row in rows:
        raw = json.loads(raw_path(row["function_key"]).read_text(encoding="utf-8"))
        target_count = int(row["target_instruction_count"])
        raw_count = int(raw["instruction_count"])
        boundary_ok = target_count == raw_count and target_count > 0
        mismatch = int(raw["mismatch_count"])
        if not boundary_ok:
            reason = "boundary evidence incomplete: raw target instruction count does not equal authoritative target assembly count"
            classification = "boundary-failure"
        elif int(raw["unresolved_relocation_count"]) != 0:
            reason = "relocation-failure: unresolved relocation remains"
            classification = "relocation-failure"
        elif raw["target_sha256"] == raw["candidate_sha256"] and mismatch == 0:
            reason = "exact raw match; promotion still requires historical profile and independent audit"
            classification = "exact-awaiting-history"
        else:
            reason = (
                f"genuine code-generation mismatch: authoritative target boundary {target_count} instructions; "
                f"modern candidate emitted {row['candidate_instruction_count']}; strict raw mismatch words={mismatch}; "
                f"register_allocation_match={row['register_allocation_match']}; delay_slot_match={row['branch_delay_slot_match']}; "
                f"stack_frame_match={row['stack_frame_match']}"
            )
            classification = "genuine-codegen-mismatch"
        audit.append({
            "function_key": row["function_key"],
            "family_id": row["family_id"],
            "target_instruction_count": str(target_count),
            "candidate_instruction_count": row["candidate_instruction_count"],
            "independent_boundary_status": "qualified" if boundary_ok else "failed",
            "target_sha256": raw["target_sha256"],
            "candidate_sha256": raw["candidate_sha256"],
            "sha256_status": "equal" if raw["target_sha256"] == raw["candidate_sha256"] else "different",
            "raw_status": raw["status"],
            "raw_mismatch_count": str(mismatch),
            "relocation_count": str(raw["relocation_count"]),
            "resolved_relocation_count": str(raw["resolved_relocation_count"]),
            "unresolved_relocation_count": str(raw["unresolved_relocation_count"]),
            "classification": classification,
            "failure_reason": reason,
        })
    write_csv(OUT / "verified_family_expansion_001_audit.csv", audit)
    summary = {
        "functions": len(audit),
        "boundary_qualified": sum(row["independent_boundary_status"] == "qualified" for row in audit),
        "boundary_failures": sum(row["independent_boundary_status"] != "qualified" for row in audit),
        "genuine_codegen_mismatches": sum(row["classification"] == "genuine-codegen-mismatch" for row in audit),
        "raw_exact": sum(row["raw_status"] == "exact" for row in audit),
        "sha256_equal": sum(row["sha256_status"] == "equal" for row in audit),
        "unresolved_relocations": sum(int(row["unresolved_relocation_count"]) != 0 for row in audit),
        "promoted": 0,
        "ledger_baseline_preserved": 413,
    }
    (OUT / "verified_family_expansion_001_audit.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
