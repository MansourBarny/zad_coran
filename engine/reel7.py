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



# ---------------------------------------------------------------- Parts 2-5 : ouverture (hook) + un seul segment d'histoire
JABIR = lambda x, y=1060, pose="stand", flip=False, **k: P(x, y, "bedouin2", pose, s=1.08, flip=flip, **k)
WIFE = lambda x, y=1050, pose="stand", flip=False, **k: P(x, y, "woman2", pose, s=1.02, flip=flip, **k)
note = lambda t, at, y=330, fs=38, until=1e9: label(t, at=at, until=until, y=y, fs=fs)


def build(n, hook, main, hook_text, spans, hook_scene, scenes, fx, **kw):
    """hook/main = (s, e) dans l'audio source ; spans / scenes["src"] / fx["src"] en temps source du segment principal"""
    (th, tm), end = make_cut(7, [hook, main], f"7p{n}")
    v = lambda t: t - main[0] + tm
    sp = [(0.0, tm - 0.04, hook_text)] + [(v(a), v(b) if b else end, t) for a, b, t in spans]
    S = [dict(hook_scene, s=0.0)] + [dict({k: x for k, x in sc.items() if k != "src"}, s=v(sc["src"])) for sc in scenes]
    F = [dict({k: x for k, x in e.items() if k != "src"}, t=v(e["src"])) if "src" in e else e for e in fx]
    F.append({"t": tm, "k": "flash", "a": 0.55, "d": 0.35})
    return dict(BASE, id=f"reel7_khandaq_p{n}", audio=f"audio/audio7p{n}.mp3", a_start=0.0, a_end=end,
                pill={"text": f"Part {n}"}, tag=f"@zad_coran  •  {SERIES}  •  Part {n}",
                captions=captions(f"7p{n}", sp), scenes=S, fx=F, cap_full=tm, **kw)


def part2():
    M0 = 63.12
    spans = [
        (63.12, 67.56, "يعني إيه بقى «تخندقنا» يا سيدنا سلمان؟ قال له: المدينة دي ربنا حاميها… ربنا حاميها يا رسول الله صلى الله عليه وسلم:"),
        (67.56, 80.92, "شرقها وغربها وجنوبها منطقة جبلية مدبّبة اسمها منطقة الحَرّة. فهمّا عشان يجولنا يا رسول الله، هيجولنا من الشمال بس. فإحنا هنعمل على جهة الشمال دي… هنحفر خندق! خندق بعرض شمال المدينة."),
        (80.92, 95.88, "المفروض العمل ده يخلص في خلال عشرين يوم حدّ أقصى، لأنهم جايين في خلال عشرين يوم. طب الخندق عرضه قد إيه؟ خمسة كيلو ونص! هنحفره خمسة كيلو ونص في الصحرا. طب وعمقه؟ عمقه أربعة متر ونص. طب والعرض بتاعه؟ تلاتة متر ونص."),
        (95.88, 104.98, "تخيّل… عمل عظيم! الرسول وهمّا بيحفروا الخندق… همّا بيحفروا الخندق بقى وعندهم أكل وفيه بياكلوا كويس يعني؟ ده ما فيش أكل خالص! ده بيقول لك الصحابة قعدوا في الخندق ده تلات تيام ما ياكلوش…"),
        (104.98, 113.22, "لدرجة إن الصحابي من كتر ما هو جعان رابط على بطنه حجر. عارف إنت لمّا يبقى ضهرك واجعك فتسند خشب على ضهرك؟ هو بقى رابط على بطنه حجر من كتر الجوع."),
        (113.22, None, "الرسول أكيد بقى… رسول بياكل، والقائد أكيد بياكل؟ الرسول رابط حجرين! أنا أجوع قبل الناس… صلى الله عليه وسلم. أجوع قبل الناس… قدوة في كل حاجة."),
    ]
    hook_scene = {"motes": 14, "cam": {"z0": 1.06, "z1": 1.12, "kick": [0.24, 1.8], "fy": 980},
                  "items": trench_scene(kind="sunset", people=DIGGER(250, 1010, "bedouin", p=2.0, hold="stone") + NUR(560, 1010, 0.8) + DIGGER(840, 1010, "man", flip=True, p=2.2, ph=1.0, tool="shovel", hold="stone"),
                                        extra=[big("حجرانِ… من الجوع!", at=-0.25, y=340, fs=100)])}
    mapS = 67.56
    scenes = [
        {"src": M0, "motes": 8, "cam": {"z0": 1.1, "z1": 1.04, "fx": 700, "fy": 1000},
         "items": interior(night=False, people=NUR(240, 1060, 0.8) + [SALMAN(740, 1060, "point", flip=True, anim=bob(3.0, 1.5)),
                  note("ما معنى «نُخندق»؟", 0.4)])},
        # carte : la حرّة se dévoile, l'ennemi ne peut venir que du nord, puis le fossé se trace
        {"src": mapS, "motes": 4, "cam": {"z0": 1.02, "z1": 1.1, "fy": 760},
         "items": [{"k": "sky", "type": "day"}, {"k": "medmap", "x": 540, "y": 760},
                   {"k": "arrow", "x": 540, "y": 330, "s": 1.0, "anim": A("slide", at=73.26 - mapS, dy=-80, d=0.6, pad=20)},
                   {"k": "arrow", "x": 380, "y": 340, "s": 0.8, "rot": 18, "anim": A("slide", at=73.6 - mapS, dy=-80, d=0.6, pad=20)},
                   {"k": "arrow", "x": 700, "y": 340, "s": 0.8, "rot": -18, "anim": A("slide", at=73.9 - mapS, dy=-80, d=0.6, pad=20)},
                   {"k": "maptrench", "x": 540, "y": 760, "anim": A("wipe", at=77.74 - mapS, d=1.6, pad=20)}]},
        {"src": 80.92, "motes": 10, "cam": {"z0": 1.0, "z1": 1.1, "kick": [0.12, 0.8], "px0": 360, "px1": 700, "fy": 980},
         "items": trench_scene(people=DIGGER(200, 1010, "bedouin", p=0.9) + DIGGER(520, 1010, "man", p=0.85, ph=1.5) + DIGGER(860, 1010, "bedouin2", flip=True, p=0.95, ph=3.0, tool="shovel"),
                               extra=[big("٢٠ يوماً فقط!", at=0.3, until=84.6 - 80.92, y=340, fs=96),
                                      big("الطول: ٥٫٥ كم", at=86.74 - 80.92, until=92.2 - 80.92, y=340, fs=92),
                                      big("العمق: ٤٫٥ م", at=92.36 - 80.92, until=94.6 - 80.92, y=340, fs=92),
                                      big("العرض: ٣٫٥ م", at=94.78 - 80.92, y=340, fs=92)])},
        {"src": 95.88, "motes": 8, "cam": {"z0": 1.0, "z1": 1.08, "kick": [0.1, 0.8], "fy": 940},
         "items": trench_scene(y=860, d=110, people=DIGGER(120, 930, "man", s=0.62, p=1.1) + DIGGER(300, 935, "bedouin", s=0.62, p=1.2, ph=1) +
                               DIGGER(480, 930, "traveler", s=0.62, p=1.0, ph=2) + DIGGER(660, 935, "elder", s=0.62, p=1.3, ph=3) +
                               DIGGER(840, 930, "bedouin2", s=0.62, p=1.15, ph=4, tool="shovel") + DIGGER(990, 935, "man", s=0.62, p=1.05, ph=5),
                               extra=[note("عملٌ عظيم", 0.3), note("٣ أيام… بلا طعام!", 103.28 - 95.88, y=440, fs=40)])},
        {"src": 104.98, "motes": 6, "cam": {"z0": 1.36, "z1": 1.5, "fx": 540, "fy": 900},
         "items": trench_scene(people=[P(540, 1040, "bedouin", "sad", s=1.1, hold="stone", anim=bob(4.0, 1.0))],
                               extra=[note("حجرٌ على البطن… من الجوع", 1.0, y=470, fs=38)])},
        {"src": 113.22, "motes": 22, "cam": {"z0": 1.04, "z1": 1.14, "kick": [0.1, 0.8], "fy": 980},
         "items": trench_scene(kind="sunset", people=DIGGER(200, 1010, "man", p=1.6, hold="stone") + NUR(540, 1020, 0.85) + DIGGER(880, 1010, "bedouin", flip=True, p=1.7, ph=1.0, hold="stone"),
                               extra=[{"k": "rays", "x": 540, "y": -60, "n": 7, "anim": A("pulse", p=4)},
                                      note("والنبيُّ ﷺ… حجران!", 116.44 - 113.22, y=330, fs=40),
                                      note("قدوةٌ في كلِّ شيء ﷺ", 120.9 - 113.22, y=440, fs=38)])},
    ]
    fx = [{"t": 0.05, "k": "shake", "a": 10, "d": 0.35}, {"t": 1.1, "k": "punch", "z": 0.06, "d": 0.5},
          {"src": 77.74, "k": "punch", "z": 0.05, "d": 0.5}, {"src": 86.74, "k": "punch", "z": 0.07, "d": 0.5},
          {"src": 92.36, "k": "punch", "z": 0.06, "d": 0.5}, {"src": 94.78, "k": "punch", "z": 0.06, "d": 0.5},
          {"src": 116.44, "k": "shake", "a": 10, "d": 0.4}, {"src": 116.44, "k": "flash", "a": 0.35, "d": 0.4}]
    return build(2, (116.40, 118.82), (M0, 122.05), "الرسول رابط حجرين… أنا أجوع قبل الناس", spans, hook_scene, scenes, fx,
                 title=["حفروا ٥ كيلومترات…", "وهم جائعون!"], title_hl=[(0, 1), (0, 2)],
                 subtitle={"words": ["غزوة", "الخندق"], "hl": [1]}, end=nxt(3), cover_at=1.2)


def part3():
    M0 = 122.10
    spans = [
        (122.10, 126.54, "في صحابي بقى لمّا بحكي عشانه القصة دي… الصحابي ده اسمه جابر بن عبد الله رضي الله عنه."),
        (126.54, 133.40, "ماشي، فشاف الرسول متعب… زعل على الرسول جداً. عندك غيرة كده عليه زي ما هو كان عنده غيرة؟ زعل عليه جداً. فرجع لمراته وقال لها:"),
        (133.40, 141.58, "«إني رأيت في وجه رسول الله ما لا أطيق»… أنا شفت في وجه الرسول اللي مش قادر أتحمّله! في عندنا أكل؟ في عندنا أي أكل نأكّله للرسول؟"),
        (141.58, 151.30, "فقالت له: عندنا في البيت حفنة شعير وداجن صغير. داجن دي يعني شاة صغيرة… بلغتنا: عندنا حتتين لحمة وطبق رز بالشعرية، يكفي الأولاد… العيال بس اللي هتاكل، حتى إحنا مش هناكل."),
        (151.30, 156.82, "فقال لها: الأولاد… نيّمي الأولاد! رسول الله ولا الأولاد؟ مش هيأكّل عياله عشان الرسول ياكل!"),
        (156.82, 168.34, "تخيّل… ست وافقت! ما قالتلوش لأ. قالت له: إوعى… تفضحني عند رسول الله! طب لو إنت هتقوله، خلّي بالك… الأكل قليل، ما تجيبش حد للرسول. الأكل داجن صغير، شاة صغيرة، وحفنة شعير."),
        (168.34, 179.88, "فسيدنا جابر فرح، وراح للرسول، في ودنه كده، وقال له: يا رسول الله… عندنا في البيت حفنة شعير وداجن صغير… غداك النهارده عندي! أنا هغدّيك النهارده يا رسول الله، عشان رابط على بطنك حجرين ونازل…"),
        (179.88, 194.50, "فعمل إيه الرسول؟ رجع خطوتين كده لورا، وابتسم له، وقال له: وحدي يا جابر؟ أجل وحدي؟ فقال له: يا رسول الله، الأكل داجن صغير وحفنة شعير. فقال له: وحدي يا جابر؟ أجل وحدي؟ فقال له: يا رسول الله… إذن إنت وأبو بكر وعمر. طب هات الاتنين صحابك الأعزاء معاك… ما الأكل قليل!"),
        (194.50, None, "فالرسول عمل إيه؟"),
    ]
    hook_scene = {"motes": 14, "cam": {"z0": 1.08, "z1": 1.16, "kick": [0.22, 1.8], "fx": 640, "fy": 960},
                  "items": trench_scene(kind="sunset", people=NUR(380, 1010, 0.85) + [JABIR(800, 1040, "sad", flip=True, anim=bob(4.0, 1.0))],
                                        extra=[big("ما لا أُطيق…", at=-0.25, y=340, fs=104)])}
    scenes = [
        {"src": M0, "motes": 10, "cam": {"z0": 1.0, "z1": 1.08, "kick": [0.1, 0.8], "fy": 980},
         "items": trench_scene(people=DIGGER(200, 1010, "man", p=1.4) + [JABIR(560, 1040, "walk", anim=A("walk", vx=30, p=0.7, a=4))] + DIGGER(900, 1010, "bedouin", flip=True, p=1.3, ph=2.0, tool="shovel"),
                               extra=[note("جابرُ بن عبد الله رضي الله عنه", 2.4)])},
        {"src": 126.54, "motes": 12, "cam": {"z0": 1.2, "z1": 1.1, "fx": 600, "fy": 980},
         "items": trench_scene(people=NUR(380, 1010, 0.7) + [JABIR(780, 1040, "sad", flip=True, anim=A("slide", dx=120, d=0.8, bob=True, p=4.0, a=1.0))],
                               extra=[note("رأى النبيَّ ﷺ متعباً…", 0.8)])},
        {"src": 132.48, "motes": 6, "cam": {"z0": 1.06, "z1": 1.16, "fy": 1000},
         "items": interior(night=False, people=[JABIR(330, 1050, "ask", anim=A("slide", dx=-160, d=0.6, bob=True, p=3, a=1.2)), WIFE(740, 1045, flip=True)],
                           extra=[bubble(400, 560, "هل عندكِ شيء؟", at=138.74 - 132.48, fs=40, tail="left")])},
        {"src": 141.58, "motes": 8, "cam": {"z0": 1.18, "z1": 1.08, "kick": [0.08, 0.7], "fy": 1000},
         "items": interior(night=False, people=[WIFE(240, 1045, "give"),
                           {"k": "sheep", "x": 560, "y": 1060, "s": 1.7, "anim": bob(3.0, 2.0)}, {"k": "bowl", "x": 820, "y": 1050, "s": 1.1}],
                           extra=[note("حفنةُ شعير… وداجنٌ صغير", 143.34 - 141.58),
                                  note("داجن = شاةٌ صغيرة", 145.48 - 141.58, y=440, fs=34, until=148.7 - 141.58),
                                  note("تكفي الأولادَ فقط", 148.80 - 141.58, y=440, fs=36)])},
        {"src": 151.30, "motes": 6, "cam": {"z0": 1.08, "z1": 1.18, "fy": 1000},
         "items": interior(night=True, people=[JABIR(240, 1050, "point"), P(560, 1050, "child", "sit", s=0.7, anim=bob(4.5, 0.8)),
                                               P(700, 1050, "child2", "sit", s=0.7, anim=bob(5.0, 0.8, 1.0)), WIFE(900, 1045, flip=True)],
                           extra=[note("رسولُ الله ﷺ… أوّلاً", 1.0)])},
        {"src": 156.82, "motes": 6, "cam": {"z0": 1.24, "z1": 1.14, "fx": 640, "fy": 980},
         "items": interior(night=False, people=[JABIR(330, 1050), WIFE(740, 1045, "point", flip=True, anim=bob(2.6, 1.6))],
                           extra=[note("وافقت… ولم تقل: لا", 0.4),
                                  bubble(660, 560, "لا تفضحني برسول الله ﷺ!", at=159.30 - 156.82, until=167.0 - 156.82, fs=34)])},
        {"src": 168.34, "motes": 14, "cam": {"z0": 1.0, "z1": 1.1, "kick": [0.08, 0.7], "px0": 380, "px1": 620, "fy": 980},
         "items": trench_scene(people=NUR(640, 1010, 0.8) + [JABIR(120, 1040, "walk", anim=A("walk", vx=95, p=0.5, a=5))],
                               extra=[bubble(560, 570, "طُعَيِّمٌ لي يا رسول الله…", at=171.06 - 168.34, until=174.0 - 168.34, fs=34, tail="left")])},
        {"src": 174.02, "motes": 14, "cam": {"z0": 1.38, "z1": 1.3, "fx": 640, "fy": 960},
         "items": trench_scene(people=NUR(640, 1010, 0.8) + [JABIR(860, 1040, "give", flip=True, anim=bob(3.0, 1.2))],
                               extra=[note("حفنةُ شعير… وداجنٌ صغير", 0.2, y=520, fs=36)])},
        {"src": 179.88, "motes": 26, "cam": {"z0": 1.16, "z1": 1.06, "fy": 980},
         "items": trench_scene(people=NUR(400, 1010, 0.85) + [JABIR(760, 1040, "ask", flip=True, anim=bob(3.0, 1.2))],
                               extra=[{"k": "rays", "x": 400, "y": -60, "n": 7, "anim": A("pulse", p=2.5)},
                                      bubble(680, 570, "الطعامُ قليل يا رسول الله!", at=184.64 - 179.88, fs=34)])},
        {"src": 186.62, "motes": 18, "cam": {"z0": 1.3, "z1": 1.12, "fx": 560, "fy": 960},
         "items": trench_scene(people=NUR(400, 1010, 0.85) + [JABIR(760, 1040, "ask", flip=True, anim=bob(3.0, 1.2))],
                               extra=[P(120, 1050, "elder", "stand", s=0.95, anim=A("slide", at=190.26 - 186.62, dx=-180, d=0.7)),
                                      P(250, 1055, "rich", "stand", s=1.0, anim=A("slide", at=190.7 - 186.62, dx=-220, d=0.7)),
                                      note("أبو بكر وعمر رضي الله عنهما", 190.6 - 186.62, y=470)])},
        {"src": 194.50, "motes": 10, "cam": {"z0": 1.0, "z1": 1.12, "kick": [0.2, 1.0], "fy": 940},
         "items": trench_scene(y=860, d=110, people=[P(x, 935, o, "stand", s=0.62, flip=x > 540, anim=bob(3 + x % 3, 1.0)) for x, o in
                               ((110, "man"), (250, "bedouin"), (390, "traveler"), (690, "elder"), (830, "bedouin2"), (970, "man"))] + NUR(540, 960, 0.6),
                               extra=[big("؟!", at=0.1, y=360, fs=140)])},
    ]
    fx = [{"t": 0.05, "k": "shake", "a": 9, "d": 0.35}, {"src": 151.96, "k": "punch", "z": 0.05, "d": 0.5},
          {"src": 157.78, "k": "punch", "z": 0.05, "d": 0.5}, {"src": 176.04, "k": "punch", "z": 0.06, "d": 0.5},
          {"src": 182.88, "k": "punch", "z": 0.06, "d": 0.5}, {"src": 194.54, "k": "shake", "a": 12, "d": 0.4}]
    return build(3, (134.04, 136.70), (M0, 195.62), "«إني رأيت في وجه رسول الله ما لا أطيق»", spans, hook_scene, scenes, fx,
                 title=["طعامٌ يكفي الأطفال…", "ودعا إليه النبيَّ ﷺ!"], title_hl=[(0, 0)],
                 subtitle={"words": ["جابر", "بن", "عبد", "الله"], "hl": [0]}, end=nxt(4), cover_at=1.2)


def door_scene(people=(), extra=()):
    return sky_day("day", sun=(880, 280), seed=8) + [
        {"k": "mountains", "y": 760, "color": "#C9A07E", "peaks": [[200, 230, 560], [860, 260, 600]], "seed": 4},
        {"k": "house", "x": 700, "y": 1000, "w": 460, "h": 380, "seed": 8, "dw": 110, "open": True, "windows": [-150, 150]},
        {"k": "ground", "y": 1000, "color": "#D6B386"}] + list(people) + list(extra)


def part4():
    M0 = 195.62
    spans = [
        (195.62, 201.72, "نادى أهل الخندق… كان كام واحد واقفين على الخندق؟ كان عدد المسلمين في غزوة الخندق… عدد المسلمين في الخندق كانوا تلات تلاف! فكلّ واقف…"),
        (201.72, 210.08, "«يا أهل الخندق!» الرسول عمل كده: «يا أهل الخندق! غدانا اليوم…» فين بقى؟ «عند جابر بن عبد الله!» إحنا التلات تلاف نروح ناكل عند سيدنا جابر!"),
        (210.08, 216.90, "فسيدنا جابر شدّ الرسول من هدومه وقال له: يا رسول الله، الأكل حفنة شعير وداجن صغير! قال له: يا جابر… اسبقني إلى البيت."),
        (216.90, 230.84, "فلمّا راح قال لمراته: رسول الله سيأتي بالجيش! فقالت له: بِك وبِك! عارف إنت الستات الجدعة بقى… بِك… مش قلت لك الأكل قليل؟ بِك وبِك وبِك! يعني مش عايزين نقول «بِك» دي يعني إيه… يعني خبطت فيه. قالت له: يعني أنا أقول لك الأكل قليل… فتجيب لي الجيش؟!"),
        (230.84, 244.66, "وبعد ما هديت… وفيه برضو الستات لمّا تبقى جدعة… قالت له: رسول الله يعلم الأكل؟ إنت قلت للرسول الأكل؟ فقال لها: نعم. قالت: إذن… اسمعي يا بنات عشان تقولي الجملة دي كده: الله ورسوله أعلم! مش هو قال؟ هو عارف… خلاص، ما تقلقش. الست لمّا تبقى جدعة… وتسند جوزها."),
        (244.66, 252.04, "فالرسول جاب الجيش وجه. فقال له: يا جابر، إنت بوّابنا اليوم! دي النظام: تقف على الباب، تدخّل الصحابة عشرة عشرة."),
        (252.04, 260.68, "سيدنا جابر بيروي، فبيقول: ده أنا كنت فاكر إن أول عشرة هيدخلوا… وهمّا خارجين: كده برضو يا جابر؟ ده أكل برضو؟ ده إحنا جايين من الخندق جعانين!"),
        (260.68, None, "فبيقول: فإذا بالعشرة يخرجوا… عارف؟ يخبطوا على بطونهم: الحمد لله! عارف لمّا تبقى كلت وشبعت؟ جزاك الله خيراً يا جابر!"),
    ]
    hook_scene = {"motes": 6, "cam": {"z0": 1.1, "z1": 1.16, "kick": [0.22, 1.6], "fx": 600, "fy": 980},
                  "items": interior(night=False, people=[JABIR(320, 1050, "sad"), WIFE(760, 1045, "point", flip=True, anim=A("tremble", a=5))],
                                    extra=[big("جاءَ بالجيش!", at=-0.25, until=2.75, y=340, fs=110), big("بِكَ وبِك!", at=2.9, y=340, fs=120)])}
    scenes = [
        {"src": M0, "motes": 10, "cam": {"z0": 1.0, "z1": 1.1, "kick": [0.12, 0.8], "fy": 940},
         "items": trench_scene(y=860, d=110, people=[P(x, 935, o, "stand", s=0.6, flip=x > 540, anim=bob(3 + x % 3, 1.0)) for x, o in
                               ((90, "man"), (210, "bedouin"), (330, "traveler"), (450, "elder"), (640, "bedouin2"), (760, "man"), (880, "traveler"), (1000, "bedouin"))] + NUR(540, 960, 0.6),
                               extra=[big("٣٠٠٠ صحابيّ!", at=200.40 - M0, y=340, fs=100)])},
        {"src": 201.72, "motes": 26, "cam": {"z0": 1.14, "z1": 1.04, "fy": 980},
         "items": trench_scene(kind="sunset", people=NUR(540, 1010, 0.9) + [P(160, 1040, "man", "stand", s=0.9, anim=bob(3, 1)), P(900, 1040, "bedouin", "stand", s=0.9, flip=True, anim=bob(3.4, 1))],
                               extra=[{"k": "rays", "x": 540, "y": -60, "n": 9, "anim": A("pulse", p=2.4)},
                                      note("«يا أهلَ الخندق… إنّ جابراً قد صنعَ سُوراً", 0.3, y=330, fs=32),
                                      note("فحيَّ هلاً بكم» — رواه البخاري", 1.2, y=420, fs=32)])},
        {"src": 210.08, "motes": 10, "cam": {"z0": 1.26, "z1": 1.16, "fx": 640, "fy": 980},
         "items": trench_scene(people=NUR(420, 1010, 0.8) + [JABIR(740, 1040, "ask", flip=True, anim=A("tremble", a=2))],
                               extra=[bubble(660, 570, "الطعامُ قليل يا رسول الله!", at=212.46 - 210.08, until=216.6 - 210.08, fs=34)])},
        {"src": 216.90, "motes": 6, "cam": {"z0": 1.06, "z1": 1.06, "px0": 260, "px1": 760, "pd": 1.5, "fy": 1000},
         "items": medina(people=[JABIR(60, 1070, "walk", anim=A("walk", vx=330, p=0.38, a=7))])},
        {"src": 218.40, "motes": 6, "cam": {"z0": 1.06, "z1": 1.2, "kick": [0.1, 0.6], "fy": 990},
         "items": interior(night=False, people=[JABIR(320, 1050, "point"), WIFE(760, 1045, "point", flip=True, anim=A("tremble", at=0, a=5))],
                           extra=[bubble(660, 560, "بِكَ وبِك!", at=221.40 - 218.40, until=226.0 - 218.40, fs=44),
                                  bubble(640, 560, "أقولُ لك: قليل… فتأتي بالجيش؟!", at=229.0 - 218.40, fs=32)])},
        {"src": 230.84, "motes": 10, "cam": {"z0": 1.16, "z1": 1.08, "fx": 600, "fy": 990},
         "items": interior(night=False, people=[JABIR(320, 1050), WIFE(760, 1045, "ask", flip=True, anim=bob(3, 1.2))],
                           extra=[bubble(660, 560, "هل سألك عن الطعام؟", at=233.40 - 230.84, until=236.6 - 230.84, fs=36),
                                  bubble(360, 560, "نعم", at=236.82 - 230.84, until=239.5 - 230.84, fs=40, tail="left")])},
        {"src": 239.70, "motes": 30, "cam": {"z0": 1.04, "z1": 1.14, "kick": [0.1, 0.8], "fy": 980},
         "items": interior(night=False, people=[JABIR(320, 1050, anim=bob(3, 1)), WIFE(760, 1045, "dua", flip=True, anim=bob(3.2, 1.2))],
                           extra=[{"k": "rays", "x": 540, "y": -60, "n": 7, "anim": A("pulse", p=3)},
                                  big("اللهُ ورسولُه أعلم", at=0.06, y=340, fs=88),
                                  note("زوجةٌ تسندُ زوجها", 243.70 - 239.70, y=450, fs=36)])},
        {"src": 244.66, "motes": 10, "cam": {"z0": 1.0, "z1": 1.1, "kick": [0.1, 0.7], "fy": 1000},
         "items": door_scene(people=[JABIR(470, 1060, "point", anim=bob(3, 1)), {"k": "crowd", "x0": 0, "x1": 260, "y0": 1040, "y1": 1100, "n": 8, "s": 0.62, "seed": 12, "face": "right",
                                                                               "outfits": MEN, "anim": A("walk", vx=24, p=0.8, a=3, pad=20)}] + NUR(130, 1080, 0.55),
                             extra=[note("عشرةً… عشرة", 250.74 - 244.66)])},
        {"src": 252.04, "motes": 8, "cam": {"z0": 1.18, "z1": 1.08, "fx": 620, "fy": 1000},
         "items": door_scene(people=[JABIR(420, 1060, "stand", anim=bob(3, 1)),
                                     P(860, 1070, "bedouin", "sad", s=0.95, flip=True, anim=bob(3, 1.2)), P(980, 1070, "man", "stand", s=0.95, flip=True, anim=bob(3.4, 1.2))],
                             extra=[note("ظنَّ جابر…", 0.5), bubble(800, 580, "نحن جائعون يا جابر!", at=258.44 - 252.04, fs=34)])},
        {"src": 260.68, "motes": 24, "cam": {"z0": 1.04, "z1": 1.12, "kick": [0.14, 0.8], "fy": 1000},
         "items": door_scene(people=[JABIR(420, 1060, "stand", anim=bob(3, 1)),
                                     P(760, 1070, "bedouin", "stand", s=0.95, anim=A("bob", p=0.5, a=8, hop=True)),
                                     P(880, 1070, "man", "dua", s=0.95, anim=A("bob", p=0.55, a=8, hop=True, ph=1.0)),
                                     P(1000, 1070, "traveler", "stand", s=0.95, anim=A("bob", p=0.6, a=8, hop=True, ph=2.0))],
                             extra=[bubble(820, 560, "الحمدُ لله!", at=263.26 - 260.68, until=265.3 - 260.68, fs=44),
                                    bubble(700, 560, "جزاكَ اللهُ خيراً يا جابر!", at=265.40 - 260.68, fs=34)])},
    ]
    fx = [{"t": 0.05, "k": "shake", "a": 9, "d": 0.3}, {"t": 2.9, "k": "shake", "a": 13, "d": 0.4}, {"t": 2.9, "k": "punch", "z": 0.07, "d": 0.5},
          {"src": 200.40, "k": "punch", "z": 0.08, "d": 0.6}, {"src": 201.72, "k": "flash", "a": 0.4, "d": 0.4},
          {"src": 221.40, "k": "shake", "a": 12, "d": 0.4}, {"src": 223.58, "k": "shake", "a": 8, "d": 0.3},
          {"src": 239.76, "k": "flash", "a": 0.45, "d": 0.5}, {"src": 261.0, "k": "punch", "z": 0.05, "d": 0.5}]
    return build(4, (218.40, 222.14), (M0, 267.36), "رسول الله سيأتي بالجيش! فقالت له: بِك وبِك!", spans, hook_scene, scenes, fx,
                 title=["دعا ٣٠٠٠ جائع…", "إلى طعامٍ صغير!"], title_hl=[(0, 1)],
                 subtitle={"words": ["بيت", "جابر"], "hl": [1]}, end=nxt(5), cover_at=3.2)


def part5():
    M0 = 267.36
    spans = [
        (267.36, 275.78, "فالعشرة اللي بعديهم… فالعشرة اللي بعديهم… الخندق كله أكل! لحد ما الرسول قال له: ائتِ بأهلك يا جابر… مش إنت نيّمت عيالك يا جابر؟ هات عيالك ياكلوا."),
        (275.78, 286.96, "فسيدنا جابر بيقول: دخلت على الطعام فإذا به… لقى إن اللحمة… الداجن… أُخذ منها مقدار نُسيلة! عارف لمّا إنت في اللحمة تشدّ… زي الفايبر… اتشدّت منها فايبر! معجزة… صح؟"),
        (286.96, 296.30, "إمتى حصلت المعجزة بقى؟ دايماً نقول: إمتى حصلت المعجزة؟ لمّا جابر ما قالش: أنا أكل وعيالي ياكلوا… إحنا بنقول كده: وربنا يوفّق الناس، المهم عيالي، وربنا يوفّقكم، أنا هدعي لكم!"),
        (296.30, 309.66, "لمّا جابر قال: الرسول ياكل، وعيالي ما ياكلوش… ساعتها المعجزة حصلت. لمّا الرسول ما قالش: أنا آكل… ما الرسول كان ممكن يقول: أنا اللي آكل… قال: المسلمين ياكلوا. فحصل إيه بقى؟ إن ربنا أكّل جابر وعياله، وأكّل الرسول وصحابته، وأكّل الجيش كله… صح؟"),
        (309.66, 314.30, "المعجزة حصلت لمّا كلّه قال: الناس… ما قالش: أنا. فإحنا عايزين نتعلّم…"),
        (314.30, None, "كل ده أنا بحكيه ليه؟ عشان إنت… وإنت بتعمل أي حاجة في حياتك… أحسن الناس أنفعهم للناس. صلى الله عليه وسلم… صلى الله عليه وسلم."),
    ]
    hook_scene = {"motes": 20, "cam": {"z0": 1.0, "z1": 1.1, "kick": [0.24, 1.6], "fy": 960},
                  "items": door_scene(people=[{"k": "crowd", "x0": 40, "x1": 470, "y0": 1040, "y1": 1110, "n": 9, "s": 0.62, "seed": 21, "outfits": MEN,
                                               "anim": A("bob", p=0.5, a=6, hop=True, pad=20)}, JABIR(560, 1060, "dua", anim=bob(3, 1))],
                                      extra=[big("الخندقُ كلُّه أكل!", at=-0.25, y=340, fs=104)])}
    scenes = [
        {"src": M0, "motes": 12, "cam": {"z0": 1.0, "z1": 1.08, "kick": [0.1, 0.7], "fy": 1000},
         "items": door_scene(people=[JABIR(420, 1060, anim=bob(3, 1)), {"k": "crowd", "x0": 520, "x1": 760, "y0": 1040, "y1": 1100, "n": 6, "s": 0.62, "seed": 31, "face": "right",
                                                                        "outfits": MEN, "anim": A("walk", vx=60, p=0.7, a=3, pad=20)}],
                             extra=[note("عشرةٌ… بعد عشرة", 0.3)])},
        {"src": 271.00, "motes": 12, "cam": {"z0": 1.12, "z1": 1.04, "fy": 1000},
         "items": interior(night=False, people=[WIFE(760, 1045, flip=True, anim=bob(3, 1)), P(560, 1050, "child", "stand", s=0.72, flip=True, anim=A("bob", p=0.6, a=6, hop=True)),
                                                P(430, 1050, "child2", "stand", s=0.72, anim=A("bob", p=0.7, a=6, hop=True, ph=1)), JABIR(220, 1050, "give")],
                           extra=[note("وأكلَ أهلُ جابر أيضاً", 1.2)])},
        {"src": 275.78, "motes": 30, "cam": {"z0": 1.06, "z1": 1.26, "fy": 1000},
         "items": interior(night=False, people=[{"k": "glow", "x": 540, "y": 900, "r": 260, "color": "#FFE7A8", "op": 0.8, "anim": A("pulse", p=1.8)},
                                                {"k": "fire", "x": 540, "y": 1080, "anim": A("flicker", p=0.6)}, {"k": "pot", "x": 540, "y": 1060, "s": 1.0},
                                                {"k": "steam", "x": 540, "y": 880, "anim": A("bob", p=2.0, a=10)},
                                                {"k": "oven", "x": 900, "y": 1080, "s": 0.8}, {"k": "sparkles", "x": 540, "y": 840, "r": 260, "n": 9, "seed": 4, "anim": A("twinkle", p=1.4)}],
                           extra=[note("«وإنّ بُرمتَنا لتغِطُّ كما هي»", 0.6, y=330, fs=36), note("رواه البخاري", 1.4, y=420, fs=28)])},
        {"src": 286.22, "motes": 30, "cam": {"z0": 1.0, "z1": 1.1, "kick": [0.2, 0.9], "fy": 900},
         "items": light_scene(extra=[big("معجزة!", at=0.0, until=287.0 - 286.22 + 0.5, y=380, fs=140),
                                     note("متى حدثت المعجزة؟", 287.2 - 286.22, y=380, fs=42)])},
        {"src": 289.76, "motes": 12, "cam": {"z0": 1.14, "z1": 1.06, "fy": 1000},
         "items": interior(night=False, people=[JABIR(300, 1050, "point", anim=bob(3, 1)), P(600, 1050, "child", "stand", s=0.72, flip=True), P(720, 1050, "child2", "stand", s=0.72, flip=True)],
                           extra=[note("حين لم يقل جابر: «أنا وأولادي»", 0.4, fs=36),
                                  note("ونحن نقول: المهمّ أولادي…", 292.16 - 289.76, y=440, fs=34)])},
        {"src": 296.30, "motes": 22, "cam": {"z0": 1.0, "z1": 1.1, "kick": [0.08, 0.7], "fy": 980},
         "items": trench_scene(kind="sunset", people=NUR(420, 1010, 0.85) + [JABIR(760, 1040, "give", flip=True, anim=bob(3, 1))],
                               extra=[note("قدّمَ النبيَّ ﷺ على أولاده", 0.4),
                                      note("ودعا ﷺ الجيشَ كلَّه", 300.18 - 296.30, y=440, fs=36)])},
        {"src": 303.72, "motes": 26, "cam": {"z0": 1.04, "z1": 1.12, "fy": 980},
         "items": garden(palace=False, people=[{"k": "crowd", "x0": 80, "x1": 1000, "y0": 1040, "y1": 1120, "n": 10, "s": 0.55, "seed": 41, "outfits": MEN, "pose": "sit"}] + NUR(540, 1040, 0.6),
                         extra=[note("أكلَ الجميع… وبقيَ الطعام", 0.4)])},
        {"src": 309.66, "motes": 20, "cam": {"z0": 1.12, "z1": 1.04, "fy": 950},
         "items": light_scene(extra=[big("«الناس»… لا «أنا»", at=0.2, y=380, fs=96)])},
        {"src": 314.30, "motes": 34, "cam": {"z0": 1.0, "z1": 1.12, "kick": [0.1, 0.8], "fy": 950},
         "items": light_scene(kind="dawn", extra=[{"k": "crowd", "x0": 80, "x1": 1000, "y0": 1000, "y1": 1100, "n": 10, "s": 0.55, "seed": 51, "outfits": MEN},
                                                  big("أحسنُ الناس…", at=317.16 - 314.30, y=330, fs=96),
                                                  big("أنفعُهم للناس", at=318.68 - 314.30, y=460, fs=96)])},
    ]
    fx = [{"t": 0.05, "k": "shake", "a": 10, "d": 0.35}, {"t": 0.8, "k": "punch", "z": 0.07, "d": 0.6},
          {"src": 269.48, "k": "punch", "z": 0.07, "d": 0.6}, {"src": 286.22, "k": "flash", "a": 0.6, "d": 0.45}, {"src": 286.22, "k": "shake", "a": 12, "d": 0.4},
          {"src": 305.46, "k": "punch", "z": 0.05, "d": 0.5}, {"src": 312.6, "k": "punch", "z": 0.06, "d": 0.5},
          {"src": 317.16, "k": "flash", "a": 0.35, "d": 0.5}, {"src": 318.68, "k": "punch", "z": 0.06, "d": 0.6}]
    return build(5, (269.44, 270.98), (M0, 321.85), "الخندق كله أكل!", spans, hook_scene, scenes, fx,
                 title=["أكلَ الجيشُ كلُّه…", "ولم ينقص الطعام!"], title_hl=[(0, 1), (0, 2)],
                 subtitle={"words": ["معجزة", "بيت", "جابر"], "hl": [0]}, cover_at=1.0,
                 end={"l1": "شارِكها… لعلّها تكون صدقةً جاريةً لك", "hl1": [3, 4], "l2": f"تابِع {H} للمزيد"})


BASE = {"lead": 0.0, "tail": 3.0, "title_size": 100, "title_anim": 0.45, "cap_pop": 0.14, "progress": True}
nxt = lambda n: {"l1": f"يُتبَع في Part {n}…", "hl1": [2, 3], "l2": f"تابِع {H} حتى لا يفوتك"}
PARTS = {1: part1, 2: part2, 3: part3, 4: part4, 5: part5}

if __name__ == "__main__":
    for n in [int(a) for a in sys.argv[1:]] or PARTS:
        sp = PARTS[n]()
        print(write_spec(sp), len(sp["captions"]), "captions", f"{sp['a_end']:.1f}s")
