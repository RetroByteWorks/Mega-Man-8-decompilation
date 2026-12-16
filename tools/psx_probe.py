#!/usr/bin/env python3
"""Read-only PS-X EXE, PsyQ, SDK-classification, and overlay metadata probe.

The probe reads original inputs in place and writes metadata only. It never
copies an executable, overlay, SDK, or other game bytes into the project.
Compiler evidence and SDK evidence are deliberately separate fields.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import struct
from pathlib import Path


EXE_MAGIC = b"PS-X EXE"
SDK_CLASSES = {"sony_psyq_sdk", "unidentified_sdk_internal"}
PSYQ_STRING_RE = re.compile(rb"(?:PsyQ|PSYQ|Psy-Q|Library Programs \(c\) 19\d\d-19\d\d Sony Computer Entertainment Inc\.)")
SONY_MARKER_RE = re.compile(rb"Sony Computer Entertainment Inc\.[^\x00]*")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def exe_header(data: bytes) -> dict[str, object]:
    if data[:8] != EXE_MAGIC:
        raise ValueError("input is not a PS-X EXE")
    pc0, gp0, t_addr, t_size = struct.unpack_from("<IIII", data, 0x10)
    d_addr, d_size, b_addr, b_size, s_addr, s_size = struct.unpack_from("<IIIIII", data, 0x20)
    return {
        "pc0": f"0x{pc0:08x}",
        "gp0": f"0x{gp0:08x}",
        "text_address": f"0x{t_addr:08x}",
        "text_size": t_size,
        "data_address": f"0x{d_addr:08x}",
        "data_size": d_size,
        "bss_address": f"0x{b_addr:08x}",
        "bss_size": b_size,
        "stack_address": f"0x{s_addr:08x}",
        "stack_size": s_size,
        "file_size": len(data),
        "region_marker": data[0x4c:0x800].split(b"\x00", 1)[0].decode("ascii", "replace").strip(),
    }


def psyq_stamps(data: bytes, base: int) -> list[dict[str, object]]:
    hits = []
    for match in re.finditer(rb"Ps", data):
        pos = match.start()
        stamp = data[pos:pos + 8]
        if len(stamp) < 8 or stamp[2] & 0xE0 or stamp[6] & 0x88 or stamp[7] & 0xEE:
            continue
        version_word = struct.unpack_from(">H", stamp, 6)[0]
        version = f"{version_word >> 4:03X}" if version_word & 0xFF else f"{version_word:04X}"
        hits.append({"address": f"0x{base + pos:08x}", "library_number": stamp[2], "version_stamp": version})
    return hits


def compiler_evidence(path: Path) -> dict[str, object]:
    config = path.parent.parent / "config" / "compiler_profiles.json"
    if not config.is_file():
        return {"source": "missing config/compiler_profiles.json", "candidates": []}
    data = json.loads(config.read_text(encoding="utf-8"))
    candidates = []
    for profile in data.get("profiles", []):
        candidate = dict(profile)
        env_name = candidate.get("compiler_env")
        configured = __import__("os").environ.get(str(env_name), "") if env_name else str(candidate.get("compiler", ""))
        candidate["configured_command"] = configured
        candidate["available_now"] = bool(shutil.which(configured)) if configured else False
        candidates.append(candidate)
    return {"source": "config/compiler_profiles.json", "candidates": candidates}


def sdk_evidence(classification: Path | None) -> dict[str, object]:
    if not classification or not classification.is_file():
        return {"source": str(classification) if classification else None, "available": False, "counts": {}}
    with classification.open(newline="", encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream))
    counts: dict[str, int] = {}
    for row in rows:
        key = row.get("classification", "")
        counts[key] = counts.get(key, 0) + 1
    sdk_counts = {key: counts.get(key, 0) for key in sorted(SDK_CLASSES)}
    return {
        "source": str(classification),
        "available": True,
        "authority": "existing Ghidra classification export; no compiler inference",
        "counts": sdk_counts,
        "total_sdk_classified": sum(sdk_counts.values()),
    }


def overlay_rows(overlay_dir: Path | None, entry_csv: Path | None) -> list[dict[str, object]]:
    if not overlay_dir or not overlay_dir.is_dir():
        return []
    entries = {}
    if entry_csv and entry_csv.is_file():
        with entry_csv.open(newline="", encoding="utf-8-sig") as stream:
            entries = {row["file"].upper(): row for row in csv.DictReader(stream)}
    rows = []
    for path in sorted(overlay_dir.glob("*.BIN")):
        data = path.read_bytes()
        module_id = struct.unpack_from("<I", data, 0)[0] if len(data) >= 4 else None
        entry = entries.get(path.name.upper(), {})
        rows.append({
            "module": path.stem,
            "file_name": path.name,
            "source_path": str(path),
            "size_bytes": len(data),
            "sha256": sha256(path),
            "module_id": module_id,
            "load_base": entry.get("load_base", "0x801d8000"),
            "entry_address": entry.get("entry_address"),
            "code_start_offset": entry.get("code_start_offset"),
        })
    return rows


def probe(args: argparse.Namespace) -> dict[str, object]:
    main = Path(args.main).expanduser().resolve()
    data = main.read_bytes()
    header = exe_header(data)
    text_start = 0x800
    text = data[text_start:text_start + int(header["text_size"])]
    stamps = psyq_stamps(text, int(header["text_address"], 16))
    return {
        "tool": "psx_probe",
        "tool_version": "mm8-psxdecomp-integration-1",
        "input_policy": "read-only external input; metadata only",
        "main": {
            "source_path": str(main),
            "sha256": sha256(main),
            "header": header,
            "psyq_stamps": stamps,
            "psyq_versions": sorted({row["version_stamp"] for row in stamps}),
            "sdk_signature_strings": sorted({match.group(0).decode("ascii", "replace") for match in PSYQ_STRING_RE.finditer(data)}),
            "header_markers": sorted({match.group(0).decode("ascii", "replace") for match in SONY_MARKER_RE.finditer(data[:0x800])}),
        },
        "compiler_evidence": compiler_evidence(Path(__file__).resolve()),
        "sdk_evidence": sdk_evidence(Path(args.classification) if args.classification else None),
        "overlay_policy": {
            "identity_key": "(module, virtual_address)",
            "shared_load_base": "0x801d8000",
            "expected_modules": 15,
            "simultaneous_residency": False,
        },
        "overlays": overlay_rows(Path(args.overlay_dir).expanduser().resolve() if args.overlay_dir else None,
                                  Path(args.entry_csv).expanduser().resolve() if args.entry_csv else None),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--main", required=True, help="external PS-X EXE path")
    parser.add_argument("--overlay-dir", help="external directory containing overlay BIN files")
    parser.add_argument("--entry-csv", help="existing overlay_entry_points.csv")
    parser.add_argument("--classification", help="existing function_classification.csv")
    parser.add_argument("--output", type=Path, required=True, help="metadata JSON output")
    args = parser.parse_args()
    report = probe(args)
    if len(report["overlays"]) and len(report["overlays"]) != 15:
        raise SystemExit(f"psx_probe: expected 15 overlays, found {len(report['overlays'])}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "main_sha256": report["main"]["sha256"],
        "pc0": report["main"]["header"]["pc0"],
        "gp0": report["main"]["header"]["gp0"],
        "psyq_stamps": len(report["main"]["psyq_stamps"]),
        "sdk_classified": report["sdk_evidence"].get("total_sdk_classified", 0),
        "overlays": len(report["overlays"]),
        "output": str(args.output),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
