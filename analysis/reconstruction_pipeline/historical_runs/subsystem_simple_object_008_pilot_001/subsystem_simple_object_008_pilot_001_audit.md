# Subsystem-simple-object-008 iterative pilot 001 audit

The completed pilot contains 20 functions across four historical profiles, for
80 historical object results. The independent audit used exact
`(module,address)` identity, ELF `FUNC` boundaries, independent SHA-256
calculation, and strict raw comparison after resolving only supported MIPS
relocations.

## Reconciled raw matches

All four matches are GCC 2.7.2 results. Each has an exact 22-instruction ELF
boundary, 96-byte `.text`, four relocations, four resolved relocations, zero
unresolved relocations, zero raw mismatches, and independent target/candidate
hash validation.

| Function | Target SHA-256 | Candidate SHA-256 |
| --- | --- | --- |
| `overlay:STAGE03:801e1e18` | `c4849f90b31d87df393c8fb46e002391892f126092dbcc01d21209cd02c8659f` | `9968d727073cbba068a8a11681d049f0c0052ce1e841f48a910cb6379bd3a3da` |
| `overlay:STAGE04:801df950` | `a350ba9f4f15de68341e9c5d1ff07134090061ad467bbb584673d6cf270b28e9` | `9968d727073cbba068a8a11681d049f0c0052ce1e841f48a910cb6379bd3a3da` |
| `overlay:STAGE04:801dfbf0` | `6c5d7de6c37893c103f79ed29d9432b018e4409c72f5098d2f5e94358590803f` | `9968d727073cbba068a8a11681d049f0c0052ce1e841f48a910cb6379bd3a3da` |
| `overlay:STAGE0D:801dd558` | `cd60dae3164ea89d6770c62de94489df6f6649449f9f859a0c84cab335ee2784` | `9968d727073cbba068a8a11681d049f0c0052ce1e841f48a910cb6379bd3a3da` |

The consolidated ledger now contains 265 rows and 265 unique module/address
identities. These four pilot identities are reconciled there; no duplicate
identity was added.

## Reuse and source-diff validation

All 80 rows reported compilation reuse. The independent reuse audit checked
the current source hash, both recursively staged local-header hashes, compiler
hash, assembler hash, maspsx hash, compiler flags, profile identity, compile
logs, assembly outputs, and object outputs. Results: 80/80 valid, zero stale
source/header/toolchain fingerprints, zero missing artifacts, and zero
dependency failures.

The four successful variants differ from their originals in exactly one
machine-code-relevant C expression:

```c
(*(code *)(&PTR_FUN_...)[index])();
```

became:

```c
PTR_FUN_...[index]();
```

The same correction applies to `PTR_LAB_...` tables. The change removes the
incorrect typed-pointer cast that caused a ten-byte index scale and lets GCC
2.7.2 emit the target word `sll ..., 0x2`. Includes and provenance comments
were changed only for isolated staging and do not alter the correction.

The pilot-001 unsigned-state, constant-materialization, and early-return
variants did not produce additional historical raw matches. They remain
readable research sources and are not promoted as reusable matching patterns.

## Pilot 002 selection

The subsystem-007 inventory contained 33 nonmatching indirect-table candidates;
23 had 1–3 GCC 2.7.2 differing words. Five of those identities were already
verified elsewhere and were excluded. The resulting pilot-002 queue contains
18 new siblings, each with one table dispatch and the proven direct-index
correction. Every member requires independent historical verification; no
result is inferred from its family.

Pilot 002 modern compilation completed for 18/18 sources with no compile or
object failures. Historical C89 compatibility, including duplicate typedef
detection, passed for 18/18. Modern and historical statuses remain separate;
the pilot has not been promoted to the verified ledger.

