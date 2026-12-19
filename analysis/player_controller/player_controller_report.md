# Mega Man 8 USA player-controller research pass

Date: 2026-12-15  
Scope: existing main executable exports, all 15 production overlay exports, verified object-pool documents, and the cross-overlay comparison database.  
Mutation policy: read-only. Original binaries, Ghidra projects, and production exports were not changed.

## Corrected resident player model

The newly supplied DuckStation evidence identifies resident address
`0x8015e23c` as the dedicated player record. `MAIN:0x8010c184` reads its
unsigned-byte state at `+0x02` and dispatches through the exact 65-entry table
at `0x80138914`. The normalized input word at `+0x58` is `0x8015e294`, and
`MAIN:0x80110810` uses it to update facing byte `+0x25`.

This supersedes only the earlier claim that the Pool-B pointer at `0x801b2980`
was the canonical player record. The Pool-B constructor, enemy-target, state-
injection, and cleanup evidence remains preserved as a separate object-
lifecycle branch.

## Executive result

The controller input producer and generic object engine are anchored by direct assembly evidence. A credible player-object owner is now identified: a pool-B record constructed by STAGE00 `0x801df5b8`, retained at resident global `0x801b2980`, and independently targeted by resident enemy-interaction routines. Ownership confidence is high; the indirect type-2 dispatch entry and ordinary locomotion state map still require runtime confirmation.

No definitive source-level names are assigned to idle, walking, jumping, falling, sliding, shooting, health, damage, or checkpoint routines in this pass. The object is documented as a high-confidence player-object candidate rather than given a speculative function name.

The detailed ownership/lifecycle trace is in [object_ownership_lifecycle.md](object_ownership_lifecycle.md), with row-level evidence in [object_ownership_inventory.csv](object_ownership_inventory.csv). The targeted DuckStation confirmation procedure is in [duckstation_player_debug_procedure.md](duckstation_player_debug_procedure.md).

## Evidence chain

### 1. Input polling and button masks

`0x800cde68` is the exported `PadInit` wrapper and calls BIOS `PAD_init` at `0x800d66f4`; `0x800f806c` reaches it during system setup. `PadRead`/`PAD_dr` are present at `0x800cdeb8`/`0x800d6704`, but no direct static caller was recovered in the exported call graph.

`0x801019d0` is the verified normalization routine:

- raw controller word: `0x801b2954`;
- live mask table: `0x801b28ec` through `0x801b28f8`;
- normalized current: `0x8015e294`;
- previous: `0x8015e296`;
- rising edge: `0x8015e298`.

The routine preserves `raw & 0xf000`, then translates configured mask hits to normalized bits `0x80`, `0x10`, `0x40`, `0x20`, `0x04`, `0x08`, and `0x800`. It computes the edge word with `xor` followed by `and current`. This is direct code evidence. Its call is not a visible direct `jal`, so the frame scheduler remains an indirect-call research item.

`0x80120dc0`, `0x8012107c`, `0x801210c4`, and `0x8011dfb8` establish initialization, save/restore, commit, and remapping services for those seven masks. They are configuration paths, not player logic.

### 2. Object allocation and update

The verified pools remain:

| pool | base | stride | capacity | strongest known service |
| --- | ---: | ---: | ---: | --- |
| A | `0x8015b174` | `0x60` | 64 | allocators `0x8010559c/0x801055e4`; cleanup `0x80105bec` |
| B | `0x801b12ac` | `0x60` | 32 | allocator `0x80105628`; interaction scan `0x8010757c` |
| C | `0x801d184c` | `0x40` | 64 | allocator `0x801056b4` |
| D | `0x801b1eec` | `0x50` | 32 | allocator `0x801056f4` |
| E | `0x801cf848` | `0x40` | 128 | allocator `0x80105770`; dispatcher `0x8011ef28` |

`0x8011ef28` is the clearest update dispatcher: it iterates all 128 pool-E slots, checks byte `+0`, copies integer coordinates to `+0x34/+0x36`, and calls `0x8015029c[byte +0x06]`. This proves the dispatch mechanism but not the player pool or type. The comparison database did not provide an exact or structural family that can independently identify `0x801019d0`, `0x8011ef28`, or the mode setup routines as a player implementation.

The most useful allocation anchor is `0x80101c54`: it walks eight-byte records near `0x801c2b3c`, applies coordinate bounds, calls `0x8010582c`, then initializes active/type/subtype/position/back-reference fields. `0x8010582c` dispatches through maker table `0x80140474`. Decoding those two tables is the clearest route to proving whether a record creates the player and which pool owns it; no selector was promoted here without that mapping.

### 3. Fixed-point movement, limits, and gravity

The common movement contract is well supported:

- `0x80104c34`: `x += +0x14`, `y -= +0x18`;
- `0x80104c58`: `+0x14 += +0x1c`, `+0x18 -= +0x20`, then integrates;
- `0x80104ccc`: vertical acceleration/position variant;
- positions are Q16.16 at `+0x0c/+0x10`, with integer halves at `+0x0e/+0x12`;
- velocity/acceleration words are `+0x14/+0x18/+0x1c/+0x20`.

STAGE03 `0x801e4dac` supplies useful but non-player-specific constants: input `0x8015e294 & 0xa000`, horizontal acceleration `+/-0x1800`, velocity clamp near `+/-0x40000`, and a transition that writes gravity `-0x800`. Its companion `0x801e4ef0` performs repeated local shape tests, reverses velocity on collision flags, and invokes resident collision helpers. The structure and stage-local shape tables make this a strong stage-object physics candidate, not a verified player controller.

### 4. Animation and frame timing

`0x8010488c` selects animation data from a table indexed by `+0x27`, stores the cursor at `+0x28`, initializes the frame at `+0x2e`, and initializes timing bytes `+0x31/+0x32`. `0x801049c0` advances the cursor and timing state. This gives a usable animation contract for future player tracing, but no player-specific group or table entry is known.

### 5. Collision and environmental interaction

`0x80107204` is a resident environment-collision query used by many overlay physics routines. `0x80107d00` performs object-shape overlap using shape pointers and orientation flags. `0x8010757c` scans active pool-B records and applies a collision response through `0x801076cc/0x80107400`. Existing evidence deliberately does not call pool B “player” or “enemy”; the source object and type filters still need to be traced.

### 6. Input-consuming overlays

The overlays contain direct consumers of normalized input, but their semantics are mixed:

- STAGE03 `0x801e69a4`, `0x801e737c`, `0x801e7a0c`: input `0x90` creates/advances pool-B objects and animation states.
- STAGE03 `0x801e4dac`: input `0xa000` drives a stage-object movement/collision chain.
- MAIN `0x80116574`: input `0x1000` selects a velocity/angle in states `4/5`, then calls `0x80116884`.
- MAIN `0x80116884`: allocates up to 18 pool-C entries, links them, and copies source coordinates; this is a fragment/effect-style chain until proven otherwise.

The cross-overlay database confirms repeated shared engine and structural families among overlay movement/animation routines, but similarity alone does not establish player ownership. No overlay routine has both a verified player owner record and a player-specific state/health transition in the current evidence.

### 7. Object ownership and lifecycle result

STAGE00 `0x801df5b8` calls pool-B allocator `0x80105628`, initializes type `2`/subtype `0`, copies the source position, stores the result at the source object's `+0x3c`, and writes the same pointer to `0x801b2980`. Resident routines `0x80110bec` and `0x80110c78` use that global as a geometry target and write its `+0x54` state; `0x80116574` consumes that state and clears the global on a terminal path. This is the strongest independent ownership chain found.

The STAGE00 entry `0x801d81b4` dispatches the record through the pool-B table at `0x8015222c`. The table entry for type `2` is not present in the text exports, so the exact per-frame handler association remains a runtime/data-table item. The constructor, persistent global, enemy targeting, state writes, and cleanup are sufficient for high-confidence ownership but not for definitive behavior names.

## Player behavior status

| behavior | result |
| --- | --- |
| idle/walk | not isolated; no player-owned input-to-state transition |
| jump/fall | generic gravity/transition patterns found, player ownership unproven |
| slide | no defensible player candidate |
| shooting | input-triggered object creation found, but it is not proven to be Mega Man's shot path |
| animation selection/timing | shared helpers verified; player animation IDs unresolved |
| ground/environment collision | resident helpers verified; player call chain unresolved |
| health/damage/death | no verified player-owned field or routine |

## Candidate records and structure layout

Detailed evidence is in [player_candidate_inventory.csv](player_candidate_inventory.csv) and [player_structure_layout.csv](player_structure_layout.csv). The latter is a provisional common object contract, not a claim that every offset belongs to the player.

## Remaining unresolved resident target

`0x8010995c` is the sole `unresolved_resident_code_target` among the 381 unresolved direct calls. It is referenced by STAGE0A `0x801dde8c` at `0x801ddea4`, lies immediately after exported function `0x801098e8`, and is absent before the next exported function at `0x80109d5c`. The target should be checked against the original main bytes/Ghidra listing before naming or merging it. Full evidence is in [unresolved_resident_target.md](unresolved_resident_target.md).

## Recommended next trace

Decode the indirect dispatch/state tables and bootstrap records first: `0x8015029c`, `0x8015090c`, `0x8015086c`, `0x80150614`, `0x801505e4`, and the records consumed by `0x80101c54`. A player identification should require a constructor/owner signal plus a state or health update reached through a frame dispatcher. That standard keeps the current report useful without prematurely converting stage physics or generic engine helpers into source-level player names.
