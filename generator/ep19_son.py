"""Épisode 19 (experience) : Le son, comment on entend ?
Sablo le fennec (nouveau, aux oreilles géantes) accompagne Mini ; Ella l'éléphante, Zigzag la chauve-souris
et Fifou le dauphin reviennent. Trois expériences sans danger : le riz qui danse, l'élastique qui chante,
les bouteilles musicales."""
import math, random, os, sys
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep13_foret import chauve_souris
from ep07_ocean import dauphin, bg_open
from ep18_animaux_nuit import bg_grotte, stars_fx, _echo
from ep17_fusees import bg_orbite

OL = "#3a2e2a"
NOTE_COLS = ["#ff6b6b", "#ff922b", "#fcc419", "#51cf66", "#339af0", "#845ef7"]
STATE = {"flap": 0}


# ================================================================ nouveau personnage
@lru_cache(None)
def fennec(blink=False, mouth_state="smile"):
    """Sablo le fennec : petit renard du désert couleur sable, oreilles immenses, queue touffue au bout noir."""
    p = Pen(560, 680)
    fur, fur_d, cream = "#f2c98a", "#d9a15c", "#fff4e0"
    cx = 280
    # queue touffue enroulée sur le côté
    p.stroke(bezier((360, 600), (500, 620), (540, 520), (470, 440), 30), fur, 60, 44, OL, 4)
    p.ell(470, 440, 40, 34, "#3a2e2a")
    # corps assis
    p.ell(cx, 520, 118, 135, fur, OL, 5)
    p.ell(cx, 545, 70, 100, cream)
    # pattes avant
    for s in (-1, 1):
        p.rect(cx + s * 50 - 24, 540, cx + s * 50 + 24, 650, 20, fur, OL, 4)
        p.ell(cx + s * 50, 650, 30, 16, cream, OL, 3)
    # oreilles géantes
    for s in (-1, 1):
        base_in, base_out = (cx + s * 40, 250), (cx + s * 130, 290)
        tip = (cx + s * 215, 20)
        p.poly([base_in, tip, base_out], fur, OL, 5)
        p.poly([(cx + s * 62, 255), (cx + s * 195, 60), (cx + s * 118, 278)], "#f7a8b8")
        p.line([(cx + s * 95, 230), (cx + s * 170, 110)], (255, 255, 255, 150), 6)
    # tête
    p.ell(cx, 300, 125, 100, fur, OL, 5)
    p.ell(cx, 345, 82, 55, cream)
    for s in (-1, 1):
        p.ell(cx + s * 50, 290, 30, 34, "#ffffff")
        eye(p, cx + s * 50, 292, 22, closed=blink)
        cheek(p, cx + s * 88, 335, 14)
    p.ell(cx, 330, 16, 11, OL)
    p.circ(cx - 5, 326, 4, (255, 255, 255, 200))
    art.mouth(p, cx, 358, 18, mouth_state)
    return p.done()


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


def ZIG(b=False, m="smile"):
    return chauve_souris(b, m, STATE["flap"])


SABLO, ELLA, FIFOU = F_(fennec), F_(art.elephant), F_(dauphin)

CAST = {
    "sablo": dict(fn=SABLO, voice=(0.98, 1.2), name="Sablo le fennec", tag="#e8590c"),
    "ella": dict(fn=ELLA, voice="doux", name="Ella l'éléphante", tag="#845ef7"),
    "zig": dict(fn=ZIG, voice="tres_aigu", name="Zigzag la chauve-souris", tag="#7048e8"),
    "fifou": dict(fn=FIFOU, voice=(0.98, 1.2), name="Fifou le dauphin", tag="#1c7ed6"),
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


# ================================================================ objets
@lru_cache(None)
def note(col="#845ef7", size=70):
    """Une petite note de musique."""
    p = Pen(80, 110, 2)
    p.ell(26, 88, 22, 16, col, OL, 3)
    p.rect(42, 10, 50, 88, 2, col, OL, 2)
    p.poly([(46, 10), (76, 26), (76, 46), (46, 30)], col, OL, 2)
    return p.done().resize((int(size * 80 / 110), size), Image.LANCZOS)


@lru_cache(None)
def ring(r, col="#ffffff", a=230, w=8):
    p = Pen(r * 2 + 20, r * 2 + 20, 2)
    c = art.hexc(col)
    p.arc(r + 10, r + 10, r, r, 0, 360, (c[0], c[1], c[2], a), w)
    return p.done()


@lru_cache(None)
def arcs(r, col="#ffffff", a=230, w=9, span=40):
    """Morceau d'onde sonore (arc) tourné vers la droite."""
    p = Pen(r * 2 + 20, r * 2 + 20, 2)
    c = art.hexc(col)
    p.arc(r + 10, r + 10, r, r, -span, span, (c[0], c[1], c[2], a), w)
    return p.done()


def waves(F, x, y, t, col="#ffffff", n=4, R=300, speed=0.8, rot=0, r0=40, alpha=1.0, span=40):
    for i in range(n):
        k = (t * speed + i / n) % 1
        r = int((r0 + R * k) // 6 * 6)
        F.put(arcs(r, col, 230, 9, span), x, y, rot=rot, alpha=(1 - k) * alpha)


@lru_cache(None)
def bowl(size=420, rice_off=0):
    """Saladier recouvert de film alimentaire, avec des grains de riz posés dessus."""
    p = Pen(440, 260)
    p.poly([(20, 70), (420, 70), (350, 240), (90, 240)], "#74c0fc", OL, 5)
    p.poly([(60, 110), (380, 110), (370, 140), (70, 140)], (255, 255, 255, 90))
    p.ell(220, 70, 205, 26, (235, 248, 255, 220), OL, 4)
    p.ell(170, 64, 60, 8, (255, 255, 255, 230))
    return p.done().resize((size, int(size * 260 / 440)), Image.LANCZOS)


@lru_cache(None)
def rice(size=26, ang=0):
    p = Pen(30, 30, 3)
    p.poly(rot_ell(15, 15, 12, 6, ang, 16), "#fffaf0", "#495057", 2)
    return p.done().resize((size, size), Image.LANCZOS)


RICE_POS = [(-120, 2), (-85, -4), (-50, 3), (-20, -2), (15, 4), (45, -3), (80, 2), (110, -2), (-100, 10),
            (-30, 9), (30, 10), (95, 8), (-65, 12), (60, 12)]


def rice_on_bowl(F, x, y, t, jump=0.0, sc=1.0):
    """Grains de riz sur le film (y = niveau du film). jump : force des petits sauts (0 à 1)."""
    for i, (dx, dy) in enumerate(RICE_POS):
        h = 0
        if jump > 0:
            ph = (t * 3.1 + i * 0.37) % 1
            h = abs(math.sin(ph * math.pi)) * (40 + (i * 13) % 50) * jump
        F.put(rice(26, (i * 47 + int(h) // 10 * 10) % 180), x + dx * sc, y + dy * 0.6 * sc - h * sc, sc=sc)


@lru_cache(None)
def casserole(size=380):
    p = Pen(460, 220)
    p.rect(270, 80, 450, 110, 14, "#495057", OL, 4)
    p.rect(30, 40, 290, 200, 30, "#ced4da", OL, 5)
    p.ell(160, 40, 130, 20, "#adb5bd", OL, 4)
    p.ell(160, 40, 110, 13, "#868e96")
    p.rect(60, 80, 90, 180, 10, (255, 255, 255, 130))
    return p.done().resize((size, int(size * 220 / 460)), Image.LANCZOS)


@lru_cache(None)
def spoon(size=260):
    p = Pen(120, 360, 2)
    p.ell(60, 70, 44, 62, "#d9a15c", OL, 4)
    p.ell(60, 70, 28, 44, "#c88a45")
    p.rect(50, 120, 70, 350, 10, "#d9a15c", OL, 4)
    return p.done().resize((int(size * 120 / 360), size), Image.LANCZOS)


@lru_cache(None)
def film_roll(size=260):
    p = Pen(340, 110)
    p.rect(10, 20, 330, 100, 20, "#e7f5ff", "#74c0fc", 5)
    p.rect(10, 20, 80, 100, 20, "#ffffff", "#74c0fc", 5)
    p.ell(45, 60, 18, 30, "#d0ebff", OL, 2)
    return p.done().resize((size, int(size * 110 / 340)), Image.LANCZOS)


@lru_cache(None)
def rubber_box(size=640, pluck=-1, amp=0):
    """Boîte ouverte avec 3 élastiques tendus ; pluck = élastique qui vibre (0, 1, 2), amp = phase."""
    p = Pen(700, 360)
    p.rect(30, 90, 670, 330, 24, "#f4a261", OL, 6)
    p.rect(70, 120, 630, 300, 16, "#c96f2e")
    p.ell(350, 210, 90, 55, "#7a3e12", OL, 4)     # le trou
    cols = ["#e64980", "#fab005", "#20c997"]
    widths = [8, 13, 19]
    for i in range(3):
        y = 150 + i * 60
        if i == pluck and amp:
            pts = [(30 + j * 32, y + math.sin(j / 20 * math.pi) * amp * (1 if j % 2 else -1)) for j in range(21)]
            p.line(pts, cols[i], widths[i])
        else:
            p.line([(30, y), (670, y)], cols[i], widths[i])
        p.circ(30, y, widths[i] * 0.7, cols[i], OL, 2)
        p.circ(670, y, widths[i] * 0.7, cols[i], OL, 2)
    return p.done().resize((size, int(size * 360 / 700)), Image.LANCZOS)


@lru_cache(None)
def bottle(level=0.3, size=330, col="#74c0fc"):
    """Bouteille en plastique ; level = hauteur de l'eau (0 à 0.85)."""
    p = Pen(160, 400)
    body = [(30, 140), (30, 380), (130, 380), (130, 140), (100, 90), (100, 40), (60, 40), (60, 90)]
    p.poly(body, (235, 248, 255, 170), "#8fb8d8", 5)
    top = 380 - 230 * level
    c = art.hexc(col)
    if level > 0.04:
        p.rect(35, top, 125, 375, 10, (c[0], c[1], c[2], 200))
        p.ell(80, top, 44, 8, (255, 255, 255, 150))
    p.rect(55, 22, 105, 44, 6, "#e9ecef", "#868e96", 3)    # goulot ouvert (sans bouchon)
    p.line([(45, 160), (45, 350)], (255, 255, 255, 190), 7)
    return p.done().resize((int(size * 160 / 400), size), Image.LANCZOS)


BOTTLES = [(0.15, "#74c0fc"), (0.35, "#63e6be"), (0.55, "#ffd43b"), (0.75, "#ff8787")]


@lru_cache(None)
def ear_diagram(hl=-1):
    """L'oreille, en coupe simplifiée : pavillon, conduit, tympan, osselets, cochlée, nerf, cerveau.
    hl = partie mise en valeur (0 à 5)."""
    p = Pen(1260, 640)
    glow = (255, 236, 140, 200)
    # peau / tête (fond rose clair)
    p.rect(160, 60, 1240, 600, 60, "#ffe3d3", OL, 5)
    # 0. pavillon (oreille externe) à gauche
    if hl == 0:
        p.ell(120, 330, 120, 220, glow)
    p.ell(120, 330, 95, 195, "#f8b9a0", OL, 6)
    p.ell(135, 330, 55, 130, "#f29c80")
    # 1. conduit
    if hl == 1:
        p.rect(150, 270, 520, 390, 40, glow)
    p.rect(150, 290, 510, 370, 30, "#f29c80", OL, 5)
    # 2. tympan
    if hl == 2:
        p.ell(525, 330, 40, 110, glow)
    p.ell(525, 330, 16, 80, "#ffd8a8", OL, 5)
    # 3. osselets (marteau, enclume, étrier)
    if hl == 3:
        p.ell(640, 300, 120, 100, glow)
    p.stroke([(545, 280), (590, 250), (610, 300)], "#fff4e0", 22, 18, OL, 4)
    p.stroke([(610, 300), (650, 260), (680, 300)], "#fff4e0", 20, 16, OL, 4)
    p.poly([(680, 290), (730, 270), (735, 330), (690, 330)], "#fff4e0", OL, 4)
    # 4. cochlée (escargot)
    if hl == 4:
        p.circ(830, 320, 120, glow)
    pts = []
    for i in range(70):
        a = i / 70 * 5 * math.pi
        r = 85 * (1 - i / 80)
        pts.append((830 + r * math.cos(a), 320 + r * math.sin(a)))
    p.stroke(pts, "#ff8fa3", 30, 10, OL, 4)
    # 5. nerf vers le cerveau
    if hl == 5:
        p.ell(1080, 250, 170, 150, glow)
    p.stroke(bezier((900, 300), (960, 250), (1000, 230), (1040, 230), 20), "#fcc419", 14, 10, OL, 3)
    for dx, dy, r in ((1100, 220, 70), (1160, 180, 60), (1050, 170, 55), (1170, 260, 55), (1110, 140, 50)):
        p.circ(dx, dy, r, "#fcc2d7", OL, 4)
    for dx, dy, r in ((1100, 220, 64), (1160, 180, 54), (1050, 170, 49), (1170, 260, 49), (1110, 140, 44)):
        p.circ(dx, dy, r, "#fcc2d7")
    p.arc(1090, 190, 40, 20, 200, 340, "#e64980", 5)
    p.arc(1140, 240, 35, 18, 200, 340, "#e64980", 5)
    return p.done()


EAR_PARTS = [  # (indice, nom, x, y) positions des étiquettes sous le schéma
    (0, "Pavillon", 120, 0), (1, "Conduit", 330, 0), (2, "Tympan", 525, 0),
    (3, "Osselets", 650, 0), (4, "Cochlée", 830, 0), (5, "Cerveau", 1100, 0)]


@lru_cache(None)
def astronaut(size=300):
    """Petit astronaute anonyme (casque, combinaison blanche) avec une radio."""
    p = Pen(260, 360)
    p.rect(60, 150, 200, 320, 40, "#f8f9fa", OL, 5)
    p.rect(95, 190, 165, 240, 10, "#4dabf7", OL, 3)
    for s in (-1, 1):
        p.rect(130 + s * 80 - 22, 170, 130 + s * 80 + 22, 270, 20, "#f8f9fa", OL, 4)
        p.rect(130 + s * 40 - 26, 300, 130 + s * 40 + 26, 350, 16, "#dee2e6", OL, 4)
    p.circ(130, 95, 80, "#f8f9fa", OL, 5)
    p.circ(130, 100, 58, "#1c3a6b", OL, 4)
    p.ell(110, 80, 16, 10, (255, 255, 255, 180))
    p.rect(185, 40, 195, 110, 4, "#868e96", OL, 2)
    p.circ(190, 38, 9, "#ff6b6b", OL, 2)
    return p.done().resize((int(size * 260 / 360), size), Image.LANCZOS)


@lru_cache(None)
def speech_bubble(text, w=420):
    f = 46
    p = Pen(w, 170, 2)
    p.rect(10, 10, w - 10, 130, 50, "#ffffff", OL, 5)
    p.poly([(80, 125), (60, 165), (130, 125)], "#ffffff", OL, 5)
    p.rect(70, 116, 140, 132, 0, "#ffffff")
    p.text((w / 2, 70), text, "Fredoka-Bold.ttf", f, "#e64980")
    return p.done()


@lru_cache(None)
def cross(size=150):
    p = Pen(160, 160, 2)
    p.line([(25, 25), (135, 135)], "#fa5252", 26)
    p.line([(135, 25), (25, 135)], "#fa5252", 26)
    return p.done().resize((size, size), Image.LANCZOS)


# ================================================================ décors
@lru_cache(None)
def bg_studio(v=0):
    """La salle de musique de Mini : mur violet clair avec une frise d'ondes, étagère d'instruments, parquet."""
    img = to_img(vgrad("#f3f0ff" if v == 0 else "#e6fcf5", "#ffffff"))
    p = Pen(W, H, 2)
    # frise d'ondes en haut
    for k, c in enumerate(("#b197fc", "#74c0fc", "#ffa8a8")):
        pts = [(x, 40 + k * 22 + 14 * math.sin(x / 60 + k)) for x in range(0, W + 20, 20)]
        p.line(pts, c, 8)
    # étagère avec instruments
    p.rect(1180, 330, 1860, 350, 6, "#a0703c", OL, 3)
    p.rect(1220, 250, 1340, 330, 12, "#ff6b6b", OL, 4)       # tambour
    p.ell(1280, 250, 60, 14, "#fff4e6", OL, 3)
    for i, c in enumerate(NOTE_COLS):                        # xylophone
        p.rect(1400 + i * 40, 230 + i * 8, 1432 + i * 40, 330, 6, c, OL, 3)
    p.ell(1740, 290, 60, 40, "#fcc419", OL, 4)               # maracas
    p.rect(1735, 180, 1750, 255, 4, "#a0703c", OL, 2)
    # fenêtre ronde
    p.circ(330, 330, 170, "#ffffff", OL, 5)
    img.alpha_composite(p.done())
    win = to_img(vgrad("#74c0fc", "#d0ebff", h=300, w=300))
    m = Image.new("L", (300, 300), 0)
    from PIL import ImageDraw
    ImageDraw.Draw(m).ellipse([0, 0, 299, 299], fill=255)
    win.putalpha(m)
    img.alpha_composite(win, (180, 180))
    p = Pen(W, H, 2)
    p.ell(300, 320, 70, 26, "#ffffff")
    p.circ(400, 260, 34, "#ffe066")
    p.rect(-20, 780, W + 20, 812, 10, "#c58b55", OL, 4)
    p.rect(0, 812, W, H, 0, "#e0a96d")
    for x in range(0, W, 160):
        p.line([(x, 812), (x - 60, H)], "#c58b55", 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_desert(v=0):
    """Le désert de Sablo : dunes dorées, ciel chaud (v=1 : soir rose)."""
    img = to_img(vgrad("#7cc8f5" if v == 0 else "#b197fc", "#ffe8b0" if v == 0 else "#ffc9a3"))
    p = Pen(W, H, 2)
    p.circ(1600, 200, 100, (255, 236, 140, 90))
    p.circ(1600, 200, 70, "#ffe066")
    hills(p, 620, 60, "#f7d794", 41, 0.5)
    hills(p, 740, 45, "#f0c16c", 42, 0.7)
    hills(p, 860, 30, "#e5a94f", 43, 0.9)
    # petit cactus et cailloux
    p.rect(250, 560, 300, 760, 24, "#69db7c", OL, 4)
    p.stroke([(260, 650), (200, 640), (200, 590)], "#69db7c", 34, 30, OL, 4)
    p.stroke([(290, 620), (350, 610), (350, 570)], "#69db7c", 30, 26, OL, 4)
    for x, y, r in ((1500, 960, 40), (1560, 975, 26), (700, 990, 30)):
        p.ell(x, y, r, r * 0.6, "#c8a27a", OL, 3)
    rnd = random.Random(4)
    for _ in range(60):
        p.circ(rnd.uniform(0, W), rnd.uniform(870, H), rnd.uniform(2, 4), "#d39a45")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_montagne():
    """Une vallée entre deux montagnes, pour l'écho."""
    img = to_img(vgrad("#8ec5ff", "#e7f5ff"))
    p = Pen(W, H, 2)
    p.poly([(-200, 1000), (250, 250), (700, 1000)], "#868e96", OL, 5)
    p.poly([(250, 250), (180, 360), (230, 340), (270, 380), (320, 340)], "#ffffff")
    p.poly([(1200, 1000), (1650, 220), (2100, 1000)], "#7d8fa3", OL, 5)
    p.poly([(1650, 220), (1580, 340), (1630, 320), (1670, 360), (1720, 320)], "#ffffff")
    hills(p, 860, 25, "#8ce99a", 51, 0.8)
    p.rect(0, 920, W, H, 0, "#69db7c")
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ scènes
def intro_fx(F, S, t):
    for i, (x, y) in enumerate(((880, 900), (1150, 960), (1420, 900))):
        ph = (t * 0.5 + i * 0.33) % 1
        F.put(note(NOTE_COLS[i * 2], 80), x + 30 * math.sin(t * 2 + i), y - 60 * ph, alpha=math.sin(ph * math.pi))
    k = prog(t, 1.6, 0.7)
    if k > 0:
        kk = back_out(k, 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, 0.2)
        F.put(SABLO(blinking(t, 3), "smile"), 1650, H - 30 - hop + (1 - kk) * 400, 0.55, rot=rot, anchor="b", sx=sx, sy=sy)


s_intro = intro2("Le son : comment on entend ?", [
    "Écoute… Tu entends ? Un oiseau, une porte, une chanson… Mais comment ces sons arrivent-ils jusque dans ta tête ?",
    "Coucou, c'est Mini ! Aujourd'hui, on part à la chasse aux sons, avec trois expériences rigolotes à faire à la maison !",
    "Et à la fin, tu sauras faire danser du riz… rien qu'avec du bruit ! Regarde qui arrive avec ses grandes oreilles !",
], lambda: bg_studio(0), title_cue=1, extras=intro_fx, title_ol="#7048e8")


# ---- 1. Sablo le fennec : un son, c'est quoi ?
def desert_fx(F, S, t):
    c = S.cast["sablo"]
    if t > S.cue(1) - 0.2 and t < S.cue(3) - 0.3:
        for s in (-1, 1):   # ses oreilles captent les sons
            waves(F, c["x"] + s * 380, c["y"] - 560, t, "#ffffff", 3, 160, 0.7, rot=0 if s < 0 else 180, r0=30)
    if t > S.cue(4) - 0.2:
        # la gorge qui vibre : petites ondes
        waves(F, 1050, 560, t, "#e64980", 4, 260, 1.1, r0=30)


d1 = talk2("BONJOUR SABLO !", [
    ("sablo", "Salut ! Moi, c'est Sablo, le fennec. Je suis un tout petit renard du désert… avec de très, très grandes oreilles !"),
    ("mini", "C'est vrai, Sablo, elles sont immenses !"),
    ("sablo", "Elles peuvent mesurer jusqu'à quinze centimètres ! Grâce à elles, j'entends même les petites bêtes qui bougent sous le sable."),
    ("sablo", "Et quand il fait très chaud, mes oreilles laissent partir la chaleur. Comme un ventilateur !"),
    ("mini", "Dis-moi, Sablo, c'est quoi, au juste, un son ?"),
    ("sablo", "Un son, c'est une vibration ! Quelque chose tremble, tout vite, tout vite. Pose ta main sur ta gorge et dis : Aaaaah !"),
    ("mini", "Aaaaah ! Oh, ça chatouille ! Ma gorge tremble !"),
    ("sablo", "Tu vois ? Pas de vibration, pas de son ! On va le prouver avec une expérience."),
], lambda: bg_desert(0), {"sablo": who("sablo", x=480, y=1020, sc=0.95)}, extras=desert_fx, lab_bg="#e8590c",
    chips_x=1400, chips_y0=300,
    chip_items=[(2, "Oreilles : jusqu'à 15 cm", "#e8590c"), (3, "Elles le rafraîchissent", "#1c7ed6"),
                (5, "Un son = une vibration", "#7048e8")])


# ---- 2. Expérience 1 : le riz qui danse
def exp1_actor(world, S, t, shift):
    if pop(world, bowl(430), 620, 900, t, S.cue(1) - 0.2, anchor="b"):
        if t > S.cue(1) + 0.3:
            pop(world, film_roll(220), 270, 880, t, S.cue(1) + 0.3)
    if t > S.cue(2) - 0.2:
        k = prog(t, S.cue(2) - 0.2, 0.4)
        if k >= 1:
            rice_on_bowl(world, 620, 708, t, 0)
        else:
            for i, (dx, dy) in enumerate(RICE_POS):
                world.put(rice(26, i * 30), 620 + dx, 708 + dy * 0.6 - (1 - k) * 300)
    pop(world, casserole(380), 1150, 900, t, S.cue(3) - 0.2, anchor="b")
    pop(world, spoon(220), 1470, 880, t, S.cue(3) + 0.2, rot=75)


e1 = topic2("EXPÉRIENCE 1 : LE RIZ QUI DANSE", [
    "Première expérience : le riz qui danse !",
    "Il te faut un saladier, et du film alimentaire, bien tendu dessus, comme la peau d'un tambour.",
    "Une petite poignée de grains de riz, posés sur le film.",
    "Et une vieille casserole, avec une cuillère en bois.",
    "Avec un adulte, tiens la casserole tout près du saladier, mais sans le toucher. Et tape dessus avec la cuillère : bong, bong, bong !",
    "Regarde bien les grains de riz… Que se passe-t-il ?",
], lambda: bg_studio(0), exp1_actor, lab_bg="#f08c00", chips_x=1540, chips_y0=380, mini_pos=(W - 150, H - 130),
    chip_items=[(1, "Saladier + film", "#1c7ed6"), (2, "Grains de riz", "#868e96"), (3, "Casserole + cuillère", "#e8590c")])


# ---- 3. Résultat : le riz danse
def res1_fx(F, S, t):
    bx, by = 1040, 1000
    F.put(bowl(430), bx, by, anchor="b")
    F.put(casserole(340), 1520, 1000, anchor="b")
    hit = (t * 2.2) % 1 < 0.25
    F.put(spoon(220), 1560, 700 + (30 if hit else 0), rot=-40 if hit else -25)
    on = t > S.cue(0) - 0.3
    rice_on_bowl(F, bx, by - 192, t, 1.0 if on else 0.0)
    if on:
        waves(F, 1400, 860, t, "#7048e8", 4, 230, 1.2, rot=180, r0=30, span=35)


d2 = talk2("LE RIZ DANSE !", [
    ("mini", "Regarde ! Les grains de riz sautent ! Ils dansent tout seuls !"),
    ("sablo", "Hi hi ! Quand tu tapes, la casserole vibre. Elle pousse l'air tout autour d'elle, très, très vite."),
    ("sablo", "L'air se met à trembler, et cette vibration voyage, comme les ronds dans l'eau quand tu lances un caillou."),
    ("sablo", "La vibration arrive sur le film, qui tremble à son tour… et fait sauter le riz !"),
    ("mini", "Alors le son, c'est l'air qui tremble, et qui voyage jusqu'à nous !"),
    ("sablo", "Exactement ! Et dans ton oreille, il y a aussi une petite peau toute fine, qui tremble comme le film. Elle s'appelle le tympan !"),
], lambda: bg_studio(1), {"sablo": who("sablo", x=330, y=1020, sc=0.8)}, extras=res1_fx, lab_bg="#e64980",
    chips_x=1350, chips_y0=480, mini_pos=(W - 150, 240),
    chip_items=[(2, "Le son voyage dans l'air", "#7048e8")],
    fact=(5, "Le son voyage dans l'air à environ trois cent quarante mètres par seconde : en une seconde, il traverse trois terrains de football !"),
    fact_cx=1150)


# ---- 4. Comment on entend ?
def ear_actor(world, S, t, shift):
    pass


def ear_fx(F, S, t):
    hl = -1
    for i in range(6):
        if t > S.cue(i + 1) - 0.2:
            hl = i
    if t > S.cue(7) - 0.3:
        hl = int(t * 2) % 6
    k = ease_in_out(prog(t, 0.4, 0.8))
    F.put(ear_diagram(hl), 900, 470 + (1 - k) * 700, sc=0.95)
    # une onde qui arrive par la gauche
    waves(F, 40, 470, t, "#7048e8", 3, 120, 0.9, r0=20, span=35, alpha=k)
    for i, name, x, _ in EAR_PARTS:
        c0 = S.cue(i + 1) - 0.1
        if t > c0:
            kk = back_out(prog(t, c0, 0.5), 2.2)
            F.put(label(name, 44, NOTE_COLS[i]), 900 - 630 * 0.95 + x * 0.95, 830 if i % 2 == 0 else 920,
                  sc=max(0.05, kk))


def ear_scene():
    sc = topic2("COMMENT ON ENTEND ?", [
        "Alors, comment fait-on pour entendre ? Suis le son dans ton oreille !",
        "D'abord, le pavillon, la partie que tu vois, attrape le son, comme un entonnoir.",
        "Le son glisse dans un petit tunnel : le conduit.",
        "Au bout, il frappe le tympan, qui se met à vibrer, comme le film sur le saladier.",
        "Le tympan fait bouger trois os minuscules, les osselets : le marteau, l'enclume et l'étrier.",
        "Ils passent la vibration à la cochlée, un petit tube enroulé comme une coquille d'escargot, rempli de liquide.",
        "La cochlée change la vibration en message, que le nerf envoie au cerveau. Et c'est ton cerveau qui te dit : tiens, un oiseau !",
        "Tout ça se passe en un éclair. Chaque fois que tu entends un son !",
    ], lambda: bg_studio(1), ear_actor, extras=ear_fx, lab_bg="#c2255c", mini_pos=(W - 140, 220),
        fact=(7, "L'étrier, un des osselets de ton oreille, est le plus petit os de tout ton corps. Il est plus petit qu'un grain de riz !"),
        fact_cx=960)
    return sc


e_ear = ear_scene()


# ---- 5. Ella l'éléphante : les sons très graves
def ella_fx(F, S, t):
    drift_clouds(F, t, 2, 120, seed=3, scale=0.6)
    c = S.cast["ella"]
    if t > S.cue(2) - 0.2 and t < S.cue(5) - 0.3:
        # grondement très grave : grandes ondes lentes et pâles
        waves(F, c["x"] + 280, c["y"] - 300, t, "#845ef7", 3, 600, 0.3, r0=60, alpha=0.8, span=30)
    if t > S.cue(4) - 0.2:
        # vibrations dans le sol
        for i in range(3):
            k = (t * 0.5 + i / 3) % 1
            F.put(ring(int((60 + 400 * k) // 8 * 8), "#8d5524", 200, 7), c["x"] + 900 - 900 * k, 1010, sy=0.12,
                  alpha=1 - k)


d3 = talk2("ELLA ÉCOUTE AVEC SES PIEDS", [
    ("ella", "Bonjour les amis ! C'est Ella, l'éléphante. Vous parlez de sons ? Alors moi, j'ai un secret."),
    ("mini", "Bonjour Ella ! Raconte-nous !"),
    ("ella", "Pour parler avec ma famille, je fais des grondements très, très graves. Si graves que toi, tu ne peux presque pas les entendre !"),
    ("ella", "On les appelle des infrasons. Ils voyagent très loin : jusqu'à plusieurs kilomètres !"),
    ("ella", "Et ces grondements font aussi un peu trembler le sol. Je crois même que je les sens… avec mes pieds !"),
    ("mini", "Écouter avec ses pieds ! Et tes grandes oreilles, Ella, elles servent à quoi ?"),
    ("ella", "À bien entendre, bien sûr ! Et quand je les agite comme des éventails, elles me rafraîchissent. Comme celles de Sablo !"),
], lambda: bg_savanna(0), {"ella": who("ella", x=560, y=1010, sc=1.05)}, extras=ella_fx, lab_bg="#845ef7",
    chips_x=1450, chips_y0=330,
    chip_items=[(2, "Des sons très graves", "#845ef7"), (3, "Infrasons : très loin !", "#1c7ed6"),
                (4, "Elle sent le sol vibrer", "#8d5524")])


# ---- 6. Expérience 2 : l'élastique qui chante
def exp2_actor(world, S, t, shift):
    pl = -1
    if t > S.cue(3) - 0.2:
        pl = 0
    if t > S.cue(4) - 0.2:
        pl = 2
    if t > S.cue(5) - 0.2:
        pl = int(t * 1.5) % 3
    amp = 0
    if pl >= 0:
        amp = [0, 8, -8, 14, -14][int(t * 30) % 5]
    if pop(world, rubber_box(680, pl, amp if pl >= 0 else 0), 760, 760, t, S.cue(1) - 0.2):
        if pl >= 0:
            col = ["#e64980", "#fab005", "#20c997"][pl]
            for i in range(2):
                ph = (t * 0.8 + i / 2) % 1
                world.put(note(col, 80 if pl == 0 else 100), 760 - 120 + i * 240, 520 - ph * 220, alpha=math.sin(ph * math.pi))


e2 = topic2("EXPÉRIENCE 2 : L'ÉLASTIQUE QUI CHANTE", [
    "Deuxième expérience : fabrique ta guitare !",
    "Il te faut une boîte en carton sans couvercle, ou une boîte en plastique,",
    "et des élastiques, des fins et des épais. Avec un adulte, tends-les autour de la boîte.",
    "Pince un élastique fin, et bien tendu. Regarde : il tremble si vite qu'il devient tout flou ! Et il fait un son aigu.",
    "Maintenant, pince un élastique épais, ou moins tendu : il tremble plus lentement… et le son est plus grave !",
    "Vibration rapide, son aigu. Vibration lente, son grave ! Et tout à l'heure, on fera de la musique avec des bouteilles… avant le grand quiz !",
], lambda: bg_studio(0), exp2_actor, lab_bg="#2b8a3e", chips_x=1560, chips_y0=430, mini_pos=(W - 150, H - 130),
    chip_items=[(3, "Rapide = aigu", "#e64980"), (4, "Lent = grave", "#20c997")])


# ---- 7. Zigzag : les ultrasons et l'écho
def zig_fx(F, S, t):
    STATE["flap"] = int(t * 6) % 3
    stars_fx(F, S, t, 360, 5)
    c = S.cast["zig"]
    if t > S.cue(2) - 0.3:
        x0 = c["x"] + 170
        for i in range(4):
            k = ((t - S.cue(2)) * 0.7 + i / 4) % 1
            F.put(_echo(int(40 + 220 * k)), x0 + 600 * k, c["y"] - 230, alpha=1 - k)
    if t > S.cue(3) - 0.3:
        # l'écho qui revient
        for i in range(3):
            k = ((t - S.cue(3)) * 0.7 + i / 3) % 1
            F.put(arcs(int((40 + 200 * k) // 6 * 6), "#63e6be", 230, 8, 35), 1500 - 600 * k, c["y"] - 230,
                  rot=180, alpha=1 - k)
        F.put(_tree_trunk(), 1600, 1000, anchor="b")


@lru_cache(None)
def _tree_trunk():
    p = Pen(260, 760)
    p.rect(80, 200, 180, 760, 30, "#6b4f33", OL, 5)
    p.circ(130, 160, 120, "#2f9e44", OL, 5)
    p.circ(60, 230, 70, "#37b24d", OL, 4)
    p.circ(200, 230, 70, "#37b24d", OL, 4)
    return p.done()


d4 = talk2("ZIGZAG ET LES ULTRASONS", [
    ("zig", "Hiii ! Bonsoir, c'est Zigzag, la chauve-souris ! Moi, c'est tout le contraire d'Ella."),
    ("zig", "Je pousse des petits cris très, très aigus. Si aigus que tes oreilles ne peuvent pas les entendre ! Ce sont des ultrasons."),
    ("mini", "Et à quoi ils te servent, ces cris secrets ?"),
    ("zig", "Je crie… et j'écoute le son qui rebondit sur les arbres et revient vers moi. C'est l'écho !"),
    ("zig", "Grâce à l'écho, je sais où sont les obstacles. Je peux voler dans le noir sans rien cogner !"),
    ("mini", "Toi, tu vois avec tes oreilles, Zigzag !"),
    ("zig", "Hi hi ! Et toi aussi, tu peux faire un écho : crie ton prénom face à une grande montagne… et elle te répond !"),
], bg_grotte, {"zig": who("zig", x=470, y=700, sc=0.85)}, extras=zig_fx, lab_bg="#7048e8",
    chips_x=1300, chips_y0=230, mini_pos=(W - 150, H - 140),
    chip_items=[(1, "Ultrasons : très aigus", "#e64980"), (3, "L'écho = le son qui rebondit", "#0ca678")])


# ---- 8. L'écho dans la montagne
def echo_actor(world, S, t, shift):
    if t > S.cue(1) - 0.3:
        x0 = 600
        k = ((t - S.cue(1)) * 0.45) % 1.6
        if k < 1:
            world.put(arcs(int((40 + 260 * k) // 6 * 6), "#7048e8", 230, 10, 35), x0 + 900 * k, 640, alpha=1 - k * 0.4)
        elif k < 1.6:
            kk = (k - 1) / 0.6
            world.put(arcs(int((60 + 160 * kk) // 6 * 6), "#0ca678", 230, 10, 35), 1500 - 900 * kk, 640, rot=180,
                      alpha=1 - kk * 0.5)
    sx, sy, rot, hop = dance_params(S, t, 0.4, 0.1)
    world.put(SABLO(blinking(t, 2), "smile"), 520, 1030 - hop, 0.55, rot=rot,
              anchor="b", sx=sx, sy=sy)
    if t > S.cue(2) - 0.2:
        pop(world, speech_bubble("Ohé !", 300), 700, 520, t, S.cue(2) - 0.2)
    if t > S.cue(3) - 0.2:
        pop(world, speech_bubble("…ohé !", 320), 1450, 470, t, S.cue(3) - 0.2, sc=0.8)


e_echo = topic2("L'ÉCHO DE LA MONTAGNE", [
    "Allons essayer l'écho de Zigzag, dans la montagne !",
    "Quand tu cries, ta voix voyage dans l'air… jusqu'à la grande paroi de roche, en face.",
    "Ohé !",
    "Là, le son rebondit, comme une balle sur un mur, et il revient vers toi, un tout petit peu plus tard : …ohé !",
    "C'est ta voix qui revient ! Plus la montagne est loin, plus l'écho met de temps à revenir.",
], bg_montagne, echo_actor, lab_bg="#0ca678", chips_x=960, chips_y0=300, mini_pos=(W - 150, H - 140),
    chip_items=[(4, "Plus loin = écho plus lent", "#7048e8")])


# ---- 9. Expérience 3 : les bouteilles musicales
def exp3_actor(world, S, t, shift):
    xs = [520, 760, 1000, 1240]
    playing = -1
    if t > S.cue(3) - 0.2:
        playing = 0
    if t > S.cue(4) - 0.2:
        playing = int((t - S.cue(4)) * 1.6) % 4
    for i, (lv, col) in enumerate(BOTTLES):
        t0 = S.cue(1) - 0.2 + i * 0.25
        if t < t0:
            continue
        k = back_out(prog(t, t0, 0.5), 2.0)
        lvl = lv if t > S.cue(2) - 0.2 else 0.0
        if S.cue(2) - 0.2 < t < S.cue(2) + 1.0:
            lvl = lv * prog(t, S.cue(2) - 0.2, 1.2)
        lvl = round(lvl * 20) / 20
        wob = math.sin(t * 8) * 4 if i == playing else 0
        world.put(bottle(lvl, 360, col), xs[i], 960 - (1 - k) * 400, sc=max(0.05, k), anchor="b", rot=wob)
        if i == playing:
            ph = (t * 1.2) % 1
            world.put(note(col, 70 + i * 12), xs[i] + 40, 560 - ph * 150, alpha=math.sin(ph * math.pi))
            waves(world, xs[i], 600, t, "#ffffff", 2, 90, 1.5, rot=-90, r0=20, span=50)


e3 = topic2("EXPÉRIENCE 3 : LES BOUTEILLES MUSICALES", [
    "Troisième expérience : l'orchestre de bouteilles !",
    "Il te faut quatre bouteilles en plastique, toutes pareilles, sans bouchon.",
    "Avec un adulte, verse de l'eau dedans : un tout petit peu dans la première, un peu plus dans la deuxième, encore plus dans la troisième… et beaucoup dans la dernière.",
    "Maintenant, souffle doucement au-dessus du goulot, comme pour faire siffler la bouteille. Fffuuuu !",
    "Écoute : chaque bouteille chante une note différente ! Plus il y a d'eau, moins il reste d'air… et plus le son est aigu !",
    "C'est l'air qui vibre dans la bouteille. Avec quatre bouteilles, tu peux même jouer une petite chanson !",
], lambda: bg_studio(1), exp3_actor, lab_bg="#1971c2", chips_x=1610, chips_y0=470, mini_pos=(W - 150, H - 130),
    chip_items=[(4, "Plus d'eau = plus aigu", "#1971c2"), (5, "L'air vibre", "#e64980")])


# ---- 10. Fifou : le son sous l'eau
def fifou_fx(F, S, t):
    c = S.cast["fifou"]
    for i in range(10):
        ph = (t * 0.15 + i / 10) % 1
        F.put(ring(8 + (i % 3) * 4, "#ffffff", 170, 4), 120 + i * 180 + 20 * math.sin(t + i), H - ph * 900)
    if t > S.cue(1) - 0.2:
        waves(F, c["x"] + 330, c["y"] - 140, t, "#ffe066", 4, 420, 1.0, r0=30)


d5 = talk2("FIFOU SOUS L'EAU", [
    ("fifou", "Coucou ! C'est Fifou le dauphin ! Moi aussi, je joue avec l'écho, mais sous l'eau ! Clic, clic, clic !"),
    ("fifou", "J'envoie des petits clics, et j'écoute l'écho. Comme ça, je trouve mon chemin, même dans l'eau trouble !"),
    ("mini", "Mais Fifou, le son peut voyager dans l'eau ?"),
    ("fifou", "Oh oui ! Et même plus vite que dans l'air : plus de quatre fois plus vite !"),
    ("fifou", "Et avec mes amis, on se parle aussi en sifflant. Les scientifiques pensent que chaque dauphin a son sifflement à lui… un peu comme un prénom !"),
    ("mini", "Un prénom en sifflet ! C'est trop joli !"),
], bg_open, {"fifou": who("fifou", x=560, y=760, sc=1.0)}, extras=fifou_fx, lab_bg="#1c7ed6",
    chips_x=1450, chips_y0=330, mini_pos=(W - 150, H - 140),
    chip_items=[(1, "Clics et écho", "#f08c00"), (3, "4 fois plus vite dans l'eau", "#1c7ed6"),
                (4, "Un sifflement-prénom", "#e64980")])


# ---- 11. Et dans l'espace ?
def space_actor(world, S, t, shift):
    x = 600 + 40 * math.sin(t * 0.6)
    y = 640 + 30 * math.sin(t * 0.9)
    world.put(astronaut(300), x, y, rot=10 * math.sin(t * 0.5))
    world.put(astronaut(260), x + 440, y + 40, rot=-8 * math.sin(t * 0.6))
    if S.cue(1) - 0.2 < t < S.cue(3) - 0.2:
        pop(world, speech_bubble("Coucou !", 340), x + 120, y - 250, t, S.cue(1) - 0.2)
        if t > S.cue(2) - 0.2:
            pop(world, cross(150), x + 330, y - 240, t, S.cue(2) - 0.2)
    if t > S.cue(3) - 0.2:
        k = (t * 0.8) % 1
        for i in range(3):
            kk = (k + i / 3) % 1
            world.put(light_dot(), x + 120 + 300 * kk, y - 130 - 60 * math.sin(kk * math.pi))


@lru_cache(None)
def light_dot():
    p = Pen(50, 50, 3)
    p.circ(25, 25, 14, "#ffe066", "#ffffff", 3)
    return p.done()


e_space = topic2("ET DANS L'ESPACE ?", [
    "Et dans l'espace, est-ce qu'on entend les sons ?",
    "Imagine deux astronautes, dehors, à côté de la station spatiale. L'un crie : coucou !",
    "Mais l'autre n'entend rien du tout ! Dans l'espace, il n'y a pas d'air. Et sans air, le son n'a rien à faire trembler pour voyager.",
    "Alors les astronautes se parlent avec une radio, cachée dans leur casque. La radio envoie des ondes qui, elles, n'ont pas besoin d'air !",
], bg_orbite, space_actor, lab_bg="#364fc7", chips_x=1540, chips_y0=380, mini_pos=(W - 150, H - 140),
    chip_items=[(2, "Pas d'air = pas de son", "#e64980"), (3, "Une radio dans le casque", "#1c7ed6")])


# ---- 12. Récap
def recap_fx(F, S, t):
    STATE["flap"] = int(t * 6) % 3
    intro_fx_notes(F, t)


def intro_fx_notes(F, t):
    for i in range(4):
        ph = (t * 0.4 + i / 4) % 1
        F.put(note(NOTE_COLS[i], 70), 300 + i * 420, 420 - ph * 160, alpha=math.sin(ph * math.pi) * 0.9)


d6 = talk2("RÉCAPITULONS !", [
    ("mini", "On récapitule avec toute la bande des sons !"),
    ("sablo", "Un son, c'est une vibration ! Elle voyage dans l'air, jusqu'à ton tympan."),
    ("ella", "Les vibrations lentes font des sons graves. Les miens sont si graves que tu ne les entends presque pas !"),
    ("zig", "Les vibrations rapides font des sons aigus. Et l'écho, c'est le son qui rebondit !"),
    ("fifou", "Le son voyage aussi dans l'eau, et encore plus vite ! Clic, clic !"),
    ("sablo", "Mais dans l'espace, sans air : silence !"),
    ("mini", "Bravo, l'équipe ! Et maintenant… place au quiz !"),
], lambda: bg_desert(1), {
    "sablo": who("sablo", x=440, y=1030, sc=0.55),
    "ella": who("ella", x=850, y=1030, sc=0.62),
    "zig": who("zig", x=1200, y=640, sc=0.5),
    "fifou": who("fifou", x=1560, y=1010, sc=0.55, flip=True),
}, extras=recap_fx, lab_bg="#e8590c", mini_pos=(W - 150, 300))


# ---- quiz
q1 = quiz2(1, "Un son, c'est…", ["Une vibration", "Une couleur", "Une odeur"], 0, [
    "Question numéro un ! Un son, c'est… une vibration, une couleur, ou une odeur ?",
    "Une vibration ! Quelque chose tremble très vite, et fait trembler l'air.",
])
q2 = quiz2(2, "Quelle bouteille fait le son le plus aigu ?", ["La plus vide", "La plus pleine", "Elles sont pareilles"], 1, [
    "Question numéro deux ! Quand tu souffles dessus, quelle bouteille fait le son le plus aigu ? La plus vide, la plus pleine, ou elles font toutes pareil ?",
    "La plus pleine ! Plus il y a d'eau, moins il reste d'air, et plus le son est aigu.",
])
q3 = quiz2(3, "Dans l'espace, on entend…", ["Très fort", "Rien du tout", "Que la musique"], 1, [
    "Dernière question ! Dehors, dans l'espace, on entend… très fort, rien du tout, ou seulement la musique ?",
    "Rien du tout ! Sans air, le son ne peut pas voyager. Silence total !",
])


def out_fx(F, S, t):
    STATE["flap"] = int(t * 6) % 3
    intro_fx_notes(F, t)


s_out = outro2([
    "Bravo, petit explorateur des sons ! Tu sais maintenant que chaque son est une vibration qui voyage.",
    "Ce soir, ferme les yeux une minute, et écoute bien : combien de sons différents arrives-tu à compter ?",
    "Sablo, Ella, Zigzag et Fifou te disent : à très vite sur MiniWonder !",
], lambda: bg_studio(0), parade=[(lambda b: SABLO(b), 0.42), (lambda b: ELLA(b), 0.48), (lambda b: ZIG(b), 0.45),
                                 (lambda b: FIFOU(b), 0.42)], extras=out_fx)

SCENES = [s_intro, d1, e1, d2, e_ear, d3, e2, d4, e_echo, e3, d5, e_space, d6, q1, q2, q3, s_out]

STYLE = 2  # len(published.videos) % 4 = 18 % 4
NAME = "MiniWonder_19_Le_son"
OUT = "/home/claude/mw/out/son"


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
