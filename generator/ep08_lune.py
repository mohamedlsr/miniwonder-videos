"""Épisode 8 (pourquoi) : La Lune et ses phases.
Lunette la Lune répond elle-même aux grandes questions des enfants, avec Pompon le lapin, Chouquette la chouette,
Crabouille le crabe, Terra la Terre et Sol le Soleil."""
import math, random
from functools import lru_cache
import numpy as np
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep03_systeme_solaire import planet, soleil, bg_space, space_fx, rocket
from ep05_cinq_sens import chouette as _chouette

OL = "#3a2e2a"


# ================================================================ la Lune et ses phases
@lru_cache(None)
def moon_phase(f, size=200, face=False):
    """Disque lunaire vu de la Terre (hémisphère nord). f = 0 nouvelle lune, 0.25 premier quartier,
    0.5 pleine lune, 0.75 dernier quartier. La partie à l'ombre reste visible en bleu-gris."""
    S0 = 240
    p = Pen(S0, S0, 3)
    cx = cy = S0 / 2
    R = 105
    p.circ(cx, cy, R + 14, (255, 244, 190, 40) if f not in (0, 0.0) else (0, 0, 0, 0))
    p.circ(cx, cy, R, "#3f4a78")
    for x, y, r in ((-45, -40, 18), (40, -55, 13), (55, 25, 16), (-55, 35, 12), (5, 60, 10)):
        p.circ(cx + x, cy + y, r, "#36406a")
    base = p.img
    q = Pen(S0, S0, 3)
    q.circ(cx, cy, R, "#fff3c4")
    for x, y, r in ((-45, -40, 18), (40, -55, 13), (55, 25, 16), (-55, 35, 12), (5, 60, 10)):
        q.circ(cx + x, cy + y, r, "#eadb9e")
    if face:
        eye(q, cx - 34, cy - 4, 14)
        eye(q, cx + 34, cy - 4, 14)
        cheek(q, cx - 58, cy + 26, 12)
        cheek(q, cx + 58, cy + 26, 12)
        art.mouth(q, cx, cy + 30, 18, "smile")
    k = q.k
    n = S0 * k
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    X = xx / k - cx
    Y = yy / k - cy
    s = np.sqrt(np.clip(1 - (Y / R) ** 2, 0, 1)) * R
    c = math.cos(2 * math.pi * f)
    lit = (X > c * s) if f <= 0.5 else (X < -c * s)
    m = Image.fromarray((lit * 255).astype(np.uint8), "L")
    a = np.array(q.img.split()[3]).astype(np.float32) * (lit.astype(np.float32))
    q.img.putalpha(Image.fromarray(a.astype(np.uint8), "L"))
    base.alpha_composite(q.img)
    pp = Pen(S0, S0, 3)
    pp.img = base
    pp.d = __import__("PIL.ImageDraw", fromlist=["ImageDraw"]).Draw(base)
    pp.circ(cx, cy, R, None, OL, 5)
    img = pp.done()
    return img.resize((size, size), Image.LANCZOS)


# ================================================================ personnages
@lru_cache(None)
def lapin(blink=False, mouth_state="smile", helmet=False):
    """Pompon le lapin (gris clair, oreilles roses, gros pompon)."""
    p = Pen(520, 680)
    fur, light, pink = "#e4e2ee", "#ffffff", "#ffb3c6"
    # pompon (queue)
    p.circ(390, 520, 46, light, OL, 4)
    # corps
    p.ell(260, 500, 135, 140, fur, OL, 5)
    p.ell(260, 530, 78, 95, light)
    # pattes arrière
    for sx in (-1, 1):
        p.ell(260 + sx * 95, 640, 70, 30, fur, OL, 4)
        p.ell(260 + sx * 95, 648, 40, 14, pink)
    # pattes avant
    for sx in (-1, 1):
        p.ell(260 + sx * 55, 590, 32, 40, fur, OL, 4)
    # oreilles
    for sx, ang in ((-1, -10), (1, 12)):
        p.poly(rot_ell(260 + sx * 58, 130, 44, 120, ang), fur, OL, 5)
        p.poly(rot_ell(260 + sx * 58, 140, 22, 90, ang), pink)
    # tête
    p.ell(260, 300, 130, 115, fur, OL, 5)
    p.ell(260, 345, 62, 46, light)
    eye(p, 212, 285, 21, closed=blink)
    eye(p, 308, 285, 21, closed=blink)
    cheek(p, 175, 335, 17)
    cheek(p, 345, 335, 17)
    p.poly([(246, 322), (274, 322), (260, 338)], "#ff8fa3", OL, 3)
    art.mouth(p, 260, 356, 20, mouth_state)
    if mouth_state != "open":   # deux petites dents
        p.rect(251, 358, 259, 372, 2, "#ffffff", OL, 2)
        p.rect(261, 358, 269, 372, 2, "#ffffff", OL, 2)
    for sx in (-1, 1):   # moustaches
        for dy in (-8, 8):
            p.line([(260 + sx * 50, 345 + dy), (260 + sx * 120, 338 + dy * 2.5)], OL, 3)
    if helmet:
        # casque d'astronaute : bulle transparente + col
        p.circ(260, 250, 215, (200, 235, 255, 70), "#ffffff", 9)
        p.circ(260, 250, 215, None, OL, 3)
        p.ell(180, 140, 50, 28, (255, 255, 255, 150))
        p.rect(130, 430, 390, 470, 18, "#ced4da", OL, 4)
        p.rect(195, 470, 325, 540, 12, "#ffffff", OL, 4)
        p.circ(230, 500, 10, "#ff6b81")
        p.circ(260, 500, 10, "#ffd43b")
        p.circ(290, 500, 10, "#4dabf7")
    return p.done()


@lru_cache(None)
def crabe(blink=False, mouth_state="smile"):
    """Crabouille le crabe (rouge-orangé, yeux au bout de petites tiges)."""
    p = Pen(640, 480)
    body, dark, light = "#ff7a45", "#e8590c", "#ffd8a8"
    # pattes
    for sx in (-1, 1):
        for k in range(3):
            y0 = 330 + k * 26
            p.stroke([(320 + sx * 130, y0), (320 + sx * 200, y0 + 20), (320 + sx * (225 + k * 8), y0 + 95)], body,
                     18, 14, OL, 4)
    # pinces
    for sx in (-1, 1):
        p.stroke([(320 + sx * 140, 300), (320 + sx * 210, 250), (320 + sx * 235, 180)], body, 26, 22, OL, 4)
        p.ell(320 + sx * 245, 140, 62, 52, body, OL, 5)
        p.poly([(320 + sx * 240, 95), (320 + sx * 300, 70), (320 + sx * 270, 135)], "#ffe8cc" if False else body, OL, 4)
        p.ell(320 + sx * 230, 150, 22, 16, light)
    # corps
    p.ell(320, 320, 160, 105, body, OL, 5)
    p.ell(320, 350, 100, 50, light)
    for x in (250, 320, 390):
        p.circ(x, 280, 9, dark)
    # yeux sur tiges
    for sx in (-1, 1):
        p.stroke([(320 + sx * 45, 240), (320 + sx * 55, 170)], body, 16, 14, OL, 4)
        p.circ(320 + sx * 58, 150, 34, "#ffffff", OL, 4)
        eye(p, 320 + sx * 58, 152, 20, closed=blink)
    cheek(p, 225, 335, 16)
    cheek(p, 415, 335, 16)
    art.mouth(p, 320, 345, 24, mouth_state)
    return p.done()


def F2(fn):
    return lambda b=False, m="smile": fn(b, m)


LUNE = lambda b=False, m="smile": planet("lune", b, m)
TERRE = lambda b=False, m="smile": planet("terre", b, m)
SOL = lambda b=False, m="smile": soleil(b, m)
LAPIN = F2(lapin)
LAPIN_ASTRO = lambda b=False, m="smile": lapin(b, m, True)
CRABE = F2(crabe)
CHOUETTE = F2(_chouette)

CAST = {
    "lune": dict(fn=LUNE, voice="aigu", name="Lunette la Lune", tag="#868e96"),
    "sol": dict(fn=SOL, voice="grave", name="Sol le Soleil", tag="#f08c00"),
    "terre": dict(fn=TERRE, voice="moyen", name="Terra la Terre", tag="#1c7ed6"),
    "pompon": dict(fn=LAPIN, voice=(0.93, 1.3), name="Pompon le lapin", tag="#d6336c"),
    "crabe": dict(fn=CRABE, voice=(1.02, 1.08), name="Crabouille le crabe", tag="#e8590c"),
    "chouette": dict(fn=CHOUETTE, voice="doux", name="Chouquette la chouette", tag="#ae3ec9"),
}


def who(key, **k):
    d = dict(CAST[key])
    d.update(k)
    return d


# ================================================================ décors
def _starfield(p, seed, n=110, ymax=620):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.uniform(0, W), rnd.uniform(0, ymax)
        p.circ(x, y, rnd.uniform(1.8, 4.5), (255, 255, 230, int(rnd.uniform(110, 240))))


def _tree(p, x, y, s=1.0, leaf="#2f6b5e", leaf2="#28594f"):
    p.rect(x - 24 * s, y - 260 * s, x + 24 * s, y, 14 * s, "#7a5233", OL, 3)
    for dx, dy, r, c in ((-80, -280, 100, leaf2), (80, -290, 105, leaf2), (0, -370, 125, leaf), (-40, -320, 85, leaf)):
        p.circ(x + dx * s, y + dy * s, r * s, c, OL, 3)


@lru_cache(None)
def bg_meadow(v=0):
    """v=0 : prairie de nuit avec terrier ; v=1 : même prairie, arbre et branche pour Chouquette ;
    v=2 : prairie en plein jour."""
    day = v == 2
    img = to_img(vgrad("#6ec6ff", "#e6f7ff") if day else vgrad("#16224f", "#5a4a9c"))
    p = Pen(W, H, 2)
    if not day:
        _starfield(p, 70 + v)
    else:
        for cx, cy in ((420, 210), (1500, 150)):
            p.ell(cx, cy, 120, 40, "#ffffff")
            p.ell(cx - 50, cy - 25, 70, 40, "#ffffff")
            p.ell(cx + 50, cy - 20, 80, 45, "#ffffff")
    far, near, grass = (("#9bd67a", "#7cc95a", "#62b847") if day else ("#34507a", "#2d6a5a", "#2a5f50"))
    hills(p, 700, 50, far, 5 + v, 0.8)
    hills(p, 790, 35, near, 15 + v, 1.1)
    p.rect(0, 880, W, H, 0, grass)
    hills(p, 870, 15, grass, 25 + v, 1.5)
    rnd = random.Random(90 + v)
    for _ in range(40):
        x, y = rnd.uniform(0, W), rnd.uniform(900, H - 10)
        for k in range(3):
            p.line([(x + k * 8, y), (x + k * 8 + rnd.uniform(-6, 6), y - rnd.uniform(14, 26))],
                   "#4f9e3a" if day else "#24524a", 4)
    for _ in range(22):
        x, y = rnd.uniform(0, W), rnd.uniform(910, H - 20)
        c = rnd.choice(["#ff6b81", "#ffd43b", "#ffffff", "#b197fc"]) if day else rnd.choice(["#e5dbff", "#fff3bf", "#d0ebff"])
        for a in range(5):
            aa = a * 2 * math.pi / 5
            p.circ(x + 8 * math.cos(aa), y + 8 * math.sin(aa), 7, c)
        p.circ(x, y, 5, "#f08c00")
    if v in (0, 2):   # terrier de Pompon
        p.ell(1640, 900, 170, 70, "#8a6a4a" if day else "#4a3b33", OL, 4)
        p.ell(1640, 910, 95, 42, "#3b2a20" if day else "#1f1712")
    if v == 1:   # arbre et branche
        p.rect(40, 120, 190, H, 30, "#7a5233", OL, 4)
        p.stroke(bezier((150, 700), (400, 690), (650, 660), (840, 640), 40), "#7a5233", 64, 38, OL, 4)
        for x, y in ((700, 610), (790, 600), (560, 640)):
            p.circ(x, y - 10, 30, "#3f8f5c", OL, 3)
        for dx, dy, r in ((-60, 120, 140), (110, 80, 150), (40, -10, 160)):
            p.circ(115 + dx, dy + 40, r, "#2f7a50", OL, 4)
    if v == 0:
        _tree(p, 140, 900, 0.9)
    if v == 3:   # nuit sans arbre ni terrier (scène des phases)
        pass
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_moonland(v=0):
    """Le sol de la Lune : poussière grise, cratères, la Terre dans le ciel noir."""
    img = to_img(vgrad("#050a24", "#1d2560"))
    p = Pen(W, H, 2)
    _starfield(p, 120 + v, 150, 700)
    img.alpha_composite(p.done())
    if v == 1:   # la Terre dans le ciel (dans la scène 4, c'est Terra qui parle à la place)
        earth = planet("terre", False, "smile").resize((210, 210), Image.LANCZOS)
        img.alpha_composite(earth, (1650, 170))
    p = Pen(W, H, 2)
    hills(p, 690, 40, "#7d8296", 3 + v, 0.6)
    hills(p, 770, 30, "#a3a8ba", 13 + v, 1.0)
    p.rect(0, 800, W, H, 0, "#b9bdcc")
    rnd = random.Random(7 + v)
    craters = [(300, 880, 150), (1200, 960, 190), (760, 1010, 90), (1700, 880, 120), (520, 1040, 60),
               (1500, 1050, 70), (100, 1010, 80), (980, 860, 55)]
    for x, y, r in craters:
        p.ell(x, y, r, r * 0.32, "#8e93a6", OL, 3)
        p.ell(x + r * 0.06, y + r * 0.05, r * 0.82, r * 0.24, "#a1a6b8")
        p.arc(x, y - r * 0.02, r * 0.95, r * 0.3, 200, 340, "#d7dae4", 5)
    for _ in range(50):
        p.circ(rnd.uniform(0, W), rnd.uniform(820, H), rnd.uniform(3, 8), "#9da2b4")
    if v == 1:   # petites empreintes de pas
        for i in range(6):
            x, y = 980 + i * 70, 1000 - i * 18 + (i % 2) * 26
            p.ell(x, y, 22, 11, "#8e93a6")
            for d in (-12, 0, 12):
                p.line([(x - 16, y + d * 0.5), (x + 16, y + d * 0.5)], "#a1a6b8", 2)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_beach():
    """Plage la nuit : mer qui scintille, sable, coquillages."""
    img = to_img(vgrad("#14205a", "#6a58b8"))
    p = Pen(W, H, 2)
    _starfield(p, 55, 90, 480)
    p.rect(0, 540, W, 800, 0, "#2b5fae")
    for i, y in enumerate(range(560, 800, 34)):
        for x in range(-40, W, 160):
            p.arc(x + (i % 2) * 80, y, 50, 10, 200, 340, "#5c8fd8", 4)
    # reflet de la lune
    for i, y in enumerate(range(560, 790, 24)):
        w = 90 - i * 4
        p.rect(880 - w, y, 880 + w, y + 8, 4, (255, 243, 191, 150))
    p.rect(0, 790, W, H, 0, "#e9c98f")
    hills(p, 800, 14, "#cfae78", 4, 1.6)   # sable mouillé
    p.rect(0, 810, W, 850, 0, "#cfae78")
    hills(p, 852, 10, "#e9c98f", 9, 1.6)
    rnd = random.Random(12)
    for _ in range(45):
        p.circ(rnd.uniform(0, W), rnd.uniform(870, H), rnd.uniform(3, 6), "#d6b57c")
    for x, y, col in ((260, 980, "#ffc9c9"), (1180, 1030, "#ffe066"), (1560, 960, "#d0bfff"), (720, 1050, "#ffffff")):
        p.poly([(x - 30, y + 18), (x, y - 26), (x + 30, y + 18)], col, OL, 3)
        for d in (-14, 0, 14):
            p.line([(x, y - 22), (x + d, y + 16)], OL, 2)
    # rocher
    p.poly([(1720, 860), (1790, 780), (1880, 770), (1920, 800), (1920, 880)], "#6c7385", OL, 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ effets
@lru_cache(None)
def _glow(r=14):
    p = Pen(4 * r, 4 * r, 2)
    p.circ(2 * r, 2 * r, 2 * r, (255, 240, 120, 70))
    p.circ(2 * r, 2 * r, r * 0.6, "#fff59d")
    return p.done()


def night_fx(F, S, t):
    rnd = random.Random(4 + S.idx)
    for i in range(10):
        x, y = rnd.uniform(60, W - 60), rnd.uniform(40, 560)
        a = 0.5 + 0.5 * math.sin(t * rnd.uniform(1.5, 3.0) + i)
        F.put(art.mini_star(int(rnd.uniform(18, 32)), "#fff3bf"), x, y, alpha=0.3 + 0.6 * a, rot=(t * 25 + i * 30) % 360)
    for i in range(8):
        x0, y0 = rnd.uniform(200, W - 200), rnd.uniform(760, 1000)
        x = x0 + 60 * math.sin(t * 0.6 + i)
        y = y0 + 40 * math.sin(t * 0.9 + i * 1.7)
        F.put(_glow(), x, y, alpha=0.3 + 0.6 * (0.5 + 0.5 * math.sin(t * 3 + i)))


def day_fx(F, S, t):
    drift_clouds(F, t, 2, 150, seed=4, scale=0.6)
    butterflies(F, t, [(380, 640), (1250, 700)], seed=3)


def moon_fx(F, S, t):
    """Sur la Lune : étoiles qui scintillent et la petite fusée qui passe."""
    space_fx(F, S, t)


def beach_fx(F, S, t):
    rnd = random.Random(8)
    for i in range(14):   # scintillements sur la mer
        x, y = rnd.uniform(0, W), rnd.uniform(570, 780)
        a = max(0, math.sin(t * 2.2 + i * 1.3))
        F.put(art.mini_star(22, "#ffffff"), x, y, alpha=0.8 * a)


# ================================================================ 0. intro
def intro_fx(F, S, t):
    night_fx(F, S, t)
    # petites lunes qui changent de forme, en haut
    for i, f in enumerate((0.12, 0.25, 0.5, 0.75, 0.88)):
        t0 = 0.8 + i * 0.25
        if t < t0:
            continue
        k = back_out(prog(t, t0, 0.5), 2.0)
        F.put(moon_phase(f, 110), 820 + i * 170, 330 + math.sin(t * 1.5 + i) * 10, sc=max(0.05, k))
    for i, (fn, x, sc, fl) in enumerate(((LAPIN, 1000, 0.36, False), (CHOUETTE, 1420, 0.4, True), (CRABE, 1760, 0.36, True))):
        t0 = 1.6 + i * 0.4
        if t < t0:
            continue
        k = back_out(prog(t, t0, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, H - 30 - hop + (1 - k) * 300, sc, rot=rot, flip=fl, anchor="b", sx=sx, sy=sy)


s_intro = intro2("La Lune et ses secrets", [
    "Pourquoi la Lune change-t-elle de forme ? Et pourquoi a-t-elle des trous partout ?",
    "Bonsoir, c'est Mini ! Ce soir, on lève les yeux vers le ciel. À la fin de la vidéo, tu sauras tous les secrets de la Lune !",
    "Et c'est la Lune elle-même, avec ses amis les animaux, qui va te répondre. On y va ?",
], lambda: bg_meadow(0), title_cue=1, extras=intro_fx, title_ol="#5f3dc4")

# ================================================================ 1. pourquoi la Lune brille
q_shine = talk2("POURQUOI LA LUNE BRILLE ?", [
    ("mini", "Première grande question : pourquoi la Lune brille-t-elle dans la nuit ? Demandons-le-lui ! Coucou Lunette !"),
    ("lune", "Bonsoir les enfants ! Je suis Lunette, la Lune. Et j'ai un secret : je ne brille pas toute seule !"),
    ("lune", "C'est la lumière du Soleil qui arrive sur moi et qui rebondit jusqu'à tes yeux, un peu comme sur un miroir."),
    ("sol", "Eh oui ! C'est moi, Sol, qui l'éclaire. Moi, je suis une étoile : je fabrique ma propre lumière."),
    ("mini", "Et toi, Lunette, tu es loin de nous ?"),
    ("lune", "Environ trois cent quatre-vingt-quatre mille kilomètres ! En voiture, sans jamais s'arrêter, il faudrait à peu près six mois pour venir me voir."),
    ("lune", "Je suis environ quatre fois plus petite que la Terre. Et je tourne autour d'elle, comme une fidèle amie."),
], lambda: bg_space(1), {
    "sol": who("sol", x=330, y=700, sc=0.85),
    "lune": who("lune", x=820, y=960, sc=0.95),
}, extras=space_fx, lab_bg="#5f3dc4", chips_x=1440, chips_y0=330,
    chip_items=[(2, "Lumière du Soleil = miroir", "#f08c00"), (5, "384 000 km", "#5f3dc4"),
                (6, "4 fois plus petite que la Terre", "#1c7ed6")])

# ================================================================ 2. pourquoi la Lune change de forme
PHASES = [(0.0, "Nouvelle lune"), (0.13, "Croissant"), (0.25, "Premier quartier"), (0.5, "Pleine lune"),
          (0.75, "Dernier quartier")]
PH_COL = ["#495057", "#f08c00", "#1c7ed6", "#e8590c", "#7048e8"]


def phases_actor(world, S, t, shift):
    if shift > 0:   # pendant l'astuce : la rangée s'efface, une Lune « C » et une Lune « D » arrivent à gauche
        for j, (f, txt, col) in enumerate(((0.87, "C : décroît", "#7048e8"), (0.25, "D : croît", "#e8590c"))):
            x, y = 360, 330 + j * 380
            k = back_out(clamp(shift * 1.4 - j * 0.3), 2.0)
            world.put(moon_phase(f, 230), x, y + math.sin(t * 2 + j) * 8, sc=max(0.05, k))
            world.put(label(txt, 50, col), x, y + 150, sc=max(0.05, k))
    if shift >= 1:
        return
    for i, (f, name) in enumerate(PHASES):
        t0 = S.cue(i + 2) - 0.15
        if t < t0:
            continue
        x = 250 + i * 355
        kk = back_out(prog(t, t0, 0.55), 2.2)
        sx, sy, rot, hop = dance_params(S, t, 0.4, i * 0.2)
        world.put(moon_phase(f, 250, f == 0.5), x, 500 - hop * 0.5 + (1 - kk) * 200, sc=max(0.05, kk), alpha=1 - shift)
        world.put(label(name, 44, PH_COL[i]), x, 700, sc=max(0.05, kk), alpha=1 - shift)


q_phases = topic2("POURQUOI LA LUNE CHANGE DE FORME ?", [
    "Deuxième question : pourquoi la Lune change-t-elle de forme ? Un soir elle est toute ronde, un autre soir, c'est un petit croissant !",
    "En vrai, Lunette est toujours ronde comme un ballon. Le Soleil éclaire seulement une moitié d'elle. Et comme elle tourne autour de la Terre, on voit un morceau plus ou moins grand de cette moitié éclairée.",
    "Quand on ne la voit presque pas, c'est la nouvelle lune.",
    "Puis un fin croissant apparaît…",
    "Le premier quartier : une demi-lune !",
    "La pleine lune, toute ronde !",
    "Puis le dernier quartier, et ça recommence.",
    "Ce grand tour dure environ vingt-neuf jours et demi : presque un mois !",
    "Et voici une astuce rigolote. La Lune est une menteuse ! Quand elle dessine un C, elle ne croît pas : elle décroît. Et quand elle dessine un D, elle ne décroît pas : elle croît !",
], lambda: bg_meadow(3), phases_actor, extras=night_fx, lab_bg="#7048e8",
    fact=(8, "En France, au Maroc ou au Québec : une Lune en forme de C décroît, une Lune en forme de D croît. La Lune est une menteuse !"))

# ================================================================ 3. la Lune le jour
q_day = talk2("POURQUOI VOIT-ON LA LUNE LE JOUR ?", [
    ("pompon", "Mini ! Mini ! Regarde là-haut ! Il fait jour… et pourtant, la Lune est dans le ciel !"),
    ("mini", "Bien vu ! Mais qui es-tu, toi ?"),
    ("pompon", "Je suis Pompon, le lapin ! J'habite dans le terrier, juste là. Et j'adore regarder le ciel."),
    ("lune", "Coucou Pompon ! Je ne suis pas seulement là la nuit. Très souvent, je suis aussi dans le ciel pendant la journée !"),
    ("lune", "Je suis assez brillante pour que tu me voies, même quand Sol éclaire tout. Je parais juste un peu plus pâle."),
    ("mini", "Alors demain, cherche la Lune dans le ciel le matin ou l'après-midi ! Mais attention : on ne regarde jamais le Soleil en face, ça abîme les yeux."),
    ("pompon", "Promis ! Moi, je regarde seulement Lunette !"),
], lambda: bg_meadow(2), {
    "pompon": who("pompon", x=460, y=1010, sc=0.78),
    "lune": who("lune", x=900, y=420, sc=0.6),
}, extras=day_fx, lab_bg="#1c7ed6", chips_x=1420, chips_y0=330,
    chip_items=[(3, "La Lune aussi le jour !", "#1c7ed6"), (5, "Jamais le Soleil en face", "#e03131")])

# ================================================================ 4. les cratères
q_craters = talk2("POURQUOI LA LUNE A DES TROUS ?", [
    ("mini", "Et maintenant, on s'envole… jusque sur la Lune ! Regarde le sol : il y a des trous partout !"),
    ("lune", "Ce sont mes cratères ! Il y a très, très longtemps, des pierres venues de l'espace sont tombées sur moi. Boum ! Chacune a laissé un grand trou rond."),
    ("mini", "Mais sur la Terre, on n'en voit presque pas. Pourquoi ?"),
    ("lune", "Parce que chez moi, il n'y a pas d'air. Donc pas de vent, pas de pluie, pas de rivière pour effacer les trous. Ils restent là pendant des millions d'années !"),
    ("terre", "C'est vrai ! Chez moi, Terra, le vent et la pluie effacent les traces petit à petit."),
    ("mini", "Et tout à l'heure, reste bien avec nous : il y aura le grand quiz de la Lune !"),
], lambda: bg_moonland(0), {
    "lune": who("lune", x=520, y=760, sc=0.9),
    "terre": who("terre", x=1580, y=330, sc=0.55, voice="moyen"),
}, extras=moon_fx, lab_bg="#495057", chips_x=1260, chips_y0=480, mini_pos=(W - 160, H - 140),
    chip_items=[(1, "Cratère = trou de pierre", "#495057"), (3, "Pas d'air, pas de vent", "#1c7ed6")])

# ================================================================ 5. sauter sur la Lune
q_jump = talk2("POURQUOI ON SAUTE HAUT SUR LA LUNE ?", [
    ("pompon", "Hop, hop ! Coucou ! C'est encore moi, Pompon… en astronaute !"),
    ("mini", "Pompon ! Tu es venu jusque sur la Lune ? Et pourquoi tu sautes aussi haut ?"),
    ("pompon", "Parce qu'ici, tout est beaucoup plus léger ! La Lune attire les choses environ six fois moins fort que la Terre."),
    ("mini", "Alors ici, un petit saut d'enfant devient un saut de géant !"),
    ("pompon", "Et tu sais quoi, Mini ? Des humains sont vraiment venus ici !"),
    ("mini", "Oui ! La première fois, c'était en mille neuf cent soixante-neuf. En tout, douze astronautes ont marché sur la Lune. Et regarde : comme il n'y a pas de vent, des traces de leurs pas sont sûrement encore là !"),
    ("pompon", "Moi aussi, je laisse mes empreintes de lapin !"),
], lambda: bg_moonland(1), {
    "pompon": dict(who("pompon"), fn=LAPIN_ASTRO, x=520, y=1000, sc=0.78, enter=("c0", -300, 1.4)),
}, extras=moon_fx, lab_bg="#d6336c", chips_x=1350, chips_y0=330,
    chip_items=[(2, "6 fois plus léger !", "#d6336c"), (5, "1969 : premiers pas", "#1c7ed6"),
                (5, "12 astronautes", "#f08c00")])

# ================================================================ 6. les marées
q_tide = talk2("POURQUOI LA MER MONTE ET DESCEND ?", [
    ("mini", "Retour sur la Terre, au bord de la mer. Chut… quelqu'un se promène sur le sable."),
    ("crabe", "Clic clac ! Bonsoir ! Je suis Crabouille, le crabe ! Tu sais que la mer bouge tous les jours ?"),
    ("crabe", "Elle monte tout doucement sur la plage : c'est la marée haute. Puis elle redescend : c'est la marée basse."),
    ("mini", "Et c'est grâce à qui ?"),
    ("lune", "Grâce à moi ! Je tire très doucement sur l'eau des océans, comme un aimant invisible. Ça fait gonfler la mer, d'un côté de la Terre puis de l'autre."),
    ("crabe", "Sur beaucoup de plages, la mer monte et descend environ deux fois par jour. Et à marée basse, je trouve plein de bonnes choses à grignoter sur le sable mouillé !"),
    ("lune", "Et Sol m'aide un petit peu, lui aussi !"),
], bg_beach, {
    "lune": who("lune", x=880, y=430, sc=0.6),
    "crabe": who("crabe", x=450, y=1020, sc=0.75),
}, extras=beach_fx, lab_bg="#1971c2", chips_x=1420, chips_y0=330,
    chip_items=[(2, "Marée haute, marée basse", "#1971c2"), (4, "La Lune tire sur l'eau", "#5f3dc4"),
                (5, "Environ 2 fois par jour", "#e8590c")])

# ================================================================ 7. toujours la même face
q_face = talk2("POURQUOI ON NE VOIT PAS SON DOS ?", [
    ("mini", "Voici une question très maligne : pourquoi voit-on toujours le même côté de la Lune ?"),
    ("terre", "Je peux répondre ! Moi, Terra, je regarde Lunette depuis toujours… et je vois toujours son visage, jamais son dos !"),
    ("lune", "C'est parce que je tourne sur moi-même exactement une fois pendant que je fais le tour de la Terre. Alors je lui montre toujours la même face."),
    ("mini", "Essaie avec un adulte : fais le tour d'une chaise en la regardant tout le temps. Tu verras que toi aussi, tu as tourné sur toi-même !"),
    ("lune", "Et mon dos n'est pas toujours dans le noir : Sol l'éclaire aussi, chacun son tour !"),
], lambda: bg_space(3), {
    "terre": who("terre", x=400, y=960, sc=1.05),
    "lune": who("lune", x=1100, y=1000, sc=0.6),
}, extras=space_fx, lab_bg="#1c7ed6", fact_cx=1270,
    fact=(3, "La Lune tourne sur elle-même en même temps qu'elle fait le tour de la Terre : on voit toujours sa même face !"))

# ================================================================ 8. un lapin dans la Lune ?
def bunny_fx(F, S, t):
    night_fx(F, S, t)


q_bunny = talk2("Y A-T-IL UN LAPIN DANS LA LUNE ?", [
    ("mini", "Dernière grande question… C'est la pleine lune ! Regarde ses grandes taches grises."),
    ("chouette", "Bonsoir ! C'est moi, Chouquette ! La nuit, je regarde souvent Lunette. Et dans ses taches, moi, je vois un visage !"),
    ("pompon", "Un visage ? Moi, je vois un lapin ! Avec de grandes oreilles, comme moi !"),
    ("lune", "Hi hi ! Mes taches sont de grandes plaines de roche sombre. Il y a très longtemps, de la lave chaude a coulé puis refroidi, et elle est devenue toute foncée."),
    ("lune", "On les appelle des mers… mais il n'y a pas une goutte d'eau dedans !"),
    ("mini", "Partout dans le monde, les enfants y voient des formes différentes : un visage, un lapin… Et toi, que vois-tu ?"),
], lambda: bg_meadow(1), {
    "chouette": who("chouette", x=480, y=660, sc=0.72),
    "pompon": who("pompon", x=950, y=1010, sc=0.62, flip=True, enter=("c2", 2300, 1.6)),
    "lune": who("lune", x=1180, y=470, sc=0.8),
}, extras=bunny_fx, lab_bg="#ae3ec9", chips_x=1500, chips_y0=620,
    chip_items=[(3, "Taches = roche sombre", "#495057"), (4, "Des mers sans eau !", "#1971c2")])

# ================================================================ 9. récapitulatif
q_recap = talk2("RÉCAPITULONS !", [
    ("mini", "Récapitulons avec tous nos amis !"),
    ("lune", "Je brille grâce à la lumière du Soleil."),
    ("pompon", "Ses formes changent pendant environ un mois : ce sont les phases de la Lune."),
    ("crabe", "Elle fait monter et descendre la mer : ce sont les marées !"),
    ("chouette", "Ses trous sont des cratères, et ses taches, de la vieille lave toute sombre."),
    ("mini", "Bravo ! Et maintenant… place au quiz !"),
], lambda: bg_meadow(0), {
    "lune": who("lune", x=960, y=420, sc=0.6),
    "pompon": who("pompon", x=450, y=1010, sc=0.5),
    "crabe": who("crabe", x=960, y=1010, sc=0.5),
    "chouette": who("chouette", x=1430, y=1010, sc=0.5),
}, extras=night_fx, lab_bg="#2b8a3e", mini_pos=(W - 150, 200))

# ================================================================ quiz
q1 = quiz2(1, "Pourquoi la Lune brille-t-elle ?", ["Elle a une lampe", "Le Soleil l'éclaire", "Elle est en feu"], 1, [
    "Question numéro un ! Pourquoi la Lune brille-t-elle ? Elle a une lampe, le Soleil l'éclaire, ou elle est en feu ?",
    "Le Soleil l'éclaire ! Sa lumière rebondit sur la Lune comme sur un miroir.",
])
q2 = quiz2(2, "Le tour des phases dure…", ["Un jour", "Environ un mois", "Un an"], 1, [
    "Question numéro deux ! Le tour de toutes les phases de la Lune dure… un jour, environ un mois, ou un an ?",
    "Environ un mois ! Vingt-neuf jours et demi, exactement.",
])
q3 = quiz2(3, "Qui fait monter la mer ?", ["La Lune", "Les poissons", "Les nuages"], 0, [
    "Dernière question ! Qui fait monter et descendre la mer ? La Lune, les poissons, ou les nuages ?",
    "La Lune ! Crabouille te dit merci : les marées, c'est son moment préféré.",
])

s_out = outro2([
    "Bravo ! Maintenant, la Lune n'a plus de secrets pour toi.",
    "Ce soir, avec un adulte, regarde par la fenêtre : est-ce un C, un D, ou une pleine lune ? Lunette, Pompon, Chouquette et Crabouille te font un grand coucou !",
    "À bientôt sur MiniWonder, pour une nouvelle grande question !",
], lambda: bg_meadow(0), parade=[(lambda b: lapin(b), 0.36), (lambda b: _chouette(b), 0.42),
                                 (lambda b: planet("lune", b), 0.5), (lambda b: crabe(b), 0.4)], extras=night_fx)

SCENES = [s_intro, q_shine, q_phases, q_day, q_craters, q_jump, q_tide, q_face, q_bunny, q_recap, q1, q2, q3, s_out]

STYLE = 3  # len(published.videos) % 4 (7 vidéos publiées)

if __name__ == "__main__":
    import sys
    only = set(map(int, sys.argv[1:])) if len(sys.argv) > 1 else None
    render_video("MiniWonder_08_La_Lune", SCENES, "/home/claude/mw/out/lune",
                 music_fn=music_for(SCENES, STYLE), sfx_fn=music2.sfx, music_gain=0.5, duck_depth=0.6, only=only)
