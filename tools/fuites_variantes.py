"""Cherche les reformulations d'un lot qui donnent la réponse.

    python3 -B tools/fuites_variantes.py lot.txt [autre_lot.txt…]

Un lot a le format de decliner.py : « id | reformulation ? | … ».
- choix et saisie : la reformulation contient une racine (5 lettres) de la bonne réponse
  que l'énoncé d'origine n'avait pas ;
- vrai/faux : elle contient un nombre, ou au moins deux mots, d'une affirmation.
La liste est à relire à la main : tout n'est pas une fuite.
"""
import re, sys
from pathlib import Path
from ajouter import plat
from build_content import lire_relations

NOMBRES = dict(deux='2', trois='3', quatre='4', cinq='5', six='6', huit='8', dix='10', quinze='15')


def racines(texte, n):
    return {m[:n] for m in re.findall(r'[a-z0-9]+', plat(texte)) if len(m) > 4 or m.isdigit()}


def nombres(texte):
    return set(re.findall(r'\d+(?:[.,]\d+)?', texte)) | {NOMBRES[m] for m in re.findall(r'[a-z]+', plat(texte)) if m in NOMBRES}


def bonnes_reponses(carte):
    champ = carte.get('input') or {'mode': 'text'}
    if champ['mode'] in ('single', 'multi'):
        return [o['label'] for o in champ['options'] if o['correct']]
    return carte['answers'][:1] if champ['mode'] == 'text' else []


def indices(carte, texte):
    """Lignes à relire pour cette reformulation."""
    champ, base = carte.get('input') or {}, carte['opening']['context']
    if champ.get('mode') != 'truefalse':
        commun = (set().union(*(racines(r, 5) for r in bonnes_reponses(carte)), set()) & racines(texte, 5)) - racines(base, 5)
        return [f'{bonnes_reponses(carte)} {sorted(commun)}'] if commun else []
    sortie = []
    for affirmation, juste, *miroir in champ['statements']:
        cote = f"{affirmation} {(miroir or [''])[0]}"
        chiffres = nombres(cote) & nombres(texte) - nombres(base)
        mots = racines(cote, 6) & racines(texte, 6) - racines(base, 6)
        if chiffres or len(mots) > 1:
            sortie.append(f"[{'V' if juste else 'F'}] {affirmation} {sorted(chiffres | mots)}")
    return sortie


def main(fichiers):
    cartes = {}
    for c in lire_relations(Path(__file__).resolve().parent.parent / 'data')['concepts']:
        for cle in (c.get('history', ''), c['id']):
            cartes[cle.removeprefix('r61-')] = c
    lues = signalees = 0
    for fichier in fichiers:
        for ligne in Path(fichier).read_text(encoding='utf-8').splitlines():
            ident, *textes = [x.strip() for x in ligne.split(' | ')]
            for texte in textes if ident in cartes else []:
                if texte[:2] in ('+ ', 'x ', '- ', '& '):
                    continue
                lues += 1
                trouve = indices(cartes[ident], texte)
                if trouve:
                    signalees += 1
                    print(f'{ident} | {texte}', *trouve, sep='\n    ')
    print(f'{lues} reformulations lues, {signalees} à relire')


if __name__ == '__main__':
    main(sys.argv[1:])
