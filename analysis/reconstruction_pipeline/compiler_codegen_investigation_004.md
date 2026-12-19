# Compiler reconstruction investigation 004

Date: 2026-12-18

## Batch 002 audit

Sixteen historical objects were audited independently. Two unique identities
were exact under GCC 2.7.2 and passed module/address identity, ELF boundaries,
independent SHA-256, one resolved relocation each, zero unresolved
relocations, source provenance, and ledger uniqueness:

- `overlay:STAGE08:801dff20`
- `overlay:STAGE0D:801eeb40`

The other two identities were not promoted. The audit found no duplicate
objects, SHA failures, relocation failures, or provenance failures. The ledger
is now 544 unique identities.

## Refined parent-pointer pattern

The correction succeeds for compact branch-return helpers where the only
source-level change is extending the lifetime of one word pointer loaded from
the same object offset. The target and corrected candidate must have the same
control-flow graph, branch polarity, call set, delay-slot argument preparation,
and epilogue shape. A boundary delta is acceptable only when it is explained
by removal of the redundant load.

It failed for `STAGE03:801e5f6c` and `STAGE0B:801e59fc` because those functions
also differed in branch-delay argument preparation, jump placement, helper-call
scheduling, and emitted size. Their candidate ELF functions were four bytes
short under the historical profiles. Parent-pointer reuse was therefore a
real but insufficient correction; the remaining differences are separate
control-flow/scheduling and boundary mechanisms.

The reusable guard is updated in
`compiler_codegen_pattern_knowledge_base.json`.

## Inventory expansion

The uncapped mechanism scan now reports 50 readable, unverified candidates in
the current filtered pool: 16 ABI/prototype, 14 register-lifetime, 10 pointer
or indexing, 4 branch/delay, 2 global-width, 3 other, and 1 dispatch. The
previously deferred ABI and register rows were rechecked without the former
per-category cap. Most are not safe source corrections: they combine
unresolved symbol/address materialization, branch layout, constant width, or
epilogue differences. The recurring one-word mismatch family in the ABI rows
is an unresolved local-call target, not a prototype error.

The largest previously justified queue was the six-source verified-family
expansion in
`historical_verification_queue_verified_family_expansion_001.csv`; it is
already complete and must not be rerun:

- F0058 animation/state initializers: four overlay candidates with a shared
  verified implementation shape and stage-local callback evidence.
- F0523 movement/animation helpers: two candidates with verified signed-
  halfword branch and resident-helper anchors.

It passed the historical C89 preflight and produced two promoted identities;
the other four objects remain deferred. The remaining ranked rows are retained
for diagnosis. The new four-source prototype experiment is also deliberately
not queued after its modern gate regressed all four functions: explicit
prototypes and branch-body inversion increased the mismatches rather than
isolating a source correction. Padding a historical queue to 50 would now
require speculative source variants or unproven compiler assumptions.
