# Unresolved resident-symbol audit 001

The three unresolved names have independent resident mappings:

| Symbol | Resident identity | Size | Classification | Evidence |
| --- | --- | ---: | --- | --- |
| `ChangeTh` | `MAIN:0x800d66d4` | 12 | BIOS wrapper | resident export/function table and executable target |
| `CdControlB` | `MAIN:0x800cf14c` | 280 | Psy-Q/Sony system library | resident export/function table, SDK classification, executable target |
| `SsSeqPause` | `MAIN:0x800c6320` | 40 | Psy-Q/Sony system library | resident export/function table, SDK classification, executable target |

The explicit map was tested against all 20 unresolved-symbol observations: 8
`ChangeTh`, 4 `CdControlB`, and 8 `SsSeqPause`. It resolves all 20 relocation
records, but produces zero strict raw-exact observations and zero exact
functions. The map therefore removes symbol ambiguity for future builds but
does not promote any current result.

The map and comparison rows are in `unresolved_symbol_audit_001/`. Resident
target SHA-256 values are recorded as metadata only; original executable bytes
remain external and read-only.
