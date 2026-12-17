# Object-animation type-correction campaign 001

The confirmed conflict inventory contains 26 candidates: five width conflicts
were reviewed first, followed by 21 signedness conflicts. The source-level
disposition is 2 justified corrections, 20 catalogue conflicts where the
previous source already emits the target width/sign operation, and 4
compile-only matrix stubs without readable C evidence. The four stubs were not
rewritten or promoted by inference.

The complete per-candidate evidence, including target/prior memory operations
and the expected instruction-level improvement before historical verification,
is in `type_correction_analysis.csv`. The two-source historical queue is
`analysis/reconstruction_pipeline/historical_verification_queue_object_animation_type_correction_001.csv`.

## Source comparisons

### `overlay:DEMO:801d8378` — width correction

The target uses byte access for `DAT_801cf840` (`lb`) and halfword access for
`DAT_8017054c` (`lhu`). The previous source declared both globals as `u32`,
and its GCC 2.7.2 candidate emitted `lw` for both accesses. The corrected
source declares the first global `signed char` and the second `u16`. The
modern candidate retains the target `lb`/`lhu` operations and has zero
unresolved relocations, but remains a strict raw nonmatch: 34 candidate
instructions versus 32 target instructions, 31 raw mismatches, eight resolved
relocations, and different stack/register scheduling. The correction therefore
addressed the width/sign evidence without being treated as a match.

### `overlay:STAGE03:801e079c` — signedness correction

The target loads both table bytes with `lb`. The previous source used a plain
`char *`; the corrected source uses `signed char *` and signed temporaries. The
modern compiler already emits `lb` for this target on this host, so the
corrected modern instruction stream retains the same 29-instruction body as
the previous source while preserving the signed semantic intent. It remains a
strict raw nonmatch: 29 candidate instructions versus 36 target instructions,
29 raw mismatches, nine resolved relocations, and different loop termination/
integer-promotion scheduling.

These results distinguish a useful source type correction from a complete
historical reconstruction. Neither source is promoted until an external
historical object independently passes module/address identity, exact function
boundary, SHA-256 equality, and fully resolved relocation comparison.

## Historical command

The queue is compatibility-clean and ready for external WSL execution:

```text
cd /mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation && MM8_GAME_ROOT='/mnt/c/Users/Ricardo/Desktop/Mega Man 8 (USA)' python3 tools/run_historical_queue.py --queue analysis/reconstruction_pipeline/historical_verification_queue_object_animation_type_correction_001.csv --source-root reconstruction/manual_candidates --results-dir analysis/reconstruction_pipeline/historical_runs/object_animation_type_correction_001 --workers 2 --reuse --resolve-symbols
```

No historical result is inferred from modern compilation. The existing
415-function verified ledger and seven pending pilot-004 sources are unchanged.
