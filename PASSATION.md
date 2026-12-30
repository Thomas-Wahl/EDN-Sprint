# EDN Sprint : document de passation

Ce document s'adresse à la personne ou au modèle qui reprend le développement. Il rassemble les décisions, les règles et les pièges qui ne se lisent pas dans le code. État au 22 décembre 2026, version 70.

- Mode d'emploi pour ajouter des questions : [tools/ATELIER.md](tools/ATELIER.md)
- Règles de rédaction détaillées et divergences entre sources officielles : [docs/litiges-et-redaction.md](docs/litiges-et-redaction.md)
- Mini-jeux thématiques : section « Mini-jeux » ci-dessous ; plan des thèmes à venir dans [docs/mini-jeux.md](docs/mini-jeux.md)
- Fonctionnement du jeu et historique des versions : [LISEZ-MOI.txt](LISEZ-MOI.txt)

LISEZ-MOI.txt est un journal : ses sections anciennes décrivent parfois un état dépassé et citent des dossiers de travail (`travail-vf`, `analyse-objectifs`, `plans`, `/mnt/project-files/…`) qui ne sont pas dans le dépôt. En cas de désaccord, le code l'emporte, puis ce document.

## 1. Le projet

EDN Sprint est un jeu de révision pour les épreuves dématérialisées nationales (EDN) de médecine. Le joueur pilote un vaisseau, des indices défilent, et il répond avant la fin de la piste. Tout tourne dans le navigateur, sans serveur, sans installation et sans dépendance.

**But** : maximiser la vitesse à laquelle le joueur mémorise le programme.

| Repère | Valeur |
| --- | --- |
| Questions | 50 522, dont 8 506 ajoutées en v70 et 16 296 en v71 |
| Objectifs officiels couverts | 4 879 sur 4 879, au moins 2 questions chacun |
| Rang des objectifs | A 2 717, B 2 155, LCA 7 |
| Questions avec reformulations | 50 522, soit toutes |
| Formats | choix unique, choix multiple, vrai/faux, appariement, tri, ordre, saisie, curseur, intervalle |

`python3 -B tools/build_content.py` affiche le nombre de questions et d'objectifs à jour.

## 2. Décisions de l'auteur

Ces choix sont faits. Ne pas revenir dessus sans le lui demander.

**Pédagogie**

- Le jeu fait réviser par cœur les notions clés. Il ne simule pas l'EDN : ni dossier progressif, ni TCS.
- Garder au maximum des questions de cours brutes. Ne pas imiter la forme des questions EDN (énoncés longs, cas cliniques, distracteurs évidents) : elle ajoute des repères qu'on mémorise à la place du cours.
- Les mini-cas existants sont des variantes plus difficiles, réduites aux signes utiles, sans âge, sexe ni décor quand ils ne décident pas de la réponse. Ne plus en ajouter.
- Contre la répétition, la vraie solution est d'avoir plus de questions et des variantes intelligentes. Une question ne doit presque jamais revenir à l'identique.
- Toujours distinguer « nouvelle question » (un fait absent de la banque) et « variation » (le même fait posé autrement), et donner les deux chiffres.
- Réponses courtes, validées au clic. Pas de bouton Valider à la fin d'un choix multiple.
- Au-delà des annales, privilégier ce qu'un interne en service et un futur généraliste doivent savoir.
- La LCA pèse 6 % des tirages (`LCA_SHARE` dans `src/selection.js`), moins que son poids à l'examen, car elle demande peu de connaissances. Elle peut être désactivée par le joueur.

**Interface**

- Le panneau de réponse grandit vers le haut, par-dessus la piste. Rien d'autre ne bouge et il n'y a jamais de défilement.
- Le décor garde ses proportions : une grande piste montre plus de paysage, elle ne l'étire pas. Le vaisseau grandit avec l'écran.
- Pas d'écran « Chargement… » : corriger l'élément précis qui s'affiche mal.
- Pendant la correction, la musique peut ralentir mais ne perd pas ses couches.
- La musique s'inspire de l'énergie de Geometry Dash et doit rester originale.
- Phases secrètes : rares au début, plus fréquentes aux hautes difficultés, avec leurs propres décors, couleurs et musiques.
- Un seul écran de pause pour le jeu et tous les mini-jeux : `createPauseScreen` dans `src/pause.js`, avec l'aspect de l'écran de départ (`.launch-overlay` et `.play-disc` dans `src/pause.css`). Un nouveau jeu l'appelle, il ne refait pas le sien. « Quitter la partie » ramène à l'écran de départ sans compter la question en cours ; dans un mini-jeu ou un cours, deux sorties la remplacent (section « Navigation »).
- Une seule navigation pour tout le site, cours et mini-jeux séparés dès l'écran de départ, mini-jeux rangés par matière (29 décembre 2026) : section « Navigation ».
- Touches : F plein écran, Espace ou Échap pause (Espace, choix de l'auteur du 29 décembre 2026, remplace P ; il n'a plus aucun autre rôle, sauf pendant une saisie ou sur un bouton atteint avec Tab), R retour (drapeau), S son, ← ou V pour Vrai, → ou N pour Faux, 1 à 9 pour les choix (pavé numérique ou rangée du haut, sans Maj en AZERTY), Entrée pour valider ou continuer (« Continuer » des mini-jeux compris), Tab pour changer de pointe dans Le compas. R, S et « Continuer » sur Entrée : choix de l'auteur du 29 décembre 2026. Certaines sections anciennes de LISEZ-MOI.txt donnent E pour le plein écran, F pour Faux et P pour la pause, B pour le drapeau : c'est dépassé.

## 3. Organisation

### Ce qui se modifie et ce qui est produit

| Fichier | Rôle | Se modifie à la main ? |
| --- | --- | --- |
| `tools/revisions/itemNNN.py`, `itemlca.py` | **Source unique des questions**, un module par item | Oui |
| `tools/revisions/precisions.py` | Questions bonus ajoutées à des cartes existantes | Oui |
| `tools/variantes/items-*.txt` | **Source des reformulations** et pièges de rechange | Oui |
| `data/annales.txt`, `data/apriori-expert.txt` | Codage des sujets 2023-2026 et notes par item | Oui |
| `data/referentiel.json` | Programme officiel (items, objectifs, rangs) | Seulement si le programme change |
| `data/sigles.json`, `themes.js`, `pictogrammes.js`, `banques-musicales.js`, `obstacles.js` | Sigles, matières, icônes, musiques, piste | Oui |
| `data/notions.js` | Notions de cours à écrire au clavier, avec leurs autres noms, par famille | Oui |
| `data/sens-sigles.js` | Sens des sigles affichés au survol | Oui |
| `data/etsi.js` | Questions « Et si… », une ligne par question | Oui |
| `data/relations*.json`, `notions.json`, `retirees.json` | Banque assemblée par `appliquer.py` | Non |
| `data/offline-*.js`, `couverture.csv` | Fichiers chargés par le jeu | Non |
| `data/modele.json` | Probabilités produites par `tools/build_model.py` | Non |
| `data/pertinence.js` | Chance de tomber de chaque item, cours et mini-jeu, produite par `tools/build_pertinence.js` | Non |

`relations.json` et `notions.json` contiennent aussi quelques données de structure (lexique, liste de notions à suivre) qui n'existent pas dans les modules : ne pas supprimer ces fichiers en pensant tout régénérer.

### Commandes

Python 3.10 ou plus suffit, sans paquet à installer. Node ne sert qu'au simulateur.

```sh
# Après avoir modifié item152.py et item226.py (depuis tools/revisions)
python3 -B appliquer.py item152 item226 precisions

# Puis depuis la racine
python3 -B tools/build_content.py     # contrôle la banque et produit les fichiers du jeu
python3 -B tools/build_variantes.py   # contrôle et assemble les reformulations
python3 -B tools/fuites.py            # liste les réponses visibles dans l'énoncé ou les indices
node tools/simuler.js                 # répétition vue par cinq profils de joueurs, environ 1 min
python3 -m http.server                # essai local sur http://localhost:8000
```

- `precisions` passe toujours en dernier, sinon les questions bonus des items réappliqués disparaissent.
- Tous les modules à la fois : environ 35 secondes. La reconstruction complète depuis les modules a été vérifiée le 22 décembre 2026 sur les 34 226 cartes : aucune manquante, aucune modifiée. Seul l'ordre des cartes dans les fichiers change.
- `tools/decliner.py` liste les questions sans déclinaison (ou peu déclinées), les plus tirées d'abord, et ajoute des reformulations en série, y compris à une question déjà déclinée.
- `tools/ajouter.py` automatise l'ajout d'un lot de questions : voir [tools/ATELIER.md](tools/ATELIER.md).
- `tools/voisines.py` liste les cartes qui reviennent seules à chaque révision, faute d'une autre carte sur la même notion, et contrôle les questions écrites pour leur en donner une.

### Code du jeu

Scripts classiques avec `defer`, sans modules ES. **L'ordre des balises dans `index.html` compte** ; le jeu doit aussi s'ouvrir en double-cliquant sur le fichier.

| Fichier | Rôle |
| --- | --- |
| `src/questions.js` | Index de la banque, gabarits d'énoncé, choix des indices |
| `src/formes.js` | Reformulations et changements de forme quand une question revient |
| `src/paires.js`, `data/paires.js` | Ce que relie une association (« quel âge typique ? ») ; questions « première » et « dernière place » des listes ordonnées |
| `src/chiffres.js` | Questions chiffrées réglées au curseur : lecture des propositions, échelle, valeurs acceptées |
| `src/confusions.js` | Confusions du joueur, reposées comme pièges |
| `src/envers.js` | Question à l'envers : le nom est donné, choisir la description |
| `src/etsi.js` | « Et si… » : un détail du cas change après une bonne réponse |
| `src/cours.js` | Cours et mini-jeux proposés d'après les erreurs |
| `src/selection.js` | Tirage, révisions espacées, retour des erreurs, combos |
| `src/progression.js` | Mémoire, score, niveau de difficulté |
| `src/sauvegarde.js` | Lecture, écriture, export et import de la progression |
| `src/reponses.js` | Tous les formats de réponse et leur correction |
| `src/pause.js`, `src/pause.css` | Écran de départ et écran de pause, communs à tous les jeux |
| `src/retours.js`, `src/retours.css` | Drapeau et fiche de retour, communs à tous les jeux |
| `src/sigles.js`, `src/sigles.css` | Sens des sigles au survol, communs à tous les jeux |
| `src/pertinence.js`, `src/pertinence.css` | Chance de tomber aux EDN, commune à tout le site |
| `src/signalements.js` | Questions signalées ou trop faciles, onglet « À corriger » |
| `src/game.js` | Déroulement d'une manche, clavier, panneau de réponse |
| `src/dashboard.js` | Progression, grades, programme, statistiques |
| `src/secrets.js`, `musique.js`, `decors.js`, `piste.js`, `propulsion.js`, `visuels.js` | Phases secrètes, son et rendu |

**Téléphone** : sous 700 px de large ou 500 px de haut, `compactScreen()` (`game.js`) pose `data-compact` sur `.arena`. L'énoncé s'affiche alors en entier en haut du panneau de réponse au lieu d'être une bulle, et les bulles d'indices restent au-dessus du panneau (`style.css`, section « Téléphone »).

**Ordinateur** : la bulle de l'énoncé et la rangée d'indices du bas se placent dès le début de la question au-dessus du panneau de réponse (`--clue-lift` et `--clue-ceiling`, réglés par `answerFit` dans `game.js`). Elles ne remontent ensuite que si le panneau grandit pendant la question.

`decors.js` est chargé juste après la piste, sans `defer`, pour que le décor soit juste dès le premier affichage. `secrets.js` doit précéder `game.js`.

**Fluidité** (24 décembre 2026) : la banque est trop grande pour être parcourue en détail à chaque réponse. Règles à garder :

- Ne rien construire pour les 49 000 cartes dans `finish`, `startRound` ou `render`. Le détail du tableau (`renderResults`, `dashboard.js`) n'est refait que s'il est à l'écran, seulement pour l'onglet ouvert, et 60 lignes à la fois.
- `historyIndex`, `memoryStates` et `calculate` n'ajoutent que les nouvelles réponses (`runningTally`, `progression.js`). Le résultat est partagé : le lire sans le modifier. Après avoir corrigé une réponse déjà enregistrée, appeler `attemptEdited()`.
- Un calcul sur toute la banque s'écrit avec `inSteps` (`questions.js`) et se confie à `warmUp` (`game.js`), qui l'avance pendant les temps libres.
- Dans la boucle d'animation, ne pas lire `clientWidth` ou `offsetWidth` : utiliser `courseSize`, `riderSize` et `clueWidth`.
- **Ouverture de la page** : seuls les fichiers nécessaires à la première question sont dans `index.html`. `offline-variantes.js` puis `offline-details.js` (textes de correction, dans l'ordre des cartes) sont chargés ensuite par `loadLater` (`game.js`). Lire un texte de correction avec `detailOf(card)`, qui vaut `null` tant que le fichier n'est pas là, et une déclinaison avec `variantsOf(card)`.
- Au chargement d'un script, éviter de recopier ou de parcourir la banque : préparer à la première utilisation (`cluesOf`, `cardType`, `kept`) ou avec `inSteps`.
- Pour mesurer : Chrome, outils de développement, Performance, CPU « 4x slowdown ».

### Navigation

Demandée par l'auteur le 29 décembre 2026 : accès et boutons identiques partout.

- **Écrans** : départ → « Cours » (`mini-jeux/cours.html`, une carte par cours) ou « Mini-jeux » (`mini-jeux/index.html`, une tuile par matière, puis ses jeux). `accueil.js` fabrique les tuiles, lit la progression et ouvre la matière donnée par l'adresse (`index.html#neuro`). Les deux écrans proposent aussi des pages « D'après tes erreurs récentes » : le jeu principal en écrit la liste (`storeProposals`, `src/cours.js`, clé `edn-sprint-proposes`), car ils n'ont pas la banque.
- **Barre** (`.barre` dans `commun.css`), dans cet ordre : « EDN Sprint » (retour au départ), « ‹ » avec le nom de l'écran d'au-dessus, titre et sous-titre, mesures s'il y en a, puis son, plein écran, pause et drapeau. En pleine partie, « EDN Sprint » et « ‹ » mettent d'abord en pause ; un second appui quitte. Dans un jeu sur téléphone, « EDN Sprint » est masqué, faute de place ; téléphone couché, la barre se pose sur la scène.
- **Pause** : reprendre, « Changer de niveau » (« Recommencer » dans un cours), « Quitter vers… ». Espace et Échap mettent en pause partout. Espace est écouté une seule fois, dans `src/pause.js`, qui appuie sur `#pause` : une nouvelle page n'a rien à ajouter et ne doit pas donner un autre rôle à Espace (Entrée valide et continue). S (son) est au même endroit et appuie sur `#son` ; R (drapeau) vient de `createFeedback`. Une nouvelle page n'emploie donc jamais Espace, Échap, F, R ni S pour autre chose. Échap marche aussi pendant une saisie (la première pression ferme d'abord la liste de suggestions).
- **Bilan** : la suite, « Rejouer », puis la matière. Le bouton coloré est la suite si le niveau est su, sinon « Rejouer ». Un cours peut proposer un mini-jeu de sa matière (`#apres`).
- **Aide** : un seul interrupteur, le même dans tous les cours et mini-jeux, au départ, en pause et au bilan (demande de l'auteur, 29 décembre 2026 ; il remplace « Je connais, sans aide » et « Rejouer avec l'aide »). Allumé par défaut. Chaque niveau, ou chaque cours, garde le sien (clé `edn-sprint-sans-aide`, la liste de ceux où elle est coupée). Allumée, elle guide ce qui n'a encore jamais été trouvé ni raté de mémoire, puis s'efface ; coupée, elle ne revient que sur ce qui vient d'être raté deux fois de suite. `navigation.js` pose l'interrupteur ; le jeu appelle `reglerAide(clé du niveau, ce qu'il refait si le joueur change d'avis)` dans `accueillir()`, et lit `aideActive` au moment d'aider, pour que le choix fait en pause compte tout de suite. Médicaments : `nouvelle` et `aider` dans `boite.js` ; jeux à patients : `cranDe` dans `partie.js` ; cours : `aider` dans `moteur.js`, avec `perdues` dans la progression. L'écran de départ ne décrit plus l'aide : l'interrupteur le fait. Contrôles : `interrupteur.cjs`, `interrupteur-effet.cjs` et `interrupteur-bilan.cjs` dans `/mnt/project-files/aide-et-cours/controles/`.
- **Son** : un seul choix pour tout le site (clé `edn-sprint-son`), par `sonCoupe()` et `retenirSon()`.
- Tout cela est dans `mini-jeux/navigation.js`, chargé après `bilans.js` et avant le jeu. **Nouvelle page** :
  1. copier l'en-tête, le bloc `.suite` et l'ordre des scripts d'une page existante (`ecg/le-compas.html`, ou `cours/nerfs.html` pour un cours) ; une page à l'ancien format se convertit avec `python3 /mnt/project-files/navigation/convertir.py <dépôt>` ;
  2. ajouter sa carte dans la bonne `section.matiere` de `mini-jeux/index.html`, ou dans `mini-jeux/cours.html` ;
  3. pour un nouveau dossier, une nouvelle famille ou un jeu qui change de matière, compléter la table `matieres` de `navigation.js` ;
  4. dans le jeu, `let muet = sonCoupe()` et `retenirSon(!muet)` quand le bouton du son change, puis `reglerAide(…)` et `aideActive` pour l'aide (ci-dessus).
- Contrôles dans `/mnt/project-files/navigation/controles/` : `navigation.cjs <adresse> [captures] [tailles]` (toutes les pages, cinq tailles d'écran, à lancer en parallèle taille par taille) et `principal.cjs <adresse>`.

### Mini-jeux

Depuis l'écran de départ, « Mini-jeux » ouvre `mini-jeux/index.html`. Chaque jeu est une page à part : `mini-jeux/<thème>/<jeu>.html`, `.css` et `.js`. Ils ne partagent avec le jeu principal que `src/musique.js`, `src/pause.*` et `src/retours.*`, et entre eux que `commun.css` (habillage), `navigation.js` (section « Navigation ») et `bilans.js` (progression affichée sur l'écran « Mini-jeux »). Leur progression est séparée, dans localStorage (`edn-sprint-mini-…`) ; Exporter et Importer ne la prennent pas.

L'écran « Mini-jeux » est rangé par matière (`section.matiere`), puis par thème à l'intérieur (ECG et « Tension et cœur » en cardiologie, par exemple).

| Vaccins | Sens de restitution |
| --- | --- |
| `une-vie` | un âge, trouver tous ses vaccins, en rythme |
| `centre-de-vaccination` | un patient, dire quoi faire (consultation, urgences) |
| `calendrier-efface` | un vaccin, retrouver ses âges et ses caractères |

| ECG | Sens de restitution |
| --- | --- |
| `le-compas` | un tracé, le mesurer : écarter les pointes d'un compas (fréquence, PR, QRS, QT corrigé, onde P, onde Q), compter les QRS d'un rythme irrégulier, tourner l'axe, monter un curseur (Sokolow, ST), puis dire si c'est normal. Huit niveaux, 35 mesures |
| `le-dechiffrage` | un tracé, le nommer : toucher l'onde qui prouve le diagnostic, puis choisir son nom, du général au particulier. Douze niveaux ; le dernier, « La garde », présente quatre patients, dont un en danger |

Les jeux à patients calculés (ECG, auscultation, examen neurologique, L'œil sous pression, L'escalier, La crise) partagent `mini-jeux/partie.js` et `partie.css` : choix de la notion, aide en trois crans, régression, netteté du cas (`franc` 0 à 2, qui suit le joueur dans les deux sens), cas réels en fin de niveau, bilan. Un nouveau jeu de ce genre part de là (`creerJeu`, options en tête du fichier). Pour l'ECG, le battement du patient est joué sur le tracé après la réponse. Le tracé est tiré au sort et vérifié à chaque fois (voir « Générateur d'ECG »), donc jamais deux fois le même.

- `le-compas.js` : une entrée de `mesures` par grandeur. `preparer` rend les bornes attendues, ou `null` si la mesure se discute sur ce tracé (il est alors retiré du sort) ; `tolerance` suit la netteté. Un QT ou un axe discutable n'est donc jamais demandé.
- `le-dechiffrage.js` : `ondes` découpe le tracé en éléments à toucher, `prouve` dit si l'élément montre le diagnostic, `constat` décrit ce qu'il montre. Une onde normale est une erreur (la première ne coûte rien) ; une vraie anomalie qui n'est pas la cause ne coûte rien. Noms, critères et arbres des noms dans `diagnostics.js` : quatre branches au plus.
- `vrais.js` et `vrais/<diagnostic>.js` : de vrais ECG de PTB-XL (CC BY 4.0, à citer), montrés parmi les deux derniers patients d'un niveau. Chacun a passé les critères du jeu puis une relecture à l'œil. Fabriqués par `vrais_export.py` et `vrais_filtre.cjs` ; la liste des refusés est dans `refus.json`, au même endroit que les contrôles.

| Auscultation | Sens de restitution |
| --- | --- |
| `le-stethoscope` | un patient, l'écouter : promener le pavillon jusqu'au bruit, peindre le moment du bruit sur la boucle B1-B2 (ou inspiration-expiration), puis le nommer. Onze niveaux, 53 notions : cœur, poumons, percussion, larynx, cou, ventre, et « La garde » (quatre patients, dont un en danger) |

Le stéthoscope (29 décembre 2026, dossier `mini-jeux/auscultation/`) : aucun son n'est un fichier, sauf les vrais enfants.

- `sons.js` fabrique les bruits (bruit filtré et sinusoïdes, une graine par patient), `cas.js` tire un patient : fréquence, foyer, irradiation, moment et force de chaque bruit. La boucle, le son, le tracé et le guide se lisent tous dans ce cas : corriger un bruit se fait là, et nulle part ailleurs.
- `notions.js` : les onze niveaux, les phrases, les réponses de chaque niveau et ses gestes (où, quand, quel signe est grave, qui, ce qui le renforce, la garde). `corps.js` dessine le corps et les foyers, `ecoute.js` joue le son selon la place du pavillon, `le-stethoscope.js` enchaîne les gestes.
- « Sans casque » remonte les bruits graves (table `HP` de `sons.js`), sans changer le rythme : un haut-parleur de téléphone ne rend pas les fréquences d'un souffle.
- `vrais.js` et `vrais/` : 29 vrais enfants (CirCor, ODC-By ; SPRSound, CC BY 4.0, à citer), chargés seulement quand leur niveau arrive au bout. Aucun son réel d'adulte réutilisable n'a été trouvé.
- Limites : aucun son n'a été jugé à l'oreille par un médecin ; galops, frottement, prothèse et percussion n'ont été comparés à aucun enregistrement.
- Contrôles dans `/mnt/project-files/mini-jeux/auscultation/controles/` (LISEZ-MOI.md).

| Examen neurologique | Sens de restitution |
| --- | --- |
| `la-lesion` | un patient, l'examiner (bouger, piquer, frapper au marteau, faire parler), puis poser les ciseaux sur le fil coupé ; dans la moelle, peindre la lésion sur une tranche orientée comme à l'IRM. Onze niveaux, 65 notions : au-dessus ou au-dessous, hauteur dans la moelle, tranche, racines du bras et de la jambe, nerfs coincés, racine ou nerf, atteintes diffuses, cerveau, tronc cérébral, et « La garde » (quatre patients, dont un en danger) |

La lésion (29 décembre 2026, dossier `mini-jeux/neurologie/`) : aucun tableau clinique n'est écrit, tout se calcule.

- `lesion.js` est le moteur : chaque fonction (un muscle, un coin de peau, un réflexe, un œil) suit un chemin d'étapes, du cerveau au bout du corps. `coupes(id)` rend les étapes coupées, `examen(étapes)` tous les signes. Corriger un signe se fait là, et nulle part ailleurs. Limites voulues : une racine principale par muscle, un patient vu à distance (pas de choc médullaire).
- Juste veut dire « ce patient-là » : deux endroits qui donneraient le même examen sont tous deux acceptés (`memePatient`). Le contrôle `unicite.cjs` vérifie qu'à chaque niveau tous les endroits donnent des examens différents.
- Après une première erreur, le jeu montre côte à côte le patient et celui que la coupure aurait donné, sur le signe qui les sépare (`rater`, `comparer`, ordre des signes dans `POIDS`).
- `notions.js` : les onze niveaux, les plaintes, les phrases. `figures.js` : les trois patients (corps, bras, jambe) et les cartes où l'on coupe. `morceaux.js` : chaque membre est un instrument, qui se tait quand on a trouvé que son fil est coupé.
- Aide : au premier cran, tous les signes sont affichés et la bonne place est allumée ; au deuxième, les signes seuls ; au troisième, il faut examiner. La netteté (`franc`) retire ensuite des signes, sans jamais rendre deux endroits possibles (`alleger`).
- Limites : aucun neurologue n'a relu ; sources dans `/mnt/project-files/mini-jeux/lesion/prototype/sources.js`.
- Contrôles dans `/mnt/project-files/mini-jeux/lesion/controles/` (LISEZ-MOI.md).

| Médicaments | Sens de restitution |
| --- | --- |
| `le-tri` | une molécule, un mécanisme ou une indication : trouver sa famille, puis sa classe, en rythme |
| `table-de-mixage` | un médicament : régler ce qu'il fait monter ou baisser (potassium, sodium, calcium, pouls), puis toucher les zones du corps où il se fait sentir, avant le drop. Pour la douleur : le corps seulement ; pour le métabolisme : LDL, triglycérides, glycémie et poids ; pour la psychiatrie : vigilance, poids, QT et sodium ; pour les drogues : pupilles, pouls, température et respiration, pendant l'effet puis le manque |
| `la-synapse` | psychiatrie, drogues et addictions, neurologie : un médicament ou un produit, toucher le ou les points de la synapse où il agit, et choisir s'il bloque (−), stimule (+) ou règle (±) |
| `l-invasion` | virus, champignons et parasites seulement : un médicament, toucher l'étape de la vie du microbe qu'il bloque ; le microbe s'arrête à la bonne porte, sinon il se multiplie. Quatre niveaux : VIH, puis herpès, foie et grippe, champignons, parasites |
| `le-spectre` | antibiotiques seulement : un antibiotique tombe dans la culture, toucher parmi huit groupes de bactéries, toujours à la même place, ceux qu'il tue. Un groupe à sensibilité variable ne compte ni juste ni faux ; l'écran de fin donne le tableau complet |
| `le-calendrier` | psychiatrie : un délai, une durée ou un contrôle ; antibiotiques : la durée du traitement. Choisir entre six durées fixes (`durees`, communes ou propres à un niveau) ; la bonne libère la boucle qui tourne. Deux durées peuvent être justes |
| `la-plaquette` | contraception et grossesse seulement : une plaquette en guise de séquenceur (une rangée par mesure, une case par croche, un comprimé oublié est un silence). Niveau 1, l'oubli : `oubli.js` tire le cas au sort (`tirer`) et calcule la conduite à tenir (`conduite`, règles de la HAS), rien n'est écrit à l'avance ; toucher le rapport qui demande une contraception d'urgence, la pause à sauter, le dernier jour de préservatif, puis « Continuer ». Niveaux 2 et 3 : toucher le bon jour après un évènement, la bonne semaine de grossesse |
| `la-cascade` | sang seulement : un médicament, poser le verrou sur le point de la coagulation qu'il bloque, avant que le caillot ferme le vaisseau ; puis l'analyse à demander et l'antidote. Remplace la table de mixage pour cette famille |
| `la-balance` | douleur et inflammation seulement : une dose d'opioïde ou de corticoïde, trouver sur la règle la dose équivalente de morphine par la bouche ou de prednisone. Deux doses par médicament à chaque partie, pour retenir le rapport et non un nombre |
| `les-courbes` | métabolisme seulement : une insuline, placer son début, son pic et sa fin sur l'axe du temps ; puis une journée de glycémie hors de la zone, trouver l'injection à changer et dans quel sens. La courbe trouvée se joue en musique |
| `l-oeil-sous-pression` | œil seulement, jeu à patients calculés (`partie.js`) : l'œil en coupe, l'eau qui y circule et sa pression. Quatre niveaux, 30 notions : toucher l'endroit où un médicament agit ; reconnaître la goutte à ce qu'elle a changé (eau, pupille, cils, iris, pouls) ; choisir une ou deux gouttes pour atteindre la pression cible sans danger pour ce patient ; soigner une crise d'angle fermé, puis choisir l'œil |
| `l-escalier` | souffle et allergie seulement, jeu à patients calculés (`partie.js`) : le traitement de fond de l'asthme et de la BPCO. Quatre niveaux, 36 notions : lire les signes et toucher la marche, puis poser les classes qu'il y faut, une par une, sur une bronche en coupe qui réagit ; trois mois plus tard, monter, rester, descendre ou toucher ce qui cloche ; tout en haut, toucher ce que bloque chaque anticorps |
| `la-crise` | souffle et allergie seulement, jeu à patients calculés : l'urgence, sans chrono. Quatre niveaux, 39 notions : tirer le piston de la seringue d'adrénaline et choisir où piquer ; compter les bouffées, choisir l'appareil, juger la gravité ; régler le débit d'oxygène dans la bonne cible ; choisir le premier geste d'un patient qui arrive |
| `la-cure` | chimiothérapie seulement, jeu à patients calculés (`partie.js`), sans chrono. Quatre niveaux, 58 notions : toucher l'organe que le médicament menace, puis donner, baisser, reporter ou changer la cure ; accrocher à la potence tout ce qui protège, choisir la voie, réagir à un incident ; sur la roue des 21 jours, toucher le jour où les neutrophiles sont au plus bas, puis répondre au téléphone ; placer chaque danger sur une ligne qui va des minutes aux années |
| `ordonnance` | un patient : barrer les lignes dangereuses pour lui, puis délivrer ; au retour, continuer, remplacer, arrêter ou donner un antidote |

Les médicaments sont rangés par famille : tension et cœur, sang, douleur et inflammation, métabolisme, psychiatrie, drogues et addictions, neurologie, antibiotiques, « virus, champignons et parasites », immunité, os et goutte, contraception et grossesse, œil, souffle et allergie, chimiothérapie. Une famille porte le nom d'un type de médicament ; celui d'une spécialité seulement quand il colle de lui-même. Un jeu garde une seule page ; `?famille=sang` dans l'adresse (ou `data-famille` sur `<html>`) choisit le contenu, « tension » par défaut. Le contenu d'une famille tient dans un fichier par jeu, `medicaments/contenu/<jeu>-<famille>.js` : matière (couleur, emblème, décor animé), classes, niveaux et morceaux. Le tri, La table de mixage (`table-<famille>.js`) et L'ordonnance sont séparés ainsi. Une famille qui n'est pas une matière donne son nom dans `titre` (« Drogues et addictions », couleur et emblème de la psychiatrie). Pour ajouter une famille : ce fichier, ses dessins (dans `schemas.js` s'ils servent aux deux jeux, sinon dans le contenu), ses noms dans `marques.js`, ses formules, le script dans la page du jeu, **avant** celui du jeu (sinon la page retombe sur « Tension et cœur » ; contrôle : `familles.cjs`), une ligne dans la table `matieres` de `navigation.js` et une carte dans `mini-jeux/index.html`. Les noms de classes sont exacts et complets : jamais de tiroir « Autres », jamais plus de quatre boutons par clic. Quand une matière a trop de classes, Le tri la découpe en plusieurs parties (niveaux), chacune avec ses familles ; `a|b` accepte deux classes, `reprend` garde ce qui était su dans un ancien niveau. L'ordonnance n'affiche que les tampons utilisés par la famille (« Antidote » partout sauf pour tension et cœur).

Fichiers communs aux jeux de médicaments : `formules.js` (formules développées, produites par un script, ne pas modifier à la main), `marques.js` (noms commerciaux et leur part des boîtes délivrées, source Open Medic ; un nom de rue s'écrit entre guillemets, « ecstasy », et s'affiche sans ®), `boite.js` (choix de la famille, formule, nom et marques d'une boîte, décor, fond animé de la matière), `medicaments.css` (boîte, voyants, tampons, message, niveaux, bilan, et `--montre`, la couleur de ce que le jeu montre lui-même : jaune, bleue en rhumatologie et en infectiologie, déjà jaunes). `schemas.js` (dessins des mécanismes et des indications) sert au tri et à l'ordonnance ; `corps.js` (pictogrammes des zones du corps) sert à la table de mixage ; `points.css` (points à toucher sur un dessin) à La cascade, La synapse et Le calendrier ; `points.js` et `dessin.css` (moteur commun : une carte, un ou plusieurs points à toucher, l'action, le bilan) à La synapse et L'invasion, dont les fichiers ne gardent que la scène dessinée et ses sons.

Un même nom peut avoir d'autres marques dans une famille (la dexaméthasone en collyre) : `marquesDeFamille` dans `marques.js`, ajouté à `marques` par `boite.js`. `formes`, dans le contenu de L'ordonnance, donne ce qui s'écrit à côté des marques : « collyre », « gel pour l'œil », « piqûre dans l'œil », « perfusion ».

L'œil sous pression (29 décembre 2026) : aucune pression n'est écrite à l'avance.

- `oeil.js` est le moteur : ce que chaque classe fait à l'eau fabriquée et aux deux sorties, la pression qui en résulte, les gouttes justes pour un patient (`bonnes`). Les baisses sont les moyennes d'une méta-analyse. Toute association juste est acceptée. `moteur.cjs` compare le moteur aux chiffres attendus : à relancer après toute retouche.
- `oeil-dessins.js` dessine la coupe, les visages, les yeux et le manomètre ; `oeil-notions.js` contient les quatre niveaux, les patients, les phrases et les morceaux.
- `partie.js` a pour lui l'option `voile` (la fréquence du filtre de la musique pendant qu'on cherche) et la fonction `voiler` : la musique est étouffée quand la pression est haute et s'ouvre quand elle descend.
- Pilocarpine dans l'œil en crise : les sources divergent, ce choix n'est jamais compté faux.
- Limites : aucun ophtalmologue n'a relu. Contenu, sources et oublis volontaires : `contenu-…-oeil.md` dans `/mnt/project-files/mini-jeux/medicaments/` ; contrôles dans `controles/oeil/` au même endroit (`pression-tout.cjs <taille>` essaie chaque réponse possible, `bords.cjs` le clavier, la pause et l'aide).

L'escalier et La crise (30 décembre 2026) : ni la bonne marche, ni la bonne dose ne sont écrites dans les notions.

- `escalier.js` calcule la marche d'après les signes (`marches`), dit si le traitement posé est complet (`complet`) et ce que vaut chaque classe ajoutée (`ajouter`). Une classe qui se défend est précisée sans compter d'erreur. `crise.js` calcule la dose, les bouffées, la saturation selon le débit, la gravité et le premier geste. Corriger une règle se fait là, et nulle part ailleurs. `attendu`, dans les notions, ne sert qu'aux contrôles.
- `souffle-dessins.js` et `souffle.css` sont communs aux deux jeux : la bronche en coupe, les patients. `accorder(texte, qui)` choisit dans « {il|elle} » selon le patient dessiné : tout texte qui parle du patient s'écrit ainsi, ou se tourne pour rester neutre.
- `escalier-dessins.js` et `crise-dessins.js` : les marches, la cascade des anticorps, la seringue, le spray, le débitmètre, le corps. `escalier-notions.js` et `crise-notions.js` : niveaux, patients, phrases, morceaux. Dans La crise, chaque notion enchaîne une ou deux entrées d'`ETAPES_CRISE` (question, réponses, ce qui est juste, pourquoi l'autre ne l'est pas).
- La musique suit le patient : une marche ajoute un instrument, et le tempo de La crise suit le pouls (`horlogePropre`).
- Sources en désaccord : les deux réponses sont acceptées (asthme léger, première marche de la BPCO, cible d'oxygène de l'asthme). Le magnésium de l'adulte n'est pas demandé.
- L'ordonnance de cette famille a l'option `rien` : la part des tirages où un patient n'a aucune ligne dangereuse (asthme de la grossesse, que l'on ne touche pas).
- Le message sous la scène du tri et de L'ordonnance s'écrit plus petit sur téléphone quand il dépasse 105 caractères (`data-long`, `medicaments.css`).
- Limites : aucun pneumologue ni allergologue n'a relu. Contenu, sources et oublis volontaires : `contenu-…-souffle.md` ; contrôles dans `controles/souffle/` (`escalier-tout.cjs` et `crise-tout.cjs <largeur> <hauteur>` essaient chaque réponse possible, `crise-doigt.cjs` le glissement, `bords.cjs <jeu>` le clavier, la pause, l'aide et la régression).

La cure (30 décembre 2026) : la réponse n'est jamais écrite dans la notion.

- `cure.js` est le moteur : organes menacés par chaque médicament, décision du jour (`decider` : donner, baisser, reporter, changer, et sa cause), courbe des neutrophiles, réponse au téléphone (`repondre`), délais (`DELAIS`). Corriger un seuil se fait là, et nulle part ailleurs. `attendu`, dans les notions, ne sert qu'aux contrôles. Un cas défendable (neutrophiles entre 1 et 1,5, jour voisin du plus bas, case voisine d'un délai) n'est pas tiré, ou répond « presque » sans compter d'erreur.
- `cure-dessins.js` : le corps et ses organes, les examens, la potence, la roue, le téléphone. Le niveau 4 a ses propres dessins (`suite`) : ceux du tri contiennent parfois le délai, donc la réponse. `cure-notions.js` : niveaux, patients, phrases, étapes, morceaux.
- `la-cure.js` : une étape peut demander plusieurs bonnes réponses (`tous`), ou se jouer sur un dessin (`touche` : organe, jour, temps). Toucher un organe ou un jour prend toujours le plus proche du doigt ; glisser montre, lâcher répond.
- Musique : une mesure de 21 pas (sept fois trois), un par jour de la cure ; la basse s'étouffe quand les neutrophiles baissent.
- La section du menu s'appelle ici « Prévention et cancer » (`data-nom`, lu par `accueil.js`), la matière du jeu principal garde son nom.
- Limites : aucun cancérologue ni pharmacien n'a relu. Contenu, sources, points écrits de mémoire et oublis volontaires : `contenu-tri-chimio.md` et `contenu-cure-chimio.md` ; contrôles dans `controles/onco/` (`cure-tout.cjs <largeur> <hauteur> <répétitions> <niveau>` essaie chaque réponse possible, `cure-doigt.cjs`, `cure-bords.cjs la-cure`).

Règles de l'auteur, valables pour les prochains :

- Peu de jeux par thème, chacun dans un sens de restitution différent, avec son morceau et sa façon de jouer, mais dans les couleurs et avec le moteur musical du jeu principal.
- Restitution directe : pas de distracteurs, pas de réponse toujours fausse, pas de propositions qui s'excluent, pas de feuille blanche à remplir au clavier.
- Juste est toujours vert avec ✓, faux toujours rouge avec ✗. Un clic ne compte jamais pour la question précédente. Nommer le produit exact.
- Une durée en rapport avec le nombre de connaissances : on ne refait que ce qui n'est pas su.
- La difficulté suit le joueur dans les deux sens (28 décembre 2026). Après deux erreurs de suite sur une carte, même d'une partie à l'autre et même quand l'aide est coupée, la réponse se rallume pour elle seule, deux fois plus tôt ; réussie ainsi, elle se retente de mémoire. Plus d'un tiers de cartes ratées : le tempo redescend d'un cran. Pour les médicaments, `perdue`, `compterErreur` et `ralentir` dans `boite.js` (champ `erreurs` de la progression) ; Une vie et Le centre rendaient déjà l'aide, la gomme du Calendrier n'efface plus que la moitié d'une ligne perdue.
- Répondre juste demande d'avoir compris le cours : ni chance, ni indice sans rapport avec le programme.
- Un thème qui correspond à une matière du jeu principal en reprend la couleur et l'emblème. Les morceaux restent propres à chaque mini-jeu.
- Peu de boutons et peu de texte à la fois : du général au particulier avec les noms officiels des classes, un dessin plutôt qu'une phrase, la phrase complète après la réponse.
- Médicaments : formule développée et noms commerciaux avec ®. Le nombre de noms et leur taille suivent les délivrances réelles.
- Contenu vaccins : calendrier 2026, sources en tête de chaque fichier. Les généralités (voies d'injection, effets indésirables, douleur, carnet) restent dans le jeu principal.

### Retours du joueur

Un drapeau (touche R) dans tous les jeux, demandé par l'auteur le 28 décembre 2026. Rien n'est envoyé : le joueur copie la liste et la colle dans le projet.

- **Mini-jeux et cours** : `createFeedback` (`src/retours.js`) pose le drapeau à côté de la pause. La partie s'arrête, une fiche s'ouvre : la carte en cours, la précédente ou tout le jeu ; un ou plusieurs motifs ; un commentaire facultatif. Dans les 4 premières secondes d'une carte, la précédente est choisie d'avance. Une carte se note sans motif. Le jeu, la famille, le niveau, la carte et la phrase affichée sont notés d'eux-mêmes. Une carte signalée reste dans le mini-jeu, contrairement au jeu principal.
- **Jeu principal** : pendant la correction, un appui signale la question et la retire du tirage ; « Dire pourquoi » ouvre la fiche. Pendant une question, en pause ou hors partie, le drapeau ouvre la fiche, où la question précédente se choisit aussi (demande de l'auteur, 29 décembre 2026 : il appuie souvent trop tard). « Idée » ou « J'aime » seuls ne retirent pas la question.
- **Liste** : l'onglet « À corriger » réunit tout (localStorage `edn-sprint-retours` et `edn-sprint-signalements`). Un retour copié passe dans « Retours déjà copiés » et n'est plus recopié.
- **Nouveau mini-jeu** : charger `retours.css` et `retours.js` dans la page et appeler `createFeedback` après l'écran de pause, avec `card` (le nom de la carte, sans jamais donner la réponse).
- Contrôles : `pages.cjs` et `principal.cjs` dans `/mnt/project-files/retours/`.

### Sigles

Demandé par l'auteur le 30 décembre 2026 : tout sigle connu est souligné en pointillés et son sens s'affiche au survol, de la même façon dans le jeu, les cours et les mini-jeux.

- **Dictionnaire** : `data/sens-sigles.js`, une ligne par sens, `SIGLE = sens`. Il donne la forme développée, jamais une explication. Un sigle à plusieurs sens a plusieurs lignes, `SIGLE = sens ~ motif` : le motif est cherché dans le texte voisin (sans accents, en minuscules), la première ligne qui convient gagne, la ligne sans motif sert par défaut. `data/sigles.json` est autre chose : les réponses équivalentes acceptées au clavier.
- **Rien à écrire dans les pages** : `src/sigles.js` repère les sigles dans le texte affiché, sans toucher au HTML. Un nouveau sigle se règle dans le dictionnaire seul.
- **Jamais d'indice** : tant que la question est ouverte, `hides` compare le sens aux réponses et à l'énoncé. S'il pouvait trancher, la bulle dit « sens affiché après ta réponse ». Si une seule proposition est concernée, toutes le sont, pour ne pas la désigner. Environ 9 % des sigles d'énoncé et 25 % de ceux des propositions.
- **Téléphone** : toucher un sigle dans un texte, appui long sur un bouton de réponse (l'appui long ne répond pas). Dans les mini-jeux, un bouton répond dès qu'on le touche : le sens s'y lit après la réponse. Un texte dessiné dans un `canvas` n'est pas couvert.
- **Nouvelle page** : charger `sigles.css` après `retours.css`, puis `data/sens-sigles.js` et `src/sigles.js` après `retours.js`.
- Contrôles : `principal.cjs`, `pages.cjs` et `divers.cjs` dans `/mnt/project-files/sigles/controles/`.

### Chance de tomber

Demandé par l'auteur le 30 décembre 2026 : un même repère partout, cinq barres et « EDN 45 % ». C'est la chance qu'au moins une question porte dessus à la prochaine session ; la bulle (survol, ou toucher) donne le détail et les sessions où l'item est tombé.

- **Item** : cas des sujets 2023-2026 et note par item, puis recalage en cachant chaque session à son tour (`build_model.py`, point 5). Il affiche la chance annoncée et la fréquence observée : elles doivent rester proches. Aucun item ne dépasse 75 % environ, c'est normal.
- **Cours et mini-jeux** : part de chaque item expliquée par les questions que `src/cours.js` relie à la page (`tools/build_pertinence.js`). Tous les jeux d'une même famille de médicaments ont donc la même valeur.
- **Où** : cartes des menus, écran de départ de chaque cours et mini-jeu, lignes « D'après tes erreurs récentes », à côté de la matière pendant une question, correction, items du tableau « Programme » et des fiches. Pas sur les tuiles des matières : toutes seraient à plus de 95 %.
- **Pendant une question**, barres seules : le titre de l'item, qui peut contenir la réponse, n'est donné qu'à la correction. La valeur est celle de l'item, pas de la question.
- **Nouvelle page** : charger `pertinence.css`, `data/pertinence.js` et `src/pertinence.js` après les fichiers des sigles, puis relancer `node tools/build_pertinence.js`. Il s'arrête si une page n'a pas de questions reliées : lui donner une entrée dans `courses`, ou compléter `famillesDe` ou `pagesDe`.
- Contrôles : `pages.cjs`, `corr.cjs` et `vues.cjs` dans `/mnt/project-files/pertinence/controles/`.

### Cours

Un cours explique une seule idée qui débloque beaucoup de questions, sans texte brut (demande de l'auteur, 25 décembre 2026). En ligne : `mini-jeux/cours/robinet-du-rein`, le modèle des autres, `mini-jeux/cours/foie-et-bile`, `mini-jeux/cours/filtre-du-rein`, `mini-jeux/cours/courant-du-coeur`, `mini-jeux/cours/fabrique-du-sang`, `mini-jeux/cours/caillot`, `mini-jeux/cours/nerfs`, `mini-jeux/cours/hormones`, `mini-jeux/cours/choc` et `mini-jeux/cours/souffle`. L'ordre des cours et leur classement sont dans le plan ; la LCA passe en dernier (choix de l'auteur, 28 décembre 2026).

- **Fichiers** : `moteur.js` (déroulé, paliers, questions finales, commandes) et `cours.css` sont communs. Chaque cours a sa page, son contenu (`contenu/<cours>.js`) et sa scène (`<cours>.js` : ce qu'elle dessine, et ce que le curseur y change).
- **Trois temps** : manipuler (bouger une cause, tout suit), prédire (huit situations par partie, les moins sues d'abord : `parPartie`), vérifier (cinq questions de la banque, puis la machine rejoue le mécanisme).
- **Quatre paliers par situation**, pour que la difficulté suive le joueur (demande de l'auteur) : un maillon à la fois ; toute la chaîne à régler puis à valider ; à l'envers, trouver la cause d'après trois jauges tirées au sort ; deux causes ensemble (`duos`). Réussie seul, une situation monte d'un palier. Trouvée avec l'aide, elle revient sans. Ratée, elle revient avec l'aide ; ratée deux fois de suite, elle redescend. Deux erreurs du jeu principal sur la même idée la font aussi redescendre. Qui trouve seul une situation nouvelle commence les autres au palier 2.
- **L'aide avance pas à pas** (choix de l'auteur, 29 décembre 2026), comme dans le jeu de base ; `eclairer` et `rythme` dans `moteur.js`. Un piège s'éteint à chaque pas d'hésitation (4,5 s au palier 1, 6 s aux paliers 2 et 4, 9 s à l'envers, puis 3 ou 4 s entre deux pas ; moitié moins sur une situation perdue). La réponse ne s'allume qu'au dernier pas, et seulement au palier 1 ou sur une situation perdue ; ailleurs, il reste deux propositions. La valeur déjà posée ne s'éteint jamais, le piège choisi à tort la fois d'avant et la cause la plus ressemblante partent les derniers. Pas d'aide aux cinq questions finales : elles vérifient. Contrôle : `aide-cours.cjs`.
- **Répondre juste sans comprendre** ne doit pas suffire : « sue » veut dire palier 2 réussi, soit 2 % de chance en moyenne au hasard, contre une réussite fréquente au palier 1. Tant que le joueur n'a pas validé, la machine reste figée, sinon elle répondrait à sa place. Les réponses opposées (`opposees`) tombent toujours par paires dans les questions finales.
- **Contenu** : valeurs −1, 0, 1 et sources en tête de fichier. Une grandeur absente de `etat` reste éteinte, parce qu'elle varie selon le cas. `colonnes`, `colonnesBas` et `ecart` règlent les largeurs sur téléphone, `puces` donne à une jauge la couleur des grains qu'elle compte dans le dessin. `repos` donne la valeur de départ d'une jauge quand la normale n'est pas au milieu (TP, plaquettes) ; `null` dans `signes` retire le bouton de cette valeur ; `separees` liste les jauges que rien ne relie aux autres dans la phrase de correction (les signes cliniques).
- **Le foie et la bile** ne traite qu'une idée : le foie vide la bilirubine et fabrique les facteurs, lequel des deux est en panne ? L'hypertension portale en est absente exprès : c'est une autre idée, donc un autre cours.
- **Le filtre du rein** : ce qu'on trouve dans l'urine dit où est la panne (avant, filtre, tubule, après). Une protéinurie de moins de 1 g/g compte comme « stable », puisque le filtre n'y est pour rien.
- **Le courant du cœur** : où le courant naît et où il s'arrête se lisent sur P, PR et QRS. Ses jauges ont leurs propres mots et un petit tracé au lieu du tube (`signes`, pour −1, 0 et 1). Absents exprès, car ce sont d'autres idées : infarctus et segment ST, péricardite, axe, QT long.
- **La fabrique du sang** : les réticulocytes disent si la moelle répond, la taille des globules dit ce qui lui manque. « Réticulocytes » n'a pas de « normal » : dans une anémie, un chiffre normal est insuffisant. Absents exprès : seuils de transfusion, surcharge en fer, traitement des hémopathies.
- **Le caillot** : les plaquettes font le bouchon, les facteurs tissent le filet. Plaquettes, temps d'occlusion, fibrinogène, TP et TCA disent ce qui manque ou ce qui ne s'arrête plus. Le TP et le TCA n'ont que des valeurs « normale » et « anormale », la troisième disant pourquoi (facteur V bas, TCA non corrigé). Absents exprès : doses et antidotes des anticoagulants, traitement du PTI, seuils de transfusion, facteurs de risque de la phlébite, embolie pulmonaire.
- **Les nerfs** : un fil va du cerveau au muscle. Coupé au-dessus de la moelle basse, le réflexe perd son frein (vif, Babinski) ; au-dessous, il perd son fil (aboli, muscle qui fond). La carte de la faiblesse et de la sensibilité donne l'étage. Absents exprès : causes des polyneuropathies, traitements au long cours, détail de la myasthénie, électromyogramme, prise en charge de l'AVC.
  - « Faiblesse » et « Sensibilité » ont plus de trois valeurs (−1 à 6) : le jeu en propose trois, la bonne et deux tirées au sort, refaites à chaque passage. `rares` liste les valeurs qui ne servent qu'aux duos. Dans `signes`, le troisième élément est la partie du dessin tracée en épais.
  - La scène (`nerfs.js`) ne montre une conséquence qu'une fois sa jauge connue ; la coupure, elle, se voit dès l'énoncé. Le corps est vu de face : la droite du patient est à gauche de l'image. Dessin à réutiliser pour le futur mini-jeu « La lésion ».
- **Les hormones** : la glande ou son chef, lequel est en panne ? Le chef (TSH, ACTH, FSH) monte quand la glande se tait, sauf si c'est lui qui est en panne. Absents exprès, car ce sont d'autres idées : hormone antidiurétique, hormone de croissance, insuline, calcium et parathyroïdes, adénome à rénine ou aldostérone, traitement du Basedow, nodules froids.
  - `axes` donne les jauges de chaque axe (thyroïde, surrénale, gonades) ; `axe`, dans une situation, un duo ou un geste, dit lequel montrer, ou une liste de jauges pour un cas à cheval sur deux axes. Les autres jauges sont cachées et les colonnes se resserrent (`cadrer` dans `moteur.js`).
  - Un chef a quatre valeurs : freinée, normale, haute, et « inadaptée » (normale ou à peine haute alors que la glande est vide), qui signe une panne du chef.
  - Le quatrième élément d'une `demande` liste les valeurs à ne pas proposer parce qu'elles se défendent aussi dans ce cas (TSH « normale » ou « haute » d'un adénome à TSH, par exemple).
- **Le choc** : tension = débit × résistances. La pompe, le volume, un obstacle ou les tuyaux : quand l'un lâche, les autres compensent, et l'examen le montre. Peau froide : tuyaux serrés, donc débit bas ; les jugulaires et les poumons disent pourquoi. Absents exprès : doses des amines, choix des solutés et des dérivés du sang, antibiothérapie du sepsis, définitions chiffrées, échographie et cathétérisme.
  - Les situations sont rangées pour que la première partie croise les quatre pannes. Avec quatre hémorragies d'affilée, « débit bas, résistances hautes » se devinerait sans comprendre.
  - Quatrième élément d'une demande : les valeurs à ne pas proposer, quand elles se défendent aussi (débit normal ou haut d'un choc septique rempli).
  - La scène (`choc.js`) montre la cause dès l'énoncé (`panne`), et une conséquence seulement une fois sa jauge connue.
- **Le souffle** : le tuyau (les bronches), le soufflet (la commande, les muscles, la cage) ou l'échangeur (l'alvéole et ses vaisseaux), lequel lâche ? Le CO₂ dit si l'air se renouvelle : haut, le soufflet n'y arrive plus ; bas avec un oxygène bas, le soufflet marche et l'échangeur est en cause. Le rein corrige le pH en quelques jours, jamais en quelques heures. Absents exprès : stades GOLD et paliers de l'asthme, traitements de fond, doses d'aérosols et de corticoïdes, indications chiffrées de l'oxygène à domicile, trou anionique et acidoses du rein (« Le filtre du rein »), image des pneumopathies interstitielles au scanner.
  - « Air freiné » : à l'entrée (larynx), non, à la sortie (bronches). « Volume » : la capacité pulmonaire totale. « Transfert » : la DLCO. « O₂ » : la PaO₂, donc normale dans l'anémie et l'intoxication au CO.
  - Une crise d'asthme donne un CO₂ bas ; un CO₂ normal est déjà un signe d'épuisement. Les deux cas sont dans le cours, ainsi que le geste « La crise qui s'épuise ».
  - La scène (`souffle.js`) : le thorax, une loupe sur l'alvéole, le tracé du stéthoscope, la bande de pH. Dessin à reprendre pour les futurs jeux « Le souffle » (spirométrie) et « Le labo » (gaz du sang).
- **L'enquête** (palier 3 des cours qui ont un `arbre`, dessinée par `arbre.js`) : la numération est connue, le joueur choisit l'examen suivant parmi quatre, la bille descend vers le résultat, puis il nomme la cause.
  - `arbre.suivant(vu)` donne l'examen attendu, ou rien quand la cause se déduit. `issues` : les résultats d'un examen sans jauge. `sauf` : les examens qu'on pourrait défendre au même moment, donc jamais proposés comme pièges. `enquete` (dans une situation) : ses résultats ; à plusieurs valeurs, l'une est tirée au sort.
  - Après toute retouche, lancer `arbre.cjs` (même dossier que les autres contrôles) : chaque chemin doit mener à une seule cause, avec trois pièges au moins à chaque étape.
- **Générateur d'ECG** (`mini-jeux/ecg/traces.js`, commun au cours et aux mini-jeux ECG) : aucun tracé n'est dessiné à la main. Un vecteur électrique fait battre le cœur, chaque dérivation en est la projection, et tout est tiré au sort à partir d'une graine. Après toute retouche, lancer `ecg.cjs` (un lecteur indépendant remesure 1 000 tracés) et `courant-contenu.cjs` (les jauges du cours disent ce que montre le tracé), dans `/mnt/project-files/aide-et-cours/controles/`.
  - Réglage `patient` (mini-jeux ECG) : les formes des battements viennent alors de `patients.js`, appris sur 20 914 vrais ECG de PTB-XL et PTB-XL+ (CC BY 4.0, à citer), une population par maladie. Sans ce réglage, donc dans le cours, les tracés sont exactement ceux d'avant. `patients.js` est fabriqué par `exporter.py` : ne pas le retoucher à la main.
  - `criteres.js` lit un tracé comme un médecin (seuils publiés, avec une zone grise entre oui et non). `cas.js` contient les 63 diagnostics : comment les tirer, les signes attendus, les signes permis, où toucher la preuve. `ECG.tirer('blocGauche')` recommence jusqu'à ce que le tracé remplisse ses critères et aucun de ceux d'un autre. `papier.js` dessine les douze dérivations.
  - Contrôles dans `/mnt/project-files/mini-jeux/ecg/controles/` : `identique.cjs` (le cours n'a pas bougé), `rendement.cjs` (combien de tirages par diagnostic, et pourquoi ils sont rejetés), `aveugle.py` (un lecteur indépendant remesure tout), `classeur.py` (un programme entraîné sur les seuls vrais ECG juge les tracés générés).
- `contenu/<cours>-questions.js` est une copie de questions de la banque (la banque entière pèse 30 Mo). Corriger la banque, puis refaire la copie avec `questions-cours.cjs` (`/mnt/project-files/aide-et-cours/controles/`).
- Le cours lit les erreurs du jeu principal dans IndexedDB, sans jamais y écrire. Sa propre progression est dans localStorage (`edn-sprint-cours-<cours>`).
- **Cours proposés d'après les erreurs** (`src/cours.js`, choix de l'auteur, 28 décembre 2026) : trois lignes au plus sur l'écran de départ et sur la pause, et une ligne dans la correction à partir de la troisième erreur sur le même sujet. La partie n'est jamais interrompue.
  - Le tirage est proportionnel aux erreurs. Une erreur perd la moitié de son poids en 7 jours et s'oublie après 28. La mauvaise réponse choisie compte pour moitié. Rien n'est proposé pour une erreur isolée.
  - Un cours réussi (4 sur 5 aux questions finales, champ `reussi`) efface les erreurs d'avant. Un mini-jeu pèse d'autant moins qu'il est su.
  - **Nouveau cours ou nouvelle famille de mini-jeux : ajouter une entrée à `courses`**, puis relire un échantillon des questions reliées (`liens.cjs`) et lancer `cours-proposes.cjs`, tous deux dans `/mnt/project-files/aide-et-cours/controles/`.
- L'historique du joueur garde `card.history` quand la question en a un, pas l'identifiant de la banque.

## 4. Comment le jeu choisit une question

- **Poids d'une question** = probabilité de son objectif aux EDN, partagée entre ses questions, × proximité entre le niveau et la difficulté × priorité aux questions jamais vues. Le niveau oriente le tirage, il ne ferme jamais une partie de la banque.
- **Probabilités** : elles combinent les sujets officiels 2023-2026 et une note par item. Après une nouvelle session, la coder dans `data/annales.txt`, puis lancer `build_model.py`, `build_content.py` et `node tools/build_pertinence.js`.
- **Après une erreur** : une autre question du même objectif revient au bout d'une minute, puis l'originale. Ratée encore, elle s'espace : 5 min, 20 min, 2 h, le lendemain (`relearnSteps`). Les rappels d'erreurs prennent au plus 75 % des tirages.
- **Leçon d'une erreur** (24 décembre 2026, demandée par l'auteur ; `finish` dans `game.js`, `prepareTrueFalse` dans `reponses.js`) :
  - Vrai/faux : la version juste s'affiche sous l'affirmation ratée, puis celle des affirmations pas encore vues. Elle vient de la version opposée écrite dans la carte (`"V texte vrai | texte faux"`), d'où l'intérêt de toujours l'écrire.
  - Mauvaise réponse choisie ou écrite : `contrastFor` rappelle une question dont elle est la bonne réponse (même item, ou même case de notion), quand il y en a une.
  - `markLesson` surligne dans l'explication la phrase qui parle de l'erreur.
  - Bonne réponse affichée (choix de l'auteur, 29 décembre 2026) : au centre de la piste défile la vraie réponse, élément par élément, jamais le nom de l'exercice (« Appariement », « Ordre », « Vrai/Faux »). `solutionParts` (`src/questions.js`) la compose à partir des paires, étapes, colonnes ou affirmations de la carte, chaque affirmation dans sa version juste : inutile de réécrire `answers`. Tout nouveau format y ajoute sa ligne.
  - La correction d'une erreur reste affichée selon sa longueur, 12 s au plus, au lieu de 4,8 s ; au doigt, la toucher la retient.
  - Le champ `rate` de la réponse garde l'empreinte de l'affirmation ou du piège raté : il fait partie du tirage suivant de la carte, si elle revient sous sa forme d'origine (`sampleMissed`).
  - Question suivante liée à l'erreur (`followUpFor`) : quand la mauvaise réponse donnée est la bonne réponse d'une autre question, celle-ci est posée juste après, sauf si elle a été vue depuis moins d'un jour. À sa correction, les deux notions sont mises côte à côte. Sinon, `contrastFor` cite seulement la question.
  - **Décision de l'auteur** : l'apprentissage se fait au moment de la réponse. Ne pas faire revenir plus souvent les mêmes questions pour cela (un retour au bout de 5 min a été essayé puis retiré).
- **Aide progressive** (27 décembre 2026, trois crans choisis par l'auteur ; `helpLevel` dans `progression.js`, `offerHelp` dans `game.js`, `help` de chaque format dans `reponses.js`) :
  - Elle arrive quand le joueur hésite : passé 62 % du temps (`HELP_AT`) et sans geste récent, ou dès 35 % après deux erreurs de suite sur la notion (`helpDelay`).
  - **Elle avance pas à pas** (demande de l'auteur, 29 décembre 2026 : ne pas donner la réponse d'un coup). Un pas toutes les 2,3 s d'hésitation environ (`pace` de chaque format) ; tout geste du joueur relance l'attente. Cran 1 : jusqu'à montrer la réponse (jaune, ou bleu dans les matières jaunes), et le chrono l'attend. Cran 2 : trois indices au plus, la réponse n'est jamais donnée. Cran 3 : rien.
  - Les pas : pièges éteints un à un, celui que le joueur confond d'habitude en dernier (`card.confusion.trap`) ; première lettre, puis deux, trois, la moitié du nom ; zone du curseur ou des deux bornes qui se resserre (moitié, quart, huitième) ; nombre de vraies, ou d'éléments par colonne ; pour l'ordre et les paires, combien sont justes, puis les erreurs reviennent, puis la moitié des mauvais éléments pâlit.
  - Le cran suit l'objectif du programme, pas la question. Réussite avec l'aide : un cran de plus (cran 2 au plus si la réponse a été montrée). Réussite sans aide : cran 3. Erreur : un cran de moins. Matière réussie à plus de 80 % ces derniers temps (moyenne glissante sur 30 réponses, 20 au moins) : ses notions nouvelles commencent au cran 2.
  - **Régression** (demande de l'auteur, 28 décembre 2026) : rien n'est acquis pour toujours. Une notion sue retrouve un coup de pouce après une erreur et la réponse allumée après deux erreurs de suite, même sur une question déjà réussie. Le joueur ne doit jamais rester dans une impasse.
  - Une réponse aidée est enregistrée `ungraded` avec `aide` à 1 (réponse montrée) ou 2 (des indices ont suffi) : moitié des points, ni niveau, ni grade, ni série. Elle revient au rythme d'une erreur (`rememberAided`), sans compter comme une erreur. Tester `wasAided` avant de traiter `ungraded` comme « à ignorer ».
  - Un nouveau format de réponse doit fournir `help(all)` (voir en tête de `reponses.js`). Contrôles : `aide.cjs`, `erreurs-aide.cjs` et `partie.cjs` dans `/mnt/project-files/aide-et-cours/controles/`.
- **Révisions à long terme** : au plus 35 % des tirages.
- **Quand une question revient**, le jeu tire jusqu'à dix fois pour trouver un affichage jamais montré, et peut changer sa forme (choix unique en saisie, choix multiple en vrai/faux, etc.).
- **Le format convient à la réponse** (demande de l'auteur, 28 décembre 2026 ; `formsFor` dans `formes.js`, contrôle `node tools/formats.js`) :
  - Un choix unique ne devient jamais une rafale vrai/faux : la vraie trouvée, tout le reste serait faux. Une rafale vient d'un choix multiple (au moins deux vraies et une fausse, en nombre imprévisible) ou d'affirmations indépendantes.
  - Un seuil, une dose, un délai ou une proportion se règle au curseur (`chiffres.js`), dès la première rencontre sept fois sur dix. L'échelle vient des propositions de la carte ; une fourchette ou un ordre de grandeur accepte plusieurs crans. Jamais de chiffre au clavier.
  - « Environ un tiers », « neuf sur dix » se règlent en pour cent ; un rapport rare (« 1 sur 250 », « 1/160 ») se règle tel quel (`readProportion`, `readOdds`).
  - Le clavier sert à nommer une notion générale du cours : syndrome, score, signe, germe, médicament, examen. La liste est `data/notions.js`, relue à la main, une notion par ligne avec ses autres noms acceptés. Une réponse absente de cette liste reste en choix unique ; pour l'écrire au clavier, l'ajouter à la liste. Les suggestions sont les notions de la même famille.
  - Une liste « que ranger dans… » ou un tri vrai/faux garde un énoncé qui nomme les deux colonnes, jamais une reformulation qui n'en vise qu'une (`neutralStem`). « Premier » ou « dernier » s'entend « dans cette liste » (`rankStem`).
  - Un énoncé qui dicte le geste d'origine (« Relie chaque… », « Trie… », « Classe… ») ne passe jamais tel quel dans une autre forme (signalé par l'auteur le 30 décembre 2026). Une association posée en choix unique devient « Ostéochondrite primitive de hanche : quel âge typique ? » : le nom de la colonne de droite se lit dans l'énoncé (`pairNouns`), sinon il s'écrit dans `data/paires.js` (`ednPaires`). `ednRanks` donne les questions d'ordre qui ne se déduisent pas. `node tools/formats.js` signale toute carte sans nom de colonne.
- **Réponse partielle** (30 décembre 2026 ; `faults` de chaque format dans `reponses.js`, `finish` dans `game.js`) : le seuil de réussite reste à 75 %, mais une réponse comptée juste avec une faute affiche « Presque · 6 justes sur 7 ». Seuls les éléments manqués défilent, à leur bonne place. Un nouveau format à plusieurs éléments fournit `faults()`.
- **Signalement d'un défaut d'affichage** : quand la correction ne touche pas au texte de la question, l'empreinte ne change pas et le signalement resterait. Ajouter la question et la date du retour à `handledReports` (`signalements.js`).
- **Une reformulation est une vraie question** (30 décembre 2026) : le mot interrogatif convient à la réponse (« comment est la C4 ? » pour « Basse », pas « que montre la C4 ? »), et le sujet est nommé. Pas de suite de mots-clés (« Tolérance, ordonnance de 28 jours : quel délai ? ») : 4 196 ont été retirées, chaque carte gardant au moins trois énoncés.
- **Relecture en joueur** (28 décembre 2026) : environ 1 000 pièges absurdes remplacés (« Daltonisme », « Cure thermale », « Couleur des yeux »). Un piège est une réponse qu'un étudiant pourrait donner : même type, même domaine. L'énoncé demande la nature exacte de la réponse, au bon genre : pas de « quelle région ? » pour « Frontal », ni de « combien ? » pour « Semestrielle ».
- **Cinq idées approuvées par l'auteur** (28 décembre 2026) :
  - **Confusions** (`confusions.js`) : une mauvaise réponse choisie ou écrite (champ `faux`) forme une paire avec la bonne. La paire revient dans une autre question où la banque propose déjà ce piège (on sait alors qu'il est faux), au bout de dix minutes au moins, jusqu'à deux réussites à un jour d'écart.
  - **Question bizarre** : le drapeau (ou la touche R) retire la question du tirage et la range dans « À corriger » (`signalements.js`). En recevant la liste, corriger aussi les questions qui ont le même défaut.
  - **Question à l'envers** (`envers.js`) : « Péricardite : quelle description correspond le mieux ? », avec quatre descriptions tirées de la banque. Rien à écrire ni à régénérer : tout est calculé dans le navigateur. Les trois autres descriptions viennent de notions que la banque oppose déjà à la bonne réponse dans un même choix unique, jamais d'une notion de la même famille de noms, et aucune ne cite le nom donné.
  - **« Et si… »** (`data/etsi.js`, `src/etsi.js`) : après une bonne réponse trouvée sans aide, un seul détail du cas change et le joueur dit si la réponse change aussi. Règles d'écriture : la question convient à tous les énoncés de la carte ; quatre choix, dont toujours la réponse de départ ; environ trois réponses sur dix ne changent pas (« = »), sinon « ça change » se devine ; l'explication tient en une phrase. Ratée, la question revient au passage suivant de la carte ; elle ne fait pas perdre la réussite de la carte (champ `etsi`). Environ 6 % des tirages choisissent une carte qui en a une.
  - **Repérage automatique** (`signalements.js`) : les pièges jamais choisis (champ `pieges`) et les questions réussies trop vite (champ `eclair`) s'ajoutent à « À corriger ».
- **Temps de réponse** : calculé sur la longueur du texte et le geste demandé (`roundSeconds` dans `src/game.js`).

Repères du simulateur, 100 questions par jour pendant 10 jours, moyenne de trois tirages (graines 1, 2 et 3). Entre parenthèses, la version 70 mesurée de la même façon :

| Réussite du joueur | Affichage identique | Même énoncé | Même question, toutes formes |
| --- | --- | --- | --- |
| 10 % | 0,0 % (0,8) | 2,9 % (12,1) | 41,4 % (38,9) |
| 30 % | 0,0 % (0,4) | 2,8 % (10,9) | 45,7 % (45,5) |
| 50 % | 0,0 % (0,4) | 1,8 % (7,7) | 43,2 % (41,8) |
| 70 % | 0,0 % (0,4) | 1,2 % (4,9) | 36,1 % (36,1) |
| 90 % | 0,0 % (0,2) | 0,9 % (2,9) | 29,2 % (30,2) |

Un écart d’un point sur « même énoncé » reste dans le bruit : à 10 % de réussite, un tirage isolé va de 3 à 7 %. Pour comparer deux versions, prendre au moins six graines. Les répétitions à l'identique viennent des questions sans déclinaison et des réponses à écrire, qui n'ont que leur énoncé à faire varier : ces dernières gagnent à avoir quatre reformulations. Les vrai/faux sont ceux dont l'énoncé revient le plus souvent, avec d'autres affirmations. Chaque question a maintenant au moins trois énoncés, et 35 641 en ont quatre ou plus (30 décembre 2026). Aucun énoncé ni reformulation n’est commun à deux questions. Toutes les questions sont déclinées. `tools/decliner.py liste saisie 0 100 3` montre les cartes les plus tirées qui ont au plus trois reformulations.

## 5. Écrire une question

Contrôlé par `build_content.py` (le build s'arrête) :

- énoncé de 15 mots au plus ; réponse principale de 6 mots au plus, hors saisie ;
- 2 à 8 indices (« signes ») et 1 discriminant ;
- 3 à 6 paires, 4 à 8 éléments de tri, 3 à 6 affirmations vrai/faux ;
- case parmi `NOTION_KINDS`, identifiant unique, source en `https://`.

À contrôler soi-même ou avec les outils :

- **Pas de fuite.** Les indices s'affichent pendant la manche : aucun mot de la réponse, ni synonyme, ni mot qui la distingue des autres options. Le titre de l'item est masqué automatiquement s'il donne la réponse.
- **Pas de réponse évidente par les mots.** L'énoncé n'écarte pas lui-même un piège (« Hors métastases, quelles tumeurs… » avec « Métastases de mélanome » en piège, signalé par l'auteur le 24 décembre 2026), les pièges ne partagent pas tous un mot absent de la bonne réponse, et inversement. `tools/transparentes.py` en donne la liste.
- **Pas de mot absolu** (toujours, jamais, seul, aucun, systématique…) dans un piège ou une affirmation fausse : le joueur apprendrait à repérer la forme.
- **La bonne réponse n'est pas la plus longue** plus souvent que le hasard, environ 25 % avec quatre options. Trop rarement est aussi un biais.
- **Vrai/faux doublés** : `"V texte vrai | texte faux"`. L'inverse garde les mêmes mots et change le fait décisif.
- **Aucun piège « presque vrai »** : chaque piège est faux selon la source citée.
- **Une seule question par énoncé**, et une réponse du type attendu : pas de « combien sur dix » si la réponse est en %, pas de réponse oui/non sans question oui/non, pas un seul « Non » face à trois « Oui ».
- **Un piège ne doit pas être toujours faux dans toute la banque** : une étiquette vue cinq fois comme piège et jamais comme bonne réponse devient un repère.
- **Pas de doublon** : chercher d'abord si la banque enseigne déjà ce fait.
- **Une donnée qui change** (dose, seuil, calendrier, loi) se vérifie en ligne et porte l'année de sa source. Si deux sources officielles divergent, la correction le signale.

Gabarits d'énoncé, tirés au hasard à chaque affichage : `{a|b}` pour une formulation, `{55-75}` pour un entier, `{7,05-7,20}` pour un décimal. Ne faire varier que ce qui ne décide pas de la réponse, et rester du bon côté du seuil sur toute la plage.

## 6. Pièges connus

- **Ne jamais renommer ni réutiliser l'identifiant d'une question publiée.** L'historique du joueur en dépend. `appliquer.py` range les identifiants retirés dans `data/retirees.json`. Une question remplacée transmet son historique par `historique=`.
- **Le bloc « variantes 2026-12 » des modules** : LISEZ-MOI.txt dit de ne pas l'éditer, car un script le réécrivait. Ce script n'est pas dans le dépôt. Les blocs se modifient désormais directement dans les modules.
- **Reformulations périmées** : la ligne `=` de `tools/variantes/*.txt` recopie l'énoncé et la réponse d'origine. Si la question change, ses reformulations sont ignorées et signalées « périmées » jusqu'à ce qu'elles soient relues et la ligne corrigée.
- **Trois fichiers de questions au plus** (`offline-data.js`, `-2`, `-3`). Au-delà d'environ 54 Mo, le build s'arrête et demande d'en ajouter un quatrième dans `index.html`. Le découpage à 18 Mo venait d'une limite de copie qui n'existe plus avec git ; il reste utile, car GitHub signale les fichiers de plus de 50 Mio.
- **Une contradiction entre deux questions** est la première source d'erreurs trouvée lors des relectures. Avant de corriger un chiffre, chercher toutes les questions qui le citent, corrections comprises.

### Sauvegarde

- Chaque réponse est une fiche dans IndexedDB (base `edn-sprint`, magasin `reponses`). L'ancienne clé `edn-sprint-pilot-v1` de localStorage est migrée au premier lancement, puis sert de secours.
- Un nouveau champ dans une réponse doit être ajouté à `cleanAttempt`, sinon il est perdu à la relecture. Appeler `store([réponses modifiées])`.
- La lecture est asynchrone : attendre `saveReady` avant de démarrer une partie.
- La sauvegarde est liée à l'adresse du site. Ouvrir le fichier local et le site en ligne donne deux progressions distinctes : passer par Exporter puis Importer. À l'inverse, tous les sites d'un même `nom.github.io` la partagent, version d'essai comprise.

Détail : section « Sauvegarde » de LISEZ-MOI.txt.

## 7. Qualité du contenu : ce qui est vérifié et ce qui ne l'est pas

Les questions ont été écrites avec des modèles de langage. **Aucun médecin n'a relu l'ensemble.**

- **Relu** : cohérence interne, doses (203 questions), échantillon de 230 questions au hasard, contradictions entre questions proches, au 7 décembre 2026. La banque comptait alors environ 24 600 questions. Les 8 506 questions de la v70 n'ont pas toutes été comparées à leur source.
- **Relu le 22 décembre 2026** (relecture par modèle de langage, 54 questions corrigées, liste dans LISEZ-MOI.txt) : vaccins et tétanos comparés au calendrier vaccinal 2026 et au tableau du HCSP ; item 331 comparé à un résumé des recommandations de réanimation 2025 ; les 3 353 questions chiffrées de la v70 lues une par une, avec recherche en ligne pour celles qui semblaient douteuses.
- **Seconde relecture du 22 décembre 2026** (même méthode) : les 5 077 questions de la v70 sans donnée chiffrée, lues une par une. 22 questions corrigées, dont une seule où la réponse attendue était fausse, et 199 étiquettes d'indice trompeuses remplacées. Toute la v70 a donc été lue une fois.
- **Vérifié en ligne** en décembre 2026 : une quinzaine de recommandations récentes, listées dans LISEZ-MOI.txt (v69).
- **Non vérifié** : les fiches LiSA, qui demandent un compte UNESS ; la plupart des questions d'avant la v70. Du calendrier vaccinal 2026, le texte complet n'a pas pu être lu pour la varicelle, le zona, le VRS et les populations particulières (résumés seulement).
- **Sources à préciser** : environ 72 % des questions renvoient à la page d'accueil d'un organisme (HAS, collège, société savante), pas à la page exacte du fait. Le lien indique qui fait autorité ; il ne prouve pas la réponse.
- **Pièges trop proches** : dans une vingtaine de questions à choix multiples d'avant la v70, deux pièges disent presque la même chose (par exemple crist-ppca-ttt, « Allopurinol » et « Allopurinol d'emblée »). Ce n'est pas une erreur, mais la question en devient plus facile.
- **Biais de forme restant** : la bonne réponse est la plus longue dans environ un tiers des questions de la v70, contre un quart au hasard. `fuites.py` signale aussi 19 énoncés qui contiennent un mot de leur réponse, jugés bénins.
- **Images** : 183 objectifs « contenu multimédia » sont testés par une description, car le jeu n'affiche aucune image médicale.

## 8. Mettre en ligne sur GitHub Pages

Le jeu est prêt pour un site statique : chemins relatifs, aucune requête externe, noms de fichiers en minuscules. Testé sous Chrome en HTTP dans un sous-dossier, comme `nom.github.io/depot/`.

1. Fait le 22 décembre 2026 : le dépôt est public (<https://github.com/Thomas-Wahl/EDN-Sprint>) et le site activé (<https://thomas-wahl.github.io/EDN-Sprint/>, étape 2 faite). Chaque envoi sur `main` met le site à jour en quelques minutes. Pour l'envoyer ailleurs, utiliser git ou GitHub Desktop. L'envoi par la page web de GitHub se limite à 25 Mio par fichier et convient mal à plusieurs centaines de fichiers.
2. Dans Settings, Pages, choisir la branche `main` et le dossier racine.
3. Garder `.nojekyll`, qui évite un traitement inutile du site.

Repères : le dossier pèse environ 120 Mo, pour 1 Go au plus par site. Une première visite télécharge environ 6 Mo compressés avant de pouvoir jouer, puis 6 Mo en arrière-plan. La limite indicative est de 100 Go par mois. Sources : [limites de GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits), [fichiers volumineux](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github).

**Historique git** : chaque reconstruction réécrit une centaine de Mo, soit jusqu'à 15 Mo compressés par version enregistrée. Regrouper les ajouts de questions dans peu de versions, sinon le dépôt grossit vite.

**Avant de rendre le dépôt public**

- Utiliser l'adresse e-mail `noreply` de GitHub pour les versions enregistrées : l'adresse de l'auteur est visible dans l'historique public ([réglage](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/blocking-command-line-pushes-that-expose-your-personal-email-address)).
- Choisir une licence. Sans fichier `LICENSE`, personne n'a le droit de réutiliser le contenu.
- Garder l'avertissement du README : outil de révision, pas une référence médicale.
- Ne jamais enregistrer une progression exportée (`edn-sprint-progression*.json`, déjà dans `.gitignore`).

Le contrôle du 22 décembre 2026 n'a trouvé ni mot de passe, ni clé, ni adresse e-mail. Le pseudonyme de l'auteur apparaît dans quelques commentaires et dans LISEZ-MOI.txt. `referentiel.json` contient 43 comptages d'items tirés d'une analyse tierce (RÉFOUA), avec sa source. Les questions n'ont pas été comparées automatiquement aux énoncés des annales.

## 9. Reste à faire

Par ordre d'intérêt :

1. **Changer le numéro de version à chaque publication** : `index.html` ajoute `?v=20261224` aux adresses des scripts et de la feuille de style, pour qu'un navigateur ne mélange pas anciens et nouveaux fichiers. Remplacer ce numéro partout dans `index.html` et dans les pages de `mini-jeux/` quand le code ou les questions changent. Oublié, il ne casse rien : le navigateur peut seulement garder d'anciens fichiers environ dix minutes.
2. **Tester sous Safari et Firefox**, ordinateur et téléphone. Seul Chrome a été testé, le téléphone par simulation (de 360×640 à 430×932, et 844×390).
3. **Vérifier l'exactitude** : un sondage par un médecin, puis les questions d'avant la v70. Remplacer aussi les sources génériques par la page exacte.
4. **Coder la prochaine session des EDN** dans `data/annales.txt`.
5. **Corriger et varier plutôt qu'ajouter** : sur les objectifs fréquents, environ 4 idées sur 10 sont déjà dans la banque. Écrire des reformulations pour les questions qui n'en ont pas encore, en commençant par les plus tirées.
6. **Mini-jeux thématiques** : en ligne, trois jeux sur les vaccins, deux sur l'ECG, un sur l'auscultation, un sur l'examen neurologique et 50 sur les médicaments en quinze familles (30 décembre 2026). Suite : La composition, troisième jeu ECG, une fois l'avis de l'auteur reçu sur les deux premiers ; puis les autres familles (cancer : cibles, hormones, immunité ; digestion ; hormones…).
7. **Synchroniser la progression entre appareils** : aujourd'hui, Exporter puis Importer.
