"""Épisode 18 (pourquoi) : Les animaux de la nuit.
Chouquette la chouette, Zigzag la chauve-souris, Moustache le chat et Piquou le hérisson reviennent ;
on rencontre Zyeux le tarsier et Kiri le kiwi. Tous répondent eux-mêmes aux grandes questions des enfants."""
import math, random, os, sys
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep13_foret import chouette, herisson, chauve_souris, fern
from ep05_cinq_sens import chat

OL = "#3a2e2a"
STATE = {"glow": 0.0, "flap": 0}


# ================================================================ nouveaux personnages
@lru_cache(None)
def tarsier(blink=False, mouth_state="smile"):
    """Zyeux le tarsier : tout petit primate, yeux immenses, grandes oreilles, longs doigts, queue fine à pompon."""
    p = Pen(560, 640)
    fur, fur_d, belly = "#b08d6a", "#8a6a4c", "#e2cfb0"
    # queue fine qui pend, avec un pompon
    p.stroke(bezier((330, 520), (450, 560), (500, 470), (520, 380), 30), fur_d, 14, 9, OL, 3)
    p.ell(520, 360, 22, 40, fur, OL, 3)
    # pattes arrière repliées (longues)
    for sx in (-1, 1):
        p.ell(280 + sx * 95, 520, 58, 80, fur, OL, 4)
        p.ell(280 + sx * 120, 612, 52, 18, fur_d, OL, 4)
        for k in range(3):
            p.circ(280 + sx * 120 + (k - 1) * 30, 620, 11, "#e9b9a0", OL, 2)
    # corps
    p.ell(280, 450, 118, 130, fur, OL, 5)
    p.ell(280, 475, 70, 88, belly)
    # bras et longs doigts à ventouses
    for sx in (-1, 1):
        p.stroke([(280 + sx * 80, 400), (280 + sx * 70, 480), (280 + sx * 40, 520)], fur_d, 26, 22, OL, 3)
        for k in range(3):
            p.circ(280 + sx * 40 + (k - 1) * 16, 532, 10, "#e9b9a0", OL, 2)
    # oreilles
    for sx in (-1, 1):
        p.ell(280 + sx * 150, 110, 62, 74, fur, OL, 4)
        p.ell(280 + sx * 150, 115, 38, 50, "#f1b7b7")
    # tête
    p.circ(280, 230, 145, fur, OL, 5)
    p.ell(280, 300, 70, 46, belly)
    # yeux immenses
    for sx in (-1, 1):
        x = 280 + sx * 70
        if blink:
            p.circ(x, 222, 64, fur_d, OL, 4)
            p.arc(x, 220, 44, 30, 20, 160, "#2b2b2b", 9)
        else:
            p.circ(x, 222, 64, "#ffffff", OL, 4)
            p.circ(x, 222, 56, "#e3a72f")
            eye(p, x, 224, 40)
    p.ell(280, 292, 10, 7, OL)
    cheek(p, 175, 300, 18)
    cheek(p, 385, 300, 18)
    art.mouth(p, 280, 318, 20, mouth_state)
    return p.done()


@lru_cache(None)
def kiwi(blink=False, mouth_state="smile"):
    """Kiri le kiwi : boule de plumes brunes comme des poils, long bec fin avec les narines au bout, sans ailes visibles."""
    p = Pen(660, 540)
    body, dark, legc = "#8d6e4a", "#6f5338", "#d9b27a"
    # pattes solides
    for x in (330, 430):
        p.stroke([(x, 400), (x - 6, 505)], legc, 26, 22, OL, 4)
        for dx in (-34, 0, 34):
            p.stroke([(x - 6, 505), (x - 6 + dx, 528)], legc, 12, 10, OL, 3)
    # corps en forme d'œuf
    p.ell(380, 290, 220, 165, body, OL, 5)
    rnd = random.Random(3)
    for _ in range(70):
        x, y = rnd.uniform(220, 560), rnd.uniform(170, 420)
        if ((x - 380) / 205) ** 2 + ((y - 290) / 150) ** 2 < 1:
            p.line([(x, y), (x + rnd.uniform(-8, 8), y + 18)], dark, 3)
    # tête
    p.circ(225, 210, 100, body, OL, 5)
    p.circ(225, 210, 94, body)
    # long bec un peu courbé, narines au bout
    p.stroke(bezier((150, 232), (95, 250), (60, 300), (40, 380), 30), "#efdcae", 26, 12, OL, 4)
    p.circ(42, 372, 4, OL)
    p.circ(52, 366, 4, OL)
    eye(p, 225, 185, 19, closed=blink)
    cheek(p, 255, 235, 15)
    art.mouth(p, 165, 255, 14, mouth_state)
    return p.done()


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


def CHAT_NUIT(b=False, m="smile"):
    return chat_glow(b, m, round(STATE["glow"] * 4) / 4)


@lru_cache(None)
def chat_glow(b, m, g):
    """Moustache le chat ; g = éclat de ses yeux quand la lampe les éclaire (0 à 1)."""
    sp = chat(b, m).copy()
    if g > 0 and not b:
        p = Pen(sp.width, sp.height, 1)
        for x in (218, 322):
            for r, a in ((48, 60), (36, 110), (26, 170)):
                p.circ(x, 222, r, (190, 255, 120, int(a * g)))
        sp.alpha_composite(p.done())
    return sp


def ZIG(b=False, m="smile"):
    return chauve_souris(b, m, STATE["flap"])


CHOU, PIQ, ZYEUX, KIRI = F_(chouette), F_(herisson), F_(tarsier), F_(kiwi)

CAST = {
    "chou": dict(fn=CHOU, voice="doux", name="Chouquette la chouette", tag="#ae3ec9"),
    "zig": dict(fn=ZIG, voice="tres_aigu", name="Zigzag la chauve-souris", tag="#7048e8"),
    "chat": dict(fn=CHAT_NUIT, voice=(1.0, 1.18), name="Moustache le chat", tag="#f08c00"),
    "zyeux": dict(fn=ZYEUX, voice=(0.96, 1.3), name="Zyeux le tarsier", tag="#c2255c"),
    "kiri": dict(fn=KIRI, voice=(1.02, 1.08), name="Kiri le kiwi", tag="#2b8a3e"),
    "piq": dict(fn=PIQ, voice="aigu", name="Piquou le hérisson", tag="#a0522d"),
}


def who(key, **k):
    d = dict(CAST[key])
    d.update(k)
    return d


def pop(F, sp, x, y, t, t0, sc=1.0, rot=0.0, anchor="c", alpha=1.0):
    if t < t0:
        return False
    k = back_out(prog(t, t0, 0.5), 2.2)
    F.put(sp, x, y, sc=max(0.05, k * sc), rot=rot, anchor=anchor, alpha=alpha)
    return True


# ================================================================ décors
def _stars(p, n, ymax, seed, a0=110):
    rnd = random.Random(seed)
    for _ in range(n):
        p.circ(rnd.uniform(0, W), rnd.uniform(0, ymax), rnd.uniform(2, 4.5), (255, 255, 230, int(rnd.uniform(a0, 230))))


def _moon(p, x, y, r=90):
    p.circ(x, y, r + 40, (255, 249, 219, 40))
    p.circ(x, y, r, "#fff9db")
    p.circ(x - r * 0.3, y - r * 0.2, r * 0.2, "#ffec99")
    p.circ(x + r * 0.35, y + r * 0.3, r * 0.13, "#ffec99")


def _round_tree(p, x, y, s, trunk, leaf, leaf2):
    p.rect(x - 22 * s, y - 230 * s, x + 22 * s, y, 10, trunk, OL, 3)
    for dx, dy, r, c in ((-70, -260, 110, leaf2), (70, -270, 105, leaf2), (0, -340, 125, leaf)):
        p.circ(x + dx * s, y + dy * s, r * s, c, OL, 3)


@lru_cache(None)
def bg_crepuscule(v=0):
    """v=0 coucher de soleil, v=1 nuit étoilée (récap), v=2 lever du jour (fin)."""
    tops = (("#5f3dc4", "#ff922b"), ("#1b2559", "#3b5bdb"), ("#74c0fc", "#ffd8a8"))
    img = to_img(vgrad(*tops[v]))
    p = Pen(W, H, 2)
    if v == 1:
        _stars(p, 110, 600, 8)
        _moon(p, 1560, 170, 85)
    else:
        sy = 700 if v == 0 else 640
        sc = "#ffa94d" if v == 0 else "#ffe066"
        p.circ(1350, sy, 150, sc)
        if v == 2:
            for i in range(12):
                a = math.radians(i * 30)
                p.line([(1350 + 180 * math.cos(a), sy + 180 * math.sin(a)),
                        (1350 + 240 * math.cos(a), sy + 240 * math.sin(a))], "#ffe066", 12)
    hc = (("#7e57c2", "#5e35b1", "#4527a0"), ("#2b3a7a", "#24326a", "#1d2a5c"), ("#8ce99a", "#69db7c", "#51cf66"))[v]
    hills(p, 690, 40, hc[0], 3, 0.8)
    hills(p, 800, 30, hc[1], 5, 1.1)
    for x, s in ((260, 0.8), (1700, 0.7)):
        _round_tree(p, x, 840, s, "#4a3a5c" if v < 2 else "#8a5a33", hc[2] if v < 2 else "#40c057",
                    hc[1] if v < 2 else "#2f9e44")
    hills(p, 880, 20, hc[2], 7, 1.4)
    p.rect(0, 920, W, H, 0, hc[2])
    rnd = random.Random(2)
    for _ in range(30):
        x = rnd.uniform(0, W)
        p.line([(x, 1000 + rnd.uniform(0, 60)), (x + 8, 970 + rnd.uniform(0, 60))], hc[1], 5)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_chene(v=0):
    """Le grand chêne de Chouquette au clair de lune. v=1 : vue plus bleue avec la souche à droite."""
    img = to_img(vgrad("#1e2b6b", "#5b6fd6" if v == 0 else "#4dabf7"))
    p = Pen(W, H, 2)
    _stars(p, 80, 560, 11 + v)
    _moon(p, 1180 if v == 0 else 1000, 180, 100)
    hills(p, 760, 40, "#2c3e8c", 4, 0.7)
    hills(p, 860, 25, "#2b5f5a", 6, 1.2)
    p.rect(0, 900, W, H, 0, "#2b5f5a")
    # grand chêne à droite, avec un trou rond
    p.poly([(1720, 920), (1760, 300), (1900, 280), (1940, 920)], "#6b4a3a", OL, 5)
    p.ell(1820, 520, 46, 60, "#2b1d17", OL, 4)
    p.stroke([(1760, 380), (1560, 300), (1420, 320)], "#6b4a3a", 46, 26, OL, 5)
    for x, y, r in ((1500, 230, 110), (1700, 150, 150), (1880, 160, 140), (1380, 300, 80)):
        p.circ(x, y, r, "#2f6b4f", OL, 4)
    # souche où se pose Chouquette
    p.ell(560, 860, 170, 40, "#8a5a33", OL, 5)
    p.rect(390, 860, 730, 990, 20, "#6b4a3a", OL, 5)
    p.ell(560, 860, 160, 34, "#c99467", OL, 4)
    for r in (110, 70, 30):
        p.ell(560, 860, r, r * 0.21, None, "#a0673d", 3)
    for x, s in ((180, 1.0), (1000, 0.8), (1300, 0.9)):
        fern(p, x, 1030, s, "#1f6f50")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_grotte():
    """Entrée de grotte au crépuscule, d'où sortent les chauves-souris."""
    img = to_img(vgrad("#3b2a6b", "#f08c8c"))
    p = Pen(W, H, 2)
    _stars(p, 40, 380, 21)
    _moon(p, 1450, 150, 60)
    hills(p, 780, 40, "#5a4a8a", 12, 0.9)
    # falaise et grotte à gauche
    pts = [(0, 200), (260, 160), (520, 260), (700, 520), (760, 1080), (0, 1080)]
    p.poly(pts, "#7a6a7a", OL, 5)
    p.ell(360, 760, 230, 300, "#2a2140", OL, 5)
    p.ell(360, 800, 200, 260, "#1d1730")
    for x, y, r in ((120, 330, 50), (520, 420, 40), (640, 700, 45), (220, 520, 30)):
        p.ell(x, y, r, r * 0.6, "#8e7e8e", OL, 3)
    p.rect(0, 960, W, H, 0, "#4f6b4a")
    hills(p, 940, 18, "#4f6b4a", 3, 1.6)
    for x in (900, 1200, 1500, 1800):
        p.ell(x, 970, 90, 40, "#3f5a3a", OL, 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_toits():
    """Les toits de la ville la nuit : cheminées, fenêtres allumées, la Lune."""
    img = to_img(vgrad("#16224d", "#4263b5"))
    p = Pen(W, H, 2)
    _stars(p, 70, 450, 31)
    _moon(p, 1500, 170, 95)
    rnd = random.Random(6)
    x = -40
    cols = ("#5c4b8a", "#4a5a9a", "#6a4b7a", "#3f5a8a")
    while x < W:
        w = rnd.uniform(200, 320)
        h = rnd.uniform(380, 560)
        top = 1000 - h
        c = rnd.choice(cols)
        p.rect(x, top, x + w, 1100, 0, c, OL, 3)
        p.poly([(x - 20, top), (x + w / 2, top - 110), (x + w + 20, top)], "#8a3b3b", OL, 4)
        p.rect(x + w * 0.65, top - 140, x + w * 0.65 + 36, top - 50, 3, "#7a4a3a", OL, 3)
        for wx in range(int(x + 30), int(x + w - 50), 80):
            for wy in range(int(top + 50), 960, 120):
                lit = rnd.random() < 0.45
                p.rect(wx, wy, wx + 44, wy + 60, 6, "#ffd43b" if lit else "#2a3566", OL, 2)
        x += w + rnd.uniform(10, 40)
    # toit au premier plan (où s'assoit Moustache)
    p.poly([(-20, 1080), (-20, 900), (1300, 900), (1400, 1080)], "#b04a3a", OL, 5)
    for xx in range(0, 1300, 70):
        p.line([(xx, 900), (xx + 10, 1080)], "#8f3a2e", 3)
    p.rect(980, 760, 1060, 905, 4, "#8a5a4a", OL, 4)
    p.rect(966, 745, 1074, 775, 4, "#6e4537", OL, 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_jungle():
    """Forêt tropicale d'Asie la nuit : grandes feuilles, lianes, une branche pour Zyeux."""
    img = to_img(vgrad("#0f3b4a", "#2f8a7a"))
    p = Pen(W, H, 2)
    _stars(p, 30, 260, 41)
    _moon(p, 1250, 130, 70)
    rnd = random.Random(9)
    for i in range(9):
        x = i * 240 + rnd.uniform(-40, 40)
        p.rect(x - 30, 120, x + 30, H, 12, "#2a5a4a", OL, 3)
    for _ in range(14):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 300)
        p.stroke(bezier((x, -10), (x + 60, y), (x - 40, y + 150), (x + 20, y + 300), 20), "#3f8a5a", 10, 6)
    # grandes feuilles
    for x, y, a, s in ((120, 980, -30, 1.2), (1800, 980, 30, 1.3), (1500, 1020, -10, 1.0), (700, 1030, 15, 1.0),
                       (1100, 1010, -25, 0.9)):
        p.poly(rot_ell(x, y - 120 * s, 70 * s, 170 * s, a), "#2f9e44", OL, 4)
        p.line([(x, y), (x + math.sin(math.radians(a)) * 260 * s, y - 280 * s)], "#1f6f3a", 4)
    # branche horizontale
    p.stroke([(-20, 820), (500, 800), (980, 830), (1180, 790)], "#7a5233", 58, 40, OL, 5)
    p.circ(1050, 760, 60, "#2f9e44", OL, 3)
    p.circ(1140, 740, 50, "#37b24d", OL, 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


def _tree_fern(p, x, y, h, s=1.0):
    p.rect(x - 16 * s, y - h, x + 16 * s, y, 8, "#5b4636", OL, 3)
    for i in range(9):
        a = math.radians(-180 + i * 22.5)
        ex, ey = x + math.cos(a) * 260 * s, y - h + math.sin(a) * 140 * s + 60
        p.stroke(bezier((x, y - h), ((x + ex) / 2, y - h - 60 * s), (ex, ey)), "#2f9e44", 18 * s, 6 * s, OL, 2)


@lru_cache(None)
def bg_fougeres():
    """Sous-bois de Nouvelle-Zélande : fougères arborescentes, mousse, sol avec des vers."""
    img = to_img(vgrad("#1b3a5a", "#3f7a8a"))
    p = Pen(W, H, 2)
    _stars(p, 60, 420, 51)
    _moon(p, 380, 150, 75)
    hills(p, 700, 50, "#2a5a5a", 2, 0.8)
    for x, h, s in ((1150, 520, 1.0), (1650, 600, 1.2), (150, 450, 0.8), (750, 380, 0.7)):
        _tree_fern(p, x, 860, h, s)
    p.rect(0, 860, W, H, 0, "#6b4f3a")
    hills(p, 850, 14, "#4c8a3a", 4, 1.8)
    p.rect(0, 862, W, 880, 0, "#4c8a3a")
    # sol en coupe : petits cailloux
    rnd = random.Random(12)
    for _ in range(30):
        p.ell(rnd.uniform(0, W), rnd.uniform(930, 1070), rnd.uniform(8, 16), rnd.uniform(5, 10), "#8a6a50")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_jardin():
    """Un jardin un soir d'automne : haie, barrière, maison éclairée, feuilles mortes."""
    img = to_img(vgrad("#23356e", "#7b8fd6"))
    p = Pen(W, H, 2)
    _stars(p, 60, 420, 61)
    _moon(p, 300, 160, 80)
    # maison au loin
    p.rect(1250, 380, 1700, 760, 6, "#e9c46a", OL, 4)
    p.poly([(1220, 390), (1475, 220), (1730, 390)], "#a33f3f", OL, 4)
    for x in (1320, 1540):
        p.rect(x, 450, x + 110, 560, 8, "#ffd43b", OL, 3)
        p.line([(x + 55, 450), (x + 55, 560)], OL, 3)
    p.rect(1440, 620, 1520, 760, 8, "#7a4a3a", OL, 3)
    # haie
    for i in range(14):
        p.circ(i * 150, 760, 110, "#2f7a4f", OL, 3)
    p.rect(0, 760, W, 880, 0, "#2f7a4f")
    # barrière
    for x in range(40, W, 140):
        p.rect(x, 700, x + 50, 900, 6, "#c9a27e", OL, 3)
    p.rect(0, 760, W, 790, 4, "#b08d6a", OL, 3)
    p.rect(0, 880, W, H, 0, "#3f8a4f")
    rnd = random.Random(5)
    for _ in range(26):
        p.poly(rot_ell(rnd.uniform(0, W), rnd.uniform(920, 1060), 22, 11, rnd.uniform(0, 180), 16),
               rnd.choice(("#f59f00", "#e8590c", "#d9480f")), OL, 2)
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ effets
@lru_cache(None)
def glow(r, col=(255, 236, 140)):
    p = Pen(r * 4, r * 4, 1)
    for k in range(6, 0, -1):
        p.circ(r * 2, r * 2, r * 2 * k / 6, (*col, int(30 + 25 * (6 - k))))
    p.circ(r * 2, r * 2, r * 0.45, (255, 255, 230, 255))
    return p.done()


@lru_cache(None)
def twinkle(size=26):
    p = Pen(size * 2, size * 2, 2)
    c = size
    p.poly([(c, 0), (c + size * 0.22, c - size * 0.22), (2 * c, c), (c + size * 0.22, c + size * 0.22), (c, 2 * c),
            (c - size * 0.22, c + size * 0.22), (0, c), (c - size * 0.22, c - size * 0.22)], "#fff9db")
    return p.done()


def stars_fx(F, S, t, ymax=420, seed=0):
    rnd = random.Random(seed)
    for i in range(10):
        x, y = rnd.uniform(60, W - 60), rnd.uniform(40, ymax)
        a = max(0.0, math.sin(t * 1.7 + i * 1.3))
        if a > 0.05:
            F.put(twinkle(22), x, y, sc=0.6 + 0.5 * a, alpha=a, rot=t * 30)
    # étoile filante de temps en temps
    k = (t % 9.0) / 1.2
    if k < 1:
        x0, y0 = 300 + (int(t / 9) * 530) % 1200, 80
        F.put(twinkle(18), x0 + k * 500, y0 + k * 200, alpha=1 - k)
        for j in range(5):
            F.put(glow(4), x0 + (k - j * 0.04) * 500, y0 + (k - j * 0.04) * 200, alpha=max(0, 0.7 - j * 0.14) * (1 - k))


def fireflies(F, t, n=8, seed=3, ymin=550, ymax=950):
    rnd = random.Random(seed)
    for i in range(n):
        x0, y0 = rnd.uniform(80, W - 80), rnd.uniform(ymin, ymax)
        a = 0.5 + 0.5 * math.sin(t * 2.3 + i * 2.1)
        F.put(glow(7), x0 + 40 * math.sin(t * 0.6 + i), y0 + 25 * math.cos(t * 0.8 + i * 1.7), alpha=a)


def soir_fx(F, S, t):
    STATE["flap"] = 0
    if S.cast.get("zig"):
        STATE["flap"] = int(t * 6) % 3
    stars_fx(F, S, t, 380, 1)
    fireflies(F, t, 6, 4)


def recap_fx(F, S, t):
    STATE["flap"] = int(t * 6) % 3
    STATE["glow"] = 0.0
    stars_fx(F, S, t, 520, 2)
    fireflies(F, t, 10, 7, 600, 900)


@lru_cache(None)
def arrow_turn():
    """Flèche courbe : trois quarts de tour."""
    p = Pen(260, 260, 2)
    pts = [(130 + 95 * math.cos(math.radians(a)), 130 + 95 * math.sin(math.radians(a))) for a in range(-90, 181, 6)]
    p.line(pts, "#ffd43b", 16)
    ex, ey = pts[-1]
    p.poly([(ex - 26, ey - 6), (ex + 26, ey - 6), (ex, ey - 40)], "#ffd43b")
    return p.done()


def chene_fx(F, S, t):
    stars_fx(F, S, t, 420, 3)
    fireflies(F, t, 5, 9, 700, 950)
    if len(S.cues) > 3:
        t0 = S.cue(3) - 0.2
        if t > t0 and t < S.cue(3) + 9:
            pop(F, arrow_turn(), 860, 400, t, t0, 1.0, rot=-(t - t0) * 60)


@lru_cache(None)
def feather():
    """Plume de chouette avec le bord frangé comme un peigne."""
    p = Pen(260, 520, 2)
    p.poly(rot_ell(130, 250, 85, 220, 0), "#c79b6d", OL, 4)
    for i in range(18):
        y = 60 + i * 22
        p.line([(130, y), (60 + (i % 2) * 6, y + 30)], "#a0673d", 3)
        p.line([(130, y), (200 - (i % 2) * 6, y + 30)], "#a0673d", 3)
    for i in range(22):
        y = 90 + i * 17
        x = 130 - 85 * math.sqrt(max(0, 1 - ((y - 250) / 220) ** 2))
        p.line([(x, y), (x - 26, y + 8)], "#e9c9a0", 4)
    p.line([(130, 20), (130, 500)], "#f3d9b1", 6)
    return p.done()


def plume_fx(F, S, t):
    stars_fx(F, S, t, 420, 4)
    if len(S.cues) > 2:
        t0 = S.cue(2) - 0.3
        if t0 < t < S.cue(4) - 0.4:
            pop(F, feather(), 1040, 560, t, t0, 0.9, rot=12 + 6 * math.sin(t * 1.5))
    if len(S.cues) > 4:
        t1 = S.cue(4) - 0.3
        if t > t1:
            for i in range(3):
                k = ((t - t1) * 0.5 + i / 3) % 1
                F.put(_ring(int(40 + 120 * k)), 560, 560, alpha=(1 - k) * 0.8)


@lru_cache(None)
def _ring(r, col=(255, 255, 255)):
    p = Pen(r * 2 + 20, r * 2 + 20, 2)
    p.arc(r + 10, r + 10, r, r, 0, 360, (*col, 230), 8)
    return p.done()


@lru_cache(None)
def _echo(r):
    p = Pen(r * 2 + 20, r * 2 + 20, 2)
    p.arc(r + 10, r + 10, r, r, -40, 40, (255, 236, 153, 255), 9)
    return p.done()


@lru_cache(None)
def moth():
    p = Pen(120, 90, 2)
    for sx in (-1, 1):
        p.ell(60 + sx * 28, 40, 28, 22, "#e9d8a6", OL, 3)
        p.ell(60 + sx * 22, 62, 18, 14, "#d9c08a", OL, 3)
    p.ell(60, 50, 8, 26, "#8a6a4c", OL, 2)
    return p.done()


def grotte_fx(F, S, t):
    STATE["flap"] = int(t * 6) % 3
    stars_fx(F, S, t, 360, 5)
    c = S.cast["zig"]
    if len(S.cues) > 2 and t > S.cue(2) - 0.3:
        x0 = c["x"] + 170
        for i in range(4):
            k = ((t - S.cue(2)) * 0.7 + i / 4) % 1
            F.put(_echo(int(40 + 220 * k)), x0 + 600 * k, c["y"] - 230, alpha=1 - k)
    if len(S.cues) > 3 and t > S.cue(3) - 0.3:
        F.put(moth(), 1240 + 60 * math.sin(t * 1.3), 360 + 40 * math.sin(t * 2.1), sc=1.1, rot=10 * math.sin(t * 9))


@lru_cache(None)
def beam(alpha):
    p = Pen(1200, 400, 1)
    p.poly([(1200, 170), (0, 0), (0, 400), (1200, 230)], (255, 244, 180, alpha))
    return p.done()


@lru_cache(None)
def lamp():
    p = Pen(200, 110, 2)
    p.rect(40, 30, 170, 80, 14, "#4dabf7", OL, 4)
    p.poly([(170, 20), (198, 10), (198, 100), (170, 90)], "#ffd43b", OL, 4)
    return p.done()


def toits_fx(F, S, t):
    stars_fx(F, S, t, 360, 6)
    STATE["glow"] = 0.0
    if len(S.cues) > 2:
        t0, t1 = S.cue(2) - 0.4, S.cue(4) - 0.2
        if t0 < t < t1:
            k = min(prog(t, t0, 0.6), 1 - prog(t, t1 - 0.6, 0.6))
            F.put(lamp(), 1700, 640, sc=1.0, alpha=k)
            F.put(beam(int(90 * k)), 1100, 600, alpha=1)
            STATE["glow"] = k


@lru_cache(None)
def jump_arc():
    p = Pen(900, 360, 2)
    pts = [(40 + i * 820 / 30, 320 - math.sin(math.pi * i / 30) * 280) for i in range(31)]
    for i in range(0, 31, 2):
        p.circ(pts[i][0], pts[i][1], 10, (255, 236, 153, 230))
    return p.done()


def jungle_fx(F, S, t):
    stars_fx(F, S, t, 240, 7)
    fireflies(F, t, 7, 11, 300, 700)
    if len(S.cues) > 4:
        t0 = S.cue(4) - 0.3
        if t0 < t < S.cue(4) + 7:
            pop(F, jump_arc(), 1000, 600, t, t0, 1.0)


@lru_cache(None)
def worm(ph):
    p = Pen(200, 80, 2)
    pts = [(20 + i * 8, 40 + 14 * math.sin(i * 0.5 + ph)) for i in range(21)]
    p.line(pts, "#ff8fab", 18)
    p.circ(pts[-1][0], pts[-1][1], 4, OL)
    return p.done()


@lru_cache(None)
def smell(ph):
    p = Pen(80, 200, 2)
    pts = [(40 + 18 * math.sin(i * 0.6 + ph), 190 - i * 9) for i in range(20)]
    p.line(pts, (255, 255, 255, 200), 6)
    return p.done()


def kiwi_fx(F, S, t):
    stars_fx(F, S, t, 400, 8)
    for i, (x, y) in enumerate(((420, 1000), (900, 1040), (1350, 990), (1750, 1030))):
        F.put(worm(int(t * 4 + i) % 6), x + 15 * math.sin(t + i), y)
    if len(S.cues) > 2 and t > S.cue(2) - 0.3:
        c = S.cast["kiri"]
        tipx = c["x"] - (330 - 40) * c["sc"] * (-1 if c.get("flip") else 1)
        for i in range(3):
            k = ((t - S.cue(2)) * 0.8 + i / 3) % 1
            F.put(smell(i * 2), tipx + 10 * i, c["y"] + 30 - k * 160, sc=0.8, alpha=(1 - k) * 0.9)


@lru_cache(None)
def egg():
    p = Pen(200, 260, 2)
    p.ell(100, 135, 80, 110, "#f8f9fa", OL, 5)
    p.ell(75, 95, 18, 28, "#ffffff")
    return p.done()


def jardin_fx(F, S, t):
    stars_fx(F, S, t, 380, 9)
    fireflies(F, t, 5, 13, 560, 760)
    if len(S.cues) > 2 and t > S.cue(2) - 0.3:
        k = prog(t, S.cue(2) - 0.3, 6.0)
        n = int(18 * k)
        for i in range(n):
            x = 700 + i * 60
            y = 1030 - 25 * math.sin(i * 0.7)
            F.put(glow(5, (255, 255, 255)), x, y, alpha=0.7)


def intro_fx(F, S, t):
    STATE["flap"] = int(t * 6) % 3
    stars_fx(F, S, t, 420, 10)
    fireflies(F, t, 8, 14, 500, 900)
    for i, (fn, x, sc, fl) in enumerate(((CHOU, 830, 0.42, False), (ZYEUX, 1110, 0.38, False),
                                         (KIRI, 1420, 0.36, True), (PIQ, 1720, 0.42, True))):
        t1 = 1.8 + i * 0.4
        if t < t1:
            continue
        k = back_out(prog(t, t1, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, H - 30 - hop + (1 - k) * 300, sc, rot=rot, flip=fl, anchor="b",
              sx=sx, sy=sy)
    F.put(ZIG(blinking(t, 7)), 1500 + 200 * math.sin(t * 0.7), 330 + 40 * math.sin(t * 1.9), sc=0.45)


# ================================================================ 0. intro
s_intro = intro2("Les animaux de la nuit", [
    "Pourquoi les yeux du chat brillent-ils dans le noir ? Et quel petit animal a des yeux aussi gros que son cerveau ?",
    "Bonsoir, c'est Mini ! Le soleil se couche… et toute une bande d'animaux se réveille. Ce soir, on part à la rencontre des animaux de la nuit !",
    "Huit grandes questions, des amis qui parlent, et un petit quiz à la fin. Allume ta lampe de poche… et suis-moi, sans faire de bruit !",
], lambda: bg_crepuscule(1), title_cue=1, extras=intro_fx, title_ol="#5f3dc4")

# ================================================================ 1. pourquoi vivre la nuit
q_why = talk2("POURQUOI DES ANIMAUX VIVENT LA NUIT ?", [
    ("mini", "Première grande question : pourquoi certains animaux vivent-ils la nuit ? Regarde, le soleil se couche… Qui arrive là-bas ?"),
    ("chou", "Hou hou ! Bonsoir les amis ! C'est moi, Chouquette la chouette. Pour moi, la journée commence maintenant !"),
    ("zig", "Et moi aussi ! Je suis Zigzag, la chauve-souris. Le jour, je dors bien au calme… et la nuit, je m'envole !"),
    ("chou", "Les animaux qui vivent la nuit, on les appelle des animaux nocturnes. Ils dorment le jour, et ils se réveillent le soir."),
    ("zig", "La nuit, il fait plus frais, c'est plus calme… et il y a plein de petits insectes qui volent. Miam !"),
    ("chou", "Et comme beaucoup d'animaux du jour sont couchés, il y a moins de monde pour chercher à manger au même endroit que nous !"),
    ("mini", "Alors la nuit, ce n'est pas vide du tout… c'est une deuxième ville qui se réveille !"),
], lambda: bg_crepuscule(0), {
    "chou": who("chou", x=430, y=1000, sc=0.85),
    "zig": who("zig", x=900, y=640, sc=0.75, enter=("c2", -300, 1.4)),
}, extras=soir_fx, lab_bg="#7048e8", chips_x=1460, chips_y0=300,
    chip_items=[(3, "Nocturne = actif la nuit", "#7048e8"), (4, "Plus frais, plus calme", "#1971c2"),
                (5, "Plein d'insectes", "#2b8a3e")])

# ================================================================ 2. grands yeux de la chouette
q_eyes = talk2("POURQUOI LA CHOUETTE A DE SI GRANDS YEUX ?", [
    ("mini", "Deuxième question… Chouquette, pourquoi as-tu de si grands yeux ?"),
    ("chou", "Pour voir dans le noir ! Mes grands yeux attrapent beaucoup de lumière : même la petite lumière de la Lune et des étoiles me suffit."),
    ("chou", "Mais j'ai un petit secret : mes yeux ne peuvent pas bouger ! Ils sont en forme de tube, et ils restent toujours bien droits."),
    ("chou", "Alors pour regarder à côté, je tourne toute ma tête ! Je peux la tourner jusqu'aux trois quarts d'un tour. Regarde !"),
    ("mini", "Waouh ! Moi, j'ai le torticolis rien qu'en te regardant !"),
    ("chou", "Hi hi ! Mon cou est très souple. Et toi, essaie de regarder derrière toi sans tourner les épaules… Tu vois, c'est plus difficile !"),
], lambda: bg_chene(0), {
    "chou": who("chou", x=560, y=870, sc=0.95),
}, extras=chene_fx, lab_bg="#ae3ec9", chips_x=1240, chips_y0=640,
    chip_items=[(1, "De grands yeux pour la nuit", "#ae3ec9"), (2, "Les yeux ne bougent pas", "#1971c2"),
                (3, "La tête tourne de 3/4 de tour", "#e8590c")])

# ================================================================ 3. voler sans bruit
q_silent = talk2("COMMENT LA CHOUETTE VOLE SANS BRUIT ?", [
    ("mini", "Troisième question ! Chouquette, quand tu voles, on n'entend rien du tout. Comment fais-tu ?"),
    ("chou", "C'est grâce à mes plumes ! Elles sont toutes douces, comme du velours."),
    ("chou", "Et regarde le bord de cette plume : il est frangé, comme les dents d'un petit peigne. L'air passe dedans tout doucement, sans faire de bruit."),
    ("mini", "Comme un vol en chaussons !"),
    ("chou", "Exactement ! Et pendant que je vole sans bruit, mes oreilles écoutent tout. Le rond de plumes autour de mes yeux rassemble les sons, comme une antenne."),
    ("chou", "Chez beaucoup de chouettes, une oreille est un peu plus haute que l'autre. Comme ça, je sais exactement d'où vient le plus petit bruit, même une souris qui trottine sous les feuilles !"),
    ("mini", "Tu as l'ouïe la plus fine de toute la forêt !"),
], lambda: bg_chene(1), {
    "chou": who("chou", x=560, y=870, sc=0.95),
}, extras=plume_fx, lab_bg="#5f3dc4", chips_x=1460, chips_y0=300,
    chip_items=[(1, "Des plumes de velours", "#5f3dc4"), (4, "Un visage-antenne", "#e8590c")])

# ================================================================ 4. chauve-souris
q_bat = talk2("COMMENT LA CHAUVE-SOURIS VOLE DANS LE NOIR ?", [
    ("mini", "Quatrième question. Nous voici devant une grotte… et voilà Zigzag qui s'envole ! Zigzag, comment fais-tu pour voler dans le noir ?"),
    ("zig", "Facile ! Je suis le seul mammifère qui vole vraiment. Mes ailes, ce sont mes mains, avec de très longs doigts, et une peau fine tendue entre eux !"),
    ("zig", "Pour trouver mon chemin, je pousse de petits cris, si aigus que tes oreilles ne peuvent pas les entendre."),
    ("zig", "Les cris rebondissent sur les arbres et sur les insectes, et ils reviennent jusqu'à mes grandes oreilles : c'est l'écho ! Comme ça, je sais où tout se trouve."),
    ("mini", "Alors c'est vrai que les chauves-souris sont aveugles ?"),
    ("zig", "Pas du tout ! Je vois avec mes yeux, moi aussi. Mais l'écho, c'est encore mieux pour voler dans le noir !"),
    ("zig", "Et je suis une super amie des jardins : en une seule nuit, une petite chauve-souris peut manger des centaines de moustiques. Ensuite, au petit matin, je dors la tête en bas !"),
], bg_grotte, {
    "zig": who("zig", x=560, y=640, sc=0.85),
}, extras=grotte_fx, lab_bg="#7048e8", chips_x=1330, chips_y0=470,
    chip_items=[(1, "Ses ailes = ses mains", "#7048e8"), (3, "Elle se guide à l'écho", "#e8590c"),
                (6, "Mange des moustiques", "#2b8a3e")])

# ================================================================ 5. yeux du chat
q_cat = talk2("POURQUOI LES YEUX DU CHAT BRILLENT ?", [
    ("mini", "Cinquième question… Sur les toits de la ville, quelqu'un se promène. Bonsoir, Moustache !"),
    ("chat", "Miaou ! Bonsoir Mini. J'adore me promener le soir, quand tout est calme."),
    ("mini", "Dis-moi, Moustache… quand on t'éclaire avec une lampe, tes yeux brillent ! Regarde !"),
    ("chat", "C'est normal ! Au fond de mes yeux, j'ai comme un petit miroir. La lumière entre, rebondit sur ce miroir, et repasse une deuxième fois dans mon œil."),
    ("chat", "Grâce à lui, j'ai besoin de beaucoup moins de lumière que toi pour voir. Et quand une lampe m'éclaire, ce miroir renvoie la lumière : mes yeux brillent !"),
    ("chat", "Mais attention : dans le noir complet, sans aucune lumière, je ne vois rien non plus. Alors j'utilise mes moustaches, pour sentir ce qui m'entoure."),
    ("mini", "Super ! Et reste bien avec nous : tout à l'heure, il y aura le quiz des animaux de la nuit !"),
], bg_toits, {
    "chat": who("chat", x=560, y=920, sc=0.9),
}, extras=toits_fx, lab_bg="#f08c00", chips_x=1460, chips_y0=300,
    chip_items=[(3, "Un miroir au fond de l'œil", "#f08c00"), (4, "Il voit avec peu de lumière", "#1971c2"),
                (5, "Les moustaches pour sentir", "#2b8a3e")])

# ================================================================ 6. tarsier
q_tarsier = talk2("POURQUOI LE TARSIER A DES YEUX GÉANTS ?", [
    ("mini", "Sixième question ! On s'envole vers les forêts chaudes d'Asie… Oh ! Qui me regarde avec ces yeux immenses ?"),
    ("zyeux", "Coucou ! Je m'appelle Zyeux, et je suis un tarsier. Je vis dans les arbres, sur des îles d'Asie. Je suis si petit que je tiendrais dans ta main !"),
    ("zyeux", "Et chacun de mes yeux est aussi gros que mon cerveau ! Avec des yeux pareils, la nuit, je vois très bien."),
    ("zyeux", "Comme Chouquette, je ne peux pas faire bouger mes yeux. Alors je tourne la tête, presque d'un demi-tour, d'un côté et de l'autre !"),
    ("zyeux", "Et regarde mes longues pattes ! Je saute de branche en branche, et je peux bondir à plusieurs mètres. Hop !"),
    ("mini", "Et le bout de tes doigts est tout rond !"),
    ("zyeux", "Oui, ce sont comme de petits coussinets qui collent un peu. Ils m'aident à bien m'accrocher aux branches pour attraper les insectes."),
], bg_jungle, {
    "zyeux": who("zyeux", x=520, y=830, sc=0.85),
}, extras=jungle_fx, lab_bg="#c2255c", chips_x=1460, chips_y0=300,
    chip_items=[(1, "Il tient dans une main", "#c2255c"), (2, "Œil gros comme son cerveau", "#1971c2"),
                (4, "Il bondit très loin", "#e8590c")])

# ================================================================ 7. kiwi
q_kiwi = talk2("COMMENT LE KIWI TROUVE À MANGER ?", [
    ("mini", "Septième question : direction la Nouvelle-Zélande, tout de l'autre côté de la Terre ! Dans les fougères, quelqu'un renifle…"),
    ("kiri", "Snif, snif… Bonsoir ! Je m'appelle Kiri, et je suis un kiwi. Oui, comme le fruit ! Mais moi, je suis un oiseau."),
    ("kiri", "Un oiseau qui ne vole pas ! Mes ailes sont toutes petites, cachées sous mes plumes. Et mes plumes ressemblent à des poils."),
    ("kiri", "La nuit, pour trouver à manger, j'utilise mon nez ! Mes narines sont tout au bout de mon long bec. Je suis le seul oiseau comme ça !"),
    ("kiri", "Je plonge mon bec dans la terre, je renifle… et je trouve les vers de terre et les insectes cachés dessous."),
    ("mini", "Quel flair ! Et tu as d'autres secrets ?"),
    ("kiri", "Oui ! La maman kiwi pond un œuf énorme : il peut peser environ un cinquième de son poids. C'est l'un des plus gros œufs, pour la taille de l'oiseau !"),
], bg_fougeres, {
    "kiri": who("kiri", x=640, y=900, sc=0.9, flip=True),
}, extras=kiwi_fx, lab_bg="#2b8a3e", chips_x=1460, chips_y0=300,
    chip_items=[(2, "Un oiseau qui ne vole pas", "#2b8a3e"), (3, "Narines au bout du bec", "#e8590c"),
                (6, "Un œuf énorme", "#1971c2")])

# ================================================================ 8. hérisson
q_hedgehog = talk2("OÙ VA LE HÉRISSON LA NUIT ?", [
    ("mini", "Dernière grande question, et on rentre près de la maison… Dans le jardin, ça fait scritch, scritch, sous les feuilles !"),
    ("piq", "C'est moi, Piquou le hérisson ! Le soir, je sors de ma cachette pour faire ma grande promenade."),
    ("piq", "Je marche, je marche… Je peux parcourir jusqu'à deux kilomètres environ en une seule nuit, de jardin en jardin !"),
    ("piq", "Avec mon museau, je cherche des scarabées, des vers, des limaces et des chenilles. Les jardiniers m'aiment bien : je protège leurs salades !"),
    ("mini", "Et si on veut t'aider, qu'est-ce qu'on peut faire ?"),
    ("piq", "Avec un adulte, laisse un petit passage sous la barrière, et une coupelle d'eau fraîche. Mais jamais de lait : mon ventre ne le supporte pas !"),
    ("piq", "Et en hiver, tu ne me verras pas : je dors bien au chaud dans un tas de feuilles, jusqu'au printemps. C'est l'hibernation !"),
], bg_jardin, {
    "piq": who("piq", x=520, y=1010, sc=0.95),
}, extras=jardin_fx, lab_bg="#a0522d", chips_x=1460, chips_y0=300,
    chip_items=[(2, "Jusqu'à 2 km par nuit", "#a0522d"), (3, "L'ami des jardiniers", "#2b8a3e"),
                (5, "De l'eau, jamais de lait", "#1971c2")])

# ================================================================ 9. récap
q_recap = talk2("RÉCAPITULONS !", [
    ("mini", "On récapitule avec tous nos amis de la nuit ?"),
    ("chou", "Moi, je tourne la tête, parce que mes yeux ne bougent pas !"),
    ("zig", "Moi, je me guide avec l'écho de mes petits cris !"),
    ("chat", "Moi, j'ai un petit miroir au fond des yeux : c'est pour ça qu'ils brillent !"),
    ("zyeux", "Mes yeux sont aussi gros que mon cerveau !"),
    ("kiri", "Mes narines sont au bout de mon bec !"),
    ("piq", "Et moi, je fais ma grande promenade… et je dors tout l'hiver !"),
    ("mini", "Bravo ! Et maintenant… c'est l'heure du quiz !"),
], lambda: bg_crepuscule(1), {
    "chou": who("chou", x=250, y=1040, sc=0.5),
    "zig": who("zig", x=820, y=520, sc=0.5),
    "chat": who("chat", x=560, y=1040, sc=0.5),
    "zyeux": who("zyeux", x=870, y=1045, sc=0.46),
    "kiri": who("kiri", x=1210, y=1045, sc=0.5, flip=True),
    "piq": who("piq", x=1560, y=1045, sc=0.6, flip=True),
}, extras=recap_fx, lab_bg="#e67700", mini_pos=(W - 150, 220))

# ================================================================ quiz
q1 = quiz2(1, "Comment la chauve-souris trouve son chemin ?", ["Avec une lampe", "Avec l'écho", "Elle ne bouge pas"], 1, [
    "Question numéro un ! Comment la chauve-souris trouve-t-elle son chemin dans le noir ? Avec une lampe, avec l'écho de ses cris, ou bien elle ne bouge pas ?",
    "Avec l'écho ! Zigzag pousse de petits cris, et elle écoute ce qui revient.",
])
q2 = quiz2(2, "Où sont les narines du kiwi ?", ["Au bout du bec", "Sur le front", "Sur les pattes"], 0, [
    "Question numéro deux ! Où sont les narines du kiwi ? Au bout du bec, sur le front, ou sur les pattes ?",
    "Au bout du bec ! C'est le seul oiseau comme ça. Snif, snif !",
])
q3 = quiz2(3, "La chouette tourne la tête jusqu'à…", ["Un quart de tour", "3/4 de tour", "Dix tours"], 1, [
    "Dernière question ! La chouette peut tourner la tête jusqu'à… un quart de tour, trois quarts de tour, ou dix tours ?",
    "Trois quarts de tour ! Parce que ses yeux, eux, ne bougent pas.",
])

s_out = outro2([
    "Bravo ! Tu connais maintenant les secrets des animaux de la nuit.",
    "Regarde, le soleil se lève ! Chouquette, Zyeux, Kiri et Piquou vont se coucher… Et toi, quel animal de la nuit aimerais-tu rencontrer ?",
    "À très vite sur MiniWonder, pour une nouvelle grande question. Bonne nuit… ou plutôt, bonjour !",
], lambda: bg_crepuscule(2), parade=[(lambda b: chouette(b), 0.5), (lambda b: tarsier(b), 0.45),
                                     (lambda b: kiwi(b), 0.42), (lambda b: herisson(b), 0.55)])

SCENES = [s_intro, q_why, q_eyes, q_silent, q_bat, q_cat, q_tarsier, q_kiwi, q_hedgehog, q_recap, q1, q2, q3, s_out]

STYLE = 1  # len(published.videos) % 4 = 17 % 4
NAME = "MiniWonder_18_Les_animaux_de_la_nuit"
OUT = "/home/claude/mw/out/animaux-nuit"


def render_part(part, nparts):
    """Rendu parallèle : chaque processus rend une partie des scènes."""
    import subprocess
    acc = 0.0
    for i, s in enumerate(SCENES):
        s.idx, s.t0 = i, acc
        s.build()
        acc += s.dur
    os.makedirs(OUT, exist_ok=True)
    for i, s in enumerate(SCENES):
        if i % nparts != part:
            continue
        fn = os.path.join(OUT, f"scene{i:02d}.mp4")
        if os.path.exists(fn):
            continue
        tmp = fn[:-4] + ".tmp.mp4"
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                 "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "19",
                                 "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp],
                                stdin=subprocess.PIPE)
        for fi in range(s.nframes):
            proc.stdin.write(s.draw(s, fi / FPS).img.convert("RGB").tobytes())
        proc.stdin.close()
        if proc.wait() == 0:
            os.replace(tmp, fn)
        print(" part", part, "scene", i, "done", flush=True)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "part":
        render_part(int(sys.argv[2]), int(sys.argv[3]))
    else:
        only = set(map(int, sys.argv[1:])) if len(sys.argv) > 1 else None
        render_video(NAME, SCENES, OUT, music_fn=music_for(SCENES, STYLE), sfx_fn=music2.sfx,
                     music_gain=0.5, duck_depth=0.6, only=only)
