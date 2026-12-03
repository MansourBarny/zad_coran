"""Fabrique un reel Coran pour @nourun.alaa.nour à partir d'une spec JSON.

usage : python nour/engine/nour.py nour/specs/<id>.json [--frames 0,5,20] [--preview SECONDES]

Chaîne : texte QPC Hafs + traduction (api.quran.com) -> horodatage mot par mot du
récitateur (api.qurancdn.com) -> découpe de l'audio du chapitre -> mise en page
(Chromium, police KFGQPC Hafs) -> fond vidéo Mixkit étalonné -> composition image
par image (mot récité en doré) -> encodage H.264 + AAC.
"""
import json, math, os, re, subprocess, sys, pathlib, hashlib
import numpy as np
import cv2
from PIL import Image

NOUR = pathlib.Path(__file__).resolve().parent.parent
ROOT = NOUR.parent
DATA = NOUR / "data"
CACHE = NOUR / "cache"          # téléchargements lourds (ignoré par Git)
WORK = NOUR / "work"            # fichiers intermédiaires (ignoré par Git)
FW, FH, FPS = 1080, 1920, 30
HANDLE = "@nourun.alaa.nour"
WAQF = set("ۖۗۘۙۚۛۜ")

# mise en page (pixels de l'image finale)
PAGE_Y, PAGE_H = 505, 640       # bloc du texte coranique
TR_Y, TR_H = 1150, 280          # traduction anglaise
QSIZE, QLINE = 96, 1.68         # police coranique : taille (modifiable par la spec : "qsize") et interligne
MAXW, MAXLINES = 900, 3         # largeur utile d'une ligne, lignes par page
DIM = 0.36                      # opacité des mots pas encore récités
END_CARD = 2.4                  # durée de la carte de fin (s)
GOLD = "#f6cf72"


def sh(cmd, **kw):
    subprocess.run(cmd, check=True, **kw)


def fetch(url, out):
    out = pathlib.Path(out)
    if not out.exists() or out.stat().st_size == 0:
        out.parent.mkdir(parents=True, exist_ok=True)
        sh(["curl", "-sSfL", "--retry", "3", "-o", str(out), url])
    return out


# ---------------------------------------------------------------- données
def verse(ch, v):
    p = fetch(f"https://api.quran.com/api/v4/verses/by_key/{ch}:{v}?words=true"
              f"&word_fields=text_qpc_hafs,text_uthmani&translations=20,31&fields=text_qpc_hafs",
              DATA / f"v_{ch}_{v}.json")
    return json.load(open(p, encoding="utf-8"))["verse"]


def timings(rid, ch):
    p = fetch(f"https://api.qurancdn.com/api/qdc/audio/reciters/{rid}/audio_files?chapter={ch}&segments=true",
              DATA / f"qdc_{rid}_{ch}.json")
    af = json.load(open(p, encoding="utf-8"))["audio_files"][0]
    return af["audio_url"], {vt["verse_key"]: vt for vt in af["verse_timings"]}


def clean_tr(t):
    t = re.sub(r"<sup[^>]*>.*?</sup>", "", t)
    t = re.sub(r"<[^>]+>", "", t).strip()
    if t.count('"') % 2 == 1:           # guillemet ouvert dans un verset voisin
        t = t[:-1] if t.endswith('"') else (t[1:] if t.startswith('"') else t)
    return t.strip()


def build_words(spec):
    ch = spec["chapter"]
    url, vts = timings(spec["reciter_id"], ch)
    words, trs = [], {}
    for v in range(spec["from"], spec["to"] + 1):
        vd = verse(ch, v)
        trs[v] = clean_tr(next(t["text"] for t in vd["translations"] if t["resource_id"] == 20))
        segs = {}
        raw = sorted((s for s in vts[f"{ch}:{v}"]["segments"] if len(s) >= 3), key=lambda s: s[1])
        prev = None
        for k, s in enumerate(raw):
            i = int(s[0])
            # retour en arrière : vraie répétition seulement si la lecture reprend à la suite ;
            # sinon c'est la fin tenue du mot d'avant, mal étiquetée (ex. Alafasy, 39:53, « ٱللَّهِۚ »)
            if prev is not None and i < prev and not (k + 1 < len(raw) and int(raw[k + 1][0]) == i + 1):
                print(f"  ! segment {ch}:{v} étiqueté mot {i} ({s[1] / 1000:.2f}-{s[2] / 1000:.2f} s) rattaché au mot {prev}")
                a, _ = segs[prev][-1]
                segs[prev][-1] = (a, s[2] / 1000.0)
                continue
            segs.setdefault(i, []).append((s[1] / 1000.0, s[2] / 1000.0))
            prev = i
        for w in vd["words"]:
            if w["char_type_name"] == "word":
                txt = w["text_qpc_hafs"].replace("۞", "").strip()
                words.append(dict(v=v, pos=w["position"], text=txt, end=False,
                                  waqf=any(c in WAQF for c in txt),
                                  segs=sorted(segs.get(w["position"], []))))
            else:
                words.append(dict(v=v, pos=w["position"], text=w["text_qpc_hafs"], end=True, waqf=False, segs=[]))
    # mot sans horodatage : on l'interpole entre ses voisins
    for i, w in enumerate(words):
        if w["end"] or w["segs"]:
            continue
        print(f"  ! pas d'horodatage pour {ch}:{w['v']}:{w['pos']} {w['text']}")
        prev = next((x["segs"][-1][1] for x in reversed(words[:i]) if x["segs"]), None)
        nxt = next((x["segs"][0][0] for x in words[i + 1:] if x["segs"]), None)
        if prev is not None and nxt is not None:
            w["segs"] = [(prev, nxt)]
    return url, vts, words, trs


def cut_audio(spec, url, vts, words, wdir):
    ch = spec["chapter"]
    mp3 = fetch(url, CACHE / f"audio_{spec['reciter_id']}_{ch}.mp3")
    first = min(s for w in words for s, e in w["segs"])
    last = max(e for w in words for s, e in w["segs"])
    pv, nv = vts.get(f"{ch}:{spec['from'] - 1}"), vts.get(f"{ch}:{spec['to'] + 1}")
    prev_end = max((s[2] / 1000 for s in pv["segments"] if len(s) >= 3), default=0) if pv else 0
    next_start = min((s[1] / 1000 for s in nv["segments"] if len(s) >= 3), default=1e9) if nv else 1e9
    t0 = max(0.0, first - min(0.15, max(0.0, (first - prev_end) / 2)))
    t1 = min(last + spec.get("tail", 0.9), next_start - 0.3)
    # la voix doit partir dès l'image 0 : on saute le silence de tête s'il y en a un
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-t", "2", "-i", str(mp3), "-ac", "1",
                          "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(pcm, np.int16).astype(np.float32)
    rms = np.sqrt(np.convolve(x ** 2, np.ones(160) / 160, "same")[::160])
    loud = np.nonzero(rms > 32768 * 10 ** (-38 / 20))[0]
    if len(loud) and loud[0] * 0.01 > 0.2:
        print(f"  silence de tête : {loud[0] * 0.01:.2f} s coupés")
        t0 += loud[0] * 0.01 - 0.08
    rec = t1 - t0
    wav = wdir / "audio.wav"
    # -ss/-t AVANT -i : la frise des filtres (fondu) part alors du début de l'extrait
    sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0:.3f}", "-t", f"{rec:.3f}", "-i", str(mp3),
        "-af", f"loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=out:st={max(0, rec - 0.45):.3f}:d=0.45,apad=pad_dur={END_CARD}",
        "-ar", "44100", "-ac", "2", str(wav)])
    for w in words:
        w["segs"] = [(max(0.0, s - t0), e - t0) for s, e in w["segs"]]
    return wav, rec, last - t0


# ---------------------------------------------------------------- mise en page
_SP = 0.0


def measure(words, wdir):
    """largeur de chaque mot et de l'espace, mesurées dans Chromium avec la vraie police"""
    global _SP
    html = '<div class="white"><div class="page"><div class="ln">' + " ".join(
        f'<span data-w="{i}">{esc(w["text"])}</span>' for i, w in enumerate(words)) + "</div></div></div>"
    out = wdir / "measure.png"
    jf = wdir / "measure.json"
    json.dump(dict(css=fonts_css() + ".page{width:60000px!important;justify-content:flex-start!important}",
                   jobs=[dict(out=str(out), width=1200, height=PAGE_H, html=html)],
                   result=str(wdir / "measure_rects.json")), open(jf, "w"), ensure_ascii=False)
    sh(["node", str(NOUR / "engine" / "layers.js"), str(jf)])
    rs = {int(r["id"]): r for r in json.load(open(wdir / "measure_rects.json"))[str(out)]}
    for i, w in enumerate(words):
        w["w"] = rs[i]["w"]
    gaps = [rs[i]["x"] - (rs[i + 1]["x"] + rs[i + 1]["w"]) for i in range(len(words) - 1)]
    _SP = float(np.median(gaps))


def _uw(words, u):
    return sum(words[i]["w"] for i in u) + _SP * (len(u) - 1)


def lines_of(words, idx):
    """coupe une suite de mots en lignes : un verset court reste entier sur sa ligne,
    le numéro d'ayah reste toujours collé au mot d'avant"""
    units, cur = [], []
    for i in idx:
        cur.append(i)
        if not (words[i]["end"] is False and idx.index(i) + 1 < len(idx) and words[idx[idx.index(i) + 1]]["end"]):
            units.append(cur); cur = []
    if cur:
        units.append(cur)
    merged, verse = [], []                   # regroupe les mots d'un même verset s'il tient sur une ligne
    for u in units + [None]:
        if u is not None and (not verse or words[verse[0][0]]["v"] == words[u[0]]["v"]):
            verse.append(u); continue
        flat = [i for x in verse for i in x]
        if flat and _uw(words, flat) <= MAXW:
            merged.append(flat)
        else:
            merged += verse
        verse = [u] if u is not None else []
    units = merged
    vwidth = {}
    for u in units:
        vwidth[words[u[0]]["v"]] = vwidth.get(words[u[0]]["v"], -_SP) + _uw(words, u) + _SP
    lines, line, lw = [], [], 0.0
    for k, u in enumerate(units):
        uw = _uw(words, u)
        add = uw + (_SP if line else 0)
        v = words[u[0]]["v"]
        starts_verse = line and words[line[-1]]["v"] != v
        # un verset commence sur une nouvelle ligne s'il ne tient pas en entier dans la place restante
        if line and (lw + add > MAXW or (starts_verse and lw + _SP + vwidth[v] > MAXW)):
            lines.append(line); line, lw = list(u), uw
        else:
            line += u; lw += add
    if line:
        lines.append(line)
    return lines


def paginate(spec, words):
    vs = {}
    for i, w in enumerate(words):
        vs.setdefault(w["v"], []).append(i)
    groups = [list(range(a, b + 1)) for a, b in spec["pages"]] if spec.get("pages") else [[v] for v in vs]
    pages = []
    for g in groups:
        idx = [i for v in g for i in vs[v]]
        if len(lines_of(words, idx)) <= MAXLINES:
            pages.append(idx); continue
        # trop long : on coupe aux signes de pause (waqf), puis au mot si besoin
        chunks, cur = [], []
        for i in idx:
            cur.append(i)
            nxt_end = idx.index(i) + 1 < len(idx) and words[idx[idx.index(i) + 1]]["end"]
            if words[i]["end"] or (words[i]["waqf"] and not nxt_end):
                chunks.append(cur); cur = []
        if cur:
            chunks.append(cur)
        page = []
        for c in chunks:
            forced = page and f"{words[page[-1]]['v']}:{words[page[-1]]['pos']}" in spec.get("breaks", [])
            if page and (forced or len(lines_of(words, page + c)) > MAXLINES):
                pages.append(page); page = []
            page = page + c
            while len(lines_of(words, page)) > MAXLINES:
                ls = lines_of(words, page)
                k = math.ceil(len(ls) / MAXLINES)
                cut = sum(len(L) for L in ls[:math.ceil(len(ls) / k)])
                pages.append(page[:cut]); page = page[cut:]
        if page:
            pages.append(page)
    return pages


def fonts_css():
    zf, nf = ROOT / "fonts", NOUR / "fonts"
    return f"""
@font-face{{font-family:HF;src:url(file://{nf}/UthmanicHafs1Ver18.ttf)}}
@font-face{{font-family:Naskh;src:url(file://{zf}/NotoNaskhArabic.ttf);font-weight:400 700}}
@font-face{{font-family:Lora;src:url("file://{nf}/Lora[wght].ttf");font-weight:400 700}}
@font-face{{font-family:LoraIt;src:url("file://{nf}/Lora-Italic[wght].ttf");font-weight:400 700}}
.page{{position:absolute;left:0;top:0;width:{FW}px;height:{PAGE_H}px;display:flex;flex-direction:column;
  justify-content:center;align-items:center;direction:rtl;font-family:HF;font-size:{QSIZE}px;line-height:{QLINE}}}
.ln{{white-space:nowrap}}
.white .page{{color:#fff;text-shadow:0 3px 16px rgba(0,0,0,.65),0 0 2px rgba(0,0,0,.4)}}
.gold .page{{color:{GOLD};text-shadow:0 0 24px rgba(246,207,114,.55),0 3px 14px rgba(0,0,0,.6)}}
.tr{{position:absolute;top:0;left:110px;width:860px;text-align:center;font-family:LoraIt;font-weight:500;
  color:#f3ecdc;text-shadow:0 2px 12px rgba(0,0,0,.85)}}
.abs{{position:absolute;left:0;width:{FW}px;text-align:center}}
.hook{{font-family:Naskh;font-weight:700;font-size:60px;line-height:1.35;color:#fff;direction:rtl;
  text-shadow:0 3px 18px rgba(0,0,0,.8)}}
.hooken{{font-family:LoraIt;font-weight:500;font-size:33px;color:rgba(255,255,255,.86);text-shadow:0 2px 12px rgba(0,0,0,.85)}}
.g{{color:{GOLD}}}
.orn{{left:390px;width:300px;height:2px;background:linear-gradient(90deg,transparent,{GOLD},transparent)}}
.pillw{{display:flex;justify-content:center}}
.pill{{font-family:Naskh;font-weight:600;font-size:32px;color:{GOLD};direction:rtl;padding:6px 30px 10px;
  border:1.5px solid rgba(246,207,114,.55);border-radius:40px;background:rgba(0,0,0,.30)}}
.rec{{font-family:Naskh;font-weight:500;font-size:31px;color:rgba(255,255,255,.9);direction:rtl;text-shadow:0 2px 10px rgba(0,0,0,.85)}}
.rec i{{font-family:LoraIt;font-size:27px;color:rgba(255,255,255,.75)}}
.handle{{font-family:Lora;font-weight:600;font-size:30px;color:{GOLD};letter-spacing:.5px;text-shadow:0 2px 10px rgba(0,0,0,.85)}}
.cta{{font-family:Naskh;font-weight:700;font-size:58px;line-height:1.45;color:#fff;direction:rtl;text-shadow:0 3px 18px rgba(0,0,0,.85)}}
.ctaen{{font-family:LoraIt;font-weight:500;font-size:34px;color:rgba(255,255,255,.88);text-shadow:0 2px 12px rgba(0,0,0,.85)}}
.cta2{{font-family:Naskh;font-weight:600;font-size:42px;color:{GOLD};direction:rtl;text-shadow:0 3px 14px rgba(0,0,0,.85)}}
"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def rich(parts):
    """[["texte", "w"|"g"], ...] -> html (g = mot doré)"""
    return "".join(f'<span class="g">{esc(t)}</span>' if k == "g" else esc(t) for t, k in parts)


def page_html(words, idx):
    out = []
    for L in lines_of(words, idx):
        out.append('<div class="ln">' + " ".join(f'<span data-w="{i}">{esc(words[i]["text"])}</span>' for i in L) + "</div>")
    return '<div class="page">' + "".join(out) + "</div>"


def ui_html(spec):
    hook = spec["hook"]
    return f"""
<div class="abs hook" style="top:{hook.get('y', 215)}px">{rich(hook['ar'])}</div>
<div class="abs hooken" style="top:{hook.get('y', 215) + 112}px">{esc(hook['en'])}</div>
<div class="abs orn" style="top:{hook.get('y', 215) + 172}px"></div>
<div class="abs pillw" style="top:{hook.get('y', 215) + 196}px"><div class="pill">{esc(spec['surah_label'])}</div></div>
<div class="abs rec" style="top:1440px">بصوت القارئ {esc(spec['reciter_ar'])} · <i>{esc(spec['reciter_en'])}</i></div>
<div class="abs handle" style="top:1498px">{HANDLE}</div>"""


def cta_html(spec):
    c = spec.get("cta", {})
    ar = c.get("ar", [["شارِكها… لعلّها تكون لك ", "w"], ["صدقةً جارية", "g"]])
    return f"""
<div class="abs cta" style="top:740px">{rich(ar)}</div>
<div class="abs ctaen" style="top:910px">{esc(c.get('en', 'Share it — it may be a sadaqah jariyah for you'))}</div>
<div class="abs cta2" style="top:1035px">تابِعنا لآيةٍ كلَّ يوم</div>
<div class="abs ctaen" style="top:1112px">Follow for a verse every day</div>"""


def render_layers(spec, words, pages, trs, wdir):
    jobs = []
    for p, idx in enumerate(pages):
        for var in ("white", "gold"):
            jobs.append(dict(out=str(wdir / f"page{p}_{var}.png"), width=FW, height=PAGE_H,
                             html=f'<div class="{var}">{page_html(words, idx)}</div>'))
    tgroups = []                    # pages consécutives qui partagent un verset -> une traduction
    for p, idx in enumerate(pages):
        vs = sorted({words[i]["v"] for i in idx})
        if tgroups and set(vs) & set(tgroups[-1]["verses"]):
            tgroups[-1]["pages"].append(p); tgroups[-1]["verses"] = sorted(set(tgroups[-1]["verses"]) | set(vs))
        else:
            tgroups.append(dict(pages=[p], verses=vs))
    for g, tg in enumerate(tgroups):
        text = " ".join(trs[v] for v in tg["verses"])
        size = 36 if len(text) < 170 else (33 if len(text) < 240 else 30)
        jobs.append(dict(out=str(wdir / f"tr{g}.png"), width=FW, height=TR_H,
                         html=f'<div class="tr" style="font-size:{size}px;line-height:1.42">{esc(text)}</div>'))
    jobs.append(dict(out=str(wdir / "ui.png"), width=FW, height=FH, html=ui_html(spec)))
    jobs.append(dict(out=str(wdir / "cta.png"), width=FW, height=FH, html=cta_html(spec)))
    jf = wdir / "jobs.json"
    json.dump(dict(css=fonts_css(), jobs=jobs, result=str(wdir / "rects.json")), open(jf, "w"), ensure_ascii=False)
    sh(["node", str(NOUR / "engine" / "layers.js"), str(jf)])
    rects = json.load(open(wdir / "rects.json"))
    for k, rs in rects.items():
        for r in rs:
            if r["x"] < 30 or r["x"] + r["w"] > FW - 30:
                print(f"  ! débordement {pathlib.Path(k).name} mot {r['id']} x={r['x']:.0f} w={r['w']:.0f}")
    return rects, tgroups


# ---------------------------------------------------------------- fond vidéo
def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height:format=duration", "-of", "json", str(path)],
                         capture_output=True, text=True, check=True).stdout
    j = json.loads(out)
    return j["streams"][0]["width"], j["streams"][0]["height"], float(j["format"]["duration"])


def prep_bg(spec, D, wdir):
    b = spec["bg"]
    src = fetch(f"https://assets.mixkit.co/videos/{b['id']}/{b['id']}-{b['res']}.mp4", CACHE / f"mixkit_{b['id']}.mp4")
    w, h, dur = probe(src)
    cw = int(h * 9 / 16) // 2 * 2
    x = int(min(max(0, b.get("cx", 0.5) * w - cw / 2), w - cw))
    ss = b.get("ss", 0.0)
    f = [f"crop={cw}:{h}:{x}:0"]
    scale = f"scale={FW}:{FH}:flags=lanczos"
    if b.get("mode") == "interp":       # ralenti avec interpolation de mouvement, à la durée exacte
        factor = (D + 0.3) / (dur - ss - 0.1)
        mi = f"setpts={factor:.4f}*PTS,minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
        f += [mi, scale] if cw < FW else [scale, mi]
    else:
        f += [scale, f"fps={FPS}"]
    f.append(b.get("eq", "eq=saturation=0.9"))
    if b.get("blur"):
        f.append(f"gblur=sigma={b['blur']}")
    keyb = {k: b.get(k) for k in ("id", "res", "cx", "ss", "mode", "eq", "blur")}
    key = hashlib.md5(json.dumps([keyb, round(D, 2)], sort_keys=True).encode()).hexdigest()[:10]
    raw = CACHE / f"bg_{spec['id']}_{key}.raw"
    if not raw.exists():
        print("  fond :", ",".join(f))
        sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss}", "-i", str(src), "-vf", ",".join(f),
            "-an", "-f", "rawvideo", "-pix_fmt", "rgb24", str(raw) + ".part"])
        os.replace(str(raw) + ".part", raw)
    n = raw.stat().st_size // (FW * FH * 3)
    return np.memmap(raw, dtype=np.uint8, mode="r", shape=(n, FH, FW, 3))


class Background:
    def __init__(self, spec, D, wdir):
        self.b = spec["bg"]; self.D = D
        self.fr = prep_bg(spec, D, wdir)
        self.n = len(self.fr)
        yy = np.linspace(0, 1, FH)[:, None]; xx = np.linspace(-1, 1, FW)[None, :]
        dim = self.b.get("dim", 0.55)
        prof = dim * (1 - self.b.get("top", 0.25) * np.clip((0.30 - yy) / 0.30, 0, 1))
        vig = 1 - self.b.get("vig", 0.35) * ((xx ** 2) * 0.6 + ((yy - 0.5) * 2) ** 2 * 0.4)
        self.mask = (prof * vig).astype(np.float32)[..., None]

    def src_index(self, t):
        mode = self.b.get("mode", "linear")
        last = self.n - 1
        if mode == "interp":
            return min(t * FPS, last)
        if mode == "pingpong":
            u = (t * self.b.get("speed", 1.0) * FPS) % (2 * last)
            return u if u <= last else 2 * last - u
        speed = min(self.b.get("speed", 1.0), (last - 1) / max(1, self.D * FPS))
        return min(t * FPS * speed, last)

    def frame(self, t):
        fi = self.src_index(t)
        i0 = int(fi); a = fi - i0
        f = self.fr[i0].astype(np.float32)
        if a > 0.01 and i0 + 1 < self.n:
            f = f * (1 - a) + self.fr[i0 + 1].astype(np.float32) * a
        z = self.b.get("zoom0", 1.0) + (self.b.get("zoom1", 1.07) - self.b.get("zoom0", 1.0)) * (t / self.D)
        cx, cy = FW / 2, FH * 0.45
        M = np.float32([[z, 0, cx - z * cx], [0, z, cy - z * cy]])
        f = cv2.warpAffine(f, M, (FW, FH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        return f * self.mask


# ---------------------------------------------------------------- calques
def load_pm(path):
    """PNG RGBA -> (y0, x0, rgb prémultiplié float32, alpha float32) recadré sur le contenu"""
    im = Image.open(path).convert("RGBA")
    bb = im.getchannel("A").getbbox() or (0, 0, 1, 1)
    a = np.asarray(im.crop(bb), dtype=np.float32) / 255.0
    return bb[1], bb[0], a[..., :3] * a[..., 3:4] * 255.0, a[..., 3]


def blend(frame, y, x, rgb, alpha, k=1.0):
    if k <= 0.003:
        return
    h, w = alpha.shape
    y0, x0 = max(0, y), max(0, x)
    y1, x1 = min(FH, y + h), min(FW, x + w)
    if y1 <= y0 or x1 <= x0:
        return
    r = rgb[y0 - y:y1 - y, x0 - x:x1 - x]; a = alpha[y0 - y:y1 - y, x0 - x:x1 - x]
    reg = frame[y0:y1, x0:x1]
    reg *= (1 - a * k)[..., None]
    reg += r * k


def smooth(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


class Page:
    def __init__(self, wdir, p, idx, words, rects):
        wi = Image.open(wdir / f"page{p}_white.png").convert("RGBA")
        gi = Image.open(wdir / f"page{p}_gold.png").convert("RGBA")
        bb = wi.getchannel("A").getbbox()
        bg_ = gi.getchannel("A").getbbox()
        bb = (min(bb[0], bg_[0]), min(bb[1], bg_[1]), max(bb[2], bg_[2]), max(bb[3], bg_[3]))
        self.x0, self.y0 = bb[0], bb[1]
        def pm(im):
            a = np.asarray(im.crop(bb), dtype=np.float32) / 255.0
            return a[..., :3] * a[..., 3:4] * 255.0, a[..., 3]
        self.wrgb, self.wa = pm(wi)
        self.grgb, self.ga = pm(gi)
        H, W = self.wa.shape
        self.idx = idx
        self.masks = []
        for r in rects[str(wdir / f"page{p}_white.png")]:
            i = int(r["id"])
            m = np.zeros((H, W), np.float32)
            xa, xb = int(r["x"] - 12 - self.x0), int(r["x"] + r["w"] + 12 - self.x0)
            ya, yb = int(r["y"] - 6 - self.y0), int(r["y"] + r["h"] + 6 - self.y0)
            m[max(0, ya):max(0, yb), max(0, xa):max(0, xb)] = 1
            m = cv2.GaussianBlur(m, (0, 0), 5)
            self.masks.append((i, m))
        self.msum = np.maximum(1.0, sum(m for _, m in self.masks))
        segs = [s for i in idx for s in words[i]["segs"]]
        self.start = min(s for s, e in segs); self.end = max(e for s, e in segs)

    def layer(self, levels):
        """levels[i] = (blanc, doré) -> (rgb prémultiplié, alpha)"""
        Wm = np.zeros_like(self.wa); Gm = np.zeros_like(self.wa)
        for i, m in self.masks:
            wl, gl = levels[i]
            if wl: Wm += m * wl
            if gl: Gm += m * gl
        Wm /= self.msum; Gm /= self.msum
        rgb = self.wrgb * Wm[..., None] + self.grgb * Gm[..., None]
        a = self.wa * Wm + self.ga * Gm
        return rgb, np.minimum(a, 1.0)


def word_levels(words, t):
    """(niveau du blanc, niveau du doré) de chaque mot à l'instant t"""
    ev = sorted((s, e, i) for i, w in enumerate(words) for s, e in w["segs"])
    lv = {}
    gold = {}
    for k, (s, e, i) in enumerate(ev):
        nxt = ev[k + 1][0] if k + 1 < len(ev) else e + 0.6
        end = nxt if nxt - e < 0.7 else e + 0.35
        g = smooth((t - s + 0.04) / 0.08) * (1 - smooth((t - end) / 0.16))
        gold[i] = max(gold.get(i, 0.0), g)
    first = {}
    for s, e, i in ev:
        first.setdefault(i, s)
    for i, w in enumerate(words):
        if w["end"]:                    # numéro d'ayah : suit le dernier mot du verset
            j = i - 1
            reached = smooth((t - words[j]["segs"][-1][1]) / 0.25) if words[j]["segs"] else 1
            lv[i] = (DIM + (1 - DIM) * reached, 0.0)
            continue
        reached = smooth((t - first.get(i, 1e9) + 0.04) / 0.2)
        g = gold.get(i, 0.0)
        base = DIM + (1 - DIM) * reached
        lv[i] = (base * (1 - g), g)
    return lv


class Particles:
    def __init__(self, n=34, seed=7):
        rng = np.random.default_rng(seed)
        self.p = [dict(x=rng.uniform(40, FW - 40), y=rng.uniform(0, FH), vy=rng.uniform(10, 28),
                       amp=rng.uniform(8, 30), fr=rng.uniform(0.1, 0.35), ph=rng.uniform(0, 6.28),
                       r=rng.uniform(1.6, 4.2), a=rng.uniform(0.25, 0.7), tw=rng.uniform(0.5, 1.6)) for _ in range(n)]
        self.spr = {}

    def sprite(self, r):
        k = round(r * 2) / 2
        if k not in self.spr:
            s = int(k * 7) | 1
            yy, xx = np.mgrid[:s, :s] - s // 2
            g = np.exp(-(xx ** 2 + yy ** 2) / (2 * (k * 1.1) ** 2)).astype(np.float32)
            self.spr[k] = g[..., None] * np.float32([255, 214, 150])[None, None]
        return self.spr[k]

    def draw(self, frame, t, k=1.0):
        for q in self.p:
            y = (q["y"] - q["vy"] * t) % (FH + 60) - 30
            x = q["x"] + q["amp"] * math.sin(q["fr"] * t * 6.28 + q["ph"])
            a = q["a"] * (0.65 + 0.35 * math.sin(q["tw"] * t * 6.28 + q["ph"])) * k
            s = self.sprite(q["r"]); h = s.shape[0]
            ya, xa = int(y) - h // 2, int(x) - h // 2
            if ya < 0 or xa < 0 or ya + h > FH or xa + h > FW:
                continue
            frame[ya:ya + h, xa:xa + h] += s * a


# ---------------------------------------------------------------- rendu
def main():
    spec_path = pathlib.Path(sys.argv[1])
    spec = json.load(open(spec_path, encoding="utf-8"))
    args = sys.argv[2:]
    frames_only = [float(x) for x in args[args.index("--frames") + 1].split(",")] if "--frames" in args else None
    preview = float(args[args.index("--preview") + 1]) if "--preview" in args else None
    wdir = WORK / spec["id"]; wdir.mkdir(parents=True, exist_ok=True)
    global QSIZE
    QSIZE = spec.get("qsize", QSIZE)

    url, vts, words, trs = build_words(spec)
    wav, rec, last_word = cut_audio(spec, url, vts, words, wdir)
    D = rec + END_CARD
    measure(words, wdir)
    pages = paginate(spec, words)
    rects, tgroups = render_layers(spec, words, pages, trs, wdir)
    P = [Page(wdir, p, idx, words, rects) for p, idx in enumerate(pages)]
    T = [load_pm(wdir / f"tr{g}.png") for g in range(len(tgroups))]
    UI = load_pm(wdir / "ui.png"); CTA = load_pm(wdir / "cta.png")
    print(f"{spec['id']} : récitation {rec:.1f} s, total {D:.1f} s, {len(pages)} pages")
    for p, pg in enumerate(P):
        print(f"  page {p} {pg.start:6.2f}-{pg.end:6.2f}  " + " ".join(words[i]["text"] for i in pg.idx))

    # fenêtres d'affichage : fondu enchaîné au milieu du silence entre deux pages
    bounds = [0.0]
    for a, b in zip(P, P[1:]):
        bounds.append(min(max((a.end + b.start) / 2, a.end + 0.05), b.start - 0.12))
    end_text = last_word + 0.55
    bounds.append(end_text)
    XF = 0.24

    def page_alpha(p, t):
        a0, a1 = bounds[p], bounds[p + 1]
        fin = 1.0 if p == 0 else smooth((t - a0) / XF)
        last = p == len(P) - 1
        fout = 1.0 - smooth((t - a1 + (0 if last else XF)) / (0.5 if last else XF))
        return fin * fout

    tg_of = {p: g for g, tg in enumerate(tgroups) for p in tg["pages"]}

    bg = Background(spec, D, wdir)
    parts = Particles()

    def compose(t):
        fr = bg.frame(t)
        parts.draw(fr, t, 0.9)
        lv = word_levels(words, t)
        tal = {}
        for p, pg in enumerate(P):
            a = page_alpha(p, t)
            if a <= 0.003:
                continue
            g = tg_of[p]; tal[g] = max(tal.get(g, 0.0), a)
            rgb, al = pg.layer(lv)
            dy = int(round((1 - a) * (18 if (p and t < bounds[p] + XF + 0.01) else -18)))
            blend(fr, PAGE_Y + pg.y0 + dy, pg.x0, rgb, al, a)
        for g, a in tal.items():
            y, x, rgb, al = T[g]
            blend(fr, TR_Y + y, x, rgb, al, a)
        y, x, rgb, al = UI
        blend(fr, y, x, rgb, al, 1.0)
        ca = smooth((t - end_text - 0.25) / 0.55)
        if ca > 0:
            y, x, rgb, al = CTA
            blend(fr, y, x, rgb, al, ca)
        return np.clip(fr, 0, 255).astype(np.uint8)

    if frames_only is not None:
        for t in frames_only:
            Image.fromarray(compose(t)).save(wdir / f"frame_{t:05.2f}.jpg", quality=92)
        print("images :", wdir)
        return

    out_dir = NOUR / "reels"; out_dir.mkdir(exist_ok=True)
    out = out_dir / f"{spec['id']}.mp4" if preview is None else wdir / "preview.mp4"
    dur = D if preview is None else min(D, preview)
    n = int(round(dur * FPS))
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{FW}x{FH}",
                            "-r", str(FPS), "-i", "-", "-i", str(wav), "-t", f"{dur:.3f}",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-maxrate", "7M", "-bufsize", "14M",
                            "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", str(out)],
                           stdin=subprocess.PIPE)
    for k in range(n):
        enc.stdin.write(compose(k / FPS).tobytes())
        if k % 150 == 0:
            print(f"  {k}/{n}", flush=True)
    enc.stdin.close(); enc.wait()
    if preview is None:
        cov = NOUR / "covers"; cov.mkdir(exist_ok=True)
        Image.fromarray(compose(0.0)).save(cov / f"{spec['id']}_cover.jpg", quality=93)
    print("ok :", out)


if __name__ == "__main__":
    main()
