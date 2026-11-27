$ErrorActionPreference='SilentlyContinue'
Get-Process -Name python | Where-Object {$_.Path -like '*Python312*' -and $_.CommandLine -match 'local_control_plane.py'} | Stop-Process -Force
Get-Process -Name Rnwood.Smtp4dev | Stop-Process -Force
Get-Process -Name mailpit | Stop-Process -Force
Get-CimInstance Win32_Process -Filter "Name = 'java.exe'" | Where-Object {$_.CommandLine -match 'live-local.*integrations.*keycloak' -or $_.CommandLine -match 'keycloak.*8080'} | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
Write-Output 'Stopped local Case 004 services.'
