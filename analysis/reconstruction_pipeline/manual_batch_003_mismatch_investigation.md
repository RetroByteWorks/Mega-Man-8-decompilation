# Manual batch 003 mismatch investigation

Batch 003 contains 25 independently authored assembly-guided C sources. The
modern harness compiled all 25; 11 are canonical/raw exact and 14 remain
deferred. The exact set includes all three empty leaves, both F0536 members,
the byte-flag leaf, both motion updates, and the compact buffer reset.

The mismatch groups are retained for reusable subsystem knowledge:

- `8011ee14`: target keeps the constant `2` in `v0`, stores the argument,
  then uses the return delay slot for the record byte. Modern GCC schedules the
  stores first and reloads the return constant. Defer as return-value/delay-slot
  scheduling.
- `80111904`, `8011c4ec`, `801e19c4`, and `801dc310`: the C types are close,
  but modern GCC chooses value registers for absolute globals where the target
  uses `$at`, and/or reverses the compare operands. Preserve the explicit
  global types and defer register allocation/global-address lowering.
- `8010373c`: the indexed two-word clear is semantically correct. GCC forms
  the global address in `v0` before adding the scaled index; the target scales
  `a0` first and retains the index register through the stores. Defer as
  address-expression register allocation.
- `80106a6c`: the short-field arithmetic is correct, but load order, operand
  registers, and the constant return value differ. Defer as evaluation-order
  and delay-slot scheduling.
- `801f72b4`: the linked-record types are correct, but GCC reuses the pointer
  and loads both source fields before storing. The target's interleaved load,
  store, and second load requires historical scheduling. Defer.
- `80120c28`: the conditional stores match semantically; modern GCC emits an
  explicit `andi` for the byte condition and `li` instead of the target's
  `ori` constant. Defer as byte-promotion and constant-form lowering.
- `F0335`: both shared members have the same type/order issue: GCC combines
  the two global halfword updates and spills values through argument registers,
  while the target completes each load/subtract/store group independently.
  Defer the family until a shared historical profile pattern is established.
- `F0001`: all three wrappers tail-call the reset helper under modern GCC;
  the target has an explicit 24-byte frame, saved `ra`, call, restore, and
  return. Defer as ABI/tail-call policy; do not distort the wrapper semantics.

The one compile failure during the first pass was a missing local `u8` typedef
in `8010373c`; it was repaired and the complete batch was rerun. No exact
match was rewritten.

## Historical raw audit

The imported external run completed 25/25 for every profile in 23.737694
seconds. Across all 100 profile/function rows, 44 were exact canonical/raw
matches and 56 were genuine instruction mismatches after relocation-aware raw
comparison: 44 had relocations present and 12 did not. No row was classified
as a trailing-NOP-only or function-boundary-only difference. The full audit is
in `historical_runs/manual_batch_003/historical_raw_audit.csv` and its JSON
summary.
