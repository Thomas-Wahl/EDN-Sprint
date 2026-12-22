# Litiges des annales EDN : guide de rédaction et incohérences des sources

État au 4 décembre 2026. Certaines lignes ont pu être dépassées depuis : vérifier la recommandation en vigueur avant de corriger une carte.

Les 16 sujets officiels 2023-2026 contiennent plusieurs centaines de propositions discutables, mais aucune liste publique de questions annulées n'existe : le CNG ne publie ni corrigé ni neutralisation. Ce recensement repose donc sur une relecture des sujets eux-mêmes, et il en tire 15 règles de rédaction et 30 points où les sources officielles divergent.

## Méthode et sources

- **Sujets lus** : les 12 épreuves cliniques et les 4 épreuves LCA de 2023 à 2026, dans les PDF officiels du CNG listés dans `data/annales.txt`. Chaque question a été relue selon six types de défaut : formulation ambiguë, réponse dépendant de la source, hors programme, donnée erronée ou manquante, distracteur presque vrai, QROC à plusieurs libellés.
- **Plaintes publiques** : la presse ne rapporte qu'un incident, l'annulation de la première épreuve d'octobre 2025 pour panne de tablettes, reprogrammée le 24 octobre avec un sujet de secours ([communiqué CNG](https://www.cng.sante.fr/documents/communique-presse-21-octobre-2025), [L'Étudiant](https://www.letudiant.fr/etudes/medecine-sante/medecine-un-etudiant-sur-deux-etait-en-pleurs-apres-lannulation-dune-epreuve-des-edn.html)). Aucun article ne cite de question annulée pour son contenu.
- **Corrigés** : tous les corrigés en ligne sont officieux. RÉFOUA et edn.chat écrivent que la fiche LiSA « fait foi » quand elle tranche ([RÉFOUA](https://refoua.fr/guides/annales-edn-2026-sujets-corriges), [edn.chat](https://www.edn.chat/annales-edn)).
- **LiSA** : le référentiel est né d'une demande de l'ANEMF face aux discordances entre collèges. Il est mis à jour par millésime ; le millésime 2026 a été arrêté en octobre 2025 ([UNESS, Rencontres 2024](https://www.uness.fr/sites/default/files/inline-files/At%206.Rencontres%20UNESS%202024-%20LiSA.pdf)).

**Limite** : la relecture a été faite sur le texte des PDF, sans les images ni les clés officielles. Une ligne du tableau suivant signale un risque de contestation, pas une annulation prouvée. Les signalements jugés faux après vérification ont été écartés.

## Recensement des litiges, 2023-2026

Les défauts les plus fréquents sont, dans l'ordre : un nombre de réponses imposé alors que d'autres propositions sont défendables, un mot flou (« principal », « en priorité », « le plus adapté »), une recommandation qui a changé, et une QROC qui admet plusieurs libellés. Le tableau garde les cas les plus solides, classés par session. Les items viennent du codage de `annales.txt`.

| Session | Question | Items | Défaut relevé | Type |
| --- | --- | --- | --- | --- |
| 2026 UC3 | DP1 | 312 | Tumeur de 11 mm classée pT1b alors que pT1c couvre 10-20 mm (TNM 8e éd.) | Donnée erronée |
| 2026 UC3 | DP13 Q3 | 132, 108 | Consigne « deux éléments » sous l'en-tête « une ou plusieurs réponses » | Consigne |
| 2026 UC3 | DP13 Q2 | 132 | Corps de Lewy proposé parmi les causes « secondaires » de trouble neurocognitif | Terminologie |
| 2026 UC3 | KFP21 | 366 | Risque VIH si charge virale source < 30 copies : « nul » ou « négligeable » selon la source | Source |
| 2026 UC2 | KFP35 | 262 | Hémoglobine à « 12,7 g/L » au lieu de g/dL ; Q3 révèle la réponse de Q2 | Donnée erronée |
| 2026 UC2 | TCS33 | 331 | Consigne annonçant une nouvelle échelle, grille affichée en « probable » | Consigne |
| 2026 UC2 | KFP19 | 244 | Q2 suppose une acromégalie que Q1 n'a pas posée | Enchaînement |
| 2026 UC1 | DP13 Q4-Q5 | 339, 234, 222 | HDL « 0,53 g/L (4 mmol/L) » et LDL « 0,55 g/L (1,8 mmol/L) » : conversions fausses, 0,55 g/L = 1,4 mmol/L | Donnée erronée, source |
| 2026 UC1 | DP15 Q3-Q4, DP18 Q1-Q2 | 237, 8 | La question suivante donne la réponse de la précédente | Enchaînement |
| 2026 UC1 | DP18 Q3 | 8 | Recours pour discrimination à l'accès aux soins sans le Défenseur des droits parmi les choix | Distracteurs |
| 2026 UC1 | KFP36 | 197 | Q2 oriente vers une spondyloarthrite liée à la maladie de Crohn, Q3 pose un rhumatisme psoriasique | Enchaînement |
| 2025 UC3 | DP12 Q4 | 63 | « Au moins 6 mois d'évolution » : vrai en DSM-5, faux en CIM-10 et CIM-11 (1 mois) | Source |
| 2025 UC3 | QI17 | 208 | Trouble acido-basique mixte à nommer en « 1 à 5 mots sans abréviation » | Format QROC |
| 2025 UC3 | QI2 | 334 | Score ASIA décrit par troncs nerveux au lieu de dermatomes | Donnée erronée |
| 2025 UC2 | DP39 Q4 | 152, 348 | Protéinurie/créatininurie « 6 g/mmol », valeur impossible | Donnée erronée |
| 2025 UC2 | DP11 Q1-Q3 | 253 | Q1 sur les courbes du carnet de santé, Q3 sur les courbes IOTF | Source |
| 2025 UC2 | DP35 Q3-Q5 | 232 | Apixaban « à dose réduite » sans les critères de réduction dans l'énoncé | Donnée manquante |
| 2025 UC2 | KFP8 Q1 | 11 | Signalement sans accord d'une victime majeure : dépend du danger immédiat et de l'emprise, non précisés | Contexte manquant |
| 2025 UC2 | TCS7 | 161 | Même défaut d'échelle TCS qu'en 2026 UC2 | Consigne |
| 2025 UC1 | TCS7 | 187, 182 | Même défaut d'échelle TCS | Consigne |
| 2025 UC1 | QI38 | 217 | Natrémie en mEq/L, unités mélangées dans le même bilan | Donnée |
| 2025 UC1 | KFP15 Q3 | 296 | L'énoncé de Q3 donne la réponse de Q2 (agranulocytose immunoallergique) | Enchaînement |
| 2025 UC1 | QI33 | 250 | Dénutrition sévère : seuils différents avant et après 70 ans (HAS 2019, HAS 2021) | Source |
| 2024 P3 | DP35 | 311 | « Rein droit » puis « kyste rénal gauche » ; proposition « angiomyolipome » en double | Donnée erronée |
| 2024 P3 | DP44 Q2-Q3 | 298 | Q2 demande l'élément qui écarte le lymphome, Q3 affirme qu'aucun ne l'écarte | Enchaînement |
| 2024 P3 | DP4, KFP14 | 167, 154 | « Gène HFE1 » ; CRP en ng/mL ; troponine en ng/mL | Terminologie, unités |
| 2024 P2 | QI16 | 247 | Glycémie « 12,9 mmol/L (2,35 g/L) » : 12,9 mmol/L = 2,32 g/L | Donnée erronée |
| 2024 P2 | QI34 | 4 | Permanganate de potassium classé parmi les dérivés chlorés | Donnée erronée |
| 2024 P2 | TCS3 | 183, 184 | Premier cas du défaut d'échelle TCS | Consigne |
| 2024 P2 | KFP48 Q3 | 149 | Amoxicilline 6 jours (recommandation 2021) contre 10 jours dans les anciens ouvrages | Source |
| 2024 P1 | DP16 Q3-Q4 | 108 | Traitement « remboursé » de la maladie d'Alzheimer : anticholinestérasiques déremboursés depuis août 2018 | Source |
| 2024 P1 | DP12 Q4 | 187 | Tacrolimus topique chez un nourrisson de 6 mois, hors AMM avant 2 ans | Source |
| 2024 P1 | DP26 Q5 | 209 | EFR : gain de 100 mL (+14 %) qualifié de réversibilité ; VEMS à 21 % présenté comme léger | Donnée |
| 2024 P1 | QI34 | 36 | Frottis à 21 ans : dépistage cervical à partir de 25 ans | Source |
| 2023 P3 | DP2 Q1 | 222, 234 | Cible LDL « < 2,6 mmol/L » : diffère selon HAS 2017 et ESC 2019 | Source |
| 2023 P3 | KFP49 | 349 | Antécédent sur la dent 22 (gauche) pour une tuméfaction droite | Donnée erronée |
| 2023 P3 | QI18 | 171, 4 | Précaution « compte tenu de la situation épidémique COVID19 », contexte daté | Source |
| 2023 P3 | KFP38 | 275, 317 | QROC diagnostique sous l'en-tête « une ou plusieurs réponses exactes » | Consigne |
| 2023 P2 | DP10 | 48, 33 | Vitamine K du nouveau-né, durée d'allaitement, éviction de l'arachide : règles changées entre 2008 et 2019 | Source |
| 2023 P2 | DP34 | 170, 175 | Méfloquine malgré un antécédent psychiatrique dans l'énoncé ; fièvre jaune « valable 10 ans » | Source |
| 2023 P2 | QI36 | 176 | C. difficile : solution hydro-alcoolique « précédée d'un lavage », ordre contesté | Source |
| 2023 P1 | DP56 Q3 | 329 | « Une agglutination est obligatoirement attendue pour autoriser la transfusion » : c'est l'inverse | Donnée erronée |
| 2023 P1 | DP31 Q4 | 216 | VGM en µmol/L au lieu de fL ; Q3 propose d'arrêter l'héparine déjà arrêtée | Donnée erronée |
| 2023 P1 | QI45 | 226 | sPESI : âge et PAS sont deux réponses vraies pour une QRU | Consigne |
| 2023 P1 | QI13 | 250 | Perte de « près de 10 % » pile au seuil de sévérité | Seuil limite |

**LCA** : les quatre sessions posent les mêmes pièges. Niveau de preuve et grade de recommandation sont confondus (2025 LCA1 Q14). Les grilles de niveau de preuve diffèrent (HAS, Oxford, GRADE) pour une méta-analyse d'études observationnelles (2026 LCA2 Q12). « Non significatif » est assimilé à une absence d'effet (2025 LCA2 Q8-Q9). Des formules absolues comme « sans risque d'erreur » ou « écarte le risque de confusion » servent de distracteurs. Les notions les plus interrogées sont : ITT contre per protocole, randomisation et insu, puissance et risque alpha, confusion contre interaction, et score de propension.

## Guide de rédaction des cartes

Une bonne carte n'admet qu'une lecture et qu'une réponse, vérifiable dans une source datée. Les 15 règles ci-dessous viennent chacune d'un défaut relevé dans les annales. Chaque règle se vérifie avant d'enregistrer la carte.

**Formulation**

1. **Nommer le critère de tri.** « Principal », « en priorité », « le plus adapté », « essentiel » ne suffisent pas. Écrire « le plus fréquent », « le plus grave à éliminer » ou « le premier geste », selon ce qui est demandé.
2. **Fixer le terrain quand la réponse en dépend** : âge, grossesse, statut salarié, établissement public ou privé, fonction rénale. Les annales perdent souvent la réponse unique faute de ce contexte (2025 UC2 KFP5, DP35).
3. **Pas de négation cachée.** Si « ne… pas » est indispensable, il apparaît en début de question et en gras.
4. **Pas de mot absolu dans un distracteur** (« toujours », « jamais », « systématiquement », « sans risque d'erreur »), sauf si la source l'écrit telle quelle.
5. **Une terminologie, une version** : préciser DSM-5 ou CIM-11, « trouble neurocognitif majeur » plutôt que « démence », « gène HFE » et pas « HFE1 ».

**Réponses et distracteurs**

6. **Le nombre de réponses vraies est exactement celui demandé.** C'est le défaut le plus fréquent des annales : « citez 3 éléments » alors que 4 ou 5 propositions sont défendables. Chaque distracteur doit être faux selon la source citée, pas seulement moins bon.
7. **Aucun distracteur presque vrai.** Une proposition vraie dans un contexte voisin (signe du psoas dans l'appendicite rétrocæcale, FVIII dans la maladie de Willebrand) devient une deuxième bonne réponse.
8. **QROC : lister tous les libellés acceptables** dans `answers` : synonymes (adrénaline / épinéphrine, sommeil paradoxal / REM, algodystrophie / SDRC), formes avec et sans article, DCI. Une abréviation seule n'est pas une réponse attendue, mais sa forme développée l'est.
9. **Pas d'option en double** ni d'options qui se recouvrent (« OMA » et « OMA congestive »).

**Données**

10. **Unités et conversions vérifiées.** Les annales contiennent un VGM en µmol/L, une hémoglobine en g/L, une troponine en ng/mL et des conversions g/L vers mmol/L fausses. Toute valeur double est recalculée.
11. **Valeurs normales fournies** quand l'interprétation en dépend (estradiol, FSH, calcémie avec albuminémie).
12. **Cohérence interne** : latéralité, numérotation dentaire, chronologie des examens.

**Enchaînement et sources**

13. **Pas de fuite de réponse entre cartes d'un même cas.** Le contexte d'une carte ne doit pas contenir la réponse d'une carte voisine (2026 UC1 DP15, 2025 UC1 KFP15).
14. **Chaque carte qui porte un seuil, une dose, une durée ou un calendrier cite sa source et son année** dans `source`. Si deux sources officielles divergent, la carte suit la fiche LiSA du millésime en cours et la fiche de révision signale l'autre position (voir la section suivante). Si LiSA ne tranche pas, ne pas poser la question sur le point litigieux.
15. **Les anciennes règles deviennent des cartes** : les concepteurs testent volontiers une recommandation abandonnée en distracteur (frottis à 21 ans, DIU contre-indiqué chez la nullipare, amoxicilline 10 jours, fièvre jaune « valable 10 ans »). Une carte « ancienne règle ou règle actuelle ? » apprend directement à éviter ce piège.

**Ce que les annales disent de la façon de penser des concepteurs** : ils partent d'un cas de médecine générale ou d'urgence, déplacent le terrain (grossesse, enfant, sujet âgé, mineur) pour changer la conduite, demandent les « N éléments » d'une liste, et placent des recommandations récentes contre les anciennes. Le médico-légal (signalement, certificat, personne de confiance) et la santé publique reviennent à chaque session.

**TCS** : sur 4 sessions, la consigne annonce une échelle de pertinence alors que la grille garde « très peu probable … très probable ». Pour le jeu, une carte TCS affiche l'échelle qu'elle utilise et ne la change pas.

## Incohérences entre sources officielles, par item

Trente points où deux sources officielles donnent des réponses différentes, chacun déjà sorti ou piégé dans les annales. Pour chacun, la fiche de révision doit afficher les deux positions avec leur source, et la carte ne poser que ce qui est stable. Les positions viennent des connaissances d'un modèle de langage, sans relecture des textes, sauf le rattrapage HPV, vérifié sur le site de la HAS ; chacune est à confronter à la fiche LiSA du millésime 2026 avant d'écrire la carte.

| Item | Point | Position A | Position B | Consigne pour la carte |
| --- | --- | --- | --- | --- |
| 8, 59 | Refus de soins discriminatoire | Recours : Ordre, CPAM | Défenseur des droits compétent pour la discrimination | Citer les trois recours |
| 11 | Signalement de violences conjugales sans accord | Accord de la victime majeure requis (règle générale) | Possible sans accord si danger immédiat et emprise (art. 226-14 CP, loi de 2020) | Toujours préciser danger et emprise dans le contexte |
| 33, 48 | Vitamine K du nouveau-né allaité | Ancien schéma hebdomadaire jusqu'au sevrage | 3 doses : naissance, J2-J4, 1 mois (SFN 2017) | Carte sur le schéma actuel, l'ancien en distracteur |
| 36 | DIU chez la nullipare | Contre-indication relative (anciens ouvrages) | Possible (HAS) | Carte « ancienne ou actuelle » |
| 48 | Introduction des allergènes | Éviction maternelle, introduction tardive | Introduction entre 4 et 6 mois, pas d'éviction (SFP) | Schéma actuel uniquement |
| 47, 253 | Courbes de corpulence de l'enfant | Courbes françaises du carnet (2018) | Seuils IOTF | Nommer la courbe dans l'énoncé |
| 63 | Durée pour la schizophrénie | 6 mois (DSM-5) | 1 mois (CIM-10, CIM-11) | Toujours nommer la classification |
| 108 | Traitement de la maladie d'Alzheimer | Anticholinestérasiques décrits comme option (collège) | Déremboursés depuis août 2018 (SMR insuffisant, HAS 2016) | Ne pas poser « remboursé » sans date |
| 132 | Causes de trouble neurocognitif | « Démence », causes primaires et secondaires | DSM-5 « trouble neurocognitif majeur » ; Lewy est une cause primaire | Terminologie DSM-5 |
| 146 | Rattrapage HPV | Jusqu'à 19 ans (26 ans chez les HSH) | Jusqu'à 26 ans révolus pour tous ([HAS, avril 2025](https://www.has-sante.fr/jcms/p_3605077)) | Carte sur la règle de 2025, datée |
| 146, 170 | Fièvre jaune | « Valable 10 ans » (anciens ouvrages) | Dose unique à vie (OMS 2016), rappel maintenu pour certains groupes (HCSP) | Poser la règle générale et les exceptions |
| 149 | Durée de l'amoxicilline dans l'angine | 10 jours | 6 jours (recommandations 2021) | 6 jours, l'ancienne durée en distracteur |
| 161 | Cystite simple | Pivmécillinam 5 jours | Fosfomycine dose unique en 1re intention, pivmécillinam 3 jours en 2e (SPILF) | Vérifier l'actualisation SPILF en cours |
| 170 | Paludisme non grave pendant la grossesse | Quinine ou atovaquone-proguanil au 1er trimestre (France) | Artéméther-luméfantrine possible à tout terme (OMS 2022) | Préciser le trimestre ; signaler la divergence |
| 170 | Chimioprophylaxie | Méfloquine proposée | Contre-indiquée si antécédent psychiatrique | Le terrain doit figurer dans la carte |
| 4, 176 | Hygiène des mains pour C. difficile | Friction hydro-alcoolique seule | Lavage au savon puis friction (spores) | Ordre lavage puis friction |
| 187 | Tacrolimus dans la dermatite atopique | Traitement local de 1re ligne (EuroGuiDerm) | AMM à partir de 2 ans (0,03 %) | Préciser l'âge |
| 188 | Contrôle de l'asthme, traitement de fond | Salbutamol seul au palier 1 (anciens ouvrages) | Plus de SABA seul ; CSI-formotérol à la demande (GINA, SPLF 2021) | Règle actuelle, ancienne en distracteur |
| 209 | Classification de la BPCO | GOLD A, B, C, D | GOLD A, B, E depuis 2023 | Nommer l'année GOLD |
| 110 | SAOS, examen de confirmation | Polysomnographie | Polygraphie ventilatoire en 1re intention si forte probabilité | Écrire la probabilité clinique |
| 224 | Cibles tensionnelles | < 140/90 en consultation, < 135/85 en automesure (HAS 2016) | Systolique 120-129 si tolérée (ESC 2024) | Nommer la source dans l'énoncé |
| 222, 339 | Cible de LDL très haut risque | < 0,70 g/L, soit 1,8 mmol/L (HAS 2017) | < 0,55 g/L, soit 1,4 mmol/L (ESC 2019 et 2023) | Les annales 2026 mélangent les deux : fiche à deux colonnes |
| 339 | Morphine et oxygène dans le SCA | Schéma « MONA » | Morphine non systématique, oxygène si SpO2 < 90 % (ESC 2023) | Règle ESC |
| 247 | Diabète de type 2, 2e molécule | Metformine puis choix ouvert | iSGLT2 ou aGLP1 d'emblée si atteinte cardiovasculaire, cardiaque ou rénale (HAS 2024) | Règle HAS 2024 |
| 250 | Seuils de dénutrition | IMC < 18,5 avant 70 ans (HAS 2019) | IMC < 22 après 70 ans (HAS 2021) ; albumine = sévérité seulement | Toujours donner l'âge |
| 290, 310 | Dépistage du cancer de la prostate | Pas de dépistage organisé (HAS) | Dépistage individuel proposé (AFU) | Poser « organisé : non » seulement |
| 290, 300 | Dépistage du col | Frottis tous les 3 ans de 25 à 65 ans | Cytologie de 25 à 29 ans, test HPV tous les 5 ans de 30 à 65 ans (HAS 2019) | Règle 2019 |
| 312 | Classification TNM du sein | pT1b = 5-10 mm | pT1c = 10-20 mm ; l'annale 2026 UC3 se contredit | Seuils TNM 8e éd. exacts |
| 326 | Autorisation d'accès précoce | ANSM (ancien ATU) | HAS décide, après avis de l'ANSM pour les médicaments sans AMM (réforme 2021) | Règle de 2021 |
| 75 | Sevrage tabagique, 1re intention | Substituts nicotiniques en 1re intention, varénicline en 2e (HAS 2014) | Varénicline à égalité dans d'autres référentiels | Nommer la source |

**R2C et LiSA** : LiSA n'a pas été consulté (compte UNESS requis). Le contrôle restant est mécanique : comparer le rang A ou B de chaque objectif dans `data/couverture.csv` avec le rang affiché dans LiSA, et la date de chaque `source` de carte avec le millésime. La banque actuelle est déjà à jour sur les échantillons contrôlés : test HPV à 30 ans, albumine comme critère de sévérité, durées de chimioprophylaxie, cible LDL ESC 2023 (sans mention de la HAS).

## Sources

- Sujets officiels EDN 2023-2026, CNG : adresses dans `data/annales.txt`.
- [Communiqué du CNG, 21 octobre 2025](https://www.cng.sante.fr/documents/communique-presse-21-octobre-2025)
- [L'Étudiant, annulation d'une épreuve des EDN 2025](https://www.letudiant.fr/etudes/medecine-sante/medecine-un-etudiant-sur-deux-etait-en-pleurs-apres-lannulation-dune-epreuve-des-edn.html)
- [UNESS, Rencontres 2024, atelier LiSA](https://www.uness.fr/sites/default/files/inline-files/At%206.Rencontres%20UNESS%202024-%20LiSA.pdf)
- [RÉFOUA, annales EDN 2026](https://refoua.fr/guides/annales-edn-2026-sujets-corriges)
- [edn.chat, annales EDN](https://www.edn.chat/annales-edn)
- [Médecine.io, travailler les annales](https://medecine.io/guides/travailler-les-annales-ecni-edn)
- [HAS, rattrapage HPV jusqu'à 26 ans, 2025](https://www.has-sante.fr/jcms/p_3605077)
