# Compiler code-generation broad family batch 001

This bounded two-source batch is the first Tier-A family from the broad
inventory. F0210 contains untouched STAGE03/STAGE0B structural twins whose
original assembly has the same unsigned-byte countdown, zero-test, stage-local
helper sequence, movement delta update, and resident final call.

The source uses the repository's C89 aliases and preserves the target field
widths and evaluation order. C89 compatibility passes and both modern objects
compile and assemble. Modern GCC 12 emits a 24-instruction tail-call/conditional
frame shape against the 26-instruction target: it delays frame allocation until
the countdown-zero path and tail-calls `FUN_801049c0`, while the target saves
`s0/ra` at entry and uses one shared epilogue. This is an expected historical
backend/scheduling difference, not a compilation or harness failure, and the
source remains suitable for external historical verification.

Only these two new source paths are queued. The rejected prototype queue is
not referenced or executed.

## Historical result and F0210 mechanism

The four-profile historical run compiled and assembled all eight objects with
zero source or object-tool failures. Independent promotion audited module and
address identity, the 26-instruction target boundary, the ELF function symbol
size, raw words, independent target/candidate SHA-256 values, resolved
relocations, provenance, and duplicate identities.

Both candidates are strict raw-exact under `gcc-2.7.2-psx-o2-g0`:

- `overlay:STAGE03:801db478`: 26 instructions, 104-byte ELF function, three
  resolved relocations, zero unresolved relocations, zero raw mismatches.
- `overlay:STAGE0B:801dba34`: 26 instructions, 104-byte ELF function, three
  resolved relocations, zero unresolved relocations, zero raw mismatches.

The matching mechanism is an unsigned-byte countdown at object offset `0x50`:
the old byte is decremented and stored, the zero test selects a stage-local
no-argument helper and a stage-local movement-delta helper, the returned delta
is stored at offset `0x54` and added to the object position at offset `0x10`,
and both paths converge on resident `FUN_801049c0`. Preserving the byte width,
old-value semantics, helper-call order, and shared return path is what lets
the GCC 2.7.2 historical backend reproduce the target. The GCC 2.8.0,
GCC 2.8.1, and GCC 2.95.2 profiles compiled successfully but remained
nonmatching and were not promoted.
