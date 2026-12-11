"""Épisode 26 (grand-quiz) : Les records des animaux — 11 questions ; après chaque réponse, le champion du record
vient parler avec Mini : Bleuette la baleine bleue, Rapido le guépard, Zaza la girafe, Flèche le faucon pèlerin,
Dodie l'autruche, Zéphyr le colibri, Mollo le paresseux, Bouboule le bousier, Ella l'éléphante,
Mamie Galette la tortue géante et Boussole la sterne arctique. Décor fil rouge : le stade des records (médailles)."""
import math, random
from functools import lru_cache
from PIL import Image, ImageDraw
from kit2 import *
import kit2
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep07_ocean import baleine
from ep16_insectes import bousier
from ep23_coeur import colibri
from ep22_ferme import _sky_ground, _flowers

OL = "#3a2e2a"
N_Q = 11


def _beak(p, x, y, L, h, state, col="#ffa94d", dark="#6b2333"):
    """Bec tourné vers la droite, base en (x, y)."""
    if state == "open":
        p.poly([(x, y - h), (x + L, y - h * 0.15), (x, y - h * 0.05)], col, OL, 3)
        p.poly([(x, y + h * 0.35), (x + L * 0.85, y + h * 0.75), (x, y + h)], col, OL, 3)
        p.poly([(x + 2, y - h * 0.02), (x + L * 0.7, y + h * 0.1), (x + L * 0.6, y + h * 0.55), (x + 2, y + h * 0.35)], dark)
    else:
        p.poly([(x, y - h), (x + L, y + h * 0.1), (x, y + h)], col, OL, 3)
        p.line([(x + 4, y + h * 0.05), (x + L * 0.75, y + h * 0.1)], OL, 3)


# ================================================================ personnages
@lru_cache(None)
def guepard(blink=False, mouth_state="smile"):
    """Rapido le guépard : pelage doré à pois noirs, longues pattes, larmes noires sous les yeux."""
    p = Pen(760, 560)
    coat, coatd, belly = "#f5c04a", "#e0a630", "#fff1cc"
    cx, cy, rx, ry = 320, 300, 200, 82
    bot = 545
    tail = bezier((cx - rx + 15, cy - 20), (cx - rx - 90, cy - 10), (cx - rx - 110, cy + 120), (cx - rx - 60, cy + 170), 30)
    p.stroke(tail, coat, 22, 14, OL, 4)
    for k in (12, 18, 24):
        x, y = tail[k]
        p.circ(x, y, 9, "#2b2b2b")
    p.circ(tail[-1][0], tail[-1][1], 11, "#ffffff", OL, 2)
    for x in (cx - rx * 0.72, cx - rx * 0.32):
        p.rect(x - 18, cy, x + 18, bot, 16, coatd, OL, 4)
    p.ell(cx, cy, rx, ry, coat, OL, 5)
    p.ell(cx + 10, cy + ry * 0.5, rx * 0.7, ry * 0.35, belly)
    rnd = random.Random(7)
    for _ in range(26):
        a, r = rnd.uniform(0, 2 * math.pi), rnd.uniform(0, 0.8)
        x, y = cx + rx * r * math.cos(a), cy + ry * r * math.sin(a) * 0.9
        p.circ(x, y, rnd.uniform(7, 11), "#2b2b2b")
    p.ell(cx, cy, rx, ry, None, OL, 5)
    for x in (cx + rx * 0.38, cx + rx * 0.75):
        p.rect(x - 18, cy + 10, x + 18, bot, 16, coat, OL, 4)
        p.circ(x - 2, bot - 40, 6, "#2b2b2b")
    hx, hy = cx + rx + 40, cy - 105
    p.poly([(cx + rx * 0.6, cy - 50), (hx - 40, hy + 20), (hx + 10, hy + 60), (cx + rx * 0.95, cy + 10)], coat, OL, 5)
    p.ell(cx + rx * 0.75, cy - 15, 60, 50, coat)
    for sd in (-1, 1):
        p.circ(hx + sd * 55, hy - 62, 26, coat, OL, 4)
        p.circ(hx + sd * 55, hy - 60, 13, "#2b2b2b")
    p.circ(hx, hy, 82, coat, OL, 5)
    p.ell(hx, hy + 40, 46, 30, belly)
    for sd in (-1, 1):   # les « larmes » noires
        p.stroke([(hx + sd * 44, hy - 8), (hx + sd * 46, hy + 18), (hx + sd * 40, hy + 40)], "#2b2b2b", 5, 3)
    p.poly([(hx - 12, hy + 22), (hx + 12, hy + 22), (hx, hy + 34)], "#5c3d2e")
    art.mouth(p, hx, hy + 52, 15, mouth_state)
    eye(p, hx - 30, hy - 18, 15, closed=blink)
    eye(p, hx + 30, hy - 18, 15, closed=blink)
    cheek(p, hx - 58, hy + 22, 11)
    cheek(p, hx + 58, hy + 22, 11)
    return p.done()


@lru_cache(None)
def faucon(blink=False, mouth_state="smile"):
    """Flèche le faucon pèlerin : dos gris ardoise, casque sombre, poitrine claire rayée, pattes jaunes."""
    p = Pen(460, 600)
    slate, slated, chest = "#5c6f8a", "#3d4c63", "#fbf3e4"
    p.poly([(170, 430), (110, 570), (200, 545), (240, 440)], slated, OL, 4)   # queue
    for x in (205, 265):
        p.stroke([(x, 470), (x, 545)], "#fcc419", 12, 10, OL, 3)
        for d in (-20, 0, 20):
            p.stroke([(x, 545), (x + d, 568)], "#fcc419", 8, 6)
    p.ell(235, 360, 125, 150, slate, OL, 5)
    p.ell(255, 385, 82, 115, chest)
    for k in range(5):
        y = 320 + k * 30
        for j in range(3):
            p.arc(215 + j * 35, y, 10, 6, 20, 160, "#7b8794", 3)
    p.poly(rot_ell(175, 380, 70, 150, 10), slated, OL, 4)   # aile pliée
    for k in range(3):
        p.arc(175, 330 + k * 50, 40, 18, 20, 160, "#8796ab", 4)
    hx, hy = 265, 175
    p.circ(hx, hy, 90, chest, OL, 5)
    p.poly([(hx - 92, hy + 10), (hx - 80, hy - 60), (hx - 20, hy - 92), (hx + 55, hy - 78), (hx + 90, hy - 20),
            (hx + 45, hy - 30), (hx + 22, hy + 10), (hx + 10, hy + 70), (hx - 20, hy + 85), (hx - 60, hy + 60)], slated)
    p.circ(hx, hy, 90, None, OL, 5)
    p.circ(hx + 40, hy - 10, 30, chest)
    eye(p, hx + 38, hy - 12, 18, closed=blink)
    p.circ(hx + 38, hy - 12, 24, None, "#fcc419", 5) if not blink else None
    cheek(p, hx + 52, hy + 30, 11)
    _beak(p, hx + 70, hy + 22, 48, 18, mouth_state, "#fcc419")
    return p.done()


@lru_cache(None)
def autruche(blink=False, mouth_state="smile"):
    """Dodie l'autruche : gros corps noir, plumes blanches, long cou rose, cils."""
    p = Pen(560, 900)
    neckc, legc = "#f2b8a8", "#e8a092"
    for x, d in ((215, -1), (300, 1)):
        p.stroke([(x, 560), (x + d * 10, 700), (x, 860)], legc, 30, 18, OL, 4)
        p.ell(x + 22, 868, 34, 14, legc, OL, 3)
    for k, (dx, dy, a) in enumerate(((-150, -40, -40), (-170, 10, -15), (-150, 60, 10))):   # plumes blanches
        p.poly(rot_ell(250 + dx, 470 + dy, 70, 34, a), "#ffffff", OL, 4)
    p.ell(250, 470, 175, 120, "#2f2b33", OL, 5)
    for k in range(4):
        p.arc(220 + k * 30, 450, 35, 25, 200, 340, "#4a4452", 5)
    p.poly(rot_ell(230, 450, 95, 45, -8), "#f8f9fa", OL, 4)   # aile
    neck = bezier((330, 380), (350, 270), (400, 220), (395, 120), 30)
    p.stroke(neck, neckc, 46, 34, OL, 4)
    hx, hy = 395, 105
    p.circ(hx, hy, 62, neckc, OL, 5)
    for k in range(4):
        p.ell(hx - 25 + k * 16, hy - 62, 6, 14, "#5c5560")
    eye(p, hx + 10, hy - 10, 20, closed=blink)
    if not blink:
        for k in range(3):
            p.line([(hx - 6 + k * 12, hy - 32), (hx - 10 + k * 14, hy - 44)], OL, 4)
    cheek(p, hx + 30, hy + 22, 11)
    _beak(p, hx + 45, hy + 12, 50, 17, mouth_state, "#f4c38a")
    return p.done()


@lru_cache(None)
def oeuf_autruche():
    p = Pen(260, 300)
    p.ell(130, 160, 112, 132, "#fff4dc", OL, 5)
    p.ell(95, 105, 26, 42, (255, 255, 255, 200))
    rnd = random.Random(4)
    for _ in range(16):
        p.circ(rnd.uniform(50, 210), rnd.uniform(70, 260), 3, "#e8d6b0")
    return p.done()


@lru_cache(None)
def oeuf_poule():
    p = Pen(80, 100)
    p.ell(40, 52, 32, 42, "#f1d3b3", OL, 4)
    return p.done()


@lru_cache(None)
def paresseux(blink=False, mouth_state="smile"):
    """Mollo le paresseux, suspendu à sa branche : fourrure beige, masque clair, bandes sombres aux yeux, algues vertes."""
    p = Pen(620, 640)
    fur, furd, face = "#b59a78", "#8f7558", "#f3e6cf"
    p.rect(0, 40, 620, 82, 20, "#8a5a33", OL, 4)   # la branche
    for x, y in ((80, 30), (520, 34)):
        p.poly(rot_ell(x, y, 46, 18, -20), "#51cf66", OL, 3)
    for sx, ex in ((-1, 210), (1, 410)):   # bras levés
        p.stroke([(310 + sx * 70, 300), (ex, 120), (ex, 70)], furd, 52, 40, OL, 4)
        for d in (-14, 0, 14):
            p.stroke([(ex + d, 90), (ex + d + 10, 46), (ex + d - 4, 36)], "#5c4a3a", 8, 6)
    p.ell(310, 400, 150, 175, fur, OL, 5)
    rnd = random.Random(9)
    for _ in range(14):   # algues vertes
        a, r = rnd.uniform(0, 2 * math.pi), rnd.uniform(0.2, 0.85)
        p.ell(310 + 140 * r * math.cos(a), 420 + 160 * r * math.sin(a), 13, 8, (105, 190, 110, 190))
    for x in (250, 370):   # pattes arrière
        p.ell(x, 565, 40, 50, furd, OL, 4)
    hx, hy = 310, 300
    p.circ(hx, hy, 110, fur, OL, 5)
    p.ell(hx, hy + 12, 88, 74, face)
    for sd in (-1, 1):   # bandes sombres autour des yeux
        p.poly(rot_ell(hx + sd * 40, hy, 40, 18, sd * 12), "#5c4a3a")
    eye(p, hx - 40, hy - 2, 15, closed=blink)
    eye(p, hx + 40, hy - 2, 15, closed=blink)
    p.ell(hx, hy + 30, 16, 11, "#3a2e2a")
    art.mouth(p, hx, hy + 56, 16, mouth_state)
    cheek(p, hx - 66, hy + 40, 12)
    cheek(p, hx + 66, hy + 40, 12)
    return p.done()


@lru_cache(None)
def tortue_geante(blink=False, mouth_state="smile"):
    """Mamie Galette la tortue géante : grosse carapace en dôme, peau grise ridée, petites lunettes rondes."""
    p = Pen(760, 470)
    skin, skind = "#a39d93", "#857f76"
    for x in (170, 300, 430, 520):
        p.rect(x - 38, 300, x + 38, 455, 30, skind if x in (170, 430) else skin, OL, 4)
        for k in range(3):
            p.ell(x - 20 + k * 20, 448, 8, 6, "#f1ece2")
    p.poly([(120, 300), (70, 330), (130, 340)], skin, OL, 3)
    pts = [(340 + 270 * math.cos(a), 320 - 250 * math.sin(a)) for a in [i * math.pi / 30 for i in range(31)]]
    p.poly(pts, "#7a5a3a", OL, 6)
    p.rect(70, 300, 610, 350, 22, "#c9a26b", OL, 5)
    for cxp, cyp, r in ((340, 170, 62), (215, 230, 52), (465, 230, 52), (275, 110, 40), (405, 110, 40), (130, 295, 26), (550, 295, 26)):
        hexp = [(cxp + r * math.cos(k * math.pi / 3), cyp + r * 0.8 * math.sin(k * math.pi / 3)) for k in range(6)]
        p.poly(hexp, "#9c7448", "#5c4128", 4)
    neck = bezier((560, 300), (620, 280), (630, 230), (640, 200), 20)
    p.stroke(neck, skin, 70, 60, OL, 4)
    for k in range(3):
        p.arc(605 + k * 10, 270 - k * 25, 28, 8, 200, 340, skind, 3)
    hx, hy = 660, 175
    p.ell(hx, hy, 88, 70, skin, OL, 5)
    for sd in (-1, 1):   # lunettes
        p.circ(hx - 10 + sd * 32, hy - 18, 26, (255, 255, 255, 90), OL, 5)
        eye(p, hx - 10 + sd * 32, hy - 18, 13, closed=blink)
    p.line([(hx - 16, hy - 20), (hx - 4, hy - 20)], OL, 5)
    cheek(p, hx + 40, hy + 22, 12)
    art.mouth(p, hx + 10, hy + 38, 18, mouth_state)
    return p.done()


@lru_cache(None)
def sterne(blink=False, mouth_state="smile"):
    """Boussole la sterne arctique : blanche, calotte noire, ailes gris perle, bec et pattes rouge orangé, queue fourchue."""
    p = Pen(620, 520)
    red = "#f0502b"
    for x in (270, 320):
        p.stroke([(x, 400), (x, 470)], red, 10, 8, OL, 3)
        p.poly([(x - 22, 488), (x, 466), (x + 22, 488)], red, OL, 3)
    p.poly([(170, 330), (20, 400), (120, 345), (30, 300), (175, 300)], "#f1f3f5", OL, 4)   # queue fourchue
    p.poly(rot_ell(300, 210, 200, 40, -35), "#c5ced8", OL, 4)   # aile levée arrière
    p.ell(290, 340, 150, 80, "#ffffff", OL, 5)
    p.poly(rot_ell(250, 320, 130, 36, -10), "#c5ced8", OL, 4)   # aile avant
    for k in range(3):
        p.line([(140 + k * 16, 320 + k * 4), (125 + k * 16, 340 + k * 4)], "#9aa6b2", 3)
    hx, hy = 420, 230
    p.circ(hx, hy, 72, "#ffffff", OL, 5)
    p.poly([(hx - 74, hy - 5), (hx - 55, hy - 52), (hx, hy - 74), (hx + 55, hy - 50), (hx + 70, hy - 16), (hx + 20, hy - 22),
            (hx - 10, hy + 4), (hx - 60, hy + 22)], "#2b2b33")
    p.circ(hx, hy, 72, None, OL, 5)
    p.circ(hx + 28, hy - 6, 22, "#ffffff")
    eye(p, hx + 28, hy - 6, 15, closed=blink)
    cheek(p, hx + 30, hy + 30, 11)
    _beak(p, hx + 62, hy + 18, 72, 15, mouth_state, red)
    return p.done()


@lru_cache(None)
def medaille(size=170):
    p = Pen(size, int(size * 1.4), 2)
    s = size
    p.poly([(s * 0.25, 0), (s * 0.45, 0), (s * 0.58, s * 0.6), (s * 0.4, s * 0.6)], "#4dabf7", OL, 3)
    p.poly([(s * 0.75, 0), (s * 0.55, 0), (s * 0.42, s * 0.6), (s * 0.6, s * 0.6)], "#ff6b81", OL, 3)
    p.circ(s * 0.5, s * 0.92, s * 0.4, "#ffd43b", OL, 4)
    p.circ(s * 0.5, s * 0.92, s * 0.3, "#fab005")
    p.img.alpha_composite(art.mini_star(int(s * 0.42), "#fff3bf"), (int(s * 0.29), int(s * 0.71)))
    return p.done()


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


CLOCK = {"t": 0.0}
RAPIDO, FLECHE, DODIE, MOLLO, GALETTE, BOUSSOLE = map(F_, (guepard, faucon, autruche, paresseux, tortue_geante, sterne))
BLEUETTE, BOUBOULE = F_(baleine), F_(bousier)
ZAZA, ELLA = F_(art.giraffe), F_(art.elephant)
ZEPHYR = lambda b=False, m="smile": colibri(b, m, int(CLOCK["t"] * 24) % 2)

CAST = {
    "bleuette": dict(fn=BLEUETTE, voice="grave", name="Bleuette la baleine bleue", tag="#1971c2"),
    "rapido": dict(fn=RAPIDO, voice=(0.98, 1.1), name="Rapido le guépard", tag="#e67700"),
    "zaza": dict(fn=ZAZA, voice=(1.04, 1.04), name="Zaza la girafe", tag="#f08c00"),
    "fleche": dict(fn=FLECHE, voice=(1.02, 1.0), name="Flèche le faucon pèlerin", tag="#3d4c63"),
    "dodie": dict(fn=DODIE, voice=(1.04, 1.14), name="Dodie l'autruche", tag="#d6336c"),
    "zephyr": dict(fn=ZEPHYR, voice=(0.9, 1.42), name="Zéphyr le colibri", tag="#0ca678"),
    "mollo": dict(fn=MOLLO, voice="lent", name="Mollo le paresseux", tag="#8f7558"),
    "bouboule": dict(fn=BOUBOULE, voice=(1.08, 0.93), name="Bouboule le bousier", tag="#364fc7"),
    "ella": dict(fn=ELLA, voice="doux", name="Ella l'éléphante", tag="#845ef7"),
    "galette": dict(fn=GALETTE, voice=(1.28, 0.88), name="Mamie Galette la tortue géante", tag="#5c940d"),
    "boussole": dict(fn=BOUSSOLE, voice=(1.0, 1.16), name="Boussole la sterne arctique", tag="#e8590c"),
}


def who(key, **k):
    d = dict(CAST[key])
    d.update(k)
    return d


# ================================================================ décors
@lru_cache(None)
def bg_stade(v=0):
    """Le stade des records : piste rouge, gradins colorés, fanions, podium."""
    img = to_img(vgrad("#5fb4ff", "#dff1ff") if v == 0 else vgrad("#ff9f6e", "#ffe4a8"))
    p = Pen(W, H, 2)
    cols = ["#ff6b81", "#ffd43b", "#4dabf7", "#51cf66", "#845ef7", "#ff922b"]
    for r in range(4):   # gradins
        y = 330 + r * 70
        p.rect(0, y, W, y + 70, 0, ["#e9ecef", "#dee2e6", "#ced4da", "#c3c9cf"][r])
        rnd = random.Random(r)
        for x in range(20, W, 46):
            p.circ(x + rnd.uniform(-6, 6), y + 26, 15, rnd.choice(cols))
    p.line([(0, 330), (W, 330)], OL, 5)
    for k in range(13):   # fanions
        x = 40 + k * 155
        p.poly([(x, 120), (x + 120, 150), (x + 60, 230)], cols[k % 6], OL, 3)
    p.stroke([(0, 110), (W / 2, 160), (W, 110)], OL, 4)
    p.rect(0, 610, W, 700, 0, "#8ce99a")
    p.rect(0, 700, W, H, 0, "#e8590c")   # piste
    for y in (760, 840, 920, 1000):
        p.line([(0, y), (W, y)], "#ffffff", 5)
    for x in range(60, W, 300):
        p.rect(x, 735, x + 18, 1080, 0, (255, 255, 255, 60))
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def podium():
    p = Pen(780, 330, 2)
    for x, h, col, n in ((260, 250, "#ffd43b", "1"), (0, 170, "#ced4da", "2"), (520, 120, "#e8a26a", "3")):
        p.rect(x, 330 - h, x + 260, 330, 10, col, OL, 5)
        p.text((x + 130, 330 - h + 70), n, "Fredoka-Bold.ttf", 90, "#ffffff", stroke=6, sfill=OL)
    return p.done()


@lru_cache(None)
def bg_ocean():
    img = to_img(vgrad("#5ac8fa", "#0b4f8a"))
    p = Pen(W, H, 2)
    for k in range(7):   # rayons de lumière
        x = 150 + k * 280
        p.poly([(x, 0), (x + 120, 0), (x + 300, H), (x + 160, H)], (255, 255, 255, 22))
    p.poly([(0, 980), (300, 940), (700, 990), (1100, 950), (1500, 1000), (W, 960), (W, H), (0, H)], "#e7c98f", OL, 4)
    for x in (120, 1500, 1750):
        for k in range(4):
            p.stroke(bezier((x + k * 22, 990), (x + k * 22 - 20, 900), (x + k * 22 + 20, 850), (x + k * 22, 780 + k * 20), 20),
                     "#2f9e44", 12, 6)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_plaine():
    """La savane dorée : acacias, herbes hautes."""
    img, p = _sky_ground("#ffd8a8", "#fff4e0", 780, "#e9c46a", ["#f4d58d", "#ecca72"], 61, sun_xy=(1500, 90))
    for x, s in ((300, 1.0), (1650, 0.8)):
        p.rect(x - 14 * s, 780 - 260 * s, x + 14 * s, 790, 6, "#7a5230", OL, 3)
        p.ell(x, 780 - 280 * s, 190 * s, 50 * s, "#6a994e", OL, 4)
        p.ell(x - 60 * s, 780 - 310 * s, 110 * s, 34 * s, "#7fb069", OL, 3)
    rnd = random.Random(5)
    for _ in range(120):
        x, y = rnd.uniform(0, W), rnd.uniform(820, H)
        p.stroke([(x, y), (x + rnd.uniform(-10, 10), y - rnd.uniform(30, 60))], "#c9a227", 5, 2)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_falaise():
    """Haute falaise au bord de la mer, ciel immense."""
    img = to_img(vgrad("#4dabf7", "#e7f5ff"))
    p = Pen(W, H, 2)
    p.rect(0, 860, W, H, 0, "#339af0")
    for k in range(10):
        p.arc(1000 + k * 90, 900 + (k % 3) * 40, 34, 8, 200, 340, (255, 255, 255, 200), 4)
    p.poly([(0, 660), (240, 645), (520, 670), (760, 700), (820, 860), (900, H), (0, H)], "#a9846a", OL, 5)
    p.poly([(0, 660), (240, 645), (520, 670), (760, 700), (770, 725), (0, 705)], "#74b816", OL, 4)
    for y in (800, 920, 1020):
        p.line([(40, y), (600 + (y - 800) * 0.4, y + 20)], "#8c6b52", 5)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_jungle():
    """Forêt tropicale : grands troncs, lianes, feuilles géantes."""
    img = to_img(vgrad("#b2f2bb", "#2b8a3e"))
    p = Pen(W, H, 2)
    for x, w in ((140, 90), (720, 70), (1300, 110), (1780, 80)):
        p.rect(x - w / 2, 0, x + w / 2, H, 20, "#6b4a2b", OL, 4)
    for k in range(9):
        x = 60 + k * 230
        p.stroke(bezier((x, 0), (x + 60, 200), (x - 40, 380), (x + 20, 520 + (k % 3) * 90), 30), "#2f9e44", 10, 8)
    rnd = random.Random(11)
    for _ in range(40):
        x, y = rnd.uniform(0, W), rnd.uniform(850, H + 40)
        p.poly(rot_ell(x, y, rnd.uniform(70, 120), 34, rnd.uniform(-60, 60)), rnd.choice(["#37b24d", "#2f9e44", "#51cf66"]), OL, 3)
    for _ in range(18):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 160)
        p.poly(rot_ell(x, y, rnd.uniform(80, 130), 38, rnd.uniform(-40, 40)), rnd.choice(["#2b8a3e", "#37b24d"]), OL, 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_prairie_soir():
    img, p = _sky_ground("#845ef7", "#ffc078", 800, "#5c940d", ["#74b816", "#66a80f"], 71, sun_xy=(1450, 520))
    _flowers(p, 30, 860, H - 10, 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_ile():
    """Île tropicale : sable, palmier, mer turquoise."""
    img = to_img(vgrad("#66d9e8", "#e3fafc"))
    p = Pen(W, H, 2)
    p.rect(0, 620, W, 820, 0, "#22b8cf")
    for k in range(12):
        p.arc(80 + k * 160, 680 + (k % 3) * 40, 36, 8, 200, 340, (255, 255, 255, 200), 4)
    p.poly([(0, 800), (500, 760), (1100, 790), (W, 760), (W, H), (0, H)], "#ffe8a3", OL, 4)
    p.stroke(bezier((1650, 1000), (1620, 800), (1560, 650), (1600, 420), 30), "#8a5a33", 44, 30, OL, 4)
    for a in range(6):
        ang = -math.pi / 2 + (a - 2.5) * 0.55
        p.stroke(bezier((1600, 420), (1600 + 120 * math.cos(ang), 420 + 80 * math.sin(ang) - 40),
                        (1600 + 220 * math.cos(ang), 440 + 120 * math.sin(ang)), n=16), "#40c057", 34, 10, OL, 3)
    for x, y in ((300, 950), (900, 1010), (1200, 900)):
        p.ell(x, y, 22, 14, "#ffc9c9", OL, 2)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_glaces():
    """Mer froide et icebergs : la sterne vole du nord au sud."""
    img = to_img(vgrad("#a5d8ff", "#f8f9fa"))
    p = Pen(W, H, 2)
    p.rect(0, 720, W, H, 0, "#1c7ed6")
    for x, y, w, h in ((1200, 720, 300, 260), (1650, 720, 420, 330), (200, 720, 260, 180)):
        p.poly([(x - w / 2, y), (x - w * 0.2, y - h), (x + w * 0.1, y - h * 0.8), (x + w / 2, y)], "#ffffff", OL, 4)
        p.poly([(x - w * 0.2, y - h), (x + w * 0.1, y - h * 0.8), (x, y)], "#d0ebff")
    for k in range(14):
        p.arc(60 + k * 140, 800 + (k % 3) * 70, 36, 8, 200, 340, (255, 255, 255, 180), 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_quiz_records():
    img = to_img(radial("#ffe066", "#e8590c", r=1300))
    p = Pen(W, H, 2)
    rnd = random.Random(26)
    for _ in range(40):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        if 280 < x < 1640 and 160 < y < 1000:
            continue
        p.circ(x, y, rnd.uniform(14, 26), (255, 255, 255, 70))
    img.alpha_composite(p.done())
    for x, y in ((110, 150), (1810, 150), (1810, 930)):
        img.alpha_composite(medaille(120), (x - 60, y - 84))
    return img.convert("RGB")


kit2.bg_quiz = bg_quiz_records


# ================================================================ effets
def medal_fx(F, S, t):
    """Médaille d'or du record, en haut à droite, qui tombe en balançant."""
    t0 = 1.0
    if t < t0:
        return
    k = back_out(prog(t, t0, 0.6), 2.0)
    F.put(medaille(150), W - 130, 150 - (1 - k) * 300, rot=math.sin((t - t0) * 2.5) * 8)
    sparkle_burst(F, W - 130, 170, t, t0 + 0.4, 10, 140, seed=S.idx)


def combo(*fxs):
    def fx(F, S, t):
        CLOCK["t"] = t
        for f in fxs:
            f(F, S, t)
        medal_fx(F, S, t)
    return fx


@lru_cache(None)
def _bub(r):
    p = Pen(2 * r + 6, 2 * r + 6, 2)
    p.circ(r + 3, r + 3, r, (255, 255, 255, 70), (255, 255, 255, 200), 3)
    return p.done()


def bubbles(F, S, t):
    rnd = random.Random(3)
    for i in range(14):
        x = rnd.uniform(0, W) + 20 * math.sin(t * 2 + i)
        y = H - ((t * rnd.uniform(60, 120) + rnd.uniform(0, H)) % (H + 80))
        F.put(_bub(int(rnd.uniform(8, 20))), x, y)


def floater(key, base_y, amp=14, speed=1.0):
    def fx(F, S, t):
        S.cast[key]["y"] = base_y + amp * math.sin(t * speed)
    return fx


@lru_cache(None)
def _streak(w):
    p = Pen(w, 16, 2)
    p.rect(0, 2, w, 14, 6, (255, 255, 255, 170))
    return p.done()


def speed_fx(F, S, t):
    rnd = random.Random(8)
    for i in range(10):
        w = int(rnd.uniform(120, 260))
        x = W + 200 - ((t * rnd.uniform(900, 1400) + rnd.uniform(0, W)) % (W + 500))
        F.put(_streak(w), x, rnd.uniform(560, 1000), alpha=0.8)


def leaves_fx(F, S, t):
    rnd = random.Random(2)
    for i in range(6):
        x = rnd.uniform(0, W) + 60 * math.sin(t * 0.8 + i)
        y = (rnd.uniform(0, H) + t * 50) % (H + 60) - 30
        F.put(_leaf(), x, y, rot=(t * 40 + i * 50) % 360)


@lru_cache(None)
def _leaf():
    p = Pen(60, 34, 2)
    p.poly(rot_ell(30, 17, 26, 12, 0), "#69db7c", OL, 2)
    return p.done()


@lru_cache(None)
def zzz(size=60):
    return word_sprite("z", size, "#ffffff", "#5c4a3a")


def snooze_fx(x, y):
    def fx(F, S, t):
        for i in range(3):
            k = (t * 0.35 + i / 3) % 1
            F.put(zzz(40 + i * 10), x + 60 * k + 15 * math.sin(t * 2 + i), y - 160 * k, alpha=1 - k)
    return fx


def waves_fx(F, S, t):
    for i in range(6):
        x = (i * 340 + t * 40) % (W + 200) - 100
        F.put(_wave(), x, 700 + (i % 2) * 50 + 6 * math.sin(t * 2 + i))


@lru_cache(None)
def _wave():
    p = Pen(160, 30, 2)
    p.arc(80, 30, 70, 16, 200, 340, (255, 255, 255, 210), 5)
    return p.done()


def flight_fx(F, S, t):
    """Petites sternes qui traversent le ciel et pointillés du grand voyage."""
    pts = bezier((80, 140), (600, 40), (1100, 120), (1300, 560), 40)
    for k, (x, y) in enumerate(pts):
        if k % 2 == 0:
            F.put(art.mini_star(18, "#ffffff"), x, y, alpha=0.9)
    kk = (t * 0.12) % 1
    i = int(kk * (len(pts) - 1))
    fr = int(t * 6) % 2
    F.put(art.bird(fr, 70), pts[i][0], pts[i][1] - 20)


# ================================================================ scènes
def intro_fx(F, S, t):
    CLOCK["t"] = t
    F.put(podium(), 1450, 1075, 0.65, anchor="b")
    for i, (fn, x, y, sc) in enumerate(((RAPIDO, 1450, 913, 0.3), (DODIE, 1281, 965, 0.24), (GALETTE, 1619, 997, 0.3))):
        t0 = 1.4 + i * 0.35
        if t < t0:
            continue
        k = back_out(prog(t, t0, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, y - hop + (1 - k) * 600, sc, rot=rot, anchor="b", sx=sx, sy=sy)


s_intro = intro2("Le grand quiz des records", [
    "Coucou, c'est Mini ! Sais-tu quel petit oiseau fait presque deux fois le tour de la Terre… en une seule année ? À la fin du grand quiz, tu le sauras !",
    "Bienvenue au grand quiz des records des animaux ! Le plus grand, le plus rapide, le plus fort… Onze questions, et après chaque réponse, le champion vient te parler. Compte bien tes bonnes réponses !",
    "Prêt ? Feu ? Partez !",
], lambda: bg_stade(0), title_cue=1, extras=intro_fx, title_ol="#e8590c")


def Q(n, question, options, good, ask, answer):
    return quiz2(n, question, options, good, [ask, answer], total=N_Q)


# ---- 1. le plus gros
q1 = Q(1, "Quel est le plus gros animal qui ait jamais existé ?", ["Le diplodocus", "La baleine bleue", "L'éléphant"], 1,
       "Question numéro un ! Quel est le plus gros animal qui ait jamais existé sur la Terre ? Le diplodocus, la baleine bleue, ou l'éléphant ?",
       "La baleine bleue ! Elle est encore plus grosse que tous les dinosaures connus.")
e1 = talk2("RECORD : LA PLUS GROSSE !", [
    ("bleuette", "Bonjour les amis ! C'est moi, Bleuette, la baleine bleue. Je peux mesurer plus de trente mètres de long !"),
    ("mini", "Trente mètres ! C'est plus long que deux autobus mis bout à bout !"),
    ("bleuette", "Et mon cœur est le plus gros de tous les animaux : il pèse environ cent quatre-vingts kilos !"),
    ("mini", "Quel cœur gigantesque, Bleuette !"),
], bg_ocean, {"bleuette": who("bleuette", x=600, y=900, sc=0.95)},
    extras=combo(bubbles, floater("bleuette", 900, 16, 0.9)), lab_bg="#1971c2", chips_x=1460, chips_y0=330,
    chip_items=[(0, "Plus de 30 m", "#1971c2"), (2, "Cœur : environ 180 kg", "#e03131")])

# ---- 2. le plus rapide sur terre
q2 = Q(2, "Quel est l'animal le plus rapide à la course ?", ["Le lion", "Le cheval", "Le guépard"], 2,
       "Question numéro deux ! Quel est l'animal le plus rapide à la course ? Le lion, le cheval, ou le guépard ?",
       "Le guépard ! Sur une courte distance, personne ne court plus vite que lui.")
e2 = talk2("RECORD : LE PLUS RAPIDE !", [
    ("rapido", "Salut ! Je suis Rapido, le guépard. Ziouuum ! Je peux dépasser les cent kilomètres à l'heure !"),
    ("mini", "Aussi vite qu'une voiture sur l'autoroute ! Et tu peux courir comme ça longtemps ?"),
    ("rapido", "Oh non ! Seulement quelques secondes, sur une courte distance. Après, je suis tout essoufflé, et je me repose."),
    ("rapido", "Tu as vu les deux traits noirs sous mes yeux ? On dirait des larmes, mais je suis très content !"),
], bg_plaine, {"rapido": who("rapido", x=560, y=1030, sc=0.95)},
    extras=combo(speed_fx), lab_bg="#e67700", chips_x=1460, chips_y0=330,
    chip_items=[(0, "Plus de 100 km/h", "#e67700"), (2, "Sprint très court", "#1c7ed6")])

# ---- 3. le plus haut
q3 = Q(3, "Quel animal est le plus grand, des sabots à la tête ?", ["La girafe", "Le kangourou", "L'ours"], 0,
       "Question numéro trois ! Quel animal est le plus grand, des sabots jusqu'au sommet de la tête ? La girafe, le kangourou, ou l'ours ?",
       "La girafe ! C'est le plus grand des mammifères.")
e3 = talk2("RECORD : LA PLUS GRANDE !", [
    ("zaza", "Coucou, c'est Zaza la girafe ! Avec mon long cou, je peux mesurer jusqu'à cinq mètres et demi de haut."),
    ("mini", "C'est trois fois plus grand qu'une grande personne !"),
    ("zaza", "Alors je mange les feuilles tout en haut des arbres, là où les autres ne peuvent pas aller. Miam !"),
    ("rapido", "Zaza, tu vois loin, de là-haut ?"),
    ("zaza", "Très loin, Rapido ! Je te vois même quand tu cours !"),
], bg_plaine, {"zaza": who("zaza", x=520, y=1050, sc=0.95), "rapido": who("rapido", x=1000, y=1040, sc=0.5, flip=True)},
    extras=combo(lambda F, S, t: birds(F, S, t, 220)), lab_bg="#f08c00", chips_x=1480, chips_y0=330,
    chip_items=[(0, "Jusqu'à 5,5 m", "#f08c00"), (2, "Les feuilles du haut", "#2b8a3e")])

# ---- 4. l'oiseau le plus rapide
q4 = Q(4, "Quel oiseau est le plus rapide quand il plonge du ciel ?", ["Le faucon pèlerin", "La poule", "Le manchot"], 0,
       "Question numéro quatre ! Quel oiseau est le plus rapide quand il plonge du haut du ciel ? Le faucon pèlerin, la poule, ou le manchot ?",
       "Le faucon pèlerin ! C'est l'animal le plus rapide du monde.")
e4 = talk2("RECORD : LE PLONGEON !", [
    ("fleche", "Bonjour ! Je suis Flèche, le faucon pèlerin. Quand je plonge du haut du ciel, je replie mes ailes, comme une flèche."),
    ("fleche", "Et je peux aller à plus de trois cents kilomètres à l'heure ! Plus vite qu'aucun autre animal !"),
    ("mini", "Encore plus vite que Rapido le guépard ! Et où habites-tu, Flèche ?"),
    ("fleche", "Sur les hautes falaises, et parfois même tout en haut des grands immeubles des villes !"),
], bg_falaise, {"fleche": who("fleche", x=440, y=690, sc=0.85)},
    extras=combo(lambda F, S, t: drift_clouds(F, t, 3, 160, seed=3, scale=0.6)), lab_bg="#3d4c63", chips_x=1460, chips_y0=330,
    chip_items=[(0, "Ailes repliées", "#3d4c63"), (1, "Plus de 300 km/h", "#e03131"), (3, "Falaises et villes", "#2b8a3e")])

# ---- 5. le plus gros œuf
q5 = Q(5, "Quel oiseau pond les plus gros œufs ?", ["La poule", "L'autruche", "Le colibri"], 1,
       "Question numéro cinq ! Quel oiseau pond les plus gros œufs du monde ? La poule, l'autruche, ou le colibri ?",
       "L'autruche ! C'est aussi le plus grand oiseau du monde.")


def oeuf_fx(F, S, t):
    F.put(oeuf_autruche(), 900, 1050, 0.8, anchor="b")
    t1 = S.cue(2) - 0.2
    if t > t1:
        k = back_out(prog(t, t1, 0.5), 2.0)
        F.put(oeuf_poule(), 1060, 1050, max(0.05, k), anchor="b")


e5 = talk2("RECORD : LE PLUS GROS ŒUF !", [
    ("dodie", "Bonjour ! Je suis Dodie, l'autruche, le plus grand oiseau du monde. Je ne vole pas, mais je cours très vite !"),
    ("dodie", "Et regarde mon œuf ! Il mesure environ quinze centimètres, et il pèse à peu près un kilo et demi."),
    ("mini", "Et à côté, voici un petit œuf de poule !"),
    ("dodie", "Mon œuf pèse autant qu'une vingtaine d'œufs de poule !"),
], bg_plaine, {"dodie": who("dodie", x=470, y=1060, sc=0.95)},
    extras=combo(oeuf_fx), lab_bg="#d6336c", chips_x=1480, chips_y0=330,
    chip_items=[(0, "Le plus grand oiseau", "#d6336c"), (1, "Œuf : environ 1,5 kg", "#e67700"), (3, "Comme 20 œufs de poule", "#1c7ed6")])

# ---- 6. le plus petit oiseau
q6 = Q(6, "Combien pèse le plus petit oiseau du monde ?", ["Moins de 2 grammes", "Un kilo", "Dix kilos"], 0,
       "Question numéro six ! Combien pèse le plus petit oiseau du monde ? Moins de deux grammes, un kilo, ou dix kilos ?",
       "Moins de deux grammes ! Il est plus léger qu'une petite pièce de monnaie.")
e6 = talk2("RECORD : LE PLUS PETIT !", [
    ("zephyr", "Bzzz ! C'est moi, Zéphyr le colibri ! Le plus petit oiseau du monde, c'est mon cousin, le colibri d'Hélène."),
    ("zephyr", "Il vit sur l'île de Cuba. Il mesure à peine six centimètres, à peu près la longueur de ton petit doigt !"),
    ("dodie", "Six centimètres ? Mon œuf est bien plus gros que lui !"),
    ("mini", "On a déjà fait la moitié du grand quiz ! Et tout à l'heure, tu vas rencontrer l'oiseau qui fait le plus long voyage du monde !"),
], bg_jungle, {"zephyr": who("zephyr", x=520, y=640, sc=0.7), "dodie": who("dodie", x=1050, y=1060, sc=0.62, flip=True)},
    extras=combo(floater("zephyr", 640, 18, 3.0)), lab_bg="#0ca678", chips_x=1480, chips_y0=330,
    chip_items=[(0, "Le colibri d'Hélène", "#0ca678"), (1, "Environ 6 cm", "#f08c00")])

# ---- 7. le plus lent
q7 = Q(7, "Quel animal est si lent que des algues poussent dans ses poils ?", ["Le lapin", "Le paresseux", "Le guépard"], 1,
       "Question numéro sept ! Quel animal bouge si lentement que des petites algues vertes poussent dans ses poils ? Le lapin, le paresseux, ou le guépard ?",
       "Le paresseux ! C'est le mammifère le plus lent du monde.")
e7 = talk2("RECORD : LE PLUS LENT !", [
    ("mollo", "Bonjour… Je suis… Mollo… le paresseux."),
    ("mollo", "J'habite dans les arbres de la forêt tropicale. Pour grimper deux mètres, il me faut environ une minute."),
    ("mini", "Et c'est vrai que tu as des algues dans tes poils ?"),
    ("mollo", "C'est vrai ! Je bouge si peu que des petites algues vertes poussent dans ma fourrure. Ça me fait un joli manteau vert."),
    ("mini", "Le champion de la tranquillité !"),
], bg_jungle, {"mollo": who("mollo", x=560, y=860, sc=0.95)},
    extras=combo(leaves_fx, snooze_fx(720, 300)), lab_bg="#8f7558", chips_x=1480, chips_y0=330,
    chip_items=[(1, "2 m en 1 minute", "#8f7558"), (3, "Des algues vertes", "#2b8a3e")])

# ---- 8. le plus fort
q8 = Q(8, "Pour sa taille, quel animal est le plus fort du monde ?", ["Un bousier", "Un lion", "Un ours"], 0,
       "Question numéro huit ! Pour sa petite taille, quel animal est le plus fort du monde ? Un bousier, un lion, ou un ours ?",
       "Un bousier ! Ce petit scarabée est un vrai champion de force.")
e8 = talk2("RECORD : LE PLUS FORT !", [
    ("bouboule", "Salut, c'est Bouboule le bousier ! Moi, je roule des boules de crottes d'animaux pour nettoyer la nature."),
    ("bouboule", "Et un de mes cousins bousiers peut tirer plus de mille fois son propre poids !"),
    ("mini", "Plus de mille fois ! Pour un enfant, ce serait comme tirer plusieurs gros autobus !"),
    ("bouboule", "Petit, mais costaud ! Allez, hop, au travail !"),
], bg_prairie_soir, {"bouboule": who("bouboule", x=560, y=1030, sc=0.95)},
    extras=combo(), lab_bg="#364fc7", chips_x=1480, chips_y0=330,
    chip_items=[(1, "Plus de 1000 fois son poids", "#364fc7"), (3, "Petit mais costaud", "#e67700")])

# ---- 9. le plus lourd sur terre
q9 = Q(9, "Quel est l'animal le plus lourd sur la terre ferme ?", ["L'hippopotame", "L'éléphant d'Afrique", "La girafe"], 1,
       "Question numéro neuf ! Quel est l'animal le plus lourd sur la terre ferme ? L'hippopotame, l'éléphant d'Afrique, ou la girafe ?",
       "L'éléphant d'Afrique ! C'est le plus gros animal terrestre.")
e9 = talk2("RECORD : LE PLUS LOURD !", [
    ("ella", "Coucou, c'est Ella l'éléphante ! Les plus gros éléphants d'Afrique peuvent peser jusqu'à sept tonnes."),
    ("mini", "Sept tonnes, c'est à peu près le poids de cent grandes personnes !"),
    ("ella", "Et j'ai aussi les plus grandes oreilles du monde animal. Je les agite comme des éventails pour me rafraîchir !"),
    ("zaza", "Moi, je suis la plus grande, et Ella, la plus lourde. Une belle équipe !"),
], bg_plaine, {"ella": who("ella", x=520, y=1040, sc=1.0), "zaza": who("zaza", x=1030, y=1050, sc=0.62, flip=True)},
    extras=combo(lambda F, S, t: birds(F, S, t, 200)), lab_bg="#845ef7", chips_x=1480, chips_y0=330,
    chip_items=[(0, "Jusqu'à 7 tonnes", "#845ef7"), (2, "Oreilles-éventails", "#1c7ed6")])

# ---- 10. la plus longue vie
q10 = Q(10, "Combien d'années une tortue géante peut-elle vivre ?", ["3 ans", "15 ans", "Plus de 150 ans"], 2,
        "Question numéro dix ! Combien d'années une tortue géante peut-elle vivre ? Trois ans, quinze ans, ou plus de cent cinquante ans ?",
        "Plus de cent cinquante ans ! Les tortues géantes sont les championnes de la longue vie.")
e10 = talk2("RECORD : LA PLUS ÂGÉE !", [
    ("galette", "Bonjour, mes petits ! Je suis Mamie Galette, une tortue géante d'Aldabra. J'habite sur une île de l'océan Indien."),
    ("galette", "Les tortues comme moi peuvent vivre plus de cent cinquante ans. J'ai tout mon temps !"),
    ("mini", "Et tu es lourde, Mamie Galette ?"),
    ("galette", "Oh oui ! Un grand mâle peut peser jusqu'à deux cent cinquante kilos. Et je mange de l'herbe et des feuilles, tranquillement."),
], bg_ile, {"galette": who("galette", x=600, y=1030, sc=0.95)},
    extras=combo(waves_fx), lab_bg="#5c940d", chips_x=1480, chips_y0=330,
    chip_items=[(1, "Plus de 150 ans", "#5c940d"), (3, "Jusqu'à 250 kg", "#e67700")])

# ---- 11. le plus long voyage
q11 = Q(11, "Quel oiseau fait le plus long voyage chaque année ?", ["La sterne arctique", "La poule", "L'autruche"], 0,
        "Dernière question, la numéro onze ! Quel oiseau fait le plus long voyage du monde chaque année ? La sterne arctique, la poule, ou l'autruche ?",
        "La sterne arctique ! Voici le petit oiseau qui fait presque deux fois le tour de la Terre.")
e11 = talk2("RECORD : LE PLUS LONG VOYAGE !", [
    ("boussole", "Bonjour ! Je suis Boussole, la sterne arctique. L'été, je vis tout au nord, près du Groenland."),
    ("boussole", "Puis je m'envole jusqu'à l'Antarctique, tout au sud, et je reviens ! Ça fait environ soixante-dix mille kilomètres par an."),
    ("mini", "C'est presque deux fois le tour de la Terre ! Et c'est le plus long voyage de tous les animaux !"),
    ("boussole", "Et comme je vais là où c'est l'été, je vois le soleil plus que n'importe quel autre animal !"),
    ("mini", "Bravo, Boussole ! Le grand quiz est terminé !"),
], bg_glaces, {"boussole": who("boussole", x=560, y=740, sc=0.9)},
    extras=combo(flight_fx), lab_bg="#e8590c", chips_x=1500, chips_y0=640,
    chip_items=[(0, "Du nord…", "#1c7ed6"), (1, "…jusqu'au sud !", "#e8590c")])

# ================================================================ fin
s_out = outro2([
    "Alors, combien de bonnes réponses as-tu trouvées sur onze ? Huit ou plus ? Tu es un vrai champion des records ! Et sinon, bravo quand même : maintenant, tu connais tous les champions.",
    "Bleuette, Rapido, Zaza, Flèche, Dodie, Zéphyr, Mollo, Bouboule, Ella, Mamie Galette et Boussole te disent au revoir !",
    "Et toi, quel est ton record préféré ? Raconte-le à quelqu'un de ta famille ! À bientôt sur MiniWonder !",
], lambda: bg_stade(1), parade=[(lambda b: guepard(b), 0.42), (lambda b: autruche(b), 0.4), (lambda b: tortue_geante(b), 0.45),
                                (lambda b: sterne(b), 0.6), (lambda b: bousier(b), 0.55)])

SCENES = [s_intro, q1, e1, q2, e2, q3, e3, q4, e4, q5, e5, q6, e6, q7, e7, q8, e8, q9, e9, q10, e10, q11, e11, s_out]

STYLE = 1  # len(published.videos) % 4 = 25 % 4

if __name__ == "__main__":
    import sys
    only = set(map(int, sys.argv[1:])) if len(sys.argv) > 1 else None
    render_video("MiniWonder_26_Les_records_des_animaux", SCENES, "/home/claude/mw/out/animaux-records",
                 music_fn=music_for(SCENES, STYLE), sfx_fn=music2.sfx, music_gain=0.5, duck_depth=0.6, only=only)
