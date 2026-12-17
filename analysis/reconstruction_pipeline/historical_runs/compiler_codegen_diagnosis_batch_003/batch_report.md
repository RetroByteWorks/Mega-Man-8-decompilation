# Compiler diagnosis batch 003 audit

The external run returned all eight expected objects: two identities across
GCC 2.7.2, 2.8.0, 2.8.1, and 2.95.2. Both identities were boundary-qualified
at exactly 68 bytes for the 17-instruction target. The `.text` section was 80
bytes, leaving 12 bytes of section padding; padding did not affect the ELF
`FUNC` boundary. Every object had five relocations, all independently
resolved, and all target/candidate recorded SHA-256 values were internally
consistent. No object, identity, or case-alias defect was found.

Neither function is a strict match. Under GCC 2.7.2, 2.8.0, and 2.8.1 the
independent raw differences are:

- target `beq v0,zero` versus candidate `bne v0,zero`;
- target `addiu v0,v0,0x130` versus candidate `addiu v0,v0,0x10`; and
- target `addiu v0,v0,0x10` versus candidate `addiu v0,v0,0x130`.

The `DAT_801d2928` `lui`/`lh` and local jump relocations resolve correctly
after the signed-halfword declaration correction, so relocation handling is
not the blocker. Branch-delay placement is reported compatible. Register
allocation is also compatible for these three profiles, while the historical
stack-frame comparison is unavailable rather than a proven mismatch.

GCC 2.95.2 retains the same branch/body-order differences and additionally
uses `v1` rather than `v0` for the halfword/constant path, producing the
profile-specific register-allocation differences. This confirms that batch
003 isolated only one component of the original mismatch. Batch 004 composes
the independently evidenced width correction with the independently validated
branch-polarity/body-order correction; it does not relax any raw, boundary,
SHA-256, or relocation gate.
