[CmdletBinding()]
param(
    [string]$CaseRoot = (Join-Path (Resolve-Path (Join-Path $PSScriptRoot '..')).Path 'cases/case-004-confirmed-account-compromise')
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
$evidence = Join-Path $CaseRoot 'evidence'
$artifacts = Join-Path $CaseRoot 'artifacts'
$after = Get-Content (Join-Path $artifacts 'after-state.json') -Raw | ConvertFrom-Json
$verification = Get-Content (Join-Path $artifacts 'verification-report.json') -Raw | ConvertFrom-Json
$manifest = Import-Csv (Join-Path $artifacts 'hash-manifest.csv')
$failures = New-Object System.Collections.Generic.List[string]

if ($verification.mode -ne 'SIMULATE') { $failures.Add('Verification mode is not SIMULATE.') }
if (-not $verification.overall_pass) { $failures.Add('Response script reported overall_pass=false.') }
if ($after.message_cluster.purge_status -ne 'complete') { $failures.Add('Message cluster is not purged.') }
if (-not $after.identity.sign_in_blocked -or $after.identity.active_sessions -ne 0 -or $after.identity.refresh_tokens -ne 0) { $failures.Add('Identity containment state is incomplete.') }
if ($after.identity.oauth_consent.granted -or -not $after.identity.oauth_consent.revoked) { $failures.Add('OAuth consent state is incomplete.') }
if ($after.mailbox.forwarding_rule.enabled -or -not $after.mailbox.forwarding_rule.removed) { $failures.Add('Mailbox forwarding state is incomplete.') }
if (-not $after.endpoint.isolated -or $after.endpoint.triage_collection -ne 'collected') { $failures.Add('Endpoint containment state is incomplete.') }

foreach ($row in $manifest) {
    $path = Join-Path $evidence $row.file
    if (-not (Test-Path -LiteralPath $path)) { $failures.Add("Missing evidence file: $($row.file)"); continue }
    $actual = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash
    if ($actual -ne $row.sha256) { $failures.Add("Hash mismatch: $($row.file)") }
}

if ($failures.Count -gt 0) {
    $failures | ForEach-Object { Write-Error $_ }
    exit 1
}

Write-Output 'CASE 004 INDEPENDENT VERIFICATION PASS'
Write-Output ("Assertions checked: {0}" -f $verification.assertions.Count)
Write-Output ("Evidence hashes checked: {0}" -f $manifest.Count)
Write-Output 'Containment state, simulation guard, and evidence integrity all verified.'
