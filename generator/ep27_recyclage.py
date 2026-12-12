"""Épisode 27 (aventure) : Le recyclage, le voyage de Pétille la bouteille.
Mini suit Pétille, une bouteille en plastique vide trouvée dans le parc : bac de tri, camion, centre de tri,
usine de recyclage… jusqu'à sa nouvelle vie. En chemin : Caramel l'écureuil, Coquillo le bernard-l'ermite,
Nacre la tortue de mer et Gigi le ver de terre. Tous parlent."""
import math, random, os, sys
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep06_aimants import tortue
from ep09_plante import ver
from ep13_foret import ecureuil

OL = "#3a2e2a"
ST = {"squash": 0.0, "new": False, "hidden": False}


def reset():
    ST.update(squash=0.0, new=False, hidden=False)


# ================================================================ objets
@lru_cache(None)
def petille(blink=False, mouth_state="smile", squash=0.0, new=False):
    """Pétille la bouteille en plastique : transparente bleutée, bouchon bleu, bande verte, petits bras.
    squash : aplatie (dans la balle) ; new : toute neuve et brillante."""
    p = Pen(300, 600)
    body = (190, 235, 255, 200) if not new else (200, 245, 255, 220)
    sq = squash
    w = 95 * (1 + 0.35 * sq)
    top = 150 + 170 * sq
    # bras
    for s in (-1, 1):
        p.stroke([(150 + s * (w - 8), 380), (150 + s * (w + 38), 330 - 10 * s), (150 + s * (w + 52), 300)],
                 "#bfe9ff", 14, 12, OL, 3)
        p.circ(150 + s * (w + 52), 296, 14, "#bfe9ff", OL, 3)
    # goulot et bouchon
    p.poly([(150 - 38, top + 40), (150 - 30, top - 30), (150 + 30, top - 30), (150 + 38, top + 40)], body, OL, 5)
    p.rect(150 - 40, top - 75, 150 + 40, top - 25, 10, "#1c7ed6", OL, 5)
    for k in range(5):
        p.line([(150 - 28 + k * 14, top - 68), (150 - 28 + k * 14, top - 32)], "#1864ab", 3)
    # corps
    p.rect(150 - w, top + 20, 150 + w, 585, 60, body, OL, 6)
    for k in range(3):   # anneaux du fond
        p.arc(150, 520 + k * 14, w * 0.8, 10, 10, 170, (90, 160, 200, 140), 3)
    by = 400 + 50 * sq
    p.rect(150 - w + 4, by, 150 + w - 4, by + 70 - 20 * sq, 4, "#69db7c", OL, 4)
    p.line([(150 - w + 20, by + 35 - 10 * sq), (150 + w - 20, by + 35 - 10 * sq)], "#ffffff", 6)
    p.ell(150 - w * 0.55, top + 110, 12, 60, (255, 255, 255, 170))
    if sq > 0.3:
        for k in range(3):
            p.line([(150 - w + 10, top + 60 + k * 55), (150 - w + 40, top + 75 + k * 55)], (60, 120, 160, 160), 4)
            p.line([(150 + w - 10, top + 70 + k * 55), (150 + w - 40, top + 85 + k * 55)], (60, 120, 160, 160), 4)
    fy = (top + 40 + by) / 2 if sq else (top + by) / 2 + 20
    eye(p, 150 - 30, fy - 18, 17, closed=blink)
    eye(p, 150 + 30, fy - 18, 17, closed=blink)
    cheek(p, 150 - 58, fy + 12, 13)
    cheek(p, 150 + 58, fy + 12, 13)
    art.mouth(p, 150, fy + 16, 17, mouth_state)
    img = p.done()
    if new:
        q = Pen(300, 600)
        for x, y, r in ((70, 120, 22), (245, 230, 16), (60, 560, 14)):
            q.poly([(x, y - r), (x + r * 0.3, y - r * 0.3), (x + r, y), (x + r * 0.3, y + r * 0.3), (x, y + r),
                    (x - r * 0.3, y + r * 0.3), (x - r, y), (x - r * 0.3, y - r * 0.3)], "#ffd43b", OL, 2)
        img.alpha_composite(q.done())
    return img


@lru_cache(None)
def coquillo(blink=False, mouth_state="smile"):
    """Coquillo le bernard-l'ermite : coquille spirale crème et orange, corps rouge orangé, yeux sur tiges, pinces."""
    p = Pen(560, 460)
    # pattes
    for k in range(3):
        x0 = 300 + k * 38
        p.stroke([(x0, 330), (x0 + 30, 395), (x0 + 50, 440)], "#f76707", 13, 9, OL, 3)
    # coquille
    p.poly(rot_ell(220, 270, 190, 160, -10), "#ffe8cc", OL, 6)
    for r, col in ((150, "#ffc078"), (105, "#ffd8a8"), (62, "#ffa94d"), (28, "#ffd8a8")):
        p.ell(250 - (150 - r) * 0.25, 255 - (150 - r) * 0.1, r, r * 0.82, col, OL, 4)
    p.ell(130, 210, 25, 50, (255, 255, 255, 120))
    for a in range(0, 360, 45):   # stries
        aa = math.radians(a)
        p.line([(250 + 120 * math.cos(aa), 255 + 100 * math.sin(aa)), (250 + 145 * math.cos(aa), 255 + 122 * math.sin(aa))],
               "#e8590c", 3)
    # corps et tête
    p.ell(420, 300, 85, 70, "#fa5252", OL, 5)
    # tiges des yeux
    for dx in (-26, 26):
        p.stroke([(430 + dx * 0.5, 250), (440 + dx, 180)], "#fa5252", 14, 12, OL, 3)
        p.circ(440 + dx, 165, 30, "#ffffff", OL, 4)
        eye(p, 443 + dx, 167, 18, closed=blink)
    # pinces
    p.stroke([(450, 340), (500, 370)], "#f03e3e", 22, 18, OL, 3)
    p.ell(510, 380, 42, 30, "#f03e3e", OL, 4)
    p.poly([(520, 360), (552, 352), (535, 382)], "#ffe3e3")
    p.stroke([(395, 350), (375, 395)], "#f03e3e", 16, 14, OL, 3)
    p.ell(372, 405, 28, 20, "#f03e3e", OL, 4)
    cheek(p, 380, 300, 12)
    cheek(p, 478, 296, 12)
    art.mouth(p, 432, 312, 18, mouth_state)
    return p.done()


@lru_cache(None)
def bin_(kind, size=1.0):
    """Poubelles de tri : 'jaune' (emballages), 'verre', 'compost', 'gris' (ordures ménagères)."""
    p = Pen(300, 380)
    if kind == "verre":
        p.rect(20, 70, 280, 375, 70, "#2f9e44", OL, 6)
        p.rect(110, 40, 190, 80, 12, "#2b8a3e", OL, 5)
        p.ell(150, 130, 60, 14, "#1b4332", OL, 3)
        p.poly([(130, 300), (130, 220), (140, 205), (140, 180), (160, 180), (160, 205), (170, 220), (170, 300)],
               "#d3f9d8", OL, 4)
        p.rect(185, 250, 235, 300, 8, "#d3f9d8", OL, 4)
        p.rect(182, 240, 238, 256, 4, "#ffd43b", OL, 3)
    else:
        col, lid = {"jaune": ("#fcc419", "#f59f00"), "compost": ("#a0522d", "#8b4513"),
                    "gris": ("#868e96", "#495057")}[kind]
        p.poly([(40, 90), (260, 90), (245, 360), (55, 360)], col, OL, 6)
        p.rect(25, 60, 275, 100, 14, lid, OL, 6)
        p.rect(120, 42, 180, 64, 8, lid, OL, 4)
        for x in (80, 220):
            p.circ(x, 362, 18, "#343a40", OL, 3)
        if kind == "jaune":
            p.poly([(95, 300), (95, 200), (105, 185), (105, 165), (125, 165), (125, 185), (135, 200), (135, 300)],
                   "#bfe9ff", OL, 4)
            p.rect(160, 220, 210, 300, 10, "#ced4da", OL, 4)
            p.rect(160, 235, 210, 260, 0, "#e64980")
            p.rect(160, 220, 210, 300, 10, None, OL, 4)
        elif kind == "compost":
            for y in (150, 210, 270, 330):
                p.line([(52, y), (248, y)], "#6f3a1c", 4)
            p.ell(150, 240, 40, 46, "#ffe066", OL, 4)
            p.rect(140, 176, 160, 198, 4, "#8d5a32")
            p.ell(150, 240, 18, 32, "#f8f9fa")
        else:
            p.poly([(105, 300), (115, 200), (185, 200), (195, 300)], "#343a40", OL, 4)
            p.poly([(130, 200), (150, 175), (170, 200)], "#343a40", OL, 3)
    img = p.done()
    if size != 1.0:
        img = img.resize((int(300 * size), int(380 * size)), Image.LANCZOS)
    return img


@lru_cache(None)
def canette(col="#e64980", crushed=False):
    p = Pen(110, 180)
    if crushed:
        p.poly([(10, 120), (100, 110), (105, 165), (8, 170)], "#ced4da", OL, 4)
        p.poly([(18, 128), (96, 120), (96, 150), (18, 158)], col)
        return p.done()
    p.rect(10, 20, 100, 170, 16, "#ced4da", OL, 4)
    p.rect(12, 50, 98, 140, 0, col)
    p.ell(55, 24, 40, 10, "#e9ecef", OL, 3)
    p.ell(38, 90, 8, 30, (255, 255, 255, 120))
    return p.done()


@lru_cache(None)
def conserve():
    p = Pen(140, 150)
    p.rect(10, 15, 130, 140, 10, "#adb5bd", OL, 4)
    for y in (45, 75, 105):
        p.line([(12, y), (128, y)], "#868e96", 3)
    p.rect(12, 55, 128, 95, 0, "#ff922b")
    p.ell(70, 18, 58, 12, "#dee2e6", OL, 3)
    return p.done()


@lru_cache(None)
def bocal():
    p = Pen(150, 190)
    p.rect(20, 10, 130, 45, 8, "#f03e3e", OL, 4)
    p.rect(15, 40, 135, 185, 30, (210, 245, 230, 200), OL, 4)
    p.ell(50, 100, 10, 35, (255, 255, 255, 170))
    return p.done()


@lru_cache(None)
def bouteille_verre():
    p = Pen(110, 260)
    p.poly([(15, 255), (15, 120), (40, 80), (40, 20), (70, 20), (70, 80), (95, 120), (95, 255)], "#40c057", OL, 4)
    p.rect(36, 6, 74, 26, 6, "#2b8a3e", OL, 3)
    p.ell(32, 170, 7, 40, (255, 255, 255, 130))
    return p.done()


@lru_cache(None)
def journal():
    p = Pen(220, 170)
    p.rect(8, 8, 212, 162, 8, "#f8f9fa", OL, 4)
    p.rect(22, 22, 198, 46, 4, "#495057")
    p.rect(22, 60, 100, 120, 4, "#74c0fc")
    for y in range(62, 150, 16):
        p.line([(112, y), (196, y)], "#adb5bd", 5)
    for y in (132, 148):
        p.line([(22, y), (100, y)], "#adb5bd", 5)
    return p.done()


@lru_cache(None)
def carton():
    p = Pen(220, 200)
    p.poly([(20, 70), (110, 40), (200, 70), (110, 100)], "#e3b27a", OL, 4)
    p.poly([(20, 70), (110, 100), (110, 190), (20, 160)], "#c98c4e", OL, 4)
    p.poly([(110, 100), (200, 70), (200, 160), (110, 190)], "#d9a066", OL, 4)
    p.line([(60, 85), (155, 55)], "#a8743e", 5)
    return p.done()


@lru_cache(None)
def epluchures():
    p = Pen(260, 170)
    p.poly([(30, 150), (60, 70), (100, 40), (90, 90), (120, 150)], "#ffe066", OL, 4)   # peau de banane
    p.poly([(120, 150), (110, 90), (145, 50), (140, 110), (170, 150)], "#fcc419", OL, 4)
    p.rect(92, 30, 108, 50, 4, "#8d5a32")
    p.ell(210, 110, 34, 48, "#fff3bf", OL, 4)   # trognon de pomme
    p.ell(210, 62, 30, 14, "#e03131", OL, 3)
    p.ell(210, 158, 26, 12, "#e03131", OL, 3)
    p.line([(210, 50), (214, 28)], "#8d5a32", 5)
    return p.done()


@lru_cache(None)
def sac_plastique():
    p = Pen(200, 220)
    p.poly([(30, 70), (170, 70), (185, 200), (15, 200)], (240, 248, 255, 190), OL, 4)
    for s in (55, 145):
        p.arc(s, 70, 28, 50, 180, 360, OL, 5)
    p.line([(60, 110), (80, 180)], (180, 200, 220, 160), 3)
    p.line([(130, 100), (120, 185)], (180, 200, 220, 160), 3)
    return p.done()


@lru_cache(None)
def meduse():
    p = Pen(200, 240)
    for k in range(5):
        x = 45 + k * 28
        p.stroke([(x, 110), (x + 10 * math.sin(k), 160), (x - 6, 225)], "#e599f7", 8, 4)
    p.poly([(20, 115)] + [(100 + 80 * math.cos(a), 110 - 80 * math.sin(a)) for a in
                          [math.pi * i / 20 for i in range(21)]] + [(180, 115)], "#f3d9fa", OL, 4)
    p.ell(70, 70, 12, 22, (255, 255, 255, 160))
    eye(p, 80, 88, 9)
    eye(p, 120, 88, 9)
    p.arc(100, 100, 10, 7, 20, 160, OL, 3)
    return p.done()


@lru_cache(None)
def balle(n=0):
    """Balle de bouteilles pressées (gros cube)."""
    p = Pen(380, 340)
    p.poly([(30, 100), (190, 40), (350, 100), (190, 160)], "#a5d8ff", OL, 5)
    p.poly([(30, 100), (190, 160), (190, 330), (30, 270)], "#74c0fc", OL, 5)
    p.poly([(190, 160), (350, 100), (350, 270), (190, 330)], "#8ccff8", OL, 5)
    rnd = random.Random(n)
    for _ in range(26):
        x, y = rnd.uniform(45, 335), rnd.uniform(120, 300)
        if x < 190:
            y = min(y, 270 + (x - 30) * 0.37 - 15)
        p.rect(x - 16, y - 8, x + 16, y + 8, 6, rnd.choice(["#d0ebff", "#e7f5ff", "#69db7c", "#ffffff"]), OL, 2)
    for x in (110, 270):
        p.line([(x, 40 + (190 - abs(190 - x)) * 0.0 + 30), (x, 320 - abs(190 - x) * 0.37)], "#495057", 5)
    return p.done()


@lru_cache(None)
def paillettes(n=3):
    p = Pen(300, 160)
    rnd = random.Random(n)
    p.ell(150, 125, 140, 35, (200, 230, 250, 255), OL, 4)
    for _ in range(45):
        x, y = rnd.gauss(150, 55), rnd.uniform(70, 135)
        r = rnd.uniform(8, 15)
        p.poly([(x - r, y), (x, y - r * 0.6), (x + r, y + 2), (x - 2, y + r * 0.6)],
               rnd.choice(["#d0ebff", "#a5d8ff", "#ffffff", "#e7f5ff"]), "#4dabf7", 2)
    return p.done()


@lru_cache(None)
def pull():
    p = Pen(380, 330)
    col, dk = "#15aabf", "#0c8599"
    p.poly([(110, 40), (40, 80), (10, 230), (70, 240), (90, 140), (95, 310), (285, 310), (290, 140), (310, 240),
            (370, 230), (340, 80), (270, 40)], col, OL, 6)
    p.arc(190, 40, 80, 45, 0, 180, OL, 6)
    p.ell(190, 52, 70, 26, dk)
    for y in (290,):
        p.line([(98, y), (282, y)], dk, 10)
    for x, y in ((150, 170), (230, 200), (180, 240), (140, 110), (240, 120)):
        p.circ(x, y, 14, "#ffffff")
    return p.done()


@lru_cache(None)
def ours():
    p = Pen(260, 290)
    c, lt = "#ffa94d", "#ffe8cc"
    for s in (-1, 1):
        p.circ(130 + s * 70, 45, 34, c, OL, 5)
        p.circ(130 + s * 70, 45, 17, lt)
        p.ell(130 + s * 82, 255, 40, 30, c, OL, 5)
        p.ell(130 + s * 95, 175, 26, 40, c, OL, 5)
    p.ell(130, 200, 78, 80, c, OL, 5)
    p.ell(130, 210, 46, 50, lt)
    p.circ(130, 95, 72, c, OL, 5)
    p.ell(130, 118, 32, 24, lt)
    p.ell(130, 108, 12, 8, OL)
    eye(p, 105, 85, 10)
    eye(p, 155, 85, 10)
    p.arc(130, 122, 10, 7, 20, 160, OL, 3)
    return p.done()


@lru_cache(None)
def gourde():
    p = Pen(120, 260)
    p.rect(35, 5, 85, 45, 10, "#495057", OL, 4)
    p.rect(15, 40, 105, 255, 30, "#20c997", OL, 5)
    p.rect(15, 120, 105, 160, 0, "#ffffff")
    p.rect(15, 40, 105, 255, 30, None, OL, 5)
    p.ell(38, 90, 7, 26, (255, 255, 255, 150))
    return p.done()


@lru_cache(None)
def sac_tissu():
    p = Pen(220, 250)
    p.arc(110, 80, 60, 70, 180, 360, "#f08c00", 12)
    p.rect(25, 80, 195, 245, 14, "#ffd8a8", OL, 5)
    for x, y, c in ((80, 150, "#ff6b6b"), (140, 190, "#51cf66"), (120, 130, "#339af0")):
        p.circ(x, y, 16, c)
    return p.done()


@lru_cache(None)
def pot_crayons():
    p = Pen(170, 280)
    for k, c in enumerate(("#f03e3e", "#1c7ed6", "#37b24d", "#fab005")):
        x = 45 + k * 26
        p.poly([(x - 10, 140), (x - 10, 40 + k * 12), (x, 18 + k * 12), (x + 10, 40 + k * 12), (x + 10, 140)], c, OL, 3)
    p.rect(10, 110, 160, 275, 26, (210, 245, 230, 220), OL, 5)
    p.rect(10, 170, 160, 215, 0, "#ffd43b")
    p.rect(10, 110, 160, 275, 26, None, OL, 5)
    return p.done()


@lru_cache(None)
def camion(wheel=0):
    """Camion de collecte des déchets, tourné vers la droite (vert et blanc, sans marque)."""
    p = Pen(760, 400)
    p.rect(20, 70, 520, 320, 30, "#e9ecef", OL, 6)
    p.rect(40, 90, 500, 300, 20, "#ced4da")
    for x in range(80, 500, 70):
        p.line([(x, 100), (x, 290)], "#adb5bd", 6)
    p.rect(20, 200, 520, 245, 0, "#40c057")
    p.rect(20, 70, 520, 320, 30, None, OL, 6)
    p.poly([(540, 320), (540, 130), (650, 130), (730, 220), (740, 320)], "#40c057", OL, 6)
    p.poly([(565, 150), (640, 150), (700, 215), (565, 215)], "#a5d8ff", OL, 5)
    p.rect(700, 270, 745, 300, 8, "#ffd43b", OL, 3)
    p.rect(-5, 250, 30, 320, 6, "#495057", OL, 4)
    for x in (150, 420, 640):
        p.circ(x, 330, 55, "#343a40", OL, 5)
        p.circ(x, 330, 24, "#adb5bd", OL, 3)
        a = math.radians(wheel * 45)
        p.line([(x, 330), (x + 22 * math.cos(a), 330 + 22 * math.sin(a))], OL, 5)
    p.rect(600, 100, 640, 130, 6, "#ff922b", OL, 3)
    return p.done()


@lru_cache(None)
def aimant_geant():
    p = Pen(260, 280)
    p.rect(115, 0, 145, 70, 4, "#868e96", OL, 4)
    p.arc(130, 140, 100, 90, 180, 360, OL, 66)
    p.arc(130, 140, 100, 90, 180, 360, "#f03e3e", 54)
    for x in (30, 230):
        p.rect(x - 28, 135, x + 28, 230, 4, "#f03e3e", OL, 5)
        p.rect(x - 28, 200, x + 28, 260, 4, "#dee2e6", OL, 5)
    return p.done()


@lru_cache(None)
def machine_optique(on=False):
    p = Pen(320, 300)
    p.rect(10, 10, 310, 200, 26, "#7048e8", OL, 6)
    p.rect(40, 40, 280, 120, 14, "#e5dbff", OL, 4)
    p.circ(160, 80, 32, "#ffffff", OL, 4)
    eye(p, 160, 82, 18)
    for k, c in enumerate(("#51cf66", "#fcc419", "#ff6b6b")):
        p.circ(80 + k * 80, 160, 16, c if on or k == 0 else "#adb5bd", OL, 3)
    if on:
        p.poly([(110, 200), (210, 200), (260, 300), (60, 300)], (255, 255, 180, 110))
    return p.done()


@lru_cache(None)
def souffle():
    p = Pen(200, 90, 2)
    for k in range(3):
        p.arc(40 + k * 50, 45, 40, 30 - k * 6, 300, 420, "#e7f5ff", 8)
    return p.done()


@lru_cache(None)
def fleche(size=110, ang=0, col="#ffa94d"):
    p = Pen(140, 80, 2)
    p.poly([(5, 28), (85, 28), (85, 8), (135, 40), (85, 72), (85, 52), (5, 52)], col, OL, 4)
    im = p.done().resize((size, int(size * 80 / 140)), Image.LANCZOS)
    return im.rotate(ang, resample=Image.BICUBIC, expand=True) if ang else im


@lru_cache(None)
def boucle(size=300):
    """Trois flèches en rond (cycle du recyclage)."""
    p = Pen(400, 400, 2)
    for k in range(3):
        a0 = k * 120
        pts = [(200 + 140 * math.cos(math.radians(a)), 200 + 140 * math.sin(math.radians(a)))
               for a in range(a0 + 10, a0 + 95, 4)]
        p.stroke(pts, OL, 54)
        p.stroke(pts, "#40c057", 40)
        a = math.radians(a0 + 100)
        ax, ay = 200 + 140 * math.cos(a), 200 + 140 * math.sin(a)
        tx, ty = -math.sin(a), math.cos(a)
        nx, ny = math.cos(a), math.sin(a)
        p.poly([(ax + tx * 40, ay + ty * 40), (ax - tx * 10 + nx * 50, ay - ty * 10 + ny * 50),
                (ax - tx * 10 - nx * 50, ay - ty * 10 - ny * 50)], "#40c057", OL, 5)
    im = p.done()
    return im.resize((size, size), Image.LANCZOS)


@lru_cache(None)
def blank():
    return Image.new("RGBA", (4, 4), (0, 0, 0, 0))


# ================================================================ décors
def _tree(p, x, y, s=1.0, autumn=False):
    p.rect(x - 22 * s, y - 230 * s, x + 22 * s, y, 8, "#8d5a32", OL, 5)
    cols = ("#51cf66", "#40c057", "#69db7c") if not autumn else ("#ff922b", "#fab005", "#f76707")
    for dx, dy, r, c in ((-70, -260, 95, 0), (70, -270, 100, 1), (0, -350, 115, 2), (0, -250, 90, 0)):
        p.circ(x + dx * s, y + dy * s, r * s, cols[c], OL, 5)


@lru_cache(None)
def bg_parc(v=0):
    """Le parc. v=1 : automne (feuilles orange)."""
    img = to_img(vgrad("#8fd3ff", "#e7f8ff"))
    p = Pen(W, H, 2)
    hills(p, 760, 40, "#b2f2bb" if not v else "#ffe8a3", 2, 0.8)
    hills(p, 820, 30, "#8ce99a" if not v else "#d8f5a2", 5, 1.2)
    p.rect(0, 860, W, H, 0, "#69db7c" if not v else "#94d82d")
    p.poly([(700, H), (860, 860), (1060, 860), (1260, H)], "#f1d8a8")
    for x, s in ((170, 1.1), (1760, 1.0)):
        _tree(p, x, 900, s, autumn=bool(v))
    # banc
    p.rect(1240, 820, 1580, 845, 6, "#c0803f", OL, 4)
    p.rect(1240, 770, 1580, 795, 6, "#c0803f", OL, 4)
    for x in (1270, 1550):
        p.rect(x - 8, 790, x + 8, 900, 3, "#495057", OL, 3)
    rnd = random.Random(7 + v)
    for _ in range(25):
        x, y = rnd.uniform(0, W), rnd.uniform(880, H)
        if 700 < x < 1260:
            continue
        p.circ(x, y, rnd.uniform(5, 9), "#ffffff" if not v else "#ff922b")
        p.circ(x, y, 3, "#ffd43b")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_rue(v=0):
    img = to_img(vgrad("#a5d8ff", "#f1f9ff"))
    p = Pen(W, H, 2)
    cols = ["#ffc9c9", "#ffec99", "#d0bfff", "#b2f2bb", "#a5d8ff", "#ffd8a8"]
    x = -40
    k = 0
    while x < W:
        w = 280 + (k * 53) % 90
        h = 360 + (k * 71) % 180
        p.rect(x, 760 - h, x + w, 780, 0, cols[k % 6], OL, 5)
        p.poly([(x - 15, 760 - h), (x + w / 2, 660 - h), (x + w + 15, 760 - h)], "#e8590c", OL, 5)
        for r in range(2):
            for c in range(2):
                p.rect(x + 40 + c * (w - 130), 800 - h + r * 120, x + 90 + c * (w - 130), 870 - h + r * 120, 6,
                       "#e7f5ff", OL, 4)
        p.rect(x + w / 2 - 35, 660, x + w / 2 + 35, 780, 6, "#8d5a32", OL, 4)
        x += w + 40
        k += 1
    p.rect(0, 780, W, 850, 0, "#ced4da", OL, 4)
    p.rect(0, 850, W, H, 0, "#868e96")
    for xx in range(40, W, 260):
        p.rect(xx, 955, xx + 130, 970, 4, "#f8f9fa")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_centre():
    """Intérieur du centre de tri : grand hangar, fenêtres en haut, tapis roulant."""
    img = to_img(vgrad("#d0ebff", "#f8f9fa"))
    p = Pen(W, H, 2)
    for x in range(60, W, 300):
        p.rect(x, 60, x + 220, 220, 10, "#e7f5ff", OL, 4)
        p.line([(x + 110, 60), (x + 110, 220)], OL, 3)
    for x in range(0, W, 240):
        p.rect(x, 0, x + 22, 980, 0, "#74c0fc", OL, 3)
    p.rect(0, 250, W, 270, 0, "#4dabf7", OL, 3)
    p.rect(0, 980, W, H, 0, "#adb5bd")
    for x in range(0, W, 120):
        p.line([(x, 980), (x - 60, H)], "#868e96", 3)
    # tapis roulant
    p.rect(-20, 790, W + 20, 840, 20, "#343a40", OL, 5)
    for x in range(60, W, 160):
        p.circ(x, 815, 16, "#868e96", OL, 3)
        p.rect(x - 10, 840, x + 10, 980, 3, "#495057", OL, 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_usine():
    img = to_img(vgrad("#fff4e6", "#ffe8cc"))
    p = Pen(W, H, 2)
    for x in range(0, W, 200):
        p.rect(x, 0, x + 12, 960, 0, "#ffc078")
    p.stroke([(0, 180), (700, 180), (760, 240), (760, 520)], "#adb5bd", 50, 50, OL, 4)
    p.stroke([(W, 150), (1350, 150), (1300, 200), (1300, 420)], "#adb5bd", 50, 50, OL, 4)
    for x, y in ((760, 520), (1300, 420)):
        p.circ(x, y, 10, OL)
    for x, c in ((230, "#74c0fc"), (1680, "#63e6be")):
        p.rect(x - 140, 420, x + 140, 960, 40, c, OL, 6)
        p.ell(x, 420, 140, 40, "#e7f5ff", OL, 6)
        p.rect(x - 60, 600, x + 60, 700, 10, "#ffffff", OL, 4)
        p.circ(x, 650, 30, "#40c057")
    p.rect(0, 960, W, H, 0, "#ced4da")
    for x in range(0, W, 160):
        p.rect(x, 960, x + 80, H, 0, "#dee2e6")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_plage():
    img = to_img(vgrad("#74c0fc", "#e7f5ff"))
    p = Pen(W, H, 2)
    p.circ(1650, 170, 90, "#ffe066")
    p.rect(0, 560, W, 760, 0, "#3bc9db")
    for y in (600, 660, 720):
        pts = [(x, y + 8 * math.sin(x / 50 + y)) for x in range(0, W + 20, 20)]
        p.stroke(pts, "#99e9f2", 6)
    pts = [(x, 760 + 14 * math.sin(x / 90)) for x in range(0, W + 40, 40)]
    p.poly(pts + [(W, H), (0, H)], "#ffe8a3")
    p.stroke(pts, "#ffffff", 14)
    rnd = random.Random(3)
    for _ in range(50):
        p.circ(rnd.uniform(0, W), rnd.uniform(800, H), rnd.uniform(2, 5), "#f0c36d")
    for x, y, c in ((260, 960, "#ffa8a8"), (1500, 1010, "#ffd8a8"), (900, 1040, "#e599f7")):
        p.poly([(x, y - 25), (x + 30, y + 15), (x - 30, y + 15)], c, OL, 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_mer():
    img = to_img(vgrad("#4fc3e8", "#0b5d8a"))
    p = Pen(W, H, 2)
    for k in range(6):
        x = 200 + k * 330
        p.poly([(x - 60, 0), (x + 60, 0), (x + 220, 700), (x + 120, 700)], (255, 255, 255, 25))
    p.poly([(x, 980 + 30 * math.sin(x / 200)) for x in range(0, W + 40, 40)] + [(W, H), (0, H)], "#f2d59b")
    for x in (120, 340, 1580, 1800):
        for k in range(3):
            p.stroke([(x + k * 24, 1000), (x + k * 24 + 30 * math.sin(k + x), 760 - k * 50),
                      (x + k * 24 - 10, 640 - k * 40)], "#2f9e44", 16, 6)
    for x, y, c in ((520, 1010, "#ff8787"), (1320, 1020, "#ffa94d"), (1420, 1000, "#f783ac")):
        for k in range(5):
            a = math.radians(-90 + (k - 2) * 30)
            p.stroke([(x, y), (x + 60 * math.cos(a), y + 60 * math.sin(a))], c, 18, 10)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_potager():
    img = to_img(vgrad("#b5e8ff", "#f4fce3"))
    p = Pen(W, H, 2)
    hills(p, 700, 30, "#c0eb75", 9, 0.9)
    p.rect(0, 720, W, H, 0, "#8d5a32")
    for y in (780, 880, 980):
        p.rect(0, y, W, y + 18, 9, "#6f3a1c")
        for x in range(60, W, 140):
            if 300 < x < 1000 and y > 800:
                continue
            p.stroke([(x, y + 6), (x - 20, y - 50)], "#2f9e44", 12, 6)
            p.stroke([(x, y + 6), (x + 22, y - 46)], "#40c057", 12, 6)
    # barrière
    for x in range(20, W, 110):
        p.rect(x, 560, x + 30, 720, 6, "#f8f9fa", OL, 3)
    p.rect(0, 600, W, 620, 0, "#f8f9fa", OL, 3)
    # composteur en bois
    p.rect(1260, 470, 1620, 760, 6, "#c0803f", OL, 6)
    for y in (530, 590, 650, 710):
        p.line([(1262, y), (1618, y)], "#8d5a32", 5)
    p.poly([(1240, 470), (1440, 400), (1640, 470)], "#a0522d", OL, 6)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_tableau():
    img = to_img(vgrad("#fff3bf", "#ffe8a3"))
    p = Pen(W, H, 2)
    p.rect(70, 170, 1850, 960, 24, "#8d5a32", OL, 6)
    p.rect(100, 200, 1820, 930, 10, "#2b5f4a")
    rnd = random.Random(4)
    for _ in range(12):
        x, y = rnd.uniform(150, 1750), rnd.uniform(250, 880)
        p.line([(x, y), (x + rnd.uniform(40, 120), y + rnd.uniform(-8, 8))], (255, 255, 255, 25), 6)
    p.rect(300, 960, 1600, 990, 8, "#a0522d", OL, 4)
    p.rect(500, 940, 560, 962, 4, "#ffffff")
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ distribution
PET = lambda b=False, m="smile": blank() if ST["hidden"] else petille(b, m, ST["squash"], ST["new"])
PETNEW = lambda b=False, m="smile": petille(b, m, 0.0, True)
CARAMEL = lambda b=False, m="smile": ecureuil(b, m)
COQ = lambda b=False, m="smile": coquillo(b, m)
NACRE = lambda b=False, m="smile": tortue(b, m)
GIGI = lambda b=False, m="smile": ver(b, m)

CAST = {
    "petille": dict(fn=PET, voice=(0.97, 1.26), name="Pétille la bouteille", tag="#1c7ed6"),
    "caramel": dict(fn=CARAMEL, voice=(0.97, 1.2), name="Caramel l'écureuil", tag="#e8590c"),
    "coquillo": dict(fn=COQ, voice=(1.04, 1.08), name="Coquillo le bernard-l'ermite", tag="#f03e3e"),
    "nacre": dict(fn=NACRE, voice="lent", name="Nacre la tortue de mer", tag="#2b8a3e"),
    "gigi": dict(fn=GIGI, voice=(1.12, 1.02), name="Gigi le ver de terre", tag="#d6336c"),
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


def parc_fx(F, S, t):
    reset()
    drift_clouds(F, t, 3, 120, seed=S.idx, scale=0.6)
    birds(F, S, t, 230)


def bubbles(F, t, xs=(500, 900, 1300, 1700), seed=4):
    for i, x0 in enumerate(xs):
        for j in range(3):
            u = ((t * 0.22 + j / 3 + i * 0.17) % 1.0)
            F.put(_bubble(), x0 + 20 * math.sin(t * 2 + j), 980 - u * 800, sc=0.6 + 0.5 * u, alpha=1 - u * 0.7)


@lru_cache(None)
def _bubble():
    p = Pen(40, 40, 2)
    p.circ(20, 20, 16, (255, 255, 255, 60), (255, 255, 255, 200), 3)
    p.circ(14, 14, 4, (255, 255, 255, 220))
    return p.done()


# ================================================================ scènes
def intro_fx(F, S, t):
    parc_fx(F, S, t)
    if t > 1.4:
        k = back_out(prog(t, 1.4, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6)
        F.put(petille(blinking(t, 2), "smile"), 1560, 1000 - hop + (1 - k) * 400, 0.5, rot=rot, anchor="b", sx=sx, sy=sy)
    if t > 2.2:
        k2 = back_out(prog(t, 2.2, 0.6), 2.0)
        F.put(boucle(200), 1800, 760, sc=max(0.05, k2), rot=(t * 30) % 360)
    if t > 2.8:
        k3 = back_out(prog(t, 2.8, 0.6), 2.0)
        F.put(pull(), 1240, 980, sc=0.45 * max(0.05, k3), anchor="b", rot=math.sin(t * 2) * 4)


s_intro = intro2("Le voyage d'une bouteille", [
    "Une bouteille vide peut devenir… un pull tout doux ! Incroyable, non ? Reste jusqu'au bout : tu sauras combien de bouteilles il faut pour fabriquer un pull !",
    "Coucou, c'est Mini ! Aujourd'hui, je pars à l'aventure avec une nouvelle amie, une bouteille en plastique qui s'appelle Pétille.",
    "Ensemble, nous allons suivre le grand voyage du recyclage. C'est parti !",
], lambda: bg_parc(0), title_cue=1, extras=intro_fx, title_ol="#1c7ed6")


# ---- 1. Pétille dans le parc, avec Caramel
def parc1_fx(F, S, t):
    parc_fx(F, S, t)


d_petille = talk2("PÉTILLE LA BOUTEILLE", [
    ("mini", "Oh ! Qui est là, toute seule dans l'herbe du parc ?"),
    ("petille", "Bonjour Mini ! Bonjour les amis ! Je m'appelle Pétille, je suis une bouteille en plastique. Quelqu'un a bu toute mon eau… et puis m'a oubliée ici."),
    ("caramel", "Coucou ! C'est moi, Caramel, l'écureuil ! Pétille, tu ne peux pas rester dans l'herbe."),
    ("caramel", "Un déchet en plastique jeté dans la nature peut y rester très, très longtemps. Des centaines d'années !"),
    ("mini", "Ça tombe bien, Pétille : une bouteille vide, ce n'est pas la fin. Avec le recyclage, tu peux avoir une deuxième vie !"),
    ("petille", "Une deuxième vie ? Youpi ! On y va !"),
], lambda: bg_parc(0), {
    "petille": who("petille", x=560, y=1010, sc=0.75),
    "caramel": who("caramel", x=1000, y=1010, sc=0.75, flip=True, enter=("c2", 2300, 1.5)),
}, extras=parc1_fx, lab_bg="#1c7ed6", chips_x=1500, chips_y0=330,
    chip_items=[(3, "Des centaines d'années !", "#e8590c"), (4, "Une 2e vie", "#2f9e44")])


# ---- 2. la bonne poubelle
BINS = [("jaune", 2, "Emballages"), ("verre", 3, "Verre"), ("compost", 4, "Épluchures"), ("gris", 5, "Le reste")]


def bins_actor(world, S, t, shift):
    reset()
    for k, (kind, ci, txt) in enumerate(BINS):
        x = 330 + k * 270
        t0 = S.cue(ci) - 0.1
        sx, sy, rot, hop = dance_params(S, t, 0.25, k * 0.2)
        if t < t0:
            continue
        pop(world, bin_(kind, 0.72), x, 960 - hop * 0.3, t, t0, 1.0, anchor="b")
        pop(world, label(txt, 40, ("#f59f00", "#2f9e44", "#8b4513", "#495057")[k]), x, 1005, t, t0 + 0.25)
        pop(world, (canette("#e64980"), bouteille_verre(), epluchures(), sac_plastique())[k], x, 560, t, t0 + 0.4,
            (0.8, 0.6, 0.7, 0.55)[k], rot=math.sin(t * 2 + k) * 5, alpha=1 - shift)
    # Pétille saute dans le bac jaune
    tj = S.cue(6)
    if t < tj:
        sx, sy, rot, hop = dance_params(S, t, 0.5)
        world.put(petille(blinking(t, 1), "smile"), 140, 990 - hop, 0.4, anchor="b", rot=rot)
    else:
        k = prog(t, tj, 1.2)
        if k < 1:
            world.put(petille(False, "open"), 140 + 190 * k, 990 - math.sin(math.pi * k) * 420 - 300 * k,
                      0.4 * (1 - 0.5 * k), anchor="b", rot=360 * k)
        sparkle_burst(world, 330, 700, t, tj + 1.0, 12, 160, seed=3)


e_poubelles = topic2("LA BONNE POUBELLE", [
    "Première étape : la bonne poubelle. Car on ne jette pas tout au même endroit : on trie !",
    "Il y a plusieurs poubelles, de couleurs différentes.",
    "Le bac de tri, souvent jaune, est pour les emballages : bouteilles en plastique, canettes, boîtes de conserve, cartons et papiers.",
    "Les bouteilles et les pots en verre vont dans un conteneur à part, souvent vert.",
    "Les épluchures de fruits et de légumes peuvent aller au compost.",
    "Et le reste va dans la poubelle des ordures ménagères. Les couleurs changent selon les villes : regarde bien les dessins sur les poubelles !",
    "Alors, Pétille, c'est le bac de tri des emballages ! Hop !",
], lambda: bg_rue(0), bins_actor, lab_bg="#f59f00", chips_x=1560, chips_y0=330, extras=lambda F, S, t: drift_clouds(F, t, 2, 110, seed=3, scale=0.5),
    chip_items=[(0, "On trie !", "#f59f00")],
    fact=(5, "Bien trier, c'est le premier geste du recyclage : sans tri, une bouteille ne peut pas être recyclée !"),
    fact_cx=1330)


# ---- 3. le camion
def camion_actor(world, S, t, shift):
    reset()
    t1 = S.cue(1)
    k = ease_in_out(prog(t, t1 - 0.6, 2.5))
    x = -500 + 1250 * k
    t3 = S.cue(3)
    if t > t3:
        x += 1500 * ease_in_out(prog(t, t3, 3.0))
    wheel = int((x / 40)) % 8
    world.put(bin_("jaune", 0.75), 1180, 975 - 0 if t < t1 + 3.0 else 975, anchor="b",
              alpha=1.0)
    if t1 + 2.6 < t < t1 + 4.0:
        k2 = prog(t, t1 + 2.6, 1.4)
        world.put(petille(False, "open"), 1180 - 400 * k2, 700 - math.sin(math.pi * k2) * 250, 0.3, rot=-300 * k2)
    world.put(camion(wheel), x, 1000, 1.0, anchor="b")
    if S.cue(2) < t < t3 + 0.5:
        pop(world, label("Vers le centre de tri", 46, "#2f9e44"), 960, 330, t, S.cue(2))


e_camion = topic2("LE CAMION DE COLLECTE", [
    "Quelques jours plus tard, tôt le matin… vroum ! Voici le camion de collecte.",
    "Il s'arrête devant chaque maison. Le bac jaune est soulevé, vidé dans le camion… et hop, Pétille est dedans, avec les canettes et les cartons !",
    "Le camion ramasse ainsi les emballages de toute la ville.",
    "Puis il les emporte vers un endroit très spécial : le centre de tri. En route !",
], lambda: bg_rue(0), camion_actor, lab_bg="#2f9e44", chips_x=1560, chips_y0=330,
    extras=lambda F, S, t: drift_clouds(F, t, 2, 110, seed=5, scale=0.5),
    chip_items=[(0, "Tôt le matin", "#f08c00")])


# ---- 4. le centre de tri
ITEMS = [("can", 0.0), ("pet", 0.9), ("conserve", 1.8), ("pap", 2.7), ("pet2", 3.6), ("can2", 4.5), ("conserve2", 5.4),
         ("pet3", 6.3)]


def tri_actor(world, S, t, shift):
    reset()
    t0 = S.cue(1) - 0.5
    mag_x, opt_x = 620, 1120
    world.put(aimant_geant(), mag_x, 470, 0.9)
    world.put(machine_optique(t > S.cue(3) and int(t * 4) % 2 == 0), opt_x, 600, 0.8)
    speed = 170
    for name, off in ITEMS:
        u = t - t0 - off
        if u < 0:
            continue
        x = -80 + speed * ((u) % 13.0)
        if (u // 13.0) > 0 and t < S.cue(4):
            pass
        y = 790
        base = name.rstrip("23")
        if base == "conserve":
            sp, sc = conserve(), 0.6
            if x > mag_x - 40:
                kk = clamp((x - (mag_x - 40)) / 120)
                world.put(sp, mag_x, 600 + (1 - kk) * (y - 600 - 40), sc, anchor="b")
                continue
        elif base == "pet":
            sp, sc = petille(blinking(t, 4), "smile") if name == "pet" else petille(False, "smile"), 0.2
            if x > opt_x:
                kk = clamp((x - opt_x) / 200)
                world.put(sp, opt_x + 60 + 260 * kk, y - 300 * math.sin(math.pi * min(1, kk) * 0.5), sc, anchor="b",
                          rot=-200 * kk)
                if kk < 0.6:
                    world.put(souffle(), opt_x + 40, y - 90, 0.8)
                continue
        elif base == "can":
            sp, sc = canette("#e64980" if name == "can" else "#4dabf7"), 0.55
        else:
            sp, sc = journal(), 0.45
        if x < W + 100:
            world.put(sp, x, y, sc, anchor="b")
    if t > S.cue(5):
        pop(world, balle(1), 1640, 780, t, S.cue(5) + 0.2, 0.9, anchor="b")
    pop(world, label("Aimant", 40, "#f03e3e"), mag_x, 300, t, S.cue(2))
    pop(world, label("Trieur optique", 40, "#7048e8"), opt_x, 440, t, S.cue(3))


e_tri = topic2("LE CENTRE DE TRI", [
    "Nous voici dans le centre de tri ! Une immense usine, pleine de tapis roulants.",
    "Les emballages défilent, et des machines les séparent, chacun dans sa famille.",
    "Regarde ! Un aimant géant attrape les boîtes de conserve en acier, parce que l'acier est attiré par l'aimant.",
    "Plus loin, une machine maline reconnaît chaque matière avec une lumière spéciale. Une bouteille en plastique ? Pfff ! Un jet d'air la pousse sur un autre tapis !",
    "Des personnes vérifient aussi à la main que tout est bien rangé.",
    "Enfin, une grosse presse écrase les bouteilles toutes ensemble, en gros cubes qu'on appelle des balles.",
], bg_centre, tri_actor, lab_bg="#7048e8", chips_x=1560, chips_y0=330, mini_pos=(W - 160, 200),
    chip_items=[],
    fact=(4, "Dans un centre de tri moderne, les machines font environ neuf dixièmes du tri. Des personnes font le reste à la main."),
    fact_cx=1150)


# ---- 5. dans la balle
def balle_fx(F, S, t):
    reset()
    ST["squash"] = 1.0 if t < S.cue(4) else 1.0 - ease_in_out(prog(t, S.cue(4), 1.0))
    F.put(balle(2), 360, 1000, 0.9, anchor="b")
    F.put(balle(4), 1480, 1000, 0.8, anchor="b")


d_balle = talk2("TOUTE APLATIE !", [
    ("petille", "Ouille ouille ! Je suis toute aplatie, serrée avec des centaines d'autres bouteilles !"),
    ("mini", "Ne t'inquiète pas, Pétille ! Les bouteilles prennent moins de place comme ça, et elles voyagent mieux."),
    ("petille", "Et maintenant, où va-t-on ?"),
    ("mini", "Un camion va emporter ta balle jusqu'à une usine de recyclage, pour ta transformation !"),
    ("petille", "Ooh, je suis impatiente ! Allez, je reprends ma forme pour le voyage !"),
    ("mini", "Suis-nous bien… Et tout à l'heure, le grand quiz !"),
], bg_centre, {"petille": who("petille", x=920, y=1000, sc=0.8)}, extras=balle_fx, lab_bg="#1c7ed6",
    chips_x=1480, chips_y0=330, mini_pos=(W - 160, 200),
    chip_items=[(1, "Moins de place", "#1c7ed6"), (3, "Vers l'usine", "#e8590c")])


# ---- 6. l'usine de recyclage
STEPS = [(1, "Lavée", 540), (2, "Broyée", 840), (3, "Paillettes", 1140), (4, "Fondue", 1420)]


@lru_cache(None)
def _granules():
    p = Pen(260, 140)
    rnd = random.Random(9)
    p.ell(130, 110, 120, 28, "#dee2e6", OL, 4)
    for _ in range(60):
        p.ell(rnd.gauss(130, 45), rnd.uniform(55, 110), 10, 8, rnd.choice(["#d0ebff", "#a5d8ff", "#e7f5ff"]), "#4dabf7", 2)
    return p.done()


@lru_cache(None)
def _douche(n):
    p = Pen(260, 300, 2)
    p.rect(60, 0, 200, 40, 10, "#adb5bd", OL, 4)
    rnd = random.Random(n)
    for k in range(14):
        x = 75 + k * 9 + rnd.uniform(-4, 4)
        y = 60 + ((k * 37 + n * 23) % 200)
        p.ell(x, y, 5, 12, "#74c0fc")
    return p.done()


def usine_actor(world, S, t, shift):
    reset()
    for k, (ci, txt, x) in enumerate(STEPS):
        t0 = S.cue(ci) - 0.1
        if t < t0:
            continue
        sx, sy, rot, hop = dance_params(S, t, 0.3, k * 0.2)
        if k == 0:
            world.put(_douche(int(t * 8) % 4), x, 640, 0.75, alpha=1 - shift)
            pop(world, petille(blinking(t, 1), "open" if int(t * 3) % 2 else "smile"), x, 870 - hop, t, t0, 0.3, anchor="b")
        elif k == 1:
            pop(world, paillettes(int(t * 6) % 3 + 1), x, 820, t, t0, 0.8, rot=math.sin(t * 20) * 3)
        elif k == 2:
            pop(world, paillettes(7), x, 820 - hop * 0.3, t, t0, 0.9)
        else:
            pop(world, _granules(), x, 820 - hop * 0.3, t, t0, 0.9)
        pop(world, label(txt, 42, ("#1c7ed6", "#e8590c", "#4dabf7", "#f03e3e")[k]), x, 925, t, t0 + 0.3)
        if k:
            pop(world, fleche(70), x - 150, 800, t, t0 - 0.2)


e_usine = topic2("À L'USINE DE RECYCLAGE", [
    "Bienvenue à l'usine de recyclage ! Ici, on transforme les vieilles bouteilles en matière toute neuve.",
    "D'abord, Pétille prend une grande douche : elle est bien lavée.",
    "Ensuite, une machine la broie en tout petits morceaux.",
    "Ces petits morceaux ressemblent à des paillettes, ou à des flocons de plastique.",
    "Puis on fait fondre les paillettes, et on fabrique une matière toute neuve, prête à être réutilisée.",
    "Avec cette matière, on peut fabriquer de nouvelles bouteilles… ou même des fils tout doux, pour faire des vêtements !",
], bg_usine, usine_actor, lab_bg="#e8590c", chips_x=1560, chips_y0=330,
    fact=(5, "Avec environ quinze bouteilles recyclées, on peut fabriquer un pull en polaire. Avec six, un ours en peluche !"),
    fact_cx=1150, mini_pos=(W - 160, 200))


# ---- 7. Pétille toute neuve
def neuve_fx(F, S, t):
    reset()
    ST["new"] = True
    if t > S.cue(2) - 0.2:
        pop(F, pull(), 1230, 640, t, S.cue(2) - 0.2, 0.75, rot=math.sin(t * 2) * 3)
    if t > S.cue(4) - 0.2:
        pop(F, label("15 bouteilles = 1 pull", 44, "#15aabf"), 1230, 860, t, S.cue(4) - 0.2)
        pop(F, ours(), 900, 1000, t, S.cue(4) - 0.2, 0.6, anchor="b")
    sparkle_burst(F, 560, 600, t, S.cue(0) - 0.2, 14, 300, seed=8)


d_neuve = talk2("PÉTILLE TOUTE NEUVE !", [
    ("petille", "Tadaaa ! Regardez-moi ! Je suis redevenue une bouteille, toute neuve et toute brillante !"),
    ("mini", "Bravo, Pétille ! Avec quatre bouteilles recyclées, on peut en fabriquer trois nouvelles !"),
    ("mini", "Et d'autres bouteilles sont devenues des fils, très doux. Avec ces fils, on a fabriqué… ce pull en polaire !"),
    ("petille", "Un pull ! Il est magnifique ! Il faut combien de bouteilles pour le fabriquer ?"),
    ("mini", "Environ quinze ! Et avec six bouteilles, on peut même remplir un ours en peluche."),
    ("petille", "Waouh ! Le recyclage, c'est comme de la magie… mais c'est de la science !"),
], bg_usine, {"petille": who("petille", fn=PETNEW, x=560, y=1000, sc=0.75, name="Pétille, toute neuve !")},
    extras=neuve_fx, lab_bg="#15aabf", chips_x=1500, chips_y0=300, mini_pos=(W - 160, 200),
    chip_items=[(1, "4 recyclées = 3 neuves", "#1c7ed6")])


# ---- 8. verre, métal, papier (Caramel)
def matieres_fx(F, S, t):
    parc_fx(F, S, t)
    items = [(1, bouteille_verre(), 900, 0.7), (2, canette("#4dabf7"), 1090, 0.8), (3, journal(), 1280, 0.6)]
    for ci, sp, x, sc in items:
        if t > S.cue(ci) - 0.2:
            sx, sy, rot, hop = dance_params(S, t, 0.3, x / 1000)
            pop(F, sp, x, 640 - hop * 0.5, t, S.cue(ci) - 0.2, sc, anchor="b")


d_papier = talk2("VERRE, MÉTAL ET PAPIER", [
    ("caramel", "Coucou, c'est encore moi, Caramel ! Le plastique n'est pas le seul à se recycler !"),
    ("mini", "C'est vrai ! Le verre, on peut le fondre et en refaire des bouteilles et des pots, encore et encore, presque à l'infini !"),
    ("caramel", "Et le métal des canettes et des boîtes de conserve aussi ! On le fond, et on fabrique de nouveaux objets."),
    ("caramel", "Et moi, j'adore le papier recyclé ! Parce que le papier est fabriqué avec le bois des arbres. Recycler le papier, c'est utiliser moins de bois neuf."),
    ("mini", "Et le papier peut être recyclé environ cinq à dix fois. Ensuite, ses fibres sont trop abîmées."),
    ("caramel", "Alors, triez bien vos papiers ! Les arbres de ma forêt vous disent merci !"),
], lambda: bg_parc(1), {"caramel": who("caramel", x=520, y=1010, sc=0.85)},
    extras=matieres_fx, lab_bg="#e8590c", chips_x=1600, chips_y0=330,
    chip_items=[(1, "Verre", "#2f9e44"), (2, "Métal", "#495057"), (3, "Papier", "#1c7ed6")])


# ---- 9. Coquillo le bernard-l'ermite
def plage_fx(F, S, t):
    reset()
    drift_clouds(F, t, 2, 120, seed=11, scale=0.6)
    if t > S.cue(3) - 0.2:
        pop(F, _shell_big(), 1250, 1000, t, S.cue(3) - 0.2, 1.0, anchor="b")
        pop(F, label("Plus grande !", 40, "#f08c00"), 1250, 760, t, S.cue(3) + 0.3)


@lru_cache(None)
def _shell_big():
    p = Pen(320, 260)
    p.poly(rot_ell(160, 150, 140, 105, -10), "#e5dbff", OL, 6)
    for r, col in ((100, "#d0bfff"), (65, "#e5dbff"), (32, "#b197fc")):
        p.ell(175 - (100 - r) * 0.25, 140, r, r * 0.8, col, OL, 4)
    return p.done()


d_coquillo = talk2("COQUILLO RÉUTILISE TOUT", [

    ("coquillo", "Salut, salut ! Je suis Coquillo, le bernard-l'ermite ! Et moi, je suis le champion pour réutiliser les choses !"),
    ("petille", "Réutiliser ? Comment ça ?"),
    ("coquillo", "L'arrière de mon corps est tout mou. Alors je le protège dans une coquille vide. Je ne fabrique pas ma maison : je réutilise celle d'un autre !"),
    ("coquillo", "Et quand je grandis, ma coquille devient trop petite. Alors je cherche une coquille vide plus grande, et je déménage !"),
    ("mini", "Bravo, Coquillo ! Réutiliser, c'est faire servir un objet une deuxième fois."),
], bg_plage, {
    "coquillo": who("coquillo", x=560, y=1010, sc=0.85),
    "petille": who("petille", x=900, y=1000, sc=0.45, flip=True),
}, extras=plage_fx, lab_bg="#f03e3e", chips_x=1560, chips_y0=330,
    chip_items=[(0, "Champion du réutiliser", "#f03e3e"), (3, "Il déménage !", "#1c7ed6")])


# ---- 10. Nacre la tortue de mer
def mer_fx(F, S, t):
    reset()
    bubbles(F, t)
    if t > S.cue(3) - 0.2:
        pop(F, meduse(), 1150, 470 + 20 * math.sin(t * 1.5), t, S.cue(3) - 0.2, 0.9)
        pop(F, sac_plastique(), 1500, 470 + 20 * math.sin(t * 1.3 + 1), t, S.cue(3) + 0.6, 0.8,
            rot=math.sin(t * 1.2) * 8)
        pop(F, label("Méduse… ou sac ?", 44, "#7048e8"), 1330, 680, t, S.cue(3) + 1.2)


d_nacre = talk2("NACRE ET LA MER PROPRE", [
    ("nacre", "Bonjour les enfants… C'est moi, Nacre… la tortue de mer."),
    ("mini", "Bonjour Nacre ! Pourquoi faut-il ne rien jeter dans la nature ?"),
    ("nacre", "Parce que les déchets jetés par terre peuvent être emportés par le vent et la pluie… jusqu'à la mer."),
    ("nacre", "Et dans l'eau, un sac en plastique qui flotte ressemble à une méduse… un de mes repas préférés ! Je pourrais me tromper."),
    ("petille", "Alors, une bouteille, ça va dans le bac de tri, jamais dans la nature !"),
    ("nacre", "Exactement, Pétille… Merci aux enfants qui trient !"),
], bg_mer, {
    "nacre": who("nacre", x=520, y=900, sc=0.8),
    "petille": who("petille", fn=PETNEW, x=880, y=980, sc=0.42, flip=True),
}, extras=mer_fx, lab_bg="#0b7285", chips_x=1460, chips_y0=330,
    chip_items=[(2, "Vers la mer…", "#1c7ed6")])


# ---- 11. les 3 R
RS = [(1, "RÉDUIRE", "#e8590c", 430), (2, "RÉUTILISER", "#1c7ed6", 960), (3, "RECYCLER", "#2f9e44", 1490)]


def r3_actor(world, S, t, shift):
    reset()
    for k, (ci, txt, col, x) in enumerate(RS):
        t0 = S.cue(ci) - 0.1
        if t < t0:
            continue
        sx, sy, rot, hop = dance_params(S, t, 0.25, k * 0.3)
        pop(world, label(txt, 60, col), x, 300, t, t0)
        if k == 0:
            pop(world, gourde(), x - 90, 760 - hop * 0.4, t, t0 + 0.4, 0.95)
            pop(world, sac_tissu(), x + 100, 770 - hop * 0.4, t, t0 + 0.7, 0.9)
        elif k == 1:
            pop(world, bocal(), x - 120, 760, t, t0 + 0.4, 1.0)
            pop(world, fleche(90), x, 760, t, t0 + 0.7)
            pop(world, pot_crayons(), x + 120, 760 - hop * 0.4, t, t0 + 1.0, 0.85)
        else:
            pop(world, boucle(260), x, 720, t, t0 + 0.4, 1.0, rot=(t * 30) % 360)


e_3r = topic2("LES TROIS R", [
    "Pour aider la planète, retiens trois mots magiques qui commencent tous par la lettre R !",
    "Un : réduire. Faire moins de déchets, avec une gourde qu'on remplit, et un sac en tissu pour les courses.",
    "Deux : réutiliser. Comme Coquillo ! Un pot de confiture vide peut devenir un pot à crayons. Et un jouet trop petit peut faire plaisir à un autre enfant.",
    "Trois : recycler. Trier ses déchets, pour qu'ils deviennent de nouveaux objets, comme Pétille.",
    "Réduire, réutiliser, recycler : les trois R !",
], bg_tableau, r3_actor, lab_bg="#2f9e44", chips_x=1560, chips_y0=330, mini_pos=(W - 140, H - 110))


# ---- 12. Gigi et le compost
def compost_fx(F, S, t):
    reset()
    drift_clouds(F, t, 2, 110, seed=8, scale=0.5)
    if t > S.cue(2) - 0.2:
        pop(F, epluchures(), 1440, 820, t, S.cue(2) - 0.2, 1.0)
    if t > S.cue(4) - 0.2:
        pop(F, label("Compost = terre riche", 44, "#8d5a32"), 1440, 330, t, S.cue(4) - 0.2)


d_gigi = talk2("GIGI ET LE COMPOST", [
    ("gigi", "Coucou ! C'est moi, Gigi, le ver de terre ! Mon travail préféré ? Le compost !"),
    ("mini", "Bonjour Gigi ! C'est quoi, le compost ?"),
    ("gigi", "Dans le composteur, on met les épluchures de fruits et de légumes."),
    ("gigi", "Avec mes amis, les petites bêtes du sol, on mange tout ça, petit à petit. Miam !"),
    ("gigi", "Après plusieurs mois, ça devient du compost : une terre très riche, qui aide les plantes à pousser !"),
    ("petille", "Et moi, je peux aller dans le compost ?"),
    ("gigi", "Ah non, Pétille ! Le plastique, ça ne se mange pas ! Toi, c'est le bac de tri."),
], bg_potager, {
    "gigi": who("gigi", x=560, y=1010, sc=0.8),
    "petille": who("petille", fn=PETNEW, x=880, y=1010, sc=0.42, flip=True),
}, extras=compost_fx, lab_bg="#8d5a32", chips_x=1440, chips_y0=330,
    chip_items=[(3, "Les petites bêtes mangent", "#2f9e44")])


# ---- 13. récap
d_recap = talk2("RÉCAPITULONS !", [
    ("mini", "Récapitulons notre grande aventure, avec tous nos amis !"),
    ("caramel", "Un déchet ne doit jamais rester dans la nature !"),
    ("petille", "On trie : les emballages dans le bac de tri, le verre dans le conteneur à verre !"),
    ("petille", "Et à l'usine, on lave, on broie, on fond… et on fabrique du neuf !"),
    ("coquillo", "Et avant de jeter, on peut réutiliser, comme moi avec mes coquilles !"),
    ("nacre", "Comme ça, la mer reste propre…"),
    ("gigi", "Et les épluchures deviennent du compost !"),
    ("mini", "Bravo à tous ! Et maintenant… place au quiz !"),
], lambda: bg_parc(0), {
    "caramel": who("caramel", x=230, y=1020, sc=0.5),
    "nacre": who("nacre", x=600, y=1020, sc=0.5),
    "petille": who("petille", fn=PETNEW, x=930, y=1020, sc=0.42),
    "coquillo": who("coquillo", x=1240, y=1020, sc=0.55, flip=True),
    "gigi": who("gigi", x=1560, y=1020, sc=0.5, flip=True),
}, extras=parc_fx, lab_bg="#e8590c", mini_pos=(W - 170, 230))


q1 = quiz2(1, "Où met-on la bouteille en plastique vide ?", ["Le compost", "Par terre", "Bac de tri"], 2, [
    "Question numéro un ! Où met-on une bouteille en plastique vide ? Dans le compost, par terre, ou dans le bac de tri des emballages ?",
    "Dans le bac de tri ! Comme Pétille.",
])
q2 = quiz2(2, "Au centre de tri, qu'est-ce qui attrape les boîtes de conserve ?", ["Un aimant géant", "Un filet", "Un aspirateur"], 0, [
    "Question numéro deux ! Au centre de tri, qu'est-ce qui attrape les boîtes de conserve en acier ? Un aimant géant, un filet, ou un aspirateur ?",
    "Un aimant géant ! L'acier est attiré par l'aimant.",
])
q3 = quiz2(3, "Combien de bouteilles pour un pull en polaire ?", ["2", "Environ 15", "1000"], 1, [
    "Dernière question ! Combien de bouteilles recyclées faut-il pour fabriquer un pull en polaire ? Deux, environ quinze, ou mille ?",
    "Environ quinze ! C'était la réponse à ma question du début.",
])


def out_fx(F, S, t):
    parc_fx(F, S, t)
    F.put(boucle(180), 250, 300, rot=(t * 25) % 360)
    F.put(boucle(180), 1670, 300, rot=-(t * 25) % 360)


s_out = outro2([
    "Bravo ! Tu as suivi tout le grand voyage de Pétille, du parc jusqu'à sa nouvelle vie !",
    "Maintenant, c'est toi le champion du tri. Avec ta famille, regarde les poubelles de ta maison : où va chaque déchet ?",
    "Pétille, Caramel, Coquillo, Nacre et Gigi te disent : à très vite sur MiniWonder !",
], lambda: bg_parc(0), parade=[(lambda b: ecureuil(b), 0.45), (lambda b: coquillo(b), 0.5),
                               (lambda b: petille(b, "smile", 0.0, True), 0.38), (lambda b: tortue(b), 0.45),
                               (lambda b: ver(b), 0.45)], extras=out_fx)

SCENES = [s_intro, d_petille, e_poubelles, e_camion, e_tri, d_balle, e_usine, d_neuve, d_papier, d_coquillo, d_nacre,
          e_3r, d_gigi, d_recap, q1, q2, q3, s_out]

STYLE = 2  # len(published.videos) % 4 = 26 % 4
NAME = "MiniWonder_27_Le_recyclage"
OUT = "/home/claude/mw/out/recyclage"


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
