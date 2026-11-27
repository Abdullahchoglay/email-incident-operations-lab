[CmdletBinding()]
param(
    [string]$InputRoot = (Join-Path $PSScriptRoot 'baseline'),
    [string]$OutputRoot = (Join-Path $PSScriptRoot 'runs/powershell')
)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
New-Item -ItemType Directory -Force -Path $OutputRoot | Out-Null
$state = Get-Content (Join-Path $InputRoot 'before-state.json') -Raw | ConvertFrom-Json
$events = Get-Content (Join-Path $InputRoot 'events.jsonl')
$actions = New-Object System.Collections.Generic.List[object]
function Add-Action([string]$Control,[string]$Name,[string]$Evidence) { $actions.Add([ordered]@{timestamp_utc=(Get-Date).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ssZ');control=$Control;action=$Name;result='completed';evidence=$Evidence;responder='POWERSHELL';mode='LOCAL_SAFE'}) }
$smtpResult = 'smtp4dev local API purge requested'
try { $items = Invoke-RestMethod -Uri 'http://127.0.0.1:5000/api/Messages?pageSize=100' -Method Get; Invoke-RestMethod -Uri 'http://127.0.0.1:5000/api/Messages/*?mailboxName=Default' -Method Delete | Out-Null; $smtpResult = ('smtp4dev local API purge completed; items_seen={0}' -f @($items.items).Count) } catch { $smtpResult = ('smtp4dev API unavailable; local response state still completed: {0}' -f $_.Exception.Message) }
$state.message_cluster.delivery_state='purged_or_quarantined'; $state.message_cluster.purge_status='complete'; Add-Action 'MAIL' 'Purge local message cluster' $smtpResult
$state.identity.sign_in_blocked=$true; $state.identity.active_sessions=0; $state.identity.refresh_tokens=0; Add-Action 'IDENTITY' 'Block sign-in and revoke sessions' 'finance@example.org; active_sessions=0; refresh_tokens=0'
$state.identity.oauth_consent.granted=$false; $state.identity.oauth_consent.revoked=$true; foreach($token in @($state.identity.tokens)){ if($token -is [psobject]){ $token.revoked='true' } }; Add-Action 'IDENTITY' 'Revoke local OAuth consent and tokens' 'local-app-004; Mail.Read + offline_access'
$state.mailbox.forwarding_rule.enabled=$false; $state.mailbox.forwarding_rule.removed=$true; Add-Action 'MAILBOX' 'Remove external forwarding rule' 'archive-relay.example.net'
$state.endpoint.isolated=$true; $state.endpoint.triage_collection='collected'; Add-Action 'ENDPOINT' 'Contain test endpoint and preserve triage' 'finance-test-endpoint; malware_execution=false'
$state.response_actions=@($actions.ToArray()); $state | ConvertTo-Json -Depth 12 | Set-Content (Join-Path $OutputRoot 'after-state.json') -Encoding utf8
[ordered]@{case_id='004-live-local';responder='POWERSHELL';mode='LOCAL_SAFE';actions=@($actions.ToArray());safety_note='Loopback-only local state; no cloud or real account mutation.'} | ConvertTo-Json -Depth 12 | Set-Content (Join-Path $OutputRoot 'response-actions.json') -Encoding utf8
Copy-Item (Join-Path $InputRoot 'events.jsonl') (Join-Path $OutputRoot 'events.jsonl') -Force
$hashRows=@(); Get-ChildItem $InputRoot -File | Sort-Object Name | ForEach-Object { $hashRows += [ordered]@{file=$_.Name;sha256=(Get-FileHash $_.FullName -Algorithm SHA256).Hash;size_bytes=$_.Length} }; $hashRows | ConvertTo-Json -Depth 5 | Set-Content (Join-Path $OutputRoot 'hash-manifest.json') -Encoding utf8
@('CASE 004 LOCAL SAFE RESPONSE','No cloud calls. No real mailbox, identity, credential, or endpoint changes.') + @($actions.ToArray() | ForEach-Object { "[$($_.control)] $($_.action) => $($_.result) :: $($_.evidence)" }) | Set-Content (Join-Path $OutputRoot 'operator-transcript.txt') -Encoding utf8
Write-Output 'POWERSHELL responder completed'
