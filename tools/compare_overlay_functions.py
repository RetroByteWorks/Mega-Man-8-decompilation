#!/usr/bin/env python3
"""Read-only cross-overlay MM8 function comparison and classification pass.

The exporter writes disassembly text rather than raw instruction words.  This
tool therefore distinguishes exact disassembly fingerprints from structural
fingerprints; it does not claim byte identity where an instruction-word dump is
not available.  No source, BIN, Ghidra project, or production export is
modified.
"""

from __future__ import annotations

import csv
import hashlib
import re
import sqlite3
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from itertools import combinations
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MAIN_EXPORT = ROOT / "exports"
OVERLAY_EXPORT = ROOT / "overlay_exports-production"
OUT = ROOT / "analysis" / "overlay_comparison"
DB_PATH = OUT / "overlay_comparison.sqlite"

ASM_LINE = re.compile(r"^\s*([0-9a-fA-F]{8})\s+(.+?)\s*$")
ADDRESS = re.compile(r"(?<![A-Za-z0-9_])(?:0x)?[0-9a-fA-F]{6,8}(?![A-Za-z0-9_])")
MEMORY_OFFSET = re.compile(r"(?<![A-Za-z0-9_])(?:-?0x[0-9a-fA-F]+|-?\d+)\((?:[a-z][a-z0-9]*)\)")

OVERLAY_LO = 0x801D8000
OVERLAY_HI = 0x80200000
MAIN_LO = 0x80010000
MAIN_HI = 0x801D3000

BRANCH_OPS = {
    "beq", "bne", "beql", "bnel", "beqz", "bnez", "bgez", "bgtz",
    "blez", "bltz", "bgezal", "bltzal", "b", "bal", "j", "jal",
}
CALL_OPS = {"jal", "jalr", "bal", "bgezal", "bltzal"}
LOAD_PREFIXES = ("l",)
STORE_PREFIXES = ("s",)


@dataclass
class FunctionRecord:
    key: str
    source: str
    module: str
    address: int
    name: str
    size_bytes: int
    status: str
    classification: str
    asm_path: Path
    c_path: Path
    instructions: list[tuple[int, str, str]] = field(default_factory=list)
    raw_tokens: list[str] = field(default_factory=list)
    structural_tokens: list[str] = field(default_factory=list)
    opcode_tokens: list[str] = field(default_factory=list)
    raw_signature: str = ""
    structural_signature: str = ""
    opcode_signature: str = ""
    instruction_count: int = 0
    call_count: int = 0
    branch_count: int = 0
    load_count: int = 0
    store_count: int = 0
    return_count: int = 0
    resident_targets: list[str] = field(default_factory=list)
    resident_names: list[str] = field(default_factory=list)
    resident_classes: list[str] = field(default_factory=list)
    subsystem: str = "unclassified"
    subsystem_confidence: str = "none"
    subsystem_evidence: str = ""
    family_id: str = ""


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]], fields: list[str] | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if fields is None:
        fields = list(rows[0]) if rows else []
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def parse_int(value: str) -> int | None:
    value = value.strip().lower()
    try:
        if value.startswith("0x"):
            return int(value[2:], 16)
        # Ghidra CSV fields and ASM operands use bare hexadecimal addresses.
        # Treat 6- to 8-digit bare values as addresses even when they contain
        # no a-f characters (for example 80105734).  Shorter numeric values
        # remain decimal for counts and offsets used by the importer.
        if re.fullmatch(r"[0-9a-f]{6,8}", value):
            return int(value, 16)
        return int(value, 10)
    except ValueError:
        return None


def absolute_values(text: str) -> list[int]:
    result = []
    for match in ADDRESS.finditer(text):
        value = parse_int(match.group(0))
        if value is not None:
            result.append(value)
    return result


def address_replacement(op: str, value: int, instruction_address: int, function_address: int) -> str:
    if op in BRANCH_OPS:
        if op == "jal" and not (OVERLAY_LO <= value < OVERLAY_HI):
            return "RESIDENT_CALL"
        return f"TARGET_REL_{value - instruction_address:+x}"
    if op in CALL_OPS and not (OVERLAY_LO <= value < OVERLAY_HI):
        return "RESIDENT_CALL"
    if OVERLAY_LO <= value < OVERLAY_HI:
        return f"LOCAL_ADDR_{value - function_address:+x}"
    if MAIN_LO <= value < MAIN_HI:
        return "RESIDENT_ADDR"
    return "ABS_ADDR"


def normalize_operands(op: str, operands: str, instruction_address: int, function_address: int, structural: bool) -> str:
    text = operands.lower().replace(" ", "")
    if not structural:
        return text

    def replace(match: re.Match[str]) -> str:
        value = parse_int(match.group(0))
        if value is None:
            return match.group(0).lower()
        if value < 0x80000000 or value > 0x80FFFFFF:
            return match.group(0).lower()
        return address_replacement(op, value, instruction_address, function_address)

    return ADDRESS.sub(replace, text)


def parse_assembly(path: Path, function_address: int) -> tuple[list[tuple[int, str, str]], list[str], list[str], list[str]]:
    instructions = []
    raw = []
    structural = []
    opcodes = []
    if not path.is_file():
        return instructions, raw, structural, opcodes
    for line in path.read_text(errors="ignore").splitlines():
        match = ASM_LINE.match(line)
        if not match:
            continue
        address = int(match.group(1), 16)
        text = match.group(2).strip().lower()
        parts = text.split(None, 1)
        op = parts[0].lstrip("_")
        operands = parts[1] if len(parts) > 1 else ""
        raw_operand = normalize_operands(op, operands, address, function_address, False)
        structural_operand = normalize_operands(op, operands, address, function_address, True)
        raw_token = op + (" " + raw_operand if raw_operand else "")
        structural_token = op + (" " + structural_operand if structural_operand else "")
        instructions.append((address, op, operands))
        raw.append(raw_token)
        structural.append(structural_token)
        opcodes.append(op)
    return instructions, raw, structural, opcodes


def make_record(row: dict[str, str], source: str, module: str, root: Path, classification: str = "") -> FunctionRecord:
    address = int(row["address"], 16)
    asm_path = root / "asm" / (row["address"].lower() + ".asm")
    c_path = root / "c" / (row["address"].lower() + ".c")
    instructions, raw, structural, opcodes = parse_assembly(asm_path, address)
    record = FunctionRecord(
        key=f"{source}:{module}:{address:08x}",
        source=source,
        module=module,
        address=address,
        name=row.get("name", ""),
        size_bytes=int(row.get("size_bytes", row.get("size", "0")) or 0),
        status=row.get("status", ""),
        classification=classification,
        asm_path=asm_path,
        c_path=c_path,
        instructions=instructions,
        raw_tokens=raw,
        structural_tokens=structural,
        opcode_tokens=opcodes,
        raw_signature=sha("\n".join(raw)) if raw else "",
        structural_signature=sha("\n".join(structural)) if structural else "",
        opcode_signature=sha("\n".join(opcodes)) if opcodes else "",
        instruction_count=len(instructions),
        call_count=sum(op in CALL_OPS for op in opcodes),
        branch_count=sum(op.startswith("b") or op in {"j", "jal", "jr", "jalr"} for op in opcodes),
        load_count=sum(op.startswith(LOAD_PREFIXES) and op not in {"lui", "li"} for op in opcodes),
        store_count=sum(op.startswith(STORE_PREFIXES) and op not in {"sll", "srl", "sra", "slt", "slti"} for op in opcodes),
        return_count=sum(op == "jr" for op in opcodes),
    )
    return record


def load_functions() -> tuple[list[FunctionRecord], dict[str, dict[str, str]], dict[str, dict[str, str]]]:
    classification_rows = read_csv(ROOT / "reference" / "function_classification.csv")
    classification = {row["address"].lower(): row for row in classification_rows}
    records: list[FunctionRecord] = []
    main_rows = read_csv(MAIN_EXPORT / "functions.csv")
    for row in main_rows:
        records.append(make_record(row, "main", "MAIN", MAIN_EXPORT, classification.get(row["address"].lower(), {}).get("classification", "")))
    for module_root in sorted(OVERLAY_EXPORT.iterdir()):
        if not module_root.is_dir() or module_root.name == "logs":
            continue
        functions_path = module_root / "functions.csv"
        if not functions_path.is_file():
            continue
        for row in read_csv(functions_path):
            records.append(make_record(row, "overlay", module_root.name, module_root))
    by_key = {record.key: record for record in records}
    return records, classification, by_key


def load_resident_evidence(records: list[FunctionRecord], classification: dict[str, dict[str, str]]) -> None:
    by_caller: dict[tuple[str, int], list[dict[str, str]]] = defaultdict(list)
    for path in sorted(OVERLAY_EXPORT.glob("*/resident_references.csv")):
        module = path.parent.name
        for row in read_csv(path):
            caller = parse_int(row["caller"])
            if caller is not None:
                by_caller[(module, caller)].append(row)
    module_functions: defaultdict[str, list[FunctionRecord]] = defaultdict(list)
    for record in records:
        if record.source == "overlay":
            module_functions[record.module].append(record)
    for functions in module_functions.values():
        functions.sort(key=lambda item: item.address)
    for (module, caller), evidence in by_caller.items():
        owner = next((record for record in module_functions[module]
                      if record.address <= caller < record.address + max(record.size_bytes, 1)), None)
        if owner is None:
            owner = next((record for record in module_functions[module] if record.address == caller), None)
        if owner is None:
            continue
        owner.resident_targets.extend(row["target"].lower() for row in evidence)
        owner.resident_names.extend(row["name"] for row in evidence)
        owner.resident_classes.extend(row["classification"] for row in evidence)


def load_x4_subsystems() -> dict[int, tuple[str, str, str]]:
    result = {}
    path = ROOT / "reference" / "mm8_x4_function_matches.csv"
    if not path.is_file():
        return result
    for row in read_csv(path):
        address = parse_int(row.get("mm8_address", ""))
        if address is None:
            continue
        confidence = row.get("confidence", "none")
        if confidence not in {"confirmed", "high", "medium"}:
            continue
        result[address] = (row.get("subsystem", "unclassified_game_logic"), confidence, row.get("x4_name", ""))
    return result


def subsystem_from_text(text: str) -> str:
    text = text.lower()
    if any(word in text for word in ("boss", "sigma", "colonel", "wily")):
        return "boss"
    if any(word in text for word in ("player", "megaman", "rockman", "zero")):
        return "player"
    if any(word in text for word in ("enemy", "foe", "maverick")):
        return "enemy"
    if any(word in text for word in ("collision", "hitbox", "damage", "hurt")):
        return "collision"
    if any(word in text for word in ("anim", "frame")):
        return "animation"
    if any(word in text for word in ("render", "sprite", "draw", "texture", "otag")):
        return "rendering"
    if any(word in text for word in ("effect", "particle", "flash", "smoke", "explosion")):
        return "environmental_effect"
    if any(word in text for word in ("stage", "background", "camera", "scroll", "tile")):
        return "stage_environment"
    if any(word in text for word in ("object", "alloc", "pool", "spawn", "despawn")):
        return "object_management"
    if any(word in text for word in ("move", "gravity", "velocity", "speed")):
        return "movement"
    return "unclassified"


def classify_subsystems(records: list[FunctionRecord], family_members: dict[str, list[FunctionRecord]]) -> None:
    x4 = load_x4_subsystems()
    object_rows = read_csv(ROOT / "reference" / "object_function_candidates.csv")
    object_by_address = {row["address"].lower(): row for row in object_rows}
    known_semantic_targets = {
        "80104c34": "movement", "80104c58": "movement", "80104c9c": "movement",
        "80104ccc": "movement", "80104d00": "movement", "80104d18": "movement",
        "8010488c": "animation", "801049c0": "animation", "8010757c": "collision",
        "8010582c": "object_management", "80105628": "object_management",
        "801056b4": "environmental_effect", "801056f4": "object_management",
        "80105770": "environmental_effect", "80105864": "object_management",
    }
    sdk_render_words = ("draw", "loadimage", "loadclut", "putdraw", "drawotag", "setdraw")
    for record in records:
        scores: Counter[str] = Counter()
        evidence: defaultdict[str, list[str]] = defaultdict(list)
        text = " ".join((record.name, " ".join(record.resident_names), " ".join(record.resident_classes)))
        direct = subsystem_from_text(text)
        if direct != "unclassified":
            scores[direct] += 2
            evidence[direct].append("name/classification text")
        for target, name, cls in zip(record.resident_targets, record.resident_names, record.resident_classes):
            subsystem = known_semantic_targets.get(target)
            object_row = object_by_address.get(target)
            if object_row:
                subsystem = subsystem or subsystem_from_text(object_row.get("subsystem", "") + " " + object_row.get("label", ""))
            if not subsystem and any(word in name.lower() for word in sdk_render_words):
                subsystem = "rendering"
            if subsystem and subsystem != "unclassified":
                scores[subsystem] += 4
                evidence[subsystem].append(f"resident target {target} {name}")
        if record.address in x4:
            subsystem, confidence, x4_name = x4[record.address]
            mapped = subsystem_from_text(subsystem + " " + x4_name)
            if mapped != "unclassified":
                scores[mapped] += 3 if confidence in {"confirmed", "high"} else 1
                evidence[mapped].append(f"existing X4 comparison {confidence}: {x4_name}")
        for family_record in family_members.get(record.family_id, []):
            if family_record is record:
                continue
            # Propagate only clean evidence labels.  An ambiguity label is a
            # result, not evidence, and must not be recursively nested into
            # later labels as families are traversed.
            if (family_record.subsystem != "unclassified"
                    and not family_record.subsystem.startswith("ambiguous:")):
                scores[family_record.subsystem] += 2
                evidence[family_record.subsystem].append(f"family member {family_record.key}")
        if scores:
            subsystem, score = scores.most_common(1)[0]
            tied = [name for name, value in scores.items() if value == score]
            if len(tied) > 1:
                record.subsystem = "ambiguous:" + "/".join(sorted(tied))
                record.subsystem_confidence = "speculative"
            else:
                record.subsystem = subsystem
                record.subsystem_confidence = "high" if score >= 4 and any("resident target" in item for item in evidence[subsystem]) else "medium"
            record.subsystem_evidence = " | ".join(evidence[subsystem][:8])
        else:
            record.subsystem = "unclassified"
            record.subsystem_confidence = "none"
            record.subsystem_evidence = "No direct semantic evidence; generic address-named function."


class UnionFind:
    def __init__(self, keys: list[str]):
        self.parent = {key: key for key in keys}

    def find(self, key: str) -> str:
        while self.parent[key] != key:
            self.parent[key] = self.parent[self.parent[key]]
            key = self.parent[key]
        return key

    def union(self, a: str, b: str) -> None:
        a, b = self.find(a), self.find(b)
        if a != b:
            self.parent[b] = a


def cross_origin(records: list[FunctionRecord]) -> bool:
    overlays = {record.module for record in records if record.source == "overlay"}
    return len(overlays) >= 2 or (bool(overlays) and any(record.source == "main" for record in records))


def build_families(records: list[FunctionRecord]) -> tuple[dict[str, list[FunctionRecord]], list[dict[str, object]], list[dict[str, object]]]:
    by_key = {record.key: record for record in records if record.instruction_count >= 3}
    union = UnionFind(list(by_key))
    groups: dict[tuple[str, str], list[FunctionRecord]] = defaultdict(list)
    for record in by_key.values():
        groups[("exact", record.raw_signature)].append(record)
        groups[("structural", record.structural_signature)].append(record)
    for (kind, _), members in groups.items():
        if len(members) < 2 or not cross_origin(members):
            continue
        # Union through one representative.  Pairwise union is needlessly
        # quadratic for common short routines, while preserving the complete
        # family membership and signature evidence.
        representative = members[0]
        for member in members[1:]:
            union.union(representative.key, member.key)
    family_members: dict[str, list[FunctionRecord]] = defaultdict(list)
    for record in records:
        if record.key in by_key:
            family_members[union.find(record.key)].append(record)
    # Assign deterministic family IDs after filtering out same-origin groups.
    ordered = sorted(family_members.values(), key=lambda members: min(item.key for item in members))
    family_members = {}
    family_rows = []
    next_id = 1
    exact_keys = set()
    for (kind, _), members in groups.items():
        if kind == "exact" and len(members) >= 2 and cross_origin(members):
            exact_keys.update(member.key for member in members)
    for members in ordered:
        if not cross_origin(members):
            continue
        family_id = f"F{next_id:04d}"
        next_id += 1
        family_members[family_id] = sorted(members, key=lambda item: item.key)
        for member in members:
            member.family_id = family_id
        exact = any(member.key in exact_keys for member in members)
        origins = sorted({member.module for member in members if member.source == "overlay"})
        confidence = "exact" if exact else "structural"
        family_type = "shared_engine" if len(origins) >= 2 else "main_overlay_correspondence"
        family_rows.append({
            "family_id": family_id,
            "match_confidence": confidence,
            "family_type": family_type,
            "member_count": len(members),
            "overlay_modules": ";".join(origins),
            "has_main_member": any(member.source == "main" for member in members),
            "subsystems": ";".join(sorted({member.subsystem for member in members})),
            "addresses": ";".join(f"{member.source}:{member.module}:{member.address:08x}" for member in members),
            "evidence": "Exact normalized disassembly" if exact else "Structural fingerprint with address/call-target normalization",
        })
    match_rows = []
    for family_id, members in family_members.items():
        confidence = next(row["match_confidence"] for row in family_rows if row["family_id"] == family_id)
        # Keep one representative per source/module in the pair report.  The
        # family_members table retains every member, so this bounds CSV size
        # without losing duplicate/equivalence membership.
        representatives = {}
        for member in members:
            representatives.setdefault((member.source, member.module), member)
        for a, b in combinations(representatives.values(), 2):
            match_rows.append({
                "family_id": family_id,
                "match_type": confidence,
                "confidence": confidence,
                "left_source": a.source,
                "left_module": a.module,
                "left_address": f"0x{a.address:08x}",
                "left_name": a.name,
                "right_source": b.source,
                "right_module": b.module,
                "right_address": f"0x{b.address:08x}",
                "right_name": b.name,
                "instruction_count_left": a.instruction_count,
                "instruction_count_right": b.instruction_count,
                "evidence": "same exact disassembly fingerprint" if confidence == "exact" else "same structural fingerprint after local branch and resident call normalization",
            })
    return family_members, family_rows, match_rows


def speculative_matches(records: list[FunctionRecord], existing_pairs: set[tuple[str, str]]) -> list[dict[str, object]]:
    grams_by_key = {record.key: set(zip(record.opcode_tokens, record.opcode_tokens[1:], record.opcode_tokens[2:])) for record in records if len(record.opcode_tokens) >= 5}
    postings: defaultdict[tuple[str, str, str], list[str]] = defaultdict(list)
    for key, grams in grams_by_key.items():
        for gram in grams:
            postings[gram].append(key)
    # Very common n-grams carry little identity and dominate runtime.
    index = {gram: keys for gram, keys in postings.items() if len(keys) <= 80}
    by_key = {record.key: record for record in records}
    rows = []
    for record in records:
        if record.source != "overlay" or len(record.opcode_tokens) < 5:
            continue
        votes: Counter[str] = Counter()
        for gram in sorted(grams_by_key[record.key]):
            for other_key in index.get(gram, []):
                other = by_key[other_key]
                if other_key == record.key or (other.source == "overlay" and other.module == record.module):
                    continue
                votes[other_key] += 1
        ranked = []
        for other_key, vote in sorted(votes.items(), key=lambda item: (-item[1], item[0]))[:12]:
            other = by_key[other_key]
            pair = tuple(sorted((record.key, other.key)))
            if pair in existing_pairs:
                continue
            size = min(len(record.opcode_tokens), len(other.opcode_tokens)) / max(len(record.opcode_tokens), len(other.opcode_tokens))
            if size < 0.55:
                continue
            seq = SequenceMatcher(None, record.opcode_tokens, other.opcode_tokens, autojunk=False).ratio()
            gram_union = grams_by_key[record.key] | grams_by_key[other.key]
            gram_intersection = grams_by_key[record.key] & grams_by_key[other.key]
            gram_score = len(gram_intersection) / len(gram_union) if gram_union else 0.0
            feature = 1.0 if (record.call_count, record.branch_count, record.load_count, record.store_count) == (other.call_count, other.branch_count, other.load_count, other.store_count) else 0.0
            score = 0.45 * seq + 0.35 * gram_score + 0.15 * size + 0.05 * feature
            if score >= 0.67:
                ranked.append((score, seq, gram_score, size, other))
        ranked.sort(key=lambda item: (-item[0], item[4].key))
        for score, seq, gram_score, size, other in ranked[:3]:
            pair = tuple(sorted((record.key, other.key)))
            existing_pairs.add(pair)
            confidence = "structural" if score >= 0.82 else "speculative"
            rows.append({
                "family_id": record.family_id or other.family_id,
                "match_type": "near_structural",
                "confidence": confidence,
                "left_source": record.source,
                "left_module": record.module,
                "left_address": f"0x{record.address:08x}",
                "left_name": record.name,
                "right_source": other.source,
                "right_module": other.module,
                "right_address": f"0x{other.address:08x}",
                "right_name": other.name,
                "instruction_count_left": record.instruction_count,
                "instruction_count_right": other.instruction_count,
                "score": f"{score:.4f}",
                "sequence_score": f"{seq:.4f}",
                "ngram_score": f"{gram_score:.4f}",
                "size_score": f"{size:.4f}",
                "evidence": "Near structural opcode/control-flow match; branch targets, resident references, and constants may differ.",
            })
    return rows


def load_unresolved(records: list[FunctionRecord], classification: dict[str, dict[str, str]], family_members: dict[str, list[FunctionRecord]]) -> list[dict[str, object]]:
    module_functions: defaultdict[str, list[FunctionRecord]] = defaultdict(list)
    for record in records:
        if record.source == "overlay":
            module_functions[record.module].append(record)
    for functions in module_functions.values():
        functions.sort(key=lambda item: item.address)
    main_functions = []
    for row in read_csv(MAIN_EXPORT / "functions.csv"):
        address = int(row["address"], 16)
        size = int(row.get("size", "0") or 0)
        main_functions.append((address, address + size, row["name"]))
    target_counts = Counter()
    raw_rows = []
    for path in sorted(OVERLAY_EXPORT.glob("*/unresolved_calls.csv")):
        module = path.parent.name
        for row in read_csv(path):
            target = int(row["target"], 16)
            target_counts[target] += 1
            raw_rows.append((module, row, target))
    object_rows = read_csv(ROOT / "reference" / "object_function_candidates.csv")
    object_candidates = [(int(row["address"], 16), row) for row in object_rows]
    result = []
    for module, row, target in raw_rows:
        caller_address = int(row["caller"], 16)
        caller = next((record for record in module_functions[module]
                       if record.address <= caller_address < record.address + max(record.size_bytes, 1)), None)
        containing = next((item for item in main_functions if item[0] <= target < item[1]), None)
        nearest = min(object_candidates, key=lambda item: abs(item[0] - target)) if object_candidates else None
        if containing:
            category = "resident_function_interior_target"
            confidence = "high"
            evidence = f"target falls inside main export {containing[2]} at 0x{containing[0]:08x}"
        elif MAIN_LO <= target < MAIN_HI:
            category = "unresolved_resident_code_target"
            confidence = "high"
            evidence = "target lies in the resident executable code range but has no exported function entry"
        elif OVERLAY_LO <= target < OVERLAY_HI:
            category = "unresolved_overlay_region_target"
            confidence = "speculative"
            evidence = "target lies in the shared overlay address region"
        else:
            category = "unresolved_external_target"
            confidence = "low"
            evidence = "target lies outside the verified main and overlay code ranges"
        if target_counts[target] >= 2:
            shared_label = "repeated across modules"
            evidence += "; " + shared_label
            if category == "unresolved_resident_code_target":
                category = "repeated_shared_resident_target"
                confidence = "medium"
        nearest_label = ""
        nearest_subsystem = "unclassified"
        if nearest and abs(nearest[0] - target) <= 0x80:
            nearest_label = nearest[1].get("candidate_role", nearest[1].get("label", ""))
            nearest_subsystem = subsystem_from_text(nearest[1].get("subsystem", "") + " " + nearest_label)
            evidence += f"; nearest documented object candidate 0x{nearest[0]:08x} ({nearest_label})"
        caller_subsystem = caller.subsystem if caller else "unclassified"
        result.append({
            "module": module,
            "caller": row["caller"],
            "caller_name": caller.name if caller else "",
            "caller_family": caller.family_id if caller else "",
            "caller_subsystem": caller_subsystem,
            "target": row["target"],
            "reference_type": row["reference_type"],
            "reason": row["reason"],
            "target_frequency_across_overlays": target_counts[target],
            "classification": category,
            "confidence": confidence,
            "nearest_candidate_subsystem": nearest_subsystem,
            "nearest_candidate_label": nearest_label,
            "evidence": evidence,
        })
    return result


def subsystem_rows(records: list[FunctionRecord]) -> list[dict[str, object]]:
    return [{
        "source": record.source,
        "module": record.module,
        "address": f"0x{record.address:08x}",
        "name": record.name,
        "family_id": record.family_id,
        "subsystem": record.subsystem,
        "confidence": record.subsystem_confidence,
        "evidence": record.subsystem_evidence,
    } for record in records]


def module_summary_rows(records: list[FunctionRecord], unresolved_rows: list[dict[str, object]], family_rows: list[dict[str, object]]) -> list[dict[str, object]]:
    family_confidence = {row["family_id"]: row["match_confidence"] for row in family_rows}
    result = []
    for module in sorted({record.module for record in records if record.source == "overlay"}):
        module_records = [record for record in records if record.source == "overlay" and record.module == module]
        module_unresolved = [row for row in unresolved_rows if row["module"] == module]
        subsystem_counts = Counter(record.subsystem for record in module_records)
        result.append({
            "module": module,
            "function_count": len(module_records),
            "family_member_count": sum(bool(record.family_id) for record in module_records),
            "exact_family_members": sum(family_confidence.get(record.family_id) == "exact" for record in module_records),
            "structural_family_members": sum(family_confidence.get(record.family_id) == "structural" for record in module_records),
            "unresolved_call_count": len(module_unresolved),
            "clean_subsystem_labels": sum(record.subsystem not in {"unclassified"} and not record.subsystem.startswith("ambiguous:") for record in module_records),
            "unclassified_count": subsystem_counts["unclassified"],
            "subsystem_counts": ";".join(f"{name}={count}" for name, count in sorted(subsystem_counts.items())),
        })
    return result


def unresolved_target_rows(unresolved_rows: list[dict[str, object]]) -> list[dict[str, object]]:
    grouped: defaultdict[str, list[dict[str, object]]] = defaultdict(list)
    for row in unresolved_rows:
        grouped[str(row["target"]).lower()].append(row)
    result = []
    for target, rows in sorted(grouped.items(), key=lambda item: (-len(item[1]), item[0])):
        first = rows[0]
        result.append({
            "target": target,
            "reference_count": len(rows),
            "module_count": len({row["module"] for row in rows}),
            "modules": ";".join(sorted({row["module"] for row in rows})),
            "classification": first["classification"],
            "confidence": first["confidence"],
            "nearest_candidate_subsystem": first["nearest_candidate_subsystem"],
            "nearest_candidate_label": first["nearest_candidate_label"],
            "evidence": first["evidence"],
        })
    return result


def make_database(records: list[FunctionRecord], family_rows: list[dict[str, object]], family_members: dict[str, list[FunctionRecord]], match_rows: list[dict[str, object]], unresolved_rows: list[dict[str, object]]) -> None:
    if DB_PATH.exists():
        DB_PATH.unlink()
    connection = sqlite3.connect(DB_PATH)
    try:
        connection.executescript("""
        CREATE TABLE metadata (key TEXT PRIMARY KEY, value TEXT NOT NULL);
        CREATE TABLE functions (
            function_key TEXT PRIMARY KEY, source TEXT, module TEXT, address TEXT,
            name TEXT, size_bytes INTEGER, instruction_count INTEGER, raw_signature TEXT,
            structural_signature TEXT, opcode_signature TEXT, call_count INTEGER,
            branch_count INTEGER, load_count INTEGER, store_count INTEGER, return_count INTEGER,
            classification TEXT, family_id TEXT, subsystem TEXT, subsystem_confidence TEXT,
            subsystem_evidence TEXT
        );
        CREATE TABLE families (
            family_id TEXT PRIMARY KEY, match_confidence TEXT, family_type TEXT,
            member_count INTEGER, overlay_modules TEXT, has_main_member INTEGER,
            subsystems TEXT, addresses TEXT, evidence TEXT
        );
        CREATE TABLE family_members (family_id TEXT, function_key TEXT, source TEXT, module TEXT, address TEXT);
        CREATE TABLE matches (match_type TEXT, confidence TEXT, family_id TEXT, left_key TEXT, right_key TEXT, score TEXT, evidence TEXT);
        CREATE TABLE unresolved_calls (
            module TEXT, caller TEXT, caller_name TEXT, caller_family TEXT, caller_subsystem TEXT,
            target TEXT, reference_type TEXT, reason TEXT, target_frequency_across_overlays INTEGER,
            classification TEXT, confidence TEXT, nearest_candidate_subsystem TEXT,
            nearest_candidate_label TEXT, evidence TEXT
        );
        """)
        connection.executemany("INSERT INTO metadata VALUES (?, ?)", [
            ("method", "exact disassembly and address-normalized structural fingerprints"),
            ("raw_byte_identity", "not provable from ASM exports without raw instruction words"),
            ("overlay_function_count", str(sum(record.source == "overlay" for record in records))),
            ("main_function_count", str(sum(record.source == "main" for record in records))),
        ])
        connection.executemany(
            "INSERT INTO functions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            [(record.key, record.source, record.module, f"0x{record.address:08x}", record.name,
              record.size_bytes, record.instruction_count, record.raw_signature,
              record.structural_signature, record.opcode_signature, record.call_count,
              record.branch_count, record.load_count, record.store_count, record.return_count,
              record.classification, record.family_id, record.subsystem,
              record.subsystem_confidence, record.subsystem_evidence) for record in records],
        )
        connection.executemany(
            "INSERT INTO families VALUES (?,?,?,?,?,?,?,?,?)",
            [(row["family_id"], row["match_confidence"], row["family_type"], row["member_count"],
              row["overlay_modules"], int(row["has_main_member"]), row["subsystems"],
              row["addresses"], row["evidence"]) for row in family_rows],
        )
        connection.executemany(
            "INSERT INTO family_members VALUES (?,?,?,?,?)",
            [(family_id, record.key, record.source, record.module, f"0x{record.address:08x}")
             for family_id, members in family_members.items() for record in members],
        )
        connection.executemany(
            "INSERT INTO matches VALUES (?,?,?,?,?,?,?)",
            [(row.get("match_type", ""), row.get("confidence", ""), row.get("family_id", ""),
              f"{row['left_source']}:{row['left_module']}:{row['left_address']}",
              f"{row['right_source']}:{row['right_module']}:{row['right_address']}",
              row.get("score", ""), row.get("evidence", "")) for row in match_rows],
        )
        connection.executemany(
            "INSERT INTO unresolved_calls VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            [tuple(row.get(field, "") for field in (
                "module", "caller", "caller_name", "caller_family", "caller_subsystem", "target",
                "reference_type", "reason", "target_frequency_across_overlays", "classification",
                "confidence", "nearest_candidate_subsystem", "nearest_candidate_label", "evidence"))
             for row in unresolved_rows],
        )
        connection.commit()
    finally:
        connection.close()


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    records, classification, _ = load_functions()
    load_resident_evidence(records, classification)
    family_members, family_rows, exact_structural_matches = build_families(records)
    classify_subsystems(records, family_members)
    existing_pairs = set()
    for row in exact_structural_matches:
        left = f"{row['left_source']}:{row['left_module']}:{row['left_address']}"
        right = f"{row['right_source']}:{row['right_module']}:{row['right_address']}"
        existing_pairs.add(tuple(sorted((left, right))))
    near_matches = speculative_matches(records, existing_pairs)
    all_matches = exact_structural_matches + near_matches
    unresolved_rows = load_unresolved(records, classification, family_members)

    fingerprint_rows = []
    for record in records:
        fingerprint_rows.append({
            "function_key": record.key,
            "source": record.source,
            "module": record.module,
            "address": f"0x{record.address:08x}",
            "name": record.name,
            "classification": record.classification,
            "size_bytes": record.size_bytes,
            "instruction_count": record.instruction_count,
            "raw_disassembly_sha256": record.raw_signature,
            "structural_sha256": record.structural_signature,
            "opcode_sha256": record.opcode_signature,
            "call_count": record.call_count,
            "branch_count": record.branch_count,
            "load_count": record.load_count,
            "store_count": record.store_count,
            "return_count": record.return_count,
            "family_id": record.family_id,
            "subsystem": record.subsystem,
            "subsystem_confidence": record.subsystem_confidence,
            "subsystem_evidence": record.subsystem_evidence,
        })
    write_csv(OUT / "function_fingerprints.csv", fingerprint_rows)
    write_csv(OUT / "function_families.csv", family_rows)
    write_csv(OUT / "family_members.csv", [
        {"family_id": family_id, "source": record.source, "module": record.module,
         "address": f"0x{record.address:08x}", "name": record.name,
         "subsystem": record.subsystem, "subsystem_confidence": record.subsystem_confidence}
        for family_id, members in family_members.items() for record in members
    ])
    write_csv(OUT / "function_matches.csv", all_matches)
    write_csv(OUT / "unresolved_call_classification.csv", unresolved_rows)
    write_csv(OUT / "subsystem_evidence.csv", subsystem_rows(records))
    module_rows = module_summary_rows(records, unresolved_rows, family_rows)
    target_rows = unresolved_target_rows(unresolved_rows)
    write_csv(OUT / "module_summary.csv", module_rows)
    write_csv(OUT / "unresolved_target_inventory.csv", target_rows)
    make_database(records, family_rows, family_members, all_matches, unresolved_rows)

    overlay_records = [record for record in records if record.source == "overlay"]
    families_with_overlay = [members for members in family_members.values() if any(item.source == "overlay" for item in members)]
    collapsed_overlay_keys = set()
    for members in families_with_overlay:
        collapsed_overlay_keys.update(item.key for item in members if item.source == "overlay")
    overlay_unique = len(overlay_records) - sum(
        sum(item.source == "overlay" for item in members) - 1
        for members in families_with_overlay
        if sum(item.source == "overlay" for item in members) > 1
    )
    exact_families = sum(row["match_confidence"] == "exact" for row in family_rows)
    structural_families = sum(row["match_confidence"] == "structural" for row in family_rows)
    shared_engine_families = sum(row["family_type"] == "shared_engine" for row in family_rows)
    subsystem_counts = Counter(record.subsystem for record in overlay_records)
    unresolved_counts = Counter(row["classification"] for row in unresolved_rows)
    confidence_counts = Counter(row["confidence"] for row in all_matches)
    family_match_counts = Counter(row["confidence"] for row in exact_structural_matches)
    near_match_counts = Counter(row["confidence"] for row in near_matches)
    stage_specific_candidates = sum(
        record.source == "overlay" and not record.family_id for record in overlay_records
    )
    summary = []
    summary.append("# Cross-overlay function comparison and classification")
    summary.append("")
    summary.append("This is a read-only research pass over the existing main executable and 15 production overlay exports.")
    summary.append("")
    summary.append("## Coverage")
    summary.append("")
    summary.append(f"- Main export functions: **{sum(record.source == 'main' for record in records)}**")
    summary.append(f"- Overlay export functions: **{len(overlay_records)}**")
    summary.append(f"- Overlay modules: **{len({record.module for record in overlay_records})}**")
    summary.append(f"- Unresolved direct calls classified: **{len(unresolved_rows)}**")
    summary.append("")
    summary.append("## Fingerprints and families")
    summary.append("")
    summary.append("Fingerprints include exact disassembly text, opcode sequences, and structural sequences that normalize local branch targets, overlay-local addresses, and resident call targets. The ASM exports do not contain raw instruction words, so exact groups are exact disassembly matches rather than a claim of byte identity.")
    summary.append("")
    summary.append(f"- Exact families: **{exact_families}**")
    summary.append(f"- Structural families: **{structural_families}**")
    summary.append(f"- Shared-engine families spanning multiple overlays: **{shared_engine_families}**")
    summary.append(f"- Exact/structural family pair evidence: **{len(exact_structural_matches)}** ({dict(family_match_counts)})")
    summary.append(f"- Near structural/speculative match rows: **{len(near_matches)}** ({dict(near_match_counts)})")
    summary.append(f"- Estimated unique overlay implementations after exact/structural deduplication: **{overlay_unique}**")
    summary.append(f"- Estimated deduplication savings: **{len(overlay_records) - overlay_unique}** overlay function records")
    summary.append(f"- Single-overlay stage-specific candidates without a family: **{stage_specific_candidates}**; this is a research candidate count, not proof of unique source implementations.")
    summary.append("")
    summary.append("## Subsystem evidence")
    summary.append("")
    summary.append("Subsystem labels are evidence-weighted and non-definitive. Stronger evidence comes from documented resident object/animation/collision routines, known rendering SDK references, and existing main/X4 comparison anchors; generic address-named functions remain unclassified.")
    summary.append("")
    for subsystem, count in sorted(subsystem_counts.items(), key=lambda item: (-item[1], item[0])):
        summary.append(f"- `{subsystem}`: {count} overlay functions")
    summary.append("")
    summary.append("## Unresolved direct calls")
    summary.append("")
    summary.append("All 381 unresolved calls remain unresolved at the target-function level. Repeated targets across modules are marked as shared-resident-target candidates, not assigned definitive names.")
    summary.append("")
    for category, count in sorted(unresolved_counts.items(), key=lambda item: (-item[1], item[0])):
        summary.append(f"- `{category}`: {count}")
    summary.append("")
    summary.append("## Interpretation")
    summary.append("")
    summary.append("Families spanning multiple overlays are shared-engine candidates. Families that also contain a main executable function are main/overlay correspondence candidates. Overlay functions without a family are stage-specific candidates only; they may still be copied routines whose addresses or constants prevent a current match.")
    summary.append("")
    summary.append("Player, enemy, boss, rendering, collision, animation, and environmental-effect labels are retained with confidence and evidence in `subsystem_evidence.csv`; no definitive function names are assigned. Existing main executable and object-function classifications are treated as evidence, not rewritten.")
    summary.append("")
    summary.append("Direct evidence status for requested high-level categories:")
    summary.append("")
    summary.append("- Player, enemy, boss, and rendering: no defensible direct labels from the current exported names, resident classifications, or documented anchors; these remain unassigned research categories, not evidence of absence.")
    summary.append("- Animation, object management, movement, collision, and environmental effects: evidence-backed candidates are present, with confidence and rationale retained per function.")
    summary.append("")
    summary.append("## Per-module audit")
    summary.append("")
    summary.append("| Module | Functions | Family members | Exact members | Structural members | Unresolved calls | Unclassified |")
    summary.append("|---|---:|---:|---:|---:|---:|---:|")
    for row in module_rows:
        summary.append(f"| {row['module']} | {row['function_count']} | {row['family_member_count']} | {row['exact_family_members']} | {row['structural_family_members']} | {row['unresolved_call_count']} | {row['unclassified_count']} |")
    summary.append("")
    summary.append("Top repeated unresolved targets are listed in `unresolved_target_inventory.csv`; target-level resolution remains open for all 381 references.")
    summary.append("")
    summary.append("## Outputs")
    summary.append("")
    summary.append("- `overlay_comparison.sqlite`: comparison database")
    summary.append("- `function_fingerprints.csv`: normalized signatures and fingerprints")
    summary.append("- `function_families.csv` / `family_members.csv`: duplicate/equivalence families")
    summary.append("- `function_matches.csv`: exact, structural, and speculative pair evidence")
    summary.append("- `unresolved_call_classification.csv`: all 381 unresolved direct calls")
    summary.append("- `unresolved_target_inventory.csv`: deduplicated unresolved target frequencies")
    summary.append("- `module_summary.csv`: per-overlay audit totals")
    summary.append("- `subsystem_evidence.csv`: confidence-labeled subsystem evidence")
    (OUT / "comparison_summary.md").write_text("\n".join(summary) + "\n", encoding="utf-8")
    print(f"wrote {OUT}")
    print(f"functions={len(records)} overlays={len(overlay_records)} families={len(family_rows)} matches={len(all_matches)} unresolved={len(unresolved_rows)} unique_overlay_estimate={overlay_unique}")


if __name__ == "__main__":
    main()
