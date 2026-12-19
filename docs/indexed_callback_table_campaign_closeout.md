# Indexed callback-table campaign closeout

Date: 2026-12-18

The direct indexed callback-table campaign is closed. Across the pilot and
bounded follow-up queues, 129 source observations were historically compiled
under four profiles. The independent strict audits promoted 113 new unique
module/address identities: 9 from the pilot, 100 from batch 002, and 4 from
batch 003. The verified ledger is now 541 unique identities.

## Validated correction

The correction is applicable only when all of the following evidence is
present:

- target code contains `sll index,2`, `lw` from the indexed table, and `jalr`;
- the source contains the evidence-backed scalar `volatile unsigned char`
  table declaration and casted indexed callback expression;
- the callback has the independently supported `void (*)(void)` signature and
  an eight-bit selector;
- the correction changes only the table to a four-byte code-pointer array and
  removes the decompiler's byte arithmetic; and
- no object/state work follows the callback in the target function.

The correction is not applicable to compiler-generated `jr` switch tables,
state-machine dispatchers, callbacks with post-dispatch field work, unresolved
or address-only table evidence, different callback signatures, or candidates
whose remaining differences require an unvalidated register/scheduler model.
The shared overlay load base never replaces the `(module, virtual address)`
identity.

All promotions required independent ELF `FUNC` boundary agreement, strict raw
instruction equality, target/candidate SHA-256 equality, supported resolved
MIPS relocations, zero unresolved relocations, assembly-guided provenance, and
ledger identity uniqueness. Canonical-only agreement and profile identity were
never sufficient.

The remaining state-machine dispatch identities are a separate investigation;
they are not callback-table corrections and are excluded from future automated
callback batches.
