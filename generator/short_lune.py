"""Short 08 (3-faits) : la Lune. Pompon le lapin, en casque d'astronaute (personnage des vidéos « La Lune » et
« Les fusées »), part rendre visite à Lunette la Lune et dit lui-même les 3 faits : on y est environ six fois plus
léger, les traces de pas restent (pas d'air, pas de vent), un jour y dure environ deux semaines. Puis un petit quiz."""
import os
os.environ["MW_VERTICAL"] = "1"
import math, random
from PIL import Image
from kit_short import *
import art
from art import Pen
from ep08_lune import lapin
from ep03_systeme_solaire import planet

STYLE = 3  # len(published.shorts) % 4 (7 Shorts publiés)
OL = "#3a2e2a"


# ================================================================ décors verticaux
def _stars(p, seed, n, ymax):
    rnd = random.Random(seed)
    for _ in range(n):
        p.circ(rnd.uniform(0, W), rnd.uniform(0, ymax), rnd.uniform(1.8, 4.5), (255, 255, 230, int(rnd.uniform(110, 240))))


@lru_cache(None)
def bg_prairie():
    """Prairie de nuit, sous le ciel étoilé (Lunette est dans le ciel)."""
    img = to_img(vgrad("#16224f", "#5a4a9c"))
    p = Pen(W, H, 2)
    _stars(p, 31, 120, 1050)
    hills(p, 1150, 50, "#34507a", 5, 0.8)
    hills(p, 1240, 35, "#2d6a5a", 15, 1.1)
    p.rect(0, 1320, W, H, 0, "#2a5f50")
    hills(p, 1310, 15, "#2a5f50", 25, 1.5)
    rnd = random.Random(90)
    for _ in range(30):
        x, y = rnd.uniform(0, W), rnd.uniform(1340, H - 10)
        for k in range(3):
            p.line([(x + k * 8, y), (x + k * 8 + rnd.uniform(-6, 6), y - rnd.uniform(14, 26))], "#24524a", 4)
    for _ in range(16):
        x, y = rnd.uniform(0, W), rnd.uniform(1350, H - 20)
        c = rnd.choice(["#e5dbff", "#fff3bf", "#d0ebff"])
        for a in range(5):
            aa = a * 2 * math.pi / 5
            p.circ(x + 8 * math.cos(aa), y + 8 * math.sin(aa), 7, c)
        p.circ(x, y, 5, "#f08c00")
    # terrier de Pompon
    p.ell(180, 1360, 130, 54, "#4a3b33", OL, 4)
    p.ell(180, 1368, 72, 32, "#1f1712")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_lune(v=0):
    """Le sol de la Lune, ciel noir. v=0 : la Terre au loin ; v=1 : le Soleil brille (ciel noir quand même) ;
    v=2 : la Terre plus grosse."""
    img = to_img(vgrad("#03061a", "#141a48"))
    p = Pen(W, H, 2)
    _stars(p, 140 + v, 140, 1100)
    img.alpha_composite(p.done())
    if v in (0, 2):
        s = 230 if v == 0 else 300
        earth = planet("terre", False, "smile").resize((s, s), Image.LANCZOS)
        img.alpha_composite(earth, (W - s - 70 if v == 0 else 90, 330))
    if v == 1:   # Soleil (sans visage) dans un ciel noir
        p = Pen(W, H, 2)
        for r, a in ((190, 30), (150, 60), (115, 110)):
            p.circ(850, 320, r, (255, 236, 140, a))
        p.circ(850, 320, 88, "#fff3bf", "#ffd43b", 6)
        img.alpha_composite(p.done())
    p = Pen(W, H, 2)
    hills(p, 1080, 45, "#7d8296", 3 + v, 0.9)
    hills(p, 1160, 30, "#a3a8ba", 13 + v, 1.3)
    p.rect(0, 1190, W, H, 0, "#b9bdcc")
    rnd = random.Random(7 + v)
    craters = [(170, 1290, 110), (880, 1260, 90), (560, 1700, 120), (980, 1560, 70), (120, 1600, 60),
               (420, 1250, 50), (760, 1850, 80)]
    for x, y, r in craters:
        p.ell(x, y, r, r * 0.32, "#8e93a6", OL, 3)
        p.ell(x + r * 0.06, y + r * 0.05, r * 0.82, r * 0.24, "#a1a6b8")
        p.arc(x, y - r * 0.02, r * 0.95, r * 0.3, 200, 340, "#d7dae4", 5)
    for _ in range(40):
        p.circ(rnd.uniform(0, W), rnd.uniform(1210, H), rnd.uniform(3, 8), "#9da2b4")
    img.alpha_composite(p.done())
    return img.convert("RGB")


# ================================================================ personnages
POMPON = lambda b=False, m="smile": lapin(b, m, True)
LUNETTE = lambda b=False, m="smile": planet("lune", b, m)


def pompon(**k):
    d = dict(fn=POMPON, x=W / 2, y=1420, sc=0.78, voice=(0.93, 1.3), name="Pompon le lapin", tag="#d6336c")
    d.update(k)
    return d


def lunette(**k):
    d = dict(fn=LUNETTE, x=W / 2, y=900, sc=1.0, voice="aigu", name="Lunette la Lune", tag="#868e96")
    d.update(k)
    return d


# ================================================================ objets et effets
def pop(F, sp, x, y, t, t0, sc=1.0, rot=0.0):
    if t < t0:
        return
    k = back_out(prog(t, t0, 0.5), 2.2)
    F.put(sp, x, y, sc=max(0.05, k * sc), rot=rot)


def twinkle(F, S, t, ymax=1000, n=10):
    rnd = random.Random(4 + S.idx)
    for i in range(n):
        x, y = rnd.uniform(60, W - 60), rnd.uniform(180, ymax)
        a = 0.5 + 0.5 * math.sin(t * rnd.uniform(1.5, 3.0) + i)
        F.put(art.mini_star(int(rnd.uniform(18, 32)), "#fff3bf"), x, y, alpha=0.3 + 0.6 * a, rot=(t * 25 + i * 30) % 360)


@lru_cache(None)
def boot(flip=False):
    """Empreinte de botte d'astronaute, avec ses rayures."""
    p = Pen(70, 130, 2)
    p.ell(35, 42, 28, 38, "#8e93a6")
    p.ell(35, 102, 22, 24, "#8e93a6")
    for y in range(14, 120, 16):
        p.line([(12, y), (58, y)], "#a1a6b8", 4)
    sp = p.done()
    return sp.transpose(Image.FLIP_LEFT_RIGHT) if flip else sp


@lru_cache(None)
def dust(r):
    p = Pen(2 * r + 4, 2 * r + 4, 2)
    p.circ(r + 2, r + 2, r, (215, 218, 228, 170))
    return p.done()


def fx_intro(F, S, t):
    twinkle(F, S, t, 700)
    pop(F, word_sprite("J'ARRIVE !", 80, "#ffffff", "#d6336c"), 720, 1180, t, S.cue(0) + 1.6, 1.0, math.sin(t * 3) * 4)


JUMP = {"t0": 0.0}


def fx_jump(F, S, t):
    """Pompon fait de très grands bonds (on le déplace avant que talk2 le dessine)."""
    twinkle(F, S, t, 1000)
    t0 = S.cue(1) + 0.3
    c = S.cast["pompon"]
    if t > t0:
        ph = ((t - t0) / 2.2) % 1
        c["y"] = 1420 - 430 * math.sin(math.pi * ph)
        if ph < 0.08 and t - t0 > 1.0:
            for i in range(6):
                a = math.pi * (0.1 + 0.8 * i / 5)
                F.put(dust(int(10 + i % 3 * 4)), W / 2 + math.cos(a) * 140 * (ph / 0.08 + 0.3), 1410 - math.sin(a) * 30)
    else:
        c["y"] = 1420
    # une toise qui montre la hauteur du saut
    pop(F, label("× 6 !", 64, "#e8590c"), 190, 820, t, S.cue(1) + 1.2, 1.0, math.sin(t * 3) * 4)
    pop(F, word_sprite("Hop !", 72, "#ffffff", "#d6336c"), 860, 760, t, t0 + 0.4, 1.0, math.sin(t * 4) * 6)


def fx_steps(F, S, t):
    twinkle(F, S, t, 1000)
    t0 = S.cue(0) + 0.6
    pts = [(160, 1840), (270, 1760), (330, 1660), (440, 1590), (500, 1500), (610, 1440)]
    for i, (x, y) in enumerate(pts):
        if t > t0 + i * 0.45:
            a = min(1.0, (t - t0 - i * 0.45) * 3)
            F.put(boot(i % 2 == 1), x, y, alpha=a, rot=-35, sc=0.85)
    pop(F, word_sprite("pas de vent", 66, "#ffffff", "#1c7ed6"), 300, 700, t, S.cue(1) + 0.5, 1.0, math.sin(t * 3) * 4)
    pop(F, word_sprite("pas de pluie", 66, "#ffffff", "#0b7285"), 760, 860, t, S.cue(1) + 1.6, 1.0,
        math.sin(t * 3 + 1) * 4)


@lru_cache(None)
def day_card(txt, col):
    return label(txt, 60, col)


def fx_day(F, S, t):
    twinkle(F, S, t, 1000)
    t0 = S.cue(1) + 0.6
    pop(F, day_card("JOUR : 2 semaines", "#f08c00"), W / 2, 600, t, t0, 1.0, math.sin(t * 2.5) * 2)
    pop(F, day_card("NUIT : 2 semaines", "#5f3dc4"), W / 2, 730, t, t0 + 1.6, 1.0, math.sin(t * 2.5 + 1) * 2)
    pop(F, word_sprite("ciel noir !", 64, "#ffffff", "#343a40"), 220, 880, t, S.cue(2) + 0.6, 1.0,
        math.sin(t * 3) * 4)


def fx_end(F, S, t):
    twinkle(F, S, t, 600)
    confetti_burst(F, W / 2, 500, t, 0.6, 70, seed=11)


V = dict(chips_x=W / 2, chips_y0=1590, mini_pos=(W - 140, H - 150))

SCENES = [
    talk2("3 FAITS SUR LA LUNE !", [
        ("pompon", "Coucou ! C'est Pompon. Je pars sur la Lune !"),
        ("lunette", "Viens vite ! Raconte mes trois secrets !"),
    ], bg_prairie, {"pompon": pompon(x=360, y=1500, sc=0.7, enter=("c0", -400, 1.0)),
                    "lunette": lunette(x=700, y=860, sc=1.05)},
        extras=fx_intro, lab_bg="#7048e8", **V),
    talk2("1 · SUPER SAUTS !", [
        ("mini", "Un : Pompon, pourquoi tu sautes si haut ?"),
        ("pompon", "Ici, je suis environ six fois plus léger que sur la Terre ! Alors hop… je saute très, très haut !"),
    ], lambda: bg_lune(0), {"pompon": pompon()}, extras=fx_jump, lab_bg="#e8590c",
        chip_items=[(1, "6 fois plus léger !", "#e8590c")], **V),
    talk2("2 · MES TRACES", [
        ("mini", "Deux : regarde le sol !"),
        ("pompon", "Sur la Lune, il n'y a pas d'air, donc pas de vent et pas de pluie."),
        ("pompon", "Les traces de pas des astronautes sont sûrement encore là !"),
    ], lambda: bg_lune(2), {"pompon": pompon(x=780, y=1440)}, extras=fx_steps, lab_bg="#1c7ed6",
        chip_items=[(2, "Les traces restent !", "#1c7ed6")], **V),
    talk2("3 · UN TRÈS LONG JOUR", [
        ("mini", "Trois : c'est bientôt la nuit ?"),
        ("pompon", "Pas encore ! Ici, une journée dure environ deux semaines… et la nuit aussi !"),
        ("pompon", "Et le ciel reste noir, même le jour !"),
    ], lambda: bg_lune(1), {"pompon": pompon(x=W / 2 + 40)}, extras=fx_day, lab_bg="#f08c00",
        chip_items=[(1, "Un jour = 2 semaines", "#f08c00")], **V),
    short_quiz("Pourquoi les traces de pas restent-elles sur la Lune ?",
               ["Il n'y a pas de vent", "Elles sont collées", "Elles sont gelées"], 0, [
                   "Petit quiz ! Pourquoi les traces de pas restent-elles sur la Lune ?",
                   "Parce qu'il n'y a pas de vent !"]),
    talk2("BRAVO !", [
        ("pompon", "Bravo ! Je rentre à mon terrier !"),
        ("lunette", "À bientôt ! Retrouve-nous dans la vidéo sur les fusées !"),
    ], bg_prairie, {"pompon": pompon(x=360, y=1500, sc=0.7), "lunette": lunette(x=700, y=860, sc=1.05)},
        extras=fx_end, lab_bg="#2b8a3e", last=True, **V),
]

if __name__ == "__main__":
    render_short("MiniWonder_Short_08_Lune", SCENES, "/home/claude/mw/out/short08", STYLE)
