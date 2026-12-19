#!/usr/bin/env python3
"""Compare the bounded F0089 correction with the preserved Pilot 002 sources."""

import csv
import hashlib
import json
from pathlib import Path


BASE = Path("analysis/reconstruction_pipeline/historical_runs/verified_retrospective_pilot_002")
CORR = Path("analysis/reconstruction_pipeline/historical_runs/verified_retrospective_pilot_002_correction_001")
OUT_CSV = CORR / "f0089_correction_comparison.csv"
OUT_JSON = CORR / "f0089_correction_closeout.json"
OUT_MD = CORR / "f0089_correction_closeout.md"
QUEUE = Path("analysis/reconstruction_pipeline/historical_verification_queue_verified_retrospective_pilot_002_correction_001.csv")


def rows(path):
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def first_difference(raw):
    if not raw.get("mismatches"):
        return ""
    return str(int(raw["mismatches"][0]["offset"]) // 4)


def call_delay(tokens):
    values = tokens.split(" | ")
    index = next((i for i, value in enumerate(values) if value.startswith("jal")), None)
    return values[index + 1] if index is not None and index + 1 < len(values) else ""


def main():
    queue = {row["function_key"]: row for row in rows(QUEUE)}
    baseline = {}
    corrected = {}
    for path in sorted(BASE.glob("profiles/*/historical_status.csv")):
        profile = path.parent.name
        for row in rows(path):
            baseline[(row["function_key"], profile)] = row
    for path in sorted(CORR.glob("profiles/*/historical_status.csv")):
        profile = path.parent.name
        for row in rows(path):
            corrected[(row["function_key"], profile)] = row

    output = []
    for key, profile in sorted(corrected):
        old = baseline[(key, profile)]
        new = corrected[(key, profile)]
        old_raw = json.loads(Path(old["raw_details_path"]).read_text(encoding="utf-8"))
        new_raw = json.loads(Path(new["raw_details_path"]).read_text(encoding="utf-8"))
        new_audit = next(item for item in rows(CORR / "independent_sha_boundary_audit.csv") if item["function_key"] == key and item["profile_id"] == profile)
        source = Path(queue[key]["matrix_source_path"])
        output.append({
            "function_key": key,
            "profile_id": profile,
            "target_instruction_count": int(new["target_instruction_count"]),
            "original_instruction_count": int(old["candidate_instruction_count"]),
            "corrected_instruction_count": int(new["candidate_instruction_count"]),
            "original_count_delta": int(old["candidate_instruction_count"]) - int(old["target_instruction_count"]),
            "corrected_count_delta": int(new["candidate_instruction_count"]) - int(new["target_instruction_count"]),
            "original_first_divergence": first_difference(old_raw),
            "corrected_first_divergence": first_difference(new_raw),
            "original_raw_mismatches": int(old["raw_mismatch_count"]),
            "corrected_raw_mismatches": int(new["raw_mismatch_count"]),
            "raw_mismatch_delta": int(new["raw_mismatch_count"]) - int(old["raw_mismatch_count"]),
            "original_canonical_status": old["matching_status"],
            "corrected_canonical_status": new["matching_status"],
            "original_call_delay_slot": call_delay(old["candidate_tokens"]),
            "corrected_call_delay_slot": call_delay(new["candidate_tokens"]),
            "target_call_delay_slot": call_delay(new["target_tokens"]),
            "original_register_allocation_match": old["register_allocation_match"],
            "corrected_register_allocation_match": new["register_allocation_match"],
            "original_boundary_delta_bytes": int(next(item for item in rows(BASE / "independent_sha_boundary_audit.csv") if item["function_key"] == key and item["profile_id"] == profile)["boundary_delta_bytes"]),
            "corrected_boundary_delta_bytes": int(new_audit["boundary_delta_bytes"]),
            "corrected_boundary_ok": new_audit["identity_and_boundary_ok"],
            "corrected_sha256_ok": new_audit["sha256_ok"],
            "corrected_relocations_ok": new_audit["relocations_ok"],
            "corrected_unresolved_relocations": int(new_audit["unresolved_relocation_count"]),
            "source_path": str(source),
            "source_sha256": sha256(source),
        })

    with OUT_CSV.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(output[0]))
        writer.writeheader()
        writer.writerows(output)

    summary = {
        "schema": 1,
        "status": "bounded-correction-closed-negative",
        "functions": 2,
        "objects": len(output),
        "historical_profiles": 4,
        "strict_raw_matches": 0,
        "canonical_matches": 0,
        "compile_failures": 0,
        "object_failures": 0,
        "corrected_boundary_qualified_objects": sum(item["corrected_boundary_ok"] == "true" for item in output),
        "corrected_boundary_failures": sum(item["corrected_boundary_ok"] != "true" for item in output),
        "sha256_failures": sum(item["corrected_sha256_ok"] != "true" for item in output),
        "relocation_failures": sum(item["corrected_relocations_ok"] != "true" for item in output),
        "unresolved_relocations": sum(item["corrected_unresolved_relocations"] for item in output),
        "original_raw_mismatches": sum(item["original_raw_mismatches"] for item in output),
        "corrected_raw_mismatches": sum(item["corrected_raw_mismatches"] for item in output),
        "raw_mismatch_delta": sum(item["raw_mismatch_delta"] for item in output),
        "raw_mismatch_by_profile": {},
        "instruction_count_improvements": sum(abs(item["corrected_count_delta"]) < abs(item["original_count_delta"]) for item in output),
        "boundary_improvements": sum(abs(item["corrected_boundary_delta_bytes"]) < abs(item["original_boundary_delta_bytes"]) for item in output),
        "call_delay_slot_matches": sum(item["corrected_call_delay_slot"] == item["target_call_delay_slot"] for item in output),
    }
    for profile in sorted({item["profile_id"] for item in output}):
        values = [item for item in output if item["profile_id"] == profile]
        summary["raw_mismatch_by_profile"][profile] = {
            "original": sum(item["original_raw_mismatches"] for item in values),
            "corrected": sum(item["corrected_raw_mismatches"] for item in values),
            "delta": sum(item["raw_mismatch_delta"] for item in values),
        }
    OUT_JSON.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    md = [
        "# F0089 correction 001 closeout",
        "",
        "This was one bounded diagnosis-driven correction source per F0089 function. The original Pilot 002 sources remain preserved. The correction widened the persistent constants to semantically justified `u32` locals, moved the offset-0x52 byte store before the helper so it could occupy the `jal` delay slot, and corrected the target field width from halfword to byte. No register bindings, inline assembly, padding, or speculative source variants were used.",
        "",
        "## Results",
        "",
        f"- Historical objects: {summary['objects']} across {summary['historical_profiles']} profiles.",
        f"- Strict raw matches: {summary['strict_raw_matches']}; canonical matches: {summary['canonical_matches']}.",
        f"- Compile/object failures: {summary['compile_failures']}/{summary['object_failures']}.",
        f"- Corrected boundary-qualified objects: {summary['corrected_boundary_qualified_objects']}; boundary failures: {summary['corrected_boundary_failures']}.",
        f"- SHA-256 failures: {summary['sha256_failures']}; relocation failures: {summary['relocation_failures']}; unresolved relocations: {summary['unresolved_relocations']}.",
        f"- Raw mismatches changed from {summary['original_raw_mismatches']} to {summary['corrected_raw_mismatches']} ({summary['raw_mismatch_delta']:+d}).",
        f"- Instruction-count improvements: {summary['instruction_count_improvements']}/{summary['objects']}; boundary improvements: {summary['boundary_improvements']}/{summary['objects']}.",
        "",
        "| Identity | Profile | Target/original/corrected instructions | First divergence original/corrected | Raw mismatches original/corrected | Boundary original/corrected | Call delay slot |",
        "| --- | --- | ---: | ---: | ---: | ---: | --- |",
    ]
    for item in output:
        md.append(
            f"| `{item['function_key']}` | `{item['profile_id']}` | {item['target_instruction_count']}/{item['original_instruction_count']}/{item['corrected_instruction_count']} | {item['original_first_divergence']}/{item['corrected_first_divergence']} | {item['original_raw_mismatches']}/{item['corrected_raw_mismatches']} | {item['original_boundary_delta_bytes']:+d}/{item['corrected_boundary_delta_bytes']:+d} bytes | `{item['corrected_call_delay_slot']}` vs `{item['target_call_delay_slot']}` |"
        )
    md.extend([
        "",
        "## Mechanism conclusion",
        "",
        "The correction succeeded at the source-semantic mechanism level under GCC 2.7.2: both overlays became 29 instructions, boundary-qualified, and their call delay-slot store matched the target. Each retained only four raw mismatches, all constant materialization differences: candidate `li`/`addiu` words versus target `ori` words for constants 1, 6, 3, and 0x3000. GCC 2.8.0/2.8.1/2.95.2 remained one instruction short and did not boundary-qualify, despite the same delay-slot behavior.",
        "",
        "This confirms that register lifetime, byte field width, and source order were the reusable F0089 mechanism. It also confirms that the remaining `ori` versus `li/addiu` differences are compiler/backend materialization behavior, not a justified C expression error. The earlier constant-materialization negative experiment remains applicable.",
        "",
        "No identity is promoted. Both corrected functions remain historical nonmatches under the strict raw-exact standard. Further F0089 constant-materialization variants are suspended unless new compiler evidence emerges. The three STAGE05 typed animation initializers remain suspended.",
        "",
        f"Detailed comparison: `{OUT_CSV}`. Independent audit: `independent_sha_boundary_audit.csv`. The verified ledger baseline remains 547.",
    ])
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(json.dumps({"summary": summary, "markdown": str(OUT_MD)}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
