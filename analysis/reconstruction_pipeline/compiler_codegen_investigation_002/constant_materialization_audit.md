# Constant-materialization audit

The 445 GCC 2.7.2 identities were rechecked against existing object and raw reports before any source change.

- `artifact-unavailable`: 10
- `genuine-encoding-difference`: 315
- `unresolved-relocation-tooling`: 120

`li` is a pseudo-spelling whose common signed-immediate expansion is `addiu`; a target `ori` has a different opcode and remains a genuine raw encoding difference unless the raw words independently agree. `lui`/`ori` pairs and `R_MIPS_HI16`/`R_MIPS_LO16` are classified from relocation reports, never from disassembly spelling alone.

