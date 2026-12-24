"""Item 364 · Fractures chez l’enfant."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

SOFOP = ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org")
HASM = ("HAS 2017 · Maltraitance chez l’enfant : repérage et conduite à suivre ; Syndrome du bébé secoué (2017)", "https://www.has-sante.fr")
PED = ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, traumatismes de l’enfant", "https://www.sfpediatrie.com")

LOT = Lot(items=[364], theme={364: "ped"}, icone={364: "child"}, etiquette={364: "Fractures de l’enfant"})
C = LOT.cartes.append

C(Carte("frenf-types", "364-01", "maladies", "Fractures typiques de l’enfant", "match", 1,
    "Associe chaque fracture de l’enfant à sa description.",
    ["Motte de beurre : tassement cortical ; bois vert : une corticale rompue ; décollement épiphysaire : cartilage de croissance"],
    ["Os souple", "Cartilage de croissance"],
    "Fractures typiques",
    "L’os de l’enfant, souple et entouré d’un périoste épais, donne des fractures propres : déformation plastique (incurvation sans trait), fracture en motte de beurre (tassement de la corticale métaphysaire), fracture en bois vert (rupture d’une corticale, l’autre restant en continuité), fracture sous-périostée (trait sans déplacement, périoste intact), et décollements épiphysaires touchant le cartilage de croissance (classification de Salter et Harris, de I à V).",
    SOFOP, saisie=appariement(("Fracture en motte de beurre", "Tassement de la corticale métaphysaire"), ("Fracture en bois vert", "Une seule corticale rompue"), ("Déformation plastique", "Incurvation sans trait visible"), ("Décollement épiphysaire", "Trait passant par le cartilage de croissance"))))
C(Carte("frenf-salter", "364-01", "maladies", "Classification de Salter et Harris", "single", 2,
    "Salter-Harris : quel type traverse épiphyse et métaphyse, donc articulaire ?",
    ["Type IV"],
    ["Articulaire", "Épiphysiodèse"],
    "Salter et Harris",
    "Salter I : décollement pur dans le cartilage de croissance. II : décollement avec fragment métaphysaire (le plus fréquent). III : trait épiphysaire articulaire rejoignant le cartilage. IV : trait traversant épiphyse, cartilage et métaphyse (articulaire). V : écrasement du cartilage, souvent méconnu. Les types III et IV, articulaires, nécessitent une réduction anatomique, souvent chirurgicale ; les types IV et V exposent le plus à l’épiphysiodèse.",
    SOFOP, saisie=unique("+Type IV", "Type I", "Type II", "Type V")))
C(Carte("frenf-age", "364-02", "etiologies", "Traumatismes selon l’âge", "match", 2,
    "Associe chaque âge à la fracture ou au mécanisme typique.",
    ["Avant la marche : maltraitance ; premiers pas : fracture spiroïde du tibia ; adolescent : sport"],
    ["Avant la marche", "Fracture des premiers pas"],
    "Traumatismes selon l’âge",
    "Nourrisson qui ne marche pas : une fracture est exceptionnelle sans traumatisme majeur et doit faire évoquer une maltraitance. Enfant de 1 à 3 ans : fracture spiroïde du tibia par torsion (fracture des premiers pas), pronation douloureuse. Enfant d’âge scolaire : chutes de hauteur (supracondylienne du coude, avant-bras). Adolescent : sport et accidents de la voie publique, fractures proches de celles de l’adulte, fracture de Tillaux à la fin de la croissance.",
    PED, saisie=appariement(("Nourrisson de 4 mois", "Fracture évoquant une maltraitance"), ("Enfant de 18 mois", "Fracture spiroïde du tibia"), ("Enfant de 6 ans tombé d’un trampoline", "Fracture supracondylienne du coude"), ("Adolescent de 14 ans", "Fracture de Tillaux"))))
C(Carte("frenf-perioste", "364-03", "mecanismes", "Rôle du périoste", "multi", 2,
    "Quels sont les rôles du périoste épais de l’enfant ?",
    ["Stabilité, consolidation rapide, remodelage, charnière de réduction"],
    ["Ostéogenèse", "Croissance"],
    "Périoste",
    "Le périoste de l’enfant est épais, résistant et très ostéogénique : il limite le déplacement (fractures sous-périostées), sert de charnière lors de la réduction orthopédique, assure une consolidation rapide (pseudarthrose exceptionnelle hors condyle latéral) et participe au remodelage qui corrige une partie des défauts angulaires résiduels, surtout près du cartilage de croissance et dans le plan du mouvement de l’articulation voisine. Il ne corrige pas les troubles de rotation.",
    SOFOP, saisie=multiple("+Limiter le déplacement", "+Servir de charnière à la réduction", "+Accélérer la consolidation", "+Permettre le remodelage", "Corriger les défauts de rotation", "Empêcher toute consolidation")))
C(Carte("frenf-epidemio", "364-04", "sante-publique", "Épidémiologie des fractures de l’enfant", "truefalse", 2,
    "Épidémiologie des fractures de l’enfant : vrai ou faux ?",
    ["Fréquentes, membre supérieur, garçons plus touchés"],
    ["Avant-bras distal", "Garçons"],
    "Épidémiologie",
    "Environ un tiers des enfants se fracturent un os avant 16 ans. Les garçons sont plus touchés, avec un pic à l’adolescence. Le membre supérieur est atteint dans environ trois quarts des cas, l’extrémité distale de l’avant-bras étant la localisation la plus fréquente, puis les doigts et le coude. Les décollements épiphysaires représentent 15 à 20 % des fractures.",
    PED, saisie=vrai_faux("V Les garçons sont plus touchés que les filles | Les filles sont plus touchées que les garçons", "V Le membre supérieur est le plus souvent atteint | Le membre inférieur est le plus souvent atteint", "V L’extrémité distale de l’avant-bras est la localisation la plus fréquente | La diaphyse fémorale est la localisation la plus fréquente", "F Les fractures du fémur sont les plus fréquentes | Les fractures du fémur sont rares", "F La fracture est rare chez l’enfant scolarisé | La fracture est fréquente chez l’enfant scolarisé")))
C(Carte("frenf-maltraitance", "364-05", "signes", "Fractures évocatrices de maltraitance", "multi", 1,
    "Quels éléments devant une fracture font suspecter une maltraitance ?",
    ["Enfant qui ne marche pas, fractures d’âges différents, arrachements métaphysaires, côtes postérieures"],
    ["Histoire discordante", "Délai de recours"],
    "Maltraitance",
    "Signes d’alerte : fracture chez un enfant qui ne marche pas, mécanisme absent, changeant ou incompatible avec le développement, retard de consultation, fractures multiples d’âges différents, fractures métaphysaires en coin ou en anse de seau (arrachements), fractures des côtes postérieures, de la scapula, du sternum ou des épineuses, fractures complexes du crâne, lésions associées (ecchymoses, brûlures, hématome sous-dural). Conduite : hospitalisation pour protéger l’enfant, bilan (radiographies du squelette entier avant 2 ans, fond d’œil, imagerie cérébrale), signalement au procureur de la République ou information préoccupante.",
    HASM, saisie=multiple("+Fracture chez un nourrisson qui ne marche pas", "+Fractures d’âges différents", "+Fracture métaphysaire en coin", "+Fracture costale postérieure", "+Retard de consultation", "Fracture en motte de beurre du radius à 8 ans")))
C(Carte("frenf-maltraitance-cat", "364-05", "prises-en-charge", "Conduite devant une suspicion de maltraitance", "single", 1,
    "Nourrisson, fracture du fémur sans traumatisme rapporté : conduite ?",
    ["Hospitaliser et rechercher d’autres lésions"],
    ["Protéger", "Squelette entier"],
    "Conduite à tenir",
    "Devant une fracture inexpliquée d’un nourrisson, l’hospitalisation protège l’enfant et permet le bilan : radiographies du squelette entier, fond d’œil, imagerie cérébrale, bilan d’hémostase et phosphocalcique pour les diagnostics différentiels (ostéogenèse imparfaite, rachitisme). Le signalement au procureur de la République est fait en cas de danger grave et immédiat, sinon une information préoccupante à la CRIP. Le retour à domicile sans bilan n’est pas acceptable.",
    HASM, saisie=unique("+Hospitaliser, chercher d’autres lésions", "Plâtre et retour à domicile le jour même", "Consultation de contrôle à 1 semaine", "Ostéodensitométrie")))
C(Carte("frenf-pec-initiale", "364-06", "prises-en-charge", "Prise en charge initiale", "multi", 1,
    "Quelles mesures initiales devant une fracture déplacée de l’avant-bras chez l’enfant ?",
    ["Antalgie, immobilisation, examen vasculonerveux, enfant à jeun"],
    ["Antalgie", "Anesthésie possible"],
    "Prise en charge initiale",
    "Prise en charge initiale : évaluation de la douleur (échelle adaptée à l’âge : EVENDOL, EVA à partir de 6 ans) et antalgie rapide (paracétamol, ibuprofène, MEOPA, morphine orale ou nalbuphine selon l’intensité), immobilisation provisoire dans une attelle, retrait des bagues et bracelets, examen vasculonerveux et cutané en aval, mise à jeun en vue d’une réduction sous anesthésie, recherche des lésions associées et des circonstances (maltraitance), vérification des vaccinations (tétanos) en cas de plaie.",
    PED, saisie=multiple("+Évaluer la douleur avec une échelle adaptée", "+Immobiliser dans une attelle", "+Examen vasculonerveux en aval", "+Laisser l’enfant à jeun", "Attendre la radiographie avant l’antalgie", "Faire manger l’enfant")))
C(Carte("frenf-imagerie", "364-07", "imagerie", "Imagerie d’une fracture de l’enfant", "truefalse", 1,
    "Imagerie devant une fracture de l’enfant : vrai ou faux ?",
    ["Deux incidences orthogonales, articulations sus et sous-jacentes"],
    ["Face et profil", "Cartilages de croissance trompeurs"],
    "Indications de l’imagerie",
    "La radiographie standard est l’examen de première intention : deux incidences orthogonales (face et profil) prenant les articulations sus et sous-jacentes. Les clichés comparatifs ne sont pas systématiques (irradiation) : ils se discutent en cas de doute sur un noyau d’ossification. L’échographie peut aider (fracture de l’avant-bras, épanchement), le scanner sert aux fractures articulaires complexes (Tillaux, triplane), l’IRM aux lésions cartilagineuses ou occultes. Radiographies du squelette entier en cas de suspicion de maltraitance avant 2 ans.",
    SOFOP, saisie=vrai_faux("V Deux incidences orthogonales sont nécessaires | Le cliché de profil est facultatif", "V Les articulations sus et sous-jacentes sont incluses | Les articulations sus et sous-jacentes sont exclues", "V Le scanner aide pour les fractures articulaires complexes | Le scanner est inutile pour les fractures articulaires", "F Les clichés comparatifs sont systématiques | Les clichés comparatifs ne sont pas systématiques", "F Une incidence de face suffit | Le cliché de face doit être complété par un profil")))
C(Carte("frenf-ttt", "364-08", "prises-en-charge", "Principes du traitement", "sort", 2,
    "Traitement orthopédique ou chirurgical en première intention ?",
    ["Orthopédique : la majorité ; chirurgical : fractures articulaires déplacées, ouvertes, instables"],
    ["Plâtre", "Remodelage"],
    "Traitement",
    "La grande majorité des fractures de l’enfant se traitent orthopédiquement (réduction si besoin et immobilisation plâtrée), grâce au périoste et au remodelage. La chirurgie (réduction et ostéosynthèse, souvent par broches ou embrochage centromédullaire élastique) est indiquée pour les fractures articulaires déplacées (Salter III et IV), les fractures ouvertes, les fractures instables ou irréductibles, les fractures avec complication vasculonerveuse et certaines fractures de l’adolescent. Le suivi radiologique du cartilage de croissance se prolonge 1 à 2 ans.",
    SOFOP, saisie=tri("Orthopédique", "Chirurgical", a=["Fracture en motte de beurre du radius", "Fracture en bois vert peu angulée", "Salter II peu déplacé"], b=["Salter IV déplacé", "Fracture ouverte", "Fracture du condyle latéral déplacée"])))
C(Carte("frenf-supracondylienne", "364-09", "complications", "Gravité d’une fracture supracondylienne", "multi", 1,
    "Quels signes de gravité rechercher dans une fracture supracondylienne ?",
    ["Ischémie, atteinte nerveuse, ouverture cutanée, syndrome des loges"],
    ["Vascularisation", "Nerf interosseux antérieur"],
    "Fracture supracondylienne",
    "La fracture supracondylienne de l’humérus (chute sur la main, coude en extension) est la fracture grave du coude de l’enfant. Signes de gravité à rechercher et noter avant tout geste : ischémie (pouls radial absent, main pâle et froide, temps de recoloration allongé), atteinte nerveuse (nerf interosseux antérieur, branche du médian : impossibilité de faire le signe OK ; nerf radial ; nerf ulnaire), menace ou ouverture cutanée, déplacement important. Après réduction, surveiller le syndrome des loges (douleur croissante à l’extension passive des doigts), risque de syndrome de Volkmann. Séquelle tardive : cubitus varus.",
    SOFOP, saisie=multiple("+Pouls radial absent", "+Impossibilité de faire le signe OK", "+Menace cutanée", "+Douleur à l’extension passive des doigts", "Ecchymose du pli du coude isolée", "Douleur à la palpation isolée")))
C(Carte("frenf-condyle", "364-10", "imagerie", "Fracture du condyle latéral", "truefalse", 2,
    "Fracture du condyle latéral du coude : vrai ou faux ?",
    ["Articulaire, peu visible, incidences obliques, risque de pseudarthrose"],
    ["Salter IV", "Clichés obliques"],
    "Condyle latéral",
    "La fracture du condyle latéral de l’humérus est une fracture articulaire (Salter IV) souvent peu déplacée et peu visible sur les clichés de face et de profil : il faut des incidences obliques, voire une échographie ou une IRM. Elle est instable et expose à la pseudarthrose et aux déviations en valgus (paralysie ulnaire tardive) ; un déplacement de plus de 2 mm impose une ostéosynthèse ; un trait non déplacé impose une surveillance radiologique rapprochée sous plâtre.",
    SOFOP, saisie=vrai_faux("V C’est une fracture articulaire | C’est une fracture extra-articulaire", "V Des incidences obliques sont souvent nécessaires | Le cliché de face suffit", "V Elle expose à la pseudarthrose | Elle consolide sans complication", "F Elle consolide sans surveillance | Elle nécessite une surveillance radiologique rapprochée", "F Elle se voit bien sur le cliché de face | Elle peut être peu visible sur le cliché de face")))
C(Carte("frenf-cheville", "364-11", "imagerie", "Fracture de cheville de l’enfant", "multi", 2,
    "Quels éléments du diagnostic d’une fracture de cheville de l’adolescent ?",
    ["Radiographies face, profil et mortaise ; scanner si Tillaux ou triplane"],
    ["Tillaux", "Fracture complexe"],
    "Fracture de cheville",
    "Chez l’enfant, l’entorse est rare : le cartilage de croissance est plus faible que les ligaments, d’où des décollements épiphysaires de la fibula distale (Salter I, souvent radiologiquement invisible : douleur à la palpation du cartilage) ou du tibia distal. Radiographies de face, de profil et de face en rotation interne (mortaise). Fractures de transition de l’adolescent : fracture de Tillaux (arrachement antérolatéral de l’épiphyse tibiale, Salter III) et fracture triplane, analysées au scanner pour décider d’une chirurgie si le déplacement articulaire dépasse 2 mm.",
    SOFOP, saisie=multiple("+Radiographies de face et de profil", "+Incidence de la mortaise", "+Scanner pour une fracture triplane", "+Palpation du cartilage de croissance fibulaire", "IRM en première intention", "Scintigraphie osseuse d’emblée")))
C(Carte("frenf-cheville-compl", "364-12", "complications", "Complications d’une fracture de cheville", "single", 2,
    "Complication tardive à rechercher après un décollement épiphysaire tibial distal ?",
    ["Épiphysiodèse"],
    ["Inégalité de longueur", "Surveillance radiologique"],
    "Complications",
    "Complications précoces : déplacement secondaire sous plâtre, syndrome des loges, complications cutanées. Complications tardives : épiphysiodèse (pont osseux à travers le cartilage de croissance) responsable d’une inégalité de longueur ou d’une désaxation progressive (varus ou valgus), d’où une surveillance clinique et radiologique jusqu’à 1 à 2 ans (lignes de Harris-Park parallèles au cartilage : croissance symétrique) ; arthrose en cas de défaut de réduction articulaire. L’algodystrophie est rare chez l’enfant.",
    SOFOP, saisie=unique("+Épiphysiodèse", "Pseudarthrose", "Ostéonécrose de la tête talienne", "Arthrite septique")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "frenf-perioste": "edn-364-03-v58",
    "frenf-types": "lot-364-01",
    "frenf-age": "lot-364-02",
    "frenf-epidemio": "lot-364-04",
    "frenf-maltraitance": "lot-364-05",
    "frenf-pec-initiale": "lot-364-06",
    "frenf-imagerie": "lot-364-07",
    "frenf-ttt": "lot-364-08",
    "frenf-supracondylienne": "lot-364-09",
    "frenf-condyle": "lot-364-10",
    "frenf-cheville": "lot-364-11",
    "frenf-cheville-compl": "lot-364-12"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("frenf-v-supra", "364-09", "complications", "Fracture supracondylienne compliquée", "single", 6,
    "Fracture supracondylienne, main froide, pouls radial absent. Conduite ?",
    ["Réduction en urgence"],
    ["Artère humérale", "Ischémie", "Bloc"],
    "Lever la compression",
    "Fracture supracondylienne de l’enfant : rechercher une ischémie (pouls, coloration, chaleur, recoloration), une atteinte nerveuse (médian, interosseux antérieur, radial, ulnaire), une ouverture, un syndrome des loges. Ischémie : réduction et stabilisation en urgence au bloc, exploration vasculaire si persistance.",
    SOFOP, saisie=unique("+Réduction en urgence", "Plâtre et surveillance", "Artériographie différée", "Antalgiques et attente")))
C(Carte("frenf-v-maltr", "364-06", "prises-en-charge", "Traumatisme de l’enfant", "single", 6,
    "Nourrisson, fracture du fémur, mécanisme flou : évoquer ?",
    ["Maltraitance"],
    ["Âge", "Discordance", "Signalement"],
    "Avant la marche",
    "Prise en charge initiale : antalgie, immobilisation, à jeun si geste prévu, examen vasculo-nerveux, radiographies. Une fracture avant l’âge de la marche, un mécanisme flou ou discordant, un retard de consultation doivent faire évoquer une maltraitance (bilan, hospitalisation, signalement).",
    HASM, saisie=unique("+Maltraitance", "Rachitisme", "Chute banale", "Fracture pathologique tumorale")))
C(Carte("frenf-v-chev", "364-11", "imagerie", "Fracture de cheville de l’adolescent", "single", 6,
    "Adolescent, fracture de cheville suspecte de fracture triplane. Examen ?",
    ["Scanner"],
    ["Cartilage de croissance", "Coupes", "Déplacement"],
    "Bilan préopératoire",
    "Fracture de cheville de l’adolescent : radiographies face, profil et mortaise ; fractures de transition (Tillaux, triplane) liées à la fermeture asymétrique du cartilage de croissance tibial distal : scanner pour analyser le déplacement articulaire.",
    SOFOP, saisie=unique("+Scanner", "IRM", "Échographie", "Scintigraphie")))
C(Carte("frenf-v-img", "364-07", "imagerie", "Imagerie d’une fracture de l’enfant", "single", 6,
    "Suspicion de fracture de l’avant-bras chez l’enfant : radiographies ?",
    ["Face, profil, coude et poignet"],
    ["Incidences", "Articulations", "Orthogonal"],
    "Lésion associée",
    "Imagerie d’une fracture de l’enfant : radiographies de face et de profil (deux incidences orthogonales) prenant les articulations sus- et sous-jacentes (lésion de Monteggia). Pas de cliché controlatéral systématique. Échographie, IRM ou scanner selon les cas.",
    SOFOP, saisie=unique("+Face, profil, coude et poignet", "Une incidence de face centrée sur la douleur", "IRM en première intention", "Scanner du membre")))
C(Carte("frenf-w-sc-nerf", "364-09", "complications", "Fracture supracondylienne", "single", 6,
    "Fracture supracondylienne : nerf le plus souvent lésé ?",
    ["Nerf interosseux antérieur"],
    ["Pince pouce-index", "Branche du médian", "Déplacement postérieur"],
    "Complication nerveuse",
    "Fracture supracondylienne : rechercher une ischémie (pouls radial, coloration, chaleur, temps de recoloration) et des lésions nerveuses (interosseux antérieur, radial, ulnaire) avant et après réduction ; surveiller un syndrome des loges.",
    SOFOP, saisie=unique("+Nerf interosseux antérieur", "Nerf axillaire", "Nerf musculocutané", "Nerf fibulaire commun au genou")))
C(Carte("frenf-w-pec", "364-06", "prises-en-charge", "Prise en charge initiale", "single", 6,
    "Fracture de l’enfant aux urgences : premier geste avant la radiographie ?",
    ["Immobilisation et antalgie"],
    ["Attelle", "Douleur", "Évaluation"],
    "Confort",
    "Prise en charge initiale : évaluer la douleur (échelles adaptées) et la traiter (paracétamol, ibuprofène, morphine, MEOPA), immobiliser par attelle, rechercher complications vasculonerveuses et ouverture cutanée, puis radiographies.",
    PED, saisie=unique("+Immobilisation et antalgie", "Réduction sans antalgie", "Plâtre circulaire d’emblée", "Mise à jeun et attente du chirurgien sans antalgie")))
C(Carte("frenf-w-chev", "364-11", "signes", "Fracture de cheville", "single", 6,
    "Enfant, fracture de cheville : lésion du cartilage de croissance à classer selon ?",
    ["Salter et Harris"],
    ["Physe", "Cinq types", "Pronostic"],
    "Classification",
    "Fractures de cheville de l’enfant : souvent décollements épiphysaires classés selon Salter et Harris (I à V) ; risque d’épiphysiodèse (inégalité de longueur, désaxation). Adolescent : fractures transitionnelles (Tillaux, triplane) évaluées au scanner.",
    SOFOP, saisie=unique("+Salter et Harris", "Garden", "Neer", "Weber utilisée chez l’adulte")))
C(Carte("frenf-w-img", "364-07", "imagerie", "Imagerie", "single", 6,
    "Suspicion de fracture de l’enfant : incidences radiographiques ?",
    ["Face et profil"],
    ["Deux incidences", "Articulations sus et sous-jacentes", "Orthogonal"],
    "Règle de base",
    "Radiographies standard face et profil, prenant les articulations sus- et sous-jacentes. Pas de cliché comparatif systématique. Scanner pour les fractures articulaires complexes, échographie ou IRM pour les lésions cartilagineuses.",
    PED, saisie=unique("+Face et profil", "Face sans profil", "Scanner d’emblée", "Clichés comparatifs bilatéraux de routine")))
C(Carte("frenf-w-maltr", "364-05", "signes", "Maltraitance", "single", 6,
    "Fracture évocatrice de maltraitance chez le nourrisson ?",
    ["Fracture métaphysaire en coin"],
    ["Arrachement", "Secousse", "Bilan squelettique"],
    "Lésion spécifique",
    "Fractures évocatrices de maltraitance : fractures métaphysaires (en coin, anse de seau), fractures de côtes postérieures, fractures multiples d’âges différents, fracture chez un enfant qui ne marche pas, mécanisme incompatible. Bilan : radiographies du squelette entier, fond d’œil, imagerie cérébrale.",
    HASM, saisie=unique("+Fracture métaphysaire en coin", "Fracture de clavicule à la naissance", "Fracture en motte de beurre", "Fracture du radius distal après chute à vélo")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("frenf-y-pc1", "364-06", "prises-en-charge", "Fracture de l’enfant aux urgences", "multi", 4,
    "Fracture de membre chez l’enfant : mesures initiales ?",
    ["Retrait des bagues", "Mise à jeun si geste prévu", "Recherche de complications vasculonerveuses", "Vérification des vaccinations"],
    ["Doigts", "Anesthésie", "Pouls"],
    "Accueil",
    "Prise en charge initiale : antalgie et immobilisation, retrait des bagues, mise à jeun en vue d’une réduction sous anesthésie, recherche de complications vasculonerveuses et de lésions associées, vérification des vaccinations (tétanos si plaie).",
    SOFOP, saisie=multiple("+Retrait des bagues", "+Mise à jeun si geste prévu", "+Recherche de complications vasculonerveuses", "+Vérification des vaccinations", "Mobilisation active immédiate", "Bain chaud du membre")))
C(Carte("frenf-y-pc2", "364-06", "medicaments", "Antalgie de l’enfant traumatisé", "order", 5,
    "Douleur de fracture chez l’enfant : antalgiques par intensité croissante ?",
    ["Paracétamol et ibuprofène", "Nalbuphine", "Morphine orale"],
    ["Paliers", "Opioïde", "Intensité"],
    "Antalgie",
    "Évaluation par une échelle adaptée (EVA à partir de 6 ans) ; antalgie selon l’intensité : paracétamol et ibuprofène, nalbuphine, morphine orale ; MEOPA pour les gestes.",
    PED, saisie=ordre("Paracétamol et ibuprofène", "Nalbuphine", "Morphine orale")))
C(Carte("frenf-y-pc3", "364-06", "scores", "EVA chez l’enfant", "single", 5,
    "Âge à partir duquel l’EVA est utilisable chez l’enfant ?",
    ["6 ans"],
    ["Auto-évaluation", "Réglette", "Âge"],
    "Échelles",
    "EVA (auto-évaluation) à partir de 6 ans ; échelle des visages dès 4 ans ; EVENDOL en hétéro-évaluation avant.",
    PED, saisie=unique("+6 ans", "2 ans", "12 ans", "15 ans")))
C(Carte("frenf-y-ma1", "364-05", "imagerie", "Bilan de maltraitance", "multi", 5,
    "Fracture suspecte de maltraitance chez un nourrisson : bilan ?",
    ["Radiographies du squelette entier", "Fond d’œil", "Imagerie cérébrale", "Bilan phosphocalcique"],
    ["Os", "Rétine", "Diagnostic différentiel"],
    "Hospitalisation",
    "Avant 2 ans : radiographies du squelette entier, fond d’œil, imagerie cérébrale (hématome sous-dural), bilan d’hémostase et phosphocalcique pour les diagnostics différentiels. Le retour à domicile sans bilan n’est pas acceptable.",
    HASM, saisie=multiple("+Radiographies du squelette entier", "+Fond d’œil", "+Imagerie cérébrale", "+Bilan phosphocalcique", "Densitométrie osseuse", "Électromyogramme")))
C(Carte("frenf-y-ma2", "364-05", "sante-publique", "Signalement ou information préoccupante", "match", 5,
    "Associez la situation à la démarche de protection de l’enfant.",
    ["Danger grave et immédiat : procureur", "Situation préoccupante : CRIP"],
    ["Justice", "Département", "Protection"],
    "Démarche",
    "Le signalement au procureur de la République est fait en cas de danger grave et immédiat ; sinon une information préoccupante à la CRIP (cellule départementale). L’hospitalisation protège l’enfant pendant le bilan.",
    HASM, saisie=appariement(("Danger grave et immédiat", "Signalement au procureur"), ("Situation préoccupante", "Information préoccupante à la CRIP"), ("Bilan en cours", "Hospitalisation protectrice"))))
C(Carte("frenf-y-ma3", "364-05", "signes", "Fractures évocatrices de maltraitance", "truefalse", 5,
    "Fractures et maltraitance : vrai ou faux ?",
    ["Vrai"],
    ["Crâne", "Âge", "Mécanisme"],
    "Lésions",
    "Évocateurs : mécanisme absent ou incompatible avec le développement, enfant qui ne marche pas, fractures d’âges différents, fractures métaphysaires (en coin, en anse de seau), fractures de côtes postérieures, fractures complexes du crâne, hématome sous-dural associé.",
    HASM, saisie=vrai_faux("V Les fractures métaphysaires en anse de seau sont évocatrices | Les fractures en motte de beurre sont évocatrices",
                         "V Un mécanisme incompatible avec le développement est évocateur | Un mécanisme cohérent avec l’âge est évocateur",
                         "V Les fractures de côtes postérieures sont évocatrices | Les fractures de la clavicule du grand enfant sont évocatrices")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("frenf-z-sc1", "364-09", "complications", "Ischémie du membre", "truefalse", 5,
    "Fracture supracondylienne de l’enfant : vrai ou faux ?",
    ["Vrai"],
    ["Coude", "Recoloration", "Bloc"],
    "Gravité",
    "La fracture supracondylienne de l’humérus est la fracture grave du coude de l’enfant ; les signes d’ischémie (main froide, pouls absent, temps de recoloration allongé) imposent une réduction et stabilisation en urgence au bloc, avec exploration vasculaire si l’ischémie persiste ; risque de syndrome de Volkmann.",
    SOFOP, saisie=vrai_faux("V Un temps de recoloration allongé est un signe d’ischémie | Un temps de recoloration allongé est normal",
                            "V L’ischémie impose une réduction en urgence | L’ischémie autorise une réduction différée de 48 h",
                            "V Le syndrome de Volkmann est une complication redoutée | Le syndrome de Volkmann est un signe de consolidation")))
C(Carte("frenf-z-sc2", "364-09", "complications", "Syndrome des loges", "single", 6,
    "Après fracture supracondylienne, douleur croissante à l’extension passive des doigts : complication ?",
    ["Syndrome des loges"],
    ["Avant-bras", "Pression", "Volkmann"],
    "Urgence",
    "Une douleur croissante, majorée par l’extension passive des doigts, fait craindre un syndrome des loges de l’avant-bras évoluant vers la rétraction ischémique de Volkmann : aponévrotomie en urgence.",
    HASM, saisie=unique("+Syndrome des loges", "Algodystrophie débutante", "Pseudarthrose", "Cal vicieux en varus")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("frenf-u-tillaux", "364-11", "maladies", "Fracture de Tillaux", "single", 6,
    "Adolescent, arrachement antérolatéral de l’épiphyse tibiale distale : fracture ?",
    ["Fracture de Tillaux"],
    ["Fermeture du cartilage", "Transitionnelle", "Scanner"],
    "Fracture transitionnelle",
    "Les fractures transitionnelles (Tillaux, triplane) de l’adolescent sont liées à la fermeture asymétrique du cartilage de croissance tibial distal ; elles s’analysent au scanner, chirurgie si le déplacement articulaire dépasse 2 mm.",
    SOFOP, saisie=unique("+Fracture de Tillaux", "Fracture en motte de beurre", "Fracture de Maisonneuve", "Fracture de Pouteau-Colles")))
C(Carte("frenf-u-chev", "364-11", "imagerie", "Radiographies de cheville", "truefalse", 5,
    "Traumatisme de cheville de l’enfant : vrai ou faux ?",
    ["Face rotation interne, scanner si doute"],
    ["Mortaise", "Cartilage", "Déplacement"],
    "Imagerie",
    "Radiographies de face en rotation interne (mortaise) et de profil ; chez l’enfant, la fibula distale se décolle plus qu’elle ne se rompt (décollements épiphysaires) ; scanner pour les fractures transitionnelles, chirurgie si déplacement articulaire > 2 mm.",
    SOFOP, saisie=vrai_faux("V Le cliché de face se fait en rotation interne | Le cliché de face se fait en rotation externe forcée",
                            "V Les décollements épiphysaires de la fibula distale sont fréquents | Les décollements épiphysaires n’existent pas à la cheville",
                            "V Un déplacement articulaire > 2 mm fait discuter la chirurgie | Un déplacement articulaire de 5 mm se traite par strapping")))
C(Carte("frenf-u-pec", "364-06", "prises-en-charge", "Douleur de l’enfant traumatisé", "single", 5,
    "Enfant de {2-6} ans traumatisé : échelle d’évaluation de la douleur ?",
    ["EVENDOL"],
    ["Hétéro-évaluation", "Comportement", "Âge"],
    "Évaluation",
    "Prise en charge initiale : évaluer la douleur (EVENDOL en hétéro-évaluation avant 4 ans, échelle des visages dès 4 ans), antalgie, immobilisation, recherche des lésions associées ; une fracture avant l’âge de la marche fait évoquer une maltraitance.",
    PED, saisie=unique("+EVENDOL", "Échelle numérique de 0 à 10", "Score de Glasgow", "Échelle de Borg")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("frenf-f-ty1", "364-01", "mecanismes", "Fracture de l’enfant : périoste", "single", 6,
    "Os de l’enfant : particularité expliquant les fractures sous-périostées ?",
    ["Périoste épais"],
    ["Gaine", "Croissance"],
    "Physiologie",
    "Os de l’enfant : périoste épais et résistant (fractures sous-périostées, en bois vert, en motte de beurre), cartilage de croissance (décollements épiphysaires de Salter-Harris), remodelage important ; les fractures articulaires (Salter III-IV) nécessitent une réduction anatomique.",
    SOFOP, saisie=unique("+Périoste épais", "Os plus minéralisé", "Absence de moelle", "Corticale épaisse")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("frenf-b-pec1", "364-08", "prises-en-charge", "Fractures de l’enfant : traitement", "single", 4,
    "Fracture de l’enfant : traitement le plus fréquent ?",
    ["Orthopédique"],
    ["Plâtre", "Remodelage"],
    "Traitement",
    "La plupart des fractures de l’enfant se traitent orthopédiquement (réduction si besoin, immobilisation plâtrée), grâce au remodelage. Chirurgie : fractures déplacées instables, articulaires, décollements épiphysaires déplacés, fractures avec complication vasculonerveuse, certaines fractures de l’adolescent ; embrochage centromédullaire élastique pour les diaphyses. Le suivi radiologique du cartilage de croissance se prolonge 1 à 2 ans.",
    SOFOP, saisie=unique("+Orthopédique", "Plaque vissée", "Clou verrouillé", "Fixateur externe")))
C(Carte("frenf-b-pec2", "364-08", "prises-en-charge", "Embrochage élastique", "single", 5,
    "Fracture diaphysaire instable de l’enfant : ostéosynthèse ?",
    ["Embrochage centromédullaire élastique"],
    ["ECMES", "Croissance"],
    "Technique",
    "L’embrochage centromédullaire élastique stable (ECMES) respecte les cartilages de croissance et convient aux fractures diaphysaires instables de l’enfant.",
    SOFOP, saisie=unique("+Embrochage centromédullaire élastique", "Clou verrouillé transépiphysaire", "Prothèse", "Arthrodèse")))
C(Carte("frenf-b-pec3", "364-08", "prises-en-charge", "Suivi du cartilage de croissance", "single", 4,
    "Fracture touchant le cartilage de croissance : durée de suivi ?",
    ["1 à 2 ans"],
    ["Épiphysiodèse", "Inégalité"],
    "Suivi",
    "Après une fracture touchant le cartilage de croissance, le suivi clinique et radiologique se prolonge 1 à 2 ans (risque d’épiphysiodèse, d’inégalité de longueur ou de désaxation).",
    SOFOP, saisie=unique("+1 à 2 ans", "15 jours", "6 semaines", "10 ans")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("frenf-r-cl1", "364-10", "prises-en-charge", "Fracture du condyle latéral", "truefalse", 5,
    "Condyle latéral, déplacement et suivi : vrai ou faux ?",
    ["Évaluer"],
    ["Salter", "Valgus"],
    "Diagnostic",
    "Fracture articulaire Salter IV ; radiographies de face, profil et obliques, voire une échographie ; un trait non déplacé impose une surveillance radiologique rapprochée sous plâtre (déplacement secondaire) ; un déplacement de plus de 2 mm impose une ostéosynthèse ; complications : pseudarthrose, cubitus valgus, paralysie ulnaire tardive.",
    SOFOP, saisie=vrai_faux("V Salter IV | Salter I", "V Déplacement > 2 mm : ostéosynthèse | Déplacement > 2 mm : plâtre sans chirurgie", "V Paralysie ulnaire tardive possible | Paralysie radiale tardive typique", "V Trait non déplacé : surveillance rapprochée | Trait non déplacé : pas de contrôle")))
C(Carte("frenf-r-img1", "364-07", "imagerie", "Fracture de l’enfant : imagerie", "match", 5,
    "Associer situation et imagerie chez l’enfant",
    ["Associer"],
    ["Ossification", "Maltraitance"],
    "Imagerie",
    "La radiographie standard est l’examen de première intention (deux incidences, articulations sus- et sous-jacentes : lésion de Monteggia) ; clichés comparatifs en cas de doute sur un noyau d’ossification ; l’échographie peut aider ; l’IRM aux lésions cartilagineuses ; radiographies du squelette entier en cas de suspicion de maltraitance avant 2 ans.",
    SOFOP, saisie=appariement(("Doute sur un noyau", "Clichés comparatifs"), ("Lésion cartilagineuse", "IRM"), ("Maltraitance suspectée à 8 mois", "Squelette entier"), ("Fracture ulnaire", "Coude et poignet"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("frenf-t-che1", "364-12", "complications", "Épiphysiodèse", "truefalse", 5,
    "Fracture de cheville de l’enfant : vrai ou faux ?",
    ["Évaluer"],
    ["Cartilage de croissance", "Harris"],
    "Complications",
    "Épiphysiodèse : pont osseux à travers le cartilage de croissance, responsable d’une inégalité de longueur ou d’une déviation axiale ; surveillance clinique et radiologique jusqu’à 1 à 2 ans ; les lignes de Harris-Park parallèles au cartilage témoignent d’une croissance normale. Autres : déplacement secondaire sous plâtre, arthrose en cas de défaut de réduction articulaire.",
    SOFOP, saisie=vrai_faux("V Lignes de Harris parallèles : croissance normale | Lignes de Harris parallèles : épiphysiodèse", "V Surveillance jusqu’à 1 à 2 ans | Surveillance de 2 semaines", "V Pont osseux : inégalité de longueur | Pont osseux sans conséquence")))
C(Carte("frenf-t-che2", "364-12", "complications", "Complications de la fracture de cheville", "multiple", 4,
    "Fracture de cheville : complications à surveiller ?",
    ["Déplacement secondaire sous plâtre", "Arthrose post-traumatique", "Épiphysiodèse chez l’enfant"],
    ["Réduction", "Croissance"],
    "Complications",
    "Déplacement secondaire sous plâtre (radiographie à J7-J10), thrombose, algodystrophie, arthrose en cas de défaut de réduction articulaire, épiphysiodèse chez l’enfant.",
    SOFOP, saisie=multiple("+Déplacement secondaire sous plâtre", "+Arthrose post-traumatique", "+Épiphysiodèse chez l’enfant", "Ostéosarcome", "Goutte")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("frenf-o-per1", "364-03", "mecanismes", "Périoste de l’enfant", "truefalse", 4,
    "Périoste de l’enfant : vrai ou faux ?",
    ["Évaluer"],
    ["Remodelage", "Consolidation"],
    "Périoste",
    "Le périoste de l’enfant est épais et très ostéogénique (consolidation rapide, pseudarthrose exceptionnelle hors condyle latéral) ; il participe au remodelage qui corrige une partie des défauts angulaires résiduels, surtout près du cartilage de croissance et dans le plan du mouvement de l’articulation voisine. Il ne corrige pas les troubles de rotation.",
    SOFOP, saisie=vrai_faux("V Périoste épais | Périoste plus fin que chez l’adulte", "V Rotation non corrigée | Rotation corrigée par le remodelage", "V Correction meilleure près du cartilage de croissance | Correction meilleure en milieu de diaphyse")))
C(Carte("frenf-o-per2", "364-03", "complications", "Pseudarthrose chez l’enfant", "unique", 4,
    "Enfant : fracture exposée au risque de pseudarthrose ?",
    ["Condyle latéral de l’humérus"],
    ["Articulaire", "Consolidation"],
    "Exception",
    "Grâce au périoste épais, la pseudarthrose est exceptionnelle chez l’enfant, sauf pour la fracture du condyle latéral de l’humérus (fracture articulaire baignée de liquide synovial, souvent déplacée secondairement).",
    PED, saisie=unique("+Condyle latéral de l’humérus", "Diaphyse fémorale", "Clavicule", "Avant-bras en bois vert")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("frenf-i-age1", "364-02", "maladies", "Traumatismes selon l’âge", "match", 4,
    "Âge de l’enfant et traumatisme typique : appariez.",
    ["Appariement"],
    ["Mécanisme", "Pédiatrie"],
    "Âge",
    "Nourrisson avant la marche : une fracture est exceptionnelle sans traumatisme majeur (évoquer une maltraitance). Enfant de 1 à 3 ans : pronation douloureuse, fracture spiroïde du tibia (« fracture du trottineur »). Enfant d’âge scolaire : chutes de hauteur, fractures supracondyliennes. Adolescent : sports, accidents de la voie publique, fractures proches de celles de l’adulte.",
    PED, saisie=appariement(("Nourrisson avant la marche", "Maltraitance à évoquer"), ("Enfant de 1 à 3 ans", "Pronation douloureuse"), ("Âge scolaire", "Fracture supracondylienne"), ("Adolescent", "Accidents de la voie publique"))))
C(Carte("frenf-i-age2", "364-02", "signes", "Fracture du nourrisson", "unique", 4,
    "Fracture du fémur chez un nourrisson sans traumatisme rapporté : à évoquer ?",
    ["Maltraitance"],
    ["Marche", "Protection"],
    "Nourrisson",
    "Avant l’âge de la marche, une fracture est exceptionnelle sans traumatisme majeur : évoquer une maltraitance (bilan squelettique, fond d’œil, protection).",
    HASM, saisie=unique("+Maltraitance", "Fracture de fatigue", "Ostéogenèse imparfaite certaine", "Traumatisme obstétrical tardif")))
C(Carte("frenf-i-age3", "364-02", "maladies", "Pronation douloureuse", "unique", 3,
    "Jeune enfant, bras pendant après traction par la main : diagnostic ?",
    ["Pronation douloureuse"],
    ["Coude", "Manœuvre"],
    "Petit enfant",
    "La pronation douloureuse (subluxation de la tête radiale) survient entre 1 et 4 ans après une traction sur le bras : membre supérieur pendant, en pronation ; réduction par supination-flexion.",
    PED, saisie=unique("+Pronation douloureuse", "Fracture supracondylienne", "Luxation d’épaule", "Fracture de clavicule")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("frenf-a-epi1", "364-04", "sante-publique", "Fractures de l’enfant", "truefalse", 3,
    "Fractures de l’enfant, fréquence et siège : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Croissance", "Pédiatrie"],
    "Épidémiologie",
    "Membre supérieur surtout (avant-bras puis doigts), garçons plus souvent, pic à l’adolescence ; les décollements épiphysaires représentent 15 à 20 % des fractures.",
    SOFOP, saisie=vrai_faux("V Décollements épiphysaires 15 à 20 % | Décollements épiphysaires 70 à 80 %", "V Pic à l’adolescence | Pic avant 2 ans", "V Membre supérieur prédominant | Membre inférieur prédominant")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("frenf-p-ini1", "364-06", "prises-en-charge", "Traumatisme de l’enfant : prise en charge initiale", "order", 3,
    "Traumatisme du membre chez l’enfant : ordonnez la prise en charge.",
    ["Antalgie adaptée", "Immobilisation provisoire", "Examen vasculo-nerveux", "Radiographies"],
    ["Enfant", "Fracture"],
    "Prise en charge",
    "Prise en charge initiale : évaluation de la douleur (échelle des visages dès 4 ans) et antalgie, immobilisation provisoire, examen vasculo-nerveux et recherche des lésions associées et d’une ouverture cutanée, puis radiographies ; un mécanisme flou fait évoquer une maltraitance.",
    HASM, saisie=ordre("Antalgie adaptée", "Immobilisation provisoire", "Examen vasculo-nerveux", "Radiographies")))

# --- couverture 2026-12 (vague 26) ---

# --- couverture 2026-12 (vague 28) ---
C(Carte("frenf-u2-pec1", "364-08", "prises-en-charge", "Fractures de l’enfant : traitement", "truefalse", 3,
    "Fractures de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Croissance"],
    "Principes",
    "Le traitement orthopédique est majoritaire. Chirurgie pour les décollements épiphysaires déplacés, les fractures avec complication vasculonerveuse, certaines fractures de l’adolescent. L’embrochage centromédullaire élastique stable respecte les cartilages de croissance et convient aux fractures diaphysaires instables de l’enfant. Après une fracture touchant le cartilage de croissance, surveillance prolongée (risque d’épiphysiodèse).",
    SOFOP, saisie=vrai_faux("V Embrochage élastique respectant les cartilages | Plaque vissée traversant les cartilages", "V Surveillance prolongée après atteinte du cartilage | Surveillance de 1 mois après atteinte du cartilage", "V Traitement orthopédique majoritaire | Traitement chirurgical majoritaire")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("frenf-z2-dl1", "364-06", "prises-en-charge", "Douleur de l’enfant fracturé", "match", 2,
    "Associer chaque âge à l’outil d’évaluation de la douleur.",
    ["Appariement"],
    ["Enfant", "Douleur"],
    "Échelles",
    "Prise en charge initiale : antalgie (paracétamol, ibuprofène, morphine si intense ; MEOPA pour les gestes), immobilisation, retrait des bagues, recherche des lésions associées et d’une ouverture cutanée, tétanos si plaie. Évaluation : EVENDOL avant 4 ans, échelle des visages dès 4 ans, EVA dès 6 ans.",
    PED, saisie=appariement(("Enfant de 2 ans", "EVENDOL"), ("Enfant de 4 ans", "Échelle des visages"), ("Enfant de 8 ans", "EVA"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("frenf-f3-mal1", "364-01", "complications", "Fracture de l’enfant : maltraitance", "multiple", 3,
    "Fractures de l’enfant évocatrices de maltraitance ?",
    ["Fractures de côtes postérieures", "Fracture métaphysaire en anse de seau", "Fractures d’âges différents"],
    ["Enfant", "Maltraitance"],
    "Signaux",
    "Fractures suspectes de maltraitance : avant l’âge de la marche, fractures multiples d’âges différents, fractures métaphysaires (en anse de seau), fractures de côtes postérieures, fracture du crâne complexe, discordance avec le mécanisme rapporté ; bilan : radiographies du squelette complet, fond d’œil, hospitalisation.",
    HASM, saisie=multiple("+Fractures de côtes postérieures", "+Fracture métaphysaire en anse de seau", "+Fractures d’âges différents", "Fracture en motte de beurre du radius", "Fracture de clavicule chez un enfant de 8 ans tombé de vélo")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("frenf-g3-dec1", "364-06", "maladies", "Fracture de l’enfant : décollement épiphysaire", "unique", 3,
    "Classification des décollements épiphysaires de l’enfant ?",
    ["Salter et Harris"],
    ["Enfant", "Croissance"],
    "Classification",
    "Fractures de l’enfant : spécificités (périoste épais, cartilage de croissance) : fracture en motte de beurre, en bois vert, décollement épiphysaire (classification de Salter et Harris, risque d’épiphysiodèse et de troubles de croissance) ; antalgie adaptée (EVENDOL avant 6 ans, EVA après) ; maltraitance à évoquer.",
    SOFOP, saisie=unique("+Salter et Harris", "Garden", "Neer", "Weber et Danis modifiée")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("frenf-m3-typ1", "364-01", "maladies", "Fractures de l’enfant", "match", 2,
    "Associer chaque fracture de l’enfant à son trait",
    ["Appariement"],
    ["Enfant", "Os"],
    "Fractures typiques",
    "Fractures typiques de l’enfant : en motte de beurre (tassement métaphysaire), en bois vert (une corticale rompue, l’autre restant en continuité), déformation plastique, décollements épiphysaires touchant le cartilage de croissance (Salter-Harris ; types III-IV : trait épiphysaire articulaire rejoignant le cartilage, nécessitent une réduction anatomique) ; maltraitance : fractures multiples d’âges différents, fracture du crâne complexe, discordance avec le mécanisme rapporté : radiographies du squelette complet.",
    SOFOP, saisie=appariement(("Bois vert", "Une corticale en continuité"), ("Motte de beurre", "Tassement métaphysaire"), ("Salter-Harris IV", "Réduction anatomique"), ("Fractures d’âges différents", "Maltraitance"))))
C(Carte("frenf-m3-ini1", "364-06", "prises-en-charge", "Traumatisme de l’enfant : prise en charge", "truefalse", 2,
    "Prise en charge initiale d’un traumatisme de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Fracture"],
    "Initiale",
    "Prise en charge initiale : antalgie adaptée (MEOPA pour les gestes), immobilisation, recherche des lésions associées, de l’ouverture cutanée et de complications vasculo-nerveuses, mise à jeun en vue d’une réduction sous anesthésie, prévention du tétanos si plaie ; des lésions inexpliquées ou un retard de consultation doivent faire évoquer une maltraitance ; fracture en motte de beurre : simple immobilisation.",
    SOFOP, saisie=vrai_faux("V MEOPA pour les gestes | Antalgie différée après radiographie", "V Mise à jeun si réduction prévue | Repas avant réduction", "F Retard de consultation sans signification | Retard de consultation évoquant une maltraitance")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("frenf-s3-vol1", "364-09", "complications", "Supracondylienne : séquelle d’un syndrome des loges", "unique", 2,
    "Fracture supracondylienne : séquelle d’un syndrome des loges méconnu ?",
    ["Rétraction ischémique de Volkmann"],
    ["Coude", "Ischémie"],
    "Séquelle",
    "La fracture supracondylienne de l’humérus est la fracture grave du coude de l’enfant ; une douleur croissante à l’extension passive des doigts fait craindre un syndrome des loges de l’avant-bras évoluant vers la rétraction ischémique de Volkmann ; stabilisation en urgence au bloc avec exploration vasculaire si l’ischémie persiste.",
    SOFOP, saisie=unique("+Rétraction ischémique de Volkmann", "Cubitus varus par cal vicieux", "Pseudarthrose de l’extrémité humérale distale", "Raideur définitive du coude")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("frenf-t3-ine1", "364-11", "complications", "Cartilage de croissance : séquelle", "unique", 2,
    "Fracture de cheville de l’enfant touchant le cartilage de croissance : séquelle à surveiller ?",
    ["Inégalité de longueur des membres"],
    ["Enfant", "Croissance"],
    "Séquelle",
    "Fractures de cheville de l’enfant : décollements épiphysaires souvent radiologiquement invisibles (Salter I) ; celles de l’adolescent sont liées à la fermeture asymétrique du cartilage de croissance tibial (Tillaux : arrachement antérolatéral de l’épiphyse tibiale ; triplane : scanner) ; risque d’épiphysiodèse avec inégalité de longueur et désaxation.",
    SOFOP, saisie=unique("+Inégalité de longueur des membres", "Arthrose précoce de la hanche homolatérale", "Algodystrophie", "Pseudarthrose du tibia distal")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-364-01", "364-01", "signes", "Fracture de l’enfant", "unique", 5,
    "Salter-Harris II : quel trait ?",
    ["Physe et métaphyse"],
    ["Le plus fréquent", "Bon pronostic"],
    "Sémiologie",
    "II : physe + coin métaphysaire ; 75 % des cas.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Physe et métaphyse", "Épiphyse seule", "Physe écrasée", "Épiphyse et diaphyse")))
C(Carte("v70-364-02", "364-05", "signes", "Fracture de l’enfant", "unique", 4,
    "Fracture de l’enfant : quel décalage évoque des sévices ?",
    ["Récit incompatible"],
    ["Développement moteur", "Consultation tardive"],
    "Sémiologie",
    "Mécanisme incompatible avec l’âge, retard de consultation, versions changeantes.",
    ("HAS 2017 · Maltraitance chez l’enfant : repérage et conduite à suivre ; Syndrome du bébé secoué (2017)", "https://www.has-sante.fr"), saisie=unique("+Récit incompatible", "Plâtre refusé", "Témoin de la chute", "Retard scolaire")))
C(Carte("v70-364-03", "364-05", "signes", "Fracture de l’enfant", "unique", 5,
    "Fractures de côtes postérieures d’un nourrisson : quel mécanisme ?",
    ["Compression du thorax"],
    ["Secouement", "Très spécifiques"],
    "Sémiologie",
    "Thorax empoigné et comprimé : très spécifique de sévices.",
    ("HAS 2017 · Maltraitance chez l’enfant : repérage et conduite à suivre ; Syndrome du bébé secoué (2017)", "https://www.has-sante.fr"), saisie=unique("+Compression du thorax", "Toux", "Chute du lit", "Massage cardiaque bref")))
C(Carte("v70-364-04", "364-07", "imagerie", "Fracture de l’enfant", "unique", 4,
    "Enfant fracturé : faut-il radiographier le côté sain ?",
    ["Non, pas en routine"],
    ["Irradiation", "Doute sur un cartilage"],
    "Principe",
    "Clichés comparatifs non systématiques, réservés au doute.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Non, pas en routine", "Non, sauf chez le garçon", "Oui, avant 10 ans", "Oui, avant tout plâtre")))
C(Carte("v70-364-05", "364-07", "imagerie", "Fracture de l’enfant", "unique", 4,
    "Maltraitance suspectée avant 2 ans : quels clichés ?",
    ["Squelette entier"],
    ["Incidences multiples", "Refaits à 15 jours"],
    "Imagerie",
    "Radiographies de tout le squelette, répétées à 2 semaines.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Squelette entier", "Genou et cheville", "Poignets seuls", "Panoramique")))
C(Carte("v70-364-06", "364-07", "imagerie", "Fracture de l’enfant", "unique", 5,
    "Enfant boiteux, tibia normal à la radiographie : quelle fracture en spirale possible ?",
    ["Sous-périostée"],
    ["Apprentissage de la marche", "Contrôle à 10 jours"],
    "Imagerie",
    "« Toddler’s fracture » : spirale du tibia, apposition périostée retardée.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Sous-périostée", "De fatigue du scaphoïde", "Ouverte", "Du col")))
C(Carte("v70-364-07", "364-09", "signes", "Fracture du coude", "unique", 4,
    "Fracture supracondylienne : quel pouls contrôler ?",
    ["Radial"],
    ["Avant et après réduction", "Coloration"],
    "Sémiologie",
    "Artère brachiale menacée : pouls radial, chaleur, recoloration.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Radial", "Fémoral", "Carotidien", "Pédieux")))
C(Carte("v70-364-08", "364-09", "signes", "Fracture du coude", "unique", 5,
    "Enfant incapable de former un « O » pouce-index : quel nerf ?",
    ["Interosseux antérieur"],
    ["Médian", "Récupération fréquente"],
    "Anatomie",
    "Branche motrice du médian : long fléchisseur du pouce et de l’index.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Interosseux antérieur", "Ulnaire", "Musculocutané proximal", "Interosseux postérieur")))
C(Carte("v70-364-09", "364-10", "signes", "Fracture du coude", "unique", 4,
    "Fracture du condyle latéral : où est la douleur ?",
    ["Face externe du coude"],
    ["Varus forcé", "Tuméfaction"],
    "Sémiologie",
    "Douleur et œdème latéraux ; oblique interne utile.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Face externe du coude", "Pointe de l’olécrane", "Face interne", "Pli du coude")))
C(Carte("v70-364-10", "364-11", "signes", "Fracture de cheville", "unique", 5,
    "Entorse de l’enfant avec radiographie normale : quel diagnostic évoquer ?",
    ["Décollement Salter I"],
    ["Fibula distale", "Point osseux"],
    "Sémiologie",
    "Cartilage plus fragile que le ligament : décollement de la fibula.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Décollement Salter I", "Rupture d’Achille", "Fracture de Lisfranc", "Goutte")))
C(Carte("v70-364-11", "364-11", "medicaments", "Fracture de cheville", "unique", 5,
    "Fracture articulaire de cheville déplacée de 3 mm chez l’adolescent : quel traitement ?",
    ["Vissage"],
    ["Réduction anatomique", "Scanner"],
    "Repère",
    "Déplacement articulaire > 2 mm : réduction et ostéosynthèse.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Vissage", "Strapping", "Repos", "Kinésithérapie")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-364-12", "364-07", "imagerie", "Coude de l’enfant", "unique", 8,
    "Coude de l’enfant : quel noyau d’ossification apparaît en premier ?",
    ["Capitulum"],
    ["Vers un an", "Repère de lecture"],
    "Imagerie",
    "L’épicondyle latéral apparaît en dernier, vers 11 ans.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Capitulum", "Olécrane", "Épicondyle latéral", "Trochlée")))
C(Carte("v70-364-13", "364-09", "complications", "Fracture supracondylienne", "unique", 7,
    "Fracture supracondylienne mal réduite : quelle déformation du coude ?",
    ["Cubitus varus"],
    ["Séquelle surtout esthétique", "Rotation interne"],
    "Complication",
    "Correction par ostéotomie si gêne.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Cubitus varus", "Cubitus valgus", "Flessum", "Recurvatum isolé")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-364-14", "364-01", "signes", "Fractures de l’enfant", "unique", 7,
    "Fracture en motte de beurre : quel siège habituel ?",
    ["Métaphyse du radius"],
    ["Compression", "Attelle quelques semaines"],
    "Anatomie",
    "Renflement cortical sans rupture, consolidation rapide.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Métaphyse du radius", "Col du fémur", "Diaphyse du tibia", "Clavicule")))
C(Carte("v70-364-15", "364-05", "biologie", "Maltraitance", "unique", 7,
    "Fractures multiples d’enfant : quelle maladie génétique imite la maltraitance ?",
    ["Ostéogenèse imparfaite"],
    ["Sclérotiques bleues", "Collagène I"],
    "Biologie",
    "La recherche de la fragilité ne retarde pas la protection.",
    ("HAS 2017 · Maltraitance chez l’enfant : repérage et conduite à suivre ; Syndrome du bébé secoué (2017)", "https://www.has-sante.fr"), saisie=unique("+Ostéogenèse imparfaite", "Achondroplasie", "Mucoviscidose", "Marfan")))
C(Carte("v70-364-16", "364-09", "maladies", "Fracture supracondylienne", "unique", 7,
    "Fracture supracondylienne déplacée avec perte de contact osseux : quel stade ?",
    ["Lagrange IV"],
    ["Déplacement majeur", "Pouls à vérifier"],
    "Diagnostic",
    "Le stade III garde un contact partiel.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Lagrange IV", "Cauchoix I", "Garden II", "Lagrange III")))
C(Carte("v70-364-17", "364-09", "prises-en-charge", "Fracture supracondylienne", "unique", 7,
    "Main rose sans pouls après réduction supracondylienne : que faire ?",
    ["Surveiller étroitement"],
    ["Recoloration normale", "Doppler"],
    "Prise en charge",
    "Main blanche : exploration chirurgicale immédiate.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Surveiller étroitement", "Amputer", "Plâtrer coude fléchi à 120°", "Rien contrôler")))
C(Carte("v70-364-18", "364-11", "medicaments", "Fracture de cheville de l’enfant", "unique", 6,
    "Décollement épiphysaire distal de la fibula non déplacé : quel traitement ?",
    ["Immobilisation plâtrée"],
    ["Salter I", "Trois à quatre semaines"],
    "Repère",
    "Le pronostic de croissance est bon.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Immobilisation plâtrée", "Vis", "Prothèse", "Aucun")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-364-19", "364-05", "signes", "Fracture de l’enfant", "unique", 7,
    "Enfant de 2 ans qui marche, tibia cassé en spirale, récit clair : que penser ?",
    ["Fracture banale"],
    ["Chute en tournant", "Trait fin"],
    "Sémiologie",
    "Avant l’âge de la marche, la même fracture est suspecte.",
    ("HAS 2017 · Maltraitance chez l’enfant : repérage et conduite à suivre ; Syndrome du bébé secoué (2017)", "https://www.has-sante.fr"), saisie=unique("+Fracture banale", "Maltraitance certaine", "Ostéosarcome", "Rachitisme")))
C(Carte("v70-364-20", "364-07", "imagerie", "Fracture de l’enfant", "unique", 7,
    "Décollement épiphysaire non déplacé : que montre la radiographie ?",
    ["Un os normal"],
    ["Salter I", "Douleur du cartilage"],
    "Imagerie",
    "Immobiliser et refaire un cliché à 10 jours.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Un os normal", "Un trait dans la diaphyse", "Un cal", "Un arrachement")))
C(Carte("v70-364-21", "364-10", "sante-publique", "Fracture du coude", "unique", 7,
    "Fracture du condyle latéral : quel âge typique ?",
    ["5 à 7 ans"],
    ["Chute sur la main", "Deuxième du coude"],
    "Repère",
    "La supracondylienne est la plus fréquente.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+5 à 7 ans", "6 à 12 mois", "14 à 16 ans", "Plus de 60 ans")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-364-22", "364-05", "methodologie", "Fracture de l’enfant", "unique", 7,
    "Suspicion de maltraitance : quelle anomalie du recours aux soins alerte ?",
    ["Retard de consultation"],
    ["Plusieurs hôpitaux", "Carnet de santé absent"],
    "Méthode",
    "Rechercher aussi des consultations répétées pour accident.",
    ("HAS 2017 · Maltraitance chez l’enfant : repérage et conduite à suivre ; Syndrome du bébé secoué (2017)", "https://www.has-sante.fr"), saisie=unique("+Retard de consultation", "Venue trop rapide", "Présence des deux parents", "Appel préalable au 15")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-364-23", "364-11", "sante-publique", "Fracture de cheville", "unique", 7,
    "Traumatisme de la cheville : quelle règle guide la radiographie ?",
    ["Ottawa"],
    ["Palpation des malléoles", "Quatre pas possibles"],
    "Santé publique",
    "Dès 5 ans environ.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Ottawa", "Garden", "Salter", "PECARN")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-364-24", "364-03", "mecanismes", "Fractures de l’enfant", "unique", 7,
    "Décollement épiphysaire Salter V : quel risque ?",
    ["Arrêt de croissance"],
    ["Écrasement du cartilage", "Diagnostic souvent tardif"],
    "Mécanisme",
    "Surveiller deux ans.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Arrêt de croissance", "Hypercroissance", "Infection", "Consolidation accélérée")))
C(Carte("v70-364-25", "364-08", "sante-publique", "Fractures de l’enfant", "unique", 7,
    "Fracture de l’enfant : quel défaut ne se corrige jamais seul ?",
    ["Trouble de rotation"],
    ["Remodelage", "Doigts, radius"],
    "Santé publique",
    "Angulation : corrigée près de la physe.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Trouble de rotation", "Bascule sagittale", "Raccourcissement modéré", "Chevauchement")))
C(Carte("v70-364-26", "364-08", "signes", "Fractures de l’enfant", "unique", 7,
    "Fracture de l’enfant avec une corticale rompue, l’autre pliée : quel nom ?",
    ["Bois vert"],
    ["Périoste épais", "Avant-bras"],
    "Sémiologie",
    "Compléter parfois la fracture.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Bois vert", "Salter II", "Motte de beurre", "Spiroïde")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-364-27", "364-04", "sante-publique", "Fractures de l’enfant", "unique", 7,
    "Fracture supracondylienne de l’enfant : quel âge typique ?",
    ["5 à 7 ans"],
    ["Chute sur la main, coude en extension", "Vérifier le pouls"],
    "Repère",
    "Nerf interosseux antérieur.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, traumatismes de l’enfant", "https://www.sfpediatrie.com"), saisie=unique("+5 à 7 ans", "Avant 1 an", "14 à 16 ans", "17 à 18 ans")))
C(Carte("v71-364-01", "364-09", "complications", "Fracture supracondylienne", "unique", 7,
    "Fracture supracondylienne déplacée du coude de l’enfant : quelle artère est menacée ?",
    ["Artère brachiale"],
    ["Pouls radial à palper", "Main pâle et froide"],
    "Artère",
    "Le fragment proximal déplacé en avant peut léser l’artère brachiale et le nerf médian : pouls, coloration et motricité avant et après réduction.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Artère brachiale", "Artère axillaire", "Artère ulnaire", "Artère interosseuse")))
C(Carte("v71-364-02", "364-05", "mecanismes", "Côtes du bébé", "unique", 6,
    "Quel geste casse les côtes en arrière chez un nourrisson ?",
    ["Compression du thorax"],
    ["Mains autour de la cage", "Très évocateur de sévices"],
    "Geste",
    "Le massage cardiaque ne casse presque jamais ces arcs postérieurs.",
    ("HAS 2017 · Maltraitance chez l’enfant : repérage et conduite à suivre ; Syndrome du bébé secoué (2017)", "https://www.has-sante.fr"), saisie=unique("+Compression du thorax", "Chute du canapé", "Toux violente", "Massage cardiaque bien fait")))
C(Carte("v71-364-03", "364-05", "maladies", "Os de verre", "unique", 6,
    "Quelle maladie de l’os peut faire croire à tort à des sévices ?",
    ["Ostéogenèse imparfaite"],
    ["Sclérotiques bleues", "Collagène I"],
    "Maladie",
    "On cherche fragilité familiale, surdité et os wormiens.",
    ("HAS 2017 · Maltraitance chez l’enfant : repérage et conduite à suivre ; Syndrome du bébé secoué (2017)", "https://www.has-sante.fr"), saisie=unique("+Ostéogenèse imparfaite", "Ostéopétrose", "Achondroplasie", "Maladie de Paget")))
C(Carte("v71-364-04", "364-05", "signes", "Jambe du petit marcheur", "unique", 5,
    "Tibia fissuré en spirale à 2 ans, chute bien racontée : que conclure ?",
    ["Fracture banale"],
    ["Enfant qui marche", "Récit stable"],
    "Conclusion",
    "La même fracture avant la marche ferait hospitaliser.",
    ("HAS 2017 · Maltraitance chez l’enfant : repérage et conduite à suivre ; Syndrome du bébé secoué (2017)", "https://www.has-sante.fr"), saisie=unique("+Fracture banale", "Sévices certains", "Tumeur osseuse", "Carence en fer")))
C(Carte("v71-364-05", "364-05", "signes", "Venir trop tard", "unique", 4,
    "Quel délai de recours aux soins alerte sur des sévices ?",
    ["Retard de consultation"],
    ["Récit changeant", "Lésions d’âges différents"],
    "Signe",
    "Un récit qui varie d’un parent à l’autre alerte aussi.",
    ("HAS 2017 · Maltraitance chez l’enfant : repérage et conduite à suivre ; Syndrome du bébé secoué (2017)", "https://www.has-sante.fr"), saisie=unique("+Retard de consultation", "Venue dans l’heure", "Appel du 15", "Venue avec le carnet")))
C(Carte("v71-364-06", "364-05", "signes", "Récit et lésion", "unique", 4,
    "Quel désaccord entre récit et blessure évoque la maltraitance ?",
    ["Récit incompatible"],
    ["Âge de développement", "Mécanisme insuffisant"],
    "Désaccord",
    "Un bébé de deux mois ne roule pas seul de la table à langer.",
    ("HAS 2017 · Maltraitance chez l’enfant : repérage et conduite à suivre ; Syndrome du bébé secoué (2017)", "https://www.has-sante.fr"), saisie=unique("+Récit incompatible", "Récit détaillé", "Récit confirmé par un témoin", "Récit stable")))
C(Carte("v71-364-07", "364-07", "mecanismes", "Face à la tête radiale", "unique", 5,
    "Quelle partie de l’humérus s’articule avec la tête radiale ?",
    ["Capitulum"],
    ["Visible dès l’âge d’un an", "Aligné avec le radius"],
    "Partie",
    "Si l’axe du radius le manque, la tête radiale est luxée.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Capitulum", "Trochlée", "Épicondyle médial", "Olécrane")))
C(Carte("v71-364-08", "364-06", "etiologies", "Une histoire qui ne colle pas", "unique", 1,
    "Bébé de 5 mois, humérus cassé, « il a roulé dans son lit » : que suspecter ?",
    ["Maltraitance"],
    ["Radiographies du squelette", "Retard de consultation"],
    "Cause",
    "L’hospitalisation protège l’enfant.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, traumatismes de l’enfant", "https://www.sfpediatrie.com"), saisie=unique("+Maltraitance", "Rachitisme carentiel", "Maladie des os de verre", "Ostéomyélite")))
C(Carte("v71-364-09", "364-06", "scores", "Choisir la bonne échelle", "unique", 3,
    "Plâtre serré, enfant qui place un curseur : dès quel âge est-ce fiable ?",
    ["6 ans"],
    ["Avant : hétéroévaluation", "Visages possibles dès 4 ans"],
    "Âge",
    "Avant, on utilise une échelle comportementale.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, traumatismes de l’enfant", "https://www.sfpediatrie.com"), saisie=unique("+6 ans", "2 ans", "4 ans", "10 ans")))
C(Carte("v71-364-10", "364-06", "scores", "Cinq types", "unique", 2,
    "Fracture qui traverse le cartilage de croissance : quelle classification utiliser ?",
    ["Salter et Harris"],
    ["Types I à V", "Risque d’épiphysiodèse"],
    "Classification",
    "Le type II est le plus fréquent.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, traumatismes de l’enfant", "https://www.sfpediatrie.com"), saisie=unique("+Salter et Harris", "Garden", "Gustilo et Anderson", "Pauwels")))
C(Carte("v71-364-11", "364-01", "mecanismes", "Une chaussette solide", "unique", 2,
    "Corticale cassée mais os maintenu chez l’enfant : quelle structure fait attelle ?",
    ["Périoste épais"],
    ["Remodelage rapide", "Peu de déplacement"],
    "Structure",
    "Elle accélère aussi la consolidation.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Périoste épais", "Cortex très minéralisé", "Cartilage articulaire", "Muscle long")))
C(Carte("v71-364-12", "364-01", "imagerie", "Le type le plus courant", "unique", 2,
    "Salter le plus fréquent : quelles zones le trait parcourt-il ?",
    ["Physe et métaphyse"],
    ["Coin métaphysaire", "Bon pronostic"],
    "Trajet",
    "Le fragment triangulaire est le signe de Thurston-Holland.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Physe et métaphyse", "Épiphyse seule", "Physe seule, écrasée", "Diaphyse et métaphyse")))
C(Carte("v71-364-13", "364-01", "imagerie", "Un renflement sans trait", "unique", 1,
    "Bourrelet cortical après une chute sur la main : quel os et quelle zone ?",
    ["Métaphyse du radius"],
    ["Compression", "Immobilisation courte"],
    "Siège",
    "Une attelle de trois semaines suffit.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Métaphyse du radius", "Diaphyse du fémur", "Épiphyse du tibia", "Col de l’humérus")))
C(Carte("v71-364-14", "364-08", "prises-en-charge", "Rarement le bloc", "unique", 1,
    "Fracture simple de l’avant-bras à huit ans : quel type de traitement ?",
    ["Orthopédique"],
    ["Plâtre", "Remodelage"],
    "Traitement",
    "Le remodelage corrige une partie des angulations.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Orthopédique", "Chirurgical par plaque vissée", "Fonctionnel sans contention", "Fixateur externe")))
C(Carte("v71-364-15", "364-08", "seuils", "Surveiller la pousse", "unique", 2,
    "Fracture de la physe consolidée : combien de temps contrôler la croissance ?",
    ["1 à 2 ans"],
    ["Pont osseux", "Inégalité de longueur"],
    "Durée",
    "On guette une désaxation ou une inégalité.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+1 à 2 ans", "1 à 2 semaines", "1 à 2 mois", "8 à 10 ans")))
C(Carte("v71-364-16", "364-08", "complications", "Ce que le temps n’efface pas", "unique", 2,
    "Remodelage osseux de l’enfant : quel défaut persiste toujours ?",
    ["Trouble de rotation"],
    ["Doigts qui se croisent", "À corriger d’emblée"],
    "Défaut",
    "Il doit être corrigé à la réduction.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Trouble de rotation", "Angulation proche de la métaphyse", "Chevauchement modéré", "Cal hypertrophique")))
C(Carte("v71-364-17", "364-08", "imagerie", "Comme une branche fraîche", "unique", 1,
    "Os plié, une seule corticale cassée : quelle comparaison végétale ?",
    ["Bois vert"],
    ["Déformation plastique", "Avant-bras"],
    "Terme",
    "Il faut parfois casser l’autre corticale pour réduire.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Bois vert", "Motte de beurre", "Aile de papillon", "Coup de hache")))
C(Carte("v71-364-18", "364-11", "imagerie", "Trois plans, une seule bonne image", "unique", 2,
    "Fracture triplane de la cheville : quel examen précise le déplacement articulaire ?",
    ["Scanner"],
    ["Marche articulaire de plus de 2 mm", "Planification chirurgicale"],
    "Examen",
    "Un décalage de plus de deux millimètres s’opère.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Scanner", "Arthrographie", "Scintigraphie", "Échographie")))
C(Carte("v71-364-19", "364-11", "imagerie", "Un coin d’os arraché", "unique", 3,
    "Cartilage tibial presque fermé, coin latéral avulsé par le ligament antérieur : quel éponyme ?",
    ["Fracture de Tillaux"],
    ["Salter III", "Rotation externe"],
    "Éponyme",
    "C’est un Salter III.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Fracture de Tillaux", "Fracture de Pouteau-Colles", "Fracture de Maisonneuve", "Fracture de Jones")))
C(Carte("v71-364-20", "364-11", "complications", "Un cartilage qui se ferme trop tôt", "unique", 2,
    "Épiphysiodèse après décollement du tibia distal : quelle conséquence sur les jambes ?",
    ["Inégalité de longueur des membres"],
    ["Suivi jusqu’à maturité", "Désaxation possible"],
    "Conséquence",
    "On surveille jusqu’à la fin de la croissance.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Inégalité de longueur des membres", "Hypercroissance des deux côtés", "Pied creux", "Ostéoporose diffuse")))
C(Carte("v71-364-21", "364-11", "prises-en-charge", "Remettre la surface à niveau", "unique", 2,
    "Marche d’escalier articulaire de la cheville à 13 ans : quel geste après réduction ?",
    ["Vissage"],
    ["Anatomie à restaurer", "Risque d’arthrose"],
    "Geste",
    "La réduction doit être anatomique.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Vissage", "Simple bandage", "Plâtre de marche", "Traction continue")))
C(Carte("v71-364-22", "364-11", "prises-en-charge", "Six ans, une cheville gonflée", "unique", 1,
    "Salter I de la malléole externe, bien aligné : quel traitement ?",
    ["Immobilisation plâtrée"],
    ["Trois à quatre semaines", "Radiographie parfois normale"],
    "Traitement",
    "Trois à quatre semaines suffisent.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Immobilisation plâtrée", "Broches percutanées", "Plaque vissée", "Reprise du sport à une semaine")))
C(Carte("v71-364-23", "364-11", "imagerie", "Quatre pas aux urgences", "unique", 1,
    "Cheville tordue, incapable de faire quatre pas : au nom de quelle règle radiographier ?",
    ["Ottawa"],
    ["Palpation des malléoles", "Base du 5e métatarsien"],
    "Règle",
    "La base du cinquième métatarsien compte aussi.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Ottawa", "Wells", "Vittel", "Salter")))
C(Carte("v71-364-24", "364-09", "prises-en-charge", "La main d’abord", "unique", 1,
    "Coude d’enfant déplacé, doigts blancs, pas de pouls : quelle décision immédiate ?",
    ["Réduction en urgence"],
    ["Bloc sans délai", "Pouls à recontrôler ensuite"],
    "Décision",
    "Le pouls revient souvent une fois l’os aligné.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Réduction en urgence", "Artériographie première", "Plâtre et contrôle à J7", "Traction au domicile")))
C(Carte("v71-364-25", "364-09", "complications", "Étirer les doigts fait mal", "unique", 1,
    "Avant-bras tendu, paresthésies, antalgiques inefficaces après un coude cassé : quelle complication ?",
    ["Syndrome des loges"],
    ["Aponévrotomie en urgence", "Séquelle : Volkmann"],
    "Complication",
    "Non traité, il laisse un syndrome de Volkmann.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Syndrome des loges", "Algodystrophie", "Ostéite", "Pseudarthrose")))
C(Carte("v71-364-26", "364-09", "complications", "Un coude en crosse de fusil", "unique", 2,
    "Déformation « en crosse de fusil » après un coude cassé dans l’enfance : quel nom ?",
    ["Cubitus varus"],
    ["Cal vicieux", "Gêne surtout esthétique"],
    "Déformation",
    "La gêne est surtout esthétique.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Cubitus varus", "Cubitus valgus", "Flessum du coude", "Recurvatum")))
C(Carte("v71-364-27", "364-09", "scores", "Plus aucun contact", "unique", 2,
    "Fragments du coude sans contact osseux sur le profil : quel degré de Lagrange et Rigault ?",
    ["Lagrange IV"],
    ["Déplacement complet", "Risque vasculaire et nerveux maximal"],
    "Stade",
    "Le risque vasculaire y est le plus élevé.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Lagrange IV", "Lagrange I", "Lagrange II", "Lagrange III")))
C(Carte("v71-364-28", "364-09", "prises-en-charge", "Rose mais sans pouls", "unique", 3,
    "Pouls radial toujours absent après brochage, doigts chauds et colorés : quelle conduite ?",
    ["Surveiller étroitement"],
    ["Circulation collatérale suffisante", "Exploration si la main blanchit"],
    "Conduite",
    "L’exploration s’impose si la main blanchit.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Surveiller étroitement", "Pontage immédiat", "Amputation", "Anticoagulation curative")))
C(Carte("v71-364-29", "364-09", "complications", "L’artère du pli du coude", "unique", 1,
    "Fragment proximal pointu vers l’avant du coude : quel vaisseau peut-il embrocher ?",
    ["Artère brachiale"],
    ["Pouls radial à vérifier", "Nerf médian voisin"],
    "Vaisseau",
    "Le nerf médian l’accompagne.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Artère brachiale", "Artère axillaire", "Artère sous-clavière", "Artère carotide")))
C(Carte("v71-364-30", "364-10", "signes", "Le doigt sur le bon versant", "unique", 2,
    "Enfant tombé du toboggan, fracture du condyle latéral : où fait-on mal en appuyant ?",
    ["Face externe du coude"],
    ["Ecchymose du même côté", "Trait articulaire"],
    "Siège",
    "L’ecchymose apparaît du même côté.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Face externe du coude", "Pli du coude", "Pointe de l’olécrane", "Face interne du coude")))
C(Carte("v71-364-31", "364-10", "seuils", "L’âge des toboggans", "unique", 2,
    "Fracture du condyle latéral de l’humérus : dans quelle tranche d’âge surtout ?",
    ["5 à 7 ans"],
    ["Noyau d’ossification visible", "Chute sur la main"],
    "Tranche",
    "Le trait se lit mal, car le cartilage est invisible.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+5 à 7 ans", "0 à 1 an", "12 à 14 ans", "16 à 18 ans")))
C(Carte("v71-364-32", "364-05", "imagerie", "Des coins arrachés", "unique", 3,
    "Fractures et maltraitance : quel aspect métaphysaire est évocateur ?",
    ["En anse de seau"],
    ["Nourrisson", "Traction, torsion"],
    "Aspect",
    "Les fractures de côtes postérieures le sont aussi.",
    ("HAS 2017 · Maltraitance chez l’enfant : repérage et conduite à suivre ; Syndrome du bébé secoué (2017)", "https://www.has-sante.fr"), saisie=unique("+En anse de seau", "En bois vert", "En motte de beurre", "En cheveu")))
C(Carte("v71-364-33", "364-05", "imagerie", "Près de la colonne", "unique", 2,
    "Radiographie d’un nourrisson secoué, thorax serré à deux mains : quelles côtes regarder ?",
    ["Les côtes postérieures"],
    ["Compression du thorax", "Cals multiples"],
    "Siège",
    "Les lésions métaphysaires ont la même valeur.",
    ("HAS 2017 · Maltraitance chez l’enfant : repérage et conduite à suivre ; Syndrome du bébé secoué (2017)", "https://www.has-sante.fr"), saisie=unique("+Les côtes postérieures", "Les cartilages antérieurs", "Les côtes flottantes", "La première côte")))
C(Carte("v71-364-34", "364-05", "biologie", "Éliminer l’os fragile", "unique", 2,
    "Fracture suspecte de maltraitance chez un nourrisson : quel bilan sanguin ?",
    ["Un bilan phosphocalcique"],
    ["Vitamine D", "Rachitisme"],
    "Bilan",
    "On ajoute un bilan d’hémostase s’il y a des ecchymoses.",
    ("HAS 2017 · Maltraitance chez l’enfant : repérage et conduite à suivre ; Syndrome du bébé secoué (2017)", "https://www.has-sante.fr"), saisie=unique("+Un bilan phosphocalcique", "Un bilan lipidique", "Un bilan thyroïdien", "Un bilan martial")))
C(Carte("v71-364-35", "364-05", "sante-publique", "Écrire à la cellule", "unique", 2,
    "Situation préoccupante sans danger immédiat pour un enfant : à qui écrire ?",
    ["À la CRIP"],
    ["Information préoccupante", "Département"],
    "Destinataire",
    "Un danger grave et immédiat relève du procureur.",
    ("HAS 2017 · Maltraitance chez l’enfant : repérage et conduite à suivre ; Syndrome du bébé secoué (2017)", "https://www.has-sante.fr"), saisie=unique("+À la CRIP", "Au préfet", "Au conseil de l’Ordre", "Au juge des tutelles")))
C(Carte("v71-364-36", "364-07", "imagerie", "Face et profil", "unique", 1,
    "Imagerie d’une fracture de l’enfant : quels clichés demander ?",
    ["Deux incidences orthogonales"],
    ["Articulations incluses", "Radioprotection"],
    "Clichés",
    "Les clichés comparatifs ne sont pas systématiques.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Deux incidences orthogonales", "Une face seule", "Un cliché du côté sain", "Un corps entier")))
C(Carte("v71-364-37", "364-07", "imagerie", "Une douleur sans image", "unique", 7,
    "Salter I non déplacé : que voit-on sur le cliché ?",
    ["Un os normal"],
    ["Douleur sur la physe", "Gonflement"],
    "Résultat",
    "On immobilise sur la seule clinique.",
    ("Société française d’orthopédie pédiatrique (SOFOP) · Référentiel du collège d’orthopédie, item 364", "https://www.sofop.org"), saisie=unique("+Un os normal", "Un trait métaphysaire", "Un arrachement épiphysaire", "Une encoche en motte de beurre")))
C(Carte("v71-364-38", "364-04", "mecanismes", "Une cage à poules", "unique", 7,
    "Fracture supracondylienne à 6 ans : quelle chute en est responsable ?",
    ["Une chute coude tendu"],
    ["Déplacement postérieur", "Artère brachiale menacée"],
    "Mécanisme",
    "Le pic se situe entre 5 et 7 ans.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, traumatismes de l’enfant", "https://www.sfpediatrie.com"), saisie=unique("+Une chute coude tendu", "Une chute coude fléchi", "Une traction du bras", "Un choc direct latéral")))
