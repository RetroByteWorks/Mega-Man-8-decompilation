# Independent audit: subsystem_fresh_untouched_001

The queue contained 20 module/address identities across four authorized historical profiles, for 80 objects. All 80 compiled and reached raw comparison.

Audit results:

- Strict raw matches: 2 objects / 2 identities.
- Canonical-only matches: 0.
- SHA-256 failures: 0.
- Identity/boundary failures: 55 objects.
- Relocation failures: 0.
- Unresolved relocations: 0.
- Duplicate object references: 0.
- Duplicate module/address identities: 0.
- Source and profile provenance: complete for all 80 objects.

Promoted identities:

| Identity | Profile | Target/candidate boundary | Relocations | Raw mismatches | SHA-256 |
|---|---|---:|---:|---:|---|
| overlay:STAGE03:801dc174 | gcc-2.7.2-psx-o2-g0 | 21 / 21 instructions, 84 / 84 bytes | 4 / 4 resolved | 0 | resolved candidate equals target |
| overlay:STAGE08:801d8558 | gcc-2.7.2-psx-o2-g0 | 21 / 21 instructions, 84 / 84 bytes | 4 / 4 resolved | 0 | resolved candidate equals target |

The pre-resolution candidate SHA differs from the target only because the four relocation words have not yet been target-resolved. Both rows passed the independent resolved-byte comparison.

The 18 remaining identities each retain one historical attempt and were not modified or retried. Their primary mechanisms are:

| Identity group | Primary mechanism |
|---|---|
| STAGE01:801df6f0; STAGE0D:801d9830 | Constant materialization/evaluation order; one profile also changes emitted count |
| STAGE01:801e0824; STAGE0D:801da964 | Boundary/emitted instruction count from global-load ordering and register lifetime |
| STAGE03:801e33bc | Source control flow and call scheduling around advance/transition branches |
| STAGE03:801e3428; STAGE0D:801deb68 | Countdown expression and branch/delay-slot scheduling |
| STAGE03:801e8fb8 | Source control flow and register lifetime across byte conditions |
| STAGE04:801dfab8 | Fixed-point halfword width/evaluation order and scheduling |
| STAGE06:801e1af8 | Constant/table-pointer materialization and store ordering |
| STAGE07:801dd448; STAGE0D:801f3400 | Geometry-helper argument preparation/register allocation; prototype width remains unproven |
| STAGE08:801db0fc; STAGE0C:801ddeb8 | Second-argument byte-width/prototype and selector call preparation |
| STAGE08:801de6d8; STAGE0D:801ed2f8 | Source control-flow reconstruction and branch scheduling |
| STAGE0A:801dc3f0 | Constant/table-pointer materialization and state-value lifetime |
| STAGE0C:801e3a80 | Related-record structure access widths and register lifetime |

The full per-profile boundary and mismatch data remain in independent_sha_boundary_audit.csv.
