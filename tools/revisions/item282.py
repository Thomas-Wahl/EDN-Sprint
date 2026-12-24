"""Item 282 · Maladies inflammatoires chroniques de l’intestin (MICI) chez l’adulte."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CDU = ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 282 MICI", "https://www.snfge.org")
ECCO = ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu")

LOT = Lot(items=[282], theme={282: "gastro"}, icone={282: "stomach"}, etiquette={282: "MICI"})
C = LOT.cartes.append

C(Carte("mici-definitions", "282-01", "maladies", "Crohn et rectocolite hémorragique", "sort", 1,
    "Maladie de Crohn ou rectocolite hémorragique ?",
    ["Atteinte continue débutant au rectum : RCH"],
    ["Transmural", "Rectum"],
    "Topographie",
    "Maladie de Crohn : inflammation chronique pouvant toucher tout le tube digestif de la bouche à l’anus (iléon terminal et côlon surtout), segmentaire et discontinue, transmurale (fistules, abcès, sténoses), avec lésions ano-périnéales fréquentes. Rectocolite hémorragique (RCH) : atteinte limitée au côlon, débutant toujours au rectum et s’étendant de façon continue vers l’amont, limitée à la muqueuse. Les deux évoluent par poussées et rémissions.",
    CDU, saisie=tri("Crohn", "RCH", a=["Atteinte de l’iléon terminal", "Lésions ano-périnéales", "Fistules"], b=["Atteinte rectale constante", "Lésions continues", "Inflammation muqueuse superficielle"])))
C(Carte("mici-lesions", "282-02", "imagerie", "Lésions macroscopiques et microscopiques", "truefalse", 3,
    "Vrai ou faux sur les lésions des MICI ?",
    ["Granulome épithélioïde : Crohn"],
    ["Ulcérations aphtoïdes", "Abcès cryptiques"],
    "Granulome",
    "Crohn : lésions segmentaires, intervalles de muqueuse saine, ulcérations aphtoïdes puis ulcérations profondes en carte de géographie ou longitudinales, aspect pavimenteux, sténoses ; histologie : inflammation transmurale, granulome épithélioïde et gigantocellulaire sans nécrose caséeuse (spécifique mais inconstant, 30 %). RCH : muqueuse érythémateuse, granitée, fragile, saignant au contact, ulcérations superficielles, continues depuis le rectum ; histologie : inflammation muqueuse, abcès cryptiques, déplétion en mucus, distorsion glandulaire.",
    CDU, saisie=vrai_faux("V Le granulome épithélioïde oriente vers un Crohn | Le granulome épithélioïde oriente vers une RCH", "V La RCH donne des lésions continues depuis le rectum | La RCH donne des lésions discontinues épargnant le rectum", "F Le granulome est présent dans la plupart des Crohn | Le granulome manque dans la plupart des Crohn", "F La RCH est une atteinte transmurale | La RCH est une atteinte muqueuse")))
C(Carte("mici-physiopatho", "282-03", "mecanismes", "Physiopathologie des MICI", "multi", 3,
    "Facteurs impliqués dans la physiopathologie des MICI ?",
    ["Dysbiose du microbiote intestinal"],
    ["NOD2", "Facteur environnemental"],
    "Multifactoriel",
    "Les MICI résultent d’une réponse immunitaire muqueuse inappropriée contre le microbiote intestinal chez un sujet génétiquement prédisposé (plus de 200 loci, dont NOD2/CARD15 pour la maladie de Crohn), sous l’influence de facteurs environnementaux. Le tabac aggrave la maladie de Crohn mais protège de la RCH ; l’appendicectomie avant 20 ans protège de la RCH. Autres facteurs : dysbiose, alimentation occidentale, antibiotiques précoces, urbanisation.",
    CDU, saisie=multiple("+Prédisposition génétique", "+Dysbiose du microbiote", "+Tabac aggravant la maladie de Crohn", "+Réponse immunitaire muqueuse dérégulée", "Infection à Helicobacter pylori", "Carence en vitamine C")))
C(Carte("mici-revelation", "282-04", "signes", "Situations révélatrices", "multi", 1,
    "Situations cliniques révélatrices d’une MICI ?",
    ["Diarrhée chronique"],
    ["Sang", "Lésion périnéale"],
    "Révélation",
    "Situations révélatrices : diarrhée chronique (plus de 4 semaines), éventuellement glairo-sanglante, rectorragies et syndrome rectal (faux besoins, épreintes, ténesme : RCH), douleurs abdominales (fosse iliaque droite dans le Crohn iléal, tableau pseudo-appendiculaire), lésions ano-périnéales (fissure atypique, fistule, abcès), amaigrissement, fièvre, anémie, retard de croissance chez l’adolescent, manifestations extradigestives (arthrites, érythème noueux, uvéite, aphtose buccale), complication inaugurale (occlusion, colectasie).",
    CDU, saisie=multiple("+Diarrhée chronique", "+Rectorragies avec syndrome rectal", "+Abcès ou fistule anale", "+Érythème noueux", "Dysphagie isolée", "Prurit anal isolé")))
C(Carte("mici-examens", "282-05", "imagerie", "Examens diagnostiques", "multi", 2,
    "Examens du diagnostic positif d’une MICI ?",
    ["Iléocoloscopie avec biopsies"],
    ["Selles", "Imagerie de l’intestin grêle"],
    "Endoscopie",
    "Diagnostic : iléocoloscopie avec biopsies étagées, en zones saines et pathologiques (examen clé : aspect, topographie, histologie) ; bilan d’extension du grêle par entéro-IRM (ou entéroscanner, vidéocapsule) dans la maladie de Crohn ; IRM pelvienne en cas de lésions ano-périnéales ; endoscopie œsogastroduodénale selon les symptômes. Biologie : CRP, hémogramme (anémie, thrombocytose), albumine, ferritine, B12, folates, calprotectine fécale (marqueur d’inflammation intestinale) ; examens des selles pour éliminer une infection (Clostridioides difficile, CMV en poussée sévère). Les ASCA et pANCA ont peu d’intérêt diagnostique.",
    ECCO, saisie=multiple("+Iléocoloscopie avec biopsies", "+Entéro-IRM", "+Calprotectine fécale", "+Recherche de Clostridioides difficile", "Lavement baryté", "Coproculture seule")))
C(Carte("mici-complications", "282-06", "complications", "Complications des MICI", "match", 2,
    "Associez chaque complication à sa MICI ou sa situation typique.",
    ["Colectasie → colite aiguë grave"],
    ["Cholangite", "Fistule"],
    "Complications",
    "Complications : colite aiguë grave (score de Lichtiger ou critères de Truelove et Witts, urgence médico-chirurgicale), colectasie (dilatation colique supérieure à 6 cm) et perforation, hémorragie, sténoses et occlusion, fistules et abcès (Crohn), cancer colorectal (MICI colique étendue et ancienne, surveillance par chromoendoscopie à partir de 8 ans d’évolution), cholangite sclérosante primitive (surtout RCH, risque de cholangiocarcinome et de cancer colique), thromboses veineuses, dénutrition, complications des traitements (infections opportunistes, lymphomes).",
    CDU, saisie=appariement(("Colectasie", "Colite aiguë grave"), ("Cholangite sclérosante primitive", "RCH"), ("Fistule entéro-cutanée", "Maladie de Crohn"), ("Cancer colorectal", "Colite étendue ancienne"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "mici-definitions": "edn-282-01-v58",
    "mici-complications": "edn-282-06-v58",
    "mici-lesions": "lot-282-02",
    "mici-physiopatho": "lot-282-03",
    "mici-revelation": "lot-282-04",
    "mici-examens": "lot-282-05"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("mici-w-rev", "282-04", "signes", "Révélation d’une MICI", "single", 6,
    "Jeune adulte, diarrhée chronique, douleurs de fosse iliaque droite, fistule anale : diagnostic ?",
    ["Maladie de Crohn"],
    ["Iléon terminal", "Lésions ano-périnéales", "Transmurale"],
    "MICI segmentaire",
    "Maladie de Crohn : diarrhée chronique, douleurs abdominales (FID), amaigrissement, lésions ano-périnéales (fistules, abcès). RCH : diarrhée glairo-sanglante, syndrome rectal.",
    ECCO, saisie=unique("+Maladie de Crohn", "Maladie de Behçet", "Syndrome de l’intestin irritable", "Colite infectieuse aiguë à Campylobacter")))
C(Carte("mici-w-cx", "282-06", "complications", "Complications des MICI", "single", 6,
    "RCH, colon dilaté > 6 cm, fièvre, tachycardie : complication ?",
    ["Colectasie aiguë"],
    ["Mégacôlon toxique", "Perforation", "ASP"],
    "Dilatation",
    "Complications des MICI : colite aiguë grave, colectasie (mégacôlon toxique), perforation, hémorragie, sténoses, fistules, abcès, cancer colorectal (surveillance coloscopique), cholangite sclérosante (RCH).",
    CDU, saisie=unique("+Colectasie aiguë", "Volvulus du sigmoïde", "Diverticulite", "Occlusion du grêle sur bride post-opératoire")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("mici-f-rev1", "282-04", "signes", "Crohn de l’adolescent", "single", 6,
    "Adolescent avec cassure de la courbe de croissance et douleurs abdominales : diagnostic à évoquer ?",
    ["Maladie de Crohn"],
    ["Croissance", "Inflammation"],
    "Révélation",
    "Révélation d’une MICI : diarrhée chronique (éventuellement glairo-sanglante dans la RCH), douleurs abdominales, tableau pseudo-appendiculaire, lésions ano-périnéales, manifestations extradigestives, retard de croissance ou pubertaire chez l’adolescent (Crohn).",
    ECCO, saisie=unique("+Maladie de Crohn", "Rectocolite hémorragique", "Maladie cœliaque", "Syndrome de l’intestin irritable")))
C(Carte("mici-f-cx1", "282-06", "methodologie", "MICI : surveillance endoscopique", "single", 6,
    "Pancolite ulcéreuse : délai d’évolution à partir duquel la surveillance du cancer commence ?",
    ["8 ans"],
    ["Dysplasie", "Chromoendoscopie"],
    "Cancer colorectal",
    "Complications des MICI : colite aiguë grave et colectasie (dilatation colique > 6 cm, urgence médico-chirurgicale), sténoses, fistules, abcès (Crohn), cancer colorectal : surveillance par chromoendoscopie à partir de 8 ans d’évolution d’une colite étendue.",
    ECCO, saisie=unique("+8 ans", "2 ans", "20 ans", "1 an")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("mici-r-def1", "282-01", "maladies", "Crohn ou RCH", "match", 4,
    "Associer caractéristique et MICI",
    ["Associer"],
    ["Continue", "Segmentaire"],
    "Définitions",
    "Maladie de Crohn : inflammation chronique pouvant toucher tout le tube digestif de la bouche à l’anus, segmentaire, transmurale, lésions anopérinéales. Rectocolite hémorragique : atteinte limitée au côlon, débutant au rectum et s’étendant de façon continue vers l’amont, muqueuse. Les deux évoluent par poussées.",
    ECCO, saisie=appariement(("Crohn : topographie", "Bouche à l’anus"), ("RCH : topographie", "Côlon et rectum"), ("Crohn : profondeur", "Transmurale"), ("RCH : profondeur", "Muqueuse"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("mici-o-dg1", "282-05", "imagerie", "MICI : examens diagnostiques", "multiple", 4,
    "Suspicion de maladie de Crohn : examens ?",
    ["Iléocoloscopie avec biopsies", "Entéro-IRM", "Calprotectine fécale", "Examens des selles"],
    ["Extension", "Infection"],
    "Diagnostic",
    "Iléocoloscopie avec biopsies étagées (granulomes épithélioïdes), bilan d’extension du grêle par entéro-IRM, IRM pelvienne en cas de lésions ano-périnéales, endoscopie œsogastroduodénale selon les symptômes ; calprotectine fécale (marqueur d’inflammation intestinale) ; examens des selles pour éliminer une infection. Les ASCA et pANCA ont peu d’intérêt diagnostique.",
    ECCO, saisie=multiple("+Iléocoloscopie avec biopsies", "+Entéro-IRM", "+Calprotectine fécale", "+Examens des selles", "Dosage des pANCA", "Transit baryté du grêle")))
C(Carte("mici-o-dg2", "282-05", "imagerie", "Lésions ano-périnéales : imagerie", "unique", 3,
    "Crohn avec fistule anale complexe : imagerie ?",
    ["IRM pelvienne"],
    ["Abcès", "Périnée"],
    "Périnée",
    "Lésions ano-périnéales de la maladie de Crohn : IRM pelvienne pour cartographier fistules et abcès avant drainage chirurgical et traitement médical.",
    CDU, saisie=unique("+IRM pelvienne", "Échographie abdominale", "Radiographie du bassin", "Scintigraphie leucocytaire")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("mici-a-phy1", "282-03", "mecanismes", "Appendicectomie et MICI", "unique", 3,
    "Appendicectomie avant 20 ans : effet sur la RCH ?",
    ["Protège"],
    ["Environnement", "Colite"],
    "Facteur",
    "L’appendicectomie avant 20 ans protège de la RCH ; le tabac aggrave le Crohn et protège de la RCH. Facteurs environnementaux : alimentation occidentale, antibiotiques précoces, urbanisation ; plus de 200 loci de susceptibilité.",
    CDU, saisie=unique("+Protège", "Aggrave", "Sans effet", "Déclenche")))
C(Carte("mici-a-phy2", "282-03", "mecanismes", "Facteurs de MICI", "truefalse", 3,
    "Physiopathologie des MICI : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Microbiote", "Génétique"],
    "Mécanismes",
    "Réponse immunitaire muqueuse inappropriée contre le microbiote, sur terrain génétique (plus de 200 loci, NOD2 dans le Crohn), sous l’influence de facteurs environnementaux (alimentation occidentale, antibiotiques précoces, urbanisation).",
    CDU, saisie=vrai_faux("V Plus de 200 loci de susceptibilité | Un gène unique de susceptibilité", "V Antibiotiques précoces favorisants | Antibiotiques précoces protecteurs", "V Urbanisation favorisante | Urbanisation protectrice")))
C(Carte("mici-a-les1", "282-02", "biologie", "Lésions de Crohn", "multiple", 3,
    "Maladie de Crohn : lésions macroscopiques typiques ?",
    ["Ulcérations aphtoïdes", "Aspect pavimenteux", "Intervalles sains"],
    ["Discontinu", "Transmural"],
    "Endoscopie",
    "Crohn : ulcérations aphtoïdes puis profondes en carte de géographie, aspect pavimenteux, atteinte segmentaire avec intervalles de muqueuse saine ; granulome épithélioïde et gigantocellulaire sans nécrose caséeuse, spécifique mais inconstant.",
    CDU, saisie=multiple("+Ulcérations aphtoïdes", "+Aspect pavimenteux", "+Intervalles sains", "Atteinte rectale continue", "Nécrose caséeuse")))

# --- couverture 2026-12 (vague 25) ---

# --- couverture 2026-12 (vague 26) ---
C(Carte("mici-r2-cpl1", "282-06", "complications", "MICI : complications", "multiple", 3,
    "Complications des MICI ?",
    ["Colectasie", "Thromboses veineuses", "Cancer colorectal", "Abcès et fistules"],
    ["Intestin", "Chronique"],
    "Complications",
    "Complications des MICI : colite aiguë grave (critères de Truelove et Witts, score de Lichtiger) avec colectasie (dilatation colique supérieure à 6 cm, urgence médico-chirurgicale), perforation, hémorragie ; sténoses, abcès et fistules (Crohn) ; cancer colorectal ; thromboses veineuses ; complications des traitements (infections sous immunosuppresseurs).",
    CDU, saisie=multiple("+Colectasie", "+Thromboses veineuses", "+Cancer colorectal", "+Abcès et fistules", "Cirrhose biliaire primitive", "Ulcère gastrique")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("mici-y2-ex1", "282-05", "imagerie", "Examens diagnostiques des MICI", "match", 2,
    "Associer chaque examen MICI à son objectif.",
    ["Appariement"],
    ["Intestin", "Inflammation"],
    "Bilan",
    "MICI : iléocoloscopie avec biopsies étagées (diagnostic), entéro-IRM (bilan d’extension du grêle), IRM pelvienne (lésions ano-périnéales de la maladie de Crohn, abcès avant drainage chirurgical), calprotectine fécale (marqueur d’inflammation intestinale), endoscopie œsogastroduodénale selon les symptômes ; ASCA et pANCA ont peu d’intérêt diagnostique.",
    CDU, saisie=appariement(("Entéro-IRM", "Extension au grêle"), ("IRM pelvienne", "Fistules ano-périnéales"), ("Calprotectine fécale", "Activité inflammatoire"), ("Iléocoloscopie", "Biopsies étagées"))))

# --- couverture 2026-12 (vague 33) ---
C(Carte("mici-a3-rev1", "282-04", "signes", "MICI : modes de révélation", "multiple", 2,
    "Maladie de Crohn : modes de révélation ?",
    ["Tableau pseudo-appendiculaire", "Fistule anale", "Retard de croissance"],
    ["Inflammation", "Intestin"],
    "Révélation",
    "Situations révélatrices : diarrhée chronique (plus de 4 semaines), éventuellement glairo-sanglante, douleurs abdominales, lésions ano-périnéales (fistule, abcès), tableau pseudo-appendiculaire, manifestations extradigestives, retard de croissance chez l’adolescent, AEG.",
    CDU, saisie=multiple("+Tableau pseudo-appendiculaire", "+Fistule anale", "+Retard de croissance", "Pneumothorax spontané", "Lithiase urinaire isolée")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("mici-c3-trul1", "282-06", "scores", "Colite aiguë grave : scores", "unique", 3,
    "Colite aiguë grave de la RCH : critères classiques ?",
    ["Truelove et Witts"],
    ["RCH", "Gravité"],
    "Critères",
    "Complications des MICI : colite aiguë grave (critères de Truelove et Witts, score de Lichtiger), colectasie (dilatation colique supérieure à 6 cm, urgence médico-chirurgicale), perforation, hémorragie, sténoses, fistules et abcès (Crohn), cancer colorectal, cholangite sclérosante, complications des traitements (infections opportunistes, lymphomes).",
    ECCO, saisie=unique("+Truelove et Witts", "Ranson", "Child-Pugh", "Glasgow-Blatchford")))
C(Carte("mici-c3-trt1", "282-06", "complications", "MICI : complications des traitements", "multiple", 2,
    "MICI : complications des traitements immunosuppresseurs ?",
    ["Infections opportunistes", "Lymphome", "Cancers cutanés"],
    ["MICI", "Immunosuppression"],
    "Complications",
    "Complications des traitements des MICI : infections opportunistes (tuberculose sous anti-TNF, CMV, pneumocystose sous corticoïdes), lymphomes (thiopurines), cancers cutanés non mélanocytaires (thiopurines), toxicité hépatique ou hématologique ; vaccinations et dépistages avant traitement.",
    ECCO, saisie=multiple("+Infections opportunistes", "+Lymphome", "+Cancers cutanés", "Mégacôlon congénital", "Polyglobulie")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("mici-g3-rch1", "282-04", "signes", "RCH : révélation", "multiple", 2,
    "Rectocolite hémorragique : modes de révélation ?",
    ["Rectorragies", "Faux besoins", "Ténesme"],
    ["Côlon", "Inflammation"],
    "Révélation",
    "Rectocolite hémorragique : rectorragies, syndrome dysentérique (émissions glairo-sanglantes, faux besoins, épreintes, ténesme), diarrhée, douleurs abdominales ; atteinte continue débutant au rectum ; manifestations extradigestives (articulaires, cutanées, oculaires, cholangite sclérosante) ; colectasie si poussée grave.",
    ECCO, saisie=multiple("+Rectorragies", "+Faux besoins", "+Ténesme", "Fistule anale complexe", "Dysphagie")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("mici-h3-cpl1", "282-06", "complications", "MICI : complications", "multiple", 2,
    "MICI : complications à connaître ?",
    ["Mégacôlon toxique > 6 cm", "Colite aiguë grave", "Cancer colorectal"],
    ["Intestin", "Inflammation"],
    "Complications",
    "Complications des MICI : colite aiguë grave (score de Lichtiger), mégacôlon toxique (dilatation colique > 6 cm, urgence médico-chirurgicale), perforation, cancer colorectal (surveillance par chromoendoscopie à partir de 8 ans d’évolution d’une colite étendue) ; complications des traitements.",
    CDU, saisie=multiple("+Mégacôlon toxique > 6 cm", "+Colite aiguë grave", "+Cancer colorectal", "Achalasie", "Ulcère gastrique")))
C(Carte("mici-h3-surv1", "282-06", "prises-en-charge", "MICI : surveillance coloscopique", "unique", 3,
    "Colite étendue : début de la surveillance coloscopique ?",
    ["8 ans après le début"],
    ["Intestin", "Cancer"],
    "Surveillance",
    "Surveillance par chromoendoscopie à partir de 8 ans d’évolution d’une colite étendue (dès le diagnostic si cholangite sclérosante primitive).",
    ECCO, saisie=unique("+8 ans après le début", "2 ans après le début", "Dès l’âge de 50 ans", "20 ans après le diagnostic")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("mici-m3-rev1", "282-04", "signes", "MICI : circonstances révélatrices", "truefalse", 2,
    "Circonstances révélatrices d’une MICI : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Intestin", "Diarrhée"],
    "Révélation",
    "Situations révélatrices : diarrhée chronique (plus de 4 semaines), éventuellement glairo-sanglante, douleurs abdominales, altération de l’état général, retard de croissance chez l’enfant, lésions anopérinéales, manifestations extra-intestinales ; rectocolite hémorragique : atteinte continue débutant au rectum (syndrome rectal, rectorragies), colectasie si poussée grave ; maladie de Crohn iléale : douleur de fosse iliaque droite, tableau pseudo-appendiculaire.",
    ECCO, saisie=vrai_faux("V RCH : atteinte continue depuis le rectum | RCH : atteinte segmentaire épargnant le rectum", "V Crohn iléal : tableau pseudo-appendiculaire | Crohn iléal : syndrome rectal", "F Diarrhée chronique : moins de 2 semaines | Diarrhée chronique : plus de 4 semaines")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("mici-n3-cpl1", "282-06", "complications", "MICI : complications", "match", 2,
    "Associer chaque complication de MICI à son élément clé",
    ["Appariement"],
    ["Intestin", "Inflammation"],
    "Complications",
    "Complications des MICI : colite aiguë grave (score de Lichtiger > 10), colectasie (dilatation colique supérieure à 6 cm : urgence médico-chirurgicale), perforation, hémorragie, sténoses et fistules (Crohn), abcès ; cancer colorectal sur MICI colique étendue ancienne : surveillance coloscopique après 8 ans, dès le diagnostic si cholangite sclérosante primitive ; complications des traitements des MICI : tuberculose sous anti-TNF, infections opportunistes.",
    ECCO, saisie=appariement(("Côlon > 6 cm", "Colectasie"), ("Score de Lichtiger > 10", "Colite aiguë grave"), ("Cholangite sclérosante primitive", "Coloscopie dès le diagnostic"), ("Anti-TNF", "Tuberculose"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("mici-o3-rev1", "282-04", "signes", "MICI : situations révélatrices", "match", 2,
    "Associer chaque présentation à la MICI évoquée",
    ["Appariement"],
    ["Intestin", "Inflammation"],
    "Révélation",
    "Situations révélatrices : rectocolite hémorragique (diarrhée glairo-sanglante, syndrome rectal, colectasie si poussée grave) ; maladie de Crohn (diarrhée, douleurs abdominales de la fosse iliaque droite dans le Crohn iléal, lésions ano-périnéales : fistules, abcès, altération de l’état général, retard de croissance chez l’adolescent) ; manifestations extra-intestinales (articulaires, cutanées, oculaires).",
    ECCO, saisie=appariement(("Diarrhée sanglante et syndrome rectal", "Rectocolite hémorragique"), ("Fistule anale complexe", "Maladie de Crohn"), ("Retard pubertaire avec diarrhée", "Crohn de l’adolescent"), ("Masse de la fosse iliaque droite", "Crohn iléal"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("mici-q3-col1", "282-04", "complications", "RCH grave : colectasie", "unique", 2,
    "Poussée grave de rectocolite hémorragique : complication à rechercher à l’imagerie ?",
    ["Colectasie"],
    ["Côlon", "Gravité"],
    "Complication",
    "Situations révélatrices d’une MICI : diarrhée chronique éventuellement glairo-sanglante, douleurs abdominales, lésions anopérinéales, altération de l’état général, retard de croissance chez l’enfant, manifestations extra-intestinales ; poussée grave : colectasie (dilatation colique) et perforation à rechercher.",
    ECCO, saisie=unique("+Colectasie", "Volvulus du sigmoïde", "Pneumatose kystique", "Calcifications pancréatiques")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("mici-t3-mei1", "282-04", "signes", "MICI : signes extra-intestinaux", "multiple", 2,
    "MICI : manifestations extra-intestinales pouvant être révélatrices ?",
    ["Érythème noueux", "Spondyloarthrite", "Uvéite"],
    ["Intestin", "Inflammation"],
    "Manifestations",
    "Situations révélatrices d’une MICI : diarrhée chronique, émissions glairo-sanglantes, douleurs abdominales, altération de l’état général, lésions anopérinéales (Crohn), retard de croissance chez l’enfant, manifestations extra-intestinales (érythème noueux, spondyloarthrite, arthrites, uvéite, aphtose).",
    ECCO, saisie=multiple("+Érythème noueux", "+Spondyloarthrite", "+Uvéite", "Purpura vasculaire", "Zona")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-282-01", "282-01", "maladies", "MICI", "unique", 5,
    "Colite inflammatoire que l’on ne peut classer : quel terme ?",
    ["Colite inclassée"],
    ["5 à 10 % des cas", "Ni Crohn ni RCH"],
    "Diagnostic",
    "MICI inclassée (IBD-U) quand les critères des deux maladies manquent.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 282 MICI", "https://www.snfge.org"), saisie=unique("+Colite inclassée", "Colite microscopique collagène", "Colite ischémique", "Colite radique")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-282-02", "282-01", "sante-publique", "MICI", "unique", 5,
    "MICI : à quel âge survient le pic ?",
    ["20 à 30 ans"],
    ["Second pic plus faible après 50 ans", "Deux sexes"],
    "Repère",
    "Un quart des cas débutent avant 18 ans.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 282 MICI", "https://www.snfge.org"), saisie=unique("+20 à 30 ans", "0 à 2 ans", "8 à 10 ans", "45 à 50 ans")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-282-03", "282-01", "signes", "MICI", "unique", 7,
    "Lésions séparées par du tissu sain : quelle MICI ?",
    ["Maladie de Crohn"],
    ["Discontinues", "Granulomes possibles"],
    "Sémiologie",
    "RCH : continue depuis le rectum.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 282 MICI", "https://www.snfge.org"), saisie=unique("+Maladie de Crohn", "Maladie de Whipple", "Colite microscopique", "Les deux également")))
C(Carte("v70-282-04", "282-02", "signes", "Maladie de Crohn", "unique", 7,
    "Crohn : quel segment touche-t-il le plus souvent ?",
    ["Iléon terminal"],
    ["Souvent avec le côlon droit", "Douleur en fosse iliaque"],
    "Anatomie",
    "RCH : rectum toujours atteint.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 282 MICI", "https://www.snfge.org"), saisie=unique("+Iléon terminal", "Rectum isolé", "Côlon sigmoïde", "Duodénum")))
C(Carte("v70-282-05", "282-05", "biologie", "MICI", "unique", 7,
    "RCH probable : quel anticorps est plus souvent présent ?",
    ["pANCA"],
    ["Fréquents en cas de cholangite sclérosante", "Aide d’appoint"],
    "Biologie",
    "ASCA : plutôt Crohn.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+pANCA", "ASCA", "Anti-CCP", "Anti-transglutaminase")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-282-06", "282-03", "sante-publique", "MICI", "unique", 7,
    "Tabac et rectocolite : quel effet ?",
    ["Plutôt protecteur"],
    ["Poussée à l’arrêt", "Crohn : effet inverse"],
    "Santé publique",
    "Sevrage conseillé malgré tout.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 282 MICI", "https://www.snfge.org"), saisie=unique("+Plutôt protecteur", "Très aggravant", "Aucun lien", "Cause directe")))
C(Carte("v71-282-01", "282-05", "germes", "Poussée de MICI", "unique", 4,
    "Poussée de MICI : quelle bactérie rechercher dans les selles ?",
    ["Clostridioides difficile"],
    ["Toxines", "Surinfection"],
    "Germe",
    "La coproculture et la recherche de toxines de C. difficile précèdent toute escalade du traitement : l’infection peut mimer ou déclencher la poussée.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Clostridioides difficile", "Helicobacter pylori", "Streptococcus gallolyticus", "Listeria monocytogenes")))
C(Carte("v71-282-02", "282-05", "biologie", "Anticorps de la maladie de Crohn", "unique", 6,
    "Crohn : quel anticorps est plus souvent présent ?",
    ["ASCA"],
    ["Levure", "Sérologie d’appoint"],
    "Anticorps",
    "ASCA (anti-Saccharomyces cerevisiae) plutôt dans le Crohn, pANCA plutôt dans la RCH. Aide au classement seulement, jamais au diagnostic.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+ASCA", "Anti-mitochondries", "Anti-LKM1", "pANCA isolés")))
C(Carte("v71-282-03", "282-05", "seuils", "Calprotectine fécale normale", "unique", 6,
    "Calprotectine fécale : au-dessous de quel taux est-elle normale ?",
    ["50 µg/g"],
    ["Inflammation digestive", "Selles"],
    "Seuil",
    "Au-dessous de 50 µg/g, une inflammation intestinale est très peu probable ; au-dessus de 250 µg/g, une MICI active est probable.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+50 µg/g", "500 µg/g", "5 µg/g", "1 000 µg/g")))
C(Carte("v71-282-04", "282-06", "medicaments", "Colite aiguë grave", "unique", 5,
    "Colite aiguë grave d’une RCH : quel traitement de première ligne ?",
    ["Corticoïdes intraveineux"],
    ["Hospitalisation", "Truelove et Witts"],
    "Traitement",
    "Corticoïdes IV en hospitalisation (méthylprednisolone), avec bilan infectieux, scanner et avis chirurgical dès l’entrée.",
    ("ECCO, 2022", "https://doi.org/10.1093/ecco-jcc/jjab177"), saisie=unique("+Corticoïdes intraveineux", "Mésalazine orale", "Azathioprine orale", "Métronidazole intraveineux")))
C(Carte("v71-282-05", "282-06", "seuils", "Réponse aux corticoïdes", "unique", 7,
    "Colite aiguë grave sous corticoïdes IV : quand juger l’échec ?",
    ["Au 3e jour"],
    ["Nombre de selles", "CRP"],
    "Délai",
    "Au 3e jour (score d’Oxford : plus de 8 selles, ou 3 à 8 selles avec CRP > 45 mg/L) : discuter ciclosporine, infliximab ou colectomie.",
    ("ECCO, 2022", "https://doi.org/10.1093/ecco-jcc/jjab177"), saisie=unique("+Au 3e jour", "Après 12 heures", "Au 14e jour", "Après un mois")))
C(Carte("v71-282-06", "282-06", "medicaments", "Sauvetage de la colite grave", "unique", 7,
    "Colite aiguë grave résistant aux corticoïdes : quels médicaments de sauvetage ?",
    ["Infliximab ou ciclosporine"],
    ["Avant la colectomie", "Avis chirurgical"],
    "Traitement",
    "En l’absence de complication, infliximab ou ciclosporine en 2e ligne. Échec ou complication : colectomie subtotale.",
    ("ECCO, 2022", "https://doi.org/10.1093/ecco-jcc/jjab177"), saisie=unique("+Infliximab ou ciclosporine", "Méthotrexate ou azathioprine", "Mésalazine ou budésonide", "Védolizumab ou colchicine")))
C(Carte("v71-282-07", "282-06", "prises-en-charge", "Prévention dans la colite grave", "unique", 5,
    "Colite aiguë grave avec rectorragies : quelle prévention associer d’emblée ?",
    ["HBPM"],
    ["Alitement", "Inflammation"],
    "Prévention",
    "Le risque de thrombose veineuse est élevé pendant une poussée : HBPM préventive malgré les rectorragies.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+HBPM", "IPP", "Fer oral", "Antibiotique")))
C(Carte("v71-282-08", "282-06", "prises-en-charge", "Chirurgie de la RCH", "unique", 6,
    "Rectocolite hémorragique : quelle opération supprime la maladie ?",
    ["Coloproctectomie totale"],
    ["Anastomose iléo-anale", "Réservoir"],
    "Chirurgie",
    "La RCH ne touche que le côlon et le rectum : la coloproctectomie totale avec anastomose iléo-anale la guérit. Le Crohn, lui, récidive après chirurgie.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Coloproctectomie totale", "Résection iléocæcale", "Hémicolectomie gauche", "Colostomie de décharge")))
C(Carte("v71-282-09", "282-06", "prises-en-charge", "Chirurgie du Crohn", "unique", 6,
    "Maladie de Crohn : quelle résection chirurgicale est la plus fréquente ?",
    ["Iléocæcale"],
    ["Sténose", "Épargne digestive"],
    "Chirurgie",
    "L’iléon terminal est le siège habituel des sténoses et fistules. La résection est limitée, car la maladie peut récidiver sur l’anastomose.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Iléocæcale", "Rectale", "Sigmoïdienne", "Duodénale")))
C(Carte("v71-282-10", "282-06", "seuils", "Coloscopie si cholangite sclérosante", "unique", 7,
    "MICI avec cholangite sclérosante primitive : rythme des coloscopies ?",
    ["Tous les ans"],
    ["Dès le diagnostic", "Cancer colorectal"],
    "Surveillance",
    "La cholangite sclérosante primitive multiplie le risque de cancer colorectal : coloscopie annuelle dès son diagnostic, sans attendre 8 ans.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Tous les ans", "Tous les 3 ans", "Tous les 5 ans", "Tous les 10 ans")))
C(Carte("v71-282-11", "282-06", "signes", "Peau et poussée", "unique", 5,
    "MICI : quelle lésion cutanée suit l’évolution des poussées ?",
    ["Érythème noueux"],
    ["Jambes", "Nouures"],
    "Dermatologie",
    "Érythème noueux, aphtes et arthrites périphériques suivent les poussées digestives ; la spondyloarthrite et la cholangite évoluent pour leur compte.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Érythème noueux", "Psoriasis en plaques", "Lichen plan", "Vitiligo")))
C(Carte("v71-282-12", "282-06", "biologie", "Carence du Crohn iléal", "unique", 5,
    "Crohn iléal étendu ou iléon terminal réséqué : quelle vitamine manque ?",
    ["Vitamine B12"],
    ["Macrocytose", "Facteur intrinsèque"],
    "Carence",
    "La vitamine B12 est absorbée par l’iléon terminal : la doser et la substituer après résection de plus de 20 à 30 cm.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Vitamine B12", "Vitamine C", "Vitamine B1", "Vitamine B6")))
C(Carte("v71-282-13", "282-06", "complications", "Lithiase et résection iléale", "unique", 7,
    "Résection iléale étendue pour Crohn : quel type de calcul urinaire favorise-t-elle ?",
    ["Oxalate de calcium"],
    ["Graisses non absorbées", "Hyperoxalurie"],
    "Lithiase",
    "La malabsorption des graisses capte le calcium digestif ; l’oxalate libre est absorbé par le côlon puis éliminé dans l’urine.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Oxalate de calcium", "Cystine", "Phosphate ammoniaco-magnésien", "Xanthine")))
C(Carte("v71-282-14", "282-03", "etiologies", "Antalgiques et MICI", "unique", 6,
    "MICI : quelle classe d’antalgiques peut déclencher une poussée ?",
    ["AINS"],
    ["Prostaglandines", "Automédication"],
    "Facteur déclenchant",
    "Les AINS peuvent déclencher ou aggraver une poussée : préférer le paracétamol.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 282 MICI", "https://www.snfge.org"), saisie=unique("+AINS", "Paracétamol", "Morphiniques", "Néfopam")))
C(Carte("v71-282-15", "282-04", "imagerie", "Une image pour le chirurgien", "unique", 2,
    "Rectocolite hémorragique grave : quelle image fait appeler le chirurgien ?",
    ["Colectasie"],
    ["Transverse de plus de 6 cm", "Risque de perforation"],
    "Image",
    "Le côlon transverse dépasse alors 6 cm.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Colectasie", "Niveaux hydroaériques du grêle", "Coprostase", "Aérobilie")))
C(Carte("v71-282-16", "282-06", "scores", "Six selles et du sang", "unique", 2,
    "Fièvre, pouls, hémoglobine, VS et selles : quel score cote la rectocolite ?",
    ["Truelove et Witts"],
    ["Poussée sévère à hospitaliser", "Au moins six évacuations sanglantes"],
    "Score",
    "Plus de six selles sanglantes et un critère général suffisent.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Truelove et Witts", "Rutgeerts", "Harvey-Bradshaw", "Child-Pugh")))
C(Carte("v71-282-17", "282-06", "medicaments", "Par la veine et sans traîner", "unique", 1,
    "Rectocolite en poussée sévère hospitalisée : quel traitement débuter le jour même ?",
    ["Corticoïdes intraveineux"],
    ["0,8 mg/kg de méthylprednisolone", "Colectomie si échec"],
    "Traitement",
    "On prévient en même temps le chirurgien et on cherche C. difficile.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Corticoïdes intraveineux", "Mésalazine en suppositoire", "Antibiotiques seuls", "Lopéramide")))
C(Carte("v71-282-18", "282-06", "seuils", "Trois jours pour convaincre", "unique", 2,
    "Colite sévère sous méthylprednisolone : à quel moment décider d’un changement ?",
    ["Au 3e jour"],
    ["Critères d’Oxford", "CRP et nombre de selles"],
    "Moment",
    "Huit selles, ou une CRP haute, prédisent la colectomie.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Au 3e jour", "Au 1er jour", "Au 14e jour", "Au 30e jour")))
C(Carte("v71-282-19", "282-06", "medicaments", "Deux bouées avant le bloc", "unique", 3,
    "Échec de la méthylprednisolone dans une RCH sévère : quelles deux options médicales ?",
    ["Infliximab ou ciclosporine"],
    ["Réponse en cinq à sept jours", "Chirurgien prévenu"],
    "Options",
    "Leur efficacité est comparable dans les essais.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Infliximab ou ciclosporine", "Azathioprine ou méthotrexate", "Budésonide ou mésalazine", "Natalizumab ou colchicine")))
C(Carte("v71-282-20", "282-06", "prises-en-charge", "Saigner et coaguler à la fois", "unique", 2,
    "Poussée grave de MICI alitée : quel traitement préventif malgré les saignements ?",
    ["HBPM"],
    ["Risque de thrombose multiplié", "Dose prophylactique"],
    "Traitement",
    "Le risque de phlébite est très élevé pendant les poussées.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+HBPM", "Aspirine", "Bas de laine", "Vitamine K")))
C(Carte("v71-282-21", "282-06", "prises-en-charge", "Guérir en enlevant tout", "unique", 2,
    "Rectocolite réfractaire : quel geste guérit définitivement l’atteinte digestive ?",
    ["Coloproctectomie totale"],
    ["Anastomose iléoanale avec réservoir", "Plus de cancer du côlon à craindre"],
    "Geste",
    "Un réservoir en J rétablit la continuité.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Coloproctectomie totale", "Résection iléocæcale", "Sigmoïdectomie", "Stricturoplastie")))
C(Carte("v71-282-22", "282-06", "prises-en-charge", "Une anastomose à droite", "unique", 2,
    "Sténose iléale terminale de Crohn : quel segment retire-t-on le plus souvent ?",
    ["Iléocæcal"],
    ["Épargne digestive", "Récidive au-dessus de l’anastomose"],
    "Segment",
    "La chirurgie ne guérit pas la maladie de Crohn.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Iléocæcal", "Rectosigmoïdien", "Jéjunal proximal", "Antropylorique")))
C(Carte("v71-282-23", "282-06", "prises-en-charge", "Un foie qui impose la caméra", "unique", 2,
    "Cholangite sclérosante et rectocolite : à quel rythme surveiller le côlon ?",
    ["Tous les ans"],
    ["Dès le diagnostic", "Chromoendoscopie"],
    "Rythme",
    "Le risque de cancer colorectal est multiplié par quatre.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Tous les ans", "Tous les deux mois", "Tous les cinq ans", "Tous les dix ans")))
C(Carte("v71-282-24", "282-06", "signes", "Des bosses rouges sur les tibias", "unique", 1,
    "Nouures des jambes qui apparaissent avec les diarrhées : quelle manifestation de MICI ?",
    ["Érythème noueux"],
    ["Contusiforme", "Disparaît avec la poussée"],
    "Manifestation",
    "Le pyoderma peut évoluer pour son propre compte.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Érythème noueux", "Pyoderma gangrenosum", "Psoriasis", "Purpura vasculaire")))
C(Carte("v71-282-25", "282-06", "biologie", "Une vitamine absorbée tout au bout", "unique", 2,
    "Soixante centimètres d’iléon distal retirés : quelle injection prévoir à vie ?",
    ["Vitamine B12"],
    ["Test de Schilling jadis", "Récepteur du facteur intrinsèque"],
    "Vitamine",
    "Les réserves hépatiques durent trois à cinq ans.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Vitamine B12", "Vitamine C", "Vitamine B1", "Vitamine K")))
C(Carte("v71-282-26", "282-06", "complications", "Des selles grasses aux reins", "unique", 3,
    "Grêle court avec côlon en place : quelle lithiase urinaire guette ?",
    ["Oxalate de calcium"],
    ["Cation capté par les graisses", "Boire et limiter épinards"],
    "Lithiase",
    "Le calcium capté par les graisses laisse l’oxalate s’absorber.",
    ("ECCO · Consensus guidelines on Crohn’s disease and ulcerative colitis", "https://www.ecco-ibd.eu"), saisie=unique("+Oxalate de calcium", "Struvite", "Cystine", "Xanthine")))
C(Carte("v71-282-27", "282-01", "maladies", "Des îlots de muqueuse saine", "unique", 7,
    "Lésions segmentaires et transmurales : quelle maladie inflammatoire ?",
    ["Maladie de Crohn"],
    ["Fistules", "Granulome"],
    "Maladie",
    "Le rectum est souvent épargné.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 282 MICI", "https://www.snfge.org"), saisie=unique("+Maladie de Crohn", "Rectocolite hémorragique", "Colite collagène", "Colite ischémique")))
C(Carte("v71-282-28", "282-02", "signes", "Un coin de l’intestin", "unique", 7,
    "Crohn : quelle zone atteindre à la coloscopie, au-delà du cæcum ?",
    ["Iléon terminal"],
    ["Valvule de Bauhin", "Vitamine B12"],
    "Zone",
    "Une atteinte étendue compromet l’absorption de la vitamine B12.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 282 MICI", "https://www.snfge.org"), saisie=unique("+Iléon terminal", "Jéjunum", "Duodénum", "Papille")))
