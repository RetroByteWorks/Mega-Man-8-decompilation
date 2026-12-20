# Player helper pilot 001

This is a five-identity subsystem pilot, not a bulk campaign. All selected
identities are previously untouched in the reconstruction ledger and have
assembly-guided manual sources under the pilot directory. The pilot reuses the
preserved player record model, verified animation/motion helpers, and the
confirmed unsigned-byte return contract for `80107204`.

## Ranking

| Rank | Identity | Evidence | Reason for selection |
| ---: | --- | --- | --- |
| 1 | `80117b44` | High | 20 instructions, direct coordinate loads, one global threshold, and one `80107204` result comparison. |
| 2 | `80110344` | High | 21 instructions, direct animation-state byte tests, and a single verified animation-helper call. |
| 3 | `80123f38` | High | 28 instructions, confirmed orientation/coordinate/velocity/state fields, and one collision-query branch. |
| 4 | `80110398` | Medium-high | 35 instructions, same animation field family as `80110344`, with a timer decrement and two verified helper calls. |
| 5 | `80110b3c` | Medium-high | 44 instructions, confirmed state/input/position accesses and a recovered transition edge; remaining byte offsets are explicit structural placeholders. |

`8010f33c`, `8010ca04`, `80110c78`, and `8010f3d0` remain deferred because
their documented mismatches are unsupported constant-materialization cases.
`8010c930` remains deferred after its second attempt. `801019d0` remains
deferred after two attempts. No third attempt or source variant was created.

## `80107204` caller follow-up

All twelve available callers were inspected. The two strongest previously
untouched beneficiaries are in this pilot. The remaining callers are ranked as
follows:

| Rank | Identity | Evidence-supported action |
| ---: | --- | --- |
| 1 | `80117b44` | Included; direct coordinate query and comparison against byte result `2`. |
| 2 | `80123f38` | Included; direct orientation/coordinate query and state transition on zero. |
| 3 | `8011c390` | Defer; direct query is clear, but pool-C allocation/table semantics remain unresolved. |
| 4 | `80112480` | Defer; repeated query calls are clear, but shape-pointer and indirect collision semantics are complex. |
| 5 | `80119058` | Defer; four query calls and player-coordinate accesses are supported, but the multi-branch state/animation sequence is too broad for this pilot. |
| 6 | `8012a5b4`, `8012ad70` | Existing candidate sources; not treated as new untouched identities. |
| 7 | `801064fc`, `8010661c`, `80106740`, `8010687c` | Defer; query use is confirmed, but these are generic shape/dispatch routines without confirmed player ownership. |

`8010c930` is the already-attempted caller covered by pilot 002 and is not
reopened.

## Reusable model additions

The pilot-local header records byte offsets `+0x68`, `+0x6c`, `+0x72`, and
`+0x77` as offset-backed fields without assigning unverified semantic names.
The existing confirmed fields at `+0x02`, `+0x03`, `+0x0e`, `+0x12`, `+0x14`,
`+0x18`, `+0x25`, `+0x32`, `+0x34`, `+0x36`, and `+0x58` are reused directly.

## Verification boundary

Modern compilation and C89 compatibility are required before historical
execution. The historical queue contains only these five new sources. No
ledger identity is promoted by the modern result, and the consolidated ledger
remains at 548 verified identities until an independent historical raw audit
passes.

The preserved external historical command is:

```text
python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_player_helpers_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_player_helpers_001 --raw-manifest reconstruction/build/psx_raw_manifest.local.json --workers 4 --reuse --resolve-symbols
```
