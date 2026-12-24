# EDN Sprint : plan des mini-jeux thématiques

Plan du 7 décembre 2026. La banque a grossi depuis (24 660 cartes à cette date).

**État au 25 décembre 2026** : les vaccins sont faits, sous une autre forme que celle décrite ici. L'auteur a écarté le moteur commun de séries, les distracteurs et le renvoi des erreurs vers le jeu principal : chaque mini-jeu a son gameplay, sa musique et sa progression. Les règles à suivre sont dans [PASSATION.md](../PASSATION.md), section « Mini-jeux ». Ce document reste utile pour choisir les thèmes et leur contenu. Prochain thème choisi : médicaments par classe.

## Résumé

Quatorze catégories du programme méritent un mini-jeu exhaustif ; cinq sont prioritaires : médicaments par classe, valeurs biologiques, scores et classifications, vaccins, et un simulateur d'ECG. Ces cinq-là touchent environ 1 100 objectifs du programme sur 4 879, dont environ 640 de rang A ; les quatorze ensemble en touchent environ 1 780 (990 de rang A).

- **Démarrer par un moteur commun « série exhaustive »** piloté par des tables (une ligne par entité, une colonne par attribut). Une seule table de médicaments génère à elle seule les questions « DCI → classe → sous-classe → effet indésirable » et « citez toutes les DCI de la classe X ».
- **Pilote conseillé : vaccins** (petit, liste fermée, fort rendement), puis **médicaments de l'item 330** (17 classes nommées par le programme, environ 250 DCI).
- **L'ECG est le plus coûteux** : il faut un générateur de tracés en SVG pour éviter toute image sous droits. C'est le seul mode réellement visuel à court terme.
- **L'imagerie et la dermatologie** (183 objectifs « contenu multimédia ») passent en dernier : sans banque d'images libre, on se limite aux signes décrits.

Chaque mini-jeu garde la philosophie du jeu : réponses courtes, validation instantanée, pas de dossier progressif ni de TCS. Les erreurs commises dans un mini-jeu alimentent le module des erreurs principal.

## Méthode de chiffrage

Les tailles viennent de deux comptages faits le 7 décembre 2026 sur la copie du dossier EDN-Sprint, complétés par une estimation de la liste exhaustive quand le programme ne nomme pas chaque élément.

1. **Objectifs touchés** : recherche par mots-clés dans les intitulés des 4 879 objectifs de `couverture.csv` (par exemple « ECG », « score », « classification », « vaccin », noms de classes thérapeutiques). Un objectif peut compter dans plusieurs catégories. Les 183 objectifs de rubrique « Contenu multimédia » sont comptés à part.
2. **Ce que la banque contient déjà** : recherche dans les 24 660 cartes de `relations.json` (énoncé, réponses, options, explication). Exemples : 120 scores ou classifications nommés, environ 230 DCI reconnaissables par leur suffixe, 65 genres de micro-organismes, 2 590 cartes qui citent une valeur biologique avec son unité, 944 cartes qui parlent d'ECG.
3. **Taille de la liste exhaustive** : ce que le programme impose (les 17 classes de l'item 330, la liste des maladies à déclaration obligatoire, le calendrier vaccinal) plus ce que la banque montre déjà comme tombable. Les chiffres marqués « ≈ » sont des ordres de grandeur à confirmer au moment de remplir les tables.

La difficulté est notée sur trois niveaux : faible (une table à remplir, moteur commun suffisant), moyenne (grosse table ou mécanique spécifique), élevée (générateur graphique ou images à sourcer).

## Vue d'ensemble des 14 mini-jeux

Le tableau est trié par priorité puis par intérêt. « Objectifs » = intitulés du programme touchés par la catégorie (dont rang A).

| Priorité | Mini-jeu | Objectifs (dont A) | Liste exhaustive estimée | Intérêt EDN | Difficulté |
| --- | --- | --- | --- | --- | --- |
| P1 | 1. Médicaments par classe | 421 (252) | 17 classes de l'item 330 + ≈ 15 autres familles ; ≈ 80 sous-classes ; ≈ 250 à 300 DCI | Très fort | Moyenne |
| P1 | 2. Valeurs biologiques et seuils | 230 (150) | ≈ 120 paramètres, ≈ 250 seuils décisionnels, 5 liquides biologiques | Très fort | Faible à moyenne |
| P1 | 3. Scores et classifications | 356 (188) | ≈ 130 à 150 scores nommés (120 déjà dans la banque) | Fort | Moyenne |
| P1 | 4. Vaccins et calendrier vaccinal | 24 (19) | ≈ 18 valences, ≈ 25 rendez-vous du calendrier, rattrapages et contre-indications | Fort | Faible |
| P1 | 5. Simulateur d'ECG | 102 (62) | ≈ 35 tracés types | Très fort | Élevée |
| P2 | 6. Germes et antibiothérapie probabiliste | 130 (76) | ≈ 65 genres, ≈ 45 situations probabilistes, ≈ 40 molécules | Très fort | Moyenne |
| P2 | 7. Intoxications et antidotes | 34 (19) | ≈ 25 paires toxique → antidote | Fort | Faible |
| P2 | 8. Délais, âges et jalons | 95 (42) | ≈ 200 jalons (développement, grossesse, délais légaux, fenêtres thérapeutiques) | Fort | Faible |
| P2 | 9. Listes légales fermées | 43 (22) | ≈ 37 maladies à déclaration obligatoire, certificats, ALD, accidents du travail | Moyen | Faible |
| P2 | 10. Localisation neurologique | 44 (20) | 12 paires crâniennes, ≈ 15 racines, ≈ 8 territoires artériels, ≈ 8 champs visuels | Fort | Moyenne |
| P2 | 11. Transfusion et compatibilités | 12 (7) | 4 groupes ABO × 3 produits, ≈ 10 qualifications, ≈ 8 complications | Moyen | Faible |
| P3 | 12. Imagerie et iconographie décrites | 183 multimédia (89) + 197 imagerie (78) | ≈ 120 images types (radio, scanner, IRM, photos dermatologiques) | Fort | Élevée |
| P3 | 13. Génétique : modes de transmission | 50 (24) | ≈ 40 maladies au programme | Moyen | Faible |
| P3 | 14. Épidémiologie : ordres de grandeur | 198 (51) | ≈ 100 chiffres clés | Faible à moyen | Faible |

Catégories écartées : les signes éponymes (5 objectifs seulement, déjà bien couverts par la banque) et la LCA (sa part a été réduite volontairement).

## Fiches détaillées : priorité 1

### 1. Médicaments par classe

- **Intérêt** : l'item 330 impose 17 classes avec mécanisme, indications, effets indésirables, interactions et surveillance ; les médicaments reviennent ensuite dans presque tous les items de prise en charge (421 objectifs). C'est la notion la plus transversale du programme.
- **Liste exhaustive** : les 17 classes de l'item 330 (AINS et corticoïdes, diurétiques, bêtabloquants, système rénine-angiotensine, inhibiteurs calciques, antiagrégants, héparines, AVK et AOD, benzodiazépines, ISRS, antipsychotiques, antiépileptiques, hypolipémiants, insulines, antidiabétiques, antalgiques non opioïdes et opioïdes), plus ≈ 15 familles citées ailleurs : antibiotiques, antiviraux, antifongiques, antiparasitaires, anticancéreux, immunosuppresseurs et biothérapies, antiarythmiques, dérivés nitrés, IPP, bronchodilatateurs et corticoïdes inhalés, thymorégulateurs, autres antidépresseurs, antiparkinsoniens, traitements de l'ostéoporose, hypouricémiants. Soit ≈ 80 sous-classes et ≈ 250 à 300 DCI ; la banque en cite déjà ≈ 230.
- **Mécaniques** :
  - Cascade : « Ramipril » → classe → sous-classe → mécanisme → effet indésirable cardinal → contre-indication. On ne descend d'un étage que si le précédent est juste.
  - « Citez toutes les DCI de la sous-classe X au programme » : saisie libre avec autocomplétion sur le lexique fermé, compteur x/N, validation instantanée de chaque entrée, les oubliées affichées à la fin.
  - Sens inverse : effet indésirable → classe (« toux sèche » → IEC), suffixe → classe (« -sartan »), intrus dans une liste, paires d'interactions dangereuses.
  - Série exhaustive : la classe est « finie » quand chaque DCI a été validée deux fois de suite sans erreur.
- **Sources** : référentiel national de pharmacologie médicale (item 330), référentiels des collèges de spécialité pour les familles hors item 330, base de données publique des médicaments et ANSM pour les RCP.
- **Difficulté** : moyenne. Le moteur est simple ; le coût est la table (≈ 300 lignes × 10 colonnes) à remplir et vérifier.
- **Priorité** : P1, deuxième mini-jeu à construire, en commençant par les 17 classes de l'item 330.

### 2. Valeurs biologiques et seuils

- **Intérêt** : 230 objectifs (150 de rang A) demandent d'interpréter un bilan ; 2 590 cartes de la banque contiennent déjà une valeur chiffrée, preuve que c'est très tombable. Les seuils sont aussi le savoir le plus utile en garde.
- **Liste exhaustive** : ≈ 120 paramètres répartis en bilans (ionogramme et fonction rénale, hémogramme, hémostase, bilan hépatique, gaz du sang, glycémie et HbA1c, lipides, thyroïde, marqueurs cardiaques, inflammation, fer et vitamines, urines), ≈ 250 seuils décisionnels (DFG par stade, D-dimères ajustés à l'âge, LDL cibles par niveau de risque, kaliémie menant à l'ECG…) et 5 liquides biologiques (LCR, plèvre, ascite, liquide articulaire, ECBU).
- **Mécaniques** :
  - Curseur sur la valeur normale ou le seuil (mode « slider » déjà dans le jeu).
  - Flash « bas, normal ou haut » sur une valeur affichée, en série chronométrée.
  - Cascade : « Na 124 mmol/L » → anomalie → première question à se poser → étiologies.
  - « Trouvez l'anomalie » : un bilan complet avec une ou deux valeurs fausses, à toucher.
  - Série exhaustive par bilan : tout l'ionogramme, tout l'hémogramme, etc.
- **Sources** : référentiels des collèges (néphrologie, hématologie, biochimie, endocrinologie), recommandations HAS pour les seuils. Les normes varient selon les laboratoires : ne garder que les valeurs et seuils que les collèges écrivent, et signaler les divergences comme dans le guide des litiges.
- **Difficulté** : faible à moyenne. Table compacte ; attention aux unités (mmol/L et g/L).
- **Priorité** : P1, troisième mini-jeu.

### 3. Scores et classifications

- **Intérêt** : 356 objectifs citent un score, une classification ou un stade ; les concepteurs adorent « quel score ? » et « quel seuil fait changer la conduite ? ». La banque cite déjà 120 scores nommés (Glasgow, Wells, Child-Pugh, CHA2DS2-VASc, McIsaac, NYHA, KDIGO, TNM, Breslow, AGGIR…).
- **Liste exhaustive** : ≈ 130 à 150 scores et classifications, chacun avec ce qu'il évalue, ses composantes (souvent 4 à 8), ses seuils et la conduite qui en découle.
- **Mécaniques** :
  - Cascade : nom → ce qu'il évalue → seuil → conduite.
  - « Citez les items du score X » avec compteur x/N.
  - Calcul éclair : une vignette de deux lignes, le joueur donne le score (entrée numérique).
  - Sens inverse : situation clinique → quel score utiliser.
- **Sources** : référentiels des collèges, recommandations HAS et sociétés savantes. Les versions divergentes (McIsaac et Centor, par exemple) suivent les règles du guide des litiges.
- **Difficulté** : moyenne (beaucoup de scores à décomposer).
- **Priorité** : P1, quatrième mini-jeu.

### 4. Vaccins et calendrier vaccinal

- **Intérêt** : petit domaine (24 objectifs) mais presque tout en rang A, très chiffré et très tombé (âges, rappels, vaccins vivants, obligations, professionnels de santé).
- **Liste exhaustive** : ≈ 18 valences, ≈ 25 rendez-vous du calendrier (nourrisson, enfant, adolescent, adulte, sujet âgé), populations particulières, contre-indications des vaccins vivants, règles de rattrapage. La liste des vaccins obligatoires a été élargie aux méningocoques en 2025, à vérifier dans le calendrier en vigueur au moment de remplir la table.
- **Mécaniques** : frise du calendrier à remplir (placer les valences aux bons âges), flash « vivant ou inactivé », « citez tous les vaccins obligatoires », cascade de rattrapage.
- **Sources** : calendrier des vaccinations et recommandations vaccinales du ministère de la Santé (révisé chaque année), avis de la HAS, référentiel de maladies infectieuses.
- **Difficulté** : faible.
- **Priorité** : P1, **pilote** idéal pour éprouver le moteur commun sur une petite table.

### 5. Simulateur d'ECG

- **Intérêt** : 102 objectifs (62 de rang A) dans les items 230 à 237, 267-268, 339 et 342 ; c'est l'examen le plus prescrit en garde et les anomalies « à ne pas rater » sont en nombre fini.
- **Liste exhaustive** : ≈ 35 tracés : ECG normal, troubles du rythme (FA, flutter, tachycardie jonctionnelle, Wolff-Parkinson-White, TV, FV, torsade de pointes, extrasystoles), troubles de conduction (BAV 1, 2 de type 1 et 2, 3, blocs de branche, hémiblocs), SCA ST+ par territoire avec miroir, SCA sans ST+, onde Q, péricardite par stade, hyper- et hypokaliémie, hyper- et hypocalcémie, QT long, Brugada, HVG, embolie pulmonaire, pacemaker.
- **Mécaniques** :
  - Lecture systématique en cascade : rythme → fréquence → axe → PR → QRS → ST → QT → diagnostic.
  - Toucher la dérivation anormale (sus-décalage, miroir) pour donner le territoire.
  - Mode flash de 5 secondes : tracé → diagnostic.
  - Variantes infinies : chaque tracé est généré avec fréquence, amplitude et bruit aléatoires, ce qui casse la mémorisation de l'image.
- **Sources** : référentiel du collège de cardiologie (items 231-232), recommandations ESC. Les tracés sont générés en SVG par un modèle paramétrique du complexe PQRST projeté sur 12 dérivations, donc sans image sous droits.
- **Difficulté** : élevée (générateur à écrire et à faire valider visuellement par l'auteur, tracé par tracé).
- **Priorité** : P1 par l'intérêt, mais à lancer après le moteur commun car il demande son propre rendu.

## Fiches détaillées : priorités 2 et 3

### 6. Germes et antibiothérapie probabiliste

- **Intérêt** : 130 objectifs (76 de rang A) ; l'antibiothérapie probabiliste est une question favorite des concepteurs et un réflexe quotidien d'interne.
- **Liste exhaustive** : ≈ 65 genres déjà cités dans la banque (bactéries, virus, champignons, parasites), ≈ 45 situations cliniques avec germes attendus et traitement de première intention (pneumonie, pyélonéphrite, méningite, érysipèle, endocardite…), ≈ 40 molécules anti-infectieuses (partagées avec le mini-jeu 1).
- **Mécaniques** : cascade germe → Gram et forme → réservoir → antibiotique de référence ; situation → « citez les germes » → molécule probabiliste → durée ; carte de résistances naturelles (grille germe × antibiotique à cocher).
- **Sources** : référentiel du collège des enseignants de maladies infectieuses (ECN.Pilly), recommandations SPILF et HAS.
- **Difficulté** : moyenne. **Priorité** : P2, premier après les cinq P1 car il réutilise la table des antibiotiques.

### 7. Intoxications et antidotes

- **Intérêt** : 34 objectifs (19 de rang A) ; liste courte, réponses courtes, typique d'une carte à apprendre par cœur.
- **Liste exhaustive** : ≈ 25 paires toxique → antidote (paracétamol → N-acétylcystéine, opiacés → naloxone, AVK → vitamine K et CCP…), avec seuil ou signe d'alerte.
- **Mécaniques** : appariement en série (mode « match » existant), cascade toxique → syndrome → antidote → surveillance.
- **Sources** : référentiel de médecine d'urgence et de pharmacologie, recommandations des centres antipoison.
- **Difficulté** : faible. **Priorité** : P2, intégrable comme une sous-série du mini-jeu 1.

### 8. Délais, âges et jalons

- **Intérêt** : 95 objectifs (42 de rang A) reposent sur un chiffre de temps : développement psychomoteur, suivi de grossesse (échographies, dépistages), délais légaux (IVG, déclarations, accident du travail), fenêtres thérapeutiques (thrombolyse, thrombectomie), durées de traitement.
- **Liste exhaustive** : ≈ 200 jalons.
- **Mécaniques** : frise à compléter, curseur sur l'âge ou le délai, tri chronologique (mode « order » existant), série par frise (« le nourrisson de 0 à 2 ans », « la grossesse »).
- **Sources** : référentiels de pédiatrie et de gynécologie-obstétrique, textes réglementaires, HAS.
- **Difficulté** : faible. **Priorité** : P2.

### 9. Listes légales fermées

- **Intérêt** : 43 objectifs ; ce sont des listes finies parfaites pour « citez tous les… ».
- **Liste exhaustive** : ≈ 37 maladies à déclaration obligatoire (liste Santé publique France à jour), types de certificats, critères d'ALD, déclarations d'accident du travail et de maladie professionnelle, soins sans consentement.
- **Mécaniques** : « citez toutes les MDO » avec compteur, vrai ou faux en série, cascade situation → démarche → délai → destinataire.
- **Sources** : Santé publique France, Code de la santé publique, référentiel de médecine légale et de santé au travail.
- **Difficulté** : faible. **Priorité** : P2.

### 10. Localisation neurologique

- **Intérêt** : 44 objectifs ; savoir localiser une lésion structure toute la neurologie et l'ophtalmologie.
- **Liste exhaustive** : 12 paires crâniennes, ≈ 15 racines (territoire sensitif, muscle, réflexe), ≈ 8 territoires artériels cérébraux, ≈ 8 atteintes du champ visuel.
- **Mécaniques** : déficit → racine ou nerf, schéma SVG cliquable (dermatomes, champ visuel), cascade signe → niveau → structure.
- **Sources** : référentiels de neurologie (CEN) et d'ophtalmologie.
- **Difficulté** : moyenne (schémas SVG à dessiner). **Priorité** : P2.

### 11. Transfusion et compatibilités

- **Intérêt** : 12 objectifs (7 de rang A) ; la compatibilité ABO-Rh est un piège classique.
- **Liste exhaustive** : 4 groupes ABO × 3 produits (globules rouges, plasma, plaquettes) et le rhésus, ≈ 10 qualifications et transformations, ≈ 8 complications.
- **Mécaniques** : grille de compatibilité donneur × receveur à remplir, cascade réaction → complication → conduite.
- **Sources** : référentiel d'hématologie, recommandations HAS sur la transfusion.
- **Difficulté** : faible. **Priorité** : P2.

### 12. Imagerie et iconographie décrites

- **Intérêt** : 183 objectifs « contenu multimédia » (89 de rang A) et 197 objectifs d'imagerie ; aux EDN ces questions s'appuient sur des images.
- **Liste exhaustive** : ≈ 120 images types (radiographies de thorax, scanners cérébraux, IRM rachidiennes, photographies dermatologiques et ORL…).
- **Mécaniques** : sans images, « signes décrits » (les 3 signes TDM d'une péritonite, l'aspect radiographique d'une coxarthrose) et appariement signe → diagnostic. Avec images : reconnaissance flash.
- **Sources** : référentiels des collèges ; images sous licence libre uniquement (Wikimedia Commons en CC BY ou CC BY-SA), schémas SVG maison pour la radiographie de thorax.
- **Difficulté** : élevée (droits d'auteur, poids du jeu hors ligne). **Priorité** : P3, en commençant par la version « signes décrits ».

### 13. Génétique : modes de transmission

- **Intérêt** : 50 objectifs ; question fermée et rapide.
- **Liste exhaustive** : ≈ 40 maladies au programme avec leur mode (autosomique dominant ou récessif, lié à l'X, mitochondrial) et le gène phare.
- **Mécaniques** : tri en 4 colonnes (mode « sort » existant), série exhaustive.
- **Sources** : référentiel de génétique médicale, Orphanet.
- **Difficulté** : faible. **Priorité** : P3.

### 14. Épidémiologie : ordres de grandeur

- **Intérêt** : 198 objectifs mais seulement 51 de rang A, et les chiffres vieillissent vite.
- **Liste exhaustive** : ≈ 100 chiffres clés (premières causes de mortalité, cancers les plus fréquents, prévalences des maladies chroniques).
- **Mécaniques** : classer par fréquence, plus ou moins fréquent, curseur sur un ordre de grandeur.
- **Sources** : Santé publique France, INCa, Inserm-CépiDc.
- **Difficulté** : faible. **Priorité** : P3, à garder en fin de liste.

## Mécaniques communes

Un seul moteur sert les 14 mini-jeux : chaque mini-jeu est une **table** (une ligne par entité, une colonne par attribut) et le moteur fabrique les questions à partir des colonnes. Ajouter une classe de médicaments revient à ajouter des lignes, sans rédiger de cartes.

| Mécanique | Principe | Mini-jeux concernés |
| --- | --- | --- |
| Cascade | On descend d'un attribut au suivant (DCI → classe → sous-classe → effet indésirable) ; une erreur arrête la cascade et montre la réponse | 1, 2, 3, 5, 6, 7, 9, 10, 11 |
| « Citez tous les… » | Saisie libre avec autocomplétion sur un lexique fermé, compteur x/N, chaque entrée validée aussitôt, les oubliées montrées à la fin | 1, 3, 4, 6, 9 |
| Série exhaustive | Un paquet fini (une classe, un bilan) avec barre de progression ; les erreurs reviennent dans la série jusqu'à 100 % | Tous |
| Sens inverse | La même table interrogée depuis l'autre colonne (effet indésirable → classe, situation → score) | 1, 3, 6, 7 |
| Curseur et frise | Placer une valeur, un âge ou un délai (réutilise le mode « slider ») | 2, 4, 8, 14 |
| Grille à cocher | Deux axes à croiser (germe × antibiotique, donneur × receveur) | 6, 11 |
| Flash chronométré | Réponse en quelques secondes pour automatiser (bas, normal, haut ; tracé → diagnostic) | 2, 5, 12 |

Trois règles tiennent la philosophie du jeu :

- **Réponses courtes et validation instantanée**, comme dans la banque : pas de bouton Valider en fin de liste, pas de dossier progressif.
- **Lien avec le module des erreurs** : chaque ligne de table porte l'identifiant d'objectif du programme ; une erreur dans un mini-jeu crée un rappel dans le module des erreurs, et la couverture par objectif compte les mini-jeux.
- **Variantes automatiques** : la cascade, le sens inverse et l'ordre aléatoire des étages donnent plusieurs formes de la même connaissance, ce qui répond au problème de répétition relevé dans l'évaluation de la banque.

## Feuille de route proposée

Cinq étapes, chacune jouable avant de passer à la suivante. Le contenu des tables est le travail principal ; le code ne se fait qu'une fois.

1. **Moteur commun et pilote vaccins** : format de table, générateur de questions (cascade, « citez tous », série exhaustive, sens inverse), écran de mode alternatif, lien avec le module des erreurs. Table vaccins remplie et vérifiée. L'auteur joue et valide le format.
2. **Médicaments** : les 17 classes de l'item 330 d'abord, puis les antidotes (mini-jeu 7) et les autres familles.
3. **Biologie puis scores** : bilans par bilan, puis scores par spécialité.
4. **Simulateur d'ECG** : générateur SVG, validation tracé par tracé par l'auteur, puis lecture en cascade.
5. **Priorités 2 puis 3** : germes et antibiotiques, délais et jalons, listes légales, localisation neurologique, transfusion, puis imagerie décrite, génétique et épidémiologie.

Cette feuille de route ne touche pas à la banque en cours de modification : les mini-jeux vivent dans leurs propres fichiers de données.

## Points à trancher par l'auteur

- [ ] Accès : mini-jeux dans un menu séparé, ou aussi mélangés aux tirages de la course principale ?
- [ ] Périmètre des médicaments : seulement les DCI citées dans les référentiels (≈ 250 à 300), ou une liste plus large ?
- [ ] « Citez tous les… » : saisie libre au clavier avec autocomplétion, ou choix dans une grille de propositions (plus rapide, moins exigeant) ?
- [ ] Imagerie : accepter des images sous licence libre (poids du jeu hors ligne, crédits à afficher) ou rester sur les signes décrits ?
- [ ] L'ECG passe-t-il avant la biologie et les scores, vu son intérêt, malgré son coût ?
- [ ] Ancien site de révision de l'auteur : peut-on récupérer ses listes ou son déroulé pour gagner du temps ?
