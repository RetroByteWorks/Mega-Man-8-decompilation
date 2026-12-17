# EASY campaign pilot 001 independent audit

The four historical profiles produced complete results for all 20 queued
functions: 80/80 compile-ready objects, zero profile failures, zero source
compile failures, and zero object-tool failures.

## Strict results

The independent audit in `independent_sha_boundary_audit.csv` verified 15
strict raw matches. Every promoted row has:

- exact `(module,address)` identity against the queue;
- matching target assembly and ELF FUNC boundary;
- independent target and candidate SHA-256 values matching the reported
  comparison artifacts;
- fully resolved supported relocations and zero unresolved relocations; and
- zero independent raw word mismatches.

All 15 strict matches came from `gcc-2.7.2-psx-o2-g0`:

| Profile | Strict raw matches | Objects | Rate |
|---|---:|---:|---:|
| gcc-2.7.2-psx-o2-g0 | 15 | 20 | 75% |
| gcc-2.95.2-psx-o2-g0 | 0 | 20 | 0% |
| gcc-2.8.1-psx-o2-g0 | 0 | 20 | 0% |
| gcc-2.8.0-psx-o2-g0 | 0 | 20 | 0% |

The 15 identities were reconciled into the consolidated ledger, which now
contains 331 unique identities. No prior ledger identity was duplicated.

## Deferred residuals

The remaining five functions were not promoted:

- `overlay:DEMO:801d92a8` — three GCC 2.7.2 raw differences and an unresolved
  relocation in the nonmatching object;
- `overlay:STAGE01:801dc3f0` — two GCC 2.7.2 raw differences and an unresolved
  relocation;
- `overlay:STAGE04:801d946c` — two GCC 2.7.2 raw differences and an unresolved
  relocation;
- `overlay:STAGE07:801dd9b0` — one raw difference, fully produced object;
- `overlay:STAGE0D:801f3968` — one raw difference, fully produced object.

The first three are now `UNVERIFIABLE` until relocation evidence is resolved.
The last two are now `NEEDS_RESEARCH` because their historical objects were
complete but differ in compiler register allocation/scheduling. They remain
deferred and are excluded from duplicate EASY selection.

Modern GCC produced no canonical matches for this pilot; this does not alter
the strict historical result.
