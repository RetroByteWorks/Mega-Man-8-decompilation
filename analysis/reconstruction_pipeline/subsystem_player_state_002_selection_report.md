# Player-state correction pilot 002

## Diagnosis boundary

Pilot 002 is a one-identity correction queue. It does not repeat the
unsupported literal-spelling, unsigned-literal, `-G`/optimization, or
assembler-flag experiments documented in
`docs/engine_compiler_knowledge_base.md`. The four constant-only identities
(`8010f33c`, `8010ca04`, `80110c78`, and `8010f3d0`) remain deferred: their
preferred-profile differences are `ori` versus `li`/`addiu` encodings with
otherwise supported fields, calls, boundaries, and resolved relocations.
Existing experiments show that literal spelling alone does not control this
historical encoding difference.

## Confirmed prototype evidence

`MAIN:80107204` is a collision query whose implementation returns a byte after
masking its table result with `0x3f`. Its callers independently reinforce an
unsigned-byte contract:

- `8012a5b4` masks the result with `0xff` before an unsigned comparison.
- `80119058` masks each result with `0xff` before comparing against byte state
  `0x0e`.
- `8012ad70`, `8011c390`, `80117b44`, and `80112480` use byte-range or small
  unsigned comparisons directly after the call.
- `8010c930` is the player caller whose target inserts `andi v0,v0,0xff`
  immediately after the query; its pilot-001 `int` prototype does not.

The correction therefore changes only the return declaration to
`u8 FUN_80107204(int, int)`. The argument ABI remains the existing integer
contract because a first test with `s16` parameters introduced unsupported
`lhu`/shift narrowing in the caller. No structure field, literal, compiler
flag, or global declaration is changed. This confirmed prototype benefits
`8010c930` in the current player candidate set; no other pilot-001 source
calls `80107204`.

## Attempt policy

`8010c930` had one pilot-001 attempt; this is attempt two. The source remains
in a separate correction directory and pilot-001 is untouched. A third attempt
requires a new independently supported fact. `801019d0` remains deferred with
its two recorded attempts and is not included here. The other four identities
receive no correction variant because no credible source-level hypothesis was
established.

## Diagnosis matrix

| identity | diagnosis | action |
| --- | --- | --- |
| `8010f33c` | One `ori` versus `li`/`addiu` constant encoding at the return value; prior literal/materialization experiments reject spelling-only edits. | Defer; no variant. |
| `8010ca04` | Two `ori` versus `li`/`addiu` encodings for constants `0xe` and `1`; field accesses, calls, and relocations are already supported. | Defer; no variant. |
| `80110c78` | Three small state-store constants materialize differently; target-table access and byte stores are structurally supported. | Defer; no variant. |
| `8010f3d0` | Two constant encodings plus compiler register choice; no confirmed type/layout/prototype defect. | Defer; no variant. |
| `8010c930` | Confirmed `u8` return contract for `80107204`; corrected declaration adds the target byte mask while preserving integer argument ABI. | One correction generated; modern nonmatch, historical queue prepared. |

The correction source compiles under the modern harness with the expected
`andi v0,v0,0xff` after the collision query. The broader function remains
nonmatching, so this is a diagnosis-supported attempt, not a promotion.

Modern status is one compilable nonmatch. The historical compatibility check
passes for the one-entry queue; historical execution was not performed because
the local host's old-compiler runtime is blocked, and the explicit queue was
preserved for external execution.
