# Subsystem simple-object 006 follow-up 001 audit

This is an independent audit of all 36 historical objects (9 source
identities across 4 profiles). It uses the queue's `(module,address)` identity,
the target ELF `FUNC` boundary, the candidate ELF `FUNC` boundary and `.text`
size, independent SHA-256 hashes, and strict raw comparison after supported
MIPS relocations are resolved. Unresolved relocations never qualify as a
match.

## Promoted raw match

`overlay:STAGE0B:801e4cc8` matched only under
`gcc-2.7.2-psx-o2-g0`.

- target/profile boundary: 12 instructions each;
- candidate `.text`: 48 bytes;
- independent target SHA-256:
  `9e030bddf1a267392c1e4156ebf22e21ff2b78bbcfd5a68b765aecfa69e96f66`;
- independent candidate SHA-256:
  `29bd63da14e6476d5d37368f9ae01c23cad7faf42e5fdd79c67fa076523205a6`;
- reported and independently recomputed hashes agree;
- 2/2 supported relocations resolved, 0 unresolved;
- independent raw mismatch count: 0.

The source is retained at
`reconstruction/manual_candidates/subsystem_simple_object_006_followup_001/overlay__STAGE0B__801e4cc8.c`.

## Deferred mismatches

The remaining eight identities are the F0187 threshold family:

```text
overlay:STAGE02:801e0e10
overlay:STAGE04:801e3590
overlay:STAGE05:801e24f4
overlay:STAGE08:801de0d0
overlay:STAGE0D:801e21ec
overlay:STAGE0D:801ea2c4
overlay:STAGE0D:801eccf0
overlay:STAGE0D:801f0790
```

Each source reached object generation under all four profiles and has an
18-instruction target/candidate boundary with matching independent/reported
SHA-256 values. None is a raw match. The repeated source shape uses the
`-0x5c000` threshold correction, while the target assembly emits the adjacent
`-0x5bfff` threshold; the rows also retain a relocation-resolution mismatch
(3 relocations, 2 resolved) and profile-dependent emitted instruction shape.
Those facts are recorded as evidence, not relaxed comparison rules. The eight
sources remain deferred; any retry must be a new, source-specific correction
queue after an explicit constant/type-model decision.

The three nonmatching profile artifacts for the STAGE0B sibling under
GCC 2.8.0, GCC 2.8.1, and GCC 2.95.2 report an 11-instruction candidate
`FUNC` versus the 12-instruction target boundary. They are compiler/profile
boundary diagnostics, not promoted matches and not ledger failures.

## Audit totals and ledger reconciliation

- compiled objects audited: 36/36;
- independent raw-exact objects/functions: 1/1;
- duplicate object references: 0;
- missing queue keys: none;
- SHA-256 failures: 0;
- unresolved relocations: 0;
- reported raw status: 1 exact with resolved relocations, 35 nonmatching.

The consolidated historical ledger now contains 254 unique `(module,address)`
identities with no duplicates. Only the STAGE0B exact identity was imported;
the eight F0187 identities remain unverified.
