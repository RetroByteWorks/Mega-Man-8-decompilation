# Independent audit: fresh untouched subsystem pilot 005

## Result

All 80 historical objects across the four authorized profiles were independently
audited against the raw manifest. No identity satisfied the strict promotion
policy. No source was promoted and the ledger remains at 567 unique verified
identities.

| audit class | count |
| --- | ---: |
| historical objects audited | 80 |
| strict raw matches | 0 |
| canonical-only matches | 0 |
| profile-nonmatching objects | 80 |
| identity/boundary failures | 66 |
| boundary-valid raw nonmatches | 14 |
| SHA failures | 0 |
| relocation failures | 0 |
| unresolved relocations | 0 |
| duplicate identities or object references | 0 |
| compile/object-tool failures | 0 |

All 20 functions reached historical object generation under every profile. The
absence of strict matches is therefore a reconstruction/code-generation result,
not a missing-profile or tooling failure.

## Mismatch classification

- F0038 (`STAGE0A:801da7b4`, `STAGE01:801db278`) reached the target boundary
  under the best profile but had three raw differences. The raw words are
  target `ori` constants (`0x3402xxxx`) versus candidate signed-immediate
  materialization (`0x2402xxxx`). This is constant materialization and operand
  semantics, not a relocation problem.
- F0132 (`STAGE0D:801dc94c`, `STAGE01:801e30f8`) had boundary/emitted-count
  failures and a large register/control-flow divergence. The child pointer,
  lifecycle byte, and global pool-counter update were not emitted in the
  target order. This is source expression order, register lifetime, and global
  representation evidence—not a compiler-profile failure.
- F0211 (`STAGE0B:801dba9c`, `STAGE03:801db4e0`) reached the boundary in the
  best profile but retained three raw differences. The branch polarity and
  local helper path layout differ; relocation resolution itself is complete.
- F0483 (`STAGE0D:801e608c`, `STAGE06:801de3e4`) reached the boundary but
  retained three `ori` versus `addiu` constant-materialization differences.
- F0214 and F0107 show prototype/argument ordering and register-allocation
  divergence. Their prologues assign the saved argument registers differently,
  and their signed fixed-point calculations do not preserve the target
  evaluation order. These are credible source contract/layout issues, not
  unsupported compiler flag opportunities.
- F0231 reached the boundary in the best profile and had only two raw
  differences, both `ori` versus `addiu` materialization of the state constant.
- F0345 and F0415 have emitted instruction-count differences and lifecycle
  branch/timer scheduling changes. Their state transitions were reconstructed
  semantically but not in the target control-flow shape.
- F0215 has boundary and raw mismatches caused by signed/unsigned fixed-point
  arithmetic, child-link stores, and helper argument preparation. The field
  layout is not sufficiently established for a correction without new static
  evidence.

The recurring mechanism is that structural-family selection predicts useful
source shape but does not establish exact operand types, prototype order,
branch polarity, or compiler materialization. All 20 identities remain
preserved as attempted nonmatches; no speculative retry or source variant was
created.

## Continuation

The next session should begin with static diagnosis of F0038/F0483/F0231
constant operand semantics and F0211 branch layout, while treating F0214/F0107
prototype order and F0215 fixed-point field semantics as research questions.
Do not reopen a historical queue until a specific source correction is
supported by assembly evidence and remains below the three-attempt limit.
