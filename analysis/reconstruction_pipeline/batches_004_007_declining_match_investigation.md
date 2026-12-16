# Batches 004–007 declining-match investigation

Date: 2026-12-15

## Scope and preserved evidence

The external historical run for batches 004–007 is preserved under
`historical_runs/batches_004_007/`. It compiled 100/100 functions under each
of four profiles, had zero profile failures, and took 81.409669 seconds. This
is the measured four-profile verification baseline: 1.228355 functions/s.
The imported queue and reports were not overwritten.

The audit used the 400 profile/function rows and the raw manifest. It compared
the raw object words, function instruction counts, relocation fields, and
canonical instruction sequences. There were no trailing-NOP-only or
function-boundary-only cases:

| result | rows |
| --- | ---: |
| exact canonical and raw | 6 |
| raw exact, canonical representation mismatch | 18 |
| genuine mismatch, no relocation explanation | 151 |
| genuine mismatch after relocation masking | 225 |

The raw-exact/canonical-only rows cover five unique functions. Three of them
are modern raw exact (`STAGE05:801e77d0`, `STAGE06:801e18b0`, and
`STAGE0C:801e8520`); two are historical raw exact only. The submitted 400-row
data therefore supports three modern raw-exact historical canonical
nonmatches, while the commonly quoted fourth is not reproduced by the
current modern status files.

## What is a genuine C reconstruction issue?

Relocation-bearing rows are not automatically false positives. A relocation
explains an address-field difference only when the remaining instruction
words agree. In this run, all 225 relocation-bearing mismatch rows still had
instruction differences, so they remain genuine mismatches. The 151 rows with
no relocation fields are also genuine instruction mismatches. The 18 raw-exact
rows are comparison-representation issues, not C errors; their raw bytes agree
and their first canonical difference is at a label/operand representation
position.

The two historical exact functions (`STAGE05:801dfb9c` and
`main:80104ccc`) match under 2.7.2/2.8.0/2.8.1 but not 2.95.2. The latter
profile still compiles successfully; its differences are register allocation
and instruction scheduling. This is historical compiler variation, not a
profile failure.

## Representative correction attempt

The 20-function correction set is recorded in
`manual_correction_batch_008_manifest.csv`. It covers F0365, F0537, F0061,
F0647, F0047, global/table helpers, call/ABI shapes, and signedness/index
cases. Modern compilation used four isolated workers and reuse/fingerprint
checks. All 20 compiled in 2.673826 seconds (7.479918 functions/s); 0/20
matched canonically or in raw bytes. The full status is in
`corrections/manual_batch_008/manual_correction_batch_008_status.csv` and
the before/after comparison is in `manual_correction_batch_008_audit.csv`.

Representative evidence:

- F0537 target assembly has one branch, arithmetic in the delay slot, and a
  single merged store. The corrected C produced two return paths and two
  stores. The family layout is probably right; the C evaluation/merge shape
  is not a faithful representation of the historical scheduler.
- F0365 target assembly uses `lbu`/`andi`/`bne`; the corrected unsigned-byte
  temporary still lowered to a signed-byte load plus `bgez` under modern GCC.
  A type-width edit alone cannot force the target expression shape.
- F0061 target assembly reloads the byte on the decrement path and uses a
  particular branch polarity/delay-slot sequence. The equivalent corrected C
  used one loaded temporary and produced the opposite control-flow shape.
- `main:800fd100` and `STAGE05:801d939c` both retain a historical call frame
  and useful delay-slot work. Modern GCC selects a tail call in the first and
  saves `a0` in the second. These are ABI/backend scheduling differences that
  need compiler-era evidence before more C edits.
- `STAGE0D:801f4dd4` gained an extra sign-narrowing sequence after the global
  type edit. The target stores the shifted value directly. The declaration is
  semantically plausible but not yet the correct source model for this code
  generation.

The two exploratory edits not included in the 20-row queue are held for later
review and are not counted as corrected or verified.

## PSXDecomp assessment

The project already uses PSXDecomp 0.7.2 conventions and pinned maspsx/old-GCC
metadata. Local `splat` and `spimdisasm` are suitable for independent boundary
and disassembly checks, and maspsx is already in the historical lane. No local
evidence indicates that an upstream matcher would resolve the observed C
type/register/scheduler issues. The existing canonical-plus-raw comparison is
therefore retained as the authority.

## Deferred work and queue

New reconstruction batches are temporarily suspended. The incremental queue
contains only the 20 corrected sources:

`historical_verification_queue_correction_004_007.csv`

It is isolated from the completed 400-function reports and is ready for
external historical verification. Deferred mismatches remain eligible for
future work only after a new structure/prototype/scheduling fact is found.
