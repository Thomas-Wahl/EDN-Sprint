"""Item 258 · Élévation de la créatininémie."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CUEN = ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr")
HAS = ("HAS 2011-2023 · Évaluation du débit de filtration glomérulaire et maladie rénale chronique ; KDIGO 2012 et 2024", "https://www.has-sante.fr")
KDIGO = ("KDIGO 2012 · Clinical practice guideline for acute kidney injury", "https://kdigo.org")

LOT = Lot(items=[258], theme={258: "nephro"}, icone={258: "kidney"}, etiquette={258: "Élévation de la créatininémie"})
C = LOT.cartes.append

C(Carte("crea-interpretation", "258-01", "biologie", "Interprétation de la créatininémie", "truefalse", 1,
    "Interprétation de la créatininémie : vrai ou faux ?",
    ["Dépend de la masse musculaire, relation non linéaire avec le DFG"],
    ["Masse musculaire", "Hyperbolique"],
    "Interprétation",
    "La créatinine est produite par les muscles à débit à peu près constant, filtrée par le glomérule et un peu sécrétée par le tubule. Sa concentration dépend de la masse musculaire (âge, sexe, poids, amputation), des apports en viande et de certains médicaments qui bloquent sa sécrétion tubulaire (triméthoprime, cimétidine) sans baisse réelle du DFG. La relation entre créatininémie et DFG est hyperbolique : le DFG peut chuter de moitié avant que la créatininémie ne sorte des valeurs usuelles, surtout chez le sujet âgé ou dénutri. On l’interprète donc via une estimation du DFG et par comparaison aux valeurs antérieures.",
    CUEN, saisie=vrai_faux("V La créatininémie dépend de la masse musculaire | La créatininémie est indépendante de la masse musculaire", "V Le DFG peut baisser de moitié avec une créatininémie encore normale | Une baisse du DFG élève immédiatement la créatininémie hors norme", "V Le triméthoprime peut élever la créatininémie sans atteinte rénale | Le triméthoprime ne modifie pas la créatininémie", "F La créatininémie est proportionnelle au DFG | La créatininémie varie de façon inverse et non linéaire avec le DFG", "F Une créatininémie normale chez une femme âgée et maigre garantit un DFG normal | Une créatininémie normale chez une femme âgée et maigre peut masquer un DFG bas")))
C(Carte("crea-dfg", "258-02", "scores", "Estimation du DFG", "single", 1,
    "Quelle équation est recommandée pour estimer le DFG de l’adulte ?",
    ["CKD-EPI"],
    ["mL/min/1,73 m²", "Schwartz chez l’enfant"],
    "Formules d’estimation du DFG",
    "L’équation CKD-EPI (créatinine dosée par méthode enzymatique) est recommandée pour estimer le DFG de l’adulte, exprimé en mL/min/1,73 m² ; la version 2021 ne comporte plus de coefficient ethnique. L’équation MDRD est moins précise pour les DFG élevés. Chez l’enfant, on utilise l’équation de Schwartz (taille et créatinine). Ces estimations ne sont valides qu’en état stable : elles sont inutilisables en insuffisance rénale aiguë.",
    HAS, saisie=unique("+CKD-EPI", "Cockcroft-Gault", "Schwartz", "Clairance de l’urée")))
C(Carte("crea-clairance", "258-03", "scores", "Clairance de la créatinine", "match", 2,
    "Associe chaque méthode à sa caractéristique.",
    ["Cockcroft : clairance en mL/min selon le poids ; CKD-EPI : DFG indexé ; urines de 24 h : clairance mesurée"],
    ["Poids", "U × V / P"],
    "Clairance de la créatinine",
    "La formule de Cockcroft et Gault estime la clairance de la créatinine en mL/min (non indexée) à partir de l’âge, du poids, du sexe et de la créatininémie ; elle reste utilisée pour adapter certains médicaments mais elle est imprécise chez l’obèse, le sujet âgé et le dénutri. La clairance mesurée sur les urines de 24 heures (U × V / P) dépend de la qualité du recueil. Le DFG de référence se mesure par la clairance d’un traceur exogène (iohexol, inuline, EDTA marqué).",
    CUEN, saisie=appariement(("Cockcroft et Gault", "Clairance estimée selon le poids"), ("CKD-EPI", "DFG estimé indexé à 1,73 m²"), ("Urines des 24 heures", "Clairance mesurée U × V / P"), ("Iohexol", "DFG mesuré de référence"))))
C(Carte("crea-quand", "258-04", "biologie", "Quand doser la créatininémie", "multi", 1,
    "Dans quelles circonstances faut-il doser la créatininémie ?",
    ["HTA, diabète, âge > 60 ans, médicaments néphrotoxiques, produits de contraste, situations aiguës"],
    ["Population à risque", "Médicaments"],
    "Circonstances de dosage",
    "Dépistage annuel dans les populations à risque de maladie rénale chronique : HTA, diabète, âge supérieur à 60 ans, maladie cardiovasculaire, obésité, antécédents familiaux de maladie rénale, uropathie, maladies systémiques, infections chroniques (VIH, VHC), exposition à des néphrotoxiques (lithium, AINS au long cours). Dosage aussi avant et pendant un traitement à élimination rénale ou agissant sur le rein (IEC, ARA2, diurétiques, metformine, aminosides), avant une injection de produit de contraste iodé, et dans toute situation aiguë (déshydratation, sepsis, chirurgie, état de choc).",
    HAS, saisie=multiple("+Patient hypertendu", "+Patient diabétique", "+Avant un scanner injecté chez un patient à risque", "+Traitement par lithium", "+Introduction d’un IEC", "Simple céphalée de tension")))
C(Carte("crea-irc", "258-05", "signes", "Arguments en faveur d’une insuffisance rénale chronique", "multi", 1,
    "Quels arguments plaident pour une insuffisance rénale chronique ?",
    ["Créatinine élevée depuis plus de 3 mois, anémie arégénérative, hypocalcémie, petits reins"],
    ["3 mois", "Petits reins"],
    "IRC",
    "Arguments pour la chronicité : créatininémie déjà élevée depuis plus de 3 mois (dosages antérieurs), antécédents de maladie rénale, anémie normochrome normocytaire arégénérative, hypocalcémie et hyperphosphatémie avec élévation de la PTH, reins de petite taille à l’échographie (moins de 10 cm) et mal différenciés. Les reins restent de taille normale ou augmentée dans le diabète, l’amylose, la polykystose et la néphropathie du VIH. Aucun argument n’est absolu : une insuffisance aiguë peut se greffer sur une chronique.",
    CUEN, saisie=multiple("+Créatininémie élevée il y a 6 mois", "+Anémie arégénérative", "+Reins de 8 cm à l’échographie", "+Hypocalcémie", "Reins de 13 cm sans diabète ni polykystose", "Anurie brutale avec créatininémie antérieure normale")))
C(Carte("crea-ira", "258-06", "seuils", "Définition de l’insuffisance rénale aiguë", "multi", 1,
    "Quels critères KDIGO définissent une insuffisance rénale aiguë ?",
    ["Hausse ≥ 26,5 µmol/L en 48 h, ×1,5 en 7 jours, ou diurèse < 0,5 mL/kg/h pendant 6 h"],
    ["48 heures", "Débit urinaire"],
    "IRA",
    "L’insuffisance rénale aiguë (KDIGO) se définit par une augmentation de la créatininémie d’au moins 26,5 µmol/L en 48 heures, ou d’au moins 1,5 fois la valeur de base dans les 7 derniers jours, ou une diurèse inférieure à 0,5 mL/kg/h pendant 6 heures. Arguments cliniques : créatininémie antérieure normale, élévation rapide, reins de taille normale, contexte aigu (déshydratation, sepsis, médicament, obstacle), absence d’anémie et d’hypocalcémie chronique.",
    KDIGO, saisie=multiple("+Hausse de 30 µmol/L en 48 heures", "+Créatininémie multipliée par 1,5 en 5 jours", "+Diurèse de 0,3 mL/kg/h pendant 8 heures", "+Créatininémie antérieure normale", "Anémie arégénérative ancienne", "Taille rénale réduite à l’échographie")))
C(Carte("crea-obstacle", "258-07", "etiologies", "Arguments pour un obstacle", "multi", 1,
    "Quels éléments orientent vers une insuffisance rénale obstructive ?",
    ["Anurie brutale, globe vésical, colique néphrétique, antécédent prostatique ou pelvien"],
    ["Absence d’urines", "Vessie"],
    "Obstacle",
    "Une origine obstructive est évoquée devant une anurie brutale et complète (ou une alternance anurie-polyurie), un globe vésical, une colique néphrétique, une hématurie, des antécédents d’adénome ou de cancer de la prostate, de cancer pelvien (col, rectum, vessie) ou de radiothérapie pelvienne, un rein unique, une lithiase connue, ou un toucher rectal anormal. Toute insuffisance rénale impose d’éliminer un obstacle.",
    CUEN, saisie=multiple("+Anurie brutale complète", "+Globe vésical", "+Antécédent de cancer du col irradié", "+Hypertrophie prostatique au toucher rectal", "Œdèmes et protéinurie à 6 g/j", "Hématurie macroscopique avec HTA sévère")))
C(Carte("crea-obstacle-ex", "258-08", "imagerie", "Examens devant une IR obstructive", "single", 2,
    "Insuffisance rénale suspecte d’obstacle : premier examen ?",
    ["Échographie rénale et vésicale"],
    ["Dilatation", "Sondage"],
    "Examens",
    "L’échographie rénale et vésicale est l’examen de première intention : dilatation des cavités pyélocalicielles, globe vésical, taille des reins, cause éventuelle (calcul, tumeur). Un sondage urinaire (ou bladder scan) confirme et traite une rétention. Le scanner sans injection précise l’obstacle (calcul, tumeur, fibrose rétropéritonéale). Une dilatation peut manquer au tout début ou en cas d’engainement tumoral ou de fibrose.",
    CUEN, saisie=unique("+Échographie rénale", "Uroscanner injecté en urgence", "Biopsie rénale", "Scintigraphie rénale")))
C(Carte("crea-fonctionnelle", "258-09", "biologie", "Arguments pour une IR fonctionnelle", "sort", 1,
    "Index urinaire en faveur d’une IR fonctionnelle ou d’une nécrose tubulaire aiguë ?",
    ["Fonctionnelle : Na urinaire < 20, FENa < 1 % ; NTA : FENa > 2 %"],
    ["FENa", "Urée U/P"],
    "IR fonctionnelle",
    "L’insuffisance rénale fonctionnelle (prérénale) traduit une hypoperfusion rénale avec tubules intacts qui réabsorbent avidement le sodium : contexte d’hypovolémie (déshydratation, hémorragie), de bas débit (insuffisance cardiaque), de cirrhose, de sepsis, ou de médicaments (IEC, ARA2, AINS, diurétiques). Index : natriurèse inférieure à 20 mmol/L, fraction d’excrétion du sodium inférieure à 1 %, rapport urée urinaire sur urée plasmatique supérieur à 10, urines concentrées, urée plasmatique proportionnellement plus élevée que la créatinine, sédiment normal. Les index sont ininterprétables sous diurétiques. Nécrose tubulaire aiguë : FENa supérieure à 2 %, urée U/P inférieure à 10.",
    CUEN, saisie=tri("IR fonctionnelle", "Nécrose tubulaire aiguë", a=["Natriurèse à 10 mmol/L", "FENa à 0,5 %", "Urée U/P à 20"], b=["FENa à 4 %", "Urée U/P à 4", "Natriurèse à 60 mmol/L sans diurétique"])))
C(Carte("crea-fonctionnelle-ex", "258-10", "biologie", "Examens devant une IR présumée fonctionnelle", "multi", 2,
    "Quels examens devant une insuffisance rénale présumée fonctionnelle ?",
    ["Ionogramme sanguin et urinaire, urée et créatinine urinaires, protidémie, hématocrite"],
    ["Natriurèse", "Hémoconcentration"],
    "Examens",
    "On réalise un ionogramme sanguin (natrémie, kaliémie, bicarbonates), urée et créatinine plasmatiques, protidémie et hématocrite (hémoconcentration), un ionogramme urinaire sur échantillon avec urée et créatinine urinaires pour calculer les index (natriurèse, FENa, U/P urée), une bandelette urinaire, et on évalue la volémie cliniquement (et par échographie cardiaque si besoin). La correction rapide de la créatininémie après remplissage confirme le diagnostic a posteriori.",
    CUEN, saisie=multiple("+Ionogramme urinaire", "+Urée et créatinine urinaires", "+Protidémie et hématocrite", "+Bandelette urinaire", "Biopsie rénale en première intention", "Artériographie rénale")))
C(Carte("crea-parenchyme", "258-11", "etiologies", "Arguments pour une atteinte parenchymateuse", "match", 1,
    "Associe chaque tableau à l’atteinte parenchymateuse évoquée.",
    ["Protéinurie et hématurie : glomérulaire ; leucocyturie aseptique : interstitielle ; schizocytes : vasculaire"],
    ["Glomérulaire", "Interstitielle"],
    "Atteinte parenchymateuse",
    "Nécrose tubulaire aiguë : contexte ischémique (choc) ou toxique (aminosides, produit de contraste, rhabdomyolyse), FENa élevée, sédiment pauvre. Atteinte glomérulaire : protéinurie abondante (souvent > 1 g/j, à albumine), hématurie avec cylindres hématiques, HTA, œdèmes. Atteinte interstitielle : leucocyturie aseptique, protéinurie de faible débit (< 1 g/j, tubulaire), contexte médicamenteux (fièvre, éruption, éosinophilie) ou infectieux. Atteinte vasculaire : HTA sévère, microangiopathie thrombotique (anémie hémolytique à schizocytes, thrombopénie), emboles de cholestérol.",
    CUEN, saisie=appariement(("Protéinurie de 4 g/j avec hématurie et HTA", "Atteinte glomérulaire"), ("Leucocyturie aseptique sous AINS avec éosinophilie", "Atteinte interstitielle"), ("Schizocytes et thrombopénie", "Atteinte vasculaire"), ("Choc septique prolongé avec FENa élevée", "Nécrose tubulaire aiguë"))))
C(Carte("crea-parenchyme-ex", "258-12", "biologie", "Examens devant une IR parenchymateuse", "multi", 2,
    "Quels examens devant une insuffisance rénale présumée parenchymateuse ?",
    ["Protéinurie et sédiment, immunologie, schizocytes, CPK, biopsie rénale si besoin"],
    ["Analyse urinaire", "Histologie"],
    "Examens",
    "Bandelette et dosage de la protéinurie (rapport protéinurie sur créatininurie), électrophorèse des protéines urinaires (albumine ou protéinurie tubulaire), cytologie urinaire quantitative (hématurie, leucocyturie, cylindres), bilan immunologique orienté (AAN, ANCA, anti-MBG, complément, cryoglobulinémie, sérologies VHB, VHC, VIH), NFS avec schizocytes et haptoglobine, CPK, électrophorèse des protéines plasmatiques et chaînes légères. La ponction biopsie rénale est discutée si la cause reste indéterminée ou en cas de glomérulonéphrite rapidement progressive.",
    CUEN, saisie=multiple("+Rapport protéinurie sur créatininurie", "+Cytologie urinaire quantitative", "+Recherche d’ANCA", "+Recherche de schizocytes", "+Biopsie rénale selon le contexte", "Échographie cardiaque transœsophagienne")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "crea-interpretation": "edn-258-muscle",
    "crea-dfg": "edn-258-ckd-epi",
    "crea-clairance": "edn-258-cockcroft",
    "crea-quand": "edn-258-depistage",
    "crea-irc": "edn-258-taille",
    "crea-ira": "edn-258-comparaison",
    "crea-obstacle": "edn-258-globe",
    "crea-obstacle-ex": "edn-258-echo",
    "crea-fonctionnelle": "edn-258-hypovolemie",
    "crea-fonctionnelle-ex": "edn-258-sodium",
    "crea-parenchyme": "edn-258-parenchyme",
    "crea-parenchyme-ex": "edn-258-sediment"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("crea-w-quand", "258-04", "biologie", "Circonstances du dosage de la créatinine", "single", 6,
    "Avant un scanner injecté chez un diabétique : dosage recommandé ?",
    ["Créatininémie avec DFG"],
    ["Produit de contraste", "Néphrotoxicité", "Prévention"],
    "Situation à risque",
    "Doser la créatininémie : diabète, HTA, maladie cardiovasculaire, âge > 60 ans, avant médicament néphrotoxique ou à élimination rénale, avant produit de contraste iodé, maladie systémique, antécédents familiaux.",
    HAS, saisie=unique("+Créatininémie avec DFG", "Troponine", "TSH", "Bilan lipidique complet à jeun")))
C(Carte("crea-w-interp", "258-01", "biologie", "Interprétation de la créatininémie", "single", 6,
    "Créatininémie normale chez une femme âgée et maigre : interprétation ?",
    ["DFG possiblement abaissé"],
    ["Masse musculaire", "Production", "Estimation"],
    "Limite du dosage",
    "La créatininémie dépend de la masse musculaire : une valeur normale peut masquer une baisse du DFG chez le sujet âgé, maigre ou dénutri ; toujours estimer le DFG.",
    CUEN, saisie=unique("+DFG possiblement abaissé", "Fonction rénale normale", "Hyperfiltration", "Insuffisance rénale aiguë")))
C(Carte("crea-w-ckd", "258-02", "scores", "Formules du DFG", "single", 6,
    "Adaptation de posologie d’un médicament selon la fonction rénale : formule historiquement utilisée ?",
    ["Cockcroft-Gault"],
    ["Poids", "Clairance", "AMM"],
    "Médicaments",
    "CKD-EPI : estimation recommandée du DFG pour le diagnostic et le stade de MRC. Cockcroft-Gault : clairance utilisée dans de nombreux RCP pour adapter les doses (intègre le poids).",
    HAS, saisie=unique("+Cockcroft-Gault", "Friedewald", "Henderson-Hasselbalch", "Fick")))
C(Carte("crea-w-irc", "258-05", "imagerie", "Arguments pour une IRC", "single", 6,
    "Argument échographique en faveur d’une insuffisance rénale chronique ?",
    ["Reins de petite taille"],
    ["< 10 cm", "Atrophie", "Bilatéral"],
    "Morphologie",
    "Arguments d’IRC : créatinine antérieure élevée, reins de petite taille (< 10 cm), anémie normocytaire arégénérative, hypocalcémie ; exceptions : diabète, amylose, polykystose (reins de taille normale ou gros).",
    CUEN, saisie=unique("+Reins de petite taille", "Reins de grande taille", "Dilatation pyélocalicielle", "Lithiase urétérale")))
C(Carte("crea-w-ira", "258-06", "biologie", "Arguments pour une IRA", "single", 6,
    "Insuffisance rénale aiguë (KDIGO) : critère de créatininémie ?",
    ["Hausse ≥ 26,5 µmol/L en 48 h"],
    ["Cinétique", "Diurèse", "Base"],
    "Critère",
    "IRA (KDIGO) : hausse de créatininémie ≥ 26,5 µmol/L en 48 h, ou ≥ 1,5 fois la valeur de base en 7 jours, ou diurèse < 0,5 mL/kg/h pendant 6 h.",
    KDIGO, saisie=unique("+Hausse ≥ 26,5 µmol/L en 48 h", "Créatinine > 100 µmol/L", "DFG < 90 mL/min", "Protéinurie > 0,5 g/24 h persistante")))
C(Carte("crea-w-obst", "258-07", "imagerie", "IR obstructive", "single", 6,
    "Argument échographique d’insuffisance rénale obstructive ?",
    ["Dilatation des cavités pyélocalicielles"],
    ["Hydronéphrose", "Obstacle", "Globe"],
    "Signe d’obstacle",
    "IR obstructive : anurie brutale, globe vésical, contexte (prostate, lithiase, cancer pelvien), dilatation des cavités pyélocalicielles à l’échographie (parfois absente si obstacle très récent).",
    CUEN, saisie=unique("+Dilatation des cavités pyélocalicielles", "Reins de petite taille", "Kystes corticaux", "Hyperéchogénicité corticale diffuse bilatérale")))
C(Carte("crea-w-fonc", "258-09", "biologie", "IR fonctionnelle", "single", 6,
    "Insuffisance rénale fonctionnelle : natriurèse ?",
    ["< 20 mmol/L"],
    ["Réabsorption", "Hypovolémie", "Urines concentrées"],
    "Index urinaire",
    "IR fonctionnelle : natriurèse < 20 mmol/L, FeNa < 1 %, urée/créatinine urinaire > 10, U/P osmolalité > 2, urée plasmatique élevée par rapport à la créatinine (sauf diurétiques).",
    CUEN, saisie=unique("+< 20 mmol/L", "> 40 mmol/L", "> 100 mmol/L", "> 200 mmol/L")))
C(Carte("crea-w-parench", "258-11", "biologie", "IR parenchymateuse", "single", 6,
    "IRA avec protéinurie abondante et hématurie : atteinte évoquée ?",
    ["Glomérulaire"],
    ["Néphropathie", "Cylindres", "Biopsie"],
    "Compartiment",
    "IRA parenchymateuse : tubulaire (NTA : contexte de choc, toxiques), interstitielle (leucocyturie, médicaments), glomérulaire (protéinurie, hématurie, HTA, œdèmes), vasculaire (MAT, emboles de cholestérol).",
    CUEN, saisie=unique("+Glomérulaire", "Tubulaire", "Interstitielle", "Prérénale fonctionnelle")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("crea-s-q1", "258-04", "biologie", "Dépistage annuel", "single", 5,
    "Diabétique de type 2 : fréquence du dosage de la créatininémie ?",
    ["Au moins annuelle"],
    ["Dépistage", "DFG", "Albuminurie"],
    "Fréquence",
    "Créatininémie avec DFG : dépistage annuel dans les populations à risque de maladie rénale chronique (diabète, HTA, âge > 60 ans, maladie cardiovasculaire, antécédents familiaux de maladie rénale), avant et pendant un traitement à élimination rénale ou néphrotoxique (AINS au long cours, lithium), avant une injection de produit de contraste.",
    HAS, saisie=unique("+Au moins annuelle", "À 5 ans d’intervalle", "Seulement si œdèmes", "Seulement à l’hospitalisation")))
C(Carte("crea-s-q2", "258-04", "biologie", "Médicaments", "single", 5,
    "Patient sous lithium : dosage biologique régulier indispensable pour le rein ?",
    ["Créatininémie avec DFG"],
    ["Néphrotoxicité", "Élimination", "Surveillance"],
    "Circonstance",
    "Le lithium, à élimination rénale et néphrotoxique, impose une surveillance régulière de la créatininémie (DFG), de la lithiémie et de la TSH.",
    HAS, saisie=unique("+Créatininémie avec DFG", "Bilirubine totale et conjuguée", "Lipase", "Troponine")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("crea-q-irc1", "258-05", "biologie", "Hypocalcémie chronique", "multi", 5,
    "Arguments biologiques de chronicité d’une insuffisance rénale ?",
    ["Anémie arégénérative", "Hypocalcémie", "Créatinine ancienne élevée"],
    ["Durée", "Retentissement", "Antériorité"],
    "Chronicité",
    "Arguments pour la chronicité : créatinine élevée depuis plus de 3 mois, antécédents de maladie rénale, reins de petite taille à l’échographie, anémie normocytaire arégénérative, hypocalcémie ; exceptions : polykystose, diabète, amylose (reins de taille normale ou augmentée) ; une insuffisance aiguë peut se greffer sur une chronique.",
    KDIGO, saisie=multiple("+Anémie arégénérative", "+Hypocalcémie", "+Créatinine ancienne élevée", "Hyperkaliémie isolée", "Protéinurie isolée")))
C(Carte("crea-q-irc2", "258-05", "imagerie", "Gros reins et IRC", "single", 6,
    "IRC avec reins de taille normale ou augmentée : cause à évoquer ?",
    ["Polykystose rénale"],
    ["Kystes", "Exception", "Taille"],
    "Exception",
    "Les reins restent de taille normale ou augmentée au cours de l’IRC dans la polykystose, le diabète et l’amylose.",
    CUEN, saisie=unique("+Polykystose rénale", "Néphroangiosclérose", "Pyélonéphrite chronique", "Néphropathie à IgA")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("crea-j-dfg1", "258-02", "scores", "CKD-EPI 2021", "truefalse", 5,
    "Estimation du DFG : vrai ou faux ?",
    ["CKD-EPI sans coefficient ethnique"],
    ["Créatininémie", "Âge, sexe"],
    "Formule",
    "CKD-EPI (créatininémie, âge, sexe) est l’équation recommandée chez l’adulte ; la version 2021 n’a plus de coefficient ethnique. Cockcroft-Gault (poids) reste citée dans de nombreux RCP pour adapter les doses. Chez l’enfant : formule de Schwartz.",
    KDIGO, saisie=vrai_faux("V Cockcroft-Gault intègre le poids | Cockcroft-Gault ignore le poids",
                          "V Chez l’enfant, on utilise la formule de Schwartz | Chez l’enfant, on utilise la formule de Cockcroft-Gault",
                          "F La version 2021 garde un coefficient ethnique | La version 2021 n’a plus de coefficient ethnique")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("crea-f-int1", "258-01", "medicaments", "Créatinine : sécrétion tubulaire", "single", 6,
    "Hausse modérée de la créatininémie sans baisse du DFG réel : médicament possible ?",
    ["Triméthoprime"],
    ["Sécrétion", "Tubule"],
    "Interprétation",
    "La créatinine est produite par les muscles à débit à peu près constant, filtrée et en partie sécrétée par le tubule ; le DFG peut chuter de moitié avant qu’elle ne sorte des valeurs usuelles ; certains médicaments qui bloquent sa sécrétion tubulaire (triméthoprime, cimétidine) l’élèvent sans baisse du DFG.",
    CUEN, saisie=unique("+Triméthoprime", "Paracétamol", "Amoxicilline", "Oméprazole")))
C(Carte("crea-f-par1", "258-11", "biologie", "IRA : microangiopathie", "single", 6,
    "IRA avec anémie hémolytique à schizocytes et thrombopénie : atteinte ?",
    ["Microangiopathie thrombotique"],
    ["Hémolyse", "Vaisseaux"],
    "Atteinte vasculaire",
    "Arguments d’atteinte parenchymateuse : glomérulaire (protéinurie abondante, hématurie avec cylindres hématiques), interstitielle (leucocyturie aseptique, protéinurie de faible débit), vasculaire (HTA sévère, microangiopathie thrombotique avec anémie hémolytique à schizocytes), tubulaire (contexte de choc ou toxique).",
    CUEN, saisie=unique("+Microangiopathie thrombotique", "Néphrite interstitielle aiguë", "Nécrose tubulaire aiguë", "Insuffisance rénale fonctionnelle")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("crea-e-obs1", "258-07", "prises-en-charge", "Insuffisance rénale : obstacle", "single", 3,
    "Toute insuffisance rénale : diagnostic à éliminer d’abord ?",
    ["Obstacle"],
    ["Échographie", "Dilatation", "Globe"],
    "Diagnostic",
    "Toute insuffisance rénale impose d’éliminer un obstacle (échographie) ; la dilatation peut être absente si l’obstacle est très récent ; anurie brutale ou alternance anurie-polyurie évocatrices.",
    CUEN, saisie=unique("+Obstacle", "Glomérulonéphrite", "Néphropathie diabétique", "Polykystose")))
C(Carte("crea-e-obs2", "258-07", "imagerie", "Obstacle sans dilatation", "single", 6,
    "Anurie obstructive très récente, échographie sans dilatation : interprétation ?",
    ["Obstacle non éliminé"],
    ["Faux négatif", "Délai", "Répéter"],
    "Interprétation",
    "La dilatation des cavités pyélocalicielles peut être absente si l’obstacle est très récent (ou rétropéritonéal engainant) : répéter l’imagerie si suspicion forte.",
    CUEN, saisie=unique("+Obstacle non éliminé", "Obstacle exclu", "Cause glomérulaire certaine", "Nécrose tubulaire certaine")))
C(Carte("crea-e-fena1", "258-09", "seuils", "FENa : IR fonctionnelle", "single", 4,
    "Insuffisance rénale fonctionnelle : fraction d’excrétion du sodium ?",
    ["< 1 %"],
    ["Hypoperfusion", "Réabsorption", "Tubules"],
    "Seuil",
    "Insuffisance rénale fonctionnelle : hypoperfusion rénale avec tubules intacts qui réabsorbent avidement le sodium : natriurèse < 20 mmol/L, FENa < 1 %, urée plasmatique proportionnellement plus élevée que la créatinine.",
    CUEN, saisie=unique("+< 1 %", "> 3 %", "> 10 %", "Entre 5 et 8 %")))
C(Carte("crea-e-uree1", "258-09", "biologie", "Rapport urée/créatinine", "single", 5,
    "Insuffisance rénale fonctionnelle : rapport urée/créatinine plasmatiques ?",
    ["Élevé"],
    ["Réabsorption", "Hypovolémie", "Plasma"],
    "Rapport",
    "Dans l’IR fonctionnelle, l’urée est réabsorbée avec l’eau : l’urée plasmatique est proportionnellement plus élevée que la créatinine.",
    CUEN, saisie=unique("+Élevé", "Bas", "Normal", "Indéterminable")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("crea-r-for1", "258-03", "biologie", "Estimer la fonction rénale", "match", 5,
    "Associer méthode et caractéristique",
    ["Associer"],
    ["Formule", "Traceur"],
    "DFG",
    "CKD-EPI : référence pour estimer le DFG ; Cockcroft-Gault : reste utilisée pour adapter certains médicaments, imprécise chez l’obèse et le sujet âgé ; clairance urinaire de la créatinine : dépend de la qualité du recueil des urines de 24 h ; mesure de référence du DFG : clairance d’un traceur exogène (iohexol, EDTA marqué).",
    KDIGO, saisie=appariement(("CKD-EPI", "Estimation de référence"), ("Cockcroft-Gault", "Adaptation des médicaments"), ("Clairance urinaire", "Qualité du recueil"), ("Iohexol", "Mesure de référence"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("crea-t-obs1", "258-08", "imagerie", "Insuffisance rénale obstructive", "truefalse", 4,
    "Obstacle urinaire et insuffisance rénale : vrai ou faux ?",
    ["Évaluer"],
    ["Échographie", "Sondage"],
    "Examens",
    "Échographie rénale et vésicale en première intention : dilatation des cavités pyélocalicielles, taille des reins, globe vésical, cause éventuelle ; une dilatation peut manquer au tout début ou en cas de déshydratation. Le scanner sans injection précise l’obstacle. Un sondage urinaire est à la fois diagnostique et thérapeutique si rétention.",
    CUEN, saisie=vrai_faux("V Dilatation absente au tout début possible | Dilatation présente dès la première heure", "V Scanner sans injection | Scanner injecté de première intention", "V Sondage diagnostique et thérapeutique | Sondage contre-indiqué")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("crea-o-fon2", "258-10", "biologie", "Confirmation d’une IRA fonctionnelle", "unique", 3,
    "IRA fonctionnelle : ce qui confirme le diagnostic ?",
    ["Correction rapide après remplissage"],
    ["A posteriori", "Volémie"],
    "Confirmation",
    "Le diagnostic d’IRA fonctionnelle est confirmé a posteriori par la normalisation rapide (24-72 h) de la créatininémie après correction de l’hypovolémie ; sinon, évoquer une nécrose tubulaire aiguë.",
    CUEN, saisie=unique("+Correction rapide après remplissage", "Protéinurie abondante", "Hématurie macroscopique", "Biopsie rénale sans lésion tubulaire visible")))
C(Carte("crea-o-par1", "258-12", "biologie", "IRA parenchymateuse : bilan", "multiple", 4,
    "IRA présumée parenchymateuse : examens ?",
    ["Bandelette urinaire", "Albuminurie", "Chaînes légères libres", "Bilan immunologique orienté"],
    ["Glomérulonéphrite", "Myélome"],
    "Biologie",
    "Bandelette (hématurie, protéinurie, leucocyturie), protéinurie et albuminurie sur échantillon, sédiment, électrophorèse et chaînes légères libres (myélome), bilan immunologique orienté (ANCA, anti-MBG, complément, AAN) en urgence en cas de glomérulonéphrite rapidement progressive. La ponction biopsie rénale est discutée si la cause reste indéterminée.",
    KDIGO, saisie=multiple("+Bandelette urinaire", "+Albuminurie", "+Chaînes légères libres", "+Bilan immunologique orienté", "Natriurèse effondrée isolée", "Scintigraphie osseuse")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("crea-p-dos1", "258-04", "biologie", "Quand doser la créatinine", "multiple", 3,
    "Dépistage annuel de la maladie rénale chronique : populations concernées ?",
    ["Diabète", "Hypertension artérielle", "Maladie cardiovasculaire", "AINS au long cours"],
    ["Rein", "Dépistage"],
    "Indications",
    "Dépistage annuel (créatinine, DFG estimé, albuminurie) dans les populations à risque : diabète, HTA, maladie cardiovasculaire, obésité, antécédents familiaux de maladie rénale, maladies systémiques, AINS ou autres néphrotoxiques au long cours ; dosage aussi pendant un traitement à élimination rénale.",
    HAS, saisie=multiple("+Diabète", "+Hypertension artérielle", "+Maladie cardiovasculaire", "+AINS au long cours", "Myopie", "Lombalgie commune")))
C(Carte("crea-p-dos2", "258-04", "biologie", "Créatinine et médicaments", "unique", 3,
    "Médicament à élimination rénale : pourquoi doser la créatinine ?",
    ["Adapter la posologie au DFG"],
    ["Rein", "Pharmacologie"],
    "Indications",
    "Pendant un traitement à élimination rénale (metformine, AOD, aminosides, lithium), la créatinine (DFG estimé) permet d’adapter la posologie et d’éviter l’accumulation toxique.",
    HAS, saisie=unique("+Adapter la posologie au DFG", "Évaluer la fonction hépatique", "Dépister un diabète", "Mesurer la masse grasse")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("crea-n2-ira1", "258-06", "signes", "IRA ou maladie rénale chronique", "multiple", 3,
    "Arguments en faveur d’une insuffisance rénale aiguë ?",
    ["Créatinine de base normale", "Reins de taille normale", "Absence d’anémie", "Calcémie normale"],
    ["Rein", "Délai"],
    "Aiguë",
    "IRA (KDIGO) : hausse de créatinine ≥ 26,5 µmol/L en 48 h ou ≥ 1,5 fois la valeur de base dans les 7 jours, ou oligurie. En faveur : créatinine antérieure normale, contexte aigu, reins de taille normale, absence d’anémie, d’hypocalcémie et d’hyperphosphatémie.",
    KDIGO, saisie=multiple("+Créatinine de base normale", "+Reins de taille normale", "+Absence d’anémie", "+Calcémie normale", "Petits reins dédifférenciés", "Hyperparathyroïdie secondaire")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("crea-q2-chr1", "258-05", "signes", "Arguments de chronicité", "multiple", 3,
    "Arguments en faveur d’une insuffisance rénale chronique ?",
    ["Dosages antérieurs élevés", "Petits reins", "Anémie normocytaire", "Hypocalcémie"],
    ["Rein", "Durée"],
    "Chronicité",
    "Arguments pour la chronicité : antécédents de maladie rénale, dosages antérieurs de créatinine élevés, petits reins (sauf taille normale ou augmentée dans le diabète, l’amylose, la polykystose), anémie normocytaire arégénérative, hypocalcémie, hyperphosphatémie avec élévation de la PTH. Une insuffisance aiguë peut se greffer sur une chronique.",
    CUEN, saisie=multiple("+Dosages antérieurs élevés", "+Petits reins", "+Anémie normocytaire", "+Hypocalcémie", "Oligurie brutale", "Créatinine normale il y a 1 mois")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("crea-r2-par1", "258-11", "etiologies", "IRA parenchymateuse : arguments", "match", 3,
    "Associer chaque argument à l’atteinte parenchymateuse évoquée.",
    ["Appariement"],
    ["Rein", "Urines"],
    "Parenchyme",
    "Nécrose tubulaire aiguë : contexte ischémique, toxique (produit de contraste, aminosides), sédiment pauvre. Néphropathie glomérulaire : hématurie avec cylindres hématiques, protéinurie abondante, HTA, œdèmes. Néphropathie interstitielle : contexte médicamenteux, leucocyturie, protéinurie de faible débit.",
    CUEN, saisie=appariement(("Cylindres hématiques", "Glomérulaire"), ("Après injection d’iode", "Tubulaire"), ("Leucocyturie aseptique sous antibiotique", "Interstitielle"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("crea-s2-int1", "258-01", "biologie", "Créatininémie : interprétation", "truefalse", 3,
    "Créatininémie : muscle, sécrétion tubulaire, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Muscle"],
    "Interprétation",
    "La créatinine est produite par les muscles à débit à peu près constant, filtrée par le glomérule et en partie sécrétée par le tubule. Elle dépend de la masse musculaire ; le DFG peut chuter de moitié avant que la créatininémie ne sorte des valeurs usuelles. Certains médicaments qui bloquent sa sécrétion tubulaire (triméthoprime) l’élèvent sans baisse du DFG. Interprétation par comparaison aux valeurs antérieures.",
    CUEN, saisie=vrai_faux("V Dépend de la masse musculaire | Indépendante de la masse musculaire", "V Triméthoprime : élévation sans baisse du DFG | Triméthoprime : baisse du DFG vraie", "V DFG divisé par 2 avant anomalie | Anomalie dès 5 % de baisse")))
C(Carte("crea-s2-dfg1", "258-02", "biologie", "Estimation du DFG", "match", 3,
    "Associer chaque formule à son usage.",
    ["Appariement"],
    ["Rein", "Formule"],
    "Estimation",
    "CKD-EPI (créatinine dosée par méthode enzymatique) est recommandée pour estimer le DFG de l’adulte. Cockcroft-Gault estime la clairance de la créatinine et reste citée dans de nombreux RCP pour adapter les doses. L’équation MDRD est moins précise pour les DFG élevés. Ces estimations ne sont valides qu’en état stable.",
    HAS, saisie=appariement(("CKD-EPI", "Référence chez l’adulte"), ("Cockcroft-Gault", "Adaptation des doses des RCP"), ("MDRD", "Imprécise pour DFG élevés"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("crea-u2-fon1", "258-09", "biologie", "Insuffisance rénale fonctionnelle", "multiple", 3,
    "Arguments pour une insuffisance rénale aiguë fonctionnelle ?",
    ["Natriurèse < 20 mmol/L", "Rapport urée/créatinine plasmatiques élevé", "Urines concentrées", "Contexte d’hypovolémie", "Protéinurie abondante"],
    ["Hypoperfusion", "Rein"],
    "Prérénale",
    "L’insuffisance rénale fonctionnelle traduit une hypoperfusion rénale avec tubules intacts qui réabsorbent avidement le sodium : natriurèse < 20 mmol/L, FeNa < 1 %, urines concentrées (U/P osmolarité > 2), urée plasmatique proportionnellement plus élevée que la créatinine. Contexte d’hypovolémie, insuffisance cardiaque, cirrhose, AINS ou IEC. Pas de protéinurie ni d’hématurie.",
    CUEN, saisie=multiple("+Natriurèse < 20 mmol/L", "+Rapport urée/créatinine plasmatiques élevé", "+Urines concentrées", "+Contexte d’hypovolémie", "Protéinurie abondante", "Natriurèse supérieure à 40 mmol/L")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("crea-y2-fon1", "258-10", "biologie", "Insuffisance rénale fonctionnelle : examens", "multiple", 2,
    "Insuffisance rénale fonctionnelle : examens orientant ?",
    ["FENa < 1 %", "Urée/créatinine > 100", "Osmolalité urinaire élevée"],
    ["Rein", "Volémie"],
    "Bilan",
    "Fonctionnelle : natriurèse basse (FENa < 1 %), urée/créatinine plasmatique > 100, osmolalité urinaire élevée, sédiment urinaire normal ; la volémie s’évalue cliniquement et par échographie cardiaque si besoin. Si absence de correction après remplissage, évoquer une nécrose tubulaire aiguë.",
    CUEN, saisie=multiple("+FENa < 1 %", "+Urée/créatinine > 100", "+Osmolalité urinaire élevée", "Protéinurie > 3 g/j", "Natriurèse élevée")))
C(Carte("crea-y2-pbr1", "258-12", "imagerie", "Indications de la PBR", "unique", 2,
    "Atteinte parenchymateuse : PBR en urgence si ?",
    ["Glomérulonéphrite rapidement progressive"],
    ["Rein", "Biopsie"],
    "Urgence",
    "La ponction biopsie rénale est discutée si la cause reste indéterminée, et faite en urgence en cas de glomérulonéphrite rapidement progressive (syndrome néphritique avec dégradation rapide).",
    CUEN, saisie=unique("+Glomérulonéphrite rapidement progressive", "Néphropathie diabétique connue et ancienne", "Syndrome néphrotique de l’enfant", "Reins atrophiques")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("crea-z2-dos1", "258-04", "biologie", "Indications du dosage de créatinine", "multiple", 2,
    "Situations justifiant un dosage de créatininémie ?",
    ["État de choc", "Infection par le VIH", "Traitement par lithium"],
    ["Rein", "Dépistage"],
    "Indications",
    "Doser la créatininémie (avec DFG estimé) : HTA, diabète, âge > 60 ans, maladie cardiovasculaire, obésité, infections chroniques (VIH, VHC), antécédents familiaux, médicaments néphrotoxiques ou agissant sur le rein (IEC, ARA2, diurétiques, lithium, AINS), avant injection de produit de contraste, état de choc ; pendant un traitement à élimination rénale pour éviter l’accumulation toxique.",
    HAS, saisie=multiple("+État de choc", "+Infection par le VIH", "+Traitement par lithium", "Entorse de cheville", "Rhinopharyngite")))
C(Carte("crea-z2-kd1", "258-06", "seuils", "Critère de 7 jours KDIGO", "unique", 2,
    "IRA (KDIGO) : hausse relative de créatinine sur 7 jours ?",
    ["Au moins 1,5 fois"],
    ["Rein", "Créatinine"],
    "KDIGO",
    "IRA (KDIGO) : hausse de la créatininémie ≥ 26,5 µmol/L en 48 h, ou d’au moins 1,5 fois la valeur de base dans les 7 derniers jours, ou diurèse < 0,5 mL/kg/h pendant 6 h. Arguments d’aiguïté : créatinine de base normale, élévation rapide, contexte aigu, reins de taille normale, absence d’anémie ou d’hypocalcémie chronique.",
    KDIGO, saisie=unique("+Au moins 1,5 fois", "Au moins 10 fois", "Au moins 1,1 fois", "Au moins 5 fois")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("crea-a3-cg1", "258-02", "biologie", "Cockcroft-Gault : usage", "truefalse", 2,
    "Estimation de la fonction rénale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Créatinine"],
    "Formules",
    "CKD-EPI (sans coefficient ethnique, créatinine dosée par méthode enzymatique) est recommandée pour estimer le DFG de l’adulte ; Cockcroft-Gault estime la clairance de la créatinine et reste citée dans de nombreux RCP pour adapter les doses. Ces estimations ne sont valides qu’en état stable.",
    HAS, saisie=vrai_faux("V Valides en état stable | Valides en insuffisance rénale aiguë", "V Cockcroft-Gault dans les RCP | Cockcroft-Gault pour classer la MRC", "V Dosage enzymatique | Méthode de Jaffé recommandée")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("crea-b3-obs1", "258-07", "signes", "IR obstructive : terrain", "multiple", 2,
    "Insuffisance rénale aiguë : éléments du contexte évoquant un obstacle ?",
    ["Rein unique", "Lithiase connue", "Cancer pelvien"],
    ["Néphrologie", "Obstacle"],
    "Terrain",
    "IR obstructive : anurie brutale, globe vésical, alternance anurie-polyurie évocatrices ; terrain : un rein unique, une lithiase connue, cancer pelvien ou rétropéritonéal engainant les uretères, adénome prostatique, une hématurie ; échographie : dilatation des cavités pyélocalicielles (peut manquer si obstacle très récent : répéter l’imagerie si suspicion forte).",
    CUEN, saisie=multiple("+Rein unique", "+Lithiase connue", "+Cancer pelvien", "Prise d’AINS récente", "Déshydratation par diarrhée")))
C(Carte("crea-b3-cr1", "258-01", "biologie", "Créatininémie : limites", "truefalse", 2,
    "Créatinine : production et élimination, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Biologie"],
    "Limites",
    "La créatinine est produite par les muscles à débit à peu près constant, filtrée par le glomérule et en partie sécrétée par le tubule ; relation hyperbolique avec le DFG : le DFG peut chuter de moitié avant que la créatininémie ne sorte des valeurs usuelles ; hausse sans baisse du DFG lors de la prise de certains médicaments qui bloquent sa sécrétion tubulaire (triméthoprime) ; interprétation par comparaison aux valeurs antérieures.",
    CUEN, saisie=vrai_faux("V En partie sécrétée par le tubule | Filtrée sans sécrétion tubulaire", "V DFG divisé par 2 avant élévation nette | Hausse dès 10 % de baisse du DFG", "V Comparer aux valeurs antérieures | Valeur isolée suffisante")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("crea-c3-tub1", "258-11", "etiologies", "IRA tubulaire : arguments", "multiple", 2,
    "Nécrose tubulaire aiguë : arguments ?",
    ["Contexte ischémique", "Injection de produit de contraste", "Sédiment urinaire pauvre"],
    ["Rein", "Tubule"],
    "Arguments",
    "Atteinte parenchymateuse : glomérulaire (protéinurie abondante, hématurie, HTA, œdèmes), tubulaire (contexte ischémique, produit de contraste, contexte médicamenteux : aminosides ; protéinurie de faible débit, sédiment pauvre, natriurèse élevée), interstitielle (leucocyturie, cylindres leucocytaires, éosinophilie), vasculaire (HTA maligne, microangiopathie, emboles de cholestérol).",
    CUEN, saisie=multiple("+Contexte ischémique", "+Injection de produit de contraste", "+Sédiment urinaire pauvre", "Protéinurie > 3 g/j", "Hématurie avec cylindres hématiques")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("crea-e3-obs1", "258-12", "imagerie", "IRA : échographie", "multiple", 2,
    "Insuffisance rénale aiguë : apports de l’échographie ?",
    ["Dilatation des cavités pyélocalicielles", "Taille des reins", "Différenciation corticomédullaire"],
    ["Rein", "Échographie"],
    "Échographie",
    "Devant une élévation de la créatinine : distinguer aiguë ou chronique (antériorité, taille des reins), éliminer un obstacle (échographie : dilatation des cavités), une cause fonctionnelle (natriurèse, urée/créatinine), puis atteinte parenchymateuse (protéinurie, sédiment, immunologie, PBR) ; petits reins dédifférenciés : maladie rénale chronique.",
    CUEN, saisie=multiple("+Dilatation des cavités pyélocalicielles", "+Taille des reins", "+Différenciation corticomédullaire", "Mesure du débit de filtration", "Dosage de la créatinine")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("crea-f3-ira1", "258-06", "seuils", "IRA : critère de diurèse", "unique", 2,
    "IRA (KDIGO) : critère de diurèse ?",
    ["Moins de 0,5 mL/kg/h pendant 6 h"],
    ["Rein", "Urines"],
    "Diurèse",
    "Insuffisance rénale aiguë (KDIGO) : hausse de la créatininémie ≥ 26,5 µmol/L en 48 h, ou ≥ 1,5 fois la valeur de base en 7 jours, ou diurèse < 0,5 mL/kg/h pendant 6 heures ; arguments pour une IRA (vs chronique) : créatinine de base normale, reins de taille normale, absence d’anémie, d’hypocalcémie.",
    KDIGO, saisie=unique("+Moins de 0,5 mL/kg/h pendant 6 h", "Moins de 2 mL/kg/h pendant 1 h", "Moins de 3 litres par 24 h pendant 2 jours", "Plus de 1 mL/kg/h")))
C(Carte("crea-f3-dfg1", "258-04", "biologie", "Créatinine : limites", "multiple", 3,
    "Créatininémie : situations où elle surestime la fonction rénale ?",
    ["Sujet âgé dénutri", "Amputation de membre", "Cirrhose"],
    ["Rein", "Muscle"],
    "Limites",
    "Doser la créatininémie (avec estimation du DFG par CKD-EPI) : HTA, diabète, âge > 60 ans, maladie cardiovasculaire, antécédents familiaux de maladie rénale, médicaments néphrotoxiques ou à élimination rénale, avant injection de produit de contraste, état de choc ; limites : faible masse musculaire (sujet âgé dénutri, amputé, myopathie : créatinine basse surestimant le DFG), cirrhose, IRA (état non stable).",
    KDIGO, saisie=multiple("+Sujet âgé dénutri", "+Amputation de membre", "+Cirrhose", "Culturiste sous créatine", "Sujet jeune très musclé")))

# --- couverture 2026-12 (vague 39) ---

# --- couverture 2026-12 (vague 40) ---
C(Carte("crea-h3-int1", "258-01", "biologie", "Créatininémie : interprétation", "truefalse", 2,
    "Créatininémie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Muscle"],
    "Interprétation",
    "La créatinine est produite par les muscles à débit à peu près constant ; elle varie avec la masse musculaire (amputation, dénutrition), les apports en viande et certains médicaments bloquant sa sécrétion (cimétidine, triméthoprime) ; le DFG peut chuter de moitié avant que la créatininémie ne sorte des valeurs usuelles ; on l’interprète donc via une estimation du DFG.",
    CUEN, saisie=vrai_faux("V DFG pouvant chuter de moitié à créatinine normale | Créatinine anormale dès la moindre baisse du DFG", "V Cimétidine augmente la créatininémie | Cimétidine abaisse la créatininémie", "F Indépendante de la masse musculaire | Dépendante de la masse musculaire")))
C(Carte("crea-h3-form1", "258-02", "biologie", "Estimation du DFG : formules", "match", 2,
    "Associer chaque formule à sa caractéristique",
    ["Appariement"],
    ["Rein", "Calcul"],
    "Formules",
    "CKD-EPI est recommandée pour estimer le DFG de l’adulte, exprimé en mL/min/1,73 m² ; MDRD est moins précise pour les DFG élevés ; Cockcroft-Gault estime la clairance de la créatinine (mL/min), encore citée dans de nombreux RCP pour adapter les doses.",
    HAS, saisie=appariement(("CKD-EPI", "Recommandée chez l’adulte"), ("MDRD", "Moins précise pour les DFG élevés"), ("Cockcroft-Gault", "Adaptation des doses dans les RCP"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("crea-i3-obs1", "258-07", "signes", "IRA obstructive : arguments", "truefalse", 3,
    "Insuffisance rénale obstructive : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Obstacle"],
    "Obstacle",
    "Une origine obstructive est évoquée devant une anurie brutale, une alternance anurie-polyurie, une colique néphrétique, une hématurie, un contexte (prostate, cancer pelvien, fibrose rétropéritonéale engainant les uretères) ; la dilatation des cavités pyélocalicielles peut être absente si l’obstacle est très récent ou en cas d’engainement : répéter l’imagerie si suspicion forte.",
    CUEN, saisie=vrai_faux("V Dilatation absente possible si obstacle récent | Dilatation présente dès la première heure", "V Alternance anurie-polyurie évocatrice | Polyurie isolée évocatrice", "F Échographie normale élimine l’obstacle | Répéter l’imagerie si suspicion forte")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("crea-j3-pbr1", "258-12", "biologie", "Créatinine élevée : atteinte parenchymateuse", "truefalse", 3,
    "Élévation de créatinine d’origine parenchymateuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Biopsie"],
    "PBR",
    "Démarche : distinguer aiguë et maladie rénale chronique (petits reins dédifférenciés), éliminer obstacle puis cause fonctionnelle, puis atteinte parenchymateuse : bandelette, rapport protéinurie sur créatininurie, sédiment ; la ponction biopsie rénale est discutée si la cause reste indéterminée et faite en urgence en cas de glomérulonéphrite rapidement progressive (syndrome néphritique avec dégradation rapide).",
    CUEN, saisie=vrai_faux("V PBR urgente si glomérulonéphrite rapidement progressive | PBR différée si glomérulonéphrite rapidement progressive", "V Petits reins dédifférenciés : maladie rénale chronique | Petits reins dédifférenciés : insuffisance rénale aiguë", "F Rapport protéinurie sur créatininurie inutile | Rapport protéinurie sur créatininurie utile")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("crea-l3-dos1", "258-04", "biologie", "Créatininémie : indications", "multiple", 2,
    "Situations où doser la créatininémie ?",
    ["Diabète ou HTA", "Antécédent familial de maladie rénale", "Traitement à élimination rénale"],
    ["Rein", "Dosage"],
    "Indications",
    "Doser la créatininémie : dépistage annuel dans les populations à risque de maladie rénale chronique (diabète, HTA, antécédents familiaux de maladie rénale, uropathie, maladie cardiovasculaire, âge) ; avant et pendant un traitement à élimination rénale ou agissant sur le rein pour éviter l’accumulation toxique ; avant injection de produit de contraste ; limite : faible masse musculaire avec créatinine basse surestimant le DFG.",
    HAS, saisie=multiple("+Diabète ou HTA", "+Antécédent familial de maladie rénale", "+Traitement à élimination rénale", "Hypercholestérolémie isolée", "Entorse de cheville")))
C(Carte("crea-l3-ira1", "258-06", "biologie", "IRA : arguments", "multiple", 2,
    "Arguments pour le caractère aigu d’une insuffisance rénale ?",
    ["Créatinine antérieure normale", "Reins de taille normale", "Absence d’anémie"],
    ["Rein", "Aigu"],
    "Aiguë",
    "Arguments pour une insuffisance rénale aiguë : créatininémie antérieure normale, élévation rapide (≥ 26,5 µmol/L en 48 h ou ≥ 1,5 fois la valeur de base dans les 7 derniers jours), contexte aigu (sepsis, déshydratation, médicament), reins de taille normale, absence d’anémie arégénérative et d’hypocalcémie chronique ; à l’inverse, petits reins et anémie orientent vers une maladie rénale chronique (exceptions : diabète, amylose, polykystose).",
    KDIGO, saisie=multiple("+Créatinine antérieure normale", "+Reins de taille normale", "+Absence d’anémie", "Petits reins dédifférenciés", "Anémie arégénérative ancienne")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("crea-m3-irc1", "258-05", "biologie", "Insuffisance rénale chronique : arguments", "truefalse", 2,
    "Arguments pour une insuffisance rénale chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Chronique"],
    "Chronicité",
    "Arguments pour la chronicité : créatininémie déjà élevée depuis plus de 3 mois, antécédents de maladie rénale, petits reins à l’échographie (sauf taille normale ou augmentée dans le diabète, l’amylose, la polykystose), anémie normocytaire arégénérative, hypocalcémie, hyperphosphatémie avec élévation de la PTH ; une insuffisance aiguë peut se greffer sur une chronique.",
    KDIGO, saisie=vrai_faux("V Créatinine élevée depuis plus de 3 mois | Créatinine élevée depuis 48 h", "V Reins normaux possibles dans le diabète | Reins petits dans le diabète en règle", "F Une IRA ne peut compliquer une IRC | Une IRA peut se greffer sur une IRC")))
C(Carte("crea-m3-dfg1", "258-02", "biologie", "Estimation du DFG", "truefalse", 2,
    "Formules d’estimation du débit de filtration glomérulaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Formule"],
    "DFG",
    "CKD-EPI est recommandée pour estimer le DFG de l’adulte, exprimé en mL/min/1,73 m² ; Cockcroft-Gault estime la clairance de la créatinine (en mL/min, avec poids et âge), et reste citée dans de nombreux RCP pour adapter les doses des médicaments ; MDRD ancienne ; limites : poids extrêmes, sujet âgé, masse musculaire faible, grossesse.",
    KDIGO, saisie=vrai_faux("V CKD-EPI recommandée chez l’adulte | MDRD recommandée chez l’adulte", "V Cockcroft-Gault : adaptation des doses | Cockcroft-Gault : stadification MRC", "F CKD-EPI en mL/min sans indexation | CKD-EPI en mL/min/1,73 m²")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("crea-o3-dos1", "258-04", "biologie", "Créatininémie : quand la doser ?", "multiple", 2,
    "Situations justifiant un dosage de la créatininémie ?",
    ["Diabète", "Introduction d’un IEC", "Avant scanner injecté chez un sujet à risque", "Traitement par aminoside"],
    ["Rein", "Dosage"],
    "Circonstances",
    "Doser la créatininémie : dépistage annuel dans les populations à risque de maladie rénale chronique (diabète, HTA, maladie cardiovasculaire, antécédent familial), avant une injection de produit de contraste iodé selon le terrain, avant et pendant un traitement à élimination rénale ou agissant sur le rein pour éviter l’accumulation toxique (aminosides, metformine, IEC), devant tout tableau aigu (déshydratation, sepsis) ; attention à une faible masse musculaire avec créatinine basse surestimant le DFG.",
    HAS, saisie=multiple("+Diabète", "+Introduction d’un IEC", "+Avant scanner injecté chez un sujet à risque", "+Traitement par aminoside", "Entorse de cheville", "Rhinopharyngite banale")))
C(Carte("crea-o3-ira1", "258-06", "biologie", "IRA ou maladie rénale chronique", "match", 2,
    "Associer chaque argument au caractère aigu ou chronique de l’insuffisance rénale",
    ["Appariement"],
    ["Rein", "Créatinine"],
    "Évolution",
    "Arguments d’aiguïté : élévation rapide de la créatinine (≥ 26,5 µmol/L en 48 h ou d’au moins 1,5 fois la valeur de base dans les 7 derniers jours, KDIGO), créatinine antérieure normale, contexte aigu, reins de taille normale ; arguments de chronicité : petits reins à l’échographie, anémie normocytaire arégénérative, signes d’hypocalcémie chronique et d’hyperparathyroïdie, antécédents (diabète, HTA).",
    KDIGO, saisie=appariement(("Hausse de 30 µmol/L en 48 h", "IRA selon KDIGO"), ("Reins de 8 cm", "Maladie rénale chronique"), ("Créatinine normale le mois dernier", "Insuffisance aiguë probable"), ("Anémie arégénérative et hypocalcémie", "Chronicité probable"))))
C(Carte("crea-o3-irc1", "258-05", "biologie", "Insuffisance rénale chronique : arguments", "truefalse", 2,
    "Arguments de chronicité d’une insuffisance rénale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Chronicité"],
    "Chronicité",
    "Arguments pour la chronicité : antécédents de maladie rénale ou créatinine antérieure élevée, petits reins à l’échographie (sauf taille normale ou augmentée au cours de l’IRC dans la polykystose, le diabète, l’amylose), anémie normocytaire arégénérative, hypocalcémie, hyperphosphatémie avec élévation de la PTH ; aucun argument n’est absolu, et une insuffisance aiguë peut se greffer sur une chronique.",
    CUEN, saisie=vrai_faux("V Polykystose : gros reins | Polykystose : petits reins", "V PTH élevée | PTH basse", "F Diabète : reins atrophiques précoces | Diabète : reins de taille conservée")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("crea-q3-mm1", "258-04", "biologie", "Créatinine et faible masse musculaire", "unique", 2,
    "Femme âgée dénutrie, créatininémie basse : que vaut le DFG estimé ?",
    ["Surestimé"],
    ["Rein", "Muscle"],
    "Interprétation",
    "Doser la créatininémie : dépistage des populations à risque (diabète, HTA, âge), pendant un traitement à élimination rénale ou agissant sur le rein pour éviter l’accumulation toxique (lithium, metformine, aminosides), avant injection de produit de contraste ; attention à une faible masse musculaire (sujet âgé dénutri, amputé) avec créatinine basse surestimant le DFG.",
    HAS, saisie=unique("+Surestimé", "Sous-estimé", "Fiable", "Non calculable")))
C(Carte("crea-q3-ira2", "258-06", "maladies", "IRA : arguments", "truefalse", 2,
    "Insuffisance rénale aiguë : créatinine, taille des reins, contexte, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Évolution"],
    "Arguments",
    "Arguments en faveur d’une insuffisance rénale aiguë : élévation rapide de la créatinine (créatinine antérieure normale), reins de taille normale à l’échographie, contexte aigu (sepsis, déshydratation, médicament néphrotoxique), absence d’anémie, d’hypocalcémie ; à l’inverse, petits reins et créatinine anciennement élevée orientent vers une chronicité.",
    KDIGO, saisie=vrai_faux("V Élévation rapide de la créatinine | Créatinine élevée depuis des années", "V Reins de taille normale | Petits reins dédifférenciés", "V Contexte aigu (sepsis, déshydratation) | Aucun événement récent")))
C(Carte("crea-q3-irc2", "258-05", "maladies", "IRC : arguments et pièges", "truefalse", 2,
    "Insuffisance rénale chronique : antécédents, décompensation aiguë et taille rénale, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Durée"],
    "Chronicité",
    "Arguments pour la chronicité d’une insuffisance rénale : antécédents de maladie rénale ou créatinine anciennement élevée, petits reins à l’échographie (sauf taille normale ou augmentée : diabète, polykystose, amylose), anémie normocytaire arégénérative, hypocalcémie ; une insuffisance aiguë peut se greffer sur une chronique.",
    KDIGO, saisie=vrai_faux("V Antécédent de maladie rénale : argument de chronicité | Antécédent rénal sans valeur", "V IRA possible sur IRC | IRA et IRC jamais associées", "F Petits reins : argument d’IRA | Petits reins : argument d’IRC")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("crea-r3-med1", "258-04", "medicaments", "Créatininémie : médicaments à surveiller", "multiple", 2,
    "Créatininémie : médicaments justifiant une surveillance ?",
    ["Aminosides", "Metformine", "IEC ou ARA2", "Lithium"],
    ["Rein", "Iatrogénie"],
    "Surveillance",
    "Doser la créatininémie : avant et pendant un traitement à élimination rénale ou agissant sur le rein pour éviter l’accumulation toxique (aminosides, metformine, IEC/ARA2, diurétiques, lithium, AINS, produits de contraste iodés) ; terrain à risque (diabète, HTA, âge) ; attention à une faible masse musculaire avec créatinine basse surestimant le DFG.",
    CUEN, saisie=multiple("+Aminosides", "+Metformine", "+IEC ou ARA2", "+Lithium", "Paracétamol à dose usuelle", "Amoxicilline courte")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-258-01", "258-03", "biologie", "Fonction rénale", "unique", 6,
    "CKD-EPI : quelle donnée n’entre pas dans la formule ?",
    ["Poids"],
    ["Résultat indexé à 1,73 m²", "Contraire de Cockcroft"],
    "Biologie",
    "Le facteur ethnique n’est plus utilisé.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Poids", "Date de naissance", "Sexe", "Créatinine")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-258-02", "258-01", "biologie", "Créatinine", "unique", 7,
    "Créatinine : quel repas récent peut l’élever ?",
    ["Viande cuite"],
    ["Prélever à jeun", "Hausse transitoire"],
    "Biologie",
    "Même principe pour les compléments.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Viande cuite", "Poisson cru", "Fruits", "Produits laitiers")))
C(Carte("v70-258-03", "258-01", "biologie", "Créatinine", "unique", 7,
    "Amputé des deux jambes : quel marqueur du DFG préférer ?",
    ["Cystatine C"],
    ["Indépendante du muscle", "Dénutrition aussi"],
    "Biologie",
    "Influencée par la thyroïde et les corticoïdes.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Cystatine C", "Créatinine", "Urée", "Bêta-HCG")))
C(Carte("v70-258-04", "258-01", "biologie", "Créatinine", "unique", 7,
    "Doublement de la créatininémie : de combien le DFG baisse-t-il ?",
    ["De moitié"],
    ["Relation inverse", "État stable"],
    "Biologie",
    "Courbe hyperbolique.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+De moitié", "De 10 %", "De 90 %", "Il ne change pas")))
C(Carte("v70-258-05", "258-09", "signes", "Insuffisance rénale aiguë", "unique", 7,
    "IRA fonctionnelle : quel aspect ont les urines ?",
    ["Foncées et concentrées"],
    ["Osmolalité > 500 mOsm/kg", "ADH stimulée"],
    "Sémiologie",
    "Sédiment pauvre.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Foncées et concentrées", "Claires et abondantes", "Laiteuses", "Mousseuses")))
C(Carte("v70-258-06", "258-09", "etiologies", "Insuffisance rénale aiguë", "unique", 7,
    "IRA fonctionnelle : quelle évolution après remplissage ?",
    ["Correction en 72 heures"],
    ["Tubules intacts", "Diurèse reprise"],
    "Étiologie",
    "Sinon : nécrose tubulaire.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Correction en 72 heures", "Dialyse définitive", "Correction en trois semaines", "Correction en six mois")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-258-07", "258-07", "imagerie", "Insuffisance rénale aiguë", "unique", 7,
    "IRA obstructive : dans quel cas les cavités ne sont-elles pas dilatées ?",
    ["Fibrose rétropéritonéale"],
    ["Uretères engainés", "Déshydratation aussi"],
    "Imagerie",
    "Hydronéphrose absente au début.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Fibrose rétropéritonéale", "Calcul bilatéral ancien", "Cancer du col avancé", "Adénome prostatique")))
C(Carte("v70-258-08", "258-08", "imagerie", "Insuffisance rénale aiguë", "unique", 7,
    "Obstacle rénal sans dilatation à l’échographie : quelle cause ?",
    ["Fibrose rétropéritonéale"],
    ["Uretères engainés", "Déshydratation associée"],
    "Imagerie",
    "Scanner sans injection.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Fibrose rétropéritonéale", "Calcul urétéral ancien", "Adénome", "Méga-uretère")))
C(Carte("v70-258-09", "258-11", "signes", "Insuffisance rénale aiguë", "unique", 7,
    "IRA parenchymateuse : quelle cause la plus fréquente ?",
    ["Nécrose tubulaire aiguë"],
    ["Choc, iode, aminosides", "Régénère en semaines"],
    "Sémiologie",
    "Environ 80 % des cas.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Nécrose tubulaire aiguë", "Glomérulonéphrite extracapillaire", "Néphrite lupique", "Vascularite")))
C(Carte("v71-258-01", "258-05", "etiologies", "Gros reins", "unique", 5,
    "Créatinine à 500, deux reins de 17 cm bosselés : quelle cause ?",
    ["Polykystose rénale"],
    ["Autosomique dominante", "Kystes du foie"],
    "Cause",
    "Diabète, amylose et VIH gardent aussi des reins de taille normale ou grande.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Polykystose rénale", "Néphroangiosclérose", "Glomérulonéphrite chronique", "Néphropathie de reflux")))
C(Carte("v71-258-02", "258-02", "biologie", "Formule du rein", "unique", 3,
    "Quelle formule calcule le DFG à partir de la créatinine ?",
    ["CKD-EPI"],
    ["Âge et sexe", "Laboratoires français"],
    "Formule",
    "Cockcroft reste utilisée pour certaines doses de médicaments.",
    ("HAS 2011-2023 · Évaluation du débit de filtration glomérulaire et maladie rénale chronique ; KDIGO 2012 et 2024", "https://www.has-sante.fr"), saisie=unique("+CKD-EPI", "Friedewald", "Bazett", "Harris-Benedict")))
C(Carte("v71-258-03", "258-01", "biologie", "Maigre et trompeuse", "unique", 1,
    "Patiente de 88 ans, 42 kg, créatinine à 75 µmol/L : comment lire ce résultat ?",
    ["DFG possiblement abaissé"],
    ["Peu de muscle", "Formule CKD-EPI"],
    "Lecture",
    "Peu de muscle produit peu de créatinine.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+DFG possiblement abaissé", "Rein sans anomalie", "Déshydratation récente", "Obstacle urinaire probable")))
C(Carte("v71-258-04", "258-01", "biologie", "Une hausse sans gravité", "unique", 2,
    "Quel antibiotique bloque la sécrétion tubulaire de créatinine, sans léser le rein ?",
    ["Triméthoprime"],
    ["Associé au sulfaméthoxazole", "Kaliémie à surveiller"],
    "Molécule",
    "La créatininémie monte de 10 à 30 %, puis redescend à l’arrêt.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Triméthoprime", "Gentamicine", "Vancomycine", "Amoxicilline")))
C(Carte("v71-258-05", "258-01", "biologie", "La veille de la prise de sang", "unique", 1,
    "Créatinine un peu haute, à recontrôler : quel aliment éviter la veille ?",
    ["Viande cuite"],
    ["Apport de créatine", "Dosage au laboratoire"],
    "Aliment",
    "La cuisson transforme la créatine du muscle en créatinine.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Viande cuite", "Pain complet", "Laitage frais", "Agrumes")))
C(Carte("v71-258-06", "258-01", "biologie", "Sans dépendre du muscle", "unique", 2,
    "Dosage qui évalue la filtration sans dépendre de la masse musculaire : lequel ?",
    ["Cystatine C"],
    ["Produite par les cellules nucléées", "Cirrhose, dénutrition"],
    "Dosage",
    "Elle varie avec les corticoïdes et la thyroïde.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Cystatine C", "Urée", "Acide urique", "Bêta-2-microglobuline")))
C(Carte("v71-258-07", "258-01", "seuils", "Deux fois plus haut", "unique", 1,
    "Créatinine passée de 80 à 160 µmol/L : quelle perte de filtration ?",
    ["De moitié"],
    ["Relation hyperbolique", "Perte initiale peu visible"],
    "Perte",
    "Les premières pertes de fonction ne font presque pas monter la créatinine.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+De moitié", "D’un dixième", "De 90 %", "D’un quart")))
C(Carte("v71-258-08", "258-08", "etiologies", "Des uretères engainés", "unique", 3,
    "Anurie, uretères attirés vers la ligne médiane, cavités à peine dilatées : quelle cause ?",
    ["Fibrose rétropéritonéale"],
    ["Gangue autour de l’aorte", "Méthysergide, maladie à IgG4"],
    "Cause",
    "Une gangue entoure l’aorte et les uretères.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Fibrose rétropéritonéale", "Lithiase coralliforme", "Sténose du méat", "Reflux vésico-urétéral")))
C(Carte("v71-258-09", "258-03", "seuils", "Une balance inutile", "unique", 1,
    "DFG estimé par CKD-EPI plutôt que par Cockcroft : quelle donnée devient inutile ?",
    ["Poids"],
    ["Résultat indexé à la surface corporelle", "Unité : mL/min/1,73 m²"],
    "Donnée",
    "Le résultat est indexé à 1,73 m².",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Poids", "Créatininémie", "Âge", "Sexe")))
C(Carte("v71-258-10", "258-08", "imagerie", "Regarder les cavités", "unique", 1,
    "Anurie brutale chez un homme porteur d’un cancer de vessie : quel examen en premier ?",
    ["Échographie rénale"],
    ["Dilatation des cavités", "Sans produit de contraste"],
    "Examen",
    "Elle cherche une dilatation des cavités, sans injection.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Échographie rénale", "Biopsie rénale", "Scintigraphie osseuse", "Uroscanner injecté")))
C(Carte("v71-258-11", "258-10", "biologie", "La preuve par la perfusion", "unique", 1,
    "Créatinine à 280 après une gastro-entérite : qu’est-ce qui prouve après coup l’origine fonctionnelle ?",
    ["Correction rapide après remplissage"],
    ["En 24 à 72 heures", "Tubules intacts"],
    "Preuve",
    "Elle survient en 24 à 72 heures.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Correction rapide après remplissage", "Biopsie rénale normale", "Dilatation des cavités", "Protéinurie au-delà de 3 g")))
C(Carte("v71-258-12", "258-07", "etiologies", "Un obstacle sans dilatation", "unique", 3,
    "Anurie, reins engainés, échographie « normale » : quelle cause d’obstacle empêche la dilatation ?",
    ["Fibrose rétropéritonéale"],
    ["Uretères enserrés", "Maladie liée aux IgG4"],
    "Cause",
    "Elle peut entrer dans une maladie à IgG4.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Fibrose rétropéritonéale", "Calcul coralliforme", "Caillot vésical", "Hypertrophie prostatique")))
C(Carte("v71-258-13", "258-07", "imagerie", "Le rein en patte d’ours", "unique", 1,
    "Anurie, globe absent, échographie en urgence : quelle image prouve l’obstacle ?",
    ["Dilatation des cavités pyélocalicielles"],
    ["Diurèse absente ou conservée", "Dérivation des urines"],
    "Argument",
    "Une dérivation des urines s’impose.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Dilatation des cavités pyélocalicielles", "Petits reins hyperéchogènes", "Kystes corticaux multiples", "Angiomyolipome")))
C(Carte("v71-258-14", "258-04", "prises-en-charge", "Une prise de sang par an", "unique", 1,
    "Diabète de type 2 stable : quelle périodicité pour contrôler le rein ?",
    ["Au moins annuelle"],
    ["Avec l’albuminurie", "DFG estimé"],
    "Périodicité",
    "Un déclin rapide du DFG rapproche les contrôles.",
    ("HAS 2011-2023 · Évaluation du débit de filtration glomérulaire et maladie rénale chronique ; KDIGO 2012 et 2024", "https://www.has-sante.fr"), saisie=unique("+Au moins annuelle", "Tous les cinq ans", "Une seule fois au diagnostic", "Tous les dix ans")))
C(Carte("v71-258-15", "258-04", "medicaments", "Avant la gabapentine", "unique", 2,
    "Créatinine demandée avant de prescrire de la gabapentine : dans quel but ?",
    ["Adapter la posologie au DFG"],
    ["Élimination urinaire", "Risque de surdosage"],
    "But",
    "Metformine, digoxine et anticoagulants oraux suivent la même règle.",
    ("HAS 2011-2023 · Évaluation du débit de filtration glomérulaire et maladie rénale chronique ; KDIGO 2012 et 2024", "https://www.has-sante.fr"), saisie=unique("+Adapter la posologie au DFG", "Prévoir une dialyse préventive", "Choisir le goût du sirop", "Éviter une hépatite")))
C(Carte("v71-258-16", "258-04", "biologie", "Peu de muscle, peu de créatinine", "unique", 2,
    "Patient dénutri et sarcopénique : que penser du DFG calculé ?",
    ["Surestimé"],
    ["Masse musculaire faible", "Cystatine C utile"],
    "Interprétation",
    "Une créatinine « normale » peut cacher une insuffisance rénale.",
    ("HAS 2011-2023 · Évaluation du débit de filtration glomérulaire et maladie rénale chronique ; KDIGO 2012 et 2024", "https://www.has-sante.fr"), saisie=unique("+Surestimé", "Exact", "Sous-estimé", "Ininterprétable chez l’homme")))
C(Carte("v71-258-17", "258-05", "mecanismes", "Le diabétique a de grands reins", "unique", 3,
    "Néphropathie diabétique : quel aspect échographique surprend au stade chronique ?",
    ["Reins de taille normale possibles"],
    ["Hyperfiltration", "Pas d’atrophie"],
    "Aspect",
    "La taille ne permet donc pas d’exclure une maladie chronique.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Reins de taille normale possibles", "Reins atrophiques dès le début", "Rein unique en fer à cheval", "Reins ectopiques pelviens")))
C(Carte("v71-258-18", "258-05", "maladies", "Volumineux mais malades", "unique", 2,
    "Quelle néphropathie chronique s’accompagne d’organes augmentés de taille ?",
    ["La polykystose, à gros reins"],
    ["Antécédent familial", "Échographie"],
    "Néphropathie",
    "Diabète, amylose et myélome peuvent aussi conserver une taille normale.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+La polykystose, à gros reins", "La néphroangiosclérose", "La glomérulonéphrite chronique", "La néphropathie de reflux")))
C(Carte("v71-258-19", "258-05", "biologie", "Trois mois plus tard", "unique", 2,
    "Quel argument biologique prouve qu’une insuffisance rénale est ancienne ?",
    ["Créatinine élevée depuis 3 mois"],
    ["Résultats antérieurs", "Comparaison"],
    "Argument",
    "Retrouver un ancien dosage est la première démarche.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Créatinine élevée depuis 3 mois", "Urée élevée depuis un jour", "Kaliémie à 6 mmol/L", "Bicarbonates bas au réveil")))
C(Carte("v71-258-20", "258-12", "imagerie", "Une limite qui s’efface", "unique", 3,
    "Échographie d’un rein malade depuis longtemps : quel contraste disparaît ?",
    ["La différenciation corticomédullaire"],
    ["Taille réduite", "Chronicité"],
    "Contraste",
    "Des cavités dilatées orienteraient vers un obstacle.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+La différenciation corticomédullaire", "La capsule de la rate", "La graisse du sinus", "La paroi vésicale")))
C(Carte("v71-258-21", "258-12", "biologie", "Un myélome derrière le rein", "unique", 3,
    "IRA inexpliquée après 60 ans, bandelette négative : quel dosage urgent ?",
    ["Les chaînes légères libres"],
    ["Cylindres", "Anémie, hypercalcémie"],
    "Dosage",
    "La bandelette ne détecte que l’albumine.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Les chaînes légères libres", "Les folates", "La lipase", "Les catécholamines")))
C(Carte("v71-258-22", "258-02", "biologie", "Un critère abandonné", "unique", 2,
    "Estimation du DFG : que retire la version 2021 de l’équation ?",
    ["Le coefficient ethnique"],
    ["CKD-EPI", "Équité"],
    "Élément",
    "La créatinine, l’âge et le sexe suffisent désormais.",
    ("HAS 2011-2023 · Évaluation du débit de filtration glomérulaire et maladie rénale chronique ; KDIGO 2012 et 2024", "https://www.has-sante.fr"), saisie=unique("+Le coefficient ethnique", "Le sexe", "La créatinine", "L’âge")))
C(Carte("v71-258-23", "258-12", "biologie", "Compter plutôt que colorer", "unique", 2,
    "Insuffisance rénale présumée parenchymateuse : quel examen compte les hématies ?",
    ["La cytologie urinaire quantitative"],
    ["Cylindres", "Déformation"],
    "Examen",
    "Des cylindres hématiques signent l’origine glomérulaire.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+La cytologie urinaire quantitative", "La bandelette", "Le rapport protéinurie sur créatininurie", "L’uroculture")))
C(Carte("v71-258-24", "258-09", "signes", "Du thé dans le flacon", "unique", 6,
    "Oligurie par déshydratation : comment se présentent les urines ?",
    ["Foncées et concentrées"],
    ["Natriurèse basse", "Osmolalité élevée"],
    "Aspect",
    "Le rein retient l’eau et le sel.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Foncées et concentrées", "Claires et diluées", "Laiteuses", "Mousseuses et abondantes")))
C(Carte("v71-258-25", "258-09", "seuils", "Trois jours de preuve", "unique", 7,
    "Créatinine à 210 après une gastro-entérite, perfusée : quel délai prouve l’origine fonctionnelle ?",
    ["Une correction en 72 heures"],
    ["Réversible", "Volémie restaurée"],
    "Preuve",
    "Si elle persiste, on évoque une nécrose tubulaire.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Une correction en 72 heures", "Une correction en 10 minutes", "Une correction en 3 semaines", "Une correction en 3 mois")))
C(Carte("v71-258-26", "258-11", "maladies", "Le tubule qui meurt", "unique", 6,
    "Choc septique puis IRA persistante malgré le remplissage : quelle lésion rénale ?",
    ["Une nécrose tubulaire aiguë"],
    ["Natriurèse conservée", "Aminoside"],
    "Lésion",
    "La récupération prend une à trois semaines.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Une nécrose tubulaire aiguë", "Une néphrite interstitielle", "Une glomérulonéphrite", "Une néphropathie vasculaire")))
C(Carte("v71-258-27", "258-11", "maladies", "Des globules en morceaux", "unique", 6,
    "Rein, schizocytes, plaquettes basses : quelle famille de maladies ?",
    ["Microangiopathie thrombotique"],
    ["SHU et PTT", "Haptoglobine effondrée"],
    "Famille",
    "Le dosage d’ADAMTS13 oriente ensuite.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Microangiopathie thrombotique", "Glomérulonéphrite extracapillaire", "Néphrite interstitielle immunoallergique", "Néphropathie à cylindres")))
C(Carte("v71-258-28", "258-11", "maladies", "Le filtre est percé", "unique", 6,
    "IRA avec cylindres hématiques et albuminurie : quel secteur du rein est malade ?",
    ["Glomérulaire"],
    ["HTA, œdèmes", "Biopsie rénale"],
    "Secteur",
    "Une évolution rapide impose la biopsie en urgence.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Référentiel, item 258", "https://www.cuen.fr"), saisie=unique("+Glomérulaire", "Tubulaire", "Interstitiel", "Obstructif")))
