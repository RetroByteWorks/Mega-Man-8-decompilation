# Mega Man 8 overlay loading analysis

This investigation covers all 15 files in `OVL`: `DEMO.BIN` and
`STAGE00.BIN` through `STAGE0D.BIN`. The resident executable and the raw
overlay files were used as the primary evidence.

## Verified loader

The resident loader is `FUN_800fc648` at `0x800fc648`.

```text
0x800fc650  move v0,a0
0x800fc654  lui  a1,0x801d
0x800fc658  sll  v1,v0,2
0x800fc65c  sw   ra,0x10(sp)
0x800fc660  ...  load PTR_DAT_80137658[v0]
0x800fc668  ...  load DAT_8013761c[v0]
0x800fc674  ...  DAT_801c738c = v0
0x800fc680  ...  DAT_801c73d0 = selected entry point
0x800fc684  jal  0x800fb7a4
0x800fc688  ori  a1,zero,0x8000
```

The destination argument is therefore exactly `0x801D8000`. The selected
entry point is saved in `DAT_801c73d0`, and the current overlay index is saved
in `DAT_801c738c`. `FUN_800fb7a4` at `0x800fb7a4` obtains the CD position and
size with `FUN_800fc238` at `0x800fc238`, then starts the CD read through
`FUN_800fb820` at `0x800fb820`.

The resource record format used by `FUN_800fc238` is three words:

```text
resource + 0x00   CD logical block address
resource + 0x04   byte size
resource + 0x08   resource/module ID
```

The records begin at `0x80136f7c`, with 12-byte entries. The overlay records
are resource indices 8 through 22. Their values exactly match the extracted
files, including the byte sizes and the ID word stored at file offset zero.

| overlay | file ID | resource index | CD LBA | size | selected entry point |
|---|---:|---:|---:|---:|---:|
| DEMO.BIN | 5 | 8 | `0x1ecaa` | `0x41c8` | `0x801d80a8` |
| STAGE00.BIN | 6 | 9 | `0x1ecb3` | `0xa9b0` | `0x801d81b4` |
| STAGE01.BIN | 7 | 10 | `0x1ecc9` | `0xf11c` | `0x801d802c` |
| STAGE02.BIN | 8 | 11 | `0x1ece8` | `0x10dc8` | `0x801d8054` |
| STAGE03.BIN | 9 | 12 | `0x1ed0a` | `0x12130` | `0x801d80ac` |
| STAGE04.BIN | 10 | 13 | `0x1ed2f` | `0xf57c` | `0x801d8004` |
| STAGE05.BIN | 11 | 14 | `0x1ed4e` | `0x12e10` | `0x801d80a8` |
| STAGE06.BIN | 12 | 15 | `0x1ed74` | `0xdccc` | `0x801d8128` |
| STAGE07.BIN | 13 | 16 | `0x1ed90` | `0x8cb0` | `0x801d805c` |
| STAGE08.BIN | 14 | 17 | `0x1eda2` | `0x9394` | `0x801d8034` |
| STAGE09.BIN | 15 | 18 | `0x1edb5` | `0x3b44` | `0x801d8018` |
| STAGE0A.BIN | 16 | 19 | `0x1edbd` | `0xa1d0` | `0x801d8078` |
| STAGE0B.BIN | 17 | 20 | `0x1edd2` | `0x10884` | `0x801d80d8` |
| STAGE0C.BIN | 18 | 21 | `0x1edf4` | `0x130dc` | `0x801d81ac` |
| STAGE0D.BIN | 19 | 22 | `0x1ee1b` | `0x2123c` | `0x801d8048` |

The selected-entry column is the table at `0x80137658`. It is not a
speculative address calculation: each value equals `0x801d8000 +` the first
stack-frame prologue offset in the corresponding file. The same table is used
as the callback target in `DAT_801c73d0`.

## CD-ROM path and call sites

The low-level path is:

```text
FUN_800fc648
  -> FUN_800fb7a4
     -> FUN_800fc238       copy LBA/size/ID record
     -> FUN_800fb820       set CD callbacks and issue CD commands
        -> CdControl / CdRead2 / CD interrupt handlers
```

`FUN_800fc648` is called from the state-transition code at `0x801014e8`, and
from initialization paths at `0x801216f8` and `0x80121dfc`. The transition
code at `0x80101684` compares the current loaded index and calls the loader
with the next index. The selected overlay callback is invoked once per frame
by `FUN_8011c944` at `0x8011c944` and by `FUN_800feb44` at `0x800feb44` through
`DAT_801c73d0`.

The game also contains generic memory-card file helpers at `0x800fe31c`,
`0x800fe400`, and `0x800fe848`. Those use the BIOS filesystem calls, but no
call from the verified overlay-loading path uses them. They should not be
mistaken for the stage overlay loader.

## Format and transformation findings

Every overlay begins with a little-endian ID word. The bytes immediately
following that word vary in length, but all files contain raw R3000A MIPS code.
The first code offsets are listed in the companion CSV. The stage files share
a nearly identical 448-byte bootstrap body after their first code offset;
`DEMO.BIN` has a different bootstrap, consistent with a demo-specific module.

The loader reads the file into the shared destination using the CD request
structure and does not show a decompressor, relocation loop, pointer fixup, or
post-read copy. The absolute addresses in the overlay code are consequently
linked for the shared `0x801d8000` address. The only visible padding is CD
sector padding implied by the LBA table; the recorded byte sizes are the
actual file sizes.

There is no `PS-X EXE` header in any overlay, and no known compression
signature was found at the file starts. The first four bytes are module
metadata, not a load header that must be skipped by the CD loader.

## Object dispatch and resident calls

The shared stage bootstrap directly references resident object pools and
dispatch tables. For example, the `STAGE04.BIN` bootstrap at file offset
`0x04` (runtime `0x801d8004`) contains:

- a direct call to resident `0x8010bc48`;
- pool B at `0x801b12ac`, stride `0x60`, capacity 32, with a resident table
  at `0x8015022c`;
- pool D at `0x801b1eec`, stride `0x50`, capacity 32, with a resident table
  at `0x8015027c`;
- pool A at `0x8015b174`, stride `0x60`, capacity 64, with a loaded-image
  table near `0x801e6a2c`;
- pool C at `0x801d184c`, stride `0x40`, capacity 64, with a loaded-image
  table near `0x801e6bb4`.

The bootstrap loops active objects, copies object fields at offsets `+0x08` and
`+0x0c` to callback/result fields at `+0x2e` and `+0x30`, and calls an indexed
function with `jalr`. This verifies that the overlay entry code participates
in stage object dispatch and that stage-specific callback tables are present
inside the loaded image. The exact semantic name of each loaded table remains
unresolved.

Pool E is dispatched by resident `0x8011ef28` through table `0x8015029c`.
That resident table contains 63 addresses in the overlay region, including
`0x801d8378`, `0x801dfe58`, `0x801e0058`, and many `0x801e....` targets. They
are valid overlay-region callback slots, but the static main-executable table
does not by itself prove which stage file supplies each slot. One exact word
`0x801e0058` occurs in `STAGE04.BIN` at file offset `0xf188`; this is evidence
of a stage-local dispatch reference, not sufficient evidence to assign that
slot as a function without runtime tracing.

The resident function at `0x801212c8` also performs a direct call to
`0x801d9724`. The target is in the shared overlay region and is a separate
callback site from the entry table. Its file ownership and registration path
remain unresolved; it is recorded as such in the candidate CSV.

## What is not yet proven

- The CD loader and shared base are proven, but the exact run-time contents of
  every callback table after each stage transition require an emulator trace.
- The main `0x8015029c` table contains overlay-region addresses, but static
  evidence does not show all writes that register stage handlers.
- The stage-local tables used by the common bootstrap are identified by
  address and use, but their complete field/handler schemas are not yet
  recovered.
- No claim is made that all overlay function boundaries equal stack-frame
  prologues; the entry points are verified, while additional candidates need
  control-flow analysis.
