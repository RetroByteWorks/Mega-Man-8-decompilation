# Cross-overlay function comparison and classification

This is a read-only research pass over the existing main executable and 15 production overlay exports.

## Coverage

- Main export functions: **1459**
- Overlay export functions: **3905**
- Overlay modules: **15**
- Unresolved direct calls classified: **381**

## Fingerprints and families

Fingerprints include exact disassembly text, opcode sequences, and structural sequences that normalize local branch targets, overlay-local addresses, and resident call targets. The ASM exports do not contain raw instruction words, so exact groups are exact disassembly matches rather than a claim of byte identity.

- Exact families: **39**
- Structural families: **619**
- Shared-engine families spanning multiple overlays: **657**
- Exact/structural family pair evidence: **1164** ({'exact': 162, 'structural': 1002})
- Near structural/speculative match rows: **2020** ({'speculative': 273, 'structural': 1747})
- Estimated unique overlay implementations after exact/structural deduplication: **3047**
- Estimated deduplication savings: **858** overlay function records
- Single-overlay stage-specific candidates without a family: **2389**; this is a research candidate count, not proof of unique source implementations.

## Subsystem evidence

Subsystem labels are evidence-weighted and non-definitive. Stronger evidence comes from documented resident object/animation/collision routines, known rendering SDK references, and existing main/X4 comparison anchors; generic address-named functions remain unclassified.

- `animation`: 1251 overlay functions
- `unclassified`: 1188 overlay functions
- `object_management`: 592 overlay functions
- `movement`: 258 overlay functions
- `ambiguous:animation/object_management`: 166 overlay functions
- `ambiguous:animation/movement`: 160 overlay functions
- `collision`: 78 overlay functions
- `environmental_effect`: 72 overlay functions
- `ambiguous:animation/collision`: 29 overlay functions
- `ambiguous:collision/object_management`: 29 overlay functions
- `ambiguous:animation/movement/object_management`: 28 overlay functions
- `ambiguous:movement/object_management`: 25 overlay functions
- `ambiguous:animation/collision/movement/object_management`: 8 overlay functions
- `ambiguous:animation/environmental_effect`: 6 overlay functions
- `ambiguous:animation/collision/object_management`: 5 overlay functions
- `ambiguous:environmental_effect/object_management`: 4 overlay functions
- `ambiguous:animation/collision/environmental_effect/object_management`: 2 overlay functions
- `ambiguous:collision/movement`: 2 overlay functions
- `ambiguous:animation/collision/movement`: 1 overlay functions
- `ambiguous:collision/environmental_effect`: 1 overlay functions

## Unresolved direct calls

All 381 unresolved calls remain unresolved at the target-function level. Repeated targets across modules are marked as shared-resident-target candidates, not assigned definitive names.

- `repeated_shared_resident_target`: 380
- `unresolved_resident_code_target`: 1

## Interpretation

Families spanning multiple overlays are shared-engine candidates. Families that also contain a main executable function are main/overlay correspondence candidates. Overlay functions without a family are stage-specific candidates only; they may still be copied routines whose addresses or constants prevent a current match.

Player, enemy, boss, rendering, collision, animation, and environmental-effect labels are retained with confidence and evidence in `subsystem_evidence.csv`; no definitive function names are assigned. Existing main executable and object-function classifications are treated as evidence, not rewritten.

Direct evidence status for requested high-level categories:

- Player, enemy, boss, and rendering: no defensible direct labels from the current exported names, resident classifications, or documented anchors; these remain unassigned research categories, not evidence of absence.
- Animation, object management, movement, collision, and environmental effects: evidence-backed candidates are present, with confidence and rationale retained per function.

## Per-module audit

| Module | Functions | Family members | Exact members | Structural members | Unresolved calls | Unclassified |
|---|---:|---:|---:|---:|---:|---:|
| DEMO | 73 | 5 | 5 | 0 | 1 | 20 |
| STAGE00 | 175 | 13 | 3 | 10 | 27 | 47 |
| STAGE01 | 289 | 135 | 7 | 128 | 44 | 106 |
| STAGE02 | 252 | 62 | 6 | 56 | 41 | 64 |
| STAGE03 | 359 | 176 | 9 | 167 | 33 | 100 |
| STAGE04 | 288 | 109 | 5 | 104 | 24 | 97 |
| STAGE05 | 314 | 50 | 6 | 44 | 41 | 126 |
| STAGE06 | 252 | 92 | 4 | 88 | 25 | 69 |
| STAGE07 | 164 | 75 | 11 | 64 | 13 | 52 |
| STAGE08 | 165 | 97 | 9 | 88 | 18 | 46 |
| STAGE09 | 75 | 15 | 2 | 13 | 6 | 18 |
| STAGE0A | 195 | 72 | 5 | 67 | 20 | 78 |
| STAGE0B | 301 | 140 | 7 | 133 | 24 | 80 |
| STAGE0C | 291 | 71 | 5 | 66 | 27 | 93 |
| STAGE0D | 712 | 404 | 33 | 371 | 37 | 192 |

Top repeated unresolved targets are listed in `unresolved_target_inventory.csv`; target-level resolution remains open for all 381 references.

## Outputs

- `overlay_comparison.sqlite`: comparison database
- `function_fingerprints.csv`: normalized signatures and fingerprints
- `function_families.csv` / `family_members.csv`: duplicate/equivalence families
- `function_matches.csv`: exact, structural, and speculative pair evidence
- `unresolved_call_classification.csv`: all 381 unresolved direct calls
- `unresolved_target_inventory.csv`: deduplicated unresolved target frequencies
- `module_summary.csv`: per-overlay audit totals
- `subsystem_evidence.csv`: confidence-labeled subsystem evidence
