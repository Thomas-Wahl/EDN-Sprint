"""Item 223 · Dyslipidémies."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

HAS = ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr")
ESC = ("ESC/EAS 2019 · Guidelines for the management of dyslipidaemias ; ESC 2021, SCORE2 (Eur Heart J)", "https://doi.org/10.1093/eurheartj/ehz455")
CEEDMM = ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 223 Dyslipidémies", "https://www.sfendocrino.org")

LOT = Lot(items=[223], theme={223: "cardio"}, icone={223: "heart"}, etiquette={223: "Dyslipidémies"})
C = LOT.cartes.append

C(Carte("dysl-risque", "223-01", "scores", "Évaluation du risque cardiovasculaire", "sort", 1,
    "Risque d’emblée très élevé ou à calculer par SCORE2 ?",
    ["Très élevé : maladie cardiovasculaire avérée ; SCORE2 : prévention primaire"],
    ["Prévention secondaire", "SCORE2"],
    "Risque cardiovasculaire global",
    "Le risque cardiovasculaire global se classe d’emblée très élevé en cas de maladie cardiovasculaire athéromateuse documentée (coronaire, AVC ischémique, artériopathie), d’insuffisance rénale chronique sévère (DFG < 30 mL/min) ou de diabète avec atteinte d’organe cible. Sinon, en prévention primaire, il se calcule par l’équation SCORE2 (40 à 69 ans) ou SCORE2-OP (70 ans et plus), qui estime le risque à 10 ans d’événement cardiovasculaire fatal ou non. Une hypercholestérolémie familiale classe le patient au moins à haut risque.",
    ESC, saisie=tri("Très élevé d’emblée", "Calcul par SCORE2", a=["Antécédent d’infarctus du myocarde", "AVC ischémique athéromateux", "Insuffisance rénale avec DFG à 25 mL/min"], b=["Homme de 55 ans fumeur sans antécédent", "Femme de 60 ans hypertendue", "Homme de 45 ans avec LDL à 1,8 g/L"])))
C(Carte("dysl-ancien", "223-01", "scores", "Ancienne règle ou règle actuelle ?", "sort", 2,
    "Évaluation du risque et cibles de LDL : ancienne règle ou règle actuelle ?",
    ["Ancienne : SCORE mortalité et cible 0,70 ; actuelle : SCORE2 et cible 0,55"],
    ["HAS 2017", "ESC 2019"],
    "Divergence entre sources",
    "Divergence : la HAS (2017) utilise l’équation SCORE (risque de décès cardiovasculaire à 10 ans) et des cibles de LDL de 0,70 g/L (risque très élevé), 1,00 g/L (élevé), 1,30 g/L (modéré) et 1,90 g/L (faible). L’ESC (2019, 2021) utilise SCORE2 (événements fatals et non fatals) et des cibles plus basses : moins de 0,55 g/L avec baisse d’au moins 50 % (très élevé), moins de 0,70 g/L (élevé), moins de 1,00 g/L (modéré), moins de 1,16 g/L (faible). Au concours, suivre l’énoncé ; les référentiels récents de collège citent les cibles ESC.",
    ESC, saisie=tri("Ancienne règle (HAS 2017)", "Règle actuelle (ESC)", a=["Équation SCORE de mortalité", "Cible LDL 0,70 g/L en risque très élevé", "Cible LDL 1,90 g/L en risque faible"], b=["Équation SCORE2 fatale et non fatale", "Cible LDL 0,55 g/L en risque très élevé", "Baisse d’au moins 50 % du LDL"])))
C(Carte("dysl-types", "223-02", "maladies", "Trois grands types de dyslipidémies", "match", 1,
    "Associe chaque bilan lipidique au type de dyslipidémie.",
    ["LDL élevé : hypercholestérolémie pure ; TG élevés : hypertriglycéridémie ; les deux : mixte"],
    ["LDL", "Triglycérides"],
    "Classification simplifiée",
    "En pratique, on distingue trois grands types : hypercholestérolémie pure (LDL élevé, triglycérides normaux ; type IIa de Fredrickson), hypertriglycéridémie pure (types I, IV, V) et dyslipidémie mixte (LDL et triglycérides élevés ; types IIb et III). Un HDL bas est un marqueur de risque mais n’est pas une cible thérapeutique.",
    CEEDMM, saisie=appariement(("LDL 2,2 g/L, TG 1,0 g/L", "Hypercholestérolémie pure"), ("LDL 1,0 g/L, TG 6 g/L", "Hypertriglycéridémie pure"), ("LDL 2,0 g/L, TG 3 g/L", "Dyslipidémie mixte"))))
C(Carte("dysl-athero", "223-03", "mecanismes", "Dyslipidémie et athérosclérose", "order", 2,
    "Classe les étapes de la formation de la plaque d’athérome.",
    ["Entrée du LDL, oxydation, macrophages spumeux, strie lipidique, plaque fibrolipidique"],
    ["LDL oxydé", "Cellules spumeuses"],
    "Physiopathologie",
    "Le LDL en excès pénètre dans l’intima, où il est oxydé ; les monocytes recrutés deviennent des macrophages qui captent le LDL oxydé et se transforment en cellules spumeuses (strie lipidique). Les cellules musculaires lisses migrent et produisent une chape fibreuse autour d’un cœur lipidique : c’est la plaque fibrolipidique, qui peut se rompre et se compliquer de thrombose. Le lien entre LDL et risque cardiovasculaire est causal et proportionnel à l’exposition cumulée ; le HDL participe au transport inverse du cholestérol.",
    ESC, saisie=ordre("Passage du LDL dans l’intima", "Oxydation du LDL", "Captation par les macrophages devenant spumeux", "Strie lipidique", "Plaque fibrolipidique avec chape fibreuse")))
C(Carte("dysl-depistage", "223-04", "sante-publique", "Quand dépister une dyslipidémie", "multi", 1,
    "Quand prescrire un bilan lipidique ?",
    ["Facteur de risque, maladie cardiovasculaire, homme ≥ 40 ans, femme ≥ 50 ans"],
    ["Facteur de risque", "Avant une prescription hormonale"],
    "Dépistage",
    "Bilan lipidique (exploration d’une anomalie lipidique) : chez l’homme à partir de 40 ans et la femme à partir de 50 ans ou à la ménopause, en présence de tout facteur de risque cardiovasculaire (tabac, HTA, diabète, obésité, insuffisance rénale), de maladie cardiovasculaire, d’antécédent familial de maladie cardiovasculaire précoce ou de dyslipidémie familiale, avant une contraception œstroprogestative, avant un traitement à risque (corticoïdes, rétinoïdes, antirétroviraux), et chez l’enfant d’un parent atteint d’hypercholestérolémie familiale. Il n’est pas répété si normal sans changement de risque.",
    HAS, saisie=multiple("+Homme de 42 ans sans facteur de risque", "+Patient hypertendu", "+Avant une contraception œstroprogestative", "+Enfant d’un parent avec hypercholestérolémie familiale", "Contrôle annuel après un résultat normal", "Bilan mensuel chez le sujet sain")))
C(Carte("dysl-bilan", "223-05", "biologie", "Diagnostic positif", "truefalse", 1,
    "Exploration d’une anomalie lipidique : vrai ou faux ?",
    ["À jeun de 12 h, LDL calculé par Friedewald"],
    ["Friedewald", "TG < 3,4 g/L"],
    "Diagnostic",
    "L’exploration d’une anomalie lipidique se fait après 12 heures de jeûne : cholestérol total, HDL, triglycérides, LDL calculé par la formule de Friedewald (LDL = CT − HDL − TG/5 en g/L), valable si les triglycérides sont inférieurs à 3,4 g/L (au-delà, dosage direct du LDL). Valeurs usuelles chez un sujet sans facteur de risque : LDL < 1,60 g/L, HDL > 0,40 g/L, TG < 1,50 g/L. Une anomalie est confirmée par un second bilan. Le phénotypage précis (électrophorèse) n’est utile qu’en cas de dyslipidémie complexe.",
    HAS, saisie=vrai_faux("V Le bilan se fait après 12 heures de jeûne | Le bilan se fait juste après un repas riche", "V La formule de Friedewald n’est pas valable si les TG dépassent 3,4 g/L | La formule de Friedewald reste valable quels que soient les TG", "V Une anomalie doit être confirmée par un second bilan | Une anomalie suffit sans contrôle", "F L’électrophorèse des lipoprotéines est systématique | L’électrophorèse des lipoprotéines n’est pas systématique", "F Un HDL bas est la cible thérapeutique principale | Le LDL-cholestérol est la cible thérapeutique principale")))
C(Carte("dysl-xantho", "223-06", "signes", "Manifestations cliniques des dyslipidémies", "match", 2,
    "Associe chaque signe clinique à sa signification.",
    ["Xanthomes tendineux : hypercholestérolémie familiale ; xanthomes éruptifs : hypertriglycéridémie sévère"],
    ["Xanthélasma", "Tendon d’Achille"],
    "Signes cliniques",
    "Xanthélasma : dépôts jaunâtres, plans, des paupières, peu spécifique (présent aussi sans dyslipidémie). Arc cornéen avant 50 à 60 ans : évocateur d’hypercholestérolémie. Xanthomes tendineux (tendons d’Achille, extenseurs des doigts) : très évocateurs d’hypercholestérolémie familiale. Xanthomes éruptifs (papules jaunes des fesses et des coudes) et lipémie rétinienne : hypertriglycéridémie sévère. Xanthomes des plis palmaires : dysbêtalipoprotéinémie (type III).",
    CEEDMM, saisie=appariement(("Xanthomes tendineux achilléens", "Hypercholestérolémie familiale"), ("Xanthomes éruptifs des fesses", "Hypertriglycéridémie sévère"), ("Xanthomes des plis palmaires", "Dysbêtalipoprotéinémie"), ("Xanthélasma", "Signe peu spécifique"))))
C(Carte("dysl-secondaires", "223-07", "etiologies", "Hyperlipidémies secondaires", "multi", 1,
    "Quelles causes donnent une hyperlipidémie secondaire ?",
    ["Hypothyroïdie, syndrome néphrotique, cholestase, diabète, alcool, médicaments"],
    ["Endocrinopathie", "Corticoïdes"],
    "Étiologies",
    "Causes d’hyperlipidémie secondaire : hypothyroïdie, syndrome néphrotique, cholestase, insuffisance rénale chronique, diabète déséquilibré et obésité (hypertriglycéridémie), alcool (triglycérides), anorexie mentale, grossesse ; médicaments : corticoïdes, œstrogènes oraux, rétinoïdes, antirétroviraux, ciclosporine, tacrolimus, antipsychotiques atypiques, diurétiques thiazidiques à forte dose. L’hyperthyroïdie abaisse au contraire le cholestérol.",
    CEEDMM, saisie=multiple("+Hypothyroïdie", "+Syndrome néphrotique", "+Cholestase", "+Corticothérapie", "+Consommation d’alcool", "Hyperthyroïdie")))
C(Carte("dysl-bilan-sec", "223-08", "biologie", "Bilan d’une dyslipidémie secondaire", "multi", 2,
    "Quel bilan pour rechercher une dyslipidémie secondaire ?",
    ["TSH, glycémie, créatinine, protéinurie, bilan hépatique"],
    ["Fonction thyroïdienne", "Bandelette urinaire"],
    "Bilan",
    "Devant une dyslipidémie, on recherche une cause secondaire par l’interrogatoire (alcool, médicaments) et un bilan simple : TSH, glycémie à jeun, créatininémie avec DFG, protéinurie (bandelette urinaire), bilan hépatique (phosphatases alcalines, GGT, transaminases). Les CPK et les transaminases servent aussi de référence avant une statine. Le dosage de la lipoprotéine (a) une fois dans la vie est proposé par l’ESC, mais ne recherche pas une cause secondaire.",
    CEEDMM, saisie=multiple("+TSH", "+Glycémie à jeun", "+Créatininémie", "+Protéinurie", "+Phosphatases alcalines et GGT", "Cortisol libre urinaire")))
C(Carte("dysl-ttt", "223-09", "medicaments", "Principes du traitement hypolipémiant", "order", 1,
    "Classe les étapes du traitement d’une hypercholestérolémie à haut risque.",
    ["Règles hygiénodiététiques, statine, ajout d’ézétimibe, anti-PCSK9"],
    ["Statine", "Cible LDL"],
    "Traitement",
    "Le traitement vise une cible de LDL fixée par le niveau de risque. Règles hygiénodiététiques pour tous ; statine en première intention (dose adaptée à la baisse nécessaire) ; si cible non atteinte, ajout d’ézétimibe ; puis, en prévention secondaire ou hypercholestérolémie familiale non contrôlée, anticorps anti-PCSK9 (ou acide bempédoïque en cas d’intolérance aux statines). Bilan avant statine : transaminases et CPK. Hypertriglycéridémie sévère (> 5 g/L, risque de pancréatite au-delà de 10 g/L) : fibrate et prise en charge diététique stricte.",
    ESC, saisie=ordre("Règles hygiénodiététiques", "Statine", "Ajout d’ézétimibe", "Ajout d’un anti-PCSK9")))
C(Carte("dysl-statine", "223-09", "medicaments", "Surveillance d’une statine", "truefalse", 2,
    "Traitement par statine : vrai ou faux ?",
    ["Transaminases et CPK avant ; CPK seulement si myalgies"],
    ["Myalgies", "CPK"],
    "Statines",
    "Avant une statine : transaminases et CPK de référence. Contrôle du bilan lipidique et des transaminases 8 à 12 semaines après l’introduction ou un changement de dose. Les CPK ne sont redosées qu’en cas de myalgies : au-delà de 5 fois la normale, arrêt de la statine. Les statines sont contre-indiquées pendant la grossesse. Une élévation modérée des transaminases (moins de 3 fois la normale) ne justifie pas l’arrêt.",
    HAS, saisie=vrai_faux("V Les CPK sont dosées avant le début du traitement | Les CPK ne sont pas dosées avant le traitement", "V Des CPK > 5 fois la normale avec myalgies imposent l’arrêt | Des CPK à 5 fois la normale avec myalgies permettent de poursuivre", "V Les statines sont contre-indiquées pendant la grossesse | Les statines sont autorisées pendant la grossesse", "F Les CPK sont surveillées chaque mois sans symptôme | Les CPK ne sont pas surveillées en l’absence de symptôme", "F Des transaminases à 2 fois la normale imposent l’arrêt | Les statines sont arrêtées si transaminases > 3 fois la normale")))
C(Carte("dysl-rhd", "223-10", "prises-en-charge", "Règles hygiénodiététiques", "multi", 1,
    "Quelles mesures diététiques recommander dans une hypercholestérolémie ?",
    ["Moins de graisses saturées, plus de fibres, régime méditerranéen"],
    ["Graisses saturées", "Régime méditerranéen"],
    "Règles hygiénodiététiques",
    "Hypercholestérolémie : réduire les acides gras saturés (beurre, charcuterie, viandes grasses, fromages) et les acides gras trans, privilégier les acides gras insaturés (huiles d’olive et de colza, poissons gras), augmenter fruits, légumes et fibres, régime de type méditerranéen. Hypertriglycéridémie : réduire alcool, sucres simples et boissons sucrées, perte de poids. Pour tous : activité physique régulière, arrêt du tabac, contrôle du poids. Réduire les œufs n’a qu’un effet mineur ; l’exclusion totale des graisses n’est pas recommandée.",
    HAS, saisie=multiple("+Réduire les acides gras saturés", "+Augmenter les fibres", "+Privilégier les poissons gras", "+Activité physique régulière", "Supprimer les graisses", "Augmenter le beurre et la charcuterie")))
C(Carte("dysl-rhd-tg", "223-10", "prises-en-charge", "Hypertriglycéridémie : mesures prioritaires", "single", 2,
    "Hypertriglycéridémie à 4 g/L chez un buveur obèse : mesure prioritaire ?",
    ["Arrêt de l’alcool et perte de poids"],
    ["Alcool", "Sucres"],
    "Hypertriglycéridémie",
    "L’hypertriglycéridémie est très sensible aux mesures hygiénodiététiques : arrêt de l’alcool, réduction des sucres simples et des boissons sucrées, perte de poids, activité physique, équilibre du diabète. Un fibrate ne s’ajoute qu’en cas d’hypertriglycéridémie sévère persistante (supérieure à 5 g/L) malgré ces mesures ; au-delà de 10 g/L, le risque de pancréatite aiguë impose une prise en charge urgente.",
    HAS, saisie=unique("+Arrêt de l’alcool et perte de poids", "Fibrate d’emblée", "Statine forte dose", "Régime pauvre en cholestérol alimentaire")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "dysl-risque": "edn-223-niveau",
    "dysl-types": "edn-223-mixte",
    "dysl-athero": "edn-223-ldl",
    "dysl-depistage": "edn-223-famille",
    "dysl-bilan": "edn-223-bilan",
    "dysl-secondaires": "edn-223-hypothyroidie",
    "dysl-bilan-sec": "edn-223-tsh",
    "dysl-ttt": "edn-223-statines",
    "dysl-rhd": "edn-223-graisses"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("dysl-v-fried", "223-05", "biologie", "Diagnostic des dyslipidémies", "single", 5,
    "Triglycérides à 5 g/L : quelle valeur du bilan lipidique devient non fiable ?",
    ["LDL calculé par Friedewald"],
    ["Formule", "Seuil", "Dosage direct"],
    "Au-delà de 3,4 g/L",
    "Bilan lipidique (EAL) après 12 heures de jeûne : cholestérol total, HDL, triglycérides, LDL calculé par la formule de Friedewald, valable seulement si les triglycérides sont < 3,4 g/L (sinon dosage direct du LDL). Classification : hypercholestérolémie pure, hypertriglycéridémie pure, dyslipidémie mixte.",
    HAS, saisie=unique("+LDL calculé par Friedewald", "HDL-cholestérol dosé directement", "Cholestérol total dosé par enzymatique", "Glycémie à jeun associée au bilan")))
C(Carte("dysl-w-dg", "223-05", "biologie", "Diagnostic des dyslipidémies", "single", 6,
    "Bilan lipidique : conditions de prélèvement recommandées ?",
    ["À jeun de 12 heures"],
    ["Triglycérides", "Prélèvement", "Matin"],
    "Conditions",
    "Exploration d’une anomalie lipidique (EAL) : à jeun de 12 h (CT, HDL-c, TG, LDL-c calculé par Friedewald si TG < 3,4 g/L, sinon dosage direct). À confirmer par un second bilan.",
    HAS, saisie=unique("+À jeun de 12 heures", "Après un repas riche", "Le soir au coucher", "Après une heure d’exercice physique")))
C(Carte("dysl-w-sec", "223-07", "etiologies", "Hyperlipidémies secondaires", "single", 6,
    "Hypercholestérolémie récente avec prise de poids et frilosité : cause secondaire à rechercher ?",
    ["Hypothyroïdie"],
    ["TSH", "Ralentissement", "Endocrinien"],
    "Cause hormonale",
    "Hyperlipidémies secondaires : hypothyroïdie, syndrome néphrotique, cholestase, diabète, alcool, obésité, médicaments (corticoïdes, rétinoïdes, antirétroviraux, ciclosporine, œstrogènes).",
    CEEDMM, saisie=unique("+Hypothyroïdie", "Hyperthyroïdie", "Insuffisance surrénale", "Hyperparathyroïdie primaire")))
C(Carte("dysl-w-types", "223-02", "maladies", "Types de dyslipidémies", "single", 6,
    "Hypercholestérolémie familiale hétérozygote : anomalie lipidique ?",
    ["LDL-cholestérol isolé élevé"],
    ["Récepteur", "Xanthomes tendineux", "Familiale"],
    "Profil",
    "Trois grands types : hypercholestérolémie pure (LDL-c ↑, ex. familiale), hypertriglycéridémie pure (TG ↑), hyperlipidémie mixte (LDL-c et TG ↑).",
    ESC, saisie=unique("+LDL-cholestérol isolé élevé", "Triglycérides isolés élevés", "HDL-cholestérol bas", "Hyperlipidémie mixte avec chylomicrons")))
C(Carte("dysl-w-dep", "223-04", "sante-publique", "Dépistage des dyslipidémies", "single", 6,
    "Dépistage d’une dyslipidémie en population générale : chez qui le proposer ?",
    ["Homme ≥ 40 ans, femme ≥ 50 ans"],
    ["Âge", "Prévention primaire", "Une fois"],
    "Population cible",
    "HAS 2017 : bilan lipidique chez l’homme ≥ 40 ans, la femme ≥ 50 ans ou ménopausée, et à tout âge en présence de facteurs de risque, d’une maladie cardiovasculaire, ou avant contraception œstroprogestative.",
    HAS, saisie=unique("+Homme ≥ 40 ans, femme ≥ 50 ans", "Chaque adulte chaque année", "Après 75 ans", "Enfant de moins de deux ans sans antécédent")))
C(Carte("dysl-w-xanth", "223-06", "signes", "Manifestations cliniques des dyslipidémies", "single", 6,
    "Dépôts jaunâtres plans de l’angle interne des paupières : nom ?",
    ["Xanthélasma"],
    ["Paupières", "Cholestérol", "Dépôts"],
    "Lésion cutanée",
    "Xanthélasma : dépôts lipidiques jaunâtres palpébraux, peu spécifiques. Xanthomes tendineux (achilléens, extenseurs des doigts) : évocateurs d’hypercholestérolémie familiale. Arc cornéen avant 45 ans.",
    CEEDMM, saisie=unique("+Xanthélasma", "Chalazion", "Orgelet", "Grain de milium palpébral")))
C(Carte("dysl-w-trt", "223-09", "medicaments", "Traitement des dyslipidémies", "single", 6,
    "LDL-c non à l’objectif sous statine à dose maximale tolérée : ajout recommandé ?",
    ["Ézétimibe"],
    ["Absorption intestinale", "Association", "Deuxième ligne"],
    "Molécule associée",
    "Hypercholestérolémie : statine en première intention ; si objectif non atteint, ajout d’ézétimibe, puis anti-PCSK9 en prévention secondaire à haut risque. Fibrates pour les hypertriglycéridémies sévères.",
    ESC, saisie=unique("+Ézétimibe", "Fibrate", "Oméga-3", "Levure de riz rouge en complément")))
C(Carte("dysl-w-rhd", "223-10", "prises-en-charge", "Règles hygiéno-diététiques", "single", 6,
    "Hypertriglycéridémie : mesure diététique la plus efficace ?",
    ["Arrêt de l’alcool"],
    ["Sucres rapides", "Poids", "Sevrage"],
    "Mesure prioritaire",
    "Hypertriglycéridémie : arrêt de l’alcool, réduction des sucres simples et des graisses, perte de poids, activité physique. Hypercholestérolémie : réduire les acides gras saturés, augmenter fibres et végétaux.",
    HAS, saisie=unique("+Arrêt de l’alcool", "Régime sans sel", "Supplément en fer", "Régime hyperprotidique riche en viande rouge")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("dysl-s-rhd1", "223-10", "prises-en-charge", "Cholestérol alimentaire", "single", 5,
    "Hypercholestérolémie : effet de la réduction des œufs ?",
    ["Bénéfice mineur"],
    ["Graisses saturées", "Alimentaire", "Absorption"],
    "Diététique",
    "Hypercholestérolémie : réduire les graisses saturées et trans, augmenter les fibres, fruits et légumes, activité physique ; réduire les œufs n’a qu’un effet mineur ; l’hypertriglycéridémie est très sensible aux mesures hygiénodiététiques (alcool, sucres, poids).",
    ESC, saisie=unique("+Bénéfice mineur", "Baisse de 50 % du LDL", "Normalisation du LDL", "Hausse du HDL")))
C(Carte("dysl-s-rhd2", "223-10", "complications", "Hypertriglycéridémie sévère", "single", 5,
    "Triglycérides à 15 g/L : complication imposant une prise en charge urgente ?",
    ["Pancréatite aiguë"],
    ["Chylomicrons", "Abdomen", "Seuil"],
    "Urgence",
    "Une hypertriglycéridémie sévère (> 10 g/L) expose à la pancréatite aiguë et impose une prise en charge urgente (arrêt de l’alcool, régime pauvre en graisses, équilibre glycémique) ; un fibrate ne s’ajoute qu’en cas d’hypertriglycéridémie sévère persistante.",
    ESC, saisie=unique("+Pancréatite aiguë", "Infarctus du myocarde", "Goutte", "Lithiase rénale")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("dysl-j-sec1", "223-07", "etiologies", "Hyperlipidémie secondaire : médicaments", "multi", 5,
    "Médicaments pouvant donner une hyperlipidémie secondaire ?",
    ["Corticoïdes", "Rétinoïdes", "Ciclosporine"],
    ["Iatrogénie", "Bilan lipidique"],
    "Cause",
    "Causes secondaires : hypothyroïdie, syndrome néphrotique, cholestase, diabète déséquilibré, alcool (triglycérides), et médicaments : corticoïdes, rétinoïdes, ciclosporine, antirétroviraux, œstrogènes oraux, thiazidiques à forte dose.",
    HAS, saisie=multiple("+Corticoïdes", "+Rétinoïdes", "+Ciclosporine", "Metformine en monothérapie", "Paracétamol au long cours")))
C(Carte("dysl-j-sec2", "223-07", "etiologies", "Hypertriglycéridémie et alcool", "single", 5,
    "Hypertriglycéridémie isolée chez un buveur excessif : cause secondaire évoquée ?",
    ["Alcool"],
    ["Triglycérides", "Sevrage"],
    "Cause",
    "L’alcool élève surtout les triglycérides ; le sevrage les fait baisser. Autres causes d’hypertriglycéridémie : diabète déséquilibré, obésité, œstrogènes oraux.",
    HAS, saisie=unique("+Alcool", "Hypothyroïdie fruste", "Syndrome néphrotique", "Cholestase chronique")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("dysl-g-ty1", "223-02", "biologie", "Dyslipidémie mixte", "single", 5,
    "LDL-cholestérol et triglycérides élevés tous deux : type de dyslipidémie ?",
    ["Hyperlipidémie mixte"],
    ["Combiné", "Deux fractions"],
    "Type",
    "Trois grands types : hypercholestérolémie pure (LDL élevé), hypertriglycéridémie pure (TG élevés), hyperlipidémie mixte (les deux) ; un HDL bas est un marqueur de risque, pas une cible thérapeutique.",
    HAS, saisie=unique("+Hyperlipidémie mixte", "Hypercholestérolémie pure", "Hypertriglycéridémie pure", "Hypo-HDLémie")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("dysl-e-rep1", "223-04", "prises-en-charge", "Répétition du bilan lipidique", "single", 4,
    "Bilan lipidique normal sans changement de risque : renouvellement ?",
    ["Non répété"],
    ["Dépistage", "Facteurs", "Fréquence"],
    "Renouvellement",
    "Le bilan lipidique de dépistage n’est pas répété s’il est normal sans changement de risque cardiovasculaire ; il est indiqué en cas de facteur de risque, d’insuffisance rénale, de maladie cardiovasculaire ou avant contraception œstroprogestative.",
    HAS, saisie=unique("+Non répété", "Chaque année", "Chaque trimestre", "À chaque consultation")))
C(Carte("dysl-e-ir1", "223-04", "etiologies", "Dépistage : insuffisance rénale", "single", 4,
    "Maladie rénale chronique : intérêt d’un bilan lipidique ?",
    ["Oui, risque élevé"],
    ["Cardiovasculaire", "DFG", "Statine"],
    "Indication",
    "L’insuffisance rénale chronique est une indication de bilan lipidique (risque cardiovasculaire élevé à très élevé).",
    ESC, saisie=unique("+Oui, risque élevé", "Non, inutile", "Seulement si dialyse", "Oui, pour préparer la dialyse")))
C(Carte("dysl-e-arc1", "223-06", "signes", "Arc cornéen", "single", 4,
    "Arc cornéen : âge en deçà duquel il évoque une dyslipidémie ?",
    ["Avant 50 à 60 ans"],
    ["Gérontoxon", "Cholestérol", "Périphérie"],
    "Âge",
    "L’arc cornéen est évocateur d’hypercholestérolémie familiale avant 50 à 60 ans ; xanthélasma : dépôts lipidiques jaunâtres palpébraux ; xanthomes éruptifs (papules jaunes des fesses) : hypertriglycéridémie majeure.",
    CEEDMM, saisie=unique("+Avant 50 à 60 ans", "Après 80 ans", "Avant 5 ans", "Après 40 ans")))
C(Carte("dysl-e-erup1", "223-06", "signes", "Xanthomes éruptifs", "single", 5,
    "Papules jaunes des fesses d’apparition brutale : anomalie lipidique ?",
    ["Hypertriglycéridémie majeure"],
    ["Pancréatite", "Éruptif", "Chylomicrons"],
    "Anomalie",
    "Les xanthomes éruptifs (papules jaunes des fesses et des coudes) traduisent une hypertriglycéridémie majeure, avec risque de pancréatite aiguë.",
    CEEDMM, saisie=unique("+Hypertriglycéridémie majeure", "Hypercholestérolémie familiale", "HDL bas", "Lp(a) élevée")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("dysl-b-trt1", "223-09", "prises-en-charge", "Surveillance d’une statine", "single", 4,
    "Statine : contrôle des transaminases ?",
    ["8 à 12 semaines après"],
    ["Bilan", "Tolérance"],
    "Surveillance",
    "Le traitement vise une cible de LDL fixée par le niveau de risque ; statine à dose adaptée à la baisse nécessaire, ézétimibe ou acide bempédoïque en cas d’intolérance aux statines, anti-PCSK9 si cible non atteinte. Bilan lipidique et transaminases 8 à 12 semaines après l’introduction ; CPK si myalgies. Hypertriglycéridémie : risque de pancréatite au-delà de 10 g/L, prise en charge diététique stricte.",
    HAS, saisie=unique("+8 à 12 semaines après", "Chaque semaine le 1er mois", "À 2 ans", "Après 5 ans de traitement")))
C(Carte("dysl-b-trt2", "223-09", "prises-en-charge", "Intolérance aux statines", "single", 5,
    "Intolérance aux statines : alternative ?",
    ["Ézétimibe"],
    ["Absorption", "Intestin"],
    "Alternative",
    "En cas d’intolérance aux statines : ézétimibe ou acide bempédoïque, puis anti-PCSK9 selon le risque.",
    ESC, saisie=unique("+Ézétimibe", "Oméga-3 à forte dose", "Levure de riz rouge", "Fibrate associé à la statine")))
C(Carte("dysl-b-trt3", "223-09", "complications", "Hypertriglycéridémie majeure", "single", 4,
    "Triglycérides : seuil de risque de pancréatite ?",
    ["> 10 g/L"],
    ["Chylomicrons", "Diététique"],
    "Seuil",
    "Au-delà de 10 g/L de triglycérides, le risque de pancréatite aiguë impose une prise en charge diététique stricte (graisses très réduites, alcool arrêté) ± fibrate.",
    CEEDMM, saisie=unique("+> 10 g/L", "> 1,5 g/L", "> 2 g/L", "> 4 g/L")))
C(Carte("dysl-b-rcv1", "223-01", "scores", "SCORE2", "single", 4,
    "SCORE2 : âge d’application ?",
    ["40 à 69 ans"],
    ["Risque à 10 ans", "Europe"],
    "Âge",
    "SCORE2 (40 à 69 ans) estime le risque à 10 ans d’événement cardiovasculaire fatal et non fatal ; SCORE2-OP au-delà de 70 ans. Sont d’emblée à haut ou très haut risque : maladie cardiovasculaire documentée, diabète avec atteinte d’organe cible, insuffisance rénale chronique sévère, hypercholestérolémie familiale (au moins haut risque). Les référentiels récents de collège citent les cibles ESC.",
    ESC, saisie=unique("+40 à 69 ans", "18 à 40 ans", "Plus de 80 ans", "Dès 18 ans, sans limite haute")))
C(Carte("dysl-b-rcv2", "223-01", "scores", "Hypercholestérolémie familiale", "single", 5,
    "Hypercholestérolémie familiale : catégorie de risque ?",
    ["Au moins haut risque"],
    ["LDL élevé", "Génétique"],
    "Catégorie",
    "Une hypercholestérolémie familiale classe le patient au moins à haut risque, sans utiliser SCORE2.",
    ESC, saisie=unique("+Au moins haut risque", "Risque faible", "Risque modéré", "Risque calculé par SCORE2")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("dysl-r-val1", "223-05", "seuils", "Bilan lipidique normal", "match", 4,
    "Sujet sans facteur de risque : associer paramètre et valeur usuelle",
    ["Associer"],
    ["Friedewald", "Jeûne"],
    "Valeurs",
    "Valeurs usuelles : LDL < 1,60 g/L, HDL > 0,40 g/L, TG < 1,50 g/L ; LDL calculé par Friedewald si TG < 3,4 g/L, sinon dosage direct du LDL ; l’électrophorèse des lipoprotéines n’est utile qu’en cas de dyslipidémie complexe.",
    HAS, saisie=appariement(("LDL", "< 1,60 g/L"), ("HDL", "> 0,40 g/L"), ("Triglycérides", "< 1,50 g/L"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("dysl-t-sec1", "223-08", "biologie", "Dyslipidémie secondaire : bilan", "multiple", 4,
    "Dyslipidémie : bilan d’une cause secondaire ?",
    ["TSH", "Glycémie", "Créatinine", "Bandelette urinaire"],
    ["Statine", "Interrogatoire"],
    "Bilan",
    "Devant une dyslipidémie, on recherche une cause secondaire par l’interrogatoire (alcool, médicaments) et le bilan : TSH, glycémie, créatinine, bandelette urinaire (syndrome néphrotique), transaminases et gamma-GT (les transaminases servent aussi de référence avant une statine). Le dosage de la lipoprotéine(a) une fois dans la vie est proposé par l’ESC.",
    HAS, saisie=multiple("+TSH", "+Glycémie", "+Créatinine", "+Bandelette urinaire", "Cortisol libre urinaire", "Ferritine")))
C(Carte("dysl-t-sec2", "223-08", "biologie", "Lipoprotéine(a)", "single", 4,
    "Lp(a) : fréquence de dosage proposée par l’ESC ?",
    ["Une fois dans la vie"],
    ["Génétique", "ESC"],
    "Bilan",
    "Lp(a) : déterminée génétiquement, dosage une fois dans la vie proposé par l’ESC pour affiner le risque.",
    ESC, saisie=unique("+Une fois dans la vie", "Chaque année", "Chaque trimestre", "À chaque bilan lipidique")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("dysl-i-ath2", "223-03", "mecanismes", "Lipoprotéines et athérome", "vrai_faux", 4,
    "Lipides et athérosclérose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Intima", "Transport inverse"],
    "Lipides",
    "Le lien entre LDL et risque cardiovasculaire est causal. Le HDL participe au transport inverse du cholestérol. Les cellules spumeuses sont des macrophages chargés de LDL oxydé.",
    ESC, saisie=vrai_faux("V Lien LDL-risque causal | Lien LDL-risque fortuit", "V HDL dans le transport inverse | LDL dans le transport inverse", "V Cellules spumeuses issues des macrophages | Cellules spumeuses issues des plaquettes")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("dysl-p-hd1", "223-10", "prises-en-charge", "Règles diététiques et lipides", "match", 3,
    "Anomalie lipidique et mesure diététique : appariez.",
    ["Appariement"],
    ["Lipides", "Alimentation"],
    "Diététique",
    "Hypertriglycéridémie : réduction des sucres simples, boissons sucrées et alcool (très sensible aux mesures). Hypercholestérolémie LDL : réduire les graisses saturées (viandes grasses, beurre), privilégier huiles d’olive et de colza, fibres.",
    HAS, saisie=appariement(("Triglycérides élevés", "Supprimer les boissons sucrées"), ("LDL élevé", "Limiter les viandes grasses"), ("Apport en acides gras insaturés", "Huile d’olive ou de colza"))))
C(Carte("dysl-p-hd2", "223-10", "medicaments", "Fibrate", "truefalse", 4,
    "Hypertriglycéridémie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lipides", "Traitement"],
    "Traitement",
    "L’hypertriglycéridémie est très sensible aux mesures hygiénodiététiques (alcool, sucres simples) ; un fibrate ne s’ajoute qu’en cas d’hypertriglycéridémie sévère persistante (risque de pancréatite).",
    ESC, saisie=vrai_faux("V Très sensible au régime | Insensible au régime", "V Fibrate si élévation sévère persistante | Fibrate dès la première élévation modérée", "V Alcool à réduire | Alcool sans effet")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("dysl-q2-sec1", "223-07", "etiologies", "Hyperlipidémies secondaires", "multiple", 2,
    "Causes d’hyperlipidémie secondaire ?",
    ["Hypothyroïdie", "Syndrome néphrotique", "Antipsychotiques atypiques", "Œstrogènes oraux"],
    ["Lipides", "Cause"],
    "Secondaires",
    "Hypothyroïdie, syndrome néphrotique, cholestase, diabète mal équilibré, alcool, obésité, anorexie mentale ; médicaments : corticoïdes, œstrogènes oraux, rétinoïdes, antirétroviraux, immunosuppresseurs, antipsychotiques atypiques, diurétiques thiazidiques à forte dose. Le traitement de la cause les fait baisser.",
    CEEDMM, saisie=multiple("+Hypothyroïdie", "+Syndrome néphrotique", "+Antipsychotiques atypiques", "+Œstrogènes oraux", "Hyperthyroïdie", "Insuffisance surrénale")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("dysl-s2-typ1", "223-02", "maladies", "Trois types de dyslipidémies", "match", 3,
    "Associer chaque dyslipidémie à son profil lipidique.",
    ["Appariement"],
    ["Lipides", "Fredrickson"],
    "Classification",
    "En pratique, on distingue trois grands types : hypercholestérolémie pure (LDL élevé, type IIa de Fredrickson, dont la forme familiale), hypertriglycéridémie pure (type IV, risque de pancréatite si > 10 g/L) et dyslipidémie mixte (type IIb). Un HDL bas est un marqueur de risque mais n’est pas une cible thérapeutique.",
    HAS, saisie=appariement(("Hypercholestérolémie pure", "Type IIa"), ("Dyslipidémie mixte", "Type IIb"), ("Hypertriglycéridémie pure", "Type IV"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("dysl-u2-xan1", "223-06", "signes", "Xanthomes et dyslipidémies", "match", 3,
    "Associer chaque manifestation à la dyslipidémie évoquée.",
    ["Appariement"],
    ["Lipides", "Dépôts"],
    "Sémiologie",
    "Xanthélasma : dépôts lipidiques jaunâtres palpébraux, présent aussi sans dyslipidémie. Xanthomes tendineux (tendon d’Achille, extenseurs des doigts) : hypercholestérolémie familiale. Xanthomes éruptifs (papules jaunes des fesses, des coudes) et lipémie rétinienne : hypertriglycéridémie majeure, avec risque de pancréatite aiguë.",
    CEEDMM, saisie=appariement(("Xanthomes tendineux", "Hypercholestérolémie familiale"), ("Xanthomes éruptifs", "Hypertriglycéridémie majeure"), ("Xanthélasma", "Paupières"))))

# --- couverture 2026-12 (vague 34) ---
C(Carte("dysl-b3-sec1", "223-07", "etiologies", "Hypertriglycéridémie secondaire", "multiple", 2,
    "Causes d’hypertriglycéridémie secondaire ?",
    ["Alcool", "Diabète déséquilibré", "Œstrogènes oraux"],
    ["Lipides", "Triglycérides"],
    "Causes",
    "Hyperlipidémies secondaires : hypothyroïdie, syndrome néphrotique, cholestase, anorexie mentale (cholestérol) ; alcool, diabète déséquilibré, obésité, insuffisance rénale (triglycérides) ; médicaments : corticoïdes, œstrogènes oraux, diurétiques thiazidiques à forte dose, rétinoïdes, antirétroviraux ; le traitement de la cause les fait baisser.",
    HAS, saisie=multiple("+Alcool", "+Diabète déséquilibré", "+Œstrogènes oraux", "Hyperthyroïdie", "Activité physique régulière")))
C(Carte("dysl-b3-ano1", "223-07", "etiologies", "Anorexie mentale et lipides", "unique", 3,
    "Anorexie mentale : anomalie lipidique possible ?",
    ["Hypercholestérolémie"],
    ["Lipides", "Nutrition"],
    "Lipides",
    "Causes d’hypercholestérolémie secondaire : hypothyroïdie, syndrome néphrotique, cholestase, anorexie mentale ; le traitement de la cause les fait baisser.",
    CEEDMM, saisie=unique("+Hypercholestérolémie", "Hypertriglycéridémie massive", "Effondrement du HDL", "Chylomicronémie")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("dysl-c3-hdl1", "223-02", "biologie", "HDL bas", "vrai_faux", 2,
    "Dyslipidémies : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cholestérol", "Triglycérides"],
    "Types",
    "Selon le bilan lipidique on distingue trois grands types : hypercholestérolémie pure (LDL élevé, type IIa de Fredrickson), hypertriglycéridémie pure (risque de pancréatite si > 10 g/L), hyperlipidémie mixte (type IIb) ; un HDL bas est un marqueur de risque mais n’est pas une cible thérapeutique.",
    ESC, saisie=vrai_faux("V HDL bas : marqueur de risque | HDL bas : protecteur", "V Pancréatite si triglycérides > 10 g/L | Pancréatite si triglycérides > 2 g/L", "F HDL bas : cible thérapeutique | HDL bas : pas une cible")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("dysl-j3-sec1", "223-08", "biologie", "Dyslipidémie secondaire : bilan", "multiple", 2,
    "Dyslipidémie : bilan à la recherche d’une cause secondaire ?",
    ["TSH", "Protéinurie", "Transaminases"],
    ["Lipides", "Cause"],
    "Secondaire",
    "Devant une dyslipidémie, on recherche une cause secondaire par l’interrogatoire (médicaments, alcool) et un bilan simple : TSH (hypothyroïdie), glycémie, créatinine, protéinurie (syndrome néphrotique), bilan hépatique (cholestase) ; les transaminases et CPK servent aussi de référence avant une statine ; le dosage de la lipoprotéine(a), déterminée génétiquement, une fois dans la vie proposé par l’ESC pour affiner le risque.",
    ESC, saisie=multiple("+TSH", "+Protéinurie", "+Transaminases", "Cortisol libre urinaire de première intention", "Scintigraphie osseuse")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("dysl-k3-sec2", "223-07", "etiologies", "Hyperlipidémies secondaires : causes", "match", 3,
    "Associer chaque cause à la dyslipidémie qu’elle favorise",
    ["Appariement"],
    ["Lipides", "Cause"],
    "Secondaires",
    "Causes d’hyperlipidémie secondaire : hypercholestérolémie (hypothyroïdie, syndrome néphrotique, cholestase, anorexie mentale), hypertriglycéridémie (alcool : le sevrage les fait baisser ; diabète déséquilibré, obésité, insuffisance rénale) ; médicaments : antipsychotiques atypiques, corticoïdes, diurétiques thiazidiques à forte dose, rétinoïdes, inhibiteurs de protéase ; le traitement de la cause les fait baisser.",
    CEEDMM, saisie=appariement(("Hypothyroïdie", "Hypercholestérolémie"), ("Alcool", "Hypertriglycéridémie"), ("Antipsychotique atypique", "Dyslipidémie médicamenteuse"), ("Anorexie mentale", "Hypercholestérolémie paradoxale"))))
C(Carte("dysl-k3-typ1", "223-02", "maladies", "Trois types de dyslipidémies", "match", 2,
    "Associer chaque dyslipidémie à sa description",
    ["Appariement"],
    ["Lipides", "Bilan"],
    "Types",
    "Selon le bilan lipidique on distingue trois grands types : hypercholestérolémie pure (LDL élevé, type IIa de Fredrickson, dont la forme familiale), hypertriglycéridémie pure (type IV), dyslipidémie mixte (type IIb) ; en pratique on raisonne sur le LDL-c et les triglycérides.",
    CEEDMM, saisie=appariement(("Type IIa", "Hausse isolée du LDL"), ("Type IV", "Hausse isolée des triglycérides"), ("Type IIb", "LDL et triglycérides élevés"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("dysl-n3-typ1", "223-02", "maladies", "Dyslipidémies : trois types", "match", 2,
    "Associer chaque bilan lipidique au type de dyslipidémie",
    ["Appariement"],
    ["Lipides", "Bilan"],
    "Types",
    "Selon le bilan lipidique on distingue trois grands types : hypercholestérolémie pure (LDL-c élevé, type IIa de Fredrickson, dont la forme familiale), hypertriglycéridémie pure (type IV, risque de pancréatite si > 10 g/L), dyslipidémie mixte (type IIb : LDL-c et triglycérides élevés) ; en pratique on raisonne sur le LDL-c pour le risque cardiovasculaire.",
    HAS, saisie=appariement(("LDL-c élevé, triglycérides normaux", "Hypercholestérolémie pure"), ("Triglycérides élevés, LDL-c normal", "Hypertriglycéridémie pure"), ("LDL-c et triglycérides élevés", "Dyslipidémie mixte"), ("LDL-c très élevé dès l’enfance", "Forme familiale"))))

# --- couverture 2026-12 (vague 52) ---
C(Carte("dysl-t3-cib1", "223-09", "prises-en-charge", "LDL : ce qui fixe la cible", "unique", 2,
    "Dyslipidémie : élément qui fixe la cible de LDL-cholestérol ?",
    ["Niveau de risque cardiovasculaire"],
    ["Cholestérol", "Prévention"],
    "Cible",
    "Traitement des dyslipidémies : le traitement vise une cible de LDL fixée par le niveau de risque cardiovasculaire ; règles hygiéno-diététiques, statine à dose adaptée à la baisse nécessaire, ézétimibe si besoin, ou acide bempédoïque en cas d’intolérance aux statines ; hypertriglycéridémie majeure : le risque de pancréatite aiguë impose une prise en charge diététique stricte.",
    ESC, saisie=unique("+Niveau de risque cardiovasculaire", "Taux de HDL-cholestérol initial", "Âge du patient seul", "Poids corporel et tour de taille du patient")))
C(Carte("dysl-t3-elp1", "223-05", "biologie", "Électrophorèse des lipoprotéines", "unique", 2,
    "Électrophorèse des lipoprotéines : indication ?",
    ["Dyslipidémie complexe"],
    ["Lipides", "Laboratoire"],
    "Indication",
    "Diagnostic d’une dyslipidémie : bilan lipidique à jeun (cholestérol total, HDL, triglycérides, LDL calculé par Friedewald si TG < 3,4 g/L, sinon dosage direct du LDL) ; valeurs usuelles chez un sujet sans facteur de risque ; l’électrophorèse des lipoprotéines n’est utile qu’en cas de dyslipidémie complexe (phénotypage précis).",
    HAS, saisie=unique("+Dyslipidémie complexe", "Tout bilan lipidique", "Dépistage annuel", "Avant toute prescription de statine")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-223-01", "223-01", "scores", "Risque cardiovasculaire", "unique", 5,
    "SCORE2 : quelle issue prédit-il à 10 ans ?",
    ["Événements fatals et non fatals"],
    ["Infarctus, AVC", "Selon le pays"],
    "Évaluation",
    "SCORE2 : événements cardiovasculaires mortels ou non ; SCORE : mortalité seule.",
    ("ESC/EAS 2019 · Guidelines for the management of dyslipidaemias ; ESC 2021, SCORE2 (Eur Heart J)", "https://doi.org/10.1093/eurheartj/ehz455"), saisie=unique("+Événements fatals et non fatals", "Espérance de vie", "Décès par cancer et suicide", "Insuffisance rénale")))
C(Carte("v70-223-02", "223-04", "etiologies", "Dyslipidémie", "unique", 5,
    "Avant quelle prescription hormonale doser les lipides ?",
    ["Contraception œstroprogestative"],
    ["3-6 mois après aussi", "Triglycérides"],
    "Étiologie",
    "Bilan lipidique et glycémique avant ou 3-6 mois après une pilule combinée.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Contraception œstroprogestative", "Progestatif local", "Pose d’un DIU au cuivre", "Préservatif")))
C(Carte("v70-223-03", "223-05", "signes", "Dyslipidémie", "unique", 5,
    "Xanthomes tendineux : quelle dyslipidémie ?",
    ["Hypercholestérolémie familiale"],
    ["Tendon d’Achille", "Récepteur du LDL"],
    "Sémiologie",
    "Xanthomes tendineux et arc cornéen jeune : forme familiale, dépister les parents.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Hypercholestérolémie familiale", "Sitostérolémie acquise", "Hypertriglycéridémie familiale", "Dyslipidémie mixte")))
C(Carte("v70-223-04", "223-05", "etiologies", "Dyslipidémie", "unique", 5,
    "Dyslipidémie : causes secondaires à éliminer par trois dosages ?",
    ["TSH, créatinine, glycémie"],
    ["Bandelette urinaire", "Hypothyroïdie"],
    "Biologie",
    "Hypothyroïdie, syndrome néphrotique, insuffisance rénale, diabète, cholestase, médicaments.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+TSH, créatinine, glycémie", "PSA, CRP, INR", "Fer, B12, folates", "IgE, ECA, ASLO")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-223-05", "223-04", "biologie", "Bilan lipidique", "unique", 5,
    "Exploration d’une anomalie lipidique : que contient-elle ?",
    ["CT, HDL, triglycérides, LDL calculé"],
    ["À jeun de 12 heures", "Formule de Friedewald"],
    "Biologie",
    "LDL calculable seulement si triglycérides < 3,4 à 4 g/L.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+CT, HDL, triglycérides, LDL calculé", "CT et apolipoprotéines A et B", "Triglycérides, lipase et glycémie", "HDL, ferritine et CRP")))
C(Carte("v70-223-06", "223-04", "mecanismes", "Bilan lipidique", "unique", 6,
    "Formule de Friedewald : au-delà de quels triglycérides est-elle fausse ?",
    ["4 g/L"],
    ["LDL à doser directement", "Sérum trouble"],
    "Seuil",
    "LDL = CT − HDL − TG/5 (en g/L).",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+4 g/L", "0,5 g/L", "1 g/L", "1,5 g/L")))
C(Carte("v70-223-07", "223-06", "signes", "Dyslipidémie", "unique", 6,
    "Tendon d’Achille épaissi et LDL à 2,8 g/L : quelle maladie ?",
    ["Hypercholestérolémie familiale"],
    ["Xanthomes tendineux", "Infarctus précoce"],
    "Diagnostic",
    "Transmission dominante, une personne sur 250 à 300.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 223 Dyslipidémies", "https://www.sfendocrino.org"), saisie=unique("+Hypercholestérolémie familiale", "Goutte", "Hypothyroïdie", "Spondyloarthrite")))
C(Carte("v70-223-08", "223-06", "sante-publique", "Hypercholestérolémie familiale", "unique", 5,
    "Hypercholestérolémie familiale hétérozygote : quelle fréquence ?",
    ["1 sur 250"],
    ["Autosomique dominante", "Sous-diagnostiquée"],
    "Proportion",
    "Moins de 10 à 20 % des sujets atteints sont diagnostiqués.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 223 Dyslipidémies", "https://www.sfendocrino.org"), saisie=unique("+1 sur 250", "1 sur 10", "1 sur 10 000", "1 sur 1 000 000")))
C(Carte("v70-223-09", "223-09", "medicaments", "Dyslipidémie", "unique", 7,
    "LDL trop haut sous statine et ézétimibe, coronarien : quelle classe injectable ?",
    ["Anti-PCSK9"],
    ["Toutes les 2 à 4 semaines", "Évolocumab"],
    "Traitement",
    "Ils baissent le LDL de 50 à 60 % supplémentaires.",
    ("ESC/EAS 2019 · Guidelines for the management of dyslipidaemias ; ESC 2021, SCORE2 (Eur Heart J)", "https://doi.org/10.1093/eurheartj/ehz455"), saisie=unique("+Anti-PCSK9", "Anti-TNF", "Acide nicotinique", "Anti-IgE")))
C(Carte("v70-223-10", "223-10", "sante-publique", "Diététique", "unique", 5,
    "Combien de cholestérol sanguin vient de la production par le foie ?",
    ["≈ 70 %"],
    ["Régime d’effet modeste", "HMG-CoA réductase"],
    "Santé publique",
    "D’où une baisse du LDL limitée à 10 % environ par le régime seul.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+≈ 70 %", "≈ 5 %", "≈ 20 %", "≈ 40 %")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-223-11", "223-01", "sante-publique", "Risque cardiovasculaire", "unique", 7,
    "SCORE2 : quel paramètre lipidique entre-t-on ?",
    ["Cholestérol non-HDL"],
    ["Avec âge, sexe, tabac, PAS", "Région de risque"],
    "Santé publique",
    "La France est classée en région à bas risque.",
    ("ESC/EAS 2019 · Guidelines for the management of dyslipidaemias ; ESC 2021, SCORE2 (Eur Heart J)", "https://doi.org/10.1093/eurheartj/ehz455"), saisie=unique("+Cholestérol non-HDL", "Triglycérides", "Apoprotéine A", "LDL seul")))
C(Carte("v70-223-12", "223-01", "seuils", "Risque cardiovasculaire", "unique", 7,
    "Avant 50 ans, à partir de quel SCORE2 le risque est-il élevé ?",
    ["2,5 %"],
    ["Très élevé dès 7,5 %", "ESC 2021"],
    "Seuil",
    "Entre 50 et 69 ans : 5 % et 10 %.",
    ("ESC/EAS 2019 · Guidelines for the management of dyslipidaemias ; ESC 2021, SCORE2 (Eur Heart J)", "https://doi.org/10.1093/eurheartj/ehz455"), saisie=unique("+2,5 %", "0,5 %", "20 %", "30 %")))
C(Carte("v70-223-13", "223-05", "signes", "Dyslipidémies", "unique", 7,
    "Anneau blanc autour de l’iris avant 45 ans : quel nom ?",
    ["Gérontoxon"],
    ["Dépôt de cholestérol", "Banal chez l’âgé"],
    "Sémiologie",
    "Aussi appelé arc cornéen.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Gérontoxon", "Kayser-Fleischer", "Hypopion", "Ptérygion")))
C(Carte("v70-223-14", "223-05", "maladies", "Dyslipidémies", "unique", 7,
    "Sérum lactescent, triglycérides à 25 g/L : quel risque digestif ?",
    ["Pancréatite"],
    ["Au-delà de 10 g/L", "Chylomicrons"],
    "Diagnostic",
    "Traitement : fibrates et régime sans alcool.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Pancréatite", "Hépatite A", "Occlusion", "Colite")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-223-15", "223-09", "medicaments", "Dyslipidémie", "unique", 7,
    "Statine et antibiotique : quel macrolide est contre-indiqué ?",
    ["Clarithromycine"],
    ["CYP3A4", "Rhabdomyolyse"],
    "Antibiothérapie",
    "Suspendre la simvastatine le temps de l’antibiotique.",
    ("ESC/EAS 2019 · Guidelines for the management of dyslipidaemias ; ESC 2021, SCORE2 (Eur Heart J)", "https://doi.org/10.1093/eurheartj/ehz455"), saisie=unique("+Clarithromycine", "Céfuroxime", "Amoxicilline", "Doxycycline")))
C(Carte("v70-223-16", "223-10", "sante-publique", "Dyslipidémie", "unique", 6,
    "Hypercholestérolémie : quel type de graisse remplacer en priorité ?",
    ["Acides gras saturés"],
    ["Beurre, charcuterie, palme", "Huile de colza à la place"],
    "Santé publique",
    "Les acides gras trans sont encore plus délétères.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Acides gras saturés", "Acides gras mono-insaturés", "Oméga 3", "Stérols végétaux")))
C(Carte("v71-223-01", "223-02", "biologie", "Dyslipidémie héréditaire", "unique", 4,
    "Xanthomes tendineux et infarctus précoce : quelle fraction lipidique est élevée ?",
    ["LDL-cholestérol"],
    ["Triglycérides normaux", "Au-delà de 1,9 g/L"],
    "Fraction",
    "La forme hétérozygote touche environ une personne sur 250. On dépiste les parents proches.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+LDL-cholestérol", "HDL-cholestérol", "Triglycérides", "Chylomicrons")))
C(Carte("v71-223-02", "223-02", "biologie", "Deux fractions", "unique", 4,
    "LDL à 1,9 et triglycérides à 3 g/L : quel type de dyslipidémie ?",
    ["Hyperlipidémie mixte"],
    ["Deux fractions hautes", "Diabète, syndrome métabolique"],
    "Type",
    "On cherche un diabète, l’alcool, une hypothyroïdie ou un syndrome néphrotique.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Hyperlipidémie mixte", "Hypercholestérolémie pure", "Hypertriglycéridémie pure", "Hypolipidémie")))
C(Carte("v71-223-03", "223-06", "signes", "Des taches près du nez", "unique", 2,
    "Plaques jaunes planes des paupières : quel nom dermatologique ?",
    ["Xanthélasma"],
    ["LDL parfois normal", "Bilan lipidique"],
    "Nom",
    "Un patient sur deux a un bilan lipidique normal.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 223 Dyslipidémies", "https://www.sfendocrino.org"), saisie=unique("+Xanthélasma", "Chalazion", "Milium", "Orgelet")))
C(Carte("v71-223-04", "223-06", "seuils", "Un anneau blanc autour de l’iris", "unique", 3,
    "Gérontoxon chez un adulte : quand devient-il anormal ?",
    ["Avant 50 à 60 ans"],
    ["Dyslipidémie", "Banal chez le vieillard"],
    "Âge",
    "Il est banal chez le sujet très âgé.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 223 Dyslipidémies", "https://www.sfendocrino.org"), saisie=unique("+Avant 50 à 60 ans", "Après 80 ans", "Entre 70 et 90 ans", "À tout âge")))
C(Carte("v71-223-05", "223-06", "biologie", "Du beurre dans le sérum", "unique", 3,
    "Xanthomes éruptifs et sérum lactescent : quelle anomalie ?",
    ["Hypertriglycéridémie majeure"],
    ["Risque de pancréatite", "Diabète déséquilibré"],
    "Anomalie",
    "Au-delà de 10 g/L, une pancréatite menace.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 223 Dyslipidémies", "https://www.sfendocrino.org"), saisie=unique("+Hypertriglycéridémie majeure", "LDL à 1,9 g/L", "HDL effondré isolé", "Lipoprotéine(a) élevée isolée")))
C(Carte("v71-223-06", "223-06", "seuils", "Pas si rare", "unique", 3,
    "LDL élevé d’origine monogénique : quelle prévalence en population générale ?",
    ["1 sur 250"],
    ["Forme hétérozygote", "Sous-diagnostiquée"],
    "Prévalence",
    "La forme homozygote est exceptionnelle.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 223 Dyslipidémies", "https://www.sfendocrino.org"), saisie=unique("+1 sur 250", "1 sur 10", "1 sur 50 000", "1 sur 1 000 000")))
C(Carte("v71-223-07", "223-06", "maladies", "Un gène, des tendons", "unique", 2,
    "Infarctus à 40 ans du père et xanthomes tendineux du fils : quelle maladie ?",
    ["Hypercholestérolémie familiale"],
    ["Récepteur du LDL", "Dépistage en cascade"],
    "Maladie",
    "Le dépistage concerne tous les apparentés.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 223 Dyslipidémies", "https://www.sfendocrino.org"), saisie=unique("+Hypercholestérolémie familiale", "Hyperuricémie familiale juvénile", "Hémochromatose", "Syndrome métabolique")))
C(Carte("v71-223-08", "223-05", "biologie", "Une formule qui se trompe", "unique", 3,
    "TG à 4,5 g/L : quel résultat du laboratoire faut-il ignorer ?",
    ["LDL calculé par Friedewald"],
    ["Formule fausse au-delà de 4 g/L", "Demander un dosage direct"],
    "Résultat",
    "On demande alors un dosage direct ou le non-HDL.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+LDL calculé par Friedewald", "HDL mesuré", "Cholestérol total", "Triglycérides eux-mêmes")))
C(Carte("v71-223-09", "223-05", "biologie", "Rendez-vous le ventre vide", "unique", 1,
    "Première exploration des lipides : quelle consigne donner avant la prise de sang ?",
    ["À jeun de 12 heures"],
    ["Dîner léger la veille", "Eau autorisée"],
    "Consigne",
    "L’absence de jeûne modifie surtout les triglycérides.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+À jeun de 12 heures", "Après un petit déjeuner gras", "À jeun de 3 heures", "Après un effort")))
C(Carte("v71-223-10", "223-05", "biologie", "Séparer les particules", "unique", 5,
    "Phénotype lipidique inhabituel malgré un premier bilan : quand séparer les lipoprotéines en laboratoire ?",
    ["Dyslipidémie complexe"],
    ["Demandée par un spécialiste", "Rarement utile"],
    "Situation",
    "Le lipidogramme n’a pas de place en routine.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Dyslipidémie complexe", "Hypercholestérolémie banale", "Suivi sous statine", "Dépistage à 20 ans")))
C(Carte("v71-223-11", "223-05", "signes", "Le tendon épaissi", "unique", 2,
    "Tendons d’Achille noueux à 30 ans, père mort d’un infarctus à 42 ans : quelle maladie ?",
    ["Hypercholestérolémie familiale"],
    ["Récepteur du LDL", "Dominant"],
    "Maladie",
    "Une personne sur 250 environ est porteuse.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Hypercholestérolémie familiale", "Hypertriglycéridémie familiale", "Diabète de type 2", "Hypothyroïdie")))
C(Carte("v71-223-12", "223-05", "biologie", "Trois tubes avant la statine", "unique", 3,
    "LDL à 2 g/L découvert à 50 ans : quels dosages sanguins avant de traiter ?",
    ["TSH, créatinine, glycémie"],
    ["Hypothyroïdie, néphrose, diabète", "Causes curables"],
    "Dosages",
    "On ajoute la protéinurie et le bilan hépatique.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+TSH, créatinine, glycémie", "CRP, ferritine, VS", "Calcium, phosphore, magnésium", "Cortisol, ACTH, rénine")))
C(Carte("v71-223-13", "223-05", "signes", "Un cercle dans l’œil", "unique", 3,
    "Cercle blanchâtre autour de la cornée à 35 ans : quel nom ?",
    ["Gérontoxon"],
    ["Arc cornéen", "Banal chez le vieillard"],
    "Nom",
    "Banal après 60 ans, il alerte avant 45.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Gérontoxon", "Xanthélasma", "Ptérygion", "Anneau de Kayser-Fleischer")))
C(Carte("v71-223-14", "223-05", "complications", "Un sérum comme du lait", "unique", 3,
    "Chylomicrons en excès, douleur en barre : quelle complication redouter ?",
    ["Pancréatite"],
    ["TG au-delà de 10 g/L", "Lipase"],
    "Complication",
    "Le risque grandit au-delà de 10 g/L.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Pancréatite", "Cholécystite lithiasique", "Perforation d’ulcère", "Infarctus mésentérique")))
C(Carte("v71-223-15", "223-01", "seuils", "Une fenêtre d’âge", "unique", 2,
    "SCORE2 chez un homme sain : dans quelle tranche d’âge l’utiliser ?",
    ["40 à 69 ans"],
    ["SCORE2-OP au-delà", "Prévention primaire"],
    "Âge",
    "Au-delà, on utilise SCORE2-OP.",
    ("ESC/EAS 2019 · Guidelines for the management of dyslipidaemias ; ESC 2021, SCORE2 (Eur Heart J)", "https://doi.org/10.1093/eurheartj/ehz455"), saisie=unique("+40 à 69 ans", "15 à 39 ans", "30 à 49 ans", "70 à 95 ans")))
C(Carte("v71-223-16", "223-01", "biologie", "Une soustraction lipidique", "unique", 3,
    "Calculer un SCORE2 : quelle donnée du bilan lipidique saisir ?",
    ["Cholestérol non-HDL"],
    ["Total moins HDL", "Valable sans être à jeun"],
    "Paramètre",
    "On soustrait le HDL du cholestérol total.",
    ("ESC/EAS 2019 · Guidelines for the management of dyslipidaemias ; ESC 2021, SCORE2 (Eur Heart J)", "https://doi.org/10.1093/eurheartj/ehz455"), saisie=unique("+Cholestérol non-HDL", "Triglycérides", "Lipoprotéine(a)", "Apolipoprotéine A1")))
C(Carte("v71-223-17", "223-01", "seuils", "Un seuil bas chez les jeunes", "unique", 3,
    "Homme de 45 ans, SCORE2 calculé : au-dessus de quelle valeur le classer à haut risque ?",
    ["2,5 %"],
    ["Seuil plus haut après 50 ans", "Très élevé à partir de 7,5 %"],
    "Seuil",
    "Le seuil passe à 5 % après 50 ans.",
    ("ESC/EAS 2019 · Guidelines for the management of dyslipidaemias ; ESC 2021, SCORE2 (Eur Heart J)", "https://doi.org/10.1093/eurheartj/ehz455"), saisie=unique("+2,5 %", "0,5 %", "7,5 %", "15 %")))
C(Carte("v71-223-18", "223-01", "sante-publique", "Pas besoin de calculatrice", "unique", 2,
    "LDL très élevé chez toute une fratrie, mutation du récepteur : quelle catégorie de risque ?",
    ["Au moins haut risque"],
    ["SCORE2 inapplicable", "Exposition depuis la naissance"],
    "Catégorie",
    "L’exposition au LDL commence à la naissance.",
    ("ESC/EAS 2019 · Guidelines for the management of dyslipidaemias ; ESC 2021, SCORE2 (Eur Heart J)", "https://doi.org/10.1093/eurheartj/ehz455"), saisie=unique("+Au moins haut risque", "Risque faible", "Risque modéré", "Risque à calculer par SCORE2")))
C(Carte("v71-223-19", "223-01", "sante-publique", "Morts et survivants comptés", "unique", 3,
    "SCORE2 à 6 % : qu’additionne exactement ce chiffre à dix ans ?",
    ["Événements fatals et non fatals"],
    ["Infarctus, AVC et décès", "Ancien SCORE limité aux décès"],
    "Issue",
    "L’ancien SCORE ne prédisait que les décès.",
    ("ESC/EAS 2019 · Guidelines for the management of dyslipidaemias ; ESC 2021, SCORE2 (Eur Heart J)", "https://doi.org/10.1093/eurheartj/ehz455"), saisie=unique("+Événements fatals et non fatals", "Décès seulement", "Hospitalisations pour HTA", "Cancers et infarctus")))
C(Carte("v71-223-20", "223-09", "seuils", "Quand le sérum est laiteux", "unique", 2,
    "Pancréatite aiguë : quel taux de triglycérides en fait une cause très probable ?",
    ["> 10 g/L"],
    ["Sérum lactescent", "Ni calcul ni alcool"],
    "Seuil",
    "Le sérum est alors lactescent.",
    ("ESC/EAS 2019 · Guidelines for the management of dyslipidaemias ; ESC 2021, SCORE2 (Eur Heart J)", "https://doi.org/10.1093/eurheartj/ehz455"), saisie=unique("+> 10 g/L", "> 1,5 g/L", "> 2 g/L", "> 3 g/L")))
C(Carte("v71-223-21", "223-09", "prises-en-charge", "Avant la première ordonnance", "unique", 1,
    "Avant de prescrire une statine en prévention primaire : que faut-il estimer ?",
    ["Niveau de risque cardiovasculaire"],
    ["Âge, tabac, pression artérielle", "SCORE2"],
    "Étape",
    "Le même LDL ne se traite pas de la même façon chez deux patients.",
    ("ESC/EAS 2019 · Guidelines for the management of dyslipidaemias ; ESC 2021, SCORE2 (Eur Heart J)", "https://doi.org/10.1093/eurheartj/ehz455"), saisie=unique("+Niveau de risque cardiovasculaire", "Taux de CPK de chacun", "Rapport HDL sur triglycérides", "Épaisseur des artères carotides")))
C(Carte("v71-223-22", "223-09", "medicaments", "Une angine sous simvastatine", "unique", 2,
    "Simvastatine : quel antibiotique fait craindre une rhabdomyolyse ?",
    ["Clarithromycine"],
    ["Inhibition du CYP3A4", "Douleurs musculaires, CPK"],
    "Interaction",
    "Il bloque la dégradation de la statine.",
    ("ESC/EAS 2019 · Guidelines for the management of dyslipidaemias ; ESC 2021, SCORE2 (Eur Heart J)", "https://doi.org/10.1093/eurheartj/ehz455"), saisie=unique("+Clarithromycine", "Amoxicilline", "Doxycycline", "Fosfomycine")))
C(Carte("v71-223-23", "223-09", "prises-en-charge", "Juger l’effet du comprimé", "unique", 1,
    "Statine débutée : quand refaire le bilan lipidique ?",
    ["8 à 12 semaines après"],
    ["Cible de LDL à vérifier", "Dose à ajuster"],
    "Délai",
    "Plus tôt, l’effet n’est pas stable.",
    ("ESC/EAS 2019 · Guidelines for the management of dyslipidaemias ; ESC 2021, SCORE2 (Eur Heart J)", "https://doi.org/10.1093/eurheartj/ehz455"), saisie=unique("+8 à 12 semaines après", "2 à 3 jours après", "6 à 9 mois après", "1 à 2 ans après")))
C(Carte("v71-223-24", "223-04", "prises-en-charge", "Une fois suffit", "unique", 2,
    "LDL, HDL et triglycérides dans les normes : que devient ce bilan les années suivantes ?",
    ["Refait seulement si changement de situation"],
    ["Poids stable", "Aucun facteur de risque nouveau"],
    "Suivi",
    "Un évènement cardiovasculaire ou une prise de poids changerait la donne.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Refait seulement si changement de situation", "Refait chaque trimestre", "Refait chaque année", "Refait tous les six mois")))
C(Carte("v71-223-25", "223-04", "seuils", "Le premier dosage de routine", "unique", 2,
    "Premier bilan lipidique sans facteur de risque : à quel âge selon le sexe ?",
    ["Homme 40 ans, femme 50 ans"],
    ["Protection hormonale", "Sans facteur de risque"],
    "Âges",
    "La ménopause supprime la protection hormonale.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Homme 40 ans, femme 50 ans", "Homme 25 ans, femme 25 ans", "Homme 60 ans, femme 55 ans", "Homme 70 ans, femme 75 ans")))
C(Carte("v71-223-26", "223-04", "biologie", "Rein malade, artères menacées", "unique", 2,
    "Débit de filtration à 40 mL/min : le patient relève-t-il d’un bilan lipidique ?",
    ["Oui, risque élevé"],
    ["Athérome accéléré", "Statine souvent indiquée"],
    "Intérêt",
    "La maladie rénale chronique classe d’emblée le patient dans une catégorie à traiter.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Oui, risque élevé", "Non, résultat ininterprétable", "Non, inutile après 60 ans", "Oui, mais en dialyse seulement")))
C(Carte("v71-223-27", "223-04", "prises-en-charge", "Une ordonnance de jeune femme", "unique", 2,
    "Quelle contraception demande un contrôle du cholestérol et de la glycémie ?",
    ["Contraception œstroprogestative"],
    ["Hausse possible des triglycérides", "Glycémie à jeun associée"],
    "Contraception",
    "L’éthinylestradiol modifie le métabolisme des lipides.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Contraception œstroprogestative", "Contraception par stérilet au cuivre", "Contraception par préservatif", "Contraception par diaphragme")))
C(Carte("v71-223-28", "223-04", "biologie", "Quatre lignes sur la feuille", "unique", 1,
    "Quels chiffres lit-on sur le compte rendu d’une EAL ?",
    ["CT, HDL, triglycérides, LDL calculé"],
    ["Prise de sang à jeun", "Valeurs en g/L"],
    "Paramètres",
    "L’apolipoprotéine B n’est demandée que dans des cas choisis.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+CT, HDL, triglycérides, LDL calculé", "Apo A1, apo E, Lp(a), CRP", "Glycémie, HbA1c, insuline, peptide C", "VLDL, chylomicrons, ferritine, urée")))
C(Carte("v71-223-29", "223-04", "seuils", "Le calcul qui déraille", "unique", 2,
    "Triglycérides très hauts : à partir de quel taux doser le LDL directement ?",
    ["4 g/L"],
    ["Formule de Friedewald inutilisable", "Sérum parfois lactescent"],
    "Seuil",
    "La formule estime le VLDL à partir des triglycérides.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+4 g/L", "1,5 g/L", "2 g/L", "10 g/L")))
C(Carte("v71-223-30", "223-10", "complications", "Un sérum laiteux", "unique", 1,
    "Triglycérides à 20 g/L et douleur épigastrique : que craindre ?",
    ["Pancréatite aiguë"],
    ["Lipase", "Seuil de danger : 10 g/L"],
    "Complication",
    "Régime sans graisse et sans alcool débutent le jour même.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Pancréatite aiguë", "Infarctus splénique", "Appendicite", "Cirrhose")))
C(Carte("v71-223-31", "223-10", "mecanismes", "Une usine dans le foie", "unique", 2,
    "Quelle part du cholestérol l’organisme fabrique-t-il lui-même ?",
    ["≈ 70 %"],
    ["HMG-CoA réductase", "Peu d’effet du régime seul"],
    "Part",
    "C’est cette synthèse que freinent les statines.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+≈ 70 %", "≈ 5 %", "≈ 20 %", "≈ 40 %")))
C(Carte("v71-223-32", "223-10", "sante-publique", "Deux œufs le dimanche", "unique", 1,
    "Réduire les œufs contre le cholestérol : quel résultat attendre ?",
    ["Effet mineur"],
    ["Graisses saturées bien plus importantes", "Synthèse par le foie"],
    "Résultat",
    "Charcuterie, beurre et fromage pèsent davantage.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Effet mineur", "Baisse de moitié du LDL", "Hausse du LDL", "Guérison")))
C(Carte("v71-223-33", "223-02", "mecanismes", "Quand le sérum devient laiteux", "unique", 2,
    "Dyslipidémies : au-dessus de quel taux de triglycérides craindre une pancréatite ?",
    ["> 10 g/L"],
    ["Sérum lactescent", "Douleur transfixiante"],
    "Seuil",
    "On traite alors la triglycéridémie avant le LDL.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+> 10 g/L", "> 2 g/L", "> 1,5 g/L", "> 100 g/L")))
C(Carte("v71-223-34", "223-02", "biologie", "Une seule ligne en rouge", "unique", 2,
    "Dyslipidémie de type IV : quelle est l’anomalie ?",
    ["Une hausse isolée des triglycérides"],
    ["VLDL", "Alcool, surpoids"],
    "Anomalie",
    "Le type IIa touche le LDL seul, le type IIb les deux.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Une hausse isolée des triglycérides", "Une hausse isolée du LDL", "Une baisse isolée du LDL", "Une hausse isolée du HDL")))
C(Carte("v71-223-35", "223-02", "mecanismes", "Le monter ne sert à rien", "unique", 3,
    "Dyslipidémies : quelle est la place d’un HDL bas ?",
    ["Un marqueur de risque"],
    ["Essais négatifs", "Activité physique"],
    "Place",
    "Aucun médicament qui l’élève n’a réduit les événements.",
    ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr"), saisie=unique("+Un marqueur de risque", "Une cible thérapeutique", "Une contre-indication aux statines", "Un critère de diagnostic d’AVC")))
C(Carte("v71-223-36", "223-07", "etiologies", "Une cause à écarter d’abord", "unique", 7,
    "TSH dosée avant une statine : quelle cause de dyslipidémie cherche-t-on ?",
    ["Hypothyroïdie"],
    ["Myalgies sous statine", "Cause réversible"],
    "Cause",
    "La traiter peut suffire à normaliser le LDL.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 223 Dyslipidémies", "https://www.sfendocrino.org"), saisie=unique("+Hypothyroïdie", "Hyperparathyroïdie", "Insuffisance surrénale", "Acromégalie")))
