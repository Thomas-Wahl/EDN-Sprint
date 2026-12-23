"""Ajoute des questions à la banque à partir d'un fichier texte (mode d'emploi : tools/ATELIER.md).

Une question par ligne, 13 champs séparés par « | » :

    objectif | case | étiquette | difficulté | énoncé | réponse | piège / piège / piège |
    signe ; signe | discriminant | correction | reformulation A | reformulation B | rechange / rechange / rechange

Un 14e champ facultatif donne la source exacte : « Libellé, année @ https://… ». Sans lui, la question
reprend la source la plus fréquente de son objectif.

Usage, depuis le dossier du jeu :
    python3 -B tools/ajouter.py nouvelles.txt             contrôle seul, n'écrit rien
    python3 -B tools/ajouter.py nouvelles.txt --ecrire    ajoute les cartes, puis reconstruit le jeu
"""

import json
import re
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_content import lire_relations  # noqa: E402
from build_variantes import cle  # noqa: E402
from gabarits import mots_max, valide  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
MODULES = RACINE / "tools/revisions"
DECLINAISONS = RACINE / "tools/variantes"
PREFIXE = "v71"  # les identifiants v69-… et v70-… sont pris ; en changer à chaque grande série
MOTS_ENONCE, MOTS_REPONSE = 15, 6

CASES = {
    "M": "maladies", "E": "etiologies", "C": "complications", "S": "signes", "R": "scores",
    "B": "biologie", "I": "imagerie", "T": "medicaments", "P": "prises-en-charge", "G": "germes",
    "U": "seuils", "K": "mecanismes", "H": "sante-publique", "L": "methodologie",
}  # fmt: skip
CHAMPS = (
    "objectif", "case", "etiquette", "difficulte", "enonce", "reponse", "pieges",
    "signes", "discriminant", "correction", "a", "b", "rechanges",
)  # fmt: skip

# Mots trop courants pour rapprocher deux questions.
VIDES = set(
    "dans avec pour sans plus moins quel quelle quels quelles apres avant entre cette leur leurs sont etre comme chez "
    "sous vers tous tout toute toutes meme autre aussi deux trois quatre jours jour heures semaines mois ans fois "
    "environ celui celle quand dont sauf puis donc avoir fait faire sur par une des les".split()
)
# Débuts de mots génériques : les trouver dans l'énoncé et dans la réponse ne donne pas la réponse.
GENERIQUES = set(
    "type terme score maladi syndro artere cause causes medeci test examen signe sante patien enfant matern nerf veine "
    "bilan dosage risque traite surveil muscle germe lesion infect signes produi antibi anti serie forme bloc cancer "
    "tumeur mesure temps duree delai stade grade echogr radio scanne soins".split()
)


def plat(texte):
    texte = unicodedata.normalize("NFD", texte.lower().replace("’", "'").replace("œ", "oe").replace("₂", "2"))
    return "".join(c for c in texte if not unicodedata.combining(c))


def mots(texte):
    """Racines (6 lettres) des mots porteurs de sens, plus les nombres."""
    trouves = re.findall(r"[a-z0-9]+", plat(texte))
    return {m[:6] for m in trouves if (len(m) >= 4 or m.isdigit()) and m not in VIDES}


def lire(fichier):
    """(numéro de ligne, question) ; les « | » des gabarits {a|b} ne séparent pas les champs."""
    for numero, ligne in enumerate(Path(fichier).read_text(encoding="utf-8").splitlines(), 1):
        if not ligne.strip() or ligne.startswith("#"):
            continue
        protegee = re.sub(r"\{[^{}]*\}", lambda m: m.group(0).replace("|", "¦"), ligne)
        champs = [c.strip().replace("¦", "|") for c in protegee.split("|")]
        source = champs.pop() if len(champs) == len(CHAMPS) + 1 else ""
        if len(champs) != len(CHAMPS):
            sys.exit(f"ligne {numero} : {len(champs)} champs au lieu de {len(CHAMPS)}\n{ligne[:120]}")
        question = dict(zip(CHAMPS, champs))
        question["source"] = tuple(s.strip() for s in source.split(" @ ")) if source else None
        for champ in ("pieges", "rechanges"):
            question[champ] = [p.strip() for p in question[champ].split(" / ")]
        question["signes"] = [s.strip() for s in question["signes"].split(" ; ")]
        yield numero, question


def controler(q, objectifs):
    """Erreurs qui empêchent d'écrire la question."""
    erreurs = []
    vides = [c for c in CHAMPS if not q[c] or q[c] == [""]]
    if vides:
        erreurs.append("champ vide : " + ", ".join(vides))
    if q["objectif"] not in objectifs:
        erreurs.append(f"objectif inconnu : {q['objectif']}")
    if q["source"] and (len(q["source"]) != 2 or not q["source"][1].startswith("https://")):
        erreurs.append("source : écrire « Libellé, année @ https://… »")
    if q["case"] not in CASES:
        erreurs.append(f"case inconnue : {q['case']}")
    if not (q["difficulte"].isdigit() and 1 <= int(q["difficulte"]) <= 12):
        erreurs.append(f"difficulté : {q['difficulte']}")
    for champ in ("enonce", "a", "b"):
        if not valide(q[champ]):
            erreurs.append(f"gabarit mal formé : {q[champ]}")
        elif mots_max(q[champ]) > MOTS_ENONCE:
            erreurs.append(f"{mots_max(q[champ])} mots : {q[champ]}")
        if not q[champ].endswith("?"):
            erreurs.append(f"pas de point d'interrogation : {q[champ]}")
    if len({plat(q[c]) for c in ("enonce", "a", "b")}) < 3:
        erreurs.append("reformulation identique à l'énoncé")
    if len(q["reponse"].split()) > MOTS_REPONSE:
        erreurs.append(f"réponse trop longue : {q['reponse']}")
    if len(q["pieges"]) != 3 or len(q["rechanges"]) != 3:
        erreurs.append("il faut 3 pièges et 3 rechanges")
    options = [plat(o) for o in [q["reponse"], *q["pieges"], *q["rechanges"]]]
    # build_variantes compare les rechanges sans les exposants : « 10³ » et « 10⁴ » y sont le même texte.
    deja = {cle(o) for o in [q["reponse"], *q["pieges"]]}
    if len(set(options)) < len(options) or any(cle(r) in deja for r in q["rechanges"]):
        erreurs.append("option en double")
    if len(q["signes"]) < 2:
        erreurs.append("il faut au moins 2 signes, séparés par « ; »")

    # Un mot de la réponse absent des pièges désigne la bonne case s'il figure dans l'énoncé ou les indices.
    propres = mots(q["reponse"]) - GENERIQUES
    for piege in q["pieges"]:
        propres -= mots(piege)
    for texte in (q["enonce"], q["a"], q["b"], q["discriminant"], *q["signes"]):
        if mots(texte) & propres:
            erreurs.append(f"donne la réponse : {texte}")
    return erreurs


def reponse_de(carte):
    options = (carte.get("input") or {}).get("options") or []
    return next((o["label"] for o in options if o["correct"]), None) or carte["answers"][0]


class Voisines:
    """Questions déjà écrites, retrouvées par leurs mots communs."""

    def __init__(self, banque):
        self.fiches, self.index = [], defaultdict(list)
        for carte in banque:
            self.ajouter(carte["id"], carte["opening"]["context"], carte["opening"]["label"], reponse_de(carte))

    def ajouter(self, ident, enonce, etiquette, reponse):
        fiche = (ident, enonce, reponse, mots(enonce), mots(etiquette), mots(reponse))
        for mot in fiche[3] | fiche[5]:
            self.index[mot].append(len(self.fiches))
        self.fiches.append(fiche)

    def proche(self, q):
        """(score, identifiant, énoncé, réponse) de la question la plus proche ; 1,5 ou plus : même question."""
        enonce, reponse = mots(q["enonce"]), mots(q["reponse"])
        contexte = enonce | mots(q["etiquette"])
        communs = Counter(n for mot in enonce | reponse for n in self.index[mot])
        meilleure = None
        for n, combien in communs.items():
            ident, texte, rep, enonce2, etiquette2, reponse2 = self.fiches[n]
            if combien < 2:
                continue
            if reponse and reponse2:
                meme = len(reponse & reponse2) / len(reponse | reponse2) >= 0.5
            else:
                meme = plat(q["reponse"]) == plat(rep)
            commun = len(enonce & enonce2) / max(1, len(enonce | enonce2))
            couvert = len(enonce & (enonce2 | etiquette2)) / max(1, len(enonce))
            assez = commun >= 0.3 or (couvert >= 0.34 and len(contexte & (enonce2 | etiquette2)) >= 2)
            if commun >= 0.7 or (meme and assez):
                score = round(commun + meme, 2)
                if not meilleure or score > meilleure[0]:
                    meilleure = (score, ident, texte, rep)
        return meilleure


def texte_python(valeur):
    return json.dumps(valeur, ensure_ascii=False)


def carte_python(ident, q, source):
    """Appel C(Carte(…)) tel qu'il s'écrit dans un module."""
    objectif = q["objectif"] if not q["objectif"].startswith("lca") else "jo2023-" + q["objectif"]
    options = ", ".join(map(texte_python, ["+" + q["reponse"], *q["pieges"]]))
    return (
        f"C(Carte({texte_python(ident)}, {texte_python(objectif)}, {texte_python(CASES[q['case']])}, "
        f"{texte_python(q['etiquette'])}, \"unique\", {q['difficulte']},\n"
        f"    {texte_python(q['enonce'])},\n"
        f"    [{texte_python(q['reponse'])}],\n"
        f"    [{', '.join(map(texte_python, q['signes']))}],\n"
        f"    {texte_python(q['discriminant'])},\n"
        f"    {texte_python(q['correction'])},\n"
        f"    ({texte_python(source[0])}, {texte_python(source[1])}), saisie=unique({options})))\n"
    )


def declinaison(ident, q):
    """Bloc lu par tools/build_variantes.py."""
    return (
        f"\n@ r61-{ident}\n= {q['enonce']} ⇒ {q['reponse']}\n~ {q['a']}\n~ {q['b']}\n"
        f"- {' / '.join(q['rechanges'])}\n"
    )


def ecrire(questions, banque):
    sources, sources_item, numeros = defaultdict(Counter), defaultdict(Counter), Counter()
    for carte in banque:
        objectif = carte["objective"].removeprefix("jo2023-")
        sources[objectif][tuple(carte["source"])] += 1
        sources_item[objectif.split("-")[0]][tuple(carte["source"])] += 1
        trouve = re.match(rf"r61-{PREFIXE}-(\w+)-(\d+)$", carte["id"])
        if trouve:
            numeros[trouve[1]] = max(numeros[trouve[1]], int(trouve[2]))

    modules, tranches = defaultdict(str), defaultdict(str)
    for q in questions:
        item = q["objectif"].split("-")[0]
        numeros[item] += 1
        ident = f"{PREFIXE}-{item}-{numeros[item]:02d}"
        source = q["source"] or (sources[q["objectif"]] or sources_item[item]).most_common(1)[0][0]
        module, tranche = "itemlca", "lca"
        if item != "lca":
            debut = (int(item) - 1) // 50 * 50 + 1
            module, tranche = f"item{int(item)}", f"{debut:03d}-{debut + 49:03d}"
        modules[module] += carte_python(ident, q, source)
        tranches[tranche] += declinaison(ident, q)

    for module, texte in modules.items():
        chemin = MODULES / f"{module}.py"
        contenu = chemin.read_text(encoding="utf-8").rstrip() + "\n"
        coupe = contenu.index("LOT.combos = ") if module == "itemlca" else len(contenu)
        suite = "\n\n" + contenu[coupe:] if contenu[coupe:] else ""
        chemin.write_text(contenu[:coupe].rstrip() + "\n" + texte + suite, encoding="utf-8")
    for tranche, texte in tranches.items():
        chemin = DECLINAISONS / f"items-{tranche}.txt"
        chemin.write_text(chemin.read_text(encoding="utf-8").rstrip() + "\n" + texte, encoding="utf-8")

    # precisions passe toujours en dernier : il complète des cartes que les modules viennent de recréer.
    for commande in (
        ["tools/revisions/appliquer.py", *sorted(modules), "precisions"],
        ["tools/build_content.py"],
        ["tools/build_variantes.py"],
    ):
        subprocess.run([sys.executable, "-B", *commande], cwd=RACINE, check=True)


def main():
    fichiers = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(fichiers) != 1:
        sys.exit(__doc__)
    referentiel = json.loads((RACINE / "data/referentiel.json").read_text(encoding="utf-8"))
    objectifs = {o["id"].removeprefix("jo2023-") for o in referentiel["objectives"]}
    banque = lire_relations(RACINE / "data")["concepts"]
    voisines = Voisines(banque)

    questions, refusees, a_relire, plus_longues = [], 0, 0, 0
    for numero, q in lire(fichiers[0]):
        erreurs = controler(q, objectifs)
        proche = voisines.proche(q)
        if proche and proche[0] >= 1.5:
            erreurs.append(f"déjà posée ({proche[1]}) : {proche[2]} ⇒ {proche[3]}")
        elif proche:
            a_relire += 1
            print(f"ligne {numero}, à relire : {q['enonce']} ⇒ {q['reponse']}\n    proche de {proche[1]} : {proche[2]} ⇒ {proche[3]}")
        if erreurs:
            refusees += 1
            print(f"ligne {numero}, REFUSÉE : {q['enonce']}")
            print("\n".join("    " + e for e in erreurs))
        voisines.ajouter(f"ligne {numero}", q["enonce"], q["etiquette"], q["reponse"])
        plus_longues += len(q["reponse"]) > max(map(len, q["pieges"]))
        questions.append(q)

    print(
        f"{len(questions)} questions lues, {refusees} refusées, {a_relire} à relire ; "
        f"bonne réponse la plus longue dans {plus_longues} (le hasard donne 1 sur 4)"
    )
    if "--ecrire" not in sys.argv:
        return
    if refusees:
        sys.exit("Rien n'est écrit : corriger ou retirer les questions refusées.")
    ecrire(questions, banque)


if __name__ == "__main__":
    main()
