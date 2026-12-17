# Subsystem-simple-object-008 iterative pilot 002 audit

Pilot 002 contained 18 functions across four historical profiles, for 72
objects. Independent auditing used exact `(module,address)` identity, ELF
`FUNC` boundaries, independent SHA-256 equality, and strict raw comparison
after resolving only supported MIPS relocations.

The audit covered all 72 objects. It found 12 exact raw functions and six
nonmatches under GCC 2.7.2. The other three profiles were retained as controls
and produced no raw matches. There were zero duplicate object references, zero
missing queue keys, zero SHA-256 failures, zero relocation failures, and zero
unresolved relocations.

## Reconciled exact functions

The twelve matches are:

`overlay:STAGE0D:801d9430`, `overlay:STAGE0D:801d96dc`,
`overlay:STAGE0D:801d98a4`, `overlay:STAGE0D:801da070`,
`overlay:STAGE0D:801da39c`, `overlay:STAGE0D:801da914`,
`overlay:STAGE00:801dfe58`, `overlay:STAGE01:801dc984`,
`overlay:STAGE03:801d9138`, `overlay:STAGE0A:801daae8`,
`overlay:STAGE02:801dda0c`, and `overlay:STAGE06:801e49b0`.

The six STAGE0D functions have exact 20-instruction, 80-byte boundaries and
three fully resolved relocations. The four STAGE00/STAGE01/STAGE03/STAGE0A
functions have exact 26-instruction, 112-byte boundaries and five resolved
relocations. The two remaining functions have exact 27-instruction, 112-byte
boundaries and five resolved relocations. Every exact row has zero raw word
mismatches and independent target/candidate SHA-256 validation; complete hash
and relocation details are in `independent_sha_boundary_audit.csv`.

These twelve identities were reconciled into the consolidated ledger, which
now contains 277 unique module/address identities. No duplicate identity was
added.

## Six residual nonmatches

All six residuals have exact ELF boundaries and fully resolved relocations:

| Function | Raw difference | Target word | Candidate word | Interpretation |
| --- | ---: | --- | --- | --- |
| `overlay:STAGE06:801e4354` | 1 | `0x34020004` | `0x24020004` | unsigned constant materialization (`ori` vs `addiu`) |
| `overlay:STAGE00:801da65c` | 1 | `0x244200f8` | `0x2442fff8` | unsigned byte-wrap constant (`+0xf8` vs `-8`) |
| `overlay:STAGE00:801da9b0` | 1 | `0x244200f8` | `0x2442fff8` | unsigned byte-wrap constant (`+0xf8` vs `-8`) |
| `overlay:STAGE03:801e7ae4` | 1 | `0x8463291a` | `0x8c63291a` | signed halfword global (`lh` vs `lw`) |
| `overlay:STAGE03:801db864` | 1 | `0x34050040` | `0x24050040` | unsigned constant materialization (`ori` vs `addiu`) |
| `overlay:STAGE06:801e130c` | 2 | `0x34050040`, `0x34060040` | `0x24050040`, `0x24060040` | two unsigned constant materializations |

These corrections are evidence-backed pilot hypotheses only. They were not
promoted to the reusable pattern library.

