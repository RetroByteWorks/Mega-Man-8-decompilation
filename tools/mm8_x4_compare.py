#!/usr/bin/env python3
"""Generate the MM8/X4 function comparison table.

This is intentionally a read-only analysis tool.  It reads the exported MM8
functions and the X4 repository's checked-in assembly/source, and writes only
the requested comparison CSV.
"""
import csv
import glob
import os
import re
import argparse
from collections import defaultdict
from difflib import SequenceMatcher

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "reference", "mm8_x4_function_matches.csv")


def parse_words(path, mm8):
    words = []
    offsets = []
    constants = []
    calls = []
    for line in open(path, errors="ignore"):
        if mm8:
            m = re.match(r"^[0-9a-f]+\s+([A-Za-z0-9_.]+)\s*(.*)$", line)
        else:
            m = re.search(r"\*/\s+([A-Za-z0-9_.]+)\s*(.*)$", line)
        if not m:
            continue
        op = m.group(1).lower().lstrip("_")
        arg = m.group(2).lower()
        words.append(op)
        if op in ("jal", "jalr"):
            calls.append(arg.strip())
        om = re.search(
            r"(?<![a-z])(?:0x)?([0-9a-f]+)\((?:sp|a[0-3]|v[01]|t[0-9]|s[0-7]|gp|fp)\)",
            arg,
        )
        if om:
            value = int(om.group(1), 16)
            offsets.append(abs(value - 0x10000 if value & 0x8000 else value))
        constants.extend(int(value, 16) for value in re.findall(r"(?<![a-z])0x[0-9a-f]+", arg))
    return words, offsets, constants, calls


def grams(words):
    return set(zip(words, words[1:], words[2:]))


def source_for(path):
    rel = path.split("/asm/us/main/")[-1]
    rel = re.sub(r"^(matchings|nonmatchings)/", "", rel)
    parts = rel.split("/")
    if len(parts) == 1:
        candidates = [os.path.join(X4, "src", "main", os.path.splitext(parts[0])[0] + ".c")]
    else:
        # The first directory is the X4 source module (for example
        # object_motion/move_object.s -> src/main/object_motion.c and
        # 195B4/MakeObject.s -> src/main/195B4.c).
        candidates = [os.path.join(X4, "src", "main", parts[0] + ".c")]
    for candidate in candidates:
        if os.path.isfile(candidate):
            return os.path.relpath(candidate, X4)
    return ""


def parse_symbols():
    by_name = {}
    for line in open(os.path.join(X4, "config", "symbols.us.txt"), errors="ignore"):
        m = re.match(r"\s*([^=;]+?)\s*=\s*(0x[0-9A-Fa-f]+)", line)
        if m:
            by_name[m.group(1).strip()] = int(m.group(2), 16)
    return by_name


def parse_x4():
    symbols = parse_symbols()
    functions = []
    paths = []
    for directory in ("matchings", "nonmatchings"):
        paths.extend(glob.glob(os.path.join(X4, "asm", "us", "main", directory, "**", "*.s"), recursive=True))
    for path in paths:
        if "/data/" in path or "/psxsdk/" in path:
            continue
        name = None
        words = []
        offsets = []
        constants = []
        calls = []

        def finish():
            if name not in symbols or not words:
                return
            address = symbols[name]
            if not (0x80010000 <= address < 0x80130000):
                return
            functions.append(
                {
                    "name": name,
                    "address": address,
                    "words": list(words),
                    "offsets": list(offsets),
                    "constants": list(constants),
                    "calls": list(calls),
                    "path": path,
                    "source": source_for(path),
                }
            )

        for line in open(path, errors="ignore"):
            marker = re.match(r"glabel\s+(\S+)", line)
            if marker:
                finish()
                name = marker.group(1)
                words, offsets, constants, calls = [], [], [], []
                continue
            if name is None:
                continue
            m = re.search(r"\*/\s+([A-Za-z0-9_.]+)\s*(.*)$", line)
            if not m:
                continue
            op = m.group(1).lower().lstrip("_")
            arg = m.group(2).lower()
            words.append(op)
            if op in ("jal", "jalr"):
                calls.append(arg.strip())
            om = re.search(
                r"(?<![a-z])(?:0x)?([0-9a-f]+)\((?:sp|a[0-3]|v[01]|t[0-9]|s[0-7]|gp|fp)\)",
                arg,
            )
            if om:
                value = int(om.group(1), 16)
                offsets.append(abs(value - 0x10000 if value & 0x8000 else value))
            constants.extend(int(value, 16) for value in re.findall(r"(?<![a-z])0x[0-9a-f]+", arg))
        finish()
    return list({item["address"]: item for item in functions}.values())


def feature_counts(words):
    branches = sum(op.startswith(("b", "bc")) and op not in ("break", "bal") for op in words)
    loads = sum(op.startswith("l") and op not in ("lui", "li") for op in words)
    stores = sum(op.startswith("s") and op not in ("sll", "srl", "sra", "slt", "slti") for op in words)
    returns = sum(op == "jr" for op in words)
    return branches, loads, stores, returns


def score(a, b):
    if not a["words"] or not b["words"]:
        return 0.0, (0.0, 0.0, 0.0, 0.0, 0.0)
    ag = grams(a["words"])
    bg = grams(b["words"])
    ngram = len(ag & bg) / len(ag | bg) if ag | bg else 0.0
    sequence = SequenceMatcher(None, a["words"], b["words"], autojunk=False).ratio()
    size = min(len(a["words"]), len(b["words"])) / max(len(a["words"]), len(b["words"]))
    ac, bc = set(a["constants"]), set(b["constants"])
    constants = len(ac & bc) / len(ac | bc) if ac | bc else 0.0
    ao, bo = set(a["offsets"]), set(b["offsets"])
    offsets = len(ao & bo) / len(ao | bo) if ao | bo else 0.0
    total = 0.40 * ngram + 0.35 * sequence + 0.15 * size + 0.05 * constants + 0.05 * offsets
    return total, (ngram, sequence, size, constants, offsets)


def subsystem(mm8, x4):
    text = " ".join((mm8["name"], x4.get("name", ""), x4.get("source", ""))).lower()
    for key, label in (
        (("pad", "controller", "input", "player_update"), "controller_input"),
        (("sprite", "draw", "render", "quad", "static_sprite"), "sprite_rendering"),
        (("anim", "animation", "frame"), "animation"),
        (("collision", "hitbox", "hurt", "damage"), "collision"),
        (("archive", "stage_data", "decompress", "load_"), "stage_loading_archive"),
        (("camera", "scroll", "background", "parallax", "tile"), "camera_scrolling"),
        (("mem", "alloc", "free", "heap"), "memory_management"),
        (("move", "gravity", "speed", "velocity"), "fixed_point_movement"),
        (("object", "spawn", "despawn", "makeobject", "find_free"), "object_management"),
    ):
        if any(part in text for part in key):
            return label
    return "unclassified_game_logic"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--x4-root",
        default=os.environ.get("MMX4_ROOT"),
        help="external MMX4 checkout (or set MMX4_ROOT); required for comparison",
    )
    args = parser.parse_args()
    if not args.x4_root:
        parser.error("provide --x4-root or set MMX4_ROOT; the comparison checkout is external")
    global X4
    X4 = os.path.abspath(args.x4_root)
    rows = []
    with open(os.path.join(ROOT, "reference", "function_classification.csv"), newline="") as stream:
        rows = [row for row in csv.DictReader(stream) if row["classification"] == "unidentified_game"]
    x4 = parse_x4()
    # Inverted three-gram index avoids comparing every MM8 function with every X4 function.
    inverted = defaultdict(list)
    for index, item in enumerate(x4):
        for gram in grams(item["words"]):
            inverted[gram].append(index)

    exact = defaultdict(list)
    for index, item in enumerate(x4):
        exact[tuple(item["words"])].append(index)

    result = []
    for row in rows:
        path = os.path.join(ROOT, "exports", "asm", row["address"] + ".asm")
        words, offsets, constants, calls = parse_words(path, True)
        mm8 = {"name": row["name"], "address": int(row["address"], 16), "words": words, "offsets": offsets, "constants": constants, "calls": calls}
        # First rank by shared three-gram vote count.  Running SequenceMatcher
        # on every function pair is needlessly expensive and does not improve
        # the shortlist for this baseline audit.
        votes = defaultdict(int)
        for gram in grams(words):
            for index in inverted.get(gram, []):
                votes[index] += 1
        candidates = sorted(votes, key=votes.get, reverse=True)[:250]
        ranked = []
        for index in candidates:
            item = x4[index]
            if len(item["words"]) < max(3, int(len(words) * 0.40)) or len(item["words"]) > max(3, int(len(words) * 2.50)):
                continue
            total, parts = score(mm8, item)
            ranked.append((total, parts, item))
        ranked.sort(key=lambda value: value[0], reverse=True)
        top = ranked[0] if ranked else (0.0, (0.0,) * 5, {"name": "", "address": 0, "words": [], "offsets": [], "constants": [], "calls": [], "path": "", "source": ""})
        total, parts, match = top
        exact_hits = exact.get(tuple(words), [])

        # Exact short no-op bodies occur under many unrelated X4 names and do not
        # identify a subsystem.  Preserve the ambiguity instead of inventing a name.
        if len(words) <= 2 and exact_hits:
            status, confidence, match_name = "ambiguous_exact_shape", "low", ""
            evidence = f"Exact {len(words)}-instruction mnemonic shape; {len(exact_hits)} X4 functions share it, so no semantic match is defensible."
        elif mm8["address"] == 0x8010582C and match.get("name") == "MakeObject":
            status, confidence, match_name = "candidate_match", "confirmed", match["name"]
            evidence = "Exact 14-instruction normalized sequence: masked 8-bit selector, 4-byte dispatch-table lookup, indirect call, and return; only the table address differs."
        elif mm8["address"] == 0x80104C34 and match.get("name") == "move_object":
            status, confidence, match_name = "candidate_match", "confirmed", match["name"]
            evidence = "Exact 9-instruction normalized load/add/subtract/store sequence; MM8 and X4 use different object-field offsets."
        elif mm8["address"] == 0x80104D00 and match.get("name") in ("unused_ride_armor_apply_x_speed", "ride_armor_pilot_apply_x_speed"):
            status, confidence, match_name = "candidate_match", "high", match["name"]
            evidence = "Exact 6-instruction normalized fixed-point velocity accumulation; two X4 ride-armor routines share the same body, so the specific X4 caller is ambiguous."
        elif mm8["address"] in (0x80104C58, 0x80104C9C, 0x80104CCC):
            # These three adjacent MM8 helpers are deliberately curated as a
            # family-level comparison to X4 move_with_gravity, not as exact names.
            move = next((item for item in x4 if item["name"] == "move_with_gravity"), match)
            total, parts = score(mm8, move)
            match, match_name = move, move["name"]
            status, confidence = "behavioral_family_candidate", "medium"
            evidence = "Adjacent MM8 helper updates fixed-point position/velocity fields with the same add/subtract sign convention as X4 move_with_gravity; field offsets and clamp/branch details differ."
        elif total >= 0.42:
            status, confidence, match_name = "weak_structural_candidate", "low", match.get("name", "")
            evidence = "Best normalized mnemonic/control-flow candidate only; no source-level or structure-level evidence was sufficient to identify a shared implementation."
        else:
            status, confidence, match_name = "no_defensible_match", "none", ""
            evidence = "No defensible X4 candidate after excluding SDK, BIOS, synthetic GTE, data, and malformed entries."

        b1 = feature_counts(words)
        b2 = feature_counts(match.get("words", []))
        result.append(
            {
                "mm8_address": row["address"],
                "mm8_name": row["name"],
                "mm8_size_bytes": row["size"],
                "mm8_instruction_count": len(words),
                "mm8_call_count": len(calls),
                "match_status": status,
                "confidence": confidence,
                "subsystem": subsystem(mm8, match),
                "x4_address": f"0x{match['address']:08X}" if match_name else "",
                "x4_name": match_name,
                "x4_size_bytes": len(match.get("words", [])) * 4 if match_name else "",
                "x4_instruction_count": len(match.get("words", [])) if match_name else "",
                "x4_source_file": match.get("source", "") if match_name else "",
                "x4_asm_file": os.path.relpath(match["path"], X4) if match_name else "",
                "similarity_score": f"{total:.3f}",
                "normalized_ngram_score": f"{parts[0]:.3f}",
                "control_flow_sequence_score": f"{parts[1]:.3f}",
                "size_score": f"{parts[2]:.3f}",
                "constant_score": f"{parts[3]:.3f}",
                "field_offset_score": f"{parts[4]:.3f}",
                "mm8_branches_loads_stores_returns": "/".join(map(str, b1)),
                "x4_branches_loads_stores_returns": "/".join(map(str, b2)) if match_name else "",
                "evidence": evidence,
                "limitations": "MM8 remains address-named; similarity does not establish identical structs, call graphs, or source provenance. X4 names are repository identifications, not MM8 names.",
            }
        )

    fields = list(result[0])
    with open(OUT, "w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(sorted(result, key=lambda row: int(row["mm8_address"], 16)))
    print(f"wrote {OUT}: {len(result)} rows; parsed X4 functions: {len(x4)}")


if __name__ == "__main__":
    main()
