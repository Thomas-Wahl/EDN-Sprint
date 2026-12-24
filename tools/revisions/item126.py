"""Item 126 · Trouble de l’érection."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CFU = ("Collège français des urologues · Référentiel, item 126 Trouble de l’érection", "https://www.urofrance.org")
AFU = ("AFU · Recommandations de prise en charge de la dysfonction érectile", "https://www.urofrance.org")

LOT = Lot(items=[126], theme={126: "uro"}, icone={126: "bladder"}, etiquette={126: "Trouble de l’érection"})
C = LOT.cartes.append

C(Carte("derec-types", "126-01", "etiologies", "Types et causes de dysfonction érectile", "sort", 2,
    "Cause organique ou psychogène de dysfonction érectile ?",
    ["Érections matinales conservées : psychogène"],
    ["Brutal", "Progressif"],
    "Organique",
    "Dysfonction érectile : incapacité persistante (au moins 3 mois) à obtenir ou maintenir une érection suffisante pour une activité sexuelle satisfaisante. Organique (la plus fréquente après 50 ans) : vasculaire (athérome, facteurs de risque cardiovasculaire, c’est une sentinelle cardiovasculaire), neurologique (diabète, sclérose en plaques, chirurgie pelvienne, prostatectomie), hormonale (hypogonadisme, hyperprolactinémie), médicamenteuse (thiazidiques, bêtabloquants, antidépresseurs, antiandrogènes), anatomique (Lapeyronie). Psychogène : début brutal, situationnel, érections nocturnes et matinales conservées.",
    CFU, saisie=tri("Organique", "Psychogène", a=["Début progressif", "Perte des érections matinales", "Diabète ancien"], b=["Début brutal", "Érections matinales conservées", "Trouble situationnel"])))
C(Carte("derec-mecanisme", "126-02", "mecanismes", "Mécanisme de l’érection", "single", 3,
    "Médiateur principal de la relaxation des corps caverneux ?",
    ["Monoxyde d’azote (NO)"],
    ["GMPc", "Parasympathique"],
    "NO et GMPc",
    "L’érection résulte de la relaxation des fibres musculaires lisses des corps caverneux, sous contrôle parasympathique (nerfs érecteurs S2-S4) : libération de monoxyde d’azote, augmentation du GMPc, afflux sanguin artériel et compression des veines sous l’albuginée (mécanisme veino-occlusif). La phosphodiestérase de type 5 dégrade le GMPc : ses inhibiteurs (sildénafil, tadalafil) favorisent l’érection en présence d’une stimulation sexuelle. Le corps spongieux entoure l’urètre ; l’éjaculation est sympathique.",
    CFU, saisie=unique("+Monoxyde d’azote", "Noradrénaline locale", "Testostérone", "Prolactine")))
C(Carte("derec-clinique", "126-03", "signes", "Bilan clinique d’une dysfonction érectile", "multi", 2,
    "Éléments du bilan clinique d’une dysfonction érectile ?",
    ["Questionnaire IIEF-5"],
    ["Terrain vasculaire", "Examen génital"],
    "Questionnaire",
    "Interrogatoire : ancienneté, mode d’installation, érections nocturnes et matinales, libido, éjaculation, contexte relationnel et psychologique, facteurs de risque cardiovasculaire, médicaments, toxiques, antécédents de chirurgie ou de radiothérapie pelvienne, symptômes urinaires ; score IIEF-5. Examen : pression artérielle, pouls périphériques, examen des organes génitaux (taille et consistance des testicules, plaque de Lapeyronie), caractères sexuels secondaires, gynécomastie, toucher rectal, examen neurologique périnéal.",
    AFU, saisie=multiple("+Questionnaire IIEF-5", "+Facteurs de risque cardiovasculaire", "+Examen des testicules", "+Recherche d’une plaque des corps caverneux", "Doppler pénien", "Biopsie testiculaire")))
C(Carte("derec-lapeyronie", "126-04", "maladies", "Maladie de Lapeyronie", "single", 2,
    "Courbure acquise de la verge en érection avec nodule palpable : diagnostic ?",
    ["Maladie de Lapeyronie"],
    ["Plaque", "Albuginée"],
    "Plaque fibreuse",
    "Maladie de Lapeyronie : fibrose localisée de l’albuginée des corps caverneux, responsable d’une plaque (nodule) palpable, d’une courbure acquise de la verge en érection, parfois douloureuse en phase inflammatoire, gênant la pénétration, souvent associée à une dysfonction érectile. Associations : maladie de Dupuytren. Diagnostic clinique (photographie en érection). Traitement : attendre la phase stable (12 mois), chirurgie de redressement si gêne.",
    CFU, saisie=unique("+Maladie de Lapeyronie", "Priapisme", "Fracture des corps caverneux", "Hypospadias")))
C(Carte("derec-priapisme", "126-05", "complications", "Identifier un priapisme", "truefalse", 1,
    "Vrai ou faux sur le priapisme ?",
    ["Érection prolongée de plus de 4 heures"],
    ["Ischémique", "Risque de fibrose des corps caverneux"],
    "Urgence",
    "Priapisme : érection prolongée et involontaire de plus de 4 heures, sans désir ni stimulation sexuelle, ne cédant pas après éjaculation. Forme ischémique (à bas débit, la plus fréquente) : érection douloureuse, rigide, corps spongieux et gland mous ; urgence (risque de fibrose et d’impuissance définitive) ; gazométrie caverneuse (sang noir, hypoxique, acide), ponction-aspiration et injection intracaverneuse d’alpha-agoniste (étiléfrine, phényléphrine), voire chirurgie. Forme non ischémique (à haut débit, post-traumatique) : peu douloureuse, non urgente.",
    CFU, saisie=vrai_faux("V Le priapisme ischémique est douloureux | Le priapisme ischémique est indolore", "V Il expose à une dysfonction érectile définitive | Il est sans risque pour la fonction érectile", "F Il cède après éjaculation | Il persiste malgré l’éjaculation", "F Le gland est rigide dans la forme ischémique | Le gland est mou dans la forme ischémique")))
C(Carte("derec-priapisme-causes", "126-06", "etiologies", "Causes de priapisme", "multi", 2,
    "Causes de priapisme ischémique ?",
    ["Drépanocytose"],
    ["Iatrogénie", "Hémopathie"],
    "Hyperviscosité",
    "Causes de priapisme ischémique : drépanocytose (première cause chez l’enfant), injections intracaverneuses de prostaglandine (alprostadil) ou de papavérine, médicaments (antipsychotiques, trazodone, alpha-bloquants), toxiques (cocaïne, cannabis), hémopathies (leucémie myéloïde chronique, hyperleucocytose), infiltration tumorale, nutrition parentérale lipidique. Priapisme non ischémique : traumatisme périnéal (fistule artério-caverneuse). Idiopathique dans un tiers des cas.",
    CFU, saisie=multiple("+Drépanocytose", "+Injection intracaverneuse d’alprostadil", "+Leucémie myéloïde chronique", "+Antipsychotiques", "Hypothyroïdie", "Varicocèle")))
C(Carte("derec-bilan", "126-07", "biologie", "Bilan de première intention", "multi", 1,
    "Bilan biologique de première intention d’une dysfonction érectile ?",
    ["Glycémie à jeun"],
    ["Hormone", "Risque vasculaire"],
    "Facteurs métaboliques",
    "Bilan de première intention : glycémie à jeun (ou HbA1c) et bilan lipidique (exploration d’une maladie cardiovasculaire, la dysfonction érectile précédant souvent un événement coronarien de 2 à 5 ans) ; testostérone totale matinale en cas de baisse de libido ou de signes d’hypogonadisme (puis LH et prolactine si basse) ; PSA selon l’âge et avant androgénothérapie. Évaluation cardiovasculaire avant reprise de l’activité sexuelle chez le patient à risque. Pas d’examen d’imagerie en première intention.",
    AFU, saisie=multiple("+Glycémie à jeun", "+Bilan lipidique", "+Testostérone totale matinale si signes d’hypogonadisme", "Écho-Doppler pénien", "IRM pelvienne")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "derec-types": "edn-126-01-v58",
    "derec-priapisme-causes": "edn-126-06-v58",
    "derec-mecanisme": "lot-126-02",
    "derec-clinique": "lot-126-03",
    "derec-lapeyronie": "lot-126-04",
    "derec-priapisme": "lot-126-05",
    "derec-bilan": "lot-126-07"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("derec-w-prap", "126-05", "complications", "Priapisme", "single", 6,
    "Érection douloureuse depuis 5 h sans désir sexuel : conduite à tenir ?",
    ["Urgence urologique"],
    ["Ischémie", "Ponction caverneuse", "Délai"],
    "Risque de fibrose",
    "Priapisme : érection prolongée > 4 h sans désir. Forme ischémique (douloureuse, la plus fréquente) = urgence : ponction-aspiration des corps caverneux ± injection d’alpha-agoniste. Gaz du sang caverneux.",
    CFU, saisie=unique("+Urgence urologique", "Attente spontanée", "Antalgiques et repos", "Consultation programmée dans les deux semaines")))
C(Carte("derec-w-bilan", "126-07", "biologie", "Bilan de dysfonction érectile", "single", 6,
    "Dysfonction érectile : examen biologique de première intention ?",
    ["Glycémie à jeun"],
    ["Diabète", "Vasculaire", "Facteur de risque"],
    "Métabolisme glucidique",
    "Bilan de première intention : glycémie à jeun, bilan lipidique, testostéronémie totale le matin ; examen clinique cardiovasculaire et génital. La DE peut révéler une maladie cardiovasculaire.",
    AFU, saisie=unique("+Glycémie à jeun", "PSA", "Cortisol", "Échographie-doppler des artères péniennes")))
C(Carte("derec-w-types", "126-01", "etiologies", "Types de dysfonction érectile", "single", 6,
    "Érections matinales conservées, trouble situationnel : origine probable ?",
    ["Psychogène"],
    ["Début brutal", "Selon la partenaire", "Nuit"],
    "Contexte",
    "DE psychogène : début brutal, situationnelle, érections nocturnes et matinales conservées. DE organique (vasculaire, neurologique, hormonale, iatrogène) : progressive, permanente, perte des érections matinales.",
    CFU, saisie=unique("+Psychogène", "Vasculaire", "Neurologique", "Hormonale par déficit en testostérone")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("derec-f-def1", "126-01", "etiologies", "Dysfonction érectile : cause", "single", 5,
    "Dysfonction érectile après 50 ans : origine la plus fréquente ?",
    ["Vasculaire"],
    ["Endothélium", "Risque cardiovasculaire"],
    "Étiologie",
    "Dysfonction érectile : incapacité persistante à obtenir ou maintenir une érection suffisante pour une activité sexuelle satisfaisante ; après 50 ans, origine vasculaire la plus fréquente (facteurs de risque cardiovasculaire, marqueur de risque coronarien) ; aussi neurologique, hormonale, iatrogène, psychogène.",
    AFU, saisie=unique("+Vasculaire", "Psychogène", "Hormonale", "Neurologique")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("derec-e-cv1", "126-07", "complications", "Dysfonction érectile : coronaires", "single", 4,
    "Dysfonction érectile : délai fréquent avant un événement coronarien ?",
    ["2 à 5 ans"],
    ["Endothélium", "Sentinelle", "Risque"],
    "Délai",
    "La dysfonction érectile est un marqueur sentinelle du risque cardiovasculaire, précédant souvent un événement coronarien de 2 à 5 ans ; bilan : glycémie à jeun, bilan lipidique, testostérone si signes ; pas d’imagerie en 1re intention.",
    AFU, saisie=unique("+2 à 5 ans", "2 à 5 jours", "20 à 30 ans", "2 à 5 semaines")))
C(Carte("derec-e-img1", "126-07", "imagerie", "Dysfonction érectile : imagerie", "single", 3,
    "Dysfonction érectile : imagerie de première intention ?",
    ["Aucune"],
    ["Doppler", "Pénis", "Bilan"],
    "Imagerie",
    "Pas d’examen d’imagerie en première intention ; évaluation cardiovasculaire avant reprise de l’activité sexuelle chez le patient à risque.",
    AFU, saisie=unique("+Aucune", "Écho-Doppler pénien", "IRM pelvienne", "Artériographie")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("derec-d-pri1", "126-05", "signes", "Priapisme", "single", 4,
    "Érection prolongée sans désir ni stimulation : diagnostic ?",
    ["Priapisme"],
    ["Plus de 4 h", "Corps caverneux"],
    "Urgence",
    "Priapisme : érection prolongée (> 4 h), douloureuse, sans désir ni stimulation sexuelle, des corps caverneux (gland et corps spongieux souples). Forme ischémique (la plus fréquente) : gazométrie caverneuse (sang noir, hypoxique, acide), ponction-aspiration des corps caverneux ± injection intracaverneuse d’alpha-agoniste (étiléfrine).",
    CFU, saisie=unique("+Priapisme", "Maladie de La Peyronie", "Fracture des corps caverneux", "Paraphimosis")))
C(Carte("derec-d-pri2", "126-05", "biologie", "Gazométrie caverneuse", "single", 5,
    "Priapisme ischémique : aspect du sang aspiré ?",
    ["Sang noir"],
    ["Hypoxie", "Acidose"],
    "Couleur",
    "Priapisme ischémique : sang noir, hypoxique, acide ; non ischémique (post-traumatique, rare) : sang rouge, oxygéné.",
    CFU, saisie=unique("+Sang noir", "Sang rouge vif oxygéné", "Liquide clair citrin", "Pus franc")))
C(Carte("derec-d-pri3", "126-05", "prises-en-charge", "Priapisme : traitement", "single", 5,
    "Priapisme ischémique : geste urgent ?",
    ["Ponction-aspiration caverneuse"],
    ["Alpha-agoniste", "Étiléfrine"],
    "Drainage",
    "Après échec des mesures simples : ponction-aspiration des corps caverneux, puis injection intracaverneuse d’alpha-agoniste si besoin.",
    CFU, saisie=unique("+Ponction-aspiration caverneuse", "Inhibiteur de la PDE5 par voie orale", "Surveillance simple pendant 24 heures", "Sondage vésical en urgence")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("derec-t-lap1", "126-04", "maladies", "Maladie de Lapeyronie", "truefalse", 4,
    "Maladie de Lapeyronie : vrai ou faux ?",
    ["Évaluer"],
    ["Albuginée", "Plaque"],
    "Diagnostic",
    "Fibrose localisée de l’albuginée des corps caverneux à l’origine d’une courbure acquise de la verge en érection, parfois douloureuse en phase inflammatoire, souvent associée à une dysfonction érectile ; attendre la phase stable (≈ 12 mois) avant une chirurgie de redressement si gêne.",
    CFU, saisie=vrai_faux("V Courbure acquise | Courbure congénitale", "V Souvent associée à une dysfonction érectile | Sans lien avec l’érection", "V Chirurgie en phase stable | Chirurgie en phase inflammatoire")))
C(Carte("derec-t-bil1", "126-03", "signes", "Examen d’une dysfonction érectile", "multiple", 4,
    "Dysfonction érectile : à l’interrogatoire ?",
    ["Mode d’installation", "Érections nocturnes", "Contexte relationnel"],
    ["Organique", "Psychogène"],
    "Bilan clinique",
    "Interrogatoire : mode d’installation, érections nocturnes et matinales, contexte relationnel, facteurs de risque cardiovasculaire, traitements. Examen : organes génitaux, caractères sexuels secondaires, pouls, PA, examen neurologique périnéal.",
    CFU, saisie=multiple("+Mode d’installation", "+Érections nocturnes", "+Contexte relationnel", "Groupe sanguin", "Âge de la puberté du père")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("derec-o-pri2", "126-06", "maladies", "Priapisme à haut débit", "unique", 4,
    "Priapisme non douloureux après traumatisme périnéal : cause ?",
    ["Fistule artério-caverneuse"],
    ["Haut débit", "Indolore"],
    "Non ischémique",
    "Priapisme non ischémique (haut débit) : érection incomplète, peu douloureuse, après un traumatisme périnéal ; cause : fistule artério-caverneuse ; gaz du sang caverneux artériel ; pas d’urgence absolue, embolisation sélective si besoin.",
    AFU, saisie=unique("+Fistule artério-caverneuse", "Drépanocytose", "Leucémie myéloïde", "Injection intracaverneuse de papavérine")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("derec-l-mec1", "126-02", "mecanismes", "Mécanisme de l’érection", "order", 4,
    "Érection : séquence ?",
    ["Libération de NO", "Hausse du GMPc", "Relaxation des fibres lisses caverneuses", "Compression des veines sous l’albuginée"],
    ["Pénis", "Vasculaire"],
    "Séquence",
    "Stimulation sexuelle → libération de NO → hausse du GMPc → relaxation des fibres musculaires lisses des corps caverneux → afflux sanguin artériel → compression des veines sous l’albuginée (mécanisme veino-occlusif). La phosphodiestérase de type 5 dégrade le GMPc : ses inhibiteurs favorisent l’érection en présence d’une stimulation sexuelle. Le corps spongieux entoure l’urètre.",
    CFU, saisie=ordre("Libération de NO", "Hausse du GMPc", "Relaxation des fibres lisses caverneuses", "Compression des veines sous l’albuginée")))
C(Carte("derec-l-mec2", "126-02", "mecanismes", "Inhibiteurs de PDE5", "truefalse", 4,
    "Inhibiteurs de la PDE5 : vrai ou faux ?",
    ["Évaluer"],
    ["Pénis", "Pharmacologie"],
    "Mécanisme",
    "La phosphodiestérase de type 5 dégrade le GMPc ; ses inhibiteurs (sildénafil, tadalafil) favorisent l’érection en présence d’une stimulation sexuelle (pas d’érection spontanée). Le corps spongieux entoure l’urètre ; les corps caverneux assurent la rigidité.",
    AFU, saisie=vrai_faux("V Nécessitent une stimulation sexuelle | Provoquent une érection spontanée", "V PDE5 dégrade le GMPc | PDE5 synthétise le GMPc", "V Le corps spongieux entoure l’urètre | Les corps caverneux entourent l’urètre")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("derec-q2-def1", "126-01", "maladies", "Dysfonction érectile", "truefalse", 2,
    "Dysfonction érectile : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Érection", "Vaisseaux"],
    "Définition",
    "Incapacité persistante (au moins 3 mois) à obtenir ou maintenir une érection suffisante pour une activité sexuelle satisfaisante. Cause organique vasculaire la plus fréquente après 50 ans (facteurs de risque cardiovasculaire) ; marqueur de risque coronarien. Causes psychogènes, neurologiques, hormonales, médicamenteuses.",
    AFU, saisie=vrai_faux("V Durée d’au moins 3 mois | Durée d’au moins 2 ans", "V Marqueur de risque coronarien | Sans lien avec le risque coronarien", "V Cause vasculaire fréquente après 50 ans | Cause hormonale fréquente après 50 ans")))

# --- couverture 2026-12 (vague 28) ---

# --- couverture 2026-12 (vague 30) ---
C(Carte("derec-x2-exa1", "126-03", "signes", "Examen d’une dysfonction érectile", "multiple", 2,
    "Dysfonction érectile : examen clinique ?",
    ["Examen des organes génitaux", "Caractères sexuels secondaires", "Examen neurologique périnéal"],
    ["Érection", "Homme"],
    "Examen",
    "Bilan clinique : antécédents (chirurgie, radiothérapie pelvienne, symptômes urinaires), facteurs de risque cardiovasculaire, examen des organes génitaux, caractères sexuels secondaires, pouls périphériques, pression artérielle, examen neurologique périnéal.",
    CFU, saisie=multiple("+Examen des organes génitaux", "+Caractères sexuels secondaires", "+Examen neurologique périnéal", "Fond d’œil de principe", "Toucher vaginal")))
C(Carte("derec-x2-pri1", "126-06", "etiologies", "Causes de priapisme", "match", 3,
    "Associer chaque priapisme à sa cause.",
    ["Appariement"],
    ["Érection", "Urgence"],
    "Mécanisme",
    "Priapisme ischémique (urgence) : drépanocytose (première cause chez l’enfant), injections intracaverneuses, médicaments (alpha-bloquants, antipsychotiques, trazodone), hémopathies, nutrition parentérale lipidique. Priapisme non ischémique (à haut débit) : fistule artério-caverneuse après un traumatisme périnéal, embolisation sélective si besoin.",
    CFU, saisie=appariement(("Enfant drépanocytaire", "Priapisme ischémique"), ("Traumatisme périnéal", "Fistule artério-caverneuse"), ("Alpha-bloquant", "Cause médicamenteuse"))))

# --- couverture 2026-12 (vague 35) ---
C(Carte("derec-c3-cv1", "126-07", "prises-en-charge", "Dysfonction érectile : risque cardiovasculaire", "multiple", 2,
    "Dysfonction érectile : évaluation recommandée ?",
    ["Examen cardiovasculaire", "Bilan lipidique", "Testostérone matinale"],
    ["Érection", "Cœur"],
    "Évaluation",
    "La dysfonction érectile est un marqueur sentinelle du risque cardiovasculaire (événement coronarien 2 à 5 ans après) ; bilan de première intention : glycémie à jeun, bilan lipidique, testostérone totale matinale (prolactine si basse) ; examen clinique cardiovasculaire ; évaluation cardiovasculaire avant reprise de l’activité sexuelle chez le patient à risque ; pas d’imagerie.",
    AFU, saisie=multiple("+Examen cardiovasculaire", "+Bilan lipidique", "+Testostérone matinale", "Échographie pénienne d’emblée", "Biopsie testiculaire")))
C(Carte("derec-c3-pri1", "126-05", "prises-en-charge", "Priapisme : échec", "unique", 3,
    "Priapisme ischémique après échec de l’aspiration : traitement ?",
    ["Injection intracaverneuse d’alpha-agoniste"],
    ["Priapisme", "Urgence"],
    "Échec",
    "Priapisme : érection prolongée de plus de 4 heures, sans désir ni stimulation sexuelle, douloureuse, corps spongieux souples ; ischémique : sang noir ; urgence : ponction-aspiration des corps caverneux, puis injection intracaverneuse d’alpha-agoniste si besoin ; après échec des mesures simples, voire chirurgie (shunt).",
    AFU, saisie=unique("+Injection intracaverneuse d’alpha-agoniste", "Bêtabloquant oral", "Application de glace locale prolongée pendant 6 heures", "Sildénafil oral à forte dose répétée")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("derec-d3-org1", "126-01", "etiologies", "Dysfonction érectile : causes organiques", "multiple", 2,
    "Dysfonction érectile : causes organiques ?",
    ["Diabète", "Hypogonadisme", "Prostatectomie radicale"],
    ["Érection", "Homme"],
    "Causes",
    "Dysfonction érectile : incapacité persistante à obtenir ou maintenir une érection suffisante ; causes vasculaires (facteurs de risque cardiovasculaire, sentinelle de l’athérome), neurologiques (diabète, sclérose en plaques, chirurgie pelvienne, lésion médullaire), hormonales (hypogonadisme, hyperprolactinémie), iatrogènes (bêtabloquants, thiazidiques, antidépresseurs) ; psychogène si début brutal, situationnel, érections matinales conservées.",
    AFU, saisie=multiple("+Diabète", "+Hypogonadisme", "+Prostatectomie radicale", "Érections matinales conservées", "Bonne libido")))
C(Carte("derec-d3-cv1", "126-01", "complications", "Dysfonction érectile : sentinelle", "unique", 2,
    "Dysfonction érectile organique : signification pronostique ?",
    ["Marqueur de risque cardiovasculaire"],
    ["Érection", "Homme"],
    "Signification",
    "La dysfonction érectile d’origine vasculaire précède souvent de 2 à 5 ans un événement coronarien : c’est une sentinelle cardiovasculaire, imposant la recherche et la prise en charge des facteurs de risque cardiovasculaire.",
    AFU, saisie=unique("+Marqueur de risque cardiovasculaire", "Marqueur de cancer de prostate débutant", "Marqueur de dépression masquée du sujet âgé", "Absence de valeur pronostique")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("derec-h3-cv1", "126-07", "biologie", "Dysfonction érectile : bilan", "multiple", 2,
    "Dysfonction érectile : bilan de première intention ?",
    ["Glycémie à jeun ou HbA1c", "Bilan lipidique", "Testostérone totale le matin"],
    ["Homme", "Vaisseaux"],
    "Bilan",
    "Dysfonction érectile : marqueur sentinelle du risque cardiovasculaire (précède souvent un événement coronarien de 2 à 5 ans) ; bilan : glycémie à jeun ou HbA1c, bilan lipidique, testostérone totale le matin (prolactine si basse) ; évaluation cardiovasculaire avant reprise de l’activité sexuelle chez le patient à risque.",
    AFU, saisie=multiple("+Glycémie à jeun ou HbA1c", "+Bilan lipidique", "+Testostérone totale le matin", "Doppler pénien en première intention", "Scintigraphie osseuse")))
C(Carte("derec-ov2-cv1", "126-07", "signes", "Marqueur sentinelle coronarien", "unique", 2,
    "Symptôme sexuel précédant souvent de 2 à 5 ans un événement coronarien ?",
    ["Dysfonction érectile"],
    ["Homme", "Endothélium"],
    "Sentinelle",
    "La dysfonction érectile est un marqueur sentinelle de la maladie endothéliale : elle précède souvent de 2 à 5 ans un événement coronarien ; son bilan de première intention recherche les facteurs de risque cardiovasculaire (glycémie à jeun, bilan lipidique) et un déficit androgénique (testostérone totale le matin).",
    AFU, saisie=unique("+Dysfonction érectile", "Baisse de la libido", "Éjaculation précoce", "Gynécomastie")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("derec-j3-bil1", "126-03", "signes", "Dysfonction érectile : bilan clinique", "multiple", 2,
    "Dysfonction érectile : éléments du bilan clinique ?",
    ["Antécédent de radiothérapie pelvienne", "Pouls périphériques", "Score IIEF-5"],
    ["Couple", "Vaisseaux"],
    "Bilan",
    "Bilan clinique : antécédents de chirurgie ou de radiothérapie pelvienne, médicaments, facteurs de risque cardiovasculaire, symptômes urinaires, score IIEF-5 ; examen : pression artérielle, pouls périphériques, caractères sexuels, organes génitaux, toucher rectal après 50 ans.",
    AFU, saisie=multiple("+Antécédent de radiothérapie pelvienne", "+Pouls périphériques", "+Score IIEF-5", "Fond d’œil en première intention", "Spermogramme")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("derec-k3-pria1", "126-05", "prises-en-charge", "Priapisme", "truefalse", 2,
    "Priapisme : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pénis", "Urgence"],
    "Priapisme",
    "Priapisme : érection prolongée > 4 h sans désir ni stimulation sexuelle ; ischémique (bas débit, douloureux, corps caverneux rigides, corps spongieux souples, gaz du sang caverneux acides : urgence) ou à haut débit (post-traumatique, peu douloureux) ; traitement du bas débit : ponction-aspiration des corps caverneux ± injection intracaverneuse d’alpha-agoniste, voire chirurgie après échec des mesures simples.",
    AFU, saisie=vrai_faux("V Corps spongieux souples | Corps spongieux rigides", "V Ponction-aspiration des corps caverneux | Sondage urinaire en première intention", "F Haut débit : forme la plus douloureuse | Bas débit : forme la plus douloureuse")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("derec-n3-bil1", "126-03", "signes", "Dysfonction érectile : bilan clinique", "multiple", 2,
    "Trouble de l’érection : que rechercher à l’interrogatoire et à l’examen ?",
    ["Érections matinales conservées", "Prise de la pression artérielle", "Examen des organes génitaux", "Toucher rectal après 50 ans"],
    ["Érection", "Bilan"],
    "Bilan",
    "Bilan clinique : interrogatoire (ancienneté, caractère situationnel, érections matinales, facteurs de risque cardiovasculaire, médicaments, symptômes urinaires, contexte psychologique et conjugal) ; examen : pression artérielle, pouls périphériques, examen des organes génitaux (Lapeyronie, testicules), caractères sexuels secondaires, toucher rectal après 50 ans ; biologie : glycémie, bilan lipidique, testostérone.",
    AFU, saisie=multiple("+Érections matinales conservées", "+Prise de la pression artérielle", "+Examen des organes génitaux", "+Toucher rectal après 50 ans", "Échographie testiculaire d’emblée", "Spermogramme systématique")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-126-01", "126-04", "medicaments", "Maladie de Lapeyronie", "unique", 7,
    "Lapeyronie : combien de temps attendre avant d’opérer ?",
    ["12 mois environ"],
    ["Plaque stable depuis 3 à 6 mois", "Phase douloureuse finie"],
    "Délai",
    "Plicature ou greffe. La collagénase n’est plus commercialisée en Europe depuis 2020.",
    ("Collège français des urologues · Référentiel, item 126 Trouble de l’érection", "https://www.urofrance.org"), saisie=unique("+12 mois environ", "6 semaines", "1 mois", "10 ans")))
C(Carte("v70-126-02", "126-06", "sante-publique", "Priapisme", "unique", 7,
    "Priapisme douloureux : au-delà de combien d’heures la nécrose menace-t-elle ?",
    ["4 à 6 heures"],
    ["Ponction des corps caverneux", "Injection d’alpha-stimulant"],
    "Durée",
    "Gaz du sang caverneux : acidose.",
    ("Collège français des urologues · Référentiel, item 126 Trouble de l’érection", "https://www.urofrance.org"), saisie=unique("+4 à 6 heures", "24 heures", "3 jours", "30 minutes")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-126-03", "126-02", "mecanismes", "Érection", "unique", 7,
    "Érection réflexe : quels segments médullaires ?",
    ["S2 à S4"],
    ["Parasympathique", "Nerfs érecteurs"],
    "Mécanisme",
    "Éjaculation : sympathique thoracolombaire.",
    ("Collège français des urologues · Référentiel, item 126 Trouble de l’érection", "https://www.urofrance.org"), saisie=unique("+S2 à S4", "C5 à T1", "T4 à T6", "L1 à L2")))
C(Carte("v71-126-01", "126-07", "complications", "Érection et cœur", "unique", 6,
    "Dysfonction érectile après 50 ans : quelle maladie peut-elle précéder de quelques années ?",
    ["Maladie coronaire"],
    ["Facteurs de risque vasculaire", "Dysfonction endothéliale"],
    "Maladie",
    "Les artères péniennes, plus fines, souffrent avant les coronaires. Il faut évaluer le risque cardiovasculaire avant de traiter.",
    ("AFU · Recommandations de prise en charge de la dysfonction érectile", "https://www.urofrance.org"), saisie=unique("+Maladie coronaire", "Maladie de Parkinson", "Cancer du rein", "Polyarthrite rhumatoïde")))
C(Carte("v71-126-02", "126-01", "medicaments", "Érection et médicaments", "unique", 5,
    "Hypertendu, trouble de l’érection apparu sous traitement : quelle classe suspecter ?",
    ["Bêtabloquants"],
    ["Iatrogénie", "Antihypertenseurs"],
    "Classe",
    "Bêtabloquants et diurétiques thiazidiques altèrent l’érection. Les sartans, IEC et inhibiteurs calciques sont neutres.",
    ("AFU · Recommandations de prise en charge de la dysfonction érectile", "https://www.urofrance.org"), saisie=unique("+Bêtabloquants", "Inhibiteurs calciques", "Sartans", "IEC")))
C(Carte("v71-126-03", "126-03", "scores", "Score IIEF-5", "unique", 7,
    "Score IIEF-5 : à partir de quelle valeur l’érection est-elle normale ?",
    ["22 sur 25"],
    ["Cinq questions", "Six derniers mois"],
    "Seuil",
    "De 22 à 25 : pas de dysfonction érectile. Plus le score est bas, plus le trouble est sévère.",
    ("AFU · Recommandations de prise en charge de la dysfonction érectile", "https://www.urofrance.org"), saisie=unique("+22 sur 25", "5 sur 25", "12 sur 25", "17 sur 25")))
C(Carte("v71-126-04", "126-04", "mecanismes", "Maladie de Lapeyronie", "unique", 7,
    "Maladie de Lapeyronie : quelle structure de la verge se fibrose ?",
    ["L’albuginée"],
    ["Plaque palpable", "Courbure"],
    "Structure",
    "Une plaque fibreuse de l’albuginée des corps caverneux tire la verge de son côté pendant l’érection.",
    ("Collège français des urologues · Référentiel, item 126 Trouble de l’érection", "https://www.urofrance.org"), saisie=unique("+L’albuginée", "L’urètre", "Le frein", "Le prépuce")))
C(Carte("v71-126-05", "126-02", "medicaments", "Tadalafil et nitrés", "unique", 8,
    "Après une prise de tadalafil : combien d’heures attendre avant un dérivé nitré ?",
    ["48 heures"],
    ["Demi-vie longue", "Risque de collapsus"],
    "Délai",
    "Demi-vie d’environ 17 heures : au moins 48 heures sans dérivé nitré après du tadalafil. L’association provoque une hypotension sévère.",
    ("EMA, résumé des caractéristiques du produit Cialis", "https://www.ema.europa.eu/en/medicines/human/EPAR/cialis"), saisie=unique("+48 heures", "2 heures", "6 heures", "12 heures")))
C(Carte("v71-126-06", "126-07", "medicaments", "Dysfonction érectile, 2e ligne", "unique", 6,
    "Dysfonction érectile, échec des inhibiteurs de la PDE5 : quelle molécule injecter localement ?",
    ["Alprostadil"],
    ["Intracaverneux", "Prostaglandine E1"],
    "Molécule",
    "L’alprostadil se donne en injection intracaverneuse ou en application urétrale. Il expose au priapisme.",
    ("AFU · Recommandations de prise en charge de la dysfonction érectile", "https://www.urofrance.org"), saisie=unique("+Alprostadil", "Toxine botulique", "Lidocaïne", "Yohimbine")))
C(Carte("v71-126-07", "126-04", "maladies", "Maladie de Lapeyronie", "unique", 5,
    "Plaque fibreuse palpable et érections douloureuses : quelle maladie de la verge ?",
    ["Maladie de Lapeyronie"],
    ["Homme de 50 à 60 ans", "Courbure acquise"],
    "Maladie",
    "Elle évolue en phase douloureuse, puis stable. On l’associe à la maladie de Dupuytren.",
    ("Collège français des urologues · Référentiel, item 126 Trouble de l’érection", "https://www.urofrance.org"), saisie=unique("+Maladie de Lapeyronie", "Maladie de Bowen", "Priapisme", "Balanite")))
C(Carte("v71-126-08", "126-04", "mecanismes", "Enveloppe des corps caverneux", "unique", 6,
    "Craquement pendant un rapport, verge en aubergine : quelle enveloppe s’est rompue ?",
    ["L’albuginée"],
    ["Corps caverneux", "Urgence chirurgicale"],
    "Enveloppe",
    "Cette gaine entoure les corps caverneux. On la suture en urgence pour éviter une courbure.",
    ("Collège français des urologues · Référentiel, item 126 Trouble de l’érection", "https://www.urofrance.org"), saisie=unique("+L’albuginée", "Le prépuce", "Le frein", "L’urètre spongieux")))
C(Carte("v71-126-09", "126-04", "prises-en-charge", "Quand opérer", "unique", 7,
    "Courbure de verge gênante : quel délai de stabilité exiger avant la chirurgie ?",
    ["Environ 12 mois"],
    ["Fin de la phase douloureuse", "Trois à six mois sans changement"],
    "Délai",
    "Opérer en phase active expose à une nouvelle courbure.",
    ("Collège français des urologues · Référentiel, item 126 Trouble de l’érection", "https://www.urofrance.org"), saisie=unique("+Environ 12 mois", "Environ 1 mois", "Environ 3 ans", "Aucun délai")))
C(Carte("v71-126-10", "126-07", "signes", "Le trouble sous bêtabloquant", "unique", 1,
    "Diabétique sous thiazidique et bêtabloquant : quel trouble sexuel est favorisé ?",
    ["Dysfonction érectile"],
    ["Atteinte de l’endothélium", "Bilan cardiovasculaire"],
    "Trouble",
    "Le risque cardiovasculaire doit être évalué.",
    ("AFU · Recommandations de prise en charge de la dysfonction érectile", "https://www.urofrance.org"), saisie=unique("+Dysfonction érectile", "Priapisme veineux prolongé", "Éjaculation précoce", "Maladie de La Peyronie")))
C(Carte("v71-126-11", "126-07", "maladies", "Avant le sildénafil", "unique", 1,
    "Avant un inhibiteur de la PDE5 : quelle maladie faut-il rechercher ?",
    ["Maladie coronaire"],
    ["Dérivés nitrés", "Test d’effort"],
    "Maladie",
    "L’association aux nitrés expose à une chute de tension grave.",
    ("AFU · Recommandations de prise en charge de la dysfonction érectile", "https://www.urofrance.org"), saisie=unique("+Maladie coronaire", "Hypertrophie bénigne de prostate", "Insuffisance rénale légère", "Maladie de Parkinson")))
C(Carte("v71-126-12", "126-07", "medicaments", "L’injection intime", "unique", 2,
    "Quelle prostaglandine s’injecte dans le corps caverneux ?",
    ["Alprostadil"],
    ["Auto-injection", "Risque de priapisme"],
    "Produit",
    "Une érection de plus de quatre heures impose les urgences.",
    ("AFU · Recommandations de prise en charge de la dysfonction érectile", "https://www.urofrance.org"), saisie=unique("+Alprostadil", "Misoprostol vaginal", "Dinoprostone", "Iloprost")))
C(Carte("v71-126-13", "126-03", "scores", "Cinq questions, une note", "unique", 2,
    "IIEF-5 : quelle note minimale écarte une dysfonction érectile ?",
    ["22 sur 25"],
    ["Cinq questions", "Six derniers mois"],
    "Note",
    "En dessous, on parle de trouble léger puis modéré.",
    ("AFU · Recommandations de prise en charge de la dysfonction érectile", "https://www.urofrance.org"), saisie=unique("+22 sur 25", "8 sur 25", "12 sur 25", "17 sur 25")))
C(Carte("v71-126-14", "126-04", "maladies", "Il s’est courbé avec l’âge", "unique", 2,
    "Lapeyronie : qu’est-ce qui la distingue d’une malformation de naissance ?",
    ["Une courbure acquise"],
    ["Après 50 ans", "Plaque palpable"],
    "Différence",
    "La chirurgie attend la phase stable.",
    ("Collège français des urologues · Référentiel, item 126 Trouble de l’érection", "https://www.urofrance.org"), saisie=unique("+Une courbure acquise", "Une courbure ventrale congénitale", "Un hypospadias", "Un frein court")))
C(Carte("v71-126-15", "126-05", "prises-en-charge", "Avant la fibrose", "unique", 6,
    "Priapisme ischémique : vers quelle prise en charge orienter ?",
    ["Urgence urologique"],
    ["Ponction des corps caverneux", "Avant 6 heures"],
    "Orientation",
    "Au-delà, l’impuissance définitive menace.",
    ("Collège français des urologues · Référentiel, item 126 Trouble de l’érection", "https://www.urofrance.org"), saisie=unique("+Urgence urologique", "Consultation de sexologie", "Avis psychiatrique différé", "Téléconsultation")))
C(Carte("v71-126-16", "126-05", "complications", "Une nuit sans détente", "unique", 4,
    "Drépanocytose : quelle urgence de la verge craindre ?",
    ["Le priapisme"],
    ["Plus de quatre heures", "Douleur"],
    "Urgence",
    "L’ischémie laisse une fibrose des corps caverneux.",
    ("Collège français des urologues · Référentiel, item 126 Trouble de l’érection", "https://www.urofrance.org"), saisie=unique("+Le priapisme", "La balanite", "Le phimosis", "La maladie de La Peyronie")))
C(Carte("v71-126-17", "126-05", "signes", "Noir comme du café", "unique", 5,
    "Aspect du sang aspiré noir dans un priapisme : quel mécanisme ?",
    ["Ischémique"],
    ["Douloureux", "Urgence avant 6 heures"],
    "Type",
    "À haut débit, le sang est rouge vif et l’érection moins douloureuse.",
    ("Collège français des urologues · Référentiel, item 126 Trouble de l’érection", "https://www.urofrance.org"), saisie=unique("+Ischémique", "Artériel", "Traumatique à haut débit", "Neurogène indolore")))
C(Carte("v71-126-18", "126-05", "medicaments", "Après la ponction", "unique", 5,
    "Priapisme ischémique persistant après ponction-aspiration : qu’injecter dans le corps caverneux ?",
    ["Un alpha-stimulant"],
    ["Étiléfrine ou phényléphrine", "Surveiller la tension"],
    "Injection",
    "Une chirurgie de dérivation vient ensuite.",
    ("Collège français des urologues · Référentiel, item 126 Trouble de l’érection", "https://www.urofrance.org"), saisie=unique("+Un alpha-stimulant", "Une prostaglandine", "Un anticoagulant", "Un anesthésique")))
