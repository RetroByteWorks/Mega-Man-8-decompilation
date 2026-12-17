# Verified-family expansion 001

The baseline contains 413 unique historically verified `(module,address)` identities.
The family database contains 658 generated families and 1526 member rows. Six previously unattempted candidates pass the current high-confidence gate; the queue is intentionally not padded to 100.

## Reusable anchor patterns

- F0058: byte state at offsets 1/2, verified `FUN_8010488c` initialization, and stage-local completion callback/reset behavior.
- F0523: `FUN_801049c0`, signed halfword at offset 0x2e, and verified `FUN_80105864`; the STAGE03 extension adds an explicit byte guard at 0x32 before `FUN_801072a0`.
- `DAT_801b29a6` is declared as an unsigned byte only because the target uses `lbu`; no wider global declaration was found in the readable candidate tree.

## Selection and exclusions

The three F0058 siblings, MAIN:8012f5e4, STAGE05:801da538, and STAGE03:801e04f0 are listed in `verified_family_candidates.csv`. STAGE03:801dd1f8 was excluded: its near-structural relationship includes a longer table-dispatch/call chain and is not strong enough for this bounded queue.

The seven pilot-004 sources remain in their existing separate manifest and historical queue. No verified ledger row is modified by this report.

The new six-source historical queue is `analysis/reconstruction_pipeline/historical_verification_queue_verified_family_expansion_001.csv`. It is intentionally separate from pilot-004 and is ready for the external historical runner only after modern and compatibility reports are complete.
