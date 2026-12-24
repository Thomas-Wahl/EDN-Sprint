"""Item 265 · Lithiase urinaire."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CFU = ("Collège français des urologues (CFU) · Référentiel, item 265 Lithiase urinaire", "https://www.urofrance.org")
AFU = ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org")
NEPHRO = ("Collège universitaire des enseignants de néphrologie (CUEN) · Lithiase urinaire, bilan métabolique", "https://www.cuen.fr")

LOT = Lot(items=[265], theme={265: "uro"}, icone={265: "kidney"}, etiquette={265: "Lithiase urinaire"})
C = LOT.cartes.append

C(Carte("lith-def", "265-01", "maladies", "Lithiase et calcul", "single", 1,
    "Quelle différence entre lithiase et calcul urinaires ?",
    ["Lithiase : maladie ; calcul : concrétion"],
    ["Maladie", "Concrétion"],
    "Définition",
    "La lithiase urinaire est la maladie caractérisée par la formation de calculs dans les voies urinaires ; le calcul est la concrétion solide, formée de cristaux et de matrice organique, qui en résulte. Le traitement d’un calcul ne guérit pas la lithiase : il faut rechercher sa cause pour prévenir les récidives.",
    CFU, saisie=unique("+Lithiase : maladie ; calcul : concrétion", "Ce sont deux synonymes", "Lithiase : calcul rénal ; calcul : calcul urétéral", "Calcul : maladie ; lithiase : concrétion")))
C(Carte("lith-epidemio", "265-02", "sante-publique", "Épidémiologie de la lithiase", "truefalse", 2,
    "Épidémiologie de la lithiase urinaire : vrai ou faux ?",
    ["Prévalence environ 10 %, homme plus touché, récidives fréquentes"],
    ["Récidive", "Homme"],
    "Épidémiologie",
    "La prévalence de la lithiase urinaire est d’environ 10 % en France et augmente (alimentation, obésité, diabète, réchauffement). Les hommes sont environ deux fois plus touchés, avec un pic entre 20 et 60 ans. Le risque de récidive atteint environ 50 % à 5-10 ans sans prévention.",
    CFU, saisie=vrai_faux("V La prévalence avoisine 10 % en France | La prévalence avoisine 0,1 % en France", "V Les hommes sont plus touchés | Les femmes sont plus touchées", "V La moitié des patients récidivent en 5 à 10 ans | La récidive est exceptionnelle à 10 ans", "F La lithiase est en recul en France | La lithiase est en progression en France", "F La récidive est exceptionnelle | La récidive est fréquente")))
C(Carte("lith-types", "265-03", "maladies", "Types de calculs", "match", 2,
    "Associe chaque type de calcul à sa fréquence ou son contexte.",
    ["Oxalate de calcium : 70 % ; acide urique : 10 % ; struvite : infection ; cystine : génétique"],
    ["Oxalate de calcium", "Germe uréasique"],
    "Fréquence des calculs",
    "Oxalate de calcium : environ 70 % des calculs (monohydraté ou whewellite, lié à l’oxalate ; dihydraté ou weddellite, lié au calcium). Phosphates de calcium : environ 10 à 15 %. Acide urique : environ 10 %, radiotransparent, favorisé par un pH urinaire acide (syndrome métabolique, goutte). Struvite (phosphate ammoniaco-magnésien) : infection par un germe uréasique (Proteus), calculs coralliformes. Cystine : cystinurie génétique, rare, récidivante dès l’enfance.",
    CFU, saisie=appariement(("Oxalate de calcium", "Environ 70 % des calculs"), ("Acide urique", "Radiotransparent, pH urinaire acide"), ("Struvite", "Infection à Proteus"), ("Cystine", "Maladie génétique de l’enfant"))))
C(Carte("lith-lithogenes", "265-04", "mecanismes", "Facteurs lithogènes", "multi", 2,
    "Quels facteurs favorisent la formation des calculs ?",
    ["Faible diurèse, excès de solutés, déficit en citrate, pH, stase, infection"],
    ["Sursaturation", "Inhibiteurs"],
    "Facteurs lithogènes",
    "La formation d’un calcul résulte d’une sursaturation urinaire : diurèse insuffisante (moins de 2 litres par jour), excès d’excrétion de calcium, d’oxalate, d’acide urique, de phosphate ou de cystine ; d’un déficit en inhibiteurs de la cristallisation (citrate, magnésium) ; d’un pH urinaire favorable (acide pour l’acide urique et la cystine, alcalin pour les phosphates) ; d’une stase (syndrome de la jonction pyélo-urétérale, rein en éponge) ou d’une infection à germe uréasique.",
    NEPHRO, saisie=multiple("+Diurèse insuffisante", "+Hypercalciurie", "+Hypocitraturie", "+Stase urinaire", "+Infection à germe uréasique", "Excès de citrate urinaire")))
C(Carte("lith-cn-def", "265-05", "signes", "Définition de la colique néphrétique", "single", 1,
    "Qu’est-ce qu’une colique néphrétique ?",
    ["Douleur aiguë par mise en tension de la voie excrétrice"],
    ["Obstacle", "Calcul dans 80 %"],
    "Définition",
    "La colique néphrétique est un syndrome douloureux lombo-abdominal aigu lié à la mise en tension brutale de la voie excrétrice urinaire en amont d’un obstacle, quelle que soit sa cause. Le calcul est la cause la plus fréquente (environ 75 à 80 %) ; les autres causes (caillot, nécrose papillaire, compression extrinsèque, tumeur) doivent être évoquées.",
    CFU, saisie=unique("+Douleur aiguë par mise en tension de la voie excrétrice", "Infection du parenchyme rénal", "Inflammation de la vessie", "Douleur de l’uretère due à une contraction musculaire isolée")))
C(Carte("lith-cn-favorisants", "265-06", "etiologies", "Facteurs favorisants de la colique néphrétique", "multi", 2,
    "Quels facteurs favorisent une colique néphrétique ?",
    ["Déshydratation, chaleur, sport intense, voyage, alimentation riche en protéines et sel"],
    ["Été", "Diurèse faible"],
    "Facteurs favorisants",
    "Les facteurs favorisants sont ceux qui diminuent la diurèse ou augmentent la concentration urinaire : déshydratation (chaleur, été, sport intense, voyage, profession exposée), alimentation riche en protéines animales et en sel, sucres rapides, apports excessifs en oxalate, immobilisation prolongée, ainsi que les antécédents personnels ou familiaux de lithiase.",
    CFU, saisie=multiple("+Déshydratation", "+Forte chaleur estivale", "+Sport intense sans boire", "+Antécédent de colique néphrétique", "Apports normaux en calcium", "Diurèse abondante")))
C(Carte("lith-cn-simple", "265-07", "signes", "Colique néphrétique simple", "multi", 1,
    "Quels signes décrivent une colique néphrétique simple ?",
    ["Douleur lombaire brutale, irradiant aux organes génitaux, agitation, vomissements"],
    ["Frénétique", "Apyrétique"],
    "Clinique",
    "Colique néphrétique simple : douleur lombaire unilatérale brutale, intense, paroxystique, sans position antalgique (patient agité, « frénétique »), irradiant vers la fosse iliaque et les organes génitaux externes, avec signes digestifs (nausées, vomissements, iléus réflexe) et urinaires (pollakiurie, impériosités, hématurie). Le patient est apyrétique et l’examen abdominal est rassurant.",
    CFU, saisie=multiple("+Douleur lombaire brutale", "+Irradiation vers les organes génitaux", "+Agitation sans position antalgique", "+Nausées et vomissements", "Fièvre à 39 °C", "Position antalgique en chien de fusil")))
C(Carte("lith-cn-compliquee", "265-08", "complications", "Colique néphrétique compliquée", "multi", 1,
    "Quels éléments définissent une colique néphrétique compliquée ?",
    ["Fièvre, oligoanurie, douleur hyperalgique, terrain à risque"],
    ["Drainage", "Terrain"],
    "Colique compliquée",
    "Une colique néphrétique est compliquée en cas de fièvre (pyélonéphrite obstructive, urgence avec risque de choc septique), d’oligoanurie ou d’insuffisance rénale aiguë (obstacle bilatéral ou sur rein unique), de douleur hyperalgique résistant au traitement, ou de terrain particulier (grossesse, rein unique ou transplanté, insuffisance rénale chronique, immunodépression). Elle impose un drainage urgent des urines en amont de l’obstacle (sonde JJ ou néphrostomie), associé à l’antibiothérapie si fièvre.",
    AFU, saisie=multiple("+Fièvre à 39 °C", "+Anurie", "+Rein unique", "+Douleur résistant à la morphine", "Hématurie microscopique", "Nausées sans vomissement")))
C(Carte("lith-cn-fievre", "265-08", "prises-en-charge", "Colique néphrétique fébrile", "single", 1,
    "Colique néphrétique avec fièvre à 39 °C et calcul obstructif : conduite ?",
    ["Drainage urinaire urgent et antibiotiques"],
    ["Pas d’urétéroscopie", "Sonde JJ"],
    "Pyélonéphrite obstructive",
    "La pyélonéphrite obstructive est une urgence urologique : hémocultures et ECBU, antibiothérapie parentérale probabiliste, et drainage des urines en urgence par sonde urétérale JJ ou néphrostomie percutanée. Le traitement du calcul est différé (on ne le fragmente pas en milieu infecté). Les AINS sont évités en cas d’infection et d’insuffisance rénale.",
    AFU, saisie=unique("+Drainage urinaire urgent", "Urétéroscopie immédiate", "Lithotritie extracorporelle", "AINS et retour à domicile")))
C(Carte("lith-autres", "265-09", "signes", "Autres présentations des calculs", "multi", 2,
    "Quelles présentations peut prendre une lithiase urinaire hors colique néphrétique ?",
    ["Découverte fortuite, hématurie, infections récidivantes, insuffisance rénale"],
    ["Asymptomatique", "Coralliforme"],
    "Autres aspects",
    "Un calcul peut aussi être découvert fortuitement à l’imagerie, ou se révéler par une hématurie, des infections urinaires récidivantes (calcul de struvite coralliforme), des douleurs lombaires sourdes, une insuffisance rénale (calculs bilatéraux, coralliformes, néphrocalcinose) ou l’émission spontanée d’un calcul.",
    CFU, saisie=multiple("+Découverte fortuite à l’imagerie", "+Hématurie", "+Infections urinaires récidivantes", "+Insuffisance rénale chronique", "Hypertension maligne", "Hémoptysie")))
C(Carte("lith-imagerie", "265-10", "imagerie", "Imagerie de la lithiase", "sort", 2,
    "Quelle imagerie en première intention ?",
    ["Scanner sans injection en général ; échographie chez l’enceinte et l’enfant"],
    ["Scanner basse dose", "Grossesse"],
    "Imagerie",
    "Le scanner abdominopelvien sans injection, à faible dose, est l’examen de référence : il détecte quasiment tous les calculs (y compris d’acide urique), mesure leur taille et leur densité, et montre la dilatation et les diagnostics différentiels ; il est réalisé dans les 24 à 48 heures, en urgence si la colique est compliquée. Chez la femme enceinte et l’enfant : échographie en première intention. L’association échographie et abdomen sans préparation reste une alternative et l’ASP sert au suivi des calculs radio-opaques.",
    AFU, saisie=tri("Scanner sans injection", "Échographie", a=["Homme de 40 ans avec colique néphrétique", "Colique néphrétique fébrile de l’adulte", "Suspicion de calcul d’acide urique"], b=["Femme enceinte de 20 SA", "Enfant de 8 ans", "Surveillance d’une dilatation sans irradiation"])))
C(Carte("lith-ancien", "265-10", "prises-en-charge", "Ancienne règle ou règle actuelle ?", "sort", 2,
    "Lithiase urinaire : ancienne règle ou règle actuelle ?",
    ["Ancienne : restriction calcique, hyperhydratation en crise ; actuelle : calcium normal, scanner"],
    ["Calcium", "Hydratation"],
    "Évolution des règles",
    "Anciennes pratiques abandonnées : restriction des apports en calcium (qui augmente l’absorption de l’oxalate et donc le risque lithiasique), hyperhydratation pendant la crise de colique néphrétique (qui majore la pression dans la voie excrétrice), urographie intraveineuse et ASP-échographie systématiques. Règles actuelles : apports calciques normaux (environ 1 g/j), diurèse supérieure à 2 litres par jour en dehors des crises, scanner sans injection en première intention, AINS en première intention pour la douleur.",
    AFU, saisie=tri("Ancienne règle", "Règle actuelle", a=["Régime pauvre en calcium", "Boire abondamment pendant la crise", "Urographie intraveineuse"], b=["Apports calciques normaux", "Diurèse supérieure à 2 litres hors crise", "Scanner sans injection"])))
C(Carte("lith-bio-urgence", "265-11", "biologie", "Biologie en urgence", "multi", 1,
    "Quels examens biologiques en urgence devant une colique néphrétique ?",
    ["Bandelette, ECBU, créatininémie, NFS, CRP, bêta-hCG chez la femme"],
    ["Créatinine", "Grossesse"],
    "Biologie en urgence",
    "En urgence : bandelette urinaire (hématurie, leucocytes, nitrites) et ECBU, créatininémie (fonction rénale, choix des AINS et de l’imagerie injectée), NFS et CRP (infection), bêta-hCG chez la femme en âge de procréer ; hémocultures en cas de fièvre ; ionogramme selon le contexte. Le bilan métabolique de la lithiase ne se fait pas en urgence.",
    AFU, saisie=multiple("+Bandelette urinaire", "+ECBU", "+Créatininémie", "+Bêta-hCG chez la femme jeune", "Oxalurie des 24 heures", "Analyse du calcul par spectrophotométrie")))
C(Carte("lith-etiologie", "265-12", "biologie", "Bilan étiologique de la lithiase", "multi", 2,
    "Quels examens pour le diagnostic étiologique d’une lithiase ?",
    ["Analyse du calcul, bilan sanguin, urines des 24 heures, urines du réveil"],
    ["Analyse morpho-constitutionnelle", "À distance"],
    "Bilan étiologique",
    "Le bilan étiologique est fait à distance de la crise (au moins un mois), avec l’alimentation habituelle : analyse morphoconstitutionnelle du calcul par spectrophotométrie infrarouge (examen clé : on filtre les urines pour récupérer le calcul) ; sang à jeun : créatinine, calcium, phosphore, acide urique, glycémie (et PTH si hypercalcémie) ; urines des 24 heures : volume, créatinine, calcium, sodium, urée, acide urique, citrate, oxalate ; urines du réveil : pH, densité, cristallurie, bandelette.",
    NEPHRO, saisie=multiple("+Analyse du calcul par spectrophotométrie infrarouge", "+Calcémie", "+Calciurie des 24 heures", "+pH des urines du réveil", "Bilan métabolique pendant la crise aiguë", "Scintigraphie rénale d’emblée")))
C(Carte("lith-calciques", "265-13", "etiologies", "Anomalies métaboliques des lithiases calciques", "match", 2,
    "Associe chaque anomalie métabolique à une cause.",
    ["Hypercalciurie : hyperparathyroïdie ; hyperoxalurie : maladie de Crohn ; hypocitraturie : acidose tubulaire"],
    ["Hyperoxalurie entérique", "Hypercalciurie"],
    "Lithiases calciques",
    "Anomalies associées aux lithiases calciques : hypercalciurie (idiopathique le plus souvent, hyperparathyroïdie primaire, sarcoïdose, immobilisation, excès de sel et de protéines), hyperoxalurie (alimentaire, entérique au cours des MICI, résections du grêle et chirurgie bariatrique, primaire génétique), hypocitraturie (acidose tubulaire distale, diarrhée chronique), hyperuricosurie, diurèse insuffisante.",
    NEPHRO, saisie=appariement(("Hypercalciurie avec hypercalcémie", "Hyperparathyroïdie primaire"), ("Hyperoxalurie entérique", "Résection du grêle dans la maladie de Crohn"), ("Hypocitraturie", "Acidose tubulaire distale"), ("Hypercalciurie avec adénopathies médiastinales", "Sarcoïdose"))))
C(Carte("lith-pec", "265-14", "prises-en-charge", "Prise en charge de la lithiase", "truefalse", 1,
    "Prise en charge de la lithiase urinaire : vrai ou faux ?",
    ["AINS en crise, petits calculs expulsés, gros calculs traités, diurèse > 2 L"],
    ["Expulsion spontanée", "Urétéroscopie"],
    "Principes",
    "Colique néphrétique simple : AINS (kétoprofène) en première intention, paracétamol, morphine si besoin, sans hyperhydratation, filtration des urines ; tamsulosine pour aider l’expulsion d’un calcul urétéral distal de 5 à 10 mm (hors AMM). Un calcul de moins de 5 mm s’élimine spontanément dans la majorité des cas. Les calculs non expulsés ou volumineux relèvent de l’urétéroscopie (souple ou semi-rigide), de la lithotritie extracorporelle ou, pour les gros calculs rénaux (plus de 2 cm), de la néphrolithotomie percutanée. Prévention : diurèse supérieure à 2 litres par jour, apports calciques normaux, réduction du sel et des protéines animales, alcalinisation pour l’acide urique et la cystine.",
    AFU, saisie=vrai_faux("V Les AINS sont le traitement de première intention de la douleur | Les AINS sont contre-indiqués dans la colique néphrétique", "V Un calcul de 3 mm s’élimine le plus souvent spontanément | Un calcul de 3 mm impose une extraction chirurgicale", "V La néphrolithotomie percutanée traite les gros calculs rénaux | La néphrolithotomie percutanée traite les petits calculs urétéraux", "V Les calculs d’acide urique peuvent être dissous par alcalinisation | Les calculs d’acide urique ne peuvent pas être dissous", "F Il faut réduire les apports en calcium | Il ne faut pas réduire les apports en calcium", "F Il faut boire 4 litres pendant la crise | Il ne faut pas boire abondamment pendant la crise")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "lith-cn-def": "colique-nephretique",
    "lith-def": "edn-265-calcul",
    "lith-epidemio": "edn-265-recidives",
    "lith-types": "edn-265-oxalate",
    "lith-lithogenes": "edn-265-diurese",
    "lith-cn-favorisants": "edn-265-chaleur",
    "lith-cn-simple": "edn-265-irradiation",
    "lith-cn-compliquee": "edn-265-fievre",
    "lith-autres": "edn-265-fortuite",
    "lith-imagerie": "edn-265-scanner",
    "lith-bio-urgence": "edn-265-creatinine",
    "lith-etiologie": "edn-265-composition",
    "lith-calciques": "edn-265-calciurie",
    "lith-pec": "edn-265-derivation"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("lith-v-pec", "265-14", "prises-en-charge", "Prise en charge de la lithiase", "single", 5,
    "Colique néphrétique simple, calcul urétéral de 4 mm : conduite ?",
    ["AINS et filtration des urines"],
    ["Expulsion", "Taille", "Ambulatoire"],
    "Moins de 5 mm",
    "Colique néphrétique simple : AINS (± morphine), traitement ambulatoire, filtrer les urines pour analyser le calcul. Un calcul < 5 mm s’élimine spontanément dans la grande majorité des cas. Drainage urgent (sonde JJ ou néphrostomie) si fièvre, anurie ou douleur réfractaire. Prévention : diurèse > 2 L/j.",
    CFU, saisie=unique("+AINS et filtration des urines", "Urétéroscopie en urgence", "Pose de sonde JJ d’emblée", "Lithotritie extracorporelle immédiate")))
C(Carte("lith-w-def", "265-05", "maladies", "Définition de la colique néphrétique", "single", 6,
    "Colique néphrétique : mécanisme de la douleur ?",
    ["Distension aiguë de la voie excrétrice"],
    ["Obstruction", "Hyperpression", "Uretère"],
    "Physiopathologie",
    "Colique néphrétique : douleur lombaire aiguë due à la mise en tension brutale de la voie excrétrice en amont d’un obstacle (calcul dans plus de 80 % des cas).",
    CFU, saisie=unique("+Distension aiguë de la voie excrétrice", "Inflammation du parenchyme rénal", "Ischémie rénale", "Contracture des muscles paravertébraux lombaires")))
C(Carte("lith-w-fdr", "265-06", "etiologies", "Facteurs favorisants de la colique néphrétique", "single", 6,
    "Colique néphrétique : facteur favorisant environnemental classique ?",
    ["Déshydratation"],
    ["Chaleur", "Diurèse faible", "Été"],
    "Concentration urinaire",
    "Facteurs favorisant la colique néphrétique : déshydratation (chaleur, effort), voyages, alimentation riche en protéines animales et sel, anomalies anatomiques, antécédents de lithiase.",
    AFU, saisie=unique("+Déshydratation", "Hyperhydratation", "Régime végétarien", "Prise régulière de citrate de potassium")))
C(Carte("lith-w-clin", "265-07", "signes", "Clinique de la colique néphrétique simple", "single", 6,
    "Colique néphrétique simple : irradiation typique de la douleur ?",
    ["Vers les organes génitaux externes"],
    ["Descendante", "Fosse iliaque", "Lombaire"],
    "Trajet",
    "Colique néphrétique simple : douleur lombaire brutale, unilatérale, intense, sans position antalgique (agitation), irradiant vers la fosse iliaque et les OGE ; nausées, signes urinaires ; apyrétique.",
    CFU, saisie=unique("+Vers les organes génitaux externes", "Vers l’épaule droite", "En ceinture", "Vers la mâchoire et le bras gauche")))
C(Carte("lith-w-bio", "265-11", "biologie", "Biologie de la colique néphrétique", "single", 6,
    "Colique néphrétique : examen biologique sanguin systématique en urgence ?",
    ["Créatininémie"],
    ["Fonction rénale", "Rein unique", "Obstruction"],
    "Retentissement",
    "Colique néphrétique : bandelette urinaire (± ECBU), créatininémie ; NFS et CRP si fièvre ; β-hCG chez la femme en âge de procréer.",
    AFU, saisie=unique("+Créatininémie", "Lipasémie", "Troponine", "Dosage de la parathormone en urgence")))
C(Carte("lith-w-calc", "265-01", "maladies", "Lithiase et calcul urinaires", "single", 6,
    "Composition chimique la plus fréquente des calculs urinaires en France ?",
    ["Oxalate de calcium"],
    ["Whewellite", "Weddellite", "Radio-opaque"],
    "Composition",
    "Lithiase = maladie ; calcul = concrétion. Calculs d’oxalate de calcium (≈ 70 %), phosphate de calcium, acide urique (radiotransparent), struvite (infection), cystine (génétique).",
    NEPHRO, saisie=unique("+Oxalate de calcium", "Acide urique", "Cystine", "Phosphate ammoniaco-magnésien")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("lith-s-comp1", "265-08", "prises-en-charge", "Pyélonéphrite obstructive", "single", 5,
    "Colique néphrétique fébrile sur calcul obstructif : geste urgent ?",
    ["Sonde JJ ou néphrostomie"],
    ["Drainage", "Amont", "Urgence"],
    "Dérivation",
    "La pyélonéphrite obstructive est une urgence urologique (risque de choc septique) : drainage des urines en amont de l’obstacle (sonde urétérale JJ ou néphrostomie percutanée) et antibiothérapie parentérale probabiliste ; pas de traitement du calcul en phase infectée.",
    AFU, saisie=unique("+Sonde JJ ou néphrostomie", "Lithotritie extracorporelle immédiate", "Urétéroscopie avec extraction du calcul", "Hyperhydratation pour expulser le calcul")))
C(Carte("lith-s-comp2", "265-08", "signes", "Colique néphrétique compliquée", "truefalse", 5,
    "Colique néphrétique compliquée : vrai ou faux ?",
    ["Fièvre, anurie, hyperalgie"],
    ["Rein unique", "Grossesse", "Insuffisance rénale"],
    "Gravité",
    "Colique néphrétique compliquée : fièvre (pyélonéphrite obstructive), oligoanurie (rein unique, obstacle bilatéral), forme hyperalgique résistant au traitement, rupture de la voie excrétrice ; terrain à risque : grossesse, insuffisance rénale, rein unique, transplanté.",
    AFU, saisie=vrai_faux("V L’anurie sur rein unique est une complication | L’anurie sur rein unique est une forme simple",
                          "V Une douleur résistant au traitement est un critère | Une douleur résistant au traitement est banale",
                          "V La grossesse est un terrain à risque | La grossesse est sans incidence sur la gravité")))
C(Carte("lith-s-cn1", "265-07", "signes", "Agitation", "single", 5,
    "Colique néphrétique simple : attitude typique du patient ?",
    ["Agitation, sans position antalgique"],
    ["Frénétique", "Lombes", "Paroxysme"],
    "Clinique",
    "Colique néphrétique simple : douleur lombaire brutale, unilatérale, paroxystique, irradiant vers la fosse iliaque et les organes génitaux externes, patient agité sans position antalgique ; nausées, iléus réflexe ; examen abdominal rassurant, apyrexie.",
    AFU, saisie=unique("+Agitation, sans position antalgique", "Immobilité stricte en chien de fusil", "Penché en avant soulagé", "Décubitus dorsal immobile")))
C(Carte("lith-s-cn2", "265-07", "signes", "Signes digestifs", "single", 5,
    "Colique néphrétique simple : signe digestif associé fréquent ?",
    ["Iléus réflexe"],
    ["Nausées", "Ballonnement", "Transit"],
    "Clinique",
    "La colique néphrétique simple s’accompagne souvent de nausées, vomissements et d’un iléus réflexe (météorisme, arrêt du transit) ; l’examen abdominal reste rassurant.",
    AFU, saisie=unique("+Iléus réflexe", "Défense généralisée", "Rectorragies", "Ictère")))
C(Carte("lith-s-fdr1", "265-06", "etiologies", "Facteurs favorisants", "truefalse", 5,
    "Facteurs favorisant une colique néphrétique : vrai ou faux ?",
    ["Diurèse basse, oxalate, sucres rapides"],
    ["Concentration", "Chaleur", "Alimentation"],
    "Prévention",
    "Les facteurs favorisants diminuent la diurèse ou augmentent la concentration urinaire : déshydratation, chaleur, effort, voyage, profession exposée ; alimentation riche en protéines animales, sel, oxalate, sucres rapides.",
    AFU, saisie=vrai_faux("V La chaleur favorise la crise | La chaleur protège de la crise",
                          "V Un excès d’oxalate alimentaire favorise les calculs | Un excès d’oxalate alimentaire protège",
                          "V Les sucres rapides en excès favorisent les calculs | Les sucres rapides réduisent le risque")))
C(Carte("lith-s-fdr2", "265-06", "etiologies", "Prévention", "single", 5,
    "Lithiase calcique récidivante : mesure hygiéno-diététique principale ?",
    ["Diurèse supérieure à 2 litres par jour"],
    ["Boissons", "Dilution", "Hydratation"],
    "Prévention",
    "Prévention de la lithiase : diurèse > 2 L/j (boissons réparties sur le nycthémère), apports calciques normaux, réduction du sel, des protéines animales, de l’oxalate et des sucres rapides.",
    AFU, saisie=unique("+Diurèse supérieure à 2 litres par jour", "Régime sans calcium", "Restriction hydrique stricte pour concentrer les urines", "Régime riche en protéines")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("lith-q-def1", "265-05", "etiologies", "CN : cause principale", "single", 3,
    "Colique néphrétique : cause la plus fréquente ?",
    ["Calcul urinaire"],
    ["Lithiase", "Obstacle", "Uretère"],
    "Cause",
    "La colique néphrétique est un syndrome douloureux lombo-abdominal aigu lié à la mise en tension brutale de la voie excrétrice urinaire en amont d’un obstacle, quelle que soit sa cause ; le calcul est la cause la plus fréquente (autres : caillot, nécrose papillaire, compression extrinsèque).",
    AFU, saisie=unique("+Calcul urinaire", "Pyélonéphrite aiguë", "Infarctus rénal", "Cystite")))
C(Carte("lith-q-def2", "265-05", "etiologies", "CN non lithiasique", "multi", 5,
    "Causes non lithiasiques de colique néphrétique ?",
    ["Caillot", "Nécrose papillaire", "Compression extrinsèque"],
    ["Obstacle", "Voie excrétrice", "Autre"],
    "Causes",
    "Toute obstruction aiguë de la voie excrétrice donne une colique néphrétique : caillot (hématurie), nécrose papillaire (diabète, AINS), compression extrinsèque (tumeur, fibrose rétropéritonéale), sténose.",
    CFU, saisie=multiple("+Caillot", "+Nécrose papillaire", "+Compression extrinsèque", "Cystite simple", "Prostatite chronique")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("lith-f-bio1", "265-11", "biologie", "Colique néphrétique : créatinine", "single", 5,
    "Colique néphrétique : pourquoi doser la créatinine en urgence ?",
    ["Choisir les AINS en sécurité"],
    ["Rein", "Antalgique"],
    "Intérêt",
    "Colique néphrétique : bandelette, ECBU si fièvre ou leucocyturie, créatininémie (fonction rénale, choix des AINS, imagerie injectée), NFS, CRP, β-hCG chez la femme ; le bilan métabolique de la lithiase ne se fait pas en urgence.",
    AFU, saisie=unique("+Choisir les AINS en sécurité", "Typer le calcul", "Doser l’acide urique", "Évaluer l’hydratation")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("lith-e-mat1", "265-01", "mecanismes", "Calcul : constitution", "single", 4,
    "Calcul urinaire : constituants ?",
    ["Cristaux et matrice organique"],
    ["Concrétion", "Lithiase", "Analyse"],
    "Constituants",
    "Un calcul est une concrétion formée de cristaux et de matrice organique ; la lithiase est la maladie, dont il faut rechercher la cause pour prévenir les récidives (analyse morpho-constitutionnelle du calcul).",
    NEPHRO, saisie=unique("+Cristaux et matrice organique", "Fibrine et plaquettes", "Bactéries agrégées", "Cellules desquamées")))
C(Carte("lith-e-rec1", "265-01", "prises-en-charge", "Lithiase : prévention", "single", 4,
    "Lithiase urinaire : objectif de l’enquête étiologique ?",
    ["Prévenir les récidives"],
    ["Analyse du calcul", "Bilan", "Diurèse"],
    "Objectif",
    "La lithiase est une maladie : rechercher sa cause (analyse du calcul, bilan métabolique) pour prévenir les récidives.",
    NEPHRO, saisie=unique("+Prévenir les récidives", "Soulager la colique", "Choisir l’antalgique", "Éviter la lithotritie")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("lith-m-str1", "265-09", "germes", "Calcul coralliforme", "single", 5,
    "Calcul coralliforme de struvite : germe ?",
    ["Proteus"],
    ["Uréase", "Phosphate"],
    "Infection",
    "Struvite (phosphate ammoniaco-magnésien) : infection par germe uréasique (Proteus mirabilis), urines alcalines ; calcul coralliforme.",
    AFU, saisie=unique("+Proteus", "Escherichia coli", "Entérocoque", "Staphylococcus saprophyticus")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("lith-t-ttt1", "265-14", "prises-en-charge", "Prise en charge de la lithiase", "truefalse", 4,
    "Lithiase : calcium, tamsulosine et protéines animales ?",
    ["Évaluer"],
    ["Colique", "Prévention"],
    "Traitement",
    "Colique néphrétique : AINS, morphine si besoin ; tamsulosine pour aider l’expulsion d’un calcul urétéral distal de 5 à 10 mm ; calculs volumineux : lithotritie extracorporelle, urétéroscopie (semi-rigide ou souple), néphrolithotomie percutanée. Prévention : diurèse > 2 L/j, apports calciques normaux, limiter le sel et des protéines animales.",
    AFU, saisie=vrai_faux("V Apports calciques normaux | Régime sans calcium", "V Tamsulosine pour un calcul distal de 5-10 mm | Tamsulosine pour un calcul de 25 mm", "V Limiter les protéines animales | Augmenter les protéines animales")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("lith-o-bil1", "265-12", "biologie", "Bilan métabolique de lithiase", "multiple", 3,
    "Lithiase urinaire : bilan sanguin à jeun ?",
    ["Calcémie", "Créatinine", "Acide urique", "Glycémie"],
    ["Métabolique", "Récidive"],
    "Bilan",
    "Bilan de 1re intention : analyse morphoconstitutionnelle du calcul ; sang à jeun (créatinine, calcium, phosphore, acide urique, glycémie) ; urines de 24 h avec l’alimentation habituelle (volume, calcium, urée, sodium, acide urique, créatinine, citrate) ; urines du réveil (pH, densité, cristallurie).",
    CFU, saisie=multiple("+Calcémie", "+Créatinine", "+Acide urique", "+Glycémie", "Lipasémie", "Troponine")))
C(Carte("lith-o-cal1", "265-13", "etiologies", "Lithiases calciques : causes", "multiple", 4,
    "Lithiase calcique : anomalies associées ?",
    ["Hyperoxalurie entérique des MICI", "Chirurgie bariatrique", "Diurèse insuffisante", "Hyperparathyroïdie primaire"],
    ["Oxalate", "Calciurie"],
    "Causes",
    "Lithiases calciques : hypercalciurie idiopathique le plus souvent, hyperparathyroïdie primaire, hyperoxalurie entérique au cours des MICI, de la chirurgie bariatrique ou de la diarrhée chronique, hypocitraturie (acidose tubulaire), diurèse insuffisante.",
    NEPHRO, saisie=multiple("+Hyperoxalurie entérique des MICI", "+Chirurgie bariatrique", "+Diurèse insuffisante", "+Hyperparathyroïdie primaire", "Hypothyroïdie", "Hyperkaliémie")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("lith-l-img1", "265-10", "imagerie", "Imagerie de la colique néphrétique", "truefalse", 3,
    "Colique néphrétique : imagerie, vrai ou faux ?",
    ["Évaluer"],
    ["Calcul", "Rein"],
    "Imagerie",
    "Le scanner sans injection (faible dose) détecte quasiment tous les calculs ; il est réalisé dans les 24 à 48 heures (en urgence si forme compliquée). L’échographie associée à l’abdomen sans préparation reste une alternative (grossesse) ; l’ASP sert au suivi des calculs radio-opaques. AINS en première intention pour la douleur ; pas d’hyperhydratation, qui majore la pression dans la voie excrétrice.",
    CFU, saisie=vrai_faux("V Scanner sans injection | Scanner injecté d’emblée", "V ASP pour le suivi des calculs radio-opaques | ASP pour les calculs d’acide urique", "V Pas d’hyperhydratation | Hyperhydratation pour expulser le calcul")))
C(Carte("lith-l-fac1", "265-04", "etiologies", "Facteurs lithogènes", "match", 3,
    "Facteur et calcul favorisé : appariez.",
    ["Appariement"],
    ["Urine", "Cristaux"],
    "Facteurs",
    "Sursaturation : diurèse de moins de 2 litres par jour, excès de calcium, d’oxalate ou d’acide urique. Déficit en inhibiteurs de la cristallisation (citrate, magnésium). pH urinaire acide pour l’acide urique, alcalin pour les phosphates (infection à germes uréasiques). Stase : syndrome de la jonction pyélo-urétérale, rein en éponge.",
    NEPHRO, saisie=appariement(("pH urinaire acide", "Acide urique"), ("pH urinaire alcalin", "Phosphates"), ("Hypocitraturie", "Moins d’inhibiteurs"), ("Jonction pyélo-urétérale", "Stase urinaire"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("lith-a-typ1", "265-03", "etiologies", "Types de calculs", "match", 3,
    "Calcul et contexte : appariez.",
    ["Appariement"],
    ["Composition", "Analyse"],
    "Types",
    "Oxalate de calcium monohydraté (whewellite) : le plus fréquent, hyperoxalurie. Acide urique : syndrome métabolique, urines acides. Phosphate ammoniaco-magnésien (struvite) : infection par un germe uréasique (Proteus). Cystine : maladie génétique, lithiase récidivante dès l’enfance.",
    CFU, saisie=appariement(("Whewellite", "Calcul le plus fréquent"), ("Acide urique", "Syndrome métabolique"), ("Struvite", "Germe uréasique"), ("Cystine", "Récidive dès l’enfance"))))
C(Carte("lith-a-typ2", "265-03", "germes", "Calcul d’infection", "unique", 3,
    "Calcul coralliforme de phosphate ammoniaco-magnésien : germe typique ?",
    ["Proteus mirabilis"],
    ["Uréase", "Struvite"],
    "Types",
    "Les germes uréasiques (Proteus mirabilis) alcalinisent les urines et favorisent les calculs de struvite (phosphate ammoniaco-magnésien), souvent coralliformes.",
    CFU, saisie=unique("+Proteus mirabilis", "Escherichia coli non uréasique", "Enterococcus faecalis", "Chlamydia trachomatis")))
C(Carte("lith-a-epi1", "265-02", "sante-publique", "Lithiase urinaire : épidémiologie", "truefalse", 3,
    "Calculs urinaires en chiffres : vrai ou faux ?",
    ["Évaluer"],
    ["Récidive", "Prévalence"],
    "Épidémiologie",
    "La prévalence augmente (alimentation, syndrome métabolique, réchauffement), environ 10 % de la population, avec un pic entre 20 et 60 ans, plus d’hommes. Le risque de récidive atteint environ 50 % à 5-10 ans sans prévention.",
    CFU, saisie=vrai_faux("V Récidive ≈ 50 % à 5-10 ans | Récidive ≈ 2 % à 10 ans", "V Prévalence en hausse | Prévalence en baisse", "V Pic entre 20 et 60 ans | Pic avant 5 ans")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("lith-p-def1", "265-05", "maladies", "Définition de la colique néphrétique", "truefalse", 3,
    "Colique néphrétique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Douleur"],
    "Définition",
    "Syndrome douloureux lombo-abdominal aigu lié à la mise en tension brutale de la voie excrétrice en amont d’un obstacle, quelle que soit sa cause ; la lithiase est en cause dans environ 75 à 80 % des cas ; d’autres causes (sténose, caillot, tumeur, fibrose rétropéritonéale) doivent être évoquées.",
    CFU, saisie=vrai_faux("V Lithiase dans ≈ 75 à 80 % | Lithiase dans ≈ 20 %", "V Mise en tension de la voie excrétrice | Inflammation du parenchyme rénal", "V Quelle que soit la cause de l’obstacle | Due au calcul par définition")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("lith-n2-bio1", "265-11", "biologie", "Colique néphrétique : biologie urgente", "multiple", 2,
    "Colique néphrétique : biologie en urgence ?",
    ["Créatininémie", "BU", "CRP", "Hémocultures si fièvre"],
    ["Rein", "Urgence"],
    "Biologie",
    "En urgence : BU (± ECBU), créatininémie (fonction rénale, avant imagerie injectée), CRP, NFS, ionogramme selon le contexte, hémocultures en cas de fièvre, β-hCG chez la femme. Le bilan métabolique de la lithiase ne se fait pas en urgence.",
    CFU, saisie=multiple("+Créatininémie", "+BU", "+CRP", "+Hémocultures si fièvre", "Calciurie des 24 h", "Analyse du calcul")))
C(Carte("lith-n2-cli1", "265-07", "signes", "Colique néphrétique simple", "truefalse", 2,
    "Colique néphrétique simple : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lombes", "Douleur"],
    "Clinique",
    "Douleur lombaire brutale, paroxystique, « frénétique », sans position antalgique, irradiant vers la fosse iliaque et les organes génitaux ; agitation ; signes digestifs (nausées, vomissements, arrêt du transit réflexe), signes urinaires ; l’examen abdominal reste rassurant ; apyrexie.",
    AFU, saisie=vrai_faux("V Pas de position antalgique | Soulagée en position fœtale", "V Irradiation vers les organes génitaux | Irradiation vers l’épaule", "V Arrêt du transit possible | Arrêt du transit : occlusion certaine")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("lith-r2-cpl1", "265-08", "prises-en-charge", "Colique néphrétique fébrile", "truefalse", 3,
    "Pyélonéphrite obstructive : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fièvre", "Obstacle"],
    "Urgence",
    "La pyélonéphrite obstructive est une urgence urologique avec risque de choc septique : antibiothérapie parentérale probabiliste et drainage des urines en urgence (sonde urétérale JJ ou néphrostomie). Pas de traitement du calcul en phase infectée.",
    AFU, saisie=vrai_faux("V Drainage urgent des urines | Drainage différé après antibiotique", "V Antibiotique parentéral | Antibiotique oral ambulatoire", "V Calcul traité après l’infection | Lithotritie en urgence")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("lith-u2-fdr1", "265-06", "etiologies", "Facteurs favorisant la lithiase", "multiple", 2,
    "Facteurs favorisant la lithiase urinaire ?",
    ["Faibles apports hydriques", "Apports excessifs en oxalate", "Excès de sel et de protéines animales", "Immobilisation prolongée"],
    ["Calcul", "Diurèse"],
    "Sursaturation",
    "Facteurs favorisants : faibles apports hydriques et pertes (chaleur, profession exposée) qui augmentent la concentration urinaire, apports excessifs en oxalate, sel, protéines animales et sucres, obésité, immobilisation prolongée (hypercalciurie), infections à germes uréasiques. Prévention : diurèse > 2 L avec boissons réparties sur le nycthémère, apports calciques normaux (un régime pauvre en calcium augmente l’oxalurie).",
    CFU, saisie=multiple("+Faibles apports hydriques", "+Apports excessifs en oxalate", "+Excès de sel et de protéines animales", "+Immobilisation prolongée", "Apports calciques normaux", "Hydratation abondante")))
C(Carte("lith-u2-typ1", "265-01", "maladies", "Types de calculs urinaires", "match", 2,
    "Associer chaque type de calcul à sa caractéristique.",
    ["Appariement"],
    ["Lithiase", "Radiographie"],
    "Composition",
    "Oxalate de calcium : ≈ 70 %, radio-opaque. Acide urique : radiotransparent, urines acides, dissous par alcalinisation. Struvite (phosphate ammoniaco-magnésien) : infection à germe uréasique (Proteus), calcul coralliforme. Cystine : maladie génétique. Analyse morpho-constitutionnelle du calcul et bilan métabolique guident la prévention.",
    CFU, saisie=appariement(("Oxalate de calcium", "Le plus fréquent"), ("Acide urique", "Radiotransparent"), ("Struvite", "Germe uréasique"), ("Cystine", "Maladie héréditaire"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("lith-w2-cli1", "265-09", "signes", "Autres présentations des calculs", "multiple", 3,
    "Présentations cliniques des calculs urinaires autres que la colique néphrétique ?",
    ["Douleurs lombaires sourdes", "Infections urinaires récidivantes", "Émission spontanée d’un calcul", "Insuffisance rénale si calculs bilatéraux"],
    ["Lithiase", "Rein"],
    "Formes",
    "Autres aspects : découverte fortuite, des douleurs lombaires sourdes, hématurie, infections urinaires récidivantes (calcul de struvite coralliforme, phosphate ammoniaco-magnésien, infection par germe uréasique), insuffisance rénale (calculs bilatéraux, rein unique), ou l’émission spontanée d’un calcul.",
    CFU, saisie=multiple("+Douleurs lombaires sourdes", "+Infections urinaires récidivantes", "+Émission spontanée d’un calcul", "+Insuffisance rénale si calculs bilatéraux", "Hémoptysie", "Ictère")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("lith-y2-bio1", "265-12", "biologie", "Bilan étiologique de lithiase", "multiple", 2,
    "Lithiase urinaire : bilan métabolique de première intention ?",
    ["Spectrophotométrie infrarouge", "Calciurie des 24 h", "pH urinaire du réveil"],
    ["Calcul", "Urine"],
    "Bilan",
    "Bilan : analyse morphoconstitutionnelle du calcul (spectrophotométrie infrarouge), sang (créatinine, calcium, phosphore, acide urique, glycémie), urines de 24 h (volume, calcium, urée, sodium, acide urique, créatinine) et urines du réveil (pH, densité, cristallurie) ; PTH si hypercalcémie.",
    CFU, saisie=multiple("+Spectrophotométrie infrarouge", "+Calciurie des 24 h", "+pH urinaire du réveil", "Scintigraphie osseuse", "Électromyogramme")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("lith-a3-bio1", "265-11", "biologie", "Colique néphrétique : bilan différé", "truefalse", 2,
    "Colique néphrétique, biologie en urgence : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lombaire", "Calcul"],
    "Urgence",
    "Colique néphrétique : bandelette urinaire, ECBU si fièvre ou leucocyturie, créatininémie (fonction rénale avant AINS et imagerie injectée), NFS-CRP, ionogramme selon le contexte, βhCG chez la femme. Le bilan métabolique de la lithiase ne se fait pas en urgence.",
    CFU, saisie=vrai_faux("V Créatininémie avant les AINS | Créatininémie inutile si douleur typique", "V Bilan métabolique différé | Bilan métabolique en urgence", "V βhCG chez la femme | βhCG après l’imagerie injectée")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("lith-b3-cn1", "265-07", "signes", "Colique néphrétique : examen", "truefalse", 2,
    "Colique néphrétique simple : examen du patient, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lithiase", "Lombes"],
    "Clinique",
    "Colique néphrétique simple : douleur lombaire brutale, unilatérale, irradiant vers la fosse iliaque et les organes génitaux externes, patient agité, « frénétique », sans position antalgique, avec signes digestifs (nausées, iléus réflexe) ; l’examen abdominal reste rassurant ; apyrexie, diurèse conservée.",
    AFU, saisie=vrai_faux("V Examen abdominal rassurant | Défense abdominale franche", "V Patient agité | Patient immobile", "V Signes digestifs fréquents | Signes digestifs absents")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("lith-c3-ca1", "265-06", "prises-en-charge", "Lithiase : apport calcique", "unique", 3,
    "Lithiase calcique : pourquoi ne pas restreindre le calcium alimentaire ?",
    ["Il augmente l’oxalurie"],
    ["Calcul", "Alimentation"],
    "Raison",
    "Facteurs favorisants : faibles apports hydriques, déshydratation, chaleur, sport intense qui augmentent la concentration urinaire, alimentation riche en sel, protéines animales, oxalates, sucres rapides, obésité, infections à germes uréasiques, profession exposée, antécédents personnels et familiaux de lithiase ; prévention : diurèse > 2 L avec boissons réparties sur le nycthémère ; un régime pauvre en calcium augmente l’oxalurie, donc apports calciques normaux.",
    AFU, saisie=unique("+Il augmente l’oxalurie", "Il augmente la calciurie", "Il favorise les infections urinaires", "Il augmente la diurèse nocturne")))
C(Carte("lith-c3-urea1", "265-06", "germes", "Calcul infectieux", "unique", 3,
    "Calcul de phosphate ammoniaco-magnésien : germe favorisant ?",
    ["Proteus mirabilis"],
    ["Calcul", "Infection"],
    "Germe",
    "Lithiases d’infection (struvite : phosphate ammoniaco-magnésien) : favorisées par les infections à germes uréasiques (Proteus mirabilis surtout, Klebsiella) qui alcalinisent les urines ; calculs coralliformes ; traitement urologique et antibiothérapie.",
    CFU, saisie=unique("+Proteus mirabilis", "Escherichia coli non uréasique", "Staphylococcus saprophyticus", "Enterococcus faecalis")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("lith-e3-pres1", "265-09", "signes", "Lithiase : formes compliquées", "multiple", 2,
    "Calcul urinaire : présentations hors colique néphrétique ?",
    ["Découverte fortuite", "Hématurie", "Infections urinaires récidivantes"],
    ["Rein", "Calcul"],
    "Présentations",
    "Autres présentations des calculs urinaires : découverte fortuite (imagerie), hématurie, infections urinaires récidivantes (calcul d’infection, struvite, Proteus), insuffisance rénale (obstacle bilatéral ou sur rein unique), douleurs lombaires sourdes, calcul coralliforme, expulsion d’un calcul.",
    AFU, saisie=multiple("+Découverte fortuite", "+Hématurie", "+Infections urinaires récidivantes", "Hypertension portale", "Hémoptysie")))
C(Carte("lith-e3-bil1", "265-12", "biologie", "Lithiase : urines de 24 h", "multiple", 2,
    "Lithiase : dosages sur la diurèse de 24 heures ?",
    ["Calciurie", "Natriurèse", "Volume de diurèse"],
    ["Rein", "Urines"],
    "Dosages",
    "Bilan étiologique d’une lithiase urinaire : analyse morpho-constitutionnelle du calcul (spectrophotométrie infrarouge), bilan sanguin (calcémie, phosphatémie, uricémie, créatinine, glycémie), urines de 24 h (volume, calcium, urée, sodium, acide urique, créatinine, citrate, oxalate), urines du réveil (pH, densité, cristallurie), imagerie (scanner sans injection).",
    CFU, saisie=multiple("+Calciurie", "+Natriurèse", "+Volume de diurèse", "Protéinurie de Bence Jones", "Glycosurie")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("lith-g3-cnc1", "265-05", "prises-en-charge", "Colique néphrétique simple : traitement", "multiple", 2,
    "Colique néphrétique simple : traitement ?",
    ["AINS en première intention", "Filtrer les urines"],
    ["Rein", "Douleur"],
    "Traitement",
    "Colique néphrétique simple : AINS (kétoprofène IV) en première intention, morphine si échec ou contre-indication, pas d’hyperhydratation ; filtration des urines (analyse du calcul), échographie ou scanner ; formes compliquées (fébrile, anurique, hyperalgique) : drainage urologique en urgence.",
    AFU, saisie=multiple("+AINS en première intention", "+Filtrer les urines", "Hyperhydratation", "Antibiotique probabiliste")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("lith-h3-prev1", "265-06", "prises-en-charge", "Lithiase : prévention", "multiple", 2,
    "Lithiase calcique : mesures préventives ?",
    ["Diurèse supérieure à 2 L par jour", "Apports calciques normaux", "Réduire le sel"],
    ["Rein", "Calcul"],
    "Prévention",
    "Prévention de la lithiase : diurèse > 2 L avec boissons réparties sur le nycthémère, apports calciques normaux (un régime pauvre en calcium augmente l’oxalurie), limiter sel, protéines animales et oxalates ; facteurs favorisants : profession exposée, chaleur, sport intense qui augmentent la concentration urinaire, anomalies anatomiques, antécédents familiaux ; struvite (phosphate ammoniaco-magnésien) favorisée par les germes uréasiques.",
    AFU, saisie=multiple("+Diurèse supérieure à 2 L par jour", "+Apports calciques normaux", "+Réduire le sel", "Régime pauvre en calcium", "Alimentation salée")))
C(Carte("lith-h3-cn1", "265-07", "signes", "Colique néphrétique simple : clinique", "multiple", 2,
    "Colique néphrétique simple : signes ?",
    ["Douleur lombaire unilatérale brutale", "Irradiation vers les organes génitaux", "Nausées associées"],
    ["Rein", "Calcul"],
    "Clinique",
    "Colique néphrétique simple : douleur lombaire unilatérale brutale, paroxystique, « frénétique », irradiant vers la fosse iliaque et les organes génitaux ; signes digestifs (nausées) et urinaires (pollakiurie) ; apyrexie, diurèse conservée.",
    AFU, saisie=multiple("+Douleur lombaire unilatérale brutale", "+Irradiation vers les organes génitaux", "+Nausées associées", "Fièvre à 39 °C", "Position antalgique immobile")))
C(Carte("lith-h3-bio1", "265-11", "biologie", "Colique néphrétique : biologie", "multiple", 2,
    "Colique néphrétique : examens biologiques en urgence ?",
    ["Bandelette urinaire", "Créatinine avant AINS", "Bêta-hCG chez la femme en âge de procréer"],
    ["Rein", "Urines"],
    "Biologie",
    "Colique néphrétique : bandelette urinaire (hématurie, leucocytes, nitrites), ECBU si positive, créatinine (fonction rénale avant AINS), bêta-hCG chez la femme en âge de procréer, NFS-CRP et ionogramme selon le contexte.",
    AFU, saisie=multiple("+Bandelette urinaire", "+Créatinine avant AINS", "+Bêta-hCG chez la femme en âge de procréer", "Lipasémie en première intention", "Troponine")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("lith-m3-def1", "265-05", "maladies", "Colique néphrétique : définition", "truefalse", 2,
    "Colique néphrétique : définition et causes, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Douleur"],
    "Définition",
    "La colique néphrétique est un syndrome douloureux lombo-abdominal aigu lié à la mise en tension brutale de la voie excrétrice urinaire en amont d’une obstruction, le plus souvent lithiasique ; autres causes à évoquer : caillot, nécrose papillaire, tumeur, compression extrinsèque, fibrose rétropéritonéale ; traitement : kétoprofène IV ; forme compliquée (fièvre, anurie, hyperalgie) : drainage urologique en urgence.",
    AFU, saisie=vrai_faux("V Mise en tension de la voie excrétrice | Inflammation du parenchyme rénal", "V Nécrose papillaire possible | Nécrose papillaire exclue par définition", "F Forme fébrile : AINS et surveillance | Forme fébrile : drainage en urgence")))
C(Carte("lith-ov2-cli1", "265-07", "signes", "Colique néphrétique : reconnaître", "unique", 2,
    "Douleur lombaire unilatérale brutale irradiant aux bourses, patient agité : diagnostic ?",
    ["Colique néphrétique"],
    ["Calcul", "Urine"],
    "Irradiation",
    "Colique néphrétique simple : douleur lombaire brutale, unilatérale, paroxystique, sans position antalgique (patient agité), irradiant vers la fosse iliaque et les organes génitaux externes, avec nausées, vomissements, pollakiurie, hématurie ; apyrexie et diurèse conservée.",
    CFU, saisie=unique("+Colique néphrétique", "Lumbago aigu", "Pyélonéphrite aiguë", "Torsion testiculaire")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("lith-n3-fav1", "265-06", "etiologies", "Lithiase urinaire : facteurs favorisants", "multiple", 2,
    "Lithiase urinaire : facteurs favorisants ?",
    ["Faible diurèse", "Régime pauvre en calcium", "Infection à germe uréasique", "Anomalie anatomique urinaire"],
    ["Calculs", "Rein"],
    "Facteurs",
    "Facteurs favorisants : faible diurèse (chaleur, profession exposée, sport intense qui augmentent la concentration urinaire), alimentation riche en sel et protéines animales ; un régime pauvre en calcium augmente l’oxalurie ; antécédents familiaux de lithiase ; anomalies anatomiques (syndrome de la jonction, rein en éponge) ; infections à germes uréasiques (phosphate ammoniaco-magnésien) ; prévention : diurèse > 2 L.",
    AFU, saisie=multiple("+Faible diurèse", "+Régime pauvre en calcium", "+Infection à germe uréasique", "+Anomalie anatomique urinaire", "Boissons abondantes réparties", "Diurèse supérieure à 2 litres par jour")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("lith-o3-def1", "265-05", "maladies", "Colique néphrétique : définition", "truefalse", 2,
    "Colique néphrétique : définition, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Douleur"],
    "Définition",
    "La colique néphrétique est un syndrome douloureux lombo-abdominal aigu lié à la mise en tension brutale de la voie excrétrice urinaire en amont d’une obstruction, quelle qu’en soit la cause : lithiase surtout, mais aussi caillot, nécrose papillaire, tumeur, compression extrinsèque (fibrose rétropéritonéale, tumeur pelvienne) qui doivent être évoquées ; traitement : AINS (kétoprofène IV) en première intention, morphine si échec.",
    AFU, saisie=vrai_faux("V Mise en tension de la voie excrétrice | Inflammation du parenchyme rénal", "V Compression extrinsèque possible | Cause lithiasique exclusive", "F Morphine en première intention | AINS en première intention")))
C(Carte("lith-o3-cli1", "265-07", "signes", "Colique néphrétique simple : clinique", "multiple", 2,
    "Colique néphrétique simple : éléments cliniques ?",
    ["Douleur sans position antalgique", "Irradiation vers les organes génitaux", "Agitation", "Hématurie"],
    ["Lombes", "Urines"],
    "Clinique",
    "Colique néphrétique simple : douleur lombaire unilatérale brutale, intense, « frénétique », sans position antalgique, irradiant vers la fosse iliaque et les organes génitaux externes ; agitation, nausées, vomissements, iléus réflexe, signes urinaires (pollakiurie, hématurie) ; apyrexie, diurèse conservée, pas de terrain particulier (forme simple).",
    AFU, saisie=multiple("+Douleur sans position antalgique", "+Irradiation vers les organes génitaux", "+Agitation", "+Hématurie", "Fièvre à 39 °C", "Défense abdominale généralisée")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("lith-q3-frp1", "265-05", "etiologies", "Colique néphrétique : fibrose rétropéritonéale", "unique", 2,
    "Obstacle urétéral par gangue fibreuse péri-aortique : diagnostic ?",
    ["Fibrose rétropéritonéale"],
    ["Uretère", "Lombes"],
    "Cause",
    "Colique néphrétique : syndrome douloureux lombo-abdominal aigu lié à la mise en tension brutale de la voie excrétrice par un obstacle, le plus souvent lithiasique ; causes non lithiasiques à évoquer : caillot, nécrose papillaire, compression extrinsèque (tumeur, fibrose rétropéritonéale, grossesse), sténose de la jonction.",
    AFU, saisie=unique("+Fibrose rétropéritonéale", "Lithiase urique", "Nécrose papillaire", "Tumeur de la voie excrétrice")))

# --- couverture 2026-12 (vague 50) ---

# --- questions nouvelles v69 ---
C(Carte("v69-265-01", "265-14", "seuils", "Boire contre les calculs", "unique", 3,
    "Calculs urinaires : quelle diurèse viser chaque jour ?",
    ["Plus de 2 litres"],
    ["Boissons réparties", "Même la nuit"],
    "Urines claires",
    "Diluer les urines est la mesure la plus efficace : boire assez pour uriner plus de 2 litres par jour, quel que soit le type de calcul.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Plus de 2 litres", "500 mL", "1 litre", "5 litres")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-265-01", "265-08", "imagerie", "Colique néphrétique", "unique", 4,
    "Colique néphrétique fébrile : quel examen d’imagerie en urgence ?",
    ["Scanner sans injection"],
    ["Dilatation", "Uroscanner si besoin"],
    "Exploration",
    "Le scanner sans injection confirme calcul et dilatation ; échographie chez la femme enceinte.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Scanner sans injection", "Artériographie rénale", "Cystoscopie", "Scintigraphie rénale")))
C(Carte("v70-265-02", "265-14", "medicaments", "Lithiase urinaire", "unique", 4,
    "Colique néphrétique : que conseiller sur les boissons pendant la crise ?",
    ["Boire selon la soif"],
    ["Cure de diurèse plus tard", "Douleur"],
    "Traitement",
    "L’hyperhydratation pendant la crise n’aide pas et peut majorer la douleur.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Boire selon la soif", "Boire trois litres d’un coup", "Ne rien boire du tout", "Boire de l’eau gazeuse seulement")))
C(Carte("v70-265-03", "265-14", "medicaments", "Lithiase urinaire", "unique", 5,
    "Lithiase d’acide urique : comment dissoudre les calculs ?",
    ["Alcaliniser les urines"],
    ["Bicarbonate ou citrate", "pH 6,5 à 7"],
    "Traitement",
    "L’acide urique précipite en milieu acide : eau de Vichy, citrate, bicarbonate.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Alcaliniser les urines", "Acidifier les urines", "Donner du jus de cranberry", "Concentrer les urines")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-265-04", "265-08", "signes", "Colique néphrétique", "unique", 7,
    "Colique néphrétique et anurie : quel terrain évoquer ?",
    ["Rein unique"],
    ["Obstacle sur le seul rein utile", "Drainage"],
    "Risque",
    "L’obstacle bilatéral est l’autre possibilité.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Rein unique", "Rein en éponge", "Vessie neurologique", "Double uretère")))
C(Carte("v70-265-05", "265-14", "prises-en-charge", "Lithiase", "unique", 6,
    "Lithiase d’oxalate : quels aliments limiter ?",
    ["Épinards, chocolat, rhubarbe"],
    ["Oxalurie", "Garder le calcium"],
    "Nutrition",
    "Réduire le calcium augmente l’oxalurie.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Épinards, chocolat, rhubarbe", "Courgette, concombre, laitue", "Lait, yaourt, fromage", "Pomme, poire, raisin")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-265-06", "265-11", "biologie", "Lithiase urinaire", "unique", 7,
    "Colique néphrétique : quelle bandelette doit faire craindre l’infection ?",
    ["Nitrites positifs"],
    ["Fièvre, frissons", "Dérivation urgente"],
    "Biologie",
    "Bandelette négative : n’exclut pas.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Nitrites positifs", "Sang positif", "Glucose positif", "Protéines en traces")))
C(Carte("v70-265-07", "265-11", "biologie", "Lithiase urinaire", "unique", 7,
    "Colique néphrétique : quelle fréquence de l’hématurie microscopique ?",
    ["≈ 85 %"],
    ["Absente : diagnostic possible", "Bandelette"],
    "Biologie",
    "N’est ni sensible ni spécifique.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+≈ 85 %", "≈ 5 %", "≈ 20 %", "100 %")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-265-08", "265-01", "etiologies", "Lithiase", "unique", 7,
    "Calcul urinaire : quelle récidive à cinq ans sans prévention ?",
    ["≈ 50 %"],
    ["Boire plus de 2 L", "Enquête alimentaire"],
    "Étiologie",
    "Diurèse > 2 L/j.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Lithiase urinaire, bilan métabolique", "https://www.cuen.fr"), saisie=unique("+≈ 50 %", "≈ 1 %", "≈ 100 %", "≈ 5 %")))
C(Carte("v70-265-09", "265-01", "etiologies", "Lithiase", "unique", 7,
    "Calculs d’acide urique : quel pH urinaire les favorise ?",
    ["< 5,5"],
    ["Diabète de type 2, obésité", "Alcalinisation"],
    "Seuil",
    "Radiotransparents.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Lithiase urinaire, bilan métabolique", "https://www.cuen.fr"), saisie=unique("+< 5,5", "> 7,5", "7", "> 8")))
C(Carte("v70-265-10", "265-09", "complications", "Calculs urinaires", "unique", 7,
    "Calcul négligé : quelle fistule ou lésion rénale peut-il provoquer ?",
    ["Atrophie du rein"],
    ["Obstruction chronique silencieuse", "Hydronéphrose"],
    "Complication",
    "Scintigraphie : fonction résiduelle.",
    ("Collège français des urologues (CFU) · Référentiel, item 265 Lithiase urinaire", "https://www.urofrance.org"), saisie=unique("+Atrophie du rein", "Tumeur du testicule", "Diabète insipide", "Polykystose")))
C(Carte("v70-265-11", "265-12", "biologie", "Lithiase urinaire", "unique", 7,
    "Recueil des urines de 24 heures : quand le faire après une colique ?",
    ["À distance, plus de 6 semaines"],
    ["Alimentation habituelle", "Calcul analysé avant"],
    "Biologie",
    "Un jour travaillé et un dimanche.",
    ("Collège français des urologues (CFU) · Référentiel, item 265 Lithiase urinaire", "https://www.urofrance.org"), saisie=unique("+À distance, plus de 6 semaines", "Pendant la crise", "Le jour même", "Avant le sondage")))
C(Carte("v70-265-12", "265-13", "etiologies", "Lithiase urinaire", "unique", 7,
    "Calculs, hypercalciurie et calcémie normale : quelle cause est la plus fréquente ?",
    ["Idiopathique"],
    ["Réduire sel et protéines", "Thiazidique possible"],
    "Étiologie",
    "Calcium alimentaire normal.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Lithiase urinaire, bilan métabolique", "https://www.cuen.fr"), saisie=unique("+Idiopathique", "Hyperparathyroïdie", "Sarcoïdose", "Myélome")))
C(Carte("v70-265-13", "265-13", "sante-publique", "Lithiase urinaire", "unique", 7,
    "Calculs d’oxalate de calcium : que faire des laitages ?",
    ["En garder un apport normal"],
    ["800 à 1 000 mg de calcium par jour", "Boire 2 L"],
    "Santé publique",
    "Les supprimer augmente l’oxalurie.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Lithiase urinaire, bilan métabolique", "https://www.cuen.fr"), saisie=unique("+En garder un apport normal", "Les supprimer", "Les doubler", "Les remplacer par du soja")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-265-14", "265-02", "sante-publique", "Lithiase urinaire", "unique", 7,
    "Calcul : quelle diurèse minimale conseiller ?",
    ["2 L par jour"],
    ["Boire la nuit aussi", "Urines claires"],
    "Durée",
    "Apports ≈ 2,5 L.",
    ("Collège français des urologues (CFU) · Référentiel, item 265 Lithiase urinaire", "https://www.urofrance.org"), saisie=unique("+2 L par jour", "500 mL par jour", "1 L", "5 L")))
C(Carte("v70-265-15", "265-04", "mecanismes", "Lithiase urinaire", "unique", 7,
    "Quel régime favorise paradoxalement les calculs d’oxalate ?",
    ["Pauvre en calcium"],
    ["Plus d’oxalate absorbé", "Apport normal : 1 g/j"],
    "Nutrition",
    "Limiter sel et protéines animales.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Lithiase urinaire, bilan métabolique", "https://www.cuen.fr"), saisie=unique("+Pauvre en calcium", "Pauvre en oxalate", "Pauvre en sel", "Riche en citrate")))
C(Carte("v71-265-01", "265-02", "sante-publique", "Lithiase et saisons", "unique", 5,
    "Coliques néphrétiques : quelle saison favorise les crises ?",
    ["Été"],
    ["Chaleur", "Urines concentrées"],
    "Saison",
    "La sueur réduit la diurèse et concentre les urines. Il faut boire assez pour uriner deux litres par jour.",
    ("Collège français des urologues (CFU) · Référentiel, item 265 Lithiase urinaire", "https://www.urofrance.org"), saisie=unique("+Été", "Printemps", "Automne", "Hiver")))
C(Carte("v71-265-02", "265-02", "etiologies", "Facteurs de risque", "unique", 6,
    "Quel trouble métabolique fréquent favorise les calculs d’acide urique ?",
    ["Diabète de type 2"],
    ["Urines acides", "Surpoids"],
    "Trouble",
    "L’insulinorésistance rend les urines acides, où l’acide urique précipite. Alcaliniser les urines dissout ces calculs.",
    ("Collège français des urologues (CFU) · Référentiel, item 265 Lithiase urinaire", "https://www.urofrance.org"), saisie=unique("+Diabète de type 2", "Hypothyroïdie", "Hémophilie", "Hypocalcémie")))
C(Carte("v71-265-03", "265-14", "prises-en-charge", "Boire pour prévenir", "unique", 3,
    "Récidive de calculs : quel volume d’urines par jour prévenir ?",
    ["Plus de 2 litres"],
    ["Urines claires", "Répartir jour et nuit"],
    "Volume",
    "Cela demande environ 2,5 litres de boissons, y compris au coucher.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Plus de 2 litres", "Moins de 1 litre", "Environ 1,2 litre", "Plus de 6 litres")))
C(Carte("v71-265-04", "265-14", "prises-en-charge", "Eau pendant la crise", "unique", 4,
    "Colique néphrétique en cours : faut-il forcer les boissons ?",
    ["Non, boire selon la soif"],
    ["Pression en amont", "Pas de restriction"],
    "Conseil",
    "Forcer les boissons n’expulse pas le calcul et peut augmenter la douleur.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Non, boire selon la soif", "Oui, 4 litres par jour", "Non, restriction stricte", "Oui, eau gazeuse seulement")))
C(Carte("v71-265-05", "265-14", "medicaments", "Calcul dissous", "unique", 6,
    "Calcul transparent à la radiographie, pH urinaire à 5 : quel traitement le dissout ?",
    ["Alcalinisation des urines"],
    ["Acide urique", "pH visé 6,5 à 7"],
    "Traitement",
    "Bicarbonate ou citrate de potassium. C’est le seul calcul qu’un médicament simple dissout.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Alcalinisation des urines", "Acidification des urines", "Restriction en eau", "Calcium à forte dose")))
C(Carte("v71-265-06", "265-14", "prises-en-charge", "Aliments à oxalate", "unique", 5,
    "Calculs d’oxalate de calcium : quels aliments très riches réduire ?",
    ["Épinards, chocolat, rhubarbe"],
    ["Garder un apport normal en calcium", "Thé fort"],
    "Aliments",
    "Supprimer les laitages augmente l’absorption d’oxalate : on garde 800 à 1 000 mg de calcium.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Épinards, chocolat, rhubarbe", "Lait, yaourt, fromage", "Riz, pâtes, pain", "Pommes, poires, bananes")))
C(Carte("v71-265-07", "265-02", "etiologies", "Chaleur et calculs", "unique", 3,
    "Quel état lié à la chaleur concentre les urines et forme des calculs ?",
    ["Déshydratation"],
    ["Urines rares et foncées", "Pays chauds"],
    "Mécanisme",
    "Cuisiniers, maçons et soudeurs sont exposés toute l’année.",
    ("Collège français des urologues (CFU) · Référentiel, item 265 Lithiase urinaire", "https://www.urofrance.org"), saisie=unique("+Déshydratation", "Alimentation froide", "Vitamine C", "Baignade")))
C(Carte("v71-265-08", "265-14", "medicaments", "Calcul fondu", "unique", 4,
    "Quel calcul peut fondre avec du bicarbonate ou du citrate ?",
    ["Acide urique"],
    ["Transparent aux rayons", "pH à 6,5"],
    "Calcul",
    "On boit beaucoup et on contrôle le pH à la bandelette.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Acide urique", "Oxalate de calcium", "Phosphate de calcium", "Struvite")))
C(Carte("v71-265-09", "265-14", "biologie", "Calcul invisible en radio", "unique", 4,
    "Quelle substance forme les calculs radiotransparents ?",
    ["Acide urique"],
    ["Urines acides", "Visible au scanner"],
    "Substance",
    "Ils peuvent fondre quand on élève le pH des urines.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Acide urique", "Oxalate de calcium", "Phosphate de calcium", "Struvite")))
C(Carte("v71-265-10", "265-14", "medicaments", "Citrate au long cours", "unique", 6,
    "Quel effet du citrate de potassium prévient les calculs uriques ?",
    ["Alcalinisation des urines"],
    ["pH visé 6,5 à 7", "Bandelettes à domicile"],
    "Effet",
    "Au-dessus de pH 6, les cristaux d’urate ne se forment plus.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Alcalinisation des urines", "Acidification des urines", "Baisse de la diurèse", "Fuite de calcium")))
C(Carte("v71-265-11", "265-02", "mecanismes", "Chaleur au travail", "unique", 4,
    "Pourquoi cuisiniers et fondeurs font-ils plus de calculs urinaires ?",
    ["Déshydratation"],
    ["Sueurs abondantes", "Urines foncées"],
    "Mécanisme",
    "Boire assez pour uriner plus de deux litres par jour les protège.",
    ("Collège français des urologues (CFU) · Référentiel, item 265 Lithiase urinaire", "https://www.urofrance.org"), saisie=unique("+Déshydratation", "Station debout", "Inhalation de fumées", "Manque de sommeil")))
C(Carte("v71-265-12", "265-02", "etiologies", "Urines trop acides", "unique", 6,
    "Quelle maladie métabolique acidifie les urines par insulinorésistance ?",
    ["Diabète de type 2"],
    ["Surpoids", "Calculs d’urate"],
    "Maladie",
    "Le rein produit moins d’ammoniaque et le pH baisse.",
    ("Collège français des urologues (CFU) · Référentiel, item 265 Lithiase urinaire", "https://www.urofrance.org"), saisie=unique("+Diabète de type 2", "Diabète insipide", "Hyperthyroïdie", "Maladie de Wilson")))
C(Carte("v71-265-13", "265-06", "etiologies", "Pas assez d’eau", "unique", 2,
    "Calculs plus fréquents l’été : quelle est l’explication ?",
    ["Déshydratation"],
    ["Urines concentrées", "Cuisiniers et chauffeurs"],
    "Explication",
    "Boire pour uriner deux litres par jour.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Déshydratation", "Lumière du soleil", "Manque de sommeil", "Excès de fruits")))
C(Carte("v71-265-14", "265-06", "mecanismes", "Garder ses laitages", "unique", 6,
    "Supprimer les laitages en cas de calculs : pourquoi est-ce une erreur ?",
    ["Il augmente l’oxalurie"],
    ["Oxalate libre absorbé", "Apport normal conseillé"],
    "Motif",
    "Le calcium des repas retient l’oxalate dans l’intestin.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Il augmente l’oxalurie", "Il fait baisser la diurèse", "Il acidifie le sang", "Il abaisse l’uricémie")))
C(Carte("v71-265-15", "265-06", "germes", "Calcul corallien", "unique", 4,
    "Calcul corallien et urines alcalines : quelle bactérie ?",
    ["Proteus mirabilis"],
    ["Uréase", "pH supérieur à 7"],
    "Germe",
    "On retire tout le calcul, sinon l’infection revient.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Proteus mirabilis", "Escherichia coli", "Enterococcus faecalis", "Streptococcus agalactiae")))
C(Carte("v71-265-16", "265-11", "biologie", "Un rein à vérifier avant l’AINS", "unique", 1,
    "Crise néphrétique : pourquoi attendre le résultat de la créatinine ?",
    ["Choisir les AINS en sécurité"],
    ["Morphine sinon", "Rein unique"],
    "But",
    "En cas d’insuffisance rénale, on préfère la morphine.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Choisir les AINS en sécurité", "Dater le calcul", "Prédire la taille", "Connaître sa composition")))
C(Carte("v71-265-17", "265-11", "biologie", "Une bandelette qui change tout", "unique", 1,
    "Colique néphrétique et frissons : quel résultat urinaire fait craindre le sepsis ?",
    ["Nitrites positifs"],
    ["Drainage urgent", "ECBU"],
    "Résultat",
    "Une infection sur obstacle se draine en urgence.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Nitrites positifs", "Sang +++", "Glucose +", "pH acide")))
C(Carte("v71-265-18", "265-11", "biologie", "Presque toujours du sang", "unique", 2,
    "Crise de colique néphrétique : combien de patients ont des hématies urinaires ?",
    ["≈ 85 %"],
    ["Absence non rassurante", "Bandelette"],
    "Fréquence",
    "Son absence n’élimine donc pas le diagnostic.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+≈ 85 %", "≈ 5 %", "≈ 20 %", "≈ 40 %")))
C(Carte("v71-265-19", "265-07", "maladies", "Trois mots au tri des urgences", "unique", 1,
    "Agitation, douleur du flanc, hématurie microscopique : quelle cause ?",
    ["Colique néphrétique"],
    ["Pas de position antalgique", "Apyrexie"],
    "Cause",
    "Le calcul le plus fréquent est fait d’oxalate de calcium.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Colique néphrétique", "Pyélonéphrite aiguë", "Appendicite rétrocæcale", "Fissuration d’un anévrisme aortique")))
C(Carte("v71-265-20", "265-07", "mecanismes", "Un ventre qui gonfle", "unique", 2,
    "Colique néphrétique avec ballonnement et arrêt des gaz : quel mécanisme ?",
    ["Iléus réflexe"],
    ["Abdomen souple", "Résolutif avec la douleur"],
    "Mécanisme",
    "Il cède quand la douleur est traitée.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Iléus réflexe", "Bride postopératoire", "Volvulus du sigmoïde", "Péritonite localisée")))
C(Carte("v71-265-21", "265-09", "germes", "Des urines qui virent à l’alcalin", "unique", 2,
    "pH urinaire à 8 et volumineux calculs récidivants : quel germe suspecter ?",
    ["Proteus"],
    ["Uréase", "Phosphate ammoniaco-magnésien"],
    "Germe",
    "Son uréase libère de l’ammoniac.",
    ("Collège français des urologues (CFU) · Référentiel, item 265 Lithiase urinaire", "https://www.urofrance.org"), saisie=unique("+Proteus", "Escherichia coli", "Entérocoque", "Staphylocoque saprophyte")))
C(Carte("v71-265-22", "265-09", "complications", "Silencieux et destructeur", "unique", 2,
    "Obstruction lithiasique ancienne et indolore : que risque le parenchyme ?",
    ["Atrophie du rein"],
    ["Cortex aminci", "Fonction perdue sans douleur"],
    "Conséquence",
    "Une scintigraphie chiffre la fonction restante.",
    ("Collège français des urologues (CFU) · Référentiel, item 265 Lithiase urinaire", "https://www.urofrance.org"), saisie=unique("+Atrophie du rein", "Hypertrophie du parenchyme", "Rupture de la rate", "Torsion du pédicule")))
C(Carte("v71-265-23", "265-01", "biologie", "Le plus banal des cailloux", "unique", 1,
    "Whewellite et weddellite : quel composé chimique forme ces cristaux ?",
    ["Oxalate de calcium"],
    ["Radio-opaque", "Environ 70 % des cas"],
    "Composé",
    "La whewellite est monohydratée, la weddellite dihydratée.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Lithiase urinaire, bilan métabolique", "https://www.cuen.fr"), saisie=unique("+Oxalate de calcium", "Acide urique", "Cystine", "Phosphate ammoniaco-magnésien")))
C(Carte("v71-265-24", "265-01", "mecanismes", "Du minéral et du ciment", "unique", 2,
    "De quoi est faite une pierre urinaire vue au microscope ?",
    ["Cristaux et matrice organique"],
    ["Minéral majoritaire", "Protéines en ciment"],
    "Composition",
    "La matrice protéique représente quelques pour cent du poids.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Lithiase urinaire, bilan métabolique", "https://www.cuen.fr"), saisie=unique("+Cristaux et matrice organique", "Graisses et cholestérol", "Fibrine et globules rouges", "Collagène et cartilage")))
C(Carte("v71-265-25", "265-01", "prises-en-charge", "Pourquoi chercher une cause", "unique", 1,
    "À quoi sert le bilan métabolique d’un patient lithiasique ?",
    ["Prévenir les récidives"],
    ["À distance de la crise", "Analyse du calcul comprise"],
    "But",
    "Il guide les conseils de boisson et d’alimentation.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Lithiase urinaire, bilan métabolique", "https://www.cuen.fr"), saisie=unique("+Prévenir les récidives", "Dissoudre les calculs présents", "Choisir l’antalgique", "Fixer la date de chirurgie")))
C(Carte("v71-265-26", "265-01", "sante-publique", "Une fois sur combien ?", "unique", 2,
    "Calcul expulsé, aucune mesure diététique : quelle part des patients rechute en cinq ans ?",
    ["≈ 50 %"],
    ["Risque sans prévention", "Boissons abondantes protectrices"],
    "Fréquence",
    "Boire plus de deux litres par jour réduit nettement ce risque.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Lithiase urinaire, bilan métabolique", "https://www.cuen.fr"), saisie=unique("+≈ 50 %", "≈ 2 %", "≈ 10 %", "≈ 95 %")))
C(Carte("v71-265-27", "265-01", "seuils", "Des urines trop acides", "unique", 2,
    "Quel pH des urines fait précipiter l’acide urique ?",
    ["< 5,5"],
    ["Calcul radiotransparent", "Syndrome métabolique"],
    "pH",
    "L’alcalinisation peut dissoudre ces calculs.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Lithiase urinaire, bilan métabolique", "https://www.cuen.fr"), saisie=unique("+< 5,5", "> 7,5", "> 6,5", "≈ 8")))
C(Carte("v71-265-28", "265-08", "prises-en-charge", "Ouvrir la voie au pus", "unique", 1,
    "Rein obstrué et infecté : quel geste prime sur l’ablation du calcul ?",
    ["Drainage urinaire urgent"],
    ["Hémocultures et ECBU avant", "Antibiotique associé"],
    "Geste",
    "Le calcul est traité à distance de l’infection.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Drainage urinaire urgent", "Lithotritie extracorporelle immédiate", "Néphrectomie d’emblée", "Boissons abondantes")))
C(Carte("v71-265-29", "265-08", "prises-en-charge", "Deux façons de dériver", "unique", 2,
    "Dérivation d’un rein infecté obstrué : par quelles techniques ?",
    ["Sonde JJ ou néphrostomie"],
    ["Voie basse ou percutanée", "Calcul laissé en place"],
    "Techniques",
    "Le choix dépend de l’anatomie et du plateau technique.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Sonde JJ ou néphrostomie", "Sonde vésicale ou étui pénien", "Urétéroscopie ou laser", "Cystostomie ou néphrectomie")))
C(Carte("v71-265-30", "265-08", "imagerie", "Voir la pierre tout de suite", "unique", 1,
    "Fièvre et colique néphrétique : quelle imagerie situe l’obstacle le plus vite ?",
    ["Scanner sans injection"],
    ["Aucune toxicité rénale", "Sensible aux petits calculs"],
    "Imagerie",
    "L’injection est réservée au doute diagnostique ou à un abcès.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Scanner sans injection", "Urographie intraveineuse", "Cliché d’abdomen seul", "IRM avec gadolinium")))
C(Carte("v71-265-31", "265-01", "maladies", "La pierre et le terrain", "unique", 2,
    "Vocabulaire urologique : que désigne chacun des mots « lithiase » et « calcul » ?",
    ["Lithiase maladie, calcul concrétion"],
    ["Terrain d’un côté", "Objet de l’autre"],
    "Termes",
    "Traiter la pierre ne traite pas la cause.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Lithiase urinaire, bilan métabolique", "https://www.cuen.fr"), saisie=unique("+Lithiase maladie, calcul concrétion", "Lithiase concrétion, calcul maladie", "Lithiase infection, calcul tumeur", "Lithiase douleur, calcul fièvre")))
C(Carte("v71-265-32", "265-10", "imagerie", "Des cailloux visibles", "unique", 2,
    "Surveillance d’une lithiase par cliché sans préparation : quelles pierres peut-on suivre ?",
    ["Les calculs radio-opaques"],
    ["Oxalate de calcium", "Faible coût"],
    "Type de pierre",
    "L’acide urique, transparent aux rayons X, se suit en échographie ou au scanner.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Les calculs radio-opaques", "Les calculs d’acide urique", "Les calculs de xanthine", "Les calculs d’indinavir")))
C(Carte("v71-265-33", "265-10", "prises-en-charge", "Le bon conseil au mauvais moment", "unique", 2,
    "Lithiase urinaire : quel ancien conseil est abandonné au plus fort de la douleur ?",
    ["Boire abondamment pendant la crise"],
    ["Pression dans les cavités", "Douleur majorée"],
    "Conseil",
    "On boit selon la soif, puis on vise 2 litres d’urines par jour hors crise.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Boire abondamment pendant la crise", "Répartir les boissons sur 24 heures", "Filtrer les urines", "Éviter les sodas sucrés")))
C(Carte("v71-265-34", "265-10", "imagerie", "Sans attendre l’écho", "unique", 2,
    "Homme de 40 ans avec colique néphrétique : quelle imagerie en première intention ?",
    ["Un scanner sans injection"],
    ["Faible dose", "Taille de la pierre"],
    "Examen",
    "La femme enceinte et l’enfant ont d’abord une échographie.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Un scanner sans injection", "Un uroscanner avec temps tardif", "Une urographie intraveineuse", "Une IRM pelvienne")))
C(Carte("v71-265-35", "265-14", "medicaments", "Des pierres qui fondent", "unique", 2,
    "Prise en charge de la lithiase urinaire : qu’est-ce qui est dissous par alcalinisation ?",
    ["Les calculs d’acide urique"],
    ["pH > 6,5", "Radiotransparents"],
    "Cible",
    "Les autres types ne fondent pas.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Les calculs d’acide urique", "Les calculs de cystine seuls", "Les calculs d’oxalate", "Les calculs infectieux")))
C(Carte("v71-265-36", "265-14", "medicaments", "Aider la descente", "unique", 2,
    "Lithiase et tamsulosine : dans quel cas la prescrire ?",
    ["Un calcul distal de 5-10 mm"],
    ["Bas uretère", "Hors AMM"],
    "Indication",
    "Les plus petits passent seuls.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Un calcul distal de 5-10 mm", "Un calcul coralliforme", "Une colique avec fièvre", "Un calcul caliciel asymptomatique")))
C(Carte("v71-265-37", "265-13", "etiologies", "Rien dans le sang", "unique", 7,
    "Hypercalciurie familiale, PTH et calcémie normales : quelle étiquette ?",
    ["Idiopathique"],
    ["Terrain familial", "Thiazidique possible"],
    "Étiquette",
    "C’est la première cause de lithiase calcique.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Lithiase urinaire, bilan métabolique", "https://www.cuen.fr"), saisie=unique("+Idiopathique", "Paranéoplasique", "Médicamenteuse", "Granulomateuse")))
C(Carte("v71-265-38", "265-13", "prises-en-charge", "Un fromage innocent", "unique", 7,
    "Lithiase oxalocalcique : que répondre au patient qui supprime les laitages ?",
    ["En garder un apport normal"],
    ["Trois portions par jour", "Oxalate absorbé"],
    "Conseil",
    "Sans calcium au repas, l’intestin absorbe plus d’oxalate.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Lithiase urinaire, bilan métabolique", "https://www.cuen.fr"), saisie=unique("+En garder un apport normal", "Les remplacer par du sel", "Doubler les épinards", "Boire moins le soir")))
C(Carte("v71-265-39", "265-12", "prises-en-charge", "Laisser passer l’orage", "unique", 6,
    "Calcul récidivant : quand recueillir les urines de 24 heures après la crise ?",
    ["Attendre plus de 6 semaines"],
    ["Alimentation habituelle", "Loin de la colique"],
    "Conduite",
    "Le jeûne et la douleur fausseraient les résultats.",
    ("Collège français des urologues (CFU) · Référentiel, item 265 Lithiase urinaire", "https://www.urofrance.org"), saisie=unique("+Attendre plus de 6 semaines", "Attendre 24 heures", "Attendre l’opération", "Attendre dix ans")))
C(Carte("v71-265-40", "265-05", "etiologies", "Un rouge qui bouche", "unique", 5,
    "Colique néphrétique après une hématurie macroscopique : quelle cause sans calcul ?",
    ["Caillot"],
    ["Tumeur ou biopsie rénale", "Uroscanner"],
    "Cause",
    "Une nécrose papillaire est une autre cause.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Caillot", "Polype du col", "Spasme urétral", "Reflux")))
C(Carte("v71-265-41", "265-05", "etiologies", "Un morceau de rein", "unique", 5,
    "Drépanocytaire ou diabétique, colique néphrétique sans calcul : quelle cause ?",
    ["Nécrose papillaire"],
    ["Fragment détaché", "Abus d’antalgiques aussi"],
    "Cause",
    "Une compression extrinsèque ou un caillot sont d’autres causes.",
    ("Comité lithiase de l’AFU 2022 · Recommandations sur la prise en charge des calculs ; SFMU-AFU, colique néphrétique de l’adulte", "https://www.urofrance.org"), saisie=unique("+Nécrose papillaire", "Angiomyolipome", "Kyste simple", "Rein en fer à cheval")))
