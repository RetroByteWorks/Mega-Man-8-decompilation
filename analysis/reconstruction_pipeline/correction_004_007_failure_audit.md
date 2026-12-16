# correction_004_007 failure audit

The imported external run contains 20 functions per profile. Each of the four
profiles produced 18 compile-ready rows and zero matches. The initial runner
summary labeled the four profiles as failed because it counted any
compile-ready shortfall as a profile failure.

## Correct classification

| category | count |
| --- | ---: |
| profile failures | 0 |
| source compile failures | 8 profile/function rows |
| unique source compile failures | 2 |
| object failures | 0 |
| compile-ready rows | 72/80 |

The two sources are:

- `overlay:STAGE07:801dcdf4`
- `overlay:STAGE0D:801f2dac`

All eight logs agree. The historical front ends report a parse error before
`int` at the declaration of `position`, followed by an undeclared-identifier
diagnostic. The function declared `position` after assignments to `phase` and
the byte field. This is a C89 source-compatibility failure shared by all four
profiles, not a compiler crash, assembler failure, ABI mismatch, or profile
failure.

The declarations were moved to the function block and both sources compile in
the modern lane. The corrected sources are included in the five-function
compiler experiment queue, not silently substituted into the completed
20-function historical report.

The corrected importer now emits `source-compile-failed`,
`object-compile-failed`, and `missing-profile-result` separately from profile
failures. The imported status and raw audit remain preserved under
`historical_runs/correction_004_007/`.
