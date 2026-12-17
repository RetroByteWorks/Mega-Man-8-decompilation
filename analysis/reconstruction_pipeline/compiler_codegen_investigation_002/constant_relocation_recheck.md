# Constant relocation recheck

Rechecked `120` existing artifacts with the current resolver and strict raw comparison.

- `nonmatching`: 120

Remaining unresolved relocation records: `0`.

Address-suffixed `DAT_`, `FUN_0x`, and `func_0x` names are eligible for explicit address resolution. The resident export/function table and SDK/BIO classifications independently map `ChangeTh` to `MAIN:0x800d66d4`, `CdControlB` to `MAIN:0x800cf14c`, and `SsSeqPause` to `MAIN:0x800c6320`; applying that bounded map resolves their records but does not make any function raw-exact. Other unsuffixed names remain unresolved without equivalent evidence. No source was changed.
