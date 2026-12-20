# subsystem_player_state_001 independent historical audit

## Audit result

The run contains 40 completed historical rows: ten queue identities across
GCC 2.95.2, 2.8.1, 2.8.0, and 2.7.2. Every profile produced ten compiled
objects; there were zero source compile failures, zero object-tool failures,
zero missing queue identities, and zero duplicate object references.

The independent raw audit used the external target metadata and bytes through
`reconstruction/build/psx_raw_manifest.local.json`. It independently checked
module/address identity, target assembly instruction boundaries, ELF function
symbol boundaries, object `.text` sizes, reported and recomputed SHA-256 values,
supported `R_MIPS_26`/`R_MIPS_HI16`/`R_MIPS_LO16` relocations, and raw words.
The results were:

| Check | Result |
| --- | ---: |
| Historical rows audited | 40/40 |
| Independently strict raw-exact objects | 1 |
| Independently strict raw-exact identities | 1 |
| Identity/boundary failures | 30 profile rows |
| SHA-256 metadata failures | 0 |
| Relocation-resolution failures | 0 |
| Unresolved relocations | 0 |
| Duplicate object references | 0 |
| Queue identities | 10 unique |
| Assembly-guided provenance rows | 10/10 |

The only strict match is `main:MAIN:8010e8f8` under
`gcc-2.7.2-psx-o2-g0`. Its target and resolved candidate SHA-256 values are
equal, its function boundary is exact, both relocations resolve, its resolved
raw words have zero mismatches, and the source is the assembly-guided source
listed in the queue. It was the only new row promoted to
`ledger/historical_verified_functions.csv`, bringing the ledger to 548 unique
module/address identities.

## Aggregate/profile reconciliation

Each profile report says `status=nonmatching` for all ten rows, while the
aggregate reports one `profile-raw-matching` identity. This is not a conflict:
the profile `status`/`matching_status` fields are canonical instruction-token
statuses. The GCC 2.7.2 `8010e8f8` row is canonical-nonmatching but
`raw_match_status=exact_with_resolved_relocations`. The independent raw audit,
not the canonical status, is authoritative for strict promotion. The other 39
profile rows are independently nonmatching with all relocations resolved.

## Remaining identities and correction feasibility

Raw mismatch counts below are from the preferred GCC 2.7.2 profile. Boundary
notes distinguish the preferred profile from the three control profiles;
control-profile boundary deltas are compiler-emission differences, not evidence
that the source identity should be renamed.

| Rank | Identity | Best-profile evidence | Classification | Feasibility |
| ---: | --- | --- | --- | --- |
| 1 | `8010f33c` | 1 raw word; 37/37 instructions; exact boundary | Constant materialization: target uses `ori` for return `1`, candidate uses the historical compiler's `addiu`/`li` form. No layout, ABI, or relocation issue. | High |
| 2 | `8010ca04` | 2 raw words; 49/49; exact boundary | Constant materialization for `0xe` and `1`; call sequence, fields, and relocations are otherwise aligned. | High |
| 3 | `80110c78` | 3 raw words; 44/44; exact boundary | Three small state constants (`3`, `1`, `6`) materialize as `addiu`/`li` instead of target `ori`. Target-table and field accesses are aligned. | High |
| 4 | `8010f3d0` | 2 raw words; 36/36; exact boundary | Constant materialization for return/argument constants, with a small register-allocation difference. Structure accesses and calls are aligned. | High-medium |
| 5 | `8010c930` | 18 raw words; preferred symbol is 4 bytes short | Likely prototype/return-width issue: target masks the `0x80107204` result to a byte before branching; candidate does not. Also includes register allocation and downstream control-flow drift. | Medium-high after prototype evidence |
| 6 | `80110bec` | 16 raw words; preferred symbol is 8 bytes long | Branch-shape/control-flow difference: target uses `bltz`/`bgtz` into a shared state write; candidate emits `bltz`/`blez` plus an unconditional jump. Register allocation differs; fields and ABI remain supported. | Medium |
| 7 | `80110f2c` | 13 raw words; exact boundary in all profiles | Register allocation/temporary lifetime around the four threshold clamps, plus constant materialization of `0x1ffff`/`-0x1ffff`. No boundary, field-width, ABI, or relocation blocker. | Medium-low |
| 8 | `801019d0` | 8 raw words at GCC 2.7.2; preferred symbol boundary exact | Input-normalization expression/load order and register/dataflow differences across the repeated mask sequence. GCC 2.8/2.95 controls also emit shorter boundaries. It already has two source-level attempts. | Low until a new compiler-stage or target fact |
| 9 | `8010c698` | 31 raw words; preferred symbol is 4 bytes short | Complex state handler with register scheduling drift and a likely return-width dependency on `8010f3d0`: target masks the state-helper return to a byte and the candidate does not. Multiple calls and state transitions amplify the mismatch. | Low until dependency evidence |

No remaining row is blocked by unresolved relocation or raw-comparison tooling.
The 30 boundary failures are distributed across the three control profiles and
the harder preferred-profile rows; they are reported as boundary/emission
evidence, not silently ignored. The preferred GCC 2.7.2 rows for the four
highest-ranked constant cases have exact ELF function boundaries.

## Reusable player-subsystem patterns

- The typed player record offsets used by `8010e8f8`, `8010f33c`, `8010f3d0`,
  `8010ca04`, and `80110c78` remain consistent across profiles; this supports
  reusing the current field model rather than changing structure layout.
- The verified motion-helper chain through `80104c34`/`80104c58` is stable and
  is not the source of the remaining strict mismatches in the near-exact
  helpers.
- Small integer state constants repeatedly need target-guided materialization
  treatment. This is a compiler/code-generation pattern, not evidence for
  changing field signedness.
- The target's explicit byte masks after state/query helper returns are a
  reusable prototype-width clue. Confirm the return types of `80107204` and
  `8010f3d0` before attempting either dependent source.
- Target-table access through `0x801b2980` and byte state writes at `+0x54`
  are independently supported; do not merge this dependency with the separate
  pool identity.

## Attempt policy and next action

`AGENTS.md` already enforces a maximum of three source-level attempts per
module/address. The audit ledger records two attempts for `801019d0` and one
for each other pilot identity. No third attempt was made, and no source
variant was generated. The nine identities remain deferred until a ranked,
evidence-backed correction is explicitly selected.

Reports used for this audit:

- `independent_sha_boundary_audit.csv/json`
- `historical_raw_audit.csv/json`
- `historical_verification_queue_subsystem_player_state_001_completed.csv`
- `ledger_reconciliation.json`
- `integration_status.json`
