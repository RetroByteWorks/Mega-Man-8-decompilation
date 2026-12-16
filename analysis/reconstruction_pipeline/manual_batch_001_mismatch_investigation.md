# Manual batch 001 mismatch investigation

The 11 exact canonical/raw matches were preserved. The six remaining rows
were independently compiled after source-level correction attempts; none was
forced into a match with inline assembly or register constraints.

| Function | Assembly/C finding | Decision |
| --- | --- | --- |
| `overlay:STAGE0A:801dfa74` | The C byte-counter semantics are correct. Modern GCC assigns the loaded byte to `v0`, increments in `a1`, and places the saved byte in the delay slot; the target uses `a1` then `v0`. | Defer as register allocation/scheduling-specific. |
| `main:MAIN:801174d4` | The two halfword masks and stores are correct. Modern GCC reverses the independent load/register order; the target keeps the first coordinate in `v0` and the second in `v1`. | Defer; historical profiles previously matched this source shape. |
| `main:MAIN:80104c34` | The paired `x += dx; y -= dy` update is type-correct. Modern GCC allocates the result registers in the opposite order from the target. | Defer as register-allocation-specific. |
| `main:MAIN:80104ccc` | The three-stage velocity/position update is semantically correct. Modern GCC schedules and allocates the dependent loads differently; the prior historical evidence matched in three profiles. | Defer; retain the readable C. |
| `main:MAIN:800f7ecc` | The repaired pointer/record types compile. Modern GCC tail-call optimizes `ChangeTh` and does not emit the target stack frame; the historical target saves `ra` and returns normally. | Defer as compiler ABI/tail-call scheduling-specific. |
| `main:MAIN:801189b0` | The repaired global halfword layout and call prototype compile. Modern GCC loads globals in a different order and tail-call optimizes the call; the target has a 24-byte frame. | Defer as compiler ABI/scheduling-specific. |

The raw lane is authoritative for byte evidence. The historical reports still
refer to the completed queue's earlier objects, so they do not promote the
modified manual sources until a fresh external historical recheck is run.
