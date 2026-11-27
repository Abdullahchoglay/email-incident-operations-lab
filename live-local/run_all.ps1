[CmdletBinding()]
param()
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$root = $PSScriptRoot
$python = 'C:\Users\talee\AppData\Local\Programs\Python\Python312\python.exe'
if(-not (Test-Path $python)){$python = (Get-Command python.exe -ErrorAction SilentlyContinue).Source}
if(-not (Test-Path $python)){throw 'Python 3.12 is required. Install it with winget Python.Python.3.12.'}
function Invoke-Python([string]$script,[string[]]$arguments=@()) {
    & $python (Join-Path $root $script) @arguments
    if($LASTEXITCODE -ne 0){throw "$script failed with exit code $LASTEXITCODE"}
}
$smtpExe = "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Rnwood.Smtp4dev_Microsoft.Winget.Source_8wekyb3d8bbwe\Rnwood.Smtp4dev.exe"
if(-not (Test-Path $smtpExe)){throw 'smtp4dev is required. Install it with winget Rnwood.Smtp4dev.'}
$mailpitExe = "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\axllent.mailpit_Microsoft.Winget.Source_8wekyb3d8bbwe\mailpit.exe"
if(-not (Test-Path $mailpitExe)){throw 'Mailpit is required for the reproducible comparison. Install it with winget axllent.mailpit.'}
$smtp = Get-Process -Name Rnwood.Smtp4dev -ErrorAction SilentlyContinue
if(-not $smtp){$smtp = Start-Process -FilePath $smtpExe -ArgumentList '--bindaddress=127.0.0.1 --allowremoteconnections- --smtpport=2525 --urls=http://127.0.0.1:5000 --db= --messagestokeep=100 --sessionstokeep=100' -PassThru -WindowStyle Hidden; Start-Sleep 3}
$mailpit = Get-Process -Name mailpit -ErrorAction SilentlyContinue
if(-not $mailpit){$mailpit = Start-Process -FilePath $mailpitExe -ArgumentList '--listen=127.0.0.1:8026 --smtp=127.0.0.1:1026 --database=runtime\mailpit.db --disable-version-check' -WorkingDirectory $root -PassThru -WindowStyle Hidden; Start-Sleep 2}
$control = Get-Process -Name python -ErrorAction SilentlyContinue | Where-Object {$_.Path -eq $python -and $_.CommandLine -match 'local_control_plane.py'}
if(-not $control){$control = Start-Process -FilePath $python -ArgumentList 'local_control_plane.py' -WorkingDirectory $root -PassThru -WindowStyle Hidden; Start-Sleep 2}
Invoke-Python 'seed_case004.py'
$baseline=(Join-Path $root 'baseline'); $psout=(Join-Path $root 'runs\powershell'); $pyout=(Join-Path $root 'runs\python')
Remove-Item $psout,$pyout -Recurse -Force -ErrorAction SilentlyContinue
& (Join-Path $root 'responder_ps.ps1') -InputRoot $baseline -OutputRoot $psout
if($LASTEXITCODE -ne 0){throw "responder_ps.ps1 failed with exit code $LASTEXITCODE"}
Invoke-Python 'responder_py.py'
Invoke-Python 'verify_live.py'
Invoke-Python 'compare_mailpit.py'
Invoke-Python 'operations_runner.py'
Invoke-Python 'verify_operations.py'
Invoke-Python 'vm_lab_runner.py'
Invoke-Python 'verify_vm_lab.py'
& (Join-Path $root 'render_live_screenshots.ps1')
& (Join-Path $root 'render_operations_screenshots.ps1')
$vmReport = Get-Content (Join-Path $root 'runs\vm-lab\verification-report.json') -Raw | ConvertFrom-Json
if($vmReport.status -eq 'PASS'){& (Join-Path $root 'render_vm_lab_screenshots.ps1')}
Invoke-Python 'build_release_manifest.py'
Write-Output 'LOCAL EXECUTABLE LAB COMPLETE'
Write-Output 'Services remain loopback-only for inspection; use stop_local_services.ps1 when finished.'
