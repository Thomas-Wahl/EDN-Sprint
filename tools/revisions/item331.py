"""Item 331 · Arrêt cardio-circulatoire."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

ERC = ("ERC 2021 · Réanimation avancée de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.010")
ERC_BLS = ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009")
ERC_PED = ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015")
ERC_EPI = ("ERC 2021 · Épidémiologie de l’arrêt cardiaque en Europe", "https://doi.org/10.1016/j.resuscitation.2021.02.007")
SFMU = ("SFMU · Référentiel de médecine d’urgence", "https://www.sfmu.org")

LOT = Lot(items=[331], theme={331: "cardio"}, icone={331: "heart"}, etiquette={331: "Arrêt cardiaque"})
C = LOT.cartes.append

C(Carte("acr-def", "331-01", "signes", "Reconnaissance de l’arrêt cardiaque", "multi", 1,
    "Critères de reconnaissance d’un arrêt cardiaque par un témoin ?",
    ["Inconscient, ne respire pas ou respiration anormale"],
    ["Piège", "Pouls non indispensable"],
    "Deux critères",
    "Arrêt cardio-circulatoire : arrêt de l’activité mécanique efficace du cœur. On le reconnaît chez une personne qui ne répond pas et ne respire pas ou respire anormalement (gasps). La prise du pouls n’est pas exigée du grand public et ne doit pas dépasser 10 s pour un soignant.",
    ERC_BLS, saisie=multiple("+Absence de réponse", "+Absence de respiration normale", "+Gasps", "Pupilles en mydriase obligatoires", "Cyanose"),
    precisions=[P("Durée maximale de la vérification de la respiration ?", ["10 secondes", "10 s"])]))
C(Carte("acr-chaine", "331-02", "prises-en-charge", "Chaîne de survie", "order", 1,
    "Ordonne les maillons de la chaîne de survie",
    ["Alerte, RCP, défibrillation, réanimation spécialisée"],
    ["Chaque minute sans RCP compte", "Témoin : premier maillon"],
    "Quatre maillons",
    "Chaîne de survie : reconnaissance précoce et alerte (15 ou 112), RCP précoce par le témoin, défibrillation précoce (DAE), réanimation spécialisée et soins post-réanimation.",
    ERC_BLS, saisie=ordre("Reconnaissance et alerte", "RCP précoce", "Défibrillation précoce", "Réanimation spécialisée et soins post-arrêt")))
C(Carte("acr-epid", "331-03", "sante-publique", "Épidémiologie de l’arrêt cardiaque", "truefalse", 4,
    "Vrai ou faux sur l’épidémiologie de l’arrêt cardiaque extrahospitalier",
    ["Survie autour de 5 à 10 %"],
    ["40 000 à 50 000 par an en France", "Témoin : RCP dans moins de la moitié des cas"],
    "Pronostic",
    "En France, environ 40 000 à 50 000 arrêts cardiaques extrahospitaliers par an ; survie à la sortie de l’hôpital d’environ 5 à 10 %. La RCP par un témoin multiplie la survie par 2 à 3. Chez l’enfant, l’arrêt est rare et de pronostic plus sombre.",
    ERC_EPI, saisie=vrai_faux("V La survie est inférieure à 10 % | La survie dépasse 40 %", "V La RCP du témoin double ou triple la survie | La RCP du témoin n’influe pas sur la survie",
                              "F La plupart des arrêts surviennent à l’hôpital | La plupart des arrêts surviennent hors de l’hôpital", "V L’arrêt cardiaque de l’enfant est rare | L’arrêt cardiaque de l’enfant est fréquent")))
C(Carte("acr-causes", "331-04", "etiologies", "Causes réversibles d’arrêt cardiaque", "sort", 2,
    "Range chaque cause réversible : « 4 H » ou « 4 T » ?",
    ["4 H : hypoxie, hypovolémie, kaliémie, hypothermie"],
    ["Rechercher pendant la RCP", "Échographie"],
    "4 H 4 T",
    "4 H : hypoxie, hypovolémie, hypo- ou hyperkaliémie et troubles métaboliques, hypothermie. 4 T : thrombose coronaire ou pulmonaire, tamponnade, pneumothorax suffocant (tension), toxiques. Chez l’adulte, la cause est surtout cardiaque (SCA, troubles du rythme).",
    ERC, saisie=tri("4 H", "4 T", a=["Hypoxie", "Hypovolémie", "Hyperkaliémie", "Hypothermie"],
                    b=["Tamponnade", "Pneumothorax suffocant", "Embolie pulmonaire", "Intoxication"])))
C(Carte("acr-causes-enf", "331-04", "etiologies", "Causes de l’arrêt de l’enfant", "single", 2,
    "Cause la plus fréquente d’arrêt cardiaque chez l’enfant ?",
    ["Hypoxie d’origine respiratoire"],
    ["Asphyxie", "FV rare"],
    "Mécanisme",
    "Chez l’enfant, l’arrêt est surtout la conséquence d’une hypoxie (détresse respiratoire, noyade, inhalation, mort inattendue du nourrisson), plus rarement circulatoire (choc, traumatisme) ; une cause cardiaque primitive est rare.",
    ERC_PED, saisie=unique("+Hypoxie d’origine respiratoire", "Fibrillation ventriculaire primitive", "Infarctus du myocarde", "Hyperkaliémie")))
C(Carte("acr-flow", "331-05", "maladies", "No-flow et low-flow", "match", 3,
    "Associe chaque durée à sa définition",
    ["No-flow : arrêt sans RCP"],
    ["Pronostic", "Facteurs de survie neurologique"],
    "Débit",
    "No-flow : temps entre l’arrêt et le début de la RCP (aucun débit). Low-flow : durée de la RCP jusqu’à la reprise d’une activité circulatoire spontanée (débit faible). Tous deux conditionnent le pronostic neurologique.",
    ERC, saisie=appariement(("De l’arrêt au début du massage", "No-flow"), ("Du début du massage à la reprise circulatoire", "Low-flow"),
                            ("Pouls et pression artérielle retrouvés", "Reprise d’activité circulatoire spontanée"))))
C(Carte("acr-ventil", "331-06", "seuils", "Rapport compressions-insufflations", "recall", 1,
    "Rapport compressions/insufflations chez l’adulte ?",
    ["30/2", "30 pour 2", "30:2", "30 compressions pour 2 insufflations"],
    ["Insufflation de 1 seconde", "Soulèvement du thorax"],
    "Compressions avant tout",
    "Adulte : 30 compressions pour 2 insufflations d’environ 1 s, chacune soulevant le thorax (≈ 500 à 600 mL), en oxygène pur dès que possible. Après intubation : 10 insufflations par minute sans interrompre les compressions.",
    ERC_BLS, precisions=[P("Fréquence des insufflations après intubation ?", ["10 par minute", "10/min", "10"])]))
C(Carte("acr-ventil2", "331-06", "prises-en-charge", "Ventilation pendant la RCP", "truefalse", 2,
    "Vrai ou faux sur la ventilation pendant la réanimation",
    ["Compressions seules acceptables pour le témoin non formé"],
    ["Éviter l’hyperventilation", "Oxygène pur"],
    "Ventilation",
    "Le témoin non formé ou réticent fait des compressions seules. Le secouriste ventile au masque (30/2) avec une FiO2 maximale ; il évite les insufflations trop longues ou trop amples (distension gastrique, baisse du retour veineux).",
    ERC_BLS, saisie=vrai_faux("V Le témoin non formé peut masser sans ventiler | Le témoin non formé doit ventiler avant de masser", "V L’oxygène est donné à la FiO2 maximale | L’oxygène est limité à 2 L/min",
                              "F L’hyperventilation améliore le pronostic | L’hyperventilation aggrave le pronostic", "V Chaque insufflation dure environ 1 seconde | Chaque insufflation dure environ 5 secondes")))
C(Carte("acr-rcp", "331-07", "prises-en-charge", "Compressions thoraciques de l’adulte", "match", 1,
    "Associe chaque paramètre des compressions à sa valeur",
    ["100 à 120 par minute, 5 à 6 cm"],
    ["Milieu du sternum", "Relâchement complet"],
    "Qualité",
    "Compressions de qualité : au milieu du thorax (moitié inférieure du sternum), 100 à 120/min, profondeur 5 à 6 cm, relâchement complet, interruptions minimales, relais toutes les 2 minutes.",
    ERC_BLS, saisie=appariement(("Fréquence", "100 à 120 par minute"), ("Profondeur", "5 à 6 cm"), ("Relais du sauveteur", "Toutes les 2 minutes"))))
C(Carte("acr-algo", "331-07", "prises-en-charge", "Algorithme de réanimation de base", "order", 1,
    "Ordonne la conduite du témoin face à un adulte inanimé",
    ["Sécurité, conscience, alerte et respiration, RCP, DAE"],
    ["Appeler le 15 ou le 112", "DAE dès qu’il arrive"],
    "Séquence",
    "Sécuriser, vérifier la conscience, alerter (15 ou 112, haut-parleur), libérer les voies aériennes et vérifier la respiration (≤ 10 s), faire chercher un DAE, débuter 30 compressions et 2 insufflations, brancher le DAE dès son arrivée. ERC 2025 : appeler dès que la victime ne répond pas, sans attendre d’avoir vérifié la respiration ; en 2021, on la vérifiait avant d’appeler.",
    ERC_BLS, saisie=ordre("Sécuriser la zone", "Vérifier la conscience", "Alerter le 15 et vérifier la respiration", "Débuter les compressions", "Brancher le DAE")))
C(Carte("acr-als", "331-07", "prises-en-charge", "Réanimation spécialisée", "sort", 3,
    "Range chaque rythme : choquable ou non choquable ?",
    ["Choquables : FV, TV sans pouls"],
    ["Analyse toutes les 2 minutes", "Deux branches de l’algorithme"],
    "Choquable",
    "Rythmes choquables : fibrillation ventriculaire et tachycardie ventriculaire sans pouls (choc puis 2 min de RCP). Non choquables : asystolie et activité électrique sans pouls (RCP et adrénaline dès que possible).",
    ERC, saisie=tri("Choquable", "Non choquable", a=["Fibrillation ventriculaire", "TV sans pouls"], b=["Asystolie", "Activité électrique sans pouls"])))
C(Carte("acr-dae", "331-08", "prises-en-charge", "Défibrillateur", "truefalse", 2,
    "Vrai ou faux sur l’utilisation d’un défibrillateur",
    ["Ne pas toucher la victime pendant l’analyse"],
    ["Reprendre le massage aussitôt après le choc", "Électrodes sous la clavicule droite et sous l’aisselle gauche"],
    "Sécurité",
    "Électrodes : sous la clavicule droite et sur la ligne axillaire gauche. Personne ne touche la victime pendant l’analyse et le choc ; les compressions reprennent immédiatement après le choc, sans vérifier le pouls. Défibrillateur manuel : premier choc biphasique de 150 à 200 J.",
    ERC, saisie=vrai_faux("V Personne ne touche la victime pendant l’analyse | On maintient le massage pendant l’analyse", "V Le massage reprend immédiatement après le choc | Le massage reprend après vérification du pouls",
                          "F On vérifie le pouls juste après chaque choc | On reprend le massage sans vérifier le pouls après le choc", "V Le DAE est utilisable par le grand public | Le DAE est réservé aux secouristes formés")))
C(Carte("acr-voies", "331-09", "prises-en-charge", "Voies d’abord en urgence", "single", 3,
    "Échec de voie veineuse périphérique pendant la RCP : voie suivante ?",
    ["Intra-osseuse"],
    ["Voie intratrachéale abandonnée", "Pas de voie centrale en urgence"],
    "IV puis IO",
    "Voie veineuse périphérique en première intention ; en cas d’échec, voie intra-osseuse (tibia proximal, humérus). La voie intratrachéale n’est plus recommandée.",
    ERC, saisie=unique("+Voie intra-osseuse", "Voie intratrachéale", "Voie veineuse centrale", "Voie intramusculaire"),
    precisions=[P("Voie d’abord abandonnée pour l’adrénaline ?", ["Intratrachéale", "Voie intratrachéale", "Endotrachéale"])]))
C(Carte("acr-adre", "331-10", "medicaments", "Adrénaline dans les rythmes non choquables", "recall", 2,
    "Dose d’adrénaline IV au cours d’une asystolie chez l’adulte ?",
    ["1 mg", "1 milligramme", "1 mg IV"],
    ["Dès que possible", "Toutes les 3 à 5 minutes"],
    "Dose fixe adulte",
    "Rythme non choquable : adrénaline 1 mg IV ou IO dès que possible, puis toutes les 3 à 5 minutes (un cycle sur deux), sans interrompre la RCP.",
    ERC, precisions=[P("Intervalle entre deux injections ?", ["3 à 5 minutes", "3-5 min", "Toutes les 4 minutes"])]))
C(Carte("acr-med", "331-11", "medicaments", "Médicaments des rythmes choquables", "match", 3,
    "FV persistante : associe chaque médicament à son moment",
    ["Après le 3e choc : adrénaline et amiodarone 300 mg"],
    ["Adrénaline puis toutes les 3 à 5 min", "Antiarythmique en deux temps"],
    "Après le 3e choc",
    "FV/TV sans pouls réfractaire : après le 3e choc, adrénaline 1 mg (puis toutes les 3 à 5 min) et amiodarone 300 mg ; amiodarone 150 mg après le 5e choc. Lidocaïne si amiodarone indisponible.",
    ERC, saisie=appariement(("Adrénaline 1 mg", "Après le 3e choc"), ("Amiodarone 300 mg", "Après le 3e choc, en bolus"), ("Amiodarone 150 mg", "Après le 5e choc"))))
C(Carte("acr-etio", "331-12", "prises-en-charge", "Traitement étiologique", "match", 3,
    "Associe chaque cause d’arrêt à son traitement",
    ["Pneumothorax suffocant : exsufflation"],
    ["Pendant ou après la RCP", "Échographie au lit"],
    "Cause",
    "SCA : coronarographie après reprise circulatoire (en urgence si sus-décalage). Embolie pulmonaire massive : thrombolyse et RCP prolongée. Pneumothorax suffocant : exsufflation. Tamponnade : péricardiocentèse. Hyperkaliémie : calcium. Hypothermie : réchauffement, ECMO.",
    ERC, saisie=appariement(("Pneumothorax suffocant", "Exsufflation"), ("Embolie pulmonaire massive", "Thrombolyse"), ("Tamponnade", "Péricardiocentèse"),
                            ("Sus-décalage ST après reprise", "Coronarographie"), ("Hyperkaliémie", "Sels de calcium"))))
C(Carte("acr-arret", "331-13", "prises-en-charge", "Arrêt de la réanimation", "multi", 4,
    "Éléments qui orientent vers l’arrêt de la réanimation ?",
    ["Asystolie > 20 min de RCP spécialisée sans cause réversible"],
    ["Décision collégiale", "Hypothermie : prolonger"],
    "Futilité",
    "L’arrêt de la RCP peut être décidé collégialement si asystolie persistante après plus de 20 minutes de réanimation spécialisée sans cause réversible, no-flow prolongé, souhaits exprimés (directives anticipées), comorbidités terminales. Prolonger en cas d’hypothermie, d’intoxication ou d’embolie thrombolysée.",
    ERC, saisie=multiple("+Asystolie persistante plus de 20 minutes", "+Absence de cause réversible", "+Directives anticipées refusant la réanimation", "Hypothermie profonde", "Intoxication médicamenteuse")))
C(Carte("acr-ped-algo", "331-14", "prises-en-charge", "Réanimation de l’enfant", "order", 2,
    "Ordonne la réanimation de base d’un enfant inanimé par un soignant",
    ["5 insufflations, puis 15 compressions/2 insufflations"],
    ["Cause hypoxique", "Alerter tôt"],
    "5 insufflations",
    "Enfant qui ne respire pas normalement : ouvrir les voies aériennes, 5 insufflations initiales, puis compressions avec rapport 15/2 (soignants). Alerter le 15 dès que possible (haut-parleur) ; DAE dès qu’il est disponible.",
    ERC_PED, saisie=ordre("Libérer les voies aériennes", "Cinq insufflations initiales", "Quinze compressions", "Deux insufflations")))
C(Carte("acr-ped-comp", "331-14", "seuils", "Compressions chez l’enfant", "match", 3,
    "Associe chaque paramètre pédiatrique à sa valeur",
    ["Profondeur : un tiers du thorax"],
    ["Nourrisson : deux pouces", "Rapport 15/2"],
    "Pédiatrie",
    "Compressions : 100 à 120/min, profondeur d’un tiers du diamètre antéropostérieur (≈ 4 cm nourrisson, 5 cm enfant). Nourrisson : deux pouces en encerclant le thorax. Rapport 15/2 pour les soignants.",
    ERC_PED, saisie=appariement(("Profondeur", "Un tiers du thorax"), ("Rapport soignant", "15 pour 2"), ("Technique chez le nourrisson", "Deux pouces en encerclant"))))
C(Carte("acr-ped-med", "331-14", "medicaments", "Doses pédiatriques", "match", 4,
    "Associe chaque traitement pédiatrique à sa dose",
    ["Adrénaline 10 µg/kg, choc 4 J/kg"],
    ["Dose maximale adulte", "Poids estimé"],
    "Par kilo",
    "Enfant : adrénaline 10 µg/kg (max 1 mg) toutes les 3 à 5 min ; choc électrique 4 J/kg ; amiodarone 5 mg/kg après le 3e et le 5e choc.",
    ERC_PED, saisie=appariement(("Adrénaline", "10 µg/kg"), ("Choc électrique", "4 J/kg"), ("Amiodarone", "5 mg/kg"))))
C(Carte("acr-ped-meca", "331-15", "mecanismes", "Mécanisme de l’arrêt pédiatrique", "order", 3,
    "Ordonne la séquence habituelle de l’arrêt hypoxique de l’enfant",
    ["Hypoxie, bradycardie, asystolie"],
    ["Rythme non choquable", "Prévenir en traitant la détresse"],
    "Asphyxique",
    "L’arrêt de l’enfant est surtout asphyxique : détresse respiratoire, hypoxie, bradycardie, puis asystolie ou activité électrique sans pouls. Une bradycardie < 60/min avec signes de mauvaise perfusion impose déjà le massage.",
    ERC_PED, saisie=ordre("Détresse respiratoire", "Hypoxie", "Bradycardie", "Asystolie"),
    precisions=[P("Fréquence cardiaque imposant le massage chez l’enfant mal perfusé ?", ["< 60/min", "60", "Moins de 60"])]))
C(Carte("acr-ped-epi", "331-15", "sante-publique", "Épidémiologie de l’arrêt de l’enfant", "truefalse", 3,
    "Vrai ou faux sur l’arrêt cardiaque de l’enfant",
    ["Surtout le nourrisson, cause respiratoire"],
    ["Mort inattendue du nourrisson", "Noyade, traumatismes"],
    "Épidémiologie",
    "L’arrêt pédiatrique touche surtout le nourrisson (mort inattendue, causes respiratoires) ; chez l’enfant plus grand, noyades et traumatismes dominent. La FV est rare (cardiopathie, électrisation).",
    ERC_PED, saisie=vrai_faux("V Le nourrisson est le plus touché | L’adolescent est le plus touché", "F La FV est le premier rythme observé | L’asystolie ou la bradycardie est le premier rythme observé", "V La noyade est une cause chez l’enfant | La noyade n’est pas une cause chez l’enfant",
                              "V Le pronostic dépend de la rapidité de la ventilation | Le pronostic ne dépend pas de la ventilation")))
C(Carte("acr-ped-min", "331-16", "prises-en-charge", "Premières minutes chez l’enfant", "multi", 3,
    "Gestes des premières minutes d’un arrêt pédiatrique ?",
    ["Ventiler, masser, alerter, DAE pédiatrique"],
    ["Oxygénation prioritaire", "Défibrillation"],
    "Priorité",
    "Premières minutes : libération des voies aériennes et 5 insufflations, massage, alerte précoce, ventilation au masque en oxygène pur, DAE avec électrodes pédiatriques (ou adultes en position antéropostérieure), accès IO rapide.",
    ERC_PED, saisie=multiple("+Cinq insufflations initiales", "+Ventilation au masque en oxygène pur", "+DAE avec électrodes pédiatriques", "+Voie intra-osseuse si pas de veine", "Attendre le pouls avant de masser", "Massage cardiaque à une main chez le nouveau-né")))

LOT.combos += [
    ("Réanimation de base", ["acr-def", "acr-algo", "acr-rcp", "acr-ventil", "acr-dae"]),
    ("Réanimation spécialisée", ["acr-als", "acr-adre", "acr-med", "acr-voies", "acr-causes"]),
    ("Enfant", ["acr-ped-algo", "acr-ped-comp", "acr-ped-med", "acr-causes-enf"]),
]

# --- variantes 2026-12 ---
C(Carte("acr-v-ped", "331-16", "prises-en-charge", "Arrêt cardiaque de l’enfant", "single", 6,
    "Arrêt cardiaque de l’enfant : premier geste après libération des voies aériennes ?",
    ["Cinq insufflations"],
    ["Bouche-à-bouche", "Oxygéner", "Avant le massage"],
    "Cause respiratoire",
    "Arrêt de l’enfant : libérer les voies aériennes, 5 insufflations initiales, puis compressions thoraciques (15 compressions pour 2 insufflations pour les secouristes), alerte (après 1 minute de RCP si seul), défibrillateur avec électrodes pédiatriques dès que possible.",
    ERC_PED, saisie=unique("+Cinq insufflations", "30 compressions d’emblée", "Choc électrique immédiat", "Adrénaline intraosseuse")))
C(Carte("acr-v-ped-meca", "331-15", "mecanismes", "Mécanisme de l’arrêt de l’enfant", "single", 6,
    "Mécanisme le plus fréquent de l’arrêt cardiaque de l’enfant ?",
    ["Hypoxique"],
    ["Respiratoire", "Bradycardie", "Nourrisson"],
    "Pas d’abord le cœur",
    "Chez l’enfant, l’arrêt cardiaque est surtout secondaire à une hypoxie (cause respiratoire, noyade, inhalation, sepsis) : hypoxie puis bradycardie puis asystolie. Les rythmes choquables sont rares. Le nourrisson est le plus touché (dont la mort inattendue du nourrisson).",
    ERC_PED, saisie=unique("+Hypoxique", "Fibrillation ventriculaire", "Embolie pulmonaire", "Coronarien")))
C(Carte("acr-v-def", "331-01", "signes", "Reconnaître un arrêt cardiaque", "truefalse", 5,
    "Reconnaissance d’un arrêt cardiaque par un témoin : vrai ou faux ?",
    ["Inconscient, respiration absente ou anormale"],
    ["Réponse", "Souffle", "Gasps"],
    "Sans prendre le pouls",
    "Arrêt cardio-circulatoire : arrêt de l’activité mécanique efficace du cœur. Un témoin le reconnaît devant une victime qui ne répond pas et ne respire pas ou respire anormalement (gasps), sans rechercher le pouls : alerter, masser, défibriller.",
    ERC_BLS, saisie=vrai_faux("V Des gasps sont une respiration anormale | Des gasps sont une respiration efficace",
                              "V Le témoin n’a pas à prendre le pouls | Le témoin doit prendre le pouls avant de masser",
                              "F Une victime inconsciente qui respire normalement est en arrêt | Une victime inconsciente qui respire normalement n’est pas en arrêt")))
C(Carte("acr-v-chaine", "331-02", "prises-en-charge", "Chaîne de survie", "single", 6,
    "Premier maillon de la chaîne de survie ?",
    ["Alerte précoce"],
    ["15 ou 112", "Reconnaître", "Appel"],
    "Avant le massage",
    "Chaîne de survie : 1) reconnaissance et alerte précoces (15, 112), 2) RCP précoce par les témoins, 3) défibrillation précoce (DAE), 4) réanimation spécialisée et soins post-réanimation. Chaque minute sans RCP réduit la survie d’environ 10 %.",
    ERC_BLS, saisie=unique("+Alerte précoce", "Défibrillation", "Massage cardiaque", "Réanimation spécialisée")))
C(Carte("acr-w-ped-insuf", "331-16", "prises-en-charge", "Arrêt cardiaque de l’enfant", "single", 6,
    "Enfant inanimé ne respirant pas : nombre d’insufflations initiales ?",
    ["5"],
    ["Hypoxie", "Bouche-à-bouche", "Avant le massage"],
    "Spécificité pédiatrique",
    "Enfant inanimé qui ne respire pas normalement : libérer les voies aériennes, 5 insufflations initiales, puis compressions thoraciques 15:2 (soignants), alerte, DAE dès que possible. L’arrêt pédiatrique est le plus souvent d’origine hypoxique.",
    ERC_PED, saisie=unique("+5", "2", "10", "Massage d’emblée sans insufflation")))
C(Carte("acr-w-ped-ratio", "331-16", "seuils", "Arrêt cardiaque de l’enfant", "single", 6,
    "RCP pédiatrique par des soignants : rapport compressions/insufflations ?",
    ["15:2"],
    ["Enfant", "Deux sauveteurs", "Cycles"],
    "Rapport pédiatrique",
    "RCP pédiatrique (soignants) : 15 compressions pour 2 insufflations, fréquence 100-120/min, dépression d’un tiers du diamètre antéropostérieur du thorax (≈ 4 cm nourrisson, ≈ 5 cm enfant). Adulte : 30:2.",
    ERC_PED, saisie=unique("+15:2", "30:2", "5:1", "3:1 comme chez le nouveau-né en salle")))
C(Carte("acr-w-ped-epi", "331-15", "mecanismes", "Épidémiologie de l’arrêt de l’enfant", "single", 6,
    "Arrêt cardiaque de l’enfant : rythme initial le plus fréquent ?",
    ["Asystolie ou bradycardie extrême"],
    ["Hypoxie", "Non choquable", "Terminal"],
    "Rythme le plus fréquent",
    "Chez l’enfant, l’arrêt est surtout secondaire à une hypoxie (détresse respiratoire) ou à un choc : rythme initial le plus souvent non choquable (asystolie, bradycardie extrême, activité électrique sans pouls). La FV est rare (≈ 5-15 %), plus fréquente chez l’adolescent ou sur cardiopathie.",
    ERC_PED, saisie=unique("+Asystolie ou bradycardie extrême", "Fibrillation ventriculaire", "Tachycardie ventriculaire", "Torsade de pointes sur QT long congénital")))
C(Carte("acr-w-ped-cause", "331-15", "etiologies", "Épidémiologie de l’arrêt de l’enfant", "truefalse", 6,
    "Causes de l’arrêt cardiaque de l’enfant : vrai ou faux ?",
    ["Hypoxie, choc"],
    ["Respiratoire", "Nourrisson", "Pronostic"],
    "Arrêt secondaire",
    "Arrêt cardiaque pédiatrique : principalement secondaire (insuffisance respiratoire, choc, traumatisme, noyade) ; cause cardiaque primitive rare. Chez le nourrisson, la mort inattendue du nourrisson est une cause majeure. Pronostic meilleur si arrêt respiratoire isolé pris en charge avant l’arrêt circulatoire.",
    ERC_PED, saisie=vrai_faux("V L’hypoxie est la première cause d’arrêt chez l’enfant | Une cause cardiaque primitive est la première cause d’arrêt chez l’enfant",
                           "V La noyade peut provoquer un arrêt de l’enfant | La noyade provoque rarement un arrêt de l’enfant",
                           "F La fibrillation ventriculaire est le rythme habituel de l’enfant | L’asystolie est un rythme habituel de l’enfant")))
C(Carte("acr-w-def", "331-01", "maladies", "Définition de l’arrêt cardiaque", "single", 6,
    "Définition de l’arrêt cardio-circulatoire ?",
    ["Arrêt de l’activité mécanique cardiaque"],
    ["Pouls absent", "Inconscience", "Débit nul"],
    "Plus de débit sanguin",
    "Arrêt cardio-circulatoire : cessation de l’activité mécanique efficace du cœur, entraînant l’absence de circulation. Signes : inconscience, absence de respiration normale (gasps possibles), absence de pouls. Le diagnostic doit être fait en moins de 10 secondes.",
    ERC_BLS, saisie=unique("+Arrêt de l’activité mécanique cardiaque", "Perte de connaissance brève", "Pause respiratoire isolée", "Bradycardie inférieure à 40 battements par minute")))
C(Carte("acr-w-chaine", "331-02", "sante-publique", "Chaîne de survie", "single", 6,
    "Chaîne de survie : maillon qui suit la RCP précoce ?",
    ["Défibrillation précoce"],
    ["DAE", "Choc", "Troisième"],
    "Troisième maillon",
    "Chaîne de survie : 1) reconnaissance précoce et alerte (15 ou 112), 2) RCP précoce par les témoins, 3) défibrillation précoce (DAE), 4) réanimation spécialisée et soins post-réanimation.",
    ERC_BLS, saisie=unique("+Défibrillation précoce", "Alerte du SAMU", "Soins post-réanimation", "Intubation et voie veineuse par l’équipe médicale")))
C(Carte("acr-w-vent-vol", "331-06", "seuils", "Ventilation en RCP", "single", 6,
    "RCP de l’adulte : durée d’une insufflation ?",
    ["1 seconde"],
    ["Soulèvement", "Thorax", "Hyperventilation"],
    "Insufflation brève",
    "Ventilation pendant la RCP : insufflation d’environ 1 seconde, avec un volume suffisant pour soulever le thorax (≈ 500-600 mL), en évitant l’hyperventilation. Après intubation : 10 insufflations/min sans interrompre les compressions.",
    ERC_BLS, saisie=unique("+1 seconde", "3 secondes", "5 secondes", "Le temps de remplir complètement les poumons")))
C(Carte("acr-w-vent-io", "331-06", "seuils", "Ventilation en RCP", "single", 6,
    "Patient intubé en RCP : fréquence des insufflations ?",
    ["10 par minute"],
    ["Sonde", "Compressions continues", "Asynchrone"],
    "Après sécurisation des voies aériennes",
    "Après intubation (ou dispositif supraglottique efficace) : compressions continues à 100-120/min et ventilation asynchrone à 10/min. Éviter l’hyperventilation, qui diminue le retour veineux et la perfusion coronaire.",
    ERC, saisie=unique("+10 par minute", "20 par minute", "30 par minute", "Deux insufflations après chaque série de trente compressions")))
C(Carte("acr-w-algo-ad", "331-07", "prises-en-charge", "Algorithme de RCP de l’adulte", "single", 6,
    "RCP de l’adulte : intervalle entre deux analyses du rythme ?",
    ["2 minutes"],
    ["Cycle", "DAE", "Relais"],
    "Rythme d’analyse",
    "Algorithme universel : RCP 30:2, analyse du rythme toutes les 2 minutes, choc si FV/TV sans pouls, reprise immédiate des compressions après le choc sans vérifier le pouls, relais du masseur à chaque analyse.",
    ERC, saisie=unique("+2 minutes", "30 secondes", "5 minutes", "Après chaque série de dix insufflations")))
C(Carte("acr-w-algo-ped", "331-14", "prises-en-charge", "Algorithme de RCP de l’enfant", "single", 6,
    "Enfant en FV : énergie du choc électrique ?",
    ["4 J/kg"],
    ["Poids", "Défibrillateur", "Joules"],
    "Dose pédiatrique",
    "RCP pédiatrique : rythme choquable (FV, TV sans pouls) → choc de 4 J/kg (sans dépasser la dose adulte), reprise immédiate de la RCP 2 minutes. Adrénaline 10 µg/kg IV/IO après le 3e choc, amiodarone 5 mg/kg après le 3e et le 5e choc.",
    ERC_PED, saisie=unique("+4 J/kg", "1 J/kg", "10 J/kg", "200 J quel que soit l’âge de l’enfant")))
C(Carte("acr-w-dae", "331-08", "methodologie", "Défibrillateur", "single", 6,
    "Défibrillateur semi-automatique : conduite pendant l’analyse du rythme ?",
    ["Ne plus toucher le patient"],
    ["Analyse", "Artefacts", "Sécurité"],
    "Pause des compressions",
    "DAE : allumer, coller les électrodes (sous-claviculaire droite et axillaire gauche), suivre les instructions vocales, personne ne touche le patient pendant l’analyse et le choc, puis reprendre immédiatement les compressions.",
    ERC_BLS, saisie=unique("+Ne plus toucher le patient", "Poursuivre les insufflations", "Retirer une électrode", "Poursuivre les compressions sans interruption pendant l’analyse")))
C(Carte("acr-w-io", "331-09", "prises-en-charge", "Voies d’abord en RCP", "single", 6,
    "Site habituel de la voie intra-osseuse chez l’enfant ?",
    ["Tibia proximal"],
    ["Ponction", "Sous la tubérosité", "Face interne"],
    "Accès vasculaire",
    "Voies d’abord en RCP : voie veineuse périphérique en première intention ; si échec, voie intra-osseuse (tibia proximal, humérus proximal chez l’adulte). La voie intratrachéale n’est plus recommandée.",
    ERC_PED, saisie=unique("+Tibia proximal", "Sternum", "Radius distal", "Crête iliaque en décubitus ventral")))
C(Carte("acr-w-adr-nc", "331-10", "medicaments", "Rythme non choquable", "single", 6,
    "Asystolie de l’adulte : moment de la 1re injection d’adrénaline ?",
    ["Dès que possible"],
    ["Voie veineuse", "Non choquable", "1 mg"],
    "Sans attendre",
    "Rythme non choquable (asystolie, activité électrique sans pouls) : adrénaline 1 mg IV/IO dès que l’accès vasculaire est obtenu, puis toutes les 3 à 5 minutes, avec RCP continue et recherche des causes réversibles.",
    ERC, saisie=unique("+Dès que possible", "Après le 3e choc", "Après 20 minutes", "Après la troisième analyse du rythme")))
C(Carte("acr-w-amio", "331-11", "medicaments", "Médicaments de la RCP", "single", 6,
    "FV réfractaire après 3 chocs : dose d’amiodarone IV ?",
    ["300 mg"],
    ["Antiarythmique", "Bolus", "Après le choc"],
    "Première dose",
    "FV/TV sans pouls réfractaire : amiodarone 300 mg IV/IO après le 3e choc, puis 150 mg après le 5e choc. Adrénaline 1 mg après le 3e choc puis toutes les 3-5 minutes. Alternative : lidocaïne 1 mg/kg.",
    ERC, saisie=unique("+300 mg", "150 mg", "1 g", "5 mg/kg comme chez l’enfant")))
C(Carte("acr-w-thrombo", "331-12", "prises-en-charge", "Traitement étiologique", "single", 6,
    "Arrêt sur embolie pulmonaire suspectée : traitement spécifique ?",
    ["Thrombolyse"],
    ["Cause réversible", "4 T", "Prolonger la RCP"],
    "Traitement de la cause",
    "Causes réversibles (4 H, 4 T) : hypoxie, hypovolémie, hypo/hyperkaliémie, hypothermie ; thrombose coronaire ou pulmonaire, tamponnade, toxiques, pneumothorax suffocant. Embolie pulmonaire : thrombolyse, puis RCP prolongée 60-90 minutes. Pneumothorax : exsufflation.",
    ERC, saisie=unique("+Thrombolyse", "Exsufflation", "Ponction péricardique", "Remplissage vasculaire massif par cristalloïdes")))
C(Carte("acr-w-stop", "331-13", "prises-en-charge", "Arrêt de la réanimation", "truefalse", 6,
    "Critères d’arrêt de la réanimation : vrai ou faux ?",
    ["Asystolie > 20 min sans cause réversible"],
    ["Directives anticipées", "Durée", "Hypothermie"],
    "Décision collégiale",
    "Arrêt de la réanimation à discuter : asystolie persistante > 20 minutes de réanimation spécialisée sans cause réversible, no-flow prolongé, directives anticipées ou comorbidités lourdes. Poursuivre en cas d’hypothermie profonde ou d’intoxication (ECMO possible).",
    ERC, saisie=vrai_faux("V Une asystolie de plus de 20 minutes sans cause réversible fait discuter l’arrêt | Une asystolie de plus de 20 minutes impose de poursuivre la réanimation",
                           "V L’hypothermie profonde justifie de prolonger la réanimation | L’hypothermie profonde justifie d’arrêter rapidement la réanimation",
                           "F Des mydriases bilatérales suffisent à arrêter la réanimation | Des mydriases bilatérales ne suffisent pas à arrêter la réanimation")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("acr-y-pe1", "331-16", "prises-en-charge", "Séquence pédiatrique", "order", 5,
    "Enfant inanimé qui ne respire pas normalement : ordre des premiers gestes ?",
    ["Libérer les voies aériennes", "5 insufflations", "Compressions thoraciques"],
    ["Bascule", "Ventilation", "Massage"],
    "Séquence",
    "Chez l’enfant (arrêt surtout hypoxique) : libération des voies aériennes, 5 insufflations initiales, puis compressions et ventilations ; un sauveteur seul alerte après 1 minute de RCP.",
    ERC_PED, saisie=ordre("Libérer les voies aériennes", "Faire 5 insufflations", "Débuter les compressions thoraciques", "Alerter après une minute si seul")))
C(Carte("acr-y-pe2", "331-16", "seuils", "Compressions chez l’enfant", "truefalse", 5,
    "Compressions thoraciques chez l’enfant : vrai ou faux ?",
    ["Vrai"],
    ["Profondeur", "Rythme", "Thorax"],
    "Technique",
    "Compressions à 100-120/min avec une dépression d’au moins un tiers du diamètre antéropostérieur du thorax (≈ 4 cm chez le nourrisson, 5 cm chez l’enfant) ; rapport 15:2 pour les soignants.",
    ERC_PED, saisie=vrai_faux("V La dépression est d’un tiers du diamètre du thorax | La dépression est de la moitié du diamètre du thorax",
                              "V La fréquence est de 100 à 120 par minute | La fréquence est de 60 par minute",
                              "V Les soignants utilisent un rapport 15:2 | Les soignants utilisent un rapport 3:1")))
C(Carte("acr-y-pe3", "331-16", "prises-en-charge", "Accès vasculaire", "single", 5,
    "Arrêt cardiaque de l’enfant, veine non trouvée rapidement : voie d’abord ?",
    ["Intra-osseuse"],
    ["Tibia", "Aiguille", "Rapide"],
    "Abord",
    "Si l’accès veineux n’est pas obtenu rapidement, on pose une voie intra-osseuse (tibia proximal) pour l’adrénaline et le remplissage.",
    ERC_PED, saisie=unique("+Intra-osseuse", "Intramusculaire", "Sous-cutanée", "Intratrachéale")))
C(Carte("acr-y-pe4", "331-16", "prises-en-charge", "Défibrillateur chez l’enfant", "single", 5,
    "Défibrillateur sans électrodes pédiatriques chez un jeune enfant : position des électrodes adultes ?",
    ["Antéropostérieure"],
    ["Dos", "Thorax", "Petite taille"],
    "DAE",
    "Chez le jeune enfant, utiliser des électrodes pédiatriques (atténuateur) ; à défaut, des électrodes adultes en position antéropostérieure pour éviter qu’elles se touchent.",
    ERC_PED, saisie=unique("+Antéropostérieure", "Côte à côte sur le sternum", "Sur les deux bras", "Le DAE est contre-indiqué chez l’enfant")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("acr-j-ch1", "331-02", "seuils", "Minute sans RCP", "single", 4,
    "Arrêt cardiaque sans RCP : perte de survie approximative par minute ?",
    ["Environ 10 %"],
    ["Délai", "Témoin", "Massage"],
    "Pronostic",
    "Chaîne de survie : 1) alerte précoce (15, 112), 2) RCP précoce par les témoins, 3) défibrillation précoce (DAE), 4) réanimation spécialisée et soins post-arrêt ; chaque minute sans RCP réduit la survie d’environ 10 %.",
    ERC_BLS, saisie=unique("+Environ 10 %", "Environ 1 %", "Environ 50 %", "Perte nulle les dix premières minutes")))
C(Carte("acr-j-ch2", "331-02", "methodologie", "Dernier maillon", "single", 4,
    "Chaîne de survie : dernier maillon ?",
    ["Réanimation spécialisée et soins post-arrêt"],
    ["Hôpital", "SMUR", "Après RACS"],
    "Maillon",
    "Le dernier maillon associe la réanimation spécialisée (SMUR) et les soins post-arrêt cardiaque (contrôle ciblé de la température, coronarographie selon le cas).",
    ERC, saisie=unique("+Réanimation spécialisée et soins post-arrêt", "Alerte", "Massage cardiaque", "Défibrillation par un témoin formé au DAE public")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("acr-h-algo1", "331-07", "methodologie", "RCP : après le choc", "truefalse", 5,
    "Algorithme de RCP de l’adulte : vrai ou faux ?",
    ["Reprise des compressions juste après le choc"],
    ["30:2", "Sternum"],
    "Algorithme",
    "Compressions sur la moitié inférieure du sternum, 100-120/min, 5-6 cm, ratio 30:2 ; analyse du rythme toutes les 2 minutes ; reprise immédiate des compressions après le choc sans vérifier le pouls ; adrénaline 1 mg toutes les 3-5 min (après le 3e choc si rythme choquable).",
    ERC, saisie=vrai_faux("V On ne vérifie pas le pouls juste après le choc | On vérifie le pouls juste après le choc",
                          "V Le rythme est analysé après 2 minutes de RCP | Le rythme est analysé après 30 secondes de RCP",
                          "F Le ratio compressions/insufflations est 15:2 chez l’adulte | Le ratio compressions/insufflations est 30:2 chez l’adulte")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("acr-g-ven1", "331-06", "seuils", "RCP : ventilation de l’enfant", "single", 6,
    "Arrêt cardiaque de l’enfant : nombre d’insufflations initiales avant les compressions ?",
    ["5 insufflations"],
    ["Pédiatrie", "Hypoxie"],
    "Séquence",
    "Ventilation de base : 30/2 chez l’adulte, insufflations d’1 s soulevant le thorax ; compressions seules acceptables pour un témoin non formé ; enfant (cause hypoxique) : 5 insufflations initiales puis 15/2 ; patient intubé : 10 insufflations par minute sans interruption.",
    ERC_PED, saisie=unique("+5 insufflations", "2 insufflations", "10 insufflations", "3 insufflations")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("acr-f-adr1", "331-10", "seuils", "Adrénaline : répétition", "single", 5,
    "Rythme non choquable : intervalle entre deux injections d’adrénaline ?",
    ["3 à 5 minutes"],
    ["Rythme", "Répétition"],
    "Intervalle",
    "Rythme non choquable (asystolie, activité électrique sans pouls) : adrénaline 1 mg IV ou intra-osseuse dès que possible, puis toutes les 3 à 5 minutes ; RCP continue, recherche des causes réversibles (4H 4T).",
    ERC, saisie=unique("+3 à 5 minutes", "1 minute", "10 minutes", "15 minutes")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("acr-e-hum1", "331-09", "prises-en-charge", "Intra-osseuse de l’adulte", "single", 5,
    "Voie intra-osseuse chez l’adulte : site possible ?",
    ["Humérus proximal"],
    ["Perfuseur", "Échec", "Veineuse"],
    "Site",
    "Voies d’abord en RCP : veineuse périphérique, puis intra-osseuse (tibia proximal chez l’enfant, tibia ou humérus proximal chez l’adulte) ; la voie intratrachéale n’est plus recommandée.",
    ERC, saisie=unique("+Humérus proximal", "Sternum", "Crête iliaque postérieure", "Calcanéum")))
C(Carte("acr-e-it1", "331-09", "prises-en-charge", "Voie intratrachéale", "single", 5,
    "RCP : voie intratrachéale pour l’adrénaline ?",
    ["Plus recommandée"],
    ["Sonde", "Absorption", "ERC"],
    "Statut",
    "La voie intratrachéale n’est plus recommandée (absorption imprévisible) : intra-osseuse si échec veineux.",
    ERC, saisie=unique("+Plus recommandée", "Voie de premier choix", "Préférée chez l’adulte", "Équivalente à l’IV")))
C(Carte("acr-e-adr1", "331-11", "medicaments", "Adrénaline : répétition", "single", 4,
    "RCP : intervalle entre deux injections d’adrénaline 1 mg ?",
    ["3 à 5 minutes"],
    ["Cycles", "Rythme", "Dose"],
    "Rythme",
    "Adrénaline 1 mg IV : d’emblée si rythme non choquable, après le 3e choc si choquable, puis toutes les 3 à 5 min ; amiodarone 300 mg après le 3e choc (150 mg après le 5e) ; lidocaïne si amiodarone indisponible.",
    ERC, saisie=unique("+3 à 5 minutes", "30 secondes", "15 à 20 minutes", "1 heure")))
C(Carte("acr-e-lido1", "331-11", "medicaments", "Alternative à l’amiodarone", "single", 5,
    "FV réfractaire, amiodarone indisponible : antiarythmique ?",
    ["Lidocaïne"],
    ["Choc", "Réfractaire", "Classe I"],
    "Molécule",
    "En cas de FV/TV sans pouls réfractaire, la lidocaïne est une alternative si l’amiodarone n’est pas disponible.",
    ERC, saisie=unique("+Lidocaïne", "Digoxine", "Vérapamil", "Adénosine")))
C(Carte("acr-e-ped1", "331-14", "prises-en-charge", "RCP pédiatrique : alerte", "single", 4,
    "Enfant inanimé, sauveteur seul sans téléphone : moment de l’alerte ?",
    ["Après 1 minute de RCP"],
    ["Asphyxie", "Insufflations", "15"],
    "Moment",
    "Enfant qui ne respire pas normalement : 5 insufflations, puis 15 compressions/2 insufflations ; sauveteur seul : alerter le 15 dès que possible (après environ 1 minute de RCP s’il faut s’éloigner) ; après un choc, reprise immédiate de la RCP 2 minutes.",
    ERC_PED, saisie=unique("+Après 1 minute de RCP", "Avant les insufflations", "Après 20 minutes", "Après le retour du pouls")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("acr-b-cau1", "331-12", "etiologies", "Causes réversibles d’ACR", "multiple", 4,
    "Causes réversibles d’arrêt cardiaque (4 H) ?",
    ["Hypoxie", "Hypovolémie", "Hypo-/hyperkaliémie", "Hypothermie"],
    ["4 T", "Recherche"],
    "4 H",
    "Causes réversibles : 4 H (hypoxie, hypovolémie, hypo/hyperkaliémie et troubles métaboliques, hypothermie) et 4 T (thrombose coronaire, thrombose pulmonaire, tamponnade, pneumothorax sous tension, toxiques). EP : thrombolyse puis RCP prolongée 60-90 minutes. Hypothermie : réchauffement (ECMO).",
    ERC, saisie=multiple("+Hypoxie", "+Hypovolémie", "+Hypo-/hyperkaliémie", "+Hypothermie", "Hypertension", "Hyperthyroïdie")))
C(Carte("acr-b-cau2", "331-12", "prises-en-charge", "ACR sur embolie pulmonaire", "single", 5,
    "ACR sur EP, thrombolyse faite : durée de RCP ?",
    ["60 à 90 minutes"],
    ["Prolongée", "Fibrinolyse"],
    "Durée",
    "Après thrombolyse pour une EP en arrêt, la RCP doit être poursuivie 60-90 minutes avant d’arrêter.",
    ERC, saisie=unique("+60 à 90 minutes", "5 minutes", "10 minutes", "20 minutes")))
C(Carte("acr-b-cau3", "331-12", "prises-en-charge", "ACR hypothermique", "single", 4,
    "ACR en hypothermie profonde : traitement étiologique ?",
    ["Réchauffement"],
    ["ECMO", "Prolongée"],
    "Traitement",
    "En hypothermie, la RCP est prolongée et le réchauffement (idéalement par ECMO) est le traitement étiologique.",
    ERC, saisie=unique("+Réchauffement", "Thrombolyse", "Péricardiocentèse", "Bicarbonates")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("acr-n-dae1", "331-08", "prises-en-charge", "Électrodes du défibrillateur", "single", 5,
    "DAE : position des électrodes ?",
    ["Sous-claviculaire droite et axillaire gauche"],
    ["Antéro-latérale", "Thorax"],
    "Position",
    "Coller les électrodes sous la clavicule droite et sur la ligne axillaire gauche (apex) ; DAE : suivre les instructions vocales ; défibrillateur manuel : premier choc biphasique de 150 à 200 J.",
    ERC_BLS, saisie=unique("+Sous-claviculaire droite et axillaire gauche", "Deux électrodes sur le sternum", "Dos et sternum en sous-xiphoïdien", "Sous-claviculaires des deux côtés")))
C(Carte("acr-n-dae2", "331-08", "seuils", "Énergie du choc", "single", 5,
    "Défibrillateur manuel biphasique : énergie du premier choc adulte ?",
    ["150 à 200 J"],
    ["Biphasique", "FV"],
    "Énergie",
    "Premier choc biphasique de 150 à 200 J chez l’adulte (4 J/kg chez l’enfant).",
    ERC, saisie=unique("+150 à 200 J", "10 à 20 J", "50 J", "500 J")))
C(Carte("acr-n-dae3", "331-08", "prises-en-charge", "Utilisation du DAE", "order", 5,
    "DAE : ordre d’utilisation",
    ["Ordre"],
    ["Analyse", "Instructions vocales"],
    "Étapes",
    "Allumer le DAE, coller les électrodes, s’écarter pendant l’analyse, délivrer le choc si indiqué, reprendre immédiatement le massage.",
    ERC_BLS, saisie=ordre("Allumer", "Coller les électrodes", "S’écarter pour l’analyse", "Choc si indiqué", "Reprendre le massage")))
C(Carte("acr-n-arr1", "331-13", "prises-en-charge", "Arrêt de la réanimation", "multiple", 5,
    "ACR : éléments qui font discuter l’arrêt de la réanimation ?",
    ["Asystolie prolongée", "Comorbidités terminales", "Souhaits exprimés", "No-flow long"],
    ["Futilité", "Pronostic"],
    "Critères",
    "Arrêt discuté si asystolie persistante après 20-30 min de RCP spécialisée sans cause réversible, no-flow long, comorbidités lourdes ou terminales, souhaits exprimés (directives anticipées). Prolonger si hypothermie, intoxication, embolie thrombolysée, ECMO possible.",
    ERC, saisie=multiple("+Asystolie prolongée", "+Comorbidités terminales", "+Souhaits exprimés", "+No-flow long", "Hypothermie profonde", "Intoxication médicamenteuse")))
C(Carte("acr-n-arr2", "331-13", "prises-en-charge", "Prolonger la réanimation", "multiple", 5,
    "ACR : situations justifiant de prolonger la RCP ?",
    ["Hypothermie", "Intoxication", "Embolie thrombolysée"],
    ["ECMO", "Réversible"],
    "Exceptions",
    "Prolonger la réanimation en cas d’hypothermie, d’intoxication, d’embolie thrombolysée, ou si ECMO possible.",
    ERC, saisie=multiple("+Hypothermie", "+Intoxication", "+Embolie thrombolysée", "Cancer métastatique", "Âge de 95 ans")))
C(Carte("acr-n-nf1", "331-05", "mecanismes", "No-flow et low-flow", "match", 5,
    "Associer période et définition",
    ["Associer"],
    ["Débit", "Pronostic"],
    "Définitions",
    "No-flow : durée entre l’arrêt et le début du massage (débit nul) ; low-flow : durée du massage jusqu’à la reprise d’une activité circulatoire (débit faible). Tous deux conditionnent le pronostic neurologique.",
    ERC, saisie=appariement(("No-flow", "Arrêt sans massage"), ("Low-flow", "Massage en cours"), ("RACS", "Reprise circulatoire"))))

# --- couverture 2026-12 (vague 15) ---
C(Carte("acr-m-eti1", "331-04", "etiologies", "Arrêt cardiaque : adulte et enfant", "match", 5,
    "Associer situation et cause d’arrêt cardiaque",
    ["Associer"],
    ["Adulte", "Enfant"],
    "Étiologies",
    "Adulte : cause cardiaque dominante (thrombose coronaire, troubles du rythme), puis respiratoire, troubles métaboliques, intoxications. Enfant : surtout respiratoire, plus rarement circulatoire ; une cause cardiaque primitive est rare ; nourrisson : mort inattendue du nourrisson.",
    ERC, saisie=appariement(("Adulte", "Thrombose coronaire"), ("Enfant", "Hypoxie"), ("Nourrisson", "Mort inattendue"), ("Sportif jeune", "Cardiomyopathie"))))

# --- couverture 2026-12 (vague 16) ---
C(Carte("acr-r-def1", "331-01", "signes", "Reconnaître l’arrêt cardiaque", "truefalse", 4,
    "Arrêt cardiaque, pouls et gasps : vrai ou faux ?",
    ["Évaluer"],
    ["Respiration", "Secondes"],
    "Définition",
    "Arrêt de l’activité mécanique cardiaque entraînant l’absence de circulation ; on le reconnaît chez une personne qui ne répond pas et ne respire pas normalement ; la prise du pouls n’est pas exigée du grand public et ne doit pas dépasser 10 s pour un soignant ; diagnostic en moins de 10 secondes, puis appeler, masser, défibriller.",
    ERC, saisie=vrai_faux("V Pouls non exigé du grand public | Pouls exigé du grand public", "V Gasps : respiration anormale | Gasps : respiration normale", "V Diagnostic en moins de 10 s | Diagnostic en 1 minute")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("acr-a-epi1", "331-03", "seuils", "RCP par un témoin", "unique", 2,
    "Arrêt cardiaque extrahospitalier : effet de la RCP par un témoin sur la survie ?",
    ["× 2 à 3"],
    ["Témoin", "Chaîne de survie"],
    "Effet",
    "La RCP par un témoin multiplie la survie par 2 à 3 ; l’arrêt cardiaque de l’enfant, surtout hypoxique, est de pronostic plus sombre.",
    ERC, saisie=unique("+× 2 à 3", "Survie inchangée", "× 1,1", "× 20")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("acr-r2-nch1", "331-10", "medicaments", "Rythme non choquable : adrénaline", "truefalse", 3,
    "Adrénaline dans un rythme non choquable : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Asystolie", "RCP"],
    "Non choquable",
    "Rythme non choquable (asystolie, activité électrique sans pouls) : adrénaline 1 mg IV ou intra-osseuse dès que possible, puis toutes les 3-5 minutes (un cycle sur deux), sans interrompre la RCP ; recherche des causes réversibles (4H-4T).",
    ERC, saisie=vrai_faux("V Dès que possible | Après le 3e choc", "V 1 mg toutes les 3-5 min | 5 mg par 10 min", "V Voie intra-osseuse possible | Voie intramusculaire en RCP")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("acr-u2-adr1", "331-11", "medicaments", "Médicaments de la RCP", "match", 3,
    "Arrêt cardiaque de l’adulte : associer chaque médicament à son usage.",
    ["Appariement"],
    ["Réanimation", "Défibrillation"],
    "Posologie",
    "Adrénaline 1 mg IV toutes les 3 à 5 minutes : d’emblée si rythme non choquable, après le 3e choc si rythme choquable. Amiodarone 300 mg IV après le 3e choc dans une FV/TV sans pouls réfractaire, puis 150 mg après le 5e. Lidocaïne en alternative.",
    ERC, saisie=appariement(("Adrénaline 1 mg", "D’emblée si non choquable"), ("Amiodarone 300 mg", "Après le 3e choc"), ("Amiodarone 150 mg", "Après le 5e choc"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("acr-x2-eti1", "331-04", "etiologies", "Causes d’arrêt cardiaque", "match", 2,
    "Associer chaque population à sa cause dominante d’arrêt cardiaque.",
    ["Appariement"],
    ["Réanimation", "Arrêt"],
    "Population",
    "Adulte : cause cardiaque dominante (ischémie coronaire, troubles du rythme), puis causes respiratoires, métaboliques, toxiques. Enfant : cause respiratoire (hypoxie) le plus souvent, plus rarement circulatoire ; une cause cardiaque primitive est rare.",
    ERC, saisie=appariement(("Adulte", "Ischémie coronaire"), ("Enfant", "Hypoxie respiratoire"), ("Noyé", "Asphyxie"))))

# --- couverture 2026-12 (vague 33) ---
C(Carte("acr-a3-it1", "331-09", "prises-en-charge", "Voie intratrachéale abandonnée", "unique", 2,
    "RCP : pourquoi la voie intratrachéale n’est-elle plus recommandée ?",
    ["Absorption imprévisible"],
    ["Arrêt", "Adrénaline"],
    "Raison",
    "Voies d’abord en RCP : veineuse périphérique, sinon intra-osseuse (tibia proximal chez l’enfant, humérus proximal ou tibia chez l’adulte) ; la voie intratrachéale n’est plus recommandée (absorption imprévisible).",
    ERC, saisie=unique("+Absorption imprévisible", "Risque infectieux majeur", "Douleur à l’injection", "Contre-indication de l’intubation")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("acr-b3-ped1", "331-14", "prises-en-charge", "RCP pédiatrique : fréquence", "unique", 2,
    "RCP de l’enfant : fréquence des compressions ?",
    ["100 à 120 par minute"],
    ["Enfant", "RCP"],
    "Fréquence",
    "RCP de l’enfant qui ne respire pas normalement : 5 insufflations initiales, puis 15 compressions pour 2 insufflations, 100 à 120/min, profondeur un tiers du thorax ; alerter le 15 dès que possible (après 1 minute de RCP si seul sans téléphone) ; choc 4 J/kg puis reprise immédiate de la RCP 2 minutes ; adrénaline 10 µg/kg sans dépasser la dose adulte.",
    ERC_PED, saisie=unique("+100 à 120 par minute", "60 à 80 par minute", "140 à 160 par minute", "80 à 100 par minute")))
C(Carte("acr-b3-adr1", "331-10", "prises-en-charge", "Rythme choquable : adrénaline", "unique", 3,
    "Rythme choquable : moment de la première injection d’adrénaline ?",
    ["Après le 3e choc"],
    ["ACR", "Adrénaline"],
    "Choquable",
    "Adrénaline 1 mg IV : rythme non choquable (asystolie, activité électrique sans pouls) dès que possible puis toutes les 3 à 5 minutes (un cycle sur deux), sans interrompre la RCP ; rythme choquable : après le 3e choc ; recherche des causes réversibles.",
    ERC, saisie=unique("+Après le 3e choc", "Avant le premier choc", "Après le 1er choc", "Après 20 minutes de RCP")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("acr-d3-flow1", "331-05", "methodologie", "No-flow et low-flow", "match", 1,
    "Période d’arrêt cardiaque et définition : appariez.",
    ["Appariement"],
    ["Réanimation", "Durée"],
    "Périodes",
    "No-flow : durée entre l’effondrement et le début de la RCP (absence de circulation) ; low-flow : durée de la RCP jusqu’au retour d’une circulation spontanée (débit faible) ; ces durées conditionnent le pronostic neurologique et les indications d’assistance circulatoire (ECMO) ou de don d’organes.",
    ERC, saisie=appariement(("No-flow", "Arrêt sans RCP"), ("Low-flow", "RCP en cours"), ("RACS", "Retour d’une circulation spontanée"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("acr-f3-io1", "331-09", "prises-en-charge", "Arrêt cardiaque : voie intra-osseuse", "truefalse", 2,
    "Arrêt cardiaque, abord vasculaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Réanimation", "Abord"],
    "Voie",
    "Arrêt cardiaque : voie veineuse périphérique en première intention ; si impossible rapidement (2 essais ou 2 minutes), voie intra-osseuse (tibia proximal, humérus) ; pas d’intubation obligatoire avant l’adrénaline ; voie intratrachéale plus recommandée.",
    ERC, saisie=vrai_faux("V Voie intra-osseuse si échec veineux rapide | Voie intra-osseuse interdite chez l’adulte", "V Tibia proximal possible pour l’intra-osseuse | Intra-osseuse en zone fracturée", "F Adrénaline par voie intratrachéale | Voie intratrachéale abandonnée")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("acr-g3-ped1", "331-15", "prises-en-charge", "Arrêt cardiaque de l’enfant : insufflations", "unique", 2,
    "Arrêt cardiaque de l’enfant : premier geste de la RCP ?",
    ["5 insufflations initiales"],
    ["Enfant", "Réanimation"],
    "Séquence",
    "Arrêt cardiaque de l’enfant : surtout hypoxique (asphyxie, noyade, infection respiratoire), rythme initial souvent asystolie ou bradycardie ; RCP : 5 insufflations initiales, puis 15 compressions pour 2 insufflations, compressions au tiers inférieur du sternum sur un tiers du diamètre antéro-postérieur.",
    ERC_PED, saisie=unique("+5 insufflations initiales", "Choc électrique immédiat", "30 compressions d’emblée", "Adrénaline intratrachéale")))
C(Carte("acr-g3-amio1", "331-10", "medicaments", "Arrêt cardiaque choquable : amiodarone", "unique", 3,
    "FV réfractaire : dose d’amiodarone après le troisième choc ?",
    ["300 mg IV"],
    ["Réanimation", "Antiarythmique"],
    "Dose",
    "Rythme choquable (FV, TV sans pouls) : choc électrique dès que possible ; adrénaline 1 mg après le 3e choc puis toutes les 3-5 min ; amiodarone 300 mg IV après le 3e choc, 150 mg après le 5e ; rythme non choquable : adrénaline 1 mg dès que possible.",
    ERC, saisie=unique("+300 mg IV", "150 mg per os", "1 g IV", "50 mg IV")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("acr-j3-flow1", "331-05", "prises-en-charge", "No-flow et low-flow", "match", 2,
    "Associer chaque durée à sa définition",
    ["Appariement"],
    ["Cœur", "Réanimation"],
    "Durées",
    "No-flow : durée entre l’effondrement et le début de la RCP (aucun débit) ; low-flow : durée de la RCP jusqu’à la reprise d’une activité circulatoire spontanée (débit faible) ; tous deux conditionnent le pronostic neurologique et les indications d’assistance circulatoire.",
    ERC, saisie=appariement(("No-flow", "De l’effondrement au début de la RCP"), ("Low-flow", "De la RCP à la reprise circulatoire"), ("Reprise d’activité circulatoire spontanée", "Fin du low-flow"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("acr-k3-ch1", "331-02", "prises-en-charge", "Chaîne de survie", "order", 1,
    "Chaîne de survie : remettre les maillons dans l’ordre",
    ["Ordre"],
    ["Cœur", "Témoin"],
    "Maillons",
    "Chaîne de survie : 1) reconnaissance précoce et appel (15, 112), 2) RCP précoce par les témoins, 3) défibrillation précoce, 4) réanimation spécialisée et soins post-réanimation (coronarographie selon le cas, contrôle ciblé de la température) ; chaque minute sans RCP réduit la survie d’environ 10 %.",
    ERC, saisie=ordre("Reconnaissance et appel du 15", "RCP par les témoins", "Défibrillation précoce", "Réanimation spécialisée")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("acr-n3-nch1", "331-10", "medicaments", "Rythme non choquable : adrénaline", "truefalse", 2,
    "Arrêt cardiaque en asystolie : adrénaline, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Arrêt cardiaque", "RCP"],
    "Non choquable",
    "Rythme non choquable (asystolie, activité électrique sans pouls) : adrénaline 1 mg IV/IO dès que l’accès vasculaire est obtenu, puis toutes les 3-5 min (un cycle sur deux), sans interrompre la RCP ; recherche des causes réversibles (4H-4T) ; pas de choc électrique ni d’amiodarone (réservée aux rythmes choquables : 300 mg IV après le 3e choc).",
    ERC, saisie=vrai_faux("V Adrénaline dès l’accès vasculaire | Adrénaline après le 3e cycle seulement", "V Adrénaline 1 mg | Adrénaline 0,1 mg", "F Amiodarone 300 mg en asystolie | Amiodarone réservée aux rythmes choquables")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("acr-r3-ins1", "331-06", "prises-en-charge", "RCP : insufflation efficace", "unique", 2,
    "RCP : critère d’efficacité d’une insufflation ?",
    ["Soulèvement visible du thorax"],
    ["Ventilation", "Arrêt cardiaque"],
    "Efficacité",
    "Ventilation de base pendant la RCP : 30 compressions pour 2 insufflations chez l’adulte, chacune soulevant le thorax, d’environ 1 seconde (il évite les insufflations trop longues et la distension gastrique), avec un volume suffisant pour soulever le thorax ; patient intubé : compressions continues à 100-120/min et 10 insufflations par minute.",
    ERC, saisie=unique("+Soulèvement visible du thorax", "Distension abdominale progressive", "Cyanose", "Gargouillement")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("acr-t3-post1", "331-02", "prises-en-charge", "Chaîne de survie : dernier maillon", "multiple", 2,
    "Chaîne de survie : mesures des soins post-réanimation ?",
    ["Contrôle ciblé de la température", "Coronarographie selon le cas"],
    ["Arrêt", "Réanimation"],
    "Soins",
    "Chaîne de survie : reconnaissance et alerte précoce (15 ou 112), RCP précoce, défibrillation précoce, soins post-réanimation (contrôle ciblé de la température, coronarographie selon le cas, optimisation hémodynamique et ventilatoire, pronostic neurologique).",
    ERC, saisie=multiple("+Contrôle ciblé de la température", "+Coronarographie selon le cas", "Défibrillation préventive répétée", "Arrêt précoce de la ventilation")))
C(Carte("acr-t3-ins1", "331-14", "prises-en-charge", "RCP de l’enfant : premier geste", "unique", 2,
    "Enfant inconscient qui ne respire pas normalement : premier geste de RCP ?",
    ["5 insufflations initiales"],
    ["Enfant", "Arrêt"],
    "Geste",
    "Algorithme de RCP pédiatrique : enfant qui ne respire pas normalement : 5 insufflations initiales, puis 15 compressions pour 2 insufflations ; alerter le 15 dès que possible (téléphone en haut-parleur) ; défibrillateur : choc puis reprise immédiate de la RCP 2 minutes ; adrénaline 10 µg/kg.",
    ERC_PED, saisie=unique("+5 insufflations initiales", "Défibrillation immédiate", "Compressions seules sans ventilation", "Adrénaline intramusculaire")))

# --- questions nouvelles v69 ---
C(Carte("v69-331-01", "331-01", "seuils", "Temps d’observation", "unique", 3,
    "Victime inanimée : combien de temps chercher une respiration ?",
    ["10 secondes au plus"],
    ["Voir, écouter, sentir", "Alerter en même temps"],
    "Ne pas perdre de temps",
    "On libère les voies aériennes et on observe au plus 10 secondes : absence de respiration normale ou gasps = arrêt cardiaque, on masse.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+10 secondes au plus", "1 minute", "3 minutes", "5 minutes")))
C(Carte("v69-331-02", "331-06", "complications", "Insuffler trop", "unique", 6,
    "Insuffler trop souvent pendant une RCP : quel danger ?",
    ["Retour veineux diminué"],
    ["Pression intrathoracique élevée", "Air dans l’estomac"],
    "Débit cardiaque plus faible",
    "L’hyperventilation augmente la pression dans le thorax, réduit le remplissage du cœur et l’efficacité du massage, et insuffle l’estomac.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Retour veineux diminué", "Hyperthermie", "Hypercapnie", "Hypoglycémie")))
C(Carte("v69-331-03", "331-07", "medicaments", "Fibrillation rebelle", "unique", 5,
    "Fibrillation ventriculaire persistante : après combien de chocs donner l’amiodarone ?",
    ["3"],
    ["300 mg en IV", "Avec l’adrénaline"],
    "Même moment que l’adrénaline",
    "Rythme choquable : adrénaline 1 mg et amiodarone 300 mg après le 3e choc, puis adrénaline toutes les 3 à 5 minutes et amiodarone 150 mg après le 5e.",
    ("ERC 2021 · Réanimation avancée de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.010"), saisie=unique("+3", "1", "6", "10")))
C(Carte("v69-331-04", "331-07", "biologie", "Capnographe qui grimpe", "unique", 7,
    "Massage en cours, CO2 expiré qui monte brusquement : que soupçonner ?",
    ["Retour d’une circulation"],
    ["Capnographie", "Pouls à vérifier à la prochaine pause"],
    "Le CO2 revient aux poumons",
    "Une hausse brutale de l’EtCO2 traduit souvent une reprise d’activité circulatoire ; une valeur durablement basse (< 10 mmHg) est de mauvais pronostic.",
    ("ERC 2021 · Réanimation avancée de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.010"), saisie=unique("+Retour d’une circulation", "Intubation œsophagienne", "Pneumothorax", "Panne du capteur")))
C(Carte("v69-331-05", "331-15", "etiologies", "Enfant et effort", "unique", 5,
    "Enfant qui s’effondre en plein sport : quelle origine de l’arrêt ?",
    ["Cardiaque"],
    ["Rythme choquable possible", "Défibrillateur vite"],
    "Trouble du rythme",
    "Un effondrement brutal à l’effort évoque QT long, cardiomyopathie, anomalie coronaire ou choc sur le thorax : défibrillateur en priorité, contrairement à l’arrêt hypoxique.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+Cardiaque", "Respiratoire", "Infectieuse", "Métabolique")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-331-01", "331-01", "maladies", "Arrêt cardiaque", "unique", 4,
    "Arrêt cardiaque : combien de survivants en France hors hôpital ?",
    ["5 à 10 %"],
    ["40 000 par an", "Témoin formé"],
    "Proportion",
    "40 000 à 50 000 par an ; survie 5 à 10 %.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+5 à 10 %", "65 à 70 %", "25 à 30 %", "80 %")))
C(Carte("v70-331-02", "331-01", "maladies", "Arrêt cardiaque", "unique", 4,
    "Chaque minute sans massage : combien de chances de survie perdues ?",
    ["7 à 10 %"],
    ["Chaîne de survie", "Témoin"],
    "Proportion",
    "7 à 10 % par minute sans RCP ni défibrillation.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+7 à 10 %", "0,5 %", "1 %", "50 %")))
C(Carte("v70-331-03", "331-06", "medicaments", "Arrêt cardiaque", "unique", 4,
    "Avant le masque et le ballon : comment libérer les voies aériennes ?",
    ["Bascule de la tête"],
    ["Élévation du menton", "Subluxation si traumatisme"],
    "Traitement",
    "Bascule prudente de la tête et élévation du menton.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Bascule de la tête", "Position assise", "Flexion du cou", "Compression du ventre")))
C(Carte("v70-331-04", "331-06", "medicaments", "Arrêt cardiaque", "unique", 5,
    "Traumatisé du rachis en arrêt : comment ouvrir les voies aériennes ?",
    ["Subluxation de la mandibule"],
    ["Axe tête-cou respecté", "Deux mains"],
    "Traitement",
    "Traction de la mâchoire vers l’avant, sans mobiliser le cou.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Subluxation de la mandibule", "Bascule de la tête", "Hyperextension forcée du cou", "Position latérale")))
C(Carte("v70-331-05", "331-06", "medicaments", "Arrêt cardiaque", "unique", 4,
    "Ventilation au ballon : quel accessoire empêche la chute de la langue ?",
    ["Canule de Guedel"],
    ["Oropharyngée", "Patient inconscient"],
    "Traitement",
    "Canule oropharyngée chez le patient sans réflexe nauséeux.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Canule de Guedel", "Sonde gastrique", "Lunettes à oxygène", "Collier cervical")))
C(Carte("v70-331-06", "331-06", "medicaments", "Arrêt cardiaque", "unique", 5,
    "RCP : quel dispositif confirme une intubation trachéale ?",
    ["Capnographe"],
    ["EtCO₂", "Qualité du massage"],
    "Traitement",
    "Une courbe de CO₂ expiré confirme la position et suit la qualité du massage.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Capnographe", "Oxymètre de pouls", "Stéthoscope gastrique", "Glucomètre")))
C(Carte("v70-331-07", "331-07", "medicaments", "Arrêt cardiaque", "unique", 4,
    "Rythme non choquable : quand injecter l’adrénaline ?",
    ["Dès que possible"],
    ["1 mg", "Toutes les 3 à 5 min"],
    "Traitement",
    "Asystolie ou AESP : 1 mg dès la voie posée, toutes les 3 à 5 minutes.",
    ("ERC 2021 · Réanimation avancée de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.010"), saisie=unique("+Dès que possible", "Après 3 chocs", "Après 30 minutes", "Jamais")))
C(Carte("v70-331-08", "331-07", "medicaments", "Arrêt cardiaque", "unique", 5,
    "Fibrillation ventriculaire réfractaire : quelle dose d’amiodarone après 3 chocs ?",
    ["300 mg"],
    ["IV directe", "150 mg ensuite"],
    "Quantité",
    "300 mg après le 3e choc, puis 150 mg après le 5e.",
    ("ERC 2021 · Réanimation avancée de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.010"), saisie=unique("+300 mg", "30 mg", "50 mg", "3 g")))
C(Carte("v70-331-09", "331-07", "medicaments", "Arrêt cardiaque", "unique", 5,
    "Règle des 4 H et 4 T : à quoi sert-elle ?",
    ["Chercher une cause réversible"],
    ["Hypoxie, tamponnade", "Arrêt réfractaire"],
    "Traitement",
    "Hypoxie, hypovolémie, hypo/hyperkaliémie, hypothermie ; thrombose, tamponnade, pneumothorax, toxiques.",
    ("ERC 2021 · Réanimation avancée de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.010"), saisie=unique("+Chercher une cause réversible", "Compter les compressions", "Répartir les rôles", "Choisir l’énergie du choc électrique")))
C(Carte("v70-331-10", "331-07", "medicaments", "Arrêt cardiaque", "unique", 5,
    "Circulation revenue : quelle saturation viser ?",
    ["94 à 98 %"],
    ["Hyperoxie délétère", "Normocapnie"],
    "Proportion",
    "Éviter hypoxie et hyperoxie ; PAM > 65, normothermie sans fièvre.",
    ("ERC 2021 · Réanimation avancée de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.010"), saisie=unique("+94 à 98 %", "100 % en permanence", "80 à 85 %", "70 à 75 %")))
C(Carte("v70-331-11", "331-14", "medicaments", "Arrêt cardiaque de l’enfant", "unique", 4,
    "Nourrisson en arrêt : où chercher le pouls ?",
    ["Brachial"],
    ["Face interne du bras", "Avant 1 an"],
    "Traitement",
    "Pouls brachial ou fémoral avant 1 an, carotidien ensuite.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+Brachial", "Carotidien", "Pédieux", "Temporal")))
C(Carte("v70-331-12", "331-14", "medicaments", "Arrêt cardiaque de l’enfant", "unique", 4,
    "Massage du nourrisson : quelle profondeur ?",
    ["4 cm"],
    ["Un tiers du thorax", "Deux pouces"],
    "Seuil",
    "Un tiers du diamètre : ≈ 4 cm nourrisson, 5 cm enfant.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+4 cm", "1 cm", "6 cm", "8 cm")))
C(Carte("v70-331-13", "331-14", "medicaments", "Arrêt cardiaque de l’enfant", "unique", 5,
    "RCP du nourrisson à deux sauveteurs : quelle technique de massage ?",
    ["Deux pouces, thorax encerclé"],
    ["Efficacité supérieure", "Tiers inférieur du sternum"],
    "Traitement",
    "Technique des deux pouces, mains autour du thorax.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+Deux pouces, thorax encerclé", "Coude tendu", "Deux mains croisées", "Paume d’une main, bras tendu")))
C(Carte("v70-331-14", "331-14", "medicaments", "Arrêt cardiaque de l’enfant", "unique", 5,
    "Remplissage de l’enfant en arrêt par hypovolémie : quel volume ?",
    ["10 mL/kg"],
    ["Cristalloïde", "À réévaluer"],
    "Seuil",
    "Bolus de 10 mL/kg de cristalloïde isotonique, renouvelable.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+10 mL/kg", "1 mL/kg", "50 mL/kg", "100 mL/kg")))
C(Carte("v70-331-15", "331-15", "etiologies", "Arrêt cardiaque de l’enfant", "unique", 4,
    "Avant un arrêt hypoxique, quel rythme cardiaque observe-t-on chez l’enfant ?",
    ["Bradycardie"],
    ["Signe préterminal", "Oxygéner"],
    "Étiologie",
    "La bradycardie de l’enfant est hypoxique jusqu’à preuve du contraire.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+Bradycardie", "Fibrillation atriale", "Tachycardie ventriculaire", "Flutter")))
C(Carte("v70-331-16", "331-15", "sante-publique", "Arrêt cardiaque de l’enfant", "unique", 4,
    "Arrêt cardiaque du nourrisson : première cause après un mois de vie ?",
    ["Mort inattendue"],
    ["Couchage dorsal", "Avant 1 an"],
    "Santé publique",
    "La mort inattendue du nourrisson domine avant 1 an.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+Mort inattendue", "Infarctus", "Électrocution", "Coup de chaleur")))
C(Carte("v70-331-17", "331-15", "sante-publique", "Arrêt cardiaque de l’enfant", "unique", 4,
    "Enfant au bord d’une piscine : quel accident mortel prévenir ?",
    ["Noyade"],
    ["Surveillance permanente", "Barrière de piscine"],
    "Santé publique",
    "Noyade, corps étrangers, traumatismes : causes évitables.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+Noyade", "Électrocution", "Morsure", "Insolation")))
C(Carte("v70-331-18", "331-15", "etiologies", "Arrêt cardiaque de l’enfant", "unique", 5,
    "Enfant : dans quelle proportion d’arrêts le rythme est-il choquable ?",
    ["Moins de 15 %"],
    ["Cardiopathie, canalopathie", "Rare"],
    "Fréquence",
    "FV/TV sans pouls : 5 à 15 % des arrêts pédiatriques.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+Moins de 15 %", "Environ 50 %", "Environ 80 %", "Environ 60 %")))
C(Carte("v70-331-19", "331-16", "medicaments", "Arrêt cardiaque de l’enfant", "unique", 4,
    "Défibrillateur sans électrodes d’enfant : peut-on l’utiliser à 5 ans ?",
    ["Oui, électrodes adultes"],
    ["Devant et dos", "Ne pas retarder"],
    "Principe",
    "Les électrodes adultes conviennent, en position antéropostérieure.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+Oui, électrodes adultes", "Oui, une seule électrode", "Non, massage seul", "Non, avant 15 ans")))
C(Carte("v70-331-20", "331-16", "medicaments", "Arrêt cardiaque de l’enfant", "unique", 5,
    "Enfant en choc ou en arrêt, veine introuvable : combien de temps chercher ?",
    ["5 minutes au plus"],
    ["Voie intra-osseuse ensuite", "Tibia"],
    "Durée",
    "5 minutes ou 2 essais au plus, puis voie intra-osseuse ; d’emblée si l’abord veineux paraît difficile (recommandations 2025).",
    ("Resuscitation Council UK 2025 · Réanimation pédiatrique spécialisée", "https://www.resus.org.uk/node/36439"), saisie=unique("+5 minutes au plus", "10 minutes", "20 minutes", "30 minutes")))
C(Carte("v70-331-21", "331-16", "medicaments", "Arrêt cardiaque de l’enfant", "unique", 4,
    "Voie intra-osseuse de l’enfant : quel os ponctionner ?",
    ["Tibia proximal"],
    ["Face antéro-interne", "Sous la tubérosité"],
    "Anatomie",
    "Face antéro-interne du tibia, 1 à 2 cm sous la tubérosité.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+Tibia proximal", "Crête iliaque", "Clavicule", "Sternum")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-331-22", "331-01", "signes", "Arrêt cardiaque", "unique", 5,
    "Quel rythme d’arrêt cardiaque répond au choc électrique ?",
    ["Fibrillation ventriculaire"],
    ["Rythme choquable", "TV sans pouls aussi"],
    "Sémiologie",
    "Chaque minute sans défibrillation coûte 7 à 10 % de survie.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Fibrillation ventriculaire", "Asystolie", "Activité sans pouls", "Bradycardie extrême")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-331-23", "331-15", "etiologies", "Arrêt cardiaque de l’enfant", "unique", 7,
    "Adolescent mort subitement au sport : quelle cardiomyopathie chercher ?",
    ["Hypertrophique"],
    ["Obstruction à l’effort", "Enquête familiale"],
    "Étiologie",
    "Canalopathies et anomalies coronaires sont les autres causes.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+Hypertrophique", "Ischémique", "Amyloïde", "Alcoolique")))
C(Carte("v70-331-24", "331-16", "prises-en-charge", "Arrêt cardiaque de l’enfant", "unique", 7,
    "Bradycardie < 60/min, enfant inconscient, mal perfusé : que faire ?",
    ["Masser"],
    ["Malgré l’oxygène", "Avant l’asystolie"],
    "Prise en charge",
    "Ventiler d’abord : l’hypoxie en est la cause principale.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+Masser", "Attendre", "Donner de la digoxine", "Refroidir")))
C(Carte("v70-331-25", "331-16", "medicaments", "Arrêt cardiaque de l’enfant", "unique", 7,
    "FV de l’enfant : après quel choc donner l’amiodarone ?",
    ["Le troisième"],
    ["5 mg/kg", "Avec l’adrénaline"],
    "Traitement",
    "Nouvelle dose possible après le cinquième.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+Le troisième", "Le premier", "Le sixième", "Aucun")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-331-26", "331-02", "prises-en-charge", "Chaîne de survie", "unique", 5,
    "Chaîne de survie : qui assure les premiers maillons ?",
    ["Le témoin"],
    ["Alerte et massage", "Avant les secours"],
    "Acteur",
    "Sept arrêts sur dix ont un témoin.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Le témoin", "Le réanimateur", "Le cardiologue", "Le régulateur seul")))
C(Carte("v70-331-27", "331-02", "methodologie", "Chaîne de survie", "unique", 5,
    "Défibrillateur public : qui a le droit de l’utiliser ?",
    ["Toute personne"],
    ["Décret de 2007", "Appareil guidé par la voix"],
    "Cadre légal",
    "L’appareil ne délivre un choc que s’il est indiqué.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Toute personne", "Un médecin seulement", "Un secouriste diplômé", "Un infirmier")))
C(Carte("v70-331-28", "331-13", "biologie", "Arrêt cardiaque", "unique", 8,
    "Vingt minutes de réanimation : quelle capnie laisse peu d’espoir ?",
    ["Moins de 10 mmHg"],
    ["EtCO2", "Intubé"],
    "Seuil",
    "À intégrer à d’autres critères, jamais seule.",
    ("ERC 2021 · Réanimation avancée de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.010"), saisie=unique("+Moins de 10 mmHg", "Moins de 40 mmHg", "Moins de 60 mmHg", "Plus de 25 mmHg")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-331-29", "331-01", "seuils", "Arrêt cardiaque", "unique", 6,
    "Arrêt cardiaque : sans massage, au bout de combien de minutes le cerveau souffre-t-il ?",
    ["3 à 5 minutes"],
    ["No flow", "Rôle du témoin"],
    "Délai",
    "Le no flow est le temps sans aucune compression.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+3 à 5 minutes", "20 à 30 secondes", "15 à 20 minutes", "30 à 40 minutes")))
C(Carte("v70-331-30", "331-06", "prises-en-charge", "Arrêt cardiaque", "unique", 7,
    "Après intubation en RCP : comment le massage se poursuit-il ?",
    ["En continu"],
    ["Plus de pause pour ventiler", "Capnographie"],
    "Prise en charge",
    "Une insufflation toutes les 6 secondes.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+En continu", "Alterné 30/2", "Interrompu toutes les 30 s", "Pause à chaque expiration")))
C(Carte("v70-331-31", "331-06", "prises-en-charge", "Arrêt cardiaque", "unique", 7,
    "Vomissement pendant la RCP : quel geste avant de reprendre ?",
    ["Tourner la tête et aspirer"],
    ["Rachis sain", "Aspiration rigide"],
    "Prise en charge",
    "Ensuite reprendre sans délai les compressions.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Tourner la tête et aspirer", "Compression de l’abdomen", "Injection d’adrénaline", "Position assise")))
C(Carte("v70-331-32", "331-07", "prises-en-charge", "Arrêt cardiaque", "unique", 7,
    "Après reprise d’une activité circulatoire : quelle PAM viser ?",
    ["≥ 60 à 65 mmHg"],
    ["Noradrénaline", "Diurèse > 0,5 mL/kg/h"],
    "Seuil",
    "Coronarographie si ST+.",
    ("ERC 2021 · Réanimation avancée de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.010"), saisie=unique("+≥ 60 à 65 mmHg", "≥ 30 mmHg", "≥ 40 mmHg", "≥ 110 mmHg")))
C(Carte("v70-331-33", "331-07", "sante-publique", "Arrêt cardiaque", "unique", 7,
    "Comateux après un arrêt cardiaque : quelle température ne pas dépasser ?",
    ["37,5 °C"],
    ["Prévention de la fièvre", "36 à 72 heures"],
    "Seuil",
    "ERC 2025 : ≤ 37,5 °C pendant 36 à 72 h (≤ 37,7 °C dans la version précédente).",
    ("ERC-ESICM 2025 · Soins après réanimation", "https://pubmed.ncbi.nlm.nih.gov/41123621/"), saisie=unique("+37,5 °C", "32 °C", "40 °C", "35 °C")))
C(Carte("v70-331-34", "331-14", "prises-en-charge", "Arrêt cardiaque", "unique", 7,
    "Défibrillateur chez un enfant de moins de 8 ans : quel réglage chercher ?",
    ["Atténuateur pédiatrique"],
    ["Électrodes antéro-postérieures", "Sinon, électrodes adultes"],
    "Prise en charge",
    "Ne jamais retarder faute d’électrodes adaptées.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+Atténuateur pédiatrique", "Mode synchronisé", "Mode stimulation", "Bouton de recharge rapide")))
C(Carte("v70-331-35", "331-15", "sante-publique", "Arrêt cardiaque", "unique", 7,
    "Enfant : quel pourcentage survit à un arrêt cardiaque extra-hospitalier ?",
    ["5 à 10 %"],
    ["Nourrisson plus sombre", "Mieux si témoin formé"],
    "Proportion",
    "Séquelles neurologiques fréquentes.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+5 à 10 %", "40 à 50 %", "70 %", "90 %")))
C(Carte("v70-331-36", "331-15", "mecanismes", "Arrêt cardiaque", "unique", 7,
    "Commotio cordis : quel mécanisme provoque l’arrêt chez un jeune sportif ?",
    ["Choc thoracique sur l’onde T"],
    ["Cœur sain", "Fibrillation ventriculaire"],
    "Repère",
    "Balle, palet, coup de pied.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+Choc thoracique sur l’onde T", "Hypoxie prolongée", "Embolie pulmonaire", "Hyperkaliémie d’effort")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-331-37", "331-01", "signes", "Arrêt cardiaque", "unique", 7,
    "Arrêt cardiaque : quel mouvement peut tromper le témoin ?",
    ["Convulsion brève"],
    ["Anoxie cérébrale", "Gasps également"],
    "Sémiologie",
    "Inconscient sans respiration normale : masser.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Convulsion brève", "Marche automatique", "Clignement volontaire", "Déglutition répétée")))
C(Carte("v70-331-38", "331-01", "etiologies", "Arrêt cardiaque", "unique", 7,
    "Arrêt cardiaque de l’adulte : quelle cause la plus fréquente ?",
    ["Coronaire"],
    ["Tabac, HTA", "Fibrillation ventriculaire"],
    "Étiologie",
    "Chez l’enfant : hypoxie.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Coronaire", "Neurologique", "Respiratoire", "Toxique")))
C(Carte("v70-331-39", "331-02", "sante-publique", "Arrêt cardiaque", "unique", 7,
    "Chaîne de survie : quel maillon suit l’alerte ?",
    ["Massage cardiaque"],
    ["Assuré par le témoin", "Avant le défibrillateur"],
    "Santé publique",
    "Quatre maillons en tout.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Massage cardiaque", "Transport", "Adrénaline", "Coronarographie")))
C(Carte("v70-331-40", "331-14", "medicaments", "Arrêt cardiaque de l’enfant", "unique", 7,
    "Enfant en asystole : dans quel délai la première adrénaline ?",
    ["Dès la voie posée"],
    ["Rythme non choquable", "10 µg/kg"],
    "Traitement",
    "Puis toutes les 3 à 5 minutes.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+Dès la voie posée", "Après 3 chocs", "Après 20 minutes", "Après l’intubation")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-331-41", "331-03", "sante-publique", "Arrêt cardiaque", "unique", 7,
    "France : combien d’arrêts cardiaques extrahospitaliers par an ?",
    ["≈ 46 000"],
    ["Domicile trois fois sur quatre", "Témoin présent souvent"],
    "Santé publique",
    "Survie < 10 %.",
    ("ERC 2021 · Épidémiologie de l’arrêt cardiaque en Europe", "https://doi.org/10.1016/j.resuscitation.2021.02.007"), saisie=unique("+≈ 46 000", "≈ 2 000", "≈ 5 000", "≈ 1 million")))
C(Carte("v70-331-42", "331-05", "sante-publique", "Arrêt cardiaque", "unique", 7,
    "Au-delà de quel no-flow le pronostic devient-il très sombre ?",
    ["10 minutes"],
    ["Sauf hypothermie, noyade glacée", "Décision d’ECMO"],
    "Durée",
    "ECMO : no-flow < 5 min.",
    ("ERC 2021 · Réanimation avancée de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.010"), saisie=unique("+10 minutes", "30 secondes", "2 heures", "1 minute")))
C(Carte("v70-331-43", "331-08", "medicaments", "Arrêt cardiaque", "unique", 7,
    "Défibrillateur : quel rythme ne se choque pas ?",
    ["Asystole"],
    ["Tracé plat", "Adrénaline d’emblée"],
    "Traitement",
    "Activité sans pouls non plus.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Asystole", "Fibrillation ventriculaire", "Tachycardie ventriculaire sans pouls", "Flutter ventriculaire")))
C(Carte("v70-331-44", "331-08", "medicaments", "Arrêt cardiaque", "unique", 7,
    "Patient porteur d’un pacemaker : où placer l’électrode du défibrillateur ?",
    ["À 8 cm du boîtier"],
    ["Position antéropostérieure possible", "Sans retarder le choc"],
    "Seuil",
    "Contrôle du stimulateur ensuite.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+À 8 cm du boîtier", "Sur le boîtier", "Sur le front", "Dans le dos seulement")))
C(Carte("v70-331-45", "331-11", "medicaments", "Arrêt cardiaque", "unique", 7,
    "Arrêt par hyperkaliémie : quel produit injecter d’abord ?",
    ["Calcium"],
    ["Dialysé", "Protection de la membrane"],
    "Traitement",
    "Puis bicarbonate, insuline-glucose.",
    ("ERC 2021 · Réanimation avancée de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.010"), saisie=unique("+Calcium", "Magnésium", "Potassium", "Glucagon")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-331-46", "331-06", "prises-en-charge", "Réanimation cardiopulmonaire", "unique", 7,
    "RCP : à quel débit d’oxygène brancher le ballon ?",
    ["15 L/min"],
    ["Avec réservoir", "FiO2 proche de 1"],
    "Seuil",
    "Éloigner l’oxygène lors du choc.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+15 L/min", "50 L/min", "6 L/min", "1 L/min")))
C(Carte("v70-331-47", "331-07", "imagerie", "Réanimation cardiopulmonaire", "unique", 7,
    "Échographie pendant la RCP : à quel moment la réaliser ?",
    ["Pendant l’analyse du rythme"],
    ["Dix secondes au plus", "Cause réversible"],
    "Imagerie",
    "Tamponnade, embolie, pneumothorax.",
    ("ERC 2021 · Réanimation avancée de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.010"), saisie=unique("+Pendant l’analyse du rythme", "Avant le massage", "Pendant les compressions", "Après le décès")))
C(Carte("v70-331-48", "331-14", "prises-en-charge", "Arrêt cardiaque de l’enfant", "unique", 7,
    "Adrénaline de l’enfant en arrêt : quelle dose par kilo ?",
    ["10 µg/kg"],
    ["Toutes les 3 à 5 minutes", "IV ou intra-osseuse"],
    "Quantité",
    "Soit 0,1 mL/kg de la solution à 0,1 mg/mL.",
    ("ERC 2021 · Réanimation pédiatrique", "https://doi.org/10.1016/j.resuscitation.2021.02.015"), saisie=unique("+10 µg/kg", "1 mg/kg", "100 µg/kg", "1 µg/kg")))
C(Carte("v71-331-01", "331-12", "prises-en-charge", "Arrêt par noyade", "unique", 5,
    "Arrêt cardiaque par noyade : par quoi commence la réanimation ?",
    ["5 insufflations"],
    ["Cause asphyxique", "Puis 30/2"],
    "Premier geste",
    "L’arrêt est hypoxique : 5 insufflations initiales, puis compressions et insufflations 30/2. Ne pas chercher à vider l’eau.",
    ("ERC, 2021", "https://doi.org/10.1016/j.resuscitation.2021.02.010"), saisie=unique("+5 insufflations", "Massage seul pendant 5 minutes", "Manœuvre de Heimlich", "Trois chocs électriques")))
C(Carte("v71-331-02", "331-13", "seuils", "CO2 et espoir", "unique", 7,
    "Après vingt minutes de RCP, quelle EtCO2 annonce un échec ?",
    ["Moins de 10 mmHg"],
    ["Capnographie", "Un argument parmi d’autres"],
    "EtCO2",
    "Une remontée brutale signale au contraire la reprise d’une circulation.",
    ("ERC 2021 · Réanimation avancée de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.010"), saisie=unique("+Moins de 10 mmHg", "Moins de 40 mmHg", "Moins de 60 mmHg", "Plus de 45 mmHg")))
C(Carte("v71-331-03", "331-06", "scores", "Compter en massant", "unique", 2,
    "RCP à deux sauveteurs chez l’adulte : quel rapport massage-ventilation ?",
    ["30/2"],
    ["Sans voie aérienne protégée", "Relais toutes les deux minutes"],
    "Rapport",
    "Chez l’enfant, deux soignants font 15/2.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+30/2", "5/1", "15/2", "50/5")))
C(Carte("v71-331-04", "331-06", "seuils", "Un souffle bref", "unique", 4,
    "Masque et ballon dans l’arrêt cardiaque : combien de temps pour chaque souffle ?",
    ["1 seconde"],
    ["Thorax qui se soulève", "Pause totale < 10 secondes"],
    "Temps",
    "Souffler trop fort gonfle l’estomac.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+1 seconde", "3 secondes", "5 secondes", "10 secondes")))
C(Carte("v71-331-05", "331-06", "seuils", "Dès que la sonde est en place", "unique", 4,
    "Arrêt cardiaque, sonde trachéale posée : à quel rythme ventiler ?",
    ["10 par minute"],
    ["Une toutes les six secondes", "Massage sans pause"],
    "Rythme",
    "Hyperventiler diminue le débit cardiaque.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+10 par minute", "2 par minute", "25 par minute", "40 par minute")))
C(Carte("v71-331-06", "331-06", "prises-en-charge", "Chez l’enfant, l’air d’abord", "unique", 3,
    "Enfant de 4 ans sans pouls : par quoi débuter avant de masser ?",
    ["5 insufflations"],
    ["Cause souvent respiratoire", "Puis 15/2"],
    "Début",
    "L’adulte, lui, reçoit d’abord le massage.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+5 insufflations", "30 compressions", "1 choc électrique", "10 tapes dans le dos")))
C(Carte("v71-331-07", "331-06", "signes", "Regarder la poitrine", "unique", 2,
    "Bouche-à-masque : à quoi voit-on que l’air entre dans les poumons ?",
    ["Soulèvement visible du thorax"],
    ["Tête en arrière", "Joint étanche"],
    "Repère",
    "Sinon, on repositionne la tête.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Soulèvement visible du thorax", "Gonflement de l’épigastre", "Coloration des ongles", "Dilatation des pupilles")))
C(Carte("v71-331-08", "331-06", "mecanismes", "Trop, c’est moins de sang", "unique", 5,
    "Hyperventiler un patient massé : quelle conséquence hémodynamique ?",
    ["Retour veineux diminué"],
    ["Pression intrathoracique élevée", "10 par minute suffisent"],
    "Conséquence",
    "La survie en est réduite.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Retour veineux diminué", "Pression coronaire augmentée", "Débit cérébral multiplié", "Résistances artérielles effondrées")))
C(Carte("v71-331-09", "331-06", "prises-en-charge", "Ouvrir le passage de l’air", "unique", 2,
    "Inconscient sans traumatisme : quel mouvement dégage la langue du pharynx ?",
    ["Bascule de la tête"],
    ["Menton relevé", "Pas si trauma cervical"],
    "Mouvement",
    "La luxation de la mandibule la remplace chez le traumatisé.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Bascule de la tête", "Flexion du cou", "Rotation du tronc", "Compression du larynx")))
C(Carte("v71-331-10", "331-06", "prises-en-charge", "Sans bouger le cou", "unique", 4,
    "Plongeur inconscient, rachis suspect : quelle manœuvre libère le pharynx ?",
    ["Subluxation de la mandibule"],
    ["Tenue en ligne", "Deux doigts derrière l’angle"],
    "Manœuvre",
    "La vie prime : si échec, on bascule un peu la tête.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Subluxation de la mandibule", "Bascule arrière de la tête", "Rotation du cou", "Flexion de la nuque")))
C(Carte("v71-331-11", "331-06", "prises-en-charge", "Un tuyau dans la bouche", "unique", 3,
    "Langue qui obstrue pendant la ventilation au masque : quel matériel poser ?",
    ["Canule de Guedel"],
    ["Patient sans réflexe nauséeux", "Bonne taille"],
    "Matériel",
    "Une taille trop petite repousse la langue en arrière.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Canule de Guedel", "Sonde nasogastrique", "Drain de Redon", "Sonde de Blakemore")))
C(Carte("v71-331-12", "331-06", "biologie", "Preuve par le CO₂", "unique", 3,
    "Sonde trachéale posée dans l’arrêt cardiaque : comment vérifier sa position ?",
    ["Capnographe"],
    ["Courbe de CO₂ expiré", "Qualité du massage aussi"],
    "Dispositif",
    "Une hausse brutale annonce le retour du pouls.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Capnographe", "Oxymètre de pouls", "Tensiomètre", "Doppler transcrânien")))
C(Carte("v71-331-13", "331-06", "prises-en-charge", "Plus de pause", "unique", 4,
    "Voie aérienne protégée : comment organiser les compressions ?",
    ["En continu"],
    ["100 à 120 par minute", "Ventilation indépendante"],
    "Organisation",
    "On ne s’arrête que pour lire le rythme.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+En continu", "Par cycles de quinze", "Un cycle sur deux", "Pendant l’expiration seule")))
C(Carte("v71-331-14", "331-06", "prises-en-charge", "Le liquide remonte", "unique", 3,
    "Régurgitation chez un patient massé : que faire avant de ventiler encore ?",
    ["Tourner la tête et aspirer"],
    ["En moins de dix secondes", "Aspirateur à portée"],
    "Geste",
    "On intube dès que possible.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+Tourner la tête et aspirer", "Souffler plus fort", "Arrêter la réanimation", "Asseoir le patient")))
C(Carte("v71-331-15", "331-06", "seuils", "Débitmètre à fond", "unique", 3,
    "Ballon autoremplisseur et réservoir : quel débit régler sur la bouteille ?",
    ["15 L/min"],
    ["Réservoir gonflé", "FiO₂ proche de 100 %"],
    "Débit",
    "Après le retour du pouls, on vise 94 à 98 %.",
    ("ERC 2021 · Réanimation de base de l’adulte", "https://doi.org/10.1016/j.resuscitation.2021.02.009"), saisie=unique("+15 L/min", "2 L/min", "5 L/min", "9 L/min")))
