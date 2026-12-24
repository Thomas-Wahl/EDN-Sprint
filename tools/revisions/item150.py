"""Item 150 · Otites infectieuses de l’adulte et de l’enfant."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

HAS = ("HAS-SPILF-GPIP 2016, actualisé 2021 · Choix et durées d’antibiothérapie : otite moyenne aiguë de l’enfant et de l’adulte", "https://www.has-sante.fr")
ORL = ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org")
PILLY = ("CMIT · ECN.Pilly, otites", "https://www.infectiologie.com")

LOT = Lot(items=[150], theme={150: "orl"}, icone={150: "ear"}, etiquette={150: "Otites"})
C = LOT.cartes.append

C(Carte("oto-def", "150-01", "maladies", "Types d’otites", "match", 1,
    "Associe chaque type d’otite à sa définition.",
    ["OMA purulente : épanchement inflammatoire ; OSM : épanchement sans inflammation ; externe : conduit"],
    ["Tympan", "Conduit auditif"],
    "Définitions",
    "Otalgie : douleur de l’oreille, d’origine otologique ou projetée (dent, ATM, pharynx, larynx). OMA congestive : tympan congestif sans épanchement, souvent virale. OMA purulente : épanchement rétrotympanique inflammatoire (tympan bombé, opaque) ou otorrhée purulente, avec signes fonctionnels et généraux. Otite séromuqueuse : épanchement rétrotympanique sans signe inflammatoire aigu, chronique au-delà de 3 mois. Otite externe : infection de la peau du conduit auditif externe. Otite moyenne chronique : inflammation de l’oreille moyenne de plus de 3 mois, avec ou sans perforation ou cholestéatome.",
    ORL, saisie=appariement(("OMA congestive", "Tympan rouge sans épanchement"), ("OMA purulente", "Épanchement rétrotympanique inflammatoire"), ("Otite séromuqueuse", "Épanchement sans inflammation aiguë"), ("Otite externe", "Infection de la peau du conduit"))))
C(Carte("oto-otalgie", "150-01", "signes", "Otalgie projetée", "single", 2,
    "Otalgie avec otoscopie normale chez un fumeur : à quoi penser ?",
    ["Cancer du pharyngolarynx"],
    ["Otalgie réflexe", "Examen ORL complet"],
    "Otalgie",
    "Une otalgie avec otoscopie normale est une otalgie réflexe ou projetée : origine dentaire, articulation temporomandibulaire, pharynx (angine), larynx ou rachis cervical. Chez un adulte alcoolotabagique, une otalgie unilatérale persistante impose un examen ORL complet avec nasofibroscopie à la recherche d’un cancer de l’oropharynx, de l’hypopharynx ou du larynx.",
    ORL, saisie=unique("+Cancer du pharyngolarynx", "Otite externe débutante", "Bouchon de cérumen", "Otite séromuqueuse")))
C(Carte("oto-epidemio", "150-02", "germes", "Épidémiologie de l’OMA", "truefalse", 2,
    "Épidémiologie de l’OMA : vrai ou faux ?",
    ["Pic entre 6 et 24 mois, pneumocoque et H. influenzae"],
    ["Pneumocoque", "Crèche"],
    "Épidémiologie",
    "L’OMA est l’infection bactérienne la plus fréquente de l’enfant, avec un pic entre 6 mois et 2 ans, en hiver, favorisée par la vie en collectivité, le tabagisme passif et l’absence d’allaitement. Principaux germes : Streptococcus pneumoniae, Haemophilus influenzae (souvent avec conjonctivite purulente : syndrome otite-conjonctivite), Moraxella catarrhalis. C’est l’une des premières causes de prescription d’antibiotiques chez l’enfant. La vaccination antipneumococcique a modifié l’écologie mais ne supprime pas l’OMA.",
    PILLY, saisie=vrai_faux("V Le pic d’incidence se situe entre 6 mois et 2 ans | Le pic d’incidence se situe entre 10 et 15 ans", "V Le pneumocoque est un germe majeur | Le pneumocoque est un germe rare", "V H. influenzae est évoqué devant une conjonctivite purulente associée | Le pneumocoque est évoqué devant une conjonctivite purulente associée", "F L’OMA est rare en collectivité | L’OMA est fréquente en collectivité", "F Le staphylocoque doré est le premier germe de l’OMA | Le staphylocoque doré est un germe rare de l’OMA")))
C(Carte("oto-physio", "150-03", "mecanismes", "Physiopathologie de l’OMA", "order", 2,
    "Classe les étapes de la constitution d’une OMA purulente.",
    ["Rhinopharyngite virale, dysfonction tubaire, épanchement, surinfection bactérienne"],
    ["Trompe d’Eustache", "Rhinopharyngite"],
    "Physiopathologie",
    "L’OMA complique le plus souvent une rhinopharyngite virale : l’inflammation obstrue la trompe d’Eustache (courte et horizontale chez le jeune enfant), la caisse du tympan se ventile mal, un épanchement se forme, puis les bactéries du rhinopharynx (pneumocoque, H. influenzae, M. catarrhalis) y migrent et le surinfectent.",
    ORL, saisie=ordre("Rhinopharyngite virale", "Dysfonction de la trompe d’Eustache", "Épanchement dans la caisse du tympan", "Surinfection bactérienne de l’épanchement", "OMA purulente")))
C(Carte("oto-diag", "150-04", "signes", "Diagnostic de l’OMA purulente", "multi", 1,
    "Quels signes otoscopiques définissent l’OMA purulente ?",
    ["Tympan bombant ou opaque, ou otorrhée purulente"],
    ["Examiner les deux oreilles", "Épanchement"],
    "Diagnostic",
    "Le diagnostic d’OMA est clinique et repose sur l’otoscopie bilatérale, après nettoyage du conduit si besoin, chez un enfant présentant des signes fonctionnels (otalgie, irritabilité, pleurs, troubles du sommeil) et généraux (fièvre). OMA purulente : inflammation tympanique (congestion) associée à un épanchement rétrotympanique (tympan bombant, opaque, effacement des reliefs) ou à une otorrhée purulente par perforation spontanée. Une simple rougeur du tympan peut être due aux pleurs ou à la fièvre et ne suffit pas.",
    HAS, saisie=multiple("+Tympan bombant", "+Tympan opaque avec effacement des reliefs", "+Otorrhée purulente", "+Otoscopie bilatérale", "Tympan rouge isolé chez un enfant qui pleure", "Bouchon de cérumen")))
C(Carte("oto-imagerie", "150-05", "imagerie", "Imagerie devant une otite", "multi", 2,
    "Quand demander un scanner devant une otite ?",
    ["Mastoïdite, complication intracrânienne, otite externe nécrosante, cholestéatome"],
    ["Gravité", "Scanner des rochers"],
    "Imagerie",
    "Aucune imagerie n’est indiquée pour une OMA ou une otite externe non compliquée. Scanner des rochers (injecté) en cas de suspicion de mastoïdite ou de complication (paralysie faciale, labyrinthite), complété par une IRM cérébrale si suspicion de complication intracrânienne (méningite, abcès, thrombophlébite). Otite externe nécrosante (sujet âgé diabétique) : scanner et IRM, voire scintigraphie. Otite chronique : scanner avant chirurgie d’un cholestéatome.",
    ORL, saisie=multiple("+Suspicion de mastoïdite", "+Suspicion de complication intracrânienne", "+Otite externe nécrosante", "+Bilan d’un cholestéatome", "OMA purulente de l’enfant de 3 ans", "Otite séromuqueuse simple")))
C(Carte("oto-abx-enfant", "150-06", "medicaments", "Antibiothérapie de l’OMA de l’enfant", "single", 1,
    "OMA purulente chez un enfant de {6-23} mois : traitement ?",
    ["Amoxicilline 80-90 mg/kg/j, 10 jours"],
    ["Moins de 2 ans", "10 jours"],
    "Stratégie initiale",
    "OMA purulente avant 2 ans : antibiothérapie systématique par amoxicilline 80 à 90 mg/kg/j en 2 prises, 10 jours. Après 2 ans : antibiothérapie si symptômes marqués (fièvre élevée, otalgie intense) ; sinon abstention possible avec réévaluation à 48-72 heures ; durée 5 jours. Syndrome otite-conjonctivite (H. influenzae) : amoxicilline-acide clavulanique. Allergie à la pénicilline sans contre-indication aux céphalosporines : cefpodoxime ; contre-indication aux bêtalactamines : cotrimoxazole chez l’enfant (pristinamycine chez l’adulte). Traitements associés : paracétamol, lavages de nez ; ni gouttes auriculaires ni AINS en routine.",
    HAS, saisie=unique("+Amoxicilline 80-90 mg/kg/j, 10 jours", "Amoxicilline 50 mg/kg/j, 5 jours", "Abstention et réévaluation", "Ceftriaxone en dose unique")))
C(Carte("oto-abx-strategie", "150-06", "prises-en-charge", "Stratégie selon la forme d’OMA", "sort", 2,
    "Antibiotique d’emblée ou pas d’antibiotique d’emblée ?",
    ["Antibiotique : OMA purulente avant 2 ans ou bruyante ; pas : OMA congestive, séromuqueuse"],
    ["Âge", "Intensité"],
    "Stratégie",
    "Pas d’antibiotique : OMA congestive, otite séromuqueuse, OMA purulente peu symptomatique après 2 ans (réévaluation à 48-72 heures). Antibiotique d’emblée : OMA purulente avant 2 ans, OMA purulente bruyante après 2 ans (fièvre élevée, otalgie intense), otorrhée purulente, OMA purulente de l’adulte (amoxicilline 5 jours).",
    HAS, saisie=tri("Antibiotique d’emblée", "Pas d’antibiotique d’emblée", a=["OMA purulente à 1 an", "OMA purulente avec fièvre à 39,5 °C à 4 ans", "OMA purulente de l’adulte"], b=["OMA congestive", "Otite séromuqueuse", "OMA purulente peu symptomatique à 5 ans"])))
C(Carte("oto-complications", "150-07", "complications", "Complications de l’OMA", "multi", 2,
    "Quelles sont des complications de l’OMA ?",
    ["Mastoïdite, paralysie faciale, labyrinthite, méningite, abcès cérébral"],
    ["Décollement du pavillon", "Extension endocrânienne"],
    "Complications",
    "Complications de l’OMA : mastoïdite (décollement du pavillon, comblement du sillon rétroauriculaire, tuméfaction inflammatoire), paralysie faciale périphérique, labyrinthite (vertiges, surdité de perception), méningite (surtout à pneumocoque), abcès cérébral, thrombophlébite du sinus latéral, et passage à l’otite séromuqueuse ou chronique. Elles sont devenues rares grâce à l’antibiothérapie.",
    ORL, saisie=multiple("+Mastoïdite", "+Paralysie faciale périphérique", "+Labyrinthite", "+Méningite", "Épistaxis", "Conjonctivite purulente isolée")))
C(Carte("oto-externe-diag", "150-08", "signes", "Diagnostic de l’otite externe", "single", 1,
    "Otalgie intense augmentée par la traction du pavillon après baignade : diagnostic ?",
    ["Otite externe"],
    ["Traction du pavillon", "Baignade"],
    "Conduit auditif",
    "L’otite externe (otite du baigneur) donne une otalgie intense, insomniante, majorée par la traction du pavillon et la pression du tragus, avec un conduit auditif œdématié, inflammatoire, parfois une otorrhée ; le tympan, s’il est visible, est normal. Germes : Pseudomonas aeruginosa, Staphylococcus aureus ; mycose (Aspergillus, Candida) en cas d’otorrhée chronique. Chez un sujet âgé diabétique ou immunodéprimé, une otalgie persistante avec tissu de granulation du conduit fait craindre une otite externe nécrosante (urgence).",
    ORL, saisie=unique("+Otite externe", "OMA purulente fébrile", "Otite séromuqueuse", "Mastoïdite")))
C(Carte("oto-osm-diag", "150-08", "signes", "Diagnostic de l’otite séromuqueuse", "truefalse", 2,
    "Otite séromuqueuse : vrai ou faux ?",
    ["Épanchement sans inflammation, surdité de transmission"],
    ["Tympanométrie", "Cavum chez l’adulte"],
    "Otite séromuqueuse",
    "L’otite séromuqueuse est un épanchement rétrotympanique sans inflammation aiguë, chronique au-delà de 3 mois. Chez l’enfant (2 à 6 ans), elle se révèle par une hypoacousie (retard de langage, difficultés scolaires) ou des OMA à répétition ; otoscopie : tympan mat, rétracté ou bombé, niveau liquidien ou bulles ; tympanogramme plat ; surdité de transmission à l’audiométrie. Chez l’adulte, une otite séromuqueuse unilatérale impose une nasofibroscopie à la recherche d’un cancer du cavum.",
    ORL, saisie=vrai_faux("V Elle donne une surdité de transmission | Elle donne une surdité de perception", "V Le tympanogramme est plat | Le tympanogramme est normal", "V Chez l’adulte unilatérale, elle impose l’examen du cavum | Chez l’adulte unilatérale, elle se surveille sans examen du cavum", "F Elle donne une otalgie fébrile intense | Elle est habituellement indolore et non fébrile", "F Elle impose une antibiothérapie | Elle ne relève pas d’une antibiothérapie systématique")))
C(Carte("oto-externe-ttt", "150-09", "medicaments", "Traitement de l’otite externe", "multi", 1,
    "Quel traitement pour une otite externe non compliquée ?",
    ["Gouttes auriculaires antibiotiques, antalgiques, oreille au sec"],
    ["Traitement local", "Pas d’antibiotique oral"],
    "Otite externe",
    "Otite externe non compliquée : traitement local par gouttes auriculaires antibiotiques (ciprofloxacine ou association antibiotique-corticoïde), 7 jours, après nettoyage ou aspiration du conduit ; mèche si le conduit est très œdématié ; antalgiques ; protéger l’oreille de l’eau. Pas d’antibiotique par voie générale, sauf otite externe nécrosante (fluoroquinolone antipseudomonas prolongée, contrôle du diabète). Les gouttes contenant un aminoside sont contre-indiquées si le tympan est perforé (ototoxicité).",
    PILLY, saisie=multiple("+Gouttes auriculaires antibiotiques", "+Antalgiques", "+Éviter l’eau dans l’oreille", "+Nettoyage du conduit", "Amoxicilline orale", "Paracentèse")))
C(Carte("oto-osm-ttt", "150-09", "prises-en-charge", "Traitement de l’otite séromuqueuse", "single", 2,
    "Otite séromuqueuse bilatérale depuis 4 mois avec surdité de 35 dB chez l’enfant : traitement ?",
    ["Aérateurs transtympaniques"],
    ["Retentissement auditif", "Pas d’antibiotique"],
    "Otite séromuqueuse",
    "L’otite séromuqueuse guérit souvent spontanément : surveillance (avec lavages de nez, ablation des végétations adénoïdes si elles sont obstructives). Les aérateurs transtympaniques (yoyos) sont indiqués en cas d’évolution supérieure à 3 mois avec retentissement auditif (perte supérieure à 30 dB, retard de langage) ou de complications (poche de rétraction, OMA récidivantes). Antibiotiques, corticoïdes et antihistaminiques n’ont pas d’efficacité durable.",
    ORL, saisie=unique("+Aérateurs transtympaniques", "Amoxicilline 10 jours", "Corticoïdes oraux prolongés", "Simple surveillance sans contrôle auditif")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "oto-diag": "otite-oma",
    "oto-complications": "edn-150-07-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("oto-v-diag", "150-04", "signes", "Diagnostic de l’OMA", "single", 5,
    "Enfant fébrile, tympan rouge mais non bombant, sans épanchement : diagnostic ?",
    ["Otite congestive"],
    ["Otoscopie", "Purulence", "Virale"],
    "Sans antibiotique",
    "Le diagnostic d’OMA purulente repose sur l’otoscopie : tympan bombant ou opaque (épanchement rétrotympanique) ou otorrhée purulente, avec signes fonctionnels ou généraux. Un tympan simplement congestif (rouge, transparence conservée) traduit une otite congestive, souvent virale, sans indication d’antibiotique.",
    ORL, saisie=unique("+Otite congestive", "Otite moyenne aiguë purulente", "Otite séromuqueuse chronique", "Otite externe bactérienne")))
C(Carte("oto-w-diag", "150-04", "signes", "Diagnostic de l’OMA", "single", 6,
    "OMA purulente : signe otoscopique ?",
    ["Tympan bombant"],
    ["Épanchement", "Pus", "Inflammation"],
    "Aspect tympanique",
    "OMA purulente : inflammation tympanique (congestion) + épanchement rétrotympanique (bombement, opacité) ou otorrhée purulente. Tympan rouge seul (congestion) : OMA congestive, souvent virale.",
    HAS, saisie=unique("+Tympan bombant", "Tympan rétracté", "Tympan normal", "Conduit auditif externe œdématié")))
C(Carte("oto-w-pec1", "150-06", "medicaments", "Prise en charge de l’OMA", "single", 6,
    "OMA purulente chez un enfant de {3-6} ans peu symptomatique : attitude ?",
    ["Abstention antibiotique, réévaluation"],
    ["Après 2 ans", "Symptômes légers", "48-72 h"],
    "Selon âge et symptômes",
    "OMA purulente : antibiotique d’emblée avant 2 ans ; après 2 ans si symptômes intenses, sinon antalgiques et réévaluation à 48-72 h. Amoxicilline 80-90 mg/kg/j, 10 j avant 2 ans, 5 j après.",
    HAS, saisie=unique("+Abstention antibiotique, réévaluation", "Ceftriaxone IM", "Paracentèse", "Amoxicilline dix jours")))
C(Carte("oto-w-pec2", "150-06", "medicaments", "Prise en charge de l’OMA", "single", 6,
    "OMA purulente avec conjonctivite purulente : antibiotique ?",
    ["Amoxicilline-acide clavulanique"],
    ["Haemophilus influenzae", "Bêtalactamase", "Syndrome otite-conjonctivite"],
    "Germe suspecté",
    "Syndrome otite-conjonctivite : Haemophilus influenzae souvent producteur de bêtalactamase, d’où amoxicilline-acide clavulanique ; sinon amoxicilline seule en première intention.",
    HAS, saisie=unique("+Amoxicilline-acide clavulanique", "Amoxicilline", "Azithromycine", "Pristinamycine")))
C(Carte("oto-w-ext", "150-09", "medicaments", "Otite externe et séromuqueuse", "single", 6,
    "Otite externe aiguë non compliquée : traitement ?",
    ["Gouttes auriculaires antibiotiques"],
    ["Traitement local", "Antalgiques", "Pas d’eau"],
    "Voie d’administration",
    "Otite externe : gouttes auriculaires (antibiotique ± corticoïde), antalgiques, éviter l’eau ; pas d’antibiotique général sauf extension, diabète, immunodépression (otite externe nécrosante).",
    ORL, saisie=unique("+Gouttes auriculaires antibiotiques", "Amoxicilline orale", "Paracentèse", "Corticothérapie générale")))
C(Carte("oto-w-osm", "150-09", "prises-en-charge", "Otite externe et séromuqueuse", "single", 6,
    "Otite séromuqueuse récente sans surdité gênante chez l’enfant : conduite ?",
    ["Surveillance"],
    ["Résolution spontanée", "Trois mois", "Audiométrie"],
    "Attitude initiale",
    "Otite séromuqueuse : guérison spontanée fréquente ; surveillance 3 mois. Aérateurs transtympaniques si persistance > 3 mois avec surdité ≥ 30 dB, retard de langage ou complication.",
    ORL, saisie=unique("+Surveillance", "Antibiotique", "Corticoïdes oraux", "Aérateurs transtympaniques en urgence")))
C(Carte("oto-w-dg", "150-08", "signes", "Diagnostic de l’otite externe et séromuqueuse", "single", 6,
    "Otite séromuqueuse : aspect du tympan à l’otoscopie ?",
    ["Mat, avec niveau liquidien"],
    ["Ambré", "Bulles", "Rétraction"],
    "Épanchement non inflammatoire",
    "OSM : tympan mat, ambré ou bleuté, parfois rétracté, avec niveau liquidien ou bulles, sans signe inflammatoire ; hypoacousie de transmission (tympanogramme plat).",
    ORL, saisie=unique("+Mat, avec niveau liquidien", "Rouge, bombant et douloureux", "Perforé avec otorrhée", "Strictement normal avec triangle lumineux")))
C(Carte("oto-w-def", "150-01", "signes", "Définitions des otites", "single", 6,
    "Otalgie avec otoscopie normale : nom de cette otalgie ?",
    ["Otalgie réflexe"],
    ["Projetée", "Pharynx", "Larynx"],
    "Origine extra-otologique",
    "Otalgie réflexe (projetée) : otoscopie normale, origine dentaire, pharyngée, laryngée (cancer chez le fumeur), articulation temporo-mandibulaire. Otite : inflammation de l’oreille externe, moyenne ou interne.",
    ORL, saisie=unique("+Otalgie réflexe", "Otite séromuqueuse", "Otite externe", "Otite moyenne aiguë congestive débutante")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("oto-y-ex1", "150-09", "medicaments", "Gouttes et tympan perforé", "truefalse", 5,
    "Otite externe et gouttes auriculaires : vrai ou faux ?",
    ["Vrai"],
    ["Tympan", "Ototoxicité", "Mèche"],
    "Gouttes",
    "Otite externe non compliquée : gouttes auriculaires (association antibiotique-corticoïde), antalgiques, oreille au sec, mèche si le conduit est très œdématié ; pas d’antibiotique général sauf extension ou otite externe nécrosante. Les gouttes contenant un aminoside sont contre-indiquées si le tympan est perforé.",
    ORL, saisie=vrai_faux("V Les aminosides en gouttes sont contre-indiqués si le tympan est perforé | Les aminosides en gouttes sont préférés si le tympan est perforé",
                        "V Une mèche se pose si le conduit est très œdématié | Une mèche est contre-indiquée",
                        "V L’antibiotique général est réservé aux extensions | L’antibiotique général est la règle")))
C(Carte("oto-y-ex2", "150-09", "maladies", "Otite externe nécrosante", "single", 5,
    "Diabétique âgé, otalgie intense persistante sous gouttes, otorrhée : diagnostic ?",
    ["Otite externe nécrosante"],
    ["Pseudomonas", "Os", "Scanner"],
    "Maligne",
    "Otite externe nécrosante (maligne) : sujet âgé diabétique, Pseudomonas aeruginosa, ostéite de la base du crâne ; antibiothérapie générale prolongée.",
    PILLY, saisie=unique("+Otite externe nécrosante", "Otite séromuqueuse", "Bouchon de cérumen", "OMA purulente")))
C(Carte("oto-y-se1", "150-09", "prises-en-charge", "Otite séromuqueuse", "truefalse", 5,
    "Otite séromuqueuse de l’enfant : vrai ou faux ?",
    ["Vrai"],
    ["Spontané", "3 mois", "Végétations"],
    "OSM",
    "L’otite séromuqueuse guérit souvent spontanément : surveillance ; aérateurs transtympaniques indiqués en cas d’évolution supérieure à 3 mois avec retentissement auditif ou complications ; ablation des végétations adénoïdes si elles sont obstructives.",
    HAS, saisie=vrai_faux("V Elle guérit souvent spontanément | Elle nécessite une antibiothérapie prolongée",
                        "V Les aérateurs se discutent après 3 mois avec retentissement | Les aérateurs se posent dès la première semaine",
                        "V L’adénoïdectomie se discute si végétations obstructives | L’adénoïdectomie est contre-indiquée")))
C(Carte("oto-y-se2", "150-09", "medicaments", "OSM et médicaments", "single", 5,
    "Otite séromuqueuse non compliquée : traitement médicamenteux recommandé ?",
    ["Aucun"],
    ["Antibiotique", "Corticoïde", "Surveillance"],
    "Abstention",
    "Ni antibiotique, ni corticoïde, ni antihistaminique n’ont d’efficacité durable dans l’otite séromuqueuse : surveillance, puis aérateurs si persistance avec retentissement.",
    HAS, saisie=unique("+Aucun", "Amoxicilline 3 mois", "Corticoïdes au long cours", "Antihistaminiques prolongés")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("oto-u-def1", "150-01", "maladies", "Otite moyenne chronique", "single", 5,
    "Otite moyenne : durée définissant la chronicité ?",
    ["Plus de 3 mois"],
    ["Oreille moyenne", "Persistance", "Inflammation"],
    "Définition",
    "L’otite moyenne chronique est une inflammation de l’oreille moyenne évoluant depuis plus de 3 mois (otite séromuqueuse, otite chronique simple, cholestéatome).",
    ORL, saisie=unique("+Plus de 3 mois", "Plus de 3 jours", "Plus de 3 semaines", "Plus de 3 ans")))
C(Carte("oto-u-def2", "150-01", "signes", "Otalgie réflexe", "truefalse", 5,
    "Otalgie : vrai ou faux ?",
    ["Otoscopie normale : chercher ailleurs"],
    ["Réflexe", "ATM", "Cancer"],
    "Otalgie",
    "L’otalgie est une douleur de l’oreille ; à otoscopie normale, elle est réflexe (articulation temporo-mandibulaire, dents, pharynx) ; une otalgie unilatérale persistante impose un examen ORL complet avec nasofibroscopie à la recherche d’un cancer.",
    ORL, saisie=vrai_faux("V Une pathologie de l’ATM peut donner une otalgie | L’ATM ne donne pas d’otalgie",
                          "V Une otalgie persistante à otoscopie normale impose une nasofibroscopie | Une otalgie à otoscopie normale ne justifie pas d’examen",
                          "V Une otalgie peut être réflexe | Une otalgie traduit une lésion de l’oreille dans la majorité des cas")))
C(Carte("oto-u-oma1", "150-04", "signes", "Diagnostic de l’OMA", "single", 5,
    "Enfant qui pleure, tympan rouge sans bombement ni épanchement : diagnostic ?",
    ["Pas d’OMA purulente"],
    ["Cris", "Congestion", "Épanchement"],
    "Piège",
    "Le diagnostic d’OMA est clinique, à l’otoscopie (après nettoyage du conduit si besoin), chez un enfant présentant des signes fonctionnels : inflammation tympanique associée à un épanchement rétrotympanique (bombement, opacité) ; une simple rougeur du tympan peut être due aux pleurs.",
    HAS, saisie=unique("+Pas d’OMA purulente", "OMA purulente certaine", "Otite externe maligne", "Cholestéatome")))
C(Carte("oto-u-oma2", "150-04", "signes", "Otoscopie", "multi", 5,
    "OMA purulente : signes à l’otoscopie ?",
    ["Tympan bombant", "Tympan opaque", "Épanchement rétrotympanique"],
    ["Inflammation", "Pus", "Tympan"],
    "Otoscopie",
    "OMA purulente : inflammation tympanique (congestion) associée à un épanchement rétrotympanique : tympan bombant, opaque, parfois otorrhée.",
    HAS, saisie=multiple("+Tympan bombant", "+Tympan opaque", "+Épanchement rétrotympanique", "Tympan rouge isolé chez un enfant qui pleure", "Bouchon de cérumen")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("oto-s-pec1", "150-06", "medicaments", "Allergie et OMA", "single", 6,
    "OMA purulente, allergie à la pénicilline sans contre-indication aux céphalosporines : traitement ?",
    ["Cefpodoxime"],
    ["Céphalosporine", "Orale", "Alternative"],
    "Allergie",
    "OMA purulente : amoxicilline (80-90 mg/kg/j) avant 2 ans ou si symptômes marqués, sinon abstention possible avec réévaluation à 48-72 h ; allergie à la pénicilline sans contre-indication aux céphalosporines : cefpodoxime ; traitements associés : antalgiques, lavages de nez, ni gouttes auriculaires ni AINS en routine.",
    HAS, saisie=unique("+Cefpodoxime", "Ofloxacine", "Gentamicine", "Doxycycline")))
C(Carte("oto-s-pec2", "150-06", "medicaments", "Traitements associés", "single", 5,
    "OMA de l’enfant : traitement associé recommandé ?",
    ["Paracétamol"],
    ["Douleur", "Fièvre", "Symptomatique"],
    "Associés",
    "Traitements associés de l’OMA : antalgique-antipyrétique (paracétamol), lavages de nez ; ni gouttes auriculaires ni AINS ni corticoïdes en routine.",
    HAS, saisie=unique("+Paracétamol", "Gouttes auriculaires antibiotiques", "Corticoïde oral", "AINS en continu")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("oto-q-ext1", "150-08", "complications", "Otite externe nécrosante", "single", 6,
    "Diabétique âgé, otalgie persistante, granulation du conduit : diagnostic à craindre ?",
    ["Otite externe nécrosante"],
    ["Pseudomonas", "Ostéite", "Base du crâne"],
    "Complication",
    "Otite externe : otalgie intense majorée par la traction du pavillon, conduit inflammatoire ; chez le diabétique ou l’immunodéprimé, une otalgie persistante avec tissu de granulation du conduit fait craindre une otite externe nécrosante (Pseudomonas) ; otite séromuqueuse : épanchement sans inflammation, tympan mat avec niveau liquidien, surdité de transmission, chronique au-delà de 3 mois.",
    ORL, saisie=unique("+Otite externe nécrosante", "Eczéma chronique du conduit", "Bouchon de cérumen", "Otite moyenne aiguë perforée")))
C(Carte("oto-q-osm1", "150-08", "seuils", "OSM chronique", "single", 5,
    "Otite séromuqueuse : durée définissant la forme chronique ?",
    ["Plus de 3 mois"],
    ["Persistance", "Épanchement", "Durée"],
    "Définition",
    "L’otite séromuqueuse devient chronique au-delà de 3 mois d’épanchement ; elle se manifeste par une surdité de transmission, avec un tympan mat et un niveau liquidien.",
    ORL, saisie=unique("+Plus de 3 mois", "Plus de 48 heures", "Plus de 2 années", "Plus de 10 ans")))
C(Carte("oto-q-osm2", "150-08", "biologie", "Tympanométrie", "single", 5,
    "Otite séromuqueuse : aspect du tympanogramme ?",
    ["Courbe plate"],
    ["Impédancemétrie", "Compliance", "Épanchement"],
    "Examen",
    "L’impédancemétrie montre une courbe plate (type B) traduisant l’épanchement rétrotympanique ; l’audiométrie montre une surdité de transmission.",
    ORL, saisie=unique("+Courbe plate", "Pic centré normal", "Pic décalé positif", "Courbe en cloche haute")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("oto-b-img1", "150-05", "imagerie", "Imagerie de l’OMA", "single", 4,
    "Otite moyenne aiguë simple : imagerie ?",
    ["Aucune"],
    ["Clinique", "Otoscopie"],
    "Examen",
    "Aucune imagerie n’est indiquée pour une OMA non compliquée : le diagnostic est otoscopique. Scanner des rochers (± IRM) si complication : mastoïdite, paralysie faciale, labyrinthite, signes neurologiques.",
    HAS, saisie=unique("+Aucune", "Scanner des rochers", "Radiographie de Schüller", "IRM cérébrale")))
C(Carte("oto-b-img2", "150-05", "imagerie", "OMA compliquée", "single", 4,
    "OMA avec paralysie faciale : examen ?",
    ["Scanner des rochers"],
    ["Complication", "Mastoïdite"],
    "Imagerie",
    "Complication d’OMA (mastoïdite, paralysie faciale, labyrinthite, thrombophlébite, méningite) : scanner des rochers injecté, IRM si complication endocrânienne.",
    ORL, saisie=unique("+Scanner des rochers", "Surveillance clinique simple", "Échographie mastoïdienne", "Radiographie du crâne")))
C(Carte("oto-b-img3", "150-05", "imagerie", "Otite externe nécrosante", "single", 5,
    "Otalgie persistante, sujet âgé diabétique : imagerie ?",
    ["Scanner, voire scintigraphie"],
    ["Pseudomonas", "Ostéite"],
    "Bilan",
    "Otite externe nécrosante (« maligne ») du sujet âgé diabétique : scanner du rocher, voire scintigraphie ou IRM pour l’extension de l’ostéite de la base du crâne.",
    ORL, saisie=unique("+Scanner, voire scintigraphie", "Audiogramme", "Radiographie panoramique dentaire", "Échographie")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("oto-t-cmp1", "150-07", "complications", "Mastoïdite", "multiple", 4,
    "Mastoïdite aiguë : signes ?",
    ["Décollement du pavillon", "Comblement du sillon rétroauriculaire", "Tuméfaction inflammatoire"],
    ["Rare", "Scanner"],
    "Complications de l’OMA",
    "Mastoïdite : décollement du pavillon, comblement du sillon rétroauriculaire, tuméfaction inflammatoire rétroauriculaire ; complications devenues rares grâce à l’antibiothérapie : mastoïdite, paralysie faciale, labyrinthite, méningite, abcès cérébral, thrombophlébite du sinus latéral ; passage à l’otite séromuqueuse.",
    ORL, saisie=multiple("+Décollement du pavillon", "+Comblement du sillon rétroauriculaire", "+Tuméfaction inflammatoire", "Vésicules du conduit", "Otorrhée claire")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("oto-i-phy1", "150-03", "mecanismes", "OMA : physiopathologie", "multiple", 4,
    "OMA du jeune enfant : facteurs physiopathologiques ?",
    ["Trompe d’Eustache courte et horizontale", "Rhinopharyngite virale préalable", "Surinfection par la flore du rhinopharynx", "Hypertrophie adénoïdienne"],
    ["Caisse du tympan", "Ventilation"],
    "Enfant",
    "L’OMA complique une rhinopharyngite virale : la trompe d’Eustache, courte et horizontale chez le jeune enfant, se dysfonctionne, l’oreille moyenne est envahie par la flore du rhinopharynx (pneumocoque, Haemophilus influenzae, Moraxella catarrhalis).",
    PILLY, saisie=multiple("+Trompe d’Eustache courte et horizontale", "+Rhinopharyngite virale préalable", "+Surinfection par la flore du rhinopharynx", "+Hypertrophie adénoïdienne", "Perforation tympanique initiale", "Bouchon de cérumen")))
C(Carte("oto-i-phy2", "150-03", "germes", "OMA : bactéries", "multiple", 3,
    "OMA purulente : bactéries en cause ?",
    ["Pneumocoque", "Haemophilus influenzae", "Moraxella catarrhalis"],
    ["Rhinopharynx", "Conjonctivite"],
    "Germes",
    "Germes de l’OMA : Streptococcus pneumoniae, Haemophilus influenzae (syndrome otite-conjonctivite), Moraxella catarrhalis, plus rarement streptocoque A.",
    PILLY, saisie=multiple("+Pneumocoque", "+Haemophilus influenzae", "+Moraxella catarrhalis", "Pseudomonas aeruginosa", "Staphylocoque doré")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("oto-c-ab1", "150-06", "medicaments", "Antibiothérapie de l’OMA", "match", 3,
    "Situation d’OMA de l’enfant et traitement : appariez.",
    ["Appariement"],
    ["Otite", "Enfant"],
    "Choix",
    "Amoxicilline seule en première intention ; syndrome otite-conjonctivite (Haemophilus influenzae souvent producteur de bêtalactamase) : amoxicilline-acide clavulanique ; allergie à la pénicilline sans contre-indication aux céphalosporines : cefpodoxime ; après 2 ans, OMA peu symptomatique : abstention possible avec réévaluation à 48-72 heures.",
    HAS, saisie=appariement(("OMA purulente simple", "Amoxicilline"), ("Otite-conjonctivite", "Amoxicilline-acide clavulanique"), ("Allergie pénicilline sans contre-indication céphalosporine", "Cefpodoxime"))))
C(Carte("oto-c-ab2", "150-06", "medicaments", "Traitements associés de l’OMA", "truefalse", 3,
    "OMA de l’enfant, traitements associés : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Otite", "Symptomatique"],
    "Traitements associés",
    "Paracétamol ; ni gouttes auriculaires ni AINS ni corticoïdes en routine ; abstention possible après 2 ans si symptômes modérés, avec réévaluation à 48-72 heures.",
    HAS, saisie=vrai_faux("V Gouttes auriculaires non indiquées | Gouttes auriculaires antibiotiques indiquées", "V Réévaluation à 48-72 h si abstention | Réévaluation à 15 jours si abstention", "V Corticoïdes non indiqués | Corticoïdes indiqués")))
C(Carte("oto-c-ab3", "150-06", "germes", "Otite et conjonctivite", "unique", 3,
    "Syndrome otite-conjonctivite : germe en cause ?",
    ["Haemophilus influenzae"],
    ["Œil", "Bêtalactamase"],
    "Germe",
    "Le syndrome otite-conjonctivite est dû à Haemophilus influenzae, souvent producteur de bêtalactamase : amoxicilline-acide clavulanique.",
    PILLY, saisie=unique("+Haemophilus influenzae", "Streptococcus pneumoniae", "Moraxella catarrhalis", "Streptocoque A")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("oto-p-oma1", "150-04", "signes", "Otoscopie de l’OMA", "truefalse", 3,
    "Diagnostic d’OMA : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Oreille", "Tympan"],
    "Otoscopie",
    "Le diagnostic d’OMA est clinique, otoscopique, chez un enfant présentant des signes fonctionnels (otalgie, irritabilité, troubles du sommeil) : tympan bombant ou épanchement purulent, après nettoyage du conduit si besoin. Une simple rougeur du tympan peut être due aux pleurs ; transparence conservée = pas d’OMA purulente.",
    HAS, saisie=vrai_faux("V Diagnostic otoscopique | Diagnostic par imagerie", "V Tympan rouge isolé : pleurs possibles | Tympan rouge isolé : OMA certaine", "V Tympan bombant évocateur | Tympan transparent évocateur")))
C(Carte("oto-p-oma2", "150-04", "signes", "Signes fonctionnels de l’OMA", "multiple", 3,
    "Nourrisson : signes fonctionnels évocateurs d’OMA ?",
    ["Irritabilité", "Troubles du sommeil", "Otalgie"],
    ["Oreille", "Nourrisson"],
    "Clinique",
    "Signes fonctionnels de l’OMA : otalgie, irritabilité, pleurs, troubles du sommeil, fièvre, parfois troubles digestifs ; le diagnostic repose sur l’otoscopie.",
    HAS, saisie=multiple("+Irritabilité", "+Troubles du sommeil", "+Otalgie", "Raideur méningée", "Éruption vésiculeuse")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("oto-q2-ref1", "150-01", "signes", "Otalgie réflexe", "multiple", 3,
    "Otalgie à otoscopie normale : causes extra-otologiques ?",
    ["Articulation temporo-mandibulaire", "Origine dentaire", "Cancer du pharynx", "Rachis cervical"],
    ["Oreille", "Irradiation"],
    "Otalgie réflexe",
    "Otalgie non otologique (tympan normal) : dysfonction de l’articulation temporo-mandibulaire, origine dentaire, angine, rachis cervical, névralgie. Chez un adulte alcoolotabagique, une otalgie unilatérale persistante doit faire rechercher un cancer du pharyngolarynx.",
    ORL, saisie=multiple("+Articulation temporo-mandibulaire", "+Origine dentaire", "+Cancer du pharynx", "+Rachis cervical", "Otite externe", "Bouchon de cérumen")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("oto-w2-img1", "150-05", "imagerie", "Imagerie des otites", "match", 3,
    "Associer chaque situation d’otite à l’imagerie adaptée.",
    ["Appariement"],
    ["Oreille", "Rocher"],
    "Indications",
    "OMA non compliquée : le diagnostic est otoscopique, pas d’imagerie. Mastoïdite, paralysie faciale : scanner des rochers injecté. Otite externe maligne (sujet âgé diabétique) : scanner, puis IRM pour l’extension de l’ostéite de la base du crâne. IRM si complication endocrânienne (abcès, thrombophlébite).",
    ORL, saisie=appariement(("OMA simple", "Pas d’imagerie"), ("Mastoïdite", "Scanner des rochers"), ("Otite externe maligne", "Scanner puis IRM"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("oto-x2-cpl1", "150-07", "complications", "Complications de l’OMA", "multiple", 2,
    "Complications de l’otite moyenne aiguë ?",
    ["Mastoïdite", "Thrombophlébite du sinus latéral", "Paralysie faciale"],
    ["Oreille", "Enfant"],
    "Complications",
    "Complications devenues rares grâce à l’antibiothérapie : mastoïdite, méningite (surtout à pneumocoque), thrombophlébite du sinus latéral, paralysie faciale, labyrinthite et surdité de perception, abcès cérébral ; à distance : perforation et passage à l’otite séromuqueuse.",
    ORL, saisie=multiple("+Mastoïdite", "+Thrombophlébite du sinus latéral", "+Paralysie faciale", "Glaucome aigu", "Rhinite")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("oto-b3-ext1", "150-08", "signes", "Otite externe : signes", "multiple", 2,
    "Otite externe aiguë : signes ?",
    ["Douleur à la traction du pavillon", "Douleur à la pression du tragus", "Conduit auditif œdématié"],
    ["Oreille", "Baignade"],
    "Signes",
    "Otite externe : otalgie intense majorée par la traction du pavillon et la pression du tragus, avec un conduit auditif œdématié ; germes : Pseudomonas aeruginosa, Staphylococcus aureus ; diabétique âgé avec otalgie persistante et granulation : otite externe nécrosante. Otite séromuqueuse : tympan mat, tympanogramme plat.",
    ORL, saisie=multiple("+Douleur à la traction du pavillon", "+Douleur à la pression du tragus", "+Conduit auditif œdématié", "Tympan bombé", "Vésicules du conduit")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("oto-k3-pec1", "150-09", "prises-en-charge", "Otite externe et séromuqueuse : traitement", "match", 3,
    "Associer chaque otite à sa prise en charge initiale",
    ["Appariement"],
    ["Oreille", "Conduit"],
    "Traitement",
    "Otite externe : gouttes auriculaires (association antibiotique-corticoïde), sauf otite externe nécrosante du diabétique (ostéite de la base du crâne : fluoroquinolone antipseudomonas prolongée) ; otite séromuqueuse : guérison spontanée fréquente, ni corticoïde ni antihistaminique n’ont d’efficacité durable ; aérateurs transtympaniques si persistance > 3 mois avec surdité ≥ 30 dB.",
    ORL, saisie=appariement(("Otite externe simple", "Gouttes antibiotique-corticoïde"), ("Otite externe nécrosante", "Fluoroquinolone antipseudomonas prolongée"), ("Otite séromuqueuse récente", "Surveillance"), ("Otite séromuqueuse > 3 mois avec surdité", "Aérateurs transtympaniques"))))
C(Carte("oto-k3-dg1", "150-08", "signes", "Otite externe et séromuqueuse : diagnostic", "truefalse", 2,
    "Diagnostic des otites externe et séromuqueuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Oreille", "Tympan"],
    "Diagnostic",
    "Otite externe : douleur à la traction du pavillon, conduit inflammatoire (Pseudomonas aeruginosa, Staphylococcus aureus) ; chez un sujet âgé diabétique, une otalgie persistante avec tissu de granulation du conduit fait craindre une otite externe nécrosante ; otite séromuqueuse : tympan mat, rétracté, niveau liquidien traduisant l’épanchement rétrotympanique, tympanogramme plat ; chronique au-delà de 3 mois d’épanchement.",
    ORL, saisie=vrai_faux("V Diabétique âgé avec granulation : otite nécrosante | Diabétique âgé avec granulation : otite banale", "V Séromuqueuse chronique après 3 mois | Séromuqueuse chronique après 3 jours", "F Tympanogramme normal dans la séromuqueuse | Tympanogramme plat dans la séromuqueuse")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("oto-s3-aer1", "150-09", "prises-en-charge", "Otite séromuqueuse : aérateurs", "unique", 2,
    "Otite séromuqueuse de l’enfant : indication des aérateurs transtympaniques ?",
    ["Surdité > 30 dB persistante"],
    ["Oreille", "Audition"],
    "Aérateurs",
    "Otite séromuqueuse de l’enfant : guérison spontanée fréquente ; ni corticoïde ni antibiotique ni antihistaminique n’ont d’efficacité durable dans l’otite séromuqueuse ; aérateurs transtympaniques si surdité persistante (perte supérieure à 30 dB) ou retentissement ; otite externe nécrosante du diabétique âgé : ostéite de la base du crâne.",
    ORL, saisie=unique("+Surdité > 30 dB persistante", "Tout épanchement découvert à l’otoscopie", "Otalgie isolée", "Fièvre")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("oto-u3-epi1", "150-02", "sante-publique", "OMA : facteurs de risque", "multiple", 2,
    "Otite moyenne aiguë de l’enfant : facteurs favorisants ?",
    ["Crèche", "Tabagisme passif", "Absence d’allaitement maternel"],
    ["Oreille", "Enfant"],
    "Facteurs",
    "Épidémiologie de l’OMA : maladie infectieuse bactérienne la plus fréquente du nourrisson, pic entre 6 mois et 2 ans, en hiver après une rhinopharyngite ; facteurs favorisants : collectivité (crèche), tabagisme passif, absence d’allaitement, biberon couché ; germes : pneumocoque, H. influenzae.",
    HAS, saisie=multiple("+Crèche", "+Tabagisme passif", "+Absence d’allaitement maternel", "Âge supérieur à 10 ans", "Été")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-150-01", "150-01", "signes", "Otites", "unique", 5,
    "Otites moyennes aiguës récidivantes : combien d’épisodes en 6 mois ?",
    ["3"],
    ["Intervalle libre", "Aérateurs à discuter"],
    "Nombre",
    "Au moins 3 en 6 mois ou 4 en un an.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+3", "2", "6", "10")))
C(Carte("v70-150-02", "150-04", "signes", "Otalgie", "unique", 6,
    "Otalgie violente, bulles sanglantes sur le tympan : quel diagnostic ?",
    ["Myringite phlycténulaire"],
    ["Origine virale souvent", "Otoscopie"],
    "Sémiologie",
    "Les bulles soulagent en se rompant ; antalgiques, antibiotique si OMA purulente associée.",
    ("HAS-SPILF-GPIP 2016, actualisé 2021 · Choix et durées d’antibiothérapie : otite moyenne aiguë de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Myringite phlycténulaire", "Cholestéatome", "Otite externe", "Otite séreuse")))
C(Carte("v70-150-03", "150-04", "sante-publique", "Otite moyenne aiguë", "unique", 4,
    "OMA purulente : à quel âge est-elle la plus fréquente ?",
    ["6 à 24 mois"],
    ["Collectivité", "Trompe courte et horizontale"],
    "Repère",
    "Trompe d’Eustache courte, rhinopharyngites et immunité immature.",
    ("HAS-SPILF-GPIP 2016, actualisé 2021 · Choix et durées d’antibiothérapie : otite moyenne aiguë de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+6 à 24 mois", "0 à 1 mois", "5 à 8 ans", "10 à 15 ans")))
C(Carte("v70-150-04", "150-04", "prises-en-charge", "Otite moyenne aiguë", "unique", 4,
    "Enfant fébrile, tympan caché par du cérumen : que faire avant de décider ?",
    ["Nettoyer le conduit"],
    ["Curette ou lavage", "Tympan indispensable"],
    "Prise en charge",
    "Pas d’antibiotique sans avoir vu le tympan ; avis ORL si échec.",
    ("HAS-SPILF-GPIP 2016, actualisé 2021 · Choix et durées d’antibiothérapie : otite moyenne aiguë de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Nettoyer le conduit", "Prescrire l’amoxicilline", "Demander un scanner", "Attendre 5 jours")))
C(Carte("v70-150-05", "150-08", "germes", "Otomycose", "unique", 6,
    "Prurit du conduit, filaments et points noirs : quel champignon ?",
    ["Aspergillus niger"],
    ["Otite externe traînante", "Gouttes antibiotiques répétées"],
    "Microbiologie",
    "Aspirer, puis antifongique local ; les gouttes antibiotiques l’entretiennent.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Aspergillus niger", "Candida albicans", "Malassezia furfur", "Trichophyton rubrum")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-150-06", "150-06", "seuils", "Otite moyenne aiguë", "unique", 7,
    "OMA purulente avant 2 ans : quelle durée d’antibiotique ?",
    ["10 jours"],
    ["Amoxicilline", "Plus court après 2 ans"],
    "Délai",
    "Après 2 ans : cinq jours.",
    ("HAS-SPILF-GPIP 2016, actualisé 2021 · Choix et durées d’antibiothérapie : otite moyenne aiguë de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+10 jours", "3 jours", "5 jours", "21 jours")))
C(Carte("v70-150-07", "150-08", "germes", "Otite externe", "unique", 6,
    "Otite externe du nageur : quel germe est le plus fréquent ?",
    ["Pseudomonas"],
    ["Eau et macération", "Staphylocoque doré ensuite"],
    "Microbiologie",
    "Gouttes d’antibiotique local, sans bain pendant le traitement.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Pseudomonas", "Pneumocoque", "Méningocoque", "Rhinovirus")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-150-08", "150-01", "maladies", "Otalgie", "unique", 6,
    "Otalgie pendant la descente d’un avion : quel type d’otite ?",
    ["Barotraumatique"],
    ["Trompe d’Eustache bouchée", "Rhume"],
    "Diagnostic",
    "Mâcher, déglutir, Valsalva doux.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Barotraumatique", "Externe", "Séromuqueuse", "Cholestéatomateuse")))
C(Carte("v70-150-09", "150-04", "signes", "Otoscopie", "unique", 7,
    "Tympan normal : dans quel quadrant voit-on le triangle lumineux ?",
    ["Antéro-inférieur"],
    ["Il pointe vers le nez", "Umbo"],
    "Sémiologie",
    "Sa disparition évoque un épanchement.",
    ("HAS-SPILF-GPIP 2016, actualisé 2021 · Choix et durées d’antibiothérapie : otite moyenne aiguë de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Antéro-inférieur", "Postéro-supérieur", "Antéro-supérieur", "Postéro-inférieur")))
C(Carte("v70-150-10", "150-06", "medicaments", "Otite moyenne", "unique", 7,
    "Otite purulente de l’enfant de plus de 2 ans : durée d’amoxicilline ?",
    ["5 jours"],
    ["Symptômes marqués", "Sinon abstention"],
    "Repère",
    "Avant 2 ans : 10 jours.",
    ("HAS-SPILF-GPIP 2016, actualisé 2021 · Choix et durées d’antibiothérapie : otite moyenne aiguë de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+5 jours", "2 jours", "10 jours", "21 jours")))
C(Carte("v70-150-11", "150-09", "medicaments", "Otite séromuqueuse", "unique", 7,
    "Pus coulant par un aérateur : quel traitement ?",
    ["Gouttes de fluoroquinolone"],
    ["Sans toxicité cochléaire", "Lavage du conduit"],
    "Repère",
    "Ofloxacine ou ciprofloxacine, 7 jours.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Gouttes de fluoroquinolone", "Amoxicilline orale", "Gouttes d’aminoside", "Ablation du drain")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-150-12", "150-07", "signes", "Complications de l’OMA", "unique", 7,
    "Mastoïdite : comment se déplace le pavillon ?",
    ["En avant et en bas"],
    ["Tuméfaction rétro-auriculaire", "Sillon effacé"],
    "Sémiologie",
    "Scanner injecté.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+En avant et en bas", "En arrière", "Vers le haut seulement", "Il ne bouge pas")))
C(Carte("v70-150-13", "150-07", "complications", "Complications de l’OMA", "unique", 7,
    "Otite, douleur de l’orbite et paralysie du VI : quel syndrome ?",
    ["Gradenigo"],
    ["Pointe du rocher", "Pétrosite"],
    "Complication",
    "IRM et scanner.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Gradenigo", "Ramsay-Hunt", "Lemierre", "Tolosa-Hunt")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-150-14", "150-08", "medicaments", "Otite externe", "unique", 7,
    "Otite externe avec tympan ouvert : quelles gouttes choisir ?",
    ["Fluoroquinolone"],
    ["Sans danger pour la cochlée", "Ofloxacine"],
    "Traitement",
    "Les aminosides sont ototoxiques.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Fluoroquinolone", "Aminoside", "Lidocaïne", "Néomycine")))
C(Carte("v71-150-01", "150-06", "medicaments", "Oreille douloureuse", "unique", 2,
    "Quel médicament soulage la douleur d’une otite, avec ou sans antibiotique ?",
    ["Paracétamol"],
    ["15 mg/kg toutes les six heures", "Fièvre aussi"],
    "Médicament",
    "Les gouttes auriculaires antibiotiques n’ont pas de place si le tympan est fermé.",
    ("HAS-SPILF-GPIP 2016, actualisé 2021 · Choix et durées d’antibiothérapie : otite moyenne aiguë de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Paracétamol", "Aspirine", "Corticoïde oral", "Codéine")))
C(Carte("v71-150-02", "150-06", "germes", "Oreille et œil", "unique", 4,
    "Otite avec yeux collés de pus : quelle bactérie en cause ?",
    ["Haemophilus influenzae"],
    ["Bêtalactamase possible", "Amoxicilline-clavulanate"],
    "Germe",
    "Fièvre élevée et douleur vive orientent au contraire vers le pneumocoque.",
    ("HAS-SPILF-GPIP 2016, actualisé 2021 · Choix et durées d’antibiothérapie : otite moyenne aiguë de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Haemophilus influenzae", "Pneumocoque", "Pseudomonas", "Mycoplasme")))
C(Carte("v71-150-03", "150-09", "maladies", "Conduit et base du crâne", "unique", 5,
    "Quelle otite à Pseudomonas gagne la base du crâne ?",
    ["Otite externe nécrosante"],
    ["Diabète", "Douleur nocturne"],
    "Otite",
    "Le traitement antibiotique dure au moins six semaines.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Otite externe nécrosante", "Otite séromuqueuse", "Otite congestive", "Otite barotraumatique")))
C(Carte("v71-150-04", "150-09", "medicaments", "Tympan perforé", "unique", 6,
    "Otite externe sur tympan perforé : quel traitement local ?",
    ["Gouttes de fluoroquinolone"],
    ["Pas d’ototoxicité", "Ofloxacine"],
    "Traitement",
    "Les aminosides peuvent léser l’oreille interne si le tympan est ouvert.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Gouttes de fluoroquinolone", "Gouttes d’aminoside", "Gouttes de lidocaïne", "Eau oxygénée")))
C(Carte("v71-150-05", "150-04", "maladies", "Rouge ne veut pas dire pus", "unique", 1,
    "Tympan rosé, reliefs visibles, rhinopharyngite : quel diagnostic ?",
    ["Otite congestive"],
    ["Pas d’antibiotique", "Triangle visible"],
    "Diagnostic",
    "Elle guérit seule ; l’antibiotique est inutile.",
    ("HAS-SPILF-GPIP 2016, actualisé 2021 · Choix et durées d’antibiothérapie : otite moyenne aiguë de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Otite congestive", "Otite moyenne purulente", "Otite chronique", "Labyrinthite")))
C(Carte("v71-150-06", "150-04", "imagerie", "La lumière dans le bon coin", "unique", 2,
    "Où se projette le cône lumineux d’un tympan sain ?",
    ["Antéro-inférieur"],
    ["Vers cinq heures à droite", "Vers sept heures à gauche"],
    "Quadrant",
    "Sa disparition est un signe d’épanchement.",
    ("HAS-SPILF-GPIP 2016, actualisé 2021 · Choix et durées d’antibiothérapie : otite moyenne aiguë de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Antéro-inférieur", "Postéro-supérieur près de l’enclume", "Central", "Postéro-inférieur")))
C(Carte("v71-150-07", "150-04", "maladies", "Des bulles sur le tympan", "unique", 2,
    "Quelle inflammation du tympan fait des bulles pendant une grippe ?",
    ["Myringite phlycténulaire"],
    ["Contexte viral", "Antalgiques"],
    "Diagnostic",
    "La douleur cède quand la bulle se rompt.",
    ("HAS-SPILF-GPIP 2016, actualisé 2021 · Choix et durées d’antibiothérapie : otite moyenne aiguë de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Myringite phlycténulaire", "Zona auriculaire de Ramsay-Hunt", "Otite externe", "Cholestéatome")))
C(Carte("v71-150-08", "150-04", "prises-en-charge", "Voir avant de prescrire", "unique", 1,
    "Cérumen obstruant et fièvre inexpliquée du nourrisson : que faire ?",
    ["Nettoyer le conduit"],
    ["Curette ou micro-aspiration", "Tympan à voir"],
    "Geste",
    "Un traitement à l’aveugle est une erreur.",
    ("HAS-SPILF-GPIP 2016, actualisé 2021 · Choix et durées d’antibiothérapie : otite moyenne aiguë de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Nettoyer le conduit", "Prescrire de l’amoxicilline", "Revoir à huit jours", "Demander un scanner")))
C(Carte("v71-150-09", "150-08", "signes", "Un tympan éteint", "unique", 1,
    "Hypoacousie de l’enfant sans douleur : quel tympan évoque une otite séromuqueuse ?",
    ["Mat, avec niveau liquidien"],
    ["Mobilité réduite", "Pas de fièvre"],
    "Aspect",
    "Le tympan est ambré, épaissi et bouge peu.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Mat, avec niveau liquidien", "Rouge, bombé et pulsatile", "Perforé, avec otorrhée fétide", "Bleu-noir après un choc")))
C(Carte("v71-150-10", "150-08", "seuils", "Trop long pour un rhume", "unique", 1,
    "À partir de quelle durée une otite séromuqueuse justifie-t-elle un audiogramme ?",
    ["Plus de 3 mois"],
    ["Persistance de l’épanchement", "Aérateurs à discuter"],
    "Durée",
    "Avant ce délai, l’épanchement disparaît souvent seul.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Plus de 3 mois", "Plus de 3 jours", "Plus de 10 jours", "Plus de 2 ans")))
C(Carte("v71-150-11", "150-08", "imagerie", "Un tracé sans pic", "unique", 2,
    "Épanchement de l’oreille moyenne : quel tracé à la tympanométrie ?",
    ["Courbe plate"],
    ["Type B", "Tympan immobile"],
    "Tracé",
    "Le liquide empêche le tympan de bouger.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Courbe plate", "Pic centré sur zéro", "Pic très ample", "Double pic")))
C(Carte("v71-150-12", "150-08", "germes", "Des points noirs dans l’oreille", "unique", 2,
    "Otomycose à spores noires : quel germe ?",
    ["Aspergillus niger"],
    ["Prurit intense", "Gouttes antibiotiques prolongées"],
    "Germe",
    "Le nettoyage du conduit compte autant que l’antifongique.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Aspergillus niger", "Candida albicans", "Trichophyton rubrum", "Pseudomonas aeruginosa")))
C(Carte("v71-150-13", "150-08", "germes", "L’eau de la piscine", "unique", 1,
    "Otite externe après des baignades : quelle bactérie en premier ?",
    ["Pseudomonas"],
    ["Pyocyanique", "Milieu humide"],
    "Germe",
    "Le staphylocoque doré vient en deuxième.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Pseudomonas", "Pneumocoque", "Méningocoque", "Haemophilus")))
C(Carte("v71-150-14", "150-08", "medicaments", "Des gouttes sans danger", "unique", 1,
    "Aérateur en place et otorrhée : quelle famille de gouttes sans ototoxicité ?",
    ["Fluoroquinolone"],
    ["Ofloxacine", "Oreille interne épargnée"],
    "Famille",
    "Les aminosides exposent à une surdité définitive.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Fluoroquinolone", "Aminoside", "Polymyxine", "Antiseptique alcoolisé")))
C(Carte("v71-150-15", "150-01", "etiologies", "L’oreille accuse à tort", "unique", 2,
    "Douleur d’oreille projetée chez un buveur fumeur : quelle tumeur chercher ?",
    ["Cancer du pharyngolarynx"],
    ["Nasofibroscopie", "Dysphagie et ganglion"],
    "Cause",
    "Les nerfs IX et X expliquent la douleur projetée.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Cancer du pharyngolarynx", "Neurinome de l’acoustique", "Cholestéatome", "Méningiome")))
C(Carte("v71-150-16", "150-01", "etiologies", "À la descente", "unique", 1,
    "Avion ou plongée, trompe d’Eustache bouchée : quel type d’otite ?",
    ["Barotraumatique"],
    ["Tympan rétracté ou hémorragique", "Rhume au départ"],
    "Otite",
    "On déconseille de voler ou de plonger enrhumé.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Barotraumatique", "Externe mycosique", "Séreuse tubaire", "Nécrosante")))
C(Carte("v71-150-17", "150-06", "prises-en-charge", "Tympan rouge, on attend", "unique", 2,
    "Quelle otite ne justifie pas d’antibiotique d’emblée ?",
    ["L’otite congestive"],
    ["Tympan non bombé", "Réévaluation"],
    "Otite",
    "L’otite séromuqueuse n’en relève pas non plus.",
    ("HAS-SPILF-GPIP 2016, actualisé 2021 · Choix et durées d’antibiothérapie : otite moyenne aiguë de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+L’otite congestive", "L’otite purulente à 1 an", "L’otite purulente avec otorrhée", "L’otite purulente de l’adulte")))
C(Carte("v71-150-18", "150-06", "prises-en-charge", "À partir de trente-neuf cinq", "unique", 3,
    "OMA purulente à 4 ans : qu’est-ce qui fait prescrire l’antibiotique d’emblée ?",
    ["Fièvre à 39,5 °C"],
    ["Symptômes intenses", "Amoxicilline"],
    "Critère",
    "Sinon, on réévalue après 48 à 72 heures.",
    ("HAS-SPILF-GPIP 2016, actualisé 2021 · Choix et durées d’antibiothérapie : otite moyenne aiguë de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Fièvre à 39,5 °C", "Toux grasse", "Rhinorrhée claire", "Cérumen abondant")))
C(Carte("v71-150-19", "150-09", "prises-en-charge", "Un conduit fermé", "unique", 1,
    "Otite externe : que poser si le conduit est très œdématié ?",
    ["Une mèche"],
    ["Gouttes", "48 heures"],
    "Matériel",
    "Elle conduit les gouttes jusqu’au fond.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Une mèche", "Un aérateur", "Un tamponnement nasal", "Un drain de Penrose")))
C(Carte("v71-150-20", "150-09", "prises-en-charge", "Trois mois de coton", "unique", 2,
    "Otite séromuqueuse de l’enfant : quand discuter les aérateurs ?",
    ["Après 3 mois avec retentissement"],
    ["Surdité", "Retard de langage"],
    "Moment",
    "Elle guérit souvent spontanément.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Après 3 mois avec retentissement", "Dès le premier rhume", "Après 3 jours de fièvre", "Avant tout audiogramme")))
C(Carte("v71-150-21", "150-09", "prises-en-charge", "Derrière le tympan", "unique", 6,
    "Épanchement derrière le tympan, un mois après une otite, sans gêne : quelle conduite ?",
    ["Surveillance"],
    ["Résorption spontanée", "Contrôle à trois mois"],
    "Conduite",
    "Une perte auditive durable ou un retard de langage change la décision.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Surveillance", "Aérateurs transtympaniques", "Antibiotique prolongé", "Corticoïde oral")))
C(Carte("v71-150-22", "150-07", "maladies", "Trois signes, une pointe de rocher", "unique", 7,
    "Pétrosite : quel syndrome associe otorrhée, algie orbitaire et diplopie ?",
    ["Gradenigo"],
    ["Paralysie du VI", "Pointe du rocher"],
    "Syndrome",
    "Il est devenu exceptionnel depuis les antibiotiques.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+Gradenigo", "Ramsay Hunt", "Ménière", "Tolosa-Hunt")))
C(Carte("v71-150-23", "150-07", "signes", "L’oreille décollée", "unique", 7,
    "Tuméfaction rétro-auriculaire fébrile : où l’oreille est-elle repoussée ?",
    ["En avant et en bas"],
    ["Sillon effacé", "Scanner du rocher"],
    "Déplacement",
    "Un abcès sous-périosté se draine en urgence.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 150", "https://www.orlfrance.org"), saisie=unique("+En avant et en bas", "En arrière et en haut", "En arrière et en bas", "Contre le crâne")))
