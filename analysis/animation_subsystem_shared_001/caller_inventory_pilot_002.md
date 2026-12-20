+# Animation caller inventory and pilot 002 selection

## Inventory scope

The static helper inventory remains 1,348 caller identities / 1,855 direct sites for MAIN:8010488C, 122 / 144 for MAIN:801048DC, and 1,137 / 1,239 for MAIN:801049C0. Status classification is not inferred from raw assembly alone. The following classification covers the 180 locally reconstructable caller identities represented by current manual C sources with direct calls to one of these helpers.

| Classification | Identities |
|---|---:|
| Already verified | 59 |
| Previously attempted | 120 |
| Queued but never executed | 1 |
| Deferred | 0 |
| Untouched | 0 |

The categories are mutually exclusive. Verified identities were removed first. Previously attempted means an independently recorded historical run or a nonzero recorded retry. Queued-but-never-executed means a queue entry exists but no completed historical result exists for that identity. The one such identity is overlay:STAGE01:801d9344. Deferred means an explicit deferred/blocker status in the available ledger; no direct animation caller in this local source inventory currently has that status. This source-backed classification is narrower than the complete static caller inventory and does not relabel unrepresented callers.

An older unexecuted queue is not treated as an attempt and does not exclude a candidate. Existing queue membership was therefore retained as evidence metadata, while the new pilot uses isolated corrected source paths and a new queue.

## Pilot 002

The 20 selected identities are below the three-attempt limit when historical result count and recorded retries are combined. They all contain explicit animation-record arguments and old-style helper declarations; true zero-argument calls were excluded.

- overlay:STAGE01:801e071c — 8010488c + 801049c0; observed executions 1/3 or fewer.
- overlay:STAGE02:801e333c — 801049c0; observed executions 1/3 or fewer.
- overlay:STAGE03:801e77f4 — 801049c0; observed executions 1/3 or fewer.
- overlay:STAGE0B:801e7284 — 801049c0; observed executions 1/3 or fewer.
- overlay:STAGE0D:801da85c — 8010488c + 801049c0; observed executions 1/3 or fewer.
- overlay:STAGE0D:801f49c0 — 801049c0; observed executions 1/3 or fewer.
- overlay:STAGE03:801e5f6c — 801049c0; observed executions 2/3 or fewer.
- overlay:STAGE0B:801e59fc — 801049c0; observed executions 2/3 or fewer.
- overlay:STAGE0D:801e76c4 — 8010488c; observed executions 1/3 or fewer.
- overlay:STAGE00:801daa14 — 8010488c; observed executions 1/3 or fewer.
- overlay:STAGE01:801dec84 — 8010488c; observed executions 1/3 or fewer.
- overlay:STAGE01:801dff80 — 8010488c; observed executions 1/3 or fewer.
- overlay:STAGE01:801e0320 — 8010488c; observed executions 1/3 or fewer.
- overlay:STAGE01:801e0988 — 8010488c; observed executions 1/3 or fewer.
- overlay:STAGE02:801de210 — 8010488c; observed executions 1/3 or fewer.
- overlay:STAGE03:801e78e8 — 8010488c; observed executions 1/3 or fewer.
- overlay:STAGE07:801dedd8 — 8010488c; observed executions 1/3 or fewer.
- overlay:STAGE08:801de7dc — 8010488c; observed executions 1/3 or fewer.
- overlay:STAGE0B:801e7378 — 8010488c; observed executions 1/3 or fewer.
- overlay:STAGE0D:801d8dc4 — 8010488c; observed executions 1/3 or fewer.

The pilot applies only these verified declarations:

- MAIN:8010488C: void FUN_8010488C(int record, int selector)
- MAIN:801048DC: void FUN_801048DC(int record, int selector, int count)
- MAIN:801049C0: void FUN_801049C0(int record)

It does not modify helper bodies, field widths, constants, branch structure, or structure layouts. Historical verification remains pending and must be independently audited before promotion.
