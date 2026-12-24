# REBIRTH - budowanie programu GRY (finalnego) i kopiowanie do docs/firmware (stamtad wgrywa go strona testera: USB i Wi-Fi).
# Uzycie, z folderu Rebirth:  powershell -NoProfile -ExecutionPolicy Bypass -File esp32\zbuduj_gra.ps1     potem commit i push.
# WERSJA bierze sie z rebirth_gra.ino (const WERSJA). Uruchamiac po KAZDEJ zmianie programu.
$ErrorActionPreference = 'Stop'
$tu = Split-Path -Parent $MyInvocation.MyCommand.Path
$cel = Join-Path (Split-Path -Parent $tu) 'docs\firmware'
$cli = Join-Path $env:LOCALAPPDATA 'Programs\Arduino IDE\resources\app\lib\backend\resources\arduino-cli.exe'
$bud = Join-Path $env:TEMP 'rebirth_gra_build'
$out = Join-Path $env:TEMP 'rebirth_gra_out'
& $cli compile --fqbn esp32:esp32:esp32s3 --build-path $bud --output-dir $out (Join-Path $tu 'rebirth_gra')
if ($LASTEXITCODE -ne 0) { throw 'kompilacja nieudana - docs/firmware bez zmian' }
# bootloader i uklad pamieci sa wspolne z programem testowym (docs/firmware) - musza byc takie same
foreach ($n in 'bootloader', 'partitions') {
  if ((Get-FileHash (Join-Path $out "rebirth_gra.ino.$n.bin")).Hash -ne (Get-FileHash (Join-Path $cel "$n.bin")).Hash) { throw "$n.bin inny niz w docs/firmware - najpierw zbuduj.ps1" }
}
Copy-Item (Join-Path $out 'rebirth_gra.ino.bin') (Join-Path $cel 'rebirth_gra.bin') -Force
$pliki = [ordered]@{ 'bootloader.bin' = 0; 'partitions.bin' = 0x8000; 'boot_app0.bin' = 0xe000; 'rebirth_gra.bin' = 0x10000 }
$lista = foreach ($n in $pliki.Keys) {
  $p = Join-Path $cel $n
  '    {"plik": "' + $n + '", "adres": ' + $pliki[$n] + ', "rozmiar": ' + (Get-Item $p).Length + ', "md5": "' + (Get-FileHash $p -Algorithm MD5).Hash.ToLower() + '"}'
}
$w = [regex]::Match((Get-Content (Join-Path $tu 'rebirth_gra\rebirth_gra.ino') -Raw), 'WERSJA\s+"([^"]+)"').Groups[1].Value
if (-not $w) { throw 'nie znaleziono WERSJA' }
$json = "{`n  `"wersja`": `"$w`",`n  `"chip`": `"ESP32-S3`",`n  `"pliki`": [`n" + ($lista -join ",`n") + "`n  ]`n}`n"
[IO.File]::WriteAllText((Join-Path $cel 'wersja_gra.json'), $json)
Write-Output "gotowe: wersja $w"
