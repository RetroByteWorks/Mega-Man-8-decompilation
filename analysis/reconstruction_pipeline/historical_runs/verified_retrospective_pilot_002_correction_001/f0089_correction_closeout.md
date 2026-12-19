# F0089 correction 001 closeout

This was one bounded diagnosis-driven correction source per F0089 function. The original Pilot 002 sources remain preserved. The correction widened the persistent constants to semantically justified `u32` locals, moved the offset-0x52 byte store before the helper so it could occupy the `jal` delay slot, and corrected the target field width from halfword to byte. No register bindings, inline assembly, padding, or speculative source variants were used.

## Results

- Historical objects: 8 across 4 profiles.
- Strict raw matches: 0; canonical matches: 0.
- Compile/object failures: 0/0.
- Corrected boundary-qualified objects: 2; boundary failures: 6.
- SHA-256 failures: 0; relocation failures: 0; unresolved relocations: 0.
- Raw mismatches changed from 198 to 70 (-128).
- Instruction-count improvements: 8/8; boundary improvements: 8/8.

| Identity | Profile | Target/original/corrected instructions | First divergence original/corrected | Raw mismatches original/corrected | Boundary original/corrected | Call delay slot |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `overlay:STAGE01:801e02ac` | `gcc-2.7.2-psx-o2-g0` | 29/28/29 | 4/4 | 24/4 | -4/+0 bytes | `sbs2,0x52(s0)` vs `sbs2,0x52(s0)` |
| `overlay:STAGE01:801e02ac` | `gcc-2.8.0-psx-o2-g0` | 29/26/28 | 4/4 | 25/7 | -12/-4 bytes | `sbs2,0x52(s0)` vs `sbs2,0x52(s0)` |
| `overlay:STAGE01:801e02ac` | `gcc-2.8.1-psx-o2-g0` | 29/26/28 | 4/4 | 25/7 | -12/-4 bytes | `sbs2,0x52(s0)` vs `sbs2,0x52(s0)` |
| `overlay:STAGE01:801e02ac` | `gcc-2.95.2-psx-o2-g0` | 29/26/28 | 4/4 | 25/17 | -12/-4 bytes | `sbs2,0x52(s0)` vs `sbs2,0x52(s0)` |
| `overlay:STAGE0D:801da3ec` | `gcc-2.7.2-psx-o2-g0` | 29/28/29 | 4/4 | 24/4 | -4/+0 bytes | `sbs2,0x52(s0)` vs `sbs2,0x52(s0)` |
| `overlay:STAGE0D:801da3ec` | `gcc-2.8.0-psx-o2-g0` | 29/26/28 | 4/4 | 25/7 | -12/-4 bytes | `sbs2,0x52(s0)` vs `sbs2,0x52(s0)` |
| `overlay:STAGE0D:801da3ec` | `gcc-2.8.1-psx-o2-g0` | 29/26/28 | 4/4 | 25/7 | -12/-4 bytes | `sbs2,0x52(s0)` vs `sbs2,0x52(s0)` |
| `overlay:STAGE0D:801da3ec` | `gcc-2.95.2-psx-o2-g0` | 29/26/28 | 4/4 | 25/17 | -12/-4 bytes | `sbs2,0x52(s0)` vs `sbs2,0x52(s0)` |

## Mechanism conclusion

The correction succeeded at the source-semantic mechanism level under GCC 2.7.2: both overlays became 29 instructions, boundary-qualified, and their call delay-slot store matched the target. Each retained only four raw mismatches, all constant materialization differences: candidate `li`/`addiu` words versus target `ori` words for constants 1, 6, 3, and 0x3000. GCC 2.8.0/2.8.1/2.95.2 remained one instruction short and did not boundary-qualify, despite the same delay-slot behavior.

This confirms that register lifetime, byte field width, and source order were the reusable F0089 mechanism. It also confirms that the remaining `ori` versus `li/addiu` differences are compiler/backend materialization behavior, not a justified C expression error. The earlier constant-materialization negative experiment remains applicable.

No identity is promoted. Both corrected functions remain historical nonmatches under the strict raw-exact standard. Further F0089 constant-materialization variants are suspended unless new compiler evidence emerges. The three STAGE05 typed animation initializers remain suspended.

Detailed comparison: `analysis/reconstruction_pipeline/historical_runs/verified_retrospective_pilot_002_correction_001/f0089_correction_comparison.csv`. Independent audit: `independent_sha_boundary_audit.csv`. The verified ledger baseline remains 547.
