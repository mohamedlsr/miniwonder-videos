"""Short 06 (quiz-eclair) : les graines. Pousse la plante et Zézette l'abeille (personnages de la vidéo
« Comment pousse une plante ? ») parlent eux-mêmes : 2 questions éclair sur les graines."""
import os
os.environ["MW_VERTICAL"] = "1"
import math, random
from PIL import Image
from kit_short import *
import art
from art import Pen, eye, cheek, bezier, rot_ell

STYLE = 1  # len(published.shorts) % 4
OL = "#3a2e2a"
LEAF = "#69db7c"
TERRA = "#e8804a"


# ================================================================ décor vertical : prairie aux pissenlits
@lru_cache(None)
def puff(size=150):
    """Une boule de pissenlit (les graines avec leur petit parachute)."""
    p = Pen(200, 320, 2)
    p.stroke(bezier((100, 320), (95, 250), (105, 180), (100, 110), 20), "#5c940d", 8, 6)
    for k in range(26):
        a = 2 * math.pi * k / 26
        ex, ey = 100 + 78 * math.cos(a), 95 + 78 * math.sin(a)
        p.line([(100, 95), (ex, ey)], (255, 255, 255, 230), 3)
        p.circ(ex, ey, 9, (255, 255, 255, 200))
    p.circ(100, 95, 14, "#c9a36a", OL, 2)
    return p.done().resize((size, int(size * 1.6)), Image.LANCZOS)


@lru_cache(None)
def para_seed(size=60):
    """Une graine de pissenlit avec son parachute (aigrette)."""
    p = Pen(100, 140, 3)
    p.ell(50, 120, 6, 15, "#8d5524")
    p.line([(50, 105), (50, 45)], "#e9ecef", 3)
    for k in range(9):
        a = math.pi + math.pi * k / 8
        p.line([(50, 45), (50 + 42 * math.cos(a), 45 + 30 * math.sin(a))], "#ffffff", 3)
    return p.done().resize((size, int(size * 1.4)), Image.LANCZOS)


PAL = [("#74c0fc", "#fff9db", "#b2f2bb", "#8ce99a", "#69db7c"),
       ("#99e9f2", "#fff4e6", "#c0eb75", "#a9e34b", "#82c91e")]


@lru_cache(None)
def bg_prairie(v=0):
    st, sb, far, near, gr = PAL[v]
    img = to_img(vgrad(st, sb))
    p = Pen(W, H, 2)
    hills(p, 1000, 50, far, 5 + v, 0.8)
    hills(p, 1100, 35, near, 15 + v, 1.1)
    p.rect(0, 1220, W, H, 0, gr)
    hills(p, 1205, 15, gr, 25 + v, 1.5)
    rnd = random.Random(40 + v)
    for _ in range(110):
        x, y = rnd.uniform(0, W), rnd.uniform(1230, H)
        p.line([(x, y), (x + rnd.uniform(-6, 6), y - rnd.uniform(16, 34))], "#40c057", 4)
    img.alpha_composite(p.done())
    cols = ["#ff6fa5", "#ffd43b", "#b197fc", "#ff922b", "#ffffff"]
    for i in range(7):
        x = 60 + i * 160 + rnd.uniform(-25, 25)
        y = rnd.uniform(1170, 1230)
        if i % 3 == 1:
            sp = puff(int(rnd.uniform(90, 120)))
        else:
            sp = art.flower(int(rnd.uniform(90, 120)), cols[i % 5])
        img.alpha_composite(sp, (int(x - sp.width / 2), int(y - sp.height)))
    return img.convert("RGB")


BG0 = lambda: bg_prairie(0)
BG1 = lambda: bg_prairie(1)


def sky(F, S, t):
    drift_clouds(F, t, 2, 330, seed=4 + S.idx, scale=0.5)
    butterflies(F, t, [(200, 1000)], seed=S.idx)


# ================================================================ personnages (même dessin que la vidéo « plante »)
@lru_cache(None)
def pousse(blink=False, mouth_state="smile"):
    """Pousse la plante : une jeune pousse de haricot dans son pot en terre cuite, le visage sur le pot."""
    p = Pen(420, 640)
    cx = 210
    # tige un peu ondulée
    p.stroke(bezier((cx, 410), (cx - 30, 320), (cx + 30, 240), (cx, 150), 40), "#4caf50", 26, 18, OL, 4)
    # deux grandes feuilles en cœur
    for s in (-1, 1):
        p.poly(rot_ell(cx + s * 95, 165, 92, 46, -s * 22, 40), LEAF, OL, 5)
        p.line([(cx, 175), (cx + s * 165, 140)], "#37b24d", 4)
    # petite vrille au sommet
    pts = [(cx + 6 + 22 * math.cos(a / 6) * (1 - a / 40), 120 - a * 1.4 + 22 * math.sin(a / 6) * (1 - a / 40))
           for a in range(0, 36)]
    p.stroke([(cx, 150), (cx + 4, 130)] + pts, "#4caf50", 10, 6, OL, 3)
    # pot
    p.rect(60, 410, 360, 470, 18, TERRA, OL, 5)
    p.poly([(85, 465), (335, 465), (305, 630), (115, 630)], TERRA, OL, 5)
    p.ell(210, 418, 132, 18, "#6b4426")
    p.ell(150, 520, 18, 40, (255, 255, 255, 60))
    eye(p, 170, 520, 20, closed=blink)
    eye(p, 250, 520, 20, closed=blink)
    cheek(p, 135, 565, 15)
    cheek(p, 285, 565, 15)
    art.mouth(p, 210, 566, 20, mouth_state, "#6b2b10")
    return p.done()


@lru_cache(None)
def ver(blink=False, mouth_state="smile"):
    """Gigi le ver de terre : rose, tout en anneaux, les yeux toujours fermés (il n'a pas d'yeux !),
    une petite feuille morte en guise de chapeau."""
    p = Pen(480, 540)
    pink, pink_d, band = "#ff9eb5", "#e64980", "#ffc9d6"
    body = bezier((40, 520), (330, 560), (60, 330), (250, 230), 60)
    p.stroke(body, pink, 70, 96, OL, 5)
    # anneaux
    for i in range(3, 56, 5):
        x, y = body[i]
        x2, y2 = body[min(i + 1, len(body) - 1)]
        a = math.atan2(y2 - y, x2 - x) + math.pi / 2
        r = 30 + i * 0.25
        p.line([(x - r * math.cos(a), y - r * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a))], pink_d, 3)
    # le clitellum (anneau plus clair)
    x, y = body[40]
    p.circ(x, y, 46, band, OL, 3)
    # tête
    hx, hy = 262, 200
    p.circ(hx, hy, 98, pink, OL, 5)
    p.ell(hx - 40, hy - 50, 22, 12, (255, 255, 255, 110))
    # yeux fermés et souriants (pas d'yeux !)
    for sx in (-1, 1):
        p.arc(hx + sx * 36, hy - 6, 17, 13, 200, 340, OL, 6)
    cheek(p, hx - 64, hy + 28, 16)
    cheek(p, hx + 64, hy + 28, 16)
    art.mouth(p, hx, hy + 34, 20, mouth_state, "#7a1f3d")
    # chapeau feuille morte
    p.poly(rot_ell(hx + 10, hy - 100, 70, 26, -12, 30), "#f59f00", OL, 4)
    p.line([(hx - 52, hy - 88), (hx + 72, hy - 112)], "#d9480f", 3)
    p.stroke([(hx + 74, hy - 114), (hx + 96, hy - 128)], "#d9480f", 6, 4)
    return p.done()


@lru_cache(None)
def abeille(blink=False, mouth_state="smile"):
    """Zézette l'abeille, vue de face : 2 grands yeux + 3 petits yeux sur le dessus de la tête."""
    p = Pen(560, 520)
    cx = 280
    # ailes (derrière)
    for s in (-1, 1):
        p.poly(rot_ell(cx + s * 165, 250, 110, 62, s * 25, 40), (225, 245, 255, 200), "#74c0fc", 4)
        p.poly(rot_ell(cx + s * 140, 330, 70, 40, -s * 20, 40), (225, 245, 255, 200), "#74c0fc", 4)
    # corps rayé
    p.ell(cx, 370, 120, 118, "#ffd43b", OL, 5)
    for y, rx in ((335, 116), (395, 112), (452, 70)):
        p.ell(cx, y, rx, 17, "#3a2e2a")
    p.ell(cx - 45, 330, 22, 12, (255, 255, 255, 90))
    # petites pattes avec pelotes de pollen
    for s in (-1, 1):
        p.stroke([(cx + s * 100, 390), (cx + s * 150, 430), (cx + s * 150, 470)], OL, 10, 8)
        p.circ(cx + s * 150, 470, 22, "#ff922b", OL, 3)
    # antennes
    for s in (-1, 1):
        p.stroke(bezier((cx + s * 40, 110), (cx + s * 50, 50), (cx + s * 95, 30), (cx + s * 110, 40), 20), OL, 7, 6)
        p.circ(cx + s * 112, 40, 14, OL)
    # tête
    p.circ(cx, 190, 112, "#ffd43b", OL, 5)
    for x in (cx - 30, cx, cx + 30):   # les 3 petits yeux
        p.circ(x, 100 if x == cx else 108, 9, "#1f1f2e")
    eye(p, cx - 45, 185, 26, closed=blink)
    eye(p, cx + 45, 185, 26, closed=blink)
    cheek(p, cx - 80, 232, 17)
    cheek(p, cx + 80, 232, 17)
    art.mouth(p, cx, 236, 20, mouth_state, "#7a2e0e")
    return p.done()



def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


POUSSE, ZEZETTE = F_(pousse), F_(abeille)


def cast(pousse_x=290, bee_x=760, bee_y=1000, bee_enter=None, pousse_enter=None):
    c = {
        "pousse": dict(fn=POUSSE, x=pousse_x, y=1330, sc=0.85, voice="aigu", name="Pousse la plante", tag="#2b8a3e"),
        "zezette": dict(fn=ZEZETTE, x=bee_x, y=bee_y, sc=0.75, flip=True, voice="tres_aigu",
                        name="Zézette l'abeille", tag="#f08c00"),
    }
    if bee_enter:
        c["zezette"]["enter"] = bee_enter
    if pousse_enter:
        c["pousse"]["enter"] = pousse_enter
    return c


# ================================================================ effets
def pop(F, sp, x, y, t, t0, sc=1.0, rot=0.0):
    if t < t0:
        return
    k = back_out(prog(t, t0, 0.5), 2.2)
    F.put(sp, x, y, sc=max(0.05, k * sc), rot=rot)


def fx_intro(F, S, t):
    sky(F, S, t)
    pop(F, word_sprite("LES GRAINES", 96, "#ffffff", "#2b8a3e"), W / 2, 330, t, 0.9, 1.0, math.sin(t * 2.5) * 3)


def fx_seed(F, S, t):
    sky(F, S, t)
    t0 = S.cue(0) + 0.3
    pop(F, art.seed_cut(560), W / 2, 560 + 10 * math.sin(t * 2), t, t0)
    if t > t0 + 0.8:
        pop(F, word_sprite("bébé plante", 52, "#ffffff", "#2f9e44"), W / 2 + 250, 330, t, t0 + 0.8, 1.0,
            math.sin(t * 3) * 4)
        pop(F, word_sprite("son repas", 52, "#ffffff", "#c25a28"), 250, 800, t, t0 + 1.3, 1.0,
            math.sin(t * 3 + 1) * 4)
    t2 = S.cue(1)
    icons = (("EAU", "#1c7ed6"), ("AIR", "#20a4a4"), ("CHALEUR", "#f08c00"))
    for i, (txt, col) in enumerate(icons):
        pop(F, label(txt, 50, col), 220, 940 + i * 120, t, t2 + 0.4 + i * 0.45, 1.0, math.sin(t * 3 + i) * 3)


def fx_wind(F, S, t):
    drift_clouds(F, t, 2, 330, seed=8, scale=0.5)
    pop(F, puff(170), 170, 880, t, 0.6)
    t0 = S.cue(0) + 0.6
    if t > t0:
        rnd = random.Random(7)
        for i in range(14):
            ph = ((t - t0) * 0.16 + i / 14) % 1
            x = 190 + ph * 1000 + 30 * math.sin(t * 2 + i)
            y = 730 - ph * 420 + 90 * math.sin(ph * 6 + i) + rnd.uniform(-60, 60)
            F.put(para_seed(58), x, y, rot=15 * math.sin(t * 3 + i), alpha=min(1.0, (1 - ph) * 3))
    t2 = S.cue(1)
    if t > t2 - 0.2:
        for i in range(7):
            ph = (t * 0.35 + i / 7) % 1
            F.put(pollen_dot(), 560 + 380 * ph, 1000 - 200 * math.sin(ph * math.pi) + 15 * math.sin(t * 3 + i),
                  alpha=math.sin(ph * math.pi))


@lru_cache(None)
def pollen_dot():
    p = Pen(30, 30, 3)
    p.circ(15, 15, 11, "#ffd23f", "#e0a800", 2)
    return p.done()


def fx_end(F, S, t):
    sky(F, S, t)
    confetti_burst(F, W / 2, 600, t, 0.6, 70, seed=11)


V = dict(chips_x=W / 2, chips_y0=1540, mini_pos=(W - 150, H - 150))

SCENES = [
    talk2("QUIZ ÉCLAIR !", [
        ("mini", "Quiz éclair sur les graines !"),
        ("pousse", "Coucou, c'est Pousse ! Avant, j'étais une toute petite graine !"),
        ("zezette", "Bzzz ! Et moi, c'est Zézette ! On y va ?"),
    ], BG0, cast(bee_enter=("c2", 1400, 1.2)), extras=fx_intro, lab_bg="#2b8a3e", **V),
    short_quiz("Dans une graine, il y a…", ["Un caillou", "Un bébé plante", "Du sable"], 1, [
        "Question un ! Qu'est-ce qui se cache dans une graine ?",
        "Un bébé plante !"]),
    talk2("UN BÉBÉ PLANTE", [
        ("pousse", "Oui ! Dans une graine dort un bébé plante, avec son petit repas."),
        ("pousse", "Pour se réveiller, il lui faut de l'eau, de l'air et de la chaleur !"),
    ], BG1, {"pousse": cast(pousse_x=780)["pousse"]}, extras=fx_seed, lab_bg="#c25a28",
        chip_items=[(0, "Un bébé plante + son repas", "#2f9e44")], **V),
    short_quiz("Les graines du pissenlit voyagent…", ["En bateau", "Avec le vent", "En sautant"], 1, [
        "Question deux ! Comment voyagent les graines du pissenlit ?",
        "Avec le vent !"]),
    talk2("PETITS PARACHUTES", [
        ("zezette", "Bzzz ! Chaque graine de pissenlit a un petit parachute. Le vent l'emporte loin !"),
        ("zezette", "Et moi, je porte le pollen de fleur en fleur : ça aide les fleurs à faire leurs graines !"),
    ], BG0, {"zezette": dict(cast()["zezette"], x=540, y=1330, sc=0.85, flip=False)}, extras=fx_wind,
        lab_bg="#1c7ed6", chip_items=[(1, "Le pollen aide les fleurs", "#f08c00")], **V),
    talk2("BRAVO !", [
        ("pousse", "Bravo, petit jardinier !"),
        ("mini", "Retrouve Pousse dans notre vidéo sur les plantes !"),
    ], BG1, cast(), extras=fx_end, lab_bg="#e64980", last=True, **V),
]

if __name__ == "__main__":
    render_short("MiniWonder_Short_06_Graines", SCENES, "/home/claude/mw/out/short06", STYLE)
