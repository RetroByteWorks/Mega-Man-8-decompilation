# Verified-mechanism inventory pilot 001

This bounded pilot contains 14 previously source-free identities. Every source
is hand-authored from the module-qualified original disassembly and an explicit
assembly-guided semantic model. No source is a F0089 variant, a STAGE05 typed
animation initializer, a constant-materialization experiment, or a duplicate
of an existing candidate.

## Groups

| group | identities | mechanism |
| --- | ---: | --- |
| structural twins | 8 | fixed-point parent-relative arithmetic, signed coordinate windows, fixed-point clamps, and byte state transitions |
| direct byte/global helpers | 6 | byte-width field access, table indexing, decrement/wrap behavior, fixed-point field updates, and global-table initialization |

The source models deliberately keep byte loads/stores, signed halfword fields,
evaluation order, and merged stores visible. Functions with helper calls were
not selected for this pilot because the F0089 correction showed that call delay
slot scheduling is a distinct backend mechanism; these candidates do not need
an unresolved `ori` versus `addiu` correction to be meaningful tests.

## Exclusions

The two F0089 correction sources, the three suspended STAGE05 typed animation
initializers, all existing manual candidates, all previously queued identities,
and all ledger identities were excluded. Constant-only rows and rows whose
semantics could not be fixed without guessing a structure or prototype were
also excluded.

The historical queue is intentionally isolated at
`historical_verification_queue_verified_mechanism_inventory_pilot_001.csv`.
No identity is promoted by modern compilation or by family membership; strict
promotion still requires a qualified module/address boundary, raw-byte and
SHA-256 agreement, resolved relocations, source provenance, and ledger
uniqueness.
