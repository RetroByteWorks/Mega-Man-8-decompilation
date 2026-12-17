# Mega Man 8 function inventory classification

This report is generated from the resident and overlay inventories without
changing reconstructed C or promoting any candidate. Regenerate it with:

```text
python3 tools/classify_function_inventory.py
```

The classifier treats `(module,address)` as the identity. Address spellings
with and without a `0x` prefix are normalized only for joining evidence; the
module is never discarded. Strict historical verification is represented only
by `analysis/reconstruction_pipeline/ledger/historical_verified_functions.csv`.
Modern or canonical matches do not become verified identities here.

## Inventory totals

| Inventory | Functions |
|---|---:|
| Eligible reconstruction inventory | 4,360 |
| Resident eligible game functions | 455 |
| Overlay eligible game functions | 3,905 |
| Excluded non-game/artifact functions | 1,004 |
| Existing verified ledger identities | 316 |
| Active pilot-004 pending identities preserved | 7 |

The ledger contains 316 unique identities, has zero duplicate
`(module,address)` rows, and all 316 identities reconcile to the eligible
inventory. The eligible inventory itself has no duplicate function keys.

## Current categories

| Category | Functions | High confidence | Medium confidence | Low confidence |
|---|---:|---:|---:|---:|
| EASY | 1,144 | 454 | 690 | 0 |
| NEEDS_RESEARCH | 3,189 | 0 | 1,094 | 2,095 |
| UNVERIFIABLE | 26 | 26 | 0 | 0 |

`EASY` includes the 316 strict ledger anchors, the seven pending pilot-004
sources, near historical candidates with no unresolved evidence blockers,
independently verified correction-pattern families, exact/simple family
members, and low-complexity wrappers or object helpers. It is a prioritization
category, not a matching claim.

`NEEDS_RESEARCH` contains functions whose boundaries and relocation evidence
are usable but whose types, structure fields, control flow, arithmetic,
register allocation, scheduling, or compiler behavior still require source-
level investigation.

`UNVERIFIABLE` is reserved for current evidence blockers: invalid or missing
assembly boundaries, unresolved relocation fields, or unresolved resident code
targets. These rows are not counted as instruction mismatches.

## Excluded artifacts

The excluded report is
`analysis/reconstruction_pipeline/function_inventory/function_inventory_excluded_artifacts.csv`.
It keeps SDK and non-game evidence visible without placing it in the
reconstruction queue:

| Classification | Functions |
|---|---:|
| sony_psyq_sdk | 779 |
| synthetic_gte | 153 |
| bios_wrapper | 43 |
| unidentified_sdk_internal | 12 |
| ram_noncode | 8 |
| startup | 4 |
| compiler_runtime | 4 |
| malformed_noncode | 1 |

## Per-module distribution

The complete per-module table is in
`analysis/reconstruction_pipeline/function_inventory/function_inventory_module_statistics.csv`.
The largest EASY populations are STAGE0D (230), STAGE03 (98), STAGE05 (86),
STAGE04 (82), and STAGE01 (80). The resident executable has 66 EASY, 381
NEEDS_RESEARCH, and seven UNVERIFIABLE entries; this reflects the much weaker
family/structure evidence in the resident inventory rather than a relaxed
verification rule.

## Reusable evidence

The classifier currently observes these independently supported pattern
families in attempted sources:

- direct dispatch-table indexing: 72 rows;
- dispatch-table sibling candidates: 246 rows;
- signed halfword global: 2 rows;
- unsigned byte-wrap constant: 2 rows;
- pilot-004 targeted residual correction: 7 pending rows.

The authoritative pattern descriptions remain in
`analysis/reconstruction_pipeline/reusable_correction_patterns.md`.
Patterns are evidence for prioritization only; each family member still
requires independent modern, historical, boundary, relocation, and SHA-256
verification.

## Prioritized queue and next action

`analysis/reconstruction_pipeline/function_inventory/prioritized_easy_reconstruction_queue.csv`
contains 100 previously unverified, non-pending, non-attempted EASY entries.
It excludes all 316 ledger identities, all seven pilot-004 identities, and
every function with a previous manifest/queue attempt. The first entries are
short, low-complexity functions; pattern-supported candidates are ordered
ahead of generic simple-function candidates when their evidence is equal.

Given the current accuracy hold, the recommended next reconstruction batch is
a bounded 20-function assembly-guided pilot selected from the first 20 queue
rows. Do not create a bulk 100-function source batch yet. Preserve the pilot-
004 queue and run the new pilot in its own source, manifest, modern report,
compatibility report, and incremental historical queue namespaces.

## Dynamic inputs and status model

The master CSV is
`analysis/reconstruction_pipeline/function_inventory/function_inventory_master_classification.csv`.
It records family, instruction counts, attempts, source provenance, closest
historical profile, exact-profile evidence, known instruction differences,
applicable patterns, blockers, and next action for every eligible function.
Category summaries are in
`analysis/reconstruction_pipeline/function_inventory/function_inventory_category_summary.csv`.

The classifier reads the current function complexity inventory, overlay
fingerprints and families, verified ledger, historical queue/manifest
metadata, unresolved-call evidence, and modern status reports each time it is
run. A function can therefore move between categories as boundaries,
relocations, source attempts, or independently verified corrections change.

No category row is treated as a strict match unless its identity is present in
the verified ledger.
