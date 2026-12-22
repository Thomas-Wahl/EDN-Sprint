"""Langage d'écriture des cartes révisées et application à la banque.

Une carte révisée est une question de cours pure :
  - énoncé de 15 mots au plus ;
  - réponse = une notion canonique, rangée dans l'une des 14 cases du menu ;
  - 2 à 4 indices de cours (« signes ») + 1 indice discriminant ;
  - modalité adaptée : saisie, choix unique, choix multiples, curseur, ordre.

Utilisation : python3 tools/revisions/appliquer.py <module> [<module>...]
"""

from dataclasses import dataclass, field


@dataclass
class Carte:
    id: str
    objectif: str  # suffixe « 152-07 » ou identifiant complet
    case: str  # une des 14 cases (NOTION_KINDS)
    notion: str  # libellé canonique de la notion
    categorie: str  # catégorie de réponse du jeu (diagnosis, exam, recall…)
    difficulte: int
    enonce: str
    reponses: list
    signes: list
    discriminant: str
    correction: str
    source: tuple
    saisie: dict = None
    historique: str = None  # identifiant d'historique d'une ancienne carte remplacée
    precisions: list = None  # questions bonus enchaînées après une réponse parfaite
    etiquette: str = None


@dataclass
class Lot:
    items: list  # items entièrement réécrits : leurs anciennes cartes sont retirées
    theme: dict  # thème par défaut, par item
    icone: dict  # pictogramme des indices, par item
    etiquette: dict  # étiquette d'ouverture par item
    cartes: list = field(default_factory=list)
    combos: list = field(default_factory=list)  # (libellé, [id, id, …])


def choix(*options):
    """Options d'un choix : préfixer d'un « + » les bonnes réponses."""
    return [
        {"label": o[1:].strip(), "correct": True} if o.startswith("+") else {"label": o, "correct": False}
        for o in options
    ]


def unique(*options):
    return {"mode": "single", "options": choix(*options)}


def multiple(*options):
    return {"mode": "multi", "options": choix(*options)}


def curseur(label, valeur, minimum, maximum, pas, unite):
    return {
        "mode": "range",
        "fields": [dict(label=label, value=valeur, min=minimum, max=maximum, step=pas, unit=unite)],
    }


def ordre(*etapes):
    return {"mode": "order", "steps": list(etapes)}


def appariement(*paires):
    """Paires (gauche, droite) à relier ; 3 à 6 paires aux libellés uniques."""
    return {"mode": "match", "pairs": [list(p) for p in paires]}


def tri(colonne_a, colonne_b, a=(), b=()):
    """Éléments à ranger dans deux colonnes."""
    return {"mode": "sort", "columns": [colonne_a, colonne_b],
            "items": [[x, 0] for x in a] + [[x, 1] for x in b]}


def vrai_faux(*affirmations):
    """Affirmations préfixées « V » ou « F » : vrai_faux("V Le pH…", "F …").

    « V texte | inverse » ajoute la version de vérité opposée, que le jeu montre une fois
    sur deux : la forme d'une affirmation ne suffit plus à retenir sa réponse. L'inverse
    garde autant que possible les mêmes mots et change le fait décisif.
    """
    def parse(a):
        texte, _, inverse = a[1:].partition(" | ")
        entree = [texte.strip(), a[0] == "V"]
        return entree + [inverse.strip()] if inverse.strip() else entree
    return {"mode": "truefalse", "statements": [parse(a) for a in affirmations]}


def intervalle(label, bas, haut, minimum, maximum, pas, unite):
    return {"mode": "interval",
            "field": dict(label=label, low=bas, high=haut, min=minimum, max=maximum, step=pas, unit=unite)}


def precision(question, reponses=None, saisie=None, categorie=None):
    """Question bonus courte posée après une réponse parfaite : saisie (reponses) ou autre modalité (saisie)."""
    step = {"prompt": question}
    if reponses:
        step["answers"] = list(reponses)
    if saisie:
        step["input"] = saisie
    if categorie:
        step["category"] = categorie
    return step
