#!/usr/bin/env python3
"""Prepare the first bounded EASY-inventory reconstruction pilot.

The sources are hand-authored from the selected target assembly.  This tool
only creates the new pilot namespace; it never rewrites existing candidates or
the verified ledger.
"""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
QUEUE_SOURCE = ROOT / "analysis" / "reconstruction_pipeline" / "function_inventory" / "prioritized_easy_reconstruction_queue.csv"
LEDGER = ROOT / "analysis" / "reconstruction_pipeline" / "ledger" / "historical_verified_functions.csv"
PILOT_ROOT = ROOT / "reconstruction" / "manual_candidates" / "easy_campaign_pilot_001"
MANIFEST = ROOT / "analysis" / "reconstruction_pipeline" / "easy_campaign_pilot_001_manifest.csv"
QUEUE = ROOT / "analysis" / "reconstruction_pipeline" / "historical_verification_queue_easy_campaign_pilot_001.csv"
REPORT = ROOT / "analysis" / "reconstruction_pipeline" / "easy_campaign_pilot_001_selection_report.md"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def canonical(value: str) -> str:
    parts = value.split(":")
    if len(parts) < 3:
        return value
    return ":".join(parts[:-1] + [parts[-1].lower().removeprefix("0x")])


def header() -> str:
    return """/* Assembly-guided manual reconstruction; repository-local C89 aliases. */
typedef unsigned char u8;
typedef unsigned short u16;
typedef unsigned int u32;
typedef unsigned char byte;
typedef void (*code)();

/* Target data and selector tables remain external read-only inputs. */
extern code PTR_FUN_801e2900[256];
extern code PTR_FUN_801e290c[256];
extern code PTR_FUN_801e6b78[256];
extern code PTR_FUN_801e6ba8[256];
extern code PTR_FUN_801f81d8[256];
extern code PTR_FUN_801f8208[256];
extern u8 DAT_8015b064;
extern u8 DAT_8015e23c;
"""


def source_for(function_key: str) -> str:
    sources = {
        "overlay:STAGE06:801e3580": """#include \"mm8_easy_campaign_pilot_001_types.h\"
extern void FUN_801e36e0();
extern void FUN_801e3668();

void FUN_801e3580(u32 param_1)
{
  FUN_801e36e0();
  FUN_801e3668(param_1);
}
""",
        "overlay:STAGE07:801db3b8": """#include \"mm8_easy_campaign_pilot_001_types.h\"
extern void FUN_801db518();
extern void FUN_801db4a0();

void FUN_801db3b8(u32 param_1)
{
  FUN_801db518();
  FUN_801db4a0(param_1);
}
""",
        "overlay:STAGE0A:801ddf8c": """#include \"mm8_easy_campaign_pilot_001_types.h\"
extern void FUN_801df50c();
extern void FUN_801df69c();

void FUN_801ddf8c(u32 param_1)
{
  FUN_801df50c();
  FUN_801df69c(param_1);
}
""",
        "overlay:STAGE0A:801de50c": """#include \"mm8_easy_campaign_pilot_001_types.h\"
extern void FUN_801df50c();
extern void FUN_801df69c();

void FUN_801de50c(u32 param_1)
{
  FUN_801df50c();
  FUN_801df69c(param_1);
}
""",
        "overlay:STAGE0A:801debc4": """#include \"mm8_easy_campaign_pilot_001_types.h\"
extern void FUN_801df50c();
extern void FUN_801df69c();

void FUN_801debc4(u32 param_1)
{
  FUN_801df50c();
  FUN_801df69c(param_1);
}
""",
        "overlay:STAGE0A:801df308": """#include \"mm8_easy_campaign_pilot_001_types.h\"
extern void FUN_801df50c();
extern void FUN_801df69c();

void FUN_801df308(u32 param_1)
{
  FUN_801df50c();
  FUN_801df69c(param_1);
}
""",
        "overlay:STAGE0B:801e0008": """#include \"mm8_easy_campaign_pilot_001_types.h\"
extern void FUN_801e0168();
extern void FUN_801e00f0();

void FUN_801e0008(u32 param_1)
{
  FUN_801e0168();
  FUN_801e00f0(param_1);
}
""",
        "overlay:STAGE0C:801e59b4": """#include \"mm8_easy_campaign_pilot_001_types.h\"
extern void FUN_801e5b14();
extern void FUN_801e5a9c();

void FUN_801e59b4(u32 param_1)
{
  FUN_801e5b14();
  FUN_801e5a9c(param_1);
}
""",
        "overlay:DEMO:801d92a8": """#include \"mm8_easy_campaign_pilot_001_types.h\"
extern void func_0x801048dc();

void FUN_801d92a8(u32 param_1)
{
  u32 value;

  value = 9;
  if (DAT_8015b064 == 0) {
    value = 8;
  }
  func_0x801048dc(param_1,0,value);
}
""",
        "overlay:STAGE01:801dc3f0": """#include \"mm8_easy_campaign_pilot_001_types.h\"
extern int func_0x80109490();

void FUN_801dc3f0(u8 *param_1)
{
  if (func_0x80109490() != 0) {
    param_1[1] = 2;
    param_1[0x50] = 2;
  }
}
""",
        "overlay:STAGE04:801d946c": """#include \"mm8_easy_campaign_pilot_001_types.h\"
extern int func_0x80109490();

void FUN_801d946c(u8 *param_1)
{
  if (func_0x80109490() != 0) {
    param_1[1] = 2;
    param_1[0x50] = 2;
  }
}
""",
        "overlay:STAGE07:801dd9b0": """#include \"mm8_easy_campaign_pilot_001_types.h\"
extern int FUN_801ddf80();

void FUN_801dd9b0(u8 *param_1)
{
  if (FUN_801ddf80() != 0) {
    param_1[2] = 2;
    param_1[3] = 0;
  }
}
""",
        "overlay:STAGE0D:801f3968": """#include \"mm8_easy_campaign_pilot_001_types.h\"
extern int FUN_801f3f38();

void FUN_801f3968(u8 *param_1)
{
  if (FUN_801f3f38() != 0) {
    param_1[2] = 2;
    param_1[3] = 0;
  }
}
""",
        "main:MAIN:801118cc": """#include \"mm8_easy_campaign_pilot_001_types.h\"
extern void FUN_801049c0();
extern void FUN_80103184();

void FUN_801118cc(void)
{
  FUN_801049c0(&DAT_8015e23c);
  FUN_80103184(&DAT_8015e23c);
}
""",
        "overlay:STAGE00:801df8bc": """#include \"mm8_easy_campaign_pilot_001_types.h\"
void FUN_801df8bc(u8 *param_1)
{
  PTR_FUN_801e2900[param_1[2]](param_1,*(u32 *)(param_1 + 0x38));
}
""",
        "overlay:STAGE00:801dfbe0": """#include \"mm8_easy_campaign_pilot_001_types.h\"
void FUN_801dfbe0(u8 *param_1)
{
  PTR_FUN_801e290c[param_1[2]](param_1,*(u32 *)(param_1 + 0x38));
}
""",
        "overlay:STAGE01:801dfbb8": """#include \"mm8_easy_campaign_pilot_001_types.h\"
void FUN_801dfbb8(u8 *param_1)
{
  param_1[0x51] = 0;
  PTR_FUN_801e6b78[param_1[3]]();
}
""",
        "overlay:STAGE01:801e0528": """#include \"mm8_easy_campaign_pilot_001_types.h\"
void FUN_801e0528(u8 *param_1)
{
  param_1[0x51] = 0;
  PTR_FUN_801e6ba8[param_1[3]]();
}
""",
        "overlay:STAGE0D:801d9cf8": """#include \"mm8_easy_campaign_pilot_001_types.h\"
void FUN_801d9cf8(u8 *param_1)
{
  param_1[0x51] = 0;
  PTR_FUN_801f81d8[param_1[3]]();
}
""",
        "overlay:STAGE0D:801da668": """#include \"mm8_easy_campaign_pilot_001_types.h\"
void FUN_801da668(u8 *param_1)
{
  param_1[0x51] = 0;
  PTR_FUN_801f8208[param_1[3]]();
}
""",
    }
    try:
        return sources[function_key]
    except KeyError as exc:
        raise RuntimeError(f"no assembly-guided source template for {function_key}") from exc


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    selected = read_csv(QUEUE_SOURCE)[:20]
    if len(selected) != 20:
        raise RuntimeError(f"expected 20 queue rows, got {len(selected)}")
    selected_keys = [canonical(row["function_key"]) for row in selected]
    if len(set(selected_keys)) != 20:
        raise RuntimeError("duplicate selected function identity")
    ledger_keys = {canonical(row["function_key"]) for row in read_csv(LEDGER)}
    if ledger_keys.intersection(selected_keys):
        raise RuntimeError("selected a verified ledger identity")
    if any(row.get("pending_queue") == "true" for row in selected):
        raise RuntimeError("selected a pending identity")

    PILOT_ROOT.mkdir(parents=True, exist_ok=True)
    (PILOT_ROOT / "mm8_easy_campaign_pilot_001_types.h").write_text(header(), encoding="utf-8")
    manifest = []
    for row in selected:
        function_key = canonical(row["function_key"])
        source, module, address = function_key.split(":", 2)
        filename = f"{source}__{module}__{address}.c"
        destination = PILOT_ROOT / filename
        marker = (
            "/* Assembly-guided manual reconstruction; easy-campaign-pilot-001.\n"
            f" * Identity: {function_key}.\n"
            f" * Source inventory rank: {row['priority_rank']}; target instruction count: {row['instruction_count']}.\n"
            " * Target assembly and exact function boundary were independently reviewed.\n"
            " * Strict raw-byte, relocation, and SHA-256 verification remains required. */\n"
        )
        destination.write_text(marker + source_for(function_key), encoding="utf-8")
        manifest.append({
            "function_key": function_key,
            "module": module,
            "address": "0x" + address,
            "source": source,
            "matrix_source_path": str(destination.relative_to(ROOT)),
            "matrix_source_type": "assembly-guided-manual-c",
            "family_id": "",
            "source_provenance": "Assembly-guided manual reconstruction",
            "selection_basis": f"dynamic EASY queue rank {row['priority_rank']}; {row['instruction_count']} target instructions",
            "modern_canonical_status": "pending",
            "modern_raw_status": "pending",
            "historical_status": "pending",
        })
    write_csv(MANIFEST, manifest)
    write_csv(QUEUE, manifest)
    report = [
        "# EASY reconstruction campaign pilot 001",
        "",
        "This bounded pilot selects the first 20 rows from the dynamic EASY queue.",
        "Every source is hand-authored from the target assembly using readable C",
        "and repository-local C89 aliases. No prior candidate or verified identity",
        "was rewritten or duplicated.",
        "",
        "## Candidate identities",
        "",
    ]
    report.extend(f"- `{row['function_key']}` — rank {row['selection_basis'].split()[4].rstrip(';')}, {row['selection_basis'].split(';')[-1].strip()}." for row in manifest)
    report.extend([
        "",
        "The five dispatch siblings use the independently verified direct table",
        "indexing form. The remaining entries are simple wrappers, state writes,",
        "or initialization helpers. Modern matching is not a verification claim.",
        "",
        f"- Manifest: `{MANIFEST.relative_to(ROOT)}`",
        f"- Historical queue: `{QUEUE.relative_to(ROOT)}`",
        f"- Sources: `{PILOT_ROOT.relative_to(ROOT)}`",
    ])
    REPORT.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"prepared {len(manifest)} candidates")
    print(MANIFEST.relative_to(ROOT))
    print(QUEUE.relative_to(ROOT))


if __name__ == "__main__":
    main()
