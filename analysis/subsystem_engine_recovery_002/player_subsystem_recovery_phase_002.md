# Player subsystem recovery phase 002

Date: 2026-12-20

This is a static-research report. It does not create a reconstruction source,
compiler variant, historical queue, or ledger promotion. Resident player
identities remain `MAIN:<virtual address>`, and the 548 verified identities and
their existing evidence are unchanged.

## Scope and evidence boundary

The findings below combine the original MAIN and resident-overlay assembly
exports, the 65-entry table at `0x80138914`, the resident structure model at
`0x8015e23c`, existing runtime observations, and the independent player pilot
audits. A field meaning is stated only where the width, update pattern, and
call context support it. A byte that is only used as a nonzero guard remains a
control byte, not a gameplay name.

## Unresolved player fields

The available exports establish the following access contracts. `R` and `W`
refer to direct player-record accesses; `init` means an observed write in the
player initialization/state path, not a proven boot-time initializer.

| field | accesses and sites | evidence-supported contract | unresolved |
|---|---|---|---|
| `+0x68` | `R`: `80110280`, `80110344`, `80110398`, `80110b3c`; `W`: `80110280` (`1`), `80110398` (clear), state initialization/cleanup at `8010bd84`, `8010cb6c`, `8010cee4`, `8010d324`, `8010d620`, `8010da64` | byte countdown-associated alternate-selection latch. `80110280` starts a `+0x6c=0x0c` countdown and sets `+0x68=1`; `80110398` decrements the countdown and clears this byte at expiry. Runtime investigation 003 confirms that `80110344` uses it to choose whether the selected animation argument is incremented. | Exact semantic name and any writer outside the exported player path. Values other than `0/1` are not supported by the observed writes. |
| `+0x69` | `R`: `8010df88`, `80110280`; `W`: `80110344`, `8010dea0`, `8010df88` | unsigned byte stored base animation-selection candidate. Runtime investigation 003 observed `80110344` storing the incoming base selector in its `80110378` delay slot, before the `+0x68`-controlled increment at `8011037c`. Confirmed values include `2`, the caller-selected animation byte, and the mapped values produced by `80110344` (`2` or `0x22`). | Whether it is an animation ID, pending transition ID, or a combined selector; its provenance outside `80110344`; and whether it supplies any `80110398` completion argument. |
| `+0x6c` | `R/W`: `80110398`; `W`: `80110280`; initialization/clears at `8010bd84`, `8010cb64`, `8010cee0`, `8010da60` | byte countdown/cooldown. It is initialized to `0x0c` by `80110280`, decremented once per `80110398` call, and tested for zero before `+0x68` is cleared and the animation helper is called. | Whether other paths reload it; no additional reload was found in the available player exports. |
| `+0x72` | `R`: `80110b3c` only in the resident-player context, unsigned byte nonzero guard | byte gate used with the `0x1000` input branch in `80110b3c`. It participates in selecting the state/animation transition, but no player writer or initialization site was found in the available exports. | Value range, owner, and semantic name. Other `+0x72` references in generic/object routines use halfword accesses and are not merged into this player contract. |
| `+0x77` | `R`: `80110280`, `80110344`, `80110398`; no direct writer found | unsigned byte nonzero control input to the animation/transition family. It is read before the `+0x69` mapping and the `+0x68/+0x6c` timing path. | Initialization/update source and exact condition represented by the byte. |
| `+0x78` | `R`: `80110280`, `80110168`, `8010f634`, `8010f80c`; direct stores: `8010c870`, `8010c8e4` (`1`), `8010cab0`, `8010ce3c`, `8010ce74`, `8010cf00`, `8010d228`, `8010e1a0`, `8010eac0`, `80110bc4` (`1`) | byte transition/facing gate. `80110bc4` sets it after the `80110b3c` prerequisites pass; the other exported/state stores clear or initialize it on transition paths. Pool-B creation paths test it before invoking the directional helper. | Whether the flag means pending facing, facing already applied, or a broader transition latch. Its use is not evidence that the Pool-B object is the resident player. |

All six fields are accessed as bytes in the player family. The current model
should therefore keep byte width explicit. No signed byte interpretation is
supported for these fields.

## Fixed-point halfwords at `+0x0e` and `+0x12`

The offsets are raw 16-bit storage, not globally signed or globally unsigned
fields. The same offsets are loaded with both instructions in different
contexts:

- `lh` is used for signed comparisons and collision predicates, including
  `MAIN:8010f460`, `80117b44`, `80123f38`, `8010c930`, `80119058`,
  `8011c390`, `801248a0`, `80124570`, and their corresponding player/object
  query families. The signed value is compared to thresholds, passed to
  coordinate helpers, or used in branch polarity.
- `lhu` is used where the value is copied between records, masked/aligned, or
  treated as a fixed-point bit pattern. Representative player paths are
  `8010e94c`, `80110168`, `8010f634`, `8010f80c`, `80110b3c`, `8010c930`,
  and `8010e0a8`.
- `sh` stores the low 16 bits in both families. The target does not preserve a
  C-level signedness distinction in memory.

The maintainable source model is consequently a raw `u16`/repository-local
16-bit field with explicit signed conversion at each use whose assembly uses
`lh`. A global `s16` declaration would introduce sign extension at the
unsigned copy/mask sites; a global `u16` declaration would lose the signed
comparison semantics. This is an access-specific rule, not a new compiler
experiment.

## `DAT_801B2988`

The direct reference trace distinguishes this global from the similarly named
`0x801d2988` stage-local overlay data. The `0x801b2988` references are:

- Resident MAIN readers: `8010f460:8010f4b4` and
  `80117b44:80117b48`, both `lh` loads.
- STAGE00 readers: `801dd980:801dd9e4`, `801ddb28:801ddb58`, and
  `801ddc64:801ddc94`, all `lh` loads used with coordinate thresholds.
- STAGE06 readers: `801e1924:801e1930`, `801e16a8:801e171c` and
  `801e174c`, `801df438:801df480`, `801df59c:801df724`,
  `801df7f0:801df8e8`, `801df948:801dfb20`, `801e19c4:801e19cc`,
  `801e23b8:801e23f4`, `801e4734:801e4968`, and
  `801e4b8c:801e4c44`, all signed-halfword reads.
- STAGE06 mixed-width routine: `801e4ce8` first uses `lhu` at
  `801e4cf8` to copy the 16-bit value into object `+0x12`, then uses `lh` at
  `801e4d0c` for the `0xed0` comparison.
- The observed writer is STAGE06 `801e4d38`: `sh` at `801e4e10` and
  `801e4e50`. It selects a halfword from the table at `0x801e5ca0`, indexed
  by the low seven bits of object `+0x07` and the current selector bytes
  `+0x14/+0x15`, and writes the selected value when the selector changes.

No resident MAIN writer or static data initializer was found in the available
exports. The strongest supported contract is therefore a signed-halfword
world/height threshold updated by the STAGE06 selector path. The value
`0xed0` is a confirmed comparison sentinel in `801e4ce8`, but it is not by
itself a complete semantic name. The first runtime write and the source table
entry for each selector remain to be captured.

## State-table entries 7--64

The table below records observable behavior only. It intentionally does not
assign unsupported gameplay names. Entries that point into a shared helper or
the same body are retained as separate table identities.

| state | handler | static classification |
|---:|---|---|
| 7 | `8010cac8` | dispatches through `+0x03`, updates collision/position services, and applies an input-dependent transition |
| 8 | `8010cdb8` | `+0x03` indirect dispatch helper |
| 9 | `8010d1b4` | animation setup, vertical halfword adjustment from `+0x32`, and negative-motion termination |
| 10 | `8010d240` | aligned `+0x0e` adjustment, vertical update from `+0x32`, and state transition on negative motion |
| 11 | `8010d2dc` | aligned fixed-point update, decrements `+0x6c`, clears `+0x68` at expiry, calls Pool-B/facing service |
| 12 | `8010d34c` | common update; if `0x801b2980` is nonzero, queries it through `801076cc` and copies target fields |
| 13 | `8010d450` | compares signed `+0x0e` against `+0x5e`, applies input-selected movement through `8010f208`, transitions to state 14 |
| 14 | `8010d548` | zeroes movement, calls `8010f208`, and publishes a byte from `+0x8e` into `+0x74` |
| 15 | `8010d5a0` | `+0x04` indirect dispatch followed by common update |
| 16 | `8010d5f0` | initializes `+0x04`, clears transition flags, and requests animation `0x1e` |
| 17 | `8010d63c` | requests animation `0x1f`, samples `80104d68`, and sends effect `0x4d`/`0x4e` based on the result |
| 18 | `8010d698` | clears `+0x03` and requests animation `0x20` |
| 19 | `8010d6bc` | `+0x03` dispatch, facing/motion helpers, `DAT_801B2988` threshold test, and input-driven transitions |
| 20 | `8010d7b0` | animation `0x17` with `+0x8b` countdown and transition to state 3 |
| 21 | `8010d82c` | animation `0x15` with `+0x8b` countdown and transition when `+0x97`/timer condition completes |
| 22 | `8010d890` | animation/timer path; delegates to state 21 when `+0x97` is set and otherwise reaches state 4 after countdown |
| 23 | `8010d93c` | animation `0x40`, movement service `8010f208`, and input-dependent transition to state 14 |
| 24 | `8010d9cc` | animation `0x02`, calls `80110f2c`, Pool-B/facing service, and animation completion helper |
| 25 | `8010da34` | initializes animation `0x4c`, samples motion, updates `+0x47` by `+0x99`, and terminates on negative motion |
| 26 | `8010dbc4` | `+0x03` indirect dispatch helper |
| 27 | `8010bd84` | resident record initialization: clears state/control bytes, seeds `+0x24/+0x2c`, requests animation `0x0a`, and initializes global/controller-related state |
| 28 | `8010bee0` | `+0x02` indirect state dispatcher |
| 29 | `8010c184` | resident execution wrapper: calls pre/post services and dispatches the 65-entry state table |
| 30 | `8010eb88` | initializes a repeated 16-slot Pool-B/object chain, copying player `+0x0e/+0x12` into each slot |
| 31 | `8010ec40` | `+0x02` indirect dispatcher; table ordering wraps into shared helper code |
| 32 | `8010bf1c` | conditional transition initializer using global flags, `+0x79`, movement fields, and animation `0x02` |
| 33 | `8010c000` | decrements `+0x75`, updates a global latch, and either calls movement/common update or increments state |
| 34 | `8010c0a0` | increments `+0x47` to a cap, invokes common update, and clears/changes state on signed motion condition |
| 35 | `8010c114` | increments `+0x47` during common update and transitions when it reaches `0x28` |
| 36 | `8010c8cc` | shared action/collision pre-handler; exact boundary is from the function-start map |
| 37 | `8010c930` | collision-query correction path using signed coordinate loads and `u8 FUN_80107204`; may enter `8010ca04` |
| 38 | `8010ca04` | clears control bytes including `+0x78` on the input/state branch and calls movement/common services |
| 39 | `8010cb4c` | one-shot state/animation initializer: sets `+0x03`, `+0x6d`, clears `+0x6c/+0x68`, requests animation `0x10` |
| 40 | `8010cb80` | initializes action state 2, sets timing/animation fields, conditionally spawns or updates a target object |
| 41 | `8010ccd0` | common update plus object/facing helpers; transitions based on `+0x8b`, `+0x66`, and global state |
| 42 | `8010cd6c` | signed `+0x2e` termination test; clears state/control bytes and calls `80110920` |
| 43 | `8010cdf4` | transition initializer using `+0x79`, `+0x6e`, `+0x25`, `+0x6d`, and horizontal velocity |
| 44 | `8010cf7c` | common update and signed `+0x2e` termination; sets `+0x6f` and optional state 24 |
| 45 | `8010d010` | common update and input `0x80`/`+0x6e` branches; sets movement direction and `+0x6f` |
| 46 | `8010d118` | common update and signed `+0x2e` termination; state 18/clear path |
| 47 | `8010d5f0` | same action/animation initializer as entry 16 |
| 48 | `8010d63c` | same animation/effect sampler as entry 17 |
| 49 | `8010d698` | same animation `0x20` helper as entry 18 |
| 50 | `8010d7b0` | same animation/timer helper as entry 20 |
| 51 | `8010d82c` | same animation/timer helper as entry 21 |
| 52 | `8010d890` | same timer/delegation helper as entry 22 |
| 53 | `8010dc00` | common update; clears state and `+0x7b` when signed `+0x2e` is negative |
| 54 | `8010dc44` | calls `8010f33c`; on failure sets state 4, animation 6, and clears `+0x7b` |
| 55 | `8010dcb0` | same collision-result path as entry 54, additionally clears `+0x43` on failure |
| 56 | `8010dd20` | common update; state 6 and clear `+0x7b` on signed `+0x2e` termination |
| 57 | `8010dd64` | calls `80110f2c` and common update; reaches state 18 and clears `+0x7b` on termination |
| 58 | `8010dea0` | if `+0x7c` is clear, clears states and requests animation 2 while setting `+0x69=2` |
| 59 | `8010def4` | calls `8010f33c`; on failure sets `+0x03=2`, `+0x69=6`, requests animation 7, and delegates to 60 |
| 60 | `8010df88` | collision-result/animation transition; sets `+0x69=2` and delegates to 58 or calls `801048dc` with `+0x69/+0x32` |
| 61 | `8010e01c` | common update; when `+0x7c` is clear, transitions to state 6 |
| 62 | `8010e060` | `80110f2c` plus common update; when `+0x7c` is clear, transitions to state 18 |
| 63 | `8010e0a8` | integrates `+0x1c/+0x20`, updates signed fixed-point positions, requests animation by speed, and clears `+0x78/+0x7c` at threshold |
| 64 | `8010e1cc` | calls common update and `8010f460`; when `+0x7c` is clear, enters state 16 |

The classifications show repeated families rather than 58 independent
behaviors. Entries 15/26/31 and 47--52 are dispatch or shared-helper aliases;
entries 37/38 and 58--64 are the strongest direct player-structure candidates.
This is structural evidence only and does not authorize naming or matching
those entries.

## Resident record versus Pool-B pointer

The records remain separate. The resident dispatcher and input/facing path use
`0x8015e23c` directly. The Pool-B chain is rooted at `0x801b2980`, is written
by STAGE00 `801df5b8`, consumed by resident routines such as `8010d34c`,
`80110bec`, and `80110c78`, and cleared by terminal paths including
`801160c8`/`80116574`. Existing runtime evidence observed `0x801b2980 == 0`
while the resident player was idle. No available static reference proves that
the two pointers are equal, aliases, or interchangeably identify the same
record. Preserve the separation until a runtime pointer-capture trace proves a
relationship.

## Minimal DuckStation validation plan

These are targeted observations, not a request for broad manual debugging.
Use memory breakpoints/watchpoints where supported; otherwise use the listed
instruction breakpoints and inspect the effective addresses.

| question | breakpoint(s) | expected observation and action |
|---|---|---|
| Confirm the six byte contracts | `MAIN:80110280`, `80110344`, `80110398`, `80110b3c`, `8010ca04`, `8010e0a8` | At entry, `a0`/`s0`/`s1` should be `0x8015e23c`. Record `+0x68=0x8015e2a4`, `+0x69=0x8015e2a5`, `+0x6c=0x8015e2a8`, `+0x72=0x8015e2ae`, `+0x77=0x8015e2b3`, and `+0x78=0x8015e2b4`. Idle, directional movement, `0x1000` action, and a transition/landing action should distinguish timer, selector, and latch updates. Expected: `+0x6c` starts at 12 and counts down; `+0x68` clears at zero; `+0x78` sets/clears only on the transition paths. |
| Resolve the missing `+0x72/+0x77` writers | instruction breakpoints on `MAIN:80110b3c` read at `80110b5c`, `80110344` read at `8011034c`, and write watchpoints on `0x8015e2ae`/`0x8015e2b3` | Hold the player idle, then press the input producing normalized `0x1000`, release it, and repeat after a state transition. Capture PC, byte value, and state `*(u8*)0x8015e23e`. A write outside these exported paths would identify the missing initializer; no write should be assumed if the watchpoint remains silent. |
| Verify access-specific fixed-point semantics | `MAIN:8010f460`, `80117b44`, `8010c930`; `STAGE06:801e4ce8` at `801e4cf8` and `801e4d0c` | For player base `0x8015e23c`, inspect `v0=(s16)mem[8015e24e]` and `v0=(s16)mem[8015e24a]` at `lh` sites; at `lhu` sites inspect the same raw 16 bits before masks/copies. Move across a signed threshold and trigger the collision query. The raw halfword must remain identical while register sign extension changes by site. |
| Capture `DAT_801B2988` initialization/update | `STAGE06:801e4d38` at `801e4e10` and `801e4e50`; watchpoint `0x801b2988`; readers `MAIN:8010f4b4`, `STAGE06:801e19cc` | On stage load, then during vertical movement/transition, record `a0`, object `+0x07/+0x14/+0x15`, selected table address `0x801e5ca0 + (((+7)&0x7f)<<2) + (+0x14<<1)`, `v0`, and the written halfword. Expected writer value is a 16-bit table value; readers see it through `lh`, except the documented `lhu` copy at `801e4cf8`. |
| Test resident/Pool-B separation | `STAGE00:801df5b8` after the allocator call, `MAIN:80105628`, `MAIN:8010c184`, and write watchpoint `0x801b2980` | Start a stage, capture `v0` returned by `80105628`, the value written to `801b2980`, and `a0` at `8010c184`. Repeat during first active object interaction and after cleanup. Expected resident dispatch argument is `0x8015e23c`; the Pool-B write may be null or a different allocated address. Only an observed equality/alias should change the separation model. |
| Map state entries without gameplay naming | `MAIN:8010c184` at `8010c1c4`/`8010c1cc` and `8010c184` entry | For idle, right/left movement, jump/landing, `0x1000`, collision, and transition actions, record `state=*(u8*)8015e23e`, table target `*(u32*)(0x80138914+4*state)`, and the entry/exit writes to `+0x02/+0x03/+0x04`. This supplies state-frequency and transition edges only; it does not establish a gameplay label by itself. |

No runtime action is required for the already confirmed table boundary,
resident base, or `80107204` return width. Those remain static/runtime-confirmed
findings.

## DuckStation investigation 001 result

The first runtime investigation reached the shared timing path with
`s0/a0 = 0x8015e23c`:

- `80110324` had `v0 = 0x0c` and stored decimal 12 at player `+0x6c`
  (`0x8015e2a8`).
- `80110328`/`8011032c` loaded 1 and stored it at player `+0x68`
  (`0x8015e2a4`).
- `801103e4` was reached with `s0 = 0x8015e23c`, `v0 = 5`, destination
  `0x8015e2a8`, and seven observed breakpoint hits. This confirms a byte-sized
  decrement path; it does not establish once-per-frame timing.
- `80110404` was reached with `v0 = 0`, `s0/a0 = 0x8015e23c`, `a1 = 6`,
  `a2 = 3`, and `ra = 0x80110408`. It clears `+0x68` in the delay slot of
  `jal 0x801048dc` at `80110400`; the completion path subsequently calls
  `801049c0`.

The current classification is therefore `+0x68`: countdown-associated
control latch and `+0x6c`: unsigned byte countdown initialized to 12 on the
observed path. This result does not identify the exact gameplay event, the
input-mask identity, the provenance of the `+0x69`/helper arguments, or the
per-frame cadence.

### Effect on associated helper reconstructions

- `80110280`: its `+0x6c=12` and `+0x68=1` stores now have an independently
  observed player base and value contract. The caller condition and exact
  semantic event remain unresolved.
- `80110344`: the `+0x68` read can be modeled as a latch test controlling the
  selected animation argument adjustment. The provenance and semantic name of
  `+0x69` remain unresolved.
- `80110398`: the decrement, zero test, delay-slot clear, and completion call
  are now runtime anchored. The seven hits do not justify a once-per-frame
  claim, and `a1=6/a2=3` are recorded observations rather than provenance
  claims.
- `80110b3c`: its read of `+0x68` now has a confirmed latch contract, but the
  observed action sequence does not establish a gameplay name or identify the
  input mask as a semantic control. No source or prototype change is justified
  by this observation alone.

No attempt counters, source files, queues, compiler profiles, or ledger
identities were changed.

## DuckStation investigation 003 result

The third runtime investigation anchored both branches in `80110344` using the
resident record at `0x8015e23c`:

- During the tested forward-walk sequence, `80110378` saw `a1=0x1a`, `v0=0`,
  and `v1=0x1a`, with caller `8010c404`. The delay slot stored `0x1a` at
  `+0x69` and `80110380` still saw `a1=0x1a` before `8010488c`.
- During the tested jump-and-shoot sequence, `8011037c` saw `v0=1`,
  `a1=6`, and `v1=6`, with caller `8010c6c0`. The preceding delay-slot store
  had already written `6` to `+0x69`; `8011037c` then incremented the local
  argument to `7` before the animation helper call.

These observations classify `+0x69` as a stored base animation-selection
candidate and `+0x68` as the countdown-associated alternate-selection latch.
They do not prove that `+0x69` supplies the completion argument used by
`80110398`; that routine constructs its own local argument and no direct load
from `+0x69` occurs on the examined path. The action labels above describe only
the tested reproduction sequences, not field semantics or input-mask identity.

### Correction assessment

The existing `80110344` candidate already has the evidence-supported source
shape: it stores the selected byte before testing `+0x68`, then increments the
local helper argument only when the latch is nonzero. The runtime result
therefore validates the field order and branch contract but does not identify a
new source-level correction. Its recorded first attempt remains deferred for
constant materialization and delay-slot scheduling, with no second attempt
consumed. Related helpers gain a confirmed shared `+0x68`/`+0x69` contract, but
no source or prototype correction is justified without new provenance or
emission evidence. No source variant, queue, or ledger identity was changed.

## Next investigation: `+0x78` transition/facing gate

This is the next highest-value single observation because the byte is written
by multiple state paths and read by the animation and Pool-B creation helpers.
Use only the following minimum instrumentation:

- Memory watchpoint: `0x8015e2b4` (`0x8015e23c + 0x78`).
- If the debugger does not report the writing instruction, add execution
  breakpoints at `MAIN:80110bc4` (the `+0x78=1` store), `MAIN:8010cab0`
  (clear in the input/state cleanup path), and `MAIN:8010e1a0` (clear in the
  motion-threshold path).
- At a watchpoint hit, capture `PC`, `a0`, `s0`, `s1`, `v0`, the player state
  at `0x8015e23e`, normalized input at `0x8015e294`, and bytes at
  `0x8015e2a4`, `0x8015e2a8`, `0x8015e2b3`, and `0x8015e2b4`.

In the intro stage, wait until the player is controllable, observe one neutral
interval, then perform one short movement/transition sequence that produces a
watchpoint hit. Do not assign a gameplay name to the action. The competing
hypotheses are that `+0x78` is (a) a pending facing update, (b) a latch marking
that a transition has already applied facing, or (c) a broader transition flag
whose Pool-B reads are incidental. A write PC plus the surrounding state and
input values would distinguish these models and directly improve several
nonmatching helpers without changing the confirmed structure definition.

## Static follow-up to blocked `+0x78` investigation

The three initially targeted instructions are not equivalent writer paths:

### Set path: `80110bc4`

The store is reached only inside `MAIN:80110b3c`, whose exact prerequisites
are:

1. player `+0xa1` is zero;
2. player `+0x72` is nonzero;
3. `lhu 0x58(s0)` has bit `0x1000` set.

After those tests, `+0x68` selects state `0x0b`/animation `0x24` versus state
`6`; the routine copies `+0x34/+0x36` into `+0x0e/+0x12`, clears `+0x03`,
writes `+0x78=1`, and aligns `+0x0e` with `&0x1ff0)+8`.

The resident state handlers that call this helper are:

- `8010c2bc` (table state 0): after its neutral/input and common animation
  work;
- `8010c3d8` (state 1): after directional update, input test, and animation
  helpers;
- `8010c4dc` (state 2): after movement integration and input-dependent state
  changes;
- `8010c5b8` (state 3): after `80104d68`, collision/effect selection, and
  `80110398`/`8010f634`;
- `8010c698` (state 4): after `8010f3d0`, `80110398`, `8010f634`, and
  `8010f570`;
- `8010c748` (state 5): after facing, timer, transition, animation, and
  `80110398`/`8010f634`;
- `8010d6bc` (table state 19): after the `+0x03` dispatch, motion/facing
  helpers, `DAT_801B2988` threshold test, and input branches.

These callers are table-reachable in the resident player path, but static
evidence does not establish that the three set-path prerequisites co-occur in
the intro stage. The failed `80110bc4` breakpoint means only that no tested
invocation passed all three predicates; it does not identify which predicate
failed.

### Clear path: `8010cab0`

`8010cab0` is reached from `8010ca04`, which mutually calls `8010c930`:

- `8010c930` enters the `8010ca04` call when input `+0x58` has `0x4000` set.
- `8010ca04` takes its direct recursive branch when `+0x58` has `0x1000` set;
  otherwise it performs movement/common updates and reaches the terminal
  check.
- The clear at `8010cab0` requires the terminal `+0x66 & 0x80` condition.
  It clears `+0x02`, `+0x03`, `+0x43`, and `+0x78` together.

This pair is table-reachable through states 37/38 (`8010c930`/`8010ca04`),
but the required input-bit combination and `+0x66` value were not observed.
No physical-button identity is assigned to either mask.

### Clear path: `8010e1a0`

`8010e1a0` is in `8010e0a8`, the state-63 motion integrator. It is reached
only after the speed/position update when the computed speed byte is at least
`0xc1`; the path sets state `4`, sets `+0x43=1`, clears `+0x03/+0x04/+0x7c`,
clears `+0x78`, and resets the movement words. This is a terminal motion
threshold path, not a generic per-frame clear. The intro-stage reachability of
that threshold is not established by the available observations.

### Additional direct `+0x78` stores found in the complete MAIN body

The original binary contains more state-initialization/cleanup stores than the
three initially targeted instructions:

- `8010c870`: state-6 path clears `+0x78` before calling state-4 logic;
- `8010c8e4`: state-36 helper sets `+0x78=1` together with `+0x43=1`;
- `8010ce3c` and `8010ce74`: state-43 initialization clears `+0x78`;
- `8010cf00`: state-43 cleanup clears `+0x78`;
- `8010d228`: state-9 negative-motion termination clears `+0x78`;
- `8010eac0`: state-26 initialization clears `+0x78`.

The earlier stop at `8010ce78` was the branch immediately after the
`8010ce74` delay-slot clear. Its preceding `lbu +0x84` controls whether the
handler takes the zero-velocity branch; it was not itself a `+0x78` writer.
The same state-43 initialization also clears `+0x6c` at `8010cee0` and
`+0x68` at `8010cee4`, confirming an additional countdown/latch reset family.

Because neither the set prerequisites nor a reproducible clear threshold/input
combination is established, `+0x78` is deferred. No further `+0x78` runtime
request should be made on the current evidence.

## Next runtime investigation: `+0x69` provenance

The next reproducible investigation uses the same tested intro-stage action
sequence that previously reached `80110324`; the action is retained only as a
reproduction procedure, not a gameplay interpretation.

Use one memory watchpoint at `0x8015e2a5` (`+0x69`). If DuckStation does not
report the writer, use one execution breakpoint at `MAIN:80110378`, the store
in `80110344`. Capture `PC`, `a0`, `a1`, `v0`, normalized input
`0x8015e294`, state `0x8015e23e`, `+0x68=0x8015e2a4`, `+0x6c=0x8015e2a8`,
`+0x77=0x8015e2b3`, and the old/new `+0x69` byte.

The static alternatives are: `+0x69` records the caller's animation argument;
`+0x77` remaps only argument 8 to 2/`0x22`; or the `+0x68` latch causes the
stored selector and helper argument to differ by one. One observed store will
resolve argument provenance across `80110344`, `80110398`, `8010dea0`, and
`8010df88` without reopening `+0x78`.

