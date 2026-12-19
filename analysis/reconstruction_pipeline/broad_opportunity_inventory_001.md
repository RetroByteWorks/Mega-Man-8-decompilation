# Broad reconstruction opportunity inventory 001

Date: 2026-12-18

## Scope and status split

The refreshed dynamic inventory contains 4,360 eligible identities and 544
strictly verified identities. The remaining 3,816 identities split into:

- 3,196 untouched identities with no previous reconstruction attempt;
- 620 previously attempted, non-verified identities; and
- 149 of the attempted identities classified `UNVERIFIABLE` because the
  historical evidence is incomplete, not because their C reconstruction was
  disproven.

The 149 tooling-limited rows comprise 88 unresolved-relocation cases and 61
rows with both unresolved relocations and a candidate boundary discrepancy.
They remain a separate evidence-recovery lane. A further 186 attempted rows
have a boundary/instruction-count discrepancy without the unresolved-
relocation flag. These rows are excluded from source-pattern promotion until
their ELF/function-boundary evidence is repaired.

## Highest-yield bounded investigation set

The source-generation hold remains active, so this is a candidate set, not a
historical queue. It contains 92 identities supported by original target
disassembly and repeated structural evidence, without inventing compiler
variants:

### Tier A — 24 untouched structural twins

These are 12 two-overlay families already present in the easy queue. Each pair
has the same normalized control-flow and memory-access shape, so one manually
reconstructed source model can be checked against both module-qualified
targets.

| Family | Identities |
| --- | --- |
| F0091 | `overlay:STAGE01:801e05a8`, `overlay:STAGE0D:801da6e8` |
| F0096 | `overlay:STAGE01:801e08b8`, `overlay:STAGE0D:801da9f8` |
| F0237 | `overlay:STAGE03:801ddb0c`, `overlay:STAGE0B:801dd154` |
| F0262 | `overlay:STAGE03:801df698`, `overlay:STAGE0B:801daa04` |
| F0051 | `overlay:STAGE01:801dc898`, `overlay:STAGE04:801d9914` |
| F0372 | `overlay:STAGE04:801dc42c`, `overlay:STAGE0A:801dc780` |
| F0190 | `overlay:STAGE02:801e106c`, `overlay:STAGE0D:801ea520` |
| F0275 | `overlay:STAGE03:801e1c20`, `overlay:STAGE0D:801dd360` |
| F0529 | `overlay:STAGE07:801dca8c`, `overlay:STAGE0D:801f2a44` |
| F0559 | `overlay:STAGE07:801ddf14`, `overlay:STAGE0D:801f3ecc` |
| F0596 | `overlay:STAGE08:801dd9c4`, `overlay:STAGE0D:801ec5e4` |
| F0210 | `overlay:STAGE03:801db478`, `overlay:STAGE0B:801dba34` |

F0210 is the strongest first family: its target assembly is a repeated byte
countdown/update routine with a single shared return path and the same
old-value byte semantics already documented for the F0061 family. The other
Tier-A pairs cover animation state, collision, movement, and object
initialization/management helpers.

### Tier B — 68 untouched recurring subsystem families

These are larger repeated groups whose targets share normalized structure but
do not yet have a verified implementation anchor. They are suitable for
assembly-guided source modeling only after one representative per mechanism
has been hand-authored and passes the modern gate.

- Object-management groups: F0013 (5), F0019 (5), F0150 (3), F0151 (3),
  F0222 (4), F0346 (4), F0477 (4): 28 identities.
- Animation/state groups: F0192 (6), F0193 (6), F0194 (6), F0195 (6): 24
  identities.
- Mixed animation/movement or collision groups: F0197 (6), F0421 (6), F0505
  (4): 16 identities.

The sole remaining member of a family with a strict verified anchor is
`overlay:STAGE0D:801f64d4` in F0001. It has already been attempted and remains
deferred because one resolved call word differs; it is not included in the
untouched batch.

## Prototype forensic classification

All four prototype sources passed C89 compatibility, compiled with return code
0, assembled into objects with return code 0, and produced valid modern raw
reports. There is no compile failure, missing-header failure, object-tool
failure, relocation-resolution failure, or harness limitation.

- `STAGE03:801e5f6c` and `STAGE0B:801e59fc`: explicit prototypes produced the
  same modern instruction shape as the parent-pointer baseline. GCC 12 still
  moves frame setup into the taken path, emits separate call/return structure,
  and does not reproduce the target's common epilogue. This is a modern
  backend/control-flow difference; the source remains historically plausible.
- `STAGE03:801e77f4` and `STAGE0B:801e7284`: branch inversion selected the
  target `beq` polarity, but the source's `char` access still emitted signed
  `lb` while the target uses `lbu`. GCC 12 also merges each helper call with a
  direct epilogue instead of emitting the target's shared jump/epilogue block.
  The row therefore contains one source-type issue plus an expected modern
  scheduling/epilogue difference. It is not rejected solely on modern bytes.

The four rows remain unqueued pending a source-level `u8` correction and a
separate historical decision. The rejected historical command was not run.

## Recurring mismatch signatures

Among the 620 attempted non-verified identities, the inventory records 127
one-word historical mismatches, 181 first differences at normalized
instruction position 3, 85 at position 0, 54 at position 7, and 247 rows
with a candidate boundary discrepancy. The dominant genuine differences are
register allocation, delay-slot scheduling, branch/body layout, and call/ABI
shape. These are ranked as diagnosis signals only; none relaxes raw-byte,
ELF-boundary, SHA-256, relocation, or module/address requirements.

The 149 unresolved-relocation rows are not counted as source failures. They
must first pass the resolver/boundary lane before any reconstruction correction
is credited.

