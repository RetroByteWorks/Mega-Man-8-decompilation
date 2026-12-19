# Player-object ownership and lifecycle investigation

Date: 2026-12-15  
Scope: read-only analysis of the existing main executable exports, all production overlay exports, verified pool/dispatch notes, and the cross-overlay comparison database. No binary, Ghidra project, or export was modified.

## Corrected resident-player identity

The later DuckStation call stack and the resident state-dispatch assembly
correct the earlier ownership label. The dedicated player record is resident
at `0x8015e23c`: `+0x02` is the state index, `+0x58` is normalized input,
`+0x25` is the facing byte, and the movement path uses `+0x0c/+0x10/+0x14/+0x18`.
This is the record dispatched by `MAIN:0x8010c184` through the 65-entry table at
`0x80138914`.

The Pool-B chain below remains valid evidence for a separately allocated object
and collision/target relationship. Its pointer at `0x801b2980` must not be
treated as the canonical resident player pointer without a runtime equality
observation. The former player-object wording is therefore retained as Pool-B
ownership research, not as the resident controller identity.

## Result

The most credible player object is a pool-B record created by `STAGE00:0x801df5b8`.

Confidence is high for ownership, but not yet absolute for the complete behavior map:

1. The constructor calls the verified pool-B allocator `0x80105628`.
2. It writes a complete active object header, including type `2` and subtype `0`.
3. It copies the stage object's coordinates into the new record.
4. It stores the new record in the stage object at `stage_object + 0x3c`.
5. It stores the same pointer in resident global `0x801b2980`.
6. Independent resident enemy-interaction routines read `0x801b2980`, perform shape overlap against it, and write its `+0x54` state field.
7. The resident handler at `0x80116574` clears `0x801b2980` on its terminal path and decrements the related active/count byte `0x801b2949`.

That combination—constructor, persistent global pointer, enemy targeting, state injection, and cleanup—is materially stronger than a code-similarity match. It supports the label “player-object candidate” at high confidence without assigning a definitive source name.

## Verified ownership chain

```text
STAGE00 stage object
    |
    | +0x3c = returned pool-B slot
    v
0x801df5b8 -- 0x80105628 --> pool B 0x801b12ac + n*0x60
                                  |
                                  | +0 = 1, +6 = 2, +7 = 0
                                  | +0x0e/+0x12 = stage position
                                  v
                           0x801b2980 (resident pointer)
                                  |
                   +--------------+---------------+
                   |                              |
                   v                              v
          0x80110bec / 0x80110c78        0x801d81b4 pool-B loop
          geometry hit + write +0x54     dispatch table[slot + 0x06]
                   |                              |
                   +-------------> 0x80116574? -+
                                  state +0x54 handler
```

The final arrow is deliberately marked with a question mark. `0x801d81b4` is verified to dispatch every active pool-B record through the table at `0x8015222c`, but the data entry for type `2` has not been recovered from the exported text files. `0x80116574` is a strong candidate because it consumes the same object state field, clears the same resident pointer, and performs player-like damage/recoil lifecycle actions. Runtime confirmation is still required.

## Constructor evidence: `STAGE00:0x801df5b8`

The constructor calls `0x801dfe30` as a stage-condition gate. When it succeeds, it calls `0x80105628`, the pool-B allocator. The returned record is initialized as follows:

| offset | value/action | confidence |
| ---: | --- | --- |
| `+0x00` | `1`, active | verified |
| `+0x01` | `1` | verified; semantic name unresolved |
| `+0x06` | `2`, type/dispatch ID | verified |
| `+0x07` | `0`, subtype | verified |
| `+0x0e/+0x12` | copied from constructor source position | verified |
| `+0x14` | `0xfffe0000` | verified initial x velocity/delta |
| `+0x18` | `0x00060000` | verified initial y velocity/delta |
| `+0x1c` | `0` | verified |
| `+0x20` | `0x4000` | verified gravity/acceleration contract |
| `+0x24` | stage-derived value + 2 | verified; semantic name unresolved |
| `+0x25` | `0`, orientation/flip flags | verified |
| `+0x26` | `4` | verified; semantic name unresolved |
| `+0x27` | `9`, animation group/index | verified |
| `+0x2c` | stage/global halfword | verified |
| `+0x43` | `1` | verified; active physics/lifecycle latch candidate |
| `+0x44` | `4` | verified; semantic name unresolved |
| `+0x46` | `0` | verified |
| `+0x47` | `2` | verified; semantic name unresolved |
| `+0x54/+0x55/+0x56` | `0` | verified; `+0x54` is later used as a state field |
| `+0x5c` | `0xb4` | verified timer |
| `+0x38/+0x3c` | stage-local shape/animation pointer `0x801e28f8` | verified |
| `stage_object + 0x3c` | returned pool-B pointer | verified |
| `0x801b2980` | returned pool-B pointer | verified |

The constructor then calls `0x8010488c(record, 7)` and a resident service at `0x800fd100(0x1d)`, changes the source stage object state, and returns through `0x801049c0`.

## Per-frame lifecycle

`STAGE00:0x801d81b4` is a full frame entry, not a constructor. Its pool-B phase uses base `0x801b12ac`, stride `0x60`, capacity `32`; active records are filtered by `+0` and the deletion bit; coordinate shadows are copied from `+0x0e/+0x12`; and the handler is loaded from table `0x8015222c` using `+0x06`. A second pass processes records carrying the deletion bit.

The same entry then services pools C, the stage-local pool, D, E, and deferred/deletion passes. This gives a concrete lifecycle boundary for the player candidate even though the type-2 function pointer is still indirect.

## Input, targeting, camera, and respawn status

The verified input routine `0x801019d0` has no direct static `jal` caller in the recovered main assembly. It writes current `0x8015e294`, previous `0x8015e296`, and rising edge `0x8015e298`; no static consumers of previous or rising-edge storage were recovered. `0x80116574` reads current bit `0x1000` in its `+0x54` states `4/5`, making it the strongest input-adjacent resident candidate, but no button meaning is assigned.

`0x80110bec` and `0x80110c78` independently load `0x801b2980`, call `0x801076cc` for geometry overlap, and write the candidate's `+0x54` to `1/2/3` or `6`. `0x801120cc` and `0x80111510` are generic pool-A target-selection services and do not directly reference the global pointer.

Camera-follow evidence is independent but not conclusive: STAGE03 `0x801e415c` reads a referenced object pointer from a stage object `+0x54`; STAGE03 `0x801e3d1c` and STAGE00 `0x801dc7e4` write camera globals from object coordinates. These pointers must be compared against `0x801b2980` at runtime.

No checkpoint/respawn writer was isolated. Repeated resident targets `0x80111b28`, `0x80111858`, and `0x80111cb4` participate in overlay event/camera paths but are not exported resident entries. The candidate's cleanup is visible; replacement construction after death remains unresolved.

## Confidence discipline

Verified facts are direct assembly/dataflow facts. High-confidence conclusions require at least two independent signals, such as construction plus enemy targeting. Medium candidates rely on shared fields or an unresolved indirect table. Speculative labels such as “health,” “death,” “shoot,” or “camera follow” are not promoted to function names.

Detailed evidence is in [object_ownership_inventory.csv](object_ownership_inventory.csv). The targeted runtime procedure is in [duckstation_player_debug_procedure.md](duckstation_player_debug_procedure.md).
