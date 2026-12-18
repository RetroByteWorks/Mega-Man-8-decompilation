# Mega Man 8 USA PS1 matching decompilation

This repository is an unofficial, independent research reconstruction of the
USA PlayStation release of *Mega Man 8*. The goal is to recover readable C implementations whose
compiled MIPS instructions match the original functions under historically
calibrated compiler profiles.

The project currently has 500+ independently verified unique functions, as
recorded in [`historical_verified_functions.csv`](analysis/reconstruction_pipeline/ledger/historical_verified_functions.csv).
The count is deduplicated by `(module, virtual address)`; compiler-profile
objects and repeated reports do not receive duplicate credit. Canonical
instruction matches, modern compiler matches, strict raw-byte matches, and
historical profile matches are recorded as separate statuses.

## Unofficial project disclaimer

This is an unofficial, independent reverse-engineering project. It is not
affiliated with, endorsed by, or sponsored by Capcom. Mega Man, its characters,
trademarks, and original game content belong to their respective rights
holders.

Original game binaries, assets, and proprietary SDK files are not distributed
with this repository. Users must supply their own legally obtained game files.
This work is in progress and does not currently produce a complete matching
executable.

This is not yet a complete matching executable. The repository contains
readable candidate sources, analysis, manifests, compiler evidence, and
verification reports. It does not currently provide a fully linked, runnable
reconstruction of the game.

## Repository structure

- `src/`, `include/`: project source and compatibility headers.
- `reconstruction/`: candidate C, assembly-guided manual batches, manifests,
  historical queues, and local build areas.
- `analysis/`: research reports, compiler matrices, raw audits, ledgers, and
  historical verification evidence. Historical evidence is metadata-rich and
  may contain machine-local paths; it does not include original ROM bytes.
- `reference/`: function inventories, overlay identities, classifications, and
  other project metadata.
- `config/`: compiler profile and experiment configuration.
- `tools/`: probes, candidate compilation, canonical/raw comparison, ledger,
  compatibility, and queue tools.
- `docs/`: reconstruction rules, compiler knowledge, project state, and
  checkpoints.
- `THIRD_PARTY.md`: attribution and license notes for external tools and
  procedures.

Bulk Ghidra exports, Ghidra databases, compiler installations, build outputs,
original media, extracted assets, proprietary SDK files, and local credentials
are deliberately excluded by `.gitignore`. Existing local copies are preserved
on disk and must be transferred or regenerated separately when another machine
is configured.

The checked-in candidate C and research reports are analysis artifacts, not a
replacement for the original game files. Do not add ROMs, overlays, extracted
assets, screenshots, audio, SDK files, compiler binaries, Ghidra databases, or
generated build output to a commit. Review the complete boundary in
[`CONTRIBUTING.md`](CONTRIBUTING.md) before publishing changes.

## Development workflow

1. Keep the original executable and overlays outside version control and point
   local manifests at them.
2. Run the PSX probe and modern compiler matrix to establish module identities,
   function boundaries, compiler fingerprints, and relocation metadata.
3. Author small assembly-guided C batches under
   `reconstruction/manual_candidates/`, preserving verified anchors.
4. Compile with the modern MIPS compatibility harness and record canonical and
   raw results independently.
5. Run `tools/check_historical_compatibility.py` before any historical queue.
6. Run only an explicit incremental queue with
   `tools/run_historical_queue.py`; retain GCC 2.7.2, GCC 2.8 controls, and
   GCC 2.95.2 as separate historical profiles.
7. Independently audit returned objects against external target bytes, exact
   `(module, address)` identities, ELF function boundaries, SHA-256 values,
   and fully resolved relocations before updating the consolidated ledger.

The current development session is checkpointed after subsystem
`simple_object_005`; no subsequent reconstruction batch is prepared.

## Prerequisites and local game files

- Linux/WSL with Python 3 and the repository tools available.
- The modern `mipsel-linux-gnu-gcc` 12.4.0 compatibility harness.
- Local, lawfully obtained historical GCC 2.7.2, 2.8.0, 2.8.1, and 2.95.2
  installations plus the pinned local assembler compatibility tooling when
  historical verification is required. These are not bundled here.
- The original `SLUS_004.53`, overlay binaries, and any Ghidra projects as
  external read-only inputs. Their paths are machine-specific and their bytes
  must not be copied into the repository.

Keep the original inputs outside this checkout and point the read-only tools at
them explicitly. For example, from the repository root:

```sh
MM8_MAIN=/path/to/SLUS_004.53
MM8_OVERLAYS=/path/to/OVL

python3 tools/psx_probe.py --main "$MM8_MAIN" --overlay-dir "$MM8_OVERLAYS" \
  --entry-csv reference/overlay_entry_points.csv \
  --classification reference/function_classification.csv \
  --output analysis/reconstruction_pipeline/psx_probe.json
python3 tools/integration_gate.py --main "$MM8_MAIN" --overlay-dir "$MM8_OVERLAYS"
```

Use a local ignored manifest under `reconstruction/build/` when a workflow
needs persistent paths. Do not commit that manifest or replace the placeholders
in the example configuration with a personal path.

The normal modern setup is documented in `AGENTS.md`. Historical queues must
use an isolated, queue-specific results directory and bounded workers.

## Verification and compiler policy

GCC 2.7.2 is the provisional preferred historical profile because it has been
strongest on calibrated samples. That is not definitive compiler
identification; the other historical profiles remain required controls.
Raw equality is strict after only explicitly evidenced relocation resolution.
Unresolved relocations never count. A canonical match is not a raw match, and
a raw match is not by itself proof that the source is a complete semantic
reconstruction.

Overlay identities always include the module because all overlays share the
same virtual load region at different times. Original bytes remain external;
the repository records hashes, addresses, metadata, and comparison results.

## Licensing and attribution

See `THIRD_PARTY.md` for PSXDecomp, splat, maspsx, spimdisasm, old-GCC, and
PsyQ-related attribution and license boundaries. Proprietary Sony PsyQ SDK
files, original executables, overlays, and extracted copyrighted assets are not
redistributed by this project.

The recommended contribution policy is MIT for original code and tooling, and
CC BY 4.0 for original documentation and research prose. This is a
recommendation for contributors' original work, not a license for Capcom
material, third-party tools, or reverse-engineered game content. Contributors
retain copyright in their own work and should identify any different license or
third-party material in the pull request. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Current limitations

- No complete matching executable is produced yet.
- Historical compiler identification remains provisional.
- Many readable C candidates still differ in register allocation, scheduling,
  structure layout, global addressing, or relocation materialization.
- External game inputs and local toolchains must be installed separately on
  each computer.
- Historical reports retain some generic host-tool and temporary-directory
  provenance; executable paths are not used as compiler identity and hashes
  remain the authoritative tool fingerprints.
