# Automated Ghidra overlay analysis workflow

This workflow imports the 15 MM8 overlays as separate Ghidra programs in a
new project. It never opens the resident executable project and never writes
to the original BIN files.

## Authoritative configuration

The scripts use the following verified values:

```text
processor/language: MIPS:LE:32:default
load base:          0x801d8000
raw import offset:  0
module ID:          first four bytes, data only
callback audit:     0x801d9724
```

`reference/overlay_entry_points.csv` is the authoritative source for module
IDs, sizes, entry offsets, CD resource indices, and entry addresses.
`reference/overlay_function_candidates.csv` is evidence only. Its unresolved
and low-confidence rows are not automatically promoted to functions.

## Scripts

`tools/ImportMM8Overlays.java` performs the per-program setup and analysis
seeding:

- validates that the raw import begins at `0x801d8000` and has the expected
  size and module ID;
- clears the first four bytes of code and defines the module ID as a dword;
- disassembles and creates the verified resident-table entry function;
- promotes only validated direct overlay call targets to additional functions;
- resolves direct references to resident functions using
  `reference/function_classification.csv` and records them in listing comments
  and `resident_references.csv`;
- writes every unresolved direct call to `unresolved_calls.csv`;
- audits `0x801d9724` independently for the current overlay without forcing a
  speculative function definition, including when a direct call reaches that
  callback target;
- writes a per-module analysis summary.

`tools/ExportMM8Overlays.java` is a module-scoped version of the existing
`ExportMM8.java` exporter. It writes C, MIPS assembly, and
`functions.csv` below a directory named for the current overlay. Identical
runtime addresses in different overlays therefore cannot overwrite one
another.

## Windows preflight

Run this before the batch. Set `GHIDRA_HOME` to the installed Ghidra folder;
the exact version is intentionally not hard-coded.

```powershell
$ErrorActionPreference = "Stop"

$GhidraHome = $env:GHIDRA_HOME
$Root = (Get-Location).Path
$OverlayDir = $env:MM8_OVERLAY_DIR
if (-not $GhidraHome -or -not $OverlayDir) {
    throw "Set GHIDRA_HOME and MM8_OVERLAY_DIR before running this workflow"
}
$AnalyzeHeadless = Join-Path $GhidraHome "support\analyzeHeadless.bat"
$JavaHome = $env:JAVA_HOME

if (-not (Test-Path $AnalyzeHeadless)) {
    throw "Missing analyzeHeadless.bat: $AnalyzeHeadless"
}
if (-not $JavaHome -or -not (Test-Path (Join-Path $JavaHome "bin\java.exe"))) {
    throw "JAVA_HOME must point to a supported JDK"
}

& $AnalyzeHeadless -help 2>&1 | Tee-Object "$PWD\overlay_headless_help.txt"
if ($LASTEXITCODE -ne 0) { throw "Ghidra headless help failed" }

$help = Get-Content "$PWD\overlay_headless_help.txt" -Raw
foreach ($required in @("-processor", "-loader", "-loader-baseAddr", "-postScript")) {
    if ($help -notmatch [regex]::Escape($required)) {
        throw "This Ghidra version does not advertise $required"
    }
}

foreach ($requiredFile in @(
    (Join-Path $Root "tools\ImportMM8Overlays.java"),
    (Join-Path $Root "tools\ExportMM8Overlays.java"),
    (Join-Path $Root "reference\function_classification.csv"),
    (Join-Path $Root "reference\overlay_entry_points.csv"),
    (Join-Path $Root "reference\overlay_function_candidates.csv")
)) {
    if (-not (Test-Path $requiredFile)) { throw "Missing required file: $requiredFile" }
}
```

The WSL environment can inspect the Windows installation but cannot invoke
Windows executables when the WSL interoperability bridge is unavailable. In
that case, run the preflight and smoke-test blocks from Windows PowerShell.
The scripts use Ghidra 12.2-compatible `GhidraScript`, Listing,
FunctionManager, DecompInterface, and BinaryLoader APIs; the explicit
`javac` check below catches script compilation errors before import.

## Single-overlay smoke test

Do not start with all 15 files. First create a disposable project directory
and import STAGE00.BIN only:

```powershell
$Root = (Get-Location).Path
$GhidraHome = $env:GHIDRA_HOME
$AnalyzeHeadless = Join-Path $GhidraHome "support\analyzeHeadless.bat"
$ProjectDir = Join-Path $Root "ghidra-overlay-project"
$ScriptDir = Join-Path $Root "tools"
$OutputRoot = Join-Path $Root "overlay_exports"
$OverlayDir = $env:MM8_OVERLAY_DIR
$MainInventory = Join-Path $Root "reference\function_classification.csv"
$EntryCsv = Join-Path $Root "reference\overlay_entry_points.csv"
$CandidateCsv = Join-Path $Root "reference\overlay_function_candidates.csv"
$Stage00 = Join-Path $OverlayDir "STAGE00.BIN"

New-Item -ItemType Directory -Force $ProjectDir,$OutputRoot | Out-Null

# Optional explicit Java compilation check.  Headless also compiles both
# scripts when it loads them below.
$CompileDir = Join-Path $env:TEMP "mm8-overlay-script-classes"
New-Item -ItemType Directory -Force $CompileDir | Out-Null
$ApiJars = (Get-ChildItem (Join-Path $GhidraHome "Ghidra") -Recurse -Filter *.jar |
    ForEach-Object FullName) -join ";"
& (Join-Path $env:JAVA_HOME "bin\javac.exe") -cp $ApiJars -d $CompileDir `
    (Join-Path $ScriptDir "ImportMM8Overlays.java") `
    (Join-Path $ScriptDir "ExportMM8Overlays.java")
if ($LASTEXITCODE -ne 0) { throw "Ghidra script compilation failed" }

& $AnalyzeHeadless $ProjectDir "MM8-Overlay-Analysis" `
    -import $Stage00 `
    -overwrite `
    -processor "MIPS:LE:32:default" `
    -loader BinaryLoader `
    -loader-baseAddr 0x801d8000 `
    -scriptPath $ScriptDir `
    -postScript ImportMM8Overlays.java `
        moduleFile=$Stage00 `
        entryCsv=$EntryCsv `
        candidateCsv=$CandidateCsv `
        mainInventory=$MainInventory `
        outputRoot=$OutputRoot `
    -postScript ExportMM8Overlays.java `
        module=STAGE00 `
        outputRoot=$OutputRoot

if ($LASTEXITCODE -ne 0) { throw "STAGE00 smoke test failed" }
```

If the import and automatic analysis already succeeded and the project was
saved, resume that existing project with `-process`; do not reimport the BIN:

```powershell
$ErrorActionPreference = "Stop"
$Root = (Get-Location).Path
$GhidraHome = $env:GHIDRA_HOME
$AnalyzeHeadless = Join-Path $GhidraHome "support\analyzeHeadless.bat"
$ProjectDir = Join-Path $Root "ghidra-overlay-project"
$ScriptDir = Join-Path $Root "tools"
$OutputRoot = Join-Path $Root "overlay_exports"
$Stage00 = Join-Path $env:MM8_OVERLAY_DIR "STAGE00.BIN"

& $AnalyzeHeadless $ProjectDir "MM8-Overlay-Analysis" `
    -process "STAGE00.BIN" `
    -scriptPath $ScriptDir `
    -postScript ImportMM8Overlays.java `
        moduleFile $Stage00 `
        entryCsv (Join-Path $Root "reference\overlay_entry_points.csv") `
        candidateCsv (Join-Path $Root "reference\overlay_function_candidates.csv") `
        mainInventory (Join-Path $Root "reference\function_classification.csv") `
        outputRoot $OutputRoot `
    -postScript ExportMM8Overlays.java `
        module STAGE00 `
        outputRoot $OutputRoot

if ($LASTEXITCODE -ne 0) { throw "STAGE00 process smoke test failed" }
```

The automatic-analysis message at `0x801dceb8` is not evidence of a bad
import. The bytes there are `e0 ff bd 27`, which decode as little-endian MIPS
`addiu sp,sp,-0x20`, the standard function prologue. The following instructions
save registers, and the preceding function returns at `0x801dceb0`. The
reported read of `0x27bdffe0` is therefore an analyzer attempt to treat the
instruction word as a data/reference value, not a request to load overlay data
from that address.

Some older headless wrappers require script arguments after a `--` separator.
If `-help` documents that form, use the same arguments after `--`; do not
silently remove the loader options.

## Validation after the smoke test

```powershell
$Stage00Out = Join-Path $OutputRoot "STAGE00"
Test-Path (Join-Path $Stage00Out "functions.csv")
Test-Path (Join-Path $Stage00Out "callback_801d9724.csv")
Test-Path (Join-Path $Stage00Out "resident_references.csv")

$functions = @(Import-Csv (Join-Path $Stage00Out "functions.csv"))
$cFiles = @(Get-ChildItem (Join-Path $Stage00Out "c") -Filter *.c)
$asmFiles = @(Get-ChildItem (Join-Path $Stage00Out "asm") -Filter *.asm)
"Functions=$($functions.Count) C=$($cFiles.Count) ASM=$($asmFiles.Count)"
$summary = Get-Content (Join-Path $Stage00Out "analysis_summary.txt") | ConvertFrom-StringData
$exportSummary = Get-Content (Join-Path $Stage00Out "export_summary.txt") | ConvertFrom-StringData
$callback = @(Import-Csv (Join-Path $Stage00Out "callback_801d9724.csv"))
if ($summary.module_id -ne "6" -or $summary.load_base -ne "0x801d8000" -or
    $summary.entry -ne "0x801d81b4" -or $summary.module_id_data -ne "dword" -or
    $summary.entry_function -ne "801d81b4" -or $exportSummary.export_integrity -ne "PASS") {
    throw "STAGE00 validation fields failed"
}
if ($callback.address -ne "0x801d9724") { throw "Callback audit address failed" }
$failed = @($functions | Where-Object status -eq "failed").Count
if ($asmFiles.Count -ne $functions.Count -or $cFiles.Count + $failed -ne $functions.Count) {
    throw "C/assembly/function inventory counts failed"
}
Get-Content (Join-Path $Stage00Out "callback_801d9724.csv")
Get-Content (Join-Path $Stage00Out "analysis_summary.txt")
```

The smoke test must show entry `0x801d81b4`, module ID `6`, load base
`0x801d8000`, a module-specific output directory, and no change to the main
project directory.

## Complete 15-overlay batch

After the smoke test passes, run `tools\run_overlay_batch.ps1` from Windows
PowerShell. It uses a separate `ghidra-overlay-production` project and
`overlay_exports-production` output tree, invokes headless Ghidra once per
manifest row, uses the short overlay path
the external directory in `$env:MM8_OVERLAY_DIR`, verifies original BIN hashes, and
creates `overlay_analysis_summary.csv` plus a text summary. It does not touch
the successful smoke-test project or exports and never opens the resident
executable project. Existing production module directories are resumed with
`-process`; missing modules use `-import -overwrite`. Each module receives
separate stdout, stderr, combined, and warning logs, so nonfatal Java stderr
does not become a terminating PowerShell error.

To audit already-generated production outputs without launching Ghidra, use:

```powershell
& (Join-Path (Get-Location).Path "tools\run_overlay_batch.ps1") -ValidateOnly
```

Validation reads summary files literally, parses CSV files with
`Import-Csv -LiteralPath`, and regenerates the consolidated CSV/text reports.

```powershell
& (Join-Path (Get-Location).Path "tools\run_overlay_batch.ps1")
```

The runner deliberately keeps one Ghidra invocation per overlay, which gives
each overlay an independent program and prevents address collisions. The
manifest supplies the authoritative file, module ID, load base, size, and
entry mapping. The former illustrative loop is retained below for reference;
the production runner above is the only batch command intended for execution.

```powershell
$Root = (Get-Location).Path
$GhidraHome = $env:GHIDRA_HOME
$AnalyzeHeadless = Join-Path $GhidraHome "support\analyzeHeadless.bat"
$ProjectDir = Join-Path $Root "ghidra-overlay-project"
$ScriptDir = Join-Path $Root "tools"
$OutputRoot = Join-Path $Root "overlay_exports"
$OverlayDir = $env:MM8_OVERLAY_DIR
$MainInventory = Join-Path $Root "reference\function_classification.csv"
$EntryCsv = Join-Path $Root "reference\overlay_entry_points.csv"
$CandidateCsv = Join-Path $Root "reference\overlay_function_candidates.csv"
$Manifest = Import-Csv (Join-Path $Root "reference\overlay_analysis_manifest.csv")

New-Item -ItemType Directory -Force $ProjectDir,$OutputRoot | Out-Null

foreach ($row in $Manifest) {
    $file = Join-Path $OverlayDir $row.file
    $ModuleName = $row.file -replace '\.BIN$',''
    if (-not (Test-Path $file)) { throw "Missing overlay: $file" }

    & $AnalyzeHeadless $ProjectDir "MM8-Overlay-Analysis" `
        -import $file `
        -overwrite `
        -processor "MIPS:LE:32:default" `
        -loader BinaryLoader `
        -loader-baseAddr $row.load_base `
        -scriptPath $ScriptDir `
        -postScript ImportMM8Overlays.java `
            moduleFile=$file `
            entryCsv=$EntryCsv `
            candidateCsv=$CandidateCsv `
            mainInventory=$MainInventory `
            outputRoot=$OutputRoot `
        -postScript ExportMM8Overlays.java `
            module=$ModuleName `
            outputRoot=$OutputRoot

    if ($LASTEXITCODE -ne 0) {
        throw "Overlay failed: $($row.file)"
    }
}
```

If rerunning an existing project, use `-overwrite` only for the corresponding
overlay program. Do not use `-deleteProject` against the main executable
project or against a directory containing unrelated Ghidra work.

## Batch validation checks

For every manifest row, validate:

1. The imported program is separate and its only raw overlay block starts at
   `0x801d8000` with the manifest size.
2. The first four bytes are a dword equal to the manifest stage ID and are not
   part of a function body.
3. The verified entry address exists as a function and equals base plus the
   manifest code offset.
4. `functions.csv`, C output, and assembly output are all below that module’s
   directory.
5. `callback_801d9724.csv` exists for every module and reports the address;
   the callback is never promoted solely by this audit.
6. `resident_references.csv` and `unresolved_calls.csv` are present for every
   module; the latter count matches `analysis_summary.txt`.
7. `resident_references.csv` contains only addresses present in the main
   inventory.
8. The count of C and assembly files equals the function count, less any
   intentionally suppressed empty export files, and decompilation failures
   are recorded in `functions.csv`.
9. SHA-256 hashes of all original BIN files before and after the run are
   identical.

The workflow does not merge overlay programs. Equal addresses such as
`0x801d80a8` in DEMO.BIN and STAGE05.BIN are intentionally valid in separate
programs and separate output directories.
