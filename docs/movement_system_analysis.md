# Mega Man 8 movement system analysis

This report isolates the movement helpers around MM8 addresses `0x80104c34`,
`0x80104c58`, `0x80104c9c`, `0x80104ccc`, and `0x80104d00`. The conclusions
come from the original MM8 MIPS instruction sequences and their direct callers.
The X4 `move_object`/`move_with_gravity` functions are supporting comparisons
only.

## Verified arithmetic model

The movement fields are 32-bit signed fixed-point values with a Q16.16
interpretation:

| Field | Role | Evidence |
|---|---|---|
| `+0x0C` | x position | `0x80104c34` adds `+0x14` and stores it; creators write integer x to high half `+0x0E`. |
| `+0x10` | y position | `0x80104c34` subtracts `+0x18` and stores it; creators write integer y to high half `+0x12`. |
| `+0x14` | x velocity/delta | `0x80104d00` adds it into x; `0x80105120` writes it from angle/magnitude. |
| `+0x18` | y velocity/delta | `0x80104c34` subtracts it from y; `0x80104c58`/`0x80104ccc` update it. |
| `+0x1C` | x acceleration/delta | Added into `+0x14` by `0x80104c58` and `0x80104c9c`. |
| `+0x20` | y acceleration/gravity delta | Subtracted from `+0x18` by `0x80104c58` and `0x80104ccc`. |

The Q16.16 conclusion is supported by explicit constants. For example,
`0x80111658` stores `0x20000` and `0xffffe000` into movement words, and
`0x80116574` stores `0x30000`, `0xfffd0000`, `0x2071c`, and `0x4000` into the
same offset family. These are sensible fixed-point velocities/accelerations,
not integer pixel values. The use of `sh` at `+0x0E/+0x12` establishes those
halfwords as the integer halves of the full position words.

## Anchor semantics

### `0x80104c34`: position integration

```text
v0 = [a0 + 0x0C]
a1 = [a0 + 0x14]
v1 = [a0 + 0x10]
a2 = [a0 + 0x18]
v0 = v0 + a1
v1 = v1 - a2
[a0 + 0x0C] = v0
[a0 + 0x10] = v1
```

This is the verified MM8 equivalent of the X4 movement shape, but it does not
establish a shared structure. Direct static callers are at `0x801256e8`,
`0x8011c858`, `0x80118a6c`, `0x8010ca04` (two sites), and `0x8010c930` (two
sites).

### `0x80104d00`: x-only speed integration

It loads `+0x0C` and `+0x14`, adds them, and stores the result at `+0x0C`.
Direct callers are `0x80119f74` and `0x80115d5c`. This is a high-confidence
speed helper, but `+0x14` is still described as a delta/velocity rather than
given a speculative game-specific name.

### `0x80104d18`: y-only movement helper

It computes `[a0+0x10] -= [a0+0x18]`. No direct `jal` caller was found in the
exported main assembly, so it may be reached indirectly or be unused. It is
included as a newly identified member of the same movement family.

### `0x80104c58`: acceleration and integration

```text
[+0x14] += [+0x1C]
[+0x18] -= [+0x20]
[+0x0C] += [+0x14]
[+0x10] -= [+0x18]
```

Direct callers are at `0x801248a0`, `0x80110f2c`, `0x8010f3d0`, `0x8010f33c`,
and `0x8010e8f8`. The helper has the same sign convention as the X4 gravity
family but MM8 does not include the X4 direction branch or terminal-speed clamp
inside this body.

### `0x80104c9c`: x acceleration plus y integration

It computes `[+0x14] += [+0x1C]`, `[+0x10] -= [+0x18]`, and then
`[+0x0C] += [+0x14]`. No direct static caller was found. It is therefore a
verified helper body but only a medium-confidence member of the active movement
system.

### `0x80104ccc`: y acceleration plus integration

It computes `[+0x18] -= [+0x20]`, `[+0x0C] += [+0x14]`, and
`[+0x10] -= [+0x18]`. Direct callers are at `0x8012abb8`, `0x80128e68`, and
`0x8010f460`.

## Angle and velocity construction

`0x80104db0` is an 820-byte integer-coordinate direction helper. It reduces
coordinate deltas into eight angular sectors and returns values on an 8-bit
circle, using constants such as `0x40`, `0x80`, `0xC0`, and `0xE0`.

`0x801050e4` is its object wrapper: it reads the integer coordinates at
`+0x0E/+0x12` from two objects and passes them to `0x80104db0`.

`0x80105120` converts an angle and magnitude into velocity. It indexes the
16-bit table at `0x801395f0` using a 64-step angle representation, multiplies
the table value by the low 16 bits of the magnitude, shifts right by 7, applies
sign bits from the angle, and stores the results at `+0x14` and `+0x18`.
The table begins with values `0x0000, 0x0324, 0x0647, ...`, consistent with a
scaled sine table. The storage format is verified Q16.16; the caller-facing
unit of the magnitude argument is not yet named.

## Movement-adjacent object services

Several nearby routines establish how movement fields are consumed:

- `0x80104a68` checks integer coordinates against camera bounds and writes byte
  `+0x05`, providing the current visibility service.
- `0x8010488c` and `0x801049c0` select/advance animation data through fields
  `+0x27`, `+0x28`, `+0x2E`, `+0x31`, and `+0x32`.
- `0x801076cc`, `0x80107d00`, and `0x801078c0` use integer coordinates and
  object-relative shape data for collision tests; they do not use X4 offsets.
- `0x801120cc` selects pool-A objects using squared coordinate distance, while
  `0x8010757c` performs a collision/interaction scan of pool B.

## Caller and category status

The anchor callers span multiple object families. The assembly proves their
field contract, but not whether a caller is a player, enemy, projectile, or
effect. In particular, pool E has a central update/dispatch path, while several
other pools are accessed through state-specific creators and queries. Category
assignments remain hypotheses until overlay code and the dispatch tables are
mapped.

## Unresolved movement questions

- Are `+0x1C` and `+0x20` always acceleration/gravity, or are they reused as
  object-specific words in non-moving families?
- Is the low 16-bit fraction preserved intentionally when creators write only
  the integer half of a position?
- Which callers use `0x80104c9c` indirectly?
- Does the `0x801395f0` table represent a full sine table shared by all
  movement-capable objects, or only a selected projectile/effect family?
- Which overlay routines apply collision response and then invoke the movement
  helpers?

No matching C source was reconstructed and no function names were changed.
