# Compiler code-generation diagnosis pilot 001

This bounded pilot replaces generic bulk variants after experiments 001 and
002 produced no meaningful instruction-sequence improvement. It contains 11
new diagnosis-driven C variants and four separate controls.

The candidate transformations are tied to observed target/candidate words:

- two pointer-lifetime/repeated-load transformations;
- two branch-polarity and delay-slot transformations;
- two signed halfword global-width transformations;
- two byte-global width transformations;
- two word-global width transformations; and
- one dispatch-table representation hypothesis.

All 15 modern compile/object checks passed. The 11 candidate sources pass the
C89 compatibility preflight. Modern results are diagnostic only; none is
historically verified or promoted. Strict raw bytes, independent ELF `FUNC`
boundaries, SHA-256 equality, and fully resolved relocations remain mandatory.

Run the isolated historical queue externally with:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/compiler_codegen_diagnosis_pilot_001/historical_queue.csv --source-root reconstruction/manual_candidates/compiler_codegen_diagnosis_pilot_001 --results-dir analysis/reconstruction_pipeline/historical_runs/compiler_codegen_diagnosis_pilot_001 --workers 4 --reuse --resolve-symbols
```

No historical execution was started in this checkpoint.

## Independent historical audit outcome

The returned queue contained 44 objects across four profiles. Independent
module/address selection, ELF `FUNC` boundary checks, raw-byte comparison,
SHA-256 recomputation, and relocation resolution found 13 exact object/profile
rows. These collapse to eight unique module/address identities. The generated
pilot keys include `DEMO`/`demo` spellings at `0x801db46c`, but the
authoritative module field is canonical `DEMO`; there were
zero pilot SHA discrepancies, zero unresolved relocations, and zero duplicate
object references. Eight new identities were reconciled into the verified
ledger, which now contains 423 unique rows.

The detailed evidence is in
`analysis/reconstruction_pipeline/historical_runs/compiler_codegen_diagnosis_pilot_001/diagnosis_pilot_audit.md`.
The five raw-exact/SHA-discrepant experiment-002 objects remain rejected by
the independent SHA guard; raw equality after relocation resolution is never
sufficient for promotion.
