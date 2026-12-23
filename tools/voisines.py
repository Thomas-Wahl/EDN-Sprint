"""Repère les cartes sans voisine, puis contrôle les questions écrites pour leur en donner une.

    python3 -B tools/voisines.py liste 0 200       cartes sans voisine, les plus tirées d'abord, par objectif
    python3 -B tools/voisines.py nouvelles.txt     parenté de chaque question d'un lot (format de ajouter.py)

À l'échéance d'une révision, le jeu pose de préférence une voisine : une autre carte du même
objectif, de parenté ≥ 0,4 (relayFor et kinship dans src/selection.js, recopiés ici). Sans voisine,
la même carte revient. Une bonne voisine a la même réponse, ou presque, sous un autre angle.
La parenté ne compte que les mots de plus de 3 lettres et les nombres : « HTA » ou « Non » n'en créent pas.
"""

import json
import math
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_variantes as bv  # noqa: E402
from decliner import FACILITE  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
SEUIL = 0.4
PART_LCA = 0.06  # LCA_SHARE dans src/selection.js
VIDES = set(
    "chez dans pour avec sans sont quel quelle quels quelles vrai faux plus chaque associer associe classer classe "
    "ordonner ordonne ranger range entre leur leurs cette".split()
)


def cle(texte):
    """labelKey de src/questions.js."""
    plat = "".join(c for c in unicodedata.normalize("NFD", texte) if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", " ", plat)


def mots(textes):
    trouves = [m for t in textes for m in cle(str(t)).split() if len(m) > 3 or re.search(r"\d", m)]
    return {re.sub(r"(ques|que|es|e|s|x)$", "", m) for m in trouves if m not in VIDES}


def bonnes(carte):
    entree = carte.get("input") or {}
    if entree.get("options"):
        return [o["label"] for o in entree["options"] if o.get("correct")]
    if entree.get("pairs"):
        return [mot for paire in entree["pairs"] for mot in paire]
    if entree.get("steps"):
        return entree["steps"]
    if entree.get("statements"):
        return [s[0] for s in entree["statements"]]
    if entree.get("items"):
        return [x[0] for x in entree["items"]] + entree["columns"]
    return carte["answers"][:1]


class Banque:
    def __init__(self):
        self.cartes = bv.cartes()
        self.objectifs = defaultdict(list)
        self.mots = {}
        compte = Counter()
        for i, c in self.cartes.items():
            self.objectifs[c["objective"]].append(i)
            self.mots[i] = self.sacs(bonnes(c), (c.get("opening") or {}).get("context") or "")
            compte.update(self.mots[i][1])
        self.rarete = {m: math.log(len(self.cartes) / k) ** 2 for m, k in compte.items()}

    @staticmethod
    def sacs(reponses, enonce):
        reponse = mots(reponses)
        return reponse, reponse | mots([enonce])

    def cosinus(self, a, b):
        maximum = math.log(len(self.cartes)) ** 2
        poids = lambda sac: sum(self.rarete.get(m, maximum) for m in sac)  # noqa: E731
        norme = math.sqrt(poids(a) * poids(b))
        return poids(a & b) / norme if norme else 0

    def parente(self, a, b):
        return 0.6 * self.cosinus(a[0], b[0]) + 0.4 * self.cosinus(a[1], b[1])

    def seules(self):
        """Cartes sans voisine, les plus tirées d'abord."""
        poids = json.loads((RACINE / "data/modele.json").read_text(encoding="utf-8"))["objectives"]
        reste = [
            i for liste in self.objectifs.values() for i in liste
            if all(self.parente(self.mots[i], self.mots[j]) < SEUIL for j in liste if j != i)
        ]

        lca = sum(p for o, p in poids.items() if "lca" in o)
        echelle = PART_LCA / (1 - PART_LCA) * (sum(poids.values()) - lca) / lca

        def tirage(i):
            carte = self.cartes[i]
            objectif = carte["objective"]
            part = poids.get(objectif, 0) / len(self.objectifs[objectif]) * (echelle if "lca" in objectif else 1)
            return part * FACILITE.get(carte.get("difficulty", 3), 0.4)

        return sorted(reste, key=lambda i: (-tirage(i), i))


def lister(debut, fin):
    banque = Banque()
    seules = banque.seules()
    print(len(seules), "cartes sans voisine sur", len(banque.cartes))
    groupes = defaultdict(list)
    for i in seules[debut:fin]:
        groupes[banque.cartes[i]["objective"]].append(i)
    for objectif, liste in groupes.items():
        print("##", objectif.removeprefix("jo2023-"))
        for i in liste:
            carte = banque.cartes[i]
            print(carte["opening"]["context"], "⇒", " ; ".join(map(str, bonnes(carte)))[:110])


def controler(fichier):
    banque = Banque()
    seules, servies, faibles, total = set(banque.seules()), set(), 0, 0
    for ligne in Path(fichier).read_text(encoding="utf-8").splitlines():
        champs = ligne.split("|")
        if len(champs) < 13:
            continue
        total += 1
        nouvelle = banque.sacs([champs[5]], champs[4])
        notes = sorted(
            ((banque.parente(nouvelle, banque.mots[i]), i) for i in banque.objectifs["jo2023-" + champs[0]]), reverse=True
        )
        servies |= {i for note, i in notes if note >= SEUIL} & seules
        if not notes or notes[0][0] < SEUIL:
            faibles += 1
            note, proche = notes[0] if notes else (0, None)
            print(f"{note:.2f} {champs[0]} {champs[4]} ⇒ {champs[5]}")
            if proche:
                print("     au plus près :", banque.cartes[proche]["opening"]["context"])
    print(total, "questions,", faibles, "sans parenté suffisante ;", len(servies), "cartes seules reçoivent une voisine")


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "liste":
        lister(int(sys.argv[2]), int(sys.argv[3]))
    elif len(sys.argv) == 2 and Path(sys.argv[1]).is_file():
        controler(sys.argv[1])
    else:
        sys.exit(__doc__)
