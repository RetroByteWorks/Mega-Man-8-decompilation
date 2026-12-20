# Independent audit: fresh untouched subsystem pilot 003

## Scope and result

The queue contained 20 identities and 80 historical objects across the four
authorized compiler profiles. All 80 objects reached object generation and raw
comparison. The independent raw-manifest audit found 8 strict raw matches for 8
unique `(module, virtual address)` identities. No canonical-only result was
promoted.

| audit class | count |
| --- | ---: |
| historical objects audited | 80 |
| strict raw matches | 8 |
| canonical-only matches | 0 |
| profile-nonmatching objects | 72 |
| identity/boundary failures | 59 |
| SHA-256 failures among boundary-valid objects | 0 |
| relocation-integrity failures | 0 |
| unresolved relocations | 0 |
| duplicate identities or object references | 0 |
| compile/object-tool failures | 0 |

All eight strict matches were produced by the provisional GCC 2.7.2 profile.
Each target and generated ELF function had the same boundary, the relocation
resolver reported complete resolution, the resolved raw mismatch count was
zero, and the resolved candidate SHA-256 equaled the target SHA-256.

## Promoted identities

| identity | family | instructions / bytes | relocations | raw mismatches | SHA |
| --- | --- | ---: | ---: | ---: | --- |
| `overlay:STAGE09:801db6f0` | F0656 | 37 / 148 | 3 / 3 | 0 | equal |
| `overlay:STAGE0D:801f47b0` | F0656 | 37 / 148 | 3 / 3 | 0 | equal |
| `overlay:STAGE04:801e4044` | F0412 | 20 / 80 | 4 / 4 | 0 | equal |
| `overlay:STAGE0D:801e2ca0` | F0412 | 20 / 80 | 4 / 4 | 0 | equal |
| `overlay:STAGE07:801dd89c` | F0551 | 21 / 84 | 4 / 4 | 0 | equal |
| `overlay:STAGE0D:801f3854` | F0551 | 21 / 84 | 4 / 4 | 0 | equal |
| `overlay:STAGE07:801ddb40` | F0555 | 21 / 84 | 4 / 4 | 0 | equal |
| `overlay:STAGE0D:801f3af8` | F0555 | 21 / 84 | 4 / 4 | 0 | equal |

## Structural families and exact characteristics

F0656 is a related-record animation/movement operation. The reconstruction
calls `FUN_801049C0(object)`, reads the related pointer at `+0x54`, invokes the
module-local helper when related byte `+0x00` is zero, copies related halfwords
`+0x0e` and `+0x12` and byte `+0x25`, masks related halfword `+0x2e` with
`0x7fff`, and conditionally calls `FUN_80104A68(object)`. The two overlays are
structural twins and matched at 37 instructions.

F0412 is a short lifecycle branch. It calls `FUN_801049C0(object)`, tests the
signed halfword at object `+0x2e`, checks related-record bytes `+0x00`, `+0x06`,
and object byte `+0x07`, then sets related byte `+0x5e` before the negative
path's visibility helper. The alternate path gates `FUN_80104A68(object)` on
bit 0 of `DAT_80170574`. Both twins matched at 20 instructions.

F0551 and F0555 share the same 21-instruction shape: a byte-state branch into
the local state operation followed by a zero test of object byte `+0x51` and a
call to `FUN_80104A68(object)`. Their exact source forms preserve the helper
call argument in the delay slot and keep the byte field access unsigned.

## Why this batch outperformed 001 and 002

Batches 001 and 002 each produced 2/20 strict matches, all from F0217, for a
10% identity rate. Batch 003 produced 8/20 (40%). The improvement is explained
by structural compatibility, not by a relaxed matcher or a compiler-profile
change: the eight matches were four paired overlay families with repeated
control-flow templates, explicitly recovered field widths, direct helper
contracts, and no indirect calls. The selected sources also preserved exact
delay-slot argument preparation and related-record access order. Generic
animation-helper similarity alone did not produce this result and remains an
insufficient selection feature.

## F0217 and successful-family inventory

There are no remaining untouched F0217 members. All four F0217 identities from
the two earlier batches are now strict verified anchors. F0656, F0412, F0551,
and F0555 likewise have no remaining untouched members: every member in each
family is represented by the eight promoted identities above. Their structural
patterns are calibration evidence for selection, not permission to duplicate
identities or reopen exhausted candidates.

The 12 nonmatching identities remain in the batch-003 ledger history with one
attempt each and were not rewritten or requeued by this audit. Their profile
rows remain profile-nonmatching; no status is inferred from the aggregate
eight-match result.
