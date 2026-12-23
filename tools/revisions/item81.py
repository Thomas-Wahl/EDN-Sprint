"""Item 81 · Altération chronique de la vision."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

DMLA = ("Assurance Maladie · DMLA", "https://www.ameli.fr/assure/sante/themes/dmla/comprendre-dmla")
CATA = ("Assurance Maladie · Cataracte", "https://www.ameli.fr/assure/sante/themes/cataracte/comprendre-cataracte")
GLAU = ("Assurance Maladie · Glaucome", "https://www.ameli.fr/assure/sante/themes/glaucome/comprendre-glaucome")

LOT = Lot(items=[81], theme={81: "ophtalmo"}, icone={81: "eye"}, etiquette={81: "Vision"})
C = LOT.cartes.append

C(Carte("vis-causes", "81-01", "etiologies", "Causes de baisse chronique de la vision", "match", 3,
    "Associe chaque cause de baisse visuelle chronique à son atteinte.",
    ["Cataracte : cristallin ; DMLA : macula ; glaucome : nerf optique ; rétinopathie diabétique : rétine"],
    ["Sujet âgé", "Fond d’œil et OCT"],
    "Étiologies",
    "Cataracte (opacification du cristallin), DMLA (macula), glaucome chronique (nerf optique), rétinopathie diabétique (rétine).",
    DMLA, saisie=appariement(("Cataracte", "Opacification du cristallin"), ("DMLA", "Atteinte de la macula"),
                             ("Glaucome chronique", "Neuropathie optique"))))
C(Carte("vis-cataracte", "81-09", "maladies", "Cataracte", "diagnosis", 2,
    "Baisse visuelle progressive, éblouissement, myopie d’indice chez un sujet âgé : diagnostic ?",
    ["Cataracte"],
    ["Opacification du cristallin", "Lecture paradoxalement améliorée", "Chirurgie efficace"],
    "Cristallin",
    "La cataracte est l’opacification du cristallin ; le traitement est chirurgical (phacoémulsification avec implant).",
    CATA, precisions=[P("Traitement ?", ["Chirurgie", "Phacoémulsification", "Chirurgie avec implant"])]))
C(Carte("vis-corticoides", "81-09", "etiologies", "Cataracte cortisonique", "recall", 4,
    "Quel traitement au long cours favorise la cataracte ?",
    ["Corticoïdes", "Corticothérapie", "Corticothérapie prolongée"],
    ["Cataracte sous-capsulaire postérieure", "Aussi le glaucome"],
    "Iatrogène",
    "La corticothérapie prolongée favorise la cataracte sous-capsulaire postérieure et le glaucome.",
    CATA))
C(Carte("vis-dmla", "81-06", "maladies", "Dégénérescence maculaire liée à l’âge", "diagnosis", 2,
    "Après 50 ans, baisse de vision centrale et lignes droites déformées : diagnostic ?",
    ["DMLA", "Dégénérescence maculaire liée à l’âge"],
    ["Métamorphopsies", "Scotome central", "Grille d’Amsler"],
    "Macula",
    "La DMLA atteint la macula : métamorphopsies, scotome central ; la vision périphérique est conservée.",
    DMLA, precisions=[P("Test d’autosurveillance ?", ["Grille d’Amsler", "Amsler"])]))
C(Carte("vis-dmla-formes", "81-06", "prises-en-charge", "DMLA exsudative", "recall", 5,
    "DMLA exsudative (néovasculaire) : quel traitement ?",
    ["Anti-VEGF", "IVT d’anti-VEGF", "Injections intravitréennes d’anti-VEGF"],
    ["Urgence si métamorphopsies récentes", "OCT", "Forme atrophique sans traitement curatif"],
    "Néovaisseaux choroïdiens",
    "La DMLA exsudative se traite en urgence par injections intravitréennes d’anti-VEGF ; la forme atrophique n’a pas de traitement curatif.",
    DMLA, precisions=[P("Voie d’administration ?", saisie=unique("+Intravitréenne", "Intraveineuse", "Orale")), P("Examen d’imagerie maculaire clé ?", ["OCT", "Tomographie par cohérence optique"])]))
C(Carte("vis-glaucome", "81-01", "maladies", "Glaucome primitif à angle ouvert", "diagnosis", 3,
    "Neuropathie optique progressive, asymptomatique, avec atteinte du champ visuel : diagnostic ?",
    ["Glaucome chronique", "Glaucome primitif à angle ouvert", "Glaucome"],
    ["Excavation papillaire", "Hypertonie oculaire fréquente", "Vision centrale conservée longtemps"],
    "Nerf optique",
    "Le glaucome chronique à angle ouvert est une neuropathie optique silencieuse ; dépistage par tonométrie et fond d’œil après 40 ans.",
    GLAU, precisions=[P("Traitement de première intention ?", ["Collyre hypotonisant", "Prostaglandine en collyre",
                                                                "Analogue des prostaglandines", "Collyre"])]))
C(Carte("vis-pio", "81-01", "seuils", "Pression intraoculaire normale ≤ 21 mmHg", "value", 4,
    "Limite supérieure habituelle de la pression intraoculaire normale ?",
    ["21 mmHg"],
    ["Mesurée par tonométrie", "Facteur de risque de glaucome"],
    "Tonométrie",
    "La pression intraoculaire normale est ≤ 21 mmHg ; l’hypertonie est un facteur de risque de glaucome.",
    GLAU, saisie=curseur("Pression intraoculaire", 21, 10, 40, 1, "mmHg")))
C(Carte("vis-rpm", "81-03", "signes", "Réflexe photomoteur", "single", 5,
    "Œil droit éclairé : pupille gauche se contracte, pas la droite. Où est la lésion ?",
    ["Voie efférente droite", "Nerf oculomoteur droit (III)"],
    ["Réflexe consensuel", "Constriction directe absente"],
    "Arc réflexe",
    "Si le consensuel est conservé mais le direct aboli du même côté, la voie afférente fonctionne : l’atteinte est efférente (III) de l’œil droit.",
    DMLA, saisie=unique("+Voie efférente droite", "Nerf optique droit", "Nerf optique gauche (II)")))
C(Carte("vis-diabete", "81-01", "prises-en-charge", "Dépistage de la rétinopathie diabétique", "recall", 3,
    "Diabétique sans rétinopathie : rythme du dépistage par rétinographie ?",
    ["Tous les 1 à 2 ans", "Tous les ans", "Tous les deux ans"],
    ["Rétinographie non mydriatique", "Annuel si déséquilibre"],
    "Dépistage",
    "Rétinographie tous les ans (tous les 2 ans si diabète équilibré sans rétinopathie).",
    DMLA, saisie=unique("+Tous les 1 à 2 ans", "Tous les 5 ans", "Seulement en cas de symptôme")))
C(Carte("vis-presbytie", "81-01", "maladies", "Presbytie", "diagnosis", 1,
    "Difficulté à lire de près apparaissant vers {42-50} ans : diagnostic ?",
    ["Presbytie"],
    ["Perte d’accommodation", "Lunettes de lecture", "Physiologique"],
    "Accommodation",
    "La presbytie est la perte physiologique de l’accommodation avec l’âge.",
    CATA))

COF = ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr")

C(Carte("vis2-macula", "81-02", "signes", "Syndrome maculaire", "multi", 2,
    "Signes d’un syndrome maculaire ?",
    ["Baisse d’acuité surtout de près, métamorphopsies, scotome central"],
    ["Autotest", "OCT"],
    "Lignes déformées",
    "Syndrome maculaire : baisse d’acuité visuelle prédominant de près, métamorphopsies (lignes droites déformées), scotome central, micropsies ou macropsies, dyschromatopsie. Dépistage et autosurveillance par la grille d’Amsler ; confirmation par fond d’œil, OCT et angiographie.",
    COF, saisie=multiple("+Métamorphopsies", "+Scotome central", "+Baisse d’acuité de près", "+Grille d’Amsler anormale", "Rétrécissement concentrique du champ visuel", "Halos colorés autour des lumières")))
C(Carte("vis2-rpm", "81-04", "signes", "Interpréter le réflexe photomoteur", "match", 3,
    "Associe chaque atteinte à son réflexe photomoteur.",
    ["Nerf optique : afférent ; III : efférent"],
    ["Déficit pupillaire afférent relatif", "Mydriase aréactive"],
    "Afférent ou efférent",
    "Atteinte du nerf optique droit (voie afférente) : éclairer l’œil droit ne contracte aucune pupille (direct droit et consensuel gauche abolis), éclairer l’œil gauche contracte les deux pupilles ; signe de Marcus Gunn au test alterné. Atteinte du III droit (voie efférente) : mydriase droite aréactive, réflexe direct droit et consensuel droit abolis, réflexes de l’œil gauche conservés.",
    COF, saisie=appariement(("Névrite optique droite", "Déficit pupillaire afférent relatif droit"), ("Paralysie du III droit", "Mydriase droite aréactive"), ("Cécité corticale", "Réflexes photomoteurs conservés"))))
C(Carte("vis2-examens", "81-05", "imagerie", "Examens complémentaires en ophtalmologie", "match", 2,
    "Associe chaque examen ophtalmologique à son indication.",
    ["OCT, angiographie, champ visuel, échographie B"],
    ["Néovaisseaux", "Milieux opaques"],
    "Indication",
    "OCT : analyse en coupe de la macula et des fibres du nerf optique (DMLA, œdème maculaire, glaucome). Angiographie à la fluorescéine ou au vert d’indocyanine : néovaisseaux, ischémie rétinienne. Champ visuel : glaucome, atteintes des voies optiques. Échographie en mode B : milieux opaques (cataracte dense, hémorragie du vitré) pour rechercher un décollement de rétine. Biométrie avant chirurgie de la cataracte.",
    COF, saisie=appariement(("OCT maculaire", "Œdème maculaire"), ("Angiographie à la fluorescéine", "Néovaisseaux choroïdiens"), ("Champ visuel", "Glaucome chronique"), ("Échographie en mode B", "Hémorragie du vitré"))))
C(Carte("vis2-dmla-epid", "81-07", "sante-publique", "Épidémiologie de la DMLA", "truefalse", 2,
    "Épidémiologie de la DMLA : vrai ou faux ?",
    ["Première cause de malvoyance après 50 ans ; âge, tabac, génétique"],
    ["Prévalence croissante avec l’âge", "Antécédents familiaux"],
    "Âge",
    "La DMLA est la première cause de malvoyance après 50 ans dans les pays industrialisés. Sa prévalence augmente avec l’âge (environ 1 % vers 50-55 ans, 25 % après 75 ans). Facteurs de risque : âge, tabac (principal facteur modifiable), facteurs génétiques (antécédents familiaux, polymorphisme du facteur H du complément), facteurs nutritionnels.",
    DMLA, saisie=vrai_faux("V C’est la première cause de malvoyance après 50 ans | C’est une cause rare de malvoyance après 50 ans", "V Le tabac est un facteur de risque | Le tabac est un facteur protecteur", "F Elle touche surtout l’enfant | Elle touche surtout le sujet âgé", "V Les antécédents familiaux comptent | Les antécédents familiaux sont sans importance")))
C(Carte("vis2-maculo", "81-08", "maladies", "Pathologies maculaires hors DMLA", "match", 3,
    "Associe chaque maculopathie à son traitement.",
    ["Membrane épirétinienne, trou maculaire, œdème maculaire"],
    ["Vitrectomie", "Anti-VEGF"],
    "Traitement",
    "Membrane épirétinienne : voile fibreux à la surface de la macula, métamorphopsies, chirurgie (vitrectomie et pelage) si gêne. Trou maculaire : scotome central, vitrectomie avec tamponnement par gaz. Œdème maculaire (diabète, occlusion veineuse, post-opératoire, uvéite) : traitement de la cause, anti-VEGF ou corticoïdes intravitréens.",
    COF, saisie=appariement(("Membrane épirétinienne gênante", "Vitrectomie avec pelage"), ("Trou maculaire", "Vitrectomie avec tamponnement gazeux"), ("Œdème maculaire diabétique", "Anti-VEGF intravitréens"))))
C(Carte("vis2-cata-epid", "81-10", "sante-publique", "Épidémiologie de la cataracte", "truefalse", 2,
    "Épidémiologie de la cataracte : vrai ou faux ?",
    ["Première cause de cécité réversible dans le monde ; chirurgie la plus fréquente"],
    ["Âge, corticoïdes, diabète", "UV, tabac"],
    "Fréquence",
    "La cataracte est la première cause de cécité dans le monde (cécité réversible par la chirurgie). En France, sa chirurgie est l’intervention la plus pratiquée (plus de 800 000 par an). Facteurs : âge (cataracte sénile quasi constante après 75 ans), corticoïdes, diabète, exposition aux UV, tabac, traumatisme, myopie forte, uvéite.",
    CATA, saisie=vrai_faux("V C’est la première cause de cécité dans le monde | C’est une cause rare de cécité dans le monde", "V Sa chirurgie est la plus fréquente en France | Sa chirurgie est rare en France", "F Elle est irréversible | Elle se traite par la chirurgie", "V Les corticoïdes la favorisent | Les corticoïdes protègent de la cataracte")))
C(Carte("vis2-medic", "81-11", "medicaments", "Médicaments toxiques pour la vision", "match", 2,
    "Associe chaque médicament à sa toxicité oculaire.",
    ["Corticoïdes, hydroxychloroquine, éthambutol, vigabatrin"],
    ["Surveillance ophtalmologique", "Maculopathie"],
    "Toxicité",
    "Corticoïdes (toutes voies) : cataracte sous-capsulaire postérieure et glaucome cortisonique. Hydroxychloroquine : maculopathie (dépistage par OCT et champ visuel). Éthambutol : névrite optique rétrobulbaire (dyschromatopsie rouge-vert). Amiodarone : dépôts cornéens, neuropathie optique. Vigabatrin : rétrécissement du champ visuel. Topiques anticholinergiques : glaucome par fermeture de l’angle.",
    COF, saisie=appariement(("Corticoïdes", "Cataracte sous-capsulaire postérieure"), ("Hydroxychloroquine", "Maculopathie"), ("Éthambutol", "Névrite optique rétrobulbaire"), ("Vigabatrin", "Rétrécissement du champ visuel"))))

LOT.combos += [
    ("Pourquoi ça baisse", ["vis-causes", "vis-cataracte", "vis-corticoides"]),
    ("La macula", ["vis-dmla", "vis-dmla-formes"]),
    ("Le nerf optique", ["vis-glaucome", "vis-pio", "vis-rpm"]),
    ("Vue de près, vue diabétique", ["vis-presbytie", "vis-diabete"]),
]

# --- variantes 2026-12 ---
C(Carte("vis-v-rpm-mydriase", "081-03", "signes", "Mydriase aréactive", "single", 6,
    "Œil droit : mydriase, réflexe photomoteur direct et consensuel abolis, vision normale. Atteinte ?",
    ["Voie efférente parasympathique droite"],
    ["Nerf moteur oculaire", "Vision conservée", "Œil gauche normal"],
    "Arc réflexe",
    "Le réflexe photomoteur emprunte une voie afférente (nerf optique) et une voie efférente parasympathique (III). Une atteinte efférente droite donne une mydriase droite aréactive, direct et consensuel abolis à droite, alors que l’éclairage de l’œil droit contracte la pupille gauche. Une atteinte afférente (nerf optique) donne des pupilles égales avec déficit pupillaire afférent relatif.",
    COF, saisie=unique("+Voie efférente droite (III)", "Nerf optique droit (voie afférente)", "Chiasma optique", "Cortex occipital")))
C(Carte("vis-v-dpar", "081-03", "signes", "Déficit pupillaire afférent relatif", "single", 6,
    "Test de l’éclairage alterné : la pupille droite se dilate à l’éclairement. Atteinte ?",
    ["Nerf optique droit (voie afférente)"],
    ["Signe de Marcus Gunn", "Voie afférente", "Pupilles égales au repos"],
    "Éclairage alterné",
    "Le déficit pupillaire afférent relatif (signe de Marcus Gunn) traduit une atteinte de la voie afférente : lors du passage de la lumière de l’œil sain à l’œil atteint, les deux pupilles se dilatent. Causes : névrite optique, neuropathie ischémique, décollement de rétine étendu. Les pupilles restent de taille égale au repos.",
    COF, saisie=unique("+Nerf optique droit", "Nerf oculomoteur droit", "Voie sympathique droite", "Iris droit")))
C(Carte("vis-v2-rpm-afferent", "081-04", "signes", "Atteinte afférente du réflexe photomoteur", "single", 6,
    "Œil gauche aveugle par névrite optique : éclairé, quelle réponse pupillaire ?",
    ["Aucune pupille ne se contracte"],
    ["Nerf optique", "Consensuel", "Afférence"],
    "Voie afférente",
    "Une atteinte de la voie afférente (nerf optique) d’un œil abolit le réflexe direct de cet œil et le consensuel de l’autre œil quand on l’éclaire ; éclairer l’œil sain fait contracter les deux pupilles. Les pupilles restent de taille égale au repos. Une atteinte efférente (III) donne une mydriase homolatérale.",
    COF, saisie=unique("+Aucune pupille ne se contracte", "Les deux pupilles se contractent", "Mydriase gauche permanente", "Pupille gauche contractée, droite non")))
C(Carte("vis-v2-rpm-efferent", "081-04", "signes", "Atteinte efférente du réflexe photomoteur", "truefalse", 6,
    "Paralysie du III droit et réflexe photomoteur : vrai ou faux ?",
    ["Mydriase droite aréflexique, consensuel gauche conservé"],
    ["Parasympathique", "Anisocorie", "Efférence"],
    "Voie efférente",
    "Une atteinte efférente (III, fibres parasympathiques) droite donne une mydriase droite : le réflexe direct droit et le consensuel droit (éclairage à gauche) sont abolis, alors que la pupille gauche se contracte quand on éclaire l’un ou l’autre œil. Une mydriase avec paralysie du III douloureuse fait craindre un anévrisme.",
    COF, saisie=vrai_faux("V Éclairer l’œil droit fait contracter la pupille gauche | Éclairer l’œil droit laisse la pupille gauche immobile",
                          "V Une anisocorie est visible | Les pupilles restent égales",
                          "F Une paralysie du III douloureuse avec mydriase est rassurante | Une paralysie du III douloureuse avec mydriase fait craindre un anévrisme")))
C(Carte("vis-v2-rpm-interpret", "081-03", "signes", "Interpréter les réflexes pupillaires", "sort", 6,
    "Classe ces constats selon la voie atteinte.",
    ["Afférente : pupilles égales ; efférente : anisocorie"],
    ["Nerf optique", "III", "Repos"],
    "Deux voies",
    "Atteinte afférente (rétine, nerf optique) : pupilles égales au repos, déficit pupillaire afférent relatif au test d’éclairage alterné, baisse d’acuité. Atteinte efférente (III) : anisocorie avec mydriase homolatérale, réflexes direct et consensuel abolis de ce côté, acuité normale.",
    COF, saisie=tri("Voie afférente", "Voie efférente", a=["Pupilles égales au repos", "Pupille qui se dilate à l’éclairage alterné"], b=["Mydriase unilatérale", "Acuité visuelle normale"])))
C(Carte("vis-v2-dmla-def", "081-06", "maladies", "Formes de DMLA", "match", 5,
    "Associe chaque forme de DMLA à sa caractéristique.",
    ["Exsudative : néovaisseaux ; atrophique : lente"],
    ["Vitesse", "Traitement", "Macula"],
    "Deux formes",
    "La DMLA est une maladie dégénérative de la macula après 50 ans. Forme atrophique (sèche) : évolution lente, pas de traitement curatif. Forme exsudative (humide) : néovaisseaux choroïdiens, baisse d’acuité et métamorphopsies rapides, urgence (OCT, angiographie) et injections intravitréennes d’anti-VEGF. Les drusen sont des lésions précoces (maculopathie liée à l’âge).",
    DMLA, saisie=appariement(("DMLA exsudative", "Anti-VEGF intravitréens"), ("DMLA atrophique", "Évolution lente"), ("Drusen", "Lésions précoces"))))
C(Carte("vis-v2-cataracte", "081-09", "maladies", "Cataracte", "truefalse", 5,
    "Cataracte : vrai ou faux ?",
    ["Opacification du cristallin, surtout liée à l’âge"],
    ["Cristallin", "Éblouissement", "Chirurgie"],
    "Lentille opaque",
    "La cataracte est l’opacification du cristallin : surtout liée à l’âge, mais aussi traumatique, métabolique (diabète), iatrogène (corticoïdes), congénitale. Signes : baisse d’acuité progressive, éblouissement, myopie d’indice, diplopie monoculaire. Diagnostic à la lampe à fente. Traitement chirurgical (phacoémulsification et implant) quand la gêne le justifie.",
    CATA, saisie=vrai_faux("V Une diplopie monoculaire est possible | Une diplopie monoculaire écarte la cataracte",
                           "V Le diabète favorise la cataracte | Le diabète protège de la cataracte",
                           "F Un collyre guérit la cataracte | La chirurgie est le seul traitement efficace")))
C(Carte("vis-v2-macula-amsler", "081-02", "signes", "Dépister un syndrome maculaire", "single", 5,
    "Outil simple d’autosurveillance d’un syndrome maculaire ?",
    ["Grille d’Amsler"],
    ["Quadrillage", "Lignes droites", "Domicile"],
    "Test à domicile",
    "La grille d’Amsler (quadrillage avec point central, regardé œil par œil à 30 cm) dépiste les métamorphopsies et le scotome central d’un syndrome maculaire ; elle sert à l’autosurveillance des patients à risque de DMLA exsudative. L’OCT confirme et précise l’atteinte.",
    COF, saisie=unique("+Grille d’Amsler", "Échelle de Monoyer", "Test d’Ishihara", "Périmètre de Goldmann")))
C(Carte("vis-v2-maculopathies", "081-08", "maladies", "Maculopathies hors DMLA", "truefalse", 6,
    "Maculopathies hors DMLA : vrai ou faux ?",
    ["Membrane, trou, œdème : diagnostic à l’OCT"],
    ["Vitrectomie", "Diabète", "Métamorphopsies"],
    "OCT",
    "Membrane épirétinienne (métamorphopsies, vitrectomie avec pelage si gêne), trou maculaire (scotome central, vitrectomie avec tamponnement gazeux), œdème maculaire (diabète, occlusion veineuse, post-opératoire : anti-VEGF ou corticoïdes intravitréens). L’OCT est l’examen clé.",
    COF, saisie=vrai_faux("V Un trou maculaire se traite par vitrectomie | Un trou maculaire se traite par lunettes",
                          "V L’œdème maculaire diabétique peut relever des anti-VEGF | L’œdème maculaire diabétique relève d’un antibiotique",
                          "F L’angiographie a remplacé l’OCT pour le diagnostic | L’OCT est l’examen clé du diagnostic")))
C(Carte("vis-v2-examens-vf", "081-05", "imagerie", "Examens complémentaires en ophtalmologie", "truefalse", 6,
    "Examens complémentaires en ophtalmologie : vrai ou faux ?",
    ["OCT : macula ; champ visuel : glaucome"],
    ["Coupe", "Fluorescéine", "Ultrasons"],
    "Indications",
    "OCT : coupes de la rétine (macula, nerf optique, suivi du glaucome). Angiographie à la fluorescéine ou au vert d’indocyanine : vascularisation rétinienne et choroïdienne (néovaisseaux, occlusions). Champ visuel : glaucome, atteintes des voies optiques. Échographie mode B : rétine non visible (cataracte dense, hémorragie du vitré) pour rechercher un décollement.",
    COF, saisie=vrai_faux("V L’échographie B explore une rétine cachée par une cataracte | L’échographie B est inutile si la rétine est invisible",
                          "V Le champ visuel aide au suivi du glaucome | Le champ visuel est sans intérêt dans le glaucome",
                          "F L’OCT nécessite une injection de produit | L’OCT se fait sans injection")))
C(Carte("vis-w-rpm-iii", "081-04", "signes", "Réflexe photomoteur", "single", 6,
    "Mydriase droite aréflexique, ptosis, œil en bas et en dehors : atteinte ?",
    ["Nerf oculomoteur droit"],
    ["III", "Anévrisme", "Ptosis"],
    "Voie efférente",
    "Une paralysie complète du III associe ptosis, œil en abduction et abaissement, mydriase aréflexique (voie efférente). Une mydriase douloureuse impose de rechercher un anévrisme de la communicante postérieure en urgence.",
    COF, saisie=unique("+Nerf oculomoteur droit", "Nerf optique droit", "Nerf abducens droit", "Chiasma optique et bandelettes optiques")))
C(Carte("vis-w-rpm-optique", "081-04", "signes", "Réflexe photomoteur", "truefalse", 6,
    "Atteinte du nerf optique droit et réflexes pupillaires : vrai ou faux ?",
    ["Pupilles égales, déficit pupillaire afférent"],
    ["Éclairage alterné", "Marcus Gunn", "Anisocorie"],
    "Voie afférente",
    "Une atteinte du nerf optique droit n’entraîne pas d’anisocorie : réflexe direct droit diminué, consensuel gauche diminué quand on éclaire à droite, et dilatation paradoxale à l’éclairage alterné (déficit pupillaire afférent relatif).",
    COF, saisie=vrai_faux("V Les pupilles restent égales | Une anisocorie est attendue",
                          "V Le consensuel droit est conservé | Le consensuel droit est aboli",
                          "V L’éclairage alterné révèle le déficit | L’éclairage alterné est normal")))
C(Carte("vis-w-rpm-adie", "081-03", "signes", "Interprétation du réflexe photomoteur", "single", 7,
    "Femme jeune, mydriase unilatérale peu réactive à la lumière, réaction lente à l’accommodation : diagnostic ?",
    ["Pupille d’Adie"],
    ["Tonique", "Ganglion ciliaire", "Bénin"],
    "Dissociation lumière-accommodation",
    "La pupille tonique d’Adie (atteinte du ganglion ciliaire) donne une mydriase unilatérale, peu ou pas réactive à la lumière, avec une contraction lente à l’accommodation ; souvent associée à une aréflexie ostéotendineuse. Bénigne.",
    COF, saisie=unique("+Pupille d’Adie", "Syndrome de Claude Bernard-Horner", "Paralysie du nerf abducens", "Névrite optique rétrobulbaire")))
C(Carte("vis-w-rpm-horner", "081-03", "signes", "Interprétation du réflexe photomoteur", "single", 6,
    "Myosis, ptosis modéré, énophtalmie unilatéraux : syndrome ?",
    ["Claude Bernard-Horner"],
    ["Sympathique", "Dissection", "Myosis"],
    "Voie sympathique",
    "Le syndrome de Claude Bernard-Horner (myosis, ptosis, énophtalmie) traduit une atteinte de la voie sympathique ; d’apparition brutale et douloureuse, il impose de rechercher une dissection carotidienne. Le réflexe photomoteur est conservé.",
    COF, saisie=unique("+Claude Bernard-Horner", "Paralysie du III", "Pupille d’Adie", "Neuropathie optique ischémique")))
C(Carte("vis-w-rpm-vf", "081-03", "signes", "Interprétation du réflexe photomoteur", "truefalse", 6,
    "Réflexe photomoteur : vrai ou faux ?",
    ["Afférence : nerf optique ; efférence : III"],
    ["Voie", "Lumière", "Pupille"],
    "Arc réflexe",
    "L’arc réflexe photomoteur comprend une voie afférente (nerf optique) et une voie efférente parasympathique (III). Une lésion afférente abolit le direct de l’œil atteint et le consensuel de l’autre œil ; une lésion efférente abolit le direct et le consensuel de l’œil atteint.",
    COF, saisie=vrai_faux("V La voie efférente emprunte le III | La voie efférente emprunte le VI",
                          "V Une lésion efférente donne une anisocorie | Une lésion efférente laisse les pupilles égales",
                          "V Le consensuel teste l’œil controlatéral | Le consensuel teste le même œil")))
C(Carte("vis-w-dmla-fdr", "081-06", "etiologies", "DMLA", "single", 5,
    "DMLA : facteur de risque modifiable principal ?",
    ["Tabagisme"],
    ["Cigarette", "Prévention", "Mode de vie"],
    "Modifiable",
    "Facteurs de risque de la DMLA : âge (principal), génétique, tabagisme (principal facteur modifiable), alimentation pauvre en antioxydants. Arrêt du tabac et alimentation riche en lutéine conseillés.",
    DMLA, saisie=unique("+Tabagisme", "Myopie forte", "Port de lentilles", "Lecture prolongée")))
C(Carte("vis-w-dmla-urg", "081-06", "maladies", "DMLA", "truefalse", 6,
    "DMLA exsudative : vrai ou faux ?",
    ["Urgence : injections intravitréennes d’anti-VEGF"],
    ["Néovaisseaux", "Délai", "Intravitréen"],
    "Traitement rapide",
    "La DMLA exsudative (néovaisseaux choroïdiens) est une urgence : métamorphopsies récentes, baisse visuelle rapide ; traitement par injections intravitréennes répétées d’anti-VEGF. La forme atrophique évolue lentement, sans traitement curatif.",
    DMLA, saisie=vrai_faux("V Des métamorphopsies récentes imposent un avis rapide | Des métamorphopsies récentes peuvent attendre 6 mois",
                           "V Les injections sont répétées | Une injection unique suffit",
                           "V La forme atrophique évolue lentement | La forme atrophique évolue en quelques jours")))
C(Carte("vis-w-cata-ttt", "081-09", "prises-en-charge", "Cataracte", "single", 5,
    "Cataracte gênante : traitement ?",
    ["Chirurgie avec implant"],
    ["Cristallin", "Phacoémulsification", "Ambulatoire"],
    "Traitement curatif",
    "Le traitement de la cataracte est chirurgical : phacoémulsification du cristallin et pose d’un implant intraoculaire, en ambulatoire, sous anesthésie locale, quand la gêne fonctionnelle le justifie.",
    CATA, saisie=unique("+Chirurgie avec implant", "Collyre antioxydant", "Laser rétinien", "Lunettes teintées sans chirurgie")))
C(Carte("vis-w-cata-causes", "081-09", "etiologies", "Cataracte", "multi", 6,
    "Causes de cataracte en dehors de l’âge ?",
    ["Corticoïdes, diabète, traumatisme, uvéite"],
    ["Médicament", "Glycémie", "Choc"],
    "Cataractes secondaires",
    "Hors cataracte sénile : cataractes métaboliques (diabète, hypocalcémie), iatrogènes (corticoïdes, radiothérapie), traumatiques, inflammatoires (uvéite), congénitales.",
    CATA, saisie=multiple("+Corticothérapie prolongée", "+Diabète", "+Traumatisme oculaire", "Hypertension artérielle isolée", "Port de lunettes")))
C(Carte("vis-w-macula-oct", "081-02", "imagerie", "Syndrome maculaire", "single", 6,
    "Syndrome maculaire : examen d’imagerie de référence ?",
    ["OCT maculaire"],
    ["Coupes", "Rétine", "Tomographie"],
    "Non invasif",
    "La tomographie en cohérence optique (OCT) analyse en coupes la macula (œdème, néovaisseaux, trou, membrane). L’angiographie complète le bilan de néovaisseaux. La grille d’Amsler sert à l’autosurveillance.",
    COF, saisie=unique("+OCT maculaire", "Champ visuel automatisé", "Échographie mode B", "Électrorétinogramme global")))
C(Carte("vis-w-macula-trou", "081-08", "maladies", "Maculopathies hors DMLA", "single", 6,
    "Maculopathie : traitement d’un trou maculaire ?",
    ["Vitrectomie"],
    ["Chirurgie", "Gaz", "Vitré"],
    "Fermeture du trou",
    "Le trou maculaire se traite par vitrectomie avec tamponnement par gaz. La membrane épirétinienne gênante est pelée chirurgicalement. L’œdème maculaire diabétique se traite par anti-VEGF ou corticoïdes intravitréens.",
    COF, saisie=unique("+Vitrectomie", "Collyre corticoïde", "Port de lentilles", "Antibiotique oral")))
C(Carte("vis-w-medic-hcq", "081-11", "medicaments", "Toxicité oculaire des médicaments", "single", 6,
    "Hydroxychloroquine au long cours : surveillance ophtalmologique ?",
    ["Champ visuel et OCT"],
    ["Rétine", "Maculopathie", "Dépistage"],
    "Toxicité rétinienne",
    "L’hydroxychloroquine expose à une maculopathie toxique : bilan initial puis dépistage annuel après 5 ans (plus tôt si facteur de risque) par champ visuel central automatisé et OCT. Éthambutol : névrite optique ; corticoïdes : cataracte et glaucome.",
    COF, saisie=unique("+Champ visuel et OCT", "Mesure de l’acuité visuelle", "Examen à la lampe à fente", "Pression intraoculaire")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("vis-y-et1", "081-01", "etiologies", "Causes de baisse chronique", "multi", 4,
    "Causes fréquentes de baisse visuelle chronique ?",
    ["Cataracte", "DMLA", "Glaucome"],
    ["Cristallin", "Macula", "Nerf optique"],
    "Étiologies",
    "Principales causes : cataracte (opacification du cristallin), DMLA (macula), glaucome chronique (nerf optique), rétinopathie diabétique, troubles de la réfraction dont la presbytie.",
    COF, saisie=multiple("+Cataracte", "+DMLA", "+Glaucome chronique", "Conjonctivite virale", "Hémorragie sous-conjonctivale")))
C(Carte("vis-y-et2", "081-01", "prises-en-charge", "Dépistage du glaucome", "single", 5,
    "Dépistage du glaucome chronique : à partir de quel âge ?",
    ["40 ans"],
    ["Tonométrie", "Fond d’œil", "Décennie"],
    "Dépistage",
    "Le glaucome chronique, asymptomatique, se dépiste après 40 ans par tonométrie et fond d’œil (papille) ; l’hypertonie oculaire (> 21 mmHg) est un facteur de risque.",
    GLAU, saisie=unique("+40 ans", "18 ans", "70 ans", "Dès la naissance")))
C(Carte("vis-y-et3", "081-01", "maladies", "Presbytie", "truefalse", 4,
    "Presbytie et glaucome : vrai ou faux ?",
    ["Vrai"],
    ["Âge", "Accommodation", "Pression"],
    "Notions",
    "La presbytie est la perte physiologique de l’accommodation avec l’âge (vers 45 ans) ; l’hypertonie oculaire est un facteur de risque de glaucome, mais un glaucome peut exister à pression normale.",
    COF, saisie=vrai_faux("V La presbytie est physiologique | La presbytie est une maladie rare",
                          "V L’hypertonie oculaire est un facteur de risque de glaucome | L’hypertonie oculaire protège du glaucome",
                          "V Un glaucome peut exister à pression normale | Un glaucome exige une hypertonie")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("vis-s-mac1", "081-08", "maladies", "Membrane épirétinienne", "single", 6,
    "Métamorphopsies, OCT : voile fibreux à la surface de la macula : diagnostic ?",
    ["Membrane épirétinienne"],
    ["Plis", "Vitrectomie", "Pelage"],
    "Maculopathie",
    "Membrane épirétinienne : voile fibreux à la surface de la macula (métamorphopsies, baisse d’acuité), traitée par vitrectomie et pelage si gênante ; trou maculaire : scotome central, vitrectomie ; œdème maculaire : diabète, occlusion veineuse, post-opératoire.",
    COF, saisie=unique("+Membrane épirétinienne", "Trou maculaire", "DMLA atrophique", "Décollement de rétine rhegmatogène")))
C(Carte("vis-s-mac2", "081-08", "etiologies", "Œdème maculaire", "single", 6,
    "Œdème maculaire : cause vasculaire rétinienne classique en dehors du diabète ?",
    ["Occlusion veineuse rétinienne"],
    ["Veine", "Thrombose", "Hémorragies"],
    "Étiologies",
    "Causes d’œdème maculaire : rétinopathie diabétique, occlusion veineuse rétinienne, inflammation (uvéite), post-opératoire (syndrome d’Irvine-Gass après cataracte).",
    COF, saisie=unique("+Occlusion veineuse rétinienne", "Glaucome chronique à angle ouvert", "Myopie faible", "Conjonctivite")))
C(Carte("vis-s-amsl1", "081-02", "signes", "Grille d’Amsler", "single", 5,
    "Grille d’Amsler : anomalie évocatrice d’un syndrome maculaire ?",
    ["Lignes déformées"],
    ["Quadrillage", "Point central", "Autosurveillance"],
    "Dépistage",
    "La grille d’Amsler (quadrillage avec point central, regardé œil par œil) révèle des métamorphopsies (lignes droites déformées) ou un scotome central ; elle sert à l’autosurveillance des patients à risque de DMLA exsudative ; OCT pour le diagnostic, angiographie pour les néovaisseaux.",
    COF, saisie=unique("+Lignes déformées", "Vision des couleurs inversée", "Diplopie horizontale", "Halos colorés")))
C(Carte("vis-s-amsl2", "081-02", "imagerie", "Angiographie", "single", 6,
    "Syndrome maculaire : examen recherchant des néovaisseaux choroïdiens ?",
    ["Angiographie rétinienne"],
    ["Fluorescéine", "Vert d’indocyanine", "Diffusion"],
    "Bilan",
    "L’OCT est l’examen de référence de la macula ; l’angiographie (fluorescéine, vert d’indocyanine) ou l’OCT-angiographie complète le bilan de néovaisseaux choroïdiens.",
    COF, saisie=unique("+Angiographie rétinienne", "Champ visuel automatisé", "Échographie orbitaire", "Tonométrie")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("vis-j-dmla1", "081-06", "maladies", "DMLA : définition", "single", 4,
    "DMLA : âge à partir duquel on parle de dégénérescence liée à l’âge ?",
    ["50 ans"],
    ["Macula", "Vision centrale"],
    "Seuil",
    "La DMLA est une atteinte dégénérative de la macula survenant après 50 ans ; elle épargne la vision périphérique. Formes atrophique (lente) et exsudative (néovaisseaux, urgence anti-VEGF).",
    DMLA, saisie=unique("+50 ans", "30 ans", "40 ans", "75 ans révolus")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("vis-h-cat1", "081-09", "signes", "Cataracte : diagnostic", "truefalse", 5,
    "Cataracte : vrai ou faux ?",
    ["Diagnostic à la lampe à fente"],
    ["Cristallin", "Éblouissement"],
    "Clinique",
    "Opacification du cristallin, surtout liée à l’âge ; autres causes : corticoïdes, diabète, traumatisme, uvéite. Baisse d’acuité progressive, éblouissement, myopie d’indice ; diagnostic à la lampe à fente après dilatation.",
    CATA, saisie=vrai_faux("V Elle peut induire une myopie d’indice | Elle induit une hypermétropie d’indice",
                          "V Le diabète favorise la cataracte | Le diabète protège de la cataracte",
                          "F Elle donne une baisse visuelle brutale | Elle donne une baisse visuelle progressive")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("vis-g-med1", "081-11", "medicaments", "Toxicité oculaire : corticoïdes", "single", 5,
    "Corticothérapie générale prolongée : complications oculaires chroniques ?",
    ["Cataracte et glaucome"],
    ["Cristallin", "Pression"],
    "Toxicité",
    "Médicaments altérant la vision : corticoïdes (cataracte sous-capsulaire postérieure, glaucome), antipaludéens de synthèse (maculopathie), éthambutol (neuropathie optique, dyschromatopsie), vigabatrin (rétrécissement du champ visuel), amiodarone (dépôts cornéens, neuropathie).",
    COF, saisie=unique("+Cataracte et glaucome", "Maculopathie en œil de bœuf", "Dépôts cornéens en moustache de chat", "Rétrécissement concentrique du champ")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("vis-e-aff1", "081-03", "signes", "Atteinte afférente : pupilles", "single", 5,
    "Névrite optique droite : taille des pupilles au repos ?",
    ["Égales"],
    ["Afférente", "Anisocorie", "Consensuel"],
    "Taille",
    "Une lésion afférente (nerf optique) abolit le réflexe direct de l’œil atteint mais conserve le consensuel ; les pupilles restent de taille égale au repos. Une lésion efférente (III) donne une anisocorie.",
    COF, saisie=unique("+Égales", "Mydriase droite", "Myosis droit", "Mydriase gauche")))

# --- couverture 2026-12 (vague 17) ---

# --- couverture 2026-12 (vague 18) ---
C(Carte("vis-o-cat1", "081-10", "sante-publique", "Épidémiologie de la cataracte", "truefalse", 3,
    "Cataracte : fréquence et facteurs, vrai ou faux ?",
    ["Évaluer"],
    ["Sénile", "Chirurgie"],
    "Épidémiologie",
    "Cataracte sénile quasi constante après 75 ans ; sa chirurgie est l’intervention la plus pratiquée en France (> 800 000 par an). Facteurs favorisants : âge, diabète, corticoïdes, myopie forte, tabac, exposition aux UV, traumatisme.",
    CATA, saisie=vrai_faux("V Intervention la plus pratiquée en France | Intervention rare en France", "V Quasi constante après 75 ans | Exceptionnelle après 75 ans", "V Favorisée par la corticothérapie | Prévenue par la corticothérapie")))
C(Carte("vis-o-cat2", "081-10", "etiologies", "Facteurs de cataracte", "multiple", 3,
    "Cataracte : facteurs favorisants ?",
    ["Diabète", "Corticothérapie", "Myopie forte", "Exposition aux UV"],
    ["Cristallin", "Âge"],
    "Facteurs",
    "Facteurs : âge (principal), diabète, corticothérapie au long cours, myopie forte, tabac, exposition aux UV, traumatisme, uvéite, radiations.",
    CATA, saisie=multiple("+Diabète", "+Corticothérapie", "+Myopie forte", "+Exposition aux UV", "Hypermétropie légère", "Lentilles de contact")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("vis-l-dmla1", "081-07", "seuils", "Épidémiologie de la DMLA", "match", 3,
    "Âge et prévalence de la DMLA : appariez.",
    ["Appariement"],
    ["Macula", "Âge"],
    "Prévalence",
    "La prévalence de la DMLA augmente avec l’âge : environ 1 % vers 50-55 ans, ≈ 10 % entre 65 et 75 ans, 25 % après 75 ans. Facteurs : âge, génétique (polymorphisme du facteur H du complément), tabac (principal facteur modifiable).",
    DMLA, saisie=appariement(("50-55 ans", "≈ 1 %"), ("65-75 ans", "≈ 10 %"), ("Après 75 ans", "≈ 25 %"))))
C(Carte("vis-l-dmla2", "081-07", "etiologies", "Facteurs de risque de DMLA", "multiple", 3,
    "DMLA : facteurs de risque ?",
    ["Tabac", "Polymorphisme du facteur H", "Âge"],
    ["Macula", "Génétique"],
    "Facteurs",
    "Facteurs de risque de DMLA : âge, génétique (polymorphisme du facteur H du complément), tabac (principal facteur modifiable), antécédents familiaux ; l’alimentation pauvre en antioxydants est discutée.",
    DMLA, saisie=multiple("+Tabac", "+Polymorphisme du facteur H", "+Âge", "Myopie forte", "Diabète de type 1")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("vis-p-mac1", "081-02", "signes", "Grille d’Amsler", "unique", 3,
    "Grille d’Amsler : usage principal ?",
    ["Autosurveillance de la DMLA"],
    ["Macula", "Déformation"],
    "Dépistage",
    "La grille d’Amsler (quadrillage avec point central, regardé œil par œil à 30 cm, avec la correction de près) détecte métamorphopsies et scotome ; elle sert à l’autosurveillance des patients à risque de DMLA exsudative, avec confirmation par fond d’œil et OCT.",
    DMLA, saisie=unique("+Autosurveillance de la DMLA", "Mesure de la pression intraoculaire", "Dépistage du daltonisme", "Évaluation de l’acuité de loin")))
C(Carte("vis-p-mac2", "081-02", "imagerie", "OCT maculaire", "unique", 3,
    "Examen analysant la macula en coupes ?",
    ["Tomographie en cohérence optique"],
    ["Macula", "Rétine"],
    "Imagerie",
    "La tomographie en cohérence optique (OCT) analyse en coupes la macula (œdème, néovaisseaux, trou maculaire) ; l’angiographie complète le bilan de la DMLA exsudative.",
    DMLA, saisie=unique("+Tomographie en cohérence optique", "Échographie mode B", "Champ visuel automatisé", "Électro-oculogramme")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("vis-q2-med1", "081-11", "medicaments", "Médicaments toxiques pour la vision", "match", 3,
    "Médicament et atteinte visuelle : appariez.",
    ["Appariement"],
    ["Œil", "Toxicité"],
    "Toxicité",
    "Hydroxychloroquine : maculopathie (dépistage annuel après 5 ans de traitement). Éthambutol : neuropathie optique (dyschromatopsie rouge-vert). Amiodarone : dépôts cornéens. Corticoïdes : cataracte, glaucome. Topiques anticholinergiques : glaucome par fermeture de l’angle.",
    COF, saisie=appariement(("Hydroxychloroquine", "Maculopathie"), ("Éthambutol", "Neuropathie optique"), ("Amiodarone", "Dépôts cornéens"), ("Corticoïdes", "Cataracte"))))

# --- couverture 2026-12 (vague 32) ---
C(Carte("vis-z2-ams1", "081-02", "signes", "Utilisation de la grille d’Amsler", "unique", 2,
    "Grille d’Amsler : modalités d’utilisation ?",
    ["Œil par œil à 30 cm"],
    ["Macula", "Vision"],
    "Usage",
    "Grille d’Amsler : quadrillage avec point central, regardé œil par œil à 30 cm avec la correction de près ; métamorphopsies ou scotome ; sert à l’autosurveillance des patients à risque de DMLA exsudative ; confirmation par fond d’œil et OCT, angiographie pour la DMLA exsudative.",
    DMLA, saisie=unique("+Œil par œil à 30 cm", "Deux yeux à 5 mètres", "Œil par œil à 5 mètres", "Sans correction, en vision lointaine")))
C(Carte("vis-z2-ref1", "081-01", "maladies", "Presbytie", "truefalse", 2,
    "Baisse visuelle chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vision", "Âge"],
    "Causes",
    "Principales causes : troubles de la réfraction dont la presbytie (vers 45 ans), cataracte, DMLA, glaucome chronique (asymptomatique : fond d’œil et pression oculaire après 40 ans), rétinopathie diabétique.",
    COF, saisie=vrai_faux("V Glaucome longtemps asymptomatique | Glaucome douloureux d’emblée", "V Presbytie vers 45 ans | Presbytie vers 15 ans", "V Dépistage du glaucome dès 40 ans | Dépistage du glaucome dès 80 ans")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("vis-a3-dmla1", "081-06", "etiologies", "DMLA : facteurs de risque", "multiple", 2,
    "DMLA : facteurs de risque ?",
    ["Tabagisme", "Hérédité", "Alimentation pauvre en antioxydants"],
    ["Macula", "Vieillissement"],
    "Risque",
    "DMLA (après 50 ans) : âge, tabagisme (principal facteur modifiable), hérédité, alimentation pauvre en antioxydants ; arrêt du tabac et alimentation riche en lutéine conseillés ; vision périphérique conservée ; forme atrophique sans traitement curatif, forme exsudative traitée par anti-VEGF.",
    DMLA, saisie=multiple("+Tabagisme", "+Hérédité", "+Alimentation pauvre en antioxydants", "Myopie forte unilatérale", "Diabète de type 1 de l’enfant")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("vis-c3-mac1", "081-08", "maladies", "Maculopathies : symptômes", "multiple", 2,
    "Maculopathie chronique : symptômes ?",
    ["Métamorphopsies", "Scotome central", "Baisse d’acuité"],
    ["Macula", "Vision"],
    "Symptômes",
    "Pathologies maculaires hors DMLA : membrane épirétinienne (voile fibreux à la surface de la macula), trou maculaire (scotome central), œdème maculaire (diabétique, occlusion veineuse, post-opératoire : syndrome d’Irvine-Gass après cataracte) ; symptômes : baisse d’acuité, métamorphopsies, scotome central ; diagnostic à l’OCT ; vitrectomie pour membrane ou trou.",
    COF, saisie=multiple("+Métamorphopsies", "+Scotome central", "+Baisse d’acuité", "Phosphènes périphériques", "Rétrécissement du champ visuel périphérique")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("vis-f3-mac1", "081-02", "signes", "Syndrome maculaire : scotome", "multiple", 2,
    "Syndrome maculaire : symptômes ?",
    ["Métamorphopsies", "Scotome central", "Micropsie"],
    ["Rétine", "Vision centrale"],
    "Symptômes",
    "Syndrome maculaire : baisse d’acuité visuelle prédominant de près (lecture), métamorphopsies (lignes droites déformées), scotome central, micropsie ou macropsie, dyschromatopsie ; dépistage : grille d’Amsler (autosurveillance œil par œil), fond d’œil, OCT (référence), angiographie si néovaisseaux.",
    DMLA, saisie=multiple("+Métamorphopsies", "+Scotome central", "+Micropsie", "Rétrécissement concentrique du champ visuel", "Héméralopie")))
C(Carte("vis-f3-dmla1", "081-06", "prises-en-charge", "DMLA : prévention", "multiple", 2,
    "DMLA : mesures de prévention de l’aggravation ?",
    ["Arrêt du tabac", "Autosurveillance par grille d’Amsler", "Alimentation riche en légumes verts"],
    ["Rétine", "Âge"],
    "Prévention",
    "DMLA (après 50 ans) : formes atrophique (évolution lente, pas de traitement curatif) et exsudative (néovaisseaux choroïdiens : urgence, injections intravitréennes d’anti-VEGF) ; facteurs de risque : âge, tabac, génétique, alimentation pauvre en antioxydants ; prévention : arrêt du tabac, alimentation riche en fruits, légumes et poissons, supplémentation (AREDS) dans certaines formes, autosurveillance par grille d’Amsler.",
    DMLA, saisie=multiple("+Arrêt du tabac", "+Autosurveillance par grille d’Amsler", "+Alimentation riche en légumes verts", "Port de verres teintés jaunes", "Tabagisme modéré autorisé")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("vis-k3-cat1", "081-09", "maladies", "Cataracte : causes et traitement", "match", 2,
    "Associer chaque élément de la cataracte à sa description",
    ["Appariement"],
    ["Cristallin", "Vision"],
    "Cataracte",
    "Cataracte : opacification du cristallin ; sénile le plus souvent, hors cataracte sénile : traumatique, iatrogène (corticoïdes), métabolique (diabète), congénitale ; diagnostic à la lampe à fente ; chirurgie quand la gêne fonctionnelle le justifie : phacoémulsification avec implant intraoculaire sous anesthésie locale.",
    CATA, saisie=appariement(("Cause la plus fréquente", "Âge"), ("Cause iatrogène", "Corticothérapie prolongée"), ("Traitement", "Phacoémulsification avec implant"), ("Indication opératoire", "Gêne fonctionnelle"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("vis-l3-dmla1", "081-06", "maladies", "DMLA", "truefalse", 2,
    "DMLA : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Macula", "Âgé"],
    "DMLA",
    "La DMLA est une atteinte dégénérative de la macula survenant après 50 ans : scotome central, métamorphopsies, la vision périphérique est conservée ; forme exsudative (néovaisseaux) : baisse visuelle rapide, injections intravitréennes d’anti-VEGF en urgence ; la forme atrophique n’a pas de traitement curatif ; facteurs de risque : âge, génétique, tabac (principal facteur modifiable) ; arrêt du tabac et alimentation riche en lutéine conseillés.",
    DMLA, saisie=vrai_faux("V Vision périphérique conservée | Vision centrale conservée", "V Tabac : principal facteur modifiable | Alcool : principal facteur modifiable", "F Forme atrophique : anti-VEGF curatifs | Forme atrophique : pas de traitement curatif")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("vis-m3-mac1", "081-02", "signes", "Syndrome maculaire", "truefalse", 2,
    "Syndrome maculaire et son dépistage : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Macula", "Vision"],
    "Syndrome maculaire",
    "Syndrome maculaire : baisse d’acuité visuelle prédominant de près, métamorphopsies (lignes déformées), scotome central ; dépistage par la grille d’Amsler (quadrillage avec point central, regardé œil par œil à 30 cm avec la correction de près), qui sert à l’autosurveillance des patients à risque de DMLA exsudative ; confirmation par fond d’œil et OCT (analyse en coupes de la macula) ; l’angiographie ou l’OCT-angiographie complète le bilan de néovaisseaux choroïdiens.",
    DMLA, saisie=vrai_faux("V Baisse prédominant de près | Baisse prédominant de loin", "V Grille d’Amsler œil par œil | Grille d’Amsler les deux yeux ouverts", "F Amsler à 1 mètre sans correction | Amsler à 30 cm avec la correction de près")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("vis-r3-aff1", "081-03", "signes", "Atteinte du nerf optique : réflexes", "unique", 2,
    "Cécité de l’œil droit par atteinte du nerf optique : réflexes de cet œil ?",
    ["Direct aboli, consensuel conservé"],
    ["Pupille", "Nerf optique"],
    "Voie afférente",
    "Réflexe photomoteur : une lésion afférente (nerf optique) abolit le réflexe direct de l’œil atteint mais conserve le consensuel (éclairer l’œil sain fait contracter l’œil atteint) ; les pupilles restent de taille égale au repos ; une lésion efférente (III) abolit le direct et le consensuel de l’œil atteint, avec mydriase.",
    COF, saisie=unique("+Direct aboli, consensuel conservé", "Direct conservé, consensuel aboli", "Direct et consensuel abolis", "Direct et consensuel conservés")))
C(Carte("vis-r3-gpn1", "081-01", "maladies", "Glaucome à pression normale", "unique", 2,
    "Neuropathie glaucomateuse avec pression intraoculaire normale : diagnostic possible ?",
    ["Oui, glaucome à pression normale"],
    ["Œil", "Nerf optique"],
    "Pression",
    "Principales causes de baisse visuelle chronique : troubles de la réfraction dont la presbytie, cataracte, DMLA, glaucome chronique, rétinopathie diabétique ; la pression intraoculaire normale est ≤ 21 mmHg, mais le glaucome est défini par la neuropathie optique (excavation papillaire, déficit du champ visuel) : il existe des glaucomes à pression normale ; dépistage par mesure de la pression et fond d’œil après 40 ans.",
    GLAU, saisie=unique("+Oui, glaucome à pression normale", "Non, une PIO > 21 mmHg est obligatoire", "Seulement chez l’enfant", "Oui, glaucome congénital")))
C(Carte("vis-r3-cat1", "081-09", "prises-en-charge", "Chirurgie de la cataracte", "truefalse", 2,
    "Chirurgie de la cataracte : anesthésie, implant et indication, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cristallin", "Chirurgie"],
    "Chirurgie",
    "Cataracte : opacification du cristallin ; causes hors cataracte sénile : corticoïdes, diabète, traumatisme, uvéite, myopie forte ; traitement chirurgical si gêne fonctionnelle : phacoémulsification avec implant intraoculaire sous anesthésie locale, en ambulatoire.",
    CATA, saisie=vrai_faux("V Anesthésie locale habituelle | Anesthésie générale habituelle", "V Implant intraoculaire posé | Implant intraoculaire rarement posé", "V Indiquée si gêne fonctionnelle | Indiquée dès le diagnostic, sans gêne")))

# --- questions nouvelles v69 ---
C(Carte("v69-081-01", "081-03", "mecanismes", "Voie de la constriction", "unique", 5,
    "Quelles fibres contractent la pupille ?",
    ["Parasympathiques"],
    ["Noyau d’Edinger-Westphal", "Sphincter irien"],
    "Trajet avec le III",
    "Le myosis est parasympathique (Edinger-Westphal, III, ganglion ciliaire) ; la mydriase est sympathique (hypothalamus, chaîne cervicale).",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Parasympathiques", "Sympathiques", "Somatiques motrices", "Sensitives")))
C(Carte("v69-081-02", "081-03", "signes", "Dissociation d’Argyll-Robertson", "unique", 7,
    "Pupilles aréactives à la lumière, mais actives en vision de près : quelle infection ?",
    ["Syphilis"],
    ["Petites pupilles irrégulières", "Atteinte du mésencéphale"],
    "Neurologique tardive",
    "Le signe d’Argyll-Robertson (perte du réflexe à la lumière, accommodation conservée) évoque une neurosyphilis ; un diabète peut aussi le donner.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Syphilis", "Tuberculose", "Diphtérie", "Rage")))
C(Carte("v69-081-03", "081-04", "signes", "Quelle pupille est malade", "unique", 7,
    "Pupilles inégales, écart plus net dans le noir : quelle pupille est anormale ?",
    ["La plus petite"],
    ["Ne se dilate pas", "Claude Bernard-Horner"],
    "Défaut sympathique",
    "Dans l’obscurité, la pupille saine s’ouvre ; celle qui reste serrée manque de commande sympathique. Un écart plus net à la lumière accuse la grande.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+La plus petite", "La plus grande", "Les deux", "Aucune")))
C(Carte("v69-081-04", "081-04", "signes", "III et diabète", "unique", 6,
    "Paralysie du III qui épargne la pupille chez un diabétique : quel mécanisme ?",
    ["Ischémie du nerf"],
    ["Sujet vasculaire", "Récupération en 3 mois"],
    "Fibres centrales touchées",
    "Les fibres pupillaires sont à la périphérie du nerf : elles résistent à l’ischémie (diabète, HTA) mais sont touchées tôt par une compression.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Ischémie du nerf", "Anévrisme", "Engagement temporal", "Section traumatique")))
C(Carte("v69-081-05", "081-04", "signes", "Mydriase médicamenteuse", "unique", 6,
    "Mydriase isolée qui résiste à la pilocarpine : quelle cause ?",
    ["Collyre atropinique"],
    ["Œil blanc, vision de près floue", "Contact avec un patch"],
    "Récepteurs bloqués",
    "Une mydriase pharmacologique ne se contracte pas à la pilocarpine 1 % ; une paralysie du III y répond, une pupille d’Adie y est même hypersensible.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Collyre atropinique", "Paralysie du III", "Pupille d’Adie", "Engagement")))
C(Carte("v69-081-06", "081-05", "imagerie", "Fond de l’œil caché", "unique", 5,
    "Cataracte dense : quel examen explore la rétine derrière ?",
    ["Échographie B"],
    ["Milieux opaques", "Avant l’opération"],
    "Ultrasons",
    "Quand la cataracte ou une hémorragie du vitré cachent le fond d’œil, l’échographie en mode B cherche un décollement de rétine ou une tumeur.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Échographie B", "OCT maculaire", "Champ visuel", "Rétinographie")))
C(Carte("v69-081-07", "081-05", "imagerie", "Suivi du glaucome", "unique", 5,
    "Quel examen mesure l’épaisseur des fibres du nerf optique ?",
    ["OCT"],
    ["Glaucome débutant", "Coupes de rétine"],
    "Avant les déficits du champ",
    "L’OCT mesure l’épaisseur des fibres ganglionnaires autour de la papille : elle s’amincit avant l’apparition des déficits du champ visuel.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+OCT", "Tonométrie", "Gonioscopie", "Échographie A")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-081-01", "081-01", "etiologies", "Altération visuelle", "unique", 4,
    "Première cause de malvoyance après 50 ans en France ?",
    ["DMLA"],
    ["Atteinte centrale", "Scotome"],
    "Étiologie",
    "La DMLA est la première cause de malvoyance ; la cataracte, plus fréquente, est curable.",
    ("Assurance Maladie · Glaucome", "https://www.ameli.fr/assure/sante/themes/glaucome/comprendre-glaucome"), saisie=unique("+DMLA", "Kératocône", "Cataracte", "Myopie")))
C(Carte("v70-081-02", "081-01", "etiologies", "Altération visuelle", "unique", 5,
    "Cécité nocturne puis rétrécissement du champ visuel, familial : maladie ?",
    ["Rétinopathie pigmentaire"],
    ["Ostéoblastes au fond d’œil", "Bâtonnets"],
    "Étiologie",
    "La rétinopathie pigmentaire détruit les bâtonnets : héméralopie puis vision tubulaire.",
    ("Assurance Maladie · Glaucome", "https://www.ameli.fr/assure/sante/themes/glaucome/comprendre-glaucome"), saisie=unique("+Rétinopathie pigmentaire", "DMLA", "Cataracte", "Névrite optique")))
C(Carte("v70-081-03", "081-01", "signes", "Altération visuelle", "unique", 5,
    "Vision déformée des lignes droites : quel terme ?",
    ["Métamorphopsies"],
    ["Grille d’Amsler", "Macula"],
    "Sémiologie",
    "Des métamorphopsies récentes chez un sujet âgé font suspecter une DMLA exsudative : avis en quelques jours.",
    ("Assurance Maladie · Glaucome", "https://www.ameli.fr/assure/sante/themes/glaucome/comprendre-glaucome"), saisie=unique("+Métamorphopsies", "Phosphènes", "Diplopie", "Héméralopie")))
C(Carte("v70-081-04", "081-01", "scores", "Altération visuelle", "unique", 5,
    "Échelle d’acuité visuelle de près utilisée en France ?",
    ["Parinaud"],
    ["Lecture à 33 cm", "P2 normal"],
    "Évaluation",
    "Monoyer mesure la vision de loin, Parinaud de près, Ishihara les couleurs.",
    ("Assurance Maladie · Glaucome", "https://www.ameli.fr/assure/sante/themes/glaucome/comprendre-glaucome"), saisie=unique("+Parinaud", "Monoyer", "Ishihara", "Amsler")))
C(Carte("v70-081-05", "081-03", "signes", "Réflexes pupillaires", "unique", 5,
    "Quelle épreuve confirme un Claude Bernard-Horner ?",
    ["Collyre à l’apraclonidine"],
    ["Inversion de l’anisocorie", "Ou cocaïne"],
    "Sémiologie",
    "L’apraclonidine dilate la pupille du côté atteint, dénervée et hypersensible.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Collyre à l’apraclonidine", "Collyre à la fluorescéine", "Test au fluor", "Test de Schirmer")))
C(Carte("v70-081-06", "081-03", "etiologies", "Réflexes pupillaires", "unique", 5,
    "Myosis, ptosis et cervicalgie brutale chez un adulte jeune : cause ?",
    ["Dissection carotidienne"],
    ["Horner douloureux", "Risque d’AVC"],
    "Étiologie",
    "Un Horner douloureux récent impose une imagerie des vaisseaux du cou en urgence.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Dissection carotidienne", "Migraine simple", "Goitre", "Algie vasculaire bénigne")))
C(Carte("v70-081-07", "081-03", "etiologies", "Réflexes pupillaires", "unique", 5,
    "Myosis serré bilatéral chez un comateux : toxique en cause ?",
    ["Opioïdes"],
    ["Bradypnée", "Naloxone"],
    "Étiologie",
    "Opioïdes et organophosphorés donnent un myosis ; amphétamines, cocaïne et atropiniques une mydriase.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Opioïdes", "Amphétamines", "Cocaïne", "Atropine")))
C(Carte("v70-081-08", "081-03", "mecanismes", "Réflexes pupillaires", "unique", 5,
    "Voie sympathique de l’œil : effet sur la pupille ?",
    ["Dilatation"],
    ["Iris radiaire", "Obscurité"],
    "Mécanisme",
    "Le sympathique dilate la pupille et relève un peu la paupière ; sa lésion donne myosis et ptosis.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Dilatation", "Constriction", "Immobilité", "Oscillation")))
C(Carte("v70-081-09", "081-03", "signes", "Réflexes pupillaires", "unique", 5,
    "Pupille d’Adie : comment se comporte-t-elle à la lumière ?",
    ["Contraction lente"],
    ["Mydriase tonique", "Pilocarpine faible"],
    "Sémiologie",
    "La pupille d’Adie réagit peu et lentement à la lumière, mieux à la vision de près ; elle est hypersensible à la pilocarpine diluée.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Contraction lente", "Contraction vive", "Dilatation brutale", "Aucune à vie")))
C(Carte("v70-081-10", "081-03", "mecanismes", "Réflexes pupillaires", "unique", 5,
    "Où croisent les fibres qui expliquent le réflexe consensuel ?",
    ["Mésencéphale"],
    ["Noyaux d’Edinger-Westphal", "Prétectum"],
    "Mécanisme",
    "Les fibres du prétectum se projettent sur les deux noyaux d’Edinger-Westphal : les deux pupilles se contractent.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Mésencéphale", "Cortex occipital", "Bulbe", "Thalamus")))
C(Carte("v70-081-11", "081-04", "signes", "Réflexes pupillaires", "unique", 5,
    "Anisocorie plus nette en pleine lumière : quelle pupille est anormale ?",
    ["La plus grande"],
    ["Défaut de contraction", "III ou atropinique"],
    "Sémiologie",
    "Si l’écart augmente à la lumière, la grande pupille ne se contracte pas ; s’il augmente à l’obscurité, la petite ne se dilate pas.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+La plus grande", "La plus petite", "Les deux", "Aucune")))
C(Carte("v70-081-12", "081-04", "signes", "Réflexes pupillaires", "unique", 5,
    "Éclairage alterné : que fait la pupille de l’œil atteint de névrite optique ?",
    ["Se dilate"],
    ["Déficit afférent relatif", "Marcus Gunn"],
    "Sémiologie",
    "En passant de l’œil sain à l’œil atteint, les deux pupilles se dilatent : déficit pupillaire afférent relatif.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Se dilate", "Se contracte vivement", "Reste fixe", "Oscille")))
C(Carte("v70-081-13", "081-04", "maladies", "Réflexes pupillaires", "unique", 5,
    "Mydriase bilatérale aréactive et bouche sèche, confusion : intoxication ?",
    ["Atropinique"],
    ["Tachycardie", "Rétention d’urine"],
    "Diagnostic",
    "Le syndrome anticholinergique associe mydriase, sécheresse, tachycardie, rétention, confusion et hyperthermie.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Atropinique", "Opioïde", "Organophosphorée", "Benzodiazépine")))
C(Carte("v70-081-14", "081-05", "imagerie", "Examens ophtalmologiques", "unique", 5,
    "Examen qui montre les coupes de la rétine en quelques secondes ?",
    ["OCT"],
    ["Lumière infrarouge", "Sans injection"],
    "Exploration",
    "L’OCT maculaire montre œdème, liquide et trou maculaire ; il guide les anti-VEGF.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+OCT", "Angiographie", "Échographie B", "Champ visuel")))
C(Carte("v70-081-15", "081-05", "imagerie", "Examens ophtalmologiques", "unique", 5,
    "Angiographie à la fluorescéine : quel effet prévenir avant l’injection ?",
    ["Peau et urines jaunes"],
    ["24 heures", "Allergie rare"],
    "Imagerie",
    "La fluorescéine colore la peau et les urines pendant un jour ; l’anaphylaxie est rare mais possible.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Peau et urines jaunes", "Cécité transitoire", "Hypotension obligatoire", "Chute des cheveux")))
C(Carte("v70-081-16", "081-06", "signes", "DMLA", "unique", 5,
    "DMLA débutante : lésions jaunâtres du fond d’œil ?",
    ["Drusen"],
    ["Dépôts sous l’épithélium pigmentaire", "Sans baisse visuelle"],
    "Sémiologie",
    "Les drusen sont des dépôts de débris ; leur taille et leur nombre prédisent l’évolution.",
    ("Assurance Maladie · DMLA", "https://www.ameli.fr/assure/sante/themes/dmla/comprendre-dmla"), saisie=unique("+Drusen", "Exsudats durs", "Nodules cotonneux", "Hémorragies en flammèche")))
C(Carte("v70-081-17", "081-06", "prises-en-charge", "DMLA", "unique", 5,
    "DMLA exsudative : par quelle voie donne-t-on les anti-VEGF ?",
    ["Intravitréenne"],
    ["Injections répétées", "Asepsie stricte"],
    "Prise en charge",
    "Injections intravitréennes mensuelles au début, puis adaptées ; risque rare d’endophtalmie.",
    ("Assurance Maladie · DMLA", "https://www.ameli.fr/assure/sante/themes/dmla/comprendre-dmla"), saisie=unique("+Intravitréenne", "Collyre", "Intramusculaire", "Intraveineuse")))
C(Carte("v70-081-18", "081-06", "complications", "DMLA", "unique", 5,
    "Œil rouge douloureux 3 jours après une injection intravitréenne : que craindre ?",
    ["Endophtalmie"],
    ["Baisse visuelle", "Hypopion"],
    "Complication",
    "L’endophtalmie est une urgence : prélèvement et antibiotiques intravitréens dans l’heure.",
    ("Assurance Maladie · DMLA", "https://www.ameli.fr/assure/sante/themes/dmla/comprendre-dmla"), saisie=unique("+Endophtalmie", "Conjonctivite", "Chalazion", "Orgelet")))
C(Carte("v70-081-19", "081-06", "mecanismes", "DMLA", "unique", 5,
    "Forme atrophique de DMLA : combien de temps pour perdre la lecture ?",
    ["Plusieurs années"],
    ["Forme sèche", "Plages d’atrophie"],
    "Mécanisme",
    "La forme atrophique évolue lentement sur des années ; la forme exsudative en jours ou semaines.",
    ("Assurance Maladie · DMLA", "https://www.ameli.fr/assure/sante/themes/dmla/comprendre-dmla"), saisie=unique("+Plusieurs années", "Quelques heures", "Quelques jours", "Vingt-quatre heures")))
C(Carte("v70-081-20", "081-09", "signes", "Cataracte", "unique", 5,
    "Cataracte nucléaire : quel changement de réfraction ?",
    ["Myopie"],
    ["Lit sans lunettes à nouveau", "Loin flou"],
    "Sémiologie",
    "Le noyau durci augmente l’indice : le patient relit sans lunettes alors que la vision de loin baisse.",
    ("Assurance Maladie · Cataracte", "https://www.ameli.fr/assure/sante/themes/cataracte/comprendre-cataracte"), saisie=unique("+Myopie", "Presbytie accrue", "Hypermétropie", "Aucun")))
C(Carte("v70-081-21", "081-09", "etiologies", "Cataracte", "unique", 5,
    "Cataracte unilatérale à 25 ans : première cause à chercher ?",
    ["Traumatisme"],
    ["Corps étranger intraoculaire", "Contusion"],
    "Étiologie",
    "Une cataracte unilatérale du sujet jeune est traumatique jusqu’à preuve du contraire ; sinon uvéite, corticoïdes.",
    ("Assurance Maladie · Cataracte", "https://www.ameli.fr/assure/sante/themes/cataracte/comprendre-cataracte"), saisie=unique("+Traumatisme", "Âge", "Hérédité tardive", "Glaucome aigu")))
C(Carte("v70-081-22", "081-09", "complications", "Cataracte", "unique", 5,
    "Baisse visuelle progressive un an après chirurgie de cataracte : cause la plus fréquente ?",
    ["Opacification capsulaire"],
    ["Voile", "Laser YAG"],
    "Complication",
    "La « cataracte secondaire » se traite en consultation par capsulotomie au laser YAG.",
    ("Assurance Maladie · Cataracte", "https://www.ameli.fr/assure/sante/themes/cataracte/comprendre-cataracte"), saisie=unique("+Opacification capsulaire", "Endophtalmie", "Rejet de l’implant", "Récidive du cristallin")))
C(Carte("v70-081-23", "081-09", "prises-en-charge", "Cataracte", "unique", 5,
    "Technique chirurgicale de la cataracte la plus utilisée ?",
    ["Phacoémulsification"],
    ["Ultrasons", "Incision de 2 mm"],
    "Prise en charge",
    "Le noyau est fragmenté par ultrasons puis aspiré ; un implant est placé dans le sac capsulaire.",
    ("Assurance Maladie · Cataracte", "https://www.ameli.fr/assure/sante/themes/cataracte/comprendre-cataracte"), saisie=unique("+Phacoémulsification", "Trabéculectomie", "Vitrectomie", "Kératoplastie")))
C(Carte("v70-081-24", "081-09", "complications", "Cataracte", "unique", 5,
    "Chirurgie de cataracte chez un myope fort : quel risque augmente ?",
    ["Décollement de rétine"],
    ["Phosphènes", "Voile périphérique"],
    "Complication",
    "La myopie forte et la chirurgie cristallinienne augmentent le risque de décollement de rétine rhegmatogène.",
    ("Assurance Maladie · Cataracte", "https://www.ameli.fr/assure/sante/themes/cataracte/comprendre-cataracte"), saisie=unique("+Décollement de rétine", "Glaucome aigu", "Zona", "Orgelet")))
C(Carte("v70-081-25", "081-11", "complications", "Iatrogénie oculaire", "unique", 5,
    "Amiodarone : dépôts oculaires typiques, où ?",
    ["Cornée"],
    ["Halos colorés", "Réversibles"],
    "Complication",
    "Les dépôts cornéens de l’amiodarone sont constants et bénins ; la neuropathie optique est rare mais grave.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Cornée", "Macula", "Cristallin", "Vitré")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-081-26", "081-01", "maladies", "Baisse d’acuité progressive", "unique", 5,
    "Adolescent qui change sans cesse de lunettes pour l’astigmatisme : quelle maladie ?",
    ["Kératocône"],
    ["Frottement des yeux", "Topographie de la cornée"],
    "Diagnostic",
    "La cornée s’amincit et prend une forme de cône ; le crosslinking arrête l’évolution.",
    ("Assurance Maladie · Glaucome", "https://www.ameli.fr/assure/sante/themes/glaucome/comprendre-glaucome"), saisie=unique("+Kératocône", "Glaucome congénital", "Cataracte sénile", "DMLA")))
C(Carte("v70-081-27", "081-03", "mecanismes", "Réflexe pupillaire", "unique", 7,
    "Fibres parasympathiques de la pupille : dans quel ganglion font-elles relais ?",
    ["Ciliaire"],
    ["Nerf III", "Orbite"],
    "Mécanisme",
    "Une atteinte du ganglion ciliaire donne la pupille d’Adie.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Ciliaire", "Cervical supérieur", "Géniculé", "Ptérygopalatin")))
C(Carte("v70-081-28", "081-04", "complications", "Mydriase", "unique", 5,
    "Traumatisé crânien comateux, une pupille se dilate et ne réagit plus : que craindre ?",
    ["Engagement temporal"],
    ["Nerf III comprimé", "Urgence neurochirurgicale"],
    "Complication",
    "Le lobe temporal comprime le III contre la tente du cervelet.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Engagement temporal", "Glaucome aigu", "Intoxication aux opioïdes", "Syndrome de Horner")))
C(Carte("v70-081-29", "081-05", "mecanismes", "Examens ophtalmologiques", "unique", 6,
    "Électrorétinogramme : quelle structure explore-t-il ?",
    ["Les photorécepteurs"],
    ["Rétinopathie pigmentaire", "Stimulation lumineuse"],
    "Anatomie",
    "Il enregistre la réponse électrique de la rétine à un flash.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Les photorécepteurs", "La cornée", "Le cristallin", "Les muscles oculomoteurs")))
C(Carte("v70-081-30", "081-06", "mecanismes", "DMLA", "unique", 8,
    "DMLA : quel gène du complément augmente le risque ?",
    ["Facteur H"],
    ["Susceptibilité génétique", "Antécédent familial"],
    "Génétique",
    "Le variant du facteur H augmente fortement le risque, surtout chez le fumeur.",
    ("Assurance Maladie · DMLA", "https://www.ameli.fr/assure/sante/themes/dmla/comprendre-dmla"), saisie=unique("+Facteur H", "Facteur V", "C1 inhibiteur", "Protéine S")))
C(Carte("v70-081-31", "081-08", "maladies", "Maculopathie", "unique", 7,
    "Homme jeune sous corticoïdes, bulle de liquide sous la macula : quel diagnostic ?",
    ["Choriorétinopathie séreuse centrale"],
    ["Stress", "Scotome au milieu du champ"],
    "Repère",
    "Elle guérit souvent seule en 3 mois ; arrêter les corticoïdes.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Choriorétinopathie séreuse centrale", "DMLA exsudative", "Trou maculaire", "Rétinopathie diabétique")))
C(Carte("v70-081-32", "081-09", "etiologies", "Cataracte", "unique", 7,
    "Cataracte à 35 ans et main lente à se relâcher : quelle maladie ?",
    ["Maladie de Steinert"],
    ["Myotonie", "Calvitie précoce"],
    "Étiologie",
    "Dystrophie myotonique : cataracte, troubles de conduction cardiaque, diabète.",
    ("Assurance Maladie · Cataracte", "https://www.ameli.fr/assure/sante/themes/cataracte/comprendre-cataracte"), saisie=unique("+Maladie de Steinert", "Marfan", "Myasthénie", "Sclérose en plaques")))
C(Carte("v70-081-33", "081-11", "signes", "Toxicité rétinienne", "unique", 6,
    "Intoxication rétinienne à l’hydroxychloroquine : quel aspect de la macula ?",
    ["Œil de bœuf"],
    ["Forme avancée", "Irréversible"],
    "Sémiologie",
    "La maculopathie en cible apparaît tard : le dépistage annuel commence à 5 ans.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Œil de bœuf", "Tache rouge cerise", "Étoile maculaire", "Drusen confluents")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-081-34", "081-04", "signes", "Réflexe photomoteur", "unique", 7,
    "Pupilles de la syphilis : que devient la réaction à la lumière ?",
    ["Abolie"],
    ["Accommodation conservée", "Argyll-Robertson"],
    "Sémiologie",
    "Les pupilles se contractent encore de près.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Abolie", "Exagérée", "Normale", "Paradoxale")))
C(Carte("v70-081-35", "081-04", "mecanismes", "Voie pupillaire", "unique", 8,
    "Réflexe photomoteur : où les fibres rétiniennes font-elles relais ?",
    ["Prétectum"],
    ["Mésencéphale dorsal", "Avant le noyau d’Edinger-Westphal"],
    "Mécanisme",
    "Le cortex n’intervient pas : il persiste en cas de cécité corticale.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Prétectum", "Cortex occipital", "Hippocampe", "Thalamus latéral")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-081-36", "081-08", "maladies", "Maculopathies", "unique", 7,
    "Myope fort, baisse de vision et sang maculaire : quelle cause ?",
    ["Néovaisseau choroïdien"],
    ["Atrophie choriorétinienne", "OCT"],
    "Diagnostic",
    "Injections d’anti-VEGF, comme dans la DMLA.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Néovaisseau choroïdien", "Cataracte", "Kératocône", "Trou de la cornée")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-081-37", "081-04", "signes", "Pupille", "unique", 7,
    "Pupilles serrées en éclairant l’œil droit, dilatées en éclairant le gauche : quel nerf lésé ?",
    ["Optique gauche"],
    ["Éclairement alterné", "Déficit afférent"],
    "Anatomie",
    "Les fibres de l’œil gauche conduisent moins bien la lumière.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Optique gauche", "Optique droit", "Oculomoteur gauche", "Oculomoteur droit")))
C(Carte("v70-081-38", "081-04", "signes", "Pupille", "unique", 7,
    "Pupille inerte sous la lampe mais contractée de près : quel nom ?",
    ["Dissociation lumière-accommodation"],
    ["Argyll Robertson, Adie", "Lésion du prétectum"],
    "Sémiologie",
    "Syphilis, diabète, tumeur pinéale.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Dissociation lumière-accommodation", "Anisocorie physiologique", "Mydriase traumatique", "Hippus")))
C(Carte("v70-081-39", "081-06", "signes", "DMLA", "unique", 6,
    "Grille d’Amsler : quelle anomalie signale une forme humide de DMLA ?",
    ["Lignes ondulées"],
    ["Un œil à la fois", "Consulter en urgence"],
    "Sémiologie",
    "À faire chaque semaine à la maison.",
    ("Assurance Maladie · DMLA", "https://www.ameli.fr/assure/sante/themes/dmla/comprendre-dmla"), saisie=unique("+Lignes ondulées", "Couleurs plus vives", "Halos colorés", "Éclairs")))
C(Carte("v70-081-40", "081-06", "medicaments", "DMLA", "unique", 7,
    "DMLA intermédiaire : quels compléments ralentissent l’évolution ?",
    ["Lutéine, zéaxanthine, zinc"],
    ["Formule AREDS2", "Sans effet au stade débutant"],
    "Traitement",
    "Le bêta-carotène est évité chez le fumeur.",
    ("Assurance Maladie · DMLA", "https://www.ameli.fr/assure/sante/themes/dmla/comprendre-dmla"), saisie=unique("+Lutéine, zéaxanthine, zinc", "Fer et cuivre seuls", "Vitamine A à forte dose", "Calcium et magnésium")))
C(Carte("v70-081-41", "081-09", "complications", "Cataracte", "unique", 7,
    "Alphabloquant urinaire et chirurgie de la cataracte : quel syndrome peropératoire ?",
    ["Iris flasque"],
    ["Tamsulosine", "Pupille qui se rétrécit"],
    "Complication",
    "Prévenir l’ophtalmologue avant l’opération.",
    ("Assurance Maladie · Cataracte", "https://www.ameli.fr/assure/sante/themes/cataracte/comprendre-cataracte"), saisie=unique("+Iris flasque", "Œil sec", "Hippus", "Paupière tombante")))
C(Carte("v70-081-42", "081-09", "signes", "Cataracte", "unique", 6,
    "Cataracte sous-capsulaire postérieure : dans quelle situation gêne-t-elle le plus ?",
    ["En pleine lumière"],
    ["Myosis", "Conduite face au soleil"],
    "Sémiologie",
    "Cause classique : corticoïdes.",
    ("Assurance Maladie · Cataracte", "https://www.ameli.fr/assure/sante/themes/cataracte/comprendre-cataracte"), saisie=unique("+En pleine lumière", "Dans la pénombre", "En regardant de côté", "En pleurant")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-081-43", "081-01", "complications", "Altération de la vision", "unique", 7,
    "Antipaludéen de synthèse au long cours : quelle atteinte visuelle dépister ?",
    ["Maculopathie en œil de bœuf"],
    ["Hydroxychloroquine", "Au-delà de 5 mg/kg/j"],
    "Complication",
    "OCT et champ visuel annuels après 5 ans.",
    ("Assurance Maladie · Glaucome", "https://www.ameli.fr/assure/sante/themes/glaucome/comprendre-glaucome"), saisie=unique("+Maculopathie en œil de bœuf", "Cataracte nucléaire", "Glaucome aigu", "Décollement séreux du nourrisson")))
C(Carte("v70-081-44", "081-01", "signes", "Altération de la vision", "unique", 7,
    "Cataracte nucléaire : quel changement paradoxal de la vision de près ?",
    ["Elle s’améliore"],
    ["Myopie d’indice", "Lunettes de lecture inutiles"],
    "Sémiologie",
    "La vision de loin baisse.",
    ("Assurance Maladie · Glaucome", "https://www.ameli.fr/assure/sante/themes/glaucome/comprendre-glaucome"), saisie=unique("+Elle s’améliore", "Elle disparaît", "Elle se dédouble", "Elle devient bleue")))
C(Carte("v70-081-45", "081-03", "medicaments", "Réflexe photomoteur", "unique", 7,
    "Collyre à la pilocarpine diluée (0,1 %) : quelle pupille se contracte fortement ?",
    ["Pupille d’Adie"],
    ["Hypersensibilité de dénervation", "Mydriase"],
    "Traitement",
    "La pupille normale ne réagit pas à cette dose.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Pupille d’Adie", "Pupille normale", "Pupille de Horner", "Pupille atropinique")))
C(Carte("v70-081-46", "081-03", "mecanismes", "Réflexe photomoteur", "unique", 7,
    "Voie sympathique de l’œil : où passe son deuxième neurone ?",
    ["Sommet du poumon"],
    ["Ganglion cervical supérieur ensuite", "Pancoast-Tobias"],
    "Mécanisme",
    "D’où la radiographie de l’apex.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Sommet du poumon", "Sinus frontal", "Canal optique", "Conduit auditif interne")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-081-47", "081-03", "signes", "Réflexe photomoteur", "unique", 7,
    "Accommodation-convergence : que font les pupilles en regardant de près ?",
    ["Elles se contractent"],
    ["Triade avec convergence", "Fibres du III"],
    "Sémiologie",
    "Conservé dans le signe d’Argyll Robertson.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Elles se contractent", "Elles se dilatent", "Elles restent fixes", "Elles deviennent inégales")))
C(Carte("v70-081-48", "081-03", "mecanismes", "Réflexe photomoteur", "unique", 7,
    "Quel relais du mésencéphale reçoit l’information lumineuse du réflexe ?",
    ["Noyau prétectal"],
    ["Avant le noyau d’Edinger-Westphal", "Vers les deux côtés"],
    "Mécanisme",
    "D’où le réflexe consensuel.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Noyau prétectal", "Corps genouillé latéral", "Noyau rouge", "Colliculus inférieur")))
C(Carte("v70-081-49", "081-05", "imagerie", "Ophtalmologie", "unique", 7,
    "Examen de la chambre antérieure : quel instrument ?",
    ["Lampe à fente"],
    ["Tyndall, hypopion", "Grossissement"],
    "Exploration",
    "Avec verre d’indentation : angle irido-cornéen.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Lampe à fente", "Autoréfractomètre", "Champ visuel", "Skiascope")))
C(Carte("v70-081-50", "081-05", "imagerie", "Ophtalmologie", "unique", 7,
    "Cristallin opaque : quel paramètre l’échographie A mesure-t-elle ?",
    ["Longueur axiale"],
    ["Calcul de l’implant", "Avant chirurgie"],
    "Imagerie",
    "Biométrie.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Longueur axiale", "Pression", "Épaisseur cornéenne", "Acuité")))
C(Carte("v70-081-51", "081-07", "etiologies", "DMLA", "unique", 7,
    "DMLA : quel est le premier facteur de risque ?",
    ["Âge"],
    ["Rare avant 50 ans", "Un quart après 75 ans"],
    "Étiologie",
    "Le tabac est le premier modifiable.",
    ("Assurance Maladie · DMLA", "https://www.ameli.fr/assure/sante/themes/dmla/comprendre-dmla"), saisie=unique("+Âge", "Diabète", "Myopie", "Hypertonie oculaire")))
C(Carte("v70-081-52", "081-07", "sante-publique", "DMLA", "unique", 7,
    "DMLA : combien de personnes touchées en France environ ?",
    ["Plus d’un million"],
    ["Toutes formes", "Vieillissement"],
    "Santé publique",
    "Nombre appelé à croître.",
    ("Assurance Maladie · DMLA", "https://www.ameli.fr/assure/sante/themes/dmla/comprendre-dmla"), saisie=unique("+Plus d’un million", "Cinquante mille", "Cent mille", "Vingt millions")))
C(Carte("v70-081-53", "081-07", "etiologies", "DMLA", "unique", 7,
    "DMLA : quel facteur alimentaire protège ?",
    ["Poissons gras et légumes verts"],
    ["Oméga-3", "Lutéine et zéaxanthine"],
    "Risque",
    "Régime méditerranéen.",
    ("Assurance Maladie · DMLA", "https://www.ameli.fr/assure/sante/themes/dmla/comprendre-dmla"), saisie=unique("+Poissons gras et légumes verts", "Sucres rapides", "Viande rouge", "Laitages entiers")))
C(Carte("v70-081-54", "081-10", "sante-publique", "Cataracte", "unique", 7,
    "Cécité dans le monde : quelle première cause curable ?",
    ["Cataracte"],
    ["Chirurgie d’un quart d’heure", "Pays à faible revenu"],
    "Santé publique",
    "En France, geste le plus pratiqué.",
    ("Assurance Maladie · Cataracte", "https://www.ameli.fr/assure/sante/themes/cataracte/comprendre-cataracte"), saisie=unique("+Cataracte", "Trachome", "Onchocercose", "DMLA")))
C(Carte("v70-081-55", "081-10", "etiologies", "Cataracte", "unique", 7,
    "Cataracte du sujet jeune : quelle première question sur les traitements ?",
    ["Corticoïdes"],
    ["Aussi par voie inhalée", "Sous-capsulaire postérieure"],
    "Étiologie",
    "Penser aussi au traumatisme.",
    ("Assurance Maladie · Cataracte", "https://www.ameli.fr/assure/sante/themes/cataracte/comprendre-cataracte"), saisie=unique("+Corticoïdes", "Inhibiteurs de la pompe", "Contraception", "Paracétamol")))
C(Carte("v70-081-56", "081-10", "etiologies", "Cataracte", "unique", 7,
    "Cataracte bilatérale chez l’adulte jeune : quelle maladie musculaire évoquer ?",
    ["Myotonie de Steinert"],
    ["Calvitie, chute des paupières", "Transmission dominante"],
    "Étiologie",
    "Risque de bloc cardiaque.",
    ("Assurance Maladie · Cataracte", "https://www.ameli.fr/assure/sante/themes/cataracte/comprendre-cataracte"), saisie=unique("+Myotonie de Steinert", "Myasthénie", "Dermatomyosite", "Myopathie de Duchenne")))
C(Carte("v70-081-57", "081-11", "medicaments", "Toxicité oculaire", "unique", 7,
    "Éthambutol : quel signe visuel alerte d’abord ?",
    ["Dyschromatopsie rouge-vert"],
    ["Dose-dépendant", "Bilan avant traitement"],
    "Traitement",
    "Arrêt immédiat du médicament.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Dyschromatopsie rouge-vert", "Diplopie", "Mouches volantes", "Photophobie")))
C(Carte("v70-081-58", "081-11", "medicaments", "Toxicité oculaire", "unique", 7,
    "Sildénafil : quel trouble visuel transitoire ?",
    ["Vision bleutée"],
    ["Inhibition de la PDE6", "Quelques heures"],
    "Traitement",
    "Neuropathie ischémique rare.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Vision bleutée", "Vision double", "Cécité nocturne", "Champ tubulaire")))
C(Carte("v71-081-01", "081-09", "medicaments", "Cataracte secondaire", "unique", 6,
    "Cataracte secondaire, gêne visuelle nette : quel traitement ?",
    ["Ouverture au laser YAG"],
    ["Baisse d’acuité progressive", "Œil déjà opéré"],
    "Traitement",
    "L’opacification de la capsule postérieure survient des mois ou des années après l’opération. Un geste au laser, en consultation, rétablit la vision.",
    ("Assurance Maladie · Cataracte", "https://www.ameli.fr/assure/sante/themes/cataracte/comprendre-cataracte"), saisie=unique("+Ouverture au laser YAG", "Nouvelle phacoémulsification", "Photocoagulation au laser argon", "Injection intravitréenne")))
C(Carte("v71-081-02", "081-09", "complications", "Infection après cataracte", "unique", 7,
    "Baisse de vision douloureuse dans la semaine suivant une chirurgie de cataracte : quelle complication ?",
    ["Endophtalmie"],
    ["Hypopion", "Urgence du jour même"],
    "Complication",
    "Infection intraoculaire : prélèvements et antibiotiques intravitréens le jour même, car le pronostic visuel est engagé en quelques heures.",
    ("Assurance Maladie · Cataracte", "https://www.ameli.fr/assure/sante/themes/cataracte/comprendre-cataracte"), saisie=unique("+Endophtalmie", "Kératite sèche", "Conjonctivite allergique", "Épisclérite")))
