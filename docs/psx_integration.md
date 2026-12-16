# PSXDecomp 0.7.2 integration

This is a compatibility lane around the existing Mega Man 8 pipeline. It does
not replace the GCC 12.4.0 harness or canonical matcher, and it does not start
the top-100 reconstruction campaign.

## Current evidence

`tools/psx_probe.py` reads the external executable and overlays in place and
writes metadata to `analysis/reconstruction_pipeline/psx_probe.json`. The
current probe records the PS-X EXE entry point, `gp0`, text/data/BSS/stack
fields, PsyQ stamps and strings, SDK-classification counts, and hashes. The
compiler candidate list comes from `config/compiler_profiles.json`; it is not
derived from SDK signatures. SDK/library evidence comes from the existing
Ghidra classification export and PsyQ metadata conventions.

The MM8 overlay export has 15 modules (`DEMO` and `STAGE00` through
`STAGE0D`). The existing entry-point table places them all at
`0x801d8000`. They are loaded at different times, so the stable identity is
`(module, virtual_address)`, not virtual address alone.

## Reproducible toolchain lane

The working lane remains:

```text
mipsel-linux-gnu-gcc 12.4.0
-mips1 -mfp32 -mabi=32 -mno-abicalls -fno-pic -G0 -O2
-fno-builtin -fno-stack-protector -mno-mips16
```

The historical candidates are installed locally under `.toolchain/`. The
profiles pin the evidence, paths, and environment override names. A fresh
installation can be reproduced with:

```text
# Use an approved local cache or lawful local source. These commands were not run.
git clone https://github.com/decompals/old-gcc.git /opt/mm8-toolchains/old-gcc
git -C /opt/mm8-toolchains/old-gcc checkout b74211c9d959e9724802f3177c8229cd67202c87
git clone https://github.com/mkst/maspsx.git /opt/mm8-toolchains/maspsx
git -C /opt/mm8-toolchains/maspsx checkout 423ffc6bca05e53f9b7ab06159d0cbe71111bc90

# Build/use the exact old-gcc release or Dockerfile asset selected from the
# old-gcc checkout, then set only a path outside this repository:
export MM8_GCC_2952_PSX=/opt/mm8-toolchains/gcc-2.95.2-psx/bin/gcc-2.95.2-psx
export MM8_MASPSX=/opt/mm8-toolchains/maspsx
```

For this project the equivalent configured paths are the local entries in
`config/compiler_profiles.json`. The old-gcc release assets were SHA-256
verified before extraction. No sudo or system package installation was used.

Candidate order is GCC 2.95.2-PSX + `aspsx 2.86`, then GCC 2.8.1-PSX,
GCC 2.8.0/SN32, and GCC 2.7.2-PSX + `aspsx 2.56`. The old-gcc repository's
version-specific Dockerfiles/patches and the PSXDecomp 0.7.2 PsyQ profile are
the evidence sources. A candidate becomes a compiler pin only after raw and
canonical verification. No compiler or SDK binaries are committed here.

Splat is a reusable splitter/configuration model, not a replacement for the
existing exports. Its PS1 configuration should be kept per module, with the
main PS-X EXE and each overlay as separate inputs. The PS1 `splat64[mips]`
tool is not installed in the audited environment (`splat` is a
different program). A reproducible setup, not run during this audit, is:

```text
python3 -m venv /opt/mm8-toolchains/splat-venv
/opt/mm8-toolchains/splat-venv/bin/python -m pip install 'splat64[mips]==0.50.0'
/opt/mm8-toolchains/splat-venv/bin/python -m pip freeze > /opt/mm8-toolchains/splat-venv/requirements.lock
```

Maspsx is the historical
assembler compatibility layer; it belongs between old GCC assembly and the
PS1-compatible object/link experiment, while the modern GCC lane remains
unchanged.

## Raw and canonical matching

`tools/psx_raw.py` reads a metadata-only raw manifest and compares candidate
ELF `.text` bytes to the original module at the requested virtual address.
MIPS `REL`/`RELA` records are listed, unresolved symbols are counted, and only
the relocated fields are masked. The result distinguishes `exact`,
`exact_with_relocations`, `exact_with_resolved_relocations`,
`exact_with_unresolved_relocations`, `nonmatching`, and `blocked`. Canonical comparison
continues to be the existing `tools/reconstruct_pipeline.py` matcher.

For an explicit symbol-aware experiment, pass `--resolve-symbols` to
`tools/psx_raw.py`, `tools/reconstruct_pipeline.py`, or
`tools/run_historical_queue.py`. The resolver uses an optional `symbols` map
in the raw manifest and address-suffixed symbols, then compares resolved
absolute relocation words fully. Unsupported or unresolved relocation forms
remain visible and conservative; this mode never relaxes non-relocation byte
matching.

The raw manifest example is in `config/psx_raw_manifest.example.json`. A local
manifest may point to the original files outside the repository. It must not
be copied into a distributable artifact.

## Matrix, progress, and fallback

`tools/compiler_matrix.py` combines the 10 existing pilot functions with 20
high-complexity, module-diverse representatives. The original Ghidra C
exports remain read-only evidence and are not valid historical-C inputs: they
contain unresolved typedefs, globals, and C99-style declarations. The bounded
matrix therefore generates traceable compile-only stubs under
`reconstruction/matrix_sources/` for those additional rows. The manifest marks
them as `matrix-compile-stub`; they are never promoted to reconstructed C and
do not replace the original exports.

`tools/run_historical_matrix.py` runs all installed old-GCC profiles against
the complete 30-row bounded matrix and refreshes the consolidated result
ledger. A passing compile gate validates the local compiler/maspsx execution
lane only; it does not establish semantic equivalence or identify the game's
original compiler.

`tools/reconstruction_ledger.py` creates function, wave, blocker, bank, and
retry fields under `analysis/reconstruction_pipeline/ledger/`. The top100 wave
is authorized by the modern integration gate, while historical compiler
verification remains a separate requirement for final status. Assembly fallback
records live in `reference/assembly_fallbacks.csv` and
`reconstruction/assembly/README.md`; a byte-verified assembly fallback never
counts as reconstructed C.

`tools/mismatch_correction.py` turns each failed compile, canonical mismatch,
or blocked raw comparison into a retry/action row without rewriting candidate
C automatically. `tools/overlay_link_plan.py` creates an independent
relocatable link plan for one overlay and preserves its module/base identity;
it does not combine the 15 overlays or resolve unresolved references silently.

The gate command is:

```text
python3 tools/integration_gate.py --main <external SLUS_004.53> --overlay-dir <external OVL>
```

It reruns the existing 10-function pilot and nine family comparisons, checks
the 15-module overlay identity policy, runs the raw lane when local inputs are
available, and reports historical-toolchain blockers. It refuses to authorize
the full 100-function campaign while any required regression or blocker is
open.

## Claude-to-Codex adaptation

The useful PSXDecomp procedures are now explicit in this repository's
`AGENTS.md` and independent Python scripts. No Claude runtime, subscription,
agent hook, or plugin service is required. The scripts are stdlib-only and
can be run by Codex, CI, or a human shell.
