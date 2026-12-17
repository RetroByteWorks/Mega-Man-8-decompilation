# Compiler variant experiment 002 candidate inventory

Prepared 2026-12-17 from existing GCC 2.7.2 artifacts. This is a bounded
selection record, not a promotion report.

- Selected identities: 100
- Previously verified identities excluded: 415-ledger membership
- Prior experiment-001 identity overlap: 0
- Generated source-level variants: 66
- Regression controls: 2
- Execution manifest rows: 68
- C89 compatibility: 68/68

Evidence classes:

- near-match: 61 identities
- branch-delay: 34 identities
- call-delay: 5 identities

Generated transformations:

- `single-argument-temporary`: 34
- `parenthesize-rhs`: 29
- `swap-if-branches`: 3

No-op baseline copies are intentionally excluded from this queue after the
experiment-001 audit showed that they only preserved the baseline or exposed
the old MAIN target-identity defect. Existing GCC 2.7.2 baseline artifacts
remain the comparison reference. Each generated row retains readable C
provenance, source/header fingerprints, module/address identity, and the
strict boundary/raw/SHA-256/relocation requirements.

External execution is intentionally pending. The command is recorded in
`docs/reconstruction_project_state.md` and uses all four historical profiles
with isolated queue results.
