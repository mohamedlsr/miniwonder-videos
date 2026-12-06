"""Épisode 16 (exploration) : Le monde des insectes.
Mini rétrécit à la taille d'un insecte et rencontre Coxi la coccinelle, Mirette la fourmi, Gourmandine la chenille,
Azur le papillon, Lumi la luciole, Grillou le grillon, Bouboule le bousier et Zézette l'abeille, qui parlent tous."""
import math, random, os, sys
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep10_squelette import coccinelle
from ep05_cinq_sens import papillon
from ep09_plante import abeille

OL = "#3a2e2a"
FONT = "Fredoka-Bold.ttf"


# ================================================================ décors
def _blade(p, x, y0, h, lean, col, w=34):
    p.poly([(x - w / 2, y0), (x + w / 2, y0), (x + lean, y0 - h)], col, OL, 3)
    p.line([(x, y0 - 6), (x + lean * 0.8, y0 - h * 0.85)], (255, 255, 255, 60), 3)


@lru_cache(None)
def bg_herbes(v=0):
    """La prairie vue à hauteur d'insecte : brins d'herbe géants. v=0 matin, v=1 après-midi doré, v=2 fleurs."""
    top, bot = (("#a5e3ff", "#e9fbff"), ("#ffd8a8", "#fff4e6"), ("#c5f6fa", "#f3fff0"))[v]
    img = to_img(vgrad(top, bot))
    p = Pen(W, H, 2)
    rnd = random.Random(10 + v)
    # herbes lointaines (pâles)
    far = ("#8ce99a", "#e3c97a", "#8ce9c4")[v]
    for i in range(34):
        x = i * 60 + rnd.uniform(-20, 20)
        _blade(p, x, 980, rnd.uniform(260, 520), rnd.uniform(-50, 50), far, 64)
    hills(p, 900, 40, ("#8ce99a", "#d8c27a", "#96f2d7")[v], 3 + v, 1.0)
    p.rect(0, 930, W, H, 0, ("#5c940d", "#a67c2e", "#37b24d")[v])
    hills(p, 935, 18, ("#74b816", "#c49a45", "#51cf66")[v], 9, 2.0)
    for _ in range(50):
        p.circ(rnd.uniform(0, W), rnd.uniform(960, H), rnd.uniform(3, 8), ("#4c7a0a", "#8a6420", "#2b8a3e")[v])
    # grands brins au premier plan (sur les bords pour laisser la place au centre)
    near = ("#40c057", "#c9a227", "#2f9e44")[v]
    for x, h, lean in ((30, 900, 80), (120, 760, -60), (210, 640, 120), (1730, 720, -100), (1820, 880, 60),
                       (1900, 640, -40)):
        _blade(p, x, H + 10, h, lean, near, 56)
    # un caillou et une feuille morte
    p.ell(1040, 1020, 110, 50, "#adb5bd", OL, 4)
    p.ell(1010, 1000, 50, 16, "#ced4da")
    if v == 2:
        for x, y, col in ((380, 520, "#ff6fa5"), (1530, 470, "#ffd43b"), (870, 380, "#b197fc")):
            p.line([(x, y), (x + 20, 940)], "#2f9e44", 10)
            for k in range(6):
                a = k * math.pi / 3
                p.circ(x + 46 * math.cos(a), y + 46 * math.sin(a), 34, col, OL, 3)
            p.circ(x, y, 30, "#ffe066", OL, 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_fourmiliere():
    """Coupe de la fourmilière : un peu de prairie en haut, galeries et chambres sous la terre."""
    img = to_img(vgrad("#c9874a", "#7a4a26"))
    p = Pen(W, H, 2)
    p.rect(0, 0, W, 170, 0, "#a5e3ff")
    for i in range(48):
        x = i * 42
        _blade(p, x, 175, 60 + (i * 37) % 70, ((i * 13) % 40) - 20, "#51cf66", 20)
    p.rect(0, 165, W, 190, 0, "#5c940d")
    rnd = random.Random(4)
    for _ in range(120):
        p.circ(rnd.uniform(0, W), rnd.uniform(200, H), rnd.uniform(3, 9), (90, 50, 20, 90))
    tun = "#5a3418"
    # galeries
    for pts in (((960, 180), (900, 330), (700, 420), (420, 470)), ((900, 330), (1150, 450), (1500, 480)),
                ((700, 420), (620, 640), (330, 780)), ((1150, 450), (1250, 700), (1600, 820)),
                ((620, 640), (900, 900), (1250, 700))):
        p.stroke(list(bezier(*pts)) if len(pts) == 4 else list(pts), tun, 58, 58)
    # chambres
    for x, y, rx, ry in ((330, 470, 150, 75), (1560, 480, 160, 72), (300, 800, 160, 80), (1640, 830, 170, 80),
                         (900, 910, 150, 70)):
        p.ell(x, y, rx, ry, tun)
        p.ell(x, y + ry * 0.55, rx * 0.85, ry * 0.3, "#6b3f1d")
    # œufs blancs, graines et provisions dans les chambres
    for x, y in ((250, 495), (290, 505), (330, 500), (370, 508)):
        p.ell(x, y, 16, 22, "#fff9db", OL, 2)
    for x, y in ((1500, 505), (1560, 510), (1620, 502)):
        p.ell(x, y, 22, 14, "#f2c94c", OL, 2)
    for x, y in ((1590, 855), (1650, 860), (1700, 850)):
        p.ell(x, y, 26, 12, "#82c91e", OL, 2)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_nuit(v=0):
    """La prairie la nuit. v=0 : lune et étoiles ; v=1 : grande Voie lactée (scène du bousier)."""
    img = to_img(vgrad(("#141a46", "#0b1033")[v], ("#3b4b8f", "#2a2f6b")[v]))
    p = Pen(W, H, 2)
    rnd = random.Random(30 + v)
    if v == 1:   # bande de la Voie lactée
        for _ in range(900):
            u = rnd.uniform(0, 1)
            x = -100 + u * (W + 200)
            y = 620 - u * 520 + rnd.gauss(0, 55)
            p.circ(x, y, rnd.uniform(1, 3), (230, 225, 255, int(rnd.uniform(60, 200))))
        for _ in range(30):
            u = rnd.uniform(0, 1)
            p.circ(-100 + u * (W + 200), 620 - u * 520 + rnd.gauss(0, 40), rnd.uniform(30, 70), (200, 190, 255, 14))
    for _ in range(140):
        p.circ(rnd.uniform(0, W), rnd.uniform(0, 760), rnd.uniform(1.5, 3.5), (255, 255, 230, int(rnd.uniform(110, 255))))
    if v == 0:
        p.circ(1580, 170, 90, (255, 243, 191, 60))
        p.circ(1580, 170, 70, "#fff3bf")
        p.circ(1555, 150, 14, "#ffe8a3")
        p.circ(1600, 195, 10, "#ffe8a3")
    hills(p, 860, 50, ("#1f3b2f", "#3a2a1a")[v], 5 + v, 0.8)
    p.rect(0, 900, W, H, 0, ("#173024", "#4a3520")[v])
    if v == 0:
        for i in range(44):
            x = i * 46 + rnd.uniform(-10, 10)
            _blade(p, x, H + 10, rnd.uniform(90, 200), rnd.uniform(-40, 40), "#1e4d34", 34)
    else:
        for _ in range(60):
            p.circ(rnd.uniform(0, W), rnd.uniform(920, H), rnd.uniform(3, 8), "#5c4428")
        for x, r in ((90, 120), (240, 80), (1700, 90), (1860, 130)):
            p.ell(x, 930, r, r * 0.7, "#2d2a1a")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_loupe():
    """Fond « carnet d'explorateur » pour les schémas (papier quadrillé vert clair)."""
    img = to_img(vgrad("#f4fce3", "#d8f5a2"))
    p = Pen(W, H, 2)
    for x in range(0, W, 60):
        p.line([(x, 0), (x, H)], (120, 170, 60, 50), 2)
    for y in range(0, H, 60):
        p.line([(0, y), (W, y)], (120, 170, 60, 50), 2)
    for x, h, lean in ((40, 420, 40), (110, 320, -30), (1840, 380, -40), (1900, 300, 30)):
        _blade(p, x, H + 10, h, lean, "#69db7c", 40)
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ personnages
def _legs(p, pts_list, col=OL, w=7):
    for pts in pts_list:
        p.stroke(pts, col, w)


@lru_cache(None)
def fourmi(blink=False, mouth_state="smile", carry=False):
    """Mirette la fourmi (de profil, tournée vers la droite) ; carry=True : elle porte une grosse feuille."""
    p = Pen(560, 520)
    body, light = "#c2410c", "#f08c4a"
    # pattes (3 paires, attachées au thorax)
    for k, (x0, x1) in enumerate(((250, 180), (275, 280), (300, 380))):
        _legs(p, [[(x0, 360), ((x0 + x1) / 2, 420 - k * 6), (x1, 478)]], OL, 9)
        p.ell(x1 + 6, 480, 14, 7, OL)
    # abdomen
    p.ell(140, 330, 112, 92, body, OL, 6)
    p.ell(105, 295, 36, 18, (255, 255, 255, 90))
    for a in (0, 1):
        p.arc(140 - a * 40, 330, 60 - a * 10, 86, 60, 120, "#9a3412", 4)
    # taille fine + thorax
    p.ell(240, 345, 24, 20, body, OL, 5)
    p.ell(290, 330, 50, 38, body, OL, 6)
    # tête
    p.circ(400, 245, 92, body, OL, 6)
    p.ell(370, 195, 30, 16, (255, 255, 255, 90))
    # antennes coudées
    for dx in (0, 34):
        p.stroke([(420 + dx * 0.3, 165), (440 + dx, 95), (500 + dx * 0.6, 70)], OL, 8)
        p.circ(502 + dx * 0.6, 70, 11, light, OL, 3)
    # mandibules (petites, arrondies)
    p.ell(488, 300, 20, 11, "#9a3412", OL, 3)
    eye(p, 420, 230, 24, look=(3, 0), closed=blink)
    eye(p, 370, 232, 22, look=(3, 0), closed=blink)
    cheek(p, 460, 270, 13)
    art.mouth(p, 445, 292, 16, mouth_state)
    if carry:   # feuille tenue dans les mandibules, au-dessus de la tête
        p.line([(500, 296), (505, 120)], "#5c940d", 8)
        p.poly(rot_ell(420, 70, 150, 52, -8), "#82c91e", OL, 5)
        p.line([(280, 90), (560, 50)], "#5c940d", 5)
    return p.done()


@lru_cache(None)
def chenille(blink=False, mouth_state="smile"):
    """Gourmandine la chenille : segments verts ondulés, tête à droite."""
    p = Pen(760, 400)
    segs = [(90, 300, 52), (175, 270, 58), (265, 250, 62), (360, 265, 64), (455, 290, 64), (548, 270, 62)]
    for x, y, r in segs:   # pattes
        for dx in (-18, 18):
            p.ell(x + dx, y + r - 2, 13, 18, "#2b8a3e", OL, 3)
    for i, (x, y, r) in enumerate(segs):
        col = "#8ce99a" if i % 2 else "#69db7c"
        p.circ(x, y, r, col, OL, 5)
        p.circ(x, y - r * 0.35, r * 0.28, "#ffe066" if i % 2 == 0 else "#ffffff")
    # tête
    p.circ(640, 210, 92, "#51cf66", OL, 6)
    p.ell(610, 160, 30, 16, (255, 255, 255, 100))
    for dx in (-30, 30):
        p.stroke([(640 + dx, 130), (640 + dx * 1.6, 70), (640 + dx * 1.4, 40)], OL, 7)
        p.circ(640 + dx * 1.4, 38, 12, "#ff922b", OL, 3)
    eye(p, 610, 200, 24, closed=blink)
    eye(p, 674, 200, 24, closed=blink)
    cheek(p, 580, 240, 14)
    cheek(p, 704, 240, 14)
    art.mouth(p, 642, 250, 20, mouth_state)
    return p.done()


@lru_cache(None)
def chrysalide(size=300):
    p = Pen(200, 340)
    p.line([(100, 0), (100, 40)], "#8a6420", 6)
    p.ell(100, 190, 66, 145, "#a9e34b", OL, 5)
    for y in (120, 170, 220, 270):
        p.arc(100, y, 52, 16, 20, 160, "#74b816", 4)
    p.ell(78, 130, 14, 40, (255, 255, 255, 110))
    img = p.done()
    return img.resize((int(size * 200 / 340), size), Image.LANCZOS)


@lru_cache(None)
def luciole(blink=False, mouth_state="smile", glow=1.0):
    """Lumi la luciole (vue de face) : corps brun, bouclier orange sur la tête, bout du ventre lumineux."""
    p = Pen(540, 600)
    g = int(255 * glow)
    if glow > 0:
        for r, a in ((200, 30), (150, 50), (110, 80)):
            p.circ(270, 455, r, (255, 245, 120, int(a * glow)))
    # ailes translucides
    for sx in (-1, 1):
        p.poly(rot_ell(270 + sx * 150, 250, 140, 62, sx * 28), (220, 240, 255, 140), (130, 170, 210, 255), 3)
    # élytres bruns + abdomen
    p.ell(270, 330, 120, 150, "#5c3d2e", OL, 6)
    p.line([(270, 210), (270, 420)], OL, 4)
    p.ell(270, 455, 92, 72, (255, 236, 100, 255) if glow > 0.05 else "#d8c27a", OL, 5)
    p.ell(270, 455, 60, 42, (255, 255, 220, g))
    for sx in (-1, 1):   # pattes
        for k in range(3):
            y = 280 + k * 55
            p.stroke([(270 + sx * 110, y), (270 + sx * 160, y + 25), (270 + sx * 175, y + 70)], OL, 7)
    # bouclier (pronotum) orange avec tache rose
    p.ell(270, 180, 104, 72, "#ff922b", OL, 6)
    p.ell(270, 168, 38, 26, "#ff8fa3")
    # tête
    p.circ(270, 135, 70, "#3d2a20", OL, 5)
    for sx in (-1, 1):
        p.stroke(bezier((270 + sx * 22, 75), (270 + sx * 30, 35), (270 + sx * 70, 20)), OL, 6)
        p.circ(270 + sx * 72, 18, 11, "#ffe066", OL, 3)
    eye(p, 244, 128, 19, closed=blink)
    eye(p, 296, 128, 19, closed=blink)
    cheek(p, 222, 160, 11)
    cheek(p, 318, 160, 11)
    art.mouth(p, 270, 165, 14, mouth_state, "#ffffff" if mouth_state != "open" else OL)
    return p.done()


@lru_cache(None)
def grillon(blink=False, mouth_state="smile", wing=0):
    """Grillou le grillon (de profil, tourné vers la droite). wing=1 : ailes relevées pour chanter."""
    p = Pen(700, 520)
    body, dark = "#6b4226", "#4a2c17"
    # grande patte arrière (sauteuse)
    p.stroke([(250, 340), (150, 200), (90, 440)], "#7b4b2a", 34, 14, OL, 5)
    p.ell(84, 450, 24, 9, OL)
    # longues antennes
    for dy in (0, 26):
        p.stroke(bezier((560, 220 + dy), (620, 120 + dy), (650, 40 + dy), (520, 10 + dy)), OL, 5)
    # cerques (petites queues)
    p.stroke([(140, 330), (60, 300)], OL, 6)
    p.stroke([(140, 345), (60, 360)], OL, 6)
    # corps
    p.ell(310, 335, 190, 80, body, OL, 6)
    # ailes repliées sur le dos (se relèvent pour chanter)
    ang = -14 * wing
    p.poly(rot_ell(300, 290 - 18 * wing, 175, 52, ang), "#8d5a32", OL, 5)
    for k in range(4):
        p.arc(300, 290 - 18 * wing + k * 8 - 12, 150 - k * 22, 30, 200 + ang, 340 + ang, "#5e3a1f", 3)
    # pattes avant et milieu (avec les « oreilles »)
    p.stroke([(430, 380), (455, 430), (440, 480)], OL, 9)
    p.ell(452, 432, 9, 13, "#ffd43b", OL, 2)   # tympan sur la patte avant
    p.stroke([(360, 395), (360, 440), (330, 480)], OL, 9)
    # tête
    p.circ(540, 280, 88, "#7b4b2a", OL, 6)
    p.ell(520, 225, 28, 14, (255, 255, 255, 80))
    eye(p, 565, 262, 25, look=(3, 0), closed=blink)
    cheek(p, 590, 305, 14)
    art.mouth(p, 600, 322, 17, mouth_state, "#ffffff" if mouth_state != "open" else OL)
    return p.done()


@lru_cache(None)
def bousier(blink=False, mouth_state="smile"):
    """Bouboule le bousier (vu de face) : scarabée bleu-noir brillant, bouclier dentelé."""
    p = Pen(520, 460)
    shell, hi = "#2b3a67", "#5c7cfa"
    for sx in (-1, 1):   # pattes (les avant sont larges et dentelées : des pelles !)
        for k, y in enumerate((230, 300, 370)):
            p.stroke([(260 + sx * 140, y), (260 + sx * 205, y + 15), (260 + sx * 230, y + 70)], OL, 12 if k else 16)
    p.ell(260, 300, 160, 140, shell, OL, 6)
    p.line([(260, 200), (260, 438)], "#1b2545", 5)
    p.ell(195, 260, 50, 22, (120, 150, 255, 110))
    p.ell(325, 260, 50, 22, (120, 150, 255, 110))
    # bouclier de tête dentelé
    pts = []
    for k in range(9):
        a = math.pi + k * math.pi / 8
        r = 120 if k % 2 == 0 else 106
        pts.append((260 + r * math.cos(a), 170 + r * 0.75 * math.sin(a)))
    p.poly(pts + [(380, 200), (140, 200)], "#364fc7", OL, 6)
    p.ell(260, 165, 95, 62, "#3b5bdb")
    eye(p, 228, 160, 21, closed=blink)
    eye(p, 292, 160, 21, closed=blink)
    cheek(p, 200, 192, 12)
    cheek(p, 320, 192, 12)
    art.mouth(p, 260, 196, 16, mouth_state, "#ffffff" if mouth_state != "open" else OL)
    for sx in (-1, 1):
        p.stroke([(260 + sx * 40, 110), (260 + sx * 70, 60)], OL, 6)
        p.ell(260 + sx * 74, 52, 13, 9, "#ffa94d", OL, 3)
    return p.done()


@lru_cache(None)
def boule(size=260, rot=0):
    """La boule de bouse : une boule brune avec des brindilles (vue de loin, rien de dégoûtant)."""
    p = Pen(300, 300)
    p.circ(150, 150, 140, "#8b5e34", OL, 6)
    rnd = random.Random(rot)
    for _ in range(14):
        a = rnd.uniform(0, 6.28)
        r = rnd.uniform(20, 110)
        x, y = 150 + r * math.cos(a), 150 + r * math.sin(a)
        p.line([(x - 12, y - 4), (x + 12, y + 4)], "#c49a6c", 4)
    p.ell(110, 100, 34, 18, (255, 255, 255, 60))
    return p.done().resize((size, size), Image.LANCZOS)


@lru_cache(None)
def araignee(size=420):
    """Petite araignée de schéma (amicale) : 2 parties, 8 pattes."""
    p = Pen(520, 420)
    for sx in (-1, 1):
        for k in range(4):
            y = 170 + k * 34
            p.stroke([(260 + sx * 50, y), (260 + sx * (150 + k * 10), y - 70 + k * 30),
                      (260 + sx * (230 - k * 10), y + 60 + k * 20)], OL, 9)
    p.ell(260, 280, 95, 90, "#9775fa", OL, 6)
    p.circ(260, 160, 70, "#b197fc", OL, 6)
    eye(p, 236, 150, 16)
    eye(p, 284, 150, 16)
    art.mouth(p, 260, 188, 13, "smile")
    return p.done().resize((size, int(size * 420 / 520)), Image.LANCZOS)


@lru_cache(None)
def insect_diagram():
    """Schéma : tête, thorax, abdomen, 6 pattes, 2 antennes (fourmi géante avec étiquettes)."""
    p = Pen(1000, 640)
    body = "#f08c4a"
    for k, (x0, x1) in enumerate(((440, 330), (480, 500), (520, 680))):
        for side in (0,):
            p.stroke([(x0, 400), ((x0 + x1) / 2, 470), (x1, 560)], OL, 12)
    p.ell(250, 360, 180, 120, body, OL, 7)
    p.ell(480, 370, 85, 62, body, OL, 7)
    p.circ(660, 320, 110, body, OL, 7)
    for dx in (0, 40):
        p.stroke([(680 + dx * 0.3, 215), (720 + dx, 130), (810 + dx * 0.6, 100)], OL, 9)
    eye(p, 690, 300, 26, look=(3, 0))
    art.mouth(p, 730, 360, 18, "smile")
    return p.done()


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


GLOW = {"v": 1.0}
CARRY = {"v": False}
WING = {"v": 0}
COXI, AZUR, ZEZETTE, CHENILLE, BOUBOULE = map(F_, (coccinelle, papillon, abeille, chenille, bousier))
MIRETTE = lambda b=False, m="smile": fourmi(b, m, CARRY["v"])
LUMI = lambda b=False, m="smile": luciole(b, m, GLOW["v"])
GRILLOU = lambda b=False, m="smile": grillon(b, m, WING["v"])

CAST = {
    "coxi": dict(fn=COXI, voice=(0.9, 1.42), name="Coxi la coccinelle", tag="#e03131"),
    "mirette": dict(fn=MIRETTE, voice=(0.95, 1.3), name="Mirette la fourmi", tag="#c2410c"),
    "gourmandine": dict(fn=CHENILLE, voice=(1.02, 1.16), name="Gourmandine la chenille", tag="#2b8a3e"),
    "azur": dict(fn=AZUR, voice="tres_aigu", name="Azur le papillon", tag="#1c7ed6"),
    "lumi": dict(fn=LUMI, voice=(0.97, 1.22), name="Lumi la luciole", tag="#f59f00"),
    "grillou": dict(fn=GRILLOU, voice=(1.0, 1.1), name="Grillou le grillon", tag="#7b4b2a"),
    "bouboule": dict(fn=BOUBOULE, voice=(1.08, 0.93), name="Bouboule le bousier", tag="#364fc7"),
    "zezette": dict(fn=ZEZETTE, voice="tres_aigu", name="Zézette l'abeille", tag="#f08c00"),
}


def who(key, **k):
    d = dict(CAST[key])
    d.update(k)
    return d


# ================================================================ petits objets et effets
@lru_cache(None)
def glow_dot(col="#fff176", r=12):
    p = Pen(5 * r, 5 * r, 2)
    cr, cg, cb = art.hexc(col)[:3]
    p.circ(2.5 * r, 2.5 * r, 2.4 * r, (cr, cg, cb, 45))
    p.circ(2.5 * r, 2.5 * r, 1.5 * r, (cr, cg, cb, 90))
    p.circ(2.5 * r, 2.5 * r, r, (255, 255, 230, 255))
    return p.done()


@lru_cache(None)
def egg_leaf(size=260):
    p = Pen(300, 220)
    p.poly(rot_ell(150, 90, 140, 60, -10), "#82c91e", OL, 5)
    p.line([(20, 110), (280, 70)], "#5c940d", 5)
    for k, x in enumerate((120, 150, 180)):
        p.ell(x, 150 + (k % 2) * 6, 14, 18, "#fff9db", OL, 3)
    return p.done().resize((size, int(size * 220 / 300)), Image.LANCZOS)


@lru_cache(None)
def arrow_r(size=120):
    p = Pen(140, 80, 2)
    p.poly([(5, 28), (85, 28), (85, 8), (135, 40), (85, 72), (85, 52), (5, 52)], "#ffd43b", OL, 4)
    return p.done().resize((size, int(size * 80 / 140)), Image.LANCZOS)


def pop(F, sp, x, y, t, t0, sc=1.0, rot=0.0, anchor="c", alpha=1.0):
    if t < t0:
        return False
    k = back_out(prog(t, t0, 0.5), 2.2)
    F.put(sp, x, y, sc=max(0.05, k * sc), rot=rot, anchor=anchor, alpha=alpha)
    return True


def reset_state():
    GLOW["v"], CARRY["v"], WING["v"] = 1.0, False, 0


def meadow_fx(F, S, t):
    reset_state()
    butterflies(F, t, [(500, 260), (1350, 200)], seed=S.idx)
    drift_clouds(F, t, 2, 110, seed=S.idx, scale=0.55)


def night_fx(F, S, t, n=22):
    reset_state()
    rnd = random.Random(12)
    for i in range(n):
        x0, y0 = rnd.uniform(80, W - 80), rnd.uniform(260, 860)
        ph = rnd.uniform(0, 3)
        on = ((t + ph) % 2.4) < 1.1
        if not on:
            continue
        a = math.sin(math.pi * ((t + ph) % 2.4) / 1.1)
        F.put(glow_dot("#fff176", 9), x0 + 30 * math.sin(t * 0.6 + i), y0 + 20 * math.sin(t * 0.8 + i * 2), alpha=a)


def intro_fx(F, S, t):
    meadow_fx(F, S, t)
    for i, (fn, x, sc) in enumerate(((COXI, 860, 0.4), (MIRETTE, 1110, 0.42), (CHENILLE, 1390, 0.36),
                                    (BOUBOULE, 1650, 0.4))):
        t0 = 1.4 + i * 0.4
        if t < t0:
            continue
        k = back_out(prog(t, t0, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, H - 25 - hop + (1 - k) * 320, sc, rot=rot, anchor="b", sx=sx, sy=sy)
    for i, (fn, x, y, sc) in enumerate(((AZUR, 1700, 330, 0.32), (ZEZETTE, 880, 330, 0.3))):
        t0 = 2.4 + i * 0.5
        if t > t0:
            k = back_out(prog(t, t0, 0.6), 2.0)
            F.put(fn(blinking(t, i + 5), "smile"), x + 40 * math.sin(t * 1.3 + i), y + 25 * math.sin(t * 2 + i),
                  sc * max(0.05, k))


# ================================================================ scènes
s_intro = intro2("Le monde des insectes", [
    "Sais-tu quel petit animal se guide avec les étoiles, la nuit ? C'est un insecte ! À la fin de la vidéo, tu sauras lequel.",
    "Coucou, c'est Mini ! Aujourd'hui, je deviens toute petite, petite comme une fourmi, pour explorer le monde des insectes !",
    "Huit amis à six pattes vont te parler eux-mêmes… et un quiz t'attend à la fin. Attention, on rétrécit !",
], lambda: bg_herbes(0), title_cue=1, extras=intro_fx, title_ol="#2b8a3e")


# ---- 1. c'est quoi un insecte
DIAG_LABELS = [(1, "Abdomen", 250, 520, "#e8590c"), (1, "Thorax", 480, 250, "#f08c00"), (1, "Tête", 660, 470, "#e64980"),
               (2, "6 pattes", 480, 640, "#1c7ed6"), (2, "2 antennes", 800, 80, "#7048e8")]


def diag_actor(world, S, t, shift):
    x = 640 - 230 * shift
    sc = 0.95 - 0.37 * shift
    sx, sy, rot, hop = dance_params(S, t, 0.15)
    world.put(insect_diagram(), x, 560 - hop * 0.3, sc=sc)
    for k, (ci, txt, lx, ly, col) in enumerate(DIAG_LABELS):
        t0 = S.cue(1) + 0.6 + k * 1.3 if k < 3 else S.cue(2) + 0.4 + (k - 3) * 1.6
        pop(world, label(txt, 46, col), x + (lx - 500) * sc, 560 + (ly - 320) * sc, t, t0, 1 - 0.3 * shift)


e_quoi = topic2("C'EST QUOI, UN INSECTE ?", [
    "Avant de rencontrer nos amis, regardons bien. Comment reconnaît-on un insecte ?",
    "Son corps est fait de trois parties : l'abdomen à l'arrière, le thorax au milieu, et la tête devant.",
    "Il a six pattes, toutes attachées au thorax. Et sur sa tête, deux antennes pour sentir et pour toucher !",
    "Beaucoup d'insectes ont aussi des ailes. Et leur squelette est à l'extérieur, comme une armure !",
    "Les insectes sont partout sur la Terre. On en connaît environ un million d'espèces différentes !",
], bg_loupe, diag_actor, lab_bg="#2b8a3e", chips_x=1530, chips_y0=330,
    chip_items=[(1, "3 parties", "#e8590c"), (2, "6 pattes", "#1c7ed6"), (3, "Squelette dehors", "#2b8a3e")],
    fact=(4, "On connaît environ un million d'espèces d'insectes : c'est plus que tous les autres animaux réunis !"),
    fact_cx=1330, extras=lambda F, S, t: reset_state())


# ---- 2. Coxi la coccinelle
d_coxi = talk2("COXI LA COCCINELLE", [
    ("mini", "Oh, une petite tache rouge, près de cette fleur… Bonjour, Coxi !"),
    ("coxi", "Coucou ! C'est moi, Coxi la coccinelle ! On s'est déjà vus, quand on parlait du squelette !"),
    ("mini", "Coxi, dis-nous : est-ce que tu sais voler ?"),
    ("coxi", "Bien sûr ! Ma carapace rouge, ce sont deux ailes dures. Elles s'ouvrent comme deux petites portes… et dessous, mes vraies ailes se déplient pour voler !"),
    ("coxi", "Et j'aide les jardiniers : je mange des pucerons, de tout petits insectes qui abîment les plantes."),
    ("mini", "Et tes jolies couleurs, elles servent à quoi ?"),
    ("coxi", "Elles disent aux oiseaux : attention, je n'ai pas bon goût ! Alors ils me laissent tranquille."),
], lambda: bg_herbes(2), {"coxi": who("coxi", x=620, y=1000, sc=1.1)}, extras=meadow_fx, lab_bg="#e03131",
    chips_x=1440, chips_y0=330,
    chip_items=[(3, "Des ailes cachées", "#e03131"), (4, "L'amie des jardiniers", "#2b8a3e"),
                (6, "Rouge = pas bon !", "#f08c00")])


# ---- 3. Mirette la fourmi
def ant_fx(F, S, t):
    reset_state()
    CARRY["v"] = t > S.cue(6) - 0.3
    # petites fourmis qui défilent dans les galeries du haut
    for i in range(5):
        u = ((t * 0.08 + i * 0.2) % 1.0)
        x = 960 - u * 520
        y = 330 + u * 120
        F.put(fourmi(False, "smile"), x, y, sc=0.09, flip=True)


d_mirette = talk2("MIRETTE LA FOURMI", [
    ("mirette", "Bonjour ! Je suis Mirette, la fourmi. Bienvenue chez moi, dans la fourmilière !"),
    ("mini", "Waouh, que de couloirs ! Vous êtes nombreuses, ici ?"),
    ("mirette", "Des milliers ! Et chacune a son travail : certaines cherchent la nourriture, d'autres creusent, d'autres s'occupent des bébés."),
    ("mirette", "Et la reine, elle, pond tous les œufs de la colonie !"),
    ("mini", "Et comment faites-vous pour vous parler ?"),
    ("mirette", "Avec des odeurs ! Je laisse une petite trace qui sent, et mes sœurs la suivent jusqu'à la nourriture. On se touche aussi avec nos antennes."),
    ("mirette", "Et regarde comme je suis forte : je peux porter une feuille bien plus lourde que moi ! Hop !"),
], bg_fourmiliere, {"mirette": who("mirette", x=440, y=1040, sc=0.95)}, extras=ant_fx, lab_bg="#c2410c",
    chips_x=1420, chips_y0=330,
    chip_items=[(2, "Chacune son travail", "#c2410c"), (3, "La reine pond", "#ae3ec9"),
                (5, "Des messages d'odeur", "#1c7ed6")],
    fact=(6, "Une fourmi peut porter des choses plusieurs fois plus lourdes qu'elle… parfois plus de dix fois son poids !"),
    fact_cx=1300)


# ---- 4. Gourmandine la chenille
def leaf_fx(F, S, t):
    meadow_fx(F, S, t)
    # la feuille que grignote Gourmandine
    bite = min(3, int(max(0, t - 0.8) / 1.5))
    p_leaf = _leaf(bite)
    F.put(p_leaf, 960, 860)


@lru_cache(None)
def _leaf(bite=0):
    p = Pen(380, 260)
    p.poly(rot_ell(190, 130, 170, 90, -12), "#94d82d", OL, 5)
    p.line([(30, 160), (350, 95)], "#5c940d", 6)
    img = p.done()
    if bite:
        from PIL import ImageDraw
        d = ImageDraw.Draw(img)
        for k in range(bite):
            cx, cy = 90 + k * 55, 60 - k * 6
            d.ellipse([cx - 36, cy - 36, cx + 36, cy + 36], fill=(0, 0, 0, 0))
    return img


d_gourm = talk2("GOURMANDINE LA CHENILLE", [
    ("gourmandine", "Miam, miam, miam ! Oh, bonjour ! Je suis Gourmandine, la chenille. Je mange des feuilles toute la journée !"),
    ("mini", "Tu as vraiment très faim, Gourmandine !"),
    ("gourmandine", "Oui ! Je grandis si vite que ma peau devient trop petite. Alors je change de peau, plusieurs fois, comme on change de pyjama !"),
    ("mini", "Et quand tu seras grande ?"),
    ("gourmandine", "Je vais me fabriquer une enveloppe bien solide : la chrysalide. Et dedans, mon corps va se transformer complètement !"),
    ("azur", "Comme moi ! Avant, j'étais une chenille, moi aussi. Aujourd'hui, je suis Azur, le papillon !"),
    ("gourmandine", "Waouh ! Un jour, j'aurai des ailes aussi belles que les tiennes ?"),
], lambda: bg_herbes(0), {
    "gourmandine": who("gourmandine", x=480, y=1000, sc=0.95),
    "azur": who("azur", x=1060, y=620, sc=0.55, enter=("c5", 2300, 1.6)),
}, extras=leaf_fx, lab_bg="#2b8a3e", chips_x=1530, chips_y0=330,
    chip_items=[(2, "Elle change de peau", "#2b8a3e"), (4, "La chrysalide", "#f08c00")])


# ---- 5. la métamorphose
STAGES = [(1, "1. Œuf", 290), (2, "2. Chenille", 700), (3, "3. Chrysalide", 1110), (4, "4. Papillon", 1520)]


def meta_actor(world, S, t, shift):
    for k, (ci, txt, x) in enumerate(STAGES):
        t0 = S.cue(ci) - 0.1
        if t < t0:
            continue
        sx, sy, rot, hop = dance_params(S, t, 0.3, k * 0.25)
        if k == 0:
            sp, sc, y = egg_leaf(260), 1.0, 520
        elif k == 1:
            sp, sc, y = chenille(blinking(t, 2), "smile"), 0.42, 520
        elif k == 2:
            sp, sc, y = chrysalide(300), 0.95, 500
        else:
            sp, sc, y = papillon(blinking(t, 4), "smile"), 0.55, 500
        pop(world, sp, x, y - hop * 0.4, t, t0, sc, rot=rot * 0.5)
        pop(world, label(txt, 46, ("#f08c00", "#2b8a3e", "#e8590c", "#1c7ed6")[k]), x, 760, t, t0 + 0.3)
        if k:
            pop(world, arrow_r(110), x - 205, 520, t, t0 - 0.2)
    pop(world, label("Trompe = une paille !", 44, "#e64980"), 1520, 290, t, S.cue(5) + 0.3)


e_meta = topic2("LA MÉTAMORPHOSE", [
    "Ce grand changement porte un nom : la métamorphose. Regarde bien les quatre étapes !",
    "D'abord, il y a un tout petit œuf, collé sous une feuille.",
    "De l'œuf sort une chenille, qui mange et qui grandit.",
    "Puis la chenille devient une chrysalide. Elle reste immobile… mais dedans, tout change !",
    "Et un jour, la chrysalide s'ouvre, et un papillon en sort ! Il fait sécher ses ailes, puis il s'envole.",
    "Pour boire le nectar des fleurs, le papillon a une longue trompe enroulée. Il la déroule, comme une paille !",
    "Et tout à l'heure, tu vas rencontrer un insecte qui brille dans la nuit… puis ce sera le grand quiz !",
], lambda: bg_herbes(2), meta_actor, lab_bg="#1c7ed6", extras=meadow_fx, mini_pos=(W - 150, H - 120))


# ---- 6. Lumi la luciole
def lumi_fx(F, S, t):
    night_fx(F, S, t)
    if t > S.cue(4):
        ph = (t - S.cue(4)) % 1.2
        GLOW["v"] = 1.0 if ph < 0.6 else 0.0
    else:
        GLOW["v"] = 1.0 if ((t % 3.0) < 2.5) else 0.0


d_lumi = talk2("LUMI LA LUCIOLE", [
    ("mini", "Chut… il fait nuit dans la prairie. Oh ! Une petite lumière qui clignote !"),
    ("lumi", "Bonsoir ! Je suis Lumi, la luciole. Ma lumière, je la fabrique moi-même, au bout de mon ventre !"),
    ("mini", "Elle ne te brûle pas ?"),
    ("lumi", "Non ! C'est une lumière froide : elle ne chauffe presque pas."),
    ("lumi", "Je clignote pour parler avec les autres lucioles. Chaque sorte de luciole a son propre rythme, comme un code secret !"),
    ("lumi", "Certains m'appellent ver luisant… mais je ne suis pas un ver ! Je suis un coléoptère, de la même grande famille que Coxi la coccinelle !"),
], lambda: bg_nuit(0), {"lumi": who("lumi", x=580, y=960, sc=1.0)}, extras=lumi_fx, lab_bg="#f59f00",
    chips_x=1440, chips_y0=330,
    chip_items=[(3, "Une lumière froide", "#f59f00"), (4, "Un code lumineux", "#1c7ed6"),
                (5, "Un coléoptère", "#2b8a3e")])


# ---- 7. Grillou le grillon
def grillou_fx(F, S, t):
    night_fx(F, S, t, 12)
    singing = (S.cue(0) <= t <= S.cue(0) + 1.6) or (S.cue(2) + 3.2 <= t <= S.cue(3) - 0.3)
    WING["v"] = 1 if singing and int(t * 10) % 2 else 0
    # petites notes de musique quand il chante
    if singing:
        for i in range(3):
            u = ((t * 0.7 + i / 3) % 1.0)
            F.put(note_sp(), 520 + 60 * i + 40 * math.sin(u * 6), 620 - u * 260, sc=0.8, alpha=1 - u)
    if t > S.cue(6) + 1.0:
        GLOW["v"] = 1.0


@lru_cache(None)
def note_sp():
    p = Pen(70, 90, 2)
    p.ell(24, 70, 18, 13, "#ffd43b", OL, 3)
    p.line([(40, 68), (40, 12)], OL, 5)
    p.poly([(40, 10), (64, 22), (64, 36), (40, 26)], "#ffd43b", OL, 3)
    return p.done()


d_grillou = talk2("GRILLOU LE GRILLON", [
    ("grillou", "Cri-cri, cri-cri ! Bonsoir ! Je suis Grillou, le grillon. C'est moi qui chante dans l'herbe, les soirs d'été !"),
    ("mini", "Mais… tu chantes avec ta bouche ?"),
    ("grillou", "Pas du tout ! Je frotte mes ailes l'une contre l'autre. Une aile a comme un petit peigne, l'autre un grattoir… et ça fait cri-cri !"),
    ("mini", "Et toi, comment tu entends ?"),
    ("grillou", "Mes oreilles sont sur mes pattes de devant ! Regarde les petites taches jaunes, juste là."),
    ("lumi", "Et ce sont les grillons mâles qui chantent, pour se faire remarquer !"),
    ("grillou", "Exact, Lumi ! Et avec mes grandes pattes arrière, je saute très loin. Hop !"),
], lambda: bg_nuit(0), {
    "grillou": who("grillou", x=560, y=1010, sc=0.9),
    "lumi": who("lumi", x=1060, y=640, sc=0.42, enter=("c5", 2300, 1.4)),
}, extras=grillou_fx, lab_bg="#7b4b2a", chips_x=1500, chips_y0=330,
    chip_items=[(2, "Il chante avec ses ailes", "#7b4b2a"), (4, "Oreilles sur les pattes", "#f59f00")])


# ---- 8. Bouboule le bousier
def bouboule_fx(F, S, t):
    reset_state()
    rnd = random.Random(3)
    for i in range(16):   # étoiles qui scintillent
        x, y = rnd.uniform(0, W), rnd.uniform(40, 700)
        a = 0.5 + 0.5 * math.sin(t * 3 + i)
        F.put(art.mini_star(24, "#fff3bf"), x, y, alpha=a)
    F.put(boule(250, 0), 210, 1010, rot=(t * 35) % 360, anchor="b")


d_bouboule = talk2("BOUBOULE LE BOUSIER", [
    ("mini", "Regarde ce ciel plein d'étoiles ! Mais… qui pousse cette grosse boule, là-bas ?"),
    ("bouboule", "Ouf ! Bonsoir ! Je suis Bouboule, le bousier. Cette boule, c'est de la bouse : le caca des grands animaux !"),
    ("mini", "Du caca ? Mais pourquoi tu le ramasses ?"),
    ("bouboule", "C'est ma nourriture, et celle de mes bébés ! Et en l'enterrant, je nettoie le sol et je le rends plus riche. Je suis un recycleur !"),
    ("bouboule", "Je roule ma boule à reculons, la tête en bas, en la poussant avec mes pattes arrière."),
    ("bouboule", "Et la nuit, pour rouler bien droit, je regarde la lumière de la Voie lactée, la grande bande d'étoiles dans le ciel !"),
    ("mini", "Un insecte qui se guide avec les étoiles ! Voilà la réponse à ma question du début !"),
], lambda: bg_nuit(1), {"bouboule": who("bouboule", x=560, y=1010, sc=0.95)}, extras=bouboule_fx, lab_bg="#364fc7",
    chips_x=1440, chips_y0=330,
    chip_items=[(3, "Un recycleur", "#2b8a3e"), (4, "Il roule à reculons", "#364fc7")],
    fact=(5, "Des scientifiques ont découvert que certains bousiers se guident avec la Voie lactée pour rouler tout droit !"),
    fact_cx=1320)


# ---- 9. insecte ou pas ?
def spider_actor(world, S, t, shift):
    reset_state()
    sx, sy, rot, hop = dance_params(S, t, 0.3)
    pop(world, fourmi(blinking(t, 1), "smile"), 520, 560 - hop * 0.3, t, 0.4, 0.9)
    pop(world, label("INSECTE : 6 pattes", 48, "#2b8a3e"), 520, 840, t, S.cue(1) - 0.5)
    pop(world, araignee(440), 1260, 520 - hop * 0.3, t, S.cue(0) + 1.2, 1.0, rot=rot)
    # compte des pattes : petits numéros
    if t > S.cue(1) + 1.2:
        for i in range(8):
            ti = S.cue(1) + 1.2 + i * 0.45
            sxn = -1 if i < 4 else 1
            k = i % 4
            pop(world, letter_sprite(str(i + 1), 44, "#7048e8"), 1260 + sxn * (215 - k * 6),
                520 - 120 + k * 62, t, ti, 0.8)
    pop(world, label("ARACHNIDE : 8 pattes", 48, "#7048e8"), 1260, 840, t, S.cue(3) + 0.3)


e_spider = topic2("INSECTE OU PAS ?", [
    "Petit jeu ! Voici une araignée. À ton avis, est-ce que l'araignée est un insecte ?",
    "Comptons ses pattes : un, deux, trois, quatre, cinq, six, sept, huit ! Huit pattes : c'est deux de trop !",
    "Et son corps n'a que deux parties. Et regarde bien : elle n'a pas d'antennes.",
    "Alors l'araignée n'est pas un insecte : c'est un arachnide ! Et elle fabrique de la soie, pour tisser sa toile.",
], bg_loupe, spider_actor, lab_bg="#7048e8", mini_pos=(W - 150, H - 120))


# ---- 10. les insectes, nos amis
d_amis = talk2("LES INSECTES, NOS AMIS", [
    ("zezette", "Bzzz ! Coucou, c'est Zézette, l'abeille ! Moi, je vais de fleur en fleur pour boire le nectar."),
    ("zezette", "Et en passant, je transporte du pollen d'une fleur à l'autre. Grâce à ça, les fleurs peuvent faire des fruits et des graines !"),
    ("mini", "Alors, sans les insectes, on aurait beaucoup moins de pommes, de fraises ou de cerises ?"),
    ("zezette", "Exactement ! Beaucoup de fruits et de légumes ont besoin de nous."),
    ("coxi", "Et moi, je protège les plantes des pucerons !"),
    ("bouboule", "Et moi, je nettoie le sol !"),
    ("mini", "Les insectes sont précieux. Quand tu en vois un, observe-le avec tes yeux… et laisse-le continuer sa route !"),
], lambda: bg_herbes(2), {
    "zezette": who("zezette", x=640, y=760, sc=0.75),
    "coxi": who("coxi", x=300, y=1010, sc=0.55, enter=("c4", -300, 1.3)),
    "bouboule": who("bouboule", x=860, y=1010, sc=0.5, enter=("c5", 2300, 1.3)),
}, extras=meadow_fx, lab_bg="#f08c00", chips_x=1460, chips_y0=330,
    chip_items=[(1, "Le pollen voyage", "#f08c00"), (3, "Des fruits grâce à eux", "#e64980")])


# ---- 11. récap
d_recap = talk2("RÉCAPITULONS !", [
    ("mini", "Récapitulons avec tous nos amis insectes !"),
    ("mirette", "Un insecte a six pattes, deux antennes, et un corps en trois parties !"),
    ("coxi", "La coccinelle cache ses ailes sous sa carapace !"),
    ("gourmandine", "La chenille devient un papillon : c'est la métamorphose !"),
    ("azur", "Et le papillon boit le nectar avec sa trompe !"),
    ("lumi", "La luciole fabrique sa propre lumière !"),
    ("grillou", "Le grillon chante avec ses ailes !"),
    ("bouboule", "Le bousier se guide avec les étoiles !"),
    ("zezette", "Et l'abeille aide les fleurs à faire des fruits !"),
    ("mini", "Bravo à tous ! Et maintenant… place au quiz !"),
], lambda: bg_herbes(1), {
    "mirette": who("mirette", x=180, y=1010, sc=0.42),
    "coxi": who("coxi", x=420, y=1010, sc=0.45),
    "gourmandine": who("gourmandine", x=700, y=1010, sc=0.4),
    "lumi": who("lumi", x=990, y=1010, sc=0.4),
    "grillou": who("grillou", x=1270, y=1010, sc=0.38),
    "bouboule": who("bouboule", x=1560, y=1010, sc=0.42),
    "azur": who("azur", x=560, y=560, sc=0.4),
    "zezette": who("zezette", x=1180, y=560, sc=0.38),
}, extras=meadow_fx, lab_bg="#e8590c", mini_pos=(W - 150, 190))


q1 = quiz2(1, "Combien de pattes a un insecte ?", ["4 pattes", "6 pattes", "8 pattes"], 1, [
    "Question numéro un ! Combien de pattes a un insecte ? Quatre, six, ou huit ?",
    "Six pattes ! Huit pattes, c'est l'araignée, et ce n'est pas un insecte.",
])
q2 = quiz2(2, "Entre la chenille et le papillon, il y a…", ["L'œuf", "Le têtard", "La chrysalide"], 2, [
    "Question numéro deux ! Entre la chenille et le papillon, il y a une étape. Laquelle ? L'œuf, le têtard, ou la chrysalide ?",
    "La chrysalide ! C'est dedans que la chenille se transforme.",
])
q3 = quiz2(3, "Où sont les oreilles du grillon ?", ["Sur ses pattes", "Sur sa tête", "Sur ses ailes"], 0, [
    "Dernière question ! Où sont les oreilles du grillon ? Sur ses pattes, sur sa tête, ou sur ses ailes ?",
    "Sur ses pattes de devant ! Grillou te l'a montré.",
])

s_out = outro2([
    "Bravo, petit explorateur ! Tu connais maintenant plein de secrets des insectes.",
    "La prochaine fois que tu vas dans un jardin, ouvre grand les yeux : Coxi, Mirette ou Zézette ne sont peut-être pas loin !",
    "Je reprends ma taille normale… et on se retrouve très vite sur MiniWonder !",
], lambda: bg_herbes(0), parade=[(lambda b: coccinelle(b), 0.5), (lambda b: fourmi(b), 0.45),
                                 (lambda b: chenille(b), 0.4), (lambda b: bousier(b), 0.45),
                                 (lambda b: luciole(b), 0.4)], extras=meadow_fx)

SCENES = [s_intro, e_quoi, d_coxi, d_mirette, d_gourm, e_meta, d_lumi, d_grillou, d_bouboule, e_spider, d_amis,
          d_recap, q1, q2, q3, s_out]

STYLE = 3  # len(published.videos) % 4 = 15 % 4
NAME = "MiniWonder_16_Le_monde_des_insectes"
OUT = "/home/claude/mw/out/insectes"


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
