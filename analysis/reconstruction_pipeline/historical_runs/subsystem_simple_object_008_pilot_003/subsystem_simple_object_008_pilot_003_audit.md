# Subsystem-simple-object-008 iterative pilot 003 audit

Pilot 003 contained 52 functions across four historical profiles, for 208
objects. Independent auditing used exact `(module,address)` identity, ELF
`FUNC` boundaries, independent SHA-256 equality, and strict raw comparison
after resolving only supported MIPS relocations.

All 208 objects reached comparison. The audit found 39 exact raw functions and
13 nonmatches under GCC 2.7.2. The three other profiles were retained as
controls and produced no raw matches. There were zero duplicate object
references, zero missing queue keys, zero SHA-256 failures, and zero
unresolved relocations. The eight relocation diagnostics were confined to
nonmatching rows; no exact row depended on unresolved relocation data.

## Matching rates by selection group

| Selection group | Functions | Exact raw matches | Nonmatches | Rate |
| --- | ---: | ---: | ---: | ---: |
| Previously unattempted dispatch siblings | 36 | 34 | 2 | 94.4% |
| Previously attempted near matches | 10 | 2 | 8 | 20.0% |
| Residual hypotheses | 6 | 3 | 3 | 50.0% |
| **Total** | **52** | **39** | **13** | **75.0%** |

The exact identities, boundaries, independent hashes, and relocation details
are recorded in `independent_sha_boundary_audit.csv`. The 39 exact identities
were reconciled into the consolidated ledger, which now contains 316 unique
module/address identities. No duplicate identity was added.

## Newly verified correction patterns

The direct `PTR_FUN_`/`PTR_LAB_` table-index correction matched 36 new members,
independently extending the earlier pilot evidence. Two residual corrections
also matched:

- Explicit unsigned byte-wrap arithmetic `+ 0xf8u` reproduced the target
  `addiu ..., 0xf8` form where `-8` emitted `addiu ..., -8` for
  `STAGE00:801da65c` and `STAGE00:801da9b0`.
- Declaring `DAT_801d291a` as signed `short` reproduced the target `lh` rather
  than the candidate `lw` for `STAGE03:801e7ae4`.

These are promoted in
`analysis/reconstruction_pipeline/reusable_correction_patterns.md`. The
unsigned-small-constant `ori` hypothesis remained nonmatching in all three
tests and was not promoted.

## Thirteen residual nonmatches

The residuals all have fully compared objects, exact or explicitly reported
ELF boundaries, and resolved relocation fields. Recurring discrepancies are:

- three `ori` versus `addiu` constant materializations for `0x04`/`0x40`;
- one additional `ori`/`addiu` pair at `0x38` and `0xf0`, plus a local control-flow
  jump difference;
- a global-address and unsigned-constant discrepancy in `STAGE04:801db460`;
- byte/halfword global width and signedness differences in `STAGE06:801da774`
  and `STAGE09:801d9684`;
- a function-return/signature width difference in `STAGE05:801e5c88`;
- paired local-state/register and load/store-width differences in
  `STAGE09:801db2b0` and `STAGE0D:801f4370`;
- unresolved control-flow/boundary behavior in `STAGE06:801e1150` and
  `STAGE0A:801e15b8`.

The remaining relocation/control-flow cases are deferred rather than treated
as infrastructure failures or padded corrections.

## Pilot 004

The remaining dispatch inventory was searched across previously attempted and
unattempted sources. Seven high-confidence readable C variants were selected
for pilot 004, covering the targeted width/signature/address corrections above.
Modern compilation/object generation passed 7/7, and historical C89
compatibility including duplicate typedef detection passed 7/7. No pilot-004
result is historically verified or promoted.

