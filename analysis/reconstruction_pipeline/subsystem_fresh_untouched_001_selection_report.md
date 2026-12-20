# Fresh untouched subsystem pilot 001

## Inventory and selection

The refreshed MAIN plus all 15 overlay inventory contains 4,360 eligible function identities and 1,004 excluded artifacts. The untouched filter removed verified identities, any prior attempt or manifest history, pending queues, explicit blockers, ambiguous subsystems, and functions containing unresolved indirect calls. It left 2,391 statically scorable untouched identities for the ranked view; the broader master classification reports 2,653 untouched identities before the explicit indirect-call exclusion.

The ranking is evidence-weighted: direct calls to recovered animation/movement/object helpers, high-confidence subsystem classification, exact or structural family evidence, short control flow, and low call/branch counts. It does not treat a family resemblance as a match or add any ledger identity.

The complete top-100 ranking is in `fresh_untouched_opportunity_inventory_001.csv`. The selected pilot is deliberately bounded to 20 identities and uses assembly-derived field widths, signedness, helper prototypes, delay-slot ordering, and branch structure from the start.

## Selected pilot

1. `STAGE03:0x801e3428` — animation selector; +0x50 countdown
2. `STAGE0D:0x801deb68` — animation selector; +0x50 countdown
3. `STAGE08:0x801db0fc` — state-to-animation selector
4. `STAGE0C:0x801ddeb8` — state-to-animation selector
5. `STAGE08:0x801de6d8` — timer selection from +0x4c/+0x25
6. `STAGE0D:0x801ed2f8` — timer selection from +0x4c/+0x25
7. `STAGE01:0x801df6f0` — signed state branch and animation mode
8. `STAGE0D:0x801d9830` — signed state branch and animation mode
9. `STAGE03:0x801e8fb8` — animation advance and byte flags
10. `STAGE04:0x801dfab8` — countdown and fixed-point halfword
11. `STAGE06:0x801e1af8` — object initialization and animation selector
12. `STAGE0A:0x801dc3f0` — object initialization and animation selector
13. `STAGE0C:0x801e3a80` — resolved related-record copy and movement helper
14. `STAGE01:0x801e0824` — threshold/velocity initialization
15. `STAGE0D:0x801da964` — threshold/velocity initialization
16. `STAGE03:0x801dc174` — lifecycle and visibility helper
17. `STAGE08:0x801d8558` — lifecycle and visibility helper
18. `STAGE07:0x801dd448` — movement geometry and animation
19. `STAGE0D:0x801f3400` — movement geometry and animation
20. `STAGE03:0x801e33bc` — animation advance and state transition

All 20 are absent from the verified ledger, have zero previous attempts and manifests in the refreshed inventory, are not pending, and have direct resolved call targets. The repeated cross-overlay identities are separate module/address identities and are not deduplicated across modules.

## Preserved animation pilot 002 closeout

Animation prototype pilot 002 correction 001 remains an audited, non-promoted experiment. Its 80 objects compiled and reached raw comparison, with zero strict raw matches, zero canonical matches, zero SHA failures, zero unresolved relocations, and zero duplicate identities. Among 64 objects with an executed baseline, 17 improved raw mismatch counts, 47 were unchanged, and none regressed. The correction guards remain in the knowledge base; no animation prototype is promoted from that pilot.

## Validation boundary

Modern compilation, C89 compatibility, and regression checks are required for this pilot. The historical queue is prepared but must remain an external execution step. No historical result is inferred from modern output, and no ledger row is promoted before independent raw/SHA/boundary/relocation audit.

