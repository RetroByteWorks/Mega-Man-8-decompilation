# Manual batch 002 mismatch investigation

All 25 sources compiled independently. Ten are now canonical and raw exact.
The three `F0367` members were raw exact from the start; canonical comparison
now also agrees after normalizing the target's `beqz reg,address` spelling with
GCC's `beq reg,zero,label` spelling and treating local/absolute branch labels
as the same canonical branch target. The raw lane remains byte strict and was
not changed.

The remaining mismatches are grouped by reusable cause:

- `F0240`: modern GCC strength-reduces the nibble calculation, while the
  target preserves the explicit subtract/mask/shift sequence.
- `F0484`: modern GCC emits two return paths and `addiu` constants; the target
  uses a shared store path with `bne` and `ori` delay-slot constants.
- `F0380`: modern GCC chooses the opposite comparison/register order and
  branch layout.
- `F0563`: the stores are correct, but target `ori` constant encodings differ
  from modern GCC's `li`/`addiu` choices.
- `F0657`/`F0658`: target uses `$at` for repeated absolute global addresses;
  modern GCC uses a value register. Raw relocation words remain nonmatching.
- `F0002`: C truth conditions are correct, but modern GCC emits separate
  return paths instead of the target's shared `bgez` path and delay-slot zero.

The raw report is retained alongside canonical status. No inline assembly or
register-variable workaround was introduced; the stubborn patterns are queued
for historical verification and future compiler-profile study.
