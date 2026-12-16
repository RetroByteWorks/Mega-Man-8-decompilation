# Runtime research discrepancies

This file records conflicts between manual DuckStation observations and earlier static interpretations. Entries are append-only. A discrepancy does not automatically invalidate the underlying static code; it identifies the exact claim that must be narrowed or re-tested.

## D-001 — `0x8015222C` is not a direct function-pointer table

Date: 2026-12-15  
Classification: rejected hypothesis

Earlier static notes treated `0x8015222C` as the pool-B dispatch table and therefore treated `0x80152234` as the type-2 function pointer location. Runtime values were:

```text
0x8015222C = 0x005E005F
0x80152230 = 0x005F0060
0x80152234 = 0x00730073
0x80152238 = 0x00620063
```

These are data-like values, not executable addresses. The direct function-pointer-table hypothesis is rejected.

The observed code still performs an indirect load/call sequence:

```text
0x801D8230: lbu  v0, 0x0(s0)
0x801D8238: sll  v0, v0, 2
0x801D823C: addu v0, v0, s2
0x801D8248: lw   v0, 0x0(v0)
0x801D8250: jalr ra, v0
0x801D8254: addu a0, s1, zero
```

Therefore the remaining question is not whether an indirect dispatch exists, but what runtime value is held in `s2`, how `s0` is initialized, and whether the relevant table is overlay-local, relocated, or a different resident data structure.

## D-002 — `0x801B2980` is null during idle gameplay

Date: 2026-12-15  
Classification: discrepancy; narrower hypothesis rejected

Earlier ownership research identified `0x801B2980` as a strong persistent player-object pointer because STAGE00 code writes it and resident enemy routines read it. During the observed idle gameplay state, it contained:

```text
0x801B2980 = 0x00000000
```

This rejects the narrower claim that the global is continuously nonzero whenever Mega Man is visibly idle in gameplay.

It does not reject the broader possibility that:

- the observed state is not the constructor path associated with the candidate;
- the global is cleared and repopulated around state transitions;
- a different overlay or gameplay mode owns the active player record;
- the candidate object is created only during a specific stage initialization sequence.

The required next observation is a write breakpoint on `0x801B2980` combined with a breakpoint on the candidate constructor and the active pool-B dispatch call.

## D-003 — `0x801D81B4` is valid code, but register provenance is incomplete

Date: 2026-12-15  
Classification: unresolved discrepancy

The STAGE00 entry contains a valid function prologue and the expected indirect dispatch instructions. However, the actual initialization of `s0`, `s1`, and `s2` was not captured. Consequently, the following claims remain unverified at runtime:

- `s0` is the expected pool-B base or an object-derived pointer;
- `s1` is the current pool-B record passed in `a0`;
- `s2` is `0x8015222C` or any nearby address;
- the loaded `v0` target corresponds to type `2`.

The static control-flow interpretation is preserved as historical evidence, but no runtime table address should be asserted until these register values are recorded.

## Cross-reference

The historical static conclusions remain in:

- `analysis/player_controller/player_controller_report.md`
- `analysis/player_controller/object_ownership_lifecycle.md`
- `analysis/player_controller/player_state_machine.md`

The runtime archive intentionally records the contradiction rather than silently editing those reports.
