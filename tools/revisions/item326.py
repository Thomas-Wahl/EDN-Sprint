"""Item 326 · Cadre réglementaire de la prescription thérapeutique et recommandations pour le bon usage."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNPM = ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org")
HAS = ("HAS · Commission de la transparence : SMR et ASMR", "https://www.has-sante.fr")
CSP = ("Code de la santé publique, art. L. 5121-12-1 (prescription hors AMM) et L. 5125-23 (substitution)", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[326], theme={326: "prevention"}, icone={326: "drug"}, etiquette={326: "Prescription"})
C = LOT.cartes.append

C(Carte("presc-cadres", "326-01", "methodologie", "Cadres juridiques de prescription", "truefalse", 1,
    "Prescription hors AMM : vrai ou faux ?",
    ["Possible si aucune alternative appropriée"],
    ["Mention", "Information"],
    "Cadres",
    "La prescription se fait normalement dans le cadre de l’AMM. Hors AMM, elle est possible en l’absence d’alternative médicamenteuse appropriée et si le prescripteur la juge indispensable au regard des données acquises de la science, ou dans un cadre de prescription compassionnelle (CPC, ex-RTU) : il doit informer le patient (absence d’alternative, risques, bénéfices, non-remboursement), porter la mention « prescription hors AMM » sur l’ordonnance et motiver sa décision dans le dossier. Autres cadres : accès précoce et accès compassionnel (ex-ATU), médicaments à prescription restreinte (réserve hospitalière, prescription initiale hospitalière, prescription réservée à certains spécialistes, surveillance particulière), stupéfiants sur ordonnance sécurisée.",
    CSP, saisie=vrai_faux("V Le patient doit être informé | Le patient n’a pas à être informé", "V La mention hors AMM figure sur l’ordonnance | La mention hors AMM est facultative sur l’ordonnance", "V Elle se justifie par les données acquises de la science | Elle se justifie par la conviction du prescripteur", "F Elle est interdite en France | Elle est autorisée en France sous conditions", "F Elle est toujours remboursée | Elle n’est pas toujours remboursée")))
C(Carte("presc-generique", "326-02", "medicaments", "Générique et biosimilaire", "sort", 1,
    "Caractéristique d’un générique ou d’un biosimilaire ?",
    ["Bioéquivalence démontrée : générique"],
    ["Chimique", "Biologique"],
    "Génériques",
    "Générique : même composition qualitative et quantitative en principe actif et même forme pharmaceutique que le princeps, bioéquivalence démontrée (intervalle de confiance du rapport des AUC et Cmax entre 80 et 125 %), excipients pouvant différer (excipients à effet notoire) ; substitution par le pharmacien sauf mention « non substituable » justifiée ; prescription en DCI obligatoire. Biosimilaire : médicament biologique similaire mais non identique à une référence (variabilité des procédés biologiques), qualité, efficacité et sécurité comparables démontrées ; interchangeabilité décidée par le prescripteur, substitution par le pharmacien limitée aux groupes autorisés.",
    CNPM, saisie=tri("Générique", "Biosimilaire", a=["Bioéquivalence démontrée", "Molécule chimique identique", "Excipients pouvant différer"], b=["Médicament biologique similaire non identique", "Variabilité liée au procédé de production", "Substitution limitée aux groupes autorisés"])))
C(Carte("presc-smr", "326-03", "methodologie", "SMR et ASMR", "match", 2,
    "Associez chaque indice à son rôle.",
    ["ASMR → progrès par rapport à l’existant"],
    ["Remboursement", "Prix"],
    "SMR et ASMR",
    "Évalués par la Commission de la transparence de la HAS. SMR (service médical rendu) : intérêt clinique du médicament (gravité de la maladie, efficacité et effets indésirables, place dans la stratégie, intérêt de santé publique) ; il conditionne le remboursement (important 65 %, modéré 30 %, faible 15 %, insuffisant : non remboursable). ASMR (amélioration du service médical rendu) : progrès apporté par rapport aux traitements existants (I majeure à V absente), qui sert à la négociation du prix avec le CEPS. L’AMM (ANSM ou EMA) évalue le rapport bénéfice/risque.",
    HAS, saisie=appariement(("SMR", "Conditionne le remboursement"), ("ASMR", "Progrès par rapport à l’existant"), ("AMM", "Rapport bénéfice/risque"), ("ASMR V", "Absence d’amélioration"))))
C(Carte("presc-acteurs", "326-04", "methodologie", "Rôle des professionnels", "multi", 3,
    "Rôle et responsabilité du pharmacien dans l’exécution d’une prescription ?",
    ["Analyse, délivrance, substitution, refus si danger"],
    ["Validation", "Information du patient"],
    "Acteurs",
    "Le prescripteur (médecin, chirurgien-dentiste, sage-femme, infirmier en pratique avancée et autres professionnels dans leur champ) est responsable de son choix, de sa rédaction et de l’information du patient. Le pharmacien analyse l’ordonnance (posologies, interactions, contre-indications), délivre, peut substituer un générique, conseille et peut refuser de délivrer s’il y a danger pour le patient, en informant le prescripteur. L’infirmier administre et surveille. Chacun engage sa responsabilité ; sur le plan économique, le remboursement suppose une prescription conforme aux indications et aux règles (ordonnance bizone ALD, médicaments d’exception).",
    CNPM, saisie=multiple("+Analyse pharmaceutique de l’ordonnance", "+Substitution générique possible", "+Refus de délivrer si danger", "+Conseil au patient", "Modifier une posologie dangereuse sans prévenir", "Pas de responsabilité légale")))
C(Carte("presc-benefice-risque", "326-05", "methodologie", "Rapport bénéfice/risque", "multi", 1,
    "Rapport bénéfice/risque et bénéfice net : vrais énoncés ?",
    ["Bénéfice net : bénéfice moins risques"],
    ["NNT", "Échelle"],
    "Bénéfice/risque",
    "Le rapport bénéfice/risque met en balance l’efficacité attendue (critères cliniquement pertinents, taille de l’effet, nombre de patients à traiter NNT) et les risques (effets indésirables, nombre nécessaire pour nuire NNH). Le bénéfice net soustrait les dommages au bénéfice sur des critères importants pour le patient. Il s’appuie sur les essais randomisés, méta-analyses et données de pharmacovigilance, et doit s’exprimer en risque absolu plutôt qu’en risque relatif. Il varie selon le risque de base du patient.",
    CNPM, saisie=multiple("+Il dépend du risque de base du patient", "+Le risque absolu est plus informatif", "+Le NNT mesure le bénéfice", "+La pharmacovigilance complète les essais", "Il est fixe d’un patient à l’autre", "La réduction relative du risque suffit")))
C(Carte("presc-dpc", "326-06", "methodologie", "DPC et sources d’information", "multi", 2,
    "Sources d’information fiables sur le médicament ?",
    ["Recommandations HAS, ANSM, revues indépendantes"],
    ["Indépendance", "Transparence"],
    "DPC",
    "Le développement professionnel continu (DPC) est une obligation triennale pour les professionnels de santé : formation continue, analyse des pratiques, gestion des risques. Sources fiables : recommandations des sociétés savantes et de la HAS, avis de la Commission de la transparence, informations de sécurité de l’ANSM, résumés des caractéristiques du produit, revues à comité de lecture et revues indépendantes. Apprécier le niveau de preuve et les liens d’intérêts (base Transparence Santé) ; la visite médicale et la publicité ne sont pas des sources indépendantes.",
    CNPM, saisie=multiple("+Recommandations de la HAS", "+Informations de sécurité de l’ANSM", "+Revues à comité de lecture", "+Vérification des liens d’intérêts", "Visite médicale du laboratoire comme source indépendante", "Forums de patients")))
C(Carte("presc-individualiser", "326-07", "prises-en-charge", "Ajuster au patient", "multi", 2,
    "Éléments à prendre en compte pour ajuster une prescription ?",
    ["Âge, fonction rénale, grossesse, interactions"],
    ["Terrain", "Décision partagée"],
    "Individualisation",
    "Le rapport bénéfice/risque se module selon le patient : âge (sujet âgé, enfant), poids, fonction rénale et hépatique, grossesse et allaitement, comorbidités, polymédication et interactions, antécédents d’effets indésirables, observance prévisible, préférences et valeurs du patient (décision partagée), contexte social et coût. On adapte la molécule, la dose, la forme, la durée et la surveillance.",
    CNPM, saisie=multiple("+Clairance de la créatinine", "+Grossesse", "+Interactions médicamenteuses", "+Préférences du patient", "Groupe sanguin", "Couleur du comprimé")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "presc-acteurs": "edn-326-04-v58",
    "presc-cadres": "lot-326-01",
    "presc-generique": "lot-326-02",
    "presc-smr": "lot-326-03",
    "presc-benefice-risque": "lot-326-05",
    "presc-dpc": "lot-326-06",
    "presc-individualiser": "lot-326-07"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("presc-w-cadre", "326-01", "methodologie", "Cadres juridiques de prescription", "single", 6,
    "Médicament hors AMM prescrit par un médecin : conditions requises ?",
    ["Absence d’alternative et données"],
    ["Hors AMM", "Mention sur l’ordonnance", "Information du patient"],
    "Justification",
    "Prescription hors AMM possible en l’absence d’alternative appropriée et si le médecin la juge indispensable au regard des données acquises de la science ; mention « hors AMM », information du patient, non remboursé.",
    CSP, saisie=unique("+Absence d’alternative et données", "Accord de l’ARS", "Avis de la HAS", "Accord du laboratoire")))
C(Carte("presc-w-gen", "326-02", "medicaments", "Générique et biosimilaire", "single", 6,
    "Générique : propriété exigée par rapport au médicament de référence ?",
    ["Bioéquivalence"],
    ["Même principe actif", "Pharmacocinétique", "Excipients"],
    "Équivalence",
    "Générique : même composition qualitative et quantitative en principe actif, même forme pharmaceutique, bioéquivalence démontrée ; les excipients peuvent différer. Biosimilaire : similaire, pas identique.",
    CNPM, saisie=unique("+Bioéquivalence", "Nouvel essai de phase 3", "Excipients identiques", "Même nom commercial que le princeps")))
C(Carte("presc-w-br", "326-05", "methodologie", "Bénéfice et risque", "single", 6,
    "Bénéfice net d’un traitement : définition ?",
    ["Bénéfice moins les risques"],
    ["Différence", "Balance", "Événements évités"],
    "Soustraction",
    "Bénéfice net : bénéfice attendu (événements évités) diminué des risques (effets indésirables graves). Le rapport bénéfice/risque est évalué à l’AMM, puis par le prescripteur pour chaque patient.",
    HAS, saisie=unique("+Bénéfice moins les risques", "Prix remboursé du médicament", "Efficacité en essai", "Rapport entre coût et années de vie gagnées")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("presc-q-gen1", "326-02", "methodologie", "Non substituable", "single", 5,
    "Refus de substitution par un générique : mention requise sur l’ordonnance ?",
    ["« Non substituable » justifiée"],
    ["Pharmacien", "Exception", "Justification"],
    "Mention",
    "Générique : même composition qualitative et quantitative en principe actif, même forme pharmaceutique, bioéquivalence démontrée ; substitution par le pharmacien sauf mention « non substituable » justifiée (marge thérapeutique étroite, enfant, contre-indication à un excipient) ; biosimilaire : similarité démontrée, substitution encadrée.",
    CSP, saisie=unique("+« Non substituable » justifiée", "« Princeps seulement »", "« Sans générique »", "« Ne pas substituer » sans motif")))
C(Carte("presc-q-gen2", "326-02", "methodologie", "Biosimilaire", "single", 5,
    "Biosimilaire : ce qui est démontré par rapport au biologique de référence ?",
    ["Similarité"],
    ["Biologique", "Comparabilité", "Variabilité"],
    "Définition",
    "Un biosimilaire n’est pas strictement identique au médicament biologique de référence (variabilité biologique) : on démontre sa similarité en qualité, efficacité et sécurité.",
    HAS, saisie=unique("+Similarité", "Identité moléculaire stricte", "Supériorité clinique", "Bioéquivalence chimique")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("presc-h-br1", "326-05", "methodologie", "Bénéfice net : risque absolu", "truefalse", 5,
    "Bénéfice net d’un traitement : vrai ou faux ?",
    ["Exprimé en risque absolu"],
    ["Dommages", "NNT"],
    "Méthode",
    "Le bénéfice net soustrait les dommages au bénéfice, sur des critères importants pour le patient (mortalité, morbidité, qualité de vie) ; il doit s’exprimer en risque absolu (réduction absolue, NNT/NNH) plutôt qu’en risque relatif, qui surestime l’effet perçu.",
    CNPM, saisie=vrai_faux("V Le NNT découle de la réduction absolue du risque | Le NNT découle de la réduction relative du risque",
                          "V Le risque relatif surestime l’effet perçu | Le risque relatif sous-estime l’effet perçu",
                          "F Un critère biologique intermédiaire suffit à juger le bénéfice | Un critère clinique important juge le bénéfice")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("presc-d-cad1", "326-01", "prises-en-charge", "Hors AMM", "single", 4,
    "Prescription hors AMM : obligation ?",
    ["Motiver dans le dossier, informer"],
    ["Code de la santé publique", "Justification"],
    "Cadre",
    "La prescription se fait normalement dans le cadre de l’AMM ; hors AMM possible en l’absence d’alternative appropriée, si indispensable selon les données acquises de la science : informer le patient, mentionner « hors AMM » sur l’ordonnance et motiver sa décision dans le dossier. Médicaments à prescription restreinte : réserve hospitalière, prescription initiale hospitalière, prescription réservée à certains spécialistes, surveillance particulière ; stupéfiants sur ordonnance sécurisée.",
    CNPM, saisie=unique("+Motiver dans le dossier, informer", "Accord préalable de l’ARS", "Signature du pharmacien", "Avis du comité d’éthique")))
C(Carte("presc-d-cad2", "326-01", "prises-en-charge", "Prescription restreinte", "multi", 5,
    "Catégories de médicaments à prescription restreinte ?",
    ["Réserve hospitalière, PIH, spécialiste, surveillance particulière"],
    ["Restriction", "AMM"],
    "Catégories",
    "Réserve hospitalière, prescription initiale hospitalière, prescription réservée à certains spécialistes, nécessitant une surveillance particulière.",
    CNPM, saisie=multiple("+Réserve hospitalière", "+Prescription initiale hospitalière", "+Réservée à certains spécialistes", "Vente libre", "Automédication")))
C(Carte("presc-d-cad3", "326-01", "prises-en-charge", "Stupéfiants", "single", 5,
    "Morphine orale : type d’ordonnance ?",
    ["Ordonnance sécurisée"],
    ["Stupéfiant", "28 jours"],
    "Support",
    "Stupéfiants sur ordonnance sécurisée, en toutes lettres, durée limitée (28 jours pour la morphine orale).",
    CNPM, saisie=unique("+Ordonnance sécurisée", "Ordonnance bizone", "Ordonnance simple", "Bon de commande")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("presc-r-ind1", "326-07", "prises-en-charge", "Bénéfice/risque individuel", "multiple", 4,
    "Ajuster le bénéfice/risque d’une prescription : éléments du patient ?",
    ["Âge et fonction rénale", "Antécédents d’effets indésirables", "Observance prévisible", "Préférences du patient"],
    ["Décision partagée", "Contexte"],
    "Individualisation",
    "Le rapport bénéfice/risque se module selon le patient : âge, poids, fonction rénale et hépatique, grossesse, comorbidités, interactions, antécédents d’effets indésirables, observance prévisible, contexte social, préférences (décision partagée) ; on adapte la molécule, la dose et la surveillance.",
    CNPM, saisie=multiple("+Âge et fonction rénale", "+Antécédents d’effets indésirables", "+Observance prévisible", "+Préférences du patient", "Prix public de la molécule", "Nouveauté du médicament")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("presc-o-pro1", "326-04", "methodologie", "Prescripteurs et responsabilité", "truefalse", 3,
    "Prescription et exécution : vrai ou faux ?",
    ["Évaluer"],
    ["Pharmacien", "Remboursement"],
    "Acteurs",
    "Prescripteurs : médecin, chirurgien-dentiste, sage-femme, infirmier en pratique avancée et autres professionnels dans leur champ. Le pharmacien analyse et délivre (devoir de refus si danger), l’infirmier administre. Chacun engage sa responsabilité ; le remboursement suppose une prescription conforme aux indications remboursables.",
    CSP, saisie=vrai_faux("V Sage-femme prescriptrice dans son champ | Sage-femme sans droit de prescription", "V Pharmacien responsable de sa délivrance | Pharmacien sans responsabilité propre", "V Remboursement lié aux indications | Remboursement hors indication garanti")))
C(Carte("presc-o-pro2", "326-04", "methodologie", "Rôle du pharmacien", "unique", 3,
    "Ordonnance dangereuse : devoir du pharmacien ?",
    ["Refuser ou contacter le prescripteur"],
    ["Délivrance", "Analyse"],
    "Pharmacien",
    "Le pharmacien analyse pharmaceutiquement l’ordonnance ; si l’intérêt du patient l’exige, il refuse de délivrer et en informe le prescripteur ; il engage sa responsabilité propre.",
    CSP, saisie=unique("+Refuser ou contacter le prescripteur", "Délivrer sans commentaire", "Modifier lui-même la molécule", "Signaler à la police sans prévenir le médecin")))
C(Carte("presc-o-smr1", "326-03", "sante-publique", "SMR et ASMR", "match", 4,
    "Indice et rôle : appariez.",
    ["Appariement"],
    ["Commission de la transparence", "HAS"],
    "SMR et ASMR",
    "Évalués par la Commission de la transparence de la HAS. SMR (intérêt clinique du médicament : efficacité, effets indésirables, gravité de la maladie, intérêt de santé publique) : conditionne le remboursement et son taux. ASMR (amélioration du service médical rendu, I à V) : progrès par rapport à l’existant, sert à la négociation du prix avec le CEPS.",
    HAS, saisie=appariement(("SMR", "Remboursement et son taux"), ("ASMR", "Négociation du prix"), ("CEPS", "Fixation du prix"))))
C(Carte("presc-o-smr2", "326-03", "sante-publique", "Critères du SMR", "multiple", 4,
    "Service médical rendu : critères ?",
    ["Gravité de la maladie", "Efficacité et effets indésirables", "Intérêt de santé publique", "Alternatives disponibles"],
    ["Transparence", "Remboursement"],
    "Critères",
    "Le SMR tient compte de la gravité de la maladie, du rapport efficacité/effets indésirables, de la place dans la stratégie thérapeutique et des alternatives, du caractère préventif, curatif ou symptomatique, de l’intérêt de santé publique.",
    HAS, saisie=multiple("+Gravité de la maladie", "+Efficacité et effets indésirables", "+Intérêt de santé publique", "+Alternatives disponibles", "Prix proposé par le laboratoire", "Chiffre d’affaires attendu")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("presc-i-dpc1", "326-06", "methodologie", "Sources d’information sur le médicament", "multiple", 4,
    "Information fiable sur le médicament : sources ?",
    ["Avis de la Commission de la transparence", "Résumés des caractéristiques du produit", "Recommandations des sociétés savantes", "Recommandations de la HAS"],
    ["Niveau de preuve", "Indépendance"],
    "Sources",
    "Le développement professionnel continu est une obligation triennale pour les professionnels de santé. Sources fiables : RCP, avis de la Commission de la transparence (SMR, ASMR), recommandations de la HAS et des sociétés savantes, revues indépendantes. Apprécier le niveau de preuve et les liens d’intérêts ; se méfier de la visite médicale promotionnelle.",
    HAS, saisie=multiple("+Avis de la Commission de la transparence", "+Résumés des caractéristiques du produit", "+Recommandations des sociétés savantes", "+Recommandations de la HAS", "Brochure promotionnelle du laboratoire", "Forum de patients non modéré")))
C(Carte("presc-i-dpc2", "326-06", "methodologie", "DPC : obligation", "unique", 3,
    "Développement professionnel continu : périodicité de l’obligation ?",
    ["Triennale"],
    ["Formation", "Professionnels"],
    "DPC",
    "Le DPC est une obligation triennale pour tous les professionnels de santé : actions de formation, d’évaluation des pratiques et de gestion des risques.",
    CSP, saisie=unique("+Triennale", "Annuelle", "Décennale", "Facultative")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("presc-r2-gen1", "326-02", "medicaments", "Générique : définition", "truefalse", 2,
    "Médicament générique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Princeps", "Substitution"],
    "Bioéquivalence",
    "Générique : même composition qualitative et quantitative en principe actif, même forme pharmaceutique que le princeps et bioéquivalence démontrée (intervalle de confiance à 90 % du rapport des AUC et des Cmax entre 80 et 125 %). Les excipients peuvent différer (excipients à effet notoire). Biosimilaire : qualité, efficacité et sécurité comparables démontrées.",
    HAS, saisie=vrai_faux("V Excipients pouvant différer | Excipients identiques exigés", "V IC du rapport des AUC 80-125 % | IC du rapport des AUC 50-150 %", "V Même forme pharmaceutique | Forme pharmaceutique libre")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("presc-c3-acces1", "326-01", "methodologie", "Accès précoce et compassionnel", "multiple", 3,
    "Cadres dérogatoires de prescription hors AMM ?",
    ["Accès précoce", "Accès compassionnel", "Durée limitée"],
    ["AMM", "Dérogation"],
    "Cadres",
    "La prescription se fait normalement dans le cadre de l’AMM ; dérogations : accès précoce (médicament présumé innovant, en attente d’AMM), accès compassionnel (pas de développement prévu, autorisation nominative ou cadre de prescription compassionnelle), pour une durée limitée ; hors AMM possible sans alternative, en motivant au dossier et en informant ; ordonnances sécurisées (28 jours pour la morphine orale).",
    CSP, saisie=multiple("+Accès précoce", "+Accès compassionnel", "+Durée limitée", "Libre choix sans information", "Absence de traçabilité")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("presc-e3-ag1", "326-07", "prises-en-charge", "Sujet âgé : prescription", "multiple", 2,
    "Prescription chez le sujet âgé : précautions ?",
    ["Doses initiales réduites", "Clairance de la créatinine", "Éviter les anticholinergiques"],
    ["Sujet âgé", "Ordonnance"],
    "Précautions",
    "Ajuster le rapport bénéfice/risque : âge (sujet âgé : réduire les doses, débuter faible et augmenter lentement, éviter les médicaments inappropriés : anticholinergiques, benzodiazépines à demi-vie longue), fonction rénale (clairance), hépatique, grossesse et allaitement, interactions, comorbidités, préférences et observance.",
    CNPM, saisie=multiple("+Doses initiales réduites", "+Clairance de la créatinine", "+Éviter les anticholinergiques", "Doubler les doses initiales", "Associer plusieurs psychotropes")))
C(Carte("presc-e3-smr1", "326-03", "sante-publique", "SMR : conséquence", "unique", 2,
    "Service médical rendu : conséquence principale ?",
    ["Taux de remboursement"],
    ["Médicament", "Évaluation"],
    "Conséquence",
    "Indices de la Commission de la transparence (HAS) : SMR (service médical rendu : important, modéré, faible, insuffisant ; détermine le remboursement et son taux ; critères : gravité, efficacité/effets indésirables, place dans la stratégie, intérêt de santé publique) ; ASMR (amélioration du SMR, I à V : progrès par rapport à l’existant, sert à la fixation du prix).",
    HAS, saisie=unique("+Taux de remboursement", "Prix du médicament", "Autorisation de mise sur le marché", "Durée du brevet")))
C(Carte("presc-e3-dpc1", "326-06", "methodologie", "Information sur le médicament : indépendance", "multiple", 2,
    "Information sur le médicament : sources indépendantes de l’industrie ?",
    ["Avis de la Commission de la transparence", "Base de données publique des médicaments", "Revues indépendantes"],
    ["Médicament", "Information"],
    "Sources",
    "Développement professionnel continu (obligation triennale) ; information fiable sur le médicament : RCP (ANSM), avis de la Commission de la transparence et recommandations HAS, revues indépendantes (Prescrire), base de données publique des médicaments, CRAT pour la grossesse ; prudence vis-à-vis de la visite médicale et des sources financées par l’industrie.",
    CSP, saisie=multiple("+Avis de la Commission de la transparence", "+Base de données publique des médicaments", "+Revues indépendantes", "Visite médicale du laboratoire", "Publicité grand public")))

# --- questions nouvelles v69 ---
C(Carte("v69-326-01", "326-05", "methodologie", "Combien en traiter", "unique", 5,
    "Un traitement réduit le risque absolu de 2 % : combien de patients traiter ?",
    ["50"],
    ["Pour éviter un événement", "Inverse de la réduction"],
    "100 divisé par la réduction",
    "NNT = 1 / réduction absolue du risque = 1 / 0,02. Il se lit avec la durée de l’étude et le nombre de patients à traiter pour nuire.",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+50", "2", "20", "200")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-326-01", "326-05", "methodologie", "Bénéfice-risque", "unique", 5,
    "Risque absolu de 4 % à 3 % : combien de patients traiter pour éviter un événement ?",
    ["100"],
    ["Inverse de la différence", "NNT"],
    "Nombre",
    "Réduction absolue 1 % : NNT = 1/0,01 = 100.",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+100", "4", "25", "1 000")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-326-02", "326-02", "sante-publique", "Biosimilaire", "unique", 6,
    "Biosimilaire : de quel type de médicament est-il la copie ?",
    ["Biologique"],
    ["Anticorps, insuline", "Traçabilité du lot"],
    "Santé publique",
    "Il n’est pas identique : production par cellules vivantes.",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+Biologique", "Chimique", "Homéopathique", "Phytothérapique")))
C(Carte("v70-326-03", "326-05", "scores", "Balance bénéfice/risque", "unique", 6,
    "Nombre à traiter de 20 : combien d’événements évités pour 100 traités ?",
    ["5"],
    ["Se compare entre essais", "Dépend du risque de base"],
    "Quantité",
    "NNT = 1 / réduction absolue du risque.",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+5", "2", "10", "20")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-326-04", "326-01", "methodologie", "Prescription", "unique", 5,
    "Ordonnance bizone : pour quels patients ?",
    ["Affection de longue durée"],
    ["Partie haute à 100 %", "Partie basse au taux habituel"],
    "Méthode",
    "La partie haute ne concerne que l’affection exonérée.",
    ("Code de la santé publique, art. L. 5121-12-1 (prescription hors AMM) et L. 5125-23 (substitution)", "https://www.legifrance.gouv.fr"), saisie=unique("+Affection de longue durée", "Femmes enceintes", "Enfants de moins de 6 ans", "Accidentés du travail")))
C(Carte("v70-326-05", "326-02", "medicaments", "Génériques", "unique", 7,
    "Épileptique stable : pourquoi éviter de changer de générique ?",
    ["Marge thérapeutique étroite"],
    ["Lamotrigine, ciclosporine", "Même fabricant"],
    "Traitement",
    "Avertir aussi pour la lévothyroxine.",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+Marge thérapeutique étroite", "Goût désagréable", "Coût plus élevé", "Conservation au froid")))
C(Carte("v70-326-06", "326-05", "methodologie", "Bénéfice-risque", "unique", 7,
    "NNT de 30, NNH de 300 : combien de bénéfices pour un effet grave ?",
    ["10"],
    ["Rapport des deux", "Sur le même effectif"],
    "Nombre",
    "300 traités : 10 évités, 1 effet grave.",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+10", "1", "30", "330")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-326-07", "326-03", "sante-publique", "Médicament", "unique", 7,
    "ASMR I : que signifie-t-elle ?",
    ["Progrès majeur"],
    ["Cinq niveaux", "Prix négocié plus haut"],
    "Santé publique",
    "II important, III modéré, IV mineur.",
    ("HAS · Commission de la transparence : SMR et ASMR", "https://www.has-sante.fr"), saisie=unique("+Progrès majeur", "Absence de progrès", "Service rendu insuffisant", "Retrait du marché")))
C(Carte("v70-326-08", "326-04", "sante-publique", "Prescription", "unique", 7,
    "Pharmacien : combien de temps conserver le registre des stupéfiants ?",
    ["10 ans"],
    ["Entrées et sorties notées", "Inventaire mensuel"],
    "Durée",
    "Copie d’ordonnance : 3 ans.",
    ("Code de la santé publique, art. L. 5121-12-1 (prescription hors AMM) et L. 5125-23 (substitution)", "https://www.legifrance.gouv.fr"), saisie=unique("+10 ans", "6 mois", "1 an", "50 ans")))
C(Carte("v70-326-09", "326-07", "medicaments", "Bénéfice-risque", "unique", 7,
    "Patient de 85 ans, 45 kg, créatinine « normale » : que calculer avant de prescrire ?",
    ["Débit de filtration"],
    ["Masse musculaire faible", "Cockcroft"],
    "Traitement",
    "Créatinine trompeuse.",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+Débit de filtration", "Surface de brûlure", "Indice de Quételet", "Bilan calcique")))
C(Carte("v71-326-01", "326-01", "sante-publique", "AMM européenne", "unique", 6,
    "AMM par procédure centralisée européenne : quelle institution évalue le dossier ?",
    ["EMA"],
    ["Siège à Amsterdam", "Avis avant la décision de la Commission"],
    "Institution",
    "L’Agence européenne des médicaments (EMA) évalue, la Commission européenne décide. Procédure obligatoire pour les biotechnologies, les anticancéreux et les maladies rares. L’ANSM délivre les AMM nationales.",
    ("Code de la santé publique, art. L. 5121-12-1 (prescription hors AMM) et L. 5125-23 (substitution)", "https://www.legifrance.gouv.fr"), saisie=unique("+EMA", "HAS", "OMS", "Santé publique France")))
C(Carte("v71-326-02", "326-01", "sante-publique", "Accès précoce", "unique", 8,
    "Médicament présumé innovant, avant son AMM : qui décide de l’accès précoce ?",
    ["Haute Autorité de santé"],
    ["Avis de l’ANSM", "Maladie grave, sans alternative"],
    "Instance",
    "Depuis juillet 2021, la HAS décide de l’accès précoce ; l’ANSM décide de l’accès compassionnel.",
    ("Service public, 2024", "https://sante.gouv.fr/"), saisie=unique("+Haute Autorité de santé", "Ministère de la Recherche", "Comité de protection des personnes", "Ordre des médecins")))
C(Carte("v71-326-03", "326-01", "sante-publique", "Accès compassionnel", "unique", 8,
    "Accès compassionnel à un médicament hors AMM : qui l’autorise ?",
    ["ANSM"],
    ["Maladie grave ou rare", "Aucun autre traitement approprié"],
    "Instance",
    "L’accès compassionnel vise un médicament non destiné à obtenir une AMM dans l’indication. L’accès précoce relève, lui, de la HAS.",
    ("Code de la santé publique, art. L. 5121-12-1 (prescription hors AMM) et L. 5125-23 (substitution)", "https://www.legifrance.gouv.fr"), saisie=unique("+ANSM", "Haute Autorité de santé", "Commission de la transparence", "Agence régionale de santé")))
C(Carte("v71-326-04", "326-02", "seuils", "Bioéquivalence", "unique", 8,
    "Médicament générique : entre quelles bornes doit rester le rapport des aires sous la courbe ?",
    ["80 à 125 %"],
    ["Intervalle de confiance à 90 %", "Référence comparée"],
    "Bornes",
    "L’intervalle de confiance du rapport des ASC et des Cmax doit être compris entre 80 et 125 %. Il est resserré pour les marges thérapeutiques étroites.",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+80 à 125 %", "50 à 150 %", "99 à 101 %", "60 à 110 %")))
C(Carte("v71-326-05", "326-04", "seuils", "Ordonnance de morphine", "unique", 8,
    "Stupéfiants : sous quel délai présenter l’ordonnance pour recevoir la totalité du traitement ?",
    ["3 jours"],
    ["Ordonnance sécurisée", "Délivrance limitée au-delà"],
    "Délai",
    "Passé ce délai, le pharmacien ne délivre que la durée restant à couvrir. La prescription est limitée à 28 jours.",
    ("Code de la santé publique, art. L. 5121-12-1 (prescription hors AMM) et L. 5125-23 (substitution)", "https://www.legifrance.gouv.fr"), saisie=unique("+3 jours", "24 heures", "10 jours", "28 jours")))
C(Carte("v71-326-06", "326-02", "medicaments", "Copie d’un vivant", "unique", 4,
    "De quelle famille de médicaments l’insuline biosimilaire est-elle la copie ?",
    ["Biologique"],
    ["Insuline, anti-TNF", "Produit par des cellules"],
    "Type",
    "La molécule n’est pas strictement identique, d’où le mot « similaire ».",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+Biologique", "Homéopathique", "Chimique", "Radioactif")))
C(Carte("v71-326-07", "326-02", "medicaments", "Même taux dans le sang", "unique", 4,
    "Quelle qualité du générique est vérifiée chez des volontaires sains ?",
    ["Bioéquivalence"],
    ["Même vitesse et même quantité", "Principe actif"],
    "Qualité",
    "Les excipients peuvent changer.",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+Bioéquivalence", "Couleur identique", "Goût", "Efficacité supérieure")))
C(Carte("v71-326-08", "326-02", "medicaments", "Mention sur l’ordonnance", "unique", 4,
    "Quels mots empêchent le pharmacien de donner un générique ?",
    ["Non substituable"],
    ["Motif médical obligatoire", "Écrits pour chaque ligne"],
    "Mots",
    "Trois motifs admis : marge étroite, enfant, excipient à effet notoire.",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+Non substituable", "À renouveler", "Hors AMM", "Urgent")))
C(Carte("v71-326-09", "326-02", "medicaments", "Marge étroite", "unique", 6,
    "Quelle propriété des antiépileptiques fait garder la même marque ?",
    ["Marge thérapeutique étroite"],
    ["Risque de crise", "Dosages sanguins"],
    "Propriété",
    "Lévothyroxine et immunosuppresseurs partagent ce souci.",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+Marge thérapeutique étroite", "Prix bas", "Goût amer", "Demi-vie courte")))
C(Carte("v71-326-10", "326-07", "biologie", "La créatinine ment", "unique", 1,
    "Quelle estimation adapte la dose d’un anticoagulant oral chez un aîné maigre ?",
    ["Débit de filtration"],
    ["Cockcroft ou CKD-EPI", "Masse musculaire faible"],
    "Calcul",
    "La fonte musculaire masque sa baisse.",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+Débit de filtration", "Fraction d’éjection", "Taux de prothrombine", "Indice de masse corporelle")))
C(Carte("v71-326-11", "326-02", "sante-publique", "Pas une copie exacte", "unique", 2,
    "Dossier d’un médicament biosimilaire : que prouve la comparaison avec le produit d’origine ?",
    ["Similarité"],
    ["Qualité, sécurité, efficacité", "Pas un générique"],
    "Résultat",
    "Un produit vivant ne peut être copié à l’identique, à la différence d’un générique.",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+Similarité", "Supériorité", "Identité moléculaire stricte", "Innocuité absolue")))
C(Carte("v71-326-12", "326-01", "medicaments", "Un papier infalsifiable", "unique", 1,
    "Rédiger une prescription de Skénan : sur quel support ?",
    ["Ordonnance sécurisée"],
    ["Papier filigrané", "Dose en toutes lettres"],
    "Support",
    "La durée maximale est de 28 jours pour les formes orales.",
    ("Code de la santé publique, art. L. 5121-12-1 (prescription hors AMM) et L. 5125-23 (substitution)", "https://www.legifrance.gouv.fr"), saisie=unique("+Ordonnance sécurisée", "Ordonnance bizone", "Papier libre", "Bulletin de situation")))
C(Carte("v71-326-13", "326-01", "medicaments", "Haut ou bas de la page", "unique", 1,
    "Ordonnance en deux parties : quels malades concerne-t-elle ?",
    ["Affection de longue durée"],
    ["Haut : pris en charge à 100 %", "Bas : taux habituel"],
    "Patients",
    "Le traitement du rhume d’un diabétique va dans la partie basse.",
    ("Code de la santé publique, art. L. 5121-12-1 (prescription hors AMM) et L. 5125-23 (substitution)", "https://www.legifrance.gouv.fr"), saisie=unique("+Affection de longue durée", "Accident du travail", "Grossesse normale", "Voyage à l’étranger")))
C(Carte("v71-326-14", "326-01", "sante-publique", "Avant le feu vert", "unique", 3,
    "Maladie grave, pas d’alternative, avis de l’ANSM : quelle institution ?",
    ["Haute Autorité de santé"],
    ["Maladie grave, pas d’alternative", "Avis de l’ANSM"],
    "Institution",
    "L’ANSM juge la présomption d’efficacité et de sécurité.",
    ("Code de la santé publique, art. L. 5121-12-1 (prescription hors AMM) et L. 5125-23 (substitution)", "https://www.legifrance.gouv.fr"), saisie=unique("+Haute Autorité de santé", "Assurance maladie", "Ordre des médecins", "Ministère du Travail")))
C(Carte("v71-326-15", "326-01", "sante-publique", "Un médicament pour un seul malade", "unique", 3,
    "Accès compassionnel : quelle agence répond au prescripteur ?",
    ["ANSM"],
    ["Médicament sans demande d’AMM", "À titre nominatif"],
    "Agence",
    "On parlait autrefois d’ATU nominative.",
    ("Code de la santé publique, art. L. 5121-12-1 (prescription hors AMM) et L. 5125-23 (substitution)", "https://www.legifrance.gouv.fr"), saisie=unique("+ANSM", "HAS", "ONIAM", "ARS")))
C(Carte("v71-326-16", "326-01", "medicaments", "Sortir du cadre", "unique", 2,
    "Prescrire hors AMM : quelles deux conditions réunir ?",
    ["Absence d’alternative et données"],
    ["Science à jour", "Patient informé"],
    "Conditions",
    "L’Assurance maladie ne rembourse pas toujours ces prescriptions.",
    ("Code de la santé publique, art. L. 5121-12-1 (prescription hors AMM) et L. 5125-23 (substitution)", "https://www.legifrance.gouv.fr"), saisie=unique("+Absence d’alternative et données", "Accord du maire et du pharmacien", "Urgence et gratuité", "Âge et sexe adaptés")))
C(Carte("v71-326-17", "326-01", "medicaments", "Une mention sur l’ordonnance", "unique", 2,
    "Prescription en dehors de l’autorisation : quelles obligations écrites et orales ?",
    ["Motiver dans le dossier, informer"],
    ["« Prescription hors AMM »", "Non remboursé parfois"],
    "Obligation",
    "La responsabilité du prescripteur est pleinement engagée.",
    ("Code de la santé publique, art. L. 5121-12-1 (prescription hors AMM) et L. 5125-23 (substitution)", "https://www.legifrance.gouv.fr"), saisie=unique("+Motiver dans le dossier, informer", "Déclarer à la police, archiver", "Prévenir l’employeur, signer", "Payer le surcoût, avertir")))
C(Carte("v71-326-18", "326-05", "methodologie", "Le rapport des deux", "unique", 7,
    "NNH 200 et NNT 20 : combien de patients aidés pour un patient lésé ?",
    ["10"],
    ["Rapport bénéfice-risque", "Division"],
    "Nombre",
    "On divise le NNH par le NNT.",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+10", "2", "40", "220")))
C(Carte("v71-326-19", "326-05", "methodologie", "Deux plateaux d’une balance", "unique", 6,
    "Balance d’un médicament : que soustrait-on pour juger son intérêt réel ?",
    ["Bénéfice moins les risques"],
    ["NNT", "NNH"],
    "Calcul",
    "Il dépend du risque de base du patient.",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+Bénéfice moins les risques", "Prix moins le remboursement", "Dose moins l’élimination", "Placebo moins la guérison")))
C(Carte("v71-326-20", "326-05", "methodologie", "Compter les évités", "unique", 6,
    "200 patients traités, NNT à 40 : combien d’événements évités ?",
    ["5"],
    ["Division", "Durée de l’essai"],
    "Nombre",
    "Il faut toujours citer la durée avec le NNT.",
    ("Collège national de pharmacologie médicale · Référentiel, item 326 Cadre réglementaire de la prescription", "https://pharmacomedicale.org"), saisie=unique("+5", "20", "40", "160")))
C(Carte("v71-326-21", "326-04", "seuils", "Avant que la boîte se vide", "unique", 8,
    "Morphine : passé quel délai le pharmacien déduit-il les jours écoulés ?",
    ["3 jours"],
    ["Ordonnance sécurisée", "Quantité restante"],
    "Délai",
    "Il ne délivre alors que la durée restant à courir.",
    ("Code de la santé publique, art. L. 5121-12-1 (prescription hors AMM) et L. 5125-23 (substitution)", "https://www.legifrance.gouv.fr"), saisie=unique("+3 jours", "1 jour", "10 jours", "28 jours")))
