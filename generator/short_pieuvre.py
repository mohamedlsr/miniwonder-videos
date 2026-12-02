"""Short 05 (3-faits) : la pieuvre. Octave le poulpe (personnage de la vidéo « Les animaux de l'océan ») dit lui-même
ses 3 faits : pas d'os, trois cœurs et sang bleu, des ventouses qui goûtent. Puis un petit quiz."""
import os
os.environ["MW_VERTICAL"] = "1"
import math, random
from kit_short import *
import art
from art import Pen, eye, cheek, bezier

STYLE = 0  # len(published.shorts) % 4
OL = "#3a2e2a"


# ================================================================ décor vertical : récif de corail
@lru_cache(None)
def bg_recif(v=0):
    top, bot, sand = (("#66e0f0", "#1488c8", "#f6dfa8"), ("#7ee8d4", "#1971c2", "#efd3a0"),
                      ("#8fe3f5", "#2b8fc4", "#f3dcae"))[v]
    img = to_img(vgrad(top, bot))
    p = Pen(W, H, 2)
    for i, x in enumerate((120, 420, 760, 1020)):
        p.poly([(x - 50, 0), (x + 50, 0), (x + 220 + i * 15, H), (x + 30 + i * 15, H)], (255, 255, 255, 32))
    rnd = random.Random(60 + v)
    hills(p, 1310, 28, sand, 7 + v, 1.3)
    p.rect(0, 1335, W, H, 0, sand)
    for _ in range(50):
        p.circ(rnd.uniform(0, W), rnd.uniform(1330, H), rnd.uniform(3, 7), "#e0c285")
    corals = (("#ff8787", "#ffa94d", "#b197fc"), ("#da77f2", "#ff922b", "#74c0fc"), ("#ffa94d", "#ff8787", "#ffd43b"))[v]
    for bx, by, col in ((70, 1360, corals[0]), (1010, 1360, corals[1])):
        for a in (-45, -15, 15, 45):
            aa = math.radians(a - 90)
            ex, ey = bx + 130 * math.cos(aa), by + 150 * math.sin(aa)
            p.stroke(bezier((bx, by), (bx + 20 * math.cos(aa), by - 70), (ex, ey + 50), (ex, ey)), col, 26, 14, OL, 3)
            p.circ(ex, ey, 12, col, OL, 3)
    p.ell(250, 1380, 70, 42, corals[2], OL, 4)
    for k in range(3):
        p.arc(250, 1380 + k * 10, 48 - k * 12, 24 - k * 5, 190, 350, "#e8590c", 4)
    p.ell(860, 1395, 80, 48, "#adb5bd", OL, 4)
    p.ell(835, 1375, 40, 14, "#ced4da")
    for x in (20, 1060):
        p.stroke(bezier((x, 1500), (x - 40, 1250), (x + 40, 1100), (x, 950)), "#2f9e44", 24, 10, OL, 3)
    for x in (380, 700):
        p.poly([(x - 20, 1420), (x, 1388), (x + 20, 1420)], "#fff0f6", OL, 3)
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ Octave le poulpe (même dessin que la vidéo océan)
OCT_COLS = [("#b197fc", "#845ef7", "#e5dbff"), ("#ffa94d", "#f76707", "#ffe8cc"),
            ("#69db7c", "#2f9e44", "#d3f9d8"), ("#f3d9a4", "#c9a36a", "#fff9db"), ("#ff8787", "#e03131", "#ffe3e3")]


@lru_cache(None)
def poulpe(blink=False, mouth_state="smile", col=0):
    main, dark, light = OCT_COLS[col]
    p = Pen(620, 640)
    for layer in (0, 1):
        for i in range(layer, 8, 2):
            x0 = 177 + i * 38
            d = (i - 3.5) / 3.5
            ex, ey = 310 + d * 270, 610 - abs(d) * 110
            pts = bezier((x0, 380), (x0 + d * 30, 500), (ex - d * 40, ey + 30), (ex, ey), 30)
            curl = [(ex + d * 26 * (1 - math.cos(a)), ey - 26 * math.sin(a)) for a in [k * 0.35 for k in range(1, 9)]]
            p.stroke(pts + curl, dark if layer == 0 else main, 48, 14, OL, 4)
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


OCT = {"c": 0}


# ================================================================ petits objets
@lru_cache(None)
def _bubble(r):
    p = Pen(2 * r + 6, 2 * r + 6, 2)
    p.circ(r + 3, r + 3, r, (255, 255, 255, 70), (255, 255, 255, 200), 2)
    p.circ(r * 0.7 + 3, r * 0.7 + 3, r * 0.25, (255, 255, 255, 200))
    return p.done()


@lru_cache(None)
def small_fish(col):
    p = Pen(110, 70, 2)
    p.poly([(20, 35), (0, 12), (0, 58)], col, OL, 3)
    p.ell(58, 35, 42, 24, col, OL, 3)
    p.circ(80, 30, 6, "#ffffff")
    p.circ(82, 30, 3, OL)
    return p.done()


@lru_cache(None)
def heart(col, size=120):
    p = Pen(size + 12, size + 12, 2)
    s = size / 100
    pts = []
    for k in range(60):
        a = 2 * math.pi * k / 60
        x = 16 * math.sin(a) ** 3
        y = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))
        pts.append((size / 2 + 6 + x * 3 * s, size / 2 + 4 + y * 3 * s))
    p.poly(pts, col, OL, 4)
    p.ell(size * 0.33 + 6, size * 0.33, size * 0.09, size * 0.06, (255, 255, 255, 150))
    return p.done()


@lru_cache(None)
def drop_blue(size=90):
    p = Pen(size, int(size * 1.3), 2)
    r = size * 0.38
    cx, cy = size / 2, size * 1.3 - r - 6
    p.poly([(cx, 6), (cx - r * 0.95, cy - r * 0.3), (cx + r * 0.95, cy - r * 0.3)], "#1c7ed6")
    p.circ(cx, cy, r, "#1c7ed6", OL, 4)
    p.line([(cx - r * 0.95, cy - r * 0.3), (cx, 6), (cx + r * 0.95, cy - r * 0.3)], OL, 4)
    p.circ(cx - r * 0.35, cy - r * 0.2, r * 0.2, (255, 255, 255, 160))
    return p.done()


@lru_cache(None)
def rock_hole():
    """Deux rochers avec une fente étroite entre eux."""
    p = Pen(520, 260, 2)
    p.ell(130, 150, 125, 100, "#868e96", OL, 5)
    p.ell(390, 150, 125, 100, "#868e96", OL, 5)
    p.ell(100, 110, 50, 20, "#adb5bd")
    p.ell(360, 110, 50, 20, "#adb5bd")
    return p.done()


def bubbles_fx(F, S, t, n=12, seed=5):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(0, W)
        sp = rnd.uniform(40, 90)
        y = H + 40 - ((t * sp + rnd.uniform(0, H)) % (H + 80))
        if 200 < y < 1300:
            F.put(_bubble(int(rnd.uniform(7, 16))), x + 12 * math.sin(t * 1.3 + i), y)


def fish_school(F, t, y, n, col, speed, seed, direction=1):
    span = W + 600
    base = (t * speed + seed * 400) % span - 300
    for i in range(n):
        x = base - (i % 3) * 70 - (i // 3) * 40
        yy = y + (i % 3) * 40 + 8 * math.sin(t * 3 + i)
        if direction < 0:
            x = W - x
        F.put(small_fish(col), x, yy, flip=direction < 0)


def reef(F, S, t, fish=True):
    OCT["c"] = 0
    if fish:
        fish_school(F, t, 215, 5, "#ffd43b", 80, 1)
    bubbles_fx(F, S, t, seed=S.idx)


def pop(F, sp, x, y, t, t0, sc=1.0, rot=0.0):
    if t < t0:
        return
    k = back_out(prog(t, t0, 0.5), 2.2)
    F.put(sp, x, y, sc=max(0.05, k * sc), rot=rot)


def fx_squeeze(F, S, t):
    reef(F, S, t, fish=False)
    t0 = S.cue(1)
    pop(F, rock_hole(), W / 2, 450, t, t0 - 0.2, 1.0)
    if t > t0 + 0.6:
        F.put(word_sprite("Hop !", 70, "#ffffff", "#7048e8"), W / 2, 300 - 15 * math.sin(t * 5),
              sc=max(0.05, back_out(prog(t, t0 + 0.6, 0.4), 2.5)))


def fx_hearts(F, S, t):
    reef(F, S, t, fish=False)
    t0 = S.cue(1)
    for i, x in enumerate((300, 540, 780)):
        beat = 1 + 0.08 * math.sin(t * 7 + i)
        pop(F, heart("#ff6b81", 130), x, 360 + (30 if i == 1 else 0), t, t0 + i * 0.35, beat)
    t1 = S.cue(2)
    for i, x in enumerate((360, 540, 720)):
        pop(F, drop_blue(80), x, 515 + 8 * math.sin(t * 3 + i), t, t1 + 0.2 + i * 0.15, 1.0)


def fx_taste(F, S, t):
    reef(F, S, t)
    t0 = S.cue(1)
    for i, (x, y) in enumerate(((260, 470), (540, 410), (820, 470))):
        pop(F, word_sprite(("Miam !", "Slurp !", "Miam !")[i], 64, "#ffffff", "#e64980"),
            x, y, t, t0 + 0.3 + i * 0.3, 1.0, math.sin(t * 3 + i) * 6)


def fx_colors(F, S, t):
    fish_school(F, t, 215, 5, "#ffd43b", 80, 1)
    fish_school(F, t, 420, 4, "#ff8787", 60, 2, -1)
    bubbles_fx(F, S, t, seed=9)
    t0 = S.cue(1) + 0.4
    seq = [1, 2, 3, 4, 0]
    OCT["c"] = 0 if t < t0 else seq[min(len(seq) - 1, int((t - t0) / 0.7))]


def octave(x=W / 2, y=1335, sc=1.15, flip=False, enter=None):
    c = dict(fn=lambda b, m: poulpe(b, m, OCT["c"]), x=x, y=y, sc=sc, flip=flip, voice="moyen",
             name="Octave le poulpe", tag="#7048e8")
    if enter:
        c["enter"] = enter
    return {"octave": c}


V = dict(chips_x=W / 2, chips_y0=1540, mini_pos=(W - 150, H - 150))
BG0 = lambda: bg_recif(0)
BG1 = lambda: bg_recif(1)
BG2 = lambda: bg_recif(2)

SCENES = [
    talk2("3 FAITS SUR MOI !", [
        ("octave", "Coucou ! Moi, c'est Octave, le poulpe ! Voici mes trois secrets !"),
        ("mini", "Vas-y, Octave !"),
    ], BG0, octave(enter=("c0", -500, 1.2)), extras=reef, lab_bg="#7048e8", **V),
    talk2("1 · PAS D'OS !", [
        ("mini", "Un : Octave, tu as des os ?"),
        ("octave", "Pas un seul ! Je suis tout mou, alors je me faufile dans des trous tout petits !"),
    ], BG1, octave(), extras=fx_squeeze, lab_bg="#f76707", chip_items=[(1, "Pas d'os : tout mou !", "#f76707")], **V),
    talk2("2 · TROIS CŒURS", [
        ("mini", "Deux : quel est ton secret ?"),
        ("octave", "Oui ! J'ai trois cœurs ! Boum, boum, boum !"),
        ("octave", "Et mon sang n'est pas rouge… il est bleu !"),
    ], BG2, octave(), extras=fx_hearts, lab_bg="#e64980", chip_items=[(1, "3 cœurs et du sang bleu !", "#1c7ed6")], **V),
    talk2("3 · MES VENTOUSES", [
        ("mini", "Trois : et ces petits ronds sous tes bras ?"),
        ("octave", "Mes ventouses ! Elles collent… et elles goûtent aussi. Miam !"),
    ], BG0, octave(), extras=fx_taste, lab_bg="#20a4a4", chip_items=[(1, "Je goûte avec mes bras !", "#20a4a4")], **V),
    short_quiz("Combien de cœurs a le poulpe ?", ["Un cœur", "Deux cœurs", "Trois cœurs"], 2, [
        "Petit quiz ! Combien de cœurs a le poulpe ?",
        "Trois cœurs !"]),
    talk2("BRAVO !", [
        ("octave", "Bravo ! Et regarde : je change de couleur ! Hop, hop, hop !"),
        ("mini", "Retrouve Octave dans notre vidéo sur les animaux de l'océan !"),
    ], BG1, octave(), extras=fx_colors, lab_bg="#1c7ed6", last=True, **V),
]

if __name__ == "__main__":
    render_short("MiniWonder_Short_05_Pieuvre", SCENES, "/home/claude/mw/out/short05", STYLE)
