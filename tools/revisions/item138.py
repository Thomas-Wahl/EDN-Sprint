"""Item 138 · Douleur chez la personne vulnérable."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SFETD = ("SFETD · Collège des enseignants de la douleur, item 138 Douleur chez la personne vulnérable", "https://www.sfetd-douleur.org")
CNUP = ("CNUP · Référentiel de psychiatrie, douleur et troubles psychiatriques", "https://www.asso-aesp.fr")
HAS = ("HAS · Évaluation et prise en charge de la douleur chez la personne âgée non communicante (outils Algoplus et Doloplus)", "https://www.has-sante.fr")

LOT = Lot(items=[138], theme={138: "neuro"}, icone={138: "care"}, etiquette={138: "Douleur et vulnérabilité"})
C = LOT.cartes.append

C(Carte("dvul-definition", "138-01", "signes", "Ressenti et expression de la douleur", "truefalse", 1,
    "Douleur chez la personne vulnérable : vrai ou faux ?",
    ["L’absence de plainte n’élimine pas la douleur"],
    ["Expression", "Sous-traitement"],
    "Définition",
    "La douleur est une expérience subjective, sensorielle et émotionnelle. Chez la personne vulnérable (sujet âgé avec troubles cognitifs, polyhandicap, trouble psychiatrique, aphasie, précarité, enfant), le ressenti est présent mais son expression est modifiée : plainte absente ou atypique, changement de comportement (agitation, repli, agressivité, refus de soins, perte d’appétit). Ces patients sont exposés au retard diagnostique et au sous-traitement de la douleur.",
    SFETD, saisie=vrai_faux("V L’absence de plainte n’élimine pas une douleur | L’absence de plainte élimine une douleur", "V Un changement de comportement peut traduire une douleur | Un changement de comportement n’a pas de lien avec la douleur", "V Ces patients sont souvent sous-traités | Ces patients sont souvent surtraités", "F Les patients déments ne ressentent pas la douleur | Les patients déments ressentent la douleur", "F Une douleur non verbalisée n’est pas à traiter | Une douleur non verbalisée doit être traitée")))
C(Carte("dvul-psychiatrie", "138-02", "signes", "Douleur et trouble psychiatrique", "multi", 2,
    "Pièges du diagnostic de douleur chez un patient avec schizophrénie ?",
    ["Expression réduite, plainte attribuée au trouble psychiatrique"],
    ["Diagnostic méconnu", "Neuroleptiques"],
    "Psychiatrie",
    "Chez le patient atteint de schizophrénie : expression de la douleur réduite ou bizarre (plainte délirante), retards diagnostiques graves (péritonite, fracture, infarctus), tendance des soignants à attribuer les plaintes somatiques au trouble psychiatrique (« ombre diagnostique »). Effets indésirables des psychotropes à rechercher (constipation sévère et occlusion sous neuroleptiques ou clozapine, rétention urinaire sous anticholinergiques). Dans la dépression, la douleur est souvent amplifiée et doit aussi être traitée.",
    CNUP, saisie=multiple("+Expression de la douleur réduite", "+Plaintes attribuées à tort au trouble psychiatrique", "Diarrhée sous clozapine", "+Retard diagnostique d’une urgence chirurgicale", "Seuil douloureux abaissé", "Douleur exclue si le patient délire")))
C(Carte("dvul-depistage-psy", "138-03", "prises-en-charge", "Dépistage de la douleur en psychiatrie", "multi", 2,
    "Dépister la douleur chez un patient hospitalisé en psychiatrie ?",
    ["Question systématique, autoévaluation, examen somatique"],
    ["Sans attendre la plainte", "Signes indirects"],
    "Dépistage",
    "Dépistage systématique : question directe sur la douleur à chaque évaluation, autoévaluation quand elle est possible (échelle numérique, échelle verbale simple), examen somatique à l’admission et devant tout changement de comportement, recherche de causes fréquentes (dentaires, constipation, rétention, traumatismes, effets indésirables), hétéroévaluation comportementale si l’autoévaluation est impossible, traçabilité et réévaluation après traitement.",
    CNUP, saisie=multiple("+Question systématique sur la douleur", "+Autoévaluation si possible", "Examen somatique différé", "+Réévaluation devant un changement de comportement", "Attendre une plainte spontanée", "Attribuer l’agitation au trouble psychiatrique d’emblée")))
C(Carte("dvul-dyscommunicant", "138-04", "scores", "Douleur chez la personne dyscommunicante", "match", 1,
    "Associez chaque situation à l’échelle d’hétéroévaluation adaptée.",
    ["Douleur aiguë du sujet âgé non communicant → Algoplus"],
    ["Aiguë", "Chronique"],
    "Échelles",
    "Toujours tenter l’autoévaluation (échelle verbale simple) tant qu’elle est possible. Sinon hétéroévaluation : Algoplus (douleur aiguë du sujet âgé non communicant, 5 items, douleur si ≥ 2/5), Doloplus (douleur chronique, 10 items, douleur si ≥ 5/30), ECPA (sujet âgé dément, soins), GED-DI ou San Salvadour (enfant ou adulte polyhandicapé), BPS ou CPOT (patient sédaté et ventilé en réanimation), FLACC et EVENDOL (jeune enfant).",
    HAS, saisie=appariement(("Douleur aiguë du sujet âgé non communicant", "Algoplus"), ("Douleur chronique du sujet âgé non communicant", "Doloplus"), ("Patient intubé et sédaté", "Behavioral Pain Scale"), ("Adulte polyhandicapé", "Échelle de San Salvadour"))))
C(Carte("dvul-tss", "138-05", "signes", "Douleur physique et troubles à symptomatologie somatique", "multi", 3,
    "Douleur chez un patient avec trouble à symptomatologie somatique : que faire ?",
    ["Réévaluer toute douleur nouvelle ou modifiée"],
    ["Nouvelle", "Examen clinique"],
    "Symptômes somatiques",
    "Un patient avec un trouble à symptomatologie somatique peut aussi avoir une maladie organique. Il faut réévaluer cliniquement toute douleur nouvelle, de caractère différent, s’accompagnant de signes objectifs (fièvre, signes physiques, anomalies biologiques) ou de signes d’alarme, avec des examens ciblés, sans tout attribuer au trouble connu ni multiplier les examens inutiles.",
    CNUP, saisie=multiple("+Examiner toute douleur de caractère nouveau", "Ignorer les signes objectifs", "+Prescrire des examens ciblés si signe d’alarme", "+Garder la même alliance de soin", "Attribuer la douleur au trouble connu", "Refuser les examens complémentaires")))
C(Carte("dvul-personnalite", "138-06", "prises-en-charge", "Douleur et trouble de la personnalité", "multi", 3,
    "Douleur chez un patient avec trouble de la personnalité ?",
    ["Évaluer objectivement, cadre cohérent, prescripteur unique"],
    ["Borderline", "Mésusage"],
    "Personnalité",
    "Trouble de personnalité borderline : expression intense ou fluctuante, automutilations (perception douloureuse parfois diminuée pendant le geste), demandes répétées d’antalgiques, conflits avec l’équipe ; histrionique : dramatisation ; antisociale : recherche possible d’opioïdes ; paranoïaque : méfiance. Attitude : évaluer la douleur de façon objective et répétée, ne pas la nier ni la surtraiter, cadre de soins cohérent et partagé par l’équipe, prescripteur unique, prudence avec les opioïdes, éviter la stigmatisation.",
    CNUP, saisie=multiple("+Évaluation objective et répétée", "+Cadre de soins cohérent en équipe", "Prescripteurs multiples", "+Prudence avec les opioïdes", "Nier la douleur par principe", "Multiplier les prescripteurs")))

# --- variantes 2026-12 ---
C(Carte("dvul-w-psy", "138-02", "signes", "Douleur et trouble psychiatrique", "single", 6,
    "Schizophrène, plainte douloureuse bizarre : risque diagnostique principal ?",
    ["Méconnaître une cause organique"],
    ["Hypoalgésie", "Retard diagnostique", "Expression atypique"],
    "Erreur d’attribution",
    "Chez le patient psychiatrique, la douleur est sous-diagnostiquée : expression atypique, hypoalgésie possible (schizophrénie), attribution abusive au trouble psychiatrique. Examen somatique complet.",
    CNUP, saisie=unique("+Méconnaître une cause organique", "Surtraiter la douleur", "Prescrire un antalgique", "Hospitaliser d’emblée")))
C(Carte("dvul-w-dep", "138-03", "signes", "Dépistage de la douleur en psychiatrie", "single", 6,
    "Patient hospitalisé en psychiatrie : quand rechercher une douleur ?",
    ["À l’admission puis régulièrement"],
    ["Évaluation répétée", "Traçabilité", "Échelle"],
    "Moment",
    "Dépistage : rechercher la douleur à l’admission puis de façon répétée, avec une échelle adaptée (autoévaluation si possible, hétéroévaluation sinon), et la tracer dans le dossier.",
    SFETD, saisie=unique("+À l’admission puis régulièrement", "Sur plainte", "À la sortie", "Bilan annuel")))
C(Carte("dvul-w-dys", "138-04", "signes", "Douleur chez la personne dyscommunicante", "single", 6,
    "Sujet âgé dément non communicant : échelle de douleur adaptée ?",
    ["Algoplus"],
    ["Hétéroévaluation", "Cinq items", "Douleur aiguë"],
    "Observation",
    "Personne dyscommunicante : hétéroévaluation comportementale (Algoplus pour la douleur aiguë, Doloplus ou ECPA pour la douleur chronique). EVA et échelle numérique non utilisables.",
    HAS, saisie=unique("+Algoplus", "EVA", "Échelle numérique", "Questionnaire DN4 rempli par le patient lui-même")))
C(Carte("dvul-w-def", "138-01", "signes", "Ressenti et expression douloureuse", "single", 6,
    "Définition IASP de la douleur : nature de l’expérience ?",
    ["Sensorielle et émotionnelle"],
    ["IASP 2020", "Désagréable", "Subjective"],
    "Deux composantes",
    "Douleur (IASP 2020) : expérience sensorielle et émotionnelle désagréable associée, ou ressemblant à celle associée, à une lésion tissulaire réelle ou potentielle. L’incapacité à communiquer n’exclut pas qu’une personne ait mal.",
    SFETD, saisie=unique("+Sensorielle et émotionnelle", "Purement motrice", "Réflexe médullaire", "Phénomène objectif")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("dvul-s-psy1", "138-03", "signes", "Douleur en psychiatrie", "single", 5,
    "Patient schizophrène hospitalisé : outil de première intention pour dépister une douleur ?",
    ["Autoévaluation par échelle numérique"],
    ["Question directe", "Réévaluation", "Expression atypique"],
    "Dépistage",
    "En psychiatrie, la douleur est sous-estimée (expression atypique, comorbidités somatiques) : question systématique, autoévaluation (échelle numérique ou verbale simple) si possible, sinon hétéroévaluation ; recherche de causes somatiques fréquentes (dentaires, digestives) ; réévaluation après traitement.",
    SFETD, saisie=unique("+Autoévaluation par échelle numérique", "Dosage de la CRP", "Plainte spontanée", "Score de Glasgow")))
C(Carte("dvul-s-psy2", "138-03", "signes", "Douleur en psychiatrie", "truefalse", 5,
    "Douleur chez le patient suivi en psychiatrie : vrai ou faux ?",
    ["Sous-estimée, à rechercher activement"],
    ["Expression", "Cause somatique", "Réévaluation"],
    "Dépistage",
    "La douleur des patients psychiatriques est fréquemment sous-évaluée : expression atypique (agitation, repli), seuil apparemment modifié, banalisation ; dépistage systématique et recherche d’une cause somatique.",
    SFETD, saisie=vrai_faux("V Elle peut s’exprimer par une agitation | Elle s’exprime le plus souvent par une plainte claire",
                            "V Une cause somatique est à rechercher | Une cause somatique est peu probable",
                            "V Une réévaluation suit le traitement antalgique | La réévaluation est inutile après traitement")))
C(Carte("dvul-s-dys1", "138-04", "scores", "Algoplus", "single", 5,
    "Échelle Algoplus : seuil évoquant une douleur ?",
    ["≥ 2 sur 5"],
    ["Cinq items", "Sujet âgé", "Hétéroévaluation"],
    "Seuil",
    "Algoplus : 5 items (visage, regard, plaintes, corps, comportements), douleur probable si ≥ 2/5 ; utile pour la douleur aiguë du sujet âgé non communicant ; Doloplus pour la douleur chronique ; toujours tenter d’abord l’autoévaluation.",
    SFETD, saisie=unique("+≥ 2 sur 5", "≥ 4 sur 5", "≥ 5 sur 10", "≥ 1 sur 10")))
C(Carte("dvul-s-dys2", "138-04", "scores", "Dyscommunicant", "single", 5,
    "Patient aphasique : première démarche pour évaluer la douleur ?",
    ["Tenter une autoévaluation adaptée"],
    ["Oui-non", "Visages", "Hétéroévaluation"],
    "Démarche",
    "Chez la personne dyscommunicante, tenter d’abord l’autoévaluation (réponses oui/non, échelle des visages, échelle verbale simple) ; si l’échelle numérique ou verbale n’est pas utilisable, recourir à une hétéroévaluation (Algoplus, Doloplus, ECPA).",
    SFETD, saisie=unique("+Tenter une autoévaluation adaptée", "Antalgique palier 3", "Doser le cortisol", "Ne pas évaluer")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("dvul-q-psy1", "138-02", "complications", "Fécalome sous clozapine", "single", 6,
    "Schizophrène sous clozapine, douleurs abdominales : complication à rechercher ?",
    ["Occlusion par fécalome"],
    ["Anticholinergique", "Transit", "Constipation"],
    "Iatrogénie",
    "Chez un patient avec trouble psychiatrique, la douleur peut être peu exprimée ou attribuée à tort au trouble ; rechercher les effets indésirables des psychotropes (constipation et occlusion sous clozapine, rétention urinaire sous anticholinergiques) ; examen somatique complet.",
    CNUP, saisie=unique("+Occlusion par fécalome", "Pancréatite", "Colique néphrétique", "Ulcère gastrique")))
C(Carte("dvul-q-psy2", "138-02", "methodologie", "Expression atypique", "truefalse", 5,
    "Douleur et trouble psychiatrique : vrai ou faux ?",
    ["Évaluation somatique nécessaire"],
    ["Plainte", "Organique"],
    "Principe",
    "Une plainte douloureuse bizarre ou peu exprimée impose un examen somatique complet pour ne pas méconnaître une cause organique.",
    SFETD, saisie=vrai_faux("V La douleur peut être peu exprimée | La douleur est exprimée de façon exagérée",
                            "V Une plainte bizarre impose un examen somatique | Une plainte bizarre relève du délire",
                            "F Les psychotropes sont sans effet sur la douleur | Les psychotropes peuvent masquer ou causer une douleur")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("dvul-b-def1", "138-01", "signes", "Personne non communicante", "truefalse", 4,
    "Douleur de la personne non communicante : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Hétéro-évaluation", "Expression"],
    "Vulnérabilité",
    "L’incapacité à communiquer n’exclut pas qu’une personne ait mal : le ressenti est présent mais son expression est modifiée (sujet âgé avec troubles cognitifs, polyhandicap). Ces patients sont exposés au retard diagnostique ; on utilise l’hétéro-évaluation (Algoplus, Doloplus).",
    SFETD, saisie=vrai_faux("V L’incapacité à communiquer n’exclut pas la douleur | Ne pas pouvoir communiquer signifie ne pas avoir mal", "V Le ressenti est présent, l’expression est modifiée | Le ressenti est absent, l’expression est normale", "V Ces patients sont exposés au retard diagnostique | Ces patients sont diagnostiqués plus tôt", "V La douleur est une expérience subjective | La douleur est une mesure objective")))
C(Carte("dvul-b-def2", "138-01", "scores", "Échelle d’hétéro-évaluation", "single", 4,
    "Sujet âgé dément, douleur aiguë : échelle ?",
    ["Algoplus"],
    ["Hétéro-évaluation", "5 items"],
    "Échelle",
    "Algoplus : hétéro-évaluation de la douleur aiguë du sujet âgé non communicant (5 items, douleur si ≥ 2) ; Doloplus pour la douleur chronique.",
    HAS, saisie=unique("+Algoplus", "Échelle visuelle analogique", "EVENDOL", "Échelle numérique")))
C(Carte("dvul-b-def3", "138-01", "signes", "Retard diagnostique", "single", 5,
    "Patient non communicant douloureux : risque principal ?",
    ["Retard diagnostique"],
    ["Expression modifiée", "Sous-traitement"],
    "Risque",
    "Les patients non communicants sont exposés au retard diagnostique et au sous-traitement de la douleur ; changement de comportement (agitation, repli) doit la faire rechercher.",
    SFETD, saisie=unique("+Retard diagnostique", "Surconsommation d’antalgiques", "Addiction aux opioïdes", "Simulation")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("tsom-m-org1", "138-05", "prises-en-charge", "Organique chez un somatisant", "single", 5,
    "Trouble à symptomatologie somatique connu, nouvelle douleur : conduite ?",
    ["Examen clinique complet"],
    ["Organique", "Objectif"],
    "Conduite",
    "Un patient avec un trouble à symptomatologie somatique peut aussi avoir une maladie organique : rechercher une douleur nouvelle s’accompagnant de signes objectifs (signes physiques, anomalies biologiques), sans tout attribuer au trouble connu ni multiplier les examens inutiles.",
    HAS, saisie=unique("+Examen clinique complet", "Attribuer au trouble connu", "Scanner corps entier", "Majorer l’antidépresseur")))
C(Carte("tsom-m-org2", "138-05", "signes", "Signes d’organicité", "multiple", 5,
    "Plainte somatique : éléments orientant vers une cause organique ?",
    ["Signes physiques", "Anomalies biologiques", "Fièvre", "Amaigrissement"],
    ["Objectif", "Alerte"],
    "Drapeaux",
    "Orientent vers une cause organique : signes objectifs (signes physiques, anomalies biologiques), fièvre, amaigrissement, douleur nocturne, changement du profil habituel.",
    HAS, saisie=multiple("+Signes physiques", "+Anomalies biologiques", "+Fièvre", "+Amaigrissement", "Plaintes multiples anciennes", "Anxiété associée")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("dvul-r-bor1", "138-06", "signes", "Douleur et personnalité borderline", "truefalse", 5,
    "Douleur chez un patient borderline : vrai ou faux ?",
    ["Évaluer"],
    ["Expression", "Opioïdes"],
    "Diagnostic",
    "Expression intense de la douleur, demandes répétées d’antalgiques, recherche possible d’opioïdes ; perception douloureuse parfois diminuée pendant le geste auto-agressif ; évaluer sans la nier ni la surtraiter, cadre clair, un seul prescripteur.",
    CNUP, saisie=vrai_faux("V Douleur à évaluer sans la nier | Douleur à ignorer car exagérée", "V Perception parfois diminuée pendant le geste auto-agressif | Perception accrue pendant le geste", "V Un seul prescripteur | Plusieurs prescripteurs")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("dvul-p-dys1", "138-04", "scores", "Douleur du patient dyscommunicant", "unique", 3,
    "Sujet âgé dément non communicant : outil d’évaluation de la douleur ?",
    ["Échelle Algoplus"],
    ["Douleur", "Hétéroévaluation"],
    "Échelle",
    "L’autoévaluation est privilégiée tant qu’elle est possible ; sinon hétéroévaluation : Algoplus (5 items, douleur aiguë) ou Doloplus (10 items) chez le sujet âgé dyscommunicant ; BPS chez le patient ventilé en réanimation.",
    SFETD, saisie=unique("+Échelle Algoplus", "Échelle visuelle analogique", "Échelle numérique de 0 à 10", "Questionnaire DN4")))
C(Carte("dvul-p-dys2", "138-04", "scores", "Échelles d’hétéroévaluation", "match", 4,
    "Situation et échelle de douleur : appariez.",
    ["Appariement"],
    ["Douleur", "Observation"],
    "Échelles",
    "Patient ventilé en réanimation : BPS. Sujet âgé dyscommunicant, douleur prolongée : Doloplus (10 items). Douleur aiguë du sujet âgé dyscommunicant : Algoplus. Patient communicant : échelle numérique ou verbale simple.",
    SFETD, saisie=appariement(("Patient ventilé en réanimation", "BPS"), ("Sujet âgé, douleur prolongée", "Doloplus"), ("Sujet âgé, douleur aiguë", "Algoplus"), ("Patient communicant", "Échelle numérique"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("dvul-u2-def1", "138-01", "signes", "Définition et expression de la douleur", "truefalse", 2,
    "Définition et expression de la douleur : vrai ou faux ?",
    ["Vrai/Faux"],
    ["IASP", "Ressenti"],
    "Expérience",
    "IASP 2020 : expérience sensorielle et émotionnelle désagréable associée à une lésion tissulaire réelle ou potentielle, ou ressemblant à une telle expérience. Son expression varie selon l’âge, la culture et la cognition : chez le sujet âgé avec troubles cognitifs, on utilise l’hétéro-évaluation (Algoplus pour la douleur aiguë, Doloplus pour la douleur chronique).",
    SFETD, saisie=vrai_faux("V Expérience sensorielle et émotionnelle | Expérience sensorielle pure", "V Lésion réelle ou potentielle | Lésion visible requise", "V Doloplus pour la douleur chronique | Doloplus pour l’auto-évaluation")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("dvul-e3-som1", "138-05", "signes", "Plainte somatique : signes d’alerte", "multiple", 2,
    "Trouble somatique fonctionnel connu : signes imposant un bilan organique ?",
    ["Amaigrissement", "Fièvre", "Douleur réveillant la nuit"],
    ["Corps", "Alerte"],
    "Alerte",
    "Chez un patient avec trouble à symptomatologie somatique, toute douleur nouvelle, modifiée dans ses caractères ou accompagnée de signes objectifs (fièvre, amaigrissement, anomalie de l’examen, réveil nocturne) doit être réévaluée par un examen clinique complet : le diagnostic de trouble somatique ne protège pas d’une pathologie organique intercurrente.",
    HAS, saisie=multiple("+Amaigrissement", "+Fièvre", "+Douleur réveillant la nuit", "Plainte identique depuis des années", "Examen clinique normal répété")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-138-01", "138-02", "signes", "Douleur et psychiatrie", "unique", 5,
    "Schizophrène agité sans raison connue : quelle cause somatique banale chercher ?",
    ["Douleur"],
    ["Dents, abdomen, vessie", "Expression atypique"],
    "Sémiologie",
    "Agitation ou repli récents imposent un examen somatique complet, bouche comprise.",
    ("CNUP · Référentiel de psychiatrie, douleur et troubles psychiatriques", "https://www.asso-aesp.fr"), saisie=unique("+Douleur", "Faim de sel", "Alopécie", "Carie indolore")))
C(Carte("v70-138-02", "138-03", "scores", "Douleur et psychiatrie", "unique", 5,
    "Trouble psychiatrique sévère, patient mutique : quel type d’évaluation de la douleur ?",
    ["Hétéroévaluation"],
    ["Mimiques, postures", "Soignants"],
    "Repère",
    "Si l’autoévaluation est impossible, on observe visage, posture, mouvements, relation.",
    ("SFETD · Collège des enseignants de la douleur, item 138 Douleur chez la personne vulnérable", "https://www.sfetd-douleur.org"), saisie=unique("+Hétéroévaluation", "Autoévaluation", "Échelle verbale simple", "Dosage sanguin")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-138-03", "138-02", "etiologies", "Douleur et psychiatrie", "unique", 7,
    "Sous antipsychotique, douleur musculaire brutale du cou : quelle cause ?",
    ["Dystonie aiguë"],
    ["Premiers jours du traitement", "Révulsion des yeux"],
    "Étiologie",
    "Tropatépine en injection.",
    ("CNUP · Référentiel de psychiatrie, douleur et troubles psychiatriques", "https://www.asso-aesp.fr"), saisie=unique("+Dystonie aiguë", "Méningite", "Torticolis congénital", "Tétanos")))
C(Carte("v70-138-04", "138-03", "signes", "Douleur et psychiatrie", "unique", 6,
    "Autisme sans langage : quelle échelle pour la douleur ?",
    ["Grille d’observation"],
    ["Hétéroévaluation", "Comparer au comportement habituel"],
    "Évaluation",
    "Automutilation nouvelle ou agitation peuvent être ses seuls signes.",
    ("SFETD · Collège des enseignants de la douleur, item 138 Douleur chez la personne vulnérable", "https://www.sfetd-douleur.org"), saisie=unique("+Grille d’observation", "Échelle verbale simple", "Échelle numérique", "Questionnaire écrit")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-138-05", "138-06", "medicaments", "Douleur et personnalité", "unique", 7,
    "Personnalité borderline et douleur chronique : quelle classe prescrire avec le plus de prudence ?",
    ["Opioïdes"],
    ["Surdose et mésusage", "Délivrance fractionnée"],
    "Traitement",
    "Durée courte, un seul prescripteur, contrat de soins.",
    ("CNUP · Référentiel de psychiatrie, douleur et troubles psychiatriques", "https://www.asso-aesp.fr"), saisie=unique("+Opioïdes", "Topiques anesthésiques", "Paracétamol", "AINS en gel")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-138-06", "138-02", "medicaments", "Douleur et psychiatrie", "unique", 7,
    "Patient sous lithium, entorse douloureuse : quel antalgique éviter ?",
    ["AINS"],
    ["Élimination rénale réduite", "Tremblements"],
    "Traitement",
    "Lithiémie multipliée par 1,5 environ.",
    ("CNUP · Référentiel de psychiatrie, douleur et troubles psychiatriques", "https://www.asso-aesp.fr"), saisie=unique("+AINS", "Paracétamol", "Glace locale", "Lidocaïne en patch")))
C(Carte("v70-138-07", "138-03", "complications", "Douleur et psychiatrie", "unique", 6,
    "Douleur chronique : quel risque psychiatrique est doublé ?",
    ["Suicide"],
    ["Dépression fréquente", "Question directe"],
    "Complication",
    "Le demander à chaque consultation de la douleur.",
    ("SFETD · Collège des enseignants de la douleur, item 138 Douleur chez la personne vulnérable", "https://www.sfetd-douleur.org"), saisie=unique("+Suicide", "Schizophrénie", "Mythomanie", "Kleptomanie")))
C(Carte("v70-138-08", "138-04", "scores", "Douleur non verbale", "unique", 7,
    "Nouveau-né piqué au talon : quelle échelle de douleur aiguë ?",
    ["DAN"],
    ["Visage, membres, cris", "De 0 à 10"],
    "Évaluation",
    "EDIN mesure la douleur prolongée du nouveau-né.",
    ("SFETD · Collège des enseignants de la douleur, item 138 Douleur chez la personne vulnérable", "https://www.sfetd-douleur.org"), saisie=unique("+DAN", "Doloplus", "Algoplus", "DN4")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-138-09", "138-01", "sante-publique", "Douleur", "unique", 7,
    "Échelle Doloplus : quels trois retentissements cote-t-elle ?",
    ["Somatique, psychomoteur, psychosocial"],
    ["Hétéro-évaluation", "Seuil de 5 sur 30"],
    "Évaluation",
    "Douleur chronique du sujet âgé.",
    ("SFETD · Collège des enseignants de la douleur, item 138 Douleur chez la personne vulnérable", "https://www.sfetd-douleur.org"), saisie=unique("+Somatique, psychomoteur, psychosocial", "Cardiaque, rénal, hépatique", "Court, moyen, long terme", "Familial, scolaire, financier")))
C(Carte("v71-138-01", "138-02", "complications", "Clozapine et ventre", "unique", 6,
    "Quel trouble digestif grave guette le patient sous clozapine ?",
    ["Occlusion par fécalome"],
    ["Constipation à prévenir", "Effet anticholinergique"],
    "Trouble",
    "Demander la date des dernières selles à chaque consultation.",
    ("CNUP · Référentiel de psychiatrie, douleur et troubles psychiatriques", "https://www.asso-aesp.fr"), saisie=unique("+Occlusion par fécalome", "Pancréatite biliaire", "Ulcère", "Diverticulite")))
C(Carte("v71-138-02", "138-02", "medicaments", "Cou tordu", "unique", 3,
    "Quel effet indésirable tord le cou au début d’un antipsychotique ?",
    ["Dystonie aiguë"],
    ["Tropatépine", "Premiers jours"],
    "Effet",
    "Elle cède en quelques minutes après l’injection d’un correcteur.",
    ("CNUP · Référentiel de psychiatrie, douleur et troubles psychiatriques", "https://www.asso-aesp.fr"), saisie=unique("+Dystonie aiguë", "Akathisie", "Dyskinésie tardive", "Tremblement")))
C(Carte("v71-138-03", "138-02", "signes", "Agitation muette", "unique", 4,
    "Que cherche-t-on derrière l’agitation inhabituelle d’un schizophrène ?",
    ["Douleur"],
    ["Dents, abdomen, globe", "Examen physique"],
    "Cause",
    "Il en parle peu ou autrement, ce qui retarde le diagnostic.",
    ("CNUP · Référentiel de psychiatrie, douleur et troubles psychiatriques", "https://www.asso-aesp.fr"), saisie=unique("+Douleur", "Faim", "Effet du tabac", "Simulation")))
C(Carte("v71-138-04", "138-02", "medicaments", "Lithium et entorse", "unique", 5,
    "Quelle classe d’antalgiques fait monter la lithiémie ?",
    ["AINS"],
    ["Rein qui retient le lithium", "Ibuprofène"],
    "Classe",
    "Déshydratation et diurétiques ont le même effet.",
    ("CNUP · Référentiel de psychiatrie, douleur et troubles psychiatriques", "https://www.asso-aesp.fr"), saisie=unique("+AINS", "Opioïdes", "Paracétamol", "Triptans")))
C(Carte("v71-138-05", "138-02", "complications", "Une plainte étrange", "unique", 3,
    "Douleur décrite de façon délirante : quelle erreur le médecin risque-t-il ?",
    ["Méconnaître une cause organique"],
    ["Seuil douloureux élevé", "Mortalité somatique accrue"],
    "Erreur",
    "La schizophrénie réduit l’expression de la douleur.",
    ("CNUP · Référentiel de psychiatrie, douleur et troubles psychiatriques", "https://www.asso-aesp.fr"), saisie=unique("+Méconnaître une cause organique", "Prescrire trop d’imagerie", "Doser trop l’antalgique", "Oublier la famille")))
C(Carte("v71-138-06", "138-03", "prises-en-charge", "Une question de routine", "unique", 2,
    "Unité psychiatrique : à quels moments interroger sur un mal physique ?",
    ["À l’admission puis régulièrement"],
    ["Plaintes rares", "Expression modifiée"],
    "Moments",
    "Les malades expriment moins spontanément leur gêne.",
    ("SFETD · Collège des enseignants de la douleur, item 138 Douleur chez la personne vulnérable", "https://www.sfetd-douleur.org"), saisie=unique("+À l’admission puis régulièrement", "À la sortie seulement", "Après trois mois", "Sur demande écrite de la famille")))
C(Carte("v71-138-07", "138-03", "scores", "Lui demander d’abord", "unique", 2,
    "Schizophrénie stabilisée et mal de dent : comment coter l’intensité ?",
    ["Autoévaluation par échelle numérique"],
    ["Souvent possible", "Consigne simple"],
    "Méthode",
    "L’observation ne vient qu’en cas d’échec.",
    ("SFETD · Collège des enseignants de la douleur, item 138 Douleur chez la personne vulnérable", "https://www.sfetd-douleur.org"), saisie=unique("+Autoévaluation par échelle numérique", "Avis de l’infirmier seul", "Mesure de la tension", "Imagerie cérébrale fonctionnelle")))
C(Carte("v71-138-08", "138-03", "scores", "Quand les mots manquent", "unique", 2,
    "Catatonie, aucun mot, grimaces lors des soins : quelle méthode pour coter ?",
    ["Hétéroévaluation"],
    ["Observation des mimiques", "Équipe formée"],
    "Méthode",
    "On observe visage, plaintes et posture.",
    ("SFETD · Collège des enseignants de la douleur, item 138 Douleur chez la personne vulnérable", "https://www.sfetd-douleur.org"), saisie=unique("+Hétéroévaluation", "Échelle verbale", "Questionnaire DN4 complet", "Échelle numérique")))
C(Carte("v71-138-09", "138-03", "scores", "Se cogner la tête pour le dire", "unique", 3,
    "Enfant autiste non verbal qui se frappe la joue : quel type d’outil utiliser ?",
    ["Grille d’observation"],
    ["GED-DI", "Comparaison au comportement habituel"],
    "Outil",
    "On compare avec son comportement ordinaire.",
    ("SFETD · Collège des enseignants de la douleur, item 138 Douleur chez la personne vulnérable", "https://www.sfetd-douleur.org"), saisie=unique("+Grille d’observation", "Échelle visuelle analogique", "Questionnaire de Saint-Antoine", "Épreuve de calcul")))
C(Carte("v71-138-10", "138-03", "complications", "Souffrir à en mourir", "unique", 3,
    "Lombalgique depuis cinq ans : quel danger psychiatrique dépister à chaque visite ?",
    ["Suicide"],
    ["Dépression associée", "Opioïdes à portée de main"],
    "Danger",
    "La dépression touche un malade sur trois environ.",
    ("SFETD · Collège des enseignants de la douleur, item 138 Douleur chez la personne vulnérable", "https://www.sfetd-douleur.org"), saisie=unique("+Suicide", "Schizophrénie", "Kleptomanie", "Trouble bipolaire")))
C(Carte("v71-138-11", "138-04", "scores", "Deux cases cochées", "unique", 1,
    "Douleur aiguë d’un aîné non communicant : à combien de points traiter ?",
    ["≥ 2 sur 5"],
    ["Visage, regard, plaintes, corps, comportement", "Moins d’une minute"],
    "Total",
    "On réévalue après l’antalgique.",
    ("SFETD · Collège des enseignants de la douleur, item 138 Douleur chez la personne vulnérable", "https://www.sfetd-douleur.org"), saisie=unique("+≥ 2 sur 5", "≥ 1 sur 100", "≥ 5 sur 5", "≥ 4 sur 5")))
C(Carte("v71-138-12", "138-04", "methodologie", "Lui demander d’abord, à sa façon", "unique", 2,
    "Aphasie de Broca et fracture : comment coter la douleur avant toute grille d’observation ?",
    ["Tenter une autoévaluation adaptée"],
    ["Échelle de visages ou réglette", "Compréhension conservée"],
    "Démarche",
    "L’hétéroévaluation vient en cas d’échec.",
    ("SFETD · Collège des enseignants de la douleur, item 138 Douleur chez la personne vulnérable", "https://www.sfetd-douleur.org"), saisie=unique("+Tenter une autoévaluation adaptée", "Demander seulement à la famille", "Se fier à la tension", "Attendre la rééducation")))
C(Carte("v71-138-13", "138-06", "medicaments", "Un soulagement à risque", "unique", 7,
    "Impulsivité, overdoses passées, lombalgie rebelle : quels antalgiques redouter ?",
    ["Les opioïdes"],
    ["Mésusage", "Trouble de personnalité"],
    "Antalgiques",
    "Prescription courte, un seul prescripteur et délivrance fractionnée.",
    ("CNUP · Référentiel de psychiatrie, douleur et troubles psychiatriques", "https://www.asso-aesp.fr"), saisie=unique("+Les opioïdes", "Les anti-inflammatoires topiques", "Le paracétamol", "La neurostimulation")))
C(Carte("v71-138-14", "138-01", "scores", "Observer celui qui ne parle pas", "unique", 7,
    "Patient dément mutique : quelles sous-échelles additionner pour coter sa douleur ?",
    ["Somatique, psychomoteur, psychosocial"],
    ["Dix items", "Seuil de 5 sur 30"],
    "Volets",
    "On la remplit à plusieurs et on la répète.",
    ("SFETD · Collège des enseignants de la douleur, item 138 Douleur chez la personne vulnérable", "https://www.sfetd-douleur.org"), saisie=unique("+Somatique, psychomoteur, psychosocial", "Visuel, auditif, tactile", "Moteur, verbal, oculaire", "Cardiaque, digestif, urinaire")))
