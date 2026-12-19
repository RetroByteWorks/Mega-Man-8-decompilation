# Compiler code-generation pattern batch 001

This is a bounded, two-source assembly-guided batch. It is not a bulk
candidate campaign and does not assert that either pattern is historically
validated.

## Selection basis

- `overlay:STAGE0D:801f72b4` is the highest-confidence register-lifetime
  candidate. The target has one load of the parent pointer at `+0x50`, then
  reuses it for both halfword reads. The existing source repeats that load.
  This is a direct, source-level extension of the preserved pointer-lifetime
  evidence in the compiler code-generation knowledge base.
- `overlay:STAGE05:801dec70` is the highest-confidence ABI candidate. The
  target moves the saved object pointer into `a0` for the second call and
  stores through that call's argument. The existing source calls the helper
  without an argument. The correction changes only that prototype/call
  boundary.

The broader ranked inventory contains 46 eligible rows after identity and
active-queue exclusions, but no existing validated transform applies to them.
The remaining state-machine dispatch identities are excluded from this batch:
their post-dispatch field/state work makes the direct callback-table pattern
structurally inapplicable.

## Verification policy

Run C89 compatibility and the modern comparison first. Only these two new
source paths may enter the historical queue. Promotion requires the original
module/address identity, ELF function boundary, exact raw bytes, SHA-256,
resolved relocations with zero unresolved fields, provenance, and ledger
uniqueness.
