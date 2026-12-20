# Fresh untouched subsystem pilot 004 selection

Batch 003 independently verified 8/20 identities (40%), improving on the 2/20
rate of each previous untouched batch. This pilot uses only identities with no
prior attempt, no prior manifest, no ledger entry, available overlay assembly,
resolved direct calls, and either an untouched structural family or a direct
field/helper contract matching the newly verified families.

The exact F0217, F0656, F0412, F0551, and F0555 family members are exhausted or
verified; none is recycled. The 20 selected identities are:

1. `STAGE0D:801f6d28` — lifecycle initializer and signed-state branch.
2. `STAGE01:801e2318`, `STAGE0D:801dbb6c` — F0120 byte-state dispatch twins.
3. `STAGE04:801e3d84`, `STAGE0D:801e29e0` — F0408 related-record guard twins.
4. `STAGE07:801de298`, `STAGE0D:801f4250` — F0566 movement/animation/timer twins.
5. `STAGE06:801dd95c`, `STAGE0D:801e5604` — F0475 related-record timer twins.
6. `STAGE01:801e36fc`, `STAGE0A:801e0828` — F0139 local-dispatch twins.
7. `STAGE07:801dd4c4`, `STAGE0D:801f347c` — F0546 lifecycle twins.
8. `STAGE04:801e344c`, `STAGE0D:801e20a8` — F0403 fixed-point-copy twins.
9. `STAGE05:801e3ba0` — byte-flag animation/visibility branch.
10. `STAGE05:801e8a00` — lifecycle predicate and animation completion.
11. `STAGE05:801e4174` — explicit field/mask and animation completion contract.
12. `STAGE07:801dec50` — lifecycle initializer with explicit table access.
13. `STAGE02:801e63b8` — fixed-point directional update with explicit helper calls.

The sources are hand-authored C89 reconstructions under
`reconstruction/manual_candidates/subsystem_fresh_untouched_004/`. The modern
lane compiled all 20 sources without compile or object-tool failures; all 20
remain modern nonmatches and therefore none is promoted. C89 compatibility
passed for all 20. The historical queue is prepared but has not been executed.
