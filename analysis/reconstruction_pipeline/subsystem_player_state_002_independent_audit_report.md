# subsystem_player_state_002 independent historical audit

## Result

All four authorized historical profile rows for `main:MAIN:8010c930` were
audited independently against `exports/asm/8010c930.asm` and the external raw
manifest. Every row compiled and reached object/raw comparison. There were no
compile failures, object-tool failures, unresolved relocations, relocation
report inconsistencies, or SHA-256 metadata failures. No row is promoted and
the consolidated ledger remains at 548 verified identities.

| Profile | Target words | Pilot 001 emitted words | Pilot 001 mismatches | Pilot 002 emitted words | Pilot 002 mismatches | Boundary after correction | Relocations / unresolved |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| GCC 2.7.2 | 53 | 52 | 18 | 53 | 3 | exact 212-byte function span; 12 bytes section padding | 10 / 0 |
| GCC 2.8.0 | 53 | 52 | 17 | 52 | 6 | 4-byte short | 10 / 0 |
| GCC 2.8.1 | 53 | 52 | 17 | 52 | 6 | 4-byte short | 10 / 0 |
| GCC 2.95.2 | 53 | 52 | 20 | 52 | 20 | 8-byte short; 4 bytes section padding | 10 / 0 |

The target boundary is 53 instructions / 212 bytes. The preferred 2.7.2
pilot-002 object has a 53-instruction candidate, an independently validated
212-byte function span, and a 224-byte `.text` object whose final 12 bytes are
section padding. The control profiles still emit shorter functions, so their
profile-level status remains nonmatching even though their relocations resolve.

## Strict raw and relocation validation

The independently recomputed target SHA-256 is
`fff4afa84d3d51a40047e7c36c51a85668c6ed2726a74aa1506875dbd67cb478`. Reported
and independently recomputed candidate hashes agree for all eight audited
objects, but none of the resolved candidate hashes equals the target hash.
Each profile has ten supported `R_MIPS_26`/`R_MIPS_HI16`/`R_MIPS_LO16`
relocations, all ten resolve, and zero unresolved relocation fields remain.
The remaining differences are therefore genuine emitted-instruction or
boundary differences, not relocation or tooling gaps.

## Effect of the unsigned-byte correction

Pilot 001 declared `80107204` as returning `int`; pilot 002 changed only the
return declaration to `u8` while retaining integer arguments. In GCC 2.7.2 the
correction restored the target's post-call byte normalization and the full
53-word function span. The 18 mismatches collapsed to three. GCC 2.8.0 and
2.8.1 similarly retained the `andi v0,v0,0xff` handling and fell from 17 to 6
mismatches, but still ended four bytes short. GCC 2.95.2 proved the least
responsive: it still emitted a 52-word function and retained 20 mismatches.

This is evidence of improved return-value handling and downstream instruction
alignment in the 2.7.2/2.8 profiles. It is not evidence that a separate source
register-allocation or control-flow hypothesis has been solved: 2.95.2 still
chooses a different register/control sequence, and the preferred profile's
three remaining differences are all constant materialization:

| Offset | Target | Pilot 002 | Cause |
| ---: | --- | --- | --- |
| `0x2c` | `ori v0,zero,0xf` | `addiu v0,zero,0xf` | historical constant materialization |
| `0x34` | `ori v0,zero,0x2` | `addiu v0,zero,0x2` | historical constant materialization |
| `0xa4` | `ori v1,zero,0x9` | `addiu v1,zero,0x9` | historical constant materialization |

The correction did not justify reopening the documented constant-materialization
experiments. `8010c930` is deferred after its second source-level attempt; a
third attempt requires a new independently verified fact.

## Reusable conclusion

`80107204` is confirmed as `u8 FUN_80107204(int, int)`: its implementation
masks the table byte to `0x3f`, and its callers consume a byte-width unsigned
result. The contract is preserved in
`docs/engine_compiler_knowledge_base.md`. Untouched callers `80117b44`,
`80123f38`, and the other callers listed there were rechecked; the first two
are included in the next bounded helper pilot together with three shared
player animation/state helpers.
