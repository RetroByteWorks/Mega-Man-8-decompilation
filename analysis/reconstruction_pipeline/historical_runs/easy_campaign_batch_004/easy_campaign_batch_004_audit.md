# EASY campaign batch 004 independent audit

The parent batch contained 20 new candidates and 80 historical profile
objects. Four profiles completed. Six sources failed to compile in every
profile because the generated header lacked the legacy `uint`, `ushort`, and
`bool`/`false` aliases; the failures were not counted as machine-code
mismatches. A separate six-source correction queue added those aliases and
corrected the evidence-backed prototype of `FUN_801e0fd8` from an empty
parameter list to `(int, char)`.

## Strict results

Independent auditing of the parent queue found two exact raw matches under
GCC 2.7.2. Both have exact module/address identity, equal ELF function
boundaries, independent SHA-256 equality, and zero unresolved relocations:

- `main:MAIN:80102518`
- `main:MAIN:801029b0`

The parent audit covered all 80 objects without duplicate references or
missing queue keys. The remaining compiled rows were deferred; the six
compile-failed sources were repaired only in the correction queue.

The correction queue covered 24 profile objects after the prototype fix. It
compiled and assembled 24/24, had zero object failures, zero SHA-256 failures,
zero unresolved relocations, and zero strict raw matches. Its six candidates
remain deferred rather than promoted.

| Queue/profile | Strict raw matches | Objects | Rate |
|---|---:|---:|---:|
| batch 004 / gcc-2.7.2-psx-o2-g0 | 2 | 20 | 10% |
| batch 004 / gcc-2.95.2-psx-o2-g0 | 0 | 20 | 0% |
| batch 004 / gcc-2.8.1-psx-o2-g0 | 0 | 20 | 0% |
| batch 004 / gcc-2.8.0-psx-o2-g0 | 0 | 20 | 0% |
| correction 001 / all profiles | 0 | 24 | 0% |

The consolidated ledger now contains 342 unique `(module,address)` identities,
with zero duplicate identities. Audit and reconciliation artifacts are
`independent_sha_boundary_audit.csv` and `ledger_reconciliation.json` in this
directory and the correction directory.

The refreshed dynamic inventory contains 4,360 eligible game functions: 799
EASY, 3,514 NEEDS_RESEARCH, and 47 UNVERIFIABLE. The next prioritized EASY
queue has 100 rows; pilot-004 remains preserved and all completed batch
identities are excluded from new selection.
