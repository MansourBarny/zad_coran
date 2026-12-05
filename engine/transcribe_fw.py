"""Transcription en environnement Linux (session cloud) avec faster-whisper.

Produit audio/audioN.words.json au même format que whisper.cpp (un segment par mot,
offsets en ms), pour que words.py / build.py marchent sans changement.
Usage : python engine/transcribe_fw.py N [modele]
"""
import json, subprocess, sys, pathlib
import numpy as np
from faster_whisper import WhisperModel

ROOT = pathlib.Path(__file__).resolve().parent.parent
n = sys.argv[1]
name = sys.argv[2] if len(sys.argv) > 2 else "large-v3-turbo"
model = WhisperModel(name, device="cpu", compute_type="int8", cpu_threads=4)
# décodage par ffmpeg (la version de PyAV installée peut être incompatible avec faster-whisper)
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(ROOT / "audio" / f"audio{n}.mp3"), "-f", "s16le",
                      "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
pcm = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
segs, info = model.transcribe(pcm, language="ar",
                              word_timestamps=True, vad_filter=True, beam_size=5)
out = []
for s in segs:
    for w in s.words:
        out.append({"text": w.word, "offsets": {"from": int(w.start * 1000), "to": int(w.end * 1000)}})
    print(f"[{s.start:7.2f}] {s.text}", flush=True)
(ROOT / "audio" / f"audio{n}{sys.argv[3] if len(sys.argv) > 3 else ''}.words.json").write_text(
    json.dumps({"transcription": out}, ensure_ascii=False), encoding="utf-8")
print("ok", len(out), "mots")
