"""Item 69 · Troubles psychiques de la grossesse et du post-partum."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNUP = ("Collège national des universitaires de psychiatrie · Référentiel, item 69 Troubles psychiques de la grossesse et du post-partum", "https://www.asso-aesp.fr")
ENCMM = ("Santé publique France-Inserm · Enquête nationale confidentielle sur les morts maternelles (2013-2015)", "https://www.santepubliquefrance.fr")

LOT = Lot(items=[69], theme={69: "psy"}, icone={69: "mind"}, etiquette={69: "Troubles psychiques périnatals"})
C = LOT.cartes.append

C(Carte("ppsy-definitions", "69-01", "maladies", "Troubles psychiques du post-partum", "match", 1,
    "Associez chaque trouble du post-partum à sa caractéristique.",
    ["Post-partum blues → bénin, résolutif en quelques jours"],
    ["Psychose", "Dépression"],
    "Trois tableaux",
    "Post-partum blues : labilité émotionnelle, pleurs, irritabilité, anxiété entre le 2e et le 5e jour, fréquent (50 à 80 %), spontanément résolutif en moins de 2 semaines. Dépression du post-partum : épisode dépressif caractérisé dans l’année suivant l’accouchement (DSM-5 : début pendant la grossesse ou dans les 4 semaines), culpabilité centrée sur les compétences maternelles. Psychose puerpérale : épisode psychotique aigu brutal, le plus souvent dans les 2 premières semaines, confusion, délire centré sur l’enfant, souvent forme inaugurale d’un trouble bipolaire ; urgence. Trouble de stress post-traumatique après un accouchement vécu comme traumatique.",
    CNUP, saisie=appariement(("Post-partum blues", "Résolutif en quelques jours"), ("Dépression du post-partum", "Culpabilité sur les compétences maternelles"), ("Psychose puerpérale", "Délire brutal centré sur l’enfant"), ("Stress post-traumatique", "Reviviscences de l’accouchement"))))
C(Carte("ppsy-prevalence", "69-02", "sante-publique", "Prévalence des troubles périnatals", "truefalse", 3,
    "Vrai ou faux sur l’épidémiologie des troubles psychiques périnatals ?",
    ["Suicide : une des premières causes de mort maternelle"],
    ["10 à 15 %", "1 à 2 pour 1 000"],
    "Fréquence",
    "Dépression du post-partum : 10 à 15 % des accouchées ; dépression anténatale : environ 10 % ; post-partum blues : 50 à 80 % ; psychose puerpérale : 1 à 2 pour 1 000 naissances. Les suicides sont, avec les maladies cardiovasculaires, la première cause de mort maternelle en France (enquête nationale confidentielle sur les morts maternelles), dans l’année qui suit l’accouchement.",
    ENCMM, saisie=vrai_faux("V Le suicide est une cause majeure de mort maternelle | Le suicide est une cause rare de mort maternelle", "V La dépression du post-partum touche environ 10 à 15 % des femmes | La dépression du post-partum touche environ 1 % des femmes", "F La psychose puerpérale touche 1 femme sur 10 | La psychose puerpérale touche environ 1 à 2 femmes sur 1 000", "F Le post-partum blues est rare | Le post-partum blues est fréquent")))
C(Carte("ppsy-fdr", "69-03", "etiologies", "Facteurs de risque", "multi", 1,
    "Facteurs de risque de troubles psychiques du post-partum ?",
    ["Antécédent de trouble bipolaire"],
    ["Histoire psychiatrique", "Entourage"],
    "Terrain",
    "Facteurs de risque : antécédents personnels de trouble psychiatrique (trouble bipolaire, principal facteur de psychose puerpérale ; épisode dépressif ; trouble du post-partum antérieur), arrêt d’un traitement thymorégulateur pendant la grossesse, antécédents familiaux, dépression ou anxiété anténatale, isolement, conflits conjugaux, violences, précarité, grossesse non désirée, événements de vie, complications obstétricales ou néonatales, primiparité (psychose puerpérale).",
    CNUP, saisie=multiple("+Antécédent de trouble bipolaire", "+Arrêt d’un thymorégulateur", "+Isolement social", "+Violences conjugales", "Allaitement maternel", "Bon soutien du conjoint")))
C(Carte("ppsy-antenatal", "69-04", "signes", "Sémiologie anténatale", "truefalse", 3,
    "Vrai ou faux sur les troubles psychiques pendant la grossesse ?",
    ["Symptômes souvent attribués à la grossesse"],
    ["Asthénie", "Déni de grossesse"],
    "Masqués",
    "Spécificités anténatales : symptômes dépressifs (fatigue, troubles du sommeil, de l’appétit) souvent attribués à tort à la grossesse, anxiété centrée sur la grossesse et l’enfant, ambivalence, consommation de substances, déni de grossesse (méconnaissance de la grossesse au-delà du premier trimestre, parfois jusqu’à l’accouchement), vomissements incoercibles. Repérage lors de l’entretien prénatal précoce (4e mois) et de l’entretien postnatal précoce.",
    CNUP, saisie=vrai_faux("V La fatigue dépressive est souvent attribuée à la grossesse | La fatigue dépressive est facilement repérée", "V L’entretien prénatal précoce aide au repérage | L’entretien prénatal précoce est inutile au repérage", "F Le déni de grossesse n’existe pas après 12 SA | Le déni de grossesse peut persister jusqu’au terme", "F La grossesse protège des troubles psychiques | La grossesse n’exclut pas un trouble psychique")))
C(Carte("ppsy-postnatal", "69-05", "signes", "Sémiologie postnatale", "multi", 2,
    "Signes évocateurs d’une psychose puerpérale ?",
    ["Délire centré sur l’enfant"],
    ["Confusion", "Instabilité"],
    "Urgence",
    "Psychose puerpérale : début brutal, souvent dans les 2 à 3 semaines après l’accouchement, après une insomnie, avec éléments confusionnels (désorientation, perplexité), fluctuations rapides de l’humeur (maniaques, dépressives ou mixtes), délire centré sur l’enfant (enfant changé, possédé, en danger, négation de la maternité), hallucinations. Risques de suicide et d’infanticide : urgence psychiatrique. Dépression du post-partum : tristesse, culpabilité, sentiment d’incapacité maternelle, phobies d’impulsion (peur de faire du mal à l’enfant), retentissement sur le lien mère-enfant.",
    CNUP, saisie=multiple("+Délire centré sur l’enfant", "+Éléments confusionnels", "+Fluctuations rapides de l’humeur", "+Début dans les premières semaines", "Résolution spontanée en 48 heures", "Début après 2 ans")))
C(Carte("ppsy-differentiels", "69-06", "maladies", "Diagnostics différentiels en périnatalité", "multi", 2,
    "Diagnostics non psychiatriques à éliminer devant un tableau psychiatrique du post-partum ?",
    ["Thrombophlébite cérébrale"],
    ["Bilan endocrinien", "Pression artérielle"],
    "Organique",
    "Diagnostics différentiels non psychiatriques : thyroïdite du post-partum (hyper puis hypothyroïdie), thrombophlébite cérébrale, éclampsie et syndrome d’encéphalopathie postérieure réversible, syndrome de Sheehan, encéphalite (auto-immune anti-NMDA), hypoglycémie, anémie sévère, infection (méningite, sepsis du post-partum), sevrage ou intoxication, effets de médicaments (corticoïdes, bromocriptine). Diagnostics psychiatriques : post-partum blues, trouble anxieux, TOC du post-partum, trouble de stress post-traumatique.",
    CNUP, saisie=multiple("+Thrombophlébite cérébrale", "+Thyroïdite du post-partum", "+Éclampsie", "+Syndrome de Sheehan", "Varicelle", "Conjonctivite")))
C(Carte("ppsy-bilan", "69-07", "biologie", "Bilan en urgence en périnatalité", "multi", 3,
    "Examens en urgence devant une psychose puerpérale inaugurale ?",
    ["TSH"],
    ["Cause neurologique", "Cause métabolique"],
    "Éliminer",
    "Bilan en urgence : examen clinique et neurologique complet, constantes (pression artérielle, température), hémogramme, ionogramme, calcémie, glycémie, CRP, TSH, protéinurie, bilan hépatique, toxiques selon le contexte ; imagerie cérébrale (IRM avec séquences veineuses) en cas de signes neurologiques, de céphalées, de confusion, d’atypie ou de premier épisode, à la recherche d’une thrombophlébite cérébrale ou d’une encéphalopathie ; ponction lombaire et EEG si suspicion d’encéphalite.",
    CNUP, saisie=multiple("+TSH", "+Pression artérielle et protéinurie", "+Imagerie cérébrale si atypie", "+Glycémie", "Hystérosalpingographie", "Coloscopie")))
C(Carte("ppsy-pec", "69-08", "prises-en-charge", "Principes de prise en charge périnatale", "truefalse", 2,
    "Vrai ou faux sur la prise en charge des troubles psychiques périnatals ?",
    ["Hospitalisation mère-bébé si possible"],
    ["Lien mère-enfant", "Allaitement"],
    "Mère et enfant",
    "Principes : repérage précoce (entretiens prénatal et postnatal précoces), coordination entre obstétrique, pédiatrie, psychiatrie périnatale, PMI et médecin traitant ; préservation du lien mère-enfant (unités d’hospitalisation mère-bébé) ; évaluation du risque suicidaire et du risque pour l’enfant ; traitement adapté à la grossesse et à l’allaitement (balance bénéfice-risque, sertraline souvent choisie, valproate contre-indiqué) ; poursuite d’un traitement thymorégulateur efficace chez la bipolaire et prévention du post-partum ; psychose puerpérale : hospitalisation en urgence, antipsychotique, thymorégulateur, électroconvulsivothérapie si besoin.",
    CNUP, saisie=vrai_faux("V Les unités mère-bébé préservent le lien | Les unités mère-bébé séparent la mère de l’enfant", "V Le risque suicidaire est évalué | Le risque suicidaire n’est pas évalué", "F Le valproate est le thymorégulateur de choix pendant la grossesse | Le valproate est contre-indiqué pendant la grossesse", "F Un traitement psychotrope interdit l’allaitement | Certains psychotropes sont compatibles avec l’allaitement")))

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 17) ---
C(Carte("ppsy-t-def1", "069-01", "maladies", "Troubles psychiques du post-partum", "match", 4,
    "Post-partum : trouble ?",
    ["Appariement"],
    ["Délai", "Fréquence"],
    "Définitions",
    "Post-partum blues : 50 à 80 % des accouchées, vers J3, labilité émotionnelle, spontanément résolutif en moins de 2 semaines. Psychose puerpérale : le plus souvent dans les 2 premières semaines, confusion et délire, souvent forme inaugurale d’un trouble bipolaire. Dépression périnatale : début pendant la grossesse ou dans l’année.",
    CNUP, saisie=appariement(("Labilité vers J3", "Post-partum blues"), ("Délire et confusion", "Psychose puerpérale"), ("Tristesse > 2 semaines", "Dépression périnatale"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("ppsy-i-dd1", "069-06", "maladies", "Post-partum : diagnostics différentiels", "multiple", 4,
    "Trouble psychique du post-partum : diagnostics différentiels organiques ?",
    ["Thrombophlébite cérébrale", "Encéphalite anti-NMDA", "Encéphalopathie postérieure réversible", "Thyroïdite du post-partum"],
    ["Organique", "Neurologique"],
    "Différentiels",
    "Non psychiatriques : thrombophlébite cérébrale, syndrome d’encéphalopathie postérieure réversible (éclampsie), encéphalite auto-immune anti-NMDA, thyroïdite du post-partum, syndrome de Sheehan, anémie sévère, effets de médicaments. Psychiatriques : baby blues, dépression, trouble de stress post-traumatique.",
    CNUP, saisie=multiple("+Thrombophlébite cérébrale", "+Encéphalite anti-NMDA", "+Encéphalopathie postérieure réversible", "+Thyroïdite du post-partum", "Hernie discale", "Migraine sans aura")))
C(Carte("ppsy-i-dd2", "069-06", "maladies", "Baby blues ou dépression", "unique", 3,
    "Tristesse et pleurs persistant 3 semaines après l’accouchement : évoquer ?",
    ["Dépression du post-partum"],
    ["Durée", "Blues"],
    "Différentiel",
    "Le baby blues survient vers J3-J5 et dure moins de 2 semaines ; au-delà, ou s’il est intense, évoquer une dépression du post-partum.",
    CNUP, saisie=unique("+Dépression du post-partum", "Baby blues simple", "Fatigue normale", "Psychose puerpérale d’emblée")))
C(Carte("ppsy-i-bil1", "069-07", "imagerie", "Post-partum : bilan urgent", "multiple", 4,
    "Tableau psychiatrique aigu du post-partum : bilan en urgence ?",
    ["Examen neurologique complet", "IRM avec séquences veineuses", "Bilan hépatique", "TSH"],
    ["Thrombophlébite", "Organique"],
    "Bilan",
    "Bilan en urgence : examen clinique et neurologique complet, NFS, ionogramme, calcémie, glycémie, bilan hépatique, TSH, toxiques ; IRM avec séquences veineuses à la recherche d’une thrombophlébite cérébrale si céphalées, signes neurologiques ou tableau atypique.",
    CNUP, saisie=multiple("+Examen neurologique complet", "+IRM avec séquences veineuses", "+Bilan hépatique", "+TSH", "Coloscopie", "Scintigraphie osseuse")))
C(Carte("ppsy-i-pp1", "069-05", "signes", "Psychose puerpérale", "truefalse", 4,
    "Psychose puerpérale : vrai ou faux ?",
    ["Évaluer"],
    ["Urgence", "Insomnie"],
    "Psychose",
    "Psychose puerpérale : début brutal, souvent dans les 2 à 3 semaines après l’accouchement, après une insomnie ; tableau confuso-délirant fluctuant, thymique ; urgence (risque suicidaire et d’infanticide). Dépression du post-partum : sentiment d’incapacité maternelle, culpabilité, retentissement sur le lien mère-enfant.",
    ENCMM, saisie=vrai_faux("V Début souvent dans les 2 à 3 semaines | Début souvent après 6 mois", "V Insomnie souvent inaugurale | Hypersomnie souvent inaugurale", "V Urgence psychiatrique | Surveillance simple à domicile")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("ppsy-l-ant1", "069-04", "signes", "Troubles psychiques anténatals", "multiple", 4,
    "Grossesse : signes d’alerte psychique ?",
    ["Méconnaissance de la grossesse tardive", "Vomissements incoercibles", "Consommation de substances"],
    ["Grossesse", "Périnatalité"],
    "Spécificités",
    "Spécificités anténatales : anxiété centrée sur la grossesse et le fœtus, ambivalence excessive, déni ou méconnaissance de la grossesse au-delà du premier trimestre, vomissements incoercibles, suivi irrégulier, consommation de substances ; symptômes dépressifs souvent attribués à tort à la grossesse.",
    ENCMM, saisie=multiple("+Méconnaissance de la grossesse tardive", "+Vomissements incoercibles", "+Consommation de substances", "Nausées du 1er trimestre", "Fatigue modérée")))
C(Carte("ppsy-l-ant2", "069-04", "signes", "Ambivalence de la grossesse", "truefalse", 3,
    "Psychiatrie anténatale : vrai ou faux ?",
    ["Évaluer"],
    ["Grossesse", "Périnatalité"],
    "Sémiologie",
    "Une ambivalence modérée vis-à-vis de la grossesse est normale ; elle devient préoccupante si elle est massive. L’anxiété centrée sur la grossesse est fréquente. Le déni au-delà du premier trimestre est un signe d’alerte.",
    CNUP, saisie=vrai_faux("V Ambivalence modérée normale | Ambivalence modérée pathologique", "V Déni au-delà du 1er trimestre préoccupant | Déni au-delà du 1er trimestre banal", "V Anxiété sur la grossesse fréquente | Anxiété sur la grossesse rare")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("ppsy-a-fdr1", "069-03", "etiologies", "Troubles psychiques périnataux : facteurs", "multiple", 3,
    "Dépression du post-partum : facteurs de risque ?",
    ["Épisode dépressif antérieur", "Anxiété anténatale", "Grossesse non désirée"],
    ["Périnatal", "Vulnérabilité"],
    "Facteurs",
    "Facteurs de risque : antécédent d’épisode dépressif, anxiété anténatale, grossesse non désirée, isolement, violences, précarité. Le trouble bipolaire est le principal facteur de psychose puerpérale, majoré par l’arrêt d’un traitement thymorégulateur pendant la grossesse.",
    CNUP, saisie=multiple("+Épisode dépressif antérieur", "+Anxiété anténatale", "+Grossesse non désirée", "Allaitement maternel", "Accouchement par voie basse")))
C(Carte("ppsy-a-fdr2", "069-03", "etiologies", "Psychose puerpérale : facteur principal", "unique", 3,
    "Psychose puerpérale : principal facteur de risque ?",
    ["Trouble bipolaire"],
    ["Thymorégulateur", "Post-partum"],
    "Facteurs",
    "Le trouble bipolaire est le principal facteur de risque de psychose puerpérale, surtout après l’arrêt d’un traitement thymorégulateur pendant la grossesse.",
    CNUP, saisie=unique("+Trouble bipolaire", "Trouble anxieux généralisé", "Césarienne", "Primiparité")))

# --- couverture 2026-12 (vague 37) ---

# --- couverture 2026-12 (vague 43) ---
C(Carte("ppsy-k3-bil1", "069-07", "biologie", "Psychiatrie périnatale : bilan urgent", "multiple", 3,
    "Premier épisode psychiatrique du post-partum : examens urgents ?",
    ["IRM avec séquences veineuses si céphalées", "TSH", "EEG si suspicion d’encéphalite"],
    ["Post-partum", "Confusion"],
    "Bilan",
    "Bilan en urgence devant un premier épisode du post-partum (psychose puerpérale) : NFS, ionogramme, calcémie, glycémie, TSH, bilan hépatique, toxiques selon le contexte ; IRM avec séquences veineuses à la recherche d’une thrombophlébite cérébrale si céphalées ou signes neurologiques ; ponction lombaire et EEG si suspicion d’encéphalite.",
    ENCMM, saisie=multiple("+IRM avec séquences veineuses si céphalées", "+TSH", "+EEG si suspicion d’encéphalite", "Ostéodensitométrie", "Coloscopie")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("ppsy-u3-pp1", "069-02", "seuils", "Dépression du post-partum : fréquence", "unique", 2,
    "Dépression du post-partum : fréquence ?",
    ["10 à 15 %"],
    ["Post-partum", "Humeur"],
    "Fréquence",
    "Épidémiologie périnatale : baby blues 50 à 80 % des accouchées (transitoire) ; dépression du post-partum 10 à 15 % ; psychose puerpérale 1 à 2 pour 1 000 ; le suicide est une des premières causes de mortalité maternelle en France (ENCMM).",
    ENCMM, saisie=unique("+10 à 15 %", "50 à 80 %", "1 à 2 pour 1 000", "Moins de 1 %")))
C(Carte("ppsy-u3-umb1", "069-08", "prises-en-charge", "Psychose puerpérale : hospitalisation", "unique", 2,
    "Psychose puerpérale : lieu d’hospitalisation à privilégier ?",
    ["Unité mère-bébé"],
    ["Post-partum", "Lien"],
    "Lieu",
    "Principes périnataux : évaluation du risque suicidaire et infanticide, prise en charge conjointe (psychiatrie périnatale), hospitalisation en unité mère-bébé quand c’est possible pour préserver le lien, choix des psychotropes selon la grossesse et l’allaitement (valproate contre-indiqué chez la femme en âge de procréer).",
    CNUP, saisie=unique("+Unité mère-bébé", "Maternité avec bébé en pouponnière", "Psychiatrie adulte, mère seule", "Domicile sans suivi")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-069-01", "069-01", "sante-publique", "Post-partum", "unique", 4,
    "Baby blues : quelle part des accouchées est concernée ?",
    ["50 à 80 %"],
    ["Transitoire", "Premiers jours"],
    "Proportion",
    "Très fréquent et bénin, à la différence de la dépression du post-partum (10 à 20 %).",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 69 Troubles psychiques de la grossesse et du post-partum", "https://www.asso-aesp.fr"), saisie=unique("+50 à 80 %", "1 à 2 %", "10 à 15 %", "Près de 100 %")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-069-02", "069-05", "signes", "Psychiatrie périnatale", "unique", 7,
    "Baby blues : quel jour après l’accouchement ?",
    ["Vers le 3e jour"],
    ["Pleurs, irritabilité", "Moins d’une semaine"],
    "Délai",
    "Au-delà de 15 jours : dépression.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 69 Troubles psychiques de la grossesse et du post-partum", "https://www.asso-aesp.fr"), saisie=unique("+Vers le 3e jour", "Vers le 30e jour", "Le premier jour", "Au 6e mois")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-069-03", "069-02", "sante-publique", "Psychiatrie périnatale", "unique", 7,
    "Psychose puerpérale : quelle fréquence ?",
    ["1 à 2 pour 1 000"],
    ["Deux premières semaines", "Antécédent bipolaire : bien plus"],
    "Seuil",
    "Récidive ≈ 30-50 %.",
    ("Santé publique France-Inserm · Enquête nationale confidentielle sur les morts maternelles (2013-2015)", "https://www.santepubliquefrance.fr"), saisie=unique("+1 à 2 pour 1 000", "1 à 2 pour 10", "1 pour 100 000", "1 pour 1 million")))
C(Carte("v71-069-01", "069-01", "maladies", "Délai du baby blues", "unique", 4,
    "Tristesse du post-partum : au-delà de quelle durée n’est-ce plus un baby blues ?",
    ["2 semaines"],
    ["Pleurs", "Échelle d’Édimbourg"],
    "Durée",
    "Le baby blues culmine vers J3 et cède en une dizaine de jours. S’il dure plus de 2 semaines, chercher une dépression.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 69 Troubles psychiques de la grossesse et du post-partum", "https://www.asso-aesp.fr"), saisie=unique("+2 semaines", "2 jours", "3 mois", "6 mois")))
C(Carte("v71-069-02", "069-08", "prises-en-charge", "Entretien postnatal", "unique", 5,
    "Entretien postnatal précoce : à quel moment après l’accouchement ?",
    ["4 à 8 semaines"],
    ["Obligatoire", "Dépression"],
    "Dépistage",
    "Obligatoire depuis juillet 2022, entre la 4e et la 8e semaine, par une sage-femme ou un médecin. Un second est proposé aux femmes à risque.",
    ("Assurance Maladie, 2024", "https://www.ameli.fr/"), saisie=unique("+4 à 8 semaines", "2 à 3 jours", "6 à 9 mois", "1 à 2 ans")))
C(Carte("v71-069-03", "069-08", "medicaments", "Antidépresseur et allaitement", "unique", 6,
    "Dépression du post-partum et allaitement : quel antidépresseur choisir ?",
    ["Sertraline"],
    ["Faible passage dans le lait", "CRAT"],
    "Choix",
    "Sertraline et paroxétine passent très peu dans le lait. Vérifier sur le site du CRAT.",
    ("CRAT, 2024", "https://www.lecrat.fr/"), saisie=unique("+Sertraline", "Fluoxétine", "Doxépine", "Clomipramine")))
C(Carte("v71-069-04", "069-06", "maladies", "Sheehan", "unique", 7,
    "Accouchement hémorragique, puis absence de montée de lait et asthénie : quel diagnostic ?",
    ["Syndrome de Sheehan"],
    ["Nécrose hypophysaire", "Aménorrhée"],
    "Diagnostic différentiel",
    "Nécrose de l’antéhypophyse après choc hémorragique : agalactie, aménorrhée, insuffisance corticotrope. Substituer le cortisol en premier.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 69 Troubles psychiques de la grossesse et du post-partum", "https://www.asso-aesp.fr"), saisie=unique("+Syndrome de Sheehan", "Dépression du post-partum", "Thyroïdite silencieuse", "Mastite débutante")))
C(Carte("v71-069-05", "069-06", "etiologies", "Thyroïdite du post-partum", "unique", 6,
    "Irritabilité et palpitations 3 mois après l’accouchement : quelle cause endocrinienne ?",
    ["Thyroïdite du post-partum"],
    ["Anti-TPO", "Hypothyroïdie ensuite"],
    "Diagnostic différentiel",
    "Hyperthyroïdie transitoire entre 1 et 6 mois, puis hypothyroïdie. Doser la TSH devant tout trouble de l’humeur du post-partum.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 69 Troubles psychiques de la grossesse et du post-partum", "https://www.asso-aesp.fr"), saisie=unique("+Thyroïdite du post-partum", "Insuffisance surrénale", "Prolactinome", "Hyperparathyroïdie")))
C(Carte("v71-069-06", "069-08", "medicaments", "Lithium et allaitement", "unique", 7,
    "Mère traitée par lithium : que conseiller pour l’alimentation du nouveau-né ?",
    ["Lait infantile"],
    ["Passage lacté important", "Rein immature"],
    "Alimentation",
    "Le lithium passe largement dans le lait et le nouveau-né l’élimine mal : l’allaitement est déconseillé.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 69 Troubles psychiques de la grossesse et du post-partum", "https://www.asso-aesp.fr"), saisie=unique("+Lait infantile", "Allaitement exclusif", "Allaitement la nuit", "Lait de vache")))
C(Carte("v71-069-07", "069-03", "etiologies", "Un antécédent à demander", "unique", 1,
    "Grossesse en cours : quel antécédent psychiatrique fait craindre un délire en post-partum immédiat ?",
    ["Trouble bipolaire"],
    ["Risque de une femme sur quatre environ", "Lithium discuté"],
    "Facteur",
    "Le lithium se discute en prévention.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 69 Troubles psychiques de la grossesse et du post-partum", "https://www.asso-aesp.fr"), saisie=unique("+Trouble bipolaire", "Phobie des araignées", "Trouble anxieux léger", "Boulimie")))
C(Carte("v71-069-08", "069-01", "sante-publique", "Des larmes ordinaires", "unique", 1,
    "Sur dix accouchées, combien vivent un baby blues ?",
    ["5 à 8"],
    ["Entre J2 et J5", "Aucun médicament"],
    "Nombre",
    "Il survient entre J2 et J5.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 69 Troubles psychiques de la grossesse et du post-partum", "https://www.asso-aesp.fr"), saisie=unique("+5 à 8", "0 à 1", "2 à 3", "9 à 10")))
C(Carte("v71-069-09", "069-01", "seuils", "Quand la tristesse s’installe", "unique", 1,
    "Pleurs débutés au troisième jour : passé quel délai évoquer une dépression du post-partum ?",
    ["2 semaines"],
    ["Échelle d’Édimbourg", "Retentissement sur le lien"],
    "Délai",
    "On propose l’échelle d’Édimbourg.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 69 Troubles psychiques de la grossesse et du post-partum", "https://www.asso-aesp.fr"), saisie=unique("+2 semaines", "2 jours", "5 jours", "2 heures")))
C(Carte("v71-069-10", "069-05", "signes", "Des larmes sans raison", "unique", 5,
    "Pleurs et irritabilité banals du post-partum : quand culminent-ils ?",
    ["Vers le 3e jour"],
    ["Disparition en moins de deux semaines", "Rassurer"],
    "Moment",
    "Au-delà de deux semaines, on évoque une dépression.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 69 Troubles psychiques de la grossesse et du post-partum", "https://www.asso-aesp.fr"), saisie=unique("+Vers le 3e jour", "Dès la première heure", "Vers la 6e semaine", "Au retour des règles")))
