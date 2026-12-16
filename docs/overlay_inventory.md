# OVL overlay inventory

Source directory: `<local-game-root>/OVL`.

The directory contains **15 `.BIN` files**: 14 stage files (`STAGE00.BIN`–`STAGE0D.BIN`) plus `DEMO.BIN`. The request referred to 14 BINs; the extra DEMO file is included rather than silently omitted.

The files do not begin with a `PS-X EXE` header. Each begins with a little-endian module/stage ID (`5` for DEMO and `6`–`19` for STAGE00–STAGE0D), followed by module-specific words that are predominantly absolute pointers into the `0x801d....` RAM overlay area. MIPS R3000A stack-frame prologues occur at the offsets shown below. This is a preliminary identification as custom raw MIPS overlay/module data, not a complete format specification.

| File | Size (bytes) | SHA-256 | LE ID | Initial pointer-like words | First non-pointer offset | First `addiu sp` signature |
|---|---:|---|---:|---:|---:|---:|
| `DEMO.BIN` | 16840 | `7934d01be66f23cf872d2d4ef92de59c325324d5a7c962835f6acffc70bb9348` | 5 | 11 | `0x30` | `0xa8` |
| `STAGE00.BIN` | 43440 | `cf8f3701e8a4ade593266dd5cd2ef9fdf47b1d247047d5a5ae1cf28a5b984fae` | 6 | 15 | `0x40` | `0x1b4` |
| `STAGE01.BIN` | 61724 | `85cad91a8e577e1f165b5123b36f76ddf9f1562c1f5f437566405bbfb6ec771e` | 7 | 10 | `0x2c` | `0x2c` |
| `STAGE02.BIN` | 69064 | `e37e609b992f788f48e0d23df732e06d8ce9dd6aa0b7bf7030b897e9420abc0e` | 8 | 20 | `0x54` | `0x54` |
| `STAGE03.BIN` | 74032 | `2f5049882dcfc6eae85019a3c31b2ba37d8204d450c5acd0bbea5ba3fd493e0a` | 9 | 42 | `0xac` | `0xac` |
| `STAGE04.BIN` | 62844 | `f26ec4a5c31405688e3c345ad95bd2bd37269541aa379b4f2962e1359b1ef130` | 10 | 0 | `0x4` | `0x4` |
| `STAGE05.BIN` | 77328 | `68e1d308b387300dffb19cc5b1c4d44ab3eed0fc077842301f9f3e1c2fb3322a` | 11 | 41 | `0xa8` | `0xa8` |
| `STAGE06.BIN` | 56524 | `52c6377decc1f09368e023e1b248033dfe07b03be26c230acd4806e9d34a6513` | 12 | 73 | `0x128` | `0x128` |
| `STAGE07.BIN` | 36016 | `5f3acf69af0dd4a346f7b660675a0dd90814d2c15bc11f6590e050acfd82e6f1` | 13 | 22 | `0x5c` | `0x5c` |
| `STAGE08.BIN` | 37780 | `67e6da58c2688066d711a1d184aea15b70dc710784b8115f45f52097b0c51ab2` | 14 | 12 | `0x34` | `0x34` |
| `STAGE09.BIN` | 15172 | `e060aacd028b322184fe8dff5e7b468d574adfa982d8a4810a61f99a081d8483` | 15 | 5 | `0x18` | `0x18` |
| `STAGE0A.BIN` | 41424 | `3a74a3818dc52d04fdd50784f713e0c396fc8ee2473dd61cbd8246be5a51ac65` | 16 | 29 | `0x78` | `0x78` |
| `STAGE0B.BIN` | 67716 | `005a84d8d0bf3112e894b68c16b7638f4e93d16138f03bf84619fa61225e7bad` | 17 | 53 | `0xd8` | `0xd8` |
| `STAGE0C.BIN` | 78044 | `e726dc4f36a2acc39d554b6bc4894f6109fe6cbe811460c90b6b20505f87d675` | 18 | 106 | `0x1ac` | `0x1ac` |
| `STAGE0D.BIN` | 135740 | `05414fdde4cc8e5c0f0fb8764091f043cfce3ed850a438572dd457ffd343b4a1` | 19 | 17 | `0x48` | `0x48` |

### Interpretation notes

- The ID sequence is monotonic: `DEMO.BIN=5`, then `STAGE00.BIN=6` through `STAGE0D.BIN=19`.
- The pointer-like-word heuristic treats zero or little-endian values in `0x801d0000`–`0x80200000` as overlay metadata. It is intentionally conservative and may include null table entries or data that merely resembles an address.
- `STAGE04.BIN` and `STAGE09.BIN` begin with code immediately after the four-byte ID under this heuristic; other modules have longer metadata/pointer prefixes.
- No overlay has been modified, relocated, disassembled in place, or assigned speculative function names.
