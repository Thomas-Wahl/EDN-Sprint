"""Item 196 · Polyarthrite rhumatoïde."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

COFER = ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org")
SFR = ("Société française de rhumatologie · Recommandations pour la prise en charge de la polyarthrite rhumatoïde, 2024", "https://sfr.larhumatologie.fr")
EULAR = ("EULAR · Recommendations for the management of rheumatoid arthritis, 2022 update, Ann Rheum Dis 2023", "https://doi.org/10.1136/ard-2022-223356")
ACR = ("ACR/EULAR · 2010 rheumatoid arthritis classification criteria, Ann Rheum Dis 2010", "https://doi.org/10.1136/ard.2010.138461")

LOT = Lot(items=[196], theme={196: "rhumato"}, icone={196: "joint"}, etiquette={196: "Polyarthrite rhumatoïde"})
C = LOT.cartes.append

C(Carte("polyr-epid", "196-01", "sante-publique", "Épidémiologie de la PR", "truefalse", 2,
    "Épidémiologie de la polyarthrite rhumatoïde : vrai ou faux ?",
    ["Prévalence 0,3-0,5 %, 3 femmes pour 1 homme, début vers 50 ans"],
    ["Rhumatisme inflammatoire", "Femme"],
    "Épidémiologie",
    "La polyarthrite rhumatoïde est le plus fréquent des rhumatismes inflammatoires chroniques : prévalence de 0,3 à 0,5 % en France, trois femmes pour un homme, début le plus souvent entre 40 et 60 ans. Elle réduit l’espérance de vie (risque cardiovasculaire et infectieux accru).",
    COFER, saisie=vrai_faux("V C’est le rhumatisme inflammatoire chronique le plus fréquent | C’est un rhumatisme inflammatoire rare", "V Elle touche trois femmes pour un homme | Elle touche trois hommes pour une femme", "F Elle débute surtout avant 20 ans | Elle débute surtout entre 40 et 60 ans", "V Elle augmente le risque cardiovasculaire | Elle diminue le risque cardiovasculaire")))
C(Carte("polyr-physio", "196-02", "mecanismes", "Physiopathologie de la PR", "multi", 2,
    "Éléments de la physiopathologie de la polyarthrite rhumatoïde ?",
    ["HLA-DRB1, tabac, citrullination, ACPA, pannus, TNF et IL-6"],
    ["Terrain génétique", "Synovite"],
    "Mécanisme",
    "Terrain génétique (allèles HLA-DRB1 porteurs de l’épitope partagé) et facteurs environnementaux (tabac, parodontite à Porphyromonas gingivalis) favorisent la citrullination de protéines et la production d’anticorps anti-protéines citrullinées, des années avant les signes. La synovite, infiltrée de lymphocytes T et B et de macrophages, forme un pannus qui détruit cartilage et os sous l’effet des cytokines (TNF alpha, IL-6, IL-1).",
    COFER, saisie=multiple("+Allèles HLA-DRB1 de l’épitope partagé", "+Tabagisme", "+Anticorps anti-protéines citrullinées", "Cristaux de pyrophosphate", "Dépôts de cristaux d’urate", "Allèle HLA-B27")))
C(Carte("polyr-clinique", "196-03", "signes", "Polyarthrite débutante", "multi", 1,
    "Signes évocateurs d’une polyarthrite rhumatoïde débutante ?",
    ["Polyarthrite bilatérale symétrique des MCP, IPP, poignets ; raideur matinale"],
    ["Interphalangiennes distales épargnées", "Compression latérale"],
    "Clinique",
    "Polyarthrite bilatérale, symétrique et distale touchant poignets, métacarpophalangiennes (2e et 3e) et interphalangiennes proximales, avec gonflements fusiformes ; métatarsophalangiennes (squeeze test douloureux). Horaire inflammatoire : raideur matinale de plus de 30 minutes, réveils nocturnes. Les interphalangiennes distales sont épargnées.",
    COFER, saisie=multiple("+Atteinte des métacarpophalangiennes", "+Atteinte bilatérale et symétrique", "Dérouillage matinal bref", "+Squeeze test douloureux", "Atteinte élective des interphalangiennes distales", "Douleur mécanique du soir")))
C(Carte("polyr-criteres", "196-03", "scores", "Critères ACR/EULAR 2010", "multi", 2,
    "Domaines des critères de classification ACR/EULAR 2010 ?",
    ["Articulations, sérologie, inflammation, durée ≥ 6 semaines"],
    ["Score sur 10", "Au moins 6"],
    "Critères",
    "Applicables devant au moins une synovite clinique non expliquée par une autre maladie : nombre et type d’articulations atteintes (0 à 5 points), sérologie FR et ACPA (0 à 3), CRP ou VS (0 à 1), durée des symptômes au moins 6 semaines (0 à 1). Un score d’au moins 6 sur 10 classe en polyarthrite rhumatoïde. Des érosions typiques suffisent aussi.",
    ACR, saisie=multiple("+Nombre et type d’articulations atteintes", "+Facteur rhumatoïde et ACPA", "+CRP ou VS", "Durée d’au moins 6 jours", "Nodules rhumatoïdes", "Atteinte radiographique")))
C(Carte("polyr-seuil", "196-03", "scores", "Seuil ACR/EULAR", "slider", 2,
    "Score ACR/EULAR 2010 classant en polyarthrite rhumatoïde (sur 10) ?",
    ["Au moins 6"],
    ["Quatre domaines", "Synovite"],
    "Score",
    "Les critères ACR/EULAR 2010 classent en polyarthrite rhumatoïde un patient ayant au moins une synovite et un score d’au moins 6 sur 10. Ils permettent un diagnostic précoce, avant les érosions, contrairement aux anciens critères ACR 1987.",
    ACR, saisie=curseur("Score (sur 10)", 6, 0, 10, 1, "points")))
C(Carte("polyr-bio", "196-04", "biologie", "Examens biologiques", "multi", 1,
    "Examens biologiques devant une suspicion de polyarthrite rhumatoïde ?",
    ["VS, CRP, NFS, FR, ACPA, anticorps antinucléaires"],
    ["Diagnostic différentiel", "Bilan pré-thérapeutique"],
    "Biologie",
    "Bilan initial : VS et CRP, hémogramme, facteur rhumatoïde, anticorps anti-peptides citrullinés (anti-CCP), anticorps antinucléaires (diagnostic différentiel), transaminases, créatinine, bandelette urinaire, sérologies des hépatites B et C et du VIH (différentiel et avant traitement). Ponction articulaire si épanchement accessible : liquide inflammatoire, sans cristaux ni germe.",
    COFER, saisie=multiple("+Anticorps anti-CCP", "+Facteur rhumatoïde", "+CRP", "Anticorps anti-mitochondries", "Uricémie", "HLA-B27")))
C(Carte("polyr-acpa", "196-04", "biologie", "ACPA et facteur rhumatoïde", "sort", 2,
    "ACPA ou facteur rhumatoïde ?",
    ["ACPA : très spécifiques, précoces, pronostiques ; FR : peu spécifique"],
    ["Spécificité", "Sujet âgé"],
    "Anticorps",
    "Les anticorps anti-protéines citrullinées (anti-CCP) ont une spécificité d’environ 95 %, apparaissent précocement, parfois avant les signes, et sont associés à une forme érosive. Le facteur rhumatoïde est moins spécifique : présent dans le Sjögren, le lupus, la cryoglobulinémie, l’hépatite C, l’endocardite et chez le sujet âgé sain.",
    COFER, saisie=tri("ACPA", "Facteur rhumatoïde", a=["Spécificité d’environ 95 %", "Présents avant les premiers signes"], b=["Fréquent dans l’hépatite C", "Présent chez des sujets âgés sains", "Présent dans le syndrome de Sjögren"])))
C(Carte("polyr-imagerie", "196-12", "imagerie", "Imagerie initiale", "multi", 2,
    "Imagerie initiale devant une polyarthrite rhumatoïde suspectée ?",
    ["Radiographies mains, poignets, pieds de face, thorax ; échographie si doute"],
    ["Érosions", "Doute clinique"],
    "Imagerie",
    "Radiographies des mains et poignets de face et des pieds de face et trois quarts (érosions souvent d’abord sur la 5e métatarsophalangienne), radiographie thoracique (différentiel, avant traitement), radiographies de toute articulation symptomatique. Échographie avec doppler si doute sur une synovite clinique ou pour rechercher des érosions ; IRM rarement.",
    COFER, saisie=multiple("+Radiographies des mains et poignets", "+Radiographies des pieds", "Scanner abdominal", "+Échographie si doute sur une synovite", "Scintigraphie osseuse", "IRM du rachis cervical")))
C(Carte("polyr-das28", "196-05", "scores", "Activité de la PR", "match", 2,
    "Associe chaque valeur de DAS28 au niveau d’activité.",
    ["< 2,6 : rémission ; ≤ 3,2 : faible ; 3,2-5,1 : modérée ; > 5,1 : forte"],
    ["28 articulations", "VS ou CRP"],
    "DAS28",
    "Le DAS28 associe le nombre d’articulations douloureuses et gonflées (sur 28), la VS ou la CRP et l’appréciation globale du patient. Rémission : moins de 2,6 ; activité faible : jusqu’à 3,2 ; modérée : de 3,2 à 5,1 ; forte : plus de 5,1. Le retentissement fonctionnel se mesure par le HAQ.",
    SFR, saisie=appariement(("DAS28 à 2,1", "Rémission"), ("DAS28 à 3,0", "Activité faible"), ("DAS28 à 4,2", "Activité modérée"), ("DAS28 à 5,8", "Activité forte"))))
C(Carte("polyr-suivi", "196-06", "prises-en-charge", "Suivi de la PR", "truefalse", 2,
    "Suivi d’une polyarthrite rhumatoïde : vrai ou faux ?",
    ["DAS28 tous les 1 à 3 mois jusqu’à la cible, radiographies annuelles, tolérance, comorbidités"],
    ["Treat to target", "Méthotrexate"],
    "Suivi",
    "Stratégie « treat to target » : évaluation de l’activité (DAS28) tous les 1 à 3 mois jusqu’à la rémission, puis tous les 3 à 6 mois. Radiographies des mains et pieds chaque année les premières années. Surveillance de la tolérance (hémogramme, transaminases, créatinine sous méthotrexate). Dépistage des comorbidités : risque cardiovasculaire, ostéoporose, infections et vaccinations, cancers.",
    SFR, saisie=vrai_faux("V L’activité est mesurée tous les 1 à 3 mois jusqu’à la cible | L’activité n’est mesurée qu’une fois par an", "V Le risque cardiovasculaire est pris en charge | Le risque cardiovasculaire est ignoré", "F Les radiographies ne sont faites qu’au diagnostic | Les radiographies sont répétées pendant le suivi", "F La surveillance biologique du méthotrexate est inutile | La surveillance biologique du méthotrexate est indispensable")))
C(Carte("polyr-diff", "196-07", "maladies", "Diagnostics différentiels", "match", 2,
    "Associe chaque tableau au diagnostic différentiel de la PR.",
    ["Parvovirus : polyarthrite aiguë transitoire ; IPD : rhumatisme psoriasique ; ceintures après 65 ans : PPR"],
    ["Polyarthrite", "Interrogatoire"],
    "Différentiel",
    "Polyarthrite aiguë après contact avec un enfant malade : parvovirus B19 (ou hépatites B et C, rubéole, chikungunya). Atteinte des interphalangiennes distales et dactylite : rhumatisme psoriasique. Douleurs des ceintures après 65 ans avec syndrome inflammatoire : pseudo-polyarthrite rhizomélique. Atteinte articulaire avec photosensibilité, cytopénie et anticorps anti-ADN : lupus. Nodosités d’Heberden et Bouchard sans inflammation : arthrose digitale.",
    COFER, saisie=appariement(("Polyarthrite aiguë après contact avec un enfant malade", "Parvovirus B19"), ("Atteinte des interphalangiennes distales et dactylite", "Rhumatisme psoriasique"), ("Douleurs des ceintures après 65 ans", "Pseudo-polyarthrite rhizomélique"), ("Photosensibilité et anticorps anti-ADN", "Lupus systémique"), ("Nodosités d’Heberden sans inflammation", "Arthrose digitale"))))
C(Carte("polyr-mtx", "196-08", "medicaments", "Traitement de fond de première ligne", "single", 1,
    "Traitement de fond de première intention de la polyarthrite rhumatoïde ?",
    ["Méthotrexate"],
    ["Une fois par semaine", "Acide folique"],
    "Première ligne",
    "Le méthotrexate est le traitement de fond de référence, débuté dès le diagnostic : une prise par semaine (environ 0,3 mg/kg, soit 15 à 25 mg), avec acide folique à distance. Alternatives en cas de contre-indication : léflunomide, sulfasalazine. L’hydroxychloroquine est réservée aux formes peu actives en association.",
    EULAR, saisie=unique("+Méthotrexate", "Anti-TNF alpha", "Corticothérapie au long cours", "Hydroxychloroquine")))
C(Carte("polyr-mtx-pratique", "196-08", "medicaments", "Méthotrexate en pratique", "truefalse", 2,
    "Méthotrexate dans la PR : vrai ou faux ?",
    ["Hebdomadaire, acide folique, contraception, surveillance NFS, ALAT, créatinine"],
    ["Tératogène", "Erreur de prise quotidienne"],
    "Méthotrexate",
    "Méthotrexate : prise hebdomadaire (une prise quotidienne par erreur peut être mortelle), supplémentation en acide folique, contraception efficace (tératogène, arrêt avant une grossesse), pas d’alcool, surveillance de l’hémogramme, des transaminases et de la créatinine. Contre-indications : insuffisance rénale sévère, hépatopathie, grossesse. Effets graves : cytopénies, hépatotoxicité, pneumopathie d’hypersensibilité.",
    EULAR, saisie=vrai_faux("V La prise est hebdomadaire | La prise est quotidienne", "V Une contraception efficace est nécessaire | La contraception est inutile", "F Le méthotrexate se prend chaque jour | Le méthotrexate se prend une fois par semaine", "V Une toux fébrile fait évoquer une pneumopathie | Une toux fébrile est banale sous méthotrexate")))
C(Carte("polyr-strategie", "196-08", "prises-en-charge", "Stratégie thérapeutique", "order", 2,
    "Classe les étapes de la stratégie de traitement de la PR.",
    ["Méthotrexate ± corticoïdes courts, réévaluation à 3-6 mois, ciblée biologique ou JAK"],
    ["Treat to target", "Échec"],
    "Stratégie",
    "Méthotrexate dès le diagnostic, avec corticothérapie à faible dose de courte durée en pont (sevrage en 3 à 6 mois). Réévaluation : amélioration attendue à 3 mois, objectif atteint à 6 mois. En cas d’échec avec facteurs de mauvais pronostic : ajout d’un traitement de fond biologique (anti-TNF, tocilizumab, abatacept, rituximab) ou d’un inhibiteur de JAK ; sinon, autre traitement de fond conventionnel.",
    EULAR, saisie=ordre("Méthotrexate et corticoïdes de courte durée", "Réévaluation de l’activité à 3 mois", "Constat d’échec à 6 mois", "Ajout d’une biothérapie ou d’un anti-JAK")))
C(Carte("polyr-non-pharma", "196-08", "prises-en-charge", "Prise en charge non pharmacologique", "multi", 1,
    "Mesures non pharmacologiques dans la polyarthrite rhumatoïde ?",
    ["Éducation, activité physique, ergothérapie, orthèses, arrêt du tabac"],
    ["Pluridisciplinaire", "ALD"],
    "Non médicamenteux",
    "Prise en charge pluridisciplinaire : éducation thérapeutique, activité physique adaptée, kinésithérapie, ergothérapie (aides techniques, économie articulaire), orthèses de repos et de fonction, podologie (semelles), arrêt du tabac, prise en charge psychologique et sociale, ALD. Infiltrations et synovectomies pour une articulation rebelle, chirurgie en cas de destruction.",
    SFR, saisie=multiple("+Éducation thérapeutique", "+Activité physique adaptée", "+Ergothérapie et orthèses", "Repos prolongé", "Repos strict au lit", "Régime sans gluten")))
C(Carte("polyr-biotherapie", "196-08", "medicaments", "Avant une biothérapie", "multi", 2,
    "Bilan avant une biothérapie dans la PR ?",
    ["Tuberculose latente, hépatites B et C, VIH, vaccinations à jour"],
    ["Immunosuppression", "Vaccins vivants"],
    "Bilan",
    "Avant une biothérapie : recherche d’une tuberculose latente (test IGRA, radiographie thoracique), sérologies des hépatites B et C et du VIH, mise à jour des vaccinations (pneumocoque, grippe, COVID-19, zona inactivé ; vaccins vivants avant le traitement et contre-indiqués pendant), recherche de foyers infectieux et d’antécédents de cancer ou d’insuffisance cardiaque (anti-TNF).",
    SFR, saisie=multiple("+Recherche de tuberculose latente", "+Sérologie de l’hépatite B", "+Mise à jour des vaccinations", "Densitométrie osseuse", "Vaccin vivant pendant le traitement", "Ostéodensitométrie")))
C(Carte("polyr-ancien", "196-08", "prises-en-charge", "Ancienne règle ou règle actuelle", "sort", 3,
    "Ancienne règle ou règle actuelle ?",
    ["Ancienne : critères 1987, escalade lente, anti-JAK sans réserve ; actuelle : précoce, ciblée"],
    ["Recommandations révisées", "Agence européenne"],
    "Époque",
    "Les critères ACR 1987 exigeaient souvent des érosions ; ceux de 2010 permettent un diagnostic précoce. L’ancienne stratégie pyramidale (traitements successifs lents) a laissé place au traitement de fond précoce avec objectif de rémission. Depuis la réévaluation de l’Agence européenne du médicament (2023), les inhibiteurs de JAK ne sont utilisés après 65 ans, chez le fumeur ou en cas de risque cardiovasculaire ou thrombotique que faute d’alternative.",
    EULAR, saisie=tri("Ancienne règle", "Règle actuelle", a=["Critères ACR 1987 exigeant souvent des érosions", "Traitement de fond après plusieurs mois d’AINS", "Anti-JAK sans restriction d’âge"], b=["Critères ACR/EULAR 2010", "Méthotrexate dès le diagnostic", "Anti-JAK évités après 65 ans si alternative"])))
C(Carte("polyr-main", "196-09", "signes", "Main rhumatoïde", "multi", 1,
    "Déformations de la main rhumatoïde à la phase d’état ?",
    ["Coup de vent cubital, col de cygne, boutonnière, pouce en Z"],
    ["Photographie", "Amyotrophie interosseuse"],
    "Déformation",
    "Main rhumatoïde : déviation cubitale des doigts en coup de vent, doigts en col de cygne ou en boutonnière, pouce en Z, tuméfaction du dos du poignet (ténosynovite des extenseurs, aspect en dos de chameau), saillie de la styloïde ulnaire en touche de piano, amyotrophie des interosseux. Les interphalangiennes distales restent épargnées.",
    COFER, saisie=multiple("+Déviation cubitale en coup de vent", "+Doigt en col de cygne", "Doigt en marteau", "+Pouce en Z", "Nodosités d’Heberden", "Doigt en saucisse")))
C(Carte("polyr-pied", "196-09", "signes", "Pied rhumatoïde", "multi", 2,
    "Déformations du pied rhumatoïde ?",
    ["Avant-pied plat triangulaire, hallux valgus, griffes d’orteils, durillons"],
    ["Photographie", "Podologie"],
    "Pied",
    "Avant-pied rhumatoïde : affaissement de l’arche antérieure (avant-pied plat triangulaire), hallux valgus, quintus varus, orteils en griffe, subluxations plantaires des têtes métatarsiennes avec durillons et risque d’ulcération. Arrière-pied en valgus. Orthèses plantaires et chaussage adapté.",
    COFER, saisie=multiple("+Avant-pied plat triangulaire", "+Hallux valgus", "Orteils en éventail", "+Durillons plantaires", "Tophus de l’hallux", "Pied creux de Friedreich")))
C(Carte("polyr-radio", "196-10", "imagerie", "Radiographie de la PR", "multi", 2,
    "Signes radiographiques de PR sur les mains et l’avant-pied ?",
    ["Érosions, pincement global, déminéralisation épiphysaire"],
    ["5e métatarsophalangienne", "Pas d’ostéophyte"],
    "Radiographie",
    "Radiographie : déminéralisation épiphysaire en bande, érosions marginales (géodes) des métacarpophalangiennes, de la styloïde ulnaire et précocement de la 5e tête métatarsienne, pincement articulaire global, puis carpite fusionnante et luxations. Pas d’ostéophyte ni de condensation, à la différence de l’arthrose.",
    COFER, saisie=multiple("+Érosions marginales", "+Pincement articulaire global", "+Déminéralisation épiphysaire", "Atteinte de la 1re tête métatarsienne", "Ostéophytes marginaux", "Condensation sous-chondrale")))
C(Carte("polyr-nodules", "196-11", "signes", "Nodules rhumatoïdes", "truefalse", 1,
    "Nodules rhumatoïdes : vrai ou faux ?",
    ["Sous-cutanés, fermes, indolores, face postérieure du coude, FR positif"],
    ["Photographie", "Manifestation extra-articulaire"],
    "Nodule",
    "Les nodules rhumatoïdes sont des nodules sous-cutanés fermes, mobiles, indolores, siégeant sur les zones d’appui (face postérieure de l’avant-bras près du coude, doigts, tendon d’Achille). Présents dans 10 à 20 % des cas, ils s’associent aux formes séropositives et sévères ; le méthotrexate peut paradoxalement les favoriser (nodulose).",
    COFER, saisie=vrai_faux("V Ils siègent à la face postérieure du coude | Ils siègent à la face antérieure du genou", "V Ils sont indolores | Ils sont très douloureux", "F Ils signent une goutte associée | Ils ne signent pas une goutte associée", "V Ils s’associent aux formes séropositives | Ils s’associent aux formes séronégatives")))
C(Carte("polyr-extra", "196-11", "complications", "Atteintes extra-articulaires", "multi", 2,
    "Manifestations extra-articulaires de la polyarthrite rhumatoïde ?",
    ["Nodules, syndrome sec, pneumopathie interstitielle, vascularite, Felty"],
    ["Formes séropositives", "Poumon"],
    "Extra-articulaire",
    "Manifestations extra-articulaires, surtout dans les formes anciennes séropositives : nodules rhumatoïdes, syndrome sec (Sjögren secondaire), pneumopathie interstitielle diffuse, épisclérite et sclérite, vascularite rhumatoïde, syndrome de Felty (splénomégalie et neutropénie), amylose AA. Atteinte du rachis cervical (luxation atloïdo-axoïdienne) à rechercher avant une anesthésie.",
    COFER, saisie=multiple("+Syndrome sec", "+Pneumopathie interstitielle diffuse", "+Sclérite", "Glaucome aigu", "Uvéite antérieure aiguë HLA-B27", "Psoriasis")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "polyr-epid": "edn-196-sexe",
    "polyr-physio": "edn-196-synovite",
    "polyr-clinique": "edn-196-mcp",
    "polyr-bio": "edn-196-acpa",
    "polyr-das28": "edn-196-das28",
    "polyr-suivi": "edn-196-suivi",
    "polyr-diff": "edn-196-differentiel",
    "polyr-mtx": "edn-196-methotrexate",
    "polyr-imagerie": "edn-196-radiographies"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("polyr-v-acpa", "196-04", "biologie", "Examens de la polyarthrite rhumatoïde", "single", 5,
    "Polyarthrite débutante : auto-anticorps le plus spécifique de polyarthrite rhumatoïde ?",
    ["Anticorps anti-CCP"],
    ["Citrulline", "Pronostic", "Spécificité"],
    "Plus de 90 %",
    "Les anticorps anti-peptides citrullinés (ACPA, anti-CCP) sont très spécifiques (> 90 %) de polyarthrite rhumatoïde, précoces et de valeur pronostique. Le facteur rhumatoïde est moins spécifique (Sjögren, infections, sujet âgé). Bilan : VS, CRP, NFS, FR, ACPA, AAN, radiographies des mains, pieds et thorax.",
    COFER, saisie=unique("+Anticorps anti-CCP", "Facteur rhumatoïde IgM", "Anticorps antinucléaires", "Anticorps anti-ADN natif")))
C(Carte("polyr-w-ex1", "196-04", "biologie", "Examens de la polyarthrite rhumatoïde", "single", 6,
    "Auto-anticorps de la PR présent parfois des années avant les arthrites ?",
    ["Anti-CCP"],
    ["Peptides citrullinés", "Spécificité", "Pronostic"],
    "Anticorps spécifique",
    "Anticorps anti-peptides citrullinés (anti-CCP, ACPA) : spécificité > 95 %, présents parfois avant les signes cliniques, associés à une forme érosive. Le facteur rhumatoïde est moins spécifique.",
    COFER, saisie=unique("+Anti-CCP", "Anticorps antinucléaires", "ANCA", "Anticorps anti-ADN natif")))
C(Carte("polyr-w-ex2", "196-04", "biologie", "Examens de la polyarthrite rhumatoïde", "single", 6,
    "Liquide articulaire d’une PR : aspect habituel ?",
    ["Inflammatoire, sans cristaux"],
    ["Ponction", "Cellularité", "Polynucléaires"],
    "Analyse du liquide",
    "Liquide synovial de PR : inflammatoire (> 2 000 éléments/mm³, polynucléaires), stérile, sans cristaux. Liquide mécanique (< 1 000) dans l’arthrose.",
    COFER, saisie=unique("+Inflammatoire, sans cristaux", "Mécanique, pauvre en cellules", "Hémorragique", "Puriforme avec cocci à Gram positif")))
C(Carte("polyr-w-dg1", "196-03", "scores", "Diagnostic de la polyarthrite rhumatoïde", "single", 6,
    "Critères ACR/EULAR 2010 : durée des synovites rapportant un point ?",
    ["Au moins 6 semaines"],
    ["Domaine", "Score sur 10", "Durée"],
    "Seuil de durée",
    "ACR/EULAR 2010 : atteinte articulaire (0-5), sérologie FR/ACPA (0-3), CRP/VS (0-1), durée des symptômes ≥ 6 semaines (1). PR si score ≥ 6/10 avec au moins une synovite clinique.",
    ACR, saisie=unique("+Au moins 6 semaines", "Au moins 6 mois", "Au moins 2 semaines", "Au moins 1 an")))
C(Carte("polyr-w-dg2", "196-03", "signes", "Diagnostic de la polyarthrite rhumatoïde", "single", 6,
    "PR débutante : topographie articulaire typique ?",
    ["MCP et IPP bilatérales"],
    ["Symétrique", "Mains", "Poignets"],
    "Distribution",
    "PR débutante : polyarthrite bilatérale et symétrique des petites articulations (poignets, MCP, IPP, MTP), raideur matinale > 30 min, respect des IPD.",
    COFER, saisie=unique("+MCP et IPP bilatérales", "IPD des mains", "Hanche unilatérale", "Grosses articulations des membres inférieurs asymétriques")))
C(Carte("polyr-w-ph1", "196-09", "signes", "Main et pied de PR", "single", 6,
    "Main rhumatoïde : déformation en flexion de l’IPP, hyperextension de l’IPD ?",
    ["Doigt en boutonnière"],
    ["IPP", "Extenseur", "Bandelette"],
    "Déformation digitale",
    "Main rhumatoïde : coup de vent cubital, doigt en boutonnière (flexion IPP, extension IPD), col de cygne (extension IPP, flexion IPD), pouce en Z.",
    COFER, saisie=unique("+Doigt en boutonnière", "Doigt en col de cygne", "Pouce en Z", "Coup de vent cubital des doigts longs")))
C(Carte("polyr-w-ph2", "196-09", "signes", "Main et pied de PR", "single", 6,
    "Pied rhumatoïde : déformation caractéristique de l’avant-pied ?",
    ["Avant-pied plat triangulaire"],
    ["Durillons", "Orteils en griffe", "Hallux valgus"],
    "Avant-pied",
    "Pied rhumatoïde : avant-pied plat triangulaire, hallux valgus, orteils en griffe ou en marteau, durillons plantaires sous les têtes métatarsiennes, arrière-pied valgus.",
    COFER, saisie=unique("+Avant-pied plat triangulaire", "Pied creux", "Pied bot varus équin", "Pied de Charcot avec ulcère plantaire")))
C(Carte("polyr-w-nod1", "196-11", "signes", "Nodules rhumatoïdes", "single", 6,
    "Nodules rhumatoïdes : localisation la plus fréquente ?",
    ["Face postérieure du coude"],
    ["Zone d’appui", "Olécrâne", "Sous-cutanés"],
    "Siège",
    "Nodules rhumatoïdes : sous-cutanés, fermes, indolores, mobiles, en zone d’appui (face postérieure de l’avant-bras, olécrâne, tendons des doigts) ; PR séropositive ; ils peuvent augmenter sous méthotrexate.",
    COFER, saisie=unique("+Face postérieure du coude", "Face palmaire des doigts", "Lobe de l’oreille", "Paupières supérieures et cuir chevelu")))
C(Carte("polyr-w-nod2", "196-11", "signes", "Nodules rhumatoïdes", "single", 6,
    "Nodules rhumatoïdes : profil sérologique associé ?",
    ["PR séropositive"],
    ["Facteur rhumatoïde", "Forme sévère", "Extra-articulaire"],
    "Sérologie",
    "Nodules rhumatoïdes : manifestation extra-articulaire la plus fréquente (≈ 10-20 %), associée aux PR séropositives (FR, anti-CCP) et sévères. Le méthotrexate peut induire une nodulose.",
    COFER, saisie=unique("+PR séropositive", "PR séronégative", "PR débutante de l’enfant", "Absence de facteur rhumatoïde et d’ACPA")))
C(Carte("polyr-w-diff", "196-07", "maladies", "Diagnostic différentiel de la PR", "single", 6,
    "Polyarthrite, photosensibilité, anticorps anti-ADN natif : diagnostic différentiel ?",
    ["Lupus systémique"],
    ["Éruption", "Connectivite", "Antinucléaires"],
    "Connectivite",
    "Diagnostics différentiels d’une polyarthrite : lupus, Gougerot-Sjögren, spondyloarthrite, rhumatisme psoriasique, arthrites virales (parvovirus B19, hépatites), chondrocalcinose, goutte polyarticulaire.",
    COFER, saisie=unique("+Lupus systémique", "Polyarthrite rhumatoïde", "Arthrose digitale", "Chondrocalcinose articulaire diffuse du sujet âgé")))
C(Carte("polyr-w-img", "196-12", "imagerie", "Imagerie de la polyarthrite rhumatoïde", "single", 6,
    "Suspicion de PR, radiographies normales : examen détectant des synovites infracliniques ?",
    ["Échographie articulaire"],
    ["Doppler", "Synovite", "Érosions précoces"],
    "Imagerie sensible",
    "PR : radiographies des mains, poignets, pieds de face et thorax au diagnostic ; échographie (Doppler) si doute pour objectiver des synovites et érosions précoces ; IRM rarement.",
    SFR, saisie=unique("+Échographie articulaire", "Scintigraphie osseuse", "Scanner des mains", "Ostéodensitométrie du col fémoral")))
C(Carte("polyr-w-rx", "196-10", "imagerie", "Radiographie de PR", "single", 6,
    "PR : site radiographique où les érosions apparaissent souvent en premier ?",
    ["5e tête métatarsienne"],
    ["Avant-pied", "Érosion", "Précoce"],
    "Siège précoce",
    "Érosions précoces de la PR : têtes des métatarsiens (5e surtout), styloïde ulnaire, MCP 2 et 3. Radiographies des pieds systématiques même sans symptôme.",
    COFER, saisie=unique("+5e tête métatarsienne", "Rachis lombaire", "Articulation sacro-iliaque", "Interphalangienne distale du cinquième doigt")))
C(Carte("polyr-w-das", "196-05", "scores", "Activité de la polyarthrite rhumatoïde", "single", 6,
    "Score d’activité de la PR intégrant articulations douloureuses, gonflées et VS ou CRP ?",
    ["DAS28"],
    ["28 articulations", "Activité", "Rémission < 2,6"],
    "Score composite",
    "DAS28 : 28 articulations douloureuses et gonflées, VS ou CRP, appréciation globale du patient. Rémission < 2,6 ; forte activité > 5,1. Autres : SDAI, CDAI.",
    EULAR, saisie=unique("+DAS28", "HAQ", "BASDAI", "Score de Sharp modifié par van der Heijde")))
C(Carte("polyr-w-suivi", "196-06", "biologie", "Suivi de la polyarthrite rhumatoïde", "single", 6,
    "PR sous méthotrexate : surveillance biologique régulière ?",
    ["NFS, transaminases, créatinine"],
    ["Toxicité", "Hépatique", "Médullaire"],
    "Tolérance",
    "Méthotrexate : NFS, transaminases, créatinine toutes les 4 semaines les 3 premiers mois puis tous les 3 mois ; supplémentation en acide folique ; contraception.",
    SFR, saisie=unique("+NFS, transaminases, créatinine", "Glycémie à jeun", "TSH", "Uricémie et bilan phosphocalcique annuel")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("polyr-x-mtx1", "196-08", "medicaments", "Méthotrexate", "truefalse", 5,
    "Méthotrexate dans la polyarthrite rhumatoïde : vrai ou faux ?",
    ["Vrai"],
    ["Hebdomadaire", "Erreur", "Grossesse"],
    "Sécurité",
    "Méthotrexate : une prise par semaine (15 à 25 mg) ; une prise quotidienne par erreur peut être mortelle (toxicité médullaire). Contre-indiqué pendant la grossesse (contraception) et en cas d’insuffisance rénale sévère ; acide folique associé.",
    COFER, saisie=vrai_faux("V Une prise quotidienne par erreur peut être mortelle | Une prise quotidienne par erreur est sans danger",
                         "V Il est contre-indiqué pendant la grossesse | Il est recommandé pendant la grossesse",
                         "V L’insuffisance rénale sévère le contre-indique | L’insuffisance rénale sévère n’a pas d’impact")))
C(Carte("polyr-x-mtx2", "196-08", "seuils", "Méthotrexate", "single", 5,
    "Polyarthrite rhumatoïde : dose hebdomadaire cible de méthotrexate ?",
    ["15 à 25 mg"],
    ["Semaine", "Progressif", "Dose efficace"],
    "Posologie",
    "Méthotrexate : dose cible de 15 à 25 mg par semaine (environ 0,3 mg/kg), en une prise hebdomadaire orale ou sous-cutanée, avec acide folique ; réévaluation à 3 et 6 mois.",
    COFER, saisie=unique("+15 à 25 mg", "1 à 2 mg", "100 à 150 mg", "500 mg")))
C(Carte("polyr-x-alt1", "196-08", "medicaments", "Traitements de fond de la PR", "match", 5,
    "Associe chaque situation au traitement de fond adapté.",
    ["Contre-indication au méthotrexate : léflunomide"],
    ["Alternative", "Pronostic", "Activité"],
    "Stratégie",
    "Alternatives en cas de contre-indication au méthotrexate : léflunomide ou sulfasalazine. L’hydroxychloroquine est réservée aux formes peu actives en association. En cas d’échec avec facteurs de mauvais pronostic : biothérapie (anti-TNF, abatacept, tocilizumab, rituximab) ou inhibiteur de JAK selon le profil.",
    EULAR, saisie=appariement(("Contre-indication au méthotrexate", "Léflunomide"), ("Forme peu active, en association", "Hydroxychloroquine"), ("Échec et mauvais pronostic", "Biothérapie"))))
C(Carte("polyr-x-jak1", "196-08", "medicaments", "Inhibiteurs de JAK", "single", 6,
    "Inhibiteur de JAK après 65 ans ou fumeur : place depuis la réévaluation européenne ?",
    ["Faute d’alternative seulement"],
    ["EMA", "Thrombose", "Risque cardiovasculaire"],
    "Restriction",
    "Depuis la réévaluation de l’Agence européenne du médicament, les inhibiteurs de JAK ne sont utilisés chez les patients de plus de 65 ans, fumeurs ou à risque cardiovasculaire, thrombotique ou cancéreux que faute d’alternative.",
    EULAR, saisie=unique("+Faute d’alternative seulement", "Première intention", "Avant le méthotrexate", "En association avec un anti-TNF")))
C(Carte("polyr-x-str1", "196-08", "prises-en-charge", "Stratégie thérapeutique de la PR", "truefalse", 5,
    "Stratégie de traitement de la polyarthrite rhumatoïde : vrai ou faux ?",
    ["Faux"],
    ["Objectif", "Précoce", "Pyramide"],
    "Évolution des pratiques",
    "L’ancienne stratégie pyramidale (traitements successifs lents) a laissé place au traitement de fond précoce avec objectif de rémission ou de faible activité, réévalué tous les 1 à 3 mois et adapté à 3-6 mois.",
    EULAR, saisie=vrai_faux("F On débute par les traitements les plus faibles puis on monte | On débute tôt un traitement de fond visant la rémission",
                         "V L’objectif est la rémission ou une faible activité | L’objectif est la baisse de la douleur sans viser la rémission",
                         "V Le traitement est adapté à 3-6 mois | Le traitement est maintenu deux ans avant adaptation")))
C(Carte("polyr-x-np1", "196-08", "prises-en-charge", "Prise en charge non pharmacologique", "multi", 5,
    "Polyarthrite rhumatoïde : mesures non médicamenteuses et chirurgicales ?",
    ["Ergothérapie", "Aides techniques", "Orthèses", "Synovectomie d’une articulation rebelle"],
    ["Pluridisciplinaire", "Fonction", "Chirurgie"],
    "Prise en charge globale",
    "Prise en charge pluridisciplinaire : éducation thérapeutique, activité physique, kinésithérapie, ergothérapie, aides techniques, orthèses, soutien psychologique, arrêt du tabac ; chirurgie (synovectomie pour une articulation rebelle, arthroplastie) si besoin.",
    COFER, saisie=multiple("+Ergothérapie", "+Aides techniques", "+Orthèses", "Pose de prothèse de hanche d’emblée", "Immobilisation prolongée au lit", "Régime sans gluten")))
C(Carte("polyr-x-ls1", "196-04", "biologie", "Liquide articulaire", "match", 5,
    "Associe chaque liquide articulaire à sa cellularité.",
    ["Mécanique : < 1 000 éléments/mm³"],
    ["Cellules", "Ponction", "Cytologie"],
    "Analyse du liquide",
    "Ponction articulaire si épanchement accessible : liquide mécanique < 1 000 éléments/mm³ ; liquide inflammatoire > 2 000 éléments/mm³ (PR : inflammatoire, à polynucléaires, sans cristaux, stérile) ; septique souvent > 50 000 éléments/mm³.",
    COFER, saisie=appariement(("Liquide mécanique", "< 1 000 éléments/mm³"), ("Liquide de PR", "> 2 000 éléments/mm³"), ("Arthrite septique", "> 50 000 éléments/mm³"))))
C(Carte("polyr-x-ac1", "196-04", "biologie", "Auto-anticorps de la PR", "truefalse", 5,
    "Auto-anticorps de la polyarthrite rhumatoïde : vrai ou faux ?",
    ["Vrai"],
    ["Pronostic", "Âge", "Spécificité"],
    "Interprétation",
    "Les ACPA (anti-CCP) apparaissent précocement, sont très spécifiques et associés à une forme érosive. Le facteur rhumatoïde est peu spécifique : on le trouve chez le sujet âgé sain et dans d’autres maladies (Sjögren, infections chroniques).",
    COFER, saisie=vrai_faux("V Les ACPA sont associés à une forme érosive | Les ACPA protègent des érosions",
                         "V Le facteur rhumatoïde existe chez le sujet âgé sain | Le facteur rhumatoïde est absent chez le sujet âgé sain",
                         "V Les ACPA peuvent précéder les arthrites | Les ACPA apparaissent après dix ans d’évolution")))
C(Carte("polyr-x-rx1", "196-04", "imagerie", "Imagerie de la PR", "multi", 5,
    "Polyarthrite rhumatoïde débutante : radiographies du bilan initial ?",
    ["Mains et poignets de face", "Pieds de face et trois quarts", "Thorax"],
    ["Érosions", "Métatarses", "Poumons"],
    "Imagerie initiale",
    "Bilan initial : radiographies des mains et poignets de face, des pieds de face et trois quarts (érosions précoces de la tête du 5e métatarsien), radiographie de thorax ; échographie articulaire si doute sur des synovites.",
    SFR, saisie=multiple("+Mains et poignets de face", "+Pieds de face et trois quarts", "+Thorax", "Crâne de profil", "Rachis lombaire")))
C(Carte("polyr-x-pt1", "196-04", "biologie", "Bilan préthérapeutique", "multi", 5,
    "PR : bilan biologique avant méthotrexate ?",
    ["Hémogramme", "Transaminases", "Créatinine", "Sérologies hépatites B et C"],
    ["Moelle", "Foie", "Rein"],
    "Avant traitement",
    "Avant traitement de fond : hémogramme, transaminases, créatinine (clairance), sérologies hépatites B et C, VIH, test de grossesse si besoin, radiographie de thorax ; bandelette urinaire. Ces examens servent aussi au diagnostic différentiel.",
    COFER, saisie=multiple("+Hémogramme", "+Transaminases", "+Créatinine", "Dosage du cortisol", "Troponine", "Lipasémie")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("polyr-y-dg1", "196-03", "scores", "Critères ACR/EULAR 2010", "truefalse", 5,
    "Critères ACR/EULAR 2010 de la polyarthrite rhumatoïde : vrai ou faux ?",
    ["Vrai"],
    ["Synovite", "Points", "Radiographie"],
    "Classification",
    "Applicables devant au moins une synovite clinique non expliquée par une autre maladie ; score ≥ 6/10 (articulations 0 à 5 points, sérologie, inflammation, durée ≥ 6 semaines). Des érosions typiques suffisent aussi, contrairement à l’exigence des critères ACR 1987.",
    EULAR, saisie=vrai_faux("V Il faut au moins une synovite clinique | Une arthralgie sans synovite suffit",
                            "V Le score requis est d’au moins 6 sur 10 | Le score requis est d’au moins 3 sur 10",
                            "V Des érosions typiques suffisent au classement | Des érosions typiques excluent le classement")))
C(Carte("polyr-y-dg2", "196-03", "signes", "Articulations épargnées", "single", 5,
    "Polyarthrite rhumatoïde : articulations classiquement épargnées ?",
    ["Interphalangiennes distales"],
    ["Doigts", "Extrémité", "Arthrose"],
    "Topographie",
    "La PR touche de façon bilatérale et symétrique les poignets, les MCP et les IPP (gonflements fusiformes) ; les interphalangiennes distales sont épargnées (atteinte évocatrice d’arthrose ou de rhumatisme psoriasique).",
    COFER, saisie=unique("+Interphalangiennes distales", "Métacarpophalangiennes", "Poignets", "Interphalangiennes proximales")))
C(Carte("polyr-y-dg3", "196-03", "scores", "Points articulaires", "single", 6,
    "ACR/EULAR 2010 : plus de 10 articulations dont une petite. Points articulaires ?",
    ["5"],
    ["Maximum", "Domaine", "Nombre"],
    "Score",
    "Domaine articulaire : 1 grosse articulation 0 ; 2-10 grosses 1 ; 1-3 petites 2 ; 4-10 petites 3 ; > 10 articulations dont au moins une petite 5.",
    ACR, saisie=unique("+5", "1", "2", "3", "Zéro")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("polyr-u-nod1", "196-11", "signes", "Nodules rhumatoïdes", "truefalse", 5,
    "Nodules rhumatoïdes : vrai ou faux ?",
    ["Fréquents, zones d’appui"],
    ["Coude", "Extra-articulaire", "Fréquence"],
    "Nodules",
    "Les nodules rhumatoïdes, présents dans 10 à 20 % des cas, sont la manifestation extra-articulaire la plus fréquente ; ils siègent sur les zones d’appui (crête ulnaire, coude) ; le méthotrexate peut paradoxalement les favoriser.",
    COFER, saisie=vrai_faux("V Ce sont les manifestations extra-articulaires les plus fréquentes | Ce sont des manifestations extra-articulaires exceptionnelles",
                            "V Ils siègent sur les zones d’appui | Ils siègent sur la face palmaire des doigts",
                            "V Le méthotrexate peut les favoriser | Le méthotrexate les fait disparaître dans la majorité des cas")))
C(Carte("polyr-u-nod2", "196-11", "medicaments", "Nodulose sous méthotrexate", "single", 6,
    "PR sous méthotrexate, apparition de multiples nodules des doigts : explication ?",
    ["Nodulose induite par le méthotrexate"],
    ["Paradoxe", "Traitement", "Zones d’appui"],
    "Effet paradoxal",
    "Le méthotrexate peut paradoxalement favoriser une nodulose rhumatoïde, malgré le contrôle de la maladie articulaire.",
    COFER, saisie=unique("+Nodulose induite par le méthotrexate", "Tophus goutteux secondaires à l’hyperuricémie", "Xanthomes par hyperlipidémie", "Kystes synoviaux infectés")))
C(Carte("polyr-u-main", "196-09", "signes", "Main rhumatoïde", "multi", 5,
    "Polyarthrite rhumatoïde évoluée : déformations de la main et du pied ?",
    ["Coup de vent ulnaire", "Touche de piano", "Durillons plantaires"],
    ["Styloïde", "Métatarsiens", "Doigts"],
    "Phase d’état",
    "Main rhumatoïde : déviation en coup de vent ulnaire, doigts en col de cygne ou en boutonnière, saillie de la styloïde ulnaire en touche de piano ; pied : affaissement de l’arche antérieure, subluxations plantaires des têtes métatarsiennes avec durillons ; les interphalangiennes distales restent épargnées.",
    COFER, saisie=multiple("+Coup de vent ulnaire", "+Touche de piano", "+Durillons plantaires", "Nodules d’Heberden", "Atteinte des IPD")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("polyr-g-diff1", "196-07", "maladies", "PR : diagnostic différentiel viral", "single", 5,
    "Polyarthrite aiguë des mains chez une mère d’enfant ayant une éruption fébrile : diagnostic ?",
    ["Parvovirus B19"],
    ["Contage", "Viral"],
    "Différentiel",
    "Diagnostic différentiel de la PR : polyarthrites virales (parvovirus B19, VHB, VHC), lupus, Gougerot-Sjögren, spondyloarthrite et rhumatisme psoriasique, goutte et chondrocalcinose polyarticulaires, polyarthrose digitale.",
    COFER, saisie=unique("+Parvovirus B19", "Rhumatisme psoriasique", "Chondrocalcinose articulaire", "Polyarthrite rhumatoïde")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("polyr-e-mtp1", "196-12", "imagerie", "PR : premières érosions", "single", 5,
    "Polyarthrite rhumatoïde : siège fréquent des premières érosions radiographiques ?",
    ["5e métatarsophalangienne"],
    ["Pieds", "Radiographie", "Précoce"],
    "Siège",
    "Radiographies des mains, poignets et pieds de face pour rechercher des érosions, souvent d’abord sur la 5e métatarsophalangienne ; échographie si doute (synovites infracliniques).",
    COFER, saisie=unique("+5e métatarsophalangienne", "Interphalangienne distale", "Sacro-iliaque", "Hanche")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("polyr-d-rx1", "196-10", "imagerie", "Radio de PR", "single", 4,
    "Polyarthrite rhumatoïde : radiographies à faire même sans symptôme local ?",
    ["Pieds"],
    ["Érosions précoces", "Métatarsophalangiennes"],
    "Bilan initial",
    "PR : radiographies des mains, poignets et pieds systématiques même sans symptôme (les érosions débutent souvent aux 5es métatarsophalangiennes) : déminéralisation en bande, pincement articulaire, érosions (métacarpophalangiennes, interphalangiennes proximales, styloïde ulnaire), puis carpite fusionnante. Pas d’ostéophyte ni de condensation, à la différence de l’arthrose.",
    COFER, saisie=unique("+Pieds", "Bassin", "Crâne", "Rachis lombaire")))
C(Carte("polyr-d-rx2", "196-10", "imagerie", "PR ou arthrose ?", "single", 5,
    "Radiographie de main : signe en faveur d’une arthrose plutôt que d’une PR ?",
    ["Ostéophytes"],
    ["Condensation", "Interphalangiennes distales"],
    "Différence",
    "La PR donne érosions, déminéralisation, pincement global, sans ostéophyte ni condensation ; l’arthrose : pincement localisé, ostéophytes, condensation.",
    COFER, saisie=unique("+Ostéophytes", "Érosions marginales", "Déminéralisation en bande", "Carpite fusionnante")))
C(Carte("polyr-d-rx3", "196-10", "imagerie", "Érosions de PR", "multi", 5,
    "PR : sites précoces des érosions ?",
    ["MCP, IPP, styloïde ulnaire, 5e MTP"],
    ["Poignet", "Avant-pied"],
    "Topographie",
    "Érosions précoces : 2e et 3e métacarpophalangiennes, interphalangiennes proximales, styloïde ulnaire, 5es métatarsophalangiennes.",
    COFER, saisie=multiple("+Styloïde ulnaire", "+Métacarpophalangiennes", "+5es métatarsophalangiennes", "Interphalangiennes distales", "Sacro-iliaques")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("polyr-b-act1", "196-05", "scores", "DAS28", "multiple", 4,
    "Composantes du DAS28 ?",
    ["Articulations douloureuses", "Articulations gonflées", "VS ou CRP", "Appréciation globale du patient"],
    ["28 sites", "Activité"],
    "Score",
    "DAS28 : nombre d’articulations douloureuses et gonflées sur 28, VS ou CRP, appréciation globale du patient (EVA). Le retentissement fonctionnel se mesure par le HAQ.",
    SFR, saisie=multiple("+Articulations douloureuses", "+Articulations gonflées", "+VS ou CRP", "+Appréciation globale du patient", "Facteur rhumatoïde", "Érosions radiographiques")))
C(Carte("polyr-b-act2", "196-05", "scores", "HAQ", "single", 4,
    "Polyarthrite rhumatoïde : score du retentissement fonctionnel ?",
    ["HAQ"],
    ["Questionnaire", "Handicap"],
    "Score",
    "Le HAQ (Health Assessment Questionnaire) mesure le handicap fonctionnel ; le DAS28 mesure l’activité.",
    SFR, saisie=unique("+HAQ", "DAS28", "BASDAI", "SOFA")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("pr-m-phy1", "196-02", "mecanismes", "Physiopathologie de la PR", "order", 5,
    "Polyarthrite rhumatoïde : ordre de la cascade",
    ["Ordre"],
    ["Pannus", "Citrulline"],
    "Physiopathologie",
    "Terrain génétique (HLA-DR4, épitope partagé) et facteurs environnementaux (tabac, parodontite à Porphyromonas gingivalis : citrullination), production d’ACPA, synovite infiltrée de lymphocytes T et B, prolifération synoviale qui forme un pannus qui détruit cartilage et os sous l’effet des cytokines (TNF-α, IL-6).",
    COFER, saisie=ordre("Terrain génétique", "Citrullination par le tabac", "Production d’ACPA", "Synovite", "Pannus destructeur")))
C(Carte("pr-m-phy2", "196-02", "etiologies", "Facteurs environnementaux de la PR", "multiple", 5,
    "PR : facteurs environnementaux ?",
    ["Tabac", "Parodontite"],
    ["Citrullination", "Gencive"],
    "Facteurs",
    "Facteurs environnementaux : tabac et parodontite à Porphyromonas gingivalis, favorisant la citrullination et les ACPA.",
    COFER, saisie=multiple("+Tabac", "+Parodontite", "Alcool modéré", "Café", "Activité physique")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("polyr-q2-bil1", "196-04", "biologie", "Bilan initial de polyarthrite", "multiple", 3,
    "Polyarthrite débutante : bilan initial ?",
    ["Facteur rhumatoïde et anti-CCP", "VS et CRP", "Radiographies des mains et pieds", "Anticorps antinucléaires"],
    ["Articulations", "Bilan"],
    "Bilan",
    "Bilan initial : VS, CRP, NFS, fonction rénale et hépatique, FR et anti-CCP, AAN, radiographies des mains et pieds (érosions précoces de la tête du 5e métatarsien), radiographie thoracique, ponction articulaire si épanchement accessible, échographie si doute sur des synovites ; sérologies selon contexte. Ces examens servent aussi au diagnostic différentiel.",
    SFR, saisie=multiple("+Facteur rhumatoïde et anti-CCP", "+VS et CRP", "+Radiographies des mains et pieds", "+Anticorps antinucléaires", "HLA-B27 en première intention", "Scintigraphie osseuse")))
C(Carte("polyr-q2-pied1", "196-09", "signes", "Pied et main rhumatoïdes", "truefalse", 3,
    "Main et pied rhumatoïdes à la phase d’état : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Déformation", "Articulations"],
    "Phase d’état",
    "Main : coup de vent cubital, doigts en col de cygne ou en boutonnière, pouce en Z, tuméfaction du dos du poignet (ténosynovite des extenseurs) ; les interphalangiennes distales restent épargnées. Pied : avant-pied plat puis rond, affaissement de l’arche antérieure, subluxations plantaires des têtes métatarsiennes avec durillons, hallux valgus.",
    SFR, saisie=vrai_faux("V IPD épargnées | IPD atteintes en premier", "V Coup de vent cubital | Coup de vent radial", "V Durillons plantaires | Plantes indemnes")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("polyr-r2-img1", "196-12", "imagerie", "PR : imagerie initiale", "multiple", 3,
    "Suspicion de PR : imagerie initiale recommandée ?",
    ["Radiographies des mains", "Radiographies des pieds", "Radiographie thoracique"],
    ["Articulations", "Bilan"],
    "Érosions",
    "Radiographies des mains et des pieds (face) et thorax avant traitement ; érosions présentes chez environ un quart des patients au début, souvent d’abord aux 5es métatarsophalangiennes. Échographie articulaire en cas de doute (synovite, érosions précoces, différentiel), IRM rarement.",
    COFER, saisie=multiple("+Radiographies des mains", "+Radiographies des pieds", "+Radiographie thoracique", "Scintigraphie osseuse", "Scanner du rachis")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("polyr-s2-ddx1", "196-07", "maladies", "PR : diagnostic différentiel", "multiple", 3,
    "Diagnostics différentiels d’une polyarthrite rhumatoïde débutante ?",
    ["Polyarthrite virale", "Lupus systémique", "Chondrocalcinose polyarticulaire", "Rhumatisme psoriasique"],
    ["Articulations", "Différentiel"],
    "Différentiel",
    "Diagnostics différentiels : polyarthrites virales (parvovirus B19, hépatites B ou C, chikungunya), connectivites (lupus, Gougerot-Sjögren), spondyloarthrites (rhumatisme psoriasique), arthropathies microcristallines (goutte polyarticulaire, chondrocalcinose), PPR, arthrose digitale érosive.",
    COFER, saisie=multiple("+Polyarthrite virale", "+Lupus systémique", "+Chondrocalcinose polyarticulaire", "+Rhumatisme psoriasique", "Ostéoporose fracturaire", "Maladie de Paget")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("polyr-x2-rx1", "196-10", "imagerie", "Radiographie de polyarthrite rhumatoïde", "truefalse", 2,
    "Polyarthrite rhumatoïde, radiographies : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Mains", "Érosions"],
    "Lésions",
    "Polyarthrite rhumatoïde : radiographies des mains et des pieds (avant-pieds, souvent touchés en premier) : déminéralisation en bande, érosions marginales, pincement articulaire global, puis carpite fusionnante ; respect des interphalangiennes distales, à la différence de l’arthrose.",
    COFER, saisie=vrai_faux("V Érosions marginales | Ostéophytes marginaux", "V Avant-pieds souvent touchés en premier | Avant-pieds touchés tardivement", "V Carpite fusionnante tardive | Carpite fusionnante inaugurale")))
C(Carte("polyr-x2-phy1", "196-02", "mecanismes", "Physiopathologie de la polyarthrite rhumatoïde", "multiple", 2,
    "Polyarthrite rhumatoïde : mécanismes ?",
    ["Pannus synovial", "Tabac", "TNF et IL-6"],
    ["Synoviale", "Auto-immunité"],
    "Inflammation",
    "Terrain génétique (HLA-DR4) et facteurs environnementaux (tabac, parodontite à Porphyromonas gingivalis) ; synovite infiltrée de lymphocytes T, B et de macrophages, cytokines (TNF, IL-6) ; prolifération synoviale formant un pannus qui détruit cartilage et os.",
    COFER, saisie=multiple("+Pannus synovial", "+Tabac", "+TNF et IL-6", "Dépôts d’urate", "Ostéophytes")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("polyr-b3-pied1", "196-09", "signes", "Pied rhumatoïde", "multiple", 2,
    "Pied rhumatoïde évolué : signes ?",
    ["Durillons sous les têtes métatarsiennes", "Hallux valgus", "Orteils en griffe"],
    ["PR", "Pied"],
    "Pied",
    "Main rhumatoïde : coup de vent ulnaire, doigt en col de cygne, en boutonnière, pouce en Z, tuméfaction du dos du poignet (ténosynovite des extenseurs) ; IPD épargnées. Pied : avant-pied plat triangulaire, affaissement de l’arche antérieure, hallux valgus, griffes d’orteils, subluxations plantaires des têtes métatarsiennes avec durillons.",
    COFER, saisie=multiple("+Durillons sous les têtes métatarsiennes", "+Hallux valgus", "+Orteils en griffe", "Pied creux des deux côtés", "Pied plat congénital")))
C(Carte("polyr-b3-main1", "196-09", "signes", "Main rhumatoïde : articulations épargnées", "unique", 2,
    "Polyarthrite rhumatoïde : articulations de la main habituellement épargnées ?",
    ["Interphalangiennes distales"],
    ["PR", "Main"],
    "Épargne",
    "Polyarthrite rhumatoïde : atteinte des MCP, IPP et poignets ; les interphalangiennes distales restent épargnées (à l’inverse de l’arthrose digitale et du rhumatisme psoriasique) ; ténosynovite des extenseurs au dos du poignet.",
    COFER, saisie=unique("+Interphalangiennes distales", "Métacarpophalangiennes", "Interphalangiennes proximales", "Articulations des poignets")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("polyr-d3-dd1", "196-07", "maladies", "PR : diagnostics différentiels", "multiple", 2,
    "Polyarthrite débutante : diagnostics différentiels ?",
    ["Parvovirus B19", "Lupus systémique", "Rhumatisme psoriasique"],
    ["Articulations", "Mains"],
    "Différentiels",
    "Diagnostic différentiel d’une polyarthrite rhumatoïde débutante : polyarthrites virales (parvovirus B19, hépatites B et C, VIH), lupus et autres connectivites (syndrome de Gougerot-Sjögren), spondyloarthrite (rhumatisme psoriasique), arthropathies microcristallines (chondrocalcinose polyarticulaire), arthrose digitale érosive, sarcoïdose ; pseudo-polyarthrite rhizomélique chez le sujet âgé.",
    COFER, saisie=multiple("+Parvovirus B19", "+Lupus systémique", "+Rhumatisme psoriasique", "Ostéoporose", "Gonarthrose")))
C(Carte("polyr-d3-eco1", "196-12", "imagerie", "PR : échographie", "unique", 2,
    "PR suspectée, radiographies normales : apport de l’échographie ?",
    ["Synovites infracliniques"],
    ["Articulations", "Mains"],
    "Apport",
    "Imagerie initiale devant une PR suspectée : radiographies des mains, poignets, pieds (face et trois quarts) et thorax ; premières érosions souvent à la 5e métatarsophalangienne ; échographie articulaire (Doppler) ou IRM : détecte synovites infracliniques et érosions précoces quand les radiographies sont normales.",
    SFR, saisie=unique("+Synovites infracliniques", "Densité minérale osseuse des phalanges", "Calcifications cartilagineuses des poignets", "Pincement articulaire précoce")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("polyr-e3-gen1", "196-02", "mecanismes", "PR : facteur génétique", "unique", 2,
    "Polyarthrite rhumatoïde : principal facteur génétique ?",
    ["HLA-DRB1"],
    ["Articulation", "Gènes"],
    "Génétique",
    "Physiopathologie de la PR : terrain génétique (HLA-DRB1 « épitope partagé »), facteurs environnementaux (tabac, parodontopathie à Porphyromonas gingivalis), citrullination et rupture de tolérance (ACPA, facteur rhumatoïde), synovite (lymphocytes T et B, macrophages, TNF-α, IL-6), pannus érodant cartilage et os.",
    COFER, saisie=unique("+HLA-DRB1", "HLA-B27", "HLA-B51", "Mutation du gène HFE")))
C(Carte("polyr-e3-das1", "196-05", "scores", "PR : rémission", "unique", 2,
    "Polyarthrite rhumatoïde : seuil de rémission du DAS28 ?",
    ["Inférieur à 2,6"],
    ["Articulation", "Activité"],
    "Seuil",
    "Activité de la PR : DAS28 (28 articulations douloureuses et gonflées, VS ou CRP, appréciation globale du patient) : < 2,6 rémission, ≤ 3,2 activité faible, 3,2-5,1 modérée, > 5,1 forte ; autres : SDAI, CDAI ; retentissement : HAQ ; objectif treat-to-target : rémission ou faible activité.",
    SFR, saisie=unique("+Inférieur à 2,6", "Inférieur à 5,1", "Supérieur à 3,2", "Inférieur à 10 sur 28 articulations")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("polyr-j3-dd1", "196-07", "maladies", "PR : diagnostics différentiels", "match", 3,
    "Associer chaque tableau à son diagnostic",
    ["Appariement"],
    ["Articulations", "Mains"],
    "Différentiel",
    "Diagnostic différentiel de la PR : polyarthrites virales (parvovirus B19 après contact avec un enfant, hépatites B ou C, chikungunya), connectivites (lupus avec cytopénie, Gougerot-Sjögren avec syndrome sec), spondyloarthrite, pseudopolyarthrite rhizomélique (douleurs des ceintures après 65 ans).",
    COFER, saisie=appariement(("Polyarthrite aiguë après contact avec un enfant malade", "Parvovirus B19"), ("Douleurs des ceintures après 65 ans", "Pseudopolyarthrite rhizomélique"), ("Polyarthrite avec cytopénie et photosensibilité", "Lupus"), ("Syndrome sec oculo-buccal", "Gougerot-Sjögren"))))
C(Carte("polyr-j3-img1", "196-12", "imagerie", "PR débutante : imagerie", "truefalse", 2,
    "Imagerie d’une PR suspectée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Mains", "Pieds"],
    "Érosions",
    "Imagerie initiale devant une PR suspectée : radiographies des mains et poignets de face et des pieds de face (de trois quarts) pour rechercher des érosions, présentes chez environ un quart des patients au début ; échographie avec doppler si doute sur une synovite clinique ou pour détecter des érosions précoces quand les radiographies sont normales ; IRM rarement ; radiographie thoracique pour le différentiel.",
    COFER, saisie=vrai_faux("V Radiographies des pieds systématiques | Radiographies des mains sans les pieds", "V Échographie doppler si doute sur une synovite | Échographie doppler sans intérêt", "F IRM de première intention au début | IRM rarement utile au début")))
C(Carte("polyr-j3-phy1", "196-02", "mecanismes", "PR : physiopathologie", "truefalse", 3,
    "Physiopathologie de la PR : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Synoviale", "Auto-immunité"],
    "Pannus",
    "Terrain génétique (allèles HLA-DRB1 porteurs de l’épitope partagé) et facteurs environnementaux (tabac, parodontite à Porphyromonas gingivalis) favorisant la citrullination et la production d’anticorps anti-protéines citrullinées ; synovite infiltrée de lymphocytes T et B, prolifération synoviale formant un pannus qui détruit cartilage et os sous l’effet des cytokines (TNF, IL-6).",
    COFER, saisie=vrai_faux("V HLA-DRB1 porteur de l’épitope partagé | HLA-B27 porteur de l’épitope partagé", "V Parodontite à Porphyromonas gingivalis impliquée | Parodontite protectrice", "F Pannus respectant l’os | Pannus érodant cartilage et os")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("polyr-s3-ipd1", "196-09", "signes", "PR : articulations épargnées", "unique", 2,
    "Polyarthrite rhumatoïde : articulations des doigts typiquement épargnées ?",
    ["Interphalangiennes distales"],
    ["Main", "Articulations"],
    "Topographie",
    "Main rhumatoïde : atteinte des poignets, métacarpophalangiennes et interphalangiennes proximales, avec respect des interphalangiennes distales (à l’inverse de l’arthrose digitale) ; déformations : coup de vent cubital, doigt en boutonnière, en col de cygne, pouce en Z ; ténosynovite des extenseurs au dos du poignet ; pied : affaissement de l’arche antérieure, hallux valgus.",
    COFER, saisie=unique("+Interphalangiennes distales", "Interphalangiennes proximales", "Métacarpophalangiennes", "Poignets")))
C(Carte("polyr-s3-nod1", "196-11", "signes", "Nodules rhumatoïdes : fréquence", "unique", 2,
    "Nodules rhumatoïdes : fréquence au cours de la polyarthrite rhumatoïde ?",
    ["10 à 20 %"],
    ["Coude", "Peau"],
    "Fréquence",
    "Nodules rhumatoïdes : sous-cutanés, fermes, indolores, à la face postérieure de l’avant-bras et du coude ; présents dans 10 à 20 % des cas, associés aux formes séropositives ; ils peuvent apparaître sous méthotrexate malgré le contrôle de la maladie articulaire (nodulose) ; autres manifestations extra-articulaires : atteinte du rachis cervical (luxation atloïdo-axoïdienne).",
    COFER, saisie=unique("+10 à 20 %", "Plus de 80 %", "Moins de 1 %", "Environ 50 %")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("polyr-u3-epi1", "196-01", "sante-publique", "PR : âge de début", "unique", 2,
    "Polyarthrite rhumatoïde : âge de début le plus fréquent ?",
    ["40 à 60 ans"],
    ["Articulation", "Femme"],
    "Âge",
    "Épidémiologie de la polyarthrite rhumatoïde : rhumatisme inflammatoire chronique le plus fréquent (prévalence ≈ 0,3 à 0,5 % en France), prédominance féminine (3 femmes pour 1 homme), début surtout entre 40 et 60 ans ; facteurs : tabac, génétique (HLA-DR4), parodontite.",
    COFER, saisie=unique("+40 à 60 ans", "Avant 10 ans", "Après 85 ans", "15 à 20 ans")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("polyr-ov4-dg1", "196-03", "maladies", "Arthrites bilatérales des MCP et IPP depuis plus de 6 semaines : polyarthrite rhumatoïde", "unique", 7,
    "Arthrites bilatérales des MCP et IPP depuis {8-12} semaines : diagnostic ?",
    ["Polyarthrite rhumatoïde"],
    ["Atteinte symétrique des petites articulations", "Plus de 6 semaines"],
    "Interphalangiennes distales épargnées",
    "Polyarthrite bilatérale et symétrique des métacarpophalangiennes et interphalangiennes proximales, évoluant depuis plus de 6 semaines : polyarthrite rhumatoïde jusqu’à preuve du contraire. Bilan : anticorps anti-CCP, facteur rhumatoïde, CRP, radiographies des mains et des pieds, et recherche des diagnostics différentiels (lupus, rhumatisme psoriasique, polyarthrite virale). Avis rhumatologique rapide pour un traitement de fond précoce.",
    COFER, saisie=unique("+Polyarthrite rhumatoïde", "Rhumatisme psoriasique", "Lupus systémique", "Polyarthrite virale à parvovirus")))
C(Carte("polyr-ov4-preg1", "196-08", "medicaments", "PR et projet de grossesse : traitement de fond compatible", "unique", 6,
    "Polyarthrite rhumatoïde active, projet de grossesse : traitement de fond compatible ?",
    ["Sulfasalazine"],
    ["Utilisable pendant la grossesse", "Méthotrexate tératogène"],
    "Grossesse envisagée",
    "Le méthotrexate et le léflunomide sont tératogènes : ils doivent être arrêtés avant la conception (au moins 1 à 3 mois pour le méthotrexate, après une procédure d’élimination par colestyramine pour le léflunomide), et les inhibiteurs de JAK sont contre-indiqués. Restent utilisables pendant la grossesse : sulfasalazine, hydroxychloroquine, corticoïdes à faible dose et certains anti-TNF comme le certolizumab. Projet à préparer avec le rhumatologue.",
    EULAR, saisie=unique("+Sulfasalazine", "Méthotrexate", "Léflunomide", "Inhibiteur de JAK")))
C(Carte("polyr-ov4-tb1", "196-08", "prises-en-charge", "Avant un anti-TNF : dépistage de la tuberculose latente", "unique", 6,
    "PR en échec du méthotrexate, anti-TNF prévu : examen préalable ?",
    ["Dépistage de la tuberculose latente"],
    ["Risque de réactivation", "Test IGRA et radiographie thoracique"],
    "Infection quiescente à rechercher",
    "Avant toute biothérapie, en particulier un anti-TNF, il faut dépister une tuberculose latente (interrogatoire, test IGRA ou intradermoréaction, radiographie thoracique) et la traiter si besoin avant de débuter, car le risque de réactivation est majeur. S’y ajoutent les sérologies des hépatites B et C et du VIH, et la mise à jour des vaccinations (pneumocoque, grippe, zona).",
    SFR, saisie=unique("+Dépistage de la tuberculose latente", "Échocardiographie", "Sérologie de la maladie de Lyme", "Dosage répété des anticorps anti-CCP")))
C(Carte("polyr-ov4-chondro1", "196-07", "maladies", "Arthrites des poignets du sujet âgé avec liseré méniscal : chondrocalcinose", "unique", 5,
    "Arthrites des poignets, liseré calcique des ménisques en radiographie : diagnostic ?",
    ["Chondrocalcinose articulaire"],
    ["Cristaux de pyrophosphate de calcium", "Sujet âgé"],
    "Calcifications cartilagineuses",
    "Chez le sujet âgé, une polyarthrite des poignets avec liseré calcique des ménisques ou du ligament triangulaire du carpe évoque une chondrocalcinose articulaire (arthropathie à cristaux de pyrophosphate de calcium), diagnostic différentiel de la polyarthrite rhumatoïde du sujet âgé. La ponction articulaire montre les cristaux ; rechercher une hémochromatose, une hyperparathyroïdie ou une hypomagnésémie si elle est précoce.",
    COFER, saisie=unique("+Chondrocalcinose articulaire", "Polyarthrite rhumatoïde", "Goutte", "Polyarthrose digitale érosive")))
C(Carte("polyr-ov4-psor1", "196-07", "maladies", "Arthrites des IPD, onychopathie et dactylite : rhumatisme psoriasique", "unique", 5,
    "Arthrites des interphalangiennes distales, onychopathie, orteil en saucisse : diagnostic ?",
    ["Rhumatisme psoriasique"],
    ["Dactylite", "Atteinte unguéale"],
    "Interphalangiennes distales atteintes",
    "L’atteinte des interphalangiennes distales, une dactylite (orteil ou doigt en saucisse) et une onychopathie évoquent un rhumatisme psoriasique, même sans psoriasis cutané connu (le rechercher dans le cuir chevelu, l’ombilic, le pli interfessier). La polyarthrite rhumatoïde épargne au contraire les interphalangiennes distales. Facteur rhumatoïde et anti-CCP habituellement négatifs.",
    COFER, saisie=unique("+Rhumatisme psoriasique", "Arthrite réactionnelle", "Polyarthrite rhumatoïde", "Goutte")))
C(Carte("polyr-ov4-das1", "196-05", "scores", "DAS28 au-delà de 5,1 : activité forte", "unique", 6,
    "PR sous méthotrexate, DAS28 à {5,3-6,0} : interprétation ?",
    ["Activité forte"],
    ["Seuil de 5,1", "Score composite"],
    "Au-delà de 5,1",
    "DAS28 (28 articulations douloureuses et gonflées, VS ou CRP, appréciation globale du patient) : rémission sous 2,6, activité faible jusqu’à 3,2, modérée de 3,2 à 5,1, forte au-delà de 5,1. Une activité forte malgré le traitement de fond impose de l’adapter : la cible est la rémission, ou à défaut une faible activité, évaluée tous les 1 à 3 mois.",
    EULAR, saisie=unique("+Activité forte", "Activité modérée", "Activité faible", "Rémission")))
C(Carte("polyr-ov4-strat1", "196-08", "prises-en-charge", "PR érosive active malgré méthotrexate optimal : biothérapie ou anti-JAK", "unique", 6,
    "PR érosive, active malgré 6 mois de méthotrexate optimal : conduite ?",
    ["Ajout d’une biothérapie ou d’un anti-JAK"],
    ["Facteur de mauvais pronostic", "Objectif non atteint"],
    "Échec du traitement de fond conventionnel",
    "Si l’objectif (rémission ou faible activité) n’est pas atteint à 6 mois sous méthotrexate à dose optimale, ou sans amélioration à 3 mois, et en présence de facteurs de mauvais pronostic (érosions, auto-anticorps, forte activité), on ajoute une biothérapie (anti-TNF, anti-IL-6, abatacept, rituximab) ou un inhibiteur de JAK, en tenant compte des risques cardiovasculaires et thromboemboliques de ce dernier. Sans facteur de mauvais pronostic, un autre traitement de fond conventionnel peut être essayé.",
    EULAR, saisie=unique("+Ajout d’une biothérapie ou d’un anti-JAK", "Corticothérapie au long cours", "Poursuite sans changement", "Augmentation des anti-inflammatoires non stéroïdiens")))
C(Carte("polyr-ov4-pid1", "196-06", "complications", "PR séropositive, toux sèche et crépitants des bases : pneumopathie interstitielle diffuse", "unique", 6,
    "PR séropositive, toux sèche, dyspnée progressive, crépitants des bases : complication ?",
    ["Pneumopathie interstitielle diffuse"],
    ["Atteinte extra-articulaire", "Scanner thoracique en coupes fines"],
    "Crépitants de type velcro",
    "La pneumopathie interstitielle diffuse est la plus grave des atteintes pulmonaires de la polyarthrite rhumatoïde, surtout chez l’homme fumeur à anti-CCP élevés : toux sèche, dyspnée d’effort progressive, crépitants de type velcro aux bases. Scanner thoracique en coupes fines et EFR avec DLCO ; éliminer une toxicité médicamenteuse (méthotrexate) et une infection. Prise en charge spécialisée, antifibrosant dans les formes fibrosantes progressives.",
    SFR, saisie=unique("+Pneumopathie interstitielle diffuse", "Pleurésie rhumatoïde", "Dilatation des bronches", "Nodules rhumatoïdes pulmonaires multiples")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-196-01", "196-03", "signes", "Polyarthrite rhumatoïde", "unique", 5,
    "Raideur matinale évoquant une polyarthrite rhumatoïde : durée ?",
    ["> 30 minutes"],
    ["Critères d’alerte", "Squeeze test"],
    "Seuil",
    "Alerte : ≥ 3 articulations gonflées, squeeze test, raideur matinale > 30 minutes.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+> 30 minutes", "< 5 minutes", "Moins de 10 minutes", "Toute la nuit")))
C(Carte("v70-196-02", "196-03", "signes", "Polyarthrite rhumatoïde", "unique", 5,
    "Pression latérale des métacarpophalangiennes douloureuse : nom du test ?",
    ["Squeeze test"],
    ["Synovite débutante", "Transverse"],
    "Exploration",
    "La douleur à la compression transversale des MCP ou MTP oriente vers une PR.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Squeeze test", "Tinel", "Phalen", "Finkelstein")))
C(Carte("v70-196-03", "196-03", "maladies", "Polyarthrite rhumatoïde", "unique", 5,
    "Polyarthrite aiguë après contact avec un enfant fébrile : diagnostic différentiel de PR ?",
    ["Parvovirus B19"],
    ["Moins de 6 semaines", "Sérologie IgM"],
    "Repère",
    "Les polyarthrites virales (B19, VHB, rubéole) guérissent en moins de 6 semaines.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Parvovirus B19", "Goutte", "EBV cutané", "Chondrocalcinose")))
C(Carte("v70-196-04", "196-04", "biologie", "Polyarthrite rhumatoïde", "unique", 5,
    "Facteur rhumatoïde : de quel type d’anticorps s’agit-il ?",
    ["IgM anti-IgG"],
    ["Fragment Fc", "Peu spécifique"],
    "Biologie",
    "Le facteur rhumatoïde vise le Fc des IgG ; présent aussi dans Sjögren, VHC, âge.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+IgM anti-IgG", "IgE anti-pollen", "IgA anti-gluten", "IgG anti-ADN")))
C(Carte("v70-196-05", "196-04", "imagerie", "Polyarthrite rhumatoïde", "unique", 5,
    "Polyarthrite débutante : premières érosions à chercher sur quelle radio ?",
    ["Avant-pieds"],
    ["5e métatarsien", "Face et trois quarts"],
    "Imagerie",
    "Radios des mains et des pieds : l’érosion de la tête du 5e métatarsien est souvent la première.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Avant-pieds", "Bassin", "Rachis lombaire", "Thorax")))
C(Carte("v70-196-06", "196-09", "signes", "Polyarthrite rhumatoïde", "unique", 5,
    "Photo : pouce en Z chez une rhumatoïde. Quelle déformation ?",
    ["MCP fléchie, IP en hyperextension"],
    ["Pouce adductus", "Prise pouce-index gênée"],
    "Sémiologie",
    "Le pouce en Z associe flexion de la MCP et hyperextension de l’interphalangienne.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+MCP fléchie, IP en hyperextension", "IPD fléchie, IPP en extension", "Luxation du carpe", "Rétraction palmaire")))
C(Carte("v70-196-07", "196-11", "maladies", "Polyarthrite rhumatoïde", "unique", 5,
    "Nodules durs jaunâtres du coude et du pavillon de l’oreille : diagnostic ?",
    ["Tophus goutteux"],
    ["Uricémie", "Craie"],
    "Repère",
    "Le tophus, blanc-jaune, siège au pavillon de l’oreille, coudes, doigts ; il peut s’ulcérer.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Tophus goutteux", "Nodules rhumatoïdes", "Lipomes", "Verrues")))
C(Carte("v70-196-08", "196-11", "signes", "Polyarthrite rhumatoïde", "unique", 5,
    "Nodule rhumatoïde : consistance et mobilité ?",
    ["Ferme, mobile"],
    ["Sous-cutané", "Crête ulnaire"],
    "Sémiologie",
    "Nodule ferme, indolore, mobile ou adhérent au périoste, en regard d’une saillie.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Ferme, mobile", "Fluctuant, chaud", "Mou, battant", "Pierreux, fixé")))
C(Carte("v70-196-09", "196-11", "complications", "Polyarthrite rhumatoïde", "unique", 6,
    "Nodules rhumatoïdes : où peuvent-ils siéger en profondeur ?",
    ["Poumon"],
    ["Scanner", "Diagnostic différentiel de cancer"],
    "Complication",
    "Nodules pulmonaires de la PR : à distinguer d’un cancer ou d’une infection chez un fumeur.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Poumon", "Cerveau", "Ovaire", "Rein")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-196-10", "196-03", "imagerie", "Polyarthrite rhumatoïde", "unique", 4,
    "Polyarthrite débutante : quelle articulation du pied radiographier surtout ?",
    ["5e métatarsophalangienne"],
    ["Érosion précoce", "Clichés comparatifs"],
    "Seuil",
    "Érosion de la 5e MTP : souvent la première.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+5e métatarsophalangienne", "Cheville", "Interphalangienne du gros orteil", "Calcanéus")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-196-11", "196-01", "sante-publique", "Polyarthrite rhumatoïde", "unique", 5,
    "Quelle proportion de Français a une polyarthrite rhumatoïde ?",
    ["≈ 0,3 à 0,5 %"],
    ["Trois femmes pour un homme", "Rhumatisme fréquent"],
    "Santé publique",
    "C’est le premier rhumatisme inflammatoire chronique.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+≈ 0,3 à 0,5 %", "≈ 0,001 %", "≈ 5 %", "≈ 15 %")))
C(Carte("v70-196-12", "196-03", "seuils", "Polyarthrite rhumatoïde", "unique", 5,
    "Critères ACR/EULAR 2010 de la PR : quel score minimal ?",
    ["6 sur 10"],
    ["Une synovite au moins", "Articulations et sérologie"],
    "Seuil",
    "Articulations 5, sérologie 3, inflammation 1, durée 1.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+6 sur 10", "2 sur 10", "9 sur 10", "10 sur 10")))
C(Carte("v70-196-13", "196-04", "mecanismes", "Polyarthrite rhumatoïde", "unique", 6,
    "Anti-CCP élevés : quel pronostic articulaire ?",
    ["Érosions plus fréquentes"],
    ["Forme sévère", "Traitement intensif"],
    "Mécanisme",
    "Tabac, érosions précoces et inflammation forte sont aussi défavorables.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Érosions plus fréquentes", "Guérison spontanée", "Aucune valeur", "Atteinte limitée au rachis")))
C(Carte("v70-196-14", "196-08", "medicaments", "Méthotrexate", "unique", 5,
    "Méthotrexate dans la PR : quel rythme de prise ?",
    ["Hebdomadaire"],
    ["Erreur mortelle", "Jour écrit en toutes lettres"],
    "Traitement",
    "Une prise chaque jour par erreur provoque une aplasie.",
    ("EULAR · Recommendations for the management of rheumatoid arthritis, 2022 update, Ann Rheum Dis 2023", "https://doi.org/10.1136/ard-2022-223356"), saisie=unique("+Hebdomadaire", "Quotidien", "Matin et soir", "Trimestriel")))
C(Carte("v70-196-15", "196-08", "medicaments", "Méthotrexate", "unique", 5,
    "Méthotrexate : quel complément prescrire pour limiter la toxicité ?",
    ["Acide folique"],
    ["À distance de la prise", "Aphtes et cytopénies"],
    "Pharmacologie",
    "Au moins 48 heures après le méthotrexate.",
    ("EULAR · Recommendations for the management of rheumatoid arthritis, 2022 update, Ann Rheum Dis 2023", "https://doi.org/10.1136/ard-2022-223356"), saisie=unique("+Acide folique", "Acide ascorbique", "Phytoménadione", "Sulfate ferreux")))
C(Carte("v70-196-16", "196-09", "complications", "Polyarthrite rhumatoïde", "unique", 6,
    "PR ancienne : quelle atteinte rachidienne menace la moelle ?",
    ["Luxation atloïdo-axoïdienne"],
    ["C1-C2", "Clichés dynamiques"],
    "Complication",
    "À rechercher avant une anesthésie avec intubation.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Luxation atloïdo-axoïdienne", "Hernie lombaire", "Spondylolisthésis L5", "Scoliose")))
C(Carte("v70-196-17", "196-11", "biologie", "Polyarthrite rhumatoïde", "unique", 7,
    "Biopsie d’un nodule rhumatoïde : quelle lésion centrale ?",
    ["Nécrose fibrinoïde"],
    ["Histiocytes en palissade", "Rarement nécessaire"],
    "Biologie",
    "La biopsie ne se discute qu’en cas de doute avec un tophus.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Nécrose fibrinoïde", "Cristaux d’urate", "Amylose", "Tissu adipeux")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-196-18", "196-06", "prises-en-charge", "Polyarthrite rhumatoïde", "unique", 7,
    "PR active : à quel rythme mesurer l’activité ?",
    ["Tous les 1 à 3 mois"],
    ["Traitement jusqu’à la cible", "DAS28"],
    "Durée",
    "Une fois la rémission stable, tous les 3 à 6 mois.",
    ("Société française de rhumatologie · Recommandations pour la prise en charge de la polyarthrite rhumatoïde, 2024", "https://sfr.larhumatologie.fr"), saisie=unique("+Tous les 1 à 3 mois", "Chaque semaine", "Tous les ans", "Tous les 5 ans")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-196-19", "196-03", "signes", "Polyarthrite rhumatoïde", "unique", 7,
    "PR débutante : quel tendon du poignet est souvent gonflé ?",
    ["Extenseur ulnaire du carpe"],
    ["Bord cubital", "Ténosynovite précoce"],
    "Anatomie",
    "Visible en échographie Doppler.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Extenseur ulnaire du carpe", "Tendon d’Achille", "Tendon rotulien", "Long biceps")))
C(Carte("v70-196-20", "196-03", "imagerie", "Polyarthrite rhumatoïde", "unique", 7,
    "PR débutante sans gonflement net : quel examen confirme les synovites ?",
    ["Échographie Doppler"],
    ["Signal vasculaire", "Au lit du malade"],
    "Exploration",
    "L’IRM est une alternative.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Échographie Doppler", "Scintigraphie au gallium", "Radiographie de profil", "Électromyogramme")))
C(Carte("v70-196-21", "196-04", "biologie", "Polyarthrite rhumatoïde", "unique", 6,
    "Polyarthrite débutante : quelles sérologies virales demander d’emblée ?",
    ["VHB et VHC"],
    ["Avant tout immunosuppresseur aussi", "Bilan initial"],
    "Biologie",
    "Ajouter le VIH selon le contexte.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+VHB et VHC", "Rougeole et oreillons", "Grippe et VRS", "Rage et dengue")))
C(Carte("v70-196-22", "196-04", "biologie", "Polyarthrite rhumatoïde", "unique", 7,
    "Polyarthrite débutante : pourquoi faire une bandelette urinaire ?",
    ["Dépister une atteinte rénale"],
    ["Piste d’un lupus", "Protéinurie, hématurie"],
    "Biologie",
    "Un lupus ou une vascularite se révèle ainsi.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Dépister une atteinte rénale", "Mesurer l’acide urique", "Chercher une grossesse", "Doser le facteur rhumatoïde")))
C(Carte("v70-196-23", "196-09", "signes", "Polyarthrite rhumatoïde", "unique", 7,
    "Main rhumatoïde : quelle déformation associe hyperextension IPP et flexion IPD ?",
    ["Col de cygne"],
    ["Doigts longs", "Inverse de l’autre déformation"],
    "Sémiologie",
    "La boutonnière fait l’inverse.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Col de cygne", "Boutonnière", "Maillet", "Doigt à ressaut")))
C(Carte("v70-196-24", "196-11", "medicaments", "Polyarthrite rhumatoïde", "unique", 7,
    "Nodule rhumatoïde indolore du coude : quelle conduite ?",
    ["Abstention"],
    ["Récidive après chirurgie", "Bénin"],
    "Traitement",
    "Opérer si ulcération ou gêne.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Abstention", "Exérèse systématique", "Radiothérapie", "Antibiothérapie")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-196-25", "196-09", "signes", "Polyarthrite rhumatoïde", "unique", 7,
    "Main rhumatoïde : quelle rupture explique un doigt tombant ?",
    ["Tendon extenseur"],
    ["Dos du poignet", "Ténosynovite érodante"],
    "Sémiologie",
    "Prévention chirurgicale possible.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Tendon extenseur", "Tendon d’Achille", "Ligament croisé", "Nerf ulnaire")))
C(Carte("v70-196-26", "196-12", "imagerie", "Polyarthrite rhumatoïde", "unique", 7,
    "PR : quelle atteinte du rachis chercher avant une anesthésie ?",
    ["Luxation atlas-axis"],
    ["Clichés cervicaux dynamiques", "Diastasis C1-C2"],
    "Imagerie",
    "Risque de compression médullaire.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Luxation atlas-axis", "Tassement lombaire", "Hernie discale C7", "Spondylolisthésis L5")))
C(Carte("v70-196-27", "196-12", "imagerie", "Polyarthrite rhumatoïde", "unique", 7,
    "Érosion de PR : à quel endroit de l’os naît-elle ?",
    ["Bord de l’articulation"],
    ["Zone de réflexion synoviale", "Sans cartilage protecteur"],
    "Anatomie",
    "Géode si profonde.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Bord de l’articulation", "Centre de la diaphyse", "Crête iliaque", "Pulpe du doigt")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-196-28", "196-05", "biologie", "Polyarthrite rhumatoïde", "unique", 7,
    "DAS28 : quelle articulation n’est pas comptée ?",
    ["Cheville et pied"],
    ["28 sites", "Examiner tout de même"],
    "Biologie",
    "Coude, MCP, IPP inclus.",
    ("Société française de rhumatologie · Recommandations pour la prise en charge de la polyarthrite rhumatoïde, 2024", "https://sfr.larhumatologie.fr"), saisie=unique("+Cheville et pied", "Genou", "Épaule", "Poignet")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-196-29", "196-11", "complications", "Polyarthrite rhumatoïde", "unique", 7,
    "Nodules rhumatoïdes du poumon et silice : quel syndrome ?",
    ["Caplan"],
    ["Mineur de charbon", "Pneumoconiose"],
    "Complication",
    "Nodules multiples, arrondis, périphériques.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Caplan", "Felty", "Löfgren", "Reiter")))
C(Carte("v71-196-01", "196-12", "imagerie", "Voir l’inflammation", "unique", 5,
    "Doigts raides, radiographies normales, doute clinique : quelle imagerie au lit du malade ?",
    ["Échographie articulaire"],
    ["Doppler", "Synovite"],
    "Examen",
    "Le Doppler montre l’inflammation active. L’IRM fait aussi bien, mais coûte plus.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Échographie articulaire", "Scintigraphie", "Arthroscanner", "Radiographie du bassin")))
C(Carte("v71-196-02", "196-12", "imagerie", "Pied rhumatoïde", "unique", 7,
    "Polyarthrite rhumatoïde : quel cliché, en plus des mains, montre les érosions précoces ?",
    ["Avant-pieds de face"],
    ["Cinquième métatarsien", "Asymptomatique parfois"],
    "Cliché",
    "La tête du 5e métatarsien est souvent touchée la première, même sans douleur.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Avant-pieds de face", "Genoux de profil", "Coudes de face", "Rachis lombaire")))
C(Carte("v71-196-03", "196-12", "complications", "Cou et intubation", "unique", 7,
    "PR ancienne, nuque douloureuse, décharges dans les bras : quelle atteinte du cou ?",
    ["Luxation atlas-axis"],
    ["Clichés en flexion", "Risque d’intubation"],
    "Atteinte",
    "Le ligament transverse est détruit. Prévenir l’anesthésiste évite une compression de la moelle.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Luxation atlas-axis", "Hernie discale C6", "Torticolis", "Arthrose lombaire")))
C(Carte("v71-196-04", "196-12", "imagerie", "Encoche osseuse", "unique", 7,
    "Synovite rongeant l’os hors du cartilage : où regarder l’érosion ?",
    ["Au bord de l’articulation"],
    ["Zone nue", "Érosion marginale"],
    "Endroit",
    "La membrane synoviale touche l’os là où il n’a pas de cartilage.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Au bord de l’articulation", "Au milieu de la diaphyse", "Au centre du cartilage", "Sur la plaque de croissance")))
C(Carte("v71-196-05", "196-12", "imagerie", "Avant-pied et PR", "unique", 6,
    "Quel os du pied s’érode en premier dans la polyarthrite rhumatoïde ?",
    ["5e métatarsien"],
    ["Tête externe", "Clichés de face des avant-pieds"],
    "Os",
    "Les pieds sont parfois érodés quand les mains sont intactes.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+5e métatarsien", "Calcanéum", "Cuboïde", "1er cunéiforme")))
C(Carte("v71-196-06", "196-12", "imagerie", "Écho des mains", "unique", 6,
    "Que montre l’échographie quand la radiographie d’une PR est encore normale ?",
    ["Synovites"],
    ["Doppler actif", "Érosions minimes"],
    "Lésion",
    "Le signal Doppler annonce les futures destructions.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Synovites", "Ostéophytes", "Calculs", "Tophus")))
C(Carte("v71-196-07", "196-03", "signes", "Articulations épargnées", "unique", 3,
    "Quelle atteinte des mains plaide contre une polyarthrite rhumatoïde ?",
    ["Interphalangiennes distales"],
    ["Arthrose, psoriasis", "Bout des doigts"],
    "Articulations",
    "Leur gonflement fait chercher un psoriasis ou une goutte.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Interphalangiennes distales", "Métacarpophalangiennes", "Interphalangiennes proximales", "Poignets")))
C(Carte("v71-196-08", "196-03", "scores", "Points des petites articulations", "unique", 8,
    "Combien de points valent plus de dix articulations dans le score ACR/EULAR ?",
    ["5"],
    ["Dont une petite", "Total de 6 pour classer"],
    "Points",
    "Sérologie jusqu’à 3, inflammation 1, durée 1.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+5", "1", "3", "10")))
C(Carte("v71-196-09", "196-03", "signes", "Raideur du matin", "unique", 3,
    "À partir de quel temps de dérouillage pense-t-on à une polyarthrite ?",
    ["Plus de 30 minutes"],
    ["Dérouillage", "Réveils nocturnes"],
    "Durée",
    "Dans l’arthrose, la raideur cède en quelques minutes.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Plus de 30 minutes", "Moins de 5 minutes", "Moins de 10 minutes", "Plus de 24 heures")))
C(Carte("v71-196-10", "196-03", "etiologies", "Virus des articulations", "unique", 6,
    "Quel virus d’enfant mime une polyarthrite rhumatoïde débutante ?",
    ["Parvovirus B19"],
    ["Institutrice", "Guérit en six semaines"],
    "Virus",
    "D’où la règle : six semaines de durée avant de conclure.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Parvovirus B19", "Rotavirus", "HHV-6", "Coxsackie")))
C(Carte("v71-196-11", "196-03", "imagerie", "Synoviale rouge à l’écran", "unique", 5,
    "Quel examen montre la vascularisation d’une synoviale enflammée ?",
    ["Échographie Doppler"],
    ["Au lit du patient", "Sans irradiation"],
    "Examen",
    "Il détecte des synovites que la palpation manque.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Échographie Doppler", "Radiographie standard", "Scanner sans injection", "Densitométrie")))
C(Carte("v71-196-12", "196-03", "biologie", "Anti-CCP", "unique", 4,
    "Quelle maladie articulaire évoquent des anti-CCP à taux élevé ?",
    ["Polyarthrite rhumatoïde"],
    ["Très spécifiques", "Raideur du matin"],
    "Maladie",
    "Ils peuvent précéder les premiers symptômes de plusieurs années.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Polyarthrite rhumatoïde", "Goutte", "Spondyloarthrite", "Arthrose digitale")))
C(Carte("v71-196-13", "196-11", "medicaments", "Les articulations vont mieux, les doigts non", "unique", 6,
    "PR bien contrôlée mais nodules des mains qui se multiplient : quel phénomène ?",
    ["Nodulose induite par le méthotrexate"],
    ["Discordance avec l’activité", "Discuter un relais"],
    "Phénomène",
    "Ces nodules régressent à l’arrêt du traitement.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Nodulose induite par le méthotrexate", "Poussée de la polyarthrite", "Tophus sous diurétique", "Calcinose de la sclérodermie")))
C(Carte("v71-196-14", "196-11", "sante-publique", "Pas chez tout le monde", "unique", 4,
    "Quelle proportion de patients atteints de PR développe des nodules sous-cutanés ?",
    ["10 à 20 %"],
    ["Facteur rhumatoïde positif", "Formes sévères"],
    "Proportion",
    "Leur fréquence baisse avec les traitements modernes.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+10 à 20 %", "1 à 2 %", "50 à 60 %", "80 à 90 %")))
C(Carte("v71-196-15", "196-11", "signes", "Blanc crayeux sous la peau", "unique", 3,
    "Dépôt d’urate visible à l’oreille ou au coude : quel nom porte-t-il ?",
    ["Tophus goutteux"],
    ["Uricémie élevée", "Matière crayeuse"],
    "Nom",
    "Il peut s’ulcérer et laisser sourdre une matière blanche.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Tophus goutteux", "Nodule rhumatoïde", "Xanthome tubéreux", "Kyste synovial")))
C(Carte("v71-196-16", "196-11", "signes", "Sous les doigts", "unique", 4,
    "Palpation d’un nodule de PR : quelles caractéristiques ?",
    ["Ferme, mobile"],
    ["Indolore", "Crêtes ulnaires"],
    "Caractéristiques",
    "Un nodule au contact du périoste peut être moins libre.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Ferme, mobile", "Molle, fluctuante", "Pierreuse, fixée", "Pulsatile, réductible")))
C(Carte("v71-196-17", "196-11", "complications", "Découverte sur la radio", "unique", 4,
    "Quel viscère héberge le plus souvent un nodule rhumatoïde ?",
    ["Poumon"],
    ["Sous-pleural", "Diagnostic différentiel : cancer"],
    "Organe",
    "Une excavation ou un pneumothorax sont possibles.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Poumon", "Foie", "Rein", "Rate")))
C(Carte("v71-196-18", "196-11", "biologie", "Au microscope", "unique", 5,
    "Que trouve l’anatomopathologiste au centre d’un nodule rhumatoïde ?",
    ["Nécrose fibrinoïde"],
    ["Histiocytes en palissade", "Biopsie rarement utile"],
    "Lésion",
    "La couronne d’histiocytes en palissade est caractéristique.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Nécrose fibrinoïde", "Nécrose caséeuse", "Cristaux d’urate", "Tissu adipeux mature")))
C(Carte("v71-196-19", "196-11", "prises-en-charge", "Il ne gêne pas", "unique", 3,
    "Nodule de PR sans douleur ni ulcération : que proposer ?",
    ["Abstention"],
    ["Récidive après chirurgie", "Protéger les points d’appui"],
    "Conduite",
    "On opère en cas de compression ou d’ulcération.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Abstention", "Exérèse chirurgicale", "Ponction évacuatrice", "Infiltration systématique")))
C(Carte("v71-196-20", "196-11", "etiologies", "Mineur et polyarthritique", "unique", 5,
    "Pneumoconiose et PR avec nodules pulmonaires : quel éponyme ?",
    ["Caplan"],
    ["Silice ou charbon", "Nodules multiples périphériques"],
    "Éponyme",
    "La radio évolue par poussées.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 196", "https://www.lecofer.org"), saisie=unique("+Caplan", "Felty", "Sjögren", "Löfgren")))
C(Carte("v71-196-21", "196-08", "medicaments", "Une fois par semaine", "unique", 1,
    "PR récente à six articulations gonflées : quel traitement de fond débuter ?",
    ["Méthotrexate"],
    ["Hebdomadaire", "Contraception"],
    "Molécule",
    "On vérifie foie, rein, hémogramme et radiographie du thorax.",
    ("EULAR · Recommendations for the management of rheumatoid arthritis, 2022 update, Ann Rheum Dis 2023", "https://doi.org/10.1136/ard-2022-223356"), saisie=unique("+Méthotrexate", "Colchicine", "Allopurinol", "Paracétamol")))
C(Carte("v71-196-22", "196-08", "medicaments", "Monter jusqu’à la bonne dose", "unique", 4,
    "Méthotrexate débuté à 10 mg par semaine : quel palier hebdomadaire atteindre en deux mois ?",
    ["15 à 25 mg"],
    ["Environ 0,3 mg/kg", "Voie sous-cutanée possible"],
    "Palier",
    "La voie sous-cutanée améliore l’absorption.",
    ("EULAR · Recommendations for the management of rheumatoid arthritis, 2022 update, Ann Rheum Dis 2023", "https://doi.org/10.1136/ard-2022-223356"), saisie=unique("+15 à 25 mg", "2,5 à 5 mg", "40 à 60 mg", "100 à 150 mg")))
C(Carte("v71-196-23", "196-08", "medicaments", "Une alerte européenne", "unique", 5,
    "Tofacitinib chez un fumeur de 68 ans : que dit l’agence européenne ?",
    ["Faute d’alternative seulement"],
    ["Infarctus, cancers, thromboses", "Réévaluation de 2022-2023"],
    "Position",
    "Les risques sont cardiovasculaires, thrombotiques et tumoraux.",
    ("EULAR · Recommendations for the management of rheumatoid arthritis, 2022 update, Ann Rheum Dis 2023", "https://doi.org/10.1136/ard-2022-223356"), saisie=unique("+Faute d’alternative seulement", "En première intention", "Uniquement avant 40 ans", "Sans précaution particulière")))
C(Carte("v71-196-24", "196-08", "medicaments", "Compatible avec bébé", "unique", 3,
    "Arrêt du méthotrexate pour concevoir : quel relais de fond prescrire ?",
    ["Sulfasalazine"],
    ["Avec des folates", "Aussi l’hydroxychloroquine"],
    "Relais",
    "On y associe de l’acide folique.",
    ("EULAR · Recommendations for the management of rheumatoid arthritis, 2022 update, Ann Rheum Dis 2023", "https://doi.org/10.1136/ard-2022-223356"), saisie=unique("+Sulfasalazine", "Léflunomide", "Mycophénolate", "Cyclophosphamide")))
C(Carte("v71-196-25", "196-08", "medicaments", "Le comprimé du surlendemain", "unique", 1,
    "Aphtes et transaminases sous méthotrexate : quel complément aurait dû être prescrit ?",
    ["Acide folique"],
    ["Un autre jour que la prise", "5 à 10 mg par semaine"],
    "Complément",
    "On le prend un autre jour que le méthotrexate.",
    ("EULAR · Recommendations for the management of rheumatoid arthritis, 2022 update, Ann Rheum Dis 2023", "https://doi.org/10.1136/ard-2022-223356"), saisie=unique("+Acide folique", "Vitamine D", "Fer", "Vitamine C")))
