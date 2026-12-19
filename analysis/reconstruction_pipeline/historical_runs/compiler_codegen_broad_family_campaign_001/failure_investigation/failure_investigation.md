# Compiler code-generation broad family campaign 001 failure investigation

The independent audit covers 360 historical objects across four complete profiles. It finds no toolchain, ELF relocation, target extraction, or SHA-256 integrity failure. The zero-match result is a source/code-generation failure, with boundary failures separated from genuine instruction mismatches.

## Audit totals

- Objects: 360; functions: 90; profiles: 4.
- Identity failures: 0; target extraction failures: 0.
- Boundary-qualified objects: 92; boundary failures: 268.
- SHA-256 failures: 0; relocation failures/unresolved relocations: 0; raw-exact objects: 0.
- Provenance failures: 0; unique queue identities/source paths: 90/90.

## Group comparison

- `structural-twin`: 22 functions, 88 objects, 28 boundary-qualified objects, mean raw mismatches 9.659 overall / 6.500 boundary-qualified.
  Categories: branch-polarity=0, call-arguments=2, field-width=0, incorrect-source-semantics=38, instruction-count-difference=60, pointer-arithmetic=0, register-allocation=24, scheduling=0, signedness=0.
- `recurring-subsystem-family`: 68 functions, 272 objects, 64 boundary-qualified objects, mean raw mismatches 42.184 overall / 17.312 boundary-qualified.
  Categories: branch-polarity=0, call-arguments=53, field-width=0, incorrect-source-semantics=184, instruction-count-difference=175, pointer-arithmetic=0, register-allocation=174, scheduling=0, signedness=0.

## Positive control

The F0210 batch was re-audited through the same independent queue-object auditor: 8 objects, 2 strict raw-exact objects, both GCC 2.7.2, zero SHA failures, zero relocation failures, and zero unresolved relocations. The current host refused a fresh rerun at runtime preflight; the completed objects remain the positive-control evidence.

## Reusable correction evidence

The closest boundary-qualified rows are concentrated in F0051, F0372, F0559, and F0505. Their raw mismatches include repeated `addiu reg,zero,const` (`0x24..`) where the target uses `ori reg,zero,const` (`0x34..`). This is a concrete constant-materialization source-form correction signal, not a relocation issue. It is sufficient to justify a small follow-up experiment for those ten identities, but not a bulk rerun.

The generated batch also differs systematically from F0210: the final manifest uses generated campaign sources for all 90 identities, normalizes helper symbols to `func_0x...`, and emits generic old-style `extern int` declarations. F0210 uses explicit helper prototypes and manually controlled field widths/evaluation order. Family membership alone is therefore insufficient evidence for source equivalence.

## Ten closest candidates

- `overlay:STAGE01:801dc898` / `gcc-2.7.2-psx-o2-g0` — F0051, 1 raw mismatches, target/candidate 27/28 instructions, categories: instruction-count-difference.
- `overlay:STAGE04:801d9914` / `gcc-2.7.2-psx-o2-g0` — F0051, 1 raw mismatches, target/candidate 27/28 instructions, categories: instruction-count-difference.
- `overlay:STAGE04:801dc42c` / `gcc-2.7.2-psx-o2-g0` — F0372, 1 raw mismatches, target/candidate 27/28 instructions, categories: instruction-count-difference.
- `overlay:STAGE0A:801dc780` / `gcc-2.7.2-psx-o2-g0` — F0372, 1 raw mismatches, target/candidate 27/28 instructions, categories: instruction-count-difference.
- `overlay:STAGE07:801ddf14` / `gcc-2.7.2-psx-o2-g0` — F0559, 1 raw mismatches, target/candidate 27/28 instructions, categories: instruction-count-difference.
- `overlay:STAGE0D:801f3ecc` / `gcc-2.7.2-psx-o2-g0` — F0559, 1 raw mismatches, target/candidate 27/28 instructions, categories: instruction-count-difference.
- `overlay:STAGE06:801e3668` / `gcc-2.7.2-psx-o2-g0` — F0505, 2 raw mismatches, target/candidate 30/30 instructions, categories: incorrect-source-semantics.
- `overlay:STAGE07:801db4a0` / `gcc-2.7.2-psx-o2-g0` — F0505, 2 raw mismatches, target/candidate 30/30 instructions, categories: incorrect-source-semantics.
- `overlay:STAGE0B:801e00f0` / `gcc-2.7.2-psx-o2-g0` — F0505, 2 raw mismatches, target/candidate 30/30 instructions, categories: incorrect-source-semantics.
- `overlay:STAGE0C:801e5a9c` / `gcc-2.7.2-psx-o2-g0` — F0505, 2 raw mismatches, target/candidate 30/30 instructions, categories: incorrect-source-semantics.

Detailed per-object classifications are in `failure_classification.csv`; machine-readable totals are in `failure_investigation.json`.

Further bulk reconstruction is suspended. No source is promoted by this investigation. A separately isolated ten-source correction queue has been prepared at `analysis/reconstruction_pipeline/historical_verification_queue_compiler_codegen_broad_family_campaign_001_correction_001.csv`; it changes only the evidence-backed unsigned literal spellings and remains historically unverified.
