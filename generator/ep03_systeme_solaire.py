"""Épisode 3 (exploration) : Le système solaire — les planètes parlent !"""
import math, random
from functools import lru_cache
from PIL import Image, ImageDraw, ImageChops, ImageFilter
from kit2 import *
import art
from art import Pen, eye, cheek, SS

OL = "#3a2e2a"

# ================================================================ décors : l'espace
SPACE_PAL = [
    ("#0b1a4a", "#3a1f6e"),   # bleu nuit -> violet
    ("#10173d", "#1d5a7a"),   # nuit -> bleu canard
    ("#1a0f3d", "#6a2a6e"),   # violet -> prune
    ("#081f3a", "#204f8a"),   # nuit -> bleu
    ("#22113f", "#a14a5a"),   # violet -> rose (près du Soleil)
    ("#0a2433", "#2f6e6a"),   # nuit -> vert d'eau (planètes lointaines)
]


@lru_cache(None)
def bg_space(variant=0):
    top, bot = SPACE_PAL[variant % len(SPACE_PAL)]
    img = to_img(vgrad(top, bot))
    rnd = random.Random(30 + variant)
    # nébuleuses douces
    neb = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(neb)
    cols = ["#ff6fa5", "#845ef7", "#4dabf7", "#51cf66", "#ffa94d"]
    for i in range(5):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(220, 420)
        c = hexc(cols[(i + variant) % 5], 45)
        d.ellipse([x - r, y - r * 0.6, x + r, y + r * 0.6], fill=c)
    neb = neb.filter(ImageFilter.GaussianBlur(90))
    img.alpha_composite(neb)
    p = Pen(W, H, 2)
    for _ in range(170):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 4.5)
        p.circ(x, y, r, (255, 255, 255, int(rnd.uniform(90, 230))))
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def rocket(size=170):
    p = Pen(200, 200)
    p.poly([(62, 130), (40, 175), (82, 150)], "#ff6b81", OL, 4)
    p.poly([(138, 130), (160, 175), (118, 150)], "#ff6b81", OL, 4)
    p.ell(100, 100, 42, 78, "#f1f3f5", OL, 5)
    p.poly([(68, 52), (100, 8), (132, 52)], "#ff6b81")
    p.circ(100, 88, 20, "#74c0fc", OL, 5)
    p.circ(94, 82, 6, (255, 255, 255, 220))
    p.poly([(85, 176), (100, 198), (115, 176)], "#ffd43b")
    img = p.done()
    return img.resize((size, size), Image.LANCZOS)


def space_fx(F, S, t):
    """Étoiles qui scintillent, étoile filante, petite fusée qui passe."""
    rnd = random.Random(5 + S.idx)
    for i in range(12):
        x, y = rnd.uniform(60, W - 60), rnd.uniform(60, H - 200)
        a = 0.5 + 0.5 * math.sin(t * rnd.uniform(1.5, 3.0) + i)
        F.put(art.mini_star(int(rnd.uniform(20, 36)), "#fff3bf"), x, y, alpha=0.35 + 0.6 * a,
              rot=(t * 30 + i * 20) % 360)
    # étoile filante
    per = 7.0
    k = ((t + S.idx * 2.3) % per) / 1.2
    if k < 1:
        x0, y0 = 300 + (S.idx * 377) % 1200, 80
        for j in range(8):
            kk = max(0, k - j * 0.025)
            F.put(art.mini_star(26 - j * 2, "#ffffff"), x0 + kk * 600, y0 + kk * 260, alpha=(1 - k) * (1 - j / 8))
    # fusée
    per2 = 16.0
    k2 = ((t + S.idx * 5.1) % per2) / 5.0
    if k2 < 1:
        x = -150 + k2 * (W + 300)
        y = 330 + 60 * math.sin(k2 * 6)
        F.put(rocket(110), x, y, rot=-90 + 8 * math.cos(k2 * 6))


# ================================================================ personnages : les planètes
def _masked(p, layer_fn, cx, cy, R):
    """Draw details with layer_fn(Pen) and keep only what falls inside the planet disc."""
    q = Pen(p.w, p.h, p.k)
    layer_fn(q)
    m = Image.new("L", q.img.size, 0)
    ImageDraw.Draw(m).ellipse([(cx - R) * p.k, (cy - R) * p.k, (cx + R) * p.k, (cy + R) * p.k], fill=255)
    a = ImageChops.multiply(q.img.split()[3], m)
    q.img.putalpha(a)
    p.img.alpha_composite(q.img)


def _face(p, cx, cy, R, blink, mouth_state, mcol=OL):
    er = R * 0.14
    eye(p, cx - R * 0.32, cy - R * 0.05, er, closed=blink)
    eye(p, cx + R * 0.32, cy - R * 0.05, er, closed=blink)
    cheek(p, cx - R * 0.55, cy + R * 0.22, R * 0.12)
    cheek(p, cx + R * 0.55, cy + R * 0.22, R * 0.12)
    art.mouth(p, cx, cy + R * 0.3, R * 0.17, mouth_state, mcol)


PLANET = {
    "mercure": dict(col="#b9b0a6", dark="#8f857a"),
    "venus": dict(col="#f2c46b", dark="#d79a3c"),
    "terre": dict(col="#3d8ce0", dark="#2a68b0"),
    "mars": dict(col="#e0663a", dark="#b8452a"),
    "jupiter": dict(col="#e8c9a0", dark="#b9875a"),
    "saturne": dict(col="#f0d08a", dark="#d2a85a"),
    "uranus": dict(col="#9be3e6", dark="#62b9c2"),
    "neptune": dict(col="#3f6fe0", dark="#2a4fae"),
    "lune": dict(col="#e9e9ee", dark="#b8b8c4"),
}


@lru_cache(None)
def planet(kind, blink=False, mouth_state="smile"):
    spec = PLANET[kind]
    wide = kind == "saturne"
    tall = kind == "uranus"
    Wc, Hc = (560, 380) if wide else ((380, 470) if tall else (380, 380))
    p = Pen(Wc, Hc)
    cx, cy, R = Wc / 2, Hc / 2 + (10 if wide else 0), 150
    if tall:
        # anneau vertical, derrière (Uranus roule sur le côté)
        p.ell(cx, cy, 34, 225, None, "#c7f2f4", 10)
    if wide:
        p.arc(cx, cy + 70, 265, 70, 180, 360, "#c9a55e", 26)
        p.arc(cx, cy + 70, 265, 70, 180, 360, "#f4dfa8", 12)
    # ombre portée douce + corps
    p.circ(cx + 6, cy + 8, R, (0, 0, 0, 60))
    p.circ(cx, cy, R, spec["col"])

    def details(q):
        rnd = random.Random(hash(kind) % 1000)
        if kind in ("mercure", "lune"):
            for x, y, r in ((-80, -70, 30), (70, -95, 22), (95, 40, 28), (-100, 60, 20), (10, -120, 16), (-30, 110, 18)):
                q.circ(cx + x, cy + y, r, spec["dark"])
                q.circ(cx + x - r * 0.2, cy + y - r * 0.2, r * 0.65, (255, 255, 255, 50))
        elif kind == "venus":
            for i in range(5):
                y = cy - 120 + i * 60
                pts = [(cx - 170 + k * 20, y + 14 * math.sin(k / 2 + i)) for k in range(19)]
                q.stroke(pts, "#f8dc9c" if i % 2 else "#e3a94f", 20)
        elif kind == "terre":
            for pts in (
                [(-110, -90), (-40, -120), (-10, -70), (-50, -20), (-110, -10), (-140, -50)],
                [(40, -40), (110, -70), (150, 0), (110, 70), (60, 40)],
                [(-90, 60), (-30, 50), (-10, 110), (-70, 140), (-120, 110)],
            ):
                q.poly([(cx + x, cy + y) for x, y in pts], "#5cbf5a")
            q.ell(cx, cy - 140, 90, 26, "#ffffff")
            q.ell(cx, cy + 145, 80, 20, "#ffffff")
            q.ell(cx + 60, cy - 105, 50, 14, (255, 255, 255, 200))
        elif kind == "mars":
            q.ell(cx, cy - 145, 70, 26, "#ffffff")
            for x, y, rx, ry in ((-80, -40, 50, 28), (60, 80, 70, 30), (90, -60, 35, 20), (-60, 100, 40, 18)):
                q.ell(cx + x, cy + y, rx, ry, spec["dark"])
        elif kind == "jupiter":
            cols = ["#f3e0c0", "#c98b5a", "#ead2ad", "#b9875a", "#f3e0c0", "#d39a66", "#ead2ad"]
            for i, c in enumerate(cols):
                y = cy - 150 + i * 44
                q.rect(cx - 160, y, cx + 160, y + 44, 0, c)
            q.ell(cx + 70, cy + 95, 42, 24, "#c0462e", "#8f2f1e", 4)
        elif kind == "saturne":
            for i, c in enumerate(["#f6e2a8", "#e3b866", "#f6e2a8", "#d9ad5c", "#f6e2a8"]):
                q.rect(cx - 160, cy - 150 + i * 62, cx + 160, cy - 88 + i * 62, 0, c)
        elif kind == "uranus":
            q.ell(cx - 40, cy - 70, 90, 40, (255, 255, 255, 60))
        elif kind == "neptune":
            for i in range(4):
                y = cy - 100 + i * 60
                q.stroke([(cx - 160 + k * 25, y + 8 * math.sin(k / 2 + i)) for k in range(14)], "#6e95f0", 12)
            q.ell(cx - 70, cy + 80, 34, 20, "#1f3a8a")
        # reflet
        q.ell(cx - 60, cy - 70, 55, 35, (255, 255, 255, 55))

    _masked(p, details, cx, cy, R)
    p.circ(cx, cy, R, None, OL, 6)
    _face(p, cx, cy, R, blink, mouth_state)
    if wide:
        # anneau devant
        p.arc(cx, cy + 70, 265, 70, 8, 172, "#c9a55e", 26)
        p.arc(cx, cy + 70, 265, 70, 8, 172, "#f4dfa8", 12)
    if kind == "terre":
        pass
    return p.done()


@lru_cache(None)
def soleil(blink=False, mouth_state="smile"):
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
    _face(p, cx, cy, R, blink, mouth_state, "#a33a0a")
    return p.done()


def pfn(kind):
    return lambda b=False, m="smile": planet(kind, b, m)


SOL = lambda b=False, m="smile": soleil(b, m)

# ================================================================ 0. intro
s_intro = intro2("Les planètes du système solaire", [
    "Bonjour les petits astronautes ! Ici Mini, l'étoile de MiniWonder !",
    "Combien y a-t-il de planètes autour du Soleil ? À la fin de cette vidéo, tu les connaîtras toutes, une par une !",
    "Attache ta ceinture : aujourd'hui, ce sont les planètes elles-mêmes qui vont te parler ! Trois, deux, un… décollage !",
], lambda: bg_space(0), extras=space_fx, title_ol="#5f3dc4")


# ================================================================ 1. le système solaire (orbites)
ORB = [("mercure", 175, 0.22, 1.9), ("venus", 255, 0.3, 1.5), ("terre", 340, 0.32, 1.25), ("mars", 425, 0.28, 1.05),
       ("jupiter", 545, 0.55, 0.7), ("saturne", 665, 0.45, 0.55), ("uranus", 775, 0.38, 0.42),
       ("neptune", 875, 0.38, 0.34)]
SUNX, SUNY = 960, 590


@lru_cache(None)
def orbits_sprite():
    p = Pen(W, H, 2)
    for _, rx, _, _ in ORB:
        p.ell(SUNX, SUNY, rx, rx * 0.3, None, (255, 255, 255, 70), 3)
    return p.done()


def orbit_pos(i, t):
    _, rx, _, sp = ORB[i]
    a = [0.5, 2.6, 4.7, 1.5, 3.6, 5.6, 2.1, 4.1][i] + t * sp * 0.2
    return SUNX + rx * math.cos(a), SUNY + rx * 0.3 * math.sin(a), math.sin(a)


def system_actor(F, S, t, shift):
    ko = clamp(prog(t, S.cue(2) - 0.2, 0.8))
    if ko > 0:
        F.put(orbits_sprite(), W / 2, H / 2, alpha=ko)
    items = []
    for i, (kind, rx, sc, sp) in enumerate(ORB):
        t0 = S.cue(1) + 1.6 + i * 0.35
        k = back_out(prog(t, t0, 0.5), 2.2)
        if k <= 0.02:
            continue
        x, y, depth = orbit_pos(i, t)
        items.append((depth, kind, x, y, sc * max(0.05, k), i))
    behind = [it for it in items if it[0] < 0]
    front = [it for it in items if it[0] >= 0]
    for d_, kind, x, y, sc, i in behind:
        F.put(planet(kind, blinking(t, i)), x, y, sc)
    k = back_out(prog(t, S.cue(1) - 0.1, 0.6), 2.0)
    if k > 0.02:
        F.put(soleil(blinking(t, 2)), SUNX, SUNY, 0.42 * max(0.05, k), rot=math.sin(t) * 4)
    for d_, kind, x, y, sc, i in front:
        F.put(planet(kind, blinking(t, i)), x, y, sc)
    if t > S.cue(3) - 0.2:
        x, y, _ = orbit_pos(2, t)
        pop_label(F, S, t, "La Terre", x, y - 70, S.cue(3) - 0.2, 40, "#51cf66")
    pop_label(F, S, t, "Orbite", 420, 975, S.cue(2) + 0.3, 48, "#845ef7")
    pop_label(F, S, t, "8 planètes", 820, 975, S.cue(1) + 2.2, 48, "#ff922b")


s_system = topic2("LE SYSTÈME SOLAIRE", [
    "Le système solaire, c'est la grande famille du Soleil.",
    "Au centre, il y a le Soleil. Et autour de lui, huit planètes tournent sans jamais s'arrêter.",
    "Chaque planète suit son propre chemin autour du Soleil. Ce chemin s'appelle une orbite.",
    "Et notre planète, la Terre, c'est la troisième en partant du Soleil. Allons dire bonjour à toute la famille !",
], lambda: bg_space(1), system_actor, extras=space_fx, lab_bg="#845ef7")
_b1 = s_system.sfx_fn
s_system.sfx_fn = lambda S: _b1(S) + [("pop", S.cue(1) + 1.6 + i * 0.35) for i in range(8)] + [("sparkle", S.cue(2) + 0.3)]

# ================================================================ 2. le Soleil (dialogue)
s_sun = talk2("LE SOLEIL", [
    ("mini", "Voici le chef de la famille ! Bonjour, Sol !"),
    ("sol", "Bonjour les enfants ! Je suis Sol, le Soleil. Et tu sais quoi ? Je ne suis pas une planète : je suis une étoile !"),
    ("mini", "Une étoile, comme moi ?"),
    ("sol", "Oui, Mini ! Mais moi, je suis une énorme boule de gaz très, très chaude, qui brille toute seule."),
    ("sol", "Je suis si grand que plus d'un million de Terres pourraient tenir à l'intérieur de moi !"),
    ("mini", "Waouh ! Et ta lumière, elle met longtemps pour arriver jusqu'à la Terre ?"),
    ("sol", "Environ huit minutes ! C'est moi qui donne la lumière et la chaleur dont les plantes, les animaux et toi avez besoin."),
], lambda: bg_space(4), {
    "sol": dict(fn=SOL, x=520, y=930, sc=1.15, voice="grave", name="Sol le Soleil", tag="#f08c00"),
}, extras=space_fx, lab_bg="#f08c00",
    chip_items=[(1, "Une étoile !", "#f08c00"), (4, "+ d'1 million de Terres", "#ff6b81"), (6, "Lumière : 8 minutes", "#4dabf7")])

# ================================================================ 3. Mercure et Vénus (dialogue)
s_merc = talk2("MERCURE ET VÉNUS", [
    ("mini", "Tout près du Soleil, il y a une toute petite planète. Coucou !"),
    ("mercure", "Salut ! Moi, c'est Mirko, la planète Mercure ! Je suis la plus petite planète, et la plus proche du Soleil."),
    ("mercure", "Et je suis très rapide : je fais le tour du Soleil en seulement quatre-vingt-huit jours ! Toi, il te faut une année entière."),
    ("venus", "Et moi, je suis Vénia, la planète Vénus ! Je suis la deuxième planète."),
    ("mini", "Vénia, on dit que tu es la plus chaude de toutes ?"),
    ("venus", "C'est vrai ! Je suis entourée d'un épais manteau de nuages qui garde la chaleur, comme une couverture. Il fait plus chaud chez moi que dans un four !"),
    ("mercure", "Et raconte-leur ta drôle de manie !"),
    ("venus", "Je tourne sur moi-même à l'envers ! Chez moi, le Soleil se lève à l'ouest, et se couche à l'est."),
], lambda: bg_space(0), {
    "mercure": dict(fn=pfn("mercure"), x=300, y=860, sc=0.75, voice="tres_aigu", name="Mirko (Mercure)", tag="#868e96"),
    "venus": dict(fn=pfn("venus"), x=740, y=930, sc=1.15, voice="doux", name="Vénia (Vénus)", tag="#e8590c",
                  enter=("c3", -400, 1.4)),
}, extras=space_fx, lab_bg="#e8590c",
    chip_items=[(2, "1 an = 88 jours", "#868e96"), (5, "La plus chaude", "#e8590c"), (7, "Tourne à l'envers", "#845ef7")])

# ================================================================ 4. la Terre et la Lune (dialogue)
s_earth = talk2("LA TERRE", [
    ("mini", "Et voici la troisième planète… notre maison !"),
    ("terre", "Bonjour ! Je suis Terra, la planète Terre. C'est sur moi que tu habites !"),
    ("terre", "L'eau recouvre environ sept dixièmes de ma surface. C'est pour ça que, vue de l'espace, je suis toute bleue."),
    ("terre", "Et je suis la seule planète où l'on connaît la vie : des plantes, des animaux, et des enfants comme toi !"),
    ("lune", "Et moi, alors ? Je suis Lunette, la Lune ! Je tourne autour de Terra depuis toujours."),
    ("mini", "Terra, combien de temps mets-tu pour faire le tour du Soleil ?"),
    ("terre", "Une année : trois cent soixante-cinq jours ! Et pendant ce voyage, on passe par les quatre saisons."),
], lambda: bg_space(3), {
    "terre": dict(fn=pfn("terre"), x=430, y=930, sc=1.25, voice="moyen", name="Terra (la Terre)", tag="#1c7ed6"),
    "lune": dict(fn=pfn("lune"), x=880, y=700, sc=0.55, voice="aigu", name="Lunette (la Lune)", tag="#868e96",
                 enter=("c4", 1300, 1.3)),
}, extras=space_fx, lab_bg="#1c7ed6",
    chip_items=[(2, "Eau : 7/10", "#1c7ed6"), (3, "La vie !", "#51cf66"), (6, "1 an = 365 jours", "#ff922b")])

# ================================================================ 5. Mars (dialogue)
s_mars = talk2("MARS", [
    ("mini", "On continue le voyage ! Quatrième planète… elle est toute rouge !"),
    ("mars", "Bonjour ! Je suis Marcel, la planète Mars. On m'appelle la planète rouge."),
    ("mini", "Pourquoi es-tu rouge, Marcel ?"),
    ("mars", "Mon sol est couvert d'une poussière pleine de rouille ! C'est elle qui me donne cette couleur."),
    ("mars", "Et j'ai le plus grand volcan de tout le système solaire : le mont Olympe. Il est presque trois fois plus haut que la plus haute montagne de la Terre !"),
    ("mars", "J'ai aussi deux toutes petites lunes, et des robots venus de la Terre se promènent sur moi pour m'étudier."),
    ("mini", "Super ! Et toi, reste bien avec nous : tout à l'heure, il y aura un grand quiz !"),
], lambda: bg_space(2), {
    "mars": dict(fn=pfn("mars"), x=500, y=940, sc=1.25, voice=(1.0, 0.95), name="Marcel (Mars)", tag="#c92a2a"),
}, extras=space_fx, lab_bg="#c92a2a",
    chip_items=[(1, "La planète rouge", "#c92a2a"), (3, "Poussière = rouille", "#e8590c"), (4, "Mont Olympe : ×3", "#845ef7")])

# ================================================================ 6. Jupiter (dialogue)
s_jup = talk2("JUPITER", [
    ("mini", "Oh là là ! Regarde cette planète… elle est gigantesque !"),
    ("jupiter", "Ho ho ho ! Bonjour ! Je suis Jupi, la planète Jupiter. Je suis la plus grosse planète du système solaire !"),
    ("jupiter", "Je suis si grande que plus de mille trois cents Terres pourraient tenir à l'intérieur de moi."),
    ("mini", "Et c'est quoi, cette grande tache rouge, sur ton ventre ?"),
    ("jupiter", "C'est une immense tempête qui tourne depuis des centaines d'années ! Elle est plus grande que la Terre entière."),
    ("jupiter", "Et attention : on ne peut pas marcher sur moi. Je suis faite surtout de gaz, comme une énorme boule de nuages !"),
], lambda: bg_space(1), {
    "jupiter": dict(fn=pfn("jupiter"), x=520, y=960, sc=1.6, voice="grave", name="Jupi (Jupiter)", tag="#b9875a"),
}, extras=space_fx, lab_bg="#b9875a",
    chip_items=[(1, "La plus grosse", "#b9875a"), (2, "+ de 1 300 Terres", "#ff6b81"), (4, "Tache rouge = tempête", "#c92a2a")])

# ================================================================ 7. Saturne (dialogue)
s_sat = talk2("SATURNE", [
    ("mini", "Et voici la plus élégante de la famille, avec ses beaux anneaux !"),
    ("saturne", "Merci, Mini ! Je suis Satine, la planète Saturne, la sixième planète."),
    ("saturne", "Mes anneaux sont faits de milliards de morceaux de glace et de roche, des tout petits comme des grains de sable, et d'autres aussi gros qu'une maison."),
    ("jupiter", "Et dis-leur ton secret, Satine !"),
    ("saturne", "Je suis énorme, mais très légère ! Si on trouvait une baignoire assez grande, je pourrais flotter sur l'eau !"),
    ("mini", "Une planète qui flotte dans le bain ! Trop rigolo !"),
], lambda: bg_space(2), {
    "saturne": dict(fn=pfn("saturne"), x=540, y=950, sc=1.35, voice="doux", name="Satine (Saturne)", tag="#d2a85a"),
    "jupiter": dict(fn=pfn("jupiter"), x=1080, y=520, sc=0.45, voice="grave", name="Jupi (Jupiter)", tag="#b9875a",
                    enter=("c3", 2200, 1.3)),
}, extras=space_fx, lab_bg="#d2a85a", chips_y0=650,
    chip_items=[(2, "Anneaux de glace", "#4dabf7"), (4, "Elle pourrait flotter", "#51cf66")])

# ================================================================ 8. Uranus et Neptune (dialogue)
s_far = talk2("URANUS ET NEPTUNE", [
    ("mini", "Brrr… On arrive tout au bout du système solaire. Il fait très froid ici !"),
    ("uranus", "Salut ! Je suis Ulysse, la planète Uranus. Regarde-moi bien : je suis couchée sur le côté !"),
    ("uranus", "Les autres planètes tournent comme des toupies. Moi, je roule autour du Soleil, comme une balle !"),
    ("neptune", "Et moi, je suis Nep, la planète Neptune, la huitième et la plus lointaine !"),
    ("neptune", "Chez moi souffle le vent le plus fort de tout le système solaire : plus de deux mille kilomètres à l'heure !"),
    ("mini", "Et ton année, Nep, elle dure combien de temps ?"),
    ("neptune", "Cent soixante-cinq années de la Terre ! Depuis qu'on m'a découverte, je n'ai fait qu'un seul tour du Soleil !"),
    ("mini", "Et Pluton ? Elle est encore plus loin. Mais elle est si petite qu'on l'appelle une planète naine."),
], lambda: bg_space(5), {
    "uranus": dict(fn=pfn("uranus"), x=310, y=900, sc=0.9, voice="aigu", name="Ulysse (Uranus)", tag="#15aabf"),
    "neptune": dict(fn=pfn("neptune"), x=780, y=930, sc=1.05, voice=(1.0, 1.15), name="Nep (Neptune)", tag="#364fc7",
                    enter=("c3", 2200, 1.4)),
}, extras=space_fx, lab_bg="#15aabf",
    chip_items=[(1, "Couchée sur le côté", "#15aabf"), (4, "Vent : 2 000 km/h", "#364fc7"), (6, "1 an = 165 ans", "#ff922b")])

# ================================================================ 9. la phrase magique
MNEMO = ["Me", "Voici", "Tout", "Mouillé", "J'ai", "Suivi", "Un", "Nuage"]
NAMES = ["Mercure", "Vénus", "Terre", "Mars", "Jupiter", "Saturne", "Uranus", "Neptune"]
KINDS = [o[0] for o in ORB]
ROW_SC = [0.42, 0.5, 0.52, 0.46, 0.62, 0.48, 0.5, 0.5]


def mnemo_actor(F, S, t, shift):
    t_start = S.cue(1) + 1.2
    step = (S.cue(2) - 0.4 - t_start) / 8
    for i, kind in enumerate(KINDS):
        x = 160 + i * 222
        t0 = S.cue(1) - 0.3 + i * 0.18
        k = back_out(prog(t, t0, 0.5), 2.2)
        if k <= 0.02:
            continue
        sx, sy, rot, hop = dance_params(S, t, 0.5, i * 0.12)
        tw = t_start + i * step
        lit = t >= tw
        jump = math.sin(math.pi * clamp((t - tw) / 0.5)) * 50 if lit else 0
        sc = ROW_SC[i] * (0.9 if kind != "saturne" else 0.75)
        F.put(planet(kind, blinking(t, i)), x, 600 - hop - jump, sc * max(0.05, k), rot=rot)
        if lit:
            kk = back_out(prog(t, tw, 0.45), 2.4)
            F.put(word_sprite(MNEMO[i], 62, "#ffd43b", "#5f3dc4"), x, 400, sc=max(0.05, kk),
                  rot=math.sin(t * 3 + i) * 3)
            F.put(label(NAMES[i], 34, WIPE_COLS[i % 6]), x, 790, sc=max(0.05, kk))


s_mnemo = topic2("UNE PHRASE MAGIQUE", [
    "Comment se souvenir de l'ordre des planètes ? J'ai une phrase magique !",
    "Écoute bien, et répète avec moi : Me Voici Tout Mouillé, J'ai Suivi Un Nuage !",
    "Chaque mot commence comme une planète : Mercure, Vénus, Terre, Mars, Jupiter, Saturne, Uranus, Neptune !",
    "Allez, encore une fois, tous ensemble : Me Voici Tout Mouillé, J'ai Suivi Un Nuage !",
], lambda: bg_space(3), mnemo_actor, extras=space_fx, lab_bg="#5f3dc4", mini_pos=(W - 150, H - 110))
_b2 = s_mnemo.sfx_fn


def _mn_sfx(S):
    t_start = S.cue(1) + 1.2
    step = (S.cue(2) - 0.4 - t_start) / 8
    return _b2(S) + [("pop", t_start + i * step) for i in range(8)] + [("sparkle", S.cue(3))]


s_mnemo.sfx_fn = _mn_sfx

# ================================================================ 10. récap
def recap_actor(F, S, t, shift):
    t0 = S.cue(1) - 0.2
    k = back_out(prog(t, t0, 0.5), 2.2)
    if k > 0.02:
        F.put(soleil(blinking(t, 1)), 260, 560, 0.62 * k, rot=math.sin(t) * 4)
        pop_label(F, S, t, "1 étoile", 260, 790, t0, 42, "#f08c00")
    small = ["mercure", "venus", "terre", "mars"]
    big = ["jupiter", "saturne", "uranus", "neptune"]
    for g, (grp, cue, cx, lab, col) in enumerate(((small, 2, 760, "4 planètes rocheuses", "#e8590c"),
                                                   (big, 3, 1420, "4 planètes géantes", "#4dabf7"))):
        tg = S.cue(cue) - 0.2
        for i, kind in enumerate(grp):
            kk = back_out(prog(t, tg + i * 0.2, 0.5), 2.2)
            if kk <= 0.02:
                continue
            sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.25 + g * 0.1)
            x = cx + (i - 1.5) * (130 if g == 0 else 165)
            sc = (0.34 if g == 0 else 0.42) * (0.8 if kind == "saturne" else 1)
            F.put(planet(kind, blinking(t, i + g)), x, 560 - hop, sc * kk, rot=rot)
        pop_label(F, S, t, lab, cx, 790, tg, 42, col)


s_recap = topic2("RÉCAPITULONS", [
    "Récapitulons notre grand voyage dans l'espace !",
    "Au centre, il y a le Soleil. Ce n'est pas une planète : c'est une étoile.",
    "Près de lui tournent quatre petites planètes faites de roche : Mercure, Vénus, la Terre et Mars.",
    "Plus loin, il y a quatre planètes géantes : Jupiter, Saturne, Uranus et Neptune.",
    "Maintenant, c'est l'heure du quiz ! Prêt pour le décollage ?",
], lambda: bg_space(0), recap_actor, extras=space_fx, lab_bg="#ff6b81")
_b3 = s_recap.sfx_fn
s_recap.sfx_fn = lambda S: _b3(S) + [("boing", S.cue(1)), ("boing", S.cue(2)), ("boing", S.cue(3)), ("sparkle", S.cue(4))]

# ================================================================ quiz + fin
q1 = quiz2(1, "Quelle est la plus grosse planète ?", ["Mars", "Jupiter", "Mercure"], 1, [
    "Première question ! Quelle est la plus grosse planète du système solaire ? Mars, Jupiter, ou Mercure ?",
    "C'est Jupiter ! Plus de mille trois cents Terres pourraient tenir dedans. Ho ho ho, dit Jupi !",
])
q2 = quiz2(2, "Quelle planète est la planète rouge ?", ["Mars", "Vénus", "Neptune"], 0, [
    "Deuxième question ! Quelle planète appelle-t-on la planète rouge ? Mars, Vénus, ou Neptune ?",
    "Bravo ! C'est Mars, la planète de Marcel, couverte de poussière rouillée !",
])
q3 = quiz2(3, "Le Soleil, c'est…", ["Une planète", "Une étoile", "Une lune"], 1, [
    "Dernière question ! Le Soleil, c'est une planète, une étoile, ou une lune ?",
    "Oui ! Le Soleil est une étoile, une énorme boule de gaz qui brille toute seule !",
])

s_out = outro2([
    "Génial ! Tu connais maintenant les huit planètes du système solaire !",
    "Sol, Terra, Jupi, Satine et Nep te disent : à bientôt, petit astronaute ! Ce soir, regarde le ciel avec un adulte : tu verras peut-être briller Vénus !",
    "À très vite pour un nouveau voyage sur MiniWonder !",
], lambda: bg_space(4), parade=[(lambda b: soleil(b), 0.52), (lambda b: planet("terre", b), 0.55),
                                 (lambda b: planet("jupiter", b), 0.66), (lambda b: planet("saturne", b), 0.5),
                                 (lambda b: planet("neptune", b), 0.55)], extras=space_fx)

SCENES = [s_intro, s_system, s_sun, s_merc, s_earth, s_mars, s_jup, s_sat, s_far, s_mnemo, s_recap, q1, q2, q3, s_out]

STYLE = 2  # len(published.videos) % 4

if __name__ == "__main__":
    import sys
    only = set(map(int, sys.argv[1:])) if len(sys.argv) > 1 else None
    render_video("MiniWonder_03_Le_systeme_solaire", SCENES, "/home/claude/mw/out/systeme-solaire",
                 music_fn=music_for(SCENES, STYLE), sfx_fn=music2.sfx, music_gain=0.5, duck_depth=0.6, only=only)
