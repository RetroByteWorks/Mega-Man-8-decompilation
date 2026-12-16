# Mega Man 8 overlay memory map

## Shared load region

All 15 overlay files are loaded to the same destination:

```text
overlay base       0x801d8000
largest file       STAGE0D.BIN, 0x2123c bytes
largest end        0x801f923c (exclusive)
```

The base is verified by the instruction sequence at `0x800fc650`–`0x800fc688`:
`FUN_800fc648` constructs `a1 = 0x801d8000` and passes it to
`FUN_800fb7a4`. The entry table at `0x80137658` independently confirms the
base because every entry equals the base plus the first MIPS stack-frame
prologue offset in its file.

The files are not resident simultaneously. Loading a new module overwrites
the previous contents of this region. The resident executable keeps callback
addresses in tables and replaces the selected per-frame callback in
`DAT_801c73d0`.

## File ranges and entry points

The table below uses the verified raw-file mapping
`runtime = 0x801d8000 + file_offset`. End addresses are exclusive.

| file | ID | size | runtime range | code/entry offset | entry point | evidence |
|---|---:|---:|---|---:|---:|---|
| DEMO.BIN | 5 | `0x41c8` | `801d8000–801dc1c8` | `0xa8` | `0x801d80a8` | `0x80137658[0]` |
| STAGE00.BIN | 6 | `0xa9b0` | `801d8000–801e29b0` | `0x1b4` | `0x801d81b4` | `0x80137658[1]` |
| STAGE01.BIN | 7 | `0xf11c` | `801d8000–801e711c` | `0x2c` | `0x801d802c` | `0x80137658[2]` |
| STAGE02.BIN | 8 | `0x10dc8` | `801d8000–801e8dc8` | `0x54` | `0x801d8054` | `0x80137658[3]` |
| STAGE03.BIN | 9 | `0x12130` | `801d8000–801ea130` | `0xac` | `0x801d80ac` | `0x80137658[4]` |
| STAGE04.BIN | 10 | `0xf57c` | `801d8000–801e757c` | `0x04` | `0x801d8004` | `0x80137658[5]` |
| STAGE05.BIN | 11 | `0x12e10` | `801d8000–801eae10` | `0xa8` | `0x801d80a8` | `0x80137658[6]` |
| STAGE06.BIN | 12 | `0xdccc` | `801d8000–801e5ccc` | `0x128` | `0x801d8128` | `0x80137658[7]` |
| STAGE07.BIN | 13 | `0x8cb0` | `801d8000–801e0cb0` | `0x5c` | `0x801d805c` | `0x80137658[8]` |
| STAGE08.BIN | 14 | `0x9394` | `801d8000–801e1394` | `0x34` | `0x801d8034` | `0x80137658[9]` |
| STAGE09.BIN | 15 | `0x3b44` | `801d8000–801dbb44` | `0x18` | `0x801d8018` | `0x80137658[10]` |
| STAGE0A.BIN | 16 | `0xa1d0` | `801d8000–801e21d0` | `0x78` | `0x801d8078` | `0x80137658[11]` |
| STAGE0B.BIN | 17 | `0x10884` | `801d8000–801e8884` | `0xd8` | `0x801d80d8` | `0x80137658[12]` |
| STAGE0C.BIN | 18 | `0x130dc` | `801d8000–801eb0dc` | `0x1ac` | `0x801d81ac` | `0x80137658[13]` |
| STAGE0D.BIN | 19 | `0x2123c` | `801d8000–801f923c` | `0x48` | `0x801d8048` | `0x80137658[14]` |

Repeated entry addresses are expected: `DEMO.BIN`/`STAGE05.BIN` both use
offset `0xa8`, and the shared region is reused rather than reserved for all
modules at once.

## Resident and overlay boundaries

The main PS-X EXE payload ends at `0x801d3000`. The overlay base is therefore
outside the file-backed main-code interval but inside the RAM address space.
The lower portion of the overlay region is used for the ID, tables, and entry
code. The remainder of each file contains additional code, callback tables,
constants, and stage data.

The common stage entry body begins with the standard R3000A prologue
`27bdffe0` and accesses resident state such as `0x801b12ac`, `0x801b1eec`,
`0x8015b174`, and `0x801d184c`. It also uses loaded-image tables at absolute
addresses in the `0x801e....` range. These addresses are valid only while the
corresponding module occupies the shared region.

`0x8015029c` is a resident pool-E handler table. Several of its entries point
above the main EXE end, including `0x801d8378`, `0x801dfe58`, `0x801e0058`,
and many other `0x801e....` addresses. This is evidence that resident object
dispatch can call overlay code, but it is not evidence that all such targets
remain valid across a stage transition.

## CD resource map

The resource-index table at `0x8013761c` contains 15 values, `8` through
`22`. Those values select the CD records at `0x80136f7c + index * 0x0c`.
The adjacent entry-point table at `0x80137658` supplies the callback for the
same zero-based overlay index. This is the complete verified mapping:

```text
overlay index:    0  1  2  3  4  5  6  7  8  9 10 11 12 13 14
resource index:   8  9 10 11 12 13 14 15 16 17 18 19 20 21 22
file ID:          5  6  7  8  9 10 11 12 13 14 15 16 17 18 19
```

The CD LBAs are contiguous after sector rounding. For example, DEMO starts
at `0x1ecaa`, occupies nine sectors, and STAGE00 starts at `0x1ecb3`.
The record byte sizes, rather than rounded sector lengths, are the authoritative
overlay sizes.

## Recommended Ghidra imports

Import each file as a raw binary with:

| setting | value |
|---|---|
| processor | MIPS 32-bit, little-endian, R3000-compatible instruction set |
| Ghidra language | `MIPS:LE:32:default` (or the installed equivalent) |
| image/base address | `0x801d8000` |
| file/header offset | `0` |
| relocation | disabled/not applicable for the verified static image |
| decompression | none |

The first four bytes should be defined as a little-endian module ID. Do not
skip them when importing. Define the entry function at the per-file offset in
the table above, and initially define the prefix before that offset as data.
The rest of the image should be split into code/data only after control-flow
analysis; a stack-frame signature is useful evidence but is not a complete
function-boundary proof.

No overlay should be imported at a separate per-file base. The evidence shows
one shared runtime base, with the callback table selecting the correct entry
for the currently loaded file.
