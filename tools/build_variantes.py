"""Assemble les déclinaisons des cartes : tools/variantes/item*.txt → data/offline-variantes.js.

Une carte garde son contenu (relations.json) ; ses déclinaisons vivent à part pour
que src/formes.js ne la présente presque jamais deux fois à l'identique. Un bloc :

    @ identifiant de la carte (son « history »)
    = énoncé d'origine ⇒ bonne réponse       (témoin : bloc ignoré si la carte a changé)
    ~ reformulation de l'énoncé              (15 mots au plus, gabarits {a|b} {20-40} admis)
    - piège de rechange / autre piège        (QRU seulement)
    + affirmation vraie ⇄ sa version fausse  (vrai/faux ; la version inverse est facultative)
    x affirmation fausse ⇄ sa version vraie
    & gauche → droite                        (appariement)

Usage : python3 -B tools/build_variantes.py
"""

import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_content import lire_banque_jeu  # noqa: E402
from gabarits import mots_max, valide  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
MOTS_MAX = 15


def cle(texte):
    plat = unicodedata.normalize("NFD", texte)
    plat = "".join(c for c in plat if not unicodedata.combining(c)).lower().replace("œ", "oe")
    return " ".join(re.sub(r"[^a-z0-9<>≥≤%+-]+", " ", plat).split())


def cartes():
    return {carte.get("history", carte["id"]): carte for carte in lire_banque_jeu(RACINE / "data")}


def bonnes(carte):
    options = (carte.get("input") or {}).get("options") or []
    return [o["label"] for o in options if o["correct"]] or carte["answers"][:1]


def temoin(carte):
    return f"{carte['opening']['context']} ⇒ {' ; '.join(bonnes(carte))}"


def blocs():
    for fichier in sorted((RACINE / "tools/variantes").glob("item*.txt")):
        bloc = None
        for numero, ligne in enumerate(fichier.read_text(encoding="utf-8").splitlines(), 1):
            ligne = ligne.rstrip()
            if not ligne or ligne.startswith("#"):
                continue
            signe, texte = ligne[0], ligne[2:].strip()
            if signe == "@":
                if bloc:
                    yield bloc
                bloc = {"ou": f"{fichier.name}:{numero}", "id": texte, "lignes": []}
            else:
                bloc["lignes"].append((signe, texte))
        if bloc:
            yield bloc


def controler(bloc, carte):
    """Données de la carte pour le jeu, ou les erreurs du bloc."""
    mode = (carte.get("input") or {"mode": "text"})["mode"]
    deja = {cle(o["label"]) for o in (carte.get("input") or {}).get("options") or []}
    enonces = {cle(carte["opening"]["context"])}
    sortie, erreurs = {}, []
    for signe, texte in bloc["lignes"]:
        if signe == "~":
            if not valide(texte):
                erreurs.append(f"gabarit mal formé : {texte}")
            elif mots_max(texte) > MOTS_MAX:
                erreurs.append(f"{mots_max(texte)} mots : {texte}")
            elif cle(texte) in enonces:
                erreurs.append(f"reformulation en double : {texte}")
            enonces.add(cle(texte))
            sortie.setdefault("e", []).append(texte)
        elif signe == "-":
            if mode != "single":
                erreurs.append(f"piège sur une carte « {mode} »")
            for piege in texte.split(" / "):
                piege = piege.strip()
                if cle(piege) in deja:
                    erreurs.append(f"piège déjà présent ou juste : {piege}")
                deja.add(cle(piege))
                sortie.setdefault("d", []).append(piege)
        elif signe in "+x":
            if mode != "truefalse":
                erreurs.append(f"affirmation sur une carte « {mode} »")
            affirmation, _, inverse = (p.strip() for p in texte.partition(" ⇄ "))
            entree = [affirmation, signe == "+"] + ([inverse] if inverse else [])
            sortie.setdefault("a", []).append(entree)
        elif signe == "&":
            if mode != "match":
                erreurs.append(f"paire sur une carte « {mode} »")
            gauche, _, droite = (p.strip() for p in texte.partition(" → "))
            sortie.setdefault("p", []).append([gauche, droite])
        elif signe != "=":
            erreurs.append(f"signe inconnu : {signe}")
    return sortie, erreurs


def main():
    banque = cartes()
    sortie, perimes, erreurs = {}, [], []
    for bloc in blocs():
        carte = banque.get(bloc["id"])
        attendu = next((t for s, t in bloc["lignes"] if s == "="), None)
        if not carte or attendu != temoin(carte):
            perimes.append(f"{bloc['ou']} {bloc['id']}")
            continue
        if bloc["id"] in sortie:
            erreurs.append(f"{bloc['ou']} : carte en double")
        donnees, soucis = controler(bloc, carte)
        erreurs += [f"{bloc['ou']} : {s}" for s in soucis]
        sortie[bloc["id"]] = donnees
    for ligne in perimes:
        print("PÉRIMÉ (carte modifiée ou retirée), ignoré :", ligne)
    if erreurs:
        print("\n".join(erreurs))
        sys.exit(f"{len(erreurs)} erreurs, rien n'est écrit")
    corps = ",\n".join(
        json.dumps(k, ensure_ascii=False) + ":" + json.dumps(v, ensure_ascii=False, separators=(",", ":"))
        for k, v in sorted(sortie.items())
    )
    cible = RACINE / "data/offline-variantes.js"
    cible.write_text(
        "// Produit par tools/build_variantes.py à partir de tools/variantes/*.txt.\n"
        "const ednVariantes={\n" + corps + "\n};\n",
        encoding="utf-8",
    )
    somme = {c: sum(len(v.get(c, [])) for v in sortie.values()) for c in "edap"}
    print(
        f"{len(sortie)} cartes déclinées : {somme['e']} reformulations, {somme['d']} pièges, "
        f"{somme['a']} affirmations, {somme['p']} paires ; {cible.stat().st_size / 1e6:.2f} Mo ; {len(perimes)} périmés"
    )


if __name__ == "__main__":
    main()
