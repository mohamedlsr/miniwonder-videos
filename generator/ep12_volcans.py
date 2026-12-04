"""Épisode 12 (pourquoi) : Les volcans.
Braise le petit volcan répond aux grandes questions des enfants avec Galapa l'iguane marin,
Kiko le macaque du Japon, Malou le maléo, Pousse la plante et Marcel la planète Mars."""
import math, random, os, sys
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep03_systeme_solaire import planet, bg_space, space_fx
from ep09_plante import pousse as _pousse

OL = "#3a2e2a"
LAVA, LAVA2, LAVA3 = "#ff6b2c", "#ff922b", "#ffd43b"


# ================================================================ personnages
@lru_cache(None)
def braise(blink=False, mouth_state="smile"):
    """Braise le petit volcan : cône brun, cratère orange, deux gouttes de lave comme des mèches."""
    p = Pen(640, 590)
    p.poly([(30, 560), (225, 150), (415, 150), (610, 560)], "#9c6644", OL, 6)
    p.poly([(40, 552), (228, 158), (290, 158), (190, 552)], "#b07a52")
    for x, y, r in ((150, 470, 18), (480, 440, 22), (420, 520, 14), (230, 300, 12), (520, 500, 12)):
        p.circ(x, y, r, "#7f5539")
    # coulées de lave toutes douces
    p.stroke([(268, 160), (262, 200), (258, 236)], LAVA, 30, 24, OL, 4)
    p.circ(258, 240, 15, LAVA, OL, 4)
    p.stroke([(372, 160), (378, 210), (384, 262)], LAVA, 30, 22, OL, 4)
    p.circ(385, 266, 14, LAVA, OL, 4)
    # cratère
    p.ell(320, 152, 104, 28, LAVA2, OL, 5)
    p.ell(320, 150, 72, 15, LAVA3)
    # herbe à la base
    p.rect(14, 528, 626, 584, 26, "#69b34c", OL, 5)
    for x in range(40, 620, 46):
        p.poly([(x - 10, 532), (x, 506), (x + 10, 532)], "#69b34c")
    # visage
    eye(p, 262, 340, 27, closed=blink)
    eye(p, 378, 340, 27, closed=blink)
    cheek(p, 222, 405, 21)
    cheek(p, 418, 405, 21)
    art.mouth(p, 320, 418, 30, mouth_state)
    return p.done()


@lru_cache(None)
def puff(size=120, col=(236, 236, 240, 235)):
    p = Pen(240, 180)
    for x, y, r in ((70, 110, 55), (125, 80, 65), (175, 112, 50), (120, 125, 50)):
        p.circ(x, y, r, col)
    return p.done().resize((size, int(size * 0.75)), Image.LANCZOS)


@lru_cache(None)
def iguane(blink=False, mouth_state="smile"):
    """Galapa l'iguane marin : gris foncé, crête de petites pointes, taches vertes, sel blanc sur la tête."""
    p = Pen(780, 450)
    body, belly, sp = "#5c6470", "#7c8591", "#3d424c"
    p.stroke(bezier((340, 330), (210, 390), (90, 395), (18, 300), 40), body, 60, 10, OL, 5)
    for x, y in ((260, 382), (500, 390)):
        p.ell(x, y, 34, 50, body, OL, 4)
        for d in (-22, 0, 22):
            p.line([(x + d * 0.4, y + 40), (x + d, y + 62)], OL, 5)
    for i in range(12):
        x = 250 + i * 28
        y = 230 + ((x - 410) / 190) ** 2 * 85
        p.poly([(x - 14, y + 22), (x, y - 26), (x + 14, y + 22)], sp, OL, 3)
    p.poly(rot_ell(410, 305, 195, 85, -4), body, OL, 5)
    p.poly(rot_ell(420, 345, 140, 38, -4), belly)
    for x, y, r in ((330, 290, 16), (390, 270, 12), (460, 300, 18), (520, 280, 11), (300, 330, 10)):
        p.circ(x, y, r, "#2f9e8f")
    for i in range(4):
        x = 575 + i * 26
        p.poly([(x - 10, 186), (x, 150), (x + 10, 186)], sp, OL, 3)
    p.ell(625, 250, 100, 74, body, OL, 5)
    p.ell(700, 268, 50, 48, body, OL, 5)
    p.ell(625, 250, 96, 70, body)
    for x, y, r in ((590, 190, 9), (618, 182, 11), (648, 188, 8), (672, 200, 9), (604, 205, 6)):
        p.circ(x, y, r, "#f8f9fa")
    eye(p, 600, 238, 20, closed=blink)
    eye(p, 660, 234, 18, closed=blink)
    cheek(p, 620, 290, 15)
    art.mouth(p, 705, 292, 20, mouth_state)
    return p.done()


@lru_cache(None)
def macaque(blink=False, mouth_state="smile", bath=False):
    """Kiko le macaque du Japon : fourrure gris-brun, frimousse rouge-rose. bath=True : dans l'eau, neige sur la tête."""
    p = Pen(520, 640)
    fur, fur_d, face = "#a89580", "#8a7663", "#f28b95"
    p.ell(170, 590, 72, 40, fur, OL, 4)
    p.ell(350, 590, 72, 40, fur, OL, 4)
    p.ell(260, 450, 140, 150, fur, OL, 5)
    p.ell(260, 480, 80, 90, "#c2b29f")
    for s in (-1, 1):
        p.poly(rot_ell(260 + s * 125, 455, 40, 98, -s * 14), fur_d, OL, 4)
        p.circ(260 + s * 110, 548, 28, face, OL, 3)
    for s in (-1, 1):
        p.circ(260 + s * 142, 225, 34, face, OL, 4)
    for a in range(0, 360, 30):   # fourrure en touffes autour de la tête
        r = math.radians(a)
        p.circ(260 + 140 * math.cos(r), 235 + 132 * math.sin(r), 30, fur)
    p.circ(260, 235, 140, fur, OL, 5)
    p.circ(260, 235, 136, fur)
    p.circ(214, 222, 62, face)
    p.circ(306, 222, 62, face)
    p.ell(260, 285, 88, 74, face)
    eye(p, 218, 225, 21, closed=blink)
    eye(p, 302, 225, 21, closed=blink)
    p.circ(250, 266, 6, "#7a2e3a")
    p.circ(270, 266, 6, "#7a2e3a")
    cheek(p, 172, 285, 18)
    cheek(p, 348, 285, 18)
    art.mouth(p, 260, 304, 24, mouth_state)
    if bath:
        p.ell(260, 108, 92, 34, "#ffffff", "#ced4da", 3)
        p.circ(215, 92, 26, "#ffffff")
        p.circ(290, 86, 30, "#ffffff")
        p.rect(0, 430, 520, 640, 0, (110, 185, 225, 215))
        for x in range(30, 520, 110):
            p.arc(x, 436, 40, 10, 200, 340, (255, 255, 255, 200), 5)
    return p.done()


@lru_cache(None)
def maleo(blink=False, mouth_state="smile"):
    """Malou le maléo : plumes noires, ventre rose saumon, visage jaune pâle, petit casque noir."""
    p = Pen(580, 640)
    blk, blk2 = "#2d2a33", "#45414d"
    for x0, x1 in ((250, 240), (330, 342)):
        p.line([(x0, 470), (x1, 600)], "#7d7f8a", 18)
        for d in (-26, 0, 26):
            p.line([(x1, 598), (x1 + d, 622)], "#7d7f8a", 10)
    p.poly([(160, 300), (30, 230), (55, 335), (175, 380)], blk, OL, 5)
    p.poly(rot_ell(270, 385, 172, 125, -10), blk, OL, 5)
    p.poly(rot_ell(325, 440, 112, 76, -10), "#ffb4b4")
    p.poly(rot_ell(225, 360, 112, 64, -14), blk2, OL, 3)
    p.ell(430, 120, 54, 46, "#1c1a21", OL, 4)
    p.circ(440, 225, 98, blk, OL, 5)
    p.ell(462, 238, 66, 58, "#fff0b3")
    p.poly([(515, 248), (572, 268), (515, 292)], "#ff8a4c", OL, 4)
    eye(p, 440, 228, 18, closed=blink)
    eye(p, 492, 224, 16, closed=blink)
    cheek(p, 462, 278, 13)
    art.mouth(p, 530, 270, 16, mouth_state)
    return p.done()


@lru_cache(None)
def egg(size=170):
    p = Pen(170, 210)
    p.ell(85, 110, 70, 92, "#ffe3d6", OL, 5)
    for x, y, r in ((60, 80, 7), (100, 120, 9), (75, 150, 6), (110, 70, 5)):
        p.circ(x, y, r, "#f5c2ae")
    p.ell(60, 80, 16, 28, (255, 255, 255, 120))
    return p.done().resize((size, int(size * 210 / 170)), Image.LANCZOS)


@lru_cache(None)
def chick(blink=False):
    p = Pen(240, 230)
    p.ell(115, 150, 80, 66, "#8c6a4f", OL, 4)
    p.circ(155, 90, 52, "#8c6a4f", OL, 4)
    p.ell(95, 150, 45, 30, "#6e523c")
    p.poly([(198, 88), (230, 98), (198, 108)], "#ff8a4c", OL, 3)
    eye(p, 150, 84, 12, closed=blink)
    eye(p, 178, 82, 11, closed=blink)
    cheek(p, 165, 112, 9)
    return p.done()


@lru_cache(None)
def io_moon(size=170):
    p = Pen(260, 260)
    p.circ(130, 140, 100, "#ffe066", OL, 5)
    for x, y, r, c in ((95, 110, 18, "#f08c00"), (160, 170, 22, "#e8590c"), (170, 105, 12, "#ffffff"),
                       (90, 185, 14, "#d9480f"), (135, 140, 10, "#f59f00")):
        p.circ(x, y, r, c)
    for x in (100, 165):   # petits panaches
        p.ell(x, 42 if x == 100 else 52, 26, 16, (255, 240, 200, 200))
    return p.done().resize((size, size), Image.LANCZOS)


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


BRAISE, GALAPA, MALOU = F_(braise), F_(iguane), F_(maleo)
KIKO = F_(macaque)
KIKO_BAIN = lambda b=False, m="smile": macaque(b, m, True)
POUSSE = F_(_pousse)
MARCEL = lambda b=False, m="smile": planet("mars", b, m)

CAST = {
    "braise": dict(fn=BRAISE, voice=(1.06, 0.92), name="Braise le volcan", tag="#d9480f"),
    "galapa": dict(fn=GALAPA, voice=(1.03, 1.06), name="Galapa l'iguane marin", tag="#0b7285"),
    "kiko": dict(fn=KIKO, voice=(0.97, 1.2), name="Kiko le macaque", tag="#c2255c"),
    "malou": dict(fn=MALOU, voice=(1.0, 1.14), name="Malou le maléo", tag="#5f3dc4"),
    "pousse": dict(fn=POUSSE, voice="aigu", name="Pousse la plante", tag="#2b8a3e"),
    "marcel": dict(fn=MARCEL, voice=(1.0, 0.95), name="Marcel, la planète Mars", tag="#c92a2a"),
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
def _palm(p, x, y, s=1.0):
    p.stroke(bezier((x, y), (x + 10 * s, y - 120 * s), (x + 40 * s, y - 220 * s), (x + 30 * s, y - 300 * s), 20),
             "#9c6b3f", 26 * s, 18 * s, OL, 3)
    tx, ty = x + 30 * s, y - 300 * s
    for a in (-160, -120, -60, -20, 200, 90):
        r = math.radians(a)
        p.poly(rot_ell(tx + 80 * s * math.cos(r), ty + 50 * s * math.sin(r), 95 * s, 26 * s, a), "#3f9e4f", OL, 3)


def _bush(p, x, y, r, col="#3f9e4f"):
    for dx, dy, rr in ((-0.7, 0.1, 0.7), (0.7, 0.1, 0.7), (0, -0.3, 0.9)):
        p.circ(x + dx * r, y + dy * r, rr * r, col, OL, 3)


@lru_cache(None)
def bg_volcano(v=0):
    """Pays des volcans : v=0 jour, v=1 coucher de soleil doré, v=2 jour avec la cabane des volcanologues."""
    img = to_img(vgrad("#ffb86b", "#ffe8c2") if v == 1 else vgrad("#74c6ff", "#e3f6ff"))
    p = Pen(W, H, 2)
    if v == 1:
        p.circ(1500, 420, 120, (255, 236, 150, 255))
    else:
        for cx, cy in ((380, 170), (1450, 120)):
            p.ell(cx, cy, 120, 38, "#ffffff")
            p.ell(cx - 50, cy - 24, 70, 40, "#ffffff")
            p.ell(cx + 50, cy - 20, 80, 44, "#ffffff")
    far = "#c98f6b" if v == 1 else "#8fb4d6"
    hills(p, 640, 70, far, 31 + v, 0.6)
    hills(p, 740, 40, "#7cbf5a" if v != 1 else "#8fae4f", 41 + v, 1.0)
    p.rect(0, 860, W, H, 0, "#5fae45")
    hills(p, 850, 18, "#5fae45", 51 + v, 1.6)
    rnd = random.Random(60 + v)
    for _ in range(14):
        x, y = rnd.uniform(0, W), rnd.uniform(900, H - 20)
        p.ell(x, y, rnd.uniform(22, 40), rnd.uniform(12, 20), "#4a4f5a", OL, 2)
    for _ in range(26):
        x, y = rnd.uniform(0, W), rnd.uniform(900, H - 20)
        c = rnd.choice(["#ff6b81", "#ffd43b", "#ffffff", "#b197fc"])
        for a in range(5):
            aa = a * 2 * math.pi / 5
            p.circ(x + 7 * math.cos(aa), y + 7 * math.sin(aa), 6, c)
        p.circ(x, y, 4, "#f08c00")
    _palm(p, 120, 900, 1.0)
    if v != 2:
        _palm(p, 1830, 880, 0.9)
    if v == 2:   # cabane de l'observatoire et capteur sur trépied
        p.rect(1050, 700, 1290, 880, 10, "#f1f3f5", OL, 5)
        p.poly([(1030, 710), (1170, 610), (1310, 710)], "#ff6b81", OL, 5)
        p.rect(1140, 780, 1200, 880, 6, "#4dabf7", OL, 4)
        p.rect(1075, 735, 1125, 780, 6, "#d0ebff", OL, 3)
        p.circ(1170, 670, 20, "#ffd43b", OL, 3)
        for x0 in (1395, 1440, 1485):
            p.line([(1440, 760), (x0, 900)], "#495057", 7)
        p.rect(1400, 715, 1480, 765, 8, "#ffd43b", OL, 4)
        p.line([(1440, 715), (1440, 640)], "#495057", 6)
        p.circ(1440, 635, 12, "#ff6b81", OL, 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_cut():
    """Braise coupé en deux, comme un gâteau : couches de roche, cheminée et poche de magma."""
    img = to_img(vgrad("#8fd3ff", "#e6f7ff"))
    p = Pen(W, H, 2)
    p.ell(1560, 200, 120, 38, "#ffffff")
    p.ell(1510, 176, 70, 40, "#ffffff")
    # sol coupé en couches
    cols = ["#b5835a", "#9c6b47", "#87593a", "#734b31", "#5f3e29"]
    for i, c in enumerate(cols):
        y0 = 540 + i * 110
        pts = [(x, y0 + 14 * math.sin(x / 150 + i)) for x in range(0, W + 21, 20)]
        p.poly(pts + [(W, H), (0, H)], c)
    p.rect(0, 520, W, 548, 0, "#5fae45")
    # le cône
    p.poly([(160, 540), (630, 250), (770, 250), (1240, 540)], "#a06a45", OL, 6)
    for i in range(1, 4):   # couches de lave refroidie dans le cône
        y = 250 + i * 72
        k = (y - 250) / 290
        xl, xr = 630 - 470 * k, 770 + 470 * k
        p.line([(xl + 8, y), (xr - 8, y)], "#8a5a3a", 5)
    # cheminée
    p.rect(672, 250, 728, 880, 20, LAVA, OL, 5)
    # poche de magma
    p.ell(700, 930, 320, 100, LAVA, OL, 6)
    p.ell(700, 915, 230, 60, LAVA2)
    p.ell(700, 252, 70, 18, LAVA3, OL, 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_island():
    """Galápagos : océan, petite île volcanique au loin, rochers de lave noire, cactus."""
    img = to_img(vgrad("#5cc0f5", "#d9f3ff"))
    p = Pen(W, H, 2)
    p.ell(560, 170, 110, 36, "#ffffff")
    p.ell(520, 146, 66, 38, "#ffffff")
    p.rect(0, 560, W, H, 0, "#2f8fd1")
    for i, y in enumerate(range(590, 800, 36)):
        for x in range(-40, W, 170):
            p.arc(x + (i % 2) * 85, y, 46, 9, 200, 340, (255, 255, 255, 140), 4)
    # île volcanique au loin
    p.poly([(1250, 572), (1420, 400), (1480, 400), (1660, 572)], "#5c4a3d", OL, 4)
    p.poly([(1350, 500), (1420, 400), (1480, 400), (1540, 480), (1440, 470)], "#6d8f4a")
    p.ell(1450, 572, 230, 16, "#e9d8a6")
    # rochers de lave noire au premier plan
    pts = [(x, 800 + 22 * math.sin(x / 90) + 14 * math.sin(x / 37)) for x in range(0, W + 21, 20)]
    p.poly(pts + [(W, H), (0, H)], "#2f3038")
    rnd = random.Random(5)
    for _ in range(30):
        x, y = rnd.uniform(0, W), rnd.uniform(840, H)
        p.ell(x, y, rnd.uniform(30, 70), rnd.uniform(14, 26), "#3c3e48", OL, 2)
    for x, y in ((1020, 960), (1600, 1000)):
        p.ell(x, y, 120, 26, "#2a7fb8")   # flaques d'eau de mer
        p.arc(x, y, 70, 10, 200, 340, (255, 255, 255, 150), 3)
    # cactus des Galápagos
    for cx, s in ((110, 1.0), (1830, 0.8)):
        p.rect(cx - 20 * s, 840 - 260 * s, cx + 20 * s, 850, 12, "#7a5a3c", OL, 3)
        for dx, dy, ang in ((-50, -260, -30), (40, -290, 25), (0, -330, 0), (-30, -200, -50), (55, -220, 45)):
            p.poly(rot_ell(cx + dx * s, 840 + dy * s, 34 * s, 54 * s, ang), "#5cad5a", OL, 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_onsen():
    """Montagne enneigée au Japon : sapins sous la neige et bassin d'eau chaude fumante."""
    img = to_img(vgrad("#b9cde6", "#f1f6fc"))
    p = Pen(W, H, 2)
    for x0, h, c in ((300, 380, "#d6e2f0"), (1000, 460, "#cddbeb"), (1650, 360, "#d6e2f0")):
        p.poly([(x0 - 420, 640), (x0, 640 - h), (x0 + 420, 640)], c, "#9fb3cc", 3)
        p.poly([(x0 - 120, 640 - h + 86), (x0, 640 - h), (x0 + 120, 640 - h + 86), (x0 + 40, 640 - h + 110),
                (x0, 640 - h + 90), (x0 - 50, 640 - h + 112)], "#ffffff")
    p.rect(0, 640, W, H, 0, "#f8fbff")
    hills(p, 650, 20, "#eef4fb", 77, 1.3)
    for x, s in ((120, 1.1), (330, 0.8), (1620, 0.9), (1840, 1.2), (1420, 0.7)):
        y = 760
        for k in range(3):
            w, hh = (150 - k * 38) * s, 110 * s
            yy = y - k * 80 * s
            p.poly([(x - w, yy), (x, yy - hh), (x + w, yy)], "#2f6b4f", OL, 3)
            p.poly([(x - w * 0.6, yy - hh * 0.45), (x, yy - hh), (x + w * 0.6, yy - hh * 0.45)], "#ffffff")
        p.rect(x - 14 * s, y, x + 14 * s, y + 50 * s, 4, "#7a5233", OL, 3)
    # bassin
    p.ell(760, 905, 600, 150, "#8a8f99", OL, 5)
    rnd = random.Random(3)
    for a in range(0, 360, 14):
        r = math.radians(a)
        p.ell(760 + 600 * math.cos(r), 905 + 150 * math.sin(r), 46, 28, "#9aa0ab", OL, 3)
    p.ell(760, 905, 560, 122, "#6fbbe3")
    p.ell(760, 890, 520, 100, "#86c9ec")
    for a in range(200, 345, 14):
        r = math.radians(a)
        p.ell(760 + 600 * math.cos(r), 905 + 150 * math.sin(r) - 18, 40, 16, "#ffffff")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_sand():
    """Sulawesi : forêt tropicale, clairière de sable tiède avec des trous de nid."""
    img = to_img(vgrad("#7fd0ff", "#eafaff"))
    p = Pen(W, H, 2)
    for x in range(-60, W + 120, 170):
        _bush(p, x, 600 + 30 * math.sin(x), 120, "#2f8f4e")
    for x in range(20, W + 100, 210):
        _bush(p, x, 690, 95, "#3fa35a")
    p.rect(0, 720, W, H, 0, "#ecd09a")
    hills(p, 730, 16, "#ecd09a", 23, 1.4)
    rnd = random.Random(11)
    for _ in range(60):
        p.circ(rnd.uniform(0, W), rnd.uniform(760, H), rnd.uniform(3, 6), "#d9b77a")
    for x, y in ((1100, 900), (1480, 1010), (260, 1030)):
        p.ell(x, y, 110, 34, "#c9a467", OL, 3)
        p.ell(x, y + 4, 80, 22, "#a8834a")
    _palm(p, 1820, 760, 1.0)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_fields():
    """Champs fertiles au pied du volcan : rangées de légumes, vignes, arbres fruitiers."""
    img = to_img(vgrad("#8fd8ff", "#effbff"))
    p = Pen(W, H, 2)
    p.ell(1300, 160, 120, 38, "#ffffff")
    p.ell(1250, 135, 70, 40, "#ffffff")
    hills(p, 560, 60, "#8ccf6a", 13, 0.7)
    cols = ["#74c05a", "#5fae45", "#8fd06a", "#69b34c"]
    for i in range(4):
        y0 = 620 + i * 110
        pts = [(x, y0 + 18 * math.sin(x / 260 + i)) for x in range(0, W + 21, 20)]
        p.poly(pts + [(W, H), (0, H)], cols[i], OL, 3)
        for x in range(30 + i * 40, W, 90):
            y = y0 + 18 * math.sin(x / 260 + i) + 50
            if i % 2 == 0:
                p.circ(x, y, 18, "#2b8a3e")
                p.circ(x + 12, y - 8, 7, "#ff6b6b" if i == 0 else "#ffd43b")
            else:
                p.line([(x, y + 20), (x, y - 20)], "#7a5233", 4)
                p.circ(x - 8, y - 10, 10, "#7048e8")
                p.circ(x + 6, y, 10, "#845ef7")
    for x, y in ((150, 640), (1780, 620)):
        p.rect(x - 16, y - 40, x + 16, y + 70, 6, "#7a5233", OL, 3)
        p.circ(x, y - 90, 90, "#3f9e4f", OL, 4)
        for dx, dy in ((-40, -110), (30, -70), (10, -140), (-20, -60), (50, -120)):
            p.circ(x + dx, y + dy, 13, "#ff922b", OL, 2)
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ effets
def smoke(F, t, x, y, sc=1.0, n=4, speed=1.0, seed=0):
    for i in range(n):
        k = ((t * 0.28 * speed + i / n + seed * 0.13) % 1.0)
        F.put(puff(int(120 * sc * (0.6 + k))), x + 40 * sc * math.sin(k * 5 + i) + k * 60 * sc,
              y - k * 300 * sc, alpha=0.85 * (1 - k) * clamp(k * 6))


def braise_smoke(F, S, t, key="braise"):
    c = S.cast.get(key) if hasattr(S, "cast") else None
    if not c:
        return
    sc = c.get("sc", 1.0)
    smoke(F, t, c["x"] - 20 * sc, c["y"] - 440 * sc, sc * 0.9, 4, 1.0, 1)


def volcano_fx(F, S, t):
    drift_clouds(F, t, 2, 170, seed=6, scale=0.6)
    birds(F, S, t, 240, seed=2)
    braise_smoke(F, S, t)


def sunset_fx(F, S, t):
    birds(F, S, t, 260, seed=5)
    braise_smoke(F, S, t)


def island_fx(F, S, t):
    smoke(F, t, 1440, 400, 0.45, 3, 0.7, 3)
    rnd = random.Random(9)
    for i in range(12):
        x, y = rnd.uniform(0, W), rnd.uniform(590, 780)
        a = max(0, math.sin(t * 2.2 + i * 1.3))
        F.put(art.mini_star(22, "#ffffff"), x, y, alpha=0.8 * a)
    if S.who:   # « atchoum ! » : petit nuage de sel quand Galapa éternue
        for ci in (1, 3):
            if ci < len(S.cues):
                k = prog(t, S.cue(ci) + 0.2, 1.2)
                if 0 < k < 1:
                    c = S.cast["galapa"]
                    for j in range(7):
                        a = -0.5 + j * 0.16
                        r = 60 + 200 * ease_out(k)
                        F.put(art.mini_star(26, "#ffffff"), c["x"] + 260 * c["sc"] + r * math.cos(a),
                              c["y"] - 250 * c["sc"] + r * math.sin(a), alpha=1 - k)


def onsen_fx(F, S, t):
    rnd = random.Random(4)
    for i in range(9):   # vapeur
        x0 = 330 + i * 105
        k = ((t * 0.22 + rnd.uniform(0, 1)) % 1.0)
        F.put(art.steam(70), x0 + 20 * math.sin(t + i), 860 - k * 330, alpha=0.75 * (1 - k) * clamp(k * 5))
    for i in range(46):   # neige
        x0 = rnd.uniform(0, W)
        sp = rnd.uniform(50, 100)
        y = (rnd.uniform(0, H) + t * sp) % (H + 60) - 30
        F.put(art.snowflake(int(rnd.choice((22, 28, 34)))), x0 + 30 * math.sin(t * 0.8 + i), y,
              rot=(t * 40 + i * 20) % 360, alpha=0.9)


def sand_fx(F, S, t):
    rnd = random.Random(2)
    for i in range(6):   # chaleur qui monte du sable
        x0 = rnd.uniform(150, 1700)
        k = ((t * 0.3 + i / 6) % 1.0)
        F.put(art.steam(48), x0, 900 - k * 200, alpha=0.5 * (1 - k) * clamp(k * 5))
    butterflies(F, t, [(500, 450), (1350, 420)], seed=7)
    # l'œuf géant puis le poussin
    if len(S.cues) > 6:
        c = S.cast["malou"]
        t_egg = S.cue(5) - 0.1
        if t >= t_egg:
            pop(F, egg(190), c["x"] + 330, 1010, t, t_egg, 1.0, anchor="b",
                rot=math.sin(t * 3) * 3)
            sparkle_burst(F, c["x"] + 330, 900, t, t_egg, 10, 160, seed=3)
        t_ch = S.cue(6) + 0.6
        if t >= t_ch:
            k = ease_out(prog(t, t_ch, 1.4))
            x = 1480
            F.put(chick(blinking(t, 4)), x, 1010 - 180 * k + 30, 0.9, anchor="b")
            sparkle_burst(F, x, 900, t, t_ch + 1.2, 10, 150, seed=8)
            p2 = Pen(320, 80)
            p2.ell(160, 50, 150, 30, "#c9a467", OL, 3)
            F.put(p2.done(), x, 1020)


def fields_fx(F, S, t):
    butterflies(F, t, [(700, 520), (1500, 560)], seed=2)
    braise_smoke(F, S, t)
    # la cendre qui retombe doucement en fines poussières grises
    if len(S.cues) > 2:
        k = t - S.cue(2)
        if 0 < k < 9:
            rnd = random.Random(12)
            for i in range(28):
                x0 = rnd.uniform(500, 1300)
                y = 260 + ((k * rnd.uniform(60, 120) + rnd.uniform(0, 300)) % 650)
                F.put(art.mini_star(14, "#adb5bd"), x0 + 20 * math.sin(t + i), y, alpha=clamp(3 - k / 3))


@lru_cache(None)
def mountain(w, h, col, snow=False):
    p = Pen(w + 20, h + 20)
    p.poly([(10, h + 10), (w * 0.42 + 10, 12), (w * 0.58 + 10, 12), (w + 10, h + 10)], col, OL, 4)
    if snow:
        p.poly([(w * 0.33 + 10, h * 0.22 + 10), (w * 0.5 + 10, 12), (w * 0.67 + 10, h * 0.22 + 10)], "#ffffff")
    else:
        p.ell(w * 0.5 + 10, 14, w * 0.08, 6, "#8a2a12")
    return p.done()


def mars_fx(F, S, t):
    space_fx(F, S, t)
    if len(S.cues) > 2:
        t0 = S.cue(2) - 0.1
        k = back_out(prog(t, t0, 0.7), 1.6)
        if k > 0:
            F.put(mountain(560, int(300 * k) + 2, "#c4553a"), 1260, 960, anchor="b")
            F.put(mountain(150, int(120 * k) + 2, "#868e96", True), 880, 960, anchor="b")
        if t > t0 + 0.6:
            pop(F, label("Everest", 40, "#495057"), 880, 1005, t, t0 + 0.6)
            pop(F, label("Olympus Mons", 40, "#c92a2a"), 1260, 1005, t, t0 + 0.8)
            pop(F, label("x 2,5", 52, "#e8590c"), 1260, 800, t, t0 + 1.2)
    if len(S.cues) > 4:
        t1 = S.cue(4) - 0.1
        if t > t1:
            pop(F, io_moon(170), 860, 420 + math.sin(t * 1.4) * 10, t, t1)
            pop(F, label("Io", 40, "#f08c00"), 860, 535, t, t1 + 0.3)


def watch_fx(F, S, t):
    drift_clouds(F, t, 2, 170, seed=8, scale=0.6)
    braise_smoke(F, S, t)
    # petit écran de mesure : la courbe bouge un peu quand Braise explique
    if len(S.cues) > 2:
        t0 = S.cue(2) - 0.1
        if t > t0:
            k = back_out(prog(t, t0, 0.5), 2.0)
            p = Pen(300, 190)
            p.rect(4, 4, 296, 186, 18, "#2b2b52", OL, 4)
            pts = [(20 + i * 4, 95 + 30 * math.sin(i * 0.5 + t * 6) * math.exp(-((i - 35) / 14) ** 2))
                   for i in range(66)]
            p.line(pts, "#69db7c", 5)
            F.put(p.done(), 1650, 640 + math.sin(t * 2) * 4, sc=max(0.05, k))


def recap_fx(F, S, t):
    drift_clouds(F, t, 2, 170, seed=6, scale=0.6)


# ================================================================ 0. intro
def intro_fx(F, S, t):
    drift_clouds(F, t, 2, 170, seed=3, scale=0.6)
    t0 = 1.5
    if t > t0:
        k = back_out(prog(t, t0, 0.7), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.4)
        F.put(braise(blinking(t, 2), "smile"), 1450, H - 20 - hop + (1 - k) * 500, 0.62, anchor="b", rot=rot)
        smoke(F, t, 1440, H - 290, 0.6, 4, 1.0, 2)
    for i, (fn, x, sc, fl) in enumerate(((GALAPA, 900, 0.36, False), (KIKO, 1120, 0.32, False),
                                         (MALOU, 1770, 0.3, True))):
        t1 = 2.0 + i * 0.4
        if t < t1:
            continue
        k = back_out(prog(t, t1, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, H - 30 - hop + (1 - k) * 300, sc, rot=rot, flip=fl, anchor="b",
              sx=sx, sy=sy)


s_intro = intro2("Les volcans", [
    "Pourquoi certaines montagnes fument-elles ? Et que se cache-t-il tout au fond, sous nos pieds ?",
    "Salut, c'est Mini ! Aujourd'hui, on part au pays des volcans. À la fin de la vidéo, tu sauras comment un volcan peut fabriquer une île !",
    "Huit grandes questions, des animaux très étonnants… et un grand quiz à la fin. En route !",
], lambda: bg_volcano(1), title_cue=1, extras=intro_fx, title_ol="#c92a2a")

# ================================================================ 1. c'est quoi un volcan
q_what = talk2("C'EST QUOI, UN VOLCAN ?", [
    ("mini", "Première grande question : c'est quoi, un volcan ? Regarde cette drôle de petite montagne qui fume… Bonjour, la montagne !"),
    ("braise", "Bonjour ! Moi, c'est Braise, le petit volcan. Et je ne suis pas une montagne comme les autres !"),
    ("braise", "Très profond sous la terre, il fait si chaud que la roche fond. De temps en temps, cette roche fondue remonte… et sort par mon sommet !"),
    ("mini", "Et ça t'arrive souvent ?"),
    ("braise", "Oh non ! Je dors presque tout le temps. Parfois, je fais juste un peu de fumée, pfff… comme quand je ronfle !"),
    ("braise", "Sur la Terre, il y a environ mille trois cent cinquante volcans qui peuvent se réveiller un jour. Et beaucoup d'autres se cachent sous la mer !"),
], lambda: bg_volcano(0), {
    "braise": who("braise", x=560, y=1030, sc=1.05),
}, extras=volcano_fx, lab_bg="#d9480f", chips_x=1390, chips_y0=330,
    chip_items=[(2, "Roche fondue sous la terre", "#e8590c"), (5, "Environ 1 350 volcans actifs", "#c92a2a"),
                (5, "Et beaucoup sous la mer !", "#1971c2")])


# ================================================================ 2. pourquoi la lave est chaude (coupe)
CUT_LABELS = [(1, "Magma", 330, 930, "#e8590c"), (2, "Cheminée", 960, 640, "#9c36b5"),
              (3, "Cratère", 960, 230, "#1971c2"), (4, "Lave", 250, 400, "#c92a2a")]


def cut_actor(world, S, t, shift):
    # bulles de magma qui montent dans la cheminée
    t_up = S.cue(2) - 0.2
    rnd = random.Random(1)
    for i in range(8):
        k = ((t * 0.35 + i / 8) % 1.0)
        y = 870 - k * 600
        if t > t_up or y > 820:
            world.put(art.mini_star(30, LAVA3) if i % 2 else _blob(), 700 + 8 * math.sin(t * 3 + i), y,
                      rot=(t * 90 + i * 40) % 360)
    for i in range(6):   # bulles dans la poche de magma
        a = t * 0.8 + i
        world.put(_blob(), 700 + 220 * math.sin(a), 925 + 30 * math.sin(a * 1.7))
    # coulée de lave le long du cône
    t_lava = S.cue(4) - 0.1
    if t > t_lava:
        k = ease_out(prog(t, t_lava, 2.0))
        n = max(2, int(30 * k))
        pts = [(625 - 16 * j * k, 262 + 9.9 * j * k - 6 * abs(math.sin(j * 0.6))) for j in range(n)]
        world.put(_lava_line(tuple((round(x), round(y)) for x, y in pts)), W / 2, H / 2)
    for ci, txt, x, y, col in CUT_LABELS:
        t0 = S.cue(ci) - 0.1
        if t > t0:
            k = back_out(prog(t, t0, 0.5), 2.2)
            world.put(label(txt, 50, col), x, y, sc=max(0.05, k), alpha=1 - shift)


@lru_cache(None)
def _blob():
    p = Pen(60, 60)
    p.circ(30, 30, 20, LAVA3, LAVA2, 4)
    return p.done()


@lru_cache(None)
def _lava_line(pts):
    p = Pen(W, H, 1)
    p.stroke(list(pts), LAVA, 34, 26, OL, 4)
    return p.done()


q_hot = topic2("POURQUOI LA LAVE EST SI CHAUDE ?", [
    "Deuxième question : pourquoi la lave est-elle si chaude ? Pour comprendre, regardons à l'intérieur de Braise, comme si on le coupait en deux !",
    "Tout au fond, sous la terre, il fait tellement chaud que les roches fondent. Elles deviennent une pâte épaisse et orange : le magma.",
    "Le magma est plus léger que les roches autour de lui. Alors il monte, tout doucement, par un long tunnel : la cheminée.",
    "Il arrive en haut, dans un grand trou rond : le cratère.",
    "Et quand il sort dehors, il change de nom : on l'appelle la lave !",
    "La lave peut être plus de dix fois plus chaude que l'eau qui bout ! Alors on la regarde toujours de très, très loin.",
    "Et voici une chose étonnante : en refroidissant, la lave devient de la roche dure. Et certaines pierres de volcan, comme la pierre ponce, sont pleines de petits trous… et flottent sur l'eau !",
], bg_cut, cut_actor, lab_bg="#c92a2a", chips_x=1440, chips_y0=330,
    chip_items=[(5, "Jusqu'à 1 200 °C !", "#e03131")],
    fact=(6, "En refroidissant, la lave devient de la roche. La pierre ponce, une pierre de volcan pleine de petits trous, flotte sur l'eau !"))

# ================================================================ 3. île
q_island = talk2("COMMENT UN VOLCAN FAIT UNE ÎLE ?", [
    ("mini", "Troisième question : comment un volcan peut-il fabriquer une île ? Nous voici au milieu de l'océan, sur des rochers tout noirs…"),
    ("galapa", "Atchoum ! Oh, pardon ! Bonjour, je suis Galapa, l'iguane marin des îles Galápagos !"),
    ("galapa", "Mes îles sont nées grâce à des volcans, sous la mer. Couche après couche, la lave a refroidi et s'est empilée… jusqu'à sortir de l'eau. Et hop, une île !"),
    ("mini", "Les îles d'Hawaï aussi sont nées comme ça ! Mais dis-moi, Galapa, pourquoi tu éternues ?"),
    ("galapa", "Je suis le seul lézard du monde qui va nager dans la mer ! Je plonge pour manger des algues. Mais j'avale beaucoup de sel… alors je le rejette en éternuant. Atchoum !"),
    ("galapa", "Après ma baignade, j'ai un peu froid. Alors je m'allonge sur les rochers noirs, au soleil, pour me réchauffer. Ahhh…"),
], bg_island, {
    "galapa": who("galapa", x=560, y=990, sc=0.95),
}, extras=island_fx, lab_bg="#0b7285", chips_x=1380, chips_y0=330,
    chip_items=[(2, "Des îles nées de volcans", "#e8590c"), (4, "Le seul lézard nageur de la mer", "#0b7285"),
                (5, "Bain de soleil sur la roche", "#f08c00")])

# ================================================================ 4. bain chaud des macaques
q_bath = talk2("POURQUOI CE SINGE PREND UN BAIN CHAUD ?", [
    ("mini", "Brrr ! Quatrième question… Nous voici au Japon, dans la montagne, en plein hiver. Il neige ! Mais… quelqu'un se baigne ?"),
    ("kiko", "Ahhh, que c'est bon ! Bonjour ! Je suis Kiko, le macaque du Japon. Tu as vu ma frimousse toute rouge ?"),
    ("mini", "Mais pourquoi l'eau est-elle chaude, alors qu'il neige partout ?"),
    ("kiko", "Grâce aux volcans ! Sous la montagne, la terre est très chaude. Elle chauffe l'eau de pluie, qui ressort en source chaude."),
    ("kiko", "L'hiver, avec ma famille, on vient s'y baigner pour se réchauffer. Et ça nous rend tout calmes et détendus !"),
    ("kiko", "Regarde : j'ai de la neige sur la tête… mais le reste de mon corps est bien au chaud !"),
    ("mini", "Quelle bonne idée ! Et tout à l'heure, reste bien avec nous : il y aura le grand quiz des volcans !"),
], bg_onsen, {
    "kiko": who("kiko", fn=KIKO_BAIN, x=700, y=1000, sc=0.8),
}, extras=onsen_fx, lab_bg="#c2255c", chips_x=1440, chips_y0=330,
    chip_items=[(3, "Eau chauffée par le volcan", "#e03131"), (4, "Un bain pour se réchauffer", "#1971c2")])

# ================================================================ 5. maléo
q_egg = talk2("POURQUOI MALOU ENTERRE SON ŒUF ?", [
    ("mini", "Cinquième question… Direction une grande île d'Indonésie, Sulawesi. Regarde cet oiseau qui creuse dans le sable !"),
    ("malou", "Bonjour ! Je suis Malou, le maléo. Tu as vu mon petit casque noir sur la tête ?"),
    ("malou", "Je creuse un trou dans le sable tiède, je pose mon œuf tout au fond… et je le recouvre bien."),
    ("mini", "Mais tu ne le couves pas, comme une poule ?"),
    ("malou", "Non ! Ici, le sol est chauffé par le soleil, ou par la chaleur du volcan qui monte d'en dessous. C'est le sable qui garde mon œuf au chaud !"),
    ("malou", "Et mon œuf est énorme : environ cinq fois plus gros qu'un œuf de poule !"),
    ("malou", "Quand mon petit sort de l'œuf, il remonte tout seul à travers le sable… et il sait déjà voler !"),
], bg_sand, {
    "malou": who("malou", x=520, y=1010, sc=0.85),
}, extras=sand_fx, lab_bg="#5f3dc4", chips_x=1390, chips_y0=330,
    chip_items=[(2, "L'œuf dans le sable tiède", "#e8590c"), (4, "Chauffé par le volcan", "#c92a2a")])

# ================================================================ 6. plantes
q_plants = talk2("POURQUOI LES PLANTES AIMENT LES VOLCANS ?", [
    ("mini", "Sixième question : pourquoi les plantes adorent-elles pousser près des volcans ? Tiens, je connais quelqu'un qui va nous répondre !"),
    ("pousse", "Coucou Mini ! C'est moi, Pousse, la petite plante ! Ici, au pied de Braise, je pousse super bien !"),
    ("braise", "Quand je me réveille, je lâche parfois de la cendre : une poussière grise, très fine. Elle retombe sur le sol tout autour de moi."),
    ("pousse", "Avec le temps, cette cendre devient une terre pleine de minéraux. Pour nous, les plantes, c'est comme des vitamines !"),
    ("mini", "C'est pour ça que, près de certains volcans, on fait pousser des fruits, des légumes, du café ou de la vigne."),
    ("pousse", "Miam ! Merci, Braise !"),
    ("braise", "Avec plaisir ! Je suis un volcan… jardinier !"),
], bg_fields, {
    "pousse": who("pousse", x=430, y=1030, sc=0.85),
    "braise": who("braise", x=900, y=760, sc=0.5),
}, extras=fields_fx, lab_bg="#2b8a3e", chips_x=1420, chips_y0=330,
    chip_items=[(2, "La cendre volcanique", "#495057"), (3, "Des minéraux = des vitamines", "#2b8a3e"),
                (4, "Fruits, légumes, café…", "#e67700")])

# ================================================================ 7. Mars
q_mars = talk2("Y A-T-IL DES VOLCANS AILLEURS ?", [
    ("mini", "Septième question : y a-t-il des volcans ailleurs que sur la Terre ? Allons voir dans l'espace ! Bonjour, Marcel !"),
    ("marcel", "Salut les enfants ! C'est moi, Marcel, la planète Mars ! Et chez moi, il y a le plus grand volcan connu de tout le système solaire !"),
    ("marcel", "Il s'appelle Olympus Mons. Il est environ deux fois et demie plus haut que l'Everest, la plus haute montagne de la Terre !"),
    ("mini", "Waouh ! Et il crache encore de la lave ?"),
    ("marcel", "Non, il dort depuis très, très longtemps. Mais sur Io, une petite lune de Jupiter, il y a des centaines de volcans bien réveillés !"),
    ("mini", "Alors les volcans, on en trouve aussi ailleurs dans l'espace !"),
], lambda: bg_space(2), {
    "marcel": who("marcel", x=400, y=900, sc=1.15),
}, extras=mars_fx, lab_bg="#c92a2a", chips_x=1420, chips_y0=330,
    chip_items=[(1, "Le plus grand volcan connu", "#c92a2a"), (4, "Io : des centaines de volcans", "#f08c00")])

# ================================================================ 8. surveiller
q_watch = talk2("QUI SURVEILLE LES VOLCANS ?", [
    ("mini", "Dernière grande question : comment sait-on qu'un volcan va se réveiller ?"),
    ("braise", "Grâce aux volcanologues ! Ce sont des scientifiques qui étudient les volcans. Ils me surveillent jour et nuit avec leurs appareils."),
    ("braise", "Avant de me réveiller, je tremble un tout petit peu, je gonfle légèrement, et je souffle plus de gaz. Leurs appareils le sentent tout de suite !"),
    ("mini", "Alors ils préviennent les habitants, pour que tout le monde reste bien à l'abri, loin du volcan."),
    ("braise", "Et toi, souviens-toi : on ne s'approche jamais d'un volcan tout seul. Ce sont les volcanologues qui savent ce qu'il faut faire !"),
    ("braise", "Grâce à eux, tout le monde est en sécurité. Et moi, je peux faire la sieste tranquille !"),
], lambda: bg_volcano(2), {
    "braise": who("braise", x=560, y=1030, sc=1.0),
}, extras=watch_fx, lab_bg="#1971c2", chips_x=1390, chips_y0=280,
    chip_items=[(1, "Volcanologue = scientifique", "#1971c2"), (3, "On prévient les habitants", "#2b8a3e")])

# ================================================================ 9. récap
q_recap = talk2("RÉCAPITULONS !", [
    ("mini", "Récapitulons avec tous nos amis !"),
    ("braise", "Sous la terre, la roche fondue s'appelle le magma. Quand elle sort, c'est la lave."),
    ("galapa", "Les volcans peuvent fabriquer des îles, comme mes îles Galápagos !"),
    ("kiko", "Ils chauffent l'eau des sources chaudes, pour mes bains d'hiver."),
    ("malou", "Et leur chaleur garde mon œuf bien au chaud dans le sable !"),
    ("mini", "Bravo ! Et maintenant… place au quiz !"),
], lambda: bg_volcano(1), {
    "braise": who("braise", x=1170, y=930, sc=0.5),
    "galapa": who("galapa", x=300, y=1020, sc=0.48),
    "kiko": who("kiko", x=760, y=1020, sc=0.42),
    "malou": who("malou", x=1610, y=1020, sc=0.45, flip=True),
}, extras=sunset_fx, lab_bg="#e67700", mini_pos=(W - 150, 220))

# ================================================================ quiz
q1 = quiz2(1, "Sous la terre, la roche fondue s'appelle…", ["Le magma", "Le sable", "La neige"], 0, [
    "Question numéro un ! Sous la terre, la roche fondue s'appelle… le magma, le sable, ou la neige ?",
    "Le magma ! Et quand il sort du volcan, il devient la lave.",
])
q2 = quiz2(2, "Qui éternue le sel de la mer ?", ["Le macaque", "L'iguane marin", "Le maléo"], 1, [
    "Question numéro deux ! Qui éternue pour rejeter le sel de la mer ? Le macaque, l'iguane marin, ou le maléo ?",
    "L'iguane marin ! Galapa avale de l'eau salée en mangeant ses algues… alors, atchoum !",
])
q3 = quiz2(3, "Où est le plus grand volcan connu ?", ["Sur la Lune", "Sur Mars", "Au pôle Nord"], 1, [
    "Dernière question ! Où se trouve le plus grand volcan connu ? Sur la Lune, sur Mars, ou au pôle Nord ?",
    "Sur Mars ! C'est Olympus Mons, le volcan géant de Marcel.",
])

s_out = outro2([
    "Bravo ! Les volcans n'ont plus de secrets pour toi.",
    "Braise, Galapa, Kiko et Malou te font un grand coucou ! Et toi, quel ami des volcans as-tu préféré ?",
    "On se retrouve très vite sur MiniWonder, pour une nouvelle grande question !",
], lambda: bg_volcano(1), parade=[(lambda b: iguane(b), 0.34), (lambda b: macaque(b), 0.34),
                                  (lambda b: braise(b), 0.42), (lambda b: maleo(b), 0.36)], extras=recap_fx)

SCENES = [s_intro, q_what, q_hot, q_island, q_bath, q_egg, q_plants, q_mars, q_watch, q_recap, q1, q2, q3, s_out]

STYLE = 3  # len(published.videos) % 4 = 11 % 4
NAME = "MiniWonder_12_Les_volcans"
OUT = "/home/claude/mw/out/volcans"


def render_part(part, nparts):
    """Rendu parallèle : chaque processus rend une partie des scènes (mêmes temps de départ)."""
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
