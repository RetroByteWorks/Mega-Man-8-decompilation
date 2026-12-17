# Subsystem simple-object 006 historical audit

This audit covers all 400 returned objects: 100 queued identities across the
four pinned historical profiles. It uses the completed profile reports, the
ELF `FUNC` symbol boundaries, independent SHA-256 reads, and strict raw-word
comparison against the external target. Supported relocations are resolved
explicitly; unresolved relocations never qualify a match.

## Audit result

- 400/400 expected compiled objects were present; there were no queue-key
  omissions or duplicate object references.
- 22/22 promoted objects passed identity, boundary, independent SHA-256, and
  fully resolved-relocation checks. The independent target and candidate
  digests each equal the corresponding report digest; the two digests need
  not equal each other because they are different code images.
- 378 objects remain nonmatching. No canonical match was promoted.
- The audit recorded 197 boundary and 64 relocation metadata failures among
  nonmatching objects. These are diagnostic facts about the 378 nonmatches;
  none belongs to the 22 promoted objects. The 22 exact rows have zero audit
  failures, zero unresolved relocations, and zero raw mismatch words.
- All 22 exact objects occur under `gcc-2.7.2-psx-o2-g0`. This is provisional
  historical-profile evidence, not compiler identification.

The machine-readable evidence is in `independent_sha_boundary_audit.csv` and
`independent_sha_boundary_audit.json` beside this report.

## Promoted identities

```text
overlay:STAGE01:801e35b8
overlay:STAGE08:801defc0
overlay:STAGE0A:801e06e4
overlay:STAGE0D:801edbe0
overlay:STAGE04:801e0a74
overlay:STAGE05:801d958c
overlay:STAGE05:801e24b0
overlay:STAGE09:801da6ac
overlay:STAGE0D:801f074c
overlay:STAGE03:801db024
overlay:STAGE06:801dca74
overlay:STAGE0B:801db5e0
overlay:STAGE0D:801e471c
overlay:STAGE07:801dc1f8
overlay:STAGE0D:801f21b0
overlay:STAGE0C:801e9994
overlay:STAGE02:801de754
overlay:STAGE06:801dc5ec
overlay:STAGE0D:801e4294
overlay:STAGE0D:801e7c08
overlay:STAGE05:801e5990
overlay:STAGE05:801e7ad0
```

## Nonmatching classification

The classification is multi-label evidence triage, not an alternate matching
rule. Stack-frame comparison is not used because target stack metadata is
unavailable. The detailed per-function CSV/JSON is under `classification/`.

The recurring signals across the 78 unique nonmatching identities are:

- 66 have a false preferred-profile register-allocation flag. The dominant
  family is GCC-era register choice and delay-slot/scheduling shape.
- 36 show a control-opcode or emitted-boundary difference. F0187 is the
  clearest repeated case: wrong threshold representation changes the compare
  operands and branch sense, not merely one byte.
- 76 show constant materialization or call-target representation differences.
  Most of these are not wrong semantic constants: target code repeatedly uses
  `ori reg,zero,imm` while the candidate uses `li`/`addiu`; this is a typed
  constant/compiler-form signal. F0296, F0154, F0561, F0249, F0616, F0645,
  F0036, and related members share it.
- 26 show a concrete memory-width/base/offset or global-table access signal.
  The strongest cases are `DEMO:801d9590`, `STAGE04:801db41c`,
  `STAGE02:801e4b7c`, and `STAGE06:801e3d0c`, where target byte/halfword and
  pointer/register accesses do not follow the declared C global/pointer model.
- 16 have relocation-resolution limitations in at least one independent audit
  row. F0018's five members are the important recurring case: instruction
  shape and register allocation agree, while a local jump relocation remains
  the only strict difference. They are not C mismatches and remain deferred.
- Three identities have a false calling-convention flag in the preferred
  profile: `STAGE04:801db41c`, `STAGE06:801e18e0`, and
  `STAGE02:801e4b7c`. The additional type/global labels in the machine report
  are source-model signals, not proof that every such declaration is wrong.
- All 78 have profile variation in emitted sequence, boundary, or ABI flags;
  this preserves the observed GCC 2.7.2 versus GCC 2.95.2 configuration
  effect. It does not waive strict raw comparison.

The eight-member F0187 family is the only correction judged high-confidence
enough for immediate bounded follow-up: the target compares against the
`-0x5c000` threshold, while all eight original candidates used `-0x5bfff`.
The five-member F0018 family is explicitly excluded from C correction because
its remaining difference is relocation resolution.

## Next queue

`historical_verification_queue_subsystem_simple_object_006_followup_001.csv`
contains nine new or modified sources: the eight F0187 threshold corrections
and one previously unattempted F0626 sibling at `STAGE0B:801e4cc8`, derived
from the verified `STAGE08:801defc0` wrapper. The originals remain unchanged;
none of the nine is historically verified.

The independent modern preparation compiled all 9/9 and produced 9/9
nonmatching rows in 1.662554 seconds. Historical compatibility passed all 9
sources. The queue is intentionally incremental and does not repeat the 78
unchanged candidates.
