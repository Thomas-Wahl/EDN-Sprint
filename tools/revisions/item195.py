"""Item 195 · Artérite à cellules géantes et pseudo-polyarthrite rhizomélique."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

PNDS = ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf")
TAKA = ("PNDS Artérite de Takayasu", "https://has-sante.fr/jcms/p_3148994/fr/arterite-de-takayasu")

LOT = Lot(items=[195], theme={195: "rhumato"}, icone={195: "joint"}, etiquette={195: "Horton et PPR"})
C = LOT.cartes.append

C(Carte("acg-def", "195-01", "maladies", "Artérite à cellules géantes", "diagnosis", 2,
    "Céphalées récentes, claudication de la mâchoire et syndrome inflammatoire après 50 ans ?",
    ["Artérite à cellules géantes", "Maladie de Horton", "Horton", "ACG"],
    ["Vascularite des gros vaisseaux", "Femme de plus de 70 ans", "Artère temporale indurée"],
    "Vascularite du sujet âgé",
    "L’artérite à cellules géantes (Horton) est une vascularite des gros et moyens vaisseaux après 50 ans : céphalées, claudication de la mâchoire, artère temporale anormale, syndrome inflammatoire.",
    PNDS, precisions=[P("Âge minimal habituel ?", saisie=curseur("Âge", 50, 30, 80, 5, "ans"))]))
C(Carte("acg-signes", "195-04", "signes", "Signes céphaliques de l’ACG", "signs", 3,
    "Quels signes céphaliques évoquent une artérite à cellules géantes ?",
    ["Céphalées, hyperesthésie du cuir chevelu, claudication de la mâchoire"],
    ["Examen du pouls", "Altération de l’état général", "Fièvre possible"],
    "Clinique",
    "Céphalées inhabituelles, hyperesthésie du cuir chevelu, claudication de la mâchoire, artères temporales indurées et peu pulsatiles.",
    PNDS, saisie=multiple("+Céphalées récentes", "Hypoesthésie du cuir chevelu", "+Claudication de la mâchoire",
                          "+Artère temporale indurée", "Photophobie isolée", "Rhinorrhée")))
C(Carte("acg-oeil", "195-06", "complications", "Complication ophtalmologique de l’ACG", "recall", 2,
    "Complication redoutée de l’artérite à cellules géantes ?",
    ["Cécité", "Amaurose", "Perte visuelle", "NOIAA"],
    ["Neuropathie optique ischémique antérieure aiguë", "Neuropathie optique ischémique antérieure", "Urgence thérapeutique"],
    "Corticothérapie immédiate",
    "La neuropathie optique ischémique antérieure aiguë donne une cécité brutale, souvent définitive ; une amaurose transitoire ou une diplopie la précèdent souvent.",
    PNDS, precisions=[P("Mécanisme ?", saisie=unique("+Neuropathie optique ischémique antérieure", "Décollement de rétine", "Glaucome aigu"))]))
C(Carte("acg-urgence", "195-09", "prises-en-charge", "Corticothérapie sans attendre la biopsie", "truefalse", 3,
    "Suspicion d’ACG : vrai ou faux ?",
    ["Corticoïdes immédiats, sans attendre la biopsie"],
    ["Biopsie interprétable plusieurs jours après", "Dose plus forte si signes visuels"],
    "Urgence",
    "La corticothérapie débute dès la suspicion, sans attendre la biopsie qui reste interprétable plusieurs jours (voire semaines) après.",
    PNDS, saisie=vrai_faux("V La corticothérapie débute dès la suspicion | La corticothérapie attend la biopsie", "F Il faut attendre la biopsie pour traiter | Il ne faut pas attendre la biopsie pour traiter",
                           "V La biopsie reste interprétable après le début du traitement | La biopsie est ininterprétable dès le premier jour de traitement", "V Les signes visuels imposent une prise en charge urgente | Les signes visuels autorisent une consultation programmée")))
C(Carte("acg-dose", "195-09", "seuils", "Dose initiale de prednisone", "value", 4,
    "Dose initiale de prednisone dans l’ACG non compliquée ?",
    ["0,7 mg/kg/j", "0,7 mg/kg"],
    ["Dose selon le poids", "Plus si signes ophtalmologiques", "Décroissance sur 12 à 18 mois"],
    "Corticothérapie",
    "Prednisone environ 0,7 mg/kg/j dans la forme non compliquée (davantage, avec bolus, si atteinte visuelle), puis décroissance lente.",
    PNDS, saisie=curseur("Prednisone", 0.7, 0.1, 2, 0.1, "mg/kg/j")))
C(Carte("acg-bio", "195-07", "biologie", "Biologie de l’ACG", "recall", 2,
    "Anomalie biologique quasi constante dans l’ACG ?",
    ["Syndrome inflammatoire", "CRP élevée", "VS et CRP élevées"],
    ["Marqueurs de l’inflammation", "Hémogramme", "Thrombocytose"],
    "Biologie",
    "Un syndrome inflammatoire (CRP, VS) est quasi constant, souvent avec anémie inflammatoire et thrombocytose.",
    PNDS))
C(Carte("acg-confirm", "195-08", "imagerie", "Confirmation de l’ACG", "match", 4,
    "Associe chaque examen à ce qu’il montre dans l’ACG.",
    ["Biopsie : panartérite granulomateuse ; écho-doppler : signe du halo ; TEP : aortite"],
    ["Biopsie de l’artère temporale", "Écho-doppler des temporales", "TEP-TDM des gros vaisseaux"],
    "Examens",
    "La biopsie montre une panartérite granulomateuse avec cellules géantes ; l’écho-doppler un halo hypoéchogène ; le TEP-TDM une atteinte aortique.",
    PNDS, saisie=appariement(("Biopsie d’artère temporale", "Panartérite granulomateuse"),
                             ("Écho-doppler des temporales", "Signe du halo"),
                             ("TEP-TDM", "Atteinte de l’aorte"))))
C(Carte("acg-tocilizumab", "195-09", "medicaments", "Épargne cortisonique de l’ACG", "treatment", 5,
    "Biothérapie d’épargne cortisonique dans l’ACG ?",
    ["Tocilizumab", "Anti-IL-6", "Anti-récepteur de l’IL-6"],
    ["Rechutes ou corticodépendance", "Biothérapie injectable hebdomadaire"],
    "Épargne",
    "Le tocilizumab (anti-récepteur de l’IL-6) permet une épargne cortisonique en cas de rechute ou de corticodépendance.",
    PNDS))
C(Carte("ppr-def", "195-10", "maladies", "Pseudo-polyarthrite rhizomélique", "diagnosis", 2,
    "Douleurs inflammatoires bilatérales des épaules et du bassin après 50 ans ?",
    ["Pseudo-polyarthrite rhizomélique", "PPR"],
    ["Raideur matinale prolongée", "Syndrome inflammatoire", "Associée à l’ACG"],
    "Ceintures",
    "La PPR associe douleurs et raideur inflammatoires des ceintures scapulaire et pelvienne après 50 ans, avec syndrome inflammatoire.",
    PNDS, precisions=[P("Maladie associée à rechercher ?", ["Artérite à cellules géantes", "Horton", "ACG"])]))
C(Carte("ppr-ttt", "195-13", "seuils", "Corticothérapie de la PPR", "value", 4,
    "Dose initiale de prednisone dans la PPR isolée ?",
    ["15 mg/j", "12,5 à 25 mg/j"],
    ["Faible dose", "Réponse spectaculaire", "Absence de réponse : revoir le diagnostic"],
    "Traitement",
    "La PPR isolée répond à une faible dose de prednisone (12,5 à 25 mg/j) ; l’absence de réponse rapide doit faire reconsidérer le diagnostic.",
    PNDS, saisie=curseur("Prednisone", 15, 5, 60, 2.5, "mg/j")))
C(Carte("taka-def", "195-14", "maladies", "Artérite de Takayasu", "diagnosis", 4,
    "Vascularite des gros vaisseaux de la femme jeune, avec abolition des pouls ?",
    ["Artérite de Takayasu", "Takayasu", "Maladie de Takayasu"],
    ["Avant 40 ans", "Asymétrie tensionnelle", "Souffles vasculaires"],
    "Femme jeune",
    "L’artérite de Takayasu touche l’aorte et ses branches chez la femme jeune : abolition de pouls, asymétrie tensionnelle, souffles.",
    TAKA))
C(Carte("acg-ppr-tri", "195-05", "signes", "ACG ou PPR", "sort", 5,
    "Range chaque signe : plutôt ACG ou plutôt PPR ?",
    ["ACG : céphalées, claudication de la mâchoire ; PPR : douleurs des ceintures"],
    ["Souvent associées", "Syndrome inflammatoire commun"],
    "Deux maladies sœurs",
    "Céphalées, claudication de la mâchoire et signes visuels orientent vers l’ACG ; douleurs et raideur des ceintures vers la PPR.",
    PNDS, saisie=tri("Plutôt ACG", "Plutôt PPR", a=["Céphalées temporales", "Claudication de la mâchoire", "Amaurose transitoire"],
                     b=["Douleurs des épaules", "Raideur matinale du bassin", "Bursite sous-acromiale"])))

C(Carte("acg2-ppr-def", "195-02", "maladies", "Pseudo-polyarthrite rhizomélique", "truefalse", 2,
    "Pseudo-polyarthrite rhizomélique : vrai ou faux ?",
    ["Après 50 ans, douleurs inflammatoires bilatérales des ceintures, syndrome inflammatoire"],
    ["Raideur matinale", "Corticosensibilité"],
    "Ceintures",
    "PPR : rhumatisme inflammatoire du sujet de plus de 50 ans, avec douleurs et raideur inflammatoires bilatérales des ceintures scapulaire et pelvienne et du cou, raideur matinale prolongée (plus de 45 min), altération de l’état général possible, syndrome inflammatoire biologique, et réponse rapide à une corticothérapie à faible dose (environ 15 à 20 mg/j).",
    PNDS, saisie=vrai_faux("V Elle survient après 50 ans | Elle survient avant 30 ans", "V L’atteinte des ceintures est bilatérale | L’atteinte des ceintures est unilatérale", "F Les CPK sont élevées | Les CPK sont normales", "V La corticosensibilité est rapide | La corticosensibilité est lente et partielle")))
C(Carte("acg2-epid", "195-03", "sante-publique", "Épidémiologie de l’ACG et de la PPR", "truefalse", 2,
    "Épidémiologie de l’ACG et de la PPR : vrai ou faux ?",
    ["Après 50 ans, femmes, Europe du Nord ; association fréquente"],
    ["Pic vers 70-80 ans", "PPR dans 40 % des ACG"],
    "Sujet âgé",
    "ACG et PPR touchent exclusivement les plus de 50 ans (pic vers 70-80 ans), plus souvent les femmes (2 à 3 pour 1), surtout d’origine nord-européenne. La PPR est plus fréquente que l’ACG. Une PPR est présente chez environ 40 à 50 % des ACG, et une ACG chez environ 15 à 20 % des PPR.",
    PNDS, saisie=vrai_faux("V Elles surviennent après 50 ans | Elles surviennent avant 30 ans", "V Les femmes sont plus touchées | Les hommes sont plus touchés", "F Elles sont plus fréquentes en Afrique subsaharienne | Elles sont plus fréquentes en Europe du Nord", "V Les deux maladies sont souvent associées | Les deux maladies sont indépendantes")))
C(Carte("acg2-ppr-dd", "195-11", "maladies", "Diagnostics différentiels de la PPR", "multi", 2,
    "Diagnostics à éliminer devant un tableau de PPR ?",
    ["PR du sujet âgé, chondrocalcinose, myopathie, cancer, endocardite, hypothyroïdie"],
    ["CPK normales", "Auto-anticorps"],
    "Différentiels",
    "Différentiels : polyarthrite rhumatoïde à début rhizomélique du sujet âgé, chondrocalcinose, spondyloarthrite tardive, syndrome RS3PE, myopathies inflammatoires ou endocriniennes (CPK élevées, hypothyroïdie), cancers et myélome (forme paranéoplasique), infections (endocardite), autres vascularites.",
    PNDS, saisie=multiple("+Polyarthrite rhumatoïde du sujet âgé", "+Chondrocalcinose", "Hypothyroïdie", "+Myélome", "Maladie de Kawasaki", "Arthrite juvénile")))
C(Carte("acg2-examens", "195-12", "imagerie", "Examens au diagnostic d’ACG et de PPR", "match", 2,
    "Associe chaque examen à ce qu’il montre dans l’ACG ou la PPR.",
    ["Écho-doppler temporal : halo ; TEP : aortite ; échographie d’épaule : bursite"],
    ["Biopsie d’artère temporale", "VS et CRP"],
    "Imagerie",
    "Biologie : VS et CRP élevées, NFS (anémie inflammatoire, thrombocytose), CPK normales, TSH, électrophorèse des protéines, facteur rhumatoïde et anti-CCP négatifs. ACG : écho-doppler des artères temporales (signe du halo), biopsie d’artère temporale, TEP-scanner ou angioscanner (aortite). PPR : échographie des épaules (bursite sous-acromio-deltoïdienne, ténosynovite du long biceps).",
    PNDS, saisie=appariement(("Écho-doppler temporal", "Signe du halo"), ("TEP-scanner", "Aortite"), ("Échographie d’épaule", "Bursite sous-acromio-deltoïdienne"), ("CPK", "Normales"))))
C(Carte("acg2-takayasu", "195-15", "maladies", "Artérite de Takayasu", "truefalse", 2,
    "Artérite de Takayasu : vrai ou faux ?",
    ["Femme jeune, aorte et branches, abolition de pouls, asymétrie tensionnelle"],
    ["Avant 40 ans", "Claudication des membres supérieurs"],
    "Femme jeune",
    "Artérite de Takayasu : vascularite granulomateuse des gros vaisseaux (aorte et ses branches, artères pulmonaires) de la femme jeune (avant 40 ans), plus fréquente en Asie. Phase systémique (fièvre, altération de l’état général), puis phase occlusive : abolition ou asymétrie des pouls, asymétrie tensionnelle de plus de 10 mmHg, souffles vasculaires, claudication des membres supérieurs, HTA rénovasculaire, insuffisance aortique.",
    TAKA, saisie=vrai_faux("V Elle touche surtout la femme jeune | Elle touche surtout l’homme âgé", "V Une asymétrie tensionnelle est évocatrice | Une asymétrie tensionnelle est sans valeur", "F Elle touche surtout les artères de petit calibre | Elle touche surtout l’aorte et ses grosses branches", "V Une HTA rénovasculaire est possible | Une HTA rénovasculaire est impossible")))
C(Carte("acg2-histo", "195-16", "imagerie", "Anatomopathologie de l’ACG", "truefalse", 2,
    "Biopsie d’artère temporale : vrai ou faux ?",
    ["Panartérite granulomateuse à cellules géantes, segmentaire"],
    ["Biopsie d’au moins 1 cm", "Ne pas retarder les corticoïdes"],
    "Segmentaire",
    "ACG : panartérite segmentaire et focale avec infiltrat lymphocytaire et macrophagique, granulomes à cellules géantes, fragmentation de la limitante élastique interne. Les lésions étant segmentaires, la biopsie doit mesurer au moins 1 cm ; une biopsie normale n’élimine pas le diagnostic. Elle reste contributive plusieurs jours après le début des corticoïdes, qui ne doivent jamais être retardés. Takayasu : lésions similaires, rarement biopsiées (pièce opératoire).",
    PNDS, saisie=vrai_faux("V Les lésions sont segmentaires | Les lésions sont continues", "V Une biopsie normale n’exclut pas l’ACG | Une biopsie normale exclut l’ACG", "F Les corticoïdes attendent le résultat de la biopsie | Les corticoïdes n’attendent pas le résultat de la biopsie", "V La limitante élastique interne est fragmentée | La limitante élastique interne est intacte")))

LOT.combos += [
    ("Horton", ["acg-def", "acg-signes", "acg-bio", "acg-oeil", "acg-urgence", "acg-dose", "acg-confirm", "acg-tocilizumab"]),
    ("Ceintures et gros vaisseaux", ["ppr-def", "ppr-ttt", "acg-ppr-tri", "taka-def"]),
]

# --- variantes 2026-12 ---
C(Carte("acg-v2-oeil", "195-06", "complications", "Cécité de l’ACG", "single", 6,
    "Artérite à cellules géantes : mécanisme habituel de la cécité ?",
    ["Neuropathie optique ischémique"],
    ["Ciliaires postérieures", "Papille", "Irréversible"],
    "Artère ophtalmique",
    "Complications ophtalmologiques de l’ACG : amaurose transitoire puis cécité brutale par neuropathie optique ischémique antérieure aiguë (artères ciliaires postérieures), occlusion de l’artère centrale de la rétine, diplopie par paralysie oculomotrice. Corticothérapie en urgence (bolus IV si signes visuels).",
    PNDS, saisie=unique("+Neuropathie optique ischémique", "Décollement de rétine rhegmatogène", "Glaucome aigu", "Uvéite antérieure")))
C(Carte("acg-v2-signes", "195-04", "signes", "Signes de l’ACG", "truefalse", 6,
    "Signes de l’artérite à cellules géantes : vrai ou faux ?",
    ["Céphalées, claudication mandibulaire, artère indurée"],
    ["Tempe", "Mastication", "Pouls"],
    "Après 50 ans",
    "Signes de l’ACG : céphalées temporales récentes, hyperesthésie du cuir chevelu, claudication de la mâchoire, artère temporale indurée, sensible, peu ou pas pulsée, signes visuels, PPR associée, altération de l’état général, fièvre prolongée. Après 50 ans, syndrome inflammatoire.",
    PNDS, saisie=vrai_faux("V Une artère temporale indurée et peu pulsée est évocatrice | Une artère temporale souple et bien pulsée est évocatrice",
                           "V La claudication de la mâchoire oriente vers l’ACG | La claudication de la mâchoire oriente vers une migraine",
                           "F L’ACG touche surtout l’adulte jeune | L’ACG touche l’adulte après 50 ans")))
C(Carte("ppr-v2-clin", "195-10", "maladies", "Signes de la PPR", "single", 6,
    "Sujet de {65-80} ans, raideur matinale des épaules de plus d’une heure, CRP 60 : diagnostic ?",
    ["Pseudopolyarthrite rhizomélique"],
    ["Ceintures", "Bilatéral", "Corticosensible"],
    "Racine des membres",
    "Pseudopolyarthrite rhizomélique : après 50 ans, douleurs inflammatoires bilatérales des ceintures scapulaire et pelvienne, raideur matinale prolongée, syndrome inflammatoire, altération de l’état général. Rechercher une ACG associée. Corticosensibilité spectaculaire.",
    PNDS, saisie=unique("+Pseudopolyarthrite rhizomélique", "Capsulite rétractile", "Polymyosite", "Arthrose acromio-claviculaire bilatérale")))
C(Carte("acg-v2-def", "195-01", "maladies", "Définition de l’ACG", "single", 6,
    "Artérite à cellules géantes : type de vascularite ?",
    ["Vascularite des gros vaisseaux"],
    ["Aorte", "Granulome", "Carotide externe"],
    "Calibre",
    "ACG (maladie de Horton) : vascularite granulomateuse des gros vaisseaux (aorte et ses branches, surtout la carotide externe), après 50 ans. Takayasu : gros vaisseaux chez la femme jeune. Vaisseaux moyens : périartérite noueuse, Kawasaki. Petits vaisseaux : vascularites à ANCA, à complexes immuns.",
    PNDS, saisie=unique("+Vascularite des gros vaisseaux", "Vascularite des petits vaisseaux à ANCA", "Vascularite des vaisseaux moyens", "Vascularite à complexes immuns")))
C(Carte("ppr-v2-def", "195-02", "maladies", "Définition de la PPR", "truefalse", 6,
    "Définition de la pseudopolyarthrite rhizomélique : vrai ou faux ?",
    ["Après 50 ans, ceintures, inflammation"],
    ["Âge", "Épaules", "Biologie"],
    "Définition",
    "PPR : rhumatisme inflammatoire du sujet de plus de 50 ans, avec douleurs et raideur inflammatoires bilatérales des ceintures scapulaire et pelvienne, syndrome inflammatoire biologique (CRP, VS), parfois associée à une ACG.",
    PNDS, saisie=vrai_faux("V La PPR survient après 50 ans | La PPR survient avant 30 ans",
                           "V L’atteinte des ceintures est bilatérale | L’atteinte des ceintures est unilatérale",
                           "F La CRP est normale dans la PPR | La CRP est élevée dans la PPR")))
C(Carte("acg-w-oeil-amaur", "195-06", "complications", "Atteinte oculaire de l’ACG", "single", 6,
    "ACG avec amaurose transitoire d’un œil : conduite ?",
    ["Corticoïdes à forte dose en urgence"],
    ["Bolus", "Œil controlatéral", "Prévention"],
    "Menace visuelle",
    "Une amaurose transitoire, une diplopie ou une baisse visuelle au cours d’une ACG imposent une corticothérapie à forte dose immédiate (bolus IV de méthylprednisolone possible) pour protéger l’œil controlatéral.",
    PNDS, saisie=unique("+Corticoïdes à forte dose en urgence", "Aspirine isolée", "Biopsie d’abord", "Surveillance ophtalmologique rapprochée sans traitement")))
C(Carte("acg-w-oeil-diplo", "195-06", "signes", "Atteinte oculaire de l’ACG", "single", 6,
    "Sujet de {70-85} ans, céphalées récentes, diplopie transitoire : diagnostic à évoquer ?",
    ["Artérite à cellules géantes"],
    ["Céphalée", "Âge", "Vascularite"],
    "Ischémie oculomotrice",
    "Une diplopie (ischémie des nerfs oculomoteurs) chez un sujet de plus de 50 ans avec céphalées récentes doit faire évoquer une ACG : signe d’alerte annonçant parfois une cécité.",
    PNDS, saisie=unique("+Artérite à cellules géantes", "Myasthénie", "Migraine", "Sclérose en plaques débutante")))
C(Carte("acg-w-signes-claud", "195-04", "signes", "Signes de l’ACG", "single", 6,
    "Douleur des masséters à la mastication chez un sujet âgé : nom ?",
    ["Claudication de la mâchoire"],
    ["Mastication", "Ischémie", "Masséters"],
    "Signe spécifique",
    "La claudication de la mâchoire, très évocatrice d’ACG, associe douleur des masséters à la mastication cédant au repos. Autres signes : céphalées temporales, hyperesthésie du cuir chevelu, artère indurée.",
    PNDS, saisie=unique("+Claudication de la mâchoire", "Névralgie du trijumeau", "Arthrite temporomandibulaire", "Parotidite")))
C(Carte("acg-w-ppr-signe", "195-10", "signes", "Clinique de la PPR", "single", 6,
    "PPR : topographie des douleurs ?",
    ["Ceintures scapulaire et pelvienne"],
    ["Épaules", "Hanches", "Bilatéral"],
    "Racines des membres",
    "La PPR associe des douleurs inflammatoires bilatérales des ceintures scapulaire (quasi constante) et pelvienne, avec raideur matinale prolongée et syndrome inflammatoire, après 50 ans.",
    PNDS, saisie=unique("+Ceintures scapulaire et pelvienne", "Mains", "Pieds", "Rachis cervical et articulations temporomandibulaires")))
C(Carte("acg-w-def-age", "195-01", "maladies", "Définition de l’ACG", "single", 6,
    "Âge minimal habituel pour évoquer une artérite à cellules géantes ?",
    ["50 ans"],
    ["Seuil", "Âge", "Critère"],
    "Sujet âgé",
    "L’ACG est une vascularite des gros vaisseaux survenant après 50 ans (âge moyen 75 ans), touchant l’aorte et ses branches, surtout les artères temporales.",
    PNDS, saisie=unique("+50 ans", "20 ans", "35 ans", "80 ans révolus")))
C(Carte("acg-w-ppr-acg", "195-02", "maladies", "PPR et ACG", "single", 6,
    "PPR : proportion de patients ayant une ACG associée ?",
    ["Environ 15 à 20 %"],
    ["Association", "Biopsie", "Signes céphaliques"],
    "Chevauchement",
    "La PPR est associée à une ACG chez 15 à 20 % des patients ; la recherche de signes céphaliques et visuels est systématique, la biopsie n’est faite que s’ils existent.",
    PNDS, saisie=unique("+Environ 15 à 20 %", "Moins de 1 %", "Plus de 90 %", "Environ la moitié")))
C(Carte("acg-w-bio-vs", "195-07", "biologie", "Biologie de l’ACG", "single", 6,
    "ACG : anomalie hématologique fréquente associée au syndrome inflammatoire ?",
    ["Anémie inflammatoire"],
    ["Hémoglobine", "Ferritine", "Thrombocytose"],
    "Inflammation chronique",
    "L’ACG s’accompagne presque toujours d’un syndrome inflammatoire (CRP, VS), souvent d’une anémie inflammatoire, d’une thrombocytose et d’une cholestase anictérique.",
    PNDS, saisie=unique("+Anémie inflammatoire", "Polyglobulie", "Lymphocytose", "Éosinophilie massive")))
C(Carte("acg-w-bio-norm", "195-07", "biologie", "Biologie de l’ACG", "single", 6,
    "CRP normale chez un patient suspect d’ACG non traité : probabilité ?",
    ["Diagnostic peu probable"],
    ["Inflammation", "Sensibilité", "Rare"],
    "Valeur prédictive négative",
    "Une CRP normale en l’absence de traitement rend l’ACG peu probable (syndrome inflammatoire quasi constant), sans l’exclure formellement.",
    PNDS, saisie=unique("+Diagnostic peu probable", "Diagnostic confirmé", "Forme grave", "Signe d’atteinte oculaire")))
C(Carte("acg-w-ttt-duree", "195-09", "medicaments", "Traitement de l’ACG", "single", 6,
    "ACG : durée habituelle de la corticothérapie ?",
    ["Environ 12 à 24 mois"],
    ["Décroissance", "Rechute", "Sevrage"],
    "Traitement prolongé",
    "La corticothérapie de l’ACG dure en général 12 à 24 mois avec décroissance progressive ; prévention de l’ostéoporose, surveillance ; tocilizumab en épargne cortisonique.",
    PNDS, saisie=unique("+Environ 12 à 24 mois", "Une semaine", "Un mois", "Dix ans à dose pleine sans décroissance")))
C(Carte("acg-w-ppr-ttt", "195-13", "medicaments", "Traitement de la PPR", "single", 6,
    "PPR traitée par prednisone 15 mg/j : réponse attendue ?",
    ["Amélioration rapide en quelques jours"],
    ["Corticosensibilité", "Spectaculaire", "Diagnostic"],
    "Test thérapeutique",
    "La PPR répond de façon spectaculaire en quelques jours à une corticothérapie à faible dose (12,5-25 mg/j) ; une réponse incomplète doit faire reconsidérer le diagnostic.",
    PNDS, saisie=unique("+Amélioration rapide en quelques jours", "Pas d’effet", "Aggravation", "Effet retardé après six mois de traitement")))
C(Carte("acg-w-ddx", "195-05", "maladies", "Diagnostics différentiels de l’ACG", "single", 6,
    "Céphalées et syndrome inflammatoire chez un sujet âgé : différentiel infectieux à éliminer ?",
    ["Endocardite"],
    ["Hémocultures", "Souffle", "Fièvre"],
    "Infection",
    "Devant un tableau d’ACG, éliminer une infection (endocardite), une néoplasie, d’autres vascularites ; ne pas retarder les corticoïdes si une atteinte oculaire menace.",
    PNDS, saisie=unique("+Endocardite", "Migraine", "Sinusite chronique", "Névralgie d’Arnold")))
C(Carte("acg-w-ppr-ddx", "195-11", "maladies", "Diagnostics différentiels de la PPR", "single", 6,
    "Tableau de PPR avec arthrites périphériques et anti-CCP positifs : diagnostic ?",
    ["Polyarthrite rhumatoïde du sujet âgé"],
    ["Anticorps", "Mains", "Érosions"],
    "Rhumatisme inflammatoire",
    "Différentiels de la PPR : polyarthrite rhumatoïde du sujet âgé (anti-CCP), chondrocalcinose, myopathie, cancer, endocardite, hypothyroïdie, spondyloarthrite tardive.",
    PNDS, saisie=unique("+Polyarthrite rhumatoïde du sujet âgé", "Arthrose", "Goutte", "Fibromyalgie avec douleurs diffuses chroniques")))
C(Carte("acg-w-taka", "195-15", "maladies", "Artérite de Takayasu", "single", 6,
    "Femme jeune, asymétrie tensionnelle et pouls radial aboli : diagnostic ?",
    ["Artérite de Takayasu"],
    ["Aorte", "Sténoses", "Femme jeune"],
    "Vascularite des gros vaisseaux",
    "L’artérite de Takayasu, vascularite des gros vaisseaux de la femme jeune (< 40 ans), atteint l’aorte et ses branches : abolition de pouls, asymétrie tensionnelle, souffles, claudication des membres supérieurs.",
    TAKA, saisie=unique("+Artérite de Takayasu", "Artérite à cellules géantes", "Maladie de Kawasaki", "Périartérite noueuse")))
C(Carte("acg-w-confirm-tep", "195-08", "imagerie", "Examens de l’ACG", "single", 6,
    "ACG : examen montrant une aortite ?",
    ["TEP-scanner au FDG"],
    ["Fixation", "Gros vaisseaux", "Métabolisme"],
    "Atteinte aortique",
    "Le TEP-scanner (ou angioscanner) recherche une atteinte de l’aorte et de ses branches ; l’écho-doppler des artères temporales montre le signe du halo ; la biopsie montre une panartérite granulomateuse.",
    PNDS, saisie=unique("+TEP-scanner au FDG", "Radiographie thoracique", "ECG", "Échographie abdominale")))
C(Carte("acg-w-exam-halo", "195-12", "imagerie", "Examens de l’ACG", "single", 6,
    "Écho-doppler des artères temporales dans l’ACG : signe recherché ?",
    ["Signe du halo"],
    ["Paroi", "Épaississement", "Hypoéchogène"],
    "Œdème pariétal",
    "Le signe du halo (épaississement pariétal hypoéchogène circonférentiel) à l’écho-doppler temporal est très évocateur d’ACG et peut remplacer la biopsie en centre expert.",
    PNDS, saisie=unique("+Signe du halo", "Signe de la cible", "Calcifications diffuses", "Anévrisme")))
C(Carte("acg-w-histo-segm", "195-16", "methodologie", "Biopsie d’artère temporale", "single", 6,
    "Biopsie d’artère temporale : pourquoi prélever au moins 1 cm ?",
    ["Atteinte segmentaire"],
    ["Longueur", "Faux négatif", "Discontinu"],
    "Lésions focales",
    "L’atteinte de l’ACG est segmentaire et focale : une biopsie d’au moins 1 cm limite les faux négatifs ; elle peut être faite jusqu’à 2 semaines après le début des corticoïdes.",
    PNDS, saisie=unique("+Atteinte segmentaire", "Risque hémorragique", "Facilité technique", "Obligation médico-légale avant la corticothérapie")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("acg-x-oe1", "195-06", "complications", "ACG oculaire", "multi", 4,
    "Artérite à cellules géantes : complications ophtalmologiques ?",
    ["Neuropathie optique ischémique antérieure", "Occlusion de l’artère centrale de la rétine", "Diplopie"],
    ["Cécité", "Artères ciliaires", "Oculomoteur"],
    "Urgence",
    "Complications ophtalmologiques de l’ACG : neuropathie optique ischémique antérieure aiguë (artères ciliaires postérieures), occlusion de l’artère centrale de la rétine, diplopie par paralysie oculomotrice. Amaurose transitoire et diplopie la précèdent souvent.",
    PNDS, saisie=multiple("+Neuropathie optique ischémique antérieure", "+Occlusion de l’artère centrale de la rétine", "+Diplopie", "Glaucome chronique à angle ouvert", "Kératocône")))
C(Carte("acg-x-oe2", "195-06", "prises-en-charge", "ACG avec signes visuels", "truefalse", 5,
    "ACG avec signes visuels : vrai ou faux ?",
    ["Vrai"],
    ["Délai", "Méthylprednisolone", "Biopsie"],
    "Urgence",
    "Une amaurose, une diplopie ou une baisse visuelle au cours d’une ACG imposent une corticothérapie à forte dose immédiate (bolus IV de méthylprednisolone possible), sans attendre la biopsie.",
    PNDS, saisie=vrai_faux("V La corticothérapie n’attend pas la biopsie | La corticothérapie attend le résultat de la biopsie",
                          "V Des bolus IV sont possibles | Les bolus IV sont contre-indiqués",
                          "V L’amaurose transitoire annonce parfois une cécité | L’amaurose transitoire est bénigne")))
C(Carte("acg-x-oe3", "195-06", "signes", "Diplopie du sujet âgé", "single", 5,
    "Plus de 50 ans, céphalées récentes et diplopie : diagnostic à évoquer d’abord ?",
    ["Artérite à cellules géantes"],
    ["VS", "Temporale", "Âge"],
    "Ischémie",
    "Une diplopie chez un sujet de plus de 50 ans avec céphalées récentes doit faire évoquer une ACG (ischémie des nerfs oculomoteurs) : CRP, corticothérapie urgente.",
    PNDS, saisie=unique("+Artérite à cellules géantes", "Migraine avec aura", "Myasthénie oculaire", "Sclérose en plaques de forme tardive")))
C(Carte("acg-x-oe4", "195-06", "mecanismes", "Mécanisme de la cécité", "single", 6,
    "ACG : artères dont l’occlusion cause la neuropathie optique ischémique ?",
    ["Artères ciliaires postérieures"],
    ["Nerf optique", "Papille", "Ophtalmique"],
    "Vascularisation",
    "La neuropathie optique ischémique antérieure aiguë de l’ACG résulte de l’occlusion des artères ciliaires postérieures, branches de l’artère ophtalmique.",
    PNDS, saisie=unique("+Artères ciliaires postérieures", "Artère cérébrale moyenne", "Artère vertébrale", "Artère carotide externe homolatérale")))
C(Carte("acg-x-oe5", "195-06", "medicaments", "Corticothérapie de l’ACG", "match", 5,
    "Associez la forme d’ACG à la corticothérapie initiale.",
    ["Sans signe visuel : 0,7 mg/kg/j", "Avec signes visuels : bolus IV"],
    ["Dose", "Cortisone", "Urgence"],
    "Posologie",
    "ACG sans complication : prednisone environ 0,7 mg/kg/j ; avec signes visuels : bolus IV de méthylprednisolone puis relais oral à 1 mg/kg/j ; décroissance progressive.",
    PNDS, saisie=appariement(("ACG sans signe visuel", "Prednisone 0,7 mg/kg/j"), ("ACG avec signes visuels", "Bolus IV de méthylprednisolone"), ("Pseudopolyarthrite rhizomélique isolée", "Prednisone 12,5 à 25 mg/j"))))

# --- couverture 2026-12 (vague 2) ---
C(Carte("ppr-y-cl1", "195-10", "signes", "Tableau de PPR", "multi", 4,
    "Signes cliniques de la pseudo-polyarthrite rhizomélique ?",
    ["Douleurs des ceintures", "Raideur matinale prolongée", "Altération de l’état général"],
    ["Épaules", "Matin", "Asthénie"],
    "Clinique",
    "La PPR associe, après 50 ans, des douleurs inflammatoires bilatérales des ceintures scapulaire et pelvienne, une raideur matinale prolongée, une altération de l’état général et un syndrome inflammatoire ; corticosensibilité spectaculaire.",
    PNDS, saisie=multiple("+Douleurs des ceintures", "+Raideur matinale prolongée", "+Altération de l’état général", "Synovites des interphalangiennes distales", "Éruption en aile de papillon")))
C(Carte("ppr-y-cl2", "195-10", "maladies", "ACG associée", "single", 5,
    "PPR : maladie associée à rechercher systématiquement à l’interrogatoire ?",
    ["Artérite à cellules géantes"],
    ["Céphalées", "Claudication", "Vision"],
    "Association",
    "La PPR est associée à une artérite à cellules géantes (Horton) dans environ 15-20 % des cas : rechercher céphalées, claudication de la mâchoire, troubles visuels, hyperesthésie du cuir chevelu.",
    PNDS, saisie=unique("+Artérite à cellules géantes", "Spondyloarthrite axiale", "Polyarthrite psoriasique", "Goutte polyarticulaire chronique tophacée")))
C(Carte("ppr-y-cl3", "195-10", "signes", "Corticosensibilité", "truefalse", 5,
    "Pseudo-polyarthrite rhizomélique : vrai ou faux ?",
    ["Vrai"],
    ["Réponse", "Âge", "Inflammation"],
    "Diagnostic",
    "La PPR survient après 50 ans, avec un syndrome inflammatoire quasi constant ; la réponse rapide et spectaculaire à une corticothérapie à faible dose est un argument diagnostique.",
    PNDS, saisie=vrai_faux("V La réponse à une faible dose de corticoïdes est spectaculaire | La réponse aux corticoïdes est lente et partielle",
                           "V Elle survient après 50 ans | Elle survient surtout avant 30 ans",
                           "V Le syndrome inflammatoire est quasi constant | Le syndrome inflammatoire est rare")))
C(Carte("ppr-y-cl4", "195-10", "signes", "Raideur matinale", "single", 4,
    "PPR : durée typique de la raideur matinale ?",
    ["Plus de 45 minutes"],
    ["Réveil", "Dérouillage", "Prolongée"],
    "Raideur",
    "La raideur matinale de la PPR est prolongée, de plus de 45 minutes (critère de classification ACR/EULAR 2012), aux épaules et aux hanches.",
    PNDS, saisie=unique("+Plus de 45 minutes", "Moins de 5 minutes au lever", "Surtout en fin de journée", "Moins de 10 minutes")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("acg-z-decr", "195-09", "medicaments", "Décroissance des corticoïdes", "truefalse", 5,
    "Corticothérapie de l’ACG : vrai ou faux ?",
    ["Décroissance lente, mesures associées"],
    ["Durée", "Os", "Rechute"],
    "Corticothérapie prolongée",
    "Dose d’attaque 0,7 mg/kg/j (1 mg/kg si signes visuels) pendant 2 à 4 semaines, puis décroissance lente sur 12 à 24 mois ; prévention de l’ostéoporose, surveillance (glycémie, PA) ; tocilizumab en épargne cortisonique en cas de rechute.",
    PNDS, saisie=vrai_faux("V La dose est diminuée lentement après 2 à 4 semaines | La dose est arrêtée brutalement dès la normalisation de la CRP",
                           "V La prévention de l’ostéoporose est associée | La prévention de l’ostéoporose est inutile dans l’ACG",
                           "V Le tocilizumab permet une épargne cortisonique en cas de rechute | Le tocilizumab remplace d’emblée les corticoïdes")))
C(Carte("acg-z-visuel", "195-09", "medicaments", "ACG avec signes visuels", "single", 5,
    "ACG avec amaurose transitoire : traitement initial ?",
    ["Bolus de méthylprednisolone IV"],
    ["Urgence", "Cécité", "Hospitalisation"],
    "Forme compliquée",
    "En cas de signes visuels, bolus de méthylprednisolone IV (500 mg à 1 g/j pendant 3 jours) puis relais oral à 1 mg/kg/j ; sans attendre la biopsie. Le risque principal est la cécité définitive.",
    PNDS, saisie=unique("+Bolus de méthylprednisolone IV", "Prednisone 0,3 mg/kg/j par voie orale", "Aspirine à faible dose en attendant la biopsie", "Méthotrexate en monothérapie hebdomadaire")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("acg-u-def1", "195-01", "maladies", "Définition de l’ACG", "single", 4,
    "Artérite à cellules géantes avec signes visuels : quand débuter la corticothérapie ?",
    ["Immédiatement, sans attendre la biopsie"],
    ["Cécité", "Bolus", "Urgence"],
    "Délai",
    "ACG avec signes visuels : urgence ophtalmologique, corticothérapie immédiate (bolus de méthylprednisolone possible) sans attendre la biopsie, qui reste interprétable plusieurs jours après le début du traitement.",
    PNDS, saisie=unique("+Immédiatement, sans attendre la biopsie", "Après le résultat histologique", "Après l’écho-doppler temporal", "Après une semaine d’essai d’AINS à dose pleine")))
C(Carte("acg-u-def2", "195-01", "scores", "Critères de l’ACG", "multi", 5,
    "ACG : éléments des critères de classification ?",
    ["Âge ≥ 50 ans", "Artère temporale anormale", "Claudication de la mâchoire", "VS ou CRP élevée"],
    ["Âge", "Palpation", "Mastication", "Biologie"],
    "Classification",
    "Éléments de classification de l’ACG : âge ≥ 50 ans, céphalée récente, artère temporale anormale (indurée, peu pulsatile), claudication de la mâchoire, syndrome inflammatoire, biopsie ou imagerie compatible.",
    PNDS, saisie=multiple("Âge ≥ 30 ans", "+Artère temporale anormale", "+Claudication de la mâchoire", "+VS ou CRP élevée", "ANCA positifs", "Asthme tardif")))
C(Carte("acg-u-sig1", "195-04", "signes", "Claudication de la mâchoire", "single", 4,
    "Sujet de {70-85} ans, douleur des masséters en mâchant, cédant au repos : évoquer ?",
    ["Artérite à cellules géantes"],
    ["Mastication", "Temporale", "VS"],
    "Signe spécifique",
    "La claudication de la mâchoire associe douleur des masséters à la mastication cédant au repos ; très évocatrice d’ACG, avec céphalées, artères temporales indurées peu pulsatiles, altération de l’état général, fièvre prolongée et syndrome inflammatoire.",
    PNDS, saisie=unique("+Artérite à cellules géantes", "Dysfonction de l’articulation temporo-mandibulaire", "Névralgie du trijumeau", "Abcès dentaire")))
C(Carte("acg-u-sig2", "195-04", "signes", "Signes généraux de l’ACG", "truefalse", 5,
    "ACG : vrai ou faux ?",
    ["AEG, fièvre prolongée possibles"],
    ["Inflammation", "Sujet âgé", "Température"],
    "Signes généraux",
    "L’ACG peut se révéler par une altération de l’état général ou une fièvre prolongée inexpliquée du sujet âgé, avec syndrome inflammatoire ; les artères temporales sont indurées et peu pulsatiles.",
    PNDS, saisie=vrai_faux("V Une fièvre prolongée inexpliquée peut la révéler | Une fièvre écarte une ACG",
                           "V Les artères temporales sont peu pulsatiles | Les artères temporales sont hyperpulsatiles",
                           "V Un syndrome inflammatoire est habituel | La CRP est normale dans la majorité des cas")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("acg-s-bio1", "195-07", "biologie", "Bilan hépatique", "single", 6,
    "ACG : anomalie hépatique biologique possible ?",
    ["Cholestase anictérique"],
    ["Phosphatases alcalines", "GGT", "Inflammation"],
    "Biologie",
    "ACG : syndrome inflammatoire quasi constant (une CRP normale chez un patient non traité rend le diagnostic peu probable sans l’exclure formellement), anémie inflammatoire, thrombocytose, parfois cholestase anictérique.",
    PNDS, saisie=unique("+Cholestase anictérique", "Cytolyse à 50 fois la normale", "Ictère hémolytique", "Hyperbilirubinémie libre")))
C(Carte("acg-s-bio2", "195-07", "biologie", "Plaquettes", "single", 5,
    "ACG : anomalie plaquettaire fréquente ?",
    ["Thrombocytose"],
    ["Réactionnelle", "Inflammation", "NFS"],
    "Biologie",
    "La thrombocytose réactionnelle accompagne fréquemment le syndrome inflammatoire de l’ACG, avec une anémie inflammatoire.",
    PNDS, saisie=unique("+Thrombocytose", "Thrombopénie", "Plaquettes géantes", "Agrégation abolie")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("ppr-j-def1", "195-02", "maladies", "PPR : définition", "single", 4,
    "Pseudo-polyarthrite rhizomélique : âge minimal du critère classique ?",
    ["Plus de 50 ans"],
    ["Ceintures", "VS élevée"],
    "Notion",
    "La PPR touche le sujet de plus de 50 ans : douleurs inflammatoires bilatérales des ceintures scapulaire et pelvienne, syndrome inflammatoire, réponse rapide à une corticothérapie à faible dose (≈ 15-20 mg/j de prednisone).",
    PNDS, saisie=unique("+Plus de 50 ans", "Plus de 30 ans", "Plus de 70 ans", "Moins de 40 ans")))
C(Carte("ppr-j-def2", "195-02", "maladies", "PPR : réponse aux corticoïdes", "truefalse", 5,
    "Pseudo-polyarthrite rhizomélique : vrai ou faux ?",
    ["Corticosensibilité rapide à faible dose"],
    ["Prednisone", "Quelques jours"],
    "Critère",
    "Une amélioration nette en quelques jours sous prednisone ≈ 15-20 mg/j est attendue ; son absence doit faire reconsidérer le diagnostic. Une altération de l’état général est possible.",
    PNDS, saisie=vrai_faux("V L’amélioration sous 15-20 mg/j de prednisone est rapide | L’amélioration sous 15-20 mg/j de prednisone demande plusieurs mois",
                          "V Une altération de l’état général est possible | Une altération de l’état général écarte le diagnostic",
                          "F Les douleurs touchent surtout les petites articulations distales | Les douleurs touchent surtout les ceintures")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("acg-g-ddx1", "195-05", "maladies", "ACG : différentiel", "multi", 5,
    "Diagnostics différentiels de l’artérite à cellules géantes ?",
    ["Endocardite", "Cancer", "Autre vascularite"],
    ["Céphalées", "Âge"],
    "Différentiel",
    "Devant céphalées et syndrome inflammatoire du sujet âgé : éliminer infection (endocardite, tuberculose), cancer ou hémopathie, autres vascularites (Takayasu, vascularites à ANCA), névralgie, glaucome ; ne pas retarder les corticoïdes si une atteinte oculaire menace.",
    PNDS, saisie=multiple("+Endocardite", "+Cancer", "+Autre vascularite", "Migraine de l’adolescent", "Céphalée de tension du sujet jeune")))
C(Carte("acg-g-ppr1", "195-11", "maladies", "PPR : RS3PE", "single", 6,
    "Sujet âgé, œdèmes prenant le godet du dos des mains, synovite : diagnostic ?",
    ["Syndrome RS3PE"],
    ["Corticosensible", "Séronégatif"],
    "Différentiel",
    "Diagnostics différentiels de la PPR : PR du sujet âgé (anti-CCP), chondrocalcinose, spondyloarthrite tardive, syndrome RS3PE (synovite œdémateuse des mains), myopathie, hypothyroïdie, cancer, endocardite.",
    PNDS, saisie=unique("+Syndrome RS3PE", "Goutte tophacée", "Sclérodermie systémique", "Algodystrophie")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("ppr-f-ttt1", "195-13", "maladies", "PPR : absence de réponse", "single", 6,
    "PPR présumée sans amélioration après 1 semaine de prednisone 15 mg/j : conduite ?",
    ["Reconsidérer le diagnostic"],
    ["Corticosensibilité", "Test"],
    "Réponse",
    "La PPR répond de façon spectaculaire en quelques jours à une corticothérapie à faible dose (12,5-25 mg/j) ; l’absence de réponse rapide doit faire reconsidérer le diagnostic (PR à début rhizomélique, néoplasie, infection, Horton associé) ; décroissance lente sur 1 à 2 ans.",
    PNDS, saisie=unique("+Reconsidérer le diagnostic", "Doubler la dose de prednisone", "Ajouter du méthotrexate", "Prolonger sans changer")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("taka-d-ex1", "195-08", "imagerie", "Takayasu : imagerie", "single", 4,
    "Maladie de Takayasu : examen de confirmation ?",
    ["Angio-IRM ou angioscanner de l’aorte"],
    ["Branches", "Paroi"],
    "Imagerie",
    "Takayasu : angio-IRM ou angioscanner de l’aorte et de ses branches (épaississement pariétal, sténoses, anévrismes) ; TEP au FDG pour l’activité.",
    TAKA, saisie=unique("+Angio-IRM ou angioscanner de l’aorte", "Biopsie d’artère temporale", "Électromyogramme", "Fibroscopie bronchique")))
C(Carte("acg-d-ex2", "195-12", "imagerie", "PPR : échographie", "single", 5,
    "Pseudo-polyarthrite rhizomélique : signe échographique de l’épaule ?",
    ["Ténosynovite du long biceps"],
    ["Bourse", "Ceinture"],
    "Épaule",
    "Échographie : bursite sous-acromio-deltoïdienne, ténosynovite du long biceps, synovite gléno-humérale.",
    PNDS, saisie=unique("+Ténosynovite du long biceps", "Rupture du sus-épineux", "Calcification du sous-scapulaire", "Luxation acromio-claviculaire")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("vgv-m-tak1", "195-14", "maladies", "Artérite de Takayasu", "multiple", 5,
    "Takayasu : éléments ?",
    ["Femme jeune", "Aorte et ses branches", "Abolition de pouls", "Asymétrie tensionnelle"],
    ["Gros vaisseaux", "Souffles"],
    "Définition",
    "Artérite de Takayasu : vascularite des gros vaisseaux touchant l’aorte et ses branches chez la femme jeune (< 40 ans) : abolition de pouls, asymétrie tensionnelle, souffles, claudication des membres supérieurs.",
    TAKA, saisie=multiple("+Femme jeune", "+Aorte et ses branches", "+Abolition de pouls", "+Asymétrie tensionnelle", "Homme de plus de 70 ans", "Artères rénales seules")))
C(Carte("vgv-m-tak2", "195-14", "maladies", "Takayasu ou Horton", "match", 5,
    "Associer vascularite des gros vaisseaux et terrain",
    ["Associer"],
    ["Âge", "Aorte"],
    "Terrains",
    "Takayasu : femme jeune (< 40 ans). Artérite à cellules géantes (Horton) : sujet de plus de 50 ans, céphalées, claudication de la mâchoire, risque de cécité.",
    TAKA, saisie=appariement(("Takayasu", "Femme de 25 ans"), ("Horton", "Sujet de plus de 50 ans"), ("Claudication de la mâchoire", "Horton"))))

# --- couverture 2026-12 (vague 16) ---
C(Carte("acg-r-tak1", "195-15", "maladies", "Artérite de Takayasu", "truefalse", 4,
    "Takayasu, terrain et phases : vrai ou faux ?",
    ["Évaluer"],
    ["Asie", "Occlusion"],
    "Généralités",
    "Vascularite des gros vaisseaux de la femme jeune, plus fréquente en Asie ; phase systémique (altération de l’état général, fièvre) puis phase occlusive (claudication des membres supérieurs, asymétrie tensionnelle, abolition des pouls, souffles).",
    TAKA, saisie=vrai_faux("V Femme jeune | Homme de plus de 50 ans", "V Claudication des membres supérieurs | Claudication de la mâchoire typique", "V Phase systémique puis occlusive | Phase occlusive puis systémique")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("acg-i-bat1", "195-16", "biologie", "Biopsie d’artère temporale", "multiple", 4,
    "Biopsie d’artère temporale dans l’ACG : règles ?",
    ["Longueur d’au moins 1 cm", "Possible jusqu’à 2 semaines sous corticoïdes", "Ne retarde pas les corticoïdes", "Panartérite focale"],
    ["Faux négatif", "Infiltrat"],
    "BAT",
    "BAT : panartérite focale et segmentaire avec infiltrat lymphocytaire, cellules géantes, rupture de la limitante élastique interne ; une biopsie d’au moins 1 cm limite les faux négatifs ; elle reste contributive jusqu’à 2 semaines après le début des corticoïdes, qui ne doivent pas être retardés. Takayasu : histologie rarement accessible.",
    PNDS, saisie=multiple("+Longueur d’au moins 1 cm", "+Possible jusqu’à 2 semaines sous corticoïdes", "+Ne retarde pas les corticoïdes", "+Panartérite focale", "Corticoïdes après le résultat histologique", "Biopsie négative excluant le diagnostic")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("acg-a-epi1", "195-03", "sante-publique", "ACG et PPR : épidémiologie", "truefalse", 3,
    "Artérite à cellules géantes et PPR : vrai ou faux ?",
    ["Évaluer"],
    ["Âge", "Femme"],
    "Épidémiologie",
    "Après 50 ans, pic vers 70-80 ans, sex-ratio de 2 à 3 femmes pour 1 homme. Une PPR est présente chez environ 40 à 50 % des ACG et une ACG chez environ 15 à 20 % des PPR. La PPR est 2 à 3 fois plus fréquente que l’ACG.",
    PNDS, saisie=vrai_faux("V PPR chez 40-50 % des ACG | PPR chez 2 % des ACG", "V Pic vers 70-80 ans | Pic vers 30-40 ans", "V Prédominance féminine | Prédominance masculine")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("acg-c-def1", "195-01", "maladies", "Artérite à cellules géantes", "truefalse", 3,
    "Artérite à cellules géantes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Céphalées", "Âgé"],
    "Définition",
    "Vascularite des gros et moyens vaisseaux après 50 ans, touchant surtout la carotide externe (artère temporale) et l’aorte, avec syndrome inflammatoire ; biopsie d’artère temporale qui reste interprétable plusieurs jours après le début du traitement ; bolus de méthylprednisolone possible si atteinte visuelle.",
    PNDS, saisie=vrai_faux("V Après 50 ans | Avant 30 ans", "V Biopsie interprétable après traitement débuté | Biopsie ininterprétable dès la 1re prise", "V Carotide externe surtout | Artères rénales surtout")))
C(Carte("acg-c-def2", "195-01", "maladies", "Calibre des vaisseaux et vascularite", "match", 3,
    "Vascularite et calibre des vaisseaux : appariez.",
    ["Appariement"],
    ["Classification", "Artères"],
    "Chapel Hill",
    "Gros vaisseaux : artérite à cellules géantes (après 50 ans), Takayasu (femme jeune). Moyens vaisseaux : périartérite noueuse, Kawasaki. Petits vaisseaux : vascularites à ANCA, vascularite à IgA.",
    PNDS, saisie=appariement(("Artérite à cellules géantes", "Gros vaisseaux après 50 ans"), ("Takayasu", "Gros vaisseaux de la femme jeune"), ("Périartérite noueuse", "Moyens vaisseaux"))))
C(Carte("acg-c-def3", "195-01", "prises-en-charge", "Biopsie et corticoïdes", "unique", 3,
    "Suspicion d’ACG : faut-il attendre la biopsie pour traiter ?",
    ["Non, corticoïdes immédiats"],
    ["Cécité", "Urgence"],
    "Conduite",
    "Les corticoïdes sont débutés sans attendre ; la biopsie reste interprétable plusieurs jours après le début du traitement ; bolus de méthylprednisolone possible si signes visuels.",
    PNDS, saisie=unique("+Non, corticoïdes immédiats", "Oui, sinon biopsie faussée", "Oui, attendre 3 mois", "Non, aspirine d’abord")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("acg-p-bio1", "195-07", "biologie", "Biologie de l’artérite à cellules géantes", "multiple", 3,
    "Artérite à cellules géantes : anomalies biologiques fréquentes ?",
    ["CRP élevée", "Anémie inflammatoire", "Thrombocytose"],
    ["Inflammation", "Sujet âgé"],
    "Biologie",
    "Syndrome inflammatoire quasi constant (VS, CRP, fibrinogène élevés), anémie inflammatoire, thrombocytose, parfois cholestase anictérique ; une CRP normale rend le diagnostic peu probable.",
    PNDS, saisie=multiple("+CRP élevée", "+Anémie inflammatoire", "+Thrombocytose", "Hyperéosinophilie majeure", "Hypocalcémie")))
C(Carte("acg-p-bio2", "195-07", "biologie", "Bilan hépatique et ACG", "unique", 4,
    "Artérite à cellules géantes : anomalie hépatique possible ?",
    ["Cholestase anictérique"],
    ["Inflammation", "Foie"],
    "Biologie",
    "Une cholestase anictérique modérée (phosphatases alcalines, GGT) est fréquente au cours de l’artérite à cellules géantes et régresse sous corticoïdes.",
    PNDS, saisie=unique("+Cholestase anictérique", "Cytolyse à plus de 20 fois la normale", "Insuffisance hépatocellulaire", "Hyperbilirubinémie libre")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("acg-q2-dd1", "195-05", "prises-en-charge", "Artérite à cellules géantes : différentiels", "truefalse", 3,
    "Suspicion d’artérite à cellules géantes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Artère", "Vision"],
    "Différentiels",
    "Devant un syndrome inflammatoire du sujet âgé, éliminer une infection (endocardite, tuberculose), une néoplasie, une autre vascularite. Les signes visuels orientent vers l’ACG : ne pas retarder les corticoïdes si une atteinte oculaire menace (la biopsie reste interprétable quelques jours).",
    PNDS, saisie=vrai_faux("V Signes visuels : corticoïdes sans délai | Signes visuels : attendre la biopsie", "V Endocardite à éliminer | Endocardite sans rapport", "V Biopsie interprétable quelques jours après | Biopsie ininterprétable après 1 dose")))
C(Carte("acg-q2-ppr1", "195-11", "maladies", "PPR : différentiels", "multiple", 3,
    "Pseudopolyarthrite rhizomélique : diagnostics différentiels ?",
    ["Polyarthrite rhumatoïde du sujet âgé", "Chondrocalcinose", "Néoplasie", "Hypothyroïdie"],
    ["Ceintures", "Gériatrie"],
    "Différentiels",
    "Rhumatismes inflammatoires (PR à début rhizomélique, spondyloarthrite tardive, RS3PE : synovite œdémateuse des mains, chondrocalcinose), forme paranéoplasique, infections (endocardite), causes endocriniennes (hypothyroïdie), myopathies, ACG associée.",
    PNDS, saisie=multiple("+Polyarthrite rhumatoïde du sujet âgé", "+Chondrocalcinose", "+Néoplasie", "+Hypothyroïdie", "Arthrose digitale", "Tendinite calcifiante isolée")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("acg-r2-ppr1", "195-13", "prises-en-charge", "PPR : traitement", "truefalse", 3,
    "Pseudo-polyarthrite rhizomélique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ceintures", "Corticoïdes"],
    "Réponse",
    "La PPR répond de façon spectaculaire en quelques jours à une corticothérapie à faible dose (12,5-25 mg/j de prednisone) ; décroissance lente sur 1 à 2 ans, rechutes fréquentes. Une mauvaise réponse doit faire rechercher un diagnostic différentiel : PR à début rhizomélique, Horton associé, néoplasie, infection.",
    PNDS, saisie=vrai_faux("V Faible dose de prednisone | Bolus de méthylprednisolone", "V Décroissance sur 1 à 2 ans | Arrêt après 2 semaines", "V Mauvaise réponse : revoir le diagnostic | Mauvaise réponse : tripler la dose")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("acg-s2-exa1", "195-12", "imagerie", "Horton : examens", "truefalse", 3,
    "Examens diagnostiques de l’artérite à cellules géantes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Artère", "Sujet âgé"],
    "Diagnostic",
    "Syndrome inflammatoire (CRP, VS), anémie inflammatoire, électrophorèse des protéines. Biopsie d’artère temporale (granulome giganto-cellulaire, souvent segmentaire) ; l’écho-Doppler des artères temporales (épaississement pariétal hypoéchogène circonférentiel, signe du halo) peut remplacer la biopsie en centre expert. TEP ou angioscanner pour l’atteinte aortique.",
    PNDS, saisie=vrai_faux("V Signe du halo à l’écho-Doppler | Signe du halo au scanner cérébral", "V Écho-Doppler en centre expert | Écho-Doppler exclu du diagnostic", "V Biopsie possiblement faussement négative | Biopsie normale : Horton exclu")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("acg-w2-img1", "195-08", "imagerie", "Imagerie de l’artérite à cellules géantes", "match", 3,
    "Associer chaque examen à son apport dans l’artérite gigantocellulaire.",
    ["Appariement"],
    ["Horton", "Artère"],
    "Confirmation",
    "Confirmation : biopsie d’artère temporale ou écho-Doppler des temporales (signe du halo, épaississement pariétal). Atteinte de l’aorte et de ses branches : angioscanner ou angio-IRM (sténoses, anévrismes), TEP au FDG pour l’activité. L’aortite expose à l’anévrisme et à la dissection (Takayasu chez le sujet jeune).",
    PNDS, saisie=appariement(("Écho-Doppler temporal", "Signe du halo"), ("TEP au FDG", "Activité inflammatoire"), ("Angioscanner aortique", "Sténoses et anévrismes"))))
C(Carte("acg-w2-tak1", "195-14", "maladies", "Takayasu ou Horton", "truefalse", 3,
    "Artérites de Takayasu et de Horton : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Aorte", "Vascularite"],
    "Gros vaisseaux",
    "Artérite de Takayasu : vascularite des gros vaisseaux touchant l’aorte et ses branches, femme jeune < 40 ans, asymétrie tensionnelle, abolition des pouls, souffles, claudication des membres supérieurs. Artérite à cellules géantes (Horton) : après 50 ans, céphalées, claudication de la mâchoire, risque de cécité.",
    TAKA, saisie=vrai_faux("V Takayasu : début avant 40 ans | Takayasu : début après 50 ans", "V Horton : claudication de la mâchoire | Takayasu : claudication de la mâchoire typique", "V Takayasu : abolition d’un pouls radial | Horton : abolition d’un pouls radial typique")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("acg-a3-aeg1", "195-04", "signes", "ACG : formes générales", "unique", 2,
    "Sujet de {70-85} ans, fièvre prolongée et amaigrissement isolés : vascularite à évoquer ?",
    ["Artérite à cellules géantes"],
    ["Âgé", "Fièvre"],
    "Diagnostic",
    "ACG : céphalées, hyperesthésie du cuir chevelu, claudication de la mâchoire, artères temporales indurées, signes visuels ; elle peut se révéler par une altération de l’état général ou une fièvre prolongée isolée ; pseudo-polyarthrite rhizomélique associée.",
    PNDS, saisie=unique("+Artérite à cellules géantes", "Purpura rhumatoïde", "Maladie de Kawasaki de l’adulte âgé", "Maladie de Takayasu")))
C(Carte("acg-a3-bio1", "195-07", "biologie", "ACG : biologie", "multiple", 2,
    "ACG : anomalies biologiques autres que la CRP ?",
    ["Fibrinogène élevé", "Thrombocytose", "Phosphatases alcalines élevées"],
    ["Temporale", "Inflammation"],
    "Biologie",
    "ACG : syndrome inflammatoire quasi constant (CRP, VS, fibrinogène élevés), anémie inflammatoire, thrombocytose, cholestase anictérique (phosphatases alcalines) fréquente, qui régresse sous corticoïdes.",
    PNDS, saisie=multiple("+Fibrinogène élevé", "+Thrombocytose", "+Phosphatases alcalines élevées", "Hyperéosinophilie", "Hypocomplémentémie")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("acg-b3-ppr1", "195-13", "prises-en-charge", "PPR : évolution", "multiple", 2,
    "Pseudo-polyarthrite rhizomélique : éléments du pronostic ?",
    ["Rechutes fréquentes", "Traitement de 1 à 2 ans", "Horton associé possible"],
    ["PPR", "Corticoïdes"],
    "Pronostic",
    "PPR : réponse spectaculaire en quelques jours à une corticothérapie à faible dose (prednisone 12,5 à 25 mg/j), décroissance lente sur 1 à 2 ans ; rechutes fréquentes ; si échec, rechercher un diagnostic alternatif (PR à début rhizomélique, néoplasie) ou un Horton associé ; prévention de l’ostéoporose cortisonique.",
    PNDS, saisie=multiple("+Rechutes fréquentes", "+Traitement de 1 à 2 ans", "+Horton associé possible", "Évolution vers la cécité habituelle", "Mortalité élevée à 1 an")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("acg-c3-onc1", "195-05", "etiologies", "ACG : différentiels", "multiple", 2,
    "Suspicion d’ACG : diagnostics différentiels ?",
    ["Endocardite", "Néoplasie", "Myélome"],
    ["Sujet âgé", "Céphalées"],
    "Différentiels",
    "Diagnostics différentiels de l’artérite à cellules géantes : infection (endocardite, abcès), néoplasie, autres vascularites, myélome, causes de céphalées du sujet âgé ; ne pas retarder les corticoïdes si une atteinte oculaire menace (biopsie possible jusqu’à 2 semaines après).",
    PNDS, saisie=multiple("+Endocardite", "+Néoplasie", "+Myélome", "Migraine avec aura de l’adolescent", "Céphalée de tension")))
C(Carte("acg-c3-ppr1", "195-11", "etiologies", "PPR : différentiels", "multiple", 2,
    "Tableau de pseudopolyarthrite rhizomélique : diagnostics à éliminer ?",
    ["Hypothyroïdie", "Chondrocalcinose", "Myélome"],
    ["Ceintures", "Sujet âgé"],
    "Différentiels",
    "Diagnostics différentiels de la PPR : polyarthrite rhumatoïde du sujet âgé, chondrocalcinose, spondyloarthrite tardive, RS3PE (synovite œdémateuse des mains), myopathies inflammatoires, causes endocriniennes (hypothyroïdie), forme paranéoplasique, infection (endocardite), myélome.",
    PNDS, saisie=multiple("+Hypothyroïdie", "+Chondrocalcinose", "+Myélome", "Fibromyalgie du sujet jeune", "Lumbago")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("acg-f3-pseu1", "195-04", "maladies", "ACG : pseudo-polyarthrite", "unique", 2,
    "ACG : manifestation rhumatologique associée fréquente ?",
    ["Pseudo-polyarthrite rhizomélique"],
    ["Artère", "Épaules"],
    "Association",
    "Artérite à cellules géantes (> 50 ans) : céphalées temporales, hyperesthésie du cuir chevelu, artère temporale indurée, claudication de la mâchoire, signes visuels (amaurose, NOIAA : urgence corticothérapie), AEG, fièvre ; pseudo-polyarthrite rhizomélique associée chez environ 40-50 % (douleurs inflammatoires des ceintures scapulaire et pelvienne).",
    PNDS, saisie=unique("+Pseudo-polyarthrite rhizomélique", "Polyarthrite rhumatoïde érosive", "Goutte tophacée", "Spondyloarthrite axiale non radiographique tardive")))
C(Carte("acg-f3-bio1", "195-07", "imagerie", "ACG : imagerie", "multiple", 3,
    "ACG suspectée : apports de l’imagerie ?",
    ["Signe du halo à l’écho-doppler", "Aortite au TEP-scanner", "Guidage de la biopsie"],
    ["Artère", "Imagerie"],
    "Imagerie",
    "ACG : biologie : syndrome inflammatoire quasi constant (CRP, VS, fibrinogène), anémie inflammatoire, thrombocytose, cholestase anictérique ; confirmation : biopsie d’artère temporale (panartérite granulomateuse) ou échographie-doppler des artères temporales (signe du halo), TEP-scanner ou angioscanner (aortite, atteinte des gros vaisseaux) ; ne pas retarder la corticothérapie.",
    TAKA, saisie=multiple("+Signe du halo à l’écho-doppler", "+Aortite au TEP-scanner", "+Guidage de la biopsie", "Diagnostic des calcifications cérébrales", "Diagnostic d’un AVC hémorragique")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("acg-g3-pprdd1", "195-11", "biologie", "PPR : bilan initial", "multiple", 2,
    "Tableau de pseudo-polyarthrite rhizomélique : bilan initial ?",
    ["CPK", "Anti-CCP", "Électrophorèse des protéines"],
    ["Ceintures", "Sujet âgé"],
    "Bilan",
    "PPR : douleurs inflammatoires des ceintures après 50 ans, syndrome inflammatoire ; bilan : CRP, VS, NFS, électrophorèse des protéines (myélome), TSH, CPK (normales : pas de myopathie), facteur rhumatoïde et anti-CCP (PR du sujet âgé), calcémie ; rechercher des signes de Horton.",
    PNDS, saisie=multiple("+CPK", "+Anti-CCP", "+Électrophorèse des protéines", "Biopsie musculaire", "Ponction lombaire")))
C(Carte("acg-g3-ppr1", "195-13", "medicaments", "PPR : épargne cortisonique", "unique", 3,
    "PPR corticodépendante : traitement d’épargne cortisonique ?",
    ["Méthotrexate"],
    ["Ceintures", "Traitement"],
    "Épargne",
    "PPR : prednisone 12,5-25 mg/j (souvent 15 mg/j), réponse rapide en quelques jours, décroissance progressive sur ≥ 12 mois ; rechutes fréquentes ; épargne cortisonique : méthotrexate, tocilizumab ; prévention de l’ostéoporose cortisonique.",
    PNDS, saisie=unique("+Méthotrexate", "Hydroxychloroquine", "Colchicine", "Allopurinol")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("acg-h3-ppr1", "195-10", "signes", "PPR : rechercher une ACG", "multiple", 2,
    "PPR : signes à rechercher en faveur d’une ACG associée ?",
    ["Céphalées", "Hyperesthésie du cuir chevelu", "Claudication de la mâchoire"],
    ["Ceintures", "Artère temporale"],
    "ACG",
    "PPR : rechercher une ACG associée (dans environ 15-20 % des cas) : rechercher céphalées, hyperesthésie du cuir chevelu, claudication de la mâchoire, troubles visuels.",
    PNDS, saisie=multiple("+Céphalées", "+Hyperesthésie du cuir chevelu", "+Claudication de la mâchoire", "Dyspnée d’effort", "Diarrhée")))
C(Carte("acg-h3-dd1", "195-05", "prises-en-charge", "ACG : corticoïdes avant biopsie", "truefalse", 2,
    "Suspicion d’artérite à cellules géantes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Artère", "Urgence"],
    "Biopsie",
    "Artérite à cellules géantes : ne pas retarder les corticoïdes si une atteinte oculaire menace ; biopsie possible jusqu’à 2 semaines après le début du traitement ; diagnostics différentiels : causes de céphalées du sujet âgé, syndrome inflammatoire du sujet âgé (infections dont tuberculose, cancers), raideur des ceintures vers la PPR.",
    PNDS, saisie=vrai_faux("V Corticoïdes sans attendre si menace oculaire | Corticoïdes différés jusqu’à la biopsie", "V Biopsie possible jusqu’à 2 semaines après | Biopsie ininterprétable dès la première prise", "F Céphalée du sujet âgé due à l’ACG dans la majorité des cas | Céphalée du sujet âgé de causes multiples")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("acg-k3-oph1", "195-06", "complications", "ACG : complications ophtalmologiques", "truefalse", 2,
    "Artérite à cellules géantes et œil : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vision", "Artère"],
    "Amaurose",
    "Complications ophtalmologiques de l’ACG : neuropathie optique ischémique antérieure aiguë (artères ciliaires postérieures, branches de l’artère ophtalmique), amaurose, diplopie par paralysie oculomotrice (ischémie des nerfs oculomoteurs) ; une diplopie chez un sujet de plus de 50 ans avec céphalées récentes doit faire évoquer une ACG ; une baisse visuelle impose une corticothérapie à forte dose immédiate (bolus IV puis relais oral à 1 mg/kg/j).",
    PNDS, saisie=vrai_faux("V Atteinte des artères ciliaires postérieures | Atteinte de la veine centrale de la rétine", "V Diplopie après 50 ans avec céphalées : penser ACG | Diplopie après 50 ans : ACG exclue d’emblée", "F Attendre la biopsie avant les corticoïdes si baisse visuelle | Corticoïdes immédiats si baisse visuelle")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("acg-n3-dd1", "195-11", "etiologies", "PPR : diagnostics différentiels", "multiple", 2,
    "Pseudo-polyarthrite rhizomélique : diagnostics différentiels à évoquer ?",
    ["Polyarthrite rhumatoïde à début rhizomélique", "Syndrome RS3PE", "Myopathie inflammatoire", "Hypothyroïdie"],
    ["Ceintures", "Après 50 ans"],
    "Différentiels",
    "Devant des douleurs inflammatoires des ceintures après 50 ans, éliminer : polyarthrite rhumatoïde à début rhizomélique, syndrome RS3PE (synovite œdémateuse des mains), spondyloarthrite tardive, chondrocalcinose, myopathies inflammatoires, causes endocriniennes (hypothyroïdie), néoplasies, infections (endocardite) ; rechercher systématiquement des signes de Horton associé.",
    PNDS, saisie=multiple("+Polyarthrite rhumatoïde à début rhizomélique", "+Syndrome RS3PE", "+Myopathie inflammatoire", "+Hypothyroïdie", "Arthrose digitale", "Goutte tophacée")))
C(Carte("acg-n3-tt1", "195-13", "prises-en-charge", "PPR : traitement et pronostic", "truefalse", 2,
    "Pseudo-polyarthrite rhizomélique : traitement, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ceintures", "Corticoïdes"],
    "Traitement",
    "La PPR répond de façon spectaculaire en quelques jours à une corticothérapie à faible dose (12,5-25 mg/j de prednisone) ; l’absence de réponse rapide doit faire reconsidérer le diagnostic (PR à début rhizomélique, néoplasie) ; décroissance progressive sur ≥ 12 mois, rechutes fréquentes, épargne cortisonique (méthotrexate, tocilizumab) ; prévention de l’ostéoporose cortisonique.",
    PNDS, saisie=vrai_faux("V Prednisone 12,5-25 mg/j | Prednisone 1 mg/kg/j", "V Réponse en quelques jours | Réponse après plusieurs mois", "F Arrêt du traitement après 1 mois | Décroissance sur au moins 12 mois")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("acg-r3-tem1", "195-04", "signes", "ACG : artère temporale", "unique", 2,
    "Artérite à cellules géantes : aspect de l’artère temporale à l’examen ?",
    ["Indurée, sensible, peu pulsatile"],
    ["Artère", "Sujet âgé"],
    "Examen",
    "Signes cliniques de l’ACG (après 50 ans) : céphalées temporales récentes, hyperesthésie du cuir chevelu, artère temporale indurée, sensible, peu ou non pulsatile, claudication de la mâchoire, signes visuels ; l’ACG peut se révéler par une altération de l’état général ou une fièvre prolongée ; douleurs inflammatoires des ceintures scapulaire et pelvienne (PPR) ; urgence corticothérapie.",
    PNDS, saisie=unique("+Indurée, sensible, peu pulsatile", "Battante, dilatée et non douloureuse", "Siège d’un souffle continu", "Normale dans tous les cas")))
C(Carte("acg-r3-ppr1", "195-10", "maladies", "PPR et ACG associée", "unique", 2,
    "Pseudo-polyarthrite rhizomélique : fréquence d’une ACG associée ?",
    ["Environ 15-20 %"],
    ["Ceintures", "Vascularite"],
    "Association",
    "PPR : douleurs inflammatoires des ceintures scapulaire et pelvienne après 50 ans, raideur matinale prolongée, syndrome inflammatoire (critère de classification ACR/EULAR 2012) ; rechercher une ACG associée dans environ 15-20 % des cas (céphalées, claudication de la mâchoire, troubles visuels) ; corticosensibilité rapide à faible dose.",
    PNDS, saisie=unique("+Environ 15-20 %", "Plus de 80 %", "Moins de 1 % des patients", "Environ 50 %")))
C(Carte("acg-r3-bat1", "195-07", "biologie", "ACG : confirmation histologique", "unique", 2,
    "Artérite à cellules géantes : examen de confirmation histologique ?",
    ["Biopsie d’artère temporale"],
    ["Vascularite", "Histologie"],
    "Confirmation",
    "ACG : syndrome inflammatoire (CRP, VS), anémie inflammatoire, thrombocytose, cholestase anictérique qui est fréquente au cours de l’artérite à cellules géantes et régresse sous corticoïdes ; confirmation par biopsie d’artère temporale ou imagerie (écho-Doppler des temporales, TEP-scanner pour l’atteinte des gros vaisseaux).",
    PNDS, saisie=unique("+Biopsie d’artère temporale", "Biopsie des glandes salivaires accessoires", "Biopsie musculaire", "Biopsie cutanée")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("acg-s3-bol1", "195-01", "medicaments", "ACG visuelle : corticothérapie", "unique", 2,
    "Artérite à cellules géantes avec atteinte visuelle : corticothérapie initiale possible ?",
    ["Bolus IV de méthylprednisolone"],
    ["Œil", "Artère"],
    "Corticoïdes",
    "Artérite à cellules géantes : vascularite des gros vaisseaux du sujet âgé (âge moyen 75 ans), avec syndrome inflammatoire ; corticothérapie en urgence sans attendre la biopsie, prednisone 0,7 mg/kg/j ou 1 mg/kg/j si signes visuels ; bolus de méthylprednisolone possible si atteinte visuelle.",
    PNDS, saisie=unique("+Bolus IV de méthylprednisolone", "Prednisone à faible dose, 0,1 mg/kg/j", "Corticothérapie inhalée seule", "Abstention jusqu’au résultat de la biopsie")))
C(Carte("acg-s3-ppr1", "195-02", "prises-en-charge", "PPR : biopsie temporale", "unique", 2,
    "Pseudo-polyarthrite rhizomélique : indication d’une biopsie d’artère temporale ?",
    ["Signes céphaliques associés"],
    ["Épaules", "Biopsie"],
    "Indication",
    "Pseudo-polyarthrite rhizomélique : douleurs inflammatoires des ceintures avec raideur matinale prolongée, après 50 ans, syndrome inflammatoire (son absence doit faire reconsidérer le diagnostic) ; la recherche de signes céphaliques d’ACG est systématique, la biopsie n’est faite que s’ils existent.",
    PNDS, saisie=unique("+Signes céphaliques associés", "Systématique chez tous les patients", "Jamais, même avec céphalées", "Tout patient de plus de 80 ans")))

# --- questions nouvelles v69 ---
C(Carte("v69-195-01", "195-09", "complications", "Rechute de Horton", "unique", 5,
    "Maladie de Horton : quand rechute-t-elle surtout ?",
    ["Baisse des corticoïdes"],
    ["Environ un patient sur deux", "Surveiller la CRP"],
    "Décroissance",
    "Les rechutes surviennent surtout pendant la décroissance ou l’année qui suit l’arrêt : céphalées, pseudopolyarthrite, CRP qui remonte.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Baisse des corticoïdes", "Premier jour du traitement", "Vingt ans plus tard", "Après un vaccin")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-195-01", "195-02", "mecanismes", "Pseudo-polyarthrite rhizomélique", "unique", 5,
    "PPR : structures enflammées à l’échographie des épaules ?",
    ["Bourses et gaines"],
    ["Bursite sous-deltoïdienne", "Bilatérale"],
    "Mécanisme",
    "Bursite sous-acromio-deltoïdienne bilatérale, ténosynovite du biceps.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Bourses et gaines", "Ménisques", "Cartilage de croissance", "Os sous-chondral")))
C(Carte("v70-195-02", "195-02", "medicaments", "Pseudo-polyarthrite rhizomélique", "unique", 5,
    "PPR isolée : dose initiale de prednisone ?",
    ["12,5 à 25 mg/j"],
    ["Réponse en 72 h", "Décroissance sur un an"],
    "Quantité",
    "Dose faible ; une résistance fait revoir le diagnostic (ACG, PR, cancer).",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+12,5 à 25 mg/j", "1 mg/kg/j", "1 mg/j", "1 g en bolus")))
C(Carte("v70-195-03", "195-04", "signes", "Artérite à cellules géantes", "unique", 5,
    "Peigner ses cheveux fait mal après 60 ans : quel signe ?",
    ["Hyperesthésie du cuir chevelu"],
    ["Céphalée temporale", "Oreiller douloureux"],
    "Sémiologie",
    "La douleur au contact du cuir chevelu est très évocatrice d’artérite à cellules géantes.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Hyperesthésie du cuir chevelu", "Hypoesthésie du trijumeau", "Zona ophtalmique", "Trichotillomanie")))
C(Carte("v70-195-04", "195-04", "complications", "Artérite à cellules géantes", "unique", 5,
    "Artérite à cellules géantes : complication aortique tardive ?",
    ["Anévrisme thoracique"],
    ["Dissection", "Imagerie de suivi"],
    "Repère",
    "Aortite : risque d’anévrisme et de dissection, à surveiller par imagerie.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Anévrisme thoracique", "Coarctation", "Embolie pulmonaire", "Endocardite")))
C(Carte("v70-195-05", "195-04", "biologie", "Artérite à cellules géantes", "unique", 5,
    "Artérite à cellules géantes : CRP et VS toutes deux normales, conséquence ?",
    ["Diagnostic peu probable"],
    ["< 5 % des cas", "Sensibilité élevée"],
    "Biologie",
    "Une CRP normale est rare (< 5 %) : chercher un autre diagnostic.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Diagnostic peu probable", "Diagnostic confirmé", "Biopsie inutile", "Bolus en urgence")))
C(Carte("v70-195-06", "195-06", "signes", "Artérite à cellules géantes", "unique", 5,
    "Fond d’œil d’une neuropathie optique ischémique aiguë ?",
    ["Œdème papillaire pâle"],
    ["Hémorragies en flammèches", "Acuité effondrée"],
    "Sémiologie",
    "Œdème papillaire pâle crayeux : cause artéritique à évoquer en premier après 60 ans.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Œdème papillaire pâle", "Exsudats secs", "Excavation", "Normal toujours")))
C(Carte("v70-195-07", "195-06", "prises-en-charge", "Artérite à cellules géantes", "unique", 5,
    "Cécité d’un œil par Horton : risque pour l’autre sans traitement ?",
    ["Atteinte en quelques jours"],
    ["Urgence", "Un cas sur deux"],
    "Prise en charge",
    "Sans corticoïde, le second œil est menacé en jours à semaines ; la perte est irréversible.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Atteinte en quelques jours", "Aucun, atteinte unilatérale", "Cataracte précoce", "Baisse après dix ans")))
C(Carte("v70-195-08", "195-09", "medicaments", "Artérite à cellules géantes", "unique", 5,
    "ACG sans signe visuel : dose initiale de prednisone ?",
    ["40 à 60 mg/j"],
    ["Voie orale", "Sans attendre la biopsie"],
    "Quantité",
    "0,7 mg/kg/j sans signe visuel, 1 mg/kg/j ou bolus si signe ophtalmologique.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+40 à 60 mg/j", "10 à 15 mg/j", "5 mg/j", "1 g/j IV")))
C(Carte("v70-195-09", "195-09", "medicaments", "Artérite à cellules géantes", "unique", 5,
    "ACG : quel antiagrégant discuter au début ?",
    ["Aspirine à faible dose"],
    ["75-100 mg", "Selon risque vasculaire"],
    "Traitement",
    "Discutée si atteinte ophtalmologique ou risque vasculaire, avec protection gastrique.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Aspirine à faible dose", "Clopidogrel double dose", "Abciximab", "Aucun possible")))
C(Carte("v70-195-10", "195-09", "biologie", "Artérite à cellules géantes", "unique", 5,
    "Tocilizumab dans l’ACG : quel examen devient ininterprétable ?",
    ["CRP"],
    ["Anti-récepteur IL-6", "Rechute sans signal"],
    "Exploration",
    "En bloquant l’IL-6, il annule la CRP : surveiller cliniquement et par imagerie.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+CRP", "Créatinine", "TSH", "Hémoglobine glyquée")))
C(Carte("v70-195-11", "195-09", "prises-en-charge", "Artérite à cellules géantes", "unique", 5,
    "Corticothérapie prolongée de l’ACG : prévention osseuse dès le début ?",
    ["Bisphosphonate et vitamine D"],
    ["> 3 mois, ≥ 7,5 mg/j", "Densitométrie"],
    "Prise en charge",
    "Après 70 ans sous ≥ 7,5 mg/j : bisphosphonate d’emblée, vitamine D, calcium alimentaire.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Bisphosphonate et vitamine D", "Repos au lit", "Fer oral", "Calcitonine et œstrogènes")))
C(Carte("v70-195-12", "195-10", "signes", "Pseudo-polyarthrite rhizomélique", "unique", 5,
    "PPR : geste du matin typiquement impossible ?",
    ["Lever les bras"],
    ["Se coiffer, s’habiller", "Dérouillage long"],
    "Sémiologie",
    "Enfiler un vêtement, se coiffer et sortir du lit deviennent difficiles.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Lever les bras", "Mâcher", "Écrire", "Marcher sur les talons")))
C(Carte("v70-195-13", "195-10", "signes", "Pseudo-polyarthrite rhizomélique", "unique", 5,
    "PPR : la force musculaire est-elle diminuée ?",
    ["Non, seulement la douleur"],
    ["CPK normales", "Myosite si faiblesse"],
    "Principe",
    "CPK normales et force conservée distinguent la PPR d’une myosite.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Non, seulement la douleur", "Oui, avec amyotrophie rapide", "Oui, déficit proximal", "Oui, avec CPK hautes")))
C(Carte("v70-195-14", "195-15", "signes", "Artérite de Takayasu", "unique", 5,
    "Takayasu : surnom de la maladie à la phase occlusive ?",
    ["Maladie des femmes sans pouls"],
    ["Sous-clavières", "Claudication du bras"],
    "Sémiologie",
    "Sténoses des troncs supra-aortiques : pouls radial aboli, souffles, asymétrie tensionnelle.",
    ("PNDS Artérite de Takayasu", "https://has-sante.fr/jcms/p_3148994/fr/arterite-de-takayasu"), saisie=unique("+Maladie des femmes sans pouls", "Maladie du baiser", "Maladie du légionnaire", "Maladie des griffes")))
C(Carte("v70-195-15", "195-16", "biologie", "Artérite à cellules géantes", "unique", 5,
    "Biopsie d’artère temporale typique : cellule caractéristique ?",
    ["Cellule géante multinucléée"],
    ["Granulome", "Limitante élastique rompue"],
    "Biologie",
    "Panartérite granulomateuse à cellules géantes avec rupture de la limitante élastique interne.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Cellule géante multinucléée", "Cellule de Reed-Sternberg", "Mastocyte dégranulé", "Blaste")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-195-16", "195-04", "signes", "Maladie de Horton", "unique", 6,
    "Horton : quel pouls palper et écouter en plus des temporaux ?",
    ["Pouls des membres supérieurs"],
    ["Artère sous-clavière", "Asymétrie tensionnelle"],
    "Sémiologie",
    "Atteinte des gros vaisseaux dans 30 à 50 % des cas.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Pouls des membres supérieurs", "Pouls pédieux", "Pouls poplité", "Pouls fémoral seul")))
C(Carte("v70-195-17", "195-07", "seuils", "Maladie de Horton", "unique", 7,
    "Biopsie d’artère temporale : pendant combien de temps reste-t-elle positive sous corticoïdes ?",
    ["≈ 2 semaines"],
    ["Ne pas retarder le traitement", "Fragment ≥ 1 cm"],
    "Durée",
    "On traite d’abord, on biopsie ensuite.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+≈ 2 semaines", "≈ 2 heures", "≈ 1 jour", "≈ 1 an")))
C(Carte("v70-195-18", "195-07", "imagerie", "Maladie de Horton", "unique", 5,
    "Échographie de l’artère temporale : quel signe de Horton ?",
    ["Halo hypoéchogène"],
    ["Œdème de la paroi", "Bilatéral"],
    "Imagerie",
    "Il disparaît en quelques jours à semaines sous corticoïdes.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Halo hypoéchogène", "Signe du croissant", "Queue de comète", "Signe de Murphy")))
C(Carte("v70-195-19", "195-10", "medicaments", "PPR", "unique", 5,
    "PPR sous 15 mg de prednisone : en combien de temps l’amélioration ?",
    ["Quelques jours"],
    ["Réponse spectaculaire", "Argument diagnostique"],
    "Traitement",
    "L’absence de réponse fait revoir le diagnostic.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Quelques jours", "6 semaines", "3 mois", "1 an")))
C(Carte("v70-195-20", "195-10", "etiologies", "PPR", "unique", 7,
    "Tableau de PPR résistant aux corticoïdes : quelle cause chercher ?",
    ["Cancer"],
    ["Rhumatisme paranéoplasique", "Amaigrissement"],
    "Étiologie",
    "Penser aussi à l’endocardite et à la polyarthrite du sujet âgé.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Cancer", "Goutte", "Ostéoporose", "Fibromyalgie")))
C(Carte("v70-195-21", "195-15", "signes", "Maladie de Takayasu", "unique", 6,
    "Takayasu : quelle artère est le plus souvent atteinte ?",
    ["Sous-clavière"],
    ["Femme jeune", "Pouls radial absent"],
    "Anatomie",
    "Aorte et ses branches : carotides, rénales, sous-clavières.",
    ("PNDS Artérite de Takayasu", "https://has-sante.fr/jcms/p_3148994/fr/arterite-de-takayasu"), saisie=unique("+Sous-clavière", "Temporale", "Coronaire", "Iliaque interne")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-195-22", "195-04", "signes", "Artérite à cellules géantes", "unique", 7,
    "Horton : quel signe thermique isolé peut être le seul motif ?",
    ["Fièvre prolongée"],
    ["Bilan infectieux négatif", "Amaigrissement"],
    "Sémiologie",
    "D’où la biopsie d’artère temporale devant une fièvre inexpliquée du sujet âgé.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Fièvre prolongée", "Hypothermie", "Frissons brefs", "Bouffées de chaleur")))
C(Carte("v70-195-23", "195-06", "signes", "Artérite à cellules géantes", "unique", 7,
    "Horton : quel trouble visuel, hors baisse de la vue, doit alerter ?",
    ["Diplopie"],
    ["Ischémie du muscle ou du nerf", "Urgence"],
    "Sémiologie",
    "Elle précède parfois la perte de la vue.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Diplopie", "Myosis serré", "Nystagmus vertical", "Exophtalmie pulsatile")))
C(Carte("v70-195-24", "195-09", "sante-publique", "Artérite à cellules géantes", "unique", 7,
    "Horton : quel risque de rechute pendant la décroissance ?",
    ["≈ 50 %"],
    ["Signes ou CRP", "Remonter la dose"],
    "Santé publique",
    "Le tocilizumab réduit ce risque.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+≈ 50 %", "≈ 1 %", "≈ 5 %", "≈ 99 %")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-195-25", "195-01", "signes", "Artérite à cellules géantes", "unique", 6,
    "Douleur en se coiffant après 70 ans : quel nom ?",
    ["Signe du peigne"],
    ["Cuir chevelu hypersensible", "Céphalées récentes"],
    "Sémiologie",
    "Palper les artères temporales, dosage de la CRP.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Signe du peigne", "Signe de Lhermitte", "Signe du tiroir", "Signe de Tinel")))
C(Carte("v70-195-26", "195-02", "medicaments", "Pseudo-polyarthrite rhizomélique", "unique", 7,
    "PPR : quelle durée totale de corticothérapie prévoir ?",
    ["1 à 2 ans"],
    ["Décroissance lente", "Rechutes fréquentes"],
    "Repère",
    "Prévenir l’ostéoporose dès le début.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+1 à 2 ans", "2 semaines", "6 semaines", "À vie")))
C(Carte("v70-195-27", "195-08", "imagerie", "Artérite à cellules géantes", "unique", 7,
    "ACG déjà traitée : dans quel délai faire l’écho-Doppler temporal ?",
    ["Première semaine"],
    ["Halo qui régresse", "Ne pas retarder le traitement"],
    "Imagerie",
    "Après quelques jours de corticoïdes, la sensibilité baisse.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Première semaine", "Dans les 3 mois", "Dans l’année", "Après l’arrêt des corticoïdes")))
C(Carte("v70-195-28", "195-12", "biologie", "Pseudo-polyarthrite rhizomélique", "unique", 7,
    "Pseudo-polyarthrite : quel anticorps orienterait plutôt vers une PR ?",
    ["Anti-CCP"],
    ["Attendu négatif", "Sujet âgé, mains touchées"],
    "Biologie",
    "Le facteur rhumatoïde est moins spécifique à cet âge.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Anti-CCP", "Anti-ADN natif", "Anti-centromère", "Anti-mitochondrie")))
C(Carte("v70-195-29", "195-16", "mecanismes", "Artérite à cellules géantes", "unique", 8,
    "Biopsie d’artère temporale : que devient la limitante élastique interne ?",
    ["Elle est fragmentée"],
    ["Infiltrat mononucléé", "Média détruite"],
    "Anatomie",
    "Les cellules géantes ne sont vues que dans la moitié des cas.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Elle est fragmentée", "Elle est épaissie", "Elle est calcifiée", "Elle est absente dès la naissance")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-195-30", "195-02", "signes", "Pseudo-polyarthrite rhizomélique", "unique", 6,
    "Pseudo-polyarthrite rhizomélique : quel geste quotidien devient impossible au réveil ?",
    ["Lever les bras pour se coiffer"],
    ["Dérouillage de plus de 45 minutes", "Épaules et hanches"],
    "Sémiologie",
    "La force musculaire est normale.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Lever les bras pour se coiffer", "Serrer le poing", "Fléchir la cheville", "Tourner la langue")))
C(Carte("v70-195-31", "195-04", "signes", "Artérite à cellules géantes", "unique", 7,
    "Horton : quel trouble visuel transitoire annonce la cécité ?",
    ["Amaurose fugace"],
    ["Voile de quelques minutes", "Urgence à corticoïdes"],
    "Sémiologie",
    "Diplopie transitoire aussi.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Amaurose fugace", "Myodésopsies", "Vision de halos", "Dyschromatopsie")))
C(Carte("v70-195-32", "195-04", "signes", "Artérite à cellules géantes", "unique", 7,
    "Horton : quel type de toux peut révéler la maladie ?",
    ["Toux sèche persistante"],
    ["Sans cause pulmonaire", "Syndrome inflammatoire"],
    "Sémiologie",
    "Cède sous corticoïdes.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Toux sèche persistante", "Toux émétisante", "Toux aboyante", "Toux productive matinale")))
C(Carte("v70-195-33", "195-06", "signes", "Artérite à cellules géantes", "unique", 7,
    "Cécité par Horton : que montre le réflexe pupillaire direct du côté atteint ?",
    ["Il est aboli"],
    ["Réflexe consensuel conservé", "Nerf optique ischémié"],
    "Sémiologie",
    "Mydriase aréflexique afférente.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Il est aboli", "Il est exagéré", "Il est normal", "Il est inversé")))
C(Carte("v70-195-34", "195-06", "mecanismes", "Artérite à cellules géantes", "unique", 7,
    "Diplopie du Horton : quel est le mécanisme ?",
    ["Ischémie oculomotrice"],
    ["Nerfs ou muscles", "Souvent transitoire"],
    "Repère",
    "Précède parfois la perte visuelle.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Ischémie oculomotrice", "Hypertension intracrânienne", "Thyroïdite", "Bloc neuromusculaire")))
C(Carte("v70-195-35", "195-07", "biologie", "Artérite à cellules géantes", "unique", 7,
    "Horton : quel délai pour obtenir la CRP avant de traiter une atteinte visuelle ?",
    ["Aucun, on traite d’abord"],
    ["Prélever puis perfuser", "Cécité irréversible"],
    "Biologie",
    "Le résultat vient ensuite conforter.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Aucun, on traite d’abord", "24 heures", "48 heures", "Quatre heures")))
C(Carte("v70-195-36", "195-09", "medicaments", "Artérite à cellules géantes", "unique", 7,
    "Horton : quel traitement si le tocilizumab est contre-indiqué ?",
    ["Méthotrexate"],
    ["Hebdomadaire", "Épargne cortisonique"],
    "Repère",
    "Avec acide folique.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Méthotrexate", "Sulfasalazine", "Allopurinol", "Cyclophosphamide IV")))
C(Carte("v70-195-37", "195-09", "complications", "Artérite à cellules géantes", "unique", 7,
    "Horton guéri : quelle complication tardive justifie une imagerie aortique ?",
    ["Anévrisme de l’aorte"],
    ["Souvent des années après", "Thoracique surtout"],
    "Repère",
    "Échographie, scanner ou IRM.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Anévrisme de l’aorte", "Sténose mitrale", "Embolie pulmonaire", "Varices œsophagiennes")))
C(Carte("v70-195-38", "195-10", "biologie", "Pseudopolyarthrite rhizomélique", "unique", 7,
    "PPR : à quel niveau sont les CPK ?",
    ["Normales"],
    ["Myopathie écartée", "Muscle sain"],
    "Biologie",
    "Une hausse oriente vers une myosite ou une statine.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Normales", "Très élevées", "Effondrées", "Élevées d’un seul côté")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-195-39", "195-03", "sante-publique", "Horton", "unique", 7,
    "Horton : quel risque de cécité sans traitement ?",
    ["Environ 15 %"],
    ["Neuropathie ischémique", "Corticoïdes immédiats"],
    "Proportion",
    "Second œil en quelques jours.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Environ 15 %", "1 pour 10 000", "95 %", "Aucun")))
C(Carte("v70-195-40", "195-05", "maladies", "Artérite à cellules géantes", "unique", 7,
    "Cécité brutale du sujet âgé, CRP normale, papille pâle œdémateuse : quelle cause ?",
    ["NOIAA non artéritique"],
    ["HTA, diabète, apnées", "Petite excavation papillaire"],
    "Diagnostic",
    "CRP normale, pas de céphalée.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+NOIAA non artéritique", "Horton", "Sarcoïdose", "Uvéite")))
C(Carte("v70-195-41", "195-15", "imagerie", "Takayasu", "unique", 7,
    "Takayasu : quel aspect de paroi à l’imagerie ?",
    ["Épaississement circonférentiel"],
    ["Sténoses longues, lisses", "Prise de contraste"],
    "Repère",
    "Gros vaisseaux : crosse et branches.",
    ("PNDS Artérite de Takayasu", "https://has-sante.fr/jcms/p_3148994/fr/arterite-de-takayasu"), saisie=unique("+Épaississement circonférentiel", "Dissection systématique", "Calcification seule", "Paroi invisible")))
C(Carte("v70-195-42", "195-16", "imagerie", "Artérite à cellules géantes", "unique", 7,
    "Biopsie d’artère temporale : quelle couche est détruite ?",
    ["Limitante élastique interne"],
    ["Cellules géantes à son contact", "Média infiltrée"],
    "Anatomie",
    "Intima épaissie, lumière réduite.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Limitante élastique interne", "Adventice seule", "Endothélium seul", "Vasa nervorum")))
C(Carte("v71-195-01", "195-13", "medicaments", "Pseudopolyarthrite : corticoïdes", "unique", 6,
    "Pseudopolyarthrite rhizomélique isolée : quelle dose de prednisone au départ ?",
    ["0,2 à 0,3 mg/kg/j"],
    ["Réponse en quelques jours", "15 à 25 mg"],
    "Dose",
    "12,5 à 25 mg par jour, amélioration spectaculaire en moins d’une semaine, décroissance sur 12 mois environ. Une dose plus forte est réservée à l’artérite associée.",
    ("EULAR-ACR, 2015", "https://doi.org/10.1136/annrheumdis-2015-207492"), saisie=unique("+0,2 à 0,3 mg/kg/j", "1 mg/kg/j", "2 mg/kg/j", "0,02 mg/kg/j")))
C(Carte("v71-195-02", "195-03", "sante-publique", "Artérite à cellules géantes", "unique", 6,
    "Artérite à cellules géantes : quelle région du monde est la plus touchée ?",
    ["Europe du Nord"],
    ["Gradient géographique", "Après 50 ans"],
    "Région",
    "L’incidence est maximale en Scandinavie et décroît vers le sud. Elle est rare chez les sujets asiatiques.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Europe du Nord", "Afrique de l’Ouest", "Asie du Sud-Est", "Amérique latine")))
C(Carte("v71-195-03", "195-03", "seuils", "Artérite à cellules géantes", "unique", 5,
    "Artérite à cellules géantes : combien de femmes pour un homme ?",
    ["2 à 3"],
    ["Prédominance", "Sujet âgé"],
    "Rapport",
    "La maladie touche deux à trois femmes pour un homme, avec un pic entre 70 et 80 ans.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+2 à 3", "1", "10", "20")))
C(Carte("v71-195-04", "195-10", "maladies", "Ceintures douloureuses", "unique", 4,
    "Réveil nocturne, épaules et hanches enraidies à 72 ans, VS à 70 : quelle maladie ?",
    ["Pseudopolyarthrite rhizomélique"],
    ["Corticosensible", "Après 50 ans"],
    "Maladie",
    "Facteur rhumatoïde négatif, muscles normaux. La réponse aux corticoïdes est spectaculaire.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Pseudopolyarthrite rhizomélique", "Fibromyalgie", "Myosite", "Arthrose des épaules")))
C(Carte("v71-195-05", "195-10", "signes", "Siège des douleurs", "unique", 3,
    "Rhizomélique : quelle région du corps désigne ce mot ?",
    ["Ceintures scapulaire et pelvienne"],
    ["Épaules, hanches", "Symétrique"],
    "Région",
    "Du grec rhiza, racine, et melos, membre. L’atteinte est bilatérale.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Ceintures scapulaire et pelvienne", "Mains et pieds", "Coudes et genoux", "Rachis lombaire")))
C(Carte("v71-195-06", "195-10", "maladies", "Maladie associée", "unique", 5,
    "PPR traitée, puis céphalées et trouble visuel : quelle maladie craindre ?",
    ["Artérite à cellules géantes"],
    ["Horton", "Corticoïdes à forte dose"],
    "Maladie",
    "Claudication de la mâchoire et cuir chevelu douloureux : on augmente les corticoïdes sans attendre la biopsie.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Artérite à cellules géantes", "Migraine", "Glaucome chronique", "Sclérose en plaques")))
C(Carte("v71-195-07", "195-10", "seuils", "Dérouillage", "unique", 4,
    "PPR : quelle durée de raideur du matin figure dans les critères de 2012 ?",
    ["Plus de 45 minutes"],
    ["ACR/EULAR", "Deux points"],
    "Durée",
    "C’est le critère le plus lourd, avec deux points. Une raideur brève évoque l’arthrose.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Plus de 45 minutes", "Plus de 5 minutes", "Plus de 4 heures", "Plus de 8 heures")))
C(Carte("v71-195-08", "195-10", "seuils", "Fréquence de l’association", "unique", 6,
    "Sur cent patients atteints de PPR, combien ont une artérite de Horton ?",
    ["Environ 15 à 20"],
    ["À l’inverse, moitié des Horton", "Interrogatoire"],
    "Nombre",
    "Dans l’autre sens, 40 à 60 % des artérites à cellules géantes comportent une PPR.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Environ 15 à 20", "Environ 1 à 2", "Environ 50 à 60", "Environ 80 à 90")))
C(Carte("v71-195-09", "195-10", "signes", "Geste impossible", "unique", 3,
    "PPR : quel geste de toilette devient pénible au réveil ?",
    ["Lever les bras"],
    ["Se coiffer", "Épaules"],
    "Geste",
    "Se coiffer, s’habiller et sortir du lit sont pénibles, puis tout s’améliore dans la matinée.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Lever les bras", "Serrer une brosse", "Fermer les yeux", "Plier les orteils")))
C(Carte("v71-195-10", "195-10", "biologie", "Force et enzymes", "unique", 5,
    "PPR ou myosite : que donne l’examen des muscles, une fois la douleur calmée ?",
    ["Testing normal"],
    ["Pas de myolyse", "Douleur seule"],
    "Résultat",
    "Une vraie faiblesse avec CPK élevées oriente vers une myopathie inflammatoire.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Testing normal", "Déficit proximal", "Déficit distal", "Fasciculations")))
C(Carte("v71-195-11", "195-10", "medicaments", "Réponse au traitement", "unique", 4,
    "PPR sous 15 mg de prednisone : quel délai de soulagement confirme le diagnostic ?",
    ["Quelques jours"],
    ["Réponse spectaculaire", "Sinon remise en cause"],
    "Délai",
    "L’absence de réponse à une semaine fait chercher un cancer, une artérite ou une polyarthrite.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Quelques jours", "Quelques minutes", "Quelques mois", "Un an")))
C(Carte("v71-195-12", "195-03", "sante-publique", "Répartition géographique", "unique", 5,
    "Descendant de Scandinave de 78 ans : quelle vascularite est plus fréquente ?",
    ["Artérite à cellules géantes"],
    ["Europe du Nord", "Après 50 ans"],
    "Vascularite",
    "L’incidence décroît du nord au sud. Le Behçet suit la route de la soie, Takayasu l’Asie.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Artérite à cellules géantes", "Maladie de Behçet", "Maladie de Takayasu", "Maladie de Kawasaki")))
C(Carte("v71-195-13", "195-03", "complications", "Perdre la vue", "unique", 5,
    "Horton non traité : quelle atteinte irréversible frappe 15 % des malades environ ?",
    ["Cécité"],
    ["Neuropathie optique ischémique", "Corticoïdes urgents"],
    "Atteinte",
    "Une amaurose fugace est un signal d’alarme : on traite tout de suite, avant la biopsie.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Cécité", "Surdité", "Paraplégie", "Insuffisance rénale")))
C(Carte("v71-195-14", "195-03", "sante-publique", "Répartition mondiale", "unique", 6,
    "Dans quels pays la maladie de Horton est-elle la plus fréquente ?",
    ["Europe du Nord"],
    ["Scandinavie", "HLA-DR4"],
    "Région",
    "L’incidence baisse du nord au sud de l’Europe.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Europe du Nord", "Asie du Sud-Est", "Afrique de l’Ouest", "Amérique du Sud")))
C(Carte("v71-195-15", "195-03", "sante-publique", "Femmes et Horton", "unique", 5,
    "Combien de fois la maladie de Horton est-elle plus fréquente chez la femme ?",
    ["2 à 3 fois"],
    ["Après 50 ans", "Pic après 70 ans"],
    "Rapport",
    "À l’inverse, la périartérite noueuse ne montre pas cette prédominance.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+2 à 3 fois", "10 à 12 fois", "Aussi fréquente", "20 fois")))
C(Carte("v71-195-16", "195-03", "complications", "Perte de vue", "unique", 3,
    "Quelle complication redoute-t-on avant tout dans la maladie de Horton ?",
    ["Cécité"],
    ["Neuropathie optique ischémique", "Corticoïdes le jour même"],
    "Complication",
    "Elle est définitive et le second œil suit parfois en quelques jours.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Cécité", "Surdité", "Insuffisance rénale", "Hémoptysie")))
C(Carte("v71-195-17", "195-06", "signes", "Vue double du sujet âgé", "unique", 5,
    "Quel trouble de la vue annonce parfois une cécité dans la maladie de Horton ?",
    ["Diplopie"],
    ["Transitoire", "Corticoïdes le jour même"],
    "Trouble",
    "Elle est due à une ischémie des muscles ou des nerfs de l’œil.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Diplopie", "Daltonisme", "Presbytie", "Photophobie")))
C(Carte("v71-195-18", "195-06", "signes", "Papille sans sang", "unique", 7,
    "Quel aspect a la papille dans la neuropathie ischémique du Horton ?",
    ["Œdème pâle"],
    ["Blanc crayeux", "Hémorragies en flammèche"],
    "Aspect",
    "Elle devient atrophique en quelques semaines.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Œdème pâle", "Papille excavée", "Papille rouge vif", "Papille normale")))
C(Carte("v71-195-19", "195-06", "signes", "Pupille aveugle", "unique", 6,
    "Œil aveugle par Horton : quelle réponse directe à la lumière ?",
    ["Abolie"],
    ["Consensuel conservé en éclairant l’autre", "Nerf optique"],
    "Réponse",
    "La pupille garde sa contraction quand on éclaire l’œil sain.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Abolie", "Exagérée", "Normale", "Inversée")))
C(Carte("v71-195-20", "195-06", "complications", "Second œil", "unique", 5,
    "Horton : au bout de combien de temps le second œil est-il menacé sans traitement ?",
    ["Quelques jours"],
    ["Bilatéralisation", "Bolus de corticoïdes"],
    "Délai",
    "On traite sans attendre la biopsie, qui reste lisible deux semaines ou plus.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Quelques jours", "Quelques années", "Six mois", "Une minute")))
C(Carte("v71-195-21", "195-10", "etiologies", "Corticoïdes sans effet", "unique", 6,
    "PPR qui ne répond pas à 20 mg de prednisone : que chercher ?",
    ["Cancer"],
    ["Autre diagnostic", "Amaigrissement"],
    "Cause",
    "Une polyarthrite débutante ou une endocardite sont les autres pistes.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Cancer", "Allergie", "Obésité", "Arthrose")))
C(Carte("v71-195-22", "195-10", "maladies", "Épaules bloquées au réveil", "unique", 3,
    "Quelle maladie du sujet âgé enraidit épaules et hanches le matin ?",
    ["Pseudo-polyarthrite rhizomélique"],
    ["Après 50 ans", "CRP élevée"],
    "Maladie",
    "Chercher à chaque fois une artérite à cellules géantes.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Pseudo-polyarthrite rhizomélique", "Polyarthrite psoriasique", "Goutte", "Maladie de Paget")))
C(Carte("v71-195-23", "195-10", "signes", "Tempe et mâchoire", "unique", 4,
    "Quel signe de mastication fait craindre une artérite chez un patient avec PPR ?",
    ["Claudication de la mâchoire"],
    ["Cuir chevelu sensible", "Vue en danger"],
    "Signe",
    "Corticoïdes à forte dose sans attendre la biopsie.",
    ("PNDS Artérite à cellules géantes (Horton), 2024", "https://has-sante.fr/upload/docs/application/pdf/2024-03/pnds_acg_vf_1.pdf"), saisie=unique("+Claudication de la mâchoire", "Craquement articulaire", "Mâchoire luxée", "Dent sensible")))
