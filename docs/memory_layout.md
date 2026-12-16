# Memory layout

## PS-X EXE header

Source: `<local-game-root>/SLUS_004.53` (SHA-256 `9337dbab012afdaf27a91a5269b04ef5edb9c12fe65e61778deaa8d85efa47e8`). The file begins with the standard `PS-X EXE` signature.

| Header field | Value |
|---|---:|
| Header size | `0x800` bytes |
| Initial PC / entry point | `0x800c0b3c` |
| Initial GP | `0x00000000` |
| Load address | `0x800c0000` |
| Executable payload size | `0x00113000` (1126400 bytes) |
| Host file size | `0x113800` (1128448 bytes) |
| Payload file offset | `0x800` |
| File-backed load interval | `0x800c0000` inclusive through `0x801d2fff` inclusive; exclusive end `0x801d3000` |
| Memfill start / size | `0x801ffff0` / `0x00000000` |
| Initial SP base / offset | `0x00000000` / `0x00000000` |

The header entry point exactly matches exported `start` at `0x800c0b3c`. Exported `main` is at `0x800f7c6c` and is called by the startup stub at `0x800c0bdc`.

## Export-observed blocks

These are function-entry ranges observed in `functions.csv`; they are not a replacement for exact Ghidra memory-block start/end metadata.

| Block | Functions | Entry range | Maximum entry + size | Size-field sum | Interpretation |
|---|---:|---|---|---:|---|
| `CODE` | 1298 | `0x800c0b34`–`0x8013684c` | `0x801368c4` | 190025 | File-backed executable code and linked system/game code |
| `GTEMAC` | 153 | `0x20000000`–`0x20000260` | `0x20000261` | 153 | Synthetic Ghidra GTE macro/intrinsic namespace; not file bytes |
| `RAM` | 8 | `0x801d8ea0`–`0x801db88c` | `0x801db88d` | 8 | Non-file RAM/data analysis artifacts |

The file-backed payload ends at `0x801d3000`. All eight RAM entries (`801d8ea0`, `801d95d8`, `801d9660`, `801d96c8`, `801d9724`, `801d9770`, `801da368`, `801db88c`) are beyond that interval and have size 1, bad-instruction C stubs, and empty ASM files.

## Broad address map

- `0x800c0b34`–approximately `0x800c0be7`: startup/linker stubs; entry point is `0x800c0b3c`.
- `0x800c0bf8`–`0x800d8040`: contiguous Sony Psy-Q SPU, sound-sequence, CD, graphics, controller, interrupt, geometry, MDEC, and related library code, with some generic internal labels retained as unidentified.
- `0x800d650c`–`0x800d67e4`: BIOS syscall trampoline cluster; the two entries at `0x800d6744` and `0x800d6754` use the syscall instruction directly.
- `0x800f7c6c`–`0x801368c4` by exported function extents: game-region code, with `main` followed by generic `FUN_` functions; `SsGetMute` at `0x801348c0` is a named Psy-Q function embedded near the end of this region.
- `0x801d8ea0` and above: exported RAM artifacts, not part of the EXE payload interval.

The PS-X EXE header provides the authoritative load address and payload size. The export inventory does not include exact raw block sizes, so no stronger block-boundary claim is made here.
