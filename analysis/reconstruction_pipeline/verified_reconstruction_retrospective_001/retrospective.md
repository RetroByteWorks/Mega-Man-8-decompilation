# Verified reconstruction retrospective 001

The retrospective covers all 547 ledger identities. It uses original function complexity/fingerprint metadata, source provenance, historical profile records, and strict ledger membership; it does not infer success from family membership or modern matching.

## Verified population

- Instruction counts: {'min': 2, 'median': 15, 'max': 31}; branches: {'min': 1, 'median': 2, 'max': 7}; calls: {'min': 0, 'median': 1, 'max': 4}.
- Simple anchors: 409 at <=18 instructions, 58 call-free, 28 with <=1 branch.
- Compiler profiles: {'gcc-2.7.2-psx-o2-g0': 547, 'gcc-2.8.0-psx-o2-g0': 41, 'gcc-2.8.1-psx-o2-g0': 41, 'gcc-2.95.2-psx-o2-g0': 30, 'gcc-2.7.2-as256-expanddiv-best-control': 7, 'gcc-2.7.2-as256-noexpand': 7, 'gcc-2.7.2-as286-expanddiv': 7, 'gcc-2.7.2-as286-noexpand': 7, 'gcc-2.7.2-psx-o2-g0-as256-expanddiv': 7, 'gcc-2.8.0-psx-o2-g0-as277': 6, 'gcc-2.8.1-psx-o2-g0-as286': 6, 'gcc-2.95.2-psx-o1-g0-as286': 6, 'gcc-2.95.2-psx-o2-g4-as286': 6, 'gcc-2.95.2-psx-o2-g8-as286': 6, 'gcc-2.95.2-as256-expanddiv-interaction': 5, 'gcc-2.95.2-as256-noexpand': 5, 'gcc-2.95.2-as286-expanddiv': 5, 'gcc-2.95.2-as286-noexpand-control': 5, 'gcc-2.95.2-psx-o2-g0-as277': 5, 'gcc-2.95.2-psx-o2-g0-baseline': 5, 'gcc-2.95.2-psx-o2-g0-expanddiv-as286': 5, 'gcc-2.95.2-psx-o3-g0-as286': 5, 'gcc-2.7.2-psx-o2-g0-as256-expanddiv-validation': 2, 'gcc-2.95.2-psx-o1-g0-as286-validation': 2}.
- Source methods: {'assembly-guided-manual': 358, 'generated-export-with-typed-correction': 113, 'diagnosis-driven-manual-correction': 71, 'generated-export-adaptation': 5}.

## Mechanism and source-generation conclusions

Successful sources are predominantly hand-authored from exact target instruction sequences, with explicit C types, reviewed field widths, preserved evaluation order, and bounded helper/global declarations. Typed switch dispatch, parent-pointer lifetime, compact object field translation, direct global initialization, and simple movement arithmetic have independent verified anchors. Generated decompiler exports without a source-level correction are not treated as equivalent evidence.

## Ranking policy

The ranking contains 3089 untouched eligible identities. It prioritizes low instruction count, call-free/simple control flow, high-confidence subsystem evidence, and verified family anchors. It excludes all ledger identities and all identities present in historical object artifacts. Structural similarity alone contributes only a small family-anchor bonus.
Formula: `100 - 0.9*instructions - 2.8*branches - 2.2*calls - 0.35*excess_memory_ops - ambiguity/unanchored-family/control-flow penalties + bonuses for call-free, low-branch, evidence-qualified short functions, high subsystem confidence, and verified family anchors`.

The constant-materialization correction experiment is closed separately as a negative result: 40 objects, zero strict matches, 26 boundary failures, 14 boundary-qualified nonmatches, unchanged candidate bytes in all 40 cases, and 188 total raw mismatches before and after.

Retrospective pilot 001 is closed with one promoted strict raw-exact identity and eight unsuccessful identities. The next bounded pilot contains five new candidates, not 25: STAGE01:801e02ac, STAGE0D:801da3ec, STAGE05:801e7b58, STAGE05:801e5340, and STAGE05:801e5464. All five pass C89 compatibility and modern compilation; historical verification remains pending external execution.

Detailed rows are in `verified_identity_retrospective.csv`, `historical_success_rates_by_method.csv`, and `untouched_candidate_ranking.csv`.
