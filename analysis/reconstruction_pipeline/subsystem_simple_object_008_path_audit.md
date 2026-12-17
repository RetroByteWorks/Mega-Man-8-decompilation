# Subsystem simple-object 008 path and staging audit

## Finding

The subsystem-008 historical compilation failures were not caused by the old
Desktop project path. The preserved 008 logs fail during C compilation with
redefinition diagnostics:

```text
subsystem_simple_object_008__mm8_simple_object_008_types.h:4: redefinition of `undefined1'
subsystem_simple_object_007__mm8_simple_object_007_types.h:4: `undefined1' previously declared here
```

The same pattern covers `undefined2`, `undefined4`, `undefined8`, `byte`,
`ushort`, `uint`, `ulong`, and `selector_code`. The 008 header included the
007 header and then redeclared those aliases. Subsystem-007's successful
historical logs use only its own header chain and have compile return code 0.

The old 008 queue results are preserved as historical evidence; they are
`compile-failed`/`blocked` source failures, not machine-code mismatches.

## Path audit

- `tools/reconstruct_pipeline.py`, `tools/run_historical_queue.py`,
  `tools/check_historical_compatibility.py`, and the subsystem preparation
  scripts derive the project root from `Path(__file__).resolve().parents[1]`.
- Queue and manifest source paths are repository-relative and are resolved
  against that root.
- Historical compiler and maspsx profile paths are repository-relative entries
  in `config/compiler_profiles.json`; the runner roots them dynamically.
- Compiler flags and assembler paths contain no project-root literals. The
  assembler remains the configured `mipsel-linux-gnu-as` tool lookup.
- Historical staging is under the external
  `${MM8_HISTORICAL_STAGE_ROOT:-/tmp/mm8-historical-stage}` root. The staged
  008 source now includes only the staged 006 engine header and its local 008
  header; it no longer stages subsystem-007's duplicate alias header.
- The historical preflight now reports its active project root dynamically.
  Its prior hard-coded Desktop string was metadata-only and did not select a
  compiler, assembler, source, or staging path; it has been removed.
- The local raw-input manifest previously contained the relocated Desktop
  paths. It now uses `$MM8_GAME_ROOT/SLUS_004.53` and
  `$MM8_GAME_ROOT/OVL/*.BIN`. `tools/psx_raw.py` expands that variable and
  resolves relative paths beside the manifest, so raw comparison is
  installation-independent while original game data remains external and
  read-only.

The only remaining absolute paths in generated reports are provenance and
fingerprint records from completed runs; they are not active path inputs.

## Repair and validation

1. 008's generated header and preparation script now include
   `subsystem_simple_object_006/mm8_engine_routine_types.h` directly.
2. The raw manifest and raw reader now use the environment-selected external
   input root.
3. Historical compatibility passes 42/42 sources with no findings.
4. Modern compilation still passes 42/42 sources and 42/42 objects.
5. A post-repair historical preflight staged the corrected header chain under
   `/tmp/mm8-historical-stage` with no placeholder or Desktop path, but the
   local managed environment terminated GCC 2.7.2 with SIGSYS before compile.
   That host runtime limitation is separate from the corrected source/header
   failure and is recorded in
   `historical_runs/subsystem_simple_object_008_path_repair_preflight.json`.

No verified C implementation was modified, and the original 008 historical
queue report was not overwritten.
