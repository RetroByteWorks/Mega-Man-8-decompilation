# Compiler code-generation pattern batch 001 audit

## Promotion

Eight historical objects were independently audited: two sources across GCC
2.7.2, 2.8.0, 2.8.1, and 2.95.2. The audit found three exact object/profile
rows, all for the single identity `overlay:STAGE0D:801f72b4`:

- GCC 2.7.2: exact, 8 instructions, zero relocations.
- GCC 2.8.0: exact, 8 instructions, zero relocations.
- GCC 2.8.1: exact, 8 instructions, zero relocations.

All three observations have identical independently recomputed target and
candidate SHA-256 values, matching module/address identity, exact ELF `FUNC`
boundaries, and zero unresolved relocations. The queue has no duplicate object
references or identity aliases, and all eight rows have valid assembly-guided
source provenance. They represent one new identity, so reconciliation promotes
exactly one row and the ledger reaches 542 unique identities.

GCC 2.95.2 does not match this source: it allocates the parent pointer and
halfword values differently. This makes the successful source correction
applicable to the GCC 2.7.x/2.8.x family tested here, but not a universal
compiler fingerprint or a GCC 2.95.2 rule.

## Successful source correction

The original source evaluated `*(param_1 + 0x50)` separately for both stores.
The promoted source introduces one C local:

```c
parent_1 = *(int *)(param_1 + 0x50);
```

Both halfword reads then use `parent_1`. The target has one `lw` from `0x50(a0)`
and reuses that register for both reads; the baseline had two loads. Historical
GCC 2.7.2, 2.8.0, and 2.8.1 all emit the exact eight target instructions from
this source form. GCC 2.95.2 emits the same broad dataflow but different
register allocation, so the rule is a compiler-family-specific reconstruction
pattern rather than a semantic equivalence claim.

## Rejected candidate: `overlay:STAGE05:801dec70`

The ABI correction was directionally right: passing `param_1` to
`FUN_801dfbcc` produces the target's `move a0,s0` before the call and resolves
both call relocations. It is not promoted.

- GCC 2.7.2: exact 15-instruction boundary, all relocations resolved, one
  non-relocation mismatch at offset `0x24`: candidate stores through `s0`
  (`sh v0,0x12(s0)`), while the target stores through `a0`
  (`sh v0,0x12(a0)`). This is register allocation/scheduling, not source
  semantics and not a boundary failure.
- GCC 2.8.0 and 2.8.1: the same store-register mismatch plus a four-byte-short
  emitted function. Their epilogue puts `addiu sp,sp,24` in the `jr` delay
  slot, yielding a 14-instruction candidate against the 15-instruction target.
  This is compiler-specific epilogue scheduling and an emitted-boundary
  mismatch, not evidence for another source argument correction.
- GCC 2.95.2: the epilogue shortfall remains and the arithmetic temporary moves
  to `v1` instead of `v0` at the halfword load, subtract, and store. This is
  additional register allocation divergence.

All failed rows have resolved relocations and independently valid SHA-256
values. The failure is therefore code generation/boundary behavior, not a
relocation or evidence-integrity problem.
