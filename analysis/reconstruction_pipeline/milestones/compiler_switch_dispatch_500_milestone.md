# 500 verified historical functions milestone

Date: 2026-12-17

The independent audit of `compiler_switch_dispatch_batch_002` covered **400 objects** (4 profiles × 100 candidates). It verified **100 new identities** by strict raw comparison and promoted them to the module/address ledger.

## Totals

- Previously verified identities in this batch: **0**.
- Rejected candidate matches: **0**.
- Nonmatching profile observations: **300**.
- Unique ledger total: **537** (previously **437**).
- Strict recognition success: **100/100 = 100.0%**.

All promoted objects passed module/address identity, exact ELF `FUNC` boundaries, independent SHA-256 comparison, original instruction bytes, fully resolved relocations, source provenance, and alias-safe ledger uniqueness. GCC 2.7.2 was the exclusive matching historical profile; GCC 2.8.0, 2.8.1, and 2.95.2 produced no strict matches.

## Reusable capability

The evidence-gated typed function-pointer array correction recognizes a scalar byte declaration that is actually an indexed four-byte `void (*)(void)` callback table. It requires target `jalr`/`lw`/`sll(index,2)` evidence, preserves module-qualified table addressing and index width, and excludes state-machine post-dispatch work. The complete batch produced no false-positive selected corrections. The nine state-machine rows and incomplete-evidence rows remained outside the correction mechanism.

Independent evidence: `/mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation/analysis/reconstruction_pipeline/historical_runs/compiler_switch_dispatch_batch_002/independent_sha_boundary_audit.json`, `/mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation/analysis/reconstruction_pipeline/historical_runs/compiler_switch_dispatch_batch_002/provenance_identity_audit.json`, and `/mnt/c/Users/Ricardo/Documents/Mega-Man-8-decompilation/analysis/reconstruction_pipeline/historical_runs/compiler_switch_dispatch_batch_002/ledger_reconciliation.json`.
