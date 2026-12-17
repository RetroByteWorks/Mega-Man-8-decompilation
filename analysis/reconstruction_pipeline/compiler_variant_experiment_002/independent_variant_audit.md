# compiler_variant_experiment_002 independent audit

Audited `272` objects across four profiles.

- `corrected-bucket-boundary-regressions`: 170
- `corrected-bucket-raw-worse-regressions`: 33
- `independent-boundary-failures`: 171
- `independent-raw-exact-objects`: 11
- `nonregression-baseline-preserved`: 60
- `nonregression-instruction-similarity-improved`: 0
- `nonregression-raw-improved`: 6
- `nonregression-rows`: 66
- `regression-control-results`: 8
- `regression-results`: 206
- `relocation-failures`: 0
- `reported-bucket-boundary-regressions`: 170
- `reported-bucket-nonregressions`: 61
- `reported-bucket-raw-worse-regressions`: 33
- `reported-bucket-regression-controls`: 8
- `reported-nonregression-baseline-preserved`: 60
- `reported-nonregression-raw-improved`: 1
- `reported-nonregression-rows`: 61
- `reported-nonregression-similarity-improved`: 0
- `sha256-mismatches-on-raw-exact`: 5
- `strict-potential-controls-or-ledger`: 6
- `strict-potential-duplicate-identity-rows`: 0
- `strict-potential-new-identities`: 0
- `strict-potential-objects`: 6

## Strict potential handling

- `gcc-2.7.2-psx-o2-g0` `main:MAIN:80104ccc` `regression-control`: independently strict raw exact, boundary `true`, SHA `true`.
- `gcc-2.7.2-psx-o2-g0` `overlay:STAGE05:801dfb9c` `regression-control`: independently strict raw exact, boundary `true`, SHA `true`.
- `gcc-2.8.0-psx-o2-g0` `main:MAIN:80104ccc` `regression-control`: independently strict raw exact, boundary `true`, SHA `true`.
- `gcc-2.8.0-psx-o2-g0` `overlay:STAGE05:801dfb9c` `regression-control`: independently strict raw exact, boundary `true`, SHA `true`.
- `gcc-2.8.1-psx-o2-g0` `main:MAIN:80104ccc` `regression-control`: independently strict raw exact, boundary `true`, SHA `true`.
- `gcc-2.8.1-psx-o2-g0` `overlay:STAGE05:801dfb9c` `regression-control`: independently strict raw exact, boundary `true`, SHA `true`.

## Historical result reconciliation

The original runner reported `6` strict-potential rows. Independent identity, boundary, SHA-256, and relocation checks show that every strict row is an existing `main:MAIN:80104ccc` or `overlay:STAGE05:801dfb9c` regression control under the three older profiles; there are zero new matching identities and zero duplicate new identities.
This experiment used the corrected explicit `main`/`overlay` source identity and module/address target selection. Its five candidate raw-exact rows fail SHA-256 equality and therefore remain non-promoting despite resolved relocations.
The reported `211`-result rejection bucket decomposes as `170` boundary regressions, `33` raw-worse candidate regressions, and `8` regression-control rows. The `61` reported nonregressions contain `1` raw improvements, `0` instruction-similarity improvements, and `60` baseline-preserving rows.

## Nonregression handling

Rows are called improvements only when the independent raw mismatch count decreases or the reported instruction similarity exceeds the original GCC 2.7.2 baseline. Equal-distance variants are baseline-preserving, not improvements.
Reported nonregression recipes: 32 `parenthesize-rhs`, 29 `single-argument-temporary`. Independent sequence similarity improved in zero rows; any raw reduction remains a partial nonmatch until strict raw bytes, SHA-256, and boundaries all pass.

## Relocation and boundary interpretation

All six independently strict rows have zero unresolved relocations and matching SHA-256 values. Unsupported or unresolved symbols never qualify. The corrected variant runner writes explicit `main`/`overlay` source identity and rechecks ELF `FUNC` size before ranking, preventing the first-run target-path defect from influencing the next queue.
