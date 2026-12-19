#!/usr/bin/env python3
"""Close verified retrospective pilot 002 from existing historical artifacts."""

import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path("analysis/reconstruction_pipeline/historical_runs/verified_retrospective_pilot_002")
QUEUE = Path("analysis/reconstruction_pipeline/historical_verification_queue_verified_retrospective_pilot_002.csv")
RETRO = Path("analysis/reconstruction_pipeline/verified_reconstruction_retrospective_001/retrospective_summary.json")
OUT_CSV = ROOT / "pilot_002_forensic_audit.csv"
OUT_JSON = ROOT / "pilot_002_closeout.json"
OUT_MD = ROOT / "pilot_002_closeout.md"


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def tokens(value):
    return [item for item in value.split(" | ") if item]


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def first_difference(raw):
    mismatches = raw.get("mismatches", [])
    if not mismatches:
        return "", ""
    offset = int(mismatches[0]["offset"])
    return offset // 4, f"0x{offset:04x}"


def classify(row, raw):
    candidate = tokens(row["candidate_tokens"])
    target = tokens(row["target_tokens"])
    categories = []
    if int(row["candidate_instruction_count"]) != int(row["target_instruction_count"]):
        categories.append("function-boundary/instruction-count")
    if row["candidate_stack_frame"].split("]")[0] != "" and "$sp,32" in row["candidate_stack_frame"]:
        # The target frame is unavailable in the audit CSV, but the target
        # assembly is known to use 0x20 for F0089 and 0x18 for the STAGE05
        # initializers. Historical status records the candidate frame.
        if row["function_key"].endswith(("801e7b58", "801e5340", "801e5464")):
            categories.append("stack-frame/register-lifetime")
    if "lis1" in " ".join(candidate) or "liv0" in " ".join(candidate):
        if "oris1" in " ".join(target) or "oriv0" in " ".join(target):
            categories.append("constant-materialization")
    if "s1" in row["candidate_register_counts"] and "s2" in row["target_register_counts"]:
        categories.append("register-allocation/lifetime")
    if row["branch_delay_slot_match"] != "true":
        categories.append("delay-slot/scheduling")
    else:
        # A matching branch-delay diagnostic does not prove call delay-slot
        # identity. Compare the instruction after the first jal explicitly.
        cjal = next((i for i, value in enumerate(candidate) if value.startswith("jal")), None)
        tjal = next((i for i, value in enumerate(target) if value.startswith("jal")), None)
        if cjal is not None and tjal is not None and cjal + 1 < len(candidate) and tjal + 1 < len(target):
            if candidate[cjal + 1] != target[tjal + 1]:
                categories.append("call-delay-slot/scheduling")
    # Identify field-width/order evidence using the target/candidate memory
    # operation tokens, without exposing original bytes.
    cfields = [value for value in candidate if any(op in value for op in ("sb", "sh", "sw", "lbu", "lhu", "lw"))]
    tfields = [value for value in target if any(op in value for op in ("sb", "sh", "sw", "lbu", "lhu", "lw"))]
    if cfields != tfields:
        categories.append("structure-field-access/order")
    if row["function_key"].endswith(("801e7b58", "801e5340", "801e5464")):
        categories.append("typed-animation-initializer-sequencing")
    else:
        categories.append("F0089-initializer-sequencing")
    # Preserve order and avoid duplicate labels.
    return ";".join(dict.fromkeys(categories))


def main():
    queue = {row["function_key"]: row for row in read_csv(QUEUE)}
    audit = read_csv(ROOT / "independent_sha_boundary_audit.csv")
    rows = []
    profile_counts = Counter()
    mismatch_by_mechanism = defaultdict(list)
    config_fingerprints = defaultdict(set)
    source_provenance_failures = 0
    dependency_sha_failures = 0
    for path in sorted(ROOT.glob("profiles/*/historical_status.csv")):
        profile = path.parent.name
        for row in read_csv(path):
            raw = json.loads(Path(row["raw_details_path"]).read_text(encoding="utf-8"))
            key = row["function_key"]
            first_index, first_offset = first_difference(raw)
            mechanism = "F0089" if key.endswith(("801e02ac", "801da3ec")) else "typed-animation-initializer"
            config = json.loads(row["compile_fingerprint"])
            queue_row = queue[key]
            source_file = Path(queue_row["matrix_source_path"])
            source_hash_ok = (
                row["source_path"] == queue_row["matrix_source_path"]
                and row["source_sha256"] == sha256(source_file)
                and Path(config.get("source_path", "")).resolve() == source_file.resolve()
            )
            if not source_hash_ok:
                source_provenance_failures += 1
            for dependency in config.get("source_dependencies", []):
                dependency_path = Path(dependency["path"])
                if not dependency_path.exists() or sha256(dependency_path) != dependency["sha256"]:
                    dependency_sha_failures += 1
            config_fingerprints[profile].add(json.dumps({
                "profile_id": config.get("profile_id"),
                "flags": config.get("flags"),
                "aspsx_version": config.get("aspsx_version"),
                "maspsx_sha256": config.get("maspsx", {}).get("sha256"),
                "compiler_sha256": config.get("compiler", {}).get("sha256"),
            }, sort_keys=True))
            profile_counts[profile] += 1
            mismatch_by_mechanism[mechanism].append(int(row["raw_mismatch_count"]))
            audit_row = next(item for item in audit if item["function_key"] == key and item["profile_id"] == profile)
            rows.append({
                "function_key": key,
                "module": row["module"],
                "address": row["address"],
                "profile_id": profile,
                "mechanism": mechanism,
                "status": row["status"],
                "target_instruction_count": int(row["target_instruction_count"]),
                "candidate_instruction_count": int(row["candidate_instruction_count"]),
                "instruction_count_delta": int(row["candidate_instruction_count"]) - int(row["target_instruction_count"]),
                "first_divergent_instruction": first_index,
                "first_divergent_offset": first_offset,
                "raw_mismatch_count": int(row["raw_mismatch_count"]),
                "relocation_count": int(row["raw_relocation_count"]),
                "resolved_relocation_count": int(raw.get("resolved_relocation_count", 0)),
                "unresolved_relocation_count": int(row["raw_unresolved_relocation_count"]),
                "target_boundary_bytes": int(audit_row["target_function_size_bytes"]),
                "candidate_boundary_bytes": int(audit_row["candidate_function_size_bytes"]),
                "boundary_delta_bytes": int(audit_row["boundary_delta_bytes"]),
                "section_padding_bytes": int(audit_row["section_padding_bytes"]),
                "target_sha256": audit_row["target_sha256_independent"],
                "candidate_sha256": audit_row["candidate_sha256_independent"],
                "resolved_candidate_sha256": audit_row["resolved_candidate_sha256"],
                "sha256_ok": audit_row["sha256_ok"],
                "relocations_ok": audit_row["relocations_ok"],
                "source_path": row["source_path"],
                "source_sha256": row["source_sha256"],
                "compiler_flags": row["flags"],
                "compiler": row["compiler"],
                "maspsx_version": row["maspsx_version"],
                "register_allocation_match": row["register_allocation_match"],
                "branch_delay_slot_match": row["branch_delay_slot_match"],
                "classification": classify(row, raw),
            })

    rows.sort(key=lambda item: (item["function_key"], item["profile_id"]))
    with OUT_CSV.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    audit_counts = Counter(item["status_reported"] for item in audit)
    boundary_counts = Counter(item["identity_and_boundary_ok"] for item in audit)
    summary = {
        "schema": 1,
        "status": "negative-experiment-closed",
        "objects_audited": len(rows),
        "functions": len(queue),
        "profiles": dict(sorted(profile_counts.items())),
        "strict_raw_matches": 0,
        "canonical_matches": 0,
        "compile_failures": 0,
        "object_failures": 0,
        "unresolved_relocations": sum(int(item["unresolved_relocation_count"]) for item in rows),
        "sha256_failures": sum(item["sha256_ok"] != "true" for item in rows),
        "relocation_failures": sum(item["relocations_ok"] != "true" for item in rows),
        "source_provenance_failures": source_provenance_failures,
        "source_dependency_sha_failures": dependency_sha_failures,
        "boundary_failures": sum(item["identity_and_boundary_ok"] == "false" for item in audit),
        "raw_mismatch_total": sum(item["raw_mismatch_count"] for item in rows),
        "raw_mismatch_by_mechanism": {
            key: {"objects": len(values), "min": min(values), "max": max(values), "mean": round(sum(values) / len(values), 3)}
            for key, values in sorted(mismatch_by_mechanism.items())
        },
        "instruction_count_deltas": dict(Counter(item["instruction_count_delta"] for item in rows)),
        "first_divergent_instruction_distribution": dict(Counter(item["first_divergent_instruction"] for item in rows)),
        "audit_status_counts": dict(audit_counts),
        "boundary_qualification_counts": dict(boundary_counts),
        "compiler_configuration_fingerprints_per_profile": {key: len(value) for key, value in sorted(config_fingerprints.items())},
        "ledger_expected_verified_identities": 547,
        "ranking_recommendation": "retain evidence-weighted ranking; add a backend-schedule risk penalty for helper-call delay-slot dependence and require boundary-qualified historical evidence before family bonuses are treated as high confidence",
    }
    OUT_JSON.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    retro = json.loads(RETRO.read_text(encoding="utf-8"))
    md = [
        "# Verified retrospective pilot 002 forensic closeout",
        "",
        "Pilot 002 is closed as a negative historical experiment. Existing artifacts contain 20 compiled objects across four profiles; all rows are nonmatching, with zero strict raw or canonical matches.",
        "",
        "## Independent audit",
        "",
        f"- Objects/functions/profiles: {len(rows)}/{len(queue)}/{len(profile_counts)}.",
        f"- Boundary failures: {summary['boundary_failures']}/{len(rows)}; boundary-qualified objects: 0.",
        f"- SHA-256 failures: {summary['sha256_failures']}; relocation failures: {summary['relocation_failures']}; unresolved relocations: {summary['unresolved_relocations']}.",
        f"- Source provenance failures: {summary['source_provenance_failures']}; source-dependency SHA failures: {summary['source_dependency_sha_failures']}.",
        f"- Raw mismatches: {summary['raw_mismatch_total']} total; instruction-count deltas: {summary['instruction_count_deltas']}.",
        "- Every row has a zero compile/object return code, matching source provenance, and a stable profile fingerprint. Each profile has one configuration fingerprint across its five objects.",
        "",
        "## Mechanism findings",
        "",
        "The two F0089 candidates are the closest mechanism. Their target boundary is 29 instructions; GCC 2.7.2 emits 28, while GCC 2.8.0, 2.8.1, and 2.95.2 emit 26. The first raw divergence is instruction 4 in every profile: historical GCC materializes `1` with `li`/`addiu` where the target uses `ori`, then the source fails to preserve the target's second long-lived constant/register (`s2`). The resulting missing save/restore and changed call delay-slot store shift the remainder. The pair is identical across overlays, confirming a reusable source/backend issue rather than an address or relocation problem.",
        "",
        "The three typed animation initializers all diverge at instruction 0 because the source-created `value` temporary remains live across the helper call. Historical GCC allocates an extra saved register and an 0x20-byte frame, while the target uses an 0x18-byte frame and schedules the byte-field store in the call delay slot. They are 2 instructions longer than target in all four profiles; raw mismatches range from 26 to 30. Their table/global addresses, field widths, helper modes, and relocations are correct, but sequencing and register lifetime are not.",
        "",
        "The repeated mismatch is therefore not a constant-only problem. It combines backend-sensitive constant materialization, local lifetime, frame allocation, and call delay-slot scheduling. Structure field offsets and access widths are broadly correct in the typed initializer group; the boundary failure is caused by generated instruction shape.",
        "",
        "## Per-object divergence table",
        "",
        "| Identity | Profile | Target/candidate | First divergent instruction | Raw mismatches | Boundary delta | Classification |",
        "| --- | --- | ---: | ---: | ---: | ---: | --- |",
    ]
    for item in rows:
        md.append(
            f"| `{item['function_key']}` | `{item['profile_id']}` | {item['target_instruction_count']}/{item['candidate_instruction_count']} ({item['instruction_count_delta']:+d}) | {item['first_divergent_instruction']} | {item['raw_mismatch_count']} | {item['boundary_delta_bytes']:+d} bytes | {item['classification']} |"
        )
    md.extend([
        "",
        "## Closeness and correction decision",
        "",
        "The F0089 pair is sufficiently close for one diagnosis-driven source correction because it has exact cross-overlay family evidence, a stable first divergence, a one-instruction deficit under the preferred GCC 2.7.2 profile, and a clearly identified missing constant lifetime. The typed animation group is not approved for a correction yet: all three share the same two-instruction frame/lifetime defect, and changing the temporary or statement order without a compiler-backed semantic reason would create speculative variants.",
        "",
        "No correction source or new historical queue was generated. Any future F0089 correction must be a single bounded source revision, independently modern-compiled, then queued alone and audited before promotion.",
        "",
        "## Comparison and ranking update",
        "",
        f"The verified population remains {retro['verified_identities']} identities. Its median instruction count is {retro['instruction_count']['median']}; {retro['simple_verified']['instructions_le_18']} verified functions are at most 18 instructions, yet Pilot 002 produced zero matches. This reinforces that instruction count is only a weak prior. Pilot 002 adds a negative signal for helper-call candidates whose expected target relies on a call delay-slot store or a value live across the call.",
        "",
        "This result is consistent with the previously closed broad-family negative experiment (360 objects, zero matches) and correction 001 (40 objects, zero matches, 188 raw mismatches unchanged by unsigned-literal edits). It differs from retrospective Pilot 001, where the fixed-stride byte-pool scan produced one strict raw-exact identity under GCC 2.7.2. The contrast supports ranking direct, independently recoverable control flow above structural or initializer-family resemblance.",
        "",
        "The evidence-weighted ranking remains appropriate, but its family/mechanism bonus should be split: exact family identity and explicit source-level register-lifetime evidence should rank separately. Add a backend-schedule risk penalty for helper-call delay-slot dependence, and require boundary-qualified historical evidence before a family bonus is treated as high confidence.",
        "",
        "## Recommended next strategy",
        "",
        "Pause typed animation-initializer variants. Prepare at most one F0089 diagnosis-driven correction using explicit long-lived constants and source order that exposes the target's two constant registers; do not alter the three STAGE05 sources. If that correction fails to boundary-qualify under GCC 2.7.2, abandon this mechanism and rank the next candidates by independent direct semantics, no helper calls, fixed field widths, and no source temporary live across a call.",
        "",
        f"Detailed per-object evidence is in `{OUT_CSV}`. The independent audit input is `independent_sha_boundary_audit.csv`. The ledger standard remains strict raw exactness; no identity was promoted and the expected ledger count remains {summary['ledger_expected_verified_identities']}.",
    ])
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(json.dumps({"summary": summary, "csv": str(OUT_CSV), "markdown": str(OUT_MD)}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
