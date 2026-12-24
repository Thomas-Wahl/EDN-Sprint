"""Item 324 · Éducation thérapeutique, observance et automédication."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

HAS = ("HAS · Éducation thérapeutique du patient, définition, finalités et organisation (2007)", "https://www.has-sante.fr")
CNPT = ("Collège national de pharmacologie médicale · Référentiel, item 324 Éducation thérapeutique, observance et automédication", "https://pharmacomedicale.org")
OMS = ("OMS · Adherence to long-term therapies: evidence for action (2003)", "https://www.who.int")

LOT = Lot(items=[324], theme={324: "prevention"}, icone={324: "care"}, etiquette={324: "Éducation thérapeutique et observance"})
C = LOT.cartes.append

C(Carte("etpo-etapes", "324-01", "prises-en-charge", "Étapes de l’éducation thérapeutique", "order", 1,
    "Ordonnez les quatre étapes d’un programme d’éducation thérapeutique.",
    ["Diagnostic éducatif d’abord"],
    ["Diagnostic éducatif", "Évaluation"],
    "Quatre étapes",
    "L’éducation thérapeutique du patient (ETP, OMS 1998) vise à aider les patients à acquérir ou maintenir les compétences dont ils ont besoin pour gérer au mieux leur vie avec une maladie chronique. Elle fait partie intégrante de la prise en charge (loi HPST 2009). Quatre étapes : diagnostic éducatif (bilan éducatif partagé), définition d’un programme personnalisé avec priorités d’apprentissage, mise en œuvre de séances individuelles ou collectives, évaluation des compétences acquises.",
    HAS, saisie=ordre("Diagnostic éducatif", "Programme personnalisé", "Séances d’éducation", "Évaluation des compétences")))
C(Carte("etpo-objectifs", "324-02", "prises-en-charge", "Compétences visées par l’ETP", "sort", 2,
    "Compétence d’autosoins ou d’adaptation ?",
    ["Adapter sa dose d’insuline : autosoins"],
    ["Sécurité", "Psychosociales"],
    "Deux familles",
    "Objectifs pédagogiques : compétences d’autosoins (soulager les symptômes, prendre en compte les résultats d’une autosurveillance, adapter des doses, réaliser des gestes techniques, modifier son mode de vie, prévenir les complications, impliquer l’entourage), dont des compétences de sécurité qui sauvent la vie (reconnaître une hypoglycémie, utiliser un stylo d’adrénaline) ; compétences d’adaptation ou psychosociales (se connaître, gérer ses émotions et son stress, développer un raisonnement critique, communiquer, prendre des décisions).",
    HAS, saisie=tri("Autosoins", "Adaptation", a=["Adapter sa dose d’insuline", "Réaliser une autosurveillance glycémique", "Utiliser un stylo d’adrénaline"], b=["Gérer son stress", "Exprimer ses besoins", "Prendre des décisions"])))
C(Carte("etpo-evaluation", "324-03", "methodologie", "Évaluation de l’impact de l’ETP", "truefalse", 3,
    "Vrai ou faux sur l’évaluation de l’éducation thérapeutique ?",
    ["Évaluation des compétences acquises"],
    ["Individuelle", "Programme"],
    "Deux niveaux",
    "Évaluation individuelle : compétences acquises (savoirs, savoir-faire, savoir-être), changements de comportement, vécu de la maladie, qualité de vie, critères cliniques et biologiques (HbA1c, exacerbations, hospitalisations). Évaluation du programme : autoévaluation annuelle et évaluation quadriennale par l’ARS, qui autorise les programmes (déclaration depuis 2021). L’évaluation est partagée avec le patient et sert à réajuster le programme.",
    HAS, saisie=vrai_faux("V Elle porte sur les compétences acquises par le patient | Elle ignore les compétences acquises par le patient", "V Les programmes sont suivis par l’ARS | Les programmes ne sont suivis par personne", "F Elle repose uniquement sur des critères biologiques | Elle ne repose pas uniquement sur des critères biologiques", "F Elle a lieu à la fin du programme | Elle a lieu aussi en cours de programme")))
C(Carte("etpo-projet", "324-04", "prises-en-charge", "Projet pédagogique individualisé", "single", 3,
    "Point de départ d’un projet pédagogique individualisé ?",
    ["Diagnostic éducatif partagé"],
    ["Besoins", "Contrat"],
    "Première étape",
    "Le projet pédagogique individualisé part du diagnostic éducatif : ce que le patient sait, fait, croit, ressent, son projet de vie, ses ressources et freins. On négocie ensuite avec lui des objectifs prioritaires, réalistes et mesurables (contrat d’éducation), on choisit les méthodes (séances individuelles ou collectives, ateliers) et on planifie l’évaluation. L’entourage peut être associé. Le projet est coordonné entre professionnels et réajusté au fil du suivi.",
    HAS, saisie=unique("+Diagnostic éducatif partagé", "Remise d’une brochure", "Prescription d’un programme standard", "Évaluation biologique initiale")))
C(Carte("etpo-prescription", "324-05", "prises-en-charge", "Argumenter une prescription", "multi", 2,
    "Éléments d’une prescription favorisant l’observance ?",
    ["Expliquer le but du traitement"],
    ["Nombre de prises", "Tolérance"],
    "Information",
    "Argumenter une prescription : expliquer le diagnostic, le but et le bénéfice attendu du traitement, les effets indésirables possibles et la conduite à tenir, la durée, le plan de prise (ordonnance claire, horaires) ; simplifier le schéma (une prise par jour, associations fixes) ; vérifier la compréhension (reformulation) ; tenir compte des préférences et des contraintes du patient ; programmer le suivi.",
    CNPT, saisie=multiple("+Expliquer le but du traitement", "+Prévenir des effets indésirables", "+Simplifier le schéma de prise", "+Vérifier la compréhension", "Multiplier les prises quotidiennes", "Ordonnance sans explication")))
C(Carte("etpo-definitions", "324-06", "methodologie", "Observance, concordance, alliance", "match", 2,
    "Observance, concordance, alliance : associez chaque notion à sa définition.",
    ["Observance → conformité aux prescriptions"],
    ["Concordance", "Alliance"],
    "Trois notions",
    "Observance (compliance) : degré de concordance entre le comportement du patient (prise des médicaments, régime, mode de vie) et les recommandations du médecin ; notion à connotation paternaliste. Adhésion : accord du patient au traitement, motivation. Concordance : accord négocié entre patient et médecin sur la décision thérapeutique, fondé sur le partage. Alliance thérapeutique : relation de collaboration et de confiance entre soignant et patient autour d’objectifs communs.",
    OMS, saisie=appariement(("Observance", "Conformité aux prescriptions"), ("Concordance", "Décision négociée et partagée"), ("Alliance", "Relation de confiance et de collaboration"))))
C(Carte("etpo-epidemio", "324-07", "sante-publique", "Épidémiologie de la non-observance", "slider", 2,
    "Proportion de patients chroniques observants dans les pays développés (OMS) ?",
    ["50 %"],
    ["Moitié", "Maladie chronique"],
    "Une moitié",
    "Selon l’OMS (2003), environ 50 % seulement des patients atteints de maladie chronique suivent correctement leur traitement dans les pays développés. Conséquences : échecs thérapeutiques, complications, hospitalisations évitables (une part notable des hospitalisations des sujets âgés), résistances (antibiotiques, antirétroviraux), coût élevé pour l’assurance maladie, et risque de prescriptions inutiles par fausse impression de résistance.",
    OMS, saisie=curseur("Observance", 50, 0, 100, 10, "%")))
C(Carte("etpo-malobservance", "324-08", "complications", "Conséquences de la malobservance", "multi", 2,
    "Conséquences possibles de la malobservance ?",
    ["Échec thérapeutique"],
    ["Antimicrobiens", "Hospitalisation"],
    "Conséquences",
    "La malobservance (oublis, arrêts, modification des doses, prises irrégulières, non-respect des mesures hygiéno-diététiques) entraîne : échec thérapeutique, rechutes et complications, hospitalisations, sélection de résistances, effets rebond à l’arrêt brutal (bêtabloquants, clonidine, corticoïdes), escalade thérapeutique injustifiée, surcoûts. Ses déterminants tiennent au patient, à la maladie, au traitement, au soignant et au système de soins.",
    CNPT, saisie=multiple("+Échec thérapeutique", "+Sélection de résistances", "+Effet rebond à l’arrêt brutal", "+Escalade thérapeutique injustifiée", "Meilleure tolérance au long cours", "Diminution des hospitalisations")))
C(Carte("etpo-facteurs", "324-09", "etiologies", "Facteurs de non-observance", "sort", 2,
    "Facteur lié au traitement ou à la maladie ?",
    ["Maladie asymptomatique : maladie"],
    ["Asymptomatique", "Nombre de prises"],
    "Cinq dimensions",
    "Facteurs de non-observance (OMS, cinq dimensions) : liés au patient (croyances, déni, troubles cognitifs, dépression, isolement, faible littératie), à la maladie (chronicité, absence de symptômes comme dans l’HTA ou les dyslipidémies, absence de bénéfice ressenti), au traitement (nombre de prises et de médicaments, effets indésirables, durée, coût, voie d’administration), à la relation soignant-patient, et au système de soins (accès, reste à charge).",
    OMS, saisie=tri("Traitement", "Maladie", a=["Plusieurs prises par jour", "Effets indésirables", "Traitement de longue durée"], b=["Maladie asymptomatique", "Absence de bénéfice ressenti", "Chronicité"])))
C(Carte("etpo-ameliorer", "324-10", "prises-en-charge", "Améliorer l’observance", "multi", 1,
    "Mesures améliorant l’observance ?",
    ["Simplifier le traitement"],
    ["Rythme quotidien", "Galénique"],
    "Ordonnance",
    "Améliorer l’observance : simplifier le traitement (une prise par jour, formes à libération prolongée, associations fixes), limiter le nombre de médicaments, informer et éduquer (ETP), décision partagée, aides pratiques (pilulier, rappels, alarmes, plan de prise écrit), impliquer l’entourage et le pharmacien, suivi régulier, gestion des effets indésirables, aborder le coût. Pour les mesures non médicamenteuses : objectifs progressifs et réalistes, entretien motivationnel.",
    CNPT, saisie=multiple("+Une prise par jour", "+Pilulier", "+Éducation thérapeutique", "+Implication du pharmacien", "Augmenter le nombre de médicaments", "Prises multiples dans la journée")))
C(Carte("etpo-comportements", "324-11", "methodologie", "Diversité des comportements de non-observance", "truefalse", 2,
    "Vrai ou faux sur les comportements de non-observance ?",
    ["Un patient peut avoir plusieurs comportements"],
    ["Variable", "Intentionnelle"],
    "Pluriel",
    "Un même patient peut présenter différents comportements de non-observance selon les traitements et dans le temps : non-observance intentionnelle (arrêt volontaire par crainte des effets indésirables, sentiment de guérison) ou non intentionnelle (oublis, erreurs de compréhension), observance partielle, vacances thérapeutiques, prise excessive, observance « de façade » avant la consultation. L’observance n’est pas une caractéristique fixe du patient.",
    CNPT, saisie=vrai_faux("V L’observance d’un patient varie selon les traitements | L’observance d’un patient est identique d’un traitement à l’autre", "V La non-observance peut être volontaire ou involontaire | La non-observance est involontaire", "F Un patient est observant ou non une fois pour de bon", "F La non-observance se résume à un oubli")))
C(Carte("etpo-non-jugement", "324-12", "methodologie", "Attitude de non-jugement", "single", 2,
    "Pourquoi adopter une attitude de non-jugement sur l’observance ?",
    ["Pour que le patient ose en parler"],
    ["Alliance thérapeutique", "Culpabilité"],
    "Confiance",
    "Le non-jugement consiste à accueillir les difficultés du patient sans le blâmer ni le culpabiliser. Il permet au patient d’exprimer honnêtement ses oublis, arrêts ou doutes, condition indispensable pour évaluer l’observance réelle, en comprendre les causes et ajuster le traitement. Une attitude moralisatrice favorise la dissimulation et rompt l’alliance thérapeutique.",
    HAS, saisie=unique("+Pour que le patient ose en parler", "Pour éviter de discuter le traitement", "Pour transférer la responsabilité au patient", "Pour raccourcir la consultation")))
C(Carte("etpo-communication", "324-13", "methodologie", "Évaluer l’observance en entretien", "multi", 3,
    "Techniques de communication pour évaluer l’observance ?",
    ["Questions ouvertes"],
    ["Sans jugement", "Écoute active"],
    "Entretien non directif",
    "Techniques : questions ouvertes (« comment prenez-vous votre traitement ? »), normalisation (« beaucoup de patients oublient parfois, est-ce votre cas ? »), écoute active, reformulation, entretien motivationnel, échelle validée (questionnaire de Girerd), décompte des comprimés, données de délivrance en pharmacie, dosages plasmatiques si besoin. Éviter les questions fermées et culpabilisantes.",
    CNPT, saisie=multiple("+Questions ouvertes", "+Normaliser l’oubli", "+Reformulation", "+Questionnaire de Girerd", "Question fermée culpabilisante", "Interrogatoire rapide sans écoute")))
C(Carte("etpo-automedication-types", "324-14", "medicaments", "Types d’automédication", "truefalse", 2,
    "Vrai ou faux sur l’automédication ?",
    ["Inclut la réutilisation d’une ancienne ordonnance"],
    ["Armoire à pharmacie", "Sans prescription"],
    "Sans avis médical",
    "Automédication : utilisation par le patient, de sa propre initiative et sans prescription médicale, de médicaments pour lui ou son entourage. Types : achat en pharmacie de médicaments de prescription facultative (médication officinale, encadrée par le pharmacien), utilisation de l’armoire à pharmacie familiale ou d’anciennes ordonnances, médicaments obtenus auprès de l’entourage ou sur internet, produits de phytothérapie et compléments alimentaires.",
    CNPT, saisie=vrai_faux("V Elle inclut la réutilisation d’une ancienne ordonnance | Elle exclut la réutilisation d’une ancienne ordonnance", "V Elle inclut les médicaments achetés sans ordonnance | Elle exclut les médicaments achetés sans ordonnance", "F Elle ne concerne que les médicaments achetés sur internet", "F Un pharmacien ne peut pas y participer | Un pharmacien peut y participer")))
C(Carte("etpo-automedication-frequence", "324-15", "sante-publique", "Fréquence de l’automédication", "truefalse", 3,
    "Vrai ou faux sur la fréquence de l’automédication ?",
    ["Elle concerne la majorité des Français"],
    ["Fréquente", "Rôle du médecin"],
    "Majorité",
    "L’automédication concerne la majorité de la population française (plus de 80 % y ont recours au moins occasionnellement). Le médecin doit l’intégrer : interroger systématiquement sur les médicaments pris sans ordonnance, informer sur ses risques et éduquer le patient à une automédication responsable (quels médicaments, quelle durée, quand consulter).",
    CNPT, saisie=vrai_faux("V Elle concerne la majorité de la population", "V Le médecin doit la rechercher à chaque consultation | Le médecin n’a pas à la rechercher", "F Elle est rare en France", "F Le médecin n’a pas de rôle éducatif dans l’automédication | Le médecin a un rôle éducatif dans l’automédication")))
C(Carte("etpo-medicaments", "324-16", "medicaments", "Médicaments de l’automédication", "multi", 1,
    "Classes médicamenteuses les plus utilisées en automédication ?",
    ["Antalgiques et antipyrétiques"],
    ["Douleur et fièvre", "Sans ordonnance"],
    "Antalgiques",
    "Principaux médicaments de l’automédication : antalgiques et antipyrétiques (paracétamol, AINS dont ibuprofène, aspirine), médicaments ORL et de la toux, antihistaminiques, médicaments digestifs (antiacides, antidiarrhéiques, laxatifs), vitamines et compléments, produits dermatologiques, hypnotiques à base de plantes. Depuis 2020, paracétamol, ibuprofène et aspirine sont placés derrière le comptoir du pharmacien.",
    CNPT, saisie=multiple("+Paracétamol", "+Ibuprofène", "+Antitussifs", "+Antiacides", "Anticoagulants oraux", "Antiarythmiques")))
C(Carte("etpo-officinale", "324-17", "medicaments", "Médication officinale", "truefalse", 3,
    "Vrai ou faux sur les médicaments de médication officinale ?",
    ["Prescription médicale facultative"],
    ["Libre accès", "Pharmacien"],
    "Statut réglementaire",
    "Médicaments de médication officinale : médicaments à prescription médicale facultative, pouvant être présentés en libre accès devant le comptoir (liste fixée par l’ANSM depuis 2008), avec des indications adaptées à l’automédication, des doses et durées limitées, un conditionnement réduit et une notice adaptée. Ils restent délivrés en pharmacie, avec le conseil du pharmacien. Non remboursés en l’absence de prescription.",
    CNPT, saisie=vrai_faux("V Leur prescription est facultative | Leur prescription est requise", "V Ils sont vendus uniquement en pharmacie", "F Ils sont vendus en grande surface en France | Ils ne sont pas vendus en grande surface en France", "F Ils sont remboursés sans ordonnance | Ils ne sont pas remboursés sans ordonnance")))
C(Carte("etpo-acteurs", "324-18", "sante-publique", "Acteurs de l’automédication", "multi", 2,
    "Acteurs et facteurs influençant l’automédication ?",
    ["Le pharmacien"],
    ["Médias", "Proches"],
    "Acteurs",
    "Acteurs : le patient (expérience antérieure, perception de la bénignité, accès aux soins, coût), le pharmacien (conseil, premier recours), le médecin (éducation, ordonnances antérieures), l’entourage, les médias, internet et la publicité grand public (autorisée pour les médicaments non remboursables et sans prescription obligatoire), l’industrie et les pouvoirs publics (déremboursements, libre accès).",
    CNPT, saisie=multiple("+Le pharmacien", "+L’entourage", "+La publicité grand public", "+Internet", "L’Agence de la biomédecine", "L’Établissement français du sang")))
C(Carte("etpo-risques", "324-19", "complications", "Risques de l’automédication", "multi", 1,
    "Risques de l’automédication ?",
    ["Retard diagnostique"],
    ["Association", "Dose"],
    "Risques",
    "Risques : retard diagnostique (masquage d’une maladie grave par un antalgique ou antipyrétique), interactions médicamenteuses (AINS et anticoagulants, AINS et IEC ou diurétiques), surdosage par association de spécialités contenant la même molécule (paracétamol et hépatotoxicité), contre-indications méconnues (AINS et grossesse dès 24 SA, insuffisance rénale, ulcère), populations à risque (enfant, sujet âgé, femme enceinte), mésusage et dépendance (codéine, laxatifs).",
    CNPT, saisie=multiple("+Retard diagnostique", "+Interaction médicamenteuse", "+Surdosage en paracétamol", "+AINS pendant la grossesse", "Meilleure observance des traitements chroniques", "Diagnostic plus précoce")))
C(Carte("etpo-medecine-personnalisee", "324-20", "methodologie", "Médecine personnalisée et centrée sur la personne", "match", 3,
    "Associez chaque concept à sa définition.",
    ["Médecine de précision → profil biologique"],
    ["Génome", "Préférences"],
    "Deux sens",
    "Médecine personnalisée ou de précision : adaptation du traitement aux caractéristiques biologiques individuelles du patient ou de sa maladie (génome, biomarqueurs, pharmacogénétique, thérapies ciblées en oncologie). Médecine centrée sur la personne : prise en compte globale du patient, de ses valeurs, préférences, contexte de vie et projet, avec décision médicale partagée.",
    CNPT, saisie=appariement(("Médecine de précision", "Profil biologique et génétique"), ("Médecine centrée sur la personne", "Valeurs et préférences du patient"), ("Pharmacogénétique", "Variabilité génétique de la réponse"))))
C(Carte("etpo-personnaliser", "324-21", "prises-en-charge", "Personnaliser la prise en charge", "multi", 2,
    "Principes pour personnaliser une prise en charge médicale ?",
    ["Décision médicale partagée"],
    ["Terrain", "Valeurs du patient"],
    "Médecine centrée sur le patient",
    "Personnaliser : intégrer les données de la science (recommandations), l’expertise clinique et les préférences du patient (médecine fondée sur les preuves) ; tenir compte de l’âge, des comorbidités, de la polymédication, des fonctions rénale et hépatique, du contexte social et culturel, des objectifs de vie ; décision médicale partagée ; biomarqueurs et pharmacogénétique quand ils existent ; réévaluation régulière.",
    HAS, saisie=multiple("+Décision médicale partagée", "+Prise en compte des comorbidités", "+Préférences du patient", "+Fonction rénale", "Application stricte d’un protocole unique", "Ignorer les préférences du patient")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "etpo-etapes": "edn-324-01-v58",
    "etpo-objectifs": "lot-324-02",
    "etpo-evaluation": "lot-324-03",
    "etpo-projet": "lot-324-04",
    "etpo-prescription": "lot-324-05",
    "etpo-definitions": "lot-324-06",
    "etpo-epidemio": "lot-324-07",
    "etpo-malobservance": "lot-324-08",
    "etpo-facteurs": "lot-324-09",
    "etpo-ameliorer": "lot-324-10",
    "etpo-comportements": "lot-324-11",
    "etpo-non-jugement": "lot-324-12",
    "etpo-communication": "lot-324-13",
    "etpo-automedication-types": "lot-324-14",
    "etpo-automedication-frequence": "lot-324-15",
    "etpo-medicaments": "lot-324-16",
    "etpo-officinale": "lot-324-17",
    "etpo-acteurs": "lot-324-18",
    "etpo-risques": "lot-324-19",
    "etpo-medecine-personnalisee": "lot-324-20",
    "etpo-personnaliser": "lot-324-21"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 16) ---

# --- couverture 2026-12 (vague 18) ---
C(Carte("etpo-o-aut1", "324-18", "sante-publique", "Automédication : acteurs et facteurs", "multiple", 3,
    "Automédication : facteurs influençant le choix ?",
    ["Expérience antérieure", "Perception de la bénignité", "Accès aux soins", "Ordonnances antérieures"],
    ["Pharmacien", "Premier recours"],
    "Facteurs",
    "Acteurs : patient, entourage, pharmacien (premier recours, conseil), médias et internet ; publicité autorisée pour les médicaments non remboursables. Facteurs : expérience antérieure, perception de la bénignité, accès aux soins, coût, ordonnances antérieures, armoire à pharmacie familiale.",
    HAS, saisie=multiple("+Expérience antérieure", "+Perception de la bénignité", "+Accès aux soins", "+Ordonnances antérieures", "Groupe sanguin", "Statut vaccinal")))
C(Carte("etpo-o-aut2", "324-18", "sante-publique", "Publicité pour les médicaments", "unique", 4,
    "Publicité grand public pour un médicament : autorisée pour ?",
    ["Médicaments non remboursables"],
    ["Prescription médicale", "ANSM"],
    "Publicité",
    "La publicité auprès du grand public n’est autorisée que pour les médicaments non soumis à prescription et non remboursables, après visa de l’ANSM.",
    HAS, saisie=unique("+Médicaments non remboursables", "Antibiotiques", "Médicaments sur liste I", "Médicaments remboursés à 65 %")))
C(Carte("etpo-o-obs1", "324-11", "signes", "Comportements de non-observance", "multiple", 3,
    "Non-observance : comportements possibles chez un même patient ?",
    ["Arrêt par crainte des effets indésirables", "Observance de façade avant consultation", "Vacances thérapeutiques", "Erreurs de compréhension"],
    ["Variable", "Fluctuante"],
    "Formes",
    "Un même patient peut avoir différents comportements : oublis, erreurs de compréhension, arrêt volontaire par crainte des effets indésirables ou par sentiment de guérison, vacances thérapeutiques, observance « de façade » avant la consultation. L’observance n’est pas une caractéristique fixe du patient.",
    HAS, saisie=multiple("+Arrêt par crainte des effets indésirables", "+Observance de façade avant consultation", "+Vacances thérapeutiques", "+Erreurs de compréhension", "Prise exacte et régulière", "Surdosage volontaire régulier")))
C(Carte("etpo-o-obs2", "324-11", "methodologie", "Nature de l’observance", "truefalse", 3,
    "Observance au fil du temps : vrai ou faux ?",
    ["Évaluer"],
    ["Fluctuante", "Patient"],
    "Principe",
    "L’observance n’est pas une caractéristique fixe : elle varie dans le temps et selon les médicaments chez un même patient (sentiment de guérison, effets indésirables, contexte de vie).",
    CNPT, saisie=vrai_faux("V Variable dans le temps | Stable chez un même patient", "V Différente selon les médicaments | Identique pour chaque médicament", "V Sentiment de guérison favorisant l’arrêt | Sentiment de guérison renforçant la prise")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("etpo-i-def1", "324-01", "prises-en-charge", "Éducation thérapeutique : étapes", "order", 3,
    "Éducation thérapeutique : étapes ?",
    ["Bilan éducatif partagé", "Programme personnalisé", "Séances individuelles ou collectives", "Évaluation des compétences"],
    ["Maladie chronique", "OMS"],
    "ETP",
    "L’ETP vise à aider les patients à acquérir ou maintenir les compétences dont ils ont besoin pour gérer au mieux leur vie avec une maladie chronique (OMS). Elle fait partie intégrante de la prise en charge. Étapes : bilan éducatif partagé (diagnostic éducatif), définition d’un programme personnalisé avec priorités d’apprentissage, mise en œuvre de séances individuelles ou collectives, évaluation des compétences acquises.",
    HAS, saisie=ordre("Bilan éducatif partagé", "Programme personnalisé", "Séances individuelles ou collectives", "Évaluation des compétences")))
C(Carte("etpo-i-def2", "324-01", "prises-en-charge", "ETP : définition", "vrai_faux", 3,
    "Éducation thérapeutique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Compétences", "Chronique"],
    "Définition",
    "L’ETP vise à aider les patients à acquérir ou maintenir des compétences pour gérer leur vie avec une maladie chronique ; elle fait partie intégrante de la prise en charge, débute par un bilan éducatif partagé.",
    HAS, saisie=vrai_faux("V Partie intégrante de la prise en charge | Activité facultative séparée du soin", "V Débute par un bilan éducatif partagé | Débute par une séance collective", "V Compétences d’autosoins et d’adaptation | Simple information écrite")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("etpo-l-obs1", "324-06", "prises-en-charge", "Observance, concordance, alliance", "match", 3,
    "Observance et alliance, notion et définition : appariez.",
    ["Appariement"],
    ["Traitement", "Relation"],
    "Définitions",
    "Observance : degré de concordance entre le comportement du patient (prise des médicaments, règles hygiéno-diététiques) et les recommandations du médecin, notion à connotation paternaliste. Concordance : accord négocié entre patient et médecin sur la décision thérapeutique. Alliance thérapeutique : collaboration du soignant et du patient autour d’objectifs communs.",
    HAS, saisie=appariement(("Observance", "Conformité aux recommandations"), ("Concordance", "Accord négocié sur la décision"), ("Alliance thérapeutique", "Collaboration autour d’objectifs communs"))))
C(Carte("etpo-l-aut1", "324-16", "medicaments", "Automédication", "truefalse", 3,
    "Automédication : vrai ou faux ?",
    ["Évaluer"],
    ["Pharmacie", "Comptoir"],
    "Médicaments",
    "Principaux médicaments de l’automédication : antalgiques, médicaments du rhume, médicaments digestifs, produits dermatologiques, hypnotiques à base de plantes. Depuis 2020, paracétamol, ibuprofène et aspirine sont placés derrière le comptoir du pharmacien (plus en libre accès).",
    CNPT, saisie=vrai_faux("V Paracétamol derrière le comptoir depuis 2020 | Paracétamol en libre accès depuis 2020", "V Médicaments digestifs fréquents | Médicaments digestifs exclus", "V Conseil du pharmacien | Délivrance sans pharmacien")))
C(Carte("etpo-l-ppi1", "324-04", "prises-en-charge", "Programme d’ETP personnalisé", "order", 3,
    "Éducation thérapeutique personnalisée : étapes ?",
    ["Diagnostic éducatif", "Objectifs négociés", "Séances éducatives", "Évaluation"],
    ["Maladie chronique", "Patient"],
    "Étapes",
    "Programme personnalisé d’ETP : diagnostic éducatif (besoins, ressources, projets), on négocie ensuite avec le patient des objectifs prioritaires (compétences d’autosoins et d’adaptation), on choisit les méthodes (séances individuelles ou collectives), puis on planifie l’évaluation. L’entourage peut être associé ; le projet est coordonné entre professionnels.",
    HAS, saisie=ordre("Diagnostic éducatif", "Objectifs négociés", "Séances éducatives", "Évaluation")))
C(Carte("etpo-l-com1", "324-13", "prises-en-charge", "Évaluer l’observance", "multiple", 3,
    "Observance : comment la faire dire ?",
    ["Question ouverte sur la prise", "Données de délivrance en pharmacie", "Normaliser les oublis"],
    ["Entretien", "Écoute"],
    "Techniques",
    "Éviter les questions fermées ; poser des questions ouvertes (« comment prenez-vous votre traitement ? »), normaliser (« beaucoup de patients oublient parfois… »), écoute active ; compléter par les données de délivrance en pharmacie, le comptage, des dosages plasmatiques si besoin.",
    HAS, saisie=multiple("+Question ouverte sur la prise", "+Données de délivrance en pharmacie", "+Normaliser les oublis", "Question fermée « vous le prenez bien ? »", "Menace d’arrêt du suivi")))
C(Carte("etpo-l-nj1", "324-12", "prises-en-charge", "Non-jugement", "truefalse", 3,
    "Non-jugement en consultation : vrai ou faux ?",
    ["Évaluer"],
    ["Entretien", "Alliance"],
    "Principe",
    "Le non-jugement consiste à accueillir les difficultés du patient sans le blâmer ni le culpabiliser : il permet au patient d’exprimer honnêtement ses oublis, condition indispensable pour évaluer l’observance réelle et en comprendre les causes. Une attitude moralisatrice favorise la dissimulation et rompt l’alliance thérapeutique.",
    CNPT, saisie=vrai_faux("V Attitude moralisatrice favorise la dissimulation | Attitude moralisatrice améliore la franchise", "V Condition pour évaluer l’observance | Sans lien avec l’observance", "V Comprendre les causes des oublis | Sanctionner les oublis")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("etpo-a-arg1", "324-05", "prises-en-charge", "Argumenter une prescription", "multiple", 2,
    "Améliorer l’observance dès la prescription : leviers ?",
    ["Ordonnance claire", "Associations fixes", "Préférences du patient"],
    ["Adhésion", "Éducation"],
    "Leviers",
    "Expliquer le bénéfice attendu et la conduite à tenir, tenir compte des préférences, simplifier (ordonnance claire, prises réduites, associations fixes), éduquer et réévaluer.",
    HAS, saisie=multiple("+Ordonnance claire", "+Associations fixes", "+Préférences du patient", "Multiplier les prises", "Changer souvent de molécule")))
C(Carte("etpo-a-epi1", "324-07", "seuils", "Observance des maladies chroniques", "unique", 2,
    "Maladies chroniques (OMS) : part de patients observants ?",
    ["≈ 50 %"],
    ["Chronique", "Adhésion"],
    "Chiffre",
    "Environ 50 % seulement des patients atteints de maladie chronique suivent correctement leur traitement dans les pays développés.",
    OMS, saisie=unique("+≈ 50 %", "≈ 95 %", "≈ 10 %", "≈ 80 %")))
C(Carte("etpo-a-epi2", "324-07", "sante-publique", "Conséquences de la non-observance", "multiple", 3,
    "Non-observance : conséquences en santé publique ?",
    ["Hospitalisations évitables", "Échecs thérapeutiques", "Escalade de prescriptions"],
    ["Coût", "Adhésion"],
    "Conséquences",
    "Échecs thérapeutiques, hospitalisations évitables (part notable chez le sujet âgé), coût élevé pour l’assurance maladie, prescriptions inutiles par fausse impression de résistance.",
    OMS, saisie=multiple("+Hospitalisations évitables", "+Échecs thérapeutiques", "+Escalade de prescriptions", "Baisse des résistances", "Baisse des coûts")))
C(Carte("etpo-a-per1", "324-21", "prises-en-charge", "Personnaliser la prise en charge", "multiple", 3,
    "Personnaliser une prise en charge : éléments à intégrer ?",
    ["Données de la science", "Expertise clinique", "Contexte social"],
    ["Individualiser", "Patient"],
    "Principes",
    "Intégrer les données de la science (médecine fondée sur les preuves), l’expertise clinique, les préférences du patient et son contexte social, les biomarqueurs ou la pharmacogénétique quand ils existent, avec réévaluation régulière.",
    HAS, saisie=multiple("+Données de la science", "+Expertise clinique", "+Contexte social", "Préférences du prescripteur", "Avis du laboratoire")))
C(Carte("etpo-a-aut1", "324-14", "medicaments", "Formes d’automédication", "multiple", 2,
    "Automédication : situations concernées ?",
    ["Armoire à pharmacie familiale", "Médicaments de l’entourage", "Phytothérapie"],
    ["Initiative", "Sans ordonnance"],
    "Définition",
    "Utilisation de sa propre initiative de médicaments de prescription facultative achetés en pharmacie, de l’armoire à pharmacie familiale, de médicaments obtenus auprès de l’entourage, de produits de phytothérapie ou de compléments alimentaires.",
    HAS, saisie=multiple("+Armoire à pharmacie familiale", "+Médicaments de l’entourage", "+Phytothérapie", "Renouvellement par le médecin", "Prescription hospitalière")))
C(Carte("etpo-a-fac1", "324-09", "etiologies", "Facteurs de non-observance", "match", 3,
    "Dimension OMS et facteur de non-observance : appariez.",
    ["Appariement"],
    ["Cinq dimensions", "Adhésion"],
    "Facteurs",
    "Cinq dimensions OMS : patient (troubles cognitifs, faible littératie), traitement (voie d’administration, nombre de prises), maladie (asymptomatique), système de soins et relation soignant-patient, facteurs socio-économiques.",
    OMS, saisie=appariement(("Patient", "Faible littératie"), ("Traitement", "Voie d’administration"), ("Système de soins", "Relation soignant-patient"), ("Maladie", "Absence de symptômes"))))
C(Carte("etpo-a-mal1", "324-08", "sante-publique", "Formes de malobservance", "multiple", 2,
    "Malobservance : formes possibles ?",
    ["Prises irrégulières", "Modification des doses", "Règles hygiéno-diététiques négligées"],
    ["Adhésion", "Écart"],
    "Formes",
    "La malobservance comprend les prises irrégulières, la modification des doses, les arrêts, le non-respect des mesures hygiéno-diététiques et des rendez-vous ; déterminants liés au patient, au traitement, à la maladie et au système de soins.",
    HAS, saisie=multiple("+Prises irrégulières", "+Modification des doses", "+Règles hygiéno-diététiques négligées", "Effet indésirable signalé", "Prise à heure fixe")))
C(Carte("etpo-a-med1", "324-20", "methodologie", "Médecine de précision et centrée sur la personne", "match", 3,
    "Concept et définition : appariez.",
    ["Appariement"],
    ["Individualisation", "Approche"],
    "Définitions",
    "Médecine de précision : adaptation du traitement aux caractéristiques biologiques individuelles (biomarqueurs, thérapies ciblées en oncologie). Médecine centrée sur la personne : prise en compte globale du patient et de son contexte de vie, avec décision médicale partagée.",
    HAS, saisie=appariement(("Médecine de précision", "Biomarqueurs individuels"), ("Médecine centrée sur la personne", "Décision partagée et contexte de vie"), ("Thérapie ciblée", "Anomalie moléculaire de la tumeur"))))
C(Carte("etpo-a-etp1", "324-02", "prises-en-charge", "Objectifs de l’ETP", "multiple", 3,
    "Éducation thérapeutique : compétences visées ?",
    ["Soulager ses symptômes", "Gestes techniques", "Compétences de sécurité"],
    ["Autosoins", "Adaptation"],
    "Objectifs",
    "Compétences d’autosoins (soulager les symptômes, réaliser des gestes techniques, modifier son mode de vie, compétences de sécurité qui sauvent la vie) et d’adaptation (raisonnement critique, gestion des émotions).",
    HAS, saisie=multiple("+Soulager ses symptômes", "+Gestes techniques", "+Compétences de sécurité", "Poser son propre diagnostic", "Prescrire ses traitements")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("etpo-c-mof1", "324-17", "medicaments", "Médication officinale", "truefalse", 3,
    "Libre accès en pharmacie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pharmacie", "Libre accès"],
    "Statut",
    "Les médicaments de médication officinale (liste fixée par l’ANSM depuis 2008) peuvent être présentés en libre accès devant le comptoir, restent délivrés en pharmacie, avec des indications adaptées à l’automédication, des durées limitées et un conditionnement réduit.",
    HAS, saisie=vrai_faux("V Présentés devant le comptoir | Présentés en grande surface", "V Conditionnement réduit | Grands conditionnements", "V Indications adaptées à l’automédication | Indications réservées au spécialiste")))
C(Carte("etpo-c-mof2", "324-15", "sante-publique", "Automédication en consultation", "multiple", 3,
    "Automédication : rôle du médecin en consultation ?",
    ["Interroger sur les prises sans ordonnance", "Informer sur les risques"],
    ["Patient", "Éducation"],
    "Prévention",
    "Plus de 80 % des patients y ont recours au moins occasionnellement : le médecin interroge sur les médicaments pris sans ordonnance, informe sur les risques et éduque à une automédication responsable (quels médicaments, quelle durée).",
    HAS, saisie=multiple("+Interroger sur les prises sans ordonnance", "+Informer sur les risques", "Interdire les prises sans avis", "Laisser ce rôle au pharmacien")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("etpo-x2-obs1", "324-10", "prises-en-charge", "Améliorer l’observance", "multiple", 2,
    "Leviers d’amélioration de l’observance ?",
    ["Associations fixes", "Plan de prise écrit", "Gestion des effets indésirables"],
    ["Traitement", "Patient"],
    "Adhésion",
    "Améliorer l’observance : limiter le nombre de médicaments et de prises, formes à libération prolongée, associations fixes, plan de prise écrit, pilulier, gestion des effets indésirables, éducation thérapeutique, alliance thérapeutique.",
    HAS, saisie=multiple("+Associations fixes", "+Plan de prise écrit", "+Gestion des effets indésirables", "Multiplier les prises quotidiennes", "Changer souvent de traitement")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("etpo-y2-aut1", "324-18", "sante-publique", "Acteurs de l’automédication", "multiple", 2,
    "Automédication : acteurs impliqués ?",
    ["Pharmacien d’officine", "Entourage familial", "Industriels"],
    ["Comptoir", "Ordonnance"],
    "Acteurs",
    "Acteurs : patient et entourage (armoire à pharmacie familiale), pharmacien d’officine (conseil, premier recours), médecin, industriels (publicité grand public après visa de l’ANSM), médias et internet ; médicaments disponibles sans prescription obligatoire.",
    HAS, saisie=multiple("+Pharmacien d’officine", "+Entourage familial", "+Industriels", "Caisse d’allocations familiales", "Inspection du travail")))
C(Carte("etpo-y2-etp1", "324-04", "prises-en-charge", "Étapes d’un programme personnalisé d’ETP", "order", 2,
    "Ordonner les étapes d’un programme personnalisé d’ETP.",
    ["Ordre"],
    ["Éducation", "Chronique"],
    "Étapes",
    "Programme personnalisé d’ETP : diagnostic éducatif (bilan partagé), définition des compétences à acquérir, choix des contenus et méthodes, mise en œuvre des séances, puis évaluation des compétences et du programme, réajusté au fil du suivi. L’entourage peut être associé ; coordonné entre professionnels.",
    HAS, saisie=ordre("Diagnostic éducatif", "Objectifs de compétences", "Séances éducatives", "Évaluation individuelle")))
C(Carte("etpo-y2-arg1", "324-05", "prises-en-charge", "Favoriser l’observance", "multiple", 2,
    "Prescription : facteurs favorisant l’observance ?",
    ["Prises quotidiennes réduites", "Préférences du patient", "Bénéfice expliqué"],
    ["Traitement", "Ordonnance"],
    "Adhésion",
    "Argumenter une prescription : expliquer la maladie et le bénéfice attendu du traitement, les effets indésirables et la conduite à tenir, tenir compte des préférences, simplifier le schéma (prises réduites, associations fixes), programmer le suivi.",
    HAS, saisie=multiple("+Prises quotidiennes réduites", "+Préférences du patient", "+Bénéfice expliqué", "Multiplier les prises", "Ordonnance sans explication")))

# --- couverture 2026-12 (vague 36) ---

# --- couverture 2026-12 (vague 37) ---
C(Carte("etpo-e3-obs1", "324-07", "sante-publique", "Observance : déterminants", "multiple", 2,
    "Non-observance : facteurs liés au traitement ?",
    ["Nombre de prises élevé", "Effets indésirables", "Coût"],
    ["Traitement", "Patient"],
    "Facteurs",
    "Non-observance : environ 50 % des patients chroniques observants (OMS) ; facteurs liés au traitement (complexité, nombre de prises, effets indésirables, durée, coût), au patient (croyances, déni, troubles cognitifs, dépression), à la maladie (asymptomatique), à la relation soignant-soigné ; conséquences : échecs, hospitalisations évitables, coûts.",
    OMS, saisie=multiple("+Nombre de prises élevé", "+Effets indésirables", "+Coût", "Traitement en prise unique", "Traitement bien toléré")))
C(Carte("etpo-e3-nj1", "324-12", "methodologie", "Non-jugement : formulation", "unique", 2,
    "Évaluer l’observance sans juger : question adaptée ?",
    ["Il arrive souvent d’oublier, combien de fois cette semaine ?"],
    ["Consultation", "Observance"],
    "Formulation",
    "Non-jugement : attitude permettant au patient d’exprimer ses difficultés (oublis, arrêt volontaire) sans crainte ; questions ouvertes normalisant l’oubli (« Il arrive à beaucoup de patients d’oublier, combien de fois cette semaine ? ») ; éviter les questions fermées culpabilisantes.",
    CNPT, saisie=unique("+Il arrive souvent d’oublier, combien de fois cette semaine ?", "Vous prenez bien vos médicaments comme prévu ?", "Pourquoi ne suivez-vous pas mon ordonnance ?", "Vous savez bien que c’est dangereux d’oublier vos comprimés ?")))
C(Carte("etpo-e3-pers1", "324-21", "methodologie", "Décision partagée : étapes", "multiple", 2,
    "Décision médicale partagée : éléments ?",
    ["Présentation des options", "Recueil des préférences", "Délibération commune"],
    ["Décision", "Patient"],
    "Décision partagée",
    "Personnaliser la prise en charge : intégrer les données de la science, l’expertise clinique, les préférences et valeurs du patient, son contexte (social, familial, professionnel) ; décision médicale partagée : information sur les options (bénéfices, risques, incertitudes), recueil des préférences, délibération, choix commun ; éducation thérapeutique.",
    HAS, saisie=multiple("+Présentation des options", "+Recueil des préférences", "+Délibération commune", "Choix imposé par le médecin", "Absence d’information sur les risques")))
C(Carte("etpo-e3-mal1", "324-08", "sante-publique", "Malobservance : formes", "match", 2,
    "Forme de malobservance et exemple : appariez.",
    ["Appariement"],
    ["Traitement", "Patient"],
    "Formes",
    "Malobservance : formes : non-initiation (ordonnance non délivrée), mise en œuvre irrégulière (oublis, prises décalées, doses modifiées), arrêt prématuré (non-persistance), surconsommation ; déterminants : traitement, patient, maladie, système de soins ; conséquences : échec, résistances (antibiotiques, antirétroviraux), effets indésirables (rebond à l’arrêt des bêtabloquants).",
    OMS, saisie=appariement(("Ordonnance non délivrée en pharmacie", "Non-initiation"), ("Arrêt après 2 mois", "Non-persistance"), ("Oublis fréquents", "Mise en œuvre irrégulière"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("etpo-i3-auto1", "324-19", "medicaments", "Automédication : risques", "multiple", 2,
    "Patient qui se soigne seul avec des produits sans ordonnance : dangers ?",
    ["Surdosage par spécialités de même molécule", "Retard diagnostique", "Interactions médicamenteuses"],
    ["Pharmacie", "Patient"],
    "Risques",
    "Risques de l’automédication : surdosage par association de spécialités contenant la même molécule (paracétamol), interactions médicamenteuses, contre-indications méconnues (insuffisance rénale, AINS), masquage d’une maladie grave par un antalgique (retard diagnostique), populations à risque (femme enceinte, sujet âgé, enfant).",
    HAS, saisie=multiple("+Surdosage par spécialités de même molécule", "+Retard diagnostique", "+Interactions médicamenteuses", "Résistance aux vaccins", "Meilleure observance")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("etpo-j3-obs1", "324-10", "prises-en-charge", "Améliorer l’observance", "multiple", 1,
    "Leviers pour améliorer l’observance ?",
    ["Limiter le nombre de médicaments", "Plan de prise écrit", "Impliquer l’entourage"],
    ["Traitement", "Patient"],
    "Observance",
    "Améliorer l’observance : décision partagée, limiter le nombre de médicaments et de prises, formes à libération prolongée, plan de prise écrit, aides pratiques (pilulier), impliquer l’entourage, gestion des effets indésirables, éducation thérapeutique.",
    HAS, saisie=multiple("+Limiter le nombre de médicaments", "+Plan de prise écrit", "+Impliquer l’entourage", "Multiplier les prises quotidiennes", "Ordonnance illisible")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("etpo-k3-nj1", "324-12", "prises-en-charge", "Non-jugement", "truefalse", 2,
    "Non-jugement en éducation thérapeutique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Patient", "Écoute"],
    "Non-jugement",
    "Le non-jugement consiste à accueillir les difficultés du patient sans le blâmer ni le culpabiliser : attitude permettant au patient d’exprimer ses difficultés et ses oublis honnêtement ; questions ouvertes normalisant l’oubli (« Il arrive à beaucoup de patients d’oublier, combien de fois cette semaine ? ») ; éviter les questions fermées culpabilisantes ; le jugement rompt l’alliance thérapeutique.",
    HAS, saisie=vrai_faux("V Questions normalisant l’oubli | Questions culpabilisant l’oubli", "V Permet d’exprimer ses oublis | Empêche d’exprimer ses oublis", "F Le jugement renforce l’alliance | Le jugement rompt l’alliance")))
C(Carte("etpo-k3-com1", "324-13", "prises-en-charge", "Évaluer l’observance : communication", "multiple", 2,
    "Évaluer l’observance : techniques adaptées ?",
    ["Questions ouvertes", "Reformulation", "Données de délivrance en pharmacie"],
    ["Traitement", "Entretien"],
    "Communication",
    "Techniques : questions ouvertes (« comment prenez-vous votre traitement ? »), normaliser (« beaucoup de patients oublient parfois »), écoute active, reformulation, entretien motivationnel ; éviter les questions fermées ; compléter par les données de délivrance en pharmacie et des dosages plasmatiques si besoin.",
    HAS, saisie=multiple("+Questions ouvertes", "+Reformulation", "+Données de délivrance en pharmacie", "Question fermée « vous le prenez bien ? »", "Reproche culpabilisant")))
C(Carte("etpo-k3-epi1", "324-07", "seuils", "Non-observance : épidémiologie", "truefalse", 2,
    "Non-observance : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Traitement", "Chronique"],
    "Épidémiologie",
    "Environ 50 % seulement des patients atteints de maladie chronique suivent correctement leur traitement dans les pays développés (OMS) ; conséquences : échecs thérapeutiques, une part notable des hospitalisations des sujets âgés, coût élevé pour l’assurance maladie, risque de prescriptions inutiles par fausse impression de résistance ; facteurs liés au patient, au traitement, à la relation soignant-soigné.",
    OMS, saisie=vrai_faux("V Environ 50 % d’observance | Environ 95 % d’observance", "V Fausse impression de résistance | Résistance réelle prouvée", "F Coût négligeable | Coût élevé pour l’assurance maladie")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("etpo-n3-aut1", "324-19", "medicaments", "Automédication : risques", "multiple", 2,
    "Automédication : risques principaux ?",
    ["Surdosage en paracétamol par cumul", "AINS au troisième trimestre", "Masquage d’une maladie grave", "Interactions médicamenteuses"],
    ["Pharmacie", "Patient"],
    "Risques",
    "Risques de l’automédication : surdosage par association de spécialités contenant la même molécule (paracétamol), interactions, contre-indications méconnues (AINS et insuffisance rénale, ulcère, grossesse dès 24 SA), masquage d’une maladie grave par un antalgique, retard diagnostique ; populations à risque : femme enceinte, enfant, sujet âgé, insuffisant rénal ou hépatique.",
    HAS, saisie=multiple("+Surdosage en paracétamol par cumul", "+AINS au troisième trimestre", "+Masquage d’une maladie grave", "+Interactions médicamenteuses", "Meilleure observance du traitement de fond", "Baisse des interactions")))
C(Carte("etpo-n3-obs1", "324-10", "prises-en-charge", "Observance : facteurs d’amélioration", "multiple", 2,
    "Observance médicamenteuse : mesures qui l’améliorent ?",
    ["Limiter le nombre de prises", "Décision partagée", "Pilulier", "Gérer les effets indésirables"],
    ["Traitement", "Adhésion"],
    "Améliorer",
    "Améliorer l’observance : décision partagée, éducation thérapeutique, simplifier le schéma (limiter le nombre de médicaments et de prises, associations fixes, formes à libération prolongée), aides pratiques (pilulier, rappels), gestion des effets indésirables, suivi régulier, aborder le coût et les croyances.",
    HAS, saisie=multiple("+Limiter le nombre de prises", "+Décision partagée", "+Pilulier", "+Gérer les effets indésirables", "Multiplier les médicaments à prise unique", "Schéma à quatre prises quotidiennes")))
C(Carte("etpo-n3-com1", "324-13", "prises-en-charge", "Évaluer l’observance : communication", "multiple", 2,
    "Évaluer l’observance : techniques de communication adaptées ?",
    ["Questions ouvertes", "Normaliser l’oubli", "Écoute active", "Entretien motivationnel"],
    ["Dialogue", "Patient"],
    "Communication",
    "Éviter les questions fermées et culpabilisantes ; poser des questions ouvertes (« comment prenez-vous votre traitement ? »), normaliser l’oubli (« beaucoup de patients oublient parfois leur traitement, est-ce votre cas ? »), écoute active, reformulation, entretien motivationnel ; compléter par questionnaires, décompte des comprimés, dosages plasmatiques si besoin.",
    HAS, saisie=multiple("+Questions ouvertes", "+Normaliser l’oubli", "+Écoute active", "+Entretien motivationnel", "Question fermée de contrôle", "Reproche systématique")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("etpo-u3-eva1", "324-03", "prises-en-charge", "ETP : évaluation", "unique", 2,
    "Programme d’éducation thérapeutique : objet de l’évaluation individuelle ?",
    ["Compétences acquises par le patient"],
    ["Éducation", "Suivi"],
    "Bilan",
    "Évaluation de l’éducation thérapeutique : évaluation individuelle des compétences acquises par le patient (autosoins, adaptation), de son vécu et de l’atteinte des objectifs partagés ; évaluation du programme (autoévaluation annuelle, évaluation quadriennale), programmes déclarés à l’ARS.",
    HAS, saisie=unique("+Compétences acquises par le patient", "Nombre de séances suivies seulement", "Satisfaction du soignant", "Coût du programme")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-324-01", "324-10", "sante-publique", "Observance", "unique", 7,
    "Quel outil compte les prises à la semaine pour aider l’observance ?",
    ["Pilulier"],
    ["Préparé à l’avance", "Infirmier possible"],
    "Santé publique",
    "Associations fixes aussi.",
    ("HAS · Éducation thérapeutique du patient, définition, finalités et organisation (2007)", "https://www.has-sante.fr"), saisie=unique("+Pilulier", "Agenda du sommeil", "Spiromètre", "Podomètre")))
C(Carte("v70-324-02", "324-16", "medicaments", "Automédication", "unique", 7,
    "Vasoconstricteur nasal oral contre le rhume : quel accident redouté ?",
    ["AVC"],
    ["Pseudoéphédrine", "Désormais sur ordonnance"],
    "Traitement",
    "Aussi infarctus, convulsions.",
    ("Collège national de pharmacologie médicale · Référentiel, item 324 Éducation thérapeutique, observance et automédication", "https://pharmacomedicale.org"), saisie=unique("+AVC", "Agranulocytose", "Tendinopathie", "Cirrhose")))
C(Carte("v70-324-03", "324-19", "medicaments", "Automédication", "unique", 7,
    "Quel comprimé du rhume, sur ordonnance depuis fin 2024, expose à l’AVC ?",
    ["Pseudoéphédrine"],
    ["Vasoconstricteur", "Contre-indiqué avec l’HTA"],
    "Traitement",
    "Sur ordonnance depuis fin 2024.",
    ("HAS · Éducation thérapeutique du patient, définition, finalités et organisation (2007)", "https://www.has-sante.fr"), saisie=unique("+Pseudoéphédrine", "Paracétamol", "Sérum physiologique", "Vitamine C")))
C(Carte("v70-324-04", "324-19", "medicaments", "Automédication", "unique", 7,
    "Automédication par paracétamol : quelle dose maximale par jour sans avis ?",
    ["3 g"],
    ["Six heures ou quatre au minimum entre les prises", "Adulte de plus de 50 kg"],
    "Quantité",
    "4 g sur avis médical.",
    ("HAS · Éducation thérapeutique du patient, définition, finalités et organisation (2007)", "https://www.has-sante.fr"), saisie=unique("+3 g", "1 g", "6 g", "10 g")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-324-05", "324-07", "sante-publique", "Observance", "unique", 7,
    "Quel seuil de prise définit habituellement une bonne observance ?",
    ["≥ 80 %"],
    ["VIH : plus exigeant", "Mesurée par la délivrance"],
    "Repère",
    "MPR en anglais.",
    ("OMS · Adherence to long-term therapies: evidence for action (2003)", "https://www.who.int"), saisie=unique("+≥ 80 %", "≥ 20 %", "≥ 10 %", "100 % exigés")))
C(Carte("v71-324-01", "324-19", "medicaments", "Un nez trop vite débouché", "unique", 6,
    "Nez bouché, comprimé vasoconstricteur : quelle molécule expose à l’AVC ?",
    ["La pseudoéphédrine"],
    ["Vasoconstricteur", "Contre-indiqué si HTA sévère"],
    "Médicament",
    "Un syndrome de vasoconstriction cérébrale réversible est aussi décrit.",
    ("HAS · Éducation thérapeutique du patient, définition, finalités et organisation (2007)", "https://www.has-sante.fr"), saisie=unique("+La pseudoéphédrine", "La carbocistéine", "Le sérum physiologique", "La vitamine C")))
C(Carte("v71-324-02", "324-19", "medicaments", "Trois boîtes ouvertes", "unique", 6,
    "Paracétamol en automédication : quel danger des spécialités contre le rhume associées ?",
    ["Un surdosage involontaire"],
    ["Même molécule, noms différents", "3 g par jour au plus"],
    "Danger",
    "Le foie paie l’addition, surtout en cas d’alcool ou de jeûne.",
    ("HAS · Éducation thérapeutique du patient, définition, finalités et organisation (2007)", "https://www.has-sante.fr"), saisie=unique("+Un surdosage involontaire", "Une allergie croisée", "Une dépendance", "Une hyperkaliémie")))
