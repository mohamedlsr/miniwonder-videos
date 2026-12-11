"""Épisode 25 (experience) : L'eau : glace, liquide et vapeur.
Givrette le glaçon (nouveau) et Plic la goutte d'eau présentent les trois états de l'eau ; Polo l'ours polaire,
Bricole la souris scientifique, Kiko le macaque et Cumulo le nuage reviennent. Trois expériences sans danger :
le glaçon qui déborde (congélateur), le dessin d'eau qui s'envole (évaporation), le verre qui transpire
(condensation). Puis le cycle de l'eau, récap et quiz."""
import math, random, os, sys
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier
from ep11_banquise import ours, bg_arctic
from ep12_volcans import macaque, bg_onsen, smoke
from ep06_aimants import souris
from ep02_eau import cumulo

OL = "#3a2e2a"
ICE, ICE_D, ICE_L = "#bdefff", "#8fd8f2", "#ecfbff"


# ================================================================ nouveau personnage
@lru_cache(None)
def givrette(blink=False, mouth_state="smile"):
    """Givrette le glaçon : un cube de glace bleu clair et brillant, petits bras, petits pieds, givre sur le dessus."""
    p = Pen(400, 440)
    # pieds
    for x in (140, 230):
        p.ell(x, 405, 34, 20, "#74c0fc", OL, 4)
    # bras
    p.stroke([(52, 250), (20, 290), (30, 330)], ICE_D, 22, 18, OL, 4)
    p.stroke([(318, 230), (365, 200), (378, 160)], ICE_D, 22, 18, OL, 4)
    # cube : face de côté, dessus, face avant
    p.poly([(300, 120), (360, 70), (360, 330), (300, 390)], ICE_D, OL, 5)
    p.poly([(40, 120), (100, 70), (360, 70), (300, 120)], ICE_L, OL, 5)
    p.rect(40, 120, 300, 390, 26, ICE, OL, 5)
    # reflets
    p.line([(70, 160), (70, 300)], (255, 255, 255, 220), 12)
    p.line([(95, 150), (140, 150)], (255, 255, 255, 200), 9)
    p.line([(330, 110), (330, 260)], (255, 255, 255, 140), 7)
    # givre sur le dessus (petits flocons)
    for x, y in ((140, 92), (230, 84), (300, 90)):
        for k in range(3):
            a = math.pi * k / 3
            p.line([(x - 12 * math.cos(a), y - 6 * math.sin(a)), (x + 12 * math.cos(a), y + 6 * math.sin(a))],
                   "#ffffff", 4)
    # visage
    for s in (-1, 1):
        p.ell(170 + s * 48, 225, 30, 34, "#ffffff")
        eye(p, 170 + s * 48, 228, 22, closed=blink)
        cheek(p, 170 + s * 88, 280, 15)
    art.mouth(p, 170, 290, 20, mouth_state)
    return p.done()


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


GIV = F_(givrette)
PLIC = lambda b=False, m="smile": art.drop(200, m, "closed" if b else "open")
POLO = F_(ours)
BRICOLE = F_(souris)
KIKO_BAIN = lambda b=False, m="smile": macaque(b, m, True)
KIKO = lambda b=False, m="smile": macaque(b, m, False)
CUMULO = lambda b=False, m="smile": cumulo(b, m, False, 380)

CAST = {
    "givrette": dict(fn=GIV, voice=(0.94, 1.3), name="Givrette le glaçon", tag="#15aabf"),
    "plic": dict(fn=PLIC, voice=(0.97, 1.22), name="Plic la goutte d'eau", tag="#1c7ed6"),
    "polo": dict(fn=POLO, voice="grave", name="Polo l'ours polaire", tag="#495057"),
    "bricole": dict(fn=BRICOLE, voice="aigu", name="Bricole la souris", tag="#7048e8"),
    "kiko": dict(fn=KIKO_BAIN, voice=(0.97, 1.2), name="Kiko le macaque", tag="#c2255c"),
    "cumulo": dict(fn=CUMULO, voice=(1.1, 0.96), name="Cumulo le nuage", tag="#4dabf7"),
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


# ================================================================ objets
@lru_cache(None)
def gobelet(level=0.0, ice=False, mark=False, size=300):
    """Gobelet en plastique. level : hauteur de l'eau (0 à 1). ice : eau gelée avec une bosse au-dessus du bord."""
    p = Pen(300, 420)
    top, bot = 80, 400

    def lx(y):
        return 30 + 30 * (y - top) / (bot - top)

    def rx(y):
        return 270 - 30 * (y - top) / (bot - top)

    if ice:
        p.poly([(lx(top), top), (rx(top), top), (rx(bot - 6), bot - 6), (lx(bot - 6), bot - 6)], ICE)
        for (a, b) in (((90, 150), (130, 230)), ((200, 120), (180, 260)), ((120, 300), (170, 360))):
            p.line([a, b], (255, 255, 255, 200), 5)
    elif level > 0.02:
        y0 = bot - (bot - top) * level
        p.poly([(lx(y0), y0), (rx(y0), y0), (rx(bot - 6), bot - 6), (lx(bot - 6), bot - 6)], (116, 192, 252, 210))
        p.ell(150, y0, (rx(y0) - lx(y0)) / 2, 8, (255, 255, 255, 160))
    p.poly([(30, top), (270, top), (240, bot), (60, bot)], (235, 248, 255, 90), "#8fb8d8", 5)
    p.line([(50, top + 30), (72, bot - 30)], (255, 255, 255, 190), 8)
    if ice:
        p.ell(150, top, 122, 62, ICE, "#4dabf7", 5)
        p.ell(115, top - 28, 44, 14, (255, 255, 255, 220))
    if mark:
        p.line([(lx(top) + 6, top + 4), (lx(top) + 56, top + 4)], "#e03131", 7)
    return p.done().resize((size, int(size * 420 / 300)), Image.LANCZOS)


@lru_cache(None)
def feutre(size=200):
    p = Pen(80, 300, 2)
    p.rect(20, 60, 60, 280, 12, "#e03131", OL, 4)
    p.rect(22, 10, 58, 70, 10, "#ffffff", OL, 4)
    p.poly([(30, 280), (50, 280), (40, 300)], "#c92a2a", OL, 2)
    return p.done().resize((int(size * 80 / 300), size), Image.LANCZOS)


@lru_cache(None)
def verre(level=0.7, ice=0, drops=0.0, size=320):
    """Verre droit. ice : nombre de glaçons qui flottent ; drops : buée en gouttes sur le dehors (0 à 1)."""
    p = Pen(240, 320)
    top, bot = 20, 300
    y0 = bot - (bot - top) * level
    p.poly([(28, y0), (212, y0), (200, bot - 6), (40, bot - 6)], (116, 192, 252, 200))
    for i in range(ice):
        x = 70 + i * 55
        p.rect(x - 26, y0 - 22, x + 26, y0 + 30, 9, (236, 251, 255, 235), "#74c0fc", 3)
        p.line([(x - 14, y0 - 12), (x - 14, y0 + 8)], (255, 255, 255, 255), 4)
    p.ell(120, y0, 92, 7, (255, 255, 255, 140))
    p.poly([(20, top), (220, top), (205, bot), (35, bot)], (235, 248, 255, 80), "#8fb8d8", 5)
    p.line([(42, top + 30), (50, bot - 30)], (255, 255, 255, 190), 8)
    n = int(drops * 28)
    rnd = random.Random(5)
    for i in range(28):
        x, y, r = rnd.uniform(40, 200), rnd.uniform(top + 50, bot - 20), rnd.uniform(5, 9)
        if i < n:
            p.ell(x, y, r * 0.8, r, (165, 216, 255, 255), "#4dabf7", 2)
            p.circ(x - 2, y - 3, 2, "#ffffff")
    return p.done().resize((int(size * 240 / 320), size), Image.LANCZOS)


@lru_cache(None)
def glacons(size=180):
    p = Pen(220, 120, 2)
    for x, y in ((50, 80), (120, 70), (180, 85), (90, 40)):
        p.rect(x - 32, y - 30, x + 32, y + 30, 10, ICE_L, "#74c0fc", 3)
        p.line([(x - 18, y - 18), (x - 18, y + 4)], (255, 255, 255, 255), 4)
    return p.done().resize((size, int(size * 120 / 220)), Image.LANCZOS)


@lru_cache(None)
def torchon(size=240):
    p = Pen(260, 160, 2)
    p.rect(10, 20, 250, 150, 14, "#ffc9c9", OL, 4)
    for x in range(40, 250, 50):
        p.line([(x, 22), (x, 148)], "#fa5252", 6)
    p.line([(12, 85), (248, 85)], "#fa5252", 6)
    return p.done().resize((size, int(size * 160 / 260)), Image.LANCZOS)


@lru_cache(None)
def horloge(tick=0, size=200):
    p = Pen(220, 220, 2)
    p.circ(110, 110, 96, "#ffffff", "#4dabf7", 10)
    for k in range(12):
        a = 2 * math.pi * k / 12
        p.circ(110 + 76 * math.cos(a), 110 + 76 * math.sin(a), 5, OL)
    a = 2 * math.pi * tick / 12 - math.pi / 2
    p.line([(110, 110), (110 + 66 * math.cos(a), 110 + 66 * math.sin(a))], "#e64980", 8)
    p.line([(110, 110), (110, 70)], OL, 9)
    p.circ(110, 110, 10, OL)
    return p.done().resize((size, size), Image.LANCZOS)


@lru_cache(None)
def pinceau(size=240):
    p = Pen(80, 300, 2)
    p.rect(30, 10, 50, 190, 8, "#f08c00", OL, 3)
    p.rect(26, 180, 54, 215, 4, "#adb5bd", OL, 3)
    p.poly([(26, 215), (54, 215), (48, 280), (40, 295), (32, 280)], "#5c4033", OL, 3)
    return p.done().resize((int(size * 80 / 300), size), Image.LANCZOS)


def _sun_strokes(cx=300, cy=150):
    """Les traits d'un soleil dessiné au sol (vu en perspective), dans l'ordre du pinceau."""
    out = []
    out.append([(cx + 120 * math.cos(2 * math.pi * i / 40), cy + 55 * math.sin(2 * math.pi * i / 40))
                for i in range(41)])
    for k in range(8):
        a = 2 * math.pi * k / 8
        out.append([(cx + 150 * math.cos(a), cy + 70 * math.sin(a)), (cx + 230 * math.cos(a), cy + 108 * math.sin(a))])
    return out


SUN_STROKES = _sun_strokes()
SUN_PTS = sum(len(s) for s in SUN_STROKES)


@lru_cache(None)
def wet_drawing(npts=SUN_PTS, alpha=1.0, shrink=1.0):
    """Le dessin à l'eau : sombre et mouillé ; alpha et shrink pour le faire disparaître."""
    p = Pen(600, 300, 2)
    a = int(150 * alpha)
    w = max(2, int(22 * shrink))
    left = npts
    for st in SUN_STROKES:
        if left <= 1:
            break
        pts = st[:left]
        if shrink < 1:
            pts = [(300 + (x - 300) * (0.7 + 0.3 * shrink), 150 + (y - 150) * (0.7 + 0.3 * shrink)) for x, y in pts]
        p.line(pts, (60, 70, 80, a), w)
        left -= len(st)
    return p.done()


def sun_point(n):
    for st in SUN_STROKES:
        if n < len(st):
            return st[max(0, n)]
        n -= len(st)
    return SUN_STROKES[-1][-1]


@lru_cache(None)
def iceberg_card():
    """Un iceberg en coupe : un petit bout dépasse, presque tout est sous l'eau."""
    p = Pen(560, 420)
    p.rect(10, 10, 550, 410, 30, "#d0ebff", OL, 6)
    p.rect(14, 120, 546, 406, 26, "#339af0")
    p.rect(14, 120, 546, 150, 0, "#339af0")
    p.poly([(230, 120), (260, 50), (300, 70), (330, 120)], "#ffffff", OL, 4)
    p.poly([(230, 120), (330, 120), (420, 190), (440, 300), (370, 380), (230, 390), (130, 330), (120, 220), (170, 150)],
           (236, 251, 255, 235), OL, 4)
    p.line([(14, 120), (546, 120)], "#1864ab", 6)
    p.text((280, 255), "9/10 sous l'eau", "Fredoka-Bold.ttf", 46, "#1864ab")
    return p.done()


@lru_cache(None)
def dot(col="#339af0", r=20):
    p = Pen(r * 2 + 8, r * 2 + 8, 3)
    p.circ(r + 4, r + 4, r, col, "#1864ab", 3)
    p.circ(r - 2, r - 3, r * 0.3, (255, 255, 255, 220))
    return p.done()


@lru_cache(None)
def panel(col):
    p = Pen(460, 380, 2)
    p.rect(8, 8, 452, 372, 36, col, OL, 6)
    return p.done()


@lru_cache(None)
def fleche(w=110, col="#e64980"):
    p = Pen(w, 80, 2)
    p.stroke([(8, 40), (w - 40, 40)], col, 18, 18, OL, 3)
    p.poly([(w - 50, 12), (w - 6, 40), (w - 50, 68)], col, OL, 3)
    return p.done()


@lru_cache(None)
def loupe(size=420):
    p = Pen(440, 440, 2)
    p.stroke([(300, 300), (420, 420)], "#a0703c", 40, 34, OL, 5)
    p.circ(190, 190, 170, (255, 255, 255, 40), OL, 6)
    p.circ(190, 190, 160, None, "#adb5bd", 14)
    p.ell(130, 120, 40, 22, (255, 255, 255, 150))
    return p.done().resize((size, size), Image.LANCZOS)


# ================================================================ décors
@lru_cache(None)
def bg_cuisine(v=0):
    """La cuisine de Mini : carrelage, frigo avec congélateur, fenêtre, plan de travail en bois. v=1 : tons bleus."""
    wall, tile_a, tile_b = (("#fff3bf", "#ffffff", "#ffe8cc") if v == 0 else ("#e3fafc", "#ffffff", "#c5f6fa"))
    img = to_img(vgrad(wall, "#fffdf5" if v == 0 else "#f8f9fa"))
    p = Pen(W, H, 2)
    # carrelage derrière le plan de travail
    for i, x in enumerate(range(0, W, 80)):
        for j, y in enumerate(range(540, 780, 80)):
            p.rect(x + 3, y + 3, x + 77, y + 77, 6, tile_a if (i + j) % 2 else tile_b)
    # fenêtre
    p.rect(660, 150, 1100, 470, 20, "#ffffff", OL, 6)
    p.rect(690, 180, 1070, 440, 10, "#a5d8ff" if v == 0 else "#d0ebff")
    p.circ(990, 260, 46, "#ffe066")
    p.ell(800, 300, 70, 26, "#ffffff")
    p.ell(850, 285, 50, 26, "#ffffff")
    p.line([(880, 180), (880, 440)], "#ffffff", 10)
    p.line([(690, 310), (1070, 310)], "#ffffff", 10)
    for x0, x1 in ((630, 700), (1060, 1130)):
        p.rect(x0, 130, x1, 500, 20, "#ff8787" if v == 0 else "#748ffc", OL, 4)
    # étagère avec bocaux
    p.rect(1250, 330, 1880, 352, 6, "#a0703c", OL, 3)
    for x, h_, col in ((1300, 110, "#ffa8a8"), (1420, 150, "#ffe066"), (1540, 90, "#b2f2bb"), (1800, 130, "#d0bfff")):
        p.rect(x - 40, 330 - h_, x + 40, 330, 14, col, OL, 3)
        p.rect(x - 44, 330 - h_ - 18, x + 44, 330 - h_, 6, "#868e96", OL, 3)
    p.ell(1670, 300, 50, 30, "#69db7c", OL, 3)
    p.rect(1640, 300, 1700, 330, 6, "#e8590c", OL, 3)
    # frigo + congélateur
    p.rect(70, 170, 430, 800, 34, "#f8f9fa", OL, 6)
    p.line([(76, 390), (424, 390)], OL, 5)
    p.rect(380, 230, 398, 340, 8, "#adb5bd", OL, 3)
    p.rect(380, 430, 398, 600, 8, "#adb5bd", OL, 3)
    for k in range(3):   # flocon sur la porte du congélateur
        a = math.pi * k / 3
        p.line([(230 - 34 * math.cos(a), 280 - 34 * math.sin(a)), (230 + 34 * math.cos(a), 280 + 34 * math.sin(a))],
               "#74c0fc", 8)
    for x, y, col in ((150, 480, "#ff6b6b"), (260, 540, "#fcc419"), (180, 640, "#51cf66")):
        p.circ(x, y, 20, col, OL, 3)
    # plan de travail
    p.rect(-20, 780, W + 20, 815, 10, "#e9a55e" if v == 0 else "#d9a066", OL, 4)
    p.rect(0, 815, W, H, 0, "#c98a3f" if v == 0 else "#b97a35")
    for y in (880, 970, 1050):
        p.line([(0, y), (W, y)], "#a86e30", 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_cour(v=0):
    """La cour au soleil : muret fleuri et dalles de pierre claires. v=1 : un fil à linge avec des habits."""
    img = to_img(vgrad("#74c0fc", "#e7f5ff"))
    p = Pen(W, H, 2)
    hills(p, 520, 30, "#b2f2bb", 61, 0.8)
    p.rect(-10, 560, W + 10, 700, 8, "#e8b4a0", OL, 4)
    for r, y in enumerate(range(560, 700, 35)):
        for x in range(-60 + (r % 2) * 60, W, 120):
            p.rect(x + 4, y + 4, x + 116, y + 31, 4, "#f4c7b5")
    rnd = random.Random(8)
    for _ in range(26):
        x = rnd.uniform(20, W - 20)
        p.circ(x, 548 + rnd.uniform(-10, 10), rnd.uniform(26, 40), "#51cf66", OL, 3)
    for _ in range(30):
        x = rnd.uniform(20, W - 20)
        col = rnd.choice(("#ff6b81", "#ffd43b", "#ffffff", "#b197fc"))
        p.circ(x, 530 + rnd.uniform(-20, 20), 10, col, OL, 2)
    p.rect(0, 700, W, H, 0, "#dee2e6")
    for y in (760, 840, 940, 1060):
        p.line([(0, y), (W, y)], "#adb5bd", 4)
    for x in range(-600, W + 600, 260):
        p.line([(W / 2 + (x - W / 2) * 0.55, 700), (x, H)], "#adb5bd", 4)
    if v == 1:
        for x in (140, 860):
            p.rect(x - 10, 260, x + 10, 700, 5, "#8d5a32", OL, 3)
        rope = [(140 + i * 18, 280 + 50 * math.sin(math.pi * i / 40)) for i in range(41)]
        p.line(rope, "#495057", 4)
        for x, col, kind in ((290, "#ff8787", "tee"), (480, "#74c0fc", "sock"), (640, "#ffd43b", "tee")):
            y = 280 + 50 * math.sin(math.pi * (x - 140) / 720) + 4
            if kind == "tee":
                p.poly([(x - 60, y), (x + 60, y), (x + 90, y + 40), (x + 60, y + 55), (x + 50, y + 150), (x - 50, y + 150),
                        (x - 60, y + 55), (x - 90, y + 40)], col, OL, 4)
            else:
                p.poly([(x - 20, y), (x + 20, y), (x + 20, y + 90), (x + 50, y + 110), (x + 40, y + 135), (x - 20, y + 120)],
                       col, OL, 4)
            p.rect(x - 6, y - 14, x + 6, y + 10, 3, "#f08c00", OL, 2)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_rosee():
    """Une prairie au lever du soleil, avec la rosée sur les brins d'herbe."""
    img = to_img(vgrad("#ffc9c9", "#fff4e6"))
    p = Pen(W, H, 2)
    p.circ(260, 640, 150, (255, 236, 140, 120))
    p.circ(260, 640, 105, "#ffd43b")
    hills(p, 640, 50, "#b2f2bb", 71, 0.7)
    hills(p, 760, 40, "#8ce99a", 72, 1.0)
    p.rect(0, 880, W, H, 0, "#69db7c")
    rnd = random.Random(12)
    for _ in range(140):
        x, y = rnd.uniform(0, W), rnd.uniform(860, H + 30)
        h = rnd.uniform(50, 110)
        lean = rnd.uniform(-25, 25)
        p.stroke([(x, y), (x + lean * 0.5, y - h * 0.5), (x + lean, y - h)], "#2f9e44", 9, 3)
        if rnd.random() < 0.45:
            p.circ(x + lean, y - h, 7, (231, 245, 255, 255), "#74c0fc", 2)
            p.circ(x + lean - 2, y - h - 2, 2, "#ffffff")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_zoom():
    """Le monde de la loupe magique : fond violet doux avec des bulles."""
    img = to_img(vgrad("#d0bfff", "#e7f5ff"))
    p = Pen(W, H, 2)
    rnd = random.Random(21)
    for _ in range(40):
        r = rnd.uniform(10, 60)
        p.circ(rnd.uniform(0, W), rnd.uniform(0, H), r, (255, 255, 255, 70), (255, 255, 255, 120), 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_cycle():
    """Le cycle de l'eau : la mer à gauche, une montagne enneigée à droite, une rivière entre les deux."""
    img = to_img(vgrad("#74c0fc", "#e7f5ff"))
    p = Pen(W, H, 2)
    p.poly([(980, 900), (1500, 380), (2050, 900)], "#94a3b8", OL, 5)
    p.poly([(1500, 380), (1420, 460), (1470, 445), (1510, 480), (1560, 445), (1585, 465)], "#ffffff", OL, 3)
    p.rect(900, 820, W, H, 0, "#8ce99a")
    hills(p, 830, 25, "#8ce99a", 81, 1.0)
    river = [(1480, 640), (1400, 760), (1300, 840), (1150, 900), (980, 940), (820, 960)]
    p.stroke(bezier(*river[:4], 30), "#4dabf7", 26, 46, "#1c7ed6", 4)
    p.stroke(bezier(river[3], (1080, 930), (950, 955), (780, 965), 20), "#4dabf7", 46, 60, "#1c7ed6", 4)
    p.rect(-10, 860, 900, H + 10, 0, "#339af0", OL, 0)
    for x in range(20, 880, 90):
        p.arc(x, 900, 30, 12, 200, 340, "#d0ebff", 5)
        p.arc(x + 45, 980, 30, 12, 200, 340, "#d0ebff", 5)
    for x in (1100, 1700, 1820):
        p.rect(x - 12, 760, x + 12, 840, 4, "#8d5a32", OL, 3)
        p.circ(x, 730, 55, "#2f9e44", OL, 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ scènes
def intro_fx(F, S, t):
    drift_clouds(F, t, 0)
    k = prog(t, 1.6, 0.7)
    if k > 0:
        kk = back_out(k, 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, 0.2)
        F.put(GIV(blinking(t, 3), "smile"), 1500, H - 30 - hop + (1 - kk) * 400, 0.5, rot=rot, anchor="b", sx=sx, sy=sy)
        sx, sy, rot, hop = dance_params(S, t, 0.6, 0.6)
        F.put(PLIC(blinking(t, 5), "smile"), 1760, H - 30 - hop + (1 - kk) * 400, 0.75, rot=rot, anchor="b", sx=sx, sy=sy)


s_intro = intro2("L'eau : glace, liquide et vapeur", [
    "Un glaçon, une flaque, un nuage… Et si je te disais que c'est la même chose, déguisée de trois façons ?",
    "Coucou, c'est Mini ! Aujourd'hui, on découvre les trois costumes de l'eau, avec trois expériences à faire à la maison !",
    "Et à la fin, tu sauras faire apparaître de l'eau… sortie de nulle part ! Oh, regarde, deux amis arrivent !",
], lambda: bg_cuisine(0), title_cue=1, extras=intro_fx, title_ol="#1971c2")


# ---- 1. Givrette et Plic
def d1_fx(F, S, t):
    if t > S.cue(5) - 0.2:
        k = prog(t, S.cue(5) - 0.2, 1.0)
        F.put(PLIC(blinking(t, 2), "smile"), 1170, 1000 + (1 - back_out(k, 2)) * 300, 0.45, anchor="b")


d1 = talk2("Bonjour Givrette !", [
    ("givrette", "Brrr ! Bonjour ! Je suis Givrette, le glaçon. Je suis tout dur, tout froid… et je brille !"),
    ("plic", "Et moi, c'est Plic, la goutte d'eau ! Moi, je coule, je glisse, je fais plic, ploc !"),
    ("mini", "Bonjour Plic, bonjour Givrette ! Vous êtes tellement différents !"),
    ("givrette", "Hé hé, pas tant que ça ! Moi aussi, je suis de l'eau. De l'eau gelée !"),
    ("plic", "L'eau peut prendre trois formes : solide, comme la glace… liquide, comme moi… et gazeuse : c'est la vapeur d'eau."),
    ("givrette", "Et on peut passer d'une forme à l'autre ! Si on me sort du congélateur, je fonds… et je deviens des gouttes, comme Plic !"),
    ("mini", "Trois costumes pour une seule eau ! Mais comment est-ce possible ? Regardons de tout près !"),
], lambda: bg_cuisine(0), {"givrette": who("givrette", x=520, y=1030, sc=0.95),
                           "plic": who("plic", x=900, y=1020, sc=1.15)},
    extras=d1_fx, lab_bg="#15aabf", chips_x=1460, chips_y0=430,
    chip_items=[(3, "La glace = de l'eau gelée", "#15aabf"), (4, "Solide, liquide, gaz", "#1c7ed6"),
                (5, "On passe de l'un à l'autre", "#e8590c")])


# ---- 2. Le secret des petites billes
PANELS = [(380, "#e3fafc", "GLACE", "#15aabf"), (960, "#d0ebff", "EAU LIQUIDE", "#1c7ed6"),
          (1540, "#f3f0ff", "VAPEUR", "#7048e8")]
PY = 560


def billes_fx(F, S, t):
    # avant : la loupe magique sur une goutte
    if t < S.cue(1) - 0.3:
        k = back_out(prog(t, 0.6, 0.6), 2.0)
        F.put(PLIC(blinking(t, 1), "smile"), 900, 600, sc=max(0.05, 1.3 * k))
        F.put(loupe(460), 960 + 30 * math.sin(t * 1.5), 560 + 20 * math.sin(t * 1.1), sc=max(0.05, k))
        return
    for i, (x, col, name, lc) in enumerate(PANELS):
        c0 = S.cue(i + 1) - 0.2
        if t < c0:
            continue
        k = back_out(prog(t, c0, 0.5), 2.0)
        F.put(panel(col), x, PY, sc=max(0.05, k))
        if k < 0.9:
            continue
        tt = t - c0
        if i == 0:      # glace : bien rangées, elles tremblent
            for r in range(5):
                for c in range(6):
                    j = r * 6 + c
                    F.put(dot("#99e9f2", 22), x - 170 + c * 68 + 3 * math.sin(tt * 25 + j),
                          PY - 135 + r * 66 + 3 * math.cos(tt * 23 + j * 1.7))
        elif i == 1:    # liquide : elles glissent
            rnd = random.Random(4)
            for j in range(24):
                bx, by = rnd.uniform(-170, 170), rnd.uniform(-60, 140)
                a = tt * 1.4 + j
                F.put(dot("#4dabf7", 22), x + bx + 18 * math.sin(a), PY + by + 10 * math.cos(a * 1.3))
        else:           # vapeur : elles volent partout
            rnd = random.Random(9)
            for j in range(8):
                vx, vy = rnd.uniform(140, 260) * rnd.choice((-1, 1)), rnd.uniform(120, 220) * rnd.choice((-1, 1))
                x0, y0 = rnd.uniform(0, 340), rnd.uniform(0, 280)
                px = abs((x0 + vx * tt) % 680 - 340)
                py = abs((y0 + vy * tt) % 560 - 280)
                F.put(dot("#b197fc", 22), x - 170 + px, PY - 140 + py)
        F.put(label(name, 50, lc), x, PY + 235, sc=max(0.05, k))
    if t > S.cue(4) - 0.2:
        for j, (x, txt, col) in enumerate(((670, "0 °C", "#15aabf"), (1250, "100 °C", "#e8590c"))):
            pop(F, fleche(120, col), x, PY - 20, t, S.cue(4) - 0.2 + j * 1.6)
            if t > S.cue(4) - 0.2 + j * 1.6:
                pop_label(F, S, t, txt, x, PY + 70, S.cue(4) - 0.2 + j * 1.6, 44, col)


e_billes = topic2("LE SECRET DES PETITES BILLES", [
    "Imagine une loupe magique, qui grossit l'eau des millions de fois. Tu verrais… des milliards de toutes petites billes !",
    "Dans la glace, les billes sont bien serrées, bien rangées. Elles tremblent un peu, mais elles restent à leur place. La glace est dure !",
    "Dans l'eau liquide, les billes glissent les unes sur les autres, comme des enfants sur un toboggan. L'eau coule !",
    "Et dans la vapeur, les billes sont toutes séparées : elles volent dans tous les sens, très vite !",
    "Quand il fait zéro degré, ou moins, l'eau gèle. Et quand on la chauffe très fort, à cent degrés, elle bout, et se change en vapeur.",
    "Ces petites billes, les scientifiques les appellent des molécules d'eau.",
], bg_zoom, lambda w, S, t, s: None, extras=billes_fx, lab_bg="#7048e8", mini_pos=(W - 150, 200),
    fact=(5, "Une seule goutte d'eau contient plus de mille milliards de milliards de molécules d'eau !"), fact_cx=960)


# ---- 3. Expérience 1 : le glaçon qui déborde
FRIDGE = (250, 290)


def exp1_actor(world, S, t, shift):
    c1, c2, c3, c4 = (S.cue(i) for i in (1, 2, 3, 4))
    cx, cy = 820, 1000
    if t < c3 - 0.2:
        lvl = 0.0
        if t > c2 - 0.2:
            lvl = round(min(1.0, prog(t, c2 - 0.2, 2.0)) * 20) / 20
        pop(world, gobelet(lvl, False, t > c2 + 2.5, 300), cx, cy, t, c1 - 0.2, anchor="b")
        pop(world, feutre(200), 1080, 920, t, c1 + 0.4, rot=-20)
    elif t < c4 - 0.3:
        k = ease_in_out(prog(t, c3 - 0.2, 1.4))
        if k < 1:
            x = cx + (FRIDGE[0] - cx) * k
            y = cy - 210 + (FRIDGE[1] - cy + 210) * k - math.sin(math.pi * k) * 200
            world.put(gobelet(1.0, False, True, 300), x, y, sc=1 - 0.7 * k)
        else:
            for i in range(3):    # « zzz » au-dessus du congélateur
                ph = (t * 0.6 + i / 3) % 1
                world.put(word_sprite("z", 60 + i * 14, "#ffffff", "#364fc7"), 470 + i * 50 + ph * 40,
                          250 - ph * 120, alpha=math.sin(ph * math.pi))
            pop_label(world, S, t, "Une nuit plus tard…", 820, 420, c3 + 2.0, 60, "#364fc7")
    else:
        k = ease_in_out(prog(t, c4 - 0.3, 1.0))
        x = FRIDGE[0] + (cx - FRIDGE[0]) * k
        y = FRIDGE[1] + (cy - 210 - FRIDGE[1]) * k - math.sin(math.pi * k) * 200
        if k < 1:
            world.put(gobelet(1.0, True, True, 300), x, y, sc=0.3 + 0.7 * k)
        else:
            world.put(gobelet(1.0, True, True, 300), cx, cy, anchor="b")
            sparkle_burst(world, cx, cy - 400, t, c4 + 0.7, 12, 240, seed=3)
            world.put(fleche(130, "#e64980"), cx - 270, cy - 400 + 6 * math.sin(t * 6))


e1 = topic2("EXPÉRIENCE 1 : LE GLAÇON QUI DÉBORDE", [
    "Première expérience : le glaçon qui déborde !",
    "Il te faut un gobelet en plastique, de l'eau, et un feutre.",
    "Avec un adulte, remplis le gobelet d'eau jusqu'en haut, à ras bord. Puis fais un petit trait au feutre, juste au niveau de l'eau.",
    "Ensuite, pose doucement le gobelet dans le congélateur… et attends toute une nuit. Bonne nuit, le gobelet !",
    "Le lendemain matin, ouvre le congélateur… Regarde ! La glace dépasse du gobelet ! Elle a fait une petite bosse !",
    "Attention : on utilise toujours un gobelet en plastique. Jamais une bouteille en verre, qui pourrait casser !",
    "Pourtant, on n'a pas ajouté d'eau. Alors pourquoi la glace prend-elle plus de place ? Demandons à un spécialiste de la glace !",
], lambda: bg_cuisine(0), exp1_actor, lab_bg="#1971c2", chips_x=1530, chips_y0=470, mini_pos=(W - 150, H - 130),
    chip_items=[(1, "Gobelet + eau + feutre", "#1c7ed6"), (3, "Une nuit au congélateur", "#364fc7"),
                (4, "La glace déborde !", "#e64980")])


# ---- 4. Polo : la glace flotte
def polo_fx(F, S, t):
    if t > S.cue(6) - 0.2:
        k = back_out(prog(t, S.cue(6) - 0.2, 0.6), 2.0)
        F.put(iceberg_card(), 1300, 790 + (1 - k) * 500, sc=0.95, rot=math.sin(t * 1.3) * 1.5)
    if S.cue(3) - 0.2 < t < S.cue(6) - 0.3:
        pop(F, verre(0.75, 2, 0.0, 300), 1080, 1010, t, S.cue(3) - 0.2, anchor="b")


d2 = talk2("POLO ET LA GLACE QUI FLOTTE", [
    ("polo", "Brrr, bonjour ! C'est Polo, l'ours polaire. On m'a dit qu'un glaçon avait débordé ?"),
    ("mini", "Oui, Polo ! La glace a pris plus de place que l'eau. Pourquoi ?"),
    ("polo", "Quand l'eau gèle, ses petites billes se rangent… et s'écartent un peu. Alors la glace prend environ un dixième de place en plus !"),
    ("polo", "Et comme elle est plus légère que la même quantité d'eau, la glace flotte ! Mets un glaçon dans ton verre : il reste en haut."),
    ("polo", "C'est pour ça que la banquise, où je me promène, flotte sur la mer. La banquise, c'est de l'eau de mer gelée !"),
    ("mini", "Et les icebergs ? Ils flottent aussi ?"),
    ("polo", "Oui ! Un iceberg, c'est un gros morceau de glacier, fait d'eau douce. Mais presque tout l'iceberg est caché sous l'eau !"),
    ("polo", "Ce qui dépasse, c'est seulement un petit bout. Neuf dixièmes de l'iceberg sont sous la mer !"),
], lambda: bg_arctic(0), {"polo": who("polo", x=470, y=1010, sc=0.9)}, extras=polo_fx, lab_bg="#495057",
    chips_x=1440, chips_y0=250,
    chip_items=[(2, "La glace prend plus de place", "#15aabf"), (3, "La glace flotte", "#1c7ed6"),
                (4, "Banquise = mer gelée", "#495057")])


# ---- 5. Expérience 2 : le dessin qui s'envole
DRAW_X, DRAW_Y = 760, 880


def exp2_actor(world, S, t, shift):
    c1, c3, c4 = S.cue(1), S.cue(3), S.cue(4)
    sun2(world, S, t, 1690, 200, 190)
    pop(world, verre(0.6, 0, 0.0, 220), 1180, 1000, t, c1 - 0.2, anchor="b")
    n = 0
    if t > c3 - 0.1:
        n = int(SUN_PTS * min(1.0, prog(t, c3 + 1.0, 3.6)))
    alpha, shrink = 1.0, 1.0
    if t > c4 + 0.8:
        k = prog(t, c4 + 0.8, max(2.0, S.cue(5) - c4 - 1.4))
        alpha, shrink = round((1 - k) * 12) / 12, round((1 - 0.6 * k) * 12) / 12
    if n > 1 and alpha > 0:
        world.put(wet_drawing(n, alpha, shrink), DRAW_X, DRAW_Y, sc=1.3)
    # le pinceau
    if t > c1 - 0.2:
        if c3 + 1.0 < t < c3 + 4.8 and n < SUN_PTS:
            px, py = sun_point(n)
            world.put(pinceau(240), DRAW_X + 1.3 * (px - 300) + 30, DRAW_Y + 1.3 * (py - 150) - 110, rot=-15)
        else:
            pop(world, pinceau(220), 1330, 900, t, c1 + 0.2, rot=-70)


e2 = topic2("EXPÉRIENCE 2 : LE DESSIN QUI S'ENVOLE", [
    "Deuxième expérience : le dessin magique qui s'envole !",
    "Il te faut un pinceau, un verre d'eau… et un jour de soleil.",
    "Avec un adulte, va dehors, sur les dalles de la cour, ou sur une grande pierre bien chauffée par le soleil.",
    "Trempe ton pinceau dans l'eau… et dessine un grand soleil, rien qu'avec de l'eau !",
    "Maintenant, regarde bien ton dessin, sans le toucher… Il pâlit… il rétrécit… et il disparaît !",
    "Mais où est passée l'eau ? Elle s'est envolée ? Bricole la souris scientifique a mené l'enquête !",
], lambda: bg_cour(0), exp2_actor, lab_bg="#f08c00", chips_x=1560, chips_y0=420, mini_pos=(W - 150, H - 130),
    chip_items=[(1, "Pinceau + eau + soleil", "#f08c00"), (4, "Le dessin disparaît !", "#e64980")])


# ---- 6. Bricole : l'évaporation
def evap_fx(F, S, t):
    if t > S.cue(1) - 0.2:
        rnd = random.Random(3)
        for j in range(14):
            ph = (t * 0.35 + j / 14) % 1
            x = 1000 + rnd.uniform(-260, 260) + 30 * math.sin(t * 2 + j)
            F.put(dot("#b197fc", 14), x, 1000 - ph * 560, alpha=math.sin(ph * math.pi) * 0.9)
    if t > S.cue(5) - 0.2:
        k = prog(t, S.cue(5) - 0.2, 4.0)
        p_ = _flaque(round((1 - 0.8 * k) * 10) / 10)
        F.put(p_, 1000, 1010)


@lru_cache(None)
def _flaque(s=1.0):
    p = Pen(500, 140, 2)
    p.ell(250, 70, 230 * s, 55 * s, (116, 192, 252, 200), "#4dabf7", 3)
    p.ell(200, 60, 60 * s, 12 * s, (255, 255, 255, 150))
    return p.done()


d3 = talk2("OÙ EST PARTIE L'EAU ?", [
    ("bricole", "Enquête terminée ! Bonjour, c'est Bricole, la souris scientifique. Je sais où est partie l'eau !"),
    ("bricole", "Le soleil a chauffé l'eau de ton dessin. Ses petites billes ont bougé de plus en plus vite… et elles se sont envolées dans l'air, une par une !"),
    ("plic", "Elles sont devenues de la vapeur d'eau : un gaz invisible. On appelle ça l'évaporation !"),
    ("mini", "Mais l'eau n'a pas bouilli ! Il ne faisait pas cent degrés !"),
    ("bricole", "Exactement ! L'eau s'évapore tout doucement, même sans bouillir. Avec du soleil et du vent, ça va encore plus vite."),
    ("bricole", "C'est comme ça que les flaques disparaissent après la pluie, et que le linge sèche sur le fil !"),
    ("plic", "Et tout à l'heure : une expérience où l'eau apparaît comme par magie… et ensuite, le grand quiz !"),
], lambda: bg_cour(1), {"bricole": who("bricole", x=370, y=1030, sc=0.75),
                        "plic": who("plic", x=840, y=1030, sc=0.85)},
    extras=evap_fx, lab_bg="#7048e8", chips_x=1460, chips_y0=300,
    chip_items=[(2, "L'évaporation", "#7048e8"), (4, "Même sans bouillir", "#e8590c"),
                (5, "Flaques, linge qui sèche", "#1c7ed6")])


# ---- 7. Kiko : le nuage au-dessus du bain
def kiko_fx(F, S, t):
    for j, (x, y) in enumerate(((330, 880), (560, 860), (980, 870), (1180, 900))):
        smoke(F, t, x, y, 1.0, 3, 0.8, seed=j)
    rnd = random.Random(2)
    for i in range(36):
        x0 = rnd.uniform(0, W)
        y = (rnd.uniform(0, H) + t * rnd.uniform(40, 80)) % H
        F.put(dot("#ffffff", 7), x0 + 20 * math.sin(t + i), y, alpha=0.9)


d4 = talk2("KIKO DANS SON BAIN CHAUD", [
    ("kiko", "Ahhh, quel bon bain chaud ! Coucou, c'est Kiko, le macaque du Japon !"),
    ("mini", "Bonjour Kiko ! Il neige… et toi, tu te baignes dehors ?"),
    ("kiko", "Oui ! L'hiver, avec ma famille, on aime se baigner dans les sources d'eau chaude de la montagne. Ça nous garde au chaud, et ça nous détend !"),
    ("mini", "Et cette fumée blanche, au-dessus de l'eau, c'est de la vapeur ?"),
    ("kiko", "Hé hé, c'est un piège ! La vraie vapeur d'eau est invisible. Elle s'échappe de mon bain chaud… et rencontre l'air glacé."),
    ("kiko", "Le froid la change aussitôt en minuscules gouttelettes d'eau. Et ça, on peut le voir : c'est ce petit nuage blanc !"),
    ("kiko", "Toi aussi, tu peux essayer : en hiver, souffle dehors. Hhhaaa ! Ton souffle fait un petit nuage !"),
], bg_onsen, {"kiko": who("kiko", x=700, y=1000, sc=0.8)}, extras=kiko_fx, lab_bg="#c2255c",
    chips_x=1470, chips_y0=300,
    chip_items=[(2, "Bain chaud en hiver", "#c2255c"), (4, "La vapeur est invisible", "#7048e8"),
                (5, "Nuage blanc = gouttelettes", "#1c7ed6")])


# ---- 8. Expérience 3 : le verre qui transpire
def exp3_actor(world, S, t, shift):
    c1, c2, c3, c4 = (S.cue(i) for i in (1, 2, 3, 4))
    drops = 0.0
    if t > c4 - 0.4:
        drops = round(min(1.0, prog(t, c4 - 0.4, 2.5)) * 10) / 10
    ice = 3 if t > c2 + 0.6 else 0
    lvl = 0.75 if t > c2 + 1.4 else (0.3 if ice else 0.0)
    pop(world, verre(lvl, ice, drops, 380), 860, 1000, t, c1 - 0.2, anchor="b")
    if t < c2 + 0.6:
        pop(world, glacons(200), 560, 960, t, c1 + 0.3)
    pop(world, torchon(240), 1180, 960, t, c2 + 2.0, rot=-6)
    if c3 - 0.2 < t < c4 + 0.5:
        pop(world, horloge(int((t - c3) * 3) % 12, 200), 1170, 560, t, c3 - 0.2)
    if t > c4 + 1.0:
        sparkle_burst(world, 860, 800, t, c4 + 1.0, 12, 260, seed=8)


e3 = topic2("EXPÉRIENCE 3 : LE VERRE QUI TRANSPIRE", [
    "Troisième expérience : de l'eau qui sort de nulle part !",
    "Il te faut un verre bien sec, de l'eau très froide, et quelques glaçons.",
    "Avec un adulte, mets les glaçons dans le verre, ajoute l'eau froide, et essuie bien le verre tout autour avec un torchon.",
    "Maintenant, attends cinq minutes, sans toucher… Tic, tac, tic, tac…",
    "Regarde ! Le dehors du verre est couvert de petites gouttes d'eau ! On dirait qu'il transpire !",
    "Pourtant, le verre ne fuit pas. Alors d'où vient cette eau mystérieuse ?",
], lambda: bg_cuisine(1), exp3_actor, lab_bg="#0ca678", chips_x=1540, chips_y0=430, mini_pos=(W - 150, H - 130),
    chip_items=[(1, "Verre + eau froide + glaçons", "#1c7ed6"), (4, "Des gouttes dehors !", "#0ca678")])


# ---- 9. Cumulo et Bricole : la condensation
def cond_fx(F, S, t):
    F.put(verre(0.75, 3, 1.0, 260), 1330, 1030, anchor="b")
    if S.cue(0) - 0.2 < t < S.cue(3) - 0.3:
        rnd = random.Random(6)
        for j in range(10):
            ph = (t * 0.5 + j / 10) % 1
            x = 1330 + rnd.uniform(-300, 300) * (1 - ph)
            F.put(dot("#b197fc", 12), x, 700 + rnd.uniform(-80, 80) + ph * 140, alpha=math.sin(ph * math.pi))


d5 = talk2("LE MYSTÈRE DES GOUTTES", [
    ("bricole", "Mystère résolu ! Dans l'air autour de nous, il y a toujours un peu de vapeur d'eau invisible."),
    ("bricole", "Quand elle touche le verre glacé, elle refroidit… et redevient de l'eau liquide, en petites gouttes. C'est la condensation !"),
    ("mini", "C'est le contraire de l'évaporation !"),
    ("cumulo", "Et c'est comme ça que je suis né ! Bonjour, je suis Cumulo, le nuage."),
    ("cumulo", "La vapeur monte très haut dans le ciel, là où il fait froid. Elle se change en milliards de gouttelettes, ou en petits cristaux de glace. Et toutes ensemble, elles forment un nuage !"),
    ("bricole", "Et le matin, les petites gouttes sur l'herbe, la rosée, c'est aussi de la condensation !"),
    ("mini", "Et la buée sur le miroir de la salle de bain aussi ! Souffle sur un miroir froid, tu verras !"),
], bg_rosee, {"cumulo": who("cumulo", x=640, y=560, sc=1.0),
              "bricole": who("bricole", x=1020, y=1030, sc=0.62)},
    extras=cond_fx, lab_bg="#0ca678", chips_x=1500, chips_y0=280,
    chip_items=[(1, "La condensation", "#0ca678"), (4, "Nuage = gouttelettes", "#4dabf7"),
                (5, "La rosée du matin", "#2f9e44")])


# ---- 10. Le grand voyage de l'eau
CYCLE = [(420, 900), (450, 620), (620, 380), (900, 300), (1110, 330), (1260, 470), (1380, 640), (1300, 830),
         (1120, 905), (900, 950), (600, 930), (420, 900)]


def cycle_actor(world, S, t, shift):
    c = [S.cue(i) for i in range(6)]
    sun2(world, S, t, 230, 260, 220)
    grey = t > c[2] - 0.2
    world.put(art.cloud(320), 1100, 330 + 8 * math.sin(t * 1.2))
    if t > c[3] - 0.2:
        rnd = random.Random(1)
        for j in range(16):
            ph = (t * 1.3 + j / 16) % 1
            x = 1000 + rnd.uniform(0, 260)
            world.put(PLIC(False, "smile"), x, 440 + ph * 300, sc=0.12, alpha=math.sin(ph * math.pi))
    if t > c[1] - 0.2:
        rnd = random.Random(2)
        for j in range(10):
            ph = (t * 0.4 + j / 10) % 1
            world.put(dot("#b197fc", 12), 330 + rnd.uniform(0, 300), 860 - ph * 420, alpha=math.sin(ph * math.pi) * 0.8)
    # Plic fait le voyage
    if t > c[1] - 0.2:
        u = ((t - (c[1] - 0.2)) / 14.0) % 1
        seg = u * (len(CYCLE) - 1)
        i = int(seg)
        f = seg - i
        a, b = CYCLE[i], CYCLE[i + 1]
        x, y = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
        world.put(PLIC(blinking(t, 4), "smile"), x, y, sc=0.55, rot=8 * math.sin(t * 4))
    for ci, txt, x, y, col in ((1, "Évaporation", 470, 500, "#e8590c"), (2, "Condensation", 1470, 290, "#0ca678"),
                               (3, "Pluie ou neige", 1600, 560, "#1c7ed6"), (4, "Retour à la mer", 640, 985, "#1971c2")):
        if t > c[ci] - 0.2:
            pop_label(world, S, t, txt, x, y, c[ci] - 0.2, 50, col)


e_cycle = topic2("LE GRAND VOYAGE DE L'EAU", [
    "Maintenant, tu connais les secrets de l'eau. Suis Plic dans son grand voyage !",
    "Le soleil chauffe la mer : l'eau s'évapore, et monte dans le ciel, invisible.",
    "Là-haut, il fait froid : la vapeur se condense, et forme des nuages.",
    "Quand les gouttes deviennent trop lourdes, elles tombent : c'est la pluie ! Et quand il fait très froid, c'est la neige.",
    "L'eau coule dans les rivières, retourne à la mer… et le voyage recommence. Encore, et encore !",
    "Ce grand voyage a un nom : le cycle de l'eau.",
], bg_cycle, cycle_actor, lab_bg="#1971c2", mini_pos=(W - 150, H - 130),
    fact=(5, "Le cycle de l'eau ne s'arrête jamais, ni le jour, ni la nuit. La pluie d'aujourd'hui a peut-être été un nuage, une flaque… ou un glaçon !"),
    fact_cx=960)


# ---- 11. Récap
def recap_fx(F, S, t):
    drift_clouds(F, t, 0)


d6 = talk2("RÉCAPITULONS !", [
    ("mini", "On récapitule avec toute l'équipe de l'eau !"),
    ("givrette", "Quand il fait zéro degré, ou moins, l'eau gèle. Elle devient de la glace, comme moi !"),
    ("polo", "La glace prend plus de place que l'eau… alors elle flotte !"),
    ("plic", "Quand elle se réchauffe, l'eau s'évapore. Elle devient une vapeur invisible."),
    ("bricole", "Et quand la vapeur refroidit, elle redevient liquide. C'est la condensation !"),
    ("kiko", "Le petit nuage blanc au-dessus de mon bain, ce sont des gouttelettes !"),
    ("cumulo", "Comme moi ! Glace, liquide ou vapeur : c'est toujours de l'eau !"),
    ("mini", "Bravo l'équipe ! Et maintenant… place au quiz !"),
], lambda: bg_cuisine(0), {
    "givrette": who("givrette", x=230, y=1040, sc=0.55),
    "polo": who("polo", x=600, y=1040, sc=0.44),
    "plic": who("plic", x=950, y=1040, sc=0.8),
    "bricole": who("bricole", x=1230, y=1040, sc=0.48),
    "kiko": who("kiko", fn=KIKO, x=1560, y=1040, sc=0.46),
    "cumulo": who("cumulo", x=1000, y=560, sc=0.75),
}, extras=recap_fx, lab_bg="#1971c2", mini_pos=(W - 150, 250))


# ---- quiz
q1 = quiz2(1, "Quand l'eau gèle, elle devient…", ["De la glace", "De la vapeur", "Du sable"], 0, [
    "Question numéro un ! Quand l'eau gèle, elle devient… de la glace, de la vapeur, ou du sable ?",
    "De la glace ! À zéro degré ou moins, l'eau gèle, et devient solide.",
])
q2 = quiz2(2, "Un glaçon dans un verre d'eau…", ["Coule au fond", "Flotte", "Disparaît d'un coup"], 1, [
    "Question numéro deux ! Si tu mets un glaçon dans un verre d'eau, il… coule au fond, flotte, ou disparaît d'un coup ?",
    "Il flotte ! La glace prend plus de place que l'eau, elle est plus légère. Comme la banquise de Polo !",
])
q3 = quiz2(3, "Les gouttes sur le verre froid viennent…", ["Du verre qui fuit", "De l'air", "Des glaçons qui sautent"], 1, [
    "Dernière question ! Les petites gouttes sur le dehors du verre froid viennent… du verre qui fuit, de l'air, ou des glaçons qui sautent ?",
    "De l'air ! La vapeur invisible de l'air se change en gouttes sur le verre froid. C'est la condensation !",
])


s_out = outro2([
    "Bravo, petit scientifique de l'eau ! Glace, liquide ou vapeur : tu connais maintenant les trois costumes de l'eau.",
    "La prochaine fois qu'il pleut, regarde bien une flaque… et devine où elle va s'envoler !",
    "Givrette, Plic, Polo, Bricole, Kiko et Cumulo te disent : à très vite sur MiniWonder !",
], lambda: bg_cour(0), parade=[(lambda b: GIV(b), 0.42), (lambda b: PLIC(b), 0.7), (lambda b: POLO(b), 0.3),
                               (lambda b: BRICOLE(b), 0.34)], extras=lambda F, S, t: drift_clouds(F, t, 0))

SCENES = [s_intro, d1, e_billes, e1, d2, e2, d3, d4, e3, d5, e_cycle, d6, q1, q2, q3, s_out]

STYLE = 0  # len(published.videos) % 4 = 24 % 4
NAME = "MiniWonder_25_Glace_liquide_vapeur"
OUT = "/home/claude/mw/out/glace-vapeur"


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
    elif len(sys.argv) > 1 and sys.argv[1] == "assemble":
        render_video(NAME, SCENES, OUT, music_fn=music_for(SCENES, STYLE), sfx_fn=music2.sfx,
                     music_gain=0.5, duck_depth=0.6, only=set())
    else:
        only = set(map(int, sys.argv[1:])) if len(sys.argv) > 1 else None
        render_video(NAME, SCENES, OUT, music_fn=music_for(SCENES, STYLE), sfx_fn=music2.sfx,
                     music_gain=0.5, duck_depth=0.6, only=only)
