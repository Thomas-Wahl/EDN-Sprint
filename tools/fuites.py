"""Détection des fuites de réponse : la réponse (ou son mot distinctif) visible
dans le titre, l'énoncé ou les indices montrés pendant la manche.

- build_content.py appelle titre_neutre() : si le titre (étiquette d'item) donne
  la réponse, il est remplacé par la matière (ex. « Infectiologie »).
- En ligne de commande : python3 -B tools/fuites.py → rapport des fuites
  restantes dans l'énoncé et les indices (à corriger dans les modules).
"""
import re
import unicodedata

MOTS_VIDES = set(
    "le la les l un une des du de d et ou a au aux en dans par pour sur sous avec sans ne pas plus "
    "moins que qui quoi quel quelle quels quelles est sont son sa ses leur leurs ce cet cette ces se s y "
    "il elle on chez entre vers apres avant lors selon tout toute tous toutes tres si non oui comme mais "
    "donc car c qu j n m t".split()
)
# Mots trop généraux pour trahir une réponse à eux seuls.
GENERIQUES = set(
    "patient patiente malade maladie trouble syndrome insuffisance douleur examen traitement risque soin "
    "signe infection atteinte lesion cause facteur premier premiere principal aigu aigue chronique "
    "medical medicale clinique enfant adulte femme homme sujet prise charge type forme stade".split()
)


def norm(s):
    s = unicodedata.normalize("NFD", s.lower().replace("’", "'").replace("œ", "oe").replace("æ", "ae"))
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = re.sub(r"[^a-z0-9,.]+", " ", s)
    s = re.sub(r"(?<![0-9])[,.]|[,.](?![0-9])", " ", s)
    return " ".join(s.split())


def racine(w):
    for suf in ("ques", "que", "es", "e", "s", "x"):
        if len(w) > 4 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def mots(s):
    return [racine(w) for w in norm(s).split() if w not in MOTS_VIDES]


GENERIQUES = {racine(w) for w in GENERIQUES}


def contient(texte, reponse):
    """La réponse (mots pleins, dans l'ordre) figure dans le texte."""
    a, t = " ".join(mots(reponse)), " ".join(mots(texte))
    return bool(a) and re.search(r"(^| )" + re.escape(a) + r"( |$)", t) is not None


def bonnes_et_leurres(c):
    control = c.get("input") or {}
    mode = control.get("mode", "text")
    if mode in ("single", "multi"):
        bonnes = [o["label"] for o in control["options"] if o["correct"]]
        leurres = [o["label"] for o in control["options"] if not o["correct"]]
        return mode, bonnes, leurres
    if mode == "text":
        return mode, list(c["answers"]), []
    return mode, [], []


def fuite(texte, c, mot_distinctif=True):
    """Raison de la fuite si le texte trahit la réponse de la carte c, sinon None."""
    mode, bonnes, leurres = bonnes_et_leurres(c)
    # « Pas d’imagerie », « Aucun examen » : le mot plein est celui de la question.
    bonnes = [b for b in bonnes if norm(b).split()[:1] not in (["pas"], ["aucun"], ["aucune"], ["non"])]
    for b in bonnes:
        if len(norm(b)) >= 2 and contient(texte, b) and not any(contient(texte, l) for l in leurres):
            return "réponse « %s »" % b
    if mot_distinctif and mode in ("single", "text"):
        cibles = bonnes[:1] if mode == "single" else bonnes
        mots_leurres = {w for l in leurres for w in mots(l)}
        presents = set(mots(texte))
        for b in cibles:
            for w in mots(b):
                if len(w) >= 5 and w not in GENERIQUES and w not in mots_leurres and w in presents:
                    return "mot « %s » de « %s »" % (w, b)
    return None


def titre_neutre(c, matieres):
    """Remplace le titre qui trahit la réponse par la matière ; renvoie True si changé."""
    label = c["opening"]["label"]
    if fuite(label, c) and c["theme"] in matieres and matieres[c["theme"]] != label:
        c["opening"]["label"] = matieres[c["theme"]]
        return True
    return False


def nombres(s):
    return {float(x.replace(",", ".")) for x in re.findall(r"\d+(?:[,.]\d+)?", s)}


def valeurs(c):
    control = c.get("input") or {}
    if control.get("mode") == "range":
        return {float(f["value"]) for f in control["fields"]}
    if control.get("mode") == "interval":
        return {float(control["field"]["low"]), float(control["field"]["high"])}
    return set()


if __name__ == "__main__":
    import json
    import sys
    from pathlib import Path

    from build_content import lire_banque_jeu

    dossier = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "data")
    n = 0
    for c in lire_banque_jeu(dossier):
        lieux = {"titre": c["opening"]["label"], "énoncé": c["opening"]["context"]}
        for i, formes in enumerate((c.get("k") or [None])[1:]):
            for j, f in enumerate(formes):
                lieux["indice %d.%d" % (i + 1, j + 1)] = f
        for ou, t in lieux.items():
            r = fuite(t, c, mot_distinctif=(ou == "titre"))
            v = valeurs(c) & nombres(t) if ou != "énoncé" else set()
            if r or v:
                n += 1
                print("%s | %s | %s | %s" % (c["id"], ou, r or "valeur %s" % sorted(v), t))
    print(n, "fuites", file=sys.stderr)
