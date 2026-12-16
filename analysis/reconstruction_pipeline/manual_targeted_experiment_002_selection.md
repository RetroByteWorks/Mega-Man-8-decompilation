# Targeted experiment 002 selection

This is a historical calibration queue, not a new reconstruction batch. It
contains 25 existing deferred sources from batches 004–007. No source was
created for this selection.

Selection excluded all previously historically verified functions and all
functions in correction batch 008. It prioritized shared families with short
object-field sequences and high modern sequence similarity:

- F0489: 2 functions
- F0646: 2 functions
- F0490: 2 functions
- F0310: 2 functions
- F0381: 3 functions
- F0347: 2 functions
- F0122: 4 functions
- F0102: 2 functions
- F0584: 2 functions
- F0496: 1 cross-module companion
- three high-similarity leaves: `MAIN:800fb6c4`, `MAIN:80127f18`, and
  `STAGE0A:801dfa44`

All 25 compiled independently in the modern lane. None is canonical or raw
exact yet; the queue tests whether the older compiler family can reproduce
these source models despite modern GCC differences. The source paths and
provenance are recorded in the manifest and queue rather than inferred from
function names. `STAGE0A:801dfa44` is explicitly marked as an existing
deferred source with a held exploratory edit; it is not presented as a
verified correction.
