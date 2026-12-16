param(
    [switch]$ValidateOnly
)

$ErrorActionPreference = "Stop"

if ($ValidateOnly) {
    & (Join-Path $PSScriptRoot "validate_overlay_batch.ps1")
    exit 0
}

# Production MM8 overlay batch.  Run this from Windows PowerShell, not WSL.
# The production project/output roots are deliberately separate from the
# successful STAGE00 smoke-test project and exports.

$Root = Split-Path -Parent $PSScriptRoot
$GhidraHome = $env:GHIDRA_HOME
if (-not $GhidraHome) {
    throw "Set GHIDRA_HOME to the installed Ghidra directory"
}
$JavaHome = $env:JAVA_HOME
$AnalyzeHeadless = Join-Path $GhidraHome "support\analyzeHeadless.bat"
$ProjectDir = Join-Path $Root "ghidra-overlay-production"
$ProjectName = "MM8-Overlay-Production"
$ScriptDir = Join-Path $Root "tools"
$OutputRoot = Join-Path $Root "overlay_exports-production"
$LogRoot = Join-Path $OutputRoot "logs"
$BaselinePath = Join-Path $OutputRoot "original_binary_sha256.csv"
$OverlayDir = $env:MM8_OVERLAY_DIR
if (-not $OverlayDir) {
    throw "Set MM8_OVERLAY_DIR to the external OVL directory"
}
$ManifestPath = Join-Path $Root "reference\overlay_analysis_manifest.csv"
$EntryCsv = Join-Path $Root "reference\overlay_entry_points.csv"
$CandidateCsv = Join-Path $Root "reference\overlay_function_candidates.csv"
$MainInventory = Join-Path $Root "reference\function_classification.csv"
$ImportScript = Join-Path $ScriptDir "ImportMM8Overlays.java"
$ExportScript = Join-Path $ScriptDir "ExportMM8Overlays.java"
$SmokeProjectDir = Join-Path $Root "ghidra-overlay-project"
$SmokeOutputRoot = Join-Path $Root "overlay_exports"

function Read-KeyValueFile([string]$Path) {
    $values = @{}
    foreach ($line in [IO.File]::ReadAllLines($Path)) {
        $separator = $line.IndexOf('=')
        if ($separator -gt 0) {
            $key = $line.Substring(0, $separator)
            $value = $line.Substring($separator + 1)
            $values[$key] = $value
        }
    }
    return [pscustomobject]$values
}

function ConvertTo-CmdLineArgument([string]$Value) {
    if ($Value -notmatch '[\s"]') {
        return $Value
    }
    return '"' + $Value.Replace('"', '\"') + '"'
}

function Invoke-HeadlessProcess {
    param(
        [string[]]$CommandArgs,
        [string]$StdoutPath,
        [string]$StderrPath,
        [string]$CombinedPath
    )

    # Calling a .bat through ProcessStartInfo avoids PowerShell converting
    # native stderr lines into terminating NativeCommandError records under
    # $ErrorActionPreference = "Stop".  ExitCode remains the authoritative
    # process result; stdout and stderr are retained independently.
    $psi = New-Object System.Diagnostics.ProcessStartInfo
    $psi.FileName = $env:ComSpec
    $quotedBatch = ConvertTo-CmdLineArgument $AnalyzeHeadless
    $quotedArgs = @($CommandArgs | ForEach-Object {
        ConvertTo-CmdLineArgument ([string]$_)
    }) -join ' '
    $psi.Arguments = '/d /s /c "' + $quotedBatch + ' ' + $quotedArgs + '"'
    $psi.UseShellExecute = $false
    $psi.CreateNoWindow = $true
    $psi.RedirectStandardOutput = $true
    $psi.RedirectStandardError = $true

    $process = New-Object System.Diagnostics.Process
    $process.StartInfo = $psi
    try {
        if (-not $process.Start()) {
            throw "Could not start analyzeHeadless.bat"
        }
        $stdoutTask = $process.StandardOutput.ReadToEndAsync()
        $stderrTask = $process.StandardError.ReadToEndAsync()
        $process.WaitForExit()
        $stdout = $stdoutTask.Result
        $stderr = $stderrTask.Result
        [IO.File]::WriteAllText($StdoutPath, $stdout, [Text.Encoding]::UTF8)
        [IO.File]::WriteAllText($StderrPath, $stderr, [Text.Encoding]::UTF8)
        $combined = "----- STDOUT -----`r`n$stdout`r`n----- STDERR -----`r`n$stderr"
        [IO.File]::WriteAllText($CombinedPath, $combined, [Text.Encoding]::UTF8)
        return [pscustomobject]@{
            ExitCode = $process.ExitCode
            Stdout = $stdout
            Stderr = $stderr
            Combined = $combined
        }
    } finally {
        $process.Dispose()
    }
}

if ($ProjectDir -eq $SmokeProjectDir -or $OutputRoot -eq $SmokeOutputRoot) {
    throw "Production paths must remain separate from smoke-test paths"
}
if (-not (Test-Path $AnalyzeHeadless)) {
    throw "Missing Ghidra headless analyzer: $AnalyzeHeadless"
}
if (-not $JavaHome -or -not (Test-Path (Join-Path $JavaHome "bin\javac.exe"))) {
    throw "JAVA_HOME must point to the JDK used by Ghidra"
}
foreach ($requiredFile in @(
    $ImportScript, $ExportScript, $ManifestPath, $EntryCsv,
    $CandidateCsv, $MainInventory
)) {
    if (-not (Test-Path $requiredFile)) {
        throw "Missing required file: $requiredFile"
    }
}

$Manifest = @(Import-Csv $ManifestPath)
if ($Manifest.Count -ne 15) {
    throw "Expected 15 manifest rows, found $($Manifest.Count)"
}

New-Item -ItemType Directory -Force $ProjectDir, $OutputRoot, $LogRoot | Out-Null

# Compile both scripts before the first import.  Ghidra also compiles scripts
# when loading them, but this makes a compilation failure explicit up front.
$CompileDir = Join-Path $env:TEMP "mm8-overlay-production-classes"
New-Item -ItemType Directory -Force $CompileDir | Out-Null
$ApiJars = (Get-ChildItem (Join-Path $GhidraHome "Ghidra") -Recurse -Filter *.jar |
    ForEach-Object FullName) -join ";"
& (Join-Path $JavaHome "bin\javac.exe") -encoding UTF-8 -cp $ApiJars -d $CompileDir `
    $ImportScript $ExportScript
if ($LASTEXITCODE -ne 0) {
    throw "Ghidra overlay script compilation failed"
}

# Capture original hashes before any headless operation.  The BINs are only
# imported; they are never used as output targets.
$OriginalHashes = @{}
foreach ($row in $Manifest) {
    $file = Join-Path $OverlayDir $row.file
    if (-not (Test-Path $file)) {
        throw "Missing overlay binary: $file"
    }
    $OriginalHashes[$row.file] = (Get-FileHash -Algorithm SHA256 $file).Hash
}

if (Test-Path -LiteralPath $BaselinePath -PathType Leaf) {
    $baselineRows = @(Import-Csv -LiteralPath $BaselinePath)
    foreach ($row in $Manifest) {
        $baseline = @($baselineRows | Where-Object { $_.file -eq $row.file })
        if ($baseline.Count -ne 1 -or
            $baseline[0].sha256.ToUpperInvariant() -ne $OriginalHashes[$row.file].ToUpperInvariant()) {
            throw "Original binary does not match the recorded baseline: $($row.file)"
        }
    }
} else {
    $Manifest | ForEach-Object {
        [pscustomobject]@{
            file = $_.file
            sha256 = $OriginalHashes[$_.file]
        }
    } | Export-Csv -LiteralPath $BaselinePath -NoTypeInformation -Encoding UTF8
}

$Results = New-Object System.Collections.Generic.List[object]
$BatchFailures = New-Object System.Collections.Generic.List[string]

foreach ($row in $Manifest) {
    $module = [IO.Path]::GetFileNameWithoutExtension($row.file)
    $file = Join-Path $OverlayDir $row.file
    $moduleRoot = Join-Path $OutputRoot $module
    $stdoutFile = Join-Path $LogRoot ($module + ".stdout.log")
    $stderrFile = Join-Path $LogRoot ($module + ".stderr.log")
    $logFile = Join-Path $LogRoot ($module + ".headless.log")
    $warningFile = Join-Path $moduleRoot "warnings.txt"
    $warningLines = @()
    $mode = "not-started"

    Write-Host "=== $module ($($row.file)) ==="
    try {
        # Existing module output means the saved production program can be
        # resumed with -process.  A missing module output is imported with
        # -overwrite, which replaces the same program name rather than adding
        # a duplicate program.
        if (Test-Path $moduleRoot) {
            $commandArgs = @(
                $ProjectDir, $ProjectName,
                '-process', $row.file,
                '-scriptPath', $ScriptDir,
                '-postScript', 'ImportMM8Overlays.java',
                'moduleFile', $file,
                'entryCsv', $EntryCsv,
                'candidateCsv', $CandidateCsv,
                'mainInventory', $MainInventory,
                'outputRoot', $OutputRoot,
                '-postScript', 'ExportMM8Overlays.java',
                'module', $module,
                'outputRoot', $OutputRoot
            )
            $mode = 'process'
        } else {
            $commandArgs = @(
                $ProjectDir, $ProjectName,
                '-import', $file,
                '-overwrite',
                '-processor', 'MIPS:LE:32:default',
                '-loader', 'BinaryLoader',
                '-loader-baseAddr', $row.load_base,
                '-loader-fileOffset', $row.raw_import_offset,
                '-scriptPath', $ScriptDir,
                '-postScript', 'ImportMM8Overlays.java',
                'moduleFile', $file,
                'entryCsv', $EntryCsv,
                'candidateCsv', $CandidateCsv,
                'mainInventory', $MainInventory,
                'outputRoot', $OutputRoot,
                '-postScript', 'ExportMM8Overlays.java',
                'module', $module,
                'outputRoot', $OutputRoot
            )
            $mode = 'import'
        }

        $execution = Invoke-HeadlessProcess $commandArgs $stdoutFile $stderrFile $logFile
        if ($execution.ExitCode -ne 0 -and $mode -eq 'process' -and
            $execution.Combined -match '(?i)(no program.*found|program.*not found|could not find.*program|program.*does not exist)') {
            # A stale output directory can outlive an unsaved program.  In
            # that specific case, replace the same program name by importing
            # with -overwrite; do not recover from script/analyzer errors.
            Write-Warning "$module saved program was not found; retrying with -import -overwrite"
            $commandArgs = @(
                $ProjectDir, $ProjectName,
                '-import', $file,
                '-overwrite',
                '-processor', 'MIPS:LE:32:default',
                '-loader', 'BinaryLoader',
                '-loader-baseAddr', $row.load_base,
                '-loader-fileOffset', $row.raw_import_offset,
                '-scriptPath', $ScriptDir,
                '-postScript', 'ImportMM8Overlays.java',
                'moduleFile', $file,
                'entryCsv', $EntryCsv,
                'candidateCsv', $CandidateCsv,
                'mainInventory', $MainInventory,
                'outputRoot', $OutputRoot,
                '-postScript', 'ExportMM8Overlays.java',
                'module', $module,
                'outputRoot', $OutputRoot
            )
            $mode = 'import-recovery'
            $execution = Invoke-HeadlessProcess $commandArgs $stdoutFile $stderrFile $logFile
        }
        $allOutput = @($execution.Stdout -split "`r?`n") +
            @($execution.Stderr -split "`r?`n")
        $allOutput | Where-Object { $_.Length -gt 0 } | Write-Host
        if ($execution.ExitCode -ne 0) {
            throw "Headless analyzer exited with code $($execution.ExitCode) during $mode"
        }

        $warningLines = @($allOutput | Where-Object {
            "$_" -match '(?i)\bwarning\b|\berror\b'
        })
        if ($warningLines.Count -eq 0) {
            "No warning/error lines captured." | Set-Content -Encoding UTF8 $warningFile
        } else {
            $warningLines | Set-Content -Encoding UTF8 $warningFile
        }

        $analysisPath = Join-Path $moduleRoot "analysis_summary.txt"
        $exportPath = Join-Path $moduleRoot "export_summary.txt"
        $functionsPath = Join-Path $moduleRoot "functions.csv"
        $residentPath = Join-Path $moduleRoot "resident_references.csv"
        $unresolvedPath = Join-Path $moduleRoot "unresolved_calls.csv"
        $callbackPath = Join-Path $moduleRoot "callback_801d9724.csv"
        foreach ($requiredOutput in @(
            $analysisPath, $exportPath, $functionsPath, $residentPath,
            $unresolvedPath, $callbackPath
        )) {
            if (-not (Test-Path $requiredOutput)) {
                throw "Missing module output: $requiredOutput"
            }
        }

        $analysis = Read-KeyValueFile $analysisPath
        $export = Read-KeyValueFile $exportPath
        $functions = @(Import-Csv $functionsPath)
        $resident = @(Import-Csv $residentPath)
        $unresolved = @(Import-Csv $unresolvedPath)
        $callback = @(Import-Csv $callbackPath)
        $cFiles = @(Get-ChildItem (Join-Path $moduleRoot "c") -Filter *.c)
        $asmFiles = @(Get-ChildItem (Join-Path $moduleRoot "asm") -Filter *.asm)
        $failed = @($functions | Where-Object status -eq "failed").Count

        if ([int]$analysis.module_id -ne [int]$row.stage_id) {
            throw "Module ID mismatch: $($analysis.module_id) != $($row.stage_id)"
        }
        if ($analysis.load_base.ToLower() -ne $row.load_base.ToLower()) {
            throw "Load base mismatch: $($analysis.load_base) != $($row.load_base)"
        }
        if ($analysis.entry.ToLower() -ne $row.entry_address.ToLower()) {
            throw "Entry mismatch: $($analysis.entry) != $($row.entry_address)"
        }
        if ($analysis.module_id_data -ne "dword") {
            throw "Module ID is not recorded as dword data"
        }
        if ($analysis.entry_function.ToLower() -ne $row.entry_address.Substring(2).ToLower()) {
            throw "Entry was not recognized as an exact function entry"
        }
        if ($export.export_integrity -ne "PASS") {
            throw "Exporter reported integrity failure"
        }
        if ($asmFiles.Count -ne $functions.Count -or
            $cFiles.Count + $failed -ne $functions.Count) {
            throw "C/ASM/function inventory count mismatch"
        }
        if ([int]$analysis.unresolved_direct_call_references -ne $unresolved.Count) {
            throw "Unresolved call report count mismatch"
        }
        if ($callback.Count -ne 1 -or
            $callback[0].address.ToLower() -ne $row.callback_address.ToLower()) {
            throw "Callback audit target mismatch"
        }

        $Results.Add([pscustomobject]@{
            module = $module
            file = $row.file
            mode = $mode
            stage_id = $analysis.module_id
            load_base = $analysis.load_base
            entry = $analysis.entry
            functions = $functions.Count
            instructions = $export.instructions
            validated_call_targets = $analysis.validated_overlay_call_targets_seeded
            resident_references = $analysis.resident_references_resolved
            unresolved_direct_calls = $analysis.unresolved_direct_call_references
            callback_state = $analysis.callback_801d9724_state
            callback_references = $analysis.callback_801d9724_references
            c_exports = $export.c_exports
            asm_exports = $export.asm_exports
            decompilation_failures = $export.decompilation_failures
            warnings = $warningLines.Count
            export_integrity = $export.export_integrity
            status = "PASS"
            error = ""
        })
        Write-Host "$module PASS: functions=$($functions.Count), unresolved=$($unresolved.Count), warnings=$($warningLines.Count)"
    } catch {
        $message = $_.Exception.Message
        $BatchFailures.Add($module)
        $Results.Add([pscustomobject]@{
            module = $module
            file = $row.file
            mode = $mode
            stage_id = $row.stage_id
            load_base = $row.load_base
            entry = $row.entry_address
            functions = ""
            instructions = ""
            validated_call_targets = ""
            resident_references = ""
            unresolved_direct_calls = ""
            callback_state = ""
            callback_references = ""
            c_exports = ""
            asm_exports = ""
            decompilation_failures = ""
            warnings = $warningLines.Count
            export_integrity = "FAIL"
            status = "FAIL"
            error = $message
        })
        Write-Warning "$module FAILED: $message"
    }
}

# Verify that every source BIN is byte-for-byte unchanged.
foreach ($row in $Manifest) {
    $file = Join-Path $OverlayDir $row.file
    $after = (Get-FileHash -Algorithm SHA256 $file).Hash
    if ($after -ne $OriginalHashes[$row.file]) {
        throw "Original binary changed: $file"
    }
}

$SummaryCsv = Join-Path $OutputRoot "overlay_analysis_summary.csv"
$SummaryTxt = Join-Path $OutputRoot "overlay_analysis_summary.txt"
$Results | Export-Csv -NoTypeInformation -Encoding UTF8 $SummaryCsv

$summaryLines = New-Object System.Collections.Generic.List[string]
$summaryLines.Add("MM8 overlay production analysis")
$summaryLines.Add("project=$ProjectName")
$summaryLines.Add("project_directory=$ProjectDir")
$summaryLines.Add("output_root=$OutputRoot")
$summaryLines.Add("overlays=$($Manifest.Count)")
$summaryLines.Add("passed=$($Results | Where-Object status -eq 'PASS' | Measure-Object | Select-Object -ExpandProperty Count)")
$summaryLines.Add("failed=$($BatchFailures.Count)")
$summaryLines.Add("original_binary_hashes_verified=True")
$summaryLines.Add("")
$Results | ForEach-Object {
    $summaryLines.Add(("{0}: status={1}; functions={2}; c={3}; asm={4}; unresolved={5}; warnings={6}; integrity={7}" -f
        $_.module, $_.status, $_.functions, $_.c_exports, $_.asm_exports,
        $_.unresolved_direct_calls, $_.warnings, $_.export_integrity))
}
$summaryLines | Set-Content -Encoding UTF8 $SummaryTxt

Write-Host ""
Write-Host "Consolidated CSV: $SummaryCsv"
Write-Host "Consolidated summary: $SummaryTxt"
if ($BatchFailures.Count -ne 0) {
    throw "Production batch completed with failures: $($BatchFailures -join ', ')"
}
Write-Host "All 15 overlays passed validation."
