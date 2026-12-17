#!/usr/bin/env python3
"""Prepare a small, evidence-bounded residual correction pilot."""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = ROOT / "reconstruction" / "manual_candidates" / "subsystem_simple_object_008_pilot_003"
PILOT_ROOT = ROOT / "reconstruction" / "manual_candidates" / "subsystem_simple_object_008_pilot_004"
MANIFEST = ROOT / "analysis" / "reconstruction_pipeline" / "subsystem_simple_object_008_pilot_004_manifest.csv"
QUEUE = ROOT / "analysis" / "reconstruction_pipeline" / "historical_verification_queue_subsystem_simple_object_008_pilot_004.csv"
PROPAGATION = ROOT / "analysis" / "reconstruction_pipeline" / "subsystem_simple_object_008_pilot_004_family_propagation.json"


CORRECTIONS = {
    "overlay:STAGE00:801d86d8": "unsigned-constant-0x38",
    "overlay:STAGE04:801db460": "verified-global-address-and-unsigned-constant",
    "overlay:STAGE05:801e5c88": "signed-byte-return-signature",
    "overlay:STAGE06:801da774": "signed-halfword-and-byte-global-widths",
    "overlay:STAGE09:801d9684": "byte-global-width-and-unsigned-constant",
    "overlay:STAGE09:801db2b0": "byte-global-and-local-state-widths",
    "overlay:STAGE0D:801f4370": "byte-global-and-local-state-widths",
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def apply_correction(function_key: str, text: str) -> str:
    if function_key == "overlay:STAGE00:801d86d8":
        return text.replace("FUN_80104aec(param_1,0x38);", "FUN_80104aec(param_1,0x38u);")
    if function_key == "overlay:STAGE04:801db460":
        return text.replace(
            "FUN_80107bf4(param_1,0x8015e23c,5);",
            "FUN_80107bf4(param_1,0x8016e23cu,5u);",
        )
    if function_key == "overlay:STAGE05:801e5c88":
        return text.replace("extern int FUN_801e62f0();", "extern char FUN_801e62f0();")
    if function_key == "overlay:STAGE06:801da774":
        return (
            text.replace("extern u32 DAT_8015e24a;", "extern short DAT_8015e24a;")
            .replace("extern u32 DAT_801d2979;", "extern byte DAT_801d2979;")
            .replace("DAT_801d2979 = 2;", "DAT_801d2979 = 2u;")
        )
    if function_key == "overlay:STAGE09:801d9684":
        return (
            text.replace("extern u32 DAT_801c336c;", "extern byte DAT_801c336c;")
            .replace("DAT_801c336c == '\\x03'", "DAT_801c336c == 3u")
        )
    if function_key in {"overlay:STAGE09:801db2b0", "overlay:STAGE0D:801f4370"}:
        return (
            text.replace("extern u32 DAT_8015a005;", "extern byte DAT_8015a005;")
            .replace("char cVar1;", "byte cVar1;")
            .replace("cVar1 = '\\x1a';", "cVar1 = 0x1au;")
        )
    raise RuntimeError(function_key)


def main() -> None:
    PILOT_ROOT.mkdir(parents=True, exist_ok=True)
    manifest_rows: list[dict[str, str]] = []
    propagation: dict[str, list[str]] = defaultdict(list)
    for function_key, correction in CORRECTIONS.items():
        source = SOURCE_ROOT / f"{function_key.replace(':', '__')}.c"
        if not source.is_file():
            raise RuntimeError(f"missing pilot-003 source: {source}")
        original = source.read_text(encoding="utf-8", errors="replace")
        variant = apply_correction(function_key, original)
        if variant == original:
            raise RuntimeError(f"correction made no source change: {function_key}")
        marker = (
            "/* Assembly-guided iterative C matching pilot 004.\n"
            f" * Identity: {function_key}.\n"
            f" * Evidence correction: {correction}; derived from pilot-003 raw words.\n"
            " * No assembly instructions; strict raw verification remains required. */\n"
        )
        destination = PILOT_ROOT / f"{function_key.replace(':', '__')}.c"
        destination.write_text(marker + variant, encoding="utf-8")
        propagation[correction].append(function_key)
        module, address = function_key.split(":")[1:]
        manifest_rows.append({
            "function_key": function_key,
            "module": module,
            "address": "0x" + address,
            "source": "overlay",
            "matrix_source_path": str(destination.relative_to(ROOT)),
            "matrix_source_type": "assembly-guided-c-variant",
            "family_id": "",
            "source_provenance": "Assembly-guided iterative C matching pilot; original and pilot-003 source preserved",
            "selection_basis": f"Pilot-003 residual raw words; targeted {correction} correction",
            "modern_canonical_status": "pending",
            "modern_raw_status": "pending",
            "historical_status": "pending",
        })
    fields = list(manifest_rows[0])
    for path in (MANIFEST, QUEUE):
        with path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(manifest_rows)
    PROPAGATION.write_text(json.dumps({
        "families": propagation,
        "independent_verification_required": True,
        "deferred_residuals": [
            "overlay:STAGE03:801db864",
            "overlay:STAGE06:801e130c",
            "overlay:STAGE06:801e4354",
            "overlay:STAGE02:801dd2e0",
            "overlay:STAGE06:801e1150",
            "overlay:STAGE0A:801e15b8",
        ],
    }, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"selected": len(manifest_rows), "manifest": str(MANIFEST), "queue": str(QUEUE), "propagation": str(PROPAGATION)}, indent=2))


if __name__ == "__main__":
    main()
