"""Item 109 · Troubles de la marche et de l’équilibre."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEN = ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr")
GER = ("Collège national des enseignants de gériatrie · Référentiel, troubles de la marche et chutes", "https://www.sfgg.org")
HAS = ("HAS · Évaluation et prise en charge des personnes âgées faisant des chutes répétées (2009)", "https://www.has-sante.fr")

LOT = Lot(items=[109], theme={109: "neuro"}, icone={109: "motor"}, etiquette={109: "Troubles de la marche"})
C = LOT.cartes.append

C(Carte("marc-interrogatoire", "109-01", "signes", "Interrogatoire d’un trouble de la marche", "multi", 1,
    "Éléments clés de l’interrogatoire devant un trouble de la marche ?",
    ["Mode d’installation, chutes, médicaments, signes associés"],
    ["Évolution", "Iatrogénie"],
    "Interrogatoire",
    "Interrogatoire : ancienneté et mode d’installation (brutal : AVC, compression médullaire ; progressif : neurodégénératif), évolution, périmètre de marche et claudication, chutes et peur de tomber, douleurs, médicaments (benzodiazépines, neuroleptiques, antihypertenseurs, antiépileptiques), alcool, signes associés (troubles sensitifs, sphinctériens, cognitifs, vertiges, troubles visuels), antécédents, retentissement sur l’autonomie.",
    CEN, saisie=multiple("+Mode d’installation", "+Prise de benzodiazépines", "+Troubles sphinctériens associés", "Allergies alimentaires", "Groupe sanguin", "Vaccination antitétanique")))
C(Carte("marc-examen", "109-02", "signes", "Examen d’un trouble de la marche", "multi", 1,
    "Examen d’un patient avec trouble de la marche ?",
    ["Observer la marche, Romberg, examen neurologique complet"],
    ["Yeux fermés", "Épreuves dynamiques"],
    "Examen",
    "Observer la marche spontanée (longueur du pas, polygone de sustentation, ballant des bras, demi-tour, initiation), la marche sur les talons et sur la pointe des pieds, en tandem, la station debout pieds joints yeux ouverts puis fermés (Romberg), la station unipodale, le lever de chaise. Examen neurologique complet (force, tonus, réflexes, sensibilité profonde, coordination, signes extrapyramidaux), ostéoarticulaire (rachis, hanches, genoux, pieds), recherche d’hypotension orthostatique, examen de la vision et de l’audition.",
    CEN, saisie=multiple("+Manœuvre de Romberg", "+Observer le demi-tour", "+Recherche d’hypotension orthostatique", "Mesure de la taille", "Examen limité au patient allongé", "Électroencéphalogramme au lit")))
C(Carte("marc-echelles", "109-03", "scores", "Échelles de la marche et de l’équilibre", "match", 3,
    "Associez chaque test à son seuil pathologique.",
    ["Station unipodale → moins de 5 secondes"],
    ["Chute", "Temps"],
    "Échelles",
    "Tests du risque de chute (HAS 2009) : Timed Up and Go (se lever d’une chaise, marcher 3 m, faire demi-tour, revenir s’asseoir ; ≥ 20 s pathologique), station unipodale (< 5 s), vitesse de marche (< 0,8 m/s), test « marcher en parlant » (arrêt de la marche quand le patient parle), test de Tinetti (équilibre et marche), 5 levers de chaise. Ils quantifient le trouble et suivent l’évolution.",
    HAS, saisie=appariement(("Timed Up and Go", "20 secondes ou plus"), ("Station unipodale", "Moins de 5 secondes"), ("Vitesse de marche", "Moins de 0,8 m/s"), ("Marcher en parlant", "Arrêt de la marche pour parler"))))
C(Carte("marc-etiologies", "109-04", "signes", "Principales démarches pathologiques", "match", 1,
    "Associez chaque démarche à son étiologie.",
    ["Steppage → paralysie des releveurs du pied"],
    ["Polygone", "Petits pas"],
    "Étiologies",
    "Démarche fauchante : hémiplégie spastique (AVC). Démarche spastique bilatérale (ciseaux) : myélopathie. Ataxie cérébelleuse : élargissement du polygone, embardées, Romberg négatif (pas d’aggravation à la fermeture des yeux). Ataxie proprioceptive : démarche talonnante, Romberg positif (aggravation yeux fermés). Démarche parkinsonienne : petits pas, festination, enrayage cinétique (freezing), perte du ballant des bras, demi-tour décomposé. Steppage : paralysie des releveurs du pied (neuropathie, sciatique L5, lésion du nerf fibulaire). Démarche dandinante : myopathie. Démarche vestibulaire : déviation latéralisée, Romberg latéralisé.",
    CEN, saisie=appariement(("Démarche fauchante", "Hémiplégie spastique"), ("Démarche talonnante", "Atteinte proprioceptive"), ("Steppage", "Paralysie des releveurs du pied"), ("Festination et freezing", "Syndrome parkinsonien"), ("Élargissement du polygone", "Syndrome cérébelleux"))))
C(Carte("marc-boiterie", "109-05", "signes", "Boiterie de l’adulte", "sort", 2,
    "Douleur à la marche : claudication artérielle ou neurogène ?",
    ["Soulagée en se penchant en avant : neurogène"],
    ["Repos", "Position"],
    "Boiterie",
    "Devant une boiterie : esquive (douleur, appui raccourci : coxarthrose, fracture, ostéonécrose) ou équilibration (insuffisance des moyens fessiers). Une claudication intermittente impose de distinguer l’origine artérielle (douleur du mollet à l’effort, cédant en quelques minutes à l’arrêt même debout, pouls abolis, IPS < 0,9) de l’origine neurogène (canal lombaire étroit : douleurs radiculaires et paresthésies des deux membres, soulagées par la position assise ou penchée en avant, pouls présents). L’examen de la hanche et du rachis est systématique.",
    CEN, saisie=tri("Artérielle", "Neurogène", a=["Douleur du mollet cédant à l’arrêt debout", "Pouls distaux abolis", "IPS inférieur à 0,9"], b=["Soulagée assis ou penché en avant", "Paresthésies radiculaires", "Canal lombaire étroit"])))
C(Carte("marc-astasie", "109-06", "signes", "Astasie-abasie", "single", 2,
    "Astasie-abasie : définition ?",
    ["Station et marche impossibles sans déficit"],
    ["Couché", "Debout"],
    "Définition",
    "L’astasie-abasie est l’impossibilité de tenir debout (astasie) et de marcher (abasie) alors que l’examen en position couchée ne retrouve aucun déficit moteur, sensitif ou cérébelleux suffisant pour l’expliquer. Elle traduit un trouble de l’organisation posturale et de l’initiation de la marche.",
    CEN, saisie=unique("+Station et marche impossibles sans déficit", "Chute brutale sans perte de connaissance", "Paraplégie flasque", "Vertige rotatoire positionnel")))
C(Carte("marc-astasie-causes", "109-07", "etiologies", "Étiologies de l’astasie-abasie", "multi", 3,
    "Causes d’astasie-abasie ?",
    ["Syndrome frontal, HPN, post-chute, fonctionnelle"],
    ["Frontal", "Vermis"],
    "Étiologies",
    "Causes : atteinte frontale ou sous-corticale (lésions vasculaires diffuses ou leucoaraïose, hydrocéphalie à pression normale, tumeur frontale), atteinte du vermis cérébelleux (ataxie du tronc, alcool), syndrome post-chute du sujet âgé, trouble neurologique fonctionnel (psychogène). Des causes toxiques ou métaboliques aiguës sont à éliminer.",
    CEN, saisie=multiple("+Hydrocéphalie à pression normale", "+Atteinte vasculaire sous-corticale", "Syndrome du canal carpien", "+Trouble neurologique fonctionnel", "Neuropathie du nerf fibulaire isolée", "Sciatique L5")))
C(Carte("marc-dandinante", "109-08", "etiologies", "Démarche dandinante", "single", 2,
    "Étiologie principale d’une démarche dandinante ?",
    ["Myopathie avec atteinte proximale"],
    ["Ceinture", "Fessiers"],
    "Dandinante",
    "La démarche dandinante (« de canard ») traduit une faiblesse des muscles de la ceinture pelvienne (moyens fessiers) : bascule du bassin et inclinaison du tronc à chaque pas. Causes : myopathies (dystrophies musculaires, myopathies inflammatoires, endocriniennes ou cortisoniques), mais aussi luxation congénitale bilatérale de hanche ou ostéomalacie. Signe de Gowers chez l’enfant (se relève en grimpant sur ses jambes).",
    CEN, saisie=unique("+Myopathie proximale", "Syndrome cérébelleux statique", "Neuropathie sensitive", "Maladie de Parkinson", "Hémiplégie")))
C(Carte("marc-post-chute", "109-09", "complications", "Syndrome post-chute", "multi", 1,
    "Syndrome post-chute du sujet âgé : vrais énoncés ?",
    ["Rétropulsion, peur de tomber, urgence gériatrique"],
    ["Déséquilibre postérieur", "Kinésithérapie"],
    "Post-chute",
    "Le syndrome post-chute (désadaptation psychomotrice aiguë) survient après une chute chez le sujet âgé : peur de tomber, rétropulsion en position assise et debout, appui sur les talons, marche à petits pas, sidération des réactions posturales. C’est une urgence gériatrique : sans rééducation précoce (kinésithérapie, verticalisation rapide), risque de grabatisation, de perte d’autonomie et d’institutionnalisation. Rechercher et traiter la cause de la chute.",
    GER, saisie=multiple("Antépulsion", "+Peur de tomber", "+Rééducation précoce", "+Risque de grabatisation", "Repos au lit prolongé recommandé", "Il ne survient qu’après fracture")))
C(Carte("marc-fonctionnel", "109-10", "etiologies", "Trouble fonctionnel de la marche", "truefalse", 3,
    "Trouble neurologique fonctionnel de la marche : vrai ou faux ?",
    ["Diagnostic sur signes positifs"],
    ["Incohérence", "Distraction"],
    "Fonctionnel",
    "Un trouble de la marche somato-fonctionnel (trouble neurologique fonctionnel) se diagnostique sur des signes positifs, et pas seulement par exclusion : incohérence entre le trouble et l’examen, variabilité, amélioration lors de la distraction, démarche « funambule » ou très coûteuse en énergie sans chute, signe de Hoover pour un déficit. Il peut coexister avec une maladie organique et n’est pas une simulation. Prise en charge : explication du diagnostic, rééducation, psychothérapie.",
    CEN, saisie=vrai_faux("V Il s’améliore souvent avec la distraction | Il s’aggrave souvent avec la distraction", "V Il peut coexister avec une maladie organique | Une maladie organique associée exclut le diagnostic", "V Il se diagnostique sur des signes positifs | Il se diagnostique par élimination", "F C’est une simulation volontaire | Ce n’est pas une simulation volontaire", "F Il impose des IRM répétées | Il n’impose pas d’IRM répétées")))
C(Carte("marc-video", "109-11", "signes", "Reconnaître une démarche", "single", 2,
    "Petits pas, demi-tour décomposé, perte du ballant d’un bras : démarche ?",
    ["Parkinsonienne"],
    ["Asymétrie", "Bradykinésie"],
    "Vidéo",
    "Démarche parkinsonienne : marche à petits pas, traînante, perte asymétrique du ballant des bras, tronc fléchi, demi-tour en plusieurs pas, festination, freezing (enrayage cinétique au démarrage, aux portes), tremblement de repos possible. Démarche « à petits pas » de l’atteinte vasculaire sous-corticale ou de l’HPN : polygone élargi, partie haute du corps peu touchée (bras ballants conservés), « marche magnétique ».",
    CEN, saisie=unique("+Parkinsonienne", "Cérébelleuse", "Fauchante", "Dandinante", "Steppage")))
C(Carte("marc-imagerie", "109-12", "imagerie", "Imagerie d’un trouble de la marche", "match", 2,
    "Associez chaque tableau à l’examen d’imagerie indiqué.",
    ["Paraparésie spastique → IRM médullaire"],
    ["Urgence", "Orientation"],
    "Imagerie",
    "L’imagerie est guidée par l’examen clinique : IRM cérébrale (syndrome cérébelleux, frontal, suspicion d’HPN ou de lésions vasculaires), IRM médullaire en urgence devant une paraparésie ou un syndrome médullaire (compression), IRM ou scanner lombaire pour un canal lombaire étroit, radiographies standard pour une cause ostéoarticulaire. Une installation brutale impose une imagerie en urgence (AVC, compression médullaire).",
    CEN, saisie=appariement(("Paraparésie spastique avec niveau sensitif", "IRM médullaire en urgence"), ("Triade marche, cognition, urines", "IRM cérébrale"), ("Claudication neurogène", "IRM lombaire"), ("Boiterie d’esquive de hanche", "Radiographie du bassin"))))
C(Carte("marc-examens", "109-13", "biologie", "Examens hors imagerie", "multi", 2,
    "Examens complémentaires non radiologiques devant un trouble de la marche ?",
    ["ENMG, B12, glycémie, TSH, CPK"],
    ["Neuropathie", "Hydrocéphalie"],
    "Examens",
    "Selon l’orientation : électroneuromyogramme (neuropathie, myopathie, atteinte de la corne antérieure), biologie (vitamine B12 et folates, glycémie et HbA1c, TSH, CPK, calcémie, vitamine D, électrophorèse des protéines, sérologies syphilis et VIH, bilan hépatique et alcool), ponction lombaire évacuatrice (test de soustraction de LCS dans l’HPN), index de pression systolique (claudication artérielle), bilan vestibulaire (vidéonystagmographie), évaluation cognitive.",
    CEN, saisie=multiple("+Électroneuromyogramme", "+Dosage de la vitamine B12", "+Ponction lombaire évacuatrice si HPN", "Dosage de la lipase", "Électroencéphalogramme", "Dosage de la troponine")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "marc-astasie": "edn-109-06-v58",
    "marc-astasie-causes": "edn-109-07-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("marc-w-interro", "109-01", "signes", "Interrogatoire d’un trouble de la marche", "single", 6,
    "Trouble de la marche : élément d’interrogatoire orientant vers une cause médicamenteuse ?",
    ["Introduction récente d’un neuroleptique"],
    ["Iatrogénie", "Syndrome parkinsonien", "Chronologie"],
    "Médicament",
    "Interrogatoire : mode d’installation, ancienneté, chutes, douleur, traitements (neuroleptiques, sédatifs, antihypertenseurs), alcool, signes associés (urinaires, cognitifs, sensitifs), retentissement.",
    CEN, saisie=unique("+Introduction récente d’un neuroleptique", "Vaccination récente", "Prise de paracétamol", "Antécédent d’appendicectomie dans l’enfance")))
C(Carte("marc-w-exam", "109-02", "signes", "Examen d’un trouble de la marche", "single", 6,
    "Signe de Romberg aggravé à la fermeture des yeux : atteinte ?",
    ["Proprioceptive"],
    ["Cordonale postérieure", "Neuropathie", "Vision"],
    "Ataxie",
    "Romberg : instabilité aggravée yeux fermés = ataxie proprioceptive (neuropathie, sclérose combinée) ; non modifiée = ataxie cérébelleuse ; latéralisée retardée = vestibulaire.",
    CEN, saisie=unique("+Proprioceptive", "Cérébelleuse", "Pyramidale", "Extrapyramidale")))
C(Carte("marc-w-etio", "109-04", "signes", "Étiologies des troubles de la marche", "single", 6,
    "Marche fauchante avec bras en flexion : atteinte ?",
    ["Syndrome pyramidal unilatéral"],
    ["Hémiplégie", "Spasticité", "AVC"],
    "Démarche",
    "Démarches : fauchante (pyramidale), talonnante (proprioceptive), ébrieuse (cérébelleuse), à petits pas (parkinsonienne ou vasculaire), dandinante (myopathie), steppage (déficit des releveurs).",
    CEN, saisie=unique("+Syndrome pyramidal unilatéral", "Syndrome cérébelleux", "Myopathie", "Neuropathie périphérique sensitive longueur-dépendante")))
C(Carte("marc-w-boit", "109-05", "signes", "Boiterie", "single", 6,
    "Boiterie avec raccourcissement du pas sur le membre douloureux : type ?",
    ["Boiterie d’esquive"],
    ["Douleur", "Appui bref", "Antalgique"],
    "Mécanisme",
    "Boiterie d’esquive (antalgique : appui raccourci sur le côté douloureux) ; boiterie de Trendelenburg (insuffisance du moyen fessier) ; boiterie par inégalité de longueur ; claudication intermittente.",
    GER, saisie=unique("+Boiterie d’esquive", "Boiterie de Trendelenburg", "Steppage", "Marche en ciseaux spastique")))
C(Carte("marc-w-img", "109-12", "imagerie", "Imagerie des troubles de la marche", "single", 6,
    "Marche à petits pas, troubles cognitifs, incontinence urinaire : imagerie ?",
    ["IRM cérébrale"],
    ["Hydrocéphalie", "Ventricules", "Triade"],
    "Neuro-imagerie",
    "Triade marche-cognition-urines : hydrocéphalie à pression normale ; IRM (ou scanner) cérébrale (dilatation ventriculaire). IRM médullaire si syndrome médullaire ; radiographies si cause ostéoarticulaire.",
    CEN, saisie=unique("+IRM cérébrale", "Radiographie du bassin", "EMG", "Échographie abdominale")))
C(Carte("marc-w-bio", "109-13", "biologie", "Examens non radiologiques", "single", 6,
    "Ataxie proprioceptive avec anémie macrocytaire : dosage ?",
    ["Vitamine B12"],
    ["Sclérose combinée", "Carence", "Macrocytose"],
    "Carence",
    "Examens hors imagerie : B12, folates, glycémie, TSH, CPK, électrolytes, sérologies (syphilis, VIH), ENMG (neuropathie, myopathie), ponction lombaire selon le contexte.",
    CEN, saisie=unique("+Vitamine B12", "Ferritine", "Vitamine D", "Calcémie et phosphorémie")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("marc-f-int1", "109-01", "signes", "Marche : claudication médullaire", "single", 6,
    "Faiblesse des jambes apparaissant à la marche, sans douleur, régressant au repos : origine ?",
    ["Médullaire"],
    ["Périmètre", "Sans douleur"],
    "Orientation",
    "Interrogatoire d’un trouble de la marche : mode d’installation, périmètre de marche, douleur ou non (claudication artérielle douloureuse, médullaire indolore, radiculaire canalaire), chutes et peur de tomber, médicaments, signes associés (sphinctériens : compression médullaire).",
    CEN, saisie=unique("+Médullaire", "Artérielle", "Articulaire", "Veineuse")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("marc-e-park1", "109-04", "signes", "Marche parkinsonienne", "single", 3,
    "Marche à petits pas, perte du ballant des bras, demi-tour décomposé : cause ?",
    ["Syndrome parkinsonien"],
    ["Rigidité", "Lenteur", "Freezing"],
    "Cause",
    "Marche parkinsonienne : petits pas, perte du ballant des bras, demi-tour décomposé, freezing ; marche cérébelleuse : élargissement du polygone, pas d’aggravation à la fermeture des yeux.",
    CEN, saisie=unique("+Syndrome parkinsonien", "Ataxie cérébelleuse", "Ataxie proprioceptive", "Hémiparésie")))
C(Carte("marc-e-cer1", "109-04", "signes", "Ataxie cérébelleuse", "single", 4,
    "Marche ébrieuse, polygone élargi, non aggravée yeux fermés : atteinte ?",
    ["Cérébelleuse"],
    ["Romberg", "Ébrieux", "Dysmétrie"],
    "Atteinte",
    "Ataxie cérébelleuse : marche ébrieuse, élargissement du polygone de sustentation, pas d’aggravation à la fermeture des yeux (Romberg négatif) ; ataxie proprioceptive : aggravée yeux fermés.",
    CEN, saisie=unique("+Cérébelleuse", "Proprioceptive", "Vestibulaire", "Pyramidale")))
C(Carte("marc-e-rom1", "109-02", "signes", "Romberg vestibulaire", "single", 5,
    "Romberg : chute latéralisée et retardée à la fermeture des yeux ?",
    ["Vestibulaire"],
    ["Pieds joints", "Déviation", "Côté"],
    "Atteinte",
    "Romberg (station debout pieds joints, yeux ouverts puis fermés) : instabilité aggravée yeux fermés = proprioceptive ; non modifiée = cérébelleuse ; latéralisée et retardée = vestibulaire.",
    CEN, saisie=unique("+Vestibulaire", "Proprioceptive", "Cérébelleuse", "Psychogène")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("marc-d-pc1", "109-09", "complications", "Syndrome post-chute", "single", 4,
    "Syndrome post-chute : anomalie posturale typique au fauteuil ?",
    ["Rétropulsion"],
    ["Talons", "En arrière"],
    "Assis",
    "Syndrome post-chute : désadaptation psychomotrice aiguë après une chute du sujet âgé : sidération des réactions posturales, rétropulsion en position assise et debout, appui sur les talons, marche à petits pas, peur de tomber. Urgence gériatrique : mobilisation précoce, kinésithérapie, traiter la cause de la chute.",
    GER, saisie=unique("+Rétropulsion", "Antépulsion du tronc", "Inclinaison latérale de la tête", "Flexion des genoux")))
C(Carte("marc-d-pc2", "109-09", "prises-en-charge", "Syndrome post-chute : PEC", "multi", 5,
    "Syndrome post-chute : prise en charge ?",
    ["Mobilisation précoce, kinésithérapie, cause"],
    ["Urgence", "Verticalisation"],
    "Désadaptation",
    "Urgence gériatrique : verticaliser et mobiliser vite, kinésithérapie de rééducation à la marche, traiter la cause de la chute ; l’alitement aggrave la désadaptation.",
    GER, saisie=multiple("+Mobilisation précoce", "+Kinésithérapie de la marche", "+Traiter la cause de la chute", "Repos au lit prolongé", "Contention au fauteuil")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("marc-b-boi1", "109-05", "signes", "Boiterie d’esquive", "single", 4,
    "Boiterie d’esquive : comment l’expliquer ?",
    ["Appui raccourci côté douloureux"],
    ["Douleur", "Durée de pas"],
    "Mécanisme",
    "Boiterie : esquive (appui raccourci sur le côté douloureux), Trendelenburg (insuffisance des moyens fessiers, bascule du bassin), boiterie par inégalité de longueur, fauchage (spasticité), steppage (déficit des releveurs). Une claudication intermittente impose de distinguer l’origine artérielle (douleur du mollet, soulagée à l’arrêt debout) et neurogène (canal lombaire étroit : paresthésies des deux membres, soulagées par la position assise ou penchée en avant).",
    GER, saisie=unique("+Appui raccourci côté douloureux", "Bascule du bassin par insuffisance fessière", "Pied tombant relevé à chaque pas", "Fauchage du membre spastique")))
C(Carte("marc-b-boi2", "109-05", "signes", "Claudication neurogène", "single", 5,
    "Claudication soulagée par la position assise penchée en avant : origine ?",
    ["Canal lombaire étroit"],
    ["Neurogène", "Paresthésies"],
    "Origine",
    "Le canal lombaire étroit donne une claudication neurogène avec paresthésies, soulagée par la flexion du tronc ou la position assise.",
    CEN, saisie=unique("+Canal lombaire étroit", "Artériopathie des membres inférieurs", "Coxarthrose", "Insuffisance veineuse")))
C(Carte("marc-b-boi3", "109-05", "signes", "Trendelenburg", "single", 5,
    "Boiterie avec bascule du bassin du côté opposé à l’appui : cause ?",
    ["Insuffisance des moyens fessiers"],
    ["Abducteurs", "Hanche"],
    "Muscle",
    "Signe de Trendelenburg : insuffisance des moyens fessiers (abducteurs de hanche).",
    GER, saisie=unique("+Insuffisance des moyens fessiers", "Déficit des releveurs du pied", "Spasticité pyramidale", "Ataxie cérébelleuse")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("marc-n-bio1", "109-13", "biologie", "Biologie d’un trouble de la marche", "multiple", 4,
    "Trouble de la marche : examens biologiques utiles ?",
    ["Vitamine B12", "TSH", "Glycémie", "Sérologie syphilis"],
    ["Neuropathie", "Carence"],
    "Biologie",
    "Examens hors imagerie : NFS, vitamine B12, folates, TSH, glycémie, bilan hépatique, sérologies syphilis et VIH selon le contexte, CPK ; ENMG (neuropathie, atteinte de la corne antérieure) ; index de pression systolique (artériopathie) ; test de soustraction de LCS dans l’HPN.",
    GER, saisie=multiple("+Vitamine B12", "+TSH", "+Glycémie", "+Sérologie syphilis", "Lipase", "Troponine")))
C(Carte("marc-n-bio2", "109-13", "biologie", "Test de soustraction", "single", 5,
    "Suspicion d’hydrocéphalie à pression normale : test ?",
    ["Soustraction de LCS"],
    ["Ponction", "Marche"],
    "Test",
    "Le test de soustraction de LCS (ponction lombaire évacuatrice) recherche une amélioration de la marche, prédictive de l’efficacité d’une dérivation.",
    CEN, saisie=unique("+Soustraction de LCS", "EEG de sommeil", "Potentiels évoqués visuels", "Scintigraphie")))
C(Carte("marc-n-img1", "109-12", "imagerie", "Imagerie et marche", "single", 4,
    "Trouble de la marche d’installation brutale : imagerie ?",
    ["En urgence"],
    ["AVC", "Moelle"],
    "Délai",
    "L’imagerie est guidée par l’examen clinique : une installation brutale impose une imagerie en urgence ; IRM cérébrale (HPN, syndrome cérébelleux, lésions vasculaires), IRM médullaire, scanner lombaire pour un canal lombaire étroit, radiographies standard pour une cause ostéoarticulaire.",
    HAS, saisie=unique("+En urgence", "Programmée à 3 mois", "Inutile", "Après kinésithérapie")))
C(Carte("marc-n-img2", "109-12", "imagerie", "Canal lombaire étroit", "single", 5,
    "Claudication neurogène : imagerie ?",
    ["Scanner ou IRM lombaire"],
    ["Rétrécissement", "Racines"],
    "Imagerie",
    "La claudication neurogène fait réaliser un scanner ou une IRM lombaire pour un canal lombaire étroit.",
    GER, saisie=unique("+Scanner ou IRM lombaire", "IRM cérébrale", "Écho-Doppler artériel", "Radiographie thoracique")))

# --- couverture 2026-12 (vague 15) ---

# --- couverture 2026-12 (vague 19) ---
C(Carte("marc-i-dan1", "109-08", "etiologies", "Démarche dandinante : causes", "multiple", 4,
    "Démarche dandinante : causes ?",
    ["Myopathie des ceintures", "Dystrophie de Duchenne", "Luxation congénitale bilatérale de hanche", "Ostéomalacie"],
    ["Ceinture pelvienne", "Moyens fessiers"],
    "Dandinement",
    "La démarche dandinante traduit une faiblesse des muscles de la ceinture pelvienne (moyens fessiers) avec bascule du bassin à chaque pas : myopathies (Duchenne, ceintures), myosites, ostéomalacie, mais aussi luxation congénitale bilatérale de hanche.",
    CEN, saisie=multiple("+Myopathie des ceintures", "+Dystrophie de Duchenne", "+Luxation congénitale bilatérale de hanche", "+Ostéomalacie", "Atteinte cérébelleuse", "Neuropathie des petites fibres")))
C(Carte("marc-i-dan2", "109-08", "signes", "Signe de Gowers", "unique", 4,
    "Enfant qui se relève en grimpant sur ses jambes : nom du signe ?",
    ["Signe de Gowers"],
    ["Duchenne", "Proximal"],
    "Myopathie",
    "Signe de Gowers : l’enfant se relève du sol en prenant appui avec les mains sur ses genoux puis ses cuisses, témoin d’un déficit des muscles proximaux des membres inférieurs (dystrophie de Duchenne).",
    CEN, saisie=unique("+Signe de Gowers", "Signe de Lasègue", "Signe de Romberg", "Signe de Babinski")))
C(Carte("marc-i-dan3", "109-08", "mecanismes", "Dandinement : mécanisme", "unique", 4,
    "Démarche dandinante : muscles déficitaires ?",
    ["Moyens fessiers"],
    ["Bascule", "Bassin"],
    "Ceinture",
    "Le déficit des moyens fessiers (abducteurs de hanche) empêche de stabiliser le bassin en appui unipodal : bascule du bassin du côté opposé à chaque pas (signe de Trendelenburg bilatéral).",
    CEN, saisie=unique("+Moyens fessiers", "Triceps suraux", "Releveurs du pied", "Quadriceps isolés")))
C(Carte("marc-i-ech1", "109-03", "scores", "Timed Up and Go", "order", 4,
    "Timed Up and Go : étapes ?",
    ["Se lever d’une chaise", "Marcher 3 mètres", "Faire demi-tour", "Revenir s’asseoir"],
    ["Chute", "Chronométré"],
    "Test",
    "Timed Up and Go : se lever d’une chaise, marcher 3 mètres, faire demi-tour, revenir s’asseoir ; un temps ≥ 20 s (≥ 13,5 s selon les seuils) signale un risque de chute. Autres tests : appui unipodal, 5 levers de chaise, Tinetti.",
    GER, saisie=ordre("Se lever d’une chaise", "Marcher 3 mètres", "Faire demi-tour", "Revenir s’asseoir")))
C(Carte("marc-i-ech2", "109-03", "scores", "Tests du risque de chute", "multiple", 4,
    "Tests du risque de chute chez le sujet âgé ?",
    ["Timed Up and Go", "Appui unipodal", "Test de Tinetti", "5 levers de chaise"],
    ["Équilibre", "Gériatrie"],
    "Marche",
    "Tests du risque de chute : Timed Up and Go, appui unipodal (< 5 s), test de Tinetti (équilibre et marche), 5 levers de chaise, vitesse de marche. Le MMSE et le Romberg ne sont pas des tests du risque de chute.",
    GER, saisie=multiple("+Timed Up and Go", "+Appui unipodal", "+Test de Tinetti", "+5 levers de chaise", "MMSE", "Test de Schirmer")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("marc-l-vid1", "109-11", "signes", "Marche parkinsonienne", "multiple", 3,
    "Marche parkinsonienne : signes ?",
    ["Perte asymétrique du ballant des bras", "Demi-tour en plusieurs pas", "Enrayage cinétique au démarrage"],
    ["Vidéo", "Extrapyramidal"],
    "Signes",
    "Marche parkinsonienne : petits pas, perte asymétrique du ballant des bras, demi-tour en plusieurs pas, enrayage cinétique au démarrage (freezing), tremblement de repos possible. Démarche « à petits pas » de l’atteinte vasculaire sous-corticale : partie haute du corps peu touchée, polygone élargi.",
    CEN, saisie=multiple("+Perte asymétrique du ballant des bras", "+Demi-tour en plusieurs pas", "+Enrayage cinétique au démarrage", "Marche fauchante", "Polygone de sustentation très élargi")))
C(Carte("marc-l-vid2", "109-11", "signes", "Petits pas vasculaires", "unique", 4,
    "Marche à petits pas vasculaire : différence avec Parkinson ?",
    ["Haut du corps peu touché"],
    ["Vidéo", "Leucoaraïose"],
    "Différence",
    "La démarche « à petits pas » de l’atteinte vasculaire sous-corticale (parkinsonisme vasculaire) touche surtout la moitié inférieure du corps : partie haute peu touchée (ballant et expression conservés), polygone élargi, peu ou pas de tremblement, réponse faible à la lévodopa.",
    GER, saisie=unique("+Haut du corps peu touché", "Tremblement de repos marqué", "Bonne réponse à la lévodopa", "Asymétrie franche")))
C(Carte("marc-l-ast1", "109-07", "etiologies", "Causes d’astasie-abasie", "multiple", 4,
    "Astasie-abasie : étiologies ?",
    ["Lésions vasculaires diffuses", "Atteinte du vermis cérébelleux", "Hydrocéphalie à pression normale"],
    ["Équilibre", "Sujet âgé"],
    "Étiologies",
    "Astasie-abasie : lésions vasculaires diffuses (leucoaraïose), hydrocéphalie à pression normale, atteinte du vermis cérébelleux (ataxie du tronc, alcool), lésions frontales. Des causes toxiques (médicaments) et métaboliques aiguës sont à éliminer.",
    CEN, saisie=multiple("+Lésions vasculaires diffuses", "+Atteinte du vermis cérébelleux", "+Hydrocéphalie à pression normale", "Canal carpien bilatéral", "Neuropathie optique")))
C(Carte("marc-l-fon1", "109-10", "signes", "Trouble de la marche fonctionnel", "truefalse", 3,
    "Marche fonctionnelle : diagnostic et simulation, vrai ou faux ?",
    ["Évaluer"],
    ["Distraction", "Hoover"],
    "Diagnostic",
    "Un trouble de la marche somato-fonctionnel (trouble neurologique fonctionnel) se diagnostique sur des signes positifs, et pas seulement par exclusion : incohérence entre le trouble et l’examen, variabilité, amélioration à la distraction, démarche « funambule » ou très coûteuse en énergie sans chute. Il peut coexister avec une maladie organique et n’est pas une simulation.",
    CEN, saisie=vrai_faux("V Diagnostic sur signes positifs | Diagnostic par exclusion stricte", "V Peut coexister avec une maladie organique | Incompatible avec une maladie organique", "V Différent de la simulation | Équivalent à une simulation")))
C(Carte("marc-l-fon2", "109-10", "signes", "Signes positifs fonctionnels", "multiple", 3,
    "Marche fonctionnelle : signes positifs ?",
    ["Amélioration à la distraction", "Grande dépense d’énergie sans chute", "Variabilité du trouble"],
    ["Neurologie", "Funambule"],
    "Signes",
    "Signes positifs : incohérence entre le trouble et l’examen, variabilité, amélioration lors de la distraction, démarche très coûteuse en énergie sans chute, signe de Hoover pour un déficit.",
    CEN, saisie=multiple("+Amélioration à la distraction", "+Grande dépense d’énergie sans chute", "+Variabilité du trouble", "Babinski bilatéral", "Aréflexie achilléenne")))

# --- couverture 2026-12 (vague 26) ---

# --- couverture 2026-12 (vague 27) ---
C(Carte("marc-s2-exa1", "109-02", "signes", "Examen de la marche", "match", 3,
    "Associer chaque constat d’examen au trouble qu’il oriente.",
    ["Appariement"],
    ["Marche", "Équilibre"],
    "Examen",
    "Examen de la marche : station debout pieds joints yeux ouverts puis fermés (Romberg : aggravation à la fermeture = ataxie proprioceptive ; non modifiée = ataxie cérébelleuse), polygone de sustentation élargi, ballant des bras, marche sur les talons et sur la pointe des pieds, station unipodale, demi-tour.",
    CEN, saisie=appariement(("Aggravation yeux fermés", "Ataxie proprioceptive"), ("Élargissement non aggravé yeux fermés", "Ataxie cérébelleuse"), ("Ballant des bras diminué", "Syndrome parkinsonien"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("marc-u2-cla1", "109-05", "signes", "Claudication : artérielle ou neurogène", "match", 3,
    "Associer chaque caractéristique au type de claudication.",
    ["Appariement"],
    ["Marche", "Distance"],
    "Origine",
    "Une claudication intermittente impose de distinguer l’origine artérielle (douleur du mollet à périmètre fixe, cédant à l’arrêt debout, pouls abolis, IPS bas) de la claudication neurogène du canal lombaire étroit (paresthésies des deux membres, soulagées par la position assise ou la flexion du tronc, pouls présents). Boiterie aussi par inégalité de longueur ou atteinte de hanche.",
    CEN, saisie=appariement(("Cède à l’arrêt debout", "Artérielle"), ("Soulagée par l’antéflexion", "Canal lombaire étroit"), ("Boiterie d’esquive", "Douleur articulaire"))))
C(Carte("marc-u2-ex1", "109-13", "biologie", "Examens hors imagerie des troubles de la marche", "match", 3,
    "Associer chaque examen hors imagerie à son indication.",
    ["Appariement"],
    ["Équilibre", "Démarche"],
    "Examens",
    "Examens hors imagerie : index de pression systolique (artériopathie), ENMG (neuropathie, atteinte de la corne antérieure), ponction lombaire soustractive (test) qui recherche une amélioration de la marche, prédictive de l’efficacité d’une dérivation dans l’hydrocéphalie à pression normale ; biologie : B12, glycémie ou HbA1c, TSH, bilan hépatique.",
    CEN, saisie=appariement(("Index de pression systolique", "Artériopathie"), ("ENMG", "Neuropathie périphérique"), ("Ponction lombaire soustractive", "Hydrocéphalie à pression normale"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("marc-w2-ast1", "109-06", "signes", "Astasie-abasie", "unique", 3,
    "Incapacité à se tenir debout et marcher, examen couché normal : diagnostic ?",
    ["Astasie-abasie"],
    ["Marche", "Posture"],
    "Couché normal",
    "Astasie-abasie : impossibilité de se tenir debout (astasie) et de marcher (abasie), alors que l’examen en position couchée ne retrouve aucun déficit moteur, sensitif ou cérébelleux suffisant pour l’expliquer. Elle traduit un trouble de l’organisation posturale (atteinte frontale, sous-corticale, hydrocéphalie) ou est fonctionnelle.",
    CEN, saisie=unique("+Astasie-abasie", "Syndrome cérébelleux statique", "Paraplégie flasque aiguë", "Polyneuropathie sensitive ataxiante")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("marc-x2-cli1", "109-04", "signes", "Sémiologie des troubles de la marche", "match", 2,
    "Associer chaque signe à la marche évoquée.",
    ["Appariement"],
    ["Marche", "Équilibre"],
    "Sémiologie",
    "Marche parkinsonienne : perte du ballant des bras, demi-tour décomposé, petits pas. Ataxie proprioceptive : Romberg positif. Ataxie cérébelleuse : élargissement du polygone, pas d’aggravation à la fermeture des yeux (Romberg négatif). Steppage : lésion du nerf fibulaire.",
    CEN, saisie=appariement(("Perte du ballant des bras", "Syndrome parkinsonien"), ("Romberg positif", "Ataxie proprioceptive"), ("Pas d’aggravation yeux fermés", "Ataxie cérébelleuse"), ("Steppage", "Nerf fibulaire"))))
C(Carte("marc-x2-ppc1", "109-09", "complications", "Syndrome post-chute", "multiple", 2,
    "Syndrome post-chute : signes ?",
    ["Rétropulsion", "Appui sur les talons", "Peur de tomber"],
    ["Gériatrie", "Chute"],
    "Désadaptation",
    "Syndrome post-chute : désadaptation psychomotrice aiguë après une chute du sujet âgé : rétropulsion en position assise et debout, appui sur les talons, sidération des réactions posturales, peur de tomber. Urgence gériatrique : verticalisation et rééducation précoces, l’alitement aggrave la désadaptation.",
    GER, saisie=multiple("+Rétropulsion", "+Appui sur les talons", "+Peur de tomber", "Antépulsion avec marche rapide", "Hyperréflexie")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("marc-a3-int1", "109-01", "signes", "Trouble de la marche : interrogatoire", "multiple", 2,
    "Trouble de la marche : éléments à préciser à l’interrogatoire ?",
    ["Périmètre de marche", "Peur de tomber", "Médicaments"],
    ["Démarche", "Chute"],
    "Interrogatoire",
    "Interrogatoire : mode d’installation, ancienneté, périmètre de marche, douleur (claudication artérielle douloureuse, radiculaire canalaire), médicaments, chutes et peur de tomber, signes associés, retentissement sur l’autonomie.",
    CEN, saisie=multiple("+Périmètre de marche", "+Peur de tomber", "+Médicaments", "Groupe sanguin", "Pointure des chaussures")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("marc-c3-ex1", "109-02", "signes", "Marche : épreuves de l’examen", "multiple", 2,
    "Examen d’un trouble de la marche : épreuves à réaliser ?",
    ["Lever de chaise", "Station unipodale", "Marche sur la pointe des pieds"],
    ["Marche", "Équilibre"],
    "Épreuves",
    "Examen d’un trouble de la marche : observer la marche (polygone de sustentation élargi), la station debout pieds joints yeux ouverts puis fermés (Romberg : proprioceptif si aggravé à l’occlusion, vestibulaire si latéralisé et retardé), la station unipodale, la marche sur la pointe des pieds et les talons, le lever de chaise (test moteur), examen neurologique complet (sensibilité profonde, cervelet).",
    CEN, saisie=multiple("+Lever de chaise", "+Station unipodale", "+Marche sur la pointe des pieds", "Test de Schirmer", "Fond d’œil")))
C(Carte("marc-c3-ast1", "109-06", "mecanismes", "Astasie-abasie : mécanisme", "multiple", 3,
    "Astasie-abasie : lésions en cause ?",
    ["Atteinte frontale", "Atteinte sous-corticale", "Hydrocéphalie à pression normale"],
    ["Marche", "Posture"],
    "Lésions",
    "Astasie-abasie : incapacité de se tenir debout et de marcher alors que l’examen en position couchée ne retrouve aucun déficit moteur, sensitif ou cérébelleux suffisant pour l’expliquer ; elle traduit un trouble de l’organisation posturale : atteinte frontale, sous-corticale (lacunes, hydrocéphalie), parfois psychogène.",
    CEN, saisie=multiple("+Atteinte frontale", "+Atteinte sous-corticale", "+Hydrocéphalie à pression normale", "Neuropathie périphérique isolée", "Myasthénie")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("marc-d3-hpn1", "109-12", "imagerie", "Hydrocéphalie à pression normale : imagerie", "unique", 2,
    "Marche à petits pas, troubles cognitifs, incontinence : signe d’imagerie attendu ?",
    ["Dilatation ventriculaire"],
    ["Marche", "Cerveau"],
    "Signe",
    "L’imagerie est guidée par l’examen clinique : IRM cérébrale (hydrocéphalie à pression normale : dilatation ventriculaire sans atrophie corticale proportionnelle ; syndrome cérébelleux ; état lacunaire, de lésions vasculaires), IRM médullaire si paraparésie, scanner ou IRM lombaire si claudication neurogène, radiographies standard pour une cause ostéoarticulaire.",
    CEN, saisie=unique("+Dilatation ventriculaire", "Atrophie cérébelleuse isolée", "Hypersignal du splénium", "Calcifications des noyaux gris")))
C(Carte("marc-d3-claud1", "109-05", "signes", "Claudication neurogène", "multiple", 2,
    "Claudication neurogène : caractéristiques ?",
    ["Paresthésies des membres inférieurs", "Soulagée par la flexion du tronc", "Soulagée assis"],
    ["Marche", "Canal lombaire"],
    "Caractéristiques",
    "Une claudication intermittente impose de distinguer l’origine artérielle (crampe du mollet, calmée à l’arrêt debout, pouls abolis) de l’origine neurogène (canal lombaire étroit : paresthésies des deux membres, douleurs radiculaires, soulagées par la position assise ou la flexion du tronc, aggravées par l’extension) ; l’examen de la hanche ; boiterie par inégalité de longueur.",
    CEN, saisie=multiple("+Paresthésies des membres inférieurs", "+Soulagée par la flexion du tronc", "+Soulagée assis", "Calmée à l’arrêt en restant debout", "Douleur du mollet à l’effort cédant à l’arrêt debout")))
C(Carte("marc-d3-tap1", "109-13", "biologie", "HPN : test de soustraction", "unique", 2,
    "Hydrocéphalie à pression normale : principe du test de soustraction ?",
    ["Soustraction de LCS puis réévaluation de la marche"],
    ["LCS", "Hydrocéphalie"],
    "Principe",
    "Examens hors imagerie devant un trouble de la marche : vitamine B12, TSH, bilan hépatique, glycémie, électroneuromyogramme (neuropathie, atteinte de la corne antérieure), bilan vestibulaire, évaluation cognitive ; hydrocéphalie à pression normale : ponction lombaire soustractive (40-50 mL) qui recherche une amélioration de la marche.",
    CEN, saisie=unique("+Soustraction de LCS puis réévaluation de la marche", "Injection de gadolinium intrathécale", "Mesure isolée de la pression d’ouverture", "Dosage des protéines et du glucose du LCS avec culture bactériologique")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("marc-e3-dand1", "109-08", "signes", "Démarche dandinante", "multiple", 2,
    "Démarche dandinante : signes associés évocateurs d’une myopathie ?",
    ["Signe de Gowers", "Difficulté à monter les escaliers", "Pseudo-hypertrophie des mollets"],
    ["Marche", "Muscle"],
    "Signes",
    "Démarche dandinante : bascule du bassin à chaque pas par déficit des moyens fessiers (myopathie des ceintures, dystrophie musculaire de Duchenne, myosite, ostéomalacie, luxation bilatérale des hanches) ; signes associés : signe de Gowers (se relève en grimpant sur ses jambes), difficulté à monter les escaliers, amyotrophie proximale, hypertrophie des mollets (Duchenne), CPK élevées.",
    CEN, saisie=multiple("+Signe de Gowers", "+Difficulté à monter les escaliers", "+Pseudo-hypertrophie des mollets", "Steppage", "Syndrome pyramidal")))
C(Carte("marc-e3-vid1", "109-11", "signes", "Troubles de la marche : reconnaissance", "match", 2,
    "Aspect de la marche et diagnostic : appariez.",
    ["Appariement"],
    ["Marche", "Neurologie"],
    "Marches",
    "Troubles de la marche : parkinsonienne (petits pas, demi-tour décomposé, perte du ballant d’un bras, festination), à petits pas vasculaire (élargissement du polygone, haut du corps peu touché), ataxique cérébelleuse (élargissement, festonnement, non aggravée à la fermeture des yeux), proprioceptive (talonnante, aggravée yeux fermés), steppage (paralysie des releveurs), fauchage (hémiplégie spastique).",
    CEN, saisie=appariement(("Fauchage", "Hémiplégie spastique"), ("Steppage", "Paralysie des releveurs du pied"), ("Talonnante aggravée yeux fermés", "Ataxie proprioceptive"), ("Festination", "Maladie de Parkinson"))))

# --- couverture 2026-12 (vague 40) ---
C(Carte("marc-h3-int1", "109-01", "signes", "Trouble de la marche : interrogatoire", "multiple", 2,
    "Trouble de la marche : éléments d’interrogatoire ?",
    ["Mode d’installation", "Retentissement sur l’autonomie", "Claudication douloureuse"],
    ["Marche", "Interrogatoire"],
    "Interrogatoire",
    "Interrogatoire devant un trouble de la marche : mode d’installation (brutal, progressif), ancienneté, douleur (claudication artérielle douloureuse, claudication radiculaire canalaire), chutes, retentissement sur l’autonomie, médicaments ; évoquer compression médullaire, cause vasculaire ou neurodégénérative.",
    CEN, saisie=multiple("+Mode d’installation", "+Retentissement sur l’autonomie", "+Claudication douloureuse", "Groupe sanguin", "Couleur des yeux")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("marc-i3-ast1", "109-06", "signes", "Astasie-abasie", "truefalse", 3,
    "Astasie-abasie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Marche", "Équilibre"],
    "Définition",
    "Astasie-abasie : incapacité de se tenir debout et de marcher alors que l’examen en position couchée ne retrouve aucun déficit moteur, sensitif ou cérébelleux suffisant pour l’expliquer ; elle traduit un trouble de l’organisation posturale et de l’initiation de la marche (atteinte frontale, sujet âgé) ou est fonctionnelle.",
    CEN, saisie=vrai_faux("V Examen couché sans déficit suffisant | Déficit moteur couché évident", "V Évoque une atteinte frontale | Évoque une atteinte médullaire", "F D’origine psychogène dans la majorité des cas | Frontale ou fonctionnelle")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("marc-j3-boit1", "109-05", "signes", "Boiterie : orientation", "match", 3,
    "Associer chaque boiterie à son mécanisme",
    ["Appariement"],
    ["Marche", "Jambe"],
    "Démarche",
    "Boiterie d’esquive : appui raccourci sur le côté douloureux ; boiterie par inégalité de longueur : bascule du bassin ; claudication artérielle cédant en quelques minutes à l’arrêt même debout ; claudication neurogène soulagée par la position assise ou l’antéflexion ; examen de la hanche et du rachis systématique.",
    CEN, saisie=appariement(("Appui raccourci sur le côté douloureux", "Boiterie d’esquive"), ("Bascule du bassin", "Inégalité de longueur"), ("Cède à l’arrêt même debout", "Claudication artérielle"), ("Soulagée seulement en position assise", "Claudication neurogène"))))
C(Carte("marc-j3-img1", "109-12", "imagerie", "Trouble de la marche : imagerie", "truefalse", 2,
    "Imagerie d’un trouble de la marche : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Marche", "Cerveau"],
    "Imagerie",
    "L’imagerie est guidée par l’examen clinique : IRM cérébrale (lésions vasculaires, syndrome cérébelleux, hydrocéphalie à pression normale : dilatation ventriculaire sans atrophie corticale proportionnelle), IRM médullaire en urgence devant une paraparésie, radiographies standard pour une cause ostéoarticulaire ; une installation brutale impose une imagerie en urgence.",
    CEN, saisie=vrai_faux("V IRM médullaire urgente devant une paraparésie | IRM médullaire différée devant une paraparésie", "V Hydrocéphalie : ventricules dilatés sans atrophie proportionnelle | Hydrocéphalie : atrophie corticale prédominante", "F Imagerie identique quel que soit l’examen clinique | Imagerie guidée par l’examen clinique")))
C(Carte("marc-j3-bio1", "109-13", "biologie", "Trouble de la marche : examens hors imagerie", "match", 3,
    "Associer chaque examen à ce qu’il explore",
    ["Appariement"],
    ["Marche", "Équilibre"],
    "Examens",
    "Examens hors imagerie : ENMG (neuropathie, atteinte de la corne antérieure), ponction lombaire soustractive (recherche une amélioration de la marche, prédictive de l’efficacité d’une dérivation dans l’hydrocéphalie à pression normale), index de pression systolique (artériopathie), bilan vestibulaire, bilan hépatique, B12, évaluation cognitive.",
    CEN, saisie=appariement(("ENMG", "Atteinte de la corne antérieure"), ("Ponction lombaire soustractive", "Hydrocéphalie à pression normale"), ("Index de pression systolique", "Artériopathie"), ("Vidéonystagmographie", "Atteinte vestibulaire"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("marc-n3-int1", "109-01", "signes", "Trouble de la marche : interrogatoire", "multiple", 2,
    "Trouble de la marche : éléments d’interrogatoire utiles ?",
    ["Mode d’installation", "Périmètre de marche", "Troubles sphinctériens", "Médicaments psychotropes"],
    ["Marche", "Anamnèse"],
    "Interrogatoire",
    "Interrogatoire : ancienneté et mode d’installation (brutal : cause vasculaire ; progressif : tumoral, neurodégénératif), périmètre de marche, douleur (claudication artérielle douloureuse ou radiculaire canalaire ; claudication médullaire indolore : évoquer compression médullaire), chutes, troubles sphinctériens, médicaments (neuroleptiques, sédatifs), alcool, antécédents.",
    CEN, saisie=multiple("+Mode d’installation", "+Périmètre de marche", "+Troubles sphinctériens", "+Médicaments psychotropes", "Groupe sanguin", "Couleur des cheveux")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-109-01", "109-03", "signes", "Équilibre et marche", "unique", 7,
    "Timed Up and Go : quel temps traduit un net risque de chute ?",
    ["≥ 20 s"],
    ["Lever, 3 mètres, demi-tour, s’asseoir", "Normal : < 10-14"],
    "Seuil",
    "Appui unipodal : < 5 s.",
    ("Collège national des enseignants de gériatrie · Référentiel, troubles de la marche et chutes", "https://www.sfgg.org"), saisie=unique("+≥ 20 s", "≥ 5 s", "≥ 90 s", "≥ 2 s")))
C(Carte("v70-109-02", "109-04", "signes", "Trouble de la marche", "unique", 7,
    "Marche dandinante : quel territoire est faible ?",
    ["Muscles des ceintures"],
    ["Bascule du bassin", "Myopathie"],
    "Sémiologie",
    "Signe de Gowers.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Muscles des ceintures", "Muscles distaux", "Mollets seuls", "Péroniers")))
C(Carte("v70-109-03", "109-04", "signes", "Trouble de la marche", "unique", 7,
    "Marche en ciseaux : quelle atteinte ?",
    ["Paraparésie spastique"],
    ["Adducteurs raides", "Babinski bilatéral"],
    "Sémiologie",
    "Moelle ou diplégie cérébrale.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Paraparésie spastique", "Steppage", "Neuropathie sensitive", "Parkinson")))
C(Carte("v70-109-04", "109-06", "imagerie", "Trouble de la marche", "unique", 7,
    "Marche impossible malgré un examen couché normal : quelle zone cérébrale est en cause ?",
    ["Frontale"],
    ["Réflexe de préhension", "Hydrocéphalie"],
    "Exploration",
    "Apraxie de la marche.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Frontale", "Occipitale", "Pariétale droite", "Pinéale")))
C(Carte("v70-109-05", "109-08", "mecanismes", "Troubles de la marche", "unique", 7,
    "Bassin qui bascule du côté levé : quel signe ?",
    ["Trendelenburg"],
    ["Moyen fessier faible", "Appui unipodal"],
    "Mécanisme",
    "Boiterie d’épaule si compensée.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Trendelenburg", "Romberg", "Galeazzi", "Thomas")))
C(Carte("v70-109-06", "109-09", "medicaments", "Trouble de la marche", "unique", 7,
    "Syndrome post-chute : quel professionnel intervient en urgence ?",
    ["Kinésithérapeute"],
    ["Dans les tout premiers jours", "Relevé du sol"],
    "Acteur",
    "Urgence gériatrique.",
    ("Collège national des enseignants de gériatrie · Référentiel, troubles de la marche et chutes", "https://www.sfgg.org"), saisie=unique("+Kinésithérapeute", "Orthoptiste", "Psychologue du travail", "Orthophoniste")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-109-07", "109-11", "signes", "Troubles de la marche", "unique", 7,
    "Marche en grands pas irréguliers, pieds écartés, danse des tendons : quelle ataxie ?",
    ["Cérébelleuse"],
    ["Pas de Romberg", "Alcool"],
    "Sémiologie",
    "Talonnante : proprioceptive.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Cérébelleuse", "Vestibulaire", "Proprioceptive", "Frontale")))
C(Carte("v71-109-01", "109-06", "signes", "Pas de départ", "unique", 6,
    "Quelle région du cerveau commande le démarrage de la marche ?",
    ["Lobes frontaux"],
    ["Apraxie de la marche", "Hydrocéphalie"],
    "Région",
    "Couché, le patient pédale normalement.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Lobes frontaux", "Lobe occipital", "Bulbe olfactif", "Hippocampe")))
C(Carte("v71-109-02", "109-06", "signes", "Frontal et marche", "unique", 7,
    "Quel trouble extrême de la marche donne une atteinte bifrontale ?",
    ["Astasie-abasie"],
    ["Force normale au lit", "Rétropulsion"],
    "Trouble",
    "Hydrocéphalie et lacunes multiples en sont des causes.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Astasie-abasie", "Steppage", "Démarche en canard", "Fauchage")))
C(Carte("v71-109-03", "109-04", "signes", "Une jambe qui dessine un arc", "unique", 1,
    "Pas en arc de cercle, pied qui racle, réflexes vifs d’un côté : quelle atteinte ?",
    ["Syndrome pyramidal unilatéral"],
    ["Signe de Babinski", "AVC ancien"],
    "Syndrome",
    "Le signe de Babinski est présent du même côté.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Syndrome pyramidal unilatéral", "Syndrome cérébelleux", "Neuropathie périphérique", "Myopathie")))
C(Carte("v71-109-04", "109-04", "signes", "Les pieds collés au sol", "unique", 1,
    "Piétinement au départ, buste penché, bras immobiles : quel syndrome ?",
    ["Syndrome parkinsonien"],
    ["Akinésie", "Rigidité"],
    "Syndrome",
    "L’akinésie et la rigidité dominent l’examen.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Syndrome parkinsonien", "Syndrome pyramidal", "Syndrome vestibulaire", "Syndrome cérébelleux")))
C(Carte("v71-109-05", "109-04", "signes", "Comme sur un bateau", "unique", 1,
    "Écart des pieds, embardées, talon-genou imprécis : quelle atteinte ?",
    ["Cérébelleuse"],
    ["Hypermétrie", "Romberg négatif"],
    "Atteinte",
    "L’épreuve de Romberg est négative.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Cérébelleuse", "Pyramidale", "Vestibulaire", "Extrapyramidale")))
C(Carte("v71-109-06", "109-04", "signes", "Le bassin qui bascule", "unique", 2,
    "Démarche de canard et signe de Gowers : quels muscles sont faibles ?",
    ["Muscles des ceintures"],
    ["Myopathie", "Lever de chaise difficile"],
    "Territoire",
    "Se lever d’une chaise devient difficile.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Muscles des ceintures", "Muscles des mains", "Muscles des mollets", "Muscles oculomoteurs")))
C(Carte("v71-109-07", "109-04", "signes", "Deux genoux qui se frottent", "unique", 2,
    "Adducteurs raides, genoux qui se croisent à chaque pas : quelle atteinte ?",
    ["Paraparésie spastique"],
    ["Moelle ou deux hémisphères", "Babinski bilatéral"],
    "Atteinte",
    "Une cause médullaire est à chercher.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Paraparésie spastique", "Hémiplégie flasque", "Polyneuropathie", "Ataxie frontale")))
C(Carte("v71-109-08", "109-11", "signes", "Ivre sans avoir bu", "unique", 1,
    "Marche pseudo-ébrieuse : quelle ataxie ?",
    ["Cérébelleuse"],
    ["Dysmétrie, hypermétrie", "Romberg négatif"],
    "Ataxie",
    "Le Romberg n’est pas aggravé par la fermeture des yeux.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Cérébelleuse", "Proprioceptive", "Vestibulaire", "Frontale")))
C(Carte("v71-109-09", "109-11", "signes", "Il tourne en bloc", "unique", 1,
    "Marche lente, pieds collés, un bras immobile : comment la qualifier ?",
    ["Parkinsonienne"],
    ["Asymétrie", "Festination"],
    "Démarche",
    "L’accélération involontaire s’appelle la festination.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Parkinsonienne", "Cérébelleuse", "Steppante", "Spastique")))
C(Carte("v71-109-10", "109-11", "signes", "Le bas atteint, le haut libre", "unique", 3,
    "Lacunes multiples et marche traînante : que montrent bras et visage, face au Parkinson ?",
    ["Haut du corps peu touché"],
    ["Élargissement de l’appui", "Lévodopa peu efficace"],
    "Particularité",
    "La lévodopa y est peu efficace.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Haut du corps peu touché", "Tremblement des deux mains", "Visage figé précoce", "Écriture très petite")))
C(Carte("v71-109-11", "109-09", "prises-en-charge", "Dès le lendemain de la chute", "unique", 1,
    "Rétropulsion et peur de tomber : qui remet le patient debout le jour même ?",
    ["Kinésithérapeute"],
    ["Premier lever accompagné", "Rééducation de l’équilibre"],
    "Professionnel",
    "Chaque jour alité fait perdre du muscle.",
    ("Collège national des enseignants de gériatrie · Référentiel, troubles de la marche et chutes", "https://www.sfgg.org"), saisie=unique("+Kinésithérapeute", "Ergothérapeute", "Orthoptiste", "Diététicien")))
C(Carte("v71-109-12", "109-12", "imagerie", "Une tête à regarder en trois dimensions", "unique", 2,
    "Ventricules et substance blanche à voir, avant ponction soustractive : quel examen ?",
    ["IRM cérébrale"],
    ["Ventricules et substance blanche", "Avant ponction soustractive"],
    "Examen",
    "Elle montre les ventricules et les lésions vasculaires.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+IRM cérébrale", "Radiographie du crâne", "Doppler transcrânien", "Scintigraphie osseuse")))
C(Carte("v71-109-13", "109-12", "imagerie", "Il marchait ce matin", "unique", 1,
    "Ataxie ou déficit d’un membre inférieur apparu en une heure : quand faire l’imagerie ?",
    ["En urgence"],
    ["AVC ou compression médullaire", "Appel au 15"],
    "Délai",
    "Un AVC ou une compression médullaire est possible.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+En urgence", "Dans le mois", "Après un bilan ambulatoire", "Seulement si aggravation")))
C(Carte("v71-109-14", "109-12", "imagerie", "Il se penche sur le chariot", "unique", 2,
    "Douleur des deux jambes à la marche, calmée penché en avant : quel examen confirme ?",
    ["Scanner ou IRM lombaire"],
    ["Canal rétréci", "Pouls conservés"],
    "Examen",
    "Les pouls présents éloignent l’artérite.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Scanner ou IRM lombaire", "Écho-Doppler artériel", "Électrocardiogramme d’effort", "Scintigraphie de perfusion")))
C(Carte("v71-109-15", "109-12", "imagerie", "De grandes poches au centre", "unique", 2,
    "Indice d’Evans supérieur à 0,3 : quelle anomalie mesure-t-il ?",
    ["Dilatation ventriculaire"],
    ["Sans obstacle visible", "Sillons peu élargis au vertex"],
    "Anomalie",
    "Elle est disproportionnée par rapport aux sillons.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Dilatation ventriculaire", "Atrophie du cervelet", "Hématome sous-dural", "Démyélinisation")))
C(Carte("v71-109-16", "109-08", "etiologies", "Se relever avec les mains", "unique", 2,
    "Hanches qui balancent, se relève en s’aidant des mains : quelle maladie chercher ?",
    ["Myopathie proximale"],
    ["Signe du tabouret", "CPK"],
    "Cause",
    "Corticoïdes, dysthyroïdie et ostéomalacie peuvent la provoquer.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Myopathie proximale", "Neuropathie distale", "Syndrome cérébelleux", "Artériopathie des membres")))
C(Carte("v71-109-17", "109-08", "mecanismes", "Les muscles de la hanche", "unique", 2,
    "Marche en canard : quels muscles ne stabilisent plus la hanche ?",
    ["Moyens fessiers"],
    ["Abducteurs", "Nerf glutéal supérieur"],
    "Muscles",
    "Une prothèse mal équilibrée donne la même boiterie.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Moyens fessiers", "Quadriceps", "Ischiojambiers", "Triceps suraux")))
C(Carte("v71-109-18", "109-08", "signes", "Debout sur une jambe", "unique", 1,
    "Appui sur un pied, la fesse opposée tombe : quel signe porte ce nom propre ?",
    ["Trendelenburg"],
    ["Station unipodale", "Hanche déficitaire"],
    "Signe",
    "Il se cherche pendant trente secondes.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Trendelenburg", "Lasègue", "Gowers", "Thomas")))
C(Carte("v71-109-19", "109-01", "etiologies", "Un médicament derrière les petits pas", "unique", 1,
    "Petits pas apparus en un mois : quel fait de l’ordonnance chercher ?",
    ["Introduction récente d’un neuroleptique"],
    ["Syndrome parkinsonien", "Régression en quelques mois"],
    "Élément",
    "Métoclopramide et antinauséeux cachent le même risque.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Introduction récente d’un neuroleptique", "Arrêt ancien d’une statine", "Prise de vitamine D", "Vaccin de l’hiver dernier")))
C(Carte("v71-109-20", "109-01", "signes", "Les jambes lâchent, sans douleur", "unique", 2,
    "Jambes qui faiblissent après 300 mètres, puis repartent au repos : quelle origine ?",
    ["Médullaire"],
    ["Sans douleur", "Réflexes vifs"],
    "Origine",
    "Une IRM de la moelle est alors demandée.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Médullaire", "Artérielle", "Radiculaire", "Veineuse")))
C(Carte("v71-109-21", "109-02", "signes", "Perdu dans le noir", "unique", 1,
    "Il tombe dès qu’il ferme les paupières, sans côté préféré : quelle atteinte ?",
    ["Proprioceptive"],
    ["Cordons postérieurs", "Talons qui frappent"],
    "Atteinte",
    "Une carence en B12 en est une cause curable.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Proprioceptive", "Cérébelleuse", "Pyramidale", "Extrapyramidale")))
C(Carte("v71-109-22", "109-02", "signes", "Toujours du même côté", "unique", 2,
    "Debout, paupières closes, il dévie lentement vers la droite : quelle atteinte ?",
    ["Vestibulaire"],
    ["Déviation des index", "Nystagmus"],
    "Atteinte",
    "La chute se fait du côté du labyrinthe malade.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Vestibulaire", "Proprioceptive", "Pyramidale", "Frontale")))
C(Carte("v71-109-23", "109-05", "mecanismes", "La hanche sans hauban", "unique", 2,
    "À chaque appui, le bassin tombe de l’autre côté : quel déficit en est responsable ?",
    ["Insuffisance des moyens fessiers"],
    ["Boiterie de Trendelenburg", "Compensation du tronc"],
    "Cause",
    "Une canne du côté sain diminue la boiterie.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Insuffisance des moyens fessiers", "Raccourcissement du tendon d’Achille", "Raideur du genou", "Rétraction des ischiojambiers")))
C(Carte("v71-109-24", "109-06", "etiologies", "Une cause que l’on peut drainer", "unique", 2,
    "Astasie-abasie : quelle lésion curable en cause ?",
    ["Une hydrocéphalie à pression normale"],
    ["Ponction soustractive", "Troubles urinaires"],
    "Cause",
    "Une dérivation peut améliorer la marche.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Une hydrocéphalie à pression normale", "Une atrophie du cervelet", "Une leucoaraïose", "Un infarctus frontal")))
C(Carte("v71-109-25", "109-06", "signes", "Au lit, tout va bien", "unique", 2,
    "Astasie-abasie : que montre l’examen au lit ?",
    ["Aucun déficit suffisant"],
    ["Force conservée", "Debout impossible"],
    "Résultat",
    "Le trouble apparaît dès la station debout.",
    ("Collège des enseignants de neurologie · Référentiel, item 109 Troubles de la marche et de l’équilibre", "https://www.cen-neurologie.fr"), saisie=unique("+Aucun déficit suffisant", "Une paraplégie", "Une hémianesthésie", "Une surdité")))
