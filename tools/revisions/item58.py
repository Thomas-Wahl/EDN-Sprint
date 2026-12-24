"""Item 58 · Sexualité normale et ses troubles."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNUP = ("Collège national des universitaires de psychiatrie · Référentiel, item 58 Sexualité normale et ses troubles", "https://www.asso-aesp.fr")
CFU = ("Collège français des urologues · Troubles de la sexualité masculine", "https://www.urofrance.org")

LOT = Lot(items=[58], theme={58: "psy"}, icone={58: "family"}, etiquette={58: "Sexualité et ses troubles"})
C = LOT.cartes.append

C(Carte("sexn-definitions", "58-01", "methodologie", "Genre, sexualité et société", "match", 2,
    "Genre et orientation : associez chaque notion à sa définition.",
    ["Identité de genre → genre ressenti"],
    ["Orientation", "Sexe assigné"],
    "Distinguer",
    "Sexe assigné à la naissance (selon les caractères biologiques), identité de genre (sentiment intime d’être homme, femme, les deux ou aucun), expression de genre (manière de se présenter), orientation sexuelle (attirance pour des personnes de même sexe, de l’autre sexe ou des deux). Les enjeux de reconnaissance et de médicalisation ont évolué : l’homosexualité a été retirée des classifications des maladies mentales (DSM en 1973, CIM en 1990), la transidentité a été retirée des troubles mentaux dans la CIM-11 (incongruence de genre, chapitre de la santé sexuelle).",
    CNUP, saisie=appariement(("Identité de genre", "Genre ressenti par la personne"), ("Orientation sexuelle", "Attirance pour autrui"), ("Sexe assigné", "Caractères biologiques à la naissance"))))
C(Carte("sexn-phases", "58-02", "mecanismes", "Phases du rapport sexuel", "order", 1,
    "Ordonnez les quatre phases de la réponse sexuelle (Masters et Johnson).",
    ["Excitation"],
    ["Plateau", "Résolution"],
    "Quatre phases",
    "Réponse sexuelle (Masters et Johnson) : excitation (érection, lubrification vaginale, vasocongestion), plateau (maintien et intensification de l’excitation), orgasme (contractions rythmiques, éjaculation chez l’homme), résolution (retour à l’état initial, avec chez l’homme une période réfractaire). Kaplan a ajouté le désir en amont. Le modèle circulaire de Basson, chez la femme, intègre l’intimité et la réceptivité.",
    CNUP, saisie=ordre("Excitation", "Plateau", "Orgasme", "Résolution")))
C(Carte("sexn-dysfonctions", "58-03", "signes", "Dysfonctions sexuelles", "sort", 2,
    "Dysfonction sexuelle masculine ou féminine ?",
    ["Vaginisme : féminine"],
    ["Éjaculation", "Douleur"],
    "Sémiologie",
    "Dysfonctions masculines : trouble de l’érection, éjaculation prématurée (la plus fréquente), éjaculation retardée ou anéjaculation, baisse du désir. Dysfonctions féminines : trouble de l’intérêt et de l’excitation sexuels, trouble de l’orgasme (anorgasmie), douleurs génito-pelviennes et trouble de la pénétration (dyspareunie, vaginisme). Critères : persistance (environ 6 mois) et détresse significative.",
    CNUP, saisie=tri("Masculine", "Féminine", a=["Éjaculation prématurée", "Trouble de l’érection"], b=["Vaginisme", "Dyspareunie", "Anorgasmie"])))
C(Carte("sexn-interrogatoire", "58-04", "signes", "Interrogatoire sexologique", "multi", 3,
    "Éléments de l’interrogatoire devant un trouble de la sexualité ?",
    ["Ancienneté et mode d’installation"],
    ["Primaire", "Couple"],
    "Caractériser",
    "Interrogatoire : oser aborder la sexualité, dans un climat de confiance et de non-jugement. Caractériser le trouble (nature, ancienneté, primaire ou secondaire, permanent ou situationnel selon le partenaire ou les circonstances, mode d’installation), retentissement et détresse, attentes, contexte relationnel et conjugal, histoire sexuelle, antécédents médicaux et chirurgicaux, traitements, toxiques, troubles psychiatriques, traumatismes (violences sexuelles), facteurs de risque cardiovasculaire.",
    CNUP, saisie=multiple("+Ancienneté et mode d’installation", "+Caractère situationnel", "+Contexte relationnel", "+Traitements en cours", "Groupe sanguin", "Pointure")))
C(Carte("sexn-composantes", "58-05", "mecanismes", "Composantes de la sexualité", "multi", 2,
    "Quatre composantes impliquées dans la sexualité ?",
    ["Biologique"],
    ["Modèle global", "Couple"],
    "Plusieurs dimensions",
    "La sexualité implique quatre composantes en interaction : biologique (hormonale, vasculaire, neurologique), psychologique (désir, émotions, représentations, histoire personnelle), relationnelle (couple, communication, partenaire) et socioculturelle (normes, éducation, religion, culture). Un trouble sexuel est souvent multifactoriel et doit être abordé selon un modèle biopsychosocial.",
    CNUP, saisie=multiple("+Biologique", "+Psychologique", "+Relationnelle", "+Socioculturelle", "Génétique", "Climatique")))
C(Carte("sexn-organiques", "58-06", "etiologies", "Causes organiques des dysfonctions sexuelles", "multi", 1,
    "Causes organiques de dysfonctions sexuelles ?",
    ["Diabète"],
    ["Médicaments", "Hormones"],
    "Organiques",
    "Causes organiques : vasculaires (athérome, facteurs de risque cardiovasculaire), neurologiques (diabète avec neuropathie, sclérose en plaques, lésion médullaire, Parkinson, chirurgie pelvienne), endocriniennes (hypogonadisme, hyperprolactinémie, dysthyroïdie, ménopause avec atrophie vulvo-vaginale), médicamenteuses (antidépresseurs ISRS, antipsychotiques, bêtabloquants, thiazidiques, antiandrogènes, finastéride), toxiques (alcool, tabac, cannabis, opioïdes), gynécologiques (endométriose, infections, cicatrices), urologiques (Lapeyronie, prostatite).",
    CFU, saisie=multiple("+Diabète", "+Antidépresseurs ISRS", "+Hyperprolactinémie", "+Atrophie vulvo-vaginale de la ménopause", "Myopie", "Entorse de cheville")))
C(Carte("sexn-autres", "58-07", "etiologies", "Autres causes des dysfonctions sexuelles", "multi", 2,
    "Causes psychologiques et relationnelles de dysfonctions sexuelles ?",
    ["Anxiété de performance"],
    ["Humeur", "Histoire de vie"],
    "Psychogènes",
    "Autres causes : psychologiques (anxiété de performance, dépression, troubles anxieux, faible estime de soi, croyances, éducation rigide, antécédents de violences sexuelles), relationnelles (conflits conjugaux, défaut de communication, routine, dysfonction du partenaire), contextuelles (stress, fatigue, grossesse et post-partum, deuil). Elles s’associent souvent aux causes organiques (cercle vicieux de l’anxiété d’anticipation).",
    CNUP, saisie=multiple("+Anxiété de performance", "+Dépression", "+Conflit conjugal", "+Antécédent de violences sexuelles", "Hypercholestérolémie", "Myopie")))
C(Carte("sexn-pec", "58-08", "prises-en-charge", "Orientation de la prise en charge", "truefalse", 2,
    "Vrai ou faux sur la prise en charge d’un couple ayant des troubles sexuels ?",
    ["Impliquer le partenaire si possible"],
    ["Sexothérapie", "Causes organiques"],
    "Couple",
    "Prise en charge : écoute et information (éducation sexuelle, dédramatisation), recherche et traitement d’une cause organique ou iatrogène (adapter un traitement), traitement spécifique (inhibiteurs de la phosphodiestérase 5 pour l’érection, dapoxétine pour l’éjaculation prématurée, traitement local de l’atrophie vaginale), implication du partenaire et approche de couple, orientation vers une sexothérapie (thérapies cognitivo-comportementales, exercices de focalisation sensorielle) ou une thérapie de couple, prise en charge psychiatrique en cas de trouble associé.",
    CNUP, saisie=vrai_faux("V Le partenaire est impliqué si possible | Le partenaire est tenu à l’écart", "V Une cause iatrogène est recherchée | Une cause iatrogène n’est pas recherchée", "F Le traitement est exclusivement médicamenteux | Le traitement peut associer médicaments et sexothérapie", "F Une sexothérapie est inutile si une cause organique existe")))

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 15) ---
C(Carte("sexo-m-org1", "058-06", "etiologies", "Causes organiques des dysfonctions sexuelles", "multiple", 5,
    "Trouble de l’érection : quelles causes organiques rechercher ?",
    ["Facteurs de risque cardiovasculaire", "Diabète", "Sclérose en plaques", "Chirurgie pelvienne"],
    ["Vasculaire", "Neurologique"],
    "Causes",
    "Causes organiques : vasculaires (facteurs de risque cardiovasculaire), métaboliques (diabète), neurologiques (sclérose en plaques, lésion médullaire, neuropathie), hormonales (hypogonadisme, hyperprolactinémie), iatrogènes (chirurgie pelvienne, radiothérapie, médicaments).",
    CFU, saisie=multiple("+Facteurs de risque cardiovasculaire", "+Diabète", "+Sclérose en plaques", "+Chirurgie pelvienne", "Hypotension orthostatique isolée", "Myopie")))
C(Carte("sexo-m-org2", "058-06", "etiologies", "Dysfonction érectile et cœur", "single", 5,
    "Dysfonction érectile organique : marqueur de ?",
    ["Risque cardiovasculaire"],
    ["Endothélium", "Sentinelle"],
    "Marqueur",
    "La dysfonction érectile vasculaire est un marqueur sentinelle du risque cardiovasculaire : bilan des facteurs de risque.",
    CFU, saisie=unique("+Risque cardiovasculaire", "Cancer de la prostate", "Insuffisance hépatique", "Hyperthyroïdie")))
C(Carte("sexo-m-com1", "058-05", "mecanismes", "Composantes de la sexualité", "multiple", 5,
    "Sexualité : composantes ?",
    ["Biologique", "Psychologique", "Relationnelle", "Socioculturelle"],
    ["Modèle", "Interaction"],
    "Composantes",
    "La sexualité implique quatre composantes en interaction (biologique : hormonale, vasculaire, neurologique ; psychologique et histoire personnelle ; relationnelle ; socioculturelle) ; un trouble sexuel est souvent multifactoriel et doit être abordé selon un modèle biopsychosocial.",
    CNUP, saisie=multiple("+Biologique", "+Psychologique", "+Relationnelle", "+Socioculturelle", "Économique", "Juridique")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("sexn-o-dys1", "058-03", "seuils", "Dysfonctions sexuelles : critères", "unique", 4,
    "Dysfonction sexuelle (DSM-5) : durée minimale des symptômes ?",
    ["≈ 6 mois"],
    ["Détresse", "DSM-5"],
    "Critères",
    "Dysfonction sexuelle : symptômes présents ≈ 75-100 % des occasions, depuis au moins ≈ 6 mois, causant une détresse significative, non mieux expliqués par une autre cause (médicament, maladie, conflit de couple grave).",
    CNUP, saisie=unique("+≈ 6 mois", "≈ 2 semaines", "≈ 1 mois", "≈ 5 ans")))
C(Carte("sexn-o-dys2", "058-03", "maladies", "Types de dysfonctions sexuelles", "multiple", 3,
    "Dysfonctions sexuelles (DSM-5) : catégories ?",
    ["Trouble de l’érection", "Éjaculation prématurée", "Trouble de l’intérêt sexuel", "Douleur génito-pelvienne"],
    ["DSM-5", "Pénétration"],
    "Classification",
    "DSM-5 : trouble de l’érection, éjaculation prématurée ou retardée, trouble de l’intérêt et de l’excitation sexuels féminins, trouble de l’orgasme, douleur génito-pelvienne ou à la pénétration, baisse du désir chez l’homme.",
    CNUP, saisie=multiple("+Trouble de l’érection", "+Éjaculation prématurée", "+Trouble de l’intérêt sexuel", "+Douleur génito-pelvienne", "Paraphilie", "Dysphorie de genre")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("sexn-i-rep1", "058-02", "mecanismes", "Phases de la réponse sexuelle", "order", 3,
    "Réponse sexuelle (Masters et Johnson, Kaplan) : phases ?",
    ["Désir", "Excitation", "Orgasme", "Résolution"],
    ["Kaplan", "Plateau"],
    "Phases",
    "Masters et Johnson : excitation (lubrification vaginale, érection), plateau, orgasme, résolution (retour à l’état initial, avec chez l’homme une période réfractaire) ; Kaplan a ajouté le désir en amont. Le modèle circulaire de Basson met en avant l’intimité et la réceptivité chez la femme.",
    CNUP, saisie=ordre("Désir", "Excitation", "Orgasme", "Résolution")))
C(Carte("sexn-i-rep2", "058-02", "mecanismes", "Modèles de réponse sexuelle", "match", 4,
    "Auteur et apport : appariez.",
    ["Appariement"],
    ["Masters et Johnson", "Basson"],
    "Sexualité",
    "Masters et Johnson : excitation, plateau, orgasme, résolution. Kaplan : ajout du désir en amont. Basson : modèle circulaire, intimité et réceptivité, désir parfois secondaire à l’excitation chez la femme.",
    CNUP, saisie=appariement(("Masters et Johnson", "Quatre phases physiologiques"), ("Kaplan", "Désir ajouté en amont"), ("Basson", "Modèle circulaire"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("sexn-l-int1", "058-04", "signes", "Interrogatoire des troubles sexuels", "multiple", 3,
    "Dysfonction sexuelle : éléments d’interrogatoire ?",
    ["Facteurs de risque cardiovasculaire", "Histoire sexuelle", "Troubles psychiatriques"],
    ["Confiance", "Médicaments"],
    "Interrogatoire",
    "Oser aborder la sexualité, dans un climat de confiance : histoire sexuelle (début, situationnel ou généralisé), antécédents médicaux, facteurs de risque cardiovasculaire (dysfonction érectile marqueur), médicaments et toxiques, troubles psychiatriques, relation de couple.",
    CNUP, saisie=multiple("+Facteurs de risque cardiovasculaire", "+Histoire sexuelle", "+Troubles psychiatriques", "Groupe sanguin", "Âge des premières dents")))
C(Carte("sexn-l-psy1", "058-07", "etiologies", "Causes psychologiques des dysfonctions sexuelles", "truefalse", 3,
    "Causes psychologiques et relationnelles : vrai ou faux ?",
    ["Évaluer"],
    ["Couple", "Anticipation"],
    "Causes",
    "Facteurs psychologiques : troubles anxieux, cercle vicieux de l’anxiété d’anticipation, faible estime de soi, éducation rigide, traumatismes ; relationnels : défaut de communication, conflits de couple. Elles s’associent souvent aux causes organiques.",
    CFU, saisie=vrai_faux("V Souvent associées aux causes organiques | Excluent une cause organique", "V Anxiété d’anticipation entretient le trouble | Anxiété d’anticipation améliore le trouble", "V Défaut de communication en cause | Communication sans rôle")))
C(Carte("sexn-l-gen1", "058-01", "sante-publique", "Genre et dépathologisation", "match", 3,
    "Identité et orientation, notion et définition : appariez.",
    ["Appariement"],
    ["Société", "CIM-11"],
    "Définitions",
    "Identité de genre : sentiment intime d’être homme, femme ou autre. Expression de genre : manière de se présenter. Orientation sexuelle : attirance. L’homosexualité a été retirée des classifications des maladies mentales (OMS 1990) ; la transidentité a été retirée des troubles mentaux dans la CIM-11 (incongruence de genre, chapitre de la santé sexuelle).",
    CNUP, saisie=appariement(("Identité de genre", "Sentiment intime"), ("Expression de genre", "Manière de se présenter"), ("Orientation sexuelle", "Attirance"))))
C(Carte("sexn-l-gen2", "058-01", "sante-publique", "Transidentité et CIM-11", "unique", 3,
    "CIM-11 : place de l’incongruence de genre ?",
    ["Chapitre de la santé sexuelle"],
    ["Dépathologisation", "OMS"],
    "Classification",
    "Dans la CIM-11 (OMS), la transidentité a été retirée des troubles mentaux : l’incongruence de genre figure dans le chapitre de la santé sexuelle. L’homosexualité avait été retirée des classifications des maladies mentales (DSM 1973, OMS 1990).",
    CNUP, saisie=unique("+Chapitre de la santé sexuelle", "Troubles de la personnalité", "Maladies endocriniennes", "Troubles du neurodéveloppement")))

# --- couverture 2026-12 (vague 30) ---

# --- couverture 2026-12 (vague 36) ---

# --- couverture 2026-12 (vague 37) ---
C(Carte("sexn-e3-comp1", "058-05", "mecanismes", "Sexualité : composantes", "match", 2,
    "Composante de la sexualité et exemple : appariez.",
    ["Appariement"],
    ["Sexualité", "Santé"],
    "Composantes",
    "Quatre composantes impliquées dans la sexualité : biologique (hormones, vascularisation, innervation), psychologique (désir, image de soi, émotions), relationnelle (couple, communication), socioculturelle (normes, religion, éducation).",
    CNUP, saisie=appariement(("Biologique", "Testostérone"), ("Psychologique", "Image de soi"), ("Relationnelle", "Communication du couple"), ("Socioculturelle", "Normes religieuses"))))
C(Carte("sexn-e3-int1", "058-04", "signes", "Trouble sexuel : interrogatoire", "multiple", 2,
    "Trouble de la sexualité : questions à poser ?",
    ["Caractère situationnel ou généralisé", "Médicaments en cours", "Contexte de couple"],
    ["Sexualité", "Interrogatoire"],
    "Questions",
    "Interrogatoire d’un trouble de la sexualité : ancienneté et mode d’installation, caractère primaire ou secondaire, situationnel ou généralisé, phase atteinte (désir, excitation, orgasme, douleur), retentissement et demande, contexte de couple, médicaments (antidépresseurs, bêtabloquants), facteurs de risque cardiovasculaire, consommations, antécédents (chirurgie pelvienne).",
    CNUP, saisie=multiple("+Caractère situationnel ou généralisé", "+Médicaments en cours", "+Contexte de couple", "Groupe sanguin", "Couleur des yeux")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("sexn-i3-org1", "058-06", "etiologies", "Dysfonctions sexuelles : causes organiques", "match", 2,
    "Associer chaque cause organique de dysfonction sexuelle à sa catégorie",
    ["Appariement"],
    ["Sexualité", "Causes"],
    "Organiques",
    "Causes organiques des dysfonctions sexuelles : vasculaires (athérome), neurologiques (lésion médullaire, sclérose en plaques, Parkinson, neuropathie diabétique), endocriniennes (hypogonadisme, hyperprolactinémie, ménopause avec atrophie vulvo-vaginale), médicamenteuses (antidépresseurs, bêtabloquants).",
    CNUP, saisie=appariement(("Athérome", "Vasculaire"), ("Sclérose en plaques", "Neurologique"), ("Atrophie vulvo-vaginale", "Endocrinienne"), ("ISRS", "Médicamenteuse"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("sexn-j3-comp1", "058-05", "mecanismes", "Sexualité : composantes", "multiple", 2,
    "Sexualité : composantes en interaction ?",
    ["Biologique", "Relationnelle", "Socioculturelle"],
    ["Couple", "Désir"],
    "Biopsychosocial",
    "La sexualité implique quatre composantes en interaction : biologique (hormonale, vasculaire, neurologique), psychologique (histoire personnelle, émotions), relationnelle (communication du couple), socioculturelle (religion, normes) ; un trouble sexuel est souvent multifactoriel et doit être abordé selon un modèle biopsychosocial.",
    CNUP, saisie=multiple("+Biologique", "+Relationnelle", "+Socioculturelle", "Héréditaire", "Climatique")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("sexn-ov2-bio1", "058-05", "maladies", "Sexualité : composante biologique", "unique", 2,
    "Baisse du désir sous ISRS : composante de la sexualité concernée ?",
    ["Biologique"],
    ["Médicament", "Corps"],
    "Composante",
    "La sexualité implique quatre composantes en interaction : biologique (hormones, vaisseaux, nerfs, effets des médicaments), psychologique, relationnelle et socioculturelle ; un effet indésirable sexuel d’un ISRS relève de la composante biologique mais retentit sur les autres (modèle biopsychosocial).",
    CNUP, saisie=unique("+Biologique", "Psychologique", "Relationnelle", "Socioculturelle")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("sexn-p3-mod1", "058-05", "prises-en-charge", "Sexualité : modèle de prise en charge", "unique", 2,
    "Trouble sexuel : modèle de compréhension et de prise en charge recommandé ?",
    ["Biopsychosocial"],
    ["Couple", "Santé"],
    "Modèle",
    "La sexualité implique quatre composantes en interaction : biologique (hormonale, vasculaire, neurologique), psychologique (histoire personnelle), relationnelle (communication du couple) et socioculturelle (religion, normes) ; un trouble sexuel est souvent multifactoriel et doit être abordé selon un modèle biopsychosocial.",
    CNUP, saisie=unique("+Biopsychosocial", "Biomédical", "Psychanalytique", "Comportemental")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("sexn-q3-rel1", "058-05", "signes", "Sexualité : composante relationnelle", "unique", 2,
    "Sexualité : composante dont relève la communication du couple ?",
    ["Relationnelle"],
    ["Couple", "Santé"],
    "Composante",
    "La sexualité implique quatre composantes en interaction : biologique (hormonale, vasculaire, neurologique), psychologique (histoire personnelle, estime de soi), relationnelle (communication du couple) et socioculturelle (religion, normes, éducation) ; un trouble sexuel est souvent multifactoriel.",
    CNUP, saisie=unique("+Relationnelle", "Biologique", "Psychologique individuelle", "Socioculturelle")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("sexn-u3-ori1", "058-08", "prises-en-charge", "Trouble sexuel : orientation", "unique", 2,
    "Dysfonction sexuelle sans cause organique, retentissement sur le couple : orientation ?",
    ["Sexothérapie ou thérapie de couple"],
    ["Couple", "Sexualité"],
    "Orientation",
    "Orienter un couple : rechercher une cause organique ou iatrogène, impliquer le partenaire si possible, information et conseils ; adresser à un sexologue ou à une thérapie de couple en cas de composante relationnelle ou psychologique ; traitement médicamenteux si indiqué (IPDE5 pour une dysfonction érectile).",
    CNUP, saisie=unique("+Sexothérapie ou thérapie de couple", "Hospitalisation en psychiatrie", "Abstention et réassurance seule", "Bilan hormonal complet répété chaque trimestre")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-058-01", "058-03", "signes", "Dysfonctions sexuelles", "unique", 7,
    "Contraction involontaire empêchant la pénétration : quel nom classique ?",
    ["Vaginisme"],
    ["Trouble douloureux génito-pelvien", "Sexothérapie"],
    "Sémiologie",
    "Dyspareunie : douleur au rapport.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 58 Sexualité normale et ses troubles", "https://www.asso-aesp.fr"), saisie=unique("+Vaginisme", "Hyposexualité", "Anorgasmie", "Vulvite")))
C(Carte("v70-058-02", "058-06", "medicaments", "Dysfonctions sexuelles", "unique", 7,
    "Inhibiteur de la PDE5 : quelle association est interdite ?",
    ["Dérivés nitrés"],
    ["Hypotension grave", "Poppers également"],
    "Traitement",
    "Riociguat aussi.",
    ("Collège français des urologues · Troubles de la sexualité masculine", "https://www.urofrance.org"), saisie=unique("+Dérivés nitrés", "Aspirine", "Inhibiteurs calciques", "Metformine")))
C(Carte("v70-058-03", "058-06", "medicaments", "Dysfonctions sexuelles", "unique", 7,
    "Sildénafil : quand le prendre ?",
    ["1 heure avant le rapport"],
    ["Désir nécessaire", "Repas gras : retard"],
    "Délai",
    "Tadalafil : durée 36 h.",
    ("Collège français des urologues · Troubles de la sexualité masculine", "https://www.urofrance.org"), saisie=unique("+1 heure avant le rapport", "Juste après", "Le matin à jeun", "Une semaine avant")))
C(Carte("v71-058-01", "058-08", "medicaments", "Éjaculation prématurée", "unique", 8,
    "Éjaculation prématurée : quel médicament a une AMM, pris à la demande ?",
    ["Dapoxétine"],
    ["Inhibiteur de recapture d’action courte", "Une à trois heures avant"],
    "Traitement",
    "La dapoxétine s’associe à une prise en charge sexologique. Contre-indiquée avec les autres sérotoninergiques et les IMAO.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 58 Sexualité normale et ses troubles", "https://www.asso-aesp.fr"), saisie=unique("+Dapoxétine", "Sildénafil", "Finastéride", "Alprostadil")))
C(Carte("v71-058-02", "058-03", "medicaments", "Vaginisme", "unique", 6,
    "Vaginisme : quelle prise en charge en première intention ?",
    ["Sexothérapie et rééducation"],
    ["Désensibilisation progressive", "Dilatateurs"],
    "Traitement",
    "Information, exercices de relaxation et de dilatation progressive, avec sexologue ou kinésithérapeute.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 58 Sexualité normale et ses troubles", "https://www.asso-aesp.fr"), saisie=unique("+Sexothérapie et rééducation", "Chirurgie vulvaire", "Œstrogènes oraux", "Toxine botulique")))
C(Carte("v71-058-03", "058-06", "medicaments", "Atrophie vaginale", "unique", 5,
    "Dyspareunie après la ménopause : quel traitement local est efficace ?",
    ["Œstrogènes vaginaux"],
    ["Sécheresse", "Atrophie"],
    "Traitement",
    "Les œstrogènes locaux restaurent la muqueuse. Lubrifiants et hydratants suffisent parfois, ou en cas d’antécédent de cancer du sein.",
    ("Collège français des urologues · Troubles de la sexualité masculine", "https://www.urofrance.org"), saisie=unique("+Œstrogènes vaginaux", "Corticoïdes locaux", "Antifongiques", "Acide borique")))
C(Carte("v71-058-04", "058-06", "medicaments", "ISRS et sexualité", "unique", 7,
    "Dysfonction sexuelle sous ISRS : vers quel antidépresseur changer ?",
    ["Mirtazapine"],
    ["Peu d’effet sexuel", "Prise le soir"],
    "Molécule",
    "La mirtazapine et la vortioxétine altèrent peu la sexualité. La paroxétine est la plus pourvoyeuse de troubles.",
    ("Collège français des urologues · Troubles de la sexualité masculine", "https://www.urofrance.org"), saisie=unique("+Mirtazapine", "Paroxétine", "Clomipramine", "Venlafaxine")))
C(Carte("v71-058-05", "058-03", "signes", "Une gêne qui dure", "unique", 1,
    "Trouble sexuel du DSM-5 : depuis combien de temps doit-il exister ?",
    ["≈ 6 mois"],
    ["Presque chaque rapport", "Détresse personnelle"],
    "Durée",
    "Il survient dans la plupart des rapports.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 58 Sexualité normale et ses troubles", "https://www.asso-aesp.fr"), saisie=unique("+≈ 6 mois", "≈ 2 semaines", "≈ 1 mois", "≈ 5 ans")))
C(Carte("v71-058-06", "058-03", "maladies", "Une porte qui se ferme", "unique", 1,
    "Spasme réflexe des muscles périnéaux, tampon impossible : quel diagnostic ?",
    ["Vaginisme"],
    ["Sans lésion", "Peur de la pénétration"],
    "Diagnostic",
    "L’examen ne montre aucune lésion.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 58 Sexualité normale et ses troubles", "https://www.asso-aesp.fr"), saisie=unique("+Vaginisme", "Endométriose", "Anorgasmie", "Lichen scléreux")))
C(Carte("v71-058-07", "058-03", "prises-en-charge", "Apprivoiser le geste", "unique", 2,
    "Spasme périnéal lors des rapports : quelle prise en charge proposer d’abord ?",
    ["Sexothérapie et rééducation"],
    ["Dilatateurs progressifs", "Partenaire associé"],
    "Prise en charge",
    "Le partenaire y est associé.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 58 Sexualité normale et ses troubles", "https://www.asso-aesp.fr"), saisie=unique("+Sexothérapie et rééducation", "Chirurgie de la vulve", "Œstrogènes locaux", "Antidépresseur à forte dose")))
C(Carte("v71-058-08", "058-08", "medicaments", "Un antidépresseur très bref", "unique", 8,
    "Quel ISRS de courte durée d’action se prend avant un rapport ?",
    ["Dapoxétine"],
    ["1 à 3 h avant", "Risque de syncope"],
    "Médicament",
    "Les autres molécules de la classe s’utilisent hors AMM.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 58 Sexualité normale et ses troubles", "https://www.asso-aesp.fr"), saisie=unique("+Dapoxétine", "Fluoxétine", "Sertraline", "Escitalopram")))
