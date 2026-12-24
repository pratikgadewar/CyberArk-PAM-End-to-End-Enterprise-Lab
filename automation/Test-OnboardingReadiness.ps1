<#
.SYNOPSIS
Offline, fictional privileged-account onboarding inventory validator.
.DESCRIPTION
Reviews CSV data only. No authentication, API requests, or account changes.
Ready means metadata checks passed, not that onboarding is authorized.
#>
[CmdletBinding()]
param(
    [string]$InputPath = (Join-Path $PSScriptRoot '../sample-data/onboarding-inventory.csv'),
    [string]$OutputPath = (Join-Path $PSScriptRoot '../sample-data/readiness-report.csv')
)
$ErrorActionPreference = 'Stop'
if (-not (Test-Path -LiteralPath $InputPath -PathType Leaf)) {
    throw "Input CSV not found: $InputPath"
}
if ([IO.Path]::GetFullPath($InputPath) -eq [IO.Path]::GetFullPath($OutputPath)) {
    throw 'Input and output paths must differ.'
}
$required = @('RequestId','AccountName','Target','Safe','Platform','Owner')
$allowed = @('Windows','Linux','Database')
$rows = @(Import-Csv -LiteralPath $InputPath)
if ($rows.Count -eq 0) { throw 'No inventory rows found.' }
$headers = @($rows[0].PSObject.Properties.Name)
foreach ($field in $required) {
    if ($headers -notcontains $field) { throw "Required CSV column missing: $field" }
}

# Count duplicate fictional account/target pairs (case insensitive).
$counts = @{}
foreach ($row in $rows) {
    if (-not [string]::IsNullOrWhiteSpace($row.AccountName) -and -not [string]::IsNullOrWhiteSpace($row.Target)) {
        $key = $row.AccountName.Trim() + [char]31 + $row.Target.Trim()
        if ($counts.ContainsKey($key)) { $counts[$key]++ } else { $counts[$key] = 1 }
    }
}

$report = foreach ($row in $rows) {
    $issues = @()
    foreach ($field in $required) {
        if ([string]::IsNullOrWhiteSpace([string]$row.$field)) {
            $issues += "Missing $field"
        }
    }
    if (-not [string]::IsNullOrWhiteSpace($row.Platform) -and $allowed -notcontains $row.Platform.Trim()) {
        $issues += 'Unsupported demo platform'
    }
    if (-not [string]::IsNullOrWhiteSpace($row.AccountName) -and -not [string]::IsNullOrWhiteSpace($row.Target)) {
        $key = $row.AccountName.Trim() + [char]31 + $row.Target.Trim()
        if ($counts[$key] -gt 1) { $issues += 'Duplicate account-target pair' }
    }
    [PSCustomObject]@{
        RequestId = $row.RequestId
        Status = if ($issues.Count -eq 0) { 'Ready' } else { 'Review' }
        Issues = $issues -join '; '
    }
}
$report | Export-Csv -LiteralPath $OutputPath -NoTypeInformation -Encoding UTF8
$report | Format-Table -AutoSize
Write-Host ("Reviewed {0} row(s); {1} ready, {2} need review." -f $rows.Count, @($report | Where-Object Status -eq 'Ready').Count, @($report | Where-Object Status -eq 'Review').Count)
Write-Host "Review report: $OutputPath"
