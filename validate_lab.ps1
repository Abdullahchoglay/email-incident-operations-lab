[CmdletBinding()]
param(
    [string]$LabRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
)

$ErrorActionPreference = 'Stop'
$required = @(
    'README.md', 'SCOPE_AND_DONE.md', 'TRIAGE_CHECKLIST.md', 'CASE_INDEX.md', 'CASE_COMPARISON.md', 'offline-report.html',
    'ANALYST_PLAYBOOK.md', 'EXERCISES.md', 'ANSWER_KEY.md', 'ATTACK_MAPPING.md', 'DETECTION_LOGIC.md', 'PORTFOLIO_NOTES.md', 'DATA_MODEL.md',
    'BUSINESS_OPERATIONS.md', 'METRICS_AND_KPIS.md', 'CLOUD_TOOL_MAPPINGS.md', 'TABLETOP_SCENARIOS.md', 'RESEARCH_AND_BENCHMARK.md',
    'EXTENSION_SCENARIOS.md', 'CAPSTONE.md', 'PRODUCTION_MAPPING.md', 'TOOL_COMPARISON.md', 'CAPABILITY_CATALOG.md', 'DEMO_WALKTHROUGH.md', 'threat-intel/README.md', 'threat-intel/stix-bundle.json',
    'detections/README.md', 'detections/sigma/phishing_dmarc_alignment_fail.yml', 'detections/sigma/phishing_click_follow_on.yml', 'detections/sigma/oauth_consent_after_phishing.yml',
    'SCREENSHOTS.md', 'SAFETY.md', 'tools/render_sanitized_screenshots.ps1', 'tools/render_portfolio_screenshots.ps1',
    'tools/summarize_case.ps1', 'data/normalized-events.csv',
    'tools/case004_response.ps1', 'tools/verify_case004.ps1', 'tools/render_case004_screenshots.ps1', 'cases/case-004-confirmed-account-compromise/investigation.md',
    'cases/case-004-confirmed-account-compromise/screenshots/response-console.png', 'cases/case-004-confirmed-account-compromise/screenshots/before-after.png',
    'cases/case-004-confirmed-account-compromise/screenshots/verification-proof.png', 'cases/case-004-confirmed-account-compromise/screenshots/control-plane-map.png',
    'cases/case-004-confirmed-account-compromise/artifacts/response-actions.json', 'cases/case-004-confirmed-account-compromise/artifacts/verification-report.json',
    'cases/case-004-confirmed-account-compromise/artifacts/hash-manifest.csv', 'cases/case-004-confirmed-account-compromise/artifacts/operator-transcript.txt',
    'cases/case-001-legitimate-suspicious/investigation.md',
    'cases/case-002-credential-phish-no-interaction/investigation.md',
    'cases/case-003-phish-click-no-submission/investigation.md',
    'live-local/README.md', 'live-local/config.json', 'live-local/run_all.ps1', 'live-local/stop_local_services.ps1',
    'live-local/local_control_plane.py', 'live-local/seed_case004.py', 'live-local/compare_mailpit.py', 'live-local/responder.py', 'live-local/responder_py.py',
    'live-local/responder_ps.ps1', 'live-local/verify_live.py', 'live-local/render_live_screenshots.ps1',
    'live-local/baseline/case004-message.eml', 'live-local/baseline/before-state.json', 'live-local/baseline/events.jsonl',
    'live-local/runs/powershell/after-state.json', 'live-local/runs/python/after-state.json',
    'live-local/runs/powershell/response-actions.json', 'live-local/runs/python/response-actions.json',
    'live-local/runs/powershell/hash-manifest.json', 'live-local/runs/python/hash-manifest.json',
    'live-local/screenshots/01-smtp-delivery.png', 'live-local/screenshots/02-timeline.png', 'live-local/screenshots/03-state-transition.png',
    'live-local/screenshots/04-responder-parity.png', 'live-local/screenshots/05-verification.png', 'live-local/screenshots/06-mailpit-comparison.png',
    'live-local/screenshots/07-keycloak-proof.png', 'live-local/screenshots/08-velociraptor-replay.png', 'live-local/screenshots/09-cti-interoperability.png',
    'live-local/runtime/mailpit-comparison.json', 'live-local/runtime/keycloak-comparison.json', 'live-local/runtime/velociraptor-comparison.json', 'live-local/runtime/cti-interop.json',
    'OPERATIONS_BRIDGE.md', 'ROLE_SKILLS_MATRIX.md', 'OPS_OPERATOR_WALKTHROUGH.md', 'VM_LAB_BOUNDARY.md',
    'ops/README.md', 'ops/service-catalog.yml', 'ops/dependency-map.json', 'ops/alert-rules.yml', 'ops/escalation-matrix.md', 'ops/ops-dashboard.html',
    'ops/runbooks/smtp-queue-backlog.md', 'ops/runbooks/identity-service-degraded.md', 'ops/runbooks/endpoint-containment.md', 'ops/runbooks/dns-route-failure.md', 'ops/runbooks/rollback.md',
    'live-local/operations_runner.py', 'live-local/verify_operations.py', 'live-local/render_operations_screenshots.ps1', 'live-local/vm_lab_runner.py', 'live-local/verify_vm_lab.py', 'live-local/render_vm_lab_screenshots.ps1', 'live-local/runs/operations/verification-report.json', 'live-local/runs/vm-lab/verification-report.json',
    'live-local/integrations/README.md', 'live-local/integrations/keycloak_setup.py', 'live-local/integrations/velociraptor_replay.py', 'live-local/integrations/velociraptor-artifact.yaml', 'live-local/integrations/cti_interop.py',
    'live-local/integrations/misp-case003-event.json', 'live-local/integrations/opencti-case003-mapping.json', 'EXECUTION_PLAN.md', 'EVIDENCE_INDEX.md', 'RELEASE_MANIFEST.json'
)

$failures = @()
foreach ($relative in $required) {
    $path = Join-Path $LabRoot $relative
    if (-not (Test-Path -LiteralPath $path)) { $failures += "Missing: $relative" }
}

$allFiles = Get-ChildItem -LiteralPath $LabRoot -Recurse -File
$textFiles = $allFiles | Where-Object { $_.Extension -in @('.md', '.txt', '.log') -and $_.FullName -notmatch '\\live-local\\integrations\\(jdk21|keycloak)\\' }
$content = ($textFiles | ForEach-Object { Get-Content -LiteralPath $_.FullName -Raw }) -join "`n"

if ($content -notmatch 'SYNTHETIC') { $failures += 'No SYNTHETIC marker found.' }
if ($content -match '(?i)(^|[^hx])https?://') { $failures += 'Live http(s) URL found; keep links inert.' }
if ($content -notmatch 'hxxps://') { $failures += 'No inert hxxps:// URL found.' }
foreach ($domain in @('example.com', 'example.net', 'example.org')) {
    if ($content -notmatch [regex]::Escape($domain)) { $failures += "Reserved domain not found: $domain" }
}

$pngCount = @(Get-ChildItem -LiteralPath $LabRoot -Recurse -Filter '*.png' -File).Count
if ($pngCount -lt 45) { $failures += "Expected at least 45 sanitized PNG screenshots; found $pngCount." }

if ($failures.Count -gt 0) {
    $failures | ForEach-Object { Write-Error $_ }
    exit 1
}

Write-Output "PASS: $($required.Count) required paths present; synthetic markers and inert-link checks passed."
