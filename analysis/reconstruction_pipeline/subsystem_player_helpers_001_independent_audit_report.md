# subsystem_player_helpers_001 independent historical audit

## Aggregate result

All 20 historical rows (five identities across four authorized profiles) were
audited against the external `MAIN` target bytes and the raw manifest. Every
row compiled, assembled, and reached raw comparison. There were no compile or
object-tool failures, no duplicate object references, no SHA-256 metadata
failures, and no unresolved relocations. No identity is promoted.

| Check | Result |
| --- | ---: |
| Historical rows audited | 20/20 |
| Strict raw-exact rows | 0 |
| Independently valid identity/boundary rows | 8/20 |
| Relocations / resolved | 40 / 40 |
| Unresolved relocations | 0 |
| Duplicate object references | 0 |
| Consolidated verified identities preserved | 548 |

`status=nonmatching` and `raw_match_status=nonmatching` agree for every row.
The nonmatches are genuine emitted-instruction differences, not missing
relocation evidence or a broken historical profile.

## Per-function audit

Each cell is `emitted words / independent raw mismatches / boundary`, where
`B` means the independent identity-and-boundary check passed and `I` means it
failed. Relocation counts are shown separately because all rows resolved
successfully.

| Identity | Target words | GCC 2.7.2 | GCC 2.8.0 | GCC 2.8.1 | GCC 2.95.2 | Relocations |
| --- | ---: | --- | --- | --- | --- | --- |
| `80110344` | 21 | 21 / 3 / B | 21 / 5 / B | 21 / 5 / B | 22 / 13 / I | 1/1/0 each |
| `80110398` | 35 | 34 / 17 / I | 33 / 16 / I | 33 / 16 / I | 33 / 19 / I | 2/2/0 each |
| `80110B3C` | 44 | 44 / 13 / B | 43 / 15 / I | 43 / 15 / I | 41 / 18 / I | 2/2/0 each |
| `80117B44` | 20 | 22 / 15 / I | 20 / 13 / B | 20 / 13 / B | 20 / 14 / B | 4/4/0, 3/3/0, 3/3/0, 3/3/0 |
| `80123F38` | 28 | 28 / 2 / B | 27 / 4 / I | 27 / 4 / I | 25 / 21 / I | 2/2/0, 2/2/0, 2/2/0, 1/1/0 |

The target sizes are 84, 140, 176, 80, and 112 bytes respectively. Boundary
validity uses the independently recomputed function span, not merely equal
instruction counts in the profile CSV.

## Underlying mismatch mechanisms

### `80110344`

The three preferred-profile differences are `ori` versus `addiu` materialization
for `8`, `2`, and `0x22`. The branch-delay/source-CFG arrangement also varies:
the target uses the `2` assignment in the conditional branch delay slot and
falls through to `0x22`; the candidate is semantically equivalent but emits a
different scheduling arrangement. GCC 2.7.2/2.8.x retain the exact boundary,
so this is primarily constant materialization plus delay-slot scheduling, not
a missing player field or prototype.

### `80110398`

The same constant materialization differences recur, followed by a larger
drift around the `+0x6c` timer decrement. The target reloads `+0x6c` after the
store before testing it; the candidate reuses the decremented temporary. The
result is a shortened stream and a shifted call/store sequence around
`801048dc`, `+0x68`, and `801049c0`. The byte-width accesses themselves are
supported. The main issue is source expression/lifetime shape and historical
scheduling, with `+0x6c` semantics still unresolved.

### `80110B3C`

The preferred profile has the correct 44-word span and 13 raw differences.
Three are constant materialization differences. The remaining differences are
the ordering and register allocation of the `+0x34`, `+0x36`, `+0x0e`, and
`+0x12` halfword transfers, plus the branch-delay arrangement around
`8010488c`. The target’s `lhu` accesses confirm raw unsigned halfword loads at
the source offsets; the mismatch is not an unresolved relocation and is not
currently evidence for changing the established position layout.

### `80117B44`

The candidate incorrectly emits an unsigned load/sign-extension sequence for
`DAT_801b2988` where the target begins with `lh`. It also reconstructs the
return predicate as an XOR/unsigned test rather than the target’s direct
`bne` against `2`. This is the clearest pilot-001 structure/prototype boundary:
the `80107204` return contract is correct, but the global’s signed load and
the source-level branch form remain wrong. GCC 2.8.x and 2.95.2 happen to
recover the boundary while remaining raw-nonmatching.

### `80123F38`

The preferred profile has only two differences: target `lh` versus candidate
`lhu` at `+0x0e`, and target `ori` versus candidate `addiu` for state `4`.
This is strong evidence that the current C fixed-point field declaration does
not force the target’s signed halfword load in every use. The function’s
control flow, call arguments, stores, and boundary otherwise align under GCC
2.7.2. The other profiles add compiler-dependent boundary and scheduling
drift.

## Comparison with the two player-state pilots

Pilot 001 contained 40 rows and one strict raw match (`8010e8f8` under GCC
2.7.2). Its near-exact functions established the shared movement/animation
field cluster but left constant-only mismatches and several source scheduling
blockers. Pilot 002 tested only `8010c930`: correcting `80107204` from `int` to
`u8` reduced the preferred mismatch count from 18 to 3 and restored its
preferred 53-word boundary, but did not produce a strict match.

The helper pilot repeats the same root causes rather than introducing a new
failure class:

1. Constant materialization (`ori` versus `addiu`) recurs in `80110344`,
   `80110398`, `80110b3c`, and `80123f38`, matching the documented negative
   compiler-materialization experiments.
2. Raw field width/signedness remains locally important. `lh` versus `lhu`
   appears in `80117b44` and `80123f38`; the target sometimes uses the same
   fixed-point halfword offsets through different load widths in different
   helpers. A global structure-type rewrite would therefore be unsafe.
3. Source control-flow and evaluation order remain significant. The timer
   reload in `80110398`, the conditional assignment in `80110344`, the store
   order in `80110b3c`, and the predicate shape in `80117b44` all affect
   instruction count and delay-slot placement.
4. Historical compiler behavior is a multiplier, not the sole cause. GCC
   2.7.2 is usually the closest profile, GCC 2.8.0/2.8.1 are similar controls,
   and GCC 2.95.2 often changes boundaries or register/scheduling choices.
   The recurring mismatches that survive all profiles are source/model issues;
   profile-only differences should not be “fixed” with unsupported flags.
5. The confirmed `80107204` prototype solved one real shared dependency, but
   the remaining helper failures show that prototypes alone are insufficient
   without exact field-use signedness and source CFG evidence.

## Missing subsystem knowledge with multi-function value

The current model at resident base `0x8015e23c` is strong for `+0x02`,
`+0x0c/+0x10`, `+0x14/+0x18`, `+0x25`, and `+0x58`, and the 65-entry table at
`0x80138914` is confirmed. The following facts would improve multiple future
reconstructions:

- Establish whether `+0x0e/+0x12` should be modeled as raw unsigned halfwords
  with explicit signed uses, rather than as permanently signed C subfields.
- Determine the runtime meanings and transition relationships of byte offsets
  `+0x68`, `+0x69`, `+0x6c`, `+0x72`, `+0x77`, and `+0x78`. They are now
  structurally observed across the animation/state family, but not semantically
  named.
- Recover the signed width and update source of `0x801b2988`; its load form is
  directly responsible for the `80117b44` mismatch.
- Map table entries 7–64 to actual runtime handlers and record the call
  context, input word, and state/animation writes for each. This would replace
  current boundary-only state identities with evidence-backed prototypes.
- Confirm the exact argument/return contracts of `80104d68`, `8010f3d0`, and
  the animation helpers at `8010488c`/`801049c0` at player call sites. The
  shared contracts are structurally strong, but player-specific field effects
  remain incomplete.
- Resolve the runtime relationship, if any, between resident base `0x8015e23c`
  and the separate Pool-B object chain rooted at `0x801b2980`.

## DuckStation validation questions

Static evidence is sufficient to defer new source variants. Runtime validation
would be justified for these specific questions:

1. At the state-dispatch call from `8010c184`, which table entries execute for
   the observed idle, walk, jump, fall, action, and damage phases?
2. What values and lifetimes do `+0x68/+0x69/+0x6c/+0x72/+0x77/+0x78` take
   across the animation/state transitions?
3. Is `0x801b2988` a signed world-height/threshold value, and which routine
   updates it?
4. Do the `80107204` callers pass signed integer coordinates that are narrowed
   internally, and what byte values are returned at the player’s collision
   points?
5. Does the resident player pointer at `0x8015e23c` ever equal or alias the
   Pool-B pointer at `0x801b2980` during construction, frame dispatch, or
   cleanup?

No new source variants, queues, or ledger promotions were created by this
audit.
