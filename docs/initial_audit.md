# Initial audit

Audit scope: exported Mega Man 8 PS1 NTSC-U main executable `SLUS_004.53`, using the read-only original at `<local-game-root>/SLUS_004.53` and the generated tree under `exports/`.

## Baseline result

The export inventory contains **1459 functions** (1460 CSV lines including the header). The reported decompiler status is **1459 success, 0 failed**. This is an export-success result, not a claim that every row is a real file-backed instruction function.

| Classification | Count |
|---|---:|
| Sony Psy-Q SDK / system library | 779 |
| Sony Psy-Q SDK internal, unidentified symbol | 12 |
| BIOS wrapper | 43 |
| Compiler/runtime utility | 4 |
| Startup | 4 |
| Synthetic GTE pseudo-function | 153 |
| Confirmed game function | 1 |
| Unidentified game function | 454 |
| RAM/non-file function artifact | 8 |
| Malformed/linker non-code artifact | 1 |
| **Total** | **1459** |

The remaining unidentified functions are **474**: 454 generic game-region `FUN_` functions, 12 generic functions inside the SDK region, and 8 RAM-block entries. The two generic BIOS trampolines are classified by their instruction evidence rather than left unidentified.

## Export integrity checks

- C files: **1459**; assembly files: **1459**.
- Expected filename coverage: C missing `0`, extra `0`; ASM missing `0`, extra `0`.
- Zero-byte C files: **0**. Zero-byte assembly files: **162** (153 GTE pseudo-functions, 8 RAM artifacts, and the one-byte `0x800c0be8` startup/linker artifact).
- Rows containing any Ghidra warning comment in C: **259**. Rows containing the bad-instruction/truncated-control-flow warning: **165**; these include all 153 GTE rows, the 8 RAM rows, the `0x800c0be8` artifact, and three startup rows whose exported region ends in non-code/data.
- CSV status failures: **0**. Thus the operational export-failure count is zero, while the anomalous/non-file-output count is 162.
- Duplicate addresses: **0**. Duplicate names are intentional/repeated symbols: `memclr` appears three times and `memset` twice.
- Duplicate C content: the three `memclr` copies are byte-identical. Duplicate ASM content is dominated by the 162 empty files and does not establish duplicate functions.

## Classification evidence

The full row-by-row audit, including address, size, memory block, classification, evidence, output byte counts, and warning diagnostics, is in [`reference/function_classification.csv`](../reference/function_classification.csv). No speculative game names have been introduced. `main` is the only confirmed game function in the export by explicit symbol evidence; all other game-region functions remain address-based `FUN_` entries.

The GTE rows are synthetic Ghidra `GTEMAC` functions at `0x20000000`–`0x20000260`, each size 1. They represent macro/intrinsic definitions rather than bytes in the PS-X EXE. The eight `RAM` rows are outside the file-backed load interval and should be treated as data/function-analysis artifacts pending Ghidra review.

## Source artifacts and limitations

The audit did not modify the original disc directory, PS-X EXE, OVL files, Ghidra project, or existing exports. It only added the requested research files. Function names such as `FUN_...`, `*_OBJ_*`, and `BIOS_OBJ_*` are retained as evidence; they are not upgraded to game identifications without stronger proof.
