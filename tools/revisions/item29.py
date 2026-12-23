"""Item 29 · Principaux risques professionnels pour la maternité, liés au travail de la mère."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CEMT = ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail")
INRS = ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr")
HAS = ("HAS-SFMT · Surveillance médico-professionnelle et maternité ; Code du travail, travail de nuit (L1225-9)", "https://www.has-sante.fr")

LOT = Lot(items=[29], theme={29: "prevention"}, icone={29: "shield"}, etiquette={29: "Travail et grossesse"})
C = LOT.cartes.append

C(Carte("rpro-effets", "29-01", "complications", "Effets des expositions professionnelles", "multi", 1,
    "Quels effets une exposition professionnelle peut-elle avoir sur la grossesse ?",
    ["Fausse couche, malformation, prématurité, RCIU, troubles du neurodéveloppement"],
    ["Période d’exposition", "Avant la déclaration"],
    "Généralités",
    "Selon l’agent et la période, une exposition professionnelle peut entraîner : infertilité et retard à la conception, fausse couche, malformation (organogenèse, premier trimestre), mort fœtale, retard de croissance intra-utérin, accouchement prématuré, troubles du neurodéveloppement, cancers de l’enfant, et passage dans le lait pendant l’allaitement. L’exposition des premières semaines, souvent avant que la grossesse soit connue ou déclarée, est la plus à risque malformatif : la prévention doit commencer avant la grossesse.",
    CEMT, saisie=multiple("+Fausse couche", "+Malformation", "+Accouchement prématuré", "+Retard de croissance intra-utérin", "+Troubles du neurodéveloppement", "Diabète gestationnel garanti")))
C(Carte("rpro-periode", "29-01", "mecanismes", "Période d’exposition à risque", "truefalse", 1,
    "Expositions professionnelles et grossesse : vrai ou faux ?",
    ["Risque maximal au début, souvent avant la déclaration"],
    ["Organogenèse", "Préconception"],
    "Généralités",
    "Le risque malformatif est maximal pendant l’organogenèse (3e à 10e semaine d’aménorrhée environ), période où la grossesse est souvent ignorée ou non déclarée. Les expositions préconceptionnelles (maternelles et paternelles : solvants, plomb, rayonnements) peuvent aussi altérer la fertilité ou le développement. La déclaration de grossesse à l’employeur n’est pas obligatoire mais conditionne les protections légales. L’allaitement prolonge certaines interdictions.",
    INRS, saisie=vrai_faux("V Le risque malformatif est maximal au premier trimestre | Le risque malformatif est maximal au 3e trimestre", "V L’exposition est souvent antérieure à la connaissance de la grossesse | L’exposition est habituellement postérieure à la connaissance de la grossesse", "V L’exposition paternelle peut aussi avoir des effets | L’exposition paternelle est sans effet", "F La salariée est obligée de déclarer sa grossesse dès qu’elle la connaît | La salariée n’est pas obligée de déclarer sa grossesse immédiatement", "F Les risques disparaissent après l’accouchement en cas d’allaitement | Certains risques persistent pendant l’allaitement")))
C(Carte("rpro-risques", "29-02", "etiologies", "Risques physiques, chimiques et biologiques", "match", 1,
    "Associe chaque exposition professionnelle à son type de risque.",
    ["Rayonnements : physique ; solvants, plomb : chimique ; CMV en crèche : biologique"],
    ["CMR", "Crèche"],
    "Principaux risques",
    "Risques physiques : rayonnements ionisants, port de charges lourdes, station debout prolongée, vibrations, bruit, chaleur, travail en milieu hyperbare. Risques chimiques : agents cancérogènes, mutagènes ou toxiques pour la reproduction (CMR), solvants organiques, plomb, mercure, pesticides, médicaments cytotoxiques, gaz anesthésiques, perturbateurs endocriniens. Risques biologiques : CMV et parvovirus B19 (crèches, écoles), rubéole, varicelle, toxoplasmose (vétérinaires, abattoirs), listériose, hépatites et VIH (soignants). Risques organisationnels : travail de nuit, horaires prolongés, travail posté, stress.",
    INRS, saisie=appariement(("Infirmière en radiologie interventionnelle", "Rayonnements ionisants"), ("Préparatrice de chimiothérapies", "Médicaments cytotoxiques"), ("Auxiliaire de puériculture en crèche", "Cytomégalovirus"), ("Agricultrice en traitement des cultures", "Pesticides"), ("Caissière debout 8 heures par jour", "Station debout prolongée"))))
C(Carte("rpro-interdits", "29-02", "seuils", "Rayonnements ionisants et grossesse", "single", 2,
    "Limite de dose pour l’enfant à naître d’une travailleuse exposée aux rayonnements ?",
    ["1 mSv jusqu’à la naissance"],
    ["Déclaration de grossesse", "Aussi bas que possible"],
    "Exposition réglementée",
    "Le Code du travail impose que la dose reçue par l’enfant à naître, de la déclaration de grossesse à la naissance, reste aussi faible que raisonnablement possible et en tout cas inférieure à 1 mSv ; une femme allaitante ne doit pas être affectée à un poste à risque de contamination interne. Sont aussi interdits aux femmes enceintes ou allaitantes certains agents : benzène, plomb métallique et ses composés, mercure, certains pesticides, agents CMR toxiques pour la reproduction, travaux en milieu hyperbare au-delà de 1,2 bar, exposition à la rubéole ou à la toxoplasmose en l’absence d’immunité.",
    INRS, saisie=unique("+1 mSv jusqu’à la naissance", "6 mSv par an pour la travailleuse enceinte", "20 mSv par an", "Pas de limite réglementaire")))
C(Carte("rpro-demarche", "29-03", "prises-en-charge", "Démarche de prévention", "order", 1,
    "Classe les étapes de la démarche de prévention pour une salariée enceinte exposée.",
    ["Évaluer, supprimer ou substituer, aménager, réaffecter, sinon suspendre le contrat"],
    ["Médecin du travail", "Maintien du salaire"],
    "Démarche générale",
    "Démarche : évaluation des risques par l’employeur (document unique, qui intègre les risques pour la grossesse et l’allaitement), information des salariées en âge de procréer dès l’embauche, consultation du médecin du travail dès que possible ; suppression ou substitution de l’agent dangereux, protection collective puis individuelle, aménagement du poste (horaires, pauses, position assise), affectation temporaire à un autre poste sans baisse de rémunération ; si aucun poste compatible n’est possible, suspension du contrat avec garantie de rémunération. Le travail de nuit peut être remplacé par un poste de jour à la demande de la salariée ou du médecin du travail.",
    CEMT, saisie=ordre("Évaluer les risques du poste", "Supprimer ou substituer l’agent dangereux", "Aménager le poste de travail", "Affecter temporairement à un autre poste", "Suspendre le contrat avec maintien de la rémunération")))
C(Carte("rpro-medecin", "29-03", "prises-en-charge", "Rôle du médecin du travail", "truefalse", 1,
    "Rôle du médecin du travail auprès d’une salariée enceinte : vrai ou faux ?",
    ["Propose les aménagements, peut demander une affectation de jour"],
    ["Secret médical", "Aménagement"],
    "Prévention",
    "Le médecin du travail, consulté à la demande de la salariée (visite de pré-reprise, visite à la demande) ou en suivi, évalue le poste, propose des aménagements ou une réaffectation et peut prescrire le passage en poste de jour ; il est tenu au secret médical et ne révèle pas la grossesse à l’employeur sans l’accord de la salariée. Il conseille aussi l’obstétricien ou le médecin traitant sur les risques du poste. Il ne prescrit pas d’arrêt de travail ; le médecin traitant peut prescrire un arrêt pour grossesse pathologique.",
    HAS, saisie=vrai_faux("V Il peut proposer un aménagement de poste | Il ne peut pas proposer d’aménagement de poste", "V Il peut demander une affectation en poste de jour | Il ne peut pas demander de poste de jour", "V Il est tenu au secret médical | Il communique librement les informations médicales à l’employeur", "F Il informe l’employeur de la grossesse sans l’accord de la salariée | Il n’informe pas l’employeur de la grossesse sans l’accord de la salariée", "F Il prescrit l’arrêt de travail pour grossesse pathologique | Il ne prescrit pas d’arrêt de travail")))
C(Carte("rpro-cas", "29-03", "prises-en-charge", "Cas pratique : salariée exposée aux solvants", "single", 2,
    "Salariée enceinte exposée à un solvant reprotoxique, aucun poste alternatif : que se passe-t-il ?",
    ["Suspension du contrat avec garantie de rémunération"],
    ["Pas de licenciement", "Reprotoxique"],
    "Cas pratique",
    "Une femme enceinte ne peut pas être exposée à certains agents toxiques pour la reproduction. Si l’employeur ne peut ni supprimer l’exposition ni proposer un autre poste compatible, le contrat de travail est suspendu jusqu’au congé de maternité, avec une garantie de rémunération (allocation journalière de la Sécurité sociale et complément de l’employeur). La grossesse ne peut pas motiver un licenciement (protection légale de la salariée enceinte).",
    INRS, saisie=unique("+Suspension du contrat payée", "Licenciement pour inaptitude", "Poursuite avec gants et masque FFP2", "Démission conseillée")))

# --- variantes 2026-12 ---
C(Carte("rpro-v-amenag", "029-03", "prises-en-charge", "Prévention chez la salariée enceinte", "single", 6,
    "Infirmière enceinte exposée à des cytotoxiques. Première mesure ?",
    ["Aménagement du poste"],
    ["Médecin du travail", "Substitution", "Éviction"],
    "Prévention",
    "Démarche : évaluer les risques, supprimer ou substituer l’exposition, aménager le poste ou affecter temporairement la salariée (médecin du travail), sinon suspension du contrat avec garantie de rémunération. Certaines expositions sont interdites (agents reprotoxiques, rubéole et toxoplasmose non immunisée, rayonnements au-delà de 1 mSv).",
    INRS, saisie=unique("+Aménagement du poste", "Arrêt maladie d’office", "Démission", "Poursuite sans changement")))
C(Carte("rpro-v-ris", "029-02", "etiologies", "Risques professionnels et grossesse", "truefalse", 6,
    "Risques professionnels pendant la grossesse : vrai ou faux ?",
    ["Physique, chimique, biologique"],
    ["Infection", "Produits", "Effort"],
    "Trois familles",
    "Risques physiques : rayonnements ionisants, bruit, charges lourdes, station debout prolongée, travail de nuit. Chimiques : solvants, plomb, cytotoxiques, pesticides (CMR). Biologiques : rubéole, toxoplasmose, CMV, varicelle, parvovirus B19.",
    INRS, saisie=vrai_faux("V La rubéole est un risque biologique pour la grossesse | La rubéole est un risque chimique pour la grossesse",
                           "V Les solvants sont un risque chimique | Les solvants sont un risque physique",
                           "F Le port de charges lourdes est sans risque | Le port de charges lourdes est un risque physique")))
C(Carte("rpro-v-periode", "029-01", "mecanismes", "Exposition professionnelle et fœtus", "single", 6,
    "Période où une exposition professionnelle est la plus tératogène ?",
    ["Premier trimestre"],
    ["Organogenèse", "Embryon", "Précoce"],
    "Souvent avant la déclaration",
    "Effets possibles : infertilité, fausse couche, malformation, prématurité, retard de croissance, effets différés. La période la plus à risque (organogenèse) est le début de grossesse, souvent avant la déclaration : d’où l’intérêt d’informer les femmes en âge de procréer.",
    CEMT, saisie=unique("+Premier trimestre", "Dernier mois", "Post-partum", "Avant conception")))
C(Carte("rpro-w-prev1", "029-03", "prises-en-charge", "Prévention", "single", 6,
    "Salariée enceinte exposée : premier acteur de la prévention ?",
    ["Médecin du travail"],
    ["Visite", "Poste", "Aménagement"],
    "Acteur clé",
    "Démarche : déclaration précoce de la grossesse (non obligatoire mais protectrice), évaluation du poste par le médecin du travail, suppression ou réduction de l’exposition, aménagement ou changement de poste, et si impossible, suspension du contrat avec garantie de rémunération.",
    INRS, saisie=unique("+Médecin du travail", "Gynécologue", "Employeur sans avis médical", "Inspecteur du travail sur demande de la salariée")))
C(Carte("rpro-w-prev2", "029-03", "methodologie", "Prévention", "single", 6,
    "Déclaration de grossesse à l’employeur : délai légal imposé ?",
    ["Aucun"],
    ["Protection", "Droits", "Choix"],
    "Statut légal",
    "La salariée n’est pas obligée de déclarer sa grossesse à l’employeur, mais la déclaration lui ouvre les protections légales (interdiction de certaines expositions, aménagements, protection contre le licenciement).",
    INRS, saisie=unique("+Aucun", "Avant 12 SA", "Dès le test positif", "À la fin du premier trimestre de grossesse")))
C(Carte("rpro-w-prev3", "029-03", "prises-en-charge", "Prévention", "single", 6,
    "Exposition reprotoxique sans reclassement possible : conséquence ?",
    ["Suspension du contrat rémunérée"],
    ["Indemnisation", "Sécurité sociale", "Employeur"],
    "Dernier recours",
    "Si l’exposition à un agent interdit ne peut être supprimée et qu’aucun poste n’est disponible : suspension du contrat de travail avec garantie de rémunération (indemnités journalières et complément employeur).",
    INRS, saisie=unique("+Suspension du contrat rémunérée", "Licenciement", "Poursuite du poste avec gants", "Congé sans solde")))
C(Carte("rpro-w-risq1", "029-02", "germes", "Risques biologiques", "single", 6,
    "Agent biologique professionnel tératogène chez l’enseignante en maternelle ?",
    ["Cytomégalovirus"],
    ["Jeunes enfants", "Salive", "Urines"],
    "Exposition aux enfants",
    "Risques biologiques pour la grossesse : CMV (crèches, maternelles : hygiène des mains), rubéole, varicelle, parvovirus B19, toxoplasmose (vétérinaires), listériose. Vérifier les sérologies et vaccinations avant la grossesse.",
    CEMT, saisie=unique("+Cytomégalovirus", "Rhinovirus", "Staphylocoque doré", "Virus de la grippe saisonnière")))
C(Carte("rpro-w-risq2", "029-02", "seuils", "Risques physiques", "single", 6,
    "Rayonnements ionisants : limite de dose pour l’enfant à naître ?",
    ["1 mSv"],
    ["Dosimétrie", "Grossesse déclarée", "Exposition"],
    "Seuil réglementaire",
    "Rayonnements ionisants : dose à l’enfant à naître < 1 mSv entre la déclaration de grossesse et l’accouchement. Autres risques physiques : bruit, vibrations, port de charges, station debout prolongée, travail de nuit.",
    INRS, saisie=unique("+1 mSv", "20 mSv", "100 mSv", "Pas de limite définie")))
C(Carte("rpro-w-impact1", "029-01", "complications", "Impact sur la grossesse", "single", 6,
    "Exposition reprotoxique au 1er trimestre : risque principal ?",
    ["Malformation"],
    ["Organogenèse", "Tératogène", "Période critique"],
    "Période embryonnaire",
    "Effets des expositions : avant la conception (fertilité), période embryonnaire (fausse couche, malformations), période fœtale (RCIU, prématurité, toxicité fœtale), allaitement (passage dans le lait).",
    CEMT, saisie=unique("+Malformation", "Macrosomie", "Post-terme", "Retard")))
C(Carte("rpro-w-impact2", "029-01", "complications", "Impact sur la grossesse", "single", 6,
    "Travail physique pénible pendant la grossesse : risque augmenté ?",
    ["Accouchement prématuré"],
    ["Station debout", "Charges", "Horaires"],
    "Contraintes physiques",
    "Contraintes physiques (station debout prolongée, port de charges, travail posté ou de nuit, longs trajets) : risque accru d’accouchement prématuré et de RCIU. Aménagements possibles (horaires, pauses, poste assis).",
    CEMT, saisie=unique("+Accouchement prématuré", "Grossesse gémellaire spontanée", "Diabète gestationnel", "Placenta prævia recouvrant")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("rpro-x-gr1", "029-02", "sante-publique", "Travaux interdits aux femmes enceintes", "multi", 5,
    "Travaux interdits aux femmes enceintes ?",
    ["Milieu hyperbare au-delà de 1,2 bar", "Agents toxiques pour la reproduction", "Exposition à la rubéole sans immunité"],
    ["Code du travail", "CMR", "Pression"],
    "Réglementation",
    "Sont interdits aux femmes enceintes : travail en milieu hyperbare au-delà de 1,2 bar, agents CMR toxiques pour la reproduction, exposition à la rubéole ou à la toxoplasmose en l’absence d’immunité. Allaitantes : certains agents, pas de poste à risque de contamination radioactive interne.",
    INRS, saisie=multiple("+Milieu hyperbare au-delà de 1,2 bar", "+Agents toxiques pour la reproduction", "+Exposition à la rubéole sans immunité", "Travail sur écran", "Travail de bureau assis")))
C(Carte("rpro-x-gr2", "029-02", "sante-publique", "Rayonnements et grossesse", "truefalse", 5,
    "Rayonnements ionisants et grossesse au travail : vrai ou faux ?",
    ["Vrai"],
    ["Dose", "Allaitement", "ALARA"],
    "Radioprotection",
    "Le Code du travail impose que la dose reçue par l’enfant à naître reste inférieure à 1 mSv de la déclaration à la naissance et aussi faible que raisonnablement possible ; une femme allaitante ne doit pas être affectée à un poste à risque de contamination interne.",
    INRS, saisie=vrai_faux("V La dose reste aussi faible que raisonnablement possible | La dose peut atteindre 20 mSv",
                          "V L’allaitement exclut le risque de contamination interne | L’allaitement autorise la contamination interne",
                          "V La limite court de la déclaration à la naissance | La limite court du premier trimestre seulement")))
C(Carte("rpro-x-gr3", "029-02", "etiologies", "Risques chimiques", "multi", 5,
    "Risques chimiques professionnels pour la grossesse ?",
    ["Solvants", "Plomb", "Perturbateurs endocriniens", "Agents cancérogènes"],
    ["Toxique", "Reproduction", "Fœtus"],
    "Chimique",
    "Risques chimiques : solvants organiques, plomb, mercure, pesticides, perturbateurs endocriniens, agents cancérogènes, mutagènes ou toxiques pour la reproduction (CMR), certains cytostatiques.",
    CEMT, saisie=multiple("+Solvants", "+Plomb", "+Perturbateurs endocriniens", "+Agents cancérogènes", "Lumière naturelle", "Eau potable")))
C(Carte("rpro-x-gr4", "029-02", "germes", "Toxoplasmose professionnelle", "single", 5,
    "Vétérinaire enceinte non immunisée : risque biologique professionnel ?",
    ["Toxoplasmose"],
    ["Chat", "Sérologie", "Parasite"],
    "Biologique",
    "Exposition aux animaux (chats, viande) : toxoplasmose chez la femme non immunisée ; crèche et école : CMV, rubéole, parvovirus B19, varicelle.",
    CEMT, saisie=unique("+Toxoplasmose", "Paludisme", "Tétanos", "Légionellose")))
C(Carte("rpro-x-gr5", "029-02", "etiologies", "Risques physiques", "match", 5,
    "Associez l’exposition professionnelle à son type de risque.",
    ["Rayonnements : physique", "Hyperbarie : physique", "Solvants : chimique", "CMV : biologique"],
    ["Catégorie", "Exposition", "Poste"],
    "Classement",
    "Risques physiques : rayonnements, hyperbarie, bruit, vibrations, charges lourdes, station debout. Chimiques : solvants, plomb, CMR. Biologiques : CMV, rubéole, toxoplasmose, parvovirus.",
    CEMT, saisie=appariement(("Port de charges lourdes", "Risque physique"), ("Solvants organiques", "Risque chimique"), ("Cytomégalovirus en crèche", "Risque biologique"))))

# --- couverture 2026-12 (vague 4) ---
C(Carte("rpro-u-g1", "029-01", "sante-publique", "Expositions et grossesse", "truefalse", 5,
    "Expositions professionnelles et grossesse : vrai ou faux ?",
    ["Prévention avant la grossesse"],
    ["Employeur", "Premières semaines", "Information"],
    "Généralités",
    "L’exposition des premières semaines, souvent avant que la grossesse soit connue, est la plus à risque (malformations) : la prévention doit commencer avant la grossesse, d’où l’intérêt d’informer les femmes en âge de procréer. La déclaration de grossesse à l’employeur n’est pas obligatoire mais conditionne les protections légales.",
    CEMT, saisie=vrai_faux("V La déclaration de grossesse à l’employeur n’est pas obligatoire | La déclaration de grossesse à l’employeur doit se faire au 1er mois",
                           "V L’exposition des premières semaines est souvent méconnue | L’exposition des premières semaines est sans risque",
                           "V La prévention commence avant la grossesse | La prévention débute au 3e trimestre")))
C(Carte("rpro-u-g2", "029-01", "sante-publique", "Période à risque", "single", 5,
    "Exposition à un toxique professionnel : période la plus à risque de malformation ?",
    ["Premières semaines de grossesse"],
    ["Organogenèse", "Embryon", "Tératogène"],
    "Risque tératogène",
    "Le risque malformatif est maximal pendant l’organogenèse (premières semaines), souvent avant que la grossesse soit connue ; d’où la prévention avant la grossesse.",
    INRS, saisie=unique("+Premières semaines de grossesse", "Dernier mois de grossesse", "Allaitement", "Post-partum immédiat")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("rpro-z2-sus1", "029-03", "sante-publique", "Suspension du contrat de la salariée enceinte", "unique", 2,
    "Salariée enceinte, poste reprotoxique, sans reclassement : rémunération ?",
    ["Allocation journalière et complément employeur"],
    ["Grossesse", "Travail"],
    "Indemnisation",
    "Si l’exposition à un agent interdit ne peut être supprimée et qu’aucun poste compatible n’est possible, le contrat est suspendu avec garantie de rémunération : allocation journalière de la Sécurité sociale complétée par l’employeur. Le médecin du travail peut aussi prescrire le passage en poste de jour.",
    CEMT, saisie=unique("+Allocation journalière et complément employeur", "Salaire suspendu sans indemnité compensatrice versée", "Indemnités de chômage partielles", "Congé sans solde")))
C(Carte("rpro-z2-inf1", "029-01", "sante-publique", "Prévention avant la grossesse", "unique", 2,
    "Exposition reprotoxique : pourquoi informer avant une grossesse ?",
    ["Risque maximal avant la déclaration"],
    ["Grossesse", "Travail"],
    "Information",
    "Le risque est maximal au début de la grossesse, souvent avant que la grossesse soit connue, d’où l’intérêt d’informer les femmes en âge de procréer ; certaines expositions peuvent aussi altérer la fertilité. Effets : fausse couche, malformation, prématurité (station debout prolongée, port de charges), RCIU, cancers de l’enfant.",
    CEMT, saisie=unique("+Risque maximal avant la déclaration", "Risque nul au début", "Risque limité au 3e trimestre", "Obligation fiscale de l’employeur envers l’État")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("rpro-r3-enc1", "029-03", "sante-publique", "Salariée enceinte exposée", "truefalse", 2,
    "Salariée enceinte exposée : déclaration, reclassement et dispense, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Travail"],
    "Protection",
    "Une femme enceinte ne peut pas être exposée à certains agents toxiques pour la reproduction ; elle n’est pas obligée de déclarer sa grossesse à un moment précis, mais la déclaration lui ouvre les protections légales ; si l’exposition à un agent interdit ne peut être supprimée, affectation temporaire à un autre poste sans baisse de rémunération ; si aucun poste compatible n’est possible, dispense de travail avec garantie de rémunération.",
    CEMT, saisie=vrai_faux("V Pas de délai légal pour déclarer | Déclaration obligatoire dès le premier mois", "V Reclassement temporaire si exposition interdite | Maintien au poste exposé si elle l’accepte", "V Dispense si aucun poste compatible | Licenciement si aucun poste compatible")))
C(Carte("rpro-r3-exp1", "029-01", "sante-publique", "Grossesse : expositions et risques", "match", 2,
    "Grossesse : relier chaque exposition professionnelle à son risque principal",
    ["Appariement"],
    ["Grossesse", "Travail"],
    "Risques",
    "Expositions professionnelles pendant la grossesse : risques de mort fœtale, malformations, prématurité, retard de croissance ; l’exposition a souvent lieu avant que la grossesse soit connue, d’où l’intérêt d’informer les femmes en âge de procréer ; rayonnements ionisants à forte dose (malformations), station debout prolongée et port de charges (prématurité), plomb (atteinte neurodéveloppementale).",
    CEMT, saisie=appariement(("Rayonnements ionisants à forte dose", "Malformations"), ("Station debout prolongée", "Prématurité"), ("Plomb", "Atteinte neurodéveloppementale"))))

# --- questions nouvelles v69 ---
C(Carte("v69-029-01", "029-03", "sante-publique", "Travail de nuit et grossesse", "unique", 4,
    "Salariée enceinte qui travaille la nuit : que peut-elle obtenir ?",
    ["Un poste de jour payé pareil"],
    ["Demande de la salariée", "Médecin du travail"],
    "Salaire maintenu",
    "La salariée enceinte de nuit est affectée à un poste de jour à sa demande ou sur avis du médecin du travail, sans baisse de rémunération ; à défaut, le contrat est suspendu avec garantie de revenu.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+Un poste de jour payé pareil", "Un mi-temps non payé", "Une prime de nuit doublée", "Une retraite anticipée")))
C(Carte("v69-029-02", "029-03", "sante-publique", "Rendez-vous de grossesse", "unique", 4,
    "Examens prénatals obligatoires pendant les heures de travail : quel droit ?",
    ["Absence payée"],
    ["Code du travail", "Temps considéré comme travaillé"],
    "Salaire maintenu",
    "La salariée s’absente pour les examens obligatoires de la grossesse sans perte de salaire ; le conjoint a droit à trois absences.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+Absence payée", "Absence sans salaire", "Jour de congé annuel", "Rattrapage le week-end")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-029-01", "029-01", "complications", "Travail et grossesse", "unique", 5,
    "Travail de nuit pendant la grossesse : quel risque obstétrical augmente ?",
    ["Fausse couche"],
    ["Horaires décalés", "Premier trimestre"],
    "Complication",
    "Travail de nuit et horaires décalés sont associés à un risque accru de fausse couche, d’où le droit au passage en poste de jour.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail"), saisie=unique("+Fausse couche", "Post-terme", "Placenta prævia", "Diabète de type 1")))
C(Carte("v70-029-02", "029-01", "mecanismes", "Travail et grossesse", "unique", 5,
    "Exposition au plomb d’une femme enceinte : quel organe fœtal est le plus menacé ?",
    ["Cerveau"],
    ["Passage placentaire libre", "Retard cognitif"],
    "Anatomie",
    "Le plomb traverse le placenta ; il altère le développement neurologique et expose au petit poids et à la prématurité.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail"), saisie=unique("+Cerveau", "Rein", "Foie", "Os")))
C(Carte("v70-029-03", "029-02", "etiologies", "Travail et grossesse", "unique", 5,
    "Coiffeuse ou peintre enceinte : quelle famille chimique est la plus suspecte ?",
    ["Solvants organiques"],
    ["Éthers de glycol", "Vapeurs inhalées"],
    "Étiologie",
    "Certains solvants (éthers de glycol, toluène) sont reprotoxiques : malformations, fausses couches, troubles du neurodéveloppement.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+Solvants organiques", "Acides faibles", "Gaz rares", "Sels de fer")))
C(Carte("v70-029-04", "029-02", "germes", "Travail et grossesse", "unique", 4,
    "Enseignante enceinte non immunisée : quel virus de classe donne une anémie fœtale ?",
    ["Parvovirus B19"],
    ["Mégalérythème", "Anasarque fœtale"],
    "Microbiologie",
    "Le parvovirus B19 infecte les érythroblastes : anémie, anasarque et mort fœtale, surtout avant 20 SA.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+Parvovirus B19", "Rhinovirus", "VRS", "Rotavirus")))
C(Carte("v70-029-05", "029-02", "sante-publique", "Travail et grossesse", "unique", 5,
    "Port de charges répété en fin de grossesse : quel risque pour l’enfant ?",
    ["Prématurité"],
    ["Contractions", "Station debout prolongée"],
    "Santé publique",
    "Station debout de plus de 4 h, port de charges et longues semaines majorent la prématurité et le petit poids.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+Prématurité", "Trisomie 21", "Surdité", "Cataracte")))
C(Carte("v70-029-06", "029-03", "prises-en-charge", "Travail et grossesse", "unique", 5,
    "Poste exposant une salariée enceinte au plomb : que dit la loi ?",
    ["Affectation interdite"],
    ["Code du travail", "Toxique reprotoxique"],
    "Cadre légal",
    "Le Code du travail interdit aux femmes enceintes ou allaitantes certains travaux : plomb, benzène, agents reprotoxiques 1A/1B, certains pesticides.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+Affectation interdite", "Port du masque suffisant", "Accord écrit suffisant", "Réduction d’horaire suffisante")))
C(Carte("v70-029-07", "029-03", "sante-publique", "Travail et grossesse", "unique", 5,
    "Congé pathologique prénatal : durée maximale prescrite ?",
    ["14 jours"],
    ["En plus du congé maternité", "Prescription médicale"],
    "Repère",
    "Un congé pathologique de 14 jours au plus peut être prescrit avant le congé maternité, et 4 semaines après l’accouchement.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+14 jours", "7 jours", "28 jours", "56 jours")))
C(Carte("v70-029-08", "029-03", "sante-publique", "Travail et grossesse", "unique", 5,
    "Salariée enceinte : l’employeur peut-il la licencier pendant le congé maternité ?",
    ["Non, protection absolue"],
    ["Code du travail", "Contrat suspendu"],
    "Principe",
    "Pendant le congé maternité, la protection est absolue ; pendant la grossesse et 10 semaines après, elle est relative (faute grave ou impossibilité de maintien).",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+Non, protection absolue", "Oui, avec préavis", "Oui, si motif économique", "Non, sauf accord du médecin")))
C(Carte("v70-029-09", "029-03", "sante-publique", "Travail et grossesse", "unique", 5,
    "À qui une salariée peut-elle demander une visite pour adapter son poste enceinte ?",
    ["Médecin du travail"],
    ["À son initiative", "À tout moment"],
    "Acteur",
    "Toute salariée peut demander une visite au service de prévention et de santé au travail, avant même la déclaration de grossesse à l’employeur.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+Médecin du travail", "Médecin-conseil", "Inspecteur du travail", "Médecin expert")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-029-10", "029-01", "mecanismes", "Grossesse et travail", "unique", 4,
    "Bruit intense au travail enceinte : quel organe fœtal exposé ?",
    ["Oreille interne"],
    ["Basses fréquences", "Après 20-25 SA"],
    "Anatomie",
    "Le bruit ≥ 80-85 dB expose au déficit auditif et au petit poids.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail"), saisie=unique("+Oreille interne", "Glande thyroïde", "Reins et uretères", "Rétine")))
C(Carte("v70-029-11", "029-02", "etiologies", "Grossesse et travail", "unique", 4,
    "Puéricultrice de crèche enceinte : quel virus excrété par les urines ?",
    ["Cytomégalovirus"],
    ["Hygiène des mains", "Couches"],
    "Microbiologie",
    "CMV : salive et urines des enfants de moins de 3 ans.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+Cytomégalovirus", "Virus de la rubéole", "Virus de l’hépatite A", "VIH")))
C(Carte("v70-029-12", "029-03", "sante-publique", "Grossesse et travail", "unique", 4,
    "Congé maternité : quelle durée minimale obligatoire ?",
    ["8 semaines"],
    ["Dont 6 après l’accouchement", "Interdiction d’emploi"],
    "Repère",
    "8 semaines au total, dont 6 postnatales.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+8 semaines", "2 semaines", "16 semaines", "4 semaines")))
C(Carte("v70-029-13", "029-03", "sante-publique", "Grossesse et travail", "unique", 5,
    "Congé maternité pour des jumeaux : quelle durée ?",
    ["34 semaines"],
    ["12 avant, 22 après", "Grossesse multiple"],
    "Repère",
    "Jumeaux : 12 + 22 ; triplés : 24 + 22 = 46.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+34 semaines", "16 semaines", "26 semaines", "46 semaines")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-029-14", "029-01", "mecanismes", "Exposition professionnelle", "unique", 5,
    "Toxique au 2e ou 3e trimestre : quelles atteintes fœtales attendre ?",
    ["Croissance et fonction des organes"],
    ["Organes déjà formés", "Cerveau en développement"],
    "Mécanisme",
    "Après l’embryogenèse, le risque est un retard de croissance ou un déficit fonctionnel.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail"), saisie=unique("+Croissance et fonction des organes", "Malformations majeures", "Fausse couche précoce", "Absence d’implantation")))
C(Carte("v70-029-15", "029-01", "complications", "Exposition professionnelle", "unique", 5,
    "Homme exposé au plomb au travail : quel effet sur la procréation ?",
    ["Baisse de la fertilité"],
    ["Spermogramme", "Risque reprotoxique paternel"],
    "Complication",
    "Plomb, chaleur, pesticides et solvants altèrent la spermatogenèse.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail"), saisie=unique("+Baisse de la fertilité", "Rhésus incompatible", "Prématurité certaine", "Impuissance définitive")))
C(Carte("v70-029-16", "029-02", "germes", "Risques professionnels", "unique", 6,
    "Éleveuse de chèvres enceinte : quelle zoonose abortive redouter ?",
    ["Fièvre Q"],
    ["Embryogenèse terminée", "Cerveau en développement"],
    "Microbiologie",
    "Le contact avec les produits de mise bas transmet Coxiella ; éviction du poste.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+Fièvre Q", "Maladie de Lyme", "Leptospirose", "Tularémie")))
C(Carte("v70-029-17", "029-03", "seuils", "Protection de la maternité", "unique", 6,
    "Après le congé maternité, protection contre le licenciement : quelle durée ?",
    ["10 semaines"],
    ["Code du travail", "Sauf faute grave"],
    "Délai",
    "Protection absolue pendant le congé, puis relative durant 10 semaines.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+10 semaines", "2 semaines", "6 mois", "20 semaines")))
C(Carte("v70-029-18", "029-03", "sante-publique", "Allaitement au travail", "unique", 5,
    "Salariée qui allaite : temps quotidien légal pour tirer son lait ?",
    ["1 heure"],
    ["Pendant un an", "Code du travail"],
    "Durée",
    "Une heure par jour, en deux pauses, jusqu’au premier anniversaire de l’enfant.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+1 heure", "15 minutes", "2 heures", "4 heures")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-029-19", "029-01", "sante-publique", "Travail et grossesse", "unique", 7,
    "Gaz anesthésiques au bloc : quel risque pour la soignante enceinte ?",
    ["Fausse couche"],
    ["Protoxyde d’azote", "Ventilation de la salle"],
    "Santé publique",
    "Système antipollution obligatoire.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail"), saisie=unique("+Fausse couche", "Pré-éclampsie", "Jumeaux", "Placenta accreta")))
C(Carte("v70-029-20", "029-02", "sante-publique", "Travail et grossesse", "unique", 7,
    "Femme enceinte au travail : quelle charge maximale légale en France ?",
    ["25 kg"],
    ["Limite commune à toutes les femmes", "Diable : interdit enceinte"],
    "Seuil",
    "L’ANSES conseille bien moins pendant la grossesse.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+25 kg", "5 kg", "55 kg", "40 kg")))
C(Carte("v70-029-21", "029-03", "sante-publique", "Travail et grossesse", "unique", 7,
    "Grossesse et travail : comment rencontrer tôt le médecin du travail ?",
    ["Sur simple demande"],
    ["À l’initiative de la salariée", "Confidentialité"],
    "Santé publique",
    "Pas besoin d’attendre la déclaration.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+Sur simple demande", "Après 28 SA seulement", "Après deux arrêts", "Après l’accouchement")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-029-22", "029-01", "etiologies", "Grossesse et travail", "unique", 7,
    "Manutention et station debout de plus de 3 heures : quel effet sur le fœtus ?",
    ["Petit poids"],
    ["Diminution du débit utérin", "Fin de grossesse"],
    "Étiologie",
    "Aménagement du poste.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail"), saisie=unique("+Petit poids", "Fente labiale", "Surdité", "Spina bifida")))
C(Carte("v70-029-23", "029-02", "etiologies", "Grossesse et travail", "unique", 7,
    "Infirmière d’oncologie enceinte : quel risque de poste ?",
    ["Cytotoxiques"],
    ["Préparation et excrétas", "Gants et éviction"],
    "Étiologie",
    "Fausses couches, malformations.",
    ("INRS · Grossesse, maternité et travail (ED 6375) ; Code du travail, articles D4152-1 à D4152-12 et L1225-1 à L1225-16", "https://www.inrs.fr"), saisie=unique("+Cytotoxiques", "Latex", "Vibrations", "Hyperbarie")))
C(Carte("v71-029-01", "029-01", "mecanismes", "Trimestre des malformations", "unique", 2,
    "À quel trimestre un toxique du travail peut-il malformer l’embryon ?",
    ["Premier"],
    ["Organogenèse", "Avant la déclaration"],
    "Trimestre",
    "D’où l’intérêt de prévenir le médecin du travail dès le projet.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail"), saisie=unique("+Premier", "Deuxième", "Troisième", "Aucun")))
C(Carte("v71-029-02", "029-01", "complications", "Trop debout, trop lourd", "unique", 4,
    "Quel risque obstétrical augmentent travail debout et port de charges ?",
    ["Accouchement prématuré"],
    ["Plus de trois heures debout", "Aménager le poste"],
    "Risque",
    "Le médecin du travail peut changer le poste sans perte de salaire.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail"), saisie=unique("+Accouchement prématuré", "Prééclampsie", "Jumeaux", "Diabète")))
C(Carte("v71-029-03", "029-01", "complications", "Plomb de la mère", "unique", 5,
    "Quel organe du fœtus souffre le plus du plomb maternel ?",
    ["Cerveau"],
    ["Baisse du QI", "Le plomb quitte les os maternels"],
    "Organe",
    "Le plomb traverse le placenta librement.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail"), saisie=unique("+Cerveau", "Poumon", "Foie", "Rate")))
C(Carte("v71-029-04", "029-01", "complications", "Bruit et grossesse", "unique", 6,
    "Que risque d’abîmer un bruit intense de travail chez le fœtus ?",
    ["Oreille interne"],
    ["Plus de 80 dB", "Basses fréquences"],
    "Organe",
    "Le casque de la mère ne protège pas l’enfant.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail"), saisie=unique("+Oreille interne", "Rétine", "Peau", "Cordes vocales")))
C(Carte("v71-029-05", "029-01", "complications", "Père et plomb", "unique", 5,
    "Quel effet du plomb sur l’homme qui veut un enfant ?",
    ["Fertilité réduite"],
    ["Spermatozoïdes", "Batteries, décapage"],
    "Effet",
    "Chaleur, pesticides et solvants ont le même effet.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail"), saisie=unique("+Fertilité réduite", "Jumeaux plus fréquents", "Garçons plus fréquents", "Aucun effet connu")))
C(Carte("v71-029-06", "029-01", "mecanismes", "Toxique tardif", "unique", 6,
    "Que provoque un toxique après l’organogenèse ?",
    ["Retard de croissance"],
    ["Deuxième et troisième trimestres", "Fonction des organes"],
    "Conséquence",
    "Le cerveau reste sensible jusqu’au terme et au-delà.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail"), saisie=unique("+Retard de croissance", "Absence de membre", "Fente labiale", "Cardiopathie")))
C(Carte("v71-029-07", "029-01", "mecanismes", "Mise en place des organes", "unique", 3,
    "Quelle période de la grossesse couvre l’organogenèse ?",
    ["Premier trimestre"],
    ["Jusqu’à 10-12 SA", "Grossesse souvent ignorée"],
    "Période",
    "Un poste exposé doit être aménagé avant la conception.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail"), saisie=unique("+Premier trimestre", "Deuxième trimestre", "Troisième trimestre", "Mois précédant l’accouchement")))
C(Carte("v71-029-08", "029-01", "complications", "Agent tératogène", "unique", 3,
    "Que crée un agent tératogène pendant l’organogenèse ?",
    ["Malformation"],
    ["Entre 3 et 8 semaines", "Cœur, tube neural, membres"],
    "Effet",
    "Avant ce stade, la règle est souvent tout ou rien.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail"), saisie=unique("+Malformation", "Prématurité", "Hypoglycémie", "Allergie")))
C(Carte("v71-029-09", "029-01", "complications", "Tabac de la mère", "unique", 3,
    "Quel effet du tabac maternel sur le fœtus est le plus constant ?",
    ["Retard de croissance"],
    ["Environ 200 g en moins", "Dose-dépendant"],
    "Effet",
    "Un toxique du travail peut donner le même effet après 12 SA.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 29", "https://www.chu-rouen.fr/sante-travail"), saisie=unique("+Retard de croissance", "Macrosomie", "Surdité", "Ictère prolongé")))
