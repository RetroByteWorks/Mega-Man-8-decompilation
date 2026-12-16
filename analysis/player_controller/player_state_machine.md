# Player-controller state-machine investigation

Status: research pass, 2026-12-15. No original binary, Ghidra project, or production export was modified.

## Evidence boundary

The verified resident controller service is `0x801019d0`. It reads the raw pad word at `0x801b2954`, applies seven live masks at `0x801b28ec` through `0x801b28f8`, preserves the raw high nibble, and publishes:

| location | provisional meaning |
| --- | --- |
| `0x8015e294` | normalized current buttons |
| `0x8015e296` | previous normalized buttons |
| `0x8015e298` | rising-edge buttons, `(current ^ previous) & current` |

The mapping observed in assembly is `0x80`, `0x10`, `0x40`, `0x20`, `0x04`, `0x08`, and `0x800` for the seven configurable masks. The raw `0xf000` bits remain in the normalized word. This is direct assembly evidence, not an X4-derived label.

`PadInit`/`PAD_init` are reachable through `0x800f806c -> 0x800cde68 -> 0x800d66f4`. `PadRead`/`PAD_dr` are exported, but no direct static caller was recovered. The call into `0x801019d0` is also not a direct `jal` in the exported main assembly, so the per-frame input scheduler remains indirect or table-driven.

## Verified frame/object path

`0x8011ef28` is a real object dispatcher for pool E:

1. Start at `0x801cf848`, stride `0x40`, for 128 slots.
2. Test byte `+0x00` for active occupancy.
3. Copy integer position halves `+0x0e/+0x12` to `+0x34/+0x36`.
4. Load a function pointer from `0x8015029c[byte +0x06]`.
5. Call the function with the slot pointer.

`0x80121cd4`, `0x8011f0a8`, `0x8011e05c`, `0x8011dc78`, `0x800ff8c4`, and `0x800feb44` provide surrounding state/frame loops. Their indirect state tables (`0x8015090c`, `0x8015086c`, `0x80150614`, `0x801505e4`, and `0x801379d0`) have not been decoded. Therefore the dispatcher is verified, but a player-specific type ID and state handler are not.

## State evidence versus player claims

### New ownership anchor

STAGE00 `0x801df5b8` provides a high-confidence player-object candidate. It allocates pool B with `0x80105628`, assigns type `2`/subtype `0`, stores the pointer in stage-object `+0x3c` and resident global `0x801b2980`, and initializes the common fixed-point/animation fields. Resident enemy routines `0x80110bec` and `0x80110c78` use `0x801b2980` as a collision target and write the candidate's `+0x54` state. This establishes ownership much more strongly than overlay similarity.

The missing link is the indirect pool-B table entry at `0x8015222c[2]` used by `0x801d81b4`. `0x80116574` is a strong handler candidate because it consumes `+0x54`, sets recoil-like velocities, creates response objects, and clears `0x801b2980` on cleanup, but the table slot itself must be recovered before calling the association verified.

The common object layout is strong enough to document movement and animation services: Q16.16 positions at `+0x0c/+0x10`, velocities at `+0x14/+0x18`, acceleration/gravity at `+0x1c/+0x20`, orientation at `+0x25`, and animation state at `+0x27/+0x28/+0x2e/+0x31/+0x32`. `0x80104c34`, `0x80104c58`, `0x80104ccc`, `0x8010488c`, and `0x801049c0` are verified helpers.

That layout does not identify the player. In particular, the following are not promoted to player states:

- `0x801e4dac`/`0x801e4ef0` in STAGE03: they consume `0x8015e294 & 0xa000`, write acceleration `+/-0x1800`, clamp velocity near `+/-0x40000`, perform local shape tests, and set a state byte to `2` with gravity `-0x800`. The surrounding `+0x47/+0x4c/+0x4d` latches and local shape table are evidence of a stage object, not a verified player slot.
- STAGE03 input consumers at `0x801e69a4`, `0x801e737c`, and `0x801e7a0c` use `0x8015e294 & 0x90` to create or advance pool-B/effect objects. Their allocations and parent links do not establish player ownership.
- `0x80116574` uses bit `0x1000` in states `4/5` to select a velocity/angle and then calls `0x80116884`, which creates up to 18 pool-C entries. This is solid input-to-physics evidence but is more consistent with a fragment/effect chain than the player.

These candidates are useful for tracing the engine contract, but they do not justify naming idle, walk, jump, fall, slide, shoot, health, or damage states. The new player-object ownership evidence supports tracing those behaviors from the type-2 pool-B handler at runtime, rather than promoting any current-input consumer by similarity alone.

## Preliminary transition documentation

The currently supportable transition graph is service-level rather than player-level:

```text
raw pad word 0x801b2954
        |
        v
0x801019d0 -- current/previous/edge --> 0x8015e294/96/98
        |
        +--> indirect state handlers and overlay callbacks
        |
        +--> object creators / stage consumers
                         |
                         +--> 0x80104c58 or 0x80104ccc
                         +--> 0x80107204 / 0x80107d00 collision services
                         +--> 0x8010488c / 0x801049c0 animation services
                         +--> pool-E dispatch through 0x8011ef28
```

Observed state values in the STAGE03 candidate (`2`, `3`, and latches at `+0x03/+0x47/+0x4d`) are local object states. They must not be relabeled as player jump/fall/landing states until the constructor, pool membership, and dispatch-table entry are known.

## Requested behavior areas

| area | current result | confidence |
| --- | --- | --- |
| controller polling and masks | raw pad wrapper plus normalized mapping are verified | high |
| player allocation/pool membership | STAGE00 pool-B constructor, type 2/subtype 0, stage +0x3c and global 0x801b2980 | high |
| player update dispatcher | pool-B frame loop verified; table[2] and exact handler unresolved | high for loop, unresolved for handler |
| idle/walk/jump/fall/slide/shoot | no defensible player state labels yet | unresolved |
| fixed-point movement/gravity | generic helpers and constants verified | high for storage/operations, unresolved ownership |
| animation/frame timing | shared selection/advance helpers verified | high for helpers, unresolved player groups |
| ground/environment collision | generic queries and stage-object chains verified | high for helpers, unresolved player chain |
| health/damage | enemy routines write candidate +0x54 through 0x801b2980; health/life storage remains unresolved | high for hit-state injection, unresolved for health |
| resident/overlay relationship | overlays consume resident input/physics/animation services; player-specific handoff unresolved | high for calls, unresolved for ownership |

## Next bounded trace

The next useful read-only step is to recover pool-B table entry `0x8015222c[2]` at runtime, then correlate the candidate with `0x801019d0` input publication, camera writes, enemy targeting, and respawn. The precise breakpoints and expected observations are in [duckstation_player_debug_procedure.md](duckstation_player_debug_procedure.md). A definitive behavior claim should still require both the type-2 dispatch evidence and a repeatable state/field transition.

