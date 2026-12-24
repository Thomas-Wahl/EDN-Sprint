"""Item 270 · Douleurs lombaires aiguës."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

HAS = ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr")
COFER = ("COFER · Rhumatologie, référentiel du Collège français des enseignants en rhumatologie, item 270 Douleurs lombaires aiguës", "https://www.lecofer.org")
AFU = ("AFU-SFMU · Prise en charge des coliques néphrétiques de l’adulte dans les services d’urgences (2008, actualisée)", "https://www.urofrance.org")

LOT = Lot(items=[270], theme={270: "rhumato"}, icone={270: "spine"}, etiquette={270: "Lombalgie aiguë"})
C = LOT.cartes.append

C(Carte("lomb-examen", "270-01", "signes", "Interrogatoire et examen d’une lombalgie aiguë", "multi", 1,
    "Examen d’une douleur lombaire aiguë : éléments indispensables ?",
    ["Horaire, drapeaux rouges, neuro, abdomen, pouls"],
    ["Mécanique", "Extrarachidien"],
    "Examen",
    "Interrogatoire : âge, mode de début, horaire mécanique ou inflammatoire, irradiation (radiculaire), traumatisme, antécédents (cancer, ostéoporose, corticothérapie, immunodépression, toxicomanie intraveineuse), signes généraux, signes urinaires ou digestifs. Examen : rachis (raideur, indice de Schober, distance doigts-sol), examen neurologique (force, réflexes, sensibilité, Lasègue, périnée et sphincters), examen abdominal et des fosses lombaires, pouls fémoraux et recherche d’une masse battante, température.",
    HAS, saisie=multiple("+Horaire de la douleur", "+Examen neurologique avec sphincters", "+Palpation abdominale", "+Recherche d’une masse battante", "Fond d’œil", "Examen otoscopique")))
C(Carte("lomb-commune-secondaire", "270-02", "etiologies", "Lombalgie commune ou secondaire", "sort", 1,
    "Argument pour une lombalgie commune ou secondaire ?",
    ["Douleur nocturne et fièvre : secondaire"],
    ["Drapeaux rouges", "Mécanique"],
    "Diagnostic",
    "Lombalgie commune (> 90 %) : douleur mécanique (aggravée par l’effort, soulagée par le repos), début souvent après un effort, bon état général, âge 20-50 ans, examen neurologique normal. Lombalgie secondaire (drapeaux rouges) : âge < 20 ou > 50 ans au premier épisode, douleur inflammatoire ou nocturne, fièvre, altération de l’état général, antécédent de cancer, traumatisme, corticothérapie, immunodépression, déficit neurologique. Causes : spondylodiscite, fracture, métastase, myélome, spondyloarthrite. Causes extrarachidiennes : colique néphrétique, pyélonéphrite, anévrisme de l’aorte, dissection, pancréatite, ulcère postérieur.",
    HAS, saisie=tri("Commune", "Secondaire", a=["Soulagée par le repos", "Début après un effort", "Âge de 35 ans"], b=["Douleur nocturne", "Fièvre", "Antécédent de cancer", "Corticothérapie au long cours"])))
C(Carte("lomb-urgences", "270-03", "complications", "Urgences devant une douleur lombaire", "multi", 1,
    "Urgences à identifier devant une douleur lombaire aiguë ?",
    ["Queue de cheval, anévrisme fissuré, colique compliquée"],
    ["Sphincters", "Aorte"],
    "Urgences",
    "Urgences : syndrome de la queue de cheval (anesthésie en selle, troubles sphinctériens, déficit bilatéral : IRM et chirurgie en urgence), sciatique paralysante (déficit ≤ 3/5) ou hyperalgique, anévrisme de l’aorte abdominale fissuré (douleur brutale, masse battante, choc), dissection aortique, spondylodiscite avec sepsis, colique néphrétique compliquée (fièvre, anurie, rein unique, hyperalgie), fracture instable ou compression médullaire métastatique.",
    COFER, saisie=multiple("+Syndrome de la queue de cheval", "+Anévrisme aortique fissuré", "+Colique néphrétique fébrile", "+Sciatique paralysante", "Lombalgie commune de 3 jours", "Contracture musculaire isolée")))
C(Carte("lomb-colique", "270-04", "maladies", "Colique néphrétique", "multi", 1,
    "Colique néphrétique : vrais énoncés ?",
    ["Douleur brutale, agitation, scanner sans injection"],
    ["Trajet", "Gravité"],
    "Colique néphrétique",
    "Colique néphrétique : douleur lombaire brutale, unilatérale, intense, paroxystique, sans position antalgique (agitation), irradiant vers la fosse iliaque et les organes génitaux externes, avec nausées et vomissements, signes urinaires, hématurie à la bandelette. Biologie : bandelette urinaire, créatinine, NFS et CRP, ECBU si fièvre ou bandelette positive. Imagerie : scanner abdomino-pelvien sans injection (low dose), en urgence si forme compliquée ; échographie chez la femme enceinte. Forme compliquée (fièvre, anurie, rein unique, hyperalgie) : drainage des urines en urgence (sonde JJ ou néphrostomie).",
    AFU, saisie=multiple("+Douleur sans position antalgique", "+Irradiation vers les organes génitaux", "+Scanner sans injection", "+Drainage urgent si fièvre", "Fièvre sans gravité", "Échographie interdite pendant la grossesse")))
C(Carte("lomb-imagerie", "270-05", "imagerie", "Indications de l’imagerie", "truefalse", 2,
    "Imagerie devant une lombalgie aiguë de l’adulte : vrai ou faux ?",
    ["Pas d’imagerie sans drapeau rouge"],
    ["IRM", "Six semaines"],
    "Imagerie",
    "Lombalgie commune sans drapeau rouge : aucune imagerie n’est indiquée initialement (HAS 2019), ni radiographie ni scanner ni IRM. En présence de drapeaux rouges : IRM en première intention (infection, tumeur, compression), en urgence en cas de syndrome de la queue de cheval ou de déficit ; scanner si IRM contre-indiquée ; radiographies si traumatisme ou suspicion de fracture. L’imagerie se discute aussi avant un geste (infiltration, chirurgie) ou en cas de persistance au-delà de 6 à 12 semaines.",
    HAS, saisie=vrai_faux("V L’IRM est l’examen de choix si drapeau rouge | La radiographie est l’examen de choix si drapeau rouge", "V Une queue de cheval impose une IRM en urgence | Une queue de cheval se surveille sans imagerie", "V Aucune imagerie si lombalgie commune récente | Une imagerie est requise dès une lombalgie commune récente", "F Une radiographie est systématique | Une radiographie n’est pas systématique", "F Le scanner est l’examen de première intention d’une lombalgie")))
C(Carte("lomb-biologie", "270-06", "biologie", "Bilan biologique", "multi", 2,
    "Bilan biologique devant une lombalgie avec drapeaux rouges ?",
    ["NFS, CRP, calcémie, électrophorèse des protéines"],
    ["Myélome", "Infection"],
    "Biologie",
    "Aucun bilan biologique pour une lombalgie commune. En cas de drapeaux rouges : hémogramme, CRP ou VS, calcémie, électrophorèse des protéines sériques (myélome), créatinine, phosphatases alcalines, hémocultures si fièvre ; selon l’orientation : PSA, bandelette urinaire et ECBU (pyélonéphrite, colique néphrétique), lipasémie.",
    COFER, saisie=multiple("+Électrophorèse des protéines sériques", "+CRP", "+Calcémie", "+Hémocultures si fièvre", "Bilan systématique dans la lombalgie commune", "Dosage des D-dimères")))
C(Carte("lomb-chronicisation", "270-07", "etiologies", "Facteurs de chronicisation", "multi", 2,
    "Facteurs de risque de passage à la lombalgie chronique ?",
    ["Peur-évitement, catastrophisme, insatisfaction au travail"],
    ["Drapeaux jaunes", "Travail"],
    "Chronicisation",
    "Facteurs de chronicisation (drapeaux jaunes, bleus, noirs) : croyances erronées et peur-évitement (kinésiophobie), catastrophisme, anxiété et dépression, attitude passive, repos au lit, insatisfaction ou pénibilité au travail, conflit professionnel ou litige, arrêt de travail prolongé, faible soutien social. Outils : STarT Back, Örebro. Prévention : rassurer, encourager le maintien de l’activité et du travail, kinésithérapie active, éviter le repos strict et la surmédicalisation.",
    HAS, saisie=multiple("+Peur et évitement du mouvement", "+Catastrophisme", "+Insatisfaction au travail", "+Arrêt de travail prolongé", "Maintien des activités physiques", "Reprise précoce du travail")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "lomb-examen": "edn-270-01-qc",
    "lomb-commune-secondaire": "edn-270-02-qc",
    "lomb-urgences": "edn-270-03-qc",
    "lomb-colique": "edn-270-04-qc",
    "lomb-imagerie": "edn-270-05-qc",
    "lomb-biologie": "edn-270-06-qc",
    "lomb-chronicisation": "edn-270-07-qc"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("lomb-w-urg", "270-03", "complications", "Urgences lombaires", "single", 6,
    "Lombalgie aiguë, anesthésie en selle, rétention urinaire : diagnostic urgent ?",
    ["Syndrome de la queue de cheval"],
    ["Troubles sphinctériens", "Périnée", "IRM urgente"],
    "Compression radiculaire",
    "Anesthésie en selle, troubles sphinctériens, déficit moteur bilatéral : syndrome de la queue de cheval, IRM et avis neurochirurgical en urgence. Autres urgences : dissection ou fissuration d’anévrisme aortique, pyélonéphrite obstructive.",
    HAS, saisie=unique("+Syndrome de la queue de cheval", "Lombalgie commune", "Contracture musculaire", "Poussée de spondylarthrite axiale inflammatoire")))
C(Carte("lomb-w-exam", "270-01", "signes", "Examen d’une douleur lombaire", "single", 6,
    "Homme âgé, douleur lombaire brutale, hypotension : palpation à faire ?",
    ["Palpation abdominale"],
    ["Masse battante", "Anévrisme", "Choc"],
    "Cause vasculaire",
    "Devant toute douleur lombaire aiguë : examen abdominal (masse battante), pouls, tension, température, BU, examen neurologique et du périnée. Fissuration d’anévrisme de l’aorte = urgence vitale.",
    HAS, saisie=unique("+Palpation abdominale", "Test de Schober", "Manœuvre de Lasègue", "Mesure de la distance doigts-sol en flexion")))
C(Carte("lomb-w-imag", "270-05", "imagerie", "Imagerie d’une lombalgie aiguë", "single", 6,
    "Lombalgie commune de 2 semaines sans drapeau rouge : imagerie ?",
    ["Aucune imagerie"],
    ["Drapeaux rouges absents", "Moins de 6 semaines", "HAS 2019"],
    "Évolution récente",
    "Lombalgie commune sans drapeau rouge : pas d’imagerie avant 6 semaines (radiographie ou IRM seulement si évolution défavorable ou geste envisagé). Drapeau rouge : IRM, ou scanner selon le contexte.",
    HAS, saisie=unique("+Aucune imagerie", "Radiographie du rachis lombaire", "Scanner lombaire", "IRM lombaire en urgence avec injection de gadolinium")))
C(Carte("lomb-w-bio", "270-06", "biologie", "Bilan biologique lombaire", "single", 6,
    "Lombalgie fébrile après 50 ans : examen biologique de première intention ?",
    ["NFS et CRP"],
    ["Syndrome inflammatoire", "Spondylodiscite", "Drapeau rouge"],
    "Inflammation",
    "Lombalgie avec drapeaux rouges : NFS, CRP (± VS), électrophorèse des protéines si suspicion de myélome, hémocultures si fièvre ; pas de bilan biologique pour la lombalgie commune.",
    COFER, saisie=unique("+NFS et CRP", "TSH", "Bilan lipidique", "Dosage de la vitamine D et de la parathormone")))
C(Carte("lomb-w-sec", "270-02", "etiologies", "Lombalgie commune ou secondaire", "single", 6,
    "Argument pour une lombalgie secondaire ?",
    ["Douleur nocturne non mécanique"],
    ["Horaire", "Repos", "Drapeau rouge"],
    "Rythme de la douleur",
    "Drapeaux rouges : âge < 20 ou > 55 ans, douleur non mécanique (nocturne, permanente), altération de l’état général, fièvre, antécédent de cancer, déficit neurologique, traumatisme, corticothérapie.",
    HAS, saisie=unique("+Douleur nocturne non mécanique", "Douleur calmée par le repos", "Effort de soulèvement déclenchant", "Âge de 35 ans avec bon état général conservé")))
C(Carte("lomb-w-cn", "270-04", "signes", "Colique néphrétique", "single", 6,
    "Colique néphrétique : irradiation typique de la douleur ?",
    ["Vers les organes génitaux"],
    ["Trajet urétéral", "Fosse lombaire", "Agitation"],
    "Trajet descendant",
    "Colique néphrétique : douleur lombaire brutale, unilatérale, irradiant vers l’avant et les organes génitaux externes, sans position antalgique, avec agitation ; hématurie à la BU. Scanner non injecté.",
    AFU, saisie=unique("+Vers les organes génitaux", "Vers l’épaule droite", "Vers la mâchoire", "Vers la face postérieure de la cuisse jusqu’au talon")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("lomb-q-urg1", "270-03", "signes", "Déficit moteur", "single", 5,
    "Radiculalgie : déficit moteur imposant un avis chirurgical urgent ?",
    ["Cotation ≤ 3/5"],
    ["Paralysie", "Force", "Testing"],
    "Seuil",
    "Urgences devant une douleur lombaire : syndrome de la queue de cheval (anesthésie en selle, troubles sphinctériens), radiculalgie paralysante (déficit ≤ 3/5), déficit moteur bilatéral, compression médullaire métastatique, anévrisme de l’aorte fissuré, colique néphrétique compliquée.",
    HAS, saisie=unique("+Cotation ≤ 3/5", "Cotation 5/5", "Réflexe achilléen vif", "Lasègue à 80°")))
C(Carte("lomb-q-urg2", "270-03", "etiologies", "Anévrisme fissuré", "single", 5,
    "Lombalgie brutale, hypotension, masse battante : diagnostic ?",
    ["Anévrisme aortique fissuré"],
    ["Aorte", "Pulsatile", "Hémorragie"],
    "Urgence",
    "Une lombalgie brutale avec hypotension chez un homme âgé fumeur fait évoquer une fissuration d’anévrisme de l’aorte abdominale : urgence chirurgicale.",
    HAS, saisie=unique("+Anévrisme aortique fissuré", "Lumbago commun", "Hernie discale L4-L5", "Pyélonéphrite aiguë obstructive gauche")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("lomb-j-int1", "270-01", "signes", "Lombalgie : drapeaux rouges", "multi", 5,
    "Lombalgie aiguë : éléments de l’interrogatoire évoquant une cause grave ?",
    ["Douleur nocturne non mécanique", "Antécédent de cancer", "Fièvre"],
    ["Drapeaux rouges", "Horaire"],
    "Interrogatoire",
    "L’interrogatoire précise mode de début, horaire (mécanique ou inflammatoire), irradiation et drapeaux rouges : âge < 20 ou > 50 ans, cancer, fièvre, altération de l’état général, douleur nocturne, traumatisme, déficit neurologique, troubles sphinctériens.",
    HAS, saisie=multiple("+Douleur nocturne non mécanique", "+Antécédent de cancer", "+Fièvre", "Effort de soulèvement déclenchant", "Soulagement par le repos")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("lomb-f-bio1", "270-06", "biologie", "Lombalgie commune : biologie", "single", 5,
    "Lombalgie commune aiguë sans drapeau rouge : bilan biologique ?",
    ["Aucun"],
    ["Commune", "Bénigne"],
    "Indication",
    "Aucun bilan biologique pour une lombalgie commune ; drapeaux rouges (âge > 50 ans, fièvre, AEG, cancer, douleur inflammatoire) : NFS, CRP, calcémie, phosphatases alcalines, électrophorèse des protéines, imagerie.",
    HAS, saisie=unique("+Aucun", "NFS et CRP", "Électrophorèse des protéines", "HLA-B27")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("lomb-d-cn1", "270-04", "signes", "Colique néphrétique", "single", 4,
    "Colique néphrétique : irradiation typique ?",
    ["Fosse iliaque et organes génitaux"],
    ["Uretère", "Descendante"],
    "Trajet",
    "Colique néphrétique : douleur lombaire brutale, unilatérale, intense, sans position antalgique, irradiant vers la fosse iliaque et les organes génitaux, agitation, nausées ; hématurie à la bandelette urinaire. Imagerie : scanner abdomino-pelvien sans injection (échographie chez la femme enceinte). Fièvre, anurie ou douleur rebelle : drainage des urines en urgence.",
    AFU, saisie=unique("+Fosse iliaque et organes génitaux", "Épaule droite", "Région interscapulaire", "Face interne de la cuisse")))
C(Carte("lomb-d-cn2", "270-04", "imagerie", "CN de la femme enceinte", "single", 5,
    "Colique néphrétique chez la femme enceinte : imagerie ?",
    ["Échographie"],
    ["Irradiation", "Grossesse"],
    "Choix",
    "Grossesse : échographie rénale et vésicale ; le scanner sans injection est l’examen de référence hors grossesse.",
    AFU, saisie=unique("+Échographie", "Scanner injecté", "Urographie intraveineuse", "Scintigraphie rénale")))
C(Carte("lomb-d-cn3", "270-04", "prises-en-charge", "CN compliquée", "single", 5,
    "Colique néphrétique fébrile : geste urgent ?",
    ["Drainage des urines"],
    ["Obstacle", "Pyélonéphrite"],
    "Urgence",
    "Colique néphrétique fébrile, anurique ou hyperalgique : drainage des urines en urgence (sonde JJ ou néphrostomie) et antibiotiques.",
    AFU, saisie=unique("+Drainage des urines", "Lithotritie extracorporelle immédiate", "Hydratation abondante", "AINS à forte dose")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("lomb-b-drp1", "270-02", "signes", "Drapeaux rouges", "multiple", 4,
    "Drapeaux rouges d’une lombalgie ?",
    ["Premier épisode après 50 ans", "Altération de l’état général", "Fièvre", "Déficit neurologique"],
    ["Secondaire", "Imagerie"],
    "Alerte",
    "Lombalgie commune : âge 20-50 ans, douleur mécanique, examen neurologique normal, sans signes généraux. Drapeaux rouges (lombalgie secondaire) : > 50 ans au premier épisode, antécédent de cancer, altération de l’état général, fièvre, douleur inflammatoire, traumatisme, déficit neurologique, immunodépression.",
    HAS, saisie=multiple("+Premier épisode après 50 ans", "+Altération de l’état général", "+Fièvre", "+Déficit neurologique", "Douleur mécanique calmée au repos", "Âge de 30 ans")))
C(Carte("lomb-b-drp2", "270-02", "signes", "Lombalgie commune", "single", 4,
    "Lombalgie commune : profil typique ?",
    ["20-50 ans, mécanique"],
    ["Examen normal", "Bénin"],
    "Profil",
    "La lombalgie commune touche typiquement l’adulte de 20-50 ans, avec douleur mécanique, examen neurologique normal et sans signes généraux.",
    COFER, saisie=unique("+20-50 ans, mécanique", "Après 70 ans, nocturne", "Fébrile et inflammatoire", "Avec déficit des releveurs")))
C(Carte("lomb-b-drp3", "270-02", "etiologies", "Lombalgie viscérale", "single", 5,
    "Douleur lombaire brutale, pulsatile, sujet âgé hypotendu : à évoquer ?",
    ["Fissuration d’anévrisme aortique"],
    ["Urgence", "Vasculaire"],
    "Différentiel",
    "Diagnostics différentiels des lombalgies : colique néphrétique, pyélonéphrite, fissuration d’anévrisme de l’aorte abdominale, pancréatite, ulcère postérieur.",
    AFU, saisie=unique("+Fissuration d’anévrisme aortique", "Lombalgie commune", "Arthrose interapophysaire", "Hernie discale L5-S1")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("lomb-i-img1", "270-05", "imagerie", "Lombalgie aiguë : imagerie", "multiple", 4,
    "Lombalgie aiguë de l’adulte : imagerie ?",
    ["Pas d’imagerie initialement sans drapeau rouge", "Imagerie en urgence si drapeau rouge", "IRM si évolution défavorable", "Imagerie avant un geste"],
    ["Persistance", "Fracture"],
    "Imagerie",
    "Lombalgie commune aiguë : aucune imagerie n’est indiquée initialement. En présence de drapeaux rouges (suspicion de fracture, d’infection, de cancer, de syndrome de la queue de cheval) : imagerie adaptée en urgence. IRM seulement si évolution défavorable ou en cas de persistance au-delà de 6 à 12 semaines. L’imagerie se discute aussi avant un geste (infiltration, chirurgie).",
    HAS, saisie=multiple("+Pas d’imagerie initialement sans drapeau rouge", "+Imagerie en urgence si drapeau rouge", "+IRM si évolution défavorable", "+Imagerie avant un geste", "Radiographie lombaire à J1", "Scanner annuel de surveillance")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("lomb-l-chr1", "270-07", "etiologies", "Drapeaux jaunes de la lombalgie", "multiple", 3,
    "Lombalgie : facteurs de chronicisation (drapeaux jaunes) ?",
    ["Croyances erronées", "Faible soutien social", "Peur-évitement"],
    ["Dos", "Psychosocial"],
    "Facteurs",
    "Facteurs de chronicisation (drapeaux jaunes) : croyances erronées (le mouvement abîme le dos), peur-évitement, catastrophisme, anxiété ou dépression, faible soutien social, insatisfaction au travail. Prévention : rassurer, encourager le maintien de l’activité, éviter le repos strict.",
    HAS, saisie=multiple("+Croyances erronées", "+Faible soutien social", "+Peur-évitement", "Âge inférieur à 30 ans", "Activité physique régulière")))
C(Carte("lomb-l-chr2", "270-07", "prises-en-charge", "Prévenir la chronicisation", "truefalse", 3,
    "Lombalgie aiguë : prévention de la chronicisation, vrai ou faux ?",
    ["Évaluer"],
    ["Dos", "Activité"],
    "Prévention",
    "Pour prévenir le passage à la chronicité : rassurer, encourager le maintien de l’activité, éviter le repos strict, repérer précocement les drapeaux jaunes et organiser un retour au travail adapté.",
    COFER, saisie=vrai_faux("V Maintien de l’activité | Repos strict au lit", "V Repérer les drapeaux jaunes | Ignorer les facteurs psychosociaux", "V Retour au travail précoce adapté | Arrêt de travail prolongé de principe")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("lomb-q2-ex1", "270-01", "signes", "Lombalgie aiguë : examen", "multiple", 2,
    "Lombalgie aiguë : éléments recherchés à l’interrogatoire et à l’examen ?",
    ["Mode de début", "Fièvre", "Indice de Schober", "Masse abdominale battante"],
    ["Rachis", "Examen"],
    "Examen",
    "L’interrogatoire précise mode de début, horaire, irradiation, drapeaux rouges (fièvre, altération de l’état général, cancer, toxicomanie intraveineuse, traumatisme). Examen : raideur, indice de Schober, distance doigts-sol, examen neurologique, abdomen (masse battante : fissuration d’anévrisme de l’aorte = urgence vitale), fosses lombaires.",
    HAS, saisie=multiple("+Mode de début", "+Fièvre", "+Indice de Schober", "+Masse abdominale battante", "Test de Romberg", "Acuité visuelle")))
C(Carte("lomb-q2-urg1", "270-03", "prises-en-charge", "Lombalgie : urgences", "multiple", 3,
    "Douleur lombaire : situations d’urgence ?",
    ["Anesthésie en selle", "Déficit moteur bilatéral", "Fissuration d’anévrisme aortique", "Pyélonéphrite obstructive"],
    ["Rachis", "Urgence"],
    "Urgences",
    "Urgences devant une douleur lombaire : syndrome de la queue de cheval (anesthésie en selle, troubles sphinctériens), compression médullaire métastatique, déficit moteur bilatéral : avis neurochirurgical en urgence ; spondylodiscite ; fissuration d’anévrisme de l’aorte ; pyélonéphrite obstructive ; dissection aortique.",
    HAS, saisie=multiple("+Anesthésie en selle", "+Déficit moteur bilatéral", "+Fissuration d’anévrisme aortique", "+Pyélonéphrite obstructive", "Lombalgie après port de charge sans signe neurologique", "Contracture paravertébrale isolée")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("lomb-r2-bio1", "270-06", "biologie", "Lombalgie aiguë : biologie", "truefalse", 2,
    "Bilan biologique d’une douleur lombaire aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Dos", "Bilan"],
    "Drapeaux rouges",
    "Pas de bilan biologique pour une lombalgie commune. Avec drapeaux rouges (fièvre, douleur inflammatoire, cancer, AEG) : NFS, CRP, électrophorèse, calcémie, phosphatases alcalines. Bandelette urinaire si suspicion de colique néphrétique ou de pyélonéphrite.",
    HAS, saisie=vrai_faux("V Lombalgie commune : pas de bilan | Lombalgie commune : CRP de routine", "V Drapeau rouge : NFS et CRP | Drapeau rouge : attendre 6 semaines", "V Bandelette si colique néphrétique | Bandelette sans intérêt")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("lomb-u2-cn1", "270-04", "imagerie", "Colique néphrétique : diagnostic", "truefalse", 2,
    "Colique néphrétique, examens et urgence : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lombaire", "Calcul"],
    "Diagnostic",
    "Colique néphrétique : douleur lombaire brutale unilatérale, irradiant vers les organes génitaux, agitation, hématurie à la bandelette urinaire. Le scanner sans injection est l’examen de référence hors grossesse (échographie chez la femme enceinte). Formes compliquées (colique néphrétique fébrile, anurie, rein unique, hyperalgique) : drainage en urgence si forme compliquée.",
    AFU, saisie=vrai_faux("V Scanner sans injection en référence | Scanner injecté en première intention", "V Hématurie à la bandelette | Protéinurie massive à la bandelette", "V Fébrile : drainage en urgence | Fébrile : lithotritie en urgence")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("lomb-w2-dd1", "270-02", "maladies", "Lombalgie commune ou secondaire", "multiple", 3,
    "Lombalgie : drapeaux rouges orientant vers une cause secondaire ?",
    ["Âge > 50 ans au début", "Fièvre", "Antécédent de cancer", "Douleur non mécanique nocturne"],
    ["Rachis", "Lombaire"],
    "Drapeaux rouges",
    "Lombalgie commune : douleur mécanique, examen neurologique normal, sans drapeaux rouges. Drapeaux rouges : âge > 50 ans ou < 20 ans, antécédent de cancer, fièvre, AEG, douleur non mécanique, traumatisme, corticothérapie, déficit neurologique. Diagnostics différentiels des lombalgies : causes extrarachidiennes (colique néphrétique, anévrisme de l’aorte, pancréatite, ulcère postérieur).",
    HAS, saisie=multiple("+Âge > 50 ans au début", "+Fièvre", "+Antécédent de cancer", "+Douleur non mécanique nocturne", "Douleur mécanique avec examen neurologique normal", "Raideur matinale de moins de 15 minutes")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("lomb-b3-meta1", "270-03", "maladies", "Lombalgie : compression médullaire", "unique", 2,
    "Cancer connu, dorsalgie et faiblesse des jambes : diagnostic urgent ?",
    ["Compression médullaire métastatique"],
    ["Rachis", "Cancer"],
    "Urgence",
    "Urgences devant une douleur lombaire : syndrome de la queue de cheval (anesthésie en selle, troubles sphinctériens : chirurgie en urgence), radiculalgie avec déficit moteur ≤ 3/5, fissuration d’anévrisme aortique (douleur brutale, hypotension), compression médullaire métastatique (avis neurochirurgical en urgence), spondylodiscite, dissection, colique néphrétique compliquée.",
    HAS, saisie=unique("+Compression médullaire métastatique", "Lombalgie commune", "Spondylarthrite ankylosante", "Tassement vertébral ostéoporotique simple")))
C(Carte("lomb-b3-int1", "270-01", "signes", "Lombalgie : drapeaux rouges", "multiple", 2,
    "Lombalgie : éléments de l’interrogatoire évoquant une cause grave ?",
    ["Toxicomanie intraveineuse", "Altération de l’état général", "Douleur nocturne"],
    ["Rachis", "Drapeaux"],
    "Interrogatoire",
    "Drapeaux rouges : début après 50 ans, douleur inflammatoire (nocturne), fièvre, altération de l’état général, antécédent de cancer, toxicomanie intraveineuse, immunodépression, traumatisme, corticothérapie, déficit neurologique ; examen : rachis (distance doigts-sol), palpation des fosses lombaires et de l’abdomen (anévrisme ; fissuration = urgence vitale).",
    HAS, saisie=multiple("+Toxicomanie intraveineuse", "+Altération de l’état général", "+Douleur nocturne", "Effort de soulèvement", "Travail de bureau")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("lomb-d3-bio1", "270-06", "biologie", "Lombalgie aiguë : bilan", "truefalse", 1,
    "Lombalgie aiguë, bilan biologique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rachis", "Bilan"],
    "Bilan",
    "Lombalgie commune aiguë sans drapeau rouge : aucun bilan biologique ni imagerie ; lombalgie avec drapeaux rouges : NFS, CRP (ou VS), calcémie, électrophorèse des protéines sériques, créatinine, voire PSA ; imagerie orientée (IRM).",
    HAS, saisie=vrai_faux("V Aucun bilan sans drapeau rouge | Bilan systématique sans drapeau rouge", "V CRP si drapeau rouge | CRP inutile si drapeau rouge", "F Électrophorèse inutile si drapeau rouge | Électrophorèse si drapeau rouge")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("lomb-g3-drap1", "270-03", "signes", "Lombalgie : drapeaux rouges", "multiple", 2,
    "Lombalgie : drapeaux rouges évoquant une cause spécifique ?",
    ["Antécédent de cancer", "Fièvre", "Douleur nocturne inflammatoire"],
    ["Rachis", "Alerte"],
    "Drapeaux rouges",
    "Lombalgie : drapeaux rouges : âge < 20 ans ou > 50 ans, antécédent de cancer, fièvre, perte de poids, douleur nocturne inflammatoire, traumatisme, immunodépression, corticothérapie (fracture), déficit neurologique, syndrome de la queue de cheval, douleur thoracique associée ; imagerie et bilan alors indiqués.",
    HAS, saisie=multiple("+Antécédent de cancer", "+Fièvre", "+Douleur nocturne inflammatoire", "Douleur mécanique après port de charge", "Âge de 30 ans")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("lomb-i3-dd1", "270-02", "maladies", "Lombalgie : causes extrarachidiennes", "multiple", 2,
    "Douleur lombaire : causes extrarachidiennes à évoquer ?",
    ["Fissuration d’anévrisme aortique", "Ulcère postérieur", "Pancréatite"],
    ["Dos", "Abdomen"],
    "Différentiel",
    "Diagnostics différentiels des lombalgies : causes extrarachidiennes (colique néphrétique, pyélonéphrite, fissuration d’anévrisme de l’aorte abdominale, pancréatite, ulcère postérieur, cancer du pancréas) ; drapeaux rouges ; la lombalgie commune touche l’adulte de 20-50 ans avec examen neurologique normal.",
    HAS, saisie=multiple("+Fissuration d’anévrisme aortique", "+Ulcère postérieur", "+Pancréatite", "Lombalgie commune mécanique", "Hernie discale")))
C(Carte("lomb-i3-int1", "270-01", "signes", "Lombalgie aiguë : drapeaux rouges", "multiple", 2,
    "Lombalgie aiguë : drapeaux rouges à l’interrogatoire ?",
    ["Début après 50 ans", "Altération de l’état général", "Antécédent de cancer"],
    ["Dos", "Urgence"],
    "Drapeaux rouges",
    "Interrogatoire d’une lombalgie aiguë : mode de début, irradiation (radiculaire), horaire ; drapeaux rouges : début après 50 ans, traumatisme, fièvre, altération de l’état général, antécédent de cancer, douleur non mécanique, déficit neurologique ; fissuration d’anévrisme de l’aorte = urgence vitale ; examen : distance doigts-sol, Lasègue.",
    HAS, saisie=multiple("+Début après 50 ans", "+Altération de l’état général", "+Antécédent de cancer", "Douleur calmée par le repos", "Douleur après port de charge")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("lomb-l3-urg1", "270-03", "signes", "Douleur lombaire : urgences", "match", 2,
    "Associer chaque douleur lombaire à l’urgence évoquée",
    ["Appariement"],
    ["Dos", "Urgence"],
    "Urgences",
    "Urgences devant une douleur lombaire : lombalgie brutale avec hypotension chez un homme âgé fumeur, masse battante : fissuration d’anévrisme de l’aorte abdominale ; douleur thoracique associée : dissection aortique ; troubles sphinctériens et anesthésie en selle : syndrome de la queue de cheval (avis neurochirurgical, chirurgie en urgence) ; radiculalgie avec déficit moteur ≤ 3/5 ; fièvre et douleur lombaire : pyélonéphrite obstructive.",
    HAS, saisie=appariement(("Masse battante, hypotension", "Anévrisme aortique fissuré"), ("Troubles sphinctériens", "Queue de cheval"), ("Douleur thoracique associée", "Dissection aortique"), ("Fièvre et obstacle", "Pyélonéphrite obstructive"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("lomb-o3-urg1", "270-03", "complications", "Lombalgie : urgences", "match", 2,
    "Associer chaque lombalgie urgente à son diagnostic",
    ["Appariement"],
    ["Lombes", "Urgence"],
    "Urgences",
    "Une lombalgie brutale avec hypotension chez un homme âgé fumeur fait évoquer une fissuration d’anévrisme de l’aorte abdominale (chirurgie en urgence) ; urgences chirurgicales : syndrome de la queue de cheval (avis neurochirurgical en urgence), radiculalgie avec déficit moteur ≤ 3/5, fracture instable ; urgences médicales : spondylodiscite avec sepsis, colique néphrétique compliquée ; drapeaux rouges.",
    HAS, saisie=appariement(("Homme âgé fumeur, hypotension", "Anévrisme aortique fissuré"), ("Anesthésie en selle, rétention", "Queue de cheval"), ("Releveurs du pied à 2/5", "Sciatique paralysante"), ("Fièvre et douleur discale", "Spondylodiscite"))))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("lomb-ov1-com", "270-02", "maladies", "Douleur lombaire sans drapeau rouge", "unique", 3,
    "Douleur lombaire mécanique depuis 10 jours, {25-45} ans, sans drapeau rouge : diagnostic ?",
    ["Lombalgie commune"],
    ["Bénigne", "Activité maintenue"],
    "Drapeaux rouges",
    "Lombalgie commune : douleur lombaire mécanique sans signe d’alerte (premier épisode après 50 ans, fièvre, altération de l’état général, antécédent de cancer, douleur inflammatoire ou nocturne, traumatisme, déficit neurologique) ; pas d’imagerie avant 6 semaines d’évolution en l’absence de drapeau rouge ; maintien des activités et antalgiques ; la spondyloarthrite donne une douleur inflammatoire.",
    HAS, saisie=unique("+Lombalgie commune", "Spondylodiscite", "Tassement vertébral", "Spondyloarthrite")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-270-01", "270-05", "imagerie", "Douleur lombaire", "unique", 5,
    "Lombalgie avec fièvre et raideur : quelle imagerie demander ?",
    ["IRM du rachis"],
    ["Spondylodiscite", "Hémocultures"],
    "Repère",
    "L’IRM montre précocement l’atteinte disco-vertébrale et l’épidurite.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+IRM du rachis", "Radiographie simple répétée", "Scintigraphie thyroïdienne", "Échographie rénale seule")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-270-02", "270-05", "imagerie", "Lombalgie", "unique", 7,
    "Lombalgie de plus de 3 mois : quel examen demander d’abord ?",
    ["IRM lombaire"],
    ["Évolution chronique", "Radiographies si IRM impossible"],
    "Exploration",
    "HAS 2019 : seulement au-delà de trois mois ou devant un drapeau rouge.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+IRM lombaire", "Scintigraphie", "Scanner thoracique", "Myélographie")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-270-03", "270-01", "signes", "Lombalgie", "unique", 7,
    "Lombalgie : quelle radiculalgie part de la racine L4 ?",
    ["Face antérieure de cuisse"],
    ["Réflexe rotulien diminué", "Cruralgie"],
    "Sémiologie",
    "Signe de Léri.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Face antérieure de cuisse", "Face postérieure de jambe", "Plante du pied", "Bord externe du pied")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-270-04", "270-04", "medicaments", "Colique néphrétique", "unique", 7,
    "Colique néphrétique : quel antalgique de première ligne ?",
    ["Kétoprofène intraveineux"],
    ["AINS", "Sauf grossesse, insuffisance rénale"],
    "Traitement",
    "100 mg en 20 minutes.",
    ("AFU-SFMU · Prise en charge des coliques néphrétiques de l’adulte dans les services d’urgences (2008, actualisée)", "https://www.urofrance.org"), saisie=unique("+Kétoprofène intraveineux", "Morphine d’emblée", "Paracétamol oral", "Phloroglucinol seul")))
C(Carte("v70-270-05", "270-05", "imagerie", "Lombalgie", "unique", 7,
    "Fracture vertébrale : quel signe d’IRM la dit récente ?",
    ["Œdème médullaire"],
    ["Hyposignal T1, hypersignal STIR", "Disparaît en mois"],
    "Imagerie",
    "Mur postérieur à examiner.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Œdème médullaire", "Condensation", "Hernie de Schmorl", "Gaz discal")))
C(Carte("v71-270-01", "270-02", "maladies", "Douleur lombaire avant éruption", "unique", 5,
    "Douleur lombaire en bande unilatérale avec hyperesthésie, sans éruption encore : quelle cause évoquer ?",
    ["Zona débutant"],
    ["Dermatome", "Quelques jours"],
    "Étiologie",
    "La douleur radiculaire précède l’éruption de 2 à 4 jours : réexaminer la peau avant de conclure à une sciatique ou à une colique.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Zona débutant", "Colique néphrétique", "Spondylarthrite", "Fissuration d’anévrisme")))
C(Carte("v71-270-02", "270-02", "maladies", "Douleur du flanc et FA", "unique", 6,
    "FA sans anticoagulant, douleur lombaire brutale, LDH très élevées : quel diagnostic ?",
    ["Infarctus rénal"],
    ["Embolie", "Hématurie"],
    "Étiologie",
    "Embolie artérielle rénale : douleur du flanc, hématurie, LDH très augmentées. Angioscanner en urgence.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Infarctus rénal", "Lombalgie commune", "Kyste rénal simple", "Sciatique L5")))
C(Carte("v71-270-03", "270-05", "seuils", "Colique et uroscanner", "unique", 6,
    "Colique néphrétique simple non fébrile : quel délai maximal pour le scanner ?",
    ["48 heures"],
    ["Sans injection", "Douleur calmée"],
    "Délai",
    "Forme simple : échographie et cliché d’abdomen, ou scanner sans injection, dans les 48 heures. Forme compliquée ou terrain fragile : en urgence.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+48 heures", "1 heure", "15 jours", "3 mois")))
C(Carte("v71-270-04", "270-04", "medicaments", "Kétoprofène et contre-indication", "unique", 5,
    "Colique néphrétique : quelle situation contre-indique les AINS ?",
    ["Insuffisance rénale"],
    ["Rein unique", "Grossesse"],
    "Contre-indication",
    "Aussi : grossesse, ulcère évolutif, allergie, anticoagulant. Prendre alors un morphinique titré.",
    ("AFU-SFMU · Prise en charge des coliques néphrétiques de l’adulte dans les services d’urgences (2008, actualisée)", "https://www.urofrance.org"), saisie=unique("+Insuffisance rénale", "Hyperuricémie", "Asthme ancien équilibré", "Diabète équilibré")))
C(Carte("v71-270-05", "270-04", "prises-en-charge", "Colique : filtrer les urines", "unique", 3,
    "Après une colique néphrétique simple : pourquoi filtrer les urines ?",
    ["Analyser le calcul"],
    ["Tamis", "Spectrophotométrie infrarouge"],
    "Conseil",
    "Le calcul recueilli est analysé en spectrophotométrie infrarouge : sa composition guide la prévention.",
    ("AFU-SFMU · Prise en charge des coliques néphrétiques de l’adulte dans les services d’urgences (2008, actualisée)", "https://www.urofrance.org"), saisie=unique("+Analyser le calcul", "Mesurer la diurèse", "Doser la protéinurie", "Prévenir l’infection")))
C(Carte("v71-270-06", "270-04", "imagerie", "Dilatation des cavités", "unique", 5,
    "Colique néphrétique : au bout de combien de temps la dilatation peut-elle manquer à l’échographie ?",
    ["Dans les premières heures"],
    ["Faux négatif", "Cavités fines"],
    "Imagerie",
    "La dilatation met quelques heures à apparaître : une échographie normale très précoce n’élimine pas l’obstacle.",
    ("AFU-SFMU · Prise en charge des coliques néphrétiques de l’adulte dans les services d’urgences (2008, actualisée)", "https://www.urofrance.org"), saisie=unique("+Dans les premières heures", "Après 2 jours", "Après une semaine", "Après un mois")))
C(Carte("v71-270-07", "270-02", "maladies", "Neuf fois sur dix", "unique", 1,
    "Mal de dos aigu sans signe d’alerte : quel diagnostic ?",
    ["Lombalgie commune"],
    ["Pas d’imagerie", "Bouger"],
    "Diagnostic",
    "Elle guérit le plus souvent en moins de six semaines.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Lombalgie commune", "Spondylodiscite", "Tassement malin", "Spondylarthrite")))
C(Carte("v71-270-08", "270-02", "maladies", "La peau va parler demain", "unique", 2,
    "Brûlure en ceinture d’un seul côté, peau normale : que guetter ?",
    ["Zona débutant"],
    ["Un dermatome", "Vésicules sous deux à quatre jours"],
    "Diagnostic",
    "Un antiviral se donne dans les 72 heures.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Zona débutant", "Psoriasis en gouttes", "Eczéma nummulaire", "Érythème noueux")))
C(Carte("v71-270-09", "270-02", "maladies", "Une embole ailleurs qu’au cerveau", "unique", 2,
    "LDH très élevées et douleur du flanc en fibrillation atriale : quel diagnostic ?",
    ["Infarctus rénal"],
    ["Hématurie possible", "Angioscanner"],
    "Diagnostic",
    "Une embolie part de l’auricule gauche.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Infarctus rénal", "Calcul urétéral", "Pyélonéphrite", "Kyste hémorragique")))
C(Carte("v71-270-10", "270-03", "complications", "Une hernie au milieu", "unique", 1,
    "Volumineuse hernie discale médiane L4-L5 : quelle urgence neurologique ?",
    ["Syndrome de la queue de cheval"],
    ["Troubles sphinctériens", "Périnée insensible"],
    "Urgence",
    "L’opération se fait dans les 48 heures.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Syndrome de la queue de cheval", "Méralgie paresthésique bilatérale", "Sciatique simple", "Syndrome du piriforme")))
C(Carte("v71-270-11", "270-03", "seuils", "La sciatique paralysante", "unique", 2,
    "Quelle force musculaire définit une sciatique paralysante ?",
    ["Cotation ≤ 3/5"],
    ["Releveurs du pied", "Avis en urgence"],
    "Seuil",
    "Un déficit progressif compte autant que le chiffre.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Cotation ≤ 3/5", "Cotation à 4/5", "Cotation à 5/5", "Réflexe achilléen aboli")))
C(Carte("v71-270-12", "270-03", "complications", "Le dos d’un prostatique traité", "unique", 2,
    "Cancer de la prostate et douleur dorsale nocturne : quelle urgence écarter ?",
    ["Compression médullaire métastatique"],
    ["IRM du rachis entier", "Dexaméthasone"],
    "Urgence",
    "Le pronostic dépend de la marche au moment du traitement.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Compression médullaire métastatique", "Fracture de fatigue sacrée", "Hernie discale thoracique", "Syringomyélie")))
C(Carte("v71-270-13", "270-04", "imagerie", "Sans rayons pour elle", "unique", 1,
    "Douleur lombaire typique à 26 SA : quelle imagerie en premier ?",
    ["Échographie"],
    ["Aucune irradiation", "Dilatation droite physiologique"],
    "Imagerie",
    "Une dilatation droite modérée est physiologique à ce terme.",
    ("AFU-SFMU · Prise en charge des coliques néphrétiques de l’adulte dans les services d’urgences (2008, actualisée)", "https://www.urofrance.org"), saisie=unique("+Échographie", "Scanner injecté", "Urographie intraveineuse", "Scintigraphie")))
C(Carte("v71-270-14", "270-04", "prises-en-charge", "Du pus derrière un calcul", "unique", 1,
    "Calcul obstructif, 39 °C et frissons : quelle mesure compte autant que l’antibiotique ?",
    ["Drainage des urines"],
    ["JJ ou néphrostomie", "Hémocultures et ECBU"],
    "Geste",
    "On traitera le calcul plus tard.",
    ("AFU-SFMU · Prise en charge des coliques néphrétiques de l’adulte dans les services d’urgences (2008, actualisée)", "https://www.urofrance.org"), saisie=unique("+Drainage des urines", "Lithotritie extracorporelle", "Néphrectomie", "Hyperhydratation")))
C(Carte("v71-270-15", "270-04", "medicaments", "Pas d’ibuprofène ici", "unique", 1,
    "Créatininémie à 190 µmol/L et calcul de l’uretère : pourquoi préférer la morphine ?",
    ["Insuffisance rénale"],
    ["AINS néphrotoxiques", "Grossesse avancée aussi"],
    "Situation",
    "Une grossesse avancée les interdit aussi.",
    ("AFU-SFMU · Prise en charge des coliques néphrétiques de l’adulte dans les services d’urgences (2008, actualisée)", "https://www.urofrance.org"), saisie=unique("+Insuffisance rénale", "Hypertension traitée", "Migraine", "Asthme ancien guéri")))
C(Carte("v71-270-16", "270-04", "imagerie", "Trop tôt pour voir", "unique", 3,
    "Échographie rénale normale, crise typique débutée depuis peu : quand l’absence de dilatation est-elle banale ?",
    ["Dans les premières heures"],
    ["Faux négatif fréquent", "Scanner sans injection si doute"],
    "Délai",
    "Le scanner sans injection tranche.",
    ("AFU-SFMU · Prise en charge des coliques néphrétiques de l’adulte dans les services d’urgences (2008, actualisée)", "https://www.urofrance.org"), saisie=unique("+Dans les premières heures", "Au bout de trois jours", "Après une semaine", "Après un mois")))
C(Carte("v71-270-17", "270-04", "medicaments", "L’injection qui soulage", "unique", 1,
    "EVA à 9, agité, flanc droit, rein normal : quelle ampoule perfuser ?",
    ["Kétoprofène intraveineux"],
    ["AINS", "Morphine si insuffisant"],
    "Traitement",
    "On ajoute de la morphine si cela ne suffit pas.",
    ("AFU-SFMU · Prise en charge des coliques néphrétiques de l’adulte dans les services d’urgences (2008, actualisée)", "https://www.urofrance.org"), saisie=unique("+Kétoprofène intraveineux", "Paracétamol rectal", "Phloroglucinol oral", "Tramadol oral")))
C(Carte("v71-270-18", "270-04", "prises-en-charge", "Une passoire utile", "unique", 2,
    "Tamis remis à la sortie après une crise néphrétique : dans quel but ?",
    ["Analyser le calcul"],
    ["Spectrophotométrie infrarouge", "Composition et prévention"],
    "But",
    "La spectrophotométrie infrarouge en donne la composition.",
    ("AFU-SFMU · Prise en charge des coliques néphrétiques de l’adulte dans les services d’urgences (2008, actualisée)", "https://www.urofrance.org"), saisie=unique("+Analyser le calcul", "Mesurer la diurèse", "Dépister une infection", "Compter les mictions")))
C(Carte("v71-270-19", "270-05", "imagerie", "Une vertèbre qui brûle", "unique", 1,
    "Mal de dos fébrile, CRP à 160, souffle cardiaque : quelle imagerie voir en urgence ?",
    ["IRM du rachis"],
    ["Spondylodiscite", "Hémocultures associées"],
    "Imagerie",
    "On y ajoute des hémocultures.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+IRM du rachis", "Radiographie seule", "Densitométrie", "Échographie lombaire")))
C(Carte("v71-270-20", "270-05", "imagerie", "Trois mois, c’est long", "unique", 2,
    "Mal au bas du dos depuis cinq mois : quelle imagerie en premier choix ?",
    ["IRM lombaire"],
    ["Sans irradiation", "Plus d’un trimestre d’évolution"],
    "Examen",
    "Elle n’irradie pas et montre disques et racines.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+IRM lombaire", "Scanner cérébral", "Radiographie du bassin seule", "Scintigraphie osseuse")))
C(Carte("v71-270-21", "270-05", "imagerie", "Dater un tassement", "unique", 3,
    "Deux vertèbres tassées sur la radiographie : quel signe IRM désigne la fracture du mois ?",
    ["Œdème médullaire"],
    ["Hypersignal STIR", "Disparaît en quelques mois"],
    "Signe",
    "Il disparaît en quelques mois.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Œdème médullaire", "Hyposignal en T2", "Ostéophytes", "Pincement discal")))
C(Carte("v71-270-22", "270-05", "seuils", "Pas dans la minute", "unique", 2,
    "Colique néphrétique calmée par le kétoprofène, apyrétique : sous combien de temps faire le scanner ?",
    ["48 heures"],
    ["Sans injection", "Urgence si fièvre ou anurie"],
    "Délai",
    "Une fièvre ou une anurie impose l’urgence.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+48 heures", "1 heure", "15 jours", "3 mois")))
C(Carte("v71-270-23", "270-01", "signes", "Vers le genou, par devant", "unique", 7,
    "Radiculalgie avec réflexe rotulien aboli : quel trajet de cuisse ?",
    ["La face antérieure"],
    ["Racine L4", "Quadriceps"],
    "Trajet",
    "Elle descend jusqu’au bord interne de la jambe.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+La face antérieure", "La face postérieure", "La face externe", "Le pli fessier")))
C(Carte("v71-270-24", "270-06", "biologie", "Un dos et une anémie", "unique", 4,
    "Lombalgie, anémie et VS à 90 à 68 ans : quel examen de sang ?",
    ["Électrophorèse des protéines sériques"],
    ["Myélome", "Drapeaux rouges"],
    "Examen",
    "On y associe calcémie et créatinine.",
    ("HAS · Prise en charge du patient présentant une lombalgie commune (2019)", "https://www.has-sante.fr"), saisie=unique("+Électrophorèse des protéines sériques", "Dosage du facteur rhumatoïde", "Typage HLA-B27", "Dosage de l’acide urique")))
