# REBIRTH - glos kurierki na start gry (panel -> PRZED STARTEM -> Kurierka); numer 205 920 360 (haslo Wi-Fi) jest tylko na wizytowce, w nagraniu nie pada -> docs/audio/00_kurier.wav
# Uruchom: powershell -ExecutionPolicy Bypass -File lektor\kurier.ps1  [-Glos Paulina|Adam]
# Zamiast tego mozna nagrac prawdziwy glos i zapisac jako docs/audio/00_kurier.wav.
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
$tekst = [IO.File]::ReadAllText((Join-Path $PSScriptRoot 'kurier.txt'), [Text.Encoding]::UTF8).Trim()
$zdania = $tekst -split "`r?`n" | Where-Object { $_.Trim() } | ForEach-Object { [Security.SecurityElement]::Escape($_.Trim()) }
$ssml = "<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='pl-PL'><prosody rate='+18%' pitch='+4%'>" + ($zdania -join "<break time='350ms'/>") + "</prosody></speak>"
$stream = Wait-Op ($syn.SynthesizeSsmlToStreamAsync($ssml)) ([Windows.Media.SpeechSynthesis.SpeechSynthesisStream])
$size = [uint32]$stream.Size
$reader = New-Object Windows.Storage.Streams.DataReader($stream.GetInputStreamAt(0))
$null = Wait-Op ($reader.LoadAsync($size)) ([uint32])
$bytes = New-Object byte[] $size
$reader.ReadBytes($bytes)
$out = Join-Path $PSScriptRoot '..\docs\audio\00_kurier.wav'
[IO.File]::WriteAllBytes($out, $bytes)
"00_kurier.wav: $size B"

# kopia m4a (AAC) do wyslania przez WhatsApp - koder wbudowany w Windows
[Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime] | Out-Null
[Windows.Media.Transcoding.MediaTranscoder, Windows.Media.Transcoding, ContentType = WindowsRuntime] | Out-Null
[Windows.Media.MediaProperties.MediaEncodingProfile, Windows.Media.MediaProperties, ContentType = WindowsRuntime] | Out-Null
$asTaskP = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncActionWithProgress`1' })[0]
$outFull = (Resolve-Path $out).Path
$src = Wait-Op ([Windows.Storage.StorageFile]::GetFileFromPathAsync($outFull)) ([Windows.Storage.StorageFile])
$folder = Wait-Op ([Windows.Storage.StorageFolder]::GetFolderFromPathAsync((Split-Path $outFull))) ([Windows.Storage.StorageFolder])
$dst = Wait-Op ($folder.CreateFileAsync('00_kurier.m4a', [Windows.Storage.CreationCollisionOption]::ReplaceExisting)) ([Windows.Storage.StorageFile])
$prof = [Windows.Media.MediaProperties.MediaEncodingProfile]::CreateM4a([Windows.Media.MediaProperties.AudioEncodingQuality]::Medium)
$prep = Wait-Op ((New-Object Windows.Media.Transcoding.MediaTranscoder).PrepareFileTranscodeAsync($src, $dst, $prof)) ([Windows.Media.Transcoding.PrepareTranscodeResult])
if (-not $prep.CanTranscode) { throw "Nie da sie zakodowac m4a: $($prep.FailureReason)" }
$t = $asTaskP.MakeGenericMethod([double]).Invoke($null, @($prep.TranscodeAsync())); $t.Wait() | Out-Null
"00_kurier.m4a: $((Get-Item (Join-Path (Split-Path $outFull) '00_kurier.m4a')).Length) B"
