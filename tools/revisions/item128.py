"""Item 128 · Ostéopathies fragilisantes."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

COFER = ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr")
GRIO = ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009")
HAS = ("HAS · Ostéodensitométrie, indications de remboursement, 2006", "https://www.has-sante.fr")
OMS = ("OMS · Définition densitométrique de l’ostéoporose, 1994", "https://apps.who.int/iris/handle/10665/39142")

LOT = Lot(items=[128], theme={128: "rhumato"}, icone={128: "joint"}, etiquette={128: "Ostéoporose"})
C = LOT.cartes.append

C(Carte("osp-tscore", "128-01", "seuils", "Définition densitométrique", "slider", 1,
    "T-score définissant l’ostéoporose densitométrique ?",
    ["-2,5"],
    ["Rachis lombaire ou hanche", "Définition OMS"],
    "T-score",
    "Selon l’OMS, l’ostéoporose densitométrique est définie par un T-score inférieur ou égal à -2,5 au rachis lombaire, au col fémoral ou à la hanche totale ; l’ostéopénie par un T-score entre -1 et -2,5. L’ostéoporose est dite sévère ou fracturaire s’il existe en plus une fracture par fragilité.",
    OMS, saisie=curseur("T-score", -2.5, -5, 1, 0.5, "DS")))
C(Carte("osp-fractures-severes", "128-01", "maladies", "Fractures sévères ou non sévères", "sort", 2,
    "Fracture ostéoporotique sévère ou non sévère ?",
    ["Sévères : hanche, vertèbre, fémur distal, humérus proximal, bassin, tibia proximal, 3 côtes"],
    ["Surmortalité", "Seuil de traitement"],
    "Sévérité",
    "Une fracture par fragilité survient pour un traumatisme de faible énergie (chute de sa hauteur). Fractures sévères (associées à une surmortalité) : extrémité supérieure du fémur, vertèbre, fémur distal, humérus proximal, bassin, tibia proximal, trois côtes simultanées. Fractures non sévères : poignet, autres côtes, cheville… Les fractures du crâne, du rachis cervical, des doigts et des orteils ne sont pas ostéoporotiques.",
    GRIO, saisie=tri("Sévère", "Non sévère", a=["Fracture du col fémoral", "Fracture vertébrale", "Fracture de l’humérus proximal"], b=["Fracture du poignet", "Fracture d’une côte isolée", "Fracture de la cheville"])))
C(Carte("osp-epid", "128-02", "sante-publique", "Épidémiologie des fractures", "truefalse", 3,
    "Épidémiologie des fractures ostéoporotiques : vrai ou faux ?",
    ["Environ 400 000 par an en France ; mortalité d’environ 20 % à un an après fracture de hanche"],
    ["Femme après 50 ans", "Sous-traitées"],
    "Fréquence",
    "En France, environ 400 000 fractures de fragilité surviennent chaque année. Après 50 ans, près de 40 % des femmes auront une fracture ostéoporotique. La fracture de l’extrémité supérieure du fémur entraîne une mortalité d’environ 20 % à un an et une perte d’autonomie fréquente. Après une fracture, la majorité des patients ne reçoivent pas de traitement (sous-traitement).",
    COFER, saisie=vrai_faux("V La fracture de hanche augmente la mortalité | La fracture de hanche ne modifie pas la mortalité", "V La plupart des patients fracturés ne sont pas traités | La plupart des patients fracturés sont traités", "F Les fractures ostéoporotiques épargnent les hommes | Les hommes font aussi des fractures ostéoporotiques", "V Environ 400 000 fractures de fragilité par an | Environ 4 000 fractures de fragilité par an")))
C(Carte("osp-physio", "128-03", "mecanismes", "Physiopathologie", "multi", 3,
    "Physiopathologie de l’ostéoporose post-ménopausique ?",
    ["Résorption supérieure à la formation, carence œstrogénique, RANKL, pic de masse osseuse bas"],
    ["Équilibre ostéoblastes-ostéoclastes", "Ostéoclastes"],
    "Remodelage",
    "L’ostéoporose résulte d’un déséquilibre du remodelage osseux au profit de la résorption. À la ménopause, la carence œstrogénique augmente l’expression de RANKL et l’activité ostéoclastique, avec une perte osseuse accélérée surtout trabéculaire ; avec l’âge, la formation ostéoblastique diminue. Un pic de masse osseuse bas (génétique, apports, activité physique, puberté) favorise l’ostéoporose. La microarchitecture est altérée.",
    COFER, saisie=multiple("+Résorption supérieure à la formation", "+Carence œstrogénique", "+Activation ostéoclastique via RANKL", "Pic de masse osseuse élevé", "Défaut de minéralisation", "Excès de vitamine D")))
C(Carte("osp-causes", "128-04", "etiologies", "Causes d’ostéoporose", "sort", 2,
    "Ostéoporose primitive ou secondaire ?",
    ["Primitive : post-ménopausique, sénile ; secondaire : corticoïdes, hypogonadisme, hyperthyroïdie, myélome"],
    ["Bilan systématique", "Homme"],
    "Cause",
    "Ostéoporoses primitives : post-ménopausique, liée à l’âge, idiopathique du sujet jeune. Ostéoporoses secondaires : corticothérapie prolongée, hypogonadisme (dont hormonothérapie anti-aromatase ou anti-androgénique), hyperthyroïdie, hyperparathyroïdie primaire, hypercorticisme, myélome, mastocytose, alcool, tabac, anorexie mentale, malabsorption (maladie cœliaque), insuffisance rénale, polyarthrite rhumatoïde, immobilisation, ostéogenèse imparfaite.",
    COFER, saisie=tri("Primitive", "Secondaire", a=["Femme de 70 ans ménopausée", "Sujet très âgé"], b=["Corticothérapie prolongée", "Hyperthyroïdie", "Myélome", "Inhibiteur de l’aromatase"])))
C(Carte("osp-cortico", "128-04", "seuils", "Ostéoporose cortisonique", "slider", 2,
    "Dose quotidienne de prednisone à risque si prolongée plus de 3 mois ?",
    ["7,5 mg"],
    ["Prévention", "Densitométrie"],
    "Corticoïdes",
    "Une corticothérapie systémique d’au moins 7,5 mg par jour d’équivalent prednisone pendant au moins 3 mois justifie une densitométrie et des mesures de prévention ; un traitement anti-ostéoporotique est souvent indiqué (bisphosphonate) selon l’âge, le T-score et les antécédents fracturaires. La perte osseuse est rapide et le risque de fracture vertébrale élevé, même à T-score modérément bas.",
    GRIO, saisie=curseur("Prednisone (mg/j)", 7.5, 0, 30, 2.5, "mg/j")))
C(Carte("osp-dmo", "128-05", "imagerie", "Indications de la densitométrie", "multi", 1,
    "Indications d’une ostéodensitométrie ?",
    ["Fracture de fragilité, corticothérapie prolongée, pathologie ostéopéniante, ménopause avec facteur de risque"],
    ["Pas de dépistage systématique", "HAS 2006"],
    "Densitométrie",
    "Indications (HAS) : chez tous, fracture par fragilité, corticothérapie de 7,5 mg par jour ou plus pendant au moins 3 mois, pathologie ou traitement inducteur d’ostéoporose (hypogonadisme, hyperthyroïdie, hypercorticisme, hyperparathyroïdie primaire, ostéogenèse imparfaite). Chez la femme ménopausée : antécédent de fracture du col chez un parent du premier degré, IMC inférieur à 19, ménopause avant 40 ans, corticothérapie ancienne. Pas de dépistage systématique de toutes les femmes ménopausées.",
    HAS, saisie=multiple("+Fracture du poignet après une chute", "+Corticothérapie prolongée", "+Ménopause avant 40 ans", "Hypothyroïdie traitée", "Femme de 50 ans sans facteur de risque", "Lombalgie commune isolée")))
C(Carte("osp-bio", "128-06", "biologie", "Bilan biologique", "multi", 1,
    "Bilan biologique de première intention d’une ostéoporose ?",
    ["NFS, CRP, calcémie, phosphatémie, créatinine, électrophorèse des protéines, 25-OH vitamine D"],
    ["Éliminer myélome, ostéomalacie", "Calciurie"],
    "Éliminer",
    "Bilan systématique pour éliminer une ostéopathie maligne ou une ostéomalacie et dépister une cause secondaire : NFS, VS ou CRP, calcémie, albumine, phosphatémie, créatinine avec DFG, électrophorèse des protéines sériques, 25-OH vitamine D, calciurie des 24 heures ; selon le contexte : TSH, PTH, testostérone chez l’homme, anticorps de la maladie cœliaque, cortisol.",
    COFER, saisie=multiple("Dosage de la troponine", "+Calcémie", "+Créatininémie", "+25-OH vitamine D", "Marqueurs tumoraux", "Biopsie osseuse")))
C(Carte("osp-mhd", "128-07", "prises-en-charge", "Mesures hygiéno-diététiques", "multi", 1,
    "Mesures hygiéno-diététiques dans l’ostéoporose ?",
    ["Apports calciques et protéiques, vitamine D si carence, activité en charge, prévention des chutes, arrêt du tabac"],
    ["1 000 à 1 200 mg de calcium", "Domicile"],
    "Hygiène de vie",
    "Mesures : apports calciques alimentaires suffisants (environ 1 000 à 1 200 mg par jour, surtout laitages), apports protéiques suffisants, correction d’une carence en vitamine D, activité physique régulière en charge et travail de l’équilibre, arrêt du tabac, limitation de l’alcool, maintien d’un poids normal, prévention des chutes (correction visuelle, aménagement du domicile, révision des psychotropes et hypotenseurs, chaussage).",
    COFER, saisie=multiple("+Apports calciques alimentaires suffisants", "Repos et décharge", "+Prévention des chutes", "+Arrêt du tabac", "Régime pauvre en protéines", "Repos prolongé au lit")))
C(Carte("osp-ttt", "128-08", "medicaments", "Traitements anti-ostéoporotiques", "match", 2,
    "Associe chaque traitement à sa caractéristique.",
    ["Bisphosphonates : première ligne ; dénosumab : rebond à l’arrêt ; tériparatide : anabolique"],
    ["Ostéonécrose de la mâchoire", "Fractures atypiques"],
    "Molécules",
    "Bisphosphonates (alendronate et risédronate hebdomadaires per os, à jeun, debout 30 minutes avec un verre d’eau ; zolédronate IV annuel) : traitement de première intention ; effets rares : ostéonécrose de la mâchoire (bilan dentaire préalable), fractures fémorales atypiques, syndrome pseudo-grippal (zolédronate) ; contre-indiqués en cas d’insuffisance rénale sévère. Dénosumab (anti-RANKL sous-cutané tous les 6 mois) : perte osseuse rapide et fractures vertébrales multiples à l’arrêt, relais par bisphosphonate obligatoire. Tériparatide (ostéoformateur) : ostéoporose sévère avec au moins 2 fractures vertébrales. Raloxifène : effet vertébral, risque thromboembolique. Traitement hormonal de la ménopause : femme symptomatique en début de ménopause.",
    GRIO, saisie=appariement(("Alendronate", "Prise hebdomadaire à jeun en position debout"), ("Dénosumab", "Rebond fracturaire à l’arrêt"), ("Tériparatide", "Traitement ostéoformateur"), ("Raloxifène", "Risque thromboembolique"))))
C(Carte("osp-indications", "128-08", "prises-en-charge", "Indications du traitement", "truefalse", 3,
    "Indications d’un traitement anti-ostéoporotique : vrai ou faux ?",
    ["Fracture sévère : traiter ; non sévère avec T ≤ -1 ; sans fracture selon T-score et FRAX"],
    ["GRIO 2018", "FRAX"],
    "Seuil",
    "Recommandations françaises : fracture sévère, traitement si T-score inférieur ou égal à -1 (et toujours chez le sujet âgé après fracture de hanche ou vertébrale) ; fracture non sévère, traitement si T-score inférieur ou égal à -2 ; sans fracture, traitement si T-score inférieur ou égal à -3, ou selon le FRAX et les facteurs de risque si T-score entre -2 et -3. Réévaluation à 5 ans.",
    GRIO, saisie=vrai_faux("V Une fracture sévère avec T-score à -1,5 justifie un traitement | Une fracture sévère avec T-score à -1,5 ne justifie pas de traitement", "F Un T-score à -2 sans fracture impose toujours un traitement | Un T-score à -2 sans fracture n’impose pas toujours un traitement", "V Le FRAX aide la décision sans fracture | Le FRAX ne sert qu’après une fracture", "V Le traitement est réévalué à 5 ans | Le traitement est poursuivi à vie sans réévaluation")))
C(Carte("osp-radio", "128-09", "imagerie", "Fracture vertébrale bénigne ou maligne", "sort", 2,
    "Argument radiologique pour une fracture vertébrale ostéoporotique ou maligne ?",
    ["Ostéoporotique : mur postérieur respecté, pédicules visibles, sous T5 ; maligne : pédicule borgne, mur bombant"],
    ["IRM si doute", "Lyse"],
    "Mur postérieur",
    "Fracture vertébrale ostéoporotique : tassement cunéiforme antérieur, biconcave ou en galette, plutôt de T7 à L2, respect du mur postérieur et des pédicules, os d’aspect hypertransparent homogène sans lyse. Arguments pour une cause maligne : fracture au-dessus de T5, pédicule borgne (lyse), bombement du mur vertébral postérieur, ostéolyse corticale, masse des parties molles.",
    COFER, saisie=tri("Ostéoporotique", "Maligne", a=["Mur postérieur respecté", "Tassement cunéiforme de T12", "Pédicules visibles"], b=["Pédicule borgne", "Bombement du mur postérieur", "Fracture de T3"])))
C(Carte("osp-photo-radio", "128-10", "imagerie", "Radiographie de fracture vertébrale", "single", 2,
    "Radiographie : tassement cunéiforme de L1, os hypertransparent, mur postérieur respecté. Diagnostic ?",
    ["Fracture vertébrale ostéoporotique"],
    ["Femme âgée", "Hauteur antérieure diminuée"],
    "Tassement",
    "Un tassement cunéiforme antérieur (diminution de la hauteur du mur antérieur), avec une trame osseuse raréfiée et des travées verticales accentuées, un mur postérieur et des pédicules respectés, chez une femme âgée, évoque une fracture vertébrale ostéoporotique, qui impose un bilan et un traitement.",
    COFER, saisie=unique("+Fracture vertébrale ostéoporotique", "Métastase vertébrale lytique", "Spondylodiscite", "Hernie discale")))
C(Carte("osp-irm", "128-11", "imagerie", "IRM d’une fracture vertébrale", "truefalse", 3,
    "IRM d’une fracture vertébrale ostéoporotique récente : vrai ou faux ?",
    ["Hyposignal T1 en bande, hypersignal STIR, graisse partiellement conservée, pas de masse épidurale"],
    ["Fracture récente", "Maligne : hyposignal T1 diffus"],
    "Signal",
    "À l’IRM, une fracture ostéoporotique récente montre un œdème (hyposignal T1, hypersignal T2 avec saturation de la graisse ou STIR) en bande sous le plateau fracturé, avec persistance d’un signal graisseux normal dans une partie du corps vertébral, sans atteinte des pédicules ni masse épidurale. Une fracture maligne donne un hyposignal T1 diffus et homogène de tout le corps vertébral, une atteinte pédiculaire, un mur postérieur convexe et une épidurite.",
    COFER, saisie=vrai_faux("V L’œdème donne un hypersignal STIR | L’œdème donne un hyposignal STIR", "V Une partie du signal graisseux est conservée | Le signal graisseux disparaît complètement", "F Une masse épidurale est habituelle | Une masse épidurale évoque une cause maligne", "V Un hyposignal T1 diffus de toute la vertèbre évoque une cause maligne | Un hyposignal T1 diffus de toute la vertèbre évoque une cause ostéoporotique")))
C(Carte("osp-osteomalacie-def", "128-12", "maladies", "Ostéomalacie", "truefalse", 1,
    "Ostéomalacie : vrai ou faux ?",
    ["Défaut de minéralisation de la matrice osseuse, surtout par carence en vitamine D"],
    ["Phosphore", "Rachitisme chez l’enfant"],
    "Minéralisation",
    "L’ostéomalacie est un défaut de minéralisation de la matrice osseuse (accumulation de tissu ostéoïde non minéralisé), le plus souvent due à une carence en vitamine D (défaut d’exposition solaire, malabsorption, insuffisance rénale ou hépatique, anticonvulsivants), plus rarement à une fuite rénale de phosphate (diabète phosphaté, ostéomalacie oncogénique liée au FGF23). Chez l’enfant, c’est le rachitisme.",
    COFER, saisie=vrai_faux("V C’est un défaut de minéralisation | C’est une perte de matrice osseuse normalement minéralisée", "V La carence en vitamine D est la première cause | La carence en vitamine D est une cause rare", "F C’est une diminution de la matrice minéralisée normale | C’est un défaut de minéralisation de la matrice osseuse", "V Chez l’enfant, elle correspond au rachitisme | Chez l’enfant, elle correspond à l’ostéogenèse imparfaite")))
C(Carte("osp-osteomalacie-signes", "128-13", "signes", "Diagnostic de l’ostéomalacie", "multi", 2,
    "Signes évocateurs d’ostéomalacie ?",
    ["Douleurs osseuses diffuses, faiblesse proximale, stries de Looser-Milkman, PAL élevées, hypophosphatémie"],
    ["Démarche dandinante", "Hyperparathyroïdie secondaire"],
    "Fissures osseuses",
    "Clinique : douleurs osseuses diffuses (bassin, côtes, hanches), faiblesse musculaire proximale avec démarche dandinante, fissures ou fractures. Radiographies : déminéralisation floue, stries de Looser-Milkman (fissures perpendiculaires à la corticale, branches pubiennes, cols fémoraux, côtes, omoplates). Biologie : calcémie normale ou basse, phosphatémie basse, phosphatases alcalines élevées, 25-OH vitamine D effondrée, PTH élevée (hyperparathyroïdie secondaire), calciurie basse.",
    COFER, saisie=multiple("+Stries de Looser-Milkman", "Phosphatases alcalines basses", "+Hypophosphatémie", "+Faiblesse musculaire proximale", "Hypercalciurie", "PTH effondrée")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "osp-dmo": "osteo-dxa",
    "osp-tscore": "edn-128-tscore",
    "osp-epid": "edn-128-hanche",
    "osp-physio": "edn-128-oestrogenes",
    "osp-causes": "edn-128-corticoides",
    "osp-bio": "edn-128-calcemie",
    "osp-mhd": "edn-128-chutes",
    "osp-ttt": "edn-128-bisphosphonates",
    "osp-radio": "edn-128-cuneiforme",
    "osp-osteomalacie-def": "edn-128-mineralisation",
    "osp-osteomalacie-signes": "edn-128-pal"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("osp-v-mhd", "128-07", "prises-en-charge", "Mesures hygiéno-diététiques de l’ostéoporose", "truefalse", 5,
    "Mesures hygiéno-diététiques dans l’ostéoporose : vrai ou faux ?",
    ["Calcium alimentaire, vitamine D, activité, chutes"],
    ["Laitages", "Charge", "Équilibre"],
    "Hygiène de vie",
    "Mesures : apports calciques surtout alimentaires (≈ 1 g/j), apports protéiques suffisants, correction d’une carence en vitamine D, activité physique en charge, arrêt du tabac, limitation de l’alcool, prévention des chutes (vue, domicile, médicaments sédatifs).",
    GRIO, saisie=vrai_faux("V L’activité physique en charge est recommandée | Le repos est recommandé pour l’os",
                           "V Les apports calciques sont surtout alimentaires | Les apports calciques sont surtout en comprimés",
                           "F Le tabac est sans effet sur l’os | Le tabac fragilise l’os")))
C(Carte("osp-v-dmo", "128-05", "imagerie", "Indication d’ostéodensitométrie", "single", 6,
    "Corticothérapie prévue plus de 3 mois à ≥ 7,5 mg/j. Examen osseux ?",
    ["Ostéodensitométrie"],
    ["Corticoïdes", "T-score", "Absorptiométrie"],
    "Remboursée",
    "Indications d’ostéodensitométrie : fracture de fragilité, corticothérapie ≥ 3 mois à ≥ 7,5 mg/j d’équivalent prednisone, pathologie ou traitement ostéopéniant (hypogonadisme, hyperthyroïdie, hyperparathyroïdie, anti-aromatases), et chez la femme ménopausée avec facteurs de risque. Radiographies ou IRM pour une fracture vertébrale.",
    HAS, saisie=unique("+Ostéodensitométrie", "Scintigraphie osseuse", "Radiographies du rachis complet", "IRM du bassin")))
C(Carte("osp-v-bio", "128-06", "biologie", "Bilan d’une fracture vertébrale", "single", 6,
    "Tassement vertébral, VS élevée, anémie. Examen biologique clé ?",
    ["Électrophorèse des protéines"],
    ["Pic", "Myélome", "Gammapathie"],
    "Écarter une malignité",
    "Bilan de première intention d’une ostéoporose : NFS, VS ou CRP, calcémie, phosphatémie, créatinine, électrophorèse des protéines sériques (myélome), 25-OH vitamine D, ± TSH, PTH selon le contexte. Une anémie et une VS élevée doivent faire rechercher un myélome.",
    COFER, saisie=unique("+Électrophorèse des protéines", "Dosage de la PTH", "Ferritine", "Marqueurs du remodelage osseux")))
C(Carte("osp-v-malacie", "128-13", "biologie", "Biologie de l’ostéomalacie", "multi", 6,
    "Biologie évocatrice d’une ostéomalacie carentielle ?",
    ["PAL élevées, hypocalcémie, 25-OH-D basse"],
    ["Minéralisation", "Hypophosphatémie", "Looser"],
    "Carence",
    "Ostéomalacie carentielle : hypocalcémie, hypophosphatémie, phosphatases alcalines élevées, 25-OH vitamine D effondrée, PTH élevée (hyperparathyroïdie secondaire), calciurie basse. Clinique : douleurs osseuses diffuses, faiblesse musculaire proximale, stries de Looser-Milkman.",
    COFER, saisie=multiple("+Phosphatases alcalines élevées", "+Hypocalcémie", "+Vitamine D effondrée", "Hypercalcémie", "Pic monoclonal")))
C(Carte("osp-v-radio", "128-10", "imagerie", "Tassement ostéoporotique", "multi", 6,
    "Radiographie : arguments pour un tassement vertébral ostéoporotique ?",
    ["Mur postérieur intact, pédicules visibles"],
    ["Bénin", "Malin", "Contour"],
    "Pas de lyse",
    "Tassement ostéoporotique : déformation cunéiforme ou biconcave, os hypertransparent, mur postérieur respecté, pédicules visibles, corticales continues, pas de lyse. Arguments pour une cause maligne : recul du mur postérieur, vertèbre borgne (pédicule effacé), lyse, atteinte au-dessus de T5.",
    COFER, saisie=multiple("+Mur postérieur respecté", "+Pédicules visibles", "+Corticale continue", "Recul du mur postérieur", "Vertèbre borgne")))
C(Carte("osp-v-def", "128-12", "maladies", "Définition de l’ostéomalacie", "single", 5,
    "Défaut de minéralisation de la matrice osseuse chez l’adulte ?",
    ["Ostéomalacie"],
    ["Ostéoïde", "Rachitisme adulte", "Vitamine D"],
    "Matrice non calcifiée",
    "Ostéomalacie : défaut de minéralisation de la matrice osseuse (accumulation de tissu ostéoïde), surtout par carence en vitamine D, plus rarement par fuite rénale de phosphate. Équivalent adulte du rachitisme. Ostéoporose : diminution de la masse osseuse normalement minéralisée.",
    COFER, saisie=unique("+Ostéomalacie", "Ostéoporose", "Ostéonécrose", "Maladie de Paget")))
C(Carte("osp-w-mhd-calc", "128-07", "prises-en-charge", "Mesures hygiéno-diététiques", "single", 6,
    "Ostéoporose : apport calcique quotidien recommandé ?",
    ["1 000 à 1 200 mg"],
    ["Laitages", "Alimentation", "Eaux minérales"],
    "Apport alimentaire",
    "Apports calciques recommandés : 1 000 à 1 200 mg/j, de préférence alimentaires ; vitamine D si carence ; apports protéiques suffisants ; activité physique en charge ; prévention des chutes ; arrêt du tabac.",
    GRIO, saisie=unique("+1 000 à 1 200 mg", "200 mg", "3 000 mg", "Pas d’apport particulier recommandé")))
C(Carte("osp-w-mhd-chutes", "128-07", "prises-en-charge", "Prévention des fractures", "single", 6,
    "Ostéoporose du sujet âgé : mesure non médicamenteuse réduisant le risque de fracture ?",
    ["Prévention des chutes"],
    ["Équilibre", "Domicile", "Kinésithérapie"],
    "Facteur de risque",
    "Chez le sujet âgé, la prévention des chutes (activité physique, travail de l’équilibre, aménagement du domicile, révision des médicaments) réduit le risque de fracture, en complément du traitement.",
    GRIO, saisie=unique("+Prévention des chutes", "Repos au lit", "Régime sans laitage", "Immobilisation par corset prolongé")))
C(Carte("osp-w-dmo-site", "128-05", "imagerie", "Ostéodensitométrie", "single", 6,
    "Ostéodensitométrie : sites de mesure ?",
    ["Rachis lombaire et hanche"],
    ["Absorptiométrie", "DXA", "Deux sites"],
    "Sites de référence",
    "L’ostéodensitométrie par absorptiométrie biphotonique (DXA) mesure la densité au rachis lombaire et à l’extrémité supérieure du fémur ; le T-score le plus bas est retenu.",
    HAS, saisie=unique("+Rachis lombaire et hanche", "Crâne", "Calcanéum", "Phalanges des mains par échographie")))
C(Carte("osp-w-bio-pth", "128-06", "biologie", "Bilan de l’ostéoporose", "single", 6,
    "Ostéoporose avec hypercalcémie et phosphore bas : cause secondaire à évoquer ?",
    ["Hyperparathyroïdie primaire"],
    ["PTH", "Parathyroïde", "Calcium"],
    "Cause endocrinienne",
    "Le bilan de première intention (NFS, CRP, calcémie, phosphatémie, créatinine, électrophorèse des protéines, 25-OH-D) recherche une cause secondaire : hypercalcémie et hypophosphatémie évoquent une hyperparathyroïdie primaire.",
    COFER, saisie=unique("+Hyperparathyroïdie primaire", "Hypothyroïdie", "Ostéomalacie", "Insuffisance rénale chronique")))
C(Carte("osp-w-malacie-pal", "128-13", "biologie", "Ostéomalacie", "single", 6,
    "Ostéomalacie carentielle : évolution des phosphatases alcalines ?",
    ["Augmentées"],
    ["Ostéoblastes", "Enzymes", "Remodelage"],
    "Activité ostéoblastique",
    "Ostéomalacie carentielle : phosphatases alcalines élevées, calcémie et phosphatémie basses ou normales-basses, 25-OH-D effondrée, PTH élevée, calciurie basse.",
    COFER, saisie=unique("+Augmentées", "Effondrées", "Normales", "Indétectables")))
C(Carte("osp-w-radio-malin", "128-10", "imagerie", "Tassement vertébral", "single", 6,
    "Tassement vertébral : signe radiographique évoquant une origine maligne ?",
    ["Lyse d’un pédicule"],
    ["Vertèbre borgne", "Corticale", "Métastase"],
    "Destruction osseuse",
    "Arguments de malignité : lyse pédiculaire (vertèbre borgne), recul du mur postérieur, lyse corticale, tassement au-dessus de T4, épidurite. L’ostéoporose respecte le mur postérieur et les pédicules.",
    COFER, saisie=unique("+Lyse d’un pédicule", "Mur postérieur respecté", "Os déminéralisé", "Tassements multiples étagés")))
C(Carte("osp-w-malacie-cause", "128-12", "etiologies", "Ostéomalacie", "single", 6,
    "Cause la plus fréquente d’ostéomalacie ?",
    ["Carence en vitamine D"],
    ["Soleil", "Malabsorption", "Peau"],
    "Défaut de minéralisation",
    "L’ostéomalacie est un défaut de minéralisation de la matrice osseuse, surtout par carence en vitamine D (faible exposition solaire, malabsorption) ; plus rarement fuite de phosphate.",
    COFER, saisie=unique("+Carence en vitamine D", "Excès de calcium", "Corticothérapie", "Traitement par bisphosphonates")))
C(Carte("osp-w-causes-hypog", "128-04", "etiologies", "Ostéoporose secondaire", "single", 6,
    "Homme, ostéoporose, baisse de libido : cause secondaire à rechercher ?",
    ["Hypogonadisme"],
    ["Testostérone", "Hormones", "Androgènes"],
    "Cause endocrinienne",
    "Chez l’homme, une ostéoporose est souvent secondaire : hypogonadisme, corticothérapie, alcool, hyperthyroïdie, hyperparathyroïdie, myélome, malabsorption. Doser la testostérone.",
    COFER, saisie=unique("+Hypogonadisme", "Hypothyroïdie", "Hypercalciurie familiale", "Diabète de type 1")))
C(Carte("osp-w-def-fract", "128-01", "maladies", "Définition de l’ostéoporose", "single", 6,
    "Fracture de l’extrémité supérieure du fémur après chute de sa hauteur, T-score -2 : ostéoporose ?",
    ["Oui, fracture sévère"],
    ["Clinique", "Fragilité", "Traumatisme faible"],
    "Diagnostic fracturaire",
    "L’ostéoporose est définie par un T-score ≤ -2,5 ou par une fracture de fragilité ; une fracture sévère (hanche, vertèbre, fémur distal, humérus proximal, bassin, 3 côtes) justifie le traitement même si le T-score est > -2,5.",
    GRIO, saisie=unique("+Oui, fracture sévère", "Non, le T-score est normal", "Non, simple ostéopénie", "Oui, à confirmer par scintigraphie")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("osp-z-bi1", "128-06", "biologie", "Bilan de 1re intention", "truefalse", 5,
    "Bilan biologique d’une ostéoporose : vrai ou faux ?",
    ["Vrai"],
    ["Myélome", "Cause", "Ostéomalacie"],
    "Bilan",
    "Le bilan systématique (NFS, VS/CRP, électrophorèse des protéines, calcémie, phosphatémie, créatinine, 25-OH vitamine D) élimine une ostéopathie maligne (myélome) ou une ostéomalacie et dépiste une cause secondaire ; une VS élevée fait rechercher un myélome.",
    GRIO, saisie=vrai_faux("V L’électrophorèse des protéines recherche un myélome | L’électrophorèse des protéines est inutile",
                           "V Le bilan dépiste une ostéomalacie | Le bilan ne peut pas dépister d’ostéomalacie",
                           "V Une VS élevée fait chercher un myélome | Une VS élevée est attendue dans l’ostéoporose")))
C(Carte("osp-z-bi2", "128-06", "biologie", "Selon l’orientation", "match", 5,
    "Associez l’orientation clinique au dosage complémentaire.",
    ["Homme : testostérone", "Diarrhée chronique : anticorps de la maladie cœliaque", "Hypercalcémie : PTH"],
    ["Hormone mâle", "Intestin", "Parathyroïde"],
    "Orientation",
    "Selon le contexte : testostérone chez l’homme, anticorps de la maladie cœliaque si malabsorption, PTH si hypercalcémie, calciurie des 24 heures, TSH si hyperthyroïdie suspectée.",
    GRIO, saisie=appariement(("Ostéoporose chez l’homme", "Testostérone"), ("Diarrhée chronique et carences", "Anticorps anti-transglutaminase"), ("Calcémie élevée", "PTH"))))
C(Carte("osp-z-bi3", "128-06", "biologie", "Calciurie", "single", 5,
    "Ostéoporose : dosage urinaire du bilan de première intention ?",
    ["Calciurie des 24 heures"],
    ["Urine", "Calcium", "Fuite"],
    "Bilan",
    "La calciurie des 24 heures dépiste une hypercalciurie (fuite rénale de calcium) ou une carence d’apport.",
    COFER, saisie=unique("+Calciurie des 24 heures", "Protéinurie de Bence Jones isolée", "Glycosurie", "Cétonurie")))
C(Carte("osp-z-ca1", "128-04", "etiologies", "Ostéoporose cortisonique", "truefalse", 5,
    "Ostéoporose cortisonique : vrai ou faux ?",
    ["Vrai"],
    ["Rapidité", "Vertèbres", "T-score"],
    "Corticoïdes",
    "Sous corticoïdes (≥ 7,5 mg/j d’équivalent prednisone ≥ 3 mois), la perte osseuse est rapide, le risque de fracture vertébrale élevé, et un traitement anti-ostéoporotique est souvent indiqué même à T-score modérément bas.",
    GRIO, saisie=vrai_faux("V La perte osseuse est rapide | La perte osseuse est très lente",
                           "V Le risque de fracture vertébrale est élevé | Le risque vertébral est nul",
                           "V Un traitement est discuté même à T-score modérément bas | Un traitement exige un T-score < -4")))
C(Carte("osp-z-ca2", "128-04", "etiologies", "Causes iatrogènes", "multi", 5,
    "Médicaments responsables d’ostéoporose secondaire ?",
    ["Corticoïdes au long cours", "Anti-aromatases", "Agonistes de la GnRH"],
    ["Hormones", "Sein", "Prostate"],
    "Iatrogénie",
    "Causes iatrogènes : corticothérapie prolongée, hormonothérapie anti-aromatase (cancer du sein), traitement anti-androgénique (cancer de la prostate), lévothyroxine en excès.",
    COFER, saisie=multiple("+Corticoïdes au long cours", "+Anti-aromatases", "+Agonistes de la GnRH", "Paracétamol", "Amoxicilline")))
C(Carte("osp-z-ca3", "128-04", "etiologies", "Formes primitives", "single", 5,
    "Ostéoporose sans cause chez un homme de {28-40} ans, bilan normal : forme ?",
    ["Idiopathique du sujet jeune"],
    ["Primitive", "Âge", "Exclusion"],
    "Primitive",
    "Formes primitives : post-ménopausique, sénile, et idiopathique du sujet jeune (après élimination de toute cause secondaire).",
    COFER, saisie=unique("+Idiopathique du sujet jeune", "Post-ménopausique", "Cortisonique", "Sénile du sujet très âgé de plus de 80 ans")))
C(Carte("osp-z-dm1", "128-05", "imagerie", "Pas de dépistage de masse", "truefalse", 5,
    "Ostéodensitométrie : vrai ou faux ?",
    ["Vrai"],
    ["Population", "Ciblage", "Technique"],
    "Indications",
    "Pas de dépistage systématique de toutes les femmes ménopausées : indications ciblées (fracture de fragilité, corticothérapie ≥ 7,5 mg/j ≥ 3 mois, pathologie ou traitement inducteur, et chez la femme ménopausée : IMC < 19, ménopause avant 40 ans, fracture du col chez un parent du 1er degré). Technique : absorptiométrie biphotonique.",
    HAS, saisie=vrai_faux("V Toutes les femmes ménopausées ne sont pas dépistées | Chaque femme ménopausée est dépistée",
                          "V Un parent avec fracture du col est une indication | Un parent avec fracture du col n’est pas une indication",
                          "V La technique est l’absorptiométrie biphotonique | La technique est l’échographie du calcanéum")))
C(Carte("osp-z-dm2", "128-05", "imagerie", "Fracture vertébrale récente", "single", 5,
    "Fracture vertébrale suspecte : imagerie pour dater et distinguer bénin de malin ?",
    ["IRM"],
    ["Œdème", "Moelle osseuse", "Âge de la fracture"],
    "Imagerie",
    "L’IRM date une fracture vertébrale (œdème) et aide à distinguer une fracture ostéoporotique d’une fracture pathologique tumorale.",
    HAS, saisie=unique("+IRM", "Ostéodensitométrie", "Échographie", "Scintigraphie thyroïdienne")))
C(Carte("osp-z-dm3", "128-05", "imagerie", "Traitement inducteur", "multi", 5,
    "Indications d’ostéodensitométrie quel que soit l’âge ?",
    ["Fracture de fragilité", "Corticothérapie prolongée", "Hypogonadisme prolongé"],
    ["Traumatisme minime", "Corticoïdes", "Hormones"],
    "Indications",
    "Indications quel que soit l’âge : fracture de fragilité, corticothérapie ≥ 7,5 mg/j ≥ 3 mois, pathologie ou traitement inducteur d’ostéoporose (hypogonadisme prolongé, hyperparathyroïdie, hyperthyroïdie).",
    HAS, saisie=multiple("+Fracture de fragilité", "+Corticothérapie prolongée", "+Hypogonadisme prolongé", "Hypertension artérielle", "Lombalgie commune")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("osp-u-om1", "128-13", "imagerie", "Stries de Looser-Milkman", "single", 5,
    "Radiographie : fissures perpendiculaires à la corticale des branches pubiennes : diagnostic ?",
    ["Ostéomalacie"],
    ["Vitamine D", "Minéralisation", "Looser-Milkman"],
    "Signe radiologique",
    "Ostéomalacie : déminéralisation floue, stries de Looser-Milkman (fissures perpendiculaires à la corticale) aux branches pubiennes, cols fémoraux, côtes ; douleurs osseuses, faiblesse musculaire proximale.",
    COFER, saisie=unique("+Ostéomalacie", "Ostéoporose commune", "Maladie de Paget", "Métastases condensantes")))
C(Carte("osp-u-om2", "128-13", "biologie", "Biologie de l’ostéomalacie", "multi", 5,
    "Ostéomalacie carentielle : anomalies biologiques ?",
    ["25-OH vitamine D basse", "Phosphatases alcalines élevées", "PTH élevée", "Phosphatémie basse"],
    ["Carence", "Os", "Parathyroïde"],
    "Biologie",
    "Ostéomalacie carentielle : 25-OH vitamine D basse, phosphatases alcalines élevées, hyperparathyroïdie secondaire, phosphatémie basse ; calcémie normale ou basse, calciurie basse.",
    COFER, saisie=multiple("+25-OH vitamine D basse", "+Phosphatases alcalines élevées", "PTH basse", "+Phosphatémie basse", "Hypercalciurie", "Calcémie élevée")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("osp-f-def1", "128-01", "seuils", "Ostéoporose : traumatisme", "single", 5,
    "Fracture par fragilité : définition du traumatisme en cause ?",
    ["Faible énergie, chute de sa hauteur"],
    ["Fragilité", "Traumatisme"],
    "Définition",
    "Ostéoporose densitométrique : T-score ≤ -2,5 au rachis lombaire ou à la hanche ; fracturaire s’il existe en plus une fracture par fragilité, survenant pour un traumatisme de faible énergie (chute de sa hauteur ou moins).",
    GRIO, saisie=unique("+Faible énergie, chute de sa hauteur", "Accident de la voie publique", "Chute d’un étage", "Sport de contact")))
C(Carte("osp-f-mal1", "128-12", "etiologies", "Ostéomalacie : phosphate", "single", 6,
    "Ostéomalacie avec hypophosphatémie, vitamine D normale, FGF23 élevé : cause ?",
    ["Ostéomalacie oncogénique"],
    ["Tumeur", "Fuite rénale"],
    "Cause rare",
    "Ostéomalacie : accumulation de tissu ostéoïde non minéralisé, surtout par carence en vitamine D ; plus rarement fuite rénale de phosphate (tubulopathie, ostéomalacie oncogénique par sécrétion tumorale de FGF23, rachitisme hypophosphatémique).",
    COFER, saisie=unique("+Ostéomalacie oncogénique", "Hyperparathyroïdie primaire", "Ostéoporose cortisonique", "Maladie de Paget")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("osp-e-poids1", "128-07", "prises-en-charge", "Ostéoporose : poids", "single", 4,
    "Ostéoporose : objectif pondéral ?",
    ["Éviter la maigreur"],
    ["IMC", "Facteur de risque", "Fracture"],
    "Objectif",
    "Mesures hygiéno-diététiques : apports calciques et protéiques suffisants, vitamine D si carence, activité physique en charge, travail de l’équilibre, maintien d’un poids normal (la maigreur est un facteur de risque), arrêt du tabac, prévention des chutes.",
    GRIO, saisie=unique("+Éviter la maigreur", "Perdre 10 % du poids", "Régime hyperprotidique strict", "Prise de poids")))
C(Carte("osp-e-equ1", "128-07", "prises-en-charge", "Ostéoporose : activité", "single", 4,
    "Ostéoporose : type d’exercice réduisant les chutes ?",
    ["Travail de l’équilibre"],
    ["Kinésithérapie", "Sujet âgé", "Fracture"],
    "Exercice",
    "L’activité physique en charge et le travail de l’équilibre réduisent le risque de chute et donc de fracture.",
    GRIO, saisie=unique("+Travail de l’équilibre", "Natation", "Repos", "Étirements passifs")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("osp-d-rx1", "128-10", "imagerie", "Tassement ostéoporotique", "single", 4,
    "Tassement vertébral ostéoporotique : forme radiographique typique ?",
    ["Cunéiforme antérieur"],
    ["Coin", "Hauteur"],
    "Forme",
    "Fracture vertébrale ostéoporotique : tassement cunéiforme antérieur (diminution de la hauteur du mur antérieur), mur postérieur respecté, trame osseuse raréfiée aux travées verticales accentuées. Arguments pour une cause maligne : atteinte du mur postérieur ou du pédicule (vertèbre borgne), lyse, au-dessus de T4.",
    COFER, saisie=unique("+Cunéiforme antérieur", "Recul du mur postérieur", "Lyse d’un pédicule", "Vertèbre en ivoire")))
C(Carte("osp-d-rx2", "128-10", "imagerie", "Trame ostéoporotique", "single", 5,
    "Ostéoporose : aspect radiographique de la trame vertébrale ?",
    ["Raréfiée, travées verticales accentuées"],
    ["Hypertransparence", "Corps vertébral"],
    "Trabéculaire",
    "La raréfaction des travées horizontales fait ressortir les travées verticales : aspect strié, hypertransparent.",
    COFER, saisie=unique("+Raréfiée, travées verticales accentuées", "Densifiée en bandes horizontales", "Condensation en vertèbre d’ivoire", "Normale, en dehors de la fracture")))
C(Carte("osp-d-rx3", "128-10", "imagerie", "Tassement suspect", "multi", 5,
    "Tassement vertébral : arguments pour une cause maligne ?",
    ["Mur postérieur, pédicule, au-dessus de T4"],
    ["Néoplasie", "Vertèbre borgne"],
    "Malignité",
    "Arguments pour un tassement malin : recul ou convexité du mur postérieur, lyse d’un pédicule (vertèbre borgne), siège au-dessus de T4, ostéolyse corticale.",
    COFER, saisie=multiple("+Atteinte du mur postérieur", "+Lyse d’un pédicule", "+Siège au-dessus de T4", "Tassement cunéiforme antérieur", "Trame raréfiée diffuse")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("ost-m-rx1", "128-09", "imagerie", "Fracture vertébrale bénigne ou maligne", "match", 5,
    "Tassement vertébral : associer signe et nature",
    ["Associer"],
    ["Radiographie", "Mur postérieur"],
    "Orientation",
    "Fracture ostéoporotique : os d’aspect hypertransparent homogène sans lyse, vertèbre biconcave ou cunéiforme, plutôt de T7 à L2, corticale et pédicules respectés, mur postérieur intact. Maligne : ostéolyse corticale, pédicule absent (vertèbre borgne), au-dessus de T5, masse des parties molles, recul du mur postérieur.",
    COFER, saisie=appariement(("Vertèbre biconcave homogène", "Ostéoporotique"), ("Pédicule effacé", "Métastatique"), ("Masse des parties molles", "Maligne"), ("Fracture au-dessus de T5", "Suspecte"))))
C(Carte("ost-m-rx2", "128-09", "imagerie", "Siège des fractures ostéoporotiques", "single", 5,
    "Fracture vertébrale ostéoporotique : siège habituel ?",
    ["T7 à L2"],
    ["Charnière", "Thoracolombaire"],
    "Siège",
    "Les fractures vertébrales ostéoporotiques siègent plutôt de T7 à L2 ; une fracture au-dessus de T5 doit faire chercher une cause maligne.",
    COFER, saisie=unique("+T7 à L2", "C1 à C3", "T1 à T4", "Sacrum")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("osp-t-phy1", "128-03", "mecanismes", "Physiopathologie de l’ostéoporose", "truefalse", 4,
    "Ostéoporose primitive : vrai ou faux ?",
    ["Évaluer"],
    ["Remodelage", "Œstrogènes"],
    "Physiopathologie",
    "L’ostéoporose résulte d’un déséquilibre du remodelage osseux au profit de la résorption ; après la ménopause, la carence œstrogénique augmente la résorption ostéoclastique avec une perte osseuse accélérée surtout trabéculaire ; avec l’âge, la formation ostéoblastique diminue. La microarchitecture est altérée. Le manque d’activité physique favorise l’ostéoporose.",
    COFER, saisie=vrai_faux("V Résorption excédant la formation | Formation excédant la résorption", "V Perte surtout trabéculaire après la ménopause | Perte surtout corticale après la ménopause", "V Microarchitecture altérée | Microarchitecture préservée")))
C(Carte("osp-t-phy2", "128-03", "mecanismes", "Carence œstrogénique", "single", 4,
    "Ménopause : effet sur l’os ?",
    ["Résorption ostéoclastique accrue"],
    ["Trabéculaire", "Œstrogènes"],
    "Physiopathologie",
    "La carence œstrogénique augmente l’activité des ostéoclastes (résorption), avec perte osseuse accélérée surtout trabéculaire les premières années.",
    COFER, saisie=unique("+Résorption ostéoclastique accrue", "Formation ostéoblastique accrue", "Minéralisation défectueuse", "Hyperparathyroïdie primaire réactionnelle")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("osp-l-irm1", "128-11", "imagerie", "IRM : fracture bénigne ou maligne", "match", 4,
    "Signe IRM et nature de la fracture vertébrale : appariez.",
    ["Appariement"],
    ["Vertèbre", "Tassement"],
    "Distinction",
    "Fracture ostéoporotique récente : œdème en bande sous le plateau (hyposignal T1), signal graisseux normal persistant dans une partie du corps vertébral, pédicules respectés. Fracture maligne : hyposignal T1 diffus et homogène de tout le corps vertébral, atteinte pédiculaire, mur postérieur convexe, épidurite.",
    COFER, saisie=appariement(("Œdème en bande sous le plateau", "Fracture ostéoporotique"), ("Mur postérieur convexe", "Fracture tumorale"), ("Hyposignal T1 de tout le corps", "Infiltration diffuse"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("osp-a-epi1", "128-02", "sante-publique", "Fractures ostéoporotiques", "truefalse", 2,
    "Fragilité osseuse en chiffres : vrai ou faux ?",
    ["Évaluer"],
    ["Fémur", "Traitement"],
    "Épidémiologie",
    "Près de 40 % des femmes de 50 ans auront une fracture ostéoporotique. La fracture de l’extrémité supérieure du fémur entraîne une mortalité d’environ 20 % à un an et une perte d’autonomie fréquente. Après fracture, la majorité des patients ne reçoivent pas de traitement anti-ostéoporotique.",
    GRIO, saisie=vrai_faux("V Mortalité d’environ 20 % à un an | Mortalité d’environ 1 % à un an", "V Majorité non traitée après fracture | Majorité traitée après fracture", "V Près de 40 % des femmes concernées | Moins de 5 % des femmes concernées")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("osp-q2-ost1", "128-13", "imagerie", "Ostéomalacie : radiographie", "unique", 4,
    "Ostéomalacie : signe radiographique caractéristique ?",
    ["Stries de Looser-Milkman"],
    ["Os", "Minéralisation"],
    "Radiographie",
    "Ostéomalacie : déminéralisation floue, fissures perpendiculaires à la corticale (stries de Looser-Milkman) aux branches pubiennes, cols fémoraux, côtes. Biologie : calcémie normale ou basse, phosphatémie basse, PAL élevées, 25-OH vitamine D effondrée, hyperparathyroïdie secondaire.",
    COFER, saisie=unique("+Stries de Looser-Milkman", "Tassements cunéiformes", "Ostéophytes", "Ostéolyse à l’emporte-pièce")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("osp-r2-sec1", "128-04", "etiologies", "Ostéoporose secondaire", "multiple", 2,
    "Causes d’ostéoporose secondaire ?",
    ["Hyperparathyroïdie primaire", "Anorexie mentale", "Maladie cœliaque", "Corticothérapie prolongée"],
    ["Os", "Densitométrie"],
    "Cause à chercher",
    "L’ostéoporose est dite primitive (post-ménopausique, sénile) après élimination de toute cause secondaire : corticothérapie (≥ 7,5 mg/j d’équivalent prednisone ≥ 3 mois), hyperparathyroïdie primaire, hyperthyroïdie, hypogonadisme, anorexie mentale, maladie cœliaque et malabsorption, insuffisance rénale, alcool, inhibiteurs de l’aromatase.",
    GRIO, saisie=multiple("+Hyperparathyroïdie primaire", "+Anorexie mentale", "+Maladie cœliaque", "+Corticothérapie prolongée", "Surpoids", "Hypothyroïdie substituée")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("osp-s2-def1", "128-01", "seuils", "Ostéoporose : définition", "truefalse", 2,
    "Définition de l’ostéoporose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Densitométrie", "Fracture"],
    "OMS",
    "Ostéoporose densitométrique (OMS) : T-score inférieur ou égal à -2,5 au rachis lombaire ou à la hanche ; ostéoporose fracturaire s’il existe en plus une fracture par fragilité. Fractures sévères associées à une surmortalité : extrémité supérieure du fémur, vertèbre, bassin, humérus proximal, trois côtes simultanées, fémur distal, tibia proximal. Les fractures du rachis cervical, du crâne, des doigts et des orteils ne sont pas ostéoporotiques.",
    OMS, saisie=vrai_faux("V T-score ≤ -2,5 | T-score ≤ -1", "V Trois côtes : fracture sévère | Trois côtes : fracture bénigne", "V Rachis cervical exclu | Rachis cervical typique")))
C(Carte("osp-s2-oml1", "128-12", "maladies", "Ostéomalacie", "truefalse", 3,
    "Ostéomalacie : mécanisme et causes, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Os", "Minéralisation"],
    "Définition",
    "Ostéomalacie : défaut de minéralisation osseuse avec accumulation de tissu ostéoïde non minéralisé, équivalent adulte du rachitisme ; due le plus souvent à une carence en vitamine D (défaut d’exposition solaire, malabsorption, insuffisance rénale), plus rarement à une fuite rénale de phosphate (diabète phosphaté).",
    COFER, saisie=vrai_faux("V Défaut de minéralisation | Excès de minéralisation", "V Équivalent adulte du rachitisme | Équivalent adulte de l’ostéogenèse imparfaite", "V Fuite rénale de phosphate possible | Hyperphosphatémie typique")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("osp-a3-bil1", "128-06", "biologie", "Ostéoporose : but du bilan biologique", "multiple", 2,
    "Ostéoporose : dosages pour éliminer une cause maligne ou secondaire ?",
    ["Électrophorèse des protéines", "Calciurie des 24 heures", "25-OH vitamine D"],
    ["Densitométrie", "Fracture"],
    "Bilan",
    "Bilan systématique pour éliminer une ostéopathie maligne et dépister une cause secondaire : NFS, CRP, électrophorèse des protéines, calcémie, phosphatémie, créatinine, 25-OH vitamine D, calciurie des 24 heures (fuite rénale de calcium) ; TSH, testostérone selon le contexte.",
    GRIO, saisie=multiple("+Électrophorèse des protéines", "+Calciurie des 24 heures", "+25-OH vitamine D", "Dosage de l’ostéocalcine", "Biopsie osseuse")))
C(Carte("osp-a3-mhd1", "128-07", "prises-en-charge", "Ostéoporose : mesures hygiéno-diététiques", "truefalse", 2,
    "Ostéoporose, poids, vision et alcool : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fragilité", "Os"],
    "Mesures",
    "Apports calciques (1 000-1 200 mg/j) et protéiques, vitamine D, activité physique en charge et travail de l’équilibre, maintien d’un poids normal (la maigreur est un facteur de risque), arrêt du tabac, limitation de l’alcool, prévention des chutes (correction visuelle, aménagement du domicile).",
    GRIO, saisie=vrai_faux("V Maigreur = facteur de risque | Perte de poids conseillée", "V Correction visuelle | Vision sans lien avec les fractures", "V Limiter l’alcool | Alcool protecteur de l’os")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("osp-b3-odm1", "128-05", "imagerie", "Ostéodensitométrie : antécédent parental", "multiple", 2,
    "Ostéodensitométrie remboursée : indications ?",
    ["Fracture du col chez un parent", "Ménopause avant 40 ans", "Corticothérapie prolongée"],
    ["Os", "Densité"],
    "Indications",
    "Indications : fracture de fragilité, corticothérapie ≥ 3 mois à ≥ 7,5 mg/j d’équivalent prednisone, traitement inducteur d’ostéoporose, pathologie inductrice ; chez la femme ménopausée : antécédent de fracture du col chez un parent du premier degré, IMC < 19, ménopause avant 40 ans. Mesure au rachis lombaire et à l’extrémité supérieure du fémur.",
    HAS, saisie=multiple("+Fracture du col chez un parent", "+Ménopause avant 40 ans", "+Corticothérapie prolongée", "Tabagisme passif", "Hypertension artérielle")))
C(Carte("osp-b3-omal1", "128-13", "imagerie", "Stries de Looser-Milkman", "unique", 2,
    "Ostéomalacie : siège typique des stries de Looser-Milkman ?",
    ["Branches pubiennes"],
    ["Os", "Fissures"],
    "Siège",
    "Ostéomalacie : douleurs osseuses diffuses, faiblesse musculaire proximale, déminéralisation floue ; stries de Looser-Milkman : fissures perpendiculaires à la corticale (branches pubiennes, cols fémoraux, côtes) ; biologie : PAL élevées, 25-OH vitamine D basse, calcémie normale ou basse, hypophosphatémie, hyperparathyroïdie secondaire.",
    COFER, saisie=unique("+Branches pubiennes", "Voûte crânienne", "Phalanges distales", "Diaphyse tibiale")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("osp-c3-sec1", "128-04", "etiologies", "Ostéoporose secondaire : maladies", "multiple", 2,
    "Ostéoporose secondaire : maladies en cause ?",
    ["Maladie cœliaque", "Hyperthyroïdie", "Myélome"],
    ["Os", "Fracture"],
    "Causes",
    "Ostéoporose secondaire : corticothérapie systémique ≥ 7,5 mg/j d’équivalent prednisone pendant 3 mois, hypogonadisme, hyperthyroïdie, hyperparathyroïdie primaire, hypercorticisme, malabsorption (maladie cœliaque), polyarthrite rhumatoïde, insuffisance rénale, myélome, alcool, ostéogenèse imparfaite ; primitive (post-ménopausique, sénile ; idiopathique du sujet jeune après élimination de toute cause secondaire).",
    GRIO, saisie=multiple("+Maladie cœliaque", "+Hyperthyroïdie", "+Myélome", "Hypothyroïdie substituée", "Hypertension artérielle")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("osp-h3-ost1", "128-13", "imagerie", "Ostéomalacie : radiographie", "multiple", 3,
    "Ostéomalacie : signes radiographiques ?",
    ["Déminéralisation floue", "Fissures perpendiculaires à la corticale", "Atteinte des cols fémoraux"],
    ["Os", "Vitamine D"],
    "Radiographie",
    "Ostéomalacie : douleurs osseuses diffuses, faiblesse musculaire proximale avec démarche dandinante ; radiographie : déminéralisation floue, stries de Looser-Milkman (fissures perpendiculaires à la corticale : cols fémoraux, branches ilio-pubiennes) ; calcémie normale ou normale-basse, phosphatémie basse, PAL élevées, hyperparathyroïdie secondaire.",
    COFER, saisie=multiple("+Déminéralisation floue", "+Fissures perpendiculaires à la corticale", "+Atteinte des cols fémoraux", "Ostéocondensation diffuse", "Ostéophytes")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("osp-k3-dmo1", "128-05", "imagerie", "Ostéodensitométrie : indications", "multiple", 2,
    "Ostéodensitométrie : indications remboursées ?",
    ["Corticothérapie ≥ 7,5 mg/j pendant au moins 3 mois", "Fracture du col fémoral chez un parent", "Traitement inducteur d’ostéoporose"],
    ["Os", "Densité"],
    "DMO",
    "Indications : fracture par fragilité, corticothérapie ≥ 3 mois à ≥ 7,5 mg/j d’équivalent prednisone, traitement inducteur d’ostéoporose, antécédent de fracture du col chez un parent du premier degré (femme ménopausée), ménopause précoce, IMC < 19 ; mesure au rachis lombaire et à l’extrémité supérieure du fémur ; l’IRM aide à distinguer une fracture ostéoporotique d’une fracture pathologique tumorale.",
    GRIO, saisie=multiple("+Corticothérapie ≥ 7,5 mg/j pendant au moins 3 mois", "+Fracture du col fémoral chez un parent", "+Traitement inducteur d’ostéoporose", "Hypertension artérielle", "Diabète équilibré")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("osp-s3-chu1", "128-07", "prises-en-charge", "Ostéoporose : prévention des chutes", "multiple", 2,
    "Ostéoporose du sujet âgé : mesures de prévention des chutes ?",
    ["Aménagement du domicile", "Révision des psychotropes", "Correction de la vision"],
    ["Chute", "Sujet âgé"],
    "Chutes",
    "Mesures hygiéno-diététiques de l’ostéoporose : apports calciques et vitamine D suffisants, maintien d’un poids normal, activité physique (équilibre, renforcement), arrêt du tabac et limitation de l’alcool ; prévention des chutes : aménagement du domicile, révision des psychotropes, correction de la vision, chaussage adapté.",
    GRIO, saisie=multiple("+Aménagement du domicile", "+Révision des psychotropes", "+Correction de la vision", "Repos au lit", "Restriction des sorties")))
C(Carte("osp-s3-tsh1", "128-06", "biologie", "Ostéoporose : bilan thyroïdien", "unique", 2,
    "Ostéoporose avec suspicion d’hyperthyroïdie : dosage à ajouter au bilan ?",
    ["TSH"],
    ["Os", "Hormone"],
    "Dosage",
    "Bilan biologique de première intention d’une ostéoporose : il élimine une ostéopathie maligne (myélome, métastases) et dépiste une cause secondaire : NFS, VS ou CRP, électrophorèse des protéines, calcémie, phosphatémie, créatinine, 25-OH vitamine D, calciurie des 24 h (fuite rénale de calcium) ; TSH si hyperthyroïdie suspectée.",
    GRIO, saisie=unique("+TSH", "Cortisol libre urinaire", "Prolactine", "Testostérone libre")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("osp-t3-cor1", "128-04", "seuils", "Ostéoporose cortisonique : seuil", "unique", 2,
    "Ostéoporose cortisonique : dose et durée de corticothérapie à risque ?",
    ["≥ 7,5 mg/j, ≥ 3 mois"],
    ["Os", "Corticoïdes"],
    "Seuil",
    "Causes d’ostéoporose secondaire : une corticothérapie systémique d’au moins 7,5 mg par jour d’équivalent prednisone pendant au moins 3 mois, hypogonadisme, hyperthyroïdie, hyperparathyroïdie, insuffisance rénale, polyarthrite rhumatoïde, alcool, tabac ; formes génétiques (ostéogenèse imparfaite).",
    GRIO, saisie=unique("+≥ 7,5 mg/j, ≥ 3 mois", "≥ 1 mg/j pendant au moins 1 semaine", "≥ 60 mg/j pendant une seule journée", "Toute corticothérapie inhalée prolongée")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("osp-ov1-dmo", "128-05", "imagerie", "Fracture du poignet après 50 ans", "unique", 3,
    "Femme ménopausée, fracture du poignet après chute de sa hauteur : examen à prescrire ?",
    ["Densitométrie osseuse"],
    ["Fragilité", "T-score"],
    "Ostéoporose fracturaire",
    "Fracture par fragilité (chute de sa hauteur), notamment du poignet après la ménopause : elle doit faire rechercher une ostéoporose ; ostéodensitométrie remboursée (T-score ≤ −2,5 : ostéoporose) et bilan d’ostéoporose secondaire (calcémie, phosphatémie, 25-OH vitamine D, créatininémie, électrophorèse des protéines, hémogramme, CRP) ; prévention des chutes.",
    HAS, saisie=unique("+Densitométrie osseuse", "Scintigraphie", "IRM du poignet", "Dosage de la PTH")))
C(Carte("osp-ov1-meno", "128-04", "etiologies", "Ostéoporose : facteur gynécologique", "unique", 3,
    "Ostéoporose post-ménopausique : facteur de risque gynécologique ?",
    ["Ménopause précoce"],
    ["Carence œstrogénique", "Avant 40 ans"],
    "Hypoœstrogénie",
    "Facteurs de risque d’ostéoporose : âge, antécédent personnel de fracture par fragilité ou familial de fracture du col fémoral, corticothérapie, IMC < 19, tabac, alcool, carence œstrogénique (ménopause précoce avant 40 ans, aménorrhée prolongée), immobilisation ; une ménopause tardive et l’obésité sont plutôt protectrices.",
    GRIO, saisie=unique("+Ménopause précoce", "Ménopause tardive", "Ménarche précoce", "Multiparité")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-128-01", "128-01", "seuils", "Ostéoporose", "unique", 5,
    "T-score à -1,8 : comment nommer cette densité osseuse ?",
    ["Ostéopénie"],
    ["Entre -1 et -2,5", "OMS"],
    "Évaluation",
    "Normale > -1 ; ostéopénie entre -1 et -2,5 ; ostéoporose ≤ -2,5 ; sévère si fracture associée.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Ostéopénie", "Ostéoporose", "Ostéoporose sévère", "Normale")))
C(Carte("v70-128-02", "128-06", "biologie", "Ostéoporose", "unique", 5,
    "Ostéoporose commune : que valent calcémie et phosphorémie ?",
    ["Normales"],
    ["Pas de défaut de minéralisation", "Bilan étiologique"],
    "Biologie",
    "Tout bilan phosphocalcique anormal remet en cause le diagnostic d’ostéoporose primitive.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Normales", "Élevées", "Basses", "Calcémie haute, phosphore bas")))
C(Carte("v70-128-03", "128-07", "prises-en-charge", "Ostéoporose", "unique", 4,
    "Ostéoporose : type d’exercice qui stimule l’os ?",
    ["Activité en charge"],
    ["Marche, course", "Impact"],
    "Prise en charge",
    "Les activités avec impact (marche rapide, danse, escaliers) freinent la perte osseuse, pas la natation.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Activité en charge", "Natation", "Vélo assis", "Étirements")))
C(Carte("v70-128-04", "128-08", "medicaments", "Ostéoporose", "unique", 5,
    "Bisphosphonate oral : que faire après la prise pendant 30 minutes ?",
    ["Rester debout ou assis"],
    ["Œsophagite", "Eau du robinet"],
    "Traitement",
    "À jeun, grand verre d’eau, sans s’allonger ni manger pendant 30 minutes.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Rester debout ou assis", "Se coucher", "Manger", "Boire du lait")))
C(Carte("v70-128-05", "128-11", "imagerie", "IRM du rachis", "unique", 5,
    "Fracture vertébrale récente : signal T1 à l’IRM ?",
    ["Hyposignal"],
    ["Œdème", "STIR inversé"],
    "Imagerie",
    "L’œdème remplace la graisse : hyposignal T1, hypersignal STIR ; une fracture ancienne reprend un signal graisseux.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Hyposignal", "Hypersignal", "Isosignal strict", "Absence de signal")))
C(Carte("v70-128-06", "128-12", "maladies", "Ostéomalacie", "unique", 4,
    "Ostéomalacie de l’enfant : quel nom ?",
    ["Rachitisme"],
    ["Cartilage de croissance", "Vitamine D"],
    "Diagnostic",
    "Avant fermeture des cartilages, le défaut de minéralisation donne un rachitisme.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Rachitisme", "Scorbut", "Ostéopétrose", "Maladie de Paget")))
C(Carte("v70-128-07", "128-13", "signes", "Ostéomalacie", "unique", 5,
    "Ostéomalacie : quelle démarche évocatrice ?",
    ["Dandinante"],
    ["Faiblesse proximale", "Douleurs du bassin"],
    "Sémiologie",
    "La myopathie proximale et les douleurs pelviennes donnent une marche dandinante.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Dandinante", "Talonnante", "Fauchante", "Festonnante")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-128-08", "128-01", "signes", "Densitométrie", "unique", 4,
    "Z-score de densitométrie : à qui compare-t-on le patient ?",
    ["Au même âge et sexe"],
    ["Avant la ménopause", "Écart-type"],
    "Acteur",
    "Le T-score compare à l’adulte jeune ; le Z-score est utilisé avant 50 ans.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Au même âge et sexe", "À un adulte jeune", "À lui-même avant", "À une femme ménopausée")))
C(Carte("v70-128-09", "128-05", "seuils", "Densitométrie", "unique", 5,
    "Ostéoporose traitée : quand refaire la densitométrie ?",
    ["2 à 3 ans après le début"],
    ["Changement lent", "Fin de séquence"],
    "Délai",
    "Plus tôt, la variation reste inférieure à l’erreur de mesure.",
    ("HAS · Ostéodensitométrie, indications de remboursement, 2006", "https://www.has-sante.fr"), saisie=unique("+2 à 3 ans après le début", "Chaque mois", "Tous les 6 mois", "Jamais")))
C(Carte("v70-128-10", "128-06", "biologie", "Ostéoporose", "unique", 7,
    "Quel marqueur sanguin reflète la résorption osseuse ?",
    ["CTX"],
    ["Prélèvement à jeun", "Observance"],
    "Biologie",
    "Les CTX s’effondrent en 3 à 6 mois sous bisphosphonate bien pris.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+CTX", "PTH", "Calcitonine", "Ferritine")))
C(Carte("v70-128-11", "128-07", "seuils", "Vitamine D", "unique", 4,
    "Ostéoporose : quelle cible de vitamine D sanguine ?",
    ["> 30 ng/mL"],
    ["25-OH vitamine D", "Avant tout traitement"],
    "Seuil",
    "Corriger la carence avant un bisphosphonate évite l’hypocalcémie.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+> 30 ng/mL", "> 5 ng/mL", "> 100 ng/mL", "> 150 ng/mL")))
C(Carte("v70-128-12", "128-08", "medicaments", "Ostéoporose", "unique", 7,
    "Romosozumab : quel antécédent le contre-indique ?",
    ["Infarctus ou AVC"],
    ["Anti-sclérostine", "Ostéoporose sévère"],
    "Traitement",
    "Il forme l’os mais expose à un surrisque cardiovasculaire.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Infarctus ou AVC", "Asthme", "Ulcère gastrique", "Lithiase rénale")))
C(Carte("v70-128-13", "128-10", "seuils", "Fracture vertébrale", "unique", 6,
    "Perte de hauteur qui définit une fracture vertébrale : à partir de combien ?",
    ["20 %"],
    ["Classification de Genant", "Cliché de profil"],
    "Proportion",
    "20 à 25 % grade 1, 25 à 40 % grade 2, plus de 40 % grade 3.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+20 %", "5 %", "50 %", "80 %")))
C(Carte("v70-128-14", "128-12", "medicaments", "Ostéomalacie", "unique", 7,
    "Quel antirétroviral peut causer une fuite de phosphate et une ostéomalacie ?",
    ["Ténofovir disoproxil"],
    ["Tubulopathie proximale", "Créatinine et phosphore"],
    "Traitement",
    "Il provoque un syndrome de Fanconi ; le ténofovir alafénamide est moins toxique.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Ténofovir disoproxil", "Dolutégravir", "Lamivudine", "Rilpivirine")))
C(Carte("v70-128-15", "128-13", "biologie", "Ostéomalacie", "unique", 5,
    "Ostéomalacie par carence en vitamine D : comment est la calciurie ?",
    ["Effondrée"],
    ["Absorption digestive faible", "Parathormone élevée"],
    "Nutrition",
    "Peu de calcium absorbé et PTH haute : le rein retient tout le calcium.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Effondrée", "Fluctuante", "Normale haute", "Doublée")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-128-16", "128-09", "imagerie", "Fracture ostéoporotique", "unique", 6,
    "Tassement vertébral ostéoporotique : comment est le mur postérieur ?",
    ["Respecté"],
    ["Pédicules visibles", "Atteinte sous T5"],
    "Imagerie",
    "Une lyse du mur ou d’un pédicule évoque un cancer.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Respecté", "Détruit", "Soufflé", "Condensé")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-128-17", "128-01", "signes", "Ostéoporose", "unique", 7,
    "T-score à −2,8 avec fracture vertébrale : quel terme ?",
    ["Ostéoporose sévère"],
    ["Traitement indiqué", "Fracture par fragilité"],
    "Évaluation",
    "Selon l’OMS, fracture plus T-score ≤ −2,5.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Ostéoporose sévère", "Déminéralisation bénigne", "Ostéopétrose", "Ostéomalacie")))
C(Carte("v70-128-18", "128-10", "scores", "Tassement vertébral", "unique", 7,
    "Genant : perte de 45 % de la hauteur, quel grade ?",
    ["Grade 3"],
    ["Seuils 20, 25 et 40 %", "Gravité"],
    "Évaluation",
    "Grade 3 si perte de plus de 40 %, prédisant de nouvelles fractures.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Grade 3", "Grade 1", "Grade 2", "Grade 0")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-128-19", "128-05", "imagerie", "Ostéoporose", "unique", 7,
    "Ostéodensitométrie : à qui compare-t-on le patient dans le Z-score ?",
    ["Sujets du même âge"],
    ["Avant 50 ans", "< − 2 : chercher une cause"],
    "Acteur",
    "Le T-score compare à l’adulte jeune.",
    ("HAS · Ostéodensitométrie, indications de remboursement, 2006", "https://www.has-sante.fr"), saisie=unique("+Sujets du même âge", "Adultes jeunes", "Sujets fracturés", "Ses parents")))
C(Carte("v70-128-20", "128-06", "biologie", "Ostéoporose", "unique", 7,
    "Homme jeune ostéoporotique : quelle hormone doser ?",
    ["Testostérone"],
    ["Hypogonadisme", "Le matin"],
    "Biologie",
    "Une cause est trouvée chez un homme sur deux.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Testostérone", "Prolactine seule", "Calcitonine", "Gastrine")))
C(Carte("v70-128-21", "128-07", "prises-en-charge", "Ostéoporose", "unique", 6,
    "Ostéoporose : quelle eau de boisson conseiller ?",
    ["Eau riche en calcium"],
    ["Plus de 150 mg/L", "Si peu de laitages"],
    "Prise en charge",
    "Hépar, Courmayeur ou Contrex en apportent 500 mg/L.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Eau riche en calcium", "Eau déminéralisée", "Eau gazeuse sucrée", "Eau riche en fluor")))
C(Carte("v70-128-22", "128-12", "mecanismes", "Ostéomalacie", "unique", 7,
    "Ostéomalacie : quel tissu non minéralisé s’accumule ?",
    ["Ostéoïde"],
    ["Bordures épaisses à la biopsie", "Vitamine D"],
    "Mécanisme",
    "Dans l’ostéoporose, l’os est rare mais bien minéralisé.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Ostéoïde", "Cartilage", "Moelle rouge", "Périoste")))
C(Carte("v70-128-23", "128-13", "biologie", "Ostéomalacie", "unique", 7,
    "Ostéomalacie carentielle : que vaut la PTH ?",
    ["Élevée"],
    ["Réponse à l’hypocalcémie", "Fuite de phosphate"],
    "Biologie",
    "Hyperparathyroïdie secondaire.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Élevée", "Effondrée", "Normale basse", "Indétectable")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-128-24", "128-07", "sante-publique", "Ostéoporose", "unique", 7,
    "Ostéoporose du sujet âgé : quel apport protéique viser ?",
    ["≥ 1 g/kg/j"],
    ["Masse musculaire", "Moins de chutes"],
    "Seuil",
    "Correction d’une dénutrition.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+≥ 1 g/kg/j", "0,3 g/kg/j", "0,5 g/kg/j", "4 g/kg/j")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-128-25", "128-02", "sante-publique", "Ostéoporose", "unique", 7,
    "Quelle fracture ostéoporotique survient en premier dans la vie ?",
    ["Poignet"],
    ["Vers 55-60 ans", "Signal d’alerte"],
    "Santé publique",
    "Puis vertèbre, puis hanche.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Poignet", "Hanche", "Sacrum", "Humérus")))
C(Carte("v70-128-26", "128-03", "mecanismes", "Ostéoporose", "unique", 7,
    "Dénosumab : quelle cible ?",
    ["RANKL"],
    ["Tous les 6 mois", "Rebond à l’arrêt"],
    "Mécanisme",
    "Relais par bisphosphonate.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+RANKL", "Sclérostine", "PTH", "Calcitonine")))
C(Carte("v70-128-27", "128-08", "complications", "Ostéoporose", "unique", 7,
    "Dénosumab : quel risque à l’arrêt ?",
    ["Fractures vertébrales multiples"],
    ["Effet rebond", "Relais par bisphosphonate"],
    "Complication",
    "Injection tous les 6 mois à respecter.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Fractures vertébrales multiples", "Hypercalcémie mortelle", "Ostéosarcome", "Goutte")))
C(Carte("v70-128-28", "128-08", "medicaments", "Ostéoporose", "unique", 7,
    "Avant un bisphosphonate : quelle carence corriger ?",
    ["Vitamine D"],
    ["Cible : 30 à 60 ng/mL", "Risque d’hypocalcémie"],
    "Nutrition",
    "Bilan dentaire également.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Vitamine D", "Magnésium", "Fer", "Vitamine B1")))
C(Carte("v70-128-29", "128-09", "imagerie", "Ostéoporose", "unique", 7,
    "Tassement : quel signe radiographique fait suspecter une métastase ?",
    ["Pédicule effacé"],
    ["Vertèbre borgne", "Recul convexe du mur"],
    "Imagerie",
    "Atteinte au-dessus de T5 aussi.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Pédicule effacé", "Ostéophyte", "Fracture sous T7", "Vertèbre biconcave")))
C(Carte("v71-128-01", "128-05", "imagerie", "Mesurer l’os", "unique", 3,
    "T-score : quel examen le fournit ?",
    ["Ostéodensitométrie"],
    ["DXA", "Rachis et hanche"],
    "Examen",
    "T-score inférieur ou égal à − 2,5 : ostéoporose. Elle irradie très peu.",
    ("HAS · Ostéodensitométrie, indications de remboursement, 2006", "https://www.has-sante.fr"), saisie=unique("+Ostéodensitométrie", "Scintigraphie", "Radiographie", "Dosage de vitamine D")))
C(Carte("v71-128-02", "128-05", "imagerie", "Ancienneté d’un tassement", "unique", 6,
    "Tassement vertébral : quel examen montre l’œdème d’une fracture récente ?",
    ["IRM"],
    ["Bénin ou malin", "Mur postérieur"],
    "Examen",
    "Elle dit aussi si l’aspect évoque une métastase : pédicule atteint, masse des parties molles.",
    ("HAS · Ostéodensitométrie, indications de remboursement, 2006", "https://www.has-sante.fr"), saisie=unique("+IRM", "Densitométrie", "Radiographie", "Échographie")))
C(Carte("v71-128-03", "128-05", "scores", "Deux scores", "unique", 6,
    "T-score ou Z-score : lequel compare à des personnes du même âge ?",
    ["Z-score"],
    ["Ostéoporose secondaire si très bas", "Avant 50 ans"],
    "Score",
    "Le T-score se réfère à l’adulte jeune. Un Z-score sous − 2 fait chercher une cause.",
    ("HAS · Ostéodensitométrie, indications de remboursement, 2006", "https://www.has-sante.fr"), saisie=unique("+Z-score", "T-score", "Score FRAX", "Score de Kellgren")))
C(Carte("v71-128-04", "128-05", "prises-en-charge", "Suivi du traitement", "unique", 6,
    "Bisphosphonate débuté : quand juger la densité osseuse ?",
    ["Après 2 à 3 ans"],
    ["Variations lentes", "Même appareil"],
    "Délai",
    "Plus tôt, l’écart ne dépasse pas l’erreur de mesure. Une fracture sous traitement fait réévaluer.",
    ("HAS · Ostéodensitométrie, indications de remboursement, 2006", "https://www.has-sante.fr"), saisie=unique("+Après 2 à 3 ans", "Après 1 mois", "Après 3 mois", "Après 10 ans")))
C(Carte("v71-128-05", "128-05", "imagerie", "Âge d’une fracture vertébrale", "unique", 6,
    "Que montre une vertèbre fraîchement fracturée en séquence STIR ?",
    ["Œdème médullaire"],
    ["Hypersignal T2 STIR", "Quelques semaines"],
    "Signe",
    "Il disparaît en deux à trois mois environ.",
    ("HAS · Ostéodensitométrie, indications de remboursement, 2006", "https://www.has-sante.fr"), saisie=unique("+Œdème médullaire", "Condensation des plateaux", "Vide discal", "Spicule osseux")))
C(Carte("v71-128-06", "128-05", "imagerie", "Sites de la densitométrie", "unique", 3,
    "Quels os mesure-t-on pour diagnostiquer une ostéoporose ?",
    ["Rachis lombaire et hanche"],
    ["Absorptiométrie", "On retient le plus bas"],
    "Os",
    "Le radius sert si ces deux sites sont ininterprétables.",
    ("HAS · Ostéodensitométrie, indications de remboursement, 2006", "https://www.has-sante.fr"), saisie=unique("+Rachis lombaire et hanche", "Crâne et fémur", "Côtes et sternum", "Mains et pieds")))
C(Carte("v71-128-07", "128-05", "scores", "Densité comparée aux jeunes", "unique", 4,
    "À qui le T-score compare-t-il la densité osseuse ?",
    ["Adultes jeunes"],
    ["Seuil de moins 2,5", "Femme ménopausée"],
    "Population",
    "Avant la ménopause, on lit plutôt le Z-score.",
    ("HAS · Ostéodensitométrie, indications de remboursement, 2006", "https://www.has-sante.fr"), saisie=unique("+Adultes jeunes", "Sujets du même âge", "Enfants", "Patients fracturés")))
C(Carte("v71-128-08", "128-05", "imagerie", "Arthrose et densité", "unique", 8,
    "Quel piège fausse vers le haut la densité du rachis lombaire ?",
    ["Arthrose"],
    ["Ostéophytes, tassements", "Se fier à la hanche"],
    "Piège",
    "Une vertèbre tassée paraît plus dense.",
    ("HAS · Ostéodensitométrie, indications de remboursement, 2006", "https://www.has-sante.fr"), saisie=unique("+Arthrose", "Scoliose traitée", "Amaigrissement", "Ostéomalacie")))
C(Carte("v71-128-09", "128-05", "imagerie", "Avant les corticoïdes", "unique", 4,
    "Corticothérapie de plus de trois mois : quel examen osseux prescrire ?",
    ["Densitométrie osseuse"],
    ["Rachis et hanche", "Rapide et peu irradiant"],
    "Examen",
    "Elle est remboursée dans cette situation.",
    ("HAS · Ostéodensitométrie, indications de remboursement, 2006", "https://www.has-sante.fr"), saisie=unique("+Densitométrie osseuse", "Radiographie du crâne", "Scintigraphie", "IRM du bassin")))
C(Carte("v71-128-10", "128-05", "scores", "Avant 50 ans", "unique", 7,
    "Quel score densitométrique interprète-t-on avant 50 ans ?",
    ["Z-score"],
    ["Même âge, même sexe", "Anormal si inférieur à −2"],
    "Score",
    "Une valeur basse fait chercher une cause secondaire.",
    ("HAS · Ostéodensitométrie, indications de remboursement, 2006", "https://www.has-sante.fr"), saisie=unique("+Z-score", "T-score", "FRAX", "Score calcique")))
C(Carte("v71-128-11", "128-05", "imagerie", "Os qui vient de casser", "unique", 6,
    "Fracture de fatigue récente : que montre l’IRM autour du trait ?",
    ["Œdème médullaire"],
    ["Hypersignal T2 et STIR", "Radiographie souvent normale"],
    "Aspect",
    "Il disparaît en quelques mois et date la fracture.",
    ("HAS · Ostéodensitométrie, indications de remboursement, 2006", "https://www.has-sante.fr"), saisie=unique("+Œdème médullaire", "Hémangiome", "Gaz intra-osseux", "Sclérose dense")))
C(Carte("v71-128-12", "128-05", "maladies", "Becs de perroquet", "unique", 3,
    "Quelle maladie forme des ostéophytes lombaires ?",
    ["Arthrose"],
    ["Fausse la densitométrie vers le haut", "Après 65 ans"],
    "Maladie",
    "On lit alors plutôt la densité de la hanche.",
    ("HAS · Ostéodensitométrie, indications de remboursement, 2006", "https://www.has-sante.fr"), saisie=unique("+Arthrose", "Ostéoporose", "Ostéomalacie", "Myélome")))
C(Carte("v71-128-13", "128-12", "etiologies", "Os mal minéralisé", "unique", 3,
    "Os mous de l’adulte : quel manque trouve-t-on le plus souvent ?",
    ["Carence en vitamine D"],
    ["Peu de soleil", "Malabsorption"],
    "Cause",
    "Supplémenter corrige douleurs et marche en quelques semaines.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Carence en vitamine D", "Carence en vitamine C", "Carence en magnésium", "Carence en vitamine B12")))
C(Carte("v71-128-14", "128-12", "medicaments", "Antirétroviral et rein", "unique", 7,
    "Quelle molécule anti-VIH fait fuir le phosphate par le rein ?",
    ["Ténofovir disoproxil"],
    ["Syndrome de Fanconi", "Fractures"],
    "Molécule",
    "La forme alafénamide en donne beaucoup moins.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Ténofovir disoproxil", "Dolutégravir", "Efavirenz", "Abacavir")))
C(Carte("v71-128-15", "128-10", "imagerie", "Une vertèbre écrasée sans choc", "unique", 2,
    "Perte de 4 cm de taille, T12 en coin, bilan biologique normal : quelle fracture ?",
    ["Fracture vertébrale ostéoporotique"],
    ["Mur postérieur intact", "Faible traumatisme"],
    "Fracture",
    "Elle multiplie le risque d’une nouvelle fracture.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Fracture vertébrale ostéoporotique", "Fracture vertébrale métastatique", "Fracture de l’odontoïde", "Spondylolyse isthmique")))
C(Carte("v71-128-16", "128-10", "imagerie", "Un coin sur le profil", "unique", 3,
    "Vertèbre dont le bord avant est tassé et l’arrière respecté : quelle forme ?",
    ["Cunéiforme antérieur"],
    ["Cyphose dorsale", "Profil"],
    "Forme",
    "Plusieurs tassements donnent une cyphose.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Cunéiforme antérieur", "Biconcave latéral", "Galette régulière", "Hémivertèbre congénitale")))
C(Carte("v71-128-17", "128-10", "seuils", "Un cinquième en moins", "unique", 3,
    "Genant grade 1 : quelle réduction minimale de la hauteur vertébrale ?",
    ["20 %"],
    ["Un cinquième", "Fracture légère"],
    "Réduction",
    "Le grade 1 va jusqu’à 25 %.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+20 %", "5 %", "50 %", "75 %")))
C(Carte("v71-128-18", "128-10", "scores", "La plus sévère", "unique", 4,
    "Corps vertébral réduit de moitié : quel degré dans la classification de Genant ?",
    ["Grade 3"],
    ["Plus de 40 %", "Fracture sévère"],
    "Degré",
    "Le grade 2 va de 25 à 40 %.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Grade 3", "Grade 1", "Grade 0", "Grade 5")))
C(Carte("v71-128-19", "128-08", "prises-en-charge", "Pas de sieste après le comprimé", "unique", 2,
    "Comment prévenir l’œsophagite d’un comprimé d’alendronate ?",
    ["Rester debout ou assis"],
    ["À jeun, grand verre d’eau du robinet", "Une demi-heure"],
    "Consigne",
    "Le comprimé bloqué ulcère l’œsophage.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Rester debout ou assis", "Prendre du lait chaud", "Croquer le comprimé", "Prendre avec le dîner")))
C(Carte("v71-128-20", "128-08", "medicaments", "Anti-sclérostine", "unique", 3,
    "Quel passé vasculaire fait écarter l’anticorps anti-sclérostine ?",
    ["Infarctus ou AVC"],
    ["Signal cardiovasculaire", "Traitement d’un an"],
    "Antécédent",
    "Un surrisque a été observé dans un essai.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Infarctus ou AVC", "Varices ou hémorroïdes", "Phlébite superficielle", "Raynaud ou engelures")))
C(Carte("v71-128-21", "128-08", "biologie", "Éviter l’hypocalcémie", "unique", 1,
    "Avant l’acide zolédronique : quelle carence corriger contre l’hypocalcémie ?",
    ["Vitamine D"],
    ["Dosage sanguin", "Ampoules de charge"],
    "Carence",
    "On vise plus de 30 ng/mL.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Vitamine D", "Vitamine C", "Vitamine B12", "Vitamine K")))
C(Carte("v71-128-22", "128-08", "complications", "Piqûre semestrielle oubliée", "unique", 3,
    "Injection semestrielle anti-RANKL oubliée : que craindre ?",
    ["Fractures vertébrales multiples"],
    ["Rebond du remodelage", "Relais par bisphosphonate"],
    "Danger",
    "Un bisphosphonate prend le relais pour l’éviter.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Fractures vertébrales multiples", "Hypercalcémie persistante", "Ostéonécrose bilatérale des hanches", "Arthrose précoce")))
C(Carte("v71-128-23", "128-13", "biologie", "L’enzyme de l’os en chantier", "unique", 2,
    "Douleurs osseuses et 25-OH-vitamine D effondrée : que deviennent les phosphatases alcalines ?",
    ["Augmentées"],
    ["Ostéoblastes actifs", "Repli après trois mois"],
    "Sens",
    "Elles se normalisent après plusieurs mois de vitamine D.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Augmentées", "Effondrées", "Normales par définition", "Indosables")))
C(Carte("v71-128-24", "128-13", "maladies", "Un os mou", "unique", 1,
    "Adulte carencé en vitamine D : quelle maladie donne des stries de Looser-Milkman ?",
    ["Ostéomalacie"],
    ["Défaut de minéralisation", "Calcium et phosphore bas"],
    "Maladie",
    "Chez l’enfant, la même carence donne un rachitisme.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Ostéomalacie", "Ostéoporose", "Maladie de Paget", "Ostéogenèse imparfaite")))
C(Carte("v71-128-25", "128-13", "imagerie", "Où chercher les fissures", "unique", 2,
    "Pseudo-fractures par défaut de minéralisation : quel site radiographier en priorité ?",
    ["Branches pubiennes"],
    ["Souvent symétriques", "Bassin de face"],
    "Site",
    "Un cliché du bassin suffit à les voir.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Branches pubiennes", "Voûte du crâne", "Phalanges", "Clavicules")))
C(Carte("v71-128-26", "128-13", "signes", "Une marche de canard", "unique", 2,
    "Faiblesse des hanches par carence en vitamine D : quelle démarche observe-t-on ?",
    ["Dandinante"],
    ["Moyens fessiers faibles", "Lever de chaise difficile"],
    "Démarche",
    "Elle rappelle la marche du canard.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Dandinante", "Talonnante", "En ciseaux", "À petits pas, bras immobiles")))
C(Carte("v71-128-27", "128-13", "biologie", "La glande qui compense", "unique", 2,
    "Calcium freiné par une carence en vitamine D : comment réagit la PTH ?",
    ["Élevée"],
    ["Hyperparathyroïdie secondaire", "Phosphore bas"],
    "Taux",
    "C’est une hyperparathyroïdie secondaire.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Élevée", "Effondrée", "Indétectable", "Normale par définition")))
C(Carte("v71-128-28", "128-12", "biologie", "De larges bordures", "unique", 3,
    "Carence profonde en vitamine D : quel tissu épaissi montre la biopsie d’os ?",
    ["Ostéoïde"],
    ["Défaut de minéralisation", "Stries de Looser"],
    "Tissu",
    "La matrice est produite mais ne se minéralise pas.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Ostéoïde", "Cartilage", "Graisse médullaire", "Fibrose collagène")))
C(Carte("v71-128-29", "128-10", "imagerie", "Un os trop transparent", "unique", 2,
    "Déminéralisation diffuse du rachis : quel aspect de la trame osseuse ?",
    ["Raréfiée, travées verticales accentuées"],
    ["Transparence augmentée", "Plateaux bien visibles"],
    "Aspect",
    "Les lignes horizontales disparaissent les premières.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Raréfiée, travées verticales accentuées", "Condensée, corticale épaissie", "Lysée, mur postérieur effacé", "Normale, liseré cortical rompu")))
C(Carte("v71-128-30", "128-06", "biologie", "L’hormone de l’os masculin", "unique", 2,
    "Homme de 45 ans, fractures et baisse de libido : quel dosage hormonal le matin ?",
    ["Testostérone"],
    ["Hypogonadisme", "Prélèvement à 8 heures"],
    "Dosage",
    "L’hypogonadisme est une cause classique chez lui.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Testostérone", "Prolactine seule", "Mélatonine", "Aldostérone")))
C(Carte("v71-128-31", "128-06", "etiologies", "Le calcium monte, l’os descend", "unique", 2,
    "T-score à −3, calcémie et PTH élevées : quelle maladie cause la fragilité ?",
    ["Hyperparathyroïdie primaire"],
    ["Phosphorémie basse", "Adénome à opérer"],
    "Cause",
    "L’opération améliore la densité osseuse.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Hyperparathyroïdie primaire", "Ostéomalacie", "Maladie de Paget", "Ostéogenèse imparfaite")))
C(Carte("v71-128-32", "128-06", "biologie", "Un bilan désespérément banal", "unique", 2,
    "Fracture vertébrale bénigne post-ménopausique : comment sont calcémie et phosphorémie ?",
    ["Normales"],
    ["Électrophorèse sans pic", "Sinon chercher une autre maladie"],
    "Résultats",
    "Une anomalie fait chercher une cause secondaire.",
    ("COFER · Collège français des enseignants en rhumatologie, item 128", "https://www.rhumatologie.asso.fr"), saisie=unique("+Normales", "Élevées", "Effondrées", "Discordantes")))
C(Carte("v71-128-33", "128-07", "seuils", "Trois ou quatre laitages", "unique", 1,
    "Femme de 65 ans, os fragiles : quelle ration de calcium par jour ?",
    ["1 000 à 1 200 mg"],
    ["Alimentation d’abord", "Questionnaire de Fardellone"],
    "Ration",
    "On évalue les apports avant de prescrire un comprimé.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+1 000 à 1 200 mg", "100 à 200 mg", "300 à 500 mg", "4 000 à 5 000 mg")))
C(Carte("v71-128-34", "128-07", "prises-en-charge", "Le tapis plutôt que l’ampoule", "unique", 1,
    "Fracture du col : quelle action non médicamenteuse agit sur l’accident lui-même ?",
    ["Prévention des chutes"],
    ["Logement, vue, chaussures", "Somnifères à réduire"],
    "Action",
    "Neuf fractures du col sur dix suivent une chute.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Prévention des chutes", "Repos au lit prolongé", "Port d’un corset", "Cure de soleil")))
C(Carte("v71-128-35", "128-07", "prises-en-charge", "Sur un pied puis sur l’autre", "unique", 1,
    "Tai-chi : quelle capacité entretient-il chez la femme ostéoporotique ?",
    ["L’équilibre"],
    ["Appui unipodal", "Deux séances par semaine"],
    "Capacité",
    "Les programmes adaptés réduisent les chutes d’un quart.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+L’équilibre", "La souplesse des doigts", "Le souffle seul", "La mémoire visuelle")))
C(Carte("v71-128-36", "128-07", "biologie", "Un taux pour ouvrir la perfusion", "unique", 2,
    "Avant l’acide zolédronique : quel taux de 25-OH vitamine D atteindre ?",
    ["> 30 ng/mL"],
    ["Éviter une hypocalcémie", "75 nmol/L environ"],
    "Taux",
    "Une carence expose à une hypocalcémie sous traitement.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+> 30 ng/mL", "> 3 ng/mL", "> 10 ng/mL", "> 300 ng/mL")))
C(Carte("v71-128-37", "128-07", "prises-en-charge", "Des pas qui construisent", "unique", 2,
    "Quelle catégorie d’exercice densifie l’os, contrairement à la natation ?",
    ["Activité en charge"],
    ["Contraintes mécaniques", "Impact modéré"],
    "Catégorie",
    "Les contraintes mécaniques stimulent les ostéoblastes.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Activité en charge", "Activité portée par l’eau", "Activité de relaxation", "Activité de souplesse")))
C(Carte("v71-128-38", "128-07", "prises-en-charge", "Lire l’étiquette de la bouteille", "unique", 2,
    "Femme qui n’aime pas les laitages : quelle boisson couvre une partie des besoins osseux ?",
    ["Eau riche en calcium"],
    ["Plus de 150 mg par litre", "Aucune calorie"],
    "Boisson",
    "Certaines eaux en apportent plus de 500 mg par litre.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Eau riche en calcium", "Eau du robinet adoucie", "Thé glacé", "Jus de pomme")))
C(Carte("v71-128-39", "128-07", "seuils", "Du blanc de poulet pour le squelette", "unique", 2,
    "Protéines et fracture du sujet âgé : quel apport minimal ?",
    ["≥ 1 g/kg/j"],
    ["Muscle et trame osseuse", "Viande, œuf ou poisson midi et soir"],
    "Apport",
    "La trame de l’os est faite de collagène.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+≥ 1 g/kg/j", "≥ 0,2 g/kg/j", "≥ 0,5 g/kg/j", "≥ 4 g/kg/j")))
C(Carte("v71-128-40", "128-01", "seuils", "Un seuil densitométrique", "unique", 1,
    "DXA du col fémoral : à partir de quel T-score parle-t-on d’ostéoporose ?",
    ["-2,5"],
    ["Femme ménopausée", "Écart au pic osseux de l’adulte jeune"],
    "T-score",
    "La décision de traiter tient aussi compte des fractures.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+-2,5", "-0,5", "-1", "-4")))
C(Carte("v71-128-41", "128-01", "maladies", "Un tapis suffit", "unique", 1,
    "Quelle circonstance fait parler de fracture ostéoporotique ?",
    ["Faible énergie, chute de sa hauteur"],
    ["Debout ou assis au départ", "Vertèbre, poignet, fémur"],
    "Circonstance",
    "Crâne, face, doigts et orteils ne comptent pas.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Faible énergie, chute de sa hauteur", "Accident de la route", "Chute de trois mètres", "Choc direct violent")))
C(Carte("v71-128-42", "128-01", "maladies", "Entre deux zones", "unique", 1,
    "T-score entre -1 et -2,5 : quel mot sur le compte rendu ?",
    ["Ostéopénie"],
    ["Avant le seuil de maladie", "Traitement selon le FRAX"],
    "Terme",
    "La plupart des fractures surviennent pourtant dans cette zone.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Ostéopénie", "Ostéoporose", "Ostéomalacie", "Ostéopétrose")))
C(Carte("v71-128-43", "128-01", "methodologie", "L’autre score de la DXA", "unique", 2,
    "T-score ou Z-score : à qui se rapporte le second ?",
    ["Au même âge et sexe"],
    ["Utile avant la ménopause", "Enfant et homme jeune"],
    "Référence",
    "Un Z-score très bas fait chercher une cause secondaire.",
    ("SFR-GRIO · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, Joint Bone Spine 2018", "https://doi.org/10.1016/j.jbspin.2018.02.009"), saisie=unique("+Au même âge et sexe", "À l’adulte jeune", "À sa propre mère", "À un ancien résultat")))
