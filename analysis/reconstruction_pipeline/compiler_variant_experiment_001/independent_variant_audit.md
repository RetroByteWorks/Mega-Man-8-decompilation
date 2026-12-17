# compiler_variant_experiment_001 independent audit

Audited `144` objects across four profiles.

- `corrected-bucket-boundary-regressions`: 62
- `corrected-bucket-raw-worse-regressions`: 49
- `independent-boundary-failures`: 63
- `independent-raw-exact-objects`: 6
- `nonregression-baseline-preserved`: 42
- `nonregression-instruction-similarity-improved`: 0
- `nonregression-raw-improved`: 0
- `nonregression-rows`: 42
- `regression-control-results`: 8
- `regression-results`: 102
- `relocation-failures`: 0
- `reported-bucket-boundary-regressions`: 81
- `reported-bucket-nonregressions`: 25
- `reported-bucket-raw-worse-regressions`: 30
- `reported-bucket-regression-controls`: 8
- `reported-nonregression-baseline-preserved`: 25
- `reported-nonregression-raw-improved`: 0
- `reported-nonregression-rows`: 25
- `reported-nonregression-similarity-improved`: 0
- `sha256-mismatches-on-raw-exact`: 0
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

The original runner reported `3` strict-potential rows. Independent identity, boundary, SHA-256, and relocation checks show that every strict row is an existing `main:MAIN:80104ccc` or `overlay:STAGE05:801dfb9c` regression control under the three older profiles; there are zero new matching identities and zero duplicate new identities.
The first 144-row manifest left `source` blank for generated MAIN rows while the comparison path selected the resident target only for `source == main`. Consequently, 24 MAIN rows were reported with a zero-length target and their old raw status was not evidentiary. The independent audit recomputed targets by module/address; those rows remain non-promotions or controls.
The reported `119`-result rejection bucket decomposes as `81` boundary regressions, `30` raw-worse candidate regressions, and `8` regression-control rows. The `25` reported nonregressions contain `0` raw improvements, `0` instruction-similarity improvements, and `25` baseline-preserving rows.

## Nonregression handling

Rows are called improvements only when the independent raw mismatch count decreases or the reported instruction similarity exceeds the original GCC 2.7.2 baseline. Equal-distance variants are baseline-preserving, not improvements.
Reported nonregression recipes: 14 `baseline-copy`, 10 `parenthesize-rhs`, 1 `single-argument-temporary`. Independent sequence similarity improved in zero rows; any raw reduction remains a partial nonmatch until strict raw bytes, SHA-256, and boundaries all pass.

## Relocation and boundary interpretation

All six independently strict rows have zero unresolved relocations and matching SHA-256 values. Unsupported or unresolved symbols never qualify. The corrected variant runner writes explicit `main`/`overlay` source identity and rechecks ELF `FUNC` size before ranking, preventing the first-run target-path defect from influencing the next queue.
