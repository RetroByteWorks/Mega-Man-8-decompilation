# EASY campaign batch 007 independent audit

The parent batch produced 200 profile objects. One source,
`overlay:STAGE03:801e8464`, failed in all profiles because the generated
header declared an incompatible empty `int` prototype for a `char *` function.
The other objects were audited independently before reconciliation.

Eight parent functions passed exact module/address identity, ELF boundary,
independent SHA-256, resolved-relocation, and raw-byte checks, all under GCC
2.7.2:

`overlay:STAGE0D:801e0680`, `overlay:STAGE0D:801e0a28`,
`overlay:STAGE0D:801e0df8`, `overlay:STAGE0D:801e112c`,
`overlay:STAGE0D:801e1994`, `overlay:STAGE0D:801ebdd8`,
`overlay:STAGE0D:801f202c`, and `overlay:STAGE0D:801f21f8`.

The corrected one-source queue removed only that incompatible prototype. It
compiled and assembled all four profile objects, had zero SHA-256 failures,
zero unresolved relocations, and matched zero objects. The correction remains
deferred. The parent best-profile rate was 8/50 (16%); comparison profiles
were 0/50.
