# Ranked inventory overlap reconciliation

The inventory scan contained 61 eligible category memberships and the ranker
selected 46 unique identities. The primary classifier is mutually exclusive:
each scanned row receives its first matching category. The 15-row difference
is therefore not duplicate identities; it is the per-category cap removing
eight ABI rows and seven register-lifetime rows.

| Primary category | Memberships scanned | Selected | Held by cap |
| --- | ---: | ---: | ---: |
| Pointer arithmetic/indexing | 10 | 10 | 0 |
| Prototype/argument/return ABI | 18 | 10 | 8 |
| Register lifetime/temporary reuse | 17 | 10 | 7 |
| Loop/branch/delay scheduling | 7 | 7 | 0 |
| Global/field width/signedness | 4 | 4 | 0 |
| Other evidence-backed codegen | 3 | 3 | 0 |
| Switch/jump-table dispatch | 2 | 2 | 0 |
| **Total memberships / unique selected** | **61** | **46** | **15** |

The primary labels hide real structural overlap. Re-evaluating the selected
rows with independent signal predicates gives 100 evidence tags across the 46
identities; 32 identities carry two or more tags. The most common overlaps are
register-lifetime with branch/delay scheduling, and register-lifetime with
ABI. Examples include:

- `STAGE05:801dec70`: ABI + register lifetime.
- `DEMO:801d9590` and `STAGE05:801dfcd0`: register lifetime + branch/delay.
- `STAGE03:801e933c`: global width + ABI + register lifetime + branch/delay.
- `STAGE05:801e5c88` and `DEMO:801d9350`: dispatch + ABI + pointer/indexing +
  register lifetime + branch/delay; these remain state-machine-shaped and are
  not callback-table applications.

Consequently, category recurrence is useful for ranking but not proof that a
single correction transfers across categories. The next pattern scan uses the
successful parent-pointer-load signature directly and retains all overlapping
diagnostic tags.
