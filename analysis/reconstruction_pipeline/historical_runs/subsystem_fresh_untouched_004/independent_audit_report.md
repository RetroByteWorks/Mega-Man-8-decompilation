# Independent audit: fresh untouched subsystem pilot 004

## Audit result

All 80 historical objects from the 20-function queue were independently
audited against the raw manifest. Five unique identities satisfy the strict
promotion policy: valid module/address identity, exact ELF function boundary,
independent SHA-256 equality after supported relocation resolution, zero
unresolved relocations, and zero resolved raw mismatches.

| audit class | count |
| --- | ---: |
| historical objects audited | 80 |
| strict raw matches | 5 |
| canonical-only matches | 0 |
| profile-nonmatching objects | 75 |
| identity/boundary failures | 62 |
| SHA failures among reported exact objects | 0 |
| relocation failures | 0 |
| unresolved relocations | 0 |
| duplicate identities or object references | 0 |
| compile/object-tool failures | 0 |

The five exact results came from GCC 2.7.2. The profile status CSV labels these
rows `nonmatching`, but the independent raw audit found exact resolved bytes;
the importer therefore preserved the profile reports and promoted only the
five independently verified rows.

## Promoted identities

| identity | family | instructions / bytes | relocations | resolved SHA | raw mismatches |
| --- | --- | ---: | --- | --- | ---: |
| `overlay:STAGE01:801e2318` | F0120 | 40 / 160 | 10 / 10 | equal | 0 |
| `overlay:STAGE0D:801dbb6c` | F0120 | 40 / 160 | 10 / 10 | equal | 0 |
| `overlay:STAGE01:801e36fc` | F0139 | 30 / 120 | 7 / 7 | equal | 0 |
| `overlay:STAGE0A:801e0828` | F0139 | 30 / 120 | 7 / 7 | equal | 0 |
| `overlay:STAGE05:801e3ba0` | unclassified | 29 / 116 | 6 / 6 | equal | 0 |

F0120 is a byte-state dispatch mechanism: `+0x02` selects one of two local
state helpers, then the confirmed animation predicate chooses the visibility
helper or the animation-advance helper. The source preserves the object
argument in the helper-call delay slots and gates the final animation call on
the state byte or bit 0 of the shared frame word.

F0139 has the same demonstrated structural shape with state byte `+0x01`:
local initialization/transition helper selection, the confirmed predicate,
then `FUN_801058BC(object)` on the zero result and `FUN_80104A68(object)` on
the nonzero result. Both overlay twins matched with identical 30-instruction
boundaries.

`STAGE05:801e3ba0` is a standalone but compatible mechanism. It branches on
the high bit of byte `+0x07`, calls a local state helper, advances animation,
then uses the confirmed predicate to choose the visibility helper. It matched
with a 29-instruction boundary and six fully resolved relocations.

## Four-batch comparison

| batch | strict identities | rate | demonstrated mechanism |
| --- | ---: | ---: | --- |
| fresh untouched 001 | 2 / 20 | 10% | F0217 lifecycle byte branch and animation convergence |
| fresh untouched 002 | 2 / 20 | 10% | F0217 repeated structural twin |
| fresh untouched 003 | 8 / 20 | 40% | F0656/F0412/F0551/F0555 related-record and lifecycle families |
| fresh untouched 004 | 5 / 20 | 25% | F0120/F0139 byte-state dispatch plus one compatible flag branch |

Across all four batches, 17 of 80 identities are independently strict
verified. The recurring successful prerequisites are paired overlay structure,
direct calls, explicit byte/halfword accesses, simple branch topology, stable
delay-slot argument preparation, and no unresolved indirect call. A helper name
alone remains insufficient evidence: pilot-004's other 15 identities were not
promoted despite shared helper contracts.

## Remaining candidates and history

No untouched members remain in F0120 or F0139; both families are fully
represented by the promoted identities. The other 15 pilot-004 identities
remain nonmatching with their three attempts preserved and are excluded from
pilot-005. Pilot-005 selects new, untouched paired families F0038, F0132,
F0211, F0483, F0214, F0107, F0231, F0345, F0415, and F0215. Their assembly
exports show explicit allocator, lifecycle, fixed-point, child-link, or state
transition mechanisms that are structurally compatible with the demonstrated
patterns; no speculative compiler variant is being generated.
