# Verified retrospective pilot 001 closeout

## Promotion

The independent object audit found 36 objects for nine identities across four historical profiles. One identity was promoted after strict provenance, module/address, ELF-boundary, relocation, SHA-256, and ledger-uniqueness checks:

| Identity | Profile | Target/candidate | Relocations | Result |
| --- | --- | ---: | ---: | --- |
| `main:MAIN:80113dfc` | `gcc-2.7.2-psx-o2-g0` | 16/16 instructions | 2/2 resolved, 0 unresolved | strict raw exact after relocation resolution |

The target and resolved candidate SHA-256 are both `26757d7b98bee3ad80d3e32c1bca17ad2e9a9312c6658d605393048e14499538`. The promoted source is `reconstruction/manual_candidates/verified_retrospective_pilot_001/main__MAIN__80113dfc.c`; its provenance is an assembly-guided fixed-stride byte-pool scan reconstructed from the original disassembly. The ledger now contains 547 unique identities, including exactly one row for this module/address.

The successful mechanism is a bounded scan beginning at `DAT_8015604c`, advancing by `0x40` bytes until `+0xfc0`, returning the first record whose byte zero is null, and returning null at the bound. The successful compiler profile is GCC 2.7.2 PSX with `-O2 -G0`, ASPSX 2.56, and the repository maspsx toolchain. The same source under GCC 2.8.0, GCC 2.8.1, and GCC 2.95.2 produced 18 instructions instead of 16 and did not match, demonstrating that the profile is part of the reconstruction mechanism rather than incidental metadata.

## Failure split

The other eight identities produced 32 objects. Twenty-four objects failed ELF boundary qualification; the remaining 12 were boundary-qualified, consisting of the one exact object above and 11 strict nonmatches. There were no SHA, relocation, unresolved-symbol, compile, or object-tool failures in the audit.

| Identity | Target instructions | Candidate instructions by profile (2.7.2 / 2.8.0 / 2.8.1 / 2.95.2) | Qualified objects | Main evidence-based issue |
| --- | ---: | --- | ---: | --- |
| `main:MAIN:80101488` | 24 | 24 / 21 / 21 / 21 | 1 | global latch/reset control flow and profile-specific branch/materialization shape |
| `main:MAIN:801055e4` | 17 | 20 / 20 / 20 / 25 | 0 | object-pool loop and table/global typing produce extra or missing loop instructions |
| `main:MAIN:8010bbe4` | 23 | 24 / 21 / 21 / 25 | 1 | signed-byte promotion and scaled global update alter arithmetic/register lifetimes |
| `main:MAIN:8010f300` | 15 | 16 / 14 / 14 / 14 | 1 | boolean/flag update and evaluation order differ from target scheduling |
| `main:MAIN:801105c8` | 24 | 22 / 22 / 22 / 22 | 0 | clamp/control-flow semantics are too weakly constrained by the source model |
| `main:MAIN:8011eed8` | 20 | 20 / 20 / 20 / 20 | 4 | same count does not imply matching register allocation, branch polarity, or delay-slot placement |
| `main:MAIN:80127ec4` | 21 | 21 / 24 / 24 / 24 | 1 | unsigned counter and call-independent register lifetime match only in the 2.7.2 row |
| `overlay:STAGE05:801dfb48` | 21 | 20 / 21 / 21 / 21 | 3 | signed halfword state mapping and call argument preparation remain semantically ambiguous |

## Why instruction counts repeatedly failed

The count mismatch was not caused by bad ELF extraction or corrupt objects. It came from source-level choices that alter the compiler’s control-flow and register schedule:

- Function prototypes were too generic or semantically underconstrained. A helper’s argument width and return type affect whether values remain in argument registers, are sign-extended, or are materialized into temporaries.
- The pilot functions were mostly leaf functions with no source-created stack frame, while the successful identity’s loop shape was particularly well constrained. Stack-frame allocation therefore was not the dominant failure, but local-variable lifetime and address temporaries still changed register pressure.
- Helper calls and their argument evaluation order changed which values survived across a call. Even where no helper was present, the call-convention diagnostic did not prove semantic equivalence; it was not used as a promotion criterion.
- Signed versus unsigned byte/halfword promotion changed comparison, shift, clamp, and scale instructions. Pointer arithmetic expressed through typed arrays also changed whether the compiler used scaled indexing or explicit address addition.
- Branch polarity and early-return structure changed the number of compare/branch instructions and which operation occupied a delay slot. Equal instruction counts, especially for `8011eed8`, still failed raw comparison because register allocation and scheduling differed.
- Historical optimization behavior was decisive. `80113dfc` is a positive control: GCC 2.7.2 emitted the exact 16-instruction loop, while all three later profiles emitted a different 18-instruction loop from the same valid C semantics.

## Comparison with the 546 prior successes

Before promotion, the verified population had a median of 15 instructions; 408 were at or below 18 instructions, 57 were call-free, and 28 had at most one branch. The pilot shows that these are necessary convenience signals, not predictors by themselves: several short candidates were boundary failures or strict nonmatches. The verified sources more often had explicit field widths, fixed global types, independently established helper prototypes, and source order that was visibly recoverable from delay-slot and register-lifetime evidence. Structural resemblance alone did not supply those facts.

The retrospective ranking was therefore changed to combine complexity with positive and negative evidence. It rewards call-free and low-branch functions only when semantics are independently supported, adds verified-family and high-confidence subsystem evidence, and penalizes unclassified global/table semantics, unanchored family labels, high branch/call complexity, and ambiguous memory behavior. The ranking now excludes ledger identities and all queued or previously audited artifacts.

## Next pilot

`verified_retrospective_pilot_002` contains five new candidates, grouped into the exact F0089 typed-object initializer mechanism and the typed animation initializer with byte lookup. The sources use explicit C89 integer aliases, helper prototypes, byte/halfword/word accesses, global symbols, and the original evaluation order. The two movement candidates ranked above them were excluded because preserved hand-authored sources already exist, avoiding redundant identities.
