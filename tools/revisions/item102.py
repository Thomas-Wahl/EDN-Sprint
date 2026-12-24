"""Item 102 · Diplopie."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

COUF = ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr")
CEN = ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr")

LOT = Lot(items=[102], theme={102: "ophtalmo"}, icone={102: "eye"}, etiquette={102: "Diplopie"})
C = LOT.cartes.append

C(Carte("dipl-innerv", "102-01", "mecanismes", "Innervation oculomotrice", "match", 1,
    "Associe chaque nerf crânien aux muscles qu’il innerve.",
    ["III : droits médial, supérieur, inférieur, oblique inférieur ; IV : oblique supérieur ; VI : droit latéral"],
    ["LR6 SO4", "Releveur de la paupière"],
    "Nerf",
    "Moyen mnémotechnique LR6 SO4, le reste au III. Le III innerve les droits médial, supérieur et inférieur, l’oblique inférieur, le releveur de la paupière supérieure et, par son contingent parasympathique, le sphincter de l’iris (myosis) et le muscle ciliaire (accommodation). Le IV innerve l’oblique supérieur ; le VI, le droit latéral.",
    COUF, saisie=appariement(("Nerf oculomoteur (III)", "Droit médial et releveur de la paupière"), ("Nerf trochléaire (IV)", "Oblique supérieur"), ("Nerf abducens (VI)", "Droit latéral"))))
C(Carte("dipl-noyaux", "102-01", "mecanismes", "Noyaux oculomoteurs", "match", 2,
    "Associe chaque structure à sa localisation dans le tronc cérébral.",
    ["III et IV : mésencéphale ; VI : pont ; FLM : relie VI et III controlatéral"],
    ["Tronc cérébral", "Croisement du IV"],
    "Niveau",
    "Noyaux du III et du IV dans le mésencéphale ; le IV est le seul nerf crânien à émerger à la face dorsale du tronc, après croisement. Noyau du VI dans le pont. Le faisceau longitudinal médial relie le noyau du VI au sous-noyau du droit médial du III controlatéral et coordonne les mouvements horizontaux conjugués.",
    CEN, saisie=appariement(("Noyau du III", "Mésencéphale"), ("Noyau du VI", "Pont"), ("Faisceau longitudinal médial", "Relie le VI au III controlatéral"))))
C(Carte("dipl-oin", "102-01", "signes", "Ophtalmoplégie internucléaire", "multi", 2,
    "Signes d’une ophtalmoplégie internucléaire gauche ?",
    ["Défaut d’adduction gauche, nystagmus de l’œil droit en abduction"],
    ["Faisceau longitudinal médial", "Sclérose en plaques"],
    "FLM",
    "L’atteinte du faisceau longitudinal médial gauche donne, dans le regard vers la droite, un défaut d’adduction de l’œil gauche et un nystagmus de l’œil droit en abduction, avec convergence conservée. Causes : sclérose en plaques chez le sujet jeune (souvent bilatérale), AVC du tronc chez le sujet âgé.",
    CEN, saisie=multiple("+Défaut d’adduction de l’œil gauche", "+Nystagmus de l’œil droit en abduction", "+Convergence conservée", "Mydriase gauche", "Ptosis gauche", "Défaut d’abduction de l’œil droit")))
C(Carte("dipl-mono-bino", "102-02", "signes", "Diplopie mono ou binoculaire", "sort", 1,
    "Diplopie monoculaire ou binoculaire ?",
    ["Binoculaire : disparaît à l’occlusion d’un œil ; monoculaire : persiste"],
    ["Un œil puis l’autre", "Ophtalmologique ou neurologique"],
    "Occlusion",
    "On cache alternativement chaque œil. Diplopie binoculaire : disparaît à l’occlusion de l’un ou l’autre œil ; elle traduit un défaut d’alignement des axes visuels (atteinte neurologique, musculaire ou orbitaire). Diplopie monoculaire : persiste quand on cache l’œil sain et disparaît quand on cache l’œil atteint ; cause ophtalmologique (cornée, cristallin).",
    COUF, saisie=tri("Monoculaire", "Binoculaire", a=["Persiste à l’occlusion de l’œil sain", "Cataracte", "Kératocône"], b=["Disparaît à l’occlusion de l’un ou l’autre œil", "Paralysie du VI", "Myasthénie"])))
C(Carte("dipl-mono-q", "102-02", "signes", "Diplopie qui persiste", "single", 1,
    "Diplopie persistant à l’occlusion de l’œil gauche : quel type ?",
    ["Monoculaire droite"],
    ["Cause oculaire", "Test d’occlusion"],
    "Type",
    "Une diplopie qui persiste quand l’œil gauche est caché est vue par l’œil droit seul : diplopie monoculaire droite, de cause ophtalmologique (cataracte, astigmatisme, kératocône, luxation du cristallin), sans urgence neurologique.",
    COUF, saisie=unique("+Monoculaire droite", "Monoculaire gauche", "Binoculaire", "Fonctionnelle")))
C(Carte("dipl-tests", "102-03", "methodologie", "Tests de l’oculomotricité", "match", 2,
    "Associe chaque test à ce qu’il explore.",
    ["Cover test : déviation ; Lancaster : cartographie ; verre rouge : images"],
    ["Orthoptie", "Lunettes rouge-vert"],
    "Test",
    "Cover test (écran) : en cachant un œil, recherche un mouvement de restitution qui révèle une déviation manifeste (tropie) ou latente (phorie). Test de Lancaster (verres rouge-vert) : relevé quantifié de la déviation dans chaque direction du regard, il identifie le muscle paralysé et suit l’évolution. Test au verre rouge : situe les deux images et la direction où l’écart est maximal.",
    COUF, saisie=appariement(("Cover test", "Déviation manifeste ou latente"), ("Test de Lancaster", "Cartographie quantifiée de la déviation"), ("Test au verre rouge", "Position des deux images"))))
C(Carte("dipl-lancaster", "102-03", "methodologie", "Principe du Lancaster", "truefalse", 3,
    "Test de Lancaster : vrai ou faux ?",
    ["Lunettes rouge-vert, identifie le muscle déficitaire, suit l’évolution"],
    ["Cadre réduit", "Hyperaction"],
    "Lancaster",
    "Le test de Lancaster dissocie les deux yeux par des lunettes rouge-vert ; le patient superpose deux traits lumineux sur un écran quadrillé. Le cadre de l’œil paralysé est réduit dans le champ d’action du muscle atteint, celui de l’œil sain agrandi (hyperaction du muscle synergique controlatéral). Il sert au diagnostic et au suivi.",
    COUF, saisie=vrai_faux("V Il utilise des lunettes rouge-vert | Il utilise des lunettes jaune-bleu", "V Le cadre de l’œil paralysé est réduit | Le cadre de l’œil sain est réduit", "F Il mesure l’acuité visuelle | Il mesure la déviation oculaire", "V Il permet de suivre la récupération | Il ne permet pas de suivre la récupération")))
C(Carte("dipl-ductions", "102-04", "mecanismes", "Ductions, versions, vergences", "match", 2,
    "Associe chaque mouvement oculaire à sa définition.",
    ["Duction : un œil ; version : deux yeux même sens ; vergence : sens opposés"],
    ["Monoculaire", "Convergence"],
    "Mouvement",
    "Duction : mouvement d’un seul œil (abduction, adduction, élévation, abaissement), testé œil par œil. Version : mouvement conjugué des deux yeux dans la même direction. Vergence : mouvement disjoint des deux yeux en sens opposé (convergence pour la vision de près, divergence).",
    COUF, saisie=appariement(("Duction", "Mouvement d’un seul œil"), ("Version", "Deux yeux dans la même direction"), ("Vergence", "Deux yeux en sens opposés"))))
C(Carte("dipl-tropies", "102-05", "signes", "Tropies", "match", 2,
    "Associe chaque tropie à la déviation de l’œil.",
    ["Ésotropie : en dedans ; exotropie : en dehors ; hypertropie : en haut"],
    ["Manifeste", "Phorie"],
    "Tropie",
    "Tropie : déviation manifeste, permanente, d’un œil (strabisme). Ésotropie : œil dévié en dedans (paralysie du VI). Exotropie : en dehors (paralysie du III). Hypertropie : en haut (paralysie du IV, œil atteint plus haut) ; hypotropie : en bas. La phorie est une déviation latente, compensée par la fusion et révélée par le cover test.",
    COUF, saisie=appariement(("Ésotropie", "Œil dévié en dedans"), ("Exotropie", "Œil dévié en dehors"), ("Hypertropie", "Œil dévié en haut"), ("Phorie", "Déviation latente compensée"))))
C(Carte("dipl-iii", "102-06", "signes", "Paralysie complète du III", "multi", 1,
    "Signes d’une paralysie complète du III droit ?",
    ["Ptosis, œil en bas et en dehors, mydriase aréactive"],
    ["Paupière fermée", "Extrinsèque et intrinsèque"],
    "III",
    "Paralysie complète du III : ptosis complet (qui masque la diplopie), œil dévié en bas et en dehors (action conservée du droit latéral et de l’oblique supérieur), limitation de l’adduction, de l’élévation et de l’abaissement, mydriase aréactive et trouble de l’accommodation (atteinte intrinsèque). Diplopie croisée, horizontale et verticale, quand on soulève la paupière.",
    COUF, saisie=multiple("+Ptosis droit", "+Œil droit dévié en bas et en dehors", "+Mydriase droite aréactive", "Défaut d’abduction droit", "Myosis droit", "Œil droit dévié en dedans")))
C(Carte("dipl-iv", "102-06", "signes", "Paralysie du IV", "multi", 2,
    "Signes d’une paralysie du IV droit ?",
    ["Diplopie verticale au regard en bas, tête inclinée à gauche"],
    ["Regard en bas", "Bielschowsky"],
    "IV",
    "Paralysie du IV (oblique supérieur) : diplopie verticale et oblique, maximale dans le regard en bas et en dedans (lecture, descente des escaliers), œil atteint plus haut (hypertropie). Position compensatrice : tête inclinée vers l’épaule du côté sain, menton abaissé, visage tourné vers le côté sain. Signe de Bielschowsky : majoration de l’hypertropie quand la tête est inclinée du côté atteint. Cause fréquente : traumatisme crânien.",
    COUF, saisie=multiple("+Diplopie verticale au regard vers le bas", "+Gêne à la descente des escaliers", "+Tête inclinée vers l’épaule gauche", "Tête inclinée vers l’épaule droite", "Ptosis droit", "Diplopie horizontale au regard de loin")))
C(Carte("dipl-vi", "102-06", "signes", "Paralysie du VI", "multi", 1,
    "Signes d’une paralysie du VI gauche ?",
    ["Diplopie horizontale homonyme, de loin, à gauche ; tête tournée à gauche"],
    ["Ésotropie", "Défaut d’abduction"],
    "VI",
    "Paralysie du VI (droit latéral) : diplopie horizontale homonyme (non croisée), maximale de loin et dans le regard du côté atteint ; œil dévié en dedans (ésotropie) ; défaut d’abduction. Position compensatrice : tête tournée du côté de l’œil paralysé, pour placer les yeux dans le champ d’action du muscle sain.",
    COUF, saisie=multiple("+Diplopie horizontale homonyme", "+Diplopie maximale dans le regard à gauche", "Tête tournée vers la droite", "+Œil gauche dévié en dedans", "Diplopie verticale", "Mydriase gauche")))
C(Carte("dipl-tete", "102-06", "signes", "Position de la tête", "match", 2,
    "Associe chaque paralysie à la position compensatrice de la tête.",
    ["VI : tête tournée côté atteint ; IV : inclinée côté sain"],
    ["Torticolis oculaire", "Diplopie atténuée"],
    "Tête",
    "La position vicieuse de la tête place les yeux hors du champ d’action du muscle paralysé. VI : rotation de la tête du côté de l’œil paralysé. IV : inclinaison de la tête vers l’épaule du côté sain, menton abaissé. III complet : pas de torticolis utile, le ptosis masque la diplopie.",
    COUF, saisie=appariement(("Paralysie du VI droit", "Tête tournée vers la droite"), ("Paralysie du IV droit", "Tête inclinée vers l’épaule gauche"), ("Paralysie complète du III", "Ptosis masquant la diplopie"))))
C(Carte("dipl-photo-vi", "102-07", "signes", "Photographie d’une paralysie du VI", "single", 2,
    "Regard à droite : œil droit bloqué sur la ligne médiane. Diagnostic ?",
    ["Paralysie du VI droit"],
    ["Abduction", "Ésotropie"],
    "Photographie",
    "Sur une photographie des neuf positions du regard, une paralysie du VI droit montre une ésotropie droite en position primaire et un œil droit qui ne dépasse pas la ligne médiane dans le regard à droite (défaut d’abduction), l’œil gauche suivant normalement en adduction.",
    COUF, saisie=unique("+Paralysie du VI droit", "Paralysie du III droit", "Paralysie du IV droit", "Ophtalmoplégie internucléaire droite")))
C(Carte("dipl-photo-iii", "102-08", "signes", "Photographie d’une paralysie du III", "sort", 2,
    "Atteinte extrinsèque ou intrinsèque du III ?",
    ["Extrinsèque : muscles oculaires, paupière ; intrinsèque : pupille, accommodation"],
    ["Photographie", "Pupille"],
    "Composante",
    "Paralysie extrinsèque du III : ptosis, œil en bas et en dehors, déficit d’adduction, d’élévation et d’abaissement. Paralysie intrinsèque : mydriase aréactive et trouble de l’accommodation (fibres parasympathiques en périphérie du nerf, atteintes précocement par une compression). Une paralysie du III avec mydriase évoque une compression (anévrisme).",
    COUF, saisie=tri("Extrinsèque", "Intrinsèque", a=["Ptosis", "Œil dévié en bas et en dehors", "Défaut d’adduction"], b=["Mydriase aréactive", "Trouble de l’accommodation"])))
C(Carte("dipl-vi-local", "102-09", "signes", "Valeur localisatrice du VI", "single", 2,
    "Pourquoi la paralysie du VI a-t-elle une faible valeur localisatrice ?",
    ["Long trajet intracrânien, atteinte par l’HTIC"],
    ["Faux signe de localisation", "Ponction lombaire"],
    "Anatomie du nerf",
    "Le VI a un long trajet intracrânien (le long du clivus, à la pointe du rocher, dans le sinus caverneux) : il peut être atteint à distance de la lésion, notamment par une hypertension intracrânienne (uni- ou bilatérale), une hypotension du LCS après ponction lombaire ou une méningite. C’est un faux signe de localisation : chercher un œdème papillaire.",
    CEN, saisie=unique("+Long trajet, sensible à l’HTIC", "Nerf atteint dans l’orbite", "Paralysie d’origine musculaire", "Noyau situé dans le cortex")))
C(Carte("dipl-myasth", "102-10", "maladies", "Diplopie de la myasthénie", "multi", 1,
    "Arguments cliniques pour une myasthénie devant une diplopie ?",
    ["Fluctuante, fatigabilité, ptosis variable, pupille normale"],
    ["Soir", "Glaçon"],
    "Fluctuation",
    "Myasthénie oculaire : diplopie et ptosis fluctuants, aggravés par l’effort et en fin de journée, améliorés par le repos, à bascule d’un côté à l’autre, non systématisés à un nerf ; pupille toujours normale, pas de douleur. Tests : glaçon sur la paupière, test de fatigabilité, anticorps anti-récepteurs de l’acétylcholine, électromyogramme avec décrément.",
    CEN, saisie=multiple("+Diplopie variable dans la journée", "+Aggravation en fin de journée", "+Ptosis à bascule", "Anisocorie marquée", "Mydriase aréactive", "Douleur orbitaire")))
C(Carte("dipl-myasth-tests", "102-10", "biologie", "Confirmation de la myasthénie", "multi", 2,
    "Examens pour confirmer une myasthénie oculaire ?",
    ["Anticorps anti-RACh, EMG avec décrément, test au glaçon"],
    ["Autre cible si négatif", "Scanner thoracique"],
    "Confirmation",
    "Confirmation : test au glaçon (amélioration du ptosis), anticorps anti-récepteurs de l’acétylcholine (parfois négatifs dans la forme oculaire pure ; anti-MuSK), électromyogramme avec décrément à la stimulation répétitive ou fibre unique. Puis scanner thoracique à la recherche d’un thymome.",
    CEN, saisie=multiple("+Anticorps anti-récepteurs de l’acétylcholine", "+Électromyogramme avec stimulation répétitive", "+Test au glaçon", "Ponction lombaire", "Dosage des CPK", "Biopsie musculaire")))
C(Carte("dipl-anevrisme", "102-11", "maladies", "III aigu avec mydriase", "single", 1,
    "III droit douloureux brutal avec mydriase : cause à éliminer ?",
    ["Anévrisme de la communicante postérieure"],
    ["Urgence vitale", "Rupture imminente"],
    "Hémorragie méningée imminente",
    "Une paralysie du III aiguë et douloureuse avec mydriase est un anévrisme de l’artère communicante postérieure jusqu’à preuve du contraire, en voie de rupture (hémorragie méningée) : urgence vitale. Le diabète donne plutôt une paralysie du III ischémique respectant la pupille.",
    CEN, saisie=unique("+Anévrisme carotido-communicant", "Myasthénie", "Diabète", "Sclérose en plaques débutante")))
C(Carte("dipl-anevrisme-cat", "102-11", "imagerie", "Imagerie du III aigu", "single", 2,
    "III aigu avec mydriase : examen à faire en urgence ?",
    ["Angioscanner ou angio-IRM cérébrale"],
    ["Dans l’heure", "Artériographie si doute"],
    "Imagerie",
    "Paralysie du III aiguë avec atteinte pupillaire : angioscanner cérébral (ou angio-IRM) en urgence, à la recherche d’un anévrisme ; artériographie si le doute persiste. Avis neurochirurgical ou neuroradiologique interventionnel immédiat pour exclusion de l’anévrisme.",
    CEN, saisie=unique("+Angioscanner ou angio-IRM cérébrale", "IRM dans le mois", "Électromyogramme", "Bilan orthoptique en consultation")))
C(Carte("dipl-iii-pupille", "102-11", "etiologies", "Pupille dans la paralysie du III", "sort", 3,
    "Paralysie du III : cause compressive ou ischémique ?",
    ["Compressive : mydriase ; ischémique microvasculaire : pupille épargnée"],
    ["Fibres pupillaires périphériques", "Diabète"],
    "Pupille",
    "Les fibres pupillomotrices cheminent en périphérie du III : une compression (anévrisme, engagement temporal, tumeur) les atteint tôt, avec mydriase. L’ischémie microvasculaire (diabète, HTA, sujet âgé) touche le centre du nerf et respecte la pupille, avec récupération en quelques mois. Une imagerie reste nécessaire.",
    CEN, saisie=tri("Compressive", "Ischémique microvasculaire", a=["Mydriase aréactive", "Anévrisme de la communicante postérieure", "Engagement temporal"], b=["Pupille épargnée", "Diabète", "Récupération en quelques mois"])))
C(Carte("dipl-imagerie", "102-12", "imagerie", "Imagerie d’une diplopie aiguë", "multi", 2,
    "Diplopie binoculaire aiguë : signes imposant une imagerie urgente ?",
    ["III avec mydriase, céphalée, signes neurologiques, œdème papillaire"],
    ["IRM avec séquences angiographiques", "Sujet jeune"],
    "Urgence",
    "Toute diplopie binoculaire paralytique récente justifie une imagerie cérébrale et orbitaire, de préférence IRM avec séquences angiographiques. Elle est urgente en cas de paralysie du III avec mydriase (angioscanner), de céphalée brutale, de signes neurologiques associés, d’œdème papillaire, d’atteinte de plusieurs nerfs, de traumatisme ou chez le sujet jeune sans facteur de risque vasculaire.",
    CEN, saisie=multiple("+Paralysie du III avec mydriase", "Céphalée de tension ancienne", "+Œdème papillaire", "+Atteinte de plusieurs nerfs oculomoteurs", "Diplopie monoculaire de cataracte", "Diplopie ancienne stable connue")))
C(Carte("dipl-mono-causes", "102-13", "etiologies", "Causes de diplopie monoculaire", "multi", 1,
    "Causes de diplopie monoculaire ?",
    ["Cataracte, astigmatisme, kératocône, luxation du cristallin"],
    ["Trou sténopéique", "Milieux transparents"],
    "Œil",
    "Diplopie monoculaire : anomalie optique de l’œil, cornée (astigmatisme fort, kératocône, cicatrice, sécheresse oculaire) ou cristallin (cataracte, luxation ou subluxation du cristallin, implant décentré), plus rarement maculopathie ou polycorie. Le trou sténopéique la fait disparaître si elle est d’origine réfractive.",
    COUF, saisie=multiple("+Cataracte", "+Astigmatisme fort", "+Kératocône", "Paralysie du IV", "Paralysie du VI", "Myasthénie")))
C(Carte("dipl-associes", "102-14", "etiologies", "Signes associés à valeur étiologique", "match", 2,
    "Associe chaque signe associé à la diplopie à sa cause.",
    ["Exophtalmie : Basedow ; céphalée temporale : Horton ; chémosis : sinus caverneux"],
    ["Examen général", "Urgence"],
    "Signe",
    "Exophtalmie, rétraction palpébrale : orbitopathie dysthyroïdienne (atteinte restrictive du droit inférieur) ou tumeur orbitaire. Céphalées temporales, claudication de la mâchoire après 50 ans : maladie de Horton (VS, CRP, corticothérapie urgente). Chémosis, exophtalmie pulsatile, souffle : fistule carotido-caverneuse ; atteinte de III, IV, VI et V1 douloureuse : syndrome du sinus caverneux. Ataxie et aréflexie : syndrome de Miller Fisher. Confusion et ataxie chez l’alcoolique : encéphalopathie de Gayet-Wernicke.",
    CEN, saisie=appariement(("Exophtalmie avec rétraction palpébrale", "Orbitopathie dysthyroïdienne"), ("Céphalées temporales après 50 ans", "Maladie de Horton"), ("Chémosis et souffle orbitaire", "Fistule carotido-caverneuse"), ("Ataxie et aréflexie", "Syndrome de Miller Fisher"), ("Confusion et ataxie chez un alcoolique", "Encéphalopathie de Gayet-Wernicke"))))
C(Carte("dipl-horton", "102-14", "maladies", "Diplopie et maladie de Horton", "single", 2,
    "Diplopie, céphalées temporales, {65-85} ans : conduite immédiate ?",
    ["VS, CRP et corticothérapie urgente"],
    ["Risque de cécité", "Biopsie ensuite"],
    "Horton",
    "Une diplopie chez un sujet de plus de 50 ans avec céphalées, claudication de la mâchoire ou syndrome inflammatoire évoque une maladie de Horton : risque de cécité imminente. Dosage de VS et CRP et corticothérapie à forte dose sans attendre la biopsie ou l’imagerie des artères temporales.",
    CEN, saisie=unique("+VS, CRP et corticothérapie urgente", "Biopsie temporale avant les corticoïdes", "IRM à distance", "Antalgiques et consultation dans un mois")))
C(Carte("dipl-trauma", "102-14", "etiologies", "Diplopie après traumatisme", "single", 2,
    "Diplopie verticale après coup de poing, hypoesthésie sous-orbitaire : diagnostic ?",
    ["Fracture du plancher de l’orbite"],
    ["Incarcération du droit inférieur", "Scanner"],
    "Traumatisme",
    "Fracture du plancher de l’orbite (blow-out) : diplopie verticale par incarcération du muscle droit inférieur (limitation de l’élévation), hypoesthésie du territoire du nerf infraorbitaire (V2), énophtalmie, emphysème. Scanner orbitaire en coupes coronales ; chirurgie urgente si incarcération, surtout chez l’enfant (fracture en trappe).",
    COUF, saisie=unique("+Fracture du plancher orbitaire", "Paralysie traumatique du IV", "Myasthénie", "Hématome sous-dural aigu")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "dipl-tests": "edn-102-03-v58",
    "dipl-ductions": "edn-102-04-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("dipl-v-vi", "102-07", "signes", "Paralysie du VI", "single", 6,
    "Diplopie horizontale, œil gauche bloqué au milieu en regard à gauche ?",
    ["Paralysie du VI gauche"],
    ["Abduction", "Droit latéral", "Hypertension intracrânienne"],
    "Abducens",
    "Paralysie du VI (abducens) : défaut d’abduction de l’œil atteint, diplopie horizontale majorée dans le regard du côté paralysé, ésotropie. Causes : hypertension intracrânienne (sans valeur localisatrice), microvasculaire (diabète), tumeur, traumatisme.",
    COUF, saisie=unique("+Paralysie du VI gauche", "Paralysie du VI droit", "Paralysie du III gauche", "Paralysie du IV droit")))
C(Carte("dipl-v-iii", "102-08", "signes", "Paralysie du III", "single", 6,
    "Ptosis, œil en abduction, mydriase aréflexique, céphalée brutale. Évoquer ?",
    ["Anévrisme carotido-communicant"],
    ["Pupille", "Angioscanner", "Compression"],
    "Urgence neurochirurgicale",
    "Paralysie du III : extrinsèque (ptosis, œil en abduction, déficit d’adduction, d’élévation et d’abaissement) et intrinsèque (mydriase aréflexique). Un III complet avec mydriase et céphalée doit faire rechercher en urgence un anévrisme de la communicante postérieure (angioscanner).",
    CEN, saisie=unique("+Anévrisme carotido-communicant", "Paralysie diabétique microvasculaire", "Myasthénie oculaire", "Migraine ophtalmoplégique")))
C(Carte("dipl-w-vi", "102-07", "signes", "Paralysie du VI", "single", 6,
    "Paralysie du VI droit : position de l’œil droit au repos ?",
    ["Ésotropie"],
    ["Convergence", "Droit latéral", "Abduction"],
    "Déviation",
    "Paralysie du VI (droit latéral) : œil dévié en dedans (ésotropie), limitation de l’abduction, diplopie horizontale homonyme maximale dans le regard du côté paralysé, torticolis compensateur (tête tournée vers le côté atteint).",
    COUF, saisie=unique("+Ésotropie", "Exotropie", "Hypertropie", "Position primaire strictement normale")))
C(Carte("dipl-w-iii", "102-08", "signes", "Paralysie du III", "single", 6,
    "Paralysie du III intrinsèque : signe pupillaire ?",
    ["Mydriase aréflexique"],
    ["Pupille", "Parasympathique", "Compression"],
    "Atteinte intrinsèque",
    "Paralysie du III : extrinsèque (ptosis, œil en abduction et abaissé, limitation de l’adduction, élévation, abaissement) et intrinsèque (mydriase aréflexique, troubles de l’accommodation). Atteinte pupillaire = compression (anévrisme) jusqu’à preuve du contraire.",
    COUF, saisie=unique("+Mydriase aréflexique", "Myosis", "Anisocorie inversée", "Pupille d’Argyll Robertson")))
C(Carte("dipl-w-mono1", "102-02", "signes", "Monoculaire ou binoculaire", "single", 6,
    "Diplopie qui disparaît à l’occlusion d’un œil : type ?",
    ["Binoculaire"],
    ["Cache", "Alignement", "Oculomotricité"],
    "Test simple",
    "Diplopie binoculaire : disparaît à l’occlusion de l’un ou l’autre œil (trouble oculomoteur). Diplopie monoculaire : persiste à l’occlusion de l’œil sain, cause ophtalmologique (astigmatisme, cataracte, kératocône, luxation du cristallin).",
    COUF, saisie=unique("+Binoculaire", "Monoculaire", "Psychogène", "Corticale par lésion occipitale")))
C(Carte("dipl-w-mono2", "102-02", "methodologie", "Monoculaire ou binoculaire", "single", 6,
    "Diplopie monoculaire : urgence neurologique ?",
    ["Non, cause ophtalmologique"],
    ["Œil seul", "Optique", "Cristallin"],
    "Orientation",
    "La diplopie monoculaire relève d’une cause oculaire (trouble des milieux ou réfractif) et non d’une atteinte neurologique ; la diplopie binoculaire aiguë impose une évaluation neurologique rapide.",
    COUF, saisie=unique("+Non, cause ophtalmologique", "Oui, imagerie en urgence", "Non, trouble anxieux", "Oui, appel immédiat de l’unité neurovasculaire")))
C(Carte("dipl-w-myas1", "102-10", "signes", "Myasthénie", "single", 6,
    "Diplopie de la myasthénie : caractère évocateur ?",
    ["Fluctuante, aggravée le soir"],
    ["Fatigabilité", "Effort", "Variabilité"],
    "Rythme",
    "Arguments pour une myasthénie : diplopie et ptosis fluctuants, fatigables, aggravés en fin de journée et à l’effort, sans atteinte pupillaire, ne correspondant pas à un nerf ; test au glaçon positif ; anticorps anti-RACh, ENMG (décrément).",
    CEN, saisie=unique("+Fluctuante, aggravée le soir", "Avec mydriase", "Permanente et stable", "Douloureuse avec céphalée brutale")))
C(Carte("dipl-w-myas2", "102-10", "signes", "Myasthénie", "single", 6,
    "Ptosis myasthénique : test simple au lit ?",
    ["Test du glaçon"],
    ["Froid", "Paupière", "Amélioration"],
    "Test clinique",
    "Test du glaçon : application de froid sur la paupière quelques minutes ; l’amélioration du ptosis évoque une myasthénie (le froid améliore la transmission neuromusculaire). Confirmation par anticorps et ENMG.",
    CEN, saisie=unique("+Test du glaçon", "Test de Schirmer", "Signe de Babinski", "Manœuvre de Valsalva prolongée")))
C(Carte("dipl-w-iii-urg", "102-11", "prises-en-charge", "Paralysie du III aiguë", "single", 6,
    "III aigu douloureux avec mydriase : examen à faire en urgence ?",
    ["Angioscanner cérébral"],
    ["Anévrisme", "Communicante postérieure", "Rupture"],
    "Urgence vitale",
    "Paralysie du III aiguë avec mydriase et douleur : anévrisme de la communicante postérieure jusqu’à preuve du contraire (risque de rupture) : angioscanner ou angio-IRM en urgence. III pupille épargnée chez un diabétique âgé : microangiopathie plus probable.",
    CEN, saisie=unique("+Angioscanner cérébral", "Champ visuel", "Électromyogramme", "Bilan orthoptique de Lancaster")))
C(Carte("dipl-w-duct", "102-04", "methodologie", "Ductions et vergences", "single", 6,
    "Mouvement d’un seul œil testé isolément : terme ?",
    ["Duction"],
    ["Monoculaire", "Examen", "Œil seul"],
    "Définition",
    "Duction : mouvement d’un œil seul (l’autre caché). Version : mouvement conjugué des deux yeux dans la même direction. Vergence : mouvement disconjugué (convergence, divergence).",
    COUF, saisie=unique("+Duction", "Version", "Vergence", "Saccade conjuguée horizontale")))
C(Carte("dipl-w-trop", "102-05", "methodologie", "Tropies", "single", 6,
    "Déviation manifeste d’un œil vers le dehors : terme ?",
    ["Exotropie"],
    ["Strabisme divergent", "Manifeste", "Dehors"],
    "Définition",
    "Tropie : déviation manifeste d’un œil (ésotropie en dedans, exotropie en dehors, hypertropie en haut, hypotropie en bas). Phorie : déviation latente, compensée par la fusion, révélée par l’occlusion alternée.",
    COUF, saisie=unique("+Exotropie", "Ésotropie", "Hypertropie", "Exophorie latente compensée")))
C(Carte("dipl-w-vi-loc", "102-09", "mecanismes", "Valeur localisatrice du VI", "single", 6,
    "Hypertension intracrânienne : nerf oculomoteur atteint sans valeur localisatrice ?",
    ["VI"],
    ["Long trajet", "Pétrosal", "Compression"],
    "Trajet intracrânien",
    "Le VI a un long trajet intracrânien (bord de la pointe du rocher) : il peut être atteint par toute hypertension intracrânienne, sans valeur localisatrice de la lésion causale.",
    CEN, saisie=unique("+VI", "III", "IV", "VII")))
C(Carte("dipl-w-mono-cause", "102-13", "etiologies", "Diplopie monoculaire", "single", 6,
    "Cause ophtalmologique de diplopie monoculaire ?",
    ["Cataracte"],
    ["Cristallin", "Opacification", "Milieux"],
    "Trouble des milieux",
    "Causes de diplopie monoculaire : troubles réfractifs (astigmatisme, kératocône), cataracte, subluxation du cristallin, opacités cornéennes, pathologie maculaire. Bilan ophtalmologique.",
    COUF, saisie=unique("+Cataracte", "Paralysie du VI", "Myasthénie", "Ophtalmoplégie internucléaire")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("dipl-y-mb1", "102-02", "signes", "Test d’occlusion", "single", 4,
    "Diplopie : manœuvre clinique pour distinguer mono- et binoculaire ?",
    ["Cacher chaque œil alternativement"],
    ["Main", "Occlusion", "Alternance"],
    "Examen",
    "On cache alternativement chaque œil : la diplopie binoculaire disparaît quel que soit l’œil caché ; la monoculaire persiste quand l’œil atteint reste ouvert et disparaît quand on le cache.",
    COUF, saisie=unique("+Cacher chaque œil alternativement", "Mesurer l’acuité visuelle de loin", "Faire un fond d’œil dilaté", "Tester le réflexe photomoteur")))
C(Carte("dipl-y-mb2", "102-02", "etiologies", "Causes de diplopie monoculaire", "multi", 5,
    "Diplopie persistante à l’occlusion d’un œil : quelles causes ?",
    ["Cataracte", "Astigmatisme", "Luxation du cristallin"],
    ["Lentille", "Cornée", "Ophtalmologie"],
    "Cause oculaire",
    "La diplopie monoculaire relève d’une cause oculaire (cataracte, astigmatisme, kératocône, luxation du cristallin, anomalie de la cornée ou de l’iris), sans urgence neurologique.",
    COUF, saisie=multiple("+Cataracte", "+Astigmatisme", "+Luxation du cristallin", "Paralysie du nerf abducens", "Myasthénie oculaire")))
C(Carte("dipl-y-mb3", "102-02", "mecanismes", "Mécanisme binoculaire", "truefalse", 5,
    "Diplopie binoculaire : vrai ou faux ?",
    ["Vrai"],
    ["Axes", "Neurologie", "Délai"],
    "Mécanisme",
    "La diplopie binoculaire traduit un défaut d’alignement des axes visuels (trouble oculomoteur) ; aiguë, elle impose une évaluation neurologique rapide (anévrisme, AVC, myasthénie).",
    CEN, saisie=vrai_faux("V Elle traduit un défaut d’alignement des yeux | Elle traduit une opacité du cristallin",
                          "V Aiguë, elle impose une évaluation neurologique rapide | Aiguë, elle relève d’un avis ophtalmologique différé",
                          "V Elle disparaît quand on cache un œil | Elle persiste quand on cache un œil")))
C(Carte("dipl-y-mb4", "102-02", "signes", "Œil atteint", "single", 5,
    "Diplopie qui disparaît en cachant l’œil gauche seulement : interprétation ?",
    ["Monoculaire gauche"],
    ["Côté", "Persistance", "Atteint"],
    "Latéralité",
    "Une diplopie monoculaire disparaît quand on cache l’œil atteint et persiste quand on cache l’autre : ici, l’œil gauche est en cause (cause ophtalmologique).",
    COUF, saisie=unique("+Monoculaire gauche", "Binoculaire par paralysie oculomotrice", "Monoculaire droite", "Binoculaire par myasthénie oculaire")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("dipl-z-fibres", "102-11", "mecanismes", "Pupille et compression du III", "single", 5,
    "Paralysie du III : pourquoi une mydriase évoque-t-elle une compression ?",
    ["Fibres pupillomotrices périphériques"],
    ["Anatomie", "Surface", "Vascularisation"],
    "Topographie des fibres",
    "Les fibres pupillomotrices cheminent en périphérie du III : une compression (anévrisme) les atteint tôt (mydriase), alors que l’ischémie microvasculaire touche le centre du nerf et épargne souvent la pupille. Une imagerie reste nécessaire.",
    CEN, saisie=unique("+Fibres pupillomotrices périphériques", "Fibres pupillomotrices au centre du nerf", "Atteinte isolée du noyau d’Edinger-Westphal", "Spasme sympathique réflexe de l’iris")))
C(Carte("dipl-z-ttt", "102-11", "prises-en-charge", "Anévrisme et paralysie du III", "single", 5,
    "III douloureux aigu, anévrisme confirmé : prise en charge ?",
    ["Exclusion de l’anévrisme en urgence"],
    ["Neuroradiologie", "Rupture", "Embolisation"],
    "Pronostic vital",
    "Une paralysie du III douloureuse avec mydriase fait craindre un anévrisme en voie de rupture : angioscanner ou angio-IRM en urgence, artériographie si le doute persiste, puis exclusion immédiate de l’anévrisme (neuroradiologie interventionnelle ou chirurgie).",
    CEN, saisie=unique("+Exclusion de l’anévrisme en urgence", "Corticothérapie IV à forte dose", "Antiagrégant et contrôle tensionnel simple", "Surveillance clinique puis IRM dans 3 mois")))
C(Carte("dipl-z-vf", "102-11", "imagerie", "Paralysie du III aiguë", "truefalse", 5,
    "Paralysie aiguë du III : vrai ou faux ?",
    ["Urgence, imagerie vasculaire"],
    ["Anévrisme", "Pupille", "Angiographie"],
    "Délai",
    "Toute paralysie aiguë du III est une urgence vitale : imagerie vasculaire immédiate (angioscanner, angio-IRM), artériographie si le doute persiste ; une pupille épargnée oriente vers une cause microvasculaire mais n’en dispense pas.",
    CEN, saisie=vrai_faux("V Une mydriase associée évoque un anévrisme en voie de rupture | Une mydriase associée oriente vers une cause microvasculaire diabétique",
                          "V L’artériographie se discute si le doute persiste | L’artériographie précède l’angioscanner en première intention",
                          "V Une pupille épargnée n’écarte pas l’imagerie | Une pupille épargnée dispense d’imagerie")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("dipl-j-vi1", "102-07", "signes", "Paralysie du VI : diplopie", "single", 5,
    "Paralysie du VI gauche : diplopie maximale dans quel regard ?",
    ["Vers la gauche"],
    ["Abduction", "Horizontale"],
    "Sémiologie",
    "Le VI innerve le droit latéral (abduction). Sa paralysie donne une diplopie horizontale, maximale dans le regard du côté atteint, avec ésotropie au repos.",
    COUF, saisie=unique("+Vers la gauche", "Vers la droite", "Vers le haut", "Vers le bas et en dedans")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("dipl-e-verg1", "102-04", "mecanismes", "Vergence de près", "single", 4,
    "Vision de près : mouvement des deux yeux ?",
    ["Convergence"],
    ["Sens opposés", "Accommodation", "Myosis"],
    "Mouvement",
    "Vergences : mouvements des deux yeux en sens opposés (convergence pour la vision de près, avec accommodation et myosis) ; versions : deux yeux dans le même sens ; ductions : un œil (abduction, adduction).",
    COUF, saisie=unique("+Convergence", "Divergence", "Abduction", "Version")))
C(Carte("dipl-e-steno1", "102-13", "signes", "Trou sténopéique", "single", 5,
    "Diplopie monoculaire qui disparaît avec un trou sténopéique : origine ?",
    ["Réfractive"],
    ["Optique", "Pupille", "Astigmatisme"],
    "Origine",
    "Diplopie monoculaire : anomalie optique de l’œil (cataracte, astigmatisme, kératocône, luxation du cristallin) ; le trou sténopéique la fait disparaître si elle est d’origine réfractive.",
    COUF, saisie=unique("+Réfractive", "Neurologique", "Psychogène", "Musculaire")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("dipl-d-vi1", "102-09", "signes", "VI après ponction lombaire", "single", 4,
    "Diplopie horizontale après ponction lombaire : nerf atteint ?",
    ["VI"],
    ["Hypotension du LCS", "Étirement"],
    "Long trajet",
    "Le VI, au long trajet intracrânien (bord de la pointe du rocher, sinus caverneux), peut être atteint à distance de la lésion : hypertension intracrânienne (chercher un œdème papillaire) ou hypotension du LCS après ponction lombaire ; il n’a donc pas de valeur localisatrice.",
    COUF, saisie=unique("+VI", "III", "IV", "VII")))
C(Carte("dipl-d-tete1", "102-06", "signes", "Tête et paralysie du IV", "single", 4,
    "Paralysie du IV droit : inclinaison compensatrice de la tête ?",
    ["Vers la gauche"],
    ["Oblique supérieur", "Torticolis"],
    "Côté sain",
    "La position vicieuse de la tête place les yeux hors du champ d’action du muscle paralysé : IV (oblique supérieur) : tête inclinée côté sain ; VI : tête tournée côté atteint ; III : menton relevé si ptosis.",
    COUF, saisie=unique("+Vers la gauche", "Vers la droite", "Menton abaissé", "Tête droite, dans l'axe du corps")))
C(Carte("dipl-d-iii1", "102-08", "mecanismes", "Pupille et compression du III", "single", 4,
    "Compression du III : pourquoi la pupille est-elle atteinte tôt ?",
    ["Fibres parasympathiques périphériques"],
    ["Anévrisme", "Mydriase"],
    "Disposition",
    "Les fibres pupillomotrices parasympathiques cheminent en périphérie du III : elles sont atteintes précocement par une compression (anévrisme carotido-communicant postérieur jusqu’à preuve du contraire). Le III ischémique (diabète) épargne souvent la pupille.",
    COUF, saisie=unique("+Fibres parasympathiques périphériques", "Fibres sympathiques centrales", "Atteinte du noyau d’Edinger", "Ischémie du chiasma")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("dipl-b-tro1", "102-05", "signes", "Tropie ou phorie", "single", 4,
    "Tropie : définition ?",
    ["Déviation oculaire permanente"],
    ["Cover test", "Strabisme"],
    "Définition",
    "Tropie : déviation manifeste et permanente des axes visuels (strabisme), révélée par le cover test (l’œil dévié bouge pour fixer quand on cache l’autre). Phorie : déviation latente, compensée par la fusion, révélée par l’occlusion alternée. Exemples : ésotropie, exotropie, hypertropie (paralysie du IV).",
    COUF, saisie=unique("+Déviation oculaire permanente", "Déviation latente compensée par la fusion", "Baisse d’acuité d’un œil", "Mouvement oculaire involontaire rythmique")))
C(Carte("dipl-b-tro2", "102-05", "signes", "Phorie", "single", 5,
    "Déviation latente révélée par l’occlusion alternée : nom ?",
    ["Phorie"],
    ["Fusion", "Latente"],
    "Terme",
    "La phorie est compensée par la fusion et révélée par l’occlusion alternée ; la tropie est manifeste au cover test.",
    COUF, saisie=unique("+Phorie", "Tropie", "Nystagmus", "Ptosis")))
C(Carte("dipl-b-tro3", "102-05", "signes", "Hypertropie", "single", 5,
    "Hypertropie avec torticolis : cause classique ?",
    ["Paralysie du IV"],
    ["Oblique supérieur", "Tête inclinée"],
    "Nerf",
    "La paralysie du IV (oblique supérieur) donne une hypertropie et une inclinaison compensatrice de la tête.",
    COUF, saisie=unique("+Paralysie du IV", "Paralysie du VI", "Paralysie du VII", "Paralysie du V")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("dipl-m-img1", "102-12", "imagerie", "Imagerie d’une diplopie aiguë", "single", 5,
    "Paralysie du III douloureuse avec mydriase : examen urgent ?",
    ["Angio-IRM"],
    ["Anévrisme", "Communicante"],
    "Examen",
    "Diplopie aiguë : imagerie en urgence, de préférence IRM avec séquences angiographiques (ou angioscanner) : anévrisme de la communicante postérieure si III avec mydriase, dissection, AVC, processus expansif, orbitaire si traumatisme ; imagerie aussi chez le sujet jeune sans facteur de risque vasculaire.",
    CEN, saisie=unique("+Angio-IRM", "Radiographie des orbites", "Électromyogramme", "Échographie oculaire")))
C(Carte("dipl-m-img2", "102-12", "imagerie", "Diplopie traumatique", "single", 5,
    "Diplopie après traumatisme facial : imagerie ?",
    ["Scanner orbitaire"],
    ["Plancher", "Incarcération"],
    "Examen",
    "Après traumatisme : scanner orbitaire à la recherche d’une fracture du plancher avec incarcération du muscle droit inférieur.",
    COUF, saisie=unique("+Scanner orbitaire", "IRM médullaire", "Angiographie rétinienne", "EEG")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("dipl-t-orb1", "102-14", "signes", "Fracture du plancher de l’orbite", "multiple", 4,
    "Fracture du plancher de l’orbite : signes ?",
    ["Diplopie verticale", "Hypoesthésie sous-orbitaire", "Énophtalmie"],
    ["Droit inférieur", "Incarcération"],
    "Signes associés",
    "Fracture du plancher de l’orbite : diplopie verticale par incarcération du muscle droit inférieur (atteinte restrictive), hypoesthésie du territoire du nerf infraorbitaire, énophtalmie ; scanner orbitaire en coupes coronales.",
    COUF, saisie=multiple("+Diplopie verticale", "+Hypoesthésie sous-orbitaire", "+Énophtalmie", "Ptosis complet", "Mydriase aréactive")))
C(Carte("dipl-t-orb2", "102-14", "imagerie", "Imagerie du plancher orbitaire", "single", 4,
    "Traumatisme orbitaire avec diplopie : imagerie ?",
    ["Scanner en coupes coronales"],
    ["Incarcération", "Plancher"],
    "Examens",
    "Scanner orbitaire en coupes coronales : fracture du plancher, incarcération du droit inférieur (urgence chirurgicale chez l’enfant).",
    COUF, saisie=unique("+Scanner en coupes coronales", "Radiographie des sinus en incidence de Blondeau", "Échographie oculaire", "Angiographie")))
C(Carte("dipl-t-hor1", "102-14", "prises-en-charge", "Diplopie et maladie de Horton", "single", 5,
    "Diplopie avec céphalées après 50 ans et VS élevée : conduite ?",
    ["Corticoïdes sans attendre la biopsie"],
    ["Cécité", "Artérite"],
    "Urgence",
    "Une diplopie au cours d’une artérite à cellules géantes annonce un risque de cécité imminente : corticothérapie à forte dose sans attendre la biopsie.",
    COUF, saisie=unique("+Corticoïdes sans attendre la biopsie", "Biopsie puis décision", "IRM cérébrale puis surveillance en consultation", "Aspirine")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("dipl-o-mya2", "102-10", "biologie", "Myasthénie oculaire : anticorps", "unique", 4,
    "Myasthénie oculaire pure : anticorps anti-RACh ?",
    ["Parfois négatifs"],
    ["Sérologie", "Forme oculaire"],
    "Biologie",
    "Les anticorps anti-récepteurs de l’acétylcholine sont positifs dans ≈ 85 % des formes généralisées mais seulement ≈ 50 % des formes oculaires pures : une sérologie négative n’élimine pas le diagnostic (EMG de fibre unique, test du glaçon).",
    CEN, saisie=unique("+Parfois négatifs", "Positifs dans chaque cas", "Inutiles au diagnostic", "Positifs seulement chez l’enfant")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("dipl-i-tst1", "102-03", "signes", "Tests oculomoteurs", "match", 5,
    "Test ophtalmologique et principe : appariez.",
    ["Appariement"],
    ["Strabisme", "Déviation"],
    "Tests",
    "Test de l’écran (cover test) : mouvement de restitution révélant une déviation. Test de Lancaster : le patient superpose deux traits lumineux sur un écran quadrillé, relevé quantifié de la déviation dans chaque direction du regard (hyperaction du synergique controlatéral). Verre rouge : recherche la direction où l’écart des images est maximal.",
    COUF, saisie=appariement(("Test de l’écran", "Mouvement de restitution"), ("Test de Lancaster", "Superposition de deux traits lumineux"), ("Verre rouge", "Direction de l’écart maximal"))))
C(Carte("dipl-i-tst2", "102-03", "signes", "Lancaster : interprétation", "unique", 5,
    "Paralysie oculomotrice au Lancaster : aspect du synergique controlatéral ?",
    ["Hyperaction"],
    ["Quadrillage", "Loi de Hering"],
    "Lancaster",
    "Lancaster : relevé quantifié de la déviation dans chaque direction ; le muscle paralysé est en hypoaction et son synergique controlatéral en hyperaction (loi de Hering). Utile au diagnostic et au suivi.",
    COUF, saisie=unique("+Hyperaction", "Hypoaction", "Aspect normal", "Hypoaction puis normalisation")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("dipl-a-nc1", "102-01", "mecanismes", "Nerfs oculomoteurs", "match", 3,
    "Nerf et muscle : appariez.",
    ["Appariement"],
    ["LR6 SO4", "Oculomotricité"],
    "Systématisation",
    "Moyen mnémotechnique LR6 SO4 : le VI innerve le droit latéral, le IV le grand oblique (seul nerf crânien à émerger à la face dorsale du tronc), le III les autres muscles, le releveur de la paupière et, par son contingent parasympathique, le sphincter de l’iris. Le faisceau longitudinal médial coordonne les mouvements horizontaux conjugués (ophtalmoplégie internucléaire : sclérose en plaques chez le sujet jeune).",
    CEN, saisie=appariement(("Nerf VI", "Droit latéral"), ("Nerf IV", "Grand oblique"), ("Nerf III", "Sphincter de l’iris"), ("Faisceau longitudinal médial", "Mouvements horizontaux conjugués"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("dipl-c-vi1", "102-07", "signes", "Paralysie du VI", "multiple", 3,
    "Paralysie du VI gauche : signes ?",
    ["Défaut d’abduction gauche", "Diplopie horizontale", "Tête tournée vers la gauche"],
    ["Oculomotricité", "Droit latéral"],
    "Sémiologie",
    "Le VI innerve le droit latéral : défaut d’abduction de l’œil atteint, diplopie horizontale maximale dans le regard du côté atteint, tête tournée vers le côté atteint ; l’œil controlatéral suit normalement en adduction.",
    COUF, saisie=multiple("+Défaut d’abduction gauche", "+Diplopie horizontale", "+Tête tournée vers la gauche", "Ptosis gauche", "Mydriase gauche")))
C(Carte("dipl-c-vi2", "102-07", "signes", "Muscle innervé par le VI", "unique", 2,
    "Nerf VI : muscle innervé ?",
    ["Droit latéral"],
    ["Oculomotricité", "Abduction"],
    "Anatomie",
    "Le VI (abducens) innerve le droit latéral, responsable de l’abduction.",
    COUF, saisie=unique("+Droit latéral", "Oblique supérieur", "Droit médial", "Releveur de la paupière")))
C(Carte("dipl-c-vi3", "102-07", "signes", "Neuf positions du regard", "unique", 3,
    "Paralysie du VI droit : position où la diplopie est maximale ?",
    ["Regard à droite"],
    ["Photographie", "Oculomotricité"],
    "Examen",
    "Sur une photographie des neuf positions du regard, la diplopie horizontale est maximale dans le regard du côté atteint, avec défaut d’abduction de l’œil atteint.",
    CEN, saisie=unique("+Regard à droite", "Regard à gauche", "Regard en haut", "Regard en bas")))
C(Carte("dipl-c-vi4", "102-07", "signes", "Torticolis oculaire", "unique", 3,
    "Paralysie du VI : position compensatrice de la tête ?",
    ["Tournée vers le côté atteint"],
    ["Diplopie", "Compensation"],
    "Attitude",
    "Le patient tourne la tête vers le côté atteint pour éviter le regard dans le champ d’action du muscle paralysé.",
    CEN, saisie=unique("+Tournée vers le côté atteint", "Inclinée vers l’épaule saine", "Fléchie en avant", "Tournée vers le côté sain")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("dipl-s2-vi1", "102-09", "signes", "Paralysie du VI : valeur localisatrice", "truefalse", 3,
    "Paralysie du nerf abducens (VI) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Diplopie", "Œil"],
    "Localisation",
    "Le VI, au long trajet intracrânien (bord de la pointe du rocher, sinus caverneux), peut être atteint à distance de la lésion : une hypertension intracrânienne ou une hypotension du LCS après ponction lombaire peuvent le léser, sans valeur localisatrice de la lésion causale. Devant un VI, chercher un œdème papillaire.",
    CEN, saisie=vrai_faux("V Faible valeur localisatrice | Forte valeur localisatrice", "V HTIC : cause possible | HTIC : cause exclue", "V Après ponction lombaire possible | Exclu après ponction lombaire")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("dipl-u2-tet1", "102-06", "signes", "Position vicieuse de la tête", "match", 3,
    "Associer chaque paralysie oculomotrice à son attitude de la tête.",
    ["Appariement"],
    ["Diplopie", "Torticolis"],
    "Compensation",
    "La position vicieuse de la tête place les yeux dans le champ d’action du muscle sain, hors du champ d’action du muscle paralysé. VI : tête tournée vers le côté paralysé (défaut d’abduction). IV : tête inclinée vers l’épaule opposée, menton abaissé (oblique supérieur). III complet : ptosis, œil en divergence (action conservée du droit latéral), limitation de l’adduction, menton relevé si ptosis.",
    COUF, saisie=appariement(("VI", "Rotation vers le côté atteint"), ("IV", "Inclinaison vers l’épaule opposée"), ("III complet", "Menton relevé avec ptosis"))))
C(Carte("dipl-u2-duc1", "102-04", "signes", "Ductions et vergences", "unique", 2,
    "Mouvement simultané des deux yeux en sens opposé, par exemple convergence ?",
    ["Vergence"],
    ["Oculomotricité", "Binoculaire"],
    "Définitions",
    "Duction : mouvement d’un seul œil (abduction, adduction, élévation, abaissement). Version : mouvement conjugué des deux yeux dans le même sens. Vergence : mouvement des deux yeux en sens opposé (convergence avec accommodation et myosis pour la vision de près, divergence).",
    COUF, saisie=unique("+Vergence", "Duction", "Version", "Poursuite")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("dipl-w2-img1", "102-12", "imagerie", "Imagerie d’une diplopie aiguë", "match", 3,
    "Associer chaque diplopie aiguë à l’imagerie urgente.",
    ["Appariement"],
    ["Diplopie", "Urgence"],
    "Indications",
    "Diplopie aiguë : imagerie en urgence, de préférence IRM avec séquences angiographiques. III avec mydriase : anévrisme de la communicante postérieure jusqu’à preuve du contraire (angio-IRM ou angioscanner). Traumatisme : scanner orbitaire à la recherche d’une fracture du plancher avec incarcération du muscle droit inférieur. Imagerie aussi chez le sujet jeune sans facteur de risque vasculaire.",
    COUF, saisie=appariement(("III avec mydriase", "Angio-IRM ou angioscanner"), ("Traumatisme orbitaire", "Scanner orbitaire"), ("VI isolé chez un jeune", "IRM cérébrale"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("dipl-x2-act1", "102-14", "signes", "Diplopie et maladie de Horton", "unique", 2,
    "Diplopie chez un sujet âgé avec céphalées temporales : risque ?",
    ["Cécité imminente"],
    ["Œil", "Céphalée"],
    "Urgence",
    "Une diplopie au cours d’une artérite à cellules géantes annonce un risque de cécité imminente : corticothérapie en urgence sans attendre la biopsie ou l’imagerie des artères temporales.",
    CEN, saisie=unique("+Cécité imminente", "Hémorragie méningée", "Exophtalmie maligne", "Décollement de rétine")))
C(Carte("dipl-x2-plan1", "102-14", "signes", "Diplopie après traumatisme orbitaire", "truefalse", 2,
    "Diplopie après fracture du plancher orbitaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Traumatisme"],
    "Signes associés",
    "Fracture du plancher orbitaire : diplopie verticale par incarcération du muscle droit inférieur (atteinte restrictive, limitation de l’élévation), hypoesthésie du territoire du nerf infraorbitaire, énophtalmie.",
    COUF, saisie=vrai_faux("V Diplopie verticale | Diplopie horizontale pure", "V Hypoesthésie infraorbitaire | Hypoesthésie du menton", "V Atteinte restrictive | Paralysie du III")))

# --- couverture 2026-12 (vague 35) ---

# --- couverture 2026-12 (vague 36) ---
C(Carte("dipl-d3-vi1", "102-09", "etiologies", "Paralysie du VI : causes", "multiple", 2,
    "Paralysie du VI : causes possibles ?",
    ["Hypertension intracrânienne", "Méningite", "Diabète"],
    ["Diplopie", "Nerf"],
    "Causes",
    "Le VI a un long trajet intracrânien : il peut être atteint à distance de la lésion (faible valeur localisatrice) : hypertension intracrânienne (chercher un œdème papillaire), hypotension après ponction lombaire, une méningite, lésion du bord de la pointe du rocher (Gradenigo), dans le sinus caverneux, ischémie microvasculaire (diabète).",
    CEN, saisie=multiple("+Hypertension intracrânienne", "+Méningite", "+Diabète", "Myasthénie oculaire isolée", "Glaucome chronique")))
C(Carte("dipl-d3-iii1", "102-08", "signes", "III ischémique", "unique", 3,
    "Paralysie du III ischémique du diabétique : pupille ?",
    ["Souvent épargnée"],
    ["Diabète", "Pupille"],
    "Pupille",
    "Paralysie du III : ptosis, œil en abduction, déficit d’élévation, d’abaissement et d’adduction, mydriase aréflexique ; les fibres pupillaires périphériques sont atteintes précocement par une compression (anévrisme : angio-IRM ou angioscanner en urgence) ; le III ischémique (diabète) épargne souvent la pupille.",
    COUF, saisie=unique("+Souvent épargnée", "Mydriase aréflexique précoce", "Myosis serré", "Anisocorie inversée")))
C(Carte("dipl-d3-cov1", "102-05", "signes", "Cover test", "unique", 2,
    "Cover test : œil qui bouge pour fixer quand on cache l’autre ?",
    ["Tropie"],
    ["Strabisme", "Examen"],
    "Interprétation",
    "Tropie : déviation permanente des axes visuels, la tropie est manifeste au cover test : l’œil dévié bouge pour fixer quand on cache l’autre ; phorie : déviation latente, révélée par l’occlusion alternée (cover-uncover) ; paralysie du IV : hypertropie avec une inclinaison compensatrice de la tête.",
    COUF, saisie=unique("+Tropie", "Phorie", "Orthophorie", "Nystagmus")))

# --- couverture 2026-12 (vague 37) ---

# --- couverture 2026-12 (vague 39) ---
C(Carte("dipl-g3-mono1", "102-13", "signes", "Diplopie : monoculaire ou binoculaire", "truefalse", 2,
    "Diplopie monoculaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Vision double"],
    "Distinction",
    "Diplopie monoculaire : persiste à l’occlusion de l’œil sain, disparaît à l’occlusion de l’œil atteint ; cause ophtalmologique (cataracte, astigmatisme, kératocône, luxation du cristallin) ; amélioration au trou sténopéique ; diplopie binoculaire : disparaît à l’occlusion de l’un ou l’autre œil (paralysie oculomotrice, cause neurologique).",
    COUF, saisie=vrai_faux("V Persiste à l’occlusion de l’autre œil | Disparaît à l’occlusion de l’autre œil", "V Améliorée par le trou sténopéique | Aggravée par le trou sténopéique", "F Origine neurologique habituelle | Origine ophtalmologique habituelle")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("dipl-h3-duc1", "102-04", "signes", "Ductions et vergences", "match", 2,
    "Associer chaque mouvement oculaire à sa définition",
    ["Appariement"],
    ["Œil", "Muscles"],
    "Définitions",
    "Ductions (un œil) : abduction, adduction, élévation, abaissement ; versions : mouvement conjugué des deux yeux dans la même direction ; vergences : mouvement disjoint des deux yeux en sens opposé (convergence, divergence).",
    COUF, saisie=appariement(("Abduction", "Un œil en dehors"), ("Adduction", "Un œil en dedans"), ("Version", "Deux yeux dans la même direction"), ("Divergence", "Deux yeux en sens opposé, vers l’extérieur"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("dipl-i3-vi1", "102-09", "signes", "Paralysie du VI : valeur localisatrice", "truefalse", 3,
    "Paralysie du VI : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Nerf"],
    "VI",
    "Le VI a un long trajet intracrânien (le long du clivus, bord de la pointe du rocher, sinus caverneux) : il peut être atteint à distance de la lésion (faible valeur localisatrice), notamment par hypertension intracrânienne (atteinte parfois bilatérale : chercher un œdème papillaire) ; causes : ischémie microvasculaire, tumeur, traumatisme.",
    CEN, saisie=vrai_faux("V Faible valeur localisatrice | Forte valeur localisatrice", "V Atteinte possible par HTIC | Atteinte exclue en cas d’HTIC", "F Trajet intracrânien court | Trajet intracrânien long")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("dipl-j3-hort1", "102-14", "signes", "Diplopie : signes associés", "match", 3,
    "Associer chaque contexte de diplopie à sa conduite",
    ["Appariement"],
    ["Œil", "Vision double"],
    "Étiologie",
    "Une diplopie au cours d’une artérite à cellules géantes (céphalées, syndrome inflammatoire évoque une maladie de Horton) annonce un risque de cécité imminente : corticothérapie à forte dose sans attendre la biopsie, imagerie des artères temporales ; après traumatisme, diplopie verticale par incarcération du muscle droit inférieur (limitation de l’élévation) : chirurgie urgente si incarcération, urgence chirurgicale chez l’enfant ; mydriase douloureuse : anévrisme.",
    COUF, saisie=appariement(("Diplopie avec céphalées et VS élevée après 50 ans", "Corticothérapie sans attendre la biopsie"), ("Diplopie verticale après coup de poing", "Recherche d’incarcération du droit inférieur"), ("Diplopie avec mydriase et céphalée brutale", "Angioscanner en urgence"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("dipl-n3-vi1", "102-09", "signes", "Paralysie du VI : localisation", "truefalse", 2,
    "Atteinte du VI : valeur localisatrice et causes, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerf", "Œil"],
    "VI",
    "Le VI a un long trajet intracrânien : il peut être atteint à distance de la lésion (faible valeur localisatrice), notamment par hypertension intracrânienne (chercher un œdème papillaire) ; autres causes : ischémie microvasculaire (diabète), lésion du bord de la pointe du rocher (syndrome de Gradenigo après otite), atteinte dans le sinus caverneux, méningite, tumeur du tronc.",
    COUF, saisie=vrai_faux("V HTIC : œdème papillaire à rechercher | HTIC : fond d’œil inutile", "V Ischémie microvasculaire du diabétique | Atteinte de cause tumorale obligée", "F Forte valeur localisatrice | Faible valeur localisatrice")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("dipl-t3-iii1", "102-06", "signes", "Paralysie du III : muscles épargnés", "multiple", 2,
    "Paralysie complète du III : muscles oculomoteurs dont l’action est conservée ?",
    ["Droit latéral", "Oblique supérieur"],
    ["Œil", "Nerfs"],
    "Muscles",
    "Paralysie complète du III : ptosis, mydriase aréactive, œil en abduction et légère infraduction par action conservée du droit latéral (VI) et de l’oblique supérieur (IV) ; la position vicieuse de la tête place les yeux hors du champ d’action du muscle paralysé, pour placer les yeux dans le champ d’action du muscle sain.",
    COUF, saisie=multiple("+Droit latéral", "+Oblique supérieur", "Droit médial", "Releveur de la paupière")))
C(Carte("dipl-t3-htic1", "102-07", "signes", "VI et HTIC", "unique", 2,
    "Paralysie du VI au cours d’une hypertension intracrânienne : valeur localisatrice ?",
    ["Lésion de siège non précisable"],
    ["Œil", "Pression"],
    "Valeur",
    "Paralysie du VI : limitation de l’abduction, diplopie horizontale maximale dans le regard du côté paralysé, l’œil controlatéral suit normalement en adduction ; tête tournée du côté paralysé ; dans l’hypertension intracrânienne elle est sans valeur localisatrice (atteinte par étirement du nerf).",
    CEN, saisie=unique("+Lésion de siège non précisable", "Lésion du tronc cérébral", "Lésion du sinus caverneux", "Lésion orbitaire")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-102-01", "102-08", "signes", "Paralysie du III", "unique", 5,
    "III complet : position de l’œil au repos ?",
    ["En dehors et en bas"],
    ["Ptosis", "Droit latéral et oblique supérieur seuls"],
    "Sémiologie",
    "Restent actifs le VI (dehors) et le IV (bas) : œil en abduction et légèrement abaissé.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+En dehors et en bas", "En dedans et en haut", "Centré", "En haut")))
C(Carte("v70-102-02", "102-10", "biologie", "Myasthénie", "unique", 5,
    "Myasthénie sans anti-récepteur de l’acétylcholine : quel autre anticorps doser ?",
    ["Anti-MuSK"],
    ["Atteinte bulbaire", "Femme jeune"],
    "Biologie",
    "Les anti-MuSK sont trouvés chez une partie des séronégatifs, avec atteinte bulbaire et amyotrophie.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Anti-MuSK", "Anti-Hu", "Anti-GM1", "Anti-AQP4")))
C(Carte("v70-102-03", "102-11", "complications", "III aigu", "unique", 5,
    "III douloureux par anévrisme non traité : quel risque immédiat ?",
    ["Hémorragie méningée"],
    ["Fissuration", "Mortalité élevée"],
    "Complication",
    "La paralysie précède la rupture de quelques heures ou jours : transfert neurochirurgical.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Hémorragie méningée", "Thrombose carotidienne", "Méningite", "Épilepsie")))
C(Carte("v70-102-04", "102-11", "etiologies", "III aigu", "unique", 5,
    "Céphalée brutale, III et baisse visuelle bitemporale : urgence endocrinienne ?",
    ["Apoplexie pituitaire"],
    ["Adénome nécrosé", "Hydrocortisone immédiate"],
    "Étiologie",
    "La nécrose hémorragique d’un adénome comprime chiasma et nerfs oculomoteurs : hydrocortisone puis chirurgie.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Apoplexie pituitaire", "Insuffisance surrénalienne lente", "Thyrotoxicose", "Hypercalcémie")))
C(Carte("v70-102-05", "102-11", "imagerie", "III aigu", "unique", 5,
    "III aigu, angioscanner normal mais suspicion forte : examen suivant ?",
    ["Artériographie"],
    ["Petit anévrisme", "Référence"],
    "Exploration",
    "L’artériographie numérisée reste la référence pour les petits anévrismes.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Artériographie", "EEG", "Échographie orbitaire", "Ponction du vitré")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-102-06", "102-02", "signes", "Diplopie", "unique", 4,
    "Diplopie monoculaire : quel test la corrige au lit du malade ?",
    ["Trou sténopéique"],
    ["Cause optique", "Un œil caché"],
    "Exploration",
    "Le trou sténopéique supprime le flou d’origine réfractive.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Trou sténopéique", "Test du glaçon", "Test de Lancaster", "Verre rouge")))
C(Carte("v70-102-07", "102-10", "signes", "Diplopie", "unique", 4,
    "Myasthénie : que deviennent les pupilles ?",
    ["Toujours normales"],
    ["Muscles striés", "III différent"],
    "Sémiologie",
    "Pas d’atteinte pupillaire : muscle lisse épargné.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Toujours normales", "En mydriase", "En myosis serré", "Dilatées d’un côté")))
C(Carte("v70-102-08", "102-10", "imagerie", "Diplopie", "unique", 4,
    "Myasthénie confirmée : quelle imagerie du thorax demander ?",
    ["Scanner du médiastin"],
    ["Thymome", "Hyperplasie"],
    "Repère",
    "Thymome dans 10-15 % des cas.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Scanner du médiastin", "Coronarographie", "Radiographie du gril costal", "Scintigraphie pulmonaire")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-102-09", "102-08", "mecanismes", "Nerf III", "unique", 4,
    "Quel nerf crânien relève la paupière supérieure ?",
    ["III"],
    ["Muscle releveur", "Ptosis si lésion"],
    "Anatomie",
    "Le III ouvre l’œil, le VII le ferme.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+III", "IV", "VI", "VII")))
C(Carte("v70-102-10", "102-10", "signes", "Myasthénie", "unique", 5,
    "Quelle manœuvre fatigue la paupière d’un myasthénique ?",
    ["Regarder longtemps en haut"],
    ["Une minute", "Chute progressive"],
    "Geste",
    "Le ptosis s’accentue en 30 à 60 secondes de regard vers le haut.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Regarder longtemps en haut", "Fermer un œil", "Lire de près", "Tourner la tête")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-102-11", "102-02", "signes", "Diplopie", "unique", 6,
    "Diplopie binoculaire : quel réflexe adopte le malade ?",
    ["Il ferme un œil"],
    ["Vision simple aussitôt", "Attitude compensatrice de la tête"],
    "Sémiologie",
    "Une torsion de la tête compense certaines paralysies.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Il ferme un œil", "Il cligne des deux", "Il porte des lunettes noires", "Il lève les yeux")))
C(Carte("v70-102-12", "102-10", "signes", "Myasthénie", "unique", 6,
    "Myasthénie oculaire : quel signe accompagne souvent la diplopie ?",
    ["Ptosis"],
    ["Asymétrique", "Aggravé par la fatigue"],
    "Sémiologie",
    "Il s’améliore au froid et après le repos.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Ptosis", "Rétraction palpébrale", "Mydriase", "Nystagmus")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-102-13", "102-06", "signes", "Paralysie oculomotrice", "unique", 7,
    "Paralysie du VI : dans quelle direction la diplopie s’aggrave-t-elle ?",
    ["Vers le côté atteint"],
    ["Horizontale", "Tête tournée"],
    "Sémiologie",
    "Le malade tourne la tête du côté paralysé pour compenser.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Vers le côté atteint", "Vers le haut", "Vers le côté sain", "En haut et dedans")))
C(Carte("v70-102-14", "102-08", "signes", "Paralysie du III", "unique", 7,
    "III complet : pourquoi le patient voit-il rarement double ?",
    ["Le ptosis masque l’œil"],
    ["Paupière tombée", "Diplopie si on la relève"],
    "Sémiologie",
    "Relever la paupière pour faire apparaître la diplopie.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Le ptosis masque l’œil", "La pupille se ferme", "L’œil est aveugle", "Le cerveau supprime l’image")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-102-15", "102-02", "mecanismes", "Diplopie", "unique", 6,
    "Le strabisme de l’enfant ne donne pas de vision double : pourquoi ?",
    ["Neutralisation d’une image"],
    ["Suppression corticale", "Risque d’amblyopie"],
    "Mécanisme",
    "Traitement : occlusion du bon œil.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Neutralisation d’une image", "Rétine immature", "Cristallin opaque", "Pupille fixe")))
C(Carte("v70-102-16", "102-10", "complications", "Myasthénie", "unique", 7,
    "Myasthénie oculaire : quel délai pour redouter une généralisation ?",
    ["2 ans"],
    ["Une fois sur deux", "Surveiller la déglutition"],
    "Échéance",
    "Passé ce délai, elle reste souvent localisée.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+2 ans", "3 jours", "15 ans", "10 ans")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-102-17", "102-11", "signes", "Diplopie", "unique", 7,
    "Paralysie du III « extrinsèque pure », pupille normale : quelle cause fréquente ?",
    ["Diabète"],
    ["Microangiopathie du nerf", "Douleur périorbitaire possible"],
    "Sémiologie",
    "Récupération en trois mois.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Diabète", "Hypertension intracrânienne", "Botulisme", "Sarcoïdose")))
C(Carte("v70-102-18", "102-11", "mecanismes", "Diplopie", "unique", 7,
    "III et hémiplégie du côté opposé : où est la lésion ?",
    ["Mésencéphale"],
    ["Syndrome alterne", "Pédoncule cérébral"],
    "Anatomie",
    "Syndrome de Weber.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Mésencéphale", "Bulbe", "Thalamus", "Moelle cervicale")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-102-19", "102-11", "sante-publique", "Diplopie", "unique", 7,
    "Paralysie du III avec mydriase : où hospitaliser ?",
    ["Centre avec neurochirurgie"],
    ["Transfert médicalisé", "Anévrisme à traiter vite"],
    "Santé publique",
    "Pas de retour à domicile.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Centre avec neurochirurgie", "Service de rééducation", "Médecine d’aval", "Ophtalmologie de ville")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-102-20", "102-03", "signes", "Diplopie", "unique", 7,
    "Diplopie : dans quelle direction l’écart des images augmente-t-il ?",
    ["Champ du muscle paralysé"],
    ["Verre rouge", "Tête tournée pour compenser"],
    "Sémiologie",
    "Droit latéral : regard en dehors.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Champ du muscle paralysé", "Direction opposée", "Regard droit devant", "Toujours de près")))
C(Carte("v70-102-21", "102-05", "signes", "Diplopie", "unique", 7,
    "Œil dévié en dedans, manifeste : quel terme ?",
    ["Ésotropie"],
    ["Strabisme convergent", "VI ou nourrisson"],
    "Sémiologie",
    "Exotropie : divergent.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Ésotropie", "Exotropie", "Hypertropie", "Ésophorie")))
C(Carte("v70-102-22", "102-12", "signes", "Diplopie", "unique", 7,
    "Diplopie, douleur de l’orbite et V1 atteint chez un diabétique fébrile : quelle cause ?",
    ["Mucormycose"],
    ["Acidocétose", "Escarre du palais"],
    "Sémiologie",
    "Amphotéricine et chirurgie.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Mucormycose", "Myasthénie", "Actinomycose", "Migraine")))
C(Carte("v71-102-01", "102-07", "mecanismes", "Muscle du VI", "unique", 3,
    "Quel muscle le nerf abducens commande-t-il ?",
    ["Droit latéral"],
    ["Regard en dehors", "Diplopie horizontale"],
    "Muscle",
    "« L6 O4 reste au 3 » : latéral au VI, oblique supérieur au IV, le reste au III.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Droit latéral", "Droit médial", "Oblique supérieur", "Releveur de la paupière")))
C(Carte("v71-102-02", "102-07", "signes", "VI sans adresse", "unique", 6,
    "Hypertension intracrânienne et paralysie du VI : que dit-elle du siège de la lésion ?",
    ["Rien"],
    ["Nerf long, étiré", "Faux signe de localisation"],
    "Valeur",
    "Son long trajet le rend sensible à toute hausse de pression.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Rien", "Tumeur du pont", "Lésion du même côté", "Lésion du sinus caverneux")))
C(Carte("v71-102-03", "102-07", "signes", "Œil qui louche", "unique", 5,
    "Quelle déviation de l’œil provoque la perte du droit latéral ?",
    ["Ésotropie"],
    ["Strabisme convergent", "Droit médial sans opposant"],
    "Déviation",
    "Le patient tourne la tête du côté paralysé pour ne plus voir double.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Ésotropie", "Exotropie", "Hypertropie", "Hypotropie")))
C(Carte("v71-102-04", "102-13", "signes", "Double d’un seul œil", "unique", 4,
    "Voir double d’un seul œil : quelle origine en cause ?",
    ["Réfractive"],
    ["Astigmatisme ou cataracte", "Trou sténopéique"],
    "Origine",
    "Aucune IRM n’est nécessaire dans ce cas.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Réfractive", "Neurologique", "Musculaire", "Vasculaire")))
C(Carte("v71-102-05", "102-10", "signes", "Le soir, tout double", "unique", 3,
    "Quelle évolution d’une diplopie oriente vers une myasthénie ?",
    ["Fluctuante, aggravée le soir"],
    ["Mieux après repos", "Ptosis changeant"],
    "Évolution",
    "Le test au glaçon améliore parfois la paupière.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Fluctuante, aggravée le soir", "Fixe depuis l’enfance", "Brutale et définitive", "Matinale puis résolutive")))
C(Carte("v71-102-06", "102-10", "biologie", "Deuxième anticorps", "unique", 6,
    "Myasthénie généralisée, anti-RACh absents : quel anticorps demander ensuite ?",
    ["Anti-MuSK"],
    ["Atteinte bulbaire marquée", "Femme jeune"],
    "Anticorps",
    "Cette forme répond mal à la pyridostigmine.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Anti-MuSK", "Anti-GAD", "Anti-Hu", "Anti-Ro")))
C(Carte("v71-102-07", "102-10", "signes", "Pupille épargnée", "unique", 3,
    "Ptosis et diplopie avec pupilles normales : quelle maladie de la jonction évoquer ?",
    ["Myasthénie"],
    ["Muscles striés seuls", "Fatigabilité"],
    "Maladie",
    "Une mydriase ferait chercher une autre cause.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Myasthénie", "Botulisme", "Syndrome de Horner", "Anévrisme carotidien")))
C(Carte("v71-102-08", "102-10", "imagerie", "Glande derrière le sternum", "unique", 3,
    "Myasthénie : quel organe examiner au scanner du médiastin ?",
    ["Thymus"],
    ["Tumeur dans 10 à 15 % des cas", "Ablation discutée"],
    "Organe",
    "Retirer la glande peut aider même sans tumeur chez le jeune.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Thymus", "Thyroïde", "Œsophage", "Aorte")))
C(Carte("v71-102-09", "102-10", "signes", "Yeux au plafond", "unique", 4,
    "Quelle épreuve d’une minute démasque un ptosis myasthénique ?",
    ["Regarder longtemps en haut"],
    ["Paupière qui descend peu à peu", "Repos correcteur"],
    "Épreuve",
    "On chronomètre la chute de la paupière.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Regarder longtemps en haut", "Fermer un œil", "Lire de très près", "Tirer la langue")))
C(Carte("v71-102-10", "102-12", "germes", "Un champignon qui dévore", "unique", 3,
    "Diabète déséquilibré, sinusite nécrosante, vision double : quelle infection ?",
    ["Mucormycose"],
    ["Escarre noire du palais", "Chirurgie et amphotéricine B"],
    "Infection",
    "Une escarre noire du palais est évocatrice.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Mucormycose", "Candidose", "Cryptococcose", "Aspergillome")))
C(Carte("v71-102-11", "102-03", "signes", "Le muscle qui en fait trop", "unique", 3,
    "Paralysie du droit latéral droit : comment le droit médial gauche apparaît-il au Lancaster ?",
    ["Hyperaction"],
    ["Loi de Hering", "Schéma le plus grand"],
    "Aspect",
    "La loi de Hering l’explique.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Hyperaction", "Paralysie", "Contracture fixée", "Aspect normal")))
C(Carte("v71-102-12", "102-03", "signes", "Là où le muscle devrait tirer", "unique", 2,
    "Vision double : dans quel regard la séparation des images est-elle maximale ?",
    ["Champ du muscle paralysé"],
    ["Tête tournée pour compenser", "Images qui s’éloignent"],
    "Direction",
    "Le patient tourne la tête pour l’éviter.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Champ du muscle paralysé", "Regard opposé au muscle atteint", "Regard au loin, tout droit", "Yeux fermés")))
C(Carte("v71-102-13", "102-10", "biologie", "Un dosage qui manque", "unique", 2,
    "Que montre souvent le dosage des anti-RACh dans une myasthénie purement oculaire ?",
    ["Parfois négatifs"],
    ["Une fois sur deux environ", "EMG utile"],
    "Résultat",
    "Leur absence n’exclut donc pas le diagnostic.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Parfois négatifs", "Positifs neuf fois sur dix", "Remplacés par des anti-GM1", "Présents dans le seul LCR")))
C(Carte("v71-102-14", "102-10", "signes", "Un muscle épargné", "unique", 1,
    "Ptosis variable : quel aspect des pupilles plaide pour une atteinte de la jonction neuromusculaire ?",
    ["Toujours normales"],
    ["Muscle lisse épargné", "Diplopie variable"],
    "Aspect",
    "Une mydriase ferait chercher une atteinte du III.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Toujours normales", "En myosis bilatéral", "En mydriase aréactive", "Inégales d’un jour à l’autre")))
C(Carte("v71-102-15", "102-10", "imagerie", "Chercher la tumeur", "unique", 1,
    "Anti-RACh positifs : quel examen complète aussitôt le bilan ?",
    ["Scanner du médiastin"],
    ["Loge antérieure", "Dix pour cent des malades"],
    "Examen",
    "Un thymome se cherche chez tous les patients.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Scanner du médiastin", "IRM cérébrale", "Ponction lombaire", "Scintigraphie osseuse")))
C(Carte("v71-102-16", "102-10", "seuils", "Le recul qui rassure", "unique", 2,
    "Quel recul rassure devant une myasthénie restée limitée aux yeux ?",
    ["2 ans"],
    ["Risque maximal au début", "Forme oculaire pure"],
    "Délai",
    "La grande majorité des généralisations surviennent dans cette période.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+2 ans", "1 mois", "10 ans", "6 semaines")))
C(Carte("v71-102-17", "102-10", "maladies", "Fatigue à l’effort", "unique", 1,
    "Faiblesse qui augmente à l’effort et cède au repos : quelle maladie ?",
    ["Myasthénie"],
    ["Réflexes conservés", "Sensibilité intacte"],
    "Maladie",
    "Des anticorps bloquent la jonction neuromusculaire.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Myasthénie", "Sclérose en plaques", "Syndrome de Guillain-Barré", "Sclérose latérale amyotrophique")))
C(Carte("v71-102-18", "102-10", "mecanismes", "Une glande à surveiller", "unique", 1,
    "Quel organe retire-t-on parfois pour améliorer une myasthénie ?",
    ["Thymus"],
    ["Médiastin antérieur", "Hyperplasie ou tumeur"],
    "Organe",
    "L’ablation est systématique en cas de tumeur.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Thymus", "Rate", "Thyroïde", "Parathyroïdes")))
C(Carte("v71-102-19", "102-05", "signes", "L’œil qui part en dehors", "unique", 1,
    "Strabisme divergent manifeste : quel terme ?",
    ["Exotropie"],
    ["Test de l’écran unilatéral", "Atteinte possible du III"],
    "Terme",
    "Le préfixe indique la direction de l’œil dévié.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Exotropie", "Ésophorie", "Hypertropie", "Énophtalmie")))
C(Carte("v71-102-20", "102-05", "signes", "Visible sans test", "unique", 2,
    "Que désigne le suffixe d’exotropie et d’ésotropie ?",
    ["Déviation oculaire permanente"],
    ["Strabisme manifeste", "Contrairement à la phorie"],
    "Sens",
    "La phorie, elle, est latente et compensée par la fusion.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Déviation oculaire permanente", "Baisse de vision monoculaire", "Mouvement rapide involontaire", "Paralysie de la paupière")))
C(Carte("v71-102-21", "102-05", "signes", "Caché par la fusion", "unique", 2,
    "Œil qui se redresse quand on retire le cache : quelle anomalie ?",
    ["Phorie"],
    ["Fusion conservée", "Fatigue visuelle"],
    "Anomalie",
    "La fusion la compense, d’où l’absence de diplopie.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Phorie", "Tropie", "Amblyopie", "Ptosis")))
C(Carte("v71-102-22", "102-05", "etiologies", "La tête penchée", "unique", 2,
    "Muscle oblique supérieur faible : quel nerf est touché ?",
    ["Paralysie du IV"],
    ["Diplopie verticale", "Gêne en descendant l’escalier"],
    "Cause",
    "La tête s’incline du côté opposé à la lésion.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Paralysie du IV", "Paralysie du VI", "Paralysie du VII", "Paralysie du V")))
C(Carte("v71-102-23", "102-05", "signes", "Le test de l’écran", "unique", 1,
    "Œil qui se recentre quand on masque son voisin : que révèle ce mouvement ?",
    ["Tropie"],
    ["Déviation manifeste", "Reprise de fixation"],
    "Anomalie",
    "Dans la phorie, c’est l’œil caché qui bouge au retrait.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Tropie", "Phorie", "Mydriase", "Nystagmus")))
C(Carte("v71-102-24", "102-05", "signes", "Vers le nez", "unique", 1,
    "Strabisme convergent manifeste : quel terme savant ?",
    ["Ésotropie"],
    ["Le plus fréquent chez le nourrisson", "Hypermétropie"],
    "Terme",
    "La forme précoce apparaît avant six mois.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Ésotropie", "Exophorie", "Hypotropie", "Exophtalmie")))
C(Carte("v71-102-25", "102-06", "signes", "Il penche la tête sur les photos", "unique", 3,
    "Muscle oblique supérieur droit paralysé : de quel côté le patient penche-t-il la tête ?",
    ["Vers la gauche"],
    ["Diplopie verticale à la descente d’escalier", "Signe de Bielschowsky"],
    "Côté",
    "Pencher de l’autre côté aggrave la diplopie : signe de Bielschowsky.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Vers la gauche", "Vers la droite", "Vers l’arrière", "Vers le bas")))
C(Carte("v71-102-26", "102-06", "signes", "Où les deux images s’éloignent", "unique", 2,
    "Droit latéral paralysé : dans quel regard les deux images s’écartent-elles le plus ?",
    ["Vers le côté atteint"],
    ["Diplopie horizontale", "Convergence de l’œil"],
    "Direction",
    "Le patient tourne la tête pour ne pas voir double.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Vers le côté atteint", "Vers le côté sain", "Vers le haut", "Vers le bas")))
C(Carte("v71-102-27", "102-08", "etiologies", "Une urgence dans la pupille", "unique", 2,
    "III douloureux avec pupille dilatée : quelle lésion vasculaire craindre ?",
    ["Anévrisme carotido-communicant"],
    ["Angioscanner en urgence", "Risque d’hémorragie méningée"],
    "Lésion",
    "Il siège à la jonction de la carotide interne et de la communicante postérieure.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Anévrisme carotido-communicant", "Thrombose du sinus latéral", "Dissection vertébrale", "Occlusion sylvienne")))
C(Carte("v71-102-28", "102-08", "signes", "Ce que dit la pupille", "unique", 1,
    "Fibres parasympathiques du III lésées : quel aspect de la pupille ?",
    ["Mydriase aréflexique"],
    ["Accommodation perdue", "Muscles du globe parfois épargnés"],
    "Signe",
    "Un collyre atropinique peut donner le même aspect.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Mydriase aréflexique", "Myosis serré", "Anisocorie à l’obscurité seule", "Pupille d’Argyll Robertson")))
C(Carte("v71-102-29", "102-08", "mecanismes", "L’anatomie explique la pupille", "unique", 3,
    "Disposition du III : qu’est-ce qui est exposé en premier à une compression ?",
    ["Fibres parasympathiques périphériques"],
    ["Commandent le sphincter irien", "Dos du nerf"],
    "Structure",
    "L’ischémie touche au contraire le centre du nerf.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Fibres parasympathiques périphériques", "Fibres motrices centrales", "Vasa nervorum profonds", "Noyau du tronc cérébral")))
C(Carte("v71-102-30", "102-08", "signes", "Le III du diabétique", "unique", 2,
    "Microangiopathie du III chez un diabétique : comment est la pupille ?",
    ["Souvent épargnée"],
    ["Récupération en trois mois", "Douleur possible"],
    "Pupille",
    "Une imagerie reste nécessaire au moindre doute.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Souvent épargnée", "Dilatée et fixe", "En tête d’épingle", "Déformée en goutte")))
C(Carte("v71-102-31", "102-08", "signes", "Sous la paupière", "unique", 2,
    "Droit latéral et oblique supérieur seuls actifs : où regarde l’œil ?",
    ["En dehors et en bas"],
    ["Ptosis complet", "VI et IV intacts"],
    "Position",
    "On teste le IV en cherchant une intorsion vers le bas.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+En dehors et en bas", "En dedans et en haut", "En haut et en dehors", "Droit devant")))
C(Carte("v71-102-32", "102-08", "mecanismes", "Pas de vision double", "unique", 2,
    "III complet : pourquoi la diplopie manque-t-elle souvent ?",
    ["Le ptosis masque l’œil"],
    ["À démasquer à l’examen", "Fermeture totale"],
    "Explication",
    "Il faut soulever la paupière pour tester l’oculomotricité.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Le ptosis masque l’œil", "La rétine est lésée", "Le cortex compense en une heure", "Le VI prend le relais")))
C(Carte("v71-102-33", "102-11", "maladies", "Pupille large, œil fermé", "unique", 1,
    "Ptosis, pupille large et douleur soudaine : quelle lésion artérielle éliminer ?",
    ["Anévrisme carotido-communicant"],
    ["Compression du III", "Angioscanner urgent"],
    "Lésion",
    "L’artère communicante postérieure longe le nerf.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Anévrisme carotido-communicant", "Dissection vertébrale", "Fistule durale", "Sténose carotidienne")))
C(Carte("v71-102-34", "102-11", "complications", "La menace", "unique", 1,
    "Anévrisme qui comprime le III : quelle catastrophe menace dans les heures ?",
    ["Hémorragie méningée"],
    ["Rupture", "Céphalée en coup de tonnerre"],
    "Complication",
    "La mortalité approche un tiers des cas.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Hémorragie méningée", "Méningite bactérienne", "Décollement de rétine", "Hydrocéphalie congénitale")))
C(Carte("v71-102-35", "102-11", "maladies", "Une hypophyse qui saigne", "unique", 2,
    "Coup de tonnerre, ophtalmoplégie, hémianopsie bitemporale : quel diagnostic ?",
    ["Apoplexie pituitaire"],
    ["Hydrocortisone immédiate", "Macroadénome"],
    "Diagnostic",
    "L’insuffisance corticotrope aiguë met en jeu le pronostic vital.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Apoplexie pituitaire", "Migraine ophtalmique", "Névralgie du V", "Craniopharyngiome stable")))
C(Carte("v71-102-36", "102-11", "imagerie", "Le dernier recours", "unique", 3,
    "III douloureux, angioscanner et angio-IRM négatifs : quel examen reste-t-il ?",
    ["Artériographie"],
    ["Cathéter fémoral ou radial", "Référence"],
    "Examen",
    "Un anévrisme de moins de 3 mm peut échapper au scanner.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Artériographie", "Doppler cervical", "Scintigraphie cérébrale", "Potentiels évoqués")))
C(Carte("v71-102-37", "102-11", "etiologies", "La pupille est épargnée", "unique", 1,
    "Ptosis et diplopie, pupille normale chez un hypertendu : quelle cause banale ?",
    ["Diabète"],
    ["Ischémie du nerf", "Régression en trois mois"],
    "Cause",
    "Une surveillance rapprochée de la pupille reste nécessaire.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Diabète", "Anévrisme rompu", "Méningite tuberculeuse", "Sclérodermie")))
C(Carte("v71-102-38", "102-11", "signes", "D’un côté l’œil, de l’autre le corps", "unique", 2,
    "Paupière tombante à droite, hémiplégie gauche : quel étage est lésé ?",
    ["Mésencéphale"],
    ["Pédoncule cérébral", "Syndrome de Weber"],
    "Étage",
    "Le nerf croise le faisceau pyramidal avant sa décussation.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Mésencéphale", "Bulbe", "Moelle cervicale", "Cortex frontal")))
C(Carte("v71-102-39", "102-11", "mecanismes", "Pourquoi cette mydriase d’abord", "unique", 3,
    "III comprimé de l’extérieur : pourquoi la mydriase vient-elle tôt ?",
    ["Fibres pupillomotrices périphériques"],
    ["Surface du nerf", "Vasa nervorum épargnés"],
    "Raison",
    "Le diabète lèse au contraire le centre du nerf.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Fibres pupillomotrices périphériques", "Fibres motrices centrales détruites", "Iris privé de sang", "Rétine décollée")))
C(Carte("v71-102-40", "102-11", "prises-en-charge", "Ne pas attendre", "unique", 2,
    "III douloureux et poche artérielle prête à se rompre : quelle décision ?",
    ["Exclusion de l’anévrisme en urgence"],
    ["Coils ou clip", "Avant la rupture"],
    "Prise en charge",
    "Le traitement endovasculaire est souvent choisi.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Exclusion de l’anévrisme en urgence", "Surveillance par IRM annuelle", "Aspirine au long cours", "Ponction lombaire répétée")))
C(Carte("v71-102-41", "102-11", "prises-en-charge", "Le bon hôpital", "unique", 1,
    "III douloureux avec pupille dilatée : dans quel type d’établissement transférer ?",
    ["Centre avec neurochirurgie"],
    ["Embolisation possible", "Transfert médicalisé"],
    "Lieu",
    "La neuroradiologie interventionnelle doit y être disponible.",
    ("Collège des enseignants de neurologie · Référentiel, item 102", "https://www.cen-neurologie.fr"), saisie=unique("+Centre avec neurochirurgie", "Clinique ophtalmologique", "Hôpital de jour", "Centre de rééducation")))
C(Carte("v71-102-42", "102-14", "prises-en-charge", "Ne pas perdre l’œil", "unique", 1,
    "Vision double récente et tempes douloureuses à 78 ans : que faire aujourd’hui ?",
    ["VS, CRP et corticothérapie urgente"],
    ["Horton jusqu’à preuve du contraire", "Biopsie ensuite"],
    "Conduite",
    "Une diplopie transitoire précède parfois la cécité.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+VS, CRP et corticothérapie urgente", "IRM dans un mois et repos", "Collyre et contrôle annuel", "Prisme et rééducation orthoptique")))
C(Carte("v71-102-43", "102-14", "imagerie", "L’orbite en tranches", "unique", 2,
    "Coup de poing sur l’œil puis vision double : quelle imagerie de l’orbite ?",
    ["Scanner en coupes coronales"],
    ["Plancher", "Muscle incarcéré"],
    "Imagerie",
    "Les fenêtres osseuses et parties molles sont lues.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Scanner en coupes coronales", "IRM en pondération de diffusion", "Radiographie de profil simple", "Écho-Doppler des ophtalmiques")))
C(Carte("v71-102-44", "102-14", "complications", "L’œil en sursis", "unique", 1,
    "Diplopie passagère d’une artérite de Horton : que risque-t-on sans traitement ?",
    ["Cécité imminente"],
    ["Neuropathie ischémique", "Second œil en quelques jours"],
    "Risque",
    "La perte visuelle installée ne récupère presque jamais.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Cécité imminente", "Cataracte rapide", "Glaucome chronique", "Conjonctivite durable")))
C(Carte("v71-102-45", "102-02", "signes", "Un seul œil suffit à voir double", "unique", 2,
    "Dédoublement qui persiste avec l’autre œil fermé : faut-il un scanner cérébral ?",
    ["Non, cause ophtalmologique"],
    ["Cataracte, astigmatisme", "Trou sténopéique"],
    "Réponse",
    "Une cause cérébrale reste exceptionnelle.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Non, cause ophtalmologique", "Oui, en urgence absolue", "Oui, avec angiographie", "Oui, dans la semaine")))
C(Carte("v71-102-46", "102-02", "signes", "Un cache et une question", "unique", 1,
    "« Je vois double » : quel geste simple précise s’il faut les deux yeux ?",
    ["Cacher chaque œil alternativement"],
    ["Occlusion", "Disparition ou persistance"],
    "Geste",
    "Si l’image double disparaît, le trouble est oculomoteur.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Cacher chaque œil alternativement", "Presser le globe oculaire", "Éclairer la pupille longuement", "Faire lire de loin")))
C(Carte("v71-102-47", "102-02", "signes", "Une grimace utile", "unique", 1,
    "Paralysie oculomotrice récente : que fait le patient pour lire sans gêne ?",
    ["Il ferme un œil"],
    ["Occlusion spontanée", "Vision simple retrouvée"],
    "Réflexe",
    "Un cache alterné soulage en attendant le traitement.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Il ferme un œil", "Il éteint la lumière", "Il se rapproche du texte", "Il tourne la page")))
C(Carte("v71-102-48", "102-02", "mecanismes", "Un cerveau qui s’arrange", "unique", 2,
    "Strabisme précoce sans plainte : quel mécanisme cérébral supprime la diplopie ?",
    ["Neutralisation d’une image"],
    ["Plasticité avant 6 ans", "Risque d’amblyopie"],
    "Mécanisme",
    "L’occlusion du bon œil force l’autre à travailler.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Neutralisation d’une image", "Fusion parfaite des images", "Vision dans l’infrarouge", "Rotation du cristallin")))
C(Carte("v71-102-49", "102-04", "signes", "Un œil à la fois", "unique", 2,
    "Un œil est caché, l’autre suit le doigt : comment appelle-t-on ce mouvement ?",
    ["Duction"],
    ["Monoculaire", "Test d’un muscle à la fois"],
    "Terme",
    "Le mouvement conjugué des deux yeux est la version.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Duction", "Version", "Vergence", "Nystagmus")))
C(Carte("v71-102-50", "102-14", "medicaments", "Ne pas perdre un jour", "unique", 1,
    "Diplopie, 77 ans, VS à 95 : que faire avant tout prélèvement artériel ?",
    ["Corticoïdes sans attendre la biopsie"],
    ["Risque de cécité", "Prélèvement dans les deux semaines"],
    "Conduite",
    "L’histologie reste lisible quelques jours sous traitement.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Corticoïdes sans attendre la biopsie", "Aspirine seule jusqu’à la biopsie", "Antibiotique pendant une semaine", "Repos et contrôle de VS")))
C(Carte("v71-102-51", "102-02", "signes", "Un carton et un stylo", "unique", 2,
    "Dédoublement par défaut optique : quel accessoire le fait disparaître ?",
    ["Trou sténopéique"],
    ["Carton percé", "Améliore aussi la myopie"],
    "Accessoire",
    "Il ne corrige pas une atteinte rétinienne.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Trou sténopéique", "Verre rouge", "Lampe à fente", "Abaisse-langue")))
C(Carte("v71-102-52", "102-04", "signes", "Le nez au bout du crayon", "unique", 1,
    "Crayon approché du nez : quel mouvement les deux yeux font-ils ?",
    ["Convergence"],
    ["Droits médiaux", "Myosis associé"],
    "Mouvement",
    "Son insuffisance donne des céphalées de lecture.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Convergence", "Divergence", "Élévation", "Extorsion")))
C(Carte("v71-102-53", "102-07", "mecanismes", "Un nerf très long", "unique", 6,
    "HTIC et diplopie horizontale : que vaut l’atteinte du VI pour localiser la tumeur ?",
    ["Un siège impossible à préciser"],
    ["Long trajet", "« Faux signe de localisation »"],
    "Valeur",
    "Il est étiré à distance par la pression.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 102", "https://www.sfo-online.fr"), saisie=unique("+Un siège impossible à préciser", "Un siège frontal", "Un siège occipital", "Un siège médullaire")))
