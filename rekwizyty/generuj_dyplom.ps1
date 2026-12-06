# REBIRTH - dyplom "Zloty Medal Ocalenia" z urwanym nazwiskiem (rekwizyt do druku, A5 poziomo)
# Fikcyjna instytucja (Rada Ocalenia Ludzkosci). Widac tylko "dr hab.", imie i nazwisko urwane (bez inicjalu - uniwersalnie, decyzja 2026-12-06).
# Ukryta wskazowka do daty: "13 czerwca 2041 - w piata rocznice wybuchu Wielkiej Zarazy".
# Uruchom:  powershell -ExecutionPolicy Bypass -File rekwizyty\generuj_dyplom.ps1
# Do druku (caly, bez rozdarcia, 2x rozdzielczosc, bez podpisow - podpisy recznie, rog przypala sie samemu):
#   powershell -ExecutionPolicy Bypass -File rekwizyty\generuj_dyplom.ps1 -DoDruku -OutDir rekwizyty   -> rekwizyty\dyplom-druk.png

# Wynik w docs/ar: dyplom.png (do druku i znacznik AR, urwany zaraz za 'dr hab.'),
# dyplom-pelny.png (bez rozdarcia, do odbudowy w AR) i dyplom.json (rozdarcie + miejsce na resztę nazwiska).
# Pelne imie i nazwisko NIE sa w plikach (repo publiczne) - AR dopisuje je z panelu (Fabula -> na dyplomie).
param([string]$OutDir = (Join-Path $PSScriptRoot '../docs/ar'), [string]$Imie = '', [string]$Nazwisko = '', [int]$RokZarazy = 2036, [switch]$DoDruku)
# RokZarazy = rok gry + 10 (fabula: paczka trafila 10 lat przed zaraza). Dyplom: 5. rocznica, antidotum ANT-rr.
$RokDyplomu = $RokZarazy + 5; $Ant = 'ANT-' + ('{0:D2}' -f ($RokZarazy % 100))
Add-Type -AssemblyName System.Drawing
$PW = 1400; $PH = 990
$rnd = New-Object System.Random 2041
function Get-Rnd([double]$a, [double]$b) { $a + ($b - $a) * $rnd.NextDouble() }
function Get-Clr($a, $r, $gg, $b) { [System.Drawing.Color]::FromArgb([int]$a, [int]$r, [int]$gg, [int]$b) }
function New-Brush($a, $r, $gg, $b) { New-Object System.Drawing.SolidBrush (Get-Clr $a $r $gg $b) }
function New-Pen($a, $r, $gg, $b, $wd) { $p = New-Object System.Drawing.Pen (Get-Clr $a $r $gg $b), $wd; $p.LineJoin = 'Round'; $p.StartCap = 'Round'; $p.EndCap = 'Round'; $p }
function PF($x, $y) { New-Object System.Drawing.PointF ([float]$x), ([float]$y) }
function New-Font($name, $size, $style) { New-Object System.Drawing.Font $name, $size, ([System.Drawing.FontStyle]$style), ([System.Drawing.GraphicsUnit]::Pixel) }

$Skala = if ($DoDruku) { 2 } else { 1 }
$bmp = New-Object System.Drawing.Bitmap ($PW * $Skala), ($PH * $Skala)
$g = [System.Drawing.Graphics]::FromImage($bmp)
if ($DoDruku) { $g.ScaleTransform(2, 2) }
$g.SmoothingMode = 'AntiAlias'; $g.TextRenderingHint = 'AntiAlias'
$g.Clear((Get-Clr 255 243 235 214))

# faktura papieru, plamy, zagiecie
for ($i = 0; $i -lt 28; $i++) { $s = Get-Rnd 40 200; $g.FillEllipse((New-Brush (Get-Rnd 8 22) (Get-Rnd 150 190) (Get-Rnd 120 150) (Get-Rnd 70 100)), [float](Get-Rnd -40 $PW), [float](Get-Rnd -40 $PH), [float]$s, [float]($s * (Get-Rnd 0.5 1.3))) }
for ($i = 0; $i -lt 7000; $i++) { $s = Get-Rnd 0.8 2.6; $g.FillEllipse((New-Brush (Get-Rnd 20 90) (Get-Rnd 80 130) (Get-Rnd 60 100) (Get-Rnd 30 60)), [float](Get-Rnd 0 $PW), [float](Get-Rnd 0 $PH), [float]$s, [float]$s) }
for ($i = 0; $i -lt 300; $i++) { $x = Get-Rnd 0 $PW; $y = Get-Rnd 0 $PH; $a = Get-Rnd 0 6.283; $l = Get-Rnd 5 22; $g.DrawLine((New-Pen (Get-Rnd 15 45) 110 80 50 1), [float]$x, [float]$y, [float]($x + $l * [Math]::Cos($a)), [float]($y + $l * [Math]::Sin($a))) }
$g.DrawLine((New-Pen 40 120 95 60 3), 0, 495, $PW, 497); $g.DrawLine((New-Pen 50 255 255 250 2), 0, 499, $PW, 501)

# ramka
$gold = Get-Clr 255 150 112 40
$g.DrawRectangle((New-Object System.Drawing.Pen $gold, 6), 40, 40, $PW - 80, $PH - 80)
$g.DrawRectangle((New-Object System.Drawing.Pen $gold, 2), 56, 56, $PW - 112, $PH - 112)
foreach ($c in @(@(48, 48), @(($PW - 48), 48), @(48, ($PH - 48)), @(($PW - 48), ($PH - 48)))) { $g.FillEllipse((New-Object System.Drawing.SolidBrush $gold), [float]($c[0] - 12), [float]($c[1] - 12), 24, 24) }

# godlo: glob w wiencu laurowym
$cx = 700; $cy = 130
$ink = Get-Clr 255 90 64 30
$g.DrawEllipse((New-Pen 255 90 64 30 3), [float]($cx - 46), [float]($cy - 46), 92, 92)
$g.DrawEllipse((New-Pen 255 90 64 30 2), [float]($cx - 20), [float]($cy - 46), 40, 92)
$g.DrawLine((New-Pen 255 90 64 30 2), [float]($cx - 46), [float]$cy, [float]($cx + 46), [float]$cy)
$g.DrawLine((New-Pen 255 90 64 30 2), [float]$cx, [float]($cy - 46), [float]$cx, [float]($cy + 46))
for ($k = 0; $k -lt 9; $k++) {
  foreach ($sg in @(-1, 1)) {
    $ang = (200 + $k * 15) * [Math]::PI / 180
    $lx = $cx + $sg * 66 * [Math]::Cos($ang); $ly = $cy - 66 * [Math]::Sin($ang)
    $st = $g.Save(); $g.TranslateTransform([float]$lx, [float]$ly); $g.RotateTransform([float]($sg * ($k * 15 - 40)))
    $g.FillEllipse((New-Brush 255 120 140 60), -6, -13, 12, 26); $g.Restore($st)
  }
}

$center = New-Object System.Drawing.StringFormat; $center.Alignment = 'Center'
$brInk = New-Object System.Drawing.SolidBrush $ink
$g.DrawString('RADA OCALENIA LUDZKOŚCI', (New-Font 'Georgia' 36 'Bold'), $brInk, (New-Object System.Drawing.RectangleF 0, 200, $PW, 50), $center)
$g.DrawString('Genewa', (New-Font 'Georgia' 22 'Italic'), $brInk, (New-Object System.Drawing.RectangleF 0, 248, $PW, 30), $center)
$g.DrawString('przyznaje', (New-Font 'Georgia' 26 'Italic'), $brInk, (New-Object System.Drawing.RectangleF 0, 300, $PW, 36), $center)
$g.DrawString('ZŁOTY MEDAL OCALENIA', (New-Font 'Georgia' 52 'Bold'), (New-Brush 255 160 115 30), (New-Object System.Drawing.RectangleF 0, 340, $PW, 70), $center)
$g.DrawString(('za opracowanie antidotum ' + $Ant + ', które zatrzymało Wielką Zarazę'), (New-Font 'Georgia' 26 'Italic'), $brInk, (New-Object System.Drawing.RectangleF 0, 430, $PW, 40), $center)

# laureatka - nazwisko urwane
$g.DrawString('Nagrodę otrzymuje:', (New-Font 'Georgia' 26 'Italic'), $brInk, 300, 548)
$fName = New-Font 'Georgia' 46 'Italic'
$nameTxt = 'dr hab. ' + $Imie + $(if ($Nazwisko) { ' ' + $Nazwisko } else { '' })
$g.DrawString($nameTxt, $fName, (New-Brush 255 40 28 15), 548, 534)
$nameW = $g.MeasureString($nameTxt.TrimEnd(), $fName, (PF 0 0), [System.Drawing.StringFormat]::GenericTypographic).Width
$tearX = 548 + $nameW + 30

$g.DrawString(('Genewa, 13 czerwca ' + $RokDyplomu), (New-Font 'Georgia' 24 'Italic'), $brInk, 140, 650)
$g.DrawString('w piątą rocznicę wybuchu Wielkiej Zarazy', (New-Font 'Georgia' 21 'Italic'), $brInk, 140, 686)

# podpisy
foreach ($sx in @(150, 960)) {
  $pts = for ($k = 0; $k -lt 14; $k++) { PF ($sx + 20 + $k * 18) (800 + 18 * [Math]::Sin($k * 1.3) + (Get-Rnd -6 6)) }
  if (-not $DoDruku) { $g.DrawCurve((New-Pen 230 30 40 90 3), [System.Drawing.PointF[]]$pts) }   # do druku: oba miejsca na podpisy puste (podpisy recznie)
  $g.DrawLine((New-Pen 255 90 64 30 2), [float]$sx, 840, [float]($sx + 280), 840)
}
$g.DrawString('Przewodniczący Rady', (New-Font 'Georgia' 18 'Italic'), $brInk, 205, 848)
$g.DrawString('Sekretarz Rady', (New-Font 'Georgia' 18 'Italic'), $brInk, 1040, 848)

# lakowa pieczec
$seal = for ($k = 0; $k -lt 40; $k++) { $a = $k * [Math]::PI / 20; $r = 56 + (Get-Rnd -4 4); PF (620 + $r * [Math]::Cos($a)) (820 + $r * [Math]::Sin($a)) }
$g.FillPolygon((New-Brush 255 150 30 30), [System.Drawing.PointF[]]$seal)
$g.DrawEllipse((New-Pen 200 220 120 110 3), 580, 780, 80, 80)
$g.DrawString('R·O·L', (New-Font 'Georgia' 22 'Bold'), (New-Brush 230 245 200 190), (New-Object System.Drawing.RectangleF 560, 806, 120, 30), $center)

if ($DoDruku) { $bmp.Save((Join-Path $OutDir 'dyplom-druk.png'), [System.Drawing.Imaging.ImageFormat]::Png); $g.Dispose(); $bmp.Dispose(); "OK: dyplom-druk.png -> $OutDir"; return }
$full = $bmp.Clone(); $full.Save((Join-Path $OutDir 'dyplom-pelny.png'), [System.Drawing.Imaging.ImageFormat]::Png); $full.Dispose()

# urwany prawy dolny rog - tuz za 'dr hab.' (albo za inicjalem, gdy podany -Imie)
$edge = New-Object System.Collections.Generic.List[System.Drawing.PointF]
$ctrl = @(@(($PW + 5), 470), @(1180, 500), @(980, 518), @(($tearX + 6), 535), @($tearX, 590), @(($tearX + 70), 660), @(930, 760), @(1010, 880), @(1060, ($PH + 5)))
for ($j = 0; $j -lt $ctrl.Count - 1; $j++) {
  $a = $ctrl[$j]; $b = $ctrl[$j + 1]
  for ($q = 0; $q -lt 8; $q++) { $f = $q / 8; $edge.Add((PF ($a[0] + ($b[0] - $a[0]) * $f + (Get-Rnd -6 6)) ($a[1] + ($b[1] - $a[1]) * $f + (Get-Rnd -6 6)))) }
}
$edge.Add((PF 1060 ($PH + 5)))
$ea = $edge.ToArray()
$poly = New-Object System.Collections.Generic.List[System.Drawing.PointF]; $poly.AddRange($edge); $poly.Add((PF ($PW + 5) ($PH + 5)))
$g.DrawLines((New-Pen 70 120 95 60 9), $ea)                       # cien przy krawedzi
$g.FillPolygon([System.Drawing.Brushes]::White, $poly.ToArray())
$g.DrawLines((New-Pen 255 252 248 236 5), $ea)                    # biale wlokna rozdartego papieru
for ($i = 0; $i -lt $ea.Length - 1; $i += 2) { $p = $ea[$i]; $g.DrawLine((New-Pen 160 245 240 225 1), $p.X, $p.Y, [float]($p.X + (Get-Rnd 2 7)), [float]($p.Y + (Get-Rnd -4 4))) }

$bmp.Save((Join-Path $OutDir 'dyplom.png'), [System.Drawing.Imaging.ImageFormat]::Png)
$pts = ($poly.ToArray() | ForEach-Object { '[' + [Math]::Round($_.X, 1) + ',' + [Math]::Round($_.Y, 1) + ']' }) -join ','
$json = '{"w":' + $PW + ',"h":' + $PH + ',"nameX":' + 548 + ',"nameY":534,"font":46,"initial":"' + $Imie + '","poly":[' + $pts + ']}'
[IO.File]::WriteAllText((Join-Path $OutDir 'dyplom.json'), $json, (New-Object Text.UTF8Encoding $false))
$g.Dispose(); $bmp.Dispose()
"OK: dyplom.png, dyplom-pelny.png, dyplom.json -> $OutDir"
