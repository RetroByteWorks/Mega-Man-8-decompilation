# Mega Man 8 native object system analysis

This investigation uses the exported MM8 MIPS assembly as the primary source.
The original disc image and Ghidra project were read only. The X4 comparison is
used only to identify terminology and possible subsystem families; no X4 object
layout is applied to MM8.

The detailed evidence tables are:

- [`reference/object_field_map.csv`](../reference/object_field_map.csv), for
  field offsets and confidence;
- [`reference/object_function_candidates.csv`](../reference/object_function_candidates.csv),
  for allocators, lifecycle routines, dispatchers, queries, and movement
  helpers.

## Executive findings

MM8 has a native pool-and-dispatch architecture with at least five repeated
slot arrays. The confirmed pool bounds are:

| Pool label | Base | End (exclusive) | Stride | Capacity | Strongest evidence |
|---|---:|---:|---:|---:|---|
| A | `0x8015b174` | `0x8015c974` | `0x60` | 64 | `0x8010559c`, `0x801055e4`, `0x80105bec`, `0x801120cc` |
| B | `0x801b12ac` | `0x801b1eac` | `0x60` | 32 | `0x80105628`, `0x80105c60`, `0x8010757c` |
| C | `0x801d184c` | `0x801d284c` | `0x40` | 64 | `0x801056b4`, linked creators at `0x80116884` |
| D | `0x801b1eec` | `0x801b28ec` | `0x50` | 32 | `0x801056f4`, `0x80105dbc`, MakeObject selector 2 |
| E | `0x801cf848` | `0x801d1848` | `0x40` | 128 | `0x80105770`, `0x801057b0`, `0x8011ef28` |

The ranges are not inferred from X4. They are directly encoded by MM8 loops and
reset code. `0x801cf540`–`0x801cf840` is also zeroed by `0x801058f0` and shown
in the debug menu with 0x18-byte indexing, but it is not yet proven to be an
object pool; it is recorded as an auxiliary table rather than added to the
five-pool count.

## Allocation and initialization

`0x8010582c` is a selector dispatcher. Its assembly:

```text
andi  a0,a0,0xff
sll   a0,a0,0x2
lui   at,0x8014
addu  at,at,a0
lw    v0,-0x7b8c(at)       ; table base = 0x80140474
jalr  v0
```

The table at `0x80140474` is in the original executable and begins with these
entries:

| Selector | Target | Interpretation |
|---:|---:|---|
| 0 | `0x8010559c` | pool-A first-free allocator |
| 1 | `0x8010559c` | pool-A first-free allocator |
| 2 | `0x801056f4` | pool-D first-free allocator |
| 3 | `0x80105770` | pool-E first-free allocator |
| 4 | `0x801057ec` | internal return/fallback target; not an exported function entry |
| 5–63 | `0x801069f0` | shared fallback/internal target; not a standalone exported entry |

The first four selector meanings are verified by the table and allocator
bodies. Selectors 4–255 are not assigned object categories because their
targets land inside larger functions or shared fallback paths.

The direct caller at `0x80101c54` provides the clearest initialization example.
It walks 8-byte records at `0x801c2b3c`, calls `MakeObject` when a record becomes
active, then sets:

- byte `+0x00` to 1;
- byte `+0x06` from the record's type byte;
- byte `+0x07` from the record's subtype byte;
- halfwords `+0x0E` and `+0x12` from record position plus caller offsets;
- word `+0x08` to the source record pointer.

This establishes a real MM8 allocation/initialization path without assigning a
speculative game name to the resulting object.

The common lifecycle helper at `0x80105864` clears bytes `0x00–0x05`, byte
`0x07` in the branch delay slot, and the word at `+0x08`. It does not clear the
entire slot. `0x801058bc` is an owner-aware wrapper: if `+0x08` is nonzero it
clears byte zero of the referenced record, then calls `0x80105864`.

## Object categories

Only some category roles are currently supportable:

- Pool A is a stage-record-backed object family: its creator stores a source
  record pointer at `+0x08`, and its cleanup routine releases those records.
- Pool B participates in an explicit collision/interaction scan at
  `0x8010757c`, which tests pool-B objects through `0x801076cc` and applies a
  response through `0x80107400`. Calling these “enemy” or “player” objects is
  still a hypothesis.
- Pool C is used by creators that form linked chains through `+0x38`; it is a
  likely visual/effect family, but the category is not verified.
- Pool D is selected by MakeObject selector 2 and has type-filter query support;
  its gameplay category remains unresolved.
- Pool E is a heavily used transient dispatch pool. `0x8011ef28` updates all
  128 slots and dispatches by byte `+0x06`; many callers create short-lived
  visual/effect-like records here. “Effect/visual pool” remains a hypothesis,
  not a confirmed name.

The absence of a single central update loop for pools A–D in the exported main
code suggests that some updates are state-specific or supplied by overlay code.
That is an observation about the current static cross-reference set, not proof
that those pools are updated only by overlays.

## Update, dispatch, and queries

`0x8011ef28` is the clearest native update dispatcher. For each slot in
`0x801cf848`–`0x801d1848`, it:

1. checks byte `+0x00`;
2. copies integer position halves `+0x0E/+0x12` to `+0x34/+0x36`;
3. calls an indirect function from the table at `0x8015029c`, indexed by byte
   `+0x06`.

It is called from multiple frame/state loops, including `0x80121cd4`,
`0x8011f0a8`, `0x8011e05c`, `0x8011dc78`, `0x800ff8c4`, and `0x800feb44`.

The type-query routines at `0x80105c60`, `0x80105d48`, and `0x80105dbc` scan
pools B, A, and D respectively. They require byte zero active, compare byte
`+0x06` to a requested type, exclude one supplied pointer, and write matching
pointers to `0x801b1040`.

`0x801120cc` scans pool A using integer positions and a squared-distance helper
at `0x801054b4`; it also reads byte `+0x48` while choosing among candidates.
This provides a second confirmed query pattern distinct from dispatch.

## Field structure established so far

The common header fields that can be stated without relying on X4 are:

```text
+0x00  byte    active/occupied
+0x01  byte    common state/flag, exact role unresolved
+0x03  byte    lifecycle/update state in some families
+0x05  byte    visibility or mode state
+0x06  byte    pool-local type/dispatch ID
+0x07  byte    subtype/variant
+0x08  word    back-reference or auxiliary pointer in some families
+0x0C  word    x position, Q16.16 arithmetic
+0x10  word    y position, Q16.16 arithmetic
+0x14  word    x velocity/delta, Q16.16 arithmetic
+0x18  word    y velocity/delta, Q16.16 arithmetic
+0x1C  word    x acceleration/delta for movement-capable objects
+0x20  word    y acceleration/gravity delta for movement-capable objects
+0x25  byte    orientation/flip flags; bits 0x40 and 0x80 are verified
+0x27  byte    animation table/group selector in animated families
+0x28  word    animation data pointer/cursor in animated families
+0x34  half    pool-E x position shadow/cache
+0x36  half    pool-E y position shadow/cache
+0x48  byte    pool-A relationship/priority counter
+0x4A  half    pool-A creator-specific parameter
```

The field map deliberately marks conditional and pool-specific meanings instead
of forcing one universal structure definition.

## Unresolved questions

- Which pool is the canonical player object family, and which are enemy,
  projectile, stage-object, and effect families?
- Are pools A–D dispatched by main-executable state tables, overlay code, or
  both?
- What are the exact semantics of selector values 4–255 in the MakeObject table?
- Which bits of bytes `+0x24–+0x27` control collision, rendering, and facing?
- How are fractional low halves initialized when a creator writes only
  `sh +0x0E/+0x12`?
- What is the maximum number of pointers that the type-query list at
  `0x801b1040` can hold?
- Is `0x801cf540` an object-like pool or only a debug/state table?
- Which overlay BIN contains the update routines for the non-E pools?

No source reconstruction or function renaming was performed.
