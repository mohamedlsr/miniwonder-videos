"""Épisode 24 (exploration) : Les abeilles et le miel.
Mini visite un rucher : le corps de l'abeille (Zézette parle), la grande famille de la ruche (Mellie la reine et
Balthazar le faux-bourdon, nouveaux), les métiers des ouvrières, du nectar au miel, la danse des abeilles,
la pollinisation (Croquine la pomme, nouvelle), les abeilles sauvages (Pelote le bourdon, nouveau),
comment aider les abeilles, récap, quiz."""
import math, random, os, sys
from functools import lru_cache
from PIL import Image, ImageDraw
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep09_plante import abeille, tournesol

OL = "#3a2e2a"


def hexpts(cx, cy, r, rot=0):
    return [(cx + r * math.cos(math.radians(60 * i + rot)), cy + r * math.sin(math.radians(60 * i + rot)))
            for i in range(6)]


# ================================================================ décors
def _ruche_box(p, x, y, s=1.0):
    """Ruche en bois (pieds en bas à y)."""
    for dx in (-70, 70):
        p.rect(x + dx * s - 10 * s, y - 60 * s, x + dx * s + 10 * s, y, 3, "#6b4226", OL, 3)
    cols = ("#f4c06b", "#e8a94a", "#f4c06b")
    for k in range(3):
        y1 = y - 60 * s - k * 95 * s
        p.rect(x - 120 * s, y1 - 95 * s, x + 120 * s, y1, 6, cols[k], OL, 4)
        p.rect(x - 30 * s, y1 - 60 * s, x + 30 * s, y1 - 45 * s, 4, "#c98a3a")
    yt = y - 60 * s - 3 * 95 * s
    p.poly([(x - 140 * s, yt), (x, yt - 70 * s), (x + 140 * s, yt)], "#d9480f", OL, 4)
    p.rect(x - 140 * s, yt - 6 * s, x + 140 * s, yt + 8 * s, 4, "#b8380b", OL, 3)
    p.rect(x - 50 * s, y - 75 * s, x + 50 * s, y - 62 * s, 4, "#3a2e2a")   # entrée
    p.rect(x - 70 * s, y - 64 * s, x + 70 * s, y - 56 * s, 3, "#8d5a32", OL, 2)   # planche d'envol


def _lavande(p, x, y, h=120):
    p.line([(x, y), (x, y - h)], "#5c940d", 4)
    for k in range(6):
        p.ell(x, y - h + k * 12, 7, 9, "#9775fa" if k % 2 else "#845ef7")


def _pommier(p, x, y, s=1.0, fruits=False, fleurs=True):
    p.rect(x - 22 * s, y - 230 * s, x + 22 * s, y, 8, "#8d5a32", OL, 4)
    for cx, cy, r in ((-90, -280, 110), (60, -310, 125), (-10, -400, 115), (120, -230, 85), (-140, -210, 80)):
        p.circ(x + cx * s, y + cy * s, r * s + 5, OL)
    for cx, cy, r in ((-90, -280, 110), (60, -310, 125), (-10, -400, 115), (120, -230, 85), (-140, -210, 80)):
        p.circ(x + cx * s, y + cy * s, r * s, "#51cf66")
    rnd = random.Random(int(x))
    for _ in range(22):
        a, r = rnd.uniform(0, 2 * math.pi), rnd.uniform(0, 150)
        px, py = x + (r * math.cos(a) - 10) * s, y + (-300 + r * 0.8 * math.sin(a)) * s
        if fruits:
            p.circ(px, py, 16 * s, "#fa5252", OL, 2)
        elif fleurs:
            for k in range(5):
                b = 2 * math.pi * k / 5
                p.circ(px + 9 * s * math.cos(b), py + 9 * s * math.sin(b), 7 * s, "#fff0f6")
            p.circ(px, py, 5 * s, "#fcc419")


@lru_cache(None)
def bg_rucher(v=0):
    """Le rucher dans une prairie fleurie. v=0 matin, v=1 fin d'après-midi dorée."""
    top, bot = (("#74c0fc", "#fff9db"), ("#ffc078", "#fff4e6"))[v]
    img = to_img(vgrad(top, bot))
    p = Pen(W, H, 2)
    hills(p, 640, 45, ("#b2f2bb", "#d8e8a8")[v], 21, 0.7)
    hills(p, 740, 35, ("#8ce99a", "#c0d77a")[v], 22, 1.1)
    p.rect(0, 880, W, H, 0, ("#69db7c", "#94c25a")[v])
    hills(p, 885, 14, ("#69db7c", "#94c25a")[v], 23, 1.8)
    _pommier(p, 1820, 880, 0.9)
    _ruche_box(p, 150, 900, 0.75)
    _ruche_box(p, 360, 905, 0.6)
    rnd = random.Random(7 + v)
    for _ in range(40):
        _lavande(p, rnd.uniform(500, 1700), rnd.uniform(890, 930), rnd.uniform(70, 110))
    for _ in range(60):
        x, y = rnd.uniform(0, W), rnd.uniform(930, H)
        p.line([(x, y), (x + rnd.uniform(-6, 6), y - rnd.uniform(16, 30))], "#40c057", 4)
    img.alpha_composite(p.done())
    cols = ["#ff6fa5", "#ffd43b", "#ffffff", "#ff922b", "#74c0fc"]
    for i in range(8):
        x = 120 + i * 250 + rnd.uniform(-40, 40)
        fl = art.flower(int(rnd.uniform(80, 110)), cols[i % 5])
        img.alpha_composite(fl, (int(x - fl.width / 2), int(rnd.uniform(1000, 1060) - fl.height)))
    return img.convert("RGB")


@lru_cache(None)
def bg_rayons():
    """À l'intérieur de la ruche : un grand rayon de cire aux alvéoles à six côtés."""
    img = to_img(vgrad("#ffd8a8", "#ffe8cc"))
    p = Pen(W, H, 2)
    r = 64
    dx, dy = r * 1.5, r * math.sqrt(3)
    rnd = random.Random(3)
    for i in range(-1, int(W / dx) + 2):
        for j in range(-1, int(H / dy) + 2):
            cx = i * dx
            cy = j * dy + (dy / 2 if i % 2 else 0)
            k = rnd.random()
            fill = "#ffe8a3" if k < 0.45 else ("#f59f00" if k < 0.8 else "#fff3bf")
            p.poly(hexpts(cx, cy, r - 3), fill, "#d08c1a", 6)
            if fill == "#f59f00":
                p.ell(cx - 16, cy - 16, 14, 8, (255, 255, 255, 120))
            elif fill == "#fff3bf":
                p.poly(hexpts(cx, cy, r - 16), "#fcc419")
    img.alpha_composite(p.done())
    # léger voile doré pour garder les personnages lisibles
    veil = Image.new("RGBA", (W, H), (255, 236, 200, 90))
    img.alpha_composite(veil)
    return img.convert("RGB")


@lru_cache(None)
def bg_verger():
    """Un verger : pommiers en fleurs à gauche, pommiers avec des pommes à droite."""
    img = to_img(vgrad("#99e9f2", "#f8f9fa"))
    p = Pen(W, H, 2)
    hills(p, 700, 40, "#c0eb75", 31, 0.8)
    p.rect(0, 860, W, H, 0, "#82c91e")
    hills(p, 865, 12, "#82c91e", 32, 1.6)
    _pommier(p, 260, 870, 1.0, fleurs=True)
    _pommier(p, 1680, 870, 1.0, fruits=True)
    rnd = random.Random(9)
    for _ in range(70):
        x, y = rnd.uniform(0, W), rnd.uniform(890, H)
        p.line([(x, y), (x + rnd.uniform(-6, 6), y - rnd.uniform(16, 30))], "#5c940d", 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_potager():
    """Un potager avec des plants de tomates (le terrain de Pelote)."""
    img = to_img(vgrad("#a5d8ff", "#fff9db"))
    p = Pen(W, H, 2)
    hills(p, 720, 35, "#b2f2bb", 41, 0.9)
    p.rect(0, 850, W, H, 0, "#a9714b")
    for y in range(880, H, 60):
        p.line([(0, y), (W, y)], (120, 80, 50, 120), 4)
    for x in (1300, 1560, 1820):
        p.rect(x - 6, 420, x + 6, 900, 3, "#c08552", OL, 2)   # tuteur
        p.stroke(bezier((x, 900), (x - 30, 760), (x + 30, 600), (x, 440), 30), "#2f9e44", 14, 10)
        for k, yy in enumerate(range(480, 860, 90)):
            s = -1 if k % 2 else 1
            p.poly(rot_ell(x + s * 55, yy, 50, 20, -s * 20, 24), "#40c057", OL, 3)
        for yy in (560, 700):
            p.circ(x + 34, yy + 30, 30, "#fa5252", OL, 3)
            p.circ(x + 26, yy + 18, 8, (255, 255, 255, 120))
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_jardin():
    """Un jardin accueillant pour les abeilles : coin d'herbes hautes, fleurs, nichoir à abeilles."""
    img = to_img(vgrad("#74c0fc", "#e7f5ff"))
    p = Pen(W, H, 2)
    hills(p, 660, 40, "#b2f2bb", 51, 0.8)
    p.rect(0, 860, W, H, 0, "#8ce99a")
    # palissade
    for x in range(0, W, 70):
        p.poly([(x + 6, 880), (x + 6, 640), (x + 33, 610), (x + 60, 640), (x + 60, 880)], "#fff4e6", OL, 3)
    p.rect(0, 690, W, 710, 0, "#e9d8c4")
    p.rect(0, 800, W, 820, 0, "#e9d8c4")
    # coin d'herbes hautes
    rnd = random.Random(52)
    for _ in range(90):
        x = rnd.uniform(1500, W)
        p.stroke([(x, 900), (x + rnd.uniform(-30, 30), 900 - rnd.uniform(120, 240))], "#2f9e44", 6, 2)
    p.rect(0, 880, W, H, 0, "#69db7c")
    hills(p, 885, 12, "#69db7c", 53, 1.8)
    img.alpha_composite(p.done())
    cols = ["#ff6fa5", "#b197fc", "#ffd43b", "#74c0fc"]
    for i in range(6):
        fl = art.flower(100, cols[i % 4])
        img.alpha_composite(fl, (int(1480 + i * 75 - fl.width / 2), int(960 + (i % 2) * 30 - fl.height)))
    return img.convert("RGB")


# ================================================================ personnages
@lru_cache(None)
def reine(blink=False, mouth_state="smile"):
    """Mellie la reine des abeilles : long abdomen, petite couronne dorée."""
    p = Pen(560, 700)
    cx = 280
    for s in (-1, 1):   # ailes plus courtes que l'abdomen
        p.poly(rot_ell(cx + s * 150, 300, 95, 52, s * 30, 40), (225, 245, 255, 200), "#74c0fc", 4)
        p.poly(rot_ell(cx + s * 125, 370, 60, 34, -s * 15, 40), (225, 245, 255, 200), "#74c0fc", 4)
    # long abdomen
    p.ell(cx, 500, 105, 175, "#f59f00", OL, 5)
    for y, rx in ((430, 100), (500, 104), (570, 92), (635, 58)):
        p.ell(cx, y, rx, 15, "#5c3d2e")
    p.ell(cx - 40, 420, 20, 40, (255, 255, 255, 80))
    # thorax et petites pattes
    p.ell(cx, 330, 95, 70, "#e67700", OL, 5)
    for s in (-1, 1):
        p.stroke([(cx + s * 80, 350), (cx + s * 135, 400), (cx + s * 140, 450)], OL, 10, 8)
    for s in (-1, 1):
        p.stroke(bezier((cx + s * 40, 130), (cx + s * 50, 70), (cx + s * 95, 50), (cx + s * 112, 60), 20), OL, 7, 6)
        p.circ(cx + s * 114, 60, 13, OL)
    p.circ(cx, 205, 108, "#ffd43b", OL, 5)
    # couronne
    p.poly([(cx - 62, 120), (cx - 72, 50), (cx - 36, 90), (cx, 34), (cx + 36, 90), (cx + 72, 50), (cx + 62, 120)],
           "#fcc419", OL, 5)
    for x, y in ((cx - 72, 50), (cx, 34), (cx + 72, 50)):
        p.circ(x, y, 10, "#ff6b81", OL, 3)
    p.circ(cx, 100, 10, "#4dabf7", OL, 3)
    # cils
    for s in (-1, 1):
        for k in range(3):
            a = math.radians(-120 + k * 30) if s < 0 else math.radians(-60 - k * 30)
            x0, y0 = cx + s * 44, 176
            p.line([(x0 + 24 * math.cos(a), y0 + 28 * math.sin(a)), (x0 + 36 * math.cos(a), y0 + 42 * math.sin(a))],
                   OL, 4)
    eye(p, cx - 44, 200, 25, closed=blink)
    eye(p, cx + 44, 200, 25, closed=blink)
    cheek(p, cx - 78, 245, 17)
    cheek(p, cx + 78, 245, 17)
    art.mouth(p, cx, 250, 19, mouth_state, "#7a2e0e")
    return p.done()


@lru_cache(None)
def faux_bourdon(blink=False, mouth_state="smile"):
    """Balthazar le faux-bourdon : trapu, énormes yeux qui se touchent sur le dessus de la tête, pas de dard."""
    p = Pen(620, 560)
    cx = 310
    for s in (-1, 1):   # grandes ailes
        p.poly(rot_ell(cx + s * 190, 270, 130, 66, s * 22, 40), (225, 245, 255, 200), "#74c0fc", 4)
        p.poly(rot_ell(cx + s * 160, 350, 80, 42, -s * 18, 40), (225, 245, 255, 200), "#74c0fc", 4)
    # corps carré et arrondi
    p.rect(cx - 140, 300, cx + 140, 520, 90, "#e0a030", OL, 5)
    for y in (350, 410, 470):
        p.rect(cx - 136, y, cx + 136, y + 24, 10, "#5c3d2e")
    for s in (-1, 1):
        p.stroke([(cx + s * 120, 420), (cx + s * 170, 460), (cx + s * 172, 510)], OL, 11, 9)
    # tête ronde
    p.circ(cx, 200, 120, "#f2b84b", OL, 5)
    for s in (-1, 1):   # antennes courtes
        p.stroke([(cx + s * 30, 90), (cx + s * 60, 40)], OL, 7, 6)
        p.circ(cx + s * 62, 36, 12, OL)
    # les deux énormes yeux qui se touchent en haut
    for s in (-1, 1):
        p.poly(rot_ell(cx + s * 58, 170, 62, 80, s * 12, 40), "#2b2b40", OL, 4)
        if not blink:
            p.circ(cx + s * 58 - 18, 140, 18, "#ffffff")
            p.circ(cx + s * 58 + 16, 196, 8, "#ffffff")
        else:
            p.poly(rot_ell(cx + s * 58, 170, 62, 80, s * 12, 40), "#e0a030", OL, 4)
            p.arc(cx + s * 58, 175, 40, 26, 20, 160, "#2b2b2b", 8)
    cheek(p, cx - 92, 258, 17)
    cheek(p, cx + 92, 258, 17)
    art.mouth(p, cx, 262, 22, mouth_state, "#7a2e0e")
    return p.done()


def _fuzzy(p, cx, cy, rx, ry, col, n, seed):
    rnd = random.Random(seed)
    for i in range(n):
        a = 2 * math.pi * i / n
        p.circ(cx + rx * math.cos(a), cy + ry * math.sin(a), 14 + rnd.uniform(-3, 4), col, OL, 3)
    for i in range(n):
        a = 2 * math.pi * i / n
        p.circ(cx + (rx - 6) * math.cos(a), cy + (ry - 6) * math.sin(a), 14, col)


@lru_cache(None)
def bourdon(blink=False, mouth_state="smile"):
    """Pelote le bourdon : tout rond, tout poilu, rayé jaune et noir, le bout blanc."""
    p = Pen(560, 520)
    cx = 280
    for s in (-1, 1):   # petites ailes
        p.poly(rot_ell(cx + s * 150, 200, 80, 44, s * 30, 40), (225, 245, 255, 200), "#74c0fc", 4)
    # corps poilu
    _fuzzy(p, cx, 360, 150, 128, "#ffd43b", 44, 1)
    p.ell(cx, 360, 146, 124, "#ffd43b")
    p.ell(cx, 330, 142, 30, "#2b2b2b")
    p.ell(cx, 400, 132, 30, "#2b2b2b")
    p.ell(cx, 462, 92, 26, "#ffffff")
    for s in (-1, 1):
        p.stroke([(cx + s * 130, 400), (cx + s * 172, 440), (cx + s * 175, 485)], OL, 11, 9)
        p.circ(cx + s * 175, 488, 20, "#ff922b", OL, 3)   # pelotes de pollen
    # tête poilue noire et jaune
    _fuzzy(p, cx, 180, 112, 104, "#2b2b2b", 36, 2)
    p.circ(cx, 182, 104, "#3b3b3b")
    p.ell(cx, 210, 82, 66, "#ffd43b")
    for s in (-1, 1):
        p.stroke(bezier((cx + s * 40, 90), (cx + s * 55, 40), (cx + s * 90, 24), (cx + s * 104, 32), 20), OL, 7, 6)
        p.circ(cx + s * 106, 32, 12, OL)
    for s in (-1, 1):   # yeux sur fond clair
        p.circ(cx + s * 44, 170, 34, "#ffffff", OL, 3)
        eye(p, cx + s * 44, 172, 22, closed=blink)
    cheek(p, cx - 66, 222, 15)
    cheek(p, cx + 66, 222, 15)
    art.mouth(p, cx, 230, 20, mouth_state, "#7a2e0e")
    return p.done()


@lru_cache(None)
def pomme(blink=False, mouth_state="smile"):
    """Croquine la pomme : bien rouge et ronde, une feuille sur la tête."""
    p = Pen(440, 460)
    cx = 220
    p.stroke(bezier((cx, 120), (cx - 5, 80), (cx + 10, 50), (cx + 20, 20), 12), "#8d5a32", 14, 10, OL, 3)
    p.poly(rot_ell(cx + 70, 60, 58, 24, -25, 30), "#51cf66", OL, 4)
    p.line([(cx + 25, 78), (cx + 115, 42)], "#2f9e44", 3)
    for s in (-1, 1):   # deux lobes
        p.circ(cx + s * 70, 270, 150, "#fa5252", OL, 6)
    for s in (-1, 1):
        p.circ(cx + s * 70, 270, 144, "#fa5252")
    p.ell(cx, 140, 60, 26, "#c92a2a")
    p.ell(cx - 120, 200, 30, 50, (255, 255, 255, 110))
    for s in (-1, 1):   # petits bras-feuilles
        pass
    eye(p, cx - 50, 250, 25, closed=blink)
    eye(p, cx + 50, 250, 25, closed=blink)
    cheek(p, cx - 92, 300, 19)
    cheek(p, cx + 92, 300, 19)
    art.mouth(p, cx, 305, 22, mouth_state, "#5c0a0a")
    return p.done()


@lru_cache(None)
def blank(b=False, m="smile"):
    return Image.new("RGBA", (10, 10), (0, 0, 0, 0))


# ================================================================ accessoires
@lru_cache(None)
def fleur_nectar(col="#ff6fa5", size=1.0):
    p = Pen(320, 420, 2)
    p.stroke([(160, 420), (160, 170)], "#2f9e44", 16, 12)
    p.poly(rot_ell(110, 330, 50, 20, -30, 24), "#40c057", OL, 3)
    for i in range(6):
        a = 2 * math.pi * i / 6
        p.poly(rot_ell(160 + 72 * math.cos(a), 160 + 72 * math.sin(a), 62, 36, math.degrees(a), 30), col, OL, 4)
    p.circ(160, 160, 50, "#ffd43b", OL, 4)
    rnd = random.Random(1)
    for _ in range(18):
        a, r = rnd.uniform(0, 2 * math.pi), rnd.uniform(0, 38)
        p.circ(160 + r * math.cos(a), 160 + r * math.sin(a), 5, "#f08c00")
    im = p.done()
    return im.resize((int(320 * size), int(420 * size)), Image.LANCZOS)


@lru_cache(None)
def gouttelette(col="#ffe066", size=40):
    p = Pen(60, 80, 2)
    p.poly([(30, 4)] + [(30 + 22 * math.cos(math.radians(a)), 52 + 22 * math.sin(math.radians(a)))
                        for a in range(-30, 211, 10)], col, "#e67700", 3)
    p.ell(22, 46, 6, 9, (255, 255, 255, 150))
    return p.done().resize((size, int(size * 80 / 60)), Image.LANCZOS)


@lru_cache(None)
def pot_miel(level=1.0):
    p = Pen(300, 360, 2)
    p.rect(40, 70, 260, 350, 40, (255, 255, 255, 120), "#adb5bd", 6)
    top = 340 - 250 * level
    if level > 0:
        p.rect(50, top, 250, 340, 30, "#f59f00")
        p.ell(110, top + 40, 20, 50, (255, 255, 255, 90))
    p.rect(30, 30, 270, 80, 14, "#ff6b81", OL, 5)
    p.rect(80, 170, 220, 240, 12, "#fff9db", OL, 4)
    p.text((150, 205), "MIEL", "Fredoka-Bold.ttf", 44, "#e67700")
    return p.done()


@lru_cache(None)
def alveole(state="vide", size=140):
    """Une alvéole vue de face : vide, pleine de miel, fermée par un couvercle de cire."""
    p = Pen(200, 200, 2)
    p.poly(hexpts(100, 100, 92), "#ffe8a3", "#d08c1a", 10)
    if state == "miel":
        p.poly(hexpts(100, 100, 74), "#f59f00")
        p.ell(76, 76, 18, 10, (255, 255, 255, 130))
    elif state == "ferme":
        p.poly(hexpts(100, 100, 74), "#fff3bf", "#fcc419", 6)
    return p.done().resize((size, size), Image.LANCZOS)


@lru_cache(None)
def metier_icon(kind):
    """Icônes rondes des métiers des ouvrières."""
    p = Pen(220, 220, 2)
    p.circ(110, 110, 100, "#ffffff", "#f59f00", 8)
    if kind == "balai":
        p.stroke([(150, 40), (95, 130)], "#8d5a32", 12, 10)
        p.poly([(80, 115), (115, 140), (95, 185), (45, 165)], "#fcc419", OL, 4)
        for k in range(4):
            p.line([(60 + k * 10, 150 + k * 4), (52 + k * 10, 172 + k * 4)], "#e67700", 3)
    elif kind == "nourrice":
        p.poly(hexpts(110, 110, 70), "#ffe8a3", "#d08c1a", 6)
        p.ell(110, 118, 36, 28, "#ffffff", OL, 3)   # petite larve toute blanche
        p.arc(110, 118, 20, 12, 200, 340, "#dee2e6", 3)
        p.circ(96, 112, 4, OL)
        p.circ(124, 112, 4, OL)
        p.arc(110, 122, 8, 6, 20, 160, OL, 3)
    elif kind == "cire":
        for (x, y) in ((80, 85), (140, 85), (110, 137)):
            p.poly(hexpts(x, y, 34), "#ffe8a3", "#d08c1a", 5)
    elif kind == "garde":
        p.poly([(110, 40), (170, 62), (165, 125), (110, 180), (55, 125), (50, 62)], "#4dabf7", OL, 5)
        p.line([(110, 70), (110, 150)], "#ffffff", 8)
        p.line([(80, 100), (140, 100)], "#ffffff", 8)
    elif kind == "fleur":
        for i in range(6):
            a = 2 * math.pi * i / 6
            p.circ(110 + 40 * math.cos(a), 110 + 40 * math.sin(a), 30, "#ff6fa5", OL, 3)
        p.circ(110, 110, 28, "#ffd43b", OL, 4)
    return p.done()


@lru_cache(None)
def tomate_fleur():
    p = Pen(200, 200, 2)
    for i in range(5):
        a = 2 * math.pi * i / 5 - math.pi / 2
        p.poly(rot_ell(100 + 48 * math.cos(a), 100 + 48 * math.sin(a), 46, 18, math.degrees(a), 24), "#ffe066",
               OL, 3)
    p.poly([(100, 60), (124, 120), (76, 120)], "#fab005", OL, 3)
    return p.done()


@lru_cache(None)
def hotel_abeilles():
    """Nichoir à abeilles sauvages : petite maison en bois remplie de tiges creuses."""
    p = Pen(360, 460, 2)
    p.rect(150, 300, 210, 460, 4, "#8d5a32", OL, 3)
    p.rect(30, 90, 330, 320, 10, "#c08552", OL, 6)
    p.poly([(10, 100), (180, 10), (350, 100)], "#d9480f", OL, 5)
    for j in range(4):
        for i in range(7):
            x, y = 70 + i * 37, 130 + j * 50
            p.circ(x, y, 17, "#e9c79a", OL, 3)
            p.circ(x, y, 8, "#5c3d2e")
    return p.done()


@lru_cache(None)
def soleil_mini(size=150):
    return art.sun(size, True)


@lru_cache(None)
def uv_flower(uv=False):
    """Une fleur jaune ; vue « avec les yeux d'abeille », son cœur montre une cible sombre."""
    p = Pen(300, 300, 2)
    for i in range(8):
        a = 2 * math.pi * i / 8
        p.poly(rot_ell(150 + 80 * math.cos(a), 150 + 80 * math.sin(a), 66, 32, math.degrees(a), 30),
               "#ffe066" if not uv else "#e5dbff", OL, 4)
        if uv:
            p.poly(rot_ell(150 + 50 * math.cos(a), 150 + 50 * math.sin(a), 34, 20, math.degrees(a), 24),
                   "#7048e8")
    p.circ(150, 150, 40, "#fab005" if not uv else "#5f3dc4", OL, 4)
    return p.done()


# ================================================================ distribution
F_ = lambda fn: (lambda b=False, m="smile": fn(b, m))
ZEZETTE, MELLIE, BALTHAZAR, PELOTE, CROQUINE, TOURNI = map(F_, (abeille, reine, faux_bourdon, bourdon, pomme,
                                                                tournesol))

CAST = {
    "zezette": dict(fn=ZEZETTE, voice="tres_aigu", name="Zézette l'abeille", tag="#f08c00"),
    "mellie": dict(fn=MELLIE, voice="doux", name="Mellie la reine", tag="#ae3ec9"),
    "balthazar": dict(fn=BALTHAZAR, voice=(1.08, 0.94), name="Balthazar le faux-bourdon", tag="#5c3d2e"),
    "pelote": dict(fn=PELOTE, voice=(1.1, 0.9), name="Pelote le bourdon", tag="#2b2b2b"),
    "croquine": dict(fn=CROQUINE, voice=(0.98, 1.22), name="Croquine la pomme", tag="#e03131"),
    "tourni": dict(fn=TOURNI, voice="moyen", name="Tourni le tournesol", tag="#e67700"),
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


def swarm(F, t, cx, cy, n=5, R=220, seed=0, size=70):
    """Petites abeilles qui butinent autour d'un point."""
    rnd = random.Random(seed)
    for i in range(n):
        a = t * rnd.uniform(0.6, 1.1) + i * 2.1
        x = cx + R * math.sin(a) + 40 * math.sin(a * 2.7)
        y = cy + R * 0.45 * math.sin(a * 1.6 + i)
        flip = math.cos(a) < 0
        F.put(art.bee(size, int(t * 20 + i) % 2), x, y, flip=flip)


# ================================================================ scènes
def intro_fx(F, S, t):
    drift_clouds(F, t, 2, 150, seed=1, scale=0.55)
    swarm(F, t, 1550, 820, 4, 260, seed=1, size=80)
    F.put(pot_miel(1.0), 1740, 1010, sc=0.55, anchor="b")


s_intro = intro2("Les abeilles !", [
    "Sais-tu que les abeilles dansent pour se parler ? Reste bien jusqu'au bout : tu vas apprendre à danser comme elles !",
    "Bzzz… Coucou, c'est Mini ! Aujourd'hui, je t'emmène dans un rucher, au pays des abeilles et du miel !",
    "Une reine, des milliers d'ouvrières, une danse secrète et un trésor tout doré : c'est parti !",
], lambda: bg_rucher(0), title_cue=1, extras=intro_fx, title_ol="#e67700")


# ---- 1. le corps de l'abeille
def corps_actor(world, S, t, shift):
    dx = -170 * shift
    sx, sy, rot, hop = dance_params(S, t, 0.3)
    bx, by = 600 + dx, 580
    world.put(abeille(blinking(t, 2), "smile"), bx, by - hop, sc=1.0, rot=rot * 0.5)
    if shift > 0.05:
        return
    if t > S.cue(1) - 0.2:
        pop(world, label("2 grands yeux", 40, "#1c7ed6"), bx - 330, by - 60, t, S.cue(1))
        pop(world, label("+ 3 petits yeux", 40, "#7048e8"), bx - 260, by - 300, t, S.cue(1) + 1.6)
    if t > S.cue(2) - 0.2:
        pop(world, label("6 pattes", 40, "#e8590c"), bx - 280, by + 250, t, S.cue(2))
        pop(world, label("4 ailes", 40, "#4dabf7"), bx + 320, by + 20, t, S.cue(2) + 1.2)
    if t > S.cue(3) - 0.2:
        pop(world, label("Antennes", 40, "#2b8a3e"), bx + 260, by - 280, t, S.cue(3))


e_corps = topic2("LE CORPS DE L'ABEILLE", [
    "Regardons une abeille de tout près. Elle n'est pas méchante : elle est très occupée !",
    "Elle a deux grands yeux sur les côtés de la tête… et trois petits yeux tout en haut. Cinq yeux en tout !",
    "Comme tous les insectes, elle a six pattes. Et sur son dos, il y a quatre ailes transparentes.",
    "Ses deux antennes lui servent à toucher et à sentir le parfum des fleurs.",
    "Quand ses ailes battent très, très vite, elles font ce petit bruit : bzzz !",
], lambda: bg_rucher(0), corps_actor, lab_bg="#f08c00", chips_x=1480, chips_y0=330,
    extras=lambda F, S, t: drift_clouds(F, t, 2, 120, seed=3, scale=0.5),
    chip_items=[(1, "5 yeux", "#1c7ed6"), (2, "6 pattes, 4 ailes", "#e8590c"), (3, "Elle sent avec ses antennes", "#2b8a3e")],
    fact=(4, "Le « bzzz » de l'abeille, c'est le bruit de ses ailes qui battent des centaines de fois par seconde !"),
    fact_cx=1300)


# ---- 2. Zézette se présente
def zez_fx(F, S, t):
    drift_clouds(F, t, 2, 110, seed=8, scale=0.45)
    c = S.cue(3) - 0.2
    if t > c:
        uv = t > S.cue(4) - 0.3
        pop(F, uv_flower(uv), 1080, 520, t, c, 0.9)
        if uv:
            pop(F, label("Avec les yeux d'abeille", 36, "#7048e8"), 1080, 720, t, S.cue(4) - 0.2)
        else:
            pop(F, label("Avec tes yeux", 36, "#f08c00"), 1080, 720, t, c + 0.3)


d_zezette = talk2("ZÉZETTE L'ABEILLE", [
    ("mini", "Oh, je connais cette petite abeille ! Bonjour, Zézette !"),
    ("zezette", "Bzzz ! Bonjour les enfants ! Je suis Zézette, l'abeille. Je suis une ouvrière, et j'habite dans la grande ruche, là-bas !"),
    ("zezette", "Regardez mes pattes de derrière : j'y range le pollen des fleurs, dans des petites corbeilles. Ce sont mes sacs à provisions !"),
    ("zezette", "Et j'ai un super pouvoir : je vois une couleur que tu ne vois pas, l'ultraviolet ! Mais le rouge, je le vois très mal."),
    ("zezette", "Grâce à l'ultraviolet, beaucoup de fleurs ont des dessins secrets pour moi, comme des flèches qui disent : le nectar, c'est ici !"),
    ("mini", "Des panneaux secrets sur les fleurs ! C'est génial !"),
], lambda: bg_rucher(0), {"zezette": who("zezette", x=520, y=980, sc=0.85)}, extras=zez_fx,
    lab_bg="#f08c00", chips_x=1500, chips_y0=330,
    chip_items=[(2, "Corbeilles à pollen", "#f08c00"), (3, "Elle voit l'ultraviolet", "#7048e8")])


# ---- 3. une grande famille
def famille_actor(world, S, t, shift):
    dx = -220 * shift
    # coupe du rayon : alvéoles
    for j in range(3):
        for i in range(5):
            x = 260 + i * 110 + dx
            y = 330 + j * 128 + (64 if i % 2 else 0)
            st = "miel" if (i + j) % 3 == 0 else ("ferme" if (i + j) % 3 == 1 else "vide")
            pop(world, alveole(st, 130), x, y, t, 0.6 + (i + j) * 0.08, 1.0)
    if t > S.cue(1) - 0.2:
        pop(world, label("Jusqu'à 50 000 !", 44, "#e8590c"), 480 + dx, 790, t, S.cue(1) + 0.4)
    if t > S.cue(4) - 0.2:
        pop(world, label("6 côtés", 44, "#d08c1a"), 480 + dx, 900, t, S.cue(4) + 0.3)
    swarm(world, t, 500 + dx, 560, 3, 300, seed=4, size=60)


e_famille = topic2("UNE TRÈS GRANDE FAMILLE", [
    "Les abeilles à miel ne vivent jamais seules. Elles vivent toutes ensemble, dans une ruche. On appelle ça une colonie.",
    "En été, une seule ruche peut abriter environ cinquante mille abeilles ! C'est plus que les habitants d'une petite ville !",
    "Dans la colonie, il y a une seule reine, des milliers d'ouvrières, qui sont toutes des filles…",
    "… et des garçons, beaucoup moins nombreux, qu'on appelle les faux-bourdons.",
    "Les ouvrières fabriquent elles-mêmes de la cire avec leur corps. Avec, elles construisent des alvéoles à six côtés, toutes serrées.",
], bg_rayons, famille_actor, lab_bg="#e67700", chips_x=1480, chips_y0=330,
    chip_items=[(1, "Environ 50 000", "#e8590c"), (2, "1 reine", "#ae3ec9"), (2, "Des ouvrières", "#f08c00"),
                (3, "Des faux-bourdons", "#5c3d2e")],
    fact=(4, "La forme à six côtés, l'hexagone, permet de ranger un maximum de miel en utilisant très peu de cire !"),
    fact_cx=1300)


# ---- 4. Mellie et Balthazar
def reine_fx(F, S, t):
    if t > S.cue(2) - 0.2 and t < S.cue(5) - 0.4:
        pop(F, label("+ de 1 000 œufs par jour", 44, "#ae3ec9"), 560, 300, t, S.cue(2) + 0.6)


d_reine = talk2("MELLIE, LA REINE", [
    ("mini", "Chut… Voici quelqu'un de très important. Bonjour, Majesté !"),
    ("mellie", "Bonjour, les petits ! Je suis Mellie, la reine de la ruche. Tu vois ? Mon corps est plus long que celui des ouvrières."),
    ("mellie", "Mon travail à moi, c'est de pondre des œufs dans les alvéoles. Plus de mille œufs par jour, au printemps !"),
    ("mini", "Plus de mille ! Et combien de temps vit une reine ?"),
    ("mellie", "Je peux vivre plusieurs années, jusqu'à cinq ans ! Mes filles, les ouvrières, prennent soin de moi."),
    ("balthazar", "Et moi alors ? Bonjour ! Je suis Balthazar, le faux-bourdon ! Regardez mes yeux, ils sont énormes !"),
    ("balthazar", "Moi, je suis un garçon abeille. Je ne fabrique pas de miel… et je n'ai pas de dard : je ne pique jamais !"),
    ("mellie", "Balthazar ne travaille pas beaucoup, mais il est très gentil !"),
], bg_rayons, {
    "mellie": who("mellie", x=560, y=1040, sc=0.85),
    "balthazar": who("balthazar", x=1080, y=1040, sc=0.72, flip=True, enter=("c5", 2300, 1.5)),
}, extras=reine_fx, lab_bg="#ae3ec9", chips_x=1520, chips_y0=330,
    chip_items=[(2, "Elle pond les œufs", "#ae3ec9"), (4, "Jusqu'à 5 ans", "#7048e8"), (6, "Il ne pique pas", "#5c3d2e")])


# ---- 5. les métiers des ouvrières
MET = [("balai", "Nettoyeuse"), ("nourrice", "Nourrice"), ("cire", "Bâtisseuse"), ("garde", "Gardienne"),
       ("fleur", "Butineuse")]


def metiers_actor(world, S, t, shift):
    pos = [(230, 400), (560, 400), (890, 400), (395, 760), (725, 760)]
    for i, ((kind, name), (x, y)) in enumerate(zip(MET, pos)):
        c = S.cue(i + 1) - 0.2
        if t > c:
            sx, sy, rot, hop = dance_params(S, t, 0.25, i * 0.2)
            pop(world, metier_icon(kind), x, y - hop, t, c, 1.0)
            pop(world, label(name, 40, WIPE_COLS[i]), x, y + 140, t, c + 0.3)
    if t > S.cue(5) - 0.2:
        pop(world, label("vers 3 semaines", 34, "#2b8a3e"), 725, 960, t, S.cue(5) + 1.0)


e_metiers = topic2("LES MÉTIERS DES OUVRIÈRES", [
    "Une ouvrière change de métier en grandissant, un peu comme si elle passait d'une classe à l'autre !",
    "Les premiers jours, elle est nettoyeuse : elle fait le ménage dans les alvéoles.",
    "Ensuite, elle devient nourrice : elle donne à manger aux bébés abeilles, les larves.",
    "Puis elle devient bâtisseuse : elle fabrique la cire et construit les alvéoles.",
    "Plus tard, elle devient gardienne, à l'entrée de la ruche, pour surveiller qui entre.",
    "Et vers l'âge de trois semaines, enfin, elle s'envole butiner les fleurs. Comme Zézette !",
], bg_rayons, metiers_actor, lab_bg="#2b8a3e", chips_x=1500, chips_y0=330)


# ---- 6. du nectar au miel
STEPS = [("Le nectar", "#ff6fa5"), ("Dans le jabot", "#f08c00"), ("Dans l'alvéole", "#e67700"),
         ("On ventile !", "#4dabf7"), ("Couvercle de cire", "#d08c1a")]


def miel_actor(world, S, t, shift):
    dx = -230 * shift
    # 1. fleur + abeille qui aspire
    world.put(fleur_nectar("#ff6fa5", 0.8), 260 + dx, 900, anchor="b")
    if t < S.cue(3):
        bx = 300 + dx + 10 * math.sin(t * 6)
        world.put(art.bee(130, int(t * 20) % 2), bx + 60, 640, flip=True)
    if t > S.cue(2) - 0.2:
        # les gouttes passent de la fleur à l'alvéole
        u = ((t - S.cue(2)) * 0.6) % 1.0
        world.put(gouttelette("#ffe066", 40), 330 + dx + u * 360, 640 - math.sin(math.pi * u) * 120)
        st = "vide" if t < S.cue(3) else ("miel" if t < S.cue(5) - 0.3 else "ferme")
        pop(world, alveole(st, 260), 760 + dx, 620, t, S.cue(2) - 0.2)
    if S.cue(3) - 0.2 < t < S.cue(5):
        for i in range(2):   # ventileuses
            x = 650 + dx + i * 230
            world.put(art.bee(120, int(t * 30 + i) % 2), x, 840 + 6 * math.sin(t * 20 + i))
        for i in range(4):
            u = ((t * 0.8 + i / 4) % 1.0)
            world.put(art.steam(50), 700 + dx + i * 40, 520 - u * 200, alpha=(1 - u) * 0.8)


e_miel = topic2("DU NECTAR AU MIEL", [
    "Mais alors, comment les abeilles fabriquent-elles le miel ?",
    "D'abord, la butineuse aspire le nectar, un jus sucré caché au fond des fleurs, avec sa longue langue en forme de paille.",
    "Elle le garde dans une petite poche de son ventre, le jabot, et le rapporte à la ruche. Là, d'autres abeilles le déposent dans les alvéoles.",
    "Le nectar contient beaucoup d'eau. Alors les abeilles battent des ailes, comme de petits ventilateurs, pour faire sécher le nectar.",
    "Il devient épais, doré et très sucré : c'est le miel !",
    "Enfin, elles ferment chaque alvéole avec un couvercle de cire. Le miel est rangé pour l'hiver !",
], lambda: bg_rucher(1), miel_actor, lab_bg="#e67700", chips_x=1500, chips_y0=330,
    chip_items=[(1, "1. Le nectar", "#ff6fa5"), (2, "2. Dans l'alvéole", "#e67700"), (3, "3. On ventile !", "#4dabf7"),
                (5, "4. Couvercle de cire", "#d08c1a")],
    fact=(5, "Le nectar contient environ 80 % d'eau, le miel moins de 20 %. Pour un seul pot, il faut des millions de fleurs !"),
    fact_cx=1300)


# ---- 7. la danse de Zézette
DCX, DCY, DR = 640, 640, 120
DANG = math.radians(35)


def _rot(x, y):
    return DCX + x * math.cos(DANG) - y * math.sin(DANG), DCY + x * math.sin(DANG) + y * math.cos(DANG)


def _dance_pos(S, t):
    """Position de Zézette : danse en rond (lignes 1-2), puis danse frétillante (lignes 3-5)."""
    t8 = S.cue(3) - 0.3
    if t < S.cue(1) - 0.3:
        return DCX, DCY + 60
    if t < t8:
        a = (t - S.cue(1)) * 2.2
        return DCX + 190 * math.cos(a), DCY + 150 * math.sin(a)
    u = ((t - t8) / 1.3) % 4.0
    ph, f = int(u), u - int(u)
    if ph in (0, 2):   # course droite en frétillant
        return _rot(16 * math.sin(t * 40), DR - 2 * DR * f)
    th = -math.pi / 2 - math.pi * f if ph == 1 else -math.pi / 2 + math.pi * f
    return _rot(DR * math.cos(th), DR * math.sin(th))


def danse_fx(F, S, t):
    d = ImageDraw.Draw(F.img)
    cx, cy = DCX, DCY
    t8 = S.cue(3) - 0.3
    if S.cue(1) - 0.3 < t < t8:
        d.ellipse([cx - 190, cy - 150, cx + 190, cy + 150], outline=(240, 140, 0), width=6)
        pop(F, label("Fleurs tout près", 40, "#2b8a3e"), cx, cy - 230, t, S.cue(1) + 0.4)
    if t > t8:
        d.ellipse([cx - DR, cy - DR, cx + DR, cy + DR], outline=(240, 140, 0), width=6)
        d.line([_rot(0, DR + 30), _rot(0, -DR - 110)], fill=(225, 49, 49), width=7)
        tip = _rot(0, -DR - 130)
        d.polygon([tip, _rot(-22, -DR - 95), _rot(22, -DR - 95)], fill=(225, 49, 49))
        d.line([(cx, cy), (cx, cy - 300)], fill=(58, 46, 42), width=4)
        pop(F, soleil_mini(130), cx, cy - 370, t, t8 + 0.5, 1.0)
        if t > S.cue(4) - 0.2:
            lx, ly = _rot(0, -DR - 200)
            pop(F, label("Vers les fleurs", 36, "#e03131"), lx + 120, ly, t, S.cue(4))
    x, y = _dance_pos(S, t)
    sp = abeille(blinking(t, 2), "open" if S.mouth_open("zezette", t) else "smile")
    F.put(sp, x, y, sc=0.42, rot=8 * math.sin(t * 9))


d_danse = talk2("LA DANSE DES ABEILLES", [
    ("zezette", "Bzzz ! Mini, j'ai trouvé un champ plein de fleurs ! Il faut que je le dise à mes sœurs. Regardez, je danse !"),
    ("zezette", "Quand les fleurs sont tout près de la ruche, je danse en rond. Comme ça : je tourne, je tourne !"),
    ("mini", "Et si les fleurs sont très loin ?"),
    ("zezette", "Alors je fais une danse en forme de huit ! Au milieu, je marche tout droit en frétillant… comme ça !"),
    ("zezette", "La direction de ma ligne droite montre où sont les fleurs, par rapport au Soleil. Et plus je frétille longtemps, plus c'est loin !"),
    ("mini", "Une danse qui sert de carte ! Allez, toi aussi, remue-toi comme une abeille ! Et tout à l'heure, ne pars pas : il y a le quiz !"),
], lambda: bg_rayons(), {"zezette": who("zezette", fn=blank, x=640, y=960)}, extras=danse_fx,
    lab_bg="#e03131", chips_x=1500, chips_y0=330,
    chip_items=[(1, "Danse en rond : tout près", "#2b8a3e"), (3, "Danse en huit : loin", "#e03131"),
                (4, "Direction : le Soleil", "#f08c00")])


# ---- 8. les abeilles et nos fruits
def pollen_actor(world, S, t, shift):
    dx = -220 * shift
    # une abeille va d'une fleur à l'autre en emportant du pollen
    f1, f2 = (420 + dx, 900), (900 + dx, 900)
    world.put(fleur_nectar("#ff6fa5", 0.75), f1[0], f1[1], anchor="b")
    world.put(fleur_nectar("#ff6fa5", 0.75), f2[0], f2[1], anchor="b")
    if t > S.cue(1) - 0.2:
        u = ((t - S.cue(1)) * 0.35) % 1.0
        x = f1[0] + (f2[0] - f1[0]) * (0.5 - 0.5 * math.cos(math.pi * 2 * u))
        y = 620 - 160 * abs(math.sin(math.pi * 2 * u))
        world.put(art.bee(130, int(t * 20) % 2), x, y, flip=math.sin(math.pi * 2 * u) < 0)
        for k in range(5):
            world.put(_pollen_dot(), x - 20 + k * 9, y + 38 + 4 * math.sin(t * 9 + k))
    if t > S.cue(2) - 0.2:
        pop(world, pomme(blinking(t, 3), "smile"), 660 + dx, 400, t, S.cue(2) + 0.4, 0.5)


@lru_cache(None)
def _pollen_dot():
    p = Pen(16, 16, 2)
    p.circ(8, 8, 7, "#ff922b")
    return p.done()


e_pollen = topic2("LES ABEILLES ET NOS FRUITS", [
    "Les abeilles ne font pas que du miel. Elles rendent un immense service aux plantes !",
    "Quand une abeille se pose sur une fleur, de la poudre jaune, le pollen, se colle à ses poils. Puis elle l'apporte sur une autre fleur.",
    "Grâce à ce pollen, la fleur peut se transformer en fruit, avec des graines dedans. C'est la pollinisation !",
    "Pommes, cerises, fraises, courgettes, melons… beaucoup de fruits et de légumes ont besoin des insectes pour pousser.",
], bg_verger, pollen_actor, lab_bg="#2b8a3e", chips_x=1500, chips_y0=330,
    extras=lambda F, S, t: drift_clouds(F, t, 2, 120, seed=12, scale=0.5),
    chip_items=[(1, "Le pollen voyage", "#ff922b"), (2, "La fleur devient fruit", "#e03131"),
                (3, "Pommes, fraises…", "#2b8a3e")],
    fact=(3, "Environ trois cultures sur quatre dans le monde profitent du travail des insectes pollinisateurs !"),
    fact_cx=1300)


# ---- 9. Croquine et Tourni
def croq_fx(F, S, t):
    swarm(F, t, 300, 330, 2, 160, seed=6, size=60)


d_croquine = talk2("MERCI LES ABEILLES !", [
    ("croquine", "Coucou ! Moi, c'est Croquine, la pomme ! Au printemps, j'étais une jolie petite fleur blanche et rose, sur ce pommier."),
    ("croquine", "Une abeille est venue me rendre visite avec du pollen sur le dos. Et ma fleur a pu devenir… une pomme ! Moi !"),
    ("tourni", "C'est pareil pour moi ! Je suis Tourni, le tournesol. Mon gros cœur est rempli de petites fleurs, et les abeilles adorent les visiter."),
    ("tourni", "Grâce à elles, je fabrique plein de graines !"),
    ("mini", "Alors, sans les abeilles…"),
    ("croquine", "… il y aurait beaucoup moins de pommes ! Merci, les abeilles !"),
], bg_verger, {
    "croquine": who("croquine", x=620, y=1040, sc=0.7),
    "tourni": who("tourni", x=1100, y=1050, sc=0.62, enter=("c2", 2300, 1.4)),
}, extras=croq_fx, lab_bg="#e03131", chips_x=1530, chips_y0=330,
    chip_items=[(1, "La fleur devient pomme", "#e03131"), (3, "Plein de graines", "#e67700")])


# ---- 10. Pelote le bourdon
def potager_fx(F, S, t):
    if t > S.cue(3) - 0.2:
        x, y = 1560, 640
        vib = 6 * math.sin(t * 60) if S.speaker(t) == "pelote" else 0
        pop(F, tomate_fleur(), x + vib, y, t, S.cue(3) - 0.2, 0.9)
        if S.speaker(t) == "pelote":
            for k in range(6):
                u = ((t * 1.2 + k / 6) % 1.0)
                F.put(_pollen_dot(), x - 30 + k * 12, y + 40 + u * 120, alpha=1 - u)


d_pelote = talk2("PELOTE, LE BOURDON", [
    ("mini", "Oh ! Qui est cette grosse boule toute poilue ?"),
    ("pelote", "Bzzzzz… Bonjour ! Je suis Pelote, le bourdon ! Je suis un cousin des abeilles, rond comme une pelote de laine."),
    ("pelote", "Le savais-tu ? En France, il y a près de mille sortes d'abeilles différentes ! La plupart vivent toutes seules, sans ruche."),
    ("pelote", "Et moi, j'ai un truc spécial pour les fleurs de tomates : je les fais vibrer très fort, comme ça… brrr ! Et le pollen tombe !"),
    ("mini", "Tu secoues les fleurs comme une salière !"),
    ("pelote", "Exactement ! C'est pour ça que les jardiniers m'aiment bien !"),
], bg_potager, {"pelote": who("pelote", x=700, y=1020, sc=0.85)}, extras=potager_fx,
    lab_bg="#343a40", chips_x=1160, chips_y0=240, mini_pos=(W - 160, H - 140),
    chip_items=[(2, "Près de 1 000 sortes en France", "#f08c00"), (3, "Il fait vibrer les fleurs", "#2b2b2b")])


# ---- 11. comment aider les abeilles
def aider_actor(world, S, t, shift):
    dx = -200 * shift
    if t > S.cue(1) - 0.2:
        for i, col in enumerate(("#ff6fa5", "#b197fc", "#ffd43b")):
            pop(world, fleur_nectar(col, 0.55), 230 + i * 140 + dx, 960, t, S.cue(1) + i * 0.2, 1.0, anchor="b")
    if t > S.cue(3) - 0.2:
        pop(world, hotel_abeilles(), 800 + dx, 960, t, S.cue(3) - 0.2, 0.9, anchor="b")
    if t > S.cue(4) - 0.2:
        swarm(world, t, 560 + dx, 560, 2, 220, seed=2, size=70)


e_aider = topic2("COMMENT AIDER LES ABEILLES ?", [
    "Et toi, tu peux aider les abeilles ! Voici quelques idées à faire avec un adulte.",
    "Plante des fleurs sur ton balcon ou dans le jardin, de préférence des fleurs de chez toi, pleines de pollen et de nectar.",
    "Demande s'il est possible de laisser un petit coin d'herbes hautes, sans tondre : les insectes adorent ça !",
    "Avec un adulte, installe un nichoir à abeilles, rempli de tiges creuses : certaines abeilles sauvages y pondent leurs œufs.",
    "Et si une abeille vole près de toi, reste calme et laisse-la tranquille : elle cherche juste des fleurs !",
], bg_jardin, aider_actor, lab_bg="#2f9e44", chips_x=1470, chips_y0=330,
    chip_items=[(1, "Planter des fleurs", "#d6336c"), (2, "Un coin sauvage", "#2b8a3e"), (3, "Un nichoir", "#c08552"),
                (4, "Rester calme", "#1c7ed6")])


# ---- 12. récap
def recap_fx(F, S, t):
    drift_clouds(F, t, 1, 110, seed=14, scale=0.4)


d_recap = talk2("RÉCAPITULONS !", [
    ("mini", "Récapitulons tout ce qu'on a appris au pays des abeilles !"),
    ("zezette", "Une abeille a cinq yeux, six pattes et quatre ailes. Et elle voit l'ultraviolet !"),
    ("mellie", "Dans la ruche, il y a une reine, des milliers d'ouvrières et des faux-bourdons."),
    ("zezette", "Le miel, c'est du nectar de fleurs, séché par nos ailes et rangé dans des alvéoles à six côtés !"),
    ("pelote", "Les abeilles dansent pour montrer où sont les fleurs."),
    ("croquine", "Et en transportant le pollen, elles aident les fleurs à devenir des fruits !"),
    ("mini", "Bravo à tous ! Et maintenant… place au quiz !"),
], lambda: bg_rucher(0), {
    "croquine": who("croquine", x=300, y=1040, sc=0.42),
    "pelote": who("pelote", x=1060, y=1030, sc=0.45),
    "zezette": who("zezette", x=680, y=1030, sc=0.5),
    "mellie": who("mellie", x=620, y=560, sc=0.45),
}, extras=recap_fx, lab_bg="#e8590c", mini_pos=(W - 170, H - 150))


q1 = quiz2(1, "Combien d'yeux a une abeille ?", ["2", "5", "8"], 1, [
    "Question numéro un ! Combien d'yeux a une abeille ? Deux, cinq, ou huit ?",
    "Cinq yeux ! Deux grands yeux sur les côtés, et trois petits yeux sur le dessus de la tête.",
])
q2 = quiz2(2, "Qui pond les œufs dans la ruche ?", ["La reine", "Le faux-bourdon", "La butineuse"], 0, [
    "Question numéro deux ! Dans la ruche, qui pond les œufs ? La reine, le faux-bourdon, ou la butineuse ?",
    "La reine ! Comme Mellie, qui pond plus de mille œufs par jour au printemps.",
])
q3 = quiz2(3, "Les fleurs sont très loin. Zézette fait…", ["Une danse en rond", "Une danse en huit", "Une sieste"], 1, [
    "Dernière question ! Zézette a trouvé des fleurs très loin de la ruche. Quelle danse fait-elle ? Une danse en rond, une danse en huit, ou une sieste ?",
    "Une danse en huit, en frétillant au milieu ! Tu sais maintenant parler le langage des abeilles !",
])


def out_fx(F, S, t):
    sun2(F, S, t, 1700, 210, 170)
    swarm(F, t, 400, 330, 3, 240, seed=9, size=70)


s_out = outro2([
    "Bravo ! Tu sais maintenant comment vivent les abeilles, comment elles fabriquent le miel, et pourquoi elles sont si précieuses !",
    "La prochaine fois que tu manges une pomme ou une tartine de miel, pense à dire un petit merci aux abeilles !",
    "Zézette, Mellie, Balthazar, Pelote et Croquine te disent : à très vite sur MiniWonder !",
], lambda: bg_rucher(1), parade=[(lambda b: abeille(b), 0.45), (lambda b: reine(b), 0.4),
                                (lambda b: bourdon(b), 0.45), (lambda b: pomme(b), 0.5)], extras=out_fx)

SCENES = [s_intro, e_corps, d_zezette, e_famille, d_reine, e_metiers, e_miel, d_danse, e_pollen, d_croquine,
          d_pelote, e_aider, d_recap, q1, q2, q3, s_out]

STYLE = 3  # len(published.videos) % 4 = 23 % 4
NAME = "MiniWonder_24_Les_abeilles"
OUT = "/home/claude/mw/out/abeilles"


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
