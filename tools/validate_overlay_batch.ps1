param()

$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $PSScriptRoot
$OutputRoot = Join-Path $Root "overlay_exports-production"
$OverlayDir = $env:MM8_OVERLAY_DIR
if (-not $OverlayDir) {
    throw "Set MM8_OVERLAY_DIR to the external OVL directory"
}
$ManifestPath = Join-Path $Root "reference\overlay_analysis_manifest.csv"
$BaselinePath = Join-Path $OutputRoot "original_binary_sha256.csv"
$SummaryCsv = Join-Path $OutputRoot "overlay_analysis_summary.csv"
$SummaryTxt = Join-Path $OutputRoot "overlay_analysis_summary.txt"

function Read-KeyValueFile([string]$Path) {
    $values = @{}
    foreach ($line in [IO.File]::ReadAllLines($Path)) {
        $separator = $line.IndexOf('=')
        if ($separator -gt 0) {
            $values[$line.Substring(0, $separator)] = $line.Substring($separator + 1)
        }
    }
    return [pscustomobject]$values
}

function Get-ModuleValidation {
    param(
        [pscustomobject]$Row,
        [string]$OutputRoot
    )

    $module = [IO.Path]::GetFileNameWithoutExtension($Row.file)
    $moduleRoot = Join-Path $OutputRoot $module
    $issues = New-Object System.Collections.Generic.List[string]
    $analysis = $null
    $export = $null
    $functions = @()
    $resident = @()
    $unresolved = @()
    $callback = @()
    $cFiles = @()
    $asmFiles = @()
    $warningCount = 0

    try {
        $analysisPath = Join-Path $moduleRoot "analysis_summary.txt"
        $exportPath = Join-Path $moduleRoot "export_summary.txt"
        $functionsPath = Join-Path $moduleRoot "functions.csv"
        $residentPath = Join-Path $moduleRoot "resident_references.csv"
        $unresolvedPath = Join-Path $moduleRoot "unresolved_calls.csv"
        $callbackPath = Join-Path $moduleRoot "callback_801d9724.csv"
        $required = @(
            $analysisPath, $exportPath, $functionsPath, $residentPath,
            $unresolvedPath, $callbackPath
        )
        foreach ($path in $required) {
            if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
                $issues.Add("missing output: $path")
            }
        }

        if ($issues.Count -eq 0) {
            $analysis = Read-KeyValueFile $analysisPath
            $export = Read-KeyValueFile $exportPath
            $functions = @(Import-Csv -LiteralPath $functionsPath)
            $resident = @(Import-Csv -LiteralPath $residentPath)
            $unresolved = @(Import-Csv -LiteralPath $unresolvedPath)
            $callback = @(Import-Csv -LiteralPath $callbackPath)
            $cFiles = @(Get-ChildItem -LiteralPath (Join-Path $moduleRoot "c") -Filter *.c -File)
            $asmFiles = @(Get-ChildItem -LiteralPath (Join-Path $moduleRoot "asm") -Filter *.asm -File)

            $warningsPath = Join-Path $moduleRoot "warnings.txt"
            if (Test-Path -LiteralPath $warningsPath -PathType Leaf) {
                $warningLines = @([IO.File]::ReadAllLines($warningsPath))
                if ($warningLines.Count -eq 1 -and
                    $warningLines[0] -eq "No warning/error lines captured.") {
                    $warningCount = 0
                } else {
                    $warningCount = $warningLines.Count
                }
            }

            if ([int]$analysis.module_id -ne [int]$Row.stage_id) {
                $issues.Add("module ID $($analysis.module_id) != $($Row.stage_id)")
            }
            if ($analysis.load_base.ToLowerInvariant() -ne $Row.load_base.ToLowerInvariant()) {
                $issues.Add("load base $($analysis.load_base) != $($Row.load_base)")
            }
            if ($analysis.entry.ToLowerInvariant() -ne $Row.entry_address.ToLowerInvariant()) {
                $issues.Add("entry $($analysis.entry) != $($Row.entry_address)")
            }
            if ($analysis.module_id_data -ne "dword") {
                $issues.Add("module ID is not dword data")
            }
            if ($analysis.entry_function.ToLowerInvariant() -ne $Row.entry_address.Substring(2).ToLowerInvariant()) {
                $issues.Add("entry is not an exact function entry")
            }
            if ($export.export_integrity -ne "PASS") {
                $issues.Add("export_integrity is not PASS")
            }

            $failedFunctions = @($functions | Where-Object { $_.status -eq "failed" }).Count
            if ($cFiles.Count -ne $functions.Count) {
                $issues.Add("C count $($cFiles.Count) != function count $($functions.Count)")
            }
            if ($asmFiles.Count -ne $functions.Count) {
                $issues.Add("ASM count $($asmFiles.Count) != function count $($functions.Count)")
            }
            if ([int]$export.functions -ne $functions.Count) {
                $issues.Add("export function count mismatch")
            }
            if ([int]$export.c_exports -ne $cFiles.Count -or
                [int]$export.asm_exports -ne $asmFiles.Count) {
                $issues.Add("export C/ASM count mismatch")
            }
            if ($failedFunctions -ne 0 -or [int]$export.decompilation_failures -ne 0) {
                $issues.Add("decompilation failures reported")
            }
            if ([int]$analysis.resident_references_resolved -ne $resident.Count) {
                $issues.Add("resident reference count mismatch")
            }
            if ([int]$analysis.unresolved_direct_call_references -ne $unresolved.Count) {
                $issues.Add("unresolved call count mismatch")
            }
            if ($callback.Count -ne 1 -or
                $callback[0].address.ToLowerInvariant() -ne $Row.callback_address.ToLowerInvariant()) {
                $issues.Add("callback audit address mismatch")
            }
        }
    } catch {
        $issues.Add($_.Exception.Message)
    }

    return [pscustomobject]@{
        module = $module
        file = $Row.file
        stage_id = if ($null -ne $analysis) { $analysis.module_id } else { $Row.stage_id }
        load_base = if ($null -ne $analysis) { $analysis.load_base } else { $Row.load_base }
        entry = if ($null -ne $analysis) { $analysis.entry } else { $Row.entry_address }
        functions = $functions.Count
        instructions = if ($null -ne $export) { $export.instructions } else { 0 }
        validated_call_targets = if ($null -ne $analysis) { $analysis.validated_overlay_call_targets_seeded } else { 0 }
        resident_references = $resident.Count
        unresolved_direct_calls = $unresolved.Count
        callback_state = if ($null -ne $analysis) { $analysis.callback_801d9724_state } else { "" }
        callback_references = if ($null -ne $analysis) { $analysis.callback_801d9724_references } else { 0 }
        c_exports = $cFiles.Count
        asm_exports = $asmFiles.Count
        decompilation_failures = if ($null -ne $export) { $export.decompilation_failures } else { 0 }
        warnings = $warningCount
        export_integrity = if ($null -ne $export) { $export.export_integrity } else { "FAIL" }
        status = if ($issues.Count -eq 0) { "PASS" } else { "FAIL" }
        error = ($issues -join "; ")
    }
}

if (-not (Test-Path -LiteralPath $ManifestPath -PathType Leaf)) {
    throw "Missing manifest: $ManifestPath"
}
if (-not (Test-Path -LiteralPath $OutputRoot -PathType Container)) {
    throw "Missing production output root: $OutputRoot"
}

$Manifest = @(Import-Csv -LiteralPath $ManifestPath)
if ($Manifest.Count -ne 15) {
    throw "Expected 15 manifest rows, found $($Manifest.Count)"
}

$Results = @($Manifest | ForEach-Object {
    Get-ModuleValidation $_ $OutputRoot
})

$baselineStatus = "UNAVAILABLE_NO_RECORDED_BASELINE"
$baselineIssues = New-Object System.Collections.Generic.List[string]
if (Test-Path -LiteralPath $BaselinePath -PathType Leaf) {
    $baselineStatus = "VERIFIED"
    $baselineRows = @(Import-Csv -LiteralPath $BaselinePath)
    foreach ($row in $Manifest) {
        $binary = Join-Path $OverlayDir $row.file
        $baseline = @($baselineRows | Where-Object { $_.file -eq $row.file })
        if ($baseline.Count -ne 1) {
            $baselineIssues.Add("baseline entry missing or duplicated: $($row.file)")
            continue
        }
        if (-not (Test-Path -LiteralPath $binary -PathType Leaf)) {
            $baselineIssues.Add("binary missing: $binary")
            continue
        }
        $currentHash = (Get-FileHash -LiteralPath $binary -Algorithm SHA256).Hash
        if ($currentHash.ToUpperInvariant() -ne $baseline[0].sha256.ToUpperInvariant()) {
            $baselineIssues.Add("binary hash mismatch: $($row.file)")
        }
    }
    if ($baselineIssues.Count -ne 0) {
        $baselineStatus = "FAILED"
    }
}

$totalFunctions = [int](($Results | Measure-Object -Property functions -Sum).Sum)
$totalC = [int](($Results | Measure-Object -Property c_exports -Sum).Sum)
$totalAsm = [int](($Results | Measure-Object -Property asm_exports -Sum).Sum)
$totalFailures = [int](($Results | Measure-Object -Property decompilation_failures -Sum).Sum)
$totalUnresolved = [int](($Results | Measure-Object -Property unresolved_direct_calls -Sum).Sum)
$totalResident = [int](($Results | Measure-Object -Property resident_references -Sum).Sum)

$globalIssues = New-Object System.Collections.Generic.List[string]
$moduleDirectories = @(Get-ChildItem -LiteralPath $OutputRoot -Directory |
    Where-Object { $_.Name -ne "logs" })
if ($moduleDirectories.Count -ne 15) {
    $globalIssues.Add("module directories=$($moduleDirectories.Count), expected 15")
}
if (@($Results | Where-Object { $_.status -ne "PASS" }).Count -ne 0) {
    $globalIssues.Add("one or more module validations failed")
}
if ($totalFunctions -ne 3905) { $globalIssues.Add("total functions=$totalFunctions, expected 3905") }
if ($totalC -ne $totalAsm) { $globalIssues.Add("C total does not match ASM total") }
if ($totalFailures -ne 0) { $globalIssues.Add("decompilation failures=$totalFailures, expected 0") }
if (@($Results | Where-Object { $_.export_integrity -ne "PASS" }).Count -ne 0) {
    $globalIssues.Add("one or more export integrity summaries failed")
}
if ($totalUnresolved -ne 381) { $globalIssues.Add("unresolved calls=$totalUnresolved, expected 381") }
if ($totalResident -ne 10400) { $globalIssues.Add("resident references=$totalResident, expected 10400") }
if ($baselineIssues.Count -ne 0) { $globalIssues.AddRange($baselineIssues) }

$Results | Export-Csv -LiteralPath $SummaryCsv -NoTypeInformation -Encoding UTF8

$summaryLines = New-Object System.Collections.Generic.List[string]
$summaryLines.Add("MM8 overlay production validation")
$summaryLines.Add("validation_only=True")
$summaryLines.Add("output_root=$OutputRoot")
$summaryLines.Add("modules=$($Results.Count)")
$summaryLines.Add("passed=$(@($Results | Where-Object status -eq 'PASS').Count)")
$summaryLines.Add("failed=$(@($Results | Where-Object status -ne 'PASS').Count)")
$summaryLines.Add("total_functions=$totalFunctions")
$summaryLines.Add("total_c_exports=$totalC")
$summaryLines.Add("total_asm_exports=$totalAsm")
$summaryLines.Add("total_decompilation_failures=$totalFailures")
$summaryLines.Add("total_unresolved_direct_calls=$totalUnresolved")
$summaryLines.Add("total_resident_references=$totalResident")
$summaryLines.Add("original_binary_sha256=$baselineStatus")
$summaryLines.Add("status=$(if ($globalIssues.Count -eq 0) { 'PASS' } else { 'FAIL' })")
$summaryLines.Add("")
foreach ($result in $Results) {
    $summaryLines.Add(("{0}: status={1}; functions={2}; c={3}; asm={4}; resident={5}; unresolved={6}; decomp_failures={7}; integrity={8}; error={9}" -f
        $result.module, $result.status, $result.functions, $result.c_exports,
        $result.asm_exports, $result.resident_references,
        $result.unresolved_direct_calls, $result.decompilation_failures,
        $result.export_integrity, $result.error))
}
if ($baselineIssues.Count -ne 0) {
    $summaryLines.Add("")
    $summaryLines.Add("baseline_issues:")
    $baselineIssues | ForEach-Object { $summaryLines.Add("- $_") }
}
if ($globalIssues.Count -ne 0) {
    $summaryLines.Add("")
    $summaryLines.Add("validation_issues:")
    $globalIssues | ForEach-Object { $summaryLines.Add("- $_") }
}
$summaryLines | Set-Content -LiteralPath $SummaryTxt -Encoding UTF8

Write-Host "Validation CSV: $SummaryCsv"
Write-Host "Validation summary: $SummaryTxt"
Write-Host "Modules=$($Results.Count) Functions=$totalFunctions C=$totalC ASM=$totalAsm Unresolved=$totalUnresolved Resident=$totalResident DecompFailures=$totalFailures"

if ($globalIssues.Count -ne 0) {
    throw ("Validation failed: " + ($globalIssues -join "; "))
}
