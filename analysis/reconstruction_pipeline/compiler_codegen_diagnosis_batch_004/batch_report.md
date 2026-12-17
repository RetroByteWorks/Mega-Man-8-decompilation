# Compiler diagnosis batch 004 preparation

This two-source queue targets the two batch-003 siblings after the
independent audit showed that the `DAT_801d2928` signed-halfword correction
removed the global width/address differences but left only branch polarity and
swapped `addiu` body ordering under GCC 2.7.2/2.8.0/2.8.1. The source engine
therefore composes two independently diagnosed transformations: narrow the
global declaration to signed `short`, then invert the equivalent flat
condition and swap its bodies.

Both sources compile under the modern harness and pass the C89 compatibility
preflight. Four positive/negative controls compile separately. No historical
result is assumed and no source is promoted before independent boundary, raw,
resolved-byte SHA-256, and relocation verification.

Run externally with:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/compiler_codegen_diagnosis_batch_004/historical_queue.csv --source-root reconstruction/manual_candidates/compiler_codegen_diagnosis_batch_004 --results-dir analysis/reconstruction_pipeline/historical_runs/compiler_codegen_diagnosis_batch_004 --workers 4 --reuse --resolve-symbols
```

## Independent audit result

The returned run contains 8 objects: 2 candidates across the four retained
historical profiles. Independent raw auditing found 6 exact object/profile
rows and 2 unique module/address identities. Both identities have exact
17-instruction/68-byte ELF `FUNC` boundaries, 12 bytes of unrelated section
padding, five fully resolved relocations, matching resolved candidate and
target SHA-256 values, and no duplicate or case-alias identities. Both were
promoted to the verified ledger, which now contains 428 unique functions.

Compared with batch 003, the signed-halfword correction fixes the global
`lui`/`lh` materialization and the branch correction fixes exactly three raw
words per identity: instruction 3 (`beq`/`bne`) and instructions 8 and 12,
where the `0x130` and `0x10` `addiu` bodies were reversed. GCC 2.95.2 remains
nonmatching because of its independent `v0`/`v1` register allocation. The
compound pattern is now validated for GCC 2.7.2, 2.8.0, and 2.8.1 under the
strict promotion policy.

The instruction-level comparison is recorded in
`batch_comparison/instruction_deltas.csv` and
`batch_comparison/batch_comparison.md`.
