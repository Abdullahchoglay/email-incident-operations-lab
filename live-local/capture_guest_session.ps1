param(
    [string]$VmName = 'AD-DC01',
    [string]$OutputRoot = (Join-Path $PSScriptRoot 'runs\vm-lab')
)

$ErrorActionPreference = 'Stop'
$vbox = 'C:\Program Files\Oracle\VirtualBox\VBoxManage.exe'
if (!(Test-Path -LiteralPath $vbox)) { throw "VBoxManage was not found at $vbox" }
if (!(Test-Path -LiteralPath $OutputRoot)) { New-Item -ItemType Directory -Force -Path $OutputRoot | Out-Null }

$timestamp = (Get-Date).ToUniversalTime().ToString('yyyyMMddTHHmmssZ')
$screenshot = Join-Path $OutputRoot ("guest-session-{0}.png" -f $VmName)
$metadataPath = Join-Path $OutputRoot ("guest-session-{0}.json" -f $VmName)

$info = & $vbox showvminfo $VmName --machinereadable 2>&1
if ($LASTEXITCODE -ne 0) { throw ($info -join "`n") }
$state = ($info | Select-String '^VMState=' | ForEach-Object { $_.Line -replace '^VMState="|"$','' })
$intnet = ($info | Select-String '^nic1="intnet"' | Measure-Object).Count -gt 0

if ($state -ne 'running') { throw "VM '$VmName' must be running; observed state '$state'." }
& $vbox controlvm $VmName screenshotpng $screenshot
if ($LASTEXITCODE -ne 0 -or !(Test-Path -LiteralPath $screenshot)) { throw "Guest screenshot capture failed." }
$hash = (Get-FileHash -LiteralPath $screenshot -Algorithm SHA256).Hash.ToLowerInvariant()

$metadata = [ordered]@{
    captured_utc = (Get-Date).ToUniversalTime().ToString('o')
    vm_name = $VmName
    vm_state_observed = $state
    internal_network_observed = $intnet
    screenshot = (Split-Path -Leaf $screenshot)
    sha256 = $hash
    evidence_state = 'OBSERVED_LOCAL_ACTION'
    operator_note = 'Desktop was unlocked manually by the operator. No password was captured or written to lab artifacts.'
    guest_control = 'NOT_READY_DURING_CAPTURE'
    limitation = 'No guest configuration change or account creation was performed through the host.'
}
$metadata | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $metadataPath -Encoding utf8
Write-Host ("Captured {0}; SHA256 {1}" -f $screenshot, $hash)
