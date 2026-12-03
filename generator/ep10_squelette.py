"""Épisode 10 (exploration) : Notre squelette et nos muscles.
Osselet le petit os guide Mini dans le corps ; Zaza la girafe, Hopla le kangourou, Ella l'éléphante,
Octave le poulpe et Coxi la coccinelle parlent de leurs os (ou de leur absence d'os !) et de leurs muscles."""
import math, random, os, sys
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep07_ocean import poulpe as _poulpe

OL = "#3a2e2a"
SKIN, SKIN_D = "#f7c8a0", "#e0a578"
SHIRT, SHORTS = "#ff922b", "#4dabf7"
BONE, BONE_OL = "#fffdf5", "#8f9bb3"
XR_BODY, XR_OL = (140, 205, 255, 120), "#4dabf7"
HL = "#ffd43b"
MUSCLE, MUSCLE_D = "#ff6b6b", "#c92a2a"


# ================================================================ décors
@lru_cache(None)
def bg_gym(v=0):
    """Le gymnase de Mini : espaliers, tapis, ballons, cerceaux, parquet."""
    wall = ("#d0ebff", "#ffffff") if v == 0 else ("#fff0f6", "#ffffff")
    img = to_img(vgrad(*wall))
    p = Pen(W, H, 2)
    # fanions
    cols = ["#ff6b6b", "#ffd43b", "#51cf66", "#4dabf7", "#845ef7"]
    pts = [(x, 40 + 30 * math.sin(math.pi * x / W)) for x in range(0, W + 1, 20)]
    p.line(pts, "#868e96", 3)
    for i in range(20):
        x = 50 + i * 96
        y = 40 + 30 * math.sin(math.pi * x / W)
        p.poly([(x - 26, y), (x + 26, y), (x, y + 50)], cols[i % 5], OL, 2)
    # espaliers à gauche
    for x in (90, 410):
        p.rect(x - 14, 150, x + 14, 810, 8, "#d9954c", OL, 4)
    for y in range(200, 800, 62):
        p.rect(90, y - 8, 410, y + 8, 8, "#f0b56b", OL, 3)
    # cerceaux accrochés au mur
    for x, col in ((1580, "#ff6b6b"), (1680, "#51cf66"), (1780, "#845ef7")):
        p.circ(x, 330, 70, None, col, 12)
    p.rect(1520, 240, 1840, 252, 6, "#adb5bd", OL, 2)
    # parquet
    p.rect(0, 800, W, H, 0, "#f0b56b")
    for y in (850, 910, 980, 1050):
        p.line([(0, y), (W, y)], "#d9954c", 4)
    p.arc(W / 2, 1000, 520, 120, 180, 360, "#ffffff", 8)
    # tapis bleus
    p.poly([(520, 860), (900, 860), (940, 940), (480, 940)], "#339af0", OL, 4) if v == 0 else \
        p.poly([(1040, 860), (1420, 860), (1460, 940), (1000, 940)], "#f783ac", OL, 4)
    # ballons
    for x, y, r, col in ((1460, 790, 46, "#ff6b6b"), (1560, 798, 38, "#ffd43b"), (300, 795, 40, "#51cf66")):
        p.circ(x, y, r, col, OL, 4)
        p.arc(x, y, r * 0.7, r, 100, 260, (255, 255, 255, 160), 5)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_bodyroom():
    """La salle du corps humain : papier peint à petits os et petits cœurs, tapis rond, plante."""
    img = to_img(vgrad("#e6fcf5", "#ffffff"))
    p = Pen(W, H, 2)
    rnd = random.Random(3)
    for j in range(5):
        for i in range(12):
            x = 80 + i * 165 + (80 if j % 2 else 0)
            y = 180 + j * 140
            if (i + j) % 2:
                p.rect(x - 22, y - 5, x + 22, y + 5, 4, (195, 235, 220, 255))
                for sx in (-1, 1):
                    for sy in (-1, 1):
                        p.circ(x + sx * 24, y + sy * 7, 8, (195, 235, 220, 255))
            else:
                p.circ(x - 9, y - 4, 11, (255, 214, 224, 255))
                p.circ(x + 9, y - 4, 11, (255, 214, 224, 255))
                p.poly([(x - 19, y), (x + 19, y), (x, y + 20)], (255, 214, 224, 255))
    p.rect(-10, 780, W + 10, 800, 0, "#63e6be", OL, 3)
    p.rect(0, 800, W, H, 0, "#c3fae8")
    p.ell(W / 2, 960, 640, 90, "#ffec99", OL, 4)
    p.ell(W / 2, 960, 560, 70, "#ffd43b")
    # plante en pot à gauche
    for a in (-50, -20, 10, 40):
        aa = math.radians(a - 90)
        p.poly(rot_ell(110 + 80 * math.cos(aa), 640 + 80 * math.sin(aa), 70, 22, a - 90, 30), "#51cf66", OL, 3)
    p.poly([(60, 650), (160, 650), (145, 790), (75, 790)], "#e8804a", OL, 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_outback():
    """Le bush australien : terre rouge, eucalyptus, touffes d'herbe dorée."""
    img = to_img(vgrad("#74c0fc", "#ffe8cc"))
    s = art.sun(240, face=False)
    img.alpha_composite(s, (1520, 50))
    p = Pen(W, H, 2)
    hills(p, 620, 50, "#f4a77a", 31, 0.6)
    hills(p, 700, 35, "#e8804a", 32, 1.0)
    p.rect(0, 820, W, H, 0, "#d9622b")
    hills(p, 800, 20, "#d9622b", 33, 1.2)
    rnd = random.Random(12)
    for x, sc in ((150, 1.0), (1320, 0.8), (1780, 1.1)):
        top = 820 - 520 * sc
        p.stroke(bezier((x, 830), (x - 20 * sc, 700), (x + 30 * sc, 560), (x, top + 80 * sc), 30), "#e9ecef", 40 * sc, 22 * sc, OL, 3)
        for k in range(9):
            bx = x + rnd.uniform(-170, 170) * sc
            by = top + rnd.uniform(-20, 140) * sc
            p.ell(bx, by, 95 * sc, 55 * sc, "#8fbc8f" if k % 2 else "#6f9f78", OL, 3)
    for _ in range(40):
        x, y = rnd.uniform(0, W), rnd.uniform(850, H)
        for k in range(7):
            a = math.radians(-160 + k * 23)
            p.line([(x, y), (x + 38 * math.cos(a), y + 38 * math.sin(a))], "#f2c14e", 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_shore():
    """Le bord de mer : ciel, mer au loin, sable, une flaque entre les rochers, une feuille sur un rocher."""
    img = to_img(vgrad("#8fd3ff", "#e7f5ff"))
    p = Pen(W, H, 2)
    p.rect(0, 520, W, 700, 0, "#339af0")
    for y in (560, 610, 660):
        for x in range(0, W, 160):
            p.arc(x + (y % 3) * 40, y, 40, 10, 200, 340, "#d0ebff", 4)
    hills(p, 700, 25, "#ffe8a3", 41, 1.2)
    p.rect(0, 760, W, H, 0, "#ffe8a3")
    rnd = random.Random(5)
    for _ in range(60):
        p.circ(rnd.uniform(0, W), rnd.uniform(780, H), rnd.uniform(2, 4), "#e6c86a")
    # rochers + flaque à gauche
    for x, y, rx, ry in ((130, 900, 150, 90), (720, 920, 130, 80), (980, 860, 170, 120), (1150, 930, 110, 70)):
        p.ell(x, y, rx, ry, "#adb5bd", OL, 4)
        p.ell(x - rx * 0.3, y - ry * 0.4, rx * 0.35, ry * 0.2, (255, 255, 255, 90))
    p.ell(430, 960, 300, 85, "#4dabf7", OL, 5)
    p.ell(400, 945, 220, 50, "#74c0fc")
    # coquillages
    for x, y in ((1300, 1000), (1700, 980), (600, 1040)):
        p.poly([(x - 22, y + 10), (x, y - 20), (x + 22, y + 10)], "#ffc9c9", OL, 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ personnages
@lru_cache(None)
def osselet(blink=False, mouth_state="smile"):
    """Osselet : un petit os tout rond et joyeux, avec des bras et des baskets."""
    p = Pen(380, 560)
    cx = 190
    # petits bras
    for s in (-1, 1):
        p.stroke([(cx + s * 50, 260), (cx + s * 110, 300), (cx + s * 130, 250)], "#fff3d6", 16, 14, OL, 4)
        p.circ(cx + s * 132, 244, 16, "#fff3d6", OL, 4)
    # baskets
    for s in (-1, 1):
        p.rect(cx + s * 62 - 48, 492, cx + s * 62 + 48, 540, 22, "#ff6b6b", OL, 4)
        p.rect(cx + s * 62 - 48, 525, cx + s * 62 + 48, 540, 8, "#ffffff", OL, 3)
    # l'os
    for x, y in ((cx - 58, 80), (cx + 58, 80), (cx - 58, 450), (cx + 58, 450)):
        p.circ(x, y, 66, BONE, OL, 5)
    p.rect(cx - 62, 80, cx + 62, 450, 30, BONE, OL, 5)
    for x, y in ((cx - 58, 80), (cx + 58, 80), (cx - 58, 450), (cx + 58, 450)):
        p.circ(x, y, 60, BONE)
    p.rect(cx - 56, 70, cx + 56, 460, 26, BONE)
    p.ell(cx - 80, 58, 22, 12, (255, 255, 255, 255))
    p.ell(cx - 30, 300, 10, 70, (230, 225, 210, 160))
    eye(p, cx - 26, 220, 20, closed=blink)
    eye(p, cx + 26, 220, 20, closed=blink)
    cheek(p, cx - 42, 262, 13)
    cheek(p, cx + 42, 262, 13)
    art.mouth(p, cx, 268, 18, mouth_state)
    return p.done()


@lru_cache(None)
def kangourou(blink=False, mouth_state="smile"):
    """Hopla le kangourou (tourné vers la droite) : grandes pattes, grosse queue, poche sur le ventre."""
    p = Pen(600, 720)
    fur, fur_d, belly = "#d08a4f", "#b06d35", "#f6d7b0"
    # queue
    p.stroke(bezier((190, 560), (120, 620), (60, 660), (10, 690), 40), fur_d, 70, 26, OL, 5)
    # pied arrière
    p.ell(300, 680, 150, 30, fur_d, OL, 5)
    # cuisse
    p.ell(240, 560, 120, 110, fur_d, OL, 5)
    # corps
    p.poly(rot_ell(310, 420, 135, 200, 15, 60), fur, OL, 5)
    p.poly(rot_ell(345, 450, 80, 150, 15, 50), belly)
    p.arc(345, 520, 70, 45, 10, 170, "#c9925a", 5)   # la poche
    # bras
    for dx in (0, 40):
        p.stroke([(390 + dx, 380), (440 + dx, 430), (460 + dx, 410)], fur, 24, 18, OL, 4)
    # tête
    hx, hy = 380, 190
    for ex, ang in ((330, -18), (395, 12)):
        p.poly(rot_ell(ex, 70, 32, 80, ang, 40), fur, OL, 5)
        p.poly(rot_ell(ex, 78, 16, 56, ang, 30), "#f4b8b8")
    p.circ(hx, hy, 100, fur, OL, 5)
    p.ell(hx + 80, hy + 40, 66, 48, belly, OL, 4)
    p.ell(hx + 135, hy + 28, 16, 12, OL)
    eye(p, hx + 10, hy - 10, 21, closed=blink)
    eye(p, hx + 70, hy - 14, 18, closed=blink)
    cheek(p, hx - 30, hy + 40, 15)
    art.mouth(p, hx + 95, hy + 62, 18, mouth_state)
    return p.done()


@lru_cache(None)
def coccinelle(blink=False, mouth_state="smile"):
    """Coxi la coccinelle (vue de face, un peu d'en haut) : carapace rouge à sept points."""
    p = Pen(460, 420)
    cx = 230
    # pattes
    for s in (-1, 1):
        for k, y in enumerate((210, 270, 330)):
            p.stroke([(cx + s * 140, y), (cx + s * 200, y + 10 + k * 8), (cx + s * 215, y + 40)], OL, 10, 8)
    # antennes
    for s in (-1, 1):
        p.stroke(bezier((cx + s * 30, 70), (cx + s * 40, 20), (cx + s * 80, 10), (cx + s * 95, 20), 20), OL, 7, 6)
        p.circ(cx + s * 96, 20, 13, OL)
    # carapace
    p.ell(cx, 260, 175, 140, "#f03e3e", OL, 6)
    p.line([(cx, 160), (cx, 398)], OL, 6)
    for x, y, r in ((cx, 165, 26), (cx - 95, 230, 24), (cx + 95, 230, 24), (cx - 70, 320, 26),
                    (cx + 70, 320, 26), (cx - 130, 290, 16), (cx + 130, 290, 16)):
        p.circ(x, y, r, "#2b2b2b")
    p.ell(cx - 90, 190, 34, 16, (255, 255, 255, 120))
    # tête
    p.circ(cx, 115, 82, "#2b2b2b", OL, 5)
    for s in (-1, 1):
        p.circ(cx + s * 32, 105, 26, "#ffffff")
    eye(p, cx - 32, 107, 18, closed=blink)
    eye(p, cx + 32, 107, 18, closed=blink)
    cheek(p, cx - 55, 145, 13)
    cheek(p, cx + 55, 145, 13)
    art.mouth(p, cx, 150, 17, mouth_state, "#ffffff")
    return p.done()


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


OSSELET, HOPLA, COXI = map(F_, (osselet, kangourou, coccinelle))
ZAZA = F_(art.giraffe)
ELLA = F_(art.elephant)
OCTAVE = lambda b=False, m="smile": _poulpe(b, m, 0)

CAST = {
    "osselet": dict(fn=OSSELET, voice=(1.0, 1.15), name="Osselet le petit os", tag="#7048e8"),
    "zaza": dict(fn=ZAZA, voice=(1.04, 1.04), name="Zaza la girafe", tag="#e67700"),
    "hopla": dict(fn=HOPLA, voice=(0.98, 1.12), name="Hopla le kangourou", tag="#d9480f"),
    "ella": dict(fn=ELLA, voice="doux", name="Ella l'éléphante", tag="#845ef7"),
    "octave": dict(fn=OCTAVE, voice="moyen", name="Octave le poulpe", tag="#7048e8"),
    "coxi": dict(fn=COXI, voice=(0.9, 1.42), name="Coxi la coccinelle", tag="#e03131"),
}


def who(key, **k):
    d = dict(CAST[key])
    d.update(k)
    return d


# ================================================================ l'enfant (normal ou « en radiographie »)
def _bone(p, a, b, w, col=BONE, ol=BONE_OL):
    """Un os entre a et b : tige + deux petites bosses à chaque bout."""
    (x0, y0), (x1, y1) = a, b
    ang = math.atan2(y1 - y0, x1 - x0) + math.pi / 2
    dx, dy = math.cos(ang) * w * 0.45, math.sin(ang) * w * 0.45
    for (x, y) in (a, b):
        for s in (-1, 1):
            p.circ(x + s * dx, y + s * dy, w * 0.55, col, ol, 2)
    p.line([a, b], ol, w + 4)
    p.line([a, b], col, w)
    for (x, y) in (a, b):
        for s in (-1, 1):
            p.circ(x + s * dx, y + s * dy, w * 0.55 - 2, col)


@lru_cache(None)
def kid_body(xray=False, hl=""):
    """Enfant de face, SANS les bras (dessinés à part pour pouvoir tourner). 420x900. Épaules en (95,300) et (325,300)."""
    p = Pen(420, 900)
    cx = 210
    if not xray:
        for s in (-1, 1):   # jambes
            p.rect(cx + s * 50 - 34, 540, cx + s * 50 + 34, 840, 30, SKIN, OL, 4)
            p.rect(cx + s * 50 - 46, 830, cx + s * 50 + 46, 880, 22, "#845ef7", OL, 4)
        p.rect(cx - 110, 500, cx + 110, 640, 30, SHORTS, OL, 4)
        p.rect(cx - 30, 240, cx + 30, 290, 10, SKIN, OL, 4)
        p.rect(cx - 120, 270, cx + 120, 560, 50, SHIRT, OL, 5)
        p.circ(cx, 400, 40, "#ffd43b", OL, 3)
        p.poly(art.rot_ell(cx, 400, 22, 22, 0, 5), "#ffffff")
    else:
        for s in (-1, 1):
            p.rect(cx + s * 50 - 34, 540, cx + s * 50 + 34, 840, 30, XR_BODY, XR_OL, 4)
            p.rect(cx + s * 50 - 46, 830, cx + s * 50 + 46, 880, 22, XR_BODY, XR_OL, 4)
        p.rect(cx - 30, 240, cx + 30, 290, 10, XR_BODY, XR_OL, 4)
        p.rect(cx - 120, 270, cx + 120, 600, 50, XR_BODY, XR_OL, 5)
        # colonne vertébrale
        col_sp = HL if hl == "spine" else BONE
        for k in range(14):
            y = 250 + k * 22
            p.rect(cx - 15, y, cx + 15, y + 16, 6, col_sp, BONE_OL, 2)
        # côtes
        col_r = HL if hl == "ribs" else BONE
        for k in range(6):
            y = 320 + k * 30
            for s in (-1, 1):
                pts = [(cx + s * (18 + 85 * math.sin(math.pi * u / 2)), y + 30 * u * u) for u in [i / 10 for i in range(11)]]
                pts = [(cx + s * 18, y)] + [(cx + s * (18 + 82 * math.sin(math.pi * min(1, u * 1.2) / 2)), y - 8 + 40 * u * u)
                                             for u in [i / 12 for i in range(13)]]
                p.line(pts, BONE_OL, 13)
                p.line(pts, col_r, 9)
        # clavicules
        for s in (-1, 1):
            _bone(p, (cx + s * 18, 290), (cx + s * 108, 300), 12)
        # bassin
        p.poly([(cx - 95, 540), (cx - 30, 575), (cx + 30, 575), (cx + 95, 540), (cx + 75, 610),
                (cx + 20, 625), (cx - 20, 625), (cx - 75, 610)], BONE, BONE_OL, 3)
        p.circ(cx, 590, 18, XR_BODY)
        # jambes
        col_f = HL if hl == "femur" else BONE
        for s in (-1, 1):
            _bone(p, (cx + s * 55, 625), (cx + s * 50, 715), 20, col_f)
            p.circ(cx + s * 50, 728, 14, BONE, BONE_OL, 2)        # rotule
            _bone(p, (cx + s * 50, 745), (cx + s * 50, 830), 18)
            p.ell(cx + s * 50, 858, 34, 14, BONE, BONE_OL, 2)
    # tête (toujours normale, avec un visage)
    hy = 150
    if xray and hl == "skull":
        p.circ(cx, hy, 128, (255, 212, 59, 120))
        p.circ(cx, hy, 128, None, HL, 8)
    p.circ(cx, hy, 110, SKIN, OL, 5)
    p.poly(rot_ell(cx - 20, hy - 82, 105, 50, -8, 40), "#8d5524", OL, 4)
    p.circ(cx + 70, hy - 70, 34, "#8d5524", OL, 4)
    eye(p, cx - 38, hy + 5, 17)
    eye(p, cx + 38, hy + 5, 17)
    cheek(p, cx - 66, hy + 45, 15)
    cheek(p, cx + 66, hy + 45, 15)
    art.mouth(p, cx, hy + 52, 20, "smile")
    return p.done()


@lru_cache(None)
def kid_arm(xray=False):
    """Bras qui pend vers le bas depuis le centre de l'image (= l'épaule) : on peut le faire tourner."""
    p = Pen(600, 600)
    c = 300
    if not xray:
        p.stroke([(c, c), (c, c + 230)], SKIN, 52, 46, OL, 4)
        p.circ(c, c + 250, 32, SKIN, OL, 4)
        p.rect(c - 34, c - 30, c + 34, c + 80, 24, SHIRT, OL, 4)
    else:
        p.stroke([(c, c), (c, c + 230)], XR_BODY, 52, 46)
        p.circ(c, c + 250, 32, XR_BODY, XR_OL, 3)
        _bone(p, (c, c + 8), (c, c + 120), 14)
        _bone(p, (c - 6, c + 135), (c - 6, c + 225), 9)
        _bone(p, (c + 7, c + 135), (c + 7, c + 225), 9)
        for k in range(4):
            p.line([(c - 15 + k * 10, c + 240), (c - 15 + k * 10, c + 268)], BONE, 6)
    return p.done()


def draw_kid(F, x, y_feet, sc, xray=False, hl="", aL=0.0, aR=0.0, hop=0.0, rot=0.0, front=False):
    """Dessine l'enfant : pieds en (x, y_feet). aL/aR : angle des bras (0 = le long du corps).
    front=True : le bras droit (aR) passe devant le corps (main sur la poitrine)."""
    top = y_feet - hop - 900 * sc
    arm = kid_arm(xray)
    arms = [(-1, aL), (1, aR)]
    for sx, a in arms if not front else arms[:1]:
        F.put(arm, x + sx * 117 * sc, top + 300 * sc, sc, rot=-sx * a)
    F.put(kid_body(xray, hl), x, y_feet - hop, sc, anchor="b", rot=rot)
    if front:
        F.put(arm, x + 117 * sc, top + 300 * sc, sc, rot=-aR)


# ================================================================ objets
@lru_cache(None)
def bone_sprite(length=500, w=60, col=BONE, angle=0):
    p = Pen(length + 2 * w, 3 * w)
    _bone(p, (w, 1.5 * w), (length + w, 1.5 * w), w, col)
    img = p.done()
    return img.rotate(angle, expand=True, resample=Image.BICUBIC) if angle else img


@lru_cache(None)
def stapes(size=160):
    """L'étrier, le plus petit os du corps (dessiné en très grand !)."""
    p = Pen(200, 200)
    p.poly([(50, 170), (150, 170), (150, 150), (50, 150)], BONE, BONE_OL, 4)
    p.stroke(bezier((60, 150), (60, 60), (95, 40), (100, 40), 30), BONE, 18, 14, BONE_OL, 3)
    p.stroke(bezier((140, 150), (140, 60), (105, 40), (100, 40), 30), BONE, 18, 14, BONE_OL, 3)
    p.circ(100, 32, 18, BONE, BONE_OL, 3)
    return p.done().resize((size, size), Image.LANCZOS)


@lru_cache(None)
def rice(size=60):
    p = Pen(100, 60)
    p.poly(rot_ell(50, 30, 42, 18, -10, 30), "#ffffff", "#ced4da", 3)
    return p.done().resize((size, int(size * 0.6)), Image.LANCZOS)


@lru_cache(None)
def loupe(size=420):
    p = Pen(420, 420)
    p.stroke([(290, 290), (395, 395)], "#845ef7", 40, 40, OL, 4)
    p.circ(170, 170, 150, (231, 245, 255, 150), OL, 10)
    p.circ(170, 170, 138, None, "#adb5bd", 6)
    p.arc(170, 170, 110, 110, 200, 250, (255, 255, 255, 220), 10)
    return p.done().resize((size, size), Image.LANCZOS)


@lru_cache(None)
def hand_xray(size=520):
    """Une main « en radiographie » : 8 os du poignet, 5 du métacarpe, 14 phalanges = 27 os."""
    p = Pen(500, 600)
    # silhouette de la main
    p.rect(140, 300, 380, 560, 70, XR_BODY, XR_OL, 4)
    fingers = [(170, 70, 3), (230, 40, 3), (290, 55, 3), (345, 110, 3)]   # (x bout, y bout, phalanges)
    for x, y, n in fingers:
        p.stroke([(x + 5, 320), (x, y)], XR_BODY, 56, 50)
    p.stroke([(160, 470), (60, 330)], XR_BODY, 60, 52)
    # os du poignet (8)
    for k in range(8):
        p.circ(205 + (k % 4) * 37, 520 + (k // 4) * 32, 15, BONE, BONE_OL, 2)
    # doigts : métacarpe + 3 phalanges
    for x, y, n in fingers:
        bx0, by0 = x + 5, 490
        _bone(p, (bx0, by0), (x + 4, 330), 14)
        L = (330 - y - 20) / 3
        for k in range(3):
            y0 = 320 - k * L
            _bone(p, (x + 3, y0 - 6), (x + 2, y0 - L + 10), 12 - k)
    # pouce : métacarpe + 2 phalanges
    _bone(p, (200, 490), (145, 420), 14)
    _bone(p, (135, 405), (100, 360), 12)
    _bone(p, (90, 345), (66, 315), 10)
    return p.done().resize((int(size * 500 / 600), size), Image.LANCZOS)


@lru_cache(None)
def arm_flex(k=0):
    """Bras vu de côté : épaule en haut, coude, avant-bras qui se plie (k=0 tendu .. 10 plié).
    On voit les os, le biceps (devant) et le triceps (derrière)."""
    p = Pen(720, 820)
    sx, sy = 300, 110
    ex, ey = 300, 440
    a = math.radians(-90 + 0 + 14 * k)   # 0 : vers le bas (90°) ; plié : vers le haut-droite
    ang = math.radians(90 - 13.5 * k)    # angle de l'avant-bras depuis la verticale descendante
    hx, hy = ex + 300 * math.sin(math.radians(13.5 * k)), ey + 300 * math.cos(math.radians(13.5 * k))
    # peau translucide
    p.stroke([(sx, sy), (ex, ey)], XR_BODY, 200, 170)
    p.stroke([(ex, ey), (hx, hy)], XR_BODY, 150, 110)
    p.circ(hx, hy, 66, XR_BODY, XR_OL, 3)
    # os
    _bone(p, (sx, sy + 10), (ex, ey - 15), 30)
    ux, uy = (hx - ex) / 300, (hy - ey) / 300
    nx, ny = -uy, ux
    for off in (-14, 14):
        _bone(p, (ex + ux * 30 + nx * off, ey + uy * 30 + ny * off), (ex + ux * 250 + nx * off, ey + uy * 250 + ny * off), 16)
    p.circ(ex, ey, 22, HL if 0 < k < 10 else BONE, BONE_OL, 3)   # le coude (articulation)
    # muscles
    kk = k / 10
    bic = 26 + 28 * kk
    tri = 24 + 16 * (1 - kk)
    bx = sx + 42 + 8 * kk
    p.poly(rot_ell(bx, (sy + ey) / 2 + 10, bic, 115 - 25 * kk, 0, 40), MUSCLE, MUSCLE_D, 4)
    p.poly(rot_ell(sx - 44, (sy + ey) / 2, tri, 120, 0, 40), "#ff8787", MUSCLE_D, 4)
    # tendons
    bty = (sy + ey) / 2 + 10 + 115 - 25 * kk
    tpx, tpy = ex + ux * 70 + nx * 18, ey + uy * 70 + ny * 18
    p.line([(bx, bty - 6), (tpx, tpy)], "#ffffff", 9)
    p.line([(sx - 44, (sy + ey) / 2 + 115), (ex - 24, ey + 10)], "#ffffff", 9)
    return p.done()


@lru_cache(None)
def heart(size=420, beat=0):
    p = Pen(400, 380)
    s = 1.0 + 0.05 * beat
    cx, cy = 200, 190
    col = "#ff6b81"
    p.circ(cx - 82 * s, cy - 40 * s, 95 * s, col, OL, 6)
    p.circ(cx + 82 * s, cy - 40 * s, 95 * s, col, OL, 6)
    p.poly([(cx - 172 * s, cy - 10 * s), (cx + 172 * s, cy - 10 * s), (cx, cy + 170 * s)], col)
    p.line([(cx - 172 * s, cy - 15 * s), (cx, cy + 170 * s), (cx + 172 * s, cy - 15 * s)], OL, 6)
    p.circ(cx - 82 * s, cy - 40 * s, 89 * s, col)
    p.circ(cx + 82 * s, cy - 40 * s, 89 * s, col)
    p.ell(cx - 100, cy - 80, 30, 18, (255, 255, 255, 150))
    eye(p, cx - 45, cy - 10, 20)
    eye(p, cx + 45, cy - 10, 20)
    cheek(p, cx - 80, cy + 30, 15)
    cheek(p, cx + 80, cy + 30, 15)
    art.mouth(p, cx, cy + 35, 20, "smile")
    return p.done().resize((size, int(size * 0.95)), Image.LANCZOS)


@lru_cache(None)
def kid_face(expr="smile", size=360):
    """Visage d'enfant qui fait des mimiques : smile, wow, tongue, frown."""
    p = Pen(300, 300)
    cx, cy = 150, 160
    p.circ(cx, cy, 120, SKIN, OL, 5)
    p.poly(rot_ell(cx - 20, cy - 92, 115, 52, -8, 40), "#8d5524", OL, 4)
    p.circ(cx + 78, cy - 80, 36, "#8d5524", OL, 4)
    if expr == "frown":
        for s in (-1, 1):
            p.line([(cx + s * 60, cy - 40), (cx + s * 22, cy - 28)], OL, 7)
    else:
        for s in (-1, 1):
            p.arc(cx + s * 42, cy - 30, 22, 14, 200, 340, OL, 5)
    eye(p, cx - 42, cy, 19 if expr != "wow" else 23)
    eye(p, cx + 42, cy, 19 if expr != "wow" else 23)
    cheek(p, cx - 75, cy + 45, 17)
    cheek(p, cx + 75, cy + 45, 17)
    if expr == "smile":
        p.d.chord([(cx - 40) * p.k, (cy + 28) * p.k, (cx + 40) * p.k, (cy + 85) * p.k], 0, 180, fill=art.hexc("#6b2333"))
    elif expr == "wow":
        p.ell(cx, cy + 62, 20, 26, "#6b2333")
    elif expr == "tongue":
        p.arc(cx, cy + 50, 34, 20, 10, 170, OL, 6)
        p.ell(cx + 8, cy + 82, 18, 22, "#ff8fa3", OL, 3)
    else:
        p.arc(cx, cy + 80, 30, 18, 200, 340, OL, 6)
    return p.done().resize((size, size), Image.LANCZOS)


@lru_cache(None)
def door(open_=0):
    """Une porte et sa charnière (open_ 0..6)."""
    p = Pen(320, 440)
    p.rect(20, 20, 300, 430, 8, "#e9ecef", OL, 5)
    wd = 240 * math.cos(math.radians(open_ * 12))
    p.poly([(40, 40), (40 + wd, 40 + 30 * (1 - wd / 240)), (40 + wd, 410 - 30 * (1 - wd / 240)), (40, 410)],
           "#d9954c", OL, 4)
    if wd > 40:
        p.circ(40 + wd - 22, 230, 10, "#ffd43b", OL, 3)
    for y in (90, 360):
        p.rect(30, y - 22, 52, y + 22, 6, HL, OL, 3)
    return p.done()


@lru_cache(None)
def icon2(kind, size=170):
    p = Pen(200, 200)
    p.circ(100, 100, 94, "#ffffff", "#e0e6ef", 5)
    if kind == "ball":
        p.circ(100, 100, 60, "#ff6b6b", OL, 4)
        p.arc(100, 100, 60, 25, 0, 360, "#ffffff", 6)
    elif kind == "food":
        p.circ(80, 105, 40, "#ff6b6b", OL, 4)
        p.line([(80, 65), (85, 48)], "#8a5a33", 5)
        p.poly(rot_ell(98, 55, 16, 7, -20, 20), "#51cf66", OL, 2)
        p.poly([(120, 70), (140, 70), (132, 150), (126, 150)], "#ff922b", OL, 3)
        p.poly(rot_ell(130, 62, 14, 7, -70, 20), "#51cf66", OL, 2)
    elif kind == "sleep":
        p.circ(95, 105, 55, "#ffd43b")
        p.circ(120, 90, 50, "#ffffff")
        for x, y, s in ((140, 60, 30), (160, 40, 22)):
            p.text((x, y), "z", "Fredoka-Bold.ttf", s, "#4dabf7")
    elif kind == "spring":
        pts = [(100 + 40 * math.sin(i * 0.5), 160 - i * 2.4) for i in range(50)]
        p.line(pts, "#868e96", 9)
    return p.done().resize((size, size), Image.LANCZOS)


@lru_cache(None)
def num_badge(n, col="#e8590c"):
    p = Pen(80, 80, 3)
    p.circ(40, 40, 34, col, "#ffffff", 5)
    p.text((40, 42), str(n), "Fredoka-Bold.ttf", 40, "#ffffff")
    return p.done()


def pop(F, sp, x, y, t, t0, sc=1.0, rot=0.0, anchor="c", alpha=1.0):
    if t < t0:
        return False
    k = back_out(prog(t, t0, 0.5), 2.2)
    F.put(sp, x, y, sc=max(0.05, k * sc), rot=rot, anchor=anchor, alpha=alpha)
    return True


# ================================================================ effets
def intro_fx(F, S, t):
    for i, (fn, x, sc, fl) in enumerate(((OSSELET, 1000, 0.6, False), (HOPLA, 1350, 0.48, True),
                                         (COXI, 1700, 0.5, True))):
        t0 = 1.4 + i * 0.4
        if t < t0:
            continue
        k = back_out(prog(t, t0, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, H - 30 - hop + (1 - k) * 300, sc, rot=rot, flip=fl, anchor="b", sx=sx, sy=sy)


def savanna_fx(F, S, t):
    sun2(F, S, t, 1640, 170, 220)
    drift_clouds(F, t, 2, 140, seed=4 + S.idx, scale=0.6)
    birds(F, S, t, 240)


def outback_fx(F, S, t):
    drift_clouds(F, t, 2, 150, seed=11, scale=0.55)


def shore_fx(F, S, t):
    drift_clouds(F, t, 3, 130, seed=13, scale=0.6)
    birds(F, S, t, 260, seed=3)


# ================================================================ scènes
s_intro = intro2("Notre squelette et nos muscles", [
    "Sais-tu ce qui se cache sous ta peau, et qui te tient debout du matin au soir ? Plus de deux cents os !",
    "Coucou, c'est Mini ! Aujourd'hui, on part explorer ton squelette… et tes muscles !",
    "À la fin, tu sauras pourquoi le kangourou saute si loin, et quel animal n'a pas un seul os. Mes amis sont déjà là !",
], lambda: bg_gym(0), title_cue=1, extras=intro_fx, title_ol="#7048e8")


# ---- 1. Osselet présente le squelette
def xray_fx(F, S, t):
    if t < S.cue(1) - 0.3:
        return
    k = back_out(prog(t, S.cue(1) - 0.3, 0.6), 2.0)
    sx, sy, rot, hop = dance_params(S, t, 0.25, 0.5)
    draw_kid(F, 930, 1000 + (1 - k) * 700, 0.88, True, "", 8, 8, hop * 0.5)


d1 = talk2("BONJOUR OSSELET !", [
    ("mini", "Je te présente un ami qui connaît le corps par cœur. Osselet, tu te présentes ?"),
    ("osselet", "Salut les enfants ! Je suis Osselet, un petit os. Et des os comme moi, tu en as plein dans ton corps !"),
    ("mini", "Combien, Osselet ?"),
    ("osselet", "Quand tu seras grand, tu en auras deux cent six ! Tous ensemble, ils forment ton squelette."),
    ("osselet", "Et un bébé, à sa naissance, en a environ trois cents ! En grandissant, certains os se soudent : ils se collent ensemble."),
    ("osselet", "Le squelette, c'est comme la charpente d'une maison. Sans lui, tu serais tout mou… comme une méduse !"),
], lambda: bg_bodyroom(), {"osselet": who("osselet", x=330, y=1010, sc=0.95)}, extras=xray_fx, lab_bg="#7048e8",
    chips_x=1520, chips_y0=330,
    chip_items=[(3, "Adulte : 206 os", "#7048e8"), (4, "Bébé : environ 300 os", "#e64980"),
                (5, "La charpente du corps", "#1c7ed6")])


# ---- 2. Les os qui protègent
def protect_actor(world, S, t, shift):
    hl = ""
    for ci, h in ((1, "skull"), (2, "ribs"), (3, "spine")):
        if t > S.cue(ci) - 0.2:
            hl = h
    if t > S.cue(4) - 0.2:
        hl = "ribs"
    sx, sy, rot, hop = dance_params(S, t, 0.25)
    aR = 0
    if t > S.cue(4) - 0.2:   # pose la main sur la poitrine
        aR = 38 * ease_in_out(prog(t, S.cue(4) - 0.2, 0.6))
    k = back_out(prog(t, 0.3, 0.6), 2.0)
    draw_kid(world, 720, 1040 + (1 - k) * 700, 0.9, True, hl, 6, aR, hop * 0.4, front=aR > 1)


t1 = topic2("LES OS QUI PROTÈGENT", [
    "Tes os ne servent pas seulement à te tenir debout. Ils te protègent aussi, comme une armure !",
    "Ton crâne est un casque très solide : il protège ton cerveau.",
    "Tes côtes forment une cage autour de ton cœur et de tes poumons. Tu en as vingt-quatre : douze de chaque côté !",
    "Et dans ton dos, ta colonne vertébrale est une pile de petits os, les vertèbres. Elle te tient bien droit, et pourtant tu peux te pencher et te tourner !",
    "Pose ta main sur ta poitrine, et appuie doucement : sous ta peau, tu sens tes côtes !",
], lambda: bg_bodyroom(), protect_actor, lab_bg="#1098ad", chips_x=1380, chips_y0=330,
    chip_items=[(1, "Le crâne = un casque", "#f08c00"), (2, "24 côtes autour du cœur", "#e64980"),
                (3, "La colonne vertébrale", "#7048e8")])


# ---- 3. Le plus grand et le plus petit
def bigsmall_fx(F, S, t):
    hide1 = ease_in_out(prog(t, S.cue(4) - 0.5, 0.4))
    if t > S.cue(1) - 0.2 and hide1 < 1:
        pop(F, bone_sprite(560, 64, BONE), 1180, 360 - hide1 * 800, t, S.cue(1) - 0.2, rot=math.sin(t * 1.5) * 3)
        pop_label(F, S, t, "Le fémur : le plus long", 1180, 500 - hide1 * 800, S.cue(1) + 0.2, 50, "#1c7ed6")
    if t > S.cue(3) - 0.2 and hide1 < 1:
        pop(F, loupe(420), 1180, 760 + hide1 * 800, t, S.cue(3) - 0.2)
        pop(F, stapes(150), 1110, 735 + hide1 * 800, t, S.cue(3) + 0.1)
        pop(F, rice(80), 1260, 740 + hide1 * 800, t, S.cue(3) + 0.4)
        pop_label(F, S, t, "L'étrier : 3 mm", 1560, 760 + hide1 * 800, S.cue(3) + 0.3, 50, "#e64980")
    if t > S.cue(4) - 0.2:
        pop(F, hand_xray(600), 1100, 560, t, S.cue(4) - 0.2, rot=math.sin(t * 1.3) * 2)
        pop_label(F, S, t, "27 os dans une main !", 1100, 950, S.cue(4) + 0.5, 54, "#7048e8")


d2 = talk2("LE PLUS GRAND, LE PLUS PETIT", [
    ("mini", "Osselet, quel est le plus grand os du corps ?"),
    ("osselet", "C'est le fémur, l'os de ta cuisse ! C'est le plus long et le plus solide de tous."),
    ("mini", "Et le plus petit ?"),
    ("osselet", "Il se cache au fond de ton oreille : c'est l'étrier ! Il mesure environ trois millimètres. Il est plus petit qu'un grain de riz !"),
    ("osselet", "Et maintenant, regarde ta main. Dans chaque main, il y a vingt-sept os !"),
    ("mini", "Vingt-sept ! C'est pour ça que nos doigts savent faire tant de choses : dessiner, attraper, et faire coucou !"),
], lambda: bg_bodyroom(), {"osselet": who("osselet", x=330, y=1010, sc=0.9)}, extras=bigsmall_fx, lab_bg="#e64980")


# ---- 4. Zaza la girafe : 7 vertèbres
NECK = {"n": 0}


@lru_cache(None)
def giraffe_count(blink=False, mouth_state="smile", n=0):
    """Zaza avec les n premières vertèbres de son cou numérotées."""
    img = art.giraffe(blink, mouth_state).copy()
    a, b = (318, 425), (382, 170)
    for i in range(n):
        u = (i + 0.5) / 7
        bd = num_badge(i + 1)
        px, py = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
        img.alpha_composite(bd.resize((60, 60), Image.LANCZOS), (int(px - 30), int(py - 30)))
    return img


def neck_fx(F, S, t):
    savanna_fx(F, S, t)
    NECK["n"] = 0 if t < S.cue(3) + 0.3 else min(7, 1 + int((t - S.cue(3) - 0.3) / 0.35))


d3 = talk2("ZAZA LA GIRAFE", [
    ("mini", "Direction la savane ! Bonjour Zaza !"),
    ("zaza", "Bonjour ! Je suis Zaza, la girafe. Regarde mon grand cou ! À ton avis, combien a-t-il d'os ?"),
    ("mini", "Hum… Au moins cent ?"),
    ("zaza", "Pas du tout ! Seulement sept ! Ce sont des vertèbres. Et toi aussi, tu as sept vertèbres dans le cou !"),
    ("mini", "Le même nombre que moi ? Mais ton cou est tellement plus long !"),
    ("zaza", "C'est parce que chacune de mes vertèbres est très grande : presque aussi longue qu'une règle d'école !"),
], lambda: bg_savanna(0, False), {"zaza": who("zaza", x=560, y=1040, sc=1.12,
                                               fn=lambda b, m: giraffe_count(b, m, NECK["n"]))}, extras=neck_fx, lab_bg="#e67700",
    chips_x=1380, chips_y0=360,
    chip_items=[(3, "7 vertèbres dans le cou", "#e67700"), (3, "Comme toi !", "#2b8a3e"),
                (5, "Une vertèbre : environ 25 cm", "#1c7ed6")])


# ---- 5. Les articulations
def joint_actor(world, S, t, shift):
    c1, c2, c3, c4 = (S.cue(i) for i in (1, 2, 3, 4))
    # 1-2 : le bras qui se plie au coude
    if c1 - 0.2 < t < c3 - 0.4:
        k = int(round(5 + 5 * math.sin((t - c1) * 1.8)))
        pop(world, arm_flex(k), 760, 560, t, c1 - 0.2, sc=0.95)
    if c2 - 0.2 < t < c3 - 0.4:
        o = int(round(3 + 3 * math.sin((t - c2) * 1.6)))
        pop(world, door(o), 1140, 560, t, c2 - 0.2, sc=0.95)
    # 3-4 : l'enfant fait des moulinets, puis marche comme un robot
    if t > c3 - 0.4:
        k = back_out(prog(t, c3 - 0.4, 0.6), 2.0)
        if t < c4 - 0.2:
            a = (t - c3) * 220
            draw_kid(world, 820, 1020 + (1 - k) * 700, 0.9, False, "", a % 360, -a % 360)
        else:
            sw = math.sin((t - c4) * 4)
            draw_kid(world, 820 + 60 * math.sin((t - c4) * 1.2), 1020, 0.9, False, "", 18 * sw, -18 * sw,
                     abs(sw) * 14, rot=4 * sw)


t2 = topic2("LES ARTICULATIONS", [
    "Mais comment fait-on pour plier les bras et les jambes, si les os sont tout durs ?",
    "Grâce aux articulations ! Une articulation, c'est l'endroit où deux os se rencontrent. Comme ton coude !",
    "Ton coude et ton genou se plient dans un seul sens, comme une porte sur ses charnières.",
    "Ton épaule, elle, peut tourner dans presque tous les sens. Fais de grands moulinets avec tes bras !",
    "Et maintenant, essaie de marcher sans plier les genoux… Tu marches comme un robot !",
    "Reste bien avec moi : tout à l'heure, tu vas rencontrer un animal sans un seul os… et il y aura le grand quiz !",
], lambda: bg_gym(1), joint_actor, lab_bg="#f08c00", chips_x=1500, chips_y0=330, mini_pos=(W - 160, H - 140),
    chip_items=[(1, "2 os qui se rencontrent", "#f08c00"), (2, "Coude, genou : charnière", "#1c7ed6"),
                (3, "Épaule : tous les sens", "#2b8a3e")])


# ---- 6. Les muscles
def muscle_actor(world, S, t, shift):
    c3, c4, c5 = S.cue(3), S.cue(4), S.cue(5)
    if t < c3 - 0.3:
        k = 0
    elif t < c4 - 0.3:
        k = 10 * ease_in_out(prog(t, c3 - 0.3, 1.2))
    elif t < c5 - 0.3:
        k = 10 * (1 - ease_in_out(prog(t, c4 - 0.3, 1.2)))
    else:
        k = 5 + 5 * math.sin((t - c5) * 2.2)
    if t > S.cue(1) - 0.3:
        pop(world, arm_flex(int(round(k))), 820, 560, t, S.cue(1) - 0.3, sc=1.05)
    if c3 - 0.3 < t < c4 + 2.5:
        pop_label(world, S, t, "Biceps", 1110, 400, c3, 46, MUSCLE_D)
    if c4 - 0.3 < t:
        pop_label(world, S, t, "Triceps", 560, 400, c4, 46, "#e8590c")


t3 = topic2("LES MUSCLES", [
    "Les os ne bougent pas tout seuls. Pour les faire bouger, il faut… des muscles !",
    "Tu as plus de six cents muscles dans le corps ! Ils sont attachés aux os par des sortes de cordes très solides : les tendons.",
    "Un muscle ne sait faire qu'une chose : tirer. Il se contracte, il devient plus court et plus gros… et il tire sur l'os.",
    "Regarde ton bras. Quand le biceps, devant, se contracte, ton bras se plie !",
    "Pour déplier le bras, c'est le triceps, derrière, qui tire à son tour. Les muscles travaillent en équipe, deux par deux !",
    "Plie ton bras, et touche ton biceps avec l'autre main : tu le sens qui se gonfle ?",
], lambda: bg_gym(0), muscle_actor, lab_bg="#e03131", chips_x=1480, chips_y0=300,
    chip_items=[(1, "Plus de 600 muscles", "#e03131"), (1, "Tendons = cordes", "#868e96"),
                (2, "Un muscle TIRE", "#7048e8"), (4, "Ils travaillent 2 par 2", "#2b8a3e")])


# ---- 7. Hopla le kangourou
def jump_fx(F, S, t):
    outback_fx(F, S, t)
    if t > S.cue(2) - 0.2 and t < S.cue(4) - 0.3:
        # un petit kangourou fait un grand bond, de gauche à droite
        ph = ((t - S.cue(2)) * 0.45) % 1
        x = 780 + 800 * ph
        y = 900 - 200 * math.sin(math.pi * ph)
        F.put(HOPLA(False, "smile"), x, y, 0.26, anchor="b", rot=-10 + 20 * ph)
        pop(F, _arrow_span(), 1180, 940, t, S.cue(2) - 0.2)
    if t > S.cue(4) - 0.2:
        pop(F, icon2("spring", 160), 860, 820, t, S.cue(4) - 0.2, rot=math.sin(t * 6) * 6)


@lru_cache(None)
def _arrow_span():
    p = Pen(840, 70)
    p.line([(30, 35), (810, 35)], "#ffffff", 8)
    for x, s in ((20, 1), (820, -1)):
        p.poly([(x, 35), (x + s * 40, 12), (x + s * 40, 58)], "#ffffff")
    return p.done()


d4 = talk2("HOPLA LE KANGOUROU", [
    ("hopla", "Boing, boing ! Bonjour ! Je suis Hopla, le kangourou. Le roi du saut !"),
    ("mini", "Bonjour Hopla ! Jusqu'où peux-tu sauter ?"),
    ("hopla", "En un seul bond, un grand kangourou peut aller jusqu'à neuf mètres ! Aussi long que deux voitures, l'une derrière l'autre !"),
    ("mini", "Waouh ! Quel est ton secret ?"),
    ("hopla", "Mes pattes arrière ont des muscles très forts. Et mes tendons, très élastiques, rebondissent comme des ressorts !"),
    ("hopla", "Et ma grosse queue m'aide à garder l'équilibre. Pratique pour ne pas tomber !"),
    ("mini", "Des muscles puissants et des tendons-ressorts. Bravo Hopla !"),
], lambda: bg_outback(), {"hopla": who("hopla", x=400, y=1030, sc=0.95)}, extras=jump_fx, lab_bg="#d9480f",
    chips_x=1450, chips_y0=330,
    chip_items=[(2, "Jusqu'à 9 m en un bond", "#d9480f"), (4, "Tendons = ressorts", "#1c7ed6"),
                (5, "La queue : l'équilibre", "#2b8a3e")])


# ---- 8. Ella et sa trompe
d5 = talk2("ELLA ET SA TROMPE", [
    ("mini", "Regarde qui revient nous voir : Ella l'éléphante !"),
    ("ella", "Coucou les amis ! Tu te souviens de ma trompe ? Eh bien, devine combien elle a d'os…"),
    ("ella", "Zéro ! Pas un seul os dans ma trompe ! Mais elle est pleine de muscles : des dizaines de milliers !"),
    ("mini", "Des dizaines de milliers ! Et toi, tu as environ six cents muscles dans tout le corps."),
    ("ella", "C'est grâce à tous ces muscles que ma trompe se plie, se tord, ramasse un tout petit fruit… ou soulève une grosse branche !"),
    ("mini", "Une trompe sans os, mais super musclée !"),
], lambda: bg_savanna(1, False), {"ella": who("ella", x=560, y=1030, sc=1.15)}, extras=savanna_fx, lab_bg="#845ef7",
    chips_x=1420, chips_y0=360,
    chip_items=[(2, "0 os dans la trompe", "#845ef7"), (2, "Des milliers de muscles", "#e03131"),
                (4, "Elle se plie dans tous les sens", "#1c7ed6")])


# ---- 9. Sans os ? Octave et Coxi
d6 = talk2("ET SANS OS ?", [
    ("mini", "Certains animaux n'ont pas de squelette à l'intérieur ! Octave, c'est toi ?"),
    ("octave", "Bonjour ! Oui, c'est moi, Octave le poulpe. Je n'ai pas un seul os ! Mon corps est tout mou."),
    ("octave", "Du coup, je peux me faufiler dans des trous minuscules. Le seul morceau dur de mon corps, c'est mon bec !"),
    ("coxi", "Et moi, je suis Coxi, la coccinelle ! Mon squelette, je le porte à l'extérieur, comme une armure !"),
    ("mini", "Un squelette dehors ? Comme les chevaliers ?"),
    ("coxi", "Oui ! Tous les insectes sont comme ça. Ma carapace me protège, et mes muscles sont bien cachés dedans."),
    ("octave", "Moi tout mou, Coxi toute dure, et toi avec tes os à l'intérieur : chacun son style !"),
], lambda: bg_shore(), {
    "octave": who("octave", x=430, y=1010, sc=0.7),
    "coxi": who("coxi", x=990, y=770, sc=0.62, enter=("c3", 2100, 1.4)),
}, extras=shore_fx, lab_bg="#1c7ed6", chips_x=1500, chips_y0=330,
    chip_items=[(1, "Le poulpe : 0 os", "#7048e8"), (3, "Squelette à l'extérieur", "#e03131"),
                (5, "Comme tous les insectes", "#2b8a3e")])


# ---- 10. Le cœur, un muscle champion
def heart_actor(world, S, t, shift):
    hide = ease_in_out(prog(t, S.cue(3) - 0.5, 0.4))
    beat = 1 if (t * 1.5) % 1 < 0.18 else 0
    if hide < 1:
        k = back_out(prog(t, 0.4, 0.6), 2.0)
        world.put(heart(440, beat), 640, 560 + hide * 800, sc=max(0.05, k))
        if t > S.cue(2) - 0.2:
            pop_label(world, S, t, "100 000 fois par jour !", 640, 870 + hide * 800, S.cue(2) - 0.2, 54, "#e64980")
    if t > S.cue(3) - 0.3:
        exprs = ["smile", "wow", "frown", "tongue"]
        e = exprs[int((t - S.cue(3)) / 1.3) % 4] if t < S.cue(5) - 0.3 else "smile"
        pop(world, kid_face(e, 420), 660, 560, t, S.cue(3) - 0.3)
        if t > S.cue(5) - 0.3:
            world.put(heart(170, beat), 660, 860)


t4 = topic2("LE CŒUR, UN MUSCLE CHAMPION", [
    "Certains muscles travaillent sans que tu y penses. Le plus courageux de tous… c'est ton cœur !",
    "Ton cœur est un muscle. Il se serre et se relâche, encore et encore, pour envoyer le sang dans tout ton corps. Même quand tu dors !",
    "Il bat environ cent mille fois par jour, sans jamais prendre de vacances !",
    "Et ton visage est plein de petits muscles. Grâce à eux, tu peux sourire, faire « oh ! », froncer les sourcils, ou tirer la langue !",
    "D'ailleurs, ta langue aussi est faite de muscles : elle t'aide à parler et à manger.",
    "Pose ta main sur ton cœur et écoute-le… boum-boum, boum-boum !",
], lambda: bg_bodyroom(), heart_actor, lab_bg="#e64980", chips_x=1420, chips_y0=330,
    chip_items=[(1, "Le cœur est un muscle", "#e64980"), (3, "Des muscles pour sourire", "#f08c00"),
                (4, "La langue : des muscles", "#7048e8")])


# ---- 11. En pleine forme
def health_actor(world, S, t, shift):
    x = 640 - shift * 280
    sx, sy, rot, hop = dance_params(S, t, 0.6)
    jump = abs(math.sin(t * 3.2)) * 60 if S.cue(1) - 0.2 < t < S.cue(2) else 0
    arms = 150 if jump > 20 else 20
    k = back_out(prog(t, 0.3, 0.6), 2.0)
    draw_kid(world, x, 1010 + (1 - k) * 700, 0.85, False, "", arms, arms, hop * 0.6 + jump)


t5 = topic2("DES OS ET DES MUSCLES EN FORME", [
    "Tes os sont vivants ! Ils grandissent avec toi. Et quand un os se casse, il sait se réparer tout seul.",
    "Pour avoir des os et des muscles en pleine forme : bouge ! Cours, saute, danse, grimpe !",
    "Mange varié, avec des fruits et des légumes de toutes les couleurs.",
    "Et dors bien : c'est surtout pendant ton sommeil que ton corps grandit !",
    "Et voici un drôle de secret : le matin, tu es un tout petit peu plus grand que le soir !",
], lambda: bg_gym(1), health_actor, lab_bg="#2b8a3e", chips_x=1420, chips_y0=330,
    chip_items=[(1, "Bouger", "#e03131"), (2, "Manger varié", "#f08c00"), (3, "Bien dormir", "#1c7ed6")],
    fact=(4, "Le matin, tu es un tout petit peu plus grand que le soir : la nuit, les petits coussins entre tes vertèbres se regonflent !"))


# ---- 12. Récap
d7 = talk2("RÉCAPITULONS !", [
    ("mini", "Récapitulons avec toute la bande !"),
    ("osselet", "Un adulte a deux cent six os. Ensemble, ils forment le squelette, qui nous tient debout et nous protège."),
    ("zaza", "Là où deux os se rencontrent, il y a une articulation. Et dans le cou, on a tous sept vertèbres !"),
    ("hopla", "Les muscles tirent sur les os pour les faire bouger. Ils travaillent deux par deux !"),
    ("ella", "Le cœur est un muscle qui ne s'arrête jamais. Et ma trompe n'a pas d'os, mais plein de muscles !"),
    ("octave", "Moi, je n'ai pas d'os du tout…"),
    ("coxi", "…et moi, mon squelette est à l'extérieur !"),
    ("mini", "Bravo à tous ! Et maintenant… place au quiz !"),
], lambda: bg_gym(0), {
    "osselet": who("osselet", x=200, y=1030, sc=0.55),
    "zaza": who("zaza", x=470, y=1040, sc=0.62),
    "hopla": who("hopla", x=800, y=1035, sc=0.5),
    "ella": who("ella", x=1160, y=1040, sc=0.55, flip=True),
    "octave": who("octave", x=1490, y=1040, sc=0.4),
    "coxi": who("coxi", x=1500, y=640, sc=0.38),
}, lab_bg="#7048e8", mini_pos=(W - 150, 330))

# ---- quiz
q1 = quiz2(1, "Combien d'os a un adulte ?", ["26", "206", "2 006"], 1, [
    "Question numéro un ! Combien d'os a un adulte ? Vingt-six, deux cent six, ou deux mille six ?",
    "Deux cent six ! Et un bébé, lui, en a environ trois cents.",
])
q2 = quiz2(2, "Que fait un muscle pour bouger un os ?", ["Il pousse", "Il tire", "Il chante"], 1, [
    "Question numéro deux ! Que fait un muscle pour bouger un os ? Il pousse, il tire, ou il chante ?",
    "Il tire ! Comme le biceps, qui tire pour plier ton bras.",
])
q3 = quiz2(3, "Quel animal n'a pas un seul os ?", ["Le poulpe", "La girafe", "Le kangourou"], 0, [
    "Dernière question ! Quel animal n'a pas un seul os ? Le poulpe, la girafe, ou le kangourou ?",
    "Le poulpe ! Comme Octave, qui se faufile partout avec son corps tout mou.",
])

s_out = outro2([
    "Bravo, champion ! Tu connais maintenant les secrets de ton squelette et de tes muscles.",
    "Ce soir, compte les os de tes doigts, plie ton bras pour sentir ton biceps… et fais une belle grimace devant le miroir !",
    "Osselet, Zaza, Hopla, Ella, Octave et Coxi te disent : à très vite sur MiniWonder !",
], lambda: bg_gym(0), parade=[(lambda b: osselet(b), 0.5), (lambda b: kangourou(b), 0.45),
                              (lambda b: coccinelle(b), 0.5), (lambda b: _poulpe(b, "smile", 0), 0.42)])

SCENES = [s_intro, d1, t1, d2, d3, t2, t3, d4, d5, d6, t4, t5, d7, q1, q2, q3, s_out]

STYLE = 1  # len(published.videos) % 4 = 9 % 4
NAME = "MiniWonder_10_Squelette_et_muscles"
OUT = "/home/claude/mw/out/squelette"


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
