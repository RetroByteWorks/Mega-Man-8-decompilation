# Mega Man 8 reconstruction rules

This project uses a Codex-operated workflow. Do not require Claude Code,
Claude subscriptions, plugin hooks, or Claude-specific runtime services.

## Scope and safety

- Preserve the existing `mipsel-linux-gnu-gcc 12.4.0` compatibility harness,
  canonical instruction matcher, function inventories, candidate sources,
  overlay exports, and research outputs.
- Original `SLUS_004.53`, overlay BIN files, PsyQ SDK files, and Ghidra
  projects remain external read-only inputs. Never copy or distribute their
  bytes in this repository.
- Compiler evidence and SDK/library identification are separate facts. A PsyQ
  string or SDK signature does not prove the compiler version.
- Every overlay identity includes `(module, virtual address)`. All 15 overlays
  load into the shared `0x801d8000` region at different times and must not be
  merged into one address namespace.
- Do not start the top-100 campaign until the modern reconstruction gate in
  `tools/integration_gate.py` passes. Historical compiler verification is a
  separate final-status requirement; a blocked historical lane must never be
  treated as evidence that a modern match is definitive.

## Normal verification

```text
python3 tools/psx_probe.py --main <external SLUS_004.53> --overlay-dir <external OVL> \
  --entry-csv reference/overlay_entry_points.csv \
  --classification reference/function_classification.csv \
  --output analysis/reconstruction_pipeline/psx_probe.json
python3 tools/compiler_matrix.py
python3 tools/reconstruction_ledger.py init
python3 tools/integration_gate.py --main <external SLUS_004.53> --overlay-dir <external OVL>
```

The gate reruns the 10-function pilot and its 9 family comparisons. It reports
modern campaign authorization and historical verification authorization
separately. The raw lane uses `tools/psx_raw.py` and masks only explicitly
reported MIPS relocation fields. Unresolved relocations stay visible.

## Historical lane

Use only locally obtained, lawfully redistributable build inputs. The pinned
candidate metadata is in `config/compiler_profiles.json`; set the profile's
environment variable to a local old-GCC installation and keep `maspsx` in a
local tool cache. Do not add old compilers, assembler binaries, PsyQ SDKs, or
game data to this tree.

## Reconstruction procedure

Keep C reconstruction status distinct from assembly fallback status. An
assembly fallback can be byte-verified, but it is never counted as
reconstructed C. Modern GCC matches are queued for historical verification and
are not definitive until a historical profile verifies them. Record retries,
blockers, bank/module, compiler profile, and raw/canonical results in
`analysis/reconstruction_pipeline/ledger/`.

## Assembly-guided development workflow

- Bulk candidate generation is suspended. New work must be hand-authored from
  the target assembly and stored under `reconstruction/manual_candidates/` with
  an `Assembly-guided manual reconstruction` provenance marker.
- Work in small independent batches. Each batch gets its own manifest, modern
  compile/canonical report, raw-byte report, and mismatch-correction CSV.
  Preserve exact matches and do not rewrite completed campaign reports.
- Investigate mismatches using the original assembly, C types and evaluation
  order, compiler assembly, register allocation, delay-slot scheduling, and
  raw mismatch words. A canonical match, raw-byte match, and historical
  profile match are separate statuses; none may be inferred from another.
- Prefer simple functions in shared families so corrected types, field
  layouts, and scheduling patterns can be reused. Defer a mismatch after
  reasonable source-level attempts when it is compiler/register/scheduler
  specific, record the blocker, and continue with another function.
- Historical verification queues are incremental. Add only new or modified
  sources to a batch queue and pass its source root to
  `tools/run_historical_queue.py`; never rerun the 400-function queue merely
  because a small source batch changed. The runner requires an explicit
  `--queue`, writes results below a queue-specific `--results-dir`, and never
  overwrites the completed 400-function reports. Use `--workers N` only with
  isolated function work directories, and use `--reuse` to reuse a result only
  when source, compiler, assembler, flags, profile, and maspsx fingerprints
  match. Every modern or historical run records elapsed time and function
  throughput in its metrics JSON.
- When a completed external queue is returned, import its profile reports into
  a separate completed-queue view and audit the produced objects with the raw
  manifest before promoting any source. If a correction changes one source,
  create a queue containing only that source; do not rerun the parent batch.
- For multiple new 25-function batches, keep per-batch manifests and reports,
  then create a consolidated historical queue containing only those new source
  paths. Do not merge the per-batch result namespaces or rewrite earlier
  completed queues.

## Current accuracy hold

- Bulk/new-function batches remain suspended after batches 004–007 while the
  subsystem evidence is accumulated. Do not create batch 008 or later as a
  bulk campaign during this hold. Small subsystem batches are allowed when
  they use shared evidence, have an independent modern report, and queue only
  new or modified sources for historical verification.
- The 400-row audit found 6 exact canonical/raw rows, 18 raw-exact
  canonical-only rows, 151 genuine non-relocation mismatches, and 225 genuine
  relocation-bearing mismatches. No trailing-NOP-only boundary cases were
  found. Reuse the findings in
  `docs/engine_compiler_knowledge_base.md` before changing shared structures,
  ABI assumptions, or compiler-sensitive source forms.
- The current correction queue is
  `analysis/reconstruction_pipeline/historical_verification_queue_correction_004_007.csv`.
  Its exact external command is documented in the project-state file. Do not
  substitute the completed 400-function queue when verifying it.
- Historical result classification must distinguish a missing/broken profile
  report from source compile failures and object-tool failures. A profile with
  complete rows but repeated C parse errors has zero profile failures even if
  its compile-ready count is below the queue size.
- Before resuming bulk reconstruction, use the calibrated historical samples
  and subsystem evidence in `docs/engine_compiler_knowledge_base.md`. New
  experiments should be small, source-provenanced, and independently queued;
  unresolved relocation fields may be resolved only with explicit symbol
  evidence and never by weakening raw-byte comparison.
- The current targeted experiment queue is
  `analysis/reconstruction_pipeline/historical_verification_queue_targeted_experiment_002.csv`.
  It contains 25 existing deferred sources, not a new reconstruction batch.
  Its results must be isolated from completed batch/correction reports and
  imported with the corrected source/object/profile failure classification.
- The ten-function compiler configuration isolation is complete in
  `historical_runs/compiler_configuration_experiment_002/`. It found 80/80
  compile-ready/raw-compared rows: all GCC 2.7.2 variants tied at 7/10 strict
  raw exact and all GCC 2.95.2 variants tied at 5/10. ASPSX release and
  `expand-div` were invariant on this sample. GCC 2.7.2 is a provisional
  preferred historical profile, not definitive compiler identification.
  Retain GCC 2.95.2 and both GCC 2.8 controls for every historical queue.
- The accuracy hold now permits subsystem-level batches, but bulk candidate
  generation remains suspended. The active pattern is one shared type/header
  model, small bounded assembly-guided source families, preserved exact anchors,
  an independent modern report, and an incremental historical queue containing
  only new or modified sources. Record source-model assumptions, register
  allocation, scheduling, delay slots, relocations, and deferred blockers.
- The active subsystem batch is
  `subsystem_object_movement_001_manifest.csv`; its seven new sources use
  `mm8_object_types.h` and three preserved exact anchors provide regression
  coverage. Its seven nonmatches are not assembly fallbacks: retain their
  genuine C and defer exact correction where the evidence currently points to
  compiler/backend scheduling or unresolved global-table representation.
- The corresponding historical queue is
  `historical_verification_queue_subsystem_object_movement_001.csv`. Run it
  only with an explicit queue-specific results directory and bounded workers:
  `python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_object_movement_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_object_movement_001 --workers 4 --reuse --resolve-symbols`.
  Never substitute the completed 400-function queue.
- Correction 001 historically verified `MAIN:80104c34` and `MAIN:80104c58`
  through strict raw-byte comparison. Both have zero relocations and exact
  results with relocation resolution disabled and enabled. Preserve these
  helpers and their caller/field evidence as calibration anchors.
- The active subsystem batch 002 is
  `subsystem_object_movement_002_manifest.csv`; it contains 15 new sources for
  object initialization, pool allocation/scanning, animation state, cleanup,
  and type queries. Its queue is
  `historical_verification_queue_subsystem_object_movement_002.csv` and its
  exact command is
  `python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_object_movement_002.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_object_movement_002 --workers 4 --reuse --resolve-symbols`.
  Run the C89 compatibility preflight first; queue only these new sources and
  preserve all previous exact functions.
- Historical queues must pass `tools/check_historical_compatibility.py` before
  invoking old compilers. Shared headers must be self-contained through quoted
  local includes, use C89 syntax and repository-local integer aliases rather
  than `<stdint.h>`, avoid packed pragmas and host-dependent types, and carry
  portable compile-time checks for the verified PSX record size/alignment.
  Historical staging recursively copies quoted includes into an isolated
  per-profile/per-function `/tmp` directory. Local-header SHA-256 values are
  part of the compile fingerprint; changing a shared header must invalidate
  `--reuse`.
- A historical source compilation failure is `compile-failed`, an assembler or
  object-tool failure is `object-failed`, and only an object that reaches raw
  comparison may be `nonmatching`. Never classify missing includes or C parse
  errors as genuine instruction mismatches. The corrected subsystem queue is
  `historical_verification_queue_subsystem_object_movement_001_correction_001.csv`.
  Its exact command is
  `python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_object_movement_001_correction_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_object_movement_001_correction_001 --workers 4 --reuse --resolve-symbols`.
- The completed configuration experiment showed a measurable but provisional
  improvement for GCC 2.7.2 with aspsx 2.56 and `--expand-div`. A targeted
  25-source validation is permitted through
  `compiler_configuration_validation_001_manifest.csv` and its isolated
  three-configuration matrix; this is configuration validation, not a new
  reconstruction batch. Preserve the baseline/O1 controls and keep its
  reports separate.
- The canonicalizer normalizes the R3000 `negu rd,rs` alias to
  `subu rd,zero,rs`. This affects canonical representation only; raw bytes
  remain strict and existing reports are not rewritten.
- The 25-function configuration validation produced zero newly recovered
  deferred functions. Do not promote GCC 2.7.2/aspsx 2.56/`expand-div` as the
  definitive historical configuration. The completed isolation matrix in
  `config/compiler_configuration_experiment_002.json` found the GCC-release
  effect but no ASPSX or expansion effect on its ten calibration functions;
  use the subsystem queue and its four historical controls before any larger
  reconstruction campaign.
