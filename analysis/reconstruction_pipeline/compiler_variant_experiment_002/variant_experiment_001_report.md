# Automated compiler variant experiment 001

Profile: `gcc-2.7.2-psx-o2-g0`. Selected `100` existing boundary-qualified GCC 2.7.2 near matches and generated `66` unique variants. Added `2` preserved verified regression controls.

The runner preserves original source files, fingerprints generated source and local headers, rejects duplicate source hashes, compiles in isolated per-variant work directories, and applies strict raw comparison with explicit relocation resolution.

## Selection

- Existing nonverified artifact only.
- GCC 2.7.2 raw mismatch count from 1 through 5.
- Candidate instruction count equals target count.
- ELF `FUNC` size equals the independently counted target byte length.
- No-op baseline copies are excluded from the variant budget; use `--include-baseline-copies` only for diagnostic reproducibility checks.
- Verified ledger identities are excluded.

## Generated recipes

- `parenthesize-rhs`: 29
- `single-argument-temporary`: 34
- `swap-if-branches`: 3

The queue contains branch-delay and call-delay evidence classes where available. Two preserved verified implementations run separately as regression controls. A result is a strict potential only if raw words match after supported relocation resolution, candidate and target SHA-256 values agree, and the generated ELF `FUNC` boundary is independently qualified.

## Execution summary

- Compile/object ready: `272/272`.
- Strict-potential rows: `6`.
- Nonregressions retained for ranking: `61`.
- Regressions rejected: `211`.
