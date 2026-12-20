# Fresh untouched subsystem pilot 002 audit and selection

## Independent audit

The completed queue contained 80 historical objects: 20 identities across four authorized profiles. The independent audit validated all objects and found:

- 2 strict raw matches, both under gcc-2.7.2-psx-o2-g0.
- 0 canonical-only matches.
- 0 SHA-256 failures.
- 55 identity/boundary failures; the remaining nonmatching objects had valid boundaries but raw differences.
- 0 relocation failures and 0 unresolved relocations.
- 0 duplicate object references or duplicate module/address identities.
- 0 source compilation failures and 0 object-tool failures.

The two promoted identities are overlay:STAGE03:801dc174 and overlay:STAGE08:801d8558. Each target and generated function is 21 instructions / 84 bytes. Each has four relocations, all four explicitly resolved; the unresolved count is zero, the independent raw mismatch count is zero, and the resolved candidate SHA-256 equals the target SHA-256. The pre-resolution candidate SHA differs only because the four relocation words are not yet target-resolved.

Their shared reconstruction characteristic is a short lifecycle branch on +0x01: a zero state calls a module-local no-argument helper, a nonzero state calls a module-local object helper, and both paths converge on the verified FUN_80104A68(object) contract. The source preserves that control-flow shape and the explicit object argument.

## Nonmatching classification

The 18 nonmatching identities remain one historical attempt each; no retry or source variant was generated. The table records target/candidate byte boundaries, the number of profiles with valid identity boundaries, independent raw mismatch counts, and the primary evidence-supported mechanism.

overlay:STAGE01:801df6f0|116|116,120|3/4|23,24,25|-|constant materialization and evaluation order; one profile also changes emitted count
overlay:STAGE01:801e0824|148|124,128|0/4|36|-|boundary/emitted instruction count driven by global-load ordering and register lifetime
overlay:STAGE03:801e33bc|108|104,108|1/4|5,7,9|-|source control-flow and call scheduling around the advance/transition branches
overlay:STAGE03:801e3428|104|100,96|0/4|15,16|-|countdown expression and branch/delay-slot scheduling
overlay:STAGE03:801e8fb8|108|104,108|1/4|2,5|-|source control-flow and register lifetime across two independent byte conditions
overlay:STAGE04:801dfab8|108|108|4/4|11,3,5|-|fixed-point halfword width/evaluation order plus compiler scheduling
overlay:STAGE06:801e1af8|108|104,108|1/4|10,18,8|-|constant/table-pointer materialization and store ordering
overlay:STAGE07:801dd448|124|120,124|1/4|14,15,4|-|geometry-helper argument preparation and register allocation; prototype width remains unproven
overlay:STAGE08:801db0fc|100|100|4/4|7,9|-|second-argument byte-width/prototype and selector branch/call preparation
overlay:STAGE08:801de6d8|112|104,96|0/4|21,22|-|source control-flow reconstruction and branch scheduling
overlay:STAGE0A:801dc3f0|108|112,116|0/4|24,25|-|constant/table-pointer materialization and state-value lifetime
overlay:STAGE0C:801ddeb8|100|100|4/4|7,9|-|second-argument byte-width/prototype and selector branch/call preparation
overlay:STAGE0C:801e3a80|108|104,112|0/4|11,13,24|-|related-record structure access widths and register lifetime
overlay:STAGE0D:801d9830|116|116,120|3/4|23,24,25|-|constant materialization/evaluation order; one profile also changes emitted count
overlay:STAGE0D:801da964|148|124,128|0/4|36|-|boundary/emitted instruction count driven by global-load ordering and register lifetime
overlay:STAGE0D:801deb68|104|100,96|0/4|15,16|-|countdown expression and branch/delay-slot scheduling
overlay:STAGE0D:801ed2f8|112|104,96|0/4|21,22|-|source control-flow reconstruction and branch scheduling
overlay:STAGE0D:801f3400|124|120,124|1/4|14,15,4|-|geometry-helper argument preparation and register allocation; prototype width remains unproven

The recurring pattern is not a compiler-profile failure: every profile compiled all 20 sources, and GCC 2.7.2 was the only profile with strict matches. The failed identities mostly require new source evidence about expression order, field widths, input-byte prototypes, related-record layout, or helper return contracts. They are excluded from the next pilot.

## Refined untouched ranking

The refined ranking starts from the existing top-100 inventory, removes all 20 pilot-001 identities, then adds evidence weight for the newly verified F0217 lifecycle/visibility pattern, direct confirmed helper calls, exact-family evidence, object-management classification, and simple control flow. It contains 80 remaining ranked opportunities.

The next 20 are selected from the top of that refined residual ranking and are all genuinely untouched after the pilot-001 audit. They are documented in the new manifest and use assembly-guided C89 sources from the beginning.

## Verification state

The verified ledger now contains 552 unique identities. The next queue contains 20 unique identities with no ledger overlap. Historical status remains pending until the external queue is independently audited.

