# Combined simple-object historical audit

The returned queue contains 23 functions across four historical profiles:
92 compiled objects, 92 available objects, zero compile failures, zero
object-tool failures, and zero incomplete profile reports. The independent raw
audit is `historical_raw_audit.csv` and contains 92 raw comparisons.

Raw classification:

- 28 genuine instruction mismatches without relocations.
- 62 genuine instruction mismatches with relocations.
- 2 raw-exact resolved-relocation results.
- 0 unresolved relocations accepted.

The two verified functions are:

| function | profile | canonical status | raw status | relocation evidence |
|---|---|---|---|---|
| `MAIN:800f7fc4` | GCC 2.7.2 | nonmatching | exact with resolved relocations | one `R_MIPS_26` to `FUN_800f7f58` |
| `STAGE00:801de9e8` | GCC 2.7.2 | nonmatching | exact with resolved relocations | one `R_MIPS_26` to `FUN_80105864` |

The individual profile `status` and `matching_status` columns are canonical
instruction comparisons, so they correctly remain `nonmatching`. Aggregate
verification uses the separate `raw_match_status` plus zero unresolved
relocations; therefore the queue summary reports two raw-verified functions.
These are not canonical matches and no canonical credit is inferred.

Recurring mismatch patterns are global HI16/LO16 or `R_MIPS_26` relocation
materialization (64/92 rows carried relocation fields), delay-slot and epilogue
scheduling differences in wrapper and return paths, register/induction-variable
choices in loops and indexed copies, constant materialization (`ori` versus
`addiu`/`li`), and signedness/zero-extension differences in byte and halfword
predicates. Structure-field addressing and global-table representation account
for the remaining family-specific differences. The stubborn candidates remain
genuine readable C and deferred.

The structural report flags register-allocation disagreement in 83/92 rows and
calling-convention disagreement in 21/92 rows. Delay-slot counts agree in all
92 rows, but raw placement and epilogue scheduling still differ in the
nonmatching objects; a matching delay-slot count is not treated as a byte
match.

The 55-row consolidated ledger was reconciled by function key and now contains
57 unique verified functions: the two new raw anchors were added once each.
The global audit reports 3,023 unique status artifacts, 2,975 available
objects, 2,907 non-blocked raw comparisons, 399 strict raw-exact artifacts,
and zero unresolved relocations accepted.
