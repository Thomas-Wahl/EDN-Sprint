"""Item 84 · Glaucomes."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

COUF = ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr")
EGS = ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines")
HAS = ("HAS · Glaucome primitif à angle ouvert, dépistage", "https://www.has-sante.fr")
ANSM = ("ANSM · Médicaments contre-indiqués en cas de glaucome par fermeture de l’angle", "https://ansm.sante.fr")

LOT = Lot(items=[84], theme={84: "ophtalmo"}, icone={84: "eye"}, etiquette={84: "Glaucome"})
C = LOT.cartes.append

C(Carte("glc-def", "84-01", "maladies", "Glaucome primitif à angle ouvert", "multi", 2,
    "Éléments de définition du glaucome primitif à angle ouvert ?",
    ["Neuropathie optique progressive, angle ouvert, déficit du champ visuel"],
    ["Excavation papillaire", "PIO souvent élevée, pas toujours"],
    "Nerf",
    "Le GPAO est une neuropathie optique chronique et progressive : perte des fibres optiques avec excavation papillaire et altération du champ visuel, angle iridocornéen ouvert ; la pression intra-oculaire est souvent élevée mais pas obligatoirement.",
    EGS, saisie=multiple("+Neuropathie optique progressive", "+Angle iridocornéen ouvert", "+Altération du champ visuel", "PIO supérieure à 21 mmHg", "Œil rouge douloureux")))
C(Carte("glc-pio", "84-02", "seuils", "Mesure de la pression intra-oculaire", "truefalse", 3,
    "Vrai ou faux sur la mesure de la pression intra-oculaire",
    ["Normale 10 à 21 mmHg ; corrigée par la pachymétrie"],
    ["Tonomètre à aplanation", "Cornée épaisse : surestimation"],
    "Pachymétrie",
    "PIO normale : 10 à 21 mmHg, mesurée par tonomètre à aplanation (Goldmann, référence) ou à air pulsé. Une cornée épaisse surestime la PIO, une cornée fine (ou opérée de chirurgie réfractive) la sous-estime : on interprète la PIO avec la pachymétrie.",
    COUF, saisie=vrai_faux("V Une cornée épaisse surestime la PIO | Une cornée épaisse sous-estime la PIO", "V La chirurgie réfractive fait sous-estimer la PIO | La chirurgie réfractive fait surestimer la PIO",
                           "F La PIO normale dépasse 25 mmHg | La PIO normale est inférieure à 21 mmHg", "V Le tonomètre de Goldmann est la référence | Le tonomètre à air est la référence")))
C(Carte("glc-fdr", "84-03", "etiologies", "Facteurs de risque du GPAO", "multi", 1,
    "Facteurs de risque du glaucome primitif à angle ouvert ?",
    ["Âge, antécédents familiaux, PIO élevée, myopie forte, mélanoderme"],
    ["Dépistage dès 40 ans", "Cornée fine"],
    "Risque",
    "Facteurs de risque : âge (après 40 ans), antécédents familiaux, hypertonie oculaire, myopie forte, origine africaine ou antillaise, cornée fine, corticothérapie prolongée (glaucome cortisonique).",
    EGS, saisie=multiple("+Âge supérieur à 40 ans", "+Antécédent familial", "+Myopie forte", "+Origine afro-caribéenne", "Hypermétropie forte", "Âge inférieur à 20 ans")))
C(Carte("glc-physio", "84-04", "mecanismes", "Physiopathologie du GPAO", "single", 4,
    "Mécanisme lésionnel du glaucome primitif à angle ouvert ?",
    ["Apoptose des cellules ganglionnaires"],
    ["Perte accélérée des fibres optiques", "Irréversible"],
    "Mort cellulaire",
    "Le GPAO est une perte accélérée des fibres optiques par apoptose des cellules ganglionnaires rétiniennes, favorisée par la PIO et des facteurs vasculaires ; les lésions sont irréversibles.",
    COUF, saisie=unique("+Apoptose ganglionnaire rétinienne", "Inflammation de l’uvée", "Occlusion de l’artère centrale de la rétine", "Fermeture de l’angle")))
C(Carte("glc-formes", "84-05", "maladies", "Formes cliniques du GPAO", "truefalse", 3,
    "Vrai ou faux sur les formes de glaucome primitif à angle ouvert",
    ["Forme à pression normale possible"],
    ["PIO élevée ou normale", "Hypertonie oculaire isolée"],
    "PIO",
    "Deux formes : à PIO élevée (la plus fréquente) et à pression normale. Une hypertonie oculaire isolée, sans atteinte du nerf optique ni du champ visuel, n’est pas un glaucome mais un facteur de risque.",
    EGS, saisie=vrai_faux("V Un glaucome peut exister avec une PIO normale | Un glaucome exige une PIO élevée", "F Une hypertonie isolée suffit au diagnostic de glaucome | Une hypertonie isolée ne suffit pas au diagnostic de glaucome",
                          "V La forme à PIO élevée est la plus fréquente | La forme à pression normale est la plus fréquente", "V Le traitement abaisse la PIO dans les deux formes | Le traitement n’abaisse la PIO que dans la forme hypertensive")))
C(Carte("glc-atteinte", "84-06", "signes", "Atteinte structurale et fonctionnelle", "sort", 3,
    "Range chaque anomalie : structurale ou fonctionnelle ?",
    ["Structure : excavation, OCT ; fonction : champ visuel"],
    ["Longtemps asymptomatique", "Vision centrale préservée"],
    "Structure et fonction",
    "Structure : excavation papillaire élargie ou asymétrique, encoche de l’anneau neurorétinien, amincissement des fibres à l’OCT. Fonction : déficits du champ visuel (scotome arciforme de Bjerrum, ressaut nasal), vision centrale longtemps conservée, d’où une maladie longtemps asymptomatique.",
    COUF, saisie=tri("Structurale", "Fonctionnelle", a=["Excavation papillaire élargie", "Amincissement des fibres à l’OCT"],
                     b=["Scotome arciforme", "Ressaut nasal"])))
C(Carte("glc-ttt", "84-07", "prises-en-charge", "Objectif du traitement", "single", 1,
    "Seul objectif thérapeutique démontré du GPAO ?",
    ["Baisser la pression intra-oculaire"],
    ["Objectif individuel", "Collyres, laser, chirurgie"],
    "Tonométrie",
    "Le seul traitement démontré du GPAO est la baisse de la PIO jusqu’à une pression cible individuelle, par collyres, laser ou chirurgie ; il freine l’évolution sans récupérer les lésions.",
    EGS, saisie=unique("+Baisser la PIO", "Corticothérapie locale", "Vasodilatateurs", "Antioxydants oraux")))
C(Carte("glc-ttt2", "84-07", "prises-en-charge", "Suivi du traitement", "truefalse", 2,
    "Vrai ou faux sur le traitement du GPAO",
    ["Traitement à vie, suivi régulier"],
    ["Observance", "Lésions irréversibles"],
    "Chronique",
    "Le traitement est à vie, avec suivi (PIO, champ visuel, OCT) et éducation à l’observance. Il ne récupère pas les lésions déjà constituées.",
    EGS, saisie=vrai_faux("V Le traitement est à vie | Le traitement dure 6 mois", "F Les déficits du champ visuel régressent sous traitement | Les déficits du champ visuel ne régressent pas sous traitement", "V L’observance est un enjeu majeur | L’observance est sans importance",
                          "V La PIO cible est individuelle | La PIO cible est identique d’un patient à l’autre")))
C(Carte("glc-classes", "84-08", "medicaments", "Collyres hypotonisants", "match", 3,
    "Associe chaque collyre à son effet indésirable ou contre-indication",
    ["Bêtabloquant : contre-indiqué dans l’asthme"],
    ["Effets systémiques", "Allongement des cils"],
    "Tolérance",
    "Prostaglandines (latanoprost) : hyperhémie conjonctivale, allongement des cils, pigmentation de l’iris. Bêtabloquants (timolol) : contre-indiqués dans l’asthme, la BPCO sévère, la bradycardie et les BAV. Inhibiteurs de l’anhydrase carbonique : allergie aux sulfamides ; acétazolamide oral : hypokaliémie, paresthésies. Alpha-2 agonistes (brimonidine) : contre-indiqués avant 2 ans, allergie.",
    ANSM, saisie=appariement(("Timolol", "Contre-indiqué dans l’asthme"), ("Latanoprost", "Allongement des cils"), ("Brimonidine", "Contre-indiquée avant 2 ans"), ("Acétazolamide oral", "Hypokaliémie"))))
C(Carte("glc-depist", "84-09", "prises-en-charge", "Dépistage du GPAO", "multi", 2,
    "Modalités du dépistage du GPAO ?",
    ["Dès 40 ans : PIO, fond d’œil, examen du nerf optique"],
    ["Plus tôt si antécédent familial", "Maladie silencieuse"],
    "40 ans",
    "Dépistage lors d’un examen ophtalmologique dès 40 ans (plus tôt si facteur de risque) : mesure de la PIO, examen de la papille au fond d’œil, complétés si besoin par champ visuel, OCT et pachymétrie. La maladie est silencieuse jusqu’à un stade avancé.",
    HAS, saisie=multiple("+Mesure de la PIO", "+Examen de la papille", "+À partir de 40 ans", "Angiographie", "Dépistage seulement en cas de baisse de vision")))
C(Carte("glc-meca", "84-10", "mecanismes", "Mécanismes des collyres", "match", 4,
    "Associe chaque classe à son mécanisme",
    ["Prostaglandines : écoulement uvéoscléral"],
    ["Production ou évacuation de l’humeur aqueuse", "Trabéculum"],
    "Humeur aqueuse",
    "Prostaglandines : augmentent l’écoulement uvéoscléral. Bêtabloquants et inhibiteurs de l’anhydrase carbonique : diminuent la sécrétion d’humeur aqueuse. Alpha-2 agonistes : diminuent la sécrétion et augmentent l’écoulement uvéoscléral. Pilocarpine : augmente l’écoulement trabéculaire par myosis.",
    COUF, saisie=appariement(("Latanoprost", "Augmente l’écoulement uvéoscléral"), ("Timolol", "Diminue la sécrétion d’humeur aqueuse"), ("Pilocarpine", "Augmente l’écoulement trabéculaire"))))
C(Carte("glc-laser", "84-11", "prises-en-charge", "Traitements non pharmacologiques", "match", 4,
    "Associe chaque technique à son indication",
    ["Trabéculoplastie laser : GPAO"],
    ["Laser ou chirurgie filtrante", "Iridotomie : angle fermé"],
    "Techniques",
    "GPAO : trabéculoplastie laser sélective (en première intention ou en complément), chirurgie filtrante (trabéculectomie, sclérectomie profonde) si échec. Glaucome par fermeture de l’angle : iridotomie périphérique au laser, sur les deux yeux.",
    EGS, saisie=appariement(("Trabéculoplastie sélective", "GPAO"), ("Trabéculectomie", "GPAO non contrôlé"), ("Iridotomie périphérique au laser", "Fermeture de l’angle"))))
C(Carte("glc-gafa", "84-12", "signes", "Crise de glaucome aigu par fermeture de l’angle", "multi", 1,
    "Signes d’une crise de glaucome aigu par fermeture de l’angle ?",
    ["Œil rouge douloureux, baisse de vision, mydriase aréflexique, œil dur"],
    ["Signes digestifs trompeurs", "Halos colorés"],
    "Œil dur",
    "Crise : douleur oculaire intense irradiant à l’hémicrâne, baisse brutale de la vision, halos colorés, nausées et vomissements ; œil rouge avec cercle périkératique, œdème de cornée, mydriase aréflexique semi-dilatée, chambre antérieure étroite, œil dur à la palpation (PIO souvent > 50 mmHg).",
    COUF, saisie=multiple("+Mydriase aréflexique", "+Œil dur à la palpation", "+Vomissements", "+Baisse brutale de la vision", "Myosis serré", "Œil blanc indolore")))
C(Carte("glc-gafa2", "84-12", "signes", "Glaucome aigu trompeur", "single", 3,
    "Céphalée, vomissements et œil rouge chez une femme hypermétrope : diagnostic à éliminer ?",
    ["Glaucome aigu par fermeture de l’angle"],
    ["Tableau digestif ou neurologique trompeur", "Palper les globes"],
    "Trompeur",
    "Les vomissements et la céphalée peuvent faire égarer vers une urgence digestive ou neurologique : devant tout œil rouge douloureux avec baisse de vision, rechercher un glaucome aigu (pupille, palpation, PIO).",
    COUF, saisie=unique("+Glaucome aigu par fermeture", "Migraine avec aura", "Conjonctivite bactérienne purulente", "Hémorragie sous-conjonctivale")))
C(Carte("glc-gafa-fdr", "84-13", "etiologies", "Facteurs de risque et déclenchants", "sort", 3,
    "Range chaque élément : terrain prédisposant ou facteur déclenchant ?",
    ["Terrain : hypermétropie ; déclenchant : mydriase"],
    ["Angle étroit", "Médicaments anticholinergiques"],
    "Terrain et déclencheur",
    "Terrain : angle étroit, hypermétropie, âge, sexe féminin, origine asiatique, cristallin épais (cataracte). Déclenchants : mydriase (obscurité, stress), médicaments (anticholinergiques, antidépresseurs tricycliques, antihistaminiques, sympathomimétiques, collyres mydriatiques, topiramate).",
    ANSM, saisie=tri("Terrain prédisposant", "Facteur déclenchant", a=["Hypermétropie", "Angle iridocornéen étroit", "Cristallin épais"],
                     b=["Collyre mydriatique", "Antidépresseur tricyclique", "Obscurité"])))
C(Carte("glc-urgence", "84-14", "prises-en-charge", "Urgence du glaucome aigu", "truefalse", 1,
    "Vrai ou faux sur la crise de glaucome aigu par fermeture de l’angle",
    ["Urgence menaçant la vision en quelques heures"],
    ["Avis ophtalmologique immédiat", "Œil adelphe à protéger"],
    "Urgence",
    "La crise de glaucome aigu par fermeture de l’angle est une urgence : la PIO très élevée peut entraîner une cécité définitive en quelques heures. Traitement immédiat et avis ophtalmologique, puis prévention sur l’œil adelphe.",
    COUF, saisie=vrai_faux("V La cécité peut survenir en quelques heures | La cécité ne survient qu’après plusieurs mois", "V L’autre œil est à risque | L’autre œil est sans risque", "F Un traitement à la consultation de la semaine suivante suffit | Le traitement est une urgence immédiate",
                           "F Un collyre mydriatique aide l’examen | Un collyre mydriatique est contre-indiqué")))
C(Carte("glc-urgence2", "84-14", "medicaments", "Collyres et glaucome par fermeture de l’angle", "multi", 3,
    "Médicaments à risque de déclencher une crise chez un patient à angle étroit ?",
    ["Anticholinergiques, tricycliques, antihistaminiques, mydriatiques"],
    ["Notice : glaucome par fermeture de l’angle", "Pas le GPAO"],
    "Angle étroit",
    "Sont contre-indiqués en cas d’angle étroit non traité : atropiniques (y compris oxybutynine, scopolamine), tricycliques, antihistaminiques H1 sédatifs, sympathomimétiques, collyres mydriatiques, topiramate. Ils ne sont pas contre-indiqués dans le GPAO.",
    ANSM, saisie=multiple("+Amitriptyline", "+Scopolamine", "+Collyre à la tropicamide", "+Hydroxyzine", "Paracétamol", "Pilocarpine")))
C(Carte("glc-gafa-ttt", "84-15", "prises-en-charge", "Traitement d’urgence du glaucome aigu", "order", 3,
    "Ordonne la prise en charge d’une crise de glaucome aigu",
    ["Hypotonisants généraux et locaux, myotique, iridotomie bilatérale"],
    ["Acétazolamide IV, mannitol", "Puis laser"],
    "Séquence",
    "Baisser la PIO : acétazolamide IV, mannitol IV si besoin, collyres hypotonisants (bêtabloquant, alpha-2 agoniste) ; puis pilocarpine une fois la PIO abaissée ; antalgiques, antiémétiques ; enfin iridotomie périphérique au laser sur les deux yeux.",
    COUF, saisie=ordre("Acétazolamide IV et collyres hypotonisants", "Mannitol IV si PIO toujours élevée", "Pilocarpine après baisse de la PIO", "Iridotomie laser des deux yeux")))

LOT.combos += [
    ("GPAO", ["glc-def", "glc-fdr", "glc-atteinte", "glc-ttt", "glc-classes"]),
    ("Fermeture de l’angle", ["glc-gafa", "glc-gafa-fdr", "glc-urgence", "glc-gafa-ttt"]),
]

# --- variantes 2026-12 ---
C(Carte("glc-v-urg", "084-14", "medicaments", "Traitement de la crise de glaucome aigu", "single", 6,
    "Crise de glaucome aigu par fermeture de l’angle : traitement médical immédiat ?",
    ["Acétazolamide IV"],
    ["Anhydrase", "Myotique", "Hyperosmolaire"],
    "Baisser la pression vite",
    "Crise de fermeture de l’angle : urgence menaçant la vision en quelques heures. Traitement : acétazolamide IV, mannitol, collyres hypotonisants et myotique (pilocarpine) une fois la pression baissée, puis iridotomie périphérique au laser des deux yeux. Proscrire les mydriatiques et anticholinergiques.",
    COUF, saisie=unique("+Acétazolamide IV", "Collyre mydriatique", "Corticoïdes oraux", "Antibiotique local")))
C(Carte("glc-v-def", "084-01", "maladies", "Définition du GPAO", "single", 6,
    "Neuropathie optique progressive, excavation papillaire, angle ouvert ?",
    ["Glaucome chronique"],
    ["Papille", "Scotome", "Lent"],
    "Silencieux",
    "Glaucome primitif à angle ouvert : neuropathie optique chronique progressive avec excavation papillaire et déficit du champ visuel correspondant, angle iridocornéen ouvert, souvent associée à une PIO élevée (mais pas toujours : glaucome à pression normale). Asymptomatique jusqu’à un stade avancé.",
    EGS, saisie=unique("+Glaucome chronique", "Névrite optique", "Neuropathie ischémique", "Kératocône")))
C(Carte("glc-v-fdr", "084-03", "etiologies", "Facteurs de risque du GPAO", "truefalse", 6,
    "Facteurs de risque du glaucome à angle ouvert : vrai ou faux ?",
    ["Âge, hérédité, PIO, myopie"],
    ["Famille", "Pression", "Réfraction"],
    "Dépister",
    "Facteurs de risque : âge (> 40 ans), antécédents familiaux, PIO élevée, myopie forte, mélanodermie, cornée fine, diabète discuté. Une PIO normale n’élimine pas le glaucome : examen de la papille et champ visuel.",
    HAS, saisie=vrai_faux("V Un antécédent familial augmente le risque | Un antécédent familial diminue le risque",
                          "V Le risque augmente avec l’âge | Le risque diminue avec l’âge",
                          "F Une PIO normale élimine le glaucome | Une PIO normale n’élimine pas le glaucome")))
C(Carte("glc-v-ttt", "084-07", "medicaments", "Traitement du GPAO", "single", 6,
    "Glaucome primitif à angle ouvert découvert : traitement de première intention ?",
    ["Collyre prostaglandine"],
    ["Latanoprost", "Le soir", "Hypotonisant"],
    "Baisser la PIO",
    "Le seul traitement démontré du GPAO est la baisse de la PIO : collyres (analogues des prostaglandines en première intention, bêtabloquants, inhibiteurs de l’anhydrase carbonique, alpha-agonistes), trabéculoplastie laser, chirurgie filtrante. Traitement à vie, suivi régulier (PIO, papille, champ visuel).",
    EGS, saisie=unique("+Collyre prostaglandine", "Corticoïdes en collyre", "Atropine en collyre", "Vitamine A")))
C(Carte("glc-v-gafa", "084-12", "signes", "Signes du glaucome aigu", "truefalse", 5,
    "Crise de glaucome aigu par fermeture de l’angle : vrai ou faux ?",
    ["Œil rouge, dur, douloureux, mydriase"],
    ["Pupille", "Palpation", "Vomissements"],
    "Urgence oculaire",
    "Signes : œil rouge très douloureux, baisse de vision brutale, halos colorés, semi-mydriase aréflexique, œdème de cornée, œil dur à la palpation, céphalées, nausées et vomissements (piège digestif). Terrain : hypermétrope, sujet âgé, après mydriase ou médicament anticholinergique.",
    COUF, saisie=vrai_faux("V La pupille est en semi-mydriase aréflexique | La pupille est en myosis réactif",
                           "V L’œil est dur à la palpation | L’œil est mou à la palpation",
                           "F La crise est indolore | La crise est très douloureuse")))
C(Carte("glc-w-urg-delai", "084-14", "prises-en-charge", "Glaucome aigu par fermeture de l’angle", "single", 6,
    "Crise de glaucome aigu par fermeture de l’angle : délai de prise en charge ?",
    ["Urgence immédiate"],
    ["Heures", "Nerf optique", "Pronostic"],
    "Cécité possible",
    "La crise de fermeture de l’angle menace la vision en quelques heures (PIO très élevée) : hypotonisants en urgence, puis iridotomie périphérique bilatérale au laser.",
    COUF, saisie=unique("+Urgence immédiate", "Consultation dans le mois", "Dans la semaine", "Surveillance simple et contrôle de la pression à trois mois")))
C(Carte("glc-w-urg-medic", "084-14", "medicaments", "Glaucome aigu iatrogène", "single", 6,
    "Médicament pouvant déclencher une crise de fermeture de l’angle chez un hypermétrope ?",
    ["Anticholinergique"],
    ["Mydriase", "Atropinique", "Effet indésirable"],
    "Dilatation pupillaire",
    "Les médicaments mydriatiques (anticholinergiques, tricycliques, antihistaminiques H1, certains sérotoninergiques, sympathomimétiques) peuvent déclencher une crise chez un sujet à angle étroit.",
    ANSM, saisie=unique("+Anticholinergique", "Paracétamol", "Statine", "Inhibiteur de la pompe à protons au long cours")))
C(Carte("glc-w-def-excav", "084-01", "signes", "Glaucome primitif à angle ouvert", "single", 6,
    "Signe du fond d’œil caractéristique du glaucome chronique ?",
    ["Excavation papillaire élargie"],
    ["Cup/disc", "Anneau neurorétinien", "Papille"],
    "Perte de fibres",
    "Le GPAO est une neuropathie optique progressive avec excavation papillaire élargie (rapport cup/disc augmenté), amincissement de l’anneau neurorétinien et déficit du champ visuel, angle ouvert.",
    EGS, saisie=unique("+Excavation papillaire élargie", "Œdème papillaire", "Drusen maculaires", "Hémorragies en flammèches péripapillaires multiples")))
C(Carte("glc-w-fdr-age", "084-03", "maladies", "Facteurs de risque du GPAO", "single", 6,
    "Recommandation de dépistage du glaucome chez un sujet sans facteur de risque ?",
    ["Examen ophtalmologique après 40 ans"],
    ["Âge", "Pression", "Fond d’œil"],
    "Dépistage",
    "Le GPAO est asymptomatique longtemps : examen ophtalmologique (PIO, papille) recommandé à partir de 40-45 ans, plus tôt et plus souvent en cas d’antécédent familial, de myopie forte ou de mélanoderme.",
    HAS, saisie=unique("+Examen ophtalmologique après 40 ans", "Pas de dépistage", "Champ visuel annuel dès 10 ans", "IRM cérébrale et des nerfs optiques chaque année")))
C(Carte("glc-w-ttt-pg", "084-07", "medicaments", "Traitement du GPAO", "single", 6,
    "Collyre prostaglandine : effet indésirable fréquent ?",
    ["Hyperhémie conjonctivale"],
    ["Œil rouge", "Cils", "Iris"],
    "Effet local",
    "Les analogues des prostaglandines (latanoprost) donnent hyperhémie conjonctivale, allongement des cils, pigmentation de l’iris et des paupières ; ils sont en première intention (une goutte le soir).",
    COUF, saisie=unique("+Hyperhémie conjonctivale", "Bradycardie", "Bronchospasme", "Hypoglycémie chez le diabétique")))
C(Carte("glc-w-ttt-suivi", "084-07", "prises-en-charge", "Traitement du GPAO", "single", 6,
    "Glaucome traité : examen de suivi évaluant la progression fonctionnelle ?",
    ["Champ visuel"],
    ["Périmétrie", "Fonction", "Déficit"],
    "Progression",
    "Le suivi du GPAO repose sur la PIO (objectif cible), le champ visuel (fonction) et l’OCT du nerf optique (structure) ; l’observance des collyres est essentielle.",
    EGS, saisie=unique("+Champ visuel", "Angiographie", "Électrorétinogramme", "Mesure de l’acuité visuelle de près")))
C(Carte("glc-w-gafa-pupille", "084-12", "signes", "Crise de glaucome aigu", "single", 6,
    "Crise de fermeture de l’angle : aspect de la pupille ?",
    ["Mydriase aréflexique"],
    ["Iris", "Réflexe", "Diamètre"],
    "Pupille figée",
    "Signes : œil rouge très douloureux, baisse de vision, halos colorés, cornée œdémateuse, chambre antérieure étroite, semi-mydriase aréflexique, œil dur ; nausées et vomissements possibles.",
    COUF, saisie=unique("+Mydriase aréflexique", "Myosis serré", "Pupille normale", "Anisocorie avec ptosis du même côté")))
C(Carte("glc-w-gafa-digest", "084-12", "signes", "Crise de glaucome aigu", "single", 6,
    "Crise de glaucome aigu : piège diagnostique fréquent aux urgences ?",
    ["Tableau digestif"],
    ["Vomissements", "Nausées", "Douleur abdominale"],
    "Signes généraux",
    "Les nausées et vomissements intenses peuvent égarer vers une cause digestive ou neurologique : examiner les yeux devant une céphalée avec vomissements.",
    COUF, saisie=unique("+Tableau digestif", "Fièvre élevée", "Diarrhée", "Éruption cutanée diffuse du tronc")))
C(Carte("glc-w-classes-bb", "084-08", "medicaments", "Collyres antiglaucomateux", "single", 6,
    "Collyre bêtabloquant : contre-indication ?",
    ["Asthme"],
    ["Bronches", "Passage systémique", "Respiration"],
    "Effet général",
    "Les collyres bêtabloquants (timolol) ont un passage systémique : contre-indiqués dans l’asthme, la BPCO sévère, la bradycardie et les blocs auriculoventriculaires.",
    ANSM, saisie=unique("+Asthme", "Diabète", "HTA", "Hypercholestérolémie familiale")))
C(Carte("glc-w-meca-ica", "084-10", "mecanismes", "Mécanismes des collyres", "single", 6,
    "Inhibiteurs de l’anhydrase carbonique : mécanisme hypotonisant ?",
    ["Baisse de la sécrétion d’humeur aqueuse"],
    ["Corps ciliaire", "Production", "Acétazolamide"],
    "Moins de production",
    "Bêtabloquants, inhibiteurs de l’anhydrase carbonique et alpha-2 agonistes réduisent la sécrétion d’humeur aqueuse ; prostaglandines et myotiques augmentent son évacuation.",
    COUF, saisie=unique("+Baisse de la sécrétion d’humeur aqueuse", "Myosis", "Dilatation pupillaire", "Augmentation de l’écoulement uvéoscléral")))
C(Carte("glc-w-laser-irido", "084-11", "prises-en-charge", "Traitement non pharmacologique", "single", 6,
    "Glaucome par fermeture de l’angle : traitement laser de référence ?",
    ["Iridotomie périphérique"],
    ["Iris", "Orifice", "Bilatéral"],
    "Court-circuit du bloc pupillaire",
    "L’iridotomie périphérique au laser crée une communication entre chambres postérieure et antérieure ; elle est faite des deux côtés. Le GPAO peut bénéficier d’une trabéculoplastie laser ou d’une chirurgie filtrante.",
    COUF, saisie=unique("+Iridotomie périphérique", "Trabéculoplastie", "Photocoagulation rétinienne", "Kératotomie radiaire")))
C(Carte("glc-w-gafa-mannitol", "084-15", "medicaments", "Traitement en urgence", "single", 6,
    "Crise de fermeture de l’angle : traitement hyperosmolaire IV possible ?",
    ["Mannitol"],
    ["Osmotique", "Vitré", "Déshydratation"],
    "Hypotonisant général",
    "Traitement de la crise : acétazolamide IV, agents hyperosmolaires (mannitol), collyres hypotonisants, puis myotique (pilocarpine) quand la PIO baisse, et iridotomie bilatérale.",
    COUF, saisie=unique("+Mannitol", "Glucosé 5 %", "Sérum salé hypotonique", "Atropine en collyre")))
C(Carte("glc-w-pio-pachy", "084-02", "methodologie", "Mesure de la PIO", "single", 6,
    "Cornée épaisse : effet sur la PIO mesurée ?",
    ["Surestimation"],
    ["Pachymétrie", "Aplanation", "Correction"],
    "Biais de mesure",
    "La tonométrie à aplanation est influencée par l’épaisseur cornéenne : une cornée épaisse surestime la PIO, une cornée fine la sous-estime ; la pachymétrie permet de corriger.",
    EGS, saisie=unique("+Surestimation", "Sous-estimation", "Pas d’effet", "Mesure ininterprétable à l’aplanation")))
C(Carte("glc-w-formes-pn", "084-05", "maladies", "Formes du GPAO", "single", 6,
    "Neuropathie glaucomateuse avec PIO restant inférieure à 21 mmHg : forme ?",
    ["Glaucome à pression normale"],
    ["Vasculaire", "Perfusion", "Seuil"],
    "Sans hypertonie",
    "Le GPAO peut survenir avec une PIO élevée ou normale (glaucome à pression normale, facteurs vasculaires) ; le traitement vise malgré tout à baisser la PIO.",
    EGS, saisie=unique("+Glaucome à pression normale", "Hypertonie oculaire isolée", "Glaucome aigu", "Glaucome congénital de découverte tardive")))
C(Carte("glc-w-atteinte-cv", "084-06", "signes", "Atteinte du GPAO", "single", 6,
    "Déficit du champ visuel typique d’un glaucome débutant ?",
    ["Scotome arciforme de Bjerrum"],
    ["Fasciculaire", "Périphérie", "Ressaut nasal"],
    "Fibres optiques",
    "Le GPAO donne des déficits fasciculaires (ressaut nasal, scotome arciforme de Bjerrum) puis un rétrécissement concentrique, la vision centrale étant épargnée jusqu’à un stade avancé.",
    EGS, saisie=unique("+Scotome arciforme de Bjerrum", "Scotome central", "Hémianopsie latérale homonyme", "Quadranopsie")))
C(Carte("glc-w-gafa-fdr", "084-13", "maladies", "Terrain du glaucome aigu", "single", 6,
    "Terrain anatomique prédisposant au glaucome par fermeture de l’angle ?",
    ["Hypermétropie"],
    ["Œil court", "Chambre étroite", "Cristallin"],
    "Angle étroit",
    "Terrain : hypermétropie (œil court), chambre antérieure étroite, âge (cristallin épaissi), sexe féminin, origine asiatique. Déclenchants : mydriase (obscurité, stress, médicaments).",
    COUF, saisie=unique("+Hypermétropie", "Myopie", "Astigmatisme", "Presbytie isolée sans autre anomalie")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("glc-u-gfa1", "084-12", "prises-en-charge", "Glaucome aigu", "multi", 5,
    "Crise de fermeture de l’angle : traitements d’urgence ?",
    ["Acétazolamide IV", "Mannitol IV", "Collyre bêtabloquant", "Collyre à la pilocarpine"],
    ["Pression", "Iris", "Laser"],
    "Urgence",
    "Crise de fermeture de l’angle : urgence ; acétazolamide IV, mannitol IV si besoin, collyres hypotonisants (bêtabloquant) puis myotique (pilocarpine) ; iridotomie laser bilatérale ensuite ; mydriatiques contre-indiqués.",
    COUF, saisie=multiple("+Acétazolamide IV", "+Mannitol IV", "+Collyre bêtabloquant", "+Collyre à la pilocarpine", "Collyre atropinique", "Corticothérapie générale")))
C(Carte("glc-u-gfa2", "084-12", "signes", "Piège digestif", "single", 5,
    "Céphalée unilatérale, vomissements, œil rouge, vision trouble : diagnostic à évoquer ?",
    ["Glaucome aigu par fermeture de l’angle"],
    ["Hémicrâne", "Tonus", "Piège"],
    "Piège",
    "Examiner les yeux devant une céphalée avec vomissements : un glaucome aigu par fermeture de l’angle peut se présenter comme une urgence digestive ou neurologique.",
    COUF, saisie=unique("+Glaucome aigu par fermeture de l’angle", "Gastro-entérite aiguë", "Migraine sans aura", "Conjonctivite bactérienne aiguë purulente bilatérale")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("glc-s-def1", "084-01", "maladies", "Glaucome à pression normale", "single", 6,
    "Neuropathie glaucomateuse avec pression oculaire normale : diagnostic ?",
    ["Glaucome à pression normale"],
    ["Excavation", "Champ visuel", "Tonus"],
    "Définition",
    "Glaucome primitif à angle ouvert : neuropathie optique progressive (excavation papillaire, déficit du champ visuel), angle iridocornéen ouvert ; la pression intra-oculaire est souvent élevée mais pas obligatoirement (glaucome à pression normale) ; asymptomatique jusqu’à un stade avancé.",
    EGS, saisie=unique("+Glaucome à pression normale", "Hypertonie oculaire isolée", "Glaucome aigu", "Névrite optique rétrobulbaire inflammatoire")))
C(Carte("glc-s-def2", "084-01", "maladies", "Hypertonie isolée", "single", 6,
    "Pression oculaire élevée sans atteinte du nerf optique ni du champ visuel : diagnostic ?",
    ["Hypertonie oculaire isolée"],
    ["Surveillance", "Papille", "Tonus"],
    "Définition",
    "Une pression intra-oculaire élevée sans neuropathie optique (papille et champ visuel normaux) définit l’hypertonie oculaire isolée, à surveiller ; le glaucome est défini par la neuropathie optique.",
    EGS, saisie=unique("+Hypertonie oculaire isolée", "Glaucome à angle ouvert", "Glaucome aigu", "Uvéite antérieure hypertensive")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("glc-h-cls1", "084-08", "medicaments", "Collyres : prostaglandines", "truefalse", 5,
    "Collyres anti-glaucomateux : vrai ou faux ?",
    ["Prostaglandine : pousse des cils"],
    ["Iris", "Hyperhémie"],
    "Effets indésirables",
    "Prostaglandines : hyperhémie conjonctivale, pousse des cils, pigmentation de l’iris. Bêtabloquants : contre-indiqués dans l’asthme, la BPCO sévère et la bradycardie. Inhibiteurs de l’anhydrase carbonique : contre-indiqués en cas d’allergie aux sulfamides. Alpha-2 agonistes : allergies, somnolence, contre-indiqués chez le nourrisson.",
    COUF, saisie=vrai_faux("V Les prostaglandines peuvent foncer l’iris | Les prostaglandines éclaircissent l’iris",
                          "V Un collyre bêtabloquant peut ralentir le cœur | Un collyre bêtabloquant accélère le cœur",
                          "F Les alpha-2 agonistes conviennent au nourrisson | Les alpha-2 agonistes sont contre-indiqués chez le nourrisson")))
C(Carte("glc-h-gafa1", "084-15", "medicaments", "Fermeture de l’angle : traitement", "multi", 5,
    "Crise de fermeture de l’angle : traitements d’urgence ?",
    ["Acétazolamide IV", "Mannitol IV", "Iridotomie laser"],
    ["Hypotonisant", "Angle"],
    "Urgence",
    "Hypotonisants généraux (acétazolamide, mannitol) et locaux (bêtabloquant, alpha-2 agoniste), puis pilocarpine une fois la PIO abaissée, et iridotomie laser périphérique bilatérale (l’œil adelphe est aussi à risque).",
    COUF, saisie=multiple("+Acétazolamide IV", "+Mannitol IV", "+Iridotomie laser", "Collyre atropinique", "Corticoïdes par voie orale")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("glc-g-mec1", "084-10", "medicaments", "Bêtabloquant collyre : mécanisme", "single", 5,
    "Collyre bêtabloquant : mécanisme hypotonisant ?",
    ["Baisse de la sécrétion d’humeur aqueuse"],
    ["Corps ciliaire", "Glaucome"],
    "Pharmacologie",
    "Baisse de sécrétion d’humeur aqueuse : bêtabloquants, alpha-2 agonistes, inhibiteurs de l’anhydrase carbonique. Augmentation de l’écoulement : prostaglandines (voie uvéosclérale), myotiques comme la pilocarpine (voie trabéculaire).",
    COUF, saisie=unique("+Baisse de la sécrétion d’humeur aqueuse", "Hausse de l’écoulement uvéoscléral", "Ouverture de l’angle par myosis", "Hausse de l’écoulement par voie trabéculaire")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("glc-f-fdr1", "084-13", "etiologies", "GAFA : terrain", "single", 5,
    "Glaucome aigu par fermeture de l’angle : terrain démographique favorisant ?",
    ["Femme âgée d’origine asiatique"],
    ["Sexe", "Population"],
    "Terrain",
    "Facteurs de risque de fermeture de l’angle : hypermétropie, chambre antérieure étroite, cristallin épais (âge), sexe féminin, origine asiatique ; déclenchants : mydriase (obscurité, stress, médicaments anticholinergiques ou sympathomimétiques).",
    EGS, saisie=unique("+Femme âgée d’origine asiatique", "Homme jeune myope fort", "Enfant prématuré", "Sujet mélanoderme jeune")))
C(Carte("glc-f-irid1", "084-11", "methodologie", "Iridotomie : œil adelphe", "single", 6,
    "Crise de fermeture de l’angle à droite : traitement de l’œil gauche ?",
    ["Iridotomie préventive"],
    ["Bilatéral", "Prévention"],
    "Laser",
    "L’iridotomie périphérique au laser crée une communication entre chambres postérieure et antérieure ; elle est faite des deux côtés (œil adelphe prédisposé) ; trabéculoplastie laser pour le GPAO ; chirurgie filtrante si échec.",
    EGS, saisie=unique("+Iridotomie préventive", "Surveillance annuelle", "Collyre myotique au long cours", "Trabéculectomie")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("glc-e-hto1", "084-05", "maladies", "Hypertonie oculaire isolée", "single", 5,
    "PIO à 25 mmHg, nerf optique et champ visuel normaux : diagnostic ?",
    ["Hypertonie oculaire"],
    ["Facteur de risque", "Surveillance", "Tonométrie"],
    "Diagnostic",
    "L’hypertonie oculaire isolée (PIO > 21 mmHg sans atteinte du nerf optique ni du champ visuel) n’est pas un glaucome mais un facteur de risque ; dans le glaucome à pression normale, le traitement vise malgré tout à baisser la PIO.",
    EGS, saisie=unique("+Hypertonie oculaire", "Glaucome chronique", "Glaucome aigu", "Glaucome à pression normale")))
C(Carte("glc-e-pn1", "084-05", "prises-en-charge", "Glaucome à pression normale : traitement", "single", 6,
    "Glaucome à pression normale : objectif du traitement ?",
    ["Baisser la PIO"],
    ["Collyre", "Progression", "Nerf optique"],
    "Objectif",
    "Même si la PIO est < 21 mmHg, le traitement du glaucome à pression normale vise à abaisser la pression intra-oculaire (de 30 % environ) pour ralentir la progression.",
    EGS, saisie=unique("+Baisser la PIO", "Augmenter la PIO", "Dilater la pupille", "Corriger la myopie")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("glc-b-gfa1", "084-14", "prises-en-charge", "Crise de GFA : traitement", "single", 4,
    "Glaucome aigu par fermeture de l’angle : traitement définitif ?",
    ["Iridotomie laser des deux yeux"],
    ["Pression baissée", "Œil adelphe"],
    "Prévention",
    "Crise de glaucome par fermeture de l’angle : urgence : la PIO très élevée peut entraîner une cécité définitive en quelques heures ; avis ophtalmologique ; acétazolamide, mannitol, collyres hypotonisants, myotiques ; puis iridotomie périphérique au laser des deux yeux une fois la pression baissée (prévention sur l’œil adelphe). Les mydriatiques, anticholinergiques, l’obscurité peuvent déclencher une crise chez un sujet à angle étroit.",
    COUF, saisie=unique("+Iridotomie laser des deux yeux", "Collyre mydriatique", "Corticothérapie générale", "Surveillance tonométrique annuelle")))
C(Carte("glc-b-gfa2", "084-14", "etiologies", "Déclencheurs de GFA", "multi", 5,
    "Facteurs déclenchant une crise de fermeture de l’angle ?",
    ["Mydriatiques, anticholinergiques, obscurité"],
    ["Angle étroit", "Pupille"],
    "Déclencheurs",
    "Mydriase (collyres, obscurité, stress), anticholinergiques (antidépresseurs tricycliques, antihistaminiques) chez un sujet à angle étroit.",
    COUF, saisie=multiple("+Collyre mydriatique", "+Anticholinergiques", "+Obscurité", "Pilocarpine", "Lumière vive")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("glau-m-pio2", "084-02", "seuils", "PIO normale", "single", 4,
    "Pression intraoculaire normale ?",
    ["10 à 21 mmHg"],
    ["Tonométrie", "Glaucome"],
    "Valeurs",
    "PIO normale : 10 à 21 mmHg ; mesure de référence par tonométrie à aplanation (Goldmann), corrigée selon la pachymétrie.",
    EGS, saisie=unique("+10 à 21 mmHg", "30 à 40 mmHg", "0 à 5 mmHg", "50 à 60 mmHg")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("glc-t-phy1", "084-04", "mecanismes", "Physiopathologie du GPAO", "truefalse", 4,
    "Glaucome primitif à angle ouvert : vrai ou faux ?",
    ["Évaluer"],
    ["Apoptose", "Cellules ganglionnaires"],
    "Physiopathologie",
    "Le GPAO est une perte accélérée des fibres optiques par apoptose des cellules ganglionnaires rétiniennes, favorisée par la PIO et des facteurs vasculaires ; les lésions sont irréversibles.",
    COUF, saisie=vrai_faux("V Lésions irréversibles | Lésions réversibles sous traitement", "V Favorisé par la pression intraoculaire | Indépendant de la pression intraoculaire", "V Facteurs vasculaires impliqués | Mécanisme inflammatoire aigu")))
C(Carte("glc-t-dep1", "084-09", "sante-publique", "Dépistage du GPAO", "multiple", 4,
    "Dépistage du glaucome dès 40 ans : examens ?",
    ["Tonométrie", "Fond d’œil", "Pachymétrie"],
    ["Silencieux", "Champ visuel"],
    "Dépistage",
    "Dépistage dès 40 ans (plus tôt si facteur de risque) : mesure de la PIO (tonométrie), examen de la papille au fond d’œil, pachymétrie, complétés si besoin par champ visuel et OCT. La maladie est silencieuse jusqu’à un stade avancé.",
    HAS, saisie=multiple("+Tonométrie", "+Fond d’œil", "+Pachymétrie", "Angiographie", "IRM orbitaire")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("glc-q2-cv1", "084-06", "signes", "Glaucome à angle ouvert : atteinte", "truefalse", 3,
    "Glaucome primitif à angle ouvert : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerf optique", "Champ visuel"],
    "Atteinte",
    "Excavation du nerf optique avec encoche de l’anneau neurorétinien ; déficits fasciculaires du champ visuel (ressaut nasal, scotome arciforme) puis rétrécissement concentrique, la vision centrale étant épargnée jusqu’à un stade avancé, d’où une maladie longtemps asymptomatique.",
    EGS, saisie=vrai_faux("V Vision centrale longtemps conservée | Vision centrale atteinte en premier", "V Longtemps asymptomatique | Œil rouge douloureux typique", "V Déficits fasciculaires | Déficits en quadranopsie")))
C(Carte("glc-q2-las1", "084-11", "prises-en-charge", "Iridotomie au laser", "unique", 4,
    "Angle étroit : intérêt de l’iridotomie périphérique au laser ?",
    ["Communication entre les deux chambres"],
    ["Iris", "Laser"],
    "Laser",
    "L’iridotomie périphérique au laser crée une communication entre chambres postérieure et antérieure, levant le bloc pupillaire ; elle est faite des deux côtés en prévention de la fermeture de l’angle. GPAO : collyres en première intention, trabéculoplastie laser, chirurgie filtrante (trabéculectomie, sclérectomie profonde) si échec.",
    EGS, saisie=unique("+Communication entre les deux chambres", "Baisse de sécrétion de l’humeur aqueuse", "Correction de la myopie associée", "Destruction du trabéculum")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("glc-r2-mec1", "084-10", "medicaments", "Collyres antiglaucomateux", "match", 3,
    "Collyre antiglaucomateux et mécanisme : appariez.",
    ["Appariement"],
    ["Œil", "Pression"],
    "Mécanisme",
    "Prostaglandines : augmentent l’évacuation uvéosclérale de l’humeur aqueuse. Bêtabloquants, inhibiteurs de l’anhydrase carbonique et alpha-2 agonistes réduisent la sécrétion d’humeur aqueuse. Myotiques (pilocarpine) augmentent son évacuation trabéculaire.",
    EGS, saisie=appariement(("Latanoprost", "Évacuation uvéosclérale accrue"), ("Timolol", "Sécrétion réduite"), ("Pilocarpine", "Évacuation trabéculaire accrue"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("glc-s2-fa1", "084-13", "etiologies", "Glaucome aigu : facteurs", "multiple", 3,
    "Facteurs favorisant une crise de glaucome par fermeture de l’angle ?",
    ["Hypermétropie", "Chambre antérieure étroite", "Anticholinergiques", "Mydriase à l’obscurité"],
    ["Angle", "Crise"],
    "Fermeture de l’angle",
    "Facteurs de risque : hypermétropie, chambre antérieure étroite, âge, sexe féminin, cataracte (cristallin épais). Facteurs déclenchants : mydriase (obscurité, stress), médicaments anticholinergiques (antidépresseurs tricycliques, antihistaminiques), sympathomimétiques, topiramate.",
    COUF, saisie=multiple("+Hypermétropie", "+Chambre antérieure étroite", "+Anticholinergiques", "+Mydriase à l’obscurité", "Myopie forte", "Pilocarpine")))
C(Carte("glc-s2-gpa1", "084-05", "maladies", "GPAO : formes cliniques", "truefalse", 3,
    "GPAO et hypertonie oculaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerf optique", "Pression"],
    "Deux formes",
    "Le GPAO peut survenir avec une PIO élevée (> 21 mmHg) ou normale (glaucome à pression normale, facteurs vasculaires). Même si la PIO est < 21 mmHg, la baisser ralentit la progression. Une hypertonie oculaire isolée (PIO > 21 mmHg sans atteinte du nerf optique ni du champ visuel) n’est pas un glaucome mais un facteur de risque.",
    COUF, saisie=vrai_faux("V GPAO possible à PIO normale | GPAO exclu si PIO normale", "V Hypertonie isolée : facteur de risque | Hypertonie isolée : glaucome", "V Baisser la PIO même normale | PIO normale : abstention")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("glc-u2-gfa1", "084-15", "medicaments", "Traitement du glaucome aigu", "multiple", 3,
    "Crise de glaucome aigu par fermeture de l’angle : traitement d’urgence ?",
    ["Acétazolamide", "Bêtabloquant collyre", "Agents hyperosmolaires (mannitol)", "Iridotomie laser des deux yeux"],
    ["Œil rouge", "PIO"],
    "Urgence",
    "Traitement de la crise : acétazolamide IV ou per os, collyres hypotonisants (bêtabloquant, alpha-2 agoniste), agents hyperosmolaires (mannitol), puis pilocarpine une fois la PIO abaissée. Traitement définitif : iridotomie laser, bilatérale car l’œil adelphe est aussi à risque. Les mydriatiques sont contre-indiqués.",
    COUF, saisie=multiple("+Acétazolamide", "+Bêtabloquant collyre", "+Agents hyperosmolaires (mannitol)", "+Iridotomie laser des deux yeux", "Collyre atropinique", "Collyre mydriatique")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("glc-z2-tt1", "084-07", "medicaments", "Classes de collyres antiglaucomateux", "multiple", 2,
    "Collyres hypotonisants du glaucome ?",
    ["Bêtabloquants", "Inhibiteurs de l’anhydrase carbonique", "Alpha-agonistes"],
    ["Pression", "Œil"],
    "Classes",
    "Le traitement réduit la PIO et freine l’évolution sans récupérer les lésions : prostaglandines (1re intention), bêtabloquants, inhibiteurs de l’anhydrase carbonique, alpha-agonistes ; puis trabéculoplastie laser ou chirurgie filtrante si échec.",
    EGS, saisie=multiple("+Bêtabloquants", "+Inhibiteurs de l’anhydrase carbonique", "+Alpha-agonistes", "Atropine", "Tropicamide")))
C(Carte("glc-z2-ch1", "084-11", "prises-en-charge", "Chirurgie du glaucome", "match", 3,
    "Associer chaque technique à son glaucome.",
    ["Appariement"],
    ["Pression", "Œil"],
    "Techniques",
    "GPAO : collyres en première intention, trabéculoplastie laser, chirurgie filtrante (trabéculectomie, sclérectomie profonde) si échec. Fermeture de l’angle : iridotomie périphérique au laser levant le bloc pupillaire, faite des deux côtés (œil adelphe prédisposé).",
    COUF, saisie=appariement(("Iridotomie périphérique", "Angle fermé"), ("Trabéculoplastie laser", "Angle ouvert"), ("Sclérectomie profonde", "Échec du traitement médical"))))

# --- couverture 2026-12 (vague 35) ---
C(Carte("glc-c3-a2a1", "084-10", "medicaments", "Glaucome : alpha-2 agonistes", "unique", 3,
    "Collyre alpha-2 agoniste (brimonidine) : mécanisme hypotonisant ?",
    ["Baisse de la sécrétion d’humeur aqueuse"],
    ["Glaucome", "Collyre"],
    "Alpha-2",
    "Traitements du glaucome : prostaglandines (augmentent l’écoulement uvéoscléral), bêtabloquants (baisse de la sécrétion d’humeur aqueuse), inhibiteurs de l’anhydrase carbonique (baisse de la sécrétion), alpha-2 agonistes réduisent la sécrétion d’humeur aqueuse et augmentent l’écoulement uvéoscléral.",
    COUF, saisie=unique("+Baisse de la sécrétion d’humeur aqueuse", "Contraction du muscle ciliaire", "Augmentation de la sécrétion", "Myosis par effet direct sur le sphincter irien")))
C(Carte("glc-c3-dec1", "084-13", "medicaments", "Glaucome aigu : médicaments déclenchants", "multiple", 2,
    "Médicaments pouvant déclencher une crise de glaucome par fermeture de l’angle ?",
    ["Antihistaminiques", "Sympathomimétiques", "Antidépresseurs tricycliques"],
    ["Glaucome", "Iatrogénie"],
    "Déclenchants",
    "Terrain : hypermétropie, femme âgée, cristallin épais, angle étroit ; facteurs déclenchants : mydriase (obscurité, stress), médicaments anticholinergiques (antidépresseurs tricycliques, antihistaminiques), sympathomimétiques, topiramate, collyres mydriatiques.",
    EGS, saisie=multiple("+Antihistaminiques", "+Sympathomimétiques", "+Antidépresseurs tricycliques", "Pilocarpine", "Bêtabloquant collyre")))
C(Carte("glc-c3-iri1", "084-15", "prises-en-charge", "Glaucome aigu : iridotomie", "unique", 2,
    "Glaucome aigu par fermeture de l’angle : traitement définitif ?",
    ["Iridotomie au laser bilatérale"],
    ["Glaucome", "Œil"],
    "Définitif",
    "Traitement de la crise : acétazolamide IV, mannitol, collyres bêtabloquant, alpha-2 agoniste, puis pilocarpine une fois la PIO abaissée ; les mydriatiques sont contre-indiqués. Traitement définitif : iridotomie au laser, bilatérale car l’œil adelphe est aussi à risque.",
    COUF, saisie=unique("+Iridotomie au laser bilatérale", "Trabéculectomie d’emblée", "Collyre à vie sans geste", "Iridotomie de l’œil atteint isolée")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("glc-d3-cv1", "084-06", "signes", "Glaucome : vision centrale", "truefalse", 2,
    "Atteinte glaucomateuse du champ visuel : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Glaucome", "Champ visuel"],
    "Champ visuel",
    "GPAO : excavation du nerf optique avec encoche de l’anneau neurorétinien (structure) ; champ visuel : scotome arciforme de Bjerrum, ressaut nasal, puis un rétrécissement concentrique, la vision centrale étant épargnée jusqu’à un stade avancé ; évolution indolore, d’où le dépistage.",
    EGS, saisie=vrai_faux("V Vision centrale longtemps épargnée | Vision centrale atteinte en premier", "V Scotome arciforme | Scotome central d’emblée", "F Baisse d’acuité précoce | Acuité longtemps conservée")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("glc-e3-mec1", "084-04", "mecanismes", "GPAO : mécanisme", "truefalse", 2,
    "GPAO : mécanisme et facteurs de risque, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Nerf optique"],
    "GPAO",
    "Glaucome primitif à angle ouvert : neuropathie optique chronique, perte accélérée des fibres optiques par apoptose des cellules ganglionnaires, avec excavation papillaire et atteinte du champ visuel ; l’hypertonie oculaire est le principal facteur de risque mais pas un critère (glaucome à pression normale possible) ; évolution asymptomatique.",
    EGS, saisie=vrai_faux("V Apoptose des cellules ganglionnaires | Prolifération des cellules ganglionnaires", "V Glaucome à pression normale possible | Hypertonie indispensable au diagnostic", "F Douleur précoce | Évolution longtemps asymptomatique")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("glc-h3-irid1", "084-11", "prises-en-charge", "Glaucome par fermeture de l’angle : laser", "truefalse", 3,
    "Iridotomie périphérique au laser : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Laser"],
    "Iridotomie",
    "L’iridotomie périphérique au laser crée une communication entre chambres postérieure et antérieure ; elle est faite des deux côtés en prévention de la fermeture de l’angle (œil adelphe prédisposé) ; glaucome chronique : collyres en première intention, laser en complément, chirurgie filtrante (trabéculectomie, sclérectomie profonde) si échec.",
    COUF, saisie=vrai_faux("V Faite aussi sur l’œil adelphe | Limitée à l’œil atteint", "V Communication entre chambres postérieure et antérieure | Communication entre chambre antérieure et sclère", "F Chirurgie filtrante en première intention | Collyres en première intention")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("glc-i3-crise1", "084-15", "medicaments", "Glaucome aigu : traitement de la crise", "multiple", 3,
    "Œil rouge dur et mydriase : médicaments à administrer ?",
    ["Acétazolamide IV", "Agents hyperosmolaires", "Pilocarpine une fois la PIO abaissée"],
    ["Œil", "Urgence"],
    "Crise",
    "Crise de glaucome aigu : acétazolamide IV, agents hyperosmolaires (mannitol), collyres hypotonisants (bêtabloquant, alpha-2 agoniste), puis myotique (pilocarpine) une fois la PIO abaissée ; les mydriatiques sont contre-indiqués ; traitement définitif : iridotomie au laser bilatérale car l’œil adelphe est aussi à risque.",
    COUF, saisie=multiple("+Acétazolamide IV", "+Agents hyperosmolaires", "+Pilocarpine une fois la PIO abaissée", "Collyre mydriatique", "Atropine collyre")))
C(Carte("glc-i3-pio1", "084-02", "signes", "PIO et épaisseur cornéenne", "truefalse", 3,
    "Pression intra-oculaire et cornée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Pression"],
    "Pachymétrie",
    "La PIO se mesure par tonométrie à aplanation (normale 10-21 mmHg) ; la mesure dépend de l’épaisseur cornéenne centrale (pachymétrie) : une cornée épaisse surestime la PIO, une cornée fine la sous-estime.",
    COUF, saisie=vrai_faux("V Cornée épaisse : PIO surestimée | Cornée épaisse : PIO sous-estimée", "V Cornée fine : PIO sous-estimée | Cornée fine : PIO surestimée", "F Mesure indépendante de la cornée | Mesure dépendante de l’épaisseur cornéenne")))
C(Carte("glc-i3-gpao1", "084-05", "maladies", "GPAO : formes", "truefalse", 3,
    "Pression oculaire normale ou élevée et glaucome chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Nerf optique"],
    "Formes",
    "Le GPAO peut survenir avec une PIO élevée ou à pression normale : même si la PIO est < 21 mmHg, le traitement vise malgré tout à baisser la PIO (de 30 % environ), ce qui ralentit la progression ; hypertonie oculaire isolée : PIO > 21 mmHg sans atteinte du nerf optique ni du champ visuel.",
    EGS, saisie=vrai_faux("V Glaucome possible avec PIO normale | Glaucome exclu si PIO normale", "V Baisse de la PIO d’environ 30 % | Baisse de la PIO d’environ 5 %", "F Hypertonie oculaire : champ visuel altéré | Hypertonie oculaire : champ visuel normal")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("glc-k3-dep1", "084-09", "sante-publique", "Glaucome : dépistage", "truefalse", 1,
    "Dépistage du glaucome chronique à angle ouvert : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Pression"],
    "Dépistage",
    "La maladie est silencieuse jusqu’à un stade avancé : dépistage lors d’un examen ophtalmologique dès 40 ans, plus tôt si facteur de risque (antécédent familial, myopie forte, origine afro-caribéenne) : tonométrie, examen de la papille, pachymétrie, complétés si besoin par champ visuel et OCT.",
    COUF, saisie=vrai_faux("V Dépistage dès 40 ans | Dépistage dès 70 ans", "V Maladie silencieuse longtemps | Maladie douloureuse d’emblée", "F Dépistage plus tard si antécédent familial | Dépistage plus tôt si antécédent familial")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("glc-ov2-pachy", "084-02", "imagerie", "Épaisseur cornéenne : examen", "unique", 2,
    "Mesure de l’épaisseur cornéenne centrale : nom de l’examen ?",
    ["Pachymétrie"],
    ["Cornée", "Ultrasons"],
    "Examen",
    "La pachymétrie mesure l’épaisseur cornéenne centrale (≈ 540 µm) : une cornée épaisse fait surestimer la PIO mesurée par tonométrie à aplanation, une cornée fine (notamment après chirurgie réfractive) la fait sous-estimer ; PIO normale 10-21 mmHg.",
    COUF, saisie=unique("+Pachymétrie", "Kératométrie", "Gonioscopie", "Biométrie oculaire")))
C(Carte("glc-n3-gpao1", "084-05", "maladies", "GPAO : deux formes", "match", 2,
    "Associer chaque profil à la forme de glaucome ou d’hypertonie",
    ["Appariement"],
    ["Œil", "Nerf optique"],
    "Formes",
    "Le GPAO peut survenir avec une PIO élevée (> 21 mmHg) ou à pression normale (même si la PIO est < 21 mmHg, il y a excavation papillaire et atteinte du champ visuel) ; le traitement vise malgré tout à baisser la PIO, ce qui ralentit la progression ; l’hypertonie oculaire isolée = PIO > 21 mmHg sans atteinte du nerf optique ni du champ visuel.",
    EGS, saisie=appariement(("PIO 28 mmHg, papille excavée", "GPAO à pression élevée"), ("PIO 16 mmHg, déficit du champ visuel", "Glaucome à pression normale"), ("PIO 25 mmHg, nerf optique normal", "Hypertonie oculaire isolée"), ("PIO 15 mmHg, papille et champ normaux", "Absence de glaucome"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("glc-o3-ref1", "084-02", "biologie", "PIO après chirurgie réfractive", "unique", 2,
    "Après chirurgie réfractive cornéenne : effet sur la mesure de la PIO ?",
    ["PIO sous-estimée"],
    ["Cornée", "Pression"],
    "Pachymétrie",
    "La chirurgie réfractive amincit la cornée : la tonométrie sous-estime alors la PIO, avec un risque de méconnaître un glaucome ; il faut tenir compte de l’épaisseur cornéenne centrale (pachymétrie) et du nerf optique.",
    COUF, saisie=unique("+PIO sous-estimée", "Surestimation de la PIO", "Mesure de PIO inchangée", "Mesure de PIO impossible")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("glc-r3-adel1", "084-14", "prises-en-charge", "Glaucome aigu : œil adelphe", "unique", 2,
    "Glaucome aigu par fermeture de l’angle : prévention sur l’œil adelphe ?",
    ["Iridotomie périphérique au laser"],
    ["Œil", "Prévention"],
    "Œil adelphe",
    "Crise de glaucome aigu par fermeture de l’angle : urgence, la PIO très élevée peut entraîner une cécité définitive en quelques heures ; traitement médical hypotonisant (acétazolamide, mannitol, collyres, myotique), puis iridotomie périphérique au laser des deux yeux une fois la pression baissée, puis prévention sur l’œil adelphe.",
    COUF, saisie=unique("+Iridotomie périphérique au laser", "Collyre mydriatique", "Trabéculectomie chirurgicale en urgence", "Aucune mesure")))
C(Carte("glc-r3-esc1", "084-07", "prises-en-charge", "GPAO : escalade thérapeutique", "order", 2,
    "Glaucome primitif à angle ouvert : ordonner l’escalade thérapeutique",
    ["Ordre"],
    ["Glaucome", "Traitement"],
    "Escalade",
    "Glaucome primitif à angle ouvert : traitement à vie qui freine l’évolution sans récupérer les lésions déjà constituées ; collyre hypotonisant (prostaglandine en première intention), puis trabéculoplastie laser, puis chirurgie filtrante si échec ; suivi par champ visuel et OCT.",
    COUF, saisie=ordre("Collyre hypotonisant", "Trabéculoplastie laser", "Chirurgie filtrante")))
C(Carte("glc-r3-cor1", "084-12", "signes", "Crise de fermeture de l’angle : cornée", "unique", 2,
    "Crise de fermeture de l’angle : aspect de la cornée ?",
    ["Œdémateuse et trouble"],
    ["Œil", "Cornée"],
    "Cornée",
    "Crise de glaucome aigu par fermeture de l’angle : douleur oculaire intense irradiant à l’hémicrâne, baisse visuelle, halos colorés, œil rouge, cornée œdémateuse et trouble, mydriase aréflexique, globe dur ; nausées et vomissements intenses peuvent égarer vers une cause digestive : examiner les yeux devant une céphalée avec vomissements ; iridotomie laser bilatérale ensuite.",
    COUF, saisie=unique("+Œdémateuse et trouble", "Transparente et brillante", "Ulcérée", "Perforée")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("glc-ov4-gafa1", "084-12", "maladies", "Crise de fermeture de l’angle au sortir du cinéma", "unique", 7,
    "Œil rouge douloureux au sortir du cinéma, halos colorés : diagnostic ?",
    ["Fermeture aiguë de l’angle"],
    ["Mydriase à l’obscurité", "Œil dur"],
    "Halos colorés",
    "Crise de glaucome aigu par fermeture de l’angle : chez un sujet prédisposé (hypermétrope, chambre antérieure étroite, femme âgée), une mydriase (obscurité, émotion, médicament anticholinergique) bloque l’angle. Œil rouge très douloureux, baisse visuelle avec halos colorés, céphalées et vomissements, mydriase aréflexique, œil dur. Urgence ophtalmologique : acétazolamide, puis iridotomie au laser des deux yeux.",
    COUF, saisie=unique("+Fermeture aiguë de l’angle", "Uvéite antérieure aiguë", "Kératite aiguë", "Conjonctivite aiguë bactérienne")))
C(Carte("glc-ov4-med1", "084-13", "medicaments", "Médicaments anticholinergiques et fermeture de l’angle", "unique", 5,
    "Hypermétropie, crise d’angle fermé sous {oxybutynine|amitriptyline} : propriété en cause ?",
    ["Action anticholinergique"],
    ["Mydriase", "Angle étroit"],
    "Hypermétrope",
    "Les médicaments à effet anticholinergique (antidépresseurs tricycliques, oxybutynine et autres antispasmodiques urinaires, antihistaminiques H1 de première génération, scopolamine, atropine, antiparkinsoniens anticholinergiques) provoquent une mydriase qui peut fermer un angle étroit. Les sympathomimétiques et les collyres mydriatiques exposent au même risque. Un glaucome à angle ouvert n’est pas une contre-indication.",
    ANSM, saisie=unique("+Action anticholinergique", "Action antihypertensive", "Action bêtabloquante", "Action alpha-bloquante périphérique")))
C(Carte("glc-ov4-bb1", "084-08", "medicaments", "Asthme : pas de collyre bêtabloquant", "unique", 7,
    "Asthme, glaucome chronique découvert : collyre contre-indiqué ?",
    ["Timolol"],
    ["Bêtabloquant", "Passage systémique"],
    "Asthme",
    "Les collyres bêtabloquants (timolol, cartéolol, bétaxolol) passent dans la circulation générale : contre-indiqués en cas d’asthme ou de BPCO sévère, de bradycardie, de bloc auriculoventriculaire de haut degré non appareillé ou d’insuffisance cardiaque décompensée. Les analogues des prostaglandines (latanoprost) sont le traitement de première intention ; le dorzolamide (inhibiteur de l’anhydrase carbonique) et la brimonidine (alpha-2 agoniste) sont des alternatives.",
    COUF, saisie=unique("+Timolol", "Latanoprost", "Dorzolamide", "Brimonidine")))
C(Carte("glc-ov4-pg1", "084-08", "complications", "Prostaglandines : cils et iris", "unique", 7,
    "Glaucome, cils allongés et iris assombri d’un œil : collyre en cause ?",
    ["Analogue des prostaglandines"],
    ["Effet local", "Pigmentation irienne"],
    "Cils allongés",
    "Analogues des prostaglandines (latanoprost, bimatoprost, travoprost) : effets indésirables surtout locaux, hyperhémie conjonctivale fréquente, allongement et épaississement des cils, pigmentation définitive de l’iris et de la peau périoculaire, atrophie de la graisse orbitaire ; peu d’effets généraux. Les bêtabloquants exposent surtout à des effets systémiques (bradycardie, bronchospasme).",
    COUF, saisie=unique("+Analogue des prostaglandines", "Bêtabloquant", "Inhibiteur de l’anhydrase carbonique", "Alpha-2 agoniste")))
C(Carte("glc-ov4-npn1", "084-05", "maladies", "Glaucome à pression normale", "unique", 5,
    "Excavation papillaire, scotome arciforme, PIO à {13-19} mmHg : diagnostic ?",
    ["Glaucome à pression normale"],
    ["PIO inférieure à 21 mmHg", "Neuropathie optique"],
    "PIO dans les normes",
    "Glaucome à pression normale : neuropathie optique glaucomateuse (excavation papillaire, déficit arciforme du champ visuel) avec une PIO restant inférieure à 21 mmHg et un angle ouvert ; vérifier la pachymétrie (une cornée fine sous-estime la PIO) et la courbe de pression. Le traitement reste la baisse de la PIO. L’hypertonie oculaire isolée associe à l’inverse une PIO élevée sans atteinte du nerf optique.",
    EGS, saisie=unique("+Glaucome à pression normale", "Hypertonie oculaire isolée", "Glaucome par fermeture de l’angle", "Neuropathie optique ischémique")))
C(Carte("glc-ov4-dep1", "084-09", "sante-publique", "Dépistage du GPAO avec facteurs de risque", "unique", 4,
    "{40-50} ans, origine afro-caribéenne, père glaucomateux : examens de dépistage ?",
    ["Tonométrie et fond d’œil"],
    ["Facteurs de risque", "Pression et papille"],
    "Antécédent familial",
    "Dépistage du glaucome primitif à angle ouvert : examen ophtalmologique à partir de 40 ans, plus précoce et plus régulier en cas de facteurs de risque (antécédent familial, origine afro-caribéenne, myopie forte, corticothérapie) : mesure de la PIO (tonométrie), examen de la papille au fond d’œil, pachymétrie ; champ visuel et OCT en cas de suspicion.",
    HAS, saisie=unique("+Tonométrie et fond d’œil", "IRM des voies optiques", "Potentiels évoqués visuels", "Test de Schirmer")))
C(Carte("glc-ov4-mann1", "084-15", "medicaments", "Allergie aux sulfamides : mannitol", "unique", 5,
    "Crise de fermeture de l’angle, allergie aux sulfamides : hypotonisant IV ?",
    ["Mannitol"],
    ["Agent hyperosmolaire", "Acétazolamide contre-indiqué"],
    "Allergie aux sulfamides",
    "Crise de fermeture de l’angle : acétazolamide IV en première intention, mais c’est un sulfamide, contre-indiqué en cas d’allergie aux sulfamides, d’hypokaliémie ou d’insuffisance rénale ou hépatique sévère ; on utilise alors un agent hyperosmolaire (mannitol IV), avec prudence en cas d’insuffisance cardiaque. Puis collyres hypotonisants, pilocarpine une fois la PIO abaissée et iridotomie au laser.",
    COUF, saisie=unique("+Mannitol", "Acétazolamide", "Furosémide", "Métoclopramide")))
C(Carte("glc-ov4-tub1", "084-06", "signes", "GPAO évolué : vision tubulaire, acuité conservée", "unique", 5,
    "Glaucome évolué, acuité à {8-10}/10, se cogne aux portes : explication ?",
    ["Champ visuel tubulaire"],
    ["Atteinte périphérique", "Vision centrale tardive"],
    "Acuité conservée",
    "Le glaucome chronique altère d’abord le champ visuel périphérique (ressaut nasal, scotome arciforme de Bjerrum) et respecte longtemps la vision centrale : l’acuité reste normale jusqu’aux stades évolués, où le champ se réduit à un îlot central (vision tubulaire) puis disparaît. D’où l’intérêt du dépistage, l’atteinte étant indolore et longtemps asymptomatique.",
    COUF, saisie=unique("+Champ visuel tubulaire", "Cataracte associée", "Atteinte maculaire", "Neuropathie optique ischémique")))

# --- questions nouvelles v69 ---
C(Carte("v69-084-01", "084-03", "etiologies", "Médicament et tension oculaire", "unique", 4,
    "Quel médicament au long cours élève la pression intraoculaire à angle ouvert ?",
    ["Corticoïde"],
    ["Collyre ou comprimés", "Surveillance ophtalmologique"],
    "Anti-inflammatoire",
    "Les corticoïdes (collyres surtout, mais aussi voie générale ou inhalée) peuvent élever la pression intraoculaire et créer un glaucome à angle ouvert chez des sujets prédisposés.",
    ("HAS · Glaucome primitif à angle ouvert, dépistage", "https://www.has-sante.fr"), saisie=unique("+Corticoïde", "Paracétamol", "Metformine", "Amoxicilline")))
C(Carte("v69-084-02", "084-03", "etiologies", "Facteur modifiable du glaucome", "unique", 4,
    "Glaucome à angle ouvert : quel est le seul facteur de risque modifiable ?",
    ["Pression intraoculaire"],
    ["Cible des collyres", "Mesurée au tonomètre"],
    "En mmHg",
    "L’hypertonie oculaire est le principal facteur de risque et le seul sur lequel on agit : la baisser ralentit la perte du champ visuel, même quand elle est « normale ».",
    ("HAS · Glaucome primitif à angle ouvert, dépistage", "https://www.has-sante.fr"), saisie=unique("+Pression intraoculaire", "Âge", "Hérédité", "Myopie")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-084-01", "084-01", "signes", "Glaucome chronique", "unique", 5,
    "Où débute le déficit du champ visuel dans le glaucome chronique ?",
    ["Périphérie nasale"],
    ["Scotome arciforme", "Centre longtemps épargné"],
    "Sémiologie",
    "Scotome arciforme de Bjerrum et ressaut nasal précèdent l’atteinte centrale, d’où l’absence de plainte.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Périphérie nasale", "Point de fixation", "Quadrant occipital", "Tache aveugle seule")))
C(Carte("v70-084-02", "084-01", "imagerie", "Glaucome chronique", "unique", 5,
    "Excavation papillaire : rapport cup/disc suspect ?",
    ["> 0,5"],
    ["Asymétrie entre les yeux", "Anneau aminci"],
    "Seuil",
    "Un rapport cup/disc > 0,5 ou une asymétrie > 0,2 entre les yeux est suspect de glaucome.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+> 0,5", "> 0,1", "> 0,2", "> 1,5")))
C(Carte("v70-084-03", "084-03", "etiologies", "Glaucome chronique", "unique", 5,
    "Particularité cornéenne qui augmente le risque de glaucome ?",
    ["Cornée fine"],
    ["PIO sous-estimée", "Pachymétrie"],
    "Étiologie",
    "Une cornée fine fait sous-estimer la PIO et constitue un facteur de risque indépendant.",
    ("HAS · Glaucome primitif à angle ouvert, dépistage", "https://www.has-sante.fr"), saisie=unique("+Cornée fine", "Cornée épaisse", "Cornée ovale", "Cornée opaque")))
C(Carte("v70-084-04", "084-03", "sante-publique", "Glaucome chronique", "unique", 4,
    "Risque de glaucome chez un apparenté au premier degré ?",
    ["4 à 10 fois plus"],
    ["Dépistage familial", "Dès 40 ans"],
    "Seuil",
    "Un antécédent au premier degré multiplie le risque par 4 à 10 : dépistage annuel conseillé.",
    ("HAS · Glaucome primitif à angle ouvert, dépistage", "https://www.has-sante.fr"), saisie=unique("+4 à 10 fois plus", "Identique", "Diminué de moitié", "100 fois plus")))
C(Carte("v70-084-05", "084-03", "sante-publique", "Glaucome chronique", "unique", 5,
    "Prévalence du glaucome chronique après 40 ans ?",
    ["1 à 2 %"],
    ["La moitié ignorée", "Près d’un million de Français"],
    "Proportion",
    "Environ 1 à 2 % après 40 ans et 10 % après 70 ans ; la moitié des cas ne sont pas diagnostiqués.",
    ("HAS · Glaucome primitif à angle ouvert, dépistage", "https://www.has-sante.fr"), saisie=unique("+1 à 2 %", "10 à 20 %", "25 %", "0,01 %")))
C(Carte("v70-084-06", "084-07", "medicaments", "Glaucome chronique", "unique", 5,
    "Prostaglandine en collyre : effet sur les cils et l’iris ?",
    ["Pousse et pigmentation"],
    ["Latanoprost", "Iris clair"],
    "Traitement",
    "Le latanoprost allonge les cils, fonce l’iris et la peau des paupières.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Pousse et pigmentation", "Chute et pâleur", "Aucun", "Inflammation purulente")))
C(Carte("v70-084-07", "084-07", "medicaments", "Glaucome chronique", "unique", 5,
    "Collyres antiglaucomateux : comment réduire leur passage général ?",
    ["Comprimer l’angle interne"],
    ["Point lacrymal", "Une à deux minutes"],
    "Traitement",
    "Fermer les yeux et comprimer le canthus interne limite l’absorption nasale.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Comprimer l’angle interne", "Cligner vite", "Mettre deux gouttes", "Rincer à l’eau")))
C(Carte("v70-084-08", "084-07", "prises-en-charge", "Glaucome chronique", "unique", 5,
    "Glaucome évoluant malgré les collyres : quelle chirurgie classique ?",
    ["Trabéculectomie"],
    ["Fistule sous-conjonctivale", "Bulle de filtration"],
    "Prise en charge",
    "La trabéculoplastie au laser ou la chirurgie filtrante sont proposées si la PIO cible n’est pas atteinte.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Trabéculectomie", "Vitrectomie", "Phacoémulsification", "Kératectomie")))
C(Carte("v70-084-09", "084-07", "prises-en-charge", "Glaucome chronique", "unique", 5,
    "Glaucome stable traité : rythme minimal du suivi ophtalmologique ?",
    ["Tous les 6 mois"],
    ["PIO, champ visuel, papille", "À vie"],
    "Durée",
    "Surveillance au moins semestrielle de la PIO, annuelle du champ visuel et de l’OCT.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Tous les 6 mois", "Tous les 3 ans", "Toutes les semaines", "Une fois par décennie")))
C(Carte("v70-084-10", "084-12", "signes", "Glaucome aigu", "unique", 5,
    "Halos colorés autour des lumières avec douleur oculaire brève, le soir : que craindre ?",
    ["Fermeture d’angle intermittente"],
    ["Hypermétrope", "Œdème cornéen"],
    "Sémiologie",
    "Des épisodes de halos et de douleurs résolutifs annoncent une crise aiguë : iridotomie préventive.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Fermeture d’angle intermittente", "Migraine", "Cataracte", "Décollement postérieur du vitré")))
C(Carte("v70-084-11", "084-12", "seuils", "Glaucome aigu", "unique", 5,
    "PIO habituelle au cours d’une crise de fermeture de l’angle ?",
    ["Plus de 50 mmHg"],
    ["Œil dur comme une bille", "Vision effondrée"],
    "Seuil",
    "La PIO dépasse souvent 50 mmHg ; l’ischémie du nerf optique menace la vision en quelques heures.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Plus de 50 mmHg", "Environ 15 mmHg", "Environ 22 mmHg", "Moins de 5 mmHg")))
C(Carte("v70-084-12", "084-14", "medicaments", "Glaucome aigu", "unique", 5,
    "Pilocarpine dans le glaucome aigu : dans quel œil l’instiller aussitôt ?",
    ["L’œil sain"],
    ["Prévention", "Œil malade ischémique"],
    "Traitement",
    "Le sphincter ischémié ne répond pas tant que la PIO est haute : on protège d’emblée l’œil sain, puis l’œil atteint.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+L’œil sain", "L’œil atteint", "Aucun", "Les deux paupières")))
C(Carte("v70-084-13", "084-14", "medicaments", "Glaucome aigu", "unique", 5,
    "Acétazolamide : quel ion surveiller ?",
    ["Potassium"],
    ["Diurétique", "Supplémentation associée"],
    "Traitement",
    "L’acétazolamide, inhibiteur de l’anhydrase carbonique, donne hypokaliémie et acidose ; contre-indiqué en cas d’allergie aux sulfamides.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Potassium", "Calcium", "Magnésium", "Phosphore")))
C(Carte("v70-084-14", "084-14", "medicaments", "Glaucome aigu", "unique", 5,
    "Médicaments anticholinergiques et glaucome : quel glaucome est concerné ?",
    ["À angle étroit"],
    ["Mydriase", "Notice des antidépresseurs tricycliques"],
    "Traitement",
    "La contre-indication concerne l’angle étroit non opéré ; un glaucome chronique à angle ouvert n’est pas concerné.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+À angle étroit", "À angle ouvert", "À pression normale", "Congénital opéré")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-084-15", "084-14", "medicaments", "Glaucome", "unique", 5,
    "Acétazolamide : quelle allergie le contre-indique ?",
    ["Sulfamides"],
    ["Structure chimique", "Insuffisance rénale aussi"],
    "Traitement",
    "Contre-indiqué : allergie aux sulfamides, insuffisance rénale ou hépatique sévère.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Sulfamides", "Pénicilline", "Aspirine", "Latex")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-084-16", "084-01", "mecanismes", "Glaucome chronique", "unique", 5,
    "Glaucome à angle ouvert : quel filtre laisse mal passer l’humeur aqueuse ?",
    ["Trabéculum"],
    ["Angle iridocornéen", "Pression élevée"],
    "Mécanisme",
    "L’angle est ouvert mais le filtre trabéculaire est encrassé.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Trabéculum", "Cristallin", "Corps ciliaire", "Rétine")))
C(Carte("v70-084-17", "084-01", "imagerie", "Glaucome chronique", "unique", 5,
    "Affirmer que l’angle est ouvert : par quel examen ?",
    ["Gonioscopie"],
    ["Verre de contact à miroirs", "Lampe à fente"],
    "Exploration",
    "Elle voit directement l’angle entre l’iris et la cornée.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Gonioscopie", "Fond d’œil", "OCT maculaire", "Topographie cornéenne")))
C(Carte("v70-084-18", "084-07", "mecanismes", "Glaucome chronique", "unique", 7,
    "Collyre aux prostaglandines : comment baisse-t-il la pression ?",
    ["Écoulement uvéoscléral accru"],
    ["Une goutte le soir", "Première intention"],
    "Mécanisme",
    "Bêtabloquants et inhibiteurs de l’anhydrase carbonique réduisent, eux, la sécrétion.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Écoulement uvéoscléral accru", "Sécrétion réduite", "Dilatation de la pupille", "Contraction du cristallin")))
C(Carte("v70-084-19", "084-07", "prises-en-charge", "Glaucome chronique", "unique", 6,
    "Glaucome chronique : quel laser proposer en première intention ?",
    ["Trabéculoplastie sélective"],
    ["Angle ouvert", "Alternative aux collyres"],
    "Prise en charge",
    "Elle améliore la filtration trabéculaire et retarde les gouttes de plusieurs années.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Trabéculoplastie sélective", "Photocoagulation panrétinienne", "Iridotomie périphérique", "Capsulotomie")))
C(Carte("v70-084-20", "084-12", "mecanismes", "Fermeture de l’angle", "unique", 5,
    "Fermeture de l’angle : quel défaut de réfraction y prédispose ?",
    ["Hypermétropie"],
    ["Œil court", "Chambre antérieure étroite"],
    "Mécanisme",
    "L’œil court de l’hypermétrope a un angle étroit ; le myope risque le glaucome à angle ouvert.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Hypermétropie", "Myopie forte", "Astigmatisme", "Myopie légère")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-084-21", "084-01", "mecanismes", "Glaucome chronique", "unique", 5,
    "Glaucome chronique : quel liquide s’évacue mal ?",
    ["Humeur aqueuse"],
    ["Trabéculum", "Canal de Schlemm"],
    "Mécanisme",
    "Elle est produite par le corps ciliaire.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Humeur aqueuse", "Vitré", "Larmes", "Sang choroïdien")))
C(Carte("v70-084-22", "084-03", "sante-publique", "Glaucome chronique", "unique", 6,
    "Cécité dans le monde : quelle place pour le glaucome ?",
    ["Deuxième cause"],
    ["Cataracte en tête", "Irréversible"],
    "Santé publique",
    "La cataracte est réversible par chirurgie, pas le glaucome.",
    ("HAS · Glaucome primitif à angle ouvert, dépistage", "https://www.has-sante.fr"), saisie=unique("+Deuxième cause", "Première cause", "Dixième cause", "Vingtième cause")))
C(Carte("v70-084-23", "084-03", "signes", "Glaucome chronique", "unique", 6,
    "Glaucome chronique débutant : que ressent le patient ?",
    ["Rien"],
    ["Découverte par dépistage", "Vision centrale intacte"],
    "Sémiologie",
    "D’où l’examen à partir de 40 ans.",
    ("HAS · Glaucome primitif à angle ouvert, dépistage", "https://www.has-sante.fr"), saisie=unique("+Rien", "Douleur vive", "Éclairs", "Baisse brutale de la vue")))
C(Carte("v70-084-24", "084-12", "signes", "Glaucome aigu", "unique", 6,
    "Glaucome aigu : comment est la chambre antérieure ?",
    ["Étroite"],
    ["Angle fermé", "Lampe à fente"],
    "Sémiologie",
    "Hypermétropie et gros cristallin y prédisposent.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Étroite", "Profonde", "Pleine de sang", "Fibrineuse")))
C(Carte("v70-084-25", "084-12", "signes", "Glaucome aigu", "unique", 5,
    "Glaucome aigu : quel nerf explique la violence de la douleur ?",
    ["Trijumeau"],
    ["Irradiation frontale", "Nausées réflexes"],
    "Anatomie",
    "La douleur suit le territoire ophtalmique du V.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Trijumeau", "Facial", "Optique", "Hypoglosse")))
C(Carte("v70-084-26", "084-14", "medicaments", "Glaucome aigu", "unique", 7,
    "Glaucome aigu résistant : quel osmotique perfuser ?",
    ["Mannitol"],
    ["Déshydrate le vitré", "Attention à l’insuffisance cardiaque"],
    "Traitement",
    "20 %, en perfusion de 30 à 60 minutes.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Mannitol", "Glucose 5 %", "Albumine", "Ringer lactate")))
C(Carte("v70-084-27", "084-14", "mecanismes", "Glaucome aigu", "unique", 7,
    "Acétazolamide : quelle enzyme bloque-t-il ?",
    ["Anhydrase carbonique"],
    ["Moins d’humeur aqueuse", "Fuite de bicarbonates"],
    "Biologie",
    "Il entraîne une acidose métabolique et une hypokaliémie.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Anhydrase carbonique", "Xanthine oxydase", "Cyclo-oxygénase", "Phosphodiestérase")))
C(Carte("v70-084-28", "084-14", "prises-en-charge", "Glaucome aigu", "unique", 6,
    "Pourquoi traiter au laser l’œil encore sain ?",
    ["Il risque la même crise"],
    ["Anatomie bilatérale", "Angle étroit des deux côtés"],
    "Prise en charge",
    "Le risque de crise controlatérale atteint 50 % en 5 ans.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Il risque la même crise", "Il compense l’autre", "Il produit plus d’humeur", "Il devient myope")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-084-29", "084-01", "mecanismes", "Glaucome chronique", "unique", 7,
    "Glaucome : quelles cellules de la rétine disparaissent ?",
    ["Cellules ganglionnaires"],
    ["Leurs axones forment le nerf optique", "Perte irréversible"],
    "Mécanisme",
    "L’OCT mesure l’épaisseur de leurs fibres.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Cellules ganglionnaires", "Cônes", "Bâtonnets", "Cellules pigmentaires")))
C(Carte("v70-084-30", "084-03", "sante-publique", "Glaucome chronique", "unique", 8,
    "Origine asiatique : quel type de glaucome est favorisé ?",
    ["Par fermeture de l’angle"],
    ["Chambre étroite", "Risque de crise aiguë"],
    "Santé publique",
    "L’origine africaine favorise l’angle ouvert.",
    ("HAS · Glaucome primitif à angle ouvert, dépistage", "https://www.has-sante.fr"), saisie=unique("+Par fermeture de l’angle", "Néovasculaire", "Congénital", "Pigmentaire")))
C(Carte("v70-084-31", "084-07", "seuils", "Glaucome chronique", "unique", 7,
    "Glaucome : quelle baisse initiale de la pression vise-t-on ?",
    ["20 à 30 %"],
    ["Pression cible", "Selon stade et âge"],
    "Proportion",
    "Chaque mmHg de moins réduit le risque d’environ 10 %.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+20 à 30 %", "1 à 2 %", "5 %", "10 % au plus")))
C(Carte("v70-084-32", "084-07", "prises-en-charge", "Glaucome chronique", "unique", 6,
    "Glaucome sous collyre et yeux rouges chroniques : quel changement proposer ?",
    ["Passer au sans-conservateur"],
    ["Chlorure de benzalkonium", "Meilleure observance"],
    "Prise en charge",
    "Unidoses ou flacons avec filtre.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Passer au sans-conservateur", "Doubler les gouttes", "Arrêter définitivement", "Laver à l’eau du robinet")))
C(Carte("v70-084-33", "084-10", "mecanismes", "Glaucome chronique", "unique", 7,
    "Brimonidine : quel récepteur stimule-t-elle ?",
    ["Alpha-2 adrénergique"],
    ["Sécrétion diminuée", "Somnolence"],
    "Mécanisme",
    "Interdite chez le nourrisson : dépression respiratoire.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Alpha-2 adrénergique", "Bêta-1 adrénergique", "Muscarinique M3", "Dopaminergique D2")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-084-34", "084-02", "signes", "Glaucome", "unique", 7,
    "Pression intraoculaire : quel instrument de référence ?",
    ["Tonomètre de Goldmann"],
    ["Aplanation sous fluorescéine", "Lampe à fente"],
    "Sémiologie",
    "Tonomètre à air : dépistage.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Tonomètre de Goldmann", "Ophtalmoscope", "Kératomètre", "Champ visuel de Goldmann")))
C(Carte("v70-084-35", "084-02", "signes", "Glaucome", "unique", 7,
    "Pression intraoculaire : à quel moment de la journée culmine-t-elle souvent ?",
    ["Le matin"],
    ["Variation nycthémérale", "Mesures répétées"],
    "Sémiologie",
    "Une seule mesure normale ne suffit pas.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Le matin", "Après la sieste", "En fin d’après-midi", "Après le dîner")))
C(Carte("v70-084-36", "084-06", "imagerie", "Glaucome chronique", "unique", 7,
    "Glaucome : quelle couche l’OCT mesure-t-il ?",
    ["Fibres nerveuses rétiniennes"],
    ["Atteinte avant le champ visuel", "Autour de la papille"],
    "Imagerie",
    "Amincissement précoce.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Fibres nerveuses rétiniennes", "Choroïde", "Cristallin", "Épithélium pigmentaire")))
C(Carte("v70-084-37", "084-06", "etiologies", "Glaucome chronique", "unique", 7,
    "Glaucome chronique à angle ouvert : quelle origine ethnique expose davantage ?",
    ["Mélanoderme"],
    ["Début plus précoce", "Formes plus sévères"],
    "Étiologie",
    "L’Asie est exposée à l’angle fermé.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Mélanoderme", "Asiatique", "Scandinave", "Amérindienne")))
C(Carte("v70-084-38", "084-08", "medicaments", "Glaucome chronique", "unique", 7,
    "Glaucome chronique : combien de gouttes de prostaglandine par jour ?",
    ["Une le soir"],
    ["Première intention", "Baisse de 25 à 30 %"],
    "Traitement",
    "Appuyer sur l’angle interne.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Une le soir", "Une chaque heure", "Trois", "Une par semaine")))
C(Carte("v70-084-39", "084-08", "medicaments", "Glaucome", "unique", 7,
    "Glaucome : quel collyre donne une couleur plus foncée à l’iris ?",
    ["Latanoprost"],
    ["Aussi des cils plus longs", "Analogue des prostaglandines"],
    "Traitement",
    "Changement définitif, surtout iris clairs.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Latanoprost", "Timolol", "Brimonidine", "Dorzolamide")))
C(Carte("v70-084-40", "084-08", "medicaments", "Glaucome", "unique", 7,
    "Bêtabloquant en collyre : quel geste limite son passage général ?",
    ["Fermer l’œil et comprimer"],
    ["Point lacrymal interne", "Deux minutes"],
    "Traitement",
    "Bradycardie, bronchospasme possibles.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Fermer l’œil et comprimer", "Se moucher", "Frotter la paupière", "Rincer à l’eau")))
C(Carte("v70-084-41", "084-10", "mecanismes", "Glaucome", "unique", 7,
    "Pilocarpine : par quel effet ouvre-t-elle l’angle ?",
    ["Myosis"],
    ["Agoniste muscarinique", "Traction du trabéculum"],
    "Mécanisme",
    "Utilisée dans la fermeture de l’angle.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Myosis", "Mydriase", "Paralysie du cristallin", "Sécrétion de larmes")))
C(Carte("v70-084-42", "084-11", "prises-en-charge", "Glaucome", "unique", 7,
    "Trabéculectomie : quel principe ?",
    ["Filtration sous-conjonctivale"],
    ["Fistule protégée", "Échec des collyres"],
    "Prise en charge",
    "Bulle de filtration visible.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Filtration sous-conjonctivale", "Destruction du corps ciliaire", "Greffe de cornée", "Ablation du vitré")))
C(Carte("v70-084-43", "084-12", "etiologies", "Glaucome aigu", "unique", 7,
    "Glaucome aigu : quel terrain ethnique est à risque ?",
    ["Asie de l’Est"],
    ["Angle étroit fréquent", "Femme hypermétrope âgée"],
    "Étiologie",
    "Cristallin épaissi par la cataracte.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Asie de l’Est", "Scandinavie", "Maghreb", "Caraïbes")))
C(Carte("v70-084-44", "084-13", "etiologies", "Glaucome", "unique", 7,
    "Crise d’angle fermé : quelle situation de lumière la déclenche ?",
    ["Obscurité"],
    ["Mydriase intermédiaire", "Cinéma, soirée"],
    "Étiologie",
    "Terrain hypermétrope.",
    ("ANSM · Médicaments contre-indiqués en cas de glaucome par fermeture de l’angle", "https://ansm.sante.fr"), saisie=unique("+Obscurité", "Plein soleil", "Lumière bleue", "Lecture en plein jour")))
C(Carte("v70-084-45", "084-14", "complications", "Glaucome aigu", "unique", 7,
    "Crise de fermeture de l’angle traitée tard : quelle séquelle ?",
    ["Atrophie optique"],
    ["Excavation papillaire", "Mydriase fixée"],
    "Complication",
    "En quelques heures.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Atrophie optique", "Exophtalmie", "Strabisme", "Paupière tombante")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-084-46", "084-04", "sante-publique", "Glaucome", "unique", 7,
    "Glaucome à angle ouvert : quelle proportion de patients l’ignore ?",
    ["Environ la moitié"],
    ["Longtemps silencieux", "Dépistage après 40 ans"],
    "Fréquence",
    "Antécédent familial.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Environ la moitié", "Aucun", "1 sur 20", "99 %")))
C(Carte("v70-084-47", "084-09", "sante-publique", "Glaucome", "unique", 7,
    "Parent au premier degré glaucomateux : par combien le risque est-il multiplié ?",
    ["4 à 9"],
    ["Dépistage dès 40 ans", "Pression et papille"],
    "Nombre",
    "Myopie aussi.",
    ("HAS · Glaucome primitif à angle ouvert, dépistage", "https://www.has-sante.fr"), saisie=unique("+4 à 9", "1 (aucun effet)", "50", "100")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-084-48", "084-14", "signes", "Glaucome aigu", "unique", 7,
    "Glaucome aigu : quelle vision autour des lumières ?",
    ["Halos colorés"],
    ["Œdème de cornée", "Précède parfois la crise"],
    "Sémiologie",
    "Vision de brouillard associée.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Halos colorés", "Éclairs latéraux", "Mouches noires", "Images déformées")))
C(Carte("v70-084-49", "084-14", "germes", "Glaucome aigu", "unique", 7,
    "Quelle particularité de l’œil prédispose au glaucome par fermeture de l’angle ?",
    ["Œil court hypermétrope"],
    ["Chambre antérieure étroite", "Femme asiatique"],
    "Risque",
    "Le cristallin épaissi avec l’âge aggrave.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Œil court hypermétrope", "Œil long myope", "Œil bleu", "Œil vairon")))
C(Carte("v71-084-01", "084-14", "medicaments", "Pastille de sulfamide", "unique", 6,
    "Quel traitement du glaucome aigu est interdit en cas d’allergie aux sulfamides ?",
    ["Acétazolamide"],
    ["Hypokaliémie", "Voie IV"],
    "Traitement",
    "Il est aussi écarté en cas d’insuffisance rénale ou hépatique sévère.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Acétazolamide", "Mannitol", "Pilocarpine", "Timolol")))
C(Carte("v71-084-02", "084-14", "medicaments", "Osmotique", "unique", 6,
    "Quel soluté fait baisser vite la pression d’un œil en crise ?",
    ["Mannitol"],
    ["20 %", "Insuffisance cardiaque à écarter"],
    "Soluté",
    "Il attire l’eau du vitré vers le sang.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Mannitol", "Glucosé 5 %", "Bicarbonate", "Ringer")))
C(Carte("v71-084-03", "084-14", "medicaments", "Œil encore calme", "unique", 5,
    "Quel œil traite-t-on aussi après une crise de fermeture de l’angle ?",
    ["L’œil sain"],
    ["Iridotomie préventive", "Même anatomie"],
    "Œil",
    "Une crise y surviendrait dans la moitié des cas en cinq ans.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+L’œil sain", "L’œil opéré", "L’œil dominant", "Le plus myope")))
C(Carte("v71-084-04", "084-14", "mecanismes", "Petit œil", "unique", 5,
    "Quelle amétropie va avec un œil trop court ?",
    ["Hypermétropie"],
    ["Œil court", "Chambre antérieure étroite"],
    "Défaut",
    "Le cristallin qui grossit avec l’âge ferme encore l’angle.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Hypermétropie", "Myopie", "Astigmatisme", "Daltonisme")))
C(Carte("v71-084-05", "084-14", "signes", "Couleurs autour des lampes", "unique", 4,
    "Que voit autour des lampes le patient en crise de glaucome aigu ?",
    ["Halos colorés"],
    ["Cornée œdémateuse", "Œil dur"],
    "Vision",
    "Des épisodes brefs, le soir, peuvent précéder la grande crise.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Halos colorés", "Lignes ondulées", "Points noirs", "Images doubles")))
C(Carte("v71-084-06", "084-14", "complications", "Nerf optique perdu", "unique", 5,
    "Quelle séquelle laisse une crise de glaucome aigu négligée ?",
    ["Atrophie optique"],
    ["Pression trop longtemps haute", "Cécité"],
    "Séquelle",
    "D’où une urgence de la même heure.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Atrophie optique", "Cataracte congénitale", "Décollement du vitré", "Ptosis")))
C(Carte("v71-084-07", "084-14", "medicaments", "Goutte dilatante", "unique", 4,
    "Quel collyre peut provoquer une crise de glaucome aigu ?",
    ["Collyre mydriatique"],
    ["Angle étroit", "Tropicamide"],
    "Collyre",
    "Demander un antécédent avant tout examen du fond d’œil.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Collyre mydriatique", "Larmes artificielles", "Collyre antibiotique", "Prostaglandine")))
C(Carte("v71-084-08", "084-06", "imagerie", "OCT du nerf optique", "unique", 6,
    "Quelle couche s’amincit en premier dans le glaucome ?",
    ["Fibres nerveuses rétiniennes"],
    ["OCT", "Avant le champ visuel"],
    "Couche",
    "La perte peut précéder de plusieurs années l’atteinte du champ.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Fibres nerveuses rétiniennes", "Choroïde", "Cornée", "Photorécepteurs")))
C(Carte("v71-084-09", "084-06", "sante-publique", "Peau noire et glaucome", "unique", 5,
    "Quel phototype expose à un glaucome plus précoce et plus grave ?",
    ["Mélanoderme"],
    ["Dépistage dès 40 ans", "Cornée fine"],
    "Origine",
    "Antécédents familiaux et myopie forte sont les autres facteurs.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Mélanoderme", "Peau rousse", "Peau très claire", "Vitiligo")))
C(Carte("v71-084-10", "084-06", "signes", "Bâtonnets qui meurent", "unique", 6,
    "Rétinite pigmentaire évoluée : que devient la vision ?",
    ["Champ visuel tubulaire"],
    ["Cécité nocturne d’abord", "Acuité centrale préservée"],
    "Vision",
    "Le glaucome terminal laisse la même vision en canon de fusil.",
    ("European Glaucoma Society · Terminology and Guidelines (5e éd., 2020)", "https://doi.org/10.1136/bjophthalmol-2021-egsguidelines"), saisie=unique("+Champ visuel tubulaire", "Scotome central", "Hémianopsie", "Métamorphopsies")))
C(Carte("v71-084-11", "084-14", "medicaments", "Eau et œil", "unique", 4,
    "Quelle enzyme du corps ciliaire et du rein est visée par ce diurétique ?",
    ["Anhydrase carbonique"],
    ["Moins d’humeur aqueuse", "Acidose et hypokaliémie"],
    "Enzyme",
    "Il sert aussi contre le mal des montagnes.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Anhydrase carbonique", "Cyclo-oxygénase", "Phosphodiestérase", "Xanthine oxydase")))
C(Carte("v71-084-12", "084-14", "medicaments", "Interrogatoire avant Diamox", "unique", 4,
    "Quelle allergie chercher avant l’acétazolamide ?",
    ["Allergie aux sulfamides"],
    ["Même famille chimique", "Mannitol en remplacement"],
    "Allergie",
    "L’insuffisance rénale sévère l’interdit aussi.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Allergie aux sulfamides", "Allergie à l’iode", "Allergie au latex", "Allergie à l’arachide")))
C(Carte("v71-084-13", "084-14", "mecanismes", "Petit œil, angle serré", "unique", 4,
    "Quelle amétropie expose à la fermeture de l’angle ?",
    ["Hypermétropie"],
    ["Œil court", "Cristallin épais avec l’âge"],
    "Amétropie",
    "Le myope risque plutôt un glaucome à angle ouvert.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Hypermétropie", "Myopie", "Astigmatisme", "Anisocorie")))
C(Carte("v71-084-14", "084-14", "prises-en-charge", "Laser de l’autre côté", "unique", 4,
    "Pourquoi percer aussi l’iris de l’œil indemne ?",
    ["Il risque la même crise"],
    ["Anatomie symétrique", "Iridotomie bilatérale"],
    "Motif",
    "Sans laser, une crise survient souvent dans les cinq ans.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel", "https://www.sfo-online.fr"), saisie=unique("+Il risque la même crise", "Il voit déjà moins", "Il est infecté", "Il compense trop")))
