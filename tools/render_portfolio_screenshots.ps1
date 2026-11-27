[CmdletBinding()]
param(
    [string]$LabRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$out = Join-Path $LabRoot 'screenshots/portfolio'
New-Item -ItemType Directory -Force -Path $out | Out-Null

$fontHeader = New-Object System.Drawing.Font 'Segoe UI', 25, ([System.Drawing.FontStyle]::Bold)
$fontTitle = New-Object System.Drawing.Font 'Segoe UI', 22, ([System.Drawing.FontStyle]::Bold)
$fontBody = New-Object System.Drawing.Font 'Segoe UI', 18
$fontMono = New-Object System.Drawing.Font 'Consolas', 17
$fontSmall = New-Object System.Drawing.Font 'Segoe UI', 15

function Brush([string]$hex) { return New-Object System.Drawing.SolidBrush ([System.Drawing.ColorTranslator]::FromHtml($hex)) }
function Pen([string]$hex, [int]$width = 2) { return New-Object System.Drawing.Pen ([System.Drawing.ColorTranslator]::FromHtml($hex)), $width }

function Start-Canvas([string]$path, [string]$title, [string]$subtitle, [string]$accent = '#234d6f') {
    $bitmap = New-Object System.Drawing.Bitmap 1500, 900
    $g = [System.Drawing.Graphics]::FromImage($bitmap)
    [void]$g.Clear([System.Drawing.ColorTranslator]::FromHtml('#f4f7fb'))
    [void]$g.FillRectangle((Brush '#ffffff'), 28, 24, 1444, 852)
    [void]$g.DrawRectangle((Pen '#b6c2d2'), 28, 24, 1444, 852)
    [void]$g.FillRectangle((Brush $accent), 28, 24, 1444, 82)
    [void]$g.DrawString('SANITIZED SYNTHETIC SCREENSHOT', $fontHeader, (Brush '#ffffff'), 58, 47)
    [void]$g.DrawString($title, $fontTitle, (Brush $accent), 58, 135)
    [void]$g.DrawString($subtitle, $fontBody, (Brush '#34495e'), 58, 178)
    return $bitmap, $g
}

function Finish-Canvas($bitmap, $g, [string]$path) {
    [void]$g.DrawString('NOT FROM A REAL SYSTEM • OFFLINE TRAINING DATA • LINKS ARE INERT', $fontSmall, (Brush '#8b1e1e'), 58, 834)
    $bitmap.Save($path, [System.Drawing.Imaging.ImageFormat]::Png)
    $g.Dispose(); $bitmap.Dispose()
}

# 1. Analyst queue
$bitmap,$g = Start-Canvas (Join-Path $out 'triage-queue.png') 'SOC intake queue' 'Three reported messages awaiting evidence-based disposition.' '#17324d'
$headers = @('Case','User interaction','Auth signal','Disposition','Priority')
$xs = @(58, 210, 480, 800, 1110)
for($i=0;$i -lt $headers.Count;$i++){ [void]$g.DrawString($headers[$i],$fontSmall,(Brush '#ffffff'),$xs[$i],235) }
[void]$g.FillRectangle((Brush '#17324d'),58,224,1320,42)
for($i=0;$i -lt $headers.Count;$i++){ [void]$g.DrawString($headers[$i],$fontSmall,(Brush '#ffffff'),$xs[$i],235) }
$rows=@(
    @('001','None observed','SPF/DKIM/DMARC pass','Close / monitor','P4'),
    @('002','None observed','SPF fail; DMARC fail','Quarantine / purge','P3'),
    @('003','Click recorded','DMARC alignment fail','Contain / investigate','P2')
)
$y=290
foreach($row in $rows){
    [void]$g.FillRectangle((Brush ($(if($row[0] -eq '003'){'#fff0c2'}else{'#ffffff'}))),58,$y,1320,62)
    [void]$g.DrawRectangle((Pen '#d6dee8'),58,$y,1320,62)
    for($i=0;$i -lt $row.Count;$i++){ [void]$g.DrawString($row[$i],$fontBody,(Brush '#34495e'),$xs[$i],$y+18) }
    $y+=62
}
[void]$g.DrawString('Decision principle: maliciousness and impact are separate axes.', $fontBody, (Brush '#234d6f'), 58, 535)
Finish-Canvas $bitmap $g (Join-Path $out 'triage-queue.png')

# 2. Authentication comparison
$bitmap,$g = Start-Canvas (Join-Path $out 'auth-comparison.png') 'Authentication comparison' 'Interpret the result and alignment; do not treat one banner as a verdict.' '#234d6f'
[void]$g.FillRectangle((Brush '#234d6f'),58,238,1320,48)
$cols=@(58,270,540,810,1080)
foreach($pair in @(@('Case','SPF'),@('Case','DKIM'),@('Case','DMARC'),@('Meaning',''))){ }
[void]$g.DrawString('Case',$fontSmall,(Brush '#ffffff'),70,252); [void]$g.DrawString('SPF',$fontSmall,(Brush '#ffffff'),300,252); [void]$g.DrawString('DKIM',$fontSmall,(Brush '#ffffff'),570,252); [void]$g.DrawString('DMARC',$fontSmall,(Brush '#ffffff'),840,252); [void]$g.DrawString('Analyst reading',$fontSmall,(Brush '#ffffff'),1110,252)
$authRows=@(
    @('001','PASS','PASS / aligned','PASS','Passes; verify business context'),
    @('002','FAIL','NONE','FAIL','Malicious; quarantine limits impact'),
    @('003','PASS','PASS / not aligned','FAIL','Auth infra passes; From still fails')
)
$y=310
foreach($row in $authRows){
    [void]$g.DrawRectangle((Pen '#d6dee8'),58,$y,1320,70)
    [void]$g.DrawString($row[0],$fontBody,(Brush '#34495e'),70,$y+20)
    [void]$g.DrawString($row[1],$fontBody,(Brush ($(if($row[1] -eq 'FAIL'){'#8b1e1e'}else{'#1e6b35'}))),300,$y+20)
    [void]$g.DrawString($row[2],$fontBody,(Brush '#34495e'),570,$y+20)
    [void]$g.DrawString($row[3],$fontBody,(Brush ($(if($row[3] -eq 'FAIL'){'#8b1e1e'}else{'#1e6b35'}))),840,$y+20)
    [void]$g.DrawString($row[4],$fontSmall,(Brush '#34495e'),1110,$y+23)
    $y+=70
}
Finish-Canvas $bitmap $g (Join-Path $out 'auth-comparison.png')

# 3. Evidence correlation chain
$bitmap,$g = Start-Canvas (Join-Path $out 'evidence-correlation.png') 'Evidence correlation chain' 'Case 003 shows how independent sources strengthen a click hypothesis.' '#2e6f58'
$nodes=@(
    @('MAIL','09:14:02','Delivered; DMARC fail'),
    @('DNS','09:16:48','Workstation queries host'),
    @('ENDPOINT','09:16:51','Browser navigation blocked'),
    @('IDENTITY','09:25:00','No matching sign-in')
)
$x=78
foreach($node in $nodes){
    [void]$g.FillRectangle((Brush '#e7f4ee'),$x,300,280,150); [void]$g.DrawRectangle((Pen '#75b798'),$x,300,280,150)
    [void]$g.DrawString($node[0],$fontTitle,(Brush '#2e6f58'),$x+20,320)
    [void]$g.DrawString($node[1],$fontMono,(Brush '#34495e'),$x+20,365)
    [void]$g.DrawString($node[2],$fontSmall,(Brush '#34495e'),$x+20,405)
    if($x -lt 900){ [void]$g.DrawLine((Pen '#75b798' 4),$x+280,375,$x+330,375); [void]$g.DrawLine((Pen '#75b798' 4),$x+320,365,$x+330,375); [void]$g.DrawLine((Pen '#75b798' 4),$x+320,385,$x+330,375) }
    $x+=350
}
[void]$g.DrawString('Observed: click / navigation.  Not observed: credential submission or sign-in.',$fontBody,(Brush '#234d6f'),78,560)
Finish-Canvas $bitmap $g (Join-Path $out 'evidence-correlation.png')

# 4. Severity matrix
$bitmap,$g = Start-Canvas (Join-Path $out 'severity-matrix.png') 'Severity decision matrix' 'Priority follows exposure and impact, not just how suspicious the message looks.' '#5a1f2b'
[void]$g.DrawRectangle((Pen '#78909c' 3),220,260,760,420)
[void]$g.DrawLine((Pen '#78909c' 2),600,260,600,680); [void]$g.DrawLine((Pen '#78909c' 2),220,470,980,470)
[void]$g.DrawString('Higher impact →',$fontBody,(Brush '#34495e'),705,700); [void]$g.DrawString('Higher maliciousness →',$fontBody,(Brush '#34495e'),38,270)
[void]$g.DrawString('P4  Case 001',$fontTitle,(Brush '#1e6b35'),270,330); [void]$g.DrawString('P3  Case 002',$fontTitle,(Brush '#8b6a00'),650,330)
[void]$g.DrawString('P2  Case 003',$fontTitle,(Brush '#8b1e1e'),270,535); [void]$g.DrawString('P1  confirmed compromise',$fontTitle,(Brush '#5a1f2b'),650,535)
[void]$g.DrawString('Benign / low exposure',$fontSmall,(Brush '#34495e'),270,390); [void]$g.DrawString('Malicious / blocked',$fontSmall,(Brush '#34495e'),650,390)
[void]$g.DrawString('Click / endpoint exposure',$fontSmall,(Brush '#34495e'),270,595); [void]$g.DrawString('Submission / sign-in',$fontSmall,(Brush '#34495e'),650,595)
Finish-Canvas $bitmap $g (Join-Path $out 'severity-matrix.png')

# 5. Workflow
$bitmap,$g = Start-Canvas (Join-Path $out 'triage-workflow.png') 'Reusable triage workflow' 'A repeatable path from report to defensible closure.' '#17324d'
$steps=@('1  PRESERVE','2  AUTHENTICATE','3  CORRELATE','4  TIMELINE','5  DECIDE','6  RESPOND')
$desc=@('message + hash','SPF / DKIM / DMARC','mail / DNS / EDR','UTC order','verdict + confidence','contain + communicate')
$x=70
for($i=0;$i -lt $steps.Count;$i++){
    [void]$g.FillRectangle((Brush '#e6eef7'),$x,330,205,140); [void]$g.DrawRectangle((Pen '#87a4bd'),$x,330,205,140)
    [void]$g.DrawString($steps[$i],$fontSmall,(Brush '#17324d'),$x+14,355); [void]$g.DrawString($desc[$i],$fontSmall,(Brush '#34495e'),$x+14,405)
    if($i -lt 5){ [void]$g.DrawLine((Pen '#87a4bd' 4),$x+205,400,$x+235,400) }
    $x+=235
}
[void]$g.DrawString('Quality gate: every conclusion names observed facts, assumptions, unknowns, and verdict-changing evidence.',$fontBody,(Brush '#234d6f'),70,570)
Finish-Canvas $bitmap $g (Join-Path $out 'triage-workflow.png')

# 6. Evidence quality board
$bitmap,$g = Start-Canvas (Join-Path $out 'evidence-quality-board.png') 'Evidence quality board' 'Make uncertainty visible instead of hiding it in a confident paragraph.' '#6f5200'
$cards=@(
    @('OBSERVED','#d9f2df','Direct artifact event','09:16:51 blocked_navigation'),
    @('ASSUMED','#fff0c2','Interpretation connecting artifacts','DNS + browser likely same click'),
    @('UNKNOWN','#ffd9d9','Not present in this window','Typing before block unknown')
)
$x=75
foreach($card in $cards){
    [void]$g.FillRectangle((Brush $card[1]),$x,300,390,210); [void]$g.DrawRectangle((Pen '#b6c2d2'),$x,300,390,210)
    [void]$g.DrawString($card[0],$fontTitle,(Brush '#34495e'),$x+22,325)
    [void]$g.DrawString($card[2],$fontBody,(Brush '#34495e'),$x+22,380)
    [void]$g.DrawString($card[3],$fontMono,(Brush '#34495e'),$x+22,445)
    $x+=450
}
Finish-Canvas $bitmap $g (Join-Path $out 'evidence-quality-board.png')

# 7. Campaign scope plan
$bitmap,$g = Start-Canvas (Join-Path $out 'campaign-scope-plan.png') 'Campaign scope plan' 'Expand carefully from one reported message without touching live infrastructure.' '#234d6f'
$scope=@(
    @('MAIL GATEWAY','Exact Message-ID • normalized subject • sender pattern','Find delivered, quarantined, and related copies'),
    @('DNS / ENDPOINT','Exact inert host • user • workstation • browser process','Find navigation, downloads, and form POSTs'),
    @('IDENTITY','Sign-in • MFA • password change • token issuance','Find possible account impact')
)
$y=275
foreach($row in $scope){
    [void]$g.FillRectangle((Brush '#eef4fa'),70,$y,1340,130); [void]$g.DrawRectangle((Pen '#b6c2d2'),70,$y,1340,130)
    [void]$g.DrawString($row[0],$fontTitle,(Brush '#234d6f'),95,$y+24)
    [void]$g.DrawString($row[1],$fontMono,(Brush '#34495e'),360,$y+30)
    [void]$g.DrawString($row[2],$fontBody,(Brush '#34495e'),360,$y+75)
    $y+=155
}
Finish-Canvas $bitmap $g (Join-Path $out 'campaign-scope-plan.png')

# 8. Executive briefing
$bitmap,$g = Start-Canvas (Join-Path $out 'executive-briefing.png') 'Executive incident briefing — Case 003' 'A concise handoff for a lead or incident commander.' '#5a1f2b'
[void]$g.FillRectangle((Brush '#fff0c2'),70,270,1330,90); [void]$g.DrawString('VERDICT  Malicious phishing attempt • click confirmed • submission not confirmed',$fontTitle,(Brush '#5a1f2b'),95,300)
$brief=@('Confidence: medium-high','Priority: P2 — contain and investigate','Observed: DMARC fail, matching DNS, blocked browser navigation','Not observed: download, form POST, identity sign-in','Next: preserve → purge → inspect endpoint → review identity telemetry')
$y=410
foreach($line in $brief){ [void]$g.DrawString($line,$fontBody,(Brush '#34495e'),95,$y); $y+=52 }
Finish-Canvas $bitmap $g (Join-Path $out 'executive-briefing.png')

# 9. Advanced extension map
$bitmap,$g = Start-Canvas (Join-Path $out 'advanced-extension-map.png') 'Advanced phishing paths' 'The same email workflow must also handle account abuse, mobile, OAuth, and finance fraud.' '#6f3b78'
$ext=@(
    @('A  COMPROMISED SENDER','Auth passes; mailbox rule + sign-in anomaly','Account compromise'),
    @('B  QR / MOBILE','No workstation click; mobile DNS event','Unmanaged-device scope'),
    @('C  OAUTH / DEVICE CODE','No password form; consent or token event','Token containment'),
    @('D  BEC / PAYMENT','No malicious URL; bank-change request','Out-of-band validation')
)
$x=70;$y=285
foreach($e in $ext){
    [void]$g.FillRectangle((Brush '#f1e7f4'),$x,$y,620,150); [void]$g.DrawRectangle((Pen '#b88ac0'),$x,$y,620,150)
    [void]$g.DrawString($e[0],$fontTitle,(Brush '#6f3b78'),$x+22,$y+22)
    [void]$g.DrawString($e[1],$fontBody,(Brush '#34495e'),$x+22,$y+68)
    [void]$g.DrawString($e[2],$fontSmall,(Brush '#34495e'),$x+22,$y+112)
    if($x -eq 70){$x=800}else{$x=70;$y+=185}
}
Finish-Canvas $bitmap $g (Join-Path $out 'advanced-extension-map.png')

# 10. STIX graph
$bitmap,$g = Start-Canvas (Join-Path $out 'stix-graph.png') 'Threat-intelligence graph' 'Synthetic STIX 2.1 export turns one case into connected, machine-readable evidence.' '#2e6f58'
$nodes=@(@('INDICATOR','login.example.org'),@('OBSERVED DATA','DNS + blocked navigation'),@('NOTE','No POST or sign-in observed'))
$x=80
foreach($n in $nodes){
    [void]$g.FillRectangle((Brush '#e7f4ee'),$x,330,350,150); [void]$g.DrawRectangle((Pen '#75b798'),$x,330,350,150)
    [void]$g.DrawString($n[0],$fontTitle,(Brush '#2e6f58'),$x+20,352); [void]$g.DrawString($n[1],$fontBody,(Brush '#34495e'),$x+20,410)
    if($x -lt 900){[void]$g.DrawLine((Pen '#75b798' 4),$x+350,405,$x+405,405)}
    $x+=460
}
Finish-Canvas $bitmap $g (Join-Path $out 'stix-graph.png')

# 11. Business operating model
$bitmap,$g = Start-Canvas (Join-Path $out 'business-operating-model.png') 'Business operating model' 'Technical findings become safe action through owners, approvals, and rollback.' '#17324d'
$roles=@('ANALYST','INCIDENT LEAD','MESSAGING','IDENTITY / EDR','BUSINESS OWNER')
$x=68
foreach($role in $roles){
    [void]$g.FillRectangle((Brush '#e6eef7'),$x,320,245,120); [void]$g.DrawRectangle((Pen '#87a4bd'),$x,320,245,120)
    [void]$g.DrawString($role,$fontSmall,(Brush '#17324d'),$x+18,350)
    if($x -lt 1100){[void]$g.DrawLine((Pen '#87a4bd' 3),$x+245,380,$x+275,380)}
    $x+=275
}
[void]$g.DrawString('Approval gate: purge / reset / revoke / isolate only after evidence, scope, owner, and rollback are recorded.',$fontBody,(Brush '#234d6f'),70,555)
Finish-Canvas $bitmap $g (Join-Path $out 'business-operating-model.png')

# 12. Sigma detection card
$bitmap,$g = Start-Canvas (Join-Path $out 'sigma-detection-card.png') 'Portable detection content' 'A rule is more useful when it states its fields, false positives, and response context.' '#234d6f'
[void]$g.FillRectangle((Brush '#eef4fa'),70,280,1340,270); [void]$g.DrawRectangle((Pen '#b6c2d2'),70,280,1340,270)
$rule=@('logsource: email / endpoint / identity','selection: delivery_state + auth_result + behavior','condition: correlate within a bounded time window','false positives: scanners, forwarding, approved apps','output: case ID, evidence, owner, response gate')
$y=315;foreach($line in $rule){[void]$g.DrawString($line,$fontMono,(Brush '#34495e'),100,$y);$y+=45}
Finish-Canvas $bitmap $g (Join-Path $out 'sigma-detection-card.png')

Write-Output 'Rendered 12 portfolio screenshots.'
