"""Short 11 (vrai-ou-faux) : le papillon. Azur le papillon (personnage de « De la chenille au papillon ») répond
lui-même à trois « vrai ou faux » : pas de dents mais une trompe enroulée pour boire le nectar, le goût par les
pattes, et les ailes couvertes de minuscules écailles (avec Gourmandine la chenille, qui rêve d'avoir des ailes)."""
import os
os.environ["MW_VERTICAL"] = "1"
import math, random
from PIL import Image
from kit_short import *
import art
from art import Pen
from ep05_cinq_sens import papillon
from ep16_insectes import chenille

STYLE = 2  # len(published.shorts) % 4 (10 Shorts publiés)
OL = "#3a2e2a"
GREEN, RED = "#2fb85a", "#ef4b4b"

# (ciel haut, ciel bas, colline loin, colline près, prairie, couleurs des fleurs)
PRAIRIE = [
    ("#9ee6ff", "#f1fcff", "#b2f2bb", "#8ce99a", "#69b51a", ("#ff8fab", "#ffd43b", "#b197fc")),
    ("#ffe3a3", "#fff9e6", "#c3fae8", "#96f2d7", "#5c940d", ("#ff922b", "#f783ac", "#ffffff")),
    ("#d0bfff", "#fff0f6", "#d3f9d8", "#a9e34b", "#66a80f", ("#ffa8a8", "#74c0fc", "#ffe066")),
    ("#a5d8ff", "#e7f5ff", "#c0eb75", "#94d82d", "#5c940d", ("#e599f7", "#ffd43b", "#ff8787")),
]


# ================================================================ décor vertical : une prairie fleurie
def flower(p, x, y, r, col, stem_to=None):
    if stem_to:
        p.line([(x, y), (x + 6, stem_to)], "#2f9e44", max(4, int(r * 0.25)))
    for k in range(6):
        a = k * math.pi / 3
        p.ell(x + r * math.cos(a), y + r * math.sin(a), r * 0.62, r * 0.62, col, OL, 3)
    p.circ(x, y, r * 0.6, "#ffe066" if col != "#ffe066" else "#ff922b", OL, 3)


@lru_cache(None)
def bg_prairie(v=0):
    sk1, sk2, h1, h2, gr, cols = PRAIRIE[v % len(PRAIRIE)]
    img = to_img(vgrad(sk1, sk2))
    img.alpha_composite(art.sun(180, face=False), (70 if v % 2 else 830, 960))
    p = Pen(W, H, 2)
    hills(p, 1190, 55, h1, 5 + v, 0.9)
    hills(p, 1280, 38, h2, 9 + v, 1.3)
    p.rect(0, 1360, W, H, 0, gr)
    hills(p, 1355, 14, gr, 13 + v, 2.0)
    rnd = random.Random(30 + v)
    for _ in range(26):   # touffes d'herbe
        x, y = rnd.uniform(0, W), rnd.uniform(1400, H - 10)
        for k in range(4):
            p.line([(x + k * 7, y), (x + k * 7 + rnd.uniform(-6, 6), y - rnd.uniform(14, 28))], "#2b8a3e", 4)
    for i in range(9):    # petites fleurs dans l'herbe
        x, y = rnd.uniform(40, W - 40), rnd.uniform(1430, H - 40)
        flower(p, x, y, rnd.uniform(14, 20), cols[i % 3])
    img.alpha_composite(p.done())
    q = Pen(W, H, 2)      # deux grandes fleurs sur les côtés
    flower(q, 95 if v % 2 == 0 else W - 95, 1200, 52, cols[0], stem_to=H + 10)
    flower(q, W - 90 if v % 2 == 0 else 90, 1290, 44, cols[1], stem_to=H + 10)
    img.alpha_composite(q.done())
    return img.convert("RGB")


# ================================================================ personnages (dessins de ep05 / ep16, comme dans ep20)
AZUR = lambda b=False, m="smile": papillon(b, m)
GOURM = lambda b=False, m="smile": chenille(b, m)


def azur(**k):
    d = dict(fn=AZUR, x=W / 2 - 40, y=1560, sc=0.95, voice="tres_aigu", name="Azur le papillon", tag="#1c7ed6")
    d.update(k)
    return d


@lru_cache(None)
def petal(col):
    p = Pen(60, 40, 2)
    p.ell(30, 20, 24, 14, col, OL, 2)
    return p.done()


def sky_fx(F, S, t):
    drift_clouds(F, t, 2, 880, seed=7 + S.idx, scale=0.5)
    cols = PRAIRIE[S.idx % 4][5]
    rnd = random.Random(S.idx)
    for i in range(5):   # pétales qui flottent
        u = (t * 0.07 + rnd.random()) % 1.0
        x = (rnd.uniform(0, W) + u * 300) % W
        F.put(petal(cols[i % 3]), x, 980 + u * 380 + 25 * math.sin(t * 2 + i), rot=(t * 60 + i * 70) % 360, alpha=0.85)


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
                confetti_burst(F, gx, 640, t, rv, 70, seed=6)
        if t > rv + 0.8:
            pop_label(F, S, t, explain, W / 2, 830, rv + 0.8, 62, col)
    return ex


def vf_sfx(S):
    rv = S.cue(1) - 0.15
    return [("pop", 0.9), ("pop", 1.4), ("pop", 1.55), ("drumroll", rv - 1.3), ("fanfare", rv),
            ("sparkle", rv + 0.1), ("pop", rv + 0.8)]


def intro_fx(F, S, t):
    sky_fx(F, S, t)
    wavy_text(F, "VRAI OU FAUX ?", W / 2, 400, 120, t, 0.8, "#ffffff", "#1c7ed6", 980, 12, 0.1)
    pop_label(F, S, t, "LE PAPILLON", W / 2, 600, 1.6, 78, "#f76707")


def end_fx(F, S, t):
    sky_fx(F, S, t)
    wavy_text(F, "SUPER !", W / 2, 420, 140, t, 0.6, "#ffffff", "#1c7ed6", 980, 12, 0.1)
    pop_label(F, S, t, "De la chenille au papillon", W / 2, 640, S.cue(1) - 0.2, 58, "#2b8a3e")
    confetti_burst(F, W / 2, 420, t, 0.7, 70, seed=12)


V = dict(mini_pos=(W - 140, H - 150), chips_x=W / 2, chips_y0=1300)

SCENES = [
    talk2("AZUR", [
        ("azur", "Bonjour ! Je suis Azur, le papillon ! Devine si c'est vrai ou faux !"),
        ("mini", "Trois questions, et c'est Azur qui répond !"),
    ], lambda: bg_prairie(0), {"azur": azur(enter=(0.5, -500, 1.2))}, extras=intro_fx, lab_bg="#1c7ed6", **V),
    talk2("1 · MA BOUCHE", [
        ("mini", "Un : le papillon croque les fleurs avec ses dents. Vrai ou faux ?"),
        1.2,
        ("azur", "Faux ! Je n'ai pas de dents. Je bois le nectar des fleurs avec ma trompe. "
                 "Elle reste enroulée quand je ne m'en sers pas !"),
    ], lambda: bg_prairie(1), {"azur": azur()},
        extras=vf_fx("Le papillon croque les fleurs avec ses dents ?", "FAUX", "Il boit avec sa trompe !",
                     "#f76707"),
        sfx=vf_sfx, lab_bg="#f76707", **V),
    talk2("2 · MES PATTES", [
        ("mini", "Deux : le papillon peut goûter avec ses pattes. Vrai ou faux ?"),
        1.2,
        ("azur", "Vrai ! J'ai des capteurs de goût sous mes pattes. Quand je me pose sur une feuille, je la goûte !"),
    ], lambda: bg_prairie(2), {"azur": azur()},
        extras=vf_fx("Le papillon goûte avec ses pattes ?", "VRAI", "Du goût sous les pattes !", "#ae3ec9"),
        sfx=vf_sfx, lab_bg="#ae3ec9", **V),
    talk2("3 · MES AILES", [
        ("mini", "Trois : les ailes du papillon sont couvertes de minuscules écailles. Vrai ou faux ?"),
        1.2,
        ("azur", "Vrai ! Des milliers de petites écailles, rangées comme les tuiles d'un toit !"),
        ("gourm", "Et moi, Gourmandine la chenille, un jour, j'aurai des ailes comme ça !"),
    ], lambda: bg_prairie(3), {"azur": azur(x=300, sc=0.72),
                               "gourm": dict(fn=GOURM, x=700, y=1550, sc=0.55, voice=(1.02, 1.16),
                                             name="Gourmandine la chenille", tag="#2b8a3e",
                                             enter=("c2", 1500, 1.0))},
        extras=vf_fx("Les ailes du papillon ont de minuscules écailles ?", "VRAI", "Comme les tuiles d'un toit !",
                     "#2b8a3e"),
        sfx=vf_sfx, lab_bg="#2b8a3e", **V),
    talk2("SUPER !", [
        ("azur", "Alors, combien de bonnes réponses ? Bravo à toi !"),
        ("mini", "Suis Gourmandine dans la vidéo : de la chenille au papillon !"),
    ], lambda: bg_prairie(0), {"azur": azur()}, extras=end_fx, lab_bg="#1c7ed6", last=True, **V),
]

if __name__ == "__main__":
    render_short("MiniWonder_Short_11_Papillon", SCENES, "/home/claude/mw/out/short11", STYLE)
