# REBIRTH - komunikaty teleportu (glos maszyny, Windows OneCore pl-PL) -> lektor/surowe/teleport_odbior.wav, teleport_dotarla.wav
# Potem: node lektor/teleport.js (efekt glosu maszyny + dzwiek przesylu) -> docs/audio/teleport*.wav
# Uruchom: powershell -ExecutionPolicy Bypass -File lektor\teleport_tts.ps1 [-Glos Paulina|Adam]
# Polskie litery jako encje XML (plik bez polskich znakow - PowerShell 5 czyta go bez BOM poprawnie).
param([string]$Glos = 'Paulina')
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
# "Miedzyczasowa paczka. Przygotuj sie na odbior." / "Paczka dotarla."
$teksty = [ordered]@{
  'teleport_odbior'  = "<prosody rate='-8%' pitch='-6%'>Mi&#281;dzyczasowa paczka.<break time='450ms'/>Przygotuj si&#281; na odbi&#243;r.</prosody>"
  'teleport_dotarla' = "<prosody rate='-10%' pitch='-6%'>Paczka dotar&#322;a.</prosody>"
}
foreach ($k in $teksty.Keys) {
  $ssml = "<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='pl-PL'>" + $teksty[$k] + '</speak>'
  $stream = Wait-Op ($syn.SynthesizeSsmlToStreamAsync($ssml)) ([Windows.Media.SpeechSynthesis.SpeechSynthesisStream])
  $size = [uint32]$stream.Size
  $reader = New-Object Windows.Storage.Streams.DataReader($stream.GetInputStreamAt(0))
  $null = Wait-Op ($reader.LoadAsync($size)) ([uint32])
  $bytes = New-Object byte[] $size
  $reader.ReadBytes($bytes)
  [IO.File]::WriteAllBytes((Join-Path $dir ($k + '.wav')), $bytes)
  "$($k): $size B"
}
