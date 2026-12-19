# Compiler reconstruction investigation 003

Date: 2026-12-18

## Callback-table closeout and state-machine dispatch

The direct indexed callback-table campaign is closed. The validated pattern
requires an eight-bit selector, `sll index,2`, a four-byte function-pointer
table load, `jalr`, a `void (void)` callback signature, and no state work after
the indirect call. The campaign's formal limits are recorded in
`docs/indexed_callback_table_campaign_closeout.md`.

The seven remaining unique state-machine identities are deliberately excluded
from that pattern:

- `overlay:DEMO:801d9350`
- `overlay:STAGE00:801e0188`
- `overlay:STAGE09:801d9210`
- `overlay:STAGE02:801df954`
- `overlay:STAGE02:801dfd7c`
- `overlay:STAGE0D:801e8e08`
- `overlay:STAGE0D:801e9230`

The first three dispatch through a callback and then inspect an object byte,
branch on it, and call a state helper with the object pointer. The latter four
dispatch and then read signed halfwords from object fields before invoking
movement/helper code and storing a state byte. Their post-dispatch dataflow is
therefore part of the function identity; changing only the table declaration
would be structurally unsound. They remain separate ABI/field-layout
investigations, not callback-table candidates.

## Remaining opportunity scan

The original indexed diagnosis counts were 44 register-lifetime candidates,
22 prototype/argument/return candidates, and 10 pointer/indexing candidates.
After removing verified identities, active queues, and structurally excluded
dispatch rows, the current readable ranked inventory contains 17 register,
18 ABI, and 10 pointer/indexing rows. The full current scan selected 46 rows:

| Category | Eligible recurrence | Selected |
| --- | ---: | ---: |
| Pointer arithmetic/indexing | 10 | 10 |
| Prototype/argument/return ABI | 18 | 10 |
| Register lifetime/temporary reuse | 17 | 10 |
| Loop/branch/delay scheduling | 7 | 7 |
| Global/field width/signedness | 4 | 4 |
| Other evidence-backed codegen | 3 | 3 |
| Switch/jump-table dispatch | 2 | 2 |

The ranked inventory is diagnostic only. The two switch rows are residual
state-machine-shaped functions and are not in the next batch. Existing
validated transforms apply to none of the remaining 46 rows, so blind compiler
variant generation is not justified.

## Next bounded batch

Two highest-confidence source corrections were prepared in
`compiler_codegen_pattern_batch_001/`:

1. `STAGE0D:801f72b4`: retain one parent pointer loaded from `+0x50` across
   both halfword reads. This directly addresses the target's single-load
   register lifetime.
2. `STAGE05:801dec70`: pass the saved object pointer to `FUN_801dfbcc`, as
   shown by the target's `move a0,s0` call-delay-slot evidence.

Both sources compile under the modern harness and the C89 preflight passes;
both remain modern nonmatches pending the historical lane. No existing source
was overwritten.
