"""Épisode 11 (aventure) : Les animaux de la banquise et des pôles.
Mini et Flocon le flocon de neige voyagent du pôle Nord au pôle Sud. Polo l'ours polaire,
Frimousse le renard polaire, Bigoudi le morse, Pingo le manchot empereur, Duvet son poussin
et Bleuette la baleine bleue parlent avec Mini."""
import math, random, os, sys
from functools import lru_cache
from PIL import Image
from kit2 import *
import art
from art import Pen, eye, cheek, bezier, rot_ell
from ep07_ocean import baleine as _baleine, krill, _bubble

OL = "#3a2e2a"
ICE, ICE_D, ICE_B = "#f8fbff", "#d0e6f7", "#a5cdea"


# ================================================================ décors
def _iceberg(p, x, y, w, h, seed):
    rnd = random.Random(seed)
    n = 6
    pts = [(x - w / 2, y)]
    for i in range(1, n):
        pts.append((x - w / 2 + w * i / n, y - h * rnd.uniform(0.55, 1.0)))
    pts.append((x + w / 2, y))
    p.poly(pts, ICE, ICE_B, 3)
    p.poly([(x, y), pts[3], pts[4], (x + w / 2, y)], ICE_D)


@lru_cache(None)
def bg_arctic(v=0):
    """La banquise de l'Arctique : v=0 jour, v=1 nuit polaire avec aurores."""
    if v == 0:
        img = to_img(vgrad("#9fd3ff", "#eef8ff"))
    else:
        img = to_img(vgrad("#0a1633", "#2a4a85"))
    p = Pen(W, H, 2)
    rnd = random.Random(7)
    if v == 1:
        for _ in range(120):
            p.circ(rnd.uniform(0, W), rnd.uniform(0, 600), rnd.uniform(1.5, 3.5), (255, 255, 255, int(rnd.uniform(90, 230))))
        for k, (col, y0) in enumerate((((120, 255, 170, 70), 170), ((120, 255, 200, 90), 230), ((255, 140, 220, 55), 300))):
            pts = [(x, y0 + 70 * math.sin(x / 260 + k) + 30 * math.sin(x / 120 + 2 * k)) for x in range(-40, W + 60, 20)]
            p.stroke(pts, col, 90 - k * 20, 60)
            p.stroke(pts, (200, 255, 220, 60), 26, 18)
    # icebergs au loin
    for x, w, h, s in ((240, 420, 190, 1), (760, 300, 120, 2), (1350, 520, 230, 3), (1800, 300, 140, 4)):
        _iceberg(p, x, 640, w, h, s)
    sea = "#4a8fd4" if v == 0 else "#1d3c72"
    p.rect(0, 636, W, 800, 0, sea)
    for y in (665, 700, 740):
        for x in range(0, W, 170):
            p.arc(x + (y % 7) * 20, y, 44, 10, 200, 340, (255, 255, 255, 120 if v == 0 else 60), 4)
    # plaques de glace qui flottent
    for x, y, rx in ((420, 700, 90), (1180, 690, 70), (1620, 720, 110)):
        p.ell(x, y + 8, rx, 18, ICE_B)
        p.ell(x, y, rx, 16, ICE if v == 0 else "#dbe7f7")
    # la banquise au premier plan
    ice = ICE if v == 0 else "#dce8f8"
    pts = [(x, 790 + 18 * math.sin(x / 140) + 8 * math.sin(x / 47)) for x in range(0, W + 21, 20)]
    p.poly(pts + [(W, H), (0, H)], ICE_B)
    p.poly([(x, y + 14) for x, y in pts] + [(W, H), (0, H)], ice)
    for x0, y0 in ((300, 900), (980, 960), (1500, 880), (700, 1030)):
        p.line([(x0, y0), (x0 + 60, y0 + 18), (x0 + 130, y0 + 6)], ICE_D, 4)
    for _ in range(30):
        p.ell(rnd.uniform(0, W), rnd.uniform(850, H), rnd.uniform(30, 80), 6, ICE_D if v == 0 else "#c6d6ec")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_antarctic(v=0):
    """L'Antarctique : montagnes de glace, neige. v=1 : colonie de manchots au loin."""
    img = to_img(vgrad("#b5dcff", "#f3faff"))
    p = Pen(W, H, 2)
    for pts, shade in (([(-50, 760), (300, 330), (520, 520), (720, 380), (1000, 760)], [(300, 330), (520, 520), (420, 760), (300, 760)]),
                       ([(800, 760), (1150, 420), (1350, 560), (1600, 300), (2000, 760)], [(1600, 300), (2000, 760), (1700, 760)])):
        p.poly(pts, "#ffffff", ICE_B, 4)
        p.poly(shade, ICE_D)
    # falaise de glace
    p.rect(0, 700, W, 780, 0, "#e7f3ff")
    for x in range(0, W, 90):
        p.line([(x, 705), (x + 20, 775)], ICE_D, 4)
    pts = [(x, 770 + 22 * math.sin(x / 210) + 10 * math.sin(x / 70)) for x in range(0, W + 21, 20)]
    p.poly(pts + [(W, H), (0, H)], "#ffffff")
    rnd = random.Random(9)
    for _ in range(26):
        p.ell(rnd.uniform(0, W), rnd.uniform(830, H), rnd.uniform(40, 110), 8, "#e3f0fb")
    if v == 1:   # colonie au loin
        for i in range(34):
            x = 980 + i * 26 + rnd.uniform(-8, 8)
            y = 790 + (i % 3) * 10
            p.ell(x, y, 8, 15, "#2b2f3a")
            p.ell(x, y + 3, 5, 10, "#ffffff")
            p.circ(x, y - 15, 6, "#2b2f3a")
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_polar_sea():
    """Sous la mer de l'Antarctique : plaques de glace à la surface."""
    img = to_img(vgrad("#3aa6dc", "#0a3672"))
    p = Pen(W, H, 2)
    p.rect(0, 0, W, 140, 0, "#d6efff")
    for i, x in enumerate((300, 800, 1300, 1750)):
        p.poly([(x - 50, 150), (x + 50, 150), (x + 220, H), (x + 20, H)], (255, 255, 255, 24))
    for x, w in ((0, 420), (620, 300), (1120, 260), (1560, 380)):
        p.poly([(x, 120), (x + w, 120), (x + w - 30, 190), (x + 40, 200)], ICE, ICE_B, 4)
        p.rect(x + 10, 110, x + w - 10, 134, 10, ICE)
    rnd = random.Random(8)
    for _ in range(40):
        p.circ(rnd.uniform(0, W), rnd.uniform(250, H), rnd.uniform(2, 5), (255, 255, 255, 60))
    img.alpha_composite(p.done())
    return img.convert("RGB")


@lru_cache(None)
def bg_travel():
    img = to_img(vgrad("#5fb4f5", "#e3f4ff"))
    p = Pen(W, H, 2)
    rnd = random.Random(4)
    for _ in range(60):
        p.circ(rnd.uniform(0, W), rnd.uniform(0, 500), rnd.uniform(1.5, 3), (255, 255, 255, 120))
    img.alpha_composite(p.done())
    for x, y, s in ((1250, 820, 420), (1700, 640, 300), (180, 940, 360), (1500, 1000, 380)):
        cl = art.cloud(s)
        img.alpha_composite(cl, (int(x - cl.width / 2), int(y - cl.height / 2)))
    return img.convert("RGB")


@lru_cache(None)
def bg_split():
    """Récap : à gauche le Nord (banquise), à droite le Sud (Antarctique + mer)."""
    a, b = bg_arctic(0), bg_antarctic(0)
    img = a.copy()
    img.paste(b.crop((W // 2, 0, W, H)), (W // 2, 0))
    p = Pen(W, H, 2)
    p.poly([(1440, 1080), (1460, 900), (1600, 860), (1920, 850), (1920, 1080)], "#3d86cf", ICE_B, 4)
    for x in range(1520, W, 120):
        p.arc(x, 940, 40, 10, 200, 340, (255, 255, 255, 140), 4)
    for y in range(0, H, 60):
        p.line([(W / 2, y), (W / 2, y + 34)], "#ffffff", 10)
    im = img.convert("RGBA")
    im.alpha_composite(p.done())
    return im.convert("RGB")


# ================================================================ personnages
@lru_cache(None)
def flocon(blink=False, mouth_state="smile"):
    """Flocon : un flocon de neige à six branches, avec un visage."""
    p = Pen(440, 460)
    cx, cy = 220, 222
    strokes = []
    for i in range(6):
        a = math.radians(90 + i * 60)
        ex, ey = cx + 185 * math.cos(a), cy + 185 * math.sin(a)
        strokes.append(([(cx, cy), (ex, ey)], 34, 26))
        for f in (0.62,):
            bx, by = cx + 185 * f * math.cos(a), cy + 185 * f * math.sin(a)
            for s in (-1, 1):
                b2 = a + s * math.radians(45)
                strokes.append(([(bx, by), (bx + 60 * math.cos(b2), by + 60 * math.sin(b2))], 22, 16))
    for pts, w0, w1 in strokes:
        p.stroke(pts, OL, w0 + 10, w1 + 10)
    for pts, w0, w1 in strokes:
        p.stroke(pts, "#e3f2ff", w0, w1)
    for i in range(6):
        a = math.radians(90 + i * 60)
        p.circ(cx + 185 * math.cos(a), cy + 185 * math.sin(a), 10, "#ffffff")
    p.circ(cx, cy, 96, "#ffffff", OL, 5)
    p.ell(cx - 40, cy - 52, 26, 12, (205, 232, 255, 255))
    eye(p, cx - 32, cy - 10, 19, closed=blink)
    eye(p, cx + 32, cy - 10, 19, closed=blink)
    cheek(p, cx - 56, cy + 28, 14)
    cheek(p, cx + 56, cy + 28, 14)
    art.mouth(p, cx, cy + 34, 18, mouth_state)
    return p.done()


@lru_cache(None)
def ours(blink=False, mouth_state="smile"):
    """Polo l'ours polaire, de profil, tourné vers la droite."""
    p = Pen(740, 500)
    fur, sh, pad = "#fbf8ef", "#e6dcc6", "#cfc3a8"
    for x in (140, 245):       # pattes arrière
        p.rect(x, 300, x + 86, 482, 34, sh, OL, 5)
    p.circ(92, 250, 34, fur, OL, 5)   # queue
    p.ell(320, 280, 235, 150, fur, OL, 5)
    p.ell(300, 330, 160, 70, (240, 234, 218, 255))
    for x in (420, 515):       # pattes avant
        p.rect(x, 310, x + 90, 486, 36, fur, OL, 5)
        for k in range(3):
            p.circ(x + 22 + k * 23, 476, 8, pad)
    hx, hy = 575, 200
    for ex in (hx - 52, hx + 20):
        p.circ(ex, hy - 78, 30, fur, OL, 5)
        p.circ(ex, hy - 78, 15, "#f1c9c0")
    p.circ(hx, hy, 100, fur, OL, 5)
    p.ell(hx + 80, hy + 38, 70, 48, fur, OL, 5)
    p.ell(hx + 72, hy + 42, 60, 38, fur)
    p.ell(hx + 140, hy + 22, 20, 15, "#2b2b2b")
    p.ell(hx + 134, hy + 17, 6, 4, (255, 255, 255, 200))
    eye(p, hx + 8, hy - 18, 18, closed=blink)
    eye(p, hx + 66, hy - 22, 16, closed=blink)
    cheek(p, hx - 30, hy + 36, 16)
    art.mouth(p, hx + 105, hy + 62, 19, mouth_state)
    return p.done()


@lru_cache(None)
def renard(blink=False, mouth_state="smile", summer=False):
    """Frimousse le renard polaire, assis, tourné vers la droite. summer : pelage brun."""
    p = Pen(540, 520)
    if summer:
        fur, sh, light = "#a5713f", "#8a5a2e", "#ecd5b0"
    else:
        fur, sh, light = "#ffffff", "#dfe9f3", "#ffffff"
    # queue touffue
    tail = bezier((200, 420), (40, 460), (20, 330), (110, 270), 40)
    p.stroke(tail, OL, 120, 86)
    p.stroke(tail, sh if not summer else fur, 110, 76)
    p.circ(112, 272, 40, light, OL, 4)
    p.circ(112, 272, 34, light)
    # corps
    p.ell(270, 370, 125, 128, fur, OL, 5)
    p.ell(315, 360, 62, 100, light)
    for x in (285, 345):
        p.rect(x, 390, x + 48, 500, 22, fur, OL, 5)
        p.rect(x + 2, 470, x + 46, 500, 20, light)
    hx, hy = 330, 190
    for ex in (hx - 55, hx + 40):     # petites oreilles rondes
        p.circ(ex, hy - 78, 34, fur, OL, 5)
        p.circ(ex, hy - 74, 17, "#f1c9c0" if not summer else "#d9a679")
    p.circ(hx, hy, 98, fur, OL, 5)
    p.ell(hx + 82, hy + 32, 66, 40, light, OL, 4)
    p.ell(hx + 76, hy + 34, 58, 32, light)
    if summer:
        p.ell(hx - 10, hy + 40, 60, 40, light)
    p.circ(hx + 145, hy + 22, 15, "#2b2b2b")
    eye(p, hx + 2, hy - 18, 18, closed=blink)
    eye(p, hx + 60, hy - 22, 16, closed=blink)
    cheek(p, hx - 34, hy + 30, 15)
    art.mouth(p, hx + 108, hy + 56, 17, mouth_state)
    return p.done()


@lru_cache(None)
def morse(blink=False, mouth_state="smile"):
    """Bigoudi le morse, allongé, tourné vers la droite : grosse moustache et deux défenses."""
    p = Pen(700, 480)
    skin, sh, pad = "#b98060", "#9a6447", "#ddb093"
    p.poly(rot_ell(48, 392, 50, 22, 25), sh, OL, 4)
    p.poly(rot_ell(56, 430, 50, 22, -15), sh, OL, 4)
    p.poly(rot_ell(300, 340, 270, 125, -6), skin, OL, 5)
    for x, y in ((200, 300), (300, 280), (250, 370), (380, 330)):
        p.arc(x, y, 30, 12, 200, 340, sh, 4)
    p.poly(rot_ell(420, 440, 80, 26, 8), sh, OL, 4)
    hx, hy = 540, 230
    p.circ(hx, hy, 112, skin, OL, 5)
    eye(p, hx - 34, hy - 40, 15, closed=blink)
    eye(p, hx + 38, hy - 44, 14, closed=blink)
    # défenses
    for dx in (-30, 30):
        p.poly([(hx + dx - 15, hy + 90), (hx + dx + 15, hy + 90), (hx + dx + 6, hy + 228), (hx + dx - 2, hy + 236)],
               "#fffdf5", OL, 4)
    # moustache
    for dx in (-36, 36):
        p.circ(hx + dx, hy + 50, 52, pad, OL, 4)
    p.ell(hx, hy + 16, 22, 15, "#5a3826")
    for dx in (-36, 36):
        for k in range(3):
            for j in range(3):
                p.circ(hx + dx - 20 + j * 20 + (k % 2) * 8, hy + 38 + k * 18, 3.5, "#8a5a3e")
    for s in (-1, 1):
        for k in range(3):
            p.line([(hx + s * 78, hy + 40 + k * 16), (hx + s * 130, hy + 30 + k * 24)], "#7a5038", 3)
    cheek(p, hx - 78, hy - 6, 14)
    cheek(p, hx + 78, hy - 6, 14)
    art.mouth(p, hx, hy + 116, 15, mouth_state)
    return p.done()


@lru_cache(None)
def manchot(blink=False, mouth_state="smile", egg=False):
    """Pingo le manchot empereur, de face. egg : un œuf posé sur ses pattes."""
    p = Pen(400, 660)
    cx = 200
    dark, belly = "#2b2f3a", "#ffffff"
    for s in (-1, 1):   # ailes-nageoires
        p.poly(rot_ell(cx + s * 140, 360, 34, 130, -s * 14), dark, OL, 4)
    p.ell(cx, 370, 142, 252, dark, OL, 5)
    p.ell(cx, 410, 104, 200, belly)
    p.ell(cx, 250, 86, 50, "#fff1c4")
    for s in (-1, 1):   # pattes
        p.ell(cx + s * 52, 630, 52, 20, "#f59f00", OL, 4)
    if egg:
        p.ell(cx, 586, 46, 56, "#fffaf0", OL, 4)
        p.ell(cx - 14, 566, 12, 18, (255, 255, 255, 255))
        p.ell(cx, 528, 116, 28, belly)
        p.arc(cx, 526, 110, 28, 10, 170, "#d0d7e2", 5)
    hy = 140
    p.circ(cx, hy, 98, dark, OL, 5)
    for s in (-1, 1):   # taches jaunes
        p.poly(rot_ell(cx + s * 78, hy + 50, 24, 50, s * 20), "#ffb627")
    for s in (-1, 1):
        p.circ(cx + s * 36, hy - 8, 26, "#ffffff")
        eye(p, cx + s * 36, hy - 6, 16, closed=blink)
    # bec
    if mouth_state == "open":
        p.poly([(cx - 24, hy + 30), (cx + 24, hy + 30), (cx, hy + 58)], "#343a40", OL, 3)
        p.ell(cx, hy + 64, 16, 10, "#ff8fa3")
        p.poly([(cx - 18, hy + 70), (cx + 18, hy + 70), (cx, hy + 96)], "#f08c00", OL, 3)
    else:
        p.poly([(cx - 24, hy + 30), (cx + 24, hy + 30), (cx, hy + 84)], "#343a40", OL, 3)
        p.line([(cx - 10, hy + 58), (cx, hy + 78), (cx + 10, hy + 58)], "#f08c00", 6)
    cheek(p, cx - 66, hy + 18, 12)
    cheek(p, cx + 66, hy + 18, 12)
    return p.done()


@lru_cache(None)
def poussin(blink=False, mouth_state="smile"):
    """Duvet, le poussin de manchot empereur : tout gris et duveteux, masque blanc."""
    p = Pen(320, 360)
    cx = 160
    for s in (-1, 1):
        p.ell(cx + s * 44, 340, 36, 14, "#f59f00", OL, 3)
    rnd = random.Random(2)
    for k in range(22):
        a = 2 * math.pi * k / 22
        p.circ(cx + 100 * math.cos(a), 230 + 98 * math.sin(a), 30, "#aeb7c2", OL, 4)
    p.ell(cx, 230, 104, 104, "#aeb7c2")
    for _ in range(14):
        x, y = cx + rnd.uniform(-70, 70), 230 + rnd.uniform(-60, 80)
        p.arc(x, y, 14, 8, 200, 340, "#c9d1da", 4)
    p.circ(cx, 112, 88, "#343a40", OL, 5)
    p.ell(cx, 128, 66, 54, "#ffffff")
    eye(p, cx - 26, 118, 14, closed=blink)
    eye(p, cx + 26, 118, 14, closed=blink)
    p.poly([(cx - 10, 138), (cx + 10, 138), (cx, 152)], "#343a40")
    art.mouth(p, cx, 160, 13, mouth_state)
    cheek(p, cx - 46, 146, 11)
    cheek(p, cx + 46, 146, 11)
    return p.done()


@lru_cache(None)
def montgolfiere(fl=True):
    p = Pen(300, 470)
    cols = ["#ff6b6b", "#ffd43b", "#4dabf7", "#51cf66", "#845ef7"]
    p.circ(150, 150, 140, "#ff6b6b", OL, 5)
    for i, c in enumerate(cols):
        x = 40 + i * 55
        p.ell(150 + (x - 150) * 0.85, 150, 24, 136, c)
    p.circ(150, 150, 140, None, OL, 5)
    p.poly([(60, 255), (240, 255), (190, 320), (110, 320)], "#ff922b", OL, 4)
    for x0, x1 in ((112, 100), (188, 200)):
        p.line([(x0, 318), (x1, 380)], OL, 4)
    p.rect(88, 375, 212, 450, 14, "#c4874a", OL, 4)
    for y in (400, 425):
        p.line([(92, y), (208, y)], "#9c6534", 3)
    img = p.done()
    if fl:
        img.alpha_composite(flocon(False, "smile").resize((120, 125), Image.LANCZOS), (90, 290))
    return img


@lru_cache(None)
def station():
    """Une petite base de scientifiques (cabane orange avec antenne)."""
    p = Pen(420, 300)
    p.line([(330, 40), (330, 160)], "#868e96", 6)
    p.circ(330, 40, 12, "#ff6b6b")
    p.rect(30, 120, 390, 280, 18, "#ff922b", OL, 5)
    p.poly([(20, 130), (210, 60), (400, 130)], "#e8590c", OL, 5)
    for x in (80, 260):
        p.rect(x, 160, x + 70, 220, 8, "#a5d8ff", OL, 4)
    p.rect(175, 190, 235, 280, 8, "#c92a2a", OL, 4)
    p.rect(10, 270, 410, 296, 10, "#ffffff")
    return p.done()


@lru_cache(None)
def skin_zoom():
    """Loupe : sous la fourrure, la peau noire et les poils transparents."""
    p = Pen(320, 320)
    p.circ(160, 160, 150, "#2b2b2b", "#ffd43b", 12)
    rnd = random.Random(5)
    for k in range(16):
        x = 40 + k * 16 + rnd.uniform(-5, 5)
        p.stroke(bezier((x, 290), (x + 10, 200), (x - 10, 120), (x + 18, 30), 20), (230, 245, 255, 150), 9, 5)
    img = p.done()
    m = Image.new("L", (320, 320), 0)
    from PIL import ImageDraw
    ImageDraw.Draw(m).ellipse([16, 16, 304, 304], fill=255)
    out = Image.new("RGBA", (320, 320), (0, 0, 0, 0))
    out.paste(img, (0, 0), m)
    ring = Pen(320, 320)
    ring.circ(160, 160, 148, None, "#ffd43b", 14)
    out.alpha_composite(ring.done())
    return out


@lru_cache(None)
def rock_snow():
    p = Pen(420, 240)
    p.ell(210, 150, 200, 90, "#868e96", OL, 5)
    p.ell(170, 90, 150, 40, "#ffffff")
    p.ell(160, 140, 40, 18, (255, 255, 255, 120))
    return p.done()


@lru_cache(None)
def glow(r=260):
    p = Pen(2 * r, 2 * r, 1)
    for k in range(12):
        rr = r * (1 - k / 12)
        p.circ(r, r, rr, (255, 190, 90, 22))
    return p.done()


@lru_cache(None)
def wind_line():
    p = Pen(300, 40)
    p.stroke([(10, 20), (150, 14), (290, 22)], (255, 255, 255, 170), 8, 3)
    return p.done()


@lru_cache(None)
def sun_low(size=170):
    return art.sun(size, face=False)


@lru_cache(None)
def cap(w, h):
    p = Pen(w, h)
    p.ell(w / 2, h / 2, w / 2 - 4, h / 2 - 4, "#ffffff", ICE_B, 4)
    return p.done()


def F_(fn):
    return lambda b=False, m="smile": fn(b, m)


FOX = {"summer": False}
FLOCON, POLO, BIGOUDI, DUVET = map(F_, (flocon, ours, morse, poussin))
FRIMOUSSE = lambda b=False, m="smile": renard(b, m, FOX["summer"])
PINGO = lambda b=False, m="smile": manchot(b, m, False)
PINGO_EGG = {"egg": True}
PINGO_E = lambda b=False, m="smile": manchot(b, m, PINGO_EGG["egg"])
BLEUETTE = F_(_baleine)

CAST = {
    "flocon": dict(fn=FLOCON, voice=(0.95, 1.3), name="Flocon", tag="#1c7ed6"),
    "polo": dict(fn=POLO, voice="grave", name="Polo l'ours polaire", tag="#495057"),
    "frimousse": dict(fn=FRIMOUSSE, voice=(1.0, 1.16), name="Frimousse le renard polaire", tag="#e8590c"),
    "bigoudi": dict(fn=BIGOUDI, voice=(1.12, 0.9), name="Bigoudi le morse", tag="#a0522d"),
    "pingo": dict(fn=PINGO, voice="moyen", name="Pingo le manchot empereur", tag="#343a40"),
    "duvet": dict(fn=DUVET, voice="tres_aigu", name="Duvet le poussin", tag="#868e96"),
    "bleuette": dict(fn=BLEUETTE, voice="grave", name="Bleuette la baleine bleue", tag="#364fc7"),
}


def who(key, **k):
    d = dict(CAST[key])
    d.update(k)
    return d


def pop(F, sp, x, y, t, t0, sc=1.0, rot=0.0, anchor="c", alpha=1.0):
    if t < t0:
        return False
    k = back_out(prog(t, t0, 0.5), 2.2)
    F.put(sp, x, y, sc=max(0.05, k * sc), rot=rot, anchor=anchor, alpha=alpha)
    return True


# ================================================================ effets
def snow(F, t, n=40, seed=3, y1=H):
    rnd = random.Random(seed)
    for i in range(n):
        x0 = rnd.uniform(0, W)
        sp = rnd.uniform(50, 110)
        y = (rnd.uniform(0, H) + t * sp) % (y1 + 60) - 30
        x = x0 + 30 * math.sin(t * 0.8 + i)
        F.put(art.snowflake(int(rnd.choice((24, 30, 38)))), x, y, rot=(t * 40 + i * 20) % 360, alpha=0.9)


def snow_fx(F, S, t):
    snow(F, t, 36, 3 + S.idx)


def float_flocon(F, S, t, x, y, sc, seed=1):
    yy = y + 16 * math.sin(t * 1.6 + seed)
    F.put(flocon(blinking(t, seed), "smile"), x, yy, sc, rot=6 * math.sin(t * 0.9 + seed), anchor="b")


def intro_fx(F, S, t):
    snow(F, t, 40, 1)
    for i, (fn, x, sc, fl) in enumerate(((FLOCON, 1060, 0.45, False), (POLO, 1380, 0.42, True),
                                         (FRIMOUSSE, 1720, 0.4, True))):
        t0 = 1.4 + i * 0.4
        if t < t0:
            continue
        k = back_out(prog(t, t0, 0.6), 2.0)
        sx, sy, rot, hop = dance_params(S, t, 0.6, i * 0.3)
        F.put(fn(blinking(t, i), "smile"), x, H - 40 - hop + (1 - k) * 300, sc, rot=rot, flip=fl, anchor="b", sx=sx, sy=sy)


# ================================================================ scènes
s_intro = intro2("Les animaux des pôles", [
    "Sais-tu pourquoi l'ours polaire et le manchot ne se croisent jamais ? Réponse dans notre grande aventure !",
    "Coucou, c'est Mini ! Aujourd'hui, cap sur les pays de la glace : le pôle Nord et le pôle Sud !",
    "Et à la fin, tu sauras comment un papa manchot garde son œuf bien au chaud. Mon compagnon de voyage est déjà là !",
], lambda: bg_arctic(0), title_cue=1, extras=intro_fx, title_ol="#1c7ed6")


# ---- 1. Flocon
d1 = talk2("BONJOUR FLOCON !", [
    ("mini", "Je te présente mon ami de voyage. Il est tombé du ciel ce matin !"),
    ("flocon", "Salut les enfants ! Je suis Flocon, un flocon de neige. Compte mes branches avec moi : une, deux, trois, quatre, cinq, six !"),
    ("flocon", "Les flocons de neige ont presque toujours six branches. Et on dit qu'il n'y en a pas deux exactement pareils !"),
    ("mini", "Flocon, tu nous emmènes où ?"),
    ("flocon", "Chez moi ! Là où il fait si froid que la glace ne fond jamais complètement : au pôle Nord, puis au pôle Sud !"),
    ("mini", "Alors, en route ! Accroche-toi bien !"),
], lambda: bg_arctic(0), {"flocon": who("flocon", x=600, y=930, sc=1.1)}, extras=snow_fx, lab_bg="#1c7ed6",
    chips_x=1450, chip_items=[(2, "6 branches", "#1c7ed6"), (2, "Jamais 2 pareils", "#7048e8")])


# ---- 2. Les deux pôles
def poles_actor(world, S, t, shift):
    x = 620 - shift * 230
    y = 590
    k = back_out(prog(t, 0.3, 0.7), 2.0)
    sc = max(0.05, k)
    world.put(art.earth(520), x, y + math.sin(t * 1.2) * 8, sc=sc, rot=(math.sin(t * 0.5) * 4))
    if t > S.cue(1) - 0.3:
        pop(world, cap(230, 70), x, y - 245, t, S.cue(1) - 0.3)
        pop(world, label("PÔLE NORD", 50, "#1c7ed6"), x, y - 330, t, S.cue(0) + 1.5)
    elif t > S.cue(0) + 1.5:
        pop(world, label("PÔLE NORD", 50, "#1c7ed6"), x, y - 330, t, S.cue(0) + 1.5)
    if t > S.cue(0) + 2.6:
        pop(world, label("PÔLE SUD", 50, "#7048e8"), x, y + 330, t, S.cue(0) + 2.6)
    if t > S.cue(2) - 0.3:
        pop(world, cap(300, 90), x, y + 240, t, S.cue(2) - 0.3)


t1 = topic2("LES DEUX PÔLES", [
    "Regarde la Terre. Tout en haut, il y a le pôle Nord. Tout en bas, le pôle Sud.",
    "Autour du pôle Nord, c'est l'Arctique : un océan, recouvert d'une grande croûte de glace qui flotte. C'est la banquise !",
    "Autour du pôle Sud, c'est l'Antarctique : un immense continent, une terre presque entièrement cachée sous la glace.",
    "La banquise, c'est de l'eau de mer gelée. En hiver, elle s'agrandit. En été, une partie fond.",
    "Et en Antarctique, on a mesuré moins quatre-vingt-neuf degrés ! C'est le record du froid sur la Terre. Brrr !",
], lambda: bg_travel(), poles_actor, lab_bg="#7048e8", chips_x=1420, chips_y0=330,
    chip_items=[(1, "Arctique = océan gelé", "#1c7ed6"), (2, "Antarctique = continent", "#7048e8"),
                (3, "Banquise = mer gelée", "#2b8a3e")],
    fact=(4, "Le record du froid sur Terre : -89,2 °C, mesuré en Antarctique en 1983 !"))


# ---- 3. Polo l'ours polaire
def polo_fx(F, S, t):
    snow(F, t, 26, 5)
    if t > S.cue(3) - 0.2:
        pop(F, skin_zoom(), 1060, 770, t, S.cue(3) - 0.2, sc=0.85, rot=math.sin(t * 1.4) * 3)


d2 = talk2("POLO L'OURS POLAIRE", [
    ("mini", "Nous voici en Arctique, sur la banquise. Oh ! Qui arrive là, à pas de velours ?"),
    ("polo", "Bonjour ! Je suis Polo, l'ours polaire. Debout sur mes pattes arrière, je mesure plus de deux mètres !"),
    ("flocon", "Tu es tout blanc, comme moi !"),
    ("polo", "Hé hé, surprise : sous ma fourrure, ma peau est noire ! Et mes poils ne sont pas vraiment blancs : ils sont transparents."),
    ("polo", "Ma peau noire garde la chaleur. Et une épaisse couche de graisse me tient chaud, comme une couette !"),
    ("polo", "Je suis aussi un très bon nageur : mes pattes avant me servent de rames."),
    ("mini", "Une couette intégrée, et des rames ! Polo, tu es super bien équipé !"),
], lambda: bg_arctic(0), {
    "polo": who("polo", x=480, y=1010, sc=0.95, enter=("c0", -500, 2.0)),
    "flocon": who("flocon", x=1000, y=560, sc=0.42),
}, extras=polo_fx, lab_bg="#495057", chips_x=1540, chips_y0=330,
    chip_items=[(1, "Debout : plus de 2 m", "#1c7ed6"), (3, "Peau noire !", "#343a40"), (4, "Graisse = couette", "#e8590c")])


# ---- 4. Frimousse le renard polaire
def fox_fx(F, S, t):
    snow(F, t, 24, 6)
    F.put(rock_snow(), 1060, 1000, anchor="b")
    sw = S.cue(3) - 0.1
    FOX["summer"] = t > sw
    sparkle_burst(F, 520, 700, t, sw - 0.05, 14, 260, seed=3)


d3 = talk2("FRIMOUSSE LE RENARD POLAIRE", [
    ("mini", "Chut… Regarde, là, dans la neige : deux petites oreilles toutes rondes !"),
    ("frimousse", "Coucou ! Je suis Frimousse, le renard polaire. En hiver, mon manteau est tout blanc : on me voit à peine dans la neige !"),
    ("flocon", "Et en été, quand la neige fond ?"),
    ("frimousse", "En été, mon pelage devient brun, comme la terre et les cailloux. Je change de manteau selon la saison !"),
    ("frimousse", "Et ma fourrure est si épaisse qu'elle me garde au chaud même quand il fait terriblement froid !"),
    ("mini", "Un manteau d'hiver, un manteau d'été… Frimousse, tu es très élégant !"),
], lambda: bg_arctic(0), {
    "frimousse": who("frimousse", x=540, y=1000, sc=1.0, enter=("c0", -400, 1.6)),
    "flocon": who("flocon", x=1080, y=560, sc=0.4),
}, extras=fox_fx, lab_bg="#e8590c", chips_x=1530, chips_y0=330,
    chip_items=[(1, "Hiver : blanc", "#1c7ed6"), (3, "Été : brun", "#a0522d")])


# ---- 5. Bigoudi le morse
def morse_fx(F, S, t):
    snow(F, t, 20, 8)
    if t < S.cue(1) - 0.2:
        for i in range(3):
            u = (t * 0.6 + i / 3) % 1
            F.put(word_sprite("Z", 60 + i * 12, "#ffffff", "#1c7ed6"), 860 + u * 90 + i * 30, 640 - u * 220,
                  alpha=clamp(1.2 - u))


d4 = talk2("BIGOUDI LE MORSE", [
    ("mini", "Et là-bas, sur la glace, qui fait la sieste avec une si belle moustache ?"),
    ("bigoudi", "Rrron… Hein ? Oh, bonjour ! Je suis Bigoudi, le morse. Tu as vu mes deux grandes dents ? Ce sont mes défenses !"),
    ("bigoudi", "Elles mesurent environ soixante-dix centimètres. C'est plus long que ton bras !"),
    ("flocon", "Et ta moustache, elle sert à quoi ?"),
    ("bigoudi", "Mes moustaches sont très sensibles. Au fond de la mer, elles m'aident à trouver des coquillages à manger. Miam !"),
    ("bigoudi", "Et je suis un grand gourmand : je peux peser plus lourd qu'une voiture !"),
], lambda: bg_arctic(0), {
    "bigoudi": who("bigoudi", x=560, y=1010, sc=1.0),
    "flocon": who("flocon", x=1100, y=540, sc=0.38),
}, extras=morse_fx, lab_bg="#a0522d", chips_x=1540, chips_y0=330,
    chip_items=[(2, "Défenses : ~70 cm", "#a0522d"), (4, "Moustaches = détecteurs", "#1c7ed6"),
                (5, "Plus lourd qu'une voiture", "#7048e8")])


# ---- 6. Le jour et la nuit polaires
def polar_actor(world, S, t, shift):
    tn = S.cue(2) - 0.4
    a = clamp((t - tn) / 0.8)
    if a > 0:
        world.img = Image.blend(world.img, bg_arctic(1), a)
    if a < 1:
        ang = t * 0.7
        sx, sy = 760 + 420 * math.cos(ang), 330 + 90 * math.sin(ang)
        world.put(sun_low(170), sx, sy, rot=(t * 20) % 360, alpha=1 - a)
    if t > S.cue(3) - 0.3:
        for k in range(3):
            pts_y = 150 + k * 70 + 25 * math.sin(t * 1.3 + k)
            world.put(wind_line(), 300 + k * 420 + 60 * math.sin(t * 0.7 + k), pts_y, sc=2.0,
                      alpha=0.25 * clamp((t - S.cue(3) + 0.3) / 0.6))
    float_flocon(world, S, t, 520 - shift * 150, 1000, 0.75)


t2 = topic2("LE JOUR ET LA NUIT POLAIRES", [
    "Aux pôles, le soleil joue à cache-cache d'une drôle de façon !",
    "En été, il ne se couche pas : il fait jour même à minuit ! C'est le jour polaire.",
    "En hiver, c'est le contraire : pendant des semaines, le soleil ne se lève pas. C'est la nuit polaire.",
    "Et parfois, dans le ciel de la nuit, dansent de grands rubans verts et roses : les aurores polaires !",
], lambda: bg_arctic(0), polar_actor, lab_bg="#364fc7", chips_x=1450, chips_y0=330,
    chip_items=[(1, "Été : jour polaire", "#f08c00"), (2, "Hiver : nuit polaire", "#364fc7"),
                (3, "Aurores polaires", "#2b8a3e")])


# ---- 7. Le voyage vers le sud
def travel_actor(world, S, t, shift):
    gx, gy = 560 - shift * 190, 600
    world.put(art.earth(560), gx, gy + math.sin(t * 1.2) * 6)
    world.put(cap(220, 64), gx, gy - 262)
    world.put(cap(280, 80), gx, gy + 255)
    k = clamp(prog(t, S.cue(0) + 0.5, S.cue(2) - S.cue(0) - 0.5))
    th = math.radians(-60 + 115 * ease_in_out(k))
    bx, by = gx + 430 * math.cos(th), gy + 300 * math.sin(th)
    world.put(montgolfiere(), bx, by + 8 * math.sin(t * 2), sc=0.62, rot=4 * math.sin(t * 1.5))
    if t > S.cue(2) - 0.3:
        pop(world, ours(False, "smile"), gx, gy - 285, t, S.cue(2) - 0.3, sc=0.27, anchor="b")
        pop(world, manchot(blinking(t, 2), "smile"), gx, gy + 470, t, S.cue(2) + 0.6, sc=0.27, anchor="b")


t3 = topic2("EN ROUTE VERS LE SUD !", [
    "Au revoir, l'Arctique ! Flocon et moi, on monte dans notre montgolfière, direction le pôle Sud !",
    "Pendant qu'on vole, voici la réponse à ma devinette : pourquoi l'ours polaire ne croise-t-il jamais de manchot ?",
    "Parce que les ours polaires vivent au nord, en Arctique, et les manchots empereurs vivent au sud, en Antarctique. Ils sont aux deux bouts de la Terre !",
    "Et tout à l'heure, à la fin de l'aventure, le grand quiz ! Ouvre bien tes oreilles.",
], lambda: bg_travel(), travel_actor, lab_bg="#e8590c", chips_x=1420, chips_y0=330,
    chip_items=[(0, "Du Nord au Sud", "#e8590c"), (1, "La devinette", "#7048e8")],
    fact=(2, "Ours polaires au nord, manchots au sud : dans la nature, ils ne se rencontrent jamais !"))


# ---- 8. Pingo le manchot empereur
def ant_fx(F, S, t):
    snow(F, t, 18, 9 + S.idx)
    F.put(station(), 1250, 800, sc=0.55, anchor="b")


d5 = talk2("PINGO LE MANCHOT EMPEREUR", [
    ("mini", "Atterrissage en Antarctique, le continent le plus froid du monde ! Regarde cette grande silhouette en habit noir et blanc…"),
    ("pingo", "Bonjour, bonjour ! Je suis Pingo, le manchot empereur. Je suis le plus grand de tous les manchots : plus d'un mètre !"),
    ("flocon", "Pingo, tu sais voler ?"),
    ("pingo", "Non ! Mes ailes ne servent pas à voler… mais à nager ! Sous l'eau, on dirait que je vole."),
    ("pingo", "Je peux même plonger très profond : jusqu'à plus de cinq cents mètres !"),
    ("mini", "Incroyable ! Un vrai champion de plongée !"),
], lambda: bg_antarctic(0), {
    "pingo": who("pingo", x=560, y=1010, sc=0.95, enter=("c0", -300, 1.8)),
    "flocon": who("flocon", x=960, y=520, sc=0.38),
}, extras=ant_fx, lab_bg="#343a40", chips_x=1540, chips_y0=330,
    chip_items=[(1, "Plus d'1 m de haut", "#1c7ed6"), (3, "Ailes = nageoires", "#2b8a3e"),
                (4, "Plonge à 500 m", "#7048e8")])


# ---- 9. Papa couve l'œuf
def egg_fx(F, S, t):
    snow(F, t, 18, 12)
    PINGO_EGG["egg"] = t < S.cue(4) - 1.4
    sparkle_burst(F, 520, 900, t, S.cue(4) - 1.4, 14, 220, seed=8)


d6 = talk2("PAPA COUVE L'ŒUF", [
    ("mini", "Pingo, qu'est-ce que tu caches sur tes pattes ?"),
    ("pingo", "Chut… c'est un œuf ! Chez nous, c'est le papa qui le garde au chaud, posé sur ses pattes, sous un repli de son ventre."),
    ("pingo", "Pendant ce temps, la maman part pêcher en mer. Moi, je ne bouge presque pas, et je ne mange pas, pendant environ deux mois !"),
    ("flocon", "Deux mois sans manger ? Waouh, quel papa courageux !"),
    ("duvet", "Coucou papa ! C'est moi, Duvet ! Je suis sorti de l'œuf !"),
    ("pingo", "Voilà mon poussin ! Il est tout gris et tout doux. Et maman va bientôt revenir avec à manger !"),
], lambda: bg_antarctic(1), {
    "pingo": who("pingo", fn=PINGO_E, x=520, y=1010, sc=0.95),
    "duvet": who("duvet", x=880, y=1010, sc=0.85, enter=("c4", 1300, 1.2)),
    "flocon": who("flocon", x=1120, y=470, sc=0.34),
}, extras=egg_fx, lab_bg="#1c7ed6", chips_x=1540, chips_y0=330,
    chip_items=[(1, "Le papa couve l'œuf", "#1c7ed6"), (2, "~2 mois sans manger", "#e8590c")])


# ---- 10. La tortue des manchots
def huddle_actor(world, S, t, shift):
    cx, cy = 700 - shift * 260, 860
    world.put(glow(260), cx, cy - 60, alpha=clamp(prog(t, S.cue(2) - 0.3, 1.0)))
    k = back_out(prog(t, S.cue(1) - 0.6, 1.0), 1.6)
    if k <= 0:
        cx2 = cx
    items = []
    rings = ((300, 80, 10, 0.18), (160, 42, 6, -0.28), (0, 0, 1, 0))
    for R, r, n, w in rings:
        for i in range(n):
            a = 2 * math.pi * i / n + t * w
            Rk = R * (1.6 - 0.6 * clamp(k)) if R else 0
            x, y = cx + Rk * math.cos(a), cy + r * math.sin(a)
            items.append((y, x, i + n))
    for y, x, seed in sorted(items):
        sx, sy, rot, hop = dance_params(S, t, 0.25, seed * 0.17)
        world.put(manchot(blinking(t, seed), "smile"), x, y + 110 - hop * 0.3, 0.3, rot=rot * 0.5, anchor="b")
    if t < S.cue(3):
        for kk in range(4):
            u = (t * 0.5 + kk / 4) % 1
            world.put(wind_line(), -150 + u * (W + 300), 520 + kk * 90, sc=1.2, alpha=0.6)


t4 = topic2("LA TORTUE DES MANCHOTS", [
    "Quand le vent souffle très fort et qu'il fait très froid, les manchots ont une astuce.",
    "Ils se serrent tous les uns contre les autres. On appelle ça… la tortue !",
    "Au milieu, il fait bien chaud. Alors, chacun son tour, ceux du bord vont vers le centre, et ceux du centre vont vers le bord.",
    "Comme ça, personne n'a froid trop longtemps. C'est le partage !",
], lambda: bg_antarctic(1), huddle_actor, lab_bg="#2b8a3e", chips_x=1450, chips_y0=330,
    chip_items=[(1, "La tortue", "#2b8a3e"), (2, "Chacun son tour", "#e8590c")],
    fact=(3, "Au cœur de la tortue, il peut faire presque 37 °C, alors que dehors, il fait parfois -30 °C !"))


# ---- 11. Bleuette la baleine bleue
WX, WY, WS = 660, 900, 0.9


def sea_fx(F, S, t):
    rnd = random.Random(4)
    for i in range(12):
        x0 = rnd.uniform(0, W)
        y = (rnd.uniform(0, H) - t * rnd.uniform(40, 90)) % (H - 220) + 220
        F.put(_bubble(int(rnd.uniform(8, 16))), x0 + 12 * math.sin(t + i), y)
    t_k = S.cue(2) - 0.2
    if t > t_k:
        a = clamp(prog(t, t_k, 0.6))
        for i in range(16):
            x = 1180 + rnd.uniform(-90, 90) + 14 * math.sin(t * 2 + i)
            y = 520 + rnd.uniform(-90, 200) + 10 * math.cos(t * 2.4 + i)
            F.put(krill(48), x, y, alpha=a, rot=15 * math.sin(t * 3 + i))


d7 = talk2("BLEUETTE LA BALEINE BLEUE", [
    ("mini", "Flocon, regarde dans l'eau glacée ! Une grande ombre bleue arrive, tout doucement…"),
    ("bleuette", "Bonjour, les amis ! C'est moi, Bleuette, la baleine bleue. On s'est déjà rencontrés dans l'océan, tu te souviens ?"),
    ("bleuette", "Je viens dans les mers froides de l'Antarctique, car ici, il y a plein de krill : de toutes petites bêtes qui ressemblent à des crevettes."),
    ("flocon", "Et tu en manges beaucoup ?"),
    ("bleuette", "Jusqu'à quatre tonnes par jour ! C'est le repas du plus gros animal du monde !"),
    ("mini", "Quatre tonnes ! Ça fait beaucoup, beaucoup de petites crevettes !"),
], lambda: bg_polar_sea(), {"bleuette": who("bleuette", x=WX, y=WY, sc=WS, enter=("c1", 2700, 2.4)),
    "flocon": who("flocon", x=1730, y=215, sc=0.3)},
    extras=sea_fx, lab_bg="#364fc7", chips_x=1520, chips_y0=330,
    chip_items=[(2, "Le krill", "#e64980"), (4, "4 t par jour", "#364fc7")])


# ---- 12. Protéger les pôles
def protect_fx(F, S, t):
    snow(F, t, 16, 14)
    if t > S.cue(2) - 0.2:
        pop(F, art.bulb(140), 1100, 640, t, S.cue(2) - 0.2, rot=math.sin(t * 2) * 6)


d8 = talk2("PROTÉGEONS LES PÔLES", [
    ("flocon", "Mini, tu sais ? Quand la Terre se réchauffe, la banquise fond davantage. Et mes amis ont besoin de la glace pour vivre."),
    ("mini", "Alors, comment on peut aider, nous, les enfants ?"),
    ("flocon", "Avec des petits gestes ! Éteindre la lumière quand on sort d'une pièce, marcher ou pédaler pour les petits trajets…"),
    ("flocon", "…et ne pas gaspiller. Chaque petit geste compte !"),
    ("mini", "Promis, Flocon ! On prendra soin de ta maison de glace."),
], lambda: bg_antarctic(0), {"flocon": who("flocon", x=580, y=960, sc=1.0)}, extras=protect_fx,
    lab_bg="#2b8a3e", chips_x=1500, chips_y0=330,
    chip_items=[(2, "Éteindre la lumière", "#f08c00"), (2, "Marcher, pédaler", "#1c7ed6"), (3, "Ne pas gaspiller", "#2b8a3e")])


# ---- 13. Récap
def recap_fx(F, S, t):
    F.put(label("PÔLE NORD", 46, "#1c7ed6"), 480, 250)
    F.put(label("PÔLE SUD", 46, "#7048e8"), 1420, 250)


d9 = talk2("RÉCAPITULONS !", [
    ("mini", "Récapitulons avec tous nos amis… chacun chez soi !"),
    ("flocon", "Au nord, l'Arctique : un océan gelé. Au sud, l'Antarctique : un continent de glace."),
    ("polo", "Sous ma fourrure blanche, ma peau est noire !"),
    ("frimousse", "Mon manteau est blanc l'hiver, et brun l'été !"),
    ("bigoudi", "Mes moustaches m'aident à trouver des coquillages !"),
    ("pingo", "Chez les manchots empereurs, c'est le papa qui couve l'œuf !"),
    ("duvet", "Et pour avoir chaud, on fait la tortue !"),
    ("bleuette", "Et moi, je mange jusqu'à quatre tonnes de krill par jour !"),
    ("mini", "Bravo à tous ! Et maintenant… place au grand quiz !"),
], lambda: bg_split(), {
    "flocon": who("flocon", x=W / 2, y=640, sc=0.42),
    "bigoudi": who("bigoudi", x=210, y=1040, sc=0.42),
    "polo": who("polo", x=520, y=1045, sc=0.46),
    "frimousse": who("frimousse", x=820, y=1040, sc=0.42),
    "pingo": who("pingo", x=1090, y=1045, sc=0.48),
    "duvet": who("duvet", x=1280, y=1045, sc=0.55),
    "bleuette": who("bleuette", x=1660, y=1010, sc=0.36),
}, extras=recap_fx, lab_bg="#e8590c", mini_pos=(W - 150, 470))

# ---- quiz
q1 = quiz2(1, "Où vit l'ours polaire ?", ["Au pôle Nord", "Au pôle Sud", "Dans le désert"], 0, [
    "Question numéro un ! Où vit l'ours polaire ? Au pôle Nord, au pôle Sud, ou dans le désert ?",
    "Au pôle Nord ! Dans l'Arctique, sur la banquise, comme Polo.",
])
q2 = quiz2(2, "Chez le manchot empereur, qui couve l'œuf ?", ["La maman", "Le papa", "Le morse"], 1, [
    "Question numéro deux ! Chez le manchot empereur, qui couve l'œuf ? La maman, le papa, ou le morse ?",
    "Le papa ! Comme Pingo, qui garde l'œuf sur ses pattes pendant environ deux mois.",
])
q3 = quiz2(3, "De quelle couleur est la peau de l'ours polaire ?", ["Blanche", "Rose", "Noire"], 2, [
    "Dernière question ! De quelle couleur est la peau de l'ours polaire ? Blanche, rose, ou noire ?",
    "Noire ! Elle se cache sous sa fourrure, et elle l'aide à garder la chaleur.",
])


def outro_fx(F, S, t):
    snow(F, t, 30, 21)


s_out = outro2([
    "Bravo, petit explorateur ! Tu connais maintenant les secrets des pays de la glace.",
    "Ce soir, quand tu te glisseras sous ta couette, pense à Polo et à sa couche de graisse bien chaude !",
    "Flocon, Polo, Frimousse, Bigoudi, Pingo, Duvet et Bleuette te disent : à très vite sur MiniWonder !",
], lambda: bg_antarctic(1), parade=[(lambda b: flocon(b), 0.5), (lambda b: manchot(b), 0.42),
                                     (lambda b: poussin(b), 0.6)], extras=outro_fx)

SCENES = [s_intro, d1, t1, d2, d3, d4, t2, t3, d5, d6, t4, d7, d8, d9, q1, q2, q3, s_out]

STYLE = 2  # len(published.videos) % 4 = 10 % 4
NAME = "MiniWonder_11_Animaux_des_poles"
OUT = "/home/claude/mw/out/banquise"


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
