# EASY campaign batch 003 independent audit

The parent batch contained 20 new candidates and 80 historical profile
objects. All four profile reports completed, but five sources failed to parse
in every profile because the generated shared header lacked legacy aliases for
`bool`/`false`, `ushort`, and `uint`. These are source-compile failures, not
instruction mismatches; the five parent rows were not promoted or classified
as nonmatching.

The aliases were added in a separate five-source correction queue:
`easy_campaign_batch_003_correction_001`. Its C89 compatibility and modern
compile/object checks passed 5/5. Historical compilation then passed 5/5 in
all four profiles, with zero compile failures and zero object failures.

## Strict results

The corrected queue was independently audited across all 20 profile objects.
No function passed the strict identity, ELF boundary, independent SHA-256,
resolved-relocation, and raw-byte requirements. SHA-256 failures were zero;
eight objects retained unresolved relocations, so they cannot be promoted.

| Queue | Profile | Strict raw matches | Objects | Rate |
|---|---|---:|---:|---:|
| batch 003 parent | gcc-2.7.2-psx-o2-g0 | 0 | 15 compiled | 0% |
| batch 003 parent | gcc-2.95.2-psx-o2-g0 | 0 | 15 compiled | 0% |
| batch 003 parent | gcc-2.8.1-psx-o2-g0 | 0 | 15 compiled | 0% |
| batch 003 parent | gcc-2.8.0-psx-o2-g0 | 0 | 15 compiled | 0% |
| correction 001 | all four profiles | 0 | 20 | 0% |

The consolidated ledger remains at 340 unique `(module,address)` identities
with no duplicate rows. The five corrected candidates remain deferred for
assembly and relocation research. The complete independent audit is
`historical_runs/easy_campaign_batch_003_correction_001/independent_sha_boundary_audit.csv`;
reconciliation evidence is `ledger_reconciliation.json`.

The dynamic classifier now reports 817 EASY, 3,499 NEEDS_RESEARCH, and 44
UNVERIFIABLE functions out of 4,360 eligible game functions. The 20 parent
attempts and five correction attempts are excluded from duplicate selection;
the seven pending pilot-004 sources remain preserved.
