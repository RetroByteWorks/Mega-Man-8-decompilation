# compiler_codegen_pilot_001 independent audit

Sixteen historical objects were independently audited: four source identities
across GCC 2.7.2, 2.8.0, 2.8.1, and 2.95.2.

- Strict raw matches promoted: 0.
- Raw status: 16 nonmatching.
- Independent raw exact objects/functions: 0.
- SHA-256 failures: 0.
- Relocation failures: 0.
- Unresolved relocations: 0.
- Boundary failures: 1/16, limited to `main:MAIN:80133228` under GCC 2.95.2.
- Boundary-qualified objects: 15/16.

The best GCC 2.7.2 raw mismatch counts were 1 for the call-delay wrapper,
1 for the linked traversal, and 7 for each F0537 phase member. The GCC 2.7.2
objects all passed identity, boundary, SHA-256, and relocation checks but did
not match raw bytes. The F0537 variants retained the target's old-phase test
semantics yet did not reproduce the historical instruction schedule. No
source, ledger row, or verified implementation was changed or promoted.

The machine-readable evidence is
`independent_sha_boundary_audit.csv`; the original four-profile reports and
raw details remain in this directory.
