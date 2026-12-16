# subsystem_simple_object_004 independent audit

The completed return contains 50 overlay functions across four historical
profiles, or 200 compiled objects. The independent audit uses the external
target bytes, module/address identity, exact target assembly boundary, ELF
`FUNC` symbol size, candidate bytes, and explicit relocation resolution.

- Objects audited: 200/200.
- Strict raw-exact objects and unique functions: 49.
- Canonical matches: 0.
- Identity/boundary failures: 0.
- SHA-256 failures: 0.
- Relocation failures: 0; unresolved relocations accepted: 0.
- Duplicate object references: 0; missing queue identities: 0.

The audit initially exposed two checker defects rather than source-result
defects. Selector/table objects have a 60-byte `FUNC` symbol inside a 64-byte
`.text` section with four bytes of alignment padding, so the audit now checks
the symbol boundary and permits section padding outside the function. Their
resolved relocations are `R_MIPS_HI16`/`R_MIPS_LO16`, not `R_MIPS_26`; both are
now resolved and compared explicitly. These corrections preserve strict raw
comparison and do not accept unresolved or masked fields.

The 49 verified functions are the ten cleanup-wrapper/selector-table family
members that produced exact GCC 2.7.2 bytes. The one remaining nonmatch is
`overlay:STAGE0D:801f64d4`. Its frame, register allocation, calling convention,
delay slots, and boundary are exact, but its source calls `FUN_80105864` while
the target calls `FUN_80104c34`; the single resolved `R_MIPS_26` word therefore
differs. It is documented as a narrow helper-target correction and does not
block the next family batch.

The raw match import advances the deduplicated global ledger from 82 to exactly
131 unique verified functions. Profile artifacts are not counted separately.
