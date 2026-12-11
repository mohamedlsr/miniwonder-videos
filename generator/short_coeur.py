"""Short 12 (devinette) : « Qui suis-je ? » le cœur. Un mystérieux habitant de ton corps se cache en ombre ;
trois animaux donnent chacun un indice : Truffe le chien (boum-boum quand il court), Zéphyr le colibri (jusqu'à
1 200 battements par minute) et Octave le poulpe (il en a trois !). Puis Boumi le cœur (vidéo « Le cœur et le
sang ») se révèle."""
import os
os.environ["MW_VERTICAL"] = "1"
import math, random
from PIL import Image
from kit_short import *
from kit2 import _ring_bg
import art
from art import Pen
from ep23_coeur import boumi, colibri, tick, CLOCK, pulse_now
from ep05_cinq_sens import chien
from ep07_ocean import poulpe, _bubble

STYLE = 3  # len(published.shorts) % 4 (11 Shorts publiés)
OL = "#3a2e2a"


# ================================================================ petits dessins
@lru_cache(None)
def heart_icon(col="#ff6b81", size=90):
    p = Pen(size, size, 2)
    s = size / 100
    p.circ(32 * s, 38 * s, 22 * s, col)
    p.circ(68 * s, 38 * s, 22 * s, col)
    p.poly([(11 * s, 45 * s), (50 * s, 90 * s), (89 * s, 45 * s), (50 * s, 30 * s)], col)
    return p.done()


@lru_cache(None)
def flower_sp(col, r=46):
    p = Pen(int(r * 4), int(r * 4), 2)
    c = r * 2
    for k in range(5):
        a = k * 2 * math.pi / 5 - math.pi / 2
        p.ell(c + r * 0.9 * math.cos(a), c + r * 0.9 * math.sin(a), r * 0.7, r * 0.7, col, OL, 3)
    p.circ(c, c, r * 0.5, "#ffe066", OL, 3)
    return p.done()


# ================================================================ décors verticaux
@lru_cache(None)
def bg_corps(v=0, hearts=True):
    """Intérieur douillet du corps : dégradé rose, grosses bulles douces et (après la révélation) petits cœurs."""
    top, bot = (("#ffc2d4", "#fff0f6"), ("#d0bfff", "#fff0f6"))[v]
    img = to_img(vgrad(top, bot))
    p = Pen(W, H, 2)
    rnd = random.Random(40 + v)
    for _ in range(14):
        r = rnd.uniform(50, 140)
        p.circ(rnd.uniform(0, W), rnd.uniform(0, H), r, (255, 255, 255, 70))
    # tuyaux du sang stylisés (courbes douces) en bas
    for k, col in enumerate(("#ffa8a8", "#a5d8ff")):
        pts = [(x, 1250 + k * 70 + 40 * math.sin(x / 160 + k)) for x in range(-20, W + 40, 20)]
        p.stroke(pts, col, 34, 34)
    p.rect(0, 1380, W, H, 0, (255, 255, 255, 120))
    img.alpha_composite(p.done())
    for _ in range(12 if hearts else 0):
        hc = heart_icon(rnd.choice(("#ff8fab", "#ffb3c6", "#f783ac")), int(rnd.uniform(50, 90)))
        img.alpha_composite(hc, (int(rnd.uniform(0, W - 90)), int(rnd.uniform(560, 1150))))
    return img.convert("RGB")


@lru_cache(None)
def bg_parc():
    img = to_img(vgrad("#8fd3ff", "#e7f8ff"))
    img.alpha_composite(art.sun(170, face=False), (820, 640))
    p = Pen(W, H, 2)
    hills(p, 1150, 50, "#b2f2bb", 4, 0.9)
    # arbre rond
    p.rect(120, 880, 170, 1220, 12, "#a0522d", OL, 4)
    for dx, dy, r in ((0, 0, 120), (-80, 60, 90), (85, 55, 95)):
        p.circ(145 + dx, 860 + dy, r, "#51cf66", OL, 4)
    hills(p, 1240, 30, "#8ce99a", 9, 1.4)
    p.rect(0, 1330, W, H, 0, "#69db7c")
    # chemin
    p.poly([(430, H), (650, H), (600, 1330), (520, 1330)], "#ffe8cc")
    rnd = random.Random(3)
    for _ in range(24):
        x, y = rnd.uniform(0, W), rnd.uniform(1360, H - 20)
        for k in range(3):
            p.line([(x + k * 7, y), (x + k * 7 + rnd.uniform(-5, 5), y - rnd.uniform(12, 24))], "#2b8a3e", 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_fleurs():
    """Jardin tropical : ciel chaud, grandes feuilles, fleurs roses et orange."""
    img = to_img(vgrad("#ffd8a8", "#fff9db"))
    p = Pen(W, H, 2)
    rnd = random.Random(8)
    for i in range(7):  # grandes feuilles sur les côtés
        side = i % 2
        x0 = -40 if side == 0 else W + 40
        y0 = 700 + i * 140
        a = (-0.5 if side == 0 else math.pi + 0.5) + rnd.uniform(-0.2, 0.2)
        L = rnd.uniform(320, 420)
        xe, ye = x0 + L * math.cos(a), y0 + L * math.sin(a)
        mx, my = (x0 + xe) / 2, (y0 + ye) / 2
        nx, ny = -math.sin(a) * 70, math.cos(a) * 70
        p.poly([(x0, y0), (mx + nx, my + ny), (xe, ye), (mx - nx, my - ny)], "#40c057" if i % 3 else "#2f9e44", OL, 4)
        p.line([(x0, y0), (xe, ye)], "#2b8a3e", 4)
    p.rect(0, 1420, W, H, 0, "#94d82d")
    hills(p, 1415, 16, "#94d82d", 5, 2.0)
    img.alpha_composite(p.done())
    for x, y, col in ((150, 1250, "#f06595"), (900, 1180, "#ff922b"), (820, 1520, "#f06595"), (230, 1600, "#ff922b"),
                      (520, 1700, "#e64980")):
        fs = flower_sp(col)
        img.alpha_composite(fs, (x - fs.width // 2, y - fs.height // 2))
    return img.convert("RGB")


@lru_cache(None)
def bg_mer():
    img = to_img(vgrad("#66d9e8", "#1864ab"))
    p = Pen(W, H, 2)
    for i in range(6):  # rayons de lumière
        x = 80 + i * 190
        p.poly([(x, 0), (x + 90, 0), (x + 220, 1300), (x + 140, 1300)], (255, 255, 255, 28))
    p.rect(0, 1450, W, H, 0, "#f4d58d")
    hills(p, 1445, 22, "#f4d58d", 6, 1.5)
    rnd = random.Random(12)
    for x, col in ((90, "#ff8787"), (980, "#b197fc"), (300, "#ffa94d")):
        for k in range(4):  # coraux en branches
            a = -math.pi / 2 + (k - 1.5) * 0.35
            p.stroke([(x, 1480), (x + 120 * math.cos(a), 1480 + 160 * math.sin(a))], col, 26, 26)
    for _ in range(10):
        p.ell(rnd.uniform(0, W), rnd.uniform(1520, H - 20), rnd.uniform(16, 34), 10, "#e9c46a")
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ personnages
@lru_cache(None)
def ombre(blink=False, mouth_state="smile"):
    """Le mystère : une grosse bulle violette avec un point d'interrogation, qui cache la forme de Boumi."""
    p = Pen(600, 600, 2)
    for k in range(8):   # bord ondulé comme un nuage
        a = k * math.pi / 4
        p.circ(300 + 175 * math.cos(a), 300 + 175 * math.sin(a), 95, "#7048e8", OL, 5)
    p.circ(300, 300, 210, "#7048e8")
    for k in range(5):   # petites étoiles brillantes
        a = k * 2 * math.pi / 5 + 0.4
        p.circ(300 + 150 * math.cos(a), 300 + 150 * math.sin(a), 9, "#e5dbff")
    art.mouth(p, 300, 445, 22, mouth_state)
    sp = p.done()
    q = word_sprite("?", 230, "#ffd43b", "#3b1f9e")
    sp.alpha_composite(q, (int(sp.width / 2 - q.width / 2), int(285 - q.height / 2)))
    return sp


BOUMI = lambda b=False, m="smile": boumi(b, m, pulse_now())
OMBRE = lambda b=False, m="smile": ombre(b, m)
ZEPHYR = lambda b=False, m="smile": colibri(b, m, int(CLOCK["t"] * 24) % 2)
TRUFFE = lambda b=False, m="smile": chien(b, m)
OCTAVE = lambda b=False, m="smile": poulpe(b, m, 0)

MYST = dict(fn=OMBRE, x=W / 2, y=1430, sc=1.0, voice=(1.0, 1.14), name="???", tag="#5f3dc4")
BOUM = dict(fn=BOUMI, x=W / 2 - 60, y=1430, sc=1.15, voice=(1.0, 1.14), name="Boumi le cœur", tag="#e03131")
TRUF = dict(fn=TRUFFE, x=W / 2 - 40, y=1440, sc=1.0, voice=(1.02, 1.05), name="Truffe le chien", tag="#e8590c")
ZEPH = dict(fn=ZEPHYR, x=W / 2 - 40, y=1250, sc=1.25, voice=(0.9, 1.42), name="Zéphyr le colibri", tag="#0ca678")
OCTA = dict(fn=OCTAVE, x=W / 2 - 40, y=1440, sc=1.0, voice="moyen", name="Octave le poulpe", tag="#845ef7")


# ================================================================ effets
def pop(F, sp, x, y, t, t0, sc=1.0, rot=0.0):
    if t < t0:
        return
    k = back_out(prog(t, t0, 0.5), 2.2)
    F.put(sp, x, y, sc=max(0.05, k * sc), rot=rot)


def floating_hearts(F, t, n=8, seed=1, shape=None):
    rnd = random.Random(seed)
    sp = shape or heart_icon("#ff6b81", 70)
    for i in range(n):
        u = (t * 0.08 + rnd.random()) % 1.0
        x = rnd.uniform(60, W - 60) + 30 * math.sin(t * 1.5 + i)
        F.put(sp, x, 1300 - u * 1000, alpha=min(1.0, (1 - u) * 3) * 0.8,
              rot=math.sin(t * 2 + i) * 12)


@lru_cache(None)
def qbubble(col="#b197fc"):
    return word_sprite("?", 64, "#ffffff", col)


def fx_intro(F, S, t):
    floating_hearts(F, t, 8, 1, qbubble())
    pop(F, word_sprite("QUI SUIS-JE ?", 104, "#ffffff", "#5f3dc4"), W / 2, 330, t, 0.9, 1.0, math.sin(t * 2.5) * 3)
    pop(F, label("Je suis dans ton corps !", 54, "#d6336c"), W / 2, 500, t, S.cue(1) - 0.1, 1.0,
        math.sin(t * 2.2) * 2)


def fx_run(F, S, t):
    drift_clouds(F, t, 2, 330, seed=5, scale=0.5)
    t0 = S.cue(0) + 0.5
    if t > t0:   # « BOUM ! » qui sautent au rythme d'un cœur rapide
        for i in range(3):
            ph = ((t - t0) * 2.2 + i / 3) % 1
            F.put(word_sprite("BOUM !", 70, "#ffffff", "#e03131"), 260 + i * 280, 560 - ph * 60,
                  sc=0.8 + 0.4 * math.exp(-ph * 6), alpha=min(1.0, (1 - ph) * 2.5))


def fx_fast(F, S, t):
    t0 = S.cue(0) + 0.3
    if t > t0:
        k = clamp((t - t0) / 3.0)
        n = int(1200 * ease_out(k))
        pop(F, word_sprite(f"{n:,}".replace(",", " "), 120, "#ffffff", "#0ca678"), W / 2, 430, t, t0, 1.0,
            math.sin(t * 3) * 2)
        pop(F, label("fois par minute !", 56, "#087f5b"), W / 2, 580, t, t0 + 0.4, 1.0)
    for i in range(6):   # petites fleurs qui tournent autour
        a = t * 0.8 + i * math.pi / 3
        F.put(flower_sp("#f06595" if i % 2 else "#ffa94d", 22), W / 2 + 430 * math.cos(a), 760 + 90 * math.sin(a),
              rot=(t * 50) % 360, alpha=0.9)


def fx_three(F, S, t):
    rnd = random.Random(5)
    for i in range(12):
        ph = (t * 0.2 + i / 12) % 1
        x = rnd.uniform(80, W - 80) + 20 * math.sin(t * 2 + i)
        F.put(_bubble(int(rnd.uniform(14, 30))), x, 1350 - ph * 1100, alpha=min(1.0, (1 - ph) * 3))
    t0 = S.cue(0) + 0.6
    for i in range(3):
        pop(F, word_sprite("?", 150, "#ffffff", "#e03131"), W / 2 + (i - 1) * 220, 470, t, t0 + i * 0.35, 1.0 + 0.1 * math.sin(t * 7 + i),
            math.sin(t * 3 + i) * 6)
    pop(F, word_sprite("3 !", 110, "#ffd43b", "#845ef7"), W / 2, 640, t, t0 + 1.3, 1.0, math.sin(t * 3) * 4)


def fx_guess(F, S, t):
    floating_hearts(F, t, 6, 4, qbubble("#f783ac"))
    c0 = S.end(0) + 0.15
    c1 = S.cue(1) - 0.2
    if c0 <= t < c1:
        rem = c1 - t
        n = max(1, min(3, int(math.ceil(rem - 0.2))))
        F.put(_ring_bg(), W / 2, 420)
        F.put(big_num(n), W / 2, 415, sc=0.85 * (1 + 0.35 * ((rem - 0.2) % 1) ** 3))


def fx_reveal(F, S, t):
    sparkle_burst(F, W / 2, 1000, t, 0.6, 14, 320, seed=4)
    confetti_burst(F, W / 2, 700, t, 0.7, 80, seed=7)
    pop(F, word_sprite("LE CŒUR !", 116, "#ffffff", "#e03131"), W / 2, 340, t, 0.9, 1.0, math.sin(t * 2.5) * 3)
    t1 = S.cue(1) - 0.1
    if t > t1:
        pop(F, label("grand comme ton poing", 52, "#c2255c"), W / 2, 520, t, t1, 1.0, math.sin(t * 2) * 2)


def fx_end(F, S, t):
    floating_hearts(F, t, 10, 9)
    confetti_burst(F, W / 2, 600, t, 0.6, 70, seed=11)
    pop(F, label("Pourquoi le cœur bat ?", 56, "#2b8a3e"), W / 2, 420, t, S.cue(1) - 0.2, 1.0, math.sin(t * 2) * 2)


def sfx_guess(S):
    c0, c1 = S.end(0) + 0.15, S.cue(1) - 0.2
    return [("tick", c0 + 0.2), ("drumroll", c1 - 1.3), ("fanfare", c1)]


V = dict(chips_x=W / 2, chips_y0=1560, mini_pos=(W - 140, H - 150))

SCENES = [
    talk2("DEVINETTE !", [
        ("mini", "Devinette ! Quelqu'un se cache… dans ton corps ! Trois animaux vont te donner un indice."),
        ("myst", "Coucou ! Écoute bien, et devine qui je suis !"),
    ], lambda: bg_corps(0, False), {"myst": MYST}, extras=tick(fx_intro, 1.2), lab_bg="#5f3dc4", **V),
    talk2("INDICE 1", [
        ("truffe", "Wouf ! Moi, c'est Truffe. Quand je cours très vite, il fait boum-boum-boum dans ma poitrine !"),
    ], bg_parc, {"truffe": TRUF}, extras=tick(fx_run, 2.0), lab_bg="#e8590c",
        chip_items=[(0, "Il fait boum-boum", "#e8590c")], **V),
    talk2("INDICE 2", [
        ("zephyr", "Moi, je suis Zéphyr, le colibri ! Quand je vole, le mien bat jusqu'à mille deux cents fois "
                   "par minute !"),
    ], bg_fleurs, {"zephyr": ZEPH}, extras=tick(fx_fast, 1.2), lab_bg="#0ca678",
        chip_items=[(0, "Il bat très vite", "#0ca678")], **V),
    talk2("INDICE 3", [
        ("octave", "Et moi, Octave le poulpe… j'en ai trois ! Oui, trois !"),
    ], bg_mer, {"octave": OCTA}, extras=tick(fx_three, 1.2), lab_bg="#845ef7",
        chip_items=[(0, "Le poulpe en a trois", "#845ef7")], **V),
    talk2("ALORS ?", [
        ("mini", "À toi ! Qui suis-je ?"),
        3.2,
        ("myst", "Je me montre…"),
    ], lambda: bg_corps(1, False), {"myst": MYST}, extras=tick(fx_guess, 1.2), lab_bg="#d6336c", sfx=sfx_guess, **V),
    talk2("C'EST MOI !", [
        ("boumi", "Je suis Boumi, ton cœur !"),
        ("boumi", "Je suis à peu près grand comme ton poing, et je bats jour et nuit, sans jamais m'arrêter !"),
    ], lambda: bg_corps(0), {"boumi": BOUM}, extras=tick(fx_reveal, 1.2), lab_bg="#e03131", **V),
    talk2("BRAVO !", [
        ("mini", "Bravo ! Pose ta main sur ta poitrine : tu le sens battre ?"),
        ("zephyr", "Découvre tous les secrets de Boumi dans la vidéo sur le cœur !"),
    ], lambda: bg_corps(1), {"boumi": dict(BOUM, x=330, sc=0.85),
                             "zephyr": dict(ZEPH, x=760, y=1180, sc=0.85, enter=("c1", 1400, 1.0))},
        extras=tick(fx_end, 1.2), lab_bg="#2b8a3e", last=True, **V),
]

if __name__ == "__main__":
    render_short("MiniWonder_Short_12_Coeur", SCENES, "/home/claude/mw/out/short12", STYLE)
