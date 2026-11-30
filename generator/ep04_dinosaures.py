"""Épisode 4 (grand-quiz) : Les dinosaures — 10 questions, et les dinosaures répondent eux-mêmes !"""
import math, random
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFilter
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell

OL = "#3a2e2a"
N_Q = 10

# ================================================================ décors : le monde des dinosaures
PREHISTO = [
    # ciel haut, ciel bas, montagnes, colline loin, colline près, sol
    ("#8fd3ff", "#fff3c4", "#b9a7d9", "#9bd88a", "#74c365", "#5fae55"),   # matin
    ("#74c0fc", "#d3f9d8", "#a5b4d6", "#8fd18a", "#66b85a", "#4f9e48"),   # plein jour
    ("#ffb38a", "#ffe8a3", "#c99bb0", "#b5d77a", "#8fbf5a", "#77a84a"),   # coucher de soleil
    ("#63e6be", "#e6fcf5", "#8fb9b0", "#7ccf8c", "#4fb06a", "#3d9a5a"),   # jungle
    ("#b197fc", "#ffdeeb", "#c3a6d6", "#a9d98f", "#7cc06c", "#64a85a"),   # lavande
]


def fern(p, x, y, s=1.0, col="#2f9e44", flip=False):
    """Fougère : un éventail de frondes."""
    for i in range(7):
        a = math.radians(-160 + i * 23)
        L = (90 + 30 * math.sin(i * 1.7)) * s
        x1, y1 = x + L * math.cos(a), y + L * math.sin(a) * 1.1
        mid = ((x + x1) / 2 + (8 * s if i < 3 else -8 * s), (y + y1) / 2 - 18 * s)
        pts = bezier((x, y), mid, (x1, y1), n=14)
        p.stroke(pts, col, 16 * s, 4 * s)
        for k in range(3, 13, 2):
            px, py = pts[k]
            p.ell(px, py, 10 * s, 5 * s, col)


def cycad(p, x, y, s=1.0, trunk="#a0703c", leaf="#37b24d"):
    """Petit palmier préhistorique (cycas)."""
    p.rect(x - 20 * s, y - 190 * s, x + 20 * s, y, 14 * s, trunk, OL, 3)
    for k in range(5):
        yy = y - 30 * s - k * 34 * s
        p.arc(x, yy, 20 * s, 8 * s, 0, 180, "#8a5a2b", 3)
    top = (x, y - 195 * s)
    for i in range(9):
        a = math.radians(-180 + i * 22.5)
        L = 150 * s
        end = (top[0] + L * math.cos(a), top[1] + L * math.sin(a) * 0.75 + 40 * s)
        mid = (top[0] + L * 0.55 * math.cos(a), top[1] + L * 0.55 * math.sin(a) * 0.75 - 22 * s)
        p.stroke(bezier(top, mid, end, n=14), leaf, 26 * s, 6 * s, OL, 2)


@lru_cache(None)
def bg_prehisto(v=0, lake=False):
    sk1, sk2, mt, h1, h2, gr = PREHISTO[v % len(PREHISTO)]
    img = to_img(vgrad(sk1, sk2))
    if v != 2:
        img.alpha_composite(art.sun(230, face=False), (1560 if v % 2 == 0 else 120, 50))
    else:
        img.alpha_composite(art.sun(300, face=False), (820, 330))
    p = Pen(W, H, 2)
    # montagnes lointaines + petit volcan endormi qui fume doucement
    vx = 1350 if v % 2 == 0 else 520
    hills(p, 560, 70, mt, 11 + v, 0.6)
    p.poly([(vx - 330, 640), (vx - 70, 330), (vx + 70, 330), (vx + 330, 640)], "#a68bb8" if v != 3 else "#7fa39a")
    p.poly([(vx - 70, 330), (vx + 70, 330), (vx + 40, 390), (vx, 370), (vx - 45, 395)], "#8a6f9e" if v != 3 else "#628a80")
    for i, (dx, dy, r) in enumerate(((0, -40, 38), (30, -95, 50), (-10, -160, 62), (40, -230, 70))):
        p.circ(vx + dx, 330 + dy, r, (255, 255, 255, 150 - i * 25))
    hills(p, 650, 45, h1, 21 + v, 0.8)
    if lake:
        p.ell(W * 0.52, 790, 620, 70, "#4dabf7")
        p.ell(W * 0.52, 780, 560, 45, "#74c0fc")
        for k in range(5):
            p.arc(W * 0.4 + k * 120, 790, 30, 6, 200, 340, (255, 255, 255, 180), 4)
    hills(p, 760 if not lake else 830, 30, h2, 31 + v, 1.2)
    p.rect(0, 900, W, H, 0, gr)
    hills(p, 880, 18, gr, 41 + v, 1.6)
    rnd = random.Random(70 + v)
    # cailloux et touffes
    for _ in range(26):
        x, y = rnd.uniform(0, W), rnd.uniform(930, H - 10)
        if rnd.random() < 0.35:
            p.ell(x, y, rnd.uniform(14, 26), rnd.uniform(8, 14), "#b8a58f", OL, 2)
        else:
            for k in range(4):
                p.line([(x + k * 7, y), (x + k * 7 + rnd.uniform(-6, 6), y - rnd.uniform(14, 28))], "#2f8a3e", 4)
    img.alpha_composite(p.done())
    # plantes de premier plan (sur les côtés, pour laisser la place aux personnages)
    q = Pen(W, H, 2)
    spots = [(70, 860, 1.05), (1840, 880, 1.15)] if v % 2 == 0 else [(1860, 850, 1.0), (60, 900, 1.2)]
    for x, y, s in spots:
        cycad(q, x, y, s)
    for x, y, s in ((210, 960, 0.9), (1700, 990, 1.0), (930, 1060, 0.7), (40, 1070, 1.1)):
        fern(q, x, y, s, "#2b8a3e" if v != 4 else "#37b24d")
    img.alpha_composite(q.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_fouille():
    """Chantier de fouilles : falaise de roche avec un squelette fossile."""
    img = to_img(vgrad("#9ad7ff", "#fff0d1"))
    img.alpha_composite(art.sun(220, face=False), (1250, 30))
    p = Pen(W, H, 2)
    hills(p, 380, 60, "#e3b778", 5, 0.5)
    # couches de roche
    for i, c in enumerate(["#d9a35f", "#c98f4d", "#e0b072", "#b87d40"]):
        hills(p, 470 + i * 110, 16, c, 50 + i, 0.9)
    p.rect(0, 900, W, H, 0, "#c48a4a")
    # squelette fossile (vu de côté), dans la roche
    bone = "#fff6e0"
    cx, cy = 980, 640
    spine = [(cx - 420 + k * 40, cy - 40 * math.sin((k / 18) * math.pi) - 20) for k in range(20)]
    for k, (x, y) in enumerate(spine):
        p.circ(x, y, 15 - abs(k - 9) * 0.5, bone, "#a5753f", 3)
    for k in range(6, 13):
        x, y = spine[k]
        p.arc(x + 10, y + 70, 28, 72, 200, 340, bone, 9)
    for k in (8, 13):   # pattes
        x, y = spine[k]
        p.stroke([(x, y + 20), (x + 15, y + 120), (x - 5, y + 210)], bone, 20, 16, "#a5753f", 3)
    hx, hy = spine[-1]
    p.ell(hx + 70, hy - 10, 85, 52, bone, "#a5753f", 3)
    p.circ(hx + 85, hy - 22, 16, "#c48a4a")
    for k in range(4):
        p.rect(hx + 95 + k * 14, hy + 22, hx + 103 + k * 14, hy + 38, 3, bone)
    # outils du paléontologue : pinceau et petite pelle
    p.stroke([(520, 1010), (650, 950)], "#b5651d", 14, 14, OL, 3)
    p.rect(650, 925, 700, 975, 10, "#ffd43b", OL, 3)
    p.stroke([(1320, 1030), (1430, 960)], "#868e96", 12, 12, OL, 3)
    p.ell(1450, 950, 34, 22, "#adb5bd", OL, 3)
    rnd = random.Random(3)
    for _ in range(40):
        x, y = rnd.uniform(0, W), rnd.uniform(920, H)
        p.ell(x, y, rnd.uniform(8, 20), rnd.uniform(5, 10), "#a8743d")
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ personnages : les dinosaures
@lru_cache(None)
def trex(blink=False, mouth_state="smile"):
    """Titus le tyrannosaure (gentil !)."""
    p = Pen(640, 600)
    g, gd, belly = "#69c45a", "#4fa646", "#e3f7b0"
    p.stroke(bezier((250, 400), (150, 420), (80, 380), (12, 300), 40), g, 92, 16, OL, 5)
    p.rect(215, 420, 290, 585, 32, gd, OL, 5)
    for k in range(3):
        p.circ(228 + k * 24, 578, 9, "#fff3d6", OL, 2)
    p.ell(300, 370, 150, 125, g, OL, 5)
    for k, (x, y) in enumerate(((190, 270), (240, 248), (295, 245), (350, 256))):
        p.poly([(x - 22, y + 14), (x, y - 26), (x + 22, y + 14)], "#ffa94d", OL, 3)
    p.ell(345, 410, 95, 85, belly)
    for x, y, r in ((215, 330, 18), (255, 300, 12), (190, 380, 11)):
        p.circ(x, y, r, gd)
    p.rect(300, 430, 380, 590, 34, g, OL, 5)
    for k in range(3):
        p.circ(318 + k * 24, 582, 9, "#fff3d6", OL, 2)
    # tête
    p.ell(440, 205, 150, 112, g, OL, 5)
    p.ell(470, 250, 110, 55, belly)
    for x, y, r in ((380, 135, 14), (420, 112, 10)):
        p.circ(x, y, r, gd)
    p.circ(560, 175, 7, OL)
    eye(p, 420, 170, 22, closed=blink)
    eye(p, 488, 168, 20, closed=blink)
    cheek(p, 532, 225, 18)
    cheek(p, 385, 228, 16)
    art.mouth(p, 470, 262, 30, mouth_state)
    # tout petits bras
    for (x, y) in ((405, 380), (430, 395)):
        p.stroke([(x, y), (x + 40, y + 18)], g, 20, 16, OL, 4)
        p.circ(x + 46, y + 14, 6, "#fff3d6", OL, 2)
        p.circ(x + 46, y + 28, 6, "#fff3d6", OL, 2)
    return p.done()


@lru_cache(None)
def diplo(blink=False, mouth_state="smile"):
    """Dina la diplodocus (long cou)."""
    p = Pen(760, 700)
    c, cd, belly = "#9775fa", "#7c5ce0", "#e5dbff"
    p.stroke(bezier((150, 500), (80, 520), (40, 470), (4, 380), 40), c, 70, 8, OL, 5)
    for x in (170, 250):
        p.rect(x, 520, x + 62, 690, 28, cd, OL, 5)
    p.ell(310, 500, 200, 115, c, OL, 5)
    p.stroke(bezier((420, 470), (520, 420), (560, 260), (590, 120), 40), c, 92, 62, OL, 5)
    p.ell(330, 545, 140, 55, belly)
    for x, y, r in ((230, 450, 20), (300, 425, 15), (370, 440, 18), (260, 495, 12)):
        p.circ(x, y, r, cd)
    for x in (360, 440):
        p.rect(x, 525, x + 64, 692, 28, c, OL, 5)
        for k in range(3):
            p.circ(374 + (x - 360) + k * 18, 684, 7, "#f3f0ff", OL, 2)
    # tête
    p.ell(625, 105, 98, 66, c, OL, 5)
    p.stroke(bezier((563, 135), (575, 160), (590, 170), (600, 172), 10), c, 50, 50)
    eye(p, 600, 85, 17, closed=blink)
    eye(p, 650, 82, 15, closed=blink)
    cheek(p, 690, 115, 13)
    p.circ(708, 82, 5, OL)
    art.mouth(p, 660, 128, 20, mouth_state)
    return p.done()


@lru_cache(None)
def trice(blink=False, mouth_state="smile"):
    """Tricot le tricératops (3 cornes)."""
    p = Pen(700, 540)
    c, cd, fr = "#ff922b", "#e8590c", "#ffd8a8"
    p.stroke(bezier((140, 340), (80, 360), (40, 340), (10, 300), 30), c, 60, 10, OL, 5)
    for x in (130, 215):
        p.rect(x, 350, x + 66, 525, 28, cd, OL, 5)
    p.ell(270, 330, 200, 130, c, OL, 5)
    for x, y, r in ((170, 280, 18), (240, 250, 14), (300, 290, 20), (200, 350, 12)):
        p.circ(x, y, r, cd)
    for x in (300, 385):
        p.rect(x, 360, x + 68, 528, 28, c, OL, 5)
        for k in range(3):
            p.circ(316 + (x - 300) + k * 18, 520, 7, "#fff4e6", OL, 2)
    # collerette
    hx, hy = 500, 250
    for i in range(11):
        a = math.radians(-200 + i * 22)
        p.circ(hx - 25 + 150 * math.cos(a), hy - 10 + 150 * math.sin(a), 26, "#fab005", OL, 4)
    p.circ(hx - 25, hy - 10, 150, fr, OL, 5)
    for i in range(7):
        a = math.radians(-190 + i * 26)
        p.circ(hx - 25 + 115 * math.cos(a), hy - 10 + 115 * math.sin(a), 13, "#ffa94d")
    # cornes (au-dessus des yeux + sur le nez)
    for bx, by, tx, ty in ((470, 170, 500, 50), (545, 175, 600, 62)):
        p.poly([(bx - 20, by), (tx, ty), (bx + 20, by + 6)], "#fff4e6", OL, 4)
    # visage
    p.ell(520, 265, 110, 92, c, OL, 5)
    p.poly([(600, 230), (650, 200), (628, 250)], "#fff4e6", OL, 4)
    p.poly([(600, 280), (668, 300), (606, 325)], "#ffd8a8", OL, 4)
    eye(p, 485, 240, 20, closed=blink)
    eye(p, 555, 238, 18, closed=blink)
    cheek(p, 462, 290, 15)
    cheek(p, 590, 282, 13)
    art.mouth(p, 530, 305, 24, mouth_state)
    return p.done()


@lru_cache(None)
def stego(blink=False, mouth_state="smile"):
    """Stella la stégosaure (plaques + pointes)."""
    p = Pen(760, 520)
    c, cd, pl = "#20c997", "#12b886", "#ff8787"
    # plaques derrière le dos
    for i in range(7):
        a = math.radians(200 + i * 22)
        x, y = 330 + 215 * math.cos(a), 330 + 150 * math.sin(a)
        s = 62 - abs(i - 3) * 9
        ang = math.atan2(y - 360, x - 330)
        tx, ty = x + s * 1.4 * math.cos(ang), y + s * 1.4 * math.sin(ang)
        nx, ny = -math.sin(ang) * s * 0.6, math.cos(ang) * s * 0.6
        p.poly([(x + nx, y + ny), ((x + tx) / 2 + nx * 1.2, (y + ty) / 2 + ny * 1.2), (tx, ty),
                ((x + tx) / 2 - nx * 1.2, (y + ty) / 2 - ny * 1.2), (x - nx, y - ny)], pl, OL, 4)
    # queue à pointes
    tail = bezier((160, 360), (90, 380), (50, 340), (12, 290), 30)
    for k in (18, 24, 29):
        x, y = tail[k]
        p.poly([(x - 10, y), (x - 26, y - 64), (x + 8, y - 6)], "#fff4e6", OL, 3)
    p.stroke(tail, c, 64, 14, OL, 5)
    for x in (165, 245):
        p.rect(x, 360, x + 64, 510, 28, cd, OL, 5)
    p.ell(330, 340, 215, 120, c, OL, 5)
    p.ell(360, 395, 150, 50, "#c3fae8")
    for x, y, r in ((230, 300, 16), (320, 280, 20), (420, 300, 14), (280, 340, 11)):
        p.circ(x, y, r, cd)
    for x in (380, 460):
        p.rect(x, 370, x + 64, 512, 28, c, OL, 5)
        for k in range(3):
            p.circ(395 + (x - 380) + k * 17, 505, 7, "#e6fcf5", OL, 2)
    # petite tête
    p.stroke(bezier((520, 340), (570, 345), (590, 360), (610, 370), 20), c, 70, 60, OL, 5)
    p.ell(640, 365, 90, 62, c, OL, 5)
    eye(p, 625, 340, 16, closed=blink)
    eye(p, 678, 340, 14, closed=blink)
    cheek(p, 700, 375, 12)
    p.circ(722, 352, 5, OL)
    art.mouth(p, 670, 390, 19, mouth_state)
    return p.done()


@lru_cache(None)
def ptero(blink=False, mouth_state="smile", flap=0):
    """Ptéro le ptéranodon (reptile volant, pas un dinosaure)."""
    p = Pen(720, 460)
    c, cd, mem = "#fab005", "#e67700", "#ffe066"
    wy = [0, -60, 40][flap]
    for side in (-1, 1):
        tip = (360 + side * 345, 150 + wy)
        p.poly([(360 + side * 30, 230), tip, (360 + side * 150, 300), (360 + side * 40, 300)], mem, OL, 5)
        p.stroke([(360 + side * 30, 225), (360 + side * 180, 175 + wy * 0.5), tip], cd, 16, 8)
    p.ell(360, 270, 62, 85, c, OL, 5)
    p.ell(360, 295, 38, 52, "#fff3bf")
    for side in (-1, 1):
        p.stroke([(360 + side * 25, 345), (360 + side * 35, 395)], cd, 12, 10, OL, 3)
    # tête avec crête et long bec
    hx, hy = 375, 160
    p.poly([(hx - 30, hy - 20), (hx - 160, hy - 85), (hx - 10, hy - 55)], cd, OL, 4)
    p.circ(hx, hy, 62, c, OL, 5)
    if mouth_state == "open":
        p.poly([(hx + 40, hy - 5), (hx + 210, hy + 5), (hx + 45, hy + 18)], "#ff922b", OL, 4)
        p.poly([(hx + 40, hy + 30), (hx + 180, hy + 55), (hx + 35, hy + 45)], "#ff922b", OL, 4)
        p.poly([(hx + 45, hy + 18), (hx + 120, hy + 30), (hx + 40, hy + 32)], "#6b2333")
    else:
        p.poly([(hx + 40, hy), (hx + 210, hy + 22), (hx + 40, hy + 38)], "#ff922b", OL, 4)
        p.line([(hx + 45, hy + 20), (hx + 150, hy + 22)], OL, 3)
    eye(p, hx - 10, hy - 12, 17, closed=blink)
    eye(p, hx + 28, hy - 14, 15, closed=blink)
    cheek(p, hx + 20, hy + 30, 12)
    return p.done()


@lru_cache(None)
def bebe(blink=False, mouth_state="smile"):
    """Coquille, le bébé dinosaure qui sort de son œuf."""
    p = Pen(400, 470)
    c, belly = "#a9e34b", "#f4fce3"
    # corps et tête qui sortent de l'œuf
    p.ell(200, 270, 95, 105, c, OL, 5)
    p.ell(200, 300, 60, 60, belly)
    p.circ(200, 170, 98, c, OL, 5)
    for x, y, r in ((150, 105, 12), (245, 100, 9)):
        p.circ(x, y, r, "#82c91e")
    eye(p, 165, 165, 24, closed=blink)
    eye(p, 235, 165, 24, closed=blink)
    cheek(p, 130, 205, 15)
    cheek(p, 270, 205, 15)
    art.mouth(p, 200, 215, 22, mouth_state)
    for x in (140, 260):
        p.stroke([(x, 290), (x + (20 if x < 200 else -20), 320)], c, 22, 18, OL, 4)
    # bout de coquille sur la tête, comme un chapeau
    p.poly([(140, 92), (160, 62), (180, 82), (200, 55), (220, 80), (240, 60), (262, 92), (250, 105), (150, 105)],
           "#fff9db", OL, 4)
    # moitié basse de l'œuf, bord en zigzag
    zz = [(70 + k * 26, 330 if k % 2 == 0 else 300) for k in range(11)]
    egg = zz + [(340, 360), (330, 410), (290, 455), (200, 468), (110, 455), (70, 410), (60, 360)]
    p.poly(egg, "#fff9db", OL, 5)
    for x, y, r in ((120, 380, 14), (200, 420, 18), (280, 375, 12), (250, 440, 9)):
        p.circ(x, y, r, "#74c0fc")
    return p.done()


@lru_cache(None)
def poussin(blink=False, mouth_state="smile"):
    """Piou le poussin : un oiseau, donc un petit dinosaure d'aujourd'hui !"""
    p = Pen(340, 340)
    y0 = "#ffd43b"
    for x in (140, 200):
        p.stroke([(x, 280), (x, 320)], "#f76707", 9, 9)
        p.stroke([(x - 18, 325), (x, 318), (x + 18, 325)], "#f76707", 8, 8)
    p.ell(170, 200, 120, 112, y0, OL, 5)
    p.ell(70, 210, 30, 55, "#fab005", OL, 4)
    p.ell(270, 210, 30, 55, "#fab005", OL, 4)
    p.poly([(155, 90), (165, 55), (178, 88)], y0, OL, 4)
    eye(p, 135, 170, 18, closed=blink)
    eye(p, 205, 170, 18, closed=blink)
    cheek(p, 110, 210, 14)
    cheek(p, 230, 210, 14)
    if mouth_state == "open":
        p.poly([(150, 195), (190, 195), (170, 215)], "#f76707", OL, 3)
        p.poly([(155, 222), (185, 222), (170, 240)], "#f76707", OL, 3)
        p.poly([(158, 213), (182, 213), (180, 224), (160, 224)], "#6b2333")
    else:
        p.poly([(150, 198), (190, 198), (170, 228)], "#f76707", OL, 3)
    return p.done()


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


TREX, DIPLO, TRICE, STEGO, PTERO, BEBE, PIOU = map(F_, (trex, diplo, trice, stego, ptero, bebe, poussin))


@lru_cache(None)
def mini_ptero(frame):
    return ptero(False, "smile", frame).resize((150, 96), Image.LANCZOS)


def prehisto_fx(F, S, t):
    """Nuages qui passent, et un petit ptéranodon qui traverse le ciel de temps en temps."""
    drift_clouds(F, t, 3, 150, seed=4 + S.idx % 3, scale=0.6)
    per = 13.0
    k = ((t + S.idx * 3.7) % per) / 6.0
    if k < 1:
        x = W + 120 - k * (W + 240) if S.idx % 2 else -120 + k * (W + 240)
        y = 260 + 40 * math.sin(k * 7)
        F.put(mini_ptero(int(t * 6) % 3), x, y, flip=bool(S.idx % 2))


def fouille_fx(F, S, t):
    drift_clouds(F, t, 2, 120, seed=8, scale=0.55)


# ================================================================ scènes
def bgp(v, lake=False):
    return lambda: bg_prehisto(v, lake)


def intro_fx(F, S, t):
    prehisto_fx(F, S, t)
    # trois dinosaures dansent en bas de l'écran
    for i, (fn, x, sc, fl) in enumerate(((TRICE, 1000, 0.42, False), (DIPLO, 1500, 0.42, True), (STEGO, 1770, 0.36, True))):
        t0 = 1.4 + i * 0.4
        if t < t0:
            continue
        k = back_out(prog(t, t0, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, H - 30 - hop + (1 - k) * 300, sc, rot=rot, flip=fl, anchor="b", sx=sx, sy=sy)


s_intro = intro2("Le grand quiz des dinosaures", [
    "Coucou les explorateurs ! C'est Mini, et aujourd'hui, on remonte le temps… jusqu'à l'époque des dinosaures !",
    "Voici le grand quiz des dinosaures : dix questions ! Compte tes bonnes réponses sur tes doigts. Et à la fin, tu sauras si tu es un vrai paléontologue !",
    "Et devine quoi : après chaque question, ce sont les dinosaures eux-mêmes qui vont t'expliquer la réponse ! C'est parti !",
], bgp(0), title_cue=1, extras=intro_fx, title_ol="#2b8a3e")


def Q(n, question, options, good, ask, answer):
    return quiz2(n, question, options, good, [ask, answer], total=N_Q)


# ---- 1. dinosaures et humains
q1 = Q(1, "Les dinosaures et les humains ont-ils vécu en même temps ?", ["Oui", "Non", "Seulement le dimanche"], 1,
       "Question numéro un ! Les dinosaures et les humains ont-ils vécu en même temps ? Oui, non, ou seulement le dimanche ?",
       "La réponse est non ! Les dinosaures ont disparu bien avant l'arrivée des humains.")
e1 = talk2("IL Y A TRÈS LONGTEMPS", [
    ("mini", "Regarde qui arrive ! Bonjour, toi !"),
    ("trex", "Bonjour les enfants ! Je m'appelle Titus, et je suis un tyrannosaure. Mais n'ayez pas peur : moi, je suis un gentil !"),
    ("trex", "Les dinosaures ont vécu sur la Terre pendant très, très longtemps : plus de cent cinquante millions d'années !"),
    ("mini", "Et ils ont disparu quand, Titus ?"),
    ("trex", "Il y a environ soixante-six millions d'années. Les premiers humains sont arrivés bien plus tard. Alors aucun humain n'a jamais vu un dinosaure vivant !"),
], bgp(0), {
    "trex": dict(fn=TREX, x=560, y=1010, sc=0.95, voice="grave", name="Titus le tyrannosaure", tag="#2b8a3e"),
}, extras=prehisto_fx, lab_bg="#2b8a3e",
    chip_items=[(2, "+ de 150 millions d'années", "#2b8a3e"), (4, "Disparus : il y a 66 millions d'années", "#e8590c")],
    chips_x=1330)

# ---- 2. les œufs
q2 = Q(2, "Comment naissaient les bébés dinosaures ?", ["Dans un œuf", "Dans une fleur", "Dans un nuage"], 0,
       "Question numéro deux ! Comment naissaient les bébés dinosaures ? Dans un œuf, dans une fleur, ou dans un nuage ?",
       "Bravo ! Les bébés dinosaures sortaient d'un œuf, comme les poussins !")
e2 = talk2("LES ŒUFS DE DINOSAURE", [
    ("mini", "Oh ! Écoute… Crac, crac ! Quelque chose bouge dans cet œuf !"),
    ("bebe", "Coucou ! Je suis Coquille, un bébé dinosaure ! Je viens juste de sortir de mon œuf !"),
    ("bebe", "Tous les dinosaures naissaient dans un œuf. Les mamans pondaient souvent leurs œufs dans un nid, par terre."),
    ("mini", "Et certaines mamans s'occupaient de leurs petits !"),
    ("bebe", "Oui ! Il y a même un dinosaure qui s'appelle maïasaura. Son nom veut dire « bonne mère lézard », parce qu'on a trouvé ses nids pleins de bébés !"),
], bgp(1), {
    "bebe": dict(fn=BEBE, x=600, y=1000, sc=1.0, voice=(0.95, 1.38), name="Coquille le bébé dinosaure", tag="#66a80f"),
}, extras=prehisto_fx, lab_bg="#66a80f",
    chip_items=[(2, "Un œuf, dans un nid", "#66a80f"), (4, "Maïasaura = bonne mère", "#f06595")])

# ---- 3. le diplodocus
q3 = Q(3, "Que mangeait le diplodocus ?", ["De la viande", "Des plantes", "Des glaces"], 1,
       "Question numéro trois ! Que mangeait le diplodocus, le dinosaure au très long cou ? De la viande, des plantes, ou des glaces ?",
       "Ce sont les plantes ! Le diplodocus était herbivore.")
e3 = talk2("LE DIPLODOCUS", [
    ("mini", "Waouh… Il faut lever la tête très haut pour te voir !"),
    ("diplo", "Bonjour ! Je suis Dina, la diplodocus. Avec ma queue, je suis plus longue que deux autobus !"),
    ("diplo", "Je ne mange que des plantes : je suis herbivore. Mon long cou m'aide à attraper les feuilles sans même bouger mes pattes."),
    ("mini", "Et ta queue, elle sert à quoi ?"),
    ("diplo", "Elle est très longue et très fine, comme un grand fouet ! Elle m'aide aussi à garder l'équilibre avec mon long cou."),
], bgp(3, lake=True), {
    "diplo": dict(fn=DIPLO, x=520, y=1020, sc=1.08, voice="doux", name="Dina la diplodocus", tag="#7048e8"),
}, extras=prehisto_fx, lab_bg="#7048e8", chips_x=1350,
    chip_items=[(1, "Plus longue que 2 autobus", "#7048e8"), (2, "Herbivore : des plantes", "#2b8a3e")])

# ---- 4. le tricératops
q4 = Q(4, "Combien de cornes a le tricératops ?", ["Une", "Deux", "Trois"], 2,
       "Question numéro quatre ! Combien de cornes a le tricératops ? Une, deux, ou trois ?",
       "Trois cornes ! D'ailleurs, son nom veut dire « visage à trois cornes ».")
e4 = talk2("LE TRICÉRATOPS", [
    ("trice", "Salut ! Moi, c'est Tricot, le tricératops ! Compte mes cornes avec moi : une, deux… et trois !"),
    ("mini", "Et qu'est-ce que c'est, cette grande collerette autour de ta tête ?"),
    ("trice", "C'est ma collerette ! Elle est faite d'os. Elle protégeait peut-être mon cou… et en plus, je trouve qu'elle me va très bien !"),
    ("trice", "Et j'ai un bec, comme un perroquet, pour couper les plantes. Car moi aussi, je suis herbivore !"),
    ("mini", "Tu es très élégant, Tricot !"),
], bgp(2), {
    "trice": dict(fn=TRICE, x=560, y=1010, sc=0.98, voice="moyen", name="Tricot le tricératops", tag="#e8590c"),
}, extras=prehisto_fx, lab_bg="#e8590c",
    chip_items=[(0, "3 cornes", "#e8590c"), (2, "Une collerette en os", "#f08c00"), (3, "Un bec pour les plantes", "#2b8a3e")])

# ---- 5. le stégosaure
q5 = Q(5, "Qu'a le stégosaure sur son dos ?", ["Des plaques", "Des ailes", "Une maison"], 0,
       "Question numéro cinq ! Qu'est-ce que le stégosaure a sur son dos ? Des plaques, des ailes, ou une maison ?",
       "Des plaques ! Une belle rangée de grandes plaques, tout le long du dos.")
e5 = talk2("LE STÉGOSAURE", [
    ("stego", "Bonjour ! Je suis Stella, la stégosaure. Admire mes grandes plaques sur le dos !"),
    ("mini", "Elles sont magnifiques ! Et au bout de ta queue, qu'est-ce que tu as ?"),
    ("stego", "Quatre grandes pointes ! Elles m'aidaient à me défendre. Mais d'habitude, je suis très calme : je mange des plantes toute la journée."),
    ("stego", "Et j'ai un secret : ma tête est toute petite par rapport à mon grand corps !"),
    ("mini", "Une toute petite tête… mais un grand sourire !"),
], bgp(4), {
    "stego": dict(fn=STEGO, x=560, y=1010, sc=0.98, voice=(1.04, 1.16), name="Stella la stégosaure", tag="#0ca678"),
}, extras=prehisto_fx, lab_bg="#0ca678",
    chip_items=[(0, "Des plaques sur le dos", "#f06595"), (2, "4 pointes sur la queue", "#0ca678"), (3, "Une petite tête", "#1c7ed6")])

# ---- 6. les bras du tyrannosaure
q6 = Q(6, "Comment étaient les bras du tyrannosaure ?", ["Très longs", "Tout petits", "Il n'en avait pas"], 1,
       "Question numéro six ! Comment étaient les bras du tyrannosaure ? Très longs, tout petits, ou il n'en avait pas ?",
       "Tout petits ! Pour un si grand dinosaure, ses bras étaient minuscules.")
e6 = talk2("LES PETITS BRAS DE TITUS", [
    ("trex", "Eh oui, c'est encore moi, Titus ! Regarde mes bras : ils sont tout petits, avec seulement deux doigts au bout de chaque main !"),
    ("trex", "Pourtant, je mesurais environ douze mètres de long, à peu près comme un autobus !"),
    ("stego", "Coucou, Titus ! Tu sais, dans la vraie vie, on ne s'est jamais rencontrés, toi et moi."),
    ("trex", "C'est vrai, Stella ! Tu as vécu bien avant moi. Il y a plus de temps entre toi et moi qu'entre moi et les enfants d'aujourd'hui !"),
    ("mini", "Incroyable ! Accroche-toi : encore quatre questions, de plus en plus surprenantes !"),
], bgp(1), {
    "trex": dict(fn=TREX, x=470, y=1010, sc=0.9, voice="grave", name="Titus le tyrannosaure", tag="#2b8a3e"),
    "stego": dict(fn=STEGO, x=1130, y=1030, sc=0.62, flip=True, voice=(1.04, 1.16), name="Stella la stégosaure",
                  tag="#0ca678", enter=("c2", 2300, 1.5)),
}, extras=prehisto_fx, lab_bg="#2b8a3e", chips_x=1420, chips_y0=300,
    chip_items=[(0, "Bras : 2 doigts", "#2b8a3e"), (1, "Environ 12 m", "#e8590c")])

# ---- 7. le ptéranodon
q7 = Q(7, "Le ptéranodon était-il un dinosaure ?", ["Oui", "Non", "C'était un oiseau"], 1,
       "Question numéro sept, attention, elle est difficile ! Le ptéranodon, qui volait dans le ciel, était-il un dinosaure ? Oui, non, ou c'était un oiseau ?",
       "Eh non ! Le ptéranodon n'était pas un dinosaure. Écoute-le t'expliquer !")
e7 = talk2("LE PTÉRANODON", [
    ("ptero", "Youhou, je suis là-haut ! Je m'appelle Ptéro, le ptéranodon. Et non, je ne suis pas un dinosaure !"),
    ("ptero", "Je suis un reptile volant, un ptérosaure. Les dinosaures sont mes cousins, mais nous ne sommes pas de la même famille."),
    ("mini", "Et tes ailes, elles ont des plumes ?"),
    ("ptero", "Pas du tout ! Mes ailes sont faites d'une peau fine, tendue jusqu'à un très long doigt. Je planais au-dessus de la mer, comme un cerf-volant !"),
], bgp(0, lake=True), {
    "ptero": dict(fn=PTERO, x=600, y=700, sc=0.95, voice="aigu", name="Ptéro le ptéranodon", tag="#f08c00"),
}, extras=prehisto_fx, lab_bg="#f08c00", chips_x=1380,
    chip_items=[(1, "Un reptile volant", "#f08c00"), (3, "Ailes en peau", "#1c7ed6")])

# ---- 8. les oiseaux
q8 = Q(8, "Quels animaux d'aujourd'hui descendent des dinosaures ?", ["Les chats", "Les oiseaux", "Les poissons"], 1,
       "Question numéro huit ! Quels animaux d'aujourd'hui sont les descendants des dinosaures ? Les chats, les oiseaux, ou les poissons ?",
       "Les oiseaux ! Les dinosaures n'ont pas tous disparu : leurs descendants volent autour de nous !")
e8 = talk2("LES OISEAUX SONT DES DINOSAURES", [
    ("piou", "Piou piou ! Je suis Piou, le poussin. Et devine quoi : je suis un tout petit dinosaure !"),
    ("trex", "C'est vrai ! Les oiseaux descendent de dinosaures qui marchaient sur deux pattes, un peu comme moi."),
    ("piou", "Les scientifiques disent même que les oiseaux sont des dinosaures ! Le pigeon, la poule, le moineau… tous des dinosaures !"),
    ("mini", "Alors la prochaine fois que tu vois un oiseau, tu pourras lui dire : bonjour, petit dinosaure !"),
], bgp(1), {
    "piou": dict(fn=PIOU, x=900, y=1020, sc=0.85, voice=(0.92, 1.45), name="Piou le poussin", tag="#f59f00"),
    "trex": dict(fn=TREX, x=430, y=1010, sc=0.85, voice="grave", name="Titus le tyrannosaure", tag="#2b8a3e",
                 enter=("c1", -500, 1.4)),
}, extras=prehisto_fx, lab_bg="#f59f00", chips_x=1440, chips_y0=300,
    chip_items=[(0, "Oiseau = dinosaure", "#f59f00"), (2, "Pigeon, poule, moineau", "#1c7ed6")])

# ---- 9. les fossiles
q9 = Q(9, "Comment sait-on que les dinosaures ont existé ?", ["Grâce aux fossiles", "Grâce à des photos", "Ils sont au zoo"], 0,
       "Question numéro neuf ! Comment sait-on que les dinosaures ont existé ? Grâce aux fossiles, grâce à des photos, ou parce qu'ils sont au zoo ?",
       "Grâce aux fossiles ! Personne n'a jamais pris de photo d'un dinosaure.")
e9 = talk2("LES FOSSILES", [
    ("mini", "Bienvenue sur un chantier de fouilles ! Tu vois ce grand squelette dans la roche ? C'est un fossile !"),
    ("trice", "Un fossile, c'est une trace très ancienne conservée dans la pierre : un os, une dent, un œuf, ou même une empreinte de pas !"),
    ("bebe", "Et les scientifiques qui cherchent les fossiles s'appellent des paléontologues !"),
    ("trice", "Ils creusent doucement, avec des petites pelles et des pinceaux, pour ne rien casser. Puis ils assemblent les os, comme un grand puzzle !"),
], bg_fouille, {
    "trice": dict(fn=TRICE, x=330, y=1060, sc=0.62, voice="moyen", name="Tricot le tricératops", tag="#e8590c"),
    "bebe": dict(fn=BEBE, x=1560, y=1070, sc=0.6, flip=True, voice=(0.95, 1.38), name="Coquille le bébé dinosaure",
                 tag="#66a80f", enter=("c2", 2300, 1.3)),
}, extras=fouille_fx, lab_bg="#b5651d", mini_pos=(W - 160, 180), chips_x=980, chips_y0=880,
    chip_items=[(2, "Paléontologue", "#b5651d")])

# ---- 10. le mot dinosaure
q10 = Q(10, "Que veut dire le mot « dinosaure » ?", ["Terrible lézard", "Gros oiseau", "Vieux dragon"], 0,
        "Dernière question, la numéro dix ! Que veut dire le mot dinosaure ? Terrible lézard, gros oiseau, ou vieux dragon ?",
        "Terrible lézard ! C'est un savant anglais qui a inventé ce mot, il y a plus de cent quatre-vingts ans.")
e10 = talk2("TERRIBLE LÉZARD ?", [
    ("trex", "Terrible lézard ? Moi ? Mais je suis tout gentil !"),
    ("diplo", "Et puis, on n'est même pas des lézards, Titus ! Les dinosaures sont une famille de reptiles bien à part."),
    ("trice", "C'est vrai : nos pattes sont bien droites sous notre corps. Un lézard, lui, a les pattes écartées sur les côtés !"),
    ("trex", "Bon… alors disons : terriblement sympathiques !"),
    ("mini", "Bravo à tous ! Le grand quiz est terminé !"),
], bgp(2), {
    "trex": dict(fn=TREX, x=330, y=1015, sc=0.72, voice="grave", name="Titus le tyrannosaure", tag="#2b8a3e"),
    "diplo": dict(fn=DIPLO, x=860, y=1020, sc=0.78, voice="doux", name="Dina la diplodocus", tag="#7048e8"),
    "trice": dict(fn=TRICE, x=1360, y=1030, sc=0.6, flip=True, voice="moyen", name="Tricot le tricératops", tag="#e8590c",
                  enter=("c2", 2300, 1.3)),
}, extras=prehisto_fx, lab_bg="#c2255c", chips_x=1350, chips_y0=330,
    chip_items=[(0, "Dinosaure = terrible lézard", "#c2255c")])

# ================================================================ fin
s_out = outro2([
    "Alors, combien de bonnes réponses as-tu trouvées ? Huit ou plus ? Tu es un vrai paléontologue ! Sinon, pas grave : tu en sais bien plus qu'avant !",
    "Titus, Dina, Tricot, Stella et Coquille te disent au revoir ! Et la prochaine fois que tu vois un oiseau, fais-lui un petit coucou de dinosaure !",
    "À très bientôt pour une nouvelle découverte sur MiniWonder !",
], bgp(0), parade=[(lambda b: trex(b), 0.42), (lambda b: diplo(b), 0.38), (lambda b: trice(b), 0.42),
                   (lambda b: stego(b), 0.4), (lambda b: bebe(b), 0.5)], extras=prehisto_fx)

SCENES = [s_intro, q1, e1, q2, e2, q3, e3, q4, e4, q5, e5, q6, e6, q7, e7, q8, e8, q9, e9, q10, e10, s_out]

STYLE = 3  # len(published.videos) % 4

if __name__ == "__main__":
    import sys
    only = set(map(int, sys.argv[1:])) if len(sys.argv) > 1 else None
    render_video("MiniWonder_04_Les_dinosaures", SCENES, "/home/claude/mw/out/dinosaures",
                 music_fn=music_for(SCENES, STYLE), sfx_fn=music2.sfx, music_gain=0.5, duck_depth=0.6, only=only)
