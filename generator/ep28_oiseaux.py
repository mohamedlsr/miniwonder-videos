"""Épisode 28 (pourquoi) : Les oiseaux et leurs nids.
Dix grandes questions d'enfants sur les oiseaux. Nouveaux : Tissou le tisserin et Virgule l'hirondelle rustique.
Reviennent : Pipo le rouge-gorge, Toc le pic épeiche, Zéphyr le colibri, Alba l'albatros, Dodie l'autruche,
Pingo le manchot empereur, Cocotte la poule et Piou le poussin."""
import math, random, os, sys
import numpy as np
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep06_aimants import rougegorge
from ep13_foret import pic, bg_foret, tree
from ep23_coeur import colibri, bg_tropical
from ep21_meteo import alba
from ep26_animaux_records import autruche, bg_plaine
from ep11_banquise import manchot
from ep22_ferme import poule, piou_oeuf, bg_poulailler

OL = "#3a2e2a"
CLOCK = {"t": 0.0}


def tick(fx=None):
    def f(F, S, t):
        CLOCK["t"] = t
        if fx:
            fx(F, S, t)
    return f


def combo(*fxs):
    def f(F, S, t):
        CLOCK["t"] = t
        for fx in fxs:
            fx(F, S, t)
    return f


# ================================================================ nouveaux personnages
def _beak(p, hx, hy, L, h, col, mouth_state):
    """Bec de profil tourné vers la droite ; s'ouvre pour parler."""
    if mouth_state == "open":
        p.poly([(hx, hy - h), (hx + L, hy - h * 0.15), (hx, hy - h * 0.05)], col, OL, 4)
        p.poly([(hx, hy + h * 0.45), (hx + L * 0.85, hy + h * 0.9), (hx, hy + h * 1.05)], col, OL, 4)
        p.poly([(hx + 2, hy - h * 0.05), (hx + L * 0.6, hy + h * 0.3), (hx + 2, hy + h * 0.45)], "#6b2333")
    else:
        p.poly([(hx, hy - h), (hx + L, hy + h * 0.1), (hx, hy + h)], col, OL, 4)
        p.line([(hx + 4, hy + h * 0.05), (hx + L * 0.7, hy + h * 0.1)], OL, 3)


@lru_cache(None)
def tisserin(blink=False, mouth_state="smile"):
    """Tissou le tisserin : jaune vif, masque noir, gros bec conique, de profil (vers la droite)."""
    p = Pen(460, 520)
    yel, yeld, blk = "#ffd43b", "#f2b705", "#2b2b2b"
    # queue
    p.poly([(120, 330), (30, 420), (60, 440), (150, 370)], "#b08900", OL, 4)
    # pattes
    for x in (185, 235):
        p.stroke([(x, 420), (x, 480)], "#c99a8a", 10, 10)
        p.stroke([(x - 18, 490), (x, 478), (x + 18, 490)], "#c99a8a", 8, 8)
    p.ell(210, 340, 125, 105, yel, OL, 5)
    p.ell(235, 370, 80, 60, "#fff3bf")
    # aile rayée
    p.poly(rot_ell(165, 335, 90, 58, -18), yeld, OL, 4)
    for k in range(4):
        p.arc(140 + k * 24, 330 + k * 4, 22, 30, 200, 330, blk, 5)
    # tête
    hx, hy = 290, 190
    p.circ(hx, hy, 88, yel, OL, 5)
    p.ell(hx + 30, hy + 15, 62, 60, blk)           # masque noir
    eye(p, hx + 18, hy - 5, 20, closed=blink)
    cheek(p, hx - 40, hy + 30, 13)
    _beak(p, hx + 72, hy + 18, 72, 34, "#495057", mouth_state)
    return p.done()


@lru_cache(None)
def hirondelle(blink=False, mouth_state="smile"):
    """Virgule l'hirondelle rustique : dos bleu nuit, ventre crème, gorge rouge brique, longue queue fourchue."""
    p = Pen(560, 460)
    blue, blued, cream, rust = "#24396b", "#1b2a52", "#fff4e6", "#c2451e"
    # longue queue fourchue (vers la gauche)
    p.poly([(190, 300), (20, 380), (40, 392), (200, 330)], blued, OL, 4)
    p.poly([(190, 310), (40, 430), (62, 438), (210, 340)], blued, OL, 4)
    for x, y in ((90, 360), (120, 395)):
        p.circ(x, y, 7, "#ffffff")
    # pattes
    for x in (285, 320):
        p.stroke([(x, 380), (x, 420)], "#5c4033", 8, 8)
        p.stroke([(x - 14, 428), (x, 418), (x + 14, 428)], "#5c4033", 6, 6)
    p.ell(300, 310, 120, 85, blue, OL, 5)
    p.ell(325, 335, 85, 55, cream)
    # longue aile pointue
    p.poly([(330, 265), (120, 330), (90, 345), (250, 345), (360, 300)], blued, OL, 4)
    p.stroke([(320, 285), (160, 330)], "#3b5bdb", 5, 3)
    # tête
    hx, hy = 385, 190
    p.circ(hx, hy, 80, blue, OL, 5)
    p.ell(hx + 35, hy + 40, 45, 40, rust)           # gorge
    p.ell(hx + 50, hy - 30, 22, 18, rust)           # front
    p.ell(hx + 20, hy + 70, 50, 16, "#1b2a52")      # collier
    eye(p, hx + 18, hy - 12, 20, closed=blink)
    cheek(p, hx - 25, hy + 25, 12)
    _beak(p, hx + 70, hy + 2, 42, 20, "#343a40", mouth_state)
    return p.done()


# raccourcis (même signature : blink, mouth_state)
PIPO = lambda b=False, m="smile": rougegorge(b, m)
TOC = lambda b=False, m="smile": pic(b, m)
ZEPHYR = lambda b=False, m="smile": colibri(b, m, int(CLOCK["t"] * 24) % 2)
ALBA = lambda b=False, m="smile": alba(b, m)
DODIE = lambda b=False, m="smile": autruche(b, m)
PINGO = lambda b=False, m="smile": manchot(b, m)
COCOTTE = lambda b=False, m="smile": poule(b, m)
PIOU = lambda b=False, m="smile": piou_oeuf(b, m)
TISSOU = lambda b=False, m="smile": tisserin(b, m)
VIRGULE = lambda b=False, m="smile": hirondelle(b, m)

CAST = {
    "pipo": dict(fn=PIPO, voice=(0.95, 1.32), name="Pipo le rouge-gorge", tag="#e8590c"),
    "toc": dict(fn=TOC, voice=(1.0, 1.14), name="Toc le pic épeiche", tag="#c92a2a"),
    "zephyr": dict(fn=ZEPHYR, voice=(0.9, 1.42), name="Zéphyr le colibri", tag="#0ca678"),
    "dodie": dict(fn=DODIE, voice=(1.04, 1.14), name="Dodie l'autruche", tag="#d6336c"),
    "pingo": dict(fn=PINGO, voice="moyen", name="Pingo le manchot empereur", tag="#1c7ed6"),
    "cocotte": dict(fn=COCOTTE, voice=(1.04, 1.06), name="Cocotte la poule", tag="#e67700"),
    "piou": dict(fn=PIOU, voice=(0.92, 1.45), name="Piou le poussin", tag="#f59f00"),
    "tissou": dict(fn=TISSOU, voice=(0.97, 1.22), name="Tissou le tisserin", tag="#e8a400"),
    "virgule": dict(fn=VIRGULE, voice=(0.94, 1.3), name="Virgule l'hirondelle", tag="#3b5bdb"),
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
def plume(col="#4dabf7", size=150):
    """Une plume : tige + deux barbes douces."""
    p = Pen(200, 420)
    p.poly(rot_ell(100, 180, 62, 165, 0), col, OL, 4)
    for k in range(5):
        y = 90 + k * 45
        p.line([(100, y), (52, y + 30)], (255, 255, 255, 120), 4)
        p.line([(100, y), (148, y + 30)], (255, 255, 255, 120), 4)
    p.line([(100, 30), (100, 410)], "#f8f9fa", 6)
    p.line([(100, 330), (100, 410)], OL, 5)
    return p.done().resize((int(size * 200 / 420), size), Image.LANCZOS)


@lru_cache(None)
def note_mus(col="#7048e8", size=80):
    p = Pen(120, 160)
    p.ell(40, 125, 30, 22, col, OL, 4)
    p.rect(62, 20, 74, 125, 4, col, OL, 3)
    p.poly([(68, 20), (115, 45), (115, 70), (74, 50)], col, OL, 3)
    return p.done().resize((int(size * 0.75), size), Image.LANCZOS)


@lru_cache(None)
def oeuf_bleu(size=60, col="#a5d8ff"):
    p = Pen(100, 130)
    p.ell(50, 68, 40, 54, col, OL, 4)
    p.ell(38, 48, 10, 16, (255, 255, 255, 170))
    return p.done().resize((int(size * 100 / 130), size), Image.LANCZOS)


@lru_cache(None)
def nid_coupe(eggs=3, size=300):
    """Nid en brindilles avec œufs bleus."""
    p = Pen(400, 220)
    for i in range(eggs):
        x = 150 + i * 50
        p.ell(x, 80, 34, 44, "#a5d8ff", OL, 4)
    p.ell(200, 130, 190, 80, "#a9744f", OL, 5)
    rnd = random.Random(3)
    for i in range(26):
        x0 = rnd.uniform(30, 370)
        y0 = rnd.uniform(90, 180)
        p.line([(x0, y0), (x0 + rnd.uniform(-70, 70), y0 + rnd.uniform(-18, 18))], rnd.choice(("#7f5539", "#ddb892", "#8d5a3b")), 6)
    p.arc(200, 105, 165, 30, 190, 350, "#7f5539", 8)
    return p.done().resize((size, int(size * 220 / 400)), Image.LANCZOS)


@lru_cache(None)
def nid_tisse(size=200, door=True):
    """Nid de tisserin : boule de feuilles tressées, entrée par-dessous."""
    p = Pen(240, 340)
    p.line([(120, 0), (120, 50)], "#7a9a3a", 8)
    p.ell(120, 160, 105, 115, "#c9b458", OL, 5)
    for k in range(-4, 5):
        p.arc(120 + k * 22, 160, 30, 110, 0, 360, "#a39032", 3)
    for y in range(70, 260, 28):
        p.line([(30, y), (210, y + 8)], "#e0cf7a", 3)
    if door:
        p.rect(92, 250, 148, 330, 22, "#b5a045", OL, 4)
        p.ell(120, 322, 22, 10, "#5c4b1a")
    return p.done().resize((int(size * 240 / 340), size), Image.LANCZOS)


@lru_cache(None)
def nid_boue(size=260, eggs=False):
    """Nid d'hirondelle : demi-coupe de boulettes de boue collée au mur, brins de paille."""
    p = Pen(320, 200)
    if eggs:
        for x in (130, 170, 210):
            p.ell(x, 40, 18, 24, "#fff9f0", OL, 3)
    p.poly([(20, 40), (300, 40), (270, 130), (160, 190), (50, 130)], "#8a6a4a", OL, 5)
    rnd = random.Random(8)
    for i in range(40):
        x, y = rnd.uniform(40, 280), rnd.uniform(50, 160)
        if abs(x - 160) < 150 - (y - 40) * 0.8:
            p.circ(x, y, rnd.uniform(10, 16), rnd.choice(("#9c7a56", "#7a5a3a", "#a98463")), OL, 2)
    for i in range(6):
        x = rnd.uniform(40, 280)
        p.line([(x, 38), (x + rnd.uniform(-40, 40), 20)], "#f2d06b", 4)
    return p.done().resize((size, int(size * 200 / 320)), Image.LANCZOS)


@lru_cache(None)
def nid_colibri(size=200):
    """Minuscule nid de colibri (mousse, lichen, fils de toile d'araignée) sur une fourche de branche, 2 œufs."""
    p = Pen(300, 260)
    p.stroke([(0, 230), (150, 200), (300, 120)], "#8d5a3b", 18, 12, OL, 3)
    p.stroke([(150, 200), (250, 250)], "#8d5a3b", 14, 10, OL, 3)
    for x in (130, 165):
        p.ell(x, 108, 16, 20, "#ffffff", OL, 3)
    p.rect(95, 115, 205, 195, 40, "#8fbc8f", OL, 4)
    p.ell(150, 118, 58, 18, "#6b8e6b", OL, 3)
    for x, y in ((115, 150), (150, 170), (185, 145), (130, 182), (175, 178)):
        p.circ(x, y, 7, "#d8f5a2")
    for y in (135, 160, 182):
        p.line([(92, y), (208, y + 5)], (255, 255, 255, 200), 2)
    return p.done().resize((size, int(size * 260 / 300)), Image.LANCZOS)


@lru_cache(None)
def os_coupe(hollow=True, size=420):
    """Panneau : un os coupé en deux. Creux (avec petits ponts) ou plein."""
    p = Pen(520, 300)
    p.rect(6, 6, 514, 294, 26, "#ffffff", "#ffd43b", 6)
    for x in (95, 425):
        for dy in (-36, 36):
            p.circ(x, 140 + dy, 44, "#fff4e6", OL, 5)
    p.rect(95, 98, 425, 182, 20, "#fff4e6", OL, 5)
    for x in (95, 425):
        for dy in (-36, 36):
            p.circ(x, 140 + dy, 38, "#fff4e6")
    p.rect(140, 106, 380, 174, 10, "#fff4e6")
    if hollow:
        p.rect(140, 118, 380, 162, 16, "#d0ebff", OL, 3)
        for x in range(165, 370, 34):
            p.line([(x, 120), (x + 20, 160)], "#f1e3c8", 6)
        txt = "CREUX : léger !"
    else:
        p.rect(140, 118, 380, 162, 16, "#e9c9a0", OL, 3)
        txt = "PLEIN : lourd"
    p.text((260, 255), txt, "Fredoka-Bold.ttf", 44, "#1b3a6b")
    return p.done().resize((size, int(size * 300 / 520)), Image.LANCZOS)


@lru_cache(None)
def boulette(r=16):
    p = Pen(r * 2 + 8, r * 2 + 8)
    p.circ(r + 4, r + 4, r, "#8a6a4a", OL, 3)
    return p.done()


@lru_cache(None)
def moucheron(size=26):
    p = Pen(60, 50)
    p.ell(18, 16, 14, 9, (255, 255, 255, 200), OL, 2)
    p.ell(40, 16, 14, 9, (255, 255, 255, 200), OL, 2)
    p.ell(30, 30, 10, 14, "#495057")
    return p.done().resize((size, int(size * 50 / 60)), Image.LANCZOS)


@lru_cache(None)
def feuille_bande(size=120):
    p = Pen(60, 260)
    p.stroke(bezier((30, 10), (50, 90), (10, 170), (30, 250), 20), "#94d82d", 16, 10, OL, 3)
    return p.done().resize((int(size * 60 / 260), size), Image.LANCZOS)


# ================================================================ décors
@lru_cache(None)
def bg_verger(v=0):
    """Jardin au printemps : grand pommier en fleurs, branche horizontale où se posent les oiseaux."""
    top, bot = (("#a5d8ff", "#fff0f6") if v == 0 else ("#ffd8a8", "#fff9db"))
    img = to_img(vgrad(top, bot))
    if v == 1:
        img.alpha_composite(art.sun(220, face=False), (1480, 380))
    p = Pen(W, H, 2)
    hills(p, 760, 40, "#b2f2bb", 11, 0.8)
    hills(p, 830, 30, "#8ce99a", 12, 1.1)
    p.rect(0, 900, W, H, 0, "#69db7c")
    rnd = random.Random(4)
    for i in range(40):
        x, y = rnd.uniform(0, W), rnd.uniform(920, H)
        p.circ(x, y, 7, rnd.choice(("#ffffff", "#ffd43b", "#ffa8a8")))
    # haie de fond
    for i in range(10):
        p.circ(1200 + i * 90, 820, 70, "#51cf66", OL, 3)
    # tronc à gauche + grande branche
    p.poly([(40, H), (150, H), (170, 560), (100, 300), (60, 300), (30, 560)], "#8d5a3b", OL, 5)
    p.stroke([(110, 900), (500, 880), (900, 905), (1150, 890)], "#8d5a3b", 46, 26, OL, 5)
    p.stroke([(500, 880), (620, 820)], "#8d5a3b", 18, 10, OL, 4)
    # couronne fleurie
    for x, y, r in ((40, 140, 230), (260, 90, 200), (470, 60, 170), (680, 40, 150), (140, 320, 170)):
        p.circ(x, y, r, "#8ce99a", OL, 5)
    for i in range(60):
        x, y = rnd.uniform(0, 800), rnd.uniform(0, 380)
        if y < 380 - x * 0.35:
            p.circ(x, y, 13, "#ffdeeb", OL, 2)
            p.circ(x, y, 5, "#ffd43b")
    for i in range(14):
        x = rnd.uniform(260, 1100)
        p.circ(x, 905 - 20 + rnd.uniform(-10, 10), 12, "#ffdeeb", OL, 2)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_grange():
    """Grange : planches de bois, grande poutre avec des nids d'hirondelles en boue, porte ouverte sur le ciel."""
    img = to_img(vgrad("#e8c39e", "#c99a6b"))
    p = Pen(W, H, 2)
    for x in range(0, W, 120):
        p.line([(x, 0), (x, H)], "#b5835a", 6)
    # porte ouverte sur le ciel
    p.rect(1300, 260, 1760, 880, 10, "#a5d8ff", OL, 6)
    p.rect(1300, 680, 1760, 880, 0, "#8ce99a")
    p.ell(1450, 380, 80, 26, "#ffffff")
    p.circ(1650, 340, 40, "#ffe066")
    p.rect(1280, 240, 1780, 270, 6, "#7f5539", OL, 4)
    # poutre
    p.rect(0, 150, W, 230, 6, "#7f5539", OL, 6)
    for x in range(60, W, 260):
        p.line([(x, 165), (x + 120, 168)], "#5c3d26", 4)
    # nids collés sous la poutre
    # bottes de foin
    for x, y in ((160, 900), (470, 920)):
        p.rect(x - 150, y - 110, x + 150, y + 60, 26, "#f2d06b", OL, 5)
        for k in range(5):
            p.line([(x - 130, y - 80 + k * 30), (x + 130, y - 76 + k * 30)], "#d9b33f", 4)
        p.line([(x - 60, y - 110), (x - 60, y + 60)], "#c92a2a", 6)
        p.line([(x + 60, y - 110), (x + 60, y + 60)], "#c92a2a", 6)
    p.rect(0, 960, W, H, 0, "#a98463")
    rnd = random.Random(6)
    for i in range(50):
        x, y = rnd.uniform(0, W), rnd.uniform(965, H)
        p.line([(x, y), (x + rnd.uniform(-30, 30), y + rnd.uniform(-6, 6))], "#f2d06b", 3)
    img.alpha_composite(p.done())
    for x in (300, 760):
        n = nid_boue(240)
        img.alpha_composite(n, (x - n.width // 2, 220))
    return img.convert("RGB")


@lru_cache(None)
def bg_acacia():
    """Savane africaine : grand acacia aux branches plates, nids de tisserins suspendus."""
    img = to_img(vgrad("#ffe8cc", "#fff9db"))
    img.alpha_composite(art.sun(200, face=False), (1520, 60))
    p = Pen(W, H, 2)
    hills(p, 760, 30, "#e9c46a", 21, 0.9)
    p.rect(0, 880, W, H, 0, "#d4a373")
    rnd = random.Random(2)
    for i in range(40):
        x = rnd.uniform(0, W)
        p.stroke([(x, 900 + rnd.uniform(0, 160)), (x + rnd.uniform(-12, 12), 860 + rnd.uniform(0, 140))], "#c99a4b", 6, 2)
    # acacia
    p.poly([(560, H), (660, H), (640, 520), (600, 400), (575, 520)], "#7f5539", OL, 5)
    p.stroke([(610, 450), (330, 330)], "#7f5539", 30, 14, OL, 4)
    p.stroke([(620, 430), (900, 320)], "#7f5539", 30, 14, OL, 4)
    for x, y, rx in ((330, 260, 260), (620, 220, 320), (930, 270, 240)):
        p.ell(x, y, rx, 85, "#74b816", OL, 5)
        p.ell(x, y - 20, rx * 0.8, 50, "#94d82d")
    # branche basse où se pose Tissou
    p.stroke([(600, 760), (250, 735), (120, 760)], "#7f5539", 28, 14, OL, 4)
    img.alpha_composite(p.done())
    for x, y, s in ((760, 320, 170), (900, 330, 150)):
        n = nid_tisse(s)
        img.alpha_composite(n, (int(x - n.width / 2), y))
    return img.convert("RGB")


@lru_cache(None)
def bg_ciel_mer():
    """Ciel immense au-dessus de la mer, pour regarder voler."""
    img = to_img(vgrad("#4dabf7", "#e7f5ff"))
    p = Pen(W, H, 2)
    p.rect(0, 860, W, H, 0, "#1c7ed6")
    for k in range(8):
        y = 890 + k * 26
        for x in range(-40, W, 220):
            p.arc(x + (k % 2) * 110, y, 50, 8, 200, 340, (255, 255, 255, 150), 4)
    p.poly([(0, 870), (380, 760), (620, 870)], "#868e96", OL, 4)
    p.poly([(120, 870), (380, 760), (420, 870)], "#adb5bd")
    img.alpha_composite(p.done())
    for x, y, s in ((300, 120, 360), (1100, 220, 300), (1500, 80, 260)):
        img.alpha_composite(art.cloud(s), (x, y))
    return img.convert("RGB")


@lru_cache(None)
def bg_depart():
    """Fin d'été : champ doré, arbres orangés, fils où les hirondelles se rassemblent, la mer au loin."""
    img = to_img(vgrad("#ffc078", "#fff4e6"))
    p = Pen(W, H, 2)
    p.rect(0, 640, W, 700, 0, "#74c0fc")
    hills(p, 720, 30, "#e9b872", 31, 0.9)
    p.rect(0, 820, W, H, 0, "#d9a441")
    rnd = random.Random(9)
    for x, s in ((1250, 0.7), (1700, 0.85)):
        tree(p, x, 820, s, "#8d5a3b", "#e8590c", "#f59f00")
    # poteaux + fils
    for x in (200, 1000):
        p.rect(x - 14, 300, x + 14, 880, 6, "#7f5539", OL, 4)
        p.rect(x - 70, 300, x + 70, 320, 4, "#7f5539", OL, 3)
    for dy in (0, 60):
        p.stroke(bezier((140, 310 + dy), (450, 380 + dy), (750, 380 + dy), (1070, 310 + dy), 40), "#343a40", 4, 4)
    # petites hirondelles alignées sur le fil
    for k in range(9):
        x = 260 + k * 80
        tt = k / 8
        y = 310 + 70 * 4 * tt * (1 - tt) * 0.95 - 4
        p.ell(x, y - 18, 14, 18, "#24396b")
        p.circ(x + 6, y - 36, 10, "#24396b")
        p.ell(x + 4, y - 14, 7, 10, "#fff4e6")
        p.line([(x - 10, y - 10), (x - 24, y + 14)], "#24396b", 4)
    # piquet pour Virgule
    p.rect(470, 780, 520, 900, 6, "#8d5a3b", OL, 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ effets
def floater(key, y_amp=16, speed=2.4):
    """Fait flotter un personnage (vol sur place) en bougeant son y dans le cast."""
    base = {}

    def f(F, S, t):
        c = S.cast[key]
        if key not in base:
            base[key] = c["y"]
        c["y"] = base[key] + math.sin(t * speed) * y_amp
    return f


def plumes_fx(F, S, t):
    drift_clouds(F, t, 2, 120, seed=3, scale=0.5)
    rnd = random.Random(2)
    for i in range(6):
        x0 = rnd.uniform(500, 1300)
        k = ((t * 0.08 + i / 6) % 1.0)
        F.put(plume(rnd.choice(("#ff8787", "#ffa94d", "#a47148", "#74c0fc")), 90), x0 + 60 * math.sin(t * 1.3 + i),
              -60 + k * 1100, rot=25 * math.sin(t * 1.7 + i), alpha=0.85)


def bec_fx(F, S, t):
    birds(F, S, t, 200, seed=2)
    if len(S.cues) > 3:
        pop(F, art.flower(150, "#ff6fa5"), 1050, 600, t, S.cue(3) - 0.3)
        pop(F, art.flower(120, "#ffa94d"), 1140, 690, t, S.cue(3) - 0.1)


def vol_actor(world, S, t, shift):
    """Alba plane en longs huit au-dessus de la mer ; une plume puis les os creux apparaissent."""
    x = 620 - shift * 260 + 160 * math.sin(t * 0.5)
    y = 430 + 50 * math.sin(t * 0.9)
    world.put(alba(blinking(t, 2), "smile"), x, y, 0.95 - 0.3 * shift, rot=6 * math.sin(t * 0.5))
    if len(S.cues) > 2:
        t1 = S.cue(1) + 0.4
        if t > t1 and shift < 0.99:
            k = back_out(prog(t, t1, 0.6), 2.0)
            world.put(plume("#e9ecef", 300), 1450, 520, sc=max(0.05, k), rot=18 + 6 * math.sin(t * 2), alpha=1 - shift)
    if shift > 0:
        world.put(os_coupe(True, 460), 1270, 870, sc=max(0.05, back_out(shift, 2.0)))
    birds(world, S, t, 160, seed=5)


def vol_fx(F, S, t):
    drift_clouds(F, t, 2, 120, seed=7, scale=0.6)


def os_fx(F, S, t):
    birds(F, S, t, 170, seed=8)
    if len(S.cues) > 4:
        t0 = S.cue(4) - 0.2
        pop(F, os_coupe(False, 420), 1400, 760, t, t0)


def acacia_fx(F, S, t):
    # bandes de feuilles qui tombent doucement + nid qui se balance
    if len(S.cues) > 2:
        t0 = S.cue(2)
        for i in range(4):
            tt = t - t0 - i * 0.7
            if 0 < tt < 4:
                F.put(feuille_bande(110), 760 + i * 60 + 20 * math.sin(tt * 3), 200 + tt * 140, rot=30 * math.sin(tt * 2))
    if len(S.cues) > 3:
        t1 = S.cue(3) - 0.3
        sw = 6 * math.sin(t * 2)
        pop(F, nid_tisse(260), 1000, 720, t, t1, rot=sw)


def grange_fx(F, S, t):
    # boulettes de boue qui montent du sol vers les nids
    if len(S.cues) > 2:
        t0 = S.cue(2)
        for i in range(8):
            tt = (t - t0 - i * 0.45)
            if 0 < tt < 1.2:
                k = tt / 1.2
                x = 900 + (760 - 900) * k
                y = 980 - 700 * k + 220 * math.sin(math.pi * k) * -0.4
                F.put(boulette(14), x, y)
    # flaque
    pop(F, _flaque(), 950, 1000, t, 0.4)


@lru_cache(None)
def _flaque():
    p = Pen(360, 90)
    p.ell(180, 45, 170, 38, "#7a5a3a", OL, 4)
    p.ell(150, 38, 90, 14, (255, 255, 255, 90))
    return p.done()


def colibri_fx(F, S, t):
    floater("zephyr", 18, 3.0)(F, S, t)
    if len(S.cues) > 2:
        pop(F, nid_colibri(420), 1050, 640, t, S.cue(2) - 0.2)
    if len(S.cues) > 4:
        for i in range(2):
            pop(F, oeuf_bleu(46, "#ffffff"), 980 + i * 60, 900, t, S.cue(4) + i * 0.25)
        pop(F, label("= un petit pois", 40, "#0ca678"), 1050, 980, t, S.cue(4) + 0.6)


def poulailler_fx(F, S, t):
    if len(S.cues) > 1:
        t0 = S.cue(1)
        for i in range(3):
            pop(F, label("38 °C", 44, "#e03131"), 560, 330, t, t0 + 1.0) if i == 0 else None
    if len(S.cues) > 2:
        t1 = S.cue(2)
        if t > t1:
            n = min(21, int((t - t1) * 6) + 1)
            F.put(label(f"Jour {n}", 46, "#1c7ed6"), 560, 420)


def chant_fx(F, S, t):
    drift_clouds(F, t, 2, 120, seed=4, scale=0.5)
    spk = S.speaker(t)
    if spk == "pipo":
        c = S.cast["pipo"]
        for i in range(4):
            k = ((t * 0.7 + i / 4) % 1.0)
            F.put(note_mus(("#7048e8", "#e64980", "#1c7ed6", "#f08c00")[i], 70), c["x"] + 120 + k * 380 + 30 * math.sin(t * 3 + i),
                  c["y"] - 420 - k * 260, alpha=1 - k, rot=15 * math.sin(t * 2 + i))


def depart_fx(F, S, t):
    # moucherons qui disparaissent quand l'hiver arrive, puis une file d'hirondelles qui part vers le sud
    if len(S.cues) > 1:
        t0, t1 = S.cue(1), S.cue(1) + 4.0
        for i in range(7):
            a = 1 - clamp((t - t1) / 1.5)
            if t > t0 and a > 0:
                F.put(moucheron(30), 820 + 140 * math.sin(t * 1.5 + i * 2), 520 + 80 * math.cos(t * 2.1 + i), alpha=a)
    if len(S.cues) > 2:
        t2 = S.cue(2)
        for i in range(7):
            tt = t - t2 - i * 0.3
            if tt > 0:
                x = 640 + tt * 110 + i * 45
                y = 260 - tt * 25 + (i % 2) * 40
                if x < W + 60:
                    F.put(art.bird(int(t * 6 + i) % 2, 60), x, y)


def recap_fx(F, S, t):
    rnd = random.Random(1)
    for i in range(8):
        a = max(0, math.sin(t * 2 + i))
        F.put(plume(("#ff8787", "#74c0fc", "#ffd43b", "#a47148")[i % 4], 70), rnd.uniform(200, 1700),
              rnd.uniform(300, 640) - (t * 25 + i * 40) % 200, alpha=0.7 * a, rot=20 * math.sin(t + i))


def intro_fx(F, S, t):
    CLOCK["t"] = t
    drift_clouds(F, t, 2, 120, seed=5, scale=0.5)
    for i, (fn, x, y, sc, fl) in enumerate(((PIPO, 820, 905, 0.5, False), (TISSOU, 1130, 905, 0.5, False),
                                            (VIRGULE, 1460, 905, 0.5, True), (ZEPHYR, 1740, 720, 0.45, True))):
        t1 = 1.8 + i * 0.4
        if t < t1:
            continue
        k = back_out(prog(t, t1, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, y - hop + (1 - k) * 300, sc, rot=rot, flip=fl, anchor="b", sx=sx, sy=sy)


# ================================================================ scènes
s_intro = intro2("Les oiseaux et leurs nids", [
    "Chut… Écoute bien ! Cui-cui, tirili… Qui chante comme ça, tout là-haut dans les arbres ?",
    "Coucou, c'est Mini ! Aujourd'hui, on part chez les oiseaux. Et à la fin, tu sauras quel oiseau construit sa maison avec de la boue !",
    "Dix grandes questions, des amis à plumes qui parlent… et un petit quiz pour finir. Allez, on s'envole !",
], lambda: bg_verger(0), title_cue=1, extras=intro_fx, title_ol="#2b8a3e")

# 1. plumes
q_plumes = talk2("POURQUOI LES OISEAUX ONT DES PLUMES ?", [
    ("mini", "Première grande question : pourquoi les oiseaux ont-ils des plumes ? Regarde qui est perché sur cette branche !"),
    ("pipo", "Cui cui ! Bonjour, c'est moi, Pipo, le rouge-gorge ! Tu sais, les plumes, c'est notre trésor : c'est ce qui rend les oiseaux différents de tous les autres animaux !"),
    ("pipo", "Les grandes plumes de mes ailes m'aident à voler. Et en dessous, des petites plumes toutes douces me gardent bien au chaud, comme une couette !"),
    ("mini", "Et quand il pleut, tu es tout mouillé ?"),
    ("pipo", "Pas trop ! Mes plumes forment un manteau qui protège de la pluie. Et leurs couleurs servent à se cacher… ou à se faire remarquer, comme ma tache orange !"),
    ("pipo", "Et chaque année, mes vieilles plumes tombent, et des nouvelles repoussent. Ça s'appelle la mue !"),
], lambda: bg_verger(0), {"pipo": who("pipo", x=560, y=905, sc=1.0)},
    extras=tick(plumes_fx), lab_bg="#e8590c", chips_x=1400, chips_y0=320,
    chip_items=[(2, "Grandes plumes = voler", "#1c7ed6"), (2, "Duvet = bien au chaud", "#e8590c"),
                (5, "La mue : plumes neuves", "#2b8a3e")])

# 2. bec
q_bec = talk2("POURQUOI LES OISEAUX ONT UN BEC ?", [
    ("mini", "Deuxième question : pourquoi les oiseaux ont-ils un bec ? Et dis-moi… tu as déjà vu un oiseau avec des dents, toi ?"),
    ("toc", "Toc toc toc ! Non, jamais ! Les oiseaux n'ont pas de dents. Moi, Toc le pic épeiche, j'ai un bec dur et pointu, comme un petit marteau !"),
    ("toc", "Je tape sur les troncs pour trouver les petites bêtes cachées sous l'écorce. Et je creuse un trou dans l'arbre pour faire mon nid !"),
    ("zephyr", "Et moi, Zéphyr le colibri, j'ai un bec long et fin, comme une paille ! Je le plonge au fond des fleurs pour boire leur nectar tout sucré."),
    ("mini", "Alors chaque bec, c'est un outil différent !"),
    ("toc", "Exactement ! La forme du bec dépend de ce que l'oiseau mange : des graines, des insectes, du nectar, ou des poissons !"),
], lambda: bg_foret(1), {"toc": who("toc", x=420, y=1010, sc=1.0), "zephyr": who("zephyr", x=880, y=560, sc=0.75)},
    extras=combo(floater("zephyr", 18, 3.0), bec_fx), lab_bg="#c92a2a", chips_x=1460, chips_y0=300,
    chip_items=[(1, "Pas de dents !", "#c92a2a"), (2, "Bec-marteau", "#495057"), (3, "Bec-paille", "#0ca678")])

# 3. vol (topic)
q_vol = topic2("COMMENT LES OISEAUX VOLENT ?", [
    "Troisième question : comment les oiseaux font-ils pour voler ? Regarde Alba, l'albatros, qui plane au-dessus de la mer !",
    "D'abord, il y a les ailes, couvertes de grandes plumes. En battant des ailes, l'oiseau pousse l'air vers le bas… et hop, il monte dans le ciel !",
    "Ensuite, un oiseau, c'est léger ! Beaucoup de ses os sont creux, avec de l'air dedans. Légers… mais très solides !",
    "Et certains oiseaux, comme Alba, savent même planer : ailes grandes ouvertes, ils glissent sur le vent sans presque battre des ailes.",
    "Et reste bien avec nous : tout à l'heure, il y aura le grand quiz des oiseaux !",
], bg_ciel_mer, vol_actor, extras=vol_fx, lab_bg="#1971c2",
    fact=(2, "Beaucoup d'os d'oiseaux sont creux : légers, mais solides !"))

# 4. ne volent pas
q_pasvol = talk2("TOUS LES OISEAUX VOLENT-ILS ?", [
    ("mini", "Quatrième question : est-ce que tous les oiseaux volent ? Deux amis sont venus de très loin pour te répondre !"),
    ("dodie", "Coucou, c'est Dodie l'autruche ! Je suis un oiseau : j'ai des plumes, des ailes, un bec… mais je suis bien trop lourde pour voler !"),
    ("dodie", "Par contre, avec mes longues pattes, je cours très, très vite. Personne ne me rattrape !"),
    ("pingo", "Et moi, c'est Pingo, le manchot empereur ! Moi non plus, je ne vole pas dans le ciel… mais je vole sous l'eau ! Mes ailes sont devenues des nageoires."),
    ("pingo", "Et tu sais quoi ? Nos os à nous ne sont pas creux. Ils sont pleins ! Plus lourds, et parfait pour plonger."),
    ("mini", "Pas besoin de voler pour être un super oiseau !"),
], bg_plaine, {"dodie": who("dodie", x=430, y=1060, sc=0.85), "pingo": who("pingo", x=900, y=1050, sc=0.85, flip=True)},
    extras=tick(os_fx), lab_bg="#d6336c", chips_x=1440, chips_y0=300,
    chip_items=[(1, "Trop lourde pour voler", "#d6336c"), (3, "Des ailes-nageoires", "#1c7ed6")])

# 5. pourquoi un nid
q_nid = talk2("POURQUOI LES OISEAUX FONT UN NID ?", [
    ("mini", "Cinquième question : pourquoi les oiseaux construisent-ils un nid ? On s'envole vers la savane africaine, chez un nouvel ami !"),
    ("tissou", "Salut ! Je suis Tissou, le tisserin ! Un nid, c'est comme un berceau : c'est là que la maman pond ses œufs, et que les bébés grandissent à l'abri."),
    ("tissou", "Chez nous, c'est le papa qui construit. Et moi, je ne fais pas mon nid avec des brindilles : je le tisse ! Avec des bandes de feuilles de palmier, je fais une boule qui pend au bout d'une branche."),
    ("mini", "Tu tisses avec ton bec ? Comme un petit tricot ?"),
    ("tissou", "Oui ! Et je suis très exigeant : je peux construire une vingtaine de nids dans la saison ! Si un nid est abîmé ou mal placé, je le défais… et je recommence."),
    ("tissou", "Et entre deux nids, je chante et je bats des ailes, pour montrer mon chef-d'œuvre aux femelles. Il est beau, hein ?"),
], bg_acacia, {"tissou": who("tissou", x=380, y=745, sc=0.9)},
    extras=tick(acacia_fx), lab_bg="#e8a400", chips_x=1440, chips_y0=300,
    chip_items=[(1, "Le nid = un berceau", "#e8a400"), (2, "Le papa tisse", "#2b8a3e"),
                (4, "Une vingtaine de nids !", "#e8590c")])

# 6. hirondelle : nid de boue
q_boue = talk2("AVEC QUOI ON FAIT UN NID ?", [
    ("mini", "Sixième question : avec quoi fabrique-t-on un nid ? Entrons dans cette grange… Regarde là-haut, sous la grosse poutre !"),
    ("virgule", "Bonjour ! Je m'appelle Virgule, l'hirondelle rustique. Tu vois ces petites coupes collées au mur ? Ce sont nos nids… et ils sont en boue !"),
    ("virgule", "Je ramasse de la boue au bord des flaques, avec mon bec, une petite boulette à la fois. J'ajoute des brins de paille et d'herbe, pour que ce soit bien solide."),
    ("virgule", "Et pour tout coller ensemble, j'utilise ma salive ! Ensuite, la maman hirondelle pond trois à six œufs dans le nid."),
    ("mini", "Une maison en boue ! Quelle bonne idée !"),
    ("virgule", "Les autres oiseaux utilisent plein de choses : des brindilles, de la mousse, des herbes… et Toc, lui, creuse un trou dans un arbre !"),
], bg_grange, {"virgule": who("virgule", x=470, y=812, sc=0.85)},
    extras=tick(grange_fx), lab_bg="#3b5bdb", chips_x=1180, chips_y0=330, fact_cx=1270,
    chip_items=[(1, "Un nid en boue !", "#8a6a4a"), (2, "Boue + paille + herbe", "#2b8a3e"),
                (3, "Collé avec de la salive", "#3b5bdb")])

# 7. le plus petit nid
q_colibri = talk2("QUI FAIT LE PLUS PETIT NID ?", [
    ("mini", "Septième question : qui fait le plus petit nid ? On file dans le jardin des fleurs, chez notre ami Zéphyr !"),
    ("zephyr", "Coucou Mini ! Nous, les colibris, on est les plus petits oiseaux de la Terre ! Les plus petits mesurent environ six centimètres, et pèsent à peu près deux grammes."),
    ("zephyr", "Alors notre nid est minuscule : parfois, il n'est guère plus gros qu'une demi-noix ! Chez nous, c'est la maman qui le fabrique, avec de la mousse, du lichen et des herbes toutes fines."),
    ("mini", "Et comment il tient sur la branche ?"),
    ("zephyr", "Grâce aux toiles d'araignée ! Maman colibri prend leurs fils et les enroule pour bien attacher le nid. Dedans, elle pond le plus souvent deux œufs, pas plus gros qu'un petit pois !"),
], bg_tropical, {"zephyr": who("zephyr", x=520, y=640, sc=0.95)},
    extras=tick(colibri_fx), lab_bg="#0ca678", chips_x=1450, chips_y0=280,
    chip_items=[(1, "Environ 6 cm, 2 g", "#0ca678"), (2, "Nid = une demi-noix", "#8d5a3b")])

# 8. sortir de l'œuf
q_oeuf = talk2("COMMENT LE POUSSIN SORT DE L'ŒUF ?", [
    ("mini", "Huitième question : comment le poussin sort-il de son œuf ? Allons au poulailler, chez Cocotte !"),
    ("cocotte", "Cot cot ! Bonjour ! Quand j'ai pondu mes œufs, je m'assois dessus pour les couver. Je les garde bien au chaud, à environ trente-huit degrés."),
    ("cocotte", "Et il faut être patiente ! Chez les poules, le poussin grandit dans l'œuf pendant environ vingt et un jours. Trois semaines !"),
    ("piou", "Piou piou ! Et moi, pour sortir, j'avais un outil secret au bout du bec : une petite pointe dure, qu'on appelle le diamant !"),
    ("piou", "Je gratte la coquille, je tourne, je pousse avec mes pattes… et crac ! Coucou tout le monde ! Et après, mon diamant est tombé."),
    ("mini", "Bienvenue, Piou ! Quelle aventure pour sortir de sa maison-œuf !"),
], bg_poulailler, {"cocotte": who("cocotte", x=380, y=1010, sc=0.95), "piou": who("piou", x=860, y=1010, sc=0.75, flip=True)},
    extras=tick(poulailler_fx), lab_bg="#e67700", chips_x=1440, chips_y0=300,
    chip_items=[(1, "Couver = garder au chaud", "#e67700"), (2, "Environ 21 jours", "#1c7ed6"),
                (3, "Le diamant du bec", "#7048e8")])

# 9. chant
q_chant = talk2("POURQUOI LES OISEAUX CHANTENT ?", [
    ("mini", "Neuvième question : pourquoi les oiseaux chantent-ils ? Pipo, tu nous chantes quelque chose ?"),
    ("pipo", "Tirili, tirilou ! Avec plaisir ! Tu sais, quand je chante, je parle aux autres oiseaux. Je leur dis : ici, c'est chez moi ! Ce coin de jardin est à moi !"),
    ("pipo", "Et au printemps, les papas oiseaux chantent très fort, pour attirer une amoureuse. Plus le chant est beau, mieux c'est !"),
    ("mini", "Et en hiver, tu chantes aussi ?"),
    ("pipo", "Oui ! Moi, le rouge-gorge, je chante même en hiver, pour garder mon petit territoire. Et parfois, les mamans rouges-gorges chantent aussi !"),
], lambda: bg_verger(1), {"pipo": who("pipo", x=600, y=905, sc=1.0)},
    extras=tick(chant_fx), lab_bg="#7048e8", chips_x=1400, chips_y0=300,
    chip_items=[(1, "« Ici, c'est chez moi ! »", "#7048e8"), (2, "Pour attirer une amoureuse", "#e64980"),
                (4, "Il chante même en hiver", "#1c7ed6")])

# 10. migration
q_depart = talk2("POURQUOI L'HIRONDELLE PART EN HIVER ?", [
    ("mini", "Dixième et dernière grande question ! Pourquoi certains oiseaux s'en vont-ils quand l'hiver arrive ? Virgule, tu fais tes valises ?"),
    ("virgule", "Eh oui, Mini ! Moi, je mange des insectes, et je les attrape en plein vol. Mais en hiver, il fait froid… et les insectes disparaissent."),
    ("virgule", "Alors à la fin de l'été, avec mes amies hirondelles, on s'envole vers l'Afrique, là où il fait chaud et où il y a plein d'insectes !"),
    ("virgule", "Le voyage est très long : des milliers de kilomètres ! On traverse même la mer. Ce grand voyage, ça s'appelle la migration."),
    ("mini", "Et tu reviens quand ?"),
    ("virgule", "Au printemps ! Quand tu verras les hirondelles revenir, tu sauras que les beaux jours sont là. À bientôt !"),
], bg_depart, {"virgule": who("virgule", x=500, y=812, sc=0.8)},
    extras=tick(depart_fx), lab_bg="#d9480f", chips_x=1440, chips_y0=560,
    chip_items=[(1, "Plus d'insectes en hiver", "#495057"), (2, "Direction l'Afrique !", "#e8590c"),
                (3, "La migration", "#3b5bdb")])

# récap
q_recap = talk2("RÉCAPITULONS !", [
    ("mini", "On récapitule avec nos amis à plumes ?"),
    ("pipo", "Les oiseaux sont les seuls à avoir des plumes : pour voler, et pour avoir bien chaud !"),
    ("tissou", "Le nid, c'est le berceau des œufs et des bébés. Moi, je le tisse avec des feuilles !"),
    ("virgule", "Et moi, je le construis avec de la boue ! Puis à la fin de l'été, je pars en Afrique."),
    ("zephyr", "Et le nid du colibri est tout petit, attaché avec des toiles d'araignée !"),
    ("mini", "Bravo, les amis ! Et maintenant… place au quiz !"),
], lambda: bg_verger(0), {
    "pipo": who("pipo", x=330, y=905, sc=0.62),
    "tissou": who("tissou", x=680, y=905, sc=0.62),
    "virgule": who("virgule", x=1040, y=900, sc=0.6),
    "zephyr": who("zephyr", x=1420, y=640, sc=0.55, flip=True),
}, extras=combo(floater("zephyr", 14, 3.0), recap_fx), lab_bg="#2b8a3e", mini_pos=(W - 150, 240))

# quiz
q1 = quiz2(1, "Avec quoi l'hirondelle fait-elle son nid ?", ["Des cailloux", "De la boue", "De la neige"], 1, [
    "Question numéro un ! Avec quoi l'hirondelle construit-elle son nid ? Des cailloux, de la boue, ou de la neige ?",
    "De la boue ! Une petite boulette à la fois, avec de la paille, le tout collé avec de la salive.",
])
q2 = quiz2(2, "Les oiseaux ont-ils des dents ?", ["Oui, plein !", "Juste deux", "Non, aucune"], 2, [
    "Question numéro deux ! Les oiseaux ont-ils des dents ? Oui, plein ! Juste deux… ou non, aucune ?",
    "Non, aucune ! Les oiseaux ont un bec, et chaque bec est un outil : marteau, paille, ou pince à graines.",
])
q3 = quiz2(3, "Pourquoi l'hirondelle part-elle en hiver ?", ["Pour skier", "Pour trouver des insectes", "Pour dormir"], 1, [
    "Dernière question ! Pourquoi l'hirondelle part-elle quand l'hiver arrive ? Pour skier, pour trouver des insectes, ou pour dormir ?",
    "Pour trouver des insectes ! En hiver, il n'y en a presque plus ici. Alors elle s'envole vers l'Afrique, où il fait chaud.",
])

s_out = outro2([
    "Bravo ! Maintenant, les oiseaux n'ont presque plus de secrets pour toi !",
    "Pipo, Tissou, Virgule et Zéphyr te disent au revoir ! Et toi, quel nid t'a le plus étonné ? Celui en boue, celui tissé, ou le tout petit nid du colibri ?",
    "Demain matin, ouvre grand tes oreilles : un oiseau chantera peut-être sous ta fenêtre. À très vite sur MiniWonder !",
], lambda: bg_verger(1), parade=[(lambda b: rougegorge(b), 0.45), (lambda b: tisserin(b), 0.45),
                                (lambda b: hirondelle(b), 0.42), (lambda b: colibri(b), 0.42)])

SCENES = [s_intro, q_plumes, q_bec, q_vol, q_pasvol, q_nid, q_boue, q_colibri, q_oeuf, q_chant, q_depart,
          q_recap, q1, q2, q3, s_out]

STYLE = 3  # len(published.videos) % 4 = 27 % 4
NAME = "MiniWonder_28_Les_oiseaux_et_leurs_nids"
OUT = "/home/claude/mw/out/oiseaux"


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
