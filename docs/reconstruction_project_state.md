# Reconstruction project state

Date: 2026-12-15

Bulk candidate generation is suspended. Active development uses hand-authored
assembly-guided C under `reconstruction/manual_candidates/` and independent
batch manifests.

## Current batches

- Batch 001 regression: 17 sources compile; 11 are canonical/raw exact. The
  six remaining mismatches are documented and deferred as register-allocation,
  scheduling, global-address, or historical-ABI cases.
- Batch 002: 25 sources compile; 10 are canonical/raw exact. The three
  previously raw-exact/canonical-mismatched F0367 members now canonicalize
  correctly after branch-alias and label normalization; raw comparison remains
  unchanged. The other 15 raw mismatches remain queued with per-family
  correction notes.
- Modern throughput is recorded in the batch metrics: batch 001 regression
  verifies 17 rows at 22.35 rows/s with cached compile reuse, and batch 002
  verifies 25 rows at 15.18 rows/s with cached compile reuse. Per-row compile
  and object timings remain in the status reports, so cold-build and cached
  verification throughput stay distinguishable.
- Batch 002 historical work is isolated in
  `analysis/reconstruction_pipeline/historical_verification_queue_batch_002.csv`.
  It contains only the 25 new sources.
- Completed batch-002 results are imported in
  `historical_verification_queue_batch_002_completed.csv` and
  `historical_runs/manual_batch_002/`. All four profiles compiled 25/25 with
  zero failures; six functions are historically verified. Raw auditing found
  all 24 verified profile/function objects exact. The 24.448068-second run is
  the historical verification baseline: 1.022576 functions/second across the
  four-profile queue.
- The signed-byte correction to `overlay:STAGE05:801e7a4c` is isolated in
  `historical_verification_queue_batch_002_correction_001.csv`; it contains
  only that modified source.
- Batch 003 is the next 25-function manual batch, selected from simple leaves,
  shared F0536/F0335/F0001 families, motion fields, and small global-state
  helpers. All 25 compile; 11 are canonical/raw exact and 14 are deferred with
  assembly/type/register/scheduling notes in
  `manual_batch_003_mismatch_investigation.md`.
- Batches 004–007 add 100 manually authored family/engine sources. All 100
  compile independently; batch 004 has 3 canonical/raw exact matches and
  batches 005–007 are deferred pending better shared-structure and compiler
  scheduling models. The consolidated queue is
  `historical_verification_queue_batches_004_007.csv`, while each batch keeps
  its own queue and reports.
- Bulk reconstruction remains suspended pending repeatable subsystem-level
  improvement. Small shared-structure batches are now permitted when they are
  independently compiled, source-provenanced, and historically queued only by
  new or modified source. The current subsystem batch and its findings are
  recorded below and centralized in `docs/engine_compiler_knowledge_base.md`.

## Historical runner state

- The completed 400-function profile reports are preserved as the
  `historical_historical_*_status.csv` files. They are not an incremental
  result and are not overwritten by later queue runs.
- `tools/run_historical_queue.py` requires an explicit queue and stores each
  invocation under `analysis/reconstruction_pipeline/historical_runs/<queue>`
  (or the supplied `--results-dir`). Profile reports, raw details, summaries,
  run plans, runtime preflight, and throughput metrics are isolated there.
- Compilation is bounded by `--workers`; `--reuse` prevents recompilation only
  when source and compiler/toolchain fingerprints match. Local host preflight
  may still block the old compiler binaries; that is recorded separately from
  external historical verification.

The batch-002 audit records seven modern raw-exact functions that are not
canonical historical matches, not four: three F0367 functions are in the
historical six, while three F0380 functions are historically exact despite
modern raw mismatches. This distinction is retained as compiler allocation and
scheduling evidence.

## Status meanings

Canonical status describes normalized instruction text. Raw status compares
object words against the external target while reporting relocations. Neither
status is historical compiler evidence. `historically-verified-candidate` is
reserved for a fresh historical-profile match from the appropriate incremental
queue.

The completed external 400-function historical queue remains preserved. The
four profiles completed 400/400 compile-ready with zero profile failures;
historical match counts remain profile-specific evidence. The local WSL host
may still block old compiler binaries with SIGSYS, so a local preflight block
is not substituted for the completed external result.

The exact incremental WSL command for batch 002 is:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_batch_002.csv --source-root reconstruction/manual_candidates/manual_batch_002 --results-dir analysis/reconstruction_pipeline/historical_runs/manual_batch_002 --workers 4 --reuse
```

The next new 25-function queue is batch 003:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_batch_003.csv --source-root reconstruction/manual_candidates/manual_batch_003 --results-dir analysis/reconstruction_pipeline/historical_runs/manual_batch_003 --workers 4 --reuse
```

The signed-byte correction is intentionally isolated:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_batch_002_correction_001.csv --source-root reconstruction/manual_candidates/manual_batch_002 --results-dir analysis/reconstruction_pipeline/historical_runs/manual_batch_002_correction_001 --workers 4 --reuse
```

The consolidated external verification command for batches 004–007 is:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_batches_004_007.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/batches_004_007 --workers 4 --reuse
```

The current correction-only queue contains 20 modified sources and is isolated
from the completed 400-function result namespace:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_correction_004_007.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/correction_004_007 --workers 4 --reuse
```

The 004–007 historical verification baseline is 81.409669 seconds for 100
functions across four profiles, or 1.228355 functions/second. The modern
20-function correction compile took 2.673826 seconds with four workers; all
20 compiled, but none matched and all are deferred.

The correction queue import is now classified correctly: zero profile
failures, eight source-compile failures (two common F0537 sources repeated
under four profiles), zero object failures, and 18/20 compile-ready rows per
profile. The source failures were caused by declarations after statements in
the historical C89 front ends; the declarations have been moved and the two
sources compile in the modern lane.

New batch creation remains suspended. The small compiler-calibration queue is:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_compiler_experiments_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/compiler_experiments_001 --workers 4 --reuse --resolve-symbols
```

It contains two preserved historical calibration functions and three controlled
ABI/family/scheduling experiments. Its results must remain separate from the
completed batch and correction namespaces.

The paired modern experiment manifest is
`manual_compiler_experiments_001_manifest.csv`; it compiled 5/5 in 0.809159 s,
matched 0/5, and is recorded under
`corrections/manual_compiler_experiments_001/`. The machine-readable compiler
evidence summary is `compiler_fingerprint_summary.json`.

The completed historical experiment imported with 20/20 successful profile
compilations, two historically verified functions, and 6.89379 seconds total
runtime. Raw comparison with and without `--resolve-symbols` produced the same
6 exact/14 nonmatching decision split. The two matches are the resident
movement calibrator and overlay linked-object copy calibrator; GCC 2.95.2
differs through register allocation and scheduling.

The targeted deferred-function queue is:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_targeted_experiment_002.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/targeted_experiment_002 --workers 4 --reuse --resolve-symbols
```

It contains 25 existing deferred sources selected from shared object-layout
families and high-similarity leaves. The modern preparation compiled 25/25 in
3.020054 seconds at 8.277996 functions/second, with 0/25 exact. Bulk batch
creation remains suspended pending repeatable historical improvement.

The targeted experiment completed externally with 25/25 compile-ready sources
under each of four profiles, 100/100 successful compilation attempts, zero
profile/source/object failures, zero historical matches, and 23.880466 seconds
total runtime. Its measured four-profile verification throughput is
1.046881 functions/second. The isolated import and audit are
`historical_runs/targeted_experiment_002/historical_import.json` and
`historical_runs/targeted_experiment_002/historical_raw_audit.json`; the
completed 400-function reports were not modified.

The 100-row raw audit found 6 raw-exact/canonical-only rows, 56 genuine
instruction mismatches, and 38 genuine instruction mismatches containing
relocations. It found no modern-raw-exact/historical-nonmatch functions in
this targeted queue. This is comparison evidence only; no new source was
promoted.

## Configuration experiment hold

New reconstruction and correction batches remain suspended. The completed
configuration investigation varied optimization level, small-data threshold,
assembler release, maspsx division expansion, explicit ABI compatibility, and
historical compiler release. It records canonical and strict raw results plus
register, delay-slot, stack-frame, relocation, instruction-ratio, and timing
evidence. Results remain isolated and cannot overwrite any completed queue.
The runner's ranking counts only strict exact bytes or explicitly resolved
relocations; unresolved-relocation rows remain diagnostic and cannot qualify a
match. Each configuration report also separates resident and overlay result
counts.

The configuration run completed externally in 21.947127 seconds. Its 120
status rows are all present: 110 object-ready comparisons and 10 explicit
`-mabi=32` compile rejections. Because the returned runner did not emit raw
fields, raw comparisons were recomputed without altering the imported reports.
The audit found 57 strict raw-exact rows across the matrix. The authoritative
ranking is
`historical_runs/compiler_configuration_experiment_001/import_audit/configuration_recomputed_rankings.csv`.

GCC 2.7.2/aspsx 2.56/expand-div is the current validation hypothesis: 7/10
strict raw exact, 6/10 canonical exact, and 0.839590 mean sequence similarity,
versus 5/10, 5/10, and 0.750540 for the GCC 2.95.2 O2/G0 baseline. This is a
measured improvement, not compiler identification. The six raw-exact/
canonical-only rows from the previous queue are the F0310 `negu` alias cases;
the canonicalizer now represents them as `subu rd,zero,rs`.

The resulting 25-source validation manifest is
`analysis/reconstruction_pipeline/compiler_configuration_validation_001_manifest.csv`,
using only existing deferred sources. Its isolated three-configuration command
is:

```text
cd . && python3 tools/run_compiler_configuration_experiment.py --manifest analysis/reconstruction_pipeline/compiler_configuration_validation_001_manifest.csv --configs config/compiler_configuration_validation_001.json --source-root reconstruction/manual_candidates --output-dir analysis/reconstruction_pipeline/historical_runs/compiler_configuration_validation_001 --raw-manifest reconstruction/build/psx_raw_manifest.local.json --workers 4 --reuse --resolve-symbols
```

Set the four historical compiler environment variables in the external WSL
session as for the prior queue runs. The runner uses the pinned
`maspsx_path` from `config/compiler_profiles.json` and passes the selected
`--aspsx-version`/`--expand-div` arguments; `MM8_MASPSX` is metadata for the
historical lane, not an implicit override. The command represents 25
previously deferred functions × 3 configurations = 75 isolated validation
attempts. Promotion still requires exact raw agreement and the existing
historical-status rules; this does not resume bulk reconstruction.

The validation completed in 16.131887 seconds with 75/75 successful
compilations, zero failures, and 75/75 recomputed raw comparisons. GCC 2.7.2
produced 2 unique strict exact functions, but both were the already-known F0310
`negu` alias cases; it recovered zero new deferred functions. GCC 2.95.2 O1
also produced those same two cases, while baseline O2 produced none. The
preferred configuration therefore remains a similarity/register/scheduling
hypothesis rather than a promoted historical compiler configuration.

The reconstruction ledger records this decision in
`analysis/reconstruction_pipeline/ledger/compiler_configuration_validation_001.csv`.
The next controlled matrix is:

```text
cd . && python3 tools/run_compiler_configuration_experiment.py --manifest analysis/reconstruction_pipeline/compiler_calibration_001_manifest.csv --configs config/compiler_configuration_experiment_002.json --source-root reconstruction/manual_candidates --output-dir analysis/reconstruction_pipeline/historical_runs/compiler_configuration_experiment_002 --raw-manifest reconstruction/build/psx_raw_manifest.local.json --workers 4 --reuse --resolve-symbols
```

It tested compiler release, aspsx release, `expand-div`, and their interactions
on the ten calibration functions. The result authorizes small subsystem-level
reconstruction with shared evidence, but bulk candidate generation remains
suspended until subsystem findings demonstrate repeatable improvement.

## Compiler configuration experiment 002 and subsystem transition

The imported `compiler_configuration_experiment_002` completed with 10
functions × 8 configurations = 80 expected and present comparisons in
14.676551 seconds. All 80 rows compiled successfully and all 80 raw objects
were independently compared after symbol resolution. The authoritative audit
is `historical_runs/compiler_configuration_experiment_002/import_audit/`.

Every GCC 2.7.2 variant tied at 6 canonical and 7 strict raw exact rows with
0.839590 mean sequence similarity; every GCC 2.95.2 variant tied at 5
canonical/raw exact rows with 0.750540 similarity. ASPSX release and
`expand-div` had no effect in this matrix, including interaction controls.
GCC 2.7.2 is therefore the preferred provisional historical configuration,
especially for overlay code, while GCC 2.95.2 remains a release control. No
definitive compiler identification is claimed.

The first subsystem-level reconstruction batch is
`subsystem_object_movement_001_manifest.csv`. It uses one shared object/type
header and covers seven new assembly-guided C sources plus three preserved
exact regression anchors. All ten compiled independently; modern elapsed time
was 1.127115 seconds, or 8.872211 functions/second. The seven new sources are
compile-ready but currently nonmatching and are retained as genuine C rather
than replaced with assembly fallbacks. Their assembly/register/scheduling
findings are in `mismatch_corrections_subsystem_object_movement_001.csv`.

Only the seven new sources enter the incremental historical queue:
`historical_verification_queue_subsystem_object_movement_001.csv`. The exact
external command is:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_object_movement_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_object_movement_001 --workers 4 --reuse --resolve-symbols
```

## Subsystem historical compilation correction

The first subsystem queue was imported as a compilation-only failure: 28/28
attempts failed across seven sources and four profiles because historical
source staging copied the `.c` files but not the quoted shared header
`mm8_object_types.h`. No objects or genuine comparisons existed. The prior
report is preserved as evidence and is not reclassified as an instruction
mismatch.

The runner now stages recursive quoted includes into isolated per-profile and
per-function `/tmp` directories, fingerprints local headers for cache reuse,
and invokes `tools/check_historical_compatibility.py` before historical
compilation. Compile failures are reported as `compile-failed`, object-tool
failures as `object-failed`, and neither enters matching statistics.

The shared header now uses C89-compatible local integer aliases and portable
layout checks. It preserves the verified 0x34-byte object record and corrects
animation offsets (`+0x2e` frame, `+0x30` index, `+0x31/+0x32` timers). A
modern rerun compiled all ten batch entries, preserved the three exact anchors,
and left the seven new functions as genuine C nonmatches.

The corrected incremental queue is
`historical_verification_queue_subsystem_object_movement_001_correction_001.csv`.
It contains the same seven sources and no anchors.

The exact external command is:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_object_movement_001_correction_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_object_movement_001_correction_001 --workers 4 --reuse --resolve-symbols
```

## Subsystem 001 audit and batch 002

Correction 001 completed 28/28 historical compilations in 8.649369 seconds.
The two unique strict raw-byte matches are `MAIN:80104c34` and
`MAIN:80104c58`; both have zero relocations and remain exact with relocation
resolution disabled or enabled. Their responsibilities, shared fields, and
callers are documented in
`analysis/player_controller/subsystem_object_movement_001_audit.md`.

Subsystem object/movement 002 adds 15 new genuine C sources covering stage
initialization, animation state, pool A–E allocation/scans, owner cleanup, and
pool type queries. All 15 pass C89 compatibility checks and modern compilation;
modern elapsed time is 2.205709 seconds (6.800534 functions/second). The
historical import below records one raw-exact resolved-relocation anchor and
keeps the remaining sources as genuine C nonmatches.

The incremental queue is
`historical_verification_queue_subsystem_object_movement_002.csv`.

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_object_movement_002.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_object_movement_002 --workers 4 --reuse --resolve-symbols
```

## Subsystem 002 historical import and pool correction 001

The completed subsystem-002 historical run was independently audited at the
raw-word level: 15 functions across four profiles produced 60 compiled
objects, with zero source compile failures and zero object-tool failures. The
raw audit uses explicit address-suffixed symbol evidence and keeps unresolved
relocations visible. It found one exact raw result with a resolved relocation,
`MAIN:801058bc` under `gcc-2.7.2-psx-o2-g0`, four no-relocation instruction
mismatch rows, and 55 relocation-bearing mismatch rows. The cleanup helper is
therefore a historically verified raw anchor while remaining canonical-
nonmatching; no C match is inferred from the raw result.

The provisional profile ranking is GCC 2.7.2 first, with GCC 2.8.0, GCC 2.8.1,
and GCC 2.95.2 retained as controls. The pool A/B near-matches are explained
by unresolved local `R_MIPS_26` jump words, not by a structure mismatch. Target
assembly shows that pools C, D, and E return the first inactive record; pool D
also has a 0x50-byte stride. The five pool A-E sources were corrected from
that evidence. The independent modern correction report is
`analysis/reconstruction_pipeline/subsystem_object_movement_002_correction_001/`;
all 15 existing sources still compile and prior anchors were not changed.

Only the five corrected sources enter
`historical_verification_queue_subsystem_object_movement_002_correction_001.csv`.
The queue passed the C89 compatibility preflight and completed 20/20 object
comparisons: zero source compile failures, zero object-tool failures, and zero
profile-report failures. GCC 2.7.2 produced strict raw exact results with
resolved relocations for C, D, and E; A and B remain deferred because their
local R_MIPS_26 loop jumps are unresolved in isolated objects. The four other
profiles remain controls. The detailed word-level comparison is in
`analysis/reconstruction_pipeline/subsystem_object_movement_002_correction_001_audit.csv`.

The historical importer now reports canonical and raw historical profile sets
separately. This fixes the prior false nonmatch for `MAIN:801058bc`, whose
GCC 2.7.2 object was already raw-exact with one explicitly resolved call
relocation. Strict comparison requirements were unchanged: unresolved
relocations remain visible and are never promoted.

Exact external WSL verification command:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_object_movement_002_correction_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_object_movement_002_correction_001 --workers 4 --reuse --resolve-symbols
```

## Simple object follow-up queue

Ten previously unattempted, low-relocation MAIN functions were reconstructed
as readable C under
`reconstruction/manual_candidates/subsystem_simple_object_001/`. They cover
coordinate updates, straight-line initialization, effect and mode state
transitions, a short linked-node propagation, a phase coordinate, one bounded
indexed table write, and global coordinate deltas. The shared header records
the inferred field offsets and portable C89 layout checks; no packed pragma or
host-dependent integer type was introduced.

The independent modern report is
`analysis/reconstruction_pipeline/subsystem_simple_object_001/`. All ten
compiled successfully and remain canonical/raw nonmatches, so they are
retained as genuine C and are not promoted. The incremental historical queue
contains only these ten new sources:
`historical_verification_queue_subsystem_simple_object_001.csv`.

Its exact external command is:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_001 --workers 4 --reuse --resolve-symbols
```

## Full historical raw-match reconciliation

All retained historical status reports were re-audited with the corrected raw
aggregation pipeline. The audit deduplicated repeated references by function,
profile, and object artifact: 2,891 unique artifact references were found,
2,845 compiled objects were available, and 2,777 reached a non-blocked raw
comparison. There were 393 strict raw-exact artifacts and exactly 55 unique
verified functions. Only `exact`, `exact_with_relocations`, and
`exact_with_resolved_relocations` with zero unresolved relocations count;
unresolved relocation fields never count as verification.

The complete evidence is in
`analysis/reconstruction_pipeline/historical_all_objects_raw_audit.csv` and
`analysis/reconstruction_pipeline/historical_all_objects_raw_audit.json`.
The reconciled unique-function ledger is
`analysis/reconstruction_pipeline/ledger/historical_verified_functions.csv`.
The earlier ten-function queue remains immutable; subsequent subsystem work
is recorded in the incremental section below.

## Simple-object 001 audit and simple-object 002 follow-up

The simple-object 001 historical import was independently audited at the raw
word level: 40 profile rows, four exact rows belonging to one function,
22 genuine non-relocation mismatches, 12 relocation-bearing mismatches, and
two GCC 2.8.1 source compile failures. `MAIN:801174d4` is the newly documented
coordinate-advance helper; its exact evidence was merged into the existing
ledger row, so the consolidated baseline is still exactly 55 unique verified
functions.

The two GCC 2.8.1 failures are classified as source compile failures caused by
the historical staging of a nested quoted header, never as instruction
mismatches. The staging helper was corrected to keep all quoted includes inside
the isolated per-function directory. The three targeted source corrections
remain queued and deferred because the historical host runtime is unavailable;
their before/after instruction counts and similarity deltas are in
`analysis/reconstruction_pipeline/subsystem_simple_object_001_correction_001_audit.csv`.

Twenty previously unattempted simple game functions were reconstructed as
readable C under
`reconstruction/manual_candidates/subsystem_simple_object_002/`. The modern
report is in
`analysis/reconstruction_pipeline/subsystem_simple_object_002/`; all 20
compiled successfully and remain nonmatching. Their field, signedness,
register/scheduling, global-address, and relocation blockers are recorded in
`ledger/subsystem_simple_object_002.csv`. Difficult cases remain deferred;
verified matches and prior anchors were not changed.

The combined incremental historical queue is
`historical_verification_queue_subsystem_simple_object_001_correction_001_plus_subsystem_simple_object_002.csv`.
It contains exactly 23 sources: the three modified corrections and the 20 new
simple-object sources.

Exact external WSL verification command:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_001_correction_001_plus_subsystem_simple_object_002.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_001_correction_001_plus_subsystem_simple_object_002 --workers 4 --reuse --resolve-symbols
```

## Combined simple-object import and wrapper-family follow-up

The combined historical result was independently audited: 23 functions across
four profiles produced 92 available compiled objects. All 92 reached strict
raw comparison; there were zero compile, object-tool, or profile failures.
There were 28 genuine non-relocation mismatches, 62 relocation-bearing
mismatches, and two raw-exact results with resolved relocations. The verified
functions are `MAIN:800f7fc4` and `STAGE00:801de9e8`, each matching only under
GCC 2.7.2 with one resolved `R_MIPS_26` relocation. Their canonical status is
still nonmatching, which explains the per-profile versus aggregate reports.

The global historical audit now reports 3,023 unique status artifacts, 2,975
available objects, 2,907 non-blocked raw comparisons, 399 strict raw-exact
artifacts, and 57 unique verified functions. No unresolved relocation was
accepted. Repeated mismatch patterns and the explicit canonical/raw terminal
summary fields are documented in
`analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_001_correction_001_plus_subsystem_simple_object_002/combined_simple_object_audit.md`.

Twenty-five previously unattempted low-complexity overlay wrapper functions
were reconstructed as readable C under
`reconstruction/manual_candidates/subsystem_simple_object_003/`. All compile
in the modern harness, remain nonmatching there, and do not overlap the 57
verified ledger keys. The incremental queue is
`historical_verification_queue_subsystem_simple_object_003.csv`.

Exact external WSL verification command:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_003.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_003 --workers 4 --reuse --resolve-symbols
```

## Simple-object 003 audit and 004 incremental queue

Subsystem-simple-object-003 was independently audited from original target
bytes. The 100 returned objects comprise 25 functions across four profiles;
all 100 reached comparison, and 25 GCC 2.7.2 objects are strict raw-exact
after one fully resolved `R_MIPS_26` call relocation per function. Canonical
matches remain 0. Independent module/address identity, exact eight-instruction
boundaries, candidate `.text` size (32 bytes), target/candidate SHA-256 values,
object paths, and relocation checks all passed; unresolved relocations,
duplicate references, stale/circular comparisons, and boundary errors were 0.
The individual canonical `nonmatching` profile statuses therefore correctly
coexist with the aggregate raw matches: the canonical candidate retains
`jal 0x0<symbol>`, while the target has `jal 0x80105864`; the strict raw lane
resolves the address-suffixed `R_MIPS_26` before comparing bytes. The audit details are in
`historical_runs/subsystem_simple_object_003/subsystem_simple_object_003_audit.md`
and the adjacent CSV/JSON audit files.

The corrected global audit now reports exactly 82 unique verified functions,
up from the prior 57-function baseline: 3,123 unique status artifacts, 3,075
available objects, 3,007 raw-compared artifacts, 424 strict raw-exact
artifacts, and 0 accepted unresolved relocations. Profile artifacts are
deduplicated by `(module, address)` and are not counted as separate
functions. No unresolved relocation is accepted as verification.

After confirming all 25, a bounded 50-function related batch was prepared in
`reconstruction/manual_candidates/subsystem_simple_object_004/`: ten direct
cleanup wrappers and forty selector/table dispatchers. They are genuine
readable C with shared callback/table declarations, not assembly fallbacks.
The independent modern report is under
`analysis/reconstruction_pipeline/subsystem_simple_object_004/`; all 50
compile and remain nonmatching pending the historical lane. The per-batch
ledger is `ledger/subsystem_simple_object_004.csv`, and the queue contains
exactly the 50 new sources.

Exact external WSL verification command:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_004.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_004 --workers 4 --reuse --resolve-symbols
```

## Simple-object 004 audit and 005 incremental queue

Subsystem-simple-object-004 was independently audited from original target
bytes: 200/200 objects across four profiles, 49 strict raw-exact unique
functions, and zero identity/boundary, SHA-256, relocation, unresolved,
duplicate, or missing-queue failures. The audit uses each target's exact
assembly boundary and the candidate ELF `FUNC` symbol size, allowing only
alignment bytes outside the symbol. It explicitly resolves `R_MIPS_26`,
`R_MIPS_HI16`, and `R_MIPS_LO16`; unresolved fields never count.

The initial audit found and corrected checker assumptions about section padding
and HI/LO relocations. The one genuine nonmatch is
`overlay:STAGE0D:801f64d4`: its structure and scheduling match, but the source
calls `FUN_80105864` and the target calls `FUN_80104c34`, leaving one resolved
call-word difference. It remains documented as a narrow follow-up and does not
delay the next batch.

The global deduplicated ledger is now exactly 131 unique verified functions,
up from 82. The 100-function follow-up is a new family batch of exact-shape
selector/table dispatchers under
`reconstruction/manual_candidates/subsystem_simple_object_005/`. Its manifest,
modern report, per-batch ledger, and queue are isolated; all 100 compile as
readable C and remain historically pending.

Exact external WSL verification command:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_005.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_005 --workers 4 --reuse --resolve-symbols
```

## Development checkpoint after subsystem-simple-object-005

Subsystem-simple-object-005 was independently audited as 400 compiled objects
(100 functions across four profiles). All 100 reported raw matches were
confirmed with exact module/address identities, ELF `FUNC` boundaries,
independent SHA-256 comparisons, and fully resolved supported relocations.
There were 0 identity/boundary failures, 0 SHA-256 failures, 0 relocation
failures, 0 unresolved relocations, and 0 duplicate object references.

The consolidated ledger is now exactly 231 unique verified functions, up from
131; profile artifacts are not double-counted. No further reconstruction batch
was created. The complete checkpoint is
`docs/project_checkpoint_2026-12-16.md`.

The project directory was audited for private Git preparation. `.gitignore`
now excludes local compilers and SDKs, original game media, extracted assets,
credentials, Ghidra database projects, generated builds/objects/logs, local
databases, and machine-local manifests while retaining source, readable C,
research reports, ledgers, manifests, and verification evidence. The existing
`.git/` directory is empty rather than a valid repository. No initialization,
commit, push, remote creation, or deletion was performed.

Next steps are documented only: review the ignore boundary, obtain approval,
initialize and stage locally, inspect the staged paths, then create a private
remote and clone it on the laptop. External game inputs and local historical
toolchains remain machine-local on both systems.

## Final pre-commit audit

The initialized `main` worktree has 3,484 Git-eligible files after adding
`README.md`. Their logical size is 29,243,799 bytes; allocated disk usage is
36,331,520 bytes (approximately 34.65 MiB). There are no commits yet.

The eligible set contains no ELF/archive/image/audio/media signatures, no
large embedded hexadecimal or base64 payloads, and no detected credentials,
tokens, private-key markers, or password assignments. Bulk `exports/`, overlay
exports, Ghidra databases, local toolchains/SDKs, and build outputs are
confirmed ignored. `THIRD_PARTY.md` records MIT/GPL attribution and the
non-redistribution boundary for PsyQ, original executables, overlays, and
external tools.

Research reports retain 2,253 files with machine-local absolute paths and 25
files referencing external game/input terminology. These are metadata and
provenance references, not credentials or copied game bytes. They depend on
the original executable/overlay files, local compiler profiles, maspsx, and
historical tool installations being transferred or regenerated separately on
the laptop. The README documents this portability limitation.

Recommended reviewed initial-commit sequence, not executed:

```text
git add -A && git diff --cached --name-only && git diff --cached --stat
git commit -m "Checkpoint Mega Man 8 matching decompilation research"
```

Review the staged names and diff before running the commit command. Add a
private remote and synchronize the laptop only after that review and explicit
approval.
