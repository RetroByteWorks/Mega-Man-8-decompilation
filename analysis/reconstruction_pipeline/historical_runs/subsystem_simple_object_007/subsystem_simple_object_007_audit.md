# Subsystem simple-object 007 independent audit

This audit covers all 400 historical objects: 100 queued identities across
the four pinned compiler profiles. It independently checks module/address
identity, target and candidate ELF `FUNC` boundaries, candidate/target
SHA-256 values, and strict raw bytes after supported MIPS relocations are
resolved. Unresolved relocations never qualify as a match.

## Promoted matches

All five raw matches are under `gcc-2.7.2-psx-o2-g0`:

| Identity | Boundary | `.text` | Relocations | Target SHA-256 | Candidate SHA-256 |
|---|---:|---:|---:|---|---|
| `overlay:STAGE04:801e420c` | 24/24 | 96 | 6/6 | `49e85bd282a4bb8a9d4d40e11d7d7555fb756b53cecf38b8cd8d665f18165a57` | `f2b906670bc2894f25b4321ff01a1c1a90174287e1c4e678210c6b9af5d4c081` |
| `overlay:STAGE0D:801e2e68` | 24/24 | 96 | 6/6 | `49e85bd282a4bb8a9d4d40e11d7d7555fb756b53cecf38b8cd8d665f18165a57` | `f2b906670bc2894f25b4321ff01a1c1a90174287e1c4e678210c6b9af5d4c081` |
| `overlay:STAGE06:801dd5e0` | 24/24 | 96 | 1/1 | `6c4d9c9efff18c683c62553883a4d41ff1e7b98b48c1d1606dc8713cf663db81` | `6415359dc828e4ba9e8ce006d673ec7ba727cb060366dfefacbedcb6c1df3e05` |
| `overlay:STAGE0D:801e5288` | 24/24 | 96 | 1/1 | `6c4d9c9efff18c683c62553883a4d41ff1e7b98b48c1d1606dc8713cf663db81` | `6415359dc828e4ba9e8ce006d673ec7ba727cb060366dfefacbedcb6c1df3e05` |
| `overlay:STAGE05:801d94a4` | 21/21 | 96 | 2/2 | `f36b04a00b464d07024b11918d5e958010fee8326b608f0b7486074ee445f6c5` | `3ad8bac3e079716233a8cd22e1e30c0cd1193d5b284f02048fda57c1a0d3a512` |

Every row has independent raw mismatch count zero, matching reported hashes,
and zero unresolved relocations. Only these five identities were added to the
verified ledger, which now has 259 unique `(module,address)` identities.

## Audit totals

- compiled objects audited: 400/400;
- independent raw-exact functions/objects: 5/5;
- reported raw status: 5 exact with resolved relocations, 395 nonmatching;
- identity/boundary diagnostic failures: 281 profile objects;
- relocation-check diagnostic failures: 84 profile objects;
- SHA-256 failures: 0;
- unresolved relocations: 0;
- duplicate object references: 0;
- missing queue keys: none.

The boundary and relocation diagnostics belong to nonmatching profile objects;
they do not weaken the five promoted rows.

## Matching-rate decline

| Batch | Functions | Strict raw matches | Rate |
|---|---:|---:|---:|
| 003 | 25 | 25 | 100% |
| 004 | 50 | 49 | 98% |
| 005 | 100 | 100 | 100% |
| 006 | 100 | 22 | 22% |
| 007 | 100 | 5 | 5% |

Batches 003--005 were concentrated in compact wrapper, selector, and table
families. Their successful candidates averaged approximately 8--15 target
instructions, one call, two branches, low dependency counts, and one or two
relocations. Batch 006 broadened into animation, movement, collision, and
global-state routines. Batch 007 broadened again; its successful subset was
limited to two F0414 siblings, two F0470 siblings, and one simple animation
routine.

The 007 successes averaged 23.4 instructions, 5.4 branches, 2.4 calls, and
45.6 complexity score. The 95 nonmatches averaged 27.17 instructions, 4.82
branches, 2.28 calls, and 48.86 complexity score. The successful relocation
counts were 1, 2, and 6; the nonmatch set more often required 3--10 or more
relocations. Recurring nonmatch signals are register allocation/scheduling,
control-flow shape, structure/global-table representation, and relocation
materialization. No evidence supports relaxing any of those comparisons.

The independent family and source-shape comparison is:

| Batch/result | Dominant families | Instructions | Branches | Calls | Dependencies | Complexity |
|---|---|---:|---:|---:|---:|---:|
| 003 exact | F0001 | 8.00 | 2.00 | 1.00 | 3.00 / 2.00 C | 16.75 |
| 004 exact | F0001 plus compact unclassified wrappers | 13.71 | 2.00 | 1.00 | 2.18 / 2.00 C | 23.08 |
| 004 nonmatch | F0001 | 8.00 | 2.00 | 1.00 | 3.00 / 2.00 C | 16.75 |
| 005 exact | compact unclassified table/wrapper family | 15.00 | 2.00 | 1.00 | 1.59 / 1.18 C | 24.40 |
| 007 exact | F0414, F0470, one unclassified animation routine | 23.40 | 5.40 | 2.40 | 2.40 / 0.00 C | 45.60 |
| 007 nonmatch | broad unclassified and singleton families | 27.17 | 4.82 | 2.28 | 2.28 / 0.00 C | 48.86 |

For compiler-generated instruction patterns, all five 007 exact rows retained
the target register allocation, delay-slot schedule, and calling convention;
the 95 nonmatches retained delay-slot agreement but only 28/95 retained
register allocation and 93/95 retained calling convention. Mean normalized
sequence similarity was 0.8643 for exact rows versus 0.7369 for nonmatches.
The first mismatch was most often an early load/branch or register-material-
ization difference in the nonmatch set (diagnostic categories 6, 3, and 5),
while four of five exact rows first differed only at the relocation-bearing
comparison boundary. Stack-frame flags are not discriminating in this report
and are not used as evidence of a match.

The family distribution also shows why the rate declined: 003's 25 matches
were all F0001, 004 retained 49 matches in F0001 or compact unclassified
wrappers, and 005 matched all 100 compact unclassified candidates. In 006,
the 22 matches spread across several smaller families while F0187/F0018 and
global-state candidates remained nonmatching. In 007, only the repeated F0414
and F0470 sibling pairs plus one simple animation routine matched; the broader
unclassified set supplied 62 of the 95 nonmatches.

The detailed candidate ranking for the next bounded family is
`analysis/reconstruction_pipeline/subsystem_simple_object_008_candidate_ranking.csv`.
