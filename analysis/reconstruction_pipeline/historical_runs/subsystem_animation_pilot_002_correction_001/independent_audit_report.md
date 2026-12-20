+# Independent audit: animation pilot 002 correction 001

## 80-object audit

The queue contains 20 identities and four authorized profiles, producing 80 historical objects. The independent object audit checked queue identity, target assembly boundary, ELF FUNC boundary, target and candidate SHA-256 values, relocation records, resolved relocation words, unresolved relocation count, and duplicate object references.

Results:

- compiled objects audited: 80/80
- strict raw-exact objects: 0
- canonical matches: 0
- reported raw statuses: 80 nonmatching
- identity/boundary failures: 58
- SHA failures: 0
- relocation failures: 0
- unresolved relocations: 0
- duplicate object references: 0
- missing queue keys: 0

The 58 boundary failures are the expected profile-specific ELF symbol-size issue: the older GCC 2.8.0, 2.8.1, and 2.95.2 outputs frequently describe a function one instruction shorter than the 20–28 instruction target. They are not promoted and are not treated as raw matches.

## Baseline comparison

The previous historical baseline exists for 16 of the 20 identities in the earlier subsystem-simple-object-007 run. Four identities—overlay:STAGE00:801daa14, overlay:STAGE01:801dff80, overlay:STAGE01:801e0320, and overlay:STAGE07:801dedd8—had queue/source history but no prior executed historical object. For those four, no historical improvement or regression is claimed; their pilot-002 outputs are the first executed historical results.

For the 16 identities with prior results, the raw mismatch vectors are ordered as GCC 2.7.2 / 2.8.0 / 2.8.1 / 2.95.2:

| Identity | Previous | Pilot 002 | Delta |
|---|---:|---:|---:|
| STAGE01:801e071c | 4/6/6/9 | 4/6/6/8 | 0/0/0/-1 |
| STAGE02:801e333c | 2/4/4/6 | 1/3/3/3 | -1/-1/-1/-3 |
| STAGE03:801e77f4 | 4/6/6/8 | 3/5/5/6 | -1/-1/-1/-2 |
| STAGE0B:801e7284 | 4/6/6/8 | 3/5/5/6 | -1/-1/-1/-2 |
| STAGE0D:801da85c | 4/6/6/9 | 4/6/6/8 | 0/0/0/-1 |
| STAGE0D:801f49c0 | 2/4/4/8 | 2/4/4/8 | 0/0/0/0 |
| STAGE03:801e5f6c | 15/14/14/11 | 15/14/14/11 | 0/0/0/0 |
| STAGE0B:801e59fc | 15/14/14/11 | 15/14/14/11 | 0/0/0/0 |
| STAGE0D:801e76c4 | 2/4/4/7 | 2/4/4/6 | 0/0/0/-1 |
| STAGE01:801dec84 | 5/7/7/10 | 5/7/7/10 | 0/0/0/0 |
| STAGE01:801e0988 | 4/7/7/13 | 4/7/7/12 | 0/0/0/-1 |
| STAGE02:801de210 | 2/4/4/7 | 2/4/4/6 | 0/0/0/-1 |
| STAGE03:801e78e8 | 17/17/17/22 | 17/17/17/22 | 0/0/0/0 |
| STAGE08:801de7dc | 5/10/10/12 | 5/10/10/12 | 0/0/0/0 |
| STAGE0B:801e7378 | 17/17/17/22 | 17/17/17/22 | 0/0/0/0 |
| STAGE0D:801d8dc4 | 5/7/7/10 | 5/7/7/10 | 0/0/0/0 |

Across the 64 comparable objects:

- instruction count: unchanged in 64/64; no improvement or regression;
- raw mismatches: improved in 17, unchanged in 47, regressed in 0;
- stack layout: unchanged;
- saved-register allocation: changed in 2 objects, both GCC 2.95.2 cases where allocation improved;
- branch-delay-slot and calling-convention classifications: unchanged;
- nine candidate token streams changed, all in GCC 2.95.2; helper-call argument preparation and record-pointer delay slots remained unchanged.

The correction improves a small number of historical register/data-flow choices, especially under GCC 2.95.2, but does not repair instruction counts, boundaries, or the source-level control-flow mismatches that dominate the difficult cases.

## Pilot-001 comparison

Pilot 001 succeeded for STAGE03:801e732c and STAGE0B:801e6dbc because both callers are compact wrappers with an explicit record argument preserved in s0, an unused helper return, short predicate/branch control flow, independently supported fields, and a target-sized GCC 2.7.2 body with a 24-byte frame and five resolvable call relocations.

Pilot 002 contains callers with field-dependent branches, local table loads, multiple state updates, pointer traversal, or register lifetimes not established by the helper contract. The prototype correction cannot determine those source semantics. Near cases improved by one to three raw words; high-mismatch cases with early first differences and 11–22 mismatches remained source/control-flow or structure-model problems. Other-profile boundary failures are compiler/profile behavior, not evidence for weakening raw verification.

## Applicability guards and inventory gap

Apply the correction only when the call is direct, its explicit argument count/order is established, the return is provably discarded, the record pointer is preserved as required, caller fields/branches/tables/evaluation order are supported, and the candidate is below three attempts. Do not apply it to zero-argument calls, two-argument calls to the three-argument 801048DC contract, indirect calls, return-value consumers, or handlers with unresolved structure accesses.

The static inventory counts 1,348/1,855 callers/sites for 8010488C, 122/144 for 801048DC, and 1,137/1,239 for 801049C0. The local source-backed scan found 333 manual C files and 180 identities, with 73 identities represented by multiple source variants. The gap is unreconstructed callers plus assembly-only, aliased, indirect, and otherwise non-textual references. The 180 count measures reconstruction coverage, not original caller population.
