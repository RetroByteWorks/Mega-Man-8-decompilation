# Boundary-gap audit 001

This audit covers the 123 identities classified as `boundary-evidence-gap` by
`unverifiable_audit_001`. It uses target assembly address continuity, ELF
`FUNC` size, `.text` size, candidate instruction count, and the existing raw
comparison results. It does not change the raw matcher.

Results: 552 observations were inspected. There were 118 section-padding-only
observations, 116 one-word `FUNC` metadata delay-slot observations, 78 candidate
`.text`-short observations, and 240 genuine size/code-generation observations.
At identity level, 39 have explicit delay-slot metadata evidence, 72 have
genuine size/code-generation evidence, and 12 have mixed padding evidence. All
123 target instruction lists are contiguous, start at the identity address, and
end with a valid `jr ra`/delay-slot tail. No missing ELF symbol metadata or
target extraction error was found in this population.

The common metadata shape is target-sized `.text`, target-sized candidate
instruction count, and `FUNC` size exactly one word below the target. The
`STAGE03:801de274` example has a 96-byte target and `.text`, a 24-instruction
candidate, and a 92-byte `FUNC`; the omitted word is the final delay-slot `nop`.
That is boundary evidence only. The current raw mismatch remains a mismatch.

The bounded queue is
`boundary_gap_audit_001/historical_verification_queue_boundary_recovery_001.csv`.
It contains 39 existing readable C sources, all with zero unresolved
relocations in the selecting observation, and passes C89 preflight. No source
was generated, no bytes were truncated, and no current nonmatch was promoted.

The machine-readable artifacts are `boundary_gap_audit_001/`:

- `boundary_gap_summary.json`
- `boundary_gap_functions.csv`
- `boundary_gap_artifacts.csv`
- `historical_verification_queue_boundary_recovery_001.csv`

## Historical recovery result

The queue ran in external Ubuntu WSL across all four historical profiles. All
156 objects compiled and assembled; there were zero source-compile failures and
zero object-tool failures. The independent audit found zero strict raw-exact
objects and zero exact functions. All 156 objects had genuine instruction
mismatches; 116 also failed the authoritative ELF `FUNC` boundary check, while
40 had a target-sized boundary but remained raw nonmatches. All 156 had zero
unresolved relocations and passed SHA-256 comparison. Four local intra-section
`R_MIPS_26` relocations were resolved explicitly as `local-section-offset`.
All 156 also passed independent SHA-256 consistency checks against their raw
reports; candidate/target equality was not inferred for nonmatches.

Every candidate is recorded in
`historical_runs/boundary_recovery_001/boundary_recovery_results.csv` with its
boundary-failure count, raw mismatch range, local relocation count, and precise
deferred reason. Ledger reconciliation added zero rows and left 413 unique
verified functions. No C source was modified.
