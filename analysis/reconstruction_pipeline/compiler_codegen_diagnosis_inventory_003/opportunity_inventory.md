# Remaining diagnosis opportunity inventory

Scanned 268 eligible readable candidates after excluding the 426-row ledger and active queues. Selected 50 ranked candidates across 7 evidence categories.

- `pointer arithmetic/array indexing`: 10 selected; recurrence in eligible inventory `10`.
- `prototype/argument/return ABI`: 10 selected; recurrence in eligible inventory `22`.
- `register lifetime/temporary reuse`: 10 selected; recurrence in eligible inventory `44`.
- `switch/jump-table dispatch`: 10 selected; recurrence in eligible inventory `182`.
- `loop/branch/delay scheduling`: 4 selected; recurrence in eligible inventory `4`.
- `other evidence-backed codegen`: 4 selected; recurrence in eligible inventory `4`.
- `global/field width and signedness`: 2 selected; recurrence in eligible inventory `2`.

Ranking is diagnostic only. Constant-materialization bulk generation, unresolved-relocation rows, and insufficient-token rows were excluded.

The 182-row switch/jump-table recurrence was subsequently audited in
`analysis/reconstruction_pipeline/compiler_switch_dispatch_pilot_001/`.
That filtered mechanism inventory distinguishes 173 direct indexed callback
tables from 9 state-machine-like dispatches; no compiler-generated `jr`
switch table was found in this set. Twenty-five source-visible table-type
corrections were selected for the bounded historical queue.
