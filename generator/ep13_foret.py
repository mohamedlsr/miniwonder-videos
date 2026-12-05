"""Épisode 13 (grand-quiz) : Les animaux de la forêt — 10 questions sur le sentier, les animaux sortent de leur cachette pour répondre."""
import math, random
from functools import lru_cache
from PIL import Image
from kit2 import *
import kit2
import art
from art import Pen, eye, cheek, bezier, rot_ell

OL = "#3a2e2a"
N_Q = 10

# ================================================================ décors : la forêt
FORET = [
    # ciel haut, ciel bas, arbres loin, arbres milieu, sol, sol foncé, feuillage devant
    ("#a5d8ff", "#fff3bf", "#9cc79a", "#5c9e5c", "#7cb342", "#5a8f2e", "#2f9e44"),   # matin
    ("#74c0fc", "#e3fafc", "#86bf8a", "#4f9a55", "#69a84f", "#4c7f36", "#2b8a3e"),   # plein jour
    ("#ffc078", "#fff4e6", "#e9b872", "#d9772b", "#c4a052", "#a07a36", "#e8590c"),   # automne
    ("#99e9f2", "#f8f9fa", "#9fd3ae", "#5aa46f", "#8bc34a", "#689f38", "#37b24d"),   # clairière
]


def tree(p, x, y, s, trunk, leaf, leaf2):
    """Grand arbre rond : tronc + couronne en nuage."""
    p.rect(x - 34 * s, y - 330 * s, x + 34 * s, y, 18 * s, trunk, OL, 3)
    p.stroke([(x - 30 * s, y), (x - 60 * s, y + 6 * s)], trunk, 22 * s, 10 * s)
    p.stroke([(x + 30 * s, y), (x + 62 * s, y + 6 * s)], trunk, 22 * s, 10 * s)
    for dx, dy, r in ((0, -400, 150), (-120, -330, 110), (120, -330, 115), (-70, -480, 100), (80, -470, 105)):
        p.circ(x + dx * s, y + dy * s, r * s, leaf, OL, 3)
    for dx, dy, r in ((-40, -420, 55), (60, -360, 45), (-110, -320, 35)):
        p.circ(x + dx * s, y + dy * s, r * s, leaf2)


def fern(p, x, y, s=1.0, col="#2f9e44"):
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


def mushroom(p, x, y, s=1.0, cap="#e8590c"):
    p.rect(x - 14 * s, y - 50 * s, x + 14 * s, y, 8 * s, "#fff4e6", OL, 3)
    p.d.chord([(x - 46 * s) * p.k, (y - 90 * s) * p.k, (x + 46 * s) * p.k, (y - 10 * s) * p.k], 180, 360,
              fill=art.hexc(cap), outline=art.hexc(OL), width=int(3 * p.k))
    p.circ(x - 16 * s, y - 70 * s, 7 * s, "#fff4e6")
    p.circ(x + 14 * s, y - 62 * s, 5 * s, "#fff4e6")


@lru_cache(None)
def bg_foret(v=0, stream=False, trunks=True):
    sk1, sk2, far, mid, gr, grd, front = FORET[v % len(FORET)]
    img = to_img(vgrad(sk1, sk2))
    img.alpha_composite(art.sun(200, face=False), (1500 if v % 2 == 0 else 220, 40))
    p = Pen(W, H, 2)
    rnd = random.Random(30 + v)
    # forêt lointaine : rangée de couronnes rondes
    for i in range(16):
        x = i * 130 + rnd.uniform(-30, 30)
        p.circ(x, 560 + rnd.uniform(-30, 30), rnd.uniform(110, 150), far)
    p.rect(0, 560, W, 760, 0, far)
    # arbres du milieu
    leaf2 = {0: "#74b816", 1: "#66a80f", 2: "#f59f00", 3: "#82c91e"}[v % 4]
    trunk = "#8d5a3b"
    for x, s in ((420, 0.9), (820, 0.75), (1180, 0.85), (1560, 0.8)):
        tree(p, x + rnd.uniform(-40, 40), 800, s, trunk, mid, leaf2)
    hills(p, 800, 20, gr, 40 + v, 1.0)
    p.rect(0, 860, W, H, 0, gr)
    if stream:
        pts = bezier((-20, 900), (700, 860), (1300, 1000), (1940, 930), 40)
        p.stroke(pts, "#4dabf7", 90, 90)
        p.stroke(pts, "#74c0fc", 60, 60)
        for k in range(6):
            x0 = 120 + k * 300
            p.arc(x0, 930 + 20 * math.sin(k), 30, 6, 200, 340, (255, 255, 255, 200), 4)
    # sentier
    p.poly([(860, 860), (1060, 860), (1260, H), (660, H)], "#e3c08d")
    for _ in range(14):
        x, y = rnd.uniform(700, 1220), rnd.uniform(880, H - 10)
        p.ell(x, y, rnd.uniform(8, 16), rnd.uniform(5, 9), "#c9a26b")
    # feuilles mortes / touffes
    for _ in range(30):
        x, y = rnd.uniform(0, W), rnd.uniform(890, H - 10)
        if 650 < x < 1270:
            continue
        if v == 2 or rnd.random() < 0.3:
            p.ell(x, y, 13, 7, rnd.choice(["#e8590c", "#f59f00", "#d9480f"]))
        else:
            for k in range(4):
                p.line([(x + k * 7, y), (x + k * 7 + rnd.uniform(-6, 6), y - rnd.uniform(14, 28))], grd, 4)
    img.alpha_composite(p.done())
    # premier plan : deux grands troncs sur les côtés, fougères, champignons
    q = Pen(W, H, 2)
    for x in ((40, 1880) if trunks else ()):
        q.rect(x - 70, -20, x + 70, 1000, 30, "#7a4b2e", OL, 4)
        q.stroke([(x - 60, 990), (x - 130, 1010)], "#7a4b2e", 40, 18)
        q.stroke([(x + 60, 990), (x + 130, 1010)], "#7a4b2e", 40, 18)
        for k in range(4):
            q.arc(x + (k % 2) * 20 - 10, 180 + k * 220, 30, 12, 0, 180, "#5c3a22", 4)
    for cx, cy, r in (((40, -40, 200), (220, -60, 160), (1880, -40, 210), (1700, -70, 160)) if trunks else ()):
        q.circ(cx, cy, r, front, OL, 4)
    for x, y, s in ((230, 1000, 0.9), (1690, 1010, 1.0), (520, 1070, 0.7), (1450, 1075, 0.75)):
        fern(q, x, y, s, "#2b8a3e" if v != 2 else "#e67700")
    for x, y, s, c in ((330, 1050, 0.8, "#e8590c"), (370, 1060, 0.55, "#f08c00"), (1580, 1050, 0.75, "#c2255c")):
        mushroom(q, x, y, s, c)
    img.alpha_composite(q.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_nuit():
    """Forêt la nuit : douce, avec la Lune et des étoiles (pas effrayante)."""
    img = to_img(vgrad("#23356e", "#5c7cc4"))
    p = Pen(W, H, 2)
    rnd = random.Random(5)
    for _ in range(70):
        p.circ(rnd.uniform(0, W), rnd.uniform(0, 520), rnd.uniform(2, 5), (255, 255, 230, int(rnd.uniform(120, 230))))
    p.circ(1500, 190, 95, "#fff9db")
    p.circ(1470, 170, 18, "#ffec99")
    p.circ(1530, 220, 12, "#ffec99")
    for i in range(16):
        x = i * 130 + rnd.uniform(-30, 30)
        p.circ(x, 600 + rnd.uniform(-30, 30), rnd.uniform(110, 150), "#2f4a7a")
    p.rect(0, 600, W, 800, 0, "#2f4a7a")
    for x, s in ((380, 0.9), (1220, 0.85)):
        tree(p, x, 820, s, "#4a3a5c", "#2c5d63", "#36707a")
    hills(p, 830, 18, "#2f6b4f", 9, 1.0)
    p.rect(0, 880, W, H, 0, "#2f6b4f")
    img.alpha_composite(p.done())
    q = Pen(W, H, 2)
    # grande branche où l'on se pose (gauche)
    q.rect(-20, 520, 860, 580, 28, "#6b4a3a", OL, 4)
    for x in (300, 620):
        q.circ(x, 500, 60, "#2c5d63", OL, 3)
    q.rect(1800, -20, 1960, 1000, 30, "#4a3a5c", OL, 4)
    for x, y, s in ((230, 1010, 0.9), (1650, 1020, 1.0)):
        fern(q, x, y, s, "#1f6f50")
    img.alpha_composite(q.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_terrier():
    """Coupe du terrier du blaireau : tunnels et chambres sous la forêt."""
    img = to_img(vgrad("#a5d8ff", "#e7f5ff", h=H))
    p = Pen(W, H, 2)
    for i in range(16):
        p.circ(i * 130, 210, 110, "#86bf8a")
    tree(p, 300, 330, 0.55, "#8d5a3b", "#4f9a55", "#66a80f")
    tree(p, 1500, 330, 0.6, "#8d5a3b", "#4f9a55", "#66a80f")
    p.rect(0, 320, W, H, 0, "#8a5a36")
    hills(p, 320, 10, "#69a84f", 3, 1.4)
    p.rect(0, 335, W, 360, 0, "#69a84f")
    rnd = random.Random(8)
    for _ in range(70):
        p.ell(rnd.uniform(0, W), rnd.uniform(380, H), rnd.uniform(6, 16), rnd.uniform(4, 9), "#7a4d2c")
    tun = "#c9925c"
    # tunnels
    for pts in (bezier((620, 340), (560, 480), (450, 600), (380, 700), 30),
                bezier((380, 700), (700, 780), (1100, 700), (1450, 760), 30),
                bezier((1450, 760), (1500, 600), (1580, 480), (1640, 340), 30)):
        p.stroke(pts, tun, 110, 110)
    # chambres
    p.ell(560, 860, 420, 150, tun)
    p.ell(1450, 830, 260, 120, tun)
    # litière d'herbe sèche
    for cx, cy, wdt in ((560, 990, 360), (1450, 935, 220)):
        for k in range(40):
            x = cx - wdt + rnd.uniform(0, 2 * wdt)
            p.line([(x, cy), (x + rnd.uniform(-25, 25), cy - rnd.uniform(15, 40))], rnd.choice(["#ffd43b", "#fab005", "#e9c46a"]), 5)
    # racines
    for x in (300, 1500):
        for d in (-1, 1):
            p.stroke(bezier((x, 360), (x + d * 40, 430), (x + d * 120, 470), n=20), "#6b3f22", 16, 6)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_quiz_foret():
    arr = radial("#9be59f", "#2b7a3e", r=1300)
    img = to_img(arr)
    p = Pen(W, H, 2)
    rnd = random.Random(13)
    for _ in range(36):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        p.poly(rot_ell(x, y, 34, 16, rnd.uniform(0, 180), 24), (255, 255, 255, int(rnd.uniform(35, 80))))
    for _ in range(40):
        p.circ(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(3, 8), (255, 255, 200, int(rnd.uniform(50, 120))))
    img.alpha_composite(p.done())
    return img.convert("RGB")


kit2.bg_quiz = bg_quiz_foret   # les questions ont un fond « sous-bois » propre à cet épisode


# ================================================================ personnages
@lru_cache(None)
def ecureuil(blink=False, mouth_state="smile"):
    """Caramel l'écureuil roux (assis, avec sa noisette)."""
    p = Pen(460, 540)
    c, cd, belly = "#e8590c", "#c2410c", "#fff4e6"
    tail = bezier((170, 480), (20, 420), (10, 160), (170, 40), 50)
    p.stroke(tail, c, 130, 100, OL, 5)
    p.stroke(bezier((165, 470), (50, 410), (50, 180), (170, 60), 50), "#ff922b", 60, 40)
    p.ell(255, 395, 100, 125, c, OL, 5)
    p.ell(285, 415, 58, 90, belly)
    # pattes arrière
    p.ell(235, 505, 70, 28, cd, OL, 4)
    p.ell(320, 512, 46, 20, cd, OL, 4)
    # tête
    for ex, tip in ((235, (215, 85)), (330, (350, 82))):
        p.poly([(ex - 32, 170), tip, (ex + 30, 160)], c, OL, 4)
        p.poly([tip, (tip[0] - 10, tip[1] - 26), (tip[0] + 8, tip[1] - 24)], cd, OL, 3)
    p.circ(290, 220, 90, c, OL, 5)
    p.ell(325, 255, 55, 42, belly)
    eye(p, 262, 205, 21, closed=blink)
    eye(p, 330, 203, 19, closed=blink)
    cheek(p, 225, 250, 16)
    cheek(p, 370, 245, 13)
    p.ell(352, 238, 10, 8, OL)
    art.mouth(p, 330, 272, 19, mouth_state)
    # noisette dans les pattes
    p.ell(330, 345, 30, 34, "#a0522d", OL, 4)
    p.poly([(305, 330), (330, 300), (355, 330)], "#6b3f22", OL, 3)
    for x in (300, 362):
        p.ell(x, 352, 18, 14, c, OL, 3)
    return p.done()


@lru_cache(None)
def herisson(blink=False, mouth_state="smile"):
    """Piquou le hérisson."""
    p = Pen(540, 380)
    rnd = random.Random(4)
    # piquants : couches de triangles autour du dos
    for layer, (col, R) in enumerate((("#5d4037", 185), ("#795548", 160), ("#8d6e63", 130))):
        for i in range(26):
            a = math.radians(-200 + i * 9.2 + layer * 4)
            bx, by = 240 + (R - 45) * math.cos(a), 270 + (R - 45) * math.sin(a) * 0.85
            tx, ty = 240 + R * math.cos(a), 270 + R * math.sin(a) * 0.85
            na = a + math.pi / 2
            p.poly([(bx + 20 * math.cos(na), by + 20 * math.sin(na)), (tx, ty),
                    (bx - 20 * math.cos(na), by - 20 * math.sin(na))], col, OL, 2)
    p.ell(240, 280, 150, 95, "#6d4c41", OL, 4)
    for k in range(18):
        x, y = 140 + rnd.uniform(0, 190), 220 + rnd.uniform(0, 80)
        p.line([(x, y), (x - 10, y - 18)], "#a1887f", 4)
    # visage
    p.ell(375, 285, 105, 80, "#e9c9a0", OL, 4)
    p.poly([(440, 260), (515, 290), (445, 320)], "#e9c9a0", OL, 4)
    p.circ(513, 290, 14, OL)
    p.circ(330, 225, 18, "#e9c9a0", OL, 3)
    eye(p, 395, 262, 17, closed=blink)
    eye(p, 445, 262, 14, closed=blink)
    cheek(p, 360, 300, 15)
    art.mouth(p, 448, 315, 16, mouth_state)
    for x in (300, 380):
        p.ell(x, 362, 28, 14, "#c9a27e", OL, 3)
    return p.done()


@lru_cache(None)
def chouette(blink=False, mouth_state="smile"):
    """Chouquette la chouette (personnage récurrent, épisode 5)."""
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
def pic(blink=False, mouth_state="smile"):
    """Toc le pic épeiche (noir et blanc, tache rouge)."""
    p = Pen(420, 560)
    blk, wh, red = "#2b2b2b", "#f8f9fa", "#e03131"
    # queue raide
    p.poly([(120, 400), (70, 545), (150, 520), (170, 420)], blk, OL, 4)
    p.ell(170, 340, 100, 150, blk, OL, 5)
    p.ell(195, 360, 62, 115, wh)
    p.ell(190, 455, 50, 38, red)
    # aile avec taches blanches
    p.poly(rot_ell(125, 330, 52, 110, 10, 40), blk, OL, 3)
    p.ell(130, 270, 26, 40, wh)
    for k in range(4):
        p.circ(115 + (k % 2) * 22, 340 + k * 32, 8, wh)
    # pattes
    for x in (165, 215):
        p.stroke([(x, 480), (x, 520)], "#868e96", 10, 10)
        p.stroke([(x - 16, 528), (x, 518), (x + 16, 528)], "#868e96", 8, 8)
    # tête
    p.circ(200, 150, 92, blk, OL, 5)
    p.ell(220, 168, 70, 62, wh)
    p.ell(135, 105, 42, 34, red)   # tache rouge de la nuque
    p.stroke([(165, 210), (250, 230)], blk, 14, 10)
    hx, hy = 285, 150
    if mouth_state == "open":
        p.poly([(hx - 5, hy - 22), (hx + 125, hy - 4), (hx, hy - 2)], "#868e96", OL, 4)
        p.poly([(hx - 5, hy + 8), (hx + 115, hy + 26), (hx, hy + 22)], "#868e96", OL, 4)
        p.poly([(hx, hy - 2), (hx + 70, hy + 8), (hx, hy + 8)], "#6b2333")
    else:
        p.poly([(hx - 5, hy - 18), (hx + 125, hy + 6), (hx - 5, hy + 22)], "#868e96", OL, 4)
        p.line([(hx, hy + 3), (hx + 90, hy + 6)], OL, 3)
    eye(p, 222, 140, 19, closed=blink)
    cheek(p, 245, 190, 14)
    return p.done()


@lru_cache(None)
def cerf(blink=False, mouth_state="smile"):
    """Cerfeuil le cerf (bois couverts de velours, l'air très doux)."""
    p = Pen(640, 820)
    c, cd, light = "#b5651d", "#8d4a12", "#f3d2a2"
    # pattes
    for x, col in ((190, cd), (420, cd), (240, c), (470, c)):
        p.rect(x - 22, 560, x + 22, 800, 18, col, OL, 4)
        p.rect(x - 24, 778, x + 24, 810, 10, "#3a2e2a")
    p.stroke(bezier((420, 500), (450, 420), (475, 340), (480, 250), 30), c, 115, 85, OL, 5)
    p.ell(330, 520, 210, 115, c, OL, 5)
    p.ell(340, 570, 150, 50, light)
    for x, y in ((250, 470), (300, 450), (360, 465), (220, 510)):
        p.circ(x, y, 11, "#fff4e6")
    p.ell(130, 470, 30, 22, "#fff4e6", OL, 3)   # petite queue
    p.stroke(bezier((440, 470), (460, 410), (475, 340), (480, 260), 30), c, 100, 70)
    # bois (derrière la tête)
    ant = "#e9cf9a"
    for sd in (-1, 1):
        bx = 480 + sd * 45
        main = bezier((bx, 170), (bx + sd * 60, 110), (bx + sd * 50, 40), (bx + sd * 110, -10 + 20), 24)
        p.stroke(main, ant, 26, 16, OL, 3)
        for k, L in ((8, 70), (14, 60), (19, 50)):
            x, y = main[k]
            p.stroke([(x, y), (x + sd * 15, y - L * 0.6), (x + sd * 5, y - L)], ant, 16, 10, OL, 3)
    # oreilles
    for sd in (-1, 1):
        p.poly(rot_ell(480 + sd * 95, 175, 55, 24, sd * 20, 30), c, OL, 4)
        p.poly(rot_ell(480 + sd * 92, 175, 36, 13, sd * 20, 30), "#f4a6a6")
    # tête
    p.ell(480, 210, 82, 92, c, OL, 5)
    p.ell(480, 270, 55, 48, light, OL, 3)
    p.ell(480, 245, 18, 12, OL)
    eye(p, 450, 195, 19, closed=blink)
    eye(p, 512, 195, 19, closed=blink)
    cheek(p, 425, 235, 13)
    cheek(p, 537, 235, 13)
    art.mouth(p, 480, 280, 17, mouth_state)
    return p.done()


@lru_cache(None)
def renardeau(blink=False, mouth_state="smile"):
    """Flamme le renardeau roux (assis)."""
    p = Pen(500, 480)
    c, cd, wh = "#f76707", "#d9480f", "#fff4e6"
    tail = bezier((300, 440), (440, 450), (480, 340), (420, 280), 40)
    p.stroke(tail, c, 70, 95, OL, 5)
    p.circ(420, 285, 44, wh, OL, 4)
    p.ell(240, 345, 105, 115, c, OL, 5)
    p.ell(240, 370, 62, 85, wh)
    for x in (190, 290):
        p.rect(x - 24, 380, x + 24, 470, 18, "#3a2e2a")
    # tête
    for sd in (-1, 1):
        tip = (240 + sd * 95, 30)
        p.poly([(240 + sd * 30, 120), tip, (240 + sd * 110, 150)], c, OL, 4)
        p.poly([(240 + sd * 50, 120), (tip[0] - sd * 8, tip[1] + 30), (240 + sd * 98, 140)], "#3a2e2a")
    p.ell(240, 175, 115, 90, c, OL, 5)
    p.poly([(140, 175), (240, 280), (340, 175), (300, 205), (240, 215), (180, 205)], wh, OL, 3)
    p.ell(240, 250, 16, 12, OL)
    eye(p, 195, 165, 20, closed=blink)
    eye(p, 285, 165, 20, closed=blink)
    cheek(p, 160, 205, 14)
    cheek(p, 320, 205, 14)
    art.mouth(p, 240, 270, 16, mouth_state)
    return p.done()


@lru_cache(None)
def marcassin(blink=False, mouth_state="smile"):
    """Pyjama le marcassin (bébé sanglier rayé), de profil vers la droite."""
    p = Pen(500, 360)
    c, stripe = "#9c6b3f", "#e9cf9a"
    p.stroke(bezier((70, 180), (30, 160), (50, 120), (25, 120), 20), c, 10, 8, OL, 2)   # queue en tire-bouchon
    for x in (130, 200, 290, 350):
        p.rect(x - 20, 240, x + 20, 340, 14, "#6b4a2e", OL, 4)
    p.ell(220, 210, 170, 100, c, OL, 5)
    for k in range(4):
        yy = 150 + k * 32
        p.stroke(bezier((80, yy + 10), (170, yy - 12), (280, yy - 10), (360, yy + 8), 20), stripe, 12, 10)
    # tête
    p.ell(375, 190, 85, 80, c, OL, 5)
    p.poly(rot_ell(335, 115, 30, 18, -60, 30), c, OL, 4)
    p.poly(rot_ell(390, 110, 30, 18, -100, 30), c, OL, 4)
    p.stroke(bezier((360, 165), (390, 160), (420, 160), (445, 165), 12), stripe, 12, 10)
    p.rect(430, 190, 490, 250, 22, "#b07a4f", OL, 4)
    p.ell(478, 220, 12, 22, "#e599a0", OL, 3)
    p.circ(474, 210, 4, OL)
    p.circ(474, 230, 4, OL)
    eye(p, 395, 175, 17, closed=blink)
    cheek(p, 370, 220, 14)
    art.mouth(p, 420, 262, 15, mouth_state)
    return p.done()


@lru_cache(None)
def blaireau(blink=False, mouth_state="smile"):
    """Balthazar le blaireau (masque noir et blanc), de profil vers la droite."""
    p = Pen(560, 380)
    g, gd = "#9aa0a6", "#6c737a"
    p.poly(rot_ell(60, 210, 45, 22, -20, 30), gd, OL, 3)
    for x in (130, 210, 320, 390):
        p.rect(x - 26, 250, x + 26, 360, 18, "#2b2b2b", OL, 4)
    p.ell(250, 220, 200, 115, g, OL, 5)
    for k in range(8):
        p.line([(110 + k * 35, 140), (100 + k * 35, 175)], gd, 5)
    # tête : blanche avec deux bandes noires sur les yeux
    hx, hy = 440, 210
    p.circ(hx - 25, hy - 75, 22, "#2b2b2b", OL, 3)
    p.circ(hx - 25, hy - 75, 10, "#f8f9fa")
    p.ell(hx, hy, 110, 85, "#f8f9fa", OL, 5)
    p.poly([(hx + 60, hy - 20), (hx + 120, hy + 30), (hx + 60, hy + 55)], "#f8f9fa", OL, 4)
    for dy in (-38, 18):
        p.stroke(bezier((hx - 95, hy + dy - 10), (hx - 20, hy + dy - 25), (hx + 40, hy + dy - 5), (hx + 100, hy + dy + 20), 20),
                 "#2b2b2b", 34, 22)
    p.circ(hx + 118, hy + 30, 13, OL)
    p.circ(hx + 15, hy - 32, 24, "#ffffff")
    eye(p, hx + 15, hy - 30, 17, closed=blink)
    cheek(p, hx + 10, hy + 40, 14)
    art.mouth(p, hx + 75, hy + 55, 15, mouth_state)
    return p.done()


@lru_cache(None)
def chauve_souris(blink=False, mouth_state="smile", flap=0):
    """Zigzag la chauve-souris (ailes ouvertes)."""
    p = Pen(620, 400)
    body, wing, wingd = "#7a6a8a", "#b9a6d8", "#9a86bd"
    wy = [0, -50, 35][flap]
    for sd in (-1, 1):
        tip = (310 + sd * 300, 120 + wy)
        pts = [(310 + sd * 40, 170), tip, (310 + sd * 255, 230 + wy * 0.6), (310 + sd * 200, 215 + wy * 0.3),
               (310 + sd * 160, 270 + wy * 0.4), (310 + sd * 110, 250), (310 + sd * 70, 290), (310 + sd * 40, 260)]
        p.poly(pts, wing, OL, 4)
        for f in ((310 + sd * 255, 230 + wy * 0.6), (310 + sd * 160, 270 + wy * 0.4), (310 + sd * 70, 290)):
            p.line([(310 + sd * 60, 175), f], wingd, 4)
    p.ell(310, 240, 62, 85, body, OL, 5)
    p.ell(310, 260, 38, 52, "#c8b8d6")
    for sd in (-1, 1):
        p.poly([(310 + sd * 20, 115), (310 + sd * 70, 25), (310 + sd * 80, 135)], body, OL, 4)
        p.poly([(310 + sd * 35, 115), (310 + sd * 66, 50), (310 + sd * 70, 125)], "#e7a6c3")
    p.circ(310, 150, 62, body, OL, 5)
    eye(p, 288, 145, 17, closed=blink)
    eye(p, 334, 145, 17, closed=blink)
    cheek(p, 268, 175, 11)
    cheek(p, 352, 175, 11)
    p.ell(310, 168, 7, 5, OL)
    art.mouth(p, 310, 185, 13, mouth_state)
    for sd in (-1, 1):
        p.stroke([(310 + sd * 18, 318), (310 + sd * 22, 340)], body, 10, 8, OL, 2)
    return p.done()


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


ECU, HER, CHOU, PIC, CERF, RENA, MARC, BLAI = map(F_, (ecureuil, herisson, chouette, pic, cerf, renardeau,
                                                        marcassin, blaireau))


def CS(b=False, m="smile"):
    return chauve_souris(b, m, 0)


# ================================================================ effets
@lru_cache(None)
def leaf_sprite(col):
    p = Pen(60, 40, 2)
    p.poly(rot_ell(30, 20, 26, 12, 0, 24), col, OL, 2)
    p.line([(6, 20), (54, 20)], OL, 2)
    return p.done()


def falling_leaves(F, S, t, n=7, cols=("#f59f00", "#e8590c", "#82c91e")):
    rnd = random.Random(S.idx * 7 + 3)
    for i in range(n):
        x0 = rnd.uniform(150, W - 150)
        sp = rnd.uniform(60, 110)
        y = (rnd.uniform(0, H) + t * sp) % (H + 120) - 60
        x = x0 + 70 * math.sin(t * 1.3 + i)
        F.put(leaf_sprite(cols[i % len(cols)]), x, y, rot=(math.sin(t * 2 + i) * 60) % 360)


def foret_fx(F, S, t):
    drift_clouds(F, t, 2, 120, seed=3 + S.idx % 3, scale=0.5)
    falling_leaves(F, S, t, 6)
    butterflies(F, t, [(700, 420), (1300, 380)], seed=S.idx)


def automne_fx(F, S, t):
    drift_clouds(F, t, 2, 120, seed=5, scale=0.5)
    falling_leaves(F, S, t, 12, ("#e8590c", "#f59f00", "#d9480f", "#fab005"))


@lru_cache(None)
def glow(r):
    p = Pen(r * 4, r * 4, 2)
    for k in range(6, 0, -1):
        p.circ(r * 2, r * 2, r * k / 3, (255, 244, 140, 40))
    p.circ(r * 2, r * 2, r * 0.6, "#fff9db")
    return p.done()


def nuit_fx(F, S, t):
    rnd = random.Random(21)
    for i in range(16):   # lucioles
        cx, cy = rnd.uniform(200, W - 200), rnd.uniform(380, 980)
        x = cx + 60 * math.sin(t * 0.7 + i * 1.3)
        y = cy + 40 * math.sin(t * 0.9 + i * 2.1)
        a = 0.5 + 0.5 * math.sin(t * 3 + i)
        F.put(glow(9), x, y, alpha=clamp(a))


def nuit_bat_fx(F, S, t):
    nuit_fx(F, S, t)


def terrier_fx(F, S, t):
    drift_clouds(F, t, 2, 80, seed=2, scale=0.45)


# ================================================================ scènes
def bgf(v, stream=False):
    return lambda: bg_foret(v, stream)


def intro_fx(F, S, t):
    foret_fx(F, S, t)
    for i, (fn, x, sc, fl) in enumerate(((HER, 960, 0.5, False), (ECU, 1330, 0.45, True), (RENA, 1650, 0.45, True))):
        t0 = 1.4 + i * 0.4
        if t < t0:
            continue
        k = back_out(prog(t, t0, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, H - 40 - hop + (1 - k) * 300, sc, rot=rot, flip=fl, anchor="b", sx=sx, sy=sy)


s_intro = intro2("Le grand quiz de la forêt", [
    "Coucou, c'est Mini ! Sais-tu quel animal de la forêt plante des arbres sans le faire exprès ? Tu vas le découvrir à la fin de ce grand quiz !",
    "Bienvenue au grand quiz de la forêt ! Dix questions, et à chaque réponse, un animal sort de sa cachette pour te parler. Compte tes points sur tes doigts !",
    "Suis-moi sur le petit sentier, sans faire de bruit… En route !",
], bgf(0), title_cue=1, extras=intro_fx, title_ol="#2b8a3e")


def Q(n, question, options, good, ask, answer):
    return quiz2(n, question, options, good, [ask, answer], total=N_Q)


C_ECU = dict(fn=ECU, voice=(0.97, 1.2), name="Caramel l'écureuil", tag="#e8590c")
C_HER = dict(fn=HER, voice="aigu", name="Piquou le hérisson", tag="#8d6e63")
C_REN = dict(fn=RENA, voice=(1.0, 1.16), name="Flamme le renardeau", tag="#f76707")

# ---- 1. l'écureuil
q1 = Q(1, "À quoi sert la grande queue touffue de l'écureuil ?", ["À garder l'équilibre", "À se brosser les dents", "À jouer du violon"], 0,
       "Question numéro un ! À quoi sert la grande queue touffue de l'écureuil ? À garder l'équilibre, à se brosser les dents, ou à jouer du violon ?",
       "À garder l'équilibre ! Elle l'aide quand il saute de branche en branche.")
e1 = talk2("CARAMEL L'ÉCUREUIL", [
    ("mini", "Oh, ça bouge dans les branches… Bonjour, toi !"),
    ("ecu", "Salut ! Je m'appelle Caramel, et je suis un écureuil roux. Je saute d'arbre en arbre toute la journée !"),
    ("ecu", "Quand je saute, ma grande queue me sert de balancier. Elle m'aide à ne pas tomber !"),
    ("mini", "Tu es un vrai acrobate, Caramel !"),
    ("ecu", "Merci ! Et j'ai aussi un grand secret… mais je te le dirai à la toute fin du quiz !"),
], bgf(0), {"ecu": dict(C_ECU, x=560, y=1010, sc=1.0)}, extras=foret_fx, lab_bg="#e8590c",
    chip_items=[(1, "L'écureuil roux", "#e8590c"), (2, "Sa queue = un balancier", "#2b8a3e")])

# ---- 2. le hérisson
q2 = Q(2, "Que fait le hérisson quand il a peur ?", ["Il se roule en boule", "Il chante très fort", "Il grimpe au plafond"], 0,
       "Question numéro deux ! Que fait le hérisson quand il a peur ? Il se roule en boule, il chante très fort, ou il grimpe au plafond ?",
       "Il se roule en boule ! Et ses piquants le protègent.")
e2 = talk2("PIQUOU LE HÉRISSON", [
    ("her", "Bonjour ! Je suis Piquou, le hérisson. Sur mon dos, j'ai plus de cinq mille piquants !"),
    ("mini", "Plus de cinq mille ! Et quand tu as peur, qu'est-ce que tu fais ?"),
    ("her", "Hop, je me roule en boule ! Comme ça, on ne voit plus que mes piquants."),
    ("her", "Et en hiver, je dors pendant des mois, bien au chaud dans un nid de feuilles. On dit que j'hiberne."),
], bgf(2), {"her": dict(C_HER, x=560, y=1010, sc=1.2)}, extras=automne_fx, lab_bg="#8d6e63",
    chip_items=[(0, "+ de 5 000 piquants", "#8d6e63"), (2, "Peur ? En boule !", "#e8590c"), (3, "L'hiver : il hiberne", "#1c7ed6")])

# ---- 3. la chouette
q3 = Q(3, "Quand la chouette hulotte est-elle réveillée ?", ["Le matin", "La nuit", "Jamais"], 1,
       "Question numéro trois ! Quand la chouette hulotte est-elle réveillée ? Le matin, la nuit, ou jamais ?",
       "La nuit ! La chouette hulotte est un oiseau de nuit.")
e3 = talk2("CHOUQUETTE LA CHOUETTE", [
    ("mini", "Chut… La nuit est tombée sur la forêt. Regarde qui est perché sur la branche !"),
    ("chou", "Hou hou ! C'est moi, Chouquette ! Le jour, je dors. Et la nuit, je me réveille."),
    ("chou", "Et regarde : je peux tourner la tête très loin, jusqu'à trois quarts de tour !"),
    ("chou", "Mes plumes sont toutes douces : quand je vole, on ne m'entend presque pas."),
], bg_nuit, {"chou": dict(fn=CHOU, x=470, y=540, sc=0.82, voice="doux", name="Chouquette la chouette", tag="#7048e8")},
    extras=nuit_fx, lab_bg="#5f3dc4", chips_x=1300,
    chip_items=[(1, "Un oiseau de nuit", "#5f3dc4"), (2, "La tête : 3/4 de tour", "#f08c00"), (3, "Un vol silencieux", "#1c7ed6")])

# ---- 4. le pic
q4 = Q(4, "Pourquoi le pic tape-t-il sur les arbres ?", ["Pour creuser son nid", "Pour se coiffer", "Pour cueillir des pommes"], 0,
       "Question numéro quatre ! Pourquoi le pic tape-t-il sur les arbres avec son bec ? Pour creuser son nid, pour se coiffer, ou pour cueillir des pommes ?",
       "Pour creuser son nid ! Et aussi pour trouver des petites bêtes à manger dans le bois.")
e4 = talk2("TOC LE PIC ÉPEICHE", [
    ("pic", "Toc toc toc ! Bonjour, je suis Toc, le pic épeiche. Tu as vu ma jolie tache rouge ?"),
    ("pic", "Avec mon bec, je creuse un trou dans un tronc d'arbre. C'est ma maison : on l'appelle une loge."),
    ("mini", "Et pourquoi tu tambourines si vite sur les arbres ?"),
    ("pic", "Pour parler aux autres pics ! Mon tambour, c'est mon message. On l'entend de loin dans la forêt."),
], bgf(1), {"pic": dict(fn=PIC, x=560, y=1010, sc=1.2, voice=(1.0, 1.14), name="Toc le pic épeiche", tag="#c92a2a")},
    extras=foret_fx, lab_bg="#c92a2a",
    chip_items=[(1, "Il creuse sa loge", "#c92a2a"), (3, "Son tambour = un message", "#1c7ed6")])

# ---- 5. le cerf
q5 = Q(5, "Que perd le cerf chaque année ?", ["Ses bois", "Ses chaussettes", "Sa queue"], 0,
       "Question numéro cinq ! Que perd le cerf chaque année ? Ses bois, ses chaussettes, ou sa queue ?",
       "Ses bois ! Ils tombent, puis ils repoussent tout neufs.")
e5 = talk2("CERFEUIL LE CERF", [
    ("cerf", "Bonjour ! Je suis Cerfeuil, le cerf. Sur ma tête, ce ne sont pas des cornes : ce sont des bois !"),
    ("cerf", "Chaque année, à la fin de l'hiver, mes bois tombent. Puis ils repoussent, couverts d'une peau toute douce, comme du velours."),
    ("mini", "Et comment s'appelle ta famille ?"),
    ("cerf", "Ma compagne, c'est la biche. Et notre petit, c'est le faon !"),
    ("mini", "Déjà cinq questions : on est à la moitié du sentier ! Et tout à l'heure, Caramel va nous dire son grand secret !"),
], bgf(3, stream=True), {"cerf": dict(fn=CERF, x=520, y=1020, sc=0.95, voice="grave", name="Cerfeuil le cerf", tag="#a0522d")},
    extras=foret_fx, lab_bg="#a0522d",
    chip_items=[(0, "Des bois, pas des cornes", "#a0522d"), (1, "Ils repoussent chaque année", "#2b8a3e"),
                (3, "La biche et le faon", "#f06595")])

# ---- 6. le renard
q6 = Q(6, "Comment s'appelle le bébé du renard ?", ["Le renardeau", "Le chaton", "Le poussin"], 0,
       "Question numéro six ! Comment s'appelle le bébé du renard ? Le renardeau, le chaton, ou le poussin ?",
       "Le renardeau ! Et justement, en voici un.")
e6 = talk2("FLAMME LE RENARDEAU", [
    ("ren", "Coucou ! Moi, c'est Flamme, un petit renardeau. Je suis un renard roux, avec une longue queue touffue !"),
    ("ren", "Avec mes frères et sœurs, je suis né bien à l'abri, dans un terrier."),
    ("mini", "Un terrier ? Et qui l'a creusé ?"),
    ("ren", "Souvent, c'est le blaireau ! Nous, les renards, on s'installe parfois dans un vieux terrier de blaireau."),
], bgf(1), {"ren": dict(C_REN, x=560, y=1010, sc=1.0)}, extras=foret_fx, lab_bg="#f76707",
    chip_items=[(0, "Le bébé : le renardeau", "#f76707"), (3, "Un terrier de blaireau", "#495057")])

# ---- 7. le marcassin
q7 = Q(7, "Comment est le pelage du marcassin, le bébé du sanglier ?", ["Rayé", "À pois", "Fluo"], 0,
       "Question numéro sept ! Comment est le pelage du marcassin, le bébé du sanglier ? Rayé, à pois, ou fluo ?",
       "Rayé ! Le marcassin a de jolies rayures claires et foncées.")
e7 = talk2("PYJAMA LE MARCASSIN", [
    ("marc", "Groin groin ! Je m'appelle Pyjama. Je suis un marcassin, le bébé du sanglier."),
    ("mini", "Je comprends pourquoi tu t'appelles Pyjama : tu es plein de rayures !"),
    ("marc", "Oui ! Mais vers six mois, mes rayures vont disparaître, et je serai tout brun, comme maman la laie."),
    ("marc", "Avec mon groin, je retourne la terre pour trouver à manger. C'est mon jeu préféré !"),
], bgf(2), {"marc": dict(fn=MARC, x=560, y=1010, sc=1.3, voice=(0.95, 1.3), name="Pyjama le marcassin", tag="#9c6b3f")},
    extras=automne_fx, lab_bg="#9c6b3f",
    chip_items=[(1, "Des rayures", "#9c6b3f"), (2, "Maman : la laie", "#f06595"), (3, "Il fouille avec son groin", "#2b8a3e")])

# ---- 8. le blaireau
q8 = Q(8, "Où vit le blaireau ?", ["Dans un terrier", "Dans un nid d'oiseau", "Dans un igloo"], 0,
       "Question numéro huit ! Où vit le blaireau ? Dans un terrier, dans un nid d'oiseau, ou dans un igloo ?",
       "Dans un terrier, sous la terre ! Allons lui rendre visite.")
e8 = talk2("BALTHAZAR LE BLAIREAU", [
    ("bla", "Bienvenue chez moi ! Je suis Balthazar, le blaireau. Tu as vu mon masque noir et blanc ?"),
    ("bla", "Ma maison est un grand terrier, avec des tunnels et plusieurs chambres. Certains terriers servent à des familles de blaireaux pendant des siècles !"),
    ("ren", "Coucou Balthazar ! C'est vrai que tu changes souvent ton lit ?"),
    ("bla", "Oui ! J'apporte de l'herbe sèche, de la mousse et des feuilles mortes, pour avoir un lit tout propre."),
], bg_terrier, {
    "bla": dict(fn=BLAI, x=560, y=1000, sc=0.9, voice=(1.08, 0.95), name="Balthazar le blaireau", tag="#495057"),
    "ren": dict(C_REN, x=1450, y=955, sc=0.5, flip=True, enter=("c2", 2300, 1.4)),
}, extras=terrier_fx, lab_bg="#495057", mini_pos=(W - 160, 180), chips_x=1110, chips_y0=430,
    chip_items=[(0, "Un masque noir et blanc", "#495057"), (1, "Tunnels et chambres", "#a0522d"), (3, "Un lit d'herbe sèche", "#f59f00")])

# ---- 9. la chauve-souris
q9 = Q(9, "Comment se repose la chauve-souris ?", ["La tête en bas", "Debout sur une patte", "Dans l'eau"], 0,
       "Question numéro neuf ! Comment se repose la chauve-souris ? La tête en bas, debout sur une patte, ou dans l'eau ?",
       "La tête en bas ! Elle s'accroche à une branche avec ses pattes.")


def _bat_extras(F, S, t):
    nuit_fx(F, S, t)


e9 = talk2("ZIGZAG LA CHAUVE-SOURIS", [
    ("cs", "Bonsoir ! Je suis Zigzag, la chauve-souris. Je suis un mammifère, comme toi… mais moi, je vole !"),
    ("cs", "Le jour, je me repose accrochée à une branche, la tête en bas. Et l'hiver, j'hiberne."),
    ("mini", "Et comment fais-tu pour voler dans le noir ?"),
    ("cs", "Je pousse des petits cris très aigus, et j'écoute leur écho. Comme ça, je trouve mon chemin… et les insectes que je mange !"),
], bg_nuit, {"cs": dict(fn=lambda b=False, m="smile": chauve_souris(b, m, 0), x=520, y=850, sc=0.95, voice="tres_aigu",
                        name="Zigzag la chauve-souris", tag="#7048e8")},
    extras=_bat_extras, lab_bg="#7048e8", chips_x=1320,
    chip_items=[(0, "Un mammifère qui vole", "#7048e8"), (1, "Repos : la tête en bas", "#f08c00"), (3, "Elle écoute l'écho", "#1c7ed6")])

# ---- 10. le secret de Caramel
q10 = Q(10, "Quel animal plante des arbres sans le faire exprès ?", ["L'écureuil", "Le hérisson", "La chauve-souris"], 0,
        "Dernière question, la numéro dix ! Quel animal de la forêt plante des arbres sans le faire exprès ? L'écureuil, le hérisson, ou la chauve-souris ?",
        "C'est l'écureuil ! Caramel va enfin te dire son secret.")
e10 = talk2("LE SECRET DE CARAMEL", [
    ("ecu", "Voici mon secret ! En automne, je cache des noisettes et des glands un peu partout, pour avoir à manger en hiver."),
    ("ecu", "Mais parfois… j'oublie mes cachettes ! Alors les graines germent, et elles deviennent des arbres !"),
    ("her", "Bravo, Caramel ! Tu es le jardinier de la forêt !"),
    ("mini", "Le grand quiz est terminé ! Merci à tous les animaux de la forêt !"),
], bgf(2), {
    "ecu": dict(C_ECU, x=480, y=1010, sc=0.9),
    "her": dict(C_HER, x=1180, y=1010, sc=0.7, flip=True, enter=("c2", 2300, 1.4)),
}, extras=automne_fx, lab_bg="#2b8a3e", chips_x=1420, chips_y0=300,
    chip_items=[(0, "Il cache des noisettes", "#a0522d"), (1, "Graine oubliée = arbre", "#2b8a3e")])

# ================================================================ fin
s_out = outro2([
    "Alors, combien de bonnes réponses as-tu trouvées ? Sept ou plus ? Bravo, tu es un vrai garde forestier ! Et sinon, pas grave : tu connais maintenant plein de secrets de la forêt.",
    "Caramel, Piquou, Chouquette, Toc, Cerfeuil, Flamme, Pyjama, Balthazar et Zigzag te font un grand coucou !",
    "La prochaine fois que tu te promènes dans les bois, ouvre grand les yeux et les oreilles ! À bientôt sur MiniWonder !",
], lambda: bg_foret(0, False, False), parade=[(lambda b: ecureuil(b), 0.42), (lambda b: herisson(b), 0.45), (lambda b: renardeau(b), 0.45),
                   (lambda b: marcassin(b), 0.45), (lambda b: blaireau(b), 0.42)], extras=foret_fx)

SCENES = [s_intro, q1, e1, q2, e2, q3, e3, q4, e4, q5, e5, q6, e6, q7, e7, q8, e8, q9, e9, q10, e10, s_out]

STYLE = 0  # len(published.videos) % 4 = 12 % 4

if __name__ == "__main__":
    import sys
    only = set(map(int, sys.argv[1:])) if len(sys.argv) > 1 else None
    render_video("MiniWonder_13_Les_animaux_de_la_foret", SCENES, "/home/claude/mw/out/foret",
                 music_fn=music_for(SCENES, STYLE), sfx_fn=music2.sfx, music_gain=0.5, duck_depth=0.6, only=only)
