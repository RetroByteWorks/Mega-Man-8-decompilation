# Consolidated historical object audit 001

The independent audit covers 52 objects from two separate four-profile queues and 13 function identities. Exactly 2 functions pass all strict promotion gates; 11 remain nonmatching.

The two promoted identities are `main:MAIN:8012f5e4` and `overlay:STAGE03:801e04f0`, both exact under GCC 2.7.2 with independently checked boundaries, SHA-256 equality, and fully resolved relocations. They are present in the reconciled 415-row ledger.

Of the 11 remaining candidates, 1 has qualified boundaries in all four profiles but still contains a genuine instruction mismatch; 10 have a qualified best profile plus boundary metadata gaps in other historical profiles. There are zero SHA-256 failures, relocation failures, or unresolved relocations.

The per-function classification is in `function_audit.csv`; the original queue-specific audit CSVs and profile reports remain untouched in their separate result directories.
