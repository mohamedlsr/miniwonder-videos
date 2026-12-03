"""Épisode 9 (experience) : Comment pousse une plante ?
Pousse la plante, Gigi le ver de terre, Tourni le tournesol et Zézette l'abeille
font trois expériences sans danger avec Mini : le haricot dans un bocal, la plante qui cherche
la lumière et la fleur blanche qui devient bleue."""
import math, random, os, sys
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell

OL = "#3a2e2a"
GREEN, GREEN_D, LEAF = "#51cf66", "#2b8a3e", "#69db7c"
TERRA, TERRA_D = "#e8804a", "#c25a28"
BLUE_DYE = "#1c7ed6"


# ================================================================ décors
@lru_cache(None)
def bg_window(v=0):
    """Le coin des petits jardiniers : mur clair, grande fenêtre ensoleillée, rebord en bois."""
    wall, deco = (("#fff3bf", "#ffe066") if v == 0 else ("#e3fafc", "#99e9f2"))
    img = to_img(vgrad(wall, "#ffffff"))
    p = Pen(W, H, 2)
    # frise de petites feuilles sur le mur
    for i in range(16):
        x = 60 + i * 120
        p.poly(rot_ell(x, 60, 30, 12, 30 if i % 2 else -30, 24), deco)
    # fenêtre (à droite)
    x0, y0, x1, y1 = 1130, 150, 1780, 700
    p.rect(x0 - 24, y0 - 24, x1 + 24, y1 + 24, 20, "#ffffff", OL, 5)
    sky = to_img(vgrad("#74c0fc", "#d0ebff", h=y1 - y0, w=x1 - x0))
    img.alpha_composite(sky, (x0, y0))
    p.circ(x1 - 140, y0 + 120, 70, "#ffe066")
    p.circ(x1 - 140, y0 + 120, 100, (255, 224, 102, 90))
    p.ell(x0 + 170, y0 + 150, 110, 38, "#ffffff")
    p.ell(x0 + 230, y0 + 125, 70, 38, "#ffffff")
    hills_pts = [(x, y1 - 90 + 25 * math.sin(x / 90)) for x in range(x0, x1 + 1, 10)]
    p.poly(hills_pts + [(x1, y1), (x0, y1)], "#8ce99a")
    p.rect((x0 + x1) / 2 - 10, y0, (x0 + x1) / 2 + 10, y1, 0, "#ffffff", OL, 3)
    p.rect(x0, (y0 + y1) / 2 - 10, x1, (y0 + y1) / 2 + 10, 0, "#ffffff", OL, 3)
    # rayons de lumière qui entrent
    p.poly([(x0, y0 + 60), (x0, y1), (760, 1080), (380, 1080)], (255, 244, 180, 70))
    # rideaux
    for xc, s in ((x0 - 40, -1), (x1 + 40, 1)):
        p.poly([(xc, y0 - 50), (xc + s * 90, y0 - 50), (xc + s * 60, y1 + 60), (xc - s * 10, y1 + 60)],
               "#ff8787" if v == 0 else "#b197fc", OL, 4)
    p.rect(x0 - 160, y0 - 70, x1 + 160, y0 - 44, 12, "#a0703c", OL, 3)
    # petite étagère avec pots à gauche
    p.rect(120, 330, 640, 350, 6, "#a0703c", OL, 3)
    for x, col in ((190, "#74c0fc"), (330, "#ffa8a8"), (470, "#b2f2bb"), (590, "#ffd43b")):
        p.poly([(x - 34, 250), (x + 34, 250), (x + 26, 330), (x - 26, 330)], col, OL, 3)
        for a in (-40, 0, 40):
            aa = math.radians(a - 90)
            p.poly(rot_ell(x + 34 * math.cos(aa), 245 + 34 * math.sin(aa), 22, 10, a - 90, 20), GREEN, OL, 2)
    # rebord / table en bois
    p.rect(-20, 760, W + 20, 800, 10, "#f0b56b", OL, 4)
    p.rect(0, 800, W, H, 0, "#d9954c")
    for y in (870, 960, 1040):
        p.line([(0, y), (W, y)], "#c4823b", 4)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_under():
    """Coupe du sol : un peu de ciel et d'herbe en haut, la terre, des cailloux, des racines et des galeries."""
    img = to_img(vgrad("#8fd3ff", "#d0ebff", h=H))
    p = Pen(W, H, 2)
    gy = 250
    soil = [("#9c6b3f", gy), ("#8a5a33", 470), ("#7a4e2b", 700), ("#6b4426", 900)]
    for col, y in soil:
        hills_pts = [(x, y + 14 * math.sin(x / 140 + y)) for x in range(0, W + 21, 20)]
        p.poly(hills_pts + [(W, H), (0, H)], col)
    p.rect(-10, gy - 20, W + 10, gy + 18, 0, "#69db7c")
    rnd = random.Random(8)
    for x in range(0, W, 12):
        p.line([(x, gy - 10), (x + rnd.uniform(-5, 5), gy - rnd.uniform(18, 40))], "#40c057", 4)
    # galeries de Gigi
    for pts in (bezier((80, 330), (300, 520), (120, 760), (380, 1000), 50),
                bezier((560, 1080), (700, 850), (930, 900), (1000, 620), 50)):
        p.stroke(pts, "#4e3220", 54, 54)
    # cailloux
    for _ in range(26):
        x, y = rnd.uniform(0, W), rnd.uniform(gy + 60, H)
        p.ell(x, y, rnd.uniform(14, 30), rnd.uniform(10, 20), "#adb5bd", OL, 2)
    # petites feuilles mortes en surface du sol
    for x in (700, 760, 1600):
        p.poly(rot_ell(x, gy + 8, 30, 12, 15, 20), "#e8a33d", OL, 2)
    # la plante en surface (Pousse vue de loin) et ses racines
    cx = 1260
    p.stroke([(cx, gy), (cx + 8, gy - 100), (cx, gy - 190)], "#4caf50", 16, 12, OL, 3)
    for s in (-1, 1):
        p.poly(rot_ell(cx + s * 60, gy - 180, 62, 26, -s * 20, 30), LEAF, OL, 3)
    roots = [((cx, gy), (cx - 20, 500), (cx + 30, 700), (cx - 10, 940)),
             ((cx, gy + 60), (cx - 180, 380), (cx - 260, 560), (cx - 320, 700)),
             ((cx, gy + 60), (cx + 170, 360), (cx + 280, 540), (cx + 330, 720)),
             ((cx, gy + 200), (cx - 90, 480), (cx - 150, 640), (cx - 130, 820)),
             ((cx, gy + 200), (cx + 100, 470), (cx + 150, 650), (cx + 140, 860))]
    for r in roots:
        pts = bezier(*r, 40)
        p.stroke(pts, "#f3e1b9", 16, 5, "#b9925a", 2)
        for i in range(6, 38, 4):   # poils absorbants
            x, y = pts[i]
            for s in (-1, 1):
                p.line([(x, y), (x + s * 16, y + 8)], "#f8ecd0", 2)
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_meadow(v=0):
    """Une prairie fleurie (v=0) ou un champ de tournesols au loin (v=1)."""
    img = to_img(vgrad("#74c0fc" if v == 0 else "#99e9f2", "#fff9db"))
    p = Pen(W, H, 2)
    hills(p, 600, 40, "#b2f2bb", 5, 0.7)
    hills(p, 700, 30, "#8ce99a", 15, 1.0)
    p.rect(0, 840, W, H, 0, "#69db7c")
    hills(p, 820, 20, "#69db7c", 25, 1.3)
    rnd = random.Random(40 + v)
    if v == 1:   # tournesols au loin
        for i in range(22):
            x, y = 60 + i * 88 + rnd.uniform(-20, 20), 690 + rnd.uniform(-15, 15)
            p.line([(x, y), (x, y + 80)], "#2f9e44", 6)
            for k in range(10):
                a = 2 * math.pi * k / 10
                p.circ(x + 20 * math.cos(a), y + 20 * math.sin(a), 11, "#fcc419")
            p.circ(x, y, 12, "#8d5524")
    for _ in range(90):
        x, y = rnd.uniform(0, W), rnd.uniform(860, H)
        p.line([(x, y), (x + rnd.uniform(-6, 6), y - rnd.uniform(16, 34))], "#40c057", 4)
    img.alpha_composite(p.done())
    if v == 0:
        cols = ["#ff6fa5", "#ffd43b", "#b197fc", "#ff922b", "#ffffff", "#74c0fc"]
        for i in range(13):
            x = 40 + i * 150 + rnd.uniform(-30, 30)
            fl = art.flower(int(rnd.uniform(90, 130)), cols[i % 6])
            img.alpha_composite(fl, (int(x - fl.width / 2), int(rnd.uniform(880, 960) - fl.height)))
    return img.convert("RGB")


# ================================================================ personnages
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


@lru_cache(None)
def tournesol(blink=False, mouth_state="smile"):
    """Tourni le tournesol : grand cœur brun clair avec le visage, pétales jaunes."""
    p = Pen(520, 800)
    cx, cy = 260, 240
    p.stroke(bezier((cx, 790), (cx - 20, 600), (cx + 20, 460), (cx, 300), 40), "#40c057", 34, 26, OL, 4)
    for s, y in ((-1, 560), (1, 470)):
        p.poly(rot_ell(cx + s * 100, y, 100, 42, -s * 25, 40), GREEN, OL, 4)
        p.line([(cx, y + 20), (cx + s * 180, y - 25)], "#2f9e44", 4)
    for k in range(18):
        a = 2 * math.pi * k / 18
        p.poly(rot_ell(cx + 165 * math.cos(a), cy + 165 * math.sin(a), 70, 32, math.degrees(a), 30),
               "#fcc419" if k % 2 else "#fab005", OL, 4)
    p.circ(cx, cy, 120, "#c0843f", OL, 5)
    rnd = random.Random(4)
    for k in range(40):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(96, 112)
        p.circ(cx + r * math.cos(a), cy + r * math.sin(a), 5, "#8d5524")
    eye(p, cx - 40, cy - 10, 23, closed=blink)
    eye(p, cx + 40, cy - 10, 23, closed=blink)
    cheek(p, cx - 72, cy + 30, 17)
    cheek(p, cx + 72, cy + 30, 17)
    art.mouth(p, cx, cy + 38, 22, mouth_state, "#5c2d0a")
    return p.done()


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


POUSSE, GIGI, ZEZETTE, TOURNI = map(F_, (pousse, ver, abeille, tournesol))

CAST = {
    "pousse": dict(fn=POUSSE, voice="aigu", name="Pousse la plante", tag="#2b8a3e"),
    "gigi": dict(fn=GIGI, voice=(1.12, 1.02), name="Gigi le ver de terre", tag="#d6336c"),
    "zezette": dict(fn=ZEZETTE, voice="tres_aigu", name="Zézette l'abeille", tag="#f08c00"),
    "tourni": dict(fn=TOURNI, voice="moyen", name="Tourni le tournesol", tag="#e67700"),
}


def who(key, **k):
    d = dict(CAST[key])
    d.update(k)
    return d


# ================================================================ objets
@lru_cache(None)
def jar_stage(stage=0, size=420):
    """Bocal + coton + haricot. stage 0 : graine ; 1 : gonflée ; 2 : racine ; 3 : tige ; 4 : feuilles."""
    p = Pen(320, 440)
    p.rect(40, 70, 280, 430, 44, (225, 242, 255, 120), "#8fb8d8", 6)
    for i in range(24):   # coton
        x = 70 + (i % 6) * 36
        y = 190 + (i // 6) * 58
        p.circ(x, y, 36, "#ffffff")
    for i in range(10):
        p.circ(70 + i * 20, 160, 14, "#f8f9fa")
    bx, by = 100, 210
    sw = 1.0 if stage == 0 else 1.25
    if stage >= 3:   # tige qui monte (crochet puis feuilles)
        top = 40 if stage == 4 else 95
        p.stroke(bezier((bx, by - 10), (bx + 10, 150), (bx - 10, 100), (bx, top), 30), "#69db7c", 14, 11, "#2f9e44", 3)
        if stage == 4:
            for s in (-1, 1):
                p.poly(rot_ell(bx + s * 30, top - 6, 30, 13, -s * 25, 24), LEAF, "#2f9e44", 3)
    if stage >= 2:   # racine qui descend
        L = 120 if stage == 2 else 190
        pts = [(bx + 8 * math.sin(i / 5), by + 20 + i * L / 30) for i in range(31)]
        p.stroke(pts, "#f3e1b9", 10, 4, "#b9925a", 2)
        for k in range(2 if stage == 2 else 5):
            x, y = pts[8 + k * 4]
            s = 1 if k % 2 else -1
            p.stroke([(x, y), (x + s * 18, y + 14), (x + s * 26, y + 32)], "#f3e1b9", 5, 3)
    p.ell(bx, by, 36 * sw, 24 * sw, "#f8f0e3" if stage == 0 else "#f3e7d3", "#b9925a", 3)   # haricot blanc
    p.arc(bx, by + 4, 10, 6, 180, 360, "#b9925a", 3)
    if stage >= 2:
        p.line([(bx - 20, by - 12), (bx + 6, by + 14)], "#8a6a3a", 3)    # le manteau s'est ouvert
    # couvercle et reflet
    p.rect(30, 40, 290, 82, 14, "#b0bec5", "#78909c", 4)
    p.ell(250, 220, 9, 80, (255, 255, 255, 130))
    return p.done().resize((int(size * 320 / 440), size), Image.LANCZOS)


@lru_cache(None)
def window_pot(lean=0, size=380):
    """Une jeune pousse dans un pot ; lean (-10..10) = la tige se penche vers la droite (la fenêtre)."""
    p = Pen(380, 560)
    cx = 190
    tipx, tipy = cx + lean * 15, 120 + abs(lean) * 5
    p.stroke(bezier((cx, 380), (cx, 260), (cx + lean * 4, 190), (tipx, tipy), 40), "#4caf50", 18, 13, OL, 3)
    for s in (-1, 1):
        a = math.radians(-s * 30 + lean * 4)
        p.poly(rot_ell(tipx + s * 50 * math.cos(math.radians(lean * 4)), tipy + s * 50 * math.sin(math.radians(lean * 4)),
                       54, 22, -s * 18 + lean * 4, 30), LEAF, OL, 3)
    p.rect(70, 375, 310, 420, 14, TERRA, OL, 4)
    p.poly([(90, 418), (290, 418), (265, 550), (115, 550)], TERRA, OL, 4)
    p.ell(cx, 382, 106, 13, "#6b4426")
    return p.done().resize((int(size * 380 / 560), size), Image.LANCZOS)


@lru_cache(None)
def flower_glass(k=0, size=640):
    """Une fleur blanche dans un verre d'eau bleue ; k (0..10) = quantité de bleu montée dans les pétales."""
    p = Pen(340, 760)
    cx = 170
    # tige et feuilles
    p.stroke([(cx, 720), (cx + 6, 450), (cx, 210)], "#4caf50", 16, 14, OL, 3)
    for s, y in ((-1, 420), (1, 330)):
        p.poly(rot_ell(cx + s * 50, y, 52, 18, -s * 25, 30), LEAF, OL, 3)
    # un trait bleu dans la tige (l'eau qui monte)
    if k > 0:
        top = 720 - (510 * min(1, k / 4))
        p.line([(cx + 2, 715), (cx + 2, top)], (28, 126, 214, 160), 5)
    # fleur : pétales blancs, bords qui bleuissent
    a_blue = k / 10
    for i in range(12):
        a = 2 * math.pi * i / 12
        x, y = cx + 72 * math.cos(a), 160 + 60 * math.sin(a)
        p.poly(rot_ell(x, y, 58, 30, math.degrees(a), 30), "#ffffff", OL, 3)
        if k > 0:
            ex, ey = cx + 100 * math.cos(a), 160 + 82 * math.sin(a)
            p.poly(rot_ell(ex, ey, 24 + 14 * a_blue, 16 + 6 * a_blue, math.degrees(a), 24),
                   (77, 171, 247, int(70 + 150 * a_blue)))
    p.circ(cx, 160, 36, "#ffd43b", "#e0a800", 3)
    # verre et eau bleue
    p.poly([(60, 470), (280, 470), (262, 740), (78, 740)], (220, 240, 255, 110), "#74c0fc", 6)
    p.poly([(66, 540), (274, 540), (260, 734), (80, 734)], (28, 126, 214, 190))
    p.line([(88, 500), (100, 720)], (255, 255, 255, 170), 8)
    return p.done().resize((int(size * 340 / 760), size), Image.LANCZOS)


@lru_cache(None)
def dye_bottle(size=200):
    p = Pen(160, 260)
    p.rect(40, 90, 120, 250, 20, BLUE_DYE, OL, 4)
    p.rect(55, 40, 105, 95, 10, "#ffffff", OL, 4)
    p.poly([(68, 40), (92, 40), (84, 8), (76, 8)], "#ffffff", OL, 3)
    p.rect(48, 140, 112, 200, 8, "#ffffff", OL, 2)
    p.circ(80, 170, 16, BLUE_DYE)
    return p.done().resize((int(size * 160 / 260), size), Image.LANCZOS)


@lru_cache(None)
def drop_blue(size=40):
    p = Pen(40, 50)
    p.circ(20, 32, 14, BLUE_DYE)
    p.poly([(7, 28), (20, 4), (33, 28)], BLUE_DYE)
    return p.done().resize((int(size * 0.8), size), Image.LANCZOS)


@lru_cache(None)
def cotton(size=170):
    p = Pen(200, 160)
    for x, y, r in ((60, 90, 45), (100, 70, 52), (145, 92, 44), (100, 110, 46)):
        p.circ(x, y, r, "#ffffff", "#dee2e6", 3)
    for x, y, r in ((60, 90, 41), (100, 70, 48), (145, 92, 40), (100, 110, 42)):
        p.circ(x, y, r, "#ffffff")
    return p.done().resize((size, int(size * 0.8)), Image.LANCZOS)


@lru_cache(None)
def beans(size=170):
    p = Pen(200, 120)
    for x, y, a in ((60, 60, -20), (110, 70, 15), (150, 50, -35)):
        p.poly(rot_ell(x, y, 34, 22, a, 30), "#f8f0e3", "#b9925a", 3)
        p.arc(x, y + 4, 9, 5, 180, 360, "#b9925a", 3)
    return p.done().resize((size, int(size * 0.6)), Image.LANCZOS)


@lru_cache(None)
def ring(col, r=60):
    p = Pen(2 * r + 20, 2 * r + 20, 3)
    p.circ(r + 10, r + 10, r, None, col, 9)
    return p.done()


@lru_cache(None)
def pollen(size=22):
    p = Pen(24, 24, 3)
    p.circ(12, 12, 8, "#ffd23f", "#e0a800", 2)
    return p.done()


@lru_cache(None)
def sugar_icon(size=150):
    p = Pen(200, 200)
    p.circ(100, 100, 96, "#ffffff", "#e0e6ef", 4)
    for x, y in ((75, 115), (125, 115), (100, 72)):
        p.rect(x - 30, y - 30, x + 30, y + 30, 8, "#fff4e6", "#e8590c", 4)
    return p.done().resize((size, size), Image.LANCZOS)


@lru_cache(None)
def bubble(r):
    p = Pen(2 * r + 6, 2 * r + 6, 2)
    p.circ(r + 3, r + 3, r, (255, 255, 255, 60), (255, 255, 255, 200), 2)
    return p.done()


def pop(F, sp, x, y, t, t0, sc=1.0, rot=0.0, anchor="c"):
    if t < t0:
        return False
    k = back_out(prog(t, t0, 0.5), 2.2)
    F.put(sp, x, y, sc=max(0.05, k * sc), rot=rot, anchor=anchor)
    return True


# ================================================================ effets
def intro_fx(F, S, t):
    for i, (fn, x, sc, fl) in enumerate(((POUSSE, 1010, 0.42, False), (GIGI, 1340, 0.42, True),
                                         (ZEZETTE, 1690, 0.4, True))):
        t0 = 1.4 + i * 0.4
        if t < t0:
            continue
        k = back_out(prog(t, t0, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, H - 30 - hop + (1 - k) * 300, sc, rot=rot, flip=fl, anchor="b", sx=sx, sy=sy)


def meadow_fx(F, S, t):
    drift_clouds(F, t, 2, 120, seed=6, scale=0.6)
    butterflies(F, t, [(1500, 560)], seed=5)


def under_fx(F, S, t):
    # gouttes d'eau qui montent dans les racines de la plante
    cx, gy = 1260, 250
    for i in range(6):
        ph = (t * 0.35 + i / 6) % 1
        side = (-1, 1, 0)[i % 3]
        x = cx + side * 250 * (1 - ph) + 10 * math.sin(t + i)
        y = gy + 40 + (520 - 40) * (1 - ph)
        F.put(art.raindrop(26), x, y, alpha=math.sin(ph * math.pi))


# ================================================================ scènes
s_intro = intro2("Comment pousse une plante ?", [
    "Comment une graine, pas plus grosse qu'un bouton, peut-elle devenir une grande plante avec des feuilles et des fleurs ?",
    "Coucou, c'est Mini ! Aujourd'hui, on sort les bocaux et les pots : trois expériences pour voir les plantes pousser !",
    "Et à la fin, tu sauras même faire changer une fleur de couleur ! Mes amis du jardin t'attendent.",
], lambda: bg_window(0), title_cue=1, extras=intro_fx, title_ol="#2b8a3e")


# ---- 1. Pousse et la graine
def seed_fx(F, S, t):
    sx, sy = 1290, 430
    k = back_out(prog(t, S.cue(2) - 0.3, 0.7), 2.0)
    if t < S.cue(2) - 0.3:
        return
    F.put(art.seed_cut(560), sx, sy + 6 * math.sin(t * 1.5), sc=max(0.05, k))
    marks = [(3, (sx + 172, sy - 43), "#2b8a3e", "Bébé plante = embryon", 690),
             (4, (sx - 65, sy), "#f08c00", "Réserves de nourriture", 800),
             (5, (sx - 237, sy), "#8d5524", "Le manteau : le tégument", 910)]
    for ci, (x, y), col, txt, ly in marks:
        if t > S.cue(ci) - 0.1:
            kk = back_out(prog(t, S.cue(ci) - 0.1, 0.4))
            F.put(ring(col), x, y, sc=max(0.05, kk) * (1 + 0.06 * math.sin(t * 6)))
            pop_label(F, S, t, txt, 1250, ly, S.cue(ci) - 0.1, 50, col)


d1 = talk2("BONJOUR POUSSE !", [
    ("mini", "Je te présente une amie très spéciale. Pousse, tu te présentes ?"),
    ("pousse", "Bonjour les enfants ! Je suis Pousse, une jeune plante de haricot. Et figure-toi qu'avant… j'étais une graine !"),
    ("mini", "Une graine ? Mais qu'est-ce qu'il y a, dans une graine ?"),
    ("pousse", "Regarde à l'intérieur ! Ici, il y a un bébé plante, tout petit, tout replié. On l'appelle l'embryon."),
    ("pousse", "Autour de lui, il y a des réserves de nourriture. C'est son panier de pique-nique pour les premiers jours !"),
    ("pousse", "Et tout autour, un manteau bien solide protège la graine. On l'appelle le tégument."),
    ("mini", "Un bébé, un pique-nique et un manteau ! Allez, on réveille une graine ?"),
], lambda: bg_window(0), {"pousse": who("pousse", x=420, y=1010, sc=0.92)},
    extras=seed_fx, lab_bg="#2b8a3e")


# ---- 2. Expérience 1 : le haricot dans le bocal
def exp1_actor(world, S, t, shift):
    pop(world, jar_stage(0, 430), 620, 790, t, S.cue(1) - 0.2, anchor="b",
        rot=math.sin(t * 2) * 2)
    if t > S.cue(2) - 0.2:
        pop(world, cotton(170), 960, 780, t, S.cue(2) - 0.2, anchor="b")
    if t > S.cue(3) - 0.2:
        pop(world, beans(160), 1180, 775, t, S.cue(3) - 0.2, anchor="b")
    if S.cue(4) < t < S.cue(5):
        for i in range(4):   # quelques gouttes pour mouiller le coton
            ph = (t * 0.8 + i / 4) % 1
            world.put(art.raindrop(26), 940 + i * 14, 560 + ph * 180, alpha=math.sin(ph * math.pi))


e1 = topic2("EXPÉRIENCE 1 : LE HARICOT MAGIQUE", [
    "Première expérience : le haricot magique ! Tu vas voir une graine se réveiller, comme derrière une fenêtre.",
    "Il te faut un bocal en verre bien propre,",
    "du coton, ou du papier absorbant,",
    "et quelques haricots secs, ceux de la cuisine.",
    "Avec un adulte, mouille le coton et mets-le dans le bocal. Puis glisse les haricots entre le coton et le verre, pour bien les voir.",
    "Pose le bocal près d'une fenêtre, dans une pièce pas trop froide. Garde le coton humide… mais pas trop d'eau : la graine a aussi besoin d'air !",
], lambda: bg_window(0), exp1_actor, lab_bg="#f08c00", chips_x=1520, chips_y0=300,
    chip_items=[(1, "1 bocal en verre", "#1c7ed6"), (2, "Du coton mouillé", "#7048e8"),
                (3, "Des haricots secs", "#e8590c"), (5, "Eau + air + chaleur", "#2b8a3e")])


# ---- 3. Jour après jour
STAGES = ["1. La graine gonfle", "2. La racine sort", "3. La tige monte", "4. Les feuilles !"]


def days_fx(F, S, t):
    hide = ease_in_out(prog(t, S.cue(7) - 0.4, 0.5))
    if hide >= 1:
        return
    cues = [0, 1, 4, 5]
    stage = 0
    for i, c in enumerate(cues):
        if t >= S.cue(c) + (1.5 if i == 0 else -0.2):
            stage = i + 1
    x, y = 1080, 790 + hide * 700
    F.put(jar_stage(stage, 560), x, y, anchor="b")
    for i, c in enumerate(cues):
        if t > S.cue(c) - 0.2:
            pop_label(F, S, t, STAGES[i], 1580, 300 + i * 140 + hide * 900, S.cue(c) - 0.2, 46,
                      ["#f08c00", "#8d5524", "#2b8a3e", "#1c7ed6"][i])
    if S.cue(2) - 0.2 < t < S.cue(4):
        pop(F, _arrow_down(), x - 170, 620 + 12 * math.sin(t * 5), t, S.cue(2) - 0.2)


@lru_cache(None)
def _arrow_down():
    p = Pen(80, 120)
    p.poly([(25, 5), (55, 5), (55, 70), (75, 70), (40, 115), (5, 70), (25, 70)], "#ffd43b", OL, 4)
    return p.done()


d2 = talk2("JOUR APRÈS JOUR", [
    ("pousse", "Voici mon journal ! Au début, la graine boit l'eau du coton. Elle gonfle, elle gonfle…"),
    ("pousse", "Après quelques jours, craac ! Le manteau s'ouvre, et la première chose qui sort… c'est la racine !"),
    ("mini", "La racine sort en premier ? Et regarde : elle part vers le bas !"),
    ("pousse", "Toujours vers le bas ! Même si tu tournes le bocal, la racine se retourne et repart vers le bas."),
    ("pousse", "Ensuite, une petite tige se déplie, et elle monte vers le haut, vers la lumière."),
    ("pousse", "Et bientôt, mes premières feuilles s'ouvrent. Bonjour le monde !"),
    ("mini", "Tout ça en une semaine ou deux ! Mais il existe des plantes encore bien plus rapides…"),
    ("pousse", "Le bambou ! Certains bambous peuvent grandir de presque un mètre en une seule journée !"),
], lambda: bg_window(0), {"pousse": who("pousse", x=380, y=1010, sc=0.8)},
    extras=days_fx, lab_bg="#8d5524",
    fact=(7, "Certains bambous sont les champions : ils peuvent pousser de près de 1 mètre en une seule journée !"),
    fact_cx=1200)


# ---- 4. Sous la terre avec Gigi
d3 = talk2("SOUS LA TERRE AVEC GIGI", [
    ("gigi", "Coucou ! Je suis Gigi, le ver de terre. Bienvenue chez moi, sous la terre !"),
    ("mini", "Bonjour Gigi ! Mais… tu as toujours les yeux fermés ?"),
    ("gigi", "Hi hi ! Je n'ai pas d'yeux du tout ! Mais ma peau sent la lumière. Et je respire par la peau, aussi !"),
    ("mini", "Et qu'est-ce que tu fais, toute la journée, sous la terre ?"),
    ("gigi", "Je creuse des galeries ! Grâce à mes tunnels, l'air et l'eau de pluie descendent jusqu'aux racines des plantes."),
    ("gigi", "Et je mange des feuilles mortes. Mes petits cacas rendent la terre très bonne pour les plantes. Un vrai engrais !"),
    ("mini", "Et regarde les racines de la plante : elles sont couvertes de poils tout fins. C'est par là qu'elle boit l'eau du sol."),
], bg_under, {"gigi": who("gigi", x=330, y=1000, sc=0.85)}, extras=under_fx, lab_bg="#d6336c",
    chips_x=1420, chips_y0=330, mini_pos=(W - 150, H - 130),
    chip_items=[(2, "Pas d'yeux, il respire par la peau", "#d6336c"), (4, "Des tunnels pour l'air et l'eau", "#8d5524"),
                (6, "Les racines boivent l'eau", "#1c7ed6")])


# ---- 5. Expérience 2 : la plante qui cherche la lumière
def exp2_actor(world, S, t, shift):
    if t < S.cue(1) - 0.2:
        return
    t3, t4 = S.cue(3) - 0.3, S.cue(4) + 0.2
    if t < t4:
        lean = 10 * ease_in_out(prog(t, t3, 2.5)) if t > t3 else 0
        flip = False
    else:
        # on a tourné le pot : la tige penche d'abord de l'autre côté, puis se redresse vers la fenêtre
        k = ease_in_out(prog(t, t4 + 1.2, 3.0))
        lean = -10 + 20 * k
        flip = False
    x = 960
    pop(world, window_pot(int(round(lean)), 540), x, 790, t, S.cue(1) - 0.2, anchor="b")
    if S.cue(2) - 0.2 < t:
        for i in range(3):   # rayons de lumière qui viennent de la fenêtre
            ph = (t * 0.6 + i / 3) % 1
            world.put(_light_dot(), 1150 - ph * 160, 330 + i * 60 + ph * 40, alpha=math.sin(ph * math.pi))
    if t4 - 0.4 < t < t4 + 1.5:
        pop(world, _turn_arrow(), x, 300, t, t4 - 0.4, rot=-(t - t4) * 120)


@lru_cache(None)
def _light_dot():
    p = Pen(60, 60, 3)
    p.circ(30, 30, 22, (255, 220, 80, 230))
    p.circ(30, 30, 12, (255, 250, 200, 255))
    return p.done()


@lru_cache(None)
def _turn_arrow():
    p = Pen(200, 200)
    p.arc(100, 100, 70, 70, 20, 300, "#ffd43b", 22)
    p.poly([(150, 40), (190, 60), (150, 95)], "#ffd43b", OL, 3)
    return p.done()


e2 = topic2("EXPÉRIENCE 2 : LA PLANTE CHERCHE LA LUMIÈRE", [
    "Deuxième expérience : la plante qui cherche la lumière !",
    "Prends une jeune pousse de haricot, plantée dans un petit pot de terre.",
    "Pose-la près d'une fenêtre, et attends un ou deux jours. Pense juste à l'arroser un peu.",
    "Regarde ! La tige se penche… vers la fenêtre ! La plante se tourne vers la lumière.",
    "Et si on tourne le pot ? Quelques jours plus tard, la tige s'est de nouveau tournée vers la fenêtre ! Rusée, la plante !",
    "Et reste bien jusqu'au bout : tout à l'heure, une fleur blanche va changer de couleur… et il y aura un petit quiz !",
], lambda: bg_window(1), exp2_actor, lab_bg="#1098ad", chips_x=1440, chips_y0=820,
    chip_items=[(3, "Elle se penche vers la lumière !", "#e67700")], mini_pos=(160, H - 140))


# ---- 6. Tourni le tournesol
def sun_fx(F, S, t):
    # le Soleil traverse le ciel de gauche (est) à droite (ouest)
    k = ((t * 0.07) % 1.0)
    x = 860 + 900 * k
    y = 300 - 160 * math.sin(math.pi * k)
    F.put(art.sun(200), x, y, rot=(t * 20) % 360)
    drift_clouds(F, t, 2, 130, seed=9, scale=0.55)


d4 = talk2("TOURNI LE TOURNESOL", [
    ("tourni", "Bonjour bonjour ! Je suis Tourni, le tournesol. Moi aussi, j'adore la lumière !"),
    ("mini", "Tourni, pourquoi les plantes cherchent-elles autant la lumière ?"),
    ("tourni", "Parce que la lumière, c'est notre énergie ! Sans elle, une plante ne peut pas fabriquer sa nourriture."),
    ("tourni", "Quand j'étais jeune, je suivais le Soleil toute la journée : le matin vers l'est, le soir vers l'ouest. Et la nuit, je me retournais doucement vers l'est !"),
    ("mini", "Comme si tu attendais le lever du Soleil !"),
    ("tourni", "Exactement ! Et maintenant que je suis grand, je reste tourné vers l'est, pour dire bonjour au Soleil chaque matin."),
], lambda: bg_meadow(1), {"tourni": who("tourni", x=430, y=1050, sc=1.0)}, extras=sun_fx, lab_bg="#e67700",
    chips_x=1400, chips_y0=560,
    chip_items=[(2, "La lumière = l'énergie", "#e67700"), (3, "Jeune, il suit le Soleil", "#1c7ed6"),
                (5, "Adulte : tourné vers l'est", "#2b8a3e")])


# ---- 7. La photosynthèse
def photo_actor(world, S, t, shift):
    x = 620 - shift * 330
    sx, sy, rot, hop = dance_params(S, t, 0.3)
    world.put(POUSSE(blinking(t, 2), "smile"), x, 1010 - hop, 0.95, rot=rot * 0.5, anchor="b")
    leaf_y = 1010 - 640 * 0.95 + 165 * 0.95
    a_out = 1 - ease_in_out(prog(t, S.cue(6) - 0.6, 0.5))
    if t > S.cue(1) - 0.2:   # lumière
        world.put(art.sun(170), 230, 330, rot=(t * 15) % 360)
        for i in range(3):
            ph = (t * 0.8 + i / 3) % 1
            world.put(_light_dot(), 230 + (x - 120 - 230) * ph, 330 + (leaf_y - 330) * ph, alpha=a_out * math.sin(ph * math.pi))
    if t > S.cue(2) - 0.2:   # eau qui monte de la terre
        for i in range(3):
            ph = (t * 0.6 + i / 3) % 1
            world.put(art.raindrop(24), x + 6, 900 - ph * 330, alpha=a_out * math.sin(ph * math.pi))
    if t > S.cue(3) - 0.2:   # dioxyde de carbone qui entre (par la gauche, en bas)
        for i in range(2):
            ph = (t * 0.45 + i / 2) % 1
            world.put(art.icon("co2", 110), x - 490 + ph * 270, 700 + i * 140, alpha=a_out * math.sin(ph * math.pi))
    if t > S.cue(4) - 0.2:   # sucre et oxygène
        pop(world, sugar_icon(130), x + 250, 700, t, S.cue(4) - 0.2)
        for i in range(2):
            ph = (t * 0.5 + i / 2) % 1
            world.put(art.icon("o2", 100), x + 170 + ph * 200, 440 - ph * 200, alpha=a_out * math.sin(ph * math.pi))


e3 = topic2("LA PHOTOSYNTHÈSE", [
    "Mais comment une plante fabrique-t-elle sa nourriture ? Le secret se cache dans ses feuilles !",
    "Les feuilles sont comme de petites cuisines. Elles prennent la lumière du Soleil…",
    "l'eau qui monte depuis les racines…",
    "et un gaz invisible de l'air, le dioxyde de carbone.",
    "Avec tout ça, elles fabriquent du sucre : c'est la nourriture de la plante. Et en même temps, elles rejettent de l'oxygène, l'air que nous respirons !",
    "Ce grand travail s'appelle la photosynthèse.",
    "Et sais-tu pourquoi les feuilles sont vertes ? Grâce à un pigment vert, la chlorophylle, qui capte la lumière.",
], lambda: bg_meadow(0), photo_actor, lab_bg="#7048e8", chips_x=1460, chips_y0=300, extras=meadow_fx,
    chip_items=[(1, "La lumière", "#f08c00"), (2, "L'eau", "#1c7ed6"), (3, "Le dioxyde de carbone", "#868e96"),
                (5, "= la photosynthèse", "#7048e8")],
    fact=(6, "Les feuilles sont vertes grâce à la chlorophylle, qui capte la lumière du Soleil."))


# ---- 8. Expérience 3 : la fleur qui change de couleur
def exp3_actor(world, S, t, shift):
    gx = 820
    if t > S.cue(1) - 0.2:
        k1 = back_out(prog(t, S.cue(1) - 0.2, 0.5), 2.2)
        # le verre seul (bas du dessin flower_glass) : on dessine le verre avec une fleur cachée tant qu'elle n'est pas posée
        if t < S.cue(3) - 0.2:
            world.put(_glass_only(t > S.cue(4)), gx, 790, sc=max(0.05, k1), anchor="b")
    if t > S.cue(2) - 0.2:
        pop(world, dye_bottle(200), 1110, 790, t, S.cue(2) - 0.2, anchor="b")
        if S.cue(4) - 0.2 < t < S.cue(4) + 3.0:
            for i in range(3):
                ph = ((t - S.cue(4)) * 1.2 + i / 3) % 1
                world.put(drop_blue(36), gx + 40, 470 + ph * 200, alpha=math.sin(ph * math.pi))
    if t > S.cue(3) - 0.2:
        pop(world, flower_glass(0, 640), gx, 790, t, S.cue(3) - 0.2, anchor="b")
    if t > S.cue(5) - 0.2:
        pop(world, _clock(), 1090, 330, t, S.cue(5) - 0.2, rot=math.sin(t * 3) * 6)


@lru_cache(None)
def _glass_only(blue=True):
    """Même verre que flower_glass, sans la fleur (pour l'étape du matériel)."""
    p = Pen(340, 760)
    p.poly([(60, 470), (280, 470), (262, 740), (78, 740)], (220, 240, 255, 110), "#74c0fc", 6)
    p.poly([(66, 540), (274, 540), (260, 734), (80, 734)], (28, 126, 214, 190) if blue else (165, 216, 255, 150))
    p.line([(88, 500), (100, 720)], (255, 255, 255, 170), 8)
    return p.done().resize((int(640 * 340 / 760), 640), Image.LANCZOS)


@lru_cache(None)
def _clock():
    p = Pen(200, 200)
    p.circ(100, 100, 90, "#ffffff", OL, 6)
    for i in range(12):
        a = 2 * math.pi * i / 12
        p.circ(100 + 72 * math.cos(a), 100 + 72 * math.sin(a), 5, OL)
    p.line([(100, 100), (100, 45)], OL, 8)
    p.line([(100, 100), (140, 115)], "#e03131", 6)
    p.circ(100, 100, 9, OL)
    return p.done()


e4 = topic2("EXPÉRIENCE 3 : LA FLEUR CHANGE DE COULEUR", [
    "Troisième expérience : la fleur qui change de couleur !",
    "Il te faut un verre d'eau,",
    "du colorant alimentaire bleu, celui qu'on utilise pour décorer les gâteaux,",
    "et une fleur blanche. Une branche de céleri avec ses feuilles, ça marche aussi !",
    "Verse quelques gouttes de colorant dans l'eau. Puis l'adulte coupe le bout de la tige, et tu mets la fleur dans l'eau bleue.",
    "Maintenant, patience… Attends quelques heures, ou même toute une nuit.",
], lambda: bg_window(0), exp3_actor, lab_bg="#1c7ed6", chips_x=1570, chips_y0=300,
    chip_items=[(1, "1 verre d'eau", "#1098ad"), (2, "Du colorant alimentaire", "#1c7ed6"),
                (3, "1 fleur blanche", "#e64980"), (5, "Attendre une nuit", "#7048e8")])


# ---- 9. Résultat 3
def result3_fx(F, S, t):
    k = int(round(10 * ease_in_out(prog(t, S.cue(0) + 0.8, 4.0))))
    F.put(flower_glass(k, 600), 1050, 790, anchor="b", rot=math.sin(t * 1.3) * 1.5)
    if t > S.cue(2) - 0.2 and t < S.cue(5) - 0.3:
        for i in range(4):   # le bleu qui monte dans la tige
            ph = (t * 0.5 + i / 4) % 1
            F.put(drop_blue(30), 1050, 770 - ph * 390, alpha=math.sin(ph * math.pi))
    if t > S.cue(5) - 0.2:
        for i in range(5):   # l'eau qui s'envole des feuilles
            ph = (t * 0.45 + i / 5) % 1
            F.put(bubble(10 + i % 3 * 3), 1050 + (i - 2) * 50 + 20 * math.sin(t * 2 + i), 380 - ph * 260,
                  alpha=math.sin(ph * math.pi))


d5 = talk2("ELLE EST DEVENUE BLEUE !", [
    ("mini", "Le lendemain matin… Oh ! Regarde les pétales !"),
    ("pousse", "Ils sont devenus bleus, surtout sur les bords ! Mais comment le bleu est-il monté jusque-là ?"),
    ("gigi", "Par la tige, pardi ! Elle est pleine de petits tuyaux tout fins, comme des pailles."),
    ("pousse", "Exactement ! Dans une plante, l'eau monte des racines jusqu'aux feuilles et aux fleurs, par ces petits tuyaux."),
    ("mini", "Et le colorant bleu a fait le voyage avec l'eau. Grâce à lui, on voit le chemin de l'eau !"),
    ("gigi", "Et une partie de l'eau ressort par de minuscules trous sous les feuilles. Elle s'envole dans l'air, sans qu'on la voie !"),
], lambda: bg_window(1), {
    "pousse": who("pousse", x=290, y=1010, sc=0.62),
    "gigi": who("gigi", x=640, y=1010, sc=0.52, flip=True, enter=("c2", -300, 1.4)),
}, extras=result3_fx, lab_bg="#1c7ed6", chips_x=1490, chips_y0=330,
    chip_items=[(1, "Des pétales bleus !", "#1c7ed6"), (2, "Des tuyaux comme des pailles", "#2b8a3e"),
                (5, "L'eau s'envole des feuilles", "#1098ad")])


# ---- 10. Zézette l'abeille
def bee_fx(F, S, t):
    meadow_fx(F, S, t)
    if t > S.cue(3) - 0.2:
        for i in range(8):   # le pollen qui voltige
            ph = (t * 0.4 + i / 8) % 1
            F.put(pollen(), 560 + 700 * ph, 620 - 120 * math.sin(ph * math.pi) + 20 * math.sin(t * 3 + i),
                  alpha=math.sin(ph * math.pi))
    if t > S.cue(5) - 0.2:   # fleur → fruit → graines
        pop(F, art.flower(120, "#ff6fa5"), 1060, 980, t, S.cue(5) - 0.2, anchor="b")
        pop(F, _fruit(), 1250, 960, t, S.cue(5) + 0.6, anchor="b")
        pop(F, _seeds(), 1440, 950, t, S.cue(6) - 0.2, anchor="b")


@lru_cache(None)
def _fruit():
    p = Pen(160, 170)
    p.circ(80, 100, 62, "#ff5252", "#b71c1c", 4)
    p.ell(58, 78, 13, 20, (255, 255, 255, 120))
    p.poly(rot_ell(92, 30, 26, 10, -20, 20), "#4caf50", OL, 2)
    p.line([(80, 40), (82, 18)], "#8a5a33", 5)
    return p.done()


@lru_cache(None)
def _seeds():
    p = Pen(160, 110)
    for x, y in ((40, 70), (80, 55), (120, 72)):
        p.ell(x, y, 22, 15, "#a0682e", "#5b3a1a", 3)
        p.ell(x - 6, y - 4, 8, 4, (255, 255, 255, 80))
    return p.done()


d6 = talk2("ZÉZETTE L'ABEILLE", [
    ("zezette", "Bzzz ! Bonjour ! Je suis Zézette, l'abeille. Je vole de fleur en fleur toute la journée !"),
    ("mini", "Bonjour Zézette ! Tu as de très grands yeux !"),
    ("zezette", "J'en ai même cinq ! Deux grands yeux sur les côtés, et trois tout petits sur le dessus de la tête."),
    ("zezette", "Dans les fleurs, je bois un jus sucré : le nectar. Et en même temps, une poudre jaune se colle à mes poils : le pollen."),
    ("zezette", "Quand je me pose sur une autre fleur, j'y laisse un peu de ce pollen. C'est la pollinisation !"),
    ("mini", "Et grâce au pollen, la fleur peut devenir un fruit… avec de nouvelles graines dedans !"),
    ("zezette", "Et ces graines feront de nouvelles plantes. Le cycle recommence ! Bzzz !"),
], lambda: bg_meadow(0), {"zezette": who("zezette", x=470, y=760, sc=0.95)}, extras=bee_fx, lab_bg="#f08c00",
    chips_x=1420, chips_y0=300,
    chip_items=[(2, "5 yeux !", "#f08c00"), (3, "Le nectar et le pollen", "#e64980"), (4, "La pollinisation", "#7048e8")])


# ---- 11. Récap
d7 = talk2("RÉCAPITULONS !", [
    ("mini", "Récapitulons avec toute la bande du jardin !"),
    ("pousse", "Une graine a besoin d'eau, d'air et de chaleur pour se réveiller. Et la racine sort en premier !"),
    ("gigi", "Sous la terre, les racines boivent l'eau. Et mes tunnels les aident !"),
    ("tourni", "Les plantes poussent vers la lumière. Avec elle, les feuilles fabriquent leur nourriture."),
    ("pousse", "L'eau monte dans la tige par de petits tuyaux, comme dans des pailles."),
    ("zezette", "Et les abeilles transportent le pollen : la fleur devient un fruit, plein de graines !"),
    ("mini", "Bravo ! Et maintenant… place au quiz !"),
], lambda: bg_meadow(1), {
    "pousse": who("pousse", x=280, y=1020, sc=0.55),
    "gigi": who("gigi", x=660, y=1020, sc=0.55),
    "zezette": who("zezette", x=1050, y=840, sc=0.52),
    "tourni": who("tourni", x=1430, y=1040, sc=0.6),
}, extras=meadow_fx, lab_bg="#2b8a3e", mini_pos=(W - 150, 330))

# ---- quiz
q1 = quiz2(1, "Qu'est-ce qui sort en premier de la graine ?", ["La racine", "La fleur", "Le fruit"], 0, [
    "Question numéro un ! Qu'est-ce qui sort en premier de la graine ? La racine, la fleur, ou le fruit ?",
    "La racine ! Elle part toujours vers le bas, pour boire l'eau.",
])
q2 = quiz2(2, "Pourquoi la fleur blanche est devenue bleue ?", ["Elle a bu l'eau bleue", "Elle a eu froid", "Elle a dormi"], 0, [
    "Question numéro deux ! Pourquoi la fleur blanche est-elle devenue bleue ? Elle a bu l'eau bleue, elle a eu froid, ou elle a trop dormi ?",
    "Elle a bu l'eau bleue ! L'eau monte dans la tige jusqu'aux pétales.",
])
q3 = quiz2(3, "Qui transporte le pollen de fleur en fleur ?", ["Le ver de terre", "L'abeille", "Le tournesol"], 1, [
    "Dernière question ! Qui transporte le pollen de fleur en fleur ? Le ver de terre, l'abeille, ou le tournesol ?",
    "L'abeille ! Comme Zézette, qui vole de fleur en fleur.",
])

s_out = outro2([
    "Bravo, petit jardinier ! Tu sais maintenant comment une graine devient une plante.",
    "Avec un adulte, fais pousser un haricot, regarde-le grandir chaque jour… et donne-lui un prénom, comme Pousse !",
    "Pousse, Gigi, Tourni et Zézette te disent : à très vite sur MiniWonder !",
], lambda: bg_meadow(0), parade=[(lambda b: pousse(b), 0.5), (lambda b: ver(b), 0.5), (lambda b: abeille(b), 0.48),
                                 (lambda b: tournesol(b), 0.4)], extras=meadow_fx)

SCENES = [s_intro, d1, e1, d2, d3, e2, d4, e3, e4, d5, d6, d7, q1, q2, q3, s_out]

STYLE = 0  # len(published.videos) % 4
NAME = "MiniWonder_09_Comment_pousse_une_plante"
OUT = "/home/claude/mw/out/plante"


def render_part(part, nparts):
    """Rendu parallèle : chaque processus rend une partie des scènes (mêmes temps de départ)."""
    import subprocess
    acc = 0.0
    for i, s in enumerate(SCENES):
        s.idx, s.t0 = i, acc
        s.build()
        acc += s.dur
    os.makedirs(OUT, exist_ok=True)
    for i, s in enumerate(SCENES):
        if i % nparts != part:
            continue
        fn = os.path.join(OUT, f"scene{i:02d}.mp4")
        if os.path.exists(fn):
            continue
        tmp = fn[:-4] + ".tmp.mp4"
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                 "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "19",
                                 "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp],
                                stdin=subprocess.PIPE)
        for fi in range(s.nframes):
            proc.stdin.write(s.draw(s, fi / FPS).img.convert("RGB").tobytes())
        proc.stdin.close()
        if proc.wait() == 0:
            os.replace(tmp, fn)
        print(" part", part, "scene", i, "done", flush=True)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "part":
        render_part(int(sys.argv[2]), int(sys.argv[3]))
    else:
        only = set(map(int, sys.argv[1:])) if len(sys.argv) > 1 else None
        render_video(NAME, SCENES, OUT, music_fn=music_for(SCENES, STYLE), sfx_fn=music2.sfx,
                     music_gain=0.5, duck_depth=0.6, only=only)
