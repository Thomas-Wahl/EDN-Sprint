"""Item 295 · Prise en charge et accompagnement d’un malade atteint de cancer, y compris en soins palliatifs."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

INCA = ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr")
CNEC = ("Collège national des enseignants de cancérologie (CNEC) · Référentiel, item 295", "https://www.e-cancer.fr")
AFSOS = ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org")

LOT = Lot(items=[295], theme={295: "prevention"}, icone={295: "onco"}, etiquette={295: "Accompagnement en cancérologie"})
C = LOT.cartes.append

C(Carte("canc-rcp", "295-01", "methodologie", "Réunion de concertation pluridisciplinaire", "truefalse", 1,
    "Organisation de la prise en charge en cancérologie : vrai ou faux ?",
    ["Tout dossier passe en RCP, avant le traitement"],
    ["RCP", "Trois spécialités"],
    "Généralités",
    "Tout patient atteint de cancer doit voir son dossier discuté en réunion de concertation pluridisciplinaire (RCP) avant la mise en route du traitement (au moins trois spécialités : chirurgien, oncologue médical, radiothérapeute, avec radiologue et pathologiste). Les traitements doivent se faire dans un établissement autorisé, selon des référentiels. La proposition de la RCP est expliquée au patient, qui garde le choix ; l’essai clinique est proposé quand il existe.",
    INCA, saisie=vrai_faux("V Tout dossier de cancer doit être présenté en RCP | Seuls les cancers rares sont présentés en RCP", "V La RCP réunit au moins trois spécialités | La RCP réunit deux spécialités", "V Le patient peut refuser la proposition de la RCP | Le patient est tenu de suivre la proposition de la RCP", "F La RCP n’est requise que pour les cancers métastatiques | La RCP concerne tous les cancers, quel que soit le stade", "F La RCP se tient après la fin du traitement | La RCP se tient avant le début du traitement")))
C(Carte("canc-annonce", "295-02", "prises-en-charge", "Dispositif d’annonce", "order", 1,
    "Classe les temps du dispositif d’annonce.",
    ["Temps médical, temps soignant, soins de support, articulation avec la ville"],
    ["Plan cancer 2003", "Infirmière d’annonce"],
    "Dispositif d’annonce",
    "Le dispositif d’annonce, issu du premier Plan cancer (2003), comporte quatre temps : un temps médical (annonce du diagnostic puis de la proposition thérapeutique issue de la RCP, remise du PPS), un temps d’accompagnement soignant (infirmière d’annonce : reformulation, information, repérage des besoins), l’accès aux soins de support (psychologue, assistante sociale, diététicien, douleur), et l’articulation avec la médecine de ville (information du médecin traitant). L’annonce se fait dans un lieu calme, sans interruption, avec un proche si le patient le souhaite.",
    INCA, saisie=ordre("Temps médical d’annonce et de proposition thérapeutique", "Temps d’accompagnement soignant", "Accès aux soins de support", "Articulation avec le médecin traitant")))
C(Carte("canc-annonce-cas", "295-02", "prises-en-charge", "Bonnes pratiques de l’annonce", "multi", 2,
    "Quelles attitudes sont adaptées lors de l’annonce d’un cancer ?",
    ["Lieu calme, rythme du patient, vérifier la compréhension, proposer un proche"],
    ["Vérité progressive", "Reformulation"],
    "Annonce",
    "Attitudes adaptées : consultation dédiée et sans interruption, présence d’un proche si le patient le souhaite, partir de ce que sait le patient, annoncer progressivement au rythme de ses questions, vocabulaire simple, silences, vérification de la compréhension, présentation d’un projet de soins, remise de documents écrits. Le patient a le droit de ne pas savoir (sauf risque de transmission à des tiers). Annoncer d’abord à la famille sans l’accord du patient est contraire au secret médical.",
    CNEC, saisie=multiple("+Consultation dédiée sans interruption", "+Respecter le rythme des questions du patient", "+Vérifier la compréhension", "+Proposer la présence d’un proche", "Informer la famille avant le patient", "Annonce par téléphone sans consultation")))
C(Carte("canc-pps", "295-03", "methodologie", "Programme personnalisé de soins", "single", 1,
    "Qu’est-ce que le programme personnalisé de soins (PPS) ?",
    ["Document remis au patient détaillant son traitement"],
    ["Calendrier", "Contacts"],
    "PPS",
    "Le PPS est un document remis au patient à l’issue de l’annonce : il formalise la proposition thérapeutique de la RCP, le calendrier prévisionnel des traitements et des examens, les noms et coordonnées de l’équipe référente, et un volet social et de soins de support. Il est transmis au médecin traitant et évolue avec la maladie. À la fin des traitements, il est relayé par le programme personnalisé de l’après-cancer (PPAC).",
    INCA, saisie=unique("+Plan de traitement remis au patient", "Compte rendu anatomopathologique", "Consentement à un essai clinique", "Ordonnance de chimiothérapie")))
C(Carte("canc-evaluation", "295-04", "scores", "Évaluation d’un patient cancéreux", "match", 2,
    "Associe chaque outil d’évaluation à ce qu’il mesure.",
    ["Score OMS : état général ; G8 : dépistage oncogériatrique ; DN4 : douleur neuropathique"],
    ["Performance status", "G8"],
    "Évaluation",
    "L’évaluation du patient comprend : l’état général (performance status OMS/ECOG de 0 à 4, ou indice de Karnofsky), les comorbidités, l’état nutritionnel (perte de poids, IMC, albumine), le dépistage oncogériatrique après 70 ans (score G8, puis évaluation gériatrique si G8 ≤ 14), la douleur (EVA, EN, DN4 pour la composante neuropathique), l’état psychologique, la situation sociale et les souhaits du patient. Le performance status conditionne la faisabilité des traitements.",
    CNEC, saisie=appariement(("Score OMS (ECOG)", "Autonomie et état général"), ("Score G8", "Dépistage de la fragilité gériatrique"), ("DN4", "Composante neuropathique de la douleur"), ("Indice de masse corporelle et perte de poids", "État nutritionnel"))))
C(Carte("canc-ps", "295-04", "scores", "Performance status OMS", "single", 2,
    "Patient alité plus de la moitié de la journée, autonome pour sa toilette : score OMS ?",
    ["3"],
    ["0 à 4", "Alité"],
    "Performance status",
    "Score OMS (ECOG) : 0 activité normale ; 1 symptômes mais ambulatoire, travail léger possible ; 2 ambulatoire, autonome mais incapable de travailler, alité moins de 50 % du temps ; 3 capable seulement de soins personnels limités, alité ou au fauteuil plus de 50 % du temps ; 4 grabataire, totalement dépendant. Un score de 3 ou 4 contre-indique la plupart des chimiothérapies.",
    CNEC, saisie=unique("+3", "1", "2", "4")))
C(Carte("canc-situations", "295-05", "complications", "Urgences et situations symptomatiques", "match", 1,
    "Associe chaque situation à sa prise en charge urgente.",
    ["Compression médullaire : corticoïdes et IRM ; hypercalcémie : hydratation et bisphosphonate"],
    ["Urgences oncologiques", "Neutropénie fébrile"],
    "Situations symptomatiques",
    "Grandes situations : douleur, dyspnée, nausées et vomissements, anorexie et dénutrition, asthénie, anxiété et dépression, constipation. Urgences : compression médullaire (corticoïdes à forte dose, IRM du rachis entier, radiothérapie ou chirurgie), hypercalcémie (hydratation, bisphosphonate IV ou dénosumab), neutropénie fébrile (antibiothérapie probabiliste dans l’heure), syndrome cave supérieur (anticoagulation, endoprothèse), occlusion intestinale.",
    CNEC, saisie=appariement(("Compression médullaire", "Corticoïdes et IRM du rachis en urgence"), ("Hypercalcémie maligne", "Hydratation et bisphosphonate IV"), ("Neutropénie fébrile", "Antibiothérapie dans l’heure"), ("Syndrome cave supérieur", "Endoprothèse veineuse"))))
C(Carte("canc-douleur", "295-06", "medicaments", "Douleur cancéreuse et morphine", "truefalse", 1,
    "Douleur cancéreuse traitée par morphine : vrai ou faux ?",
    ["Interdoses de 1/10 à 1/6, laxatif systématique"],
    ["Interdose", "Constipation"],
    "Douleur",
    "La douleur cancéreuse s’évalue (EVA, EN, EVS, échelles comportementales si besoin), se caractérise (nociceptive, neuropathique avec DN4, mixte ; douleur de fond et accès douloureux paroxystiques) et se traite selon les paliers de l’OMS. Morphine : titration orale (libération immédiate) puis forme à libération prolongée, interdoses de 1/10 à 1/6 de la dose quotidienne pour les accès, laxatif systématique, prévention des nausées les premiers jours, réévaluation régulière. Les douleurs neuropathiques relèvent de la gabapentine, de la prégabaline ou d’un antidépresseur tricyclique.",
    CNEC, saisie=vrai_faux("V Les interdoses représentent 1/10 à 1/6 de la dose quotidienne | Les interdoses représentent la moitié de la dose quotidienne", "V Un laxatif est prescrit systématiquement | Un laxatif est prescrit seulement en cas de constipation", "V Une douleur neuropathique se dépiste par le DN4 | Une douleur neuropathique se dépiste par l’EVA", "F La constipation sous morphine s’atténue en quelques jours | La constipation sous morphine persiste tout au long du traitement", "F Les accès douloureux se traitent en augmentant d’abord la forme prolongée | Les accès douloureux se traitent par des interdoses à libération immédiate")))
C(Carte("canc-support-def", "295-07", "prises-en-charge", "Définition des soins de support", "single", 2,
    "Que sont les soins oncologiques de support ?",
    ["Soins associés aux traitements, tout au long de la maladie"],
    ["Pas seulement palliatif", "Panier de soins"],
    "Soins de support",
    "Les soins oncologiques de support sont l’ensemble des soins et soutiens nécessaires aux personnes malades tout au long de la maladie, conjointement aux traitements spécifiques : prise en charge de la douleur, nutrition, soutien psychologique, aide sociale, activité physique adaptée, et soins complémentaires (préservation de la fertilité, socio-esthétique, sevrage tabagique, aide aux aidants). Ils ne se limitent pas à la phase palliative ; les soins palliatifs en font partie.",
    AFSOS, saisie=unique("+Soins associés tout au long de la maladie", "Soins réservés à la fin de vie", "Traitements anticancéreux de deuxième ligne", "Médecines alternatives à la chimiothérapie")))
C(Carte("canc-support-ttt", "295-08", "prises-en-charge", "Complications des traitements", "match", 2,
    "Associe chaque complication des traitements à sa prise en charge.",
    ["Nausées : sétron et aprépitant ; mucite : bains de bouche ; neutropénie fébrile : antibiotiques"],
    ["Prévention", "Nausées"],
    "Complications des traitements",
    "Nausées et vomissements chimio-induits : prévention adaptée au potentiel émétisant (sétron, aprépitant, corticoïde, olanzapine). Mucite : hygiène buccale, bains de bouche au bicarbonate, antalgiques. Neutropénie fébrile : antibiothérapie probabiliste urgente, G-CSF en prophylaxie selon le risque. Alopécie : casque réfrigérant, prothèse capillaire remboursée. Fatigue : activité physique adaptée. Radiodermite : soins cutanés. Extravasation : arrêt de la perfusion, aspiration, avis spécialisé.",
    AFSOS, saisie=appariement(("Nausées chimio-induites", "Sétron et aprépitant en prévention"), ("Mucite", "Bains de bouche au bicarbonate"), ("Neutropénie fébrile", "Antibiothérapie probabiliste urgente"), ("Fatigue liée au cancer", "Activité physique adaptée"))))
C(Carte("canc-alternatives", "295-09", "sante-publique", "Médecines complémentaires et alternatives", "sort", 2,
    "Médecine complémentaire ou alternative ?",
    ["Complémentaire : associée aux traitements ; alternative : les remplace"],
    ["Remplace", "Dérives"],
    "Médecines alternatives",
    "Une pratique complémentaire s’ajoute aux traitements validés pour améliorer le confort (acupuncture, hypnose, méditation, sophrologie) ; une pratique alternative prétend les remplacer, avec une perte de chance majeure (mortalité accrue). Le médecin interroge sans jugement sur ces pratiques (interactions : millepertuis, pamplemousse, curcuma, compléments à forte dose d’antioxydants), informe et signale les dérives sectaires (MIVILUDES).",
    CNEC, saisie=tri("Complémentaire", "Alternative", a=["Hypnose pendant une ponction", "Acupuncture contre les nausées", "Méditation de pleine conscience"], b=["Jeûne remplaçant la chimiothérapie", "Régime cétogène à la place de la chirurgie", "Plantes remplaçant l’hormonothérapie"])))
C(Carte("canc-parcours", "295-10", "methodologie", "Phases du parcours de soins", "order", 2,
    "Classe les phases du parcours de soins en cancérologie.",
    ["Diagnostic, annonce, traitement, après-cancer, éventuelle rechute, palliatif"],
    ["PPAC", "Soins palliatifs précoces"],
    "Parcours",
    "Le parcours de soins comprend : la phase diagnostique (souvent après un dépistage ou des symptômes, avec biopsie et bilan d’extension), l’annonce et la RCP, la phase thérapeutique (chirurgie, radiothérapie, traitements systémiques) avec soins de support, l’après-cancer (surveillance, PPAC, réinsertion, droit à l’oubli), puis éventuellement la rechute et la phase palliative. Les soins palliatifs peuvent débuter tôt, en association avec les traitements spécifiques, et le médecin traitant intervient à chaque phase.",
    INCA, saisie=ordre("Phase diagnostique", "Annonce et RCP", "Phase thérapeutique", "Surveillance et après-cancer", "Phase palliative en cas d’évolution")))
C(Carte("canc-palliatif", "295-10", "prises-en-charge", "Soins palliatifs précoces", "truefalse", 2,
    "Soins palliatifs en cancérologie : vrai ou faux ?",
    ["Peuvent débuter pendant les traitements spécifiques"],
    ["Précoces", "Qualité de vie"],
    "Phase palliative",
    "Les soins palliatifs visent la qualité de vie et le soulagement des symptômes d’une maladie grave et évolutive ; ils peuvent être intégrés précocement, en même temps que les traitements anticancéreux, ce qui améliore la qualité de vie et parfois la survie (cancer bronchique métastatique). Ils mobilisent l’équipe référente, l’équipe mobile de soins palliatifs, l’HAD ou un réseau, et le médecin traitant. Les directives anticipées et la personne de confiance sont abordées. Ils ne se limitent pas aux derniers jours de vie.",
    CNEC, saisie=vrai_faux("V Les soins palliatifs peuvent débuter pendant une chimiothérapie | Les soins palliatifs imposent l’arrêt de la chimiothérapie", "V Leur intégration précoce améliore la qualité de vie | Leur intégration précoce ne modifie pas la qualité de vie", "V Les directives anticipées sont abordées | Les directives anticipées ne sont pas abordées", "F Ils sont réservés aux derniers jours de vie | Ils peuvent débuter dès le diagnostic d’une maladie grave", "F Ils imposent l’arrêt du traitement anticancéreux | Ils peuvent coexister avec un traitement anticancéreux")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "canc-support-def": "edn-295-07-v58",
    "canc-rcp": "lot-295-01",
    "canc-annonce": "lot-295-02",
    "canc-pps": "lot-295-03",
    "canc-evaluation": "lot-295-04",
    "canc-situations": "lot-295-05",
    "canc-douleur": "lot-295-06",
    "canc-support-ttt": "lot-295-08",
    "canc-alternatives": "lot-295-09",
    "canc-parcours": "lot-295-10"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("canc-v-compr", "295-05", "prises-en-charge", "Urgences symptomatiques en cancérologie", "single", 5,
    "Cancer du sein, rachialgie et déficit des membres inférieurs : première mesure ?",
    ["Corticothérapie à forte dose"],
    ["Moelle", "Œdème", "Déficit"],
    "Avant l’IRM",
    "Compression médullaire néoplasique : urgence ; corticothérapie à forte dose dès la suspicion, IRM médullaire en urgence, puis avis neurochirurgical et radiothérapie. Le pronostic fonctionnel dépend de l’état neurologique au moment du traitement.",
    CNEC, saisie=unique("+Corticothérapie à forte dose", "Antalgique de palier 1 et surveillance", "Scintigraphie osseuse programmée", "Kinésithérapie de mobilisation")))
C(Carte("canc-v-interdose", "295-06", "medicaments", "Douleur cancéreuse et morphine", "single", 5,
    "Morphine LP 120 mg/j : dose d’une interdose orale à libération immédiate ?",
    ["10 à 20 mg"],
    ["Fraction", "Accès", "Sixième"],
    "Un dixième à un sixième",
    "Interdose de morphine à libération immédiate : 1/10 à 1/6 de la dose quotidienne, renouvelable toutes les heures. Pour 120 mg/j : 10 à 20 mg. Si plus de 3-4 interdoses par jour, réajuster le traitement de fond. Toujours associer un laxatif ; surveiller sédation et fréquence respiratoire.",
    AFSOS, saisie=unique("+10 à 20 mg", "1 à 2 mg", "40 à 60 mg", "120 mg")))
C(Carte("canc-w-hyca", "295-05", "prises-en-charge", "Urgences symptomatiques en cancérologie", "single", 6,
    "Cancer, confusion, polyurie, calcémie corrigée 3,5 mmol/L : traitement ?",
    ["Hydratation puis bisphosphonate"],
    ["Hypercalcémie", "Réhydratation", "Zolédronate"],
    "Urgence métabolique",
    "Hypercalcémie maligne : réhydratation par sérum salé isotonique, puis bisphosphonate IV (zolédronate) ou dénosumab ; arrêt des médicaments hypercalcémiants.",
    CNEC, saisie=unique("+Hydratation puis bisphosphonate", "Furosémide en monothérapie", "Supplémentation en vitamine D", "Restriction hydrique stricte et repos")))
C(Carte("canc-w-eva", "295-06", "signes", "Évaluation de la douleur cancéreuse", "single", 6,
    "Douleur cancéreuse, patient communicant : outil d’évaluation de l’intensité ?",
    ["Échelle visuelle analogique"],
    ["Auto-évaluation", "Réglette", "0 à 10"],
    "Patient capable de s’exprimer",
    "Douleur : auto-évaluation (EVA, EN, EVS) si patient communicant ; hétéro-évaluation (Algoplus, Doloplus) sinon. Caractériser mécanisme (nociceptif, neuropathique : DN4), accès douloureux paroxystiques.",
    AFSOS, saisie=unique("+Échelle visuelle analogique", "Algoplus", "Doloplus", "Score de Glasgow et réflexes ostéotendineux")))
C(Carte("canc-w-rcp", "295-01", "sante-publique", "Organisation de la cancérologie", "single", 6,
    "Où se décide le traitement de tout nouveau patient atteint de cancer ?",
    ["Réunion de concertation pluridisciplinaire"],
    ["Plusieurs spécialités", "Plan Cancer", "Avis collégial"],
    "Décision collégiale",
    "Tout dossier de cancer est présenté en réunion de concertation pluridisciplinaire (RCP), réunissant au moins trois spécialités ; la proposition thérapeutique est ensuite remise au patient dans le PPS.",
    INCA, saisie=unique("+Réunion de concertation pluridisciplinaire", "Consultation du médecin traitant", "Comité de protection des personnes", "Commission médicale d’établissement de l’hôpital")))
C(Carte("canc-w-pps", "295-03", "sante-publique", "Programme personnalisé de soins", "single", 6,
    "Programme personnalisé de soins : à qui est-il remis ?",
    ["Au patient"],
    ["Document", "Calendrier", "Copie au médecin traitant"],
    "Destinataire",
    "Le PPS, remis au patient lors de la consultation d’annonce, décrit la proposition thérapeutique issue de la RCP, le calendrier, les contacts ; il est transmis au médecin traitant.",
    INCA, saisie=unique("+Au patient", "À l’Assurance maladie", "À l’employeur", "À la caisse de retraite complémentaire")))
C(Carte("canc-w-annonce", "295-02", "sante-publique", "Dispositif d’annonce", "single", 6,
    "Dispositif d’annonce : temps assuré par l’infirmière ?",
    ["Temps d’accompagnement soignant"],
    ["Reformulation", "Écoute", "Orientation"],
    "Deuxième temps",
    "Dispositif d’annonce : temps médical (annonce, proposition thérapeutique), temps d’accompagnement soignant (infirmier : reformulation, écoute, orientation), accès aux soins de support, articulation avec la médecine de ville.",
    INCA, saisie=unique("+Temps d’accompagnement soignant", "Temps de chirurgie", "Temps de consentement écrit", "Temps de décision thérapeutique en RCP")))
C(Carte("canc-w-ecog", "295-04", "scores", "Évaluation du patient cancéreux", "single", 6,
    "Patient ambulatoire, travail léger possible, gêné pour les efforts : score OMS ?",
    ["1"],
    ["ECOG", "Autonomie", "Activité"],
    "État général",
    "Score OMS/ECOG : 0 activité normale ; 1 gêné pour les efforts, travail léger possible ; 2 ambulatoire, autonome, alité < 50 % ; 3 alité > 50 % ; 4 grabataire.",
    CNEC, saisie=unique("+1", "0", "3", "4")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("canc-z-an1", "295-02", "prises-en-charge", "Dispositif d’annonce", "truefalse", 5,
    "Dispositif d’annonce du cancer : vrai ou faux ?",
    ["Vrai"],
    ["Plan", "Temps", "Projet"],
    "Cadre",
    "Le dispositif d’annonce, issu du premier Plan cancer, comporte quatre temps : temps médical (annonce, présentation d’un projet de soins issu de la RCP), temps d’accompagnement soignant, accès aux soins de support, articulation avec la médecine de ville.",
    INCA, saisie=vrai_faux("V Il est issu du premier Plan cancer | Il date de la loi de 2016",
                           "V Il comporte quatre temps | Il se limite à une consultation médicale",
                           "V Un projet de soins est présenté au patient | Le projet de soins n’est pas présenté au patient")))
C(Carte("canc-z-an2", "295-02", "prises-en-charge", "Famille et secret", "single", 5,
    "Annonce d’un cancer : la famille demande à être informée avant le patient. Conduite ?",
    ["Informer d’abord le patient"],
    ["Secret", "Accord", "Personne de confiance"],
    "Éthique",
    "Annoncer d’abord à la famille sans l’accord du patient est contraire au secret médical ; le patient décide de ce qui est partagé, sauf s’il souhaite être tenu dans l’ignorance (sauf risque de transmission à des tiers).",
    INCA, saisie=unique("+Informer d’abord le patient", "Informer la famille en premier", "Ne rien dire au patient", "Laisser la famille annoncer elle-même")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("canc-u-ps1", "295-04", "scores", "Performance status", "match", 5,
    "Associe chaque score OMS/ECOG à l’état du patient.",
    ["0 : normal ; 3 : soins limités ; 4 : alité"],
    ["Autonomie", "Échelle de 0 à 4", "ECOG"],
    "Performance status",
    "Performance status OMS/ECOG de 0 à 4 : 0 activité normale, 1 symptômes sans limitation des soins personnels, 2 ambulatoire > 50 % du temps, 3 capable seulement de soins personnels limités, 4 alité ; il conditionne la faisabilité des traitements.",
    INCA, saisie=appariement(("PS 0", "Activité normale"), ("PS 2", "Debout plus de la moitié du temps"), ("PS 3", "Soins personnels limités"), ("PS 4", "Alité en permanence"))))
C(Carte("canc-u-ps2", "295-04", "scores", "Performance status", "single", 5,
    "Cancer, performance status OMS à 4 : conséquence habituelle ?",
    ["Chimiothérapie contre-indiquée"],
    ["Alitement", "Faisabilité", "Toxicité"],
    "Décision",
    "Le performance status conditionne la faisabilité des traitements : un PS à 4 contre-indique la plupart des chimiothérapies et oriente vers les soins de support.",
    INCA, saisie=unique("+Chimiothérapie contre-indiquée", "Chimiothérapie à pleine dose", "Chirurgie lourde d’emblée", "Essai thérapeutique de phase I")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("canc-s-sym1", "295-05", "prises-en-charge", "Compression médullaire", "single", 5,
    "Compression médullaire métastatique : facteur pronostique fonctionnel principal ?",
    ["État neurologique au traitement"],
    ["Délai", "Marche", "IRM"],
    "Pronostic",
    "Compression médullaire métastatique : corticothérapie à forte dose, IRM rachidienne en urgence, puis avis neurochirurgical et radiothérapie ; le pronostic fonctionnel dépend de l’état neurologique au moment du traitement.",
    INCA, saisie=unique("+État neurologique au traitement", "Type histologique", "Âge du patient au diagnostic initial", "Taux de PSA")))
C(Carte("canc-s-sym2", "295-05", "prises-en-charge", "Hypercalcémie maligne", "single", 5,
    "Hypercalcémie maligne : premier traitement ?",
    ["Réhydratation par sérum salé"],
    ["Polyurie", "Volume", "Isotonique"],
    "Ordre",
    "Hypercalcémie maligne : réhydratation par sérum salé isotonique (la polyurie entraîne une déshydratation), puis bisphosphonate IV (ou dénosumab) ; arrêt des médicaments hypercalcémiants.",
    AFSOS, saisie=unique("+Réhydratation par sérum salé", "Furosémide d’emblée sans hydratation", "Calcium IV", "Vitamine D")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("canc-g-pps1", "295-03", "methodologie", "PPS : contenu", "truefalse", 5,
    "Programme personnalisé de soins : vrai ou faux ?",
    ["Issu de la proposition de la RCP"],
    ["Après-cancer", "Calendrier"],
    "Parcours",
    "Le PPS, remis au patient lors du dispositif d’annonce, décrit la proposition thérapeutique issue de la RCP, le calendrier des traitements, les contacts et les soins de support ; il est relayé par le programme personnalisé de l’après-cancer.",
    INCA, saisie=vrai_faux("V Il est remis lors du dispositif d’annonce | Il est remis à la fin des traitements",
                          "V Il est relayé par le programme de l’après-cancer | Il remplace le suivi après le cancer",
                          "F Il est réservé à l’équipe soignante | Il est remis au patient")))
C(Carte("canc-g-dou1", "295-06", "medicaments", "Morphine : effets indésirables", "multi", 5,
    "Morphine en cancérologie : mesures associées dès l’initiation ?",
    ["Laxatif", "Antiémétique les premiers jours si besoin"],
    ["Constipation", "Interdoses"],
    "Douleur",
    "Évaluation par EVA, EN ou échelles comportementales si besoin ; morphine titrée avec interdoses de 1/10 à 1/6 de la dose journalière ; laxatif systématique (la constipation ne s’épuise pas), prévention des nausées les premiers jours, surveillance de la vigilance et de la respiration.",
    AFSOS, saisie=multiple("+Laxatif", "+Antiémétique les premiers jours si besoin", "Antitussif", "Naloxone en continu")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("canc-e-ec1", "295-01", "prises-en-charge", "Essai clinique", "single", 4,
    "Cancérologie : quand proposer un essai clinique ?",
    ["Dès qu’un protocole adapté existe"],
    ["RCP", "Inclusion", "Recherche"],
    "Moment",
    "Tout dossier passe en RCP avant la mise en route du traitement ; l’essai clinique est proposé quand il existe ; la proposition thérapeutique est remise au patient dans le PPS.",
    INCA, saisie=unique("+Dès qu’un protocole adapté existe", "Après échec de trois lignes", "En fin de vie", "Chez les moins de 18 ans")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("canc-n-sup1", "295-08", "prises-en-charge", "Soins de support", "match", 5,
    "Associer toxicité et mesure de support",
    ["Associer"],
    ["Chimiothérapie", "Prévention"],
    "Support",
    "Alopécie : casque réfrigérant, prothèse capillaire remboursée ; mucite : hygiène buccale, bains de bouche ; neutropénie : G-CSF en prophylaxie selon le risque ; toxicité cutanée des anti-EGFR : soins cutanés ; extravasation : arrêt de la perfusion.",
    AFSOS, saisie=appariement(("Alopécie", "Casque réfrigérant"), ("Mucite", "Hygiène buccale"), ("Neutropénie", "G-CSF"), ("Extravasation", "Arrêt de la perfusion"))))
C(Carte("canc-n-sup2", "295-08", "prises-en-charge", "Extravasation", "single", 5,
    "Extravasation de chimiothérapie : premier geste ?",
    ["Arrêter la perfusion"],
    ["Aspiration", "Nécrose"],
    "Geste",
    "Extravasation : arrêter la perfusion, aspirer par le cathéter laissé en place, puis mesures selon la molécule.",
    AFSOS, saisie=unique("+Arrêter la perfusion", "Accélérer le débit pour rincer", "Retirer le cathéter puis masser", "Poursuivre et surveiller")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("canc-r-alt1", "295-09", "prises-en-charge", "Médecines alternatives", "match", 5,
    "Médecines non conventionnelles et cancer : associer notion et définition",
    ["Associer"],
    ["Confort", "Sectaire"],
    "Concepts",
    "Pratique complémentaire : s’ajoute aux traitements validés pour améliorer le confort ; pratique alternative : remplace un traitement validé, avec une perte de chance majeure (mortalité accrue) ; certains compléments (antioxydants à forte dose, millepertuis) interagissent ; le médecin interroge sans jugement et signale les dérives sectaires (Miviludes).",
    AFSOS, saisie=appariement(("Complémentaire", "S’ajoute au traitement"), ("Alternative", "Remplace le traitement"), ("Millepertuis", "Interaction"), ("Dérive sectaire", "Signalement"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("canc-t-sup1", "295-07", "prises-en-charge", "Soins de support", "truefalse", 3,
    "Soins de support en cancérologie : vrai ou faux ?",
    ["Évaluer"],
    ["Conjointement", "Spécifiques"],
    "Définition",
    "Ensemble des soins et soutiens nécessaires aux personnes malades tout au long de la maladie, conjointement aux traitements spécifiques : prise en charge de la douleur, de la fatigue, nutrition, soutien psychologique et social, activité physique adaptée, soins palliatifs (les soins palliatifs en font partie). Ils ne se limitent pas à la phase palliative.",
    AFSOS, saisie=vrai_faux("V Tout au long de la maladie | Seulement en phase palliative", "V Activité physique adaptée incluse | Activité physique déconseillée", "V Soins palliatifs inclus | Soins palliatifs exclus")))
C(Carte("canc-t-sup2", "295-07", "prises-en-charge", "Contenu des soins de support", "multiple", 3,
    "Soins de support : composantes ?",
    ["Douleur", "Nutrition", "Soutien psychologique", "Activité physique adaptée"],
    ["AFSOS", "Conjoints"],
    "Définition",
    "Douleur, fatigue, nutrition, soutien psychologique et social, activité physique adaptée, socio-esthétique, soins palliatifs.",
    AFSOS, saisie=multiple("+Douleur", "+Nutrition", "+Soutien psychologique", "+Activité physique adaptée", "Chimiothérapie", "Radiothérapie")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("canc-c-sym1", "295-05", "prises-en-charge", "Hypercalcémie maligne", "multiple", 3,
    "Hypercalcémie maligne : prise en charge ?",
    ["Réhydratation", "Bisphosphonate IV", "Arrêt des médicaments hypercalcémiants"],
    ["Calcium", "Cancer"],
    "Traitement",
    "La polyurie entraîne une déshydratation : réhydratation par sérum salé, bisphosphonate IV (ou dénosumab), arrêt des médicaments hypercalcémiants (thiazidiques, vitamine D, calcium).",
    AFSOS, saisie=multiple("+Réhydratation", "+Bisphosphonate IV", "+Arrêt des médicaments hypercalcémiants", "Diurétique thiazidique", "Supplément de vitamine D")))
C(Carte("canc-c-sym2", "295-05", "prises-en-charge", "Compression médullaire néoplasique", "order", 3,
    "Compression médullaire métastatique : séquence ?",
    ["Corticoïdes à forte dose", "IRM rachidienne en urgence", "Avis neurochirurgical"],
    ["Moelle", "Oncologie"],
    "Séquence",
    "Corticoïdes à forte dose dès la suspicion, IRM de tout le rachis en urgence, puis avis neurochirurgical (décompression) ou radiothérapie.",
    INCA, saisie=ordre("Corticoïdes à forte dose", "IRM rachidienne en urgence", "Avis neurochirurgical")))
C(Carte("canc-c-sym3", "295-05", "prises-en-charge", "Urgences en cancérologie", "match", 3,
    "Situation et prise en charge : appariez.",
    ["Appariement"],
    ["Oncologie", "Urgence"],
    "Grandes situations",
    "Hypercalcémie : réhydratation, bisphosphonate. Compression médullaire : corticoïdes, IRM, neurochirurgie ou radiothérapie. Neutropénie fébrile : antibiothérapie dans l’heure. Occlusion intestinale sur carcinose : anti-sécrétoires, corticoïdes. Vomissements chimio-induits : sétron, aprépitant.",
    AFSOS, saisie=appariement(("Hypercalcémie", "Bisphosphonate IV"), ("Compression médullaire", "Corticoïdes et IRM"), ("Neutropénie fébrile", "Antibiotique dans l’heure"), ("Occlusion sur carcinose", "Anti-sécrétoires"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("canc-p-ps1", "295-04", "scores", "Performance status OMS", "match", 3,
    "Score OMS et état du patient : appariez.",
    ["Appariement"],
    ["Oncologie", "Autonomie"],
    "Évaluation",
    "PS 0 : activité normale. PS 1 : symptômes, travail léger possible. PS 2 : autonome mais incapable de travailler, alité < 50 % du temps. PS 3 : alité > 50 % du temps. PS 4 : grabataire. Le performance status conditionne la faisabilité des traitements.",
    INCA, saisie=appariement(("PS 0", "Activité normale"), ("PS 1", "Travail léger possible"), ("PS 2", "Autonome, incapable de travailler"), ("PS 4", "Grabataire"))))
C(Carte("canc-p-ann1", "295-02", "sante-publique", "Dispositif d’annonce", "truefalse", 3,
    "Qui informer en premier d’un cancer : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Oncologie", "Annonce"],
    "Annonce",
    "Le patient est informé en premier, sauf s’il souhaite être tenu dans l’ignorance (sauf risque de transmission à des tiers) ; annoncer d’abord à la famille sans l’accord du patient est contraire au secret médical. Dispositif : temps médical, temps soignant (repérage des besoins, remise de documents écrits), accès aux soins de support (assistante sociale, psychologue), lien avec le médecin traitant.",
    INCA, saisie=vrai_faux("V Patient informé en premier | Famille informée en premier", "V Souhait d’ignorance respecté | Souhait d’ignorance ignoré par le médecin", "V Temps soignant de repérage des besoins | Pas de temps soignant prévu")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("canc-q2-opi1", "295-06", "medicaments", "Opioïdes en cancérologie", "truefalse", 3,
    "Morphine orale pour douleur cancéreuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cancer", "Morphine"],
    "Titration",
    "Titration orale (libération immédiate) puis traitement de fond à libération prolongée + interdoses (1/10 à 1/6 de la dose journalière). Si plus de 3-4 interdoses par jour : réajuster le traitement de fond. Laxatif systématique, prévention des nausées les premiers jours, réévaluation régulière ; douleur neuropathique : ajout d’un antiépileptique ou d’un antidépresseur tricyclique.",
    AFSOS, saisie=vrai_faux("V Plus de 3-4 interdoses : réajuster le fond | Plus de 3-4 interdoses : arrêter la morphine", "V Laxatif associé | Laxatif inutile", "V Interdose ≈ 1/10 de la dose journalière | Interdose ≈ moitié de la dose journalière")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("canc-s2-pps1", "295-03", "sante-publique", "Programme personnalisé de soins", "truefalse", 2,
    "PPS : destinataires et contenu, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cancer", "RCP"],
    "Parcours",
    "Le PPS formalise la proposition thérapeutique issue de la RCP, remise au patient (qui garde le choix) lors du dispositif d’annonce : calendrier prévisionnel des traitements, coordonnées de l’équipe référente, volet social ; il est transmis au médecin traitant. Les traitements se font dans un établissement autorisé.",
    INCA, saisie=vrai_faux("V Remis au patient | Réservé à l’équipe", "V Transmis au médecin traitant | Caché au médecin traitant", "V Volet social inclus | Volet médical restreint")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("canc-a3-pps1", "295-01", "sante-publique", "Programme personnalisé de soins", "unique", 2,
    "Cancer : document remis au patient après la RCP ?",
    ["Programme personnalisé de soins"],
    ["Cancer", "Patient"],
    "Document",
    "Tout dossier passe en réunion de concertation pluridisciplinaire (chirurgien, oncologue médical, radiothérapeute, radiologue, pathologiste) ; la proposition thérapeutique est ensuite remise au patient, qui garde le choix, dans le programme personnalisé de soins (PPS) ; dispositif d’annonce ; les traitements doivent se faire dans un établissement autorisé ; proposer un essai clinique s’il existe.",
    INCA, saisie=unique("+Programme personnalisé de soins", "Directives anticipées", "Plan d’aide à domicile de la CARSAT locale", "Certificat de guérison")))
C(Carte("canc-a3-vom1", "295-05", "medicaments", "Vomissements chimio-induits", "multiple", 2,
    "Vomissements chimio-induits : médicaments préventifs ?",
    ["Sétrons", "Aprépitant", "Corticoïdes"],
    ["Chimiothérapie", "Nausées"],
    "Antiémétiques",
    "Grandes situations : compression médullaire (corticoïdes à forte dose, IRM, radiothérapie ou chirurgie), hypercalcémie (la polyurie entraîne une déshydratation : réhydratation par sérum salé puis bisphosphonate), vomissements chimio-induits (sétrons, aprépitant, corticoïdes), douleur, syndrome cave supérieur.",
    AFSOS, saisie=multiple("+Sétrons", "+Aprépitant", "+Corticoïdes", "Métoclopramide au long cours", "Morphine")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("canc-b3-eval1", "295-04", "prises-en-charge", "Évaluation du patient cancéreux", "multiple", 2,
    "Patient cancéreux : éléments de l’évaluation initiale ?",
    ["Comorbidités", "Situation sociale", "État nutritionnel"],
    ["Cancer", "Évaluation"],
    "Bilan",
    "L’évaluation du patient comprend : état général (performance status OMS : 0 normal à 4 totalement dépendant), état nutritionnel, comorbidités, la situation sociale, évaluation gériatrique (G8) chez le sujet âgé, douleur et symptômes ; le performance status conditionne la faisabilité des traitements ; un PS à 4 oriente vers les soins de support.",
    INCA, saisie=multiple("+Comorbidités", "+Situation sociale", "+État nutritionnel", "Groupe sanguin", "Rang dans la fratrie")))
C(Carte("canc-b3-mor1", "295-06", "medicaments", "Morphine : titration", "multiple", 2,
    "Douleur cancéreuse sous morphine orale : mesures associées ?",
    ["Laxatif", "Surveillance de la sédation", "Antiémétique les premiers jours"],
    ["Morphine", "Cancer"],
    "Titration",
    "Morphine orale : titration orale (LP + interdoses de 1/10 à 1/6 de la dose quotidienne, renouvelable toutes les heures), laxatif systématique, prévention des nausées les premiers jours, surveiller sédation et fréquence respiratoire, réévaluation régulière ; douleur neuropathique associée : ajout d’un antidépresseur tricyclique ou d’un gabapentinoïde.",
    AFSOS, saisie=multiple("+Laxatif", "+Surveillance de la sédation", "+Antiémétique les premiers jours", "Arrêt des interdoses", "Diurétique systématique")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("canc-c3-pps1", "295-03", "methodologie", "PPS : contenu", "multiple", 2,
    "Programme personnalisé de soins : contenu ?",
    ["Calendrier des traitements", "Coordonnées de l’équipe référente", "Soins de support"],
    ["Cancer", "Document"],
    "Contenu",
    "Programme personnalisé de soins : document remis au patient ; il formalise la proposition thérapeutique issue de la RCP, le calendrier prévisionnel des traitements, les coordonnées de l’équipe référente et des contacts, le volet social et de soins de support ; les traitements se font dans un établissement autorisé ; il est transmis au médecin traitant.",
    INCA, saisie=multiple("+Calendrier des traitements", "+Coordonnées de l’équipe référente", "+Soins de support", "Résultats des examens de dépistage familial", "Avis du notaire")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("canc-g3-dispo1", "295-01", "sante-publique", "Dispositif d’annonce", "multiple", 2,
    "Dispositif d’annonce en cancérologie : temps prévus ?",
    ["Temps médical d’annonce", "Temps d’accompagnement soignant", "Accès aux soins de support"],
    ["Cancer", "Annonce"],
    "Annonce",
    "Dispositif d’annonce du cancer (Plan cancer) : temps médical (annonce du diagnostic, proposition thérapeutique après RCP, PPS), temps d’accompagnement soignant (infirmier), accès aux soins de support (psychologue, assistante sociale, diététicien), articulation avec le médecin traitant.",
    INCA, saisie=multiple("+Temps médical d’annonce", "+Temps d’accompagnement soignant", "+Accès aux soins de support", "Annonce par courrier", "Annonce par téléphone")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("canc-h3-sym1", "295-05", "prises-en-charge", "Hypercalcémie maligne : réhydratation", "unique", 2,
    "Hypercalcémie maligne avec polyurie : premier traitement ?",
    ["Réhydratation par sérum salé isotonique"],
    ["Cancer", "Calcium"],
    "Premier geste",
    "Hypercalcémie maligne : la polyurie entraîne une déshydratation ; premier traitement = réhydratation par sérum salé isotonique, puis bisphosphonate IV.",
    AFSOS, saisie=unique("+Réhydratation par sérum salé isotonique", "Furosémide intraveineux d’emblée sans remplissage", "Restriction hydrique stricte sur 24 heures", "Corticothérapie intraveineuse à forte dose")))
C(Carte("canc-h3-sym2", "295-05", "prises-en-charge", "Soins de support : situations", "multiple", 2,
    "Cancer : grandes situations de prise en charge symptomatique ?",
    ["Vomissements chimio-induits", "Dénutrition", "Asthénie"],
    ["Cancer", "Confort"],
    "Symptômes",
    "Grandes situations symptomatiques en cancérologie : douleur, vomissements chimio-induits, anorexie, dénutrition, asthénie, dyspnée, anxiété.",
    AFSOS, saisie=multiple("+Vomissements chimio-induits", "+Dénutrition", "+Asthénie", "Polyglobulie", "Hypertrichose")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("canc-n3-gen1", "295-01", "prises-en-charge", "Cancérologie : parcours", "order", 2,
    "Parcours en cancérologie : remettre les étapes dans l’ordre",
    ["Ordre"],
    ["Cancer", "Parcours"],
    "Parcours",
    "Tout patient atteint de cancer doit voir son dossier discuté en réunion de concertation pluridisciplinaire (RCP) ; la proposition thérapeutique est ensuite remise au patient lors du dispositif d’annonce dans le programme personnalisé de soins (PPS), le patient garde le choix ; les traitements se font dans un établissement autorisé ; l’essai clinique est proposé quand il existe ; articulation avec le médecin traitant et soins de support (assistante sociale, psychologue).",
    INCA, saisie=ordre("Bilan diagnostique et d’extension", "Discussion en RCP", "Consultation d’annonce et remise du PPS", "Traitement en établissement autorisé")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("canc-t3-ign1", "295-02", "sante-publique", "Annonce : souhait de ne pas savoir", "unique", 2,
    "Patient souhaitant ne pas connaître son diagnostic de cancer : conduite ?",
    ["Respecter sa volonté"],
    ["Annonce", "Information"],
    "Conduite",
    "Annonce : le patient doit être informé, sauf s’il souhaite être tenu dans l’ignorance (sauf risque de transmission à des tiers) ; annoncer d’abord à la famille sans l’accord du patient est contraire au secret médical ; dispositif d’annonce avec temps médical, temps soignant, remise de documents écrits et du PPS.",
    INCA, saisie=unique("+Respecter sa volonté", "Informer la famille à sa place", "L’informer malgré son refus", "Refuser de le prendre en charge")))
C(Carte("canc-t3-neu1", "295-06", "medicaments", "Douleur neuropathique cancéreuse", "unique", 2,
    "Douleur neuropathique d’origine cancéreuse : traitement à associer à la morphine ?",
    ["Antidépresseur tricyclique"],
    ["Douleur", "Nerf"],
    "Association",
    "Évaluation de la douleur en cancérologie : échelle d’auto-évaluation, mécanisme (nociceptif, neuropathique, mixte) ; morphine par titration orale, prévention des nausées les premiers jours et de la constipation ; douleur neuropathique : ajout d’un antidépresseur tricyclique ou d’un gabapentinoïde ; réévaluation régulière.",
    AFSOS, saisie=unique("+Antidépresseur tricyclique", "AINS au long cours à dose maximale", "Paracétamol à forte dose", "Benzodiazépine")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-295-01", "295-10", "prises-en-charge", "Parcours de soins en cancérologie", "unique", 4,
    "Quel document le patient reçoit-il après la réunion de concertation ?",
    ["Programme personnalisé de soins"],
    ["PPS", "Dates et traitements"],
    "Prise en charge",
    "Le PPS résume traitements, calendrier et contacts.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Programme personnalisé de soins", "Feuille de soins", "Certificat de décès", "Protocole de recherche")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-295-02", "295-02", "prises-en-charge", "Annonce d’un cancer", "unique", 7,
    "Protocole SPIKES : que faire avant d’annoncer ?",
    ["Demander ce que le malade sait"],
    ["Perception du patient", "Puis invitation"],
    "Prise en charge",
    "Setting, perception, invitation, connaissance, émotions, stratégie.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Demander ce que le malade sait", "Donner le pronostic", "Signer l’ordonnance", "Appeler la famille")))
C(Carte("v70-295-03", "295-02", "prises-en-charge", "Annonce d’un cancer", "unique", 7,
    "Après l’annonce, le malade se tait et pleure : quelle attitude ?",
    ["Respecter le silence"],
    ["Empathie", "Laisser venir les questions"],
    "Prise en charge",
    "Nommer l’émotion aide le dialogue à reprendre.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Respecter le silence", "Parler du traitement", "Quitter la pièce", "Rassurer à tout prix")))
C(Carte("v70-295-04", "295-03", "prises-en-charge", "Programme personnalisé de soins", "unique", 6,
    "Programme personnalisé de soins : quelle réunion doit le précéder ?",
    ["RCP"],
    ["Au moins trois disciplines", "Avis tracé"],
    "Prise en charge",
    "Il est modifiable si le traitement change.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+RCP", "CODIR", "Staff infirmier", "CME")))
C(Carte("v70-295-05", "295-04", "scores", "Évaluation du malade", "unique", 7,
    "Quelle grille repère la fragilité du malade âgé avant chimiothérapie ?",
    ["G8"],
    ["≤ 14 sur 17", "Avis gériatrique"],
    "Évaluation",
    "Elle interroge appétit, poids, mobilité, médicaments.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+G8", "Glasgow", "Apgar", "Norton")))
C(Carte("v70-295-06", "295-04", "scores", "Évaluation du malade", "unique", 7,
    "Indice de Karnofsky à 100 % : que signifie-t-il ?",
    ["Activité normale"],
    ["Échelle de 0 à 100", "Équivalent OMS 0"],
    "Évaluation",
    "Sous 50 %, une aide importante est nécessaire.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Activité normale", "Fauteuil roulant", "Malade alité", "Toilette aidée")))
C(Carte("v70-295-07", "295-06", "medicaments", "Douleur cancéreuse", "unique", 6,
    "Douleur de fond stable, accès de 30 minutes : quel opioïde transmuqueux ?",
    ["Fentanyl"],
    ["Équivalent ≥ 60 mg de morphine", "Effet en 10 minutes"],
    "Traitement",
    "Titrer à partir de la dose la plus faible.",
    ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org"), saisie=unique("+Fentanyl", "Codéine", "Buprénorphine", "Tramadol")))
C(Carte("v70-295-08", "295-06", "medicaments", "Douleur cancéreuse", "unique", 7,
    "Métastase osseuse unique douloureuse : quel traitement local antalgique ?",
    ["Radiothérapie"],
    ["Une séance de 8 Gy possible", "Effet en 2 à 4 semaines"],
    "Repère",
    "Cimentoplastie si fracture vertébrale instable.",
    ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org"), saisie=unique("+Radiothérapie", "Électroconvulsion", "Cryolipolyse", "Dialyse")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-295-09", "295-09", "methodologie", "Soins de support", "unique", 7,
    "Gourou proposant des jus contre le cancer : quel organisme alerter ?",
    ["Miviludes"],
    ["Dérive sectaire", "Perte de chance"],
    "Acteur",
    "Un signalement au procureur est aussi possible.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel, item 295", "https://www.e-cancer.fr"), saisie=unique("+Miviludes", "Agence du médicament", "Institut national du cancer", "Conseil constitutionnel")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-295-10", "295-08", "medicaments", "Soins de support", "unique", 7,
    "Vomissements anticipés de la chimiothérapie : quel traitement ?",
    ["Lorazépam"],
    ["Réflexe conditionné", "Veille et matin de la cure"],
    "Repère",
    "Hypnose et relaxation sont utiles aussi.",
    ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org"), saisie=unique("+Lorazépam", "Dompéridone", "Aprépitant", "Métoclopramide")))
C(Carte("v70-295-11", "295-10", "sante-publique", "Parcours de soins en cancérologie", "unique", 7,
    "Après la fin des traitements en oncologie : quel document organise la suite ?",
    ["Programme personnalisé de l’après-cancer"],
    ["Surveillance partagée", "Médecin traitant"],
    "Santé publique",
    "Il est remis dans les 3 à 6 mois suivant la fin des traitements.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Programme personnalisé de l’après-cancer", "Certificat de guérison définitive", "Protocole national de recherche", "Programme personnalisé de soins")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-295-12", "295-01", "sante-publique", "Cancérologie", "unique", 7,
    "RCP : combien de spécialités différentes au minimum ?",
    ["3"],
    ["Avis tracé au dossier", "Proposition thérapeutique"],
    "Nombre",
    "Fiche transmise au médecin traitant.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+3", "1", "5", "10")))
C(Carte("v70-295-13", "295-01", "sante-publique", "Cancérologie", "unique", 7,
    "Plan cancer : quelle étape suit la consultation d’annonce médicale ?",
    ["Temps soignant"],
    ["Infirmier d’annonce", "Reformulation, besoins"],
    "Santé publique",
    "Puis soins de support et ville.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Temps soignant", "Consultation de deuil", "Expertise", "Visite du domicile")))
C(Carte("v70-295-14", "295-01", "sante-publique", "Cancérologie", "unique", 7,
    "Statut OMS 0 à 4 : que mesure-t-il ?",
    ["État général"],
    ["Performance status", "Conditionne la chimiothérapie"],
    "Santé publique",
    "0 : activité normale.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+État général", "Stade tumoral", "Agressivité cellulaire", "Douleur")))
C(Carte("v70-295-15", "295-03", "sante-publique", "Programme de soins", "unique", 7,
    "Après le traitement : quel document succède au programme personnalisé de soins ?",
    ["PPAC"],
    ["Suivi et vie après", "Médecin traitant associé"],
    "Santé publique",
    "Programme personnalisé de l’après-cancer.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+PPAC", "PPS bis", "Carnet rose", "Dossier MDPH")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-295-16", "295-08", "medicaments", "Soins de support", "unique", 7,
    "Neutropénie fébrile attendue ≥ 20 % : quelle prévention ?",
    ["G-CSF"],
    ["Dès le premier cycle", "Douleurs osseuses"],
    "Traitement",
    "Débuté 24 h après.",
    ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org"), saisie=unique("+G-CSF", "EPO", "Corticoïdes", "Thrombopoïétine")))
C(Carte("v70-295-17", "295-08", "medicaments", "Soins de support", "unique", 7,
    "Cisplatine : quelle association antiémétique ?",
    ["Sétron, corticoïde, anti-NK1"],
    ["Hautement émétisant", "Olanzapine en plus"],
    "Traitement",
    "Aprépitant.",
    ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org"), saisie=unique("+Sétron, corticoïde, anti-NK1", "Métoclopramide seul", "Domperidone seule", "Paracétamol")))
C(Carte("v70-295-18", "295-09", "medicaments", "Médecines alternatives", "unique", 7,
    "Quel jus de fruit perturbe plusieurs thérapies ciblées orales ?",
    ["Pamplemousse"],
    ["Inhibe le CYP3A4", "Surdosage"],
    "Traitement",
    "Millepertuis : effet inverse.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel, item 295", "https://www.e-cancer.fr"), saisie=unique("+Pamplemousse", "Pomme", "Raisin", "Carotte")))
C(Carte("v70-295-19", "295-10", "sante-publique", "Parcours de soins", "unique", 7,
    "Dispositif d’annonce du cancer : combien de temps le compose ?",
    ["4"],
    ["Médical, soignant, support, ville", "Plan cancer"],
    "Nombre",
    "PPS remis au patient.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+4", "1", "2", "9")))
C(Carte("v71-295-01", "295-03", "prises-en-charge", "Décision avant le programme", "unique", 4,
    "Décision thérapeutique collégiale en cancérologie : quel temps d’échange ?",
    ["RCP"],
    ["Trois spécialités au moins", "Fiche tracée"],
    "Réunion",
    "Elle réunit au moins trois spécialités différentes. Le programme de soins est ensuite expliqué au patient.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+RCP", "CLIN", "Staff de garde", "Conseil de l’Ordre")))
C(Carte("v71-295-02", "295-03", "prises-en-charge", "Fin du traitement", "unique", 5,
    "Fin des traitements d’un cancer : quel plan organise la surveillance ?",
    ["PPAC"],
    ["Après-cancer", "Médecin traitant"],
    "Document",
    "Il décrit le suivi alterné, les séquelles à surveiller et les ressources sociales.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+PPAC", "PPS", "PAI", "PMSI")))
C(Carte("v71-295-03", "295-05", "prises-en-charge", "Dos douloureux et jambes faibles", "unique", 4,
    "Moelle comprimée par une métastase : quel médicament injecter avant même l’IRM ?",
    ["Corticothérapie à forte dose"],
    ["Avant l’avis chirurgical", "Réduit l’œdème"],
    "Médicament",
    "On discute ensuite chirurgie ou radiothérapie en urgence.",
    ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org"), saisie=unique("+Corticothérapie à forte dose", "Anticoagulation à dose curative", "Morphine à dose croissante", "Immunoglobulines polyvalentes intraveineuses")))
C(Carte("v71-295-04", "295-05", "prises-en-charge", "Calcium très élevé", "unique", 4,
    "Hypercalcémie maligne sévère : quelle séquence de perfusions ?",
    ["Hydratation puis bisphosphonate"],
    ["Sérum salé d’abord", "ECG de surveillance"],
    "Séquence",
    "Le second produit agit en deux à quatre jours.",
    ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org"), saisie=unique("+Hydratation puis bisphosphonate", "Furosémide puis restriction hydrique", "Calcitonine puis vitamine D", "Thiazidique puis chimiothérapie")))
C(Carte("v71-295-05", "295-05", "complications", "Remarchera-t-il ?", "unique", 4,
    "Moelle comprimée par un cancer : qu’est-ce qui prédit la reprise de la marche ?",
    ["État neurologique au traitement"],
    ["Un patient encore debout le reste souvent", "D’où l’urgence"],
    "Pronostic",
    "Un déficit complet depuis 48 heures récupère rarement.",
    ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org"), saisie=unique("+État neurologique au traitement", "Type histologique de la tumeur", "Nombre de vertèbres atteintes", "Âge du patient au diagnostic")))
C(Carte("v71-295-06", "295-09", "sante-publique", "Quand la promesse devient emprise", "unique", 2,
    "Dérives sectaires en santé : quel organisme public les surveille ?",
    ["Miviludes"],
    ["Emprise", "Signalement en ligne"],
    "Organisme",
    "Le signalement est possible en ligne par un proche.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel, item 295", "https://www.e-cancer.fr"), saisie=unique("+Miviludes", "Haute Autorité de santé", "Défenseur des droits", "Ordre des médecins")))
C(Carte("v71-295-07", "295-09", "medicaments", "L’agrume interdit", "unique", 1,
    "Statine, ciclosporine, ibrutinib : quel agrume éviter ?",
    ["Pamplemousse"],
    ["Inhibition du CYP3A4", "Surdosage"],
    "Fruit",
    "L’orange amère a un effet voisin.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel, item 295", "https://www.e-cancer.fr"), saisie=unique("+Pamplemousse", "Citron vert", "Clémentine", "Mandarine")))
C(Carte("v71-295-08", "295-01", "sante-publique", "Autour d’une table", "unique", 1,
    "Dossier d’un cancer découvert hier : quelle instance propose le traitement ?",
    ["Réunion de concertation pluridisciplinaire"],
    ["Trois spécialités au moins", "Avis tracé au dossier"],
    "Instance",
    "Son avis est tracé dans le dossier.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Réunion de concertation pluridisciplinaire", "Conseil de l’Ordre", "Commission des usagers", "Comité de protection des personnes")))
C(Carte("v71-295-09", "295-01", "sante-publique", "Une étude ouverte dans le service", "unique", 2,
    "Un protocole de recherche correspond au profil d’un malade : à quel moment lui en parler ?",
    ["Dès qu’un essai adapté existe"],
    ["À tout stade", "Refus sans conséquence sur les soins"],
    "Moment",
    "Il se discute à tout stade de la maladie.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Dès qu’un essai adapté existe", "En fin de vie, faute de mieux", "Après trois échecs", "Seulement à sa demande")))
C(Carte("v71-295-10", "295-01", "sante-publique", "La feuille de route", "unique", 1,
    "Traitement expliqué lors de la consultation d’annonce : que remet-on par écrit au malade ?",
    ["Programme personnalisé de soins"],
    ["Dates, traitements, contacts", "Modifiable en cours de route"],
    "Document",
    "Il indique dates, traitements et contacts utiles.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Programme personnalisé de soins", "Compte rendu opératoire", "Fiche de vœux", "Certificat médical initial")))
C(Carte("v71-295-11", "295-01", "sante-publique", "Le quorum", "unique", 2,
    "Une RCP peut-elle siéger avec deux chirurgiens ? Combien de spécialités exiger ?",
    ["3"],
    ["Présence tracée", "Condition de validité de l’avis"],
    "Nombre",
    "Leur présence est tracée au compte rendu.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+3", "1", "2", "8")))
C(Carte("v71-295-12", "295-01", "scores", "Une note avant de traiter", "unique", 1,
    "Avant une chimiothérapie, l’oncologue cote de 0 à 4 : quel aspect du patient ?",
    ["État général"],
    ["Autonomie et temps alité", "0 : activité normale"],
    "Aspect mesuré",
    "Un score à 0 traduit une activité normale.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+État général", "Douleur", "Extension de la tumeur", "Risque d’infection")))
C(Carte("v71-295-13", "295-02", "sante-publique", "La fille au téléphone", "unique", 1,
    "« Dites-le-moi à moi, pas à lui », biopsie positive du père : par qui commencer ?",
    ["Informer d’abord le patient"],
    ["Secret médical", "Personne de confiance ensuite, avec son accord"],
    "Conduite",
    "La famille est informée ensuite, avec son accord.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Informer d’abord le patient", "Prévenir la fille en secret", "Écrire au médecin traitant seul", "Attendre l’avis du conjoint")))
C(Carte("v71-295-14", "295-02", "sante-publique", "Commencer par écouter", "unique", 2,
    "Entretien d’annonce, protocole en six étapes : quelle question précède l’information ?",
    ["Demander ce que le malade sait"],
    ["Étape « perception »", "Puis ce qu’il souhaite entendre"],
    "Étape",
    "C’est l’étape de la perception, avant l’information.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Demander ce que le malade sait", "Demander sa mutuelle", "Donner les chiffres de survie", "Proposer un second avis")))
C(Carte("v71-295-15", "295-02", "sante-publique", "Les larmes avant les mots", "unique", 1,
    "Diagnostic lourd énoncé, le patient baisse les yeux : que faire dans la minute ?",
    ["Respecter le silence"],
    ["Présence, écoute", "Reprendre l’information plus tard"],
    "Attitude",
    "Trop d’informations ne seraient pas retenues.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Respecter le silence", "Détailler le protocole", "Quitter la pièce", "Changer de sujet")))
C(Carte("v71-295-16", "295-02", "sante-publique", "Je préfère ne pas savoir", "unique", 2,
    "Malade qui refuse d’entendre les résultats de sa biopsie, sans risque pour autrui : que faire ?",
    ["Respecter sa volonté"],
    ["Exception : risque de transmission", "Refus noté au dossier"],
    "Conduite",
    "L’exception est un risque de transmission à autrui.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Respecter sa volonté", "Annoncer quand même", "Envoyer le résultat par courrier", "Prévenir son employeur")))
C(Carte("v71-295-17", "295-04", "scores", "Changer de cap", "unique", 2,
    "Performance status OMS : dès quel niveau préfère-t-on en général les soins de support ?",
    ["3"],
    ["Plus de la moitié du jour au lit", "Bénéfice douteux des cytotoxiques"],
    "Niveau",
    "Quelques tumeurs très chimiosensibles font exception.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+3", "0", "1", "2")))
C(Carte("v71-295-18", "295-04", "scores", "D’une échelle à l’autre", "unique", 3,
    "Karnofsky entre 80 et 90 % : à quel score OMS cela correspond-il ?",
    ["1"],
    ["Travail léger possible", "Quelques symptômes"],
    "Équivalence",
    "Le patient reste ambulatoire et peu gêné.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+1", "2", "3", "4")))
C(Carte("v71-295-19", "295-04", "prises-en-charge", "Alité du matin au soir", "unique", 2,
    "Tumeur solide avancée, malade grabataire : que dire en général des cytotoxiques ?",
    ["Chimiothérapie contre-indiquée"],
    ["Toxicité supérieure au bénéfice", "Soins de support"],
    "Décision",
    "Le risque de toxicité dépasse alors le bénéfice attendu.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Chimiothérapie contre-indiquée", "Chimiothérapie intensive d’emblée", "Chimiothérapie orale à pleine dose", "Chimiothérapie associée à une greffe")))
C(Carte("v71-295-20", "295-04", "scores", "Quatorze ou moins", "unique", 2,
    "Malade âgé atteint de cancer, score à 14 ou moins : quel outil a-t-on utilisé ?",
    ["G8"],
    ["Appétit, poids, mobilité", "Consultation gériatrique ensuite"],
    "Outil",
    "Un résultat bas mène à l’évaluation gériatrique approfondie.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+G8", "MMSE", "GIR", "NPI")))
C(Carte("v71-295-21", "295-04", "scores", "Zéro sur l’échelle", "unique", 1,
    "OMS coté à 0 : que fait le malade de ses journées ?",
    ["Activité normale"],
    ["Aucune restriction", "Karnofsky à 100 %"],
    "Cotation",
    "Il vit comme avant la maladie.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Activité normale", "Repos au lit permanent", "Toilette avec aide", "Fauteuil la moitié du temps")))
C(Carte("v71-295-22", "295-10", "sante-publique", "Un parcours en étapes", "unique", 2,
    "Médical, soignant, soins de support, lien avec la ville : combien d’étapes ?",
    ["4 temps"],
    ["Médical, soignant, soins de support, ville", "Plan cancer"],
    "Nombre",
    "Le lien avec la médecine de ville en fait partie.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+4 temps", "2 temps", "6 temps", "10 temps")))
C(Carte("v71-295-23", "295-08", "prises-en-charge", "Ça brûle autour de l’aiguille", "unique", 1,
    "Doxorubicine, douleur et rougeur au point de ponction : quel geste dans la seconde ?",
    ["Arrêter la perfusion"],
    ["Laisser l’aiguille pour aspirer", "Dexrazoxane"],
    "Geste",
    "On laisse l’aiguille en place pour aspirer.",
    ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org"), saisie=unique("+Arrêter la perfusion", "Accélérer le débit", "Rincer la voie au glucosé", "Masser la zone")))
C(Carte("v71-295-24", "295-08", "medicaments", "Nauséeuse avant même d’entrer", "unique", 3,
    "Patiente qui vomit dès le parking de l’hôpital : quelle molécule la veille ?",
    ["Lorazépam"],
    ["Conditionnement", "Bien couvrir la première cure"],
    "Molécule",
    "La meilleure prévention est de réussir la première cure.",
    ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org"), saisie=unique("+Lorazépam", "Dompéridone seule", "Oméprazole", "Lactulose")))
C(Carte("v71-295-25", "295-08", "medicaments", "Trois verrous contre les nausées", "unique", 2,
    "Protocole hautement émétisant : quelles trois classes associer dès J1 ?",
    ["Sétron, corticoïde, anti-NK1"],
    ["Olanzapine possible en plus", "Phase retardée jusqu’à J5"],
    "Association",
    "L’olanzapine peut s’y ajouter.",
    ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org"), saisie=unique("+Sétron, corticoïde, anti-NK1", "Dompéridone, fer, laxatif", "Morphinique, statine, sétron", "Antihistaminique, antibiotique, fibrate")))
C(Carte("v71-295-26", "295-06", "medicaments", "Un sixième à un dixième", "unique", 2,
    "Sous 120 mg de morphine LP par jour : quelle dose de secours en cas d’accès ?",
    ["10 à 20 mg"],
    ["Un dixième à un sixième du total", "Libération immédiate"],
    "Dose",
    "Plus de quatre interdoses par jour font augmenter le traitement de fond.",
    ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org"), saisie=unique("+10 à 20 mg", "1 à 2 mg", "60 à 80 mg", "120 mg")))
C(Carte("v71-295-27", "295-06", "scores", "Une réglette suffit", "unique", 1,
    "Cancéreux qui parle et comprend : comment mesurer l’intensité de sa douleur ?",
    ["Échelle visuelle analogique"],
    ["Autoévaluation", "De 0 à 10"],
    "Outil",
    "On la refait une heure après une prise orale de morphine.",
    ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org"), saisie=unique("+Échelle visuelle analogique", "Échelle Algoplus", "Échelle DOLOPLUS", "Score de Glasgow")))
C(Carte("v71-295-28", "295-06", "medicaments", "Brûlures et décharges", "unique", 2,
    "Tumeur du plexus brachial, brûlures sous morphine : quelle classe ajouter ?",
    ["Antidépresseur tricyclique"],
    ["Amitriptyline le soir", "DN4 ≥ 4"],
    "Classe",
    "Un gabapentinoïde est l’autre option.",
    ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org"), saisie=unique("+Antidépresseur tricyclique", "Antispasmodique", "Antihistaminique", "Benzodiazépine")))
C(Carte("v71-295-29", "295-06", "medicaments", "Un pic qui va plus vite que la morphine", "unique", 2,
    "Accès brefs malgré un fond bien contrôlé : quel opioïde par la joue ?",
    ["Fentanyl"],
    ["Action en 10 à 15 minutes", "Fond ≥ 60 mg de morphine"],
    "Opioïde",
    "La dose efficace est trouvée par titration, sans lien avec le fond.",
    ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org"), saisie=unique("+Fentanyl", "Codéine", "Tramadol", "Nalbuphine")))
C(Carte("v71-295-30", "295-06", "medicaments", "Dix minutes sous l’appareil", "unique", 1,
    "Métastase isolée du fémur, douleur tenace : quel traitement local soulage ?",
    ["Radiothérapie"],
    ["8 Gy en une séance", "Effet en deux à trois semaines"],
    "Traitement local",
    "Une chirurgie préventive se discute si la fracture menace.",
    ("AFSOS · Référentiels interrégionaux en soins oncologiques de support", "https://www.afsos.org"), saisie=unique("+Radiothérapie", "Électrostimulation", "Ultrasons", "Cryothérapie cutanée")))
C(Carte("v71-295-31", "295-03", "sante-publique", "Qui appeler ?", "unique", 2,
    "Programme personnalisé de soins : quelles coordonnées doit-il contenir ?",
    ["Celles de l’équipe référente"],
    ["Numéro de téléphone", "Infirmière de coordination"],
    "Contenu",
    "Le patient sait ainsi qui joindre en cas d’effet indésirable.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Celles de l’équipe référente", "Celles du laboratoire pharmaceutique", "Celles des autres patients", "Celles du rapporteur de la thèse")))
C(Carte("v71-295-32", "295-03", "sante-publique", "Le travail, la maison", "unique", 2,
    "PPS : quelle dimension non médicale doit-il aborder ?",
    ["Le volet social"],
    ["Emploi", "Aides à domicile"],
    "Dimension",
    "Une assistante sociale peut être sollicitée dès l’annonce.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Le volet social", "Le volet judiciaire", "Le volet scolaire", "Le volet sportif de haut niveau")))
C(Carte("v71-295-33", "295-03", "sante-publique", "Le fil avec la ville", "unique", 2,
    "À quel soignant de ville le PPS est-il transmis ?",
    ["Au médecin traitant"],
    ["Coordination", "Courrier"],
    "Destinataire",
    "Il assure le relais entre les cures.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Au médecin traitant", "Au médecin du travail", "Au médecin conseil", "Au médecin légiste")))
C(Carte("v71-295-34", "295-03", "sante-publique", "Au début du parcours", "unique", 2,
    "Programme personnalisé de soins : quand est-il remis au patient ?",
    ["Lors du dispositif d’annonce"],
    ["Consultation dédiée", "Infirmière"],
    "Moment",
    "Il est ensuite réévalué et suivi du programme de l’après-cancer.",
    ("INCa · Dispositif d’annonce, programme personnalisé de soins et soins de support (Plans cancer, instruction DGOS 2017)", "https://www.e-cancer.fr"), saisie=unique("+Lors du dispositif d’annonce", "Lors de la rémission complète", "Lors du congé de la caisse", "Lors du dépistage organisé")))
