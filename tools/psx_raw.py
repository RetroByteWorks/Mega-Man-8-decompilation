#!/usr/bin/env python3
"""Extract and compare raw PS1 instructions without copying original bytes.

The target manifest points at original files outside the repository.  This
tool reads those files in place, reads candidate ELF objects produced by the
pipeline, and writes metadata-only comparison reports.  MIPS relocations in a
candidate object are reported and masked for comparison; unresolved symbols
are never silently treated as resolved bytes.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import struct
from pathlib import Path


RELOCATION_NAMES = {
    2: "R_MIPS_32",
    4: "R_MIPS_26",
    5: "R_MIPS_HI16",
    6: "R_MIPS_LO16",
    7: "R_MIPS_GPREL16",
    10: "R_MIPS_PC16",
}
# Ghidra/maspsx exports use both ``DAT_801d...`` and ``func_0x801d...``
# spellings.  The latter was previously left unresolved because the ``x``
# immediately preceded the address.  Both forms carry explicit address
# evidence; accepting the optional ``0x`` does not infer a symbol address.
SYMBOL_ADDRESS_SUFFIX = re.compile(r"(?:^|_)(?:0x)?([0-9a-fA-F]{8})$")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def number(value: object) -> int:
    if isinstance(value, int):
        return value
    return int(str(value), 0)


def resolve_manifest_path(value: object, manifest_path: str | None = None) -> Path:
    """Resolve an external input path without depending on the install root.

    Local manifests may use ``$MM8_GAME_ROOT`` (or another environment
    variable) for read-only game inputs. Relative paths are resolved beside
    the manifest, while repository/tool paths continue to be handled by the
    caller.
    """
    expanded = Path(os.path.expandvars(str(value))).expanduser()
    candidate = expanded
    if candidate.is_absolute():
        return candidate
    base = Path(manifest_path).resolve().parent if manifest_path else Path.cwd()
    return (base / candidate).resolve()


def read_manifest(path: Path) -> dict[str, object]:
    data = json.loads(path.read_text(encoding="utf-8"))
    modules = data.get("modules", [])
    if not isinstance(modules, list):
        raise ValueError("manifest modules must be a list")
    data["_manifest_path"] = str(path.resolve())
    return data


def module_map(manifest: dict[str, object]) -> dict[str, dict[str, object]]:
    rows = {}
    for row in manifest.get("modules", []):
        if not isinstance(row, dict) or not row.get("module"):
            raise ValueError("each module needs a module name")
        rows[str(row["module"]).upper()] = row
    return rows


def target_bytes(manifest: dict[str, object], module: str, address: int, size: int) -> tuple[bytes, dict[str, object]]:
    row = module_map(manifest).get(module.upper())
    if row is None:
        raise ValueError(f"module not in raw manifest: {module}")
    path = resolve_manifest_path(row["path"], str(manifest.get("_manifest_path", "")))
    if not path.is_file():
        raise FileNotFoundError(path)
    base = number(row.get("virtual_base", 0))
    offset = number(row.get("file_offset", 0)) + (address - base)
    if offset < 0:
        raise ValueError(f"address {address:#x} precedes module base {base:#x}")
    with path.open("rb") as stream:
        stream.seek(offset)
        data = stream.read(size)
    if len(data) != size:
        raise ValueError(f"target is short: wanted {size} bytes at file offset {offset:#x}, got {len(data)}")
    return data, {
        "module": module.upper(),
        "source_path": str(path),
        "file_offset": offset,
        "virtual_address": address,
        "sha256": sha256_bytes(data),
    }


def section_table(data: bytes) -> tuple[list[dict[str, int]], bytes]:
    if data[:4] != b"\x7fELF" or data[4] != 1 or data[5] != 1:
        raise ValueError("candidate is not a 32-bit little-endian ELF")
    shoff = struct.unpack_from("<I", data, 32)[0]
    shentsize, shnum, shstrndx = struct.unpack_from("<HHH", data, 46)
    raw = []
    for index in range(shnum):
        values = struct.unpack_from("<IIIIIIIIII", data, shoff + index * shentsize)
        raw.append({"name_offset": values[0], "type": values[1], "flags": values[2], "addr": values[3], "offset": values[4], "size": values[5], "link": values[6], "info": values[7], "entsize": values[9]})
    string_section = raw[shstrndx]
    names = data[string_section["offset"]:string_section["offset"] + string_section["size"]]
    sections = []
    for row in raw:
        start = row["name_offset"]
        end = names.find(b"\0", start)
        row = dict(row)
        row["name"] = names[start:end if end >= 0 else len(names)].decode("ascii", "replace")
        sections.append(row)
    return sections, data


def symbols(data: bytes, sections: list[dict[str, int]]) -> dict[int, dict[str, object]]:
    result: dict[int, dict[str, object]] = {}
    for section in sections:
        if section["name"] not in {".symtab", ".dynsym"}:
            continue
        string_section = sections[section["link"]]
        strings = data[string_section["offset"]:string_section["offset"] + string_section["size"]]
        entry_size = section["entsize"] or 16
        for index in range(section["size"] // entry_size):
            offset = section["offset"] + index * entry_size
            st_name, st_value, st_size, st_info, _other, st_shndx = struct.unpack_from("<IIIBBH", data, offset)
            end = strings.find(b"\0", st_name)
            name = strings[st_name:end if end >= 0 else len(strings)].decode("ascii", "replace") if st_name else ""
            result[index] = {"name": name, "value": st_value, "size": st_size, "section": st_shndx, "undefined": st_shndx == 0}
    return result


def symbol_address(name: str, manifest_symbols: dict[str, object] | None = None) -> tuple[int | None, str]:
    if manifest_symbols and name in manifest_symbols:
        value = manifest_symbols[name]
        try:
            return number(value), "manifest-symbol-map"
        except (TypeError, ValueError):
            pass
    match = SYMBOL_ADDRESS_SUFFIX.search(name)
    if match:
        return int(match.group(1), 16), "symbol-address-suffix"
    return None, ""


def relocation_masks(
    data: bytes,
    sections: list[dict[str, int]],
    symbol_table: dict[int, dict[str, object]],
    manifest_symbols: dict[str, object] | None = None,
) -> tuple[dict[int, int], list[dict[str, object]]]:
    masks: dict[int, int] = {}
    rows: list[dict[str, object]] = []
    text = next((row for row in sections if row["name"] == ".text"), None)
    text_index = next((index for index, row in enumerate(sections) if row["name"] == ".text"), None)
    if text is None:
        return masks, rows
    for section in sections:
        if section["name"] not in {".rel.text", ".rela.text"}:
            continue
        entry_size = section["entsize"] or (12 if section["name"].startswith(".rela") else 8)
        for index in range(section["size"] // entry_size):
            offset = section["offset"] + index * entry_size
            relocation_offset, info = struct.unpack_from("<II", data, offset)
            symbol_index, relocation_type = info >> 8, info & 0xFF
            symbol = symbol_table.get(symbol_index, {"name": "", "undefined": True})
            resolved_address, resolution_source = symbol_address(str(symbol.get("name", "")), manifest_symbols)
            if relocation_type in {2}:
                mask = 0x00000000
            elif relocation_type in {4}:
                mask = 0x03FFFFFF
            elif relocation_type in {5, 6, 7, 10}:
                mask = 0x0000FFFF
            else:
                mask = 0x00000000
            masks[relocation_offset] = mask
            rows.append({
                "section": section["name"],
                "offset": relocation_offset,
                "type": relocation_type,
                "type_name": RELOCATION_NAMES.get(relocation_type, f"R_MIPS_{relocation_type}"),
                "symbol": symbol.get("name", ""),
                "symbol_section": symbol.get("section"),
                # An undefined ELF symbol can still carry explicit address
                # evidence in the repository's address-suffixed naming
                # convention (DAT_, FUN_0x, func_0x, PTR_FUN_). Treat that
                # relocation as resolved only when symbol_address() produced
                # an address; unsuffixed SDK/global symbols remain unresolved.
                "unresolved": resolved_address is None,
                "mask": f"0x{mask:08x}",
                "resolved_address": f"0x{resolved_address:08x}" if resolved_address is not None else "",
                "resolution_source": resolution_source,
            })
    return masks, rows


def candidate_text(
    object_path: Path,
    size: int,
    manifest_symbols: dict[str, object] | None = None,
    local_text_base: int | None = None,
) -> tuple[bytes, dict[str, object]]:
    data = object_path.read_bytes()
    sections, _ = section_table(data)
    text = next((row for row in sections if row["name"] == ".text"), None)
    if text is None:
        raise ValueError("candidate object has no .text section")
    candidate = data[text["offset"]:text["offset"] + size]
    if len(candidate) != size:
        raise ValueError(f"candidate .text is short: wanted {size}, got {len(candidate)}")
    symbol_table = symbols(data, sections)
    masks, relocations = relocation_masks(data, sections, symbol_table, manifest_symbols)
    # A relocatable object can retain an R_MIPS_26 relocation against its own
    # .text section for a local jump.  The section symbol plus the instruction's
    # explicit jump addend establishes the final virtual target once the
    # function's module/address identity is known.  Resolve that word
    # explicitly; never treat it as an external symbol or silently mask it.
    if local_text_base is not None:
        for relocation in relocations:
            local_section = relocation.get("symbol_section") == next(
                index for index, section in enumerate(sections) if section["name"] == ".text"
            )
            if relocation.get("type_name") != "R_MIPS_26" or not local_section:
                continue
            offset = int(relocation["offset"])
            word = int.from_bytes(data[text["offset"] + offset:text["offset"] + offset + 4], "little")
            target = int(local_text_base) + ((word & 0x03FFFFFF) << 2)
            relocation.update({
                "resolved_address": f"0x{target:08x}",
                "resolution_source": "local-section-offset",
                "unresolved": False,
            })
    return candidate, {"relocations": relocations, "masks": masks, "text_size": text["size"]}


def relocated_word(candidate_word: int, relocation: dict[str, object]) -> int | None:
    """Apply only relocation forms whose absolute-address encoding is known.

    Unresolved or GP/PC-relative relocations remain masked.  This keeps the
    opt-in resolver conservative: it can strengthen a comparison, never turn
    an unknown relocation into an assumed match.
    """
    address_text = str(relocation.get("resolved_address", ""))
    if not address_text:
        return None
    address = int(address_text, 0)
    relocation_type = int(relocation.get("type", 0))
    if relocation_type == 2:  # R_MIPS_32
        return (candidate_word + address) & 0xFFFFFFFF
    if relocation_type == 4:  # R_MIPS_26
        return (candidate_word & 0xFC000000) | ((address >> 2) & 0x03FFFFFF)
    if relocation_type == 5:  # R_MIPS_HI16, zero-addend conservative form
        return (candidate_word & 0xFFFF0000) | (((address + 0x8000) >> 16) & 0xFFFF)
    if relocation_type == 6:  # R_MIPS_LO16, zero-addend conservative form
        return (candidate_word & 0xFFFF0000) | (address & 0xFFFF)
    return None


def compare_object(
    manifest: dict[str, object],
    module: str,
    address: str | int,
    instruction_count: int,
    object_path: Path,
    resolve_symbols: bool = False,
) -> dict[str, object]:
    size = instruction_count * 4
    base_result: dict[str, object] = {"module": module, "address": f"0x{number(address):08x}", "object_path": str(object_path), "instruction_count": instruction_count}
    try:
        target, target_meta = target_bytes(manifest, module, number(address), size)
        manifest_symbols = manifest.get("symbols", {}) if resolve_symbols else None
        candidate, candidate_meta = candidate_text(
            object_path,
            size,
            manifest_symbols if isinstance(manifest_symbols, dict) else None,
            local_text_base=number(address) if resolve_symbols else None,
        )
    except (OSError, ValueError, struct.error) as error:
        base_result.update({"status": "blocked", "reason": str(error), "relocation_count": 0, "unresolved_relocation_count": 0})
        return base_result
    masks = candidate_meta["masks"]
    relocations_by_offset = {int(row["offset"]): row for row in candidate_meta["relocations"]}
    mismatches = []
    for offset in range(0, size, 4):
        target_word = struct.unpack_from("<I", target, offset)[0]
        candidate_word = struct.unpack_from("<I", candidate, offset)[0]
        relocation = relocations_by_offset.get(offset)
        resolved_candidate = relocated_word(candidate_word, relocation) if resolve_symbols and relocation else None
        mask = 0xFFFFFFFF if resolved_candidate is not None else masks.get(offset, 0xFFFFFFFF)
        compared_candidate = resolved_candidate if resolved_candidate is not None else candidate_word
        if (target_word & mask) != (compared_candidate & mask):
            mismatches.append({"offset": offset, "target": f"0x{target_word:08x}", "candidate": f"0x{compared_candidate:08x}", "object_candidate": f"0x{candidate_word:08x}", "mask": f"0x{mask:08x}", "resolved": resolved_candidate is not None})
    relocations = candidate_meta["relocations"]
    unresolved = sum(
        1
        for row in relocations
        if row["unresolved"]
        and not (resolve_symbols and row.get("resolved_address") and relocated_word(0, row) is not None)
    )
    exact = not mismatches
    resolved_count = sum(bool(row.get("resolved_address")) and relocated_word(0, row) is not None for row in relocations) if resolve_symbols else 0
    status = "exact" if exact and not relocations else "exact_with_resolved_relocations" if exact and resolved_count and not unresolved else "exact_with_unresolved_relocations" if exact and unresolved else "exact_with_relocations" if exact else "nonmatching"
    base_result.update({
        "status": status,
        "target_sha256": target_meta["sha256"],
        "candidate_sha256": sha256_bytes(candidate),
        "relocation_count": len(relocations),
        "unresolved_relocation_count": unresolved,
        "resolved_relocation_count": resolved_count,
        "symbol_resolution_enabled": resolve_symbols,
        "relocations": relocations,
        "mismatch_count": len(mismatches),
        "mismatches": mismatches[:32],
    })
    return base_result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["extract", "compare"])
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--module")
    parser.add_argument("--address")
    parser.add_argument("--instructions", type=int)
    parser.add_argument("--object", type=Path)
    parser.add_argument("--resolve-symbols", action="store_true", help="resolve address-suffixed or manifest-mapped symbols before comparing; unresolved relocations remain masked")
    args = parser.parse_args()
    manifest = read_manifest(args.manifest)
    if args.command == "extract":
        report = {"tool": "psx_raw", "schema": 1, "input_policy": "read-only external input; metadata only", "modules": []}
        for row in manifest.get("modules", []):
            path = resolve_manifest_path(row["path"], str(manifest.get("_manifest_path", "")))
            report["modules"].append({"module": row["module"], "path": str(path), "exists": path.is_file(), "size_bytes": path.stat().st_size if path.is_file() else None, "sha256": sha256_bytes(path.read_bytes()) if path.is_file() else None})
    else:
        if not args.module or args.address is None or not args.instructions or not args.object:
            parser.error("compare requires --module, --address, --instructions, and --object")
        report = compare_object(manifest, args.module, args.address, args.instructions, args.object, args.resolve_symbols)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": report.get("status", "ok"), "output": str(args.output)}, indent=2))
    return 0 if report.get("status") not in {"blocked", "nonmatching"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
