"""Short 09 (vrai-ou-faux) : le tyrannosaure. Titus le tyrannosaure (personnage de la vidéo « Le grand quiz des
dinosaures ») répond lui-même à trois « vrai ou faux » : ses tout petits bras (environ 1 m, deux doigts), les oiseaux
cousins des dinosaures (avec Piou le poussin), et le plus long dinosaure (avec Dina la diplodocus, environ 26 m)."""
import os
os.environ["MW_VERTICAL"] = "1"
import math, random
from PIL import Image
from kit_short import *
import art
from art import Pen
from ep04_dinosaures import PREHISTO, fern, cycad, trex, diplo, poussin, ptero

STYLE = 0  # len(published.shorts) % 4 (8 Shorts publiés)
OL = "#3a2e2a"
GREEN, RED = "#2fb85a", "#ef4b4b"


# ================================================================ décor vertical
@lru_cache(None)
def bg_dino(v=0):
    sk1, sk2, mt, h1, h2, gr = PREHISTO[v % len(PREHISTO)]
    img = to_img(vgrad(sk1, sk2))
    img.alpha_composite(art.sun(200, face=False), (60 if v % 2 else 820, 1000))
    p = Pen(W, H, 2)
    vx = 760 if v % 2 == 0 else 300
    hills(p, 1150, 60, mt, 11 + v, 0.9)
    p.poly([(vx - 260, 1200), (vx - 60, 960), (vx + 60, 960), (vx + 260, 1200)], "#a68bb8" if v != 3 else "#7fa39a")
    for i, (dx, dy, r) in enumerate(((0, -40, 30), (25, -85, 40), (-8, -140, 50))):
        p.circ(vx + dx, 960 + dy, r, (255, 255, 255, 140 - i * 30))
    hills(p, 1230, 40, h1, 21 + v, 1.0)
    hills(p, 1310, 28, h2, 31 + v, 1.4)
    p.rect(0, 1380, W, H, 0, gr)
    hills(p, 1370, 16, gr, 41 + v, 1.8)
    rnd = random.Random(70 + v)
    for _ in range(22):
        x, y = rnd.uniform(0, W), rnd.uniform(1420, H - 10)
        if rnd.random() < 0.35:
            p.ell(x, y, rnd.uniform(14, 24), rnd.uniform(8, 13), "#b8a58f", OL, 2)
        else:
            for k in range(4):
                p.line([(x + k * 7, y), (x + k * 7 + rnd.uniform(-6, 6), y - rnd.uniform(14, 28))], "#2f8a3e", 4)
    img.alpha_composite(p.done())
    q = Pen(W, H, 2)
    cycad(q, 60 if v % 2 == 0 else W - 60, 1400, 1.0)
    fern(q, W - 70 if v % 2 == 0 else 80, 1440, 1.0, "#2b8a3e")
    img.alpha_composite(q.done())
    return img.convert("RGB")


# ================================================================ personnages (dessins de ep04)
TITUS = lambda b=False, m="smile": trex(b, m)
DINA = lambda b=False, m="smile": diplo(b, m)
PIOU = lambda b=False, m="smile": poussin(b, m)


def titus(**k):
    d = dict(fn=TITUS, x=W / 2 - 40, y=1560, sc=1.0, voice="grave", name="Titus le tyrannosaure", tag="#2b8a3e")
    d.update(k)
    return d


@lru_cache(None)
def mini_ptero(frame):
    return ptero(False, "smile", frame).resize((150, 96), Image.LANCZOS)


def sky_fx(F, S, t):
    drift_clouds(F, t, 2, 900, seed=4 + S.idx, scale=0.5)
    k = ((t + S.idx * 2.1) % 11.0) / 5.0
    if k < 1:
        x = W + 120 - k * (W + 240) if S.idx % 2 else -120 + k * (W + 240)
        F.put(mini_ptero(int(t * 6) % 3), x, 1000 + 30 * math.sin(k * 7), flip=bool(S.idx % 2))


# ================================================================ vrai ou faux
def vf_fx(statement, answer, explain, col):
    """Carte de l'affirmation, pastilles VRAI / FAUX ; à la réplique 1 la bonne grandit et l'explication apparaît."""
    def ex(F, S, t):
        sky_fx(F, S, t)
        rv = S.cue(1) - 0.15
        k = back_out(prog(t, 0.9, 0.6), 2.0)
        F.put(text_card(statement, 960, 62, "#ffffff", "#2b2b52", col), W / 2, 380, sc=max(0.05, k))
        kp = back_out(prog(t, 1.4, 0.5), 2.2)
        for i, (word, c) in enumerate((("VRAI", GREEN), ("FAUX", RED))):
            x = W / 2 + (-230 if i == 0 else 230)
            if t < rv:
                F.put(label(word, 92, c), x, 640, sc=max(0.05, kp) * (1 + 0.05 * math.sin(t * 6 + i * 3)),
                      rot=math.sin(t * 4 + i) * 4)
            elif word == answer:
                kk = t - rv
                gx = x + (W / 2 - x) * ease_out(prog(t, rv, 0.4))
                F.put(label(word + " !", 104, c), gx, 640, sc=1.25 * (1 + 0.15 * math.sin(kk * 9) * math.exp(-kk * 2.2)))
                F.put(art.check(130, answer == "VRAI"), gx + 260, 560, sc=max(0.05, back_out(prog(t, rv, 0.4), 2.5)))
                confetti_burst(F, gx, 640, t, rv, 70, seed=4)
        if t > rv + 0.8:
            pop_label(F, S, t, explain, W / 2, 830, rv + 0.8, 62, col)
    return ex


def vf_sfx(S):
    rv = S.cue(1) - 0.15
    return [("pop", 0.9), ("pop", 1.4), ("pop", 1.55), ("drumroll", rv - 1.3), ("fanfare", rv),
            ("sparkle", rv + 0.1), ("pop", rv + 0.8)]


def intro_fx(F, S, t):
    sky_fx(F, S, t)
    wavy_text(F, "VRAI OU FAUX ?", W / 2, 400, 120, t, 0.8, "#ffffff", "#e8590c", 980, 12, 0.1)
    pop_label(F, S, t, "LE TYRANNOSAURE", W / 2, 600, 1.6, 74, "#2b8a3e")


def end_fx(F, S, t):
    sky_fx(F, S, t)
    wavy_text(F, "BRAVO !", W / 2, 420, 140, t, 0.6, "#ffffff", "#e8590c", 980, 12, 0.1)
    pop_label(F, S, t, "Le grand quiz des dinosaures", W / 2, 640, S.cue(1) - 0.2, 58, "#7048e8")
    confetti_burst(F, W / 2, 420, t, 0.7, 70, seed=11)


V = dict(mini_pos=(W - 140, H - 150), chips_x=W / 2, chips_y0=1300)

SCENES = [
    talk2("T. REX", [
        ("trex", "Coucou ! Je suis Titus, le tyrannosaure ! Tu me connais bien ?"),
        ("mini", "Vrai ou faux ? C'est Titus qui répond !"),
    ], lambda: bg_dino(0), {"trex": titus(enter=(0.5, -500, 1.2))}, extras=intro_fx, lab_bg="#2b8a3e", **V),
    talk2("1 · MES BRAS", [
        ("mini", "Un : le tyrannosaure avait de très grands bras. Vrai ou faux ?"),
        1.2,
        ("trex", "Faux ! Mes bras mesuraient environ un mètre, avec seulement deux doigts. "
                 "Tout petits pour mon grand corps !"),
    ], lambda: bg_dino(1), {"trex": titus()},
        extras=vf_fx("Le T. rex avait de très grands bras ?", "FAUX", "Bras : environ 1 m, 2 doigts", "#e8590c"),
        sfx=vf_sfx, lab_bg="#e8590c", **V),
    talk2("2 · MA FAMILLE", [
        ("mini", "Deux : les oiseaux sont de la famille des dinosaures. Vrai ou faux ?"),
        1.2,
        ("piou", "Vrai ! Piou piou ! Les oiseaux descendent des dinosaures."),
        ("trex", "Piou, tu es mon petit cousin !"),
    ], lambda: bg_dino(4), {"trex": titus(x=380, sc=0.85),
                            "piou": dict(fn=PIOU, x=820, y=1560, sc=0.8, voice=(0.92, 1.45), name="Piou le poussin",
                                         tag="#f59f00", enter=("c1", 1400, 1.0))},
        extras=vf_fx("Les oiseaux sont de la famille des dinosaures ?", "VRAI", "Cousins des dinosaures !",
                     "#f59f00"),
        sfx=vf_sfx, lab_bg="#f59f00", **V),
    talk2("3 · LE PLUS LONG ?", [
        ("mini", "Trois : le tyrannosaure était le plus long des dinosaures. Vrai ou faux ?"),
        1.2,
        ("trex", "Faux ! Moi, je mesurais environ douze mètres."),
        ("diplo", "Et moi, Dina la diplodocus, environ vingt-six mètres !"),
    ], lambda: bg_dino(3), {"trex": titus(x=270, sc=0.62),
                            "diplo": dict(fn=DINA, x=720, y=1560, sc=0.72, voice="doux", name="Dina la diplodocus",
                                          tag="#7048e8", enter=("c2", 1500, 1.0))},
        extras=vf_fx("Le T. rex était le plus long des dinosaures ?", "FAUX", "Diplodocus : environ 26 m", "#7048e8"),
        sfx=vf_sfx, lab_bg="#7048e8", **V),
    talk2("BRAVO !", [
        ("trex", "Combien de bonnes réponses ? Bravo !"),
        ("mini", "Retrouve Titus dans le grand quiz des dinosaures !"),
    ], lambda: bg_dino(2), {"trex": titus()}, extras=end_fx, lab_bg="#2b8a3e", last=True, **V),
]

if __name__ == "__main__":
    render_short("MiniWonder_Short_09_Tyrannosaure", SCENES, "/home/claude/mw/out/short09", STYLE)
