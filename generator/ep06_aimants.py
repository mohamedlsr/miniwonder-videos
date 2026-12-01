"""Épisode 6 (experience) : Les aimants, comment ça marche ?
Aimé l'aimant, Bricole la souris scientifique, Nacre la tortue de mer et Pipo le rouge-gorge
font trois expériences sans danger avec Mini."""
import math, random, os, sys
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell

OL = "#3a2e2a"
RED, BLUE, METAL = "#f03e3e", "#339af0", "#ced4da"


# ================================================================ décors
@lru_cache(None)
def bg_lab(v=0):
    """L'atelier des petits scientifiques : mur à pois, étagère, tableau, grande table en bois."""
    wall, dots, table, edge = (("#d3f9d8", "#b2f2bb", "#f0b56b", "#c98a3f") if v == 0 else
                               ("#e5dbff", "#d0bfff", "#e9a55e", "#b97a35"))
    img = to_img(vgrad(wall, "#ffffff" if v == 0 else "#f3f0ff"))
    p = Pen(W, H, 2)
    rnd = random.Random(3 + v)
    for _ in range(70):
        p.circ(rnd.uniform(0, W), rnd.uniform(0, 700), rnd.uniform(8, 16), dots)
    # tableau (petit schéma d'aimant)
    p.rect(150, 230, 640, 560, 18, "#2f6b4f" if v == 0 else "#3b4a8c", "#a0703c", 14)
    p.rect(250, 330, 390, 400, 8, RED)
    p.rect(390, 330, 530, 400, 8, BLUE)
    p.text((320, 366), "N", "Fredoka-Bold.ttf", 52, "#ffffff")
    p.text((460, 366), "S", "Fredoka-Bold.ttf", 52, "#ffffff")
    for k in range(3):
        p.arc(390, 365, 190 + k * 40, 70 + k * 40, 190, 350, (255, 255, 255, 150), 4)
        p.arc(390, 365, 190 + k * 40, 70 + k * 40, 10, 170, (255, 255, 255, 150), 4)
    # étagère + bocaux
    p.rect(1180, 300, 1840, 322, 6, "#a0703c", OL, 3)
    for x, h_, col in ((1230, 110, "#ffa8a8"), (1330, 140, "#a5d8ff"), (1430, 90, "#ffe066"), (1700, 120, "#b197fc")):
        p.rect(x - 38, 300 - h_, x + 38, 300, 14, col, OL, 3)
        p.rect(x - 42, 300 - h_ - 18, x + 42, 300 - h_, 6, "#868e96", OL, 3)
    for i, col in enumerate(("#ff6b6b", "#4dabf7", "#51cf66", "#fcc419")):
        p.rect(1500 + i * 38, 170, 1534 + i * 38, 300, 5, col, OL, 3)
    # table
    p.rect(-20, 760, W + 20, 800, 10, table, OL, 4)
    p.rect(0, 800, W, H, 0, edge)
    for y in (870, 960, 1040):
        p.line([(0, y), (W, y)], "#b37a3a" if v == 0 else "#a86e30", 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_ocean():
    img = to_img(vgrad("#7fd0ff", "#e3f7ff"))
    p = Pen(W, H, 2)
    p.circ(1640, 150, 85, "#fff3bf")
    p.circ(1640, 150, 120, (255, 243, 191, 80))
    # mer (dégradé en bandes)
    bands = ["#4dabf7", "#3d9ae8", "#3189d8", "#2878c6", "#1f68b3", "#1a5ca3"]
    for i, c in enumerate(bands):
        y0 = 470 + i * 110
        p.rect(0, y0, W, H, 0, c)
    for i in range(6):
        y = 480 + i * 110
        for x in range(-40, W + 80, 160):
            p.arc(x + (i % 2) * 80, y, 50, 14, 200, 340, (255, 255, 255, 120), 5)
    # plage au loin, à droite
    p.ell(1700, 480, 330, 40, "#ffe8a3")
    for x, h_ in ((1600, 170), (1760, 140)):
        p.stroke(bezier((x, 470), (x + 10, 400), (x + 30, 340), (x + 50, 470 - h_)), "#a0703c", 18, 12)
        for a in (-150, -110, -70, -30, 10):
            aa = math.radians(a)
            p.stroke([(x + 50, 470 - h_), (x + 50 + 80 * math.cos(aa), 470 - h_ + 60 + 40 * math.sin(aa))],
                     "#40c057", 20, 6)
    # algues et bulles
    rnd = random.Random(12)
    for x in (120, 260, 1180, 1850):
        p.stroke(bezier((x, H), (x - 40, 960), (x + 40, 900), (x, 820)), "#2f9e44", 22, 10)
    for _ in range(25):
        p.circ(rnd.uniform(0, W), rnd.uniform(650, H), rnd.uniform(5, 12), (255, 255, 255, 90))
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_forest():
    img = to_img(vgrad("#ffd8a8", "#fff4e6"))
    p = Pen(W, H, 2)
    p.circ(1500, 330, 110, "#ffe066")
    hills(p, 640, 45, "#b2f2bb", 4, 0.8)
    hills(p, 740, 35, "#8ce99a", 14, 1.1)
    p.rect(0, 860, W, H, 0, "#69db7c")
    hills(p, 850, 15, "#69db7c", 24, 1.4)
    rnd = random.Random(21)
    for _ in range(9):
        x, y, s = rnd.uniform(800, W), rnd.uniform(700, 800), rnd.uniform(0.5, 0.9)
        p.rect(x - 9 * s, y - 40 * s, x + 9 * s, y + 20 * s, 3, "#8a5a33")
        for k in range(3):
            yy = y - 40 * s - k * 45 * s
            p.poly([(x - (70 - k * 16) * s, yy), (x, yy - 80 * s), (x + (70 - k * 16) * s, yy)], "#2f9e44")
    # grand arbre et branche pour Pipo
    p.rect(30, 0, 200, H, 30, "#8a5a33", OL, 4)
    p.stroke(bezier((150, 720), (380, 720), (560, 700), (760, 690), 40), "#8a5a33", 56, 30, OL, 4)
    for x, y in ((600, 660), (700, 650), (480, 680)):
        p.circ(x, y - 10, 28, "#51cf66", OL, 3)
    for dx, dy, r in ((-40, 80, 150), (120, 40, 160), (20, -40, 170)):
        p.circ(115 + dx, dy + 40, r, "#40c057", OL, 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_space():
    img = to_img(radial("#3b5bdb", "#141e46", r=1300))
    p = Pen(W, H, 2)
    rnd = random.Random(31)
    for _ in range(120):
        p.circ(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(2, 5), (255, 255, 230, int(rnd.uniform(110, 255))))
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ personnages
@lru_cache(None)
def aimant(blink=False, mouth_state="smile"):
    """Aimé l'aimant en fer à cheval (rouge, bouts argentés N et S)."""
    p = Pen(520, 600)
    cx, cy, r, w = 260, 250, 150, 140
    pts = [(cx - r, 560), (cx - r, cy)]
    pts += [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(180, 361, 6)]
    pts += [(cx + r, 560)]
    p.stroke(pts, RED, w, w, OL, 5)
    for sx, lt in ((-1, "N"), (1, "S")):
        x = cx + sx * r
        p.rect(x - w / 2 - 4, 455, x + w / 2 + 4, 590, 18, METAL, OL, 5)
        p.text((x, 524), lt, "Fredoka-Bold.ttf", 64, "#495057")
    p.ell(cx - 70, 120, 26, 14, (255, 255, 255, 110))
    eye(p, cx - 42, 105, 20, closed=blink)
    eye(p, cx + 42, 105, 20, closed=blink)
    cheek(p, cx - 82, 140, 15)
    cheek(p, cx + 82, 140, 15)
    art.mouth(p, cx, 142, 20, mouth_state, "#7a1010")
    # petits bras
    for sx in (-1, 1):
        p.stroke([(cx + sx * 215, 300), (cx + sx * 250, 360), (cx + sx * 238, 410)], RED, 26, 22, OL, 4)
        p.circ(cx + sx * 238, 414, 20, "#ffffff", OL, 4)
    return p.done()


@lru_cache(None)
def souris(blink=False, mouth_state="smile"):
    """Bricole la souris scientifique (blouse blanche, lunettes de protection sur le front)."""
    p = Pen(480, 620)
    fur, pink = "#c5c9d3", "#ffb3c1"
    p.stroke(bezier((330, 540), (440, 560), (470, 470), (420, 420)), pink, 14, 8, OL, 3)
    p.ell(240, 470, 125, 130, "#ffffff", OL, 5)            # blouse
    p.line([(240, 360), (240, 590)], "#dee2e6", 5)
    for y in (420, 480, 540):
        p.circ(255, y, 8, "#4dabf7", OL, 2)
    p.rect(150, 480, 205, 520, 8, "#e7f5ff", OL, 3)         # poche + crayon
    p.rect(185, 455, 197, 495, 4, "#fcc419", OL, 2)
    for sx in (-1, 1):
        p.ell(240 + sx * 60, 598, 44, 20, pink, OL, 4)
        p.stroke([(240 + sx * 110, 400), (240 + sx * 150, 470), (240 + sx * 140, 520)], "#ffffff", 34, 30, OL, 4)
        p.circ(240 + sx * 140, 526, 20, pink, OL, 4)
    # tête
    for sx in (-1, 1):
        p.circ(240 + sx * 118, 112, 78, fur, OL, 5)
        p.circ(240 + sx * 118, 112, 50, pink)
    p.ell(240, 235, 125, 115, fur, OL, 5)
    p.ell(240, 280, 70, 50, "#e9ecef")
    # lunettes de protection sur le front
    p.rect(118, 140, 362, 160, 8, "#5c7cfa", OL, 3)
    for sx in (-1, 1):
        p.circ(240 + sx * 50, 150, 34, (200, 240, 255, 255), OL, 5)
        p.arc(240 + sx * 50 - 8, 142, 16, 12, 200, 290, "#ffffff", 4)
    eye(p, 198, 232, 20, closed=blink)
    eye(p, 282, 232, 20, closed=blink)
    cheek(p, 165, 275, 15)
    cheek(p, 315, 275, 15)
    p.circ(240, 272, 15, "#ff8fa3", OL, 3)
    for sx in (-1, 1):
        for dy, ey in ((-6, -26), (8, 8)):
            p.line([(240 + sx * 40, 282 + dy), (240 + sx * 150, 280 + ey)], OL, 3)
    art.mouth(p, 240, 304, 17, mouth_state)
    return p.done()


@lru_cache(None)
def tortue(blink=False, mouth_state="smile"):
    """Nacre la tortue de mer (vue de face, nageoires ouvertes)."""
    p = Pen(640, 540)
    skin, skin_d = "#8fd4b5", "#5fb894"
    for sx in (-1, 1):   # nageoires
        p.poly(rot_ell(320 + sx * 220, 300, 130, 48, sx * 25), skin, OL, 5)
        p.poly(rot_ell(320 + sx * 150, 460, 70, 34, -sx * 30), skin, OL, 5)
    p.ell(320, 340, 205, 160, "#2f9e44", OL, 6)           # carapace
    p.ell(320, 330, 175, 132, "#51cf66")
    for x, y in ((320, 330), (230, 300), (410, 300), (250, 395), (390, 395), (320, 235)):
        hexa = [(x + 46 * math.cos(math.radians(a)), y + 38 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
        p.poly(hexa, "#8ce99a", "#2b8a3e", 4)
    # tête
    p.ell(320, 145, 105, 92, skin, OL, 5)
    for x, y in ((280, 95), (355, 90), (320, 70)):
        p.circ(x, y, 10, skin_d)
    eye(p, 282, 140, 21, closed=blink)
    eye(p, 358, 140, 21, closed=blink)
    cheek(p, 245, 180, 15)
    cheek(p, 395, 180, 15)
    art.mouth(p, 320, 186, 20, mouth_state, "#2b5f4a")
    return p.done()


@lru_cache(None)
def rougegorge(blink=False, mouth_state="smile"):
    """Pipo le rouge-gorge."""
    p = Pen(420, 470)
    brown, brown_d, breast = "#a47148", "#7f5539", "#ff7b39"
    p.poly([(300, 330), (400, 300), (390, 360)], brown_d, OL, 4)      # queue
    for x in (170, 245):
        p.line([(x, 400), (x, 450)], "#e8590c", 7)
        for d in (-18, 0, 18):
            p.line([(x, 450), (x + d, 462)], "#e8590c", 6)
    p.circ(210, 260, 160, brown, OL, 5)
    p.ell(210, 290, 112, 120, breast)
    p.ell(210, 345, 70, 60, "#fff4e6")
    for sx in (-1, 1):
        p.poly(rot_ell(210 + sx * 140, 300, 40, 90, sx * 18), brown_d, OL, 4)
    eye(p, 165, 200, 19, closed=blink)
    eye(p, 255, 200, 19, closed=blink)
    cheek(p, 135, 245, 13)
    cheek(p, 285, 245, 13)
    if mouth_state == "open":
        p.ell(210, 262, 22, 20, "#6b2333")
        p.ell(210, 272, 12, 6, "#ff8fa3")
        p.poly([(186, 232), (234, 232), (210, 254)], "#ffd43b", OL, 3)
    else:
        p.poly([(186, 232), (234, 232), (210, 268)], "#ffd43b", OL, 3)
    return p.done()


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


AIMANT, SOURIS, TORTUE, PIPO = map(F_, (aimant, souris, tortue, rougegorge))

CAST = {
    "aime": dict(fn=AIMANT, voice="moyen", name="Aimé l'aimant", tag="#e03131"),
    "bricole": dict(fn=SOURIS, voice="aigu", name="Bricole la souris", tag="#7048e8"),
    "nacre": dict(fn=TORTUE, voice="lent", name="Nacre la tortue de mer", tag="#2b8a3e"),
    "pipo": dict(fn=PIPO, voice=(0.95, 1.32), name="Pipo le rouge-gorge", tag="#e8590c"),
}


def who(key, **k):
    d = dict(CAST[key])
    d.update(k)
    return d


# ================================================================ objets
@lru_cache(None)
def obj(kind, size=170):
    p = Pen(200, 200)
    if kind == "trombone":
        pts = [(70, 160), (70, 50), (100, 30), (130, 50), (130, 150), (110, 168), (92, 150), (92, 65), (108, 60), (112, 140)]
        p.stroke(bezier((70, 150), (70, 20), (130, 20), (130, 60), 30) + bezier((130, 60), (130, 175), (92, 175), (92, 140), 30)
                 + bezier((92, 140), (92, 60), (112, 60), (112, 135), 20), "#868e96", 14)
        p.stroke(bezier((70, 150), (70, 20), (130, 20), (130, 60), 30) + bezier((130, 60), (130, 175), (92, 175), (92, 140), 30)
                 + bezier((92, 140), (92, 60), (112, 60), (112, 135), 20), "#dee2e6", 7)
    elif kind == "cuillere":
        p.poly(rot_ell(100, 55, 34, 46, 0), "#d9a066", OL, 4)
        p.rect(90, 95, 110, 190, 10, "#c48a52", OL, 4)
        p.ell(92, 45, 10, 16, (255, 255, 255, 90))
    elif kind == "ecrou":
        hexa = [(100 + 70 * math.cos(math.radians(a + 30)), 100 + 70 * math.sin(math.radians(a + 30))) for a in range(0, 360, 60)]
        p.poly(hexa, "#adb5bd", OL, 5)
        p.circ(100, 100, 30, "#fff9db", OL, 4)
        p.arc(100, 100, 50, 50, 200, 260, "#e9ecef", 6)
    elif kind == "gomme":
        p.rect(30, 70, 170, 140, 14, "#ff8fab", OL, 4)
        p.rect(30, 70, 85, 140, 14, "#74c0fc", OL, 4)
        p.rect(60, 72, 85, 138, 0, "#74c0fc")
    elif kind == "alu":
        pts = [(100 + (60 + 12 * math.sin(a * 5)) * math.cos(math.radians(a * 30)),
                100 + (58 + 12 * math.cos(a * 7)) * math.sin(math.radians(a * 30))) for a in range(12)]
        p.poly(pts, "#e9ecef", OL, 4)
        for a, b_ in (((70, 80), (110, 95)), ((95, 130), (135, 110)), ((80, 110), (100, 120))):
            p.line([a, b_], "#adb5bd", 4)
        p.ell(80, 75, 14, 8, "#ffffff")
    elif kind == "crayon":
        p.poly([(40, 120), (140, 50), (160, 75), (60, 145)], "#fcc419", OL, 4)
        p.poly([(140, 50), (180, 28), (160, 75)], "#f8d7a8", OL, 4)
        p.poly([(40, 120), (60, 145), (28, 150)], "#ff8787", OL, 4)
    elif kind == "papier":
        p.poly([(45, 30), (135, 30), (160, 55), (160, 175), (45, 175)], "#ffffff", OL, 4)
        p.poly([(135, 30), (160, 55), (135, 55)], "#dee2e6", OL, 3)
        for y in (80, 105, 130, 155):
            p.line([(62, y), (140, y)], "#a5d8ff", 4)
    return p.done().resize((size, size), Image.LANCZOS)


OBJS = [("trombone", "Trombone", True), ("cuillere", "Cuillère en bois", False), ("ecrou", "Écrou en fer", True),
        ("gomme", "Gomme", False), ("alu", "Papier d'aluminium", False), ("crayon", "Crayon", False)]


@lru_cache(None)
def bar_magnet(w=300, h=96, left="N"):
    p = Pen(w + 12, h + 12)
    lc, rc = (RED, BLUE) if left == "N" else (BLUE, RED)
    p.rect(6, 6, 6 + w / 2, 6 + h, 14, lc, OL, 4)
    p.rect(6 + w / 2, 6, 6 + w, 6 + h, 14, rc, OL, 4)
    p.text((6 + w / 4, 6 + h / 2 + 2), left, "Fredoka-Bold.ttf", h * 0.6, "#ffffff")
    p.text((6 + 3 * w / 4, 6 + h / 2 + 2), "S" if left == "N" else "N", "Fredoka-Bold.ttf", h * 0.6, "#ffffff")
    return p.done()


@lru_cache(None)
def small_magnet(size=150):
    """Petit aimant en fer à cheval (accessoire, sans visage), ouverture vers le bas."""
    p = Pen(200, 200)
    pts = [(55, 175), (55, 95)] + [(100 + 45 * math.cos(math.radians(a)), 95 + 45 * math.sin(math.radians(a)))
                                   for a in range(180, 361, 10)] + [(145, 175)]
    p.stroke(pts, RED, 42, 42, OL, 4)
    for x in (55, 145):
        p.rect(x - 23, 150, x + 23, 192, 8, METAL, OL, 4)
    return p.done().resize((size, size), Image.LANCZOS)


@lru_cache(None)
def check_badge(ok, size=80):
    return art.check(size, ok)


@lru_cache(None)
def glass(size=380):
    p = Pen(300, 400)
    p.poly([(40, 30), (260, 30), (240, 380), (60, 380)], (220, 240, 255, 110), "#74c0fc", 7)
    p.poly([(48, 120), (252, 120), (240, 375), (60, 375)], (77, 171, 247, 140))
    p.line([(70, 60), (85, 340)], (255, 255, 255, 180), 10)
    return p.done().resize((int(size * 0.75), size), Image.LANCZOS)


@lru_cache(None)
def bowl(size=520):
    p = Pen(520, 260)
    p.ell(260, 70, 240, 50, "#4dabf7", "#1c7ed6", 6)
    p.d.chord([20 * p.k, -110 * p.k, 500 * p.k, 250 * p.k], 0, 180, fill=art.hexc("#ffd8a8"))
    p.arc(260, 70, 240, 180, 0, 180, OL, 6)
    p.ell(260, 70, 240, 50, None, OL, 6)
    for x in (120, 260, 400):
        p.circ(x, 160, 18, "#ff8787")
    return p.done().resize((size, int(size / 2)), Image.LANCZOS)


@lru_cache(None)
def cap_needle(ang10):
    """Bouchon en plastique flottant + trombone déplié, tourné de ang10*10 degrés (vu du dessus, aplati)."""
    p = Pen(360, 160)
    p.ell(180, 90, 70, 34, "#69db7c", OL, 4)
    p.ell(180, 82, 60, 26, "#8ce99a")
    a = math.radians(ang10 * 10)
    dx, dy = 150 * math.cos(a), 45 * math.sin(a)
    p.line([(180 - dx, 80 - dy), (180 + dx, 80 + dy)], "#868e96", 10)
    p.circ(180 + dx, 80 + dy, 10, RED, OL, 2)
    return p.done()


@lru_cache(None)
def compass(size=220, ang=0):
    p = Pen(240, 240)
    p.circ(120, 120, 110, "#ffd43b", OL, 6)
    p.circ(120, 120, 88, "#ffffff", OL, 3)
    for i, lt in enumerate("NESO"):
        a = math.radians(-90 + i * 90)
        p.text((120 + 68 * math.cos(a), 122 + 68 * math.sin(a)), lt, "Fredoka-Bold.ttf", 30, RED if lt == "N" else OL)
    a = math.radians(-90 + ang)
    b = a + math.pi / 2
    tip = (120 + 55 * math.cos(a), 120 + 55 * math.sin(a))
    tail = (120 - 55 * math.cos(a), 120 - 55 * math.sin(a))
    s1 = (120 + 12 * math.cos(b), 120 + 12 * math.sin(b))
    s2 = (120 - 12 * math.cos(b), 120 - 12 * math.sin(b))
    p.poly([tip, s1, s2], RED)
    p.poly([tail, s1, s2], "#495057")
    p.circ(120, 120, 9, OL)
    return p.done().resize((size, size), Image.LANCZOS)


@lru_cache(None)
def field_lines():
    p = Pen(1100, 700)
    for k in range(4):
        rx, ry = 260 + k * 70, 140 + k * 55
        for sx in (-1, 1):
            p.ell(550 + sx * (rx - 40), 350, rx, ry, None, (255, 212, 59, 170 - k * 25), 6)
    return p.done()


# ================================================================ effets
def lab_fx(F, S, t):
    pass


def ocean_fx(F, S, t):
    rnd = random.Random(5)
    for i in range(12):
        x = rnd.uniform(0, W)
        y = (rnd.uniform(650, H) - t * rnd.uniform(30, 70)) % 520 + 600
        F.put(_bubble(int(rnd.uniform(8, 16))), x + 10 * math.sin(t + i), y)


@lru_cache(None)
def _bubble(r):
    p = Pen(2 * r + 6, 2 * r + 6, 2)
    p.circ(r + 3, r + 3, r, (255, 255, 255, 60), (255, 255, 255, 200), 2)
    return p.done()


def forest_fx(F, S, t):
    drift_clouds(F, t, 2, 130, seed=4, scale=0.6)
    butterflies(F, t, [(1500, 600)], seed=3)


def space_fx(F, S, t):
    pass


def intro_fx(F, S, t):
    for i, (fn, x, sc, fl) in enumerate(((AIMANT, 980, 0.45, False), (SOURIS, 1330, 0.42, True),
                                         (TORTUE, 1700, 0.34, True))):
        t0 = 1.4 + i * 0.4
        if t < t0:
            continue
        k = back_out(prog(t, t0, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, H - 30 - hop + (1 - k) * 300, sc, rot=rot, flip=fl, anchor="b", sx=sx, sy=sy)


def pop(F, sp, x, y, t, t0, sc=1.0, rot=0.0, anchor="c"):
    if t < t0:
        return False
    k = back_out(prog(t, t0, 0.5), 2.2)
    F.put(sp, x, y, sc=max(0.05, k * sc), rot=rot, anchor=anchor)
    return True


# ================================================================ scènes
s_intro = intro2("Les aimants", [
    "Pourquoi un trombone saute-t-il sur un aimant… alors qu'une cuillère en bois ne bouge pas d'un millimètre ?",
    "Coucou, c'est Mini ! Bienvenue dans l'atelier des petits scientifiques. Aujourd'hui, on fait trois expériences avec des aimants !",
    "Et à la fin, tu sauras même fabriquer ta propre boussole ! Mes amis sont déjà là. On y va ?",
], lambda: bg_lab(0), title_cue=1, extras=intro_fx, title_ol="#c92a2a")

# ---- 1. présentation
d1 = talk2("BIENVENUE À L'ATELIER !", [
    ("aime", "Bonjour les enfants ! Je m'appelle Aimé, et je suis… un aimant ! Avec ma forme de fer à cheval, je suis facile à reconnaître."),
    ("bricole", "Et moi, je suis Bricole, la souris scientifique ! Mes lunettes de protection sont prêtes !"),
    ("mini", "Aimé, c'est quoi exactement, un aimant ?"),
    ("aime", "Un aimant, c'est un objet qui attire certaines choses, sans même les toucher ! C'est une force invisible : la force magnétique."),
    ("bricole", "Il existe même des pierres qui sont des aimants naturels ! On les appelle des magnétites."),
    ("mini", "Avant de commencer, une règle très importante : on fait les expériences avec un adulte."),
    ("aime", "Et on ne met jamais un aimant à la bouche ! Les aimants, ce ne sont pas des bonbons."),
], lambda: bg_lab(0), {
    "aime": who("aime", x=420, y=1010, sc=0.9),
    "bricole": who("bricole", x=860, y=1010, sc=0.8, flip=True, enter=("c1", -300, 1.4)),
}, lab_bg="#e03131", chips_x=1420, chips_y0=420,
    chip_items=[(3, "Une force invisible", "#e03131"), (4, "La magnétite : un aimant naturel", "#7048e8"),
                (6, "Jamais d'aimant à la bouche !", "#2b8a3e")])


# ---- 2. expérience 1 : matériel
def exp1_actor(world, S, t, shift):
    # les six objets apparaissent un par un sur la table
    for i, (k, name, mag) in enumerate(OBJS):
        t0 = S.cue(2) - 0.2 + i * 0.45
        if t < t0:
            continue
        x = 170 + i * 205
        kk = back_out(prog(t, t0, 0.5), 2.2)
        sx_, sy_, rot, hop = dance_params(S, t, 0.3, i * 0.2)
        world.put(obj(k, 170), x, 770 - hop * 0.5 + (1 - kk) * 250, sc=max(0.05, kk), anchor="b", rot=rot * 0.5)
    pop(world, small_magnet(200), 700, 450, t, S.cue(1) - 0.2, rot=math.sin(t * 2) * 6)


e1 = topic2("EXPÉRIENCE 1 : ÇA COLLE ?", [
    "Première expérience : la grande chasse aux objets aimantés !",
    "Il te faut un aimant…",
    "et quelques objets de la maison : un trombone, une cuillère en bois, un écrou en fer, une gomme, une boule de papier d'aluminium et un crayon.",
    "D'abord, devine : lesquels vont coller à l'aimant ? Garde ta réponse dans ta tête…",
    "Ensuite, avec un adulte, approche doucement l'aimant de chaque objet, un par un.",
], lambda: bg_lab(0), exp1_actor, lab_bg="#f08c00",
    chips_x=1580, chips_y0=300, chip_items=[(1, "Matériel : 1 aimant", "#e03131"), (3, "1. Devine !", "#7048e8"),
                                            (4, "2. Teste, un par un", "#1c7ed6")])

# ---- 3. expérience 1 : le test
TEST_X = [330 + i * 255 for i in range(6)]


def test_fx(F, S, t):
    """L'aimant s'arrête au-dessus de chaque objet, au rythme du dialogue : le trombone et l'écrou sautent dessous."""
    stops = [S.cue(1), S.cue(2), S.cue(3), S.cue(4), (S.cue(4) + S.end(4)) / 2, S.cue(5)]
    xs = [TEST_X[0] - 260] + TEST_X
    ts = [S.cue(0)] + [x - 0.7 for x in stops]
    mx = xs[0]
    for j in range(len(ts) - 1):
        if t >= ts[j]:
            mx = xs[j] + (xs[j + 1] - xs[j]) * ease_in_out(prog(t, ts[j], 0.7))
    my = 455 + 12 * math.sin(t * 3)
    hang = []
    for i, (kind, name, mag) in enumerate(OBJS):
        x = TEST_X[i]
        arrive = stops[i]
        if mag and t >= arrive - 0.15:
            hang.append((kind, x, ease_out(prog(t, arrive - 0.15, 0.3)), arrive))
            continue
        F.put(obj(kind, 150), x, 790, anchor="b")
        if t >= arrive + 0.3:
            pop(F, check_badge(False, 70), x, 870, t, arrive + 0.3)
    for j, (kind, x0, kk, arrive) in enumerate(hang):
        tx, ty = mx + (-48 if j == 0 else 48), my + 140
        F.put(obj(kind, 110), x0 + (tx - x0) * kk, 715 + (ty - 715) * kk,
              rot=(1 - kk) * 30 + 6 * math.sin(t * 4 + j))
        pop(F, check_badge(True, 70), x0, 870, t, arrive + 0.3)
        if t < arrive + 1.6:
            pop(F, label("CLAC !", 54, "#2b8a3e"), x0, 300, t, arrive)
    F.put(small_magnet(230), mx, my, rot=math.sin(t * 2) * 4)


d2 = talk2("EXPÉRIENCE 1 : LE TEST", [
    ("bricole", "Je m'occupe de l'aimant ! Attention… on commence !"),
    ("bricole", "Le trombone… Clac ! Il saute sur l'aimant !"),
    ("aime", "La cuillère en bois ? Rien du tout. Elle ne bouge pas."),
    ("bricole", "L'écrou en fer… Clac ! Il colle aussi !"),
    ("aime", "La gomme ? Non. Et le papier d'aluminium ? Non plus !"),
    ("bricole", "Et le crayon ? Rien !"),
    ("mini", "Alors, tu avais bien deviné ? Seulement deux objets collent : le trombone et l'écrou !"),
], lambda: bg_lab(0), {
    "aime": who("aime", x=1760, y=1075, sc=0.42),
    "bricole": who("bricole", x=170, y=1075, sc=0.42),
}, extras=test_fx, lab_bg="#f08c00", mini_pos=(W - 150, 190))


# ---- 4. explication 1
d3 = talk2("POURQUOI ÇA COLLE ?", [
    ("mini", "Mais pourquoi le trombone colle, et pas la cuillère en bois ?"),
    ("aime", "Parce que moi, j'attire surtout le fer ! Le trombone et l'écrou sont faits avec du fer, alors je les attire."),
    ("bricole", "Le bois, le plastique, le papier, la gomme : il n'y a pas de fer dedans. Alors l'aimant ne les attire pas."),
    ("mini", "Mais attends… le papier d'aluminium, c'est du métal ! Pourquoi il ne colle pas ?"),
    ("aime", "Bonne question ! Tous les métaux ne sont pas attirés par les aimants. L'aluminium, par exemple, ne l'est pas."),
    ("bricole", "Et tu sais pourquoi les magnets tiennent sur la porte du frigo ? Parce que cette porte contient du fer !"),
], lambda: bg_lab(0), {
    "aime": who("aime", x=360, y=1010, sc=0.78),
    "bricole": who("bricole", x=740, y=1010, sc=0.72, flip=True),
}, lab_bg="#1c7ed6", chips_x=1400, chips_y0=330,
    chip_items=[(1, "L'aimant attire le fer", "#e03131"), (2, "Bois, papier, plastique : non", "#868e96"),
                (4, "L'aluminium : non plus !", "#1c7ed6")],
    fact=(5, "La porte du frigo contient du fer : c'est pour ça que les magnets y restent collés !"))


# ---- 5. les pôles
def poles_fx(F, S, t):
    # 1) N face à S : ils s'attirent (clac !)  2) N face à N : ils se repoussent
    cx, y = 1290, 560
    t1, t2 = S.cue(2) - 0.2, S.cue(4) - 0.2
    if t < t2:
        k = ease_in_out(prog(t, t1, 0.8)) if t >= t1 else 0
        gap = 260 * (1 - k) + 6
        wob = math.sin((t - t1) * 25) * 6 * math.exp(-(t - t1 - 0.8) * 4) if t > t1 + 0.8 else 0
        F.put(bar_magnet(300, 96, "N"), cx - 150 - gap / 2 + wob, y)
        F.put(bar_magnet(300, 96, "N"), cx + 150 + gap / 2 - wob, y)
        if t > t1 + 0.8:
            pop(F, label("ILS S'ATTIRENT !", 52, "#2b8a3e"), cx, y + 140, t, t1 + 0.8)
    else:
        k = ease_out(prog(t, t2 + 0.3, 0.9))
        gap = 20 + 200 * k
        shake = math.sin(t * 40) * 5 * (1 - k)
        F.put(bar_magnet(300, 96, "N"), cx - 150 - gap / 2 + shake, y)
        F.put(bar_magnet(300, 96, "S"), cx + 150 + gap / 2 - shake, y)
        if t > t2 + 0.5:
            pop(F, label("ILS SE REPOUSSENT !", 52, "#e03131"), cx, y + 140, t, t2 + 0.5)
            for s in (-1, 1):
                F.put(_arrow(s), cx + s * (gap / 2 + 345), y)


@lru_cache(None)
def _arrow(sx):
    p = Pen(90, 60)
    if sx > 0:
        p.poly([(5, 20), (55, 20), (55, 5), (85, 30), (55, 55), (55, 40), (5, 40)], "#ffd43b", OL, 3)
    else:
        p.poly([(85, 20), (35, 20), (35, 5), (5, 30), (35, 55), (35, 40), (85, 40)], "#ffd43b", OL, 3)
    return p.done()


d4 = talk2("LE NORD ET LE SUD", [
    ("bricole", "Regarde bien mes pieds… euh, mes bouts ! Chaque aimant a deux bouts différents : le pôle nord et le pôle sud."),
    ("aime", "Chez moi, le pôle nord est à gauche, et le pôle sud à droite. Les aimants droits aussi en ont deux !"),
    ("bricole", "Si on approche un pôle nord d'un pôle sud… Clac ! Ils s'attirent et se collent !"),
    ("aime", "Le nord et le sud sont de très bons amis !"),
    ("bricole", "Mais si on approche deux pôles pareils, deux nords ou deux suds… ils se repoussent ! Impossible de les coller."),
    ("mini", "Tu peux essayer avec deux aimants : tu sentiras une force qui pousse, comme un coussin invisible !"),
    ("mini", "Et reste bien jusqu'au bout : tout à l'heure, on fabrique une boussole… et il y aura un petit quiz !"),
], lambda: bg_lab(1), {
    "aime": who("aime", x=330, y=1010, sc=0.75),
    "bricole": who("bricole", x=700, y=1010, sc=0.7, flip=True),
}, extras=poles_fx, lab_bg="#7048e8", mini_pos=(W - 160, H - 140))


# ---- 6. expérience 2 : le trombone qui grimpe (matériel + étapes)
def exp2_actor_clean(world, S, t, shift):
    """Version sans doublon : on dessine un seul trombone, à la bonne place."""
    if t < S.cue(1) - 0.2:
        return
    pop(world, glass(420), 760, 800, t, S.cue(1) - 0.2, anchor="b")
    if t < S.cue(2) - 0.2:
        return
    k3 = ease_in_out(prog(t, S.cue(3) + 0.3, 1.2)) if t > S.cue(3) - 0.2 else 0
    k4 = 0.73 * ease_in_out(prog(t, S.cue(4) + 0.3, 2.5)) if t > S.cue(4) - 0.2 else 0
    kk = back_out(prog(t, S.cue(2) - 0.2, 0.5), 2.2)
    cx = 760 + 120 * k3
    cy = 760 - 300 * k4
    world.put(obj("trombone", 90), cx, cy, sc=max(0.05, kk), rot=80 + 10 * k3)
    if t > S.cue(3) - 0.2:
        mk = back_out(prog(t, S.cue(3) - 0.2, 0.5), 2.2)
        world.put(small_magnet(150), 1100 - 125 * k3, 740 - 300 * k4, sc=max(0.05, mk), rot=-90)


e2 = topic2("EXPÉRIENCE 2 : LE TROMBONE GRIMPEUR", [
    "Deuxième expérience : le trombone grimpeur ! Une force invisible peut-elle traverser l'eau et le verre ?",
    "Il te faut un verre en plastique rempli d'eau,",
    "un trombone, que tu fais tomber au fond du verre,",
    "et ton aimant. Avec un adulte, colle l'aimant contre l'extérieur du verre, tout près du trombone…",
    "puis fais glisser l'aimant tout doucement vers le haut. Regarde : le trombone grimpe avec lui !",
], lambda: bg_lab(0), exp2_actor_clean, lab_bg="#1098ad", chips_x=1500, chips_y0=300,
    chip_items=[(1, "1 verre d'eau", "#1098ad"), (2, "1 trombone", "#868e96"), (3, "1 aimant", "#e03131")])


# ---- 7. explication 2
def through_fx(F, S, t):
    k = 0.73 * (0.5 + 0.5 * math.sin(t * 0.9))
    gx, gy = 1250, 800
    F.put(glass(420), gx, gy, anchor="b")
    F.put(obj("trombone", 90), gx + 120, 755 - 300 * k, rot=90)
    F.put(small_magnet(150), gx + 215, 740 - 300 * k, rot=-90)


d5 = talk2("À TRAVERS L'EAU ET LE VERRE !", [
    ("bricole", "Incroyable ! Le trombone monte tout seul dans l'eau !"),
    ("aime", "Pas tout seul : c'est moi qui le tire ! Ma force magnétique traverse le verre, et elle traverse aussi l'eau."),
    ("mini", "Et elle traverse d'autres choses ?"),
    ("aime", "Oui ! Une feuille de papier, ou un carton pas trop épais. Pose un trombone sur un carton, bouge l'aimant en dessous…"),
    ("bricole", "… et le trombone se promène comme par magie ! Tu peux même dessiner une route sur le carton, et faire une course !"),
    ("aime", "Mais plus on s'éloigne, plus ma force devient faible. De loin, je n'attire plus rien."),
], lambda: bg_lab(0), {
    "aime": who("aime", x=330, y=1010, sc=0.72),
    "bricole": who("bricole", x=690, y=1010, sc=0.68, flip=True),
}, extras=through_fx, lab_bg="#1098ad", chips_x=1300, chips_y0=250,
    chip_items=[(1, "Ça traverse le verre et l'eau", "#1098ad"), (3, "… le papier, le carton", "#f08c00")],
    mini_pos=(W - 150, H - 130))


# ---- 8. la Terre, aimant géant
def earth_actor(world, S, t, shift):
    cx, cy = 720 - 260 * shift, 560
    if t > S.cue(1) - 0.3:
        k = ease_out(prog(t, S.cue(1) - 0.3, 1.0))
        world.put(field_lines(), cx, cy, sc=max(0.05, 0.4 + 0.6 * k), alpha=k)
    sx, sy, rot, hop = dance_params(S, t, 0.3)
    world.put(art.earth(440), cx, cy - hop * 0.3, rot=(t * 4) % 360 * 0 + rot * 0.3)
    if t > S.cue(0):
        pop(world, label("NORD", 46, RED), cx, cy - 290, t, S.cue(1))
        pop(world, label("SUD", 46, BLUE), cx, cy + 290, t, S.cue(1) + 0.3)
    if t > S.cue(3) - 0.2:
        wob = 40 * math.exp(-(t - S.cue(3)) * 0.8) * math.sin((t - S.cue(3)) * 5)
        pop(world, compass(240, int(wob)), cx + 450, cy + 220, t, S.cue(3) - 0.2)


e3 = topic2("LA TERRE, UN AIMANT GÉANT", [
    "Maintenant, un grand secret : notre planète, la Terre, est comme un aimant géant !",
    "Tout au fond de la Terre, il y a du fer brûlant qui bouge. Il crée une force magnétique tout autour de la planète, avec un pôle nord et un pôle sud.",
    "On ne la sent pas… mais elle est partout autour de toi !",
    "Une boussole, c'est une petite aiguille aimantée. Elle tourne, tourne… puis elle montre toujours le nord !",
    "Et certains animaux sentent cette force, eux aussi. Allons leur rendre visite !",
], bg_space, earth_actor, lab_bg="#3b5bdb", chips_x=1450, chips_y0=330,
    chip_items=[(1, "Du fer au centre de la Terre", "#e8590c"), (3, "La boussole montre le nord", "#e03131")])


# ---- 9. Nacre la tortue de mer
d6 = talk2("NACRE LA TORTUE DE MER", [
    ("nacre", "Bonjour les enfants… Je suis Nacre… la tortue de mer. Je nage, tranquillement, dans le grand océan."),
    ("mini", "Bonjour Nacre ! On dit que tu as une carte invisible dans la tête. C'est vrai ?"),
    ("nacre", "Presque ! Je suis née sur une plage, et toute petite, je suis partie dans la mer. J'ai nagé pendant des années, très, très loin."),
    ("nacre", "Et quand je suis grande, je reviens pondre mes œufs près de la plage où je suis née !"),
    ("mini", "Mais comment tu retrouves le chemin, au milieu de l'océan ?"),
    ("nacre", "Je sens la force magnétique de la Terre ! Elle est un peu différente à chaque endroit. C'est comme une carte invisible."),
], bg_ocean, {"nacre": who("nacre", x=560, y=1000, sc=0.85)}, extras=ocean_fx, lab_bg="#2b8a3e",
    chips_x=1400, chips_y0=330,
    chip_items=[(2, "Des années à nager", "#1c7ed6"), (3, "Retour à sa plage !", "#f08c00"),
                (5, "Une carte invisible", "#2b8a3e")])

# ---- 10. Pipo le rouge-gorge
d7 = talk2("PIPO LE ROUGE-GORGE", [
    ("pipo", "Cui cui ! Et moi, je suis Pipo, le rouge-gorge ! Regarde ma belle tache orange."),
    ("mini", "Bonjour Pipo ! Toi aussi, tu sens la force de la Terre ?"),
    ("pipo", "Oui ! Certains rouges-gorges font de longs voyages, au printemps et à l'automne. Et souvent, ils volent la nuit !"),
    ("pipo", "Pour ne pas se perdre, ils sentent la force magnétique de la Terre. Les scientifiques pensent que nous la sentons grâce à nos yeux !"),
    ("nacre", "Nous avons… une boussole… dans le corps !"),
    ("pipo", "Et toi, mon ami, tu vas fabriquer la tienne. À l'atelier !"),
], bg_forest, {
    "pipo": who("pipo", x=600, y=700, sc=0.75),
    "nacre": who("nacre", x=1000, y=1040, sc=0.45, flip=True, enter=("c4", 2300, 1.6)),
}, extras=forest_fx, lab_bg="#e8590c", chips_x=1420, chips_y0=330,
    chip_items=[(2, "De longs voyages", "#e8590c"), (3, "Une boussole dans les yeux ?", "#7048e8")])


# ---- 11. expérience 3 : la boussole
def exp3_actor(world, S, t, shift):
    # étape 1 : l'aimant frotte le trombone déplié, toujours dans le même sens
    if S.cue(0) + 3.0 < t < S.cue(2) - 0.2:
        pop(world, _needle(), 820, 600, t, S.cue(0) + 3.0)
    if S.cue(2) - 0.2 < t < S.cue(3) - 0.3:
        ph = ((t - S.cue(2)) * 1.4) % 1
        world.put(_needle(), 820, 600)
        world.put(small_magnet(130), 660 + 320 * ph, 520, alpha=clamp(1.5 - abs(ph - 0.5) * 2.4))
        pop(world, _arrow(1), 820, 680, t, S.cue(2))
    if t > S.cue(3) - 0.3:
        pop(world, bowl(560), 880, 620, t, S.cue(3) - 0.3)
        if t > S.cue(4) - 0.3:
            bob = 4 * math.sin(t * 2)
            pop(world, cap_needle(3), 880, 548 + bob, t, S.cue(4) - 0.3)


@lru_cache(None)
def _needle():
    p = Pen(360, 40)
    p.line([(20, 20), (340, 20)], "#868e96", 10)
    p.circ(340, 20, 10, RED, OL, 2)
    return p.done()


e4 = topic2("EXPÉRIENCE 3 : TA BOUSSOLE", [
    "Troisième expérience : on fabrique une boussole ! Il te faut un trombone, que l'adulte déplie pour en faire un petit bâton bien droit.",
    "Frotte le trombone avec ton aimant, environ trente fois…",
    "toujours dans le même sens, comme si tu caressais un chat ! Le trombone devient un petit aimant.",
    "Remplis un bol d'eau…",
    "et pose dessus un bouchon de bouteille en plastique, à l'envers, pour qu'il flotte. Puis pose le trombone sur le bouchon, tout doucement.",
], lambda: bg_lab(1), exp3_actor, lab_bg="#e8590c", chips_x=1500, chips_y0=300,
    chip_items=[(0, "1 trombone déplié", "#868e96"), (1, "30 fois, même sens", "#e03131"), (3, "1 bol d'eau", "#1c7ed6"),
                (4, "1 bouchon qui flotte", "#2b8a3e")])


# ---- 12. résultat 3
def result3_fx(F, S, t):
    bx, by = 1260, 620
    F.put(bowl(560), bx, by)
    t1 = S.cue(1)
    ang = 0
    if t < t1:
        ang = 12 + 3 * math.sin(t * 1.5)
    else:
        u = t - t1
        ang = 9 * math.exp(-u * 0.7) * math.cos(u * 3.2)
    F.put(cap_needle(int(round(ang)) % 36), bx, by - 72 + 4 * math.sin(t * 2))
    if t > t1 + 2.0:
        pop(F, label("N", 50, RED), bx + 230, by - 90, t, t1 + 2.0)
        pop(F, label("S", 50, BLUE), bx - 230, by - 90, t, t1 + 2.2)
    if t > S.cue(3) - 0.2:
        pop(F, compass(200, 90), bx, by + 290, t, S.cue(3) - 0.2)


d8 = talk2("ELLE MONTRE LE NORD !", [
    ("bricole", "Regardez ! Le trombone tourne doucement sur l'eau…"),
    ("pipo", "Et il s'arrête ! Il montre toujours la même direction : le nord et le sud !"),
    ("aime", "Bravo ! Le trombone est devenu un petit aimant. Et comme la Terre est un aimant géant, elle le fait tourner vers le nord."),
    ("mini", "Pour vérifier, tu peux comparer avec une vraie boussole, ou avec la boussole d'un téléphone, avec l'adulte."),
    ("bricole", "Il y a environ mille ans, des marins chinois utilisaient déjà une aiguille aimantée pour trouver leur chemin en mer !"),
    ("pipo", "Comme moi dans le ciel ! Cui cui !"),
], lambda: bg_lab(1), {
    "bricole": who("bricole", x=300, y=1010, sc=0.66),
    "pipo": who("pipo", x=640, y=1010, sc=0.5, flip=True),
    "aime": who("aime", x=1760, y=740, sc=0.4),
}, extras=result3_fx, lab_bg="#e8590c", mini_pos=(W - 150, 190),
    fact=(4, "Il y a environ mille ans, des marins chinois utilisaient déjà une aiguille aimantée pour s'orienter en mer."),
    fact_cx=1100)


# ---- 13. récap
d9 = talk2("RÉCAPITULONS !", [
    ("mini", "Récapitulons avec tous nos amis !"),
    ("aime", "Un aimant attire le fer. Le bois, le papier, le plastique et l'aluminium : non !"),
    ("bricole", "Nord et sud s'attirent. Deux pôles pareils se repoussent !"),
    ("aime", "Ma force traverse l'eau, le verre et le carton."),
    ("nacre", "La Terre… est un aimant géant !"),
    ("pipo", "Et une boussole montre toujours le nord !"),
    ("mini", "Bravo ! Maintenant… place au quiz !"),
], lambda: bg_lab(0), {
    "aime": who("aime", x=300, y=1010, sc=0.55),
    "bricole": who("bricole", x=680, y=1010, sc=0.55),
    "nacre": who("nacre", x=1100, y=1010, sc=0.48),
    "pipo": who("pipo", x=1500, y=1010, sc=0.48),
}, lab_bg="#2b8a3e", mini_pos=(W - 150, 330))

# ---- quiz
q1 = quiz2(1, "Quel objet colle à un aimant ?", ["Un trombone", "Une gomme", "Une cuillère en bois"], 0, [
    "Question numéro un ! Quel objet colle à un aimant ? Un trombone, une gomme, ou une cuillère en bois ?",
    "Le trombone ! Parce qu'il contient du fer.",
])
q2 = quiz2(2, "Deux pôles nord face à face…", ["Se collent", "Se repoussent", "Chantent"], 1, [
    "Question numéro deux ! Deux pôles nord face à face… se collent, se repoussent, ou chantent une chanson ?",
    "Ils se repoussent ! Deux pôles pareils ne veulent pas se coller.",
])
q3 = quiz2(3, "Que montre toujours une boussole ?", ["Le nord", "La plage", "Le frigo"], 0, [
    "Dernière question ! Que montre toujours une boussole ? Le nord, la plage, ou le frigo ?",
    "Le nord ! Grâce à l'aimant géant qu'est notre Terre.",
])

s_out = outro2([
    "Bravo, petit scientifique ! Tu sais maintenant comment marchent les aimants.",
    "Avec un adulte, cherche dans ta maison ce qui colle à un aimant… et fabrique ta boussole, comme Aimé, Bricole, Nacre et Pipo !",
    "À très vite sur MiniWonder pour une nouvelle expérience !",
], lambda: bg_lab(0), parade=[(lambda b: aimant(b), 0.42), (lambda b: souris(b), 0.42), (lambda b: tortue(b), 0.36),
                              (lambda b: rougegorge(b), 0.45)])

SCENES = [s_intro, d1, e1, d2, d3, d4, e2, d5, e3, d6, d7, e4, d8, d9, q1, q2, q3, s_out]

STYLE = 1  # len(published.videos) % 4
NAME = "MiniWonder_06_Les_aimants"
OUT = "/home/claude/mw/out/aimants"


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
