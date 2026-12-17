# Automated compiler variant experiment 001

Profile: `gcc-2.7.2-psx-o2-g0`. Selected `20` existing boundary-qualified GCC 2.7.2 near matches and generated `34` unique variants. Added `2` preserved verified regression controls.

The runner preserves original source files, fingerprints generated source and local headers, rejects duplicate source hashes, compiles in isolated per-variant work directories, and applies strict raw comparison with explicit relocation resolution.

## Selection

- Existing nonverified artifact only.
- GCC 2.7.2 raw mismatch count from 1 through 5.
- Candidate instruction count equals target count.
- ELF `FUNC` size equals the independently counted target byte length.
- Verified ledger identities are excluded.

## Generated recipes

- `baseline-copy`: 20
- `parenthesize-rhs`: 13
- `single-argument-temporary`: 1

The queue contains branch-delay and call-delay evidence classes where available. Two preserved verified implementations run separately as regression controls. A result is a strict potential only if raw words match after supported relocation resolution, candidate and target SHA-256 values agree, and the generated ELF `FUNC` boundary is independently qualified.

## Execution summary

- Compile/object ready: `144/144`.
- Strict-potential rows: `3`.
- Nonregressions retained for ranking: `25`.
- Regressions rejected: `119`.
