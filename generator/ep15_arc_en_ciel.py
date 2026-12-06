"""Épisode 15 (experience) : Comment se forme un arc-en-ciel ?
Plic la goutte d'eau, Zézette l'abeille, Paolo le paon et Iris le caméléon font trois expériences
sans danger avec Mini : le verre d'eau au soleil, le vieux CD et l'arc-en-ciel du jardin."""
import math, random, os, sys
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep09_plante import abeille

OL = "#3a2e2a"
RAIN = ["#ff4d4d", "#ff922b", "#ffd43b", "#51cf66", "#339af0", "#5c4ad6", "#ae3ec9"]
RAIN_N = ["Rouge", "Orange", "Jaune", "Vert", "Bleu", "Indigo", "Violet"]


# ================================================================ objets lumineux
@lru_cache(None)
def rainbow(R=700, band=34, alpha=255, rev=False, full=False):
    """Arc-en-ciel (demi-cercle, ou cercle complet si full). rouge à l'extérieur (rev = inversé)."""
    pad = band // 2 + 6
    S2 = 2 * R + 2 * pad
    p = Pen(S2, S2 if full else R + pad + band // 2 + 4, 2)
    cols = RAIN[::-1] if rev else RAIN
    for i, c in enumerate(cols):
        r = R - i * band
        col = art.hexc(c, alpha)
        p.arc(R + pad, R + pad, r, r, 0 if full else 180, 360, col, band + 1)
        if full:
            p.arc(R + pad, R + pad, r, r, 0, 180, col, band + 1)
    return p.done()


@lru_cache(None)
def glass_water(size=360):
    p = Pen(260, 340)
    p.poly([(30, 20), (230, 20), (210, 330), (50, 330)], (225, 242, 255, 120), "#8fb8d8", 6)
    p.poly([(40, 110), (220, 110), (205, 322), (55, 322)], (116, 192, 252, 150))
    p.ell(130, 110, 90, 10, (200, 232, 255, 200))
    p.line([(62, 50), (78, 300)], (255, 255, 255, 190), 9)
    return p.done().resize((int(size * 260 / 340), size), Image.LANCZOS)


@lru_cache(None)
def paper(w=420):
    p = Pen(440, 160)
    p.poly([(30, 30), (420, 10), (410, 140), (20, 150)], "#ffffff", "#ced4da", 4)
    return p.done().resize((w, int(w * 160 / 440)), Image.LANCZOS)


@lru_cache(None)
def spot(alpha=255, w=260):
    """Petite tache arc-en-ciel posée sur la feuille."""
    p = Pen(280, 120, 2)
    for i, c in enumerate(RAIN):
        p.poly([(40 + i * 28, 30), (68 + i * 28, 30), (78 + i * 30, 90), (46 + i * 30, 90)], art.hexc(c, alpha))
    return p.done().resize((w, int(w * 120 / 280)), Image.LANCZOS)


@lru_cache(None)
def cd(size=300, ang=0):
    p = Pen(300, 300, 2)
    p.circ(150, 150, 140, "#dee2e6", "#868e96", 4)
    for k in range(36):
        a0 = k * 10 + ang
        c = RAIN[(k // 2) % 7]
        p.arc(150, 150, 100, 100, a0, a0 + 10, art.hexc(c, 150), 70)
    p.circ(150, 150, 46, "#f1f3f5", "#adb5bd", 3)
    p.circ(150, 150, 20, (0, 0, 0, 0))
    p.d.ellipse([130 * 2, 130 * 2, 170 * 2, 170 * 2], fill=(0, 0, 0, 0))
    p.ell(100, 90, 30, 12, (255, 255, 255, 140))
    return p.done().resize((size, size), Image.LANCZOS)


@lru_cache(None)
def flashlight(size=260):
    p = Pen(300, 120)
    p.rect(20, 35, 200, 85, 16, "#4dabf7", OL, 4)
    p.poly([(195, 25), (280, 5), (280, 115), (195, 95)], "#1c7ed6", OL, 4)
    p.ell(280, 60, 12, 55, "#fff3bf", OL, 3)
    p.rect(90, 45, 120, 75, 6, "#ffd43b", OL, 3)
    return p.done().resize((size, int(size * 120 / 300)), Image.LANCZOS)


@lru_cache(None)
def sprayer(size=300):
    p = Pen(200, 320)
    p.rect(40, 130, 160, 310, 26, (165, 216, 255, 200), "#1c7ed6", 5)
    p.rect(50, 200, 150, 302, 20, (77, 171, 247, 200))
    p.rect(70, 95, 130, 135, 8, "#ffffff", OL, 4)
    p.rect(60, 50, 175, 100, 14, "#ff6b81", OL, 4)
    p.poly([(120, 100), (95, 160), (110, 160), (135, 100)], "#ff6b81", OL, 3)
    p.circ(178, 70, 8, OL)
    return p.done().resize((int(size * 200 / 320), size), Image.LANCZOS)


@lru_cache(None)
def plane(size=220):
    p = Pen(260, 120)
    p.ell(130, 60, 115, 22, "#ffffff", OL, 4)
    p.poly([(110, 55), (160, 55), (120, 115), (95, 115)], "#74c0fc", OL, 3)
    p.poly([(30, 55), (55, 55), (35, 10), (18, 10)], "#ff6b81", OL, 3)
    for x in (150, 175, 200):
        p.circ(x, 55, 6, "#4dabf7")
    return p.done().resize((size, int(size * 120 / 260)), Image.LANCZOS)


@lru_cache(None)
def light_dot(col="#fff3bf", r=22):
    p = Pen(2 * r + 10, 2 * r + 10, 3)
    c = art.hexc(col)
    p.circ(r + 5, r + 5, r, (c[0], c[1], c[2], 255), "#ffffff", 2)
    p.circ(r + 5 - r * 0.3, r + 5 - r * 0.3, r * 0.28, (255, 255, 255, 220))
    return p.done()


@lru_cache(None)
def mist(n=40, seed=0):
    p = Pen(520, 360, 2)
    rnd = random.Random(seed)
    for _ in range(n):
        p.circ(rnd.uniform(20, 500), rnd.uniform(20, 340), rnd.uniform(3, 7), (220, 240, 255, 200))
    return p.done()


@lru_cache(None)
def big_drop(stage=3):
    """Une goutte de pluie géante en coupe : le rayon blanc entre, se plie, rebondit au fond, ressort en couleurs."""
    p = Pen(760, 720)
    cx, cy, r = 400, 380, 270
    p.circ(cx, cy, r, (165, 216, 255, 150), "#1c7ed6", 8)
    p.ell(cx - 120, cy - 130, 40, 70, (255, 255, 255, 130))
    a_in = (cx - 10, cy - r + 25)
    back = (cx + 150, cy + r - 45)
    if stage >= 1:
        p.line([(0, 95), a_in], "#fff9db", 18)
    if stage >= 2:
        p.line([a_in, back], (255, 249, 219, 230), 12)
    if stage >= 3:
        for i, c in enumerate(RAIN):
            ex = (cx - 210 + i * 10, cy + 150 + i * 4)
            p.line([back, ex], art.hexc(c, 220), 6)
            p.line([ex, (ex[0] - 250, ex[1] + 120 + i * 18)], c, 8)
    return p.done()


# ================================================================ décors
@lru_cache(None)
def bg_atelier(v=0):
    """L'atelier des couleurs : mur clair, frise arc-en-ciel, grande fenêtre ensoleillée, table en bois."""
    img = to_img(vgrad("#fff4e6" if v == 0 else "#f3f0ff", "#ffffff"))
    p = Pen(W, H, 2)
    for i in range(32):   # frise de bandes colorées
        p.rect(i * 62, 0, i * 62 + 56, 26, 6, RAIN[i % 7])
    x0, y0, x1, y1 = 120, 170, 640, 640
    p.rect(x0 - 22, y0 - 22, x1 + 22, y1 + 22, 18, "#ffffff", OL, 5)
    img.alpha_composite(to_img(vgrad("#74c0fc", "#d0ebff", h=y1 - y0, w=x1 - x0)), (x0, y0))
    p.circ(x0 + 130, y0 + 120, 64, "#ffe066")
    p.circ(x0 + 130, y0 + 120, 92, (255, 224, 102, 90))
    p.ell(x1 - 140, y0 + 150, 90, 32, "#ffffff")
    p.poly([(x, y1 - 80 + 22 * math.sin(x / 80)) for x in range(x0, x1 + 1, 10)] + [(x1, y1), (x0, y1)], "#8ce99a")
    p.rect((x0 + x1) / 2 - 9, y0, (x0 + x1) / 2 + 9, y1, 0, "#ffffff", OL, 3)
    p.rect(x0, (y0 + y1) / 2 - 9, x1, (y0 + y1) / 2 + 9, 0, "#ffffff", OL, 3)
    p.poly([(x1, y0 + 40), (x1, y1), (1300, 790), (900, 790)], (255, 244, 180, 70))
    # petits pots de peinture sur une étagère
    p.rect(1240, 300, 1800, 318, 6, "#a0703c", OL, 3)
    for i, c in enumerate(RAIN):
        x = 1280 + i * 78
        p.rect(x - 28, 240, x + 28, 300, 8, "#ffffff", OL, 3)
        p.rect(x - 28, 240, x + 28, 262, 8, c, OL, 3)
    p.rect(-20, 770, W + 20, 810, 10, "#f0b56b", OL, 4)
    p.rect(0, 810, W, H, 0, "#d9954c")
    for y in (880, 970, 1050):
        p.line([(0, y), (W, y)], "#c4823b", 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_sombre():
    """La chambre dans la pénombre, volets fermés (pour l'expérience du CD)."""
    img = to_img(vgrad("#1b2a4a", "#344a75"))
    p = Pen(W, H, 2)
    rnd = random.Random(3)
    for _ in range(40):   # étoiles phosphorescentes collées au mur
        x, y = rnd.uniform(0, W), rnd.uniform(40, 650)
        p.circ(x, y, rnd.uniform(3, 6), (255, 243, 191, 150))
    p.rect(1300, 120, 1780, 560, 14, "#2b3d63", "#0f1a33", 6)
    for y in range(150, 540, 36):   # volets fermés
        p.line([(1320, y), (1760, y)], "#1f2e50", 6)
    p.rect(-20, 770, W + 20, 810, 10, "#8d6e63", OL, 4)
    p.rect(0, 810, W, H, 0, "#6d4c41")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_jardin(sun=True):
    """Le jardin en fin d'après-midi : Soleil bas à gauche, haie, pelouse, fleurs."""
    img = to_img(vgrad("#8ec5ff", "#fff3d6"))
    p = Pen(W, H, 2)
    if sun:
        p.circ(170, 420, 120, (255, 224, 102, 70))
        p.circ(170, 420, 80, "#ffd43b")
    hills(p, 620, 35, "#b2f2bb", 4, 0.8)
    for i in range(14):   # haie
        p.circ(120 + i * 140, 690, 95, "#40c057" if i % 2 else "#37b24d")
    p.rect(0, 720, W, H, 0, "#8ce99a")
    hills(p, 760, 18, "#69db7c", 8, 1.3)
    for i in range(20):   # petite barrière
        x = 30 + i * 100
        p.rect(x, 640, x + 26, 770, 6, "#ffffff", OL, 3)
    p.rect(0, 680, W, 700, 4, "#ffffff", OL, 3)
    p.rect(0, 730, W, 750, 4, "#ffffff", OL, 3)
    rnd = random.Random(11)
    for _ in range(80):
        x, y = rnd.uniform(0, W), rnd.uniform(800, H)
        p.line([(x, y), (x + rnd.uniform(-6, 6), y - rnd.uniform(14, 30))], "#40c057", 4)
    img.alpha_composite(p.done())
    cols = ["#ff6fa5", "#ffd43b", "#b197fc", "#ff922b", "#ffffff"]
    for i in range(9):
        fl = art.flower(int(rnd.uniform(80, 110)), cols[i % 5])
        x = 80 + i * 220 + rnd.uniform(-30, 30)
        img.alpha_composite(fl, (int(x - fl.width / 2), int(rnd.uniform(830, 880) - fl.height)))
    return img.convert("RGB")


@lru_cache(None)
def bg_pluie(v=0):
    """Après la pluie : nuages qui s'en vont, collines mouillées. v=1 un arc-en-ciel, v=2 un double arc-en-ciel."""
    img = to_img(vgrad("#7fa7cf", "#e7f5ff"))
    if v >= 1:
        rb = rainbow(720, 30, 200)
        img.alpha_composite(rb, (W // 2 - rb.width // 2, 760 - rb.height + 8))
    if v == 2:
        rb2 = rainbow(930, 24, 95, rev=True)
        img.alpha_composite(rb2, (W // 2 - rb2.width // 2, 760 - rb2.height + 8))
    p = Pen(W, H, 2)
    for x, y, s in ((200, 90, 1.0), (620, 60, 1.2), (1250, 80, 1.1), (1700, 110, 0.9)):
        for dx, dy, r in ((0, 0, 90), (90, -20, 110), (190, 0, 85), (95, 30, 95)):
            p.circ(x + dx * s, y + dy * s, r * s, (180, 196, 214, 230))
    hills(p, 700, 45, "#69db7c", 21, 0.8)
    hills(p, 800, 30, "#51cf66", 22, 1.1)
    p.rect(0, 880, W, H, 0, "#40c057")
    for x in (300, 900, 1500):
        p.ell(x, 960, 120, 22, (165, 216, 255, 200), "#74c0fc", 3)   # flaques
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_jungle():
    """Forêt tropicale : grandes feuilles, une branche pour Iris."""
    img = to_img(vgrad("#b2f2bb", "#e6fcf5"))
    p = Pen(W, H, 2)
    rnd = random.Random(5)
    for i in range(22):
        x, y = rnd.uniform(0, W), rnd.uniform(-60, 420)
        p.poly(rot_ell(x, y, rnd.uniform(110, 190), rnd.uniform(40, 60), rnd.uniform(0, 180), 30),
               rnd.choice(["#2f9e44", "#37b24d", "#40c057"]))
    for x in (160, 1760):
        p.rect(x - 45, 0, x + 45, H, 20, "#8d5524", OL, 4)
    p.rect(0, 860, W, H, 0, "#5c940d")
    hills(p, 850, 20, "#74b816", 30, 1.4)
    # branche horizontale
    p.stroke([(0, 600), (400, 585), (760, 600), (900, 590)], "#8d5524", 46, 30, OL, 4)
    p.poly(rot_ell(880, 560, 60, 22, -30, 24), "#40c057", OL, 3)
    for _ in range(14):   # fougères au sol
        x = rnd.uniform(0, W)
        for a in (-50, -20, 20, 50):
            aa = math.radians(a - 90)
            p.poly(rot_ell(x + 70 * math.cos(aa), 900 + 70 * math.sin(aa), 70, 18, a - 90, 20), "#2b8a3e")
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ personnages
def PLIC(b=False, m="smile"):
    return art.drop(360, m, "closed" if b else "open")


IRIS_COLS = {
    "vert": ("#69db7c", "#2f9e44", "#d3f9d8", "#fcc419"),
    "turquoise": ("#3bc9db", "#0c8599", "#c5f6fa", "#b197fc"),
    "orange": ("#ffa94d", "#d9480f", "#ffe8cc", "#ff6b6b"),
    "brun": ("#a9845c", "#6b4f33", "#e9dccb", "#ced4da"),
}
IRIS_NOW = ["vert"]


@lru_cache(None)
def iris_sprite(blink=False, mouth_state="smile", col="vert"):
    """Iris le caméléon, sur ses quatre pattes, queue enroulée, casque sur la tête, gros yeux tourelles."""
    c, d, belly, dots = IRIS_COLS[col]
    p = Pen(600, 420)
    # queue enroulée (spirale)
    pts = []
    for i in range(80):
        a = i / 80 * 4.2 * math.pi
        r = 70 * (1 - i / 95)
        pts.append((470 + r * math.cos(a + math.pi), 300 + r * math.sin(a + math.pi)))
    p.stroke([(380, 260), (420, 290)] + pts, c, 44, 16, OL, 4)
    # pattes (pinces)
    for x in (230, 300, 360, 420):
        p.stroke([(x, 300), (x - 12, 370), (x + 6, 395)], c, 26, 20, OL, 4)
    # corps
    p.ell(320, 250, 150, 92, c, OL, 5)
    p.ell(320, 300, 120, 32, belly)
    for k in range(5):   # crête sur le dos
        p.poly([(220 + k * 50, 172), (240 + k * 50, 140), (260 + k * 50, 172)], d, OL, 3)
    for x, y in ((260, 230), (330, 210), (390, 240), (300, 265), (360, 280)):
        p.circ(x, y, 11, dots)
    # tête + casque
    p.poly([(70, 230), (120, 90), (230, 150), (230, 260)], c, OL, 5)
    p.ell(150, 240, 100, 78, c, OL, 5)
    p.ell(150, 268, 80, 30, belly)
    # gros œil tourelle
    p.circ(150, 205, 50, c, OL, 5)
    p.circ(150, 205, 30, "#ffffff")
    eye(p, 152, 205, 20, closed=blink)
    cheek(p, 200, 255, 15)
    art.mouth(p, 92, 262, 20, mouth_state, d)
    return p.done()


def IRIS(b=False, m="smile"):
    return iris_sprite(b, m, IRIS_NOW[0])


@lru_cache(None)
def paolo(blink=False, mouth_state="smile"):
    """Paolo le paon : grande roue de plumes à ocelles derrière lui, corps bleu, aigrette sur la tête."""
    p = Pen(700, 700)
    cx, cy = 350, 470
    # roue de plumes
    for k in range(17):
        a = math.radians(190 + k * 160 / 16)
        x, y = cx + 250 * math.cos(a), cy + 250 * math.sin(a)
        p.poly(rot_ell(x, y, 90, 42, math.degrees(a), 30), "#2f9e44", OL, 3)
    for k in range(17):
        a = math.radians(190 + k * 160 / 16)
        x, y = cx + 290 * math.cos(a), cy + 290 * math.sin(a)
        p.circ(x, y, 34, "#fcc419", OL, 2)
        p.circ(x, y, 24, "#20c997")
        p.circ(x, y, 13, "#1c3faa")
    for k in range(13):
        a = math.radians(200 + k * 140 / 12)
        x, y = cx + 160 * math.cos(a), cy + 160 * math.sin(a)
        p.circ(x, y, 22, "#fcc419", OL, 2)
        p.circ(x, y, 12, "#1c3faa")
    # pattes
    for s in (-1, 1):
        p.stroke([(cx + s * 30, 560), (cx + s * 34, 660)], "#adb5bd", 14, 12, OL, 3)
        p.stroke([(cx + s * 34, 660), (cx + s * 64, 680)], "#adb5bd", 10, 8, OL, 2)
    # corps et cou
    p.ell(cx, 500, 95, 110, "#1c7ed6", OL, 5)
    p.ell(cx, 520, 55, 70, "#339af0")
    p.stroke([(cx, 430), (cx - 6, 330), (cx, 270)], "#1c7ed6", 80, 70, OL, 5)
    p.stroke([(cx, 430), (cx - 6, 330), (cx, 270)], "#1c7ed6", 70, 60)
    # aigrette
    for s in (-1, 0, 1):
        x2, y2 = cx + s * 40, 110
        p.line([(cx, 200), (x2, y2)], OL, 4)
        p.circ(x2, y2, 14, "#22b8cf", OL, 3)
    # tête
    p.circ(cx, 240, 72, "#1c7ed6", OL, 5)
    for s in (-1, 1):
        p.ell(cx + s * 30, 228, 26, 22, "#ffffff")
        eye(p, cx + s * 30, 230, 17, closed=blink)
    cheek(p, cx - 50, 270, 13)
    cheek(p, cx + 50, 270, 13)
    if mouth_state == "open":
        p.poly([(cx - 18, 258), (cx + 18, 258), (cx, 280)], "#f2c38b", OL, 3)
        p.poly([(cx - 14, 292), (cx + 14, 292), (cx, 308)], "#f2c38b", OL, 3)
        p.poly([(cx - 12, 282), (cx + 12, 282), (cx + 10, 292), (cx - 10, 292)], "#6b2333")
    else:
        p.poly([(cx - 18, 262), (cx + 18, 262), (cx, 296)], "#f2c38b", OL, 3)
    return p.done()


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


ZEZETTE, PAOLO = F_(abeille), F_(paolo)

CAST = {
    "plic": dict(fn=PLIC, voice=(0.97, 1.22), name="Plic la goutte d'eau", tag="#1c7ed6"),
    "zezette": dict(fn=ZEZETTE, voice="tres_aigu", name="Zézette l'abeille", tag="#f08c00"),
    "paolo": dict(fn=PAOLO, voice=(1.05, 0.97), name="Paolo le paon", tag="#1971c2"),
    "iris": dict(fn=IRIS, voice="doux", name="Iris le caméléon", tag="#2b8a3e"),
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


# ================================================================ effets
def intro_fx(F, S, t):
    rb = rainbow(520, 26, 220)
    k = ease_in_out(prog(t, 0.6, 1.6))
    if k > 0:
        F.put(rb, 1240, 900 - rb.height / 2, alpha=k)
    for i, (fn, x, y, sc, fl) in enumerate(((PLIC, 960, H - 40, 0.5, False), (IRIS, 1290, H - 30, 0.5, True),
                                           (PAOLO, 1640, H - 20, 0.5, True))):
        t0 = 1.4 + i * 0.4
        if t < t0:
            continue
        kk = back_out(prog(t, t0, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, y - hop + (1 - kk) * 300, sc, rot=rot, flip=fl, anchor="b", sx=sx, sy=sy)


s_intro = intro2("Comment se forme un arc-en-ciel ?", [
    "Rouge, orange, jaune, vert, bleu… Sept couleurs qui apparaissent dans le ciel, comme par magie. Mais d'où viennent-elles ?",
    "Coucou, c'est Mini ! Aujourd'hui, on joue avec la lumière : trois expériences pour attraper des arcs-en-ciel !",
    "Et à la fin, tu sauras fabriquer ton propre arc-en-ciel dans le jardin ! Mes amis sont déjà là.",
], lambda: bg_atelier(0), title_cue=1, extras=intro_fx, title_ol="#7048e8")


# ---- 1. Plic et la lumière blanche
def white_fx(F, S, t):
    if t < S.cue(2) - 0.3:
        return
    # un rayon blanc qui se sépare en couleurs
    k = ease_in_out(prog(t, S.cue(3) - 0.2, 1.2))
    x0, y0 = 760, 470
    F.put(light_dot("#ffffff", 34), x0 + 30 * math.sin(t * 2), y0)
    if k > 0:
        for i, c in enumerate(RAIN):
            a = math.radians(-18 + i * 6)
            for j in range(4):
                ph = ((t * 0.6 + j / 4) % 1) * k
                F.put(light_dot(c, 18), x0 + 520 * ph * math.cos(a), y0 + 520 * ph * math.sin(a) + 40)


d1 = talk2("BONJOUR PLIC !", [
    ("mini", "Regarde qui revient nous voir ! Tu te souviens de lui ?"),
    ("plic", "Plic ! C'est moi, Plic la goutte d'eau ! Aujourd'hui, je vais te montrer mon plus beau tour de magie."),
    ("mini", "Plic, la lumière du Soleil, elle a quelle couleur ?"),
    ("plic", "On dirait qu'elle est blanche… mais en vrai, elle cache plein de couleurs mélangées ensemble !"),
    ("plic", "Rouge, orange, jaune, vert, bleu, indigo et violet. Toutes cachées dans la lumière blanche !"),
    ("mini", "Toutes ces couleurs, cachées dans un rayon de soleil ? On vérifie tout de suite !"),
], lambda: bg_atelier(0), {"plic": who("plic", x=340, y=1010, sc=0.95)},
    extras=white_fx, lab_bg="#1c7ed6", chips_x=1300, chips_y0=760,
    chip_items=[(3, "La lumière blanche cache des couleurs", "#7048e8")])


# ---- 2. Expérience 1 : le verre d'eau
def exp1_actor(world, S, t, shift):
    pop(world, glass_water(330), 820, 790, t, S.cue(1) - 0.2, anchor="b", rot=math.sin(t * 2) * 1.5)
    pop(world, paper(380), 1060, 860, t, S.cue(2) - 0.2, rot=-3)
    if t > S.cue(3) - 0.2:
        world.put(art.sun(190), 250, 290, rot=(t * 15) % 360)


e1 = topic2("EXPÉRIENCE 1 : LE VERRE D'EAU", [
    "Première expérience : le verre d'eau magique !",
    "Il te faut un verre transparent, rempli d'eau,",
    "une feuille de papier blanc,",
    "et un beau rayon de soleil, qui entre par la fenêtre.",
    "Avec un adulte, pose le verre au bord d'une table, en plein soleil. Et place la feuille blanche par terre, juste en dessous.",
    "Ensuite, bouge doucement la feuille, ou le verre… et cherche bien sur le papier !",
], lambda: bg_atelier(0), exp1_actor, lab_bg="#f08c00", chips_x=1540, chips_y0=400,
    chip_items=[(1, "1 verre d'eau", "#1c7ed6"), (2, "1 feuille blanche", "#7048e8"), (3, "Du soleil", "#f08c00")])


# ---- 3. Résultat 1
def res1_fx(F, S, t):
    gx = 1000
    F.put(glass_water(330), gx, 790, anchor="b")
    F.put(paper(420), 1060, 900, rot=-3)
    F.put(art.sun(150), 1700, 150, rot=(t * 15) % 360)
    k = ease_in_out(prog(t, S.cue(0) + 0.6, 1.5))
    if k > 0:
        # le rayon blanc qui traverse le verre puis s'ouvre en éventail
        for j in range(4):
            ph = (t * 0.7 + j / 4) % 1
            F.put(light_dot("#fff3bf", 16), 1700 - (1700 - gx - 60) * ph, 200 + (560 - 200) * ph, alpha=k)
        F.put(spot(int(255 * k), 300), 1070, 895, rot=-3)
    if S.cue(3) - 0.2 < t:
        kk = back_out(prog(t, S.cue(3) - 0.2, 0.5))
        for i, c in enumerate(RAIN):
            F.put(light_dot(c, 14), gx + 20 + i * 14 + 30 * math.sin(t * 2 + i) * 0.2, 640 + i * 30, sc=max(0.05, kk))


d2 = talk2("UN ARC-EN-CIEL SUR LA FEUILLE !", [
    ("mini", "Oh ! Regarde la feuille ! Il y a un petit arc-en-ciel dessus !"),
    ("plic", "Tadaa ! Le verre d'eau a séparé les couleurs de la lumière blanche."),
    ("mini", "Mais comment il a fait ?"),
    ("plic", "Quand la lumière entre dans l'eau, puis en ressort, elle change un peu de chemin. Elle se plie !"),
    ("plic", "Et chaque couleur se plie un petit peu différemment. Alors les couleurs se séparent… et s'étalent, côte à côte !"),
    ("mini", "Le rouge se plie le moins, et le violet se plie le plus. C'est pour ça qu'ils sont toujours aux deux bouts !"),
], lambda: bg_atelier(1), {"plic": who("plic", x=300, y=1010, sc=0.8)}, extras=res1_fx, lab_bg="#e64980",
    chips_x=1450, chips_y0=470, mini_pos=(W - 150, H - 140),
    chip_items=[(3, "La lumière se plie dans l'eau", "#1c7ed6")],
    fact=(5, "Le rouge se plie le moins, le violet se plie le plus : c'est pour ça que les couleurs sont toujours rangées dans le même ordre."),
    fact_cx=1150)


# ---- 4. Les 7 couleurs
def colors_actor(world, S, t, shift):
    rb = rainbow(560, 40, 255)
    k = ease_in_out(prog(t, 0.6, 1.4))
    world.put(rb, 760, 860 - rb.height / 2 + (1 - k) * 600)
    for i in range(7):
        c0 = S.cue(1) + i * 0.55
        if t > c0:
            kk = back_out(prog(t, c0, 0.5), 2.2)
            world.put(label(RAIN_N[i], 52, RAIN[i]), 1520, 230 + i * 104, sc=max(0.05, kk))


e_cols = topic2("LES 7 COULEURS", [
    "Voici les couleurs de l'arc-en-ciel, toujours dans le même ordre.",
    "Rouge, orange, jaune, vert, bleu, indigo, violet ! L'indigo, c'est un bleu très foncé, presque violet.",
    "Le rouge est toujours en haut, à l'extérieur de l'arc. Et le violet est toujours en bas, à l'intérieur.",
    "En vrai, les couleurs se mélangent tout doucement de l'une à l'autre. Il y a bien plus de sept nuances ! Mais on en nomme sept, par habitude.",
    "Un petit truc pour s'en souvenir : chante-les avec moi ! Rouge, orange, jaune, vert, bleu, indigo, violet !",
], lambda: bg_pluie(0), colors_actor, lab_bg="#ae3ec9", mini_pos=(W - 150, H - 130))


# ---- 5. Zézette et les couleurs invisibles
def bee_fx(F, S, t):
    drift_clouds(F, t, 2, 120, seed=4, scale=0.6)
    if t > S.cue(3) - 0.2:
        # une fleur avec ses dessins "ultraviolets" (montrés en violet)
        x, y = 1150, 860
        pop(F, art.flower(260, "#ffd43b", "#ff922b"), x, y, t, S.cue(3) - 0.2, anchor="b")
        if t > S.cue(4) - 0.2:
            kk = ease_in_out(prog(t, S.cue(4) - 0.2, 0.8))
            for i in range(8):
                a = 2 * math.pi * i / 8
                F.put(_uv_mark(), x + 62 * math.cos(a), y - 260 + 62 * math.sin(a), rot=-math.degrees(a) - 90, alpha=kk)


@lru_cache(None)
def _uv_mark():
    p = Pen(60, 30, 3)
    p.ell(30, 15, 26, 8, (174, 62, 201, 230))
    return p.done()


d3 = talk2("ZÉZETTE ET LES COULEURS", [
    ("zezette", "Bzzz ! Bonjour, c'est Zézette ! Moi aussi, j'adore les couleurs… mais je ne les vois pas comme toi !"),
    ("mini", "Ah bon ? Qu'est-ce que tu vois de différent, Zézette ?"),
    ("zezette", "Le rouge, je ne le vois pas bien : pour moi, il paraît tout sombre. Mais je vois une couleur que toi, tu ne peux pas voir : l'ultraviolet !"),
    ("zezette", "Elle se cache juste après le violet. Et beaucoup de fleurs ont des dessins ultraviolets sur leurs pétales."),
    ("zezette", "Pour moi, ces dessins sont comme des flèches qui disent : le nectar, c'est par ici ! Bzzz !"),
    ("mini", "Des panneaux secrets, rien que pour les abeilles !"),
], lambda: bg_jardin(), {"zezette": who("zezette", x=420, y=760, sc=0.9)}, extras=bee_fx, lab_bg="#f08c00",
    chips_x=1430, chips_y0=300,
    chip_items=[(2, "Le rouge ? Tout sombre !", "#e03131"), (3, "Elle voit l'ultraviolet", "#ae3ec9")])


# ---- 6. Expérience 2 : le CD
def exp2_actor(world, S, t, shift):
    ang = int((t * 40) % 360) // 10 * 10
    pop(world, cd(320, ang), 900, 560, t, S.cue(1) - 0.2, rot=math.sin(t * 1.2) * 10)
    pop(world, flashlight(280), 470, 640, t, S.cue(2) - 0.2, rot=-20)
    if t > S.cue(4) - 0.2:
        k = ease_in_out(prog(t, S.cue(4) - 0.2, 1.0))
        # le reflet coloré sur le mur
        for i, c in enumerate(RAIN):
            world.put(light_dot(c, 30), 1380 + i * 52, 420 - i * 16 + 10 * math.sin(t * 2 + i), alpha=k)


e2 = topic2("EXPÉRIENCE 2 : LE CD ARC-EN-CIEL", [
    "Deuxième expérience, dans le noir : le CD arc-en-ciel !",
    "Il te faut un vieux CD, ou un vieux DVD,",
    "et une lampe de poche.",
    "Ferme les volets, pour que la pièce soit sombre. Puis éclaire la face brillante du CD avec la lampe.",
    "Penche doucement le CD… Regarde ! Des couleurs apparaissent, et elles dansent même sur le mur !",
    "Attention : on n'envoie jamais la lumière dans les yeux de quelqu'un. Et tout à l'heure, on fabrique un vrai arc-en-ciel dans le jardin… avant le quiz !",
], bg_sombre, exp2_actor, lab_bg="#5c4ad6", chips_x=1500, chips_y0=640, mini_pos=(160, H - 140),
    chip_items=[(1, "1 vieux CD", "#868e96"), (2, "1 lampe de poche", "#1c7ed6")])


# ---- 7. Paolo le paon
def paon_fx(F, S, t):
    if t > S.cue(2) - 0.2:
        pop(F, cd(240, int(t * 30) % 36 * 10), 1040, 470, t, S.cue(2) - 0.2)
    if t > S.cue(4) - 0.2:
        pop(F, _feather(), 1040, 800, t, S.cue(4) - 0.2, rot=math.sin(t * 2) * 6)


@lru_cache(None)
def _feather():
    p = Pen(200, 340)
    p.line([(100, 330), (100, 40)], "#e9dccb", 6)
    p.poly(rot_ell(100, 120, 70, 100, 90, 40), "#2f9e44", OL, 3)
    p.ell(100, 100, 46, 56, "#fcc419", OL, 2)
    p.ell(100, 104, 32, 38, "#20c997")
    p.ell(100, 108, 18, 22, "#1c3faa")
    return p.done()


d4 = talk2("PAOLO LE PAON", [
    ("paolo", "Bonjour, bonjour ! Je suis Paolo, le paon. Admire ma magnifique roue de plumes !"),
    ("mini", "Bonjour Paolo ! Tes plumes brillent comme le CD !"),
    ("paolo", "Bien vu ! Sur un CD, il y a des milliers de petits sillons, si fins qu'on ne les voit pas. Ils séparent les couleurs de la lumière."),
    ("paolo", "Et mes plumes font presque pareil ! Elles sont couvertes de toutes petites structures qui jouent avec la lumière."),
    ("paolo", "D'ailleurs, chut, c'est un secret : la couleur cachée dans mes plumes est… brune ! Le bleu et le vert brillant, c'est la lumière qui les fabrique !"),
    ("mini", "Et ces ronds sur tes plumes, on dirait des yeux !"),
    ("paolo", "Ce sont mes ocelles ! Quand je fais la roue, c'est pour être le plus beau du jardin. Hé hé !"),
], bg_jungle, {"paolo": who("paolo", x=470, y=1040, sc=1.05)}, extras=paon_fx, lab_bg="#1971c2",
    chips_x=1540, chips_y0=260,
    chip_items=[(2, "Des sillons minuscules", "#868e96"), (4, "Sa vraie couleur ? Brune !", "#8d5524"),
                (6, "Les ocelles", "#2f9e44")])


# ---- 8. Expérience 3 : au jardin
def exp3_actor(world, S, t, shift):
    if t > S.cue(1) - 0.2:
        pop(world, sprayer(300), 760, 1010, t, S.cue(1) - 0.2, anchor="b")
    if t > S.cue(3) - 0.2:
        k = ease_in_out(prog(t, S.cue(3) - 0.2, 1.0))
        world.put(mist(50, int(t * 6) % 4), 1180, 560, alpha=k)
        if t > S.cue(4) - 0.2:
            kk = ease_in_out(prog(t, S.cue(4) - 0.2, 1.2))
            rb = rainbow(300, 22, int(230 * kk))
            world.put(rb, 1200, 640 - rb.height / 2)


e3 = topic2("EXPÉRIENCE 3 : L'ARC-EN-CIEL DU JARDIN", [
    "Troisième expérience, la plus belle : un vrai arc-en-ciel, dans le jardin !",
    "Il te faut un pulvérisateur d'eau, ou un tuyau d'arrosage avec un jet en pluie fine, et un jour de grand soleil.",
    "Choisis le matin, ou la fin de l'après-midi, quand le Soleil est assez bas. Mets-toi dos au Soleil. Ton ombre est devant toi !",
    "Avec un adulte, envoie une pluie de toutes petites gouttes devant toi, vers le haut.",
    "Et regarde dans les gouttes… Un arc-en-ciel ! Ne regarde jamais le Soleil en face : il est derrière toi, et c'est très bien comme ça.",
], lambda: bg_jardin(False), exp3_actor, lab_bg="#2b8a3e", chips_x=560, chips_y0=330, mini_pos=(W - 160, H - 140),
    chip_items=[(1, "Un pulvérisateur", "#1c7ed6"), (2, "Dos au Soleil !", "#f08c00")])


# ---- 9. Et dans le ciel ?
def sky_fx(F, S, t):
    st = 0
    for i, c in enumerate((1, 2, 3)):
        if t > S.cue(c) - 0.2:
            st = i + 1
    if st:
        F.put(big_drop(st), 1150, 560, sc=0.82, alpha=1 - ease_in_out(prog(t, S.cue(5) - 0.5, 0.4)))
    if t > S.cue(5) - 0.2:
        k = back_out(prog(t, S.cue(5) - 0.2, 0.6))
        F.put(rainbow(260, 22, 240, full=True), 1150, 540, sc=max(0.05, k))
        F.put(plane(240), 1150 + 330 * math.cos(t * 0.8), 540 + 150 * math.sin(t * 0.8))


d5 = talk2("ET DANS LE CIEL ?", [
    ("mini", "Plic, et le grand arc-en-ciel dans le ciel, comment il se forme ?"),
    ("plic", "Grâce à mes copines les gouttes de pluie ! Chaque goutte fait comme ton verre d'eau. Regarde : la lumière du Soleil entre dans la goutte…"),
    ("plic", "elle rebondit au fond de la goutte, comme sur un miroir…"),
    ("plic", "et elle ressort de l'autre côté, séparée en couleurs ! Des millions de gouttes font ça en même temps."),
    ("mini", "Voilà pourquoi il faut le Soleil derrière soi, et la pluie devant !"),
    ("plic", "Et tu sais quoi ? Un arc-en-ciel est en vrai un cercle ! Le sol en cache le bas. Mais depuis un avion, on peut parfois le voir tout rond !"),
], lambda: bg_pluie(0), {"plic": who("plic", x=280, y=1010, sc=0.75)}, extras=sky_fx,
    lab_bg="#1098ad", chips_x=1500, chips_y0=900, mini_pos=(W - 150, 220),
    chip_items=[(4, "Soleil derrière, pluie devant", "#f08c00")])


# ---- 10. Le double arc-en-ciel
def double_actor(world, S, t, shift):
    x = 300 - shift * 120
    sx, sy, rot, hop = dance_params(S, t, 0.3)
    world.put(PLIC(blinking(t, 2), "smile"), x, 1000 - hop, 0.55, anchor="b")
    if t > S.cue(4) - 0.2:
        pop(world, _walker(), 1330 + 60 * math.sin(t), 1000, t, S.cue(4) - 0.2, anchor="b")


@lru_cache(None)
def _walker():
    """Un petit arc-en-ciel et une flèche : il recule quand on avance."""
    img = Image.new("RGBA", (440, 300), (0, 0, 0, 0))
    rb = rainbow(180, 18, 230)
    img.alpha_composite(rb, ((440 - rb.width) // 2, 10))
    p = Pen(440, 300)
    p.poly([(60, 250), (330, 250), (330, 225), (400, 262), (330, 299), (330, 274), (60, 274)], "#ffffff", OL, 3)
    img.alpha_composite(p.done())
    return img


e_double = topic2("UN DOUBLE ARC-EN-CIEL !", [
    "Parfois, on a de la chance : il y a deux arcs-en-ciel en même temps !",
    "Le deuxième est plus grand, plus pâle… et ses couleurs sont rangées à l'envers ! Le rouge est en bas, et le violet en haut.",
    "Pourquoi ? Parce que, dans les gouttes, la lumière a rebondi deux fois au lieu d'une.",
    "Autre secret : chaque personne voit son propre arc-en-ciel, venu de ses propres gouttes !",
    "Et si tu marches vers lui, il recule… Personne ne peut toucher le pied d'un arc-en-ciel !",
], lambda: bg_pluie(2), double_actor, lab_bg="#7048e8", chips_x=1480, chips_y0=930, mini_pos=(W - 150, H - 130),
    chip_items=[(1, "Couleurs à l'envers !", "#e03131")],
    fact=(3, "Chacun voit son propre arc-en-ciel : ton voisin, à côté de toi, en voit un autre, fait par d'autres gouttes !"),
    fact_cx=1120)


# ---- 11. Iris le caméléon
IRIS_SEQ = [(0, "vert"), (3, "turquoise"), (4, "brun"), (5, "orange"), (7, "vert")]


def iris_fx(F, S, t):
    col = "vert"
    for ci, c in IRIS_SEQ:
        if t >= S.cue(ci) - 0.1:
            col = c
    IRIS_NOW[0] = col
    if t > S.cue(5) - 0.2 and t < S.cue(7) - 0.2:
        for i in range(3):   # des petits cristaux qui brillent
            ph = (t * 0.7 + i / 3) % 1
            F.put(art.mini_star(40, RAIN[(i * 2) % 7]), 520 + i * 60, 460 - ph * 120, alpha=math.sin(ph * math.pi))


d6 = talk2("IRIS LE CAMÉLÉON", [
    ("iris", "Coucou ! Je suis Iris, le caméléon. Moi, je n'ai pas besoin de la pluie pour changer de couleur !"),
    ("mini", "Bonjour Iris ! Tu changes de couleur pour te cacher, c'est ça ?"),
    ("iris", "Pas vraiment ! Je change surtout de couleur pour montrer comment je me sens, aux autres caméléons."),
    ("iris", "Quand je suis tout content, ou que je fais le fier, je deviens plein de couleurs vives !"),
    ("iris", "Quand j'ai froid, je fonce un peu : une couleur sombre attrape mieux la chaleur du Soleil."),
    ("iris", "Mon secret ? Dans ma peau, il y a de minuscules cristaux. Quand je les écarte ou les rapproche, ils renvoient d'autres couleurs !"),
    ("mini", "Encore la lumière qui joue ! Et tes yeux, ils bougent chacun de leur côté ?"),
    ("iris", "Oui ! Un œil regarde devant, l'autre derrière. Pratique pour voir tout autour !"),
], bg_jungle, {"iris": who("iris", x=420, y=600, sc=0.85)}, extras=iris_fx, lab_bg="#2b8a3e",
    chips_x=1420, chips_y0=300,
    chip_items=[(2, "Il montre ce qu'il ressent", "#e64980"), (4, "Sombre = plus chaud", "#8d5524"),
                (5, "Des cristaux dans la peau", "#1098ad"), (7, "Des yeux indépendants", "#7048e8")])


# ---- 12. Récap
def recap_fx(F, S, t):
    IRIS_NOW[0] = "turquoise" if (t // 2) % 2 else "vert"
    drift_clouds(F, t, 2, 120, seed=7, scale=0.5)


d7 = talk2("RÉCAPITULONS !", [
    ("mini", "On récapitule avec toute la bande des couleurs !"),
    ("plic", "La lumière blanche du Soleil cache sept couleurs. L'eau peut les séparer, en pliant la lumière !"),
    ("zezette", "Rouge, orange, jaune, vert, bleu, indigo, violet ! Et l'ultraviolet, que je suis la seule à voir ici. Bzzz !"),
    ("paolo", "Un vieux CD sépare aussi les couleurs, grâce à ses sillons minuscules. Comme mes plumes !"),
    ("plic", "Pour voir un arc-en-ciel : le Soleil derrière toi, et des gouttes d'eau devant toi."),
    ("iris", "Et moi, je change de couleur pour dire ce que je ressens !"),
    ("mini", "Bravo à tous ! Et maintenant… le quiz !"),
], lambda: bg_pluie(1), {
    "plic": who("plic", x=260, y=1020, sc=0.48),
    "zezette": who("zezette", x=640, y=830, sc=0.45),
    "paolo": who("paolo", x=1060, y=1040, sc=0.55),
    "iris": who("iris", x=1480, y=1020, sc=0.55, flip=True),
}, extras=recap_fx, lab_bg="#e8590c", mini_pos=(W - 150, 330))

# ---- quiz
q1 = quiz2(1, "Quelle couleur est en haut de l'arc-en-ciel ?", ["Le violet", "Le vert", "Le rouge"], 2, [
    "Question numéro un ! Quelle couleur est tout en haut de l'arc-en-ciel ? Le violet, le vert, ou le rouge ?",
    "Le rouge ! Il est toujours en haut, à l'extérieur de l'arc. Le violet est en bas.",
])
q2 = quiz2(2, "Pour voir un arc-en-ciel, où est le Soleil ?", ["Devant moi", "Derrière moi", "Sous mes pieds"], 1, [
    "Question numéro deux ! Pour voir un arc-en-ciel, où doit être le Soleil ? Devant toi, derrière toi, ou sous tes pieds ?",
    "Derrière toi ! Le Soleil dans le dos, et les gouttes d'eau devant toi.",
])
q3 = quiz2(3, "Que cache la lumière blanche ?", ["Du chocolat", "Des couleurs", "Du vent"], 1, [
    "Dernière question ! Que cache la lumière blanche du Soleil ? Du chocolat, des couleurs, ou du vent ?",
    "Des couleurs ! Toutes les couleurs de l'arc-en-ciel, mélangées ensemble.",
])


def out_fx(F, S, t):
    IRIS_NOW[0] = ["vert", "turquoise", "orange"][int(t // 1.5) % 3]


s_out = outro2([
    "Bravo, petit chasseur d'arcs-en-ciel ! Tu sais maintenant que la lumière cache toutes les couleurs.",
    "La prochaine fois qu'il pleut et que le Soleil revient, mets-toi dos au Soleil… et ouvre grand les yeux !",
    "Plic, Zézette, Paolo et Iris te disent : à très vite sur MiniWonder !",
], lambda: bg_pluie(1), parade=[(lambda b: PLIC(b), 0.5), (lambda b: ZEZETTE(b), 0.42), (lambda b: PAOLO(b), 0.45),
                                (lambda b: IRIS(b), 0.5)], extras=out_fx)

SCENES = [s_intro, d1, e1, d2, e_cols, d3, e2, d4, e3, d5, e_double, d6, d7, q1, q2, q3, s_out]

STYLE = 2  # len(published.videos) % 4 = 14 % 4
NAME = "MiniWonder_15_Arc_en_ciel"
OUT = "/home/claude/mw/out/arc-en-ciel"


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
