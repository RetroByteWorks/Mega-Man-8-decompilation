# Independent audit: subsystem_fresh_untouched_002

All 80 historical objects—20 identities across four authorized profiles—were independently audited.

- Strict raw matches: 2 objects / 2 identities.
- Canonical-only matches: 0.
- SHA-256 failures: 0.
- Identity/boundary failures: 67.
- Relocation failures: 0.
- Unresolved relocations: 0.
- Duplicate object references or identities: 0.
- Compile failures: 0.
- Object-tool failures: 0.

Promoted identities:

| Identity | Profile | Boundary | Relocations | Raw mismatches | SHA-256 |
|---|---|---:|---:|---:|---|
| overlay:STAGE06:801dac00 | gcc-2.7.2-psx-o2-g0 | 21 / 21 instructions, 84 / 84 bytes | 4 / 4 resolved | 0 | resolved candidate equals target |
| overlay:STAGE0C:801da2a0 | gcc-2.7.2-psx-o2-g0 | 21 / 21 instructions, 84 / 84 bytes | 4 / 4 resolved | 0 | resolved candidate equals target |

The 18 failed identities retain one attempt each and remain deferred. Their detailed per-profile boundaries and mismatch counts are in independent_sha_boundary_audit.csv. No source variants were generated and no retry history was erased.

