# Compiler code-generation broad family campaign 001 status

The combined historical queue completed across four profiles: 360/360 objects
compiled and assembled, but zero objects matched canonically or under strict
raw-byte comparison. The independent audit found no target extraction, ELF
boundary/SHA-256, relocation, provenance, or uniqueness tooling failure. The
failure is in source/code-generation fidelity, with 268 of 360 objects failing
the target function-boundary check and 92 boundary-qualified nonmatches.

## Prepared scope

- 90 unique module/address identities.
- 22 remaining structural twins, followed by 68 recurring object-management,
  animation, movement, and collision family members.
- 90 assembly-guided C89 sources; the final manifest points all 90 identities
  at the campaign source root, with no redundant identity variants.
- Family and reconstruction mechanism are recorded in the manifest and
  selection report.

## Local checks

- C89 compatibility: passed for all 90 sources.
- Modern GCC 12.4.0 compilation and assembly: 90/90 ready; zero compile or
  object-tool failures.
- Modern byte status: 90 nonmatching; modern matching was not a prerequisite
  for this historical queue.
- Integration gate: passed (`pilot10 10/10`, `family9 9/9`); historical
  verification is authorized once the external runtime is available.
- Queue identity audit: 90/90 unique, 90/90 provenance markers, zero overlap
  with the 546-row verified ledger.

## Independent failure investigation

The audit covers all 360 historical objects and is preserved in:

- `historical_runs/compiler_codegen_broad_family_campaign_001/independent_sha_boundary_audit.json`;
- `historical_runs/compiler_codegen_broad_family_campaign_001/failure_investigation/failure_investigation.md`;
- `historical_runs/compiler_codegen_broad_family_campaign_001/failure_investigation/failure_classification.csv`.

The 22 structural twins account for 88 objects: 28 boundary-qualified, mean
9.659 raw mismatches overall and 6.500 among boundary-qualified objects. The
68 recurring family members account for 272 objects: 64 boundary-qualified,
mean 42.184 raw mismatches overall and 17.312 among boundary-qualified
objects. All four profiles were complete (90/90 each), with zero
compile/object/profile failures. The closest ten rows repeat one mechanism:
target `ori reg,zero,const` versus candidate `li`/`addiu reg,zero,const`;
relocation resolution and SHA checks are clean.

The bulk source-generation process also introduced systematic differences from
the successful F0210 pilot: all final manifest rows use the generated campaign
source root, helper symbols were normalized to `func_0x...`, declarations were
generic old-style `extern int`, and field/evaluation types were not carried in
the shared header. F0210 instead uses explicit helper prototypes and a
hand-authored unsigned-byte model. Family membership is therefore not treated
as source equivalence.

## Isolated correction queue

Only the ten closest boundary-qualified identities are prepared for correction
001: F0051 (2), F0372 (2), F0559 (2), and F0505 (4). The sole change is an
explicit unsigned integer suffix on the implicated literal, justified by the
repeated raw `ori` versus `addiu` materialization difference. C89 compatibility
and modern compilation pass 10/10; no historical result is claimed yet.

Queue: `analysis/reconstruction_pipeline/historical_verification_queue_compiler_codegen_broad_family_campaign_001_correction_001.csv`.

Historical promotion remains conditional on independent ELF boundary, raw-byte,
SHA-256, resolved-relocation, provenance, and uniqueness audits.

## Exact external commands

Run this from WSL after the historical compiler runtime is available:

```sh
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_compiler_codegen_broad_family_campaign_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/compiler_codegen_broad_family_campaign_001 --workers 4 --reuse --resolve-symbols
```

After completion, audit before any promotion:

```sh
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && python3 tools/audit_historical_queue_objects.py --queue analysis/reconstruction_pipeline/historical_verification_queue_compiler_codegen_broad_family_campaign_001.csv --results-dir analysis/reconstruction_pipeline/historical_runs/compiler_codegen_broad_family_campaign_001 --resolve-symbols
```

The next bounded external WSL action is the correction queue only:

```sh
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_compiler_codegen_broad_family_campaign_001_correction_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/compiler_codegen_broad_family_campaign_001_correction_001 --workers 4 --reuse --resolve-symbols
```

After it completes, audit that isolated results directory before any ledger
promotion. Further bulk reconstruction remains suspended.
