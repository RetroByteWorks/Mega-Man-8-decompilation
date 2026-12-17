# EASY campaign batch 002 independent audit

The parent batch covered 50 new candidates across four historical profiles.
All 200 profile rows were present and had no duplicate object references or
missing queue keys. One source (`main:MAIN:80127e2c`) failed to compile in all
four profiles because a source-normalization bug changed `PTR_DAT_80137850`
to `PTRDAT_80137850`. It was repaired and verified separately in
`easy_campaign_batch_002_correction_001`; the parent 50-object queue was not
rerun.

## Strict results

Nine functions passed the independent identity/boundary, SHA-256, resolved
relocation, and raw-word checks. All nine matched under GCC 2.7.2:

| Profile | Strict raw matches | Objects | Rate |
|---|---:|---:|---:|
| gcc-2.7.2-psx-o2-g0 | 9 | 50 | 18% |
| gcc-2.95.2-psx-o2-g0 | 0 | 50 | 0% |
| gcc-2.8.1-psx-o2-g0 | 0 | 50 | 0% |
| gcc-2.8.0-psx-o2-g0 | 0 | 50 | 0% |

The nine promoted identities are:

`main:MAIN:8013114c`, `overlay:STAGE02:801e6ab4`,
`overlay:STAGE05:801daa5c`, `overlay:STAGE07:801d972c`,
`overlay:STAGE0C:801dc664`, `overlay:STAGE03:801db5dc`,
`overlay:STAGE0B:801dbb98`, `overlay:STAGE04:801dc498`, and
`overlay:STAGE0A:801dc7ec`.

The ledger now contains 340 unique identities. The complete metadata-only
audit is `independent_sha_boundary_audit.csv`; reconciliation evidence is
`ledger_reconciliation.json`.

## Deferred results

The remaining 40 compiled objects are genuine nonmatches or relocation-
limited comparisons and remain out of the verified ledger. The corrected
single-source rerun compiled in all four profiles, had zero unresolved
relocations, and remained nonmatching in all four profiles; it is deferred as
NEEDS_RESEARCH rather than classified as a source compile failure.

Because the best-profile rate fell to 18%, the next campaign step remains a
bounded 20-function pilot rather than another 50–100-function expansion.
