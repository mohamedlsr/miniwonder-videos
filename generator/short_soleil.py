"""Short 04 (quiz-eclair) : le Soleil. Moustache le chat (vidéo « cinq sens ») et Sol le Soleil (vidéo « système
solaire ») parlent eux-mêmes : 2 questions éclair."""
import os
os.environ["MW_VERTICAL"] = "1"
import math, random
from kit_short import *
import art
from art import Pen, eye, cheek, bezier

STYLE = 3  # len(published.shorts) % 4
OL = "#3a2e2a"


# ================================================================ décor vertical : jardin ensoleillé
def hills(p, y0, amp, col, seed, freq=1.0):
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6) for _ in range(3)]
    pts = [(x, y0 + amp * (0.5 * math.sin(x / 300 * freq + ph[0]) + 0.3 * math.sin(x / 170 * freq + ph[1])
                          + 0.2 * math.sin(x / 90 * freq + ph[2]))) for x in range(0, W + 21, 20)]
    p.poly(pts + [(W, H), (0, H)], col)


PAL = [
    ("#5cb8ff", "#fff3c4", "#b5e48c", "#8fd16a", "#79c257", "#ff922b"),   # matin doré
    ("#74c0fc", "#ffe8cc", "#a9e34b", "#94d82d", "#74b816", "#e64980"),   # plein midi
]


@lru_cache(None)
def bg_jardin(v=0):
    st, sb, far, near, gr, cush = PAL[v]
    img = to_img(vgrad(st, sb))
    p = Pen(W, H, 2)
    hills(p, 1030, 45, far, 3 + v, 0.8)
    hills(p, 1120, 30, near, 13 + v, 1.1)
    p.rect(0, 1200, W, H, 0, gr)
    hills(p, 1190, 12, gr, 23 + v, 1.6)
    rnd = random.Random(40 + v)
    for _ in range(26):
        x, y = rnd.uniform(20, W - 20), rnd.uniform(1230, H - 30)
        for k in range(3):
            p.line([(x + k * 8, y), (x + k * 8 + rnd.uniform(-6, 6), y - rnd.uniform(14, 26))], "#3f9a3a", 4)
    for _ in range(22):
        x, y = rnd.uniform(20, W - 20), rnd.uniform(1240, H - 30)
        c = rnd.choice(["#ff6b81", "#ffd43b", "#ffffff", "#b197fc"])
        for a in range(5):
            aa = a * 2 * math.pi / 5
            p.circ(x + 9 * math.cos(aa), y + 9 * math.sin(aa), 8, c)
        p.circ(x, y, 6, "#f08c00")
    # le coussin de sieste de Moustache
    p.ell(400, 1345, 230, 50, cush, OL, 5)
    p.ell(400, 1330, 200, 30, "#ffc9de" if v else "#ffd8a8")
    img.alpha_composite(p.done())
    return img.convert("RGB")


BG0 = lambda: bg_jardin(0)
BG1 = lambda: bg_jardin(1)


def sky(F, S, t):
    drift_clouds(F, t, 2, 150, seed=4 + S.idx, scale=0.5)
    birds(F, S, t, 980, seed=S.idx)


# ================================================================ personnages récurrents
@lru_cache(None)
def soleil(blink=False, mouth_state="smile"):
    """Sol le Soleil (même dessin que dans la vidéo « système solaire »)."""
    p = Pen(460, 460)
    cx, cy, R = 230, 230, 150
    for i in range(14):
        a = 2 * math.pi * i / 14
        a1, a2 = a - 0.13, a + 0.13
        p.poly([(cx + (R - 5) * math.cos(a1), cy + (R - 5) * math.sin(a1)),
                (cx + 220 * math.cos(a), cy + 220 * math.sin(a)),
                (cx + (R - 5) * math.cos(a2), cy + (R - 5) * math.sin(a2))], "#ffa94d" if i % 2 else "#ffd43b")
    p.circ(cx, cy, R + 8, "#ff922b")
    p.circ(cx, cy, R, "#ffd43b")
    p.circ(cx - 40, cy - 50, 70, (255, 255, 255, 50))
    er = R * 0.14
    eye(p, cx - R * 0.32, cy - R * 0.05, er, closed=blink)
    eye(p, cx + R * 0.32, cy - R * 0.05, er, closed=blink)
    cheek(p, cx - R * 0.55, cy + R * 0.22, R * 0.12)
    cheek(p, cx + R * 0.55, cy + R * 0.22, R * 0.12)
    art.mouth(p, cx, cy + R * 0.3, R * 0.17, mouth_state, "#a33a0a")
    return p.done()


@lru_cache(None)
def chat(blink=False, mouth_state="smile"):
    """Moustache le chat (même dessin que dans la vidéo « cinq sens »)."""
    p = Pen(540, 620)
    fur, dark, light = "#f59f45", "#d9792a", "#fff4e6"
    p.stroke(bezier((370, 560), (480, 560), (490, 430), (450, 390), 30), fur, 34, 26, OL, 4)
    p.ell(270, 460, 130, 140, fur, OL, 5)
    p.ell(270, 490, 70, 100, light)
    for x in (210, 285):
        p.rect(x, 480, x + 46, 600, 22, fur, OL, 4)
        p.ell(x + 23, 600, 30, 15, light, OL, 4)
    for sx in (-1, 1):
        p.poly([(270 + sx * 125, 180), (270 + sx * 112, 62), (270 + sx * 40, 130)], fur, OL, 5)
        p.poly([(270 + sx * 108, 160), (270 + sx * 104, 92), (270 + sx * 62, 135)], "#ffc9c9")
    p.ell(270, 235, 140, 118, fur, OL, 5)
    for dx in (-30, 0, 30):
        p.rect(270 + dx - 8, 125, 270 + dx + 8, 170, 6, dark)
    p.ell(244, 282, 32, 24, light)
    p.ell(296, 282, 32, 24, light)
    p.poly([(256, 262), (284, 262), (270, 278)], "#ff8fa3", OL, 3)
    art.mouth(p, 270, 298, 18, mouth_state)
    for x in (218, 322):
        p.circ(x, 220, 27, "#b2f2bb")
        eye(p, x, 222, 20, closed=blink)
    cheek(p, 190, 265, 14)
    cheek(p, 350, 265, 14)
    for sx in (-1, 1):
        for dy, ey in ((-10, -40), (6, 0), (22, 40)):
            p.line([(270 + sx * 40, 285 + dy), (270 + sx * 245, 280 + ey)], OL, 4)
    return p.done()


def cast(sol_enter=None, cat_enter=None, cat_flip=False):
    c = {
        "sol": dict(fn=lambda b, m: soleil(b, m), x=780, y=800, sc=1.15, voice="grave", name="Sol le Soleil",
                    tag="#f08c00"),
        "chat": dict(fn=lambda b, m: chat(b, m), x=380, y=1335, sc=0.95, flip=cat_flip, voice=(1.0, 1.18),
                     name="Moustache le chat", tag="#e8590c"),
    }
    if sol_enter:
        c["sol"]["enter"] = sol_enter
    if cat_enter:
        c["chat"]["enter"] = cat_enter
    return c


V = dict(chips_x=W / 2, chips_y0=1540, mini_pos=(W - 150, H - 150))

SCENES = [
    talk2("QUIZ ÉCLAIR !", [
        ("mini", "Quiz éclair ! Deux questions sur le Soleil !"),
        ("chat", "Miaou ! Moi, c'est Moustache. J'adore faire la sieste au soleil, bien au chaud !"),
        ("sol", "Et moi, c'est Sol, le Soleil ! Prêts ?"),
    ], BG0, cast(sol_enter=("c2", 1500, 1.2)), extras=sky, lab_bg="#f08c00", **V),
    short_quiz("Le Soleil, c'est…", ["Une planète", "Une étoile", "Une lune"], 1, [
        "Question un ! Le Soleil, c'est une planète, une étoile, ou une lune ?",
        "Une étoile !"]),
    talk2("UNE ÉTOILE GÉANTE", [
        ("sol", "Eh oui ! Je suis une étoile : une énorme boule de gaz très chaude."),
        ("chat", "Tu es grand comment ?"),
        ("sol", "Plus d'un million de Terres pourraient tenir dans moi !"),
    ], BG1, cast(cat_flip=False), extras=sky, lab_bg="#e64980",
        chip_items=[(2, "+ d'1 million de Terres !", "#e64980")], **V),
    short_quiz("Sa lumière arrive sur Terre en…", ["8 secondes", "8 minutes", "8 jours"], 1, [
        "Question deux ! Combien de temps met la lumière du Soleil pour arriver jusqu'à nous ?",
        "Environ huit minutes !"]),
    talk2("BRAVO !", [
        ("chat", "Huit minutes ? Juste le temps de m'étirer ! Miaou !"),
        ("sol", "Et ne me regarde jamais en face, d'accord ?"),
        ("mini", "Retrouve Sol dans notre vidéo sur le système solaire !"),
    ], BG0, cast(), extras=sky, lab_bg="#1c7ed6", chip_items=[(0, "Lumière : 8 minutes", "#1c7ed6")],
        last=True, **V),
]

if __name__ == "__main__":
    render_short("MiniWonder_Short_04_Soleil", SCENES, "/home/claude/mw/out/short04", STYLE)
