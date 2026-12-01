"""Épisode 5 (pourquoi) : Nos cinq sens — des animaux aux super-sens répondent aux grandes questions des enfants."""
import math, random
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell

OL = "#3a2e2a"
SKIN, SKIN_D = "#f6c9a0", "#e0a77a"

# ================================================================ décors
PARK = [
    # ciel haut, ciel bas, colline loin, colline près, herbe
    ("#8fd3ff", "#fff6d6", "#b2e08f", "#8ccf6a", "#74c157"),   # matin
    ("#74c0fc", "#e7f5ff", "#a9e34b", "#82c91e", "#6cb52a"),   # plein jour
    ("#a5d8ff", "#fff0f6", "#b2f2bb", "#8ce99a", "#69c97c"),   # jardin fleuri
]


def tree(p, x, y, s=1.0, leaf="#51cf66", leaf2="#40c057"):
    p.rect(x - 22 * s, y - 230 * s, x + 22 * s, y, 14 * s, "#a0703c", OL, 3)
    for dx, dy, r, c in ((-70, -260, 95, leaf2), (70, -270, 100, leaf2), (0, -340, 120, leaf), (-40, -300, 80, leaf)):
        p.circ(x + dx * s, y + dy * s, r * s, c, OL, 3)
    for dx, dy in ((-40, -330), (50, -300), (10, -380)):
        p.circ(x + dx * s, y + dy * s, 12 * s, "#ff8787")


@lru_cache(None)
def bg_park(v=0):
    st, sb, far, near, gr = PARK[v]
    img = to_img(vgrad(st, sb))
    p = Pen(W, H, 2)
    hills(p, 600, 50, far, 3 + v, 0.7)
    hills(p, 700, 35, near, 13 + v, 1.0)
    p.rect(0, 790, W, H, 0, gr)
    hills(p, 780, 14, gr, 23 + v, 1.5)
    # chemin de sable
    p.poly([(820, 790), (1010, 790), (1240, H), (560, H)], "#f3d9a4")
    p.poly([(860, 790), (970, 790), (1050, H), (760, H)], "#f8e5bd")
    rnd = random.Random(40 + v)
    for _ in range(30):
        x, y = rnd.uniform(0, W), rnd.uniform(820, H - 10)
        if 540 < x < 1260:
            continue
        for k in range(3):
            p.line([(x + k * 8, y), (x + k * 8 + rnd.uniform(-6, 6), y - rnd.uniform(14, 26))], "#3f9a3a", 4)
    ncol = 70 if v == 2 else 18
    for _ in range(ncol):
        x, y = rnd.uniform(0, W), rnd.uniform(830, H - 20)
        if 560 < x < 1250:
            continue
        c = rnd.choice(["#ff6b81", "#ffd43b", "#ffffff", "#b197fc", "#ffa94d"])
        for a in range(5):
            aa = a * 2 * math.pi / 5
            p.circ(x + 9 * math.cos(aa), y + 9 * math.sin(aa), 8, c)
        p.circ(x, y, 6, "#f08c00")
    img.alpha_composite(p.done())
    q = Pen(W, H, 2)
    if v == 1:   # un banc
        q.rect(1450, 700, 1800, 730, 8, "#c0803f", OL, 3)
        q.rect(1450, 745, 1800, 770, 8, "#c0803f", OL, 3)
        for x in (1480, 1770):
            q.rect(x - 10, 740, x + 10, 830, 4, "#6d4c2f", OL, 2)
    trees = [(110, 820, 1.05), (1830, 830, 0.95)] if v != 1 else [(130, 830, 1.0), (330, 760, 0.6)]
    for x, y, s in trees:
        tree(q, x, y, s, "#69db7c" if v != 2 else "#8ce99a")
    img.alpha_composite(q.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_mountain():
    img = to_img(vgrad("#8ccfff", "#e9f7ff"))
    p = Pen(W, H, 2)
    for x0, top, w, col, snow in ((1250, 230, 520, "#9fa8da", True), (1700, 320, 420, "#b0b8e6", True),
                                  (650, 300, 480, "#aab3e0", True)):
        p.poly([(x0 - w, 760), (x0, top), (x0 + w, 760)], col)
        if snow:
            k = 0.28
            p.poly([(x0 - w * k, top + (760 - top) * k), (x0, top), (x0 + w * k, top + (760 - top) * k),
                    (x0 + w * k * 0.4, top + (760 - top) * k * 0.75), (x0, top + (760 - top) * k * 1.05),
                    (x0 - w * k * 0.5, top + (760 - top) * k * 0.8)], "#ffffff")
    hills(p, 720, 40, "#8fd18a", 5, 0.8)
    hills(p, 800, 30, "#69bf62", 15, 1.1)
    rnd = random.Random(8)
    for _ in range(14):   # sapins
        x, y = rnd.uniform(900, W), rnd.uniform(760, 840)
        s = rnd.uniform(0.6, 1.0)
        p.rect(x - 7 * s, y - 20 * s, x + 7 * s, y + 10 * s, 3, "#8a5a33")
        for k in range(3):
            yy = y - 20 * s - k * 38 * s
            p.poly([(x - (60 - k * 14) * s, yy), (x, yy - 70 * s), (x + (60 - k * 14) * s, yy)], "#2f9e44")
    p.rect(0, 860, W, H, 0, "#5aa84f")
    # gros rocher où se pose l'aigle
    p.poly([(0, 950), (120, 880), (420, 860), (760, 900), (880, 990), (900, H), (0, H)], "#adb5bd", OL, 4)
    p.poly([(60, 960), (200, 905), (420, 890), (640, 920), (560, 960), (300, 975)], "#c9ced4")
    for x, y in ((250, 1010), (600, 1040), (100, 1050)):
        p.arc(x, y, 50, 16, 200, 340, "#868e96", 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_night():
    """Une nuit douce : grande lune souriante, étoiles, une branche pour la chouette."""
    img = to_img(vgrad("#2c4a96", "#8c7ae0"))
    p = Pen(W, H, 2)
    rnd = random.Random(11)
    for _ in range(90):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 650)
        p.circ(x, y, rnd.uniform(2, 5), (255, 255, 230, int(rnd.uniform(120, 255))))
    p.circ(1560, 210, 150, (255, 244, 190, 60))
    p.circ(1560, 210, 110, "#fff3bf")
    p.circ(1520, 180, 18, "#ffe8a0")
    p.circ(1600, 250, 12, "#ffe8a0")
    eye(p, 1530, 215, 10, closed=True)
    eye(p, 1590, 215, 10, closed=True)
    p.arc(1560, 245, 22, 14, 20, 160, "#e0b75a", 5)
    hills(p, 720, 50, "#4b62b8", 7, 0.8)
    hills(p, 820, 35, "#3f7a8c", 17, 1.1)
    p.rect(0, 900, W, H, 0, "#3a7d6f")
    hills(p, 890, 15, "#3a7d6f", 27, 1.5)
    for _ in range(25):
        x, y = rnd.uniform(0, W), rnd.uniform(920, H)
        p.ell(x, y, rnd.uniform(14, 24), rnd.uniform(5, 9), "#2f6b5e")
    # arbre et branche
    p.rect(40, 120, 190, H, 30, "#8a5a33", OL, 4)
    p.stroke(bezier((150, 700), (400, 690), (650, 660), (840, 640), 40), "#8a5a33", 64, 38, OL, 4)
    for x, y in ((700, 610), (790, 600), (560, 640)):
        p.circ(x, y - 10, 30, "#4f9a6a", OL, 3)
    for dx, dy, r in ((-60, 120, 140), (110, 80, 150), (40, -10, 160)):
        p.circ(115 + dx, dy + 40, r, "#3f8f5c", OL, 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_room(v=0):
    wall, stripe, rug = (("#ffe8cc", "#ffd8a8", "#ff8787") if v == 0 else ("#e5dbff", "#d0bfff", "#4dabf7"))
    img = to_img(vgrad(wall, wall))
    p = Pen(W, H, 2)
    for x in range(0, W, 120):
        p.rect(x, 0, x + 50, 800, 0, stripe)
    # fenêtre
    p.rect(1020, 120, 1420, 520, 14, "#a5d8ff", "#ffffff", 16)
    p.ell(1300, 230, 70, 34, "#ffffff")
    p.ell(1250, 250, 60, 30, "#ffffff")
    p.line([(1220, 128), (1220, 512)], "#ffffff", 12)
    p.line([(1028, 320), (1412, 320)], "#ffffff", 12)
    for x0 in (960, 1400):
        p.rect(x0, 100, x0 + 80, 600, 30, "#ff922b" if v == 0 else "#f06595", OL, 3)
    p.rect(940, 90, 1500, 112, 10, "#8a5a33", OL, 3)
    # cadre
    p.rect(300, 180, 620, 420, 10, "#fff", "#c0803f", 14)
    p.poly([(330, 400), (430, 260), (520, 360), (560, 320), (600, 400)], "#69db7c")
    p.circ(540, 240, 30, "#ffd43b")
    # sol
    p.rect(0, 800, W, H, 0, "#d9a066")
    for y in (860, 940, 1020):
        p.line([(0, y), (W, y)], "#c48a52", 4)
    rnd = random.Random(5)
    for y0 in (800, 860, 940, 1020):
        for _ in range(5):
            x = rnd.uniform(0, W)
            p.line([(x, y0), (x, min(H, y0 + 70))], "#c48a52", 4)
    p.ell(560, 990, 470, 85, rug, "#ffffff", 8)
    p.ell(560, 990, 380, 60, None, "#ffffff", 5)
    # plante
    p.rect(1700, 700, 1840, 830, 18, "#e8590c", OL, 4)
    for a in (-60, -30, 0, 30, 60):
        aa = math.radians(a - 90)
        p.ell(1770 + 90 * math.cos(aa), 690 + 90 * math.sin(aa), 26, 60, "#40c057", OL, 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ icônes des sens
@lru_cache(None)
def sense_icon(kind, size=230):
    col = {"vue": "#4dabf7", "ouie": "#845ef7", "odorat": "#ffa94d", "gout": "#ff6b81", "toucher": "#51cf66"}[kind]
    p = Pen(240, 240)
    p.circ(120, 120, 112, col, "#ffffff", 8)
    p.circ(120, 120, 88, "#ffffff")
    if kind == "vue":
        p.ell(120, 120, 72, 42, "#ffffff", OL, 5)
        p.circ(120, 120, 32, "#1c7ed6")
        p.circ(120, 120, 15, "#1f1f2e")
        p.circ(110, 110, 7, "#ffffff")
        for a in (-140, -115, -90, -65, -40):
            aa = math.radians(a)
            p.line([(120 + 58 * math.cos(aa), 128 + 50 * math.sin(aa)), (120 + 78 * math.cos(aa), 128 + 70 * math.sin(aa))], OL, 5)
    elif kind == "ouie":
        p.ell(125, 120, 48, 68, SKIN, OL, 5)
        p.arc(128, 112, 26, 36, 180, 400, SKIN_D, 9)
        p.ell(128, 140, 10, 14, SKIN_D)
        for i, r in enumerate((30, 48)):
            p.arc(55, 120, r * 0.6, r, 110, 250, col, 6)
    elif kind == "odorat":
        p.poly([(120, 45), (150, 140), (90, 140)], SKIN, OL, 5)
        p.ell(120, 150, 52, 32, SKIN, OL, 5)
        p.rect(92, 110, 148, 140, 10, SKIN)
        p.ell(100, 155, 11, 8, SKIN_D)
        p.ell(140, 155, 11, 8, SKIN_D)
        for i in range(3):
            x0, y0 = 172 + i * 10, 150 - i * 26
            p.stroke([(x0, y0), (x0 + 12, y0 - 12), (x0, y0 - 24)], col, 6)
    elif kind == "gout":
        p.d.chord([60 * p.k, 70 * p.k, 180 * p.k, 190 * p.k], 0, 180, fill=art.hexc("#6b2333"))
        p.arc(120, 130, 60, 60, 0, 180, OL, 5)
        p.line([(60, 130), (180, 130)], OL, 5)
        p.ell(120, 165, 36, 22, "#ff8fa3")
        p.line([(120, 150), (120, 175)], "#e8667f", 4)
        p.rect(80, 130, 160, 145, 4, "#ffffff")
    else:  # toucher : une main
        p.rect(78, 105, 162, 190, 30, SKIN, OL, 5)
        for i, (x, top) in enumerate(((88, 50), (110, 38), (132, 42), (152, 60))):
            p.rect(x - 11, top, x + 11, 125, 11, SKIN, OL, 5)
        p.rect(80, 110, 158, 135, 6, SKIN)
        p.stroke([(80, 150), (52, 118)], SKIN, 24, 22, OL, 5)
    return p.done().resize((size, size), Image.LANCZOS)


SENSES = [("vue", "La vue"), ("ouie", "L'ouïe"), ("odorat", "L'odorat"), ("gout", "Le goût"), ("toucher", "Le toucher")]


# ================================================================ personnages
@lru_cache(None)
def aigle(blink=False, mouth_state="smile"):
    """Plume l'aigle."""
    p = Pen(520, 620)
    br, brd = "#7a4a26", "#5c3a1e"
    p.poly([(205, 520), (315, 520), (355, 605), (165, 605)], "#ffffff", OL, 4)
    for x in (215, 260, 305):
        p.line([(x, 540), (x + (x - 260) * 0.4, 595)], "#dee2e6", 4)
    p.ell(120, 380, 70, 165, brd, OL, 5)
    p.ell(400, 380, 70, 165, brd, OL, 5)
    p.ell(260, 400, 140, 170, br, OL, 5)
    for y in (360, 410, 460):
        for x in (210, 260, 310):
            p.arc(x, y, 22, 14, 20, 160, "#9a6236", 5)
    for x in (220, 300):
        p.rect(x - 15, 545, x + 15, 590, 10, "#ffc61a", OL, 3)
        for d in (-20, 0, 20):
            p.ell(x + d, 595, 12, 9, "#ffc61a", OL, 3)
    # tête
    p.circ(260, 195, 112, "#ffffff", OL, 5)
    for x, y in ((200, 92), (240, 82), (285, 84)):
        p.poly([(x - 18, y + 20), (x + 4, y - 22), (x + 22, y + 22)], "#ffffff")
    p.circ(212, 180, 29, "#ffe066")
    p.circ(308, 180, 29, "#ffe066")
    eye(p, 212, 182, 21, closed=blink)
    eye(p, 308, 182, 21, closed=blink)
    cheek(p, 175, 232, 16)
    cheek(p, 345, 232, 16)
    if mouth_state == "open":
        p.ell(260, 268, 28, 22, "#6b2333")
        p.ell(260, 280, 15, 8, "#ff8fa3")
    p.ell(260, 232, 44, 26, "#ffc61a", OL, 4)
    p.poly([(234, 244), (286, 244), (262, 280)], "#ffc61a", OL, 4)
    p.ell(260, 238, 40, 18, "#ffc61a")
    p.ell(245, 226, 6, 4, "#e09b00")
    p.ell(275, 226, 6, 4, "#e09b00")
    return p.done()


@lru_cache(None)
def chien(blink=False, mouth_state="smile"):
    """Truffe le chien."""
    p = Pen(560, 580)
    fur, dark, light = "#e0a96d", "#8a5a33", "#fff3e0"
    p.stroke(bezier((380, 480), (470, 470), (500, 380), (470, 320), 30), fur, 34, 20, OL, 4)
    p.ell(280, 430, 140, 130, fur, OL, 5)
    p.ell(280, 460, 80, 95, light)
    for x in (205, 305):
        p.rect(x, 440, x + 52, 555, 24, fur, OL, 4)
        p.ell(x + 26, 555, 36, 18, light, OL, 4)
    # tête
    p.ell(280, 215, 138, 122, fur, OL, 5)
    p.ell(335, 190, 42, 38, "#c98b4e")
    for sx in (-1, 1):
        p.poly(rot_ell(280 + sx * 128, 215, 42, 98, -sx * 14), dark, OL, 5)
    p.ell(280, 272, 72, 52, light, OL, 4)
    p.line([(280, 258), (280, 276)], OL, 4)
    art.mouth(p, 280, 282, 24, mouth_state)
    p.ell(280, 244, 32, 23, "#2b2b2b")
    p.circ(269, 237, 7, "#ffffff")
    eye(p, 232, 192, 18, closed=blink)
    eye(p, 330, 192, 18, closed=blink)
    cheek(p, 200, 250, 15)
    cheek(p, 362, 250, 15)
    p.rect(195, 322, 365, 346, 12, "#e03131", OL, 4)
    p.circ(280, 360, 16, "#ffd43b", OL, 3)
    return p.done()


@lru_cache(None)
def chouette(blink=False, mouth_state="smile"):
    """Chouquette la chouette."""
    p = Pen(460, 570)
    p.ell(78, 350, 46, 135, "#8a5a33", OL, 5)
    p.ell(382, 350, 46, 135, "#8a5a33", OL, 5)
    p.ell(230, 345, 168, 200, "#b07a4f", OL, 5)
    p.ell(230, 400, 108, 135, "#f3d9b1")
    for y in (330, 380, 430, 480):
        for x in (190, 230, 270):
            p.arc(x + (10 if y % 100 else 0), y, 12, 8, 20, 160, "#c79b6d", 4)
    for x in (185, 275):
        for d in (-14, 0, 14):
            p.ell(x + d, 545, 9, 14, "#f08c00", OL, 3)
    p.ell(230, 222, 152, 112, "#f8e6c8", OL, 4)
    for x in (168, 292):
        p.circ(x, 215, 54, "#ffffff", OL, 3)
        p.circ(x, 215, 42, "#ffc61a")
        eye(p, x, 218, 26, closed=blink)
    cheek(p, 112, 268, 16)
    cheek(p, 348, 268, 16)
    if mouth_state == "open":
        art.mouth(p, 230, 290, 16, "open")
    p.poly([(212, 252), (248, 252), (230, 290)], "#f08c00", OL, 3)
    return p.done()


@lru_cache(None)
def papillon(blink=False, mouth_state="smile"):
    """Azur le papillon."""
    p = Pen(600, 500)
    for sx in (-1, 1):
        p.poly(rot_ell(300 + sx * 135, 175, 140, 108, sx * 25), "#4dabf7", OL, 5)
        p.poly(rot_ell(300 + sx * 110, 335, 100, 80, -sx * 25), "#74c0fc", OL, 5)
        p.circ(300 + sx * 160, 160, 38, "#ffffff")
        p.circ(300 + sx * 160, 160, 22, "#ffd43b")
        p.circ(300 + sx * 100, 225, 18, "#d0ebff")
        p.circ(300 + sx * 120, 345, 26, "#ff8fa3")
    for sx in (-1, 1):   # pattes (pour goûter !)
        for k, (dx, dy) in enumerate(((60, 410), (75, 440), (60, 470))):
            x0 = 300 + sx * 18
            p.stroke([(x0, 300 + k * 30), (300 + sx * (dx - 15), dy - 30), (300 + sx * dx, dy)], OL, 6)
            p.circ(300 + sx * dx, dy, 9, "#ffd43b", OL, 2)
    p.ell(300, 310, 34, 130, "#5f3dc4", OL, 4)
    for y in (260, 300, 340, 380):
        p.arc(300, y, 28, 10, 20, 160, "#7950f2", 4)
    for sx in (-1, 1):
        p.stroke(bezier((300 + sx * 18, 95), (300 + sx * 30, 50), (300 + sx * 60, 20)), OL, 6)
        p.circ(300 + sx * 62, 18, 14, "#ff6b81", OL, 3)
    p.circ(300, 140, 62, "#7950f2", OL, 5)
    eye(p, 276, 132, 15, closed=blink)
    eye(p, 324, 132, 15, closed=blink)
    cheek(p, 258, 165, 11)
    cheek(p, 342, 165, 11)
    art.mouth(p, 300, 166, 16, mouth_state, "#ffffff" if mouth_state != "open" else OL)
    return p.done()


@lru_cache(None)
def chat(blink=False, mouth_state="smile"):
    """Moustache le chat."""
    p = Pen(540, 620)
    fur, dark, light = "#f59f45", "#d9792a", "#fff4e6"
    p.stroke(bezier((370, 560), (480, 560), (490, 430), (450, 390), 30), fur, 34, 26, OL, 4)
    p.ell(270, 460, 130, 140, fur, OL, 5)
    p.ell(270, 490, 70, 100, light)
    for x in (210, 285):
        p.rect(x, 480, x + 46, 600, 22, fur, OL, 4)
        p.ell(x + 23, 600, 30, 15, light, OL, 4)
    for sx in (-1, 1):   # oreilles
        p.poly([(270 + sx * 125, 180), (270 + sx * 112, 62), (270 + sx * 40, 130)], fur, OL, 5)
        p.poly([(270 + sx * 108, 160), (270 + sx * 104, 92), (270 + sx * 62, 135)], "#ffc9c9")
    p.ell(270, 235, 140, 118, fur, OL, 5)
    for dx in (-30, 0, 30):
        p.rect(270 + dx - 8, 125, 270 + dx + 8, 170, 6, dark)
    p.ell(244, 282, 32, 24, light)
    p.ell(296, 282, 32, 24, light)
    p.poly([(256, 262), (284, 262), (270, 278)], "#ff8fa3", OL, 3)
    art.mouth(p, 270, 298, 18, mouth_state)
    for x in (218, 322):
        p.circ(x, 220, 27, "#b2f2bb")
        eye(p, x, 222, 20, closed=blink)
    cheek(p, 190, 265, 14)
    cheek(p, 350, 265, 14)
    for sx in (-1, 1):   # grandes moustaches
        for dy, ey in ((-10, -40), (6, 0), (22, 40)):
            p.line([(270 + sx * 40, 285 + dy), (270 + sx * 245, 280 + ey)], OL, 4)
    return p.done()


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


AIGLE, CHIEN, CHOUETTE, PAPILLON, CHAT = map(F_, (aigle, chien, chouette, papillon, chat))

CAST = {
    "aigle": dict(fn=AIGLE, voice=(1.06, 0.95), name="Plume l'aigle", tag="#7a4a26"),
    "chouette": dict(fn=CHOUETTE, voice="doux", name="Chouquette la chouette", tag="#ae3ec9"),
    "truffe": dict(fn=CHIEN, voice=(1.02, 1.05), name="Truffe le chien", tag="#e8590c"),
    "azur": dict(fn=PAPILLON, voice="tres_aigu", name="Azur le papillon", tag="#1c7ed6"),
    "chat": dict(fn=CHAT, voice=(1.0, 1.18), name="Moustache le chat", tag="#f08c00"),
}


def who(key, **k):
    d = dict(CAST[key])
    d.update(k)
    return d


# ================================================================ effets
def park_fx(F, S, t):
    drift_clouds(F, t, 3, 140, seed=3 + S.idx % 4, scale=0.65)
    birds(F, S, t, 230)


def garden_fx(F, S, t):
    drift_clouds(F, t, 2, 120, seed=6, scale=0.6)
    butterflies(F, t, [(300, 560), (1650, 600)], seed=2)


def mountain_fx(F, S, t):
    drift_clouds(F, t, 3, 170, seed=9, scale=0.75)


@lru_cache(None)
def _glow(r=14):
    p = Pen(4 * r, 4 * r, 2)
    p.circ(2 * r, 2 * r, 2 * r, (255, 240, 120, 70))
    p.circ(2 * r, 2 * r, r * 0.6, "#fff59d")
    return p.done()


def night_fx(F, S, t):
    """Lucioles qui flottent doucement."""
    rnd = random.Random(4)
    for i in range(14):
        x0, y0 = rnd.uniform(200, W - 200), rnd.uniform(500, 1000)
        x = x0 + 60 * math.sin(t * 0.6 + i)
        y = y0 + 40 * math.sin(t * 0.9 + i * 1.7)
        a = 0.5 + 0.5 * math.sin(t * 3 + i)
        F.put(_glow(), x, y, alpha=0.35 + 0.65 * a)


def room_fx(F, S, t):
    pass


def intro_fx(F, S, t):
    park_fx(F, S, t)
    for i, (fn, x, sc, fl) in enumerate(((CHIEN, 980, 0.42, False), (CHAT, 1420, 0.4, True), (CHOUETTE, 1760, 0.4, True))):
        t0 = 1.4 + i * 0.4
        if t < t0:
            continue
        k = back_out(prog(t, t0, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, H - 30 - hop + (1 - k) * 300, sc, rot=rot, flip=fl, anchor="b", sx=sx, sy=sy)


# ================================================================ scènes
s_intro = intro2("Nos cinq sens", [
    "Pourquoi le chat a-t-il des moustaches ? Et pourquoi est-ce impossible de se chatouiller tout seul ?",
    "Coucou, c'est Mini ! Aujourd'hui, on part à la découverte de tes cinq sens. À la fin, tu connaîtras tous leurs secrets !",
    "Et des animaux aux super-sens vont venir te répondre en personne ! Prêt ? C'est parti !",
], lambda: bg_park(0), title_cue=1, extras=intro_fx, title_ol="#1c7ed6")


def senses_actor(world, S, t, shift):
    for i, (k, name) in enumerate(SENSES):
        t0 = S.cue(i + 1) - 0.15
        if t < t0:
            continue
        x = 270 + i * 320
        kk = back_out(prog(t, t0, 0.55), 2.2)
        sx, sy, rot, hop = dance_params(S, t, 0.45, i * 0.2)
        world.put(sense_icon(k), x, 470 - hop * 0.6 + (1 - kk) * 200, sc=max(0.05, kk), rot=rot * 0.5)
        world.put(label(name, 50, ["#4dabf7", "#845ef7", "#ff922b", "#ff6b81", "#40c057"][i]), x, 660, sc=max(0.05, kk))


p0 = topic2("C'EST QUOI, LES CINQ SENS ?", [
    "Tous les jours, ton corps reçoit plein de messages du monde qui t'entoure. Pour les attraper, tu as cinq sens !",
    "La vue, avec tes yeux.",
    "L'ouïe, avec tes oreilles.",
    "L'odorat, avec ton nez.",
    "Le goût, avec ta langue.",
    "Et le toucher, avec ta peau !",
    "Tes sens envoient tous ces messages à ton cerveau. Et c'est lui qui comprend ce que tu vois, entends, sens, goûtes et touches !",
], lambda: bg_park(1), senses_actor, extras=park_fx, lab_bg="#1c7ed6")

# ---- 1. les yeux
p1 = talk2("POURQUOI A-T-ON DEUX YEUX ?", [
    ("mini", "Première grande question : pourquoi a-t-on deux yeux ? Pour le savoir, je suis montée tout en haut d'une montagne… Coucou !"),
    ("aigle", "Bonjour les enfants ! Je m'appelle Plume, et je suis un aigle. Les yeux, c'est ma spécialité !"),
    ("aigle", "Avec deux yeux, ton cerveau reçoit deux images un tout petit peu différentes. En les mélangeant, il devine si une chose est près ou loin !"),
    ("mini", "C'est pour ça qu'on arrive à attraper un ballon !"),
    ("aigle", "Exactement ! Et moi, je vois environ quatre fois mieux que toi. Du toit d'un immeuble de dix étages, je pourrais voir une fourmi marcher par terre !"),
    ("mini", "Waouh ! Et pourquoi est-ce qu'on cligne des yeux tout le temps ?"),
    ("aigle", "Pour les nettoyer et les garder bien mouillés ! Toi, tu clignes environ quinze fois par minute, sans même y penser."),
], bg_mountain, {"aigle": who("aigle", x=440, y=930, sc=0.95)}, extras=mountain_fx, lab_bg="#1c7ed6",
    chips_x=1360, chip_items=[(2, "2 yeux : près ou loin ?", "#1c7ed6"), (4, "4 fois mieux que toi !", "#7a4a26"),
                              (6, "15 clignements par minute", "#2b8a3e")])

# ---- 2. les oreilles
p2 = talk2("COMMENT ENTEND-ON LES SONS ?", [
    ("mini", "Chut… Il fait nuit, et quelqu'un écoute très attentivement."),
    ("chouette", "Bonsoir ! Je suis Chouquette, la chouette. La nuit, mes oreilles sont mes meilleures amies !"),
    ("mini", "Mais au fait, comment est-ce qu'on entend un son ?"),
    ("chouette", "Un son, c'est de l'air qui vibre, comme des petites vagues. Ces vagues entrent dans ton oreille et font vibrer une peau très fine : le tympan."),
    ("chouette", "Derrière le tympan, il y a trois os minuscules. L'un d'eux, l'étrier, est le plus petit os de tout ton corps !"),
    ("mini", "Et toi, Chouquette, où sont tes oreilles ?"),
    ("chouette", "Cachées sous mes plumes ! Et l'une est un peu plus haute que l'autre. Grâce à ça, j'entends une petite souris trotter dans l'herbe, même dans le noir complet !"),
], bg_night, {"chouette": who("chouette", x=480, y=660, sc=0.85)}, extras=night_fx, lab_bg="#7048e8",
    chips_x=1330, chips_y0=470,
    chip_items=[(3, "Un son = de l'air qui vibre", "#7048e8"), (4, "L'étrier : le plus petit os", "#f08c00"),
                (6, "Une oreille plus haute", "#ae3ec9")])

# ---- 3. le nez
p3 = talk2("POURQUOI LE CHIEN SENT SI BIEN ?", [
    ("truffe", "Snif, snif… Ça sent le goûter par ici ! Bonjour, je suis Truffe, le chien !"),
    ("mini", "Bonjour Truffe ! Dis-nous : comment est-ce qu'on sent les odeurs ?"),
    ("truffe", "Les odeurs, ce sont des particules minuscules qui flottent dans l'air. Quand tu respires, elles entrent dans ton nez, et ton nez envoie un message à ton cerveau : hmm, des crêpes !"),
    ("truffe", "Toi, tu as environ six millions de capteurs d'odeurs dans le nez. Moi, j'en ai jusqu'à trois cents millions !"),
    ("mini", "Trois cents millions ! Voilà pourquoi les chiens aident à retrouver des choses perdues !"),
    ("truffe", "Eh oui ! Mon nez, c'est ma super-loupe à odeurs."),
    ("mini", "Et reste bien avec nous : tout à l'heure, il y aura un petit quiz… avec tous nos amis !"),
], lambda: bg_park(1), {"truffe": who("truffe", x=470, y=1000, sc=0.95)}, extras=park_fx, lab_bg="#e8590c",
    chips_x=1330, chip_items=[(2, "Le nez prévient le cerveau", "#e8590c"), (3, "Toi : 6 millions de capteurs", "#1c7ed6"),
                              (3, "Truffe : 300 millions !", "#f08c00")])

# ---- 4. le goût
p4 = talk2("POURQUOI ON GOÛTE AVEC LE NEZ ?", [
    ("mini", "Voici une question rigolote : pourquoi un bon plat a moins de goût quand on a le nez bouché ?"),
    ("mini", "Sur ta langue, il y a des milliers de papilles gustatives. Elles reconnaissent le sucré, le salé, l'acide, l'amer… et l'umami, le goût savoureux du bouillon."),
    ("truffe", "Mais pour reconnaître le goût de la fraise ou de la banane, ta langue a besoin de l'aide de ton nez ! Quand il est bouché, les aliments semblent avoir moins de goût."),
    ("azur", "Coucou ! Je suis Azur, le papillon ! Moi, je goûte d'une façon très spéciale…"),
    ("mini", "Avec ta trompe ?"),
    ("azur", "Non : avec mes pattes ! Quand je me pose sur une fleur ou sur une feuille, mes pattes me disent tout de suite si elle a bon goût !"),
    ("truffe", "Goûter avec les pieds ? Heureusement que moi, je ne fais pas pareil !"),
], lambda: bg_park(2), {
    "truffe": who("truffe", x=330, y=1010, sc=0.8),
    "azur": who("azur", x=840, y=720, sc=0.62, enter=("c3", 2300, 1.6)),
}, extras=garden_fx, lab_bg="#c2255c", chips_x=1390, chips_y0=310,
    chip_items=[(1, "Sucré, salé, acide, amer, umami", "#c2255c"), (2, "Le nez aide à goûter", "#e8590c"),
                (5, "Azur goûte avec ses pattes !", "#1c7ed6")])

# ---- 5. le toucher
p5 = talk2("POURQUOI LE CHAT A DES MOUSTACHES ?", [
    ("chat", "Miaou ! Bonjour, je m'appelle Moustache. Devine pourquoi !"),
    ("mini", "À cause de tes grandes moustaches ! À quoi servent-elles ?"),
    ("chat", "Mes moustaches sentent le moindre petit mouvement de l'air. Même dans le noir, elles m'aident à savoir ce qu'il y a autour de moi."),
    ("chat", "Et elles sont à peu près aussi larges que mon corps. Alors si elles passent dans un trou, je sais que moi aussi, je peux passer !"),
    ("mini", "Génial ! Et nous, les enfants, nous touchons avec toute notre peau. C'est le plus grand organe du corps !"),
    ("mini", "Ta peau sent le chaud, le froid, le doux, le piquant… Et le bout de tes doigts est l'un des endroits les plus sensibles !"),
], lambda: bg_room(0), {"chat": who("chat", x=520, y=1010, sc=0.95)}, extras=room_fx, lab_bg="#f08c00",
    chips_x=1250, chips_y0=570,
    chip_items=[(2, "Moustaches = antennes à air", "#f08c00"), (3, "Aussi larges que son corps", "#7048e8"),
                (4, "La peau : le plus grand organe", "#2b8a3e")])

# ---- 6. les chatouilles
p6 = talk2("POURQUOI ON NE PEUT PAS SE CHATOUILLER ?", [
    ("truffe", "Moustache, Moustache ! Tu arrives à te chatouiller tout seul, toi ?"),
    ("chat", "Hi hi… Non ! Personne n'y arrive. Essaie, toi aussi : chatouille-toi sous le bras !"),
    ("mini", "Alors ? Ça ne marche pas, hein ? Voici pourquoi."),
    ("mini", "Quand tu bouges ta main, ton cerveau sait déjà ce qui va se passer. Il n'y a aucune surprise… alors pas de chatouilles !"),
    ("truffe", "Mais quand c'est quelqu'un d'autre, ton cerveau ne peut pas deviner. Surprise… et fou rire !"),
    ("chat", "Les chatouilles, c'est une histoire de surprise !"),
], lambda: bg_room(1), {
    "truffe": who("truffe", x=230, y=1010, sc=0.6),
    "chat": who("chat", x=570, y=1010, sc=0.6, flip=True),
}, extras=room_fx, lab_bg="#d6336c", fact=(3, "Ton cerveau devine tes propres gestes à l'avance. Sans surprise, pas de chatouilles !"))

# ---- 7. les yeux dans le noir
p6b = talk2("POURQUOI LES YEUX DU CHAT BRILLENT ?", [
    ("mini", "Le soir est tombé… Et regarde qui vient se promener près de l'arbre de Chouquette !"),
    ("chat", "Miaou ! Coucou Chouquette ! La nuit, j'adore me promener. Regarde bien mes yeux !"),
    ("mini", "Oh ! Ta pupille, le petit rond noir au milieu de l'œil, est devenue toute grande !"),
    ("chat", "Oui ! Dans le noir, la pupille s'agrandit pour laisser entrer plus de lumière. Et chez toi aussi, ça marche pareil !"),
    ("chouette", "Et tes yeux brillent dans le noir, Moustache ! C'est magique ?"),
    ("chat", "Pas de magie ! Au fond de mes yeux, il y a une couche qui renvoie la lumière, comme un petit miroir. Ça m'aide à mieux voir la nuit."),
    ("mini", "Voilà pourquoi les yeux des chats brillent quand on les éclaire dans le noir !"),
], bg_night, {
    "chouette": who("chouette", x=480, y=660, sc=0.7),
    "chat": who("chat", x=1000, y=1010, sc=0.72, flip=True, enter=("c1", 2300, 1.6)),
}, extras=night_fx, lab_bg="#5f3dc4", chips_x=1480, chips_y0=330,
    chip_items=[(2, "La pupille grandit dans le noir", "#1c7ed6"), (5, "Un petit miroir dans l'œil", "#f08c00")])

# ---- récapitulatif : tout le monde
SPOTS = [("aigle", 230), ("chouette", 560), ("truffe", 900), ("azur", 1230), ("chat", 1560)]
ICON_OF = {"aigle": "vue", "chouette": "ouie", "truffe": "odorat", "azur": "gout", "chat": "toucher"}


def recap_fx(F, S, t):
    park_fx(F, S, t)
    for i, (k, x) in enumerate(SPOTS):
        t0 = S.cue(i + 1) - 0.2
        if t < t0:
            continue
        kk = back_out(prog(t, t0, 0.5), 2.2)
        F.put(sense_icon(ICON_OF[k], 170), x, 470 + math.sin(t * 2 + i) * 8, sc=max(0.05, kk))


p7 = talk2("RÉCAPITULONS !", [
    ("mini", "Récapitulons avec tous nos amis !"),
    ("aigle", "La vue : avec deux yeux, tu sais si c'est près ou loin."),
    ("chouette", "L'ouïe : un son, c'est de l'air qui vibre jusqu'à ton tympan."),
    ("truffe", "L'odorat : ton nez attrape les odeurs qui flottent dans l'air."),
    ("azur", "Le goût : ta langue goûte, et ton nez l'aide beaucoup !"),
    ("chat", "Le toucher : ta peau sent le chaud, le froid, le doux et le piquant."),
    ("mini", "Et c'est ton cerveau qui comprend tous ces messages ! Maintenant… place au quiz !"),
], lambda: bg_park(0), {
    "aigle": who("aigle", x=230, y=1000, sc=0.5),
    "chouette": who("chouette", x=560, y=1000, sc=0.52),
    "truffe": who("truffe", x=900, y=1000, sc=0.52),
    "azur": who("azur", x=1230, y=980, sc=0.48),
    "chat": who("chat", x=1560, y=1000, sc=0.5),
}, extras=recap_fx, lab_bg="#2b8a3e", mini_pos=(W - 150, 200))

# ---- quiz
q1 = quiz2(1, "Combien avons-nous de sens ?", ["Trois", "Cinq", "Dix"], 1, [
    "Question numéro un ! Combien avons-nous de sens ? Trois, cinq, ou dix ?",
    "Cinq ! La vue, l'ouïe, l'odorat, le goût et le toucher.",
])
q2 = quiz2(2, "Quel animal goûte avec ses pattes ?", ["Le chien", "Le papillon", "L'aigle"], 1, [
    "Question numéro deux ! Quel animal goûte avec ses pattes ? Le chien, le papillon, ou l'aigle ?",
    "Le papillon ! Bravo, Azur est très fier de toi !",
])
q3 = quiz2(3, "À quoi servent les moustaches du chat ?", ["À sentir autour de lui", "À se peigner", "À manger"], 0, [
    "Dernière question ! À quoi servent les moustaches du chat ? À sentir ce qu'il y a autour de lui, à se peigner, ou à manger ?",
    "À sentir ce qu'il y a autour de lui ! Même dans le noir, Moustache sait où il peut passer.",
])

s_out = outro2([
    "Bravo ! Maintenant, tu connais les secrets de tes cinq sens.",
    "Aujourd'hui, amuse-toi à regarder, écouter, sentir, goûter et toucher le monde autour de toi… comme Plume, Chouquette, Truffe, Azur et Moustache !",
    "À très vite sur MiniWonder pour une nouvelle grande question !",
], lambda: bg_park(2), parade=[(lambda b: aigle(b), 0.42), (lambda b: chouette(b), 0.45), (lambda b: chien(b), 0.45),
                               (lambda b: papillon(b), 0.42), (lambda b: chat(b), 0.42)], extras=garden_fx)

SCENES = [s_intro, p0, p1, p2, p3, p4, p5, p6, p6b, p7, q1, q2, q3, s_out]

STYLE = 0  # len(published.videos) % 4

if __name__ == "__main__":
    import sys
    only = set(map(int, sys.argv[1:])) if len(sys.argv) > 1 else None
    render_video("MiniWonder_05_Nos_cinq_sens", SCENES, "/home/claude/mw/out/cinq-sens",
                 music_fn=music_for(SCENES, STYLE), sfx_fn=music2.sfx, music_gain=0.5, duck_depth=0.6, only=only)
