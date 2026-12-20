# Engine and compiler reconstruction knowledge base

Updated: 2026-12-17

## UNVERIFIABLE audit and relocation-resolution calibration

The 196-function UNVERIFIABLE inventory was reclassified from existing
historical artifacts without copying target bytes or changing strict matching.
There are 43 identities with at least one boundary-qualified raw-exact object
after explicit address-suffix resolution, 123 with an ELF `FUNC` boundary gap,
25 genuine instruction nonmatches after resolution, three with unresolved
external symbols, and two tooling-limited identities. The bounded recheck queue
is `analysis/reconstruction_pipeline/unverifiable_audit_001/historical_verification_queue_unverifiable_resolver_recheck_001.csv`.

The relocation resolver must recognize both `DAT_801xxxxx` and
`func_0x801xxxxx`/`FUN_0x801xxxxx` symbol spellings. `R_MIPS_26` local and
resident call records are address-resolvable only when the symbol spelling or
an explicit manifest map supplies the address. Overlay addresses are always
qualified by module; the common overlay load base does not identify a symbol.

The UNVERIFIABLE artifacts contain 964 `R_MIPS_26`, 412 `R_MIPS_HI16`, and 412
`R_MIPS_LO16` records. There are 412 HI16/LO16 pairs and 46 artifacts with
nonzero relocation addends. No resolver-recovered exact artifact has a nonzero
addend, so the current zero-addend HI16/LO16 behavior is evidence-backed only
for that bounded queue. Do not generalize it to nonzero addends until paired
addend handling is tested against exact anchors and preserved nonmatches.

ELF `.text` section size includes alignment padding and is not a function
boundary. In this audit, 708 artifacts had 4/8/12 bytes beyond their `FUNC`
symbol, while 123 identities still had a `FUNC` size mismatch against the
target instruction count. Padding may be excluded only after the symbol size
itself is boundary-qualified.

The independent completed-queue control remains healthy after the resolver
change: subsystem-simple-object-005 audited 400 objects with 100 exact, 300
nonmatching, and zero identity, boundary, SHA-256, relocation, or unresolved
relocation failures. This supports using address resolution as a stronger raw
check, not as a relaxed match criterion.

Family search against the remaining inventory found 23 groups with a verified
anchor, covering 90 eligible members. Twenty-two groups are complete. F0001 is
the only exact verified family with a remaining sibling:
`overlay:STAGE0D:801f64d4`, which stays deferred because its one resolved call
word differs. The bounded resolver queue has ten members in structural families
F0042 (2), F0122 (4), F0440 (2), and F0587 (2); the other 33 have no family
metadata and must not inherit a source model by name alone. This gives a
reusable-family opportunity count without treating structural similarity as a
match.

This is the reusable reference for assembly-guided C reconstruction. It keeps
source-model knowledge separate from compiler and comparison-tool evidence.

## Batch 004–007 audit

The completed historical run contains 100 functions × 4 profiles = 400
compile-ready profile/function rows. Its measured wall time was 81.409669 s,
or 1.228355 functions/s across the four-profile queue. The raw audit covered
all 400 object comparisons.

| raw/canonical classification | rows | interpretation |
| --- | ---: | --- |
| exact canonical and raw | 6 | two functions, exact in three older profiles |
| raw exact, canonical only | 18 | five functions; bytes agree, normalized-text representation does not |
| genuine instruction mismatch | 151 | no relocation field explains the difference |
| genuine instruction mismatch with relocations | 225 | instruction differences remain after reported relocation fields are masked |

No row was classified as a trailing-NOP-only or function-boundary discrepancy.
The five raw-exact/canonical-only functions are `STAGE05:801e77d0`,
`STAGE06:801e18b0`, `STAGE0C:801e8520`, `STAGE03:801e3b1c`, and
`STAGE0D:801df25c`. Only the first three are also modern raw-exact. Thus the
400-row evidence reproduces three modern raw-exact historical canonical
nonmatches, not four; the fourth count is not present in this submitted
batch's modern status rows. This distinction is retained rather than forcing
the count to agree with an earlier summary.

The six exact rows are three-profile repetitions of:

- `overlay:STAGE05:801dfb9c`
- `main:MAIN:80104ccc`

`gcc-2.7.2`, `gcc-2.8.0`, and `gcc-2.8.1` agree on both. `gcc-2.95.2`
compiles both but changes register allocation and/or scheduling, so a
profile-specific match is not evidence that every historical profile must
match.

## Reusable source-model findings

- The F0365 family reads an unsigned byte at `+0x33`, masks bit `0x80`, and
  writes byte fields at `+1` and `+2`. A C `bool` temporary lets modern GCC
  select a signed-byte load and a `bgez` shape; the target uses `lbu`, `andi`,
  and `bne`. The byte width is necessary but not sufficient: expression form
  and branch polarity still control the generated schedule.
- The F0537 family increments the byte at `+0x5f`, tests the old value's
  `0x20` bit, and updates the signed/int field at `+0x10`. The target uses a
  single branch with its arithmetic in the delay slot and one shared store.
  A straightforward C `if/else` commonly creates two return paths and two
  stores under modern GCC. Preserve the old-value test and seek a source form
  that leaves one merge/store point before changing types again.
- F0061 countdown functions use an unsigned byte at `+0x50` (one member uses
  `+0x45`). The target reloads the byte on the decrement path, uses explicit
  branch delay slots, and returns the zero/nonzero result through `v0`. An
  equivalent C countdown can still produce a different load count or branch
  polarity; do not classify the remaining difference as a signedness error
  without checking the complete sequence.
- F0647 writes `+0x56` or `+0x57` through the object pointer at `+0x4c`, based
  on a flag at `+0x25`. The pointer and parameter byte widths describe the
  structure correctly, but modern register allocation remains a separate
  problem.
- F0047 combines a byte state field with byte flags. The family layout is
  stable across modules; the remaining differences are primarily condition
  lowering and register reuse, not evidence for separate object layouts.
- Global-byte and global-table helpers are sensitive to both declaration type
  and address materialization. `volatile` preserves the access but can add
  sign-extension or extra narrowing. `-G0` keeps globals out of the small-data
  path; unresolved or relocated absolute addresses must remain visible in the
  raw lane.
- The indexed halfword helper at `STAGE0A:801df478` uses a byte selector and
  two adjacent halfwords. The table layout is a two-element halfword pair,
  but C array indexing must be checked against the target's byte/element scale
  before changing the object model.
- Calls and ABI shape matter independently of source semantics. The target for
  `main:800fd100` allocates a 24-byte frame, saves `ra`, and puts the second
  argument in the call delay slot. Modern GCC tail-call optimizes the direct
  wrapper even with typed arguments. This is a compiler/backend limitation for
  that source shape, not permission to add artificial observable work.
- `STAGE05:801d939c` proves the same point: the target saves `ra` and places
  the byte store in the `jal` delay slot, while modern GCC preserves `a0` in a
  saved register and performs the store after the call. A prototype correction
  alone does not reproduce the historical scheduler.
- Absolute-value/shift helpers such as `STAGE05:801e8200` and linked indexed
  writes such as `STAGE0A:801dfa44` are useful structure probes, but their
  current source edits did not improve the modern match and are deferred.

## Compiler and scheduling evidence

All pinned historical profiles use `-O2 -G0`, PSX O32 defaults, and maspsx
assembly compatibility. The modern compatibility lane uses GCC 12.4.0 with
MIPS1, O32, no abicalls/PIC, `-G0`, `-O2`, and the preserved no-builtin/no-stack
protector settings. The profile spread shows that backend generation differs
even with the same optimization level: the three older profiles agree on two
functions while 2.95.2 does not. Recurring differences include:

1. sibling/tail-call elimination versus a historical saved-`ra` frame;
2. branch polarity and whether a useful arithmetic/store operation occupies a
   delay slot;
3. early versus late byte reloads and sign-extension; and
4. temporary register choice (`v0`/`v1` versus argument registers) around
   calls, globals, and merged branches.

These patterns are evidence for staged compiler-specific correction. They are
not a reason to relax raw matching or to insert assembly-only C constructs.

## Compiler investigation 002: controlled source-form evidence

The independent audit of `object_animation_type_correction_001` covered eight
objects from two identities and four profiles. It promoted zero functions:
all eight had SHA-256 and relocation agreement, but every object had genuine
raw mismatches; only one row was boundary-qualified. The exact audit is kept
under `historical_runs/object_animation_type_correction_001/`.

The 415-function ledger is the positive-control baseline. A GCC 2.7.2 scan of
the remaining inventory, deduplicated by `(module, virtual address)`, found
821 nonverified identities: 445 constant-materialization candidates, 61
branch-delay candidates, 24 call-delay candidates, 269 general code-generation
cases, 20 with insufficient token evidence, and two local-branch relocation
cases. Constant-only and local-branch cases receive no source-correction
credit. The full ranking is in
`analysis/reconstruction_pipeline/compiler_codegen_investigation_002/`.

Five modern GCC 12.4.0 literal/store forms all emitted `li` rather than the
target `ori`, so changing unsigned literal spelling alone is not a validated
correction. Four bounded source experiments then isolated call delay-slot
ordering, linked-loop counter lifetime, and the F0537 old-phase/next-phase
schedule. They all compile under the historical C89 preflight but remain
modern nonmatches: modern GCC tail-call eliminates the call wrapper and keeps
the F0537 position load ahead of the phase store. This is evidence of a
historical backend/scheduler difference, not permission to add volatile or
artificial observable operations.

The four hypotheses are isolated in
`historical_verification_queue_compiler_codegen_pilot_001.csv`; external GCC
2.7.2 execution is required before any source or ledger promotion. The
verified anchors and all previous source versions remain unchanged.

## Compiler variant testing and constant-materialization audit

The 16 objects from `compiler_codegen_pilot_001` were independently audited:
zero strict matches were promoted, all 16 had SHA-256 and relocation
agreement, 15 had qualified ELF `FUNC` boundaries, and one GCC 2.95.2 loop
object failed the boundary check. The audit report is retained with the
historical run and does not alter the 415-function ledger.

The 445 GCC 2.7.2 constant-materialization identities were rechecked against
existing compiled objects and raw reports before source edits. Of the 445,
435 had usable artifacts: 315 were genuine raw encoding differences after
relocation checks, and 120 were unresolved-relocation/tooling cases. Ten had
no reusable compiled artifact. No case was treated as solved by `li`, `lui`,
`ori`, or `addiu` spelling. In particular, GNU/MASPSX `li` expansion to a
signed-immediate `addiu` is a genuine word difference when the target word is
`ori`; pseudo-instruction display alone cannot change the raw verdict.

The audit files are under
`analysis/reconstruction_pipeline/compiler_codegen_investigation_002/`.

An automated variant runner is now available as
`tools/run_compiler_variant_experiment.py`. It selects at most 20 existing
nonverified GCC 2.7.2 near matches with one to five raw differences and
independently qualified ELF `FUNC` boundaries. It generates at most 16
deduplicated, conservative source variants per function, fingerprints sources,
headers, compiler, assembler, MASPSX, flags, and profile, compiles in isolated
work directories, scores instruction similarity, rejects regressions, and
requires strict raw equality, matching SHA-256, resolved relocations, and a
qualified boundary before marking a potential match. The prepared pilot has
20 functions and 34 unique variants, including 19 branch-delay and one
call-delay candidate.

This runner is experimental infrastructure only. It never modifies original
C sources or promotes ledger rows automatically.

## PSXDecomp ecosystem assessment

The repository already adopts PSXDecomp 0.7.2 metadata/procedure conventions.
The local tool cache contains `splat`, `spimdisasm`, and the pinned `maspsx`
checkout; substantial upstream runtime code is not vendored. `maspsx` is
already used by every historical profile. `splat` and `spimdisasm` can help
validate section/function boundaries, labels, and disassembly presentation,
but they do not solve source-level register allocation or old-GCC scheduling.

The existing strict lanes remain the right authority: the canonical matcher
normalizes presentation-only syntax, while `tools/psx_raw.py` compares object
words and masks only explicitly reported relocations. PSXDecomp-derived
boundary/metadata checks should be added only when they produce independent
evidence; its tools must not replace the raw-byte requirement or turn a
canonical-only match into a verified function.

## Correction-batch outcome

Twenty representative functions were independently recompiled after targeted
type, field, global, signedness, and call-shape edits. All 20 compiled, but
0/20 became canonical or raw exact. The detailed before/after record is
`analysis/reconstruction_pipeline/manual_correction_batch_008_audit.csv`.
The two additional exploratory source edits not selected for this 20-function
queue (`STAGE05:801e5770` and `STAGE0A:801dfa44`) remain held and are not
claimed as verified corrections.

The result narrows the next effort: resolve structure/prototype/layout facts
first, then test one scheduling-sensitive source form at a time. Defer a
source after a small number of evidence-backed attempts when the only change
is compiler allocation or delay-slot behavior.

## Correction import and failure classification

The external `correction_004_007` run produced 20 rows per profile, 18
compile-ready rows per profile, zero matches, and no object failures. The old
import summary incorrectly reported four profile failures because it treated
any source compile failure as a profile failure. The corrected classification
is:

- 0 profile failures;
- 8 source-compile failures, two per profile;
- 2 unique failing sources: `overlay:STAGE07:801dcdf4` and
  `overlay:STAGE0D:801f2dac`; and
- 18/20 source rows compile-ready under every profile.

All eight compiler logs report the same C89 parse error: `position` was
declared after executable statements. The source was corrected by moving that
declaration to the function block. Modern compilation then succeeds for both
sources. This was a queue/source classification issue, not evidence against
any historical compiler profile.

The corrected import is recorded in
`historical_runs/correction_004_007/historical_import.json` and
`historical_verification_queue_correction_004_007_completed.csv`.

## Compiler fingerprint and subsystem strategy

Across batches 002, 003, and 004–007 there are 19 unique historically
verified functions: five resident (`MAIN`) and fourteen overlay functions.
The 17 functions from batches 002–003 match under all four profiles. The two
additional batch-004 functions (`STAGE05:801dfb9c` and `MAIN:80104ccc`) match
under 2.7.2, 2.8.0, and 2.8.1 but not 2.95.2. Thus the evidence identifies a
2.7.2–2.8.1-compatible compiler family more strongly than it identifies one
exact release; 2.95.2 is a meaningful backend counterexample, not a failed
profile.

Existing pilot variation experiments are also informative. On the same
10-function pilot, `-O1`, `-O3`, `-G8`, expanded division, and the alternate
aspsx 2.77 lane each remained at 5/10 canonical matches. The historical
profiles use `-O2 -G0`, PSX O32 conventions, and maspsx/aspsx compatibility.
The unchanged `-G8` result and the target's absolute global materialization
support retaining `-G0` as the working small-data assumption. The experiments
do not establish the exact original optimizer release.
The machine-readable evidence summary is
`analysis/reconstruction_pipeline/compiler_fingerprint_summary.json`.

The calibrated target patterns are:

- Resident movement/physics code at `MAIN:80104ccc` uses a stable O32
  argument in `a0`, temporaries in `v0`/`v1`, and a store in the return delay
  slot. Older profiles agree exactly; 2.95.2 changes register assignment and
  store scheduling.
- Overlay object-copy code at `STAGE05:801dfb9c` uses a null check and two
  linked-object field copies. Older profiles agree on the same delay-slot
  schedule, while 2.95.2 changes only the temporary register on the second
  copy. This is a useful overlay-side compiler sample.
- The F0536/F0537 pairs at corresponding STAGE07/STAGE0D addresses share
  object offsets and control-flow shapes. This is strong family/subsystem
  evidence, but not proof that the overlays were built from one translation
  unit. Translation-unit boundaries remain unresolved without compiler/debug
  metadata; address proximity, call graphs, globals, and repeated layouts are
  the available evidence.

Repeated cross-reference fields support a shared object model:

| field/evidence | current interpretation | confidence |
| --- | --- | --- |
| `+0x4c` pointer to linked object | object relationship/reference | high |
| `+0x50`, `+0x45` byte countdowns | timers/counters, unsigned byte access | high |
| `+0x5f` byte phase | animation/movement phase state | medium-high |
| `+0x33`, `+0x25` byte flags | state/behavior flags | high |
| `+0x10`, `+0x18`, `+0x20` words | movement/physics quantities | medium-high |
| `+0xe`, `+0x12` halfwords | animation/table-selected coordinates | medium |
| `DAT_801e1e54`, `DAT_8015c978` | module/global tables or state arrays | medium |

The next reverse-engineering pass therefore starts with object management,
movement/physics, and animation cross-references. It will infer declarations
and prototypes from all readers/writers before attempting another large source
batch. A plausible C type remains provisional until its load width, sign
extension, register lifetime, and call/delay-slot behavior agree with several
related functions.

## Relocation-aware raw comparison

`tools/psx_raw.py` retains the strict default: only explicit relocation fields
are masked, unresolved relocations remain visible, and all non-relocation
words must agree. It now also has an opt-in `--resolve-symbols` mode. That
mode resolves symbols from an optional `symbols` map in the raw manifest or
from address-suffixed symbols such as `DAT_801b29a1`, applies the known MIPS
absolute relocation encoding, and compares the resulting word against the
actual target word. Unsupported or unresolved relocation forms remain masked
and are reported rather than guessed. `reconstruct_pipeline.py` and
`run_historical_queue.py` expose the same opt-in switch.

This separates address resolution from byte-exactness: resolution can turn a
relocation into a fully checked word, but it cannot make an instruction,
function boundary, or schedule mismatch pass.

## Controlled historical experiment set

The five-row queue
`historical_verification_queue_compiler_experiments_001.csv` contains:

1. `STAGE05:801dfb9c`, an overlay historical calibration sample;
2. `MAIN:80104ccc`, a resident historical calibration sample;
3. `STAGE07:801dcdf4`, the C89-fixed F0537 scheduling experiment;
4. `STAGE0D:801f2dac`, its cross-module family companion; and
5. `STAGE05:801d939c`, the call/ABI and delay-slot experiment.

The first two are preserved verified matches in the older profiles. The last
three are controlled experiments, not promoted reconstructions. No new bulk
batch is authorized while this queue and the subsystem/type evidence are being
reviewed.

The paired modern run compiled all five in 0.809159 s at 6.179256 functions/s
and matched 0/5. The target/candidate instruction counts were 12/12 for the
overlay calibration sample, 13/12 for the resident calibration sample, 11/12
for each F0537 member, and 9/11 for the call/ABI sample. This confirms that
historical verification is measuring compiler-era code generation rather than
merely repairing modern GCC source syntax.

The relocation resolver was exercised on `STAGE0D:801f4dd4` and resolved both
address-suffixed global relocations. Four instruction mismatches remained,
which is the expected strict outcome; the test report is
`analysis/reconstruction_pipeline/relocation_resolution_test.json`.

## Compiler experiment findings

The five-function external calibration run completed 20/20 profile
compilations in 6.89379 seconds (0.725290 functions/s). It produced two
historical matches under GCC 2.7.2/2.8.0/2.8.1 and zero under GCC 2.95.2.
The detailed audit is
`analysis/reconstruction_pipeline/compiler_experiments_001_codegen_audit.md`.

Re-running the same 20 objects with relocation resolution disabled and enabled
produced 6 exact and 14 nonmatching rows in both modes. Resolution changed no
pass/fail status; it reduced four call-relocation mismatch counts by one each
and left no unresolved relocation after address-suffix resolution. This
confirms that the relocation workflow is strengthening comparison rather than
creating matches.

The two historical calibrators provide release-specific fingerprints:

- `STAGE05:801dfb9c` matches the target's linked-object copy sequence under
  2.7.2/2.8.0/2.8.1. GCC 2.95.2 changes the register used for the second
  halfword/word copy, with the same offsets and operation order.
- `MAIN:80104ccc` matches the target's movement/physics load, subtract, store,
  and return-delay schedule under the older three profiles. GCC 2.95.2
  reschedules the loads and stores and reallocates values among `a1`, `a2`,
  `v0`, and `v1`.

These are compiler-backend differences, not evidence for changing the object
model. The confirmed source patterns are being applied only to short,
repeated object-field families. A targeted 25-function set was selected from
F0489, F0646, F0490, F0310, F0381, F0347, F0122, F0102, F0584, F0496, and
three high-similarity leaves. All 25 compile in the modern lane, but none is
currently exact; they remain an experiment queue, not promoted reconstruction.

## Targeted experiment 002 result

The completed incremental queue
`historical_verification_queue_targeted_experiment_002.csv` was imported into
its own result namespace. It contained 25 existing deferred sources and
produced 100/100 successful profile compilations, zero source/object failures,
zero profile failures, zero historical matches, and 23.880466 seconds total
runtime. The measured four-profile verification throughput is therefore
1.046881 functions/second; this is the current targeted-queue baseline. The
profile reports and raw audit remain under
`analysis/reconstruction_pipeline/historical_runs/targeted_experiment_002/`.

The 100 raw comparisons classify as 6 raw-exact/canonical-only rows, 56
genuine instruction mismatches, and 38 genuine instruction mismatches that
also contain relocation fields. No function was modern-raw-exact but
historically nonmatching in this queue, so the run does not expose a new
historical/compiler contradiction. The six raw-exact rows are a comparison
normalization distinction, not historical verification.

## Historical configuration audit

The pinned historical profiles currently invoke GCC with `-O2 -G0`; the
profile metadata selects PSX O32 defaults, MIPS-I GNU `as`, and maspsx's
aspsx-compatible preprocessing. The pipeline's actual sequence is:

1. `gcc -O2 -G0 -S -o <assembly> <staged-source>`;
2. `python maspsx.py --aspsx-version <release> [--expand-div] <assembly>`;
3. `mipsel-linux-gnu-as -mips1 -G0 -o <object> <processed-assembly>`.

The checked-in runner resolves the compiler from each profile's compiler
environment variable, but resolves maspsx from the pinned profile path; the
`maspsx_env` field is descriptive metadata and is not an implicit path
override.

The source tree's PSX GCC build recipes test `-msoft-float`, `-msplit-addresses`,
and `-mgpopt` as target options. The local Psy-Q documentation describes
`-O0` through `-O3` and `-mgpopt`/`-G0` control, while the pinned maspsx
implementation normally forces GNU-as `-G0` unless explicitly overridden.
These are supported-option and tool behavior facts; they do not establish
which exact SDevTC/CCPSX configuration built the game. Explicit `-mabi=32`
was already rejected by the historical PSX compiler in the prior matrix and
is retained only as a negative compatibility control. The working historical
ABI hypothesis remains PSX O32, MIPS-I, soft-float, no PIC/abicalls, with
small-data controlled explicitly, but the ABI hypothesis is not promoted from
configuration evidence alone.

The prepared configuration experiment changes one controlled dimension around
the GCC 2.95.2 `-O2 -G0`, aspsx 2.86 baseline: `-O0`, `-O1`, `-O3`, `-G4`,
`-G8`, aspsx 2.77, maspsx division expansion, explicit `-mabi=32`, and the
three older compiler/aspsx profile combinations. It records compiler and
assembler arguments, source/tool fingerprints, canonical sequence results,
raw bytes, register counts, delay-slot counts, stack frames, relocation
counts, sequence ratios, instruction-count deltas, and elapsed time. It does
not alter the strict raw matcher or promote a source based on similarity.
Its ranking's `raw_exact` count includes only `exact` and
`exact_with_resolved_relocations`; unresolved-relocation rows are retained as
diagnostic fields and cannot rank a configuration as exact.
Each configuration report also splits canonical/raw exact counts between
resident `main` functions and overlay functions, allowing different compiler
or linker behavior in the two address/load regimes to be tested separately.

The ten calibration sources deliberately cover leaf/store-delay, resident and
overlay global access, linked-object and movement structures, branch/clamp
families, and call/ABI wrappers. Six are known exact or historically useful
calibrators; four are deferred negative controls. The manifest and matrix are
`analysis/reconstruction_pipeline/compiler_calibration_001_manifest.csv` and
`config/compiler_configuration_experiment_001.json`. The automated runner is
`tools/run_compiler_configuration_experiment.py`; its output is isolated from
all historical verification queues under
`analysis/reconstruction_pipeline/historical_runs/compiler_configuration_experiment_001/`.

Until that external matrix demonstrates repeatable improvement, no new
reconstruction or correction batch is authorized. Existing exact and
historically verified sources remain unchanged.

## Configuration experiment 001 results

The external configuration run completed in 21.947127 seconds. Its imported
namespace contains all 12 configurations × 10 calibration rows = 120 expected
rows. The explicit `-mabi=32` control was rejected for all ten sources, leaving
110 object-ready comparisons; the other 11 configurations produced complete
10/10 object results. The original external reports are preserved. They did
not contain raw fields or per-configuration raw reports, so the strict raw
lane was recomputed from the returned objects into
`historical_runs/compiler_configuration_experiment_001/import_audit/`.

The recomputed audit found 110/110 raw comparisons, no raw-audit blocks, 54
canonical exact rows, and 57 strict raw-exact rows across the configuration
set. `raw_exact` counts only exact objects or objects whose relocations were
explicitly resolved; unresolved relocation status cannot qualify a result.
The authoritative ranking is
`import_audit/configuration_recomputed_rankings.csv`, not the preserved
external ranking's absent raw columns.

| configuration | canonical exact | strict raw exact | mean sequence ratio | resident raw | overlay raw |
| --- | ---: | ---: | ---: | ---: | ---: |
| GCC 2.7.2 / aspsx 2.56 / expand-div | 6/10 | 7/10 | 0.839590 | 2/4 | 5/6 |
| GCC 2.8.0 / aspsx 2.77 | 6/10 | 6/10 | 0.767210 | 2/4 | 4/6 |
| GCC 2.8.1 / aspsx 2.86 | 6/10 | 6/10 | 0.767210 | 2/4 | 4/6 |
| GCC 2.95.2 O1 / G0 | 6/10 | 6/10 | 0.757460 | 2/4 | 4/6 |
| GCC 2.95.2 O2 / G4 | 5/10 | 6/10 | 0.767930 | 2/4 | 4/6 |
| GCC 2.95.2 O2 / G8 | 5/10 | 6/10 | 0.767930 | 2/4 | 4/6 |
| GCC 2.95.2 O2 / G0 baseline | 5/10 | 5/10 | 0.750540 | 2/4 | 3/6 |
| GCC 2.95.2 O3 / G0 | 5/10 | 5/10 | 0.750540 | 2/4 | 3/6 |

O1 improves the GCC 2.95.2 baseline by one canonical/raw match. O0 is
strongly worse: zero exact matches, 0.245200 similarity, and stack-frame
materialization in every sample. O3 and maspsx `expand-div` do not improve the
baseline. G4/G8 improve one global-access raw result after relocation
resolution, but do not improve canonical matching and do not justify changing
the working `-G0` assumption. The older compiler profiles are better than
GCC 2.95.2 O2 on this sample; GCC 2.7.2 is materially better in both exact
raw results and sequence similarity, but its compiler/aspsx/expand-div bundle
has not yet been isolated into independent causes.

Resident and overlay behavior is asymmetric. Every ready configuration
preserves the two simple resident exact functions; the improvement is almost
entirely overlay-side. GCC 2.7.2 raises overlay strict raw exacts to 5/6 and
also raises actual delay-slot instruction agreement to 13/17 control-transfer
slots, versus 11/17 for the GCC 2.95.2 O2 baseline and 10/17 for O1. The
existing `branch_delay_slot_match` field counts control instructions, so the
slot-sequence comparison is the more useful scheduling measurement here.

Recurring backend patterns are now clearer:

- O0 creates prologues, saved `s8`, and stack traffic even for leaf samples;
  this is a real optimization-level difference, not a source-type error.
- The call/ABI samples retain stack-frame and call-order differences across
  optimized configurations. Their delay slots commonly contain `move`/`li`
  or epilogue work in the candidate where the target has argument setup or
  `nop`.
- The global-array and global-byte samples differ primarily in absolute/global
  address materialization, temporary register lifetime, and load/store order.
  G4/G8 and GCC 2.7.2 can improve the raw relocation-resolved bytes without
  making canonical symbolic operands agree.
- The linked-object sample changes temporary register allocation under the
  GCC 2.95.2 O2 baseline, while O1 and older profiles preserve the target's
  copy sequence. This is consistent with the earlier historical calibrators.

### The six raw-exact/canonical-only rows

The six rows are three-profile repetitions of only two functions:
`overlay:STAGE03:801e3b1c` and `overlay:STAGE0D:801df25c`, both family F0310.
They have equal instruction counts, no relocations, no boundary/padding issue,
and zero raw mismatches. The sole canonical difference is target
`subu v0,zero,v0` versus candidate assembler alias `negu v0,v0`; both encode
the same R3000 instruction. The canonicalizer now normalizes `negu` to
`subu rd,zero,rs`. Rechecking all six rows makes them canonical exact while
leaving raw-byte verification unchanged. This is a comparison representation
correction, not a source or compiler match.

The best configuration is therefore a justified validation hypothesis, not a
historical compiler identification. The next lane tests it on 25 previously
deferred functions with GCC 2.95.2 O2/G0 and O1 controls. No bulk
reconstruction batch is authorized by this result alone.

## Configuration validation 001 results

The 25-function validation completed in 16.131887 seconds. All 75 expected
configuration/function rows compiled and produced objects; there were zero
compilation failures and 75/75 recomputed strict raw comparisons.

| configuration | unique strict exact functions | newly recovered | mean sequence ratio | register matches | exact delay-slot instructions |
| --- | ---: | ---: | ---: | ---: | ---: |
| GCC 2.7.2 / aspsx 2.56 / expand-div | 2 | 0 | 0.654656 | 10/25 | 33/61 |
| GCC 2.95.2 O1 / G0 | 2 | 0 | 0.601244 | 7/25 | 21/61 |
| GCC 2.95.2 O2 / G0 | 0 | 0 | 0.613680 | 5/25 | 17/61 |

The two exact functions in both improved configurations are the already-known
F0310 pair `STAGE03:801e3b1c` and `STAGE0D:801df25c`, whose canonical status
was repaired by the `negu` alias normalization. No previously deferred
function acquired a new exact raw match. All exact results are overlay-side;
the two resident validation functions produced no exact results under any
configuration. The preferred configuration improves register allocation and
actual delay-slot agreement and raises mean similarity over both controls, but
its exact-match gain does not generalize to new deferred sources.

This is not sufficient evidence to adopt GCC 2.7.2/aspsx 2.56/expand-div as a
historical configuration. The next experiment keeps the ten calibration
functions and isolates compiler release, aspsx release, and maspsx
`expand-div` one factor at a time, with explicit interaction controls. The
matrix is `config/compiler_configuration_experiment_002.json`; its results
must remain separate from reconstruction and historical verification queues.

## Compiler configuration experiment 002 audit

The imported `compiler_configuration_experiment_002` run completed in
14.676551 seconds with eight configurations and ten calibration functions.
All 80 expected rows are present, all 80 produced compile-ready objects, and
all 80 were independently raw-compared with relocation resolution enabled.
There are no blocked raw rows. The recomputed audit is preserved under
`historical_runs/compiler_configuration_experiment_002/import_audit/`.

| configuration family | canonical exact | strict raw exact | mean sequence ratio | resident raw | overlay raw |
| --- | ---: | ---: | ---: | ---: | ---: |
| GCC 2.7.2, all ASPSX/expand-div variants | 6/10 | 7/10 | 0.839590 | 2/4 | 5/6 |
| GCC 2.95.2, all ASPSX/expand-div variants | 5/10 | 5/10 | 0.750540 | 2/4 | 3/6 |

The matrix isolates GCC release as the only changing factor on these samples:
ASPSX 2.56 versus 2.86, `expand-div` enabled versus disabled, and their
interactions produced identical results within each GCC family. GCC 2.7.2 has
the stronger overlay result and better similarity, while resident functions
are tied. This is a provisional preference, not definitive compiler
identification; translation-unit boundaries, source types, and backend history
remain confounders. The pinned GCC 2.7.2 PSX O2/G0 profile is the preferred
next control, with GCC 2.95.2 O2/G0 retained as a release control and GCC 2.8.0
and 2.8.1 retained as historical controls.

## Object and movement subsystem reconstruction 001

The first subsystem-level batch uses
`reconstruction/manual_candidates/subsystem_object_movement_001/mm8_object_types.h`.
Its `MM8Object` model encodes only assembly-supported fields: active/type bytes
at `+0x00/+0x06`, fixed-point positions at `+0x0c/+0x10` with integer halves at
`+0x0e/+0x12`, velocity and acceleration words at
`+0x14/+0x18/+0x1c/+0x20`, visibility at `+0x05`, selector/group bytes at
`+0x26/+0x27`, and animation cursor/frame/timers at
`+0x28/+0x2e/+0x31/+0x32`. Global declarations are address-provenanced; their
semantic names remain provisional.

The batch covers motion (`80104c34`, `80104c58`), animation
(`8010488c`, `801049c0`), visibility (`80104a68`, `80104aec`), and
registration (`80104b84`). Three existing exact sources
(`80104d00`, `80104d18`, `80105864`) are preserved regression anchors, not
new reconstructions. All ten sources compiled and produced objects in the
modern harness in 1.127115 seconds (8.872211 functions/second): three were
exact preserved anchors and seven were genuine C nonmatches.

The seven nonmatches are useful calibration results rather than failed source
reconstructions. The motion functions have correct field offsets and operation
ordering but modern register allocation differs. Animation functions have the
expected table/cursor dataflow but differ in global-address materialization and
branch scheduling. Visibility functions reproduce the signed coordinate ranges;
the modern compiler tail-jumps where the target has a saved return address and
post-call epilogue. Registration reproduces selector/count and table writes but
differs in temporary lifetimes and global indexing. These findings are in
`mismatch_corrections_subsystem_object_movement_001.csv` and are deferred from
forced source edits pending historical profiles.

The incremental queue contains only the seven new sources at
`historical_verification_queue_subsystem_object_movement_001.csv`:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_object_movement_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_object_movement_001 --workers 4 --reuse --resolve-symbols
```

## Subsystem historical compatibility correction 001

The first subsystem queue produced 28 source compilation failures across seven
sources and four profiles. Every compiler log had the same root cause:
`mm8_object_types.h: No such file or directory`. The historical compiler lane
correctly generated no objects and performed no matching comparison; the old
per-profile `status` rows were formerly displayed as `nonmatching`, but the
queue summary classified them as `source-compile-failed`. The pipeline now
uses explicit `compile-failed` and `object-failed` statuses, so a failed build
cannot be mistaken for an instruction mismatch.
The normalized seven-source classification is preserved in
`ledger/subsystem_object_movement_001_failure_audit.csv` without rewriting the
external profile reports.

Historical compilation stages each source outside the WSL `/mnt/c` mount and
now recursively stages all quoted local includes into an isolated per-profile,
per-function directory. The compile fingerprint includes every local header's
SHA-256, so `--reuse` invalidates when a shared header changes. The mandatory
`tools/check_historical_compatibility.py` preflight checks queued sources for
missing quoted includes and unsupported C89 syntax before any historical
profile starts.

The shared header was corrected to keep the verified PSX layout: the two bytes
at `+0x2c/+0x2d` are padding, `animation_frame` is at `+0x2e`, the animation
index is at `+0x30`, and timers are at `+0x31/+0x32`. It uses local C89 type
aliases (`u8`, `s8`, `u16`, `s16`, `u32`, `s32`), no `<stdint.h>`, no C99/C11
syntax, and portable negative-array checks for 32-bit pointers and the 0x34
byte record size. Future shared headers must follow these rules and must not
use packed pragmas or unpinned host headers to express PSX layout.

The corrected queue contains the same seven functions only:
`historical_verification_queue_subsystem_object_movement_001_correction_001.csv`.
The three exact regression anchors were not requeued or modified.

Exact external command:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_object_movement_001_correction_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_object_movement_001_correction_001 --workers 4 --reuse --resolve-symbols
```

## Subsystem 001 correction audit

The corrected queue completed 28/28 historical compilations in 8.649369
seconds with zero failures. The two unique historical matches are
`MAIN:80104c34` and `MAIN:80104c58`. Both are strict raw-byte exact with zero
mismatches, zero relocations, and zero unresolved relocations. Independent
`psx_raw` comparisons with relocation resolution disabled and enabled both
returned `exact`. `80104c34` matches all four profiles; `80104c58` matches
GCC 2.7.2, 2.8.0, and 2.8.1 but not GCC 2.95.2. Their Q16.16 field and
caller evidence is recorded in
`analysis/player_controller/subsystem_object_movement_001_audit.md`.

## Subsystem object/movement 002

Batch 002 reconstructs 15 additional functions covering initialization,
visibility, animation state, pool allocation/scanning, owner cleanup, and type
queries. It reuses the C89-safe `MM8Object` header and adds typed pool records
with compile-time sizes for pool A (`0x60`) and pool D (`0x50`), while keeping
compact `0x40` records for pools C/E and the verified pool-B `0x60` record.
All 15 sources pass the historical compatibility preflight and compile in the
modern harness. Modern elapsed time is 2.205709 seconds (6.800534 functions
per second); the historical import below records one raw-exact resolved-
relocation anchor and keeps the remaining sources as genuine C nonmatches.
The batch audit is `ledger/subsystem_object_movement_002_audit.csv`.

The incremental queue contains only these 15 new sources:
`historical_verification_queue_subsystem_object_movement_002.csv`.

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_object_movement_002.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_object_movement_002 --workers 4 --reuse --resolve-symbols
```

## Subsystem 002 pool-family audit

The imported subsystem-002 run is a 15-function, four-profile matrix: 60
objects compiled, with no compile failures and no object-tool failures. An
independent strict raw comparison with address-suffixed symbol resolution
found one raw-exact row, `MAIN:801058bc` under GCC 2.7.2, with its explicitly
evidenced `FUN_80105864` call relocation resolved. This is a raw historical
anchor, not a canonical C match. The remaining rows divide into four
non-relocation mismatches and 55 relocation-bearing mismatches; no unresolved
relocation was silently accepted.

Pool A-E assembly gives a shared implementation model:

| pool | base/range | stride | active test | selected-record action |
| --- | --- | --- | --- | --- |
| A | `DAT_8015b174` / `0x1800` | `0x60` | `lbu +0`, inactive is selected | clear byte `+0x48` |
| B | `DAT_801b12ac` / `0xc00` | `0x60` | `lbu +0`, inactive is selected | clear word `+0x38` |
| C | `DAT_801d184c` / `0x1000` | `0x40` | `lbu +0`, inactive is selected | none |
| D | `DAT_801b1eec` / `0xa00` | `0x50` | `lbu +0`, inactive is selected | none |
| E | `DAT_801cf848` / `0x2000` | `0x40` | `lbu +0`, inactive is selected | none |

The original C candidates for C-E had described these as active-record
returns. The target branch polarity is unambiguous: `beq active,zero,exit`
with the current record moved into `v0` in the delay slot, followed by a stride
increment for active records. Pool D's target `addiu +0x50` independently
establishes a distinct 0x50 record, so the shared-header model now uses
`MM8PoolDRecord` rather than the compact 0x40 type.

Caller and reader evidence supports these declarations without copying game
bytes: pool A/B/D/C/E active flags are byte fields at offset zero; the query
family reads type at offset `+0x06`; the query output table at
`DAT_801b1040` is an array of four-byte object pointers; and pool B's known
object prefix occupies 0x34 bytes before its pool-specific tail. The
0x60/0x50/0x40 compile-time record checks remain the portable layout guard.
Global semantic names and exact translation-unit ownership remain provisional.

The five closest nonmatching functions were selected from this family. GCC
2.7.2 is the provisional priority because A/B reduce to local relocation
handling and C/D/E reduce to branch/layout corrections; GCC 2.8.0, 2.8.1,
and 2.95.2 remain required controls. The correction queue is
`historical_verification_queue_subsystem_object_movement_002_correction_001.csv`.
Its source-level changes are preserved as genuine C; no assembly fallback was
introduced and no existing verified anchor was requeued or rewritten.

The correction queue completed 20/20 object comparisons. GCC 2.7.2 is the
provisional priority profile: C, D, and E became strict raw exact with their
two global relocations resolved. A and B remain one-word mismatches from their
local `R_MIPS_26` loop jumps. On the retained controls, D improves from seven
to six raw mismatches; A/B/C/E remain at six. Instruction counts did not
change (A/B 18; C/D/E 16), so the improvement is attributable to branch
polarity and D's 0x50 stride, not relaxed comparison. The exact delta table is
`subsystem_object_movement_002_correction_001_audit.csv`.

The queue importer previously used only canonical `matching_status` when
aggregating historical results. It now keeps canonical and raw profile lists
separate and promotes only raw exact statuses with zero unresolved relocation
fields. This corrected the 801058bc classification without weakening raw
matching. Global materialization and register allocation differences in the
2.8/2.95 controls remain backend/scheduling evidence; they do not justify
changing the shared structures or claiming a compiler identity. Separate
translation units suffice for the 2.7.2 C-E raw results, while original TU
ownership remains unproven.

The five-function correction audit is documented in
`subsystem_object_movement_002_correction_001_audit.md`. A/B are deferred as
genuine C with the local-jump blocker; C/D/E are preserved raw-verified
candidates but remain canonical-nonmatching.

## Simple object follow-up queue

Ten previously unattempted low-relocation functions were reconstructed as
readable C in `reconstruction/manual_candidates/subsystem_simple_object_001/`.
The independent modern report is
`analysis/reconstruction_pipeline/subsystem_simple_object_001/`; all ten
compile and remain nonmatching. Their C89 preflight is recorded in
`subsystem_simple_object_001_compatibility.json`, and only these ten sources
enter `historical_verification_queue_subsystem_simple_object_001.csv`.

The exact external command is:

```text
cd . && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_subsystem_simple_object_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/subsystem_simple_object_001 --workers 4 --reuse --resolve-symbols
```

## Full historical raw-match reconciliation

The corrected aggregation audit scanned all retained historical status reports,
including completed queues, the 400-function reports, subsystem corrections,
and configuration experiments. It deduplicated by function key, profile, and
compiled object path before recomputing raw words against the external target
manifest. The earlier result was 2,891 unique artifact references, 2,845
available objects, 2,777 non-blocked raw comparisons, 393 strict raw-exact
artifacts, and 55 unique verified functions. The combined simple-object import
now reconciles to 3,023 unique artifacts, 2,975 available objects, 2,907
non-blocked raw comparisons, 399 strict raw-exact artifacts, and 57 unique
verified functions. No unresolved relocation was accepted.

The authoritative records are
`historical_all_objects_raw_audit.csv`,
`historical_all_objects_raw_audit.json`, and the deduplicated ledger
`ledger/historical_verified_functions.csv`. Canonical matching remains a
separate status and was not used to inflate the verified-function count.

## Simple-object 001 audit and simple-object 002 queue

The independent ten-function simple-object audit produced 40 profile rows:
four exact rows for the one function `MAIN:801174d4`, 22 genuine
non-relocation mismatches, 12 relocation-bearing mismatches, and two GCC
2.8.1 source compile failures. The exact helper advances packed coordinate
integer halves by eight after applying `0x1ff0`; its four new profile artifacts
were merged into the existing ledger row, so the consolidated baseline remains
55 unique functions, with no duplicate credit.

The two GCC 2.8.1 failures were parser failures caused by the staged nested
quoted include in `mm8_simple_object_types.h`, not genuine instruction
mismatches. Historical classification records them as `compile-failed` and
`raw-blocked`; they have zero profile failures. The historical staging helper
now flattens quoted local includes into each isolated `/tmp` function directory
and rewrites only the staged include spelling. Raw comparison remains strict,
and unresolved relocations remain visible.

Three assembly-guided corrections were retained as genuine C and remain
deferred pending historical rerun. The modern instruction deltas are recorded
in `subsystem_simple_object_001_correction_001_audit.csv`; only the 00888
store-order edit improved modern sequence similarity, while the backend still
does not produce a raw match for any of the three.

The next bounded batch contains 20 previously unattempted low-complexity game
functions in `subsystem_simple_object_002_manifest.csv`. It reuses resident
mapping/state and stage timing/callback families, with explicit signedness,
field offsets, global addresses, and relocation blockers in the ledger. All 20
compile in the modern harness; all remain nonmatching and are queued as
readable C, not assembly fallbacks. The combined historical queue contains
only the three modified correction sources plus those 20 new sources.

## Combined simple-object import and wrapper-family batch

The returned correction-001/batch-002 run contains 23 functions across four
profiles and 92 compiled objects. All 92 reached raw comparison with zero
compile, object-tool, or profile failures. Independent classification is 28
genuine non-relocation mismatches, 62 relocation-bearing mismatches, and two
raw-exact resolved-relocation results. The two anchors are `MAIN:800f7fc4` and
`STAGE00:801de9e8`, both GCC 2.7.2 matches with one resolved `R_MIPS_26`
relocation and canonical status `nonmatching`.

The profile `status`/`matching_status` columns are canonical instruction
comparison fields. Aggregate `historical_raw_matches` is computed separately
from `raw_match_status` and zero unresolved relocations, which explains the
apparently conflicting individual and aggregate reports. Queue and audit
terminal summaries now print canonical and raw counts explicitly.

Recurring differences are relocation materialization, delay-slot/epilogue
scheduling, register and loop-induction allocation, constant materialization,
and signed byte/halfword handling. Existing stubborn candidates remain
deferred as genuine C. The global reconciled ledger now contains 57 unique
verified functions with no duplicate credit. Structural diagnostics flag
register-allocation disagreement in 83/92 rows and calling-convention
disagreement in 21/92; delay-slot counts agree but do not imply identical raw
placement or scheduling.

The next incremental batch is the 25-function wrapper-family queue
`historical_verification_queue_subsystem_simple_object_003.csv`. Its sources
are readable C under `reconstruction/manual_candidates/subsystem_simple_object_003/`,
all compile in the modern harness, and none overlap the 57 verified ledger
keys.

## Simple-object 003 independent raw audit and 004 follow-up

The subsystem-simple-object-003 return was independently audited from the
external target bytes and returned object files. All 100 compiled objects
(25 functions across four profiles) reached comparison. The audit found 25
strict raw-exact objects representing 25 unique functions, zero canonical
matches, zero identity/boundary failures, zero SHA-256 failures, zero
relocation failures, zero unresolved relocations, and zero duplicate object
references. Each target boundary is eight instructions and each candidate
`.text` is 32 bytes. The complete evidence is in
`historical_runs/subsystem_simple_object_003/independent_sha_boundary_audit.csv`
and its JSON companion.

The apparent 100% aggregate/raw versus 0% canonical discrepancy is expected:
profile `status` and `matching_status` are canonical instruction comparisons,
while `raw_match_status` is the strict byte comparison after explicit
`R_MIPS_26` resolution. Target selection uses `(module, virtual address)`;
target and candidate SHA-256 values agree independently, the candidate object
paths match the profile reports, and no unresolved relocation was accepted.
Thus stale artifacts, circular comparison, incorrect module selection, and
relocation masking errors are ruled out. The successful pattern is the thin
resident-call wrapper. In the exact GCC 2.7.2 rows, canonical tokens retain
the call as `jal 0x0<symbol>` while the target token is `jal 0x80105864`;
strict raw comparison resolves the address-suffixed `R_MIPS_26` before comparing
the word. Canonical nonmatching is therefore a symbolic-relocation
representation difference, not a byte mismatch. GCC 2.7.2 reproduces the
historical frame/call/return layout after relocation resolution.

The deduplicated global ledger now contains exactly 82 unique verified
functions, up from 57 before this import. The refreshed global audit contains
3,123 unique status artifacts, 3,075 available objects, 3,007 raw-compared
artifacts, 424 strict raw-exact artifacts, and 0 accepted unresolved
relocations. The 25 profile artifacts are not counted separately.

The bounded follow-up applies the same evidence to 50 previously unattempted
related overlay functions: ten cleanup wrappers and forty selector/table
dispatchers. They are readable assembly-guided C with shared callback/table
declarations and explicit selector fields. The modern report is in
`analysis/reconstruction_pipeline/subsystem_simple_object_004/`; all 50
compile successfully and remain modern nonmatches, so they remain pending for
historical verification rather than being treated as verified.

The queue is
`historical_verification_queue_subsystem_simple_object_004.csv` and contains
only these 50 new sources. Its per-source ledger is
`ledger/subsystem_simple_object_004.csv`.

## Simple-object 004 audit and 005 family expansion

The subsystem-simple-object-004 return was independently audited as 200
objects: 50 functions across four profiles. All 200 reached comparison. The
independent result is 49 strict raw-exact unique functions, zero canonical
matches, zero identity/boundary failures, zero SHA-256 failures, zero
relocation failures, zero unresolved relocations, and zero duplicate object
references. The full audit is in
`historical_runs/subsystem_simple_object_004/independent_sha_boundary_audit.csv`
and its JSON report.

The checker required two corrections to make the audit boundary-faithful. The
selector/table objects have a 60-byte ELF `FUNC` symbol followed by four bytes
of `.text` alignment padding; the exact function boundary is the symbol size,
not the whole section. Their two table-address relocations are resolved
`R_MIPS_HI16`/`R_MIPS_LO16` pairs and are compared explicitly alongside
`R_MIPS_26`. No masking or unresolved relocation was accepted.

The successful patterns are now calibrated: cleanup wrappers preserve the
historical stack frame, resident call, return sequence, and delay slots;
selector/table dispatchers preserve the unsigned byte selector, four-byte
index scaling, absolute callback table, indirect call, and shared object field
layout. The single remaining nonmatch is
`overlay:STAGE0D:801f64d4`: every structural property matches, but its source
currently names `FUN_80105864` while the target calls `FUN_80104c34`, producing
one resolved call-word difference. It is recorded as a narrow helper-target
correction and does not block the next family batch.

The deduplicated ledger now contains exactly 131 unique verified functions,
up from 82; historical profile artifacts are not double-counted.

The next bounded expansion contains 100 previously unattempted exact-shape
selector/table dispatchers under
`reconstruction/manual_candidates/subsystem_simple_object_005/`. They use
shared C89-compatible engine types, established selector fields, explicit
callback-table declarations, and minimal relocation dependencies. The modern
report is under `analysis/reconstruction_pipeline/subsystem_simple_object_005/`
and all 100 compile as readable C while remaining pending historical
verification.

## Verified dispatch-table source pattern from iterative pilots

Independent historical audits of iterative pilots 001 through 003 verified 52
additional direct-table-indexing functions under GCC 2.7.2. The reusable C
correction is to replace the Ghidra-shaped expression
`(*(code *)(&PTR_FUN_...)[index])()` (and the equivalent `PTR_LAB_` form) with
`PTR_FUN_...[index]()`. When the call has arguments, only the callee prefix is
changed and the argument list remains intact. This avoids pointer-sized index
scaling and emits the target four-byte table index calculation.

The correction is reusable only after module/address identity, byte selector,
callback-table symbol, ELF boundary, and relocation evidence are independently
established. The 16 promoted functions all have independent SHA-256 equality,
exact ELF `FUNC` boundaries, and fully resolved relocations. The source-level
pattern and its evidence are maintained in
`analysis/reconstruction_pipeline/reusable_correction_patterns.md`.

Pilot 003 additionally verified two narrow source patterns. Explicit unsigned
byte-wrap arithmetic (`+0xf8u`) reproduced the target form where `-8` did not,
and a known signed halfword global declaration (`short`) reproduced `lh` where
`u32` produced `lw`. The unsigned-small-constant `ori` hypothesis remained
nonmatching in all three residual tests and is not reusable.

## Independent resolver recheck and boundary recovery — 2026-12-17

The 172-object `unverifiable_resolver_recheck_001` return was audited separately
from the historical status reports. All 43 reported raw matches passed exact
module/address identity, independently established target and ELF boundaries,
candidate/target SHA-256 equality, source provenance, and full resolution of
supported `R_MIPS_26`, `R_MIPS_HI16`, and `R_MIPS_LO16` relocations. They are all
GCC 2.7.2 observations. The other 129 objects remain nonmatching; 106 of those
have boundary failures, while zero audited rows failed SHA-256 or relocation
checks. The source audit passed 172/172 rows, including quoted-header dependency
fingerprints. Ledger reconciliation added 43 unique identities, no duplicates,
and brought the verified ledger to 413.

Boundary evidence now has a reusable second-pass method. Among the 123 remaining
boundary-gap identities, 552 observations classify as 118 section-padding-only,
116 one-word `FUNC` metadata delay-slot cases, 78 candidate-text-short, and 240
genuine size/code-generation differences. These are overlapping profile
observations; at identity level, 39 have explicit delay-slot metadata evidence,
72 have genuine size/code-generation evidence, and 12 have mixed padding evidence.
All 123 target assembly lists were contiguous and correctly started at their
identity address, so no incorrect target boundary extraction or missing ELF
symbol metadata was found in this population. The common delay-slot shape is
`st_size == target_bytes - 4`, candidate instruction count equal to target, and
`.text` reaching target length with a target `jr ra`/delay-slot tail. It is a
recoverable boundary explanation only; it cannot waive full raw comparison.

The bounded queue contains 39 existing readable C sources and passed C89
preflight. Its potential unlock is 39 identities, but the current objects are
all strict raw nonmatches. This is the highest-leverage boundary improvement;
section-padding recognition affects 12 mixed identities and prevents false
failures, while 72 identities still require source/code-generation correction.
The exact report and queue are under
`analysis/reconstruction_pipeline/boundary_gap_audit_001/`.

Relocation review found no `R_MIPS_PC16` local-branch relocation in the 972
unverifiable artifacts. Local branches are assembler-resolved instruction words,
not an absent symbol boundary. The observed relocation population is 964
`R_MIPS_26`, 412 `R_MIPS_HI16`, and 412 `R_MIPS_LO16`, including 412 paired
HI16/LO16 symbols and 46 nonzero-addend artifacts. No recovered exact artifact
used a nonzero addend, so the conservative zero-addend HI16/LO16 handling is
validated only for that lane. Overlay identity remains `(module, virtual
address)` despite the shared `0x801d8000` load region.

Resident symbol investigation established `ChangeTh` at `MAIN:0x800d66d4`,
`CdControlB` at `MAIN:0x800cf14c`, and `SsSeqPause` at `MAIN:0x800c6320` from
the resident export, address/size table, and SDK/BIO classification. Applying
that explicit map resolves all 20 unresolved relocation observations, but
produces zero exact functions. The map removes ambiguity for future queues; it
does not alter the strict match gate or promote these functions.

The resolver and boundary infrastructure were regression-tested against the
completed 100-function subsystem-simple-object-005 control: 400 objects, 100
exact, 300 preserved nonmatches, zero identity/boundary failures, zero SHA-256
failures, zero relocation failures, and zero unresolved relocations. The four-
profile historical lane remains safely consolidatable into one explicit WSL
queue invocation with isolated per-function staging and queue-specific results;
the sandbox restrictions and strict verification gates are unchanged.

## Boundary-recovery queue result — 2026-12-17

The 39-source boundary-recovery queue was run in external Ubuntu WSL with all
four historical profiles. All 156 objects compiled and assembled; there were
zero source or object-tool failures. Independent strict auditing found zero
raw-exact objects and zero exact functions. Every object had genuine
instruction mismatches; 116/156 also retained an ELF `FUNC` boundary failure,
while 40/156 had a target-sized boundary but still differed in instruction
words. No source was changed to compensate for metadata.

Four intra-section `R_MIPS_26` relocations were found in the queue. They target
the relocatable object's own `.text` section; resolving the explicit jump
addend against the established function virtual address gives a
`local-section-offset` resolution. This is now explicit relocation evidence,
not masking. The queue ended with zero unresolved relocations and zero
relocation-audit failures. The updated resolver was regression-tested against
the completed simple-object-005 control: 400 objects, 100 exact, 300
nonmatching, zero identity/boundary failures, zero SHA-256 failures, zero
relocation failures, and zero unresolved relocations.

The queue's 39 identities therefore divide into 39 genuine code-generation
mismatch candidates and 39 identities with at least one remaining boundary
failure. The detailed per-function reasons are in
`historical_runs/boundary_recovery_001/boundary_recovery_results.csv`. Ledger
reconciliation added zero rows; the verified ledger remains 413 unique
identities.

## Verified-function-driven expansion — 2026-12-17

The 413-row verified ledger was used as the anchor set for a second-pass family
search over resident and overlay functions. The searchable extension is
`analysis/overlay_comparison/verified_family_anchors.csv`; the enriched family
database is under `analysis/reconstruction_pipeline/verified_family_expansion_001/`.

The search covered 658 generated families, 1,526 family members, 5,364
fingerprint rows, and 3,184 pairwise matches. Most verified-family siblings
were already verified or had prior attempts. Only six previously unattempted
members met the high-confidence gate, so the queue was not padded to 100:
three F0058 animation siblings, MAIN:8012f5e4 in the F0523 movement pattern,
STAGE05:801da538 as a byte-global F0058 extension, and STAGE03:801e04f0 as a
guarded F0523 extension. STAGE03:801dd1f8 was excluded as a weaker,
near-structural table-dispatch hypothesis.

The six readable C adaptations compile and assemble under the modern harness.
Their target assembly boundaries are independently present and consistent with
the raw target byte counts (6/6 boundary-qualified), all relocations are
resolved (10 total, 0 unresolved), but none is exact: canonical matches 0/6,
raw matches 0/6, and SHA-256 equalities 0/6. The failure class is genuine
compiler/code-generation mismatch; no instructions were truncated, normalized,
or ignored. Per-row mismatch words are 24, 24, 24, 10, 27, and 17.

The new historical queue is
`analysis/reconstruction_pipeline/historical_verification_queue_verified_family_expansion_001.csv` and its C89 preflight passed 6/6. It is ready for
the external historical runner, but no historical compiler was invoked in this
checkpoint. The seven pilot-004 sources remain in their separate seven-row
queue. The verified ledger remains 413 unique identities with no duplicates.

The dynamic classifier was regenerated after the campaign and remains at 4,360
eligible functions: 607 EASY, 3,600 NEEDS_RESEARCH, and 153 UNVERIFIABLE.
The six new sources are now recorded as modern-nonmatching NEEDS_RESEARCH rows
with their readable source paths and family evidence; this does not alter the
413-row verified ledger or the seven pilot-004 pending rows.

## Independent object queues and object-animation evidence — 2026-12-17

The two historical queues `verified_family_expansion_001` and
`subsystem_simple_object_008_pilot_004` were audited independently, covering 52
objects and 13 function identities. Only `main:MAIN:8012f5e4` and
`overlay:STAGE03:801e04f0` pass strict raw comparison. Both are independently
boundary-qualified under GCC 2.7.2, have equal candidate/target SHA-256 values,
and have fully resolved relocations; both are present exactly once in the
reconciled 415-row ledger. The remaining 11 are nonmatches: one has qualified
boundaries in all four profiles and a genuine one-word code-generation
mismatch, while ten have genuine mismatches plus at least one control-profile
ELF `FUNC` size gap. The audit found zero SHA-256 failures, relocation failures,
or unresolved relocations. Boundary gaps never authorize ignoring bytes.

The reusable object model has independent pool evidence for five pools:
A=`DAT_8015b174`/64 records/`0x60` stride, B=`DAT_801b12ac`/32/`0x60`,
C=`DAT_801d184c`/64/`0x40`, D=`DAT_801b1eec`/32/`0x50`, and
E=`DAT_801cf848`/128/`0x40`. All five use an active byte at offset zero and
first-inactive scanning. Pool A's selected-record clear at `+0x48` and pool B's
allocator/cleanup word at `+0x38` are pool-specific evidence; equal C/E strides
do not establish equal layouts.

`DAT_8014ff74` is a two-level animation pointer table. Its selected records are
four bytes (`s16` frame/command marker, `u8` duration, `u8` phase/subtimer), and
the shared animation surface is object offsets `+0x27`, `+0x28`, `+0x2e`,
`+0x30`, `+0x31`, and `+0x32`; the `+0x32` meaning remains inferred. Confirmed
state/type dispatch tables are MAIN `0x8015222c` for pool B and MAIN
`0x8015029c` for pool E; overlay tables remain module-local hypotheses.

The field-access database covers 2,572 related functions and 41 offsets (19
confirmed, 16 inferred, 6 unknown). An independent audit of the original 18
inferred fields promoted only `+0x1c` x acceleration and `+0x20` y
acceleration, supported by verified movement-helper anchors; the other 16
remain inferred because recurrence alone does not prove a universal semantic
or pool-independent contract. The 270-candidate universe contains 257 genuine
object-relative field-access candidates and 13 stack-only/no-object-evidence
rows retained as tooling-limit records. This is a reuse/prioritization measure,
not an exact-match forecast. The five-source
pilot passed C89 and modern object generation but produced 0/5 strict raw
matches; its isolated historical queue is prepared separately from completed
queues.

## Object-animation candidate ranking — 2026-12-17

The five-source pilot queue is ready for external WSL execution with this
isolated command:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_object_animation_subsystem_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/object_animation_subsystem_001 --workers 4 --reuse --resolve-symbols
```

No historical run was started here. The ranked inventory covers all 270 prior
non-verified candidates. After excluding stack/frame bases from the scanner,
257 have genuine object-relative field accesses and 13 are explicitly retained
as tooling-limit rows with no such evidence. The ranking considers confirmed
offsets, inferred offsets, operation width and signedness, shared structure and
signature recurrence, prior raw mismatch counts, GCC 2.7.2 observations, and
reusable verified patterns. It finds 77 total width/signedness suspects (66
width, 21 signedness, overlapping sets), of which 26 directly conflict with a
confirmed field type (5 width and 21 signedness). The other 61 depend on
inferred or unknown field semantics; this is evidence for targeted source
review, not proof that a field definition caused every differing instruction.

The strongest 25 are recorded in
`analysis/object_animation_subsystem_001/top25_targeted_reconstruction.csv`.
They are a bounded review queue, not regenerated implementations. Existing
pending queues are excluded from new-source selection.

The inferred-field audit reviewed all original 18 inferred fields using
cross-module, cross-subsystem, and verified-anchor evidence. Only `+0x1c` x
acceleration and `+0x20` y acceleration were promoted; the other 16 remain
inferred because recurrence does not establish universal semantics or a
pool-independent layout. The current field catalog is 19 confirmed, 16
inferred, and 6 unknown. The strict raw, boundary, SHA-256, and relocation
requirements remain unchanged.

## Object-animation boundary and type-correction findings — 2026-12-17

The independent 20-object historical audit confirms that ELF `FUNC` metadata
must be treated separately from code-generation evidence. Fifteen objects fail
the exact target-span check: one 33-instruction target has +12 and +4-byte
profile overruns, one 10-instruction target has a +4-byte overrun in one
profile, and three 29-instruction pool queries are uniformly four bytes short.
The five boundary-qualified objects still have strict raw mismatches. There
were no SHA-256, relocation, or unresolved-relocation failures. Short or long
symbol metadata never authorizes truncating or ignoring instructions.

The confirmed type inventory contains five width and 21 signedness conflicts.
The reusable rule is to change a source declaration only when target memory
operations disagree with the prior generated operation. That evidence justified
two isolated corrections: `signed char`/`u16` for the DEMO global accesses
(`lb`/`lhu`), and `signed char *` for the STAGE03 byte table (`lb`). Twenty
other conflicts already emit the target load/store operation and should be
investigated through structure role, pointer provenance, function signatures,
integer promotion, register allocation, and delay-slot scheduling instead of
mechanically changing types. Four matrix-only stubs remain uneditable without
readable C provenance.

The modern correction run compiled and assembled both sources with zero
unresolved relocations but produced zero exact matches. The DEMO correction
has 31 raw mismatches in a 34-instruction candidate versus a 32-instruction
target; the STAGE03 correction has 29 raw mismatches in a 29-instruction
candidate versus a 36-instruction target. The latter is an important control:
modern GCC already emits `lb` for the plain-char source on this host, so signed
source typing is expected to matter primarily in the historical compiler lane.
The queue is isolated at
`analysis/reconstruction_pipeline/historical_verification_queue_object_animation_type_correction_001.csv`.
The 415-row verified ledger and seven pending pilot-004 sources remain
unchanged.

## Compiler variant audit and selection rules — 2026-12-17

The 144-object compiler-variant experiment was independently audited with
module/address identity, independently counted target boundaries, ELF `FUNC`
sizes, SHA-256 equality, strict raw words, and resolved relocations. The three
reported strict potentials were all the existing
`overlay:STAGE05:801dfb9c` regression control at three profiles. Including the
independent resident control, there are six strict rows but zero new matching
identities and zero duplicate new identities. No ledger promotion is allowed
from this experiment; the ledger remains 415 unique functions.

The first runner had a target-selection defect: generated MAIN manifest rows
had an empty source-kind field, while target selection recognized MAIN only
when `source == main`. Thus 24 MAIN rows were compared against zero target
instructions. This is a tooling limitation, not code-generation evidence. The
corrected runner derives target identity from `(module, virtual address)` and
writes explicit `main`/`overlay` source kinds.

The original 25 nonregressions are all baseline-preserving: 14
`baseline-copy`, 10 `parenthesize-rhs`, and one `single-argument-temporary`;
zero reduced the raw mismatch count and zero increased independent instruction
similarity. Consequently there are no successful source transformations or
cross-function applicability claims from experiment 001. Its 119 rejected
rows decompose, under the original runner's classification, into 81 boundary
regressions, 30 raw-worse candidate regressions, and eight regression controls.
After independent target recovery, 62 remain boundary-qualified only in the
corrected comparison and 49 are raw-worse; these are diagnostic
reclassifications, not promotions.

The next bounded selection is recorded in
`analysis/reconstruction_pipeline/compiler_variant_experiment_002/`: 100
previously unverified target-sized identities, 66 source-level variants, and two positive
controls, split into 61 near-match, 34 branch-delay, and five call-delay
evidence classes. It has zero overlap with experiment 001 and passed C89
compatibility for all 68 manifest rows. No-op baseline copies are excluded
from the new variant budget; existing baseline artifacts remain comparison
evidence. The selection gate now requires a
GCC 2.7.2 one-to-five-word near match, readable source, equal target/object
instruction counts, exact ELF `FUNC` size, nonmembership in the 415-row ledger,
and explicit module/address identity. Additional profiles remain comparison
controls rather than compiler-identification claims.

## Relocation/tooling case audit — 2026-12-17

The 120 constant-materialization rows classified as unresolved-relocation or
tooling cases were rechecked using their existing object and raw-report
artifacts. Address-suffixed `DAT_`, `FUN_0x`, `func_0x`, and `PTR_FUN_`
identities now resolve through explicit hexadecimal addresses, including
supported `R_MIPS_26`, `R_MIPS_HI16`, and `R_MIPS_LO16` handling. This removed
all unresolved records from 117 rows; all 120 still have genuine instruction
mismatches. The remaining three unresolved records are the unsuffixed
`ChangeTh`, `CdControlB`, and `SsSeqPause` symbols. Resident executable and
SDK identification evidence does not safely establish their addresses, so
they remain unresolved and cannot qualify a match.

The resolver was independently tested for address-suffix, local-section
`R_MIPS_26`, HI16/LO16 zero-addend policy, and unknown-symbol behavior in
`tools/test_relocation_resolution.py`. A separate 20-object historical
calibration audit reports zero current relocation-resolution failures and zero
unresolved records. Twelve old report counters are stale because they predate
local-section resolution; they are tracked as provenance discrepancies rather
than treated as exact evidence. Strict raw equality and unresolved-relocation
rejection are unchanged.

## Experiment 002 audit and diagnosis-driven redesign — 2026-12-17

The 272 compiler-variant results were independently rechecked. The six strict
potential rows are only the two preserved regression controls across GCC 2.7.2,
2.8.0, and 2.8.1. No duplicate identity or new function passed the complete
identity, boundary, SHA-256, raw-byte, and relocation gate. Five candidate rows
were raw-exact after relocation resolution but failed SHA-256 equality; a
relocation-resolved word comparison is not sufficient for promotion.

The 61 reported nonregressions contain one partial raw improvement: a
`parenthesize-rhs` variant reduced `overlay:STAGE00:801e0998` from two raw
mismatches to one under GCC 2.7.2. Its sequence ratio remained unchanged and
the remaining word is a genuine `addiu` versus `ori` constant-materialization
difference. The other 60 rows preserve baseline output. No instruction
sequence similarity increased. Experiment 001 had 0/136 control-excluded raw
reductions; experiment 002 had 6/264, all from `single-argument-temporary`
or the one parenthesization case, yet both had zero meaningful similarity
improvements and zero strict new identities. Generic bulk transformation is
therefore suspended.

The comparison artifacts are
`analysis/reconstruction_pipeline/compiler_variant_comparison_001/comparison.md`
and `improvement_rows.csv`. Future transformations must begin with a diagnosed
target/candidate instruction mismatch and identify the corresponding C cause:
register lifetime, expression order, branch/call delay placement, argument or
return type, stack frame, global width, or a compiler-specific scheduling
pattern. No transformation is eligible merely because it changes the source.

The bounded replacement pilot is recorded in
`analysis/reconstruction_pipeline/compiler_codegen_diagnosis_pilot_001/`.
It has 11 diagnosis-driven variants: two global-word-width, two
branch-polarity/delay, two global signed-halfword, two global-byte-width, two
pointer-lifetime, and one dispatch-representation hypothesis. Four separate
controls cover two verified positives and two known nonmatches. All modern
compile/object and C89 checks passed; historical execution remains external.

The 117 address-suffixed relocation cases remain nonmatching. The three
unsuffixed symbols are now resolved only in the audit-scoped map supported by
resident exports, function sizes, executable target identity, and SDK/BIO
classification: `ChangeTh` at `0x800d66d4`, `CdControlB` at `0x800cf14c`, and
`SsSeqPause` at `0x800c6320`. The map produces zero exact rows and zero
unresolved records across the 120-case recheck. It does not weaken generic
unknown-symbol handling or strict raw verification.

## Diagnosis-driven pilot audit and pattern reuse — 2026-12-17

The 44 objects returned from the diagnosis pilot were independently audited
by module/address, target assembly span, ELF `FUNC` size, raw words, recorded
and recomputed SHA-256 values, and relocation records. Thirteen exact
object/profile rows collapse to eight unique identities; one case-only
`DEMO`/`demo` pair is a duplicate identity, not a ninth function. Eight new
identities were promoted to the reconciled 423-row ledger. No pilot object
failed the independent SHA check or current relocation resolution. Twelve
profile observations failed the authoritative boundary check and remain
non-promoting.

The eight promoted identities validate five reusable source patterns:

- global declaration width: `u8` to `u32` changes `lbu`/zero-base output to
  the target `lui`/`lw` sequence at the established global;
- branch polarity and delay layout: an equivalent condition inversion and
  body swap selects the historical branch opcode and fall-through delay
  scheduling;
- global byte width: evidence-backed `u32` to `u8` declarations restore the
  two target `lbu` accesses;
- signed global halfword: `u32` to signed `short` restores `lh`, sign
  extension, and signed comparison behavior; and
- pointer lifetime: one local parent-pointer temporary removes a repeated
  object+0x4c load and lets GCC 2.7.2 retain the value in a register.

The exact original mismatching tokens, source corrections, successful
profiles, and applicability evidence are in
`analysis/reconstruction_pipeline/historical_runs/compiler_codegen_diagnosis_pilot_001/diagnosis_corrections.csv`.
The machine-readable pattern definitions are in
`analysis/reconstruction_pipeline/compiler_codegen_pattern_knowledge_base.json`.

The five experiment-002 raw-exact/SHA-discrepant candidates remain a
regression guard. The new pilot has zero such rows. The diagnosis engine
therefore treats raw comparison, boundary qualification, SHA consistency,
and complete relocation resolution as separate mandatory gates.

The next queue contains 13 high-confidence candidates: 11 branch-polarity or
signed-halfword family members with one-to-six raw differences and two
additional branch-family rows with larger diagnosed differences. All 13
compile under the modern harness and pass C89 compatibility. Constant-only
materialization cases and speculative register/scheduler variants were not
used to fill the batch. Historical execution remains external and the broad
variant generator remains suspended.

## Diagnosis batch 003 and multi-category inventory — 2026-12-17

Batch 003's eight objects were all boundary-qualified and relocation-complete.
The signed-halfword correction fixed the `DAT_801d2928` address/load form, but
both functions retained the same three differences under GCC 2.7.2, 2.8.0,
and 2.8.1: branch polarity and the two swapped `addiu` constants. GCC 2.95.2
also changed the value register. This is evidence for composing independent
corrections, not for weakening raw comparison or treating resolved relocations
as a match.

The reusable engine now supports a generic composed diagnosis when a width
correction and a branch/body-order correction are both independently visible.
Batch 004 contains the two `DAT_801d2928` siblings with that composition and
is awaiting external verification.

The remaining inventory ranking scans 268 readable, nonconstant,
non-tooling candidates and selects 50 across seven categories: switch or
jump-table dispatch; register lifetime and temporary reuse; prototype,
argument, and return ABI; pointer arithmetic and array indexing; loop,
branch, and delay scheduling; global or field width and signedness; and other
evidence-backed code generation. Each row records recurrence, direct token
evidence, instruction-count agreement, estimated difficulty, and reuse
potential. The inventory is a ranking, not a promotion or bulk variant run.

## Diagnosis batch 002 outcome and pattern limits — 2026-12-17

The 52 external objects from the second diagnosis batch produced five strict
raw-exact object/profile rows and three unique promoted identities. The exact
rows were independently boundary-qualified, SHA-consistent, and relocation
complete. The ten remaining candidates contain five genuine emitted-size
boundary failures, one mixed boundary/codegen case, and four
boundary-qualified code-generation mismatches. There were no tooling
limitations, SHA failures, or unresolved relocations.

The lower source success rate than pilot 001 (3/13 versus 8/11) is explained
by candidate selection: the second batch generalized the branch-polarity rule
to family members whose targets also changed global-width loads, jump/value
materialization, register allocation, or instruction count. The signed
halfword rule likewise encountered additional globals, unresolved address
forms, and call-delay/register differences. These unsuccessful applications
are recorded in the pattern knowledge base and
`analysis/reconstruction_pipeline/historical_runs/compiler_codegen_diagnosis_batch_002/nonmatching_classification.csv`.

The engine now requires a small diagnosed instruction-difference estimate for
branch and single-global signed-halfword corrections, rejects mixed
multi-global cases, and allows a pattern to fall through to a more specific
width diagnosis instead of returning early. Two cross-module siblings expose
the same `DAT_801d2928` `lh` versus `lw` discrepancy. They form the next
two-source evidence extension and remain pending historical validation.

## Batch 004 compound correction and indexed dispatch — 2026-12-17

The independent batch-004 audit found six exact object/profile rows and two
unique promoted identities. Boundaries, raw words, resolved-byte SHA-256
values, and relocations all passed. Compared with batch 003, the compound
correction removes exactly three raw instruction differences per identity:
the `beq`/`bne` polarity at instruction 3 and the reversed `0x130`/`0x10`
`addiu` bodies at instructions 8 and 12. The `DAT_801d2928` signed-halfword
change supplies the correct `lui`/`lh` materialization. This validates the
compound pattern for GCC 2.7.2, 2.8.0, and 2.8.1 only when the same global,
equal ELF instruction count, one flat source condition, and exactly those
three residual words are present. GCC 2.95.2's additional register choice is
outside the pattern.

The 268-candidate inventory is filtered, not exhaustive: it excludes the
428-row ledger, active queues, and rows whose evidence is only constant
materialization, unresolved relocation, or an unbounded token mismatch.
Within it, 182 rows were flagged by indexed-load/indirect-call evidence. The
target instruction shape is `sll` + table address + `lw` + `jalr`; therefore
these are function-pointer/callback dispatches rather than compiler-generated
switch jump tables (`jr`). Independent classification found 173 direct
indexed callback tables and 9 state-machine-like dispatches with object-field
work or a conditional after the handler. All 182 show table-address/type
evidence; no candidate was promoted by masking that difference.

The 25-source switch-dispatch pilot applies only a mechanical, source-visible
correction: scalar byte table declarations become `code` pointer arrays and
the decompiler's explicit byte arithmetic is removed. Modern GCC emits a
tail-call form for these void callbacks, so the pilot remains historically
pending. Its results must be evaluated with the same boundary, raw-byte,
resolved SHA-256, and relocation gates.

## Compiler switch-dispatch pilot audit — 2026-12-17

The independent audit of `compiler_switch_dispatch_pilot_001` covered all 25
queued identities across four historical profiles: 100 object/profile rows.
Every object compiled and assembled. The strict audit found 25/100 raw-exact
objects, all 25 from `gcc-2.7.2-psx-o2-g0`; the other three profiles produced
75 genuine raw nonmatches. All 25 exact objects have the original module and
virtual address, an equal target/ELF `FUNC` boundary, independent target and
candidate SHA-256 values, zero unresolved relocations, and fully resolved
`R_MIPS_26`, `R_MIPS_HI16`, and `R_MIPS_LO16` fields. The queued source marker
and source SHA-256 also passed for all 100 rows. The queue and verified ledger
have no duplicate `(module,address)` identities.

The aggregate report's 25/25 result is a raw-lane result, not a canonical
profile result. The profile CSVs retain `matching_status=nonmatching` because
the normalized instruction-token matcher does not recognize the historical
object's indexed dispatch representation as canonical. The runner separately
collects `raw_match_status`; GCC 2.7.2 has
`exact_with_resolved_relocations` for all 25, so the aggregate marks each
identity `profile-raw-matching`. This is a reporting distinction, not a reason
to infer canonical matching or compiler identification. The independent audit
and ledger reconciliation are authoritative for promotion; 16 pilot identities
were already in the ledger, so only 9 new identities were promoted.

On this indexed `jalr` sample, GCC 2.7.2 is the only tested historical profile
that reproduces the original dispatch sequences. GCC 2.8.0, GCC 2.8.1, and
GCC 2.95.2 compile all 25 but reproduce none strictly. This is a profile
behavior on the dispatch source shape, not definitive identification of the
game's compiler.

## Reusable indexed function-pointer table pattern

The formal pattern is `indexed-function-pointer-table-type`, defined in
`config/reconstruction_patterns.json` and implemented by
`tools/prepare_switch_dispatch_pilot.py`. It recognizes a target `jalr`
through a word `lw`, with a four-byte `sll index,2` scale, and a source that
declares a scalar `volatile unsigned char` table plus a
`typedef void (*code)(void)` casted indexed callback. The correction changes
the declaration to `extern code TABLE[]` and the call to `TABLE[index]()`.

The validated model is deliberately narrow: the index is an eight-bit byte or
byte-like selector, each table element is four bytes, the table address is
materialized by module-qualified absolute HI16/LO16 addressing, and the loaded
callback uses the normal volatile register/`jalr` ABI with no invented object
argument. The callback must be the terminal operation apart from its delay-slot
and epilogue. State-machine dispatches with post-callback field loads, stores,
branches, or additional calls are excluded; so are `jr` jump tables,
unresolved/address-only tables, and incompatible callback signatures.

The recognizer reports all 182 original dispatch rows, analyzes the 157 rows
remaining after the pilot, and preserves duplicate spelling aliases under the
same module/address identity. It classified the remaining rows as 148 direct
callback tables and 9 state-machine dispatches; 12 rows lack the complete
mechanical correction evidence. Of the remaining unverified identities, 100
direct tables passed the guard and were prepared in the isolated bounded
manifest `compiler_switch_dispatch_batch_002/historical_queue.csv`. Its modern
lane compiled 100/100, with 0/100 modern exact matches; no historical objects
were generated in this environment. Structural incompatibilities remain in
the inventory rather than being force-corrected.

The next historical command, when an external historical compiler environment
is available, is:

```text
python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/compiler_switch_dispatch_batch_002/historical_queue.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/compiler_switch_dispatch_batch_002 --workers 4 --reuse --resolve-symbols
```

The queue is compatibility-clean and intentionally stops before that external
step. The initial local attempt was blocked by the host seccomp policy with
`SIGSYS` on compat syscall 384 before compiler output. A completed isolated
batch-002 historical run is now present and independently audited below;
fresh reruns remain subject to the runtime blocker. Existing sources, pilot
reports, verified ledger rows, and SHA defect guards remain preserved.

## Compiler switch-dispatch batch-002 audit and 500-function milestone

The completed batch-002 audit covered 400 historical objects: 100 candidates
under each of four profiles. All 100 GCC 2.7.2 objects were strict raw exact;
the 300 observations from GCC 2.8.0, GCC 2.8.1, and GCC 2.95.2 were strict
nonmatches. Independent checks found zero exact-boundary failures, SHA-256
failures, relocation failures, unresolved relocations, provenance failures,
queue aliases, or ledger duplicates. The exact objects had fully resolved
MIPS relocations and independently recomputed original/candidate hashes.

The batch promoted exactly 100 new identities. No candidate identity was
previously present in the 437-identity ledger, and the updated ledger contains
537 unique module/address identities. No candidate match was rejected after
the strict audit; the 300 nonmatching profile observations are retained as
negative compiler evidence. GCC 2.7.2 therefore remains the exclusive tested
historical compiler reproducing this dispatch pattern in both the 25-function
pilot and the 100-function batch.

The automated correction had a 100/100 (100%) strict raw success rate on its
selected sources and zero selected false-positive recognitions. Its supported
shape is a target `jalr` through a word `lw` after `sll index,2`, paired with a
source scalar byte table, an eight-bit selector, a four-byte element stride,
and a `void (*)(void)` callback expression. The table address remains an
absolute, module-qualified HI16/LO16 relocation subject to independent
resolution. It must be a callback-only tail; post-callback field work,
branches, stores, additional calls, `jr` switch tables, unresolved table
addresses, and incompatible signatures are excluded.

The complete dispatch inventory contained 182 rows: 173 direct indexed
callback candidates and 9 state-machine candidates. The follow-up selection
correctly excluded the state-machine structures and 3 additional direct rows
without complete mechanical evidence, for 12 non-correctable rows. This is a
recognition limitation by design, not a failed match. Detailed milestone
artifacts are in
`analysis/reconstruction_pipeline/milestones/compiler_switch_dispatch_500_milestone.md`
and `.json`; the complete object audit remains in the batch historical-run
directory.

## Compiler code-generation pattern batch 002 — 2026-12-18

The four-source parent-pointer follow-up produced two strict new identities:
`overlay:STAGE08:801dff20` and `overlay:STAGE0D:801eeb40`. All 16 historical
objects were independently audited. The two exact GCC 2.7.2 objects had
qualified module/address identities and ELF `FUNC` boundaries, independent
SHA-256 agreement, one resolved relocation each, no unresolved relocations,
and unique provenance/ledger entries. The other 14 observations remain
nonmatching; the audit found no SHA, relocation, provenance, or duplicate
object failures. The ledger therefore contains 544 unique identities.

The parent-pointer correction is reusable only for a same-block repeated word
pointer load with the same base and displacement, unchanged CFG and call set,
identical call arguments, and no independent branch, delay-slot, global-width,
epilogue, or boundary differences. It succeeded for the two compact
branch-return functions. The two failed object-management siblings retained
their parent-pointer improvement but still differed in call-delay argument
preparation, jump placement, scheduling, and a four-byte emitted boundary;
these are separate backend/source mechanisms rather than pointer-lifetime
failures.

The uncapped follow-up inventory contains 50 readable candidates: 16
prototype/ABI, 14 register-lifetime, 10 pointer/indexing, 4 branch/delay, 2
width, 3 other, and 1 dispatch. The former 46-row selection was 61 category
memberships with 15 rows held by ABI/register caps; overlapping evidence is
recorded separately in
`analysis/reconstruction_pipeline/compiler_codegen_diagnosis_inventory_004/overlap_reconciliation.md`.
The four-source prototype correction experiment was C89-compatible but failed
the modern gate for all four rows, so it is not sent to historical compilation.
No justified source correction currently supports padding a new queue to 50;
the remaining rows require structure/prototype facts or backend scheduling
evidence before another historical batch is prepared.

## F0089 correction 001 partial-success mechanisms and mechanism-ranked pilot

The preserved F0089 correction experiment is a useful partial-success control,
not a promoted identity. Both corrected sources were compiled under all four
historical profiles and produced eight audited objects. GCC 2.7.2 reached the
target 29-instruction boundary for both functions and reduced each object to
four raw mismatches. GCC 2.8.0, 2.8.1, and 2.95.2 remained one instruction
short. Across the eight objects, raw mismatches fell from 198 in the original
sources to 70 after the correction, and every profile/function improved its
boundary result. The audit found zero SHA-256, relocation, unresolved-symbol,
provenance, or uniqueness failures, but zero strict raw or canonical matches.

The correction isolates four reusable source mechanisms:

1. A value that remains live across a helper call must be represented by a
   semantically live C temporary. In F0089, widening the persistent constants
   to `u32` preserved the value in the historical register lifetime visible in
   `s2`; the original narrow temporary did not.
2. The target field at `+0x52` is byte-width. Expressing the store as a byte
   write (`u8`) removes a later word-width reload/store mismatch and preserves
   the target's `sb` semantics.
3. Source statement order controls when a value becomes dead. Keeping the
   byte store before the helper call made the store available for the `jal`
   delay slot without register bindings or inline assembly.
4. The target's call arguments and delay-slot store are one scheduling pattern,
   not evidence that all helper-call sources should be reordered. Reuse this
   mechanism only when the original assembly shows the same live value,
   byte-width store, and call boundary.

The four remaining GCC 2.7.2 mismatches in each F0089 object are exactly
`ori` versus `li`/`addiu` materializations for constants 1, 6, 3, and `0x3000`.
They are backend materialization differences, so F0089 variants and constant
materialization experiments remain suspended.

The mechanism-ranked follow-up is isolated in
`verified_mechanism_inventory_pilot_001`. It contains 14 source-free
identities: eight structural twins and six direct byte/global helpers. The
selection favors explicit byte-width fields, signed halfword predicates,
evaluation-order-sensitive merged stores, simple global-table operations, and
call-free fixed-point arithmetic. It excludes F0089, STAGE05 typed animation
initializers, existing sources, prior queues, and constant-only identities.
Structural family membership is recorded as selection evidence only; it does
not establish equivalent source code or justify promotion.

## Historical compiler/assembler fidelity investigation 001

The bounded stage audit used one raw-exact positive control
(`main:MAIN:80104ccc`) and one boundary-qualified one-word nonmatch
(`overlay:STAGE01:801dc898`). The recorded GCC 2.7.2 assembly, MASPSX output,
and GNU-as object were compared, then the same compiler assembly was replayed
through MASPSX 2.56, 2.77, and 2.86. All six replays succeeded and reproduced
the recorded object byte-for-byte for their respective control. Focused MASPSX
unit tests for literal, `$at`, NOP, and division behavior also passed.

The positive control confirms that the current PSX defaults (`-O2 -G0`,
R3000/ISA-I, soft float, little endian, PSX O32 defaults, GNU-as-compatible
output) can produce a strict raw match. The near-match shows a different stage
boundary: GCC emits a compact 22-instruction assembly, MASPSX inserts five
architectural hazard/delay NOPs, and GNU as encodes the resulting sequence.
The only qualified raw mismatch is the compiler-emitted `li v0,0x0e`, encoded
as `addiu`, versus the target's `ori v0,zero,0x0e`; it survives all three
MASPSX versions. This is GCC instruction selection or source-model evidence,
not a MASPSX-release or GNU-as encoding defect.

Register allocation, prologue/frame shape, evaluation order, and call
scheduling therefore remain pre-MASPSX GCC/source phenomena. MASPSX is still
responsible for hazard NOP insertion and pseudo expansion, and ELF section
padding remains separate from qualified function boundaries. Do not alter
profiles or reopen unsigned-literal experiments without a new stage-specific
control.
## Subsystem-oriented engine recovery 001

The compiler fidelity investigation is closed and preserved in
`analysis/reconstruction_pipeline/compiler_fidelity_investigation_001/`.
Profiles and verification infrastructure remain unchanged; the verified ledger
remains 547 identities. Count-driven reconstruction is suspended while engine
subsystems are recovered from cross-linked static and runtime evidence.

The first target is object allocation/lifecycle, centered on the STAGE00
pool-B constructor `0x801df5b8`, resident pointer `0x801b2980`, pool-B frame
loop `0x801d81b4`, and resident allocation/cleanup helpers. This chain has
constructor, ownership, collision-target, state-injection, and cleanup signals
independent of source similarity.

The preserved main-image contents at `0x8015222c` are data-like words rather
than direct function pointers, despite the STAGE00 loop indexing that address
and calling the loaded word. Existing runtime observation saw the same values
in an idle state. Consequently the pool-B type-2 handler and table-registration
path are unresolved. `0x80116574` remains a useful candidate because it consumes
the same `+0x54` state and clears `0x801b2980`, but it must not be named as the
type-2 dispatch target without a runtime load/call trace.

The complete subsystem dependency map and evidence-tiered recovery plan are in
`analysis/subsystem_engine_recovery_001/`. Static facts, runtime-confirmed
facts, and hypotheses are explicitly separated. Future source modeling should
wait for the type-2 dispatch edge and field-state trace; matching requirements
and compiler experiments remain suspended.

## Subsystem recovery correction: resident player state table

DuckStation evidence and independent MAIN disassembly identify the dedicated
resident player record at `0x8015e23c`. Its unsigned-byte state at `+0x02` is
dispatched by `0x8010c184` through 65 pointers beginning at `0x80138914` and
ending at `0x80138a14`; `0x80138a18` is data outside the table. The normalized
input word is `+0x58`, the facing byte is `+0x25`, and the movement field cluster
is `+0x0c/+0x10/+0x14/+0x18`.

The previous Pool-B evidence remains valid for a separate allocated object and
collision/target lifecycle chain through `0x801b2980`. It must not be used as
the resident player's identity without a pointer-equality trace. The first
seven resident state handlers have assembly-supported behavior candidates;
the remaining entries are intentionally left semantic-unidentified. This
subsystem work changes no compiler profile, source, or raw matching rule.

### Confirmed collision-query return contract

The implementation at `MAIN:80107204` and its callers establish a confirmed
unsigned-byte return contract. The function masks its table result to `0x3f`
before returning; callers at `801064fc`, `8010661c`, `80106740`, `8010687c`,
`8010c930`, `80117b44`, `80119058`, `8011c390`, `80123f38`, `8012a5b4`,
`8012ad70`, and `80112480` consume it as a small non-negative value, with
several callers explicitly applying `andi v0, v0, 0xff` or using unsigned
comparisons. The ABI-compatible declaration used by the player correction
pilot is therefore `u8 FUN_80107204(int x, int y)`: the implementation narrows
both arguments internally to signed 16-bit coordinates, while the returned
value is byte-width and unsigned.

This contract is independently supported by the target implementation, the
caller masks/comparisons, and the existing collision-query candidate. It
corrected the missing post-call byte normalization in `8010c930`, reducing the
preferred GCC 2.7.2 raw mismatch count from 18 to 3 and restoring its 53-word
candidate boundary, but did not resolve the remaining constant-materialization
mismatches. Do not infer additional field or ownership semantics from this
prototype, and do not reopen deferred constant-materialization cases on its
basis.

### Player-helper pilot 001 audit: shared blockers

The independent audit of `subsystem_player_helpers_001` covered 20 historical
profile rows across five untouched helpers. All 40 relocations resolved and no
strict raw match was found; only 8 rows passed independent identity/boundary
validation. The detailed per-function table and raw evidence are in
`analysis/reconstruction_pipeline/subsystem_player_helpers_001_independent_audit_report.md`.

The results reinforce three cross-pilot conclusions. First, `ori` versus
`addiu` constant materialization remains a historical compiler/code-generation
pattern and is not evidence for changing literal spelling or compiler flags.
Second, the position halfwords at `+0x0e/+0x12` cannot yet be assigned one
globally correct C signedness: helper targets use both `lh` and `lhu` forms at
those offsets, so future modeling must preserve raw halfword storage and make
signedness explicit at each evidence-supported use. Third, delay-slot placement,
temporary lifetime, store/reload order, and branch shape remain recurring
source-level causes even when structure offsets and helper relocations are
correct.

The highest-value missing facts are the runtime meanings of player bytes
`+0x68/+0x69/+0x6c/+0x72/+0x77/+0x78`, the signed width/update source of
`0x801b2988`, the runtime mapping of state-table entries 7--64, and any pointer
relationship between resident base `0x8015e23c` and the separate Pool-B chain at
`0x801b2980`. These are targeted DuckStation questions, not authorization for
speculative source variants or additional historical queues.

### Player subsystem recovery phase 002

Phase 002 static research is recorded in
`analysis/subsystem_engine_recovery_002/player_subsystem_recovery_phase_002.md`.
It preserves the phase-001 player structure, helper contracts, 65-entry table
boundary, and separate resident/Pool-B ownership model.

The unresolved player bytes `+0x68`, `+0x69`, `+0x6c`, `+0x72`, `+0x77`, and
`+0x78` are byte-width accesses. The strongest current contracts are a
`+0x68/+0x6c` animation timing pair, a `+0x69` animation/transition selector,
and a `+0x78` transition/facing gate. `+0x72` and `+0x77` remain guarded bytes
with no confirmed writer in the available exports. These are not promoted
field names.

The fixed-point fields at `+0x0e` and `+0x12` must retain access-specific
semantics. Target code uses `lh` for signed threshold/collision comparisons and
`lhu` for raw copies, masks, and alignment. Do not force a single C signedness
for either offset.

`DAT_801B2988` is a 16-bit global with signed-halfword reader semantics in
MAIN, STAGE00, and STAGE06. STAGE06 `801e4d38` writes it with `sh` at
`801e4e10`/`801e4e50` from a selector-indexed table; `801e4ce8` deliberately
uses `lhu` for one copy and `lh` for its `0xed0` comparison. No resident MAIN
initializer was found, so the first writer and boot value remain runtime
questions.

Entries 7--64 of the player table are now classified by observable dispatch,
field, helper, and transition behavior in the phase-002 report. Repeated table
aliases and shared helper bodies are not additional functions or gameplay
identities. This research phase is static-only: no source variants, historical
queues, compiler-profile changes, or ledger changes are authorized by these
findings.

### DuckStation investigation 001: player timing latch

The first phase-002 runtime observation used the resident record at
`0x8015e23c`. `MAIN:80110324` stored `0x0c` at `+0x6c` (`0x8015e2a8`), and
`80110328/8011032c` stored `1` at `+0x68` (`0x8015e2a4`). The decrement path
at `801103e4` was observed with `v0=5` and seven breakpoint hits. Completion
reached `80110404`, which clears `+0x68` in the delay slot of `jal 801048dc`
at `80110400`; the path subsequently calls `801049c0`.

This promotes only the following field contracts: `+0x68` is a
countdown-associated control latch, and `+0x6c` is an unsigned byte countdown
initialized to 12 on the observed path. The observations do not establish
exact gameplay semantics, input-mask identity, `+0x69` argument provenance, or
once-per-frame timing. They improve the source model for `80110280` and
`80110398`, anchor the latch test in `80110344`, and constrain the read in
`80110b3c`; they do not justify source edits, prototype changes, or new
compiler attempts.

The next bounded runtime question is the shared `+0x78` transition/facing
gate. Use a single watchpoint at `0x8015e2b4`; if the debugger does not report
the writer, add execution breakpoints at `MAIN:80110bc4`, `8010cab0`, and
`8010e1a0`. Capture the writing PC, player state, normalized input, and
`+0x68/+0x6c/+0x77/+0x78` values during one intro-stage transition. This is
intended to distinguish a pending-facing latch from a broader transition flag
without changing the confirmed structure model.

### Blocked `+0x78` follow-up

The targeted `+0x78` breakpoints did not trigger. Static tracing shows that
`80110bc4` is guarded by player `+0xa1 == 0`, `+0x72 != 0`, and input word
`+0x58 & 0x1000 != 0`; no tested intro-stage invocation is proven to satisfy
all three. `8010cab0` is reached through the mutually recursive
`8010c930`/`8010ca04` pair and additionally requires the terminal
`+0x66 & 0x80` path. `8010e1a0` is a state-63 motion-threshold cleanup reached
only when the computed speed byte reaches `0xc1` or higher. These are machine
conditions only; no physical-button semantics are assigned.

The complete MAIN body also contains state-initialization/cleanup stores at
`8010c870`, `8010c8e4`, `8010ce3c`, `8010ce74`, `8010cf00`, `8010d228`, and
`8010eac0`. The earlier `8010ce78` stop was the branch after the delay-slot
clear at `8010ce74`, not a writer. That state-43 initialization clears
`+0x6c` at `8010cee0` and `+0x68` at `8010cee4`, adding a second reset family
to the runtime-confirmed countdown/latch model.

`+0x78` is deferred pending a reproducible trigger. The next bounded runtime
investigation is `+0x69` provenance, using the previously successful intro
stage action sequence, a watchpoint at `0x8015e2a5`, or fallback breakpoint
`MAIN:80110378`. This can resolve the shared selector behavior in
`80110344/80110398/8010dea0/8010df88` without reopening the blocked `+0x78`
question.

## Shared animation subsystem recovery 001 — 2026-12-20

Static recovery of `MAIN:8010488c`, `MAIN:801048dc`, and `MAIN:801049c0` is
recorded in
`analysis/animation_subsystem_shared_001/investigation_report.md`.

The three helpers share the two-level table at `0x8014ff74` and the animation
surface at object offsets `+0x27`, `+0x28`, `+0x2e`, `+0x30`, `+0x31`, and
`+0x32`:

- `8010488c(a0, a1)` selects a four-byte record using the `+0x27` group and
  selector byte, then initializes the cursor, raw halfword, and both metadata
  bytes.
- `801048dc(a0, a1, a2)` selects the same record family, walks a byte-counted
  sign-tagged sequence, and reloads the cursor, raw halfword, selector, and
  `+0x32` while preserving `+0x31`.
- `801049c0(a0)` decrements the unsigned `+0x31` timer and, when it reaches
  zero, advances or sign-directed-adjusts the cursor and reloads the record
  fields.

The first record halfword is copied with `lhu` by the selectors but consumed
with signed `lh` in the advancement logic. Preserve raw storage and use-site
signedness; do not impose one global C signedness from the helper family alone.
The sign-directed pointer arithmetic is an observed sequence-control
mechanism, not a confirmed gameplay command name.

Direct-call scanning found `8010488c` in 1,348 caller identities / 1,855 sites
and `801049c0` in 1,137 / 1,239 across MAIN and every overlay. `801048dc`
appears in 122 / 144 across MAIN and every overlay except STAGE09. The report
contains module-level counts, exact MAIN caller identities, and bounded
inventory commands for the overlay caller identities. These contracts improve
the diagnosis of prior player, enemy, and object nonmatches, but do not
authorize source rewrites, compiler experiments, queue creation, or ledger
promotion. Runtime is only needed for gameplay-semantic names, not for the
recovered ABI and field behavior.

### DuckStation investigation 003: base animation selector and latch branch

The third runtime investigation anchored both `80110344` branch outcomes at
resident player base `0x8015e23c`:

- In the tested forward-walk sequence, caller `8010c404` reached `80110378`
  with `a1=0x1a`, `v0=0`, and `v1=0x1a`. The delay slot stored `0x1a` at
  `+0x69` (`0x8015e2a5`), and `80110380` still saw `a1=0x1a` before
  `8010488c`.
- In the tested jump-and-shoot sequence, caller `8010c6c0` reached `8011037c`
  with `v0=1`, `a1=6`, and `v1=6`. The preceding delay-slot store had already
  written `6` to `+0x69`; `8011037c` then incremented the local argument to
  `7` before the animation helper call.

The evidence supports `+0x69` as a stored base animation-selection candidate
and `+0x68` as the countdown-associated alternate-selection latch. It does not
support the claim that `+0x69` directly supplies the completion argument used by
`80110398`: the examined completion path constructs its own local argument and
does not load `+0x69` directly. The action labels are reproduction labels only;
they do not establish gameplay semantics or an input-mask identity.

The existing `80110344` C candidate already stores the selected byte before the
`+0x68` test and increments only the local helper argument when the latch is
nonzero. The new runtime evidence validates that source shape but does not
justify a second source attempt. Its first attempt remains deferred for the
previously audited constant-materialization and delay-slot scheduling blocker.
No related helper receives a source or prototype correction from this result
alone. This preserves the three-attempt rule and the distinction between
runtime-confirmed contracts and compiler-emission hypotheses.

### Animation contract correction 001: independently verified prototype pattern

The isolated correction pilot historical_verification_queue_subsystem_animation_pilot_001_correction_001.csv produced two independently audited strict raw matches: overlay:STAGE03:801e732c and overlay:STAGE0B:801e6dbc, both under the provisional preferred profile gcc-2.7.2-psx-o2-g0. The audit covered all eight profile objects, not just the two matching rows; six objects from GCC 2.8.0, GCC 2.8.1, and GCC 2.95.2 remained nonmatching because their ELF function symbol was 76 bytes versus the 80-byte target boundary and their resolved raw comparison had two mismatching words.

The reusable source-level pattern is evidence-supported and narrow:

- replace an old-style extern int FUN_801049c0(); declaration with extern void FUN_801049c0(int); when the caller visibly passes its animation record and discards the return value;
- preserve the existing record expression, control flow, fields, and evaluation order;
- do not infer a new timer width, constant form, or structure field from this pattern;
- require independent ELF-boundary, SHA-256, relocation, and raw-byte audit before promotion.

For the two exact objects, the corrected source emitted the target 20-word sequence, 24-byte stack frame, saved s0/ra layout, and explicit move a0,s0 delay-slot setup before the animation helper calls. The strict matches required five resolved MIPS relocations and zero unresolved fields. This pattern may be applied to other direct animation callers below the three-attempt limit, including identities that occur in an older queue which was never externally executed; queue presence alone is not an attempt or a reason to exclude the identity.

+### Animation correction applicability guards after pilot 002

Pilot 002 independently audited 80 objects across 20 identities and four profiles. It produced zero strict raw matches. Among 64 identity/profile pairs with an executed historical baseline, instruction counts were unchanged in all 64, raw mismatches improved in 17 and were unchanged in 47, and none regressed. Stack layout, branch-delay classification, and calling-convention classification were unchanged. Two GCC 2.95.2 objects changed register allocation, and nine GCC 2.95.2 token streams changed, but helper-call argument preparation and record-pointer delay slots did not change.

The prototype correction is therefore guarded. Apply it only when the call is direct, its explicit argument count and order are already established, the return value is provably discarded, the record pointer is preserved as required, and the caller's fields, branches, tables, and evaluation order are independently supported. Do not apply it to true zero-argument calls, two-argument calls to the three-argument 801048DC contract, indirect calls, return-value consumers, or handlers with unresolved structure accesses. The pilot-001 exact wrappers had a preserved record in s0, short predicate/branch control flow, no new field hypotheses, and a target-sized GCC 2.7.2 body; those are structural prerequisites, not optional similarities.

The complete static caller inventory is larger than the local source-backed inventory. The assembly exports count 1,348 / 1,855 for 8010488C, 122 / 144 for 801048DC, and 1,137 / 1,239 for 801049C0. The local scan found 333 manual C files and 180 deduplicated identities, with 73 identities represented by multiple source variants. The gap is mostly unreconstructed callers, plus assembly-only, aliased, indirect, and otherwise non-textual helper references. The 180 count is reconstruction coverage, never a replacement for the static caller inventory.
### Fresh untouched subsystem pilot 001 selection

Animation prototype pilot 002 correction 001 is closed as an independently audited non-promotion: 80/80 objects reached raw comparison, strict and canonical matches were both zero, unresolved relocations and SHA failures were zero, and 58 objects had an identity-boundary failure. Among 64 objects with an executed baseline, 17 raw mismatch counts improved, 47 were unchanged, and none regressed. Its applicability guards remain active.

The fresh MAIN/all-overlay inventory ranks untouched identities only after excluding verified rows, prior attempts, pending queues, explicit blockers, ambiguous boundaries/subsystems, SDK artifacts, and unresolved indirect calls. The first bounded pilot uses 20 assembly-guided C89 sources with direct recovered animation, movement, or object-helper contracts. They remain pending historical verification; no ledger identity is promoted from modern results.
### Fresh untouched subsystem pilot 001 audit and pilot 002 ranking

The fresh untouched pilot 001 independently verified overlay:STAGE03:801dc174 and overlay:STAGE08:801d8558 under GCC 2.7.2. Both are 21 instructions / 84 bytes with four resolved relocations, zero unresolved relocations, zero raw mismatches after resolution, and equal resolved SHA-256 values. Their reusable pattern is a lifecycle byte branch into module-local state helpers followed by the confirmed FUN_80104A68(object) call. This pattern requires the same direct object contract and must not be generalized to unrelated animation-only handlers.

The other 18 identities remain one-attempt nonmatches. Their primary blockers are recorded in the pilot report: boundary/emitted-count differences, constant materialization and evaluation order, byte-width/prototype handling, fixed-point or related-record field semantics, helper argument preparation, and source branch scheduling. They are excluded from the next pilot unless new evidence justifies a retry under the three-attempt rule.

Pilot 002 ranking begins with untouched residual identities from the existing ranked inventory and weights the independently verified F0217 lifecycle/visibility family, direct confirmed helper contracts, explicit structure accesses, and simple control flow. It contains no pilot-001 identity and no previously attempted candidate.
### Untouched batch comparison and lifecycle-branch selection guard

Untouched batches 001 and 002 each verified 2/20 identities, for 4/40 strict matches overall. All four were GCC 2.7.2 matches of the same F0217 pattern: a lifecycle-byte branch into module-local helpers converging on the verified FUN_80104A68(object) call, with a 21-instruction / 84-byte boundary and four fully resolved relocations. The other 36 direct animation-helper candidates failed, so a generic animation call is not a sufficient selection feature.

Future ranking gives priority to object-management candidates with multiple confirmed shared contracts, especially related-record operations combining animation, visibility, and movement helpers. Short lifecycle branches remain preferred, but candidates lacking confirmed related-record field semantics or helper argument contracts stay below the high-confidence tier. Failed identities remain excluded unless new evidence justifies a retry under the three-attempt rule.

### Fresh untouched subsystem pilot 003 audit and pilot 004 guard

Fresh untouched pilot 003 independently audited 80 historical objects and
promoted eight strict raw matches: `STAGE09:801db6f0` and `STAGE0D:801f47b0`
(F0656), `STAGE04:801e4044` and `STAGE0D:801e2ca0` (F0412),
`STAGE07:801dd89c` and `STAGE0D:801f3854` (F0551), and
`STAGE07:801ddb40` and `STAGE0D:801f3af8` (F0555). All were GCC 2.7.2
profile matches with valid ELF boundaries, complete relocation resolution,
zero resolved raw mismatches, and equal resolved SHA-256 values. There were no
canonical-only promotions, SHA failures, relocation failures, unresolved
relocations, duplicate identities, or compile/object-tool failures.

The higher 8/20 rate was structural: four paired overlay families had repeated
control-flow templates, explicit byte/halfword widths, direct helper contracts,
preserved delay-slot argument preparation, and no indirect calls. F0656's exact
pattern is a related-record copy plus animation/visibility/movement operation;
F0412 is a short signed-state and related-byte lifecycle guard; F0551 and F0555
are byte-state helper branches converging on `FUN_80104A68(object)`. These are
selection guards, not generic templates for unrelated handlers.

There are no remaining untouched members of F0217, F0656, F0412, F0551, or
F0555. All members in those families are either strict verified anchors or are
represented in the promoted set. The 12 batch-003 nonmatches retain their
individual profile rows and one-attempt histories and are not requeued.

Pilot 004 is bounded to 20 genuinely untouched identities. It prioritizes
untouched structural twins F0120, F0408, F0566, F0475, F0139, F0546, and F0403,
then selects five individual functions with direct field/helper evidence. The
selection requires available assembly, no prior attempts or manifests, no
ledger identity, resolved direct calls, and explicit field/control-flow
evidence. C89 and modern compilation passed for all 20; modern nonmatches remain
pending historical verification and are not promotions. The queue is isolated
under `historical_runs/subsystem_fresh_untouched_004/` and must be audited from
the raw manifest before any promotion.

### Fresh untouched subsystem pilot 004 audit and pilot 005 selection guard

Pilot 004 independently audited 80 historical objects and promoted five strict
raw identities: `STAGE01:801e2318` and `STAGE0D:801dbb6c` (F0120),
`STAGE01:801e36fc` and `STAGE0A:801e0828` (F0139), and
`STAGE05:801e3ba0`. All five were GCC 2.7.2 results with exact ELF function
boundaries, independent resolved SHA-256 equality, complete relocation
resolution, and zero resolved raw mismatches. The profile CSV reported these
rows as nonmatching, so promotion relied on the independent raw-manifest audit
and preserved the profile-level reports.

F0120 and F0139 demonstrate a second reusable mechanism beyond F0217 and the
batch-003 related-record families: a short byte-state dispatch into a local
helper, followed by a confirmed animation predicate and a visibility/animation
choice. F0120 uses object byte `+0x02`; F0139 uses object byte `+0x01`.
`STAGE05:801e3ba0` demonstrates a compatible standalone flag branch on byte
`+0x07` followed by local state work, `FUN_80104A68(object)`, and the confirmed
predicate. These patterns require direct calls, explicit unsigned byte access,
preserved call argument order/delay slots, and no indirect calls. They do not
justify changing unrelated prototypes, field types, or constant forms.

Across fresh untouched batches 001–004, strict success was 2/20, 2/20, 8/20,
and 5/20 respectively: 17/80 identities overall. The demonstrated successful
families are F0217, F0656, F0412, F0551, F0555, F0120, F0139, plus the
single compatible `STAGE05:801e3ba0` mechanism. Generic shared-helper calls
remain insufficient; paired overlay structure, explicit field widths,
simple control flow, and stable delay-slot preparation are the selection
guards.

There are no remaining untouched F0120 or F0139 members. All 15 pilot-004
nonmatches retain their profile results and three-attempt histories and are
excluded from speculative retries. Pilot 005 therefore selects 20 new
untouched identities from paired families F0038, F0132, F0211, F0483, F0214,
F0107, F0231, F0345, F0415, and F0215. Their evidence is explicit allocator,
lifecycle, fixed-point, child-link, or state-transition structure; the queue
contains no verified or previously attempted identity.

### Fresh untouched subsystem pilot 005 audit

Pilot 005 independently audited 80 historical objects and produced zero strict
matches. All objects compiled and reached raw comparison under all four
profiles; the failure was reconstruction/code-generation, not a missing
profile, relocation failure, or object-tool failure. Sixty-six objects had an
emitted boundary/instruction-count failure, while the remaining 14 had valid
boundaries but genuine raw mismatches. SHA checks, relocations, and unresolved
relocation counts were clean.

The 14 boundary-valid failures expose the current limits of structural-family
selection. F0038, F0483, and F0231 differ at exact constant words (`ori`
materialization in the target versus signed-immediate materialization in the
candidate). F0211 differs in branch polarity and local helper path layout.
F0214 and F0107 diverge in saved argument registers, prototype/argument order,
and signed fixed-point evaluation. F0345 and F0415 emit different lifecycle
branch/timer shapes. F0215 still lacks enough signedness, field-width, and
child-link ordering evidence. These are not justified by new compiler flags or
unsigned-literal formatting experiments.

Pilot 005 sources, results, and attempt histories are preserved. No identity was
promoted and the ledger remains at 567. The dynamic inventory now records the
completed attempts and excludes these functions from speculative retries. The
next session should perform static diagnosis of the low-mismatch constant and
branch cases first, then revisit prototype or field-layout questions only when
new assembly evidence supports a correction. No new historical batch should be
opened merely to test the existing hypotheses.
