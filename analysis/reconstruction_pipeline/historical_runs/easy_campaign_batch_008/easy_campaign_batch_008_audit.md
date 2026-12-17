# EASY campaign batch 008 independent audit

All 200 historical profile objects compiled and assembled. Independent
auditing found two strict raw matches, both under GCC 2.7.2:

- `overlay:STAGE07:801dc874`
- `overlay:STAGE0D:801f282c`

Both have exact module/address identity, equal ELF boundaries, independent
SHA-256 equality, and four fully resolved relocations with zero unresolved
relocations. No duplicate object references or queue keys were found. The
best profile rate was 2/50 (4%); the comparison profiles were 0/50. The
remaining rows are deferred, including relocation-limited comparisons.
