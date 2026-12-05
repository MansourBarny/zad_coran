"""Reel 7 — غزوة الخندق ومعجزة طعام جابر (audio7, 5:23) en 5 épisodes courts.

Nouveautés (2026-12-05) : ouverture à froid (la phrase la plus forte jouée d'abord, audio monté par
make_cut), aucune seconde muette, titre-hook animé dès l'image 0, caméra qui « attaque » chaque scène,
secousses / éclairs sur les mots forts, mot prononcé qui saute, barre de progression,
terrassiers animés (pioche qui frappe, poussière à l'impact), armée en marche.
Usage : python reel7.py [1 2 …]  (sans argument : toutes les parties)."""
import sys
from build import captions, write_spec, make_cut
from scenes import *

LRI, PDI = "⁦", "⁩"
H = f"{LRI}@zad_coran{PDI}"
SERIES = "غزوة الخندق"


# ---------------------------------------------------------------- décors propres à l'histoire
def camp(people=(), extra=(), kind="sunset"):
    """camp des coalisés : tentes, étendards, lances"""
    it = sky_day(kind, sun=(860, 520), seed=6)
    it += [{"k": "mountains", "y": 760, "color": "#B98E74", "peaks": [[200, 230, 560], [860, 260, 600]], "seed": 4},
           {"k": "tent", "x": 170, "y": 850, "w": 300}, {"k": "tent", "x": 900, "y": 840, "w": 280},
           {"k": "banner", "x": 360, "y": 880, "color": "#8E2F2A", "anim": A("sway", a=2.0, p=2.6, pad=30)},
           {"k": "banner", "x": 720, "y": 880, "color": "#3E4A6B", "anim": A("sway", a=2.4, p=3.1, ph=1, pad=30)},
           {"k": "ground", "y": 850, "color": "#C9A06E"}]
    return it + list(people) + list(extra)


def army(x0=40, x1=1040, y=1000, n=13, vx=-26, seed=5, s=0.62):
    """foule armée qui avance (lances + hommes), en un seul calque animé"""
    return [{"k": "spears", "x0": x0, "x1": x1, "y": y - 10, "n": n + 5, "seed": seed, "anim": A("walk", vx=vx, p=0.9, a=3, pad=20)},
            {"k": "crowd", "x0": x0, "x1": x1, "y0": y, "y1": y + 80, "n": n, "s": s, "seed": seed,
             "outfits": ["quraysh", "bedouin2", "traveler", "man", "bedouin"], "face": "left" if vx < 0 else "right",
             "anim": A("walk", vx=vx, p=0.9, a=3, pad=20)}]


def mecca_night(people=(), extra=()):
    return sky_night(moon=(840, 230)) + [
        {"k": "mountains", "y": 780, "color": "#4F4D6E", "peaks": [[160, 300, 520], [900, 340, 600]], "seed": 6},
        {"k": "house", "x": 150, "y": 935, "w": 250, "h": 250, "color": "#AD917C", "seed": 3},
        {"k": "kaaba", "x": 560, "y": 905, "s": 0.4},
        {"k": "house", "x": 900, "y": 930, "w": 240, "h": 300, "color": "#B79B86", "seed": 5},
        {"k": "ground", "y": 930, "color": "#7E7486"}] + list(people) + list(extra)


def council(people=(), extra=()):
    """conseil des chefs de Quraych, la nuit, sous la tente"""
    return interior(night=True, people=people, extra=extra)


def big(text, at=0.0, y=330, fs=104, until=1e9):
    it = {"k": "bigtext", "x": 540, "y": y, "text": text, "fs": fs}
    it["anim"] = A("pop", at=at, until=until, pivot="center", pad=40)
    return it


SALMAN = lambda x, y=1050, pose="stand", flip=False, **k: P(x, y, "persian", pose, s=1.1, flip=flip, **k)


# ---------------------------------------------------------------- Part 1 : la menace et l'idée de Salmân
def part1():
    segs = [(17.00, 19.06), (3.38, 17.00), (32.92, 63.16)]
    (t1, t2, t3), end = make_cut(7, segs, "7p1")
    v2 = lambda s: s - 3.38 + t2
    v3 = lambda s: s - 32.92 + t3
    spans = [
        (t1, t2 - 0.04, "عشر تلاف مقاتل… هيغزو المدينة!"),
        (t2, v2(6.26), "غزوة الخندق كانت سنة كام؟ غزوة الخندق كانت سنة خمسة هجري."),
        (v2(6.26), v2(11.86), "فبدأ الكفار يدركوا إن القضاء على هذا الدين لن يأتي بعمل منفرد… مستحيل إحنا الواحدين نقضي على هذا الدين!"),
        (v2(11.86), t3 - 0.1, "فيلّا نتجمّع كلنا… وهنعمل إيه بقى؟ هنغزو المدينة! إحنا نروح لهم هناك في المدينة."),
        (t3, v3(34.80), "فاتجمّعوا… فالرسول عرف الخبر."),
        (v3(34.80), v3(45.56), "وما تسألش الرسول عرف إزاي… المسلم دايماً ذكي! الأخبار كلها بتوصل لرسول الله، وبتوصله دنيا… مش وحي اللي قال له، أصل هو بياخد بكل الأسباب، فعنده مخابرات في كل حتة. فوصله الخبر."),
        (v3(45.56), v3(48.76), "فجمع الصحابة وقال لهم: «أشيروا عليّ أيها الناس»… نعمل إيه؟"),
        (v3(48.76), v3(57.18), "فطلع له واحد اسمه سيدنا سلمان الفارسي. سلمان الفارسي ده يعني من بلاد إيه؟ ودي معناها إن الرسول لمّا بتيجي له فكرة أجنبية… بيقفل ودنه عنها؟ ولّا ممكن يطبّقها لو تتّفق معانا؟"),
        (v3(57.18), end, "فطلع له سيدنا سلمان وقال له: يا رسول الله، «إنّا كنّا في بلاد الفرس… إذا حُوصرنا خندقنا»."),
    ]
    S = [
        # 0 — OUVERTURE : l'armée de 10 000 hommes, en mouvement dès l'image 0
        {"s": 0.0, "motes": 10, "cam": {"z0": 1.04, "z1": 1.10, "kick": [0.26, 2.0], "fy": 960},
         "items": camp(people=[{"k": "dust", "x": x, "y": 1000, "s": 1.6, "n": 9, "seed": x % 11, "color": "#D8B98C",
                                "anim": A("drift", v=-30, pad=40)} for x in (160, 520, 880)] + army(vx=-34),
                       extra=[{"k": "birds", "x": 700, "y": 520, "n": 4, "seed": 2, "anim": A("fly", vx=-70, vy=-8, a=6, p=1.6, flap=5, pad=10)},
                              big("الأحزاب!", at=-0.25, y=360, fs=120)])},
        # 1 — retour au début : la Mecque, la nuit, an 5
        {"s": t2, "motes": 6, "cam": {"z0": 1.0, "z1": 1.12, "fy": 900},
         "items": mecca_night(people=[P(330, 1070, "quraysh", "walk", s=1.0, anim=A("walk", vx=-22, p=1.0, a=3)),
                                      P(700, 1060, "bedouin2", "stand", s=0.95, flip=True)],
                              extra=[label("السنة ٥ للهجرة", at=0.2, y=330, fs=40)])},
        # 1b — le conseil des chefs : plan qui se resserre
        {"s": v2(6.26), "motes": 6, "cam": {"z0": 1.04, "z1": 1.24, "fy": 1000},
         "items": council(people=[P(250, 1040, "quraysh", "sit", s=1.0, anim=bob(3.4, 1.2)), P(540, 1050, "elder", "point", s=1.05, flip=True),
                                  P(840, 1040, "bedouin2", "sit", s=1.0, flip=True, anim=bob(3.8, 1.2, 1.0))],
                          extra=[bubble(560, 560, "مستحيل… وحدَنا!", at=v2(10.14) - v2(6.26), until=v2(11.86) - v2(6.26) - 0.1, fs=40)])},
        # 2 — les tribus se rassemblent et marchent sur Médine
        {"s": v2(11.86), "motes": 8, "cam": {"z0": 1.0, "z1": 1.12, "kick": [0.14, 1.0], "px0": 380, "px1": 700, "fy": 980},
         "items": desert("sunset", sun=(860, 540), palms=((990, 920, 0.9, -0.1),), people=army(x0=60, x1=900, y=990, n=14, vx=40, seed=9),
                         extra=[{"k": "banner", "x": 240, "y": 1000, "color": "#8E2F2A", "anim": A("walk", vx=40, p=0.9, a=3, pad=30)},
                                label("الأحزاب… يجتمعون", at=0.4, until=v2(14.6) - v2(11.86), y=330, fs=38),
                                big("إلى المدينة!", at=v2(14.70) - v2(11.86), y=330, fs=96)])},
        # 3 — un messager galope vers Médine
        {"s": t3, "motes": 6, "cam": {"z0": 1.12, "z1": 1.12, "px0": 300, "px1": 760, "pd": 2.2, "fy": 1000},
         "items": desert("sunset", sun=(780, 560), palms=((900, 920, 0.9, -0.1),), people=[
             P(80, 1060, "traveler", "walk", s=1.0, anim=A("walk", vx=260, p=0.4, a=8)),
             {"k": "dust", "x": 40, "y": 1060, "s": 1.0, "n": 6, "seed": 3, "anim": A("walk", vx=250, p=0.4, a=2, pad=40)}])},
        # 3b — Médine : la nouvelle arrive au Prophète ﷺ (lumière)
        {"s": v3(34.80), "motes": 10, "cam": {"z0": 1.18, "z1": 1.06, "kick": [0.06, 0.6], "fy": 1000},
         "items": medina(mosque=True, people=NUR(640, 1050, 0.8) + [
             P(160, 1070, "traveler", "walk", s=1.0, anim=A("walk", vx=40, p=0.6, a=5)),
             label("الخبرُ يصلُ إلى المدينة", at=0.4, y=330, fs=38),
             label("بالأسباب… لا بالوحي", at=v3(40.3) - v3(34.80), y=430, fs=34)])},
        # 3c — des yeux partout : éclaireurs qui observent le camp ennemi au loin
        {"s": v3(43.14), "motes": 6, "cam": {"z0": 1.05, "z1": 1.15, "px0": 360, "px1": 640, "fy": 960},
         "items": desert("day", sun=(880, 300), palms=(), people=[
             {"k": "tent", "x": 760, "y": 770, "w": 150}, {"k": "tent", "x": 900, "y": 765, "w": 130},
             {"k": "banner", "x": 830, "y": 770, "s": 0.4, "color": "#8E2F2A", "anim": A("sway", a=2, p=2.4, pad=20)},
             P(260, 1040, "traveler", "point", s=1.0, flip=False, anim=bob(3.0, 1.2)),
             P(420, 1050, "bedouin", "stand", s=0.95, anim=bob(3.4, 1.2, 1.0)),
             label("عيونٌ في كلِّ مكان", at=0.3, y=330, fs=40)])},
        # 4 — la consultation
        {"s": v3(45.56), "motes": 14, "cam": {"z0": 1.12, "z1": 1.04, "kick": [0.1, 0.9], "fy": 1010},
         "items": interior(night=False, people=NUR(540, 1060, 0.85) + [
             P(170, 1060, "elder", "sit", s=0.95, anim=bob(3.6, 1.0)), P(330, 1070, "man", "sit", s=0.95, anim=bob(3.2, 1.0, 1.0)),
             P(760, 1070, "bedouin", "sit", s=0.95, flip=True, anim=bob(3.4, 1.0, 2.0)), P(920, 1060, "bedouin2", "sit", s=0.95, flip=True, anim=bob(3.0, 1.0, 0.5))],
             extra=[label("النبيُّ ﷺ يستشيرُ أصحابه", at=0.3, y=330, fs=38)])},
        # 5 — Salmân al-Fârisî se lève
        {"s": v3(48.76), "motes": 10, "cam": {"z0": 1.1, "z1": 1.04, "kick": [0.1, 0.8], "fx": 640, "fy": 1000},
         "items": interior(night=False, people=NUR(240, 1060, 0.8) + [
             P(420, 1075, "man", "sit", s=0.9, anim=bob(3.2, 1.0)),
             SALMAN(740, 1060, "stand", flip=True, anim=A("slide", dx=180, d=0.7, bob=True, p=3.0, a=1.5)),
             label("سلمانُ الفارسيّ رضي الله عنه", at=0.5, y=330, fs=38),
             label("من بلاد فارس", at=v3(51.70) - v3(48.76), y=430, fs=34)])},
        # 5b — gros plan : une idée venue d'ailleurs
        {"s": v3(52.16), "motes": 10, "cam": {"z0": 1.42, "z1": 1.34, "fx": 740, "fy": 900},
         "items": interior(night=False, people=NUR(240, 1060, 0.8) + [
             P(420, 1075, "man", "sit", s=0.9, anim=bob(3.2, 1.0)),
             SALMAN(740, 1060, "ask", flip=True, anim=bob(3.0, 1.5)),
             {"k": "glow", "x": 760, "y": 680, "r": 90, "color": "#FFE7A8", "op": 0.8, "anim": A("pulse", p=1.6)},
             label("فكرةٌ أجنبية؟", at=0.6, y=480, fs=40),
             label("نأخذُ بها… إن كانت نافعة", at=v3(55.6) - v3(52.16), y=580, fs=36)])},
        # 6 — l'idée : le fossé
        {"s": v3(57.18), "motes": 10, "cam": {"z0": 1.14, "z1": 1.06, "fx": 760, "fy": 1000},
         "items": interior(night=False, people=NUR(240, 1060, 0.8) + [
             SALMAN(740, 1060, "point", flip=True, anim=bob(3.0, 1.5)),
             bubble(560, 560, "كنّا بفارس إذا حُوصِرنا… خندقنا!", at=v3(59.46) - v3(57.18), fs=36)])},
        # 7 — chute : le fossé apparaît (avant-goût de la Part 2)
        {"s": v3(62.24), "motes": 12, "cam": {"z0": 1.0, "z1": 1.10, "kick": [0.22, 1.2], "fy": 980},
         "items": trench_scene(people=DIGGER(260, 1010, "bedouin", p=1.25) + DIGGER(800, 1010, "bedouin2", flip=True, p=1.1, ph=2.0, tool="shovel"),
                               extra=[big("الخندق!", at=0.05, y=330, fs=120)])},
    ]
    fx = [{"t": 0.04, "k": "shake", "a": 12, "d": 0.4},
          {"t": 1.22, "k": "punch", "z": 0.07, "d": 0.5}, {"t": 1.22, "k": "shake", "a": 9, "d": 0.3},
          {"t": t2, "k": "flash", "a": 0.6, "d": 0.35},
          {"t": v2(10.14), "k": "punch", "z": 0.06, "d": 0.5},
          {"t": v2(14.70), "k": "punch", "z": 0.08, "d": 0.6}, {"t": v2(14.70), "k": "shake", "a": 10, "d": 0.35},
          {"t": v3(49.96), "k": "punch", "z": 0.05, "d": 0.5},
          {"t": v3(62.24), "k": "flash", "a": 0.55, "d": 0.4}, {"t": v3(62.24), "k": "shake", "a": 14, "d": 0.45}]
    return dict(BASE, id="reel7_khandaq_p1", audio="audio/audio7p1.mp3", a_start=0.0, a_end=end,
                title=["١٠ آلاف مقاتل…", "فماذا فعلَ النبيُّ ﷺ؟"], title_hl=[(0, 0), (0, 1)],
                subtitle={"words": ["غزوة", "الخندق"], "hl": [1]}, pill={"text": "Part 1"}, tag=f"@zad_coran  •  {SERIES}  •  Part 1",
                end=nxt(2), captions=captions("7p1", spans), scenes=S, fx=fx, cover_at=1.3, cap_full=t2)


BASE = {"lead": 0.0, "tail": 3.0, "title_size": 100, "title_anim": 0.45, "cap_pop": 0.14, "progress": True}
nxt = lambda n: {"l1": f"يُتبَع في Part {n}…", "hl1": [2, 3], "l2": f"تابِع {H} حتى لا يفوتك"}
PARTS = {1: part1}

if __name__ == "__main__":
    for n in [int(a) for a in sys.argv[1:]] or PARTS:
        sp = PARTS[n]()
        print(write_spec(sp), len(sp["captions"]), "captions", f"{sp['a_end']:.1f}s")
