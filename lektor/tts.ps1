# REBIRTH - lektor transmisji: polski glos Windows (OneCore "Adam") -> lektor/surowe/<krok>.wav
# Potem: node lektor/radio.js (szumy, swisty, trzaski) -> docs/audio/<krok>.wav
# Uruchom: powershell -ExecutionPolicy Bypass -File lektor\tts.ps1  [-Glos Adam|Paulina] [-Tylko logowanie]
param([string]$Glos = 'Adam', [string]$Tylko = '')
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$asTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function Wait-Op($op, [Type]$t) { $task = $asTask.MakeGenericMethod($t).Invoke($null, @($op)); $task.Wait() | Out-Null; $task.Result }
[Windows.Media.SpeechSynthesis.SpeechSynthesizer, Windows.Media.SpeechSynthesis, ContentType = WindowsRuntime] | Out-Null
[Windows.Storage.Streams.DataReader, Windows.Storage.Streams, ContentType = WindowsRuntime] | Out-Null

$syn = New-Object Windows.Media.SpeechSynthesis.SpeechSynthesizer
$voice = [Windows.Media.SpeechSynthesis.SpeechSynthesizer]::AllVoices | Where-Object { $_.DisplayName -like "*$Glos*" -and $_.Language -eq 'pl-PL' } | Select-Object -First 1
if (-not $voice) { throw "Brak glosu $Glos (pl-PL)" }
$syn.Voice = $voice

$dir = Join-Path $PSScriptRoot 'surowe'
$null = New-Item -ItemType Directory -Force $dir
$items = [IO.File]::ReadAllText((Join-Path $PSScriptRoot 'teksty.json'), [Text.Encoding]::UTF8) | ConvertFrom-Json
foreach ($it in $items) {
  if ($Tylko -and $it.key -ne $Tylko) { continue }
  # glos z teksty.json (np. spikerka radia z archiwum), inaczej domyslny
  $g = if ($it.voice) { $it.voice } else { $Glos }
  $v = [Windows.Media.SpeechSynthesis.SpeechSynthesizer]::AllVoices | Where-Object { $_.DisplayName -like "*$g*" -and $_.Language -eq 'pl-PL' } | Select-Object -First 1
  if (-not $v) { throw "Brak glosu $g (pl-PL)" }
  $syn.Voice = $v
  $body = ($it.lines | ForEach-Object { [Security.SecurityElement]::Escape($_) }) -join "<break time='700ms'/>"
  # gotowy SSML z eksport.js (pospiech, napiecie, zajakniecia); bez niego spokojny odczyt
  if ($it.ssml) { $ssml = $it.ssml } else { $ssml = "<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='pl-PL'><prosody rate='-12%' pitch='-8%'>" + $body + "</prosody></speak>" }
  $stream = Wait-Op ($syn.SynthesizeSsmlToStreamAsync($ssml)) ([Windows.Media.SpeechSynthesis.SpeechSynthesisStream])
  $size = [uint32]$stream.Size
  $reader = New-Object Windows.Storage.Streams.DataReader($stream.GetInputStreamAt(0))
  $null = Wait-Op ($reader.LoadAsync($size)) ([uint32])
  $bytes = New-Object byte[] $size
  $reader.ReadBytes($bytes)
  [IO.File]::WriteAllBytes((Join-Path $dir ($it.key + '.wav')), $bytes)
  "$($it.key): $size B"
}
