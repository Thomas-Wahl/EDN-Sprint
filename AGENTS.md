# Consignes pour les agents

Lire [PASSATION.md](PASSATION.md) avant toute modification : décisions de l'auteur, fichiers sources et fichiers produits, règles d'écriture, pièges.

- Répondre et rédiger en français.
- Questions : modifier `tools/revisions/itemNNN.py`. Reformulations : modifier `tools/variantes/*.txt`. Ne jamais éditer à la main `data/relations*.json` ni `data/offline-*.js`.
- Ne jamais renommer l'identifiant d'une question publiée.
- Après une modification : `appliquer.py <modules> precisions`, `build_content.py`, `build_variantes.py`, `fuites.py`, puis un essai dans le navigateur.
