"""Item 363 · Fractures fréquentes de l’adulte et du sujet âgé."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

SOFCOT = ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr")
HAS = ("HAS · Fracture de l’extrémité supérieure du fémur chez le patient âgé, parcours, 2017-2023", "https://www.has-sante.fr")
GRIO = ("GRIO, SFR · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, 2018", "https://www.grio.org")

LOT = Lot(items=[363], theme={363: "rhumato"}, icone={363: "cane"}, etiquette={363: "Fractures du sujet âgé"})
C = LOT.cartes.append

C(Carte("frac-epid", "363-01", "sante-publique", "Épidémiologie des fractures", "match", 2,
    "Associe chaque fracture à son profil épidémiologique.",
    ["Fémur proximal : femme vers 80 ans, mortalité 20-25 % à 1 an ; EIR : femme ménopausée, fracture sentinelle"],
    ["Ostéoporose", "Chute"],
    "Épidémiologie",
    "Fracture de l’extrémité proximale du fémur : environ 75 000 à 80 000 par an en France, âge moyen vers 80-85 ans, trois quarts de femmes, mortalité de 20 à 25 % à 1 an et perte d’autonomie fréquente. Fracture de l’extrémité inférieure du radius : la plus fréquente des fractures de l’adulte, femme ménopausée vers 60 ans (fracture sentinelle de l’ostéoporose), ou adulte jeune lors d’un traumatisme violent.",
    SOFCOT, saisie=appariement(("Fracture du fémur proximal", "Femme vers 80 ans, mortalité élevée"), ("Fracture de l’extrémité inférieure du radius", "Femme de 60 ans, fracture sentinelle"), ("Fracture du radius de l’homme jeune", "Traumatisme à haute énergie"))))
C(Carte("frac-femur-meca", "363-02", "mecanismes", "Mécanisme des fractures du fémur proximal", "single", 1,
    "Mécanisme habituel d’une fracture du fémur proximal chez le sujet âgé ?",
    ["Chute de sa hauteur sur os ostéoporotique"],
    ["Faible énergie", "Choc direct sur le grand trochanter"],
    "Mécanisme",
    "Chez le sujet âgé, la fracture survient lors d’une chute de sa hauteur (faible énergie), par choc direct sur le grand trochanter, sur un os ostéoporotique. Chez le sujet jeune, elle impose un traumatisme violent (accident de la route, chute de hauteur). Toujours rechercher la cause de la chute.",
    SOFCOT, saisie=unique("+Chute de sa hauteur, os fragile", "Accident à haute énergie", "Fracture de fatigue habituelle", "Métastase")))
C(Carte("frac-femur-clinique", "363-03", "signes", "Clinique de la fracture du fémur proximal", "multi", 1,
    "Signes d’une fracture déplacée du fémur proximal ?",
    ["Impotence totale, douleur de l’aine, raccourcissement, rotation externe"],
    ["Après une chute", "Garden I : marche possible"],
    "Clinique",
    "Après une chute : douleur inguinale ou trochantérienne, impotence fonctionnelle totale (impossibilité de décoller le talon du lit), membre inférieur raccourci, en rotation externe et adduction. Une fracture engrenée (Garden I) peut permettre la marche. Examen : état cutané, pouls, sensibilité, recherche d’autres lésions et de la cause de la chute.",
    SOFCOT, saisie=multiple("+Impotence fonctionnelle totale", "+Raccourcissement du membre", "+Rotation externe", "+Douleur inguinale", "Rotation interne et abduction", "Œdème du pied isolé")))
C(Carte("frac-femur-imagerie", "363-04", "imagerie", "Imagerie du fémur proximal", "multi", 2,
    "Imagerie devant une suspicion de fracture du fémur proximal ?",
    ["Radiographies du bassin de face et de la hanche face et profil ; IRM si normales et suspicion"],
    ["Fracture occulte", "Classification"],
    "Imagerie",
    "Radiographies du bassin de face et de la hanche atteinte de face et de profil : confirmer la fracture, préciser son siège (col ou massif trochantérien), son déplacement (classification de Garden pour le col), l’état osseux et articulaire, et guider le traitement. Si les radiographies sont normales avec une forte suspicion clinique : IRM (ou scanner) pour une fracture occulte.",
    SOFCOT, saisie=multiple("+Radiographie du bassin de face", "+Radiographie de la hanche de face et profil", "+IRM si radiographies normales et doute", "Scintigraphie osseuse en urgence", "Échographie de hanche", "Densitométrie en urgence")))
C(Carte("frac-col-rx", "363-05", "imagerie", "Radiographie d’une fracture du col", "single", 1,
    "Radiographie de hanche : trait entre tête et massif trochantérien, déplacé. Diagnostic ?",
    ["Fracture du col fémoral"],
    ["Intracapsulaire", "Garden III ou IV"],
    "Radiographie",
    "Un trait de fracture situé entre la tête et le massif trochantérien, avec bascule de la tête en varus et perte de continuité des travées, signe une fracture cervicale vraie déplacée (Garden III ou IV), intracapsulaire, à risque d’ostéonécrose de la tête. Un trait passant entre les deux trochanters signe une fracture trochantérienne.",
    SOFCOT, saisie=unique("+Fracture du col fémoral", "Fracture de la diaphyse fémorale", "Luxation de hanche", "Coxarthrose")))
C(Carte("frac-garden", "363-06", "scores", "Classification de Garden", "match", 2,
    "Associe chaque stade de Garden à sa description.",
    ["I : engrenée en valgus ; II : non déplacée ; III : déplacée, travées en varus ; IV : déplacement complet, travées parallèles"],
    ["Pronostic vasculaire", "Fracture du col"],
    "Garden",
    "Classification de Garden des fractures du col fémoral : I, engrenée en coxa valga ; II, non déplacée ; III, déplacée en coxa vara avec travées céphaliques verticalisées, la capsule postérieure restant en continuité ; IV, déplacement complet avec travées céphaliques et cervicales parallèles. Le risque d’ostéonécrose croît avec le stade : I et II sont ostéosynthésées, III et IV du sujet âgé relèvent d’une arthroplastie.",
    SOFCOT, saisie=appariement(("Garden I", "Engrenée en coxa valga"), ("Garden II", "Non déplacée"), ("Garden III", "Déplacée en coxa vara"), ("Garden IV", "Déplacement complet, travées parallèles"))))
C(Carte("frac-types", "363-07", "maladies", "Types de fractures du fémur proximal", "sort", 2,
    "Fracture du col ou fracture trochantérienne ?",
    ["Col : intracapsulaire, ostéonécrose ; trochantérienne : extracapsulaire, saignement, consolide bien"],
    ["Vascularisation de la tête", "Pertes sanguines"],
    "Type",
    "Fractures du col (intracapsulaires) : menacent la vascularisation de la tête (ostéonécrose, pseudarthrose), peu hémorragiques. Fractures trochantériennes (extracapsulaires : pertrochantériennes, intertrochantériennes, sous-trochantériennes) : os spongieux bien vascularisé, bonne consolidation, mais saignement important (anémie). Fractures de la tête fémorale : rares, après luxation.",
    SOFCOT, saisie=tri("Fracture du col", "Fracture trochantérienne", a=["Intracapsulaire", "Risque d’ostéonécrose de la tête", "Arthroplastie si déplacée chez l’âgé"], b=["Extracapsulaire", "Saignement important", "Clou centromédullaire"])))
C(Carte("frac-urgence", "363-08", "prises-en-charge", "Urgence de la fracture du fémur", "multi", 1,
    "Pourquoi opérer rapidement une fracture du fémur proximal du sujet âgé ?",
    ["Moins de mortalité, de complications de décubitus et de perte d’autonomie"],
    ["Dans les 48 heures", "Bloc iliofascial"],
    "Urgence",
    "Une chirurgie dans les 24 à 48 heures réduit la mortalité, les complications de décubitus (escarres, thromboses, pneumopathies, confusion) et la durée de séjour. Dès les urgences : analgésie (bloc iliofascial, paracétamol, morphine titrée), prévention des escarres, bilan préopératoire, gestion des anticoagulants et antiagrégants, hydratation.",
    HAS, saisie=multiple("+Réduire la mortalité", "+Limiter les escarres", "+Limiter la confusion", "+Permettre un lever précoce", "Attendre la consolidation spontanée", "Réaliser une densitométrie préopératoire")))
C(Carte("frac-femur-ttt", "363-09", "prises-en-charge", "Traitement de la fracture du fémur proximal", "match", 2,
    "Associe chaque fracture au traitement chirurgical habituel chez le sujet âgé.",
    ["Col non déplacé : vissage ; col déplacé : prothèse ; trochantérienne : clou ou vis-plaque"],
    ["Appui immédiat", "Lever précoce"],
    "Traitement",
    "Traitement chirurgical quasi systématique, avec lever et appui précoces. Col non déplacé (Garden I-II) : ostéosynthèse par vissage. Col déplacé (Garden III-IV) chez le sujet âgé : arthroplastie (prothèse intermédiaire ou totale) ; chez le sujet jeune : ostéosynthèse en urgence pour conserver la tête. Fracture trochantérienne : ostéosynthèse par clou centromédullaire ou vis-plaque.",
    SOFCOT, saisie=appariement(("Col Garden I chez l’âgé", "Ostéosynthèse par vissage"), ("Col Garden IV chez l’âgé", "Arthroplastie de hanche"), ("Fracture pertrochantérienne", "Clou centromédullaire"))))
C(Carte("frac-complic-imm", "363-10", "complications", "Complications immédiates", "multi", 2,
    "Complications précoces d’une fracture du fémur proximal du sujet âgé ?",
    ["Anémie, confusion, escarres, thrombose, rétention urinaire, décompensation"],
    ["Prévention", "Orthogériatrie"],
    "Complications",
    "Complications précoces : anémie (surtout trochantérienne), confusion, décompensation de comorbidités (cardiaque, respiratoire, rénale), rétention urinaire, fécalome, escarres, thrombose veineuse et embolie, pneumopathie. Prévention : analgésie, chirurgie rapide, lever précoce, anticoagulation préventive, matelas adapté, hydratation, nutrition, surveillance urinaire et du transit.",
    HAS, saisie=multiple("+Confusion", "+Escarres", "+Thrombose veineuse", "+Anémie", "+Rétention urinaire", "Ostéonécrose dès J1", "Pseudarthrose à J3")))
C(Carte("frac-complic-tard", "363-11", "complications", "Complications secondaires et tardives", "sort", 3,
    "Complication propre au col ou commune aux fractures du fémur proximal ?",
    ["Col : ostéonécrose, pseudarthrose ; communes : infection, luxation de prothèse, perte d’autonomie"],
    ["Vascularisation céphalique", "Institutionnalisation"],
    "Complications",
    "Complications tardives propres aux fractures du col ostéosynthésées : ostéonécrose de la tête fémorale, pseudarthrose. Complications communes : infection du site opératoire, luxation de prothèse, démontage du matériel, cal vicieux, perte d’autonomie, institutionnalisation, récidive de chute et nouvelle fracture, décès.",
    SOFCOT, saisie=tri("Propre au col", "Commune", a=["Ostéonécrose de la tête fémorale", "Pseudarthrose du col"], b=["Infection du site opératoire", "Perte d’autonomie", "Nouvelle chute"])))
C(Carte("frac-orthogeriatrie", "363-12", "prises-en-charge", "Pathologies associées", "multi", 1,
    "Prise en charge des pathologies associées à la fracture du fémur proximal ?",
    ["Cause de la chute, dénutrition, confusion, ostéoporose, prévention des chutes"],
    ["Gériatre et chirurgien", "Bisphosphonate"],
    "Orthogériatrie",
    "Prise en charge orthogériatrique : rechercher la cause de la chute (malaise, syncope, trouble du rythme, hypotension orthostatique, médicaments), évaluer et traiter dénutrition, troubles cognitifs et confusion, comorbidités ; traiter l’ostéoporose après la fracture (vitamine D, calcium, bisphosphonate comme l’acide zolédronique) ; rééducation et prévention des chutes, retour à domicile organisé.",
    GRIO, saisie=multiple("+Recherche de la cause de la chute", "+Dépistage de la dénutrition", "+Traitement de l’ostéoporose", "+Prévention des chutes", "Repos au lit prolongé", "Arrêt de l’activité physique")))
C(Carte("frac-eir-meca", "363-13", "mecanismes", "Mécanisme des fractures du radius", "match", 2,
    "Associe chaque mécanisme à la fracture de l’extrémité inférieure du radius.",
    ["Chute paume en extension : Pouteau-Colles ; poignet en flexion : Goyrand-Smith"],
    ["Déplacement", "Chute sur la main"],
    "Mécanisme",
    "Chute sur la paume de la main, poignet en extension : compression postérieure, déplacement postérieur (Pouteau-Colles), la plus fréquente. Chute sur le dos de la main, poignet en flexion : déplacement antérieur (Goyrand-Smith). Chez le sujet jeune, mécanisme à haute énergie avec fractures articulaires complexes.",
    SOFCOT, saisie=appariement(("Chute sur la paume, poignet en extension", "Pouteau-Colles"), ("Chute sur le dos de la main, poignet fléchi", "Goyrand-Smith"), ("Traumatisme violent du sujet jeune", "Fracture articulaire complexe"))))
C(Carte("frac-eir-clinique", "363-14", "signes", "Clinique de la fracture du radius", "multi", 1,
    "Signes cliniques d’une fracture de Pouteau-Colles ?",
    ["Déformation en dos de fourchette, main en baïonnette, styloïdes alignées"],
    ["Profil et face", "Complication nerveuse"],
    "Clinique",
    "Douleur et impotence du poignet après une chute ; de profil, déformation en dos de fourchette (bascule postérieure) ; de face, main en baïonnette (translation radiale) et horizontalisation de la ligne bistyloïdienne (styloïde radiale remontée au niveau de l’ulnaire). Rechercher l’ouverture cutanée, l’atteinte du nerf médian, les pouls et les lésions associées.",
    SOFCOT, saisie=multiple("+Déformation en dos de fourchette", "+Main en baïonnette", "+Horizontalisation de la ligne bistyloïdienne", "+Examen du nerf médian", "Déformation en col de cygne", "Ecchymose du talon")))
C(Carte("frac-eir-imagerie", "363-15", "imagerie", "Imagerie du poignet", "single", 1,
    "Imagerie de première intention devant une suspicion de fracture du radius distal ?",
    ["Radiographies du poignet face et profil"],
    ["Scanner si articulaire", "Scaphoïde"],
    "Imagerie",
    "Radiographies du poignet de face et de profil : confirmer la fracture, préciser le trait (extra ou intra-articulaire), le déplacement (bascule, ascension radiale), les lésions associées (styloïde ulnaire, scaphoïde, luxation). Scanner en cas de fracture articulaire complexe pour planifier la chirurgie.",
    SOFCOT, saisie=unique("+Radiographies face et profil", "IRM du poignet", "Échographie", "Scintigraphie osseuse précoce")))
C(Carte("frac-colles-rx", "363-16", "imagerie", "Radiographie de Pouteau-Colles", "multi", 2,
    "Signes radiographiques d’une fracture de Pouteau-Colles ?",
    ["Trait métaphysaire, bascule postérieure, ascension du radius, fracture de la styloïde ulnaire"],
    ["Profil", "Face"],
    "Radiographie",
    "Pouteau-Colles : trait métaphysaire transversal à 2 cm environ de l’interligne, bascule postérieure de l’épiphyse sur le profil (perte de l’antéversion de la glène radiale), ascension radiale et translation latérale sur la face, fréquente fracture associée de la styloïde ulnaire, parfois comminution postérieure.",
    SOFCOT, saisie=multiple("+Trait métaphysaire transversal", "+Bascule postérieure de l’épiphyse", "+Ascension du radius", "+Fracture de la styloïde ulnaire", "Bascule antérieure de l’épiphyse", "Luxation de l’épaule")))
C(Carte("frac-eir-gravite", "363-17", "signes", "Gravité immédiate", "multi", 1,
    "Signes de gravité immédiate d’une fracture du poignet ?",
    ["Ouverture cutanée, atteinte du nerf médian, lésion vasculaire, syndrome des loges"],
    ["Urgence", "Examen avant tout geste"],
    "Gravité",
    "Rechercher avant tout geste : ouverture cutanée (antibioprophylaxie, parage, tétanos), atteinte du nerf médian (paresthésies et hypoesthésie des trois premiers doigts, canal carpien aigu), lésion vasculaire (pouls radial, recoloration), syndrome des loges, lésions associées (luxation du carpe, fracture du scaphoïde, autres fractures).",
    SOFCOT, saisie=multiple("+Ouverture cutanée", "+Paresthésies des trois premiers doigts", "+Abolition du pouls radial", "+Syndrome des loges", "Ecchymose dorsale isolée", "Douleur modérée")))
C(Carte("frac-eir-formes", "363-18", "maladies", "Formes des fractures du radius distal", "match", 3,
    "Associe chaque forme à sa caractéristique.",
    ["Pouteau-Colles : postérieure ; Goyrand-Smith : antérieure ; marginale antérieure : instable ; enfant : motte de beurre"],
    ["Stabilité", "Âge"],
    "Forme",
    "Extra-articulaires : Pouteau-Colles (déplacement postérieur), Goyrand-Smith (déplacement antérieur). Articulaires : marginale antérieure (instable, subluxation du carpe), marginale postérieure, cunéenne externe (styloïde radiale), comminutives. Chez l’enfant : fracture en motte de beurre, en bois vert, décollement épiphysaire.",
    SOFCOT, saisie=appariement(("Pouteau-Colles", "Déplacement postérieur extra-articulaire"), ("Goyrand-Smith", "Déplacement antérieur extra-articulaire"), ("Marginale antérieure", "Fracture articulaire instable"), ("Motte de beurre", "Fracture de l’enfant"))))
C(Carte("frac-eir-complic", "363-19", "complications", "Complications de la fracture du radius", "match", 2,
    "Associe chaque complication à sa période.",
    ["Immédiate : ouverture, médian ; secondaire : déplacement, SDRC ; tardive : cal vicieux, rupture du long extenseur du pouce"],
    ["Surveillance", "Plâtre"],
    "Période",
    "Immédiates : ouverture cutanée, atteinte du nerf médian, lésion vasculaire. Secondaires : déplacement secondaire sous plâtre, compression par le plâtre, syndrome des loges, syndrome douloureux régional complexe de type 1 (algodystrophie), infection sur broches. Tardives : cal vicieux, arthrose radiocarpienne, rupture du tendon long extenseur du pouce, raideur, syndrome du canal carpien.",
    SOFCOT, saisie=appariement(("Compression du nerf médian à l’admission", "Immédiate"), ("Déplacement secondaire sous plâtre", "Secondaire"), ("Rupture du long extenseur du pouce", "Tardive"))))
C(Carte("frac-eir-ttt", "363-20", "prises-en-charge", "Traitement de la fracture du radius distal", "sort", 2,
    "Traitement orthopédique ou chirurgical ?",
    ["Orthopédique : non déplacée, stable ; chirurgical : déplacée, instable, articulaire"],
    ["Broches, plaque antérieure", "Ostéoporose"],
    "Traitement",
    "Fracture non déplacée et stable : traitement orthopédique, immobilisation plâtrée ou résine environ 6 semaines, avec surveillance radiographique. Fracture déplacée : réduction et ostéosynthèse (broches de Kapandji, plaque antérieure verrouillée), surtout si instable ou articulaire. Rééducation dans tous les cas ; chez la femme ménopausée, bilan d’ostéoporose (densitométrie).",
    SOFCOT, saisie=tri("Orthopédique", "Chirurgical", a=["Fracture non déplacée stable", "Immobilisation plâtrée 6 semaines"], b=["Fracture marginale antérieure", "Fracture déplacée instable", "Plaque antérieure verrouillée"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "frac-orthogeriatrie": "edn-363-12-v58",
    "frac-epid": "lot-363-01",
    "frac-femur-meca": "lot-363-02",
    "frac-femur-clinique": "lot-363-03",
    "frac-femur-imagerie": "lot-363-04",
    "frac-garden": "lot-363-06",
    "frac-types": "lot-363-07",
    "frac-urgence": "lot-363-08",
    "frac-femur-ttt": "lot-363-09",
    "frac-complic-imm": "lot-363-10",
    "frac-complic-tard": "lot-363-11",
    "frac-eir-meca": "lot-363-13",
    "frac-eir-clinique": "lot-363-14",
    "frac-eir-imagerie": "lot-363-15",
    "frac-eir-gravite": "lot-363-17",
    "frac-eir-formes": "lot-363-18",
    "frac-eir-complic": "lot-363-19",
    "frac-eir-ttt": "lot-363-20"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("frac-v-delai", "363-08", "prises-en-charge", "Urgence de la fracture du fémur proximal", "single", 6,
    "Fracture du fémur proximal du sujet âgé : délai chirurgical recommandé ?",
    ["Moins de 48 heures"],
    ["Décubitus", "Mortalité", "Lever précoce"],
    "Urgence relative",
    "La fracture du fémur proximal du sujet âgé doit être opérée rapidement (idéalement dans les 24-48 h) pour réduire la mortalité, les complications de décubitus (escarres, thrombose, infections, confusion) et permettre un lever et un appui précoces.",
    HAS, saisie=unique("+Moins de 48 heures", "Moins d’une semaine", "Après 15 jours de traction", "Après bilan cardiaque complet")))
C(Carte("frac-v-median", "363-17", "complications", "Gravité d’une fracture du poignet", "single", 6,
    "Fracture du poignet, paresthésies du pouce et de l’index. Atteinte ?",
    ["Nerf médian"],
    ["Canal carpien", "Pulpe", "Compression"],
    "Gravité immédiate",
    "Signes de gravité immédiate d’une fracture de l’extrémité inférieure du radius : ouverture cutanée, atteinte nerveuse (nerf médian surtout : paresthésies du pouce, de l’index et du médius), lésion vasculaire, syndrome des loges, lésions associées (scaphoïde, carpe).",
    SOFCOT, saisie=unique("+Nerf médian", "Nerf ulnaire", "Nerf radial", "Plexus brachial")))
C(Carte("frac-v-ortho", "363-12", "prises-en-charge", "Orthogériatrie", "truefalse", 6,
    "Fracture du fémur proximal, pathologies associées : vrai ou faux ?",
    ["Chute, confusion, dénutrition, ostéoporose"],
    ["Malaise", "Délire", "Densité"],
    "Approche globale",
    "Prise en charge orthogériatrique : cause de la chute (malaise, médicaments), confusion postopératoire fréquente, dénutrition, escarres, thrombose, douleur, rétention et infections urinaires, autonomie et rééducation, traitement de l’ostéoporose débuté sans attendre (fracture sévère).",
    HAS, saisie=vrai_faux("V La cause de la chute doit être recherchée | La cause de la chute est sans intérêt",
                          "V La confusion postopératoire est fréquente | La confusion postopératoire est rare",
                          "F Le traitement de l’ostéoporose attend la consolidation | Le traitement de l’ostéoporose débute sans attendre")))
C(Carte("frac-v-clin", "363-03", "signes", "Clinique de la fracture du fémur proximal", "single", 5,
    "Chute, impotence, membre inférieur raccourci en rotation externe. Diagnostic ?",
    ["Fracture du col fémoral"],
    ["Hanche", "Adduction", "Aine"],
    "Sujet âgé",
    "Fracture déplacée du fémur proximal : impotence fonctionnelle totale, douleur de l’aine, membre inférieur raccourci, en rotation externe et adduction. Fracture non déplacée : impotence partielle, marche possible. Luxation postérieure de hanche : rotation interne.",
    SOFCOT, saisie=unique("+Fracture du col fémoral", "Luxation postérieure de hanche", "Contusion de hanche", "Fracture de rotule")))
C(Carte("frac-v-colles", "363-14", "signes", "Fracture de Pouteau-Colles", "single", 6,
    "Fracture de Pouteau-Colles : sens du déplacement du fragment distal ?",
    ["Postérieur"],
    ["Dos de fourchette", "Extension", "Chute paume"],
    "Main en hyperextension",
    "Pouteau-Colles : fracture de l’extrémité inférieure du radius à déplacement postérieur (chute sur la paume, poignet en extension) : déformation en dos de fourchette, main en baïonnette, ligne bistyloïdienne horizontalisée. Goyrand-Smith : déplacement antérieur.",
    SOFCOT, saisie=unique("+Postérieur", "Antérieur", "Médial pur", "Proximal")))
C(Carte("frac-w-femur-delai", "363-08", "prises-en-charge", "Fracture du fémur proximal", "single", 6,
    "Fracture du col fémoral du sujet âgé : délai recommandé de chirurgie ?",
    ["Moins de 48 heures"],
    ["Mortalité", "Décubitus", "Délai"],
    "Chirurgie précoce",
    "La fracture de l’extrémité supérieure du fémur du sujet âgé est opérée dans les 48 heures : le retard augmente la mortalité et les complications de décubitus ; mise en charge précoce.",
    HAS, saisie=unique("+Moins de 48 heures", "Après 2 semaines", "Après consolidation", "Traitement orthopédique par traction prolongée")))
C(Carte("frac-w-grav", "363-17", "signes", "Gravité d’une fracture", "single", 6,
    "Fracture fermée du poignet : signe de gravité immédiate à rechercher ?",
    ["Trouble vasculo-nerveux"],
    ["Pouls", "Sensibilité", "Motricité"],
    "Examen distal",
    "Devant toute fracture, rechercher une ouverture cutanée, une atteinte vasculaire ou nerveuse (pouls, sensibilité, motricité en aval) et un syndrome des loges.",
    SOFCOT, saisie=unique("+Trouble vasculo-nerveux", "Ecchymose", "Œdème", "Douleur à la palpation de la tabatière")))
C(Carte("frac-w-esh-img", "363-04", "imagerie", "Fracture de l’extrémité supérieure de l’humérus", "single", 6,
    "Fracture de l’extrémité supérieure de l’humérus : incidences radiographiques ?",
    ["Face et profil de Lamy"],
    ["Omoplate", "Luxation", "Scapula"],
    "Deux incidences",
    "Devant une suspicion de fracture de l’humérus proximal : radiographies de face et de profil (profil de Lamy) pour rechercher une luxation associée ; scanner si fracture complexe.",
    SOFCOT, saisie=unique("+Face et profil de Lamy", "IRM d’emblée", "Échographie", "Scintigraphie osseuse au technétium")))
C(Carte("frac-w-poignet-img", "363-15", "imagerie", "Fracture de l’extrémité inférieure du radius", "single", 6,
    "Fracture du radius distal : radiographies à demander ?",
    ["Poignet de face et de profil"],
    ["Bascule", "Déplacement", "Incidences"],
    "Analyse du déplacement",
    "Les radiographies du poignet de face et de profil analysent le trait, la bascule (postérieure dans Pouteau-Colles), l’atteinte articulaire et la fracture associée de la styloïde ulnaire.",
    SOFCOT, saisie=unique("+Poignet de face et de profil", "Main de face", "IRM", "Scanner du coude et de l’avant-bras")))
C(Carte("frac-w-col-signe", "363-05", "imagerie", "Fracture du col fémoral", "single", 6,
    "Fracture du col fémoral déplacée : attitude clinique typique du membre ?",
    ["Raccourcissement et rotation externe"],
    ["Adduction", "Pied", "Attitude vicieuse"],
    "Déplacement",
    "Une fracture du col déplacée donne un membre inférieur raccourci, en rotation externe et adduction ; la radiographie de hanche de face confirme et classe (Garden).",
    SOFCOT, saisie=unique("+Raccourcissement et rotation externe", "Allongement", "Rotation interne", "Membre normal sans déformation visible")))
C(Carte("frac-w-colles", "363-16", "imagerie", "Fracture de Pouteau-Colles", "single", 6,
    "Fracture de Pouteau-Colles : sens du déplacement de l’épiphyse radiale ?",
    ["Postérieur"],
    ["Dos de fourchette", "Bascule", "Profil"],
    "Chute main en extension",
    "La fracture de Pouteau-Colles, par chute sur la paume, déplace l’épiphyse radiale en arrière (bascule postérieure, aspect en dos de fourchette) ; Goyrand-Smith : bascule antérieure.",
    SOFCOT, saisie=unique("+Postérieur", "Antérieur", "Médial", "Sans déplacement")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("frac-u-fp1", "363-03", "signes", "Fracture du fémur proximal", "single", 4,
    "Sujet âgé après chute, membre raccourci en rotation externe : diagnostic ?",
    ["Fracture déplacée du fémur proximal"],
    ["Rotation", "Raccourcissement", "Talon"],
    "Attitude vicieuse",
    "Fracture déplacée du fémur proximal : douleur de hanche, impotence totale (impossibilité de décoller le talon du lit), raccourcissement, rotation externe et adduction ; une fracture non déplacée (engrenée) peut permettre la marche ; la luxation postérieure de hanche donne au contraire une rotation interne.",
    SOFCOT, saisie=unique("+Fracture déplacée du fémur proximal", "Luxation postérieure de la hanche", "Fracture du cadre obturateur homolatéral", "Contusion simple de la fesse")))
C(Carte("frac-u-fp2", "363-03", "signes", "Fracture engrenée", "truefalse", 5,
    "Fractures de la hanche du sujet âgé : vrai ou faux ?",
    ["Marche possible si engrenée"],
    ["Impotence", "Radiographie", "Chute"],
    "Piège",
    "Une fracture non déplacée (engrenée en valgus) peut permettre la marche : radiographie devant toute douleur de hanche après une chute chez le sujet âgé ; la luxation postérieure de hanche met le membre en flexion, adduction, rotation interne.",
    SOFCOT, saisie=vrai_faux("V Une fracture engrenée peut permettre la marche | Une fracture engrenée empêche la marche dans la majorité des cas",
                             "V La luxation postérieure donne une rotation interne | La luxation postérieure donne une rotation externe",
                             "V L’impossibilité de décoller le talon du lit est évocatrice | Décoller le talon du lit est facile en cas de fracture déplacée")))
C(Carte("frac-u-urg1", "363-08", "prises-en-charge", "Délai opératoire", "single", 4,
    "Fracture du fémur proximal opérée du sujet âgé : reprise de l’appui ?",
    ["Précoce, selon la douleur"],
    ["Lever", "Décubitus", "Rééducation"],
    "Mise en charge",
    "La fracture du fémur proximal du sujet âgé doit être opérée rapidement, idéalement dans les 24-48 h : le retard augmente la mortalité, les complications de décubitus et la durée de séjour ; mise en charge précoce.",
    HAS, saisie=unique("+Précoce, selon la douleur", "Après 6 semaines de décharge", "Après consolidation radiologique", "Après 3 mois de décharge")))
C(Carte("frac-u-urg2", "363-08", "prises-en-charge", "Fémur proximal", "truefalse", 5,
    "Fracture du fémur proximal du sujet âgé : vrai ou faux ?",
    ["Chirurgie rapide, appui précoce"],
    ["Mortalité", "Décubitus", "Lever"],
    "Objectif",
    "Le but est d’opérer vite et de permettre une mise en charge précoce : le retard opératoire augmente la mortalité et la durée de séjour.",
    HAS, saisie=vrai_faux("V Le retard opératoire augmente la mortalité | Le retard opératoire est sans effet sur la mortalité",
                          "V La mise en charge est précoce | La mise en charge est différée de 3 mois",
                          "V Le retard allonge la durée de séjour | Le retard raccourcit la durée de séjour")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("frac-s-eir1", "363-14", "signes", "Styloïde radiale", "single", 6,
    "Fracture de l’extrémité inférieure du radius : position de la styloïde radiale ?",
    ["Remontée au niveau de l’ulnaire"],
    ["Laugier", "Palpation", "Raccourcissement"],
    "Examen",
    "Fracture de Pouteau-Colles : impotence du poignet après une chute sur la paume, déformation en dos de fourchette (profil) et en baïonnette (face), translation radiale, styloïde radiale remontée au niveau de la styloïde ulnaire (signe de Laugier) ; rechercher une ouverture cutanée et une atteinte du nerf médian.",
    SOFCOT, saisie=unique("+Remontée au niveau de l’ulnaire", "Abaissée nettement sous l’ulnaire", "Position normale", "Luxée en avant")))
C(Carte("frac-s-eir2", "363-14", "complications", "Examen initial", "single", 5,
    "Fracture du poignet : nerf à examiner systématiquement ?",
    ["Nerf médian"],
    ["Canal carpien", "Sensibilité", "Pouce"],
    "Complications",
    "Devant une fracture de l’extrémité inférieure du radius : rechercher une ouverture cutanée, une atteinte du nerf médian (sensibilité de la pulpe de l’index), un trouble vasculaire, et les lésions associées (styloïde ulnaire, scaphoïde).",
    SOFCOT, saisie=unique("+Nerf médian", "Nerf phrénique", "Nerf sciatique", "Nerf facial")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("frac-h-img1", "363-04", "imagerie", "Humérus proximal : scanner", "single", 5,
    "Fracture de l’extrémité supérieure de l’humérus complexe : imagerie complémentaire ?",
    ["Scanner"],
    ["Profil de Lamy", "Luxation"],
    "Imagerie",
    "Fracture de l’extrémité supérieure de l’humérus : radiographies de face et profil de Lamy (luxation associée), scanner si fracture complexe ou bilan préopératoire. Fémur proximal : bassin de face et hanche face et profil.",
    SOFCOT, saisie=unique("+Scanner", "Échographie", "Scintigraphie osseuse", "Arthrographie")))
C(Carte("frac-h-eir1", "363-17", "complications", "Poignet : canal carpien aigu", "single", 5,
    "Fracture du radius distal, paresthésies du médian croissantes : complication ?",
    ["Canal carpien aigu"],
    ["Décompression", "Urgence"],
    "Gravité",
    "Signes de gravité immédiate d’une fracture de l’extrémité inférieure du radius : ouverture cutanée, lésion vasculaire, atteinte du nerf médian, canal carpien aigu (décompression urgente), syndrome des loges, lésions associées.",
    SOFCOT, saisie=unique("+Canal carpien aigu", "Algodystrophie", "Cal vicieux", "Pseudarthrose septique du radius")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("frac-f-or1", "363-12", "medicaments", "FESF : ostéoporose", "single", 6,
    "Après fracture de hanche ostéoporotique : traitement anti-ostéoporotique de référence ?",
    ["Acide zolédronique IV"],
    ["Bisphosphonate", "Perfusion"],
    "Prévention secondaire",
    "Fracture du fémur proximal : prise en charge orthogériatrique (chute, confusion, dénutrition, douleur, thrombose), traitement de l’ostéoporose (bisphosphonate comme l’acide zolédronique, après correction de la vitamine D), retour à domicile organisé.",
    GRIO, saisie=unique("+Acide zolédronique IV", "Calcitonine", "Fluor", "Œstrogènes")))
C(Carte("frac-f-eir1", "363-15", "imagerie", "Radius distal : scanner", "single", 6,
    "Fracture articulaire complexe du radius distal : examen avant chirurgie ?",
    ["Scanner du poignet"],
    ["Articulaire", "Planification"],
    "Imagerie",
    "Fracture de l’extrémité inférieure du radius : radiographies de face et de profil (trait, déplacement, styloïde ulnaire associée) ; scanner en cas de fracture articulaire complexe pour planifier la chirurgie.",
    SOFCOT, saisie=unique("+Scanner du poignet", "IRM du poignet", "Échographie", "Scintigraphie")))
C(Carte("frac-f-col1", "363-05", "imagerie", "Col fémoral : déplacement", "single", 6,
    "Radiographie : fracture du col fémoral avec bascule de la tête en varus : type ?",
    ["Fracture déplacée"],
    ["Travées", "Bascule"],
    "Lecture",
    "Fracture du col fémoral : trait entre tête et massif trochantérien, perte de continuité des travées ; déplacée si bascule de la tête en varus (Garden III-IV), engrenée en valgus (Garden I) ; la radiographie de hanche de face et profil confirme.",
    SOFCOT, saisie=unique("+Fracture déplacée", "Fracture engrenée en valgus", "Fracture pertrochantérienne", "Fracture de fatigue")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("frac-b-pc2", "363-16", "imagerie", "Goyrand-Smith", "single", 4,
    "Fracture du radius distal à déplacement antérieur : nom ?",
    ["Goyrand-Smith"],
    ["Dos de la main", "Antérieur"],
    "Nom",
    "La fracture de Goyrand-Smith, à déplacement antérieur, survient par chute sur le dos de la main ; Pouteau-Colles déplace en arrière.",
    SOFCOT, saisie=unique("+Goyrand-Smith", "Pouteau-Colles", "Monteggia", "Galeazzi")))
C(Carte("frac-b-pc3", "363-16", "signes", "Mécanisme de Pouteau-Colles", "single", 5,
    "Pouteau-Colles : mécanisme ?",
    ["Chute sur la paume"],
    ["Extension", "Ostéoporose"],
    "Mécanisme",
    "Chute sur la paume, poignet en extension, souvent chez une femme âgée ostéoporotique (fracture sentinelle).",
    GRIO, saisie=unique("+Chute sur la paume", "Chute sur le dos de la main", "Torsion axiale", "Choc direct latéral")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("frac-r-fem1", "363-09", "prises-en-charge", "Fracture du fémur proximal : traitement", "match", 5,
    "Associer situation et traitement",
    ["Associer"],
    ["Ostéonécrose", "Appui"],
    "Principes",
    "Traitement chirurgical quasi systématique avec lever et appui précoces ; col non déplacé (Garden I-II) : ostéosynthèse ; col déplacé (Garden III-IV) du sujet âgé : arthroplastie ; col déplacé chez le sujet jeune : ostéosynthèse en urgence pour conserver la tête ; fracture trochantérienne : ostéosynthèse (clou).",
    SOFCOT, saisie=appariement(("Garden IV, 85 ans", "Arthroplastie"), ("Garden III, 35 ans", "Ostéosynthèse en urgence"), ("Garden I", "Ostéosynthèse"), ("Fracture trochantérienne", "Clou centromédullaire"))))
C(Carte("frac-r-gar1", "363-06", "scores", "Classification de Garden", "match", 5,
    "Associer stade de Garden et description",
    ["Associer"],
    ["Col", "Travées"],
    "Garden",
    "Garden I : engrènement en coxa valga ; II : non déplacée ; III : déplacée en coxa vara, la capsule postérieure restant en continuité ; IV : déplacement complet, capsule rompue. Le risque d’ostéonécrose croît avec le stade ; I-II sont ostéosynthésées, III-IV du sujet âgé relèvent d’une arthroplastie.",
    SOFCOT, saisie=appariement(("Garden I", "Engrènement en valgus"), ("Garden II", "Non déplacée"), ("Garden III", "Varus, capsule continue"), ("Garden IV", "Déplacement complet"))))
C(Carte("frac-r-eir1", "363-18", "maladies", "Fractures de l’extrémité inférieure du radius", "match", 5,
    "Associer forme de fracture du radius distal et caractéristique",
    ["Associer"],
    ["Poignet", "Enfant"],
    "Formes",
    "Pouteau-Colles : extension, déplacement postérieur ; Goyrand-Smith : flexion, déplacement antérieur ; marginale antérieure avec subluxation du carpe ; cunéenne externe et fracture de la styloïde radiale ; comminutives du sujet âgé ; chez l’enfant : en bois vert, en motte de beurre, décollement épiphysaire.",
    SOFCOT, saisie=appariement(("Pouteau-Colles", "Déplacement postérieur"), ("Goyrand-Smith", "Déplacement antérieur"), ("Marginale antérieure", "Subluxation du carpe"), ("Enfant", "Bois vert"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("frac-t-rad1", "363-20", "prises-en-charge", "Fracture du radius distal", "truefalse", 4,
    "Fracture de l’extrémité inférieure du radius : vrai ou faux ?",
    ["Évaluer"],
    ["Ostéoporose", "Kapandji"],
    "Traitement",
    "Non déplacée : immobilisation avec surveillance radiographique. Déplacée : réduction puis ostéosynthèse (broches de Kapandji, plaque antérieure). Fracture à faible énergie chez la femme ménopausée : bilan d’ostéoporose (fracture sentinelle).",
    SOFCOT, saisie=vrai_faux("V Bilan d’ostéoporose après 50 ans | Pas de bilan osseux", "V Broches de Kapandji possibles | Prothèse en première intention", "V Surveillance radiographique sous plâtre | Pas de contrôle sous plâtre")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("frac-i-cpl1", "363-10", "complications", "Fracture du fémur proximal : complications précoces", "multiple", 4,
    "Fracture de hanche opérée à 85 ans : complications des premiers jours ?",
    ["Maladie thromboembolique", "Escarres", "Confusion", "Anémie surtout trochantérienne"],
    ["Décubitus", "Lever"],
    "Complications",
    "Complications précoces : décompensation de comorbidités, confusion, maladie thromboembolique, escarres, infections, rétention urinaire, anémie (surtout trochantérienne), dénutrition. Prévention : chirurgie rapide (< 48 h), lever précoce, anticoagulation préventive, matelas adapté, analgésie, prise en charge orthogériatrique.",
    SOFCOT, saisie=multiple("+Maladie thromboembolique", "+Escarres", "+Confusion", "+Anémie surtout trochantérienne", "Hypercalcémie", "Hypertension artérielle")))
C(Carte("frac-i-cpl2", "363-10", "prises-en-charge", "Fracture du col : prévention des complications", "multiple", 4,
    "Fracture de hanche du sujet âgé : prévention des complications ?",
    ["Chirurgie dans les 48 heures", "Lever précoce", "Anticoagulation préventive", "Matelas adapté"],
    ["Décubitus", "Orthogériatrie"],
    "Prévention",
    "Prévention : chirurgie rapide (< 48 h), lever précoce dès J1, anticoagulation préventive, matelas adapté, analgésie multimodale (bloc iliofascial), dépistage de la confusion, nutrition, prise en charge orthogériatrique.",
    SOFCOT, saisie=multiple("+Chirurgie dans les 48 heures", "+Lever précoce", "+Anticoagulation préventive", "+Matelas adapté", "Traction et repos de 6 semaines", "Report de la chirurgie au-delà de 5 jours")))
C(Carte("frac-i-cpl3", "363-10", "complications", "Fracture trochantérienne : anémie", "unique", 4,
    "Fracture du fémur proximal la plus hémorragique ?",
    ["Fracture trochantérienne"],
    ["Spongieux", "Transfusion"],
    "Hémorragie",
    "Les fractures trochantériennes (os spongieux, extracapsulaires) saignent davantage que les fractures du col (intracapsulaires) : anémie fréquente, surveillance de l’hémoglobine.",
    SOFCOT, saisie=unique("+Fracture trochantérienne", "Fracture du col non déplacée", "Fracture du col sous-capitale engrenée", "Fracture de la tête fémorale")))
C(Carte("frac-i-mec1", "363-02", "mecanismes", "Fémur proximal : mécanismes", "match", 4,
    "Terrain et mécanisme de fracture : appariez.",
    ["Appariement"],
    ["Terrain", "Traumatisme"],
    "Mécanismes",
    "Sujet âgé : chute de faible énergie, par choc direct sur le grand trochanter, sur os ostéoporotique ; rechercher la cause de la chute. Sujet jeune : traumatisme violent (accident de la route, chute de hauteur). Fracture de fatigue : contraintes répétées (militaire, coureur).",
    SOFCOT, saisie=appariement(("Sujet âgé", "Chute de faible énergie"), ("Sujet jeune", "Accident de la route"), ("Coureur de fond", "Fracture de fatigue"))))
C(Carte("frac-i-mec2", "363-02", "mecanismes", "Fracture du col chez le jeune", "vrai_faux", 4,
    "Fracture du fémur proximal : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Énergie", "Ostéoporose"],
    "Mécanisme",
    "Chez le sujet âgé, une chute de faible énergie suffit (ostéoporose) ; chez le sujet jeune, elle impose un traumatisme violent. Rechercher la cause de la chute chez le sujet âgé.",
    SOFCOT, saisie=vrai_faux("V Jeune : traumatisme violent requis | Jeune : chute de sa hauteur suffisante", "V Âgé : chute de faible énergie suffisante | Âgé : traumatisme violent requis", "V Cause de la chute à rechercher | Cause de la chute sans intérêt")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("frac-a-fem1", "363-11", "complications", "Complications tardives du fémur proximal", "multiple", 3,
    "Fracture du fémur proximal opérée : complications secondaires ?",
    ["Démontage du matériel", "Institutionnalisation", "Escarres"],
    ["Âgé", "Ostéosynthèse"],
    "Complications",
    "Démontage du matériel, infection, luxation de prothèse, pseudarthrose et nécrose céphalique (cervicales), escarres, confusion, maladie thromboembolique, perte d’autonomie et institutionnalisation.",
    SOFCOT, saisie=multiple("+Démontage du matériel", "+Institutionnalisation", "+Escarres", "Syndrome du canal carpien", "Rupture du tendon d’Achille")))
C(Carte("frac-a-rad1", "363-19", "complications", "Complications de l’EIR", "match", 3,
    "Délai et complication du poignet : appariez.",
    ["Appariement"],
    ["Poignet", "Évolution"],
    "Chronologie",
    "Immédiates : lésion vasculaire ou nerveuse. Secondaires : syndrome des loges, infection sur broches, déplacement secondaire, syndrome du canal carpien. Tardives : syndrome douloureux régional complexe de type 1, cal vicieux, arthrose radiocarpienne.",
    SOFCOT, saisie=appariement(("Immédiate", "Lésion vasculaire"), ("Secondaire", "Infection sur broches"), ("Tardive", "Arthrose radiocarpienne"))))
C(Carte("frac-a-rad2", "363-13", "mecanismes", "Mécanisme du poignet", "match", 3,
    "Fracture de l’EIR et déplacement : appariez.",
    ["Appariement"],
    ["Chute", "Poignet"],
    "Traumatisme",
    "Pouteau-Colles (la plus fréquente) : compression postérieure, déplacement postérieur, chute paume en avant. Goyrand-Smith : déplacement antérieur, chute sur le dos de la main.",
    SOFCOT, saisie=appariement(("Pouteau-Colles", "Bascule dorsale"), ("Goyrand-Smith", "Bascule palmaire"), ("Chute main en extension", "Mécanisme le plus courant"))))
C(Carte("frac-a-epi1", "363-01", "sante-publique", "Fractures du fémur proximal", "truefalse", 3,
    "Fracture du fémur proximal en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Hanche", "Âgé"],
    "Épidémiologie",
    "Environ 75 000 à 80 000 par an, âge moyen vers 80-85 ans, trois quarts de femmes, perte d’autonomie fréquente ; la fracture de l’EIR est la plus fréquente des fractures de l’adulte.",
    HAS, saisie=vrai_faux("V ≈ 75 000 à 80 000 par an | ≈ 7 000 à 8 000 par an", "V Trois quarts de femmes | Trois quarts d’hommes", "V Âge moyen vers 80-85 ans | Âge moyen vers 50-55 ans")))
C(Carte("frac-a-typ1", "363-07", "maladies", "Cervicales ou trochantériennes", "match", 3,
    "Fracture du fémur proximal et caractéristique : appariez.",
    ["Appariement"],
    ["Hanche", "Vascularisation"],
    "Types",
    "Fractures cervicales : menacent la vascularisation de la tête (nécrose, pseudarthrose), peu hémorragiques. Fractures pertrochantériennes : os spongieux bien vascularisé, consolident bien, plus hémorragiques.",
    SOFCOT, saisie=appariement(("Cervicale", "Nécrose de la tête"), ("Pertrochantérienne", "Os spongieux bien vascularisé"), ("Prothèse", "Risque de luxation"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("frac-p-eir1", "363-14", "signes", "Fracture de Pouteau-Colles", "unique", 3,
    "Chute sur la paume, poignet en dos de fourchette : fracture ?",
    ["Pouteau-Colles"],
    ["Poignet", "Chute"],
    "Diagnostic",
    "Impotence du poignet après une chute sur la paume, déformation en dos de fourchette (bascule postérieure, translation radiale) : fracture de Pouteau-Colles ; rechercher l’ouverture cutanée et les lésions associées (nerf médian : sensibilité de la pulpe de l’index).",
    SOFCOT, saisie=unique("+Pouteau-Colles", "Goyrand-Smith", "Fracture du scaphoïde", "Fracture de Monteggia")))
C(Carte("frac-p-eir2", "363-14", "signes", "Examen d’une fracture du poignet", "multiple", 3,
    "Fracture de l’extrémité inférieure du radius : examen à consigner ?",
    ["Ouverture cutanée", "Sensibilité de la pulpe de l’index", "Pouls radial"],
    ["Poignet", "Complications"],
    "Examen",
    "Rechercher l’ouverture cutanée, une atteinte du nerf médian (sensibilité de la pulpe de l’index), vasculaire, et les lésions associées (styloïde ulnaire, scaphoïde) ; chercher une ostéoporose chez le sujet âgé.",
    SOFCOT, saisie=multiple("+Ouverture cutanée", "+Sensibilité de la pulpe de l’index", "+Pouls radial", "Réflexe achilléen", "Force du quadriceps")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("frac-q2-rad1", "363-17", "complications", "Fracture du poignet : gravité", "multiple", 3,
    "Fracture de l’extrémité inférieure du radius : à rechercher avant tout geste ?",
    ["Compression du nerf médian", "Ouverture cutanée", "Fracture du scaphoïde", "Luxation du carpe"],
    ["Poignet", "Complication"],
    "Gravité",
    "Rechercher avant tout geste : ouverture cutanée, atteinte du nerf médian (sensibilité et motricité en aval ; compression aiguë : décompression urgente), atteinte vasculaire, lésions associées (fracture du scaphoïde, luxation du carpe, styloïde ulnaire). Radiographies de face et de profil : déplacement postérieur dans Pouteau-Colles, antérieur dans Goyrand-Smith.",
    SOFCOT, saisie=multiple("+Compression du nerf médian", "+Ouverture cutanée", "+Fracture du scaphoïde", "+Luxation du carpe", "Rupture du tendon d’Achille", "Atteinte du nerf sciatique")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("frac-r2-fes1", "363-04", "imagerie", "FESF : imagerie", "truefalse", 2,
    "Imagerie d’une fracture de l’extrémité supérieure du fémur : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Hanche", "Chute"],
    "Radiographie",
    "Radiographies du bassin de face et de la hanche de face et de profil pour confirmer la fracture, préciser son siège (col, massif trochantérien, sous-trochantérien) et son déplacement (classification de Garden pour le col). Scanner ou IRM si radiographie normale et douleur persistante.",
    SOFCOT, saisie=vrai_faux("V Bassin de face et hanche profil | Scanner en première intention", "V Garden pour le col | Garden pour le massif trochantérien", "V Radio normale et douleur : IRM | Radio normale : reprise de la marche")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("frac-u2-pc1", "363-16", "imagerie", "Fracture de Pouteau-Colles", "match", 2,
    "Associer chaque fracture du radius distal à son déplacement.",
    ["Appariement"],
    ["Poignet", "Chute"],
    "Déplacement",
    "Pouteau-Colles : fracture extra-articulaire du radius distal qui déplace l’épiphyse radiale en arrière (perte de l’antéversion de la glène radiale, bascule postérieure de profil) avec translation latérale sur la face ; elle survient par chute sur le dos de la main, souvent chez une femme âgée ostéoporotique. Goyrand-Smith : déplacement antérieur. Barton : fracture marginale articulaire (antérieure ou postérieure).",
    SOFCOT, saisie=appariement(("Pouteau-Colles", "Bascule postérieure"), ("Goyrand-Smith", "Bascule antérieure"), ("Barton", "Fragment marginal articulaire"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("frac-x2-gar1", "363-06", "imagerie", "Classification de Garden", "match", 3,
    "Associer chaque stade de Garden au traitement habituel.",
    ["Appariement"],
    ["Hanche", "Col fémoral"],
    "Stades",
    "Garden : I engrenée en coxa valga, II non déplacée, III déplacée avec travées non alignées, IV déplacement complet. Le risque d’ostéonécrose croît avec le stade : Garden I et II sont ostéosynthésées ; III et IV du sujet âgé relèvent d’une arthroplastie.",
    SOFCOT, saisie=appariement(("Garden I", "Ostéosynthèse"), ("Garden IV du sujet âgé", "Arthroplastie"), ("Garden III du jeune", "Ostéosynthèse en urgence"))))

# --- couverture 2026-12 (vague 32) ---
C(Carte("frac-z2-rad1", "363-15", "imagerie", "Radiographie du poignet", "multiple", 2,
    "Fracture du radius distal : ce qu’analysent les radiographies ?",
    ["Déplacement postérieur", "Styloïde ulnaire", "Trait articulaire"],
    ["Poignet", "Chute"],
    "Radiographie",
    "Fracture de l’extrémité inférieure du radius : radiographies de face et de profil pour confirmer la fracture, préciser le trait (articulaire ou non), le déplacement (bascule postérieure dans Pouteau-Colles, antérieure dans Goyrand-Smith) et la fracture associée de la styloïde ulnaire ; scanner si fracture articulaire complexe.",
    SOFCOT, saisie=multiple("+Déplacement postérieur", "+Styloïde ulnaire", "+Trait articulaire", "Densité minérale osseuse", "Taille de la rate")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("frac-b3-dep1", "363-17", "signes", "Fracture du radius distal : déplacement", "match", 2,
    "Fracture du radius distal et déplacement : appariez.",
    ["Appariement"],
    ["Poignet", "Fracture"],
    "Éponymes",
    "Fracture de l’extrémité inférieure du radius : déplacement postérieur dans Pouteau-Colles, antérieur dans Goyrand-Smith ; fracture de la styloïde ulnaire associée ; rechercher avant tout geste ouverture cutanée, troubles vasculaires, compression du nerf médian (sensibilité et motricité en aval ; canal carpien aigu : décompression urgente).",
    SOFCOT, saisie=appariement(("Pouteau-Colles", "Déplacement postérieur"), ("Goyrand-Smith", "Déplacement antérieur"), ("Canal carpien aigu", "Décompression urgente"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("frac-e3-cpl1", "363-11", "complications", "Fracture du fémur proximal : complications générales", "multiple", 2,
    "Fracture du fémur proximal du sujet âgé : complications générales ?",
    ["Confusion", "Escarres", "Perte d’autonomie"],
    ["Hanche", "Sujet âgé"],
    "Complications",
    "Complications des fractures du fémur proximal : générales (décubitus : escarres, thrombose, pneumopathie, confusion, dénutrition, perte d’autonomie ; mortalité ≈ 20-25 % à 1 an) ; locales : col (ostéonécrose, pseudarthrose), communes (démontage, infection, cal vicieux, luxation de prothèse).",
    SOFCOT, saisie=multiple("+Confusion", "+Escarres", "+Perte d’autonomie", "Pseudarthrose constante", "Hyperthyroïdie")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("frac-f3-fem1", "363-12", "complications", "Fracture du col fémoral : terrain", "multiple", 2,
    "Fracture de l’extrémité supérieure du fémur du sujet âgé : rechercher ?",
    ["Cause de la chute", "Rhabdomyolyse si station au sol", "Ostéoporose"],
    ["Hanche", "Sujet âgé"],
    "Recherche",
    "Fracture de l’extrémité supérieure du fémur du sujet âgé : rechercher la cause de la chute (malaise, syncope, iatrogénie, hypoglycémie), une rhabdomyolyse (station au sol prolongée), une déshydratation, une ostéoporose (densitométrie, traitement) ; prévention des complications de décubitus et de la confusion.",
    GRIO, saisie=multiple("+Cause de la chute", "+Rhabdomyolyse si station au sol", "+Ostéoporose", "Hyperthyroïdie méconnue fréquente", "Myopie")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("frac-g3-rad1", "363-15", "imagerie", "Fracture du radius distal : scaphoïde", "unique", 3,
    "Chute sur la paume, radiographies normales, douleur de la tabatière : diagnostic à éliminer ?",
    ["Fracture du scaphoïde"],
    ["Poignet", "Os"],
    "Diagnostic",
    "Traumatisme du poignet : radiographies du poignet de face et de profil (fracture du radius distal : déplacement, comminution, atteinte articulaire ; scanner si fracture articulaire complexe) ; douleur de la tabatière anatomique avec radiographies normales : suspecter une fracture du scaphoïde (incidences spécifiques, scanner ou IRM ; risque de pseudarthrose et nécrose).",
    SOFCOT, saisie=unique("+Fracture du scaphoïde", "Entorse bénigne du poignet", "Ténosynovite de De Quervain", "Kyste synovial dorsal")))
C(Carte("frac-g3-fem2", "363-08", "complications", "Fracture du col : décubitus", "multiple", 2,
    "Fracture du fémur proximal du sujet âgé : complications du décubitus ?",
    ["Escarres", "Thrombose veineuse", "Pneumopathie"],
    ["Hanche", "Sujet âgé"],
    "Décubitus",
    "Fracture de l’extrémité supérieure du fémur du sujet âgé : chirurgie dans les 24-48 h, verticalisation et appui précoces pour limiter les complications de décubitus : escarres, thrombose veineuse et embolie pulmonaire, pneumopathie, rétention urinaire, confusion, dénutrition, perte d’autonomie ; mortalité à 1 an ≈ 20-25 %.",
    HAS, saisie=multiple("+Escarres", "+Thrombose veineuse", "+Pneumopathie", "Hyperthyroïdie", "Glaucome")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("frac-l3-ass1", "363-12", "prises-en-charge", "Fracture du col : prise en charge associée", "multiple", 2,
    "Fracture de l’extrémité supérieure du fémur du sujet âgé : mesures associées ?",
    ["Prise en charge orthogériatrique", "Acide zolédronique après correction de la vitamine D", "Prévention des chutes"],
    ["Hanche", "Âgé"],
    "Associées",
    "Fracture du fémur proximal du sujet âgé : prise en charge orthogériatrique ; chirurgie précoce et lever rapide, prévention des complications de décubitus (thromboprophylaxie, escarres, confusion, dénutrition, rétention) ; traitement de l’ostéoporose : bisphosphonate comme l’acide zolédronique après correction de la vitamine D ; prévention des chutes ; retour à domicile organisé.",
    HAS, saisie=multiple("+Prise en charge orthogériatrique", "+Acide zolédronique après correction de la vitamine D", "+Prévention des chutes", "Alitement strict de plusieurs semaines", "Benzodiazépine au coucher")))
C(Carte("frac-l3-eir1", "363-14", "signes", "Fracture de l’extrémité inférieure du radius", "match", 2,
    "Associer chaque fracture du poignet à son trait",
    ["Appariement"],
    ["Poignet", "Chute"],
    "Clinique",
    "Fracture de l’extrémité inférieure du radius : impotence du poignet après une chute sur la paume ; Pouteau-Colles : déplacement postérieur, poignet en extension lors de la chute, déformation en dos de fourchette, styloïde radiale remontée au niveau de l’ulnaire (signe de Laugier) ; Goyrand-Smith : déplacement antérieur (chute sur le dos de la main) ; rechercher les lésions associées (nerf médian, scaphoïde) et chercher une ostéoporose chez le sujet âgé.",
    SOFCOT, saisie=appariement(("Pouteau-Colles", "Déplacement postérieur"), ("Goyrand-Smith", "Déplacement antérieur"), ("Signe de Laugier", "Styloïdes au même niveau"), ("Sujet âgé", "Ostéoporose à rechercher"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("frac-m3-img1", "363-15", "imagerie", "Fracture du poignet : imagerie", "truefalse", 2,
    "Imagerie d’une fracture du poignet : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poignet", "Radio"],
    "Imagerie",
    "Fracture de l’extrémité inférieure du radius : radiographies de face et de profil : bascule postérieure dans Pouteau-Colles, antérieure dans Goyrand-Smith, ascension radiale, fracture associée de la styloïde ulnaire ; scanner en cas de fracture articulaire complexe pour planifier la chirurgie ; douleur de la tabatière anatomique avec radiographies normales : fracture du scaphoïde à rechercher (incidences spécifiques, scanner ou IRM).",
    SOFCOT, saisie=vrai_faux("V Pouteau-Colles : bascule postérieure | Pouteau-Colles : bascule antérieure", "V Scanner si fracture articulaire complexe | Scanner pour chaque fracture du radius", "F Tabatière douloureuse et radios normales : examen clos | Tabatière douloureuse et radios normales : rechercher le scaphoïde")))
C(Carte("frac-m3-urg1", "363-08", "prises-en-charge", "Fracture du fémur proximal : urgence", "truefalse", 2,
    "Fracture de hanche du sujet âgé, délai et analgésie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Hanche", "Âgé"],
    "Urgence",
    "Le but est d’opérer vite (idéalement dans les 24-48 h) et permettre un lever et un appui précoces pour limiter les complications de décubitus ; analgésie (bloc iliofascial, morphine titrée), gestion des anticoagulants pour ne pas retarder la chirurgie ; mortalité à 1 an ≈ 20-25 %.",
    HAS, saisie=vrai_faux("V Chirurgie dans les 24-48 h | Chirurgie à 1 semaine", "V Bloc iliofascial | Bloc interscalénique", "F Mortalité à 1 an ≈ 2 % | Mortalité à 1 an ≈ 20-25 %")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("frac-o3-ger1", "363-12", "prises-en-charge", "Fracture du col du fémur : pathologies associées", "multiple", 2,
    "Fracture du fémur proximal du sujet âgé : problèmes associés à rechercher ?",
    ["Cause de la chute", "Confusion postopératoire", "Dénutrition", "Ostéoporose à traiter"],
    ["Hanche", "Sujet âgé"],
    "Orthogériatrie",
    "Prise en charge orthogériatrique : rechercher la cause de la chute (trouble du rythme, hypotension orthostatique, médicaments), les conséquences d’une station au sol prolongée (rhabdomyolyse), la confusion, la dénutrition, l’ostéoporose à traiter ; prévention des complications de décubitus (escarres, thrombose, rétention, fausse route) ; chirurgie dans les 48 h ; retour à domicile organisé.",
    SOFCOT, saisie=multiple("+Cause de la chute", "+Confusion postopératoire", "+Dénutrition", "+Ostéoporose à traiter", "Hyperthyroïdie à doser d’emblée", "Myopie à corriger avant chirurgie")))
C(Carte("frac-o3-eir1", "363-14", "signes", "Fracture du poignet : clinique", "multiple", 2,
    "Fracture de Pouteau-Colles : signes cliniques ?",
    ["Déformation en dos de fourchette", "Horizontalisation de la ligne bistyloïdienne", "Chute sur la paume", "Examen du nerf médian"],
    ["Poignet", "Traumatisme"],
    "Clinique",
    "Fracture de l’extrémité inférieure du radius (Pouteau-Colles) : chute sur la paume, poignet en extension lors de la chute, impotence du poignet, déformation en dos de fourchette (déplacement postérieur), en baïonnette (translation latérale), styloïde radiale remontée au niveau de l’ulnaire et horizontalisation de la ligne bistyloïdienne ; rechercher un trouble vasculaire ou nerveux (nerf médian).",
    SOFCOT, saisie=multiple("+Déformation en dos de fourchette", "+Horizontalisation de la ligne bistyloïdienne", "+Chute sur la paume", "+Examen du nerf médian", "Déformation en ventre de fourchette", "Chute sur le dos de la main poignet fléchi")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("frac-q3-dec1", "363-12", "complications", "Fracture du fémur : complications de décubitus", "multiple", 2,
    "Fracture du fémur proximal du sujet âgé : complications de décubitus à prévenir ?",
    ["Escarres", "Thrombose veineuse profonde", "Pneumopathie d’inhalation", "Fécalome"],
    ["Hanche", "Alitement"],
    "Décubitus",
    "Fracture de l’extrémité supérieure du fémur du sujet âgé : rechercher la cause de la chute (trouble du rythme, malaise) et les conséquences d’une station au sol prolongée ; prévention des complications de décubitus (escarres, thrombose veineuse, pneumopathie, fécalome, rétention urinaire, confusion) par mobilisation précoce ; prise en charge orthogériatrique, retour à domicile organisé.",
    HAS, saisie=multiple("+Escarres", "+Thrombose veineuse profonde", "+Pneumopathie d’inhalation", "+Fécalome", "Uvéite", "Glaucome aigu")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("frac-r3-ass1", "363-12", "complications", "Fracture de hanche : pathologies associées", "truefalse", 2,
    "Fracture de hanche du sujet âgé : dénutrition, confusion et anémie, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Hanche", "Gériatrie"],
    "Comorbidités",
    "Fracture de l’extrémité supérieure du fémur du sujet âgé : pathologies associées fréquentes à rechercher et traiter : dénutrition, confusion (syndrome confusionnel postopératoire), anémie périopératoire, ostéoporose, cause de la chute ; prévention des complications de décubitus ; prise en charge orthogériatrique et retour à domicile organisé.",
    SOFCOT, saisie=vrai_faux("V Dénutrition fréquente, à dépister | Dénutrition rare sur ce terrain", "V Confusion postopératoire fréquente | Confusion postopératoire exceptionnelle", "V Anémie périopératoire à surveiller | Anémie périopératoire sans conséquence")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-363-01", "363-03", "signes", "Fracture de hanche", "unique", 4,
    "Fracture du massif trochantérien : quel signe cutané retardé ?",
    ["Ecchymose de hanche"],
    ["Extra-articulaire", "Saignement"],
    "Sémiologie",
    "Fracture extracapsulaire : hématome plus important que le col.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Ecchymose de hanche", "Purpura des pieds", "Cyanose de l’orteil", "Phlyctènes du bras")))
C(Carte("v70-363-02", "363-03", "signes", "Fracture de hanche", "unique", 5,
    "Fractures du fémur proximal : laquelle donne la plus grande rotation externe ?",
    ["Trochantérienne"],
    ["Pied à plat sur le lit", "Capsule"],
    "Sémiologie",
    "La capsule limite la rotation dans la fracture du col.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Trochantérienne", "Cervicale vraie", "Du cotyle", "De la diaphyse")))
C(Carte("v70-363-03", "363-04", "imagerie", "Fracture de hanche", "unique", 4,
    "Fracture de hanche suspectée, radiographies normales : quel examen ?",
    ["IRM"],
    ["Appui impossible", "Scanner à défaut"],
    "Exploration",
    "IRM (ou scanner si IRM impossible) : fracture occulte.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+IRM", "Échographie", "Doppler", "Arthroscopie")))
C(Carte("v70-363-04", "363-05", "scores", "Fracture de hanche", "unique", 5,
    "Classification de Garden : que décrit le stade I ?",
    ["Fracture engrenée en valgus"],
    ["Stable", "Vissage"],
    "Évaluation",
    "I coxa valga engrenée, II non déplacée, III coxa vara, IV perte de contact.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Fracture engrenée en valgus", "Déplacement complet", "Fracture ouverte à trait vertical", "Trait sous-trochantérien")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-363-05", "363-05", "imagerie", "Fracture du col fémoral", "unique", 7,
    "Fracture du col fémoral : quelle ligne se rompt sur la face ?",
    ["Ligne cervico-obturatrice"],
    ["Bord inférieur du col", "Arc régulier"],
    "Imagerie",
    "Sa rupture trahit les fractures peu visibles.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Ligne cervico-obturatrice", "Ligne de Klein", "Ligne bi-ischiatique", "Ligne de Blumensaat")))
C(Carte("v70-363-06", "363-09", "prises-en-charge", "Fracture de l’extrémité supérieure du fémur", "unique", 6,
    "Après prothèse pour fracture de hanche : quand mettre debout ?",
    ["Dès le lendemain"],
    ["Appui complet", "Éviter le décubitus"],
    "Prise en charge",
    "Le lever précoce réduit les complications.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Dès le lendemain", "À 3 semaines", "À 6 semaines", "Après cicatrisation")))
C(Carte("v70-363-07", "363-09", "medicaments", "Fracture de l’extrémité supérieure du fémur", "unique", 7,
    "Fracture de hanche sur fragilité osseuse : quel antiostéoporotique est souvent préféré ?",
    ["Acide zolédronique"],
    ["Perfusion annuelle", "Vitamine D d’abord"],
    "Traitement",
    "Il réduit récidive et mortalité après fracture de hanche.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Acide zolédronique", "Raloxifène", "Tériparatide seul", "Traitement hormonal")))
C(Carte("v70-363-08", "363-18", "mecanismes", "Fracture du radius distal", "unique", 7,
    "Chute sur le dos de la main, poignet fléchi : quelle fracture ?",
    ["Goyrand-Smith"],
    ["Bascule antérieure", "Déplacement palmaire"],
    "Mécanisme",
    "Pouteau-Colles survient sur la paume.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Goyrand-Smith", "Pouteau-Colles", "Monteggia", "Bennett")))
C(Carte("v70-363-09", "363-18", "imagerie", "Fracture du radius distal", "unique", 5,
    "Plissement de la corticale du radius chez un enfant : quelle fracture ?",
    ["En motte de beurre"],
    ["Tassement métaphysaire", "Stable"],
    "Imagerie",
    "Trois semaines d’immobilisation suffisent.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+En motte de beurre", "En bois vert", "En dos de fourchette", "En coin")))
C(Carte("v70-363-10", "363-20", "seuils", "Fracture du radius distal", "unique", 5,
    "Fracture du radius distal non déplacée de l’adulte : durée du plâtre ?",
    ["6 semaines"],
    ["Doigts libres", "Radiographies de contrôle"],
    "Repère",
    "Bouger doigts, coude et épaule dès le début.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+6 semaines", "2 semaines", "12 semaines", "10 jours")))
C(Carte("v70-363-11", "363-20", "prises-en-charge", "Fracture du radius distal", "unique", 7,
    "Fracture articulaire du bord palmaire du radius : quelle ostéosynthèse ?",
    ["Plaque antérieure"],
    ["Fragment articulaire", "Carpe entraîné en avant"],
    "Prise en charge",
    "Une fracture articulaire instable s’opère.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Plaque antérieure", "Broches de Kapandji", "Plâtre seul", "Clou")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-363-12", "363-03", "signes", "Fracture du col du fémur", "unique", 7,
    "Fracture du col engrenée en valgus : quel piège clinique ?",
    ["Marche encore possible"],
    ["Garden I", "Déplacement secondaire"],
    "Sémiologie",
    "Mobiliser la hanche réveille la douleur inguinale.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Marche encore possible", "Choc hémorragique", "Sensibilité du scrotum", "Pied tombant")))
C(Carte("v70-363-13", "363-03", "signes", "Fracture du col du fémur", "unique", 7,
    "Fracture per-trochantérienne : quel dosage surveiller pour l’hémorragie ?",
    ["Hémoglobine"],
    ["Perte jusqu’à 1,5 L", "Anticoagulants"],
    "Sémiologie",
    "Le col intracapsulaire saigne beaucoup moins.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Hémoglobine", "Lipase", "TSH", "Créatinine seule")))
C(Carte("v70-363-14", "363-04", "imagerie", "Fracture du col du fémur", "unique", 7,
    "Fracture du col : quelle classification mesure l’angle du trait ?",
    ["Pauwels"],
    ["Verticalité", "Sujet jeune surtout"],
    "Évaluation",
    "Plus le trait est vertical, plus il est instable.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Pauwels", "Garden", "Evans", "Salter-Harris")))
C(Carte("v70-363-15", "363-17", "signes", "Fracture du poignet", "unique", 7,
    "Chute sur la main : quel os du carpe palper toujours ?",
    ["Scaphoïde"],
    ["Tabatière anatomique", "Pseudarthrose"],
    "Anatomie",
    "Radiographies normales : immobiliser et répéter ou faire un scanner.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Scaphoïde", "Pisiforme", "Trapézoïde", "Hamatum")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-363-16", "363-08", "sante-publique", "Fracture du fémur proximal", "unique", 6,
    "Fracture du col du fémur après 75 ans : quelle mortalité à un an ?",
    ["Environ 20 à 25 %"],
    ["Un sur quatre à cinq", "Perte d’autonomie"],
    "Proportion",
    "Une filière orthogériatrique la réduit.",
    ("HAS · Fracture de l’extrémité supérieure du fémur chez le patient âgé, parcours, 2017-2023", "https://www.has-sante.fr"), saisie=unique("+Environ 20 à 25 %", "Environ 1 %", "Environ 5 %", "Environ 80 %")))
C(Carte("v70-363-17", "363-17", "signes", "Fracture du poignet", "unique", 8,
    "Poignet écrasé à moto, doigts engourdis : quelle luxation craindre ?",
    ["Périlunaire"],
    ["Souvent manquée", "Profil strict"],
    "Sémiologie",
    "Réduction en urgence : nerf médian comprimé.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Périlunaire", "Métacarpienne", "Radio-ulnaire proximale", "Phalangienne")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-363-18", "363-04", "imagerie", "Fracture du col du fémur", "unique", 7,
    "Fracture du col : que désigne Garden I ?",
    ["Coxa valga engrenée"],
    ["Travées verticalisées", "Stable, parfois marche encore"],
    "Imagerie",
    "Garden III et IV : fort risque de nécrose.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Coxa valga engrenée", "Coxa vara, travées rompues", "Sans déplacement, travées alignées", "Perte totale de contact")))
C(Carte("v70-363-19", "363-15", "imagerie", "Fracture du poignet", "unique", 6,
    "Fracture du radius distal : quel index mesure-t-on entre les deux styloïdes ?",
    ["Index radio-ulnaire"],
    ["Radius normalement plus bas", "Impaction"],
    "Imagerie",
    "Son inversion signe un raccourcissement du radius.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Index radio-ulnaire", "Index cardiothoracique", "Index de Pearl", "Index de pression systolique")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-363-20", "363-06", "complications", "Fracture du col", "unique", 7,
    "Garden IV : quel risque pour la tête fémorale ?",
    ["Ostéonécrose"],
    ["Vaisseaux circonflexes rompus", "Prothèse du sujet âgé"],
    "Complication",
    "Pseudarthrose aussi.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Ostéonécrose", "Hypertrophie", "Tumeur", "Ossification")))
C(Carte("v70-363-21", "363-11", "complications", "Fracture du fémur proximal", "unique", 7,
    "Fracture cervicale vraie : quelle complication vasculaire tardive ?",
    ["Nécrose de la tête fémorale"],
    ["Garden III et IV", "Artère circonflexe"],
    "Repère",
    "Pseudarthrose aussi.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Nécrose de la tête fémorale", "Cal vicieux", "Ostéosarcome", "Hallux")))
C(Carte("v70-363-22", "363-19", "complications", "Fracture du poignet", "unique", 7,
    "Fracture du radius distal : quel syndrome douloureux dans les mois suivants ?",
    ["SDRC"],
    ["Main raide, chaude puis froide", "Critères de Budapest"],
    "Complication",
    "Vitamine C débattue.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+SDRC", "Fibromyalgie", "Arthrose digitale", "Canal de Guyon")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-363-23", "363-07", "medicaments", "Fracture du fémur proximal", "unique", 7,
    "Garden IV à 82 ans, active : quel traitement ?",
    ["Prothèse de hanche"],
    ["Tête dévascularisée", "Appui immédiat"],
    "Repère",
    "Jeune : ostéosynthèse urgente.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Prothèse de hanche", "Vissage", "Traction six semaines", "Plâtre pelvipédieux")))
C(Carte("v71-363-01", "363-14", "signes", "Main botte", "unique", 4,
    "Poignet cassé en compression-extension : vers où part le fragment du radius ?",
    ["Déplacement postérieur"],
    ["Dos de fourchette", "Pouteau-Colles"],
    "Sens",
    "La fracture de Goyrand part à l’inverse.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Déplacement postérieur", "Déplacement antérieur", "Déplacement médial", "Aucun déplacement")))
C(Carte("v71-363-02", "363-14", "signes", "Fourmis des trois premiers doigts", "unique", 3,
    "Poignet cassé : quel nerf peut être comprimé dans son canal ?",
    ["Nerf médian"],
    ["Pulpe de l’index", "Avant et après plâtre"],
    "Nerf",
    "On note l’examen avant toute réduction.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Nerf médian", "Nerf axillaire", "Nerf circonflexe", "Nerf sciatique")))
C(Carte("v71-363-03", "363-14", "maladies", "Dos de fourchette", "unique", 2,
    "Quelle fracture prend l’aspect en dos de fourchette ?",
    ["Pouteau-Colles"],
    ["Femme après 60 ans", "Ostéoporose à chercher"],
    "Nom",
    "Elle doit faire mesurer la densité osseuse.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Pouteau-Colles", "Goyrand-Smith", "Bennett", "Galeazzi")))
C(Carte("v71-363-04", "363-15", "maladies", "Le piège des clichés normaux", "unique", 1,
    "Tabatière sensible, pouce douloureux à la pression axiale : quelle lésion ?",
    ["Fracture du scaphoïde"],
    ["Risque de pseudarthrose", "Plâtre et nouveau cliché"],
    "Lésion",
    "Sans traitement, l’os peut se nécroser.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Fracture du scaphoïde", "Entorse du genou", "Canal carpien", "Luxation du coude")))
C(Carte("v71-363-05", "363-15", "imagerie", "Deux styloïdes à comparer", "unique", 4,
    "Radius tassé après une chute : quel index chiffre le raccourcissement ?",
    ["Index radio-ulnaire"],
    ["Cliché de face", "Normalement négatif ou nul"],
    "Mesure",
    "Il devient positif quand le radius se tasse.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Index radio-ulnaire", "Index cardiothoracique", "Index de pression systolique", "Index de Sokolow")))
C(Carte("v71-363-06", "363-17", "complications", "Trois doigts engourdis", "unique", 2,
    "Fourmillements des trois premiers doigts après une chute sur la main : quelle structure est touchée ?",
    ["Nerf médian"],
    ["Canal carpien", "Opposition du pouce"],
    "Structure",
    "On le teste avant et après la réduction.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Nerf médian", "Nerf ulnaire", "Nerf axillaire", "Nerf musculo-cutané")))
C(Carte("v71-363-07", "363-17", "signes", "Pouls et doigts d’abord", "unique", 2,
    "Déformation en dos de fourchette : que contrôler avant le plâtre ?",
    ["Trouble vasculo-nerveux"],
    ["Pouls radial, couleur, sensibilité", "Noté au dossier"],
    "Contrôle",
    "On le note par écrit avant toute réduction.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Trouble vasculo-nerveux", "Raideur de l’épaule", "Trouble de la croissance", "Allergie au plâtre")))
C(Carte("v71-363-08", "363-17", "complications", "Le tunnel se remplit", "unique", 4,
    "Décharges insomniantes trois heures après une réduction plâtrée : quelle complication ?",
    ["Canal carpien aigu"],
    ["Fendre le plâtre", "Aponévrotomie du rétinaculum"],
    "Complication",
    "On ouvre le plâtre, puis on opère si besoin.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Canal carpien aigu", "Algodystrophie précoce", "Rupture du long extenseur", "Névrome cutané")))
C(Carte("v71-363-09", "363-17", "imagerie", "Le semi-lunaire isolé", "unique", 5,
    "Profil du poignet : le semi-lunaire reste sous le radius, le reste part en arrière. Lésion ?",
    ["Périlunaire"],
    ["Un quart passe inaperçu", "Réduction urgente"],
    "Luxation",
    "Un quart sont manquées aux urgences.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Périlunaire", "Radio-ulnaire distale", "Trapézo-métacarpienne", "Scapho-trapézienne")))
C(Carte("v71-363-10", "363-09", "prises-en-charge", "Marcher pour survivre", "unique", 1,
    "Hanche opérée chez l’âgé : quand faire le premier lever ?",
    ["Dès le lendemain"],
    ["Appui complet", "Kinésithérapie"],
    "Moment",
    "Le lever précoce réduit escarres, thromboses et confusion.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Dès le lendemain", "Après la cicatrisation cutanée", "Au dixième jour", "Après la radiographie du mois")))
C(Carte("v71-363-11", "363-09", "medicaments", "Une perfusion par an", "unique", 2,
    "Quel bisphosphonate se perfuse une fois par an ?",
    ["Acide zolédronique"],
    ["Clairance > 35 mL/min", "Vitamine D avant"],
    "Médicament",
    "La vitamine D est corrigée avant la perfusion.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Acide zolédronique", "Risédronate", "Dénosumab", "Alendronate")))
C(Carte("v71-363-12", "363-08", "prises-en-charge", "Debout dès le lendemain", "unique", 1,
    "Prothèse de hanche après fracture à 82 ans : quand se lever et s’appuyer ?",
    ["Précoce, selon la douleur"],
    ["Kinésithérapeute au lit", "Lever à J1"],
    "Reprise",
    "Le lever dès J1 réduit les complications.",
    ("HAS · Fracture de l’extrémité supérieure du fémur chez le patient âgé, parcours, 2017-2023", "https://www.has-sante.fr"), saisie=unique("+Précoce, selon la douleur", "Après six semaines", "Après la cicatrisation", "Après trois mois")))
C(Carte("v71-363-13", "363-08", "sante-publique", "Une fracture qui tue", "unique", 1,
    "Un an après une fracture de hanche à 80 ans : combien de décès ?",
    ["Environ 20 à 25 %"],
    ["Autonomie perdue pour la moitié", "Orthogériatrie"],
    "Mortalité",
    "Une unité d’orthogériatrie réduit cette mortalité.",
    ("HAS · Fracture de l’extrémité supérieure du fémur chez le patient âgé, parcours, 2017-2023", "https://www.has-sante.fr"), saisie=unique("+Environ 20 à 25 %", "Environ 1 à 2 %", "Environ 60 à 70 %", "Environ 90 %")))
C(Carte("v71-363-14", "363-14", "signes", "Une ligne devenue horizontale", "unique", 2,
    "Fracture de Pouteau-Colles : où palpe-t-on la styloïde du radius ?",
    ["Remontée au niveau de l’ulnaire"],
    ["Ligne bistyloïdienne", "Main botte radiale"],
    "Position",
    "La ligne bistyloïdienne devient horizontale.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Remontée au niveau de l’ulnaire", "Abaissée sous l’ulnaire", "En place, un centimètre plus bas", "Absente à la palpation")))
C(Carte("v71-363-15", "363-05", "scores", "La moins grave", "unique", 2,
    "Garden I : dans quelle position la tête fémorale est-elle bloquée ?",
    ["Fracture engrenée en valgus"],
    ["Travées verticalisées", "Risque de déplacement secondaire"],
    "Description",
    "Elle peut se déplacer secondairement.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Fracture engrenée en valgus", "Fracture déplacée en varus", "Fracture sans contact", "Fracture sous-trochantérienne")))
C(Carte("v71-363-16", "363-05", "signes", "Le pied regarde dehors", "unique", 1,
    "Chute, hanche douloureuse, pied tourné vers le plan du lit : quelle attitude du membre ?",
    ["Raccourcissement et rotation externe"],
    ["Fracture déplacée", "Impotence totale"],
    "Attitude",
    "L’impotence est totale.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Raccourcissement et rotation externe", "Allongement et rotation interne", "Flexion et adduction", "Abduction isolée")))
C(Carte("v71-363-17", "363-05", "imagerie", "Une ligne à suivre", "unique", 2,
    "Quel arc du bassin de face s’interrompt quand le col fémoral est cassé ?",
    ["Ligne cervico-obturatrice"],
    ["Fracture peu déplacée", "Comparer les deux côtés"],
    "Repère",
    "Comparer les deux côtés aide à la voir.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Ligne cervico-obturatrice", "Ligne innominée", "Ligne ilio-ischiatique", "Ligne bimalléolaire")))
C(Carte("v71-363-18", "363-03", "signes", "Un bleu qui arrive tard", "unique", 2,
    "Fracture entre les deux trochanters : que voit-on sur la peau après quelques jours ?",
    ["Ecchymose de hanche"],
    ["Saignement hors de la capsule", "Absente dans les fractures du col"],
    "Signe",
    "Une fracture du col, intracapsulaire, n’en donne pas.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Ecchymose de hanche", "Escarre du talon", "Purpura des deux jambes", "Livedo du genou")))
C(Carte("v71-363-19", "363-03", "signes", "Elle marchait encore", "unique", 2,
    "Chute hier, aine douloureuse, col engrené en valgus : pourquoi le diagnostic est-il manqué ?",
    ["Marche encore possible"],
    ["Garden I", "Ni raccourcissement ni rotation"],
    "Piège",
    "Il n’y a ni raccourcissement ni rotation.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Marche encore possible", "Douleur absente au pli de l’aine", "Fièvre associée", "Hanche bloquée en flexion")))
C(Carte("v71-363-20", "363-03", "biologie", "Un litre dans la cuisse", "unique", 1,
    "Fracture trochantérienne, 87 ans, pâle au lendemain de la chute : que doser ?",
    ["Hémoglobine"],
    ["Saignement extracapsulaire abondant", "Groupe et RAI préopératoires"],
    "Dosage",
    "Le groupe sanguin et la RAI sont demandés d’emblée.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Hémoglobine", "CRP", "Ferritine", "Albumine")))
C(Carte("v71-363-21", "363-03", "signes", "Un pied qui regarde dehors", "unique", 1,
    "Glissade à 83 ans, jambe plus courte, pied tourné en dehors : quelle lésion ?",
    ["Fracture du col fémoral"],
    ["Radiographie de bassin de face", "Chirurgie avant 48 heures"],
    "Diagnostic",
    "On opère si possible avant 48 heures.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Fracture du col fémoral", "Luxation postérieure de hanche", "Rupture du ligament croisé", "Entorse du genou")))
C(Carte("v71-363-22", "363-03", "signes", "Le pied posé à plat sur le drap", "unique", 2,
    "Bord externe du pied à plat sur le lit après une chute : quelle fracture ?",
    ["Trochantérienne"],
    ["Extracapsulaire", "Rotation proche de 90 degrés"],
    "Siège",
    "La capsule ne retient plus le fragment distal.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Trochantérienne", "Du col engrenée", "De la tête isolée", "Du grand trochanter sans déplacement")))
C(Carte("v71-363-23", "363-02", "mecanismes", "Un tapis et un os poreux", "unique", 1,
    "Hanche cassée à 85 ans : quel est le mécanisme le plus courant ?",
    ["Chute de sa hauteur, os fragile"],
    ["Énergie faible", "Ostéoporose à traiter ensuite"],
    "Mécanisme",
    "Il faut ensuite traiter l’ostéoporose.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Chute de sa hauteur, os fragile", "Accident de voiture, os sain", "Chute d’un toit", "Torsion en sport")))
C(Carte("v71-363-24", "363-19", "complications", "Une main qui ne se calme pas", "unique", 2,
    "Pouteau-Colles réduite il y a deux mois, main chaude, raide, moite : quelle complication ?",
    ["SDRC"],
    ["Critères de Budapest", "Rééducation douce"],
    "Complication",
    "Les critères de Budapest l’affirment.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+SDRC", "Infection du plâtre", "Maladie de Dupuytren", "Tendinite de De Quervain")))
C(Carte("v71-363-25", "363-18", "maladies", "Le poignet à l’envers", "unique", 2,
    "Fragment du radius déplacé vers la paume après une chute : quelle fracture ?",
    ["Goyrand-Smith"],
    ["Ventre de fourchette", "Instable, souvent opérée"],
    "Éponyme",
    "Elle est instable et souvent opérée.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Goyrand-Smith", "Pouteau-Colles", "Bennett", "Galeazzi")))
C(Carte("v71-363-26", "363-04", "scores", "L’angle avec l’horizontale", "unique", 7,
    "Risque de cisaillement d’un col fémoral cassé : quelle classification l’estime ?",
    ["Pauwels"],
    ["Trait vertical", "Sujet jeune"],
    "Classification",
    "Un angle au-delà de 50° est instable.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Pauwels", "Garden", "Vancouver", "Neer")))
C(Carte("v71-363-27", "363-04", "scores", "Le stade le plus rassurant", "unique", 7,
    "Travées redressées, trait cervical impacté : que décrit ce stade I ?",
    ["Coxa valga engrenée"],
    ["Vissage en place", "Marche parfois possible"],
    "Description",
    "Le risque de nécrose y est faible.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Coxa valga engrenée", "Coxa vara engrenée", "Fracture sans déplacement", "Rotation complète de la tête")))
C(Carte("v71-363-28", "363-04", "imagerie", "Deux vues de l’épaule", "unique", 6,
    "Humérus proximal fracturé : quels clichés de départ ?",
    ["Face et profil de Lamy"],
    ["Scanner si articulaire", "Neer"],
    "Clichés",
    "Le profil axillaire est souvent trop douloureux.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Face et profil de Lamy", "Rétroalvéolaire et panoramique", "Trois quarts et assis", "Face et profil du coude")))
C(Carte("v71-363-29", "363-16", "signes", "Le dos de la fourchette", "unique", 6,
    "Dos de fourchette du poignet : vers où part l’épiphyse ?",
    ["Postérieur"],
    ["Chute en extension", "Bascule sagittale"],
    "Déplacement",
    "S’y ajoutent une impaction et une bascule radiale.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Postérieur", "Antérieur", "Médial", "Distal pur")))
C(Carte("v71-363-30", "363-20", "medicaments", "Un poignet qui glisse en avant", "unique", 7,
    "Barton palmaire : quel montage empêche le carpe de glisser ?",
    ["Plaque antérieure"],
    ["Vis épiphysaires", "Voie de Henry"],
    "Montage",
    "Le plâtre seul laisserait la luxation se reproduire.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Plaque antérieure", "Broches de Kapandji", "Clou centromédullaire", "Attelle dorsale")))
C(Carte("v71-363-31", "363-06", "complications", "Une tête sans artère", "unique", 7,
    "Col fémoral très déplacé chez un sujet de 45 ans : quel risque à distance ?",
    ["Ostéonécrose"],
    ["Artères circonflexes", "IRM si douleur"],
    "Risque",
    "D’où une réduction en urgence chez le sujet jeune.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Ostéonécrose", "Algodystrophie du pied", "Ostéosarcome", "Pseudarthrose du tibia")))
C(Carte("v71-363-32", "363-08", "prises-en-charge", "Debout dès le lendemain", "unique", 5,
    "Fracture du fémur proximal opérée du sujet âgé : quand autoriser l’appui ?",
    ["De façon précoce"],
    ["Lever à J1", "Kinésithérapie"],
    "Moment",
    "Un délai opératoire long augmente la mortalité.",
    ("HAS · Fracture de l’extrémité supérieure du fémur chez le patient âgé, parcours, 2017-2023", "https://www.has-sante.fr"), saisie=unique("+De façon précoce", "Après 6 semaines", "Après 3 mois", "Après ablation des agrafes")))
C(Carte("v71-363-33", "363-12", "complications", "Un talon rouge", "unique", 3,
    "Fracture de hanche du sujet âgé : quelle complication cutanée du lit prévenir ?",
    ["Une escarre"],
    ["Sacrum et talons", "Matelas adapté"],
    "Complication",
    "Phlébite, fécalome et pneumopathie menacent aussi.",
    ("GRIO, SFR · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, 2018", "https://www.grio.org"), saisie=unique("+Une escarre", "Un zona", "Un psoriasis", "Un érysipèle")))
C(Carte("v71-363-34", "363-12", "complications", "Un plateau intact", "unique", 3,
    "Fracture de hanche du sujet âgé : quel état nutritionnel dépister d’emblée ?",
    ["Une dénutrition"],
    ["Perte de poids, albumine", "Compléments oraux"],
    "État",
    "Une anémie périopératoire se surveille aussi.",
    ("GRIO, SFR · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, 2018", "https://www.grio.org"), saisie=unique("+Une dénutrition", "Une hypervitaminose", "Une obésité morbide", "Une surcharge en fer")))
C(Carte("v71-363-35", "363-12", "signes", "Il a changé dans la nuit", "unique", 3,
    "Fracture de hanche du sujet âgé : quel trouble neuropsychique fréquent après l’opération ?",
    ["Une confusion"],
    ["Douleur, globe, médicaments", "Installation brutale"],
    "Trouble",
    "On en cherche la cause avant tout sédatif.",
    ("GRIO, SFR · Actualisation des recommandations du traitement de l’ostéoporose post-ménopausique, 2018", "https://www.grio.org"), saisie=unique("+Une confusion", "Une manie", "Une aphasie", "Un syndrome de Korsakoff")))
C(Carte("v71-363-36", "363-16", "mecanismes", "La main en avant", "unique", 5,
    "Fracture du radius distal à déplacement dorsal : quelle chute la provoque ?",
    ["Une chute sur la paume"],
    ["Poignet en extension", "Dos de fourchette"],
    "Mécanisme",
    "Goyrand se voit après une chute poignet fléchi.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Une chute sur la paume", "Une chute sur le dos de la main", "Une chute sur le coude", "Une chute sur l’épaule")))
C(Carte("v71-363-37", "363-08", "prises-en-charge", "Chaque heure compte", "unique", 5,
    "Fracture du fémur proximal du sujet âgé : que gagne-t-on à opérer sous 48 heures ?",
    ["Une mortalité plus basse"],
    ["Séjour raccourci", "Lever précoce"],
    "Bénéfice",
    "Le retard allonge aussi le séjour.",
    ("HAS · Fracture de l’extrémité supérieure du fémur chez le patient âgé, parcours, 2017-2023", "https://www.has-sante.fr"), saisie=unique("+Une mortalité plus basse", "Une cicatrice plus fine", "Une jambe plus longue", "Une anesthésie plus légère")))
C(Carte("v71-363-38", "363-05", "imagerie", "La tête bascule", "unique", 6,
    "Garden III ou IV : comment qualifie-t-on ces fractures du col fémoral ?",
    ["Fractures déplacées"],
    ["Vaisseaux de la tête menacés", "Prothèse chez le sujet âgé"],
    "Type",
    "Les Garden I et II sont peu ou pas déplacées.",
    ("SOFCOT · Référentiel de chirurgie orthopédique et traumatologique, item 363", "https://www.sofcot.fr"), saisie=unique("+Fractures déplacées", "Fractures engrenées", "Fractures de fatigue", "Fractures en motte de beurre")))
