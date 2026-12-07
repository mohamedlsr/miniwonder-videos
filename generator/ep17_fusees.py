"""Épisode 17 (grand-quiz) : Les fusées et les astronautes — 11 questions ; après chaque réponse, un ami de l'espace
parle : Fusette la fusée, Pompon le lapin astronaute, Terra la Terre, Mouchette la mouche du vinaigre,
Tardi le tardigrade et Lunette la Lune."""
import math, random
from functools import lru_cache
from PIL import Image, ImageDraw, ImageChops, ImageFilter
from kit2 import *
import kit2
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep03_systeme_solaire import planet, bg_space, space_fx
from ep08_lune import lapin, bg_moonland, _starfield

OL = "#3a2e2a"
N_Q = 11


def _emask(p, layer_fn, cx, cy, rx, ry):
    """Dessine layer_fn(Pen) en ne gardant que ce qui tombe dans l'ellipse (cx, cy, rx, ry)."""
    q = Pen(p.w, p.h, p.k)
    layer_fn(q)
    m = Image.new("L", q.img.size, 0)
    ImageDraw.Draw(m).ellipse([(cx - rx) * p.k, (cy - ry) * p.k, (cx + rx) * p.k, (cy + ry) * p.k], fill=255)
    q.img.putalpha(ImageChops.multiply(q.img.split()[3], m))
    p.img.alpha_composite(q.img)


# ================================================================ personnages
@lru_cache(None)
def fusette(blink=False, mouth_state="smile", flame=0):
    """Fusette la fusée : corps blanc, nez rouge, hublot bleu, visage souriant. flame = 0 (au sol), 1 ou 2 (feu)."""
    Hc = 700 + (190 if flame else 0)
    p = Pen(400, Hc)
    cx = 200
    red, redd = "#f03e3e", "#c92a2a"
    if flame:
        L = 175 if flame == 1 else 150
        p.ell(cx, 700 + L * 0.45, 78, L * 0.55, "#ff922b")
        p.ell(cx, 700 + L * 0.38, 56, L * 0.42, "#ffd43b")
        p.ell(cx, 700 + L * 0.28, 32, L * 0.28, "#fff9db")
    # ailerons
    for sd in (-1, 1):
        p.poly([(cx + sd * 100, 430), (cx + sd * 188, 590), (cx + sd * 182, 668), (cx + sd * 96, 610)], red, OL, 5)
    # tuyère
    p.poly([(cx - 62, 630), (cx + 62, 630), (cx + 88, 700), (cx - 88, 700)], "#868e96", OL, 5)
    p.rect(cx - 70, 640, cx + 70, 656, 6, "#adb5bd")
    # corps
    p.ell(cx, 380, 126, 272, "#f8f9fa")

    def deco(q):
        q.rect(0, 0, 400, 205, 0, red)
        q.ell(cx - 40, 150, 26, 60, (255, 255, 255, 70))
        q.rect(0, 560, 400, 600, 0, red)
        q.rect(0, 600, 400, 700, 0, "#dee2e6")
        q.ell(cx - 70, 400, 26, 150, (255, 255, 255, 120))
        q.ell(cx + 95, 420, 30, 190, (0, 0, 0, 22))

    _emask(p, deco, cx, 380, 126, 272)
    p.ell(cx, 380, 126, 272, None, OL, 6)
    # hublot
    p.circ(cx, 270, 50, "#adb5bd", OL, 5)
    p.circ(cx, 270, 36, "#74c0fc", OL, 3)
    p.ell(cx - 12, 258, 12, 8, (255, 255, 255, 200))
    # visage
    eye(p, cx - 44, 410, 23, closed=blink)
    eye(p, cx + 44, 410, 23, closed=blink)
    cheek(p, cx - 82, 452, 17)
    cheek(p, cx + 82, 452, 17)
    art.mouth(p, cx, 470, 24, mouth_state)
    # rivets
    for y in (520, 545):
        for x in (cx - 90, cx + 90):
            p.circ(x, y, 5, "#ced4da")
    return p.done()


@lru_cache(None)
def tardigrade(blink=False, mouth_state="smile"):
    """Tardi le tardigrade (ourson d'eau) : dodu, rose beige, huit pattes à griffes, de profil vers la droite."""
    p = Pen(620, 430)
    c, cd, cl = "#f2c4a6", "#d99a7a", "#fde3d0"
    # pattes de derrière (plus foncées)
    for x in (165, 255, 345, 425):
        p.rect(x - 4, 285, x + 44, 375, 22, cd, OL, 4)
    # corps en segments
    for i, x in enumerate((150, 240, 330, 410)):
        p.ell(x, 235, 100, 115 - i * 3, c, OL, 5)
    p.ell(280, 215, 230, 70, cl)
    for x in (195, 285, 372):
        p.arc(x, 235, 40, 105, 300, 420, cd, 5)
    # pattes de devant avec griffes
    for x in (130, 220, 310, 395):
        p.rect(x - 26, 300, x + 26, 392, 24, c, OL, 4)
        for d in (-14, 0, 14):
            p.stroke([(x + d, 388), (x + d + 6, 410)], OL, 6, 3)
    # tête
    p.circ(500, 215, 98, c, OL, 5)
    p.ell(480, 180, 50, 30, cl)
    # petit museau en tube
    p.ell(590, 238, 22, 26, cd, OL, 4)
    p.circ(597, 238, 7, OL)
    eye(p, 505, 195, 20, closed=blink)
    cheek(p, 480, 250, 17)
    art.mouth(p, 545, 268, 18, mouth_state)
    return p.done()


@lru_cache(None)
def mouchette(blink=False, mouth_state="smile", wing=0):
    """Mouchette la mouche du vinaigre : petite, dorée, grands yeux rouges, ailes transparentes."""
    p = Pen(480, 420)
    wy = (0, -18)[wing]
    # ailes
    p.poly(rot_ell(150, 120 + wy, 120, 48, 25 + wy * 0.6, 40), (225, 240, 255, 170), OL, 3)
    p.poly(rot_ell(205, 105 + wy, 115, 46, 55 + wy * 0.6, 40), (235, 246, 255, 190), OL, 3)
    # pattes
    for x0, x1 in ((180, 150), (230, 225), (280, 300)):
        p.stroke(bezier((x0, 260), (x0 - 10, 320), (x1, 360), (x1 - 8, 395), 14), OL, 6, 5)
    # abdomen rayé
    p.ell(140, 245, 100, 72, "#e0ad63", OL, 5)

    def stripes(q):
        for x in (95, 140, 185):
            q.rect(x - 12, 160, x + 8, 330, 0, "#8d5524")

    _emask(p, stripes, 140, 245, 100, 72)
    p.ell(140, 245, 100, 72, None, OL, 5)
    # thorax
    p.ell(240, 225, 72, 66, "#c98a3c", OL, 5)
    # tête
    p.circ(330, 200, 78, "#e0ad63", OL, 5)
    # antennes
    for sd, x in ((-1, 300), (1, 345)):
        p.stroke(bezier((x, 135), (x + sd * 6, 100), (x + sd * 20, 80), n=12), OL, 6, 4)
        p.circ(x + sd * 22, 78, 9, "#8d5524", OL, 2)
    # grands yeux rouges
    for x, r in ((300, 40), (372, 36)):
        p.circ(x, 185, r, "#f03e3e", OL, 4)
        p.ell(x - r * 0.3, 185 - r * 0.4, r * 0.35, r * 0.22, (255, 255, 255, 180))
        eye(p, x + 4, 192, r * 0.5, closed=blink)
    cheek(p, 285, 245, 14)
    cheek(p, 385, 238, 12)
    art.mouth(p, 345, 245, 17, mouth_state)
    return p.done()


@lru_cache(None)
def pompon_sac(blink=False, mouth_state="smile"):
    """Pompon le lapin dans son sac de couchage attaché au mur, avec un masque de nuit sur le front."""
    img = lapin(blink, mouth_state, False).copy()
    q = Pen(520, 680)
    q.rect(70, 390, 450, 676, 70, "#4dabf7", OL, 5)
    q.rect(90, 400, 430, 440, 20, "#74c0fc")
    q.line([(330, 440), (330, 660)], "#1c7ed6", 5)
    for y in (480, 600):
        q.rect(56, y, 464, y + 26, 10, "#ffd43b", OL, 3)
    # masque de nuit relevé sur le front
    q.rect(165, 205, 355, 245, 18, "#845ef7", OL, 3)
    q.circ(205, 225, 8, "#fff3bf")
    q.circ(315, 225, 8, "#fff3bf")
    img.alpha_composite(q.done())
    return img


@lru_cache(None)
def station(w=1000):
    """La station spatiale : poutre, modules blancs, grands panneaux solaires."""
    p = Pen(1000, 420)
    for x in (85, 235, 765, 915):
        for y0, y1 in ((18, 180), (232, 394)):
            p.rect(x - 58, y0, x + 58, y1, 6, "#1c4f8f", "#e0b84c", 4)
            for k in range(1, 4):
                p.line([(x - 58, y0 + k * (y1 - y0) / 4), (x + 58, y0 + k * (y1 - y0) / 4)], "#4f86c6", 3)
            p.line([(x, y0), (x, y1)], "#4f86c6", 3)
    p.rect(30, 192, 970, 220, 4, "#adb5bd", OL, 3)
    for k in range(24):
        x = 40 + k * 39
        p.line([(x, 194), (x + 20, 218)], "#868e96", 2)
    p.rect(370, 168, 630, 244, 30, "#f1f3f5", OL, 4)
    p.rect(468, 96, 532, 330, 26, "#f1f3f5", OL, 4)
    p.rect(560, 130, 620, 168, 6, "#e9ecef", OL, 3)
    for x in (400, 600):
        p.circ(x, 206, 10, "#74c0fc", OL, 2)
    img = p.done()
    return img if w == 1000 else img.resize((w, int(420 * w / 1000)), Image.LANCZOS)


@lru_cache(None)
def capsule_para(n=3):
    """Petite capsule qui redescend sous ses parachutes rayés."""
    p = Pen(420, 600)
    cx = 210
    tops = [(cx - 115, 120), (cx, 90), (cx + 115, 120)][:n] if n == 3 else [(cx, 110)]
    for x, y in tops:
        for a in (-1, 1):
            p.line([(x + a * 78, y + 8), (cx + a * 22, 440)], "#495057", 3)
        p.d.chord([(x - 85) * p.k, (y - 70) * p.k, (x + 85) * p.k, (y + 70) * p.k], 180, 360,
                  fill=art.hexc("#ff6b6b"), outline=art.hexc(OL), width=int(3 * p.k))
        p.poly([(x - 20, y - 68), (x + 20, y - 68), (x + 12, y), (x - 12, y)], "#ffffff")
        p.line([(x - 85, y), (x + 85, y)], OL, 3)
    p.poly([(cx - 38, 440), (cx + 38, 440), (cx + 78, 560), (cx - 78, 560)], "#ced4da", OL, 4)
    p.rect(cx - 82, 556, cx + 82, 582, 10, "#5c3d2e", OL, 3)
    p.circ(cx, 495, 18, "#74c0fc", OL, 3)
    return p.done()


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


FUS = F_(fusette)
POMPON = lambda b=False, m="smile": lapin(b, m, True)
POMPON_SAC = F_(pompon_sac)
TARDI = F_(tardigrade)
TERRE = lambda b=False, m="smile": planet("terre", b, m)
LUNE = lambda b=False, m="smile": planet("lune", b, m)


def MOUCHE(b=False, m="smile"):
    return mouchette(b, m, 0)


CAST = {
    "fus": dict(fn=FUS, voice=(1.02, 1.12), name="Fusette la fusée", tag="#e03131"),
    "pompon": dict(fn=POMPON, voice=(0.93, 1.3), name="Pompon le lapin", tag="#d6336c"),
    "terre": dict(fn=TERRE, voice="moyen", name="Terra la Terre", tag="#1c7ed6"),
    "lune": dict(fn=LUNE, voice="aigu", name="Lunette la Lune", tag="#868e96"),
    "mouche": dict(fn=MOUCHE, voice="tres_aigu", name="Mouchette la mouche", tag="#f08c00"),
    "tardi": dict(fn=TARDI, voice=(1.0, 1.28), name="Tardi le tardigrade", tag="#c2255c"),
}


def who(key, **k):
    d = dict(CAST[key])
    d.update(k)
    return d


# ================================================================ décors
@lru_cache(None)
def bg_pas_de_tir(v=0):
    """La base de lancement : tour de lancement, aire en béton ; v=0 aube, v=1 plein jour."""
    sky = (("#6f86d6", "#ffd8a8"), ("#4dabf7", "#e7f5ff"))[v]
    img = to_img(vgrad(*sky))
    img.alpha_composite(art.sun(190, face=False), (1480, 300 if v == 0 else 60))
    p = Pen(W, H, 2)
    for cx, cy in ((380, 190), (1150, 130)):
        p.ell(cx, cy, 120, 36, (255, 255, 255, 200))
        p.ell(cx - 50, cy - 22, 70, 36, (255, 255, 255, 200))
    p.rect(0, 690, W, 760, 0, "#5c9bd1" if v else "#7f8fc4")   # la mer au loin
    hills(p, 740, 25, "#a9c48f", 4 + v, 0.9)
    p.rect(0, 800, W, H, 0, "#d9c49a")
    hills(p, 800, 10, "#d9c49a", 7, 1.3)
    # bâtiments au loin
    for x, w, h, col in ((1180, 220, 150, "#e9ecef"), (1430, 140, 90, "#dee2e6"), (1620, 260, 120, "#f1f3f5")):
        p.rect(x, 800 - h, x + w, 800, 6, col, OL, 3)
        for k in range(int(w // 60)):
            p.rect(x + 20 + k * 60, 800 - h + 25, x + 50 + k * 60, 800 - h + 50, 4, "#74c0fc")
    p.rect(1290, 560, 1300, 650, 0, "#868e96")
    p.ell(1295, 545, 40, 14, "#adb5bd", OL, 2)   # antenne
    # aire de lancement
    p.poly([(250, 1000), (870, 1000), (940, 1060), (180, 1060)], "#adb5bd", OL, 4)
    p.rect(180, 1056, 940, 1080, 0, "#868e96")
    for x in (330, 560, 790):
        p.rect(x - 60, 990, x + 60, 1004, 4, "#ffd43b")
    # tour de lancement en treillis rouge et blanc
    tx = 225
    p.rect(tx - 45, 260, tx + 45, 1000, 0, None, "#e03131", 8)
    for k in range(15):
        y = 260 + k * 50
        p.line([(tx - 45, y), (tx + 45, y + 50)], "#e03131" if k % 2 else "#f8f9fa", 6)
        p.line([(tx - 45, y), (tx + 45, y)], "#c92a2a", 5)
    p.rect(tx - 60, 240, tx + 60, 262, 6, "#c92a2a", OL, 3)
    p.rect(tx + 40, 470, 395, 490, 6, "#868e96", OL, 3)   # bras qui tient la fusée
    p.rect(tx + 40, 780, 380, 798, 6, "#868e96", OL, 3)
    rnd = random.Random(3 + v)
    for _ in range(26):
        x, y = rnd.uniform(950, W), rnd.uniform(830, H - 10)
        for k in range(3):
            p.line([(x + k * 7, y), (x + k * 7 + rnd.uniform(-5, 5), y - rnd.uniform(12, 22))], "#b5a06a", 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_station(v=0):
    """L'intérieur de la station spatiale : un long couloir en tube, panneaux, rampes jaunes, hublot sur la Terre.
    v=1 : lumières de nuit (tamisées)."""
    img = to_img(vgrad("#e3eaf1", "#c3cfdb"))
    p = Pen(W, H, 2)
    fx0, fy0, fx1, fy1 = 760, 360, 1160, 700   # le fond du couloir
    p.poly([(0, 0), (W, 0), (fx1, fy0), (fx0, fy0)], "#b4c0cd")
    p.poly([(0, H), (W, H), (fx1, fy1), (fx0, fy1)], "#9fadbc")
    p.poly([(0, 0), (fx0, fy0), (fx0, fy1), (0, H)], "#d3dce6")
    p.poly([(W, 0), (fx1, fy0), (fx1, fy1), (W, H)], "#cbd5e0")
    p.rect(fx0, fy0, fx1, fy1, 0, "#8d9db0", OL, 3)
    p.circ((fx0 + fx1) / 2, (fy0 + fy1) / 2, 110, "#6f8196", OL, 3)
    p.circ((fx0 + fx1) / 2, (fy0 + fy1) / 2, 80, "#c3cfdb")
    for a, b in (((0, 0), (fx0, fy0)), ((W, 0), (fx1, fy0)), ((0, H), (fx0, fy1)), ((W, H), (fx1, fy1))):
        p.line([a, b], "#8a99aa", 4)
    # panneaux sur les murs (gauche et droite) avec boutons
    rnd = random.Random(11)
    leds = ["#51cf66", "#ff6b6b", "#ffd43b", "#4dabf7"]
    for side in (0, 1):
        for k in range(3):
            if side == 0:
                x0 = 60 + k * 230
                y0 = 250 + k * 40
                w, h = 170, 520 - k * 90
            else:
                x0 = W - 230 - k * 230
                y0 = 250 + k * 40
                w, h = 170, 520 - k * 90
            if side == 1 and k == 0:
                continue   # place du hublot
            p.rect(x0, y0, x0 + w, y0 + h, 14, "#eef2f6", "#7d8ea1", 4)
            for j in range(4):
                p.circ(x0 + 30 + j * 36, y0 + 34, 9, leds[(j + k) % 4])
            p.rect(x0 + 22, y0 + 64, x0 + w - 22, y0 + 130, 8, "#343a40")
            p.line([(x0 + 32, y0 + 110), (x0 + 70, y0 + 84), (x0 + 100, y0 + 104), (x0 + w - 34, y0 + 78)], "#51cf66", 4)
            for j in range(int((h - 170) // 60)):
                p.rect(x0 + 24, y0 + 160 + j * 60, x0 + w - 24, y0 + 196 + j * 60, 8, "#dfe6ee", "#9aa9b9", 2)
    # rampes jaunes
    for x, y, l in ((140, 210, 300), (1480, 210, 300), (150, 905, 330), (1440, 905, 330)):
        p.rect(x, y, x + l, y + 22, 11, "#fcc419", OL, 3)
    # câbles
    p.stroke(bezier((0, 140), (300, 230), (500, 180), (760, 300), 30), "#4dabf7", 10, 10)
    p.stroke(bezier((W, 980), (1600, 900), (1400, 960), (1160, 740), 30), "#ff8787", 10, 10)
    # hublot avec la Terre
    hx, hy, hr = 1700, 400, 130
    p.circ(hx, hy, hr + 26, "#adb5bd", OL, 5)

    def earthwin(q):
        q.rect(hx - hr, hy - hr, hx + hr, hy + hr, 0, "#0b1a4a")
        q.circ(hx + 40, hy + 260, 300, "#3d8ce0")
        q.ell(hx - 40, hy + 30, 70, 30, "#5cbf5a")
        q.ell(hx + 70, hy + 70, 60, 26, "#5cbf5a")
        q.ell(hx, hy + 5, 90, 14, (255, 255, 255, 200))
        for k in range(14):
            q.circ(hx - 110 + (k * 37) % 220, hy - 110 + (k * 53) % 90, 2.5, "#ffffff")

    _emask(p, earthwin, hx, hy, hr, hr)
    p.circ(hx, hy, hr, None, OL, 4)
    p.ell(hx - 50, hy - 60, 40, 22, (255, 255, 255, 80))
    for k in range(8):
        a = k * math.pi / 4
        p.circ(hx + (hr + 14) * math.cos(a), hy + (hr + 14) * math.sin(a), 6, "#868e96")
    img.alpha_composite(p.done())
    if v == 1:
        night = Image.new("RGBA", (W, H), (20, 30, 90, 110))
        img.alpha_composite(night)
    return img.convert("RGB")


@lru_cache(None)
def bg_orbite():
    """Dehors, dans l'espace : la Terre en bas, la station en haut."""
    img = bg_space(3).convert("RGBA")
    p = Pen(W, H, 2)
    cx, cy, R = 960, 2350, 1500
    p.circ(cx, cy, R + 40, (120, 190, 255, 80))
    p.circ(cx, cy, R + 18, (170, 215, 255, 140))

    def det(q):
        q.circ(cx, cy, R, "#3d8ce0")
        for x, y, rx, ry in ((520, 930, 260, 60), (1350, 900, 200, 50), (980, 1010, 300, 70), (1750, 1000, 160, 55)):
            q.ell(x, y, rx, ry, "#5cbf5a")
        for x, y, rx in ((700, 880, 220), (1200, 960, 260), (1600, 900, 180), (300, 1000, 200)):
            q.ell(x, y, rx, 22, (255, 255, 255, 210))

    _emask(p, det, cx, cy, R, R)
    img.alpha_composite(p.done())
    img.alpha_composite(station(860), (130, 70))
    return img.convert("RGB")


@lru_cache(None)
def bg_haute():
    """Très haut dans le ciel : le bleu devient sombre, on voit la Terre qui s'arrondit."""
    img = to_img(vgrad("#0b1f4f", "#6fa8e6"))
    p = Pen(W, H, 2)
    _starfield(p, 31, 60, 380)
    cx, cy, R = 960, 3100, 2250
    p.circ(cx, cy, R + 50, (200, 230, 255, 90))
    p.circ(cx, cy, R + 20, (220, 240, 255, 160))

    def det(q):
        q.circ(cx, cy, R, "#4a9be6")
        for x, y, rx in ((300, 940, 260), (900, 900, 330), (1500, 950, 280)):
            q.ell(x, y, rx, 40, "#7cc35f")
        for x, y, rx in ((600, 880, 240), (1250, 920, 200), (1800, 880, 160)):
            q.ell(x, y, rx, 20, (255, 255, 255, 220))

    _emask(p, det, cx, cy, R, R)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_mousse():
    """Le monde minuscule de la mousse, vu à la loupe : brins verts, gouttes d'eau, grains de sable."""
    img = to_img(radial("#e6fcf5", "#63c58a", r=1200))
    p = Pen(W, H, 2)
    rnd = random.Random(17)
    for i in range(14):   # brins de mousse en arrière-plan
        x = 60 + i * 140 + rnd.uniform(-30, 30)
        top = rnd.uniform(160, 420)
        pts = bezier((x, H), (x + rnd.uniform(-60, 60), 700), (x + rnd.uniform(-80, 80), 400), (x + rnd.uniform(-40, 40), top), 30)
        col = rnd.choice(["#2f9e44", "#37b24d", "#40c057"])
        p.stroke(pts, col, 22, 12)
        for k in range(3, 29, 3):
            px, py = pts[k]
            sd = 1 if (k // 3) % 2 else -1
            p.poly(rot_ell(px + sd * 26, py, 30, 11, sd * -30, 20), col)
    for _ in range(9):   # gouttes d'eau
        x, y, r = rnd.uniform(80, W - 80), rnd.uniform(120, 760), rnd.uniform(28, 60)
        p.circ(x, y, r, (180, 230, 255, 150), "#74c0fc", 3)
        p.ell(x - r * 0.35, y - r * 0.35, r * 0.3, r * 0.18, (255, 255, 255, 220))
    p.rect(0, 990, W, H, 0, "#c9a86a")
    hills(p, 985, 12, "#c9a86a", 6, 1.6)
    for _ in range(40):
        p.ell(rnd.uniform(0, W), rnd.uniform(1000, H), rnd.uniform(10, 24), rnd.uniform(8, 14),
              rnd.choice(["#e9cf9a", "#d9b77a", "#f1dfb6"]), OL, 2)
    img.alpha_composite(p.done())
    # bord de loupe : vignette
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse([-260, -420, W + 260, H + 420], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(60))
    dark = Image.new("RGBA", (W, H), (20, 60, 40, 255))
    img = Image.composite(img, dark, m)
    return img.convert("RGB")


@lru_cache(None)
def bg_piscine():
    """La piscine géante d'entraînement des astronautes."""
    img = to_img(vgrad("#74c0fc", "#1864ab"))
    p = Pen(W, H, 2)
    for k in range(9):   # reflets de lumière en haut
        y = 60 + k * 26
        p.stroke([(x, y + 12 * math.sin(x / 90 + k)) for x in range(0, W + 40, 40)], (255, 255, 255, 50 - k * 4), 6)
    # fond carrelé en perspective
    p.poly([(0, 820), (W, 820), (W, H), (0, H)], "#4dabf7")
    for k in range(13):
        x = k * 160
        p.line([(W / 2 + (x - W / 2) * 0.6, 820), (W / 2 + (x - W / 2) * 1.6, H)], "#a5d8ff", 3)
    for y in (850, 900, 970, 1050):
        p.line([(0, y), (W, y)], "#a5d8ff", 3)
    # maquette de module (comme une vraie station, mais sous l'eau)
    p.rect(1150, 470, 1800, 640, 70, "#e9ecef", OL, 4)
    p.rect(1260, 420, 1340, 690, 30, "#dee2e6", OL, 4)
    p.rect(1450, 500, 1700, 525, 10, "#fcc419", OL, 3)
    for x in (1200, 1600):
        p.circ(x + 100, 560, 22, "#74c0fc", OL, 3)
    p.rect(0, 760, W, 772, 0, (255, 255, 255, 60))
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_retour():
    """Retour sur Terre : la mer, une plage, le ciel bleu."""
    img = to_img(vgrad("#74c0fc", "#e7f5ff"))
    img.alpha_composite(art.sun(200, face=False), (1560, 50))
    p = Pen(W, H, 2)
    for cx, cy in ((520, 170), (1180, 240)):
        p.ell(cx, cy, 130, 40, "#ffffff")
        p.ell(cx - 55, cy - 25, 75, 40, "#ffffff")
        p.ell(cx + 55, cy - 20, 85, 45, "#ffffff")
    p.rect(0, 680, W, H, 0, "#1c7ed6")
    hills(p, 680, 6, "#339af0", 4, 2.5)
    for k in range(10):
        x = 900 + (k * 173) % 1000
        y = 730 + (k * 61) % 220
        p.arc(x, y, 40, 10, 200, 340, (255, 255, 255, 190), 4)
    # plage au premier plan (gauche)
    p.poly([(0, 820), (500, 860), (980, 960), (1150, H), (0, H)], "#ffe8a3")
    p.stroke(bezier((0, 815), (500, 855), (980, 955), (1150, H), 30), "#ffffff", 14, 14)
    rnd = random.Random(2)
    for _ in range(18):
        x, y = rnd.uniform(20, 900), rnd.uniform(900, H - 10)
        p.circ(x, y, rnd.uniform(3, 6), "#e9c46a")
    # coquillage et étoile de sable
    p.ell(150, 1010, 26, 18, "#ffc9c9", OL, 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_quiz_espace():
    img = to_img(radial("#7b5cd6", "#1b1150", r=1300))
    p = Pen(W, H, 2)
    rnd = random.Random(41)
    for _ in range(90):
        p.circ(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 4.5), (255, 255, 255, int(rnd.uniform(80, 220))))
    for x, y, r, col in ((150, 180, 46, "#ffa94d"), (1780, 220, 34, "#63e6be"), (1700, 1000, 52, "#ff8787"), (120, 620, 26, "#74c0fc")):
        p.circ(x, y, r, col, OL, 3)
        p.arc(x, y, r * 1.8, r * 0.45, 190, 350, (255, 255, 255, 160), 5)
    img.alpha_composite(p.done())
    return img.convert("RGB")


kit2.bg_quiz = bg_quiz_espace   # les questions ont un fond « ciel étoilé » propre à cet épisode


# ================================================================ effets
@lru_cache(None)
def smoke(r):
    p = Pen(int(r * 2.4), int(r * 2.4), 2)
    c = r * 1.2
    for dx, dy, k in ((-0.4, 0.1, 0.7), (0.4, 0.1, 0.7), (0, -0.25, 0.8)):
        p.circ(c + dx * r, c + dy * r, r * k, "#f1f3f5", "#ced4da", 3)
    return p.done()


@lru_cache(None)
def water_ball(r):
    p = Pen(int(r * 2 + 8), int(r * 2 + 8), 2)
    c = r + 4
    p.circ(c, c, r, (150, 210, 255, 170), "#4dabf7", 3)
    p.ell(c - r * 0.35, c - r * 0.35, r * 0.32, r * 0.2, (255, 255, 255, 230))
    return p.done()


@lru_cache(None)
def crayon():
    p = Pen(200, 40, 2)
    p.rect(10, 8, 160, 32, 4, "#ffd43b", OL, 3)
    p.poly([(160, 8), (196, 20), (160, 32)], "#f3d9b1", OL, 3)
    p.poly([(184, 16), (196, 20), (184, 24)], OL)
    p.rect(4, 8, 22, 32, 4, "#ff8787", OL, 3)
    return p.done()


@lru_cache(None)
def galette():
    p = Pen(170, 110, 2)
    p.ell(85, 55, 78, 46, "#f3d9a4", OL, 3)
    for x, y in ((55, 45), (100, 35), (115, 70), (70, 75)):
        p.circ(x, y, 7, "#d9a86c")
    return p.done()


@lru_cache(None)
def sachet(col):
    p = Pen(110, 150, 2)
    p.rect(10, 20, 100, 140, 14, "#f8f9fa", OL, 3)
    p.rect(10, 60, 100, 110, 0, col)
    p.rect(42, 4, 68, 24, 4, "#adb5bd", OL, 2)
    return p.done()


@lru_cache(None)
def bubble(r):
    p = Pen(int(r * 2 + 6), int(r * 2 + 6), 2)
    p.circ(r + 3, r + 3, r, (255, 255, 255, 60), (255, 255, 255, 200), 2)
    p.circ(r + 3 - r * 0.35, r + 3 - r * 0.35, r * 0.25, (255, 255, 255, 220))
    return p.done()


def floater(key, base_y, amp=22, speed=1.3):
    """Fait flotter un personnage (le dict du cast est relu à chaque image)."""
    def fx(F, S, t):
        S.cast[key]["y"] = base_y + amp * math.sin(t * speed)
    return fx


def station_objects(F, S, t, items=("crayon", "eau", "eau")):
    rnd = random.Random(60 + S.idx)
    spots = [(980, 300), (1180, 520), (860, 640), (1080, 230)]
    for i, it in enumerate(items):
        cx, cy = spots[i % len(spots)]
        x = cx + 60 * math.sin(t * 0.5 + i * 2)
        y = cy + 40 * math.sin(t * 0.7 + i)
        if it == "crayon":
            F.put(crayon(), x, y, rot=(t * 20 + i * 50) % 360)
        elif it == "eau":
            F.put(water_ball(18 + 6 * i), x, y, sx=1 + 0.06 * math.sin(t * 5 + i), sy=1 - 0.06 * math.sin(t * 5 + i))
        elif it == "galette":
            F.put(galette(), x, y, rot=(t * 15) % 360)
        elif it.startswith("sachet"):
            F.put(sachet(it.split(":")[1]), x, y, rot=math.sin(t + i) * 25)


def launch_fx(F, S, t):
    """Fusette décolle à la fin de la scène 1 : fumée puis montée."""
    c = S.cast["fus"]
    t_go = S.ends[3] - 0.5
    if t < t_go:
        c["y"], c["fn"] = 1010, FUS
        return
    k = t - t_go
    fr = 1 + int(t * 12) % 2
    c["fn"] = lambda b=False, m="smile", fr=fr: fusette(b, m, fr)
    c["y"] = 1010 + 190 * 0.95 - (k ** 2) * 330
    for i in range(9):   # nuages de fumée sur l'aire de lancement
        x = 560 + (i - 4) * 95 * (1 + k * 0.6)
        F.put(smoke(int(70 + 10 * (i % 3))), x, 1040 - 20 * (i % 2), sc=min(1.4, 0.3 + k * 0.9))


def pad_fx(F, S, t):
    drift_clouds(F, t, 2, 160, seed=5, scale=0.55)
    birds(F, S, t, 240)


def pool_fx(F, S, t):
    rnd = random.Random(9)
    for i in range(18):
        x = rnd.uniform(80, W - 80) + 14 * math.sin(t * 2 + i)
        sp = rnd.uniform(60, 120)
        y = H - ((rnd.uniform(0, H) + t * sp) % (H + 60))
        F.put(bubble(int(rnd.uniform(8, 20))), x, y)


def orbit_fx(F, S, t):
    """La station tourne autour de Terra (scène 4)."""
    cx, cy = 560, 900 - 304
    for k in range(40):
        a = k * 2 * math.pi / 40
        F.put(art.mini_star(14, "#ffffff"), cx + 430 * math.cos(a), cy + 330 * math.sin(a), alpha=0.5)
    a = t * 0.9
    F.put(station(230), cx + 430 * math.cos(a), cy + 330 * math.sin(a), rot=-math.degrees(a) * 0.1)
    space_fx(F, S, t)


def tether_fx(base_y):
    fl = floater("pompon", base_y, 26, 1.0)

    def fx(F, S, t):
        fl(F, S, t)
        y = S.cast["pompon"]["y"]
        sc = S.cast["pompon"]["sc"]
        p_wait = (600, y - 300 * sc)
        pts = bezier((520, 300), (420, 450), (700, p_wait[1] - 120), p_wait, 24)
        for i in range(0, 24):
            x, yy = pts[i]
            F.put(_dot(), x, yy)
    return fx


@lru_cache(None)
def _dot():
    p = Pen(16, 16, 2)
    p.circ(8, 8, 6, "#ffd43b", OL, 2)
    return p.done()


def capsule_fx(x, y_end, d=9.0):
    def fx(F, S, t):
        k = clamp(t / d)
        y = -400 + (y_end + 400) * ease_out(k)
        F.put(capsule_para(3), x + 25 * math.sin(t * 0.8), y, sc=0.8, rot=4 * math.sin(t * 1.1))
    return fx


def haute_fx(F, S, t):
    capsule_fx(1000, 560, 12.0)(F, S, t)
    S.cast["mouche"]["fn"] = (lambda b=False, m="smile", w=int(t * 14) % 2: mouchette(b, m, w))


def moon_fx(F, S, t):
    S.cast["lune"]["y"] = 640 + 18 * math.sin(t * 1.1)
    space_fx(F, S, t)


def retour_fx(F, S, t):
    drift_clouds(F, t, 2, 200, seed=8, scale=0.6)
    k = clamp(t / 10.0)
    y = -300 + 980 * ease_out(k)
    F.put(capsule_para(3), 1020 + 20 * math.sin(t * 0.7), y + (6 * math.sin(t * 2) if k >= 1 else 0), sc=0.75)


def mousse_fx(F, S, t):
    rnd = random.Random(4)
    for i in range(8):
        x = rnd.uniform(100, W - 100) + 30 * math.sin(t * 0.6 + i)
        y = rnd.uniform(120, 800) + 20 * math.sin(t * 0.8 + i * 2)
        F.put(art.mini_star(16, "#fff9db"), x, y, alpha=0.4 + 0.4 * math.sin(t * 2 + i))


# ================================================================ scènes
def intro_fx(F, S, t):
    pad_fx(F, S, t)
    for i, (fn, x, y, sc) in enumerate(((POMPON, 1020, H - 30, 0.42), (FUS, 1790, H - 20, 0.5))):
        t0 = 1.4 + i * 0.4
        if t < t0:
            continue
        k = back_out(prog(t, t0, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, y - hop + (1 - k) * 400, sc, rot=rot, anchor="b", sx=sx, sy=sy)


s_intro = intro2("Le grand quiz de l'espace", [
    "Coucou, c'est Mini ! Savais-tu que les astronautes grandissent un peu quand ils vont dans l'espace ? À la fin de ce grand quiz, tu sauras pourquoi !",
    "Bienvenue au grand quiz des fusées et des astronautes ! Onze questions, et après chaque réponse, un ami de l'espace vient te parler. Compte tes bonnes réponses sur tes doigts !",
    "Attache bien ta ceinture : départ immédiat !",
], lambda: bg_pas_de_tir(0), title_cue=1, extras=intro_fx, title_ol="#c92a2a")


def Q(n, question, options, good, ask, answer):
    return quiz2(n, question, options, good, [ask, answer], total=N_Q)


# ---- 1. comment monte une fusée
q1 = Q(1, "Comment une fusée fait-elle pour monter dans le ciel ?", ["Elle crache des gaz", "Elle bat des ailes", "Avec un ressort"], 0,
       "Question numéro un ! Comment une fusée fait-elle pour monter dans le ciel ? Elle crache des gaz très fort vers le bas, elle bat des ailes, ou elle saute avec un grand ressort ?",
       "Elle crache des gaz très fort vers le bas ! Et c'est ce qui la pousse vers le haut.")


def e1_fx(F, S, t):
    pad_fx(F, S, t)
    launch_fx(F, S, t)


e1 = talk2("FUSETTE LA FUSÉE", [
    ("fus", "Bonjour ! Je m'appelle Fusette, et je suis une fusée. Mes moteurs crachent des gaz très chauds vers le bas…"),
    ("fus", "Et hop, ça me pousse vers le haut ! C'est comme un ballon de baudruche qu'on lâche : l'air sort d'un côté, et le ballon file de l'autre."),
    ("mini", "Et qui emmènes-tu, aujourd'hui ?"),
    ("fus", "Mon ami Pompon, le lapin astronaute ! Il est installé tout en haut, dans la capsule. Compte avec moi : trois, deux, un… décollage !"),
    2.2,
], lambda: bg_pas_de_tir(0), {"fus": who("fus", x=560, y=1010, sc=0.95)}, extras=e1_fx, lab_bg="#e03131",
    chip_items=[(0, "Fusette la fusée", "#e03131"), (1, "Gaz en bas, fusée en haut !", "#1c7ed6")],
    sfx=lambda S: [("whoosh", S.ends[3] - 0.4), ("drumroll", S.ends[3] - 0.3), ("fanfare", S.ends[3] + 0.6)])

# ---- 2. le nom de l'astronaute
q2 = Q(2, "Comment appelle-t-on une personne qui voyage dans l'espace ?", ["Un astronaute", "Un pâtissier", "Un pompier"], 0,
       "Question numéro deux ! Comment appelle-t-on une personne qui voyage dans l'espace ? Un astronaute, un pâtissier, ou un pompier ?",
       "Un astronaute ! En France, on dit aussi un spationaute.")
e2 = talk2("POMPON S'ENTRAÎNE", [
    ("mini", "Pompon ! Mais… pourquoi es-tu au fond d'une piscine ?"),
    ("pompon", "Je m'entraîne ! Avant de partir dans l'espace, les astronautes apprennent beaucoup de choses, pendant des années."),
    ("pompon", "Dans cette piscine géante, avec ma combinaison, je flotte un peu comme dans l'espace. C'est parfait pour m'exercer à travailler dehors !"),
    ("mini", "Bravo, Pompon, tu es un vrai champion de l'entraînement !"),
], bg_piscine, {"pompon": who("pompon", x=560, y=900, sc=0.85)},
    extras=lambda F, S, t: (pool_fx(F, S, t), floater("pompon", 900, 28, 1.0)(F, S, t)), lab_bg="#1971c2",
    chips_x=1450, chips_y0=250,
    chip_items=[(1, "Des années d'entraînement", "#d6336c"), (2, "Une piscine géante", "#1c7ed6")])

# ---- 3. on flotte
q3 = Q(3, "Que font les astronautes dans la station spatiale ?", ["Ils flottent", "Ils font du ski", "Ils hibernent"], 0,
       "Question numéro trois ! Que font les astronautes dans la station spatiale ? Ils flottent, ils font du ski, ou ils hibernent ?",
       "Ils flottent ! Dans la station, tout flotte : les astronautes, les crayons, et même les gouttes d'eau.")
e3 = talk2("DANS LA STATION SPATIALE", [
    ("pompon", "Youpi, je flotte ! Pour avancer, je pousse tout doucement sur le mur avec le bout des doigts."),
    ("mini", "Mais pourquoi est-ce que tout flotte, ici ?"),
    ("pompon", "Parce que la station et nous, on tombe ensemble tout autour de la Terre, sans jamais la toucher ! Alors on a l'impression de ne plus rien peser."),
    ("pompon", "Regarde : quand je lâche de l'eau, elle fait des petites boules qui flottent. Gloup !"),
], bg_station, {"pompon": who("pompon", x=520, y=930, sc=0.85)},
    extras=lambda F, S, t: (floater("pompon", 930, 26, 1.2)(F, S, t), station_objects(F, S, t, ("crayon", "eau", "eau"))),
    lab_bg="#5f3dc4", chips_x=1450, chips_y0=660,
    chip_items=[(0, "Tout flotte !", "#5f3dc4"), (3, "L'eau fait des boules", "#1c7ed6")])

# ---- 4. le tour de la Terre
q4 = Q(4, "Combien de fois la station fait-elle le tour de la Terre en un jour ?", ["1 fois", "Environ 16 fois", "1 000 fois"], 1,
       "Question numéro quatre ! Combien de fois la station spatiale fait-elle le tour de la Terre en un seul jour ? Une fois, environ seize fois, ou mille fois ?",
       "Environ seize fois ! Elle fait un tour complet en une heure et demie, à peu près.")
e4 = talk2("TERRA LA TERRE", [
    ("terre", "Coucou, c'est moi, Terra, la Terre ! Tu vois la station spatiale ? Elle tourne autour de moi, à environ quatre cents kilomètres de haut."),
    ("terre", "Et elle va très, très vite : à peu près vingt-huit mille kilomètres à l'heure !"),
    ("mini", "Alors, les astronautes voient beaucoup de levers de soleil ?"),
    ("terre", "Oui ! Environ seize levers de soleil chaque jour. Pas facile de savoir quand c'est l'heure d'aller au lit !"),
], lambda: bg_space(3), {"terre": who("terre", x=560, y=900, sc=1.6)}, extras=orbit_fx, lab_bg="#1c7ed6",
    chips_x=1480, chips_y0=300,
    chip_items=[(0, "À environ 400 km", "#1c7ed6"), (1, "28 000 km/h", "#e8590c"), (3, "16 levers de soleil", "#f08c00")])

# ---- 5. dormir
q5 = Q(5, "Comment dorment les astronautes dans la station ?", ["Dans un sac attaché", "Dans une baignoire", "Ils ne dorment pas"], 0,
       "Question numéro cinq ! Comment dorment les astronautes dans la station ? Dans un sac de couchage attaché au mur, dans une baignoire, ou bien ils ne dorment jamais ?",
       "Dans un sac de couchage attaché au mur ! Sinon, ils flotteraient partout en dormant.")
e5 = talk2("BONNE NUIT, POMPON", [
    ("pompon", "Bonne nuit ! Je dors dans mon sac de couchage, attaché au mur, pour ne pas me promener partout pendant mon sommeil."),
    ("mini", "Debout, couché ou la tête en bas… ici, ça ne change rien !"),
    ("pompon", "Exactement ! Dans l'espace, il n'y a ni haut ni bas. Et avec tous ces levers de soleil, je mets un masque sur mes yeux."),
    ("mini", "On a déjà fait la moitié du grand quiz ! Et tout à l'heure, Pompon va te dire pourquoi les astronautes grandissent dans l'espace !"),
], lambda: bg_station(1), {"pompon": who("pompon", fn=POMPON_SAC, x=520, y=960, sc=0.85)},
    extras=lambda F, S, t: station_objects(F, S, t, ("crayon",)),
    lab_bg="#3b5bdb", chips_x=1450, chips_y0=660,
    chip_items=[(0, "Un sac attaché au mur", "#3b5bdb"), (2, "Ni haut, ni bas !", "#e8590c")])

# ---- 6. manger
q6 = Q(6, "Pourquoi les astronautes mangent-ils des galettes plutôt que du pain ?", ["Les miettes flottent", "Le pain est lourd", "Le pain fait éternuer"], 0,
       "Question numéro six ! Pourquoi les astronautes mangent-ils des galettes plutôt que du pain ? Parce que les miettes flotteraient partout, parce que le pain est trop lourd, ou parce que le pain fait éternuer ?",
       "Parce que les miettes flotteraient partout ! Elles pourraient aller dans les yeux, ou se glisser dans les machines.")
e6 = talk2("LE REPAS DE L'ESPACE", [
    ("pompon", "À table ! Moi, je mange des galettes toutes souples, sans miettes. Et mes repas sont rangés dans des petits sachets."),
    ("mini", "Et pour boire, tu prends un verre ?"),
    ("pompon", "Oh non ! L'eau sortirait du verre et s'envolerait en boules. Je bois dans une poche fermée, avec une paille."),
    ("pompon", "Miam ! Manger en flottant, c'est vraiment rigolo !"),
], bg_station, {"pompon": who("pompon", x=520, y=930, sc=0.85)},
    extras=lambda F, S, t: (floater("pompon", 930, 24, 1.3)(F, S, t),
                            station_objects(F, S, t, ("galette", "sachet:#ff922b", "eau", "sachet:#51cf66"))),
    lab_bg="#e8590c", chips_x=1450, chips_y0=660,
    chip_items=[(0, "Des galettes sans miettes", "#e8590c"), (2, "Une poche et une paille", "#1c7ed6")])

# ---- 7. la combinaison
q7 = Q(7, "À quoi sert la combinaison spatiale ?", ["Pour respirer", "Pour danser", "Pour être invisible"], 0,
       "Question numéro sept ! À quoi sert la combinaison spatiale ? Pour respirer et se protéger, pour danser, ou pour être invisible ?",
       "Pour respirer et se protéger ! Dehors, dans l'espace, il n'y a pas d'air.")
e7 = talk2("SORTIE DANS L'ESPACE", [
    ("pompon", "Je sors de la station ! Ma combinaison me donne de l'air pour respirer, et elle me protège du très chaud et du très froid."),
    ("pompon", "Elle est blanche, pour renvoyer la lumière du Soleil. C'est comme un petit vaisseau spatial, juste à ma taille !"),
    ("mini", "Et tu es bien attaché ?"),
    ("pompon", "Bien sûr ! Je suis accroché à la station par un câble très solide. Pas question de m'envoler !"),
], bg_orbite, {"pompon": who("pompon", x=600, y=860, sc=0.72)}, extras=tether_fx(860), lab_bg="#343a40",
    chips_x=1450, chips_y0=330,
    chip_items=[(0, "De l'air pour respirer", "#1c7ed6"), (1, "Blanche comme la neige", "#868e96"), (3, "Un câble solide", "#f08c00")])

# ---- 8. les premières voyageuses
q8 = Q(8, "Quels ont été les tout premiers animaux envoyés dans l'espace ?", ["Des mouches", "Des girafes", "Des escargots"], 0,
       "Question numéro huit ! Quels ont été les tout premiers animaux envoyés dans l'espace ? Des mouches, des girafes, ou des escargots ?",
       "Des mouches ! De toutes petites mouches du vinaigre, il y a très longtemps.")
e8 = talk2("MOUCHETTE LA MOUCHE", [
    ("mouche", "Bzz ! Bonjour, je suis Mouchette, une mouche du vinaigre. Je suis toute petite : à peine trois millimètres !"),
    ("mouche", "En mille neuf cent quarante-sept, des mouches comme moi ont été les tout premiers animaux envoyés dans l'espace !"),
    ("mini", "Et elles sont bien revenues ?"),
    ("mouche", "Oui ! Leur petite capsule est redescendue avec un parachute, et elles sont revenues en bonne santé. Bzz, quelle aventure !"),
], bg_haute, {"mouche": who("mouche", x=560, y=860, sc=1.05)}, extras=haute_fx, lab_bg="#f08c00",
    chips_x=1480, chips_y0=330,
    chip_items=[(0, "Environ 3 mm", "#f08c00"), (1, "1947 : dans l'espace !", "#5f3dc4"), (3, "Retour en parachute", "#e03131")])

# ---- 9. le tardigrade
q9 = Q(9, "Quel minuscule animal a résisté dehors, dans l'espace ?", ["Le tardigrade", "Le hamster", "Le poisson rouge"], 0,
       "Question numéro neuf ! Quel minuscule animal a résisté dehors, dans l'espace ? Le tardigrade, le hamster, ou le poisson rouge ?",
       "Le tardigrade ! On l'appelle aussi l'ourson d'eau.")
e9 = talk2("TARDI LE TARDIGRADE", [
    ("tardi", "Salut ! Je suis Tardi, le tardigrade. On m'appelle l'ourson d'eau. J'habite dans la mousse, et je mesure moins d'un millimètre !"),
    ("tardi", "J'ai huit petites pattes, avec des griffes au bout. Et je marche tout doucement…"),
    ("mini", "Et c'est vrai que des tardigrades sont allés dans l'espace ?"),
    ("tardi", "Oui ! En deux mille sept, des tardigrades tout secs sont restés dix jours dehors, dans l'espace. Et quand on leur a redonné de l'eau, beaucoup se sont réveillés !"),
], bg_mousse, {"tardi": who("tardi", x=560, y=1010, sc=1.0)}, extras=mousse_fx, lab_bg="#c2255c",
    chips_x=1450, chips_y0=330,
    chip_items=[(0, "Moins de 1 mm", "#c2255c"), (1, "8 pattes à griffes", "#2b8a3e"), (3, "10 jours dans l'espace", "#5f3dc4")])

# ---- 10. les traces de pas sur la Lune
q10 = Q(10, "Pourquoi les traces de pas restent-elles sur la Lune ?", ["Ni vent ni pluie", "Elles sont collées", "La Lune les redessine"], 0,
        "Question numéro dix ! Pourquoi les traces de pas des astronautes restent-elles sur la Lune ? Parce qu'il n'y a ni vent ni pluie, parce qu'elles sont collées, ou parce que la Lune les redessine chaque nuit ?",
        "Parce qu'il n'y a ni vent ni pluie sur la Lune pour les effacer !")
e10 = talk2("LUNETTE LA LUNE", [
    ("lune", "Coucou, c'est Lunette, la Lune ! En mille neuf cent soixante-neuf, des astronautes ont marché sur moi pour la première fois."),
    ("pompon", "Et regarde : les traces de leurs pas sont toujours là !"),
    ("lune", "Oui ! Chez moi, il n'y a pas d'air, donc pas de vent ni de pluie pour les effacer. Elles peuvent rester des millions d'années !"),
    ("mini", "Des traces de pas qui durent presque pour toujours !"),
], lambda: bg_moonland(1), {"lune": who("lune", x=960, y=640, sc=0.75),
                            "pompon": who("pompon", x=400, y=1010, sc=0.72, enter=("c1", -400, 1.4))},
    extras=moon_fx, lab_bg="#495057", chips_x=1500, chips_y0=430,
    chip_items=[(0, "1969 : les premiers pas", "#495057"), (2, "Pas de vent, pas de pluie", "#1c7ed6")])

# ---- 11. le secret de Pompon
q11 = Q(11, "Que se passe-t-il pour les astronautes qui restent dans l'espace ?", ["Ils grandissent un peu", "Ils deviennent verts", "Ils rétrécissent"], 0,
        "Dernière question, la numéro onze ! Que se passe-t-il pour les astronautes qui restent longtemps dans l'espace ? Ils grandissent un peu, ils deviennent tout verts, ou ils rétrécissent comme une fourmi ?",
        "Ils grandissent un peu ! Pompon va enfin te dire son secret.")
e11 = talk2("LE SECRET DE POMPON", [
    ("mini", "Regarde ! La capsule de Pompon redescend avec ses parachutes. Bienvenue sur Terre !"),
    ("pompon", "Voici mon secret ! Sur la Terre, mon dos est toujours un peu tassé. Dans l'espace, plus rien ne le tasse : alors il s'allonge !"),
    ("pompon", "Les astronautes peuvent grandir de quelques centimètres ! Mais une fois revenus sur Terre, ils retrouvent leur taille d'avant."),
    ("mini", "Le grand quiz est terminé ! Merci à tous nos amis de l'espace !"),
], bg_retour, {"pompon": who("pompon", fn=lambda b=False, m="smile": lapin(b, m, False), x=480, y=1010, sc=0.78,
                             enter=("c1", -400, 1.4))},
    extras=retour_fx, lab_bg="#2b8a3e", chips_x=1500, chips_y0=330,
    chip_items=[(1, "Le dos s'allonge", "#2b8a3e"), (2, "+ quelques centimètres", "#d6336c")])

# ================================================================ fin
s_out = outro2([
    "Alors, combien de bonnes réponses as-tu trouvées sur onze ? Huit ou plus ? Bravo, tu es prêt pour l'école des astronautes ! Et sinon, ce n'est pas grave : maintenant, tu connais plein de secrets de l'espace.",
    "Fusette, Pompon, Terra, Mouchette, Tardi et Lunette t'envoient un grand coucou depuis les étoiles !",
    "Un soir, avec un adulte, regarde le ciel : tu verras peut-être passer la station spatiale, comme une étoile qui avance ! À bientôt sur MiniWonder !",
], lambda: bg_space(2), parade=[(lambda b: fusette(b), 0.42), (lambda b: lapin(b, "smile", True), 0.45),
                                (lambda b: tardigrade(b), 0.5), (lambda b: mouchette(b), 0.55),
                                (lambda b: planet("lune", b), 0.62)], extras=space_fx)

SCENES = [s_intro, q1, e1, q2, e2, q3, e3, q4, e4, q5, e5, q6, e6, q7, e7, q8, e8, q9, e9, q10, e10, q11, e11, s_out]

STYLE = 0  # len(published.videos) % 4 = 16 % 4

if __name__ == "__main__":
    import sys
    only = set(map(int, sys.argv[1:])) if len(sys.argv) > 1 else None
    render_video("MiniWonder_17_Les_fusees_et_les_astronautes", SCENES, "/home/claude/mw/out/fusees",
                 music_fn=music_for(SCENES, STYLE), sfx_fn=music2.sfx, music_gain=0.5, duck_depth=0.6, only=only)
