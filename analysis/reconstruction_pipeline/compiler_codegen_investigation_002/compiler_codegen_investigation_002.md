# Compiler code-generation investigation 002

Updated 2026-12-17. This investigation preserves the 415-row verified ledger
and treats modern canonical, modern raw, historical raw, boundary, SHA-256,
and relocation results as separate facts.

## Historical object-animation audit

`object_animation_type_correction_001` contains two source identities across
four historical profiles, or eight objects. The independent audit is
`historical_runs/object_animation_type_correction_001/independent_sha_boundary_audit.csv`.

- Strict promotions: 0 functions.
- Independent raw exact objects: 0/8.
- SHA-256 failures: 0.
- Relocation failures: 0; all reported relocations resolved.
- Unresolved relocations: 0.
- Boundary-qualified rows: 1/8 (`overlay:STAGE03:801e079c` under GCC 2.7.2).
- Boundary failures: 7/8, caused by ELF `FUNC` size/identity metadata rather
  than by missing relocation resolution.
- Genuine raw mismatches remained on every row: DEMO had 24, 17, 17, and 19
  mismatching words; STAGE03 had 16, 23, 23, and 32.

The corrected byte/halfword declarations therefore did not establish a strict
match. No source or ledger row was promoted.

## Controls and reproducible patterns

The current ledger contains 415 unique verified functions. The existing exact
anchors used as positive controls are the linked-object copy and arithmetic
update shapes represented by `STAGE05:801dfb9c` and `MAIN:80104ccc`; they
reproduce direct field access, old-GCC register reuse, and useful delay-slot
stores under GCC 2.7.2. The negative controls include F0537 phase movement,
the call wrapper at `STAGE05:801d939c`, and the linked traversal at
`MAIN:80133228`.

The GCC 2.7.2 inventory scan deduplicates by `(module, virtual address)` and
excludes the 415 verified identities. It found 821 nonverified identities in
83 local GCC 2.7.2 reports:

| pattern | identities | source-correction credit |
| --- | ---: | ---: |
| constant materialization (`li`/`addiu` versus target `ori`) | 445 | 0 |
| branch-delay scheduling/polarity | 61 | 61 upper-bound hypotheses |
| call-delay-slot placement | 24 | 24 upper-bound hypotheses |
| general code generation | 269 | 0 |
| insufficient token evidence | 20 | 0 |
| local branch relocation/tooling | 2 | 0 |

The ranking and machine-readable inventory are in
`candidate_rankings.{md,csv,json}`. The 61 and 24 values are candidate
opportunities, not predicted matches; only the specific source forms below
have been experimentally tested.

## Controlled experiments

`reconstruction/manual_candidates/compiler_codegen_experiment_002/constant_materialization.c`
tested direct byte stores, unsigned literals, casts, a const temporary, and a
word store. Modern GCC 12.4.0 emitted `li` for all five forms. This does not
reproduce the target `ori`, so the 445 constant-only identities are held as a
compiler/toolchain question rather than treated as C corrections.

The bounded source experiment in
`reconstruction/manual_candidates/compiler_codegen_pilot_001/` tested four
target-backed forms:

1. store-before-call for the `STAGE05:801d939c` `jal` delay slot;
2. increment-before-test linked traversal for `MAIN:80133228`;
3. separate old phase/next phase temporaries for `STAGE07:801dcdf4`; and
4. the same F0537 form for `STAGE0D:801f2dac`.

All four pass the historical C89 compatibility preflight and compile/object
checks. Modern GCC produced four nonmatches. The important evidence is that
modern GCC still tail-call eliminates the call wrapper, and still schedules
the position load before the phase arithmetic; the corrected F0537 source
does preserve the target's old-value semantics, but not the historical
schedule. The loop experiment also did not reproduce the target boundary
shape. These are valid GCC 2.7.2 hypotheses, not modern promotions.

The isolated historical queue is
`historical_verification_queue_compiler_codegen_pilot_001.csv`. It is bounded
to four modified sources and is ready for external execution. No historical
result has been assumed locally.

## Pilot decision

The four-source queue is retained because each source changes one documented
code-generation variable and is supported by target instruction order or a
verified family anchor. It is not a promotion queue: strict historical raw
matching, independently valid boundaries, SHA-256 equality, and resolved
relocations remain required. The next action is external historical execution
with GCC 2.7.2 first and the retained comparison profiles.
