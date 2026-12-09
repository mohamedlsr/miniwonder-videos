"""Épisode 21 (exploration) : La météo, pluie, vent, orage et neige.
Mini présente la météo comme une grande émission : le Soleil moteur, les nuages (Cumulo et Plic parlent),
la pluie (Lento l'escargot et Croâline la grenouille), le vent (Alba l'albatros, nouvelle), l'orage
(Truffe le chien compte les secondes), la neige (Flocon, Caramel l'écureuil et Roupille la marmotte, nouvelle),
comment on prévoit la météo, récap, quiz."""
import math, random, os, sys
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep02_eau import cumulo
from ep05_cinq_sens import chien
from ep14_dents import escargot
from ep13_foret import ecureuil
from ep11_banquise import flocon
from ep20_metamorphose import grenouille, arrow_r

OL = "#3a2e2a"


# ================================================================ décors
def _tree(p, x, y, s=1.0, col="#40c057", snow=False):
    p.rect(x - 14 * s, y - 70 * s, x + 14 * s, y, 6, "#8d5a32", OL, 3)
    for k, (w, h) in enumerate(((95, 90), (75, 80), (52, 70))):
        yy = y - 60 * s - k * 60 * s
        p.poly([(x - w * s, yy), (x, yy - h * s * 1.4), (x + w * s, yy)], col, OL, 4)
        if snow:
            p.poly([(x - w * s * 0.45, yy - h * s * 0.75), (x, yy - h * s * 1.4), (x + w * s * 0.45, yy - h * s * 0.75)],
                   "#ffffff")


@lru_cache(None)
def bg_meteo(v=0):
    """La prairie de la météo. v=0 grand soleil, v=1 ciel gris après la pluie, v=2 jour de vent."""
    top, bot = (("#5cc3ff", "#dff4ff"), ("#9fb3c8", "#e9eef3"), ("#74c0fc", "#e7f5ff"))[v]
    img = to_img(vgrad(top, bot))
    p = Pen(W, H, 2)
    hills(p, 760, 55, ("#b2f2bb", "#a9c7b0", "#c0eb75")[v], 3 + v, 0.7)
    hills(p, 840, 40, ("#8ce99a", "#8fb39a", "#a9e34b")[v], 6 + v, 1.2)
    p.rect(0, 900, W, H, 0, ("#69db7c", "#5f9e6e", "#82c91e")[v])
    hills(p, 905, 12, ("#51cf66", "#4f8a5e", "#74b816")[v], 9, 2.0)
    for x, s in ((70, 1.1), (190, 0.8), (1860, 0.9)):
        _tree(p, x, 905, s, ("#37b24d", "#3f7d52", "#5c940d")[v])
    # petite mare à gauche
    p.ell(430, 985, 230, 45, ("#4dabf7", "#7a9bb5", "#4dabf7")[v], OL, 4)
    p.ell(380, 975, 90, 12, (255, 255, 255, 120))
    if v == 1:
        for x, y, rx in ((900, 1010, 120), (1300, 1040, 90)):
            p.ell(x, y, rx, rx * 0.2, "#7a9bb5", OL, 3)
    rnd = random.Random(30 + v)
    for _ in range(30):
        x, y = rnd.uniform(0, W), rnd.uniform(930, H)
        p.circ(x, y, rnd.uniform(3, 6), ("#2f9e44", "#3d6b4a", "#5c940d")[v])
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_mer():
    """L'océan du Sud, terrain de jeu d'Alba."""
    img = to_img(vgrad("#4dabf7", "#e7f5ff"))
    p = Pen(W, H, 2)
    p.circ(1500, 170, 80, (255, 236, 153, 140))
    p.circ(1500, 170, 58, "#ffe066")
    p.ell(300, 640, 260, 60, "#a9e34b", OL, 3)   # petite île au loin
    p.rect(0, 640, W, H, 0, "#1c7ed6")
    for row in range(8):
        y = 680 + row * 55
        col = ("#339af0", "#228be6", "#1971c2")[row % 3]
        for x0 in range(-80, W + 80, 160):
            xx = x0 + (row % 2) * 80
            p.arc(xx, y, 70, 22, 200, 340, col, 8)
            p.arc(xx, y - 4, 40, 10, 210, 330, (255, 255, 255, 140), 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_salon():
    """Un salon douillet ; par la fenêtre, l'orage (on est bien à l'abri)."""
    img = to_img(vgrad("#ffe8cc", "#fff4e6"))
    p = Pen(W, H, 2)
    for x in range(0, W, 120):   # papier peint à rayures douces
        p.rect(x, 0, x + 60, 860, 0, (255, 214, 165, 90))
    # fenêtre
    p.rect(110, 120, 730, 650, 18, "#8d5a32", OL, 6)
    p.rect(130, 140, 710, 630, 10, "#5c6d99")
    for cx, cy, r in ((250, 230, 90), (380, 200, 110), (520, 230, 95), (640, 260, 70)):
        p.circ(cx, cy, r, "#7d89a8")
    rnd = random.Random(4)
    for _ in range(40):
        x, y = rnd.uniform(140, 700), rnd.uniform(300, 620)
        p.line([(x, y), (x - 8, y + 26)], (200, 220, 255, 200), 3)
    p.rect(410, 130, 430, 640, 0, "#8d5a32")
    p.rect(120, 375, 720, 395, 0, "#8d5a32")
    # rideaux
    for x0, s in ((60, 1), (780, -1)):
        p.poly([(x0, 90), (x0 + s * 120, 90), (x0 + s * 70, 700), (x0 - s * 10, 700)], "#ff8787", OL, 4)
    p.rect(40, 80, 800, 105, 12, "#c92a2a", OL, 3)
    # sol et tapis
    p.rect(0, 860, W, H, 0, "#c08552")
    for y in range(880, H, 50):
        p.line([(0, y), (W, y)], (140, 90, 50, 120), 3)
    p.ell(1050, 1000, 520, 70, "#74c0fc", OL, 4)
    p.ell(1050, 1000, 420, 52, "#a5d8ff")
    # lampe
    p.rect(1560, 520, 1580, 860, 0, "#868e96")
    p.poly([(1490, 520), (1650, 520), (1610, 400), (1530, 400)], "#ffd43b", OL, 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_orage():
    """Un gros nuage d'orage au-dessus de la campagne (vu de loin, sans danger)."""
    img = to_img(vgrad("#5f6c9c", "#b7c0dc"))
    p = Pen(W, H, 2)
    hills(p, 820, 45, "#6d8b74", 5, 0.8)
    p.rect(0, 900, W, H, 0, "#4f7a5a")
    hills(p, 905, 12, "#466e51", 9, 2.0)
    for x, s in ((90, 1.0), (1500, 0.8), (1840, 1.1)):
        _tree(p, x, 905, s, "#2f6b3f")
    # le cumulonimbus en forme d'enclume
    p.ell(640, 135, 470, 85, "#c5cbe0", OL, 5)
    for cx, cy, r in ((420, 330, 150), (640, 250, 190), (860, 320, 160), (540, 420, 140), (760, 430, 150),
                      (320, 450, 110), (960, 450, 110)):
        p.circ(cx, cy, r + 6, OL)
    for cx, cy, r in ((420, 330, 150), (640, 250, 190), (860, 320, 160), (540, 420, 140), (760, 430, 150),
                      (320, 450, 110), (960, 450, 110)):
        p.circ(cx, cy, r, "#aab3cf")
    p.ell(640, 135, 462, 78, "#c5cbe0")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_neige():
    """Forêt sous la neige, avec le terrier de Roupille."""
    img = to_img(vgrad("#a5c8e8", "#eef6ff"))
    p = Pen(W, H, 2)
    hills(p, 760, 50, "#f1f3f5", 4, 0.7)
    for x, s in ((120, 1.2), (480, 0.7), (1220, 0.8), (1860, 1.1), (1640, 0.7)):
        _tree(p, x, 830, s, "#2b8a3e", snow=True)
    hills(p, 840, 30, "#ffffff", 7, 1.1)
    p.rect(0, 900, W, H, 0, "#ffffff")
    hills(p, 905, 10, "#e9f2fb", 9, 2.0)
    # terrier
    p.ell(330, 1000, 210, 120, "#f8f9fa", OL, 5)
    p.ell(330, 1010, 120, 75, "#5c3d2e", OL, 4)
    rnd = random.Random(12)
    for _ in range(30):
        p.circ(rnd.uniform(0, W), rnd.uniform(920, H), rnd.uniform(3, 6), "#d0e3f5")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_arc():
    """Fin : le beau temps revient, avec un arc-en-ciel."""
    img = bg_meteo(0).convert("RGBA")
    p = Pen(W, H, 2)
    for i, col in enumerate(("#ff6b6b", "#ffa94d", "#ffe066", "#69db7c", "#4dabf7", "#845ef7")):
        p.arc(W / 2, 980, 900 - i * 34, 760 - i * 34, 180, 360, col, 34)
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ personnages
@lru_cache(None)
def alba(blink=False, mouth_state="smile"):
    """Alba l'albatros, ailes grandes ouvertes, vue de face."""
    p = Pen(900, 420)
    for s in (-1, 1):
        X = lambda x: 450 + s * (450 - x)
        p.poly([(X(440), 175), (X(270), 135), (X(80), 150), (X(8), 178), (X(70), 205), (X(270), 222), (X(440), 240)],
               "#ffffff", OL, 5)
        p.poly([(X(440), 175), (X(270), 135), (X(80), 150), (X(8), 178), (X(80), 182), (X(270), 168), (X(440), 200)],
               "#495057")
        p.line([(X(440), 175), (X(270), 135), (X(80), 150), (X(8), 178)], OL, 5)
    p.poly([(410, 320), (450, 380), (490, 320)], "#ced4da", OL, 4)   # queue
    p.ell(450, 265, 118, 92, "#ffffff", OL, 5)
    for s in (-1, 1):   # pattes palmées repliées
        p.poly([(450 + s * 40, 340), (450 + s * 20, 372), (450 + s * 62, 372)], "#ffc9c9", OL, 3)
    p.circ(450, 150, 92, "#ffffff", OL, 5)
    for s in (-1, 1):   # sourcils gris
        p.arc(450 + s * 36, 128, 26, 14, 200, 340, "#868e96", 6)
    eye(p, 414, 142, 15, closed=blink)
    eye(p, 486, 142, 15, closed=blink)
    cheek(p, 392, 178, 13)
    cheek(p, 508, 178, 13)
    # bec rose à pointe jaune
    if mouth_state == "open":
        p.ell(450, 182, 24, 26, "#f7a8b8", OL, 4)
        p.ell(450, 232, 20, 16, "#f7a8b8", OL, 4)
        p.ell(450, 210, 16, 10, "#6b2333")
        p.circ(450, 244, 9, "#ffd43b")
    else:
        p.ell(450, 198, 24, 44, "#f7a8b8", OL, 4)
        p.circ(450, 236, 10, "#ffd43b")
        p.arc(450, 218, 22, 10, 20, 160, OL, 3)
    return p.done()


@lru_cache(None)
def marmotte(blink=False, mouth_state="smile"):
    """Roupille la marmotte, toute ensommeillée, avec son bonnet de nuit."""
    p = Pen(420, 470)
    fur, belly = "#a8743f", "#e6c79c"
    p.ell(210, 330, 140, 135, fur, OL, 6)
    p.ell(210, 355, 88, 95, belly)
    for s in (-1, 1):
        p.ell(210 + s * 70, 450, 48, 20, "#7a5230", OL, 4)
        p.ell(210 + s * 42, 330, 28, 40, fur, OL, 4)   # pattes avant contre le ventre
    for s in (-1, 1):
        p.circ(210 + s * 82, 92, 26, fur, OL, 5)
        p.circ(210 + s * 82, 92, 13, "#7a5230")
    p.circ(210, 165, 102, fur, OL, 6)
    p.ell(210, 205, 58, 42, belly)
    # yeux toujours mi-clos : elle a sommeil
    for s in (-1, 1):
        p.arc(210 + s * 40, 150, 18, 12, 20, 160, "#2b2b2b", 6)
    p.ell(210, 182, 17, 12, "#4a2c1d")
    cheek(p, 140, 188, 16)
    cheek(p, 280, 188, 16)
    if mouth_state == "open":
        art.mouth(p, 210, 212, 24, "open")
    else:
        p.arc(198, 204, 13, 10, 20 + 0, 160, OL, 4)
        p.arc(222, 204, 13, 10, 20, 160, OL, 4)
        p.rect(203, 212, 217, 228, 3, "#ffffff", OL, 2)
    # bonnet de nuit
    p.poly([(120, 95), (300, 95), (360, 20), (210, 40)], "#748ffc", OL, 5)
    p.rect(110, 85, 310, 112, 12, "#ffffff", OL, 4)
    p.circ(368, 18, 18, "#ffffff", OL, 4)
    return p.done()


# ---- accessoires
@lru_cache(None)
def bolt(size=1.0):
    p = Pen(200, 420, 2)
    pts = [(120, 0), (40, 200), (100, 200), (50, 420), (170, 160), (105, 160), (160, 0)]
    p.poly(pts, "#fff3bf", "#ffd43b", 8)
    return p.done().resize((int(200 * size), int(420 * size)), Image.LANCZOS)


@lru_cache(None)
def thermo(level=0.5, size=1.0):
    p = Pen(90, 330, 2)
    p.rect(25, 10, 65, 270, 20, "#ffffff", OL, 5)
    p.circ(45, 280, 38, "#ff6b6b", OL, 5)
    top = 260 - 230 * level
    p.rect(37, top, 53, 275, 6, "#ff6b6b")
    for y in range(40, 260, 30):
        p.line([(65, y), (78, y)], OL, 3)
    return p.done().resize((int(90 * size), int(330 * size)), Image.LANCZOS)


@lru_cache(None)
def windsock(phase=0):
    """Manche à air sur son mât (phase 0-3 = ondulation)."""
    p = Pen(360, 420, 2)
    p.rect(20, 40, 34, 420, 4, "#868e96", OL, 3)
    for i in range(4):
        x0 = 34 + i * 75
        dy = 8 * math.sin(phase * math.pi / 2 + i)
        h0, h1 = 44 - i * 7, 44 - (i + 1) * 7
        p.poly([(x0, 70 - h0 + dy), (x0 + 75, 70 - h1 + dy * 1.3), (x0 + 75, 70 + h1 + dy * 1.3), (x0, 70 + h0 + dy)],
               "#ff922b" if i % 2 == 0 else "#ffffff", OL, 3)
    return p.done()


@lru_cache(None)
def kite():
    p = Pen(220, 320, 2)
    p.poly([(110, 10), (200, 110), (110, 230), (20, 110)], "#ff6b81", OL, 5)
    p.poly([(110, 10), (200, 110), (110, 110)], "#ffd43b")
    p.poly([(110, 110), (20, 110), (110, 230)], "#4dabf7")
    p.line([(110, 10), (110, 230)], OL, 3)
    p.line([(20, 110), (200, 110)], OL, 3)
    for k in range(3):
        p.poly([(110, 240 + k * 26), (95, 252 + k * 26), (125, 252 + k * 26)], "#845ef7")
    return p.done()


@lru_cache(None)
def girouette(flip=False):
    """Girouette en coq stylisé (une flèche avec un empennage) sur un toit de station météo."""
    p = Pen(300, 420, 2)
    p.rect(144, 120, 156, 420, 3, "#495057", OL, 2)
    p.poly([(30, 120), (230, 120), (230, 105), (285, 128), (230, 151), (230, 136), (30, 136)], "#495057", OL, 3)
    p.poly([(30, 100), (80, 120), (80, 136), (30, 156)], "#fab005", OL, 3)
    p.line([(100, 200), (200, 200)], "#495057", 6)
    p.text((88, 200), "O", "Fredoka-Bold.ttf", 34, "#495057")
    p.text((214, 200), "E", "Fredoka-Bold.ttf", 34, "#495057")
    im = p.done()
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im


@lru_cache(None)
def abri():
    """Abri météo blanc sur pieds, avec pluviomètre à côté."""
    p = Pen(380, 360, 2)
    for x in (70, 210):
        p.rect(x, 170, x + 16, 360, 3, "#868e96", OL, 3)
    p.rect(40, 40, 250, 190, 8, "#ffffff", OL, 5)
    for y in range(60, 180, 18):
        p.line([(52, y), (238, y)], "#ced4da", 4)
    p.poly([(28, 44), (145, 0), (262, 44)], "#ffffff", OL, 5)
    # pluviomètre
    p.rect(300, 200, 312, 360, 3, "#868e96", OL, 2)
    p.rect(282, 130, 330, 205, 6, "#e7f5ff", OL, 4)
    p.rect(286, 170, 326, 201, 4, "#74c0fc")
    return p.done()


@lru_cache(None)
def ballon():
    p = Pen(200, 340, 2)
    p.ell(100, 95, 85, 92, "#ffffff", OL, 5)
    p.ell(70, 65, 18, 28, (220, 235, 255, 255))
    p.line([(100, 187), (100, 290)], OL, 3)
    p.rect(78, 285, 122, 330, 6, "#ffa94d", OL, 4)
    return p.done()


@lru_cache(None)
def satellite():
    p = Pen(360, 160, 2)
    for x0 in (10, 230):
        p.rect(x0, 45, x0 + 120, 115, 6, "#4263eb", OL, 4)
        for k in (1, 2):
            p.line([(x0 + k * 40, 45), (x0 + k * 40, 115)], "#91a7ff", 3)
    p.line([(130, 80), (230, 80)], OL, 6)
    p.rect(145, 40, 215, 120, 10, "#ffd43b", OL, 5)
    p.circ(180, 30, 14, "#ced4da", OL, 3)
    return p.done()


@lru_cache(None)
def ecran():
    """Écran d'ordinateur avec une carte météo."""
    p = Pen(380, 300, 2)
    p.rect(10, 10, 370, 230, 18, "#343a40", OL, 5)
    p.rect(28, 28, 352, 212, 8, "#a5d8ff")
    p.poly([(60, 180), (90, 80), (180, 60), (260, 110), (320, 90), (330, 190), (200, 205)], "#8ce99a", "#2b8a3e", 3)
    img_sun = art.sun(70, False)
    p.rect(170, 232, 210, 270, 4, "#495057")
    p.rect(110, 268, 270, 290, 8, "#495057", OL, 3)
    im = p.done()
    im.alpha_composite(img_sun, (90, 60))
    im.alpha_composite(art.cloud(110), (200, 90))
    return im


@lru_cache(None)
def crystal():
    p = Pen(60, 60, 2)
    p.poly([(30, 4), (52, 17), (52, 43), (30, 56), (8, 43), (8, 17)], "#e7f5ff", "#74c0fc", 4)
    return p.done()


@lru_cache(None)
def big_num_w(n):
    return letter_sprite(str(n), 150, "#4dabf7")


@lru_cache(None)
def up_arrow(col="#ff6b6b", size=120, ang=90):
    p = Pen(140, 80, 2)
    p.poly([(5, 28), (85, 28), (85, 8), (135, 40), (85, 72), (85, 52), (5, 52)], col, OL, 4)
    im = p.done().resize((size, int(size * 80 / 140)), Image.LANCZOS)
    return im.rotate(ang, resample=Image.BICUBIC, expand=True)


@lru_cache(None)
def heat_wave(col="#ffa94d"):
    p = Pen(60, 220, 2)
    pts = [(30 + 14 * math.sin(i / 3.0), 10 + i * 8) for i in range(26)]
    p.stroke(pts, col, 10, 10)
    return p.done()


# ================================================================ distribution
CUMULO = lambda b=False, m="smile": cumulo(b, m, False, 440)
PLIC = lambda b=False, m="smile": art.drop(200, m, "closed" if b else "open")
LENTO = lambda b=False, m="smile": escargot(b, m)
CROA = lambda b=False, m="smile": grenouille(b, m)
ALBA = lambda b=False, m="smile": alba(b, m)
TRUFFE = lambda b=False, m="smile": chien(b, m)
CARAMEL = lambda b=False, m="smile": ecureuil(b, m)
FLOCON = lambda b=False, m="smile": flocon(b, m)
ROUPILLE = lambda b=False, m="smile": marmotte(b, m)

CAST = {
    "cumulo": dict(fn=CUMULO, voice=(1.1, 0.96), name="Cumulo le nuage", tag="#4dabf7"),
    "plic": dict(fn=PLIC, voice=(0.97, 1.22), name="Plic la goutte d'eau", tag="#1c7ed6"),
    "lento": dict(fn=LENTO, voice="lent", name="Lento l'escargot", tag="#7048e8"),
    "croaline": dict(fn=CROA, voice=(1.06, 0.97), name="Croâline la grenouille", tag="#2f9e44"),
    "alba": dict(fn=ALBA, voice=(1.04, 1.06), name="Alba l'albatros", tag="#495057"),
    "truffe": dict(fn=TRUFFE, voice=(1.02, 1.05), name="Truffe le chien", tag="#e8590c"),
    "caramel": dict(fn=CARAMEL, voice=(0.97, 1.2), name="Caramel l'écureuil", tag="#d9480f"),
    "flocon": dict(fn=FLOCON, voice=(0.95, 1.3), name="Flocon", tag="#1c7ed6"),
    "roupille": dict(fn=ROUPILLE, voice=(1.22, 0.98), name="Roupille la marmotte", tag="#a8743f"),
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


def rain(F, t, x0, x1, y0, y1, n=26, seed=1, speed=900):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(x0, x1)
        L = y1 - y0
        y = y0 + ((rnd.uniform(0, L) + t * speed) % L)
        F.put(art.raindrop(30), x, y)


def snow(F, t, n=40, seed=3, x0=0, x1=W, y0=-40, y1=H):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(x0, x1) + 30 * math.sin(t * 1.3 + i)
        L = y1 - y0
        y = y0 + ((rnd.uniform(0, L) + t * rnd.uniform(60, 120)) % L)
        F.put(art.snowflake(int(rnd.uniform(22, 44))), x, y, rot=(t * 40 + i * 20) % 360)


def leaves(F, t, n=8, seed=6):
    rnd = random.Random(seed)
    for i in range(n):
        sp = rnd.uniform(260, 420)
        x = (rnd.uniform(0, W) + t * sp) % (W + 200) - 100
        y = rnd.uniform(250, 850) + 60 * math.sin(t * 2 + i)
        F.put(_leaf_sp(i % 3), x, y, rot=(t * 200 + i * 50) % 360)


@lru_cache(None)
def _leaf_sp(c=0):
    p = Pen(60, 40, 2)
    p.poly(rot_ell(30, 20, 26, 12, 0), ("#69db7c", "#ffa94d", "#fab005")[c], OL, 2)
    return p.done()


# ================================================================ scènes
def intro_fx(F, S, t):
    drift_clouds(F, t, 2, 150, seed=1, scale=0.55)
    sun2(F, S, t, 1700, 230, 170)
    F.put(cumulo(blinking(t, 4), "smile", True, 260), 1690, 820 + 10 * math.sin(t * 1.5))
    rain(F, t, 1600, 1790, 900, 1080, 8, seed=2)


s_intro = intro2("La météo !", [
    "Pourquoi voit-on l'éclair avant d'entendre le tonnerre ? Reste jusqu'au bout : tu sauras même calculer à quelle distance est un orage !",
    "Coucou, c'est Mini ! Bienvenue dans le grand bulletin météo de MiniWonder !",
    "Soleil, nuages, pluie, vent, orage et neige : mes amis les animaux vont tout nous expliquer. C'est parti !",
], lambda: bg_meteo(0), title_cue=1, extras=intro_fx, title_ol="#1971c2")


# ---- 1. le Soleil, moteur de la météo
def soleil_actor(world, S, t, shift):
    dx = -150 * shift
    sun2(world, S, t, 330 + dx, 330, 240)
    if t > S.cue(1) - 0.2:   # chaleur qui descend
        for i in range(4):
            u = ((t * 0.5 + i / 4) % 1.0)
            world.put(heat_wave(), 480 + i * 110 + dx, 380 + u * 380, alpha=1 - u, sc=0.9)
    if t > S.cue(2) - 0.2:   # l'eau de la mare s'évapore
        for i in range(3):
            u = ((t * 0.35 + i / 3) % 1.0)
            world.put(art.steam(60), 360 + i * 70 + dx * 0.5, 930 - u * 260, alpha=(1 - u) * 0.9)
        pop(world, label("Vapeur d'eau", 42, "#1c7ed6"), 430 + dx * 0.5, 610, t, S.cue(2) + 0.6)
    if t > S.cue(3) - 0.2:   # l'air chaud monte
        for i in range(3):
            u = ((t * 0.4 + i / 3) % 1.0)
            world.put(up_arrow("#ff6b6b", 120, 90), 900 + i * 120 + dx, 820 - u * 320, alpha=1 - u * 0.8)


e_soleil = topic2("LE SOLEIL, CHEF DE LA MÉTÉO", [
    "Tout commence là-haut, avec le Soleil !",
    "Ses rayons chauffent le sol, la mer, les lacs… et l'air.",
    "Avec la chaleur, un peu d'eau des mares et des océans se transforme en vapeur invisible, qui s'envole dans le ciel.",
    "Et l'air réchauffé, plus léger, monte vers le haut, comme une montgolfière.",
    "Sans le Soleil, il n'y aurait ni vent, ni nuages, ni pluie !",
], lambda: bg_meteo(0), soleil_actor, lab_bg="#f08c00", chips_x=1460, chips_y0=330,
    extras=lambda F, S, t: drift_clouds(F, t, 2, 120, seed=3, scale=0.5),
    chip_items=[(1, "Il chauffe tout", "#f08c00"), (2, "L'eau s'évapore", "#1c7ed6"), (3, "L'air chaud monte", "#e03131")],
    fact=(4, "Le Soleil fait « marcher » la météo : il chauffe l'air et l'eau, et tout se met en mouvement !"),
    fact_cx=1300)


# ---- 2. Cumulo et Plic : les nuages
def cumulo_fx(F, S, t):
    drift_clouds(F, t, 2, 110, seed=8, scale=0.45)
    if t > S.cue(4) - 0.2:
        for i in range(10):
            a = t * 0.8 + i * 0.63
            pop(F, art.raindrop(26), 650 + 170 * math.cos(a) * (0.5 + 0.5 * (i % 2)),
                400 + 60 * math.sin(a * 1.3), t, S.cue(4) - 0.2 + i * 0.05, 0.8)


d_cumulo = talk2("CUMULO, LE NUAGE", [
    ("mini", "Oh ! Voici un ami tout doux qui flotte dans le ciel. Bonjour, Cumulo !"),
    ("cumulo", "Bonjour les enfants ! Je suis Cumulo, le nuage. Vous croyez que je suis fait de coton ?"),
    ("plic", "Non ! Il est fait de milliards de gouttelettes d'eau, toutes petites ! Comme moi, en plus petit !"),
    ("cumulo", "Bravo, Plic ! La vapeur d'eau monte dans le ciel. Là-haut, il fait plus froid…"),
    ("cumulo", "Alors la vapeur redevient de minuscules gouttelettes, qui se serrent les unes contre les autres. Et ça fait… moi !"),
    ("mini", "Et quand un nuage descend tout près du sol ?"),
    ("cumulo", "On l'appelle le brouillard ! Quand tu marches dans le brouillard, tu marches dans un nuage !"),
], lambda: bg_meteo(0), {
    "cumulo": who("cumulo", x=650, y=560, sc=1.0),
    "plic": who("plic", x=1080, y=1000, sc=0.9, enter=("c2", 2300, 1.5)),
}, extras=cumulo_fx, lab_bg="#1c7ed6", chips_x=1480, chips_y0=330,
    chip_items=[(2, "Des gouttelettes d'eau", "#1c7ed6"), (4, "Ça forme un nuage", "#4dabf7"),
                (6, "Brouillard = nuage au sol", "#868e96")])


# ---- 3. la pluie
def pluie_actor(world, S, t, shift):
    dx = -240 * shift
    sx, sy, rot, hop = dance_params(S, t, 0.2)
    world.put(cumulo(blinking(t, 5), "smile", True, 520), 600 + dx, 300 - hop * 0.3)
    if t > S.cue(2) - 0.3:
        rain(world, t, 420 + dx, 800 + dx, 420, 960, 22, seed=5)
    if t > S.cue(1) - 0.2:   # les gouttelettes se rassemblent
        k = ease_in_out(prog(t, S.cue(1) + 0.3, 1.6))
        bx, by = 1060 + dx, 640
        if k < 1:
            for i in range(6):
                a = i * math.pi / 3
                r = 90 * (1 - k)
                world.put(art.raindrop(22), bx + r * math.cos(a), by + r * math.sin(a), alpha=1 - k * 0.6)
        if shift < 0.5:
            world.put(art.raindrop(int(30 + 60 * k)), bx, by)
            pop(world, label("Plus grosse, plus lourde", 38, "#1c7ed6"), bx, 760, t, S.cue(1) + 2.0)


e_pluie = topic2("QUAND IL PLEUT", [
    "Mais alors, pourquoi le nuage se met-il à pleuvoir ?",
    "Dans le nuage, les gouttelettes se cognent et se collent ensemble. Elles deviennent de plus grosses gouttes.",
    "Quand une goutte devient trop lourde pour flotter… plic ! Elle tombe. C'est la pluie !",
    "L'eau de pluie remplit les rivières, qui coulent jusqu'à la mer. Puis le Soleil la réchauffe, et tout recommence.",
    "Cette grande ronde de l'eau s'appelle le cycle de l'eau !",
], lambda: bg_meteo(1), pluie_actor, lab_bg="#1971c2", chips_x=1500, chips_y0=330,
    chip_items=[(1, "Elles se collent", "#1971c2"), (2, "Trop lourde ? Elle tombe !", "#4dabf7"),
                (3, "Et ça recommence", "#2b8a3e")],
    fact=(4, "Le cycle de l'eau : la même eau voyage de la mer au nuage, puis du nuage à la terre, encore et encore !"),
    fact_cx=1300)


# ---- 4. Lento et Croâline adorent la pluie
def lento_fx(F, S, t):
    rain(F, t, 0, W, -60, 900, 18 if t < S.cue(1) else 6, seed=9, speed=700)


d_lento = talk2("VIVE LA PLUIE !", [
    ("lento", "Ouiii… la pluie… J'adore ça !"),
    ("mini", "Lento ! Tu sors toujours quand il pleut ?"),
    ("lento", "Oui… Mon corps est tout mou, et il a besoin d'humidité. Quand il fait trop sec, je me cache dans ma coquille… et je la ferme avec un petit voile."),
    ("croaline", "Coâ ! Moi aussi, j'aime la pluie ! Ma peau doit rester toute mouillée. La pluie, c'est ma douche préférée !"),
    ("lento", "Alors, quand il pleut… nous, on fait la fête !"),
    ("mini", "Et toi, les jours de pluie, n'oublie pas tes bottes : tu pourras sauter dans les flaques !"),
], lambda: bg_meteo(1), {
    "lento": who("lento", x=620, y=1010, sc=0.8),
    "croaline": who("croaline", x=1080, y=1010, sc=0.55, flip=True, enter=("c3", 2300, 1.4)),
}, extras=lento_fx, lab_bg="#7048e8", chips_x=1500, chips_y0=330,
    chip_items=[(2, "Besoin d'humidité", "#7048e8"), (3, "Peau toujours mouillée", "#2f9e44")])


# ---- 5. le vent
def vent_actor(world, S, t, shift):
    dx = -230 * shift
    ph = int(t * 6) % 4
    world.put(windsock(ph), 300 + dx, 905, anchor="b")
    kx, ky = 720 + dx + 40 * math.sin(t * 1.1), 320 + 30 * math.sin(t * 1.7)
    world.put(kite(), kx, ky, rot=math.sin(t * 1.4) * 12)
    pts = bezier((kx, ky + 110), (kx + 40, ky + 380), (560 + dx, 905))
    from PIL import ImageDraw
    ImageDraw.Draw(world.img).line(pts, fill=(58, 46, 42), width=3)
    if t > S.cue(2) - 0.2:
        for i in range(2):
            u = ((t * 0.45 + i / 2) % 1.0)
            world.put(up_arrow("#ff6b6b", 110, 90), 1000 + dx, 860 - u * 360, alpha=1 - u * 0.8)
        pop(world, label("Air chaud", 40, "#e03131"), 1000 + dx, 430, t, S.cue(2) + 0.3)
    if t > S.cue(3) - 0.2:
        for i in range(2):
            u = ((t * 0.5 + i / 2) % 1.0)
            world.put(up_arrow("#4dabf7", 110, 0), 640 + u * 300 + dx, 860, alpha=1 - u * 0.8)
        pop(world, label("Air frais", 40, "#1971c2"), 760 + dx, 960, t, S.cue(3) + 0.3)


e_vent = topic2("LE VENT, C'EST DE L'AIR QUI BOUGE", [
    "Regarde ce cerf-volant ! Qui le fait danser ? Le vent !",
    "On ne voit pas l'air, mais on le sent quand il bouge : c'est ça, le vent.",
    "Tu te souviens ? Quand le Soleil chauffe l'air, l'air chaud monte.",
    "Alors de l'air plus frais arrive pour prendre sa place… et ça fait du vent !",
    "La manche à air, ici, montre d'où vient le vent. Plus elle se gonfle, plus le vent est fort.",
], lambda: bg_meteo(2), vent_actor, lab_bg="#5c940d", chips_x=1500, chips_y0=330,
    extras=lambda F, S, t: (drift_clouds(F, t * 4, 3, 130, seed=5, scale=0.45), leaves(F, t)),
    chip_items=[(1, "De l'air qui bouge", "#5c940d"), (2, "L'air chaud monte", "#e03131"),
                (3, "L'air frais le remplace", "#1971c2"), (4, "La manche à air", "#f08c00")])


# ---- 6. Alba l'albatros
def mer_fx(F, S, t):
    drift_clouds(F, t * 3, 2, 120, seed=11, scale=0.45)


d_alba = talk2("ALBA, LA REINE DU VENT", [
    ("mini", "Nous voici au-dessus de l'océan. Il y a beaucoup de vent ici ! Oh, regarde qui plane là-haut !"),
    ("alba", "Bonjour les amis ! Je suis Alba, l'albatros hurleur ! Le vent, c'est mon meilleur ami !"),
    ("mini", "Tes ailes sont immenses !"),
    ("alba", "Oui ! D'un bout à l'autre, elles mesurent presque trois mètres et demi. Aucun oiseau d'aujourd'hui n'a des ailes plus grandes !"),
    ("alba", "Grâce au vent, je glisse au-dessus des vagues en battant à peine des ailes. Je peux parcourir des milliers de kilomètres au-dessus de la mer !"),
    ("mini", "Le vent t'emmène en voyage, comme un toboggan invisible ! Et tout à l'heure, les enfants, le grand quiz !"),
], bg_mer, {"alba": who("alba", x=760, y=640, sc=0.85, enter=("c1", -500, 1.6))}, extras=mer_fx,
    lab_bg="#495057", chips_x=1500, chips_y0=330,
    chip_items=[(3, "Ailes : presque 3,5 m", "#495057"), (4, "Elle plane sur le vent", "#1c7ed6")])


# ---- 7. l'orage
def orage_actor(world, S, t, shift):
    dx = -200 * shift
    rain(world, t, 300 + dx, 1000 + dx, 520, 900, 16, seed=7, speed=1000)
    # le nuage sourit, tout calme
    eye_y = 330
    for s in (-1, 1):
        world.put(_face_eye(blinking(t, 6)), 640 + s * 60 + dx, eye_y)
    world.put(_face_mouth(), 640 + dx, eye_y + 60)
    if t > S.cue(1) - 0.2:   # glaçons qui s'agitent dans le nuage
        for i in range(8):
            a = t * 3 + i * 0.8
            world.put(crystal(), 420 + i * 60 + 18 * math.sin(a) + dx, 220 + 40 * math.sin(a * 1.3 + i), sc=0.6)
    tb = S.cue(2) - 0.1
    if t > tb:
        ph = (t - tb) % 3.5
        if ph < 0.35:
            world.put(bolt(1.0), 720 + dx, 720)
            world.img.paste(Image.blend(world.img.convert("RGB"), Image.new("RGB", (W, H), (255, 255, 230)), 0.15))
        pop(world, label("Éclair !", 44, "#fab005", "#3b1f9e"), 960 + dx, 700, t, tb + 0.2)
    if t > S.cue(3):
        pop(world, label("BOUM !", 52, "#7048e8"), 380 + dx, 760, t, S.cue(3) + 1.6, rot=-6)


@lru_cache(None)
def _face_eye(b):
    p = Pen(40, 40, 2)
    eye(p, 20, 20, 15, closed=b)
    return p.done()


@lru_cache(None)
def _face_mouth():
    p = Pen(60, 30, 2)
    p.arc(30, 6, 22, 14, 20, 160, "#55606e", 5)
    return p.done()


e_orage = topic2("L'ORAGE", [
    "Parfois, un nuage devient immense, très haut dans le ciel. C'est un nuage d'orage.",
    "Dedans, de minuscules morceaux de glace se bousculent dans tous les sens. Ça fabrique de l'électricité !",
    "Quand il y en a trop… zap ! Une énorme étincelle jaillit : c'est l'éclair.",
    "L'éclair chauffe l'air d'un seul coup. L'air se gonfle très vite, et ça fait un grand bruit : boum ! C'est le tonnerre.",
    "Pendant un orage, le plus important, c'est de rester bien à l'abri, dans une maison.",
    "Et sais-tu à quel point un éclair est chaud ? Environ trente mille degrés : cinq fois plus chaud que la surface du Soleil !",
], bg_orage, orage_actor, lab_bg="#5f3dc4", chips_x=1490, chips_y0=330,
    chip_items=[(1, "De la glace qui s'agite", "#4dabf7"), (2, "L'éclair", "#fab005"), (3, "Le tonnerre", "#7048e8"),
                (4, "À l'abri !", "#2f9e44")],
    fact=(5, "Un éclair peut chauffer l'air jusqu'à environ 30 000 °C : cinq fois plus chaud que la surface du Soleil !"),
    fact_cx=1300)


# ---- 8. Truffe compte les secondes
def salon_fx(F, S, t):
    flash_t = [S.cue(2) - 0.3]
    for ft in flash_t:
        if ft < t < ft + 0.3:
            F.put(bolt(0.55), 560, 265)
    c3 = S.cue(3)
    if t > c3:   # Mini compte : 1… 6
        n = min(6, 1 + int((t - c3) / max(0.5, (S.end(3) - c3) / 6.3)))
        if t < S.end(3) + 2.5:
            F.put(big_num_w(n), 420, 500, sc=1.0 + 0.1 * math.sin(t * 8))
    if t > S.cue(5) - 0.1:
        pop(F, label("6 s ÷ 3 = 2 km", 60, "#1c7ed6"), 420, 760, t, S.cue(5) - 0.1)


d_truffe = talk2("TRUFFE COMPTE LES SECONDES", [
    ("truffe", "Wouf ! Mini, tu as entendu ? Il y a un orage dehors ! Je n'aime pas trop ce gros bruit…"),
    ("mini", "Ne t'inquiète pas, Truffe. On est bien à l'abri dans la maison. Et je connais un jeu pour savoir où est l'orage !"),
    ("mini", "Regarde par la fenêtre… un éclair ! Vite, on compte les secondes jusqu'au tonnerre !"),
    ("mini", "Un… deux… trois… quatre… cinq… six…"),
    ("truffe", "Boum ! Le tonnerre ! On a compté jusqu'à six !"),
    ("mini", "La lumière de l'éclair arrive presque tout de suite. Mais le son du tonnerre est plus lent : il met environ trois secondes pour faire un kilomètre. Six secondes divisées par trois, ça fait deux. L'orage est à environ deux kilomètres !"),
    ("truffe", "Super ! Et si on compte de plus en plus de secondes, c'est que l'orage s'en va ! Je me sens déjà mieux !"),
], bg_salon, {"truffe": who("truffe", x=1020, y=1010, sc=0.72)}, lab_bg="#e8590c", chips_x=1480, chips_y0=330,
    extras=salon_fx,
    chip_items=[(5, "Le son est plus lent", "#e8590c"), (6, "L'orage s'éloigne", "#2f9e44")])


# ---- 9. la neige
def neige_actor(world, S, t, shift):
    dx = -240 * shift
    snow(world, t, 30, seed=4)
    if t > S.cue(1) - 0.2:
        pop(world, thermo(0.18, 1.0), 260 + dx, 560, t, S.cue(1) - 0.2)
        pop(world, label("Moins de 0 °C", 40, "#1c7ed6"), 260 + dx, 770, t, S.cue(1) + 0.3)
    if t > S.cue(2) - 0.2:
        k = back_out(prog(t, S.cue(2) - 0.2, 0.7), 2.0)
        world.put(art.snowflake(300), 720 + dx, 470, sc=max(0.05, k), rot=(t * 20) % 360)
        if t > S.cue(3) - 0.3:
            for i in range(6):
                a = -math.pi / 2 + i * math.pi / 3
                pop(world, label(str(i + 1), 40, WIPE_COLS[i]), 720 + 200 * math.cos(a) + dx, 470 + 200 * math.sin(a),
                    t, S.cue(3) + 0.2 + i * 0.35)


e_neige = topic2("LA NEIGE ET LES FLOCONS", [
    "Et en hiver, d'où vient la neige ?",
    "Quand il fait très froid dans le nuage, en dessous de zéro degré, l'eau gèle.",
    "Elle forme de minuscules cristaux de glace, qui grandissent en attrapant de la vapeur d'eau.",
    "Regarde bien un flocon : il a presque toujours six branches ! Un, deux, trois, quatre, cinq, six !",
    "Si l'air reste froid jusqu'au sol, les flocons arrivent sans fondre. Et tout devient blanc !",
], bg_neige, neige_actor, lab_bg="#1c7ed6", chips_x=1500, chips_y0=330,
    chip_items=[(1, "L'eau gèle", "#1c7ed6"), (2, "Des cristaux de glace", "#4dabf7"), (3, "Six branches", "#7048e8")])


# ---- 10. Flocon, Caramel et Roupille
def neige_fx(F, S, t):
    snow(F, t, 26, seed=8)
    if S.speaker(t) == "roupille" or t < S.cue(4) - 1.2:
        for i in range(3):
            u = ((t * 0.4 + i / 3) % 1.0)
            F.put(_zzz(), 420 + 50 * u + 12 * i, 760 - u * 160, sc=0.6 + 0.5 * u, alpha=1 - u)


@lru_cache(None)
def _zzz():
    p = Pen(60, 60, 2)
    p.text((30, 30), "z", "Fredoka-Bold.ttf", 54, "#7048e8", stroke=4, sfill="#ffffff")
    return p.done()


d_neige = talk2("UN HIVER BIEN AU CHAUD", [
    ("flocon", "Youpi, il neige ! Bonjour, c'est moi, Flocon ! Mes cousins et moi, on tombe tout doucement du ciel."),
    ("caramel", "Brrr ! Coucou Flocon ! Moi, c'est Caramel, l'écureuil. Je ne dors pas tout l'hiver, moi !"),
    ("mini", "Mais comment fais-tu pour manger, quand tout est couvert de neige ?"),
    ("caramel", "Malin, hein ? En automne, j'ai caché plein de graines et de noisettes un peu partout ! Et mon pelage d'hiver est bien épais."),
    ("roupille", "Hmmm… Qui fait tout ce bruit… ? Bonjour… Je suis Roupille… la marmotte…"),
    ("roupille", "Moi, je passe l'hiver à dormir dans mon terrier… jusqu'à six mois… On appelle ça… hiberner… Bonne nuit…"),
    ("flocon", "Chut, tout le monde ! Roupille fait dodo jusqu'au printemps !"),
], bg_neige, {
    "roupille": who("roupille", x=330, y=1050, sc=0.5),
    "caramel": who("caramel", x=760, y=1020, sc=0.62),
    "flocon": who("flocon", x=1120, y=620, sc=0.6, enter=("c0", 2300, 1.4)),
}, extras=neige_fx, lab_bg="#d9480f", chips_x=1520, chips_y0=330,
    chip_items=[(3, "Des réserves cachées", "#d9480f"), (5, "Elle hiberne", "#a8743f")])


# ---- 11. comment on prévoit la météo
def prevision_actor(world, S, t, shift):
    dx = -240 * shift
    world.put(abri(), 330 + dx, 920, anchor="b")
    world.put(girouette(int(t / 2.5) % 2 == 1), 640 + dx, 920, anchor="b", sc=0.6)
    if t > S.cue(1):
        pop(world, label("Station météo", 40, "#2b8a3e"), 330 + dx, 520, t, S.cue(1) + 0.2)
    if t > S.cue(2) - 0.2:
        k = ease_in_out(prog(t, S.cue(2), 9.0))
        world.put(ballon(), 820 + dx + 20 * math.sin(t), 780 - 440 * k, sc=0.7)
    if t > S.cue(3) - 0.2:
        a = (t - S.cue(3)) * 0.35
        pop(world, satellite(), 1160 + dx + 70 * math.sin(a), 230 + 30 * math.cos(a), t, S.cue(3) - 0.2, 0.6,
            rot=math.sin(a) * 8)
    if t > S.cue(4) - 0.2:
        pop(world, ecran(), 1060 + dx, 720, t, S.cue(4) - 0.2, 0.8)


e_prevision = topic2("COMMENT PRÉVOIT-ON LA MÉTÉO ?", [
    "Mais comment sait-on le temps qu'il fera demain ? Grâce aux météorologues !",
    "Partout dans le monde, des stations météo mesurent la température, la pluie, et le vent.",
    "Deux fois par jour, dans plus de mille endroits, on lâche des ballons météo. Ils montent jusqu'à trente kilomètres de haut !",
    "Très loin, dans l'espace, des satellites photographient les nuages qui se déplacent.",
    "Puis de gros ordinateurs rassemblent toutes ces mesures pour calculer le temps des prochains jours.",
], lambda: bg_meteo(0), prevision_actor, lab_bg="#2b8a3e", chips_x=1500, chips_y0=330,
    extras=lambda F, S, t: drift_clouds(F, t, 2, 120, seed=12, scale=0.5),
    chip_items=[(1, "Les stations météo", "#2b8a3e"), (2, "Les ballons météo", "#f08c00"),
                (3, "Les satellites", "#4263eb"), (4, "Les ordinateurs", "#495057")])


# ---- 12. récap
def recap_fx(F, S, t):
    drift_clouds(F, t, 1, 110, seed=14, scale=0.4)


d_recap = talk2("RÉCAPITULONS !", [
    ("mini", "Récapitulons notre grand bulletin météo, avec tous nos amis !"),
    ("cumulo", "Le Soleil chauffe l'eau et l'air. La vapeur monte et forme des nuages, faits de gouttelettes !"),
    ("lento", "Quand les gouttes deviennent trop lourdes… il pleut ! Et moi, je sors me promener…"),
    ("alba", "Le vent, c'est de l'air qui bouge. Et moi, je plane dessus !"),
    ("truffe", "Pendant l'orage, on reste à l'abri. Et on compte les secondes entre l'éclair et le tonnerre !"),
    ("caramel", "Quand il fait très froid dans le nuage, l'eau gèle, et il neige des flocons à six branches !"),
    ("mini", "Bravo à tous ! Et maintenant… place au quiz !"),
], lambda: bg_meteo(0), {
    "lento": who("lento", x=260, y=1020, sc=0.48),
    "truffe": who("truffe", x=640, y=1020, sc=0.5),
    "caramel": who("caramel", x=1010, y=1020, sc=0.48),
    "cumulo": who("cumulo", x=520, y=420, sc=0.6),
    "alba": who("alba", x=1120, y=380, sc=0.45),
}, extras=recap_fx, lab_bg="#e8590c", mini_pos=(W - 170, H - 150))


q1 = quiz2(1, "Un nuage est fait…", ["De fumée", "De coton", "De gouttelettes d'eau"], 2, [
    "Question numéro un ! Un nuage est fait… de fumée, de coton, ou de gouttelettes d'eau ?",
    "De gouttelettes d'eau ! Des milliards de toutes petites gouttes, comme l'a dit Plic.",
])
q2 = quiz2(2, "9 secondes entre l'éclair et le tonnerre : l'orage est à…", ["3 km", "9 km", "1 km"], 0, [
    "Question numéro deux ! Tu comptes neuf secondes entre l'éclair et le tonnerre. L'orage est à combien de kilomètres ? Trois, neuf, ou un ?",
    "Trois kilomètres ! Neuf divisé par trois, ça fait trois. Tu sais maintenant répondre à ma question du début !",
])
q3 = quiz2(3, "Combien de branches a un flocon de neige ?", ["4", "6", "10"], 1, [
    "Dernière question ! Combien de branches a un flocon de neige ? Quatre, six, ou dix ?",
    "Six branches ! Flocon est très fier des siennes !",
])


def out_fx(F, S, t):
    sun2(F, S, t, 1700, 210, 170)
    F.put(alba(blinking(t, 2), "smile"), 300 + 50 * math.sin(t * 0.9), 240 + 30 * math.sin(t * 1.6), 0.28)


s_out = outro2([
    "Bravo ! Maintenant, tu connais tous les secrets de la météo : soleil, nuages, pluie, vent, orage et neige !",
    "Demain matin, regarde le ciel par la fenêtre : quel temps fera-t-il, à ton avis ? Après la pluie… vient le beau temps !",
    "Cumulo, Lento, Alba, Truffe, Caramel et Flocon te disent : à très vite sur MiniWonder !",
], bg_arc, parade=[(lambda b: escargot(b), 0.38), (lambda b: chien(b), 0.42),
                   (lambda b: ecureuil(b), 0.42), (lambda b: flocon(b), 0.42)], extras=out_fx)

SCENES = [s_intro, e_soleil, d_cumulo, e_pluie, d_lento, e_vent, d_alba, e_orage, d_truffe, e_neige, d_neige,
          e_prevision, d_recap, q1, q2, q3, s_out]

STYLE = 0  # len(published.videos) % 4 = 20 % 4
NAME = "MiniWonder_21_La_meteo"
OUT = "/home/claude/mw/out/meteo"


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
