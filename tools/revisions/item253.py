"""Item 253 · Obésité de l’enfant et de l’adulte."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

HAS = ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr")
HASE = ("HAS · Surpoids et obésité de l’enfant et de l’adolescent, 2022", "https://www.has-sante.fr")
HASB = ("HAS · Obésité : prise en charge chirurgicale chez l’adulte, 2009 (actualisée 2024)", "https://www.has-sante.fr")
OMS = ("OMS · Obésité et surpoids, aide-mémoire", "https://www.who.int/fr/news-room/fact-sheets/detail/obesity-and-overweight")
COL = ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 253", "https://www.sfendocrino.org")

LOT = Lot(items=[253], theme={253: "endo"}, icone={253: "metabolism"}, etiquette={253: "Obésité"})
C = LOT.cartes.append

C(Carte("obes-epid", "253-01", "sante-publique", "Prévalence en France", "slider", 3,
    "Prévalence de l’obésité chez l’adulte en France ?",
    ["17 %"],
    ["Enquête Obépi 2020", "Gradient social"],
    "Un adulte sur six",
    "En France, environ 17 % des adultes sont obèses (enquête Obépi-Roche 2020) et près de la moitié sont en surpoids ou obèses. La prévalence augmente, surtout pour les obésités sévères, avec un fort gradient social (plus fréquente chez les plus défavorisés). Chez l’enfant, environ 4 % sont obèses et 17 % en surpoids.",
    COL, saisie=curseur("Prévalence (%)", 17, 0, 50, 1, "%")))
C(Carte("obes-enjeux", "253-01", "sante-publique", "Enjeux de l’obésité", "multi", 2,
    "Enjeux de santé publique de l’obésité ?",
    ["Maladie chronique, morbi-mortalité, inégalités sociales, stigmatisation"],
    ["Coût", "Grossophobie"],
    "Statut",
    "L’obésité est une maladie chronique évolutive : surmortalité (cardiovasculaire, cancers), morbidité (diabète de type 2, apnées du sommeil, arthrose), handicap, coût pour la société, forte inégalité sociale, et stigmatisation (y compris par les soignants) qui aggrave la prise en charge.",
    OMS, saisie=multiple("+Maladie chronique évolutive", "+Gradient social", "+Stigmatisation", "+Surmortalité cardiovasculaire", "Maladie rare", "Prévalence en baisse")))
C(Carte("obes-imc", "253-02", "seuils", "Classes d’IMC", "match", 1,
    "Associe chaque intervalle d’IMC à sa classe chez l’adulte.",
    ["25-30 surpoids, 30-35 grade I, 35-40 grade II, ≥ 40 grade III"],
    ["kg/m²", "OMS"],
    "IMC",
    "IMC = poids (kg) / taille² (m²). Chez l’adulte : 18,5 à 25 normal ; 25 à 30 surpoids ; 30 à 35 obésité de grade I (modérée) ; 35 à 40 grade II (sévère) ; 40 ou plus grade III (morbide ou massive). Le tour de taille complète l’évaluation (obésité abdominale si ≥ 94 cm chez l’homme et ≥ 80 cm chez la femme selon l’IDF, ou > 102 et > 88 cm selon le NCEP).",
    OMS, saisie=appariement(("IMC 25 à 30", "Surpoids"), ("IMC 30 à 35", "Obésité grade I"), ("IMC 35 à 40", "Obésité grade II"), ("IMC ≥ 40", "Obésité grade III"))))
C(Carte("obes-enfant-def", "253-02", "seuils", "Obésité de l’enfant", "single", 2,
    "Définition de l’obésité chez l’enfant ?",
    ["IMC au-dessus du seuil IOTF 30"],
    ["Référence internationale", "Pas d’IMC fixe"],
    "Carnet de santé",
    "Chez l’enfant, l’IMC varie physiologiquement avec l’âge : on utilise les courbes de corpulence du carnet de santé. Surpoids : IMC au-dessus du 97e percentile des références françaises ou au-dessus de la courbe IOTF 25 ; obésité : au-dessus de la courbe IOTF 30 (qui rejoint l’IMC 30 à 18 ans).",
    HASE, saisie=unique("+IMC au-dessus de la courbe IOTF 30", "IMC supérieur à 30 kg/m²", "Poids au-dessus du 97e percentile", "Tour de taille supérieur à 80 cm")))
C(Carte("obes-evolution", "253-03", "mecanismes", "Histoire naturelle", "order", 3,
    "Ordonne les phases de l’évolution naturelle de l’obésité.",
    ["Constitution, entretien, fluctuations, chronicisation"],
    ["Phase dynamique", "Résistance à l’amaigrissement"],
    "Phases",
    "Évolution naturelle : phase préclinique (prédisposition génétique, environnement), phase de constitution ou dynamique (bilan énergétique positif, prise de poids), phase statique d’entretien (nouvel équilibre à un poids plus élevé), phase de fluctuations pondérales (régimes, effet yo-yo), puis chronicisation avec complications et résistance à l’amaigrissement liée aux adaptations biologiques.",
    COL, saisie=ordre("Prédisposition", "Phase dynamique de prise de poids", "Phase statique", "Fluctuations pondérales", "Chronicisation et complications")))
C(Carte("obes-rebond", "253-04", "signes", "Rebond d’adiposité précoce", "multi", 2,
    "Rebond d’adiposité précoce : vrai pour quels éléments ?",
    ["Remontée de la courbe d’IMC avant 6 ans, facteur de risque d’obésité"],
    ["Normalement vers 6 ans", "Changement de couloir"],
    "Avant 6 ans",
    "La courbe d’IMC augmente la première année, diminue jusqu’à environ 6 ans puis remonte : c’est le rebond d’adiposité. Un rebond avant 6 ans (précoce) est un facteur de risque d’obésité, même si l’IMC est encore normal. Autres signaux d’alerte : ascension continue de la courbe depuis la naissance, changement rapide de couloir vers le haut.",
    HASE, saisie=multiple("+Remontée de l’IMC avant 6 ans", "+Facteur de risque d’obésité ultérieure", "+Repéré sur les courbes du carnet de santé", "+Possible avec un IMC encore normal", "Rebond normal à 1 an", "Concerne le poids")))
C(Carte("obes-rebond-age", "253-04", "seuils", "Âge du rebond", "slider", 2,
    "Âge habituel du rebond d’adiposité ?",
    ["6 ans"],
    ["Avant : précoce", "Courbe d’IMC"],
    "Ans",
    "Le rebond d’adiposité survient habituellement vers 6 ans. Un rebond plus précoce est associé à un risque accru d’obésité à l’adolescence et à l’âge adulte.",
    HASE, saisie=curseur("Âge (ans)", 6, 0, 12, 1, "ans")))
C(Carte("obes-examen", "253-05", "signes", "Examen d’un patient obèse", "multi", 2,
    "Éléments de l’examen physique d’un patient obèse ?",
    ["Poids, taille, IMC, tour de taille, PA avec brassard adapté, acanthosis"],
    ["Mesure tensionnelle", "Équipement"],
    "Mesures",
    "Examen avec matériel adapté (balance, brassard large) : poids, taille, IMC, tour de taille, pression artérielle, recherche d’acanthosis nigricans (insulinorésistance), vergetures, signes d’hypercorticisme, hirsutisme, hépatomégalie, troubles trophiques, examen ostéo-articulaire, signes d’insuffisance cardiaque ou respiratoire. Chez l’enfant : stade pubertaire, courbes de croissance et de corpulence.",
    COL, saisie=multiple("+Tour de taille", "+Pression artérielle avec brassard adapté", "+Recherche d’acanthosis nigricans", "+Calcul de l’IMC", "Densitométrie osseuse", "Fond d’œil")))
C(Carte("obes-tour-taille", "253-05", "seuils", "Tour de taille", "match", 2,
    "Associe chaque situation au seuil de tour de taille (IDF).",
    ["Homme ≥ 94 cm ; femme ≥ 80 cm"],
    ["Obésité abdominale", "Mi-distance côte-crête iliaque"],
    "Centimètres",
    "Le tour de taille se mesure debout, à mi-distance entre le rebord costal et la crête iliaque, en fin d’expiration. Obésité abdominale selon l’IDF : ≥ 94 cm chez l’homme et ≥ 80 cm chez la femme européens (seuils NCEP plus élevés : > 102 et > 88 cm). Il traduit l’adiposité viscérale, plus délétère sur le plan cardiométabolique.",
    COL, saisie=appariement(("Homme européen", "94 cm"), ("Femme européenne", "80 cm"), ("Homme, seuil NCEP", "102 cm"), ("Femme, seuil NCEP", "88 cm"))))
C(Carte("obes-secondaire", "253-06", "etiologies", "Obésité secondaire", "multi", 3,
    "Signes orientant vers une obésité secondaire ?",
    ["Cassure de la courbe de croissance, hypercorticisme, hypothyroïdie, déficit intellectuel"],
    ["Endocrinienne", "Génétique"],
    "Secondaire",
    "Chez l’enfant, une obésité avec ralentissement de la vitesse de croissance staturale évoque une cause endocrinienne (hypothyroïdie, hypercorticisme, déficit en GH), alors que l’obésité commune s’accompagne d’une avance staturale. Évoquer une cause génétique si obésité très précoce (avant 6 ans) et sévère, hyperphagie majeure, déficit intellectuel, dysmorphie (syndrome de Prader-Willi, mutations de la voie leptine-mélanocortine). Chez l’adulte : vergetures pourpres, amyotrophie, hypothyroïdie, médicaments.",
    HASE, saisie=multiple("+Ralentissement de la croissance staturale", "+Vergetures pourpres et amyotrophie", "+Obésité sévère avant 6 ans", "+Déficit intellectuel associé", "Avance staturale", "Puberté normale")))
C(Carte("obes-commune-secondaire", "253-06", "etiologies", "Commune ou secondaire chez l’enfant", "sort", 2,
    "Obésité commune ou cause endocrinienne chez l’enfant ?",
    ["Commune : avance staturale ; endocrinienne : cassure staturale"],
    ["Taille", "Courbes"],
    "Croissance",
    "L’obésité commune de l’enfant s’accompagne d’une taille normale ou avancée pour l’âge et d’un âge osseux avancé. Une obésité avec cassure de la courbe staturale fait rechercher une hypothyroïdie, un hypercorticisme ou un déficit en hormone de croissance.",
    HASE, saisie=tri("Obésité commune", "Cause endocrinienne", a=["Taille au-dessus de la moyenne", "Âge osseux avancé", "Rebond d’adiposité précoce"], b=["Cassure de la courbe staturale", "Vergetures pourpres", "Retard d’âge osseux"])))
C(Carte("obes-complications", "253-07", "complications", "Complications de l’obésité", "multi", 1,
    "Complications à rechercher chez l’adulte obèse ?",
    ["Diabète, HTA, dyslipidémie, apnées du sommeil, stéatose, arthrose, cancers"],
    ["Bilan systématique", "Dépression"],
    "Retentissement",
    "Complications : métaboliques (diabète de type 2, dyslipidémie, hyperuricémie), cardiovasculaires (HTA, insuffisance cardiaque, maladie thromboembolique), respiratoires (syndrome d’apnées obstructives du sommeil, syndrome obésité-hypoventilation), hépatiques (stéatose métabolique, MASH, cirrhose), ostéo-articulaires (gonarthrose), cancers (côlon, sein, endomètre, rein), gynécologiques (infertilité, SOPK), rénales, psychologiques et sociales.",
    COL, saisie=multiple("+Diabète de type 2", "+Apnées du sommeil", "+Stéatose hépatique", "+Gonarthrose", "+Cancer de l’endomètre", "Ostéoporose")))
C(Carte("obes-bilan", "253-07", "biologie", "Bilan initial", "multi", 2,
    "Bilan biologique initial d’un adulte obèse ?",
    ["Glycémie à jeun, bilan lipidique, transaminases, créatinine, uricémie"],
    ["Pas de bilan hormonal systématique", "Orienté par la clinique"],
    "Métabolique",
    "Bilan initial : glycémie à jeun (ou HbA1c), bilan lipidique, transaminases et GGT, créatinine avec DFG, uricémie, TSH si point d’appel ; puis selon la clinique polygraphie ou polysomnographie (score de ronflement, somnolence), ECG, échographie hépatique et score FIB-4. Les dosages hormonaux (cortisol, TSH) ne sont pas systématiques.",
    COL, saisie=multiple("+Glycémie à jeun", "+Bilan lipidique", "+Transaminases", "+Créatininémie", "Cortisol libre urinaire", "Leptinémie")))
C(Carte("obes-compl-enfant", "253-07", "complications", "Complications chez l’enfant", "multi", 2,
    "Complications de l’obésité chez l’enfant ?",
    ["Épiphysiolyse fémorale, genu valgum, apnées, stéatose, souffrance psychologique"],
    ["Boiterie", "Harcèlement"],
    "Enfant",
    "Chez l’enfant : complications orthopédiques (épiphysiolyse de la tête fémorale, à évoquer devant une boiterie ou une douleur du genou, genu valgum, pieds plats), apnées du sommeil, asthme, stéatose hépatique, HTA, intolérance au glucose, puberté avancée, SOPK chez l’adolescente, souffrance psychologique, harcèlement et stigmatisation.",
    HASE, saisie=multiple("+Épiphysiolyse fémorale supérieure", "+Apnées du sommeil", "+Souffrance psychologique", "+Stéatose hépatique", "Retard pubertaire systématique", "Ostéogenèse imparfaite")))
C(Carte("obes-causes-adulte", "253-08", "etiologies", "Facteurs de prise de poids", "multi", 2,
    "Facteurs favorisant la prise de poids chez l’adulte ?",
    ["Sédentarité, arrêt du tabac, médicaments, grossesse, troubles du sommeil, stress"],
    ["Psychotropes", "Ménopause"],
    "Circonstances",
    "Circonstances : sédentarité, alimentation à forte densité énergétique, arrêt du tabac, grossesses, ménopause, réduction du temps de sommeil, stress, événements de vie, troubles du comportement alimentaire (hyperphagie boulimique), médicaments (antipsychotiques, antidépresseurs, thymorégulateurs comme le lithium et le valproate, corticoïdes, insuline, sulfamides), précarité, facteurs génétiques.",
    COL, saisie=multiple("+Arrêt du tabac", "+Antipsychotiques", "+Corticothérapie", "+Réduction du sommeil", "Metformine", "Lévothyroxine à dose adaptée")))
C(Carte("obes-medicaments", "253-08", "medicaments", "Médicaments obésogènes", "sort", 2,
    "Médicament favorisant la prise de poids ou neutre ?",
    ["Obésogènes : olanzapine, valproate, insuline, corticoïdes"],
    ["Psychotropes", "Antidiabétiques"],
    "Poids",
    "Prise de poids fréquente : antipsychotiques (olanzapine, clozapine), thymorégulateurs (lithium, valproate), certains antidépresseurs (mirtazapine), corticoïdes, insuline, sulfamides hypoglycémiants. Neutres ou favorisant la perte de poids : metformine, agonistes du GLP-1, inhibiteurs de SGLT2.",
    COL, saisie=tri("Prise de poids", "Neutre ou perte de poids", a=["Olanzapine", "Valproate", "Insuline"], b=["Metformine", "Agoniste du GLP-1", "Inhibiteur de SGLT2"])))
C(Carte("obes-causes-enfant", "253-09", "etiologies", "Facteurs chez l’enfant", "multi", 2,
    "Facteurs de risque d’obésité chez l’enfant ?",
    ["Obésité parentale, écrans, sommeil court, diabète gestationnel, précarité"],
    ["Environnement familial", "Rebond précoce"],
    "Famille",
    "Facteurs : obésité parentale, diabète ou tabagisme maternel pendant la grossesse, poids de naissance extrême, prise de poids rapide la première année, rebond d’adiposité précoce, sédentarité et temps d’écran, sommeil insuffisant, boissons sucrées, grignotage, précarité, difficultés psychologiques ou familiales.",
    HASE, saisie=multiple("+Obésité des parents", "+Temps d’écran élevé", "+Sommeil insuffisant", "+Diabète gestationnel", "Allaitement maternel", "Activité physique quotidienne")))
C(Carte("obes-alim", "253-10", "methodologie", "Évaluation alimentaire", "multi", 2,
    "Éléments de l’évaluation des habitudes alimentaires ?",
    ["Rythme des repas, grignotage, boissons sucrées, compulsions, rapport à l’alimentation"],
    ["Pas de jugement", "Hyperphagie boulimique"],
    "Comportement",
    "L’évaluation porte sur le rythme et la structure des repas, les prises extraprandiales (grignotage, compulsions), les boissons sucrées et l’alcool, la taille des portions, la densité énergétique, les sensations de faim et de satiété, les conditions des repas (écrans, rapidité), les troubles du comportement alimentaire (hyperphagie boulimique, boulimie, restriction cognitive) et le vécu émotionnel. Le recueil peut s’appuyer sur un carnet alimentaire, sans jugement.",
    COL, saisie=multiple("+Rythme des repas", "+Prises entre les repas", "+Recherche de compulsions", "+Boissons sucrées", "Pesée des aliments à chaque repas", "Dosage de la leptine")))
C(Carte("obes-tca", "253-10", "maladies", "Hyperphagie boulimique", "single", 2,
    "Crises de surconsommation avec perte de contrôle, sans vomissements : diagnostic ?",
    ["Hyperphagie boulimique"],
    ["Sans compensation", "Fréquente chez l’obèse"],
    "Perte de contrôle",
    "L’hyperphagie boulimique (binge eating disorder) associe des épisodes récurrents de consommation d’une grande quantité de nourriture avec perte de contrôle, sans comportement compensatoire (vomissements, laxatifs), avec détresse. Elle est fréquente chez les patients obèses et doit être recherchée car elle modifie la prise en charge (psychothérapie, contre-indication relative à la chirurgie si non stabilisée).",
    COL, saisie=unique("+Hyperphagie boulimique", "Boulimie", "Anorexie mentale", "Grignotage simple")))
C(Carte("obes-objectifs", "253-11", "prises-en-charge", "Objectifs de prise en charge", "truefalse", 2,
    "Objectifs de la prise en charge de l’obésité de l’adulte : vrai ou faux ?",
    ["Perte de 5 à 15 % du poids, stabilisation, traitement des complications"],
    ["Poids idéal irréaliste", "Long terme"],
    "Réaliste",
    "Objectifs : perte de poids modeste mais durable (5 à 15 % du poids initial), stabilisation et prévention de la reprise, amélioration des complications et de la qualité de vie. Chez l’enfant, l’objectif est la stabilisation de l’IMC (ralentir la prise de poids pendant la croissance) et non l’amaigrissement. Prise en charge pluriprofessionnelle graduée (1er, 2e, 3e niveaux).",
    HAS, saisie=vrai_faux("V Une perte de 5 à 15 % est un objectif réaliste | Une perte de 40 % est un objectif réaliste", "F Atteindre un IMC normal est l’objectif principal | Atteindre un IMC normal n’est pas l’objectif principal", "V Chez l’enfant, on vise la stabilisation de l’IMC | Chez l’enfant, on vise une perte de poids rapide", "V La prévention de la reprise de poids fait partie des objectifs | La prévention de la reprise de poids est secondaire")))
C(Carte("obes-moyens", "253-11", "prises-en-charge", "Moyens thérapeutiques", "multi", 2,
    "Mesures de première ligne dans l’obésité ?",
    ["Conseils diététiques, activité physique, réduction de la sédentarité, soutien psychologique"],
    ["Pas de régime restrictif", "Accompagnement durable"],
    "Mode de vie",
    "Première ligne : modifications du mode de vie (conseils diététiques personnalisés sans restriction drastique, activité physique adaptée, réduction du temps assis et des écrans, sommeil), approche cognitive et comportementale, éducation thérapeutique, prise en charge des complications et des facteurs aggravants (médicaments). Médicaments (agonistes du GLP-1) et chirurgie bariatrique en deuxième intention selon les indications. Les régimes très restrictifs favorisent la reprise de poids.",
    HAS, saisie=multiple("+Conseils diététiques personnalisés", "+Activité physique adaptée", "+Réduction de la sédentarité", "+Éducation thérapeutique", "Régime très hypocalorique d’emblée", "Diurétiques")))
C(Carte("obes-glp1", "253-11", "medicaments", "Traitements médicamenteux", "single", 3,
    "Classe médicamenteuse actuellement privilégiée dans l’obésité de l’adulte ?",
    ["Agonistes du récepteur du GLP-1"],
    ["Sémaglutide", "En complément du mode de vie"],
    "Incrétines",
    "Les agonistes du récepteur du GLP-1 (liraglutide, sémaglutide) et l’agoniste double GIP/GLP-1 (tirzépatide) ont une AMM dans l’obésité de l’adulte (IMC ≥ 30, ou ≥ 27 avec comorbidité), toujours associés aux mesures hygiéno-diététiques. Leur prise en charge par l’Assurance maladie est restreinte et évolutive. L’orlistat est peu utilisé. Les amphétaminiques et le benfluorex sont retirés.",
    HAS, saisie=unique("+Agonistes du GLP-1", "Amphétaminiques anorexigènes", "Diurétiques", "Hormones thyroïdiennes"),
    precisions=[P("Remboursement", "Les conditions de prise en charge de ces médicaments dans l’obésité changent régulièrement : vérifier le statut en vigueur.")]))
C(Carte("obes-bariatrique-indic", "253-12", "prises-en-charge", "Indications de la chirurgie bariatrique", "multi", 2,
    "Indications de la chirurgie bariatrique chez l’adulte ?",
    ["IMC ≥ 40, ou ≥ 35 avec comorbidité, après échec d’un traitement médical bien conduit"],
    ["6 à 12 mois", "Décision pluridisciplinaire"],
    "IMC",
    "Indications (HAS) : adulte avec IMC ≥ 40 kg/m², ou ≥ 35 kg/m² avec au moins une comorbidité susceptible d’être améliorée (diabète de type 2, HTA, apnées du sommeil, stéatohépatite, arthrose invalidante), après échec d’une prise en charge médicale, nutritionnelle et psychothérapeutique bien conduite de 6 à 12 mois, décision en réunion pluridisciplinaire, patient informé et acceptant un suivi à vie.",
    HASB, saisie=multiple("+IMC ≥ 40", "+IMC ≥ 35 avec diabète de type 2", "+Échec d’un traitement médical de 6 à 12 mois", "+Acceptation d’un suivi à vie", "IMC ≥ 30 sans comorbidité", "Demande du patient")))
C(Carte("obes-bariatrique-ci", "253-12", "prises-en-charge", "Contre-indications", "multi", 2,
    "Contre-indications de la chirurgie bariatrique ?",
    ["TCA sévère non stabilisé, addiction active, trouble psychiatrique non stabilisé, refus du suivi"],
    ["Alcool", "Opérabilité"],
    "Contre-indication",
    "Contre-indications : troubles cognitifs ou mentaux sévères, troubles graves du comportement alimentaire non stabilisés, dépendance à l’alcool ou aux substances, absence de prise en charge médicale préalable, impossibilité de suivi à vie, contre-indication anesthésique, maladie mettant en jeu le pronostic vital à court terme. Une grossesse doit être évitée dans les 12 à 18 mois suivant l’intervention.",
    HASB, saisie=multiple("+Dépendance à l’alcool active", "+TCA sévère non stabilisé", "+Refus du suivi à vie", "+Contre-indication anesthésique", "Diabète de type 2", "Âge de 45 ans")))
C(Carte("obes-bariatrique-suivi", "253-12", "complications", "Suivi après chirurgie bariatrique", "multi", 3,
    "Éléments du suivi après chirurgie bariatrique ?",
    ["Supplémentation vitaminique à vie, B12, fer, vitamine D, calcium, contraception"],
    ["Chirurgie malabsorptive", "Carences"],
    "À vie",
    "Suivi à vie : supplémentation (multivitamines, vitamine B12, fer, vitamine D et calcium, surtout après bypass), dosages réguliers, prévention des carences (encéphalopathie de Gayet-Wernicke par carence en B1 si vomissements), dumping syndrome et hypoglycémies post-prandiales, reprise de poids, risque addictif (alcool), adaptation des traitements, contraception non orale efficace avant une grossesse programmée.",
    HASB, saisie=multiple("+Supplémentation vitaminique à vie", "+Vitamine B12 après bypass", "+Thiamine si vomissements", "+Contraception efficace", "Arrêt du suivi à 1 an", "Pilule orale fiable")))

# Reprise de l’historique de l’ancienne carte de l’item.
for carte in LOT.cartes:
    if carte.id == "obes-imc":
        carte.historique = "edn-253-02-v58"

# --- variantes 2026-12 ---
C(Carte("obes-v-acanth", "253-05", "signes", "Examen physique du sujet obèse", "single", 5,
    "Obèse, plaques brunes veloutées du cou et des aisselles : signe de ?",
    ["Insulinorésistance"],
    ["Acanthosis", "Peau", "Métabolique"],
    "Pli",
    "L’acanthosis nigricans (plaques pigmentées veloutées des plis) témoigne d’une insulinorésistance. Examen du sujet obèse : poids, taille, IMC, tour de taille, PA avec brassard adapté, signes d’hypercorticisme ou d’hypothyroïdie, vergetures, mycoses des plis, apnées, gonalgies, retentissement psychologique.",
    HAS, saisie=unique("+Insulinorésistance", "Hypercorticisme surrénalien", "Insuffisance surrénale lente", "Carence martiale ancienne")))
C(Carte("obes-v-alim", "253-10", "prises-en-charge", "Évaluation des habitudes alimentaires", "truefalse", 4,
    "Habitudes alimentaires du patient obèse : vrai ou faux ?",
    ["Rythme, grignotage, boissons, compulsions"],
    ["Anamnèse", "Repas", "Comportement"],
    "Entretien",
    "L’évaluation alimentaire repose sur l’entretien (rythme des repas, prises extra-prandiales, grignotage, boissons sucrées et alcool, compulsions, hyperphagie boulimique, restrictions répétées), éventuellement un carnet alimentaire. Elle recherche un trouble du comportement alimentaire et le rapport émotionnel à l’alimentation.",
    HAS, saisie=vrai_faux("V Les boissons sucrées et l’alcool font partie de l’évaluation | Les boissons sucrées et l’alcool sont exclus de l’évaluation",
                          "V Un carnet alimentaire peut aider l’évaluation | Un carnet alimentaire est contre-indiqué dans l’évaluation",
                          "V Les crises d’hyperphagie avec perte de contrôle doivent être recherchées | Les crises d’hyperphagie avec perte de contrôle ne sont pas à rechercher")))
C(Carte("obes-w-exam", "253-05", "signes", "Examen physique", "single", 6,
    "Obèse : mesure qui évalue l’adiposité abdominale ?",
    ["Tour de taille"],
    ["Mètre ruban", "Viscéral", "Risque cardiométabolique"],
    "Mesure clinique",
    "Examen d’un sujet obèse : poids, taille, IMC, tour de taille (obésité abdominale : > 94 cm chez l’homme, > 80 cm chez la femme selon l’IDF ; > 102/88 cm selon NCEP), pression artérielle avec brassard adapté, recherche de complications (acanthosis, vergetures, apnées).",
    HAS, saisie=unique("+Tour de taille", "Tour de cou", "Pli cutané tricipital", "Rapport taille-hanche de l’enfant")))
C(Carte("obes-w-alim", "253-10", "methodologie", "Habitudes alimentaires", "single", 6,
    "Évaluation alimentaire : outil simple de recueil ?",
    ["Carnet alimentaire"],
    ["Plusieurs jours", "Rythme", "Prises"],
    "Outil",
    "Évaluation des habitudes alimentaires : rythme des repas, grignotage, compulsions, hyperphagie boulimique, boissons sucrées, alcool, rapport émotionnel à l’alimentation ; carnet alimentaire de quelques jours, entretien diététique.",
    HAS, saisie=unique("+Carnet alimentaire", "Calorimétrie indirecte", "Dosage de la leptine", "Pesée des selles sur trois jours")))
C(Carte("obes-w-orig1", "253-08", "etiologies", "Origine de l’excès pondéral", "single", 6,
    "Médicament favorisant une prise de poids ?",
    ["Olanzapine"],
    ["Antipsychotique", "Appétit", "Métabolique"],
    "Cause iatrogène",
    "Médicaments favorisant la prise de poids : antipsychotiques (olanzapine, clozapine), lithium, valproate, antidépresseurs (mirtazapine, tricycliques), corticoïdes, insuline et sulfamides, bêtabloquants.",
    HAS, saisie=unique("+Olanzapine", "Metformine", "Topiramate", "Agonistes du GLP-1")))
C(Carte("obes-w-orig2", "253-08", "etiologies", "Origine de l’excès pondéral", "single", 6,
    "Prise de poids : circonstance favorisante fréquente chez la femme ?",
    ["Grossesse"],
    ["Post-partum", "Périodes de vie", "Rétention pondérale"],
    "Période à risque",
    "Circonstances de prise de poids : grossesse et post-partum, ménopause, arrêt du tabac, arrêt du sport, changements de vie (mariage, retraite, chômage), stress, troubles du sommeil, médicaments, sédentarité.",
    HAS, saisie=unique("+Grossesse", "Allaitement prolongé", "Pratique sportive", "Reprise du tabac")))
C(Carte("obes-w-obj1", "253-11", "prises-en-charge", "Objectifs de prise en charge", "single", 6,
    "Obésité de l’adulte : objectif pondéral initial réaliste ?",
    ["Perte de 5 à 15 %"],
    ["Bénéfice", "Stabilisation", "Durable"],
    "Objectif",
    "Objectifs : perte de 5 à 15 % du poids initial (bénéfices métaboliques), stabilisation à long terme, prévention et traitement des complications, qualité de vie. Moyens : alimentation, activité physique, soutien psychologique, ± médicaments (agonistes GLP-1) ou chirurgie.",
    HAS, saisie=unique("+Perte de 5 à 15 %", "Retour à un IMC de 22", "Perte de 50 % en 6 mois", "Perte d’un kilogramme par semaine")))
C(Carte("obes-w-obj2", "253-11", "prises-en-charge", "Objectifs de prise en charge", "single", 6,
    "Obésité de l’enfant : objectif principal ?",
    ["Réduire la pente de l’IMC"],
    ["Croissance", "Famille", "Courbe"],
    "Objectif pédiatrique",
    "Chez l’enfant : stabiliser le poids ou ralentir sa progression pendant la croissance (baisse progressive de l’IMC sur la courbe), prise en charge familiale, éducation, activité physique, limitation des écrans, sans régime restrictif.",
    HASE, saisie=unique("+Réduire la pente de l’IMC", "Perdre 10 kg rapidement", "Régime hypocalorique strict", "Traitement médicamenteux d’emblée")))
C(Carte("obes-w-comp", "253-07", "complications", "Complications", "single", 6,
    "Obèse, ronflements et somnolence diurne : complication à rechercher ?",
    ["Syndrome d’apnées du sommeil"],
    ["Polysomnographie", "Epworth", "Pauses respiratoires"],
    "Complication respiratoire",
    "Complications de l’obésité : métaboliques (diabète de type 2, dyslipidémie, stéatose), cardiovasculaires (HTA), respiratoires (apnées du sommeil, hypoventilation), articulaires (gonarthrose), cancers, psychosociales. Enfant : épiphysiolyse, puberté avancée, souffrance psychologique.",
    HAS, saisie=unique("+Syndrome d’apnées du sommeil", "Hypothyroïdie", "Narcolepsie", "Asthme allergique à début tardif")))
C(Carte("obes-w-def", "253-02", "seuils", "Définition et grades", "single", 6,
    "Obésité de grade 3 (morbide) : IMC ?",
    ["≥ 40 kg/m²"],
    ["Sévérité", "Classe", "Indice"],
    "Seuil",
    "Classification OMS : surpoids 25-29,9 ; obésité grade 1 : 30-34,9 ; grade 2 : 35-39,9 ; grade 3 (morbide) : ≥ 40 kg/m². Chez l’enfant : IMC ≥ courbe IOTF 30.",
    OMS, saisie=unique("+≥ 40 kg/m²", "≥ 30 kg/m²", "≥ 35 kg/m²", "≥ 50 kg/m² au minimum")))
C(Carte("obes-w-enf", "253-09", "etiologies", "Excès pondéral de l’enfant", "single", 6,
    "Enfant obèse avec ralentissement de la croissance staturale : évoquer ?",
    ["Cause endocrinienne"],
    ["Taille", "Cassure", "Cortisol"],
    "Signe d’alerte",
    "Obésité commune de l’enfant : taille normale ou avancée. Obésité avec ralentissement statural : cause endocrinienne (hypothyroïdie, hypercorticisme, déficit en GH). Obésité précoce sévère ou syndromique (retard, dysmorphie) : cause génétique.",
    HASE, saisie=unique("+Cause endocrinienne", "Obésité commune", "Excès d’apports", "Sédentarité et temps d’écran excessif")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("obes-x-tt1", "253-05", "signes", "Tour de taille", "single", 4,
    "Tour de taille : repère anatomique de mesure ?",
    ["Mi-distance côtes et crête iliaque"],
    ["Ruban", "Expiration", "Abdomen"],
    "Technique",
    "Le tour de taille se mesure debout, en fin d’expiration, à mi-distance entre le rebord costal inférieur et la crête iliaque. Il traduit l’adiposité viscérale, plus délétère sur le plan cardiométabolique.",
    HAS, saisie=unique("+Mi-distance côtes et crête iliaque", "Au niveau de l’ombilic en inspiration", "Sous les côtes", "Niveau des grands trochanters")))
C(Carte("obes-x-tt2", "253-05", "seuils", "Tour de taille", "truefalse", 5,
    "Obésité abdominale : vrai ou faux ?",
    ["Vrai"],
    ["Graisse viscérale", "Seuils", "Cardiométabolique"],
    "Signification",
    "Obésité abdominale selon l’IDF (Européens) : tour de taille ≥ 94 cm chez l’homme, ≥ 80 cm chez la femme ; seuils NCEP plus élevés (102 et 88 cm). Elle traduit l’adiposité viscérale, plus délétère sur le plan cardiométabolique.",
    HAS, saisie=vrai_faux("V Elle reflète la graisse viscérale | Elle reflète la graisse sous-cutanée des membres",
                         "V Les seuils NCEP sont plus élevés que ceux de l’IDF | Les seuils NCEP sont plus bas que ceux de l’IDF",
                         "V Elle est plus délétère que l’adiposité glutéale | Elle est moins délétère que l’adiposité glutéale")))
C(Carte("obes-x-ex1", "253-05", "signes", "Examen du sujet obèse", "multi", 5,
    "Obèse : signes cutanés à rechercher à l’examen ?",
    ["Acanthosis nigricans", "Mycoses des plis", "Vergetures", "Hirsutisme"],
    ["Peau", "Insulinorésistance", "Frottements"],
    "Examen cutané",
    "Examen cutané du sujet obèse : acanthosis nigricans (plaques pigmentées veloutées des plis, insulinorésistance), mycoses et intertrigos des plis, vergetures (pourpres et larges : hypercorticisme), hirsutisme (SOPK), troubles trophiques des membres inférieurs.",
    HAS, saisie=multiple("+Acanthosis nigricans", "+Mycoses des plis", "+Vergetures", "+Hirsutisme", "Purpura vasculaire", "Érythème noueux")))
C(Carte("obes-x-ex2", "253-05", "signes", "Examen du sujet obèse", "single", 5,
    "Obèse, vergetures pourpres larges, amyotrophie proximale, ecchymoses : diagnostic à éliminer ?",
    ["Hypercorticisme"],
    ["Cortisol", "Obésité secondaire", "Peau fine"],
    "Cause endocrinienne",
    "Des vergetures pourpres et larges, une amyotrophie proximale, une peau fine avec ecchymoses font rechercher un hypercorticisme (syndrome de Cushing), cause rare d’obésité secondaire.",
    HAS, saisie=unique("+Hypercorticisme", "Hypothyroïdie", "Acromégalie", "Insuffisance surrénale lente")))
C(Carte("obes-x-ex3", "253-05", "signes", "Examen du sujet obèse", "multi", 5,
    "Enfant obèse : éléments spécifiques de l’examen ?",
    ["Courbes de croissance", "Stade pubertaire", "Examen des hanches et genoux", "Pression artérielle adaptée"],
    ["Carnet de santé", "Tanner", "Orthopédie"],
    "Pédiatrie",
    "Chez l’enfant obèse : report du poids, de la taille et de l’IMC sur les courbes (rebond d’adiposité précoce, vitesse de croissance), stade pubertaire, examen ostéo-articulaire (hanches, genoux, pieds), pression artérielle avec brassard adapté, acanthosis nigricans, retentissement psychologique.",
    HASE, saisie=multiple("+Courbes de croissance", "+Stade pubertaire", "+Examen des hanches et genoux", "+Pression artérielle adaptée", "Fond d’œil annuel", "Électroencéphalogramme")))
C(Carte("obes-x-ex4", "253-05", "signes", "Examen du sujet obèse", "multi", 5,
    "Adulte obèse : retentissements à rechercher à l’examen ?",
    ["Signes d’insuffisance cardiaque", "Hépatomégalie", "Atteinte ostéo-articulaire", "Retentissement psychologique"],
    ["Cœur", "Foie", "Articulations", "Humeur"],
    "Bilan d’organes",
    "Examen du sujet obèse : poids, taille, IMC, tour de taille, PA avec brassard adapté, signes d’insuffisance cardiaque et respiratoire, hépatomégalie (stéatose), examen ostéo-articulaire, troubles trophiques, peau, retentissement psychologique.",
    HAS, saisie=multiple("+Signes d’insuffisance cardiaque", "+Hépatomégalie", "+Atteinte ostéo-articulaire", "+Retentissement psychologique", "Splénomégalie", "Adénopathies diffuses")))
C(Carte("obes-x-co1", "253-07", "complications", "Complications de l’obésité", "single", 5,
    "Obèse sévère, hypercapnie diurne sans autre cause respiratoire : diagnostic ?",
    ["Syndrome obésité-hypoventilation"],
    ["Gaz du sang", "PaCO2", "Diurne"],
    "Complication respiratoire",
    "Syndrome obésité-hypoventilation : IMC ≥ 30 avec hypercapnie diurne (PaCO2 ≥ 45 mmHg) sans autre cause ; souvent associé à un SAOS. Il expose à l’insuffisance respiratoire et cardiaque droite.",
    HAS, saisie=unique("+Syndrome obésité-hypoventilation", "Asthme sévère", "BPCO post-tabagique", "Syndrome d’apnées centrales isolé")))
C(Carte("obes-x-co2", "253-07", "complications", "Complications de l’obésité", "order", 5,
    "Obèse ronfleur somnolent : ordonne le dépistage d’apnées du sommeil.",
    ["Questionnaire de dépistage"],
    ["Score", "Enregistrement", "Nuit"],
    "Démarche",
    "Apnées du sommeil chez l’obèse : questionnaire ou score de dépistage (ronflement, somnolence, STOP-Bang, Epworth), puis selon la clinique polygraphie ventilatoire, polysomnographie si doute.",
    HAS, saisie=ordre("Questionnaire de dépistage", "Polygraphie ventilatoire", "Polysomnographie si doute")))
C(Carte("obes-x-co3", "253-07", "biologie", "Complications de l’obésité", "truefalse", 5,
    "Bilan de l’adulte obèse : vrai ou faux ?",
    ["Faux"],
    ["Hormones", "Foie", "Point d’appel"],
    "Bilan ciblé",
    "Bilan : glycémie à jeun ou HbA1c, bilan lipidique, transaminases, créatinine, uricémie ; fibrose hépatique estimée par le score FIB-4 ; TSH si point d’appel. Les dosages hormonaux ne sont pas systématiques.",
    HAS, saisie=vrai_faux("V Les dosages hormonaux sont ciblés selon la clinique | Les dosages hormonaux sont réalisés chez chaque patient obèse",
                         "V Le score FIB-4 estime la fibrose hépatique | Le score FIB-4 estime le risque d’apnées",
                         "V La TSH se dose s’il existe un point d’appel | La TSH se dose seulement après 70 ans")))
C(Carte("obes-x-co4", "253-07", "complications", "Complications de l’obésité de l’enfant", "single", 5,
    "Adolescent obèse, boiterie et douleur du genou : complication à éliminer ?",
    ["Épiphysiolyse fémorale supérieure"],
    ["Hanche", "Douleur projetée", "Radiographie"],
    "Urgence orthopédique",
    "Complications orthopédiques de l’enfant obèse : épiphysiolyse fémorale supérieure (à évoquer devant une boiterie ou une douleur du genou, douleur projetée de hanche), genu valgum, pieds plats, douleurs articulaires.",
    HASE, saisie=unique("+Épiphysiolyse fémorale supérieure", "Maladie d’Osgood-Schlatter", "Entorse du genou", "Ostéochondrite disséquante du genou")))
C(Carte("obes-x-co5", "253-07", "complications", "Complications de l’obésité de l’enfant", "multi", 5,
    "Enfant ou adolescent obèse : complications à rechercher ?",
    ["Genu valgum", "Intolérance au glucose", "Puberté avancée", "SOPK chez l’adolescente"],
    ["Orthopédie", "Métabolisme", "Hormones"],
    "Complications pédiatriques",
    "Chez l’enfant obèse : complications orthopédiques (épiphysiolyse, genu valgum, pieds plats), apnées du sommeil, stéatose, intolérance au glucose voire diabète de type 2, HTA, puberté avancée, SOPK chez l’adolescente, souffrance psychologique.",
    HASE, saisie=multiple("+Genu valgum", "+Intolérance au glucose", "+Puberté avancée", "+SOPK chez l’adolescente", "Retard statural", "Hypothyroïdie congénitale")))
C(Carte("obes-x-co6", "253-07", "complications", "Complications de l’obésité", "sort", 5,
    "Range chaque complication de l’obésité selon son domaine.",
    ["Insuffisance cardiaque"],
    ["Circulation", "Respiration"],
    "Classement",
    "Complications de l’obésité : cardiovasculaires (HTA, insuffisance cardiaque, maladie thromboembolique, coronaropathie), respiratoires (SAOS, syndrome obésité-hypoventilation, asthme), métaboliques (diabète, dyslipidémie), hépatiques (stéatose, cirrhose), ostéo-articulaires, cancers.",
    HAS, saisie=tri("Cardiovasculaire", "Respiratoire", a=("Insuffisance cardiaque", "Maladie thromboembolique", "Hypertension artérielle"), b=("Apnées du sommeil", "Hypoventilation alvéolaire", "Asthme"))))
C(Carte("obes-x-pc1", "253-11", "prises-en-charge", "Prise en charge de l’obésité", "truefalse", 5,
    "Obésité de l’enfant : vrai ou faux ?",
    ["Vrai"],
    ["Croissance", "Courbe", "Écrans"],
    "Objectifs pédiatriques",
    "Chez l’enfant, l’objectif est de ralentir la prise de poids pendant la croissance (baisse progressive de l’IMC sur la courbe) et non l’amaigrissement ; limitation des écrans, activité physique, réduction du temps assis, implication de la famille.",
    HASE, saisie=vrai_faux("V L’objectif est de ralentir la prise de poids | L’objectif est un amaigrissement rapide",
                         "V La limitation des écrans fait partie des mesures | La limitation des écrans n’a pas d’intérêt",
                         "V La famille est impliquée dans la prise en charge | La famille est tenue à l’écart de la prise en charge")))
C(Carte("obes-x-pc2", "253-11", "prises-en-charge", "Prise en charge de l’obésité", "single", 5,
    "Régime très restrictif chez l’obèse : principal inconvénient à moyen terme ?",
    ["Reprise de poids"],
    ["Effet rebond", "Yoyo", "Long terme"],
    "Diététique",
    "Les régimes très restrictifs favorisent la reprise de poids et les troubles du comportement alimentaire ; l’objectif est une perte de 5 à 15 % puis la stabilisation à long terme, par des modifications durables du mode de vie.",
    HAS, saisie=unique("+Reprise de poids", "Hypoglycémies sévères", "Lithiase rénale", "Hyperkaliémie")))
C(Carte("obes-x-pc3", "253-11", "medicaments", "Prise en charge de l’obésité", "single", 6,
    "Agoniste du GLP-1 dans l’obésité de l’adulte : indication d’AMM ?",
    ["IMC ≥ 30, ou ≥ 27 avec comorbidité"],
    ["Seuil", "Maladie associée", "Adjuvant"],
    "Indication",
    "Les agonistes du GLP-1 (sémaglutide) et le tirzépatide ont une AMM dans l’obésité de l’adulte en complément des mesures hygiéno-diététiques, si IMC ≥ 30 ou ≥ 27 avec comorbidité ; leur prise en charge par l’Assurance maladie est restreinte. L’orlistat est peu utilisé ; le benfluorex est retiré.",
    HAS, saisie=unique("+IMC ≥ 30, ou ≥ 27 avec comorbidité", "IMC ≥ 25", "IMC ≥ 40 après échec de la chirurgie bariatrique", "Tour de taille ≥ 80 cm isolé")))
C(Carte("obes-x-pc4", "253-11", "prises-en-charge", "Prise en charge de l’obésité", "order", 5,
    "Obésité de l’adulte : ordonne la stratégie thérapeutique graduée.",
    ["Modifications du mode de vie"],
    ["Paliers", "Pluriprofessionnel", "Indications"],
    "Stratégie",
    "Prise en charge pluriprofessionnelle graduée (1er, 2e, 3e niveaux) : modifications du mode de vie (alimentation, activité physique, approche cognitive et comportementale) et traitement des facteurs aggravants, puis médicament en complément selon les indications, puis chirurgie bariatrique en deuxième intention.",
    HAS, saisie=ordre("Modifications du mode de vie", "Traitement médicamenteux adjuvant", "Chirurgie bariatrique")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("obes-z-et1", "253-08", "etiologies", "Origine de l’excès pondéral", "truefalse", 5,
    "Excès pondéral de l’adulte : vrai ou faux ?",
    ["Vrai"],
    ["Comportement", "Densité", "Hérédité"],
    "Facteurs",
    "Facteurs : alimentation à forte densité énergétique, sédentarité, arrêt du tabac, grossesse, médicaments (antipsychotiques, thymorégulateurs comme le lithium, valproate, insuline, corticoïdes), troubles du comportement alimentaire (hyperphagie boulimique), facteurs génétiques.",
    HAS, saisie=vrai_faux("V L’arrêt du tabac favorise la prise de poids | L’arrêt du tabac fait maigrir",
                          "V Le lithium peut faire grossir | Le lithium est un anorexigène",
                          "V L’hyperphagie boulimique est un facteur | Les troubles alimentaires sont sans lien avec le poids")))
C(Carte("obes-z-et2", "253-08", "maladies", "Hyperphagie boulimique", "single", 5,
    "Crises de suralimentation avec perte de contrôle, sans comportement compensatoire : trouble ?",
    ["Hyperphagie boulimique"],
    ["Crises", "Contrôle", "Compensation"],
    "TCA",
    "L’hyperphagie boulimique associe des crises de suralimentation avec perte de contrôle, sans comportements compensatoires (contrairement à la boulimie), et favorise l’obésité.",
    HASE, saisie=unique("+Hyperphagie boulimique", "Anorexie mentale restrictive", "Boulimie avec vomissements", "Pica")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("obes-s-def1", "253-02", "scores", "Tour de taille", "single", 5,
    "Obésité abdominale chez la femme : seuil de tour de taille (IDF) ?",
    ["≥ 80 cm"],
    ["Viscéral", "Mesure", "Ombilic"],
    "Seuil",
    "IMC chez l’adulte : 18,5 à 25 normal, 25-30 surpoids, 30-35 grade I, 35-40 grade II, ≥ 40 grade III ; le tour de taille complète l’évaluation (obésité abdominale ≥ 94 cm chez l’homme et ≥ 80 cm chez la femme selon l’IDF) ; chez l’enfant, courbes de corpulence du carnet de santé (IOTF 30).",
    HAS, saisie=unique("+≥ 80 cm", "≥ 60 cm", "≥ 120 cm", "≥ 150 cm")))
C(Carte("obes-s-def2", "253-02", "scores", "IMC normal", "single", 5,
    "Adulte : intervalle d’IMC normal ?",
    ["18,5 à 25 kg/m²"],
    ["Corpulence", "Maigreur", "OMS"],
    "Définition",
    "IMC normal 18,5 à 25 kg/m² ; maigreur < 18,5 ; surpoids 25-30 ; obésité ≥ 30.",
    OMS, saisie=unique("+18,5 à 25 kg/m²", "15 à 20 kg/m²", "25 à 30 kg/m²", "Entre 20 et 35 kg/m²")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("obes-g-al1", "253-10", "signes", "Habitudes alimentaires : nocturne", "single", 6,
    "Obésité, prises alimentaires après le dîner et réveils nocturnes pour manger : nom ?",
    ["Syndrome d’alimentation nocturne"],
    ["Nuit", "Rythme"],
    "Trouble",
    "Évaluation alimentaire : rythme des repas, grignotage, boissons sucrées, compulsions, hyperphagie boulimique, alimentation nocturne, rapport émotionnel à la nourriture, activité physique ; outil : carnet alimentaire.",
    HAS, saisie=unique("+Syndrome d’alimentation nocturne", "Anorexie mentale restrictive", "Pica de l’adulte", "Potomanie avec hyponatrémie de dilution")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("obes-f-bar1", "253-12", "methodologie", "Bariatrique : grossesse", "single", 6,
    "Après chirurgie bariatrique : délai recommandé avant une grossesse ?",
    ["12 à 18 mois"],
    ["Perte de poids", "Contraception"],
    "Suivi",
    "Chirurgie bariatrique : IMC ≥ 40 ou ≥ 35 kg/m² avec au moins une comorbidité susceptible d’être améliorée, après échec d’une prise en charge médicale ; contre-indiquée si TCA ou trouble psychiatrique non stabilisé, addiction, maladie mettant en jeu le pronostic vital à court terme ; éviter une grossesse 12 à 18 mois après.",
    HAS, saisie=unique("+12 à 18 mois", "1 mois", "3 mois", "5 ans")))
C(Carte("obes-f-reb1", "253-04", "signes", "Courbe d’IMC normale", "single", 5,
    "Courbe d’IMC normale de l’enfant : évolution entre 1 an et 6 ans ?",
    ["Diminution"],
    ["Rebond", "Nadir"],
    "Physiologie",
    "La courbe d’IMC augmente la première année, diminue jusqu’à environ 6 ans puis remonte (rebond d’adiposité) ; signes d’alerte : rebond avant 6 ans, ascension continue de la courbe depuis la naissance, changement rapide de couloir vers le haut.",
    HASE, saisie=unique("+Diminution", "Augmentation régulière", "Stabilité", "Oscillations")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("obes-d-enf1", "253-09", "etiologies", "Rebond d’adiposité", "single", 4,
    "Obésité de l’enfant : signe précoce sur la courbe d’IMC ?",
    ["Rebond d’adiposité précoce"],
    ["Courbe de corpulence", "6 ans"],
    "Courbe",
    "Facteurs de l’excès pondéral de l’enfant : obésité parentale, poids de naissance extrême, tabagisme maternel pendant la grossesse, diabète maternel, prise de poids rapide la première année, rebond d’adiposité précoce (< 6 ans), sédentarité, écrans, sommeil court, précarité. Obésité avec ralentissement statural : cause endocrinienne ; obésité précoce sévère (avant 3 ans) : cause génétique.",
    HAS, saisie=unique("+Rebond d’adiposité précoce", "Rebond d’adiposité tardif", "Cassure de la courbe de taille", "Microcéphalie")))
C(Carte("obes-d-enf3", "253-09", "etiologies", "Facteurs périnatals", "multi", 5,
    "Facteurs périnatals d’obésité de l’enfant ?",
    ["Tabagisme maternel, poids de naissance extrême, prise de poids rapide"],
    ["Périnatal", "Nourrisson"],
    "Précoce",
    "Tabagisme maternel pendant la grossesse, diabète maternel, poids de naissance extrême (petit ou gros), prise de poids rapide la première année.",
    HAS, saisie=multiple("+Tabagisme maternel pendant la grossesse", "+Poids de naissance extrême", "+Prise de poids rapide la première année", "Allaitement maternel prolongé", "Naissance à terme")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("obes-m-sec1", "253-06", "etiologies", "Obésité secondaire", "multiple", 5,
    "Obésité : signes orientant vers une cause génétique ?",
    ["Début très précoce", "Dysmorphie", "Hyperphagie majeure", "Retard mental"],
    ["Génétique", "Syndromique"],
    "Orientation",
    "Obésités génétiques : monogéniques (voie leptine-mélanocortine, MC4R : début dans les premières années, hyperphagie majeure) ou syndromiques (Prader-Willi : hypotonie néonatale, dysmorphie, retard). Autres : hypercorticisme, hypothyroïdie, lésion hypothalamique, médicaments.",
    HASE, saisie=multiple("+Début très précoce", "+Dysmorphie", "+Hyperphagie majeure", "+Retard mental", "Prise de poids après 50 ans", "Antécédent de tabagisme")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("obes-i-evo1", "253-03", "mecanismes", "Obésité : histoire naturelle", "order", 4,
    "Obésité : phases évolutives ?",
    ["Prise de poids par bilan énergétique positif", "Nouvel équilibre à un poids plus élevé", "Résistance à l’amaigrissement"],
    ["Environnement", "Adaptations"],
    "Évolution",
    "Évolution naturelle : phase de constitution (bilan énergétique positif sous l’effet de l’environnement et de la génétique), puis phase de maintien avec nouvel équilibre à un poids plus élevé, puis résistance à l’amaigrissement liée aux adaptations biologiques (baisse de la dépense, hormones de l’appétit) ; fluctuations pondérales (effet yo-yo).",
    HASE, saisie=ordre("Prise de poids par bilan énergétique positif", "Nouvel équilibre à un poids plus élevé", "Résistance à l’amaigrissement")))
C(Carte("obes-i-evo2", "253-03", "mecanismes", "Obésité : résistance à l’amaigrissement", "unique", 4,
    "Obésité ancienne : pourquoi l’amaigrissement est-il difficile ?",
    ["Adaptations biologiques"],
    ["Dépense", "Appétit"],
    "Résistance",
    "Après la constitution, l’organisme défend un nouveau poids d’équilibre plus élevé : la baisse de la dépense énergétique et les modifications des hormones de l’appétit (ghréline, leptine) expliquent la résistance à l’amaigrissement.",
    HASE, saisie=unique("+Adaptations biologiques", "Manque de volonté", "Hypothyroïdie fréquente", "Malabsorption")))
C(Carte("obes-i-epi1", "253-01", "sante-publique", "Obésité : épidémiologie", "multiple", 4,
    "Obésité en France : données ?",
    ["Environ 17 % des adultes obèses", "Près de la moitié en surpoids ou obèses", "Plus fréquente chez les défavorisés", "Hausse surtout des obésités sévères"],
    ["Obépi", "Stigmatisation"],
    "Épidémiologie",
    "Enquête Obépi-Roche 2020 : environ 17 % des adultes obèses, près de la moitié en surpoids ou obèses ; plus fréquente chez les plus défavorisés ; progression surtout pour les obésités sévères ; chez l’enfant, environ 4 % sont obèses. Stigmatisation fréquente, qui aggrave la prise en charge.",
    HASE, saisie=multiple("+Environ 17 % des adultes obèses", "+Près de la moitié en surpoids ou obèses", "+Plus fréquente chez les défavorisés", "+Hausse surtout des obésités sévères", "Environ 40 % des adultes obèses", "Plus fréquente chez les cadres")))
C(Carte("obes-i-epi2", "253-01", "sante-publique", "Obésité et stigmatisation", "vrai_faux", 4,
    "Obésité : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Inégalités", "Obépi"],
    "Enjeux",
    "Gradient social marqué (plus fréquente chez les plus défavorisés) ; stigmatisation y compris par les soignants, qui aggrave la prise en charge ; environ 4 % des enfants sont obèses.",
    HASE, saisie=vrai_faux("V Gradient social marqué | Absence de gradient social", "V Stigmatisation aggravant la prise en charge | Stigmatisation sans effet sur les soins", "V Environ 4 % des enfants obèses | Environ 25 % des enfants obèses")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("obes-p-ali1", "253-10", "maladies", "Hyperphagie et obésité", "unique", 3,
    "Obésité : trouble alimentaire à rechercher avant chirurgie bariatrique ?",
    ["Hyperphagie boulimique"],
    ["Alimentation", "Chirurgie"],
    "Évaluation",
    "L’hyperphagie boulimique (binge eating disorder) associe des épisodes récurrents de consommation d’une grande quantité de nourriture avec perte de contrôle ; elle doit être recherchée car elle modifie la prise en charge et constitue une contre-indication relative à la chirurgie si non stabilisée.",
    HASB, saisie=unique("+Hyperphagie boulimique", "Anorexie mentale restrictive", "Orthorexie", "Pica")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("obes-n2-gr1", "253-02", "scores", "Grades d’obésité", "match", 1,
    "IMC et classe : appariez.",
    ["Appariement"],
    ["Poids", "Corpulence"],
    "Classification",
    "IMC 25-29,9 : surpoids ; 30-34,9 : obésité grade 1 ; 35-39,9 : grade 2 ; ≥ 40 : grade 3. Tour de taille : obésité abdominale si ≥ 94 cm chez l’homme et ≥ 80 cm chez la femme (IDF). Enfant : courbes de corpulence du carnet de santé (IMC > 97e percentile).",
    OMS, saisie=appariement(("IMC 27", "Surpoids"), ("IMC 32", "Obésité grade 1"), ("IMC 37", "Obésité grade 2"), ("IMC 42", "Obésité grade 3"))))
C(Carte("obes-n2-ex1", "253-05", "signes", "Examen du sujet obèse", "match", 3,
    "Signe à l’examen d’un obèse et orientation : appariez.",
    ["Appariement"],
    ["Poids", "Examen"],
    "Examen",
    "Mesurer le tour de taille à mi-distance entre le rebord costal inférieur et la crête iliaque (adiposité abdominale, plus délétère sur le plan cardiométabolique). Acanthosis nigricans (plaques pigmentées veloutées des plis) : insulinorésistance. Vergetures pourpres, peau fine, ecchymoses : hypercorticisme, cause rare d’obésité secondaire.",
    HAS, saisie=appariement(("Acanthosis nigricans", "Insulinorésistance"), ("Vergetures pourpres", "Hypercorticisme"), ("Tour de taille élevé", "Risque cardiométabolique"))))

# --- couverture 2026-12 (vague 26) ---
C(Carte("obes-r2-reb1", "253-04", "signes", "Rebond d’adiposité précoce", "truefalse", 3,
    "Courbe d’IMC et rebond d’adiposité : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Courbe"],
    "Alerte",
    "La courbe d’IMC augmente la première année, diminue jusqu’à 6 ans environ puis remonte (rebond d’adiposité). Rebond précoce (avant 6 ans) : risque d’obésité. Autres signaux d’alerte : ascension continue de la courbe depuis la naissance, changement rapide de couloir vers le haut.",
    HAS, saisie=vrai_faux("V Rebond normal vers 6 ans | Rebond normal vers 1 an", "V Précoce avant 6 ans : alerte | Précoce : signe rassurant", "V Montée de couloir : alerte | Montée de couloir : normale")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("obes-s2-bar1", "253-12", "prises-en-charge", "Chirurgie bariatrique : indications", "truefalse", 3,
    "Chirurgie bariatrique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Obésité", "Chirurgie"],
    "Indications",
    "Indications (HAS) : IMC ≥ 40 kg/m² ou ≥ 35 kg/m² avec au moins une comorbidité susceptible d’être améliorée, après échec d’une prise en charge médicale de 6 à 12 mois, décision pluridisciplinaire. Contre-indications : troubles graves du comportement alimentaire non stabilisés, addiction, absence de prise en charge médicale préalable, maladie mettant en jeu le pronostic vital à court terme. Après : supplémentation à vie, contraception non orale efficace avant une grossesse programmée.",
    HAS, saisie=vrai_faux("V IMC ≥ 35 avec comorbidité | IMC ≥ 30 sans comorbidité", "V Après échec médical | En première intention", "V TCA non stabilisé : contre-indication | TCA non stabilisé : indication")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("obes-u2-fac1", "253-09", "etiologies", "Excès pondéral de l’enfant", "match", 3,
    "Associer chaque profil d’obésité de l’enfant à son orientation.",
    ["Appariement"],
    ["Poids", "Croissance"],
    "Orientation",
    "Facteurs de l’excès pondéral de l’enfant : sédentarité, écrans, boissons sucrées, grignotage, manque de sommeil, difficultés psychologiques, obésité parentale. Obésité commune : taille normale ou avancée. Obésité avec ralentissement statural : cause endocrinienne (hypothyroïdie, hypercorticisme). Obésité précoce sévère avec signes associés : cause génétique (Prader-Willi).",
    HAS, saisie=appariement(("Croissance staturale ralentie", "Cause endocrinienne"), ("Taille normale ou avancée", "Obésité commune"), ("Début très précoce et hypotonie néonatale", "Prader-Willi"))))

# --- couverture 2026-12 (vague 32) ---
C(Carte("obes-z2-bar1", "253-10", "prises-en-charge", "Hyperphagie boulimique et chirurgie", "unique", 3,
    "Hyperphagie boulimique non stabilisée et chirurgie bariatrique ?",
    ["Contre-indication relative"],
    ["Poids", "Crises"],
    "Chirurgie",
    "L’hyperphagie boulimique (binge eating disorder) associe des épisodes récurrents de consommation d’une grande quantité de nourriture avec perte de contrôle ; elle doit être recherchée car elle modifie la prise en charge et constitue une contre-indication relative à la chirurgie si non stabilisée. Évaluation : prises extra-prandiales, taille des portions, carnet alimentaire.",
    HAS, saisie=unique("+Contre-indication relative", "Indication chirurgicale prioritaire", "Sans conséquence", "Indication d’anneau")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("obes-b3-rebd1", "253-04", "signes", "Courbe d’IMC normale", "truefalse", 2,
    "Courbe d’IMC de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Croissance"],
    "Courbe",
    "La courbe d’IMC augmente la première année, diminue jusqu’à 6 ans environ puis remonte (rebond d’adiposité) ; un rebond avant 6 ans (précoce) est un facteur de risque d’obésité ; signaux d’alerte : ascension continue de la courbe depuis la naissance, changement rapide de couloir vers le haut.",
    HAS, saisie=vrai_faux("V Augmente la première année | Diminue la première année", "V Ascension continue depuis la naissance : alerte | Ascension continue depuis la naissance : normale", "V Changement rapide de couloir : alerte | Changement de couloir vers le haut : normal")))
C(Carte("obes-b3-ex1", "253-05", "signes", "Obèse : hypercorticisme", "multiple", 2,
    "Obèse : signes d’examen faisant rechercher un hypercorticisme ?",
    ["Vergetures pourpres larges", "Amyotrophie proximale", "Peau fine avec ecchymoses"],
    ["Obésité", "Examen"],
    "Hypercorticisme",
    "Examen d’un obèse : poids, taille, IMC, tour de taille (mesuré à mi-distance entre le rebord costal et la crête iliaque), PA avec brassard adapté ; acanthosis nigricans (plaques pigmentées veloutées des plis : insulinorésistance) ; vergetures pourpres larges, amyotrophie proximale et une peau fine avec ecchymoses font rechercher un hypercorticisme, cause rare d’obésité secondaire ; troubles trophiques des membres inférieurs ; chez l’enfant : courbes de croissance, rebond d’adiposité précoce.",
    HAS, saisie=multiple("+Vergetures pourpres larges", "+Amyotrophie proximale", "+Peau fine avec ecchymoses", "Acanthosis nigricans isolé", "Hypertrichose isolée")))
C(Carte("obes-b3-pa1", "253-05", "signes", "Obèse : mesure de la PA", "unique", 1,
    "Obèse : précaution pour mesurer la pression artérielle ?",
    ["Brassard adapté au bras"],
    ["Obésité", "PA"],
    "Brassard",
    "Mesure de la PA chez l’obèse avec un brassard adapté au périmètre brachial (un brassard trop petit surestime la PA).",
    HAS, saisie=unique("+Brassard adapté au bras", "Mesure au poignet", "Mesure en position couchée", "Brassard pédiatrique serré")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("obes-c3-wern1", "253-12", "complications", "Bariatrique : carence en B1", "unique", 3,
    "Après chirurgie bariatrique, vomissements répétés : carence à prévenir ?",
    ["Vitamine B1"],
    ["Vitamine", "Neurologie"],
    "Carence",
    "Suivi après chirurgie bariatrique : supplémentation vitaminique à vie (multivitamines, B12, fer, calcium, vitamine D), suivi nutritionnel ; encéphalopathie de Gayet-Wernicke par carence en B1 si vomissements répétés ; contraception non orale efficace avant une grossesse programmée (12 à 18 mois après).",
    HASB, saisie=unique("+Vitamine B1", "Vitamine K", "Vitamine C", "Vitamine A liposoluble")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("obes-e3-evo1", "253-03", "mecanismes", "Obésité : défense du poids", "multiple", 3,
    "Après amaigrissement : mécanismes favorisant la reprise pondérale ?",
    ["Baisse de la leptine", "Hausse de la ghréline", "Baisse de la dépense de repos"],
    ["Poids", "Adaptation"],
    "Mécanismes",
    "Évolution naturelle de l’obésité : constitution (bilan énergétique positif), entretien, fluctuations (cycles de restriction et reprise : « yoyo »), chronicisation ; après amaigrissement : baisse de la dépense énergétique de repos, baisse de la leptine, augmentation de la ghréline et de la faim : le corps défend le poids le plus élevé atteint.",
    HAS, saisie=multiple("+Baisse de la leptine", "+Hausse de la ghréline", "+Baisse de la dépense de repos", "Hausse de la thermogenèse", "Hausse de la leptine")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("obes-f3-act1", "253-10", "methodologie", "Obésité : évaluation de l’activité physique", "multiple", 2,
    "Obésité : éléments de l’évaluation du mode de vie ?",
    ["Temps passé assis", "Carnet alimentaire", "Qualité du sommeil"],
    ["Poids", "Habitudes"],
    "Évaluation",
    "Évaluation du patient obèse : habitudes alimentaires (rythme des repas, grignotage, boissons sucrées, alcool, prises nocturnes, carnet alimentaire), troubles du comportement alimentaire (hyperphagie boulimique, syndrome d’alimentation nocturne), activité physique et sédentarité (temps d’écran, temps assis), sommeil, retentissement psychologique, contexte social.",
    HAS, saisie=multiple("+Temps passé assis", "+Carnet alimentaire", "+Qualité du sommeil", "Mesure de la température corporelle", "Groupe sanguin")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("obes-g3-tt1", "253-02", "seuils", "Obésité abdominale : homme", "unique", 2,
    "Tour de taille définissant l’obésité abdominale chez l’homme (IDF) ?",
    ["≥ 94 cm"],
    ["Poids", "Mesure"],
    "Seuil",
    "Obésité : IMC ≥ 30 kg/m² (grade 1 : 30-34,9 ; grade 2 : 35-39,9 ; grade 3 : ≥ 40) ; surpoids 25-29,9 ; obésité abdominale (IDF) : tour de taille ≥ 94 cm chez l’homme, ≥ 80 cm chez la femme ; enfant : courbes de corpulence (IOTF 30).",
    OMS, saisie=unique("+≥ 94 cm", "≥ 80 cm", "≥ 110 cm", "≥ 70 cm")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("obes-i3-reb1", "253-04", "signes", "Rebond d’adiposité précoce", "truefalse", 2,
    "Rebond d’adiposité : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Poids"],
    "Rebond",
    "Le rebond d’adiposité survient normalement vers 6 ans (remontée de la courbe d’IMC) ; un rebond plus précoce est associé à un risque accru d’obésité à l’adolescence et à l’âge adulte : c’est un facteur de risque d’obésité, à repérer même si l’IMC est encore normal.",
    HAS, saisie=vrai_faux("V Normalement vers 6 ans | Normalement vers 1 an", "V Rebond précoce : risque d’obésité | Rebond précoce : protection contre l’obésité", "F Repéré sur la courbe de taille | Repéré sur la courbe d’IMC")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("obes-j3-sec1", "253-06", "signes", "Obésité secondaire de l’enfant", "truefalse", 3,
    "Obésité secondaire de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Poids"],
    "Secondaire",
    "L’obésité commune de l’enfant s’accompagne d’une taille normale voire d’une avance staturale ; ralentissement statural → cause endocrinienne (hypothyroïdie, hypercorticisme) ; obésité génétique : début dans les premières années, mutations de la voie leptine-mélanocortine, syndrome de Prader-Willi (hypotonie néonatale) ; lésion hypothalamique, médicaments.",
    HAS, saisie=vrai_faux("V Avance staturale dans l’obésité commune | Ralentissement statural dans l’obésité commune", "V Hypotonie néonatale : Prader-Willi | Hypotonie néonatale : obésité commune", "F Début très précoce rassurant | Début très précoce évoquant une cause génétique")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("obes-k3-pec1", "253-11", "prises-en-charge", "Obésité : stratégie", "truefalse", 2,
    "Prise en charge de l’obésité : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poids", "Adulte"],
    "Stratégie",
    "Stratégie : modification durable du mode de vie (conseils diététiques personnalisés sans restriction drastique, activité physique, réduction du temps assis), soutien psychologique, puis médicament en complément selon les indications (sémaglutide et tirzépatide ont une AMM dans l’obésité de l’adulte, prise en charge restreinte), et chirurgie bariatrique en deuxième intention ; chez l’enfant, stabiliser le poids ou ralentir sa progression pendant la croissance ; les régimes très restrictifs favorisent la reprise de poids.",
    HAS, saisie=vrai_faux("V Régimes très restrictifs : reprise de poids | Régimes très restrictifs : succès durable", "V Enfant : ralentir la prise de poids pendant la croissance | Enfant : perte de poids rapide visée", "F Chirurgie bariatrique en première intention | Chirurgie bariatrique en deuxième intention")))
C(Carte("obes-k3-evo1", "253-03", "mecanismes", "Obésité : évolution naturelle", "order", 2,
    "Évolution naturelle de l’obésité : remettre les phases dans l’ordre",
    ["Ordre"],
    ["Poids", "Temps"],
    "Évolution",
    "Évolution naturelle de l’obésité : phase de constitution (prise de poids), puis phase de maintien avec nouvel équilibre à un poids plus élevé, puis résistance à l’amaigrissement liée aux adaptations biologiques (modifications des hormones de l’appétit, le corps défend le poids le plus élevé atteint) ; les cycles de restriction aggravent l’évolution.",
    HAS, saisie=ordre("Prise de poids progressive", "Stabilisation à un poids plus élevé", "Résistance à l’amaigrissement")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("obes-l3-ali1", "253-10", "prises-en-charge", "Obésité : évaluation alimentaire", "multiple", 2,
    "Obésité : points de l’évaluation des habitudes alimentaires ?",
    ["Prises extra-prandiales", "Taille des portions", "Hyperphagie boulimique"],
    ["Repas", "Poids"],
    "Évaluation",
    "Évaluation des habitudes alimentaires : rythme des repas, prises extra-prandiales (grignotage), taille des portions, densité énergétique, boissons sucrées et alcool, rapport émotionnel à l’alimentation ; l’hyperphagie boulimique (binge eating disorder : épisodes récurrents de consommation d’une grande quantité de nourriture avec perte de contrôle, sans comportement compensatoire) doit être recherchée car elle modifie la prise en charge et constitue une contre-indication relative à la chirurgie si non stabilisée.",
    HAS, saisie=multiple("+Prises extra-prandiales", "+Taille des portions", "+Hyperphagie boulimique", "Dosage de la leptine", "Couleur des yeux")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("obes-n3-reb1", "253-04", "signes", "Rebond d’adiposité précoce", "unique", 2,
    "Rebond d’adiposité : à partir de quel âge est-il précoce ?",
    ["Avant 6 ans"],
    ["Enfant", "Courbe"],
    "Rebond",
    "La courbe d’IMC augmente la première année, diminue jusqu’à ≈ 6 ans puis remonte (rebond d’adiposité) ; un rebond avant 6 ans est précoce et prédit un risque d’obésité ultérieure, même si l’IMC reste dans la norme ; il se repère en traçant la courbe de corpulence à chaque consultation ; une ascension de couloir est un autre signe d’alerte.",
    HASE, saisie=unique("+Avant 6 ans", "Avant 12 ans", "Avant 2 ans", "Avant 15 ans")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("obes-o3-ali1", "253-10", "signes", "Obésité : évaluation alimentaire", "multiple", 2,
    "Obésité : éléments à explorer dans les habitudes alimentaires ?",
    ["Prises extra-prandiales", "Boissons sucrées", "Sensations de faim et de satiété", "Crises d’hyperphagie"],
    ["Alimentation", "Poids"],
    "Évaluation",
    "Évaluation des habitudes alimentaires : rythme et structure des repas, prises extra-prandiales (grignotage), densité énergétique, boissons sucrées, les sensations de faim et de satiété, restriction cognitive ; l’hyperphagie boulimique (binge eating disorder) associe des épisodes récurrents de consommation d’une grande quantité de nourriture avec perte de contrôle, doit être recherchée car elle modifie la prise en charge et constitue une contre-indication relative à la chirurgie si non stabilisée.",
    HAS, saisie=multiple("+Prises extra-prandiales", "+Boissons sucrées", "+Sensations de faim et de satiété", "+Crises d’hyperphagie", "Groupe sanguin", "Couleur des yeux")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("obes-r3-obj1", "253-11", "prises-en-charge", "Obésité : objectif de perte de poids", "unique", 2,
    "Obésité de l’adulte : objectif initial habituel de perte de poids ?",
    ["5 à 15 % du poids"],
    ["Poids", "Objectif"],
    "Objectif",
    "Stratégie de prise en charge de l’obésité : objectif réaliste de perte de 5 à 15 % du poids, maintien à long terme, amélioration des comorbidités et de la qualité de vie ; mesures hygiéno-diététiques (activité physique, réduction du temps assis, alimentation), puis médicament en complément selon les indications (agonistes du GLP-1 et le tirzépatide ont une AMM dans l’obésité de l’adulte) ; chirurgie bariatrique selon les critères.",
    HAS, saisie=unique("+5 à 15 % du poids", "Retour à un IMC de 22", "30 % en 3 mois", "1 % par an")))
C(Carte("obes-r3-hyp1", "253-10", "maladies", "Hyperphagie boulimique", "unique", 2,
    "Hyperphagie boulimique : différence avec la boulimie ?",
    ["Pas de comportements compensatoires"],
    ["Alimentation", "Obésité"],
    "Différence",
    "Évaluation des habitudes alimentaires dans l’obésité : rythme des repas, grignotage, densité énergétique, tailles de portions ; l’hyperphagie boulimique (binge eating disorder) associe des épisodes récurrents de consommation d’une grande quantité de nourriture avec perte de contrôle, sans comportements compensatoires ; elle doit être recherchée car elle modifie la prise en charge.",
    HAS, saisie=unique("+Pas de comportements compensatoires", "Pas de sentiment de perte de contrôle pendant les crises", "Crises rares", "Poids toujours bas")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("obes-t3-soh1", "253-07", "maladies", "Obésité-hypoventilation : critères", "multiple", 2,
    "Syndrome obésité-hypoventilation : critères diagnostiques ?",
    ["IMC ≥ 30 kg/m²", "PaCO2 diurne ≥ 45 mmHg"],
    ["Obésité", "Ventilation"],
    "Critères",
    "Complications de l’obésité : apnées du sommeil, syndrome obésité-hypoventilation (IMC ≥ 30 avec hypercapnie diurne, PaCO2 ≥ 45 mmHg, en l’absence d’autre cause), stéatose, diabète, HTA, arthrose ; complications orthopédiques de l’enfant obèse : épiphysiolyse fémorale supérieure (douleur projetée de hanche au genou), genu valgum.",
    HAS, saisie=multiple("+IMC ≥ 30 kg/m²", "+PaCO2 diurne ≥ 45 mmHg", "Saturation nocturne normale", "IMC ≥ 25 kg/m² seulement")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-253-01", "253-02", "seuils", "Obésité", "unique", 4,
    "Obésité chez l’homme jeune : quelle graisse est la plus dangereuse ?",
    ["Viscérale"],
    ["Tour de taille", "Insulinorésistance"],
    "Repère",
    "La graisse abdominale profonde expose au diabète et aux maladies cardiovasculaires.",
    ("OMS · Obésité et surpoids, aide-mémoire", "https://www.who.int/fr/news-room/fact-sheets/detail/obesity-and-overweight"), saisie=unique("+Viscérale", "Sous-cutanée des cuisses", "Mammaire", "Brune cervicale")))
C(Carte("v70-253-02", "253-08", "etiologies", "Obésité", "unique", 5,
    "Travail de nuit : quel facteur favorise la prise de poids ?",
    ["Dette de sommeil"],
    ["Rythme circadien", "Ghréline augmentée"],
    "Risque",
    "Le manque de sommeil augmente la faim (ghréline) et diminue la satiété (leptine).",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Dette de sommeil", "Excès de lumière du jour", "Hydratation insuffisante", "Bruit des machines")))
C(Carte("v70-253-03", "253-08", "etiologies", "Obésité", "unique", 5,
    "Obésité de l’adulte avec vergetures pourpres et fonte musculaire : quelle cause ?",
    ["Syndrome de Cushing"],
    ["Fragilité cutanée", "Obésité du tronc"],
    "Étiologie",
    "Vergetures larges et pourpres, amyotrophie, ecchymoses : hypercorticisme.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Syndrome de Cushing", "Hypothyroïdie profonde", "Acromégalie débutante", "Insulinome")))
C(Carte("v70-253-04", "253-08", "etiologies", "Obésité", "unique", 5,
    "Lésion cérébrale à l’origine d’une prise de poids massive : quel siège ?",
    ["Hypothalamus"],
    ["Craniopharyngiome", "Faim insatiable"],
    "Anatomie",
    "L’atteinte hypothalamique (tumeur, chirurgie, irradiation) dérègle la satiété.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Hypothalamus", "Cervelet postérieur", "Lobe occipital", "Bulbe rachidien")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-253-05", "253-06", "mecanismes", "Obésité génétique", "unique", 7,
    "Obésité génétique non syndromique la plus fréquente : quel gène ?",
    ["MC4R"],
    ["Récepteur de la mélanocortine", "Satiété"],
    "Mécanisme",
    "2 à 3 % des obésités sévères ; le setmélanotide vise d’autres déficits de cette voie.",
    ("HAS · Surpoids et obésité de l’enfant et de l’adolescent, 2022", "https://www.has-sante.fr"), saisie=unique("+MC4R", "HFE", "CFTR", "FMR1")))
C(Carte("v70-253-06", "253-08", "sante-publique", "Obésité", "unique", 4,
    "Combien d’adultes français sont obèses ?",
    ["≈ 17 %"],
    ["IMC ≥ 30", "Un sur deux en surpoids"],
    "Santé publique",
    "En hausse, surtout chez les 18-24 ans.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+≈ 17 %", "≈ 1 %", "≈ 4 %", "≈ 60 %")))
C(Carte("v70-253-07", "253-11", "complications", "Chirurgie bariatrique", "unique", 7,
    "Vomissements répétés un mois après une sleeve, confusion : quelle vitamine injecter ?",
    ["Vitamine B1"],
    ["Ophtalmoplégie", "Ataxie"],
    "Nutrition",
    "Encéphalopathie de Gayet-Wernicke : thiamine IV avant tout glucosé.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Vitamine B1", "Vitamine B12", "Vitamine D", "Vitamine C")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-253-08", "253-07", "complications", "Obésité", "unique", 7,
    "Obésité : quelle maladie du foie dépister ?",
    ["Stéatose hépatique"],
    ["Fibrose possible", "Score FIB-4"],
    "Complication",
    "Elle touche les trois quarts des obèses.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Stéatose hépatique", "Hépatite A", "Hémochromatose", "Kyste hydatique")))
C(Carte("v70-253-09", "253-11", "prises-en-charge", "Obésité", "unique", 7,
    "Chirurgie bariatrique : à partir de quel IMC sans comorbidité ?",
    ["40"],
    ["Dès 35 si comorbidité", "Après échec de prise en charge"],
    "Seuil",
    "Préparation d’au moins six mois.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+40", "28", "30", "60")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-253-10", "253-02", "seuils", "Obésité", "unique", 7,
    "IMC de 52 : quel terme ?",
    ["Superobésité"],
    ["Au-delà de 50", "Bloc opératoire adapté"],
    "Repère",
    "Grade 3 dès 40.",
    ("OMS · Obésité et surpoids, aide-mémoire", "https://www.who.int/fr/news-room/fact-sheets/detail/obesity-and-overweight"), saisie=unique("+Superobésité", "Surpoids", "Obésité modérée", "Obésité de grade 2")))
C(Carte("v70-253-11", "253-02", "signes", "Obésité", "unique", 6,
    "IMC à 29 sans excès de graisse : chez qui ?",
    ["Culturiste"],
    ["Masse maigre", "Tour de taille normal"],
    "Acteur",
    "L’IMC ne distingue pas muscle et graisse.",
    ("OMS · Obésité et surpoids, aide-mémoire", "https://www.who.int/fr/news-room/fact-sheets/detail/obesity-and-overweight"), saisie=unique("+Culturiste", "Femme ménopausée", "Sujet sédentaire", "Patient cirrhotique maigre")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-253-12", "253-05", "signes", "Obésité", "unique", 7,
    "Obésité : quel signe d’examen des jambes évoque un lipœdème ?",
    ["Pieds épargnés"],
    ["Femme, symétrique", "Douleur au pincement"],
    "Exploration",
    "Le lymphœdème, lui, touche les orteils.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Pieds épargnés", "Pieds élargis", "Signe de Stemmer", "Ulcère malléolaire")))
C(Carte("v70-253-13", "253-07", "complications", "Obésité", "unique", 7,
    "Obésité et céphalées avec œdème papillaire : quelle maladie ?",
    ["Hypertension intracrânienne idiopathique"],
    ["Femme jeune", "Éclipses visuelles"],
    "Complication",
    "Perte de poids et acétazolamide.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Hypertension intracrânienne idiopathique", "Migraine avec aura", "Glaucome aigu", "Névralgie du trijumeau")))
C(Carte("v70-253-14", "253-07", "complications", "Obésité", "unique", 6,
    "Obésité : quelle articulation s’use le plus ?",
    ["Genou"],
    ["Gonarthrose", "Perte de poids antalgique"],
    "Complication",
    "La hanche est moins nettement liée.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Genou", "Cheville", "Coude", "Poignet")))
C(Carte("v70-253-15", "253-08", "medicaments", "Obésité", "unique", 7,
    "Épilepsie et surpoids : quel antiépileptique fait grossir ?",
    ["Valproate"],
    ["Appétit augmenté", "Ovaires polykystiques"],
    "Traitement",
    "Le topiramate, lui, fait maigrir.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Valproate", "Topiramate", "Lamotrigine", "Zonisamide")))
C(Carte("v70-253-16", "253-10", "signes", "Obésité", "unique", 7,
    "Grignotage : qu’est-ce qui le distingue d’une crise d’hyperphagie ?",
    ["Petites quantités répétées sans faim"],
    ["Pas de perte de contrôle brutale", "Automatique"],
    "Sémiologie",
    "Souvent devant un écran.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Petites quantités répétées sans faim", "Sensation d’étouffement", "Vomissements provoqués", "Réveil nocturne obligatoire")))
C(Carte("v70-253-17", "253-10", "sante-publique", "Obésité", "unique", 7,
    "Densité énergétique : quel aliment est le plus calorique pour 100 g ?",
    ["Huile"],
    ["9 kcal par gramme de lipides", "Trois verres mesureurs"],
    "Nutrition",
    "Sucres et protéines : 4 kcal/g.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Huile", "Pain", "Banane", "Yaourt nature")))
C(Carte("v70-253-18", "253-11", "sante-publique", "Obésité", "unique", 7,
    "Chirurgie bariatrique : combien de temps durent les suppléments vitaminiques ?",
    ["Toute la vie"],
    ["Bypass surtout", "Bilan annuel"],
    "Santé publique",
    "Vitamine B12, fer, vitamine D, calcium.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Toute la vie", "3 mois", "Jusqu’à l’IMC 30", "5 ans")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-253-19", "253-01", "sante-publique", "Obésité", "unique", 7,
    "Obésité sévère de grade 2 : quel IMC ?",
    ["35 à 39,9"],
    ["Chirurgie possible avec comorbidité", "OMS"],
    "Seuil",
    "Grade 3 : ≥ 40.",
    ("HAS · Surpoids et obésité de l’enfant et de l’adolescent, 2022", "https://www.has-sante.fr"), saisie=unique("+35 à 39,9", "25 à 29,9", "30 à 34,9", "45 à 49,9")))
C(Carte("v70-253-20", "253-03", "sante-publique", "Obésité", "unique", 7,
    "Poids regagné cinq ans après un régime restrictif : quelle proportion ?",
    ["80 % des patients"],
    ["Effet yoyo", "Suivi prolongé"],
    "Fréquence",
    "Éviter les régimes sévères.",
    ("HAS · Surpoids et obésité de l’enfant et de l’adolescent, 2022", "https://www.has-sante.fr"), saisie=unique("+80 % des patients", "5 % des patients", "20 % des patients", "Aucun patient")))
C(Carte("v70-253-21", "253-06", "etiologies", "Obésité", "unique", 7,
    "Obésité acquise après chirurgie d’une tumeur suprasellaire : quel mécanisme ?",
    ["Lésion hypothalamique"],
    ["Craniopharyngiome", "Hyperphagie brutale"],
    "Étiologie",
    "Panhypopituitarisme associé.",
    ("HAS · Surpoids et obésité de l’enfant et de l’adolescent, 2022", "https://www.has-sante.fr"), saisie=unique("+Lésion hypothalamique", "Carence en leptine", "Mutation MC4R", "Hyperinsulinisme congénital")))
C(Carte("v70-253-22", "253-09", "sante-publique", "Obésité de l’enfant", "unique", 7,
    "Obésité de l’enfant : quelle durée d’écran conseiller entre 6 et 12 ans ?",
    ["Moins de 2 heures/jour"],
    ["Pas d’écran avant 3 ans", "Une heure d’activité physique"],
    "Seuil",
    "Pas d’écran aux repas.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Moins de 2 heures/jour", "Moins de 10 heures/jour", "Aucune limite", "6 heures/jour")))
C(Carte("v70-253-23", "253-12", "medicaments", "Obésité", "unique", 7,
    "Chirurgie bariatrique : quelle technique est la plus pratiquée en France ?",
    ["Sleeve"],
    ["Gastrectomie longitudinale", "Reflux possible"],
    "Traitement",
    "Bypass : mieux si reflux ou diabète.",
    ("HAS · Obésité : prise en charge chirurgicale chez l’adulte, 2009 (actualisée 2024)", "https://www.has-sante.fr"), saisie=unique("+Sleeve", "Anneau gastrique", "Dérivation biliopancréatique", "Ballon")))
C(Carte("v70-253-24", "253-12", "complications", "Obésité", "unique", 7,
    "Bypass gastrique : quel malaise après un repas sucré ?",
    ["Dumping syndrome"],
    ["Sueurs, palpitations, diarrhée", "Fractionner les repas"],
    "Complication",
    "Tardif : hypoglycémie réactionnelle.",
    ("HAS · Obésité : prise en charge chirurgicale chez l’adulte, 2009 (actualisée 2024)", "https://www.has-sante.fr"), saisie=unique("+Dumping syndrome", "Hypoglycémie du jeûne", "Choc anaphylactique", "Syndrome carcinoïde")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-253-25", "253-10", "signes", "Comportement alimentaire", "unique", 7,
    "Craving : que désigne ce terme ?",
    ["Envie irrépressible d’un aliment"],
    ["Même sans faim", "Souvent sucré ou gras"],
    "Sémiologie",
    "Fréquent dans l’obésité avec hyperphagie.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Envie irrépressible d’un aliment", "Refus alimentaire", "Régurgitation volontaire", "Dégoût du sucre")))
C(Carte("v70-253-26", "253-11", "prises-en-charge", "Obésité de l’adulte", "unique", 7,
    "Chirurgie bariatrique : quel suivi biologique à vie ?",
    ["Vitamines et fer"],
    ["B12, D, folates", "Supplémentation"],
    "Prise en charge",
    "Un perdu de vue sur deux à cinq ans.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Vitamines et fer", "Lipides seuls", "Marqueurs tumoraux", "Sérologies")))
C(Carte("v70-253-27", "253-11", "complications", "Obésité de l’adulte", "unique", 7,
    "Perte de poids rapide : quelle complication biliaire prévenir ?",
    ["Lithiase vésiculaire"],
    ["Acide ursodésoxycholique", "Six mois après chirurgie"],
    "Repère",
    "Bile saturée en cholestérol.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Lithiase vésiculaire", "Cholangite sclérosante", "Kyste du cholédoque", "Hémobilie")))
C(Carte("v71-253-01", "253-09", "signes", "Courbe avant l’obésité", "unique", 4,
    "IMC qui remonte dès 3 ans au lieu de 6 : quel signe d’alerte ?",
    ["Rebond d’adiposité précoce"],
    ["Avant 6 ans", "Risque d’obésité"],
    "Signe",
    "Plus il est précoce, plus le risque d’obésité est élevé. On le voit seulement si l’on trace l’IMC.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Rebond d’adiposité précoce", "Cassure pondérale", "Avance de taille", "Puberté tardive")))
C(Carte("v71-253-02", "253-09", "etiologies", "Petit et gros", "unique", 5,
    "Obésité et petite taille chez un enfant : quel type de cause chercher ?",
    ["Endocrinienne"],
    ["Hypothyroïdie, Cushing", "Taille qui ralentit"],
    "Cause",
    "L’obésité commune s’accompagne au contraire d’une taille un peu avancée.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Endocrinienne", "Alimentaire", "Psychologique", "Scolaire")))
C(Carte("v71-253-03", "253-09", "prises-en-charge", "Temps d’écran", "unique", 3,
    "Écran de loisir entre 6 et 12 ans : quelle limite quotidienne ?",
    ["Moins de 2 heures"],
    ["Sommeil, activité physique", "Pas dans la chambre"],
    "Limite",
    "On conseille aussi une heure d’activité physique par jour et des repas sans écran.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Moins de 2 heures", "Moins de 6 heures", "Aucune limite", "Moins de 5 heures")))
C(Carte("v71-253-04", "253-09", "etiologies", "Nuits courtes", "unique", 4,
    "Quelle habitude nocturne favorise l’obésité de l’enfant ?",
    ["Sommeil insuffisant"],
    ["Écrans", "Faim augmentée"],
    "Habitude",
    "Moins de sommeil : plus de ghréline, moins de leptine.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Sommeil insuffisant", "Lecture au lit", "Veilleuse", "Chambre fraîche")))
C(Carte("v71-253-05", "253-09", "etiologies", "Avant de naître", "unique", 5,
    "Quelle exposition pendant la grossesse favorise l’obésité de l’enfant ?",
    ["Tabagisme maternel"],
    ["Diabète gestationnel aussi", "Petit poids puis rattrapage"],
    "Exposition",
    "Les 1 000 premiers jours comptent pour toute la vie.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Tabagisme maternel", "Vaccination", "Échographies", "Marche")))
C(Carte("v71-253-06", "253-12", "seuils", "Patienter avant bébé", "unique", 3,
    "Sleeve opérée en janvier, désir d’enfant : combien de temps garder une contraception ?",
    ["12 à 18 mois"],
    ["Poids stabilisé", "Carences corrigées"],
    "Délai",
    "On attend la stabilisation du poids.",
    ("HAS · Obésité : prise en charge chirurgicale chez l’adulte, 2009 (actualisée 2024)", "https://www.has-sante.fr"), saisie=unique("+12 à 18 mois", "1 à 2 mois", "3 à 4 mois", "5 à 6 ans")))
C(Carte("v71-253-07", "253-12", "complications", "Avant le sérum glucosé", "unique", 2,
    "Vomissements un mois après une sleeve, nystagmus débutant : que perfuser d’abord ?",
    ["Vitamine B1"],
    ["Gayet-Wernicke", "Avant tout glucosé"],
    "Carence",
    "Le glucose seul déclencherait l’encéphalopathie.",
    ("HAS · Obésité : prise en charge chirurgicale chez l’adulte, 2009 (actualisée 2024)", "https://www.has-sante.fr"), saisie=unique("+Vitamine B1", "Vitamine D", "Vitamine C", "Vitamine K")))
C(Carte("v71-253-08", "253-12", "medicaments", "Un estomac en manchon", "unique", 2,
    "Résection verticale des deux tiers de l’estomac : quelle intervention de l’obésité ?",
    ["Sleeve"],
    ["Irréversible", "Reflux possible"],
    "Intervention",
    "Le reflux gastro-œsophagien en est l’inconvénient.",
    ("HAS · Obésité : prise en charge chirurgicale chez l’adulte, 2009 (actualisée 2024)", "https://www.has-sante.fr"), saisie=unique("+Sleeve", "Bypass", "Anneau ajustable", "Dérivation biliopancréatique")))
C(Carte("v71-253-09", "253-12", "complications", "Le dessert qui fait transpirer", "unique", 3,
    "Vingt minutes après une pâtisserie, sueurs et diarrhée chez une opérée : quel syndrome ?",
    ["Dumping syndrome"],
    ["Vidange trop rapide dans le grêle", "Fractionner les repas"],
    "Syndrome",
    "On fractionne les repas et on évite les sucres rapides.",
    ("HAS · Obésité : prise en charge chirurgicale chez l’adulte, 2009 (actualisée 2024)", "https://www.has-sante.fr"), saisie=unique("+Dumping syndrome", "Syndrome du côlon irritable", "Syndrome de l’anse borgne", "Syndrome carcinoïde")))
C(Carte("v71-253-10", "253-06", "mecanismes", "Récepteur de la satiété", "unique", 3,
    "Setmélanotide : quel récepteur de la satiété stimule-t-il ?",
    ["MC4R"],
    ["Voie leptine-mélanocortine", "Hypothalamus"],
    "Récepteur",
    "Il freine l’appétit dans l’hypothalamus.",
    ("HAS · Surpoids et obésité de l’enfant et de l’adolescent, 2022", "https://www.has-sante.fr"), saisie=unique("+MC4R", "GLP-1R", "TRH-R", "D2R")))
C(Carte("v71-253-11", "253-06", "complications", "Après un craniopharyngiome", "unique", 2,
    "Craniopharyngiome opéré, faim constante : quel mécanisme ?",
    ["Lésion hypothalamique"],
    ["Centre de la satiété", "Diabète insipide possible"],
    "Mécanisme",
    "Le centre de la satiété est touché.",
    ("HAS · Surpoids et obésité de l’enfant et de l’adolescent, 2022", "https://www.has-sante.fr"), saisie=unique("+Lésion hypothalamique", "Atteinte de la thyroïde", "Tumeur du pancréas", "Trouble du goût")))
C(Carte("v71-253-12", "253-08", "maladies", "La nuit, le placard", "unique", 1,
    "Repas énormes et honteux, sans vomissement ni jeûne : quel trouble ?",
    ["Hyperphagie boulimique"],
    ["Perte de contrôle", "Une fois par semaine"],
    "Trouble",
    "Il touche près d’une personne obèse suivie sur trois.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Hyperphagie boulimique", "Anorexie mentale restrictive", "Pica", "Mérycisme")))
C(Carte("v71-253-13", "253-08", "etiologies", "Dormir pour maigrir", "unique", 1,
    "Ghréline en hausse, leptine en baisse : quel mode de vie en cause ?",
    ["Dette de sommeil"],
    ["Moins de six heures", "Horaires décalés"],
    "Facteur",
    "Le travail posté cumule ce facteur et le grignotage.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Dette de sommeil", "Régime riche en fibres", "Marche quotidienne", "Petit déjeuner copieux")))
C(Carte("v71-253-14", "253-08", "etiologies", "Le centre de la satiété", "unique", 2,
    "Craniopharyngiome opéré puis faim insatiable : quelle région est lésée ?",
    ["Hypothalamus"],
    ["Satiété perdue", "Diabète insipide"],
    "Région",
    "L’obésité y est résistante aux régimes.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Hypothalamus", "Cervelet médian", "Cortex occipital", "Thalamus postérieur")))
C(Carte("v71-253-15", "253-08", "medicaments", "Un antiépileptique qui pèse", "unique", 1,
    "Prise de poids, tremblement, perte de cheveux : quel antiépileptique ?",
    ["Valproate"],
    ["Tératogène majeur", "Sels d’acide gras"],
    "Médicament",
    "Il est interdit pendant la grossesse sauf exception très encadrée.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Valproate", "Topiramate", "Lamotrigine", "Lévétiracétam")))
C(Carte("v71-253-16", "253-08", "maladies", "Bras maigres, ventre rond", "unique", 1,
    "Obésité du tronc, ecchymoses et faiblesse des cuisses : quelle cause endocrinienne ?",
    ["Syndrome de Cushing"],
    ["Peau fine", "Freinage à la dexaméthasone"],
    "Cause",
    "Une prise de corticoïdes doit être cherchée d’abord.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Syndrome de Cushing", "Syndrome de Prader-Willi", "Hypothyroïdie", "Acromégalie")))
C(Carte("v71-253-17", "253-08", "etiologies", "Neuf mois et des kilos", "unique", 1,
    "Quelle période de la vie féminine laisse souvent des kilos en trop ?",
    ["Grossesse"],
    ["Diabète transitoire", "Post-partum"],
    "Circonstance",
    "Le poids non perdu à six mois tend à rester.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Grossesse", "Ménarche tardive", "Allaitement prolongé", "Phase lutéale")))
C(Carte("v71-253-18", "253-02", "seuils", "Au-delà de quarante", "unique", 1,
    "Obésité massive : quel IMC ouvre la discussion chirurgicale sans comorbidité ?",
    ["≥ 40 kg/m²"],
    ["Grade 3", "Six à douze mois de suivi avant"],
    "Seuil",
    "Dès 35 avec une comorbidité améliorable.",
    ("OMS · Obésité et surpoids, aide-mémoire", "https://www.who.int/fr/news-room/fact-sheets/detail/obesity-and-overweight"), saisie=unique("+≥ 40 kg/m²", "≥ 25 kg/m²", "≥ 28 kg/m²", "≥ 30 kg/m²")))
C(Carte("v71-253-19", "253-02", "seuils", "Le mètre ruban chez elle", "unique", 1,
    "Syndrome métabolique de la femme européenne : quel tour de taille ?",
    ["≥ 80 cm"],
    ["Critère IDF", "Mesure entre côte et crête iliaque"],
    "Seuil",
    "Le seuil américain est plus élevé, à 88 cm.",
    ("OMS · Obésité et surpoids, aide-mémoire", "https://www.who.int/fr/news-room/fact-sheets/detail/obesity-and-overweight"), saisie=unique("+≥ 80 cm", "≥ 65 cm", "≥ 110 cm", "≥ 120 cm")))
C(Carte("v71-253-20", "253-02", "seuils", "Le mètre ruban chez lui", "unique", 1,
    "Syndrome métabolique de l’homme européen : quel tour de taille ?",
    ["≥ 94 cm"],
    ["Critère IDF", "Mesure debout, en expiration"],
    "Seuil",
    "Le seuil américain est de 102 cm.",
    ("OMS · Obésité et surpoids, aide-mémoire", "https://www.who.int/fr/news-room/fact-sheets/detail/obesity-and-overweight"), saisie=unique("+≥ 94 cm", "≥ 75 cm", "≥ 125 cm", "≥ 130 cm")))
C(Carte("v71-253-21", "253-02", "seuils", "Le poids qui va bien", "unique", 1,
    "Corpulence normale de l’adulte : entre quelles bornes d’IMC ?",
    ["18,5 à 25 kg/m²"],
    ["Avant 70 ans", "OMS"],
    "Intervalle",
    "Après 70 ans, on parle de dénutrition dès 22.",
    ("OMS · Obésité et surpoids, aide-mémoire", "https://www.who.int/fr/news-room/fact-sheets/detail/obesity-and-overweight"), saisie=unique("+18,5 à 25 kg/m²", "15 à 18 kg/m²", "25 à 30 kg/m²", "28 à 32 kg/m²")))
C(Carte("v71-253-22", "253-02", "mecanismes", "La graisse qui compte", "unique", 1,
    "Quelle graisse libère le plus d’acides gras vers le foie ?",
    ["Viscérale"],
    ["Insulinorésistance", "Tour de taille"],
    "Graisse",
    "Le tour de taille l’estime mieux que l’IMC.",
    ("OMS · Obésité et surpoids, aide-mémoire", "https://www.who.int/fr/news-room/fact-sheets/detail/obesity-and-overweight"), saisie=unique("+Viscérale", "Sous-cutanée des cuisses", "Mammaire", "Brune du cou")))
C(Carte("v71-253-23", "253-02", "maladies", "Au-delà de la troisième classe", "unique", 2,
    "IMC à 55 : quel terme dépasse l’obésité de grade 3 ?",
    ["Superobésité"],
    ["IMC ≥ 50", "Risque opératoire majoré"],
    "Terme",
    "Le risque anesthésique et opératoire est majoré.",
    ("OMS · Obésité et surpoids, aide-mémoire", "https://www.who.int/fr/news-room/fact-sheets/detail/obesity-and-overweight"), saisie=unique("+Superobésité", "Surcharge pondérale modérée", "Obésité de grade 1", "Obésité gynoïde")))
C(Carte("v71-253-24", "253-02", "signes", "Lourd mais musclé", "unique", 1,
    "Quel profil fausse l’IMC vers le haut sans risque métabolique ?",
    ["Culturiste"],
    ["Masse maigre élevée", "Tour de taille normal"],
    "Profil",
    "Mesurer le tour de taille corrige l’erreur.",
    ("OMS · Obésité et surpoids, aide-mémoire", "https://www.who.int/fr/news-room/fact-sheets/detail/obesity-and-overweight"), saisie=unique("+Culturiste", "Femme ménopausée", "Sujet âgé dénutri", "Adolescent sédentaire")))
C(Carte("v71-253-25", "253-11", "medicaments", "Une injection hebdomadaire", "unique", 1,
    "Sémaglutide et liraglutide : quelle classe a changé le traitement de l’obésité ?",
    ["Agonistes du GLP-1"],
    ["Satiété accrue", "Vidange gastrique ralentie"],
    "Classe",
    "Ils ralentissent la vidange gastrique.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Agonistes du GLP-1", "Inhibiteurs de SGLT2", "Sulfamides", "Biguanides")))
C(Carte("v71-253-26", "253-11", "prises-en-charge", "Grandir sans grossir", "unique", 2,
    "Garçon de 8 ans obèse : quel but fixer à la famille ?",
    ["Réduire la pente de l’IMC"],
    ["Croissance préservée", "Pas de régime restrictif"],
    "Objectif",
    "Une perte de poids n’est pas exigée.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Réduire la pente de l’IMC", "Perdre dix kilos en un mois", "Atteindre un IMC de 20", "Supprimer un repas")))
C(Carte("v71-253-27", "253-11", "complications", "L’effet yo-yo", "unique", 1,
    "1 000 kcal par jour pendant deux mois : que se passe-t-il l’année suivante ?",
    ["Reprise de poids"],
    ["Souvent au-delà du départ", "Fonte musculaire"],
    "Conséquence",
    "Elle dépasse souvent le niveau de départ.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Reprise de poids", "Perte durable", "Diabète guéri", "Gain de masse maigre")))
C(Carte("v71-253-28", "253-11", "complications", "Avant le sérum glucosé", "unique", 2,
    "Sleeve il y a cinq semaines, vomissements, diplopie, marche ébrieuse : que perfuser ?",
    ["Vitamine B1"],
    ["Gayet-Wernicke", "Avant tout glucose"],
    "Traitement",
    "Elle se donne avant tout apport de glucose.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Vitamine B1", "Vitamine D", "Vitamine K", "Vitamine C")))
C(Carte("v71-253-29", "253-11", "biologie", "Des carences silencieuses", "unique", 2,
    "Opéré de l’obésité il y a dix ans : que surveiller chaque année au laboratoire ?",
    ["Vitamines et fer"],
    ["B12, D, B9", "NFS"],
    "Dosages",
    "Ils préviennent anémie et ostéomalacie.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Vitamines et fer", "Amylase et lipase", "CPK et LDH", "Ammoniémie et lactates")))
C(Carte("v71-253-30", "253-11", "seuils", "Deux portes d’entrée", "unique", 2,
    "Sémaglutide et obésité : quels critères de corpulence autorisent la prescription ?",
    ["≥ 30, ou 27 avec comorbidité"],
    ["En complément du régime", "Adulte"],
    "Indication",
    "Le régime et l’activité physique restent associés.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+≥ 30, ou 27 avec comorbidité", "≥ 25 sans autre critère", "≥ 40 seulement", "≥ 25, ou 23 avec comorbidité")))
C(Carte("v71-253-31", "253-11", "seuils", "Sans maladie associée", "unique", 1,
    "Opérer une obésité isolée : quel IMC faut-il atteindre ?",
    ["40"],
    ["Ou 35 avec complication", "Après six mois de suivi"],
    "Seuil",
    "Une complication associée abaisse ce seuil de cinq points.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+40", "27", "30", "50")))
C(Carte("v71-253-32", "253-11", "prises-en-charge", "Un comprimé pour toujours", "unique", 1,
    "Bypass gastrique : jusqu’à quand prendre des compléments de vitamines ?",
    ["Toute la vie"],
    ["Malabsorption définitive", "Suivi annuel"],
    "Durée",
    "La malabsorption créée est définitive.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Toute la vie", "Trois mois", "Un an", "Jusqu’au poids cible")))
C(Carte("v71-253-33", "253-11", "complications", "Quand la bile se concentre", "unique", 2,
    "Vingt kilos perdus en trois mois : quelle maladie biliaire prévenir par l’acide ursodésoxycholique ?",
    ["Lithiase vésiculaire"],
    ["Cholestérol en excès", "Six mois de prévention"],
    "Complication",
    "L’acide ursodésoxycholique la prévient six mois.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Lithiase vésiculaire", "Cholangite sclérosante", "Atrésie biliaire", "Kyste du cholédoque")))
C(Carte("v71-253-34", "253-10", "seuils", "Neuf cents calories", "unique", 1,
    "900 kcal pour 100 g : quel aliment du quotidien ?",
    ["Huile"],
    ["Lipides purs", "Satiété faible"],
    "Aliment",
    "Un lipide pur apporte 9 kcal par gramme.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Huile", "Pain blanc", "Riz cuit", "Viande maigre")))
C(Carte("v71-253-35", "253-10", "signes", "Il me faut du chocolat", "unique", 1,
    "Craving pour un produit précis, hors de toute faim : comment le définir ?",
    ["Envie irrépressible d’un aliment"],
    ["Notion commune avec les addictions", "Aliment gras ou sucré"],
    "Définition",
    "Le mot vient des addictions.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Envie irrépressible d’un aliment", "Dégoût soudain des aliments", "Peur de grossir", "Faim physiologique avant le repas")))
C(Carte("v71-253-36", "253-10", "maladies", "Le frigo à trois heures", "unique", 1,
    "Quart des calories après le dîner, insomnie, réveils pour manger, souvenir intact : quel trouble ?",
    ["Syndrome d’alimentation nocturne"],
    ["Conscience conservée", "Anorexie du matin"],
    "Diagnostic",
    "Le patient n’a pas faim le matin.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Syndrome d’alimentation nocturne", "Somnambulisme alimentaire", "Syndrome de Kleine-Levin", "Potomanie")))
C(Carte("v71-253-37", "253-10", "sante-publique", "Pas de bloc maintenant", "unique", 2,
    "Crises hyperphagiques hebdomadaires non traitées, demande de sleeve : quelle valeur a ce trouble ?",
    ["Contre-indication relative"],
    ["Suivi psychologique d’abord", "Réévaluation après stabilisation"],
    "Valeur",
    "On réévalue après stabilisation.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Contre-indication relative", "Indication prioritaire", "Contre-indication définitive", "Élément sans importance")))
C(Carte("v71-253-38", "253-10", "signes", "Un peu tout le temps", "unique", 1,
    "Biscuits picorés toute la journée devant l’écran, sans perte de contrôle : quel trait typique ?",
    ["Petites quantités répétées sans faim"],
    ["Pas de honte ni de perte de contrôle", "Environnement alimentaire"],
    "Trait",
    "Le contrôle n’est pas perdu, contrairement à la crise.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Petites quantités répétées sans faim", "Énorme quantité en vingt minutes", "Repas sautés puis jeûne", "Aliments mâchés et recrachés")))
C(Carte("v71-253-39", "253-07", "maladies", "Trop de CO2 en plein jour", "unique", 2,
    "IMC à 46, somnolence, PaCO2 à 52 mmHg éveillé, spirométrie peu perturbée : quel syndrome ?",
    ["Syndrome obésité-hypoventilation"],
    ["Ventilation nocturne", "Apnées souvent associées"],
    "Diagnostic",
    "Une ventilation nocturne est souvent nécessaire.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Syndrome obésité-hypoventilation", "Syndrome métabolique", "Syndrome hépato-pulmonaire", "Syndrome de Mendelson")))
C(Carte("v71-253-40", "253-07", "complications", "Une articulation qui porte", "unique", 1,
    "Surcharge pondérale depuis vingt ans : quelle articulation prothèse-t-on le plus tôt ?",
    ["Genou"],
    ["Arthrose fémoro-tibiale", "Perte de 5 % du poids utile"],
    "Articulation",
    "Perdre 5 % du poids soulage déjà.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Genou", "Épaule", "Coude", "Poignet")))
C(Carte("v71-253-41", "253-07", "complications", "Un nerf optique gonflé", "unique", 2,
    "Femme de 28 ans, IMC à 38, éclipses visuelles, ventricules normaux : quelle maladie ?",
    ["Hypertension intracrânienne idiopathique"],
    ["Pression du LCS élevée", "Acétazolamide, perte de poids"],
    "Maladie",
    "L’acétazolamide et la perte de poids la traitent.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Hypertension intracrânienne idiopathique", "Migraine ophtalmique", "Tumeur du cervelet", "Glaucome aigu")))
C(Carte("v71-253-42", "253-05", "mecanismes", "Le fil qui relie", "unique", 2,
    "Stéatose, acrochordons et ovaires polykystiques : quel mécanisme commun ?",
    ["Insulinorésistance"],
    ["Acanthosis nigricans", "Graisse viscérale"],
    "Mécanisme",
    "La perte de poids l’améliore nettement.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Insulinorésistance", "Carence en iode", "Excès de cortisol", "Déficit en leptine")))
C(Carte("v71-253-43", "253-05", "scores", "Plus parlant que la balance", "unique", 1,
    "IMC à 27 : quelle mesure ajouter pour estimer le risque métabolique ?",
    ["Tour de taille"],
    ["80 cm chez la femme, 94 chez l’homme", "Mètre ruban"],
    "Mesure",
    "La graisse viscérale compte plus que le poids.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Tour de taille", "Tour de cou", "Tour de poignet", "Pli tricipital")))
C(Carte("v71-253-44", "253-05", "scores", "Où passer le ruban", "unique", 2,
    "Patient debout, fin d’expiration : où passer le mètre ruban sur le ventre ?",
    ["Mi-distance côtes et crête iliaque"],
    ["Ruban horizontal, non serré", "Ligne axillaire moyenne"],
    "Repère",
    "Le ruban reste horizontal, sans comprimer.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Mi-distance côtes et crête iliaque", "Au niveau des mamelons", "Au niveau du pubis", "Sous le pli des fesses")))
C(Carte("v71-253-45", "253-05", "maladies", "Le visage rond, les cuisses fines", "unique", 2,
    "Obésité facio-tronculaire avec fonte des cuisses : quelle cause endocrinienne ?",
    ["Hypercorticisme"],
    ["Freinage minute ou cortisol salivaire", "Peau fine"],
    "Cause",
    "Une corticothérapie cachée est à chercher.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Hypercorticisme", "Hypothyroïdie", "Insulinome", "Acromégalie")))
C(Carte("v71-253-46", "253-05", "signes", "Des jambes en poteaux", "unique", 3,
    "Lipœdème ou lymphœdème : quel détail de l’examen oriente vers le premier ?",
    ["Pieds épargnés"],
    ["Femme, début à la puberté", "Ecchymoses faciles"],
    "Détail",
    "Le signe de Stemmer y est négatif.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Pieds épargnés", "Orteils gonflés", "Atteinte d’un seul côté", "Godet profond")))
C(Carte("v71-253-47", "253-04", "signes", "Le creux avant la remontée", "unique", 1,
    "Avant le rebond d’adiposité, comment évolue la corpulence ?",
    ["Diminution"],
    ["Enfant qui s’affine", "Jusqu’au rebond de 6 ans"],
    "Évolution",
    "Un rebond avant 6 ans annonce un risque d’obésité.",
    ("HAS · Surpoids et obésité de l’enfant et de l’adolescent, 2022", "https://www.has-sante.fr"), saisie=unique("+Diminution", "Augmentation régulière", "Plateau", "Oscillations")))
C(Carte("v71-253-48", "253-09", "signes", "Mou à la naissance, affamé ensuite", "unique", 2,
    "Obésité très précoce après une hypotonie néonatale : quel syndrome ?",
    ["Prader-Willi"],
    ["15q11-q13", "Hyperphagie"],
    "Syndrome",
    "Petites mains et retard mental complètent le tableau.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Prader-Willi", "Turner", "Marfan", "Klinefelter")))
C(Carte("v71-253-49", "253-09", "signes", "Large, mais petit", "unique", 2,
    "Obésité de l’enfant avec croissance staturale ralentie : quelle cause chercher ?",
    ["Une cause endocrinienne"],
    ["Cortisol, TSH", "Taille qui stagne"],
    "Cause",
    "Une taille avancée oriente vers une obésité commune.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Une cause endocrinienne", "Une cause alimentaire seule", "Une cause psychologique", "Une cause infectieuse")))
C(Carte("v71-253-50", "253-09", "signes", "Grand et gros", "unique", 1,
    "Obésité de l’enfant : quelle taille oriente vers une obésité commune ?",
    ["Une taille normale ou avancée"],
    ["Vitesse conservée", "Puberté un peu précoce"],
    "Taille",
    "Une croissance ralentie ferait chercher une endocrinopathie.",
    ("HAS · Obésité de l’adulte : prise en charge de 2e et 3e niveaux, 2022-2023", "https://www.has-sante.fr"), saisie=unique("+Une taille normale ou avancée", "Une taille en cassure", "Une taille à −3 DS", "Une taille figée")))
C(Carte("v71-253-51", "253-03", "mecanismes", "Le signal de satiété s’éteint", "unique", 2,
    "Après amaigrissement : quel signal du tissu adipeux diminue ?",
    ["La leptine"],
    ["Satiété", "Masse grasse"],
    "Signal",
    "La ghréline, elle, augmente.",
    ("HAS · Surpoids et obésité de l’enfant et de l’adolescent, 2022", "https://www.has-sante.fr"), saisie=unique("+La leptine", "La ghréline", "L’adrénaline", "La gastrine")))
C(Carte("v71-253-52", "253-03", "mecanismes", "L’hormone de la faim", "unique", 2,
    "Après amaigrissement : quelle hormone augmente et favorise la reprise ?",
    ["La ghréline"],
    ["Estomac", "Appétit"],
    "Hormone",
    "La dépense de repos diminue en même temps.",
    ("HAS · Surpoids et obésité de l’enfant et de l’adolescent, 2022", "https://www.has-sante.fr"), saisie=unique("+La ghréline", "La leptine", "L’insuline", "Le GLP-1")))
