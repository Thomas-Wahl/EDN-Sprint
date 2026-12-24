"""Cherche les questions dont les mots trahissent la réponse, sans connaissance médicale.

    python3 -B tools/transparentes.py            compte par défaut
    python3 -B tools/transparentes.py exclu      liste d'un défaut
    python3 -B tools/transparentes.py tout v71-  toutes les listes, pour les cartes dont l'identifiant contient « v71- »

- exclu   : l'énoncé écarte lui-même un piège (« Hors métastases… » et « Métastases de mélanome ») ;
- pieges  : tous les pièges partagent un mot que les bonnes réponses n'ont pas ;
- bonnes  : toutes les bonnes réponses partagent un mot que les pièges n'ont pas ;
- enonce  : un mot de la bonne réponse est dans un énoncé et dans aucun piège.
L'énoncé d'origine et toutes les reformulations sont lus. La liste est à relire à la main :
« 5 mg » et « 10 mg » partagent une unité sans rien trahir.
"""
import collections
import json
import re
import sys
from pathlib import Path

from build_content import lire_relations
from fuites import MOTS_VIDES, norm, racine

DATA = Path(__file__).resolve().parent.parent / 'data'
EXCLUSION = re.compile(r"(?:^| )(?:hors|sauf|autres? que|en dehors d|excepte|excluant|a part|hormis)(?: |$)(.*)")


def mots(texte):
    """Débuts (6 lettres) des mots pleins d'au moins 4 lettres."""
    lus = (racine(m) for m in norm(texte).split() if m not in MOTS_VIDES and m not in ('non', 'sans'))
    return {m[:6] for m in lus if len(m) >= 4}


def defauts(carte, variante):
    champ = carte.get('input') or {}
    if champ.get('mode') not in ('single', 'multi'):
        return
    bonnes = [mots(o['label']) for o in champ['options'] if o['correct']]
    pieges = [mots(o['label']) for o in champ['options'] if not o['correct']]
    rechange = [mots(t) for t in variante.get('d', [])]
    enonces = [carte['opening']['context'], *variante.get('e', [])]
    tous_pieges, toutes_bonnes = set().union(*pieges, *rechange), set().union(*bonnes)
    if len(pieges) > 1 and (commun := set.intersection(*pieges) - toutes_bonnes):
        yield 'pieges', commun, enonces[0]
    if len(bonnes) > 1 and (commun := set.intersection(*bonnes) - tous_pieges):
        yield 'bonnes', commun, enonces[0]
    for enonce in enonces:
        if len(bonnes) == 1 and (commun := (bonnes[0] - tous_pieges) & mots(enonce)):
            yield 'enonce', commun, enonce
        exclusion = EXCLUSION.search(re.split(r' : ?', norm(enonce.replace(':', ' xdeuxpointsx ')).replace(' xdeuxpointsx ', ' : '))[0])
        if exclusion and (commun := mots(exclusion.group(1)) & tous_pieges):
            yield 'exclu', commun, enonce


def main(choix, filtre):
    texte = (DATA / 'offline-variantes.js').read_text(encoding='utf-8')
    variantes = json.loads(texte[texte.index('{', texte.index('=')):texte.rindex('}') + 1])
    cartes = collections.defaultdict(set)
    for carte in lire_relations(DATA)['concepts']:
        if filtre not in carte['id']:
            continue
        for nom, commun, enonce in defauts(carte, variantes.get(carte['id'], {})):
            cartes[nom].add(carte['id'])
            if choix in (nom, 'tout'):
                print(nom, carte['id'], ', '.join(sorted(commun)), enonce, sep=' | ')
    print(' ; '.join(f'{nom} : {len(ids)} cartes' for nom, ids in sorted(cartes.items())), file=sys.stderr)


if __name__ == '__main__':
    main(*(sys.argv[1:] + ['', ''][len(sys.argv) - 1:]))
