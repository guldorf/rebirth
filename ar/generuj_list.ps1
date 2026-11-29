# REBIRTH - generator spalonego listu do AR (Windows PowerShell 5.1, System.Drawing)
# Wynik w docs/ar:
#   list.png        - list do druku i znacznik AR (spalony prawy brzeg)
#   list-pelny.png  - ten sam list bez spalenia (AR odtwarza z niego spalona czesc)
#   list.json       - obrys spalonej czesci i polozenie slowa-klucza
# Tekst listu: ar/list_tekst.txt (UTF-8). Linia zaczynajaca sie od '>' = podpis do prawej.
# Slowo-klucz (ukryte w spalonej czesci): $KW.
# Uruchom:  powershell -ExecutionPolicy Bypass -File ar\generuj_list.ps1

param([string]$Out = (Join-Path $PSScriptRoot '..\docs\ar'), [string]$KW = 'CHRONOS')
Add-Type -AssemblyName System.Drawing
$W = 1200; $H = 840
$null = New-Item -ItemType Directory -Force $Out
$lines = [IO.File]::ReadAllLines((Join-Path $PSScriptRoot 'list_tekst.txt'), [Text.Encoding]::UTF8) | Where-Object { $_.Trim() -ne '' }
$rnd = New-Object System.Random 2059
function Get-Rnd([double]$a, [double]$b) { $a + ($b - $a) * $rnd.NextDouble() }
function Get-Clr($a, $r, $g, $b) { [System.Drawing.Color]::FromArgb([int]$a, [int]$r, [int]$g, [int]$b) }

$bmp = New-Object System.Drawing.Bitmap $W, $H
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.SmoothingMode = 'AntiAlias'; $g.TextRenderingHint = 'AntiAlias'
$g.Clear((Get-Clr 255 233 220 192))

# plamy, wlokna, kropki (duzo drobnych szczegolow = dobre sledzenie)
for ($i = 0; $i -lt 34; $i++) {
  $s = Get-Rnd 30 170; $b = New-Object System.Drawing.SolidBrush (Get-Clr (Get-Rnd 10 30) (Get-Rnd 140 180) (Get-Rnd 100 130) (Get-Rnd 50 80))
  $g.FillEllipse($b, [float](Get-Rnd -40 $W), [float](Get-Rnd -40 $H), [float]$s, [float]($s * (Get-Rnd 0.5 1.3))); $b.Dispose()
}
for ($i = 0; $i -lt 500; $i++) {
  $p = New-Object System.Drawing.Pen (Get-Clr (Get-Rnd 20 55) (Get-Rnd 90 130) (Get-Rnd 60 90) (Get-Rnd 30 50)), 1
  $x = Get-Rnd 0 $W; $y = Get-Rnd 0 $H; $a = Get-Rnd 0 6.283; $l = Get-Rnd 5 26
  $g.DrawLine($p, [float]$x, [float]$y, [float]($x + $l * [Math]::Cos($a)), [float]($y + $l * [Math]::Sin($a))); $p.Dispose()
}
for ($i = 0; $i -lt 9000; $i++) {
  $s = Get-Rnd 0.8 3.2; $b = New-Object System.Drawing.SolidBrush (Get-Clr (Get-Rnd 25 120) (Get-Rnd 70 120) (Get-Rnd 45 80) (Get-Rnd 20 45))
  $g.FillEllipse($b, [float](Get-Rnd 0 $W), [float](Get-Rnd 0 $H), [float]$s, [float]$s); $b.Dispose()
}

# emblemat maszyny (lewy dol): szesciokat + 3 pierscienie + znaki
$ink = Get-Clr 225 42 28 18
$pen = New-Object System.Drawing.Pen $ink, 3
$cx = 165; $cy = 705
$hex = for ($k = 0; $k -lt 7; $k++) { $a = [Math]::PI / 3 * $k + [Math]::PI / 6; New-Object System.Drawing.PointF ([float]($cx + 82 * [Math]::Cos($a))), ([float]($cy + 82 * [Math]::Sin($a))) }
$g.DrawLines($pen, [System.Drawing.PointF[]]$hex)
foreach ($r in 64, 46, 28) { $g.DrawEllipse($pen, [float]($cx - $r), [float]($cy - $r), [float](2 * $r), [float](2 * $r)) }
$thin = New-Object System.Drawing.Pen $ink, 2
for ($k = 0; $k -lt 12; $k++) {
  $a = [Math]::PI / 6 * $k + (Get-Rnd -0.12 0.12); $r = 55
  $x = $cx + $r * [Math]::Cos($a); $y = $cy + $r * [Math]::Sin($a)
  switch ($k % 3) {
    0 { $g.DrawEllipse($thin, [float]($x - 4), [float]($y - 4), 8, 8) }
    1 { $g.DrawLine($thin, [float]($x - 5), [float]($y + 4), [float]$x, [float]($y - 5)); $g.DrawLine($thin, [float]$x, [float]($y - 5), [float]($x + 5), [float]($y + 4)) }
    2 { $g.DrawLine($thin, [float]($x - 5), [float]$y, [float]($x + 5), [float]$y); $g.DrawLine($thin, [float]$x, [float]($y - 5), [float]$x, [float]($y + 5)) }
  }
}
$g.FillEllipse((New-Object System.Drawing.SolidBrush $ink), [float]($cx - 6), [float]($cy - 6), 12, 12)

# tekst
$font = New-Object System.Drawing.Font 'Ink Free', 40, ([System.Drawing.FontStyle]::Regular), ([System.Drawing.GraphicsUnit]::Pixel)
$fmt = [System.Drawing.StringFormat]::GenericTypographic
$brush = New-Object System.Drawing.SolidBrush (Get-Clr 230 38 26 16)
$y = 70; $kwBox = $null
foreach ($ln in $lines) {
  $sig = $ln.StartsWith('>'); $t = $ln.TrimStart('>')
  $tw = $g.MeasureString($t, $font, [System.Drawing.PointF]::new(0, 0), $fmt).Width
  $x = if ($sig) { 1120 - $tw } else { 78 + (Get-Rnd -6 6) }
  $yy = $y + (Get-Rnd -3 3)
  $g.DrawString($t, $font, $brush, [float]$x, [float]$yy, $fmt)
  $i = $t.IndexOf($KW)
  if ($i -ge 0) {
    $pre = $g.MeasureString($t.Substring(0, $i), $font, [System.Drawing.PointF]::new(0, 0), $fmt).Width
    $kww = $g.MeasureString($KW, $font, [System.Drawing.PointF]::new(0, 0), $fmt).Width
    $kwBox = @([Math]::Round($x + $pre), [Math]::Round($yy), [Math]::Round($kww), 46)
  }
  $y += if ($sig) { 0 } else { 76 }
  if ($sig) { $y += 76 }
}
if (-not $kwBox) { throw "Nie ma slowa-klucza $KW w tekscie" }
$bmp.Save((Join-Path $Out 'list-pelny.png'), [System.Drawing.Imaging.ImageFormat]::Png)

# linia spalenia: od gory prawej, przez miejsce tuz przed slowem-kluczem, do dolu
$kx = $kwBox[0]; $ky = $kwBox[1]
$ctrl = @(@(-20, 1000), @(150, 900), @(($ky - 40), ($kx - 32)), @(($ky + 60), ($kx - 32)), @(660, 560), @(860, 640))
$edge = New-Object System.Collections.Generic.List[System.Drawing.PointF]
for ($yy = -20; $yy -le 860; $yy += 10) {
  for ($j = 0; $j -lt $ctrl.Count - 1; $j++) { if ($yy -le $ctrl[$j + 1][0]) { break } }
  $a = $ctrl[$j]; $b = $ctrl[[Math]::Min($j + 1, $ctrl.Count - 1)]
  $f = if ($b[0] -eq $a[0]) { 0 } else { ($yy - $a[0]) / ($b[0] - $a[0]) }
  $xx = $a[1] + ($b[1] - $a[1]) * $f + 9 * [Math]::Sin($yy / 23) + (Get-Rnd -10 10)
  $edge.Add((New-Object System.Drawing.PointF ([float]$xx), ([float]$yy)))
}
$poly = New-Object System.Collections.Generic.List[System.Drawing.PointF]
$poly.AddRange($edge); $poly.Add((New-Object System.Drawing.PointF 1230, 860)); $poly.Add((New-Object System.Drawing.PointF 1230, -20))
$ea = $edge.ToArray(); $pa = $poly.ToArray()
foreach ($s in @(@(76, 30, 120, 78, 34), @(44, 55, 95, 58, 24), @(22, 115, 62, 36, 14))) {
  $p = New-Object System.Drawing.Pen (Get-Clr $s[1] $s[2] $s[3] $s[4]), $s[0]; $p.LineJoin = 'Round'
  $g.DrawLines($p, $ea); $p.Dispose()
}
$g.FillPolygon([System.Drawing.Brushes]::White, $pa)
$p = New-Object System.Drawing.Pen (Get-Clr 235 24 14 8), 5; $p.LineJoin = 'Round'; $g.DrawLines($p, $ea)
$bmp.Save((Join-Path $Out 'list.png'), [System.Drawing.Imaging.ImageFormat]::Png)

$pts = ($pa | ForEach-Object { '[' + [Math]::Round($_.X, 1) + ',' + [Math]::Round($_.Y, 1) + ']' }) -join ','
$minX = [Math]::Round(($ea | Measure-Object -Property X -Minimum).Minimum)
$json = '{"w":' + $W + ',"h":' + $H + ',"minX":' + $minX + ',"kw":[' + ($kwBox -join ',') + '],"poly":[' + $pts + ']}'
[IO.File]::WriteAllText((Join-Path $Out 'list.json'), $json, (New-Object Text.UTF8Encoding $false))
$g.Dispose(); $bmp.Dispose()
"OK: list.png, list-pelny.png, list.json -> $Out (slowo-klucz x=$($kwBox[0]) y=$($kwBox[1]))"
