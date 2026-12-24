"""Item 46 · Médecine génomique."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNEG = ("Collège national des enseignants et praticiens de génétique médicale · Référentiel, item 46 Médecine génomique", "https://www.sfgm.fr")
PFMG = ("Plan France médecine génomique 2025", "https://pfmg2025.aviesan.fr")

LOT = Lot(items=[46], theme={46: "prevention"}, icone={46: "family"}, etiquette={46: "Médecine génomique"})
C = LOT.cartes.append

C(Carte("geno-definition", "46-01", "methodologie", "Définition de la médecine génomique", "single", 2,
    "Définition de la médecine génomique ?",
    ["Utiliser le génome pour le soin"],
    ["Séquençage", "Personnalisée"],
    "ADN entier",
    "La médecine génomique utilise l’information issue de l’analyse du génome d’un individu (constitutionnel) ou d’une tumeur (somatique) pour le diagnostic, le pronostic, la prévention et le choix des traitements (médecine de précision : pharmacogénétique, thérapies ciblées). Elle repose sur le séquençage à haut débit. En France, le plan France médecine génomique 2025 a créé des plateformes de séquençage du génome pour les maladies rares et les cancers.",
    PFMG, saisie=unique("+Utiliser le génome pour le soin", "Étudier les gènes de l’animal", "Thérapie génique", "Dépistage néonatal biochimique")))
C(Carte("geno-diagnostic", "46-02", "methodologie", "Diagnostic d’une maladie génétique", "order", 2,
    "Ordonnez la démarche diagnostique d’une maladie génétique.",
    ["Consultation de génétique et arbre généalogique"],
    ["Conseil génétique", "Consentement"],
    "Démarche",
    "Démarche : consultation de génétique (histoire personnelle et familiale, arbre généalogique sur au moins trois générations, consanguinité, examen clinique dysmorphologique), hypothèse diagnostique et mode de transmission, information et consentement écrit, prélèvement et test génétique adapté (caryotype, ACPA, panel de gènes, exome ou génome), interprétation des variants (classification de pathogénicité), rendu du résultat lors d’une consultation, conseil génétique et information de la parentèle.",
    CNEG, saisie=ordre("Consultation et arbre généalogique", "Information et consentement écrit", "Test génétique adapté", "Rendu du résultat en consultation", "Conseil génétique et information de la parentèle")))
C(Carte("geno-prescription", "46-03", "methodologie", "Conditions de prescription d’un test génétique", "truefalse", 1,
    "Vrai ou faux sur la prescription d’un test génétique constitutionnel ?",
    ["Consentement écrit du patient"],
    ["Parentèle", "Mineur"],
    "Encadrement",
    "Test génétique constitutionnel (Code de la santé publique) : consultation médicale individuelle préalable, information sur la portée du test, consentement écrit, rendu du résultat par le prescripteur lors d’une consultation, droit de ne pas savoir, obligation d’informer la parentèle en cas d’anomalie grave pour laquelle des mesures de prévention ou de soins existent (directement ou par le médecin). Test présymptomatique (maladie à début tardif) : uniquement dans une équipe pluridisciplinaire déclarée, pas chez le mineur sauf bénéfice médical direct. Indications : diagnostic, présymptomatique, prédisposition (BRCA, Lynch), conducteur, prénatal, pharmacogénétique.",
    CNEG, saisie=vrai_faux("V Le consentement écrit est obligatoire | Un consentement oral suffit", "V La parentèle doit être informée d’une anomalie grave | La parentèle n’a pas à être informée", "F Un test présymptomatique se fait librement chez l’enfant | Un test présymptomatique est en principe différé chez l’enfant", "F Le résultat peut être envoyé par courrier sans consultation | Le résultat est rendu lors d’une consultation")))
C(Carte("geno-sequencage", "46-04", "biologie", "Séquençage haut débit et limites", "truefalse", 3,
    "Vrai ou faux sur le séquençage à haut débit ?",
    ["Découvertes incidentes possibles"],
    ["Variant de signification inconnue", "Panel"],
    "Limites",
    "Stratégies de séquençage à haut débit : panel de gènes ciblés (selon le phénotype), exome (régions codantes, environ 1 à 2 % du génome), génome entier (variants codants, non codants, structuraux). Limites : variants de signification inconnue (difficiles à interpréter, ne doivent pas guider la prise en charge), découvertes incidentes ou secondaires (prédisposition sans rapport avec l’indication, à encadrer dans le consentement), mosaïques et certains types de variants mal détectés (expansions de répétitions, comme le syndrome de l’X fragile), absence de diagnostic dans une partie des cas, coût, délai, enjeux éthiques et de stockage des données.",
    PFMG, saisie=vrai_faux("V Un variant de signification inconnue ne guide pas la prise en charge | Un variant de signification inconnue guide la prise en charge", "V Des découvertes incidentes sont possibles | Une découverte incidente n’est pas possible", "F L’exome détecte bien les expansions de triplets | L’exome détecte mal les expansions de triplets", "F Le séquençage trouve toujours la cause | Le séquençage ne trouve pas toujours la cause")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "geno-definition": "edn-046-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("geno-w-diag", "46-02", "biologie", "Diagnostic d’une maladie génétique", "single", 6,
    "Analyse génétique constitutionnelle chez un patient : préalable légal ?",
    ["Consentement écrit"],
    ["Loi de bioéthique", "Information", "Signature"],
    "Accord du patient",
    "Examen des caractéristiques génétiques : consentement écrit après information (conseil génétique), prescription encadrée, rendu par le prescripteur ; information de la parentèle si anomalie grave avec prévention possible.",
    CNEG, saisie=unique("+Consentement écrit", "Accord de l’employeur", "Avis du juge", "Autorisation préalable de l’assureur")))
C(Carte("geno-w-def", "46-01", "methodologie", "Médecine génomique", "single", 6,
    "Analyse de l’ensemble des régions codantes du génome : nom ?",
    ["Séquençage de l’exome"],
    ["Codant", "NGS", "≈ 1-2 % du génome"],
    "Régions traduites",
    "Médecine génomique : utiliser l’information génomique (exome, génome entier par séquençage haut débit) pour le diagnostic et le traitement. Plan France Médecine Génomique 2025 : plateformes de séquençage.",
    PFMG, saisie=unique("+Séquençage de l’exome", "Caryotype standard", "Test FISH", "Puce à ADN")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("geno-q-dg1", "046-02", "methodologie", "Information de la parentèle", "single", 5,
    "Anomalie génétique grave avec prévention possible : obligation du patient ?",
    ["Informer sa parentèle"],
    ["Apparentés", "Famille", "Prévention"],
    "Obligation",
    "Démarche : consultation de génétique, arbre généalogique, examen clinique dysmorphologique, choix du test (caryotype, ACPA, panel, exome, génome) ; examen des caractéristiques génétiques après information et consentement écrit ; information de la parentèle si anomalie grave avec prévention possible.",
    PFMG, saisie=unique("+Informer sa parentèle", "Employeur", "Informer son assureur", "Déclarer à l’ARS")))
C(Carte("geno-q-dg2", "046-02", "biologie", "ACPA", "single", 6,
    "Déficience intellectuelle avec dysmorphie : test génétique de première intention ?",
    ["ACPA"],
    ["Puce", "Micro-remaniement", "CNV"],
    "Test",
    "L’analyse chromosomique sur puce à ADN (ACPA) est le test de première intention dans la déficience intellectuelle et les malformations, plus résolutive que le caryotype ; l’exome ou le génome sont prescrits ensuite (PFMG 2025).",
    PFMG, saisie=unique("+ACPA", "Caryotype sanguin standard", "Dosage des acides organiques", "Biopsie musculaire")))
C(Carte("geno-q-dg3", "046-02", "signes", "Arbre généalogique", "single", 4,
    "Consultation de génétique : premier outil de l’enquête familiale ?",
    ["Arbre généalogique"],
    ["Trois générations", "Hérédité", "Pedigree"],
    "Outil",
    "L’arbre généalogique sur au moins trois générations précise le mode de transmission et oriente les analyses.",
    CNEG, saisie=unique("+Arbre généalogique", "Caryotype de la mère", "Séquençage de génome d’emblée", "Dosage enzymatique")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("geno-d-def1", "046-01", "methodologie", "Somatique ou constitutionnel", "single", 4,
    "Analyse de l’ADN tumoral pour choisir une thérapie ciblée : génétique ?",
    ["Somatique"],
    ["Tumeur", "Médecine de précision"],
    "Origine de l’ADN",
    "Médecine génomique : utiliser le génome pour le soin. Génétique constitutionnelle (maladies rares, prédisposition) ou somatique (ADN tumoral pour orienter les thérapies ciblées, médecine de précision). Le plan France médecine génomique 2025 a créé des plateformes de séquençage haut débit du génome.",
    CNEG, saisie=unique("+Somatique", "Constitutionnelle", "Mitochondriale", "Épigénétique")))
C(Carte("geno-d-def2", "046-01", "sante-publique", "Plan France médecine génomique", "single", 5,
    "Plan France médecine génomique 2025 : apport principal ?",
    ["Séquençage du génome entier"],
    ["Plateformes", "Maladies rares"],
    "Haut débit",
    "Le plan France médecine génomique 2025 a créé des plateformes de séquençage haut débit du génome entier, d’abord pour les maladies rares et les cancers.",
    PFMG, saisie=unique("+Séquençage du génome entier", "Dépistage néonatal du VIH", "Fichier national des donneurs", "Biobanque de sérums")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("geno-a-tst1", "046-03", "sante-publique", "Prescription d’un test génétique", "truefalse", 3,
    "Analyse génétique constitutionnelle : cadre légal, vrai ou faux ?",
    ["Évaluer"],
    ["Consentement", "Mineur"],
    "Encadrement",
    "Le Code de la santé publique impose une consultation médicale individuelle préalable et un consentement écrit. Le test présymptomatique d’une maladie à début tardif se fait dans une équipe pluridisciplinaire déclarée ; il n’est pas réalisé chez le mineur sauf bénéfice médical direct. Le patient a le droit de ne pas savoir.",
    CNEG, saisie=vrai_faux("V Droit de ne pas savoir | Obligation de connaître le résultat", "V Mineur testé si bénéfice direct | Mineur testé pour une maladie tardive", "V Consultation individuelle préalable | Prescription sans consultation")))
C(Carte("geno-a-seq1", "046-04", "biologie", "Séquençage haut débit", "match", 3,
    "Stratégie de séquençage et cible : appariez.",
    ["Appariement"],
    ["NGS", "ADN"],
    "Stratégies",
    "Panel : gènes ciblés liés à l’indication. Exome : régions codantes (environ 1 à 2 % du génome). Génome entier : l’ensemble de l’ADN. Limites : variants de signification inconnue, découvertes incidentes (prédisposition sans rapport avec l’indication), absence de diagnostic dans une partie des cas.",
    PFMG, saisie=appariement(("Panel", "Gènes ciblés"), ("Exome", "Régions codantes"), ("Génome", "Ensemble de l’ADN"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("geno-c-dia1", "046-02", "biologie", "Puce à ADN en première intention", "unique", 3,
    "Déficience intellectuelle inexpliquée : test génétique de première intention ?",
    ["Puce à ADN"],
    ["Génome", "Chromosomes"],
    "Stratégie",
    "L’analyse chromosomique sur puce à ADN est le test de première intention dans la déficience intellectuelle ; l’exome ou le génome sont prescrits ensuite (plateformes PFMG).",
    CNEG, saisie=unique("+Puce à ADN", "Caryotype standard", "Séquençage d’un gène unique", "Dosage enzymatique")))
C(Carte("geno-c-dia2", "046-02", "biologie", "Diagnostic d’une maladie génétique", "order", 3,
    "Suspicion de maladie génétique : démarche ?",
    ["Arbre généalogique et examen clinique", "Information et consentement écrit", "Analyse génétique ciblée ou puce", "Exome ou génome"],
    ["Génétique", "Démarche"],
    "Étapes",
    "Arbre généalogique sur au moins trois générations (mode de transmission), examen clinique dysmorphologique, information et consentement écrit avant l’examen des caractéristiques génétiques, puis analyse ciblée ou puce à ADN, enfin exome ou génome.",
    CNEG, saisie=ordre("Arbre généalogique et examen clinique", "Information et consentement écrit", "Analyse génétique ciblée ou puce", "Exome ou génome")))
C(Carte("geno-c-dia3", "046-02", "seuils", "Arbre généalogique", "unique", 2,
    "Arbre généalogique : nombre minimal de générations ?",
    ["Trois"],
    ["Famille", "Transmission"],
    "Repère",
    "L’arbre généalogique sur au moins trois générations précise le mode de transmission.",
    CNEG, saisie=unique("+Trois", "Une", "Deux", "Six")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("geno-u2-def1", "046-01", "methodologie", "Médecine génomique", "multiple", 2,
    "Applications de la médecine génomique ?",
    ["Diagnostic des maladies rares", "Analyse de l’ADN tumoral", "Choix de thérapies ciblées", "Prédiction de la réponse aux médicaments"],
    ["Séquençage", "Précision"],
    "Plan 2025",
    "La médecine génomique utilise l’analyse du génome (séquençage) pour le diagnostic, le pronostic et le choix des traitements : génétique constitutionnelle d’abord pour les maladies rares, génétique somatique (ADN tumoral) pour orienter les thérapies ciblées, pharmacogénétique. Elle s’inscrit dans la médecine de précision (Plan France Médecine Génomique 2025).",
    PFMG, saisie=multiple("+Diagnostic des maladies rares", "+Analyse de l’ADN tumoral", "+Choix de thérapies ciblées", "+Prédiction de la réponse aux médicaments", "Mesure de la charge virale", "Mesure de la glycémie")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("geno-b3-ngs1", "046-02", "biologie", "Diagnostic génétique : panel et interprétation", "order", 2,
    "Maladie génétique suspectée : ordonnez la démarche.",
    ["Ordre"],
    ["Génétique", "Famille"],
    "Démarche",
    "Démarche : histoire personnelle et familiale (arbre sur trois générations), examen clinique, hypothèse diagnostique, consentement écrit, analyse ciblée (panel de gènes, puce ACPA), l’exome ou le génome sont prescrits ensuite si besoin ; interprétation des variants (classification de pathogénicité) et rendu en consultation.",
    PFMG, saisie=ordre("Arbre généalogique et examen", "Hypothèse diagnostique", "Consentement écrit", "Panel de gènes", "Interprétation des variants")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("geno-c3-def1", "046-01", "sante-publique", "Médecine génomique : applications", "multiple", 2,
    "Médecine génomique : applications ?",
    ["Pharmacogénétique", "Thérapies ciblées en oncologie", "Diagnostic des maladies rares"],
    ["Génome", "Soins"],
    "Applications",
    "Médecine génomique : utiliser le génome pour le soin (diagnostic, prévention, traitement) ; génétique constitutionnelle d’abord pour les maladies rares, génétique somatique en oncologie (thérapie ciblée), pharmacogénétique, prévention ; Plan France Médecine Génomique 2025 (séquençage du génome entier) ; elle s’inscrit dans la médecine de précision.",
    PFMG, saisie=multiple("+Pharmacogénétique", "+Thérapies ciblées en oncologie", "+Diagnostic des maladies rares", "Dépistage néonatal de la surdité", "Diagnostic de l’entorse")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("geno-h3-diag1", "046-02", "methodologie", "Maladie génétique : démarche", "truefalse", 3,
    "Diagnostic d’une maladie génétique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gène", "Famille"],
    "Démarche",
    "Maladie génétique : histoire personnelle et arbre généalogique sur au moins trois générations ; l’analyse chromosomique sur puce à ADN (ACPA) est le test de première intention dans la déficience intellectuelle, plus résolutive que le caryotype ; exome ou génome prescrits ensuite si besoin (PFMG 2025) ; prescription encadrée ; classification de pathogénicité des variants.",
    CNEG, saisie=vrai_faux("V Arbre sur au moins trois générations | Arbre limité aux parents", "V Puce à ADN en première intention | Caryotype en première intention", "F Exome en première intention | Exome prescrit ensuite si besoin")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("geno-j3-def1", "046-01", "mecanismes", "Médecine génomique : définition", "truefalse", 2,
    "Médecine génomique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Génome", "Patient"],
    "Génomique",
    "La médecine génomique utilise l’information issue de l’analyse du génome d’un individu pour le diagnostic, le pronostic, la prévention, le traitement ; elle s’inscrit dans la médecine de précision ; le plan France médecine génomique 2025 a créé des plateformes de séquençage haut débit du génome entier, en génétique constitutionnelle d’abord pour les maladies rares et en oncologie.",
    PFMG, saisie=vrai_faux("V Analyse du génome d’un individu | Analyse des antécédents familiaux", "V Plateformes de séquençage du génome entier | Plateformes de caryotype standard", "F Sans place en oncologie | Utile aussi en oncologie")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-046-01", "046-04", "mecanismes", "Génétique", "unique", 7,
    "Compte rendu génétique, variant de classe 3 : comment le lire ?",
    ["Signification inconnue"],
    ["Classes 1 à 5", "Réévaluer"],
    "Mécanisme",
    "Ne pas s’en servir pour décider.",
    ("Plan France médecine génomique 2025", "https://pfmg2025.aviesan.fr"), saisie=unique("+Signification inconnue", "Pathogène certain", "Bénin certain", "Erreur de laboratoire")))
C(Carte("v70-046-02", "046-04", "mecanismes", "Génétique", "unique", 7,
    "Que ne détecte pas bien l’exome ?",
    ["Expansions de triplets"],
    ["Huntington, X fragile", "Introns profonds aussi"],
    "Mécanisme",
    "PCR dédiée.",
    ("Plan France médecine génomique 2025", "https://pfmg2025.aviesan.fr"), saisie=unique("+Expansions de triplets", "Substitutions", "Petites insertions", "Mutations faux-sens")))
C(Carte("v71-046-01", "046-03", "mecanismes", "Carbamazépine et HLA", "unique", 8,
    "Carbamazépine chez un patient d’origine chinoise ou thaïlandaise : quel allèle rechercher ?",
    ["HLA-B*15:02"],
    ["Risque de Lyell", "Avant la première prise"],
    "Allèle",
    "Les porteurs ont un risque très augmenté de syndrome de Stevens-Johnson ou de Lyell sous carbamazépine.",
    ("Collège national des enseignants et praticiens de génétique médicale · Référentiel, item 46 Médecine génomique", "https://www.sfgm.fr"), saisie=unique("+HLA-B*15:02", "HLA-B27", "HLA-DQ2", "HLA-DR4")))
C(Carte("v71-046-02", "046-03", "mecanismes", "Irinotécan", "unique", 8,
    "Irinotécan : quel gène expose à une toxicité sévère en cas de variant homozygote ?",
    ["UGT1A1"],
    ["Neutropénie et diarrhée", "Maladie de Gilbert"],
    "Gène",
    "UGT1A1 inactive le métabolite actif SN-38 par glucuronoconjugaison. Le même gène est en cause dans la maladie de Gilbert.",
    ("Collège national des enseignants et praticiens de génétique médicale · Référentiel, item 46 Médecine génomique", "https://www.sfgm.fr"), saisie=unique("+UGT1A1", "DPYD", "TPMT", "BRCA2")))
C(Carte("v71-046-03", "046-03", "biologie", "Avant le premier comprimé", "unique", 7,
    "Syndrome de Lyell sous carbamazépine en Asie du Sud-Est : quel marqueur génétique ?",
    ["HLA-B*15:02"],
    ["Han", "Prévention"],
    "Marqueur",
    "En Europe, HLA-A*31:01 expose aussi à ce risque.",
    ("Collège national des enseignants et praticiens de génétique médicale · Référentiel, item 46 Médecine génomique", "https://www.sfgm.fr"), saisie=unique("+HLA-B*15:02", "HLA-B27", "HLA-DQ2", "HLA-DR4")))
C(Carte("v71-046-04", "046-03", "biologie", "Une diarrhée évitable", "unique", 7,
    "Glucuronidation défaillante du SN-38 : quel gène en cause ?",
    ["UGT1A1"],
    ["Irinotécan", "Gilbert"],
    "Gène",
    "Le variant *28 homozygote augmente neutropénies et diarrhées.",
    ("Collège national des enseignants et praticiens de génétique médicale · Référentiel, item 46 Médecine génomique", "https://www.sfgm.fr"), saisie=unique("+UGT1A1", "DPYD", "TPMT", "CYP2D6")))
C(Carte("v71-046-05", "046-04", "methodologie", "Un mot du laboratoire", "unique", 7,
    "Variation rendue « VUS » par le laboratoire : quel statut a-t-elle ?",
    ["Signification inconnue"],
    ["Ni rassurer ni opérer", "À réévaluer"],
    "Statut",
    "Elle ne change pas la prise en charge à elle seule.",
    ("Plan France médecine génomique 2025", "https://pfmg2025.aviesan.fr"), saisie=unique("+Signification inconnue", "Pathogénicité certaine", "Bénignité établie", "Pénétrance complète")))
C(Carte("v71-046-06", "046-02", "biologie", "Des morceaux en trop ou en moins", "unique", 6,
    "Retard de développement et dysmorphie : quel examen détecte les microremaniements du génome ?",
    ["L’ACPA"],
    ["Puce à ADN", "Microdélétions, microduplications"],
    "Examen",
    "Elle ne voit pas les translocations équilibrées.",
    ("Collège national des enseignants et praticiens de génétique médicale · Référentiel, item 46 Médecine génomique", "https://www.sfgm.fr"), saisie=unique("+L’ACPA", "Le caryotype foliaire", "Le test de Guthrie", "L’électrophorèse")))
C(Carte("v71-046-07", "046-01", "mecanismes", "Lire tous les exons", "unique", 6,
    "Séquençage de l’exome : quelle fraction du génome analyse-t-il ?",
    ["Les régions codantes"],
    ["Environ 1 à 2 % de l’ADN", "Séquençage haut débit"],
    "Cible",
    "Le génome entier inclut en plus les zones non codantes.",
    ("Plan France médecine génomique 2025", "https://pfmg2025.aviesan.fr"), saisie=unique("+Les régions codantes", "Les introns seuls", "Les télomères", "L’ADN mitochondrial seul")))
