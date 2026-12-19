# Subsystem-oriented engine recovery 001

Date: 2026-12-18  
Status: active investigation; count-driven reconstruction campaigns suspended.

## Scope and preservation

The historical compiler fidelity investigation is closed and preserved at
[`compiler_fidelity_report.md`](../reconstruction_pipeline/compiler_fidelity_investigation_001/compiler_fidelity_report.md), its machine-readable audit, and the knowledge-base/project-state entries. The compiler profiles, MASPSX/GNU assembler pipeline, verification rules, existing source versions, and 547-row historical ledger remain unchanged.

This pass does not create a reconstruction queue or alter any candidate source.
Strict raw-byte, canonical, relocation, boundary, provenance, and ledger rules
remain in force. Static labels below are not promotions to verified source
identities.

## Selected recovery subsystem

Object allocation/lifecycle is the first target, with the player-controller
relationship as its gameplay-critical branch. It has the strongest independent
evidence combination:

1. five pool geometries are encoded by resident allocators;
2. `STAGE00:801df5b8` allocates a pool-B record with a complete header and
   type/subtype values;
3. the returned pointer is stored both in the stage object and resident global
   `0x801b2980`;
4. resident collision routines independently target that global and write its
   `+0x54` state; and
5. a resident handler candidate clears the same global on a terminal path.

This is stronger than selecting a function by overlay similarity or input use.
It also exposes the highest-value missing dependency: the runtime contents and
registration path of pool-B dispatch table `0x8015222c`.

## First investigation result: pool-B dispatch registration

The exported STAGE00 frame loop at `0x801d81b4` forms `s2 = 0x8015222c`,
indexes it by pool-B byte `+0x06`, loads a word, and calls it with the slot
pointer. The preserved main-image contents at the corresponding address are:

```text
0x8015222c: 0x005e005f  0x005f0060  0x00730073  0x00620063
0x8015223c: 0x00640063  0x00650072  0x00670066  0x00770077
0x8015224c: 0x00000000  0x00010001  0x00020002  0x00030003
```

These are data-like values, not executable addresses. The existing runtime
session observed the same data-like values at `0x8015222c` while Mega Man was
idle. Therefore the table used by the frame loop must be populated, aliased,
or interpreted through a runtime path not present in the preserved static data
snapshot. `MAIN:80116574` remains a strong state-handler candidate, but it is
not promoted as `table[2]` until the actual loaded word immediately before the
`jalr` is captured.

The entry loop itself is not ambiguous: it checks active byte `+0`, rejects the
deletion bit `0x80`, copies halfwords `+0x08/+0x0c` to `+0x2e/+0x30`, indexes
by `+0x06`, and calls with the pool-B slot base. This provides the precise
runtime breakpoint and register contract for the next read-only trace.

## Dependency map

The row-level map is [`dependency_map.csv`](dependency_map.csv). Status means:

- `verified`: direct assembly/dataflow or repeatable runtime observation;
- `partial`: strong multi-signal relationship with an unresolved edge;
- `unidentified`: a required function/table/relationship is not yet isolated.

The current dependency graph is:

```text
PadRead/PAD_dr
      -> MAIN:801019d0
      -> current/previous/edge input globals
      -> indirect frame/state consumers

STAGE00:801df5b8 -> MAIN:80105628 -> pool B slot
       |                 |
       |                 +-> +0x06 = 2, +0x07 = 0
       +-> stage +0x3c and MAIN:0x801b2980
                              |
                 +------------+-------------+
                 |                          |
          enemy collision writers       STAGE00:801d81b4
          80110bec/80110c78             -> 0x8015222c[type]
                 |                          |
                 +-> object +0x54           +-> unidentified type-2 handler

Object fields + movement helpers + animation helpers + collision helpers
                              |
                       overlay state routines
                              |
                  loaded-overlay callback tables
```

## Missing shared models

The next source-model work should be evidence capture, not speculative C
generation. The reusable definitions that would improve several subsystems are:

| model | presently supportable facts | missing evidence |
| --- | --- | --- |
| common object prefix | active byte `+0`; type/subtype `+6/+7`; Q16.16 position/velocity at `+0x0c/+0x10/+0x14/+0x18`; acceleration/gravity at `+0x1c/+0x20`; orientation `+0x25`; animation surface `+0x27/+0x28/+0x2e/+0x31/+0x32` | pool-specific reuse of `+0x01–+0x05`, `+0x24`, and tail fields |
| pool-B record | 0x60-byte stride, 32 slots, constructor type 2/subtype 0, stage owner link, resident pointer | exact type-2 handler and state meanings, especially `+0x54` |
| animation record | two-level pointer table near `0x8014ff74`; signed halfword frame/command plus duration/phase bytes | complete command encoding and player group IDs |
| input state | raw pad word, seven configurable masks, normalized current/previous/rising-edge words | scheduler caller and button semantics |
| allocation selector | 8-bit selector into maker table `0x80140474`; known pool A/D/E targets | selector source records and meanings of remaining entries |
| collision shape | resident overlap/environment services and orientation bits | descriptor layout, owner pointer, and response flags for the player candidate |
| overlay callback | shared base `0x801d8000`, resident callback tables, per-module entry points | per-load table registration and callback ownership |

## Runtime-confirmed versus static hypotheses

Runtime-confirmed observations currently include the STAGE00 module ID and
entry execution, controller-normalizer location, idle value of
`0x801b2980`, and data-like contents at `0x8015222c`. Static evidence confirms
the pool geometry, constructor stores, movement/animation/collision helper
bodies, and resident-to-overlay address relationships.

The following remain hypotheses: that `0x801b2980` is always the canonical
player pointer, that `80116574` is pool-B type 2, that `+0x54 = 6` is death,
that STAGE03 `801e4dac` is player movement, and that any overlay callback in
the shared address range belongs to the currently loaded stage without a
registration trace.

## Actionable next steps

1. Use the existing DuckStation procedure to break at construction return
   `STAGE00:801df5e4`, the pool-B indirect call `STAGE00:801d8250`, and the
   candidate handler `MAIN:80116574`.
2. Record the returned slot, `a0`, `a0+6/+7`, `s2`, the word loaded at
   `s2 + (a0+6)*4`, and the return address. This resolves the table[2] edge
   without changing any source or compiler configuration.
3. Correlate one input transition from `801019d0` with candidate field changes
   at `+0x14/+0x18`, `+0x25`, `+0x27`, `+0x2e`, `+0x31/+0x32`, and `+0x54`.
4. Trace one collision transition through `801076cc` and one cleanup/respawn
   transition through `80105864`, `801160c8`, and the constructor.
5. Only after the type-2 handler and field contract are runtime-supported,
   draft a small C89 model for the shared object prefix. Any later historical
   test must use an isolated, independently reported source queue.

The existing procedure already specifies the breakpoints and interpretation
rules in [`duckstation_player_debug_procedure.md`](../player_controller/duckstation_player_debug_procedure.md). No external emulator trace is available in this workspace, so the next dependency edge is the genuine external-runtime blocker; the static investigation is complete enough to make that trace targeted rather than exploratory.

## Resident player correction and next investigation

The DuckStation evidence resolves the primary player identity sufficiently for
static recovery: resident base `0x8015e23c`, dispatcher `MAIN:0x8010c184`, and
handler table `MAIN:0x80138914` with 65 entries ending before `0x80138a18`.
The first seven entries have useful assembly-supported behavior labels: idle
or neutral transition, walking, movement integration, launch/jump candidate,
fall/landing recovery, timed neutral transition, and action/collision. The
remaining entries are enumerated without speculative names in
`player_state_table.csv`.

The prior Pool-B player hypothesis is revised rather than erased. The
STAGE00 constructor and `0x801b2980` chain remain valid for a separate pooled
object, target, and lifecycle relationship. They are not used as proof of
resident player ownership.

The next static work is to decode the seven supported handlers and their common
helpers into a field/prototype model, then trace table-entry call sites and
state writes. No new reconstruction queue is authorized by this report.

## Regression boundary

No compiler profile, verification script, source, overlay export, or ledger row
was changed by this investigation. The 547 verified identities remain the
baseline. Regression commands should be run after any future source or model
change; this report itself is documentation-only.
