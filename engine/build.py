"""Build a reel spec: corrected caption text aligned onto ASR word timestamps + scenes."""
import difflib, json, re, pathlib
from words import load_words, phrases

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIAC = re.compile(r"[ً-ْٰـ«»\"'.,!?؟،:؛…—\-()]")


def norm(w):
    w = DIAC.sub("", w)
    w = re.sub("[إأآا]", "ا", w).replace("ة", "ه").replace("ى", "ي").replace("ؤ", "و").replace("ئ", "ي")
    return w


def align(text, asr):
    B = text.split()
    if not asr:
        return [[w, None, None] for w in B]
    A = [norm(w["w"]) for w in asr]
    Bn = [norm(w) for w in B]
    sm = difflib.SequenceMatcher(None, A, Bn, autojunk=False)
    T = [None] * len(B)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                T[j1 + k] = (asr[i1 + k]["s"], asr[i1 + k]["e"])
        elif tag == "replace":
            s, e = asr[i1]["s"], asr[i2 - 1]["e"]
            L = [len(norm(x)) + 2 for x in B[j1:j2]]; tot = sum(L); acc = 0
            for k, l in enumerate(L):
                T[j1 + k] = (s + (e - s) * acc / tot, s + (e - s) * (acc + l) / tot); acc += l
    return [[w, *(t or (None, None))] for w, t in zip(B, T)]


def fill(words, s, e):
    """interpolate missing times inside [s,e] proportionally to word length"""
    n = len(words); i = 0
    while i < n:
        if words[i][1] is not None:
            i += 1; continue
        j = i
        while j < n and words[j][1] is None:
            j += 1
        t0 = words[i - 1][2] if i > 0 else s
        t1 = words[j][1] if j < n else e
        L = [len(norm(words[k][0])) + 2 for k in range(i, j)]; tot = sum(L); acc = 0
        for k in range(i, j):
            l = L[k - i]
            words[k][1] = t0 + (t1 - t0) * acc / tot; words[k][2] = t0 + (t1 - t0) * (acc + l) / tot; acc += l
        i = j
    return words


STRONG = re.compile(r"[.!?؟…]$|[.!?؟…]»$")
WEAK = re.compile(r"[،:؛,]$|»$")
clen = lambda p: sum(len(x["w"]) + 1 for x in p)


def chunk(words, max_words=7, max_chars=36):
    out, cur = [], []
    for w in words:
        if cur:
            chars = clen(cur) + len(w["w"])
            last = cur[-1]["w"]
            if (len(cur) >= max_words or chars > max_chars or w["s"] - cur[-1]["e"] > 0.6
                    or (STRONG.search(last) and len(cur) >= 3) or (WEAK.search(last) and len(cur) >= 4)):
                out.append(cur); cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    merged = []
    i = 0
    while i < len(out):  # absorb tiny chunks (<=2 words) into a neighbour when it fits
        p = out[i]
        if len(p) <= 2:
            prev_ok = merged and len(merged[-1]) + len(p) <= max_words + 1 and clen(merged[-1]) + clen(p) <= max_chars + 6 and p[0]["s"] - merged[-1][-1]["e"] < 0.5 and not STRONG.search(merged[-1][-1]["w"])
            nxt = out[i + 1] if i + 1 < len(out) else None
            next_ok = nxt and len(nxt) + len(p) <= max_words + 1 and clen(nxt) + clen(p) <= max_chars + 6 and nxt[0]["s"] - p[-1]["e"] < 0.5
            if prev_ok:
                merged[-1].extend(p); i += 1; continue
            if next_ok:
                out[i + 1] = p + nxt; i += 1; continue
        merged.append(p); i += 1
    for p in merged:
        for a, b in zip(p, p[1:]):
            a["e"] = max(a["e"], min(b["s"], a["e"] + 0.35))
    return merged


def captions(audio_idx, spans):
    """spans: list of (i, j, text) using ASR phrase indexes (inclusive)"""
    ws = load_words(audio_idx)
    ph = phrases(ws)
    caps = []
    for (i, j, text) in spans:
        s = i if isinstance(i, float) else ph[i][0]["s"]
        e = j if isinstance(j, float) else ph[j][-1]["e"]
        asr = [w for w in ws if s - 0.01 <= w["s"] <= e + 0.01]
        al = fill(align(text, asr), s, e)
        wl = [{"w": w, "s": round(a, 2), "e": round(b, 2)} for w, a, b in al]
        caps += [{"words": c} for c in chunk(wl)]
    # monotonic safety
    last = 0
    for c in caps:
        for w in c["words"]:
            w["s"] = max(w["s"], last); w["e"] = max(w["e"], w["s"] + 0.08); last = w["s"]
    return caps


def write_spec(spec):
    p = ROOT / "work" / f"{spec['id']}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(spec, ensure_ascii=False, indent=0), encoding="utf-8")
    return p


def make_cut(src, segs, out, gap=0.10):
    """Audio monté pour une ouverture à froid : enchaîne des segments (s, e) de audio<src>
    -> audio/audio<out>.mp3 + audio<out>.words.json (horodatages recalés).
    Renvoie le temps de début de chaque segment dans l'audio monté."""
    import subprocess
    d = json.loads((ROOT / "audio" / f"audio{src}.words.json").read_text(encoding="utf-8"))
    words, starts, t = [], [], 0.0
    parts, filt = [], []
    for k, (s, e) in enumerate(segs):
        starts.append(round(t, 3))
        for w in d["transcription"]:
            ws, we = w["offsets"]["from"] / 1000, w["offsets"]["to"] / 1000
            if s - 0.02 <= ws < e:
                words.append({"text": w["text"], "offsets": {"from": int((ws - s + t) * 1000), "to": int((min(we, e) - s + t) * 1000)}})
        filt.append(f"[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={e - s - 0.05:.3f}:d=0.05,apad=pad_dur={gap}[a{k}]")
        parts.append(f"[a{k}]")
        t += (e - s) + gap
    fc = ";".join(filt) + ";" + "".join(parts) + f"concat=n={len(segs)}:v=0:a=1[out]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(ROOT / "audio" / f"audio{src}.mp3"), "-filter_complex", fc,
                    "-map", "[out]", "-ar", "44100", "-b:a", "192k", str(ROOT / "audio" / f"audio{out}.mp3")], check=True)
    (ROOT / "audio" / f"audio{out}.words.json").write_text(json.dumps({"transcription": words}, ensure_ascii=False), encoding="utf-8")
    return starts, round(t - gap, 3)
