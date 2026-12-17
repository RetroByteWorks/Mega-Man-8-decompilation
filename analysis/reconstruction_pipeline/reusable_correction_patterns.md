# Reusable reconstruction correction patterns

## Verified: direct dispatch-table indexing

Pilot 001 and pilot 002 independently verified this pattern under GCC 2.7.2:

```c
(*(code *)(&PTR_FUN_...)[index])();
```

or its `PTR_LAB_...` equivalent becomes:

```c
PTR_FUN_...[index]();
```

The typed Ghidra-shaped form makes the compiler scale the selector as a
function-pointer-sized element. Direct indexing emits the target four-byte
table scale. The pattern is reusable only when the selector is a verified byte,
the callback table identity and relocations are known, the ELF boundary is
stable, and the source remains readable C.

Evidence: four pilot-001 matches, twelve pilot-002 matches, and 36 new
pilot-003 matches, each with independent module/address identity, exact ELF
boundary, SHA-256 validation, and fully resolved relocations.

## Verified: unsigned byte-wrap constant

When a byte-valued result wraps modulo 256, the explicit readable C form
`+ 0xf8u` reproduced the target `addiu ..., 0xf8` where the signed-looking
`- 8` form emitted `addiu ..., -8`. This pattern was independently verified
by `overlay:STAGE00:801da65c` and `overlay:STAGE00:801da9b0` in pilot 003.

Apply it only when the target word, field width, and modulo-byte semantics all
agree; it is not a general signedness rewrite.

## Verified: signed halfword global declaration

Declaring the known global as `short` rather than `u32` reproduced the target
signed halfword load (`lh`) instead of the candidate word load (`lw`) for
`overlay:STAGE03:801e7ae4`. The declaration is evidence-backed by the target
load width and must not be generalized without matching symbol and layout
evidence.

## Pilot-003 hypotheses, not yet reusable

The six pilot-002 residuals expose three hypotheses:

- unsigned small constants may select `ori` rather than `addiu`;
- byte-wrap arithmetic may require an explicit `+ 0xf8u` form instead of `- 8`;
- a global declared as signed `short` may be required for an `lh` rather than
  `lw` load.

The unsigned-small-constant `ori` hypothesis remains unverified: all three
pilot-003 residual members using it remained nonmatching. It must not be
propagated as a reusable pattern.

## Verified exemplar: post-helper object-pointer field copy

`overlay:STAGE09:801db18c` verified under GCC 2.7.2 with a 25-instruction
boundary, two resolved relocations, and zero raw mismatches. Its readable C
form calls the object setup helper first, loads a source pointer from object
offset `0x50`, copies source halfwords at `0x0e` and `0x12` into the object,
adds the evidence-backed `0x28` offset to the second halfword, then conditionally
calls the reset helper when source byte `0x54` is nonzero. This is a verified
source model for similarly shaped wrappers, but must be reverified
independently for each module/address and helper target before family-wide
propagation.

## Verified-family expansion 001: reusable evidence, not promotion

The 413 verified implementations were searched against the remaining eligible
resident and overlay inventory using normalized structural fingerprints,
family membership, target instruction counts, call targets, and field offsets.
Only six previously unattempted members passed the bounded high-confidence
selection gate. They use two reusable models:

- F0058 animation initialization: byte state at offsets `0x1`/`0x2`, the
  verified `8010488c` initializer, and a module-local completion callback.
- F0523 movement/animation wrapper: verified `801049c0`, a signed halfword at
  offset `0x2e`, and verified `80105864`; one extension adds a byte guard at
  `0x32` before `801072a0`.

The six-source modern campaign compiled and assembled all rows, but produced
zero canonical matches and zero strict raw matches. All six have authoritative
target boundaries and zero unresolved relocations; the failures are genuine
code-generation differences, not boundary or relocation waivers. The exact
per-row reasons are in
`analysis/reconstruction_pipeline/verified_family_expansion_001/verified_family_expansion_001_audit.csv`.

`DAT_801b29a6` is declared as an unsigned byte only because the target uses
`lbu`; no wider declaration was found in the readable candidate tree. The
near-structural STAGE03 dispatch candidate at `801dd1f8` was deliberately
excluded because its longer call/table chain did not meet the evidence
threshold. The seven pilot-004 sources remain in their existing separate
queue.

