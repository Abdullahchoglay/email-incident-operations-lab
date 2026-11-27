[CmdletBinding()]
param(
    [string]$LabRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$caseRoot = Join-Path $LabRoot 'cases/case-004-confirmed-account-compromise'
$out = Join-Path $caseRoot 'screenshots'
$artifacts = Join-Path $caseRoot 'artifacts'
New-Item -ItemType Directory -Force -Path $out | Out-Null

$fontHeader = New-Object System.Drawing.Font 'Segoe UI', 24, ([System.Drawing.FontStyle]::Bold)
$fontTitle = New-Object System.Drawing.Font 'Segoe UI', 22, ([System.Drawing.FontStyle]::Bold)
$fontBody = New-Object System.Drawing.Font 'Segoe UI', 17
$fontMono = New-Object System.Drawing.Font 'Consolas', 16
$fontSmall = New-Object System.Drawing.Font 'Segoe UI', 14
function Brush([string]$hex) { return New-Object System.Drawing.SolidBrush ([System.Drawing.ColorTranslator]::FromHtml($hex)) }
function Pen([string]$hex, [int]$width = 2) { return New-Object System.Drawing.Pen ([System.Drawing.ColorTranslator]::FromHtml($hex)), $width }
function Start-Canvas([string]$path, [string]$title, [string]$subtitle, [string]$accent = '#17324d') {
    $b=New-Object System.Drawing.Bitmap 1500,900; $g=[System.Drawing.Graphics]::FromImage($b)
    [void]$g.Clear([System.Drawing.ColorTranslator]::FromHtml('#f4f7fb'))
    [void]$g.FillRectangle((Brush '#ffffff'),28,24,1444,852); [void]$g.DrawRectangle((Pen '#b6c2d2'),28,24,1444,852)
    [void]$g.FillRectangle((Brush $accent),28,24,1444,82)
    [void]$g.DrawString('SANITIZED SYNTHETIC SCREENSHOT', $fontHeader, (Brush '#ffffff'), 58, 47)
    [void]$g.DrawString($title,$fontTitle,(Brush $accent),58,135); [void]$g.DrawString($subtitle,$fontBody,(Brush '#34495e'),58,178)
    return $b,$g
}
function Finish-Canvas($b,$g,[string]$path){[void]$g.DrawString('SIMULATION ONLY • NO CLOUD CALLS • NO REAL ACCOUNT CHANGES', $fontSmall, (Brush '#8b1e1e'),58,834);$b.Save($path,[System.Drawing.Imaging.ImageFormat]::Png);$g.Dispose();$b.Dispose()}

# 1. Operator console transcript
$b,$g=Start-Canvas (Join-Path $out 'response-console.png') 'PowerShell response console — Case 004' 'A safe, simulation-only run with explicit approval and action logging.' '#17324d'
[void]$g.FillRectangle((Brush '#101820'),70,270,1360,430)
$lines=@(
    'PS> .\\tools\\case004_response.ps1',
    'CASE 004 RESPONSE — SIMULATION COMPLETE',
    'Safety: no external API calls or real system changes.',
    '[MAIL] Purge clustered message family => completed',
    '[IDENTITY] Block sign-in and revoke sessions/tokens => completed',
    '[IDENTITY] Revoke illicit OAuth consent => completed',
    '[MAILBOX] Remove external forwarding rule => completed',
    '[ENDPOINT] Isolate host and collect triage bundle => completed',
    'Verification overall_pass = True'
)
$y=300;foreach($line in $lines){[void]$g.DrawString($line,$fontMono,(Brush ($(if($line -match 'True|completed'){'#a9e6b2'}else{'#e6eef7'}))),95,$y);$y+=42}
Finish-Canvas $b $g (Join-Path $out 'response-console.png')

# 2. Before/after controls
$b,$g=Start-Canvas (Join-Path $out 'before-after.png') 'Containment proof — before vs after' 'The response changes state in the synthetic control planes and then verifies the result.' '#5a1f2b'
[void]$g.FillRectangle((Brush '#5a1f2b'),70,255,1360,48);[void]$g.DrawString('CONTROL PLANE',$fontSmall,(Brush '#ffffff'),95,270);[void]$g.DrawString('BEFORE',$fontSmall,(Brush '#ffffff'),700,270);[void]$g.DrawString('AFTER',$fontSmall,(Brush '#ffffff'),1060,270)
$rows=@(@('Mail cluster','delivered','purged'),@('Identity sessions','3 active','0 active'),@('Refresh tokens','2 valid','0 valid'),@('OAuth consent','granted','revoked'),@('Forwarding rule','enabled','removed'),@('Endpoint','not isolated','isolated + triage'))
$y=320;foreach($row in $rows){[void]$g.DrawRectangle((Pen '#d6dee8'),70,$y,1360,58);[void]$g.DrawString($row[0],$fontBody,(Brush '#34495e'),95,$y+16);[void]$g.DrawString($row[1],$fontBody,(Brush '#8b1e1e'),700,$y+16);[void]$g.DrawString($row[2],$fontBody,(Brush '#1e6b35'),1060,$y+16);$y+=58}
Finish-Canvas $b $g (Join-Path $out 'before-after.png')

# 3. Verification and evidence integrity
$b,$g=Start-Canvas (Join-Path $out 'verification-proof.png') 'Verification proof — Case 004' 'Assertions and SHA-256 evidence manifest make the response auditable.' '#2e6f58'
$verification=Get-Content (Join-Path $artifacts 'verification-report.json') -Raw | ConvertFrom-Json
$hashCount=@(Import-Csv (Join-Path $artifacts 'hash-manifest.csv')).Count
[void]$g.FillRectangle((Brush '#d9f2df'),70,270,1360,78);[void]$g.DrawString(('overall_pass = {0}' -f $verification.overall_pass),$fontTitle,(Brush '#1e6b35'),100,294)
[void]$g.DrawString(('Assertions passed: {0}/{1}' -f @($verification.assertions | Where-Object passed).Count,$verification.assertions.Count),$fontBody,(Brush '#34495e'),100,375)
[void]$g.DrawString(('SHA-256 evidence files: {0}' -f $hashCount),$fontBody,(Brush '#34495e'),100,425)
[void]$g.DrawString('Artifacts: before-state.json • after-state.json • response-actions.json',$fontMono,(Brush '#34495e'),100,490)
[void]$g.DrawString('Proof principle: requested action ≠ completed action; verify the resulting state.',$fontBody,(Brush '#234d6f'),100,560)
Finish-Canvas $b $g (Join-Path $out 'verification-proof.png')

# 4. Control-plane map
$b,$g=Start-Canvas (Join-Path $out 'control-plane-map.png') 'Real-world control-plane map' 'The synthetic response mirrors the systems a real incident team would coordinate.' '#234d6f'
$nodes=@(@('MAIL','Message trace + purge'),@('IDENTITY','Block + revoke sessions/tokens'),@('MAILBOX','Remove forwarding / audit'),@('ENDPOINT','Isolate + collect package'),@('EVIDENCE','Hash + verify + hand off'))
$x=70
foreach($n in $nodes){[void]$g.FillRectangle((Brush '#eef4fa'),$x,330,250,150);[void]$g.DrawRectangle((Pen '#87a4bd'),$x,330,250,150);[void]$g.DrawString($n[0],$fontTitle,(Brush '#234d6f'),$x+18,352);[void]$g.DrawString($n[1],$fontSmall,(Brush '#34495e'),$x+18,415);if($x -lt 1100){[void]$g.DrawLine((Pen '#87a4bd' 3),$x+250,405,$x+275,405)};$x+=275}
Finish-Canvas $b $g (Join-Path $out 'control-plane-map.png')

Write-Output 'Rendered 4 Case 004 response screenshots.'
