"""Reel « clip sur fond » : une vidéo existante posée dans une carte arrondie sur le fond
assets_bg/brain_bg.jpg, avec un titre-hook en haut, des sous-titres optionnels et le tag @zad_coran.

Usage (depuis la racine du projet) :
    python engine/clip_reel.py engine/clips/reel4_nima.json            # rendu complet -> reels/<id>.mp4
    python engine/clip_reel.py engine/clips/reel4_nima.json --preview  # une image -> work/clips/<id>/preview.jpg

Spec JSON :
{
  "id": "reel4_nima", "src": "inbox/vid/v1_nima.mp4",
  "crop": [x, y, w, h],            # zone gardée de la vidéo source (avant mise à l'échelle)
  "delogo": [[x, y, w, h], ...],   # logos de chaîne à effacer (coordonnées source)
  "hook": ["ligne 1", "ligne 2"],  # *mot* = mot en doré
  "subs": [[t0, t1, "texte"], ...],# optionnel : sous-titres dans le bas de la carte
  "foot": "texte sous la carte"     # optionnel
}
"""
import json, sys, pathlib, subprocess, shutil, glob, os
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
W, H = 1080, 1920
CARD_W = 560            # largeur de la carte vidéo
CARD_Y = 470            # haut de la carte
RADIUS = 34
GOLD = "#F2C46D"


def ffmpeg_bin(name="ffmpeg"):
    p = shutil.which(name)
    if p:
        return p
    hits = glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Packages\*FFmpeg*\*\bin\%s.exe" % name))
    return hits[0]


def hook_html(lines):
    out = []
    for ln in lines:
        parts = ln.split("*")
        s = "".join(f'<span class="g">{p}</span>' if i % 2 else p for i, p in enumerate(parts))
        out.append(f"<div>{s}</div>")
    return "".join(out)


PAGE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Naskh;src:url('FONTDIR/NotoNaskhArabic.ttf');font-weight:100 900}
@font-face{font-family:Ruqaa;src:url('FONTDIR/ArefRuqaa-Bold.ttf')}
html,body{margin:0;background:transparent}
#c{position:relative;width:1080px;height:1920px;overflow:hidden}
#hook{position:absolute;left:60px;right:60px;top:HOOKTOPpx;text-align:center;direction:rtl;
 font-family:Naskh;font-weight:800;font-size:HOOKSZpx;line-height:1.38;color:#fff;
 text-shadow:0 4px 18px rgba(0,0,0,.95),0 0 3px rgba(0,0,0,.9)}
#hook .g{color:GOLD}
#rule{position:absolute;left:50%;transform:translateX(-50%);top:RULEYpx;width:170px;height:4px;border-radius:2px;
 background:linear-gradient(90deg,transparent,GOLD,transparent)}
#card{position:absolute;left:CXpx;top:CYpx;width:CWpx;height:CHpx;border-radius:RADpx;
 border:3px solid rgba(242,196,109,.85);box-sizing:border-box;
 box-shadow:0 0 34px rgba(242,196,109,.35),0 18px 60px rgba(0,0,0,.85)}
#tag{position:absolute;left:0;right:0;top:TAGYpx;text-align:center;font-family:Segoe UI,Arial,sans-serif;font-weight:600;
 font-size:34px;color:rgba(255,255,255,.88);letter-spacing:1px;text-shadow:0 2px 10px #000}
#foot{position:absolute;left:50%;transform:translateX(-50%);top:FOOTYpx;white-space:nowrap;direction:rtl;font-family:Naskh;font-weight:700;
 font-size:38px;color:#fff;padding:6px 34px 10px;border-radius:40px;background:rgba(0,0,0,.62);
 border:2px solid rgba(242,196,109,.7);text-shadow:0 2px 8px #000}
#sub{position:absolute;left:40px;width:1000px;top:0;text-align:center;direction:rtl;font-family:Naskh;font-weight:800;
 font-size:SUBSZpx;line-height:1.38;color:#fff;padding:0 10px;box-sizing:border-box;
 text-shadow:0 0 6px #000,0 0 6px #000,0 0 10px #000,0 4px 16px #000}
</style></head><body><div id="c">BODY</div></body></html>"""


def build_page(spec, geo, body):
    rep = {"FONTDIR": (ROOT / "fonts").as_uri(), "GOLD": GOLD, "HOOKTOP": str(spec.get("hook_top", 150)),
           "HOOKSZ": str(spec.get("hook_size", 76)), "RULEY": str(CARD_Y - 30),
           "CX": str(geo["cx"]), "CY": str(geo["cy"]), "CW": str(geo["cw"]), "CH": str(geo["ch"]),
           "RAD": str(RADIUS), "SUBSZ": str(spec.get("sub_size", 52)), "TAGY": str(geo["cy"] - 66), "FOOTY": str(geo["cy"] + geo["ch"] + 186),
           "BODY": body}
    html = PAGE
    for k, v in rep.items():
        html = html.replace(k, v)
    return html


def load(pg, out, html):
    f = out / "page.html"
    f.write_text(html, encoding="utf-8")
    pg.goto(f.as_uri())
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(120)


def render_assets(spec, geo, out):
    with sync_playwright() as p:
        br = p.chromium.launch(channel="chrome")
        pg = br.new_page(viewport={"width": W, "height": H})
        # calque fixe : hook, filet doré, cadre de la carte, tag, pied
        body = f'<div id="hook">{hook_html(spec["hook"])}</div><div id="card"></div>' \
               f'<div id="tag">@zad_coran</div>'
        if spec.get("foot"):
            body += f'<div id="foot">{spec["foot"]}</div>'
        load(pg, out, build_page(spec, geo, body))
        pg.screenshot(path=str(out / "overlay.png"), omit_background=True)
        # sous-titres : un PNG par réplique, collé en bas de la carte
        subs = []
        for i, (t0, t1, txt) in enumerate(spec.get("subs", [])):
            load(pg, out, build_page(spec, geo, f'<div id="sub">{txt}</div>'))
            bb = pg.evaluate("(()=>{const r=document.getElementById('sub').getBoundingClientRect();return [r.width,r.height]})()")
            h = int(bb[1]) + 16
            y = geo["cy"] + geo["ch"] + 22          # sous la carte, hors de la vidéo
            pg.evaluate(f"document.getElementById('sub').style.top='{y + 8}px'")
            fn = out / f"sub{i:02d}.png"
            pg.screenshot(path=str(fn), omit_background=True, clip={"x": 30, "y": y, "width": 1020, "height": h})
            geo_x = 30
            subs.append({"png": fn.name, "x": geo_x, "y": y, "t0": t0, "t1": t1})
        br.close()
    # masque aux coins arrondis
    m = Image.new("L", (geo["cw"] * 4, geo["ch"] * 4), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, geo["cw"] * 4 - 1, geo["ch"] * 4 - 1], radius=RADIUS * 4, fill=255)
    m.resize((geo["cw"], geo["ch"]), Image.LANCZOS).save(out / "mask.png")
    return subs


def background(out, spec):
    """Fond : la tête est mise à l'échelle `bg_scale` et placée pour que le centre du crâne
    (point (380, 760) de l'image source 840x1500) tombe au centre de la carte vidéo."""
    src = ROOT / "assets_bg" / "brain_bg.jpg"
    im = Image.open(src).convert("RGB")
    sc = spec.get("bg_scale", 1.22)
    im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(spec.get("bg_color", 1.3))
    im = ImageEnhance.Brightness(im).enhance(spec.get("bg_bright", 1.12))
    # fondu vers le noir en bas de l'image (sinon coupure nette des fils du cou)
    fade = 320
    a = Image.new("L", im.size, 255)
    dr = ImageDraw.Draw(a)
    for i in range(fade):
        dr.line([(0, im.height - fade + i), (im.width, im.height - fade + i)], fill=int(255 * (1 - i / fade) ** 1.6))
    im.putalpha(a)
    cx, cy = spec["_card_center"]
    ox, oy = round(cx - 380 * sc), round(cy - 760 * sc)
    canvas = Image.new("RGB", (W, H), (0, 0, 0))
    canvas.paste(im, (ox, oy), im)
    canvas.save(out / "bg.png")


def main():
    spec_path = pathlib.Path(sys.argv[1])
    preview = "--preview" in sys.argv
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    out = ROOT / "work" / "clips" / spec["id"]
    out.mkdir(parents=True, exist_ok=True)
    cx, cy, cw, chh = spec["crop"]
    card_w = spec.get("card_w", CARD_W)
    card_h = round(card_w * chh / cw / 2) * 2
    geo = {"cx": (W - card_w) // 2, "cy": spec.get("card_y", CARD_Y), "cw": card_w, "ch": card_h}
    spec["_card_center"] = (geo["cx"] + geo["cw"] / 2, geo["cy"] + geo["ch"] / 2)
    background(out, spec)
    subs = render_assets(spec, geo, out)

    ff = ffmpeg_bin()
    inputs = ["-loop", "1", "-i", str(out / "bg.png"), "-i", str(ROOT / spec["src"]),
              "-loop", "1", "-i", str(out / "mask.png"), "-loop", "1", "-i", str(out / "overlay.png")]
    for s_ in subs:
        inputs += ["-loop", "1", "-i", str(out / s_["png"])]
    vf = []
    chain = "[1:v]"
    for i, (x, y, w, h) in enumerate(spec.get("delogo", [])):
        vf.append(f"{chain}delogo=x={x}:y={y}:w={w}:h={h}[dl{i}]")
        chain = f"[dl{i}]"
    eq = spec.get("eq", "contrast=1.06:brightness=0.01")
    vf.append(f"{chain}crop={cw}:{chh}:{cx}:{cy},scale={card_w}:{card_h}:flags=lanczos,eq={eq},fps=30,format=rgba[v]")
    vf.append("[2:v]format=gray[m]")
    vf.append("[v][m]alphamerge[vr]")
    vf.append(f"[0:v]fps=30,format=rgba[bg]")
    vf.append(f"[bg][vr]overlay={geo['cx']}:{geo['cy']}:shortest=1[a0]")
    vf.append("[a0][3:v]overlay=0:0:shortest=1[a1]")
    last = "[a1]"
    for k, s_ in enumerate(subs):
        nxt = f"[s{k}]"
        vf.append(f"{last}[{4 + k}:v]overlay={s_['x']}:{s_['y']}:shortest=1:enable='between(t,{s_['t0']},{s_['t1']})'{nxt}")
        last = nxt
    vf.append(f"{last}format=yuv420p[out]")
    dst = out / "preview.jpg" if preview else ROOT / "reels" / f"{spec['id']}.mp4"
    cmd = [ff, "-y", "-v", "error"] + inputs + ["-filter_complex", ";".join(vf), "-map", "[out]"]
    if preview:
        cmd += ["-ss", str(spec.get("preview_t", 1.0)), "-frames:v", "1", "-q:v", "2", str(dst)]
    else:
        cmd += ["-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-r", "30",
                "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", "-shortest", str(dst)]
    subprocess.run(cmd, check=True)
    if not preview:
        cov = ROOT / "covers" / f"{spec['id']}_cover.jpg"
        subprocess.run([ff, "-y", "-v", "error", "-i", str(dst), "-frames:v", "1", "-q:v", "2", str(cov)], check=True)
    print(dst)


if __name__ == "__main__":
    main()
