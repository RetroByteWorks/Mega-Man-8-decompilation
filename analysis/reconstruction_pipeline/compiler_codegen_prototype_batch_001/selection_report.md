# Compiler code-generation prototype batch 001

This four-source batch is the direct follow-up to the two nonmatching
parent-pointer candidates from batch 002. It tests two evidence-backed
mechanisms on two sibling pairs:

- explicit old-style-to-prototype correction for no-argument and object-
  argument helper calls while retaining the verified parent-pointer lifetime;
- explicit helper prototypes plus the target fall-through branch order in the
  paired `801e77f4`/`801e7284` object-management functions.

The candidates were selected because their remaining historical differences
show the exact call/branch structure in target assembly and the source has
the corresponding ambiguous old-style declarations or reversed condition.
No compiler-only variant is included.

Modern gate outcome: all four sources compiled but remained nonmatching. The
two parent-pointer rows emitted 27 instructions against a 28-instruction
target and the two branch-polarity rows emitted 14 against 24. The explicit
prototype/branch edits therefore increased rather than isolated the remaining
differences. This batch is retained as negative diagnosis evidence and is not
queued for historical compilation.
