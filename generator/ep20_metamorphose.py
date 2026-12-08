"""Épisode 20 (aventure) : De la chenille au papillon.
Mini suit Gourmandine la chenille de l'œuf jusqu'au papillon. En chemin : Coxi la coccinelle (qui a été une larve),
Croâline la grenouille et Têtou le têtard (l'autre grande métamorphose), puis Azur le papillon. Tous parlent."""
import math, random, os, sys
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep16_insectes import chenille
from ep10_squelette import coccinelle
from ep05_cinq_sens import papillon

OL = "#3a2e2a"
ST = {"wing": 1.0, "hidden": False, "legs": 0, "chry": 0}


def reset():
    ST.update(wing=1.0, hidden=False, legs=0, chry=0)


# ================================================================ décors
def _leaf(p, cx, cy, rx, ry, ang, col="#69db7c", vein="#2b8a3e"):
    p.poly(rot_ell(cx, cy, rx, ry, ang), col, OL, 5)
    a = math.radians(ang)
    dx, dy = rx * math.cos(a), rx * math.sin(a)
    p.line([(cx - dx * 0.95, cy - dy * 0.95), (cx + dx * 0.95, cy + dy * 0.95)], vein, 5)
    for k in (-0.5, 0.0, 0.5):
        bx, by = cx + dx * k, cy + dy * k
        for s in (-1, 1):
            p.line([(bx, by), (bx + dx * 0.25 - s * ry * 0.6 * math.sin(a), by + dy * 0.25 + s * ry * 0.6 * math.cos(a))],
                   vein, 3)


@lru_cache(None)
def bg_jardin(v=0):
    """Le jardin à hauteur de chenille. v=0 matin, v=2 fleurs au soleil."""
    top, bot = (("#9ee6ff", "#effcff"), None, ("#ffe3a3", "#fff9e6"))[v]
    img = to_img(vgrad(top, bot))
    p = Pen(W, H, 2)
    rnd = random.Random(20 + v)
    hills(p, 820, 50, ("#b2f2bb", None, "#c3fae8")[v], 4 + v, 0.8)
    hills(p, 900, 35, ("#8ce99a", None, "#96f2d7")[v], 7 + v, 1.3)
    p.rect(0, 960, W, H, 0, "#5c940d")
    hills(p, 965, 14, "#74b816", 11, 2.2)
    for _ in range(40):
        p.circ(rnd.uniform(0, W), rnd.uniform(985, H), rnd.uniform(3, 7), "#4c7a0a")
    # grandes tiges et feuilles sur les côtés
    for x, lean in ((120, 30), (1790, -40)):
        p.stroke([(x, H + 10), (x + lean * 0.5, 600), (x + lean, 180)], "#2f9e44", 26, 18, OL, 4)
    for cx, cy, ang in ((250, 420, -25), (-10, 620, 20), (1660, 360, 205), (1920, 640, 160), (260, 820, -10),
                        (1680, 820, 190)):
        _leaf(p, cx, cy, 170, 70, ang)
    if v == 2:
        for x, y, col in ((560, 520, "#ff8fab"), (1340, 470, "#b197fc"), (950, 600, "#ffa94d")):
            p.line([(x, y), (x + 10, 965)], "#2f9e44", 12)
            for k in range(8):
                aa = k * math.pi / 4
                p.ell(x + 52 * math.cos(aa), y + 52 * math.sin(aa), 36, 36, col, OL, 3)
            p.circ(x, y, 34, "#ffe066", OL, 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_feuille():
    """Gros plan sur le dessous d'une feuille (scène de l'œuf)."""
    img = to_img(vgrad("#c3fae8", "#e6fcf5"))
    p = Pen(W, H, 2)
    rnd = random.Random(5)
    for _ in range(14):   # feuilles floues au loin
        p.ell(rnd.uniform(0, W), rnd.uniform(80, 520), rnd.uniform(90, 180), rnd.uniform(40, 70), (140, 220, 160, 90))
    pts = rot_ell(820, 1020, 1250, 470, -4)
    p.poly(pts, "#82c91e", OL, 7)
    p.poly(rot_ell(820, 1060, 1150, 360, -4), "#94d82d")
    p.line([(-300, 1070), (1950, 960)], "#5c940d", 14)
    for x in range(-100, 1900, 260):
        y = 1070 - (x + 300) * 110 / 2250
        p.line([(x, y), (x + 190, y - 230)], "#5c940d", 7)
        p.line([(x, y), (x + 190, y + 200)], "#5c940d", 7)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_branche(v=1):
    """Une branche en haut de l'écran (scènes de la chrysalide). v=1 fin de journée, v=2 matin."""
    top, bot = (None, ("#ffc9a8", "#fff0f6"), ("#a5d8ff", "#f1f9ff"))[v]
    img = to_img(vgrad(top, bot))
    p = Pen(W, H, 2)
    if v == 1:
        p.circ(1580, 760, 150, (255, 224, 102, 120))
        p.circ(1580, 760, 110, "#ffe066")
    hills(p, 870, 45, ("#d8f5a2" if v == 2 else "#e9c46a"), 3 + v, 0.8)
    p.rect(0, 950, W, H, 0, "#5c940d")
    hills(p, 955, 14, "#74b816", 12, 2.2)
    # la branche
    p.stroke([(-40, 150), (500, 175), (1000, 160), (1420, 120)], "#8d5a32", 46, 30, OL, 5)
    p.stroke([(1000, 160), (1180, 60), (1300, -20)], "#8d5a32", 26, 18, OL, 4)
    for cx, cy, ang in ((180, 95, -15), (1250, 210, 25), (1460, 80, -30), (1120, 40, 40)):
        _leaf(p, cx, cy, 120, 48, ang)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_mare(v=0):
    """La mare : ciel et roseaux en haut, l'eau en coupe en bas. v = position du nénuphar principal."""
    img = to_img(vgrad("#b5e8ff", "#eefaff")).convert("RGBA")
    p1 = Pen(W, H, 2)
    hills(p1, 470, 40, "#a9e34b", 6, 0.7)
    img.alpha_composite(p1.done())
    img.paste(to_img(vgrad("#4cc3d9", "#167a8f", H - 560)).convert("RGBA"), (0, 560))
    p = Pen(W, H, 2)
    for i, x in enumerate(list(range(20, 330, 34)) + list(range(1620, 1920, 34))):
        h = 260 + (i * 47) % 160
        p.stroke([(x, 565), (x + ((i % 3) - 1) * 18, 560 - h)], "#2f9e44", 12, 7)
        if i % 3 == 0:
            p.ell(x + ((i % 3) - 1) * 18, 560 - h + 30, 12, 40, "#8d5a32", OL, 3)
    p.rect(0, 1000, W, H, 0, "#c9a86a")
    rnd = random.Random(8)
    for _ in range(40):
        p.ell(rnd.uniform(0, W), rnd.uniform(1010, H), rnd.uniform(10, 22), rnd.uniform(6, 12), "#a5875a")
    for x in (180, 640, 1180, 1560, 1800):   # plantes d'eau
        for k in range(3):
            p.stroke([(x + k * 22, 1010), (x + k * 22 + 30 * math.sin(k + x), 820 - k * 40)], "#2b8a3e", 10, 5)
    for _ in range(16):
        x, y = rnd.uniform(80, W - 80), rnd.uniform(640, 980)
        p.circ(x, y, rnd.uniform(6, 14), (255, 255, 255, 90), (255, 255, 255, 150), 2)
    # surface
    pts = [(x, 560 + 6 * math.sin(x / 40)) for x in range(0, W + 20, 20)]
    p.stroke(pts, "#e3fafc", 8)
    padx = (480, 300)[v]
    for x, rx in ((padx, 190), (1240, 130)):
        p.ell(x, 575, rx, rx * 0.28, "#40c057", OL, 5)
        p.poly([(x, 575), (x + rx * 0.9, 560), (x + rx * 0.9, 590)], "#38b2c9")
    p.circ(1300, 548, 26, "#ffdeeb", OL, 3)
    p.circ(1300, 548, 11, "#ffe066")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_cahier():
    """Page de cahier d'école pour les schémas."""
    img = to_img(vgrad("#fffdf3", "#fff4d6"))
    p = Pen(W, H, 2)
    for y in range(60, H, 56):
        p.line([(0, y), (W, y)], (120, 160, 220, 70), 2)
    p.line([(130, 0), (130, H)], (240, 90, 90, 150), 4)
    for x, y, col in ((60, 120, "#ffa94d"), (60, 980, "#69db7c"), (1860, 90, "#74c0fc")):
        p.circ(x, y, 18, col)
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ personnages
@lru_cache(None)
def grenouille(blink=False, mouth_state="smile"):
    """Croâline la grenouille, assise, vue de face."""
    p = Pen(560, 480)
    g, dk, lt = "#69db7c", "#2f9e44", "#e9fac8"
    for s in (-1, 1):   # cuisses repliées
        p.ell(280 + s * 165, 380, 105, 72, g, OL, 6)
        p.ell(280 + s * 225, 452, 62, 18, dk, OL, 4)
    p.ell(280, 320, 175, 140, g, OL, 6)
    p.ell(280, 370, 112, 85, lt)
    for x, y, r in ((150, 300, 16), (410, 290, 14), (200, 230, 10), (370, 225, 11)):
        p.circ(x, y, r, dk)
    for s in (-1, 1):   # bras et doigts
        p.stroke([(280 + s * 95, 380), (280 + s * 90, 440)], g, 34, 30, OL, 4)
        for k in (-1, 0, 1):
            p.circ(280 + s * 90 + k * 16, 452, 11, g, OL, 3)
    for s in (-1, 1):   # yeux sur le dessus de la tête
        p.circ(280 + s * 92, 160, 68, g, OL, 6)
        p.circ(280 + s * 92, 160, 48, "#ffffff")
        eye(p, 280 + s * 92, 162, 30, closed=blink)
    cheek(p, 165, 265, 20)
    cheek(p, 395, 265, 20)
    if mouth_state == "open":
        art.mouth(p, 280, 262, 40, "open")
    else:
        p.arc(280, 255, 95, 42, 15, 165, OL, 7)
    return p.done()


@lru_cache(None)
def tetard(blink=False, mouth_state="smile", legs=0):
    """Têtou le têtard, de profil vers la droite. legs=1 : pattes arrière."""
    p = Pen(560, 320)
    body, belly = "#7d6b45", "#d9c58f"
    # queue avec nageoire
    p.poly(rot_ell(185, 165, 160, 52, -4), (125, 107, 69, 150), OL, 4)
    p.stroke([(330, 170), (180, 165), (40, 150)], body, 30, 6)
    if legs:
        for s in (0, 1):
            p.stroke([(300, 215 + s * 6), (260 + s * 18, 258), (300 + s * 18, 282)], body, 14, 10, OL, 3)
            p.ell(306 + s * 18, 284, 16, 7, body, OL, 2)
    p.ell(400, 165, 132, 108, body, OL, 6)
    p.ell(410, 200, 92, 58, belly)
    p.ell(360, 110, 40, 18, (255, 255, 255, 70))
    for k in range(3):   # fentes des branchies
        p.arc(310 + k * 14, 170, 10, 22, 300, 420, "#5a4a2c", 3)
    p.circ(452, 122, 36, "#ffffff", OL, 4)
    eye(p, 458, 124, 24, look=(4, 0), closed=blink)
    cheek(p, 488, 178, 14)
    art.mouth(p, 505, 190, 16, mouth_state)
    return p.done()


@lru_cache(None)
def chrysa(state=0, size=1.0):
    """Chrysalide de Gourmandine : 0 verte et endormie, 1 plus sombre (bientôt l'éclosion), 2 vide et ouverte."""
    p = Pen(240, 420)
    p.rect(108, 0, 132, 40, 6, "#ffffff", "#ced4da", 2)  # tapis de soie
    p.line([(120, 30), (120, 70)], "#adb5bd", 6)
    col = ("#8ce99a", "#2f6f4a", (233, 245, 219, 150))[state]
    p.ell(120, 230, 82, 160, col, OL, 5)
    if state < 2:
        p.ell(92, 170, 16, 45, (255, 255, 255, 100))
        for x in (75, 98, 120, 142, 165):
            p.circ(x, 118 + abs(x - 120) * 0.2, 7, "#fab005", OL, 2)
        for x, y in ((90, 330), (150, 330), (120, 352)):
            p.circ(x, y, 6, "#fab005", OL, 2)
        eye(p, 95, 230, 14, closed=True)
        eye(p, 145, 230, 14, closed=True)
        cheek(p, 80, 262, 11)
        cheek(p, 160, 262, 11)
        p.arc(120, 262, 14, 9, 20, 160, OL, 4)
    else:
        p.poly([(80, 380), (120, 290), (160, 380)], "#fff9db", OL, 3)
    img = p.done()
    if size != 1.0:
        img = img.resize((int(240 * size), int(420 * size)), Image.LANCZOS)
    return img


@lru_cache(None)
def gpapillon(blink=False, mouth_state="smile", wing=1.0):
    """Gourmandine devenue papillon : corps vert, ailes orange et jaunes à pois verts, antennes à boules orange.
    wing < 1 : ailes encore froissées et petites."""
    p = Pen(600, 500)
    w = wing
    wrink = w < 0.95
    for sx in (-1, 1):
        fx, fy = 300 + sx * (40 + 95 * w), 230 - 55 * w
        hx, hy = 300 + sx * (35 + 75 * w), 320 + 15 * w
        p.poly(rot_ell(fx, fy, 140 * w, 108 * w, sx * 25), "#ff922b" if not wrink else "#ffc078", OL, 5)
        p.poly(rot_ell(hx, hy, 100 * w, 80 * w, -sx * 25), "#ffd43b" if not wrink else "#ffe8a3", OL, 5)
        if wrink:
            for k in range(3):
                p.arc(fx, fy - 30 * w + k * 30 * w, 80 * w, 20 * w, 200, 340, "#e8590c", 3)
        else:
            p.circ(fx + sx * 25, fy - 15, 30, "#51cf66", OL, 3)
            p.circ(fx - sx * 40, fy + 40, 18, "#ffffff")
            p.circ(hx + sx * 10, hy + 10, 22, "#51cf66", OL, 3)
            p.arc(fx, fy, 105, 75, 200 if sx < 0 else 200, 340, "#e8590c", 4)
    for sx in (-1, 1):
        for k, (dx, dy) in enumerate(((60, 410), (75, 440), (60, 470))):
            x0 = 300 + sx * 18
            p.stroke([(x0, 300 + k * 30), (300 + sx * (dx - 15), dy - 30), (300 + sx * dx, dy)], OL, 6)
            p.circ(300 + sx * dx, dy, 9, "#51cf66", OL, 2)
    p.ell(300, 310, 34, 130, "#51cf66", OL, 4)
    for y in (260, 300, 340, 380):
        p.arc(300, y, 28, 10, 20, 160, "#2b8a3e", 4)
    for sx in (-1, 1):
        p.stroke(bezier((300 + sx * 18, 95), (300 + sx * 30, 50), (300 + sx * 60, 20)), OL, 6)
        p.circ(300 + sx * 62, 18, 14, "#ff922b", OL, 3)
    p.circ(300, 140, 62, "#51cf66", OL, 5)
    p.ell(280, 105, 22, 11, (255, 255, 255, 100))
    eye(p, 276, 132, 15, closed=blink)
    eye(p, 324, 132, 15, closed=blink)
    cheek(p, 258, 165, 11)
    cheek(p, 342, 165, 11)
    art.mouth(p, 300, 166, 16, mouth_state)
    return p.done()


@lru_cache(None)
def chenille_pendue(blink=False, mouth_state="smile"):
    return chenille(blink, mouth_state).rotate(-90, resample=Image.BICUBIC, expand=True)


@lru_cache(None)
def old_skin():
    im = chenille(False, "smile")
    g = im.convert("L").convert("RGBA")
    a = im.split()[3].point(lambda v: int(v * 0.5))
    g.putalpha(a)
    return g


@lru_cache(None)
def larve_cox():
    """Coxi quand elle était larve : allongée, piquante, comme un tout petit alligator."""
    p = Pen(460, 220)
    segs = [(70, 120, 30), (115, 116, 36), (165, 112, 42), (220, 110, 46), (275, 110, 46), (325, 112, 40)]
    for x, y, r in segs[2:]:
        for s in (-1, 1):
            p.stroke([(x, y + 20), (x + s * 14, y + 62), (x + s * 24, y + 80)], OL, 6)
    for i, (x, y, r) in enumerate(segs):
        p.circ(x, y, r, "#495057", OL, 4)
        for dx in (-r * 0.4, r * 0.4):
            p.poly([(x + dx - 8, y - r * 0.8), (x + dx, y - r - 14), (x + dx + 8, y - r * 0.8)], "#343a40", OL, 2)
        if i in (2, 4):
            p.circ(x, y - 6, 12, "#ff922b")
    p.circ(380, 108, 36, "#343a40", OL, 4)
    eye(p, 370, 100, 10, closed=False)
    eye(p, 396, 100, 10, closed=False)
    p.arc(386, 122, 10, 6, 20, 160, "#ffffff", 3)
    return p.done()


@lru_cache(None)
def oeuf(crack=0):
    p = Pen(140, 180)
    p.ell(70, 100, 52, 72, "#fff3bf", OL, 4)
    for dx in (-30, -12, 6, 24):
        p.arc(70 + dx, 100, 6, 62, 270, 450, (230, 200, 120, 160), 3)
    p.ell(52, 70, 12, 20, (255, 255, 255, 160))
    if crack:
        p.stroke([(25, 70), (45, 55), (60, 75), (80, 52), (98, 72), (115, 60)], OL, 4)
    return p.done()


@lru_cache(None)
def blank():
    return Image.new("RGBA", (4, 4), (0, 0, 0, 0))


@lru_cache(None)
def zzz(size=60):
    p = Pen(size, size, 2)
    p.text((size / 2, size / 2), "z", "Fredoka-Bold.ttf", size * 0.9, "#7048e8", stroke=4, sfill="#ffffff")
    return p.done()


@lru_cache(None)
def arrow_r(size=110, ang=0):
    p = Pen(140, 80, 2)
    p.poly([(5, 28), (85, 28), (85, 8), (135, 40), (85, 72), (85, 52), (5, 52)], "#ffa94d", OL, 4)
    im = p.done().resize((size, int(size * 80 / 140)), Image.LANCZOS)
    return im.rotate(ang, resample=Image.BICUBIC, expand=True) if ang else im


# ================================================================ distribution
GOURM = lambda b=False, m="smile": chenille(b, m)
PENDUE = lambda b=False, m="smile": chenille_pendue(b, m)
GPAP = lambda b=False, m="smile": blank() if ST["hidden"] else gpapillon(b, m, ST["wing"])
COXI = lambda b=False, m="smile": coccinelle(b, m)
AZUR = lambda b=False, m="smile": papillon(b, m)
CROA = lambda b=False, m="smile": grenouille(b, m)
TETOU = lambda b=False, m="smile": tetard(b, m, ST["legs"])

CAST = {
    "gourmandine": dict(fn=GOURM, voice=(1.02, 1.16), name="Gourmandine la chenille", tag="#2b8a3e"),
    "coxi": dict(fn=COXI, voice=(0.9, 1.42), name="Coxi la coccinelle", tag="#e03131"),
    "azur": dict(fn=AZUR, voice="tres_aigu", name="Azur le papillon", tag="#1c7ed6"),
    "croaline": dict(fn=CROA, voice=(1.06, 0.97), name="Croâline la grenouille", tag="#2f9e44"),
    "tetou": dict(fn=TETOU, voice=(0.96, 1.32), name="Têtou le têtard", tag="#7d6b45"),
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


def garden_fx(F, S, t):
    reset()
    butterflies(F, t, [(620, 240), (1300, 190)], seed=S.idx)
    drift_clouds(F, t, 2, 110, seed=S.idx, scale=0.55)


def bubbles(F, t, xs=(700, 1100, 1500), seed=4):
    rnd = random.Random(seed)
    for i, x0 in enumerate(xs):
        for j in range(3):
            u = ((t * 0.25 + j / 3 + i * 0.17) % 1.0)
            F.put(_bubble(), x0 + 20 * math.sin(t * 2 + j), 990 - u * 420, sc=0.6 + 0.4 * u, alpha=1 - u * 0.7)


@lru_cache(None)
def _bubble():
    p = Pen(40, 40, 2)
    p.circ(20, 20, 16, (255, 255, 255, 60), (255, 255, 255, 200), 3)
    p.circ(14, 14, 4, (255, 255, 255, 220))
    return p.done()


# ================================================================ scènes
def intro_fx(F, S, t):
    garden_fx(F, S, t)
    k = back_out(prog(t, 1.6, 0.6), 2.0)
    if t > 1.6:
        sx, sy, rot, hop = dance_params(S, t, 0.6)
        F.put(chenille(blinking(t, 2), "smile"), 1560, H - 40 - hop + (1 - k) * 300, 0.4, rot=rot, anchor="b", sx=sx, sy=sy)
    if t > 2.4:
        k2 = back_out(prog(t, 2.4, 0.6), 2.0)
        F.put(gpapillon(blinking(t, 5), "smile", 1.0), 1700 + 50 * math.sin(t * 1.2), 300 + 30 * math.sin(t * 2),
              0.32 * max(0.05, k2))


s_intro = intro2("De la chenille au papillon", [
    "Une petite chenille qui devient un papillon… comment est-ce possible ? Reste jusqu'au bout : tu sauras aussi avec quoi un papillon goûte sa nourriture !",
    "Coucou, c'est Mini ! Aujourd'hui, je pars pour une aventure presque magique : de la chenille au papillon !",
    "Mon amie Gourmandine va se transformer sous nos yeux… et une grenouille va nous confier son secret. En route !",
], lambda: bg_jardin(0), title_cue=1, extras=intro_fx, title_ol="#2b8a3e")


# ---- 1. le rêve de Gourmandine
def leaf_fx(F, S, t):
    garden_fx(F, S, t)
    F.put(_bitten(min(3, int(max(0, t - 0.8) / 2.0))), 980, 900)


@lru_cache(None)
def _bitten(bite=0):
    p = Pen(400, 270)
    p.poly(rot_ell(200, 135, 180, 95, -12), "#94d82d", OL, 5)
    p.line([(30, 170), (370, 100)], "#5c940d", 6)
    img = p.done()
    if bite:
        from PIL import ImageDraw
        d = ImageDraw.Draw(img)
        for k in range(bite):
            cx, cy = 80 + k * 55, 70 - k * 8
            d.ellipse([cx - 38, cy - 38, cx + 38, cy + 38], fill=(0, 0, 0, 0))
    return img


d_reve = talk2("LE RÊVE DE GOURMANDINE", [
    ("mini", "Oh ! Qui grignote cette grande feuille, là ? Bonjour, Gourmandine !"),
    ("gourmandine", "Miam ! Bonjour Mini ! Bonjour les amis ! Vous vous souvenez de moi ? Je suis Gourmandine, la chenille."),
    ("mini", "Tu as l'air toute rêveuse, aujourd'hui."),
    ("gourmandine", "Oui… Tu connais mon ami Azur, le papillon ? Avant, il était une chenille, comme moi. Alors moi aussi, un jour, je voudrais voler !"),
    ("mini", "J'ai une idée : on va vivre ta transformation ensemble, du début jusqu'à la fin !"),
    ("gourmandine", "Youpi ! Une grande aventure ! Mais d'abord, je vais vous raconter comment tout a commencé."),
], lambda: bg_jardin(0), {"gourmandine": who("gourmandine", x=520, y=1000, sc=0.9)}, extras=leaf_fx,
    lab_bg="#2b8a3e", chips_x=1440, chips_y0=330,
    chip_items=[(3, "Son rêve : voler !", "#f08c00"), (4, "Une aventure à deux", "#1c7ed6")])


# ---- 2. l'œuf
def egg_actor(world, S, t, shift):
    reset()
    x = 700 - 300 * shift
    sx, sy, rot, hop = dance_params(S, t, 0.15)
    tc, te = S.cue(3), S.cue(4)
    if t < te + 0.6:
        shrink = 1 - 0.85 * ease_in_out(prog(t, te + 0.8, 3.5))
        world.put(oeuf(1 if t > tc + 0.2 else 0), x, 640 - hop * 0.2, sc=2.3 * shrink if t > te else 2.3,
                  rot=(math.sin(t * 30) * 6 if tc - 0.4 < t < tc + 0.6 else 0))
    else:
        shrink = 1 - 0.85 * ease_in_out(prog(t, te + 0.8, 3.5))
        if shrink > 0.18:
            world.put(oeuf(1), x - 30, 700, sc=2.3 * shrink)
    if t > tc + 0.6:
        k = ease_out(prog(t, tc + 0.6, 1.2))
        world.put(chenille(blinking(t, 1), "smile"), x + 60 + 90 * k, 830, sc=0.32 * max(0.1, k), anchor="b")
    pop(world, label("1 mm environ", 44, "#f08c00"), x, 400, t, S.cue(1) + 0.4, 1 - 0.3 * shift)


e_oeuf = topic2("TOUT A COMMENCÉ PAR UN ŒUF", [
    "Il y a quelques semaines, une maman papillon s'est posée sur cette plante.",
    "Elle a pondu un œuf, à peine plus gros qu'une tête d'épingle, sous une feuille.",
    "Elle choisit toujours une plante que sa future chenille aime manger. Comme ça, à la naissance, le repas est déjà servi !",
    "Quelques jours plus tard… crac ! L'œuf s'ouvre, et une toute petite chenille sort.",
    "Et devine quel est son tout premier repas ? La coquille de son œuf ! Miam !",
], bg_feuille, egg_actor, lab_bg="#f08c00", chips_x=1460, chips_y0=330,
    chip_items=[(1, "Un œuf minuscule", "#f08c00"), (2, "Sur la bonne plante", "#2b8a3e"),
                (3, "Crac ! Il éclot", "#1c7ed6")],
    fact=(4, "Chez beaucoup de papillons, comme le monarque, la chenille commence par manger la coquille de son œuf !"),
    fact_cx=1300)


# ---- 3. elle mange
d_miam = talk2("MIAM ! ENCORE DES FEUILLES !", [
    ("gourmandine", "Depuis, je mange, je mange, je mange ! Presque toute la journée !"),
    ("mini", "Et tu manges n'importe quelle feuille ?"),
    ("gourmandine", "Oh non ! Chaque sorte de chenille a ses plantes préférées. La chenille du monarque, par exemple, mange seulement les feuilles de l'asclépiade."),
    ("mini", "Et tout ce repas, ça te fait grandir ?"),
    ("gourmandine", "Énormément ! Je suis bien plus grande que le jour de ma naissance. Mais il y a un petit problème…"),
    ("mini", "Lequel ?"),
    ("gourmandine", "Ma peau, elle, ne grandit pas ! Elle devient toute serrée !"),
], lambda: bg_jardin(0), {"gourmandine": who("gourmandine", x=520, y=1000, sc=0.95)}, extras=leaf_fx,
    lab_bg="#5c940d", chips_x=1460, chips_y0=330,
    chip_items=[(0, "Elle mange sans arrêt", "#5c940d"), (2, "Ses plantes préférées", "#2b8a3e"),
                (6, "Peau trop serrée !", "#e8590c")])


# ---- 4. la mue
def molt_actor(world, S, t, shift):
    reset()
    t1 = S.cue(1)
    k = ease_in_out(prog(t, t1, 2.2))
    sx, sy, rot, hop = dance_params(S, t, 0.25)
    if t < t1:
        sq = 1 + 0.03 * math.sin(t * 9)
        world.put(chenille(blinking(t, 2), "smile"), 760, 900 - hop, 0.75, anchor="b", sx=sq, sy=1 / sq)
    else:
        world.put(old_skin(), 760 - 520 * k, 900, 0.75, anchor="b", alpha=1 - 0.7 * k)
        world.put(chenille(blinking(t, 2), "smile"), 760 + 60 * k, 900 - hop, 0.75 + 0.2 * k, anchor="b",
                  rot=rot * 0.5)
    if t > t1 + 0.6:
        pop(world, label("Vieille peau", 44, "#868e96"), 380, 610, t, t1 + 1.6)
        pop(world, label("Peau neuve !", 44, "#2b8a3e"), 900, 560, t, t1 + 2.0)


e_mue = topic2("TROP PETITE, MA PEAU !", [
    "Quand sa peau devient trop petite, la chenille fait quelque chose d'étonnant : une mue.",
    "Sa vieille peau s'ouvre… et la chenille en sort, avec une peau toute neuve, plus grande !",
    "C'est un peu comme quitter un pyjama devenu trop petit.",
    "La chenille du monarque change de peau quatre fois en grandissant. Et la cinquième fois… c'est pour devenir une chrysalide !",
], lambda: bg_jardin(0), molt_actor, lab_bg="#7048e8", chips_x=1500, chips_y0=330, extras=garden_fx,
    chip_items=[(0, "La mue", "#7048e8"), (2, "Comme un pyjama", "#1c7ed6"), (3, "4 mues, puis…", "#e8590c")])


# ---- 5. Coxi compte les pattes
def coxi_fx(F, S, t):
    garden_fx(F, S, t)
    if t > S.cue(4) - 0.1:
        pop(F, larve_cox(), 1060, 500, t, S.cue(4) - 0.1, 0.75)
        pop(F, label("Coxi, toute petite", 40, "#495057"), 1060, 395, t, S.cue(4) + 0.3)


d_coxi = talk2("COXI COMPTE LES PATTES", [
    ("coxi", "Coucou Gourmandine ! Coucou Mini ! C'est moi, Coxi la coccinelle !"),
    ("mini", "Coxi ! Dis-nous, combien de pattes a Gourmandine ? Elle en a tellement !"),
    ("coxi", "Six vraies pattes, tout devant, comme tous les insectes ! Les autres, ce sont des fausses pattes, toutes molles, avec de petits crochets pour bien s'accrocher."),
    ("gourmandine", "C'est vrai ! Et quand je serai un papillon, je n'aurai plus que six pattes."),
    ("coxi", "Tu sais, moi aussi, je me suis transformée ! Quand j'étais petite, j'étais une larve allongée et piquante, qui ressemblait à un tout petit alligator !"),
    ("mini", "Incroyable ! Personne ne t'aurait reconnue !"),
    ("coxi", "Et déjà, quand j'étais larve, je mangeais des pucerons, pour protéger les plantes du jardin !"),
], lambda: bg_jardin(0), {
    "gourmandine": who("gourmandine", x=420, y=1000, sc=0.7),
    "coxi": who("coxi", x=1060, y=1000, sc=0.75, flip=True, enter=("c0", 2300, 1.5)),
}, extras=coxi_fx, lab_bg="#e03131", chips_x=1560, chips_y0=330,
    chip_items=[(2, "6 vraies pattes", "#e03131"), (3, "+ fausses pattes", "#2b8a3e")])


# ---- 6. le fil de soie
def silk_fx(F, S, t):
    reset()
    F.put(_silk_pad(), 800, 172)
    if t > S.cue(4) - 0.2:
        for i in range(3):
            u = ((t * 0.4 + i / 3) % 1.0)
            F.put(zzz(56), 920 + 40 * u + 10 * i, 420 - u * 160, sc=0.6 + 0.5 * u, alpha=1 - u)


@lru_cache(None)
def _silk_pad():
    p = Pen(90, 40, 2)
    p.ell(45, 20, 40, 14, "#ffffff", "#ced4da", 2)
    return p.done()


d_soie = talk2("LE FIL DE SOIE", [
    ("mini", "Gourmandine, tu es devenue très grande ! Mais… que fais-tu, accrochée à cette branche ?"),
    ("gourmandine", "Je suis prête ! Regarde : je fabrique de la soie, grâce à de petites glandes près de ma bouche. Je tisse un petit tapis, et je m'y accroche avec mes pattes arrière."),
    ("gourmandine", "Ensuite, je me laisse pendre, la tête en bas, en forme de J… pendant environ une journée."),
    ("mini", "Et après ?"),
    ("gourmandine", "Après, je change de peau une dernière fois, et je deviens une chrysalide ! Je vais faire une très, très longue sieste…"),
    ("mini", "Fais de beaux rêves, Gourmandine ! Pendant qu'elle se transforme, allons voir une autre championne de la transformation. Et tout à l'heure… le grand quiz !"),
], lambda: bg_branche(1), {"gourmandine": who("gourmandine", fn=PENDUE, x=800, y=172 + 680, sc=0.88)},
    extras=silk_fx, lab_bg="#ae3ec9", chips_x=1440, chips_y0=330,
    chip_items=[(1, "La soie", "#ae3ec9"), (2, "Pendue en J", "#f08c00")])


# ---- 7. la chrysalide
def chry_actor(world, S, t, shift):
    reset()
    x = 800 - 220 * shift
    k = ease_in_out(prog(t, S.cue(0) + 0.6, 1.2))
    sway = math.sin(t * 1.3) * 3
    world.put(_silk_pad(), x, 172)
    if k < 1:
        world.put(chenille_pendue(False, "smile"), x, 172 + 680 * 0.88, 0.88, anchor="b", alpha=1 - k)
    if k > 0:
        im = chrysa(0)
        world.put(im, x, 160 + 420 * 1.35, 1.35, anchor="b", alpha=k, rot=sway)
        sparkle_burst(world, x, 450, t, S.cue(0) + 0.6, 12, 240, seed=7)
    if t > S.cue(2):
        for i in range(4):   # petites étincelles « chantier » autour
            a = t * 1.5 + i * math.pi / 2
            world.put(art.mini_star(34, WIPE_COLS[i]), x + 190 * math.cos(a), 440 + 230 * math.sin(a))


e_chry = topic2("LA CHRYSALIDE", [
    "Regarde ! La peau de Gourmandine s'est ouverte une dernière fois. Dessous : une chrysalide verte, avec de petits points dorés.",
    "De l'extérieur, la chrysalide ne bouge presque pas. On dirait qu'il ne se passe rien…",
    "Mais dedans, c'est un énorme chantier ! Le corps de la chenille se transforme complètement.",
    "Des ailes, de longues pattes, des antennes et une trompe se forment petit à petit.",
    "Ce grand changement s'appelle la métamorphose. Chez le monarque, la chrysalide dure environ une à deux semaines.",
], lambda: bg_branche(1), chry_actor, lab_bg="#2f9e44", chips_x=1460, chips_y0=330,
    chip_items=[(0, "La chrysalide", "#2f9e44"), (2, "Un énorme chantier", "#e8590c"),
                (3, "Ailes, pattes, trompe…", "#1c7ed6")],
    fact=(4, "Métamorphose veut dire « changement de forme ». La chenille et le papillon sont le même animal !"),
    fact_cx=1300)


# ---- 8. Croâline la grenouille
def mare_fx(F, S, t):
    reset()
    bubbles(F, t)


d_croa = talk2("CROÂLINE LA GRENOUILLE", [
    ("mini", "Nous voici au bord de la mare. Coâ… coâ… Mais qui chante comme ça ?"),
    ("croaline", "C'est moi ! Croâline, la grenouille ! Bienvenue dans ma mare !"),
    ("mini", "Croâline, on m'a dit que toi aussi, tu as fait une métamorphose ?"),
    ("croaline", "Oh oui ! Quand je suis née, je n'avais pas de pattes du tout ! Je vivais sous l'eau, comme un petit poisson."),
    ("croaline", "Ma maman avait pondu ses œufs dans l'eau. Ils ressemblaient à des petites billes de gelée, avec un point noir au milieu."),
    ("mini", "Et de ces œufs sont sortis…"),
    ("croaline", "Des têtards ! Regarde, mon petit cousin arrive justement !"),
], lambda: bg_mare(0), {"croaline": who("croaline", x=480, y=600, sc=0.75)}, extras=mare_fx, lab_bg="#2f9e44",
    chips_x=1440, chips_y0=300,
    chip_items=[(3, "Pas de pattes !", "#e8590c"), (4, "Des œufs dans l'eau", "#1c7ed6")])


# ---- 9. Têtou le têtard
def tetou_fx(F, S, t):
    reset()
    bubbles(F, t, (1150, 1500))
    ST["legs"] = 1 if t > S.cue(3) + 2.2 else 0


d_tetou = talk2("TÊTOU LE TÊTARD", [
    ("tetou", "Blub ! Salut ! Je suis Têtou, le têtard ! Je nage en remuant ma grande queue."),
    ("mini", "Et comment fais-tu pour respirer sous l'eau ?"),
    ("tetou", "Avec mes branchies ! Comme les poissons, je respire dans l'eau."),
    ("tetou", "Et je mange des algues. Miam ! Oh, regarde : mes pattes arrière commencent à pousser !"),
    ("croaline", "Ensuite, ce seront tes pattes avant. Puis ta queue va rapetisser, rapetisser… jusqu'à disparaître !"),
    ("croaline", "Et tes poumons vont se former. Alors tu pourras respirer l'air, et sauter hors de l'eau, comme moi !"),
    ("tetou", "Super ! J'ai hâte de sauter sur un nénuphar !"),
], lambda: bg_mare(1), {
    "tetou": who("tetou", x=760, y=920, sc=0.8),
    "croaline": who("croaline", x=300, y=600, sc=0.6, enter=("c4", -300, 1.3)),
}, extras=tetou_fx, lab_bg="#7d6b45", chips_x=1460, chips_y0=300,
    chip_items=[(2, "Des branchies", "#1c7ed6"), (3, "Pattes arrière d'abord", "#7d6b45"),
                (5, "Puis des poumons", "#2f9e44")])


# ---- 10. du têtard à la grenouille
FROG = [(1, "Œufs", 300), (2, "Têtard", 640), (3, "Pattes arrière", 980), (4, "4 pattes", 1320), (5, "Grenouille !", 1640)]


@lru_cache(None)
def frog_eggs():
    p = Pen(220, 160, 2)
    rnd = random.Random(2)
    for _ in range(14):
        x, y = rnd.uniform(40, 180), rnd.uniform(40, 120)
        p.circ(x, y, 24, (220, 245, 255, 200), "#74c0fc", 2)
        p.circ(x, y, 7, "#212529")
    return p.done()


@lru_cache(None)
def froglet():
    """Petite grenouille avec un reste de queue."""
    im = tetard(False, "smile", 1)
    return im


def frog_actor(world, S, t, shift):
    reset()
    for k, (ci, txt, x) in enumerate(FROG):
        t0 = S.cue(ci) - 0.1
        if t < t0:
            continue
        sx, sy, rot, hop = dance_params(S, t, 0.3, k * 0.2)
        if k == 0:
            sp, sc = frog_eggs(), 1.0
        elif k == 1:
            sp, sc = tetard(blinking(t, 1), "smile", 0), 0.5
        elif k == 2:
            sp, sc = tetard(blinking(t, 2), "smile", 1), 0.5
        elif k == 3:
            sp, sc = grenouille(blinking(t, 3), "smile"), 0.32
            world.put(_tail_stub(), x - 95, 560 - hop * 0.4)
        else:
            sp, sc = grenouille(blinking(t, 4), "smile"), 0.45
        pop(world, sp, x, 520 - hop * 0.4, t, t0, sc, rot=rot * 0.5)
        pop(world, label(txt, 42, ("#1c7ed6", "#7d6b45", "#e8590c", "#ae3ec9", "#2f9e44")[k]), x, 740, t, t0 + 0.3)
        if k:
            pop(world, arrow_r(80), x - 170, 520, t, t0 - 0.2)
    if t > S.cue(5):
        pop(world, label("Plusieurs semaines", 50, "#f08c00"), 980, 260, t, S.cue(5) + 1.5)


@lru_cache(None)
def _tail_stub():
    p = Pen(120, 60, 2)
    p.poly([(115, 20), (10, 30), (115, 45)], (125, 107, 69, 200), OL, 3)
    return p.done()


e_frog = topic2("DU TÊTARD À LA GRENOUILLE", [
    "Résumons la transformation de la grenouille, étape par étape.",
    "Un : des œufs, pondus dans l'eau.",
    "Deux : un têtard, avec une queue et des branchies.",
    "Trois : les pattes arrière poussent.",
    "Quatre : les pattes avant apparaissent, et la queue rapetisse.",
    "Cinq : une petite grenouille, qui respire avec ses poumons ! Tout ça prend plusieurs semaines.",
], bg_cahier, frog_actor, lab_bg="#1c7ed6", mini_pos=(W - 140, H - 110))


# ---- 11. la grande sortie
def sortie_fx(F, S, t):
    reset()
    t1, t3, t4 = S.cue(1), S.cue(3), S.cue(4)
    F.put(_silk_pad(), 800, 172)
    if t < t1 - 0.3:
        wig = math.sin(t * 14) * 5 if t > S.cue(0) + 2.0 else 0
        F.put(chrysa(1), 800, 160 + 420 * 1.1, 1.1, anchor="b", rot=wig)
        ST["hidden"] = True
    else:
        F.put(chrysa(2), 800, 160 + 420 * 1.1, 1.1, anchor="b")
        sparkle_burst(F, 800, 800, t, t1 - 0.3, 14, 260, seed=3)
        ST["wing"] = round(0.45 + 0.55 * ease_in_out(prog(t, t3 + 0.5, 3.0)), 1)


d_sortie = talk2("LA GRANDE SORTIE !", [
    ("mini", "Revenons voir Gourmandine… Oh ! La chrysalide a changé de couleur ! Et elle bouge !"),
    ("gourmandine", "Ouf ! Je suis sortie ! Mais… oh non ! Mes ailes sont toutes froissées et toutes mouillées !"),
    ("mini", "Ne t'inquiète pas, c'est normal ! Tous les papillons sortent comme ça."),
    ("gourmandine", "Je pousse un liquide dans les petites veines de mes ailes… Regarde, elles se déplient !"),
    ("mini", "Bravo ! Maintenant, il faut attendre qu'elles sèchent et qu'elles durcissent. Cela prend une heure, ou même plus."),
    ("gourmandine", "Je reste bien accrochée, et je patiente…"),
    ("gourmandine", "Ça y est ! Je suis un papillon ! Mon rêve s'est réalisé !"),
], lambda: bg_branche(2), {"gourmandine": who("gourmandine", fn=GPAP, x=1120, y=1000, sc=0.75,
                                                name="Gourmandine le papillon", tag="#f08c00")},
    extras=sortie_fx, lab_bg="#f08c00", chips_x=1640, chips_y0=330,
    chip_items=[(1, "Ailes froissées", "#e8590c"), (3, "Elles se déplient", "#1c7ed6"),
                (4, "Elles sèchent", "#2f9e44")])


# ---- 12. Azur et le premier repas
def repas_fx(F, S, t):
    garden_fx(F, S, t)


d_repas = talk2("LE PREMIER REPAS", [
    ("azur", "Bravo, Gourmandine ! Bienvenue chez les papillons !"),
    ("gourmandine", "Azur ! J'ai faim… mais je ne peux plus croquer de feuilles !"),
    ("azur", "C'est normal ! Maintenant, tu as une trompe. Déroule-la comme une paille, et bois le nectar des fleurs !"),
    ("gourmandine", "Slurp ! C'est sucré ! Et… hé ! Je sens le goût de la fleur avec mes pieds !"),
    ("azur", "Eh oui ! Les papillons ont des capteurs de goût sous leurs pattes."),
    ("mini", "Et vos ailes sont couvertes de minuscules écailles, rangées comme les tuiles d'un toit. C'est pour ça qu'il ne faut jamais toucher les ailes d'un papillon !"),
    ("gourmandine", "Allez, Azur, on s'envole ! Youpi, je vole !"),
], lambda: bg_jardin(2), {
    "gourmandine": who("gourmandine", fn=lambda b=False, m="smile": gpapillon(b, m, 1.0), x=560, y=520, sc=0.62,
                       name="Gourmandine le papillon", tag="#f08c00"),
    "azur": who("azur", x=1180, y=470, sc=0.6, enter=("c0", 2300, 1.5)),
}, extras=repas_fx, lab_bg="#1c7ed6", chips_x=1500, chips_y0=580, mini_pos=(W - 160, 200),
    chip_items=[(2, "Une trompe-paille", "#e64980"), (4, "Le goût sous les pattes", "#f08c00"),
                (5, "Des ailes à écailles", "#7048e8")])


# ---- 13. le cycle
CYCLE = [(1, "Œuf", 0), (2, "Chenille", 1), (2, "Chrysalide", 2), (2, "Papillon", 3)]


def cycle_actor(world, S, t, shift):
    reset()
    cx, cy, R = 800, 560, 300
    sx, sy, rot, hop = dance_params(S, t, 0.3)
    times = [S.cue(1) + 0.2, S.cue(2) + 0.1, S.cue(2) + 1.8, S.cue(2) + 3.6]
    for k, (ci, txt, pos) in enumerate(CYCLE):
        a = -math.pi / 2 + pos * math.pi / 2
        x, y = cx + R * math.cos(a), cy + R * 0.85 * math.sin(a)
        t0 = times[k]
        sp, sc = ((oeuf(0), 1.0), (chenille(blinking(t, 1), "smile"), 0.3), (chrysa(0), 0.5),
                  (gpapillon(blinking(t, 2), "smile", 1.0), 0.33))[k]
        pop(world, sp, x, y - hop * 0.3, t, t0, sc)
        if pos == 0:
            lx, ly = x + 190, y
        elif pos == 2:
            lx, ly = x + 210, y + 20
        else:
            lx, ly = x, y + 115
        pop(world, label(txt, 42, ("#f08c00", "#2b8a3e", "#2f9e44", "#e8590c")[k]), lx, ly, t, t0 + 0.3)
        a2 = a + math.pi / 4
        pop(world, arrow_r(90, round(-math.degrees(a2) - 90)),
            cx + R * 1.0 * math.cos(a2), cy + R * 0.85 * math.sin(a2), t, t0 + 0.6)
    if t > S.cue(3):
        pop(world, label("1 mois environ", 46, "#7048e8"), cx, cy, t, S.cue(3) + 2.0)


e_cycle = topic2("LE GRAND CERCLE DE LA VIE", [
    "Et l'histoire ne s'arrête pas là !",
    "Un jour, Gourmandine pondra à son tour de tout petits œufs, sur la plante préférée de ses futures chenilles.",
    "Des œufs sortiront des chenilles, qui deviendront des chrysalides… puis des papillons !",
    "Et tout recommence, comme une grande roue. C'est le cycle de vie du papillon. En été, chez le monarque, il dure environ un mois.",
], bg_cahier, cycle_actor, lab_bg="#7048e8", mini_pos=(W - 160, H - 140), chips_x=1520, chips_y0=330,
    chip_items=[(3, "Le cycle de vie", "#7048e8")])


# ---- 14. récap
def recap_fx(F, S, t):
    garden_fx(F, S, t)


d_recap = talk2("RÉCAPITULONS !", [
    ("mini", "Récapitulons notre grande aventure, avec tous nos amis !"),
    ("gourmandine", "Tout commence par un tout petit œuf, pondu sur la bonne plante."),
    ("coxi", "La chenille mange, grandit, et change de peau plusieurs fois !"),
    ("gourmandine", "Puis elle devient une chrysalide… et dedans, elle se transforme en papillon !"),
    ("tetou", "Le têtard nage avec sa queue et respire avec ses branchies !"),
    ("croaline", "Puis ses pattes poussent, sa queue disparaît, et il devient une grenouille !"),
    ("azur", "Et le papillon boit avec sa trompe, et goûte avec ses pattes !"),
    ("mini", "Bravo à tous ! Et maintenant… place au quiz !"),
], lambda: bg_jardin(2), {
    "coxi": who("coxi", x=230, y=1010, sc=0.5),
    "tetou": who("tetou", x=560, y=1010, sc=0.45),
    "croaline": who("croaline", x=900, y=1010, sc=0.45),
    "gourmandine": who("gourmandine", fn=lambda b=False, m="smile": gpapillon(b, m, 1.0), x=560, y=560, sc=0.45,
                       name="Gourmandine le papillon", tag="#f08c00"),
    "azur": who("azur", x=1200, y=560, sc=0.45),
}, extras=recap_fx, lab_bg="#e8590c", mini_pos=(W - 170, 230))


q1 = quiz2(1, "Quel est le premier repas de la petite chenille ?", ["Une fleur", "La coquille de son œuf", "Une pomme"], 1, [
    "Question numéro un ! Quel est le tout premier repas de la petite chenille ? Une fleur, la coquille de son œuf, ou une pomme ?",
    "La coquille de son œuf ! C'est son premier repas.",
])
q2 = quiz2(2, "Sous l'eau, le têtard respire avec…", ["Ses branchies", "Son nez", "Sa queue"], 0, [
    "Question numéro deux ! Sous l'eau, avec quoi le têtard respire-t-il ? Ses branchies, son nez, ou sa queue ?",
    "Avec ses branchies, comme les poissons ! Têtou te l'a dit.",
])
q3 = quiz2(3, "Avec quoi le papillon sent-il le goût ?", ["Ses ailes", "Ses antennes", "Ses pattes"], 2, [
    "Dernière question ! Le papillon peut sentir le goût d'une fleur avec une partie étonnante de son corps. Laquelle ? Ses ailes, ses antennes, ou ses pattes ?",
    "Avec ses pattes ! Il a des capteurs de goût dessous. C'était la réponse à ma question du début !",
])


def out_fx(F, S, t):
    garden_fx(F, S, t)
    F.put(gpapillon(blinking(t, 4), "smile", 1.0), 330 + 60 * math.sin(t * 1.1), 330 + 40 * math.sin(t * 2.1), 0.3)
    F.put(papillon(blinking(t, 6), "smile"), 1590 + 60 * math.sin(t * 1.3 + 1), 300 + 40 * math.sin(t * 1.9), 0.3)


s_out = outro2([
    "Bravo ! Tu as suivi toute la métamorphose de Gourmandine, du petit œuf jusqu'au papillon !",
    "Si tu vois une chenille ou un têtard, observe-le bien, sans le toucher… il prépare peut-être, lui aussi, une grande transformation !",
    "Gourmandine, Azur, Coxi, Croâline et Têtou te disent : à très vite sur MiniWonder !",
], lambda: bg_jardin(2), parade=[(lambda b: coccinelle(b), 0.45), (lambda b: tetard(b), 0.42),
                                 (lambda b: grenouille(b), 0.42), (lambda b: chenille(b), 0.36)], extras=out_fx)

SCENES = [s_intro, d_reve, e_oeuf, d_miam, e_mue, d_coxi, d_soie, e_chry, d_croa, d_tetou, e_frog, d_sortie,
          d_repas, e_cycle, d_recap, q1, q2, q3, s_out]

STYLE = 3  # len(published.videos) % 4 = 19 % 4
NAME = "MiniWonder_20_De_la_chenille_au_papillon"
OUT = "/home/claude/mw/out/metamorphose"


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
