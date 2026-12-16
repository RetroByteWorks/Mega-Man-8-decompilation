# Object/movement subsystem 001 historical audit

## Verified helper matches

`MAIN:0x80104c34` and `MAIN:0x80104c58` are the two unique historically
verified functions in correction 001.

`0x80104c34` is a nine-instruction Q16.16 position integrator:

- `object + 0x0c += object + 0x14` (x position plus x velocity)
- `object + 0x10 -= object + 0x18` (y position minus y velocity)

`0x80104c58` is a seventeen-instruction acceleration/gravity integrator:

- `+0x14 += +0x1c` (x velocity plus x acceleration)
- `+0x18 -= +0x20` (y velocity minus gravity/vertical delta)
- then the same x/y position integration as `0x80104c34`.

The functions have no calls, no relocations, and no unresolved relocation
fields. Their candidate and target SHA-256 values are identical. Re-running
`tools.psx_raw.compare_object` with relocation resolution disabled and enabled
produced `exact`, zero mismatches, and zero relocations in both modes. `80104c34`
matches all four historical profiles. `80104c58` matches GCC 2.7.2, 2.8.0,
and 2.8.1; GCC 2.95.2 differs despite the same source semantics. This
confirms the object model and C reconstruction, while also preserving the
compiler-family evidence that GCC 2.95.2 is not uniformly predictive.

The shared dependencies are the fixed-point object fields at `+0x0c/+0x10`,
velocity fields at `+0x14/+0x18`, and acceleration/gravity fields at
`+0x1c/+0x20`. Direct callers are listed in
`verified_motion_helper_callers.csv`. The main callers cover resident object
loops, animation/object updates, and physics state updates; overlay callers
show the helpers are shared engine primitives rather than player-exclusive
functions. Caller ownership remains pool/type dependent.

## Five deferred functions

- `8010488c` selects an animation sequence from `0x8014ff74`, stores the
  cursor at `+0x28`, frame at `+0x2e`, index at `+0x30`, and timers at
  `+0x31/+0x32`. GCC 2.8.x gives the best historical sequence similarity
  (0.7805), but global relocation materialization and temporary register order
  still differ.
- `801049c0` decrements the timer, advances or wraps the cursor using the
  signed frame marker, and reloads frame/timers. GCC 2.8.x reaches 0.5246
  similarity; the target's repeated cursor reloads and branch/delay schedule
  remain different.
- `80104a68` is the camera-region visibility test and calls `80104b84` when
  both integer coordinate ranges pass. GCC 2.7.2 reaches 0.8182 similarity;
  the frame/call shape is correct, but global relocations, register lifetime,
  and epilogue scheduling prevent a raw match.
- `80104aec` is the offset camera-region predicate. Its signed 16-bit range
  arithmetic is semantically reconstructed, but its historical similarity is
  only 0.3733 at best; the target's `sll`/`sra` placement and reuse of the
  offset register need more caller evidence.
- `80104b84` registers an object in a selector-indexed table using the byte
  count at `0x8015c978`, capacity at `0x8013845c`, and pointer table at
  `0x80138428`. The C model is structurally plausible, but the target has a
  distinct stack/delay-slot shape, signed-byte loads, and temporary allocation;
  it remains deferred rather than being forced into an artificial match.

## Batch 002 structure evidence

Batch 002 adds typed pool records while reusing the C89-safe `MM8Object`
header. Confirmed pool geometry is:

| pool | base | stride | span | new evidence |
| --- | ---: | ---: | ---: | --- |
| A | `0x8015b174` | `0x60` | `0x1800` | first-free allocator clears `+0x48`; type queries read `+0x06` |
| B | `0x801b12ac` | `0x60` | `0xc00` | allocator clears word `+0x38`; type queries read `+0x06` |
| C | `0x801d184c` | `0x40` | `0x1000` | active-record scans use byte `+0x00` |
| D | `0x801b1eec` | `0x50` | `0xa00` | active/type scans use bytes `+0x00/+0x06` |
| E | `0x801cf848` | `0x40` | `0x2000` | active-record scan uses byte `+0x00` |

These are layout and dataflow facts, not claims that every pool shares one
complete semantic object type. The 15 new sources are in the batch 002
manifest and queue; all pass the historical C89 compatibility preflight and
modern compilation.
