"""Écrit des déclinaisons en série : liste des cartes sans bloc, puis lignes courtes → tools/variantes/.

    python3 -B tools/decliner.py liste vraifaux 0 100     cartes sans déclinaison, les plus tirées d'abord
    python3 -B tools/decliner.py liste saisie 0 100 3     cartes d'au plus 3 reformulations, déjà écrites comprises
    python3 -B tools/decliner.py lignes.txt               contrôle sans rien écrire
    python3 -B tools/decliner.py lignes.txt --ecrire      ajoute les blocs, puis lancer build_variantes.py

Une ligne par carte, champs séparés par « | » (espace avant et après) :

    identifiant | reformulation | reformulation | + vrai ⇄ faux | x faux ⇄ vrai | - piège / piège | & gauche → droite

L'identifiant s'écrit sans « r61- ». « :VF » en fin de reformulation vaut « : vrai ou faux ? ».
Une carte déjà déclinée garde son bloc : les champs de la ligne s'y ajoutent.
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


def reformulations(bloc):
    return [texte for signe, texte in (bloc or {"lignes": []})["lignes"] if signe == "~"]


def lister(mode, debut, fin, maximum=0):
    poids = json.loads((RACINE / "data/modele.json").read_text(encoding="utf-8"))["objectives"]
    banque = bv.cartes()
    par_objectif = Counter(carte["objective"] for carte in banque.values())
    faits = {bloc["id"]: bloc for bloc in bv.blocs()}
    reste = [
        (i, c) for i, c in banque.items()
        if saisie(c)["mode"] == MODES[mode]
        and (i not in faits or (maximum and len(reformulations(faits[i])) <= maximum))
    ]
    reste.sort(
        key=lambda paire: (
            -poids.get(paire[1]["objective"], 0)
            / par_objectif[paire[1]["objective"]]
            * FACILITE.get(paire[1].get("difficulty", 3), 0.4)
            / (1 + len(reformulations(faits.get(paire[0])))),
            paire[0],
        )
    )
    print(len(reste), "cartes", f"d’au plus {maximum} reformulations" if maximum else "sans déclinaison", "dans ce format")
    for identifiant, carte in reste[debut:fin]:
        enonces = [carte["opening"]["context"], *reformulations(faits.get(identifiant))]
        print(court(identifiant), "|", " ~ ".join(enonces), "|", contenu(carte))


def fichier(carte):
    if "lca" in carte["objective"]:
        return "items-lca.txt"
    item = int(re.search(r"-(\d{3})-", carte["objective"]).group(1))
    debut = (item - 1) // 50 * 50 + 1
    return f"items-{debut:03d}-{debut + 49:03d}.txt"


def controler(champs, carte, enonces, anciennes=()):
    """Lignes (signe, texte) du bloc, les anciennes d'abord, et erreurs."""
    lignes = list(anciennes) or [("=", bv.temoin(carte))]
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
    textes = donnees.get("e", [])
    erreurs += [f"énoncé d’une autre carte : {texte}" for texte in textes if bv.cle(texte) in enonces]
    if len(textes) < 2:
        erreurs.append("moins de deux reformulations")
    return lignes, erreurs


def completer(cible, blocs):
    """Remplace dans un fichier les blocs donnés (identifiant → lignes) ; le reste ne bouge pas."""
    morceaux = cible.read_text(encoding="utf-8").split("\n\n")
    for rang, morceau in enumerate(morceaux):
        entete = re.search(r"^@ (\S+)$", morceau, re.M)
        if entete and entete[1] in blocs:
            avant = morceau[: entete.start()]
            lignes = "\n".join(f"{signe} {texte}" for signe, texte in blocs.pop(entete[1]))
            morceaux[rang] = f"{avant}{entete[0]}\n{lignes}" + ("\n" if morceau.endswith("\n") else "")
    if blocs:
        sys.exit(f"{cible.name} : blocs introuvables {sorted(blocs)}")
    cible.write_text("\n\n".join(morceaux), encoding="utf-8")


def ajouter(chemin, ecrire):
    banque = bv.cartes()
    faits = {bloc["id"]: bloc for bloc in bv.blocs()}
    enonces = {bv.cle(carte["opening"]["context"]) for carte in banque.values()}
    sortie, complements, refus = defaultdict(list), defaultdict(dict), 0
    for ligne in Path(chemin).read_text(encoding="utf-8").splitlines():
        if not ligne.strip() or ligne.startswith("#"):
            continue
        nom, *champs = [champ.strip() for champ in ligne.split(" | ")]
        identifiant = next((i for i in ("r61-" + nom, nom) if i in banque), None)
        bloc = faits.get(identifiant)
        if not identifiant or (bloc and not bloc.get("ou")):
            erreurs = ["carte inconnue" if not identifiant else "carte écrite deux fois dans ce fichier"]
        else:
            anciennes = bloc["lignes"] if bloc else []
            lignes, erreurs = controler(champs, banque[identifiant], enonces, anciennes)
        if erreurs:
            refus += 1
            print("REFUSÉE", nom, ":", " ; ".join(erreurs))
            continue
        faits[identifiant] = {"lignes": lignes}
        if bloc:
            complements[bloc["ou"].split(":")[0]][identifiant] = lignes
            continue
        sortie[fichier(banque[identifiant])].append(
            "\n".join([f"@ {identifiant}"] + [f"{signe} {texte}" for signe, texte in lignes])
        )
    print(
        sum(map(len, sortie.values())), "blocs valides,", sum(map(len, complements.values())), "complétés,", refus, "refusés"
    )
    if ecrire:
        for nom, blocs in complements.items():
            completer(RACINE / "tools/variantes" / nom, blocs)
        for nom, blocs in sortie.items():
            cible = RACINE / "tools/variantes" / nom
            ancien = cible.read_text(encoding="utf-8").rstrip("\n")
            cible.write_text(ancien + "\n\n" + "\n\n".join(blocs) + "\n", encoding="utf-8")
        print("Écrit. Lancer maintenant : python3 -B tools/build_variantes.py")


def main():
    if len(sys.argv) >= 5 and sys.argv[1] == "liste" and sys.argv[2] in MODES:
        lister(sys.argv[2], *map(int, sys.argv[3:6]))
    elif len(sys.argv) >= 2 and Path(sys.argv[1]).is_file():
        ajouter(sys.argv[1], "--ecrire" in sys.argv)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
