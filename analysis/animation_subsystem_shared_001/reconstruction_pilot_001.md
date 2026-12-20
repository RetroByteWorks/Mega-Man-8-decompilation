# Animation reconstruction pilot 001

## Scope and selection

This bounded pilot contains two previously unverified overlay identities. A corrected identity scan deduplicated all historical queue keys, the 548-row verified ledger, and attempt counts using the full `(module,address)` namespace. The larger apparent candidate set was rejected because those identities were already present in existing historical queues. Only these two identities remain eligible under the three-attempt rule.

The isolated source copies preserve the original control flow and fields and correct only the declaration of the proven shared helper:

- `MAIN:801049C0`: `void FUN_801049C0(int record)`; the helper mutates the supplied animation record and has no useful C return value.

No constant formatting, unsigned-literal, compiler-flag, new field, or structure-layout hypothesis is introduced.

## Helper audit

| Helper | Current reconstruction status | Boundary / relocations | Audit conclusion |
|---|---|---|---|
| `MAIN:8010488C` | modern nonmatch; target 20 instructions, candidate 20; 18 raw mismatches | boundary valid; no unresolved relocations | strict match not promoted |
| `MAIN:801048DC` | modern nonmatch; target 33, candidate 32; 2 raw mismatches | boundary valid; no unresolved relocations | strict match not promoted |
| `MAIN:801049C0` | modern nonmatch; target 32, candidate 35; 29 raw mismatches | boundary invalid with size drift; no unresolved relocations | strict match not promoted; completion/timer behavior remains a helper-level blocker |

No helper is independently verified as a strict raw match by this audit. The existing verified ledger remains at 548 unique identities; no ledger row is promoted by preparing this queue.

## Caller and attempt reconciliation

The static caller inventory is identity-deduplicated separately from direct call sites:

- `8010488C`: 1,348 caller identities and 1,855 direct sites across MAIN and all 15 overlays.
- `801048DC`: 122 caller identities and 144 direct sites across MAIN and all overlays except STAGE09.
- `801049C0`: 1,137 caller identities and 1,239 direct sites across MAIN and all 15 overlays.

The two selected identities are absent from all existing historical queues and the verified ledger, and each has zero recorded retries. Duplicate call sites or compiler profiles never create additional identities.

## Selected candidates

- `overlay:STAGE03:801e732c` — direct `FUN_801049C0(param_1)` in a confirmed animation-completion path, with the only correction being the helper's old-style prototype.
- `overlay:STAGE0B:801e6dbc` — same completion-path pattern with a distinct overlay identity; retained as a cross-overlay reuse test.

These are high-confidence because both pass the record pointer already used by the helper, and the contract correction changes no source-level semantics beyond the verified return type and argument list.

## Validation and historical handoff

The pilot manifest is `analysis/reconstruction_pipeline/subsystem_animation_pilot_001_correction_001_manifest.csv`. The isolated queue is `analysis/reconstruction_pipeline/historical_verification_queue_subsystem_animation_pilot_001_correction_001.csv`. Modern and C89 reports are separate; historical execution remains external and must not be treated as verified until independently audited.
