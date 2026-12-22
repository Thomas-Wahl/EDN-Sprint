"""Gabarits d'énoncé des mini-cas (même syntaxe que fillTemplate dans src/questions.js).

« {a|b|c} » : le jeu tire une des formulations à chaque affichage.
« {55-75} » : un entier tiré dans la plage ; « {7,05-7,20} » : un décimal
au même nombre de décimales. Les accolades s'emboîtent :
« {Jeune femme|Femme de {19-34} ans} sous pilule ».

Les détails qui ne décident pas de la réponse (âge, sexe, valeurs non
décisives) changent ainsi d'un affichage à l'autre ; les seuils qui sont
eux-mêmes la notion restent du bon côté dans toute la plage.
"""

import random
import re

GROUPE = re.compile(r"\{([^{}]*)\}")
PLAGE = re.compile(r"^(\d+(?:,\d+)?)-(\d+(?:,\d+)?)$")
MOT = re.compile(r"[\w’'-]+")


def _bornes(corps):
    m = PLAGE.match(corps)
    if not m:
        return None
    dec = max(len((v.split(",") + [""])[1]) for v in m.groups())
    bas, haut = (round(float(v.replace(",", ".")) * 10**dec) for v in m.groups())
    assert bas <= haut, corps
    return bas, haut, dec


def _nombre(n, dec):
    return ("%.*f" % (dec, n / 10**dec)).replace(".", ",")


def tirer(texte, rnd=random):
    """Une formulation tirée au hasard, comme le jeu."""
    while "{" in texte:
        def un(m):
            b = _bornes(m.group(1))
            if b:
                return _nombre(rnd.randint(b[0], b[1]), b[2])
            return rnd.choice(m.group(1).split("|"))
        texte = GROUPE.sub(un, texte, count=1)
    return texte


def neutre(texte):
    """Première formulation, plages écrites « a–b » (listes, tableaux)."""
    while "{" in texte:
        def un(m):
            b = _bornes(m.group(1))
            if b:
                return _nombre(b[0], b[2]) + "–" + _nombre(b[1], b[2])
            return m.group(1).split("|")[0]
        texte = GROUPE.sub(un, texte, count=1)
    return texte


def variantes(texte, limite=512):
    """Toutes les formulations, chaque plage prise à ses deux bornes."""
    m = GROUPE.search(texte)
    if not m:
        return [texte]
    b = _bornes(m.group(1))
    choix = [_nombre(b[0], b[2]), _nombre(b[1], b[2])] if b else m.group(1).split("|")
    out = []
    for c in dict.fromkeys(choix):
        out += variantes(texte[: m.start()] + c + texte[m.end():], limite)
        if len(out) >= limite:
            break
    return list(dict.fromkeys(out))[:limite]


def mots_max(texte):
    """Nombre de mots de la formulation la plus longue."""
    return max(len(MOT.findall(v)) for v in variantes(texte))


def a_plat(texte):
    """Toutes les formulations mises bout à bout (contrôle des fuites)."""
    return re.sub(r"[{}|]", " ", texte)


def valide(texte):
    """Accolades équilibrées et plages croissantes."""
    pile = 0
    for ch in texte:
        pile += (ch == "{") - (ch == "}")
        if pile < 0:
            return False
    if pile:
        return False
    try:
        neutre(texte)
    except AssertionError:
        return False
    return True
