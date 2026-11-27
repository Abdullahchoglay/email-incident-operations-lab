[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][ValidatePattern('^00[1-4]$')][string]$CaseId,
    [string]$LabRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
)

$ErrorActionPreference = 'Stop'
$eventsPath = Join-Path $LabRoot 'data/normalized-events.csv'
if (-not (Test-Path -LiteralPath $eventsPath)) { throw "Missing normalized event file: $eventsPath" }

$events = Import-Csv -LiteralPath $eventsPath | Where-Object { $_.case_id -eq $CaseId } | Sort-Object timestamp_utc
if (-not $events) { throw "No events found for case $CaseId" }

Write-Output "CASE $CaseId — NORMALIZED OFFLINE TIMELINE"
Write-Output ('-' * 72)
foreach ($event in $events) {
    Write-Output ("{0}  {1,-12} {2,-20} {3} [{4}]" -f $event.timestamp_utc, $event.source, $event.event_type, $event.outcome, $event.evidence_state)
}
Write-Output ''
Write-Output 'EVENT COUNTS BY SOURCE'
$events | Group-Object source | Sort-Object Name | ForEach-Object { Write-Output ("{0,-14} {1}" -f $_.Name, $_.Count) }
