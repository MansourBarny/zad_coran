# Transcription arabe avec horodatage mot par mot (whisper.cpp, large-v3-turbo q5).
# Usage (depuis le dossier zad_coran) :  powershell -File engine\transcribe_cpp.ps1 4 5
#   -> lit audio\audio4.mp3, audio\audio5.mp3 et écrit audio\audioN.words.json
$tools = if ($env:ZAD_TOOLS) { $env:ZAD_TOOLS } else { Join-Path $env:LOCALAPPDATA 'zad_tools' }
$cli = Join-Path $tools 'whisper\whisper-cli.exe'
$model = Join-Path $tools 'models\ggml-large-v3-turbo-q5_0.bin'
$ff = (Get-Command ffmpeg -ErrorAction SilentlyContinue).Source
if (-not $ff) { $ff = (Get-ChildItem "$env:LOCALAPPDATA\Microsoft\WinGet\Packages" -Recurse -Filter ffmpeg.exe -ErrorAction SilentlyContinue | Select-Object -First 1).FullName }
foreach ($i in $args) {
    $wav = "audio\audio$i.wav"
    & $ff -y -loglevel error -i "audio\audio$i.mp3" -ar 16000 -ac 1 -c:a pcm_s16le $wav
    $t0 = Get-Date
    & $cli -m $model -f $wav -l ar -t 6 -ml 1 -sow -oj -of "audio\audio$i.words" -np 2>$null | Out-Null
    Remove-Item $wav -ErrorAction SilentlyContinue
    "audio$i done in $([int]((Get-Date) - $t0).TotalSeconds)s"
}
