# Compiler code-generation diagnosis pilot audit

The independent audit covers 44 historical objects. It found 13 strict exact object/profile rows and 8 unique module/address identities. Duplicate profile observations: 5; case-only module aliases: 0. Neither creates a separate ledger function.

The reconciled ledger contains 426 rows after promotion. SHA-256 failures in the pilot: 0; unresolved-relocation failures: 0; boundary failures among all profile rows: 12.

## Reusable patterns

- `branch-polarity-and-delay`: 2 strict anchors, 0 remaining inventory rows with the same diagnosed source signature, 5 total applicable rows.
- `global-byte-width`: 2 strict anchors, 0 remaining inventory rows with the same diagnosed source signature, 2 total applicable rows.
- `global-signed-halfword`: 1 strict anchors, 3 remaining inventory rows with the same diagnosed source signature, 4 total applicable rows.
- `global-word-width`: 2 strict anchors, 0 remaining inventory rows with the same diagnosed source signature, 2 total applicable rows.
- `pointer-lifetime-reuse`: 2 strict anchors, 0 remaining inventory rows with the same diagnosed source signature, 2 total applicable rows.

Experiment 002's five raw-exact/SHA-discrepant rows remain rejected by the SHA guard. The pilot has zero SHA discrepancies, so no pilot promotion relies on raw equality alone.

Promotion requires exact module/address identity, independent ELF function boundaries, strict raw bytes, independently recomputed SHA-256 values matching the recorded target/candidate hashes, and zero unresolved relocations.
