# Mega Man 8 runtime research archive

This directory contains manually observed DuckStation evidence for the Mega Man 8 USA decompilation project. It is additive runtime research and does not replace the static reports under `analysis/`.

## Archive policy

- Each runtime session receives a dated section in this file.
- New observations are appended to the CSV files; prior rows are never rewritten to make later evidence fit an earlier hypothesis.
- Screenshots belong in `screenshots/`.
- Raw memory captures belong in `memory_dumps/`.
- Runtime disassembly/transcripts belong in `disassembly/`.
- Every artifact should identify whether it is a manual observation, an automated capture, a hypothesis, a discrepancy, or a rejected hypothesis.
- No original executable, overlay, Ghidra project, or emulator memory is modified by this archive workflow.

## Session: 2026-12-15 — DuckStation manual observation

Source: interactive DuckStation debugger observation. These are not automated emulator captures. No screenshot, raw memory dump, or debugger transcript was supplied with this session.

### Verified observations

- `0x801019D0` contains the expected controller-normalization instructions, including reads from `0x801B2954` and `0x801B28EC`.
- `0x801D8000` contains `0x00000006`, confirming the STAGE00 module ID in RAM.
- `0x801D81B4` contains a valid function prologue.
- The following instructions were observed at the STAGE00 frame-dispatch code:

  - `0x801D8230`: `lbu v0, 0x0(s0)`
  - `0x801D8238`: `sll v0, v0, 2`
  - `0x801D823C`: `addu v0, v0, s2`
  - `0x801D8248`: `lw v0, 0x0(v0)`
  - `0x801D8250`: `jalr ra, v0`
  - `0x801D8254`: `addu a0, s1, zero`

- While Mega Man was standing idle in gameplay, `0x801B2980` contained `0x00000000`.
- Runtime memory values were observed as:

  - `0x8015222C` = `0x005E005F`
  - `0x80152230` = `0x005F0060`
  - `0x80152234` = `0x00730073`
  - `0x80152238` = `0x00620063`

### Hypotheses retained for further testing

- The STAGE00 pool-B dispatcher still uses an indirect table or table-like structure, because the code loads a value through an address formed from `s2` and calls it with `jalr`.
- The actual table used by the dispatcher may not be `0x8015222C`; the observed values are incompatible with direct function pointers.
- `0x801B2980` may be populated only during a specific constructor path, stage transition, or active gameplay mode rather than remaining populated in every idle gameplay state.
- The candidate pool-B object may still be Mega Man's object, but constructor-time pointer capture and input-driven field changes are required to establish this.

### Discrepancies and rejected interpretations

- The prior static interpretation of `0x8015222C` as a direct function-pointer table is rejected by the observed RAM contents. The values are small data-like words and do not resemble executable addresses.
- The hypothesis that `0x801B2980` is continuously nonzero while Mega Man is standing idle is rejected for this observed state.
- The observation does not, by itself, reject the broader player-object hypothesis. It does reject treating the global as proven live ownership without observing its initialization and use in the same session.

### Open register-tracing item

The runtime initialization and current values of `s0`, `s1`, and `s2` at the STAGE00 dispatch sequence remain under investigation. Until those registers are traced, the source table address for the `lw` at `0x801D8248` and the target loaded into `v0` cannot be identified conclusively.

### Static cross-references

- [Player controller report](../../analysis/player_controller/player_controller_report.md)
- [Object ownership/lifecycle report](../../analysis/player_controller/object_ownership_lifecycle.md)
- [DuckStation debugging procedure](../../analysis/player_controller/duckstation_player_debug_procedure.md)
- [Overlay memory map](../overlay_memory_map.md)

The static reports remain preserved. This runtime session adds a correction and unresolved questions; it does not silently rewrite their historical conclusions.

## Session: 2026-12-18 — resident player-state recovery

Source: manual DuckStation observations supplied for subsystem recovery, cross-checked against the original executable and existing Ghidra C exports.
ROM and overlay: `SLUS_004.53`; resident MAIN addresses are distinguished from the loaded STAGE00 `0x801d8000` address region.
State: player execution and state-dispatch investigation.

### Verified observations

- The dedicated resident player record is `0x8015e23c`; its normalized input word is at `+0x58 = 0x8015e294`.
- `0x801019d0` normalizes controller input. Neutral is `0x0000`, right is `0x2000`, and left is `0x8000` in the observed normalized word.
- The resident callback at `0x80100e74` resolves to STAGE00 `0x801d81b4`; STAGE00 calls `0x8010bc48` at `0x801d81e4`.
- The player execution path includes `0x8010bce4` and `0x8010c1cc`. The dispatcher at `0x8010c184` reads the unsigned byte at player `+0x02`, scales it by four, and indexes the table at `0x80138914`.
- The table contains 65 executable pointers for state indices `0..64`; the next word at `0x80138a18` is `0x2b2b2b2b`, so the table boundary is established.
- `0x80110810` reads player `+0x58` and writes player `+0x25`: left clears the facing byte, right writes `0x40`, and neutral leaves it unchanged.
- Position/velocity fields used by the movement path are `+0x0c`, `+0x10`, `+0x14`, and `+0x18`.

### Static reconstruction

State `0` is an idle/neutral transition handler; state `1` is a directional walking handler; state `2` is the direct movement/integration handler and calls `0x80104c34`; state `3` is a launch/jump-like handler; state `4` is a falling/landing or recovery handler; state `5` is a timed neutral/landing transition; and state `6` is an action/collision handler with `0x1000` and `0x4000` input branches. These labels are semantic inferences, not source names. The remaining 58 entries are enumerated in `analysis/subsystem_engine_recovery_001/player_state_table.csv` and remain unassigned pending stronger evidence.

### Corrected ownership model

The earlier Pool-B player hypothesis is revised, not discarded. `0x8015e23c` is the dedicated resident player record used by the state dispatcher and input/facing helpers. The Pool-B chain through STAGE00 `0x801df5b8`, allocator `0x80105628`, and resident global `0x801b2980` remains valid as a separate object/target/lifecycle relationship. It is not evidence that `0x801b2980` is the canonical player record.

### Inferences and open questions

The state labels, the meaning of `+0x43`, `+0x5c`, `+0x66`, `+0x6d`, and `+0x8a`, and the precise shooting/damage/collision substate mapping remain static-analysis hypotheses. No additional runtime breakpoint is required for the table boundary or dispatcher identity; a future trace is only needed to resolve individual semantic labels and resident-to-overlay registration.

### Artifacts

- `analysis/subsystem_engine_recovery_001/player_state_table.csv`
- `analysis/subsystem_engine_recovery_001/player_behavior_evidence.csv`
- `analysis/subsystem_engine_recovery_001/player_structure_model.md`

## Future session template

Append a new section using this structure:

```text
## Session: YYYY-MM-DD — short description

Source: manual DuckStation observation / automated capture / other.
ROM and overlay: identify the executable, module ID, and currently loaded overlay.
State: gameplay section, player state, and breakpoint context.

### Verified observations
### Hypotheses
### Discrepancies
### Rejected hypotheses
### Open questions
### Artifacts
```
