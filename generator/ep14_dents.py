"""Épisode 14 (pourquoi) : Les dents.
Croquette la dent de lait répond aux grandes questions des enfants avec Copeau le castor, Ella l'éléphante,
Gaston le crocodile, Lento l'escargot et Nouki le narval."""
import math, random, os, sys
import numpy as np
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep11_banquise import bg_polar_sea

OL = "#3a2e2a"


# ================================================================ personnages
def _tooth_shape(p, cx, top, w, crown_h, root_h, fill, ol=OL, olw=6, inner=None):
    """Dent dessinée : couronne arrondie avec deux bosses + deux racines."""
    hw = w / 2
    yb = top + crown_h
    for pass_ in (0, 1):
        o = (ol if pass_ == 0 else None)
        ow = olw if pass_ == 0 else 0
        d = 0 if pass_ == 0 else olw * 0.2
        f = fill
        # racines
        p.poly([(cx - hw + 20 + d, yb - 30), (cx - hw * 0.55 + d, yb + root_h), (cx - hw * 0.12 - d, yb + root_h),
                (cx - 8 - d, yb - 10)], f, o, ow)
        p.poly([(cx + 8 + d, yb - 10), (cx + hw * 0.12 + d, yb + root_h), (cx + hw * 0.55 - d, yb + root_h),
                (cx + hw - 20 - d, yb - 30)], f, o, ow)
        # bosses du haut
        r = hw * 0.55
        p.circ(cx - hw * 0.45, top + r, r - d, f, o, ow)
        p.circ(cx + hw * 0.45, top + r, r - d, f, o, ow)
        # corps
        p.rect(cx - hw + d, top + r * 0.6 + d, cx + hw - d, yb + 6 - d, hw * 0.45, f, o, ow)
        if pass_ == 0:
            # on efface les traits intérieurs
            pass


@lru_cache(None)
def croquette(blink=False, mouth_state="smile", worried=False):
    """Croquette la dent de lait : dent blanche brillante, petit nœud rose, deux racines comme des petites jambes."""
    p = Pen(440, 560)
    _tooth_shape(p, 220, 40, 330, 330, 150, "#ffffff")
    p.ell(120, 190, 20, 52, "#e7f5ff")
    p.ell(118, 280, 12, 18, "#e7f5ff")
    # petit nœud rose
    p.poly([(300, 70), (360, 40), (360, 112)], "#ff6b81", OL, 4)
    p.poly([(300, 70), (246, 40), (250, 108)], "#ff6b81", OL, 4)
    p.circ(302, 74, 16, "#ff8fa3", OL, 4)
    # pieds
    p.ell(150, 548, 44, 14, "#ffd6e0", OL, 3)
    p.ell(290, 548, 44, 14, "#ffd6e0", OL, 3)
    eye(p, 175, 220, 26, closed=blink)
    eye(p, 265, 220, 26, closed=blink)
    if worried:
        p.line([(150, 175), (195, 188)], OL, 6)
        p.line([(290, 175), (245, 188)], OL, 6)
    cheek(p, 135, 280, 22)
    cheek(p, 305, 280, 22)
    art.mouth(p, 220, 285, 30, mouth_state)
    return p.done()


@lru_cache(None)
def castor(blink=False, mouth_state="smile"):
    """Copeau le castor : fourrure brune, queue plate quadrillée, deux grandes dents orange."""
    p = Pen(640, 600)
    fur, fur_d, belly = "#a0673d", "#7f4f2d", "#c99467"
    # queue plate
    p.poly(rot_ell(140, 500, 135, 52, -12), "#5b4636", OL, 5)
    for i in range(-3, 4):
        p.line([(70 + i * 3, 470 + i * 9 - 20), (210 + i * 3, 445 + i * 9 + 10)], "#4a382b", 3)
    for i in range(5):
        x = 50 + i * 42
        p.line([(x, 480 - (x - 140) * 0.2 - 30), (x + 6, 520 - (x - 140) * 0.2 + 30)], "#4a382b", 3)
    # corps
    p.ell(360, 420, 165, 155, fur, OL, 5)
    p.ell(375, 450, 100, 110, belly)
    # pattes
    for x in (290, 450):
        p.ell(x, 565, 52, 26, fur_d, OL, 4)
    p.ell(300, 400, 34, 50, fur_d, OL, 4)
    p.ell(450, 400, 34, 50, fur_d, OL, 4)
    # tête
    for s in (-1, 1):
        p.circ(370 + s * 105, 105, 34, fur_d, OL, 4)
        p.circ(370 + s * 105, 105, 18, "#e9a3a3")
    p.circ(370, 200, 135, fur, OL, 5)
    p.ell(370, 262, 82, 58, belly)
    p.ell(370, 220, 30, 22, "#3a2e2a")
    p.ell(362, 214, 10, 6, "#7a6a60")
    eye(p, 318, 170, 21, closed=blink)
    eye(p, 422, 170, 21, closed=blink)
    cheek(p, 286, 232, 17)
    cheek(p, 454, 232, 17)
    for s in (-1, 1):
        for dy in (-8, 10):
            p.line([(370 + s * 55, 246 + dy), (370 + s * 120, 236 + dy * 1.8)], OL, 3)
    art.mouth(p, 370, 262, 30, mouth_state)
    # les deux grandes dents orange
    p.rect(343, 250, 368, 300, 6, "#ff922b", OL, 4)
    p.rect(372, 250, 397, 300, 6, "#ff922b", OL, 4)
    return p.done()


@lru_cache(None)
def croco(blink=False, mouth_state="smile"):
    """Gaston le crocodile : vert pomme, bosses rondes sur le dos, petites dents arrondies, très souriant."""
    p = Pen(880, 440)
    g, gd, belly = "#5fb85a", "#3f8f45", "#d8f5a2"
    # queue
    p.stroke(bezier((300, 300), (190, 320), (100, 300), (18, 240), 40), g, 90, 14, OL, 5)
    # pattes
    for x in (250, 330, 470, 550):
        p.ell(x, 385, 34, 40, gd, OL, 4)
        for d in (-18, 0, 18):
            p.circ(x + d, 418, 9, gd, OL, 2)
    # corps
    p.ell(400, 300, 220, 92, g, OL, 5)
    p.ell(420, 345, 170, 40, belly)
    for i in range(7):
        x = 230 + i * 50
        p.circ(x, 222 + abs(i - 3) * 4, 20, gd, OL, 3)
    # tête + long museau
    p.ell(700, 285, 165, 62, g, OL, 5)
    p.ell(640, 250, 100, 70, g, OL, 5)
    p.ell(700, 290, 160, 58, g)
    p.ell(640, 255, 96, 66, g)
    # petites dents rondes
    for x in range(640, 850, 34):
        p.ell(x, 330, 9, 12, "#ffffff", OL, 2)
    p.line([(600, 318), (856, 318)], OL, 5)
    p.circ(838, 260, 7, OL)
    p.circ(812, 258, 7, OL)
    # yeux sur le dessus
    for x in (600, 680):
        p.circ(x, 190, 36, g, OL, 4)
        p.circ(x, 196, 32, g)
    eye(p, 600, 192, 22, closed=blink)
    eye(p, 680, 192, 22, closed=blink)
    cheek(p, 610, 278, 18)
    art.mouth(p, 740, 300, 26, mouth_state)
    return p.done()


@lru_cache(None)
def escargot(blink=False, mouth_state="smile"):
    """Lento l'escargot : coquille en spirale violette et jaune, corps vert tendre, yeux au bout des antennes."""
    p = Pen(560, 440)
    body = "#b7e4a0"
    p.ell(300, 380, 245, 45, body, OL, 5)
    p.circ(430, 290, 72, body, OL, 5)
    p.ell(300, 384, 240, 40, body)
    # antennes
    for x0, x1, y1 in ((410, 380, 120), (450, 490, 128)):
        p.stroke([(x0, 240), ((x0 + x1) / 2, 180), (x1, y1)], body, 16, 12, OL, 3)
        p.circ(x1, y1 - 8, 28, body, OL, 4)
        eye(p, x1, y1 - 8, 17, closed=blink)
    cheek(p, 470, 320, 14)
    art.mouth(p, 452, 330, 20, mouth_state)
    # coquille
    cols = ["#9775fa", "#ffd43b", "#b197fc", "#ffe066", "#d0bfff"]
    for i, r in enumerate((160, 120, 84, 52, 24)):
        p.circ(215 + i * 10, 245 + i * 6, r, cols[i], OL, 5)
    p.ell(150, 200, 22, 40, (255, 255, 255, 110))
    return p.done()


@lru_cache(None)
def narval(blink=False, mouth_state="smile"):
    """Nouki le narval : gris bleuté tacheté, ventre clair, longue dent en spirale."""
    p = Pen(900, 460)
    g, gd, belly = "#8fa3b8", "#6c8198", "#e3ebf3"
    # nageoire de queue
    p.poly(rot_ell(70, 210, 70, 30, -35), gd, OL, 4)
    p.poly(rot_ell(70, 300, 70, 30, 35), gd, OL, 4)
    p.stroke(bezier((140, 255), (220, 260), (300, 270), (360, 270), 30), g, 70, 140, OL, 5)
    p.ell(480, 270, 230, 125, g, OL, 5)
    p.stroke(bezier((140, 255), (220, 260), (300, 270), (360, 270), 30), g, 62, 132)
    p.ell(500, 320, 180, 62, belly)
    rnd = random.Random(4)
    for _ in range(26):
        x, y = rnd.uniform(270, 640), rnd.uniform(170, 280)
        p.ell(x, y, rnd.uniform(6, 13), rnd.uniform(4, 8), gd)
    p.poly(rot_ell(470, 370, 60, 22, 30), gd, OL, 4)
    # longue dent en spirale
    x0, y0, x1, y1 = 680, 210, 892, 30
    p.stroke([(x0, y0), (x1, y1)], "#fff7e0", 26, 8, OL, 4)
    for i in range(1, 9):
        k = i / 9
        x, y = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
        w = 12 * (1 - k) + 4
        p.line([(x - w * 0.6, y - w * 0.8), (x + w * 0.6, y + w * 0.8)], "#d9c9a0", 3)
    eye(p, 640, 240, 22, closed=blink)
    cheek(p, 650, 292, 16)
    art.mouth(p, 690, 300, 22, mouth_state)
    return p.done()


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


CROQUETTE, COPEAU, GASTON, LENTO, NOUKI = F_(croquette), F_(castor), F_(croco), F_(escargot), F_(narval)
ELLA = lambda b=False, m="smile": art.elephant(b, m)

CAST = {
    "croquette": dict(fn=CROQUETTE, voice=(0.97, 1.24), name="Croquette la dent de lait", tag="#e64980"),
    "copeau": dict(fn=COPEAU, voice=(1.0, 1.1), name="Copeau le castor", tag="#a0522d"),
    "ella": dict(fn=ELLA, voice="doux", name="Ella l'éléphante", tag="#845ef7"),
    "gaston": dict(fn=GASTON, voice=(1.08, 0.9), name="Gaston le crocodile", tag="#2b8a3e"),
    "lento": dict(fn=LENTO, voice="lent", name="Lento l'escargot", tag="#7048e8"),
    "nouki": dict(fn=NOUKI, voice=(0.98, 1.16), name="Nouki le narval", tag="#1971c2"),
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


# ================================================================ accessoires
@lru_cache(None)
def apple(bites=0):
    p = Pen(220, 240)
    p.stroke([(110, 60), (116, 20)], "#7a5233", 12, 10)
    p.poly(rot_ell(146, 34, 34, 14, -25), "#51cf66", OL, 3)
    p.circ(80, 140, 78, "#ff6b6b", OL, 5)
    p.circ(140, 140, 78, "#ff6b6b", OL, 5)
    p.circ(80, 140, 74, "#ff6b6b")
    p.circ(140, 140, 74, "#ff6b6b")
    p.ell(70, 110, 16, 28, (255, 255, 255, 120))
    img = p.done()
    if bites:
        from PIL import ImageDraw
        d = ImageDraw.Draw(img)
        for dy in (-34, 0, 34):
            d.ellipse([196 - 34, 140 + dy - 34, 196 + 34, 140 + dy + 34], fill=(255, 240, 200, 255))
        for dy in (-34, 0, 34):
            d.ellipse([214 - 30, 140 + dy - 30, 214 + 30, 140 + dy + 30], fill=(0, 0, 0, 0))
        # on ne garde la chair que dans la pomme
        ref = p.done()
        a = ref.split()[3]
        img.putalpha(Image.fromarray(np.minimum(np.array(img.split()[3]), np.array(a))))
    return img


@lru_cache(None)
def carrot():
    p = Pen(110, 260)
    p.poly([(20, 60), (90, 60), (58, 250)], "#ff922b", OL, 4)
    for y in (100, 140, 180):
        p.line([(40, y), (60, y + 4)], "#e8590c", 4)
    for a in (-25, 0, 25):
        p.poly(rot_ell(55 + a * 0.8, 34, 12, 34, a), "#51cf66", OL, 3)
    return p.done()


@lru_cache(None)
def toothbrush():
    p = Pen(520, 120)
    p.rect(10, 52, 380, 82, 16, "#4dabf7", OL, 4)
    p.rect(370, 50, 500, 76, 10, "#4dabf7", OL, 4)
    for x in range(384, 496, 14):
        p.rect(x, 12, x + 10, 52, 4, "#ffffff", "#adb5bd", 2)
    p.ell(440, 10, 52, 14, "#e3fafc", "#99e9f2", 3)
    return p.done()


@lru_cache(None)
def bubble(size=50):
    p = Pen(60, 60)
    p.circ(30, 30, 24, (230, 250, 255, 160), "#a5d8ff", 3)
    p.circ(22, 22, 6, (255, 255, 255, 220))
    return p.done().resize((size, size), Image.LANCZOS)


@lru_cache(None)
def germ(col="#94d82d", blink=False):
    """Petite bactérie rigolote (pas effrayante)."""
    p = Pen(140, 140)
    for a in range(0, 360, 45):
        r = math.radians(a)
        p.circ(70 + 52 * math.cos(r), 70 + 52 * math.sin(r), 12, col, OL, 3)
    p.circ(70, 70, 48, col, OL, 4)
    eye(p, 55, 64, 11, closed=blink)
    eye(p, 85, 64, 11, closed=blink)
    p.arc(70, 84, 12, 8, 20, 160, OL, 4)
    return p.done()


@lru_cache(None)
def candy():
    p = Pen(200, 90)
    p.poly([(10, 20), (60, 45), (10, 70)], "#ff8fa3", OL, 3)
    p.poly([(190, 20), (140, 45), (190, 70)], "#ff8fa3", OL, 3)
    p.ell(100, 45, 48, 32, "#f06595", OL, 4)
    p.line([(80, 22), (100, 68)], "#ffffff", 5)
    p.line([(108, 16), (124, 66)], "#ffffff", 5)
    return p.done()


@lru_cache(None)
def gum_panel(stage):
    """Petit schéma : dent de lait dans la gencive, la dent d'adulte monte dessous. stage 0..10."""
    k = stage / 10
    p = Pen(460, 380)
    p.rect(6, 6, 454, 374, 30, "#fff9db", "#fab005", 6)
    p.rect(30, 150, 430, 350, 20, "#ffc9d6", OL, 4)
    p.rect(30, 150, 430, 175, 10, "#ff8fab")
    # dent d'adulte qui monte
    _tooth_shape(p, 230, 330 - 120 * k, 160, 120, 60, "#fffaf0", OL, 4)
    # dent de lait (sa racine raccourcit)
    p.rect(160, 60, 300, 170, 40, "#ffffff", OL, 5)
    rl = 60 * (1 - k)
    if rl > 4:
        p.rect(185, 165, 210, 165 + rl, 8, "#ffffff", OL, 4)
        p.rect(250, 165, 275, 165 + rl, 8, "#ffffff", OL, 4)
    eye(p, 205, 105, 10)
    eye(p, 255, 105, 10)
    p.arc(230, 128, 12, 8, 20, 160, OL, 4)
    return p.done()


# ================================================================ décors
@lru_cache(None)
def bg_kitchen():
    """Cuisine ensoleillée : carrelage, fenêtre, étagère de bocaux, grande table."""
    img = to_img(vgrad("#fff3bf", "#ffe8cc"))
    p = Pen(W, H, 2)
    for x in range(0, W, 120):
        for y in range(420, 760, 120):
            p.rect(x + 4, y + 4, x + 116, y + 116, 10, "#ffffff" if (x // 120 + y // 120) % 2 else "#d3f9d8")
    # fenêtre
    p.rect(700, 110, 1130, 400, 20, "#a5d8ff", OL, 6)
    p.ell(840, 200, 70, 24, "#ffffff")
    p.circ(1040, 180, 40, "#ffe066")
    p.line([(915, 110), (915, 400)], OL, 6)
    p.line([(700, 255), (1130, 255)], OL, 6)
    p.rect(680, 395, 1150, 420, 8, "#f08c00", OL, 4)
    # étagère
    p.rect(1380, 250, 1820, 270, 6, "#b07a52", OL, 4)
    for i, c in enumerate(("#ff8787", "#ffd43b", "#69db7c", "#74c0fc")):
        x = 1420 + i * 100
        p.rect(x, 160, x + 70, 250, 14, (255, 255, 255, 180), OL, 3)
        p.rect(x + 6, 195, x + 64, 244, 10, c)
        p.rect(x - 4, 150, x + 74, 168, 6, "#e8590c", OL, 3)
    # sol + table
    p.rect(0, 760, W, H, 0, "#e9b97a")
    for x in range(0, W, 160):
        p.line([(x, 760), (x - 80, H)], "#d9a15e", 4)
    p.rect(620, 760, 1300, 800, 16, "#c47a3c", OL, 5)
    for x in (660, 1240):
        p.rect(x, 800, x + 30, 1000, 8, "#a8632f", OL, 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_bedroom():
    """Chambre au coucher du soleil : lit douillet, fenêtre avec la Lune, guirlande d'étoiles."""
    img = to_img(vgrad("#d0bfff", "#f3f0ff"))
    p = Pen(W, H, 2)
    p.rect(640, 130, 1000, 450, 24, "#364fc7", OL, 6)
    p.circ(900, 230, 50, "#fff3bf")
    p.circ(925, 215, 44, "#364fc7")
    for x, y in ((720, 200), (780, 330), (870, 380), (960, 340)):
        p.circ(x, y, 6, "#ffffff")
    p.line([(820, 130), (820, 450)], OL, 6)
    p.rect(620, 445, 1020, 470, 8, "#ffffff", OL, 4)
    # guirlande
    pts = [(x, 90 + 30 * math.sin(x / 140)) for x in range(0, W + 1, 40)]
    p.line(pts, "#868e96", 3)
    for i, (x, y) in enumerate(pts[::4]):
        p.circ(x, y + 14, 12, ["#ffd43b", "#ff8fa3", "#74c0fc"][i % 3], OL, 2)
    # sol
    p.rect(0, 800, W, H, 0, "#c9a27e")
    p.ell(1120, 960, 380, 70, "#ffa8a8", OL, 4)
    p.ell(1120, 960, 300, 50, "#ffc9c9")
    # lit à gauche, derrière
    p.rect(40, 560, 520, 860, 30, "#f783ac", OL, 5)
    p.rect(30, 470, 110, 880, 20, "#b07a52", OL, 5)
    p.ell(200, 590, 110, 52, "#ffffff", OL, 4)
    p.rect(150, 640, 530, 860, 30, "#74c0fc", OL, 5)
    for x in range(190, 520, 70):
        p.circ(x, 720, 12, "#ffffff")
        p.circ(x + 35, 790, 12, "#ffffff")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_tooth_cut():
    """La dent coupée en deux : émail, dentine, pulpe, racines dans la gencive et l'os de la mâchoire."""
    img = to_img(vgrad("#c5f6fa", "#f8f9fa"))
    p = Pen(W, H, 2)
    for x, y in ((1500, 180), (300, 160)):
        p.ell(x, y, 110, 34, "#ffffff")
        p.ell(x - 40, y - 22, 64, 36, "#ffffff")
    # os de la mâchoire
    p.rect(0, 640, W, H, 0, "#f3e3c3")
    rnd = random.Random(3)
    for _ in range(50):
        p.circ(rnd.uniform(0, W), rnd.uniform(700, H), rnd.uniform(4, 9), "#e6cfa3")
    # gencive
    p.rect(0, 580, W, 660, 0, "#ff8fab")
    p.line([(0, 580), (W, 580)], OL, 5)
    # la dent : émail (blanc) puis dentine (jaune pâle) puis pulpe (rose)
    _tooth_shape(p, 700, 215, 470, 405, 320, "#ffffff", OL, 7)
    _tooth_shape(p, 700, 265, 380, 355, 290, "#ffe8a3", None, 0)
    p.ell(700, 480, 110, 90, "#ff8fab", OL, 4)
    p.stroke([(640, 520), (620, 700), (600, 900)], "#ff8fab", 34, 18, OL, 3)
    p.stroke([(760, 520), (780, 700), (800, 900)], "#ff8fab", 34, 18, OL, 3)
    p.ell(700, 480, 106, 86, "#ff8fab")
    # bords de gencive par-dessus le collet
    p.ell(470, 600, 90, 46, "#ff8fab", OL, 4)
    p.ell(930, 600, 90, 46, "#ff8fab", OL, 4)
    p.rect(370, 600, 1030, 640, 0, "#ff8fab")
    p.ell(700, 610, 40, 22, "#ff8fab")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_river():
    """Rivière du castor : forêt au loin, barrage de branches, hutte, berge herbue."""
    img = to_img(vgrad("#99e9f2", "#f1fcff"))
    p = Pen(W, H, 2)
    for x, y in ((420, 160), (1600, 120)):
        p.ell(x, y, 120, 36, "#ffffff")
        p.ell(x + 40, y - 22, 70, 40, "#ffffff")
    for x in range(-40, W + 100, 130):   # sapins au loin
        h = 220 + 60 * math.sin(x * 0.7)
        p.poly([(x - 70, 560), (x, 560 - h), (x + 70, 560)], "#2f9e44", OL, 3)
    hills(p, 560, 16, "#69db7c", 9, 1.2)
    # rivière
    p.rect(0, 610, W, 850, 0, "#4dabf7")
    for i, y in enumerate(range(640, 840, 40)):
        for x in range(-40, W, 200):
            p.arc(x + (i % 2) * 100, y, 50, 9, 200, 340, (255, 255, 255, 150), 4)
    # barrage de branches à droite
    rnd = random.Random(2)
    for i in range(34):
        x = 1260 + rnd.uniform(0, 640)
        y = 600 + rnd.uniform(0, 70)
        a = rnd.uniform(-0.4, 0.4)
        p.line([(x - 90 * math.cos(a), y - 90 * math.sin(a)), (x + 90 * math.cos(a), y + 90 * math.sin(a))],
               rnd.choice(["#8a5a3a", "#a0673d", "#6f4a2f"]), 14)
    # hutte
    p.ell(1580, 600, 210, 120, "#8a5a3a", OL, 5)
    for i in range(14):
        a = math.radians(200 + i * 10)
        p.line([(1580 + 190 * math.cos(a), 600 + 100 * math.sin(a)), (1580 + 60 * math.cos(a), 600 + 30 * math.sin(a))],
               "#6f4a2f", 9)
    # berge
    p.poly([(0, 840)] + [(x, 860 + 18 * math.sin(x / 130)) for x in range(0, W + 1, 40)] + [(W, H), (0, H)],
           "#69b34c", OL, 4)
    for x in range(30, W, 55):
        p.poly([(x - 8, 900), (x, 870), (x + 8, 900)], "#51a33b")
    # souche rongée
    p.rect(1080, 860, 1180, 980, 12, "#c99467", OL, 4)
    p.poly([(1080, 870), (1130, 820), (1180, 870)], "#e9c79f", OL, 4)
    p.ell(1130, 980, 80, 16, "#7f4f2d")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_marsh():
    """Mare tropicale : nénuphars, roseaux, grosse pierre plate pour l'escargot."""
    img = to_img(vgrad("#b2f2bb", "#f4fce3"))
    p = Pen(W, H, 2)
    p.circ(1650, 170, 80, "#ffe066")
    for x in range(-60, W + 120, 190):
        for dx, dy, r in ((-60, 30, 90), (60, 30, 90), (0, -30, 110)):
            p.circ(x + dx, 480 + dy, r, "#37b24d", OL, 3)
    p.rect(0, 540, W, H, 0, "#8ce99a")
    # mare
    p.ell(960, 820, 980, 190, "#38d9a9", OL, 5)
    p.ell(960, 820, 940, 165, "#63e6be")
    for x, y, r in ((380, 800, 70), (760, 860, 56), (1460, 790, 64), (1700, 870, 50)):
        p.ell(x, y, r, r * 0.38, "#2f9e44", OL, 3)
        p.poly([(x, y), (x + r, y - 8), (x + r, y + 8)], "#38d9a9")
    p.circ(1470, 770, 16, "#ff8fa3", OL, 3)
    p.circ(390, 785, 14, "#ffffff", OL, 3)
    # roseaux
    for x in list(range(40, 260, 34)) + list(range(1700, 1900, 34)):
        h = 260 + 50 * math.sin(x)
        p.line([(x, 1000), (x + 10, 1000 - h)], "#2b8a3e", 8)
        p.ell(x + 10, 1000 - h + 30, 12, 34, "#8a5a3a", OL, 2)
    # berge boueuse devant
    p.poly([(0, 960)] + [(x, 985 + 14 * math.sin(x / 110)) for x in range(0, W + 1, 40)] + [(W, H), (0, H)],
           "#b08968", OL, 4)
    # pierre plate
    p.ell(1150, 965, 250, 50, "#adb5bd", OL, 5)
    p.ell(1130, 950, 200, 30, "#ced4da")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_bathroom(v=0):
    """Salle de bain : carrelage bleu, miroir ovale, lavabo, serviette."""
    img = to_img(vgrad("#d0ebff", "#e7f5ff") if v == 0 else vgrad("#ffdeeb", "#fff0f6"))
    p = Pen(W, H, 2)
    tile = "#a5d8ff" if v == 0 else "#fcc2d7"
    for x in range(0, W, 100):
        p.line([(x, 0), (x, 820)], tile, 4)
    for y in range(0, 820, 100):
        p.line([(0, y), (W, y)], tile, 4)
    # miroir
    p.ell(960, 330, 200, 230, "#ffffff", OL, 6)
    p.ell(960, 330, 176, 206, "#e3fafc")
    p.line([(880, 220), (930, 170)], "#ffffff", 14)
    p.line([(890, 270), (980, 180)], "#ffffff", 10)
    # lavabo
    p.rect(760, 600, 1160, 660, 24, "#ffffff", OL, 5)
    p.ell(960, 660, 190, 70, "#ffffff", OL, 5)
    p.rect(920, 690, 1000, 860, 14, "#f1f3f5", OL, 4)
    p.rect(940, 560, 980, 604, 10, "#ced4da", OL, 3)
    p.rect(940, 556, 1010, 576, 8, "#ced4da", OL, 3)
    # verre avec brosse à dents
    p.rect(1080, 520, 1140, 604, 12, (255, 255, 255, 200), OL, 3)
    p.line([(1095, 530), (1085, 460)], "#ff8787", 10)
    p.line([(1125, 530), (1140, 470)], "#69db7c", 10)
    # serviette
    p.rect(1560, 260, 1620, 280, 10, "#adb5bd", OL, 3)
    p.rect(1530, 270, 1650, 520, 16, "#ffd43b" if v == 0 else "#74c0fc", OL, 4)
    for y in (440, 470):
        p.line([(1530, y), (1650, y)], "#ffffff", 6)
    # sol
    p.rect(0, 820, W, H, 0, "#f1f3f5")
    for x in range(0, W, 140):
        p.line([(x, 820), (x - 60, H)], "#dee2e6", 4)
    p.ell(960, 960, 320, 60, "#69db7c" if v == 0 else "#b197fc", OL, 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ effets
def kitchen_fx(F, S, t):
    # la pomme se fait croquer
    if len(S.cues) > 3:
        t0 = S.cue(2) - 0.3
        bitten = t > S.cue(3)
        pop(F, apple(1 if bitten else 0), 840, 690, t, t0, 1.0)
        if bitten:
            sparkle_burst(F, 960, 700, t, S.cue(3), 8, 120, seed=2)
        pop(F, carrot(), 1130, 735, t, S.cue(4) - 0.2, 1.0, rot=-95)


def bedroom_fx(F, S, t):
    rnd = random.Random(5)
    for i in range(8):
        a = max(0, math.sin(t * 1.8 + i * 1.7))
        F.put(art.mini_star(26, "#fff3bf"), 660 + rnd.uniform(0, 320), 150 + rnd.uniform(0, 280), alpha=0.9 * a)
    if len(S.cues) > 2:
        t0 = S.cue(2) - 0.3
        if t > t0:
            st = int(round(10 * clamp((t - t0 - 0.8) / 8.0)))
            pop(F, gum_panel(st), 1300, 790, t, t0, 0.9)


CUT_LABELS = [(1, "Émail", 330, 330, "#1971c2", (475, 360)), (2, "Dentine", 1110, 330, "#e67700", (870, 370)),
              (3, "Pulpe", 1110, 480, "#e64980", (800, 480)), (4, "Racine", 330, 820, "#7048e8", (590, 820)),
              (4, "Gencive", 1110, 640, "#c2255c", (960, 610))]


@lru_cache(None)
def _pointer(x0, y0, x1, y1):
    p = Pen(W, H, 1)
    p.line([(x0, y0), (x1, y1)], OL, 6)
    p.circ(x1, y1, 12, "#ffffff", OL, 4)
    return p.done()


def cut_actor(world, S, t, shift):
    rnd = random.Random(2)
    for i in range(6):   # petites étincelles sur l'émail
        a = max(0, math.sin(t * 2 + i * 1.3))
        world.put(art.mini_star(30, "#ffffff"), 520 + rnd.uniform(0, 360), 200 + rnd.uniform(0, 160), alpha=a)
    for ci, txt, x, y, col, tip in CUT_LABELS:
        t0 = S.cue(ci) - 0.1
        if t > t0:
            k = back_out(prog(t, t0, 0.5), 2.2)
            world.put(_pointer(x, y, tip[0], tip[1]), W / 2, H / 2, alpha=(1 - shift) * clamp(k))
            world.put(label(txt, 50, col), x, y, sc=max(0.05, k), alpha=1 - shift)


def river_fx(F, S, t):
    drift_clouds(F, t, 2, 160, seed=4, scale=0.6)
    birds(F, S, t, 230, seed=3)
    rnd = random.Random(7)
    for i in range(10):
        a = max(0, math.sin(t * 2.4 + i * 1.1))
        F.put(art.mini_star(20, "#ffffff"), rnd.uniform(0, W), rnd.uniform(640, 830), alpha=0.8 * a)
    # copeaux de bois qui volent quand Copeau ronge
    if len(S.cues) > 3:
        t0 = S.cue(3)
        for j in range(9):
            k = (t - t0 - j * 0.35)
            if 0 < k < 1.6:
                c = S.cast["copeau"]
                F.put(_chip(), c["x"] + 80 + 180 * k + j * 6, c["y"] - 330 - 160 * k + 140 * k * k,
                      rot=(k * 400 + j * 50) % 360, alpha=clamp(1.6 - k))


@lru_cache(None)
def _chip():
    p = Pen(60, 40)
    p.ell(30, 20, 24, 11, "#e9c79f", OL, 3)
    return p.done()


def savanna_fx(F, S, t):
    drift_clouds(F, t, 2, 170, seed=1, scale=0.6)
    birds(F, S, t, 260, seed=6)
    butterflies(F, t, [(1500, 760)], seed=4)


def marsh_fx(F, S, t):
    butterflies(F, t, [(1000, 420), (1600, 520)], seed=8)
    rnd = random.Random(9)
    for i in range(6):   # ronds dans l'eau
        k = ((t * 0.35 + i / 6) % 1.0)
        x, y = 500 + rnd.uniform(0, 900), 760 + rnd.uniform(0, 120)
        p_ = _ring(int(20 + 80 * k))
        F.put(p_, x, y, alpha=0.7 * (1 - k))


@lru_cache(None)
def _ring(r):
    p = Pen(2 * r + 20, r + 20)
    p.arc(r + 10, (r + 20) / 2, r, r * 0.3, 0, 360, (255, 255, 255, 220), 4)
    return p.done()


def sea_fx(F, S, t):
    rnd = random.Random(3)
    for i in range(16):   # bulles qui montent
        x0 = rnd.uniform(0, W)
        k = ((t * 0.12 + rnd.uniform(0, 1)) % 1.0)
        F.put(bubble(int(rnd.choice((22, 30, 40)))), x0 + 20 * math.sin(t + i), H + 40 - k * (H - 160),
              alpha=0.8 * clamp(k * 6))
    # règle de 3 mètres qui apparaît
    if len(S.cues) > 3:
        t0 = S.cue(3) - 0.1
        if t > t0:
            k = back_out(prog(t, t0, 0.5), 2.0)
            F.put(_ruler(), 880, 930, sc=max(0.05, k))


@lru_cache(None)
def _ruler():
    p = Pen(760, 120)
    p.rect(10, 20, 750, 80, 14, "#ffd43b", OL, 4)
    for i in range(31):
        x = 40 + i * 22.6
        p.line([(x, 20), (x, 40 if i % 10 else 60)], OL, 3)
    for i, s in enumerate(("0", "1 m", "2 m", "3 m")):
        p.text((40 + i * 226, 100), s, "Fredoka-Bold.ttf", 30, "#ffffff", stroke=4, sfill=OL)
    return p.done()


GERMS = [(-150, -330, "#94d82d"), (140, -380, "#b197fc"), (180, -180, "#ffa94d"), (-170, -140, "#94d82d"),
         (20, -470, "#74c0fc")]


def bath_fx(F, S, t):
    c = S.cast.get("croquette")
    if not c or len(S.cues) < 6:
        return
    x, y, sc = c["x"], c["y"], c["sc"]
    t_in = S.cue(1) - 0.2
    t_candy = S.cue(2) - 0.2
    t_brush = S.cue(4) - 0.2
    if t > t_candy:
        k = prog(t, t_brush, 1.0)
        pop(F, candy(), x + 380, y - 120, t, t_candy, 0.9, rot=math.sin(t * 2) * 6, alpha=1 - k)
    for i, (dx, dy, col) in enumerate(GERMS):
        t0 = t_in + i * 0.25
        if t < t0:
            continue
        gone = prog(t, t_brush + 0.6 + i * 0.35, 0.5)
        if gone >= 1:
            continue
        kk = back_out(prog(t, t0, 0.5), 2.2)
        F.put(germ(col, blinking(t, i) and i % 2 == 0), x + dx * sc + 10 * math.sin(t * 3 + i),
              y + dy * sc + 8 * math.cos(t * 2.5 + i), sc=max(0.05, kk * 0.8 * (1 - gone)), alpha=1 - gone)
    if t > t_brush:
        k = prog(t, t_brush, 4.0)
        if k < 1:
            bx = x + 60 * math.sin(t * 9) - 20
            by = y - 300 * sc + 60 * math.sin(t * 1.5)
            F.put(toothbrush(), bx + 120, by, sc=0.8, rot=8 * math.sin(t * 9))
            rnd = random.Random(int(t * 6))
            for j in range(5):
                F.put(bubble(rnd.choice((26, 34, 44))), x + rnd.uniform(-170, 170), by + rnd.uniform(-160, 160),
                      alpha=0.85)
        else:
            sparkle_burst(F, x, y - 300 * sc, t, t_brush + 4.0, 12, 260, seed=7)


def recap_fx(F, S, t):
    rnd = random.Random(1)
    for i in range(10):
        a = max(0, math.sin(t * 2 + i))
        F.put(bubble(36), rnd.uniform(100, 1800), rnd.uniform(300, 700) - (t * 20 + i * 40) % 200, alpha=0.7 * a)


# ================================================================ 0. intro
def intro_fx(F, S, t):
    rnd = random.Random(4)
    for i in range(6):
        k = ((t * 0.2 + i / 6) % 1.0)
        F.put(bubble(40), 200 + i * 300 + 30 * math.sin(t + i), H - k * 700, alpha=0.7 * clamp(k * 5) * (1 - k))
    for i, (fn, x, sc, fl) in enumerate(((COPEAU, 830, 0.32, False), (CROQUETTE, 1170, 0.45, False),
                                         (GASTON, 1520, 0.3, True), (LENTO, 1830, 0.28, True))):
        t1 = 1.8 + i * 0.4
        if t < t1:
            continue
        k = back_out(prog(t, t1, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, H - 30 - hop + (1 - k) * 300, sc, rot=rot, flip=fl, anchor="b",
              sx=sx, sy=sy)


s_intro = intro2("Les dents", [
    "Pourquoi les dents de lait tombent-elles ? Et quel animal a les dents toutes orange ?",
    "Coucou, c'est Mini ! Aujourd'hui, ouvre grand la bouche : on part à la découverte des dents ! À la fin, tu sauras pourquoi le narval a une drôle de corne.",
    "Huit grandes questions, des animaux qui parlent… et un petit quiz pour finir. Prêt ? Fais-moi ton plus beau sourire !",
], bg_kitchen, title_cue=1, extras=intro_fx, title_ol="#e64980")

# ================================================================ 1. à quoi servent les dents
q_use = talk2("À QUOI SERVENT NOS DENTS ?", [
    ("mini", "Première grande question : à quoi servent nos dents ? Pour répondre, j'ai invité une amie très spéciale…"),
    ("croquette", "Coucou ! Je m'appelle Croquette, et je suis une dent de lait ! J'habite dans la bouche d'une petite fille."),
    ("croquette", "Les dents, ça sert d'abord à manger ! Regarde cette pomme. Devant, il y a les incisives : elles coupent, comme des petits ciseaux."),
    ("croquette", "Crac ! Ensuite, les canines, un peu pointues, aident à déchirer les aliments."),
    ("croquette", "Et tout au fond, les molaires écrasent et broient, comme un moulin. Comme ça, on peut avaler sans problème !"),
    ("mini", "Et les dents servent aussi à autre chose, non ?"),
    ("croquette", "Oui ! Elles t'aident à bien parler. Essaie de dire « six saucisses » sans montrer tes dents… C'est difficile !"),
], bg_kitchen, {
    "croquette": who("croquette", x=430, y=1010, sc=0.95),
}, extras=kitchen_fx, lab_bg="#e64980", chips_x=1460, chips_y0=330,
    chip_items=[(2, "Incisives : couper", "#1971c2"), (3, "Canines : déchirer", "#e8590c"),
                (4, "Molaires : écraser", "#2b8a3e")])

# ================================================================ 2. dents de lait
q_milk = talk2("POURQUOI LES DENTS DE LAIT TOMBENT ?", [
    ("mini", "Deuxième question… et celle-là, je suis sûre que tu te la poses ! Pourquoi les dents de lait tombent-elles ?"),
    ("croquette", "Quand tu étais tout petit, tes premières dents ont poussé : les dents de lait. En tout, il y en a vingt."),
    ("croquette", "Mais ta bouche grandit ! Alors, vers six ans, une grande dent d'adulte commence à pousser, juste en dessous de moi."),
    ("croquette", "Elle pousse, elle pousse… Et ma racine fond tout doucement. Alors je bouge un peu… et un jour, hop, je tombe ! Ça ne fait presque pas mal."),
    ("mini", "Et la grande dent prend ta place !"),
    ("croquette", "Exactement ! Les adultes peuvent avoir jusqu'à trente-deux dents. Et celles-là doivent durer toute la vie : il n'y en aura pas d'autres !"),
    ("mini", "Et chez toi, quand une dent tombe, est-ce que la petite souris passe sous l'oreiller ?"),
], bg_bedroom, {
    "croquette": who("croquette", x=640, y=1010, sc=0.9),
}, extras=bedroom_fx, lab_bg="#7048e8", chips_x=1450, chips_y0=290,
    chip_items=[(1, "20 dents de lait", "#e64980"), (5, "Jusqu'à 32 dents d'adulte", "#1971c2")])

# ================================================================ 3. pourquoi si dures (coupe)
q_hard = topic2("POURQUOI LES DENTS SONT SI DURES ?", [
    "Troisième question : pourquoi les dents sont-elles si dures ? Regardons à l'intérieur d'une dent, comme si on la coupait en deux !",
    "Tout autour, il y a une couche blanche et brillante : l'émail. C'est la matière la plus dure de tout ton corps, encore plus dure que tes os !",
    "Juste en dessous, il y a la dentine. Elle est un peu jaune, et elle forme presque toute la dent.",
    "Et tout au centre, bien protégée, il y a la pulpe : elle est vivante ! Elle nourrit la dent, et elle sent le chaud et le froid.",
    "En bas, les racines plongent dans la gencive et dans l'os de la mâchoire. Elles tiennent la dent bien solide, comme les racines d'un arbre.",
    "Mais attention : si l'émail s'abîme, il ne repousse pas. C'est pour ça qu'il faut en prendre soin !",
], bg_tooth_cut, cut_actor, lab_bg="#1971c2", chips_x=1460, chips_y0=330,
    fact=(5, "L'émail est la matière la plus dure de ton corps. Mais il ne repousse pas : protège-le bien !"))

# ================================================================ 4. castor
q_beaver = talk2("POURQUOI LE CASTOR A LES DENTS ORANGE ?", [
    ("mini", "Quatrième question ! Nous voici au bord d'une rivière… Oh, regarde ces grandes dents orange !"),
    ("copeau", "Bonjour ! Moi, c'est Copeau, le castor ! Tu as vu mon sourire ? Mes deux dents de devant sont orange, et très, très solides."),
    ("copeau", "Et tu sais quoi ? Elles ne s'arrêtent jamais de pousser ! Toute ma vie, elles grandissent."),
    ("copeau", "Alors je ronge du bois, toute la journée. Cronch, cronch ! Ça use mes dents… et ça les garde bien coupantes."),
    ("mini", "Et qu'est-ce que tu fais avec tout ce bois ?"),
    ("copeau", "Je construis ! Avec des branches et de la boue, je fais un barrage sur la rivière, et une hutte pour ma famille. Je suis un vrai bâtisseur !"),
], bg_river, {
    "copeau": who("copeau", x=470, y=1010, sc=0.9),
}, extras=river_fx, lab_bg="#a0522d", chips_x=1440, chips_y0=300,
    chip_items=[(1, "Des dents orange", "#e8590c"), (2, "Elles poussent toute la vie", "#2b8a3e"),
                (5, "Barrage et hutte", "#1971c2")])

# ================================================================ 5. éléphant
q_tusk = talk2("LES DÉFENSES, CE SONT DES DENTS ?", [
    ("mini", "Cinquième question… Direction la savane ! Bonjour Ella ! Dis-moi, tes grandes défenses blanches, qu'est-ce que c'est ?"),
    ("ella", "Bonjour Mini ! Eh bien… ce sont des dents ! Deux dents de devant, des incisives, qui sortent de ma bouche et qui poussent toute ma vie."),
    ("ella", "Elles me servent d'outils : pour creuser le sol et trouver de l'eau, pour soulever des branches, ou pour enlever l'écorce des arbres."),
    ("ella", "Et au fond de ma bouche, j'ai de grosses molaires, aussi grosses qu'une brique ! Pour écraser l'herbe et les feuilles."),
    ("mini", "Et quand elles sont usées ?"),
    ("ella", "D'autres molaires arrivent pour les remplacer ! Un éléphant peut changer ses molaires six fois dans sa vie."),
    ("mini", "Incroyable ! Et reste bien avec nous : tout à l'heure, il y aura le quiz des dents !"),
], lambda: bg_savanna(1, True), {
    "ella": who("ella", x=560, y=1010, sc=1.15),
}, extras=savanna_fx, lab_bg="#845ef7", chips_x=1440, chips_y0=300,
    chip_items=[(1, "Défenses = des dents !", "#845ef7"), (2, "Creuser, soulever…", "#e8590c"),
                (5, "6 séries de molaires", "#2b8a3e")])

# ================================================================ 6. crocodile et escargot
q_most = talk2("QUI A LE PLUS DE DENTS ?", [
    ("mini", "Sixième question : quel animal a le plus de dents ? Au bord de cette mare, deux amis se disputent la réponse…"),
    ("gaston", "C'est moi, bien sûr ! Je suis Gaston, le crocodile. Regarde mon grand sourire : j'ai une soixantaine de dents !"),
    ("gaston", "Et quand une de mes dents tombe, une nouvelle pousse à sa place. Ça peut arriver jusqu'à cinquante fois pour chaque dent !"),
    ("lento", "Hé hé… Pas si vite, Gaston… Moi, Lento l'escargot… j'en ai des milliers !"),
    ("gaston", "Des milliers ? Mais je ne vois aucune dent !"),
    ("lento", "Elles sont minuscules… et rangées sur ma langue, qui ressemble à une petite râpe. Je râpe les feuilles… tout doucement."),
    ("mini", "Bravo Lento ! Tu gagnes le concours des dents… avec tes milliers de toutes petites dents !"),
], bg_marsh, {
    "gaston": who("gaston", x=520, y=1030, sc=0.85),
    "lento": who("lento", x=1150, y=968, sc=0.62, flip=True),
}, extras=marsh_fx, lab_bg="#2b8a3e", chips_x=1460, chips_y0=290,
    chip_items=[(1, "Crocodile : une soixantaine", "#2b8a3e"), (2, "Elles repoussent !", "#1971c2"),
                (3, "Escargot : des milliers !", "#7048e8")])

# ================================================================ 7. narval
q_narwhal = talk2("POURQUOI LE NARVAL A UNE CORNE ?", [
    ("mini", "Septième question : on plonge dans les mers glacées, tout au nord du monde. Qui est cette drôle de baleine avec une corne ?"),
    ("nouki", "Bonjour ! Je suis Nouki, le narval. On m'appelle parfois la licorne des mers !"),
    ("nouki", "Mais ce n'est pas une corne ! C'est une dent, une très longue dent qui sort de ma lèvre du haut, et qui pousse en spirale."),
    ("nouki", "Elle peut mesurer jusqu'à trois mètres environ ! C'est plus long qu'une voiture… enfin, presque !"),
    ("mini", "Et tous les narvals en ont une ?"),
    ("nouki", "Surtout les narvals mâles, comme moi. Les scientifiques étudient encore tous ses secrets !"),
], bg_polar_sea, {
    "nouki": who("nouki", x=640, y=780, sc=0.95),
}, extras=sea_fx, lab_bg="#1971c2", chips_x=1460, chips_y0=330,
    chip_items=[(2, "Une dent, pas une corne !", "#1971c2"), (3, "Jusqu'à 3 m environ", "#e8590c")])

# ================================================================ 8. se brosser les dents
q_brush = talk2("POURQUOI SE BROSSER LES DENTS ?", [
    ("mini", "Dernière grande question : pourquoi faut-il se brosser les dents ? Croquette, tu nous expliques ?"),
    ("croquette", "Dans ta bouche vivent de toutes petites bêtes invisibles : les bactéries. Il y en a des gentilles… et d'autres un peu gourmandes !"),
    ("croquette", "Celles-là adorent le sucre. Elles le mangent, et elles fabriquent un acide qui peut faire un petit trou dans l'émail : une carie."),
    ("mini", "Alors comment on les chasse ?"),
    ("croquette", "Avec la brosse à dents ! Frotte, frotte, frotte… Toutes les dents, devant, derrière et dessus. Et hop, les bactéries s'en vont !"),
    ("croquette", "Brosse-toi les dents le matin et le soir, pendant deux minutes, avec un dentifrice pour enfants. Et demande à un adulte de t'aider."),
    ("mini", "Et on va voir le dentiste de temps en temps, pour vérifier que tout va bien !"),
], lambda: bg_bathroom(0), {
    "croquette": who("croquette", x=520, y=1010, sc=0.9),
}, extras=bath_fx, lab_bg="#0c8599", chips_x=1460, chips_y0=300,
    chip_items=[(2, "Sucre + bactéries = carie", "#e03131"), (5, "Matin et soir", "#1971c2"),
                (5, "Pendant 2 minutes", "#2b8a3e"), (5, "Avec un adulte", "#e8590c")])

# ================================================================ 9. récap
q_recap = talk2("RÉCAPITULONS !", [
    ("mini", "On récapitule avec tous nos amis ?"),
    ("croquette", "Vers six ans, les dents de lait tombent, et les dents d'adulte prennent leur place !"),
    ("copeau", "Mes dents orange poussent toute ma vie, alors je ronge du bois."),
    ("gaston", "Mes dents de crocodile repoussent quand elles tombent !"),
    ("lento", "Et moi… j'ai des milliers de minuscules dents… sur ma langue !"),
    ("mini", "Super ! Et maintenant… c'est l'heure du quiz !"),
], lambda: bg_bathroom(1), {
    "croquette": who("croquette", x=1160, y=1020, sc=0.55),
    "copeau": who("copeau", x=320, y=1030, sc=0.5),
    "gaston": who("gaston", x=760, y=1040, sc=0.45),
    "lento": who("lento", x=1560, y=1030, sc=0.42, flip=True),
}, extras=recap_fx, lab_bg="#e67700", mini_pos=(W - 150, 220))

# ================================================================ quiz
q1 = quiz2(1, "Combien as-tu de dents de lait ?", ["10", "20", "50"], 1, [
    "Question numéro un ! Combien as-tu de dents de lait ? Dix, vingt, ou cinquante ?",
    "Vingt ! Vingt petites dents de lait, qui tombent une à une pour laisser la place aux dents d'adulte.",
])
q2 = quiz2(2, "Les défenses de l'éléphant sont…", ["Des cornes", "Des dents", "Des os du nez"], 1, [
    "Question numéro deux ! Les défenses de l'éléphant sont… des cornes, des dents, ou des os du nez ?",
    "Des dents ! Ce sont deux incisives géantes, qui poussent toute la vie d'Ella.",
])
q3 = quiz2(3, "Combien de temps se brosser les dents ?", ["2 secondes", "2 minutes", "2 heures"], 1, [
    "Dernière question ! Combien de temps faut-il se brosser les dents ? Deux secondes, deux minutes, ou deux heures ?",
    "Deux minutes ! Le matin et le soir, avec l'aide d'un adulte.",
])

s_out = outro2([
    "Bravo ! Tu connais maintenant tous les secrets des dents.",
    "Croquette, Copeau, Gaston et Lento te font un grand sourire ! Et toi, quelle dent d'animal t'a le plus étonné ?",
    "À très vite sur MiniWonder, pour une nouvelle grande question. Et n'oublie pas : ce soir, on se brosse les dents !",
], bg_bedroom, parade=[(lambda b: castor(b), 0.34), (lambda b: croquette(b), 0.42),
                       (lambda b: croco(b), 0.3), (lambda b: escargot(b), 0.34)])

SCENES = [s_intro, q_use, q_milk, q_hard, q_beaver, q_tusk, q_most, q_narwhal, q_brush, q_recap, q1, q2, q3, s_out]

STYLE = 1  # len(published.videos) % 4 = 13 % 4
NAME = "MiniWonder_14_Les_dents"
OUT = "/home/claude/mw/out/dents"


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
