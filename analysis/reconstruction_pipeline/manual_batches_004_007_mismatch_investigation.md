# Manual batches 004–007 mismatch investigation

These four batches contain 100 new assembly-guided sources selected from the
next campaign wave. All 100 compiled to objects independently. Modern results:

| Batch | Sources | Compile-ready | Canonical/raw exact | Deferred |
| --- | ---: | ---: | ---: | ---: |
| 004 | 25 | 25 | 3 | 22 |
| 005 | 25 | 25 | 0 | 25 |
| 006 | 25 | 25 | 0 | 25 |
| 007 | 25 | 25 | 0 | 25 |

The three exact members are the shared F0449 family in batch 004. They
establish a reusable signed/unsigned field and branch-bound pattern. The
remaining 97 rows are retained as genuine C reconstructions with mismatch
evidence; none was promoted by assembly fallback.

## Deferred causes

- F0365/F0537/F0647 and the adjacent leaf helpers differ at the first load or
  branch because modern GCC chooses a different field type, register, or
  condition polarity. Preserve the family C shapes for historical testing.
- F0061/F0310/F0543/F0102/F0584 and F0381 families have matching memory-field
  semantics but differ in branch layout, load order, or store scheduling.
- F0646/F0496/F0625/F0047 contain repeated state updates; GCC collapses or
  reorders the independent operations relative to the target. These are
  candidates for later shared-structure correction, not isolated rewrites.
- F0122/F0308 families and the remaining leaf functions differ at the first
  instruction or at a relocation-bearing global access. Their raw mismatches
  remain visible in each status CSV and consolidated queue.

The per-function first-difference, raw mismatch, relocation, source, and
compiler evidence remains in `manual_batch_00{4,5,6,7}_status.csv` and the
corresponding mismatch-correction CSVs. Exact F0449 matches are preserved.
