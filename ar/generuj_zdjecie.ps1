# REBIRTH - generator ZASTEPCZEGO wyblaklego zdjecia z 2059 (Windows PowerShell 5.1, System.Drawing)
# Docelowo zastapi je prawdziwe zdjecie kryjowki kola 6.
# Wynik w docs/ar:
#   zdjecie.png        - wyblakle zdjecie do druku i znacznik AR (bez kola!)
#   zdjecie-pelne.png  - to samo w pelnych kolorach, z kolem zebatym w kryjowce
#   zdjecie.json       - polozenie kola (do podswietlenia w AR)
# Uruchom:  powershell -ExecutionPolicy Bypass -File ar\generuj_zdjecie.ps1

param([string]$Out = (Join-Path $PSScriptRoot '..\docs\ar'))
Add-Type -AssemblyName System.Drawing
$IW = 1200; $IH = 840
$null = New-Item -ItemType Directory -Force $Out
$rnd = New-Object System.Random 59
function Get-Rnd([double]$a, [double]$b) { $a + ($b - $a) * $rnd.NextDouble() }
function Get-Clr($a, $r, $gg, $b) { [System.Drawing.Color]::FromArgb([int]$a, [int]$r, [int]$gg, [int]$b) }
function New-Brush($a, $r, $gg, $b) { New-Object System.Drawing.SolidBrush (Get-Clr $a $r $gg $b) }
function New-Pen($a, $r, $gg, $b, $w) { $p = New-Object System.Drawing.Pen (Get-Clr $a $r $gg $b), $w; $p.LineJoin = 'Round'; $p }
function PF($x, $y) { New-Object System.Drawing.PointF ([float]$x), ([float]$y) }

$full = New-Object System.Drawing.Bitmap $IW, $IH
$g = [System.Drawing.Graphics]::FromImage($full)
$g.SmoothingMode = 'AntiAlias'; $g.TextRenderingHint = 'AntiAlias'
$g.Clear([System.Drawing.Color]::White)

# kadr zdjecia (biala ramka jak w starej odbitce)
$X0 = 34; $Y0 = 30; $X1 = $IW - 34; $Y1 = $IH - 96
$g.SetClip((New-Object System.Drawing.RectangleF $X0, $Y0, ($X1 - $X0), ($Y1 - $Y0)))

# sciana i podloga
$g.FillRectangle((New-Brush 255 176 128 92), $X0, $Y0, $X1 - $X0, 520)
$g.FillRectangle((New-Brush 255 120 78 48), $X0, 520, $X1 - $X0, $Y1 - 520)
for ($i = 0; $i -lt 2600; $i++) { $s = Get-Rnd 1 4; $g.FillEllipse((New-Brush (Get-Rnd 20 70) (Get-Rnd 90 150) (Get-Rnd 60 100) (Get-Rnd 40 70)), [float](Get-Rnd $X0 $X1), [float](Get-Rnd $Y0 520), [float]$s, [float]$s) }
for ($i = 0; $i -lt 40; $i++) { $g.DrawLine((New-Pen 60 80 50 30 2), [float]$X0, [float](540 + $i * 6 + (Get-Rnd -2 2)), [float]$X1, [float](540 + $i * 6 + (Get-Rnd -2 2))) }

# okno z widokiem (lewa gora)
$g.FillRectangle((New-Brush 255 150 190 220), 90, 70, 260, 300)
$g.FillEllipse((New-Brush 255 250 235 170), 260, 110, 60, 60)
$g.FillPolygon((New-Brush 255 90 130 90), [System.Drawing.PointF[]]@((PF 90 300), (PF 170 220), (PF 240 270), (PF 300 210), (PF 350 280), (PF 350 370), (PF 90 370)))
$wp = New-Pen 255 70 45 25 10
$g.DrawRectangle($wp, 90, 70, 260, 300); $g.DrawLine($wp, 220, 70, 220, 370); $g.DrawLine($wp, 90, 220, 350, 220)

# zegar na scianie
$g.FillEllipse((New-Brush 255 230 215 170), 520, 70, 130, 130); $g.DrawEllipse((New-Pen 255 90 60 20 8), 520, 70, 130, 130)
for ($k = 0; $k -lt 12; $k++) { $a = $k * [Math]::PI / 6; $g.DrawLine((New-Pen 255 60 40 20 3), [float](585 + 52 * [Math]::Sin($a)), [float](135 - 52 * [Math]::Cos($a)), [float](585 + 60 * [Math]::Sin($a)), [float](135 - 60 * [Math]::Cos($a))) }
$g.DrawLine((New-Pen 255 40 25 10 6), 585, 135, 585, 95); $g.DrawLine((New-Pen 255 40 25 10 4), 585, 135, 625, 150)

# obraz w ramie
$g.FillRectangle((New-Brush 255 120 70 40), 720, 80, 150, 110); $g.FillRectangle((New-Brush 255 70 110 140), 732, 92, 126, 86)
$g.FillPolygon((New-Brush 255 200 180 120), [System.Drawing.PointF[]]@((PF 732 178), (PF 790 120), (PF 858 178)))

# polka z ksiazkami (prawa strona) - tu lezy kolo
$g.FillRectangle((New-Brush 255 95 60 30), 900, 300, 260, 18)
$bx = 910
foreach ($c in @(@(150, 40, 40), @(40, 80, 130), @(200, 160, 60), @(60, 110, 70), @(120, 60, 120), @(170, 90, 40))) {
  $w = Get-Rnd 18 30; $h = Get-Rnd 95 135
  $g.FillRectangle((New-Brush 255 $c[0] $c[1] $c[2]), [float]$bx, [float](300 - $h), [float]$w, [float]$h)
  $g.DrawLine((New-Pen 160 240 220 180 2), [float]($bx + 3), [float](300 - $h + 15), [float]($bx + $w - 3), [float](300 - $h + 15))
  $bx += $w + 2
}
# ksiazka lezaca na boku (pod nia schowane kolo)
$g.FillRectangle((New-Brush 255 140 50 45), 1075, 272, 75, 28)
$g.FillRectangle((New-Brush 255 90 60 30), 900, 470, 260, 18)
$g.FillEllipse((New-Brush 255 180 120 60), 940, 395, 60, 75); $g.FillRectangle((New-Brush 255 60 100 60), 1040, 410, 70, 60)

# stol
$g.FillRectangle((New-Brush 255 105 65 35), 260, 560, 700, 30)
$g.FillRectangle((New-Brush 255 85 52 28), 300, 590, 28, 160); $g.FillRectangle((New-Brush 255 85 52 28), 890, 590, 28, 160)
# pudelko (szesciokat) i wieza na stole
$hex = for ($k = 0; $k -lt 6; $k++) { $a = [Math]::PI / 3 * $k; PF (430 + 70 * [Math]::Cos($a)) (500 + 60 * [Math]::Sin($a)) }
$g.FillPolygon((New-Brush 255 150 110 55), [System.Drawing.PointF[]]$hex); $g.DrawPolygon((New-Pen 255 90 60 25 4), [System.Drawing.PointF[]]$hex)
$g.FillEllipse((New-Brush 255 200 160 80), 405, 475, 50, 50)
$g.FillPolygon((New-Brush 255 70 130 120), [System.Drawing.PointF[]]@((PF 640 300), (PF 690 330), (PF 680 560), (PF 600 560), (PF 590 330)))
$g.DrawLine((New-Pen 255 255 210 110 4), 596, 335, 604, 555); $g.DrawLine((New-Pen 255 255 210 110 4), 684, 335, 676, 555)
# lampa
$g.FillPolygon((New-Brush 255 220 190 120), [System.Drawing.PointF[]]@((PF 790 430), (PF 860 430), (PF 880 500), (PF 770 500)))
$g.FillRectangle((New-Brush 255 70 50 30), 820, 500, 10, 55)

# KOLO ZEBATE (tylko w pelnej wersji) - wystaje spod lezacej ksiazki
function Draw-Gear($gr, $cx, $cy, $r) {
  $pts = for ($k = 0; $k -lt 48; $k++) { $a = $k * [Math]::PI / 24; $rr = if ($k % 4 -lt 2) { $r } else { $r * 0.8 }; PF ($cx + $rr * [Math]::Cos($a)) ($cy + $rr * [Math]::Sin($a)) }
  $gr.FillPolygon((New-Brush 255 215 170 70), [System.Drawing.PointF[]]$pts); $gr.DrawPolygon((New-Pen 255 120 85 25 2), [System.Drawing.PointF[]]$pts)
  $gr.FillEllipse((New-Brush 255 120 85 25), [float]($cx - $r * 0.3), [float]($cy - $r * 0.3), [float]($r * 0.6), [float]($r * 0.6))
}
$gx = 1100; $gy = 292; $gr0 = 24
$g.ResetClip()

# napis na ramce
$font = New-Object System.Drawing.Font 'Ink Free', 34, ([System.Drawing.FontStyle]::Regular), ([System.Drawing.GraphicsUnit]::Pixel)
$g.DrawString('pracownia, jesień 2059', $font, (New-Brush 230 40 40 60), 60, [float]($IH - 80))

# wersja wyblakla = to samo bez kola, sepia, niski kontrast, przetarcia
$faded = New-Object System.Drawing.Bitmap $IW, $IH
$fg = [System.Drawing.Graphics]::FromImage($faded); $fg.SmoothingMode = 'AntiAlias'
$k = 0.42; $c = 0.5
$m = New-Object System.Drawing.Imaging.ColorMatrix
$m.Matrix00 = $k * 0.393; $m.Matrix10 = $k * 0.769; $m.Matrix20 = $k * 0.189
$m.Matrix01 = $k * 0.349; $m.Matrix11 = $k * 0.686; $m.Matrix21 = $k * 0.168
$m.Matrix02 = $k * 0.272; $m.Matrix12 = $k * 0.534; $m.Matrix22 = $k * 0.131
$m.Matrix40 = $c; $m.Matrix41 = $c * 0.97; $m.Matrix42 = $c * 0.88; $m.Matrix33 = 1; $m.Matrix44 = 1
$ia = New-Object System.Drawing.Imaging.ImageAttributes; $ia.SetColorMatrix($m)
$fg.DrawImage($full, (New-Object System.Drawing.Rectangle 0, 0, $IW, $IH), 0, 0, $IW, $IH, ([System.Drawing.GraphicsUnit]::Pixel), $ia)
for ($i = 0; $i -lt 22; $i++) { $s = Get-Rnd 60 240; $fg.FillEllipse((New-Brush (Get-Rnd 25 70) 255 252 245), [float](Get-Rnd 0 $IW), [float](Get-Rnd 0 $IH), [float]$s, [float]($s * (Get-Rnd 0.5 1.2))) }
for ($i = 0; $i -lt 4000; $i++) { $s = Get-Rnd 0.8 2.5; $fg.FillEllipse((New-Brush (Get-Rnd 20 80) 120 100 70), [float](Get-Rnd 0 $IW), [float](Get-Rnd 0 $IH), [float]$s, [float]$s) }
$faded.Save((Join-Path $Out 'zdjecie.png'), [System.Drawing.Imaging.ImageFormat]::Png)

# wersja pelna: kolo w kryjowce + lekkie ziarno
Draw-Gear $g $gx $gy $gr0
for ($i = 0; $i -lt 1500; $i++) { $s = Get-Rnd 0.8 2; $g.FillEllipse((New-Brush (Get-Rnd 10 40) 60 40 20), [float](Get-Rnd 0 $IW), [float](Get-Rnd 0 $IH), [float]$s, [float]$s) }
$full.Save((Join-Path $Out 'zdjecie-pelne.png'), [System.Drawing.Imaging.ImageFormat]::Png)

$json = '{"w":' + $IW + ',"h":' + $IH + ',"spot":[' + $gx + ',' + $gy + ',' + ($gr0 + 22) + '],"label":"koło"}'
[IO.File]::WriteAllText((Join-Path $Out 'zdjecie.json'), $json, (New-Object Text.UTF8Encoding $false))
$fg.Dispose(); $g.Dispose(); $faded.Dispose(); $full.Dispose()
"OK: zdjecie.png, zdjecie-pelne.png, zdjecie.json -> $Out"
