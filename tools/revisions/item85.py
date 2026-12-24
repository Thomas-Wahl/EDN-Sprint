"""Item 85 · Troubles de la réfraction."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

COF = ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr")

LOT = Lot(items=[85], theme={85: "ophtalmo"}, icone={85: "eye"}, etiquette={85: "Troubles de la réfraction"})
C = LOT.cartes.append

C(Carte("refr-emmetrope", "85-01", "mecanismes", "Œil emmétrope", "single", 1,
    "Définition de l’œil emmétrope ?",
    ["Image nette sur la rétine sans accommodation"],
    ["Infini", "Rétine"],
    "Foyer rétinien",
    "L’œil emmétrope est un œil dont le foyer image se situe exactement sur la rétine lorsqu’il regarde un objet à l’infini sans accommoder : la puissance optique (cornée, environ 43 dioptries, et cristallin, environ 20 dioptries) est adaptée à la longueur axiale (environ 23 mm). Toute discordance entre puissance et longueur définit une amétropie.",
    COF, saisie=unique("+Image nette sur la rétine sans accommodation", "Œil sans astigmatisme seulement", "Œil d’acuité 10/10 avec lunettes", "Œil dont l’image se forme en avant de la rétine")))
C(Carte("refr-ametropies", "85-02", "maladies", "Amétropies", "match", 1,
    "Associez chaque amétropie à sa définition optique.",
    ["Myopie → image en avant de la rétine"],
    ["Hypermétropie", "Astigmatisme"],
    "Foyer",
    "Amétropies : myopie (œil trop convergent ou trop long, image d’un objet à l’infini en avant de la rétine, vision de loin floue, vision de près conservée, correction par verre concave ou divergent, négatif), hypermétropie (œil pas assez convergent ou trop court, image en arrière de la rétine, compensée par l’accommodation chez le jeune au prix d’une fatigue visuelle, correction par verre convexe ou convergent, positif), astigmatisme (puissance différente selon les méridiens, souvent cornéen, image déformée à toute distance, correction par verre cylindrique). Facteur de risque de myopie : temps passé en vision de près, peu de temps à l’extérieur.",
    COF, saisie=appariement(("Myopie", "Image en avant de la rétine"), ("Hypermétropie", "Image en arrière de la rétine"), ("Astigmatisme", "Puissance différente selon les méridiens"))))
C(Carte("refr-presbytie", "85-03", "maladies", "Presbytie", "truefalse", 1,
    "Vrai ou faux sur la presbytie ?",
    ["Perte d’accommodation liée à l’âge"],
    ["45 ans", "Verres convexes"],
    "Accommodation",
    "Presbytie : diminution physiologique et progressive du pouvoir d’accommodation avec l’âge, par perte d’élasticité du cristallin, gênant la vision de près à partir de 40-45 ans (éloigner le texte, besoin de plus de lumière, fatigue visuelle). Elle touche tout le monde, s’ajoute à l’amétropie préexistante et se stabilise vers 60 ans. Correction : verres convexes (positifs) pour la vision de près (lunettes de lecture, verres progressifs, lentilles multifocales). Ce n’est pas une amétropie.",
    COF, saisie=vrai_faux("V Elle débute vers 40-45 ans | Elle débute vers 20 ans", "V Elle se corrige par des verres convexes | Elle se corrige par des verres concaves", "F Elle épargne les myopes | Elle touche aussi les myopes", "F C’est une amétropie axiale | C’est une perte d’accommodation")))
C(Carte("refr-acuite-age", "85-04", "seuils", "Acuité visuelle normale selon l’âge", "slider", 3,
    "Âge (en ans) où l’acuité visuelle atteint habituellement 10/10 ?",
    ["5 ans"],
    ["Développement visuel", "Enfant"],
    "Maturation",
    "L’acuité visuelle se développe après la naissance : environ 1/20 à la naissance, 1/10 à 3 mois, 3 à 4/10 à 1 an, 6 à 7/10 vers 3 ans, 10/10 vers 4 à 6 ans. Chez l’adulte, l’acuité normale est de 10/10 ou plus en vision de loin (souvent 12 à 16/10 chez le jeune) et Parinaud 2 en vision de près. Une asymétrie d’acuité chez l’enfant fait rechercher une amblyopie (dépistage avant 6 ans).",
    COF, saisie=curseur("Âge", 5, 1, 12, 1, "ans")))
C(Carte("refr-mesure", "85-05", "methodologie", "Mesure de l’acuité visuelle", "truefalse", 2,
    "Vrai ou faux sur la mesure de l’acuité visuelle ?",
    ["Monoculaire, de loin et de près, avec correction"],
    ["Monoyer", "Parinaud"],
    "Conditions",
    "L’acuité visuelle mesure le pouvoir de discrimination de l’œil (fonction maculaire). Mesure : chaque œil séparément puis les deux, sans puis avec correction optique, de loin (échelle de Monoyer à 5 m, en dixièmes) et de près (échelle de Parinaud à 33 cm), en éclairage standard. Chez l’enfant : échelles adaptées (images, E de Snellen, test de Pigassou). L’amélioration au trou sténopéique oriente vers un trouble de la réfraction. Une acuité normale n’élimine pas une atteinte du champ visuel.",
    COF, saisie=vrai_faux("V L’échelle de Monoyer mesure la vision de loin | L’échelle de Monoyer mesure la vision de près", "V Chaque œil est testé séparément | Les deux yeux sont testés ensemble seulement", "F La mesure se fait sans correction | La mesure se fait sans puis avec correction", "F L’échelle de Parinaud s’utilise à 5 mètres | L’échelle de Parinaud s’utilise à 33 cm")))
C(Carte("refr-bases", "85-06", "mecanismes", "Bases de la réfraction optique", "single", 3,
    "Unité de la puissance d’une lentille ?",
    ["Dioptrie"],
    ["Inverse de la focale", "Mètre"],
    "Unité optique",
    "La puissance d’un dioptre ou d’une lentille s’exprime en dioptries : inverse de la distance focale en mètres (une lentille de focale 0,5 m a une puissance de 2 dioptries). Lentille convergente : puissance positive ; divergente : négative. La réfraction de l’œil se mesure par réfractométrie automatique, skiascopie (chez l’enfant sous cycloplégique, pour lever l’accommodation) et réfraction subjective. Les principaux dioptres de l’œil sont la cornée (le plus puissant) et le cristallin.",
    COF, saisie=unique("+Dioptrie", "Dixième", "Décibel", "Millimètre")))

# --- variantes 2026-12 ---
C(Carte("refr-w-emm", "85-01", "mecanismes", "Œil emmétrope", "single", 6,
    "Œil emmétrope au repos : où se forme l’image d’un objet éloigné ?",
    ["Sur la rétine"],
    ["Sans accommodation", "Infini", "Foyer"],
    "Point focal",
    "Œil emmétrope : l’image d’un objet à l’infini se forme sur la rétine sans accommodation. Myopie : en avant ; hypermétropie : en arrière ; astigmatisme : focalisation différente selon les méridiens.",
    COF, saisie=unique("+Sur la rétine", "En avant de la rétine", "En arrière de la rétine", "Sur le cristallin au niveau de sa face postérieure")))
C(Carte("refr-w-pres", "85-03", "mecanismes", "Presbytie", "single", 6,
    "Presbytie : correction optique ?",
    ["Verres convergents de près"],
    ["Lecture", "Après 45 ans", "Addition"],
    "Lentille positive",
    "Presbytie : baisse physiologique de l’accommodation liée à l’âge (dès 40-45 ans), gêne en vision de près ; correction par verres convergents (addition) en vision de près, verres progressifs.",
    COF, saisie=unique("+Verres convergents de près", "Verres divergents", "Verres cylindriques", "Lentilles divergentes en vision de loin")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("refr-e-emm1", "085-01", "mecanismes", "Emmétropie : condition", "single", 4,
    "Œil emmétrope : relation entre puissance optique et longueur axiale ?",
    ["Adaptées l’une à l’autre"],
    ["Foyer", "Infini", "Repos"],
    "Relation",
    "L’œil emmétrope a un foyer image situé exactement sur la rétine pour un objet à l’infini sans accommoder : sa puissance optique est adaptée à sa longueur axiale. Myopie : œil trop long ou trop puissant.",
    COF, saisie=unique("+Adaptées l’une à l’autre", "Œil trop long", "Œil trop court", "Cornée trop plate")))
C(Carte("refr-e-ast1", "085-01", "maladies", "Astigmatisme", "single", 3,
    "Focalisation différente selon les méridiens de la cornée : amétropie ?",
    ["Astigmatisme"],
    ["Torique", "Ovale", "Cylindre"],
    "Amétropie",
    "Astigmatisme : la puissance optique varie selon les méridiens (cornée torique), d’où une image floue à toute distance ; correction par verres cylindriques.",
    COF, saisie=unique("+Astigmatisme", "Myopie", "Presbytie", "Hypermétropie")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("refr-d-pres1", "085-03", "signes", "Âge de la presbytie", "single", 4,
    "Âge habituel d’apparition de la gêne liée à la presbytie ?",
    ["40-45 ans"],
    ["Lecture", "Bras tendus"],
    "Âge",
    "Presbytie : diminution physiologique et progressive du pouvoir d’accommodation avec l’âge, par perte d’élasticité du cristallin ; gêne en vision de près à partir de 40-45 ans (éloigner le texte). Elle s’ajoute à l’amétropie préexistante ; correction par verres convergents de près ou progressifs.",
    COF, saisie=unique("+40-45 ans", "20-25 ans", "60-65 ans", "Dès l’enfance")))
C(Carte("refr-d-pres2", "085-03", "mecanismes", "Mécanisme de la presbytie", "single", 5,
    "Presbytie : mécanisme ?",
    ["Perte d’élasticité du cristallin"],
    ["Accommodation", "Âge"],
    "Lentille",
    "La presbytie résulte de la perte d’élasticité du cristallin, qui réduit l’accommodation ; elle s’ajoute à une myopie ou une hypermétropie préexistante.",
    COF, saisie=unique("+Perte d’élasticité du cristallin", "Allongement du globe oculaire", "Opacification de la cornée", "Atrophie du nerf optique")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("refr-o-av1", "085-04", "seuils", "Acuité visuelle selon l’âge", "order", 4,
    "Acuité visuelle : de la plus basse à la plus haute ?",
    ["Nourrisson de 3 mois", "Enfant de 3 ans", "Jeune adulte"],
    ["Développement", "Dixièmes"],
    "Maturation",
    "L’acuité se développe après la naissance : ≈ 1/10 à 3 mois, 6 à 7/10 vers 3 ans, 10/10 vers 5-6 ans ; souvent 12 à 16/10 chez le jeune adulte, Parinaud 2 en vision de près. Une asymétrie chez l’enfant fait rechercher une amblyopie.",
    COF, saisie=ordre("Nourrisson de 3 mois", "Enfant de 3 ans", "Jeune adulte")))
C(Carte("refr-o-av2", "085-04", "seuils", "Acuité à 3 ans", "unique", 3,
    "Acuité visuelle attendue vers 3 ans ?",
    ["6 à 7/10"],
    ["Développement", "Amblyopie"],
    "Enfant",
    "≈ 1/10 à 3 mois, 6 à 7/10 vers 3 ans, 10/10 vers 5-6 ans. Une asymétrie d’acuité entre les deux yeux fait rechercher une amblyopie.",
    COF, saisie=unique("+6 à 7/10", "1/10", "3/10", "12/10")))
C(Carte("refr-o-mes1", "085-05", "signes", "Trou sténopéique", "unique", 3,
    "Acuité améliorée par le trou sténopéique : orientation ?",
    ["Trouble de la réfraction"],
    ["Mesure", "Lumière"],
    "Sténopé",
    "Le trou sténopéique supprime les rayons périphériques : une amélioration oriente vers un trouble de la réfraction ; l’absence d’amélioration fait chercher une atteinte organique (cornée, cristallin, macula, nerf optique).",
    COF, saisie=unique("+Trouble de la réfraction", "Neuropathie optique rétrobulbaire", "Maculopathie", "Amblyopie organique")))
C(Carte("refr-o-mes2", "085-05", "methodologie", "Mesure de l’acuité visuelle", "truefalse", 3,
    "Acuité visuelle : ce qu’elle explore, vrai ou faux ?",
    ["Évaluer"],
    ["Monoyer", "Macula"],
    "Modalités",
    "L’acuité explore la fonction maculaire ; mesure œil par œil, de loin (échelle de Monoyer en dixièmes, à 5 m) puis de près (Parinaud), sans puis avec correction, en éclairage standard ; tests adaptés chez l’enfant (Pigassou). Une acuité normale n’élimine pas une atteinte du champ visuel.",
    COF, saisie=vrai_faux("V Explore la fonction maculaire | Explore le champ visuel périphérique", "V Mesure œil par œil | Mesure des deux yeux ensemble", "V Normale possible malgré un déficit du champ visuel | Normale excluant un déficit du champ visuel")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("refr-l-dio1", "085-06", "mecanismes", "Dioptrie", "unique", 3,
    "Lentille de focale 0,5 m : puissance ?",
    ["2 dioptries"],
    ["Optique", "Focale"],
    "Calcul",
    "La puissance d’une lentille (dioptries) est l’inverse de la distance focale en mètres : une lentille de focale 0,5 m a une puissance de 2 dioptries. Lentille convergente : puissance positive ; divergente : négative.",
    COF, saisie=unique("+2 dioptries", "0,5 dioptrie", "5 dioptries", "20 dioptries")))
C(Carte("refr-l-dio2", "085-06", "mecanismes", "Dioptres de l’œil", "truefalse", 3,
    "Réfraction oculaire : vrai ou faux ?",
    ["Évaluer"],
    ["Optique", "Œil"],
    "Bases",
    "Les principaux dioptres de l’œil sont la cornée (≈ 43 dioptries, le plus puissant) et le cristallin (≈ 20 dioptries, variable par l’accommodation). La réfraction se mesure par réfractométrie automatique, puis subjectivement. Une lentille convergente a une puissance positive.",
    COF, saisie=vrai_faux("V Cornée = dioptre le plus puissant | Cristallin = dioptre le plus puissant", "V Convergente = puissance positive | Convergente = puissance négative", "V Réfractométrie automatique | Mesure par tonométrie")))
C(Carte("refr-l-ame1", "085-02", "maladies", "Amétropies", "match", 3,
    "Amétropie et signe : appariez.",
    ["Appariement"],
    ["Réfraction", "Lunettes"],
    "Amétropies",
    "Myopie : vision de loin floue, vision de près conservée, correction par verre concave (divergent) ; favorisée par le temps passé en vision de près. Hypermétropie : compensée par l’accommodation chez le jeune au prix d’une fatigue visuelle ; verre convexe. Astigmatisme : image déformée à toute distance ; verre cylindrique.",
    COF, saisie=appariement(("Myopie", "Flou de loin"), ("Hypermétropie", "Fatigue visuelle chez le jeune"), ("Astigmatisme", "Image déformée de près comme de loin"))))
C(Carte("refr-l-ame2", "085-02", "maladies", "Correction de la myopie", "unique", 3,
    "Myopie : verre correcteur ?",
    ["Concave (divergent)"],
    ["Réfraction", "Lunettes"],
    "Correction",
    "La myopie (œil trop convergent ou trop long) se corrige par un verre concave, divergent, de puissance négative ; l’hypermétropie par un verre convexe, convergent ; l’astigmatisme par un verre cylindrique.",
    COF, saisie=unique("+Concave (divergent)", "Convexe (convergent)", "Cylindrique", "Prismatique")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("refr-r2-ame1", "085-01", "mecanismes", "Amétropies", "match", 2,
    "Amétropie et mécanisme : appariez.",
    ["Appariement"],
    ["Réfraction", "Lentille"],
    "Optique",
    "Œil emmétrope : foyer image exactement sur la rétine lorsque l’accommodation est relâchée. Myopie : foyer en avant de la rétine (œil trop long). Hypermétropie : foyer en arrière. Astigmatisme : puissance optique variable selon les méridiens, d’où une image floue à toute distance. Presbytie : perte d’accommodation liée à l’âge.",
    COF, saisie=appariement(("Myopie", "Foyer en avant de la rétine"), ("Hypermétropie", "Foyer en arrière de la rétine"), ("Astigmatisme", "Puissance variable selon les méridiens"), ("Presbytie", "Perte d’accommodation"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("refr-u2-pre1", "085-03", "maladies", "Presbytie", "truefalse", 2,
    "Presbytie : âge de début et correction, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lecture", "Âge"],
    "Accommodation",
    "Presbytie : diminution physiologique et progressive du pouvoir d’accommodation avec l’âge, gênant la vision de près à partir de 40-45 ans (le sujet éloigne le texte). Elle s’ajoute à l’amétropie préexistante. Correction par verres convexes (positifs) en vision de près, verres progressifs ou lentilles.",
    COF, saisie=vrai_faux("V Gêne à partir de 40-45 ans | Gêne à partir de 60-65 ans", "V Correction par verres convexes | Correction par verres concaves", "V S’ajoute à une myopie existante | Disparaît en cas de myopie")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("refr-a3-ast1", "085-01", "mecanismes", "Astigmatisme : correction", "unique", 2,
    "Astigmatisme : type de verres correcteurs ?",
    ["Cylindriques"],
    ["Cornée", "Méridiens"],
    "Verres",
    "Œil emmétrope : foyer image sur la rétine accommodation relâchée (puissance ≈ 60 dioptries dont cornée ≈ 43). Astigmatisme : focalisation différente selon les méridiens, image floue à toute distance, correction par verres cylindriques. Myopie : divergents ; hypermétropie : convergents.",
    COF, saisie=unique("+Cylindriques", "Sphériques convergents", "Sphériques divergents", "Prismatiques")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("refr-e3-av1", "085-04", "seuils", "Acuité visuelle selon l’âge", "match", 2,
    "Âge et acuité visuelle attendue : appariez.",
    ["Appariement"],
    ["Vision", "Enfant"],
    "Acuité",
    "Acuité visuelle normale selon l’âge : nouveau-né ≈ 1/20, 3 mois ≈ 1/10, 1 an ≈ 2 à 3/10, 3 ans ≈ 6 à 7/10, 5 ans ≈ 10/10 ; amblyopie si différence ≥ 2/10 entre les deux yeux ou acuité inférieure à la norme de l’âge.",
    COF, saisie=appariement(("3 mois", "1/10"), ("3 ans", "6 à 7/10"), ("5 ans", "10/10"))))
C(Carte("refr-e3-amet1", "085-02", "mecanismes", "Amétropies : correction", "match", 1,
    "Amétropie et verre correcteur : appariez.",
    ["Appariement"],
    ["Vision", "Optique"],
    "Correction",
    "Amétropies : myopie (œil trop long, image en avant de la rétine : verre concave divergent), hypermétropie (œil trop court, image en arrière : verre convexe convergent), astigmatisme (courbure cornéenne irrégulière : verre cylindrique) ; presbytie : perte d’accommodation liée à l’âge (verre convexe de près).",
    COF, saisie=appariement(("Myopie", "Verre concave"), ("Hypermétropie", "Verre convexe"), ("Astigmatisme", "Verre cylindrique"), ("Presbytie", "Verre convexe de près"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("refr-f3-pres1", "085-01", "signes", "Presbytie : mécanisme", "unique", 2,
    "Presbytie : comment expliquer la gêne en vision de près ?",
    ["Perte d’accommodation du cristallin"],
    ["Vision", "Âge"],
    "Mécanisme",
    "Œil emmétrope : image nette d’un objet éloigné sur la rétine sans accommodation ; myopie (œil trop long ou trop convergent : image en avant de la rétine, verres divergents), hypermétropie (image en arrière, verres convergents), astigmatisme (verres cylindriques) ; presbytie : perte progressive du pouvoir d’accommodation par rigidification du cristallin (vers 45 ans), verres convergents de près.",
    COF, saisie=unique("+Perte d’accommodation du cristallin", "Allongement de l’œil", "Courbure cornéenne irrégulière", "Opacification progressive de la cornée centrale")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("refr-k3-amet1", "085-02", "signes", "Amétropies", "match", 2,
    "Associer chaque trouble de la réfraction à sa description",
    ["Appariement"],
    ["Vision", "Réfraction"],
    "Amétropies",
    "Myopie : image d’un objet à l’infini en avant de la rétine, vision de loin floue, vision de près conservée (facteur de risque : temps passé en vision de près) ; hypermétropie : image en arrière de la rétine, compensée par l’accommodation chez le jeune au prix d’une fatigue visuelle ; astigmatisme : courbure cornéenne irrégulière ; presbytie : perte d’accommodation liée à l’âge.",
    COF, saisie=appariement(("Myopie", "Image en avant de la rétine"), ("Hypermétropie", "Image en arrière de la rétine"), ("Astigmatisme", "Courbure cornéenne irrégulière"), ("Presbytie", "Perte d’accommodation liée à l’âge"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("refr-m3-emm1", "085-01", "mecanismes", "Œil emmétrope et amétropies", "match", 2,
    "Associer chaque état réfractif à sa définition",
    ["Appariement"],
    ["Œil", "Vision"],
    "Réfraction",
    "L’œil emmétrope : foyer image exactement sur la rétine lorsque l’accommodation est relâchée, sa puissance optique (≈ 60 dioptries dont cornée ≈ 43) est adaptée à sa longueur axiale ; myopie : foyer en avant (verres divergents) ; hypermétropie : foyer en arrière (verres convergents) ; astigmatisme : focalisation différente selon les méridiens, d’où une image floue à toute distance ; presbytie : perte progressive du pouvoir d’accommodation par rigidification du cristallin (verres convergents de près).",
    COF, saisie=appariement(("Myopie", "Foyer en avant de la rétine"), ("Hypermétropie", "Foyer en arrière de la rétine"), ("Astigmatisme", "Méridiens différents"), ("Presbytie", "Perte d’accommodation"))))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("refr-ov1-myo", "085-02", "maladies", "Flou de loin chez l’enfant", "unique", 3,
    "Enfant voyant flou de loin, vision de près normale : amétropie probable ?",
    ["Myopie"],
    ["Verres concaves", "Image en avant de la rétine"],
    "Amétropie",
    "Myopie : œil trop long (ou trop convergent), l’image d’un objet éloigné se forme en avant de la rétine ; vision de loin floue, vision de près conservée ; correction par verres concaves (divergents) ; l’hypermétropie gêne surtout la vision de près et peut donner un strabisme convergent chez l’enfant ; la presbytie concerne l’adulte après 45 ans.",
    COF, saisie=unique("+Myopie", "Hypermétropie", "Presbytie", "Anisométropie")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-085-01", "085-03", "mecanismes", "Presbytie", "unique", 6,
    "Myope qui retire ses lunettes pour lire à 50 ans : pourquoi voit-il bien ?",
    ["Sa myopie compense"],
    ["Point focal rapproché", "Presbytie masquée"],
    "Mécanisme",
    "L’hypermétrope, lui, est gêné plus tôt.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Sa myopie compense", "Son cristallin rajeunit", "Sa rétine s’épaissit", "Sa pupille se dilate")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-085-02", "085-03", "signes", "Presbytie", "unique", 7,
    "Presbytie : quelle plainte initiale ?",
    ["Bras trop courts pour lire"],
    ["Éloigne son journal", "Lumière plus forte"],
    "Sémiologie",
    "Vision de loin conservée.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Bras trop courts pour lire", "Vision double au loin", "Halos colorés", "Éblouissement nocturne")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-085-03", "085-06", "mecanismes", "Réfraction", "unique", 7,
    "Presbytie : quelle structure perd sa souplesse ?",
    ["Cristallin"],
    ["Dès 45 ans", "Bras qui s’allongent pour lire"],
    "Anatomie",
    "Verres convexes de près.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Cristallin", "Nerf optique", "Rétine", "Sclère")))
C(Carte("v70-085-04", "085-06", "mecanismes", "Réfraction", "unique", 7,
    "Œil trop long : quel trouble ?",
    ["Myopie"],
    ["Image en avant de la rétine", "Verres concaves"],
    "Mécanisme",
    "1 mm ≈ 3 dioptries.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Myopie", "Hypermétropie", "Aphakie", "Astigmatisme")))
C(Carte("v71-085-01", "085-02", "seuils", "Myopie forte", "unique", 6,
    "Myopie forte : à partir de quelle réfraction ?",
    ["− 6 dioptries"],
    ["Longueur axiale supérieure à 26 mm", "Fond d’œil régulier"],
    "Seuil",
    "Elle expose au décollement de rétine, au glaucome, à la cataracte précoce et aux complications maculaires.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+− 6 dioptries", "− 1 dioptrie", "− 3 dioptries", "− 12 dioptries")))
C(Carte("v71-085-02", "085-02", "mecanismes", "Verres de l’hypermétrope", "unique", 5,
    "Hypermétropie : quel type de verre la corrige ?",
    ["Verre convergent"],
    ["Image en arrière de la rétine", "Œil trop court"],
    "Verre",
    "Une lentille positive ramène l’image sur la rétine. Le verre divergent corrige la myopie, le cylindrique l’astigmatisme.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Verre convergent", "Verre divergent", "Verre cylindrique", "Verre prismatique")))
C(Carte("v71-085-03", "085-02", "complications", "Myopie forte", "unique", 6,
    "Myopie forte : quelle urgence rétinienne redouter ?",
    ["Décollement de rétine"],
    ["Œil trop long", "Périphérie fragile"],
    "Complication",
    "Œil long, rétine amincie : déchirure puis décollement. Glaucome et cataracte précoce sont aussi plus fréquents.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Décollement de rétine", "Rétinite pigmentaire", "Occlusion veineuse", "Rétinoblastome")))
C(Carte("v71-085-04", "085-02", "complications", "Hypermétropie et œil", "unique", 7,
    "Forte hypermétropie : quelle crise oculaire aiguë favorise-t-elle ?",
    ["Fermeture de l’angle"],
    ["Œil court", "Chambre antérieure étroite"],
    "Crise",
    "L’œil court a un angle étroit : la dilatation pupillaire peut le fermer. La myopie favorise plutôt le glaucome chronique.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Fermeture de l’angle", "Névrite optique", "Kératite herpétique", "Uvéite antérieure")))
C(Carte("v71-085-05", "085-02", "medicaments", "Chirurgie réfractive", "unique", 7,
    "Chirurgie réfractive au laser : quelle maladie de la cornée la contre-indique ?",
    ["Kératocône"],
    ["Topographie cornéenne", "Cornée fine"],
    "Maladie",
    "Le laser amincit la cornée et aggrave un kératocône. La topographie le dépiste avant l’opération.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Kératocône", "Ptérygion", "Gérontoxon", "Kératite ancienne guérie")))
C(Carte("v71-085-06", "085-03", "medicaments", "Corriger de près", "unique", 3,
    "Presbyte par ailleurs sans défaut visuel : quels verres pour lire ?",
    ["Verres convergents"],
    ["Addition", "Vision de près"],
    "Verres",
    "Les verres progressifs associent vision de loin et de près.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Verres convergents", "Verres divergents", "Verres teintés", "Prismes")))
C(Carte("v71-085-07", "085-03", "mecanismes", "Cristallin durci", "unique", 4,
    "Presbytie : quelle structure de l’œil ne se bombe plus ?",
    ["Cristallin"],
    ["Perte d’élasticité", "Accommodation"],
    "Structure",
    "Le muscle ciliaire se contracte, mais la lentille durcie ne change plus de forme.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Cristallin", "Cornée", "Rétine", "Iris")))
C(Carte("v71-085-08", "085-03", "seuils", "Âge d’apparition", "unique", 2,
    "À quel âge les premières lunettes de lecture deviennent-elles nécessaires ?",
    ["40 à 45 ans"],
    ["Tout le monde", "Vision de près"],
    "Âge",
    "Tout le monde est concerné. L’hypermétrope est gêné plus tôt, le myope plus tard.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+40 à 45 ans", "15 à 20 ans", "25 à 30 ans", "65 à 70 ans")))
C(Carte("v71-085-09", "085-03", "mecanismes", "Avantage du myope", "unique", 5,
    "Myope de − 3 dioptries à 55 ans : pourquoi lit-il sans lunettes ?",
    ["Sa myopie compense"],
    ["Point de vision nette à 33 cm", "Lunettes ôtées"],
    "Raison",
    "Sans correction, son œil est réglé pour 33 cm, distance de lecture.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Sa myopie compense", "Son cristallin rajeunit", "Sa rétine est plus fine", "Sa pupille est large")))
C(Carte("v71-085-10", "085-03", "signes", "Gêne initiale", "unique", 2,
    "Journal qu’on éloigne, lumière qu’on augmente : quel trouble visuel débute ?",
    ["Presbytie"],
    ["Après 40 ans", "Vision de loin conservée"],
    "Trouble",
    "La gêne est plus forte le soir et pour les petits caractères.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Presbytie", "Myopie", "Glaucome", "Dégénérescence maculaire")))
C(Carte("v71-085-11", "085-03", "maladies", "Lunettes de lecture", "unique", 2,
    "Quel trouble de la vision de près apparaît vers 45 ans ?",
    ["Presbytie"],
    ["Cristallin moins souple", "Verres progressifs"],
    "Trouble",
    "L’accommodation baisse avec l’âge chez tout le monde.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Presbytie", "Myopie", "Astigmatisme", "Daltonisme")))
C(Carte("v71-085-12", "085-02", "mecanismes", "Un œil trop long", "unique", 1,
    "Quelle amétropie progresse avec la lecture et le manque de plein air ?",
    ["Myopie"],
    ["Vision floue de loin", "Image en avant de la rétine"],
    "Amétropie",
    "L’image se forme en avant de la rétine.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Myopie", "Hypermétropie", "Presbytie", "Aphakie")))
C(Carte("v71-085-13", "085-02", "prises-en-charge", "Lunettes de lecture", "unique", 1,
    "Presbytie : quel type de verre pour lire ?",
    ["Verre convergent"],
    ["Puissance positive", "Accommodation faible"],
    "Verre",
    "Il remplace l’accommodation perdue.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Verre convergent", "Verre divergent", "Verre plan", "Verre cylindrique")))
C(Carte("v71-085-14", "085-02", "complications", "Éclairs et pluie de suie", "unique", 1,
    "Éclairs et pluie de suie chez un myope fort : que craindre ?",
    ["Décollement de rétine"],
    ["Voile du champ visuel", "Fond d’œil en urgence"],
    "Urgence",
    "Un voile noir signe l’extension.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Décollement de rétine", "Cataracte nucléaire", "Glaucome chronique", "Kératite sèche")))
C(Carte("v71-085-15", "085-02", "complications", "Un œil trop court", "unique", 2,
    "Œil court et cristallin épais : quelle crise aiguë redouter ?",
    ["Fermeture de l’angle"],
    ["Atropiniques déclenchants", "Pression très élevée"],
    "Crise",
    "Les médicaments atropiniques la déclenchent.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Fermeture de l’angle", "Hémorragie du vitré", "Occlusion artérielle", "Uvéite antérieure")))
C(Carte("v71-085-16", "085-02", "maladies", "La cornée se bombe", "unique", 2,
    "Astigmatisme irrégulier qui progresse à 18 ans : quelle maladie de la cornée ?",
    ["Kératocône"],
    ["Frottement des yeux", "Topographie"],
    "Maladie",
    "Il faut cesser de se frotter les yeux.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Kératocône", "Ptérygion", "Arc sénile", "Dystrophie de Fuchs")))
C(Carte("v71-085-17", "085-01", "mecanismes", "Une image juste sur la rétine", "unique", 2,
    "Œil qui n’a besoin d’aucun verre : que dire de sa puissance et de sa longueur ?",
    ["Adaptées l’une à l’autre"],
    ["Image nette sans accommoder", "Environ 60 dioptries"],
    "Rapport",
    "Une longueur en trop de 1 mm donne environ 3 dioptries de myopie.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Adaptées l’une à l’autre", "Puissance excessive", "Longueur excessive", "Puissance insuffisante")))
C(Carte("v71-085-18", "085-01", "maladies", "Un ballon de rugby", "unique", 1,
    "Cornée plus bombée dans un axe que dans l’autre : quelle amétropie ?",
    ["Astigmatisme"],
    ["Vision déformée de loin et de près", "Kératométrie"],
    "Amétropie",
    "Un astigmatisme qui s’aggrave chez le jeune fait chercher un kératocône.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Astigmatisme", "Myopie", "Presbytie", "Hypermétropie")))
C(Carte("v71-085-19", "085-01", "medicaments", "Corriger un seul axe", "unique", 2,
    "Ordonnance avec un axe à 90° : quel type de verres est prescrit ?",
    ["Cylindriques"],
    ["Astigmatisme", "Lentille torique"],
    "Type de verres",
    "On les combine souvent à une correction sphérique.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Cylindriques", "Concaves", "Convexes", "Progressifs")))
C(Carte("v71-085-20", "085-01", "mecanismes", "Des bras trop courts", "unique", 1,
    "Lire devient flou à 45 ans : quel mécanisme ?",
    ["Perte d’accommodation du cristallin"],
    ["Vision de loin conservée", "Addition de près"],
    "Mécanisme",
    "Vers 65 ans, l’addition nécessaire se stabilise autour de 3 dioptries.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Perte d’accommodation du cristallin", "Allongement du globe", "Opacité de la cornée", "Atteinte de la macula")))
C(Carte("v71-085-21", "085-03", "signes", "De près et de loin", "unique", 2,
    "Presbytie : quel effet chez qui portait déjà des lunettes de loin ?",
    ["Elle s’ajoute à une myopie existante"],
    ["Verres progressifs", "Dès 45 ans"],
    "Effet",
    "Un myope léger peut lire en retirant ses lunettes.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Elle s’ajoute à une myopie existante", "Elle annule le défaut", "Elle provoque une cataracte", "Elle rend daltonien")))
C(Carte("v71-085-22", "085-03", "medicaments", "La forme du verre", "unique", 1,
    "Presbytie : quelle correction pour lire ?",
    ["Des verres convexes"],
    ["Addition", "Loupe"],
    "Correction",
    "L’addition augmente jusque vers 60 ans.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Des verres convexes", "Des verres concaves", "Des verres teintés", "Des verres prismatiques")))
C(Carte("v71-085-23", "085-05", "signes", "Le petit trou magique", "unique", 3,
    "Acuité non améliorée par le trou sténopéique : quelle orientation ?",
    ["Une atteinte organique"],
    ["Rétine, cornée, nerf optique", "Fond d’œil"],
    "Orientation",
    "Un trouble de la réfraction s’améliorerait.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel, item 85 Troubles de la réfraction", "https://www.sfo-online.fr"), saisie=unique("+Une atteinte organique", "Une myopie simple", "Une presbytie", "Un astigmatisme")))
