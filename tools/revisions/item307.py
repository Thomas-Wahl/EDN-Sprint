"""Item 307 · Tumeurs des os primitives et secondaires."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

COFER = ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr")
INCA = ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr")
ESMO = ("ESMO-EURACAN-GENTURIS-ERN PaedCan · Bone sarcomas guidelines. Ann Oncol 2021;32:1520-36", "https://doi.org/10.1016/j.annonc.2021.08.1995")

LOT = Lot(items=[307], theme={307: "rhumato"}, icone={307: "onco"}, etiquette={307: "Tumeurs osseuses"})
C = LOT.cartes.append

C(Carte("tos-familles", "307-01", "maladies", "Familles de tumeurs osseuses", "sort", 1,
    "Range chaque tumeur osseuse : primitive ou secondaire ?",
    ["Primitives : ostéosarcome, Ewing, chondrosarcome, ostéome ostéoïde ; secondaires : métastases"],
    ["Métastases les plus fréquentes", "Hémopathies"],
    "Familles",
    "Tumeurs osseuses primitives : bénignes (ostéome ostéoïde, enchondrome, exostose ostéogénique, kyste osseux essentiel, fibrome non ossifiant), intermédiaires (tumeur à cellules géantes) et malignes (ostéosarcome, sarcome d’Ewing, chondrosarcome). Tumeurs secondaires : métastases osseuses de carcinomes, de loin les plus fréquentes chez l’adulte. Les hémopathies (myélome, lymphome) occupent une place à part et sont fréquentes après 50 ans.",
    COFER, saisie=tri("Tumeur primitive", "Tumeur secondaire", a=["Ostéosarcome", "Sarcome d’Ewing", "Chondrosarcome", "Ostéome ostéoïde"], b=["Métastase d’un cancer du sein", "Métastase d’un cancer de la prostate"])))
C(Carte("tos-age", "307-01", "maladies", "Tumeur osseuse selon l’âge", "match", 2,
    "Associe chaque terrain à la tumeur osseuse la plus probable.",
    ["Adolescent métaphyse du genou : ostéosarcome ; enfant diaphyse : Ewing ; > 50 ans : métastase ou myélome"],
    ["Âge", "Siège"],
    "Terrain",
    "L’âge oriente fortement : enfant et adolescent, ostéosarcome (métaphyse autour du genou, pic à l’adolescence) et sarcome d’Ewing (diaphyse des os longs, bassin, fièvre possible) ; adulte jeune, ostéome ostéoïde (douleur nocturne calmée par l’aspirine), tumeur à cellules géantes (épiphyse) ; adulte d’âge mûr, chondrosarcome (bassin, fémur proximal) ; après 50 ans, toute lésion osseuse lytique est une métastase ou un myélome jusqu’à preuve du contraire.",
    COFER, saisie=appariement(("Adolescent, métaphyse fémorale inférieure", "Ostéosarcome"), ("Enfant, diaphyse et fièvre", "Sarcome d’Ewing"), ("Douleur nocturne calmée par l’aspirine", "Ostéome ostéoïde"), ("Femme de 65 ans, lésions lytiques multiples", "Métastases ou myélome"))))
C(Carte("tos-decouverte", "307-02", "imagerie", "Signes radiologiques d’agressivité", "multi", 2,
    "Signes radiologiques évoquant une tumeur osseuse maligne ?",
    ["Limites floues, rupture corticale, réaction périostée, envahissement des parties molles"],
    ["Lodwick", "Réaction osseuse"],
    "Radiologie",
    "Circonstances : douleur osseuse (souvent nocturne, d’horaire inflammatoire), tuméfaction, fracture pathologique, compression neurologique (épidurite), hypercalcémie, découverte fortuite. Signes radiologiques d’agressivité : ostéolyse à limites floues (aspect mité ou perméatif), rupture de la corticale, réaction périostée discontinue (en feuilles d’oignon, spicules perpendiculaires, éperon de Codman), envahissement des parties molles, croissance rapide. Une lésion bien limitée avec un liseré de condensation évoque une lésion bénigne.",
    COFER, saisie=multiple("+Ostéolyse à limites floues", "+Rupture de la corticale", "+Réaction périostée en feuilles d’oignon", "+Envahissement des parties molles", "Liseré de condensation périphérique", "Lésion stable depuis 10 ans")))
C(Carte("tos-biologie", "307-03", "biologie", "Bilan biologique d’une tumeur osseuse", "multi", 2,
    "Bilan biologique devant une lésion osseuse lytique de l’adulte ?",
    ["Hémogramme, CRP, calcémie, créatinine, électrophorèse et immunofixation, chaînes légères, PSA"],
    ["Myélome", "Hypercalcémie"],
    "Biologie",
    "Bilan biologique : hémogramme, VS et CRP, calcémie (hypercalcémie des métastases et du myélome), phosphatases alcalines, créatininémie, électrophorèse et immunofixation des protéines sériques et urinaires, chaînes légères libres sériques (myélome), PSA chez l’homme, LDH. Les marqueurs tumoraux (CA 15-3, ACE) n’ont pas de valeur diagnostique, sauf le PSA.",
    COFER, saisie=multiple("+Calcémie", "+Électrophorèse des protéines sériques", "+Chaînes légères libres sériques", "+PSA chez l’homme", "CA 15-3 diagnostique", "Sérologie de Lyme")))
C(Carte("tos-imagerie", "307-04", "imagerie", "Imagerie d’une tumeur osseuse", "match", 2,
    "Associe chaque examen d’imagerie à son rôle.",
    ["Radiographie : première intention ; IRM : extension locale ; scanner : corticale ; TEP ou scintigraphie : autres lésions"],
    ["Avant la biopsie", "Bilan d’extension"],
    "Imagerie",
    "Radiographies standard de face et de profil : examen de première intention. IRM de tout l’os atteint : extension médullaire et aux parties molles, rapports vasculonerveux, à faire avant la biopsie. Scanner : étude fine de la corticale et de la matrice, guidage de biopsie, scanner thoracique pour les métastases pulmonaires d’un sarcome. Scintigraphie osseuse ou TEP-scanner : recherche d’autres lésions osseuses (bilan d’extension).",
    ESMO, saisie=appariement(("Radiographie standard", "Examen de première intention"), ("IRM de tout l’os", "Extension locale avant biopsie"), ("Scanner thoracique", "Métastases pulmonaires d’un sarcome"), ("Scintigraphie osseuse", "Autres lésions osseuses"))))
C(Carte("tos-orientation", "307-05", "prises-en-charge", "Orientation vers un centre de référence", "single", 1,
    "Adolescent, lésion agressive du fémur distal : quelle étape avant toute biopsie ?",
    ["Adresser au centre de référence des sarcomes"],
    ["Biopsie par l’équipe qui opère", "RCP"],
    "Orientation",
    "Toute suspicion de tumeur osseuse maligne primitive doit être adressée, avant toute biopsie, à un centre de référence des sarcomes (réseau NETSARC+ et RESOS) : bilan d’imagerie complet, discussion en RCP spécialisée, biopsie réalisée par l’équipe chirurgicale qui fera l’exérèse (trajet de biopsie réséqué avec la tumeur). Une biopsie mal faite peut compromettre la chirurgie conservatrice.",
    INCA, saisie=unique("+Adresser au centre de référence des sarcomes", "Biopsie en urgence", "Curetage de la lésion", "Surveillance radiologique à 3 mois")))
C(Carte("tos-orientation-regles", "307-05", "prises-en-charge", "Règles de la biopsie osseuse", "truefalse", 2,
    "Biopsie d’une tumeur osseuse suspecte de sarcome : vrai ou faux ?",
    ["Après l’IRM, dans le centre de référence, trajet emporté lors de l’exérèse"],
    ["Contamination", "Chirurgie conservatrice"],
    "Biopsie",
    "La biopsie d’une tumeur osseuse suspecte de malignité primitive est réalisée après le bilan d’imagerie locale (IRM), dans le centre de référence, par l’équipe qui opérera ou en concertation avec elle, par voie percutanée (trocart guidé par scanner) ou chirurgicale, avec un trajet court et unique choisi pour être réséqué en bloc avec la tumeur, en évitant la contamination des loges et des axes vasculonerveux. Les prélèvements sont envoyés en anatomopathologie, en biologie moléculaire et en bactériologie.",
    ESMO, saisie=vrai_faux("V L’IRM est réalisée avant la biopsie | L’IRM est réalisée après la biopsie", "V Le trajet de biopsie est réséqué avec la tumeur | Le trajet de biopsie est laissé en place", "F La biopsie se fait au plus vite par le chirurgien disponible | La biopsie est faite dans le centre qui opérera", "F Un curetage complet remplace la biopsie | Le curetage est proscrit avant le diagnostic")))
C(Carte("tos-metastases", "307-06", "etiologies", "Cancers ostéophiles", "multi", 1,
    "Cancers les plus souvent responsables de métastases osseuses ?",
    ["Sein, prostate, poumon, rein, thyroïde"],
    ["Ostéophiles", "Rachis"],
    "Métastases",
    "Les cancers ostéophiles responsables de la majorité des métastases osseuses sont : sein, prostate, poumon, rein, thyroïde (moyen mnémotechnique « PPRST »). Les métastases siègent surtout sur le squelette axial (rachis, bassin, côtes, fémurs proximaux). Circonstances : douleurs, fracture pathologique, compression médullaire, hypercalcémie, découverte au bilan d’extension ou fortuite. Prostate : métastases surtout condensantes ; rein et thyroïde : lytiques et hypervascularisées.",
    COFER, saisie=multiple("+Sein", "+Prostate", "+Poumon", "+Rein", "+Thyroïde", "Cancer du col utérin")))
C(Carte("tos-metastase-inaugurale", "307-07", "prises-en-charge", "Métastase osseuse révélatrice", "multi", 2,
    "Enquête devant une métastase osseuse révélatrice d’un cancer ?",
    ["Examen des seins, toucher rectal, thyroïde, PSA, électrophorèse, scanner TAP, mammographie, biopsie"],
    ["Primitif inconnu", "Imagerie corps entier"],
    "Enquête",
    "Métastase osseuse inaugurale : examen clinique complet (seins, thyroïde, toucher rectal et prostate, peau, aires ganglionnaires), PSA chez l’homme, électrophorèse des protéines (myélome), scanner thoraco-abdomino-pelvien, mammographie et échographie mammaire chez la femme, TEP-scanner au FDG si besoin ; biopsie de la lésion osseuse la plus accessible (diagnostic histologique, immunohistochimie, orientation vers le primitif) si le primitif n’est pas trouvé ou pour confirmer.",
    COFER, saisie=multiple("+Examen des seins", "+Toucher rectal et PSA", "+Scanner thoraco-abdomino-pelvien", "+Biopsie de la lésion osseuse", "Coloscopie en premier", "Ponction lombaire")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "tos-familles": "lot-307-01",
    "tos-decouverte": "lot-307-02",
    "tos-imagerie": "lot-307-04",
    "tos-orientation": "lot-307-05",
    "tos-metastases": "lot-307-06",
    "tos-metastase-inaugurale": "lot-307-07"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("tos-v-orient", "307-05", "prises-en-charge", "Orientation d’une tumeur osseuse", "truefalse", 6,
    "Tumeur osseuse suspecte de sarcome : vrai ou faux ?",
    ["Centre de référence, IRM avant biopsie"],
    ["Réseau", "Imagerie", "Trajet"],
    "Réunion pluridisciplinaire",
    "Toute tumeur osseuse suspecte de malignité (surtout chez l’enfant et l’adolescent) doit être adressée à un centre de référence (RESOS, NETSARC) avant biopsie : IRM de tout l’os avant biopsie, biopsie réalisée par l’équipe qui opérera (trajet excisé lors de la chirurgie).",
    INCA, saisie=vrai_faux("V La biopsie se fait dans le centre de référence | La biopsie se fait au plus vite localement",
                           "V L’IRM locale précède la biopsie | L’IRM locale suit la biopsie",
                           "F Un trajet de biopsie mal placé est sans conséquence | Un trajet de biopsie mal placé compromet la chirurgie")))
C(Carte("tos-v-meta", "307-06", "etiologies", "Métastases osseuses", "single", 6,
    "Métastases osseuses condensantes chez un homme : primitif probable ?",
    ["Prostate"],
    ["PSA", "Ostéocondensation", "Homme âgé"],
    "Condensant",
    "Cancers ostéophiles : sein, prostate, poumon, rein, thyroïde (« PPRST »). Métastases condensantes : prostate (et sein) ; lytiques : rein, thyroïde, poumon, myélome. Circonstances : douleur, fracture pathologique, compression médullaire, hypercalcémie, découverte d’imagerie.",
    COFER, saisie=unique("+Prostate", "Rein", "Thyroïde", "Poumon")))
C(Carte("tos-w-orient1", "307-05", "prises-en-charge", "Orientation spécialisée", "single", 6,
    "Suspicion de sarcome osseux : où réaliser la biopsie ?",
    ["En centre de référence"],
    ["Trajet", "Chirurgien qui opérera", "Réseau"],
    "Règle d’or",
    "Toute tumeur osseuse suspecte de malignité primitive doit être adressée, avant toute biopsie, à un centre de référence des sarcomes (réseau RESOS/NETSARC) : la biopsie est faite par l’équipe qui opérera (trajet réséqué en bloc), après l’imagerie locale (IRM).",
    INCA, saisie=unique("+En centre de référence", "Au cabinet de radiologie le plus proche", "Au bloc d’urgence", "Après une chimiothérapie d’épreuve")))
C(Carte("tos-w-orient2", "307-05", "imagerie", "Orientation spécialisée", "single", 6,
    "Tumeur osseuse agressive suspecte : imagerie locale avant biopsie ?",
    ["IRM de tout l’os"],
    ["Extension", "Skip métastases", "Parties molles"],
    "Bilan local",
    "Avant toute biopsie d’une tumeur osseuse suspecte : IRM de l’os entier (extension médullaire, parties molles, skip métastases), car la biopsie modifie l’image. Bilan d’extension : scanner thoracique, ± TEP-scanner ou scintigraphie.",
    ESMO, saisie=unique("+IRM de tout l’os", "Échographie", "Scintigraphie sans IRM", "Radiographie de contrôle à trois mois")))
C(Carte("tos-w-orient3", "307-05", "prises-en-charge", "Orientation spécialisée", "single", 6,
    "Douleur osseuse nocturne persistante chez un adolescent : conduite ?",
    ["Radiographie de la zone douloureuse"],
    ["Ne pas banaliser", "Croissance", "Ostéosarcome"],
    "Piège",
    "Une douleur osseuse persistante, nocturne, non mécanique chez l’enfant ou l’adolescent ne doit pas être attribuée à la croissance : radiographie de la zone douloureuse. Ostéosarcome (métaphyse autour du genou) et sarcome d’Ewing sont les principales tumeurs malignes primitives à cet âge.",
    COFER, saisie=unique("+Radiographie de la zone douloureuse", "Rassurer : douleurs de croissance", "Antalgiques et réévaluation à un an", "Semelles orthopédiques")))
C(Carte("tos-w-meta", "307-06", "etiologies", "Métastases osseuses", "single", 6,
    "Cancers les plus ostéophiles chez la femme ?",
    ["Sein"],
    ["Ostéophile", "Fréquent", "Femme"],
    "Primitif",
    "Cancers donnant le plus de métastases osseuses : sein, prostate, poumon, rein, thyroïde (moyen mnémotechnique : « PPRST »). Découverte : douleur osseuse, fracture pathologique, compression médullaire, hypercalcémie, bilan d’extension.",
    COFER, saisie=unique("+Sein", "Ovaire", "Côlon", "Col de l’utérus")))
C(Carte("tos-w-fam1", "307-01", "maladies", "Familles de tumeurs osseuses", "single", 6,
    "Tumeur osseuse maligne la plus fréquente chez l’adulte ?",
    ["Métastase d’un carcinome"],
    ["Secondaire", "Carcinome", "Fréquence"],
    "Épidémiologie",
    "Chez l’adulte, les tumeurs osseuses malignes sont surtout secondaires (métastases) et hémopathies (myélome) ; les tumeurs primitives (ostéosarcome, chondrosarcome, Ewing) sont rares. Tumeurs bénignes : ostéochondrome, enchondrome, ostéome ostéoïde, kyste osseux.",
    COFER, saisie=unique("+Métastase d’un carcinome", "Ostéosarcome", "Chondrosarcome", "Sarcome d’Ewing")))
C(Carte("tos-w-fam2", "307-01", "maladies", "Familles de tumeurs osseuses", "single", 6,
    "Tumeur osseuse bénigne avec douleur nocturne calmée par l’aspirine ?",
    ["Ostéome ostéoïde"],
    ["Nidus", "Adulte jeune", "AINS"],
    "Bénigne typique",
    "Ostéome ostéoïde : tumeur bénigne de l’adulte jeune, douleur nocturne calmée par aspirine ou AINS, nidus central entouré d’ostéocondensation au scanner ; traitement par radiofréquence.",
    COFER, saisie=unique("+Ostéome ostéoïde", "Ostéosarcome", "Enchondrome", "Kyste osseux")))
C(Carte("tos-w-rx", "307-02", "imagerie", "Manifestations radiologiques", "single", 6,
    "Radiographie : signe d’agressivité d’une tumeur osseuse ?",
    ["Réaction périostée en feu d’herbe"],
    ["Spicules", "Rupture corticale", "Limites floues"],
    "Signe de malignité",
    "Signes radiologiques de malignité : limites floues, ostéolyse perméative, rupture corticale, réaction périostée agressive (spicules en feu d’herbe, triangle de Codman, bulbe d’oignon), envahissement des parties molles.",
    ESMO, saisie=unique("+Réaction périostée en feu d’herbe", "Limites nettes avec liseré", "Corticale intacte", "Lésion stable")))
C(Carte("tos-w-enq", "307-07", "methodologie", "Métastase osseuse inaugurale", "single", 6,
    "Métastase osseuse inaugurale, primitif inconnu : examen décisif ?",
    ["Biopsie osseuse"],
    ["Histologie", "Immunohistochimie", "Primitif"],
    "Preuve",
    "Métastase osseuse révélatrice : examen clinique (seins, thyroïde, prostate, peau), PSA chez l’homme, électrophorèse des protéines, scanner thoraco-abdomino-pelvien, ± TEP-scanner, puis biopsie osseuse avec immunohistochimie si le primitif reste inconnu ou pour confirmer.",
    COFER, saisie=unique("+Biopsie osseuse", "Dosage des marqueurs tumoraux sans biopsie", "TEP-scanner", "Scintigraphie osseuse")))
C(Carte("tos-w-bio", "307-03", "biologie", "Bilan biologique", "single", 6,
    "Lésion osseuse lytique chez un adulte : dosage biologique à demander ?",
    ["Électrophorèse des protéines"],
    ["Myélome", "Pic", "Chaînes légères"],
    "Hémopathie",
    "Bilan biologique devant une lésion osseuse : NFS, VS/CRP, calcémie, phosphorémie, phosphatases alcalines, créatinine, électrophorèse et immunofixation des protéines (myélome), PSA chez l’homme.",
    COFER, saisie=unique("+Électrophorèse des protéines", "Troponine", "Lipase", "TSH ultrasensible")))
C(Carte("tos-w-img", "307-04", "imagerie", "Examens d’imagerie", "single", 6,
    "Tumeur osseuse : examen de première intention ?",
    ["Radiographie standard"],
    ["Face et profil", "Os", "Première étape"],
    "Premier examen",
    "Imagerie d’une tumeur osseuse : radiographies standard (première intention, analyse de l’agressivité), puis IRM (extension locale), scanner (corticale, matrice, nidus), scintigraphie ou TEP-scanner (lésions multiples, extension).",
    COFER, saisie=unique("+Radiographie standard", "TEP-scanner", "Échographie", "Scintigraphie")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("tos-y-or1", "307-05", "prises-en-charge", "Règles de la biopsie", "multi", 5,
    "Biopsie d’une tumeur osseuse suspecte de sarcome : règles ?",
    ["Après bilan d’imagerie complet", "Trajet réséqué avec la tumeur", "Sans contaminer les loges"],
    ["Séquence", "Cicatrice", "Compartiment"],
    "Biopsie",
    "La biopsie est faite après un bilan d’imagerie complet, dans le centre de référence, par un trajet unique choisi pour être réséqué en bloc avec la tumeur, en évitant la contamination des loges (souvent trocart guidé par scanner).",
    COFER, saisie=multiple("+Après bilan d’imagerie complet", "+Trajet réséqué avec la tumeur", "+Sans contaminer les loges", "Par le chirurgien de proximité avant l’IRM", "Par voie transarticulaire la plus courte")))
C(Carte("tos-y-or2", "307-05", "prises-en-charge", "Douleur de croissance", "truefalse", 5,
    "Douleur osseuse persistante de l’adolescent : vrai ou faux ?",
    ["Vrai"],
    ["Âge", "Ewing", "Imagerie"],
    "Orientation",
    "Une douleur osseuse persistante de l’adolescent ne doit pas être attribuée à la croissance : radiographie ; ostéosarcome et sarcome d’Ewing sont les principales tumeurs malignes primitives à cet âge ; toute suspicion est adressée au centre de référence.",
    INCA, saisie=vrai_faux("V Elle ne doit pas être attribuée à la croissance | Elle est à attribuer d’emblée à la croissance",
                           "V L’ostéosarcome est une tumeur maligne fréquente à cet âge | L’ostéosarcome est surtout une tumeur du sujet âgé",
                           "V La suspicion est adressée en centre de référence | La suspicion est gérée par le chirurgien de proximité")))
C(Carte("tos-y-or3", "307-05", "prises-en-charge", "Biopsie mal faite", "single", 6,
    "Biopsie hors centre de référence d’un sarcome osseux : risque principal ?",
    ["Compromettre la chirurgie conservatrice"],
    ["Trajet", "Loges", "Amputation"],
    "Conséquence",
    "Une biopsie mal orientée contamine les loges et peut imposer une chirurgie plus large voire une amputation : d’où la règle de la biopsie dans le centre qui opérera.",
    ESMO, saisie=unique("+Compromettre la chirurgie conservatrice", "Retarder la cicatrisation cutanée de 48 heures", "Provoquer une fracture pathologique immédiate", "Fausser le dosage des phosphatases")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("tos-s-rx1", "307-02", "imagerie", "Nature bénigne", "single", 5,
    "Radiographie : lésion osseuse bien limitée avec liseré de condensation : orientation ?",
    ["Nature bénigne"],
    ["Contours", "Lente", "Sclérose"],
    "Radiologie",
    "Lésion bien limitée avec liseré de condensation : évolution lente, plutôt bénigne ; signes d’agressivité : limites floues, rupture corticale, réaction périostée (feu d’herbe, triangle de Codman), envahissement des parties molles ; circonstances : douleur osseuse d’horaire inflammatoire, tuméfaction, fracture pathologique.",
    COFER, saisie=unique("+Nature bénigne", "Ostéosarcome", "Métastase lytique", "Sarcome d’Ewing")))
C(Carte("tos-s-rx2", "307-02", "signes", "Douleur tumorale", "single", 5,
    "Tumeur osseuse maligne : horaire typique de la douleur ?",
    ["Inflammatoire, nocturne"],
    ["Réveil", "Repos", "Persistance"],
    "Clinique",
    "Une douleur osseuse d’horaire inflammatoire (nocturne, non soulagée par le repos) doit faire évoquer une tumeur osseuse ; autres circonstances : tuméfaction, fracture pathologique, découverte fortuite.",
    COFER, saisie=unique("+Inflammatoire, nocturne", "Mécanique, à l’effort", "Matinale brève", "Absente")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("tos-j-fam1", "307-01", "imagerie", "Ostéome ostéoïde : scanner", "single", 5,
    "Ostéome ostéoïde : aspect au scanner ?",
    ["Nidus avec ostéocondensation"],
    ["Central", "Réaction", "Image"],
    "Imagerie",
    "Tumeurs osseuses primitives (ostéosarcome, Ewing, chondrosarcome, myélome ; bénignes : ostéome ostéoïde, ostéochondrome) ou secondaires (métastases, les plus fréquentes chez l’adulte) ; ostéome ostéoïde : tumeur bénigne de l’adulte jeune, douleur nocturne calmée par l’aspirine, nidus central entouré d’ostéocondensation au scanner.",
    COFER, saisie=unique("+Nidus avec ostéocondensation", "Lacune en bulles de savon", "Feu d’herbe", "Sucre fondu")))
C(Carte("tos-j-fam2", "307-01", "etiologies", "Ostéosarcome : terrain", "single", 4,
    "Adolescent, tumeur métaphysaire du genou : diagnostic le plus probable ?",
    ["Ostéosarcome"],
    ["Croissance", "Métaphyse", "Malin"],
    "Terrain",
    "L’ostéosarcome touche l’adolescent, à la métaphyse des os longs près du genou ; le sarcome d’Ewing l’enfant, plutôt à la diaphyse.",
    ESMO, saisie=unique("+Ostéosarcome", "Métastase osseuse", "Chondrosarcome", "Myélome")))
C(Carte("tos-j-met1", "307-07", "etiologies", "Cancers ostéophiles", "multi", 4,
    "Cancers primitifs les plus souvent révélés par une métastase osseuse ?",
    ["Sein", "Prostate", "Poumon"],
    ["Ostéophiles", "Primitif", "Enquête"],
    "Primitifs",
    "Enquête devant une métastase osseuse inaugurale : examen clinique complet (seins, toucher rectal, thyroïde, peau), PSA chez l’homme, mammographie et échographie mammaire chez la femme, scanner thoraco-abdomino-pelvien, électrophorèse des protéines ; biopsie osseuse si le primitif reste inconnu ; cancers ostéophiles : sein, prostate, poumon, rein, thyroïde.",
    INCA, saisie=multiple("+Sein", "+Prostate", "+Poumon", "Côlon", "Ovaire")))
C(Carte("tos-j-met2", "307-07", "biologie", "Électrophorèse", "single", 5,
    "Lésions osseuses lytiques multiples sans primitif évident : examen sanguin à demander ?",
    ["Électrophorèse des protéines"],
    ["Pic", "Myélome", "Sérum"],
    "Examen",
    "Devant des lésions lytiques, l’électrophorèse des protéines sériques recherche un pic monoclonal (myélome).",
    INCA, saisie=unique("+Électrophorèse des protéines", "Dosage de la TSH", "Ferritinémie", "Lipasémie")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("tos-g-meta1", "307-06", "signes", "Métastases osseuses : révélation", "single", 5,
    "Circonstance de découverte la plus fréquente d’une métastase osseuse ?",
    ["Douleur osseuse"],
    ["Symptôme", "Inaugural"],
    "Découverte",
    "Métastases osseuses (sein, prostate, poumon, rein, thyroïde) : révélées par douleur (le plus souvent, inflammatoire), fracture pathologique, compression médullaire, hypercalcémie, ou découverte au bilan d’extension.",
    INCA, saisie=unique("+Douleur osseuse", "Fièvre isolée", "Hypocalcémie", "Tuméfaction osseuse palpable")))
C(Carte("tos-g-bio1", "307-03", "biologie", "Tumeur osseuse : PSA", "single", 5,
    "Lésion osseuse condensante chez un homme : dosage biologique orientant ?",
    ["PSA"],
    ["Homme âgé", "Condensant"],
    "Marqueur",
    "Bilan d’une suspicion de tumeur osseuse : NFS, CRP, calcémie, phosphorémie, créatinine, électrophorèse et immunofixation des protéines (myélome), PSA chez l’homme ; marqueurs selon l’orientation.",
    INCA, saisie=unique("+PSA", "CA 125", "Alphafœtoprotéine", "ACE")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("tos-n-img1", "307-04", "imagerie", "Imagerie d’une tumeur osseuse", "match", 5,
    "Tumeur osseuse : associer examen et apport",
    ["Associer"],
    ["Tumeur", "Extension"],
    "Apports",
    "Radiographie : première, analyse de l’agressivité (limites, réaction périostée, corticale) ; scanner : étude fine de la corticale et des calcifications ; IRM : extension médullaire et aux parties molles, rapports vasculonerveux, avant biopsie ; scintigraphie ou TEP : lésions multiples.",
    COFER, saisie=appariement(("Radiographie", "Agressivité"), ("Scanner", "Corticale"), ("IRM", "Parties molles"), ("Scintigraphie", "Autres localisations"))))
C(Carte("tos-n-img2", "307-04", "imagerie", "IRM avant biopsie osseuse", "single", 5,
    "Tumeur osseuse suspecte : examen avant la biopsie ?",
    ["IRM"],
    ["Vasculonerveux", "Trajet"],
    "Séquence",
    "L’IRM est faite avant la biopsie (extension, rapports vasculonerveux), biopsie dans un centre de référence.",
    ESMO, saisie=unique("+IRM", "Échographie", "Densitométrie", "Arthrographie")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("tos-p-cir1", "307-02", "imagerie", "Radiographie d’une tumeur osseuse agressive", "multiple", 3,
    "Tumeur osseuse : signes radiologiques d’agressivité ?",
    ["Ostéolyse en aspect mité", "Limites floues", "Rupture de la corticale", "Réaction périostée en feu d’herbe"],
    ["Os", "Malignité"],
    "Radiologie",
    "Circonstances : douleur osseuse inhabituelle (nocturne), tuméfaction, fracture pathologique, compression neurologique, découverte fortuite. Signes radiologiques d’agressivité : ostéolyse en aspect mité, limites floues, rupture corticale, réaction périostée en feu d’herbe ou spiculée, envahissement des parties molles.",
    COFER, saisie=multiple("+Ostéolyse en aspect mité", "+Limites floues", "+Rupture de la corticale", "+Réaction périostée en feu d’herbe", "Liseré de condensation net", "Lésion à limites nettes stable")))
C(Carte("tos-p-met1", "307-06", "etiologies", "Cancers ostéophiles", "multiple", 3,
    "Cancers les plus pourvoyeurs de métastases osseuses ?",
    ["Prostate", "Sein", "Poumon", "Rein"],
    ["Os", "Métastases"],
    "Épidémiologie",
    "Les cancers ostéophiles responsables de la majorité des métastases osseuses sont prostate, poumon, rein, sein, thyroïde (« PPRST »). Les métastases siègent surtout sur le squelette axial et les fémurs proximaux ; découverte au bilan d’extension, par douleur, fracture pathologique ou hypercalcémie.",
    INCA, saisie=multiple("+Prostate", "+Sein", "+Poumon", "+Rein", "Côlon", "Pancréas")))
C(Carte("tos-p-fam1", "307-01", "maladies", "Familles de tumeurs osseuses", "truefalse", 3,
    "Tumeurs osseuses : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Os", "Classification"],
    "Familles",
    "Chez l’adulte, les métastases osseuses sont de loin les plus fréquentes, surtout après 50 ans ; le myélome occupe une place à part ; tumeurs bénignes : kyste osseux essentiel de l’enfant, tumeur à cellules géantes de l’adulte jeune, ostéome ostéoïde.",
    COFER, saisie=vrai_faux("V Métastases les plus fréquentes chez l’adulte | Sarcomes les plus fréquents chez l’adulte", "V Tumeur à cellules géantes de l’adulte jeune | Tumeur à cellules géantes du nourrisson", "V Kyste osseux essentiel bénin | Kyste osseux essentiel malin")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("tos-q2-bio1", "307-03", "biologie", "Tumeur osseuse : biologie", "multiple", 3,
    "Suspicion de tumeur osseuse maligne : bilan biologique ?",
    ["Calcémie", "Électrophorèse des protéines", "PSA chez l’homme", "Phosphatases alcalines"],
    ["Os", "Bilan"],
    "Biologie",
    "Bilan devant une lésion osseuse : NFS, VS-CRP, calcémie (hypercalcémie des métastases), phosphatases alcalines, électrophorèse et immunofixation des protéines + chaînes légères libres (myélome), PSA chez l’homme. Les marqueurs tumoraux (CA 15-3, ACE) servent surtout au suivi, pas au diagnostic.",
    INCA, saisie=multiple("+Calcémie", "+Électrophorèse des protéines", "+PSA chez l’homme", "+Phosphatases alcalines", "CA 15-3 pour le diagnostic", "Sérologie de Lyme")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("tos-s2-met1", "307-07", "biologie", "Métastase osseuse inaugurale : enquête", "multiple", 3,
    "Métastase osseuse révélatrice : enquête étiologique ?",
    ["Palpation des seins et de la thyroïde", "Toucher rectal et PSA", "Électrophorèse des protéines", "Scanner thoraco-abdomino-pelvien"],
    ["Os", "Primitif"],
    "Enquête",
    "Métastase osseuse inaugurale : examen clinique complet (seins, thyroïde, prostate, aires ganglionnaires), PSA, électrophorèse des protéines sériques (pic monoclonal : myélome), scanner thoraco-abdomino-pelvien, échographie mammaire ou mammographie chez la femme ; diagnostic histologique par biopsie osseuse si le primitif reste inconnu.",
    ESMO, saisie=multiple("+Palpation des seins et de la thyroïde", "+Toucher rectal et PSA", "+Électrophorèse des protéines", "+Scanner thoraco-abdomino-pelvien", "Coloscopie d’emblée", "Ponction lombaire")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("tos-z2-mo1", "307-06", "signes", "Localisation des métastases osseuses", "multiple", 2,
    "Métastases osseuses : sites habituels ?",
    ["Rachis", "Bassin", "Fémur proximal"],
    ["Os", "Tumeur"],
    "Squelette",
    "Les métastases siègent surtout sur le squelette axial (rachis, bassin, côtes, crâne) et les fémurs proximaux ; cancers primitifs « PPRST » (prostate, poumon, rein, sein, thyroïde). Révélation : douleur, fracture pathologique, compression médullaire, hypercalcémie, ou découverte au bilan d’extension.",
    COFER, saisie=multiple("+Rachis", "+Bassin", "+Fémur proximal", "Phalanges distales", "Os du crâne du nourrisson")))
C(Carte("tos-z2-bio1", "307-05", "prises-en-charge", "Biopsie d’un sarcome osseux", "truefalse", 2,
    "Trajet de biopsie d’un sarcome osseux : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Os", "Adolescent"],
    "Biopsie",
    "Ostéosarcome et sarcome d’Ewing sont les principales tumeurs malignes primitives de l’adolescent. Biopsie dans le centre de référence (réseau RESOS/NETSARC), après l’IRM, par un trajet unique choisi pour être réséqué en bloc avec la tumeur (trocart guidé par scanner ou chirurgicale) ; une biopsie mal faite peut imposer une chirurgie plus large voire une amputation ; prélèvements envoyés en anatomopathologie et congelés.",
    COFER, saisie=vrai_faux("V Trajet réséqué avec la tumeur | Trajet sans importance", "V Après l’IRM | Avant toute imagerie", "V Centre de référence | Cabinet de radiologie de ville")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("tos-a3-rev1", "307-02", "signes", "Tumeur osseuse : circonstances", "multiple", 2,
    "Tumeur osseuse : circonstances de découverte ?",
    ["Fracture pathologique", "Compression neurologique", "Découverte fortuite"],
    ["Os", "Douleur"],
    "Découverte",
    "Une douleur osseuse inhabituelle, inflammatoire et nocturne, doit faire évoquer une tumeur osseuse ; autres circonstances : tuméfaction, fracture pathologique, compression neurologique, découverte fortuite. Signes radiologiques d’agressivité : limites floues, ostéolyse mitée, rupture corticale, réaction périostée en feu d’herbe, envahissement des parties molles.",
    COFER, saisie=multiple("+Fracture pathologique", "+Compression neurologique", "+Découverte fortuite", "Fièvre isolée de l’enfant", "Prurit généralisé")))
C(Carte("tos-a3-mk1", "307-03", "biologie", "Tumeur osseuse : marqueurs", "unique", 2,
    "Lésion osseuse suspecte : place des marqueurs tumoraux ?",
    ["Sans valeur diagnostique (hors PSA)"],
    ["Os", "Lytique"],
    "Marqueurs",
    "Bilan biologique devant une lésion osseuse : hémogramme, CRP, calcémie (hypercalcémie des métastases), phosphatases alcalines, électrophorèse des protéines (myélome), PSA chez l’homme. Les marqueurs tumoraux (hors PSA) n’ont pas de valeur diagnostique.",
    COFER, saisie=unique("+Sans valeur diagnostique (hors PSA)", "Indispensables au diagnostic", "Remplacent la biopsie osseuse chirurgicale", "À doser en première intention")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("tos-f3-meta1", "307-06", "maladies", "Métastases osseuses : ostéocondensantes", "unique", 2,
    "Métastases osseuses typiquement ostéocondensantes : cancer primitif ?",
    ["Prostate"],
    ["Os", "Cancer"],
    "Primitif",
    "Cancers ostéophiles : sein, prostate, poumon, rein, thyroïde (≈ 80 % des métastases osseuses) ; métastases ostéocondensantes surtout prostatiques (et parfois sein) ; ostéolytiques : rein, thyroïde, poumon, myélome (lésions lytiques à l’emporte-pièce).",
    COFER, saisie=unique("+Prostate", "Rein à cellules claires", "Thyroïde vésiculaire", "Myélome multiple")))
C(Carte("tos-f3-bio1", "307-03", "biologie", "Tumeur osseuse : hypercalcémie", "multiple", 2,
    "Lyse osseuse tumorale : anomalies biologiques attendues ?",
    ["Hypercalcémie", "PTH basse"],
    ["Os", "Calcium"],
    "Biologie",
    "Bilan d’une lésion osseuse lytique suspecte : calcémie (hypercalcémie de lyse), phosphatases alcalines, électrophorèse des protéines sériques et immunofixation (myélome), créatinine, NFS, PSA chez l’homme ; PTH basse en cas d’hypercalcémie maligne (PTHrP éventuelle).",
    COFER, saisie=multiple("+Hypercalcémie", "+PTH basse", "PTH élevée adaptée", "Hypocalcémie de lyse")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("tos-h3-rad1", "307-02", "imagerie", "Tumeur osseuse : agressivité", "multiple", 2,
    "Radiographie d’une tumeur osseuse : signes d’agressivité ?",
    ["Spicules perpendiculaires", "Éperon de Codman", "Limites floues"],
    ["Os", "Radiographie"],
    "Agressivité",
    "Tumeur osseuse : douleur osseuse inhabituelle (d’horaire inflammatoire), tuméfaction, fracture pathologique ; signes radiologiques d’agressivité : limites floues, ostéolyse perméative, rupture corticale, réaction périostée (spicules perpendiculaires, éperon de Codman, aspect en bulbe d’oignon), croissance rapide ; lésion bien limitée avec un liseré de condensation : lésion bénigne.",
    COFER, saisie=multiple("+Spicules perpendiculaires", "+Éperon de Codman", "+Limites floues", "Liseré de condensation net", "Contours nets")))
C(Carte("tos-h3-meta1", "307-07", "biologie", "Métastase osseuse inaugurale : enquête", "multiple", 3,
    "Métastase osseuse inaugurale : enquête étiologique ?",
    ["Électrophorèse des protéines sériques", "PSA chez l’homme", "Biopsie osseuse si primitif inconnu"],
    ["Os", "Cancer"],
    "Enquête",
    "Métastase osseuse inaugurale : examen clinique complet (seins, prostate, thyroïde, aires ganglionnaires) ; électrophorèse des protéines sériques (pic monoclonal devant des lésions lytiques) ; PSA chez l’homme, mammographie et échographie mammaire chez la femme ; scanner TAP ; puis biopsie osseuse avec immunohistochimie si le primitif reste inconnu.",
    INCA, saisie=multiple("+Électrophorèse des protéines sériques", "+PSA chez l’homme", "+Biopsie osseuse si primitif inconnu", "Coloscopie en première intention", "Ponction lombaire")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("tos-l3-met1", "307-06", "imagerie", "Métastases osseuses", "truefalse", 2,
    "Métastases osseuses : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Os", "Cancer"],
    "Métastases",
    "Cancers primitifs « PPRST » (prostate, poumon, rein, sein, thyroïde) ≈ 80 % des métastases osseuses ; siège surtout sur le squelette axial (rachis, bassin, côtes) et racines des membres ; prostate : lésions surtout condensantes ; rein, thyroïde : lytiques ; myélome : lésions lytiques à l’emporte-pièce ; circonstances : douleur, fracture pathologique, compression médullaire, hypercalcémie, découverte au bilan d’extension.",
    COFER, saisie=vrai_faux("V Siège surtout axial | Siège surtout aux extrémités distales", "V Myélome : lacunes à l’emporte-pièce | Myélome : condensation diffuse", "F Prostate : métastases surtout lytiques | Prostate : métastases surtout condensantes")))
C(Carte("tos-l3-bx1", "307-05", "prises-en-charge", "Tumeur osseuse : orientation", "truefalse", 2,
    "Tumeur osseuse suspecte de malignité : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Os", "Biopsie"],
    "Orientation",
    "Toute tumeur osseuse suspecte de malignité est adressée en centre de référence (réseau RESOS/NETSARC) avant biopsie ; la biopsie (trocart guidé par scanner ou chirurgicale) est faite par un trajet unique choisi pour être réséqué en bloc avec la tumeur, en évitant la contamination des loges ; une biopsie mal faite peut imposer une chirurgie plus large voire une amputation ; ostéosarcome et sarcome d’Ewing : principales tumeurs malignes primitives de l’adolescent.",
    COFER, saisie=vrai_faux("V Trajet de biopsie réséqué avec la tumeur | Trajet de biopsie laissé en place", "V Avis en centre de référence avant biopsie | Biopsie de proximité avant l’avis", "F Ostéosarcome surtout du sujet âgé | Ostéosarcome surtout de l’adolescent")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("tos-m3-bio1", "307-03", "biologie", "Tumeur osseuse : bilan biologique", "multiple", 2,
    "Lésion osseuse lytique suspecte : bilan biologique ?",
    ["Calcémie", "Immunofixation des protéines sériques", "Chaînes légères libres sériques"],
    ["Os", "Biologie"],
    "Bilan",
    "Bilan d’une suspicion de tumeur osseuse maligne : NFS, VS, CRP, calcémie, phosphatases alcalines, LDH, créatinine ; électrophorèse et immunofixation des protéines sériques + chaînes légères libres (myélome) ; PSA chez l’homme ; marqueurs tumoraux selon l’orientation (CA 15-3 non diagnostique).",
    COFER, saisie=multiple("+Calcémie", "+Immunofixation des protéines sériques", "+Chaînes légères libres sériques", "Dosage de la ferritine", "Lipasémie")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("tos-n3-rad1", "307-02", "imagerie", "Tumeur osseuse : radiologie", "match", 2,
    "Associer chaque signe radiologique au caractère de la tumeur osseuse",
    ["Appariement"],
    ["Os", "Radiographie"],
    "Sémiologie",
    "Une douleur osseuse inhabituelle (horaire inflammatoire, nocturne), une tuméfaction ou une fracture pathologique doivent faire évoquer une tumeur osseuse ; signes radiologiques de bénignité : lésion bien limitée avec un liseré de condensation, évolution lente ; signes d’agressivité et de malignité : ostéolyse mal limitée (perméative), rupture corticale, réaction périostée en feu d’herbe ou spicules, triangle de Codman, envahissement des parties molles, croissance rapide.",
    COFER, saisie=appariement(("Liseré de condensation", "Bénignité"), ("Triangle de Codman", "Malignité"), ("Ostéolyse perméative", "Agressivité"), ("Évolution très lente", "Bénignité probable"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("tos-o3-bio1", "307-05", "prises-en-charge", "Tumeur osseuse : biopsie", "truefalse", 2,
    "Tumeur osseuse suspecte de malignité : biopsie, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Os", "Biopsie"],
    "Orientation",
    "Toute tumeur osseuse suspecte de malignité est adressée avant biopsie à un centre de référence (réseau RESOS/NETSARC) ; la biopsie est réalisée après l’imagerie complète (IRM), car la biopsie modifie l’image, par l’équipe qui fera la chirurgie ou sur son avis, par trocart guidé par scanner, en évitant la contamination des loges ; une biopsie mal faite peut imposer une chirurgie plus large voire une amputation.",
    INCA, saisie=vrai_faux("V IRM avant biopsie | Biopsie avant IRM", "V Centre de référence avant biopsie | Biopsie en ville puis adressage", "F Trajet de biopsie indifférent | Trajet de biopsie choisi par le chirurgien")))
C(Carte("tos-o3-met1", "307-06", "etiologies", "Métastases osseuses : cancers primitifs", "multiple", 2,
    "Métastases osseuses : cancers primitifs les plus fréquents ?",
    ["Prostate", "Poumon", "Rein", "Sein"],
    ["Os", "Métastases"],
    "PPRST",
    "Cancers primitifs « PPRST » : prostate, poumon, rein, sein, thyroïde ; localisations : rachis, bassin, fémurs proximaux, côtes ; circonstances de découverte : douleur osseuse, fracture pathologique, compression médullaire, hypercalcémie, découverte au bilan d’extension ou d’imagerie.",
    INCA, saisie=multiple("+Prostate", "+Poumon", "+Rein", "+Sein", "Côlon", "Mélanome choroïdien")))
C(Carte("tos-o3-bio2", "307-03", "biologie", "Tumeur osseuse : bilan biologique", "multiple", 2,
    "Ostéolyse découverte à la radio : examens sanguins et urinaires à demander ?",
    ["Électrophorèse des protéines", "Calcémie", "PSA chez l’homme", "Chaînes légères libres"],
    ["Os", "Biologie"],
    "Bilan",
    "Bilan d’une lésion osseuse lytique suspecte : hémogramme, VS/CRP, calcémie (hypercalcémie des métastases et du myélome, avec PTH basse en cas d’hypercalcémie maligne), phosphatases alcalines, électrophorèse et immunofixation des protéines, chaînes légères libres sériques (myélome), créatinine, PSA chez l’homme, marqueurs tumoraux selon l’orientation : ils servent surtout au suivi (CA 15-3 non diagnostique).",
    COFER, saisie=multiple("+Électrophorèse des protéines", "+Calcémie", "+PSA chez l’homme", "+Chaînes légères libres", "Lipasémie", "Troponine")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("tos-q3-res1", "307-05", "prises-en-charge", "Sarcome osseux : réseau de référence", "unique", 2,
    "Tumeur osseuse suspecte de sarcome : réseau national vers lequel orienter ?",
    ["Réseau NETSARC-RESOS"],
    ["Os", "Orientation"],
    "Réseau",
    "Toute tumeur osseuse suspecte de malignité (ostéosarcome, sarcome d’Ewing chez l’adolescent) doit être adressée avant biopsie à un centre du réseau de référence RESOS/NETSARC ; l’IRM de tout l’os est faite avant la biopsie (car la biopsie modifie l’image) ; biopsie au trocart guidé par scanner ou chirurgicale, dans le centre, sur un trajet qui sera réséqué : une biopsie mal faite peut imposer une chirurgie plus large voire une amputation.",
    INCA, saisie=unique("+Réseau NETSARC-RESOS", "Réseau des CRPV", "Réseau des CPias", "Réseau des CRAT")))
C(Carte("tos-q3-mne1", "307-06", "etiologies", "Métastases osseuses : moyen mnémotechnique", "unique", 2,
    "Cancers ostéophiles : moyen mnémotechnique classique ?",
    ["PPRST"],
    ["Os", "Cancer"],
    "Mnémotechnique",
    "Cancers les plus fréquemment responsables de métastases osseuses : cancers primitifs « PPRST » (prostate, poumon, rein, sein, thyroïde) ; circonstances de découverte : douleur osseuse, fracture pathologique, compression médullaire, hypercalcémie, découverte au bilan d’extension.",
    COFER, saisie=unique("+PPRST", "ABCDE", "PALM-COEIN", "CRAB")))
C(Carte("tos-q3-ca1", "307-03", "biologie", "Lésion osseuse : CA 15-3", "unique", 2,
    "Lésion osseuse suspecte : valeur diagnostique du CA 15-3 ?",
    ["Aucune"],
    ["Os", "Marqueur"],
    "Marqueurs",
    "Bilan biologique d’une lésion osseuse suspecte : NFS, VS-CRP, calcémie, phosphatémie, phosphatases alcalines, créatinine, électrophorèse des protéines et immunofixation, PSA chez l’homme ; marqueurs tumoraux selon l’orientation, mais sans valeur diagnostique (CA 15-3 non diagnostique) ; la preuve repose sur la biopsie.",
    ESMO, saisie=unique("+Aucune", "Affirme un cancer du sein", "Élimine une métastase", "Remplace la biopsie")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("tos-r3-ado1", "307-05", "maladies", "Tumeurs malignes osseuses de l’adolescent", "multiple", 2,
    "Adolescent : principales tumeurs osseuses malignes primitives ?",
    ["Ostéosarcome", "Sarcome d’Ewing"],
    ["Os", "Adolescent"],
    "Tumeurs",
    "L’ostéosarcome et le sarcome d’Ewing sont les principales tumeurs malignes primitives de l’adolescent (le chondrosarcome est une tumeur de l’adulte, le myélome et les métastases du sujet âgé) ; orientation avant biopsie vers un centre de référence ; biopsie au trocart guidé par scanner sur un trajet qui sera réséqué ; les prélèvements sont envoyés en anatomopathologie et congelés.",
    COFER, saisie=multiple("+Ostéosarcome", "+Sarcome d’Ewing", "Myélome multiple", "Métastase prostatique", "Chondrosarcome")))
C(Carte("tos-r3-mye1", "307-03", "biologie", "Ostéolyse : bilan du myélome", "multiple", 2,
    "Lésion osseuse lytique du sujet âgé : examens biologiques recherchant un myélome ?",
    ["Électrophorèse des protéines sériques", "Immunofixation", "Chaînes légères libres sériques"],
    ["Os", "Myélome"],
    "Myélome",
    "Bilan d’une lésion osseuse lytique suspecte : NFS, VS-CRP, calcémie, créatininémie, électrophorèse et immunofixation des protéines sériques, chaînes légères libres sériques, protéinurie (myélome) ; marqueurs tumoraux selon l’orientation (PSA chez l’homme) ; CA 15-3 non diagnostique.",
    COFER, saisie=multiple("+Électrophorèse des protéines sériques", "+Immunofixation", "+Chaînes légères libres sériques", "CA 15-3", "Calcitonine")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-307-01", "307-01", "maladies", "Tumeurs osseuses", "unique", 4,
    "Exostose : de quelle tumeur bénigne est-ce l’autre nom ?",
    ["Ostéochondrome"],
    ["Coiffe cartilagineuse", "Métaphyse"],
    "Diagnostic",
    "Excroissance osseuse coiffée de cartilage, en continuité avec l’os.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Ostéochondrome", "Ostéosarcome", "Chondroblastome", "Fibrome non ossifiant")))
C(Carte("v70-307-02", "307-01", "maladies", "Tumeurs osseuses", "unique", 5,
    "Tumeur cartilagineuse maligne de l’adulte de plus de 40 ans ?",
    ["Chondrosarcome"],
    ["Bassin", "Peu chimiosensible"],
    "Diagnostic",
    "Calcifications en pop-corn, bassin et ceintures ; traitement chirurgical.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Chondrosarcome", "Sarcome d’Ewing", "Ostéosarcome", "Enchondrome")))
C(Carte("v70-307-03", "307-01", "maladies", "Tumeurs osseuses", "unique", 5,
    "Tumeur maligne de la moelle à lésions à l’emporte-pièce ?",
    ["Myélome"],
    ["Électrophorèse", "Crâne"],
    "Diagnostic",
    "Lacunes sans condensation, scintigraphie souvent négative.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Myélome", "Chondrome", "Dysplasie fibreuse", "Ostéome")))
C(Carte("v70-307-04", "307-01", "maladies", "Tumeurs osseuses", "unique", 4,
    "Quels cancers donnent le plus de métastases osseuses ?",
    ["Sein et prostate"],
    ["Poumon, rein, thyroïde aussi", "Rachis"],
    "Diagnostic",
    "Prostate, sein, poumon, rein, thyroïde.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Sein et prostate", "Estomac et côlon", "Ovaire et utérus", "Pancréas et foie")))
C(Carte("v70-307-05", "307-04", "imagerie", "Tumeurs osseuses", "unique", 5,
    "Radiographie : quel élément traduit une lésion osseuse lente et bénigne ?",
    ["Liseré de condensation"],
    ["Géographique", "Bord net"],
    "Imagerie",
    "Bord net et condensé, corticale intacte : lésion peu agressive.",
    ("ESMO-EURACAN-GENTURIS-ERN PaedCan · Bone sarcomas guidelines. Ann Oncol 2021;32:1520-36", "https://doi.org/10.1016/j.annonc.2021.08.1995"), saisie=unique("+Liseré de condensation", "Réaction en feu d’herbe", "Rupture corticale", "Limites floues")))
C(Carte("v70-307-06", "307-05", "prises-en-charge", "Tumeurs osseuses", "unique", 5,
    "Pourquoi la biopsie d’un sarcome osseux se fait-elle au centre référent ?",
    ["Trajet à réséquer ensuite"],
    ["Même équipe chirurgicale", "Contamination"],
    "Prise en charge",
    "Le trajet de biopsie, contaminé, est enlevé avec la tumeur.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+Trajet à réséquer ensuite", "Tarif moins élevé", "Anesthésie inutile", "Résultat immédiat")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-307-07", "307-05", "sante-publique", "Sarcome", "unique", 6,
    "Combien de nouveaux sarcomes osseux par an en France ?",
    ["≈ 400"],
    ["Très rares", "Centres experts"],
    "Santé publique",
    "D’où l’obligation de relecture en réseau.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+≈ 400", "≈ 4", "≈ 40 000", "≈ 400 000")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-307-08", "307-01", "maladies", "Tumeurs osseuses", "unique", 7,
    "Tumeur osseuse maligne de l’enfant et cellules rondes : laquelle ?",
    ["Sarcome d’Ewing"],
    ["Diaphyse, bassin", "Translocation t(11;22)"],
    "Diagnostic",
    "Fièvre et syndrome inflammatoire peuvent simuler une ostéomyélite.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Sarcome d’Ewing", "Chondrosarcome", "Chordome", "Fibrome non ossifiant")))
C(Carte("v70-307-09", "307-04", "prises-en-charge", "Tumeurs osseuses", "unique", 7,
    "Biopsie d’une tumeur osseuse maligne : qui doit la réaliser ?",
    ["L’équipe qui opérera"],
    ["Centre expert", "Trajet à enlever"],
    "Acteur",
    "Un trajet mal placé compromet la chirurgie conservatrice.",
    ("ESMO-EURACAN-GENTURIS-ERN PaedCan · Bone sarcomas guidelines. Ann Oncol 2021;32:1520-36", "https://doi.org/10.1016/j.annonc.2021.08.1995"), saisie=unique("+L’équipe qui opérera", "L’urgentiste", "Le kinésithérapeute", "Le radiologue de ville")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-307-10", "307-07", "prises-en-charge", "Métastase osseuse", "unique", 8,
    "Métastase osseuse d’un cancer du rein à opérer : quel geste préalable ?",
    ["Embolisation"],
    ["Hypervascularisation", "Saignement prévenu"],
    "Prise en charge",
    "Même règle pour les métastases thyroïdiennes.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+Embolisation", "Ponction-lavage", "Plâtre", "Scintigraphie au gallium")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-307-11", "307-01", "signes", "Tumeurs osseuses", "unique", 7,
    "Tumeur à cellules géantes : où siège-t-elle sur l’os ?",
    ["Épiphyse"],
    ["Adulte de 20 à 40 ans", "Genou"],
    "Anatomie",
    "Ostéolyse excentrée, récidive locale.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Épiphyse", "Diaphyse", "Périoste", "Voûte crânienne")))
C(Carte("v70-307-12", "307-01", "etiologies", "Tumeurs osseuses", "unique", 7,
    "Ostéosarcome après 60 ans : quelle maladie osseuse le précède souvent ?",
    ["Maladie de Paget"],
    ["Ou radiothérapie ancienne", "Phosphatases alcalines élevées"],
    "Étiologie",
    "Risque inférieur à 1 %.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Maladie de Paget", "Ostéoporose", "Chondrocalcinose", "Maladie de Lobstein")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-307-13", "307-05", "sante-publique", "Tumeurs osseuses", "unique", 7,
    "Annonce d’un sarcome à un adolescent : quel cadre de soins conçu pour les 15-24 ans ?",
    ["Équipe AJA"],
    ["Adolescents et jeunes adultes", "Scolarité maintenue"],
    "Santé publique",
    "Préservation de la fertilité avant chimiothérapie.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+Équipe AJA", "HAD gériatrique", "SAMU", "CMP")))
C(Carte("v70-307-14", "307-05", "prises-en-charge", "Tumeurs osseuses", "unique", 7,
    "Chimiothérapie d’un sarcome chez un garçon pubère : que proposer avant ?",
    ["Conserver son sperme"],
    ["CECOS", "Avant la première cure"],
    "Prise en charge",
    "Cortex ovarien chez la fille.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+Conserver son sperme", "Vacciner contre la fièvre jaune", "Retirer la prothèse dentaire", "Bloquer la puberté")))
C(Carte("v70-307-15", "307-05", "imagerie", "Tumeurs osseuses", "unique", 7,
    "Suspicion de sarcome osseux : quels ganglions et organe imager en priorité ?",
    ["Poumons"],
    ["Premier site métastatique", "Scanner sans attendre"],
    "Anatomie",
    "TEP ou scintigraphie pour l’os.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+Poumons", "Foie", "Rate", "Pancréas")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-307-16", "307-04", "imagerie", "Tumeurs osseuses", "unique", 7,
    "Ostéome ostéoïde : quelle imagerie montre le nidus ?",
    ["Scanner"],
    ["Douleur nocturne calmée par aspirine", "Coupes fines"],
    "Repère",
    "Traitement par radiofréquence.",
    ("ESMO-EURACAN-GENTURIS-ERN PaedCan · Bone sarcomas guidelines. Ann Oncol 2021;32:1520-36", "https://doi.org/10.1016/j.annonc.2021.08.1995"), saisie=unique("+Scanner", "Échographie", "Doppler", "Densitométrie")))
C(Carte("v71-307-01", "307-04", "imagerie", "Bord net", "unique", 5,
    "Quel aspect radiologique rassure devant une tumeur osseuse ?",
    ["Liseré de condensation"],
    ["Croissance lente", "Bénin"],
    "Aspect",
    "Une réaction périostée en bulbe d’oignon inquiète au contraire.",
    ("ESMO-EURACAN-GENTURIS-ERN PaedCan · Bone sarcomas guidelines. Ann Oncol 2021;32:1520-36", "https://doi.org/10.1016/j.annonc.2021.08.1995"), saisie=unique("+Liseré de condensation", "Réaction en feu d’herbe", "Rupture de corticale", "Contours flous")))
C(Carte("v71-307-02", "307-04", "imagerie", "Avant l’aiguille", "unique", 4,
    "Quelle imagerie mesure l’extension d’un ostéosarcome avant prélèvement ?",
    ["IRM"],
    ["Os entier", "Métastases sautées"],
    "Examen",
    "Après la biopsie, l’hématome brouille les images.",
    ("ESMO-EURACAN-GENTURIS-ERN PaedCan · Bone sarcomas guidelines. Ann Oncol 2021;32:1520-36", "https://doi.org/10.1016/j.annonc.2021.08.1995"), saisie=unique("+IRM", "Densitométrie", "Échographie", "Arthrographie")))
C(Carte("v71-307-03", "307-04", "imagerie", "Petit nid", "unique", 6,
    "Quel examen repère le nidus d’un ostéome ostéoïde ?",
    ["Scanner"],
    ["Douleur nocturne", "Calmée par aspirine"],
    "Examen",
    "La thermoablation par la même aiguille le guérit.",
    ("ESMO-EURACAN-GENTURIS-ERN PaedCan · Bone sarcomas guidelines. Ann Oncol 2021;32:1520-36", "https://doi.org/10.1016/j.annonc.2021.08.1995"), saisie=unique("+Scanner", "Échographie", "Arthroscopie", "Densitométrie")))
C(Carte("v71-307-04", "307-01", "imagerie", "Une douleur calmée par l’aspirine", "unique", 5,
    "Ostéome ostéoïde : quelle image caractéristique donne le scanner ?",
    ["Nidus avec ostéocondensation"],
    ["Moins de 2 cm", "Coupes fines"],
    "Image",
    "Le traitement est la destruction percutanée.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Nidus avec ostéocondensation", "Lacune à contours flous", "Masse calcifiée en pop-corn", "Images en feu d’herbe")))
C(Carte("v71-307-05", "307-01", "signes", "Une bosse bénigne près du genou", "unique", 4,
    "Excroissance osseuse coiffée de cartilage : quel nom histologique ?",
    ["Ostéochondrome"],
    ["Croissance arrêtée à l’âge adulte", "Compression possible"],
    "Nom",
    "Une croissance tardive fait craindre une dégénérescence.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Ostéochondrome", "Enchondrome", "Ostéoblastome", "Chondroblastome")))
C(Carte("v71-307-06", "307-01", "etiologies", "Du cartilage malin", "unique", 4,
    "Bassin d’un quinquagénaire, matrice cartilagineuse : quelle tumeur maligne ?",
    ["Chondrosarcome"],
    ["Calcifications en anneaux", "Peu chimiosensible"],
    "Tumeur",
    "La chirurgie large est le seul traitement curatif.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Chondrosarcome", "Ostéosarcome", "Sarcome d’Ewing", "Chordome")))
C(Carte("v71-307-07", "307-01", "imagerie", "Des trous nets dans le crâne", "unique", 3,
    "Lacunes sans liseré du crâne et scintigraphie normale : quelle maladie ?",
    ["Myélome"],
    ["Pic monoclonal", "IRM ou scanner faible dose"],
    "Maladie",
    "La scintigraphie est muette car il n’y a pas de réparation.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Myélome", "Maladie de Paget", "Ostéopétrose", "Hyperostose frontale")))
C(Carte("v71-307-08", "307-01", "sante-publique", "Deux champions", "unique", 3,
    "Homme ou femme : de quels organes viennent le plus les tumeurs osseuses secondaires ?",
    ["Sein et prostate"],
    ["Puis poumon, rein, thyroïde", "Rachis surtout"],
    "Organes",
    "Un adulte aux métastases osseuses sans primitif a souvent un cancer du poumon.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Sein et prostate", "Côlon et estomac", "Foie et pancréas", "Ovaire et utérus")))
C(Carte("v71-307-09", "307-01", "imagerie", "Tout près de l’articulation", "unique", 5,
    "Dans quelle région d’un os long se développe la tumeur à cellules géantes ?",
    ["Épiphyse"],
    ["Adulte de 20 à 40 ans", "Genou"],
    "Région",
    "Elle est bénigne mais récidive localement.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Épiphyse", "Diaphyse", "Métaphyse seule", "Canal médullaire")))
C(Carte("v71-307-10", "307-01", "etiologies", "Un os déjà remanié", "unique", 5,
    "Sarcome osseux du sujet âgé : sur quelle ostéopathie se greffe-t-il ?",
    ["Maladie de Paget"],
    ["Moins de 1 % des cas", "Douleur qui change"],
    "Ostéopathie",
    "Une radiothérapie ancienne est l’autre terrain.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Maladie de Paget", "Ostéoporose", "Ostéomalacie", "Chondrocalcinose")))
C(Carte("v71-307-11", "307-01", "sante-publique", "Primitive ou secondaire", "unique", 3,
    "Squelette d’un sexagénaire, lésion maligne : quelle nature est la plus probable ?",
    ["Métastase osseuse"],
    ["Sein, prostate, poumon", "Vingt fois plus que les primitives"],
    "Origine",
    "Le myélome vient ensuite.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Métastase osseuse", "Ostéosarcome", "Sarcome d’Ewing", "Chondrosarcome")))
C(Carte("v71-307-12", "307-01", "etiologies", "Près du genou, en pleine croissance", "unique", 3,
    "Métaphyse fertile d’un adolescent, réaction périostée agressive : quelle tumeur ?",
    ["Ostéosarcome"],
    ["Triangle de Codman", "Métastases pulmonaires"],
    "Tumeur",
    "Le sarcome d’Ewing touche plutôt la diaphyse.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Ostéosarcome", "Chondrosarcome", "Myélome", "Fibrosarcome")))
C(Carte("v71-307-13", "307-04", "imagerie", "Avant l’IRM", "unique", 2,
    "Douleur osseuse nocturne d’un adolescent : quelle imagerie d’abord ?",
    ["Radiographie standard"],
    ["Face et profil", "Ostéolyse ou condensation"],
    "Imagerie",
    "L’IRM précise ensuite l’extension locale.",
    ("ESMO-EURACAN-GENTURIS-ERN PaedCan · Bone sarcomas guidelines. Ann Oncol 2021;32:1520-36", "https://doi.org/10.1016/j.annonc.2021.08.1995"), saisie=unique("+Radiographie standard", "Scintigraphie au technétium", "TEP au FDG", "Échographie du genou")))
C(Carte("v71-307-14", "307-04", "prises-en-charge", "Une cicatrice à emporter", "unique", 4,
    "Qui choisit le trajet du prélèvement d’une tumeur maligne de l’os ?",
    ["L’équipe qui opérera"],
    ["Trajet de biopsie réséqué", "Centre expert"],
    "Opérateur",
    "Une voie d’abord mal placée peut coûter le membre.",
    ("ESMO-EURACAN-GENTURIS-ERN PaedCan · Bone sarcomas guidelines. Ann Oncol 2021;32:1520-36", "https://doi.org/10.1016/j.annonc.2021.08.1995"), saisie=unique("+L’équipe qui opérera", "Le radiologue de ville", "Le médecin traitant", "Le service d’urgence le plus proche")))
C(Carte("v71-307-15", "307-05", "imagerie", "Sans oublier les skip métastases", "unique", 3,
    "Lésion du fémur suspecte d’ostéosarcome : quel bilan d’imagerie local ?",
    ["IRM de tout l’os"],
    ["Avant tout prélèvement", "Articulations sus et sous-jacentes"],
    "Bilan",
    "Elle cherche des localisations à distance dans le même segment.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+IRM de tout l’os", "Échographie des parties molles", "Arthroscanner du genou", "Scintigraphie seule")))
C(Carte("v71-307-16", "307-05", "sante-publique", "Un réseau pour un cancer rare", "unique", 3,
    "Image agressive de l’os chez un lycéen : quel réseau contacter avant tout geste ?",
    ["RESOS et NETSARC"],
    ["Relecture anatomopathologique", "RCP nationale"],
    "Réseau",
    "Il assure une double lecture des prélèvements.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+RESOS et NETSARC", "CLIN et EOH", "CECOS et CPDPN", "CSAPA et CAARUD")))
C(Carte("v71-307-17", "307-05", "imagerie", "Ce n’est pas la croissance", "unique", 1,
    "13 ans, genou qui réveille chaque nuit depuis un mois : que demander d’abord ?",
    ["Radiographie de la zone douloureuse"],
    ["Face et profil", "Unilatérale et fixe"],
    "Examen",
    "Une douleur unilatérale et fixe n’est pas de croissance.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+Radiographie de la zone douloureuse", "Séances de kinésithérapie", "Semelles orthopédiques sur mesure", "Repos sportif de trois mois")))
C(Carte("v71-307-18", "307-05", "complications", "Une aiguille au mauvais endroit", "unique", 4,
    "Prélèvement d’un ostéosarcome hors centre expert : quelle perte de chance ?",
    ["Compromettre la chirurgie conservatrice"],
    ["Trajet contaminé", "Amputation évitable"],
    "Risque",
    "Un trajet mal placé peut conduire à l’amputation.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+Compromettre la chirurgie conservatrice", "Retarder la croissance", "Provoquer une arthrose", "Déclencher une allergie")))
C(Carte("v71-307-19", "307-05", "seuils", "Un cancer rare", "unique", 3,
    "Tumeurs malignes primitives de l’os : combien de Français touchés chaque année ?",
    ["≈ 400"],
    ["Deux pics d’âge", "Ostéosarcome en tête"],
    "Incidence",
    "Elles représentent moins de 1 % des cancers.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+≈ 400", "≈ 40 000", "≈ 12 000", "≈ 5")))
C(Carte("v71-307-20", "307-05", "sante-publique", "Ni enfant, ni tout à fait adulte", "unique", 3,
    "Lycéen de 17 ans, chimiothérapie longue : quelle structure adaptée à son âge ?",
    ["Équipe AJA"],
    ["Scolarité et fertilité", "15 à 24 ans"],
    "Structure",
    "Elle s’occupe aussi de la scolarité et de la vie affective.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+Équipe AJA", "Équipe mobile de gériatrie", "Service de néonatologie", "Unité de soins palliatifs")))
C(Carte("v71-307-21", "307-05", "prises-en-charge", "Penser à plus tard", "unique", 2,
    "Garçon de 15 ans avant ifosfamide : quelle démarche au CECOS ?",
    ["Conserver son sperme"],
    ["Consentement du mineur", "Avant la première cure"],
    "Démarche",
    "Elle est proposée dès que la puberté le permet.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+Conserver son sperme", "Doser sa testostérone chaque semaine", "Bloquer sa puberté", "Congeler sa moelle osseuse")))
C(Carte("v71-307-22", "307-05", "complications", "Premier lieu de dissémination", "unique", 2,
    "Ostéosarcome : quel organe reçoit neuf métastases sur dix ?",
    ["Poumons"],
    ["Scanner thoracique", "Voie hématogène"],
    "Organe",
    "Leur ablation chirurgicale améliore la survie.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+Poumons", "Foie", "Cerveau", "Rate")))
C(Carte("v71-307-23", "307-07", "prises-en-charge", "Assécher avant de couper", "unique", 3,
    "Métastase fémorale d’un carcinome rénal, clou prévu : que demander la veille au radiologue ?",
    ["Embolisation"],
    ["Tumeur très vascularisée", "Hémorragie opératoire"],
    "Geste",
    "Ces lésions saignent beaucoup au bloc.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+Embolisation", "Drainage biliaire", "Arthrographie", "Pose de filtre cave")))
C(Carte("v71-307-24", "307-06", "etiologies", "Le premier à palper", "unique", 1,
    "Fracture vertébrale maligne à 58 ans chez une femme : quel organe explorer d’abord ?",
    ["Sein"],
    ["Lésions mixtes ou lytiques", "Mammographie"],
    "Organe",
    "Ses métastases vertébrales sont lytiques ou mixtes.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Sein", "Ovaire", "Estomac", "Col utérin")))
C(Carte("v71-307-25", "307-06", "signes", "Elle réveille la nuit", "unique", 1,
    "Cancer connu : quel symptôme révèle le plus souvent une extension au squelette ?",
    ["Douleur osseuse"],
    ["Nocturne et tenace", "Résiste au repos"],
    "Symptôme",
    "Elle est nocturne et résiste au repos.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Douleur osseuse", "Fracture spontanée", "Hypercalcémie", "Paraplégie")))
C(Carte("v71-307-26", "307-06", "etiologies", "Cinq organes, cinq lettres", "unique", 2,
    "Poumon, prostate, rein, sein, thyroïde : quel sigle les réunit ?",
    ["PPRST"],
    ["Cancers donnant des métastases osseuses", "Cinq lettres"],
    "Sigle",
    "Il réunit cinq cancers primitifs.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+PPRST", "TNM", "ABCDE", "CRAB")))
C(Carte("v71-307-27", "307-05", "prises-en-charge", "Un geste à planifier", "unique", 2,
    "Biopsie d’une tumeur osseuse maligne : pourquoi choisir l’abord avec le chirurgien ?",
    ["Trajet à réséquer ensuite"],
    ["Centre expert", "Risque d’essaimage"],
    "Raison",
    "Une biopsie mal placée peut compromettre la conservation du membre.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+Trajet à réséquer ensuite", "Anesthésie locale insuffisante", "Délai d’analyse plus court", "Fragments trop petits en ville")))
C(Carte("v71-307-28", "307-03", "biologie", "Un marqueur de suivi", "unique", 2,
    "Image osseuse chez une femme : le CA 15-3 affirme-t-il l’origine mammaire, quelle valeur lui donner ?",
    ["Aucune"],
    ["Suivi seulement", "Mammographie et biopsie"],
    "Valeur",
    "Il sert au suivi d’un cancer du sein connu.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Aucune", "Forte", "Équivalente à une mammographie", "Suffisante après 50 ans")))
C(Carte("v71-307-29", "307-03", "biologie", "Un seul fait exception", "unique", 2,
    "ACE et CA 19-9 dans le bilan d’une image osseuse : quel intérêt ?",
    ["Sans valeur diagnostique (hors PSA)"],
    ["Biopsie indispensable", "Homme et métastase condensante"],
    "Place",
    "Le PSA garde une place chez l’homme.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Sans valeur diagnostique (hors PSA)", "Suffisants pour traiter", "Équivalents à une biopsie", "Utiles avant 30 ans")))
C(Carte("v71-307-30", "307-02", "imagerie", "Un contour net", "unique", 5,
    "Lacune osseuse à bords nets et cerclés : que suggère cet aspect ?",
    ["Lésion bénigne"],
    ["Croissance lente", "Corticale respectée"],
    "Orientation",
    "L’os a eu le temps de réagir.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Lésion bénigne", "Métastase agressive", "Ostéomyélite aiguë", "Sarcome de haut grade")))
C(Carte("v71-307-31", "307-02", "signes", "L’heure de la douleur", "unique", 5,
    "Genou d’adolescent douloureux depuis six semaines : quel horaire inquiète ?",
    ["Inflammatoire, nocturne"],
    ["Tuméfaction", "Radiographie sans attendre"],
    "Horaire",
    "Une radiographie s’impose devant toute douleur osseuse persistante.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 307, tumeurs osseuses", "https://www.rhumatologie.asso.fr"), saisie=unique("+Inflammatoire, nocturne", "Mécanique, le soir", "Seulement à l’effort", "Au premier pas du matin")))
C(Carte("v71-307-32", "307-07", "etiologies", "Une lyse chez une fumeuse", "unique", 5,
    "Fumeuse, fracture sur lésion lytique de l’humérus : quel cancer primitif ?",
    ["Poumon"],
    ["Scanner thoracique", "Acrométastase possible"],
    "Primitif",
    "C’est aussi la cause habituelle des atteintes des doigts.",
    ("INCa · Réseau de référence des sarcomes (NETSARC+, RESOS) : prise en charge des sarcomes osseux", "https://www.e-cancer.fr"), saisie=unique("+Poumon", "Prostate", "Ovaire", "Côlon")))
