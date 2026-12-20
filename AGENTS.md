# Mega Man 8 PS1 matching-decompilation rules

This repository is a Codex-operated research reconstruction. Do not require
Claude Code, Claude subscriptions, plugin hooks, or Claude-specific runtime
services. Use the repository's Python tools, local shell, and documented
external inputs.

## Project mission

Recover Mega Man 8 as maintainable, readable C source that reproduces the
original PlayStation machine code through historically appropriate
compilation. Develop reusable decompilation automation alongside the game
reconstruction. Prioritize correctness, reproducibility, evidence, and
long-term maintainability over function counts.

## Non-negotiable rules

- Never modify original game binaries, overlay BIN files, proprietary Psyq SDK
  files, or Ghidra projects. They are external read-only inputs.
- Never commit or distribute original game bytes, extracted copyrighted assets,
  proprietary SDK files, compiler binaries, or Ghidra databases in this
  repository. Local ignored/external tool caches may be used when documented.
- Never fabricate matches, evidence, function identities, or gameplay
  semantics. An unresolved hypothesis must be labeled as such.
- Never weaken verification requirements to increase progress.
- Never promote a canonical-only match as a strict raw-byte match.
- Preserve every previously verified function, source, report, and exact
  anchor unless an explicit audit proves the artifact itself is defective.
- Identify every function by `(module, original virtual address)`. The main
  image is `MAIN`; overlays include `DEMO` and `STAGE00` through `STAGE0D`.
- Do not merge overlay namespaces. All 15 overlays use the shared
  `0x801d8000` load region at different times, so an address alone is not an
  identity.
- Do not count duplicate identities, compiler-profile observations, repeated
  queue rows, aliases, or source variants as additional recovered functions.
- Do not commit or push without explicit user authorization.
- Do not replace established architecture, comparison rules, or tooling
  without independent evidence and explicit approval.

## Evidence hierarchy and terminology

Use evidence in this order:

1. Original executable and overlay machine code.
2. Confirmed runtime observations and traces.
3. Independently verified historical compilation results.
4. Assembly-supported static analysis.
5. Cross-function and cross-module structural evidence.
6. Ghidra-generated pseudocode or exports.
7. Unverified hypotheses.

Clearly label each statement as a confirmed fact, strong inference, weak
hypothesis, or unresolved question. Ghidra output is useful evidence and a
starting point, not proof of source semantics. Structural family membership
does not establish equivalent source code.

Keep these claims separate:

- C reconstruction status: whether a readable, hand-authored C source exists
  and compiles.
- Modern canonical status: whether the modern harness emits the same
  normalized instruction sequence.
- Raw status: whether object words agree with the target after only explicitly
  justified relocation handling.
- Historical status: whether a pinned historical profile independently
  reproduces the target.
- Assembly fallback status: whether a handwritten assembly fallback matches.

None of these statuses may be inferred from another. An assembly fallback can
be byte-verified but is never reconstructed C. A raw match is not, by itself,
proof that the source is semantically complete.

## Repository boundaries and identity

The repository's main areas are:

- `src/`, `include/`: project source and compatibility headers.
- `reconstruction/manual_candidates/`: new assembly-guided C sources and
  bounded correction variants.
- `reconstruction/assembly/`: explicit assembly fallbacks, kept separate from
  C reconstruction.
- `exports/` and `overlay_exports-production/`: read-only analysis exports.
- `reference/`: inventories, classifications, overlay entry points, and
  metadata.
- `analysis/`: ledgers, manifests, compiler matrices, raw audits, and research
  reports.
- `config/`: pinned compiler profiles, raw-manifest schema, and validated
  correction-pattern metadata.
- `tools/`: probes, compilation, canonical comparison, raw comparison,
  historical queues, audits, and ledger reconciliation.
- `docs/`: project state, memory/layout research, compiler knowledge, and
  workflow documentation.

Original inputs must remain outside the checkout and be supplied by explicit
paths. Local manifests may point to them, but must remain ignored and must not
be replaced with personal paths in committed examples.

## Reconstruction workflow

### 1. Establish identity and evidence

Before authoring or changing a function, confirm its module, original virtual
address, target assembly, function boundary, calls, globals, relocations, and
any runtime evidence. Use the original assembly as the primary source model.
Keep resident and overlay references separate and qualify all cross-module
references.

Consult `docs/engine_compiler_knowledge_base.md` before changing shared
structures, ABI assumptions, field widths, global declarations, or
compiler-sensitive source forms. Record assumptions and confidence in the
manifest or research report.

### 2. Author readable C

New reconstruction work must be hand-authored from target assembly and stored
under `reconstruction/manual_candidates/` with an explicit
`Assembly-guided manual reconstruction` provenance marker. Do not resume bulk
candidate generation or copy a Ghidra export and call it a reconstruction.

Use small, independent, evidence-bounded batches. Preserve the original
candidate when testing a correction; put a variant in a separate source path.
Each batch must have its own manifest, modern report, raw-byte report, and
mismatch-correction record. Queue only new or modified sources.

Model C types, field widths, signedness, evaluation order, prototypes,
constant widths, global address forms, and helper calls from the assembly.
Prefer simple shared families and subsystem evidence, but verify every member
independently. Do not add `volatile`, artificial work, inline assembly, or
fake semantics solely to force an instruction sequence.

### 3. Run the modern lane

Preserve the existing GCC 12.4.0 compatibility harness:

```text
mipsel-linux-gnu-gcc 12.4.0
-mips1 -mfp32 -mabi=32 -mno-abicalls -fno-pic -G0
-O2 -fno-builtin -fno-stack-protector -mno-mips16
```

Compile each source independently and run both the canonical matcher and the
raw lane when an external raw manifest is available. The canonical matcher may
normalize presentation aliases, labels, register spelling, and other
documented textual forms; it must retain meaningful registers, immediates,
memory offsets, branches, calls, and delay slots. Similarity scores are for
diagnosis only; exact canonical equality is the match criterion.

Do not begin a broad/top-100 campaign unless `tools/integration_gate.py`
authorizes the modern campaign. The gate reports modern campaign authorization
and historical verification authorization separately. A historical blocker
does not make a modern match definitive, and a passing modern gate does not
identify the original compiler.

### 4. Investigate mismatches

For a nonmatch, inspect the first difference and the complete target/compiler
assembly. Compare C types and evaluation order, register allocation, frame
shape, call arguments, delay-slot scheduling, constant materialization,
function boundaries, raw mismatch words, and relocation records.

Treat a relocation-bearing row as a genuine mismatch unless every remaining
instruction word agrees after an explicitly supported relocation is resolved
or masked. Treat section padding separately from the qualified ELF `FUNC`
boundary. Do not use a changed similarity score or a resolved address as a
promotion shortcut.

After reasonable evidence-backed attempts, record a compiler/backend,
register-allocation, scheduler, ABI, boundary, or unresolved-structure blocker
and defer the source. Do not keep generating variants without new evidence.

### Campaign controls

- Apply a maximum of three source-level attempts per `(module, virtual
  address)` in a bounded campaign, counting the initial reconstruction and
  each evidence-backed correction. After the third unsuccessful attempt,
  record the blocker and defer the identity; a new attempt requires a new
  target, runtime, type/layout, or compiler-stage fact and an explicit ledger
  retry record.
- Refresh candidate ranking and progress from the current ledger, manifests,
  historical queues, and modern status reports before selecting work. The
  ledger is the dynamic source of truth for attempted, pending, verified,
  deferred, and duplicate identities; never infer progress from source-file
  counts or compiler-profile rows.
- A pilot may contain at most 20 identities and must be evidence-supported:
  each selected function needs an assembly-supported source model, a confirmed
  structure access or shared helper contract, and a documented selection
  reason. Keep complex or semantically unresolved state handlers below
  high-confidence shared helpers unless the evidence directly supports them.
  Pilot authorization does not lift the suspension on speculative bulk
  campaigns.

### 5. Run historical verification incrementally

Use only locally obtained, lawfully redistributable historical build inputs.
The pinned profiles in `config/compiler_profiles.json` are the authority for
compiler paths, flags, assembler, MASPSX, and environment variables. Do not
  add old compilers, assembler binaries, Psyq SDKs, or game data as tracked
  project artifacts; use only the documented local ignored/external caches.

Run `tools/check_historical_compatibility.py` before invoking old compilers.
Shared headers must be self-contained through quoted local includes, use C89
syntax and repository-local integer aliases rather than `<stdint.h>`, avoid
packed pragmas and host-dependent types, and include portable checks for
verified PS1 record size/alignment where relevant. Historical staging copies
quoted includes recursively into an isolated per-profile/per-function
directory; header hashes are part of the compile fingerprint.

Every historical run must use an explicit queue and an isolated result
namespace:

```text
python3 tools/run_historical_queue.py \
  --queue <queue.csv> \
  --source-root reconstruction/manual_candidates \
  --results-dir analysis/reconstruction_pipeline/historical_runs/<queue-name> \
  --workers 4 --reuse --resolve-symbols
```

Never substitute a completed 400-function queue for an incremental queue, and
never overwrite completed batch or correction reports. `--reuse` is allowed
only when source, quoted-header dependencies, compiler, assembler, MASPSX,
flags, profile, and other recorded fingerprints match. Use bounded workers
only with isolated function work directories.

Keep historical profiles as separate controls. GCC 2.7.2 is the provisional
preferred profile because it is strongest on the calibrated dispatch and
subsystem samples, but this is not definitive compiler identification. Retain
GCC 2.8.0, GCC 2.8.1, and GCC 2.95.2 in historical queues unless a documented
experiment explicitly narrows the profile set. The tested MASPSX and
`expand-div` variations do not justify changing the pinned profile on their
own.

Classify results accurately:

- `compile-failed`: the source did not compile under a profile.
- `object-failed`: compilation succeeded but assembly/object generation or
  object tooling failed.
- `nonmatching`: a complete object reached comparison and differs.
- `missing-profile-result`: the profile report is absent or incomplete.
- `profile-matching` / `profile-raw-matching`: a profile matched canonical or
  strict raw criteria respectively.

A complete profile report containing repeated source compile errors has zero
profile failures; source failures are not profile failures. Missing includes,
C89 parse errors, compiler crashes, and object-tool failures are not genuine
instruction mismatches.

### 6. Audit and promote conservatively

Before changing the consolidated ledger, independently audit returned objects
with `tools/audit_historical_queue_objects.py` and reconcile with
`tools/reconcile_campaign_ledger.py`. Promotion requires, at minimum:

- exact `(module, virtual address)` identity;
- a qualified target and candidate ELF `FUNC` boundary;
- independent target and candidate SHA-256 checks;
- strict raw equality, with only supported and explicitly resolved relocation
  fields;
- zero unresolved relocations;
- source provenance and queue identity with no duplicate ledger key.

Canonical-only matches remain canonical-only. Raw-exact/canonical-mismatched
rows must retain both statuses rather than being normalized into a canonical
match. A compiler profile match is evidence for that profile/function row,
not a second recovered function. Preserve the source, object audit, raw
details, profile report, and prior status history.

## Verification tools and normal checks

Use the smallest relevant check for the task. The normal external-input gate
is:

```text
python3 tools/psx_probe.py --main <external SLUS_004.53> --overlay-dir <external OVL> \
  --entry-csv reference/overlay_entry_points.csv \
  --classification reference/function_classification.csv \
  --output analysis/reconstruction_pipeline/psx_probe.json
python3 tools/compiler_matrix.py
python3 tools/reconstruction_ledger.py init
python3 tools/integration_gate.py --main <external SLUS_004.53> --overlay-dir <external OVL>
```

Run `reconstruction_ledger.py init` only when intentionally rebuilding the
base pipeline metadata; it is not a substitute for importing or auditing a
historical queue.

Relevant tool contracts:

- `tools/psx_probe.py` reads external main/overlay inputs and records metadata;
  it must not alter those inputs.
- `tools/reconstruct_pipeline.py` compiles candidates and writes only under
  `reconstruction/build/` and `analysis/reconstruction_pipeline/`.
- `tools/integration_gate.py` checks the 15-module identity policy, the
  10-function modern pilot, nine family comparisons, compiler matrix, and
  separate historical readiness.
- `tools/psx_raw.py` compares target and candidate object words. It masks only
  explicitly reported relocation fields; symbol resolution requires explicit
  symbol evidence or address-suffixed symbols. Unsupported and unresolved
  relocations remain visible.
- `tools/check_historical_compatibility.py` is the C89/include preflight.
- `tools/run_historical_queue.py` executes only an explicit, isolated queue
  and records profile reports, failure classes, elapsed time, and throughput.
- `tools/audit_historical_queue_objects.py` independently checks identity,
  boundary, hashes, relocations, and raw bytes.
- `tools/reconcile_campaign_ledger.py` promotes only independently audited
  strict raw rows and deduplicates by module/address, including `:variant:`
  identities.
- `tools/mismatch_correction.py` records retry/action rows; it does not
  rewrite candidate C automatically.
- `tools/overlay_link_plan.py` keeps one overlay's relocatable link plan
  module-qualified and never silently merges the 15 overlays.

## Reusable patterns and their limits

The following patterns have independent evidence and may guide a new bounded
experiment, but each new function still requires independent verification:

- Direct indexed callback tables: when target assembly shows a scaled
  `sll index,2`, a word `lw`, `jalr`, and a callback-only tail, a typed
  `void (*)(void)` array with direct `TABLE[index]()` indexing can replace a
  decompiler scalar-byte/function-pointer cast. Preserve selector width,
  table address, module identity, and relocations. Do not apply it to `jr`
  switch tables, state-machine post-dispatch work, unresolved tables, or
  incompatible signatures. This pattern produced the 100-function strict
  dispatch milestone under GCC 2.7.2, while other profiles remained controls.
- Unsigned byte-wrap constants: an explicit `+ 0xf8u` form is supported only
  where target bytes, field width, and modulo-256 semantics agree; it is not a
  general signedness rewrite.
- Signed halfword globals: a known global may be declared `short` when the
  target independently proves an `lh`; do not generalize from one symbol to a
  family without load-width and layout evidence.
- Post-helper object-pointer copies: helper call order, object field offsets,
  explicit halfword widths, and conditional reset calls can be a useful source
  model for similarly shaped wrappers, but helper targets and boundaries must
  be reverified per function.
- Live temporaries and call-delay stores: F0089 evidence supports preserving a
  value across a helper call, using the proven byte-width field, and placing a
  store before the call when the target has the same scheduling shape. These
  are partial source mechanisms, not a claim that every similar function will
  match.

Do not propagate a pattern merely because functions share a family ID, field
offset, instruction count, or decompiler shape. State the exact target-side
guard that makes the pattern applicable and keep the correction in its own
manifest and queue.

## Negative evidence and stop conditions

The following findings are permanent cautionary evidence:

- The broad 90-function family campaign and its literal-materialization
  correction produced zero strict raw matches; the correction left candidate
  bytes unchanged. Structural family membership is not source equivalence.
- A representative 20-function correction batch produced zero canonical or
  raw matches. F0089 corrections reduced mismatches and reached the target
  boundary under GCC 2.7.2, but produced zero strict matches; remaining
  `ori` versus `li/addiu` differences are compiler/backend evidence.
- The 14-source mechanism inventory reached raw comparison for all profiles
  and promoted zero identities. Do not reopen F0089, typed animation
  initializer, or constant-only variants without new target evidence.
- MASPSX 2.56, 2.77, and 2.86 replayed the same recorded compiler assembly
  identically on the bounded fidelity controls. MASPSX is responsible for
  supported pseudo/hazard transformations, but recurring register allocation,
  frame shape, literal selection, and call scheduling originate in the C
  model or GCC stage. Do not change profiles to explain a source-stage
  mismatch without a new stage-specific control.
- Historical profile disagreement is meaningful compiler evidence, not a
  failed profile. A successful older-profile match does not require GCC 2.95.2
  to match the same source.

When an experiment has no independent improvement, close it as negative,
preserve its reports, and return to structure/prototype/runtime evidence.
Never weaken raw comparison, ignore unresolved relocations, add artificial C
operations, or inflate a batch to make the result look productive.

## Current operating hold

The latest checked project-state and research artifacts report 547 unique
historically verified module/address identities. Count-driven and bulk
candidate generation remains suspended. Current work is subsystem-oriented or
bounded diagnosis-driven research, with readable assembly-guided C, preserved
exact anchors, independent modern reports, and incremental historical queues.
The subsystem engine-recovery notes keep runtime-confirmed facts separate from
static hypotheses; do not promote unresolved dispatch or ownership semantics.

Before creating any new batch, read the current sections of:

- `docs/reconstruction_project_state.md`;
- `docs/engine_compiler_knowledge_base.md`;
- the relevant ledger files under `analysis/reconstruction_pipeline/ledger/`;
- the relevant manifest and prior closeout/audit reports.

The current state may authorize a narrow subsystem experiment, but it does not
authorize a new bulk campaign by itself. Preserve all completed queue
namespaces and exact anchors when doing so.

## Git, privacy, and handoff

Before any requested commit or handoff, inspect `git status --short`, the
complete diff, and the complete changed-file list. Confirm that no external
game input, SDK file, compiler binary, generated object/build output, personal
absolute path, credential, or private key entered the tree. Report unavailable
external inputs and every distinct verification status. Do not commit or push
unless the user explicitly authorizes that operation.
