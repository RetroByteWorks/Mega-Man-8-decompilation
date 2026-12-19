# Verified-mechanism inventory pilot 001 closeout

Historical execution used the four pinned `-O2 -G0` profiles with resolved
relocations. All 14 candidates compiled and assembled under every profile:
56/56 objects reached raw comparison, with zero strict raw matches and zero
canonical matches. No identity was promoted. The 547 verified-identity ledger
baseline is unchanged.

## Independent object audit

The audit covered all 56 objects and recomputed target/candidate hashes from
the object files. It found:

| check | result |
| --- | ---: |
| objects audited | 56 |
| boundary-qualified objects | 22 |
| boundary failures | 34 |
| SHA-256 failures | 0 |
| relocation failures | 0 |
| unresolved relocations | 0 |
| duplicate object references | 0 |
| independent raw exact objects | 0 |
| total independent raw mismatches | 1,270 |

Every profile report was complete (14 rows, 14 compile-ready, zero compile or
object failures). The 34 boundary failures are genuine ELF `FUNC` size or
identity-and-boundary failures; section padding was recorded separately and
was not used to turn a nonmatch into an exact result. The 22 qualified objects
remain genuine raw nonmatches.

Decoded candidate instruction-count differences across the 56 rows were:
`+0` (14), `+1` (19), `+2` (6), `-2` (6), `-1` (6), `+6` (3), `-3` (1),
and `+5` (1). The qualified rows were not necessarily instruction-count
equal at the disassembly-report level; the independent ELF boundary check is
the authoritative gate.

## Mechanism groups

| group | functions | objects | boundary failures | qualified objects | raw mismatches | mean mismatches/object |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| structural twins | 8 | 32 | 12 | 20 | 672 | 21.00 |
| direct byte/global helpers | 6 | 24 | 22 | 2 | 598 | 24.92 |

The structural group includes the F0556 parent-relative arithmetic pair, the
coordinate-predicate pair, the fixed-point-clamp pair, and the byte-state
transition pair. The direct group includes the byte-table pair, the byte
counter, fixed-point motion, global-table initializer, and signed-window
predicate. Structural membership did not imply equivalent generated C or
compiler behavior.

## Closest boundary-qualified observations

The ten closest qualified observations by independent raw mismatch count were:

| profile | identities | mismatches/object | decoded counts |
| --- | --- | ---: | --- |
| GCC 2.7.2 | STAGE01:801e4338, STAGE0A:801e1464 | 5 | 32 vs 31 |
| GCC 2.8.0 | STAGE03:801df708, STAGE0B:801daa74 | 12 | 30 vs 30 |
| GCC 2.8.1 | STAGE03:801df708, STAGE0B:801daa74 | 12 | 30 vs 30 |
| GCC 2.7.2 | STAGE01:801dc680, STAGE04:801d96fc | 15 | 29 vs 29 |
| GCC 2.8.0 | STAGE01:801dc680, STAGE04:801d96fc | 15 | 29 vs 29 |

The closest pair is the byte-table transition mechanism under GCC 2.7.2, but
its extra decoded instruction and five raw differences are not a justified
single correction yet. The qualified rows show no shared correction that
eliminates all mismatches: the remaining differences span temporary lifetime,
branch lowering, register reuse, table/global address materialization, and
function-boundary emission. No new F0089 or constant-materialization variant
is authorized.

## Provenance and configuration

All sources carry the `Assembly-guided manual reconstruction` provenance
marker, and every historical compile fingerprint records the source/header
hashes, compiler, assembler, MASPSX version, flags, and isolated staging root.
The queue has unique module/address keys and no overlap with the verified
ledger or suspended candidates. All 56 rows report resolved relocations and
matching independently recomputed/report hashes.

The source versions and historical objects remain preserved under
`reconstruction/manual_candidates/verified_mechanism_inventory_pilot_001/` and
`analysis/reconstruction_pipeline/historical_runs/verified_mechanism_inventory_pilot_001/`.
