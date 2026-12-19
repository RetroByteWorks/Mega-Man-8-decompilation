# Switch and indirect-dispatch investigation

The filtered inventory contains 18 of the 182 recurring indexed-dispatch rows. It is a subset of the remaining eligible inventory, not the complete function inventory.

## Mechanism classification

- `direct indexed callback table`: 7 rows.
- `state-machine dispatch`: 11 rows.

18 rows expose a target table address while the candidate retains a zero-base or unresolved table representation. These are recorded as address/type evidence, not silently normalized.
Function-pointer dispatch family: 18 rows; direct indexed callback subtype: 7; state-machine-like subtype: 11.
Compiler-generated switch jump tables: 0; no target `jr` table dispatch was present in this filtered 182-row set. The observed targets use `jalr`, indicating function-pointer or callback dispatch.

The bounded pilot contains 4 candidates. Each source preserves its original file separately and changes only the table declaration/expression supported by the indexed `sll`/`lw`/`jalr` sequence.
