#!/usr/bin/env python3
"""Independently audit every object in one completed historical queue.

This is intentionally separate from the queue importer: it checks queue
identity, target assembly boundaries, object section boundaries, external
target SHA-256 values, candidate text SHA-256 values, and relocation-resolved
raw words for every profile row.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path

from psx_raw import (
    candidate_text,
    module_map,
    number,
    read_manifest,
    relocated_word,
    section_table,
    sha256_bytes,
    symbols,
    target_bytes,
)


ROOT = Path(__file__).resolve().parents[1]
RAW_EXACT_STATUSES = {"exact", "exact_with_relocations", "exact_with_resolved_relocations"}
INSTRUCTION_LINE = re.compile(r"^\s*[0-9a-fA-F]{8}\s+")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def target_assembly(row: dict[str, str]) -> Path:
    address = row["address"].lower().removeprefix("0x")
    # Module identity is authoritative.  Some older/generated queues carry a
    # generic source label for MAIN rows; never route those through an overlay
    # namespace merely because the source label is imprecise.
    if row.get("module", "").upper() == "MAIN" or row.get("source") == "main":
        return ROOT / "exports" / "asm" / f"{address}.asm"
    return ROOT / "overlay_exports-production" / row["module"] / "asm" / f"{address}.asm"


def assembly_boundary(path: Path) -> int:
    return sum(bool(INSTRUCTION_LINE.match(line)) for line in path.read_text(encoding="utf-8", errors="ignore").splitlines())


def candidate_function_size(path: Path, address: str) -> int:
    """Return the exact FUNC symbol size, excluding section alignment padding."""
    data = path.read_bytes()
    sections, _ = section_table(data)
    target_name = f"fun_{address.lower().removeprefix('0x')}"
    for row in symbols(data, sections).values():
        if str(row.get("name", "")).lower() == target_name:
            size = int(row.get("size", 0))
            if size <= 0 or size % 4:
                raise ValueError(f"invalid function symbol size for {target_name}: {size}")
            return size
    raise ValueError(f"function symbol not found: {target_name}")


def compare_words(target: bytes, candidate: bytes, relocations: list[dict[str, object]], resolve_symbols: bool) -> tuple[int, int, int]:
    by_offset = {int(row["offset"]): row for row in relocations}
    mismatches = 0
    for offset in range(0, len(target), 4):
        target_word = int.from_bytes(target[offset:offset + 4], "little")
        candidate_word = int.from_bytes(candidate[offset:offset + 4], "little")
        relocation = by_offset.get(offset)
        resolved = relocated_word(candidate_word, relocation) if resolve_symbols and relocation else None
        mask = 0xFFFFFFFF if resolved is not None else int(str(relocation.get("mask", "0xffffffff")), 0) if relocation else 0xFFFFFFFF
        compared = resolved if resolved is not None else candidate_word
        if (target_word & mask) != (compared & mask):
            mismatches += 1
    unresolved = sum(
        1
        for row in relocations
        if row.get("unresolved")
        and not (resolve_symbols and row.get("resolved_address") and relocated_word(0, row) is not None)
    )
    resolved_count = sum(bool(row.get("resolved_address")) and relocated_word(0, row) is not None for row in relocations) if resolve_symbols else 0
    return mismatches, unresolved, resolved_count


def resolved_candidate_sha256(candidate: bytes, relocations: list[dict[str, object]], resolve_symbols: bool) -> tuple[str, int]:
    """Hash candidate instruction bytes after applying only resolved relocations."""
    data = bytearray(candidate)
    resolved_count = 0
    for relocation in relocations:
        offset = int(relocation["offset"])
        word = int.from_bytes(data[offset:offset + 4], "little")
        resolved = relocated_word(word, relocation) if resolve_symbols else None
        if resolved is None:
            continue
        data[offset:offset + 4] = int(resolved).to_bytes(4, "little")
        resolved_count += 1
    return sha256_bytes(bytes(data)), resolved_count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=Path, required=True)
    parser.add_argument("--results-dir", type=Path, required=True)
    parser.add_argument("--raw-manifest", type=Path, default=ROOT / "reconstruction" / "build" / "psx_raw_manifest.local.json")
    parser.add_argument("--resolve-symbols", action="store_true")
    args = parser.parse_args()

    queue_path = args.queue.resolve()
    results_dir = args.results_dir.resolve()
    queue_rows = read_csv(queue_path)
    manifest = read_manifest(args.raw_manifest.resolve())
    modules = module_map(manifest)
    profile_paths = sorted((results_dir / "profiles").glob("*/historical_status.csv"))
    expected_keys = {row["function_key"] for row in queue_rows}
    rows: list[dict[str, object]] = []

    for profile_path in profile_paths:
        profile_rows = read_csv(profile_path)
        for historical in profile_rows:
            key = historical["function_key"]
            queued = next((row for row in queue_rows if row["function_key"] == key), None)
            issues: list[str] = []
            if queued is None:
                issues.append("function-not-in-queue")
            else:
                if historical.get("module") != queued.get("module") or historical.get("address", "").lower() != queued.get("address", "").lower():
                    issues.append("profile-identity-disagrees-with-queue")
            module = historical.get("module", "")
            address = historical.get("address", "")
            if module.upper() not in modules:
                issues.append("module-not-in-raw-manifest")

            object_path = Path(historical.get("object_path", ""))
            if not object_path.is_absolute():
                object_path = ROOT / object_path
            if not object_path.is_file():
                issues.append("object-unavailable")
                rows.append({
                    "function_key": key, "profile_id": historical.get("profile_id", profile_path.parent.name),
                    "module": module, "address": address, "object_path": str(object_path),
                    "status_reported": historical.get("status", ""), "canonical_status": historical.get("matching_status", ""),
                    "raw_status_reported": historical.get("raw_match_status", ""), "target_boundary": "", "profile_boundary": historical.get("target_instruction_count", ""),
                    "target_function_size_bytes": "", "candidate_function_size_bytes": "", "boundary_delta_bytes": "", "section_padding_bytes": "",
                    "object_text_size": "", "target_sha256_independent": "", "target_sha256_reported": "", "resolved_candidate_sha256": "", "resolved_sha256_equal": "false",
                    "candidate_sha256_independent": "", "candidate_sha256_reported": "", "relocation_count": "",
                    "resolved_relocation_count": "", "unresolved_relocation_count": "", "raw_mismatch_count_independent": "",
                    "identity_and_boundary_ok": "false", "sha256_ok": "false", "relocations_ok": "false", "independent_raw_exact": "false",
                    "issues": ";".join(issues),
                })
                continue

            target_path = target_assembly(queued or historical)
            if not target_path.is_file():
                issues.append("target-assembly-unavailable")
                target_count = -1
            else:
                target_count = assembly_boundary(target_path)
            try:
                profile_count = int(historical.get("target_instruction_count", "-1"))
            except ValueError:
                profile_count = -1
            try:
                target_count = assembly_boundary(target_path)
                function_size = candidate_function_size(object_path, address)
                target, target_meta = target_bytes(manifest, module, number(address), target_count * 4)
                candidate, candidate_meta = candidate_text(
                    object_path,
                    target_count * 4,
                    manifest.get("symbols", {}) if args.resolve_symbols else None,
                    local_text_base=number(address) if args.resolve_symbols else None,
                )
                sections, _ = section_table(object_path.read_bytes())
                text_section = next(section for section in sections if section["name"] == ".text")
                text_size = int(text_section["size"])
                mismatch_count, unresolved_count, resolved_count = compare_words(target, candidate, candidate_meta["relocations"], args.resolve_symbols)
            except Exception as error:  # metadata-only audit: retain the reason in the row
                issues.append(f"comparison-error:{error}")
                target = b""
                candidate = b""
                target_meta = {"sha256": ""}
                candidate_meta = {"relocations": []}
                function_size = -1
                text_size = -1
                mismatch_count = -1
                unresolved_count = -1
                resolved_count = -1

            raw_path_value = historical.get("raw_details_path", "")
            raw_path = Path(raw_path_value)
            if not raw_path.is_absolute():
                raw_path = ROOT / raw_path
            raw_report = json.loads(raw_path.read_text(encoding="utf-8")) if raw_path.is_file() else {}
            if not raw_path.is_file():
                issues.append("raw-report-unavailable")
            if raw_report.get("object_path") and Path(str(raw_report["object_path"])).resolve() != object_path.resolve():
                issues.append("raw-report-object-path-mismatch")
            identity_ok = (
                bool(queued)
                and module.upper() == str((queued or {}).get("module", "")).upper()
                and address.lower() == str((queued or {}).get("address", "")).lower()
                and module.upper() in modules
                and target_count == int(raw_report.get("instruction_count", -2))
                and function_size == target_count * 4
                and text_size >= function_size
                and target_path == target_assembly(queued or historical)
            )
            if not identity_ok:
                issues.append("identity-or-boundary-mismatch")
            target_sha_ok = target_meta.get("sha256", "") == raw_report.get("target_sha256", "")
            candidate_sha_ok = sha256_bytes(candidate) == raw_report.get("candidate_sha256", "")
            sha_ok = bool(target_sha_ok and candidate_sha_ok)
            if not sha_ok:
                issues.append("sha256-mismatch")
            relocations = candidate_meta.get("relocations", [])
            supported_relocations = {"R_MIPS_26", "R_MIPS_HI16", "R_MIPS_LO16"}
            # Resolve relocations independently from the historical raw JSON.
            # Older reports predate local-section R_MIPS_26 resolution and may
            # therefore contain stale resolved/unresolved counters even when
            # the object is fully resolvable now.  Keep that provenance issue
            # separate from the current strict relocation result.
            relocation_resolution_ok = (
                unresolved_count == 0
                and resolved_count == len(relocations)
                and all(
                    row.get("type_name") in supported_relocations
                    and row.get("resolved_address")
                    and row.get("resolution_source") in {"symbol-address-suffix", "manifest-symbol-map", "local-section-offset"}
                    for row in relocations
                )
            )
            relocation_report_consistent = (
                int(raw_report.get("relocation_count", -1)) == len(relocations)
                and int(raw_report.get("unresolved_relocation_count", -1)) == unresolved_count
                and int(raw_report.get("resolved_relocation_count", -1)) == resolved_count
            )
            if not relocation_resolution_ok:
                issues.append("relocation-resolution-failure")
            if not relocation_report_consistent:
                issues.append("historical-relocation-report-stale")
            resolved_candidate_hash, independently_resolved_count = resolved_candidate_sha256(candidate, relocations, args.resolve_symbols)
            resolved_sha_ok = (
                unresolved_count == 0
                and independently_resolved_count == len(relocations)
                and bool(target_meta.get("sha256"))
                and resolved_candidate_hash == target_meta.get("sha256")
            )
            if mismatch_count == 0 and not resolved_sha_ok:
                issues.append("resolved-sha256-mismatch")
            independent_exact = identity_ok and sha_ok and relocation_resolution_ok and resolved_sha_ok and mismatch_count == 0
            if not independent_exact:
                issues.append("independent-raw-nonmatch")
            rows.append({
                "function_key": key, "profile_id": historical.get("profile_id", profile_path.parent.name),
                "module": module, "address": address, "object_path": str(object_path.relative_to(ROOT)) if object_path.is_relative_to(ROOT) else str(object_path),
                "status_reported": historical.get("status", ""), "canonical_status": historical.get("matching_status", ""),
                "raw_status_reported": historical.get("raw_match_status", ""), "target_boundary": target_count, "profile_boundary": profile_count,
                "target_function_size_bytes": target_count * 4, "candidate_function_size_bytes": function_size,
                "boundary_delta_bytes": function_size - (target_count * 4), "section_padding_bytes": text_size - (target_count * 4),
                "object_text_size": text_size, "target_sha256_independent": target_meta.get("sha256", ""), "target_sha256_reported": raw_report.get("target_sha256", ""),
                "candidate_sha256_independent": sha256_bytes(candidate), "candidate_sha256_reported": raw_report.get("candidate_sha256", ""),
                "resolved_candidate_sha256": resolved_candidate_hash, "resolved_sha256_equal": str(resolved_sha_ok).lower(),
                "relocation_count": len(relocations), "resolved_relocation_count": resolved_count, "unresolved_relocation_count": unresolved_count,
                "raw_mismatch_count_independent": mismatch_count, "identity_and_boundary_ok": str(identity_ok).lower(), "sha256_ok": str(sha_ok).lower(),
                "relocations_ok": str(relocation_resolution_ok).lower(), "relocation_report_consistent": str(relocation_report_consistent).lower(),
                "independent_raw_exact": str(independent_exact).lower(), "issues": ";".join(issues),
            })

    fields = list(rows[0]) if rows else []
    csv_path = results_dir / "independent_sha_boundary_audit.csv"
    write_csv(csv_path, rows, fields)
    missing_keys = sorted(expected_keys - {str(row["function_key"]) for row in rows})
    duplicate_objects = len(rows) - len({(str(row["profile_id"]), str(row["object_path"])) for row in rows})
    report = {
        "schema": 1,
        "queue": str(queue_path),
        "results_dir": str(results_dir),
        "queue_functions": len(expected_keys),
        "profile_reports": len(profile_paths),
        "compiled_objects_audited": len(rows),
        "expected_compiled_objects": len(expected_keys) * len(profile_paths),
        "independent_raw_exact_objects": sum(row["independent_raw_exact"] == "true" for row in rows),
        "independent_raw_exact_functions": len({str(row["function_key"]) for row in rows if row["independent_raw_exact"] == "true"}),
        "canonical_matching_objects": sum(row["canonical_status"] == "matching" for row in rows),
        "identity_boundary_failures": sum(row["identity_and_boundary_ok"] != "true" for row in rows),
        "sha256_failures": sum(row["sha256_ok"] != "true" for row in rows),
        "resolved_sha256_failures_on_reported_exact": sum(
            row.get("raw_status_reported") in RAW_EXACT_STATUSES and row.get("resolved_sha256_equal") != "true"
            for row in rows
        ),
        "relocation_failures": sum(row["relocations_ok"] != "true" for row in rows),
        "historical_relocation_report_stale": sum(row.get("relocation_report_consistent") != "true" for row in rows),
        "unresolved_relocations": sum(int(row["unresolved_relocation_count"]) for row in rows if str(row["unresolved_relocation_count"]).lstrip("-").isdigit()),
        "duplicate_object_references": duplicate_objects,
        "missing_queue_keys": missing_keys,
        "raw_status_reported_counts": dict(sorted(Counter(str(row["raw_status_reported"]) for row in rows).items())),
        "audit_csv": str(csv_path),
        "raw_policy": "strict external target bytes; exact raw words only after explicit supported MIPS relocation resolution (R_MIPS_26/HI16/LO16, including ELF-local .text R_MIPS_26 section offsets); unresolved relocations never count",
    }
    json_path = results_dir / "independent_sha_boundary_audit.json"
    json_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["compiled_objects_audited"] == report["expected_compiled_objects"] and report["identity_boundary_failures"] == report["sha256_failures"] == report["relocation_failures"] == report["unresolved_relocations"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
