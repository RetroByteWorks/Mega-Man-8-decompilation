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
