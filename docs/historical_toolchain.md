# Historical PS1 toolchain installation

The historical lane is installed under `.toolchain/` and is ignored from
distribution. The exact source commits, release asset digests, Python package
versions, and MIPS binutils versions are recorded in
`.toolchain/toolchain_manifest.json`.

Installed compiler profiles:

- GCC 2.95.2-PSX, using maspsx `aspsx 2.86` behavior.
- GCC 2.8.1-PSX, using maspsx `aspsx 2.86` behavior.
- GCC 2.8.0-PSX, using maspsx `aspsx 2.77` behavior.
- GCC 2.7.2-PSX, using maspsx `aspsx 2.56` behavior and `--expand-div`.

The old-gcc release archives are from release `0.17`, and all four GitHub
release digests matched before extraction. maspsx is checked out at the pinned
commit. `splat64[mips]` is installed as `0.50.0` in the same virtual
environment. The upstream maspsx test pins are older; `PyYAML 5.4.1` cannot
build under the available Python 3.12, so the environment uses the versions
selected by splat64 0.50.0 (`PyYAML 6.0.3`, rabbitizer 1.16.2, and spimdisasm
1.43.0).

The host already supplied MIPS binutils 2.42. No sudo or system package
installation was performed. Old 32-bit compiler binaries cannot stat files on
the WSL `/mnt/c` mount, so only candidate C text and recursively staged quoted
headers are copied to the real WSL temporary directory
`${MM8_HISTORICAL_STAGE_ROOT:-/tmp/mm8-historical-stage}`; assembly, objects,
logs, and comparison reports remain under the project-local build tree. The
angle-bracket placeholder used by an earlier runner revision was invalid and
is rejected by the historical preflight.

Before a queue processes any candidate,
`tools/historical_toolchain_preflight.py` compiles one previously verified
source through every historical compiler, maspsx profile, and configured
assembler. A failing preflight stops the queue before candidate rows are
classified.

## Matrix results

The four baseline compiler profiles were run against the 10 pilot functions
and 20 additional representative exported-reference functions. The dimension
sweep additionally tested GCC 2.95.2 with O1/O3, G0/G8, maspsx 2.77/2.86,
division expansion on/off, and explicit `-mabi=32`. The explicit ABI flag is
rejected by the historical PSX compiler (`Invalid option 'abi=32'`), which is
recorded as a compatibility result rather than silently omitted.

Results are consolidated in
`analysis/reconstruction_pipeline/compiler_matrix_results.csv`. The 20
additional functions retain their exported-reference C as evidence, but that
output is not valid historical-C input: it exposes missing typedefs, globals,
and Ghidra-generated declarations. The bounded matrix uses generated
`matrix-compile-stub` sources for compile/object coverage only. These stubs do
not count toward C reconstruction progress or semantic compiler evidence; the
original exports remain unchanged and the manifest records both paths.

During resumed validation on 2026-12-15, fresh invocations of each project-local
32-bit old-GCC binary were terminated by the WSL host with `SIGSYS` on compat
syscall 384 before producing assembly. The gate therefore keeps the campaign
locked; earlier successful pilot artifacts are retained, but failed reruns are
not allowed to reuse those stale outputs. The failure is independent of the
`/mnt/c` stat workaround: the binaries are static i386 ELF executables, and
the Codex process is running with `NoNewPrivs: 1`, `Seccomp: 2`, and two
seccomp filters. A direct `--version` preflight reproduces the signal before
the compiler reads an input file.

`tools/run_historical_matrix.py` now performs that preflight before generating
or rewriting any historical result CSV. When the host rejects the binaries it
writes the diagnostic and SHA-256 inventory to
`analysis/reconstruction_pipeline/historical_runtime.json`, exits with a
runtime-blocked status, and preserves the last successful matrix artifacts.
The fresh external run remains recorded as four 30-function matrices with
30/30 object-ready rows and 5 canonical matches per profile; the blocked
Codex rerun is not evidence against those results and cannot authorize the
top100 wave.

The first external 400-candidate queue run was invalid: all 1,600 rows failed
before assembly because generated campaign sources included `<stdint.h>`,
which is not available in the PSX compiler include environment. The corrected
generator emits only local primitive typedefs, and the queue runner now treats
any non-object-ready row as a profile failure. See
`analysis/reconstruction_pipeline/historical_verification_validation.json`;
the old zero-match result must be rerun and is not a historical mismatch
result.
