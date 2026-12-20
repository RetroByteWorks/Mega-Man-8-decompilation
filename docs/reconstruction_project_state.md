# Reconstruction project state

Date: 2026-12-17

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

## Current 544-function state — 2026-12-18

`compiler_codegen_pattern_batch_002` was independently audited across all 16
historical objects. Two new identities were promoted after strict module/
address, ELF-boundary, SHA-256, resolved-relocation, provenance, and ledger
uniqueness checks:
`overlay:STAGE08:801dff20` and `overlay:STAGE0D:801eeb40`. The ledger now has
544 unique identities with no duplicate keys. The two failed siblings remain
deferred because their call-delay scheduling and emitted boundary differ even
after parent-pointer reuse.

The uncapped diagnosis inventory contains 50 readable candidates: 16
prototype/ABI, 14 register-lifetime, 10 pointer/indexing, 4 branch/delay, 2
width, 3 other, and 1 dispatch. A four-source prototype follow-up is
compatibility-clean but failed the modern comparison for all four sources and
is not queued historically. No additional source correction currently has
enough independent evidence to justify a new historical queue; the next
intervention is source reconstruction backed by a new modern improvement, not
another compiler/profile variant.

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

## Development checkpoint after subsystem-simple-object-006

The repository remains at
\`/mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation\`; no stale absolute
project path was used. The consolidated historical ledger now contains
exactly 253 unique verified \`(module,address)\` identities: the previous 231
plus 22 independently audited subsystem-simple-object-006 matches. The ledger
has no duplicate module/address identities. Subsystem-simple-object-006 added
100 new, previously unattempted high-confidence overlay routines from the
animation, object-management, and movement families; none overlapped the
verified ledger or existing candidate source identities.

All 100 sources are readable assembly-guided C translations with a shared
C89-compatible local type header. The independent modern report compiled
100/100 sources and 100/100 objects. Strict modern raw comparison reports
100 nonmatches, 1,234 mismatch words, 209 resolved relocation fields, and
0 unresolved relocations. No source is promoted or counted as verified.
The modern run took 10.630529 seconds at 9.406870 functions/second. The
correction report is
\`analysis/reconstruction_pipeline/subsystem_simple_object_006_mismatch_corrections.csv\`.

The historical compatibility preflight passed all 100 queued sources. Its
queue is
\`analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_006.csv\`;
the dry-run plan is isolated under
\`analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_006/\`.
The exact external WSL command is:

\`\`\`text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_006.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_006 --workers 4 --reuse --resolve-symbols
\`\`\`

The completed external queue was independently audited from all 400 objects.
All 22 promoted rows are exact under module/address identity, ELF `FUNC`
boundaries, independent target/candidate SHA-256 equality to the reports, and
fully resolved supported relocations. The other 378 objects remain
nonmatching; no unresolved relocation was accepted. The audit evidence is in
\`historical_runs/subsystem_simple_object_006/subsystem_simple_object_006_audit.md\`,
\`independent_sha_boundary_audit.csv\`, and the adjacent JSON. The global raw
audit and deduplicated ledger were reconciled afterward, yielding 253 unique
verified functions.

The 78 unique nonmatching candidates are classified in
\`historical_runs/subsystem_simple_object_006/classification/\`. The report
separates register allocation/scheduling, control flow, constant
materialization/call targets, structure/global layout, source type/ABI
signals, relocation-resolution limitations, and compiler-profile variation.
Its labels are evidence triage only; they do not promote a nonmatching
candidate. The eight-member F0187 threshold family is the high-confidence
correction, while the five-member F0018 family remains deferred as a strict
relocation-resolution case.

The first subsystem-simple-object-006 historical attempt produced 400
source-compile failures (100 candidates across four profiles) and zero object
attempts. The preserved compiler logs all report
`cpp: <temporary-input-dir>/...: Value too large for defined data type`. This
was a runner infrastructure failure, not a C or machine-code mismatch:
`tools/reconstruct_pipeline.py` passed the literal angle-bracket placeholder
as the staged input path. The active compiler profile configuration resolves
from project-relative `.toolchain/` paths under the relocated repository; the
assembler resolves to the configured `mipsel-linux-gnu-as`, and active queues
contain no reference to the old Desktop root. The audit is preserved in
`historical_runs/subsystem_simple_object_006/infrastructure_failure_audit.json`.

Historical input staging now uses the real WSL
`${MM8_HISTORICAL_STAGE_ROOT:-/tmp/mm8-historical-stage}` and quoted local
headers are recursively staged there. Historical compile fingerprints include
the staging schema/root so `--reuse` cannot recycle the invalid 400 failures.
`tools/historical_toolchain_preflight.py` runs one previously verified source
through every compiler, maspsx profile, and assembler before a queue processes
any candidate. The local managed environment's post-repair smoke reached the
compiler but was blocked by `SIGSYS` during real compilation; this is an
environment blocker distinct from the placeholder failure and is recorded in
`historical_toolchain_preflight_local.json`. The infrastructure repair changed
none of the original 100 subsystem-006 sources; the separate nine-source
follow-up correction queue is documented below.

Minimal external WSL smoke test, using verified `MAIN:800f7fc4`:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && python3 tools/historical_toolchain_preflight.py --profiles gcc-2.7.2-psx-o2-g0 --smoke-source reconstruction/manual_candidates/subsystem_simple_object_002/main__MAIN__800f7fc4.c --output analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_006/historical_toolchain_preflight_external.json
```

Only after that returns `"status": "ready"` should the four-profile queue
command above be rerun.

The next incremental queue is
\`historical_verification_queue_subsystem_simple_object_006_followup_001.csv\`.
It contains 8 modified F0187 corrections and 1 previously unattempted F0626
sibling. Historical compatibility passed 9/9; the independent modern report
compiled 9/9 and matched 0/9. The exact external WSL verification command is:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_006_followup_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_006_followup_001 --workers 4 --reuse --resolve-symbols
```

Do not substitute the completed 400-function queue, and do not promote any
follow-up source until its historical object reaches strict raw comparison
with all supported relocations resolved.

## Development checkpoint after subsystem-simple-object-006 follow-up 001

The relocated project remains at
`/mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation`. The 36 historical
objects from subsystem-simple-object-006-followup-001 were independently
audited. The sole raw match is `overlay:STAGE0B:801e4cc8` under
`gcc-2.7.2-psx-o2-g0`; its target and candidate boundaries are both 12
instructions (48 bytes), the independent SHA-256 values agree with the
reports, and both supported relocations resolve with zero unresolved fields.

The other eight F0187 identities remain deferred. They all compile and reach
raw comparison, but retain the shared threshold/register/control-flow issue;
their audit also reports 3 relocations with 2 resolved and no unresolved
fields. The three shorter candidate boundaries produced by other profiles for
the STAGE0B sibling are diagnostic nonmatches, not verification failures.
The complete scoped evidence is
`historical_runs/subsystem_simple_object_006_followup_001/subsystem_simple_object_006_followup_001_audit.md`.

The consolidated ledger now contains exactly 254 unique verified
`(module,address)` identities with no duplicates. The eight F0187 sources were
not promoted.

Subsystem-simple-object-007 is prepared as 100 previously unattempted,
high-confidence readable C candidates: 50 object-management handlers, 30
animation/state routines, and 20 movement helpers. The isolated modern run
compiled 100/100 sources and produced 100/100 objects with zero compile or
object-tool failures; all remain nonmatching and historically unverified.
The historical C89 compatibility preflight also passed 100/100 sources with
no findings. The manifest, modern report, compatibility report, and queue are
isolated under the `subsystem_simple_object_007` names. No new candidate was
added to the verified ledger.

Exact external WSL verification command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_007.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_007 --workers 4 --reuse --resolve-symbols
```

Run that command only after the external historical toolchain preflight is
ready. Do not substitute a completed queue or promote modern-only matches.

## Development checkpoint after subsystem-simple-object-007

Subsystem-simple-object-007 was independently audited across all 400
historical objects. Five raw matches were confirmed under GCC 2.7.2 with exact
module/address identity, ELF `FUNC` boundaries, independent SHA-256 equality,
and fully resolved supported relocations. The matches are
`overlay:STAGE04:801e420c`, `overlay:STAGE0D:801e2e68`,
`overlay:STAGE06:801dd5e0`, `overlay:STAGE0D:801e5288`, and
`overlay:STAGE05:801d94a4`. There were zero SHA failures, zero unresolved
relocations, zero duplicate references, and no missing queue keys. The
independent audit is
`historical_runs/subsystem_simple_object_007/subsystem_simple_object_007_audit.md`.

The consolidated ledger now contains exactly 259 unique verified
`(module,address)` identities with no duplicates. Only the five independently
audited raw matches were promoted; the remaining 95 subsystem-007 candidates
remain unverified.

The 003--007 comparison confirms a sharp decline from 100%, 98%, and 100% in
batches 003--005 to 22% in 006 and 5% in 007. The successful early batches are
dominated by compact wrapper/table families with low instruction counts,
simple control flow, few calls, and one or two relocations. The later batches
include more structure/global-table dependencies and relocation-bearing code;
their recurring differences are register allocation/scheduling, control-flow
shape, structure layout, and relocation materialization. These are retained as
deferred research evidence, not reclassified as matches.

Subsystem-simple-object-008 is deliberately bounded at 42 candidates rather
than padded to 100. They are the remaining high-confidence, low-complexity
functions most similar to the successful family shapes, excluding all existing
candidate and verified identities plus the deferred F0018/F0187 families.
The modern report compiled 42/42 sources and produced 42/42 objects with zero
compile or object-tool failures; all 42 remain modern nonmatches and
historically unverified. Historical C89 compatibility passed 42/42 sources
with no findings.

The selection report and ranking are
`analysis/reconstruction_pipeline/subsystem_simple_object_008_selection_report.md`
and
`analysis/reconstruction_pipeline/subsystem_simple_object_008_candidate_ranking.csv`.

Exact external WSL verification command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_008.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_008 --workers 4 --reuse --resolve-symbols
```

Run the external historical toolchain preflight first. Do not substitute a
completed queue or promote any modern-only result.

## Subsystem-simple-object-008 historical compile infrastructure audit

The completed subsystem-008 historical attempt produced compile failures in
all four profiles. Comparing its logs with the successful subsystem-007 logs
showed a source/header staging error, not a stale project-root path: the 008
header included subsystem-007's header and redeclared its C89 aliases. The
failure occurred before object generation and is classified as `compile-failed`
and `blocked`, never as a machine-code mismatch.

The repair makes 008 include the shared 006 engine header directly. Historical
compatibility remains clean for 42/42 sources, and modern compilation remains
clean for 42/42 sources and objects. Verified C implementations were not
modified, and the completed 008 failure report was preserved.

The path audit also removed the preflight's metadata-only hard-coded Desktop
path and changed the local raw-input manifest to use `$MM8_GAME_ROOT` for the
external executable and overlays. `tools/psx_raw.py` expands that variable and
resolves relative paths from the manifest location. Project, compiler,
assembler, maspsx, queue, staging, and header paths now derive from the active
installation root or explicit environment/input arguments. The full audit is
`analysis/reconstruction_pipeline/subsystem_simple_object_008_path_audit.md`.

The post-repair local historical smoke was correctly staged but was blocked by
the managed host's SIGSYS restriction on the old GCC runtime; this is separate
from the fixed header error. Re-run the isolated subsystem-008 queue externally
after the WSL preflight is ready; do not overwrite the preserved failed report.

## Subsystem-simple-object-008 historical audit and iterative matching pilot

The repaired subsystem-simple-object-008 queue completed with 168/168
historical objects compiled and assembled across four profiles. Independent
auditing confirmed exactly two strict raw matches:
`overlay:STAGE0D:801de654` and `overlay:STAGE03:801e2f14`, both under GCC
2.7.2. Both have exact 24-instruction ELF boundaries, independent SHA-256
agreement with the reports, three resolved relocations, zero unresolved
relocations, and zero raw mismatches. The audit found zero SHA failures,
duplicate references, or missing queue keys. Its evidence is
`historical_runs/subsystem_simple_object_008/subsystem_simple_object_008_audit.md`.

The consolidated ledger now contains exactly 261 unique verified
`(module,address)` identities with no duplicates. Only those two rows were
promoted; the other 40 identities remain unverified.

Large-scale candidate generation is suspended. The new iterative workflow is
documented in
`analysis/reconstruction_pipeline/subsystem_simple_object_008_iterative_matching_workflow.md`.
`tools/analyze_historical_mismatches.py` performs instruction-level token and
raw-word analysis, register/scheduling and signature checks, signedness/width,
constant/expression-order, offsets, and relocation categorization. Existing
nonmatches are ranked by GCC 2.7.2 raw distance before other profiles are used
as controls.

The controlled pilot contains 20 readable C variants in
`reconstruction/manual_candidates/subsystem_simple_object_008_pilot_001/`.
Variants are preserved beside their originals, contain no assembly
instructions, and apply evidence-backed table-index, unsigned-state,
constant-materialization, and early-return hypotheses. Family propagation is
recorded separately and every member remains independently verifiable. Modern
compilation produced 20/20 objects with zero failures; historical C89
compatibility, including duplicate-typedef detection, passed 20/20.

Exact external WSL verification command for the bounded pilot:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/path/to/external/Mega-Man-8-game-data' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_008_pilot_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_008_pilot_001 --workers 4 --reuse --resolve-symbols
```

Run the external historical toolchain preflight first. Do not rerun the
completed 168-object report into its results directory, and do not promote
pilot variants until independently audited strict raw comparison succeeds.

## Subsystem-simple-object-008 iterative pilot-001 audit and pilot-002 queue

Independent auditing of pilot 001 covered all 80 historical objects. It found
four strict raw matches, all under GCC 2.7.2:
`overlay:STAGE03:801e1e18`, `overlay:STAGE04:801df950`,
`overlay:STAGE04:801dfbf0`, and `overlay:STAGE0D:801dd558`. Each has an exact
22-instruction ELF boundary, 96-byte text section, four fully resolved
relocations, zero unresolved relocations, zero raw mismatches, and independent
SHA-256 validation. The audit evidence is in
`analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_008_pilot_001/subsystem_simple_object_008_pilot_001_audit.md`.

All 80 reused compilation artifacts were independently revalidated against the
current source, recursively included headers, compiler, assembler, maspsx,
flags, profile, logs, assembly, and object fingerprints. The result is 80/80
valid with no stale dependencies or missing artifacts; the machine-readable
report is `historical_runs/subsystem_simple_object_008_pilot_001/reused_artifact_audit.json`.
The four matches were reconciled into the ledger, which now contains 265
unique module/address identities.

The reusable correction is limited to direct indexing of `PTR_FUN_...` and
`PTR_LAB_...` dispatch tables. It replaces the typed Ghidra-shaped expression
`(*(code *)(&PTR_...)[index])()` with `PTR_...[index]()`, correcting the
compiler's index scale. Pilot-001 unsigned-state, constant-materialization,
and early-return variants did not match and remain deferred. Details are in
`analysis/reconstruction_pipeline/subsystem_simple_object_008_pilot_002_correction_patterns.md`.

Pilot 002 contains 18 new subsystem-007 siblings with one indirect table
dispatch and 1–3 GCC 2.7.2 differing words. Modern compilation and object
generation completed 18/18; historical C89 compatibility, including duplicate
typedef detection, passed 18/18. Its sources, manifest, and queue are isolated
under `subsystem_simple_object_008_pilot_002`; no pilot-002 result is promoted
until external historical verification and independent raw auditing succeed.

Exact external WSL verification command for pilot 002:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_008_pilot_002.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_008_pilot_002 --workers 4 --reuse --resolve-symbols
```

Retain all four historical profiles for comparison and do not rerun or
overwrite completed queue result directories.

## Subsystem-simple-object-008 iterative pilot-002 audit and pilot-003

Pilot 002 was independently audited as 72 historical objects across four
profiles. It produced 12 strict raw matches under GCC 2.7.2 and six genuine
nonmatches. All 72 had exact queue coverage; there were zero duplicate object
references, missing queue keys, SHA-256 failures, relocation failures, or
unresolved relocations. The detailed audit is
`analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_008_pilot_002/subsystem_simple_object_008_pilot_002_audit.md`.

The twelve exact identities were reconciled into the ledger. The ledger now
contains 277 unique module/address identities. The verified reusable pattern is
direct `PTR_FUN_...`/`PTR_LAB_...` indexing in readable C, replacing the typed
Ghidra function-pointer indexing that causes incorrect pointer-sized scaling.
It is recorded in
`analysis/reconstruction_pipeline/reusable_correction_patterns.md` and the
engine compiler knowledge base. The six residuals expose unsigned-constant,
unsigned-byte-wrap, and signed-halfword hypotheses; none is promoted without
strict independent verification.

The complete inventory search found 70 dispatch-table identities: 34
previously attempted and 36 previously unattempted, with 16 already verified
after pilot-002 reconciliation. Pilot 003 contains 52 new readable C variants:
46 proven direct-table-index candidates (36 unattempted and 10 prior near
matches) plus six isolated residual hypotheses. Modern compilation/object
generation passed 52/52, and historical C89 compatibility including duplicate
typedef detection passed 52/52. No pilot-003 result is historically verified
or promoted.

Exact external WSL verification command for pilot 003:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_008_pilot_003.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_008_pilot_003 --workers 4 --reuse --resolve-symbols
```

Keep pilot-003 results isolated and retain all four historical profiles for
comparison. Do not overwrite the completed pilot-002 result directory.

## Subsystem-simple-object-008 iterative pilot-003 audit and pilot-004

Pilot 003 was independently audited as 208 historical objects across four
profiles. It produced 39 strict raw matches and 13 fully compared nonmatches
under GCC 2.7.2. Matching rates were 34/36 (94.4%) for previously unattempted
dispatch siblings, 2/10 (20.0%) for previously attempted near matches, and
3/6 (50.0%) for residual hypotheses. There were zero duplicate references,
missing queue keys, SHA-256 failures, or unresolved relocations. The complete
audit is
`analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_008_pilot_003/subsystem_simple_object_008_pilot_003_audit.md`.

The 39 exact identities were reconciled into the ledger, which now contains
316 unique module/address identities. Pilot 003 independently extended the
verified direct table-indexing pattern by 36 members and verified two narrow
additional patterns: explicit unsigned byte-wrap `+0xf8u` arithmetic and
signed `short` global declaration for an `lh` load. The unsigned-small-constant
`ori` hypothesis remained unverified and was not promoted.

The remaining 13 nonmatches were classified by constant materialization,
global width/signedness, function-return signature, global address, local
state/register allocation, and control-flow/boundary differences. Seven
high-confidence readable C variants were prepared for pilot 004; the other
residuals remain deferred. Modern compilation/object generation passed 7/7,
and historical C89 compatibility including duplicate typedef detection passed
7/7.

Exact external WSL verification command for pilot 004:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_008_pilot_004.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_008_pilot_004 --workers 4 --reuse --resolve-symbols
```

Keep pilot-004 results isolated and retain all four historical profiles for
comparison. Do not overwrite the completed pilot-003 result directory.

## Complete resident/overlay function inventory classification

The full resident plus 15-overlay inventory was classified dynamically on
2026-12-16. The eligible reconstruction inventory contains 4,360 functions:
455 resident game functions, including the explicitly identified game `main`
at `0x800f7c6c`, and 3,905 overlay functions. The separate excluded-artifact
report contains 1,004 SDK, BIOS, synthetic-GTE, startup, runtime, RAM, and
malformed non-code entries.

The current categories are 1,144 EASY, 3,190 NEEDS_RESEARCH, and 26
UNVERIFIABLE. The existing 316 strict historical ledger identities reconcile
exactly by `(module,address)`, with zero duplicate identities; all remain EASY
verified anchors. The seven pilot-004 sources remain marked pending and are
excluded from new reconstruction selection.

Generated reports:

- `analysis/reconstruction_pipeline/function_inventory/function_inventory_master_classification.csv`
- `analysis/reconstruction_pipeline/function_inventory/function_inventory_excluded_artifacts.csv`
- `analysis/reconstruction_pipeline/function_inventory/function_inventory_category_summary.csv`
- `analysis/reconstruction_pipeline/function_inventory/function_inventory_module_statistics.csv`
- `analysis/reconstruction_pipeline/function_inventory/prioritized_easy_reconstruction_queue.csv`
- `analysis/reconstruction_pipeline/function_inventory/function_inventory_classification_summary.json`
- `docs/function_inventory_classification.md`

The classifier is `tools/classify_function_inventory.py`. It derives its
inputs from the current inventory, fingerprints, family evidence, ledger,
historical manifests/queues, unresolved-call evidence, and modern status
reports, so category movement follows new evidence without rewriting verified
implementations. EASY is a prioritization category; strict matching remains
limited to identities in the verified ledger.

The prioritized queue contains 100 previously unattempted, non-pending EASY
functions. Under the current accuracy hold, the recommended next work is a
bounded 20-function assembly-guided pilot selected from its first 20 rows,
with independent modern, C89, historical, boundary, relocation, and SHA-256
verification reports. Do not create a bulk 100-function source batch or
duplicate pilot-004.

## EASY reconstruction campaign pilot 001

The first 20 rows of the dynamic EASY queue were hand-authored into the
isolated source namespace
`reconstruction/manual_candidates/easy_campaign_pilot_001/`. The pilot covers
eight simple wrappers, four state-transition helpers, one resident initializer,
and five dispatch-table siblings. Its source, manifest, report, and queue are:

- `analysis/reconstruction_pipeline/easy_campaign_pilot_001_selection_report.md`
- `analysis/reconstruction_pipeline/easy_campaign_pilot_001_manifest.csv`
- `analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_pilot_001.csv`
- `analysis/reconstruction_pipeline/easy_campaign_pilot_001_compatibility.json`

The C89 compatibility preflight passed 20/20. Modern GCC 12.4.0 compiled and
assembled 20/20, but all 20 were canonical nonmatches, consistent with the
old-GCC prologue, tail-call, and dispatch scheduling differences already seen
in this inventory. No modern result was promoted, and no candidate was
classified as a strict match. The dynamic classifier was refreshed; the
inventory remains 1,144 EASY, 3,190 NEEDS_RESEARCH, and 26 UNVERIFIABLE, with
the 20 attempts excluded from future duplicate selection.

The external historical verification command is:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_pilot_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_pilot_001 --workers 4 --reuse --resolve-symbols
```

After the returned four-profile report is independently audited for exact
module/address identity, ELF boundaries, SHA-256 equality, and resolved
relocations, reconcile only strict raw matches into the ledger and refresh the
dynamic queue. Do not rerun pilot-004 or overwrite any completed queue.

## EASY reconstruction campaign batches 002–003

The 50-function EASY expansion was run as
`easy_campaign_batch_002`. Its four historical profiles produced 9 strict raw
matches under GCC 2.7.2 (9/50, 18%) and zero under the three comparison
profiles. Independent object auditing confirmed exact module/address identity,
ELF boundaries, independent SHA-256 equality, and fully resolved relocations
for all nine. The ledger now contains 340 unique verified identities. One
parent source had a generated-header normalization error
(`PTR_DAT_80137850` became `PTRDAT_80137850`); the one-source correction queue
compiled cleanly in all profiles but remained nonmatching, so it was not
promoted.

The next bounded 20-function queue,
`historical_verification_queue_easy_campaign_batch_003.csv`, exposed five
legacy-alias source compile failures in every profile (`bool`/`false`,
`ushort`, and `uint`). They were repaired only in the isolated correction
queue `historical_verification_queue_easy_campaign_batch_003_correction_001.csv`.
The correction passed C89 compatibility and modern compile/object checks for
5/5 sources, and all 20 historical profile objects compiled and assembled.
Independent strict auditing found zero raw matches, zero SHA-256 failures, and
eight unresolved relocations; no candidate was promoted. The batch-003
attempts and five corrections are therefore deferred rather than counted as
machine-code mismatches.

The refreshed dynamic inventory contains 4,360 eligible functions: 817 EASY,
3,499 NEEDS_RESEARCH, and 44 UNVERIFIABLE. The verified ledger has 340 unique
identities with no duplicates. The seven pending pilot-004 sources remain
preserved, and no completed queue was overwritten.

The exact external WSL command for the isolated corrected five-source queue is:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_batch_003_correction_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_batch_003_correction_001 --workers 4 --reuse --resolve-symbols
```

Because batch 003 produced no strict matches and batch 002’s rate was only
18%, the next action is another bounded assembly-guided EASY sample or a
targeted correction of a proven family, not a 50–100-function expansion.

Batch 004 used the next 20 identities from the dynamic EASY queue. Its parent
queue had six source-compile failures caused by missing legacy header aliases,
not C or machine-code mismatches. Independent auditing nevertheless confirmed
two strict raw matches in the GCC 2.7.2 profile:
`main:MAIN:80102518` and `main:MAIN:801029b0`. Both have exact module/address
identity, matching ELF boundaries, independent SHA-256 equality, zero
unresolved relocations, and fully resolved raw-byte equality. No other parent
identity was promoted.

The six failed sources were isolated in
`historical_verification_queue_easy_campaign_batch_004_correction_001.csv`.
Adding `uint`, `ushort`, and `bool`/`false` aliases made five compile; the
remaining `FUN_801e0fd8` old-style prototype conflict was corrected to the
assembly-supported `(int, char)` signature. The corrected queue then compiled
and assembled all 24 profile objects with zero compile/object failures, but
independently matched zero functions. Its six candidates remain deferred.

The consolidated ledger is now 342 unique verified identities with no
duplicates. The refreshed dynamic inventory is 4,360 eligible game functions:
799 EASY, 3,514 NEEDS_RESEARCH, and 47 UNVERIFIABLE. The prioritized EASY
queue has 100 unattempted rows; pilot-004 remains preserved. Since the best
new profile rate is only 10% and batch 003 recovered none, the next campaign
step remains bounded and evidence-led rather than a 50–100-function expansion.

Exact external WSL command for the most recent isolated correction queue:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_batch_004_correction_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_batch_004_correction_001 --workers 4 --reuse --resolve-symbols
```

## EASY reconstruction campaign batches 005–007

Batch 005 was a clean 20-function expansion: C89 and modern compilation
passed 20/20, and independent historical auditing confirmed 5/20 strict raw
matches under GCC 2.7.2, with zero matches in the comparison profiles. The
verified ledger increased from 342 to 347 unique identities. Four of the five
matches are the F0508/F0510 19-instruction sibling families, reinforcing that
family selection is evidence-backed.

Because the clean rate was 25%, batch 006 expanded to 50 sources after the
modern integration gate reported `PASS: modern campaign authorized`. C89,
modern compilation, and all 200 historical profile objects passed. Independent
auditing confirmed 11/50 strict raw matches under GCC 2.7.2 and zero in the
three comparison profiles, raising the ledger to 358 unique identities.

Batch 007 remained at 50 sources. All modern checks passed and 8/50 strict
historical matches were independently confirmed under GCC 2.7.2. One source
had an incompatible empty prototype for a `char *` function; it was isolated
in `historical_verification_queue_easy_campaign_batch_007_correction_001.csv`.
That correction compiled in all four profiles but matched zero, so the ledger
now contains 366 unique identities. No duplicate ledger identities exist.

The current refreshed inventory has 4,360 eligible game functions: 703 EASY,
3,541 NEEDS_RESEARCH, and 116 UNVERIFIABLE. The 100-row prioritized EASY
queue is replenished dynamically, and the seven pending pilot-004 sources are
preserved. The generator now automatically supplies C89 legacy aliases and
filters pointer-return self-prototypes, preventing the source-compile issues
seen in earlier batches.

Exact external WSL command for the latest isolated correction queue:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_batch_007_correction_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_batch_007_correction_001 --workers 4 --reuse --resolve-symbols
```

The next batch should continue from the refreshed 100-row EASY queue at the
current 50-source scale only while the strict best-profile rate remains near
the observed 16–25% range; any decline should return the campaign to bounded
20-function family pilots. All nonmatches and unresolved-relocation cases
remain deferred, not discarded or promoted.

Batch 008 then produced 2/50 strict raw matches (4%) under GCC 2.7.2 and zero
under comparison profiles. Both passed independent identity, ELF boundary,
SHA-256, and fully resolved relocation checks, bringing the ledger to 368.
The subsequent bounded batch 009 produced 0/20 matches; all 80 profile
objects compiled, but 64 rows remained relocation-limited. The ledger stayed
at 368 and the refreshed categories remain 655 EASY, 3,549 NEEDS_RESEARCH,
and 156 UNVERIFIABLE. These results are evidence for a research pause on the
current broad normalization pattern, not permission to weaken verification.

The next step is a small, assembly-guided family pass using the successful
F0508/F0510 and adjacent verified sibling evidence, with independent modern
and historical reports before any further 50-source expansion. Pilot-004
remains untouched and all prior verified sources remain preserved.

Exact external WSL command for the completed batch-009 queue, if a clean
reproduction is needed, is:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_batch_009.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_batch_009 --workers 4 --reuse --resolve-symbols
```

The next 20-function family pass was recorded as batch 010. It targeted
paired EASY families F0522, F0385, F0392, F0010, and F0110. Modern and C89
checks passed 20/20; all 80 historical profile objects compiled and assembled,
but independent strict auditing found 0/20 raw matches. SHA-256 failures were
zero, with 56 relocation-limited objects deferred. The ledger remains 368
unique identities with no duplicates.

The dynamic classification after batch 010 is 615 EASY, 3,561
NEEDS_RESEARCH, and 184 UNVERIFIABLE out of 4,360 eligible game functions.
The 100-row prioritized EASY queue is still replenished automatically, but the
current zero-match result is a genuine research blocker for the present
normalization pattern: further progress should use assembly-guided signature,
type, and relocation analysis before another large queue. No verified source
or pilot-004 candidate was modified.

Exact external WSL command for the completed batch-010 queue:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_batch_010.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_batch_010 --workers 4 --reuse --resolve-symbols
```

Assembly-guided F0522 follow-up research is recorded in
`analysis/reconstruction_pipeline/easy_campaign_batch_010_f0522_correction_analysis.md`.
The target evidence corrected the overlapping `_DAT_801d292a` declaration from
`u32` to signed `short`, recovering `lh` and signed `slt`; local-threshold and
typed-pointer readable-C variants were then tested independently. Corrections
002 and 003 compiled in all four historical profiles but produced zero strict
matches; correction 004 was modern-instruction-equivalent to the earlier
variant and was not rerun as a duplicate. No verified identity changed.

This closes the reasonable source-level attempts for F0522. Its residual
frame-size, register-allocation, and delay-slot differences are now
NEEDS_RESEARCH evidence, not candidates for another equivalent EASY batch.

## EASY campaign checkpoint: post-F0522 correction audit

The dynamic classifier was rerun after recording the F0522 correction
manifests. The eligible inventory remains 4,360 game functions: 615 EASY,
3,561 NEEDS_RESEARCH, and 184 UNVERIFIABLE. The prioritized EASY queue has
100 rows, and the seven pilot-004 sources remain preserved. The verified ledger
contains 368 unique identities with zero duplicate keys.

Corrections 002 and 003 each audited eight historical objects across the four
profiles. Both queues compiled and assembled every object, had zero SHA-256
failures and zero strict raw matches, and retained unresolved relocation
evidence; neither changed the ledger. Correction 004 is modern-instruction
equivalent to correction 001 and remains deferred as a duplicate experiment.
Correction 001 has a valid two-source queue and C89/modern report, but no
historical result directory existed. Its attempted local run stopped at the
historical host-runtime preflight, so it is not classified as a mismatch and
must be run in the external WSL toolchain before it can be audited.

The current F0522 evidence therefore supports moving the family to
NEEDS_RESEARCH and replenishing EASY from the dynamic queue only after a new
assembly-level hypothesis. No verified C source or pilot-004 candidate was
modified, and no new large-scale batch was generated during this checkpoint.

Exact external WSL command for the pending correction-001 queue:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_batch_010_correction_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_batch_010_correction_001 --workers 4 --reuse --resolve-symbols
```

## EASY campaign calibration 001

Because no unattempted EASY function currently carries an independently
verified correction pattern, the next tranche is deliberately limited to
three assembly-guided no-call functions: the byte-scan siblings
`overlay:STAGE02:801d8e40` and `overlay:STAGE04:801d8df0`, plus the bounded
search `overlay:STAGE05:801da380`. Their readable C sources are isolated under
`reconstruction/manual_candidates/easy_campaign_calibration_001/` and their
identities are absent from every prior queue and the verified ledger.

The C89 preflight passed 3/3. Modern GCC compiled and assembled 3/3, with
target instruction counts preserved (28, 28, and 27), but canonical matching
was 0/3. The local historical runner again stopped at its host-runtime
preflight, so these rows remain pending rather than being classified as
nonmatching. The dynamic inventory was refreshed afterward: 368 verified
identities, 615 EASY, 3,561 NEEDS_RESEARCH, 184 UNVERIFIABLE, and seven
pilot-004 sources preserved.

Manifest:
`analysis/reconstruction_pipeline/easy_campaign_calibration_001_manifest.csv`

Exact external WSL command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_calibration_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_calibration_001 --workers 3 --reuse --resolve-symbols
```

The external attempt reached the historical runner but recorded
`sandbox-runtime-blocked` for all four profiles: each 32-bit compiler was
terminated by the WSL seccomp policy on compat syscall 384 (`SIGSYS`). No
historical source, assembler, object, or raw-match result exists for this
queue, so no row is a mismatch or a verification failure.

## EASY calibration 001 correction experiments

Modern instruction inspection showed that the scan siblings' first
calibration sources initialize the record pointer from an independent absolute
symbol, while the target derives it from the scan base. Correction 001 makes
that relationship explicit for both siblings. It passes the C89 preflight and
modern compile/object checks (2/2), but modern canonical matching remains 0/2
with 26 generated instructions versus the 28-instruction targets. The parent
sources remain unchanged.

Correction 002 applies a separate, one-source hypothesis to
`overlay:STAGE05:801da380`: preserve an explicit 32-entry counter and
bottom-of-loop bound. It passes C89 and modern compile/object checks (1/1),
but modern canonical matching remains 0/1 with 26 generated instructions
versus the 27-instruction target. It is not a promoted match and has not been
merged into the parent queue.

The remaining historical work is isolated in the correction queues; the
latest queue should be run externally after the old-GCC runtime is available:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_calibration_001_correction_002.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_calibration_001_correction_002 --workers 1 --reuse --resolve-symbols
```

## EASY campaign calibration 002

While the historical runtime remains externally blocked, the next bounded
tranche uses four previously unattempted, no-call EASY functions: the paired
STAGE05 spatial predicates at `801e62f0` and `801e72fc`, the STAGE02 byte flag
query at `801e76f8`, and the STAGE0B byte-scan sibling at `801d8ec4`. Their
module/address identities are absent from all prior queues and the verified
ledger.

C89 compatibility passed 4/4 and modern compilation/object generation passed
4/4. Modern canonical matching was 0/4; generated instruction counts were
22/26, 22/26, 20/26, and 26/28 respectively. These are compile-time/backend
differences only and are not historical mismatch classifications. The
four-source queue is isolated at
`historical_verification_queue_easy_campaign_calibration_002.csv`.

Exact external WSL command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_calibration_002.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_calibration_002 --workers 4 --reuse --resolve-symbols
```

## EASY campaign calibration 003

The last two previously unattempted no-call EASY functions with direct
arithmetic evidence were isolated as calibration 003:
`overlay:STAGE00:801dc7e4` (movement-table helper) and
`overlay:STAGE01:801e6294` (signed-coordinate table lookup). C89 compatibility
and modern compile/object generation passed 2/2. Modern canonical matching was
0/2; the first candidate preserved the target's 26-instruction size and the
second generated 31 instructions versus the 28-instruction target. These
results do not establish historical mismatches.

The queue is separate from all earlier queues and contains no verified ledger
identity. No verified implementation or pilot-004 source was changed.

Exact external WSL command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_calibration_003.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_calibration_003 --workers 2 --reuse --resolve-symbols
```

## EASY family F0148 calibration 001

The next family-based tranche targets three previously unattempted F0148
siblings: `overlay:STAGE02:801d8aac`, `overlay:STAGE04:801d8a5c`, and
`overlay:STAGE0B:801d8b30`. Independent target inspection found identical
25-instruction guard flow, frame layout, field offsets, and scheduling; only
the overlay-local helper call target changes. Each source preserves that
helper identity and remains readable C.

C89 compatibility passed 3/3 and modern compile/object generation passed 3/3.
Modern canonical matching was 0/3 with 19 generated instructions versus the
25-instruction targets; modern GCC tail-call optimization is the observed
difference. This is not historical evidence, and no source was promoted or
discarded.

Exact external WSL command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_family_0148_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_family_0148_001 --workers 3 --reuse --resolve-symbols
```

## EASY family F0196 calibration 001

Six previously unattempted F0196 siblings were reconstructed from identical
target assembly: `STAGE02:801e2bf0`, `STAGE04:801e5ad4`, `STAGE06:801e2e98`,
`STAGE09:801d8fa8`, `STAGE0B:801df920`, and `STAGE0C:801df1ec`. All six have
the same 25-instruction boundary, 24-byte frame, helper calls, object-field
writes, constants, and delay-slot schedule.

C89 compatibility passed 6/6 and modern compilation/object generation passed
6/6. The initial readable-C form produced 26 instructions in every member
because modern GCC preserved a boolean local in an extra saved register. A
single early-return correction pilot fixed the frame to 24 bytes but produced
27 instructions; a second unsigned-flag variant produced the same result.
Neither correction was propagated, and no historical match is claimed.

The parent and two correction queues remain isolated. The next historical
command for the latest correction experiment is:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_family_0196_001_correction_002.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_family_0196_001_correction_002 --workers 1 --reuse --resolve-symbols
```

The parent six-member queue has now been independently audited. All four
historical profiles completed 6/6 compile-ready rows with zero compile,
object, or profile failures. The 24 audited objects produced zero strict raw
matches, zero SHA-256 failures, and zero duplicate references. Every object
still carried unresolved relocation evidence, so none is promoted; the six
readable C sources remain deferred pending stronger type or backend evidence.
The verified ledger remains at 368 unique functions.

The two bounded F0196 correction queues were also completed and audited.
Each queue contained one source and four complete profile rows, with zero
compile failures, zero object failures, zero SHA-256 failures, and zero strict
raw matches. Both corrections retain unresolved relocation evidence and are
deferred; neither correction is promoted into the reusable pattern library.

## EASY calibration 002 audit

The four-function calibration queue completed all four historical profiles
with 4/4 compile-ready rows, zero compile failures, zero object failures, and
zero profile failures. Independent auditing found one strict match:
`overlay:STAGE02:801e76f8` under `gcc-2.7.2-psx-o2-g0`. Its module/address
identity and ELF function boundary both match, the independent and reported
SHA-256 values agree for the target and candidate artifacts, all ten
relocations are supported and resolved, and the independent raw comparison
has zero mismatches. Reconciliation added exactly one unique ledger row,
raising the verified total to 369 with no duplicates. The other three members
remain deferred.

The exact external WSL command used for this calibration queue was:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_calibration_002.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_calibration_002 --workers 4 --reuse --resolve-symbols
```

Calibration 003 independently audited eight profile objects for two further
EASY candidates. All profiles were complete and compile-ready, with zero
compile/object/profile failures, zero SHA-256 failures, and zero unresolved
relocations; no strict match was found. The ledger stayed at 369.

## EASY family F0462/F0340 pilot 001

Four new readable C siblings were reconstructed from the target assembly:
`STAGE06:801dcd1c` and `STAGE0D:801e49c4` (F0462), plus
`STAGE03:801e6ebc` and `STAGE0B:801e694c` (F0340). C89 compatibility and
modern compilation/object generation passed 4/4, with exact modern target
instruction counts of 25, 25, 26, and 26 respectively. The historical queue
completed all four profiles and all 16 profile objects, with zero compile,
object, or profile failures. Independent auditing found zero strict matches,
zero SHA-256 failures, zero unresolved relocations, and no duplicate object
references; six identity/boundary checks failed. All four sources remain
readable C and are deferred.

Exact external WSL command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_family_0462_0340_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_family_0462_0340_001 --workers 4 --reuse --resolve-symbols
```

## EASY family F0406 pilot 001

Two readable C allocator-wrapper siblings were reconstructed:
`STAGE04:801e36ac` and `STAGE0D:801e2308`. C89 compatibility and modern
compile/object generation passed 2/2. All four historical profiles completed
2/2 compile-ready rows, producing eight audited nonmatches with zero compile,
object, or profile failures, zero SHA-256 failures, zero unresolved
relocations, and zero duplicate references. Both candidates remain deferred;
the verified ledger remains 369 unique functions.

Exact external WSL command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_family_0406_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_family_0406_001 --workers 2 --reuse --resolve-symbols
```

## EASY family F0163 pilot 001

Two readable C helper/state-transition siblings were reconstructed:
`STAGE02:801deae8` and `STAGE0D:801e7f9c`. Their signed state gates,
overlay-local helper targets, coordinate loads, copied flag byte, and cleanup
stores were independently transcribed from target assembly. C89 and modern
compile/object checks passed 2/2. All four historical profiles completed 2/2
compile-ready rows; the eight audited objects produced zero strict matches,
zero compile/object/profile failures, zero SHA-256 failures, zero unresolved
relocations, and zero duplicate references. Both remain deferred and the
verified ledger remains at 369 unique functions.

Exact external WSL command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_family_0163_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_family_0163_001 --workers 2 --reuse --resolve-symbols
```

After the F0163 audit, the regenerated dynamic inventory reports 369 verified
identities, 584 EASY, 3,580 NEEDS_RESEARCH, and 196 UNVERIFIABLE eligible
functions. The prioritized EASY queue contains 96 unattempted identities;
pilot-004's seven pending sources remain preserved. No new correction pattern
has been promoted because the only new strict recovery in this campaign was
the earlier calibration-002 direct byte-flag anchor.

## EASY single candidate STAGE08:801da2ec

The target-guided initialization wrapper `overlay:STAGE08:801da2ec` was
reconstructed as readable C using its two fixed pointer constants, masked
halfword range test, and repeated helper call. C89 compatibility and modern
compile/object generation passed. Historical verification completed all four
profiles and four profile objects with zero compile/object/profile failures,
zero strict matches, zero SHA-256 failures, zero unresolved relocations, and
zero duplicate object references. The candidate remains deferred; the ledger
is unchanged at 369.

Exact external WSL command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_single_801da2ec_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_single_801da2ec_001 --workers 1 --reuse --resolve-symbols
```

The latest dynamic refresh reports 369 verified identities, 583 EASY, 3,581
NEEDS_RESEARCH, and 196 UNVERIFIABLE eligible functions, with 95 unattempted
EASY identities in the prioritized queue and all seven pilot-004 sources
preserved. Recent bounded batches do not justify expansion to 50--100
functions; the next batch should remain a small, assembly-evidenced family or
pause for deeper mismatch research.

## EASY family F0082 pilot 001

Two readable C timer/state-transition siblings were reconstructed:
`STAGE01:801dfb50` and `STAGE0D:801d9c90`. Both preserve the overlay-local
helper call, byte state test, decrement, and three cleanup stores from the
target assembly. C89 and modern compile/object checks passed 2/2. Historical
verification completed all four profiles and eight profile objects with zero
compile/object/profile failures and zero strict matches. Independent auditing
found zero SHA-256 failures, zero duplicate object references, zero unresolved
relocation fields, and six identity/boundary failures. Both sources remain
deferred; the ledger remains at 369.

Exact external WSL command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_family_0082_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_family_0082_001 --workers 2 --reuse --resolve-symbols
```

The post-audit dynamic inventory is 369 verified, 581 EASY, 3,583
NEEDS_RESEARCH, and 196 UNVERIFIABLE, with 93 unattempted EASY identities
remaining and pilot-004 preserved.

## EASY single candidate STAGE0A:801dd694

The deterministic STAGE0A initializer `overlay:STAGE0A:801dd694` passed C89
and modern compile/object checks, then completed all four historical profiles
with four compile-ready nonmatching objects. Independent audit found zero
strict matches, zero SHA-256 failures, zero unresolved relocations, and no
duplicate references. It remains deferred.

## EASY single candidate STAGE0D:801f58e4

The direct signed-state/fixed-constant candidate `overlay:STAGE0D:801f58e4`
also passed C89 and modern compilation. Its four historical profile objects
were compile-ready and nonmatching; independent audit found zero strict
matches, zero SHA-256 failures, zero unresolved relocations, and no duplicate
references. It remains deferred.

## EASY single candidate STAGE09:801db18c

The compact object-wrapper candidate `overlay:STAGE09:801db18c` passed C89 and
modern compile/object checks and produced one strict historical match under
`gcc-2.7.2-psx-o2-g0`. Independent audit confirms exact module/address
identity, a 25-instruction ELF boundary, matching independently recomputed and
reported SHA-256 values, two supported fully resolved relocations, and zero raw
mismatches. Reconciliation added exactly one unique ledger row, raising the
verified total to 370 with no duplicates. The wrapper is recorded as a
verified exemplar in `analysis/reconstruction_pipeline/reusable_correction_patterns.md`.

Exact external WSL command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_single_801db18c_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_single_801db18c_001 --workers 1 --reuse --resolve-symbols
```

The latest dynamic inventory reports 370 verified, 579 EASY, 3,585
NEEDS_RESEARCH, and 196 UNVERIFIABLE eligible functions, with 90 unattempted
EASY identities remaining and all seven pilot-004 sources preserved.

## EASY single candidate STAGE09:801dabd8

The target-guided byte-state transition `overlay:STAGE09:801dabd8` passed C89
and modern compile/object generation. All four historical profiles completed
one compile-ready row, but the candidate was a strict nonmatch. Independent
auditing found zero SHA-256 failures, zero unresolved relocations, and no
duplicate references; it remains deferred.

## EASY single candidate STAGE00:801d8b20

The direct selector/table dispatcher `overlay:STAGE00:801d8b20` was
reconstructed using the verified direct-indexing form and independently
resolved table/record addresses. C89 and modern compile/object checks passed.
Historical verification completed four compile-ready profile rows with zero
strict matches, zero SHA-256 failures, zero unresolved relocations, and no
duplicate references. The source remains deferred; the existing dispatcher
pattern is not expanded from this nonmatch.

The latest dynamic inventory reports 370 verified, 577 EASY, 3,587
NEEDS_RESEARCH, and 196 UNVERIFIABLE eligible functions, with 88 unattempted
EASY identities remaining and all seven pilot-004 sources preserved.

Exact external WSL command for the latest queue:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_single_801d8b20_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_single_801d8b20_001 --workers 1 --reuse --resolve-symbols
```

## EASY family F0607 calibration 001

Four previously unattempted F0607 allocator wrappers were reconstructed:
`STAGE08:801de3ac`, `STAGE08:801e01bc`, `STAGE0D:801ecfcc`, and
`STAGE0D:801eeddc`. Target inspection confirms identical signed 16-bit
coordinate arguments, two saved byte parameters, allocator call, object
offsets, constants, and 28-instruction boundaries across both overlays.

C89 compatibility passed 4/4 and modern compile/object generation passed 4/4.
Modern canonical matching was 0/4; each modern result had 21 instructions
versus the 28-instruction target because GCC 12.4 omits the historical
short-argument sign-extension sequence and chooses different saved-register
allocation. This is not historical mismatch evidence, and no family member
was discarded.

Exact external WSL command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_family_0607_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_family_0607_001 --workers 4 --reuse --resolve-symbols
```

The completed external audit covered all 16 profile objects (four functions
across four profiles). Every profile report was complete with 4/4
compile-ready rows, zero compile failures, zero object failures, and zero
profile failures. No strict raw match was found. Independent auditing found
zero SHA-256 failures and zero duplicate object references, but sixteen
unresolved relocation fields and twelve identity/boundary failures; therefore
no member is promoted. The four readable C sources remain deferred as
historical compiler/register-allocation-sensitive candidates, and the ledger
remains at 368 unique verified functions.

## EASY family F0299 calibration 001

Two previously unattempted F0299 cleanup/state-transition siblings were added:
`overlay:STAGE03:801e3258` and `overlay:STAGE0D:801de998`. Their target
assembly is identical: 24-byte frame, two helper calls, a signed high-bit
comparison, three byte resets, and a 25-instruction boundary.

C89 compatibility passed 2/2 and modern compile/object generation passed 2/2.
Modern canonical matching was 0/2; GCC 12.4 folds the explicit high-bit mask
comparison into XOR/`bltz` and tail-call optimizes the reset-path helper. These
are modern backend differences, not historical mismatch classifications.

Exact external WSL command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_family_0299_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_family_0299_001 --workers 2 --reuse --resolve-symbols
```

The first assembly-guided correction split the zero-value path from the
signed high-bit comparison so the historical compiler could introduce the
mask after the early branch. C89 compatibility and modern compilation passed
2/2. The isolated historical queue completed all four profiles with 2/2
compile-ready rows per profile, zero compile failures, zero object failures,
and zero profile failures, but produced zero strict raw matches. Independent
auditing found eight compiled objects, zero duplicate references, zero
SHA-256 failures, eight relocation-resolution failures, and eighteen
unresolved relocation fields; no identity passed the strict promotion policy.
Both family members remain readable C and are deferred as compiler/backend or
relocation-sensitive nonmatches. The ledger remains at 368 unique verified
functions.

Exact external WSL command for this correction queue:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_family_0299_001_correction_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_family_0299_001_correction_001 --workers 2 --reuse --resolve-symbols
```

## EASY single candidate STAGE02:801ddbec

The STAGE02 initializer/dispatcher `overlay:STAGE02:801ddbec` was
reconstructed with the evidence-backed masked byte selector and overlay-local
direct dispatch table. C89 and modern compile/object checks passed. All four
historical profiles completed one compile-ready row, but no strict match was
found. Independent auditing found valid identity and ELF boundaries for all
four objects, zero SHA-256 failures, zero unresolved relocations, and no
duplicate references; the mismatch is generated-code-only and remains
deferred.

The latest dynamic inventory reports 370 verified, 576 EASY, 3,588
NEEDS_RESEARCH, and 196 UNVERIFIABLE eligible functions, with 87 unattempted
EASY identities remaining and all seven pilot-004 sources preserved.

Exact external WSL command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_single_801ddbec_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_single_801ddbec_001 --workers 1 --reuse --resolve-symbols
```

## EASY campaign continuation: 801de7ec, 801e7e2c, and F0550

The dynamic EASY campaign audited the prepared STAGE01 `801de7ec` and STAGE03
`801e7e2c` candidates, followed by the two structural F0550 siblings
`overlay:STAGE07:801dd834` and `overlay:STAGE0D:801f37ec`. Each queue passed
the C89 compatibility preflight and completed all four historical profiles;
there were no compile failures, object failures, unresolved relocations, or
SHA-256 failures. None produced a strict raw match, so the ledger remains at
370 unique verified identities. The inventory refresh after these audits is
572 EASY, 3,592 NEEDS_RESEARCH, and 196 UNVERIFIABLE, with 83 prioritized
EASY queue entries. The seven pending pilot-004 sources remain preserved.

The F0550 historical 2.7.2 output was a useful near match. The first source
variant inverted the branch and used an `addiu` literal where the target used
`bne` and `ori`; a separate correction queue changed the condition to `>=`
and tested the unsigned literal. The branch corrected, but the literal still
emitted `addiu`, so the correction is deferred and is not promoted to the
pattern library. A second 801f7aac dispatch-ABI correction also remained
nonmatching across all profiles; both corrections are retained as readable C
evidence only.

Exact external WSL command for the latest bounded correction queue:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_single_801f7aac_001_correction_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_single_801f7aac_001_correction_001 --workers 1 --reuse --resolve-symbols
```

The next EASY candidate is `overlay:STAGE0D:801e70a0`. Its initial readable C
model and one explicit-selector ordering variant both pass C89 compatibility
but remain modern nonmatches at 23 instructions versus the 25-instruction
target. The source evidence is retained without historical promotion; the
latest variant leaves the candidate in the bounded external queue below.
The dynamic inventory remains 370 verified, 571 EASY, 3,593 NEEDS_RESEARCH,
and 196 UNVERIFIABLE, with 81 prioritized EASY entries and no duplicate
verified identities.

Exact next external WSL command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_single_801e70a0_001_correction_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_single_801e70a0_001_correction_001 --workers 1 --reuse --resolve-symbols
```

## EASY near-match continuation: 801e70a0, 801d892c, and 801d95c8

The 801e70a0 correction reached the target 25-instruction boundary under
GCC 2.7.2 and all four historical profiles completed successfully. Its only
raw difference was target `ori v0,zero,6` versus candidate `addiu v0,zero,6`;
the independent audit found zero SHA failures, zero unresolved relocations,
and no strict match. The candidate remains deferred as a literal-selection
backend blocker.

The next 801d892c state-transition candidate and its unsigned-parameter
correction both compiled in all profiles. The original historical output was
25 instructions with the correct field and dispatch flow; the correction did
not change the `addiu` encoding of helper argument `0x40`, so the family is
deferred. The ledger remains at 370 unique identities.

The 801d95c8 four-iteration initializer likewise completed all four profiles.
GCC 2.7.2 produced the correct 26-instruction frame and loop shape, with two
isolated differences (`slti` versus target `sltiu`, and `addiu` versus target
`ori`). Its unsigned-index/state correction did not recover the target shape;
both readable variants remain deferred. No correction pattern was promoted.

Current dynamic inventory: 370 verified, 568 EASY, 3,596 NEEDS_RESEARCH, and
196 UNVERIFIABLE; 79 prioritized EASY entries remain. The next prioritized
identity is `overlay:STAGE04:801e0df8`. All seven pilot-004 sources remain
preserved and the verified ledger has zero duplicate identities.

Exact external WSL command for the latest audited correction queue:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_single_801d95c8_001_correction_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_single_801d95c8_001_correction_001 --workers 1 --reuse --resolve-symbols
```

## EASY campaign continuation: 801e0df8 and 801e38c0

The 801e0df8 object-allocation candidate was tested with an all-integer source,
typed byte/halfword parameters, and a pointer-result correction. The typed
variant is the strongest: it reaches the target 26-instruction count under
GCC 2.7.2 and leaves only two literal opcode differences, target `ori` versus
candidate `addiu`, at the writes of `1` and `0x2a`. The pointer-result variant
regresses modern code generation to 23 instructions and changes saved-register
order. All variants remain readable C and are deferred; no correction pattern
was promoted and no ledger identity was added.

The next dynamic EASY entry, `overlay:STAGE06:801e38c0`, was reconstructed as
a readable object-state helper using the verified object offsets, the resident
`FUN_80107bf4` call, and the `DAT_8015e23c`/`DAT_8015e24a` global evidence. The
base source reaches 26 modern instructions but hoists global-address setup and
does not reproduce the target register schedule. A pointer-parameter correction
also remains a 25-instruction modern nonmatch. Both queues pass the C89
compatibility preflight and remain pending for external historical verification.

The local historical runner reports `host runtime blocked` and preserves its
queue; this is an infrastructure blocker, not a source mismatch. Therefore no
historical result was imported or promoted in this turn. The refreshed dynamic
inventory is 370 verified, 567 EASY, 3,597 NEEDS_RESEARCH, and 196
UNVERIFIABLE, with 77 prioritized EASY entries. The ledger still has zero
duplicate identities, and all seven pilot-004 sources remain preserved.

The strongest next external WSL command is the typed 801e0df8 near-match queue:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_single_801e0df8_001_correction_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_single_801e0df8_001_correction_001 --workers 1 --reuse --resolve-symbols
```

After that result is returned, audit its objects independently before importing
any strict match; the 801e38c0 correction queue is the subsequent bounded queue.

## EASY campaign audit: 801e0df8 and movement pilot 801f7dbc

The external `easy_campaign_single_801e0df8_001_correction_001` result was
independently audited. All four compiler-profile objects were present for the
queued `overlay:STAGE04:801e0df8` identity and had matching 26-instruction
target/profile boundaries. The independent identity/boundary flag passed for
GCC 2.7.2 and failed for the other three profiles, so those three are not
boundary-qualified matches. SHA-256 checks passed for all four objects, all
reported relocations were supported and resolved, and GCC 2.7.2 was closest at
two raw mismatching words; the other profiles had larger
instruction/scheduling differences. There were zero strict raw matches, zero
SHA failures, zero relocation failures, and zero unresolved relocations. The
ledger reconciliation therefore added zero rows and remains at 370 unique
identities with no duplicates. This candidate is deferred as a compiler/codegen
near match and is not promoted to a reusable correction pattern.

The next EASY movement candidate is `overlay:STAGE0D:801f7dbc`, which uses the
independently verified resident movement helper `FUN_80104c34` and explicit
object/partner offsets. Its first readable C source is a 23-instruction modern
nonmatch caused by saved-register order and helper scheduling. A pointer and
comparison-order correction remains a 23-instruction modern nonmatch; both
sources pass C89 compatibility and remain readable C. The correction queue is
bounded to this one identity and has not been historically run yet.

The refreshed dynamic inventory is 370 verified, 567 EASY, 3,597
NEEDS_RESEARCH, and 196 UNVERIFIABLE, with 76 prioritized EASY entries. The
seven pilot-004 sources and all verified implementations remain preserved.

Exact external WSL command for the strongest next movement correction queue:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_single_801f7dbc_001_correction_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_single_801f7dbc_001_correction_001 --workers 1 --reuse --resolve-symbols
```

The next allocator sibling, `overlay:STAGE06:801e146c`, is also prepared as a
single-source queue. Its readable C reproduces the verified allocator call,
byte tags, halfword coordinate copies, and back-pointer store. Modern GCC emits
24 instructions versus the target's 26; the remaining differences are the
target's saved-register order, explicit `move v1,v0`, and historical `ori`
literal selection. No source-level correction was forced because this is a
historical-profile scheduling/register-allocation experiment rather than a
proven C-type correction.

The dynamic inventory remains 370 verified, 567 EASY, 3,597 NEEDS_RESEARCH, and
196 UNVERIFIABLE, with 75 prioritized EASY entries and no duplicate verified
identities.

Exact external WSL command for the next allocator-sibling queue:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_single_801e146c_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_single_801e146c_001 --workers 1 --reuse --resolve-symbols
```

The DEMO pool-sweep candidate `overlay:DEMO:801d9660` was then prepared from
the exact 0x801cf848 base, 0x2000 bound, 0x40 stride, and verified cleanup
helper. The base readable C produced 24 modern instructions; a correction with
a relocatable pool symbol and explicit initial/loop tests produced 25 of the
target 26 instructions. Its remaining differences are register/save ordering,
loop-bound scheduling, and the target's delay-slot layout. No further source
variant is justified without historical evidence, so the correction remains a
single bounded queue.

Current dynamic inventory: 370 verified, 567 EASY, 3,597 NEEDS_RESEARCH, and
196 UNVERIFIABLE; 74 prioritized EASY entries remain. No verified identities
were duplicated and pilot-004 remains intact.

The strongest pending external queue remains the allocator sibling above; the
DEMO sweep correction is queued separately at
`historical_verification_queue_easy_campaign_single_801d9660_001_correction_001.csv`.

The existing readable reconstruction for `overlay:STAGE04:801db2c8` was
promoted into a first bounded queue without rewriting its source. It uses the
two historically verified anchors `FUN_801056f4` and `FUN_80105864`, copies the
source coordinates, and applies the target's `0x180000` offset. Modern GCC
produces 22 instructions versus the target's 26. A typed pointer-return
correction did not improve the result, so no additional source-level retry is
currently justified.

Current dynamic inventory: 370 verified, 567 EASY, 3,597 NEEDS_RESEARCH, and
196 UNVERIFIABLE; 73 prioritized EASY entries remain. The ledger still has no
duplicate identities and pilot-004 remains preserved.

Exact external WSL command for the strongest newly prepared object-wrapper
queue:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_single_801db2c8_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_single_801db2c8_001 --workers 1 --reuse --resolve-symbols
```

The dispatch-wrapper sibling `overlay:STAGE01:801d9344` was also tested with a
typed direct table-indexing source and an early-return correction. Both remain
readable C and C89-compatible, but modern GCC emits 27 instructions versus the
target's 26 and places the guarded calls in a different epilogue layout. No
additional correction was justified without historical output.

Current dynamic inventory: 370 verified, 567 EASY, 3,597 NEEDS_RESEARCH, and
196 UNVERIFIABLE; 72 prioritized EASY entries remain. The verified ledger has
zero duplicate identities and all pilot-004 sources remain preserved.

The animation wrapper `overlay:STAGE05:801e53c0` was reconstructed as readable
C from its linked-record tests: record state byte zero or type `0x1b`, parent
identity at offset `0x48`, coordinate copies at `0x0c`/`0x10`, and the final
animation helper call. C89 compatibility passed. Modern GCC preserves the
branch and field logic but tail-calls the final helper, producing 22 instructions
without the target's 24-byte frame and regular `jal`; this is retained as a
historical compiler-behavior experiment, not a forced C workaround.

The current dynamic inventory is 370 verified, 567 EASY, 3,597 NEEDS_RESEARCH,
and 196 UNVERIFIABLE, with 71 prioritized EASY entries. The ledger remains
duplicate-free and pilot-004 remains preserved.

Exact external WSL command for the linked-record queue:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_easy_campaign_single_801e53c0_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/easy_campaign_single_801e53c0_001 --workers 1 --reuse --resolve-symbols
```

## Historical checkpoint: completed EASY queues 801e146c, 801db2c8, and 801e53c0

The three completed external queues were independently audited and reconciled
without changing the verified ledger. Each queue contained one function and
four complete compiler-profile rows. All twelve rows reported `nonmatching`;
none was promoted as a strict match.

| Queue / identity | Profile | Target/candidate instructions | Raw mismatches | Relocations | Boundary identity | SHA-256 | Result |
| --- | --- | ---: | ---: | ---: | --- | --- | --- |
| `801e146c` / `overlay:STAGE06:801e146c` | GCC 2.7.2 | 26/26 | 2 | 1/0 unresolved | pass | pass | deferred |
|  | GCC 2.8.0 | 26/25 | 4 | 1/0 unresolved | fail | pass | deferred |
|  | GCC 2.8.1 | 26/25 | 4 | 1/0 unresolved | fail | pass | deferred |
|  | GCC 2.95.2 | 26/25 | 14 | 1/0 unresolved | fail | pass | deferred |
| `801db2c8` / `overlay:STAGE04:801db2c8` | GCC 2.7.2 | 26/26 | 2 | 2/0 unresolved | pass | pass | deferred |
|  | GCC 2.8.0 | 26/25 | 4 | 2/0 unresolved | fail | pass | deferred |
|  | GCC 2.8.1 | 26/25 | 4 | 2/0 unresolved | fail | pass | deferred |
|  | GCC 2.95.2 | 26/25 | 10 | 2/0 unresolved | fail | pass | deferred |
| `801e53c0` / `overlay:STAGE05:801e53c0` | GCC 2.7.2 | 26/26 | 2 | 1/0 unresolved | pass | pass | deferred |
|  | GCC 2.8.0 | 26/26 | 4 | 1/0 unresolved | pass | pass | deferred |
|  | GCC 2.8.1 | 26/26 | 4 | 1/0 unresolved | pass | pass | deferred |
|  | GCC 2.95.2 | 26/26 | 6 | 1/0 unresolved | pass | pass | deferred |

The independent audit reports are preserved in each queue's
`historical_runs/<queue>/independent_sha_boundary_audit.csv`. All twelve rows
passed independent SHA-256 checks and supported relocation resolution. The
first two queues had boundary identity failures for GCC 2.8.0, 2.8.1, and
2.95.2; their GCC 2.7.2 rows passed the identity/boundary check but still had
raw mismatches. The 801e53c0 queue passed identity/boundary checks for all four
profiles but still had no raw match.

Recurring discrepancies were recorded as compiler/code-generation evidence:
801e146c and 801db2c8 show target `ori` literals where candidates emit
`addiu`, with later profile-specific epilogue/register differences. 801e53c0
shows the same literal-selection difference plus a branch/control-flow
difference; GCC 2.95.2 additionally changes record-pointer register allocation
and epilogue scheduling. Calling-convention and delay-slot classifications
were otherwise reported as matching across the rows.

Each ledger reconciliation recorded zero new rows, zero duplicate audit
identities, zero duplicate existing rows, and 370 ledger rows afterward. The
refreshed dynamic inventory is 370 verified, 564 EASY, 3,600 NEEDS_RESEARCH,
and 196 UNVERIFIABLE, with 71 prioritized EASY entries. The three audited
nonmatches are deferred. No new reconstruction campaign or candidate queue was
started in this checkpoint; all seven pilot-004 candidates and prior research
artifacts remain preserved.

## UNVERIFIABLE audit and bounded resolver recheck — 2026-12-17

The checkpoint was resumed with the verified ledger at exactly 370 unique
module/address identities. The seven pending pilot-004 sources and all verified
implementations remain unchanged. The regenerated dynamic inventory is 4,360
eligible functions: 370 verified, 564 EASY, 3,600 NEEDS_RESEARCH, and 196
UNVERIFIABLE, with zero duplicate ledger identities.

The new metadata-only audit is `analysis/reconstruction_pipeline/unverifiable_audit_001/`.
It examined 980 historical status observations and 972 distinct auditable
artifact references. It distinguishes 43 resolver-recovered candidate
identities, 123 boundary-evidence gaps, 25 genuine instruction nonmatches,
three unresolved-global cases, and two tooling-limited identities. The 43
resolver-recovered identities are potential follow-up evidence, not verified
functions. No row was added to `ledger/historical_verified_functions.csv`.

The audit found 964 `R_MIPS_26`, 412 `R_MIPS_HI16`, and 412 `R_MIPS_LO16`
records, with 412 HI16/LO16 symbol pairs. It found 46 artifacts with nonzero
relocation addends; none of the 51 raw-exact resolver artifacts used a nonzero
addend, so paired-addend resolution remains a separate research item. The
remaining unresolved symbols are `ChangeTh`, `CdControlB`, and `SsSeqPause`.
The address resolver now accepts explicit `func_0x...`/`FUN_0x...` suffixes in
addition to `DAT_...`; strict raw, SHA-256, boundary, and unresolved-relocation
requirements remain unchanged.

The boundary audit confirms that section `.text` padding is not function size:
708 artifacts contain 4, 8, or 12 padding bytes beyond the ELF `FUNC` symbol,
while 123 identities still have a `FUNC` size mismatch against the target
instruction boundary. The audit preserves these as evidence gaps rather than
masking them.

The bounded queue is `analysis/reconstruction_pipeline/unverifiable_audit_001/historical_verification_queue_unverifiable_resolver_recheck_001.csv`.
It contains 43 existing candidate sources and no new reconstruction batch. Its
C89 compatibility preflight passed. The single external WSL command is:

```text
MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/unverifiable_audit_001/historical_verification_queue_unverifiable_resolver_recheck_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/unverifiable_resolver_recheck_001 --workers 4 --reuse --resolve-symbols
```

This is suitable for one bounded external WSL run: the queue is explicit, the
results directory is isolated, per-function staging remains in WSL temporary
storage, and no external bytes are copied into the repository. At the prior
004–007 throughput, the four-profile queue is expected to take about 35
seconds, subject to the external host. Import still requires independent
identity/boundary, SHA-256, relocation, and raw-word auditing before any
promotion.

The resolver was validated against the completed subsystem-simple-object-005
queue: 400 objects, 100 exact, 300 nonmatching, and zero identity/boundary,
SHA-256, relocation, or unresolved-relocation failures. This confirms that the
infrastructure change does not weaken strict matching or manufacture matches.

The family search found 23 groups with verified anchors covering 90 eligible
members. Twenty-two are complete; the only remaining sibling in an exact
verified family is `overlay:STAGE0D:801f64d4` (F0001), still deferred for one
resolved call-word difference. Ten of the 43 bounded resolver-recheck members
fall into structural families F0042 (2), F0122 (4), F0440 (2), and F0587 (2);
the other 33 have no reusable family metadata and will not inherit a source
model by name alone.

## Independent recheck, boundary recovery, and resident-symbol audit — 2026-12-17

The external `unverifiable_resolver_recheck_001` return was audited as 172
objects, not trusted from its status rows. All 43 reported raw matches passed
exact `(module, virtual address)` identity, independent target/ELF boundary
checks, SHA-256 equality, source/dependency provenance, and fully resolved
relocations. All 43 are GCC 2.7.2 rows. The remaining 129 objects are still
nonmatching; 106 fail identity/boundary validation, with zero SHA-256 failures,
zero relocation failures, and zero unresolved relocations in the audited set.
The source-provenance audit passed 172/172 rows. Ledger reconciliation added 43
unique identities with no duplicate audit or existing rows, bringing the ledger
to 413 verified functions. Dynamic inventory is 607 EASY, 3,600 NEEDS_RESEARCH,
153 UNVERIFIABLE, and seven pilot-004 sources remain preserved.

The 123 remaining ELF `FUNC` boundary gaps are documented in
`analysis/reconstruction_pipeline/boundary_gap_audit_001/`. The audit covers
552 observations: 118 section-padding-only, 116 one-word delay-slot metadata
cases, 78 candidate-text-short cases, and 240 genuine size/code-generation
differences. At identity level this is 39 explicit boundary-recovery
candidates, 72 genuine size/code-generation cases, and 12 mixed padding cases.
All 123 target assembly lists have contiguous addresses and valid identity
starts; no missing symbol metadata or target extraction error was found in this
population. The 39-source queue uses existing readable C, passed C89 preflight,
and remains pending because every selecting object is still a strict raw
nonmatch. No bytes are truncated or ignored.

The relocation inventory has 964 `R_MIPS_26`, 412 `R_MIPS_HI16`, and 412
`R_MIPS_LO16` records, 412 HI16/LO16 pairs, 46 nonzero-addend artifacts, and no
`R_MIPS_PC16` local-branch relocations. Local branches are encoded by the
assembler, while absolute calls and global-address materialization remain
explicit relocation checks. Shared overlay addresses continue to be keyed by
module plus virtual address.

Resident evidence establishes `ChangeTh` at `MAIN:0x800d66d4`, `CdControlB` at
`MAIN:0x800cf14c`, and `SsSeqPause` at `MAIN:0x800c6320`; export sizes and
BIOS/Psy-Q classifications agree with the resident executable evidence. The
explicit map resolves the 20 unresolved relocation observations (8/4/8), but
zero become raw exact, so none is promoted. Evidence is preserved under
`analysis/reconstruction_pipeline/unresolved_symbol_audit_001/`.

Regression of the updated infrastructure against the completed simple-object
005 control remains clean: 400 objects, 100 exact, 300 nonmatching, and zero
identity/boundary, SHA-256, relocation, or unresolved-relocation failures. The
new bounded boundary queue can be run as one isolated external WSL batch when
authorized; it does not relax sandbox restrictions or any verification gate.

## Boundary-recovery queue completion — 2026-12-17

The prepared 39-source queue was executed in the external Ubuntu WSL lane
because the sandbox correctly blocks the pinned 32-bit historical compilers.
All 156 profile objects compiled and assembled with zero compile failures and
zero object-tool failures. Independent strict auditing found zero recovered
matches: all 156 objects had genuine instruction mismatches. There were 116
remaining ELF `FUNC` boundary-failure observations; 40 objects had a
target-sized boundary but remained raw nonmatches. All 156 passed independent
SHA-256 consistency checks and fully resolved relocation checks, including four
explicit local-section `R_MIPS_26` resolutions. No C source was modified.

The per-function failure report is
`analysis/reconstruction_pipeline/historical_runs/boundary_recovery_001/boundary_recovery_results.csv`.
Reconciliation added zero ledger rows and found no duplicate audit or existing
identities. The final ledger remains 413 unique verified functions. Dynamic
inventory remains 607 EASY, 3,600 NEEDS_RESEARCH, 153 UNVERIFIABLE, with all
seven pilot-004 sources preserved.

The local-section relocation resolver and the corrected MAIN-module target
selection were regression-tested against the 400-object simple-object-005
control: 100 exact, 300 nonmatching, and zero identity/boundary, SHA-256,
relocation, or unresolved-relocation failures. Strict raw comparison remains
unchanged; no boundary bytes or genuine instruction differences were ignored.

## Verified-function-driven reconstruction expansion — 2026-12-17

This checkpoint resumes from 413 unique verified `(module, virtual address)`
identities. The ledger was rechecked after candidate generation: 413 rows,
413 unique identities, and zero duplicates. The seven pilot-004 sources and
their separate seven-row historical queue remain unchanged.

All verified implementations were used as family anchors. The resulting
database extension is `analysis/overlay_comparison/verified_family_anchors.csv`
and the enriched report is
`analysis/reconstruction_pipeline/verified_family_expansion_001/`. It covers
658 families, 1,526 family members, and 3,184 pairwise matches. The evidence
gate selected six previously unattempted candidates across reusable F0058 and
F0523 patterns; it intentionally did not fill the queue with weak hypotheses.

The six readable C adaptations are under
`reconstruction/manual_candidates/verified_family_expansion_001/`. Modern
compilation and object generation succeeded 6/6. Strict target/raw review
qualified all six target boundaries, resolved all 10 relocations with zero
unresolved fields, and recovered zero matches: canonical 0/6, raw 0/6,
SHA-256 equal 0/6. The six are classified as genuine code-generation
mismatches, with raw mismatch counts 24, 24, 24, 10, 27, and 17; no source was
promoted and the ledger was not changed. The detailed audit is
`analysis/reconstruction_pipeline/verified_family_expansion_001/verified_family_expansion_001_audit.csv`.

C89 compatibility passed all six sources. The bounded historical queue is
`analysis/reconstruction_pipeline/historical_verification_queue_verified_family_expansion_001.csv` and is ready for external historical execution only. Its exact external command is:

```text
MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_verified_family_expansion_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/verified_family_expansion_001 --workers 4 --reuse --resolve-symbols
```

No external historical run was started in this checkpoint. The prioritized
six-row inventory is
`analysis/reconstruction_pipeline/verified_family_expansion_001/prioritized_verified_family_reconstruction_queue.csv`.
The queue-specific dry-run plan is under
`analysis/reconstruction_pipeline/historical_runs/verified_family_expansion_001/run_plan.json`.

The evidence-derived dynamic inventory was regenerated afterward: 4,360
eligible functions, 607 EASY, 3,600 NEEDS_RESEARCH, 153 UNVERIFIABLE, 413
ledger-reconciled verified identities, zero ledger duplicates, and seven
pilot-004 entries preserved. The six new rows are recorded as attempted,
modern-nonmatching NEEDS_RESEARCH candidates rather than verified functions.

## Independent 52-object audit and object-animation investigation — 2026-12-17

The historical returns from `verified_family_expansion_001` and
`subsystem_simple_object_008_pilot_004` were independently audited as separate
queues. The audit covers 52 objects and 13 function identities. Exactly two
functions pass every promotion gate: `main:MAIN:8012f5e4` and
`overlay:STAGE03:801e04f0`, both under GCC 2.7.2. Their module/address identity,
target and ELF boundaries, source provenance, candidate/target SHA-256 values,
and fully resolved relocations were independently checked. Reconciliation adds
those two rows and leaves a 415-row ledger with 415 unique identities and no
duplicates.

The remaining 11 functions are retained as nonmatches. One has qualified
boundaries in all four profiles but a one-word genuine code-generation
mismatch. The other ten have a qualified best profile with genuine raw
mismatches and also show ELF `FUNC` size metadata gaps in at least one control
profile. There are zero SHA-256 failures, relocation failures, or unresolved
relocations. The consolidated report is
`analysis/reconstruction_pipeline/historical_runs/object_animation_audit_001/`;
the original queue-specific reports remain separate. No boundary metadata was
used to waive raw comparison.

The object/animation investigation is recorded under
`analysis/object_animation_subsystem_001/`. The five supported pool contracts
are A=`DAT_8015b174`/`0x60`/64, B=`DAT_801b12ac`/`0x60`/32,
C=`DAT_801d184c`/`0x40`/64, D=`DAT_801b1eec`/`0x50`/32, and
E=`DAT_801cf848`/`0x40`/128. All five use an active byte at offset zero and
first-inactive scanning. Pool A's selected-record clear at `+0x48` and pool
B's allocator/cleanup word at `+0x38` remain pool-specific; equal C/E strides
do not establish equal layouts.

`DAT_8014ff74` is a two-level animation pointer table whose sequence records
are four bytes: signed halfword frame/command marker, duration byte, and
phase/subtimer byte. Object offsets `+0x27`, `+0x28`, `+0x2e`, `+0x30`, `+0x31`,
and `+0x32` form the reusable animation surface; `+0x32` remains inferred.
Pool-B and pool-E dispatch tables are confirmed at `0x8015222c` and
`0x8015029c`; overlay dispatch tables remain module-specific.

The field-access database scanned 2,572 related functions and catalogued 41
offsets: 19 confirmed, 16 inferred, and 6 unknown. The original 18 inferred
fields were independently cross-referenced; only `+0x1c` x acceleration and
`+0x20` y acceleration were promoted, using verified movement-helper anchors.
The other 16 remain inferred because their repeated accesses do not establish a
universal semantic or pool-independent contract. The 270-candidate universe
contains 257 with genuine object-relative field accesses and 13 retained
stack-only/no-object-evidence rows from the corrected scanner. This is a
prioritization count rather than an exact-match forecast. A five-source animation/pool reconstruction pilot passed
C89 and modern compilation/object generation but remains 0/5 strict raw exact;
its isolated historical queue is prepared and pending external execution.

The refreshed inventory is 4,360 eligible functions: 609 EASY, 3,598
NEEDS_RESEARCH, and 153 UNVERIFIABLE, with 415 ledger-reconciled verified
identities and all seven pilot-004 sources preserved. Strict raw-byte,
independent-boundary, SHA-256, and relocation requirements remain unchanged.

## Object-animation candidate ranking and pilot command — 2026-12-17

The five-source object/animation pilot has an isolated external historical
command. Run it from WSL in the current project directory:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_object_animation_subsystem_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/object_animation_subsystem_001 --workers 4 --reuse --resolve-symbols
```

The command uses the existing four historical compiler profiles, explicit
symbol resolution, isolated queue results, and strict raw-byte comparison. It
has not been run in this checkpoint.

The 270 previously attempted non-verified candidates were ranked in
`analysis/object_animation_subsystem_001/ranked_270_candidates.csv`. The
corrected field scanner excludes `sp`/`fp` stack accesses: 257 candidates have
genuine object-relative field evidence and 13 are retained as explicit
stack-only/no-object-evidence tooling-limit rows. The ranking combines
confirmed field hits, width/signedness corrections, shared-family recurrence,
existing raw mismatch counts, GCC 2.7.2 observations, and reusable verified
patterns. It identifies 77 total width/signedness suspects, including 66 width
and 21 signedness cases, with overlap. Only 26 directly conflict with a
confirmed field type (5 width and 21 signedness); 61 depend on inferred or
unknown field semantics and remain investigation hypotheses.

The bounded top-25 targeted reconstruction inventory is
`analysis/object_animation_subsystem_001/top25_targeted_reconstruction.csv`.
Existing pending candidates are excluded from new-source selection and are not
duplicated. No new C sources were generated in this ranking step.

The original 18 inferred fields received independent cross-reference review in
`analysis/object_animation_subsystem_001/inferred_field_audit.csv`. Only
`+0x1c` x acceleration and `+0x20` y acceleration were promoted to confirmed,
because verified movement-helper anchors agree on width and arithmetic role.
The other 16 remain inferred. The current catalog is 19 confirmed, 16 inferred,
and 6 unknown fields. The shared object header records the two promoted
acceleration fields without changing the 0x34-byte layout.

## Object-animation historical audit and type-correction campaign — 2026-12-17

All 20 historical objects from `object_animation_subsystem_001` were audited
independently across GCC 2.7.2, 2.8.0, 2.8.1, and 2.95.2. No object or
function was exact. Fifteen objects fail the independent ELF `FUNC` boundary
test: `main:MAIN:801048dc` has +12/+4-byte overruns in GCC 2.7.2/2.95.2,
`main:MAIN:80104a40` has a +4-byte GCC 2.95.2 overrun, and the three pool
queries `main:MAIN:80105c60`, `80105d48`, and `80105dbc` are each four bytes
short in all profiles. The other five are boundary-qualified but still have
genuine raw mismatches. The audit found zero SHA-256 failures, zero relocation
failures, and zero unresolved relocations. Exact per-profile sizes, mismatch
counts, and causes are recorded in
`analysis/reconstruction_pipeline/historical_runs/object_animation_subsystem_001/object_animation_pilot_exact_cause_audit.md`.

The 26 confirmed type conflicts were reviewed in priority order: five width
conflicts followed by 21 signedness conflicts. Only two readable C corrections
were justified by a target operation that the prior source did not emit:
`overlay:DEMO:801d8378` changes `lw/lw` global accesses to `lb/lhu`, and
`overlay:STAGE03:801e079c` changes the table representation to signed bytes to
preserve `lb` sign extension. Twenty conflicts already emit the target memory
operation and therefore remain structure/signature/scheduling investigations;
four compile-only matrix stubs lack readable C evidence and were not edited.
The full comparison and expected instruction improvements are in
`analysis/object_animation_subsystem_001/type_correction_campaign_001.md` and
`type_correction_analysis.csv`.

Both corrected sources pass the C89 compatibility preflight and modern
compile/object generation. Neither is exact: the width correction is 34 versus
32 target instructions with 31 raw mismatches, while the signedness correction
is 29 versus 36 with 29 raw mismatches. Both have zero unresolved relocations.
The isolated historical queue is
`analysis/reconstruction_pipeline/historical_verification_queue_object_animation_type_correction_001.csv`;
its external WSL command is documented in the campaign report. No historical
promotion is inferred from the modern run. The verified ledger remains 415
unique identities with no duplicates, and all seven pilot-004 sources remain
separate and preserved.

## Compiler code-generation investigation — 2026-12-17

The independent audit of the eight historical objects from
`object_animation_type_correction_001` promoted zero strict matches. All
objects agree on SHA-256 and resolved relocations; seven fail independent ELF
`FUNC` boundary qualification and all eight retain genuine raw instruction
mismatches. The detailed audit remains under
`analysis/reconstruction_pipeline/historical_runs/object_animation_type_correction_001/`.

The compiler investigation uses the 415 unique verified ledger rows as
positive controls and existing near-matches as negative controls. The GCC
2.7.2 inventory report found 821 nonverified identities after deduplication:
445 constant-materialization cases, 61 branch-delay scheduling hypotheses,
24 call-delay-slot hypotheses, 269 general code-generation cases, 20 with
insufficient token evidence, and two local-branch relocation/tooling cases.
The full ranking is in
`analysis/reconstruction_pipeline/compiler_codegen_investigation_002/`.
Constant-only and local-branch cases receive no source-correction credit.

Five literal/store experiments did not reproduce the target `ori`, and four
target-backed source experiments for call delay slots, linked-loop counters,
and the shared F0537 phase scheduler remain modern nonmatches. They pass the
C89 compatibility preflight and modern compile/object checks and are isolated
in the bounded queue
`analysis/reconstruction_pipeline/historical_verification_queue_compiler_codegen_pilot_001.csv`.
The external historical lane is now required; no local result is treated as
promotion. The queue command is:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_compiler_codegen_pilot_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/compiler_codegen_pilot_001 --workers 4 --reuse --resolve-symbols
```

The 415 verified implementations, prior source versions, seven pilot-004
sources, strict raw matcher, boundary checks, SHA-256 checks, and relocation
requirements are unchanged.

## Compiler variant experiment — 2026-12-17

The 16 objects from `compiler_codegen_pilot_001` were independently audited.
No strict matches were promoted. All 16 had SHA-256 and relocation agreement;
15 were boundary-qualified and one GCC 2.95.2 loop object failed the ELF FUNC
boundary test. The detailed audit is
`analysis/reconstruction_pipeline/historical_runs/compiler_codegen_pilot_001/compiler_codegen_pilot_001_audit.md`.

The 445 GCC 2.7.2 constant-materialization cases were rechecked against
existing artifacts before any source changes: 315 are genuine raw encoding
differences, 120 are unresolved-relocation/tooling cases, and 10 lack reusable
compiled artifacts. `li`/`addiu` versus `ori` is not canonical-only when the
encoded words differ; MASPSX pseudo expansion and HI16/LO16 handling remain
strictly classified from object words and relocation records.

The automated variant runner is
`tools/run_compiler_variant_experiment.py`. Its prepared bounded plan selects
20 independently boundary-qualified, one-to-five-difference functions and
generates 34 unique variants, including branch-delay and call-delay evidence.
It preserves original sources, caches source/object/toolchain fingerprints,
rejects duplicate variants and regressions, and independently checks raw
bytes, SHA-256, boundaries, and relocations. The plan and manifest are under
`analysis/reconstruction_pipeline/compiler_variant_experiment_001/`.

Run the complete external experiment with one WSL command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_compiler_variant_experiment.py --profile gcc-2.7.2-psx-o2-g0 --comparison-profile gcc-2.8.0-psx-o2-g0 --comparison-profile gcc-2.8.1-psx-o2-g0 --comparison-profile gcc-2.95.2-psx-o2-g0 --max-functions 20 --max-variants 16 --workers 4 --reuse
```

No historical variant result is assumed locally, and the verified ledger
remains 415 unique functions.

## Compiler variant audit and expanded experiment queue — 2026-12-17

All 144 returned objects from the first compiler-variant experiment were
independently rechecked. The original report's three strict potentials were
not new implementations: they were the existing
`overlay:STAGE05:801dfb9c` regression control under three compiler profiles.
The independent audit found six strict rows total, consisting of that control
and the existing `main:MAIN:80104ccc` control under GCC 2.7.2, 2.8.0, and
2.8.1. There were zero new identities, zero duplicate new identities, zero
SHA-256 failures on strict rows, and zero unresolved relocations. The verified
ledger therefore remains 415 unique functions.

The original 25 nonregression rows produced no actual improvement: zero raw
mismatch reductions and zero instruction-similarity increases. They comprise
14 `baseline-copy`, 10 `parenthesize-rhs`, and one
`single-argument-temporary` row, all baseline-preserving. The old 119-result
rejection bucket contains 81 boundary regressions, 30 raw-worse candidate
regressions, and eight regression-control rows. Independent target recovery
identified the first runner's source-identity defect: 24 MAIN rows had been
compared with a zero-length target because their generated manifest omitted
`source=main`. Those old statuses are retained as provenance only and never
promote.

The audit and reconciliation outputs are
`analysis/reconstruction_pipeline/compiler_variant_experiment_001/independent_variant_audit.md`,
`regression_analysis.csv`, `reported_nonregression_analysis.csv`, and
`strict_potential_matches.csv`. No successful transformation exists yet, so
there is no source pattern to generalize from this experiment. The failure
evidence is used to reject no-op variants, enforce module/address target
identity, and require an independent ELF `FUNC` boundary before ranking.

The corrected runner prepared a separate bounded expansion in
`analysis/reconstruction_pipeline/compiler_variant_experiment_002/`: 100
previously unverified, target-sized GCC 2.7.2 near matches, 66 unique
source-level variants, and two preserved exact controls. The selected evidence classes are
61 near-match, 34 branch-delay, and five call-delay identities; there is zero
identity overlap with experiment 001. C89 compatibility passed for all 68
execution rows. No-op baseline copies are excluded from the new variant
budget; the historical baseline artifacts remain available for comparison.
Its complete external WSL command is:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_compiler_variant_experiment.py --output-dir analysis/reconstruction_pipeline/compiler_variant_experiment_002 --generated-root reconstruction/manual_candidates/compiler_variant_experiment_002 --exclude-results-dir analysis/reconstruction_pipeline/compiler_variant_experiment_001 --profile gcc-2.7.2-psx-o2-g0 --comparison-profile gcc-2.8.0-psx-o2-g0 --comparison-profile gcc-2.8.1-psx-o2-g0 --comparison-profile gcc-2.95.2-psx-o2-g0 --max-functions 100 --max-variants 16 --workers 4 --reuse
```

The command runs the constant-materialization audit, compatibility preflight,
historical runtime/toolchain checks, isolated profile staging, strict raw
comparison, and explicit relocation resolution. Historical execution was not
started locally.

The 120 unresolved-relocation/tooling cases were rechecked against existing
objects before any new reconstruction. Explicit address-suffixed identities
resolve 117 cases to zero unresolved records; all 120 remain genuine raw
nonmatches. Only `ChangeTh`, `CdControlB`, and `SsSeqPause` remain unresolved,
one record each, because resident/SDK evidence does not establish a safe
address identity. The resolver change and independent tests are recorded in
`analysis/reconstruction_pipeline/compiler_codegen_investigation_002/constant_relocation_recheck.md`
and `tools/test_relocation_resolution.py`. The 20-object historical
calibration audit now reports zero independent relocation failures; 12 stale
historical relocation counters are retained as report-provenance issues, not
accepted matches. All raw, boundary, SHA-256, and relocation gates remain
strict.

## Compiler variant experiment 002 audit and diagnosis pilot — 2026-12-17

All 272 experiment-002 results were independently audited. The six
strict-potential rows are exactly the two existing regression controls
(`main:MAIN:80104ccc` and `overlay:STAGE05:801dfb9c`) under GCC 2.7.2, 2.8.0,
and 2.8.1. There are zero duplicate identities and zero genuinely new
matching implementations. Five candidate objects are raw-exact only after
resolved relocation comparison, but all five fail SHA-256 equality and are
rejected.

Among the 61 reported nonregressions, one reduced raw mismatches from 2 to 1
(`overlay:STAGE00:801e0998`, `parenthesize-rhs`, GCC 2.7.2); its sequence
similarity was unchanged and it remains nonmatching. The other 60 preserved
the baseline. No row improved instruction-sequence similarity. The 211
reported rejections contain 170 boundary regressions, 33 raw-worse candidate
regressions, and eight controls. Control-excluded comparison against
experiment 001 is recorded in
`analysis/reconstruction_pipeline/compiler_variant_comparison_001/`: experiment
001 had 0/136 raw reductions, while experiment 002 had 6/264, but both had
zero sequence-similarity improvements and zero strict new identities. Bulk
variant generation is therefore suspended.

The 117 previously address-resolved relocation cases were rechecked again;
none is strict raw-exact. The three SDK/BIO names now use an audit-scoped,
independently evidenced resident map: `ChangeTh=MAIN:0x800d66d4` (12-byte BIOS
wrapper), `CdControlB=MAIN:0x800cf14c` (280-byte Psy-Q/Sony library), and
`SsSeqPause=MAIN:0x800c6320` (40-byte Psy-Q/Sony library). Applying this map
leaves all 120 cases nonmatching and produces zero unresolved records; no
function is promoted.

The replacement pilot is
`analysis/reconstruction_pipeline/compiler_codegen_diagnosis_pilot_001/`.
It contains 11 high-confidence, diagnosis-driven source variants and four
separate positive/negative controls. The transformations target observed
pointer lifetime, branch polarity and delay behavior, global width/signedness,
dispatch representation, and repeated field loads. All 15 modern compile/object
checks and all 11 C89 compatibility checks passed; no modern result is treated
as historical verification. Its historical queue is
`analysis/reconstruction_pipeline/compiler_codegen_diagnosis_pilot_001/historical_queue.csv`.
External historical execution is the next required step.

The isolated external WSL command is:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/compiler_codegen_diagnosis_pilot_001/historical_queue.csv --source-root reconstruction/manual_candidates/compiler_codegen_diagnosis_pilot_001 --results-dir analysis/reconstruction_pipeline/historical_runs/compiler_codegen_diagnosis_pilot_001 --workers 4 --reuse --resolve-symbols
```

The verified ledger remains 415 unique functions and all seven pilot-004
sources remain preserved. No source history was rewritten, and no commit or
push was made.

## Compiler diagnosis pilot audit and reusable engine — 2026-12-17

The 44 historical objects from `compiler_codegen_diagnosis_pilot_001` were
independently audited. Thirteen object/profile rows passed strict raw
comparison, independent ELF boundary validation, SHA-256 consistency, and
fully resolved relocation checks. They represent eight unique module/address
identities. The generated pilot keys contained `DEMO`/`demo` spellings at
`0x801db46c`, but the authoritative module identity is canonical `DEMO`; they
were not duplicated. Eight new rows were reconciled into the ledger, raising
the verified count from 415 to 423. The audit found zero pilot SHA failures,
zero unresolved relocations, and zero duplicate object references. Twelve
other profile rows remain boundary failures and were not promoted.

The successful corrections and their original instruction differences are in
`analysis/reconstruction_pipeline/historical_runs/compiler_codegen_diagnosis_pilot_001/diagnosis_corrections.csv`:
global word width (two anchors), branch polarity/delay scheduling (two
anchors, also GCC 2.8.0/2.8.1), global byte width (one unique identity with
two case aliases), signed halfword width (one), and pointer lifetime reuse
(two). Their source corrections, compiler behavior, profiles, and pattern
scope are recorded beside the independent target/candidate hashes.

The five raw-exact/SHA-discrepant experiment-002 objects remain rejected in
`sha_defect_guard.json`. The pilot has zero such discrepancies; the guard
requires independently recomputed SHA-256 values to match the recorded
target and candidate hashes. Raw equality after relocation resolution alone
never promotes a function.

The reusable pattern knowledge base is
`analysis/reconstruction_pipeline/compiler_codegen_pattern_knowledge_base.json`.
The diagnosis engine is `tools/prepare_codegen_diagnosis_pilot.py`; its
applicability inventory is
`analysis/reconstruction_pipeline/historical_runs/compiler_codegen_diagnosis_pilot_001/pattern_applicability.csv`.
The initial token scan found 18 branch-polarity candidates, eight
signed-halfword candidates, two byte-width candidates, two word-width
candidates, and two pointer-lifetime candidates. After the stricter
instruction-difference, single-global, and source-shape gates, the reusable
engine retained only the suitable rows; unsuitable applications are recorded
in the batch-002 classification rather than regenerated.

The next bounded batch is
`analysis/reconstruction_pipeline/compiler_codegen_diagnosis_batch_002/`.
It contains 13 candidates driven only by the validated branch-polarity and
signed-halfword patterns, four independent regression controls, modern
compile/object results for all 17 rows, and a passing C89 compatibility
preflight. The batch is diagnostic and not historically verified. Its
external WSL command is:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/compiler_codegen_diagnosis_batch_002/historical_queue.csv --source-root reconstruction/manual_candidates/compiler_codegen_diagnosis_batch_002 --results-dir analysis/reconstruction_pipeline/historical_runs/compiler_codegen_diagnosis_batch_002 --workers 4 --reuse --resolve-symbols
```

Only 13 candidates met the validated instruction-signature and readable-C
filters; the queue was not padded to 25 with constant-materialization or
unvalidated scheduler hypotheses. Generic bulk variant generation remains
suspended. The seven pilot-004 sources and all previous source history remain
separate and preserved. No commit or push was made.

## Compiler diagnosis batch 002 audit — 2026-12-17

The completed external run returned 52 candidate objects: 13 sources across
the four retained historical profiles. Independent verification found five
raw-exact object/profile rows representing three unique identities:
`main:MAIN:80127f18` under GCC 2.7.2/2.8.0/2.8.1,
`overlay:STAGE08:801dff4c`, and `overlay:STAGE0D:801eeb6c`, both under GCC
2.7.2. All passed exact module/address identity, ELF `FUNC` boundary, raw
instruction equality, independent SHA-256 consistency, and fully resolved
relocation checks. There were no duplicate identities, case aliases,
duplicate object references, SHA failures, or unresolved relocations. The
ledger now contains 426 unique verified functions.

The ten remaining candidates are classified in
`analysis/reconstruction_pipeline/historical_runs/compiler_codegen_diagnosis_batch_002/nonmatching_classification.md`:
five genuine emitted-size boundary failures, one mixed boundary/codegen
case, and four boundary-qualified code-generation mismatches. Section padding
is reported separately and does not explain the short symbols. No tooling
limitation was found. The unsuccessful applications show that branch polarity
is not reusable when global width, jump materialization, register lifetime, or
instruction count also differs; signed-halfword narrowing is not sufficient
when additional globals or call/register scheduling differ.

Compared with diagnosis pilot 001, source-level strict success fell from 8/11
to 3/13 and exact object/profile rows from 13/44 to 5/52. The decrease is
explained by broader family members with larger structural differences, not
by compiler or relocation tooling failures. The reusable application history
is recorded in
`analysis/reconstruction_pipeline/compiler_codegen_pattern_knowledge_base.json`.

The next bounded queue contains two high-confidence cross-module
`DAT_801d2928` signed-halfword extensions. Both sources compile and pass C89
compatibility, but neither is historically verified yet. Its external command
is:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/compiler_codegen_diagnosis_batch_003/historical_queue.csv --source-root reconstruction/manual_candidates/compiler_codegen_diagnosis_batch_003 --results-dir analysis/reconstruction_pipeline/historical_runs/compiler_codegen_diagnosis_batch_003 --workers 4 --reuse --resolve-symbols
```

The seven pilot-004 sources, all previous source versions, and the existing
SHA defect guards remain preserved. No commit or push was made.

## Compiler diagnosis batch 003 audit and broader inventory — 2026-12-17

All eight external objects from `compiler_codegen_diagnosis_batch_003` were
independently audited. Both identities had exact 17-instruction ELF `FUNC`
boundaries, 12 bytes of unrelated section padding, five relocations with all
five resolved, and no SHA or identity defects. Neither matched. GCC 2.7.2,
2.8.0, and 2.8.1 each retain three independent raw differences: branch
polarity (`beq` versus `bne`) and the two swapped `addiu` bodies (`0x130` and
`0x10`). GCC 2.95.2 additionally changes the value path to `v1`, exposing a
register-allocation difference. The `DAT_801d2928` width/address correction
itself succeeded; relocation handling was not the blocker.

The detailed report is
`analysis/reconstruction_pipeline/historical_runs/compiler_codegen_diagnosis_batch_003/batch_report.md`.
No function was promoted; the ledger remains 426 unique functions.

The reusable engine now composes independently diagnosed corrections. Batch
004 tests the signed-halfword correction plus branch-polarity/body-order
correction on the two siblings. It contains two sources, passes modern
compilation and C89 compatibility, and is awaiting external historical
execution. Its queue command is recorded in
`analysis/reconstruction_pipeline/compiler_codegen_diagnosis_batch_004/batch_report.md`:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/compiler_codegen_diagnosis_batch_004/historical_queue.csv --source-root reconstruction/manual_candidates/compiler_codegen_diagnosis_batch_004 --results-dir analysis/reconstruction_pipeline/historical_runs/compiler_codegen_diagnosis_batch_004 --workers 4 --reuse --resolve-symbols
```

The broader remaining inventory is ranked in
`analysis/reconstruction_pipeline/compiler_codegen_diagnosis_inventory_003/`.
It scans 268 readable nonconstant/nontooling candidates and selects 50 across
seven evidence categories: switch/jump-table dispatch, register lifetime,
prototype/argument/return ABI, pointer arithmetic/array indexing,
loop/branch/delay scheduling, global/field width and signedness, and other
evidence-backed code generation. Selection is capped per category and ranks
recurrence, direct token evidence, mismatch count, instruction-count
agreement, source readability, difficulty, and reuse potential. It is an
inventory only; no blind compiler variant generation was resumed.

Infrastructure regression tests passed: Python compilation, relocation
resolution, SHA/boundary auditing, ledger uniqueness, seven pilot-004 source
preservation, modern batch-004 compilation, and C89 compatibility. No commit
or push was made.

## Compiler diagnosis batch 004 audit and switch-dispatch pilot — 2026-12-17

Batch 004 returned eight historical objects. Independent auditing found six
strict exact object/profile rows representing two unique identities:
`overlay:STAGE06:801ddc3c` and `overlay:STAGE0D:801e58e4`. Both have exact
17-instruction/68-byte ELF `FUNC` boundaries, 12 bytes of section padding,
five resolved relocations, equal resolved candidate/target SHA-256 values, and
no duplicate object or case-alias identities. Both were promoted; the ledger
now contains 428 unique functions.

The batch-003/004 comparison is in
`analysis/reconstruction_pipeline/compiler_codegen_diagnosis_batch_004/batch_comparison/`.
It records that the compound signed-halfword, branch-polarity, and body-order
correction removes exactly instruction words 3, 8, and 12 for both identities.
The pattern is now validated for GCC 2.7.2, 2.8.0, and 2.8.1. GCC 2.95.2
retains a separate register-allocation mismatch and is excluded from the
pattern's applicability scope.

The 268-row diagnosis inventory is a filtered subset of the remaining eligible
functions: readable candidate sources were excluded when already verified,
queued, constant-materialization-only, unresolved-relocation-only, or lacking
bounded instruction evidence. Its switch/jump-table recurrence count of 182
was independently classified. All 182 target sequences use `jalr` through an
indexed four-byte table; none is a compiler-generated `jr` switch table. The
rows split into 173 direct indexed callback tables and 9 state-machine-like
dispatches where object-field work or a conditional follows the selected
handler. All 182 expose a target table address versus a scalar/zero-base
candidate representation; this is recorded as address/type evidence, never
silently normalized.

The bounded pilot is
`analysis/reconstruction_pipeline/compiler_switch_dispatch_pilot_001/`.
It contains 25 readable candidates with a mechanical evidence-backed
correction from scalar byte declarations to code-pointer arrays. Modern
compilation produced 25/25 objects; the modern compiler tail-call schedules
these void callbacks differently, so no modern result is treated as a match.
The pilot passes C89 compatibility and is ready for external historical
execution only. The seven pilot-004 sources remain unchanged and preserved.

## Switch-dispatch pilot audit and bounded follow-up — 2026-12-17

`compiler_switch_dispatch_pilot_001` was independently audited in
`historical_runs/compiler_switch_dispatch_pilot_001/independent_sha_boundary_audit.csv`
and `provenance_identity_audit.csv`. All 100 profile/object rows were present;
25 were strict raw exact, all under GCC 2.7.2. The audit found no identity,
SHA-256, relocation, provenance, queue-duplicate, or verified-ledger-duplicate
failures. The 25 exact rows represent 25 unique identities; reconciliation
added only 9 new ledger rows because 16 identities were already verified.

The profile status discrepancy is intentional and documented: each profile
CSV retains canonical `nonmatching`, while the aggregate raw lane counts GCC
2.7.2's `exact_with_resolved_relocations` rows as `profile-raw-matching`.
Canonical status is not inferred from raw equality.

The audit identifies GCC 2.7.2 as the only tested profile reproducing all 25
indexed `jalr` dispatch sequences. GCC 2.8.0, 2.8.1, and 2.95.2 remain
compile-ready but strict nonmatching on this source shape.

The reusable typed-array pattern is formalized in
`config/reconstruction_patterns.json`; its guard is implemented in
`tools/prepare_switch_dispatch_pilot.py`. The metadata-only dynamic inventory
is `compiler_switch_dispatch_batch_002/remaining_dispatch_analysis.csv` and
`.json`: 157 rows remain after the pilot (155 unique identities), including
148 direct callback tables, 9 state-machine dispatches, and 12 rows without a
complete mechanical correction. Only direct callback tables passed selection.

The isolated follow-up has 100 new, unverified, correction-eligible sources in
`compiler_switch_dispatch_batch_002/historical_queue.csv`. All 100 pass the
C89 historical compatibility preflight and modern compilation, but none is a
modern exact match. No external historical compiler was invoked here; the
bounded queue and its exact command are ready for the next external historical
compilation step:

```text
python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/compiler_switch_dispatch_batch_002/historical_queue.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/compiler_switch_dispatch_batch_002 --workers 4 --reuse --resolve-symbols
```

The initial local attempt was blocked by host seccomp with `SIGSYS` on compat
syscall 384 and preserved the queue. A completed historical run is now
available in the isolated batch-002 results directory; its 400 objects were
independently audited and promoted below. The runtime blocker remains relevant
to fresh reruns, but it does not invalidate the completed artifacts.

## Switch-dispatch batch-002 audit and 500-function milestone — 2026-12-17

The completed `compiler_switch_dispatch_batch_002` run was independently
audited across all 400 historical objects. The 100 GCC 2.7.2 observations
were strict raw exact; the 300 observations from GCC 2.8.0, 2.8.1, and 2.95.2
were strict nonmatches. All exact objects passed module/address identity,
exact ELF `FUNC` boundaries, original instruction-byte comparison,
independent SHA-256 checks, fully resolved relocations, source provenance, and
alias-safe ledger checks. No audit failures were found.

Exactly 100 new identities were promoted. None was previously verified in the
batch, and the ledger now contains 537 unique identities. No strict candidate
match was rejected; the 300 nonmatching profile observations remain negative
compiler evidence. GCC 2.7.2 remains the exclusive matching historical
profile for this dispatch pattern.

The automated typed function-pointer correction achieved 100/100 strict raw
success on selected sources, with zero selected false-positive recognitions.
It remains limited to direct `jalr`/`lw`/`sll(index,2)` callback tails with an
eight-bit selector, four-byte table elements, and a `void (*)(void)` callback.
It excludes state-machine post-dispatch work, `jr` switch tables, unresolved
addresses, and incompatible callback signatures. The 182-row inventory and
false-positive guards remain in the dynamic dispatch analysis.

The 500-function milestone report is
`analysis/reconstruction_pipeline/milestones/compiler_switch_dispatch_500_milestone.md`
with machine-readable `.json` evidence. Existing pilot reports, source
versions, SHA defect guards, and prior ledger identities remain preserved.

## Broad opportunity investigation — 2026-12-18

The refreshed dynamic inventory covers all 3,816 remaining eligible
identities: 3,196 untouched and 620 previously attempted. It identifies 149
tooling-limited/unverifiable rows, 247 attempted rows with boundary evidence
problems, and a separate 92-identity structural-family opportunity set. The
92 are a planning set only: 24 untouched two-overlay twins and 68 untouched
members of recurring object-management, animation, movement, and collision
families. No bulk source batch or historical queue was created under the
current accuracy hold. Details are in
`analysis/reconstruction_pipeline/broad_opportunity_inventory_001.md`.

The first bounded follow-up is F0210, with two untouched overlay twins:
`overlay:STAGE03:801db478` and `overlay:STAGE0B:801dba34`. Their
assembly-guided C sources pass C89 compatibility and compile/assemble in the
modern lane. Modern GCC tail-calls `FUN_801049c0` and conditionally allocates
the frame; the target saves `s0/ra` at entry and uses a shared epilogue. This
is retained as historically plausible backend evidence. Its isolated queue is
`analysis/reconstruction_pipeline/compiler_codegen_broad_family_batch_001/historical_queue.csv`;
the completed four-profile run independently audited both functions as strict
raw-exact under GCC 2.7.2 with resolved relocations, and both identities are
preserved in the verified ledger.

## Broad family campaign 001 failure audit — 2026-12-18

The 90-function broad-family queue completed across GCC 2.7.2, 2.8.0, 2.8.1,
and 2.95.2: all 360 objects compiled and assembled, with zero canonical or
strict raw matches. The independent object audit found 90/90 unique queue
identities, 360/360 audited objects, 268 ELF-boundary failures, 92
boundary-qualified objects, zero target-extraction failures, zero SHA-256
failures, zero relocation failures, zero unresolved relocations, and zero
duplicate object references. The ledger remains at 546 verified identities.

The structural-twin group is 22 functions/88 objects, with 28
boundary-qualified objects and mean 9.659 raw mismatches. The recurring family
group is 68 functions/272 objects, with 64 boundary-qualified objects and mean
42.184 raw mismatches. The full per-object classification and closest-ten
analysis are preserved in
`analysis/reconstruction_pipeline/historical_runs/compiler_codegen_broad_family_campaign_001/failure_investigation/`.

The closest ten candidates repeat a concrete constant-materialization
discrepancy: target `ori reg,zero,const` versus candidate `li`/`addiu
reg,zero,const`; relocation and hash evidence is clean. The bulk source
generator also normalized helper names to `func_0x...`, used generic old-style
extern declarations, and omitted the typed/evaluation-order discipline used by
the successful F0210 pilot. Structural-family membership is not treated as
source equivalence.

Bulk reconstruction is suspended. A bounded correction queue contains only
the ten closest identities (F0051, F0372, F0559, F0505), changing only the
implicated literal spellings to explicit unsigned integer constants. It passes
C89 compatibility and modern compilation 10/10; it has not been historically
verified or promoted. Its exact external command is recorded in the campaign
status report.

## Broad family correction 001 closeout — 2026-12-18

Correction 001 is closed as a negative experiment. Its 40 historical objects
across four profiles produced zero strict raw matches, 26 boundary failures,
and 14 boundary-qualified nonmatches. All compile/object, SHA-256, and
relocation checks passed. The corrected and previous objects have identical
candidate and resolved SHA-256 values for all 40 objects, identical
instruction counts, and 188 total raw mismatches before and after. Further
constant-materialization variants are suspended unless new evidence emerges.
The complete comparison is in
`analysis/reconstruction_pipeline/historical_runs/compiler_codegen_broad_family_campaign_001_correction_001/negative_experiment_closeout/`.

## Verified reconstruction retrospective and pilot — 2026-12-18

The retrospective covers all 547 verified identities after promoting
`main:MAIN:80113dfc`. Its independent audit passed module/address provenance,
ELF boundary, relocation, SHA-256, source provenance, and ledger uniqueness;
the identity is strict raw-exact under GCC 2.7.2 PSX `-O2 -G0` using the
fixed-stride byte-pool scan mechanism. The retrospective records original
instruction/branch/call complexity, source methods, profile distribution,
family/subsystem membership, field widths/offsets, global references, and
mechanism success rates in
`analysis/reconstruction_pipeline/verified_reconstruction_retrospective_001/`.
The ranking excludes ledger identities, prior historical artifacts, and active
queues. It prioritizes low-complexity direct semantics, call-free/simple
control flow, and independently proven mechanisms; structural similarity is
only a minor anchor signal.

Pilot 001 closed with one strict raw-exact identity, 24 boundary failures, and
11 boundary-qualified nonmatching objects among the other eight identities.
The instruction-count investigation found that prototypes, signedness,
evaluation order, register lifetimes, delay-slot scheduling, and historical
optimizer behavior matter more than short counts alone. The closeout is in
`analysis/reconstruction_pipeline/historical_runs/verified_retrospective_pilot_001/pilot_closeout.md`.

Pilot 002 contained five new, independently reconstructable animation
candidates grouped by the F0089 typed-object initializer and typed byte-lookup
initializer mechanisms. All passed historical C89 compatibility and modern
compilation. Its queue was
`analysis/reconstruction_pipeline/historical_verification_queue_verified_retrospective_pilot_002.csv`.

## Verified retrospective pilot 002 forensic closeout — 2026-12-18

Pilot 002 historical execution is complete and closed as a negative
experiment. Its independent audit covers 20 objects from five identities
across GCC 2.7.2, 2.8.0, 2.8.1, and 2.95.2. All 20 compiled and assembled;
all are nonmatching, with zero strict raw or canonical matches. There are 20
boundary failures, zero SHA-256 failures, zero relocation failures, zero
unresolved relocations, and zero source-provenance or dependency-hash
failures. The total is 540 raw mismatches.

The F0089 pair diverges first at instruction 4: GCC 2.7.2 emits 28 versus the
29-instruction target, while the other profiles emit 26. The typed STAGE05
initializers diverge at instruction 0, emit two extra instructions, and use a
larger frame because the source temporary remains live across the helper call.
The F0089 pair is the only mechanism approved for one bounded diagnosis-driven
correction. That bounded correction was executed separately; typed
animation-initializer variants remain suspended.

Detailed evidence is in
`analysis/reconstruction_pipeline/historical_runs/verified_retrospective_pilot_002/pilot_002_closeout.md` and
`pilot_002_forensic_audit.csv`. The ledger remains 547 unique verified
identities. Compiler matrix, integration gate, and ledger integrity checks
pass.

## F0089 correction 001 closeout — 2026-12-18

One corrected source per F0089 function was compiled across all four historical
profiles. The correction preserved the original candidates and changed only
the evidence-supported constant lifetimes, offset-0x52 byte width, and source
order needed for the helper-call delay slot. All 8 objects compiled and
assembled; there were zero strict raw or canonical matches. GCC 2.7.2 emitted
the exact 29-instruction boundary for both overlays, with the target delay-slot
store and four remaining `ori` versus `li/addiu` raw mismatches per object.
The other profiles remained one instruction short. The independent audit found
2 boundary-qualified nonmatches, 6 boundary failures, zero SHA-256 failures,
zero relocation failures, and zero unresolved relocations. Raw mismatches fell
from 198 to 70 across the preserved baseline comparison.

The remaining materialization difference is treated as compiler/backend
behavior, not a justified C expression correction. Further F0089 variants are
suspended unless new evidence emerges. Details are in
`analysis/reconstruction_pipeline/historical_runs/verified_retrospective_pilot_002_correction_001/f0089_correction_closeout.md`.

## Verified-mechanism inventory pilot 001 — 2026-12-18

The F0089 partial-success mechanisms for persistent register lifetime,
byte-width field access, evaluation order, and call delay-slot store scheduling
are documented in `docs/engine_compiler_knowledge_base.md`. F0089 variants,
constant-materialization variants, and the three STAGE05 typed animation
initializers remain suspended.

The bounded follow-up queue is
`analysis/reconstruction_pipeline/historical_verification_queue_verified_mechanism_inventory_pilot_001.csv`.
It contains 14 source-free identities grouped into structural twins and direct
byte/global helpers. All 14 compiled under the modern lane and all four
historical profiles, producing 56 objects. No strict raw or canonical match
was found. The independent audit found 34 boundary failures and 22
boundary-qualified nonmatches, with zero SHA, relocation, unresolved
relocation, provenance, or duplicate-object failures. No identity was
promoted; the historical ledger remains 547 unique module/address identities.

The selection and closeout are recorded in
`analysis/reconstruction_pipeline/verified_mechanism_inventory_pilot_001/`.
The 22 qualified objects do not share one correction justified by
instruction-level evidence, so no correction queue or speculative source
variant was opened from this pilot.

## Historical compiler and assembler fidelity investigation 001 — 2026-12-18

Bulk reconstruction is suspended. The bounded investigation compared recorded
GCC assembly, MASPSX output, final GNU-as objects, and target assembly for one
raw-exact positive control and one boundary-qualified one-word nonmatch. It
also replayed both GCC assembly outputs through MASPSX 2.56, 2.77, and 2.86;
all six replays succeeded and reproduced their recorded object bytes. Focused
MASPSX tests passed 86/86.

The near-match's five architectural NOPs originate in MASPSX hazard/delay-slot
processing. Its sole qualified raw mismatch (`ori` target versus compiler
`li`/GNU-as `addiu`) is already present in GCC assembly and is unchanged by
MASPSX version. Register allocation, frame shape, evaluation order, and call
scheduling remain pre-MASPSX GCC/source phenomena. GNU-as and MASPSX profile
changes are not supported as corrections by this evidence.

The full report is
`analysis/reconstruction_pipeline/compiler_fidelity_investigation_001/compiler_fidelity_report.md`;
the control manifest and machine-readable stage audit are in the same
directory. No profiles, verification scripts, sources, or the 547-row ledger
were changed.
## Subsystem-oriented engine recovery 001 — 2026-12-18

The historical compiler fidelity investigation is closed and preserved under
`analysis/reconstruction_pipeline/compiler_fidelity_investigation_001/` and in
the compiler knowledge base. Compiler profiles, the verification pipeline, and
the 547-row verified ledger remain unchanged.

Count-driven reconstruction campaigns are suspended. The active recovery pass
is subsystem-oriented, beginning with object allocation/lifecycle and its
high-confidence STAGE00 player-object ownership branch. The dependency map and
actionable plan are in
`analysis/subsystem_engine_recovery_001/recovery_plan.md`, with row-level
machine-readable evidence in `dependency_map.csv`.

The first static result is that `STAGE00:801d81b4` indexes pool-B dispatch via
`0x8015222c`, while the preserved main-image words at that address are
data-like (`0x005e005f`, `0x005f0060`, and similar), not function pointers.
Existing runtime observation saw the same values while idle. The type-2 handler
and table-registration path therefore remain unresolved; `MAIN:80116574` is a
candidate only, not a promoted association.

Subsystem priorities are now: object allocation/lifecycle and player ownership;
player input publication and scheduler linkage; animation table/command
semantics; movement/collision ownership; STAGE00 state-table execution; and
resident-to-overlay callback registration. Runtime-confirmed observations are
kept separate from static hypotheses. No reconstruction queue was opened and
no source or profile was modified.

The resident player identity is now independently supported by DuckStation
call-stack evidence and the original MAIN disassembly: base `0x8015e23c`,
dispatcher `0x8010c184`, and a 65-entry state-handler table at `0x80138914`
ending before `0x80138a18`. The Pool-B constructor/global chain is preserved as
a separate object/target/lifecycle branch and is no longer labeled as the
canonical resident player record. Static state-table artifacts are in
`analysis/subsystem_engine_recovery_001/`; no source, compiler profile, or
verification queue was changed.

## 2026-12-20 continuation checkpoint

Fresh untouched subsystem pilot 005 was independently audited today. All 80
historical objects reached comparison; zero strict matches were promoted. The
audit found 66 boundary/emitted-count failures and 14 boundary-valid raw
nonmatches, with no SHA, relocation, unresolved-relocation, duplicate,
compile, or object-tool failures. The verified ledger remains at 567 unique
identities, and all pilot-005 sources, reports, and attempt histories are
preserved.

The main bottlenecks are now explicit: historical constant materialization
(`ori` versus `addiu`), source branch polarity/local helper layout, prototype
and argument-register order, lifecycle/timer control-flow shape, and unresolved
signed fixed-point/child-link field semantics. These findings are recorded in
`analysis/reconstruction_pipeline/historical_runs/subsystem_fresh_untouched_005/independent_audit_report.md`
and `mismatch_classification.csv`.

Recommended starting point for the next session: static diagnosis of F0038,
F0483, F0231, and F0211 using their exact raw mismatch words and target
assembly. Do not reopen compiler-materialization experiments or create another
historical queue until a source-level correction is independently justified and
the three-attempt rule permits it. No new reconstruction batch was prepared or
executed today.
