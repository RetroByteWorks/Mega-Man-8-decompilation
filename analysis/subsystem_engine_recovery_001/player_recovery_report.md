# Resident player subsystem recovery

Date: 2026-12-18

## Result

The strongest current player model is the dedicated resident record at
`0x8015e23c`, not the Pool-B pointer at `0x801b2980`. The resident execution
path is observed at `0x8010bc48`, with state dispatch beginning at
`0x8010c184`. The dispatcher performs an unsigned-byte load from player
`+0x02`, scales the index by four, loads a function pointer from
`0x80138914`, and calls it. Extraction from the original executable gives 65
entries, indices `0..64`, with an exact end exclusive address of `0x80138a18`.
The following word is `0x2b2b2b2b`, outside the pointer table.

## Evidence tiers

Runtime-confirmed facts are the resident base, the input normalization path,
the STAGE00 callback relationship, the player execution call stack, the state
index offset, and the observed input values. Static facts are the table
contents, dispatcher instructions, helper calls, and field reads/writes.
Labels such as idle, walking, jump, landing, shooting, slide, and damage are
semantic hypotheses until a runtime state/value trace or stronger cross-call
contract proves them.

## First seven handlers

- State 0 (`0x8010c2bc`) is the best idle/neutral-transition candidate. It
  initializes a timer-like byte, tests directional input, and calls common
  animation/collision services.
- State 1 (`0x8010c3d8`) is the best walking candidate. It adjusts the integer
  x component according to facing and leaves for state 0 when directional input
  disappears.
- State 2 (`0x8010c4dc`) is the strongest movement candidate. It writes
  `+0x14 = +/-0x18000` from the left/right input and calls `0x80104c34`.
- State 3 (`0x8010c5b8`) is a launch/jump candidate. It initializes `+0x18`,
  calls `0x80104d68`, and transitions toward state 4 on the motion result.
- State 4 (`0x8010c698`) is a falling/landing or recovery candidate. It calls
  `0x8010f3d0`, which updates/clamps motion and tests a collision bit.
- State 5 (`0x8010c748`) is a timed neutral/landing transition candidate. It
  uses the signed `+0x2e` test and shares the common directional transitions.
- State 6 (`0x8010c834`) is an action/collision candidate. It branches on
  `0x4000` and `0x1000`, performs integration/collision work, and can reach
  recovery or later states.

The complete transition evidence is in `player_state_transitions.csv`.

## Requested gameplay behaviors

Walking and direct movement have concrete assembly support in states 1 and 2.
Jumping and landing have helper and transition support in states 3 and 4.
Sliding, shooting, and damage are not separately proven: `0x4000`, `0x1000`,
collision flags, and state numbers 9/10/11 are only candidates. The analysis
does not assign those names to source functions or claim that state-table
membership implies equivalent semantics.

## Structure/prototype implications

The minimum safe C model uses a byte at `+0x02`, a byte at `+0x25`, a
halfword at `+0x58`, and word-sized movement fields at `+0x0c`, `+0x10`,
`+0x14`, and `+0x18`. Helper prototypes should preserve the player pointer as
the first argument for `0x80104c34`, `0x80104d68`, `0x8010f3d0`, and
`0x80110810`; the state handlers are indirect callbacks receiving the same
player pointer. No source reconstruction is authorized from this model alone.

## Pool-B preservation

The Pool-B constructor, allocator, target pointer, state injection, collision,
and cleanup findings remain valid and are linked in the dependency map. They
describe a separate object/lifecycle branch until a runtime pointer-equality
observation establishes otherwise.

## Verification boundary

No historical source, compiler profile, verification script, or ledger row was
changed. The verified identity baseline remains 547, and strict matching rules
remain in force.
