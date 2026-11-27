[CmdletBinding()]
param(
    [ValidateSet('Simulate')]
    [string]$Mode = 'Simulate',
    [string]$CaseRoot = (Join-Path (Resolve-Path (Join-Path $PSScriptRoot '..')).Path 'cases/case-004-confirmed-account-compromise'),
    [string]$OutputRoot = ''
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

if ($Mode -ne 'Simulate') {
    throw 'Safety stop: this tool only supports -Mode Simulate and cannot call cloud, mail, identity, or endpoint APIs.'
}

if ([string]::IsNullOrWhiteSpace($OutputRoot)) {
    $OutputRoot = Join-Path $CaseRoot 'artifacts'
}
$evidenceRoot = Join-Path $CaseRoot 'evidence'
$statePath = Join-Path $evidenceRoot 'response-state.json'
if (-not (Test-Path -LiteralPath $statePath)) { throw "Missing synthetic response state: $statePath" }
New-Item -ItemType Directory -Force -Path $OutputRoot | Out-Null

$before = Get-Content -LiteralPath $statePath -Raw | ConvertFrom-Json
$beforePath = Join-Path $OutputRoot 'before-state.json'
$before | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath $beforePath -Encoding utf8

$after = Get-Content -LiteralPath $statePath -Raw | ConvertFrom-Json
$actionTime = '2026-11-21T10:24:00Z'
$actions = New-Object System.Collections.Generic.List[object]
$transcript = New-Object System.Collections.Generic.List[string]

function Add-ResponseAction {
    param([string]$Control, [string]$Action, [string]$Result, [string]$Evidence)
    $actions.Add([ordered]@{
        timestamp_utc = $actionTime
        control = $Control
        action = $Action
        result = $Result
        evidence = $Evidence
        mode = 'SIMULATE'
    })
    $transcript.Add(("[{0}] {1} :: {2} => {3}" -f $Control, $Action, $Result, $Evidence))
}

$transcript.Add('CASE 004 RESPONSE CONSOLE — SIMULATION ONLY')
$transcript.Add('No network calls. No cloud modules. No real account, mailbox, or endpoint changes.')
$transcript.Add(('Input: {0}' -f $statePath))
$approvalUtc = (Get-Date $before.approval.approved_at).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ssZ')
$transcript.Add(('Approval: {0} at {1}' -f $before.approval.incident_lead, $approvalUtc))

# Simulate mail cluster remediation.
$after.message_cluster.delivery_state = 'purged_or_quarantined'
$after.message_cluster.purge_status = 'complete'
Add-ResponseAction 'MAIL' 'Purge clustered message family' 'completed' '5 synthetic recipients; cluster PO-4381-REVIEW'

# Simulate identity containment.
$after.identity.account_enabled = $false
$after.identity.sign_in_blocked = $true
$after.identity.active_sessions = 0
$after.identity.refresh_tokens = 0
Add-ResponseAction 'IDENTITY' 'Block sign-in and revoke sessions/tokens' 'completed' 'finance@example.org; active_sessions=0; refresh_tokens=0'

# Simulate OAuth app-consent removal.
$after.identity.oauth_consent.granted = $false
$after.identity.oauth_consent | Add-Member -NotePropertyName revoked -NotePropertyValue $true -Force
Add-ResponseAction 'IDENTITY' 'Revoke illicit OAuth consent' 'completed' 'app-004; Mail.Read + offline_access'

# Simulate mailbox persistence removal.
$after.mailbox.forwarding_rule.enabled = $false
$after.mailbox.forwarding_rule | Add-Member -NotePropertyName removed -NotePropertyValue $true -Force
Add-ResponseAction 'MAILBOX' 'Remove external forwarding rule' 'completed' 'Invoice-Review → archive-relay.example.net'

# Simulate endpoint containment and triage collection.
$after.endpoint.isolated = $true
$after.endpoint.triage_collection = 'collected'
Add-ResponseAction 'ENDPOINT' 'Isolate host and collect triage bundle' 'completed' 'finance-ws-022.example.org; no malware execution observed'

$afterPath = Join-Path $OutputRoot 'after-state.json'
$after | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath $afterPath -Encoding utf8

$responseActions = [ordered]@{
    case_id = '004'
    mode = 'SIMULATE'
    generated_at_utc = $actionTime
    safety_note = 'Synthetic state only; no external API or system mutation occurred.'
    actions = $actions.ToArray()
}
$responseActionsPath = Join-Path $OutputRoot 'response-actions.json'
$responseActions | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath $responseActionsPath -Encoding utf8

$assertions = @(
    [ordered]@{ name = 'message_cluster_purged'; passed = ($after.message_cluster.purge_status -eq 'complete') },
    [ordered]@{ name = 'sign_in_blocked'; passed = ($after.identity.sign_in_blocked -eq $true) },
    [ordered]@{ name = 'sessions_revoked'; passed = ($after.identity.active_sessions -eq 0) },
    [ordered]@{ name = 'refresh_tokens_revoked'; passed = ($after.identity.refresh_tokens -eq 0) },
    [ordered]@{ name = 'oauth_consent_revoked'; passed = ($after.identity.oauth_consent.granted -eq $false -and $after.identity.oauth_consent.revoked -eq $true) },
    [ordered]@{ name = 'forwarding_rule_removed'; passed = ($after.mailbox.forwarding_rule.enabled -eq $false -and $after.mailbox.forwarding_rule.removed -eq $true) },
    [ordered]@{ name = 'endpoint_isolated'; passed = ($after.endpoint.isolated -eq $true) },
    [ordered]@{ name = 'triage_collected'; passed = ($after.endpoint.triage_collection -eq 'collected') }
)
$verification = [ordered]@{
    case_id = '004'
    mode = 'SIMULATE'
    verified_at_utc = $actionTime
    overall_pass = (@($assertions | Where-Object { -not $_.passed }).Count -eq 0)
    assertions = $assertions
}
$verificationPath = Join-Path $OutputRoot 'verification-report.json'
$verification | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath $verificationPath -Encoding utf8

$hashRows = New-Object System.Collections.Generic.List[object]
foreach ($file in Get-ChildItem -LiteralPath $evidenceRoot -File | Sort-Object Name) {
    $hash = Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256
    $hashRows.Add([pscustomobject]@{ file = $file.Name; sha256 = $hash.Hash; size_bytes = $file.Length })
}
$hashPath = Join-Path $OutputRoot 'hash-manifest.csv'
$hashRows | Export-Csv -LiteralPath $hashPath -NoTypeInformation -Encoding utf8

$transcript.Add(('Verification overall_pass = {0}' -f $verification.overall_pass))
$transcript.Add(('Evidence SHA-256 manifest = {0}' -f $hashPath))
$transcriptPath = Join-Path $OutputRoot 'operator-transcript.txt'
$transcript | Set-Content -LiteralPath $transcriptPath -Encoding utf8

Write-Output 'CASE 004 RESPONSE — SIMULATION COMPLETE'
Write-Output 'Safety: no external API calls or real system changes.'
Write-Output 'Actions: mail purge, identity block/session revocation, OAuth consent revocation, mailbox-rule removal, endpoint isolation/triage.'
Write-Output ('Verification overall_pass = {0}' -f $verification.overall_pass)
Write-Output ('Artifacts: {0}' -f $OutputRoot)
