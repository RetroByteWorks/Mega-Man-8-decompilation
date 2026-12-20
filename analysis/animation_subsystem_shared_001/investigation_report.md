# Shared animation subsystem recovery 001

Date: 2026-12-20

This is a static-research report for `MAIN:8010488c`, `MAIN:801048dc`, and
`MAIN:801049c0`. It uses the original MAIN exports, the existing object/animation
field audit, and direct-call scans of `exports/asm/` and
`overlay_exports-production/`. It does not create a reconstruction source,
compiler variant, historical queue, or ledger promotion.

## Function boundaries

The export inventory gives the following qualified MAIN spans:

| Identity | Bytes | Instructions | Static role |
|---|---:|---:|---|
| `MAIN:8010488c` | 80 | 20 | Select an animation record and initialize the record's animation surface |
| `MAIN:801048dc` | 132 | 33 | Select a record, walk an encoded record sequence, and initialize the current record |
| `MAIN:801049c0` | 128 | 32 | Decrement the frame timer and advance the current record when it expires |

All three are leaf helpers with `a0` as the record pointer and no return-value
use in the exported callers. The no-return-value conclusion is a static ABI
observation; it does not assign a gameplay meaning to `v0`.

## Recovered contracts

### `MAIN:8010488c`

Confirmed assembly behavior:

1. Read `u8 record[0x27]` and use it as a four-byte index into the pointer
   table at `0x8014ff74`.
2. Read the selected `u32` record pointer and add `4 * (u8)a1` to select an
   animation record.
3. Store the selected low byte to `record[0x30]` and the record pointer to
   `record[0x28]`.
4. Copy record halfword `+0` to `record[0x2e]` and record bytes `+2`/`+3` to
   `record[0x31]`/`record[0x32]`.

The table element size and all observed accesses establish a four-byte record
with a raw 16-bit first member and two byte members. The first member is later
tested with signed `lh` in `801049c0`, so a source model should preserve raw
storage and apply signed interpretation only at that use. The helper itself
uses `lhu` and copies the bits; it does not prove a globally signed C member.

Evidence-supported prototype shape:

```text
void FUN_8010488c(AnimationRecord *record, u8 selector);
```

`AnimationRecord` is a structural placeholder, not a promoted universal object
type. The common offsets are supported across the existing object/animation
audit, while pool-specific tails remain separate.

### `MAIN:801048dc`

Confirmed assembly behavior:

1. Mask `a1` and `a2` to bytes. Use `record[0x27]` to select the same
   `0x8014ff74` table row and use `(u8)a1` as its record index.
2. If `a2 == 0`, keep the selected record.
3. Otherwise, repeat up to `(u8)a2` times. Read the current record's signed
   halfword at `+0`; if its sign bit is clear, move to the next four-byte
   record. If its sign bit is set, subtract that halfword shifted left by two
   from the current record pointer. The loop counter is itself byte-sized.
4. Store the resulting pointer to `record[0x28]`, the selector low byte to
   `record[0x30]`, the record halfword to `record[0x2e]`, and record byte `+3`
   to `record[0x32]`.
5. It does not write `record[0x31]`.

The pointer arithmetic is strong evidence for a sign-tagged sequence/jump
encoding in the animation records. It is not evidence for a gameplay command
name. The exact meaning of the signed halfword and the `a2` unit remains an
unresolved semantic question, although the byte-masked traversal contract is
confirmed.

Evidence-supported prototype shape:

```text
void FUN_801048dc(AnimationRecord *record, u8 selector, u8 steps);
```

The `steps` name is descriptive of the loop count only; it must not be read as
a confirmed frame, input, or gameplay count.

### `MAIN:801049c0`

Confirmed assembly behavior:

1. Decrement `record[0x31]` as an unsigned byte and store it back.
2. If the decremented byte is nonzero, return. In particular, an initial zero
   underflows to `0xff` and does not advance on that call.
3. When the decremented byte becomes zero, inspect the signed halfword at
   `record[0x2e]`. If its sign bit is clear, advance `record[0x28]` by four
   bytes. If its sign bit is set, use the signed halfword at the next record to
   compute the alternative pointer adjustment.
4. Reload the selected record's halfword `+0` and bytes `+2`/`+3` into
   `record[0x2e]`, `record[0x31]`, and `record[0x32]`.

This confirms `+0x31` as an unsigned countdown/timing byte in this helper and
`+0x28` as the current record cursor. It does not establish whether `+0x32` is
a phase, command, or other gameplay quantity. The sign-bit-controlled pointer
update is a static sequence-control mechanism, not a confirmed animation-name
or loop-semantic label.

Evidence-supported prototype shape:

```text
void FUN_801049c0(AnimationRecord *record);
```

## Relationships

The three helpers form a static lifecycle:

```text
selector + group (+0x27)  -> 8010488c -> pointer/+0x2e/+0x31/+0x32 initialized
selector + group + steps  -> 801048dc -> pointer/+0x2e/+0x32 selected/walked
each update call          -> 801049c0 -> +0x31 decremented; cursor advanced at expiry
```

`8010488c` initializes both timing bytes. `801048dc` changes the cursor and
reloads only the record's `+3` byte, preserving the existing `+0x31` timer.
`801049c0` consumes `+0x31` and reloads all record-derived fields after a
cursor change. This explains why callers often use `801048dc` for a transition
and then `801049c0` for ordinary update progression without assuming that the
two calls have identical effects.

## Direct caller inventory

The scan counts distinct exported caller identities and direct `jal` sites.
Repeated call sites in one function are counted as sites, not identities. The
module names preserve the separate overlay namespaces.

| Module | `8010488c` callers / sites | `801048dc` callers / sites | `801049c0` callers / sites |
|---|---:|---:|---:|
| `MAIN` | 31 / 39 | 11 / 12 | 26 / 34 |
| `DEMO` | 16 / 29 | 12 / 12 | 19 / 20 |
| `STAGE00` | 68 / 108 | 4 / 4 | 55 / 55 |
| `STAGE01` | 86 / 109 | 4 / 4 | 60 / 61 |
| `STAGE02` | 96 / 157 | 7 / 8 | 77 / 84 |
| `STAGE03` | 101 / 121 | 14 / 14 | 75 / 79 |
| `STAGE04` | 81 / 102 | 5 / 8 | 82 / 89 |
| `STAGE05` | 89 / 134 | 14 / 16 | 80 / 91 |
| `STAGE06` | 85 / 105 | 13 / 16 | 71 / 79 |
| `STAGE07` | 55 / 77 | 7 / 10 | 49 / 51 |
| `STAGE08` | 64 / 78 | 2 / 5 | 41 / 46 |
| `STAGE09` | 39 / 54 | 0 / 0 | 36 / 42 |
| `STAGE0A` | 54 / 72 | 2 / 2 | 48 / 55 |
| `STAGE0B` | 92 / 134 | 12 / 15 | 79 / 89 |
| `STAGE0C` | 129 / 216 | 11 / 14 | 108 / 123 |
| `STAGE0D` | 262 / 320 | 4 / 4 | 231 / 241 |
| **Total** | **1,348 / 1,855** | **122 / 144** | **1,137 / 1,239** |

`8010488c` and `801049c0` are directly called by MAIN and all 15 overlays.
`801048dc` is directly called by MAIN and 14 of the 15 overlays; no direct
`STAGE09` call was found. The exact caller identity for every row is the
`(module, export-file-stem)` pair returned by this bounded scan:

```text
rg -l -i 'jal[[:space:]]+0x8010488c' exports/asm overlay_exports-production --glob '*.asm'
rg -l -i 'jal[[:space:]]+0x801048dc' exports/asm overlay_exports-production --glob '*.asm'
rg -l -i 'jal[[:space:]]+0x801049c0' exports/asm overlay_exports-production --glob '*.asm'
```

The MAIN caller identities are especially relevant to the player subsystem:

- `8010488c`: `8010dea0`, `8010df88`, `8010e0a8`, `80110280`, `80110344`,
  `80110840`, `80110b3c`, `801152e4`, `80116418`, `80116574`, `80116724`,
  `80119058`, `80119518`, `80119f08`, `8011b6a0`, `8011c63c`, `8011d528`,
  `8012148c`, `801218c0`, `80125370`, `80126924`, `8012a920`, `8012bbc8`,
  `8012bfbc`, `8012cc3c`, `8012e54c`, `8012f500`, `8012f674`, `8012f814`,
  `8013133c`, `80131420`.
- `801048dc`: `8010c930`, `8010ca04`, `8010df88`, `80110280`, `80110398`,
  `80116724`, `801258bc`, `8012a920`, `80130774`, `8013114c`, `80131188`.
- `801049c0`: `8010c930`, `8010ca04`, `8010dea0`, `8010df88`, `80110398`,
  `801118cc`, `8011507c`, `80115d48`, `80116724`, `801185a8`, `80118e18`,
  `80119f08`, `8011a710`, `8011ad54`, `8011c858`, `80121b78`, `80125370`,
  `80126924`, `80128e68`, `8012bce8`, `8012e80c`, `8012e940`, `8012f500`,
  `8012f5e4`, `8013133c`, `80131420`.

## Reconstruction value

The contracts can improve previously nonmatching work in three bounded ways:

1. Player sources can use one shared prototype and preserve the distinction
   between initial selection (`8010488c`), transition/sequence walking
   (`801048dc`), and timer-driven advancement (`801049c0`). This directly
   informs `80110280`, `80110344`, `80110398`, `80110b3c`, `8010dea0`,
   `8010df88`, `8010e0a8`, `80110840`, and `80116724`.
2. Object and enemy candidates with confirmed accesses at `+0x27`, `+0x28`,
   `+0x2e`, `+0x30`, `+0x31`, and `+0x32` can inherit the shared animation
   surface and exact byte/halfword access rules. This is directly relevant to
   the existing object-animation pilot and its nonmatching constructor,
   transition, and update functions across the overlays.
3. Mismatch diagnosis can separate wrong animation-field width/prototype and
   cursor/timer control flow from compiler scheduling. A source that emits the
   right call but treats `801048dc`'s third argument as a frame duration, or
   treats `+0x31` as signed, is structurally wrong even if its caller looks
   similar.

The existing helper candidates are useful evidence but remain nonmatching:
`MAIN:8010488c` has a target-sized modern body with raw differences in the
object-animation pilot, `MAIN:801048dc` has a qualified but nonmatching
sequence-walk body, and `MAIN:801049c0` has a prior instruction-count/boundary
drift around the timer and cursor branches. These results support using the
recovered contracts to diagnose source expression shape and register lifetime;
they do not by themselves justify a new correction attempt. The current
three-attempt ledger state and prior reports must be checked before any future
source change.

These are reusable contracts, not authorization to rewrite existing sources.
The prior object-animation reports already contain attempts for some helper
callers, so any correction must consult the dynamic ledger and remain within
the three-attempt limit. No candidate is promoted by this static report.

## Remaining questions and runtime threshold

Static analysis is sufficient for the ABI, field offsets, table address,
record width, timer decrement, and cursor-update logic. Runtime validation is
not required before using these as research contracts.

Only gameplay-semantic questions remain: the meaning of the table group at
`+0x27`, the identity of the record halfword's sign-tagged control encoding,
and whether `+0x32` is a phase or another record byte in a particular caller.
If one of these is needed for a specific reconstruction, use one reproducible
intro-stage observation with execution breakpoints at `MAIN:8010488c` and
`MAIN:801049c0`. Capture `a0`, `a1`, `+0x27`, `+0x28`, `+0x2e`, `+0x30`,
`+0x31`, and `+0x32` before/after each call. Do not infer gameplay names from
the values alone.
