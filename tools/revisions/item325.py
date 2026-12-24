"""Item 325 · Risques liés aux médicaments et aux biomatériaux, iatrogénie, erreur médicamenteuse."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

PHARMA = ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org")
CSP = ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr")
ANSM = ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr")
HASI = ("HAS · Outils de sécurisation et d’auto-évaluation de l’administration des médicaments ; prévention de la iatrogénie chez le sujet âgé", "https://www.has-sante.fr")
ONIAM = ("ONIAM · Indemnisation des accidents médicaux", "https://www.oniam.fr")

LOT = Lot(items=[325], theme={325: "prevention"}, icone={325: "drug"}, etiquette={325: "Iatrogénie médicamenteuse"})
C = LOT.cartes.append

C(Carte("iatr-eim", "325-01", "medicaments", "Définition de l’effet indésirable", "truefalse", 1,
    "Effet indésirable médicamenteux : vrai ou faux ?",
    ["Réaction nocive et non voulue, usage conforme ou non (mésusage, erreur, surdosage)"],
    ["Directive européenne 2010", "Grave, inattendu"],
    "Définition",
    "Effet indésirable : réaction nocive et non voulue suspectée d’être due à un médicament, survenant dans les conditions d’utilisation conformes à l’AMM ou non conformes (mésusage, surdosage, erreur médicamenteuse, abus, exposition professionnelle). Grave : décès, mise en jeu du pronostic vital, hospitalisation ou prolongation, incapacité ou handicap, anomalie congénitale. Inattendu : non mentionné dans le résumé des caractéristiques du produit.",
    CSP, saisie=vrai_faux("V Il inclut les effets survenant lors d’un mésusage | Il exclut les effets survenant lors d’un mésusage", "V Une hospitalisation le rend grave | Une hospitalisation ne le rend pas grave", "F Il doit être certain pour être déclaré | Une simple suspicion suffit pour le déclarer", "V Inattendu signifie absent du RCP | Inattendu signifie déjà décrit dans le RCP")))
C(Carte("iatr-grave", "325-01", "medicaments", "Effet indésirable grave", "multi", 1,
    "Critères de gravité d’un effet indésirable ?",
    ["Décès, pronostic vital, hospitalisation, incapacité, anomalie congénitale"],
    ["Définition réglementaire", "Déclaration"],
    "Grave",
    "Un effet indésirable est grave s’il est létal, met en jeu le pronostic vital, entraîne une hospitalisation ou sa prolongation, une invalidité ou une incapacité importante ou durable, une anomalie ou malformation congénitale, ou est jugé médicalement significatif.",
    CSP, saisie=multiple("+Décès", "+Mise en jeu du pronostic vital", "+Hospitalisation ou prolongation", "+Anomalie congénitale", "Effet non décrit dans le RCP", "Effet ayant motivé une consultation simple")))
C(Carte("iatr-enjeux", "325-02", "sante-publique", "Enjeux de la iatrogénie", "truefalse", 2,
    "Enjeux du risque iatrogène : vrai ou faux ?",
    ["Cause fréquente d’hospitalisation, surtout chez le sujet âgé, souvent évitable"],
    ["Sujet âgé", "Évitabilité"],
    "Enjeux",
    "Les effets indésirables médicamenteux sont responsables d’environ 3 à 5 % des hospitalisations, et de plus de 10 % après 65 ans ; une part importante (environ la moitié) est évitable. Ils occasionnent des milliers de décès par an. Les dispositifs médicaux implantables (biomatériaux) ont aussi causé des crises sanitaires (prothèses mammaires PIP, implants de hanche métal-métal).",
    PHARMA, saisie=vrai_faux("V Les effets indésirables causent une part notable des hospitalisations | Les effets indésirables causent une part négligeable des hospitalisations", "V Le sujet âgé est le plus exposé | L’enfant est le plus exposé", "F Les effets indésirables sont le plus souvent inévitables | Une part importante est évitable", "V Les dispositifs implantables ont causé des crises sanitaires | Les dispositifs implantables n’ont pas causé de crise sanitaire")))
C(Carte("iatr-pmi", "325-03", "medicaments", "Prescription médicamenteuse inappropriée", "match", 2,
    "Associe chaque type de prescription inappropriée à sa définition.",
    ["Excès : sans indication ; insuffisance : traitement utile omis ; mauvaise utilisation : rapport bénéfice/risque défavorable"],
    ["Liste de Laroche", "STOPP/START"],
    "PMI",
    "Prescription médicamenteuse inappropriée : excès de traitement (overuse, médicament sans indication ou de service médical rendu insuffisant), insuffisance de traitement (underuse, médicament utile non prescrit, par exemple statine après infarctus), mauvaise utilisation (misuse, rapport bénéfice/risque défavorable, mauvaise dose, durée ou association). Outils : liste de Laroche, critères STOPP/START.",
    HASI, saisie=appariement(("Excès de traitement", "Médicament sans indication"), ("Insuffisance de traitement", "Médicament utile non prescrit"), ("Mauvaise utilisation", "Rapport bénéfice/risque défavorable"))))
C(Carte("iatr-circuit", "325-04", "prises-en-charge", "Circuit du médicament", "order", 1,
    "Classe les étapes du circuit du médicament à l’hôpital.",
    ["Prescription, analyse et dispensation, administration, surveillance"],
    ["Pharmacien", "Infirmier"],
    "Circuit",
    "Le circuit du médicament comprend la prescription (médecin), l’analyse pharmaceutique et la dispensation (pharmacien), la préparation et l’administration (infirmier), puis la surveillance des effets et l’information du patient. Chaque interface est source d’erreurs ; l’informatisation, l’analyse pharmaceutique et la conciliation médicamenteuse les préviennent.",
    HASI, saisie=ordre("Prescription", "Analyse pharmaceutique", "Dispensation", "Administration", "Surveillance du patient")))
C(Carte("iatr-prevention-circuit", "325-04", "prises-en-charge", "Sécurisation du circuit", "multi", 2,
    "Mesures de prévention des dysfonctionnements du circuit du médicament ?",
    ["Prescription informatisée, analyse pharmaceutique, conciliation, règle des 5 B"],
    ["Contrôle croisé", "Médicaments à haut risque"],
    "Prévention",
    "Prévention : prescription informatisée avec aide à la décision, analyse pharmaceutique, conciliation médicamenteuse à l’entrée et à la sortie, dispensation nominative, double vérification des médicaments à haut risque (insuline, anticoagulants, potassium, chimiothérapies), règle des 5 B à l’administration (bon patient, bon médicament, bonne dose, bonne voie, bon moment), identitovigilance, culture de déclaration.",
    HASI, saisie=multiple("+Prescription informatisée", "+Conciliation médicamenteuse", "+Règle des 5 B", "+Double vérification des médicaments à haut risque", "Prescription orale non tracée", "Retranscription manuscrite par l’infirmier")))
C(Carte("iatr-mecanismes", "325-05", "mecanismes", "Mécanismes des effets indésirables", "sort", 2,
    "Effet indésirable pharmacologique ou immunoallergique ?",
    ["Pharmacologique : dose-dépendant, prévisible ; immunoallergique : imprévisible, sensibilisation"],
    ["Type A", "Type B"],
    "Mécanisme",
    "Effets de type A (pharmacologiques) : prolongement de l’effet attendu ou effet secondaire connu, dose-dépendants, prévisibles, fréquents (hémorragie sous anticoagulant, hypoglycémie sous insuline). Effets de type B : imprévisibles, non dose-dépendants, immunoallergiques ou idiosyncrasiques (anaphylaxie, toxidermie grave, agranulocytose). Les interactions pharmacocinétiques (inhibition ou induction enzymatique) majorent ou réduisent les concentrations.",
    PHARMA, saisie=tri("Pharmacologique", "Immunoallergique", a=["Hémorragie sous anticoagulant", "Hypoglycémie sous insuline", "Bradycardie sous bêtabloquant"], b=["Choc anaphylactique à l’amoxicilline", "Syndrome de Stevens-Johnson", "Agranulocytose au métamizole"])))
C(Carte("iatr-interactions", "325-05", "mecanismes", "Interactions pharmacocinétiques", "match", 3,
    "Associe chaque association à son mécanisme d’interaction.",
    ["Clarithromycine + statine : inhibition ; rifampicine + contraceptif : induction"],
    ["Cytochrome P450", "Marge thérapeutique étroite"],
    "Interaction",
    "Inhibiteurs enzymatiques (clarithromycine, azolés, ritonavir, jus de pamplemousse) : augmentation des concentrations du médicament associé et toxicité (rhabdomyolyse sous statine). Inducteurs (rifampicine, carbamazépine, millepertuis) : diminution des concentrations et inefficacité (échec de contraception). Les médicaments à marge thérapeutique étroite (AVK, digoxine, lithium, antiépileptiques) sont les plus exposés.",
    PHARMA, saisie=appariement(("Clarithromycine et simvastatine", "Inhibition enzymatique"), ("Rifampicine et contraceptif oral", "Induction enzymatique"), ("AINS et lithium", "Baisse de l’élimination rénale"))))
C(Carte("iatr-epid", "325-06", "sante-publique", "Épidémiologie de la iatrogénie", "multi", 2,
    "Médicaments les plus souvent en cause dans les hospitalisations iatrogènes ?",
    ["Anticoagulants, antiagrégants, psychotropes, diurétiques, antidiabétiques, AINS"],
    ["Évitabilité", "Sujet âgé"],
    "Classes",
    "Les classes les plus impliquées dans les effets indésirables graves et évitables sont les anticoagulants (première cause d’hospitalisation iatrogène), les antiagrégants, les psychotropes (benzodiazépines, neuroleptiques), les diurétiques et antihypertenseurs, les antidiabétiques (insuline, sulfamides), les AINS et les opioïdes.",
    PHARMA, saisie=multiple("+Anticoagulants", "+Psychotropes", "+Diurétiques", "+Insuline et sulfamides", "+AINS", "Vitamines", "Probiotiques")))
C(Carte("iatr-age", "325-07", "medicaments", "Iatrogénie du sujet âgé", "multi", 1,
    "Facteurs favorisant les effets indésirables chez le sujet âgé ?",
    ["Polymédication, baisse de la fonction rénale, comorbidités, automédication"],
    ["Présentation atypique", "Chute, confusion"],
    "Sujet âgé",
    "Chez le sujet âgé : polymédication (risque croissant avec le nombre de médicaments), baisse de la filtration glomérulaire, modification du volume de distribution (plus de graisse, moins d’eau), hypoalbuminémie, sensibilité accrue (cerveau, barorécepteurs), comorbidités, troubles cognitifs et erreurs de prise, automédication. Les effets indésirables se présentent souvent de façon atypique : chute, confusion, perte d’autonomie, déshydratation.",
    HASI, saisie=multiple("+Polymédication", "+Baisse de la filtration glomérulaire", "+Troubles cognitifs", "+Automédication", "Augmentation de l’eau corporelle totale", "Hyperalbuminémie")))
C(Carte("iatr-age-presentation", "325-07", "medicaments", "Présentation chez le sujet âgé", "single", 2,
    "Sujet âgé, confusion récente : première hypothèse à vérifier ?",
    ["Cause médicamenteuse"],
    ["Ordonnance", "Anticholinergiques"],
    "Atypique",
    "Chez le sujet âgé, toute modification récente de l’état (confusion, chute, malaise, perte d’autonomie) doit faire évoquer un effet indésirable : revue de l’ordonnance et de l’automédication (anticholinergiques, benzodiazépines, opioïdes, diurétiques avec hyponatrémie, antihypertenseurs avec hypotension orthostatique).",
    HASI, saisie=unique("+Cause médicamenteuse", "Maladie d’Alzheimer d’emblée", "Tumeur cérébrale", "Trouble psychiatrique primaire")))
C(Carte("iatr-pv", "325-08", "sante-publique", "Pharmacovigilance", "truefalse", 1,
    "Pharmacovigilance : vrai ou faux ?",
    ["Surveillance des effets indésirables après AMM, CRPV, ANSM, EMA"],
    ["Après commercialisation", "Réseau"],
    "Pharmacovigilance",
    "La pharmacovigilance surveille, évalue et prévient le risque d’effets indésirables des médicaments après leur mise sur le marché, quand des effets rares, retardés ou liés à des populations exclues des essais apparaissent. Organisation : 30 centres régionaux de pharmacovigilance (CRPV), ANSM au niveau national, Agence européenne du médicament (base EudraVigilance). Mesures possibles : modification du RCP, restrictions, retrait.",
    PHARMA, saisie=vrai_faux("V Elle s’exerce après la mise sur le marché | Elle s’arrête à la mise sur le marché", "V Les CRPV recueillent les déclarations | Les CRPV ne recueillent pas les déclarations", "F Elle ne concerne que les médicaments en essai clinique | Elle concerne les médicaments commercialisés", "V Elle peut aboutir au retrait d’un médicament | Elle ne peut pas aboutir au retrait d’un médicament")))
C(Carte("iatr-imputabilite", "325-09", "methodologie", "Imputabilité", "match", 3,
    "Associe chaque critère d’imputabilité à sa définition.",
    ["Délai compatible ; régression à l’arrêt ; réapparition à la réintroduction ; autres causes éliminées"],
    ["Méthode française", "Chronologie et sémiologie"],
    "Imputabilité",
    "L’imputabilité évalue, pour un cas, la probabilité qu’un médicament soit responsable. Méthode française : critères chronologiques (délai de survenue compatible, évolution à l’arrêt, réapparition en cas de réintroduction volontaire ou non) et sémiologiques (signes évocateurs, facteurs favorisants, élimination des autres causes, examen spécifique comme un dosage), complétés d’un score bibliographique.",
    PHARMA, saisie=appariement(("Délai de survenue", "Critère chronologique"), ("Régression à l’arrêt", "Critère chronologique d’évolution"), ("Élimination des autres causes", "Critère sémiologique"), ("Effet déjà publié", "Critère bibliographique"))))
C(Carte("iatr-declaration", "325-10", "prises-en-charge", "Déclaration d’un effet indésirable", "multi", 1,
    "Déclaration d’un effet indésirable médicamenteux : quelles règles ?",
    ["Obligatoire pour tout professionnel de santé, au CRPV ou sur le portail, patient aussi"],
    ["Imputabilité non requise", "Sans délai"],
    "Déclaration",
    "Tout médecin, chirurgien-dentiste, sage-femme ou pharmacien doit déclarer sans délai tout effet indésirable suspect, grave ou non, attendu ou non, au CRPV ou sur le portail de signalement des événements sanitaires ; les autres professionnels de santé et les patients ou associations peuvent aussi déclarer. La simple suspicion suffit.",
    ANSM, saisie=multiple("+Obligatoire pour le médecin", "+Possible par le patient", "+Au CRPV ou sur le portail de signalement", "+Une suspicion suffit", "Seulement si l’effet est grave", "Seulement après confirmation de l’imputabilité")))
C(Carte("iatr-addicto", "325-11", "sante-publique", "Addictovigilance", "truefalse", 2,
    "Addictovigilance : vrai ou faux ?",
    ["Surveillance des abus, dépendances, usages détournés de substances psychoactives, CEIP-A"],
    ["Médicaments et drogues", "Sauf alcool et tabac"],
    "Addictovigilance",
    "L’addictovigilance surveille et évalue les cas d’abus, de pharmacodépendance et d’usage détourné des substances psychoactives, médicamenteuses ou non (plantes, nouveaux produits de synthèse), à l’exclusion de l’alcool et du tabac. Elle s’appuie sur les centres d’évaluation et d’information sur la pharmacodépendance-addictovigilance (CEIP-A) et l’ANSM, avec des outils comme OSIAP (ordonnances suspectes) et DRAMES (décès). Elle peut conduire à classer un produit comme stupéfiant ou à restreindre sa prescription.",
    CSP, saisie=vrai_faux("V Elle concerne aussi les substances non médicamenteuses | Elle se limite aux médicaments", "F Elle surveille l’alcool et le tabac | L’alcool et le tabac sont hors de son champ", "V Elle s’appuie sur les CEIP-A | Elle s’appuie sur les CRPV seulement", "V Elle repère les ordonnances falsifiées | Elle ignore les ordonnances falsifiées")))
C(Carte("iatr-addicto-decl", "325-12", "prises-en-charge", "Déclarer un abus", "single", 2,
    "Usage détourné de prégabaline chez un patient : à qui le déclarer ?",
    ["Au CEIP-A"],
    ["Addictovigilance", "Obligation"],
    "Déclaration",
    "Les cas d’abus, de dépendance ou d’usage détourné liés à une substance psychoactive sont déclarés au centre d’évaluation et d’information sur la pharmacodépendance-addictovigilance (CEIP-A) de la région, ou sur le portail de signalement. La déclaration est obligatoire pour les médecins, pharmaciens et autres professionnels de santé qui en ont connaissance.",
    CSP, saisie=unique("+Au CEIP-A", "Au procureur de la République", "À l’ONIAM", "À l’Ordre des médecins")))
C(Carte("iatr-materio", "325-13", "sante-publique", "Matériovigilance", "match", 2,
    "Associe chaque vigilance à son objet.",
    ["Pharmacovigilance : médicaments ; matériovigilance : dispositifs médicaux ; hémovigilance : produits sanguins"],
    ["Vigilances sanitaires", "ANSM"],
    "Vigilance",
    "Pharmacovigilance : effets indésirables des médicaments. Matériovigilance : incidents ou risques d’incidents liés aux dispositifs médicaux (prothèses, pompes, implants, stimulateurs) après leur mise sur le marché. Hémovigilance : produits sanguins labiles. Addictovigilance : abus et dépendances. Réactovigilance : dispositifs de diagnostic in vitro. Toutes sont coordonnées par l’ANSM (l’hémovigilance avec l’EFS).",
    ANSM, saisie=appariement(("Pharmacovigilance", "Médicaments"), ("Matériovigilance", "Dispositifs médicaux"), ("Hémovigilance", "Produits sanguins labiles"), ("Réactovigilance", "Dispositifs de diagnostic in vitro"))))
C(Carte("iatr-biomat", "325-14", "prises-en-charge", "Déclarer un incident de dispositif", "multi", 2,
    "Rupture d’une prothèse mammaire : modalités de déclaration ?",
    ["Matériovigilance : ANSM, via le correspondant local en établissement, obligatoire si grave"],
    ["Biomatériau", "Registre"],
    "Déclaration",
    "Tout incident ou risque d’incident grave (décès ou dégradation grave de l’état de santé) mettant en cause un dispositif médical, dont les biomatériaux implantés, doit être déclaré sans délai à l’ANSM ; en établissement, la déclaration passe par le correspondant local de matériovigilance. Les patients peuvent déclarer sur le portail. La traçabilité des implants permet de rappeler les patients concernés.",
    ANSM, saisie=multiple("+Déclaration à l’ANSM", "+Correspondant local de matériovigilance", "+Obligatoire si incident grave", "+Traçabilité de l’implant", "Déclaration au CRPV", "Pas de déclaration si le patient va bien")))
C(Carte("iatr-erreur-def", "325-16", "prises-en-charge", "Définition de l’erreur médicamenteuse", "match", 2,
    "Associe chaque erreur médicamenteuse à sa catégorie.",
    ["Avérée : atteint le patient ; potentielle : interceptée ; latente : risque identifié"],
    ["Omission ou commission", "Signalement"],
    "Erreur",
    "Erreur médicamenteuse : écart non intentionnel par rapport à ce qui aurait dû être fait au cours de la prise en charge médicamenteuse, par omission ou commission. Avérée : elle atteint le patient (avec ou sans effet). Potentielle : interceptée avant d’atteindre le patient. Latente (risque d’erreur) : situation à risque identifiée (conditionnements similaires). Elle est signalée en interne (fiche d’événement indésirable) et à l’ANSM ou au CRPV quand elle est à l’origine d’un effet indésirable ou d’un risque.",
    ANSM, saisie=appariement(("Dose de morphine dix fois trop forte administrée", "Erreur avérée"), ("Erreur de prescription bloquée par le pharmacien", "Erreur potentielle"), ("Deux ampoules d’aspect identique", "Risque d’erreur latent"))))
C(Carte("iatr-signalement", "325-16", "prises-en-charge", "Signalement d’une erreur", "multi", 2,
    "Après une erreur médicamenteuse grave à l’hôpital : démarches ?",
    ["Prise en charge, information du patient, fiche d’événement, déclaration, analyse (RMM, CREX)"],
    ["Culture positive de l’erreur", "EIGS"],
    "Signalement",
    "Prise en charge immédiate du patient et information du patient et de ses proches, fiche d’événement indésirable interne, déclaration à l’ANSM ou au CRPV si effet indésirable, et à l’ARS s’il s’agit d’un événement indésirable grave associé aux soins (EIGS). Analyse systémique des causes (revue de morbi-mortalité, comité de retour d’expérience, méthode ALARM) pour corriger l’organisation, sans recherche de coupable.",
    HASI, saisie=multiple("+Information du patient", "+Fiche d’événement indésirable", "+Déclaration à l’ARS si événement grave associé aux soins", "+Analyse en revue de morbi-mortalité", "Dissimulation pour éviter un contentieux", "Sanction immédiate de l’infirmier")))
C(Carte("iatr-erreur-mecanismes", "325-15", "prises-en-charge", "Mécanismes des erreurs", "match", 2,
    "Associe chaque erreur médicamenteuse à son mécanisme.",
    ["Confusion de noms : sound-alike ; virgule mal placée : erreur de dose ; oubli à l’entrée : défaut de conciliation"],
    ["Facteurs humains", "Organisation"],
    "Mécanisme",
    "Les erreurs résultent de facteurs humains (fatigue, interruptions de tâche) et organisationnels : confusion entre noms ou conditionnements proches, erreur de dose (virgule, unités, mg et mL, débit), erreur de voie d’administration (injection intrathécale de vincristine), erreur de patient (identitovigilance), omission d’un traitement à l’admission faute de conciliation. Conséquences : effets indésirables graves, décès, perte de confiance, coûts.",
    HASI, saisie=appariement(("Hydroxyzine délivrée au lieu d’hydralazine", "Noms à consonance proche"), ("Insuline 10 UI lue 100 UI", "Erreur de dose"), ("Anticoagulant habituel omis à l’admission", "Défaut de conciliation"), ("Médicament donné au voisin de chambre", "Erreur d’identité du patient"))))
C(Carte("iatr-erreur-prevenir", "325-17", "prises-en-charge", "Prévention des erreurs", "truefalse", 1,
    "Prévention des erreurs médicamenteuses : vrai ou faux ?",
    ["Prescription informatisée, conciliation, étiquetage, pas d’interruption, double contrôle"],
    ["Règle des 5 B", "Médicaments à haut risque"],
    "Prévention",
    "Prévention : prescription informatisée complète et lisible (DCI, dose, unité, voie, durée), conciliation médicamenteuse, éviter les abréviations, étiquetage des seringues, double contrôle des médicaments à haut risque, limitation des interruptions de tâche lors de la préparation, vérification de l’identité du patient, éducation du patient. Les médicaments « never events » (chlorure de potassium injectable, méthotrexate oral quotidien par erreur) font l’objet de règles spécifiques.",
    HASI, saisie=vrai_faux("V La prescription doit préciser dose, unité et voie | La prescription peut omettre l’unité si la dose est usuelle", "V Les seringues préparées sont étiquetées | Les seringues préparées sont laissées sans étiquette", "F La prescription orale est préférable en urgence | La prescription écrite reste la règle, même en urgence", "V L’identité du patient est vérifiée avant l’administration | L’identité du patient est vérifiée après l’administration")))
C(Carte("iatr-contrefacon", "325-18", "medicaments", "Contrefaçon de médicament", "single", 2,
    "Définition d’un médicament falsifié ?",
    ["Fausse présentation de son identité, origine ou historique"],
    ["Internet", "Pharmacie autorisée"],
    "Falsification",
    "Un médicament falsifié présente une fausse identité (nom, composition, dosage), une fausse origine (fabricant, pays) ou un faux historique de distribution. Il peut ne contenir aucun principe actif, un mauvais dosage ou des substances toxiques. Il se diffuse surtout par des sites internet illégaux.",
    ANSM, saisie=unique("+Fausse identité ou origine", "Médicament générique", "Médicament sans AMM en essai clinique", "Médicament périmé")))
C(Carte("iatr-contrefacon-risques", "325-19", "medicaments", "Risques de la contrefaçon", "multi", 2,
    "Risques et prévention de la contrefaçon de médicaments ?",
    ["Inefficacité, toxicité ; achat uniquement en pharmacie ou site autorisé"],
    ["Site légal", "Ordre des pharmaciens"],
    "Contrefaçon",
    "Risques : inefficacité (absence ou sous-dosage de principe actif, résistances aux anti-infectieux), toxicité (impuretés, substances non déclarées), retard au diagnostic. Classes ciblées : traitements de la dysfonction érectile, amaigrissants, stéroïdes anabolisants, antipaludiques. Prévention : achat en pharmacie ou sur un site de pharmacie autorisé (liste de l’Ordre des pharmaciens, logo commun européen), sensibilisation des patients.",
    ANSM, saisie=multiple("+Absence de principe actif", "+Présence de substances toxiques", "+Achat seulement sur site autorisé", "+Logo commun européen", "Risque nul si l’emballage paraît identique", "Moins de risques à l’étranger")))
C(Carte("iatr-oniam", "325-20", "prises-en-charge", "Responsabilité sans faute et ONIAM", "truefalse", 2,
    "ONIAM et aléa thérapeutique : vrai ou faux ?",
    ["Indemnise l’accident médical non fautif grave au titre de la solidarité nationale"],
    ["Loi Kouchner 2002", "Seuil de gravité"],
    "ONIAM",
    "Depuis la loi du 4 mars 2002, l’Office national d’indemnisation des accidents médicaux (ONIAM) indemnise au titre de la solidarité nationale les accidents médicaux non fautifs (aléa thérapeutique), affections iatrogènes et infections nosocomiales graves, au-delà d’un seuil de gravité (déficit fonctionnel permanent de plus de 24 %, arrêt d’activité ou déficit temporaire d’au moins 6 mois, troubles particulièrement graves). En cas de faute, c’est l’assureur du responsable qui indemnise. L’ONIAM gère aussi des dispositifs spécifiques (vaccinations obligatoires, benfluorex, valproate, contaminations transfusionnelles).",
    ONIAM, saisie=vrai_faux("V Il indemnise l’aléa thérapeutique grave | Il indemnise les complications bénignes", "F Il indemnise les fautes à la place de l’assureur sans condition | Il n’indemnise pas les fautes à la place de l’assureur sans condition", "V Un seuil de gravité est exigé | Un seuil de gravité n’est pas exigé", "V Il indemnise les victimes du valproate | Il exclut les victimes du valproate")))
C(Carte("iatr-oniam-saisine", "325-21", "prises-en-charge", "Saisine de l’ONIAM", "order", 3,
    "Classe les étapes d’une demande d’indemnisation d’un accident médical.",
    ["Saisine de la CCI, expertise, avis, offre de l’ONIAM ou de l’assureur"],
    ["Gratuit, sans avocat", "Délai de 10 ans"],
    "Saisine",
    "La victime ou ses ayants droit saisissent la commission de conciliation et d’indemnisation (CCI) par un formulaire, gratuitement et sans avocat obligatoire, dans les 10 ans suivant la consolidation. La CCI fait réaliser une expertise, rend un avis (faute ou aléa, gravité), puis l’ONIAM (aléa) ou l’assureur (faute) fait une offre d’indemnisation ; la victime peut l’accepter ou saisir la justice.",
    ONIAM, saisie=ordre("Saisine de la CCI", "Expertise médicale", "Avis de la CCI", "Offre d’indemnisation")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "iatr-eim": "edn-325-01-v58",
    "iatr-enjeux": "lot-325-02",
    "iatr-pmi": "lot-325-03",
    "iatr-circuit": "lot-325-04",
    "iatr-mecanismes": "lot-325-05",
    "iatr-epid": "lot-325-06",
    "iatr-age": "lot-325-07",
    "iatr-pv": "lot-325-08",
    "iatr-imputabilite": "lot-325-09",
    "iatr-declaration": "lot-325-10",
    "iatr-addicto": "lot-325-11",
    "iatr-addicto-decl": "lot-325-12",
    "iatr-materio": "lot-325-13",
    "iatr-biomat": "lot-325-14",
    "iatr-erreur-mecanismes": "lot-325-15",
    "iatr-erreur-def": "lot-325-16",
    "iatr-erreur-prevenir": "lot-325-17",
    "iatr-contrefacon": "lot-325-18",
    "iatr-contrefacon-risques": "lot-325-19",
    "iatr-oniam": "lot-325-20",
    "iatr-oniam-saisine": "lot-325-21"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("iatr-v-err-type", "325-15", "sante-publique", "Mécanismes des erreurs médicamenteuses", "single", 5,
    "Une infirmière administre le traitement du voisin de chambre : type d’erreur ?",
    ["Erreur de patient"],
    ["Identité", "Administration", "Circuit"],
    "Bracelet",
    "Erreurs médicamenteuses selon le type : erreur de patient, de médicament, de dose, de voie, de moment, d’omission. Prévention de l’erreur de patient : vérification de l’identité (bracelet, question ouverte) à chaque administration. Toute erreur se déclare (événement indésirable) et s’analyse en équipe (REMED, CREX).",
    PHARMA, saisie=unique("+Erreur de patient", "Erreur de dose prescrite", "Erreur de voie d’administration", "Erreur de moment de prise")))
C(Carte("iatr-v-err-prev", "325-17", "prises-en-charge", "Prévention des erreurs sur le circuit", "single", 6,
    "Quelle démarche compare les traitements d’avant et d’après l’admission ?",
    ["Conciliation médicamenteuse"],
    ["Entrée", "Pharmacien", "Liste"],
    "Bilan comparatif",
    "La conciliation médicamenteuse compare la liste des traitements habituels du patient (entretien, ordonnances, pharmacie d’officine) aux prescriptions d’admission ou de sortie, pour détecter et corriger les divergences non intentionnelles. Autres barrières : prescription informatisée, double vérification, règle des 5 B.",
    HASI, saisie=unique("+Conciliation médicamenteuse", "Pharmacovigilance déclarative", "Analyse des causes en CREX", "Revue de morbi-mortalité")))
C(Carte("iatr-w-err", "325-15", "maladies", "Erreur médicamenteuse", "single", 6,
    "Erreur médicamenteuse : définition ?",
    ["Écart non intentionnel évitable"],
    ["Prévention", "Circuit", "Omission"],
    "Notion clé",
    "Erreur médicamenteuse : omission ou réalisation non intentionnelle d’un acte relatif au médicament (prescription, dispensation, administration, suivi) pouvant entraîner un risque ou un effet indésirable ; par définition évitable. Elle peut être avérée, potentielle ou latente.",
    ANSM, saisie=unique("+Écart non intentionnel évitable", "Effet indésirable inévitable", "Mésusage volontaire", "Allergie imprévisible au premier contact")))
C(Carte("iatr-w-circ", "325-17", "prises-en-charge", "Circuit du médicament", "single", 6,
    "Prévention des erreurs à l’administration : règle des « 5 B » ?",
    ["Patient, médicament, dose, voie, moment"],
    ["Vérification", "Administration", "Infirmier"],
    "Règle pratique",
    "Règle des 5 B : bon patient, bon médicament, bonne dose, bonne voie, bon moment. Autres mesures : prescription informatisée, conciliation médicamenteuse, double vérification des médicaments à haut risque, déclaration et analyse des erreurs (REMED, CREX).",
    HASI, saisie=unique("+Patient, médicament, dose, voie, moment", "Bilan, bonus, budget, base, bloc", "Bonne marque", "Bon prix, bon fournisseur, bon stock, bonne date, bon lot")))
C(Carte("iatr-w-enj", "325-02", "sante-publique", "Enjeux du risque iatrogène", "single", 6,
    "Part des hospitalisations dues à un effet indésirable médicamenteux ?",
    ["≈ 3 à 5 %"],
    ["Fréquence", "Sujet âgé", "Évitable"],
    "Ordre de grandeur",
    "Les effets indésirables médicamenteux causent ≈ 3 à 5 % des hospitalisations (plus chez le sujet âgé), dont une part importante est évitable. Classes en cause : anticoagulants, antiagrégants, diurétiques, psychotropes, hypoglycémiants, AINS.",
    PHARMA, saisie=unique("+≈ 3 à 5 %", "≈ 0,01 %", "≈ 50 %", "≈ 25 % des hospitalisations")))
C(Carte("iatr-w-pmi", "325-03", "medicaments", "Prescription inappropriée", "single", 6,
    "Prescription inappropriée chez le sujet âgé : exemple ?",
    ["Benzodiazépine à demi-vie longue"],
    ["Chutes", "Liste de Laroche", "Sédation"],
    "Médicament à éviter",
    "Prescription médicamenteuse inappropriée : rapport bénéfice/risque défavorable ou alternative plus sûre (listes de Laroche, critères STOPP/START) : benzodiazépines à demi-vie longue, anticholinergiques, AINS au long cours ; aussi sous-prescription (omission d’un traitement utile).",
    HASI, saisie=unique("+Benzodiazépine à demi-vie longue", "Paracétamol", "Vitamine D", "Statine en prévention secondaire après infarctus")))
C(Carte("iatr-w-pv", "325-08", "sante-publique", "Pharmacovigilance", "single", 6,
    "Pharmacovigilance : objectif principal ?",
    ["Détecter les effets indésirables"],
    ["Signal", "Population réelle", "Rare"],
    "Surveillance",
    "Pharmacovigilance : surveillance des effets indésirables des médicaments après leur mise sur le marché (effets rares, à long terme, populations non étudiées), évaluation et mesures (modification du RCP, restrictions, retrait). Organisation : CRPV, ANSM, EMA.",
    CSP, saisie=unique("+Détecter les effets indésirables", "Fixer le prix", "Évaluer l’efficacité initiale", "Contrôler la publicité pharmaceutique")))
C(Carte("iatr-w-decl", "325-10", "methodologie", "Déclaration d’un effet indésirable", "single", 6,
    "Déclaration d’un effet indésirable : condition sur la certitude du lien ?",
    ["Simple suspicion suffit"],
    ["Imputabilité", "Doute", "Signalement"],
    "Seuil de déclaration",
    "Tout professionnel de santé doit déclarer sans délai un effet indésirable suspecté (grave ou inattendu en priorité) au CRPV ou sur le portail de signalement ; la certitude n’est pas requise. Les patients peuvent aussi déclarer.",
    ANSM, saisie=unique("+Simple suspicion suffit", "Lien certain exigé", "Après rechallenge", "Après accord écrit du laboratoire fabricant")))
C(Carte("iatr-w-addv", "325-11", "sante-publique", "Addictovigilance", "single", 6,
    "Structure régionale d’addictovigilance ?",
    ["CEIP-A"],
    ["Pharmacodépendance", "Région", "Abus"],
    "Réseau",
    "Addictovigilance : surveillance des abus, dépendances et usages détournés des substances psychoactives (médicaments ou non) ; réseau des CEIP-A (centres d’évaluation et d’information sur la pharmacodépendance-addictovigilance), sous l’égide de l’ANSM ; outils OSIAP, OPPIDUM, DRAMES.",
    ANSM, saisie=unique("+CEIP-A", "CRPV", "CPP", "Agence régionale de santé")))
C(Carte("iatr-w-abus", "325-12", "methodologie", "Déclaration d’un abus", "single", 6,
    "Ordonnance falsifiée de tramadol présentée en pharmacie : déclaration à ?",
    ["CEIP-A"],
    ["Usage détourné", "Ordonnance suspecte", "OSIAP"],
    "Circuit de signalement",
    "Abus, dépendance, usage détourné (y compris ordonnances falsifiées) : déclaration obligatoire par les professionnels de santé au CEIP-A ou sur le portail de signalement des événements sanitaires indésirables.",
    ANSM, saisie=unique("+CEIP-A", "Ordre des pharmaciens", "Assurance maladie", "Commissariat de police du quartier")))
C(Carte("iatr-w-bio", "325-14", "methodologie", "Biomatériaux", "single", 6,
    "Incident lié à une prothèse mammaire : dispositif de vigilance ?",
    ["Matériovigilance"],
    ["Dispositif médical", "ANSM", "Correspondant"],
    "Vigilance",
    "Incidents liés aux dispositifs médicaux et biomatériaux : matériovigilance (déclaration à l’ANSM via le correspondant local de l’établissement ou le portail). Autres vigilances : hémovigilance, biovigilance, réactovigilance, cosmétovigilance.",
    ANSM, saisie=unique("+Matériovigilance", "Pharmacovigilance", "Hémovigilance", "Toxicovigilance des centres antipoison")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("iatr-j-err1", "325-15", "methodologie", "Conciliation", "single", 5,
    "Traitement habituel oublié à l’admission : outil de prévention ?",
    ["Conciliation médicamenteuse"],
    ["Admission", "Liste", "Transition"],
    "Prévention",
    "Erreur médicamenteuse : écart non intentionnel et évitable dans la réalisation d’un acte relatif au médicament (erreur de patient, de dose, de voie, de molécule, omission d’un traitement à l’admission faute de conciliation) ; elle se déclare, s’analyse (REMED, CREX) et peut engager la responsabilité.",
    HASI, saisie=unique("+Conciliation médicamenteuse", "Pharmacovigilance", "Essai thérapeutique", "Prescription en dénomination commune")))
C(Carte("iatr-j-err2", "325-15", "methodologie", "Erreur et effet indésirable", "truefalse", 5,
    "Erreur médicamenteuse : vrai ou faux ?",
    ["Évitable par définition"],
    ["Analyse", "Déclaration"],
    "Notion",
    "L’erreur médicamenteuse est évitable par définition ; elle peut ne pas entraîner de dommage ; elle se déclare et s’analyse collectivement sans recherche de coupable.",
    HASI, saisie=vrai_faux("V Une erreur peut rester sans conséquence | Une erreur entraîne un dommage par définition",
                           "V Elle est évitable par définition | Elle est inévitable par définition",
                           "F Son analyse vise un coupable | Son analyse vise les causes du système")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("iatr-g-age1", "325-07", "mecanismes", "EIM du sujet âgé : rein", "single", 5,
    "Sujet âgé : paramètre à estimer avant de doser un médicament éliminé par le rein ?",
    ["Clairance de la créatinine"],
    ["Adaptation", "Élimination"],
    "Posologie",
    "Chez le sujet âgé, la créatininémie sous-estime l’insuffisance rénale (masse musculaire faible) : estimer la fonction rénale (Cockcroft-Gault pour l’adaptation des doses) et adapter la posologie.",
    PHARMA, saisie=unique("+Clairance de la créatinine", "Albuminémie mesurée à jeun le matin", "Créatininémie brute", "Poids idéal théorique")))
C(Carte("iatr-g-bio1", "325-14", "methodologie", "Matériovigilance : déclarant", "single", 5,
    "Établissement de santé, incident grave sur dispositif médical : à qui le signaler ?",
    ["Correspondant local de matériovigilance"],
    ["Établissement", "Vigilance"],
    "Circuit",
    "En établissement, l’incident grave impliquant un dispositif médical est signalé au correspondant local de matériovigilance qui transmet à l’ANSM ; déclaration obligatoire et sans délai pour les incidents graves.",
    ANSM, saisie=unique("+Correspondant local de matériovigilance", "Centre régional de pharmacovigilance", "Agence régionale de santé directement", "Centre antipoison et de toxicovigilance")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("iatr-f-err1", "325-16", "methodologie", "Erreur médicamenteuse : CRPV", "single", 6,
    "Erreur médicamenteuse ayant causé un effet indésirable : déclaration à qui ?",
    ["CRPV"],
    ["Vigilance", "Effet"],
    "Signalement",
    "Erreur médicamenteuse : écart non intentionnel par rapport à ce qui aurait dû être fait au cours de la prise en charge médicamenteuse (avérée, potentielle, latente) ; déclaration au CRPV quand elle est à l’origine d’un effet indésirable, fiche d’événement indésirable interne, analyse systémique des causes, information du patient.",
    ANSM, saisie=unique("+CRPV", "Conseil de l’Ordre", "Procureur de la République", "ONIAM")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("iatr-e-decl1", "325-10", "sante-publique", "Pharmacovigilance : qui déclare", "single", 4,
    "Effet indésirable médicamenteux : professionnels tenus de le déclarer ?",
    ["Médecins, dentistes, sages-femmes, pharmaciens"],
    ["CRPV", "Obligation", "Soignants"],
    "Déclarants",
    "Déclaration obligatoire au CRPV par les médecins, chirurgiens-dentistes, sages-femmes et pharmaciens (et autres professionnels de santé) ; les patients et les associations peuvent aussi déclarer, sur le portail de signalement.",
    PHARMA, saisie=unique("+Médecins, dentistes, sages-femmes, pharmaciens", "Médecins hospitaliers", "Pharmaciens d’officine", "Laboratoire fabricant")))
C(Carte("iatr-e-decl2", "325-10", "sante-publique", "Déclaration par les patients", "single", 3,
    "Effet indésirable : un patient peut-il le déclarer lui-même ?",
    ["Oui, sur le portail"],
    ["Signalement", "Associations", "En ligne"],
    "Possibilité",
    "Les patients et les associations agréées peuvent déclarer un effet indésirable sur le portail de signalement des événements sanitaires indésirables.",
    PHARMA, saisie=unique("+Oui, sur le portail", "Non, via le médecin", "Par lettre recommandée", "Oui, auprès de la mairie")))
C(Carte("iatr-e-start1", "325-03", "medicaments", "Prescription insuffisante", "single", 4,
    "Absence de statine après un infarctus : type de prescription inappropriée ?",
    ["Insuffisance de traitement"],
    ["Omission", "START", "Sujet âgé"],
    "Type",
    "Prescription inappropriée : excès (sans indication), mauvaise utilisation (AINS au long cours, benzodiazépine à demi-vie longue), insuffisance (traitement utile omis, ex. statine après infarctus) ; outils : critères STOPP/START.",
    HASI, saisie=unique("+Insuffisance de traitement", "Excès de traitement", "Mauvaise utilisation", "Iatrogénie")))
C(Carte("iatr-e-stopp1", "325-03", "scores", "STOPP/START", "single", 4,
    "Outil de détection des prescriptions inappropriées chez le sujet âgé ?",
    ["Critères STOPP/START"],
    ["Omission", "Liste", "Gériatrie"],
    "Outil",
    "Les critères STOPP (médicaments à arrêter) et START (médicaments à débuter) détectent les prescriptions inappropriées chez le sujet âgé.",
    HASI, saisie=unique("+Critères STOPP/START", "Score de Glasgow", "Score CHA₂DS₂-VA", "Échelle de Braden")))
C(Carte("iatr-e-ceip1", "325-12", "sante-publique", "Abus : déclaration", "single", 3,
    "Cas de pharmacodépendance : obligation pour le professionnel de santé ?",
    ["Déclaration au CEIP-A"],
    ["Addictovigilance", "Usage détourné", "Psychoactif"],
    "Obligation",
    "Les cas d’abus, de dépendance et d’usage détourné liés à une substance psychoactive sont déclarés obligatoirement par les professionnels de santé au centre d’évaluation et d’information sur la pharmacodépendance-addictovigilance (CEIP-A), y compris sur le portail de signalement.",
    ANSM, saisie=unique("+Déclaration au CEIP-A", "Signalement à la police", "Avis du pharmacien", "Courrier à l’Ordre")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("iatr-b-pv1", "325-08", "sante-publique", "Organisation de la pharmacovigilance", "single", 4,
    "Pharmacovigilance : échelon régional ?",
    ["CRPV"],
    ["ANSM", "EudraVigilance"],
    "Organisation",
    "Pharmacovigilance : détecter les effets indésirables rares, tardifs ou liés à des populations exclues des essais. Organisation : ≈ 30 centres régionaux (CRPV), ANSM au niveau national, Agence européenne du médicament (base EudraVigilance). Mesures possibles : modification du RCP, restriction d’indication, lettre aux professionnels, suspension ou retrait d’AMM.",
    ANSM, saisie=unique("+CRPV", "ARS", "CPAM", "HAS")))
C(Carte("iatr-b-pv2", "325-08", "sante-publique", "Objectif de la pharmacovigilance", "single", 4,
    "Pharmacovigilance : pourquoi après l’AMM ?",
    ["Détecter les effets rares"],
    ["Essais", "Populations"],
    "Objectif",
    "Les essais portent sur peu de patients, sur une durée courte et excluent certaines populations (âgés, enceintes) : les effets rares, tardifs ou propres à ces populations apparaissent après l’AMM.",
    PHARMA, saisie=unique("+Détecter les effets rares", "Fixer le prix", "Évaluer le service médical rendu", "Autoriser la publicité")))
C(Carte("iatr-b-pv3", "325-08", "sante-publique", "Mesures de pharmacovigilance", "multiple", 5,
    "Mesures possibles après un signal de pharmacovigilance ?",
    ["Modification du RCP", "Restriction d’indication", "Retrait d’AMM"],
    ["Lettre", "Sécurité"],
    "Mesures",
    "Mesures : modification du RCP, restriction d’indication, lettre aux professionnels, suspension ou retrait d’AMM.",
    ANSM, saisie=multiple("+Modification du RCP", "+Restriction d’indication", "+Retrait d’AMM", "Hausse du prix", "Publicité grand public")))
C(Carte("iatr-b-err1", "325-17", "prises-en-charge", "Never events", "multiple", 4,
    "Never events médicamenteux ?",
    ["Méthotrexate oral quotidien", "Chlorure de potassium injectable", "Vincristine intrathécale"],
    ["Erreur", "Règles spécifiques"],
    "Never events",
    "Les « never events » font l’objet de règles spécifiques : méthotrexate oral quotidien par erreur au lieu d’hebdomadaire, chlorure de potassium injectable (erreur de dilution ou de débit), vincristine par voie intrathécale, insuline, anticoagulants. Prévention : limitation des interruptions de tâche lors de la préparation, double vérification, conciliation médicamenteuse pour corriger les divergences non intentionnelles.",
    HASI, saisie=multiple("+Méthotrexate oral quotidien", "+Chlorure de potassium injectable", "+Vincristine intrathécale", "Paracétamol à 1 g", "Amoxicilline orale")))
C(Carte("iatr-b-err2", "325-17", "prises-en-charge", "Conciliation médicamenteuse", "single", 4,
    "Conciliation des traitements à l’hôpital : quel objectif ?",
    ["Corriger les divergences non intentionnelles"],
    ["Admission", "Liste"],
    "Objectif",
    "La conciliation compare la liste exhaustive des traitements du patient avec la prescription à l’admission ou à la sortie, pour corriger les divergences non intentionnelles.",
    HASI, saisie=unique("+Corriger les divergences non intentionnelles", "Réduire le coût", "Changer de génériques", "Déclarer les effets")))
C(Carte("iatr-b-err3", "325-17", "prises-en-charge", "Préparation des médicaments", "single", 5,
    "Préparation des injectables : mesure de sécurité ?",
    ["Limiter les interruptions"],
    ["Concentration", "Erreur"],
    "Prévention",
    "La limitation des interruptions de tâche lors de la préparation et de l’administration réduit les erreurs médicamenteuses.",
    HASI, saisie=unique("+Limiter les interruptions", "Préparer à l’avance la veille", "Préparer à deux en parlant", "Étiqueter après administration")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("iatr-n-enj1", "325-02", "sante-publique", "Poids de l’iatrogénie", "single", 5,
    "Hospitalisations dues aux médicaments après 65 ans : part ?",
    ["Plus de 10 %"],
    ["Iatrogénie", "Décès"],
    "Ampleur",
    "Les effets indésirables médicamenteux causent environ 3-4 % des hospitalisations, plus de 10 % après 65 ans, et des milliers de décès par an (anticoagulants, psychotropes, diurétiques). Biomatériaux : prothèses mammaires PIP, implants de hanche métal-métal.",
    PHARMA, saisie=unique("+Plus de 10 %", "Moins de 0,1 %", "Environ 50 %", "Environ 80 %")))
C(Carte("iatr-n-enj2", "325-02", "sante-publique", "Scandales des biomatériaux", "multiple", 5,
    "Biomatériaux ayant posé un problème de santé publique ?",
    ["Prothèses mammaires PIP", "Hanches métal-métal"],
    ["Dispositif", "Matériovigilance"],
    "Exemples",
    "Exemples : prothèses mammaires PIP (gel non conforme), implants de hanche métal-métal (ions métalliques) ; matériovigilance.",
    ANSM, saisie=multiple("+Prothèses mammaires PIP", "+Hanches métal-métal", "Pacemaker sans sonde", "Lentilles de contact rigides")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("iatr-o-cf1", "325-18", "medicaments", "Médicament contrefait : définition", "multiple", 3,
    "Médicament contrefait : caractéristiques possibles ?",
    ["Absence de principe actif", "Mauvais dosage", "Substances toxiques", "Faux historique de distribution"],
    ["Internet", "Identité"],
    "Définition",
    "Médicament dont l’identité, l’origine ou l’historique de distribution est falsifié ; il peut ne contenir aucun principe actif, un mauvais dosage, un autre principe actif ou des substances toxiques ; il se diffuse surtout par des sites internet illégaux.",
    ANSM, saisie=multiple("+Absence de principe actif", "+Mauvais dosage", "+Substances toxiques", "+Faux historique de distribution", "Générique autorisé", "Médicament hybride")))
C(Carte("iatr-o-cf2", "325-19", "sante-publique", "Risques de la contrefaçon", "multiple", 4,
    "Contrefaçon de médicaments : risques et classes ciblées ?",
    ["Résistances aux anti-infectieux", "Retard au diagnostic", "Dysfonction érectile", "Stéroïdes anabolisants"],
    ["Internet", "Ordre"],
    "Risques",
    "Risques : inefficacité, toxicité, résistances aux anti-infectieux, retard au diagnostic. Classes ciblées : traitements de la dysfonction érectile, amaigrissants, stéroïdes anabolisants, antipaludiques. Achat en ligne sûr seulement sur un site figurant sur la liste de l’Ordre des pharmaciens.",
    ANSM, saisie=multiple("+Résistances aux anti-infectieux", "+Retard au diagnostic", "+Dysfonction érectile", "+Stéroïdes anabolisants", "Vaccins hospitaliers", "Insuline délivrée en officine")))
C(Carte("iatr-o-adv1", "325-11", "sante-publique", "Addictovigilance", "truefalse", 3,
    "CEIP-A et produits surveillés : vrai ou faux ?",
    ["Évaluer"],
    ["CEIP", "OSIAP"],
    "Addictovigilance",
    "L’addictovigilance surveille l’abus et la dépendance liés aux substances psychoactives (médicaments, nouveaux produits de synthèse). Elle s’appuie sur les centres d’évaluation et d’information sur la pharmacodépendance-addictovigilance (CEIP-A) avec des outils comme OSIAP (ordonnances suspectes) ; elle peut conduire à classer un produit comme stupéfiant ou à restreindre sa prescription.",
    PHARMA, saisie=vrai_faux("V S’appuie sur les CEIP-A | S’appuie sur les centres antipoison", "V Peut classer un produit stupéfiant | Sans effet réglementaire", "V Inclut les nouveaux produits de synthèse | Ignore les nouveaux produits de synthèse")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("iatr-i-imp1", "325-09", "methodologie", "Imputabilité : critères", "multiple", 5,
    "Méthode française d’imputabilité : critères ?",
    ["Délai de survenue", "Évolution à l’arrêt", "Réadministration", "Examen spécifique comme un dosage"],
    ["Chronologique", "Sémiologique"],
    "Imputabilité",
    "L’imputabilité évalue la probabilité qu’un médicament soit responsable d’un effet indésirable. Méthode française : critères chronologiques (délai, évolution à l’arrêt ou dechallenge, réadministration) et sémiologiques (clinique, facteurs favorisants, autres causes éliminées, examen spécifique comme un dosage), complétés d’un score bibliographique.",
    PHARMA, saisie=multiple("+Délai de survenue", "+Évolution à l’arrêt", "+Réadministration", "+Examen spécifique comme un dosage", "Prix du médicament", "Nombre de boîtes vendues")))
C(Carte("iatr-i-imp2", "325-09", "methodologie", "Imputabilité : composantes", "match", 5,
    "Critère et catégorie : appariez.",
    ["Appariement"],
    ["Méthode", "Pharmacovigilance"],
    "Imputabilité",
    "Critères chronologiques : délai, évolution à l’arrêt, réadministration. Critères sémiologiques : clinique évocatrice, facteurs favorisants, autres causes éliminées, examen spécifique. Score bibliographique : effet décrit ou non.",
    PHARMA, saisie=appariement(("Délai de survenue", "Critère chronologique"), ("Facteurs favorisants", "Critère sémiologique"), ("Effet déjà publié", "Score bibliographique"))))
C(Carte("iatr-i-mat1", "325-13", "sante-publique", "Matériovigilance", "multiple", 4,
    "Matériovigilance : caractéristiques ?",
    ["Incidents liés aux dispositifs médicaux", "Surveillance après mise sur le marché", "Coordination par l’ANSM", "Prothèses et implants concernés"],
    ["Signalement", "Correspondant"],
    "Matériovigilance",
    "La matériovigilance surveille les incidents et risques d’incidents liés aux dispositifs médicaux (prothèses, implants, pompes, sondes) après leur mise sur le marché ; signalement obligatoire des incidents graves, correspondant local dans chaque établissement. Les effets indésirables des médicaments relèvent de la pharmacovigilance. Toutes les vigilances sanitaires sont coordonnées par l’ANSM.",
    ANSM, saisie=multiple("+Incidents liés aux dispositifs médicaux", "+Surveillance après mise sur le marché", "+Coordination par l’ANSM", "+Prothèses et implants concernés", "Effets indésirables des médicaments", "Produits sanguins labiles")))
C(Carte("iatr-i-mat2", "325-13", "sante-publique", "Vigilance adaptée", "match", 4,
    "Événement et vigilance : appariez.",
    ["Appariement"],
    ["ANSM", "Signalement"],
    "Vigilances",
    "Rupture de prothèse de hanche : matériovigilance. Hépatite sous antibiotique : pharmacovigilance. Réaction transfusionnelle : hémovigilance. Erreur de résultat d’un automate de biologie : réactovigilance.",
    ANSM, saisie=appariement(("Rupture de prothèse", "Matériovigilance"), ("Hépatite médicamenteuse", "Pharmacovigilance"), ("Réaction transfusionnelle", "Hémovigilance"), ("Réactif de laboratoire défaillant", "Réactovigilance"))))
C(Carte("iatr-i-oni1", "325-21", "sante-publique", "Saisine de l’ONIAM", "multiple", 4,
    "Saisine de la commission de conciliation et d’indemnisation : modalités ?",
    ["Victime ou ayants droit", "Formulaire", "Sans avocat obligatoire", "Dans les 10 ans suivant la consolidation"],
    ["Gratuit", "Offre"],
    "ONIAM",
    "La victime ou ses ayants droit saisissent la commission de conciliation et d’indemnisation (CCI) par un formulaire, gratuitement, sans avocat obligatoire, dans les 10 ans suivant la consolidation. Après expertise et avis, l’assureur ou l’ONIAM fait une offre ; la victime peut l’accepter ou saisir la justice.",
    ONIAM, saisie=multiple("+Victime ou ayants droit", "+Formulaire", "+Sans avocat obligatoire", "+Dans les 10 ans suivant la consolidation", "Avocat imposé", "Dans les 6 mois suivant les faits")))
C(Carte("iatr-i-oni2", "325-21", "sante-publique", "Offre d’indemnisation", "vrai_faux", 4,
    "Indemnisation par la CCI : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Offre", "Justice"],
    "Indemnisation",
    "Après avis de la CCI, l’assureur ou l’ONIAM fait une offre ; la victime peut l’accepter (transaction) ou la refuser et saisir la justice. Délai de saisine : 10 ans après la consolidation.",
    ONIAM, saisie=vrai_faux("V Recours en justice possible après refus | Recours en justice exclu après la CCI", "V Délai de 10 ans après consolidation | Délai de 1 an après consolidation", "V Procédure gratuite | Procédure payante")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("iatr-l-cir1", "325-04", "sante-publique", "Prévenir les erreurs du circuit", "truefalse", 3,
    "Circuit du médicament et erreurs : vrai ou faux ?",
    ["Évaluer"],
    ["Hôpital", "Sécurité"],
    "Prévention",
    "Le circuit va de la prescription à la dispensation, la préparation, l’administration puis la surveillance des effets ; chaque interface est source d’erreurs. Prévention : prescription informatisée, analyse pharmaceutique, règle des 5 B (bon patient, bon médicament, bonne dose, bonne voie, bon moment), conciliation, culture de déclaration.",
    HASI, saisie=vrai_faux("V Chaque interface source d’erreurs | Erreurs limitées à la prescription", "V Culture de déclaration | Culture de sanction", "V Vérifier la bonne voie | Voie laissée au choix de l’infirmier")))
C(Carte("iatr-l-mec1", "325-05", "mecanismes", "Mécanismes de la iatrogénie", "match", 4,
    "Iatrogénie, mécanisme et exemple : appariez.",
    ["Appariement"],
    ["Médicament", "Effet"],
    "Mécanismes",
    "Effet pharmacologique : prolongement de l’effet attendu (hémorragie sous anticoagulant) ou effet secondaire connu. Interaction : un inhibiteur enzymatique entraîne l’augmentation des concentrations du médicament associé ; les inducteurs les réduisent ; dangereux pour les médicaments à marge thérapeutique étroite. Réaction immuno-allergique imprévisible : toxidermie grave.",
    PHARMA, saisie=appariement(("Prolongement de l’effet attendu", "Hémorragie sous AVK"), ("Inhibition enzymatique", "Concentrations augmentées"), ("Induction enzymatique", "Concentrations réduites"), ("Réaction immuno-allergique", "Toxidermie grave"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("iatr-a-oni1", "325-20", "sante-publique", "Indemnisation par l’ONIAM", "multiple", 4,
    "Aléa thérapeutique : critères de gravité ouvrant l’ONIAM ?",
    ["DFP > 24 %", "Arrêt d’au moins 6 mois", "Troubles particulièrement graves"],
    ["Solidarité nationale", "Sans faute"],
    "Seuils",
    "Loi du 4 mars 2002 : indemnisation sans faute par la solidarité nationale (ONIAM) si déficit fonctionnel permanent > 24 %, arrêt ou déficit temporaire d’au moins 6 mois, troubles particulièrement graves dans les conditions d’existence ; aussi infections nosocomiales graves et dispositifs spécifiques.",
    ONIAM, saisie=multiple("+DFP > 24 %", "+Arrêt d’au moins 6 mois", "+Troubles particulièrement graves", "DFP > 5 %", "Arrêt de 15 jours")))
C(Carte("iatr-a-epi1", "325-06", "medicaments", "Classes à risque iatrogène", "multiple", 3,
    "Effets indésirables graves : classes les plus impliquées ?",
    ["Anticoagulants", "Benzodiazépines", "Antihypertenseurs"],
    ["Hospitalisation", "Sujet âgé"],
    "Classes",
    "Anticoagulants (première cause d’hospitalisation iatrogène), antiagrégants, benzodiazépines, neuroleptiques, antihypertenseurs, diurétiques, AINS, opioïdes.",
    PHARMA, saisie=multiple("+Anticoagulants", "+Benzodiazépines", "+Antihypertenseurs", "Vitamine D", "Probiotiques")))
C(Carte("iatr-a-epi2", "325-06", "medicaments", "Première cause d’hospitalisation iatrogène", "unique", 3,
    "Hospitalisation iatrogène : classe la plus en cause ?",
    ["Anticoagulants"],
    ["Hémorragie", "Classe"],
    "Épidémiologie",
    "Les anticoagulants sont la première cause d’hospitalisation iatrogène, devant les psychotropes et les antihypertenseurs.",
    PHARMA, saisie=unique("+Anticoagulants", "Antibiotiques", "Statines", "Inhibiteurs de pompe à protons")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("iatr-p-age1", "325-07", "medicaments", "EIM du sujet âgé", "multiple", 3,
    "Effets indésirables médicamenteux du sujet âgé : vrai ?",
    ["Présentation souvent atypique", "Risque croissant avec le nombre de médicaments", "Doses adaptées au Cockcroft-Gault"],
    ["Gériatrie", "Polymédication"],
    "Caractéristiques",
    "Les effets indésirables se présentent souvent de façon atypique (chute, confusion) ; toute modification récente de l’état doit faire évoquer un effet indésirable ; risque croissant avec le nombre de médicaments ; modification du volume de distribution, baisse de la clairance rénale (Cockcroft-Gault pour l’adaptation des doses).",
    HASI, saisie=multiple("+Présentation souvent atypique", "+Risque croissant avec le nombre de médicaments", "+Doses adaptées au Cockcroft-Gault", "Volume de distribution inchangé", "Clairance rénale augmentée")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("iatr-r2-err1", "325-16", "sante-publique", "Erreur médicamenteuse", "truefalse", 2,
    "Définition d’une erreur médicamenteuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Iatrogénie", "Signalement"],
    "Définition",
    "Erreur médicamenteuse : écart non intentionnel par rapport à ce qui aurait dû être fait au cours de la prise en charge médicamenteuse, avec ou sans dommage. Causes fréquentes : conditionnements similaires, noms proches, calculs de dose. Elle est signalée en interne (et à l’ARS si grave), puis analysée de façon systémique (méthode ALARM, comité de retour d’expérience) sans recherche de coupable.",
    ANSM, saisie=vrai_faux("V Écart non intentionnel | Écart volontaire", "V Signalée même sans dommage | Signalée si dommage grave", "V Analyse des causes systémiques | Recherche d’un coupable")))
C(Carte("iatr-r2-pv1", "325-08", "sante-publique", "Pharmacovigilance : principes", "truefalse", 2,
    "Pharmacovigilance : pourquoi après l’AMM, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Effets indésirables", "AMM"],
    "Pharmacovigilance",
    "Les essais cliniques portent sur des effectifs limités et excluent certaines populations (enfants, sujets âgés, femmes enceintes) : des effets rares ou propres à ces populations apparaissent après l’AMM. Organisation : 30 centres régionaux de pharmacovigilance, ANSM au niveau national, Agence européenne du médicament.",
    ANSM, saisie=vrai_faux("V Effets rares découverts après l’AMM | Effets connus dès les essais", "V 30 centres régionaux | 3 centres nationaux", "V Agence européenne impliquée | Système limité à la France")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("iatr-w2-dec1", "325-10", "sante-publique", "Déclaration de pharmacovigilance", "truefalse", 2,
    "Déclaration d’un effet indésirable : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pharmacovigilance", "Médicament"],
    "Signalement",
    "Déclaration au centre régional de pharmacovigilance par médecin, pharmacien, chirurgien-dentiste, sage-femme (et tout professionnel de santé ou patient), sans attendre la certitude d’imputabilité ; en priorité les effets graves ou inattendus.",
    ANSM, saisie=vrai_faux("V Déclaration même sans certitude | Déclaration après certitude d’imputabilité", "V Sage-femme habilitée à déclarer | Sage-femme non habilitée à déclarer", "V Graves ou inattendus en priorité | Bénins et attendus en priorité")))
C(Carte("iatr-w2-pmi1", "325-03", "medicaments", "Outil de repérage des PMI", "unique", 2,
    "Sujet âgé : liste française des médicaments inappropriés ?",
    ["Liste de Laroche"],
    ["Gériatrie", "Prescription"],
    "Repérage",
    "Prescription médicamenteuse inappropriée : rapport bénéfice/risque défavorable alors qu’une alternative plus sûre existe (ex. benzodiazépines à demi-vie longue, anticholinergiques, AINS au long cours), ou omission d’un traitement utile (statine après infarctus). Outils : liste de Laroche (France), critères STOPP/START, critères de Beers.",
    ANSM, saisie=unique("+Liste de Laroche", "Score de Charlson", "Échelle ADL de Katz", "Grille AGGIR")))
C(Carte("iatr-w2-vig1", "325-14", "sante-publique", "Vigilances sanitaires", "match", 2,
    "Associer chaque produit à sa vigilance.",
    ["Appariement"],
    ["Signalement", "ANSM"],
    "Produit",
    "Matériovigilance : incidents liés aux dispositifs médicaux (déclaration sans délai pour les incidents graves). Hémovigilance : produits sanguins labiles. Pharmacovigilance : médicaments. Réactovigilance : dispositifs de diagnostic in vitro.",
    ANSM, saisie=appariement(("Dispositif médical implantable", "Matériovigilance"), ("Produit sanguin labile", "Hémovigilance"), ("Médicament", "Pharmacovigilance"), ("Diagnostic in vitro", "Réactovigilance"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("iatr-x2-con1", "325-18", "sante-publique", "Médicament contrefait", "truefalse", 2,
    "Médicaments contrefaits : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Médicament", "Internet"],
    "Fraude",
    "Médicament contrefait : présentation fausse de son identité, de sa source ou de son historique ; principe actif absent, sous-dosé ou toxique. Il se diffuse surtout par des sites internet illégaux ; en France, la chaîne légale (pharmacies) est sécurisée par la sérialisation.",
    ANSM, saisie=vrai_faux("V Diffusé par des sites illégaux | Diffusé surtout en pharmacie d’officine", "V Principe actif parfois absent | Principe actif conforme par définition", "V Infraction pénale | Simple défaut de qualité")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("iatr-y2-cf1", "325-19", "medicaments", "Médicaments contrefaits", "multiple", 2,
    "Contrefaçon de médicaments : classes les plus ciblées ?",
    ["Produits de la dysfonction érectile", "Amaigrissants", "Antipaludiques"],
    ["Internet", "Falsification"],
    "Classes",
    "Contrefaçon : surtout via des sites internet illégaux (vente en ligne autorisée seulement par les sites figurant sur la liste de l’Ordre des pharmaciens). Classes ciblées : produits de la dysfonction érectile, amaigrissants, anabolisants, antipaludiques et anti-infectieux dans les pays à faibles ressources. Risques : sous-dosage, toxiques, échec thérapeutique, résistances.",
    ANSM, saisie=multiple("+Produits de la dysfonction érectile", "+Amaigrissants", "+Antipaludiques", "Vaccins hospitaliers", "Sérum physiologique")))
C(Carte("iatr-y2-cf2", "325-19", "sante-publique", "Vente en ligne de médicaments", "unique", 2,
    "Site légal de vente de médicaments en ligne : comment le vérifier ?",
    ["Liste de l’Ordre des pharmaciens"],
    ["Internet", "Officine"],
    "Légalité",
    "Seuls les sites adossés à une pharmacie d’officine autorisée et figurant sur la liste de l’Ordre des pharmaciens (logo commun européen) peuvent vendre des médicaments sans ordonnance en ligne.",
    PHARMA, saisie=unique("+Liste de l’Ordre des pharmaciens", "Présence d’un numéro de téléphone", "Prix bas affichés", "Nombre d’avis clients")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("iatr-z2-age1", "325-07", "mecanismes", "Pharmacocinétique du sujet âgé", "multiple", 2,
    "Sujet âgé : modifications favorisant les effets indésirables ?",
    ["Baisse de la filtration glomérulaire", "Volume de distribution modifié", "Sensibilité accrue aux psychotropes"],
    ["Âge", "Médicament"],
    "Pharmacologie",
    "Facteurs : polymédication, baisse de la fonction rénale (masse musculaire faible : la créatinine sous-estime l’atteinte), modification du volume de distribution (plus de graisse, moins d’eau), sensibilité accrue (psychotropes, antihypertenseurs avec hypotension orthostatique), erreurs de prise. Toute modification récente de l’état doit faire évoquer un effet indésirable.",
    PHARMA, saisie=multiple("+Baisse de la filtration glomérulaire", "+Volume de distribution modifié", "+Sensibilité accrue aux psychotropes", "Absorption digestive doublée", "Augmentation de la clairance rénale")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("iatr-a3-ceip1", "325-12", "sante-publique", "Addictovigilance : déclarants", "unique", 2,
    "Usage détourné d’un médicament : qui doit le déclarer ?",
    ["Tout professionnel de santé informé"],
    ["Abus", "Dépendance"],
    "Déclarants",
    "Les cas d’abus, de dépendance et d’usage détourné liés à une substance psychoactive (y compris ordonnances falsifiées) sont déclarés obligatoirement par les médecins, chirurgiens-dentistes, sages-femmes, pharmaciens et autres professionnels de santé qui en ont connaissance, au CEIP-A (centre d’évaluation et d’information sur la pharmacodépendance-addictovigilance), y compris sur le portail de signalement des événements sanitaires indésirables.",
    ANSM, saisie=unique("+Tout professionnel de santé informé", "Le médecin prescripteur, en priorité absolue", "Le patient lui-même", "Le pharmacien hospitalier")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("iatr-c3-def1", "325-15", "methodologie", "Erreur médicamenteuse : définition", "vrai_faux", 2,
    "Erreur médicamenteuse : intention, évitabilité et causes, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Médicament", "Sécurité"],
    "Définition",
    "Erreur médicamenteuse : omission ou réalisation non intentionnelle d’un acte relatif au médicament, pouvant entraîner un risque ou un événement indésirable ; évitable par définition ; les erreurs résultent de facteurs humains et organisationnels (interruptions de tâche, noms proches) ; erreurs graves classiques : injection intrathécale de vincristine, chlorure de potassium IV direct ; effets indésirables graves possibles.",
    ANSM, saisie=vrai_faux("V Non intentionnelle | Intentionnelle", "V Évitable | Inévitable par nature", "F Liée au facteur humain isolé | Facteurs humains et organisationnels")))
C(Carte("iatr-c3-vinc1", "325-15", "medicaments", "Erreur grave : vincristine", "unique", 3,
    "Vincristine : erreur d’administration mortelle classique ?",
    ["Injection intrathécale"],
    ["Chimiothérapie", "Erreur"],
    "Erreur",
    "Erreurs médicamenteuses graves (never events) : injection intrathécale de vincristine (mortelle), chlorure de potassium concentré en IV direct, erreur de voie ou de dose de méthotrexate oral (quotidien au lieu d’hebdomadaire), insuline mal dosée ; prévention : double vérification, étiquetage, séparation des circuits.",
    ANSM, saisie=unique("+Injection intrathécale", "Injection intramusculaire", "Perfusion trop lente", "Administration le soir")))
C(Carte("iatr-c3-enj1", "325-02", "sante-publique", "Iatrogénie : médicaments en cause", "multiple", 2,
    "Hospitalisations pour effet indésirable : classes souvent en cause ?",
    ["Anticoagulants", "Antiagrégants", "Diurétiques"],
    ["Médicament", "Hospitalisation"],
    "Classes",
    "Enjeux : les effets indésirables médicamenteux sont une cause fréquente d’hospitalisation (≈ 3-5 %, plus de 10 % après 65 ans) ; ils occasionnent des milliers de décès par an ; classes en cause : anticoagulants, antiagrégants, diurétiques, psychotropes, AINS, antidiabétiques ; biomatériaux : prothèses mammaires PIP, prothèses de hanche métal-métal (ions métalliques).",
    ANSM, saisie=multiple("+Anticoagulants", "+Antiagrégants", "+Diurétiques", "Vitamines du groupe B", "Collyres lubrifiants")))
C(Carte("iatr-c3-amm1", "325-08", "methodologie", "Pharmacovigilance : limites des essais", "multiple", 2,
    "Pourquoi des effets indésirables apparaissent-ils après l’AMM ?",
    ["Effectifs limités des essais", "Durée courte des essais", "Populations exclues des essais"],
    ["Essai", "Population"],
    "Raisons",
    "Pharmacovigilance : surveillance des effets indésirables après AMM (CRPV, ANSM, base EudraVigilance) ; les essais incluent peu de patients, sur une durée courte, et excluent certaines populations (sujets âgés, femmes enceintes, polypathologiques) : les effets rares, retardés ou propres à ces populations apparaissent après l’AMM ; mesures possibles : modification du RCP, restriction, retrait.",
    ANSM, saisie=multiple("+Effectifs limités des essais", "+Durée courte des essais", "+Populations exclues des essais", "Absence de groupe placebo", "Excès de contrôles réglementaires")))
C(Carte("iatr-c3-anticho1", "325-03", "medicaments", "Sujet âgé : anticholinergiques", "multiple", 2,
    "Sujet âgé : médicaments souvent inappropriés ?",
    ["Anticholinergiques", "Benzodiazépines à demi-vie longue", "AINS au long cours"],
    ["Sujet âgé", "Prescription"],
    "Médicaments",
    "Prescription inappropriée : excès (sans indication), mauvaise utilisation (rapport bénéfice/risque défavorable), insuffisance (traitement indiqué non prescrit, par exemple statine après infarctus) ; chez le sujet âgé : benzodiazépines à demi-vie longue, anticholinergiques, AINS au long cours ; les critères STOPP/START et la liste de Laroche détectent les prescriptions inappropriées chez le sujet âgé.",
    PHARMA, saisie=multiple("+Anticholinergiques", "+Benzodiazépines à demi-vie longue", "+AINS au long cours", "Paracétamol à dose adaptée", "Vitamine D")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("iatr-d3-err1", "325-16", "methodologie", "Erreur médicamenteuse : catégories", "match", 2,
    "Catégorie d’erreur médicamenteuse et définition : appariez.",
    ["Appariement"],
    ["Iatrogénie", "Médicament"],
    "Catégories",
    "Erreur médicamenteuse : écart par rapport à ce qui aurait dû être fait au cours de la prise en charge thérapeutique médicamenteuse ; avérée (atteint le patient), potentielle (interceptée avant administration), latente ou risque d’erreur (observation d’un danger potentiel) ; signalement : déclaration interne (fiche d’événement indésirable), CRPV si effet indésirable, ANSM (guichet erreurs médicamenteuses), information du patient.",
    ANSM, saisie=appariement(("Avérée", "Atteint le patient"), ("Potentielle", "Interceptée avant administration"), ("Latente", "Danger observé sans erreur commise"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("iatr-f3-age1", "325-07", "medicaments", "Sujet âgé : iatrogénie", "multiple", 2,
    "Sujet âgé : classes souvent en cause dans les accidents iatrogènes ?",
    ["Anticoagulants", "Benzodiazépines", "Diurétiques"],
    ["Sujet âgé", "Médicaments"],
    "Classes",
    "Iatrogénie du sujet âgé : classes les plus en cause : anticoagulants et antiagrégants (hémorragies), diurétiques (déshydratation, dyskaliémie), psychotropes (benzodiazépines : chutes, confusion), antihypertenseurs (hypotension orthostatique), AINS (insuffisance rénale) ; facteurs : polymédication, insuffisance rénale.",
    ANSM, saisie=multiple("+Anticoagulants", "+Benzodiazépines", "+Diurétiques", "Probiotiques", "Larmes artificielles")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("iatr-g3-dec1", "325-15", "sante-publique", "Erreur médicamenteuse : étapes", "order", 2,
    "Circuit du médicament à l’hôpital : ordre des étapes.",
    ["Ordre"],
    ["Médicament", "Hôpital"],
    "Circuit",
    "Circuit du médicament : prescription (médecin), analyse pharmaceutique et dispensation (pharmacien), préparation et administration (infirmier), surveillance ; erreurs possibles à chaque étape (omission, mauvais patient, mauvaise dose, mauvaise voie) ; prévention : conciliation médicamenteuse, règle des 5 B, déclaration des erreurs (REX).",
    PHARMA, saisie=ordre("Prescription", "Analyse pharmaceutique", "Dispensation", "Administration")))
C(Carte("iatr-g3-addv1", "325-12", "medicaments", "Pharmacodépendance : médicaments détournés", "multiple", 2,
    "Médicaments fréquemment détournés en France ?",
    ["Prégabaline", "Tramadol", "Codéine"],
    ["Addiction", "Médicaments"],
    "Détournement",
    "Abus et pharmacodépendance : médicaments souvent détournés : prégabaline, tramadol, codéine, buprénorphine, méthylphénidate, benzodiazépines (zolpidem), opioïdes forts ; ordonnances sécurisées pour certains ; déclaration obligatoire par tout professionnel de santé au CEIP-A (centre d’évaluation et d’information sur la pharmacodépendance).",
    ANSM, saisie=multiple("+Prégabaline", "+Tramadol", "+Codéine", "Amoxicilline", "Paracétamol")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("iatr-i3-pmi1", "325-03", "medicaments", "Prescription inappropriée : définition", "match", 2,
    "Associer chaque type de prescription inappropriée à son exemple",
    ["Appariement"],
    ["Médicament", "Âge"],
    "PMI",
    "Prescription inappropriée : overuse (médicament sans indication), misuse (rapport bénéfice/risque défavorable alors qu’une alternative plus sûre existe, association dangereuse), underuse (omission d’un traitement indiqué, par exemple statine après infarctus) ; la liste de Laroche et les critères STOPP/START détectent les prescriptions inappropriées chez le sujet âgé.",
    HASI, saisie=appariement(("Underuse", "Statine omise après infarctus"), ("Misuse", "Benzodiazépine à demi-vie longue"), ("Overuse", "IPP sans indication"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("iatr-l3-age1", "325-07", "sante-publique", "Effets indésirables chez le sujet âgé", "multiple", 2,
    "Sujet âgé : particularités des effets indésirables médicamenteux ?",
    ["Présentation atypique", "Risque croissant avec le nombre de médicaments", "Chute par hypotension orthostatique"],
    ["Âgé", "Ordonnance"],
    "Sujet âgé",
    "Chez le sujet âgé : risque croissant avec le nombre de médicaments (polymédication), modifications pharmacocinétiques (insuffisance rénale, masse musculaire faible, hypoalbuminémie), erreurs de prise ; les effets indésirables se présentent souvent de façon atypique (chute, confusion, perte d’autonomie) : toute modification récente de l’état doit faire évoquer un effet indésirable ; exemples : antihypertenseurs avec hypotension orthostatique ; revue de l’ordonnance.",
    PHARMA, saisie=multiple("+Présentation atypique", "+Risque croissant avec le nombre de médicaments", "+Chute par hypotension orthostatique", "Élimination rénale accélérée", "Moindre sensibilité aux psychotropes")))
C(Carte("iatr-l3-add1", "325-12", "sante-publique", "Addictovigilance : déclaration", "truefalse", 2,
    "Déclaration d’abus et d’usage détourné : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Drogue", "Déclaration"],
    "Addictovigilance",
    "Les cas graves d’abus, de pharmacodépendance et d’usage détourné liés à une substance psychoactive sont déclarés obligatoirement par les professionnels de santé (médecins, pharmaciens, autres professionnels de santé qui en ont connaissance) au centre d’évaluation et d’information sur la pharmacodépendance-addictovigilance (CEIP-A), y compris sur le portail de signalement des événements sanitaires indésirables ; y compris ordonnances falsifiées ; ordonnances sécurisées pour certains médicaments.",
    ANSM, saisie=vrai_faux("V Déclaration au CEIP-A | Déclaration au centre antipoison seulement", "V Ordonnances falsifiées signalées | Ordonnances falsifiées hors du champ", "F Déclaration facultative pour les médecins | Déclaration à la charge des médecins")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("iatr-m3-err1", "325-15", "sante-publique", "Erreur médicamenteuse", "truefalse", 2,
    "Définition et exemples d’erreurs médicamenteuses graves : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Médicament", "Erreur"],
    "Erreur",
    "Erreur médicamenteuse : réalisation non intentionnelle (ou omission) d’un acte relatif au médicament pouvant entraîner un risque ou un événement indésirable ; étapes : prescription, dispensation, administration, suivi ; erreurs graves classiques (« never events ») : chlorure de potassium concentré en IV direct, surdosage de méthotrexate oral (prise quotidienne au lieu d’hebdomadaire), erreur de voie d’administration, omission d’un traitement à l’admission faute de conciliation ; effets indésirables graves possibles, déclaration.",
    ANSM, saisie=vrai_faux("V Acte non intentionnel | Acte délibéré", "V Méthotrexate pris chaque jour au lieu d’une fois par semaine | Méthotrexate pris chaque semaine au lieu de chaque jour", "F KCl concentré en IV direct autorisé | KCl concentré en IV direct proscrit")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("iatr-n3-pmi1", "325-03", "medicaments", "Prescription inappropriée", "match", 2,
    "Associer chaque type de prescription médicamenteuse inappropriée à son exemple",
    ["Appariement"],
    ["Sujet âgé", "Ordonnance"],
    "PMI",
    "Une prescription médicamenteuse inappropriée (PMI) peut être un excès (overuse : médicament sans indication), un rapport bénéfice/risque défavorable alors qu’une alternative plus sûre existe (misuse : association dangereuse, posologie inadaptée), ou une omission d’un traitement indiqué (underuse) ; les critères STOPP/START détectent les prescriptions inappropriées chez le sujet âgé.",
    HASI, saisie=appariement(("IPP sans indication depuis des années", "Excès de traitement"), ("Benzodiazépine à demi-vie longue chez un sujet âgé", "Mauvaise utilisation"), ("Pas d’anticoagulant dans une FA à haut risque", "Omission"), ("Repérage chez le sujet âgé", "Critères STOPP/START"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("iatr-o3-sa1", "325-07", "medicaments", "Iatrogénie du sujet âgé : facteurs", "multiple", 2,
    "Sujet âgé : facteurs favorisant les effets indésirables médicamenteux ?",
    ["Polymédication", "Baisse du débit de filtration glomérulaire", "Troubles cognitifs", "Hypoalbuminémie"],
    ["Sujet âgé", "Médicaments"],
    "Facteurs",
    "Iatrogénie du sujet âgé : polymédication, insuffisance rénale (la créatininémie sous-estime l’insuffisance rénale car masse musculaire faible : estimer par Cockcroft-Gault pour l’adaptation des doses), hypoalbuminémie, modification de la répartition eau/graisse, erreurs de prise, troubles cognitifs, automédication ; toute modification récente de l’état (chute, confusion, perte d’autonomie) doit faire évoquer un effet indésirable : revue de l’ordonnance.",
    HASI, saisie=multiple("+Polymédication", "+Baisse du débit de filtration glomérulaire", "+Troubles cognitifs", "+Hypoalbuminémie", "Augmentation de la masse musculaire", "Augmentation de la clairance rénale")))
C(Carte("iatr-o3-add1", "325-12", "sante-publique", "Addictovigilance : déclaration", "truefalse", 2,
    "Abus et usage détourné de médicaments : déclaration, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Addiction", "Déclaration"],
    "Addictovigilance",
    "Les cas graves d’abus, de pharmacodépendance et d’usage détourné liés à une substance psychoactive sont déclarés obligatoirement par les médecins, chirurgiens-dentistes, sages-femmes et pharmaciens au centre d’évaluation et d’information sur la pharmacodépendance-addictovigilance (CEIP-A), les autres professionnels de santé qui en ont connaissance pouvant déclarer, y compris sur le portail de signalement des événements sanitaires indésirables ; ordonnances sécurisées pour certains médicaments.",
    ANSM, saisie=vrai_faux("V Déclaration au CEIP-A | Déclaration à la police", "V Portail de signalement utilisable | Portail réservé aux industriels", "F Pharmaciens dispensés | Pharmaciens concernés")))
C(Carte("iatr-o3-err1", "325-15", "medicaments", "Erreur médicamenteuse : exemples", "match", 2,
    "Associer chaque erreur médicamenteuse à son étape",
    ["Appariement"],
    ["Erreur", "Médicament"],
    "Erreurs",
    "Erreur médicamenteuse : omission ou réalisation non intentionnelle d’un acte relatif au médicament pouvant entraîner un risque ; erreurs possibles à chaque étape (prescription, dispensation, préparation, administration, suivi) ; erreurs graves classiques : méthotrexate en prise quotidienne au lieu d’hebdomadaire, erreur de voie d’administration (vincristine intrathécale), KCl IV direct, omission d’un traitement à l’admission faute de conciliation ; facteurs : interruptions de tâche, noms proches ; effets indésirables graves possibles.",
    PHARMA, saisie=appariement(("Méthotrexate prescrit chaque jour", "Prescription"), ("Traitement oublié à l’entrée à l’hôpital", "Défaut de conciliation"), ("Vincristine injectée en intrathécal", "Administration"), ("Médicament au nom proche délivré", "Dispensation"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("iatr-q3-age1", "325-07", "mecanismes", "Sujet âgé : pharmacocinétique", "truefalse", 2,
    "Sujet âgé : créatininémie, eau et graisse, modification récente de l’état, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vieillissement", "Médicament"],
    "Particularités",
    "Effets indésirables médicamenteux chez la personne âgée : polymédication, baisse de la fonction rénale (la créatininémie sous-estime l’insuffisance rénale car la masse musculaire est faible), modification de la répartition eau/graisse (masse grasse augmentée, eau diminuée), erreurs de prise, présentation atypique (chute, confusion, perte d’autonomie) : toute modification récente de l’état doit faire évoquer un effet indésirable.",
    PHARMA, saisie=vrai_faux("V Créatininémie faussement rassurante | Créatininémie surestime l’insuffisance rénale", "V Masse grasse augmentée, eau diminuée | Masse grasse diminuée, eau augmentée", "V Modification récente : évoquer un effet indésirable | Modification récente : vieillissement normal")))
C(Carte("iatr-q3-ord1", "325-12", "sante-publique", "Médicaments détournés : ordonnance", "unique", 2,
    "Médicaments à fort risque de détournement : support de prescription ?",
    ["Ordonnance sécurisée"],
    ["Abus", "Prescription"],
    "Prescription",
    "Les cas d’abus, de dépendance et d’usage détourné liés à une substance psychoactive sont déclarés obligatoirement par les professionnels de santé au CEIP-A (centre d’addictovigilance), y compris sur le portail de signalement des événements sanitaires indésirables ; ordonnances sécurisées pour les stupéfiants et certains médicaments (durée limitée, chevauchement interdit).",
    CSP, saisie=unique("+Ordonnance sécurisée", "Ordonnance bizone", "Ordonnance simple", "Ordonnance d’exception")))
C(Carte("iatr-q3-mtx1", "325-15", "complications", "Erreur médicamenteuse : méthotrexate", "unique", 2,
    "Méthotrexate oral : erreur médicamenteuse classique et grave ?",
    ["Prise quotidienne, non hebdomadaire"],
    ["Iatrogénie", "Prise"],
    "Erreur",
    "Erreur médicamenteuse : écart par rapport à ce qui aurait dû être fait, réalisation non intentionnelle d’un acte relatif au médicament pouvant entraîner un risque ou un événement indésirable (prescription, dispensation, administration) ; exemple classique : méthotrexate en prise quotidienne au lieu d’hebdomadaire, avec effets indésirables graves possibles (aplasie, mucite).",
    ANSM, saisie=unique("+Prise quotidienne, non hebdomadaire", "Prise le soir au lieu du matin", "Prise au cours d’un repas", "Prise avec un grand jus de pamplemousse")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("iatr-r3-ceip1", "325-12", "sante-publique", "Usage détourné : déclaration", "unique", 2,
    "Abus d’une substance psychoactive : organisme destinataire de la déclaration ?",
    ["CEIP-A (addictovigilance)"],
    ["Vigilance", "Déclaration"],
    "Destinataire",
    "Les cas graves d’abus, de dépendance et d’usage détourné liés à une substance psychoactive sont déclarés obligatoirement par les médecins, chirurgiens-dentistes, sages-femmes et pharmaciens au CEIP-A (addictovigilance), y compris sur le portail de signalement des événements sanitaires indésirables.",
    PHARMA, saisie=unique("+CEIP-A (addictovigilance)", "Agence de la biomédecine (ABM)", "Préfecture", "Ordre des médecins")))
C(Carte("iatr-r3-def1", "325-15", "sante-publique", "Erreur médicamenteuse : définition", "unique", 2,
    "Erreur médicamenteuse : caractère définissant ?",
    ["Non intentionnelle et évitable"],
    ["Médicament", "Sécurité"],
    "Définition",
    "Erreur médicamenteuse : écart par rapport à ce qui aurait dû être fait, réalisation non intentionnelle d’un acte relatif au médicament pouvant entraîner un risque ou un événement indésirable pour le patient ; elle est évitable ; elle peut survenir à chaque étape (prescription, dispensation, administration), avec des effets indésirables graves possibles.",
    PHARMA, saisie=unique("+Non intentionnelle et évitable", "Associée à un effet indésirable dans tous les cas", "Intentionnelle", "Imprévisible")))

# --- questions nouvelles v69 ---
C(Carte("v69-325-01", "325-01", "sante-publique", "Effet inattendu", "unique", 5,
    "Effet indésirable inattendu : absent de quel document ?",
    ["Résumé des caractéristiques du produit"],
    ["Texte officiel du médicament", "Déclaration à faire"],
    "RCP",
    "Un effet est inattendu si sa nature, sa sévérité ou son évolution ne correspond pas au RCP ; il se déclare au centre régional de pharmacovigilance.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Résumé des caractéristiques du produit", "Ordonnance", "Carnet de santé", "Compte rendu d’hospitalisation")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-325-01", "325-01", "sante-publique", "Effet indésirable", "unique", 4,
    "Symptômes après une prise volontaire excessive : effet indésirable à déclarer ?",
    ["Oui, toute utilisation compte"],
    ["Mésusage et erreur aussi", "Pharmacovigilance"],
    "Principe",
    "La définition inclut surdosage, mésusage, abus, erreur et exposition professionnelle.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Oui, toute utilisation compte", "Oui, uniquement si décès", "Non, usage normal seul", "Non, l’usage doit être conforme")))
C(Carte("v70-325-02", "325-11", "sante-publique", "Addictovigilance", "unique", 4,
    "Addictovigilance : quelles substances surveille-t-elle, tabac et alcool exclus ?",
    ["Psychoactives"],
    ["Abus, dépendance", "CEIP-A"],
    "Santé publique",
    "Substances psychoactives, médicamenteuses ou non, hors alcool et tabac.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Psychoactives", "Radioactives", "Alimentaires", "Anticancéreuses")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-325-03", "325-01", "sante-publique", "Pharmacovigilance", "unique", 5,
    "Quel type d’effet indésirable tout médecin doit-il déclarer ?",
    ["Tous ceux suspectés"],
    ["Centre régional", "Sans délai"],
    "Pharmacologie",
    "Les patients peuvent aussi déclarer en ligne.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Tous ceux suspectés", "Aucun, c’est volontaire", "Seulement les mortels", "Seulement les inattendus")))
C(Carte("v70-325-04", "325-11", "sante-publique", "Addictovigilance", "unique", 6,
    "Ordonnance falsifiée de prégabaline : quel réseau d’observation alimente-t-elle ?",
    ["OSIAP"],
    ["Pharmaciens", "Médicaments détournés"],
    "Acteur",
    "Ordonnances suspectes, indicateur d’abus possible.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+OSIAP", "SENTINELLES", "OSCOUR", "SurSaUD")))
C(Carte("v70-325-05", "325-17", "sante-publique", "Erreur médicamenteuse", "unique", 6,
    "Erreur qui ne devrait jamais arriver, comme l’injection de KCl pur : quel terme ?",
    ["Never event"],
    ["Liste de l’ANSM", "Prévention organisée"],
    "Santé publique",
    "Douze événements listés : anticoagulants, insuline, méthotrexate…",
    ("HAS · Outils de sécurisation et d’auto-évaluation de l’administration des médicaments ; prévention de la iatrogénie chez le sujet âgé", "https://www.has-sante.fr"), saisie=unique("+Never event", "Effet attendu", "Aléa thérapeutique", "Mésusage")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-325-06", "325-14", "sante-publique", "Matériovigilance", "unique", 6,
    "Pacemaker défectueux : quelle action sur l’appareil retiré ?",
    ["Le conserver pour expertise"],
    ["Numéro de lot", "Ne pas le nettoyer"],
    "Santé publique",
    "Signaler au correspondant local.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+Le conserver pour expertise", "Le jeter", "Le rendre à la famille", "Le stériliser")))
C(Carte("v70-325-07", "325-14", "sante-publique", "Matériovigilance", "unique", 7,
    "Prothèse posée : quel document mentionne son numéro de lot ?",
    ["Carte d’implant"],
    ["Traçabilité", "Remise au patient"],
    "Santé publique",
    "Obligatoire pour les dispositifs implantables.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+Carte d’implant", "Carte Vitale", "Carte de groupe sanguin", "Ordonnance")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-325-08", "325-17", "methodologie", "Erreur médicamenteuse", "unique", 6,
    "Enfant et perfusion : quelle erreur de calcul est typique ?",
    ["Facteur 10"],
    ["Virgule déplacée", "Double contrôle"],
    "Méthode",
    "Écrire les unités en toutes lettres.",
    ("HAS · Outils de sécurisation et d’auto-évaluation de l’administration des médicaments ; prévention de la iatrogénie chez le sujet âgé", "https://www.has-sante.fr"), saisie=unique("+Facteur 10", "Facteur 1,5", "Inversion du sexe", "Demi-heure de retard")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-325-09", "325-01", "sante-publique", "Pharmacovigilance", "unique", 7,
    "Quel critère rend un effet indésirable « grave » ?",
    ["Hospitalisation"],
    ["Ou décès, séquelle, malformation", "Pronostic vital"],
    "Pharmacologie",
    "Grave ne veut pas dire sévère.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Hospitalisation", "Gêne passagère", "Prix de la boîte", "Coût élevé")))
C(Carte("v70-325-10", "325-01", "maladies", "Pharmacovigilance", "unique", 7,
    "Effet indésirable de type A : par quoi se définit-il ?",
    ["Prévisible, dose-dépendant"],
    ["Lié à l’action pharmacologique", "Le plus fréquent"],
    "Pharmacologie",
    "Type B : bizarre, imprévisible.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Prévisible, dose-dépendant", "Allergique", "Génétique rare", "Imprévisible")))
C(Carte("v70-325-11", "325-02", "sante-publique", "Iatrogénie", "unique", 7,
    "Iatrogénie : quelle part serait évitable ?",
    ["Près de la moitié"],
    ["Études ENEIS", "Sujet âgé"],
    "Santé publique",
    "Conciliation médicamenteuse.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+Près de la moitié", "1 %", "10 %", "La totalité")))
C(Carte("v70-325-12", "325-02", "sante-publique", "Iatrogénie", "unique", 7,
    "Matériovigilance : que surveille-t-elle ?",
    ["Dispositifs médicaux"],
    ["Prothèses, pompes, stimulateurs", "ANSM"],
    "Santé publique",
    "Déclaration sans délai si grave.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+Dispositifs médicaux", "Médicaments", "Dons d’organes", "Produits sanguins")))
C(Carte("v70-325-13", "325-10", "sante-publique", "Pharmacovigilance", "unique", 7,
    "Défaut de qualité d’un médicament sans effet clinique : à qui le signaler ?",
    ["ANSM"],
    ["Lot conservé", "Retrait possible"],
    "Acteur",
    "Signalement par le pharmacien le plus souvent.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+ANSM", "Agence de la biomédecine", "CNIL", "Santé publique France")))
C(Carte("v70-325-14", "325-11", "sante-publique", "Addictovigilance", "unique", 7,
    "Addictovigilance : dans quel délai déclarer un cas grave d’abus ?",
    ["Sans délai"],
    ["CEIP-A", "Professionnel de santé"],
    "Santé publique",
    "Produit illicite ou médicament.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Sans délai", "Sous 1 mois", "Sous 6 mois", "Après l’autopsie")))
C(Carte("v70-325-15", "325-16", "sante-publique", "Erreur médicamenteuse", "unique", 7,
    "« Never event » : exemple médicamenteux ?",
    ["Potassium concentré en IV directe"],
    ["Évitable et grave", "Liste nationale"],
    "Santé publique",
    "Dilution obligatoire.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+Potassium concentré en IV directe", "Retard de cinq minutes", "Boîte entamée", "Générique substitué")))
C(Carte("v70-325-16", "325-16", "sante-publique", "Erreur médicamenteuse", "unique", 7,
    "Erreur interceptée avant le patient : quel nom ?",
    ["Presque accident"],
    ["À déclarer en interne", "Source de progrès"],
    "Santé publique",
    "Near miss.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+Presque accident", "Accident grave", "Infection associée", "Faute pénale")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-325-17", "325-04", "sante-publique", "Circuit du médicament", "unique", 7,
    "Règle des 5 B : quel « B » manque : patient, médicament, dose, moment ?",
    ["Bonne voie"],
    ["Administration infirmière", "Prévention des erreurs"],
    "Santé publique",
    "Et traçabilité.",
    ("HAS · Outils de sécurisation et d’auto-évaluation de l’administration des médicaments ; prévention de la iatrogénie chez le sujet âgé", "https://www.has-sante.fr"), saisie=unique("+Bonne voie", "Bon prix", "Bon laboratoire", "Bon emballage")))
C(Carte("v70-325-18", "325-04", "sante-publique", "Circuit du médicament", "unique", 7,
    "Potassium concentré injectable : quelle règle de stockage ?",
    ["Hors des chariots, à part"],
    ["Jamais en IV directe", "Médicament à risque"],
    "Santé publique",
    "Never event.",
    ("HAS · Outils de sécurisation et d’auto-évaluation de l’administration des médicaments ; prévention de la iatrogénie chez le sujet âgé", "https://www.has-sante.fr"), saisie=unique("+Hors des chariots, à part", "Avec les autres ampoules", "Au réfrigérateur ouvert", "Sur le guéridon de réanimation")))
C(Carte("v70-325-19", "325-09", "sante-publique", "Imputabilité", "unique", 7,
    "Effet qui disparaît à l’arrêt du médicament : quel critère d’imputabilité ?",
    ["Chronologique"],
    ["Dechallenge", "Avec le délai et la réintroduction"],
    "Santé publique",
    "Sémiologique : tableau clinique.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+Chronologique", "Bibliographique", "Économique", "Juridique")))
C(Carte("v70-325-20", "325-21", "sante-publique", "ONIAM", "unique", 7,
    "Quelle commission examine une demande d’indemnisation amiable ?",
    ["CCI"],
    ["Avis en 6 mois", "Expertise gratuite"],
    "Acteur",
    "Puis offre sous 4 mois.",
    ("ONIAM · Indemnisation des accidents médicaux", "https://www.oniam.fr"), saisie=unique("+CCI", "CDOM", "CRUQ", "CPP")))
C(Carte("v71-325-01", "325-05", "mecanismes", "Effet de type B", "unique", 7,
    "Effet indésirable de type B : quelle caractéristique le distingue du type A ?",
    ["Imprévisible et peu dose-dépendant"],
    ["Allergie", "Idiosyncrasie"],
    "Caractéristique",
    "Le type A découle de l’effet pharmacologique attendu et dépend de la dose. Le type B est immunoallergique ou idiosyncrasique.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+Imprévisible et peu dose-dépendant", "Lié à l’action pharmacologique", "Proportionnel à la dose", "Limité aux sujets âgés")))
C(Carte("v71-325-02", "325-05", "mecanismes", "Jus de pamplemousse", "unique", 7,
    "Jus de pamplemousse : quel cytochrome intestinal inhibe-t-il ?",
    ["CYP3A4"],
    ["Ciclosporine", "Simvastatine"],
    "Cytochrome",
    "L’inhibition augmente l’exposition à la simvastatine, à la ciclosporine, au tacrolimus et à certains inhibiteurs calciques.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+CYP3A4", "CYP2D6", "CYP1A2", "CYP2C19")))
C(Carte("v71-325-03", "325-05", "complications", "Macrolide et statine", "unique", 7,
    "Clarithromycine ajoutée à la simvastatine : quelle complication redouter ?",
    ["Rhabdomyolyse"],
    ["CPK élevées", "Inhibition enzymatique"],
    "Complication",
    "La clarithromycine inhibe le CYP3A4 et multiplie l’exposition à la simvastatine : association contre-indiquée, suspendre la statine.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+Rhabdomyolyse", "Hypoglycémie", "Thrombose veineuse", "Crise de goutte")))
C(Carte("v71-325-04", "325-05", "mecanismes", "Tamoxifène et paroxétine", "unique", 8,
    "Tamoxifène et paroxétine : quelle enzyme bloquée réduit l’effet anticancéreux ?",
    ["CYP2D6"],
    ["Défaut d’activation en endoxifène", "Préférer la venlafaxine"],
    "Enzyme",
    "Le tamoxifène est une prodrogue activée en endoxifène. La paroxétine et la fluoxétine bloquent cette étape.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+CYP2D6", "CYP3A5", "Xanthine oxydase", "Monoamine oxydase")))
C(Carte("v71-325-05", "325-05", "complications", "Allopurinol et azathioprine", "unique", 7,
    "Allopurinol ajouté à l’azathioprine : quel effet indésirable grave attendre ?",
    ["Aplasie médullaire"],
    ["Inhibition de la xanthine oxydase", "Hémogramme"],
    "Effet",
    "La 6-mercaptopurine n’est plus dégradée et s’accumule : association déconseillée, ou dose d’azathioprine réduite à un quart.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+Aplasie médullaire", "Fibrillation atriale", "Pancréatite lithiasique", "Surdité brusque")))
C(Carte("v71-325-06", "325-11", "sante-publique", "Enquêtes d’addictovigilance", "unique", 9,
    "Enquête DRAMES en addictovigilance : que recense-t-elle ?",
    ["Décès liés aux drogues"],
    ["Analyses toxicologiques", "CEIP-A"],
    "Objet",
    "Les experts toxicologues transmettent les cas. OPPIDUM étudie les usagers, OSIAP les ordonnances falsifiées.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Décès liés aux drogues", "Ventes d’alcool", "Ordonnances volées", "Cures de sevrage")))
C(Carte("v71-325-07", "325-11", "sante-publique", "Déclarer un abus", "unique", 5,
    "Usage détourné de tramadol : à quelle structure régionale le déclarer ?",
    ["CEIP-A"],
    ["Pharmacodépendance", "Déclaration obligatoire"],
    "Structure",
    "Les CRPV recueillent les effets indésirables des médicaments pris normalement.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+CEIP-A", "CRPV", "Centre antipoison", "CPAM")))
C(Carte("v71-325-08", "325-11", "sante-publique", "Ordonnances suspectes", "unique", 8,
    "Quelle enquête nationale recense les ordonnances falsifiées ?",
    ["OSIAP"],
    ["Pharmacies", "Médicaments détournés"],
    "Enquête",
    "OPPIDUM interroge les usagers de drogues, DRAMES analyse les décès.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+OSIAP", "DRAMES", "OPPIDUM", "EROPP")))
C(Carte("v71-325-09", "325-11", "sante-publique", "Décès toxiques", "unique", 8,
    "Analyses toxicologiques des morts par overdose : quelle enquête les rassemble ?",
    ["DRAMES"],
    ["Méthadone, héroïne, cocaïne", "Addictovigilance"],
    "Enquête",
    "La méthadone y figure souvent en tête, d’où la diffusion de la naloxone.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+DRAMES", "OSIAP", "OPPIDUM", "ASOS")))
C(Carte("v71-325-10", "325-11", "sante-publique", "Produits surveillés", "unique", 6,
    "Quel type de substance relève du réseau d’addictovigilance ?",
    ["Psychoactives"],
    ["CEIP régionaux", "Abus, pharmacodépendance"],
    "Type",
    "Médicaments compris : prégabaline, tramadol, codéine.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Psychoactives", "Anticancéreuses", "Vaccinales", "Cosmétiques")))
C(Carte("v71-325-11", "325-11", "sante-publique", "Signaler un abus", "unique", 4,
    "Un abus de médicament aux conséquences graves : quand le signaler ?",
    ["Sans délai"],
    ["Tout professionnel de santé", "CEIP"],
    "Moment",
    "Le portail national des signalements ou un simple appel suffit.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Sans délai", "Sous 6 mois", "En fin d’année", "Après jugement")))
C(Carte("v71-325-12", "325-10", "sante-publique", "Un doute suffit", "unique", 1,
    "Éruption sous un nouvel antibiotique, lien incertain : peut-on déjà déclarer ?",
    ["Simple suspicion suffit"],
    ["Portail en ligne", "CRPV"],
    "Règle",
    "C’est le CRPV qui évalue l’imputabilité.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+Simple suspicion suffit", "Preuve par réintroduction exigée", "Avis du fabricant exigé", "Deux cas semblables exigés")))
C(Carte("v71-325-13", "325-10", "sante-publique", "Un flacon trouble", "unique", 3,
    "Particules dans une ampoule injectable, personne n’est touché : quelle agence prévenir ?",
    ["ANSM"],
    ["Rappel de lot", "Pharmacien"],
    "Agence",
    "Elle peut retirer le lot du marché.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+ANSM", "HAS", "Santé publique France", "Anses")))
C(Carte("v71-325-14", "325-03", "mecanismes", "L’oubli aussi est une faute", "unique", 3,
    "Fibrillation atriale sans anticoagulant ni raison écrite, à 80 ans : quel défaut de prescription ?",
    ["Insuffisance de traitement"],
    ["Underuse", "Critères START"],
    "Défaut",
    "Les critères START repèrent ces oublis.",
    ("HAS · Outils de sécurisation et d’auto-évaluation de l’administration des médicaments ; prévention de la iatrogénie chez le sujet âgé", "https://www.has-sante.fr"), saisie=unique("+Insuffisance de traitement", "Excès de traitement", "Médicament mal choisi", "Interaction négligée")))
C(Carte("v71-325-15", "325-03", "sante-publique", "Une liste adaptée", "unique", 3,
    "Quelle liste française guide la déprescription après 75 ans ?",
    ["Liste de Laroche"],
    ["2007", "Médicaments inappropriés"],
    "Liste",
    "La liste de Beers est américaine.",
    ("HAS · Outils de sécurisation et d’auto-évaluation de l’administration des médicaments ; prévention de la iatrogénie chez le sujet âgé", "https://www.has-sante.fr"), saisie=unique("+Liste de Laroche", "Liste de Beers", "Liste I des substances vénéneuses", "Liste en sus")))
C(Carte("v71-325-16", "325-10", "sante-publique", "Quatre métiers obligés", "unique", 4,
    "Signaler au CRPV est un devoir légal : pour quelles professions ?",
    ["Médecins, dentistes, sages-femmes, pharmaciens"],
    ["Sans délai", "Les autres le peuvent"],
    "Professions",
    "Les autres soignants et les patients peuvent aussi déclarer.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+Médecins, dentistes, sages-femmes, pharmaciens", "Infirmiers, aides-soignants, ambulanciers", "Patients et leurs familles", "Directeurs d’hôpitaux et maires")))
C(Carte("v71-325-17", "325-17", "sante-publique", "Un événement inadmissible", "unique", 1,
    "Méthotrexate donné tous les jours au lieu d’une fois par semaine : quel terme anglais ?",
    ["Never event"],
    ["Liste officielle", "Évitable"],
    "Terme",
    "Une liste nationale en compte une douzaine.",
    ("HAS · Outils de sécurisation et d’auto-évaluation de l’administration des médicaments ; prévention de la iatrogénie chez le sujet âgé", "https://www.has-sante.fr"), saisie=unique("+Never event", "Near miss", "Second victim", "Burn-out")))
C(Carte("v71-325-18", "325-17", "sante-publique", "Une virgule mal placée", "unique", 2,
    "Dilution pédiatrique : quelle erreur de calcul est la plus redoutée ?",
    ["Facteur 10"],
    ["Virgule", "Double contrôle"],
    "Erreur",
    "Un double contrôle des calculs est recommandé.",
    ("HAS · Outils de sécurisation et d’auto-évaluation de l’administration des médicaments ; prévention de la iatrogénie chez le sujet âgé", "https://www.has-sante.fr"), saisie=unique("+Facteur 10", "Arrondi au milligramme", "Oubli du prénom", "Inversion des yeux")))
C(Carte("v71-325-19", "325-17", "sante-publique", "Deux listes à comparer", "unique", 1,
    "Domicile, urgences, service : quelle démarche évite les oublis de traitement au transfert ?",
    ["Conciliation médicamenteuse"],
    ["Trois sources", "Sortie aussi"],
    "Démarche",
    "Elle est utile à l’entrée, au transfert et à la sortie.",
    ("HAS · Outils de sécurisation et d’auto-évaluation de l’administration des médicaments ; prévention de la iatrogénie chez le sujet âgé", "https://www.has-sante.fr"), saisie=unique("+Conciliation médicamenteuse", "Revue de morbi-mortalité", "Éducation thérapeutique", "Pharmacovigilance")))
C(Carte("v71-325-20", "325-08", "sante-publique", "Le relais de la région", "unique", 1,
    "Effet indésirable suspecté : quel sigle désigne le centre de votre région ?",
    ["CRPV"],
    ["Trente et un centres", "Imputabilité"],
    "Organisme",
    "Il transmet ensuite à l’ANSM.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+CRPV", "CPAM", "CNIL", "ARS")))
C(Carte("v71-325-21", "325-14", "sante-publique", "Ne rien jeter", "unique", 2,
    "Pompe ou pacemaker en panne, explanté : que faire du dispositif ?",
    ["Le conserver pour expertise"],
    ["Matériovigilance", "Fabricant et ANSM"],
    "Conduite",
    "L’ANSM et le fabricant peuvent le demander.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+Le conserver pour expertise", "Le jeter aux déchets infectieux", "Le réimplanter", "Le rendre à la famille")))
C(Carte("v71-325-22", "325-14", "sante-publique", "Une carte à garder sur soi", "unique", 1,
    "Porteur d’une prothèse de hanche : où lire le modèle et le lot ?",
    ["Carte d’implant"],
    ["Remise au patient", "Rappel de lot"],
    "Document",
    "Elle sert en cas de rappel de lot.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+Carte d’implant", "Carte Vitale", "Carnet de vaccination", "Ordonnance de sortie")))
C(Carte("v71-325-23", "325-01", "sante-publique", "Le texte de référence", "unique", 2,
    "Effet signalé, attendu ou non : à quel texte officiel le compare-t-on ?",
    ["Résumé des caractéristiques du produit"],
    ["Annexe de l’AMM", "Rubrique 4.8"],
    "Texte",
    "Sa rubrique 4.8 liste les effets connus.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Résumé des caractéristiques du produit", "Notice de la boîte destinée au patient", "Avis de transparence", "Livret thérapeutique")))
C(Carte("v71-325-24", "325-01", "sante-publique", "Hors du cadre prévu", "unique", 2,
    "Mésusage, erreur de dose : relèvent-ils de la pharmacovigilance ?",
    ["Oui, toute utilisation compte"],
    ["Surdosage inclus", "Exposition professionnelle incluse"],
    "Réponse",
    "L’exposition professionnelle en fait aussi partie.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Oui, toute utilisation compte", "Non, seul l’emploi conforme à l’AMM", "Oui, mais après un décès", "Non, matériovigilance")))
C(Carte("v71-325-25", "325-01", "sante-publique", "Le doute suffit", "unique", 1,
    "Lien incertain entre médicament et éruption : quels effets signaler au CRPV ?",
    ["Tous ceux suspectés"],
    ["Sans preuve exigée", "Portail en ligne"],
    "Étendue",
    "C’est au centre régional d’évaluer l’imputabilité.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Tous ceux suspectés", "Seulement les effets démontrés", "Ceux de la notice", "Les mortels")))
C(Carte("v71-325-26", "325-01", "sante-publique", "Une ligne du formulaire", "unique", 2,
    "Décès, séquelle, malformation : quelle autre conséquence classe grave un effet indésirable ?",
    ["Hospitalisation"],
    ["Ou sa prolongation", "Pronostic vital engagé"],
    "Critère",
    "Sa prolongation compte également.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Hospitalisation", "Arrêt du traitement par le patient", "Plainte écrite", "Fatigue")))
C(Carte("v71-325-27", "325-01", "mecanismes", "Écrit dans le mode d’action", "unique", 2,
    "Hypoglycémie sous insuline, saignement sous AVK : quel caractère ont ces effets ?",
    ["Prévisible, dose-dépendant"],
    ["Baisser la posologie", "Type A"],
    "Caractère",
    "Réduire la posologie suffit souvent.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Prévisible, dose-dépendant", "Imprévisible, immuno-allergique", "Retardé, tératogène", "Rare, sans rapport avec la quantité")))
C(Carte("v71-325-28", "325-07", "etiologies", "La boîte à pharmacie d’abord", "unique", 1,
    "Désorientation brutale à 84 ans après une nouvelle ordonnance : quelle origine d’abord ?",
    ["Cause médicamenteuse"],
    ["Anticholinergiques, benzodiazépines", "Ordonnance à relire"],
    "Origine",
    "Anticholinergiques et benzodiazépines sont les premiers suspects.",
    ("HAS · Outils de sécurisation et d’auto-évaluation de l’administration des médicaments ; prévention de la iatrogénie chez le sujet âgé", "https://www.has-sante.fr"), saisie=unique("+Cause médicamenteuse", "Maladie d’Alzheimer", "Dépression", "Tumeur cérébrale")))
C(Carte("v71-325-29", "325-07", "biologie", "Avant la digoxine", "unique", 1,
    "Anticoagulant direct prescrit à 87 ans : quelle valeur calculer pour la dose ?",
    ["Clairance de la créatinine"],
    ["Formule de Cockcroft", "Poids et âge"],
    "Valeur",
    "Pour les AOD, on utilise encore la formule de Cockcroft.",
    ("HAS · Outils de sécurisation et d’auto-évaluation de l’administration des médicaments ; prévention de la iatrogénie chez le sujet âgé", "https://www.has-sante.fr"), saisie=unique("+Clairance de la créatinine", "Rapport albumine sur globuline", "Index de masse grasse", "Taux de prothrombine")))
C(Carte("v71-325-30", "325-15", "sante-publique", "Ni effet indésirable ni fatalité", "unique", 2,
    "Oubli, surdosage, mauvaise voie : quelle définition commune donner à ces erreurs ?",
    ["Écart non intentionnel évitable"],
    ["Avec ou sans dommage", "Toute étape du circuit"],
    "Définition",
    "Elle peut survenir à toute étape du circuit, avec ou sans dommage.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+Écart non intentionnel évitable", "Effet nocif à dose normale", "Acte malveillant", "Interaction imprévisible")))
C(Carte("v71-325-31", "325-15", "sante-publique", "Comparer les listes", "unique", 1,
    "Entrée à l’hôpital, bêtabloquant non reconduit : quelle démarche aurait évité cet oubli ?",
    ["Conciliation médicamenteuse"],
    ["Bilan de plusieurs sources", "Entrée, transfert, sortie"],
    "Outil",
    "On la refait au transfert et à la sortie.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+Conciliation médicamenteuse", "Dosage plasmatique", "Automédication encadrée", "Lecture du Vidal")))
C(Carte("v71-325-32", "325-15", "complications", "Un antimitotique mal placé", "unique", 3,
    "Seringue de vincristine préparée à côté d’une ponction lombaire : quel accident redouter ?",
    ["Injection intrathécale"],
    ["Issue presque toujours fatale", "Poche plutôt que seringue"],
    "Erreur",
    "On la prépare en poche pour éviter la confusion.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+Injection intrathécale", "Prise orale", "Perfusion trop lente", "Patch oublié")))
C(Carte("v71-325-33", "325-15", "complications", "Une fois par semaine seulement", "unique", 1,
    "Pancytopénie et mucite sous 10 mg de méthotrexate : quelle erreur de rythme suspecter ?",
    ["Prise quotidienne, au lieu d’hebdomadaire"],
    ["Jour écrit en toutes lettres", "Acide folique en antidote"],
    "Erreur",
    "On écrit le jour de prise en toutes lettres.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+Prise quotidienne, au lieu d’hebdomadaire", "Prise mensuelle", "Oubli d’une semaine", "Prise au coucher")))
C(Carte("v71-325-34", "325-15", "sante-publique", "La bonne dose, le mauvais lit", "unique", 1,
    "Gélules de la chambre 8 avalées par l’occupant de la 9 : quel type d’erreur ?",
    ["Erreur de patient"],
    ["Identité non vérifiée", "Règle des 5 B"],
    "Type",
    "La règle des 5 B l’aurait évitée.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+Erreur de patient", "Erreur de voie", "Erreur de péremption", "Erreur de calcul")))
C(Carte("v71-325-35", "325-02", "sante-publique", "Un lit occupé par un comprimé", "unique", 2,
    "Sur cent entrées à l’hôpital, combien sont causées par un médicament ?",
    ["≈ 3 à 5 %"],
    ["Davantage chez le sujet âgé", "Anticoagulants en tête"],
    "Part",
    "Les anticoagulants sont les premiers en cause.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+≈ 3 à 5 %", "≈ 0,1 %", "≈ 20 à 25 %", "≈ 40 %")))
C(Carte("v71-325-36", "325-02", "sante-publique", "Plus âgé, plus exposé", "unique", 2,
    "Passé 65 ans, quelle part des séjours hospitaliers vient d’un traitement mal toléré ?",
    ["Plus de 10 %"],
    ["Polymédication", "Insuffisance rénale méconnue"],
    "Part",
    "La polymédication en est la cause principale.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+Plus de 10 %", "Moins de 1 %", "Environ 2 %", "Plus de 60 %")))
C(Carte("v71-325-37", "325-02", "sante-publique", "Ce qu’on aurait pu éviter", "unique", 2,
    "Accidents médicamenteux relus par des experts : quelle fraction aurait pu ne pas survenir ?",
    ["Près de la moitié"],
    ["Dose, interaction, surveillance", "Marge de progrès"],
    "Fraction",
    "Dose, interaction ou surveillance étaient en défaut.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+Près de la moitié", "Presque aucune", "Un sur vingt", "La quasi-totalité")))
C(Carte("v71-325-38", "325-02", "sante-publique", "Pompe, prothèse, pansement", "unique", 1,
    "Pompe à insuline qui se bloque : quelle vigilance alerter ?",
    ["Matériovigilance"],
    ["Dispositifs médicaux", "Déclaration à l’ANSM"],
    "Vigilance",
    "Elle concerne les dispositifs médicaux.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+Matériovigilance", "Pharmacovigilance", "Hémovigilance", "Cosmétovigilance")))
C(Carte("v71-325-39", "325-05", "mecanismes", "Impossible à prévoir", "unique", 2,
    "Bronchospasme à la première dose d’un antibiotique : que dire d’un tel effet de type B ?",
    ["Imprévisible et peu dose-dépendant"],
    ["Allergie, idiosyncrasie", "Rare mais grave"],
    "Caractéristique",
    "Le type A prolonge l’effet pharmacologique attendu.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+Imprévisible et peu dose-dépendant", "Prévisible et dose-dépendant", "Lié à l’arrêt brutal", "Lié au cumul sur des années")))
C(Carte("v71-325-40", "325-05", "mecanismes", "Un fruit au petit-déjeuner", "unique", 2,
    "Hausse des concentrations, ciclosporine aussi : quelle enzyme inhibée ?",
    ["CYP3A4"],
    ["Hausse des concentrations", "Ciclosporine aussi"],
    "Enzyme",
    "L’effet dure plus de 24 heures : espacer les prises ne suffit pas.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+CYP3A4", "CYP2C9", "CYP2D6", "Monoamine oxydase")))
C(Carte("v71-325-41", "325-05", "complications", "Des muscles qui fondent", "unique", 2,
    "Simvastatine plus macrolide, urines foncées et cuisses douloureuses : quel diagnostic ?",
    ["Rhabdomyolyse"],
    ["CPK très élevées", "Insuffisance rénale"],
    "Diagnostic",
    "On suspend la statine le temps de l’antibiotique.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+Rhabdomyolyse", "Goutte", "Neuropathie", "Ostéoporose")))
C(Carte("v71-325-42", "325-05", "mecanismes", "Une prodrogue mal activée", "unique", 3,
    "Bouffées de chaleur sous tamoxifène, antidépresseur ajouté : quelle enzyme ne doit pas être inhibée ?",
    ["CYP2D6"],
    ["Endoxifène", "Préférer la venlafaxine"],
    "Enzyme",
    "La codéine dépend de la même enzyme pour devenir morphine.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+CYP2D6", "CYP3A5", "CYP2C19", "Aromatase")))
C(Carte("v71-325-43", "325-05", "complications", "Une goutte de trop", "unique", 3,
    "Azathioprine plus inhibiteur de la xanthine oxydase : que va montrer l’hémogramme ?",
    ["Aplasie médullaire"],
    ["6-mercaptopurine accumulée", "Dose à réduire des trois quarts"],
    "Danger",
    "On évite l’association ou l’on surveille la NFS de très près.",
    ("Collège national de pharmacologie médicale · Référentiel de pharmacologie, item 325", "https://pharmacomedicale.org"), saisie=unique("+Aplasie médullaire", "Polyglobulie", "Hyperéosinophilie", "Thrombocytose")))
C(Carte("v71-325-44", "325-11", "sante-publique", "Cathinones et compagnie", "unique", 3,
    "Addictovigilance : quelles molécules récentes surveille-t-elle particulièrement ?",
    ["Les nouveaux produits de synthèse"],
    ["3-MMC", "Vente en ligne"],
    "Molécules",
    "Elle peut mener au classement comme stupéfiant.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Les nouveaux produits de synthèse", "Les édulcorants", "Les pesticides agricoles", "Les nouveaux vaccins")))
C(Carte("v71-325-45", "325-11", "sante-publique", "L’ordonnance trafiquée", "unique", 2,
    "Addictovigilance : quel document suspect le pharmacien doit-il signaler ?",
    ["Les ordonnances falsifiées"],
    ["OSIAP", "CEIP-A"],
    "Document",
    "L’enquête OSIAP repose sur ces signalements.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Les ordonnances falsifiées", "Les ordonnances périmées de lunettes", "Les certificats de sport", "Les notices traduites")))
C(Carte("v71-325-46", "325-16", "complications", "L’ampoule interdite", "unique", 7,
    "Événement qui ne devrait jamais arriver : lequel concerne un électrolyte ?",
    ["Du potassium concentré en IV directe"],
    ["Arrêt cardiaque", "Dilution obligatoire"],
    "Événement",
    "Les ampoules doivent être rangées à part et étiquetées.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+Du potassium concentré en IV directe", "Du glucosé en perfusion lente", "Du sodium en gélules", "Du magnésium oral")))
C(Carte("v71-325-47", "325-16", "sante-publique", "Ouf, rattrapé", "unique", 6,
    "Mauvaise poche repérée au contrôle ultime, rien n’est passé : comment classer ?",
    ["En presque accident"],
    ["Déclaration", "Retour d’expérience"],
    "Classement",
    "Il est très utile à analyser, car plus fréquent que l’accident.",
    ("ANSM · Déclarer un effet indésirable ; guichet erreurs médicamenteuses", "https://ansm.sante.fr"), saisie=unique("+En presque accident", "En événement indésirable grave", "En aléa thérapeutique", "En infection associée aux soins")))
C(Carte("v71-325-48", "325-11", "sante-publique", "Un registre de médecins légistes", "unique", 9,
    "Enquête des toxicologues experts, sigle DRAMES : quel sujet ?",
    ["Décès liés aux drogues"],
    ["Réseau d’addictovigilance", "Méthadone"],
    "Sujet",
    "Elle repose sur le volontariat des laboratoires.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+Décès liés aux drogues", "Ventes de psychotropes", "Ordonnances falsifiées", "Accidents domestiques de l’enfant")))
C(Carte("v71-325-49", "325-11", "sante-publique", "Un nom de théâtre", "unique", 8,
    "Overdoses mortelles : quel dispositif français collecte les résultats des toxicologues ?",
    ["DRAMES"],
    ["CEIP de Grenoble", "Experts judiciaires"],
    "Dispositif",
    "Les opioïdes, la cocaïne et la méthadone y dominent.",
    ("Code de la santé publique, articles R5121-150 et suivants (pharmacovigilance), R5132-97 et suivants (addictovigilance), R5212-1 et suivants (matériovigilance)", "https://www.legifrance.gouv.fr"), saisie=unique("+DRAMES", "OPPIDUM", "OSIAP", "SINTES")))
C(Carte("v71-325-50", "325-17", "prises-en-charge", "Cinq vérifications", "unique", 6,
    "Au chevet, seringue en main : quelles cinq vérifications ?",
    ["Patient, médicament, dose, voie, moment"],
    ["Bracelet", "Lecture à voix haute"],
    "Vérifications",
    "La traçabilité immédiate est la sixième règle.",
    ("HAS · Outils de sécurisation et d’auto-évaluation de l’administration des médicaments ; prévention de la iatrogénie chez le sujet âgé", "https://www.has-sante.fr"), saisie=unique("+Patient, médicament, dose, voie, moment", "Nom, âge, sexe, poids, taille", "Lot, date, prix, marque, notice", "Allergie, groupe, étage, lit, service")))
C(Carte("v71-325-51", "325-20", "sante-publique", "Sans chiffre ni durée", "unique", 4,
    "Aléa thérapeutique : quel critère ouvre l’ONIAM hors taux et arrêt de travail ?",
    ["Troubles particulièrement graves"],
    ["Conditions d’existence", "Titre exceptionnel"],
    "Critère",
    "Le déficit permanent doit sinon dépasser 24 %.",
    ("ONIAM · Indemnisation des accidents médicaux", "https://www.oniam.fr"), saisie=unique("+Troubles particulièrement graves", "Douleur d’une semaine", "Cicatrice visible", "Séjour prolongé d’un jour")))
