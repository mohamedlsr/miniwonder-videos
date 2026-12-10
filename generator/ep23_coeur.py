"""Épisode 23 (pourquoi) : Le cœur et le sang.
Boumi le cœur (nouveau) répond aux grandes questions des enfants avec Rubis le globule rouge et Blanco le globule
blanc (nouveaux), Truffe le chien, Bleuette la baleine bleue, Zéphyr le colibri (nouveau), Zaza la girafe et
Octave le poulpe."""
import math, random, os, sys
import numpy as np
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep07_ocean import poulpe, baleine, bg_open, bg_reef
from ep05_cinq_sens import chien

OL = "#3a2e2a"

# Horloge partagée : les effets (extras) donnent le temps courant aux personnages animés (cœur qui bat, ailes).
CLOCK = {"t": 0.0, "rate": 1.2}


def tick(fx=None, rate=1.2):
    def f(F, S, t):
        CLOCK["t"], CLOCK["rate"] = t, rate
        if fx:
            fx(F, S, t)
    return f


def pulse_now():
    ph = (CLOCK["t"] * CLOCK["rate"]) % 1.0
    return 1 if ph < 0.14 or 0.26 < ph < 0.36 else 0


# ================================================================ personnages
def _heart_shape(p, cx, cy, s, fill, ol=OL, olw=6):
    """Cœur dessiné (forme de carte à jouer) centré en cx, cy ; s = échelle (1 = 380 px de large)."""
    r = 95 * s
    lx, rx, ty = cx - 88 * s, cx + 88 * s, cy - 60 * s
    tip = (cx, cy + 215 * s)
    for pass_ in (0, 1):
        o = ol if pass_ == 0 else None
        w = olw if pass_ == 0 else 0
        d = 0 if pass_ == 0 else olw * 0.35
        p.circ(lx, ty, r - d, fill, o, w)
        p.circ(rx, ty, r - d, fill, o, w)
        p.poly([(lx - r * 0.97 + d, ty + r * 0.25), (tip[0], tip[1] - d * 1.5), (rx + r * 0.97 - d, ty + r * 0.25),
                (cx, ty)], fill, o, w)
        if pass_ == 1:
            p.rect(lx - r * 0.6, ty - r * 0.2, rx + r * 0.6, ty + r * 0.6, 10, fill)


@lru_cache(None)
def boumi(blink=False, mouth_state="smile", pulse=0):
    """Boumi le cœur : cœur rouge framboise, bras fins, baskets blanches et bandeau de sport jaune."""
    p = Pen(520, 560)
    s = 1.06 if pulse else 1.0
    # bras
    for sgn in (-1, 1):
        x0 = 260 + sgn * 160 * s
        p.stroke([(x0, 250), (x0 + sgn * 50, 300), (x0 + sgn * 70, 360)], "#c2255c", 14, 12)
        p.circ(x0 + sgn * 72, 366, 20, "#ffffff", OL, 4)
    # jambes + baskets
    for sgn in (-1, 1):
        p.line([(260 + sgn * 30, 430), (260 + sgn * 45, 505)], "#c2255c", 13)
        p.ell(260 + sgn * 62, 515, 46, 22, "#ffffff", OL, 4)
        p.rect(260 + sgn * 62 - 40, 518, 260 + sgn * 62 + 40, 530, 5, "#4dabf7")
    _heart_shape(p, 260, 210, s, "#f03e5e")
    p.ell(170, 150, 26, 44, (255, 255, 255, 120))
    p.circ(190, 112, 10, (255, 255, 255, 160))
    # bandeau jaune
    p.stroke(bezier((150, 125), (210, 100), (310, 100), (370, 125), 20), "#ffd43b", 22, 22, OL, 3)
    eye(p, 215, 215, 27, closed=blink)
    eye(p, 305, 215, 27, closed=blink)
    cheek(p, 180, 270, 22)
    cheek(p, 340, 270, 22)
    art.mouth(p, 260, 280, 30, mouth_state)
    return p.done()


@lru_cache(None)
def rubis(blink=False, mouth_state="smile", bubble=True):
    """Rubis le globule rouge : disque rouge creusé au milieu, porte une bulle d'oxygène bleue."""
    p = Pen(420, 330)
    for sgn in (-1, 1):
        p.line([(210 + sgn * 120, 230), (210 + sgn * 150, 300)], "#a61e4d", 11)
        p.ell(210 + sgn * 162, 306, 30, 14, "#ffffff", OL, 3)
    p.ell(210, 170, 165, 120, "#e03131", OL, 6)
    p.ell(210, 175, 100, 66, "#c92a2a")
    p.ell(140, 110, 40, 16, (255, 255, 255, 110))
    eye(p, 170, 165, 22, closed=blink)
    eye(p, 250, 165, 22, closed=blink)
    cheek(p, 130, 205, 16)
    cheek(p, 290, 205, 16)
    art.mouth(p, 210, 205, 22, mouth_state)
    if bubble:
        p.circ(370, 70, 46, "#a5d8ff", OL, 4)
        p.circ(356, 56, 10, (255, 255, 255, 220))
        p.text((372, 76), "O2", "Fredoka-Bold.ttf", 38, "#1864ab")
    return p.done()


@lru_cache(None)
def blanco(blink=False, mouth_state="smile"):
    """Blanco le globule blanc : boule toute douce faite de bosses, couleur lilas très pâle, petit badge bouclier."""
    p = Pen(420, 400)
    for sgn in (-1, 1):
        p.line([(210 + sgn * 80, 320), (210 + sgn * 100, 375)], "#9775fa", 12)
        p.ell(210 + sgn * 112, 380, 32, 15, "#ffffff", OL, 3)
    for a in range(0, 360, 36):
        r = math.radians(a)
        p.circ(210 + 128 * math.cos(r), 190 + 118 * math.sin(r), 52, "#f3f0ff", OL, 5)
    p.circ(210, 190, 140, "#f3f0ff")
    p.ell(210, 190, 60, 45, (208, 191, 255, 120))
    # badge bouclier
    p.poly([(300, 250), (350, 250), (350, 285), (325, 305), (300, 285)], "#4dabf7", OL, 3)
    eye(p, 170, 170, 24, closed=blink)
    eye(p, 250, 170, 24, closed=blink)
    cheek(p, 135, 210, 17)
    cheek(p, 285, 210, 17)
    art.mouth(p, 210, 215, 24, mouth_state)
    return p.done()


@lru_cache(None)
def colibri(blink=False, mouth_state="smile", wing=0):
    """Zéphyr le colibri : vert brillant, gorge rose, long bec fin, ailes qui battent très vite (wing 0/1)."""
    p = Pen(560, 440)
    g, gd, belly = "#20c997", "#0ca678", "#e6fcf5"
    # queue fourchue
    p.poly([(150, 260), (40, 300), (80, 250), (30, 220), (150, 230)], "#087f5b", OL, 4)
    # aile arrière
    if wing:
        p.poly(rot_ell(240, 120, 120, 34, -70), (190, 235, 220, 170), OL, 3)
    else:
        p.poly(rot_ell(200, 210, 130, 36, 15), (190, 235, 220, 170), OL, 3)
    # corps
    p.poly(rot_ell(240, 250, 120, 70, -20), g, OL, 5)
    p.poly(rot_ell(255, 280, 80, 40, -20), belly)
    # pattes
    p.line([(230, 318), (225, 350)], OL, 5)
    p.line([(260, 312), (262, 345)], OL, 5)
    # tête
    p.circ(345, 175, 72, g, OL, 5)
    p.ell(355, 228, 46, 22, "#f06595")
    # bec
    p.stroke([(405, 180), (540, 198)], "#343a40", 12, 4)
    eye(p, 360, 160, 21, closed=blink)
    cheek(p, 330, 205, 13)
    art.mouth(p, 398, 205, 13, mouth_state)
    # aile avant
    if wing:
        p.poly(rot_ell(250, 110, 125, 38, -80), (220, 252, 240, 210), OL, 4)
    else:
        p.poly(rot_ell(190, 230, 135, 40, 20), (220, 252, 240, 210), OL, 4)
    return p.done()


BOUMI = lambda b=False, m="smile": boumi(b, m, pulse_now())
RUBIS = lambda b=False, m="smile": rubis(b, m)
BLANCO = lambda b=False, m="smile": blanco(b, m)
ZEPHYR = lambda b=False, m="smile": colibri(b, m, int(CLOCK["t"] * 24) % 2)
TRUFFE = lambda b=False, m="smile": chien(b, m)
BLEUETTE = lambda b=False, m="smile": baleine(b, m)
ZAZA = lambda b=False, m="smile": art.giraffe(b, m)
OCTAVE = lambda b=False, m="smile": poulpe(b, m, 0)

CAST = {
    "boumi": dict(fn=BOUMI, voice=(1.0, 1.14), name="Boumi le cœur", tag="#e03131"),
    "rubis": dict(fn=RUBIS, voice=(0.96, 1.24), name="Rubis le globule rouge", tag="#c92a2a"),
    "blanco": dict(fn=BLANCO, voice=(1.06, 0.98), name="Blanco le globule blanc", tag="#7048e8"),
    "truffe": dict(fn=TRUFFE, voice=(1.02, 1.05), name="Truffe le chien", tag="#e8590c"),
    "bleuette": dict(fn=BLEUETTE, voice="grave", name="Bleuette la baleine bleue", tag="#1971c2"),
    "zephyr": dict(fn=ZEPHYR, voice=(0.9, 1.42), name="Zéphyr le colibri", tag="#0ca678"),
    "zaza": dict(fn=ZAZA, voice=(1.04, 1.04), name="Zaza la girafe", tag="#f08c00"),
    "octave": dict(fn=OCTAVE, voice="moyen", name="Octave le poulpe", tag="#845ef7"),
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


# ================================================================ petits dessins
@lru_cache(None)
def mini_heart(col="#f03e5e", size=120):
    p = Pen(400, 420)
    _heart_shape(p, 200, 170, 0.95, col, OL, 10)
    p.ell(120, 120, 22, 36, (255, 255, 255, 120))
    return p.done().resize((size, int(size * 1.05)), Image.LANCZOS)


@lru_cache(None)
def disc(col="#e03131", size=70):
    p = Pen(140, 100)
    p.ell(70, 50, 62, 40, col, OL, 4)
    p.ell(70, 52, 34, 20, "#c92a2a")
    return p.done().resize((size, int(size * 100 / 140)), Image.LANCZOS)


@lru_cache(None)
def o2_bubble(size=60):
    p = Pen(120, 120)
    p.circ(60, 60, 52, "#a5d8ff", OL, 4)
    p.circ(42, 42, 12, (255, 255, 255, 220))
    p.text((62, 66), "O2", "Fredoka-Bold.ttf", 44, "#1864ab")
    return p.done().resize((size, size), Image.LANCZOS)


@lru_cache(None)
def germ(col="#94d82d", blink=False):
    """Petit microbe rigolo (pas effrayant)."""
    p = Pen(140, 140)
    for a in range(0, 360, 45):
        r = math.radians(a)
        p.circ(70 + 52 * math.cos(r), 70 + 52 * math.sin(r), 12, col, OL, 3)
    p.circ(70, 70, 48, col, OL, 4)
    eye(p, 55, 64, 11, closed=blink)
    eye(p, 85, 64, 11, closed=blink)
    p.arc(70, 84, 12, 8, 20, 160, OL, 4)
    return p.done()


@lru_cache(None)
def boum_word(txt="BOUM !", size=70):
    return word_sprite(txt, size, "#ffffff", "#e03131")


@lru_cache(None)
def stethoscope():
    p = Pen(360, 420)
    p.stroke(bezier((90, 30), (60, 200), (300, 200), (270, 30), 30), "#495057", 14, 14)
    p.stroke(bezier((180, 175), (180, 260), (230, 300), (230, 340), 20), "#495057", 14, 14)
    p.circ(230, 360, 42, "#ced4da", OL, 5)
    p.circ(230, 360, 24, "#adb5bd")
    for x in (90, 270):
        p.circ(x, 30, 14, "#ffd43b", OL, 3)
    return p.done()


@lru_cache(None)
def valve_panel(state=0):
    """Schéma : une chambre du cœur avec deux petites portes (valvules) ; state 0 = ouvertes, 1 = fermées."""
    p = Pen(560, 440)
    p.rect(8, 8, 552, 432, 30, "#fff9db", "#fab005", 6)
    p.rect(60, 70, 500, 380, 60, "#ffc9d6", OL, 5)
    p.rect(90, 100, 470, 350, 50, "#ff8fa3")
    for x0 in (180, 380):
        if state:
            p.line([(x0 - 60, 225), (x0, 245)], "#ffffff", 16)
            p.line([(x0 + 60, 225), (x0, 245)], "#ffffff", 16)
        else:
            p.line([(x0 - 60, 225), (x0 - 45, 300)], "#ffffff", 16)
            p.line([(x0 + 60, 225), (x0 + 45, 300)], "#ffffff", 16)
        p.circ(x0 - 60, 225, 10, "#ffffff", OL, 3)
        p.circ(x0 + 60, 225, 10, "#ffffff", OL, 3)
    if not state:
        for x0 in (180, 380):
            for dy in (0, 40):
                p.stroke([(x0 - 10, 150 + dy), (x0, 175 + dy), (x0 + 10, 150 + dy)], "#c92a2a", 8, 8)
    p.text((280, 405), "fermées : BOUM !" if state else "ouvertes", "Fredoka-Bold.ttf", 34, "#c2255c")
    return p.done()


@lru_cache(None)
def bpm_badge(txt, col):
    return label(txt, 48, col)


# ================================================================ décors
@lru_cache(None)
def bg_cabinet(v=0):
    """Le petit cabinet de Mini : mur doux, grand poster du cœur, fenêtre, étagère, tapis rond."""
    top, bot = (("#e6fcf5", "#c3fae8") if v == 0 else ("#fff0f6", "#ffdeeb"))
    img = to_img(vgrad(top, bot))
    p = Pen(W, H, 2)
    for x in range(0, W, 90):
        p.line([(x, 0), (x, 780)], (255, 255, 255, 90), 18)
    # fenêtre à gauche
    p.rect(120, 120, 520, 430, 24, "#a5d8ff", OL, 6)
    p.ell(260, 220, 70, 24, "#ffffff")
    p.circ(440, 200, 38, "#ffe066")
    p.line([(320, 120), (320, 430)], OL, 6)
    p.line([(120, 275), (520, 275)], OL, 6)
    p.rect(100, 425, 540, 450, 8, "#f08c00", OL, 4)
    # poster du cœur au milieu
    p.rect(720, 120, 1160, 560, 20, "#ffffff", OL, 6)
    _heart_shape(p, 940, 300, 0.85, "#ff6b81", OL, 6)
    for sgn in (-1, 1):
        p.stroke([(940 + sgn * 40, 160), (940 + sgn * 60, 110)], "#e03131" if sgn < 0 else "#4dabf7", 26, 22, OL, 4)
    p.line([(760, 520), (840, 520), (870, 480), (900, 545), (930, 500), (1120, 500)], "#e03131", 7)
    # étagère + pots
    p.rect(1400, 330, 1840, 350, 6, "#b07a52", OL, 4)
    for i, c in enumerate(("#ff8787", "#69db7c", "#74c0fc", "#ffd43b")):
        x = 1430 + i * 105
        p.rect(x, 245, x + 72, 330, 16, c, OL, 3)
    p.circ(1500, 200, 34, "#51cf66", OL, 3)
    # sol
    p.rect(0, 780, W, H, 0, "#e9c79f" if v == 0 else "#d0bfff")
    for x in range(0, W, 150):
        p.line([(x, 780), (x - 70, H)], "#d9a15e" if v == 0 else "#b197fc", 4)
    p.ell(960, 980, 520, 80, "#ffa8a8" if v == 0 else "#a5d8ff", OL, 4)
    p.ell(960, 980, 420, 56, "#ffc9c9" if v == 0 else "#d0ebff")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_bloodstream():
    """À l'intérieur d'un vaisseau sanguin : un grand tunnel rose, des parois douces et ondulées."""
    img = to_img(vgrad("#ffc9d6", "#ff8fa3"))
    p = Pen(W, H, 2)
    for i in range(6):
        y = 200 + i * 130
        p.line([(x, y + 22 * math.sin(x / 210 + i)) for x in range(0, W + 1, 40)], (255, 255, 255, 50), 26)
    p.poly([(0, 0), (W, 0), (W, 120)] + [(x, 130 + 28 * math.sin(x / 160)) for x in range(W, -1, -40)],
           "#f06595", OL, 5)
    p.poly([(0, H), (W, H), (W, 900)] + [(x, 905 + 26 * math.sin(x / 150 + 1)) for x in range(W, -1, -40)],
           "#f06595", OL, 5)
    rnd = random.Random(3)
    for _ in range(30):
        x = rnd.uniform(0, W)
        p.ell(x, rnd.choice((60, 990)) + rnd.uniform(-20, 20), rnd.uniform(14, 30), rnd.uniform(8, 14), "#e64980")
    img.alpha_composite(p.done())
    return img.convert("RGB")


BODY_X, BODY_Y = 560, 560


@lru_cache(None)
def bg_bodymap():
    """Grand tableau de classe : silhouette d'enfant avec le cœur, les poumons et les tuyaux du sang."""
    img = to_img(vgrad("#fff9db", "#ffec99"))
    p = Pen(W, H, 2)
    p.rect(150, 140, 1050, 1020, 30, "#ffffff", "#c9a36a", 14)
    cx, cy = BODY_X, BODY_Y
    sk = "#ffe3d3"
    # silhouette
    p.circ(cx, cy - 300, 95, sk, OL, 5)
    p.rect(cx - 150, cy - 200, cx + 150, cy + 130, 70, sk, OL, 5)
    for sgn in (-1, 1):
        p.stroke([(cx + sgn * 140, cy - 160), (cx + sgn * 220, cy - 20), (cx + sgn * 250, cy + 110)], sk, 56, 46, OL, 5)
        p.stroke([(cx + sgn * 70, cy + 110), (cx + sgn * 85, cy + 300), (cx + sgn * 95, cy + 420)], sk, 64, 54, OL, 5)
    p.rect(cx - 140, cy - 190, cx + 140, cy + 120, 66, sk)
    # poumons
    for sgn in (-1, 1):
        p.ell(cx + sgn * 75, cy - 95, 55, 85, "#ffc9d6", OL, 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


# Circuit du sang (gros tour) : part du cœur, descend dans le corps et revient.
def _loop_pts():
    cx, cy = BODY_X, BODY_Y
    out_ = [(cx, cy - 40), (cx + 60, cy - 220), (cx + 130, cy - 150), (cx + 215, cy - 10), (cx + 245, cy + 100),
            (cx + 90, cy + 300), (cx + 95, cy + 410)]
    back = [(cx - 95, cy + 410), (cx - 85, cy + 300), (cx - 245, cy + 100), (cx - 215, cy - 10),
            (cx - 130, cy - 150), (cx - 60, cy - 220), (cx - 10, cy - 40)]
    return out_, back


@lru_cache(None)
def vessels_layer():
    p = Pen(W, H, 2)
    out_, back = _loop_pts()
    p.line(out_, "#e03131", 12)
    p.line(back, "#4263eb", 12)
    p.line([(BODY_X, BODY_Y - 230), (BODY_X, BODY_Y - 330)], "#e03131", 8)
    return p.done()


@lru_cache(None)
def bg_playground():
    """Parc de jeux : ciel bleu, herbe, balançoire, toboggan, arbres ronds."""
    img = to_img(vgrad("#74c0fc", "#e7f5ff"))
    p = Pen(W, H, 2)
    p.circ(1720, 150, 80, "#ffe066")
    for x, y in ((400, 170), (1150, 120)):
        p.ell(x, y, 120, 36, "#ffffff")
        p.ell(x + 40, y - 22, 70, 40, "#ffffff")
    hills(p, 600, 20, "#8ce99a", 5, 1.0)
    for x, r in ((120, 120), (1830, 140), (1500, 100)):
        p.rect(x - 18, 420, x + 18, 640, 8, "#8a5a3a", OL, 4)
        p.circ(x, 400 - r * 0.3, r, "#40c057", OL, 4)
    # balançoire
    p.line([(760, 690), (850, 330), (940, 690)], "#e8590c", 16)
    p.line([(1160, 690), (1250, 330), (1340, 690)], "#e8590c", 16)
    p.line([(850, 330), (1250, 330)], "#e8590c", 18)
    for x in (960, 1140):
        p.line([(x - 40, 335), (x - 40, 560)], "#495057", 5)
        p.line([(x + 40, 335), (x + 40, 560)], "#495057", 5)
        p.rect(x - 55, 555, x + 55, 575, 6, "#ffd43b", OL, 3)
    p.rect(0, 690, W, H, 0, "#69db7c")
    for x in range(20, W, 60):
        p.poly([(x - 8, 740), (x, 712), (x + 8, 740)], "#51cf66")
    # chemin
    p.ell(960, 1010, 760, 90, "#f1d3a1", OL, 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_tropical():
    """Jardin tropical : grandes feuilles, fleurs en trompette pleines de nectar."""
    img = to_img(vgrad("#d3f9d8", "#fff9db"))
    p = Pen(W, H, 2)
    p.circ(1600, 160, 90, "#ffe066")
    rnd = random.Random(5)
    for i in range(16):
        x = rnd.uniform(-60, W + 60)
        y = rnd.uniform(420, 760)
        a = rnd.uniform(-60, 60)
        p.poly(rot_ell(x, y, 200, 60, a - 90), rnd.choice(["#2f9e44", "#37b24d", "#40c057"]), OL, 3)
    p.rect(0, 780, W, H, 0, "#8ce99a")
    for x in range(0, W, 70):
        p.poly([(x - 10, 830), (x, 790), (x + 10, 830)], "#51cf66")
    # tiges + fleurs en trompette
    for i, (x, y, col) in enumerate(((1250, 430, "#ff6b6b"), (1480, 520, "#f783ac"), (1720, 400, "#ff922b"),
                                     (300, 470, "#f783ac"), (110, 380, "#ff6b6b"))):
        p.stroke([(x, 900), (x - 20, (y + 900) / 2), (x, y + 60)], "#2b8a3e", 14, 10)
        p.poly([(x - 18, y + 60), (x - 50, y - 40), (x + 50, y - 40), (x + 18, y + 60)], col, OL, 4)
        p.ell(x, y - 40, 62, 22, col, OL, 4)
        p.ell(x, y - 40, 40, 12, "#fff3bf")
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ effets
def beat_fx(x, y, every=1.2, size=70, n_words=True):
    """Ondes et mots BOUM autour d'un point, au rythme du cœur."""
    def f(F, S, t):
        ph = (t * CLOCK["rate"]) % 1.0
        for j in range(2):
            k = (ph - j * 0.28) % 1.0
            if k < 0.6:
                F.put(_ring(int(120 + 320 * k)), x, y, alpha=0.6 * (1 - k / 0.6))
    return f


@lru_cache(None)
def _ring(r):
    p = Pen(2 * r + 20, 2 * r + 20)
    p.circ(r + 10, r + 10, r, None, (255, 255, 255, 230), 8)
    return p.done()


def cab_fx(F, S, t):
    rnd = random.Random(2)
    for i in range(8):
        a = max(0, math.sin(t * 1.6 + i * 1.3))
        F.put(art.mini_star(26, "#ffffff"), 760 + rnd.uniform(0, 360), 150 + rnd.uniform(0, 380), alpha=0.8 * a)
    c = S.cast.get("boumi")
    if c:
        beat_fx(c["x"], c["y"] - 260 * c["sc"])(F, S, t)
    # le poing qui se serre (taille du cœur)
    if len(S.cues) > 2 and S.idx == 1:
        t0 = S.cue(2) - 0.2
        if t > t0:
            pop(F, fist(int(t * 1.6) % 2), 1060, 760, t, t0, 0.9)


@lru_cache(None)
def fist(closed=1):
    p = Pen(260, 300)
    sk = "#ffd8a8"
    p.rect(70, 180, 190, 300, 30, sk, OL, 5)
    if closed:
        p.rect(40, 60, 220, 210, 60, sk, OL, 5)
        for x in (80, 120, 160):
            p.line([(x + 10, 80), (x + 10, 150)], "#e8a87c", 5)
        p.ell(60, 150, 34, 50, sk, OL, 4)
    else:
        for i, x in enumerate((60, 100, 140, 180)):
            p.rect(x, 10 + abs(i - 1.5) * 14, x + 36, 180, 18, sk, OL, 4)
        p.rect(50, 110, 210, 220, 40, sk, OL, 5)
        p.ell(30, 170, 30, 60, sk, OL, 4)
    return p.done()


def valve_fx(F, S, t):
    c = S.cast["boumi"]
    beat_fx(c["x"], c["y"] - 260 * c["sc"])(F, S, t)
    if len(S.cues) > 2:
        t0 = S.cue(2) - 0.2
        if t > t0:
            st = pulse_now()
            pop(F, valve_panel(st), 1470, 360, t, t0, 0.85)
            if st and t > t0 + 0.5:
                F.put(boum_word("BOUM !", 64), 1470, 590, rot=math.sin(t * 9) * 5)
    if len(S.cues) > 4:
        t1 = S.cue(4) - 0.2
        pop(F, stethoscope(), 860, 700, t, t1, 0.7, rot=math.sin(t * 2) * 4)


def stream_fx(F, S, t):
    rnd = random.Random(4)
    for i in range(22):
        y = rnd.uniform(200, 880)
        sp = rnd.uniform(120, 260)
        x = (rnd.uniform(0, W) + t * sp) % (W + 200) - 100
        sz = rnd.choice((50, 70, 90))
        F.put(disc("#e03131", sz), x, y + 14 * math.sin(t * 2 + i), rot=(t * 40 + i * 30) % 360, alpha=0.75)
    for i in range(10):
        y = rnd.uniform(220, 860)
        x = (rnd.uniform(0, W) + t * 160) % (W + 200) - 100
        F.put(o2_bubble(44), x, y + 18 * math.sin(t * 2.5 + i), alpha=0.7)
    # microbes chassés par Blanco
    if len(S.cues) > 4 and "blanco" in S.cast:
        t0 = S.cue(4) - 0.3
        gone_at = S.cue(5) if len(S.cues) > 5 else S.dur
        for i, (dx, dy, col) in enumerate(((1500, 360, "#94d82d"), (1680, 500, "#ffa94d"), (1560, 640, "#94d82d"))):
            if t < t0 + i * 0.25:
                continue
            g = prog(t, gone_at + i * 0.3, 0.8)
            if g >= 1:
                continue
            k = back_out(prog(t, t0 + i * 0.25, 0.5), 2.2)
            F.put(germ(col, blinking(t, i)), dx + 300 * g + 10 * math.sin(t * 3 + i), dy - 200 * g,
                  sc=max(0.05, 0.8 * k * (1 - g)), alpha=1 - g)


BODY_LABELS = [(1, "Cœur", 1200, 470, "#e03131", (BODY_X, BODY_Y - 20)),
               (1, "Poumons", 1200, 330, "#f06595", (BODY_X + 90, BODY_Y - 110)),
               (2, "Artères", 1200, 610, "#c92a2a", (BODY_X + 225, BODY_Y + 40)),
               (3, "Veines", 1200, 750, "#4263eb", (BODY_X - 225, BODY_Y + 40))]


@lru_cache(None)
def _pointer(x0, y0, x1, y1):
    p = Pen(W, H, 1)
    p.line([(x0, y0), (x1, y1)], OL, 6)
    p.circ(x1, y1, 12, "#ffffff", OL, 4)
    return p.done()


def _along(pts, k):
    segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    lens = [math.dist(a, b) for a, b in segs]
    d = k * sum(lens)
    for (a, b), L in zip(segs, lens):
        if d <= L:
            u = d / max(L, 1e-6)
            return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
        d -= L
    return pts[-1]


def body_actor(world, S, t, shift):
    world.put(vessels_layer(), W / 2, H / 2)
    out_, back = _loop_pts()
    for i in range(7):
        k = (t * 0.22 + i / 7) % 1.0
        x, y = _along(out_, k)
        world.put(disc("#e03131", 46), x, y)
        x, y = _along(back, k)
        world.put(disc("#9c36b5", 40), x, y)
    ph = (t * 1.2) % 1.0
    s = 1.08 if ph < 0.15 else 1.0
    world.put(mini_heart("#f03e5e", 120), BODY_X, BODY_Y - 40, sc=s)
    for ci, txt, x, y, col, tip in BODY_LABELS:
        t0 = S.cue(ci) - 0.1
        if t > t0:
            k = back_out(prog(t, t0, 0.5), 2.2)
            world.put(_pointer(x - 130, y, tip[0], tip[1]), W / 2, H / 2, alpha=(1 - shift) * clamp(k))
            world.put(label(txt, 50, col), x, y, sc=max(0.05, k), alpha=1 - shift)


def play_fx(F, S, t):
    drift_clouds(F, t, 2, 150, seed=5, scale=0.6)
    butterflies(F, t, [(500, 450)], seed=2)
    # le cœur-compteur : lent au début, rapide après la course
    fast = len(S.cues) > 2 and t > S.cue(2)
    CLOCK["rate"] = 2.4 if fast else 1.1
    ph = (t * CLOCK["rate"]) % 1.0
    s = 1.12 if ph < 0.14 else 1.0
    F.put(mini_heart("#f03e5e", 130), 1500, 600, sc=s)
    F.put(bpm_badge("TRÈS VITE !" if fast else "Calme", "#e03131" if fast else "#2b8a3e"), 1500, 720)
    # balle qui rebondit après la course
    if fast:
        k = (t * 1.3) % 1.0
        F.put(_ball(), 1050 + 260 * math.sin(t * 1.3), 980 - 220 * math.sin(math.pi * k))


@lru_cache(None)
def _ball():
    p = Pen(110, 110)
    p.circ(55, 55, 48, "#ff6b6b", OL, 4)
    p.arc(55, 55, 48, 18, 0, 180, "#ffffff", 8)
    return p.done()


def whale_fx(F, S, t):
    rnd = random.Random(3)
    for i in range(14):
        x0 = rnd.uniform(0, W)
        k = ((t * 0.1 + rnd.uniform(0, 1)) % 1.0)
        F.put(o2_bubble(30) if i % 5 == 0 else _bub(rnd.choice((22, 30))), x0 + 20 * math.sin(t + i),
              H + 40 - k * (H - 200), alpha=0.6 * clamp(k * 6))
    # cœur géant qui bat très lentement pendant la plongée
    if len(S.cues) > 2:
        t0 = S.cue(2) - 0.2
        if t > t0:
            ph = ((t - t0) * 0.45) % 1.0
            s = 1.12 if ph < 0.12 else 1.0
            pop(F, mini_heart("#f03e5e", 200), 1180, 860, t, t0, s)


@lru_cache(None)
def _bub(size=30):
    p = Pen(60, 60)
    p.circ(30, 30, 24, (230, 250, 255, 160), "#a5d8ff", 3)
    p.circ(22, 22, 6, (255, 255, 255, 220))
    return p.done().resize((size, size), Image.LANCZOS)


def tropical_fx(F, S, t):
    butterflies(F, t, [(800, 300)], seed=6)
    # petit cœur qui bat très très vite
    if len(S.cues) > 2:
        t0 = S.cue(2) - 0.2
        if t > t0:
            ph = (t * 6.0) % 1.0
            s = 1.15 if ph < 0.4 else 1.0
            pop(F, mini_heart("#f03e5e", 80), 1000, 420, t, t0, s)


def savanna_fx(F, S, t):
    drift_clouds(F, t, 2, 170, seed=1, scale=0.6)
    birds(F, S, t, 240, seed=6)
    # flèche : le sang monte jusqu'à la tête
    c = S.cast["zaza"]
    if len(S.cues) > 2:
        t0 = S.cue(2) - 0.2
        if t > t0:
            k = clamp((t - t0) / 1.2)
            x = c["x"] + 40
            for i in range(6):
                kk = ((t * 0.6 + i / 6) % 1.0) * k
                F.put(disc("#e03131", 40), x + 60 * kk, c["y"] - 330 * c["sc"] - 360 * c["sc"] * kk, alpha=0.9)
            pop(F, label("2 m", 50, "#f08c00"), c["x"] + 260, c["y"] - 560 * c["sc"], t, t0 + 0.5)


def reef_fx(F, S, t):
    rnd = random.Random(5)
    for i in range(12):
        x0 = rnd.uniform(0, W)
        k = ((t * 0.12 + rnd.uniform(0, 1)) % 1.0)
        F.put(_bub(rnd.choice((22, 30, 40))), x0 + 20 * math.sin(t + i), H + 40 - k * (H - 160), alpha=0.7 * clamp(k * 6))
    if len(S.cues) > 1:
        t0 = S.cue(1) + 1.0
        for j, (x, y) in enumerate(((1180, 470), (1330, 470), (1255, 600))):
            ph = (t * 1.4 + j * 0.33) % 1.0
            s = 1.12 if ph < 0.15 else 1.0
            pop(F, mini_heart("#4dabf7" if j < 2 else "#748ffc", 110), x, y, t, t0 + j * 0.5, s)


def recap_fx(F, S, t):
    rnd = random.Random(1)
    for i in range(9):
        a = max(0, math.sin(t * 2 + i))
        F.put(mini_heart(["#ff8fa3", "#ffa8a8", "#fcc2d7"][i % 3], 46), rnd.uniform(100, 1800),
              rnd.uniform(250, 600) - (t * 25 + i * 40) % 200, alpha=0.7 * a)


# ================================================================ 0. intro
def intro_fx(F, S, t):
    CLOCK["t"], CLOCK["rate"] = t, 1.2
    for i, (fn, x, sc, fl) in enumerate(((BOUMI, 820, 0.5, False), (RUBIS, 1130, 0.5, False),
                                         (ZEPHYR, 1450, 0.45, True), (TRUFFE, 1760, 0.4, True))):
        t1 = 1.8 + i * 0.4
        if t < t1:
            continue
        k = back_out(prog(t, t1, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, H - 40 - hop + (1 - k) * 300, sc, rot=rot, flip=fl, anchor="b",
              sx=sx, sy=sy)


s_intro = intro2("Le cœur et le sang", [
    "Pose ta main sur ta poitrine… Tu sens ce petit boum-boum ? Mais qui fait ce bruit-là ?",
    "Coucou, c'est Mini ! Aujourd'hui, on part à la rencontre de ton cœur et de ton sang. À la fin, tu sauras quel animal a trois cœurs !",
    "Neuf grandes questions, des amis qui parlent… et un petit quiz pour finir. Prêt ? Alors, en route !",
], bg_playground, title_cue=1, extras=intro_fx, title_ol="#c92a2a")

# ================================================================ 1. à quoi sert le cœur
q_use = talk2("À QUOI SERT LE CŒUR ?", [
    ("mini", "Première grande question : à quoi sert le cœur ? Pour nous répondre, voici un invité qui ne s'arrête jamais de bouger !"),
    ("boumi", "Salut ! Je m'appelle Boumi, et je suis un cœur ! J'habite dans ta poitrine, un peu à gauche, bien protégé par tes côtes."),
    ("boumi", "Regarde ton poing. Je suis à peu près de la même taille ! Je suis un muscle, un muscle très, très costaud."),
    ("boumi", "Mon travail ? Je suis une pompe ! Je me serre, et pfiou, j'envoie le sang partout dans ton corps. Puis je me relâche, et je recommence."),
    ("mini", "Et tu te reposes quand, Boumi ?"),
    ("boumi", "Jamais ! Même quand tu dors, je bats plus de soixante fois par minute. Ça fait des dizaines de milliers de battements chaque jour !"),
], lambda: bg_cabinet(0), {"boumi": who("boumi", x=470, y=1010, sc=1.05)},
    extras=tick(cab_fx, 1.2), lab_bg="#e03131", chips_x=1460, chips_y0=300,
    chip_items=[(2, "La taille d'un poing", "#e8590c"), (3, "Une pompe !", "#e03131"),
                (5, "Il bat jour et nuit", "#1971c2")])

# ================================================================ 2. boum-boum
q_boum = talk2("POURQUOI LE CŒUR FAIT BOUM-BOUM ?", [
    ("mini", "Deuxième question : pourquoi le cœur fait-il boum-boum ? Boumi, c'est toi qui joues du tambour ?"),
    ("boumi", "Ha ha ! Non, je n'ai pas de tambour. Dans mon ventre, il y a de toutes petites portes : on les appelle les valvules."),
    ("boumi", "Elles s'ouvrent pour laisser passer le sang… puis elles se referment, clac ! pour qu'il ne reparte pas en arrière."),
    ("boumi", "Et quand elles se ferment, ça fait du bruit : boum-boum, boum-boum ! Deux bruits à chaque battement."),
    ("mini", "Et le docteur, il écoute ça avec un drôle d'outil, non ?"),
    ("boumi", "Oui, le stéthoscope ! Et toi, tu peux écouter aussi : pose doucement ton oreille sur la poitrine d'un adulte. Chut… tu m'entends ?"),
], lambda: bg_cabinet(1), {"boumi": who("boumi", x=430, y=1010, sc=1.0)},
    extras=tick(valve_fx, 1.2), lab_bg="#c2255c", chips_x=1400, chips_y0=730,
    chip_items=[(1, "Les valvules : des petites portes", "#c2255c")])

# ================================================================ 3. pourquoi le sang est rouge
q_red = talk2("POURQUOI LE SANG EST ROUGE ?", [
    ("mini", "Troisième question… et pour y répondre, on rétrécit, et on plonge dans un tuyau du sang ! Waouh, ça file !"),
    ("rubis", "Bienvenue ! Moi, c'est Rubis, un globule rouge. Dans ton sang, on est des milliards, comme moi !"),
    ("rubis", "Je suis rouge grâce à l'hémoglobine, un petit ingrédient qui contient du fer. C'est elle qui donne sa couleur rouge à ton sang !"),
    ("rubis", "Et mon métier, c'est livreur ! J'attrape l'oxygène dans tes poumons, et je l'apporte à tout ton corps : tes muscles, ton cerveau, tes doigts de pied !"),
    ("blanco", "Et moi, je suis Blanco, un globule blanc. Je suis le gardien ! Quand des microbes entrent dans ton corps, je les chasse."),
    ("blanco", "Ouste, les microbes ! Allez, dehors ! Voilà, tout est propre."),
    ("mini", "Bravo, Blanco ! Le sang, c'est une vraie équipe !"),
], bg_bloodstream, {"rubis": who("rubis", x=430, y=820, sc=1.0), "blanco": who("blanco", x=980, y=880, sc=0.9, flip=True)},
    extras=tick(stream_fx), lab_bg="#c92a2a", chips_x=1460, chips_y0=260,
    chip_items=[(2, "Hémoglobine = rouge", "#c92a2a"), (3, "Livreurs d'oxygène", "#1971c2")])

# ================================================================ 4. où va le sang (topic)
q_where = topic2("OÙ VA LE SANG ?", [
    "Quatrième question : où va le sang ? Regarde ce grand dessin. Le sang fait un voyage en boucle, sans jamais s'arrêter !",
    "Tout part du cœur. Mais d'abord, le sang passe par les poumons, pour se remplir d'oxygène, comme quand tu respires un grand bol d'air.",
    "Ensuite, le cœur l'envoie dans des tuyaux qui s'appellent les artères. Elles vont partout : jusqu'au bout de tes doigts et de tes orteils !",
    "Le sang livre son oxygène, puis il revient vers le cœur par d'autres tuyaux : les veines. Et le voyage recommence !",
    "Les plus petits tuyaux sont si fins qu'on ne les voit pas à l'œil nu. Et ce grand tour, le sang le fait en à peu près une minute, quand tu es au repos.",
    "Et reste bien avec nous : tout à l'heure, il y aura le quiz du cœur !",
], bg_bodymap, body_actor, lab_bg="#4263eb", chips_x=1460, chips_y0=330,
    fact=(4, "Au repos, ton sang fait le tour de ton corps en environ une minute !"))

# ================================================================ 5. course
q_run = talk2("POURQUOI MON CŒUR BAT PLUS VITE ?", [
    ("mini", "Cinquième question ! On est au parc avec Truffe. Truffe, tu fais la course avec moi ?"),
    ("truffe", "Wouf ! Oh oui ! Attention… Prêts… Partez ! Je cours, je saute, je fais trois tours du parc !"),
    ("truffe", "Ouf ! Mini… mon cœur bat super vite ! Boum-boum-boum-boum ! Pourquoi ?"),
    ("boumi", "C'est moi qui accélère ! Quand tu cours, tes muscles travaillent très fort. Ils ont besoin de beaucoup plus d'oxygène."),
    ("boumi", "Alors je pompe plus vite, pour leur en apporter plein. Et quand tu te reposes, je ralentis tout doucement."),
    ("mini", "Petit défi ! Avec un adulte, pose ta main sur ta poitrine. Puis saute dix fois sur place… Tu sens ? Ton cœur bat plus vite !"),
    ("boumi", "Et tu sais ce que j'adore ? Que tu joues, que tu cours, que tu danses ! Bouger, ça me rend encore plus fort !"),
], bg_playground, {"truffe": who("truffe", x=420, y=1010, sc=0.72), "boumi": who("boumi", x=830, y=1030, sc=0.62)},
    extras=tick(play_fx, 1.1), lab_bg="#2b8a3e", chips_x=1460, chips_y0=260, mini_pos=(W - 150, H - 140),
    chip_items=[(3, "Les muscles veulent de l'oxygène", "#1971c2")])

# ================================================================ 6. baleine bleue
q_whale = talk2("QUI A LE PLUS GROS CŒUR ?", [
    ("mini", "Sixième question : quel animal a le plus gros cœur du monde ? Pour le savoir… plongeons dans l'océan !"),
    ("bleuette", "Bonjour, petit moussaillon ! C'est moi, Bleuette, la baleine bleue. Je suis le plus grand animal de la Terre… alors mon cœur est le plus gros de tous !"),
    ("bleuette", "Et quand je plonge tout au fond pour manger, mon cœur ralentit… ralentit… Parfois, il ne bat que deux fois par minute !"),
    ("mini", "Seulement deux fois ? Le tien est tellement calme, Bleuette !"),
    ("bleuette", "Oui ! Et quand je remonte respirer à la surface, il accélère de nouveau. Des scientifiques ont pu l'écouter pour la première fois, il n'y a pas très longtemps !"),
], bg_open, {"bleuette": who("bleuette", x=620, y=720, sc=1.05)},
    extras=tick(whale_fx), lab_bg="#1971c2", chips_x=1460, chips_y0=300,
    chip_items=[(1, "Le plus gros cœur !", "#1971c2"), (2, "Parfois 2 battements / min", "#e8590c")])

# ================================================================ 7. colibri
q_bird = talk2("QUEL CŒUR BAT LE PLUS VITE ?", [
    ("mini", "Septième question : et quel cœur bat le plus vite ? Écoute… Bzzzz… Qui vole si vite autour des fleurs ?"),
    ("zephyr", "C'est moi ! Zéphyr, le colibri ! Je suis un tout petit oiseau, et mes ailes battent si vite qu'elles font un bruit de bourdon !"),
    ("zephyr", "Quand je vole, mon tout petit cœur peut battre jusqu'à mille deux cents fois par minute ! Boumboumboumboum !"),
    ("mini", "Mille deux cents fois ! C'est bien plus que nous ! Mais où trouves-tu toute cette énergie ?"),
    ("zephyr", "Dans le nectar des fleurs ! C'est un jus tout sucré. Je plonge mon long bec dedans, et hop, je repars à toute vitesse !"),
], bg_tropical, {"zephyr": who("zephyr", x=560, y=640, sc=1.0)},
    extras=tick(tropical_fx), lab_bg="#0ca678", chips_x=1460, chips_y0=600,
    chip_items=[(2, "Jusqu'à 1 200 battements / min", "#e03131")])

# ================================================================ 8. girafe
q_giraffe = talk2("POURQUOI LA GIRAFE A UN CŒUR SI FORT ?", [
    ("mini", "Huitième question… Direction la savane ! Zaza, avec ton long cou, ton cœur doit travailler drôlement fort, non ?"),
    ("zaza", "Oh oui, Mini ! Ma tête est environ deux mètres au-dessus de mon cœur. C'est plus haut qu'une porte !"),
    ("zaza", "Pour envoyer le sang tout là-haut, jusqu'à mon cerveau, mon cœur doit pousser très, très fort."),
    ("zaza", "Alors il a des murs épais et musclés. Et il pèse environ onze kilos ! Il pousse le sang à peu près deux fois plus fort que le tien."),
    ("mini", "Un cœur de championne ! Merci Zaza !"),
], lambda: bg_savanna(0, True), {"zaza": who("zaza", x=520, y=1010, sc=1.12)},
    extras=tick(savanna_fx), lab_bg="#f08c00", chips_x=1460, chips_y0=330,
    chip_items=[(1, "Tête à 2 m du cœur", "#f08c00"), (3, "Cœur de 11 kg", "#e03131"),
                (3, "Il pousse 2 fois plus fort", "#1971c2")])

# ================================================================ 9. poulpe
q_octo = talk2("QUI A TROIS CŒURS ?", [
    ("mini", "Neuvième et dernière grande question ! Tu te souviens ? Quel animal a trois cœurs ? On file voir notre ami Octave !"),
    ("octave", "Coucou Mini ! Eh oui, c'est moi ! Moi, Octave le poulpe, j'ai trois cœurs !"),
    ("octave", "Deux petits cœurs envoient mon sang dans mes branchies : c'est avec elles que je respire sous l'eau. Et le troisième, le grand, l'envoie dans tout mon corps."),
    ("mini", "Et ton sang, il est rouge comme le nôtre ?"),
    ("octave", "Non ! Mon sang est bleu ! Parce qu'au lieu du fer, il utilise du cuivre pour transporter l'oxygène. Rigolo, non ?"),
], bg_reef, {"octave": who("octave", x=540, y=1000, sc=0.95)},
    extras=tick(reef_fx, 1.4), lab_bg="#845ef7", chips_x=1460, chips_y0=770,
    chip_items=[(4, "Du sang bleu !", "#4263eb")])

# ================================================================ 10. récap
q_recap = talk2("RÉCAPITULONS !", [
    ("mini", "On récapitule avec tous nos amis ?"),
    ("boumi", "Moi, le cœur, je suis une pompe : je bats jour et nuit, et plus vite quand tu cours !"),
    ("rubis", "Moi, je suis rouge grâce à l'hémoglobine, et je livre l'oxygène partout !"),
    ("zephyr", "Mon cœur de colibri bat jusqu'à mille deux cents fois par minute !"),
    ("octave", "Et moi, j'ai trois cœurs… et du sang bleu !"),
    ("mini", "Super ! Et maintenant… c'est l'heure du quiz !"),
], lambda: bg_cabinet(1), {
    "boumi": who("boumi", x=330, y=1030, sc=0.6),
    "rubis": who("rubis", x=720, y=1030, sc=0.62),
    "zephyr": who("zephyr", x=1100, y=820, sc=0.55, flip=False),
    "octave": who("octave", x=1500, y=1030, sc=0.5),
}, extras=tick(recap_fx), lab_bg="#e67700", mini_pos=(W - 150, 240))

# ================================================================ quiz
q1 = quiz2(1, "Le cœur est à peu près de la taille…", ["D'un petit pois", "De ton poing", "D'un ballon"], 1, [
    "Question numéro un ! Ton cœur est à peu près de la taille… d'un petit pois, de ton poing, ou d'un ballon ?",
    "De ton poing ! Un petit muscle très costaud, qui bat jour et nuit.",
])
q2 = quiz2(2, "Quand tu cours, ton cœur bat…", ["Plus lentement", "Plus vite", "Pareil"], 1, [
    "Question numéro deux ! Quand tu cours, ton cœur bat… plus lentement, plus vite, ou pareil ?",
    "Plus vite ! Pour apporter plein d'oxygène à tes muscles.",
])
q3 = quiz2(3, "Combien de cœurs a le poulpe ?", ["Un", "Deux", "Trois"], 2, [
    "Dernière question ! Combien de cœurs a le poulpe ? Un, deux, ou trois ?",
    "Trois ! Deux petits cœurs pour les branchies, et un grand pour tout le corps.",
])

s_out = outro2([
    "Bravo ! Maintenant, tu connais les secrets de ton cœur et de ton sang.",
    "Boumi, Rubis, Zéphyr et Octave te disent au revoir ! Et toi, quel cœur d'animal t'a le plus étonné ?",
    "Ce soir, avant de dormir, pose ta main sur ton cœur et écoute-le battre. À très vite sur MiniWonder !",
], bg_playground, parade=[(lambda b: boumi(b), 0.5), (lambda b: rubis(b), 0.55),
                         (lambda b: colibri(b), 0.5), (lambda b: poulpe(b), 0.42)])

SCENES = [s_intro, q_use, q_boum, q_red, q_where, q_run, q_whale, q_bird, q_giraffe, q_octo, q_recap, q1, q2, q3, s_out]

STYLE = 2  # len(published.videos) % 4 = 22 % 4
NAME = "MiniWonder_23_Le_coeur_et_le_sang"
OUT = "/home/claude/mw/out/coeur"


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
