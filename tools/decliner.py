"""Écrit des déclinaisons en série : liste des cartes sans bloc, puis lignes courtes → tools/variantes/.

    python3 -B tools/decliner.py liste vraifaux 0 100     cartes sans déclinaison, les plus tirées d'abord
    python3 -B tools/decliner.py lignes.txt               contrôle sans rien écrire
    python3 -B tools/decliner.py lignes.txt --ecrire      ajoute les blocs, puis lancer build_variantes.py

Une ligne par carte, champs séparés par « | » (espace avant et après) :

    identifiant | reformulation | reformulation | + vrai ⇄ faux | x faux ⇄ vrai | - piège / piège | & gauche → droite

L'identifiant s'écrit sans « r61- ». « :VF » en fin de reformulation vaut « : vrai ou faux ? ».
Les signes + x - & sont ceux de build_variantes.py ; le témoin « = » est posé tout seul.
Dans la liste, ✗ marque une affirmation fausse et = la bonne réponse d'un choix unique.
"""

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_variantes as bv  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
MODES = {
    "vraifaux": "truefalse", "unique": "single", "multiple": "multi", "paires": "match", "tri": "sort",
    "ordre": "order", "saisie": "text", "curseur": "range", "intervalle": "interval",
}
AFFIRMATION_MAX = 14
# Les cartes faciles reviennent bien plus souvent : le jeu les tire chez tous les débutants.
FACILITE = {1: 2.2, 2: 1.7, 3: 1.0, 4: 0.7, 5: 0.5}


def court(identifiant):
    return identifiant.removeprefix("r61-")


def saisie(carte):
    return carte.get("input") or {"mode": "text"}


def contenu(carte):
    entree = saisie(carte)
    mode = entree["mode"]
    if mode == "truefalse":
        return " ; ".join(("" if vrai else "✗") + texte for texte, vrai, *_ in entree["statements"])
    if mode in ("single", "multi"):
        return " / ".join(("=" if o["correct"] else "") + o["label"] for o in entree["options"])
    if mode == "match":
        return " ; ".join("→".join(paire) for paire in entree["pairs"])
    return " ; ".join(carte["answers"][:1] + entree.get("steps", []) + [texte for texte, _ in entree.get("items", [])])


def lister(mode, debut, fin):
    poids = json.loads((RACINE / "data/modele.json").read_text(encoding="utf-8"))["objectives"]
    banque = bv.cartes()
    par_objectif = Counter(carte["objective"] for carte in banque.values())
    faits = {bloc["id"] for bloc in bv.blocs()}
    reste = [(i, c) for i, c in banque.items() if i not in faits and saisie(c)["mode"] == MODES[mode]]
    reste.sort(
        key=lambda paire: (
            -poids.get(paire[1]["objective"], 0)
            / par_objectif[paire[1]["objective"]]
            * FACILITE.get(paire[1].get("difficulty", 3), 0.4),
            paire[0],
        )
    )
    print(len(reste), "cartes sans déclinaison dans ce format")
    for identifiant, carte in reste[debut:fin]:
        print(court(identifiant), "|", carte["opening"]["context"], "|", contenu(carte))


def fichier(carte):
    if "lca" in carte["objective"]:
        return "items-lca.txt"
    item = int(re.search(r"-(\d{3})-", carte["objective"]).group(1))
    debut = (item - 1) // 50 * 50 + 1
    return f"items-{debut:03d}-{debut + 49:03d}.txt"


def controler(champs, carte, enonces):
    """Lignes (signe, texte) du bloc et erreurs."""
    lignes = [("=", bv.temoin(carte))]
    for champ in champs:
        if champ[:2] in ("+ ", "x ", "- ", "& "):
            lignes.append((champ[0], champ[2:].strip()))
        else:
            lignes.append(("~", re.sub(r"\s*:VF$", " : vrai ou faux ?", champ)))
    donnees, erreurs = bv.controler({"lignes": lignes}, carte)
    presentes = {bv.cle(texte) for texte, *_ in saisie(carte).get("statements", [])}
    for texte, _, *inverse in donnees.get("a", []):
        if not inverse:
            erreurs.append(f"version inverse absente : {texte}")
        for version in [texte, *inverse]:
            if bv.cle(version) in presentes:
                erreurs.append(f"affirmation déjà présente : {version}")
            if len(version.split()) > AFFIRMATION_MAX:
                erreurs.append(f"affirmation trop longue : {version}")
    reformulations = donnees.get("e", [])
    erreurs += [f"énoncé d’une autre carte : {texte}" for texte in reformulations if bv.cle(texte) in enonces]
    if len(reformulations) < 2:
        erreurs.append("moins de deux reformulations")
    return lignes, erreurs


def ajouter(chemin, ecrire):
    banque = bv.cartes()
    faits = {bloc["id"] for bloc in bv.blocs()}
    enonces = {bv.cle(carte["opening"]["context"]) for carte in banque.values()}
    sortie, refus = defaultdict(list), 0
    for ligne in Path(chemin).read_text(encoding="utf-8").splitlines():
        if not ligne.strip() or ligne.startswith("#"):
            continue
        nom, *champs = [champ.strip() for champ in ligne.split(" | ")]
        identifiant = next((i for i in ("r61-" + nom, nom) if i in banque), None)
        if not identifiant or identifiant in faits:
            erreurs = ["carte inconnue" if not identifiant else "carte déjà déclinée"]
        else:
            lignes, erreurs = controler(champs, banque[identifiant], enonces)
        if erreurs:
            refus += 1
            print("REFUSÉE", nom, ":", " ; ".join(erreurs))
            continue
        faits.add(identifiant)
        sortie[fichier(banque[identifiant])].append(
            "\n".join([f"@ {identifiant}"] + [f"{signe} {texte}" for signe, texte in lignes])
        )
    print(sum(map(len, sortie.values())), "blocs valides,", refus, "refusés")
    if ecrire:
        for nom, blocs in sortie.items():
            cible = RACINE / "tools/variantes" / nom
            ancien = cible.read_text(encoding="utf-8").rstrip("\n")
            cible.write_text(ancien + "\n\n" + "\n\n".join(blocs) + "\n", encoding="utf-8")
        print("Écrit. Lancer maintenant : python3 -B tools/build_variantes.py")


def main():
    if len(sys.argv) >= 5 and sys.argv[1] == "liste" and sys.argv[2] in MODES:
        lister(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif len(sys.argv) >= 2 and Path(sys.argv[1]).is_file():
        ajouter(sys.argv[1], "--ecrire" in sys.argv)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
