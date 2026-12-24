# Atelier : écrire, corriger et contrôler les questions

Tout se lance depuis le dossier du jeu, avec Python 3.10 ou plus, sans module à installer.

## Où se trouve quoi

| Fichier | Rôle |
| --- | --- |
| `tools/revisions/itemNNN.py`, `itemlca.py` | **Source unique des cartes**, un module par item |
| `tools/variantes/items-*.txt` | **Source des déclinaisons** : reformulations, pièges de rechange, affirmations inversées |
| `data/relations*.json`, `data/notions.json`, `data/offline-*.js`, `data/couverture.csv` | Produits par les outils : ne pas les modifier à la main |
| `data/retirees.json` | Identifiants des cartes retirées, pour que les anciennes sauvegardes restent lisibles |

## Ajouter des questions

1. Choisir les objectifs. `data/couverture.csv` donne le nombre de cartes de chacun des 4 879 objectifs, `data/modele.json` leur poids au concours. Tous ont déjà des cartes : sur les objectifs fréquents, environ 4 idées sur 10 se révèlent déjà posées. Relire d'abord ce que la banque contient.
2. Écrire un fichier texte, une question par ligne, 13 champs séparés par `|` :

   ```
   objectif|case|étiquette|difficulté|énoncé|réponse|piège / piège / piège|signe ; signe|discriminant|correction|reformulation A|reformulation B|rechange / rechange / rechange
   ```

   Exemple :

   ```
   331-14|P|Arrêt cardiaque de l’enfant|7|Adrénaline de l’enfant en arrêt : quelle dose par kilo ?|10 µg/kg|1 mg/kg / 100 µg/kg / 1 µg/kg|Toutes les 3 à 5 minutes ; IV ou intra-osseuse|Dose|Soit 0,1 mL/kg de la solution à 0,1 mg/mL.|Combien de microgrammes par kilo injecter ?|5 ans, 20 kg, asystolie, voie tibiale posée : quelle dose par kilo ?|50 µg/kg / 5 mg/kg / 500 µg/kg
   ```

   Un 14e champ facultatif donne la source exacte : `Libellé, année @ https://…`. Le remplir dès que la question porte une dose, un seuil ou une durée. Sans lui, la question reprend la source la plus fréquente de son objectif.

   Lettres de la case : `M` maladies, `E` étiologies, `C` complications, `S` signes, `R` scores, `B` biologie, `I` imagerie, `T` médicaments, `P` prises en charge, `G` germes, `U` seuils, `K` mécanismes, `H` santé publique, `L` méthodologie.

3. `python3 -B tools/ajouter.py nouvelles.txt` contrôle sans rien écrire. Corriger les lignes « REFUSÉE » et relire les lignes « à relire » : si la question voisine demande le même fait, supprimer la nouvelle.
4. `python3 -B tools/ajouter.py nouvelles.txt --ecrire` ajoute les cartes et reconstruit le jeu. Garder le fichier texte n'est pas utile ensuite.
5. Ouvrir `index.html` et jouer quelques manches.

Les identifiants créés sont `v71-<item>-<numéro>`. Un identifiant publié ne doit plus jamais changer : les sauvegardes des joueurs s'en servent.

## Décliner des questions en série

Une question sans déclinaison revient mot pour mot. Pour en traiter beaucoup d'un coup :

1. `python3 -B tools/decliner.py liste vraifaux 0 100` affiche les questions sans déclinaison, les plus tirées d'abord. Formats : `vraifaux`, `unique`, `multiple`, `paires`, `tri`, `ordre`, `saisie`, `curseur`, `intervalle`.
2. Écrire un fichier texte, une ligne par question (l'identifiant s'écrit sans `r61-`, `:VF` vaut « : vrai ou faux ? ») :

   ```
   dysp-k3-def1 | « Je manque d’air », définition :VF | Mots justes autour de l’essoufflement :VF | + L’orthopnée survient en position couchée ⇄ L’orthopnée survient en position debout
   ```

   Vrai/faux : deux reformulations et une ou deux affirmations, chacune avec sa version inverse. Choix unique : deux reformulations et trois pièges de rechange (`- piège / piège / piège`). Autres formats : deux reformulations.
3. `python3 -B tools/decliner.py lignes.txt` contrôle, puis `python3 -B tools/fuites_variantes.py lignes.txt` montre les reformulations qui donnent un mot ou un chiffre de la réponse. Relire cette liste.
4. `python3 -B tools/transparentes.py` compte les questions dont les mots trahissent la réponse, dans toute la banque : énoncé qui écarte lui-même un piège, mot commun à tous les pièges, mot de la réponse dans l'énoncé. `transparentes.py exclu` (ou `pieges`, `bonnes`, `enonce`) donne la liste.
5. `python3 -B tools/decliner.py lignes.txt --ecrire` ajoute les blocs, puis `python3 -B tools/build_variantes.py` reconstruit.

Si une affirmation de la carte commence par « Elle » ou « Il », chaque reformulation nomme ce sujet, au même genre et au même nombre : « La colique hépatique », et non « Douleur après un repas gras » suivi de « Elle dure plusieurs jours » sans que le joueur sache de quoi il s'agit.

Une affirmation ajoutée doit être vraie ou fausse sans discussion, porter sur un autre point que celles de la carte, et sa version inverse doit être vraiment l'inverse.

## Donner une voisine aux cartes qui reviennent seules

À l'échéance d'une révision, le jeu pose de préférence une « voisine » : une autre carte du même objectif, sur la même notion. Sans voisine, il repose la même carte. Environ deux cartes sur trois sont encore dans ce cas, d'où cette façon d'ajouter des questions :

1. `python3 -B tools/voisines.py liste 0 200` affiche les cartes sans voisine, les plus tirées d'abord.
2. Écrire pour chacune une question nouvelle (format ci-dessus) avec la même réponse, ou presque, sous un autre angle : définition au lieu du mini-cas, conséquence au lieu de la cause, autre chiffre pour le même calcul. Pas une simple reformulation : c'est le travail des déclinaisons.
3. `python3 -B tools/voisines.py nouvelles.txt` donne la parenté obtenue. Il faut 0,4 ; une réponse sans mot de plus de 3 lettres (« HTA », « Non ») n'y arrive pas.

## Règles d'écriture

Les questions servent à apprendre le cours par cœur, pas à imiter l'épreuve.

- Énoncé et reformulations : 15 mots au plus. Réponse : 6 mots au plus.
- Une question de cours brute d'abord. Le mini-cas ne vient qu'en reformulation B, réduit aux signes utiles, sans âge ni décor s'ils ne décident rien.
- Une seule question par énoncé, et chaque reformulation appelle exactement le même type de réponse.
- Signes et discriminant s'affichent **avant** la réponse : ils ne doivent pas la donner. Le discriminant est un mot neutre (« Seuil », « Imagerie », « Étiologie ») qui correspond à ce que la question demande : ne pas le poser automatiquement d'après un mot de l'énoncé (« droit » avait donné « Cadre légal »).
- Pièges plausibles, du même type et de la même longueur que la réponse, jamais un synonyme, jamais absurdes. La bonne réponse ne doit pas être la plus longue plus souvent que le hasard (1 sur 4).
- Une étiquette utilisée cinq fois comme piège doit être au moins une fois la bonne réponse ailleurs, sinon le joueur apprend à l'éliminer.
- Jamais un « Non » isolé face à trois « Oui ».
- Pas de ` / ` à l'intérieur d'une réponse ou d'un piège : c'est le séparateur (`mmol/L` ne pose pas de problème).
- Détail qui ne décide pas : le tirer au hasard avec `{20-40}` ou `{un mot|un autre}`.

`ajouter.py` contrôle le format, les longueurs, les mots de la réponse et les doublons. Il ne juge ni l'exactitude médicale, ni la plausibilité des pièges, ni le sens des reformulations : cette relecture reste à faire.

## Corriger une carte

1. Modifier la carte dans son module, sans toucher à son identifiant ni à son champ `historique`.
2. Si l'énoncé ou la bonne réponse change, reporter la nouvelle version sur la ligne `=` du bloc correspondant dans `tools/variantes/`, et vérifier que ses reformulations conviennent toujours. Sinon le bloc est signalé « PÉRIMÉ » et ignoré.
3. Reconstruire (ici l'item 152) :

   ```
   cd tools/revisions && python3 -B appliquer.py item152 precisions && cd ../..
   python3 -B tools/build_content.py
   python3 -B tools/build_variantes.py
   ```

`precisions` se place toujours en dernier : il complète des cartes que les modules viennent de recréer. Retirer une carte d'un module ajoute son identifiant à `data/retirees.json` ; c'est voulu si la carte a déjà été publiée.

## Contrôles avant de livrer

- `python3 -B tools/fuites.py data` liste les énoncés qui contiennent leur réponse. 19 sont connus et bénins.
- `for f in src/*.js data/*.js; do node --check "$f"; done`
- Aucun fichier de `data/` ne doit dépasser 25 Mo. `build_content.py` coupe la banque en parties ; au-delà de trois, il demande d'ajouter `offline-data-4.js` dans `index.html`.

## Points médicaux à surveiller

- Vaccins : les cartes suivent le calendrier 2026 depuis le 22 décembre 2026 (HPV jusqu'à 26 ans révolus pour tous, rappels de l'adulte en dTcaP, VPC20 ou VPC21). Refaire ce contrôle à chaque nouveau calendrier.
- Réanimation : les cartes citent encore souvent l'ERC 2021. Les écarts connus avec 2025 sont corrigés (température après arrêt cardiaque, ordre de l'alerte).
- Endocardite sur prothèse : les questions suivent l'ESC 2023, et la correction signale le consensus français de 2025.
- Lyme : les cartes suivent la HAS 2025 pour l'érythème migrant (doxycycline 10 jours, amoxicilline 14 jours, azithromycine 5 jours). Neuroborréliose : doxycycline en première intention, 14 jours, 21 jours au-delà de 6 mois d'évolution ; ceftriaxone IV en alternative, préférée avant 20 kg. La doxycycline est admise avant 8 ans, sauf dans l'arthrite. En dehors de Lyme et des rickettsioses graves, les cartes gardent la règle « cyclines évitées avant 8 ans ».
- Déjà alignés le 23 décembre 2026 : IVG (plus de délai de réflexion, loi du 2 mars 2022), cardioversion d'une FA (seuil de 24 h, ESC 2024), cosmétiques et tatouages (vigilance à l'Anses depuis 2024).
- Quand une recommandation change, chercher le terme dans tous les modules (`grep -n clindamycine tools/revisions/*.py`) : le même fait est souvent repris dans plusieurs items.
