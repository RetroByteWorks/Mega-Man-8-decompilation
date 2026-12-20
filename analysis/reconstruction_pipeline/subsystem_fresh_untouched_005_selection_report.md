# Fresh untouched subsystem pilot 005 selection

Pilot-004 promoted five strict identities and completed the F0120 and F0139
families. Its remaining 15 identities are preserved as nonmatches at the
three-attempt limit and are not recycled.

Pilot-005 contains 20 genuinely untouched identities selected from ten paired
structural families. Each has an available overlay assembly export, no ledger
identity, no previous attempt or manifest, no unresolved indirect call, and an
explicit allocator, lifecycle, fixed-point, child-link, or state-transition
mechanism:

- F0038: `STAGE0A:801da7b4`, `STAGE01:801db278` — child allocation and position/flag copies.
- F0132: `STAGE0D:801dc94c`, `STAGE01:801e30f8` — child allocation, lifecycle state, and pool counter.
- F0211: `STAGE0B:801dba9c`, `STAGE03:801db4e0` — state dispatch and visibility/animation selection.
- F0483: `STAGE0D:801e608c`, `STAGE06:801de3e4` — fixed-point effect selection on `+0x51`.
- F0214: `STAGE03:801db61c`, `STAGE0B:801dbbd8` — four-argument allocation and signed offsets.
- F0107: `STAGE01:801e1350`, `STAGE0D:801db490` — allocator and explicit fixed-point argument preparation.
- F0231: `STAGE03:801dd564`, `STAGE0B:801dcbac` — lifecycle transition and related-record propagation.
- F0345: `STAGE0B:801e6e0c`, `STAGE03:801e737c` — countdown/spawn branch with animation completion.
- F0415: `STAGE04:801e42a8`, `STAGE0D:801e2f04` — state/timer lifecycle branch.
- F0215: `STAGE03:801db6d0`, `STAGE0B:801dbc8c` — mirrored child offsets and child linkage.

The sources are assembly-guided C89 reconstructions under
`reconstruction/manual_candidates/subsystem_fresh_untouched_005/`. The queue
is isolated and remains pending historical execution.
