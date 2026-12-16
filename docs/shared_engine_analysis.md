# MM8/X4 shared-engine analysis

This comparison uses the completed MM8 audit as its input and compares only the
454 rows classified as `unidentified_game`. Sony Psy-Q functions, BIOS wrappers,
compiler/startup code, synthetic GTE entries, RAM artifacts, malformed entries,
and X4 data/SDK assembly were excluded. The X4 reference was read from
`<external-reference-root>`; its US executable is the PS-X EXE
`build/us/main.bin` and its source/assembly reference is the checked-in
`src/main` and `asm/us/main/{matchings,nonmatchings}` tree.

The complete per-function result is
[`reference/mm8_x4_function_matches.csv`](../reference/mm8_x4_function_matches.csv).
It has exactly 454 data rows, retains every MM8 address as `FUN_...`, and does
not rename any MM8 function.

## Method

The comparison used 3,704 parsed X4 code functions after excluding X4 data and
`psxsdk` paths. For each MM8/X4 pair it compared:

- normalized MIPS mnemonic sequences and three-instruction n-grams;
- instruction count/size and branch, load, store, and return counts;
- immediate constants and memory-reference offsets;
- call counts and indirect-call shape;
- control-flow sequence similarity;
- X4 source-module and subsystem context where a candidate survived the
  structural filter.

The score is a triage measure, not an identity proof. Address constants and
object-field offsets were not treated as portable: the two games load at
different addresses and the object layouts are demonstrably different. X4
source names are used as evidence for the X4 side only.

## Strongest candidates

| MM8 address | MM8 instructions | X4 address / function | Confidence | Evidence |
|---|---:|---|---|---|
| `0x8010582c` | 14 | `0x800293e8` `MakeObject` | confirmed | Exact normalized sequence: mask an 8-bit selector, scale by four, index a dispatch table, indirect-call the selected maker, restore `ra`, return. Only the table address differs. |
| `0x80104c34` | 9 | `0x8002b718` `move_object` | confirmed | Exact normalized load/add/subtract/store sequence. MM8 uses fields at `0x0c/0x10/0x14/0x18`; X4 uses `0x08/0x0c/0x20/0x24`, so this is a shared behavior/implementation shape, not evidence of one common struct. |
| `0x80104d00` | 6 | `0x8008aed0` `unused_ride_armor_apply_x_speed` (same body as X4 `0x80089f94` `ride_armor_pilot_apply_x_speed`) | high | Exact normalized fixed-point velocity accumulation. The two X4 bodies are identical, so the specific X4 caller cannot be selected from this function alone. |
| `0x80104c58` | 17 | `0x8002b694` `move_with_gravity` | medium | Same adjacent MM8 movement-helper family and the same fixed-point add/subtract sign convention for position and velocity. X4 has an additional direction branch and terminal velocity clamp; offsets differ. |
| `0x80104c9c` | 12 | `0x8002b694` `move_with_gravity` | medium | Acceleration, vertical integration, and position update are consistent with the X4 movement helper, but the MM8 body is a smaller variant. |
| `0x80104ccc` | 13 | `0x8002b694` `move_with_gravity` | medium | Gravity/velocity update followed by position integration; the match is behavioral-family evidence only. |

No candidate is classified as a confirmed identical source function. The
`confirmed` label above means the normalized algorithmic correspondence is
confirmed against the X4 machine code; it does not assert common source text or
common object layout.

## Triage counts

| Result in the comparison CSV | Count |
|---|---:|
| Exact/algorithmic `confirmed` | 2 |
| `high` | 1 |
| `medium` behavioral-family candidates | 3 |
| `low` weak structural or ambiguous-shape candidates | 101 |
| No defensible candidate (`none`) | 347 |
| **MM8 game comparison rows** | **454** |

The one-instruction/two-instruction no-op shape at MM8 `0x8010179c` is recorded
as low-confidence ambiguous evidence because many unrelated X4 state functions
share the same return-only body. It is not assigned an X4 name.

## Requested subsystem review

The strongest usable evidence is concentrated in fixed-point movement and
object dispatch. Normalized sequence and control-flow ranking did not produce a
defensible medium-or-better match for controller input, sprite rendering,
animation processing, collision detection, stage loading, camera scrolling,
archive parsing, or memory management. Those subsystems remain comparison
targets for a later pass using recovered MM8 data structures and call graphs;
they are not negative claims that the games have unrelated implementations.

The X4 reference confirms relevant engine families for future work, including
`player_update`, `set_animation`, `animate_object`, collision helpers,
object-pool allocation, camera/background code, stage archive code, and memory
card/runtime support. Those names were used as semantic anchors, but a similar
name or subsystem role was not sufficient to promote an MM8 row.

## Limitations and next safe step

MM8 call targets are mostly generic `FUN_...` names, while X4 call targets use a
different link map and many X4 functions are subsystem-specific. Consequently,
call relationships were used for shape/complexity evidence rather than direct
callee identity. Constants and field offsets were reported, but matches with
different offsets were not rejected when the operation sequence was otherwise
exact. The next useful step is to recover MM8 object and animation layouts,
then re-run the same comparison with structure-aware field roles; no source
reconstruction is required for that step.
