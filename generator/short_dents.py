"""Short 10 (3-faits) : tes dents. Croquette la dent de lait et Copeau le castor (personnages de la vidéo
« Les dents ») disent eux-mêmes les 3 faits : 20 dents de lait qui tombent vers 6 ans (jusqu'à 32 dents d'adulte),
l'émail est la partie la plus dure du corps, les dents du castor sont orange et poussent toute sa vie (les tiennes
d'adulte ne repoussent pas : brosse-les matin et soir). Puis un petit quiz.
Sources : MSD Manuals (biologie des dents), Smithsonian's National Zoo (castor)."""
import os
os.environ["MW_VERTICAL"] = "1"
import math, random
from PIL import Image
from kit_short import *
import art
from art import Pen
from ep14_dents import croquette, castor, toothbrush, bubble, candy, _chip

STYLE = 1  # len(published.shorts) % 4 (9 Shorts publiés)
OL = "#3a2e2a"


# ================================================================ décors verticaux
@lru_cache(None)
def bg_bain(v=0):
    """Salle de bain verticale : carrelage, miroir rond, étagère avec verre à dents, tapis."""
    img = to_img(vgrad("#d0ebff", "#e7f5ff") if v == 0 else vgrad("#fff0f6", "#ffdeeb"))
    p = Pen(W, H, 2)
    tile = "#a5d8ff" if v == 0 else "#fcc2d7"
    for x in range(0, W + 1, 120):
        p.line([(x, 0), (x, 1240)], tile, 4)
    for y in range(0, 1240, 120):
        p.line([(0, y), (W, y)], tile, 4)
    # miroir (seulement v=0)
    mx = 780 if v == 0 else -2000
    p.ell(mx, 730, 180, 210, "#ffffff", OL, 6)
    p.ell(mx, 730, 156, 186, "#e3fafc")
    p.line([(mx - 90, 640), (mx - 40, 590)], "#ffffff", 14)
    p.line([(mx - 80, 690), (mx + 10, 600)], "#ffffff", 10)
    # étagère + verre à dents
    sx = 230 if v == 0 else 830
    p.rect(sx - 150, 930, sx + 150, 960, 10, "#ffffff", OL, 4)
    p.rect(sx - 30, 840, sx + 30, 930, 12, (255, 255, 255, 210), OL, 3)
    p.line([(sx - 15, 850), (sx - 25, 770)], "#ff8787", 10)
    p.line([(sx + 15, 850), (sx + 30, 780)], "#69db7c", 10)
    p.rect(sx + 60, 880, sx + 120, 930, 10, "#74c0fc", OL, 3)
    p.rect(sx + 78, 860, sx + 102, 882, 4, "#ffffff", OL, 3)
    # sol
    p.rect(0, 1240, W, H, 0, "#f1f3f5")
    for x in range(-200, W + 200, 160):
        p.line([(x + 60, 1240), (x - 60, H)], "#dee2e6", 4)
    p.line([(0, 1240), (W, 1240)], "#ced4da", 6)
    p.ell(W / 2, 1490, 470, 80, "#69db7c" if v == 0 else "#b197fc", OL, 4)
    p.ell(W / 2, 1490, 430, 62, "#8ce99a" if v == 0 else "#d0bfff")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_riviere():
    """Rivière du castor en vertical : sapins, rivière, barrage de branches et hutte, berge herbue."""
    img = to_img(vgrad("#99e9f2", "#f1fcff"))
    p = Pen(W, H, 2)
    for x, y in ((240, 330), (820, 260)):
        p.ell(x, y, 110, 34, "#ffffff")
        p.ell(x + 40, y - 22, 64, 38, "#ffffff")
    for x in range(-40, W + 100, 120):
        h = 230 + 60 * math.sin(x * 0.7)
        p.poly([(x - 66, 860), (x, 860 - h), (x + 66, 860)], "#2f9e44", OL, 3)
    hills(p, 860, 16, "#69db7c", 9, 1.2)
    p.rect(0, 900, W, 1230, 0, "#4dabf7")
    for i, y in enumerate(range(940, 1220, 45)):
        for x in range(-40, W, 200):
            p.arc(x + (i % 2) * 100, y, 50, 9, 200, 340, (255, 255, 255, 150), 4)
    rnd = random.Random(2)
    for i in range(22):
        x = 620 + rnd.uniform(0, 480)
        y = 900 + rnd.uniform(0, 70)
        a = rnd.uniform(-0.4, 0.4)
        p.line([(x - 80 * math.cos(a), y - 80 * math.sin(a)), (x + 80 * math.cos(a), y + 80 * math.sin(a))],
               rnd.choice(["#8a5a3a", "#a0673d", "#6f4a2f"]), 13)
    p.ell(880, 900, 170, 105, "#8a5a3a", OL, 5)
    for i in range(12):
        a = math.radians(200 + i * 12)
        p.line([(880 + 150 * math.cos(a), 900 + 88 * math.sin(a)), (880 + 50 * math.cos(a), 900 + 28 * math.sin(a))],
               "#6f4a2f", 9)
    p.poly([(0, 1230)] + [(x, 1250 + 18 * math.sin(x / 130)) for x in range(0, W + 1, 40)] + [(W, H), (0, H)],
           "#69b34c", OL, 4)
    for x in range(30, W, 55):
        p.poly([(x - 8, 1300), (x, 1270), (x + 8, 1300)], "#51a33b")
    rnd = random.Random(5)
    for _ in range(14):
        x, y = rnd.uniform(40, W - 40), rnd.uniform(1600, H - 30)
        c = rnd.choice(["#fff3bf", "#ffffff", "#ffc9c9"])
        for a in range(5):
            aa = a * 2 * math.pi / 5
            p.circ(x + 8 * math.cos(aa), y + 8 * math.sin(aa), 7, c)
        p.circ(x, y, 5, "#f08c00")
    # souche rongée
    p.rect(30, 1250, 110, 1360, 12, "#c99467", OL, 4)
    p.poly([(30, 1260), (70, 1215), (110, 1260)], "#e9c79f", OL, 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ personnages (dessins de ep14)
CROQ = lambda b=False, m="smile": croquette(b, m)
COPEAU = lambda b=False, m="smile": castor(b, m)


def croq(**k):
    d = dict(fn=CROQ, x=300, y=1500, sc=0.78, voice=(0.97, 1.24), name="Croquette la dent de lait", tag="#e64980")
    d.update(k)
    return d


def copeau(**k):
    d = dict(fn=COPEAU, x=760, y=1500, sc=0.72, flip=True, voice=(1.0, 1.1), name="Copeau le castor", tag="#a0522d")
    d.update(k)
    return d


# ================================================================ effets
def pop(F, sp, x, y, t, t0, sc=1.0, rot=0.0, alpha=1.0):
    if t < t0:
        return
    k = back_out(prog(t, t0, 0.5), 2.2)
    F.put(sp, x, y, sc=max(0.05, k * sc), rot=rot, alpha=alpha)


@lru_cache(None)
def mini_tooth(col="#ffffff"):
    p = Pen(70, 84, 2)
    p.circ(22, 24, 18, col, OL, 3)
    p.circ(48, 24, 18, col, OL, 3)
    p.rect(8, 22, 62, 56, 12, col, OL, 3)
    p.poly([(12, 50), (24, 80), (32, 52)], col, OL, 3)
    p.poly([(38, 52), (46, 80), (58, 50)], col, OL, 3)
    p.circ(22, 24, 15, col)
    p.circ(48, 24, 15, col)
    p.rect(11, 24, 59, 54, 10, col)
    return p.done()


def bubbles(F, S, t, n=10):
    rnd = random.Random(3 + S.idx)
    for i in range(n):
        x0 = rnd.uniform(60, W - 60)
        k = ((t * 0.1 + rnd.uniform(0, 1)) % 1.0)
        F.put(bubble(int(rnd.choice((26, 34, 44)))), x0 + 18 * math.sin(t + i), 1250 - k * 1000,
              alpha=0.7 * clamp(k * 5) * clamp((1 - k) * 4))


def fx_intro(F, S, t):
    bubbles(F, S, t)
    wavy_text(F, "3 FAITS SUR TES DENTS !", W / 2, 390, 104, t, 0.8, "#ffffff", "#e64980", 960, 12, 0.1)


def fx_lait(F, S, t):
    """Vingt petites dents apparaissent en deux rangées (10 en haut, 10 en bas)."""
    bubbles(F, S, t, 6)
    t0 = S.cue(1) + 0.3
    for i in range(20):
        row, col = divmod(i, 10)
        x = 120 + col * 93
        y = 640 + row * 120
        pop(F, mini_tooth(), x, y, t, t0 + i * 0.08, 1.0, rot=180 * row + math.sin(t * 3 + i) * 5)
    pop(F, label("× 20", 70, "#e64980"), W / 2, 920, t, t0 + 1.9, 1.0, math.sin(t * 3) * 4)


def fx_email(F, S, t):
    bubbles(F, S, t, 6)
    c = S.cast["croquette"]
    t0 = S.cue(1) + 0.2
    if t > t0:
        rnd = random.Random(int(t * 4))
        for j in range(4):
            F.put(art.mini_star(int(rnd.uniform(26, 44)), "#fff3bf"),
                  c["x"] + rnd.uniform(-180, 180), c["y"] - rnd.uniform(120, 430), alpha=0.9)
    pop(F, word_sprite("SUPER DUR !", 86, "#ffffff", "#1971c2"), 330, 640, t, S.cue(1) + 1.6, 1.0,
        math.sin(t * 3) * 4)
    pop(F, candy(), 900, 1000, t, S.cue(2) + 0.6, 0.9, math.sin(t * 2) * 8)


def fx_castor(F, S, t):
    c = S.cast["copeau"]
    t0 = S.cue(1) + 0.8
    t1 = S.cue(2) - 0.2
    if t0 < t < t1:   # copeaux de bois qui volent pendant qu'il ronge
        for j in range(8):
            k = ((t - t0) * 0.9 + j / 8) % 1.0
            F.put(_chip(), c["x"] - 120 - 260 * k + j * 6, c["y"] - 330 - 200 * k + 220 * k * k,
                  rot=(k * 400 + j * 50) % 360, alpha=clamp(1.6 - k))
        pop(F, word_sprite("Cronch !", 80, "#ffffff", "#a0522d"), 300, 1060, t, t0 + 0.4, 1.0, math.sin(t * 4) * 6)
    if t > t1:
        cq = S.cast["croquette"]
        bx = cq["x"] + 30 * math.sin(t * 9)
        pop(F, toothbrush(), bx + 60, 1110 + 15 * math.sin(t * 1.5), t, t1 + 0.3, 0.7, 8 * math.sin(t * 9))
        pop(F, label("matin", 56, "#f08c00"), 230, 700, t, t1 + 2.6, 1.0, math.sin(t * 3) * 3)
        pop(F, label("soir", 56, "#5f3dc4"), 560, 700, t, t1 + 3.0, 1.0, math.sin(t * 3 + 1) * 3)


def fx_end(F, S, t):
    bubbles(F, S, t)
    wavy_text(F, "BRAVO !", W / 2, 440, 140, t, 0.6, "#ffffff", "#e64980", 980, 12, 0.1)
    pop(F, label("La vidéo « Les dents »", 56, "#7048e8"), W / 2, 640, t, S.cue(1) - 0.2)
    confetti_burst(F, W / 2, 440, t, 0.7, 70, seed=11)


V = dict(chips_x=W / 2, chips_y0=330, mini_pos=(W - 130, H - 140))

SCENES = [
    talk2("MINIWONDER", [
        ("croquette", "Coucou ! Je suis Croquette, une dent de lait !"),
        ("copeau", "Et moi, Copeau le castor ! J'adore les dents !"),
    ], lambda: bg_bain(0), {"croquette": croq(enter=(0.4, -400, 1.0)), "copeau": copeau(enter=("c1", 1500, 1.0))},
        extras=fx_intro, lab_bg="#e64980", **V),
    talk2("1 · DENTS DE LAIT", [
        ("copeau", "Un : combien as-tu de dents de lait ?"),
        ("croquette", "Vingt ! Et vers six ans, elles tombent, une par une."),
        ("croquette", "Les dents d'adulte poussent à leur place : jusqu'à trente-deux !"),
    ], lambda: bg_bain(1), {"croquette": croq(), "copeau": copeau()}, extras=fx_lait, lab_bg="#e64980",
        chip_items=[(2, "Adulte : jusqu'à 32 dents", "#7048e8")], **V),
    talk2("2 · SUPER SOLIDE", [
        ("mini", "Deux : Croquette, pourquoi tu brilles comme ça ?"),
        ("croquette", "C'est mon manteau blanc, l'émail : le plus dur de tout ton corps !"),
        ("copeau", "Plus dure que les os ! Mais trop de sucre peut l'abîmer."),
    ], lambda: bg_bain(0), {"croquette": croq(x=W / 2 - 60, sc=0.9), "copeau": copeau(x=860, sc=0.55)},
        extras=fx_email, lab_bg="#1971c2",
        chip_items=[(1, "L'émail : le plus dur du corps", "#1971c2")], **V),
    talk2("3 · DENTS ORANGE", [
        ("mini", "Trois : Copeau, tes dents sont orange !"),
        ("copeau", "Oui ! Elles poussent toute ma vie, alors je ronge du bois. Cronch !"),
        ("croquette", "Tes dents d'adulte, elles, ne repoussent pas. Brosse-les matin et soir !"),
    ], bg_riviere, {"copeau": copeau(x=720, y=1520, sc=0.8), "croquette": croq(x=300, y=1540, sc=0.62)},
        extras=fx_castor, lab_bg="#e8590c",
        chip_items=[(1, "Elles poussent toute sa vie", "#e8590c")], **V),
    short_quiz("Combien as-tu de dents de lait ?", ["10 dents", "20 dents", "50 dents"], 1, [
        "Petit quiz ! Combien as-tu de dents de lait ?",
        "Vingt dents de lait !"]),
    talk2("À BIENTÔT !", [
        ("croquette", "Bravo ! Fais-moi un grand sourire !"),
        ("copeau", "Et retrouve-nous dans la vidéo sur les dents !"),
    ], lambda: bg_bain(1), {"croquette": croq(), "copeau": copeau()}, extras=fx_end, lab_bg="#2b8a3e",
        last=True, **V),
]

if __name__ == "__main__":
    render_short("MiniWonder_Short_10_Dents", SCENES, "/home/claude/mw/out/short10", STYLE)
