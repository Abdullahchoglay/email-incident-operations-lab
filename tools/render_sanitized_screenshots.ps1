[CmdletBinding()]
param(
    [string]$LabRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing

function Write-Card {
    param(
        [string]$Path,
        [string]$Title,
        [string[]]$Lines,
        [string]$Banner,
        [string]$BannerColor = '#234d6f'
    )
    $bitmap = New-Object System.Drawing.Bitmap 1400, 760
    $graphics = [System.Drawing.Graphics]::FromImage($bitmap)
    $graphics.Clear([System.Drawing.ColorTranslator]::FromHtml('#f4f7fb'))
    $pen = New-Object System.Drawing.Pen ([System.Drawing.ColorTranslator]::FromHtml('#b6c2d2')), 2
    $graphics.FillRectangle([System.Drawing.Brushes]::White, 32, 28, 1336, 704)
    $graphics.DrawRectangle($pen, 32, 28, 1336, 704)
    $graphics.FillRectangle([System.Drawing.Brushes]::Black, 32, 28, 1336, 78)
    $graphics.FillRectangle((New-Object System.Drawing.SolidBrush ([System.Drawing.ColorTranslator]::FromHtml($BannerColor))), 32, 28, 1336, 78)
    $fontTitle = New-Object System.Drawing.Font 'Segoe UI', 26, ([System.Drawing.FontStyle]::Bold)
    $font = New-Object System.Drawing.Font 'Segoe UI', 22
    $fontMono = New-Object System.Drawing.Font 'Consolas', 20
    $fontSmall = New-Object System.Drawing.Font 'Segoe UI', 19, ([System.Drawing.FontStyle]::Bold)
    $graphics.DrawString('SANITIZED SYNTHETIC SCREENSHOT', $fontTitle, [System.Drawing.Brushes]::White, 66, 48)
    $graphics.DrawString($Title, $fontTitle, (New-Object System.Drawing.SolidBrush ([System.Drawing.ColorTranslator]::FromHtml($BannerColor))), 66, 140)
    $y = 205
    foreach ($line in $Lines) {
        $graphics.DrawString($line, $fontMono, (New-Object System.Drawing.SolidBrush ([System.Drawing.ColorTranslator]::FromHtml('#34495e'))), 66, $y)
        $y += 54
    }
    $graphics.FillRectangle((New-Object System.Drawing.SolidBrush ([System.Drawing.ColorTranslator]::FromHtml('#e6eef7'))), 66, 590, 1200, 58)
    $graphics.DrawString($Banner, $fontSmall, (New-Object System.Drawing.SolidBrush ([System.Drawing.ColorTranslator]::FromHtml($BannerColor))), 88, 608)
    $graphics.DrawString('NOT FROM A REAL SYSTEM • LINKS ARE INERT • TRAINING ONLY', $fontSmall, (New-Object System.Drawing.SolidBrush ([System.Drawing.ColorTranslator]::FromHtml('#8b1e1e'))), 66, 680)
    $bitmap.Save($Path, [System.Drawing.Imaging.ImageFormat]::Png)
    $graphics.Dispose(); $bitmap.Dispose()
}

Write-Card (Join-Path $LabRoot 'cases/case-001-legitimate-suspicious/screenshots/sanitized-header.png') `
    'Reported message — Case 001' `
    @('From: Vendor Billing <billing@vendor.example.com>', 'Return-Path: bounce@vendor.example.com', 'SPF PASS   |   DKIM PASS   |   DMARC PASS', 'Only the synthetic mail scanner queried the inert host.') `
    'Verdict: benign / legitimate • high confidence' '#1e6b35'

Write-Card (Join-Path $LabRoot 'cases/case-002-credential-phish-no-interaction/screenshots/sanitized-gateway.png') `
    'Mail gateway preview — Case 002' `
    @('From: PayPal Security <security@paypa1.example.net>', 'Return-Path: mailer@bulk.example.net', 'SPF FAIL   |   DKIM NONE   |   DMARC FAIL', 'QUARANTINED • no delivery or endpoint evidence') `
    'Verdict: malicious attempt • no confirmed interaction' '#8b1e1e'

Write-Card (Join-Path $LabRoot 'cases/case-003-phish-click-no-submission/screenshots/sanitized-timeline.png') `
    'Correlated timeline — Case 003' `
    @('09:14:02  Delivered; DMARC alignment failed', '09:16:48  Workstation DNS query for inert host', '09:16:51  Browser navigation blocked', '09:16:53  No download; no form POST', '09:25:00  No matching identity event') `
    'Verdict: click confirmed • submission not confirmed' '#234d6f'

Write-Output 'Rendered 3 sanitized PNG screenshots.'
