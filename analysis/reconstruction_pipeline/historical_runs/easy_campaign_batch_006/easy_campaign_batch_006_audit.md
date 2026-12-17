# EASY campaign batch 006 independent audit

The 50-source batch compiled and assembled all 200 profile objects. Independent
auditing found 11 strict raw matches, all under GCC 2.7.2, with exact
module/address identity, ELF boundaries, independent SHA-256 equality, and
fully resolved relocations. There were no duplicate object references or
missing queue keys and zero SHA-256 failures.

Matches:

`overlay:STAGE03:801e26f4`, `overlay:STAGE04:801e1a24`,
`overlay:STAGE04:801e1dcc`, `overlay:STAGE04:801e219c`,
`overlay:STAGE04:801e24d0`, `overlay:STAGE04:801e2d38`,
`overlay:STAGE07:801dc074`, `overlay:STAGE07:801dc240`,
`overlay:STAGE08:801dd1b8`, `overlay:STAGE0B:801e1a44`, and
`overlay:STAGE0D:801dde34`.

The best profile rate was 11/50 (22%); each comparison profile was 0/50.
The 39 remaining functions remain deferred, including relocation-limited
rows; none was treated as a match from canonical output alone.
