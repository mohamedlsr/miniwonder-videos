"""Épisode 22 (grand-quiz) : Les animaux de la ferme et leurs petits — 11 questions ; après chaque réponse,
les animaux de la ferme parlent avec leurs bébés : Marguerite la vache et Praline le veau, Patouille la truie et
Gadoue le porcelet, Frisette la brebis et Bouclette l'agneau, Truffe le chien de berger, Comète la jument et Galopin
le poulain, Cabriole la chèvre et Grignote le chevreau, Barbotine la cane et Plouf le caneton, Pompon le lapin,
Caboche l'âne et Pistache l'ânon, Cocotte la poule et Piou le poussin."""
import math, random
from functools import lru_cache
from PIL import Image, ImageDraw, ImageChops, ImageFilter
from kit2 import *
import kit2
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep04_dinosaures import poussin
from ep05_cinq_sens import chien
from ep08_lune import lapin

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


def _legs(p, xs, top, bot, w, col, hoof="#5c3d2e"):
    for x in xs:
        p.rect(x - w / 2, top, x + w / 2, bot, w * 0.45, col, OL, 4)
        p.rect(x - w / 2 - 2, bot - 28, x + w / 2 + 2, bot, 10, hoof, OL, 4)


def _nostrils(p, x, y, dx=20, rx=9, ry=6, col="#7a3b46"):
    for sd in (-1, 1):
        p.ell(x + sd * dx, y, rx, ry, col)


# ================================================================ personnages
@lru_cache(None)
def vache(blink=False, mouth_state="smile", baby=False):
    """Marguerite la vache (cloche jaune, cornes) ou Praline le veau (baby=True)."""
    p = Pen(700, 600)
    white, shade, black = "#ffffff", "#e6e6ee", "#3b3541"
    cx, cy, rx, ry = (300, 330, 200, 118) if not baby else (300, 360, 150, 98)
    bot = 585
    # queue
    tail = bezier((cx - rx + 15, cy - 50), (cx - rx - 40, cy - 10), (cx - rx - 30, cy + 80), (cx - rx - 20, cy + 140), 30)
    p.stroke(tail, white, 12, 9, OL, 3)
    p.ell(tail[-1][0], tail[-1][1] + 14, 16, 24, black, OL, 3)
    _legs(p, (cx - rx * 0.7, cx - rx * 0.3), cy, bot, 56 if not baby else 44, shade, "#6b5a50")
    p.ell(cx, cy, rx, ry, white, OL, 5)

    def spots(q):
        for x, y, a, b in ((cx - rx * 0.55, cy - ry * 0.45, 70, 52), (cx + rx * 0.15, cy - ry * 0.7, 60, 40),
                           (cx - rx * 0.1, cy + ry * 0.45, 55, 42), (cx + rx * 0.7, cy + ry * 0.2, 40, 50)):
            q.poly(rot_ell(x, y, a * (rx / 200), b * (rx / 200), 20), black)

    _emask(p, spots, cx, cy, rx, ry)
    p.ell(cx, cy, rx, ry, None, OL, 5)
    if not baby:   # pis
        p.ell(cx + 40, cy + ry - 6, 46, 26, "#ffb3c6", OL, 4)
        for d in (-20, 0, 20):
            p.rect(cx + 40 + d - 5, cy + ry + 12, cx + 40 + d + 5, cy + ry + 30, 4, "#ff8fa3", OL, 2)
    _legs(p, (cx + rx * 0.35, cx + rx * 0.72), cy + 10, bot, 56 if not baby else 44, white, "#6b5a50")
    # tête
    hx, hy = (cx + rx - 10, cy - 130) if not baby else (cx + rx + 25, cy - 115)
    hr = 1.0 if not baby else 0.9
    for sd in (-1, 1):   # oreilles
        p.poly(rot_ell(hx + sd * 108 * hr, hy - 30 * hr, 52 * hr, 24 * hr, -sd * 18), white, OL, 4)
        p.poly(rot_ell(hx + sd * 112 * hr, hy - 30 * hr, 32 * hr, 12 * hr, -sd * 18), "#ffb3c6")
    if not baby:   # cornes
        for sd in (-1, 1):
            p.stroke(bezier((hx + sd * 45, hy - 80), (hx + sd * 60, hy - 120), (hx + sd * 88, hy - 128), n=16),
                     "#fff3bf", 22, 10, OL, 3)
    p.ell(hx, hy, 92 * hr, 100 * hr, white, OL, 5)

    def patch(q):
        q.poly(rot_ell(hx - 45 * hr, hy - 40 * hr, 52 * hr, 44 * hr, 30), black)

    _emask(p, patch, hx, hy, 92 * hr, 100 * hr)
    p.ell(hx, hy, 92 * hr, 100 * hr, None, OL, 5)
    for k in range(3):   # mèche sur le front
        p.circ(hx - 18 + k * 18, hy - 98 * hr, 14 * hr, "#c08552" if not baby else "#e0a96d", OL, 3)
    p.ell(hx, hy + 58 * hr, 74 * hr, 48 * hr, "#ffc9d4", OL, 4)
    _nostrils(p, hx, hy + 45 * hr, 26 * hr, 10 * hr, 7 * hr)
    art.mouth(p, hx, hy + 75 * hr, 20 * hr, mouth_state)
    eye(p, hx - 38 * hr, hy - 18 * hr, 17 * hr, closed=blink)
    eye(p, hx + 38 * hr, hy - 18 * hr, 17 * hr, closed=blink)
    cheek(p, hx - 70 * hr, hy + 20 * hr, 13)
    cheek(p, hx + 70 * hr, hy + 20 * hr, 13)
    if not baby:   # cloche
        p.rect(hx - 50, hy + 104, hx + 50, hy + 122, 8, "#e03131", OL, 3)
        p.poly([(hx - 22, hy + 120), (hx + 22, hy + 120), (hx + 32, hy + 162), (hx - 32, hy + 162)], "#ffd43b", OL, 4)
        p.circ(hx, hy + 165, 8, "#f59f00", OL, 2)
    return p.done()


@lru_cache(None)
def cochon(blink=False, mouth_state="smile", baby=False, mud=False):
    """Patouille la truie ou Gadoue le porcelet (baby=True). mud=True : taches de boue."""
    p = Pen(680, 560)
    pink, pinkd, pinkl = ("#ffb8c6", "#f28aa0", "#ffd6de") if not baby else ("#ffc6d2", "#f59bb0", "#ffe3e9")
    cx, cy, rx, ry = (290, 350, 190, 125) if not baby else (300, 385, 140, 100)
    bot = 545
    # queue en tire-bouchon
    pts = [(cx - rx + 8 - 6 * k * 0.1 - 18 * math.cos(k * 0.55) * (1 - k / 40), cy - 40 - 18 * math.sin(k * 0.55) * (1 - k / 40) - k)
           for k in range(0, 34)]
    p.stroke(pts, pink, 11, 7, OL, 3)
    _legs(p, (cx - rx * 0.62, cx - rx * 0.22), cy, bot, 52 if not baby else 40, pinkd, "#a8556b")
    p.ell(cx, cy, rx, ry, pink, OL, 5)
    p.ell(cx - 20, cy - ry * 0.45, rx * 0.6, ry * 0.25, (255, 255, 255, 70))
    _legs(p, (cx + rx * 0.3, cx + rx * 0.68), cy + 10, bot, 52 if not baby else 40, pink, "#a8556b")
    if mud:
        for x, y, r in ((cx - 90, cy + 60, 34), (cx + 30, cy + 80, 26), (cx + 120, cy - 20, 22), (cx - 140, cy - 30, 20)):
            p.ell(x, y, r * 1.3, r, "#8d6748")
        for x in (cx - rx * 0.62, cx + rx * 0.3, cx + rx * 0.68):
            p.rect(x - 24, bot - 70, x + 24, bot - 26, 12, "#8d6748")
    hx, hy = (cx + rx - 5, cy - 115) if not baby else (cx + rx + 20, cy - 100)
    hr = 1.0 if not baby else 0.9
    for sd in (-1, 1):   # oreilles qui tombent
        p.poly([(hx + sd * 40 * hr, hy - 80 * hr), (hx + sd * 115 * hr, hy - 95 * hr), (hx + sd * 95 * hr, hy - 10 * hr)],
               pinkd, OL, 4)
    p.circ(hx, hy, 100 * hr, pink, OL, 5)
    p.ell(hx, hy + 30 * hr, 48 * hr, 34 * hr, pinkl, OL, 4)
    _nostrils(p, hx, hy + 30 * hr, 17 * hr, 8 * hr, 12 * hr, "#c2566f")
    art.mouth(p, hx, hy + 78 * hr, 18 * hr, mouth_state)
    eye(p, hx - 42 * hr, hy - 25 * hr, 16 * hr, closed=blink)
    eye(p, hx + 42 * hr, hy - 25 * hr, 16 * hr, closed=blink)
    cheek(p, hx - 72 * hr, hy + 25 * hr, 14)
    cheek(p, hx + 72 * hr, hy + 25 * hr, 14)
    if mud:
        p.ell(hx + 55 * hr, hy - 60 * hr, 20, 14, "#8d6748")
    return p.done()


def _wool(p, cx, cy, rx, ry, col="#fff8e7", n=18, r=38):
    for i in range(n):
        a = 2 * math.pi * i / n
        p.circ(cx + rx * math.cos(a), cy + ry * math.sin(a), r, col, OL, 4)
    p.ell(cx, cy, rx + 4, ry + 4, col)
    for i in range(7):
        a = 2 * math.pi * i / 7 + 0.3
        p.arc(cx + rx * 0.5 * math.cos(a), cy + ry * 0.5 * math.sin(a), 18, 14, 200, 340, "#e9dcc0", 4)


@lru_cache(None)
def mouton(blink=False, mouth_state="smile", baby=False, shorn=False):
    """Frisette la brebis ou Bouclette l'agneau (baby=True). shorn=True : laine tondue."""
    p = Pen(680, 580)
    wool = "#fff8e7" if not baby else "#ffffff"
    face, faced = "#f3e1cf", "#d9bfa6"
    cx, cy, rx, ry = (290, 320, 170, 105) if not baby else (300, 370, 120, 80)
    bot = 565
    _legs(p, (cx - rx * 0.6, cx - rx * 0.15), cy, bot, 36 if not baby else 30, faced, "#5c4a4a")
    if shorn:
        p.ell(cx, cy, rx * 0.86, ry * 0.8, "#fbefe2", OL, 5)
    else:
        _wool(p, cx, cy, rx, ry, wool, 18 if not baby else 14, 38 if not baby else 30)
    _legs(p, (cx + rx * 0.3, cx + rx * 0.72), cy + 15, bot, 36 if not baby else 30, face, "#5c4a4a")
    hx, hy = (cx + rx + 25, cy - 110) if not baby else (cx + rx + 40, cy - 100)
    hr = 1.0 if not baby else 0.9
    for sd in (-1, 1):
        p.poly(rot_ell(hx + sd * 92 * hr, hy - 10 * hr, 48 * hr, 20 * hr, sd * 15), face, OL, 4)
        p.poly(rot_ell(hx + sd * 96 * hr, hy - 10 * hr, 30 * hr, 9 * hr, sd * 15), "#ffb3c6")
    p.ell(hx, hy, 70 * hr, 88 * hr, face, OL, 5)
    for k in range(5):   # touffe de laine sur la tête
        a = math.pi + k * math.pi / 4
        p.circ(hx + 46 * hr * math.cos(a), hy - 70 * hr + 26 * hr * math.sin(a) * 0.6, 24 * hr, wool, OL, 3)
    p.ell(hx, hy + 45 * hr, 50 * hr, 36 * hr, "#fbefe2", OL, 3)
    p.poly([(hx - 12 * hr, hy + 30 * hr), (hx + 12 * hr, hy + 30 * hr), (hx, hy + 44 * hr)], "#c97b84")
    art.mouth(p, hx, hy + 60 * hr, 16 * hr, mouth_state)
    eye(p, hx - 30 * hr, hy - 8 * hr, 15 * hr, closed=blink)
    eye(p, hx + 30 * hr, hy - 8 * hr, 15 * hr, closed=blink)
    cheek(p, hx - 52 * hr, hy + 28 * hr, 11)
    cheek(p, hx + 52 * hr, hy + 28 * hr, 11)
    return p.done()


@lru_cache(None)
def cheval(blink=False, mouth_state="smile", baby=False):
    """Comète la jument (baie, étoile blanche) ou Galopin le poulain (baby=True)."""
    p = Pen(720, 660)
    coat, coatd, mane = ("#b5713a", "#8a5228", "#4a2a14") if not baby else ("#d29a62", "#b07a45", "#7a4a26")
    cx, cy, rx, ry = (290, 330, 190, 100) if not baby else (300, 360, 140, 78)
    bot = 645
    # queue
    tail = bezier((cx - rx + 10, cy - 50), (cx - rx - 70, cy - 20), (cx - rx - 60, cy + 120), (cx - rx - 40, cy + 200), 30)
    p.stroke(tail, mane, 40 if not baby else 26, 16, OL, 3)
    _legs(p, (cx - rx * 0.65, cx - rx * 0.25), cy, bot, 46 if not baby else 36, coatd, "#3b2b23")
    p.ell(cx, cy, rx, ry, coat, OL, 5)
    hx, hy = (cx + rx + 10, cy - 175) if not baby else (cx + rx + 30, cy - 150)
    hr = 1.0 if not baby else 0.88
    # encolure
    p.poly([(cx + rx * 0.45, cy - ry * 0.7), (hx - 50 * hr, hy + 30 * hr), (hx + 45 * hr, hy + 50 * hr), (cx + rx * 0.95, cy - 5)],
           coat, OL, 5)
    p.ell(cx, cy, rx - 5, ry - 5, coat)
    p.poly([(cx + rx * 0.47, cy - ry * 0.68), (hx - 48 * hr, hy + 32 * hr), (hx + 43 * hr, hy + 52 * hr), (cx + rx * 0.93, cy - 7)], coat)
    # crinière le long de l'encolure
    for k in range(7 if not baby else 5):
        f = k / 6
        x = cx + rx * 0.45 + (hx - 50 * hr - cx - rx * 0.45) * f
        y = cy - ry * 0.7 + (hy + 30 * hr - cy + ry * 0.7) * f
        p.circ(x - 10, y, 26 * hr if not baby else 18, mane, OL, 3)
    _legs(p, (cx + rx * 0.35, cx + rx * 0.72), cy + 10, bot, 46 if not baby else 36, coat, "#3b2b23")
    for sd in (-1, 1):   # oreilles
        p.poly(rot_ell(hx + sd * 45 * hr, hy - 95 * hr, 20 * hr, 42 * hr, sd * 20), coat, OL, 4)
        p.poly(rot_ell(hx + sd * 45 * hr, hy - 92 * hr, 9 * hr, 26 * hr, sd * 20), "#f7c6b0")
    p.ell(hx, hy, 70 * hr, 108 * hr, coat, OL, 5)
    p.ell(hx, hy - 30 * hr, 12 * hr, 22 * hr, "#ffffff")   # étoile blanche
    p.ell(hx, hy + 62 * hr, 58 * hr, 44 * hr, "#e3b48a", OL, 4)
    _nostrils(p, hx, hy + 52 * hr, 24 * hr, 8 * hr, 11 * hr, "#6b3a2a")
    art.mouth(p, hx, hy + 80 * hr, 18 * hr, mouth_state)
    for k in range(3):   # toupet
        p.circ(hx - 22 * hr + k * 22 * hr, hy - 92 * hr + (k % 2) * 8, 20 * hr if not baby else 14, mane, OL, 3)
    eye(p, hx - 36 * hr, hy - 10 * hr, 16 * hr, closed=blink)
    eye(p, hx + 36 * hr, hy - 10 * hr, 16 * hr, closed=blink)
    cheek(p, hx - 52 * hr, hy + 35 * hr, 12)
    cheek(p, hx + 52 * hr, hy + 35 * hr, 12)
    return p.done()


def _goat_eye(p, x, y, r, closed):
    if closed:
        p.arc(x, y - 2, r, r * 0.8, 20, 160, "#2b2b2b", r * 0.35)
        return
    p.ell(x, y, r * 1.1, r, "#ffe08a", OL, 3)
    p.rect(x - r * 0.78, y - r * 0.3, x + r * 0.78, y + r * 0.3, r * 0.25, "#1f1f2e")
    p.circ(x - r * 0.4, y - r * 0.12, r * 0.18, "#ffffff")


@lru_cache(None)
def chevre(blink=False, mouth_state="smile", baby=False):
    """Cabriole la chèvre (blanche, cornes, barbiche) ou Grignote le chevreau (baby=True, caramel tacheté)."""
    p = Pen(680, 600)
    coat, coatd = ("#f5efe6", "#d8cfc2") if not baby else ("#c99a6c", "#a87a4e")
    cx, cy, rx, ry = (290, 320, 170, 98) if not baby else (300, 370, 125, 76)
    bot = 585
    p.poly(rot_ell(cx - rx + 10, cy - ry + 20, 14, 34, -30), coat, OL, 4)   # petite queue dressée
    _legs(p, (cx - rx * 0.62, cx - rx * 0.2), cy, bot, 40 if not baby else 32, coatd, "#4a3a34")
    p.ell(cx, cy, rx, ry, coat, OL, 5)
    if baby:
        for x, y, r in ((cx - 50, cy - 20, 26), (cx + 40, cy + 25, 20), (cx - 5, cy - 45, 14)):
            p.ell(x, y, r * 1.3, r, "#fff4e6")
    _legs(p, (cx + rx * 0.32, cx + rx * 0.72), cy + 10, bot, 40 if not baby else 32, coat, "#4a3a34")
    hx, hy = (cx + rx + 15, cy - 120) if not baby else (cx + rx + 35, cy - 105)
    hr = 1.0 if not baby else 0.9
    if not baby:   # cornes
        for sd in (-1, 1):
            p.stroke(bezier((hx + sd * 25, hy - 75), (hx + sd * 30, hy - 130), (hx + sd * 70, hy - 150), n=16),
                     "#a5a5ad", 22, 9, OL, 3)
    else:   # petites bosses de cornes
        for sd in (-1, 1):
            p.circ(hx + sd * 26 * hr, hy - 76 * hr, 10, "#e9dcc0", OL, 3)
    for sd in (-1, 1):   # oreilles tombantes
        p.poly(rot_ell(hx + sd * 88 * hr, hy - 5 * hr, 50 * hr, 20 * hr, sd * 30), coat, OL, 4)
        p.poly(rot_ell(hx + sd * 92 * hr, hy - 2 * hr, 30 * hr, 9 * hr, sd * 30), "#ffc9c9")
    p.ell(hx, hy, 72 * hr, 90 * hr, coat, OL, 5)
    if not baby:   # barbiche
        p.poly([(hx - 22, hy + 82), (hx + 22, hy + 82), (hx + 4, hy + 150), (hx - 6, hy + 145)], "#e9e2d6", OL, 4)
    p.ell(hx, hy + 48 * hr, 46 * hr, 34 * hr, "#f3d9cb" if not baby else "#e9c2a0", OL, 3)
    _nostrils(p, hx, hy + 38 * hr, 16 * hr, 6 * hr, 8 * hr, "#8a5a5a")
    art.mouth(p, hx, hy + 60 * hr, 16 * hr, mouth_state)
    _goat_eye(p, hx - 34 * hr, hy - 14 * hr, 23 * hr, blink)
    _goat_eye(p, hx + 34 * hr, hy - 14 * hr, 23 * hr, blink)
    cheek(p, hx - 55 * hr, hy + 28 * hr, 11)
    cheek(p, hx + 55 * hr, hy + 28 * hr, 11)
    return p.done()


@lru_cache(None)
def ane(blink=False, mouth_state="smile", baby=False):
    """Caboche l'âne (gris, très grandes oreilles) ou Pistache l'ânon (baby=True, tout duveteux)."""
    p = Pen(700, 660)
    coat, coatd, light = ("#9a9aa6", "#7a7a86", "#e3e3ea") if not baby else ("#a9a2a0", "#8a8380", "#ece6e2")
    cx, cy, rx, ry = (290, 380, 180, 105) if not baby else (300, 420, 130, 82)
    bot = 645
    tail = bezier((cx - rx + 10, cy - 40), (cx - rx - 30, cy), (cx - rx - 25, cy + 80), (cx - rx - 20, cy + 130), 24)
    p.stroke(tail, coat, 12, 9, OL, 3)
    p.ell(tail[-1][0], tail[-1][1] + 14, 15, 24, "#4a4a55", OL, 3)
    _legs(p, (cx - rx * 0.62, cx - rx * 0.22), cy, bot, 46 if not baby else 36, coatd, "#3b3541")
    p.ell(cx, cy, rx, ry, coat, OL, 5)
    p.ell(cx + 10, cy + ry * 0.45, rx * 0.65, ry * 0.4, light)
    p.line([(cx + rx * 0.1, cy - ry + 6), (cx + rx * 0.1, cy - ry * 0.2)], "#5c5c68", 10)   # croix du dos
    _legs(p, (cx + rx * 0.32, cx + rx * 0.7), cy + 10, bot, 46 if not baby else 36, coat, "#3b3541")
    hx, hy = (cx + rx + 15, cy - 140) if not baby else (cx + rx + 35, cy - 120)
    hr = 1.0 if not baby else 0.88
    for sd in (-1, 1):   # très grandes oreilles
        p.poly(rot_ell(hx + sd * 50 * hr, hy - 150 * hr, 30 * hr, 92 * hr, sd * 14), coat, OL, 5)
        p.poly(rot_ell(hx + sd * 50 * hr, hy - 145 * hr, 15 * hr, 70 * hr, sd * 14), "#f3d0d8")
        p.ell(hx + sd * 50 * hr + sd * 22 * math.sin(math.radians(14)) * 4, hy - 226 * hr, 12 * hr, 12 * hr, "#4a4a55")
    p.ell(hx, hy, 80 * hr, 98 * hr, coat, OL, 5)
    for k in range(4):   # crinière courte en brosse
        p.poly([(hx - 30 * hr + k * 20 * hr, hy - 88 * hr), (hx - 20 * hr + k * 20 * hr, hy - 118 * hr),
                (hx - 10 * hr + k * 20 * hr, hy - 88 * hr)], "#4a4a55", OL, 2)
    p.ell(hx, hy + 55 * hr, 62 * hr, 46 * hr, light, OL, 4)
    _nostrils(p, hx, hy + 45 * hr, 24 * hr, 9 * hr, 7 * hr, "#5c5c68")
    art.mouth(p, hx, hy + 72 * hr, 18 * hr, mouth_state)
    p.circ(hx - 36 * hr, hy - 15 * hr, 26 * hr, light)
    p.circ(hx + 36 * hr, hy - 15 * hr, 26 * hr, light)
    eye(p, hx - 36 * hr, hy - 15 * hr, 16 * hr, closed=blink)
    eye(p, hx + 36 * hr, hy - 15 * hr, 16 * hr, closed=blink)
    cheek(p, hx - 64 * hr, hy + 25 * hr, 12)
    cheek(p, hx + 64 * hr, hy + 25 * hr, 12)
    return p.done()


def _bill(p, x, y, w, h, state, col="#ff922b"):
    if state == "open":
        p.ell(x, y - h * 0.45, w, h * 0.7, col, OL, 3)
        p.ell(x, y + h * 0.9, w * 0.85, h * 0.6, col, OL, 3)
        p.ell(x, y + h * 0.25, w * 0.6, h * 0.35, "#6b2333")
    else:
        p.ell(x, y, w, h, col, OL, 3)
        p.arc(x, y - h * 0.1, w * 0.75, h * 0.5, 20, 160, "#d9480f", 3)
    p.ell(x - w * 0.3, y - h * 0.45, 4, 3, "#d9480f")
    p.ell(x + w * 0.3, y - h * 0.45, 4, 3, "#d9480f")


@lru_cache(None)
def cane(blink=False, mouth_state="smile", baby=False):
    """Barbotine la cane (blanche, bec orange) ou Plouf le caneton (baby=True, jaune duveteux)."""
    p = Pen(520, 560)
    body, bodyd = ("#ffffff", "#e3e7ee") if not baby else ("#ffe066", "#fcc419")
    hr = 1.0 if not baby else 0.85
    for x in (215, 305):   # pattes palmées
        p.stroke([(x, 470), (x, 520)], "#f76707", 12, 12)
        p.poly([(x - 34, 548), (x, 512), (x + 34, 548), (x + 12, 540), (x, 548), (x - 12, 540)], "#ff922b", OL, 3)
    tx = 0 if not baby else 35
    p.poly([(110 + tx, 330 + tx), (40 + tx, 270 + tx), (70 + tx, 350 + tx)], body, OL, 4)   # queue
    p.ell(260, 380, 170 if not baby else 140, 130 if not baby else 110, body, OL, 5)
    p.poly(rot_ell(205, 375, 95 if not baby else 70, 52 if not baby else 40, -15), bodyd, OL, 4)   # aile
    hx, hy = 290, 185 if not baby else 220
    p.circ(hx, hy, 95 * hr, body, OL, 5)
    if baby:
        for k in range(3):
            p.ell(hx - 12 + k * 12, hy - 92 * hr, 6, 14, body, OL, 2)
    eye(p, hx - 36 * hr, hy - 18 * hr, 17 * hr, closed=blink)
    eye(p, hx + 36 * hr, hy - 18 * hr, 17 * hr, closed=blink)
    cheek(p, hx - 62 * hr, hy + 25 * hr, 13)
    cheek(p, hx + 62 * hr, hy + 25 * hr, 13)
    _bill(p, hx, hy + 38 * hr, 62 * hr, 24 * hr, mouth_state)
    return p.done()


@lru_cache(None)
def poule(blink=False, mouth_state="smile"):
    """Cocotte la poule rousse : crête et barbillons rouges, bec jaune."""
    p = Pen(540, 560)
    body, bodyd = "#c8743b", "#9c5428"
    for x in (220, 300):
        p.stroke([(x, 470), (x, 528)], "#f59f00", 12, 12)
        for d in (-26, 0, 26):
            p.stroke([(x, 528), (x + d, 548)], "#f59f00", 9, 7)
    for k, col in enumerate(("#5c2c16", "#7a3a1c", "#9c5428")):   # plumes de la queue
        p.poly(rot_ell(100 + k * 10, 270 + k * 25, 34, 92, -30 + k * 18), col, OL, 4)
    p.ell(265, 380, 165, 135, body, OL, 5)
    p.ell(300, 420, 90, 75, "#e3a06a")
    p.poly(rot_ell(215, 380, 95, 55, -12), bodyd, OL, 4)
    for k in range(3):
        p.arc(185 + k * 32, 385, 26, 20, 20, 160, "#7a3a1c", 4)
    hx, hy = 320, 190
    for k, (dx, r) in enumerate(((-38, 26), (-8, 32), (24, 26))):   # crête
        p.circ(hx + dx, hy - 82 - (6 if k == 1 else 0), r, "#f03e3e", OL, 4)
    p.circ(hx, hy, 88, body, OL, 5)
    p.ell(hx - 10, hy - 30, 50, 30, "#d98850")
    eye(p, hx - 34, hy - 18, 16, closed=blink)
    eye(p, hx + 34, hy - 18, 16, closed=blink)
    cheek(p, hx - 60, hy + 22, 12)
    cheek(p, hx + 60, hy + 22, 12)
    p.ell(hx, hy + 70, 16, 24, "#f03e3e", OL, 3)   # barbillon
    if mouth_state == "open":
        p.poly([(hx - 22, hy + 10), (hx + 22, hy + 10), (hx, hy + 32)], "#fcc419", OL, 3)
        p.poly([(hx - 15, hy + 44), (hx + 15, hy + 44), (hx, hy + 60)], "#fcc419", OL, 3)
        p.poly([(hx - 12, hy + 30), (hx + 12, hy + 30), (hx + 10, hy + 46), (hx - 10, hy + 46)], "#6b2333")
    else:
        p.poly([(hx - 22, hy + 14), (hx + 22, hy + 14), (hx, hy + 48)], "#fcc419", OL, 3)
    return p.done()


@lru_cache(None)
def piou_oeuf(blink=False, mouth_state="smile"):
    """Piou qui sort la tête de son œuf craquelé."""
    img = Image.new("RGBA", (400, 480), (0, 0, 0, 0))
    img.alpha_composite(poussin(blink, mouth_state).resize((300, 300), Image.LANCZOS), (52, 40))
    p = Pen(400, 480)
    zz = [(70, 270), (110, 235), (140, 275), (180, 240), (215, 280), (255, 238), (290, 275), (330, 245)]
    egg = zz + [(345, 330), (330, 400), (280, 455), (200, 472), (120, 455), (70, 400), (58, 330)]
    p.poly(egg, "#fff9db", OL, 5)
    p.stroke(bezier((120, 330), (160, 360), (200, 340), (240, 380), 20), "#e9d8a6", 6, 4)
    img.alpha_composite(p.done())
    return img


@lru_cache(None)
def oeuf(crack=0):
    p = Pen(260, 320)
    p.ell(130, 170, 110, 140, "#fff9db", OL, 5)
    p.ell(95, 110, 26, 40, (255, 255, 255, 180))
    if crack:
        p.line([(80, 120), (110, 150), (130, 125), (160, 160), (185, 130)], OL, 5)
    return p.done()


def F_(fn, **kw):
    return lambda b=False, m="smile": fn(b, m, **kw)


VACHE, VEAU = F_(vache), F_(vache, baby=True)
TRUIE, PORCELET = F_(cochon), F_(cochon, baby=True)
TRUIE_B, PORCELET_B = F_(cochon, mud=True), F_(cochon, baby=True, mud=True)
BREBIS, AGNEAU = F_(mouton), F_(mouton, baby=True)
JUMENT, POULAIN = F_(cheval), F_(cheval, baby=True)
CHEVRE, CHEVREAU = F_(chevre), F_(chevre, baby=True)
CANE, CANETON = F_(cane), F_(cane, baby=True)
ANE, ANON = F_(ane), F_(ane, baby=True)
POULE = F_(poule)
PIOU = F_(poussin)
PIOU_OEUF = F_(piou_oeuf)
TRUFFE = F_(chien)
POMPON = lambda b=False, m="smile": lapin(b, m, False)

CAST = {
    "vache": dict(fn=VACHE, voice=(1.1, 0.9), name="Marguerite la vache", tag="#495057"),
    "veau": dict(fn=VEAU, voice=(0.96, 1.26), name="Praline le veau", tag="#d6336c"),
    "truie": dict(fn=TRUIE, voice=(1.06, 1.0), name="Patouille la truie", tag="#e64980"),
    "porcelet": dict(fn=PORCELET, voice="tres_aigu", name="Gadoue le porcelet", tag="#f06595"),
    "brebis": dict(fn=BREBIS, voice="doux", name="Frisette la brebis", tag="#ae3ec9"),
    "agneau": dict(fn=AGNEAU, voice=(0.94, 1.34), name="Bouclette l'agneau", tag="#7048e8"),
    "truffe": dict(fn=TRUFFE, voice=(1.02, 1.05), name="Truffe le chien de berger", tag="#e8590c"),
    "jument": dict(fn=JUMENT, voice=(1.06, 0.98), name="Comète la jument", tag="#a0522d"),
    "poulain": dict(fn=POULAIN, voice=(0.97, 1.22), name="Galopin le poulain", tag="#d9480f"),
    "chevre": dict(fn=CHEVRE, voice=(1.0, 1.12), name="Cabriole la chèvre", tag="#5c940d"),
    "chevreau": dict(fn=CHEVREAU, voice=(0.93, 1.36), name="Grignote le chevreau", tag="#2b8a3e"),
    "cane": dict(fn=CANE, voice=(1.03, 1.08), name="Barbotine la cane", tag="#1c7ed6"),
    "caneton": dict(fn=CANETON, voice="tres_aigu", name="Plouf le caneton", tag="#f59f00"),
    "pompon": dict(fn=POMPON, voice=(0.93, 1.3), name="Pompon le lapin", tag="#d6336c"),
    "ane": dict(fn=ANE, voice=(1.12, 0.88), name="Caboche l'âne", tag="#5c5f66"),
    "anon": dict(fn=ANON, voice=(0.96, 1.28), name="Pistache l'ânon", tag="#868e96"),
    "poule": dict(fn=POULE, voice=(1.04, 1.06), name="Cocotte la poule", tag="#c92a2a"),
    "piou": dict(fn=PIOU, voice=(0.92, 1.45), name="Piou le poussin", tag="#f08c00"),
}


def who(key, **k):
    d = dict(CAST[key])
    d.update(k)
    return d


# ================================================================ décors
def _sky_ground(top, bottom, ground_y, grass, hill_cols, seed, sun=True, sun_xy=(1560, 60)):
    img = to_img(vgrad(top, bottom))
    if sun:
        img.alpha_composite(art.sun(190, face=False), sun_xy)
    p = Pen(W, H, 2)
    for k, col in enumerate(hill_cols):
        hills(p, ground_y - 170 + k * 70, 40 - k * 8, col, seed + k, 0.8 + 0.3 * k)
    p.rect(0, ground_y, W, H, 0, grass)
    hills(p, ground_y, 12, grass, seed + 9, 1.5)
    return img, p


def _fence(p, y, x0=0, x1=W, col="#c0894f", step=130):
    for x in range(int(x0) + 30, int(x1), step):
        p.rect(x - 14, y - 120, x + 14, y + 10, 6, col, OL, 3)
        p.poly([(x - 14, y - 120), (x, y - 140), (x + 14, y - 120)], col, OL, 3)
    for yy in (y - 95, y - 45):
        p.rect(x0, yy, x1, yy + 22, 6, "#d9a066", OL, 3)


def _barn(p, x, y, s=1.0):
    """Grange rouge : x = gauche, y = sol."""
    w, h = 420 * s, 300 * s
    p.rect(x, y - h, x + w, y, 4, "#d6453d", OL, 5)
    p.poly([(x - 30 * s, y - h), (x + w / 2, y - h - 170 * s), (x + w + 30 * s, y - h)], "#a92e27", OL, 5)
    p.poly([(x + 20 * s, y - h - 8 * s), (x + w / 2, y - h - 150 * s), (x + w - 20 * s, y - h - 8 * s)], "#d6453d")
    p.circ(x + w / 2, y - h - 60 * s, 36 * s, "#fff3bf", OL, 4)
    dx0, dx1 = x + w / 2 - 95 * s, x + w / 2 + 95 * s
    p.rect(dx0, y - 200 * s, dx1, y, 0, "#8a2a22", OL, 4)
    p.line([(dx0, y - 200 * s), (dx1, y)], "#ffffff", 8 * s)
    p.line([(dx1, y - 200 * s), (dx0, y)], "#ffffff", 8 * s)
    p.rect(dx0, y - 200 * s, dx1, y, 0, None, "#ffffff", 8 * s)
    for wx in (x + 50 * s, x + w - 100 * s):
        p.rect(wx, y - h + 50 * s, wx + 50 * s, y - h + 100 * s, 4, "#fff3bf", "#ffffff", 5)


def _flowers(p, n, y0, y1, seed, x0=0, x1=W):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        col = rnd.choice(["#ffffff", "#ffd43b", "#ff8fab", "#ffffff"])
        for k in range(5):
            a = k * 2 * math.pi / 5
            p.circ(x + 8 * math.cos(a), y + 8 * math.sin(a), 6, col)
        p.circ(x, y, 5, "#f59f00")


@lru_cache(None)
def bg_ferme(v=0):
    """La ferme : grange rouge, silo, clôture, prairie. v=0 matin, v=1 soir doré."""
    sky = (("#74c0fc", "#e7f5ff"), ("#ff9a76", "#ffe8a3"))[v]
    img, p = _sky_ground(*sky, 800, "#8ccf5b" if v == 0 else "#a3c75a", ["#b5dd8a", "#9fd06f"], 5,
                         sun_xy=(1560, 60) if v == 0 else (220, 380))
    for cx, cy in ((420, 170), (1100, 120)):
        p.ell(cx, cy, 120, 36, (255, 255, 255, 210))
        p.ell(cx - 50, cy - 22, 70, 36, (255, 255, 255, 210))
    _barn(p, 1330, 800, 1.05)
    p.rect(1810, 380, 1900, 800, 40, "#ced4da", OL, 4)   # silo
    p.ell(1855, 385, 46, 30, "#adb5bd", OL, 4)
    for y in (480, 580, 680):
        p.line([(1812, y), (1898, y)], "#adb5bd", 4)
    _fence(p, 860, 0, 1300)
    _flowers(p, 40, 900, H - 10, 3)
    img.alpha_composite(p.done())
    if v == 1:
        img.alpha_composite(Image.new("RGBA", (W, H), (255, 150, 60, 35)))
    return img.convert("RGB")


@lru_cache(None)
def bg_boue():
    """L'enclos des cochons : grande flaque de boue, auge, clôture."""
    img, p = _sky_ground("#8ec9f5", "#f1f9ff", 760, "#93c96a", ["#b9de95"], 12)
    _fence(p, 820, 0, W, "#b07a45", 150)
    p.ell(700, 980, 620, 120, "#7a5536", OL, 5)
    p.ell(700, 975, 560, 95, "#8d6748")
    for x, y, r in ((420, 950, 30), (800, 1000, 22), (1050, 955, 26), (600, 1010, 16)):
        p.ell(x, y, r * 1.6, r * 0.6, "#a07a58")
    p.rect(1480, 900, 1800, 980, 14, "#a0703e", OL, 4)   # auge
    p.rect(1500, 892, 1780, 912, 8, "#6b4a2b")
    for x in (1520, 1760):
        p.rect(x - 14, 970, x + 14, 1010, 4, "#8a5a33", OL, 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_pre():
    """Le pré des moutons : collines vertes, grand arbre, petits moutons au loin."""
    img, p = _sky_ground("#a5d8ff", "#f8fbff", 760, "#7fcf6a", ["#c3e8a0", "#a6dc85"], 21)
    for cx, cy in ((300, 140), (900, 200), (1500, 130)):
        p.ell(cx, cy, 110, 34, "#ffffff")
        p.ell(cx + 40, cy - 22, 65, 34, "#ffffff")
    for x, y in ((1250, 640), (1330, 660), (1500, 630), (1700, 670), (380, 650)):
        for k in range(5):
            p.circ(x - 24 + k * 12, y - 8 * (k % 2), 16, "#ffffff", OL, 2)
        p.ell(x + 34, y, 11, 13, "#5c4a4a")
    p.rect(1580, 420, 1630, 780, 12, "#8a5a33", OL, 4)   # arbre
    for dx, dy, r in ((-90, -40, 110), (70, -60, 120), (0, -160, 130), (-10, 20, 100)):
        p.circ(1605 + dx, 420 + dy, r, "#4caf50", OL, 4)
    _flowers(p, 50, 800, H - 10, 7)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_ecurie():
    """L'écurie : murs en planches, paille, fenêtre sur le ciel, fer à cheval et bottes de foin."""
    img = to_img(vgrad("#c78b52", "#9a6334"))
    p = Pen(W, H, 2)
    for x in range(0, W, 120):
        p.line([(x, 0), (x, 860)], "#8a5228", 5)
    p.rect(0, 0, W, 60, 0, "#6b3d1f")
    for x in range(100, W, 400):
        p.rect(x, 0, x + 50, 860, 0, "#7a4620", OL, 3)
    p.rect(1240, 180, 1660, 480, 10, "#a5d8ff", OL, 6)   # fenêtre
    p.ell(1360, 280, 90, 28, "#ffffff")
    hills(p, 420, 20, "#8ccf5b", 3)
    p.rect(1240, 420, 1660, 480, 0, "#8ccf5b")
    p.line([(1450, 180), (1450, 480)], OL, 8)
    p.line([(1240, 330), (1660, 330)], OL, 8)
    p.rect(1240, 180, 1660, 480, 10, None, "#6b3d1f", 14)
    p.arc(1050, 300, 50, 60, 200, 340, "#adb5bd", 16)   # fer à cheval
    p.arc(1050, 300, 50, 60, 200, 340, OL, 3)
    p.rect(0, 860, W, H, 0, "#f2cf63")   # paille
    rnd = random.Random(8)
    for _ in range(260):
        x, y = rnd.uniform(0, W), rnd.uniform(850, H)
        a = rnd.uniform(-0.6, 0.6)
        p.line([(x, y), (x + 40 * math.cos(a), y + 12 * math.sin(a))], rnd.choice(["#e0b743", "#fae38a", "#d9a92e"]), 4)
    for x, y in ((1500, 860), (1750, 860), (1625, 740)):   # bottes de foin
        p.rect(x - 120, y - 120, x + 120, y, 16, "#e8c252", OL, 4)
        for k in range(1, 4):
            p.line([(x - 110, y - 120 + k * 30), (x + 110, y - 120 + k * 30)], "#c9a03a", 3)
        p.rect(x - 60, y - 120, x - 45, y, 0, "#b5651d")
        p.rect(x + 45, y - 120, x + 60, y, 0, "#b5651d")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_rochers():
    """Le coin des chèvres : rochers à escalader, montagne au loin."""
    img, p = _sky_ground("#74c0fc", "#e3f2ff", 820, "#9ccc65", ["#c5e1a5"], 33)
    p.poly([(900, 820), (1300, 260), (1520, 420), (1700, 300), (W, 700), (W, 820)], "#8a8fa3", OL, 4)
    p.poly([(1240, 345), (1300, 260), (1360, 340), (1320, 330), (1290, 350)], "#ffffff")
    p.poly([(1650, 345), (1700, 300), (1750, 360), (1700, 350)], "#ffffff")
    for x, y, rx, ry, col in ((1250, 820, 260, 150, "#adb5bd"), (1600, 840, 220, 110, "#ced4da"), (1450, 700, 120, 80, "#bac1c9"),
                              (180, 900, 200, 90, "#b5bcc4")):
        p.ell(x, y, rx, ry, col, OL, 4)
        p.arc(x - rx * 0.2, y - ry * 0.3, rx * 0.4, ry * 0.3, 200, 320, "#ffffff", 5)
    _flowers(p, 25, 900, H - 10, 9)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_mare():
    """La mare : eau bleue, roseaux, nénuphars, berge d'herbe."""
    img, p = _sky_ground("#99e9f2", "#f3fcff", 700, "#86c95f", ["#b2df8a"], 44)
    p.ell(1000, 850, 900, 170, "#4dabf7", OL, 5)
    p.ell(1000, 845, 860, 145, "#74c0fc")
    for k in range(9):
        x = 400 + k * 150
        p.arc(x, 820 + (k % 3) * 40, 40, 10, 200, 340, (255, 255, 255, 200), 4)
    for x, y in ((1300, 900), (1550, 800), (900, 790)):   # nénuphars
        p.ell(x, y, 60, 22, "#51cf66", OL, 3)
        p.poly([(x, y), (x + 50, y - 10), (x + 50, y + 10)], "#74c0fc")
    p.circ(1310, 890, 14, "#ffc9e3", OL, 2)
    for x in list(range(1620, 1900, 40)) + list(range(60, 260, 45)):   # roseaux
        hgt = 200 + (x * 7) % 90
        p.stroke([(x, 900), (x + 10, 900 - hgt)], "#2f9e44", 10, 6)
        p.rect(x + 2, 900 - hgt - 10, x + 20, 900 - hgt + 50, 9, "#8a5228", OL, 2)
    p.poly([(0, 960), (500, 930), (900, 1000), (1100, H), (0, H)], "#86c95f")
    _flowers(p, 18, 980, H - 10, 5, 0, 700)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_potager():
    """Le potager avec le clapier : rangées de carottes et de salades."""
    img, p = _sky_ground("#a5d8ff", "#fff9db", 760, "#94d82d", ["#c0eb75"], 55)
    p.rect(1350, 520, 1800, 820, 10, "#c78b52", OL, 5)   # clapier
    p.poly([(1320, 520), (1575, 400), (1830, 520)], "#a0522d", OL, 5)
    for x0 in (1380, 1590):
        p.rect(x0, 560, x0 + 180, 760, 6, "#5c3d2e", OL, 3)
        for k in range(1, 6):
            p.line([(x0 + k * 30, 560), (x0 + k * 30, 760)], "#adb5bd", 3)
    p.rect(0, 880, W, H, 0, "#a0703e")
    for row, y in enumerate((920, 1010)):
        for k in range(14):
            x = 80 + k * 135 + row * 60
            if row == 0:
                for d in (-14, 0, 14):
                    p.poly(rot_ell(x + d, y - 30, 8, 26, d * 1.5), "#40c057", OL, 2)
                p.poly([(x - 14, y - 8), (x + 14, y - 8), (x, y + 22)], "#ff922b", OL, 2)
            else:
                p.circ(x, y - 5, 30, "#8ce99a", OL, 3)
                p.circ(x, y - 5, 16, "#b2f2bb")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_poulailler():
    """Le poulailler : planches claires, pondoirs pleins de paille, perchoir."""
    img = to_img(vgrad("#f3d9a4", "#d9b77a"))
    p = Pen(W, H, 2)
    for x in range(0, W, 100):
        p.line([(x, 0), (x, 820)], "#c9a46a", 4)
    p.rect(0, 0, W, 50, 0, "#a0703e")
    p.rect(150, 260, 1100, 280, 8, "#8a5228", OL, 3)   # perchoir
    for k in range(3):   # pondoirs
        x = 1250 + k * 220
        p.rect(x, 300, x + 190, 480, 8, "#b07a45", OL, 4)
        p.rect(x + 15, 330, x + 175, 470, 6, "#5c3d2e")
        p.ell(x + 95, 455, 75, 30, "#f2cf63", OL, 3)
        if k != 1:
            p.ell(x + 95, 440, 22, 28, "#fff9db", OL, 3)
    p.rect(1220, 480, 1910, 500, 4, "#8a5228", OL, 3)
    p.rect(300, 420, 560, 640, 8, "#a5d8ff", OL, 6)   # fenêtre ronde
    p.line([(430, 420), (430, 640)], OL, 6)
    p.rect(0, 820, W, H, 0, "#f2cf63")
    rnd = random.Random(13)
    for _ in range(220):
        x, y = rnd.uniform(0, W), rnd.uniform(815, H)
        a = rnd.uniform(-0.6, 0.6)
        p.line([(x, y), (x + 36 * math.cos(a), y + 10 * math.sin(a))], rnd.choice(["#e0b743", "#fae38a", "#d9a92e"]), 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_quiz_ferme():
    img = to_img(radial("#c0eb75", "#2b8a3e", r=1300))
    p = Pen(W, H, 2)
    rnd = random.Random(42)
    for _ in range(70):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        if 300 < x < 1620 and 180 < y < 980:
            continue
        col = rnd.choice(["#ffffff", "#fff3bf", "#ffd8e8"])
        for k in range(6):
            a = k * math.pi / 3
            p.circ(x + 12 * math.cos(a), y + 12 * math.sin(a), 9, col)
        p.circ(x, y, 8, "#fab005")
    for x, y in ((130, 160), (1800, 170), (1790, 960)):   # traces de sabots
        p.ell(x - 14, y, 12, 22, (255, 255, 255, 90))
        p.ell(x + 14, y, 12, 22, (255, 255, 255, 90))
    img.alpha_composite(p.done())
    return img.convert("RGB")


kit2.bg_quiz = bg_quiz_ferme


# ================================================================ effets
def farm_fx(F, S, t):
    drift_clouds(F, t, 2, 150, seed=4, scale=0.55)
    birds(F, S, t, 230)


def meadow_fx(F, S, t):
    butterflies(F, t, [(900, 560), (1650, 330)], seed=S.idx)


@lru_cache(None)
def mud_splash(r):
    p = Pen(int(r * 3), int(r * 2), 2)
    for dx, dy, k in ((-0.8, 0.3, 0.45), (0, 0, 0.6), (0.8, 0.25, 0.4)):
        p.circ(r * 1.5 + dx * r, r + dy * r, r * k, "#8d6748", OL, 2)
    return p.done()


def boue_fx(F, S, t):
    for i in range(4):
        k = ((t * 0.8 + i * 0.37) % 1.6) / 1.6
        if k < 0.5:
            F.put(mud_splash(26), 500 + i * 170, 960 - 80 * math.sin(math.pi * k * 2), sc=0.5 + k, alpha=1 - k * 2)


@lru_cache(None)
def heart(size=60):
    p = Pen(size, size, 2)
    s = size
    p.circ(s * 0.3, s * 0.35, s * 0.25, "#ff6b81")
    p.circ(s * 0.7, s * 0.35, s * 0.25, "#ff6b81")
    p.poly([(s * 0.07, s * 0.45), (s * 0.93, s * 0.45), (s * 0.5, s * 0.92)], "#ff6b81")
    return p.done()


def hearts_fx(x, y):
    def fx(F, S, t):
        for i in range(3):
            k = ((t * 0.5 + i / 3) % 1)
            F.put(heart(54), x + 40 * math.sin(t * 2 + i * 2), y - 220 * k, sc=0.6 + 0.4 * k, alpha=1 - k)
    return fx


def pond_fx(F, S, t):
    for i in range(5):
        k = ((t * 0.4 + i * 0.2) % 1)
        x = 700 + i * 220
        F.put(_ring(), x, 860 + (i % 2) * 40, sc=0.4 + k, alpha=(1 - k) * 0.8)


@lru_cache(None)
def _ring():
    p = Pen(200, 60, 2)
    p.ell(100, 30, 95, 26, None, (255, 255, 255, 220), 4)
    return p.done()


def floater(key, base_y, amp=10, speed=1.6):
    def fx(F, S, t):
        S.cast[key]["y"] = base_y + amp * math.sin(t * speed)
    return fx


def hay_fx(F, S, t):
    rnd = random.Random(3)
    for i in range(10):
        x = rnd.uniform(0, W) + 30 * math.sin(t * 0.7 + i)
        y = (rnd.uniform(0, H) + t * 25) % H
        F.put(art.mini_star(14, "#fff3bf"), x, y, alpha=0.5)


# ================================================================ scènes
def intro_fx(F, S, t):
    farm_fx(F, S, t)
    for i, (fn, x, sc) in enumerate(((VACHE, 1000, 0.55), (TRUIE, 1350, 0.5), (CANE, 1640, 0.5), (POULE, 1850, 0.42))):
        t0 = 1.4 + i * 0.35
        if t < t0:
            continue
        k = back_out(prog(t, t0, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, H - 25 - hop + (1 - k) * 400, sc, rot=rot, anchor="b", sx=sx, sy=sy)


s_intro = intro2("Le grand quiz de la ferme", [
    "Coucou, c'est Mini ! Savais-tu qu'un bébé de la ferme parle déjà à sa maman… avant même d'être né ? À la fin du grand quiz, tu sauras lequel !",
    "Bienvenue au grand quiz des animaux de la ferme et de leurs petits ! Onze questions, et après chaque réponse, une famille de la ferme vient te parler. Prépare tes doigts pour compter tes bonnes réponses !",
    "Mets tes bottes : on entre dans la ferme !",
], lambda: bg_ferme(0), title_cue=1, extras=intro_fx, title_ol="#2b8a3e")


def Q(n, question, options, good, ask, answer):
    return quiz2(n, question, options, good, [ask, answer], total=N_Q)


# ---- 1. le veau
q1 = Q(1, "Comment s'appelle le bébé de la vache ?", ["Le veau", "Le poulain", "L'agneau"], 0,
       "Question numéro un ! Comment s'appelle le bébé de la vache ? Le veau, le poulain, ou l'agneau ?",
       "Le veau ! Le papa s'appelle le taureau, la maman, la vache, et le bébé, le veau.")
e1 = talk2("MARGUERITE ET PRALINE", [
    ("vache", "Meuh ! Bonjour, je m'appelle Marguerite, et je suis une vache. Et voici mon bébé, Praline !"),
    ("veau", "Coucou ! Je suis un veau. Moi, je bois le bon lait de ma maman."),
    ("mini", "Et toi, Marguerite, qu'est-ce que tu manges ?"),
    ("vache", "De l'herbe, beaucoup d'herbe ! Quand je parle, on dit que je meugle. Écoute bien : meuh !"),
    ("veau", "Meuh ! Moi aussi, je sais meugler !"),
], lambda: bg_ferme(0), {"vache": who("vache", x=480, y=1020, sc=0.95), "veau": who("veau", x=930, y=1030, sc=0.62)},
    extras=farm_fx, lab_bg="#495057", chips_x=1480, chips_y0=300,
    chip_items=[(0, "La vache", "#495057"), (1, "Le veau boit du lait", "#d6336c"), (3, "La vache meugle", "#1c7ed6")])

# ---- 2. la boue
q2 = Q(2, "Pourquoi le cochon se roule-t-il dans la boue ?", ["Pour avoir moins chaud", "Pour se cacher", "Pour dormir"], 0,
       "Question numéro deux ! Pourquoi le cochon se roule-t-il dans la boue ? Pour avoir moins chaud, pour se cacher, ou pour dormir ?",
       "Pour avoir moins chaud ! La boue mouillée le rafraîchit, comme un bain frais.")
e2 = talk2("PATOUILLE ET GADOUE", [
    ("truie", "Groin groin ! Je suis Patouille, la truie, c'est comme ça qu'on appelle la maman cochon. Et voici Gadoue, mon porcelet !"),
    ("porcelet", "Splatch ! J'adore la boue ! C'est tout frais, tout doux !"),
    ("truie", "Nous, les cochons, on transpire très peu. Alors quand il fait chaud, la boue nous rafraîchit."),
    ("mini", "Ce n'est donc pas parce que vous êtes sales !"),
    ("porcelet", "Mais non ! On se rafraîchit, c'est tout. Splatch !"),
], bg_boue, {"truie": who("truie", fn=TRUIE_B, x=470, y=1010, sc=0.95), "porcelet": who("porcelet", fn=PORCELET_B, x=900, y=1030, sc=0.62)},
    extras=boue_fx, lab_bg="#e64980", chips_x=1480, chips_y0=280,
    chip_items=[(0, "Truie + porcelet", "#e64980"), (2, "Il transpire très peu", "#1c7ed6"), (2, "La boue rafraîchit", "#8d6748")])

# ---- 3. l'agneau
q3 = Q(3, "Comment s'appelle le bébé de la brebis ?", ["Le chaton", "L'agneau", "Le veau"], 1,
       "Question numéro trois ! Comment s'appelle le bébé de la brebis, la maman mouton ? Le chaton, l'agneau, ou le veau ?",
       "L'agneau ! Et quand il appelle sa maman, il bêle : bêêê !")
e3 = talk2("FRISETTE ET BOUCLETTE", [
    ("brebis", "Bêêê ! Je suis Frisette, la brebis. Ma laine est toute frisée, elle me tient chaud."),
    ("agneau", "Et moi, je suis Bouclette, son agneau ! Je me suis mis debout tout seul, quelques minutes après ma naissance."),
    ("mini", "Frisette, comment fais-tu pour retrouver Bouclette au milieu du troupeau ?"),
    ("brebis", "Grâce à son odeur, que je connais dès les premières heures ! Et très vite, je reconnais aussi sa petite voix."),
    ("agneau", "Bêêê ! Maman, je suis là !"),
], bg_pre, {"brebis": who("brebis", x=470, y=1020, sc=0.95), "agneau": who("agneau", x=920, y=1030, sc=0.66)},
    extras=meadow_fx, lab_bg="#ae3ec9", chips_x=1460, chips_y0=300,
    chip_items=[(0, "La brebis", "#ae3ec9"), (1, "Debout en quelques minutes", "#7048e8"), (3, "Son odeur et sa voix", "#e8590c")])

# ---- 4. le chien de berger
q4 = Q(4, "Quel animal aide le berger à rassembler les moutons ?", ["Le cochon", "La poule", "Le chien"], 2,
       "Question numéro quatre ! Quel animal aide le berger à rassembler les moutons ? Le cochon, la poule, ou le chien ?",
       "Le chien ! On l'appelle le chien de berger.")
e4 = talk2("TRUFFE, CHIEN DE BERGER", [
    ("truffe", "Wouf ! C'est moi, Truffe ! Aujourd'hui, je suis chien de berger."),
    ("truffe", "Mon travail, c'est de garder les moutons tous ensemble. Je tourne autour du troupeau, et hop, tout le monde rentre à la bergerie !"),
    ("brebis", "Merci, Truffe ! Grâce à toi, aucun mouton ne se perd."),
    ("mini", "Bravo, Truffe ! Tu es un vrai champion du travail d'équipe !"),
], bg_pre, {"truffe": who("truffe", x=450, y=1030, sc=0.85),
            "brebis": who("brebis", x=950, y=1020, sc=0.75, enter=("c2", 1500, 1.4))},
    extras=meadow_fx, lab_bg="#e8590c", chips_x=1480, chips_y0=280,
    chip_items=[(0, "Le chien de berger", "#e8590c"), (1, "Il rassemble le troupeau", "#2b8a3e")])

# ---- 5. le poulain
q5 = Q(5, "Que fait le poulain quelques minutes après sa naissance ?", ["Il s'envole", "Il essaie de se lever", "Il nage"], 1,
       "Question numéro cinq ! Que fait le bébé cheval, le poulain, quelques minutes après sa naissance ? Il s'envole, il essaie de se mettre debout, ou il part nager ?",
       "Il essaie de se mettre debout ! Ses grandes jambes tremblent un peu, mais il y arrive.")
e5 = talk2("COMÈTE ET GALOPIN", [
    ("jument", "Bonjour ! Je suis Comète, la jument : c'est la maman cheval. Et voici mon poulain, Galopin !"),
    ("poulain", "Quand je suis né, j'ai vite essayé de me mettre debout. Mes jambes tremblaient… mais j'ai réussi !"),
    ("jument", "Ensuite, il a bu mon lait. Et quand je l'appelle, je hennis : hiii !"),
    ("mini", "On a déjà fait la moitié du grand quiz ! Et tout à l'heure, tu vas découvrir quel bébé parle à sa maman avant même d'être né !"),
], bg_ecurie, {"jument": who("jument", x=470, y=1040, sc=0.9), "poulain": who("poulain", x=920, y=1045, sc=0.66)},
    extras=hay_fx, lab_bg="#a0522d", chips_x=1480, chips_y0=560,
    chip_items=[(0, "La jument et le poulain", "#a0522d"), (1, "Vite debout !", "#2b8a3e"), (2, "Le cheval hennit", "#1c7ed6")])

# ---- 6. les yeux de la chèvre
q6 = Q(6, "Quelle forme ont les pupilles des yeux de la chèvre ?", ["Un cœur", "Un rectangle", "Une étoile"], 1,
       "Question numéro six ! Quelle forme ont les pupilles, le petit rond noir au milieu de l'œil, chez la chèvre ? Un cœur, un rectangle, ou une étoile ?",
       "Un rectangle ! Regarde bien les yeux de Cabriole.")
e6 = talk2("CABRIOLE ET GRIGNOTE", [
    ("chevre", "Bêê ! Je suis Cabriole, la chèvre. Regarde mes yeux : mes pupilles sont en forme de rectangle !"),
    ("chevre", "Grâce à elles, et à mes yeux placés sur les côtés de ma tête, je vois presque tout autour de moi, sans tourner la tête !"),
    ("chevreau", "Et moi, je suis Grignote, le chevreau ! J'adore sauter et grimper sur les rochers. Hop, hop !"),
    ("mini", "Quels champions d'escalade !"),
], bg_rochers, {"chevre": who("chevre", x=470, y=1030, sc=0.95), "chevreau": who("chevreau", x=900, y=1035, sc=0.66)},
    extras=lambda F, S, t: drift_clouds(F, t, 2, 160, seed=6, scale=0.5), lab_bg="#5c940d", chips_x=1480, chips_y0=280,
    chip_items=[(0, "Pupilles rectangles", "#5c940d"), (1, "Elle voit presque tout autour", "#1c7ed6"), (2, "Le chevreau", "#2b8a3e")])

# ---- 7. les plumes du canard
q7 = Q(7, "Pourquoi l'eau glisse-t-elle sur les plumes du canard ?", ["Une sorte d'huile", "Un imperméable", "Il ne nage pas"], 0,
       "Question numéro sept ! Pourquoi l'eau glisse-t-elle sur les plumes du canard ? Il les enduit d'une sorte d'huile, il porte un petit imperméable, ou il ne va jamais dans l'eau ?",
       "Il enduit ses plumes d'une sorte d'huile ! Alors l'eau glisse dessus.")
e7 = talk2("BARBOTINE ET PLOUF", [
    ("cane", "Coin coin ! Je suis Barbotine, la cane, la maman canard. Près de ma queue, j'ai une petite glande qui fait une sorte d'huile."),
    ("cane", "Avec mon bec, j'étale cette huile sur mes plumes. Comme ça, l'eau glisse dessus !"),
    ("caneton", "Et moi, je suis Plouf, le caneton ! Je suis toujours ma maman, partout où elle va."),
    ("mini", "En file indienne, comme un petit train !"),
], bg_mare, {"cane": who("cane", x=480, y=1040, sc=0.95), "caneton": who("caneton", x=820, y=1045, sc=0.6)},
    extras=lambda F, S, t: (pond_fx(F, S, t), floater("caneton", 1045, 8, 2.2)(F, S, t)), lab_bg="#1c7ed6",
    chips_x=1480, chips_y0=280,
    chip_items=[(0, "Une glande à huile", "#1c7ed6"), (1, "L'eau glisse !", "#15aabf"), (2, "Le caneton", "#f59f00")])

# ---- 8. les lapereaux
q8 = Q(8, "Comment naissent les bébés lapins ?", ["Sans poils, yeux fermés", "Avec des lunettes", "Déjà très grands"], 0,
       "Question numéro huit ! Comment naissent les bébés lapins, les lapereaux ? Sans poils et les yeux fermés, avec des petites lunettes, ou déjà très grands ?",
       "Sans poils et les yeux fermés ! Ils sont tout petits, gros comme une souris.")
e8 = talk2("POMPON AU POTAGER", [
    ("pompon", "Coucou, c'est Pompon le lapin ! Quand j'étais un lapereau, je n'avais pas de poils, et mes yeux étaient fermés."),
    ("pompon", "Mes yeux se sont ouverts au bout d'environ dix jours. Et mes poils ont poussé, tout doux !"),
    ("mini", "Et c'est vrai que tes dents n'arrêtent jamais de pousser ?"),
    ("pompon", "C'est vrai ! Mes dents poussent toute ma vie. Alors je grignote beaucoup pour les user. Crounch !"),
], bg_potager, {"pompon": who("pompon", x=540, y=1050, sc=0.8)}, lab_bg="#d6336c",
    extras=lambda F, S, t: butterflies(F, t, [(1000, 420)], seed=3), chips_x=1480, chips_y0=180,
    chip_items=[(0, "Le lapereau", "#d6336c"), (1, "Yeux ouverts vers 10 jours", "#1c7ed6"), (3, "Ses dents poussent toujours", "#f08c00")])

# ---- 9. l'âne
q9 = Q(9, "Quand l'âne fait « hi-han », on dit qu'il…", ["Brait", "Miaule", "Aboie"], 0,
       "Question numéro neuf ! Quand l'âne fait hi-han, on dit qu'il… brait, miaule, ou aboie ?",
       "Il brait ! L'âne brait : hi-han, hi-han !")
e9 = talk2("CABOCHE ET PISTACHE", [
    ("ane", "Hi-han ! Je suis Caboche, l'âne. Tu as vu mes oreilles ? Elles sont bien plus longues que celles du cheval !"),
    ("anon", "Et moi, je suis Pistache, son petit. Le bébé de l'âne s'appelle un ânon !"),
    ("mini", "Pistache, tu sais braire, toi aussi ?"),
    ("anon", "Bien sûr ! Écoute : hi-han ! Hi-han !"),
], lambda: bg_ferme(0), {"ane": who("ane", x=470, y=1040, sc=0.88), "anon": who("anon", x=920, y=1045, sc=0.64)},
    extras=farm_fx, lab_bg="#5c5f66", chips_x=1480, chips_y0=300,
    chip_items=[(0, "Très longues oreilles", "#5c5f66"), (1, "Le petit : l'ânon", "#868e96"), (3, "L'âne brait", "#e8590c")])

# ---- 10. ruminer
q10 = Q(10, "Que fait la vache quand elle rumine ?", ["Elle chante", "Elle remâche l'herbe", "Elle dort"], 1,
        "Question numéro dix ! Que fait la vache quand elle rumine ? Elle chante, elle remâche son herbe, ou elle dort ?",
        "Elle remâche son herbe ! Elle la mâche une deuxième fois.")
e10 = talk2("MARGUERITE RUMINE", [
    ("vache", "Je reviens ! Mon estomac a quatre grandes poches. D'abord, j'avale l'herbe presque sans la mâcher."),
    ("vache", "Ensuite, l'herbe remonte dans ma bouche, et je la mâche encore, tranquillement. C'est ça, ruminer !"),
    ("veau", "Moi, je bois encore du lait. Mais bientôt, je mangerai de l'herbe et je ruminerai comme maman !"),
    ("mini", "Quatre poches dans l'estomac, c'est incroyable !"),
], lambda: bg_ferme(1), {"vache": who("vache", x=480, y=1020, sc=0.95), "veau": who("veau", x=930, y=1030, sc=0.62)},
    extras=farm_fx, lab_bg="#495057", chips_x=1480, chips_y0=300,
    chip_items=[(0, "Estomac : 4 poches", "#495057"), (1, "Elle remâche l'herbe", "#2b8a3e")])

# ---- 11. le secret de Piou
q11 = Q(11, "Que fait le poussin juste avant de sortir de son œuf ?", ["Il pépie", "Il chante l'alphabet", "Il fait du vélo"], 0,
        "Dernière question, la numéro onze ! Que fait le poussin juste avant de sortir de son œuf ? Il pépie pour parler à sa maman, il chante l'alphabet, ou il fait du vélo ?",
        "Il pépie ! Voici le bébé qui parle à sa maman avant même d'être né.")


def nid_fx(F, S, t):
    hatch = S.cue(2) - 0.6
    c = S.cast["piou"]
    c["fn"] = PIOU_OEUF if t < hatch else PIOU
    c["sc"] = 0.62 if t < hatch else 0.7
    if hatch - 0.1 < t < hatch + 0.8:
        sparkle_burst(F, c["x"], c["y"] - 150, t, hatch, 12, 220, seed=4)
    F.put(_nid(), c["x"], c["y"] - 20)


@lru_cache(None)
def _nid():
    p = Pen(420, 110, 2)
    p.ell(210, 55, 200, 45, "#e0b743", OL, 4)
    rnd = random.Random(2)
    for _ in range(40):
        x = rnd.uniform(30, 390)
        y = rnd.uniform(30, 85)
        a = rnd.uniform(-0.5, 0.5)
        p.line([(x, y), (x + 40 * math.cos(a), y + 10 * math.sin(a))], rnd.choice(["#c9a03a", "#fae38a"]), 4)
    return p.done()


e11 = talk2("LE SECRET DE PIOU", [
    ("poule", "Cot cot ! Je suis Cocotte, la poule. J'ai couvé mon œuf bien au chaud pendant vingt et un jours."),
    ("piou", "Piou piou ! Maman, c'est moi ! Je suis encore dans mon œuf, mais j'arrive !"),
    ("poule", "Avant d'éclore, le poussin pépie déjà dans sa coquille. Il dit à sa maman qu'il va bientôt sortir !"),
    ("piou", "Crac, crac… Coucou tout le monde ! Je m'appelle Piou, et je suis enfin né !"),
    ("mini", "Bienvenue, Piou ! Le grand quiz est terminé !"),
], bg_poulailler, {"poule": who("poule", x=470, y=1040, sc=0.9), "piou": who("piou", fn=PIOU_OEUF, x=900, y=1030, sc=0.62)},
    extras=nid_fx, lab_bg="#c92a2a", chips_x=1480, chips_y0=620,
    chip_items=[(0, "21 jours dans l'œuf", "#c92a2a"), (2, "Il pépie dans l'œuf", "#f08c00")],
    sfx=lambda S: [("pop", S.cue(2) - 0.6), ("sparkle", S.cue(2) - 0.5)])

# ================================================================ fin
s_out = outro2([
    "Alors, combien de bonnes réponses as-tu trouvées sur onze ? Huit ou plus ? Tu es un vrai fermier ou une vraie fermière ! Et sinon, pas de souci : maintenant, tu connais toutes les familles de la ferme.",
    "Marguerite, Patouille, Frisette, Comète, Cabriole, Barbotine, Caboche, Cocotte, et tous leurs petits te disent au revoir !",
    "Quand tu iras à la ferme avec un adulte, essaie de reconnaître les cris des animaux ! À bientôt sur MiniWonder !",
], lambda: bg_ferme(1), parade=[(lambda b: vache(b, "smile", True), 0.5), (lambda b: cochon(b, "smile", True), 0.5),
                                (lambda b: mouton(b, "smile", True), 0.52), (lambda b: cane(b, "smile", True), 0.55),
                                (lambda b: poussin(b), 0.75)], extras=farm_fx)

SCENES = [s_intro, q1, e1, q2, e2, q3, e3, q4, e4, q5, e5, q6, e6, q7, e7, q8, e8, q9, e9, q10, e10, q11, e11, s_out]

STYLE = 1  # len(published.videos) % 4 = 21 % 4

if __name__ == "__main__":
    import sys
    only = set(map(int, sys.argv[1:])) if len(sys.argv) > 1 else None
    render_video("MiniWonder_22_Les_animaux_de_la_ferme", SCENES, "/home/claude/mw/out/ferme",
                 music_fn=music_for(SCENES, STYLE), sfx_fn=music2.sfx, music_gain=0.5, duck_depth=0.6, only=only)
