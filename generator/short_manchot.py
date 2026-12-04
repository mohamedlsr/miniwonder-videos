"""Short 07 (devinette) : « Qui suis-je ? » le manchot empereur. Pingo (personnage de la vidéo
« Les animaux des pôles ») se cache en ombre et donne lui-même ses 3 indices, puis se révèle avec Duvet son poussin."""
import os
os.environ["MW_VERTICAL"] = "1"
import math, random
from PIL import Image
from kit_short import *
from kit2 import _ring_bg
import art
from art import Pen
from ep11_banquise import manchot, poussin
from ep07_ocean import _bubble

STYLE = 2  # len(published.shorts) % 4
OL = "#3a2e2a"
ICE, ICE_D, ICE_B = "#f8fbff", "#d0e6f7", "#a5cdea"


# ================================================================ décor vertical : la banquise de l'Antarctique
PAL = [("#8fd0ff", "#eef8ff"), ("#ffc9de", "#fff4e6")]


@lru_cache(None)
def bg_glace(v=0):
    top, bot = PAL[v]
    img = to_img(vgrad(top, bot))
    p = Pen(W, H, 2)
    rnd = random.Random(20 + v)
    # montagnes de glace au loin
    for pts, shade in (([(-80, 1060), (180, 700), (360, 860), (520, 760), (760, 1060)],
                        [(180, 700), (360, 860), (260, 1060), (180, 1060)]),
                       ([(480, 1060), (760, 780), (900, 880), (1060, 640), (1250, 1060)],
                        [(1060, 640), (1250, 1060), (1080, 1060)])):
        p.poly(pts, "#ffffff", ICE_B, 4)
        p.poly(shade, ICE_D)
    # mer froide
    p.rect(0, 1040, W, 1120, 0, "#4dabf7")
    for x in range(0, W, 120):
        p.arc(x + 60 + 20 * v, 1070, 40, 10, 200, 340, "#a5d8ff", 4)
    # falaise et sol de neige
    p.rect(0, 1110, W, 1170, 0, "#e7f3ff")
    for x in range(0, W, 80):
        p.line([(x, 1114), (x + 18, 1166)], ICE_D, 4)
    pts = [(x, 1165 + 18 * math.sin(x / 170) + 8 * math.sin(x / 55)) for x in range(0, W + 21, 20)]
    p.poly(pts + [(W, H), (0, H)], "#ffffff")
    for _ in range(26):
        p.ell(rnd.uniform(0, W), rnd.uniform(1220, H), rnd.uniform(40, 110), 8, "#e3f0fb")
    if v == 1:  # petite colonie au loin, sur la glace
        for i in range(16):
            x = 60 + i * 24 + rnd.uniform(-6, 6)
            y = 1175 + (i % 3) * 8
            p.ell(x, y, 7, 13, "#2b2f3a")
            p.ell(x, y + 3, 4, 9, "#ffffff")
            p.circ(x, y - 13, 5, "#2b2f3a")
    img.alpha_composite(p.done())
    return img.convert("RGB")


BG0 = lambda: bg_glace(0)
BG1 = lambda: bg_glace(1)


# ================================================================ personnages
@lru_cache(None)
def ombre(blink=False, mouth_state="smile"):
    """Pingo caché : une ombre violette, avec un gros point d'interrogation sur le ventre."""
    sp = manchot(False, "smile", False)
    a = sp.getchannel("A")
    sil = Image.new("RGBA", sp.size, (74, 58, 140, 255))
    sil.putalpha(a)
    q = word_sprite("?", 230, "#ffd43b", "#3b1f9e")
    sil.alpha_composite(q, (int(sp.width / 2 - q.width / 2), int(sp.height * 0.56 - q.height / 2)))
    return sil


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


OMBRE, DUVET = F_(ombre), F_(poussin)
PINGO = lambda b=False, m="smile": manchot(b, m, False)

MYST = dict(fn=OMBRE, x=W / 2, y=1420, sc=1.0, voice="moyen", name="???", tag="#5f3dc4")
PING = dict(fn=PINGO, x=430, y=1420, sc=1.0, voice="moyen", name="Pingo le manchot empereur", tag="#343a40")
DUV = dict(fn=DUVET, x=800, y=1420, sc=0.9, voice="tres_aigu", name="Duvet le poussin", tag="#868e96")


# ================================================================ effets
def pop(F, sp, x, y, t, t0, sc=1.0, rot=0.0):
    if t < t0:
        return
    k = back_out(prog(t, t0, 0.5), 2.2)
    F.put(sp, x, y, sc=max(0.05, k * sc), rot=rot)


def snow(F, t, n=30, seed=3):
    rnd = random.Random(seed)
    for i in range(n):
        x0 = rnd.uniform(0, W)
        sp = rnd.uniform(60, 120)
        y = (rnd.uniform(0, H) + t * sp) % (H + 60) - 30
        F.put(art.snowflake(int(rnd.choice((24, 30, 38)))), x0 + 30 * math.sin(t * 0.8 + i), y,
              rot=(t * 40 + i * 20) % 360, alpha=0.85)


def fx_intro(F, S, t):
    snow(F, t, 26, 1)
    pop(F, word_sprite("QUI SUIS-JE ?", 104, "#ffffff", "#5f3dc4"), W / 2, 330, t, 0.9, 1.0, math.sin(t * 2.5) * 3)


def fx_swim(F, S, t):
    t0 = S.cue(0) + 0.3
    if t > t0:
        rnd = random.Random(5)
        for i in range(12):
            ph = ((t - t0) * 0.22 + i / 12) % 1
            x = rnd.uniform(120, W - 120) + 20 * math.sin(t * 2 + i)
            y = 1250 - ph * 900
            F.put(_bubble(int(rnd.uniform(14, 30))), x, y, alpha=min(1.0, (1 - ph) * 3))
    pop(F, word_sprite("des ailes…", 66, "#ffffff", "#1c7ed6"), 260, 430, t, S.cue(0) + 0.6, 1.0, math.sin(t * 3) * 4)
    pop(F, word_sprite("pour nager !", 66, "#ffffff", "#0b7285"), 790, 560, t, S.cue(0) + 2.2, 1.0,
        math.sin(t * 3 + 1) * 4)


def fx_cold(F, S, t):
    snow(F, t, 40, 7)
    pop(F, label("ANTARCTIQUE", 60, "#1971c2"), W / 2, 380, t, S.cue(0) + 1.2, 1.0, math.sin(t * 2.4) * 3)


@lru_cache(None)
def egg_sp():
    p = Pen(140, 170, 2)
    p.ell(70, 88, 52, 66, "#fffaf0", OL, 4)
    p.ell(52, 62, 12, 18, (255, 255, 255, 255))
    return p.done()


@lru_cache(None)
def ruler(h):
    """Une toise : la hauteur d'un peu plus d'un mètre."""
    p = Pen(90, h + 20, 2)
    p.rect(20, 10, 70, h + 10, 8, "#ffe066", OL, 4)
    for i in range(11):
        y = h + 10 - i * h / 10
        p.line([(20, y), (50 if i % 5 else 66, y)], OL, 4)
    return p.done()


def fx_big(F, S, t):
    snow(F, t, 18, 9)
    t0 = S.cue(0) + 0.4
    if t > t0:
        k = ease_in_out(prog(t, t0, 0.8))
        h = 660
        r = ruler(h)
        F.put(r, 180, 1420 - h / 2 * k - 10, sy=max(0.02, k), alpha=clamp(k * 2))
    pop(F, label("+ de 1 m", 58, "#e8590c"), 200, 650, t, t0 + 0.8, 1.0, math.sin(t * 3) * 3)
    t2 = S.cue(1) + 0.4
    pop(F, egg_sp(), 900, 1340 + 6 * math.sin(t * 2), t, t2)
    pop(F, word_sprite("2 mois", 60, "#ffffff", "#d6336c"), 910, 1180, t, t2 + 0.7, 1.0, math.sin(t * 3 + 1) * 4)


def fx_guess(F, S, t):
    snow(F, t, 22, 11)
    c0 = S.end(0) + 0.15
    c1 = S.cue(1) - 0.2
    if c0 <= t < c1:
        rem = c1 - t
        n = max(1, min(3, int(math.ceil(rem - 0.2))))
        F.put(_ring_bg(), W / 2, 420)
        F.put(big_num(n), W / 2, 415, sc=0.85 * (1 + 0.35 * ((rem - 0.2) % 1) ** 3))


def fx_reveal(F, S, t):
    sparkle_burst(F, 430, 1000, t, 0.6, 14, 320, seed=4)
    confetti_burst(F, W / 2, 700, t, 0.7, 80, seed=7)
    pop(F, word_sprite("LE MANCHOT", 92, "#ffffff", "#343a40"), W / 2, 330, t, 0.9, 1.0, math.sin(t * 2.5) * 3)
    pop(F, word_sprite("EMPEREUR !", 92, "#ffd43b", "#343a40"), W / 2, 450, t, 1.2, 1.0, math.sin(t * 2.5 + 1) * 3)


def fx_end(F, S, t):
    snow(F, t, 26, 13)
    confetti_burst(F, W / 2, 600, t, 0.6, 70, seed=11)


def sfx_guess(S):
    c0, c1 = S.end(0) + 0.15, S.cue(1) - 0.2
    return [("tick", c0 + 0.2), ("drumroll", c1 - 1.3), ("fanfare", c1)]


V = dict(chips_x=W / 2, chips_y0=1560, mini_pos=(W - 140, H - 150))

SCENES = [
    talk2("DEVINETTE !", [
        ("mini", "Devinette ! Un animal se cache. Écoute bien ses indices !"),
        ("myst", "Coucou ! Je te donne trois indices. Devine qui je suis !"),
    ], BG0, {"myst": MYST}, extras=fx_intro, lab_bg="#5f3dc4", **V),
    talk2("INDICE 1", [
        ("myst", "J'ai des ailes… mais je ne vole pas !"),
        ("myst", "Mes ailes me servent à nager. Sous l'eau, on dirait que je vole !"),
    ], BG0, {"myst": MYST}, extras=fx_swim, lab_bg="#1c7ed6",
        chip_items=[(1, "Je nage avec mes ailes", "#1c7ed6")], **V),
    talk2("INDICE 2", [
        ("myst", "J'habite tout au sud, sur la glace de l'Antarctique. Brrr !"),
    ], BG1, {"myst": MYST}, extras=fx_cold, lab_bg="#1971c2",
        chip_items=[(0, "J'habite en Antarctique", "#1971c2")], **V),
    talk2("INDICE 3", [
        ("myst", "Je suis le plus grand de ma famille : plus d'un mètre !"),
        ("myst", "Et c'est moi, le papa, qui garde l'œuf au chaud sur mes pattes, pendant environ deux mois."),
    ], BG0, {"myst": dict(MYST, x=W / 2 - 10)}, extras=fx_big, lab_bg="#e8590c",
        chip_items=[(0, "Le plus grand de ma famille", "#e8590c")], **V),
    talk2("ALORS ?", [
        ("mini", "À toi ! Qui suis-je ?"),
        3.2,
        ("myst", "Je vais me montrer…"),
    ], BG1, {"myst": MYST}, extras=fx_guess, lab_bg="#d6336c", sfx=sfx_guess, **V),
    talk2("C'EST MOI !", [
        ("pingo", "Je suis Pingo, le manchot empereur !"),
        ("duvet", "Et moi, c'est Duvet, son poussin ! Tu avais trouvé ?"),
    ], BG0, {"pingo": PING, "duvet": dict(DUV, enter=("c1", 1300, 1.0))}, extras=fx_reveal,
        lab_bg="#343a40", **V),
    talk2("BRAVO !", [
        ("mini", "Bravo, petit explorateur !"),
        ("pingo", "On se retrouve dans la vidéo sur les animaux des pôles !"),
    ], BG1, {"pingo": dict(PING, x=W / 2 - 60)}, extras=fx_end, lab_bg="#2b8a3e", last=True, **V),
]

if __name__ == "__main__":
    render_short("MiniWonder_Short_07_Manchot", SCENES, "/home/claude/mw/out/short07", STYLE)
