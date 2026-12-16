# subsystem_simple_object_003 independent audit

The returned run contains 25 overlay function identities across four historical
profiles, or 100 compiled objects. The independent object audit recomputed the
target boundaries and raw words from the external assembly/ROM inputs rather
than trusting the returned aggregate.

- Objects audited: 100/100.
- Independently strict raw-exact objects: 25, representing 25 unique functions.
- Canonical instruction matches: 0.
- Identity or exact-boundary failures: 0.
- SHA-256 comparison failures: 0.
- Relocation failures: 0; unresolved relocations accepted: 0.
- Duplicate object references: 0; missing queue identities: 0.
- Every target is an 8-instruction function and every candidate `.text` is 32 bytes.

The 25 exact results are GCC 2.7.2 raw matches with one resolved `R_MIPS_26`
call relocation each. The other three profiles compiled all 25 functions but
did not produce raw-exact bytes. The returned profile `status` and
`matching_status` fields remain canonical-comparison fields, so their 100
`nonmatching` statuses do not contradict the 25 aggregate raw matches.

The result is not a target-selection or artifact problem: module plus virtual
address identities, target instruction boundaries, candidate object paths, and
independent target/candidate SHA-256 values all agree. It is not circular
comparison: target bytes come from the external original and candidate bytes
come from the profile object `.text`. All call relocations were explicitly
resolved by address-suffixed symbols before comparison.

The recurring source pattern is a thin resident-call wrapper. For the exact
GCC 2.7.2 rows, the canonical candidate token stream retains the call target as
`jal 0x0<symbol>` while the target stream contains `jal 0x80105864`; the raw
audit resolves the address-suffixed `R_MIPS_26` symbol before comparing the
instruction word. Thus canonical nonmatching is specifically a symbolic
relocation representation difference here, not evidence of a byte mismatch.
GCC 2.7.2 reproduces the historical stack frame, call relocation, return
sequence, and delay-slot placement closely enough for strict raw equality after
relocation resolution. The global
deduplicated ledger therefore advances from 57 to exactly 82 unique verified
functions; no canonical-only row or duplicate profile artifact is credited.

The independent machine-readable evidence is in
`independent_sha_boundary_audit.csv` and `independent_sha_boundary_audit.json`.
