"""Épisode 7 (exploration) : Les animaux de l'océan.
Mini plonge et rencontre Bulle le poisson, Fifou le dauphin, Octave le poulpe, Hippolyte l'hippocampe,
Astrée l'étoile de mer, Nacre la tortue de mer et Bleuette la baleine bleue, qui parlent tous."""
import math, random, os, sys
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep02_eau import bulle as _bulle
from ep06_aimants import tortue as _tortue

OL = "#3a2e2a"
FONT = "Fredoka-Bold.ttf"


def _two_pass(p, shapes, olw=5):
    """Dessine des formes qui se chevauchent avec un seul contour extérieur."""
    for kind, args, fill in shapes:   # silhouette sombre élargie de olw
        if kind == "ell":
            cx, cy, rx, ry = args
            p.ell(cx, cy, rx + olw, ry + olw, OL)
        elif kind == "poly":
            p.poly(args[0], OL, OL, olw * 2)
        else:
            p.stroke(args[0], OL, args[1] + 2 * olw, args[2] + 2 * olw)
    for kind, args, fill in shapes:
        getattr(p, kind)(*args, fill) if kind != "stroke" else p.stroke(args[0], fill, args[1], args[2])


# ================================================================ décors
@lru_cache(None)
def bg_reef(v=0):
    """Récif de corail ensoleillé (v=0), récif violet (v=1), fond sableux avec rochers (v=2)."""
    top, bot = (("#66e0f0", "#1488c8"), ("#7ee8d4", "#1971c2"), ("#8fe3f5", "#2b8fc4"))[v]
    img = to_img(vgrad(top, bot))
    p = Pen(W, H, 2)
    # rayons de lumière depuis la surface
    for i, x in enumerate((250, 620, 1000, 1380, 1720)):
        p.poly([(x - 60, 0), (x + 60, 0), (x + 260 + i * 20, H), (x + 40 + i * 20, H)], (255, 255, 255, 34))
    rnd = random.Random(40 + v)
    # sable
    sand = ("#f6dfa8", "#efd3a0", "#f3dcae")[v]
    hills(p, 930, 30, sand, 7 + v, 1.2)
    p.rect(0, 960, W, H, 0, sand)
    for _ in range(60):
        p.circ(rnd.uniform(0, W), rnd.uniform(950, H), rnd.uniform(3, 7), "#e0c285")
    # coraux à gauche et à droite
    corals = (("#ff8787", "#ffa94d", "#b197fc", "#f783ac"), ("#da77f2", "#ff922b", "#74c0fc", "#ff8787"),
              ("#ffa94d", "#ff8787", "#ffd43b", "#b197fc"))[v]
    for j, (bx, by, col) in enumerate(((90, 990, corals[0]), (300, 1000, corals[1]), (1660, 1000, corals[2]),
                                      (1860, 990, corals[3]))):
        for a in (-50, -20, 10, 40):
            aa = math.radians(a - 90)
            ex, ey = bx + 150 * math.cos(aa), by + 170 * math.sin(aa)
            p.stroke(bezier((bx, by), (bx + 20 * math.cos(aa), by - 80), (ex, ey + 60), (ex, ey)), col, 30, 16, OL, 3)
            p.circ(ex, ey, 14, col, OL, 3)
    # coraux-cerveaux et rochers
    for bx, col in ((470, "#ffc078"), (1480, "#ffa8a8")):
        p.ell(bx, 990, 90, 55, col, OL, 4)
        for k in range(3):
            p.arc(bx, 990 + k * 12, 60 - k * 14, 30 - k * 6, 190, 350, "#e8590c" if bx < 900 else "#e03131", 4)
    for bx, r in ((1240, 60), (760, 45)):
        p.ell(bx, 1010, r * 1.6, r, "#adb5bd", OL, 4)
        p.ell(bx - r * 0.4, 990, r * 0.5, r * 0.25, "#ced4da")
    # algues
    for x in (40, 200, 1560, 1780):
        p.stroke(bezier((x, H), (x - 50, 860), (x + 50, 760), (x, 640)), "#2f9e44", 26, 10, OL, 3)
    # coquillages
    for x in (620, 1110, 1380):
        p.poly([(x - 22, 1050), (x, 1015), (x + 22, 1050)], "#fff0f6", OL, 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_open():
    """Le grand large : un peu de ciel en haut, la surface, puis l'eau bleue profonde."""
    img = to_img(vgrad("#2fb5e0", "#0b3d7a"))
    p = Pen(W, H, 2)
    p.rect(0, 0, W, 150, 0, "#bfe9ff")
    p.circ(1700, 70, 50, "#fff3bf")
    for x in range(-80, W + 100, 150):
        p.ell(x, 150, 80, 20, "#2fb5e0")
        p.arc(x, 150, 60, 12, 200, 340, (255, 255, 255, 200), 5)
    for i, x in enumerate((300, 800, 1300, 1750)):
        p.poly([(x - 50, 160), (x + 50, 160), (x + 220, H), (x + 20, H)], (255, 255, 255, 26))
    rnd = random.Random(8)
    for _ in range(40):
        p.circ(rnd.uniform(0, W), rnd.uniform(250, H), rnd.uniform(2, 5), (255, 255, 255, 60))
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_deep():
    img = to_img(radial("#1c4f8c", "#040b22", cx=W / 2, cy=-200, r=1500))
    p = Pen(W, H, 2)
    rnd = random.Random(19)
    for _ in range(90):
        p.circ(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 4), (180, 220, 255, int(rnd.uniform(40, 120))))
    p.rect(0, 1010, W, H, 0, "#1a2747")
    hills(p, 1000, 25, "#1a2747", 3, 1.0)
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ personnages
@lru_cache(None)
def bulle(blink=False, mouth_state="smile"):
    """Bulle le poisson (déjà vu dans l'épisode du cycle de l'eau)."""
    return _bulle(blink, mouth_state)


@lru_cache(None)
def tortue(blink=False, mouth_state="smile"):
    """Nacre la tortue de mer (déjà vue dans l'épisode des aimants)."""
    return _tortue(blink, mouth_state)


@lru_cache(None)
def dauphin(blink=False, mouth_state="smile"):
    """Fifou le dauphin (de profil, tourné vers la droite)."""
    p = Pen(660, 400)
    body, dark, belly = "#7fb2dc", "#4f86b8", "#eaf6ff"
    p.poly([(265, 150), (320, 40), (395, 140)], dark, OL, 5)              # aileron
    p.poly(rot_ell(62, 178, 58, 22, -35), dark, OL, 5)                    # queue
    p.poly(rot_ell(62, 248, 58, 22, 35), dark, OL, 5)
    _two_pass(p, [
        ("stroke", ([(92, 213), (160, 214), (240, 216)], 36, 96), body),
        ("poly", (rot_ell(340, 222, 232, 100, -4),), body),
        ("ell", (500, 196, 122, 96), body),
        ("ell", (592, 226, 62, 30), body),
    ])
    p.ell(400, 270, 170, 38, belly)
    p.ell(585, 240, 52, 13, belly)
    p.poly(rot_ell(385, 300, 62, 22, 35), dark, OL, 4)                    # nageoire
    p.ell(472, 110, 15, 6, dark)                                          # évent
    eye(p, 522, 182, 21, look=(3, 0), closed=blink)
    cheek(p, 548, 218, 14)
    art.mouth(p, 588, 238, 17, mouth_state, "#2c4a66")
    return p.done()


OCT_COLS = [("#b197fc", "#845ef7", "#e5dbff"), ("#ffa94d", "#f76707", "#ffe8cc"),
            ("#69db7c", "#2f9e44", "#d3f9d8"), ("#f3d9a4", "#c9a36a", "#fff9db"), ("#ff8787", "#e03131", "#ffe3e3")]


@lru_cache(None)
def poulpe(blink=False, mouth_state="smile", col=0):
    """Octave le poulpe (vu de face, huit bras recourbés). col change sa couleur (camouflage)."""
    main, dark, light = OCT_COLS[col]
    p = Pen(620, 640)
    for layer in (0, 1):
        for i in range(layer, 8, 2):
            x0 = 177 + i * 38
            d = (i - 3.5) / 3.5
            ex, ey = 310 + d * 270, 610 - abs(d) * 110
            pts = bezier((x0, 380), (x0 + d * 30, 500), (ex - d * 40, ey + 30), (ex, ey), 30)
            curl = [(ex + d * 26 * (1 - math.cos(a)) * (1 if d >= 0 else 1), ey - 26 * math.sin(a))
                    for a in [k * 0.35 for k in range(1, 9)]]
            col_ = dark if layer == 0 else main
            p.stroke(pts + curl, col_, 48, 14, OL, 4)
            if layer == 1:
                for k in (8, 14, 20, 25):
                    sx_, sy_ = pts[k]
                    p.circ(sx_ + 4, sy_ + 10, 7, light, OL, 2)
    p.ell(310, 235, 175, 185, main, OL, 6)
    p.ell(245, 140, 42, 22, (255, 255, 255, 110))
    for x, y, r in ((390, 140, 15), (430, 205, 10), (205, 205, 11), (350, 95, 9)):
        p.circ(x, y, r, dark)
    eye(p, 252, 268, 27, closed=blink)
    eye(p, 368, 268, 27, closed=blink)
    cheek(p, 205, 320, 17)
    cheek(p, 415, 320, 17)
    art.mouth(p, 310, 330, 21, mouth_state)
    return p.done()


@lru_cache(None)
def hippocampe(blink=False, mouth_state="smile"):
    """Hippolyte l'hippocampe (tourné vers la gauche, queue enroulée)."""
    p = Pen(380, 640)
    body, dark, belly = "#ffc94d", "#f08c00", "#fff3bf"
    # queue enroulée
    tail = [(200, 420), (198, 470), (192, 520)]
    cx, cy = 232, 548
    for k in range(0, 26):
        a = math.radians(180 + k * 13)
        r = 40 - k * 1.1
        tail.append((cx + r * math.cos(a), cy - r * math.sin(a)))
    p.stroke(tail, body, 60, 12, OL, 5)
    # nageoire dorsale
    p.poly([(262, 262), (334, 282), (338, 340), (266, 356)], "#ffe066", OL, 4)
    for y in (290, 312, 334):
        p.line([(272, y - 5), (330, y)], "#f59f00", 3)
    # crête
    for x, y in ((190, 85), (222, 78), (252, 92)):
        p.poly([(x - 14, y + 12), (x, y - 26), (x + 14, y + 12)], dark, OL, 4)
    _two_pass(p, [
        ("ell", (205, 322, 92, 122), body),
        ("stroke", ([(222, 175), (212, 215), (205, 250)], 76, 76), body),
        ("ell", (218, 140, 80, 66), body),
        ("stroke", ([(158, 150), (110, 158), (68, 166)], 38, 30), body),
    ])
    p.ell(182, 342, 56, 88, belly)
    for y in (280, 312, 344, 376, 408):
        p.arc(182, y, 50, 14, 20, 160, dark, 3)
    eye(p, 228, 128, 21, look=(-3, 0), closed=blink)
    cheek(p, 252, 168, 13)
    art.mouth(p, 76, 168, 12, mouth_state)
    return p.done()


@lru_cache(None)
def etoile_mer(blink=False, mouth_state="smile"):
    """Astrée l'étoile de mer (corail, petits yeux rouges au bout des bras)."""
    p = Pen(540, 520)
    cx, cy = 270, 278

    def shape(Ro, Ri):
        pts = []
        for k in range(200):
            th = 2 * math.pi * k / 200
            r = Ri + (Ro - Ri) * ((1 + math.cos(5 * (th + math.pi / 2))) / 2) ** 1.6
            pts.append((cx + r * math.cos(th), cy + r * math.sin(th)))
        return pts

    p.poly(shape(245, 108), "#ff8787", OL, 6)
    p.poly(shape(205, 92), "#ffa8a8")
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        for rr, sz in ((120, 9), (160, 8), (195, 7)):
            p.circ(cx + rr * math.cos(a), cy + rr * math.sin(a), sz, "#fff0f6")
        p.circ(cx + 228 * math.cos(a), cy + 228 * math.sin(a), 9, "#e03131", OL, 2)
    eye(p, cx - 36, cy - 14, 22, closed=blink)
    eye(p, cx + 36, cy - 14, 22, closed=blink)
    cheek(p, cx - 66, cy + 22, 14)
    cheek(p, cx + 66, cy + 22, 14)
    art.mouth(p, cx, cy + 32, 18, mouth_state)
    return p.done()


@lru_cache(None)
def baleine(blink=False, mouth_state="smile"):
    """Bleuette la baleine bleue (de profil, tournée vers la droite)."""
    p = Pen(1040, 440)
    body, dark, belly = "#6b8fd0", "#4565a8", "#c9d9f5"
    p.poly([(290, 156), (345, 62), (392, 150)], dark, OL, 5)           # petit aileron
    p.poly(rot_ell(72, 168, 72, 26, -35), dark, OL, 5)                    # queue
    p.poly(rot_ell(72, 258, 72, 26, 35), dark, OL, 5)
    _two_pass(p, [
        ("stroke", ([(115, 213), (220, 214), (340, 216)], 46, 140), body),
        ("poly", (rot_ell(565, 222, 400, 136, -2),), body),
        ("ell", (820, 218, 200, 122), body),
    ], 6)
    p.ell(720, 300, 250, 46, belly)
    for y in (292, 307, 322):
        p.line([(600, y), (905, y - 12)], "#8fa9d9", 4)
    rnd = random.Random(3)
    for _ in range(14):
        p.ell(rnd.uniform(330, 760), rnd.uniform(140, 230), rnd.uniform(8, 16), rnd.uniform(5, 9), "#8aa7dd")
    p.poly(rot_ell(645, 322, 88, 28, 30), dark, OL, 5)                    # nageoire
    p.ell(822, 102, 17, 6, dark)                                          # évent
    eye(p, 862, 192, 23, look=(3, 0), closed=blink)
    cheek(p, 890, 232, 16)
    art.mouth(p, 955, 248, 24, mouth_state, "#25386b")
    return p.done()


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


OCT = {"c": 0}   # couleur actuelle d'Octave (changée par les effets de scène)

BULLE, FIFOU, HIPPO, ASTREE, NACRE, BLEUETTE = map(F_, (bulle, dauphin, hippocampe, etoile_mer, tortue, baleine))
OCTAVE = lambda b=False, m="smile": poulpe(b, m, OCT["c"])

CAST = {
    "bulle": dict(fn=BULLE, voice="aigu", name="Bulle le poisson", tag="#f76707"),
    "fifou": dict(fn=FIFOU, voice=(0.98, 1.2), name="Fifou le dauphin", tag="#1c7ed6"),
    "octave": dict(fn=OCTAVE, voice="moyen", name="Octave le poulpe", tag="#7048e8"),
    "hippo": dict(fn=HIPPO, voice="tres_aigu", name="Hippolyte l'hippocampe", tag="#f08c00"),
    "astree": dict(fn=ASTREE, voice="doux", name="Astrée l'étoile de mer", tag="#e64980"),
    "nacre": dict(fn=NACRE, voice="lent", name="Nacre la tortue de mer", tag="#2b8a3e"),
    "bleuette": dict(fn=BLEUETTE, voice="grave", name="Bleuette la baleine bleue", tag="#364fc7"),
}


def who(key, **k):
    d = dict(CAST[key])
    d.update(k)
    return d


# ================================================================ petits objets
@lru_cache(None)
def _bubble(r):
    p = Pen(2 * r + 6, 2 * r + 6, 2)
    p.circ(r + 3, r + 3, r, (255, 255, 255, 60), (255, 255, 255, 210), 2)
    p.circ(r * 0.7 + 3, r * 0.7 + 3, r * 0.25, (255, 255, 255, 200))
    return p.done()


@lru_cache(None)
def small_fish(col):
    p = Pen(90, 50, 2)
    p.poly([(18, 25), (2, 8), (2, 42)], col)
    p.ell(48, 25, 34, 17, col)
    p.circ(66, 21, 4, "#1f1f2e")
    return p.done()


@lru_cache(None)
def krill(size=56):
    p = Pen(120, 80)
    p.stroke(bezier((20, 30), (40, 70), (85, 70), (100, 35)), "#ff8fa3", 26, 10, OL, 3)
    for x in (45, 60, 75):
        p.line([(x, 58), (x - 4, 74)], "#ff6b81", 3)
    p.line([(100, 35), (115, 12)], "#ff6b81", 3)
    p.circ(92, 40, 4, "#1f1f2e")
    return p.done().resize((size, int(size * 2 / 3)), Image.LANCZOS)


@lru_cache(None)
def jelly(col, size=150):
    """Petite méduse lumineuse (sans visage)."""
    p = Pen(200, 260, 2)
    r, g, b = art.hexc(col)[:3]
    p.circ(100, 90, 95, (r, g, b, 50))
    for k, x in enumerate((60, 85, 115, 140)):
        p.stroke([(x, 100), (x - 10, 150), (x + 8, 195), (x - 6, 240)], (r, g, b, 200), 8, 3)
    p.d.chord([30 * p.k, 30 * p.k, 170 * p.k, 170 * p.k], 180, 360, fill=(r, g, b, 230))
    p.ell(100, 100, 70, 10, (r, g, b, 255))
    p.ell(75, 70, 20, 10, (255, 255, 255, 140))
    return p.done().resize((size, int(size * 1.3)), Image.LANCZOS)


@lru_cache(None)
def glow_dot(col, r=14):
    p = Pen(4 * r, 4 * r, 2)
    cr, cg, cb = art.hexc(col)[:3]
    p.circ(2 * r, 2 * r, 2 * r - 1, (cr, cg, cb, 50))
    p.circ(2 * r, 2 * r, r, (cr, cg, cb, 255))
    return p.done()


@lru_cache(None)
def depth_compare():
    """La plus haute montagne tiendrait dans la fosse la plus profonde."""
    p = Pen(1000, 820)
    sea = 260
    p.rect(0, 0, 1000, sea, 0, (191, 233, 255, 255))
    p.rect(0, sea, 1000, 820, 0, "#1c6fb8")
    # montagne posée sur une île
    p.poly([(60, sea), (210, sea - 230), (360, sea)], "#adb5bd", OL, 5)
    p.poly([(170, sea - 172), (210, sea - 230), (250, sea - 172), (230, sea - 160), (210, sea - 175), (190, sea - 160)],
           "#ffffff", OL, 3)
    p.text((440, sea - 140), "8,8 km", FONT, 46, "#3a2e2a")
    # vague de surface
    for x in range(0, 1000, 80):
        p.arc(x + 40, sea, 40, 10, 200, 340, "#ffffff", 4)
    # fond marin avec la fosse
    p.poly([(0, 520), (480, 520), (600, 790), (700, 790), (820, 520), (1000, 520), (1000, 820), (0, 820)],
           "#0b2f5c", OL, 4)
    # flèche de profondeur
    p.line([(900, sea + 10), (900, 780)], "#ffd43b", 8)
    p.poly([(885, 770), (915, 770), (900, 800)], "#ffd43b")
    p.text((900, 470), "11 km", FONT, 46, "#ffd43b", stroke=3, sfill="#1c3a6b")
    # montagne fantôme dans la fosse (pointillés)
    for k in range(9):
        y0 = 560 + k * 26
        p.line([(650 - 40 - k * 10, y0), (650 - 40 - k * 10 - 6, y0 + 12)], (255, 255, 255, 170), 4)
        p.line([(650 + 40 + k * 10, y0), (650 + 40 + k * 10 + 6, y0 + 12)], (255, 255, 255, 170), 4)
    return p.done()


# ================================================================ effets
def bubbles_fx(F, S, t, n=14, seed=5, x0=0, x1=W):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(x0, x1)
        sp = rnd.uniform(40, 90)
        y = H + 40 - ((t * sp + rnd.uniform(0, H)) % (H + 80))
        if y < 170:
            continue
        F.put(_bubble(int(rnd.uniform(7, 16))), x + 12 * math.sin(t * 1.3 + i), y)


def fish_school(F, t, y=300, n=6, col="#ffd43b", speed=90, seed=0, direction=1):
    span = W + 600
    base = (t * speed + seed * 400) % span - 300
    for i in range(n):
        x = base - (i % 3) * 70 - (i // 3) * 40
        yy = y + (i % 3) * 40 + 8 * math.sin(t * 3 + i)
        if direction < 0:
            x = W - x
        F.put(small_fish(col), x, yy, flip=direction < 0)


def reef_fx(F, S, t):
    fish_school(F, t, 230, 6, "#ffd43b", 80, 1)
    fish_school(F, t, 400, 5, "#ff8787", 60, 2, -1)
    bubbles_fx(F, S, t)


def open_fx(F, S, t):
    fish_school(F, t, 175, 7, "#a5d8ff", 70, 3, -1)
    bubbles_fx(F, S, t, 10, 9)


def intro_fx(F, S, t):
    reef_fx(F, S, t)
    for i, (fn, x, sc, fl) in enumerate(((BULLE, 920, 0.75, True), (OCTAVE, 1240, 0.42, False),
                                         (ASTREE, 1530, 0.42, False), (HIPPO, 1790, 0.42, False))):
        t0 = 1.4 + i * 0.4
        if t < t0:
            continue
        k = back_out(prog(t, t0, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, H - 25 - hop + (1 - k) * 320, sc, rot=rot, flip=fl, anchor="b",
              sx=sx, sy=sy)


def pop(F, sp, x, y, t, t0, sc=1.0, rot=0.0, anchor="c", alpha=1.0):
    if t < t0:
        return False
    k = back_out(prog(t, t0, 0.5), 2.2)
    F.put(sp, x, y, sc=max(0.05, k * sc), rot=rot, anchor=anchor, alpha=alpha)
    return True


# ================================================================ scènes
s_intro = intro2("Les animaux de l'océan", [
    "Sais-tu quel est le plus gros animal du monde ? Il est plus long que deux autobus… et il vit dans l'océan !",
    "Coucou, c'est Mini ! Aujourd'hui, j'enfile mon masque de plongée, et on part explorer les animaux de l'océan !",
    "Tu vas rencontrer des amis incroyables… et ils vont te parler eux-mêmes ! À la fin, un petit quiz t'attend. Plouf, on plonge !",
], lambda: bg_reef(0), title_cue=1, extras=intro_fx, title_ol="#1864ab")


# ---- 1. l'océan, c'est immense
def ocean_actor(world, S, t, shift):
    t2 = S.cue(2) - 0.4
    k_out = ease_in_out(prog(t, t2, 0.6)) if t > t2 else 0
    if k_out < 1:
        sx, sy, rot, hop = dance_params(S, t, 0.3)
        world.put(art.earth(480), 640 - k_out * 1200, 560 - hop * 0.3, rot=rot * 0.3)
        if t > S.cue(0) + 2.5:
            pop(world, label("7 parts sur 10 : de l'eau !", 50, "#1c7ed6"), 640 - k_out * 1200, 880, t, S.cue(0) + 2.5)
    if t > t2:
        k = back_out(prog(t, t2 + 0.2, 0.7), 1.8)
        world.put(depth_compare(), 620, 600 + (1 - k) * 800, sc=0.95)


e_ocean = topic2("L'OCÉAN, C'EST IMMENSE !", [
    "D'abord, regarde notre planète, la Terre. Tout ce bleu, c'est de l'eau ! Si tu coupes la Terre en dix parts, l'océan en recouvre environ sept.",
    "L'eau de l'océan est salée. On ne la boit pas… mais on flotte plus facilement dedans !",
    "Et l'océan est très, très profond. À l'endroit le plus profond, il y a environ onze kilomètres d'eau !",
    "La plus haute montagne du monde pourrait s'y cacher tout entière, et il resterait encore de l'eau au-dessus !",
], lambda: bg_open(), ocean_actor, lab_bg="#1c7ed6", chips_x=1500, chips_y0=330,
    chip_items=[(1, "De l'eau salée", "#0ca678"), (2, "Jusqu'à 11 km de fond", "#364fc7")],
    extras=open_fx)


# ---- 2. Bulle le poisson
d_bulle = talk2("BULLE LE POISSON", [
    ("bulle", "Bloup bloup ! Bonjour ! Je suis Bulle, le petit poisson. Bienvenue dans mon récif de corail !"),
    ("mini", "Bonjour Bulle ! Dis-moi, comment tu fais pour respirer sous l'eau ?"),
    ("bulle", "Grâce à mes branchies ! Ce sont des petites fentes, sur les côtés de ma tête. Elles attrapent l'oxygène qui est caché dans l'eau."),
    ("bulle", "Pour nager, j'agite ma queue et mes nageoires. Et mon corps est couvert d'écailles, comme des petites tuiles brillantes."),
    ("mini", "Et le corail, tout autour de toi, c'est une plante ?"),
    ("bulle", "Non ! Le corail, ce sont des milliers de tout petits animaux, serrés les uns contre les autres. Ils construisent des maisons pour plein de poissons !"),
], lambda: bg_reef(0), {"bulle": who("bulle", x=620, y=800, sc=1.5)}, extras=reef_fx, lab_bg="#f76707",
    chips_x=1420, chips_y0=330,
    chip_items=[(2, "Des branchies", "#f76707"), (3, "Nageoires + écailles", "#1c7ed6"),
                (5, "Le corail : un animal !", "#e64980")])


# ---- 3. Fifou le dauphin
d_fifou = talk2("FIFOU LE DAUPHIN", [
    ("fifou", "Hiii hiii ! Salut ! Moi, c'est Fifou, le dauphin ! Tu veux faire la course ?"),
    ("mini", "Bonjour Fifou ! Toi aussi, tu es un poisson, comme Bulle ?"),
    ("fifou", "Pas du tout ! Je suis un mammifère, comme toi ! Je respire de l'air, alors je remonte souvent à la surface."),
    ("fifou", "Je respire par ce petit trou, sur le dessus de ma tête. C'est mon évent : c'est un peu mon nez !"),
    ("bulle", "Moi, je n'ai pas besoin de remonter. Je reste dans l'eau, tranquille !"),
    ("fifou", "Et chaque dauphin a son sifflement à lui, un peu comme un prénom ! Mes amis m'appellent comme ça : fiouuu-ii !"),
    ("mini", "Mais alors, comment tu dors, si tu dois remonter pour respirer ?"),
    ("fifou", "Je dors avec une moitié de mon cerveau à la fois ! L'autre moitié reste un peu réveillée, pour penser à respirer."),
], lambda: bg_open(), {
    "fifou": who("fifou", x=530, y=760, sc=1.0),
    "bulle": who("bulle", x=170, y=1010, sc=0.7, enter=("c4", -300, 1.4)),
}, extras=open_fx, lab_bg="#1c7ed6", chips_x=1440, chips_y0=330,
    chip_items=[(2, "Un mammifère", "#1c7ed6"), (3, "L'évent = son nez", "#0ca678"),
                (5, "Un sifflement-prénom", "#f08c00")],
    fact=(7, "Le dauphin dort avec une moitié de son cerveau à la fois : l'autre moitié veille pour remonter respirer !"),
    fact_cx=1380)


# ---- 4. Octave le poulpe
def octave_fx(F, S, t):
    reef_fx(F, S, t)
    t0 = S.cue(5) + 1.0
    if t < t0:
        OCT["c"] = 0
    else:
        seq = [1, 2, 3, 4, 0]
        OCT["c"] = seq[min(len(seq) - 1, int((t - t0) / 0.9))]


d_octave = talk2("OCTAVE LE POULPE", [
    ("octave", "Bonjour, bonjour ! Je suis Octave, le poulpe. Compte mes bras avec moi : un, deux, trois, quatre, cinq, six, sept, huit !"),
    ("mini", "Huit bras ! Et ces petits ronds, en dessous, ils servent à quoi ?"),
    ("octave", "Ce sont mes ventouses ! Elles collent aux rochers… et elles m'aident même à toucher et à goûter !"),
    ("octave", "Et j'ai un secret : j'ai trois cœurs ! Et mon sang n'est pas rouge, comme le tien… il est bleu !"),
    ("mini", "Trois cœurs et du sang bleu ? C'est incroyable !"),
    ("octave", "Et regarde bien… je peux changer de couleur en un clin d'œil ! Orange, vert, couleur sable… Hop, je me cache !"),
], lambda: bg_reef(1), {"octave": who("octave", x=600, y=1000, sc=0.85)}, extras=octave_fx, lab_bg="#7048e8",
    chips_x=1420, chips_y0=330,
    chip_items=[(0, "8 bras", "#7048e8"), (2, "Ventouses qui goûtent", "#e64980"), (3, "3 cœurs, sang bleu", "#1c7ed6")])


# ---- 5. Hippolyte l'hippocampe
def hippo_fx(F, S, t):
    reef_fx(F, S, t)
    t0 = S.cue(5) + 0.6
    if t < t0:
        return
    rnd = random.Random(7)
    for i in range(9):
        ti = t0 + i * 0.25
        if t < ti:
            continue
        u = t - ti
        x = 600 + rnd.uniform(40, 520) * min(1, u / 3) + 10 * math.sin(u * 2 + i)
        y = 700 - rnd.uniform(80, 360) * min(1, u / 3)
        F.put(HIPPO(False, "smile"), x, y, sc=0.13, rot=8 * math.sin(u * 3 + i))


d_hippo = talk2("HIPPOLYTE L'HIPPOCAMPE", [
    ("hippo", "Coucou ! Je suis Hippolyte, l'hippocampe. Regarde ma tête : on dirait un petit cheval !"),
    ("mini", "C'est vrai ! C'est pour ça qu'on t'appelle aussi le cheval de mer !"),
    ("hippo", "Je suis un poisson, mais je nage tout droit, debout ! Et avec ma queue, je m'accroche aux algues pour ne pas partir avec le courant."),
    ("hippo", "Et chez les hippocampes, c'est le papa qui porte les bébés ! Les œufs grandissent dans une poche, sur mon ventre."),
    ("mini", "C'est le papa ? Waouh !"),
    ("hippo", "Et un jour, des dizaines de bébés hippocampes sortent de ma poche ! Coucou, les petits !"),
    ("mini", "Et accroche-toi bien, toi aussi : tout à l'heure, tu vas rencontrer le plus gros animal du monde… puis ce sera le quiz !"),
], lambda: bg_reef(0), {"hippo": who("hippo", x=560, y=1000, sc=1.0)}, extras=hippo_fx, lab_bg="#f08c00",
    chips_x=1460, chips_y0=330,
    chip_items=[(2, "Il nage debout", "#f08c00"), (3, "Le papa porte les bébés", "#1c7ed6")])


# ---- 6. Astrée l'étoile de mer
d_astree = talk2("ASTRÉE L'ÉTOILE DE MER", [
    ("mini", "Oh ! Regarde, là, sur le sable ! Une étoile… comme moi ?"),
    ("astree", "Bonjour, ma cousine ! Je suis Astrée, l'étoile de mer. Mais moi, je vis au fond de l'eau, pas dans le ciel !"),
    ("astree", "Attention : je ne suis pas un poisson ! Je n'ai pas de nageoires. Je me déplace avec des centaines de tout petits pieds, cachés sous mes bras."),
    ("mini", "Et ces petits points rouges, au bout de tes bras ?"),
    ("astree", "Ce sont mes yeux ! J'ai un petit œil au bout de chaque bras. Je ne vois pas très bien, mais je vois la lumière et l'ombre."),
    ("astree", "Et si je perds un bras, pas de panique : un nouveau bras repousse, tout doucement !"),
], lambda: bg_reef(2), {"astree": who("astree", x=640, y=1010, sc=0.95)}, extras=reef_fx, lab_bg="#e64980",
    chips_x=1420, chips_y0=330,
    chip_items=[(2, "Pas un poisson !", "#e64980"), (4, "1 œil par bras", "#e03131"), (5, "Un bras qui repousse", "#0ca678")])


# ---- 7. Nacre la tortue de mer
d_nacre = talk2("NACRE LA TORTUE DE MER", [
    ("nacre", "Bonjour… les enfants… C'est moi, Nacre… la tortue de mer. On s'est déjà vus, à l'atelier des aimants !"),
    ("mini", "Bonjour Nacre ! Dis-moi, tu peux rentrer ta tête dans ta carapace ?"),
    ("nacre", "Non ! Les tortues de mer ne peuvent pas cacher leur tête, ni leurs nageoires. Mais ma carapace me protège quand même."),
    ("nacre", "Et comme Fifou… je respire de l'air. Alors je remonte à la surface… pour prendre une grande inspiration !"),
    ("nacre", "Certaines tortues mangent des méduses. Mais un sac en plastique, dans l'eau… ressemble beaucoup à une méduse !"),
    ("mini", "Alors, avec les grands, on ne laisse jamais de déchets sur la plage. L'océan, on le protège !"),
], lambda: bg_open(), {"nacre": who("nacre", x=600, y=980, sc=0.85)}, extras=open_fx, lab_bg="#2b8a3e",
    chips_x=1420, chips_y0=330,
    chip_items=[(2, "Pas de tête cachée", "#2b8a3e"), (3, "Elle respire de l'air", "#1c7ed6"),
                (5, "On protège l'océan !", "#f08c00")])


# ---- 8. les profondeurs
JELLY = [(260, 380, "#74c0fc"), (520, 620, "#b197fc"), (860, 330, "#63e6be"), (1060, 700, "#ffd43b"),
         (380, 820, "#ff8fab")]


def deep_actor(world, S, t, shift):
    rnd = random.Random(2)
    t_on = S.cue(2) - 0.2
    if t > t_on:
        for i in range(26):
            ti = t_on + i * 0.12
            if t < ti:
                continue
            x, y = rnd.uniform(120, 1150), rnd.uniform(220, 960)
            col = ("#74c0fc", "#63e6be", "#ffd43b", "#b197fc")[i % 4]
            a = clamp(prog(t, ti, 0.4)) * (0.55 + 0.45 * math.sin(t * 2.5 + i))
            world.put(glow_dot(col, 9), x - 420 * shift, y + 6 * math.sin(t + i), alpha=a)
        for i, (x, y, col) in enumerate(JELLY):
            ti = t_on + 0.6 + i * 0.5
            if t < ti:
                continue
            a = clamp(prog(t, ti, 0.6)) * (0.75 + 0.25 * math.sin(t * 2 + i))
            world.put(jelly(col, 140), x - 420 * shift, y - 18 * math.sin(t * 1.2 + i), alpha=a,
                      sx=1 + 0.05 * math.sin(t * 3 + i), sy=1 - 0.05 * math.sin(t * 3 + i))
    # Mini descend avec une petite lampe : rond de lumière qui s'affaiblit
    if t < t_on:
        k = clamp(prog(t, 0.5, max(0.6, S.cue(1))))
        world.put(glow_dot("#bfe9ff", 120), 640, 560, alpha=0.5 * (1 - k))


e_deep = topic2("TOUT AU FOND", [
    "Maintenant, on descend… tout en bas, très loin de la surface. Plus on descend, plus il fait sombre.",
    "Tout au fond, la lumière du Soleil n'arrive plus du tout. Il fait nuit noire, tout le temps !",
    "Mais regarde ! Des petites lumières s'allument… Beaucoup d'animaux de l'océan fabriquent leur propre lumière !",
    "Certaines méduses brillent en bleu ou en vert, et de tout petits animaux clignotent comme des guirlandes. Ça s'appelle la bioluminescence !",
    "Ces lumières les aident à se trouver entre amis, ou à se cacher. C'est beau, non ?",
], bg_deep, deep_actor, lab_bg="#364fc7", chips_x=1460, chips_y0=330,
    chip_items=[(1, "Nuit noire", "#364fc7"), (2, "Des animaux qui brillent", "#0ca678")],
    fact=(3, "Bioluminescence : c'est quand un animal fabrique sa propre lumière, comme une luciole… mais sous l'eau !"),
    fact_cx=1300)


# ---- 9. Bleuette la baleine bleue
WX, WY, WS = 640, 880, 0.95


def whale_fx(F, S, t):
    open_fx(F, S, t)
    # petit nuage de krill devant la bouche
    t_k = S.cue(3) - 0.2
    if t_k < t < S.cue(5):
        rnd = random.Random(4)
        a = clamp(prog(t, t_k, 0.5)) * clamp((S.cue(5) - t) / 0.6)
        for i in range(12):
            x = 1180 + rnd.uniform(-50, 60) + 14 * math.sin(t * 2 + i)
            y = 600 + rnd.uniform(-40, 160) + 10 * math.cos(t * 2.4 + i)
            F.put(krill(50), x, y, alpha=a, rot=15 * math.sin(t * 3 + i))
    # le souffle de la baleine
    t_s = S.cue(5) + 1.6
    if t > t_s:
        u = t - t_s
        bx, by = WX + (822 - 520) * WS, WY - (440 - 102) * WS
        rnd = random.Random(6)
        for i in range(36):
            d = u - i * 0.03
            if d <= 0 or d > 2.2:
                continue
            vx = rnd.uniform(-70, 70)
            vy = rnd.uniform(420, 560)
            x = bx + vx * d
            y = by - vy * d + 180 * d * d
            F.put(_bubble(int(rnd.uniform(9, 18))), x, y, alpha=clamp(1.6 - d * 0.7))


d_whale = talk2("BLEUETTE LA BALEINE BLEUE", [
    ("mini", "Et maintenant… la surprise promise ! Regarde qui arrive, tout doucement…"),
    ("bleuette", "Bonjour, les petits ! Je suis Bleuette, la baleine bleue. Je suis le plus gros animal du monde !"),
    ("bleuette", "Je peux mesurer jusqu'à trente mètres de long. C'est plus long que deux autobus, mis bout à bout !"),
    ("mini", "Et tu manges quoi, pour devenir aussi grande ?"),
    ("bleuette", "Des tout petits animaux qui ressemblent à des crevettes : le krill ! Certains jours, j'en avale environ quatre tonnes !"),
    ("bleuette", "Et comme Fifou, je suis un mammifère. Quand je remonte respirer, je souffle très haut… Pfffouuu !"),
], lambda: bg_open(), {"bleuette": who("bleuette", x=WX, y=WY, sc=WS, enter=("c1", 2700, 2.4))},
    extras=whale_fx, lab_bg="#364fc7", chips_x=1500, chips_y0=300,
    chip_items=[(2, "Jusqu'à 30 m de long", "#364fc7"), (4, "4 t de krill par jour", "#e64980")])


# ---- 10. récap
d_recap = talk2("RÉCAPITULONS !", [
    ("mini", "Récapitulons avec tous nos amis de l'océan !"),
    ("bulle", "Les poissons respirent sous l'eau, avec leurs branchies !"),
    ("fifou", "Le dauphin est un mammifère : il respire de l'air par son évent !"),
    ("octave", "Le poulpe a huit bras, trois cœurs et du sang bleu !"),
    ("hippo", "Chez les hippocampes, c'est le papa qui porte les bébés !"),
    ("astree", "L'étoile de mer a un petit œil au bout de chaque bras !"),
    ("nacre", "Et on garde… l'océan… bien propre !"),
    ("bleuette", "Et la baleine bleue est le plus gros animal du monde !"),
    ("mini", "Bravo ! Et maintenant… place au quiz !"),
], lambda: bg_reef(1), {
    "bleuette": who("bleuette", x=960, y=520, sc=0.42),
    "bulle": who("bulle", x=200, y=1000, sc=0.85),
    "fifou": who("fifou", x=500, y=1000, sc=0.42),
    "octave": who("octave", x=800, y=1010, sc=0.4),
    "hippo": who("hippo", x=1090, y=1010, sc=0.42),
    "astree": who("astree", x=1390, y=1010, sc=0.42),
    "nacre": who("nacre", x=1710, y=1010, sc=0.4, flip=True),
}, extras=reef_fx, lab_bg="#e8590c", mini_pos=(W - 150, 190))


q1 = quiz2(1, "Combien de bras a le poulpe ?", ["6 bras", "8 bras", "10 bras"], 1, [
    "Question numéro un ! Combien de bras a le poulpe ? Six, huit, ou dix ?",
    "Huit bras ! Comme Octave, qui les a comptés avec toi.",
])
q2 = quiz2(2, "Chez l'hippocampe, qui porte les bébés ?", ["Le papa", "La maman", "La baleine"], 0, [
    "Question numéro deux ! Chez les hippocampes, qui porte les bébés ? Le papa, la maman, ou la baleine ?",
    "Le papa ! Les œufs grandissent dans la poche de son ventre.",
])
q3 = quiz2(3, "Quel est le plus gros animal du monde ?", ["Le dauphin", "Le poulpe", "La baleine bleue"], 2, [
    "Dernière question ! Quel est le plus gros animal du monde ? Le dauphin, le poulpe, ou la baleine bleue ?",
    "La baleine bleue ! Bleuette peut mesurer jusqu'à trente mètres.",
])

s_out = outro2([
    "Bravo, petit explorateur des mers ! Tu connais maintenant plein de secrets de l'océan.",
    "La prochaine fois que tu vois la mer, pense à Bulle, Fifou, Octave, Hippolyte, Astrée, Nacre et Bleuette… et garde la plage bien propre !",
    "On se retrouve très bientôt sur MiniWonder pour une nouvelle exploration !",
], lambda: bg_reef(0), parade=[(lambda b: bulle(b), 0.8), (lambda b: dauphin(b), 0.42), (lambda b: poulpe(b), 0.42),
                               (lambda b: etoile_mer(b), 0.45), (lambda b: hippocampe(b), 0.5)])

SCENES = [s_intro, e_ocean, d_bulle, d_fifou, d_octave, d_hippo, d_astree, d_nacre, e_deep, d_whale, d_recap,
          q1, q2, q3, s_out]

STYLE = 2  # len(published.videos) % 4
NAME = "MiniWonder_07_Les_animaux_de_l_ocean"
OUT = "/home/claude/mw/out/ocean"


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
