# EASY campaign batch 005 independent audit

All 80 profile objects compiled and assembled. Independent auditing found five
strict raw matches, all under GCC 2.7.2. Every match has exact module/address
identity, matching ELF boundaries, independent SHA-256 validation, and fully
resolved relocations. No duplicate object references or queue keys were found.

Matches:

- `overlay:STAGE07:801d9c50` (family F0508)
- `overlay:STAGE07:801d9d48` (family F0510)
- `overlay:STAGE0C:801dcb88` (family F0508)
- `overlay:STAGE0C:801dcc80` (family F0510)
- `overlay:STAGE0D:801f4ff4`

The best profile rate was 5/20 (25%); the other three profiles were 0/20.
The two repeated F0508/F0510 siblings reinforce the existing simple-family
selection pattern, but no source is promoted without the strict audit.
