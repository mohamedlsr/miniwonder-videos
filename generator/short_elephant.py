"""Short 03 (3-faits) : l'éléphant. Ella l'éléphante (personnage de la vidéo savane) dit elle-même ses 3 faits."""
import os
os.environ["MW_VERTICAL"] = "1"
import math
from kit_short import *
import art

STYLE = 2  # len(published.shorts) % 4

BG0 = lambda: bg_savanna(0, False)
BG1 = lambda: bg_savanna(1, False)


def sky(F, S, t):
    sun2(F, S, t, 560, 340, 170)
    drift_clouds(F, t, 2, 200, seed=5 + S.idx, scale=0.55)
    birds(F, S, t, 600)


def hot(F, S, t):
    # grand soleil chaud pour la scène des oreilles
    sun2(F, S, t, 600, 360, 230)
    drift_clouds(F, t, 1, 190, seed=2, scale=0.5)


def ella(x=W / 2, y=1260, sc=1.4, flip=False, enter=None):
    c = dict(fn=lambda b, m: art.elephant(b, m), x=x, y=y, sc=sc, flip=flip, voice="doux",
             name="Ella l'éléphante", tag="#845ef7")
    if enter:
        c["enter"] = enter
    return {"elephant": c}


V = dict(chips_x=W / 2, chips_y0=1450, mini_pos=(W - 150, H - 150))

SCENES = [
    talk2("3 FAITS SUR MOI !", [
        ("mini", "Salut, c'est Mini ! Voici Ella l'éléphante et ses trois faits incroyables !"),
        ("elephant", "Coucou ! C'est parti !"),
    ], BG0, ella(enter=("c1", -500, 1.4)), extras=sky, lab_bg="#845ef7", **V),
    talk2("1 · UNE GÉANTE", [
        ("mini", "Un : Ella, tu es grande comment ?"),
        ("elephant", "Nous, les éléphants d'Afrique, sommes les plus gros animaux de la terre ferme : "
                     "jusqu'à six tonnes !"),
    ], BG1, ella(), extras=sky, lab_bg="#ff922b", chip_items=[(1, "Jusqu'à 6 tonnes !", "#ff922b")], **V),
    talk2("2 · MA TROMPE", [
        ("mini", "Deux : à quoi sert ta longue trompe ?"),
        ("elephant", "À boire ! Elle garde jusqu'à cinq litres et demi d'eau, puis je la vide dans ma bouche. Glou glou !"),
    ], BG0, ella(flip=True), extras=sky, lab_bg="#1c7ed6", chip_items=[(1, "5,5 litres d'eau !", "#1c7ed6")], **V),
    talk2("3 · MES OREILLES", [
        ("mini", "Trois : pourquoi tes oreilles sont si grandes ?"),
        ("elephant", "Ce sont mes éventails ! Quand j'ai chaud, je les agite pour me rafraîchir."),
    ], BG1, ella(), extras=hot, lab_bg="#20a4a4", chip_items=[(1, "Des oreilles éventails !", "#20a4a4")], **V),
    short_quiz("Avec quoi l'éléphant se rafraîchit-il ?", ["Ses oreilles", "Sa queue", "Ses pieds"], 0, [
        "Petit quiz ! Avec quoi l'éléphant se rafraîchit-il ?",
        "Ses oreilles !"]),
    talk2("BRAVO !", [
        ("mini", "Bravo ! Retrouve Ella dans notre vidéo sur les animaux de la savane !"),
        ("elephant", "À bientôt !"),
    ], BG0, ella(), extras=sky, lab_bg="#e8590c", last=True, **V),
]

if __name__ == "__main__":
    render_short("MiniWonder_Short_03_Elephant", SCENES, "/home/claude/mw/out/short03", STYLE)
