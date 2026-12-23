"""Item 99 · Migraine, névralgie du trijumeau et algies de la face."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

ICHD = ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202")
SFEMC = ("SFEMC · Recommandations migraine de l’adulte (2021)", "https://doi.org/10.1016/j.neurol.2021.07.006")
EAN = ("EAN · Recommandations névralgie du trijumeau (2019)", "https://doi.org/10.1111/ene.13950")
CEN = ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr")
ORL = ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org")
HAS = ("HAS · Site officiel", "https://www.has-sante.fr")

LOT = Lot(items=[99], theme={99: "neuro"}, icone={99: "brain"}, etiquette={99: "Migraine et algies faciales"})
C = LOT.cartes.append

C(Carte("mig-epid", "99-01", "sante-publique", "Épidémiologie des céphalées", "match", 2,
    "Associe chaque céphalée à son profil épidémiologique.",
    ["Migraine : femme ; AVF : homme jeune ; NT : après 50 ans"],
    ["Migraine : 15 % des adultes", "Sex-ratio inversé dans l’AVF"],
    "Sexe et âge",
    "Migraine : environ 15 % des adultes, 3 femmes pour 1 homme, début avant 40 ans. Céphalée de tension : la plus fréquente des céphalées primaires. Algie vasculaire de la face : rare (environ 1/1 000), prédominance masculine, début vers 20 à 40 ans. Névralgie du trijumeau : femme de plus de 50 ans.",
    CEN, saisie=appariement(("Migraine", "Femme jeune, 15 % des adultes"), ("Algie vasculaire de la face", "Homme jeune, environ 1/1 000"),
                            ("Névralgie du trijumeau classique", "Femme de plus de 50 ans"), ("Céphalée de tension", "Céphalée primaire la plus fréquente"))))
C(Carte("mig-physio", "99-02", "mecanismes", "Physiopathologie de la migraine", "multi", 3,
    "Mécanismes impliqués dans la migraine ?",
    ["Système trigémino-vasculaire, CGRP, dépression corticale envahissante"],
    ["Cortex", "Cible des anticorps monoclonaux"],
    "Neuropeptide",
    "La migraine est une maladie neurologique primaire : activation du système trigémino-vasculaire avec libération de neuropeptides (CGRP) et inflammation neurogène des méninges, sensibilisation centrale, rôle de l’hypothalamus (prodromes). L’aura correspond à la dépression corticale envahissante, onde lente qui progresse d’arrière en avant. Ce n’est ni une maladie vasculaire primitive ni une maladie psychogène.",
    CEN, saisie=multiple("+Activation du système trigémino-vasculaire", "+Libération de CGRP", "+Dépression corticale envahissante pendant l’aura",
                         "Ischémie cérébrale primitive", "Hypertension intracrânienne")))
C(Carte("mig-primaire", "99-03", "prises-en-charge", "Diagnostic d’une céphalée primaire", "truefalse", 2,
    "Diagnostic d’une céphalée primaire : vrai ou faux ?",
    ["Diagnostic clinique, examen normal, pas d’imagerie si typique"],
    ["Critères ICHD-3", "Chercher les signes d’alarme"],
    "Clinique",
    "Le diagnostic d’une céphalée primaire est clinique : interrogatoire selon les critères ICHD-3 et examen neurologique normal. Aucune imagerie si le tableau est typique. Une céphalée récente, brutale, progressive, avec fièvre, signe focal, après 50 ans ou chez un immunodéprimé fait chercher une cause secondaire.",
    ICHD, saisie=vrai_faux("V Le diagnostic repose sur l’interrogatoire | Le diagnostic repose sur l’imagerie", "V L’examen neurologique est normal | L’examen neurologique montre un déficit focal", "F Une IRM est nécessaire devant une migraine typique | Une IRM n’est pas nécessaire devant une migraine typique",
                           "V Une première céphalée après 50 ans impose un bilan | Une première céphalée après 50 ans est banale", "F Un fond d’œil normal confirme une migraine | Un fond d’œil normal ne confirme pas une migraine")))
C(Carte("mig-alarme", "99-03", "signes", "Drapeaux rouges", "multi", 1,
    "Signes d’alarme devant une céphalée ?",
    ["Brutale, progressive, fièvre, signe focal, après 50 ans"],
    ["Mode d’installation", "Changement de caractère"],
    "Changement",
    "Signes d’alarme : début brutal (coup de tonnerre), aggravation progressive, fièvre ou syndrome méningé, signe neurologique focal, début après 50 ans, immunodépression ou cancer, céphalée positionnelle, changement récent des caractères d’une céphalée connue. Ils imposent une imagerie et un bilan.",
    ICHD, saisie=multiple("+Début en coup de tonnerre", "+Aggravation progressive sur plusieurs semaines", "+Fièvre avec raideur méningée", "+Début après 50 ans",
                          "Crise identique aux précédentes", "Nausées pendant la crise")))
C(Carte("mig-ssaura", "99-04", "signes", "Critères de la migraine sans aura", "multi", 1,
    "Caractères de la céphalée migraineuse (ICHD-3) ?",
    ["Unilatérale, pulsatile, modérée à sévère, aggravée par l’effort"],
    ["Au moins 2 des 4", "Crises de 4 à 72 heures"],
    "Aggravation à l’effort",
    "Migraine sans aura : au moins 5 crises de 4 à 72 heures (non traitées), avec au moins 2 caractères parmi : unilatérale, pulsatile, intensité modérée à sévère, aggravée par l’activité physique de routine ; et au moins 1 signe parmi : nausées ou vomissements, photophobie et phonophobie. Examen normal entre les crises.",
    ICHD, saisie=multiple("+Unilatérale", "+Pulsatile", "+Aggravée par l’activité physique", "+Intensité modérée à sévère",
                          "En étau bilatérale", "Durée de quelques secondes"),
    precisions=[P("Nombre minimal de crises pour poser une migraine sans aura ?", ["5", "cinq", "5 crises"])]))
C(Carte("mig-duree", "99-04", "seuils", "Durée d’une crise", "interval", 1,
    "Durée d’une crise de migraine sans traitement ?",
    ["4 à 72 heures"],
    ["Plus courte chez l’enfant", "Signes associés digestifs et sensoriels"],
    "Sans traitement",
    "Une crise de migraine dure 4 à 72 heures sans traitement (2 à 72 heures chez l’enfant). Signes associés : nausées ou vomissements, photophobie et phonophobie. Au-delà de 72 heures : état de mal migraineux.",
    ICHD, saisie=intervalle("Durée", 4, 72, 1, 120, 1, "heures")))
C(Carte("mig-aura", "99-04", "signes", "Aura migraineuse", "multi", 2,
    "Caractères d’une aura migraineuse typique ?",
    ["Progressive, 5 à 60 minutes, visuelle, positive puis négative"],
    ["Scotome scintillant", "Marche migraineuse"],
    "Marche",
    "Aura typique : symptômes visuels (scotome scintillant, phosphènes), sensitifs (paresthésies chéiro-orales) ou du langage, entièrement réversibles. Installation progressive sur au moins 5 minutes (marche migraineuse), succession des symptômes, chacun durant 5 à 60 minutes, phénomènes positifs puis négatifs. Une aura brutale, motrice ou une première aura après 50 ans fait craindre un AIT.",
    ICHD, saisie=multiple("+Extension progressive sur plus de 5 minutes", "+Durée de chaque symptôme de 5 à 60 minutes", "+Phénomènes positifs puis négatifs", "+Entièrement réversible",
                          "Installation brutale en quelques secondes", "Déficit moteur isolé")))
C(Carte("mig-aura-ait", "99-04", "maladies", "Aura ou AIT ?", "sort", 2,
    "Range chaque trait : aura migraineuse ou AIT ?",
    ["Aura : progressive, positive ; AIT : brutal, négatif"],
    ["Diagnostic différentiel majeur", "Âge de début"],
    "Mode d’installation",
    "L’aura migraineuse s’installe progressivement (marche), avec des signes positifs (scintillements, fourmillements) qui se succèdent. L’AIT est brutal, avec des signes négatifs (cécité, déficit) d’emblée maximaux. Une première aura après 50 ans doit être explorée comme un AIT.",
    CEN, saisie=tri("Aura migraineuse", "AIT", a=["Scotome scintillant qui s’étend", "Fourmillements qui remontent du bras à la bouche", "Antécédent d’auras identiques"],
                    b=["Cécité monoculaire brutale", "Déficit d’emblée maximal", "Premier épisode à 65 ans"])))
C(Carte("avf-crise", "99-05", "signes", "Algie vasculaire de la face", "multi", 1,
    "Caractères d’une crise d’algie vasculaire de la face ?",
    ["Orbitaire unilatérale, atroce, 15 à 180 minutes, signes dysautonomiques"],
    ["Comportement opposé à la migraine", "Chronobiologie"],
    "Œil et nez",
    "Algie vasculaire de la face : douleur strictement unilatérale, orbitaire ou temporale, très sévère, de 15 à 180 minutes, 1 à 8 crises par jour, souvent nocturnes à heure fixe. Signes dysautonomiques homolatéraux : larmoiement, injection conjonctivale, rhinorrhée, ptosis, myosis. Agitation motrice. Évolution par périodes de quelques semaines (forme épisodique). L’alcool déclenche les crises en période.",
    ICHD, saisie=multiple("+Durée de 15 à 180 minutes", "+Larmoiement et rhinorrhée homolatéraux", "+Agitation pendant la crise", "+Crises nocturnes à heure fixe",
                          "Douleur bilatérale en étau", "Le patient reste allongé immobile dans le noir")))
C(Carte("avf-ttt", "99-05", "medicaments", "Traitement de l’algie vasculaire", "match", 2,
    "Associe chaque traitement de l’AVF à son usage.",
    ["Crise : oxygène, sumatriptan SC ; fond : vérapamil"],
    ["Oxygène au masque haute concentration", "ECG avant le vérapamil"],
    "Vérapamil",
    "Crise : oxygène pur au masque haute concentration, 12 à 15 L/min pendant 15 minutes, ou sumatriptan 6 mg sous-cutané. Les antalgiques per os sont trop lents. Traitement de fond : vérapamil (surveillance ECG, risque de bloc auriculo-ventriculaire), corticoïdes en traitement de transition. IRM cérébrale lors du diagnostic pour éliminer une cause secondaire.",
    SFEMC, saisie=appariement(("Oxygène 12 à 15 L/min", "Crise, inhalation 15 minutes"), ("Sumatriptan sous-cutané", "Crise, injection 6 mg"),
                              ("Vérapamil", "Traitement de fond sous ECG"), ("Corticoïdes", "Traitement de transition")),
    precisions=[P("Débit d’oxygène dans la crise d’AVF ?", ["12 à 15 L/min", "15 L/min", "12-15 L/min"])]))
C(Carte("nt-crise", "99-06", "signes", "Névralgie du trijumeau classique", "multi", 1,
    "Caractères de la névralgie du trijumeau classique ?",
    ["Décharges électriques brèves, V2-V3, zone gâchette, examen normal"],
    ["Intervalle libre", "Déclenchement par la mastication"],
    "Déclenchement",
    "Névralgie du trijumeau classique : douleur unilatérale en décharge électrique, de moins d’une seconde à 2 minutes, dans le territoire V2 ou V3, déclenchée par l’effleurement d’une zone gâchette (parole, mastication, rasage, brossage des dents), intervalle libre entre les accès, examen neurologique normal. Elle est due à un conflit vasculo-nerveux.",
    EAN, saisie=multiple("+Douleur en décharge électrique", "+Durée de quelques secondes", "+Zone gâchette cutanée ou muqueuse", "+Examen neurologique normal",
                         "Hypoesthésie de l’hémiface", "Signes dysautonomiques au premier plan")))
C(Carte("nt-secondaire", "99-06", "etiologies", "Névralgie secondaire", "multi", 2,
    "Éléments orientant vers une névralgie du trijumeau secondaire ?",
    ["Sujet jeune, hypoesthésie, réflexe cornéen aboli, fond douloureux"],
    ["IRM indispensable", "SEP, tumeur de l’angle ponto-cérébelleux"],
    "Examen anormal",
    "Névralgie secondaire : sujet jeune, douleur de fond permanente, absence d’intervalle libre, atteinte bilatérale ou de V1, hypoesthésie, abolition du réflexe cornéen, autres nerfs crâniens atteints. Causes : sclérose en plaques, tumeur de l’angle ponto-cérébelleux (méningiome, neurinome), malformation. Une IRM cérébrale est faite devant toute névralgie du trijumeau.",
    EAN, saisie=multiple("+Hypoesthésie dans le territoire douloureux", "+Abolition du réflexe cornéen", "+Début avant 40 ans", "+Fond douloureux permanent",
                         "Zone gâchette", "Intervalle libre entre les accès")))
C(Carte("nt-ttt", "99-06", "medicaments", "Traitement de la névralgie du trijumeau", "single", 1,
    "Traitement de première intention de la névralgie du trijumeau ?",
    ["Carbamazépine"],
    ["Antiépileptique", "Surveiller NFS et natrémie"],
    "Inducteur enzymatique",
    "Première intention : carbamazépine à dose progressive (alternative : oxcarbazépine). Surveillance : NFS, natrémie, bilan hépatique, éruption cutanée (risque de toxidermie grave). En cas d’échec : décompression vasculaire microchirurgicale ou thermocoagulation du ganglion de Gasser. Les antalgiques usuels sont inefficaces.",
    EAN, saisie=unique("+Carbamazépine", "Paracétamol codéiné", "Sumatriptan", "Propranolol", "Oxygène")))
C(Carte("mig-tension", "99-07", "maladies", "Migraine ou céphalée de tension ?", "sort", 1,
    "Range chaque caractère : migraine ou céphalée de tension ?",
    ["Migraine : pulsatile, unilatérale ; tension : étau, bilatérale"],
    ["Souvent associées chez le même patient", "Agenda des céphalées"],
    "Effet de l’effort",
    "Céphalée de tension : bilatérale, en étau ou pression, légère à modérée, non aggravée par l’effort, sans nausées. Migraine : unilatérale, pulsatile, modérée à sévère, aggravée par l’effort, avec nausées, photophobie et phonophobie. Les deux coexistent souvent chez un même patient : l’agenda des céphalées aide à les distinguer pour traiter chacune.",
    ICHD, saisie=tri("Migraine", "Céphalée de tension", a=["Pulsatile", "Aggravée par la montée des escaliers", "Nausées et photophobie"],
                     b=["En étau", "Bilatérale", "Activité possible pendant la céphalée"])))
C(Carte("face-causes", "99-08", "etiologies", "Causes de douleur faciale", "match", 2,
    "Associe chaque douleur faciale à son indice clinique.",
    ["Zona, glaucome, Horton, dissection, ATM"],
    ["Toujours éliminer une urgence", "Examen de la face et des yeux"],
    "Indice clinique",
    "Principales causes de douleur faciale : dentaires, sinusiennes, ORL, dysfonction de l’articulation temporo-mandibulaire, oculaires (glaucome aigu par fermeture de l’angle), artérite temporale (claudication de la mâchoire), zona ophtalmique, dissection carotidienne (Claude Bernard-Horner), névralgies, algie vasculaire.",
    CEN, saisie=appariement(("Glaucome aigu", "Œil rouge, mydriase aréactive"), ("Artérite temporale", "Claudication de la mâchoire après 50 ans"),
                            ("Dissection carotidienne", "Claude Bernard-Horner douloureux"), ("Dysfonction temporo-mandibulaire", "Craquement et douleur à la mastication"),
                            ("Zona ophtalmique", "Éruption vésiculeuse du front"))))
C(Carte("face-dent", "99-09", "signes", "Douleurs dentaires", "match", 2,
    "Associe chaque atteinte dentaire à sa douleur.",
    ["Pulpite : chaud et froid ; desmodontite : percussion"],
    ["Douleur pulsatile nocturne", "Sensation de dent longue"],
    "Test au froid ou à la percussion",
    "Pulpite (rage de dents) : douleur pulsatile intense, nocturne, déclenchée par le chaud ou le froid, mal localisée. Desmodontite (parodontite apicale) : douleur bien localisée, à la percussion, sensation de dent longue. Cellulite d’origine dentaire : tuméfaction, fièvre, trismus, urgence.",
    CEN, saisie=appariement(("Pulpite", "Déclenchée par le froid"), ("Desmodontite", "Douleur à la percussion, dent longue"),
                            ("Cellulite dentaire", "Tuméfaction et trismus"))))
C(Carte("face-sinus", "99-09", "signes", "Sinusite maxillaire aiguë", "multi", 2,
    "Arguments pour une sinusite maxillaire aiguë bactérienne ?",
    ["Douleur sous-orbitaire unilatérale, pulsatile, tête penchée, rhinorrhée purulente"],
    ["Durée", "Origine dentaire possible"],
    "Topographie et posture",
    "Sinusite maxillaire aiguë bactérienne : au moins 2 critères majeurs parmi la persistance ou l’augmentation des douleurs sous-orbitaires malgré un traitement symptomatique de 48 heures, le type de douleur (unilatérale, pulsatile, majorée tête penchée en avant, maximale en fin d’après-midi et la nuit), l’augmentation de la rhinorrhée et sa purulence. Une sinusite maxillaire unilatérale fait chercher une cause dentaire.",
    ORL, saisie=multiple("+Douleur sous-orbitaire unilatérale", "+Majorée tête penchée en avant", "+Rhinorrhée devenue purulente", "+Persistance malgré 48 heures de traitement",
                         "Douleur en décharge électrique", "Larmoiement et ptosis homolatéraux")))
C(Carte("face-buccal", "99-09", "maladies", "Douleurs buccales", "truefalse", 2,
    "Douleurs d’origine buccale : vrai ou faux ?",
    ["Aphtes, ulcérations, dysfonction temporo-mandibulaire"],
    ["Ulcération chronique : biopsie", "Terrain alcoolo-tabagique"],
    "Ulcération persistante",
    "Les aphtes sont douloureux et guérissent en 1 à 2 semaines. Une ulcération buccale qui persiste plus de 2 à 3 semaines, surtout chez un fumeur et buveur, doit être biopsiée (carcinome épidermoïde). La dysfonction de l’articulation temporo-mandibulaire donne une douleur prétragienne à la mastication, avec craquements et limitation de l’ouverture.",
    ORL, saisie=vrai_faux("V Un aphte guérit spontanément en 1 à 2 semaines | Un aphte persiste plus de 2 mois", "V Une ulcération de plus de 3 semaines doit être biopsiée | Une ulcération de plus de 3 semaines se surveille sans biopsie",
                          "V La dysfonction temporo-mandibulaire s’aggrave à la mastication | La dysfonction temporo-mandibulaire s’améliore à la mastication", "F Une ulcération indolore est bénigne | Une ulcération indolore peut être maligne")))
C(Carte("face-oreille", "99-10", "signes", "Otalgies", "match", 2,
    "Associe chaque otalgie à son signe.",
    ["Otite externe : traction du pavillon ; réflexe : tympan normal"],
    ["Otoscopie systématique", "Cancer ORL chez le fumeur"],
    "Otoscopie",
    "Otite externe : douleur intense majorée par la traction du pavillon et la pression du tragus, conduit inflammatoire. Otite moyenne aiguë : tympan congestif et bombant, fièvre. Otalgie réflexe : otoscopie normale, chercher une cause pharyngo-laryngée (cancer chez le fumeur), dentaire ou temporo-mandibulaire. Zona auriculaire : vésicules de la zone de Ramsay Hunt et paralysie faciale.",
    ORL, saisie=appariement(("Otite externe", "Douleur à la traction du pavillon"), ("Otite moyenne aiguë", "Tympan bombant"),
                            ("Otalgie réflexe", "Otoscopie normale"), ("Zona auriculaire", "Vésicules et paralysie faciale"))))
C(Carte("face-exam", "99-11", "imagerie", "Bilan d’une douleur faciale", "match", 3,
    "Associe chaque suspicion à son examen de première intention.",
    ["Panoramique dentaire, scanner des sinus, IRM, VS-CRP"],
    ["Orientation clinique d’abord", "Pas d’imagerie si sinusite aiguë simple"],
    "Examen orienté",
    "Les examens sont guidés par la clinique : panoramique dentaire (ou cone beam) si cause dentaire, scanner des sinus si sinusite compliquée, chronique ou unilatérale récidivante, IRM cérébrale devant une névralgie du trijumeau ou une algie vasculaire, VS-CRP en urgence après 50 ans (artérite temporale), mesure de la pression oculaire devant un œil rouge douloureux.",
    CEN, saisie=appariement(("Cause dentaire", "Panoramique dentaire"), ("Sinusite chronique", "Scanner des sinus"),
                            ("Névralgie du trijumeau", "IRM cérébrale"), ("Céphalée après 50 ans", "VS et CRP"))))
C(Carte("mig-declench", "99-12", "etiologies", "Facteurs déclenchants", "multi", 1,
    "Facteurs déclenchants classiques d’une crise de migraine ?",
    ["Stress, règles, alcool, sommeil, jeûne"],
    ["Détente après un stress", "Agenda pour les repérer"],
    "Facteurs hormonaux",
    "Facteurs déclenchants : stress et surtout la détente qui suit (migraine du week-end), règles (migraine cataméniale), alcool, manque ou excès de sommeil, jeûne ou repas sauté, stimuli sensoriels (lumière, bruit, odeurs), changements de météo, certains aliments. Ils ne sont pas la cause de la maladie et leur éviction stricte n’est pas toujours possible.",
    SFEMC, saisie=multiple("+Repas sauté", "+Règles", "+Grasse matinée", "+Alcool", "Sport régulier modéré", "Hydratation abondante")))
C(Carte("mig-abus", "99-13", "seuils", "Céphalée par abus médicamenteux", "single", 1,
    "Seuil d’abus pour les triptans dans la céphalée par abus médicamenteux ?",
    ["10 jours par mois"],
    ["Plus de 3 mois", "Antalgiques simples : 15 jours par mois"],
    "Seuil plus bas que les antalgiques simples",
    "Céphalée par abus médicamenteux : céphalée au moins 15 jours par mois chez un patient céphalalgique, avec prise excessive depuis plus de 3 mois : au moins 10 jours par mois pour triptans, opioïdes, ergotés ou associations, au moins 15 jours par mois pour paracétamol, aspirine et AINS. Traitement : sevrage, éducation, traitement de fond.",
    ICHD, saisie=unique("+10 jours par mois", "5 jours par mois", "15 jours par mois", "20 jours par mois"),
    precisions=[P("Seuil pour paracétamol ou AINS ?", ["15 jours par mois", "15 jours", "15"])]))
C(Carte("mig-abus-ttt", "99-13", "prises-en-charge", "Sevrage de l’abus médicamenteux", "truefalse", 2,
    "Céphalée par abus médicamenteux : vrai ou faux ?",
    ["Sevrage, traitement de fond, éducation"],
    ["Aggravation transitoire au sevrage", "Opioïdes très pourvoyeurs"],
    "Sevrage",
    "La céphalée par abus médicamenteux complique une céphalée primaire. Le traitement repose sur l’arrêt du médicament en cause (sevrage, en ambulatoire le plus souvent, hospitalier si opioïdes ou échecs), la mise en place d’un traitement de fond et l’éducation. Une aggravation transitoire des céphalées est attendue les premiers jours.",
    SFEMC, saisie=vrai_faux("V Elle survient sur une céphalée primaire préexistante | Elle survient chez un sujet sans céphalée antérieure", "V Le sevrage aggrave transitoirement les céphalées | Le sevrage soulage immédiatement les céphalées",
                            "F On augmente le traitement de crise pour la soulager | On arrête le médicament en cause", "V Un traitement de fond est débuté | Un traitement de fond n’est pas débuté")))
C(Carte("mig-crise", "99-14", "medicaments", "Traitement de crise", "multi", 1,
    "Traitements de crise recommandés dans la migraine ?",
    ["AINS ou aspirine, triptan"],
    ["Prise précoce", "Opioïdes à éviter"],
    "Triptan",
    "Traitement de crise : AINS (ibuprofène, kétoprofène) ou aspirine en première intention pour les crises légères à modérées, triptan si sévère ou échec. Associer un antiémétique (métoclopramide) si nausées. Éviter opioïdes et associations codéinées (abus médicamenteux, efficacité médiocre).",
    SFEMC, saisie=multiple("+Ibuprofène", "+Aspirine", "+Sumatriptan", "Tramadol", "Propranolol", "Paracétamol-codéine")))
C(Carte("mig-triptan", "99-15", "medicaments", "Règles de prise des triptans", "truefalse", 2,
    "Règles de prise d’un triptan : vrai ou faux ?",
    ["Tôt dans la céphalée, pas pendant l’aura, 2 prises par jour"],
    ["Contre-indications vasculaires", "Échec : changer de triptan"],
    "Au début de la céphalée",
    "Le triptan se prend dès le début de la céphalée, quand elle est encore légère, et non pendant l’aura. Une 2e prise est possible en cas de récidive après au moins 2 heures, au maximum 2 prises par 24 heures. On juge l’efficacité sur 3 crises avant de changer de molécule. Contre-indications : coronaropathie, AVC, artériopathie, HTA non contrôlée.",
    SFEMC, saisie=vrai_faux("V Il se prend dès le début de la céphalée | Il se prend une fois la céphalée installée depuis plusieurs heures", "F Il se prend dès le début de l’aura | Il se prend au début de la céphalée, pas de l’aura", "V Il est contre-indiqué après un infarctus | Il est sans risque après un infarctus",
                            "V On juge l’efficacité sur 3 crises | On juge l’efficacité dès la première crise", "F Une 2e prise est utile si la 1re est inefficace | Une 2e prise est inutile si la 1re est inefficace")))
C(Carte("mig-fond", "99-15", "medicaments", "Traitement de fond", "multi", 2,
    "Traitements de fond de première intention de la migraine ?",
    ["Propranolol, métoprolol, amitriptyline, topiramate, candésartan"],
    ["Indiqué si crises fréquentes ou invalidantes", "Anti-CGRP en cas d’échec"],
    "Bêtabloquant",
    "Traitement de fond si crises fréquentes (au moins 4 jours par mois) ou invalidantes, ou abus de traitements de crise. Première intention : bêtabloquants (propranolol, métoprolol), amitriptyline, topiramate, candésartan. Évaluation après 3 mois sur un agenda. Anticorps anti-CGRP après échec d’au moins 2 traitements de fond. Le valproate est contre-indiqué chez la femme en âge de procréer.",
    SFEMC, saisie=multiple("+Propranolol", "+Amitriptyline", "+Topiramate", "Sumatriptan", "Valproate chez une femme de 25 ans", "Tramadol")))
C(Carte("mig-ordre-ttt", "99-14", "prises-en-charge", "Stratégie thérapeutique", "order", 3,
    "Ordonne la stratégie devant une migraine.",
    ["Diagnostic, agenda, traitement de crise, fond si besoin"],
    ["Évaluer sur 3 crises", "Fond jugé à 3 mois"],
    "Agenda",
    "Principes généraux : poser le diagnostic et expliquer la maladie, tenir un agenda des crises et des prises, optimiser le traitement de crise (évalué sur 3 crises), proposer un traitement de fond si les crises sont fréquentes ou invalidantes, évalué après 3 mois. Le but n’est pas la guérison mais le contrôle des crises.",
    SFEMC, saisie=ordre("Poser le diagnostic et expliquer", "Tenir un agenda des crises", "Optimiser le traitement de crise", "Traitement de fond si crises fréquentes")))
C(Carte("mig-conseil", "99-16", "prises-en-charge", "Conseils au migraineux", "multi", 1,
    "Conseils à donner à une migraineuse avec aura ?",
    ["Agenda, régularité, pas d’œstroprogestatif, limiter les prises"],
    ["Risque d’AVC avec l’éthinylestradiol", "Tabac à arrêter"],
    "Contraception",
    "Conseils : tenir un agenda, régularité du sommeil et des repas, activité physique, gestion du stress (relaxation, thérapies comportementales), limiter les traitements de crise pour éviter l’abus. En cas d’aura, les œstroprogestatifs sont contre-indiqués (risque d’AVC ischémique) : proposer une contraception progestative ou un DIU, et arrêter le tabac.",
    SFEMC, saisie=multiple("+Tenir un agenda des crises", "+Horaires de sommeil réguliers", "+Éviter les œstroprogestatifs", "+Limiter les prises de traitement de crise",
                           "Rester au repos strict entre les crises", "Prendre un triptan chaque matin en prévention")))
C(Carte("face-video", "99-17", "maladies", "Reconnaître la céphalée à l’interrogatoire", "match", 2,
    "Associe chaque plainte du patient à son diagnostic.",
    ["Migraine, algie vasculaire, névralgie du trijumeau"],
    ["Comportement pendant la crise", "Durée de la douleur"],
    "Durée et comportement",
    "À l’interrogatoire : la migraine fait rester allongé au calme et dans le noir pendant des heures ; l’algie vasculaire fait déambuler, agité, pendant 15 à 180 minutes avec un œil qui coule ; la névralgie du trijumeau fait se figer au moindre contact pendant quelques secondes.",
    CEN, saisie=appariement(("« Je m’enferme dans le noir toute la journée »", "Migraine"),
                            ("« Je tourne en rond, l’œil coule, une heure »", "Algie vasculaire de la face"),
                            ("« Une décharge quand je me brosse les dents »", "Névralgie du trijumeau"))))

LOT.combos += [("Céphalées primaires", ["mig-ssaura", "mig-aura", "avf-crise", "nt-crise", "mig-tension"]),
               ("Douleurs de la face", ["face-causes", "face-dent", "face-sinus", "face-oreille", "face-exam"])]

# --- variantes 2026-12 ---
C(Carte("mig-v-abus", "099-16", "complications", "Conseils au migraineux", "single", 6,
    "Migraineux prenant des triptans 15 jours par mois. Risque ?",
    ["Abus médicamenteux"],
    ["Surconsommation", "Chronique", "Sevrage"],
    "Trop de traitements de crise",
    "Conseils : agenda des crises, régularité du sommeil et des repas, repérage des facteurs déclenchants, limiter les traitements de crise (triptans ou opioïdes ≥ 10 j/mois, antalgiques simples ≥ 15 j/mois : céphalée par abus médicamenteux), traitement de fond si crises fréquentes, pas d’œstroprogestatif si aura.",
    SFEMC, saisie=unique("+Abus médicamenteux", "Hémorragie méningée", "Dépendance aux opioïdes", "Glaucome aigu")))
C(Carte("mig-v-tension", "099-07", "maladies", "Migraine ou céphalée de tension", "single", 6,
    "Céphalée bilatérale en étau, non aggravée par l’effort, sans nausée ?",
    ["Céphalée de tension"],
    ["Pression", "Bilatérale", "Stress"],
    "Pas de signe migraineux",
    "Céphalée de tension : bilatérale, en étau ou pression, d’intensité légère à modérée, non aggravée par l’effort, sans nausée ni vomissement (photo- ou phonophobie isolée possible). Migraine : unilatérale, pulsatile, aggravée par l’effort, nausées, photophonophobie. Les deux s’associent souvent chez un même patient.",
    ICHD, saisie=unique("+Céphalée de tension", "Migraine sans aura", "Algie vasculaire", "Névralgie du trijumeau")))
C(Carte("face-v-avf", "099-08", "maladies", "Douleur de la face", "single", 6,
    "Douleur orbitaire atroce de {30-120} min, larmoiement, rhinorrhée : diagnostic ?",
    ["Algie vasculaire de la face"],
    ["Cluster", "Œil", "Agitation"],
    "Trigémino-autonomique",
    "Causes de douleur faciale : algie vasculaire de la face (crises orbitaires de 15 min à 3 h, signes dysautonomiques homolatéraux, homme jeune), névralgie du trijumeau (décharges de quelques secondes, zone gâchette), sinusite, glaucome aigu, zona, artérite à cellules géantes, dissection carotidienne, ATM.",
    ICHD, saisie=unique("+Algie vasculaire de la face", "Névralgie du trijumeau essentielle", "Sinusite frontale", "Glaucome aigu")))
C(Carte("face-v-reflexe", "099-10", "signes", "Otalgie réflexe", "single", 6,
    "Otalgie, tympan et conduit normaux, tabagisme. Évoquer ?",
    ["Cancer du pharynx"],
    ["Projection", "Nerf", "Nasofibroscopie"],
    "Otalgie réflexe",
    "Otalgie avec examen otologique normal : otalgie réflexe (projetée) d’origine dentaire, de l’ATM, pharyngée ou laryngée ; chez un sujet alcoolo-tabagique, rechercher un cancer des voies aérodigestives supérieures (oropharynx, hypopharynx, larynx). Otite externe : douleur à la traction du pavillon.",
    ORL, saisie=unique("+Cancer du pharynx", "Otite moyenne aiguë", "Otite externe", "Bouchon de cérumen")))
C(Carte("mig-v-declench", "099-12", "etiologies", "Facteurs déclenchants de migraine", "truefalse", 5,
    "Facteurs déclenchants de la migraine : vrai ou faux ?",
    ["Stress, règles, sommeil, jeûne, alcool"],
    ["Hormones", "Rythme", "Repas"],
    "Agenda",
    "Facteurs déclenchants : stress ou détente après stress, règles, manque ou excès de sommeil, jeûne ou repas sauté, alcool, certains aliments, stimuli sensoriels, changements climatiques. Les identifier grâce à l’agenda des crises.",
    SFEMC, saisie=vrai_faux("V Les règles peuvent déclencher une crise | Les règles protègent des crises",
                            "V Le manque de sommeil est un facteur déclenchant | Le manque de sommeil réduit les crises",
                            "F Le jeûne prévient les crises | Le jeûne peut déclencher une crise")))
C(Carte("mig-w-conseil-abus", "099-16", "prises-en-charge", "Conseils au migraineux", "single", 6,
    "Migraineux : seuil de prises de triptans exposant à l’abus médicamenteux ?",
    ["> 10 jours par mois"],
    ["Agenda des crises", "Fréquence", "Chronicisation"],
    "Seuil mensuel",
    "Prendre un traitement de crise plus de 10 jours par mois (triptans, opioïdes, associations) ou plus de 15 jours (antalgiques simples) expose à la céphalée par abus médicamenteux ; tenir un agenda des crises.",
    SFEMC, saisie=unique("+> 10 jours par mois", "> 2 jours par mois", "> 4 jours par mois", "Plus de 25 jours par mois au minimum")))
C(Carte("mig-w-tension", "099-07", "maladies", "Céphalée de tension", "single", 6,
    "Céphalée en casque, pression bilatérale, sans aggravation à l’effort : diagnostic ?",
    ["Céphalée de tension"],
    ["Étau", "Bilatérale", "Intensité modérée"],
    "Céphalée primaire",
    "La céphalée de tension est bilatérale, en pression ou en étau, d’intensité légère à modérée, non aggravée par l’effort, sans nausée ; elle s’associe souvent à la migraine chez un même patient.",
    ICHD, saisie=unique("+Céphalée de tension", "Migraine sans aura", "Algie vasculaire", "Hypertension intracrânienne idiopathique")))
C(Carte("face-w-trijumeau", "099-08", "maladies", "Douleurs de la face", "single", 6,
    "Décharges électriques de quelques secondes dans le territoire V2, déclenchées en se rasant ?",
    ["Névralgie du trijumeau"],
    ["Zone gâchette", "Carbamazépine", "Fulgurante"],
    "Forme idiopathique",
    "La névralgie du trijumeau essentielle donne des douleurs fulgurantes brèves (V2, V3) déclenchées par une zone gâchette, avec examen normal ; IRM pour éliminer une cause ; carbamazépine en première intention.",
    EAN, saisie=unique("+Névralgie du trijumeau", "Algie vasculaire de la face", "Sinusite maxillaire", "Dysfonction de l’articulation temporomandibulaire")))
C(Carte("face-w-oreille", "099-10", "signes", "Céphalées d’origine auriculaire", "single", 6,
    "Otalgie avec tympan normal chez l’adulte : cause à rechercher ?",
    ["Otalgie réflexe"],
    ["Pharynx", "Larynx", "Dents"],
    "Douleur projetée",
    "Une otalgie avec examen otologique normal est souvent réflexe : cause dentaire, temporomandibulaire, pharyngée ou laryngée (cancer chez un fumeur) à rechercher.",
    ORL, saisie=unique("+Otalgie réflexe", "Otite moyenne aiguë", "Otite externe", "Perforation tympanique traumatique récente")))
C(Carte("mig-w-ttt-fond", "099-14", "medicaments", "Traitement de fond de la migraine", "single", 6,
    "Migraine : indication d’un traitement de fond ?",
    ["Crises fréquentes ou invalidantes"],
    ["Retentissement", "Nombre de jours", "Prévention"],
    "Prophylaxie",
    "Un traitement de fond (propranolol, amitriptyline, topiramate, anti-CGRP en seconde ligne) est indiqué si les crises sont fréquentes (≥ 4 jours/mois), invalidantes ou en cas de surconsommation de traitements de crise.",
    SFEMC, saisie=unique("+Crises fréquentes ou invalidantes", "Une crise par an", "Première crise", "Aura visuelle isolée sans céphalée chez l’enfant")))
C(Carte("mig-w-diag-primaire", "099-03", "methodologie", "Diagnostic d’une céphalée primaire", "single", 6,
    "Diagnostic d’une céphalée primaire typique : examen complémentaire ?",
    ["Pas d’examen"],
    ["Clinique", "Critères", "Examen normal"],
    "Diagnostic clinique",
    "Le diagnostic d’une céphalée primaire (migraine, tension, algie vasculaire) est clinique (critères ICHD-3) avec examen normal ; l’imagerie est réservée aux signes d’alerte ou aux formes atypiques.",
    ICHD, saisie=unique("+Pas d’examen", "IRM cérébrale", "Scanner injecté", "Ponction lombaire avec mesure de pression")))
C(Carte("face-w-avf", "099-05", "signes", "Algie vasculaire de la face", "single", 6,
    "Algie vasculaire de la face : durée typique d’une crise ?",
    ["15 à 180 minutes"],
    ["Plusieurs par jour", "Heure fixe", "Agitation"],
    "Durée",
    "L’algie vasculaire de la face : crises unilatérales orbitaires très intenses de 15 à 180 minutes, avec signes dysautonomiques homolatéraux et agitation, souvent à heure fixe, par périodes ; oxygène et sumatriptan SC.",
    ICHD, saisie=unique("+15 à 180 minutes", "Quelques secondes", "4 à 72 heures", "Plusieurs jours consécutifs sans rémission")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("nt-y-dg1", "099-06", "signes", "Névralgie du trijumeau classique", "truefalse", 4,
    "Névralgie du trijumeau classique : vrai ou faux ?",
    ["Vrai"],
    ["Durée", "Intervalle", "Gâchette"],
    "Sémiologie",
    "Névralgie du trijumeau classique : décharges électriques de moins d’une seconde à 2 minutes, territoire V2-V3, zone gâchette, intervalle libre entre les accès, examen neurologique normal ; due à un conflit vasculo-nerveux.",
    ICHD, saisie=vrai_faux("V Les accès durent moins de 2 minutes | Les accès durent plusieurs heures",
                         "V L’intervalle entre les accès est libre | Une douleur de fond permanente est la règle",
                         "V Elle est due à un conflit vasculo-nerveux | Elle est due à une sinusite chronique")))
C(Carte("nt-y-dg2", "099-06", "imagerie", "IRM et trijumeau", "single", 4,
    "Névralgie du trijumeau : examen d’imagerie recommandé ?",
    ["IRM cérébrale"],
    ["Conflit", "Angle", "Sclérose"],
    "Imagerie",
    "Une IRM cérébrale est faite devant toute névralgie du trijumeau : conflit vasculo-nerveux, sclérose en plaques, tumeur de l’angle ponto-cérébelleux.",
    CEN, saisie=unique("+IRM cérébrale", "Panoramique dentaire isolé", "Scanner des sinus", "Électromyogramme facial")))
C(Carte("nt-y-dg3", "099-06", "etiologies", "Névralgie secondaire", "match", 5,
    "Associez le contexte à la cause de névralgie trigéminale secondaire.",
    ["Sujet jeune : sclérose en plaques", "Hypoesthésie et surdité : tumeur de l’angle"],
    ["Âge", "Démyélinisation", "Audition"],
    "Secondaire",
    "Névralgie secondaire : sujet jeune (sclérose en plaques), hypoesthésie, réflexe cornéen aboli, autres nerfs crâniens atteints (tumeur de l’angle ponto-cérébelleux), douleur de fond.",
    CEN, saisie=appariement(("Sujet jeune, atteinte bilatérale", "Sclérose en plaques"), ("Hypoesthésie et surdité", "Tumeur de l’angle ponto-cérébelleux"), ("Conflit artériel à l’IRM", "Forme classique"))))
C(Carte("nt-y-tt1", "099-06", "medicaments", "Carbamazépine", "truefalse", 5,
    "Carbamazépine dans la névralgie du trijumeau : vrai ou faux ?",
    ["Vrai"],
    ["Peau", "Titration", "Chirurgie"],
    "Traitement",
    "Carbamazépine à dose progressive en première intention (risque de toxidermie grave, hyponatrémie, interactions) ; en cas d’échec, décompression vasculaire microchirurgicale.",
    EAN, saisie=vrai_faux("V La dose est augmentée progressivement | La dose maximale est donnée d’emblée",
                        "V Elle expose à une toxidermie grave | Elle est dénuée d’effet cutané",
                        "V La décompression microchirurgicale est une option en cas d’échec | La chirurgie est le traitement de première intention")))
C(Carte("nt-y-dg4", "099-06", "signes", "Territoire du trijumeau", "single", 4,
    "Névralgie du trijumeau classique : branches le plus souvent touchées ?",
    ["V2 et V3"],
    ["Maxillaire", "Mandibulaire", "Visage"],
    "Territoire",
    "La névralgie du trijumeau classique touche surtout V2 (maxillaire) et V3 (mandibulaire), rarement V1 seul.",
    ICHD, saisie=unique("+V2 et V3", "V1 isolée", "Nerf facial", "Nerf glossopharyngien")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("mig-z-crise", "099-14", "medicaments", "Traitement de crise", "truefalse", 4,
    "Traitement de la crise migraineuse : vrai ou faux ?",
    ["Précoce, AINS puis triptan"],
    ["Délai", "Céphalée", "Efficacité"],
    "Crise",
    "Traitement de crise : AINS ou aspirine en première intention pour les crises légères à modérées, triptan si échec ou crise sévère ; à prendre tôt ; efficacité évaluée sur 3 crises ; antiémétique si nausées ; limiter les prises pour éviter l’abus médicamenteux.",
    SFEMC, saisie=vrai_faux("V Le traitement est pris le plus tôt possible dans la crise | Le traitement est pris de préférence en fin de crise",
                            "V Son efficacité s’évalue sur 3 crises | Son efficacité s’évalue dès la première crise",
                            "V Un antiémétique peut être associé en cas de nausées | Un antiémétique est contre-indiqué avec un triptan")))
C(Carte("mig-z-fond", "099-14", "medicaments", "Traitement de fond", "single", 5,
    "Migraine : délai d’évaluation d’un traitement de fond ?",
    ["3 mois"],
    ["Agenda", "Réduction", "Fréquence"],
    "Évaluation",
    "Le traitement de fond (bêtabloquant, topiramate, amitriptyline…) s’évalue après 3 mois sur l’agenda (réduction de 50 % des jours de migraine) ; anticorps anti-CGRP en seconde ligne.",
    SFEMC, saisie=unique("+3 mois", "1 semaine", "10 jours", "2 ans")))
C(Carte("mig-z-cgrp", "099-14", "medicaments", "Anticorps anti-CGRP", "single", 6,
    "Migraine après échec de deux traitements de fond : classe proposée ?",
    ["Anticorps anti-CGRP"],
    ["Seconde ligne", "Injection", "Mensuelle"],
    "Biothérapie",
    "Les anticorps monoclonaux anti-CGRP (ou anti-récepteur) se proposent en seconde ligne, après échec des traitements de fond classiques, chez les migraineux avec crises fréquentes.",
    SFEMC, saisie=unique("+Anticorps anti-CGRP", "Opioïdes au long cours", "Corticoïdes oraux prolongés", "Triptan quotidien en continu")))
C(Carte("mig-z-intric", "099-07", "maladies", "Intrication migraine et tension", "truefalse", 4,
    "Migraine et céphalée de tension : vrai ou faux ?",
    ["Coexistence fréquente, agenda utile"],
    ["Patient", "Crises", "Distinction"],
    "Intrication",
    "Migraine et céphalée de tension coexistent souvent chez un même patient ; l’agenda des céphalées aide à distinguer les crises pour traiter chacune. La céphalée de tension est d’intensité légère à modérée, sans nausée, avec au plus une photophobie ou une phonophobie.",
    SFEMC, saisie=vrai_faux("V Les deux coexistent souvent chez un même patient | Les deux s’excluent chez un même patient",
                            "V L’agenda des céphalées aide à les distinguer | L’agenda des céphalées est sans intérêt pour les distinguer",
                            "V La céphalée de tension peut s’accompagner d’une phonophobie isolée | La céphalée de tension s’accompagne de vomissements")))
C(Carte("mig-z-intens", "099-07", "signes", "Intensité des céphalées", "sort", 5,
    "Intensité, effort, nausées : classe chaque trait de céphalée.",
    ["Migraine : modérée à sévère, effort ; tension : légère"],
    ["Nausées", "Douleur", "Activité"],
    "Comparaison",
    "Migraine : intensité modérée à sévère, aggravée par l’effort, nausées ou photo-phonophobie. Céphalée de tension : légère à modérée, non aggravée par l’effort, sans nausée.",
    ICHD, saisie=tri("Migraine", "Céphalée de tension", a=("Intensité modérée à sévère", "Aggravée par la marche", "Nausées associées"), b=("Intensité légère à modérée", "Non aggravée par l’effort", "Phonophobie isolée possible"))))

# --- couverture 2026-12 (vague 4) ---
C(Carte("nt-u-face1", "099-08", "maladies", "Douleurs de la face", "match", 5,
    "Associe chaque douleur faciale à son profil temporel.",
    ["Trijumeau : secondes ; algie vasculaire : 15 min à 3 h"],
    ["Durée", "Horaire", "Rythme"],
    "Profil temporel",
    "Névralgie du trijumeau essentielle : décharges fulgurantes de quelques secondes, déclenchées par une zone gâchette. Algie vasculaire de la face : crises orbitaires de 15 min à 3 h avec signes dysautonomiques. Artérite à cellules géantes : céphalée continue récente après 50 ans.",
    ICHD, saisie=appariement(("Névralgie du trijumeau", "Décharges de quelques secondes"), ("Algie vasculaire de la face", "Crises de 15 min à 3 h"), ("Artérite à cellules géantes", "Douleur continue après 50 ans"))))
C(Carte("nt-u-face2", "099-08", "signes", "Névralgie du trijumeau", "single", 5,
    "Décharges faciales de quelques secondes en mangeant ou en se rasant : diagnostic ?",
    ["Névralgie du trijumeau"],
    ["Zone gâchette", "V2-V3", "Fulgurance"],
    "Déclenchement",
    "La névralgie du trijumeau essentielle donne des douleurs fulgurantes brèves (décharges de quelques secondes) dans le territoire V2 ou V3, déclenchées par une zone gâchette, avec examen normal entre les crises.",
    EAN, saisie=unique("+Névralgie du trijumeau", "Algie vasculaire de la face", "Sinusite maxillaire aiguë", "Artérite à cellules géantes")))
C(Carte("mig-u-cons1", "099-16", "medicaments", "Abus médicamenteux", "single", 5,
    "Migraineux : seuil d’abus d’antalgiques simples (jours par mois) ?",
    ["≥ 15 jours par mois"],
    ["Céphalée chronique", "Agenda", "Prises"],
    "Abus médicamenteux",
    "La céphalée par abus médicamenteux survient avec des antalgiques simples ≥ 15 j/mois, ou des triptans, opioïdes ou associations ≥ 10 j/mois ; l’agenda permet de la repérer.",
    ICHD, saisie=unique("+≥ 15 jours par mois", "≥ 2 jours par mois", "≥ 4 jours par mois", "≥ 30 jours par trimestre")))
C(Carte("mig-u-cons2", "099-16", "prises-en-charge", "Conseils au migraineux", "truefalse", 5,
    "Femme migraineuse avec aura : vrai ou faux ?",
    ["Pas d’œstroprogestatif, conseils d’hygiène"],
    ["Contraception", "Déclencheurs", "Sommeil"],
    "Mode de vie",
    "Conseils au migraineux : agenda, repérage des facteurs déclenchants, sommeil régulier, activité physique, limiter les prises de traitement de crise. Migraine avec aura : œstroprogestatifs contre-indiqués, proposer une contraception progestative ou non hormonale.",
    SFEMC, saisie=vrai_faux("V Les œstroprogestatifs sont contre-indiqués | Les œstroprogestatifs sont la contraception de choix",
                            "V Une contraception progestative peut être proposée | La contraception progestative est contre-indiquée",
                            "V Le repérage des facteurs déclenchants est utile | Les facteurs déclenchants sont sans intérêt")))
C(Carte("avf-u-oreil1", "099-10", "maladies", "Otalgie réflexe", "single", 5,
    "Otalgie unilatérale, otoscopie normale, homme alcoolo-tabagique : diagnostic à éliminer ?",
    ["Cancer des VADS"],
    ["Réflexe", "Pharyngo-laryngé", "Nasofibroscopie"],
    "Otalgie réflexe",
    "Une otalgie à otoscopie normale est une otalgie réflexe : chercher une cause pharyngo-laryngée et, chez un sujet alcoolo-tabagique, éliminer un cancer des voies aérodigestives supérieures.",
    ORL, saisie=unique("+Cancer des VADS", "Otite externe aiguë", "Bouchon de cérumen", "Otite séreuse")))
C(Carte("avf-u-oreil2", "099-10", "signes", "Otite externe", "single", 5,
    "Otalgie intense, douleur à la pression du tragus et à la traction du pavillon : diagnostic ?",
    ["Otite externe"],
    ["Conduit", "Baignade", "Tragus"],
    "Examen",
    "L’otite externe donne une otalgie intense aggravée par la pression du tragus et la traction du pavillon ; des vésicules de la zone de Ramsay Hunt évoquent un zona auriculaire.",
    ORL, saisie=unique("+Otite externe", "Otite moyenne aiguë", "Zona auriculaire", "Otite séromuqueuse")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("avf-j-int1", "099-05", "signes", "AVF : interrogatoire", "truefalse", 5,
    "Algie vasculaire de la face : vrai ou faux ?",
    ["Agitation pendant la crise"],
    ["Larmoiement", "Rhinorrhée"],
    "Clinique",
    "Crises orbitaires unilatérales atroces de 15 à 180 minutes, avec signes dysautonomiques homolatéraux, agitation, rythmicité horaire, par périodes de quelques semaines ; homme jeune fumeur. IRM cérébrale au diagnostic pour éliminer une cause secondaire.",
    ICHD, saisie=vrai_faux("V Le patient est agité pendant la crise | Le patient reste immobile dans le noir pendant la crise",
                          "V Les crises reviennent souvent à heure fixe | Les crises surviennent au hasard sur des années",
                          "F La douleur change de côté d’une crise à l’autre | La douleur reste du même côté d’une crise à l’autre")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("mig-h-fav1", "099-12", "methodologie", "Migraine : agenda", "single", 4,
    "Migraine : outil pour identifier les facteurs déclenchants ?",
    ["Agenda des crises"],
    ["Stress", "Règles"],
    "Outil",
    "Facteurs favorisants : stress ou détente, règles, alcool, modification du sommeil, jeûne, stimuli sensoriels ; on les identifie grâce à l’agenda des crises, leur éviction n’est pas toujours possible.",
    CEN, saisie=unique("+Agenda des crises", "IRM cérébrale", "Électroencéphalogramme", "Dosage hormonal")))
C(Carte("mig-h-int1", "099-04", "signes", "Migraine : premier épisode tardif", "single", 5,
    "Première aura visuelle après 50 ans : conduite ?",
    ["Explorer comme un AIT"],
    ["Âge", "Vasculaire"],
    "Piège",
    "Migraine sans aura : ≥ 5 crises de 4 à 72 h, avec au moins 2 caractères parmi unilatérale, pulsatile, modérée à sévère, aggravée par l’effort, et nausées ou photophonophobie. Une première aura après 50 ans doit être explorée comme un AIT.",
    ICHD, saisie=unique("+Explorer comme un AIT", "Triptan et réassurance", "Agenda des crises sur 3 mois", "Bêtabloquant de fond")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("mig-e-abus1", "099-13", "seuils", "Abus : durée", "single", 4,
    "Céphalée par abus médicamenteux : durée minimale de la prise excessive ?",
    ["Plus de 3 mois"],
    ["ICHD-3", "Chronique", "15 jours"],
    "Durée",
    "Céphalée par abus médicamenteux : céphalée ≥ 15 jours par mois chez un céphalalgique, avec prise excessive depuis plus de 3 mois (≥ 10 jours/mois pour triptans, opioïdes, associations ; ≥ 15 jours pour antalgiques simples).",
    ICHD, saisie=unique("+Plus de 3 mois", "Plus de 2 semaines", "Plus de 2 ans", "Plus d’un mois")))
C(Carte("mig-e-abus2", "099-13", "prises-en-charge", "Sevrage hospitalier", "single", 5,
    "Céphalée par abus médicamenteux : sevrage plutôt hospitalier si ?",
    ["Abus d’opioïdes"],
    ["Ambulatoire", "Comorbidité", "Échec"],
    "Indication",
    "Le sevrage est le plus souvent ambulatoire ; il est hospitalier si abus d’opioïdes ou de barbituriques, comorbidité psychiatrique ou échec d’un sevrage ambulatoire.",
    SFEMC, saisie=unique("+Abus d’opioïdes", "Abus de triptans", "Migraine sans aura", "Âge jeune")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("cfac-m-den1", "099-09", "signes", "Algies dentaires", "single", 5,
    "Rage de dents pulsatile, nocturne, calmée par le froid : diagnostic ?",
    ["Pulpite"],
    ["Pulpe", "Percussion"],
    "Diagnostic",
    "Pulpite (rage de dents) : douleur pulsatile, intense, nocturne, déclenchée par le chaud et le froid ; parodontite apicale : douleur bien localisée, dent sensible à la percussion, impression de dent longue.",
    HAS, saisie=unique("+Pulpite", "Névralgie du trijumeau", "Sinusite frontale", "Algie vasculaire de la face")))
C(Carte("cfac-m-sin1", "099-09", "signes", "Sinusite maxillaire bactérienne", "multiple", 5,
    "Sinusite maxillaire aiguë bactérienne : critères majeurs ?",
    ["Douleur unilatérale", "Douleur pulsatile", "Majorée penchée en avant", "Rhinorrhée purulente"],
    ["Persistance", "Infraorbitaire"],
    "Critères",
    "Sinusite maxillaire aiguë bactérienne : au moins 2 critères majeurs parmi la persistance ou l’augmentation de la douleur sous-orbitaire malgré un traitement symptomatique de 48 h, son caractère unilatéral, majoré tête penchée en avant, pulsatile, maximale en fin d’après-midi et la nuit, augmentation de la rhinorrhée et de sa purulence.",
    ORL, saisie=multiple("+Douleur unilatérale", "+Douleur pulsatile", "+Majorée penchée en avant", "+Rhinorrhée purulente", "Fièvre isolée de 24 h", "Éternuements en salves")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("mig-r-dg1", "099-03", "signes", "Céphalée primaire : diagnostic", "multiple", 4,
    "Céphalée connue : signes imposant une imagerie ?",
    ["Changement récent des caractères", "Immunodépression", "Déficit neurologique", "Début après 50 ans"],
    ["ICHD-3", "Alerte"],
    "Diagnostic",
    "Diagnostic d’une céphalée primaire (migraine, céphalée de tension, algie vasculaire) par l’interrogatoire selon les critères ICHD-3 et un examen normal ; l’imagerie est réservée aux signes d’alerte et aux formes atypiques : changement récent des caractères d’une céphalée connue, début après 50 ans, déficit, fièvre ; chez un immunodéprimé, chercher une cause secondaire.",
    ICHD, saisie=multiple("+Changement récent des caractères", "+Immunodépression", "+Déficit neurologique", "+Début après 50 ans", "Céphalée inchangée depuis 10 ans", "Photophobie lors des crises")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("mig-t-face1", "099-11", "imagerie", "Douleur de la face : examens", "match", 4,
    "Douleur faciale : examen de 1re intention ?",
    ["Appariement"],
    ["Clinique", "Orientation"],
    "Examens",
    "Les examens sont guidés par la clinique : VS/CRP si suspicion d’artérite temporale après 50 ans ; mesure de la pression oculaire devant un œil rouge douloureux ; panoramique dentaire ou cone beam si origine dentaire ; IRM si névralgie du trijumeau symptomatique, douleur unilatérale récidivante atypique ou algie vasculaire à bilan.",
    HAS, saisie=appariement(("Céphalée après 50 ans", "VS et CRP"), ("Œil rouge douloureux", "Pression oculaire"), ("Origine dentaire", "Panoramique dentaire"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("mig-o-int1", "099-17", "signes", "Céphalées : comportement pendant la crise", "match", 4,
    "Comportement pendant la douleur et diagnostic : appariez.",
    ["Appariement"],
    ["Interrogatoire", "Crise"],
    "Interrogatoire",
    "Migraine : reste allongé au calme dans le noir pendant des heures. Algie vasculaire de la face : agitation, crises de 15 à 180 minutes avec œil qui coule et rouge. Névralgie du trijumeau : se fige au moindre contact pendant quelques secondes (zone gâchette).",
    ICHD, saisie=appariement(("Allongé dans le noir des heures", "Migraine"), ("Agité, œil qui coule, 15-180 min", "Algie vasculaire de la face"), ("Figé quelques secondes au contact", "Névralgie du trijumeau"))))
C(Carte("mig-o-int2", "099-17", "seuils", "Durée d’une crise d’algie vasculaire", "unique", 3,
    "Algie vasculaire de la face : durée d’une crise ?",
    ["15 à 180 minutes"],
    ["Céphalée trigémino-autonomique", "Larmoiement"],
    "Durée",
    "Algie vasculaire de la face : douleur orbitaire unilatérale atroce, 15 à 180 minutes, avec larmoiement, rhinorrhée, signe de Claude-Bernard-Horner, agitation ; crises à heure fixe, en salves.",
    ICHD, saisie=unique("+15 à 180 minutes", "Quelques secondes", "4 à 72 heures", "Plusieurs jours")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("mig-i-phy1", "099-02", "mecanismes", "Migraine : physiopathologie", "multiple", 5,
    "Migraine : mécanismes ?",
    ["Dépression corticale envahissante", "Activation trigémino-vasculaire", "Inflammation neurogène des méninges", "Rôle de l’hypothalamus"],
    ["CGRP", "Aura"],
    "Physiopathologie",
    "Maladie neurologique primaire (ni vasculaire primitive, ni psychogène). Hypothalamus (prodromes) ; aura = dépression corticale envahissante, onde lente progressant d’arrière en avant ; activation du système trigémino-vasculaire avec libération de CGRP, inflammation neurogène des méninges, sensibilisation centrale.",
    ICHD, saisie=multiple("+Dépression corticale envahissante", "+Activation trigémino-vasculaire", "+Inflammation neurogène des méninges", "+Rôle de l’hypothalamus", "Maladie vasculaire primitive", "Origine psychogène")))
C(Carte("mig-i-phy2", "099-02", "mecanismes", "Migraine : nature", "vrai_faux", 4,
    "Migraine : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Primaire", "Cortex"],
    "Nature",
    "La migraine est une maladie neurologique primaire, ni vasculaire primitive ni psychogène. L’aura correspond à une onde de dépression corticale qui progresse lentement d’arrière en avant (occipital vers frontal).",
    ICHD, saisie=vrai_faux("V Maladie neurologique primaire | Maladie vasculaire primitive", "V Aura progressant d’arrière en avant | Aura progressant d’avant en arrière", "V Sensibilisation centrale possible | Sensibilisation centrale exclue")))
C(Carte("mig-i-phy3", "099-02", "mecanismes", "Migraine : cible des gépants", "unique", 5,
    "Migraine : neuropeptide ciblé par les nouveaux traitements ?",
    ["CGRP"],
    ["Gépants", "Anticorps monoclonaux"],
    "Trigéminal",
    "Le CGRP (calcitonin gene-related peptide), libéré par les fibres trigéminales, entraîne vasodilatation et inflammation neurogène ; il est ciblé par les anticorps monoclonaux (érénumab, frémanézumab…) et les gépants.",
    ICHD, saisie=unique("+CGRP", "Sérotonine 5-HT3", "Substance P", "Histamine")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("mig-a-avf1", "099-01", "sante-publique", "Algie vasculaire : épidémiologie", "truefalse", 3,
    "Algie vasculaire de la face : vrai ou faux ?",
    ["Évaluer"],
    ["Homme", "Âge"],
    "Épidémiologie",
    "L’algie vasculaire de la face débute vers 20 à 40 ans, avec prédominance masculine, souvent chez des fumeurs. La migraine prédomine chez la femme.",
    ICHD, saisie=vrai_faux("V Prédominance masculine | Prédominance féminine", "V Début vers 20 à 40 ans | Début après 70 ans", "V Migraine plutôt féminine | Migraine plutôt masculine")))
C(Carte("mig-a-avf2", "099-01", "sante-publique", "Sex-ratio des céphalées", "match", 3,
    "Céphalée et sex-ratio : appariez.",
    ["Appariement"],
    ["Épidémiologie", "Sexe"],
    "Épidémiologie",
    "Migraine : environ 3 femmes pour 1 homme. Algie vasculaire de la face : prédominance masculine. Céphalée de tension : légère prédominance féminine, la plus fréquente.",
    ICHD, saisie=appariement(("Migraine", "Prédominance féminine"), ("Algie vasculaire de la face", "Prédominance masculine"), ("Céphalée de tension", "La plus fréquente"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("mig-p-aur1", "099-10", "maladies", "Otalgie et céphalée", "match", 3,
    "Contexte d’otalgie et cause : appariez.",
    ["Appariement"],
    ["Oreille", "Douleur"],
    "Orientation",
    "Vésicules de la zone de Ramsay Hunt : zona auriculaire. Otalgie réflexe chez un sujet alcoolo-tabagique : cancer des voies aérodigestives supérieures. Conduit inflammatoire douloureux : otite externe. Douleur à la mastication, claquement : dysfonction temporo-mandibulaire.",
    ORL, saisie=appariement(("Vésicules de la conque", "Zona auriculaire"), ("Fumeur et buveur, tympan normal", "Cancer des VADS"), ("Conduit inflammatoire", "Otite externe"), ("Douleur à la mastication", "Dysfonction temporo-mandibulaire"))))
C(Carte("mig-p-aur2", "099-10", "prises-en-charge", "Otalgie à tympan normal", "unique", 3,
    "Otalgie à tympan normal chez un fumeur : examen indispensable ?",
    ["Examen ORL des VADS"],
    ["Oreille", "Tabac"],
    "Démarche",
    "Une otalgie réflexe à tympan normal impose de chercher une cause pharyngo-laryngée et de rechercher un cancer des voies aérodigestives supérieures chez un sujet alcoolo-tabagique (nasofibroscopie).",
    ORL, saisie=unique("+Examen ORL des VADS", "Audiogramme tonal", "Scanner des rochers d’emblée", "Gouttes auriculaires et réévaluation")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("mig-n2-cri1", "099-04", "scores", "Critères de la migraine sans aura", "truefalse", 3,
    "Migraine sans aura (ICHD-3) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Céphalée", "Critères"],
    "Critères",
    "Au moins 5 crises de 4 à 72 h, avec 2 caractères parmi unilatérale, pulsatile, modérée à sévère, aggravée par l’effort, et au moins 1 signe parmi nausées ou vomissements, photophobie et phonophobie ; examen normal entre les crises. Aura sensitive typique : paresthésies chéiro-orales.",
    ICHD, saisie=vrai_faux("V Crises de 4 à 72 heures | Crises de 5 à 15 minutes", "V Examen normal entre les crises | Déficit persistant entre les crises", "V Au moins 5 crises | Une crise unique suffit")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("mig-q2-fac1", "099-12", "etiologies", "Facteurs déclenchants de migraine", "multiple", 2,
    "Facteurs déclenchants classiques de crise migraineuse ?",
    ["Règles", "Détente après un stress", "Manque de sommeil", "Stimuli sensoriels"],
    ["Céphalée", "Crise"],
    "Déclencheurs",
    "Émotions et surtout la détente qui suit un stress (migraine du week-end), règles (migraine cataméniale), modification du sommeil, jeûne, alcool, stimuli sensoriels (lumière, odeurs, bruit). Tenir un agenda ; leur éviction stricte n’est pas toujours possible.",
    SFEMC, saisie=multiple("+Règles", "+Détente après un stress", "+Manque de sommeil", "+Stimuli sensoriels", "Grossesse au 3e trimestre", "Exposition au froid sec")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("mig-r2-avf1", "099-05", "signes", "Algie vasculaire de la face", "truefalse", 3,
    "Algie vasculaire : crises et traitement, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Face", "Orbite"],
    "AVF",
    "Douleur unilatérale orbitaire atroce de 15 à 180 min, signes dysautonomiques homolatéraux (larmoiement, rhinorrhée, Horner), agitation, horaire fixe, évolution par périodes de quelques semaines ; l’alcool déclenche les crises en période. IRM cérébrale lors du diagnostic pour éliminer une cause secondaire. Crise : oxygène pur au masque haute concentration, sumatriptan SC.",
    SFEMC, saisie=vrai_faux("V Agitation pendant la crise | Patient immobile au noir", "V Alcool déclenchant en période | Alcool protecteur", "V Oxygène pur en crise | Paracétamol en crise")))
C(Carte("mig-r2-tri1", "099-08", "maladies", "Névralgie du trijumeau", "multiple", 3,
    "Névralgie du trijumeau essentielle : caractéristiques ?",
    ["Douleurs fulgurantes brèves", "Zone gâchette", "Examen neurologique normal", "Carbamazépine en première intention"],
    ["Face", "Décharge"],
    "Trijumeau",
    "Douleurs fulgurantes brèves (décharges électriques) dans le territoire du V2 ou V3, déclenchées par une zone gâchette (mastication, toilette), examen normal entre les crises. IRM pour éliminer une cause secondaire (SEP, tumeur, conflit vasculo-nerveux). Carbamazépine en première intention.",
    SFEMC, saisie=multiple("+Douleurs fulgurantes brèves", "+Zone gâchette", "+Examen neurologique normal", "+Carbamazépine en première intention", "Hypoesthésie permanente", "Douleur continue de plusieurs heures")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("mig-a3-cat1", "099-12", "etiologies", "Migraine cataméniale et du week-end", "unique", 2,
    "Migraine survenant le samedi matin : facteur favorisant classique ?",
    ["Détente après le stress"],
    ["Crise", "Déclencheur"],
    "Facteur",
    "Facteurs déclenchants : stress et sa détente (migraine du week-end), règles (migraine cataméniale), modification du sommeil, jeûne, alcool, certains aliments, changements de météo ; ils ne sont pas la cause de la maladie et leur éviction stricte n’est pas toujours possible ; agenda des crises.",
    SFEMC, saisie=unique("+Détente après le stress", "Exposition au bruit d’usine", "Hypoglycémie après effort intense", "Hypertension artérielle du matin")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("mig-b3-trij1", "099-08", "imagerie", "Névralgie du trijumeau : IRM", "unique", 2,
    "Névralgie du trijumeau typique : examen recommandé ?",
    ["IRM cérébrale"],
    ["Visage", "Décharges"],
    "Examen",
    "Névralgie du trijumeau : décharges électriques de quelques secondes déclenchées par une zone gâchette ; IRM pour éliminer une cause secondaire (SEP, tumeur) et rechercher un conflit vasculo-nerveux. Algie vasculaire de la face : douleur orbitaire de 15 à 180 min avec signes dysautonomiques homolatéraux.",
    CEN, saisie=unique("+IRM cérébrale", "Panoramique dentaire", "Scanner des sinus", "Électroencéphalogramme")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("mig-c3-trij1", "099-06", "prises-en-charge", "Névralgie du trijumeau : alternatives", "multiple", 3,
    "Névralgie du trijumeau : traitements et surveillance ?",
    ["Surveillance du bilan hépatique", "Décompression microchirurgicale", "Thermocoagulation du ganglion de Gasser"],
    ["Trijumeau", "Traitement"],
    "Traitement",
    "Névralgie du trijumeau classique : décharges électriques brèves, V2-V3, zone gâchette (brossage des dents) ; IRM cérébrale ; carbamazépine en première intention (bilan hépatique, NFS, natrémie), les antalgiques usuels sont inefficaces ; si échec : décompression vasculaire microchirurgicale, thermocoagulation du ganglion de Gasser ; forme secondaire si autres nerfs crâniens atteints ou hypoesthésie.",
    EAN, saisie=multiple("+Surveillance du bilan hépatique", "+Décompression microchirurgicale", "+Thermocoagulation du ganglion de Gasser", "Paracétamol en première intention", "Corticoïdes au long cours")))
C(Carte("mig-c3-ota1", "099-10", "etiologies", "Otalgie réflexe : causes", "multiple", 2,
    "Otalgie à tympan normal : causes ?",
    ["Origine dentaire", "Articulation temporo-mandibulaire", "Cancer du pharynx"],
    ["Oreille", "Douleur"],
    "Réflexe",
    "Otalgie réflexe (tympan et conduit normaux) : d’origine dentaire, articulation temporo-mandibulaire, pharyngo-laryngée ; chez un sujet alcoolo-tabagique, éliminer un cancer des voies aérodigestives supérieures (examen ORL). Otite externe : douleur au tragus et à la traction du pavillon ; des vésicules de la zone de Ramsay Hunt évoquent un zona auriculaire.",
    ORL, saisie=multiple("+Origine dentaire", "+Articulation temporo-mandibulaire", "+Cancer du pharynx", "Otite externe", "Bouchon de cérumen")))
C(Carte("mig-c3-abus1", "099-13", "seuils", "Abus médicamenteux : antalgiques simples", "unique", 2,
    "Céphalée par abus médicamenteux : seuil pour les antalgiques simples ?",
    ["≥ 15 jours par mois"],
    ["Céphalée", "Abus"],
    "Seuil",
    "Céphalée par abus médicamenteux : céphalée ≥ 15 jours par mois chez un céphalalgique, abus depuis plus de 3 mois : ≥ 10 jours par mois pour triptans, opioïdes, associations ; ≥ 15 jours pour antalgiques simples ; sevrage plutôt hospitalier si abus d’opioïdes, de barbituriques, comorbidité psychiatrique, échec d’un sevrage ambulatoire.",
    ICHD, saisie=unique("+≥ 15 jours par mois", "≥ 5 jours par mois", "≥ 25 jours par mois", "≥ 2 jours par semaine")))
C(Carte("mig-c3-avf1", "099-05", "medicaments", "AVF : vérapamil", "unique", 3,
    "Algie vasculaire de la face sous vérapamil : surveillance ?",
    ["ECG"],
    ["AVF", "Traitement"],
    "Surveillance",
    "Algie vasculaire de la face : douleur orbitaire unilatérale atroce, 15 à 180 minutes, 1 à 8 crises par jour, agitation, signes dysautonomiques ; évolution par périodes de quelques semaines ; IRM cérébrale lors du diagnostic pour éliminer une cause secondaire ; crise : oxygène pur au masque haute concentration, sumatriptan SC ; fond : vérapamil (ECG : risque de bloc auriculo-ventriculaire), lithium.",
    SFEMC, saisie=unique("+ECG", "Fond d’œil", "Créatininémie", "Dosage de la TSH")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("mig-g3-hor1", "099-08", "maladies", "Maladie de Horton : signes", "multiple", 2,
    "Maladie de Horton : signes céphaliques ?",
    ["Claudication de la mâchoire", "Hyperesthésie du cuir chevelu", "Artère temporale indurée"],
    ["Céphalée", "Sujet âgé"],
    "Signes",
    "Maladie de Horton (> 50 ans) : céphalées temporales récentes, hyperesthésie du cuir chevelu, claudication de la mâchoire, artère temporale indurée non pulsatile, troubles visuels (neuropathie optique ischémique : urgence), pseudo-polyarthrite rhizomélique associée, syndrome inflammatoire ; corticothérapie sans attendre la biopsie.",
    HAS, saisie=multiple("+Claudication de la mâchoire", "+Hyperesthésie du cuir chevelu", "+Artère temporale indurée", "Larmoiement et rhinorrhée unilatéraux", "Photophobie avec aura")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("mig-h3-fav1", "099-12", "signes", "Migraine : facteurs favorisants", "multiple", 2,
    "Migraine : facteurs favorisants classiques ?",
    ["Repas sauté", "Règles", "Détente du week-end"],
    ["Tête", "Crise"],
    "Facteurs",
    "Facteurs favorisants de migraine : repas sauté, stress ou détente (migraine du week-end), règles (migraine cataméniale), changements de météo, certains aliments, alcool, manque ou excès de sommeil ; les identifier grâce à l’agenda des crises ; ils ne sont pas la cause de la maladie et leur éviction stricte n’est pas toujours possible.",
    SFEMC, saisie=multiple("+Repas sauté", "+Règles", "+Détente du week-end", "Activité physique régulière modérée", "Sommeil régulier")))
C(Carte("mig-h3-abus1", "099-13", "medicaments", "Céphalée par abus médicamenteux", "truefalse", 2,
    "Céphalée par abus médicamenteux : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tête", "Médicament"],
    "Abus",
    "Céphalée par abus médicamenteux : céphalée ≥ 15 j/mois avec prise excessive depuis plus de 3 mois (triptans, opioïdes, associations ≥ 10 j/mois ; paracétamol, aspirine ≥ 15 j/mois) ; sevrage plutôt hospitalier si abus d’opioïdes ou de barbituriques, comorbidité psychiatrique ou échec d’un sevrage ambulatoire.",
    ICHD, saisie=vrai_faux("V Prise excessive depuis plus de 3 mois | Prise excessive depuis plus de 3 semaines", "V Sevrage hospitalier si abus d’opioïdes | Sevrage ambulatoire si abus d’opioïdes", "F Sevrage hospitalier en première intention | Sevrage ambulatoire en première intention")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("mig-k3-cep1", "099-17", "signes", "Céphalées primaires : interrogatoire", "match", 3,
    "Associer chaque comportement pendant la crise à la céphalée",
    ["Appariement"],
    ["Tête", "Interrogatoire"],
    "Comportement",
    "À l’interrogatoire : la migraine fait rester allongé au calme dans le noir pendant des heures ; l’algie vasculaire de la face donne une douleur orbitaire unilatérale atroce avec agitation, larmoiement, signe de Claude-Bernard-Horner, crises à heure fixe ; la névralgie du trijumeau fait se figer au moindre contact (zone gâchette) pendant quelques secondes.",
    ICHD, saisie=appariement(("Migraine", "Allongé dans le noir"), ("Algie vasculaire de la face", "Agitation et larmoiement"), ("Névralgie du trijumeau", "Figé par une décharge au contact"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("mig-m3-face1", "099-08", "etiologies", "Douleurs de la face", "match", 2,
    "Associer chaque douleur de la face à sa cause",
    ["Appariement"],
    ["Face", "Douleur"],
    "Causes",
    "Névralgie du trijumeau essentielle : décharges électriques de quelques secondes déclenchées par une zone gâchette (IRM pour éliminer une cause secondaire et rechercher un conflit vasculo-nerveux) ; algie vasculaire de la face : douleur orbitaire de 15 à 180 min avec signes dysautonomiques homolatéraux ; artérite à cellules géantes : céphalée temporale, claudication de mâchoire, pseudo-polyarthrite rhizomélique associée, risque de neuropathie optique ischémique : corticothérapie sans attendre la biopsie ; sinusite, dents, ATM.",
    CEN, saisie=appariement(("Névralgie du trijumeau", "Zone gâchette"), ("Algie vasculaire de la face", "Larmoiement homolatéral"), ("Artérite à cellules géantes", "Claudication de mâchoire"), ("Névralgie secondaire", "IRM"))))
C(Carte("mig-m3-fac1", "099-12", "etiologies", "Migraine : facteurs favorisants", "multiple", 2,
    "Migraine : facteurs favorisants des crises ?",
    ["Règles", "Relâchement du week-end", "Jeûne"],
    ["Migraine", "Crise"],
    "Facteurs",
    "Facteurs favorisants : règles (migraine cataméniale), stress et détente (migraine du week-end), modifications du sommeil, jeûne, alcool, certains aliments, changements de météo et climatiques, stimuli sensoriels ; ils ne sont pas la cause de la maladie et leur éviction stricte n’est pas toujours possible ; les identifier grâce à l’agenda des crises.",
    SFEMC, saisie=multiple("+Règles", "+Relâchement du week-end", "+Jeûne", "Exposition au froid des pieds", "Repas réguliers")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("mig-o3-arter1", "099-08", "complications", "Maladie de Horton : douleur de la face", "truefalse", 2,
    "Artérite à cellules géantes et céphalée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Artère", "Vision"],
    "Horton",
    "Artérite à cellules géantes (Horton) après 50 ans : céphalée temporale récente, hyperesthésie du cuir chevelu, claudication de la mâchoire, pseudo-polyarthrite rhizomélique associée, syndrome inflammatoire ; risque de neuropathie optique ischémique antérieure (cécité) : corticothérapie sans attendre la biopsie de l’artère temporale (réalisable dans les 2 semaines) ; écho-doppler des temporales (signe du halo).",
    CEN, saisie=vrai_faux("V Corticoïdes sans attendre la biopsie | Biopsie avant tout traitement", "V Claudication de la mâchoire | Douleur soulagée par la mastication", "F Survient chez l’adulte jeune | Survient après 50 ans")))
C(Carte("mig-o3-fav1", "099-12", "maladies", "Migraine : facteurs favorisants", "truefalse", 2,
    "Migraine : facteurs déclenchants, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Migraine", "Crise"],
    "Facteurs",
    "Facteurs favorisants des crises : stress ou détente après stress, manque ou excès de sommeil, jeûne, règles (migraine cataméniale), certains aliments et alcool, stimuli sensoriels (lumière, bruit, odeurs), changements de météo ; ils ne sont pas la cause de la maladie et leur éviction stricte n’est pas toujours possible ; les identifier grâce à l’agenda des crises.",
    SFEMC, saisie=vrai_faux("V Règles déclenchantes | Règles protectrices", "V Agenda des crises utile | Agenda des crises inutile", "F Facteurs = cause de la maladie | Facteurs = simples déclencheurs")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("mig-t3-abu1", "099-14", "seuils", "Triptans : abus médicamenteux", "unique", 2,
    "Migraine : nombre de jours de triptans par mois exposant à l’abus médicamenteux ?",
    ["Au moins 10 jours par mois"],
    ["Migraine", "Abus"],
    "Seuil",
    "Traitement de la migraine : AINS ou aspirine en première intention pour les crises légères à modérées, triptan sinon ; limiter les prises pour éviter l’abus médicamenteux (triptans au moins 10 jours par mois, antalgiques simples au moins 15 jours) ; traitement de fond si crises fréquentes, anti-CGRP après échec des traitements de fond classiques ; le but n’est pas la guérison mais le contrôle des crises.",
    ICHD, saisie=unique("+Au moins 10 jours par mois", "2 jours par mois", "Plus de 25 jours par mois", "Une seule prise par semaine au maximum")))
C(Carte("mig-t3-ichd1", "099-03", "maladies", "Céphalées primaires : critères", "unique", 2,
    "Céphalées primaires : classification de référence pour le diagnostic ?",
    ["ICHD-3"],
    ["Céphalée", "Critères"],
    "Classification",
    "Diagnostic d’une céphalée primaire (migraine, céphalée de tension, algie vasculaire) : interrogatoire selon les critères ICHD-3 et examen normal ; l’imagerie est réservée aux signes d’alerte ; une céphalée inhabituelle chez un immunodéprimé fait chercher une cause secondaire.",
    ICHD, saisie=unique("+ICHD-3", "DSM-5", "Critères de Rome IV", "Classification NYHA")))
C(Carte("mig-t3-int1", "099-07", "signes", "Céphalée de tension : intensité", "unique", 2,
    "Céphalée de tension : intensité habituelle de la douleur ?",
    ["Légère à modérée"],
    ["Tête", "Intensité"],
    "Intensité",
    "Migraine : unilatérale, pulsatile, intensité modérée à sévère, aggravée par l’effort, nausées, photophonophobie ; céphalée de tension : bilatérale, en pression ou en étau, d’intensité légère à modérée, non aggravée par l’effort, sans nausées ; les deux sont souvent intriquées.",
    ICHD, saisie=unique("+Légère à modérée", "Sévère et insupportable", "Croissante sur des semaines", "Maximale d’emblée en coup de tonnerre")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("mig-ov1-mig", "099-04", "maladies", "Céphalée primaire typique", "unique", 3,
    "Céphalées unilatérales pulsatiles de 4 à 72 heures, nausées, photophobie, récurrentes ?",
    ["Migraine"],
    ["ICHD-3", "Crises"],
    "Céphalée primaire",
    "Migraine sans aura (ICHD-3) : au moins 5 crises de 4 à 72 heures, avec au moins 2 caractères parmi unilatérale, pulsatile, modérée à sévère, aggravée par l’activité physique, et au moins 1 signe parmi nausées ou vomissements, photophobie et phonophobie ; examen normal entre les crises ; l’algie vasculaire de la face dure 15 à 180 minutes, la céphalée de tension est bilatérale, en étau, sans nausée.",
    ICHD, saisie=unique("+Migraine", "Céphalée de tension", "Algie vasculaire de la face", "Hémicrânie paroxystique")))
C(Carte("mig-ov1-msa", "099-04", "maladies", "Céphalées cataméniales", "unique", 3,
    "Céphalées pulsatiles récurrentes autour des règles, sans symptôme neurologique préalable ?",
    ["Migraine sans aura"],
    ["Cataméniale", "Œstrogènes"],
    "Absence de prodrome neurologique",
    "La migraine cataméniale (crises entre 2 jours avant et 3 jours après le début des règles, liées à la chute des œstrogènes) est presque toujours une migraine sans aura ; une aura (troubles visuels, sensitifs ou du langage précédant la céphalée) ferait parler de migraine avec aura et contre-indiquerait la contraception œstroprogestative.",
    ICHD, saisie=unique("+Migraine sans aura", "Migraine avec aura", "Céphalée de tension", "Thrombose veineuse cérébrale")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("mig-ov4-aura1", "099-04", "maladies", "Trouble visuel qui s’étend en plus de 5 minutes puis céphalée : migraine avec aura", "unique", 4,
    "Scotome scintillant s’étendant en {10-30} min, puis céphalée pulsatile : diagnostic ?",
    ["Migraine avec aura"],
    ["Symptôme visuel progressif", "Céphalée secondaire"],
    "Extension progressive du trouble visuel",
    "L’aura migraineuse typique est un trouble neurologique transitoire, le plus souvent visuel (scotome scintillant, phosphènes), qui s’étend progressivement sur au moins 5 minutes, dure 5 à 60 minutes et précède ou accompagne la céphalée. Un déficit brutal, sans marche migratrice, ou une première aura après 50 ans doivent faire évoquer un accident ischémique transitoire.",
    ICHD, saisie=unique("+Migraine avec aura", "Migraine sans aura", "Accident ischémique transitoire", "Algie vasculaire de la face")))
C(Carte("mig-ov4-tonn1", "099-03", "imagerie", "Céphalée en coup de tonnerre : scanner cérébral sans injection en urgence", "unique", 4,
    "Céphalée brutale, maximale en moins d’une minute : examen urgent ?",
    ["Scanner cérébral sans injection"],
    ["Céphalée en coup de tonnerre", "Signe d’alarme"],
    "Début brutal",
    "Une céphalée brutale, d’intensité maximale en moins d’une minute (coup de tonnerre), est une urgence : hémorragie sous-arachnoïdienne jusqu’à preuve du contraire. Scanner cérébral sans injection en urgence, puis ponction lombaire s’il est normal ; angio-IRM ou angioscanner selon le contexte (vasoconstriction cérébrale réversible, dissection). Le diagnostic de céphalée primaire n’est retenu qu’en l’absence de signe d’alarme.",
    CEN, saisie=unique("+Scanner cérébral sans injection", "IRM cérébrale dans les quinze jours", "Ponction lombaire d’emblée", "Antalgiques et surveillance")))
C(Carte("mig-ov4-tens1", "099-07", "maladies", "Migraineux avec douleurs en étau quotidiennes, sans abus : céphalée de tension associée", "unique", 6,
    "Migraine connue, douleurs en étau quotidiennes, sans abus d’antalgiques : diagnostic associé ?",
    ["Céphalée de tension"],
    ["Douleur bilatérale en pression", "Intrication fréquente"],
    "Douleur non pulsatile",
    "Migraine et céphalée de tension sont souvent intriquées chez le même patient. La céphalée de tension est bilatérale, en pression ou en étau, d’intensité légère à modérée, non aggravée par l’effort, sans nausée ; elle est chronique au-delà de 15 jours par mois. Chez un migraineux aux céphalées quotidiennes, l’abus médicamenteux est à rechercher en premier ; il est ici écarté.",
    ICHD, saisie=unique("+Céphalée de tension", "Céphalée par abus médicamenteux", "Algie vasculaire de la face", "Migraine sans aura")))
C(Carte("mig-ov4-hort1", "099-08", "maladies", "Céphalée temporale récente après 50 ans, claudication de la mâchoire : maladie de Horton", "unique", 4,
    "Sujet âgé, céphalées temporales récentes, claudication de la mâchoire, CRP élevée : diagnostic ?",
    ["Maladie de Horton"],
    ["Âge au-delà de 50 ans", "Syndrome inflammatoire"],
    "Claudication de la mâchoire",
    "Après 50 ans, une céphalée récente, temporale, avec hyperesthésie du cuir chevelu, claudication de la mâchoire et syndrome inflammatoire évoque une maladie de Horton (artérite à cellules géantes). C’est une urgence en raison du risque de cécité : corticothérapie sans attendre la biopsie de l’artère temporale, qui confirme le diagnostic.",
    CEN, saisie=unique("+Maladie de Horton", "Algie vasculaire de la face", "Névralgie du trijumeau", "Dysfonction temporo-mandibulaire")))
C(Carte("mig-ov4-sin1", "099-09", "maladies", "Douleur sous-orbitaire unilatérale majorée tête penchée après un rhume : sinusite maxillaire", "unique", 4,
    "Rhume récent, douleur sous-orbitaire unilatérale, majorée tête penchée : diagnostic ?",
    ["Sinusite maxillaire aiguë"],
    ["Douleur unilatérale", "Majoration en antéflexion"],
    "Siège sous-orbitaire",
    "Une sinusite maxillaire aiguë est évoquée devant une douleur sous-orbitaire unilatérale, pulsatile, majorée tête penchée en avant, au décours d’une rhinopharyngite. L’origine bactérienne est probable si la douleur persiste ou s’aggrave malgré 48 heures de traitement symptomatique, avec rhinorrhée purulente du même côté. Une sinusite maxillaire unilatérale sans contexte infectieux fait rechercher une origine dentaire.",
    ORL, saisie=unique("+Sinusite maxillaire aiguë", "Rhinopharyngite simple", "Névralgie du trijumeau", "Algie vasculaire de la face")))
C(Carte("mig-ov4-atm1", "099-10", "maladies", "Douleur préauriculaire, craquements, ouverture buccale limitée : dysfonction temporo-mandibulaire", "unique", 6,
    "Douleur préauriculaire, craquements, ouverture buccale limitée, tympan normal : diagnostic ?",
    ["Dysfonction temporo-mandibulaire"],
    ["Otalgie réflexe", "Bruxisme fréquent"],
    "Craquements articulaires",
    "Une douleur préauriculaire irradiant vers l’oreille, majorée par la mastication, avec craquements ou ressauts articulaires, ouverture buccale limitée ou déviée et otoscopie normale évoque une dysfonction de l’articulation temporo-mandibulaire, cause fréquente d’otalgie réflexe (bruxisme, troubles de l’occlusion). Le traitement est d’abord conservateur : alimentation molle, antalgiques, gouttière occlusale.",
    ORL, saisie=unique("+Dysfonction temporo-mandibulaire", "Otite moyenne aiguë", "Névralgie du nerf glossopharyngien", "Otite externe")))
C(Carte("mig-ov4-preg1", "099-16", "medicaments", "Migraine avec aura : contraception œstroprogestative contre-indiquée", "unique", 7,
    "Migraine avec aura, demande de pilule : méthode à proscrire ?",
    ["Œstroprogestatif"],
    ["Risque d’accident vasculaire", "Aura"],
    "Risque d’infarctus cérébral",
    "La migraine avec aura contre-indique les contraceptifs œstroprogestatifs, qui augmentent le risque d’infarctus cérébral, surtout avec le tabac. Les méthodes sans œstrogène restent possibles : microprogestatif, implant, dispositif intra-utérin au cuivre ou au lévonorgestrel. Dans la migraine sans aura, l’œstroprogestatif est possible en l’absence d’autre facteur de risque vasculaire.",
    SFEMC, saisie=unique("+Œstroprogestatif", "Microprogestatif", "Dispositif intra-utérin au cuivre", "Implant progestatif")))
C(Carte("mig-ov4-crise1", "099-15", "medicaments", "Triptan : à prendre au début de la céphalée, pas pendant l’aura", "unique", 5,
    "Migraine avec aura, sumatriptan pris dès l’aura, inefficace : moment de prise ?",
    ["Dès le début de la céphalée"],
    ["Triptan inefficace pendant l’aura", "Prise précoce"],
    "Prise trop précoce",
    "Les triptans sont inefficaces s’ils sont pris pendant l’aura : il faut les prendre dès le début de la céphalée, quand elle est encore légère. Ils sont limités à 2 prises par 24 heures et à moins de 10 jours par mois (risque d’abus médicamenteux), et contre-indiqués en cas de maladie vasculaire.",
    SFEMC, saisie=unique("+Dès le début de la céphalée", "Dès les prodromes de la veille", "Après deux heures de douleur", "Pendant l’aura, à double dose")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-099-01", "099-03", "signes", "Céphalées primaires", "unique", 5,
    "Migraine sans aura : combien de crises faut-il pour le diagnostic ?",
    ["5"],
    ["Critères ICHD-3", "Durée 4 à 72 heures"],
    "Nombre",
    "5 crises répondant aux critères pour la migraine sans aura, 2 pour la migraine avec aura.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+5", "1", "2", "20")))
C(Carte("v70-099-02", "099-05", "medicaments", "Algie vasculaire", "unique", 5,
    "Crise d’algie vasculaire : triptan de choix ?",
    ["Sumatriptan injectable"],
    ["Voie sous-cutanée", "Action en 10 minutes"],
    "Traitement",
    "Sumatriptan 6 mg SC, 2 injections par jour au maximum, ou oxygène à haut débit.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+Sumatriptan injectable", "Zolmitriptan oral", "Naratriptan oral", "Almotriptan oral")))
C(Carte("v70-099-03", "099-05", "signes", "Algie vasculaire", "unique", 5,
    "Algie vasculaire : quels signes du même côté que la douleur ?",
    ["Larmoiement, rhinorrhée"],
    ["Dysautonomie", "Myosis possible"],
    "Sémiologie",
    "Injection conjonctivale, larmoiement, obstruction nasale, ptosis et myosis accompagnent la crise.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+Larmoiement, rhinorrhée", "Vésicules, fièvre", "Surdité, vertige", "Trismus, ganglion")))
C(Carte("v70-099-04", "099-11", "imagerie", "Douleurs faciales", "unique", 5,
    "Névralgie du trijumeau avec hypoesthésie : pourquoi une IRM ?",
    ["Forme secondaire"],
    ["SEP", "Neurinome"],
    "Imagerie",
    "Un déficit sensitif, un âge jeune ou une atteinte V1 isolée évoquent une forme symptomatique : SEP, tumeur de l’angle.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Forme secondaire", "Contrôle esthétique", "Suivi du traitement", "Recherche de sinusite")))
C(Carte("v70-099-05", "099-16", "sante-publique", "Migraine", "unique", 4,
    "Outil simple à remettre à un migraineux pour suivre ses crises ?",
    ["Agenda des céphalées"],
    ["Dates et prises notées", "Facteurs déclenchants"],
    "Santé publique",
    "L’agenda mesure fréquence, intensité et prises : il dépiste l’abus médicamenteux et guide le traitement de fond.",
    ("SFEMC · Recommandations migraine de l’adulte (2021)", "https://doi.org/10.1016/j.neurol.2021.07.006"), saisie=unique("+Agenda des céphalées", "Podomètre", "Holter", "Carnet alimentaire")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-099-06", "099-09", "signes", "Algies de la face", "unique", 4,
    "Douleur en décharge à la joue déclenchée par le rasage : quel diagnostic ?",
    ["Névralgie du trijumeau"],
    ["Zone gâchette", "Carbamazépine"],
    "Sémiologie",
    "Décharges de quelques secondes, zone gâchette, V2-V3.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Névralgie du trijumeau", "Sinusite maxillaire aiguë", "Pulpite dentaire", "Algie vasculaire de la face")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-099-07", "099-03", "seuils", "Migraine", "unique", 5,
    "Migraine avec aura : combien de crises suffisent au diagnostic ?",
    ["2"],
    ["Critères internationaux", "Aura typique réversible"],
    "Nombre",
    "2 crises avec aura, 5 crises sans aura.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+2", "1", "5", "10")))
C(Carte("v70-099-08", "099-07", "signes", "Céphalée de tension", "unique", 4,
    "Céphalée de tension : quelle douleur trouve-t-on à la palpation du crâne ?",
    ["Muscles péricrâniens"],
    ["Trapèzes et temporaux", "Pression en casque"],
    "Sémiologie",
    "Trapèzes, temporaux et masséters sont sensibles à la palpation.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+Muscles péricrâniens", "Artère temporale", "Globe oculaire", "Sinus frontaux")))
C(Carte("v70-099-09", "099-09", "maladies", "Douleurs de la face", "unique", 5,
    "Claquement et douleur devant l’oreille en mâchant : quelle structure souffre ?",
    ["Articulation temporomandibulaire"],
    ["Limitation de l’ouverture", "Bruxisme"],
    "Anatomie",
    "Dysfonction de l’appareil manducateur : repos, gouttière, kinésithérapie.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Articulation temporomandibulaire", "Parotide", "Oreille moyenne", "Sinus maxillaire")))
C(Carte("v70-099-10", "099-14", "medicaments", "Migraine de l’enfant", "unique", 5,
    "Crise de migraine de l’enfant : quel médicament en première intention ?",
    ["Ibuprofène"],
    ["10 mg/kg", "Dès le début"],
    "Traitement",
    "Le paracétamol est une alternative ; sumatriptan nasal à partir de 12 ans.",
    ("SFEMC · Recommandations migraine de l’adulte (2021)", "https://doi.org/10.1016/j.neurol.2021.07.006"), saisie=unique("+Ibuprofène", "Sumatriptan", "Aspirine", "Codéine")))
C(Carte("v70-099-11", "099-16", "prises-en-charge", "Migraine", "unique", 4,
    "Migraine survenant surtout le week-end : quel déclencheur corriger ?",
    ["Lever trop tardif"],
    ["Changement de rythme", "Sevrage en caféine"],
    "Prise en charge",
    "Garder les mêmes heures de lever et de repas réduit les crises du week-end.",
    ("SFEMC · Recommandations migraine de l’adulte (2021)", "https://doi.org/10.1016/j.neurol.2021.07.006"), saisie=unique("+Lever trop tardif", "Excès d’eau", "Lumière naturelle", "Bruit de la ville")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-099-12", "099-13", "signes", "Céphalée par abus médicamenteux", "unique", 6,
    "Quel outil permet de repérer l’abus d’antalgiques chez un migraineux ?",
    ["Agenda des crises"],
    ["Tenu au quotidien", "Nombre de prises"],
    "Sémiologie",
    "Il note jours de céphalée et jours de prise.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+Agenda des crises", "Scanner cérébral", "Électroencéphalogramme", "Test de Fagerström")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-099-13", "099-03", "signes", "Céphalée primaire", "unique", 7,
    "Migraine : quels deux signes neurosensoriels accompagnent la crise ?",
    ["Photophobie et phonophobie"],
    ["Besoin de s’isoler", "Nausées possibles"],
    "Sémiologie",
    "Ils suffisent même sans vomissement.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+Photophobie et phonophobie", "Ptosis et myosis", "Surdité et vertige", "Dysphagie et diplopie")))
C(Carte("v70-099-14", "099-05", "imagerie", "Algie vasculaire de la face", "unique", 7,
    "Première algie vasculaire de la face : quelle imagerie faire ?",
    ["IRM cérébrale"],
    ["Loge caverneuse et hypophyse", "Formes secondaires"],
    "Repère",
    "Une dissection carotidienne ou un adénome peuvent la mimer.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+IRM cérébrale", "Scanner du thorax", "Panoramique dentaire", "Aucune")))
C(Carte("v70-099-15", "099-07", "signes", "Céphalée de tension", "unique", 6,
    "Céphalée de tension : quel effet de l’activité physique ?",
    ["Aucune aggravation"],
    ["Pression bilatérale", "Contraire de la migraine"],
    "Sémiologie",
    "Monter un escalier ne la rend pas plus forte.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+Aucune aggravation", "Aggravation nette", "Vomissements", "Aura")))
C(Carte("v70-099-16", "099-09", "signes", "Algies de la face", "unique", 6,
    "Douleur d’une dent à la pression, « dent trop haute » : quelle atteinte ?",
    ["Desmodontite"],
    ["Nécrose pulpaire", "Percussion douloureuse"],
    "Sémiologie",
    "Elle peut évoluer vers un abcès.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Desmodontite", "Carie superficielle", "Gingivite", "Stomatite")))
C(Carte("v70-099-17", "099-16", "sante-publique", "Migraine", "unique", 6,
    "Migraineux : quelle erreur alimentaire déclenche souvent une crise ?",
    ["Saut de repas"],
    ["Hypoglycémie", "Journée sans pause"],
    "Santé publique",
    "Limiter alcool et manque de sommeil.",
    ("SFEMC · Recommandations migraine de l’adulte (2021)", "https://doi.org/10.1016/j.neurol.2021.07.006"), saisie=unique("+Saut de repas", "Verre d’eau", "Fruit frais", "Cuisson à la vapeur")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-099-18", "099-15", "medicaments", "Migraine", "unique", 7,
    "Triptan inefficace à la première prise : combien de crises tester avant l’échec ?",
    ["3 crises"],
    ["Ne pas redoubler pour la même crise", "Changer de triptan ensuite"],
    "Nombre",
    "Sur 2 crises sur 3 au moins, avec un bon horaire de prise.",
    ("SFEMC · Recommandations migraine de l’adulte (2021)", "https://doi.org/10.1016/j.neurol.2021.07.006"), saisie=unique("+3 crises", "1 crise", "10 crises", "30 crises")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-099-19", "099-14", "prises-en-charge", "Migraine", "unique", 7,
    "Migraine : après combien de temps sans effet reprendre un triptan ?",
    ["Pas pour la même crise"],
    ["Échec de la première prise", "Récidive : reprise après 2 heures"],
    "Prise en charge",
    "Associer ensuite un AINS.",
    ("SFEMC · Recommandations migraine de l’adulte (2021)", "https://doi.org/10.1016/j.neurol.2021.07.006"), saisie=unique("+Pas pour la même crise", "Après 15 minutes", "Après 30 minutes", "Au réveil le jour même")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-099-20", "099-01", "sante-publique", "Céphalées", "unique", 7,
    "Migraine : quelle part des adultes ?",
    ["≈ 12 à 15 %"],
    ["Trois femmes pour un homme", "Pic 30-40 ans"],
    "Santé publique",
    "Souvent sous-diagnostiquée.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+≈ 12 à 15 %", "≈ 1 %", "≈ 80 %", "≈ 30 %")))
C(Carte("v70-099-21", "099-01", "sante-publique", "Céphalées", "unique", 7,
    "Algie vasculaire de la face : quel rapport hommes/femmes ?",
    ["Hommes 3 à 4 fois plus"],
    ["Fumeurs", "1 pour 1 000"],
    "Santé publique",
    "Début vers 30 ans.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+Hommes 3 à 4 fois plus", "Femmes 3 fois plus", "Autant", "Hommes 50 fois plus")))
C(Carte("v70-099-22", "099-02", "mecanismes", "Migraine", "unique", 7,
    "Quelle onde électrique lente explique l’aura migraineuse ?",
    ["Dépression corticale envahissante"],
    ["3 mm par minute", "Occipital vers l’avant"],
    "Mécanisme",
    "CGRP ensuite.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+Dépression corticale envahissante", "Embolie", "Décharge épileptique", "Vasospasme durable")))
C(Carte("v71-099-01", "099-04", "prises-en-charge", "Aura atypique", "unique", 7,
    "Trouble visuel brutal, d’emblée complet, chez un migraineux : quelle attitude ?",
    ["Explorer comme un AIT"],
    ["Pas de marche progressive", "Imagerie"],
    "Attitude",
    "Une aura s’installe en plusieurs minutes. Un début soudain et maximal est vasculaire jusqu’à preuve du contraire.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+Explorer comme un AIT", "Rassurer sans examen", "Doubler le triptan", "Attendre la céphalée")))
C(Carte("v71-099-02", "099-09", "maladies", "Carie profonde", "unique", 3,
    "Quelle inflammation suit une carie profonde ?",
    ["Pulpite"],
    ["Douleur la nuit", "Sensible au chaud"],
    "Inflammation",
    "Sans soin, la pulpe meurt et l’infection gagne l’apex.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Pulpite", "Gingivite", "Parodontite", "Glossite")))
C(Carte("v71-099-03", "099-09", "maladies", "Rhume et molaires", "unique", 3,
    "Quelle infection fait mal aux molaires supérieures après un rhume ?",
    ["Sinusite maxillaire aiguë"],
    ["Pire en se penchant", "Mouchage purulent"],
    "Infection",
    "Sept jours d’évolution ou une double aggravation orientent vers une bactérie.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Sinusite maxillaire aiguë", "Otite externe", "Parotidite", "Pharyngite")))
C(Carte("v71-099-04", "099-09", "maladies", "Carbamazépine", "unique", 4,
    "Quelle douleur faciale la carbamazépine soulage-t-elle ?",
    ["Névralgie du trijumeau"],
    ["Éclairs brefs", "Zone gâchette"],
    "Douleur",
    "Un examen sensitif anormal fait chercher une SEP ou une tumeur.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Névralgie du trijumeau", "Migraine", "Algie vasculaire", "Céphalée de tension")))
C(Carte("v71-099-05", "099-09", "mecanismes", "Dents serrées", "unique", 4,
    "Quelle articulation le bruxisme fait-il souffrir ?",
    ["Articulation temporomandibulaire"],
    ["Craquement en bâillant", "Gouttière la nuit"],
    "Articulation",
    "La douleur peut imiter une otalgie.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Articulation temporomandibulaire", "Articulation atlanto-axoïdienne", "Articulation sterno-claviculaire", "Articulation alvéolo-dentaire")))
C(Carte("v71-099-06", "099-09", "maladies", "Dent trop haute", "unique", 6,
    "Quelle inflammation touche le ligament autour de la racine dentaire ?",
    ["Desmodontite"],
    ["Percussion axiale douloureuse", "Aggravée par le chaud"],
    "Inflammation",
    "Elle précède souvent l’abcès de l’apex.",
    ("Collège français d’ORL · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Desmodontite", "Pulpite", "Gingivite", "Glossite")))
C(Carte("v71-099-07", "099-08", "maladies", "Il marche de long en large", "unique", 2,
    "Agité, œil rouge qui pleure, crises à heure fixe la nuit : quelle céphalée ?",
    ["Algie vasculaire de la face"],
    ["Oxygène pur", "Homme jeune fumeur"],
    "Céphalée",
    "L’oxygène au masque calme la crise.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Algie vasculaire de la face", "Migraine sans aura", "Névralgie du trijumeau", "Céphalée de tension")))
C(Carte("v71-099-08", "099-08", "imagerie", "Décharges et zone gâchette", "unique", 3,
    "Décharges électriques de la joue en se brossant les dents : quelle imagerie prévoir ?",
    ["IRM cérébrale"],
    ["Conflit vasculonerveux", "Sclérose en plaques"],
    "Imagerie",
    "Elle cherche une cause secondaire.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+IRM cérébrale", "Panoramique dentaire", "Radiographie des sinus", "Scanner du rachis cervical")))
C(Carte("v71-099-09", "099-08", "maladies", "Le cuir chevelu fait mal", "unique", 2,
    "Artère temporale indurée, vue qui baisse à 74 ans : quelle maladie ?",
    ["Maladie de Horton"],
    ["Prednisone immédiate", "VS haute"],
    "Maladie",
    "Elle peut rendre aveugle en quelques heures.",
    ("Collège des enseignants de neurologie · Référentiel", "https://www.cen-neurologie.fr"), saisie=unique("+Maladie de Horton", "Migraine à début tardif", "Glaucome chronique", "Névralgie d’Arnold")))
C(Carte("v71-099-10", "099-03", "prises-en-charge", "Ne rien prescrire", "unique", 1,
    "Migraineuse suivie, crise habituelle, neurologie normale : quel bilan ?",
    ["Pas d’examen"],
    ["Interrogatoire suffisant", "Critères remplis"],
    "Bilan",
    "Une crise inhabituelle ferait changer d’avis.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+Pas d’examen", "Électroencéphalogramme de veille", "Scanner cérébral", "Radiographie des sinus")))
C(Carte("v71-099-11", "099-03", "scores", "Le livre des maux de tête", "unique", 2,
    "Société internationale des céphalées : quel outil fixe les critères ?",
    ["ICHD-3"],
    ["Critères par type", "Usage mondial"],
    "Outil",
    "MIDAS et HIT-6 mesurent le retentissement, pas le diagnostic.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+ICHD-3", "Échelle HIT-6", "Classification DSM-5", "Score MIDAS")))
C(Carte("v71-099-12", "099-03", "imagerie", "Du sang qui brille", "unique", 1,
    "Suspicion d’hémorragie méningée : quelle imagerie d’abord ?",
    ["Scanner cérébral sans injection"],
    ["Hyperdensité spontanée", "Réalisable en minutes"],
    "Imagerie",
    "Sa sensibilité est maximale dans les six premières heures.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+Scanner cérébral sans injection", "IRM médullaire avec gadolinium", "Doppler transcrânien", "Artériographie d’emblée")))
C(Carte("v71-099-13", "099-03", "seuils", "Des crises à compter", "unique", 2,
    "Algie vasculaire de la face : combien de crises pour le diagnostic ?",
    ["5"],
    ["Douleur orbitaire", "Signes autonomiques"],
    "Nombre",
    "Chaque crise dure de 15 à 180 minutes.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+5", "3", "8", "12")))
C(Carte("v71-099-14", "099-03", "seuils", "Quatre critères, pas tous", "unique", 3,
    "Douleur migraineuse : combien de caractères exigés parmi les quatre du critère C ?",
    ["2"],
    ["Pulsatile, unilatérale", "Aggravée par l’effort"],
    "Nombre",
    "Pulsatile, unilatérale, modérée à sévère, aggravée par l’activité.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+2", "1", "3", "6")))
C(Carte("v71-099-15", "099-03", "signes", "La chambre noire et muette", "unique", 1,
    "Pourquoi le migraineux s’isole-t-il dans le noir et le silence ?",
    ["Photophobie et phonophobie"],
    ["Gêne sensorielle", "Associées ou nausées"],
    "Symptômes",
    "Elles comptent parmi les critères de la migraine sans aura.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+Photophobie et phonophobie", "Vertige et acouphènes", "Diplopie et surdité", "Osmophobie seule")))
C(Carte("v71-099-16", "099-07", "signes", "Le casque trop serré", "unique", 1,
    "Stress et posture figée : quelle structure contractée entretient la céphalée de tension ?",
    ["Muscles péricrâniens"],
    ["Tempes et nuque", "Sensibles à la pression"],
    "Structure",
    "Leur sensibilité à la palpation définit une sous-forme.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+Muscles péricrâniens", "Artères temporales superficielles", "Sinus veineux", "Nerfs occipitaux")))
C(Carte("v71-099-17", "099-07", "signes", "Monter l’escalier sans crainte", "unique", 2,
    "Effort de routine pendant une céphalée de tension : quel effet sur la douleur ?",
    ["Aucune aggravation"],
    ["Différence avec la migraine", "Activité poursuivie"],
    "Effet",
    "La migraine, elle, s’aggrave à la marche ou aux escaliers.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+Aucune aggravation", "Douleur devenant pulsatile", "Vomissements en jet", "Douleur doublée en intensité")))
C(Carte("v71-099-18", "099-14", "seuils", "Laisser agir", "unique", 1,
    "Métoprolol contre la migraine : quand juger de son effet ?",
    ["3 mois"],
    ["Dose efficace atteinte", "Baisse de moitié des crises"],
    "Délai",
    "On espère moitié moins de crises.",
    ("SFEMC · Recommandations migraine de l’adulte (2021)", "https://doi.org/10.1016/j.neurol.2021.07.006"), saisie=unique("+3 mois", "3 jours", "2 semaines", "2 ans")))
C(Carte("v71-099-19", "099-14", "medicaments", "Une piqûre par mois", "unique", 2,
    "Migraine : quelle injection mensuelle prévient les crises après deux échecs ?",
    ["Anticorps anti-CGRP"],
    ["Prescription par un neurologue", "Érénumab"],
    "Classe",
    "L’érénumab en fait partie.",
    ("SFEMC · Recommandations migraine de l’adulte (2021)", "https://doi.org/10.1016/j.neurol.2021.07.006"), saisie=unique("+Anticorps anti-CGRP", "Anticorps anti-TNF alpha", "Interféron bêta", "Corticoïde retard")))
C(Carte("v71-099-20", "099-14", "seuils", "Le remède qui entretient", "unique", 2,
    "Céphalée quotidienne par surconsommation : quel seuil pour les triptans ?",
    ["Au moins 10 jours par mois"],
    ["Depuis plus de trois mois", "Sevrage"],
    "Seuil",
    "Le sevrage est le traitement.",
    ("SFEMC · Recommandations migraine de l’adulte (2021)", "https://doi.org/10.1016/j.neurol.2021.07.006"), saisie=unique("+Au moins 10 jours par mois", "Au moins 2 jours par mois", "Au moins 5", "Au moins 25")))
C(Carte("v71-099-21", "099-14", "medicaments", "Un comprimé sans effet", "unique", 2,
    "Triptan inefficace à deux heures : une seconde prise est-elle utile ?",
    ["Pas pour la même crise"],
    ["Utile si récidive", "Tester trois crises"],
    "Réponse",
    "Elle est utile si la douleur revient après succès.",
    ("SFEMC · Recommandations migraine de l’adulte (2021)", "https://doi.org/10.1016/j.neurol.2021.07.006"), saisie=unique("+Pas pour la même crise", "Oui, à dose double", "Oui, toutes les heures", "Seulement par voie nasale")))
C(Carte("v71-099-22", "099-14", "medicaments", "Chaque jour, au long cours", "unique", 1,
    "Propranolol quotidien contre la migraine : dans quelle situation ?",
    ["Crises fréquentes ou invalidantes"],
    ["Agenda tenu trois mois", "Qualité de vie"],
    "Situation",
    "L’agenda des crises aide à le décider.",
    ("SFEMC · Recommandations migraine de l’adulte (2021)", "https://doi.org/10.1016/j.neurol.2021.07.006"), saisie=unique("+Crises fréquentes ou invalidantes", "Première crise de la vie", "Aura visuelle isolée", "Céphalée fébrile")))
C(Carte("v71-099-23", "099-15", "medicaments", "Attendre que la tête fasse mal", "unique", 2,
    "Zigzags lumineux puis migraine : à quel moment avaler le triptan ?",
    ["Dès le début de la céphalée"],
    ["Inefficace pendant l’aura", "Pas plus de 8 jours par mois"],
    "Moment",
    "Pris pendant l’aura, il est inefficace.",
    ("SFEMC · Recommandations migraine de l’adulte (2021)", "https://doi.org/10.1016/j.neurol.2021.07.006"), saisie=unique("+Dès le début de la céphalée", "Dès les premiers zigzags", "Le lendemain", "Avant de dormir chaque soir")))
C(Carte("v71-099-24", "099-15", "medicaments", "Ne pas renoncer trop vite", "unique", 2,
    "Sumatriptan décevant une fois : sur combien d’essais juger avant d’en changer ?",
    ["3 crises"],
    ["Même dose", "Autre triptan ensuite"],
    "Nombre",
    "Un autre triptan peut ensuite réussir.",
    ("SFEMC · Recommandations migraine de l’adulte (2021)", "https://doi.org/10.1016/j.neurol.2021.07.006"), saisie=unique("+3 crises", "1 crise", "10 crises", "20 crises")))
C(Carte("v71-099-25", "099-05", "imagerie", "Écarter une imitation", "unique", 2,
    "Toute première algie vasculaire : quel examen écarte une cause secondaire ?",
    ["IRM cérébrale"],
    ["Hypophyse, sinus caverneux", "Angio-IRM associée"],
    "Examen",
    "Il recherche une lésion de l’hypophyse ou du sinus caverneux.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+IRM cérébrale", "Radiographie des sinus", "Scanner des sinus sans injection", "Ponction lombaire")))
C(Carte("v71-099-26", "099-05", "medicaments", "Une piqûre qui délivre", "unique", 1,
    "Douleur orbitaire atroce avec larmoiement : quel traitement calme la crise en dix minutes ?",
    ["Sumatriptan injectable"],
    ["Six milligrammes sous-cutanés", "Coronaropathie : non"],
    "Traitement",
    "Une maladie coronarienne le contre-indique.",
    ("IHS · ICHD-3, classification internationale des céphalées (2018)", "https://doi.org/10.1177/0333102417738202"), saisie=unique("+Sumatriptan injectable", "Paracétamol oral", "Vérapamil", "Ibuprofène en suppositoire")))
