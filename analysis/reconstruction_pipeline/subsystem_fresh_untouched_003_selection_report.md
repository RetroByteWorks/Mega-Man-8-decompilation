# Fresh untouched subsystem pilot 003 selection

## Batch comparison

Untouched batches 001 and 002 each independently verified 2 of 20 identities: 4 strict matches out of 40 identities, a 10% identity success rate. All four matches used GCC 2.7.2 and the same F0217 structural pattern:

- a short prologue with a lifecycle-byte branch;
- a zero-state path calling a module-local helper with no object argument;
- a nonzero-state path calling a module-local helper with the object argument;
- convergence on the verified FUN_80104A68(object) helper;
- a simple 21-instruction / 84-byte target boundary;
- four relocations that resolve completely.

The other 36 identities, despite direct animation helper contracts, did not match. They frequently required exact expression order, byte-width semantics, related-record layout, compiler-sensitive scheduling, or unresolved helper details. Therefore generic animation-helper calls are not treated as a sufficient high-confidence feature.

The ranking now gives highest weight to object-management functions with multiple confirmed shared helpers, especially related-record operations that combine animation, visibility, and movement contracts. It then prefers short lifecycle branches and simple object operations before generic animation-only families.

## Next pilot

The 20 selected identities are all outside both previous manifests and the verified ledger:

1. STAGE09:0x801db6f0 — related-record copy plus animation, visibility, and movement helpers
2. STAGE0D:0x801f47b0 — repeated related-record object operation
3. STAGE08:0x801e011c — related-record lifecycle, copy, and shared helpers
4. STAGE0D:0x801eed3c — repeated related-record lifecycle
5. STAGE03:0x801dd434 — simple signed bounds and movement helper
6. STAGE0B:0x801dca7c — repeated signed bounds and movement helper
7. STAGE04:0x801e4044 — lifecycle branch and animation advance
8. STAGE0D:0x801e2ca0 — repeated lifecycle branch
9. STAGE07:0x801dd89c — lifecycle branch and animation advance
10. STAGE07:0x801ddb40 — repeated lifecycle branch
11. STAGE0D:0x801f3854 — repeated lifecycle branch
12. STAGE0D:0x801f3af8 — repeated lifecycle branch
13. STAGE03:0x801e57e0 — advance/selector transition
14. STAGE0B:0x801e5270 — repeated advance/selector transition
15. STAGE01:0x801e0b50 — related-record selector and animation advance
16. STAGE0D:0x801dac90 — repeated related-record selector
17. STAGE0D:0x801deafc — advance, latch reset, and completion helper
18. STAGE01:0x801dd9fc — selector/advance state machine
19. STAGE05:0x801e1f28 — countdown, selector, effect, and local helper
20. STAGE01:0x801e0bd4 — related-record selector and conditional advance

The full residual ranking is in fresh_untouched_opportunity_inventory_003.csv. Failed identities from batches 001 and 002 are excluded; no retry is being generated without new evidence.

## Verification state

The verified ledger contains 554 unique identities. The new queue contains 20 unique identities with no ledger overlap. Sources are assembly-guided C89 and remain pending historical verification.

