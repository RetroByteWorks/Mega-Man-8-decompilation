# Scalable MM8 matching-decompilation pipeline

Date: 2026-12-15  
Status: bounded pilot and historical matrix infrastructure established; modern
top100 reconstruction is authorized while historical verification remains a
separate final-status gate. Bulk campaign generation is suspended; development
now proceeds through small assembly-guided C batches with incremental
historical queues.

## Objective

Reduce manual work across the 5,364 exported functions by ranking simple unidentified functions, grouping them by the existing 658 cross-overlay families, compiling candidate C implementations, comparing generated MIPS, and recording results without modifying the original analysis artifacts.

## Existing evidence

- `analysis/overlay_comparison/function_fingerprints.csv`: 5,364 functions with instruction, branch, call, load, store, and family metadata.
- `analysis/overlay_comparison/function_families.csv`: 658 existing structural/exact families.
- `analysis/overlay_comparison/family_members.csv`: family membership.
- `reference/function_classification.csv`: SDK, startup, wrapper, synthetic, and unidentified classifications.
- `exports/c/` and `overlay_exports-production/*/c/`: existing Ghidra C exports.
- `exports/asm/` and `overlay_exports-production/*/asm/`: existing assembly exports.

The candidate selector excludes known SDK/synthetic/startup/runtime classes and retains rows classified as `unidentified_game` or not yet classified. It currently finds 4,359 unidentified functions with assembly available; the top 100 and pilot 10 are generated, not manually selected.

## Complexity classifier

`tools/classify_reconstruction_candidates.py` calculates a reproducible score from:

```text
instruction_count
+ 2 * branch_count
+ 3 * call_count
+ 0.5 * (load_count + store_count)
+ 0.25 * dependency_count
```

Dependencies include address-like assembly references and symbolic C-export references. The score is a ranking heuristic, not a semantic difficulty proof. Family size is retained as grouping metadata and is not used to claim equivalence.

Generated inventories:

- `analysis/reconstruction_pipeline/function_complexity.csv`
- `analysis/reconstruction_pipeline/top100_reconstruction_candidates.csv`
- `analysis/reconstruction_pipeline/pilot10_manifest.csv`
- `analysis/reconstruction_pipeline/candidate_groups.csv`

## Pilot batch

The pilot consists of the ten lowest-complexity unidentified functions with usable assembly. It deliberately includes repeated simple family members so the family-testing path is exercised. The initial candidates are seeded from existing Ghidra C exports only to validate compilation and matching infrastructure; they are not promoted as reconstructed source.

The pilot is not evidence that GNU-generated code matches the original compiler. A successful exact match is required before a candidate can enter `matching` status.

Pilot result on 2026-12-15:

- 10/10 candidate sources compiled successfully with `mipsel-linux-gnu-gcc`.
- 10/10 matched their target instruction sequences after canonicalization.
- 10/10 had a sequence ratio of `1.0000`.
- The family test produced 9/9 matching candidate-to-member comparisons for family `F0364`; one pilot candidate has no family ID.
- The matcher normalizes GNU register syntax, decimal/hex immediate spelling, Ghidra underscore mnemonics, and the GNU `sltu` immediate alias. It does not discard meaningful registers, offsets, branches, calls, or delay slots.

These results validate the pipeline mechanics and the simple leaf-function profile only. They do not promote the candidates to definitive source reconstructions or establish that the original executable was built with GNU tools.

## Historical compiler and target ABI

The local repository classifies 779 exports as Sony Psy-Q SDK code, and the target is a PlayStation R3000-era MIPS executable. The historical compiler family to investigate is Psy-Q SDevTC `CCPSX` with `ASMPSX`, not modern GCC. The SDevTC developer reference documents `CCPSX` as a driver for preprocessing, C compilation, assembly, and linking; documents `-O0`, `-O1`, `-O2`, and `-O3`; and documents `-mgpopt`/`-G0` control over small-data and `gp`-relative addressing. See the [SDevTC developer reference](https://psx.arthus.net/sdk/Psy-Q/DOCS/Devrefs/sdevtc.pdf) and [PlayStation Developers Guide](https://psx.arthus.net/sdk/Psy-Q/DOCS/TECHNOTE/scee_dev.pdf).

The working GNU compatibility profile is:

```text
-mips1 -mfp32 -mabi=32 -mno-abicalls -fno-pic -G0
-O2 -fno-builtin -fno-stack-protector -mno-mips16
```

This is a harness profile, not a historical claim. GCC documents `mips1` as the MIPS-I ISA selection and `-mabi=32` as the 32-bit ABI family; see the [GCC MIPS options reference](https://gcc.gnu.org/onlinedocs/gcc/MIPS-Options.html). The PS1 compiler version, exact Psy-Q options, assembler scheduling behavior, register allocation behavior, and overlay-specific `gp` policy are not established yet.

## Matching methodology

Each candidate is compiled to assembly and an object file. The matcher compares:

1. instruction count;
2. ordered opcode and operand tokens;
3. delay-slot placement;
4. registers and immediate offsets;
5. load/store and branch structure;
6. exact canonical sequence status;
7. sequence similarity for diagnosis only.

Address and symbol decorations are normalized, but immediates, registers, memory offsets, and delay slots remain significant. `matching` requires exact canonical token equality. `nonmatching` means the generated code differs; it does not prove the C semantics are wrong.

Every candidate with a family ID is also compared independently against every available member of that family. Family membership is a test target, not an assumption that all members are equivalent.

## Automated workflow

```text
1. classify_reconstruction_candidates.py
2. author or revise reconstruction/candidates/<function-key>.c
3. reconstruct_pipeline.py --compare
4. inspect pilot10_status.csv and pilot10_family_tests.csv
5. revise only candidate sources
6. rerun compile/match/register
7. promote matching candidates for review
8. scale to top100 after the modern campaign gate passes
9. queue modern candidates for historical profiles outside the sandbox
```

The pipeline writes only under `reconstruction/build/` and `analysis/reconstruction_pipeline/`. It does not write Ghidra projects, original exports, original binaries, or emulator memory.

## Active manual-batch workflow

1. Select a small set of simple unidentified functions, favoring shared
   function families and retaining `(module, virtual address)` identity.
2. Author C directly from loads, stores, control flow, types, constants,
   delay slots, and known call signatures. Do not copy the existing export
   prologue or label the source as generated.
3. Compile every source independently with the modern harness and run both
   canonical and `psx_raw.py` comparisons.
4. Use the first difference, compiler assembly, object words, register
   allocation, and scheduling to make bounded corrections. Record stubborn
   compiler-specific mismatches and continue with the next source.
5. Write an incremental historical queue containing only new or modified
   sources. Invoke `tools/run_historical_queue.py` with an explicit `--queue`,
   isolated `--results-dir`, bounded `--workers`, and `--reuse` when
   fingerprints permit. Historical profile results remain separate from
   modern and raw status, and the completed 400-function queue is not rerun
   for batch edits.

Batch 001 contains the manually re-authored historical-match set and two
repaired compile failures. Batch 002 contains 25 new family-focused sources;
its status and raw evidence are in `manual_batch_002_status.csv`.

## Status model

- `unreconstructed`: no candidate source exists.
- `reconstructed`: candidate source exists but has not compiled successfully.
- `compilable`: object and assembly output were produced.
- `matching`: canonical generated sequence exactly matches the target export.
- `nonmatching`: compile failure or generated sequence differs from target.

Status is recorded in `pilot10_status.csv`; future batches should use the same fields and preserve prior status rows as history rather than overwriting them.

## Current blockers before definitive status

1. Fresh invocations of the installed 32-bit old-GCC profiles are terminated by the current WSL host with `SIGSYS` on compat syscall 384 before producing assembly; the historical verification gate remains blocked, but modern campaign work continues and queues candidates for external testing.
2. Historical profiles tie at 5/10 canonical pilot matches in the preserved successful run; that evidence does not identify the original compiler.
3. The local GNU MIPS compiler is useful for pipeline validation but may differ in scheduling, register allocation, prologues, ABI setup, and delay-slot choices.
4. The Ghidra C exports contain unresolved `FUN_`, `DAT_`, and SDK dependencies. The 20-row matrix uses explicit compile-only stubs for toolchain coverage; those stubs are not reconstructions or semantic evidence.
5. Exact byte matching is not yet possible for candidates whose source depends on unresolved global declarations or resident call prototypes.
6. A semantic equivalence test is not implemented yet; instruction matching is intentionally stricter and more limited.

Modern campaign waves may continue while `modern_campaign_authorized` is true.
`tools/run_historical_queue.py` must report historical profile matches before a
candidate receives `historically-verified-candidate`; the current host runtime
blocker prevents that final promotion.

## Diagnosis-driven historical queue workflow

`tools/audit_codegen_diagnosis_pilot.py` independently audits returned queue
objects and emits correction provenance, pattern applicability, and a SHA
defect guard. `tools/reconcile_campaign_ledger.py` groups generated
`:variant:` identities by module/address before promotion, so compiler-profile
rows and case-only module aliases cannot duplicate the verified ledger.

`tools/prepare_codegen_diagnosis_pilot.py` loads only patterns marked
`validated` in
`analysis/reconstruction_pipeline/compiler_codegen_pattern_knowledge_base.json`.
It preserves the original source, rewrites only evidence-backed declarations
or equivalent control-flow forms, runs modern object/raw checks, and emits a
separate incremental historical queue. The current bounded queue is
`analysis/reconstruction_pipeline/compiler_codegen_diagnosis_batch_002/`;
its 13 candidates pass the C89 preflight. Use the queue-specific command in
the project-state entry, not a completed 400-function queue. Do not expand
the batch until returned historical results independently justify a pattern.

The completed batch-002 audit covered 52 objects and promoted three unique
identities. Its nonmatching classification separates emitted-size boundary
failures from boundary-qualified code-generation mismatches and records
section padding independently. The engine does not treat raw equality,
section padding, or a resolved relocation as a promotion shortcut. Batch 003
contains only the two cross-module `DAT_801d2928` signed-halfword extensions;
it is ready for the queue-specific external command recorded in project state.

## Diagnosis batch 003 audit and batch 004 handoff — 2026-12-17

Batch 003's eight historical objects were independently checked against
module/address identity, ELF boundaries, raw bytes, resolved-byte SHA-256, and
relocations. Both two-source identities had exact 68-byte function boundaries;
the additional 12 bytes were section padding. No boundary, SHA, duplicate,
alias, or relocation defect was found. The signed-halfword declaration fixed
the `lui`/`lh` materialization, but did not fix the branch polarity or the
swapped `addiu` bodies. GCC 2.95.2 also selected a different temporary
register. The ledger therefore remains at 426.

The diagnosis engine now records these as separate source reconstruction,
branch scheduling/body-order, and register-allocation findings rather than
attributing them to relocation tooling. A bounded batch 004 composes the
independently supported width and branch corrections for the same two
identities. It has passed modern compilation and C89 checks and is intentionally
stopped before external historical execution. The remaining inventory ranks
50 candidates across seven recurring categories; no blind variant generation
was resumed.

## Batch 004 audit and indexed-dispatch pilot — 2026-12-17

Batch 004 independently verified two new module/address identities from six
strict object/profile rows. ELF boundaries, original bytes, resolved-byte
SHA-256 values, and relocations all passed; the ledger is now 428 unique
functions. The signed-halfword plus branch-polarity/body-order composition is
validated only for the exact three-word residual signature and the documented
GCC 2.7.2/2.8.x profiles.

The previously ranked 268 rows are a filtered subset of remaining eligible
functions. Its 182 indexed-dispatch rows contain 173 direct callback tables
and 9 state-machine-like dispatches; none is a compiler-generated `jr`
switch-table target. A 25-source pilot applies only the evidence-backed
scalar-byte-to-function-pointer-table correction. Modern compilation and C89
checks pass, but modern GCC emits a tail-call form, so the incremental
historical queue is the next external step.
