# REBIRTH - budowanie programu testowego i kopiowanie do docs/firmware (stamtad wgrywa go strona testera: USB i Wi-Fi).
# Uzycie, z folderu Rebirth:  powershell -NoProfile -ExecutionPolicy Bypass -File esp32\zbuduj.ps1     potem commit i push.
# WERSJA bierze sie z rebirth_tester.ino (const WERSJA). Uruchamiac po KAZDEJ zmianie programu.
$ErrorActionPreference = 'Stop'
$tu = Split-Path -Parent $MyInvocation.MyCommand.Path
$cel = Join-Path (Split-Path -Parent $tu) 'docs\firmware'
$cli = Join-Path $env:LOCALAPPDATA 'Programs\Arduino IDE\resources\app\lib\backend\resources\arduino-cli.exe'
$bud = Join-Path $env:TEMP 'rebirth_tester_build'
$out = Join-Path $env:TEMP 'rebirth_tester_out'
& $cli compile --fqbn esp32:esp32:esp32s3 --build-path $bud --output-dir $out (Join-Path $tu 'rebirth_tester')
if ($LASTEXITCODE -ne 0) { throw 'kompilacja nieudana - docs/firmware bez zmian' }
$boot = Get-ChildItem (Join-Path $env:LOCALAPPDATA 'Arduino15\packages\esp32\hardware\esp32\*\tools\partitions\boot_app0.bin') | Sort-Object FullName | Select-Object -Last 1
New-Item -ItemType Directory -Force $cel | Out-Null
$pliki = [ordered]@{
  'bootloader.bin'     = @(0,       (Join-Path $out 'rebirth_tester.ino.bootloader.bin'))
  'partitions.bin'     = @(0x8000,  (Join-Path $out 'rebirth_tester.ino.partitions.bin'))
  'boot_app0.bin'      = @(0xe000,  $boot.FullName)
  'rebirth_tester.bin' = @(0x10000, (Join-Path $out 'rebirth_tester.ino.bin'))
}
$lista = foreach ($n in $pliki.Keys) {
  Copy-Item $pliki[$n][1] (Join-Path $cel $n) -Force
  $p = Join-Path $cel $n
  '    {"plik": "' + $n + '", "adres": ' + $pliki[$n][0] + ', "rozmiar": ' + (Get-Item $p).Length + ', "md5": "' + (Get-FileHash $p -Algorithm MD5).Hash.ToLower() + '"}'
}
$w = [regex]::Match((Get-Content (Join-Path $tu 'rebirth_tester\rebirth_tester.ino') -Raw), 'WERSJA\s*(?:\[\]\s*)?=?\s*"([^"]+)"').Groups[1].Value
if (-not $w) { throw 'nie znaleziono WERSJA' }
$json = "{`n  `"wersja`": `"$w`",`n  `"chip`": `"ESP32-S3`",`n  `"pliki`": [`n" + ($lista -join ",`n") + "`n  ]`n}`n"
[IO.File]::WriteAllText((Join-Path $cel 'wersja.json'), $json)
Write-Output "gotowe: wersja $w"
