# Subsystem simple-object 008 independent audit

The completed queue contains 42 source identities across four compiler
profiles: 168 historical objects. The audit used
`MM8_GAME_ROOT` to resolve the external read-only game inputs, then checked
module/address identity, ELF `FUNC` boundaries, independent SHA-256 values,
and strict raw bytes after supported relocations were resolved.

## Promoted matches

Both matches are under `gcc-2.7.2-psx-o2-g0`:

| Identity | Boundary | `.text` | Relocations | Target SHA-256 | Candidate SHA-256 |
|---|---:|---:|---:|---|---|
| `overlay:STAGE0D:801de654` | 24/24 | 96 | 3/3 | `f79722e366becf79fee569bec367e747333456a486a4ac1064463054d04f8da5` | `b9795712658808b34f57f7bdd40d73eab0469dcd64d3376568c25a15b477c6a7` |
| `overlay:STAGE03:801e2f14` | 24/24 | 96 | 3/3 | `e76dbced45bcd9c5cfe90bed8d0463a48bc66430fd407724205cfc61a74642f0` | `b9795712658808b34f57f7bdd40d73eab0469dcd64d3376568c25a15b477c6a7` |

Both have independent raw mismatch count zero, matching reported hashes, and
zero unresolved relocations. They were the only identities imported into the
verified ledger.

## Totals

- compiled objects audited: 168/168;
- independent raw-exact functions/objects: 2/2;
- reported raw status: 2 exact with resolved relocations, 166 nonmatching;
- identity/boundary diagnostics: 124 nonmatching profile objects;
- relocation-check diagnostics: 16 nonmatching profile objects;
- SHA-256 failures: 0;
- unresolved relocations: 0;
- duplicate object references: 0;
- missing queue keys: none.

The boundary and relocation diagnostics are retained as nonmatch evidence and
never qualify a candidate. The consolidated ledger now contains 261 unique
verified `(module,address)` identities.

## Near-match pilot basis

The preferred GCC 2.7.2 profile ranked the existing nonmatches by raw word
distance, then sequence similarity and target/candidate instruction count. The
20-source pilot selects the closest nonmatching candidates, excluding the two
promoted rows. Its mismatch analysis is
`subsystem_simple_object_008_gcc272_mismatch_analysis.csv`.
