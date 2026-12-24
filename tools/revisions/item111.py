"""Item 111 · Dermatoses faciales : acné, rosacée, dermatite séborrhéique."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEDEF = ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org")
SFD = ("SFD · Recommandations de prise en charge de l’acné (2015) et ANSM, programme de prévention des grossesses sous isotrétinoïne", "https://www.sfdermato.org")
ANSM = ("ANSM · Isotrétinoïne orale : conditions de prescription et de délivrance", "https://ansm.sante.fr")

LOT = Lot(items=[111], theme={111: "derm"}, icone={111: "skin"}, etiquette={111: "Dermatoses faciales"})
C = LOT.cartes.append

C(Carte("dfac-acne-def", "111-01", "maladies", "Définition de l’acné", "single", 1,
    "Quelle structure est le siège de l’acné ?",
    ["Follicule pilosébacé"],
    ["Glande sébacée", "Chronique"],
    "Définition de l’acné",
    "L’acné est une dermatose inflammatoire chronique du follicule pilosébacé, très fréquente (80 % des adolescents), débutant à la puberté, prédominant sur les zones séborrhéiques (visage, haut du dos, thorax). Elle associe séborrhée, lésions rétentionnelles (comédons ouverts ou fermés, microkystes) et lésions inflammatoires (papules, pustules, nodules).",
    CEDEF, saisie=unique("+Follicule pilosébacé", "Glande sudorale eccrine", "Kératinocyte de la couche basale", "Mélanocyte")))
C(Carte("dfac-acne-physio", "111-02", "mecanismes", "Physiopathologie de l’acné", "multi", 2,
    "Quels mécanismes participent à la formation des lésions d’acné ?",
    ["Hyperséborrhée, hyperkératinisation, Cutibacterium acnes"],
    ["Androgènes", "Bactérie"],
    "Mécanismes",
    "Trois mécanismes : 1) hyperséborrhée androgéno-dépendante (sensibilité de la glande sébacée aux androgènes, à taux circulants le plus souvent normaux) ; 2) hyperkératinisation infundibulaire formant le comédon (lésion élémentaire) ; 3) inflammation, favorisée par Cutibacterium acnes (ex-Propionibacterium) via l’immunité innée (TLR2). La génétique intervient. L’acné n’est pas une maladie infectieuse transmissible ni une maladie de l’hygiène.",
    CEDEF, saisie=multiple("+Hyperséborrhée sous dépendance androgénique", "+Hyperkératinisation du canal folliculaire", "+Inflammation favorisée par Cutibacterium acnes", "Manque d’hygiène du visage", "Hyperandrogénie biologique constante")))
C(Carte("dfac-acne-lesions", "111-03", "signes", "Lésions élémentaires de l’acné", "sort", 1,
    "Classez chaque lésion : rétentionnelle ou inflammatoire ?",
    ["Comédon ouvert → rétentionnelle"],
    ["Point noir", "Microkyste"],
    "Diagnostic clinique",
    "Lésions rétentionnelles : comédons ouverts (points noirs, bouchon de kératine oxydé) et comédons fermés ou microkystes (petites élevures blanches, précurseurs des lésions inflammatoires). Lésions inflammatoires superficielles : papules (< 5 mm) et pustules ; profondes : nodules (> 5 mm) pouvant évoluer vers l’abcès et les cicatrices. Le diagnostic est clinique, aucun examen n’est nécessaire (sauf signes d’hyperandrogénie chez la femme).",
    CEDEF, saisie=tri("Rétentionnelle", "Inflammatoire",
        a=["Comédon ouvert", "Microkyste"],
        b=["Papule", "Pustule", "Nodule"])))
C(Carte("dfac-acne-classe", "111-04", "scores", "Classer une acné", "single", 2,
    "Comédons prédominants, quelques papules : quelle forme clinique d’acné ?",
    ["Acné mixte à prédominance rétentionnelle"],
    ["Lésions non inflammatoires", "GEA"],
    "Classification",
    "On classe l’acné selon le type de lésions prédominant (rétentionnelle, inflammatoire, mixte, la plus fréquente) et selon la sévérité, par exemple avec l’échelle GEA (Global Acne Evaluation, grade 0 à 5 : de « pas de lésion » à « très sévère, nodules ») qui guide le traitement. On note aussi l’extension au tronc, les cicatrices et le retentissement psychologique.",
    SFD, saisie=unique("+Acné mixte rétentionnelle", "Acné conglobata", "Acné fulminans", "Rosacée papulopustuleuse")))
C(Carte("dfac-acne-formes", "111-05", "maladies", "Formes cliniques d’acné", "match", 2,
    "Associez chaque forme d’acné à sa caractéristique.",
    ["Acné fulminans → fièvre, ulcérations"],
    ["Nodules", "Nouveau-né"],
    "Formes cliniques",
    "Acné conglobata : forme grave, nodules, abcès et fistules, cicatrices, surtout chez l’homme, tronc. Acné fulminans : forme aiguë nécrotique avec fièvre, altération de l’état général, arthralgies, hyperleucocytose (urgence, corticoïdes). Acné néonatale : premières semaines de vie, stimulation hormonale maternelle, régression spontanée. Acné médicamenteuse : lésions monomorphes papulopustuleuses sans comédons. Acné de la femme adulte : bas du visage, rechercher une hyperandrogénie.",
    CEDEF, saisie=appariement(("Acné conglobata", "Nodules, abcès et fistules"), ("Acné fulminans", "Fièvre et arthralgies"), ("Acné néonatale", "Hormones maternelles"), ("Acné médicamenteuse", "Lésions monomorphes sans comédon"))))
C(Carte("dfac-acne-medic", "111-06", "medicaments", "Acné induite par les médicaments", "multi", 2,
    "Quels médicaments peuvent induire une éruption acnéiforme ?",
    ["Corticoïdes, androgènes, lithium, anti-EGFR"],
    ["Monomorphe", "Sans comédon"],
    "Formes à reconnaître",
    "L’éruption acnéiforme médicamenteuse se reconnaît à des lésions monomorphes (papules et pustules) sans comédons, d’apparition brutale après l’introduction du médicament, débordant parfois les zones habituelles. Médicaments : corticoïdes, androgènes et stéroïdes anabolisants, lithium, antiépileptiques, antituberculeux (isoniazide), vitamine B12, ciclosporine, et surtout anti-EGFR (cétuximab), dont l’éruption est fréquente et corrélée à l’efficacité. Acné exogène : cosmétiques gras, huiles minérales.",
    CEDEF, saisie=multiple("+Corticoïdes", "+Stéroïdes anabolisants", "+Lithium", "+Anti-EGFR", "Paracétamol", "Amoxicilline")))
C(Carte("dfac-acne-diff", "111-07", "maladies", "Diagnostics différentiels de l’acné", "multi", 2,
    "Quelles dermatoses peuvent être confondues avec une acné ?",
    ["Rosacée, folliculite, dermatite péri-orale"],
    ["Pas de comédon", "Pustules folliculaires"],
    "Diagnostic différentiel",
    "L’absence de comédons doit faire douter du diagnostic d’acné. Diagnostics différentiels : rosacée (adulte, érythème, télangiectasies, pas de comédons), folliculites (bactérienne, à Pityrosporum, à Demodex), dermatite péri-orale (souvent induite par les dermocorticoïdes), éruption acnéiforme médicamenteuse, pseudofolliculite de la barbe, syphilis secondaire, verrues planes (pour les comédons fermés).",
    CEDEF, saisie=multiple("+Rosacée", "+Folliculite", "+Dermatite péri-orale", "Psoriasis du cuir chevelu", "Vitiligo")))
C(Carte("dfac-acne-ttt", "111-08", "medicaments", "Traitements de l’acné", "sort", 2,
    "Classez chaque traitement : local ou systémique ?",
    ["Adapalène → local"],
    ["Rétinoïde", "Cycline"],
    "Traitements",
    "Locaux : rétinoïdes topiques (trétinoïne, adapalène : anti-rétentionnels, base du traitement), peroxyde de benzoyle (anti-inflammatoire et antibactérien, sans résistance), acide azélaïque, antibiotiques locaux (érythromycine, clindamycine) toujours associés au peroxyde de benzoyle ou à un rétinoïde, jamais seuls. Systémiques : cyclines (doxycycline, lymécycline) 3 mois au maximum, jamais associées à l’isotrétinoïne (hypertension intracrânienne), zinc, isotrétinoïne orale (acné sévère ou résistante), hormonothérapie chez la femme dans certains cas.",
    SFD, saisie=tri("Local", "Systémique",
        a=["Adapalène", "Peroxyde de benzoyle", "Clindamycine en gel"],
        b=["Doxycycline", "Isotrétinoïne", "Gluconate de zinc"])))
C(Carte("dfac-acne-contra", "111-09", "prises-en-charge", "Contraception et isotrétinoïne", "truefalse", 1,
    "Isotrétinoïne orale chez une femme en âge de procréer : vrai ou faux ?",
    ["Contraception efficace et tests de grossesse"],
    ["Tératogène", "Test mensuel"],
    "Contraception",
    "L’isotrétinoïne est tératogène : programme de prévention des grossesses obligatoire. Contraception efficace débutée au moins 1 mois avant, poursuivie pendant et 1 mois après l’arrêt ; test de grossesse sérique ou urinaire dans les 3 jours précédant chaque prescription, prescription limitée à 30 jours, accord de soins signé. Chez une femme acnéique demandant une contraception, préférer un estroprogestatif de 2e génération (lévonorgestrel) ; l’association cyprotérone-éthinylestradiol n’est plus indiquée comme contraceptif ni en première intention (risque thromboembolique), et les progestatifs androgéniques peuvent aggraver l’acné.",
    ANSM, saisie=vrai_faux("V La contraception débute au moins un mois avant le traitement | La contraception débute le jour du premier comprimé", "V Un test de grossesse précède chaque prescription | Le test de grossesse n’est fait qu’au début", "V La contraception se poursuit un mois après l’arrêt | La contraception s’arrête le jour de l’arrêt du traitement", "F Un test de grossesse initial unique suffit | Un test de grossesse est répété chaque mois", "F Elle peut être associée à la doxycycline | Elle est contre-indiquée avec les cyclines")))
C(Carte("dfac-acne-conseils", "111-10", "prises-en-charge", "Conseils au patient acnéique", "multi", 1,
    "Quels conseils donner à un adolescent acnéique ?",
    ["Ne pas manipuler, toilette douce, patience"],
    ["Manipulation", "Délai d’efficacité"],
    "Conseils hygiéno-diététiques",
    "Conseils : ne pas manipuler ni presser les lésions (cicatrices, surinfection), toilette douce 1 à 2 fois par jour avec un produit non agressif, cosmétiques et crème hydratante non comédogènes (utiles contre l’irritation des rétinoïdes), photoprotection (rétinoïdes, cyclines photosensibilisantes ; le soleil n’améliore l’acné que transitoirement), observance et patience (efficacité après 2-3 mois). Aucun régime alimentaire n’a fait la preuve de son efficacité, le lien avec le chocolat n’est pas démontré.",
    SFD, saisie=multiple("+Ne pas presser les lésions", "+Toilette douce non agressive", "+Cosmétiques non comédogènes", "+Patienter 2 à 3 mois avant de juger", "Supprimer le chocolat", "Exposition solaire intense comme traitement")))
C(Carte("dfac-rosacee-dx", "111-11", "maladies", "Diagnostiquer une rosacée", "multi", 1,
    "Quels éléments évoquent une rosacée ?",
    ["Flushs, érythème centrofacial, télangiectasies, papulopustules"],
    ["Adulte", "Pas de comédon"],
    "Diagnostic de la rosacée",
    "La rosacée touche l’adulte de 30 à 50 ans, à peau claire, plus souvent la femme. Elle évolue par stades : flushs (bouffées vasomotrices déclenchées par chaleur, alcool, épices, émotions), érythème permanent centrofacial avec télangiectasies (érythrocouperose), puis papules et pustules sans comédons, et rhinophyma (homme). Atteinte oculaire fréquente (blépharite, conjonctivite, kératite). Diagnostic clinique. Traitement : éviction des facteurs déclenchants, métronidazole ou ivermectine topique, doxycycline si forme profuse ou oculaire. Les dermocorticoïdes l’aggravent.",
    CEDEF, saisie=multiple("+Flushs déclenchés par la chaleur ou l’alcool", "+Érythème centrofacial avec télangiectasies", "+Papulopustules sans comédons", "+Atteinte oculaire", "Comédons ouverts nombreux", "Atteinte exclusive du dos")))
C(Carte("dfac-rosacee-forme", "111-12", "signes", "Reconnaître une rosacée", "single", 2,
    "Nez hypertrophique, bosselé et rouge : diagnostic ?",
    ["Rhinophyma de rosacée"],
    ["Nez", "Homme"],
    "Complication tardive",
    "Le rhinophyma est une hypertrophie fibreuse et glandulaire du nez, d’aspect bosselé, rouge, aux orifices folliculaires dilatés, qui complique une rosacée ancienne, presque exclusivement chez l’homme. Il n’est pas lié à l’alcoolisme, contrairement à une idée reçue (l’alcool est un simple facteur déclenchant des flushs). Traitement : laser, chirurgie. Les autres présentations à reconnaître : érythrocouperose centrofaciale, rosacée papulopustuleuse.",
    CEDEF, saisie=unique("+Rhinophyma", "Carcinome basocellulaire nodulaire", "Lupus tuberculeux", "Acné conglobata")))
C(Carte("dfac-ds-physio", "111-13", "mecanismes", "Physiopathologie de la dermatite séborrhéique", "single", 2,
    "Quel micro-organisme intervient dans la dermatite séborrhéique ?",
    ["Malassezia"],
    ["Levure", "Antifongique"],
    "Physiopathologie de la DS",
    "La dermatite séborrhéique est une dermatose inflammatoire chronique des zones séborrhéiques, liée à une réaction inflammatoire anormale vis-à-vis de levures lipophiles commensales du genre Malassezia (ex-Pityrosporum), ce qui explique l’efficacité des antifongiques. Facteurs favorisants : stress, fatigue, hiver, maladie de Parkinson et syndromes parkinsoniens, alcoolisme, infection par le VIH (forme profuse, sévère : sérologie à proposer).",
    CEDEF, saisie=unique("+Malassezia", "Cutibacterium acnes", "Demodex folliculorum", "Candida albicans")))
C(Carte("dfac-ds-dx", "111-14", "maladies", "Diagnostiquer une dermatite séborrhéique", "multi", 1,
    "Quels éléments orientent vers une dermatite séborrhéique ?",
    ["Plaques érythémato-squameuses grasses, sillons nasogéniens"],
    ["Topographie", "VIH"],
    "Diagnostic de la DS",
    "Diagnostic clinique : plaques érythémateuses recouvertes de squames grasses jaunâtres, peu prurigineuses, de topographie évocatrice et symétrique (sillons nasogéniens, sourcils, glabelle, lisière du cuir chevelu, ailes du nez, conduits auditifs, région présternale), évoluant par poussées. Chez le nourrisson : croûtes de lait et atteinte des plis. Une forme profuse ou résistante doit faire rechercher une infection par le VIH. Traitement : antifongiques locaux (kétoconazole, ciclopirox), shampooings antifongiques ; pas de corticoïdes prolongés.",
    CEDEF, saisie=multiple("+Plaques érythémato-squameuses grasses", "+Atteinte des sillons nasogéniens et des sourcils", "+Évolution par poussées", "+Sérologie VIH si forme profuse", "Comédons et microkystes", "Vésicules en bouquet")))
C(Carte("dfac-ds-reconn", "111-15", "signes", "Reconnaître une dermatite séborrhéique", "single", 2,
    "Homme parkinsonien, rougeurs squameuses des sourcils et des ailes du nez : diagnostic ?",
    ["Dermatite séborrhéique"],
    ["Parkinson", "Squames"],
    "Reconnaître une DS",
    "Érythème squameux à squames grasses touchant symétriquement sourcils, glabelle, ailes du nez et sillons nasogéniens chez un patient atteint d’une maladie de Parkinson : dermatite séborrhéique typique. La maladie de Parkinson (hyperséborrhée), l’alcoolisme et l’infection par le VIH en sont des terrains classiques.",
    CEDEF, saisie=unique("+Dermatite séborrhéique", "Lupus aigu", "Rosacée", "Eczéma de contact")))
C(Carte("dfac-ds-diff", "111-16", "maladies", "Différentiels des dermatoses faciales", "match", 2,
    "Associez chaque dermatose faciale à son signe distinctif.",
    ["Lupus aigu → vespertilio épargnant les sillons"],
    ["Sillons", "Squames"],
    "Diagnostics différentiels",
    "Devant un érythème facial : dermatite séborrhéique (squames grasses, sillons nasogéniens atteints), psoriasis (plaques bien limitées à squames épaisses, autres localisations : coudes, genoux, cuir chevelu), lupus érythémateux aigu (érythème en vespertilio des pommettes et du nez, photosensible, épargnant les sillons nasogéniens), rosacée (flushs, télangiectasies, papulopustules), dermatite atopique (adolescent ou adulte, prurit, paupières), eczéma de contact (prurit, vésicules, topographie liée à l’allergène).",
    CEDEF, saisie=appariement(("Dermatite séborrhéique", "Squames grasses des sillons nasogéniens"), ("Lupus aigu", "Vespertilio épargnant les sillons"), ("Rosacée", "Flushs et télangiectasies"), ("Psoriasis", "Squames épaisses, coudes et genoux"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "dfac-acne-def": "edn-111-01-v56",
    "dfac-ds-physio": "edn-111-13-v56"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("dfac-w-acne-dg", "111-03", "signes", "Diagnostic de l’acné", "single", 6,
    "Acné : lésion élémentaire indispensable au diagnostic ?",
    ["Comédons"],
    ["Rétentionnelle", "Points noirs", "Microkystes"],
    "Lésion clé",
    "Acné : lésions rétentionnelles (comédons ouverts et fermés, microkystes) et inflammatoires (papules, pustules, nodules) sur le visage et le haut du tronc ; l’absence de comédons doit faire douter.",
    CEDEF, saisie=unique("+Comédons", "Télangiectasies", "Squames grasses", "Vésicules")))
C(Carte("dfac-w-ros-dg", "111-11", "signes", "Diagnostic de la rosacée", "single", 6,
    "Rosacée : signe distinguant de l’acné ?",
    ["Absence de comédons"],
    ["Flush", "Érythème", "Télangiectasies"],
    "Lésion manquante",
    "Rosacée : flushs, érythème permanent, télangiectasies, papulopustules centrofaciales, sans comédons, chez l’adulte ; atteinte oculaire possible ; rhinophyma chez l’homme.",
    CEDEF, saisie=unique("+Absence de comédons", "Comédons présents", "Atteinte du dos", "Début à la puberté")))
C(Carte("dfac-w-ds-dg", "111-14", "signes", "Diagnostic de la dermatite séborrhéique", "single", 6,
    "Dermatite séborrhéique : terrain qui doit faire rechercher une infection par le VIH ?",
    ["Forme étendue et sévère"],
    ["Immunodépression", "Extensive", "Résistante"],
    "Terrain",
    "Dermatite séborrhéique : plaques érythémato-squameuses grasses (sillons nasogéniens, sourcils, cuir chevelu) ; forme sévère ou étendue : rechercher VIH ; fréquente dans la maladie de Parkinson.",
    CEDEF, saisie=unique("+Forme étendue et sévère", "Forme limitée aux sourcils", "Pellicules isolées", "Début chez le nourrisson")))
C(Carte("dfac-w-acne-def", "111-01", "maladies", "Définition de l’acné", "single", 6,
    "Acné : structure atteinte ?",
    ["Follicule pilosébacé"],
    ["Glande sébacée", "Poil", "Kératinisation"],
    "Siège",
    "Acné : dermatose inflammatoire chronique du follicule pilosébacé (hyperséborrhée, hyperkératinisation infundibulaire, Cutibacterium acnes, inflammation).",
    CEDEF, saisie=unique("+Follicule pilosébacé", "Glande sudorale eccrine", "Derme réticulaire", "Vaisseaux du derme profond")))
C(Carte("dfac-w-ros", "111-12", "maladies", "Reconnaître une rosacée", "single", 6,
    "Rosacée : complication oculaire ?",
    ["Blépharite"],
    ["Paupières", "Yeux secs", "Kératite"],
    "Atteinte associée",
    "Rosacée oculaire : blépharite, conjonctivite, sécheresse oculaire, rarement kératite ; à rechercher systématiquement ; traitement par cyclines orales si besoin.",
    CEDEF, saisie=unique("+Blépharite", "Cataracte précoce", "Glaucome", "Décollement de rétine")))
C(Carte("dfac-w-ds", "111-15", "germes", "Reconnaître une dermatite séborrhéique", "single", 6,
    "Dermatite séborrhéique : traitement local de première intention ?",
    ["Antifongique azolé local"],
    ["Shampooing", "Malassezia", "Gel moussant"],
    "Cible",
    "Dermatite séborrhéique : antifongiques locaux (kétoconazole, ciclopiroxolamine) ciblant Malassezia, en traitement d’attaque puis d’entretien ; dermocorticoïdes faibles en cure courte.",
    CEDEF, saisie=unique("+Antifongique azolé local", "Antibiotique oral", "Isotrétinoïne", "Corticoïde oral")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("dfac-s-ds1", "111-14", "maladies", "Dermatite séborrhéique et Parkinson", "single", 5,
    "Maladie neurologique associée à une dermatite séborrhéique fréquente ?",
    ["Maladie de Parkinson"],
    ["Séborrhée", "Neurologie", "Visage gras"],
    "Terrain",
    "Dermatite séborrhéique : diagnostic clinique, plaques érythémato-squameuses grasses des sillons nasogéniens, sourcils, lisière du cuir chevelu ; fréquente dans la maladie de Parkinson ; une forme étendue, sévère ou résistante doit faire rechercher une infection par le VIH.",
    CEDEF, saisie=unique("+Maladie de Parkinson", "Sclérose en plaques rémittente", "Myasthénie auto-immune", "Épilepsie")))
C(Carte("dfac-s-ds2", "111-14", "signes", "Topographie", "single", 5,
    "Dermatite séborrhéique : localisation typique du cuir chevelu ?",
    ["Lisière frontale"],
    ["Front", "Squames", "Racine"],
    "Topographie",
    "Topographie de la dermatite séborrhéique : sillons nasogéniens, sourcils, glabelle, lisière du cuir chevelu, conduits auditifs, région présternale.",
    CEDEF, saisie=unique("+Lisière frontale", "Paumes", "Plis inguinaux", "Ongles")))
C(Carte("dfac-s-ds3", "111-14", "maladies", "Diagnostic", "truefalse", 5,
    "Dermatite séborrhéique : vrai ou faux ?",
    ["Clinique, squames grasses, VIH si sévère"],
    ["Malassezia", "Visage", "Biopsie"],
    "Diagnostic",
    "Le diagnostic de dermatite séborrhéique est clinique (plaques érythémateuses à squames grasses jaunâtres) ; pas d’examen complémentaire ; une forme étendue, sévère ou résistante fait rechercher une infection par le VIH.",
    CEDEF, saisie=vrai_faux("V Le diagnostic est clinique | Le diagnostic impose une biopsie",
                            "V Les squames sont grasses | Les squames sont sèches et argentées",
                            "V Une forme sévère fait rechercher le VIH | Une forme sévère fait rechercher un diabète")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("dfac-q-ros1", "111-11", "signes", "Rosacée : terrain", "single", 4,
    "Rosacée : terrain typique ?",
    ["Adulte de 30 à 50 ans"],
    ["Peau claire", "Âge", "Femme"],
    "Terrain",
    "La rosacée touche l’adulte de 30 à 50 ans à peau claire : flushs, érythème centrofacial, télangiectasies, papulopustules sans comédons ; traitement : éviction des facteurs déclenchants, métronidazole ou ivermectine topique, cyclines orales.",
    CEDEF, saisie=unique("+Adulte de 30 à 50 ans", "Adolescent de 14 ans", "Nourrisson", "Enfant d’âge scolaire")))
C(Carte("dfac-q-ros2", "111-11", "signes", "Rosacée : facteurs", "multi", 4,
    "Facteurs déclenchant les flushs de rosacée ?",
    ["Chaleur", "Alcool", "Repas épicés"],
    ["Vasodilatation", "Éviction", "Rougeur"],
    "Déclencheurs",
    "Les flushs de rosacée sont déclenchés par la chaleur, l’alcool, les boissons chaudes, les repas épicés, le soleil et les émotions.",
    SFD, saisie=multiple("+Chaleur", "+Alcool", "+Repas épicés", "Froid sec", "Laitages")))
C(Carte("dfac-q-ros3", "111-11", "medicaments", "Rosacée : topique", "single", 5,
    "Rosacée papulopustuleuse : traitement local de première intention ?",
    ["Ivermectine ou métronidazole"],
    ["Topique", "Crème", "Demodex"],
    "Traitement",
    "La rosacée papulopustuleuse se traite par ivermectine ou métronidazole topique, cyclines orales si forme étendue ; les dermocorticoïdes sont contre-indiqués.",
    SFD, saisie=unique("+Ivermectine ou métronidazole", "Dermocorticoïde de classe forte", "Peroxyde de benzoyle", "Rétinoïde topique en application le soir")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("dfac-h-acn1", "111-03", "signes", "Acné : microkystes", "truefalse", 5,
    "Acné : vrai ou faux ?",
    ["Les microkystes sont des lésions rétentionnelles"],
    ["Séborrhée", "Kératine"],
    "Sémiologie",
    "Lésions rétentionnelles : comédons ouverts (bouchon de kératine oxydé, point noir) et microkystes (petites élevures blanches). Lésions inflammatoires : papules, pustules, nodules. Le tout sur fond de séborrhée, visage et tronc.",
    CEDEF, saisie=vrai_faux("V Le point noir est un comédon ouvert | Le point noir est une pustule",
                          "V Les nodules sont des lésions inflammatoires | Les nodules sont des lésions rétentionnelles",
                          "F L’acné épargne le tronc | L’acné peut toucher le tronc")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("dfac-d-ros1", "111-12", "maladies", "Rhinophyma", "single", 4,
    "Rhinophyma : population surtout touchée ?",
    ["Hommes"],
    ["Nez", "Bosselé"],
    "Sexe",
    "Rosacée : érythème centro-facial, flushs, papulo-pustules sans comédons, télangiectasies ; rhinophyma (nez hypertrophique bosselé aux orifices folliculaires dilatés) presque exclusivement chez l’homme ; l’alcool n’en est pas la cause, il déclenche seulement des flushs ; cyclines orales si besoin.",
    CEDEF, saisie=unique("+Hommes", "Femmes jeunes", "Enfants prépubères", "Femmes enceintes")))
C(Carte("dfac-d-ros2", "111-12", "prises-en-charge", "Rosacée papulo-pustuleuse", "single", 5,
    "Rosacée papulo-pustuleuse étendue : traitement oral ?",
    ["Cyclines"],
    ["Doxycycline", "Anti-inflammatoire"],
    "Voie générale",
    "Rosacée : métronidazole ou ivermectine locaux ; formes étendues : cyclines orales (doxycycline) ; dermocorticoïdes à éviter.",
    CEDEF, saisie=unique("+Cyclines", "Corticoïdes oraux au long cours", "Isotrétinoïne à forte dose en 1re intention", "Bêtalactamines")))
C(Carte("dfac-d-ds1", "111-15", "maladies", "Dermatite séborrhéique", "multi", 4,
    "Dermatite séborrhéique : terrains classiques ?",
    ["Parkinson, VIH, alcoolisme"],
    ["Neurologique", "Immunodépression"],
    "Terrain",
    "Dermatite séborrhéique : érythème à squames grasses, symétrique, sourcils, glabelle, sillons nasogéniens, cuir chevelu ; terrains : maladie de Parkinson, VIH, alcool ; traitement : antifongique azolé ciblant Malassezia, dermocorticoïdes faibles en cure courte en traitement d’attaque.",
    CEDEF, saisie=multiple("+Maladie de Parkinson", "+Infection par le VIH", "+Éthylisme chronique", "Hypothyroïdie fruste", "Insuffisance rénale modérée")))
C(Carte("dfac-d-ds2", "111-15", "signes", "Squames de la DS", "single", 5,
    "Dermatite séborrhéique : aspect des squames ?",
    ["Grasses, jaunâtres"],
    ["Sourcils", "Nasogénien"],
    "Texture",
    "Squames grasses jaunâtres sur fond érythémateux, dans les zones séborrhéiques (sourcils, glabelle, sillons nasogéniens).",
    CEDEF, saisie=unique("+Grasses, jaunâtres", "Sèches, argentées, épaisses", "Croûteuses, mélicériques", "Fines, en collerette périphérique")))
C(Carte("dfac-d-ds3", "111-15", "prises-en-charge", "Poussée de DS", "single", 5,
    "Poussée inflammatoire de dermatite séborrhéique : traitement d’attaque associable ?",
    ["Dermocorticoïde faible"],
    ["Cure courte", "Visage"],
    "Puissance",
    "Antifongique azolé local en base ; en poussée inflammatoire, dermocorticoïde de faible activité sur quelques jours.",
    CEDEF, saisie=unique("+Dermocorticoïde faible", "Corticothérapie orale à 1 mg/kg", "Dermocorticoïde très fort au long cours", "Antibiotique local au long cours")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("dfac-n-acn1", "111-01", "maladies", "Définition de l’acné", "multiple", 4,
    "Acné : lésions élémentaires ?",
    ["Séborrhée", "Lésions rétentionnelles", "Lésions inflammatoires"],
    ["Comédons", "Papules"],
    "Définition",
    "L’acné est une dermatose inflammatoire du follicule pilo-sébacé, très fréquente (80 % des adolescents), débutant à la puberté, prédominant sur les zones séborrhéiques (visage, thorax). Elle associe séborrhée, lésions rétentionnelles (comédons, microkystes) et lésions inflammatoires (papules, pustules, nodules).",
    CEDEF, saisie=multiple("+Séborrhée", "+Lésions rétentionnelles", "+Lésions inflammatoires", "Vésicules", "Squames")))
C(Carte("dfac-n-acn2", "111-01", "maladies", "Fréquence de l’acné", "single", 4,
    "Acné : part des adolescents touchés ?",
    ["≈ 80 %"],
    ["Puberté", "Fréquente"],
    "Fréquence",
    "L’acné touche environ 80 % des adolescents, à des degrés divers.",
    SFD, saisie=unique("+≈ 80 %", "≈ 5 %", "≈ 20 %", "≈ 100 %")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("dfac-r-gea1", "111-04", "scores", "Échelle GEA", "single", 4,
    "Acné : échelle de gravité utilisée en France ?",
    ["GEA"],
    ["Grade", "Visage"],
    "Classification",
    "Global Acne Evaluation (GEA) : grade 0 à 5, de « pas de lésion » à « très sévère », évalué au visage ; on note aussi l’extension au tronc et le type de lésions (rétentionnelles, inflammatoires), qui guide le traitement.",
    SFD, saisie=unique("+GEA", "SCORAD", "PASI", "DLQI")))
C(Carte("dfac-r-dd1", "111-07", "maladies", "Diagnostics différentiels de l’acné", "match", 5,
    "Associer lésion et diagnostic",
    ["Associer"],
    ["Comédons", "Visage"],
    "Différentiels",
    "L’absence de comédons doit faire douter du diagnostic d’acné : rosacée (érythrosique ou papulo-pustuleuse, adulte), dermatite périorale souvent induite par les dermocorticoïdes, éruption acnéiforme médicamenteuse (monomorphe, corticoïdes, anti-EGFR), folliculite, syphilis secondaire, verrues planes.",
    CEDEF, saisie=appariement(("Pustules sans comédon après corticoïdes", "Éruption acnéiforme"), ("Érythrose et flushs chez l’adulte", "Rosacée"), ("Papules autour de la bouche", "Dermatite périorale"), ("Petites papules planes", "Verrues planes"))))
C(Carte("dfac-r-hyg1", "111-10", "prises-en-charge", "Acné : conseils", "truefalse", 4,
    "Acné, conseils au patient : vrai ou faux ?",
    ["Évaluer"],
    ["Chocolat", "Soleil"],
    "Hygiène",
    "Nettoyant doux, crème hydratante non comédogène (utile contre l’irritation des rétinoïdes), pas de manipulation des lésions ; le soleil n’améliore l’acné que transitoirement (rebond, cyclines photosensibilisantes) ; aucun régime alimentaire n’a fait la preuve de son efficacité, le lien avec le chocolat n’est pas démontré.",
    CEDEF, saisie=vrai_faux("V Le soleil n’améliore que transitoirement | Le soleil guérit durablement l’acné", "V Lien avec le chocolat non démontré | Lien avec le chocolat démontré", "V Crème hydratante non comédogène utile | Crème hydratante déconseillée")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("dfac-o-trt1", "111-08", "medicaments", "Traitements de l’acné", "match", 4,
    "Traitement de l’acné et action : appariez.",
    ["Appariement"],
    ["Topique", "Comédons"],
    "Mécanismes",
    "Rétinoïdes topiques : anti-rétentionnels (comédons), base du traitement. Peroxyde de benzoyle : antibactérien, anti-inflammatoire. Cyclines orales : anti-inflammatoires, 3 mois au maximum, toujours associées à un topique. Isotrétinoïne : sébostatique. Hormonothérapie chez la femme dans certains cas.",
    CEDEF, saisie=appariement(("Rétinoïde topique", "Anti-rétentionnel"), ("Cycline orale", "Anti-inflammatoire"), ("Isotrétinoïne orale", "Sébostatique"), ("Peroxyde de benzoyle", "Antibactérien local"))))
C(Carte("dfac-o-trt2", "111-08", "seuils", "Durée des cyclines dans l’acné", "unique", 3,
    "Cycline orale dans l’acné : durée maximale ?",
    ["3 mois"],
    ["Résistance", "Antibiotique"],
    "Durée",
    "Cyclines (doxycycline) : acné inflammatoire modérée, 3 mois au maximum, associées à un rétinoïde topique, pour limiter les résistances bactériennes ; pas d’antibiotique local seul.",
    SFD, saisie=unique("+3 mois", "1 semaine", "1 an", "Sans limite de durée")))
C(Carte("dfac-o-for1", "111-05", "maladies", "Formes cliniques d’acné", "match", 4,
    "Forme d’acné et caractéristique : appariez.",
    ["Appariement"],
    ["Forme", "Évolution"],
    "Formes",
    "Acné fulminans : forme aiguë nécrotique avec fièvre et altération de l’état général. Acné néonatale : premières semaines de vie, régression spontanée. Acné de la femme adulte : bas du visage, rechercher une hyperandrogénie. Acné conglobata : nodules et fistules du tronc.",
    CEDEF, saisie=appariement(("Fulminans", "Nécrose avec fièvre"), ("Néonatale", "Régression spontanée"), ("Femme adulte", "Recherche d’hyperandrogénie"), ("Conglobata", "Nodules et fistules"))))
C(Carte("dfac-o-dd1", "111-16", "maladies", "Érythème facial : diagnostics", "match", 4,
    "Lésion du visage et diagnostic : appariez.",
    ["Appariement"],
    ["Érythème", "Visage"],
    "Différentiels",
    "Devant un érythème facial : rosacée (érythème, télangiectasies, papulopustules sans comédons), lupus (érythème en vespertilio des pommettes), psoriasis (plaques bien limitées à squames épaisses, cuir chevelu), dermatite séborrhéique (squames grasses des sillons), eczéma de contact (topographie liée à l’allergène).",
    CEDEF, saisie=appariement(("Vespertilio des pommettes", "Lupus"), ("Squames épaisses bien limitées", "Psoriasis"), ("Topographie liée à l’allergène", "Eczéma de contact"), ("Papulopustules sans comédons", "Rosacée"))))
C(Carte("dfac-o-med1", "111-06", "signes", "Éruption acnéiforme médicamenteuse", "multiple", 4,
    "Éruption acnéiforme médicamenteuse : caractéristiques ?",
    ["Lésions monomorphes", "Début brutal après le médicament", "Extension hors zones habituelles"],
    ["Iatrogène", "Anti-EGFR"],
    "Médicamenteuse",
    "Éruption acnéiforme médicamenteuse : lésions monomorphes (papulopustules sans comédons), apparition brutale après l’introduction du médicament, débordant parfois les zones habituelles ; anti-EGFR (fréquente, corrélée à l’efficacité), corticoïdes, lithium, isoniazide. Acné exogène : cosmétiques, huiles.",
    CEDEF, saisie=multiple("+Lésions monomorphes", "+Début brutal après le médicament", "+Extension hors zones habituelles", "Comédons nombreux", "Évolution sur plusieurs années")))
C(Carte("dfac-o-med2", "111-06", "medicaments", "Anti-EGFR et éruption acnéiforme", "unique", 4,
    "Anti-EGFR : signification de l’éruption acnéiforme ?",
    ["Corrélée à l’efficacité"],
    ["Cétuximab", "Folliculite"],
    "Anti-EGFR",
    "Sous anti-EGFR (cétuximab, erlotinib), l’éruption acnéiforme est fréquente et son intensité est corrélée à l’efficacité antitumorale ; traitement symptomatique (cyclines, dermocorticoïdes) sans arrêt systématique.",
    ANSM, saisie=unique("+Corrélée à l’efficacité", "Signe de résistance tumorale", "Contre-indication définitive", "Sans lien avec la réponse")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("dfac-i-ctr1", "111-09", "medicaments", "Isotrétinoïne : grossesse", "multiple", 5,
    "Isotrétinoïne chez une femme : obligations ?",
    ["Programme de prévention des grossesses", "Test de grossesse dans les 3 jours avant prescription", "Prescription limitée à 30 jours", "Contraception efficace"],
    ["Tératogène", "Mensuel"],
    "Rétinoïde",
    "Isotrétinoïne : programme de prévention des grossesses ; contraception efficace 1 mois avant, pendant et 1 mois après ; test de grossesse urinaire ou sanguin dans les 3 jours précédant chaque prescription ; prescription limitée à 30 jours ; accord de soins signé.",
    ANSM, saisie=multiple("+Programme de prévention des grossesses", "+Test de grossesse dans les 3 jours avant prescription", "+Prescription limitée à 30 jours", "+Contraception efficace", "Prescription annuelle renouvelable", "Contraception non requise si abstinence déclarée")))
C(Carte("dfac-i-ctr2", "111-09", "medicaments", "Contraception et acné", "vrai_faux", 5,
    "Contraception chez une patiente acnéique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Progestatif", "Estrogène"],
    "Acné",
    "Cyprotérone-éthinylestradiol n’est plus indiquée comme contraceptif ni en première intention dans l’acné. Préférer un estroprogestatif de 2e génération. Les progestatifs androgéniques (lévonorgestrel seul, implant) peuvent aggraver l’acné.",
    ANSM, saisie=vrai_faux("V Estroprogestatif de 2e génération préféré | Estroprogestatif de 4e génération préféré", "F Cyprotérone en contraceptif de première intention | Cyprotérone non indiquée comme contraceptif", "V Progestatifs androgéniques aggravant l’acné | Progestatifs androgéniques améliorant l’acné")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("dfac-l-phy1", "111-02", "mecanismes", "Physiopathologie de l’acné", "match", 3,
    "Mécanisme et conséquence : appariez.",
    ["Appariement"],
    ["Follicule", "Androgènes"],
    "Mécanismes",
    "Trois mécanismes : 1) hyperséborrhée par sensibilité de la glande sébacée aux androgènes, à taux circulants le plus souvent normaux ; 2) hyperkératinisation infundibulaire formant le comédon (microcomédon = lésion élémentaire) ; 3) inflammation liée à Cutibacterium acnes. L’acné n’est pas une maladie infectieuse transmissible ni une maladie de l’hygiène.",
    CEDEF, saisie=appariement(("Sensibilité aux androgènes", "Hyperséborrhée"), ("Hyperkératinisation infundibulaire", "Comédon"), ("Cutibacterium acnes", "Inflammation"))))
C(Carte("dfac-l-phy2", "111-02", "mecanismes", "Idées fausses sur l’acné", "truefalse", 3,
    "Acné, contagion et hormones : vrai ou faux ?",
    ["Évaluer"],
    ["Follicule", "Androgènes"],
    "Idées reçues",
    "L’acné n’est pas une maladie infectieuse transmissible ni une maladie de l’hygiène. Les taux d’androgènes sont le plus souvent normaux (sensibilité accrue de la glande sébacée) ; un bilan hormonal n’est indiqué que si signes d’hyperandrogénie.",
    CEDEF, saisie=vrai_faux("V Non transmissible | Contagieuse", "V Androgènes le plus souvent normaux | Androgènes le plus souvent élevés", "V Indépendante de l’hygiène | Due à un défaut d’hygiène")))
C(Carte("dfac-l-ds1", "111-13", "mecanismes", "Dermatite séborrhéique : mécanisme", "unique", 3,
    "Dermatite séborrhéique : agent impliqué ?",
    ["Malassezia"],
    ["Levures", "Zones grasses"],
    "Mécanisme",
    "La dermatite séborrhéique est une dermatose inflammatoire chronique des zones séborrhéiques, liée à une réaction inflammatoire anormale vis-à-vis de levures lipophiles commensales du genre Malassezia, ce qui explique l’efficacité des antifongiques (kétoconazole, ciclopirox).",
    CEDEF, saisie=unique("+Malassezia", "Candida albicans", "Staphylococcus aureus", "Demodex")))
C(Carte("dfac-l-ds2", "111-13", "etiologies", "Dermatite séborrhéique : terrains", "multiple", 3,
    "Dermatite séborrhéique : terrains favorisants ?",
    ["Maladie de Parkinson", "Infection par le VIH", "Alcoolisme chronique"],
    ["Levures", "Zones grasses"],
    "Terrains",
    "Facteurs favorisants : maladie de Parkinson et syndromes parkinsoniens, infection par le VIH (forme sévère, extensive), alcoolisme chronique, stress, saison froide ; amélioration au soleil.",
    CEDEF, saisie=multiple("+Maladie de Parkinson", "+Infection par le VIH", "+Alcoolisme chronique", "Exposition solaire", "Psoriasis guéri")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("dfac-p-ds1", "111-14", "signes", "Topographie de la dermatite séborrhéique", "multiple", 3,
    "Dermatite séborrhéique de l’adulte : zones atteintes ?",
    ["Sillons nasogéniens", "Conduits auditifs", "Région présternale", "Cuir chevelu"],
    ["Peau", "Visage"],
    "Topographie",
    "Plaques érythémato-squameuses grasses des zones séborrhéiques : sillons nasogéniens, sourcils, lisière du cuir chevelu, conduits auditifs, région présternale et interscapulaire ; chez le nourrisson, croûtes de lait. Une forme sévère ou résistante doit faire rechercher une infection par le VIH.",
    CEDEF, saisie=multiple("+Sillons nasogéniens", "+Conduits auditifs", "+Région présternale", "+Cuir chevelu", "Paumes et plantes", "Faces d’extension des genoux")))
C(Carte("dfac-p-ds2", "111-14", "maladies", "Dermatite séborrhéique sévère", "unique", 3,
    "Dermatite séborrhéique étendue et résistante : infection à rechercher ?",
    ["VIH"],
    ["Peau", "Immunité"],
    "Terrain",
    "Une dermatite séborrhéique sévère, étendue ou résistante au traitement doit faire rechercher une infection par le VIH ; elle est aussi fréquente au cours de la maladie de Parkinson.",
    CEDEF, saisie=unique("+VIH", "Hépatite A", "Syphilis secondaire", "Gale")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("dfac-n2-ros1", "111-12", "maladies", "Rosacée", "truefalse", 3,
    "Rosacée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Visage", "Peau"],
    "Diagnostic",
    "Érythème centro-facial, flushs, papulo-pustules sans comédons (différence avec l’acné) ; rhinophyma (nez hypertrophique bosselé aux orifices folliculaires dilatés) presque exclusivement chez l’homme ; contrairement à une idée reçue, l’alcool n’est pas la cause mais un simple facteur déclenchant des flushs.",
    CEDEF, saisie=vrai_faux("V Papulo-pustules sans comédons | Comédons nombreux", "V Rhinophyma surtout chez l’homme | Rhinophyma surtout chez la femme", "V Alcool : simple facteur déclenchant | Alcool : cause de la maladie")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("dfac-s2-ros1", "111-11", "prises-en-charge", "Rosacée", "truefalse", 2,
    "Rosacée, aspect et traitement : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Visage", "Rougeur"],
    "Diagnostic clinique",
    "Diagnostic clinique : bouffées vasomotrices, érythème permanent et télangiectasies centrofaciales, puis papules et pustules sans comédon ; elle évolue par stades. Traitement : éviction des facteurs déclenchants, métronidazole ou ivermectine topiques, cyclines orales si forme étendue ; les dermocorticoïdes sont contre-indiqués.",
    CEDEF, saisie=vrai_faux("V Pas de comédons | Comédons nombreux", "V Dermocorticoïdes contre-indiqués | Dermocorticoïdes en première intention", "V Cyclines si forme étendue | Isotrétinoïne d’emblée")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("dfac-u2-def1", "111-01", "maladies", "Définition de l’acné", "truefalse", 2,
    "Physiopathologie de l’acné : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Follicule", "Adolescent"],
    "Pilosébacé",
    "L’acné est une dermatose inflammatoire chronique du follicule pilosébacé, très fréquente, débutant à la puberté, prédominant sur les zones séborrhéiques (visage, haut du tronc). Mécanismes : hyperséborrhée androgéno-dépendante, hyperkératinisation infundibulaire (comédons ouverts et fermés), inflammation favorisée par Cutibacterium acnes.",
    CEDEF, saisie=vrai_faux("V Prédomine sur les zones séborrhéiques | Prédomine sur les membres", "V Hyperkératinisation infundibulaire | Hypokératinisation infundibulaire", "V Cutibacterium acnes favorise l’inflammation | Staphylococcus aureus en est l’agent causal")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("dfac-w2-ds1", "111-15", "maladies", "Dermatite séborrhéique", "truefalse", 2,
    "Dermatite séborrhéique, signes et traitement local : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Visage", "Squames"],
    "Sémiologie",
    "Dermatite séborrhéique : érythème squameux à squames grasses touchant symétriquement sourcils, glabelle, sillons nasogéniens, cuir chevelu, conduits auditifs, thorax ; favorisée par le stress, le VIH, la maladie de Parkinson (patient atteint d’une maladie de Parkinson). Évolution en poussée inflammatoire. Traitement : kétoconazole topique.",
    CEDEF, saisie=vrai_faux("V Squames grasses | Squames sèches nacrées", "V Favorisée par la maladie de Parkinson | Favorisée par l’hypothyroïdie", "V Kétoconazole topique | Corticoïde oral de fond")))
C(Carte("dfac-w2-gea1", "111-04", "scores", "Classification de l’acné", "truefalse", 3,
    "Évaluation de la sévérité d’une acné : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Comédons", "Visage"],
    "Échelle",
    "Sévérité de l’acné : par exemple avec l’échelle GEA (Global Acne Evaluation), grade 0 à 5, de « pas de lésion » à « très sévère », qui guide le traitement. On note aussi l’extension au tronc, les cicatrices et le retentissement psychologique.",
    CEDEF, saisie=vrai_faux("V GEA en grades 0 à 5 | GEA en grades 1 à 10", "V Extension au tronc à noter | Atteinte du tronc sans intérêt", "V Le grade guide le traitement | Le grade est sans effet sur le traitement")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("dfac-x2-dd1", "111-07", "maladies", "Diagnostics différentiels de l’acné", "multiple", 2,
    "Diagnostics différentiels de l’acné ?",
    ["Rosacée", "Folliculite", "Syphilis secondaire"],
    ["Peau", "Comédons"],
    "Différentiel",
    "L’absence de comédons doit faire douter du diagnostic d’acné : rosacée (télangiectasies, flushs, sans comédons), folliculites, dermatite périorale, syphilis secondaire, éruptions acnéiformes médicamenteuses.",
    CEDEF, saisie=multiple("+Rosacée", "+Folliculite", "+Syphilis secondaire", "Vitiligo", "Psoriasis unguéal")))
C(Carte("dfac-x2-for1", "111-06", "etiologies", "Acnés secondaires", "truefalse", 2,
    "Formes particulières d’acné : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Comédons"],
    "Causes",
    "Éruption acnéiforme médicamenteuse (corticoïdes, androgènes, anti-EGFR, lithium) : papulopustules monomorphes sans comédons. Acné exogène : cosmétiques gras, huiles minérales. Sous anti-EGFR, l’éruption acnéiforme est fréquente et relève d’un traitement symptomatique.",
    CEDEF, saisie=vrai_faux("V Médicamenteuse : sans comédons | Médicamenteuse : comédons abondants", "V Cosmétiques gras : acné exogène | Cosmétiques gras : sans rôle", "V Anti-EGFR : éruption fréquente | Anti-EGFR : éruption exceptionnelle")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("dfac-y2-ds1", "111-13", "mecanismes", "Dermatite séborrhéique", "truefalse", 2,
    "Dermatite séborrhéique, levure et évolution : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Visage"],
    "Mécanisme",
    "Dermatite séborrhéique : réaction inflammatoire anormale vis-à-vis de levures lipophiles commensales du genre Malassezia, ce qui explique l’efficacité des antifongiques. Favorisée par le stress, la saison froide, la maladie de Parkinson, le VIH (sérologie à proposer si forme sévère), l’alcool ; amélioration au soleil.",
    CEDEF, saisie=vrai_faux("V Malassezia | Candida", "V Amélioration au soleil | Aggravation au soleil", "V Forme sévère : sérologie VIH | Forme sévère : sérologie de Lyme")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("dfac-a3-tt1", "111-14", "medicaments", "Dermatite séborrhéique : traitement", "unique", 2,
    "Dermatite séborrhéique du visage : traitement de première intention ?",
    ["Kétoconazole local"],
    ["Squames", "Visage"],
    "Traitement",
    "Dermatite séborrhéique : plaques érythémato-squameuses grasses de topographie évocatrice (sillons nasogéniens, sourcils, lisière du cuir chevelu), croûtes de lait du nourrisson ; diagnostic clinique ; forme étendue ou résistante : rechercher le VIH ; traitement par antifongiques locaux (kétoconazole) et shampooings antifongiques.",
    CEDEF, saisie=unique("+Kétoconazole local", "Corticoïde oral au long cours", "Trétinoïne locale", "Antibiotique oral prolongé")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("dfac-b3-ros1", "111-12", "signes", "Rosacée : facteurs déclenchants des flushs", "truefalse", 2,
    "Rosacée : formes et traitements, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Visage", "Rougeur"],
    "Rosacée",
    "Rosacée : érythème centro-facial, flushs, papulo-pustules sans comédons, télangiectasies ; rhinophyma (nez hypertrophique bosselé aux orifices folliculaires dilatés) presque exclusivement chez l’homme ; atteinte oculaire (blépharite) ; l’alcool n’en est pas la cause, contrairement à une idée reçue, il déclenche seulement des flushs ; cyclines si forme papulo-pustuleuse étendue.",
    CEDEF, saisie=vrai_faux("V Pas de comédons | Comédons nombreux", "V Alcool : déclenche des flushs | Alcool : cause de la rosacée", "V Rhinophyma surtout masculin | Rhinophyma surtout féminin")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("dfac-c3-acne1", "111-03", "signes", "Acné : lésions rétentionnelles", "match", 2,
    "Lésion d’acné et description : appariez.",
    ["Appariement"],
    ["Acné", "Peau"],
    "Lésions",
    "Lésions rétentionnelles : comédon ouvert (point noir, bouchon de kératine oxydé), microkyste (comédon fermé : petites élevures blanches) ; inflammatoires : papules, pustules, nodules pouvant évoluer vers l’abcès ; l’absence de comédons doit faire douter du diagnostic ; pas de bilan hormonal, sauf signes d’hyperandrogénie chez la femme.",
    CEDEF, saisie=appariement(("Comédon ouvert", "Point noir oxydé"), ("Microkyste", "Élevure blanche"), ("Nodule", "Évolution vers l’abcès"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("dfac-e3-ds1", "111-15", "maladies", "Dermatite séborrhéique", "multiple", 2,
    "Dermatite séborrhéique : localisations typiques ?",
    ["Sillons nasogéniens", "Sourcils", "Lisière du cuir chevelu"],
    ["Visage", "Squames"],
    "Localisations",
    "Dermatite séborrhéique : plaques érythémateuses à squames grasses jaunâtres, localisées aux zones séborrhéiques : sillons nasogéniens, ailes du nez, sourcils, lisière du cuir chevelu, conduits auditifs, région présternale ; terrains : Parkinson, VIH, alcoolisme, stress ; traitement : antifongique azolé local (kétoconazole), dermocorticoïde faible en cure courte si poussée.",
    CEDEF, saisie=multiple("+Sillons nasogéniens", "+Sourcils", "+Lisière du cuir chevelu", "Faces d’extension des coudes", "Paumes des mains")))
C(Carte("dfac-e3-gea1", "111-04", "maladies", "Acné : formes", "match", 2,
    "Forme d’acné et lésions : appariez.",
    ["Appariement"],
    ["Visage", "Acné"],
    "Formes",
    "Classification clinique de l’acné : rétentionnelle (comédons ouverts et fermés, microkystes), inflammatoire superficielle (papules, pustules), inflammatoire profonde (nodules), mixte (la plus fréquente), formes graves (conglobata : nodules et abcès fistulisés ; fulminans : fièvre, ulcérations) ; échelle GEA de sévérité (0 à 5).",
    SFD, saisie=appariement(("Rétentionnelle", "Comédons et microkystes"), ("Inflammatoire superficielle", "Papules et pustules"), ("Conglobata", "Nodules fistulisés"), ("Fulminans", "Fièvre et ulcérations"))))
C(Carte("dfac-e3-rosa1", "111-07", "maladies", "Rosacée vs acné", "multiple", 2,
    "Rosacée : éléments la distinguant de l’acné ?",
    ["Absence de comédons", "Flushs", "Télangiectasies"],
    ["Visage", "Rougeur"],
    "Distinction",
    "Diagnostics différentiels de l’acné : rosacée (adulte de plus de 30 ans, érythème centrofacial, flushs, télangiectasies, papulopustules sans comédon, atteinte oculaire possible), folliculites (bactérienne, à Malassezia), dermatite péri-orale (corticoïdes locaux) ; acné : comédons, adolescent, zones séborrhéiques.",
    CEDEF, saisie=multiple("+Absence de comédons", "+Flushs", "+Télangiectasies", "Début à la puberté", "Comédons nombreux")))
C(Carte("dfac-e3-dd1", "111-16", "maladies", "Dermatoses faciales", "match", 2,
    "Dermatose du visage et signe distinctif : appariez.",
    ["Appariement"],
    ["Visage", "Peau"],
    "Signes",
    "Diagnostics différentiels des dermatoses faciales : lupus aigu (vespertilio en ailes de papillon épargnant les sillons nasogéniens), dermatite séborrhéique (squames grasses des sillons), rosacée (flushs, télangiectasies), dermatomyosite (érythème liliacé des paupières), eczéma de contact (vésicules, prurit, topographie de l’allergène).",
    CEDEF, saisie=appariement(("Lupus aigu", "Vespertilio épargnant les sillons"), ("Dermatomyosite", "Érythème liliacé des paupières"), ("Dermatite séborrhéique", "Squames grasses des sillons"), ("Eczéma de contact", "Vésicules prurigineuses"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("dfac-f3-ds1", "111-14", "maladies", "Dermatite séborrhéique du nourrisson", "unique", 2,
    "Nourrisson : squames jaunâtres et grasses du cuir chevelu, quel nom ?",
    ["Croûtes de lait"],
    ["Nourrisson", "Cuir chevelu"],
    "Diagnostic",
    "Dermatite séborrhéique : plaques érythémato-squameuses à squames grasses des zones séborrhéiques (sillons nasogéniens, sourcils, lisière du cuir chevelu, conduits auditifs, région présternale) ; rôle de Malassezia ; nourrisson : croûtes de lait (cuir chevelu), atteinte des plis ; formes sévères : VIH, Parkinson, alcool ; traitement : antifongiques locaux (kétoconazole).",
    CEDEF, saisie=unique("+Croûtes de lait", "Teigne", "Psoriasis du cuir chevelu", "Impétigo")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("dfac-g3-ros1", "111-12", "prises-en-charge", "Rosacée : traitements locaux", "multiple", 2,
    "Rosacée papulo-pustuleuse légère : traitements locaux ?",
    ["Ivermectine crème", "Métronidazole gel", "Acide azélaïque"],
    ["Visage", "Rougeur"],
    "Local",
    "Rosacée : formes érythémato-télangiectasique (laser, brimonidine), papulo-pustuleuse (local : métronidazole, ivermectine, acide azélaïque ; étendue : doxycycline), rhinophyma (chirurgie, laser) ; éviter les dermocorticoïdes (aggravation, rosacée stéroïdienne) ; photoprotection.",
    SFD, saisie=multiple("+Ivermectine crème", "+Métronidazole gel", "+Acide azélaïque", "Dermocorticoïde fort", "Peroxyde de benzoyle concentré")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("dfac-j3-ds1", "111-15", "signes", "Dermatite séborrhéique", "multiple", 2,
    "Dermatite séborrhéique du visage : localisations typiques ?",
    ["Sillons nasogéniens", "Glabelle", "Région présternale"],
    ["Visage", "Squames"],
    "Séborrhéique",
    "Érythème squameux à squames grasses touchant symétriquement sourcils, glabelle, sillons nasogéniens, cuir chevelu, conduits auditifs, région présternale, localisées aux zones séborrhéiques ; évolution en poussée inflammatoire ; fréquente chez un patient atteint d’une maladie de Parkinson ou du VIH ; traitement : antifongique local, dermocorticoïdes faibles en cure courte en traitement d’attaque.",
    CEDEF, saisie=multiple("+Sillons nasogéniens", "+Glabelle", "+Région présternale", "Paumes des mains", "Plantes des pieds")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("dfac-l3-ds1", "111-14", "maladies", "Dermatite séborrhéique", "truefalse", 2,
    "Squames grasses du visage et terrain évocateur : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Visage", "Squames"],
    "Séborrhéique",
    "Dermatite séborrhéique : plaques érythémateuses recouvertes de squames grasses jaunâtres, topographie évocatrice (sillons nasogéniens, sourcils, lisière du cuir chevelu, région présternale) ; fréquente au cours de la maladie de Parkinson ; une forme sévère ou résistante au traitement doit faire rechercher une infection par le VIH ; traitement par antifongiques locaux (kétoconazole), shampooings antifongiques ; pas de corticoïdes prolongés.",
    CEDEF, saisie=vrai_faux("V Squames grasses jaunâtres | Squames sèches argentées", "V Forme sévère : rechercher le VIH | Forme sévère : rechercher un diabète", "F Corticoïdes au long cours | Antifongiques locaux")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("dfac-n3-ros1", "111-12", "signes", "Rosacée : formes cliniques", "match", 2,
    "Associer chaque forme de rosacée à son aspect",
    ["Appariement"],
    ["Visage", "Rougeur"],
    "Rosacée",
    "Rosacée : érythème centro-facial permanent avec flushs et télangiectasies (forme érythémato-télangiectasique), papules et pustules sans comédons (forme papulo-pustuleuse), rhinophyma (hypertrophie fibreuse du nez, aspect bosselé aux orifices folliculaires dilatés, presque exclusivement chez l’homme), atteinte oculaire (blépharite, conjonctivite) ; traitement local, cyclines orales si besoin.",
    CEDEF, saisie=appariement(("Érythème centro-facial et flushs", "Érythémato-télangiectasique"), ("Papulo-pustules sans comédon", "Papulo-pustuleuse"), ("Nez hypertrophique bosselé", "Rhinophyma"), ("Blépharite, yeux secs", "Oculaire"))))
C(Carte("dfac-n3-ds1", "111-15", "signes", "Dermatite séborrhéique", "truefalse", 2,
    "Dermatite séborrhéique du visage : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Visage", "Squames"],
    "Reconnaître",
    "Érythème squameux à squames grasses touchant symétriquement sourcils, sillons nasogéniens, lisière du cuir chevelu, conduits auditifs, région présternale ; évolution en poussée inflammatoire ; plus fréquente en cas de maladie de Parkinson ou de VIH ; traitement par antifongiques locaux (kétoconazole, ciclopiroxolamine), dermocorticoïdes faibles en cure courte en traitement d’attaque.",
    CEDEF, saisie=vrai_faux("V Squames grasses | Squames sèches nacrées", "V Plus fréquente si Parkinson | Moins fréquente si Parkinson", "F Traitement par antibiotique local | Traitement par antifongique local")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-111-01", "111-03", "signes", "Acné", "unique", 4,
    "Acné inflammatoire : lésions élémentaires ?",
    ["Papules et pustules"],
    ["Sébum", "Visage et dos"],
    "Sémiologie",
    "Rétention : comédons ouverts et fermés ; inflammation : papules, pustules, nodules.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Papules et pustules", "Bulles et croûtes", "Vésicules", "Plaques lichénifiées")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-111-02", "111-03", "maladies", "Acné induite", "unique", 6,
    "Papules identiques du tronc, sans comédon, après corticoïdes : quel diagnostic ?",
    ["Acné médicamenteuse"],
    ["Début brutal", "Lésions au même stade"],
    "Repère",
    "Corticoïdes, androgènes, lithium, anti-EGFR : éruption monomorphe.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Acné médicamenteuse", "Rosacée", "Psoriasis en gouttes", "Varicelle")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-111-03", "111-10", "prises-en-charge", "Acné", "unique", 7,
    "Sous isotrétinoïne : quel geste esthétique est à proscrire ?",
    ["Épilation à la cire"],
    ["Peau fragile", "Jusqu’à 6 mois après l’arrêt"],
    "Prise en charge",
    "La dermabrasion et les lasers sont aussi à différer.",
    ("SFD · Recommandations de prise en charge de l’acné (2015) et ANSM, programme de prévention des grossesses sous isotrétinoïne", "https://www.sfdermato.org"), saisie=unique("+Épilation à la cire", "Coupe de cheveux", "Vernis à ongles", "Massage du cuir chevelu")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-111-04", "111-05", "maladies", "Acné", "unique", 7,
    "Adolescente triturant sans cesse ses rares boutons : quelle forme d’acné ?",
    ["Acné excoriée"],
    ["Croûtes linéaires", "Cicatrices"],
    "Diagnostic",
    "Souffrance psychique à rechercher.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Acné excoriée", "Acné conglobata", "Acné fulminans", "Acné chlorique")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-111-05", "111-01", "signes", "Acné", "unique", 7,
    "Acné : comment nomme-t-on un point noir ?",
    ["Comédon ouvert"],
    ["Kératine oxydée", "Lésion rétentionnelle"],
    "Sémiologie",
    "Comédon fermé : point blanc.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Comédon ouvert", "Microkyste", "Pustule", "Nodule")))
C(Carte("v70-111-06", "111-01", "mecanismes", "Acné", "unique", 7,
    "Acné : quelle hormone stimule la glande sébacée ?",
    ["Dihydrotestostérone"],
    ["5-alpha-réductase", "Puberté"],
    "Biologie",
    "Castrat : pas d’acné.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Dihydrotestostérone", "Progestérone naturelle", "Insuline seule", "Œstradiol")))
C(Carte("v70-111-07", "111-03", "signes", "Acné", "unique", 7,
    "Acné ulcérée avec fièvre et arthralgies : quelle forme ?",
    ["Fulminans"],
    ["Garçon adolescent", "Hyperleucocytose"],
    "Sémiologie",
    "Corticoïde avant l’isotrétinoïne.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Fulminans", "Conglobata", "Néonatale", "Excoriée")))
C(Carte("v70-111-08", "111-03", "signes", "Acné", "unique", 7,
    "Acné de la femme adulte : quelle zone du visage prédomine ?",
    ["Mandibule"],
    ["Lésions inflammatoires profondes", "Poussée prémenstruelle"],
    "Sémiologie",
    "Hyperandrogénie si autres signes.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Mandibule", "Tempes", "Paupières", "Nez")))
C(Carte("v70-111-09", "111-03", "signes", "Acné", "unique", 7,
    "Acné excoriée : quelle lésion domine ?",
    ["Croûtes de grattage"],
    ["Jeune femme, manipulation compulsive", "Peu d’acné vraie"],
    "Sémiologie",
    "Composante anxieuse.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Croûtes de grattage", "Kystes", "Points noirs", "Pustules intactes")))
C(Carte("v70-111-10", "111-11", "mecanismes", "Rosacée", "unique", 7,
    "Rosacée : quel acarien cutané y prolifère ?",
    ["Demodex"],
    ["Follicules du visage", "Cible de l’ivermectine"],
    "Mécanisme",
    "Aussi sur les cils.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Demodex", "Sarcoptes", "Dermatophagoides", "Trombicula")))
C(Carte("v70-111-11", "111-11", "signes", "Rosacée", "unique", 7,
    "Rosacée : quelle complication du nez chez l’homme ?",
    ["Rhinophyma"],
    ["Hypertrophie sébacée", "Peau épaissie"],
    "Sémiologie",
    "Laser ou chirurgie.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Rhinophyma", "Perforation de la cloison", "Nez en selle", "Lupus pernio")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-111-12", "111-05", "etiologies", "Acné", "unique", 7,
    "Acné soudaine et monomorphe du tronc : quel médicament en cause ?",
    ["Corticoïde"],
    ["Lithium, androgènes, anti-EGFR aussi", "Pas de comédon"],
    "Étiologie",
    "Régresse à l’arrêt.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Corticoïde", "Paracétamol", "Metformine", "Aspirine")))
C(Carte("v70-111-13", "111-07", "signes", "Acné", "unique", 7,
    "Papules autour de la bouche après dermocorticoïde : quel diagnostic ?",
    ["Dermatite périorale"],
    ["Liseré respecté près des lèvres", "Femme jeune"],
    "Sémiologie",
    "Arrêt du corticoïde.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Dermatite périorale", "Impétigo", "Herpès", "Perlèche")))
C(Carte("v70-111-14", "111-08", "medicaments", "Acné", "unique", 7,
    "Acné inflammatoire : pourquoi ne pas donner un antibiotique local seul ?",
    ["Résistance de C. acnes"],
    ["Associer du peroxyde de benzoyle", "Érythromycine"],
    "Antibiothérapie",
    "Jamais avec un antibiotique oral.",
    ("SFD · Recommandations de prise en charge de l’acné (2015) et ANSM, programme de prévention des grossesses sous isotrétinoïne", "https://www.sfdermato.org"), saisie=unique("+Résistance de C. acnes", "Coût", "Atrophie", "Photosensibilité")))
C(Carte("v70-111-15", "111-08", "medicaments", "Acné", "unique", 7,
    "Isotrétinoïne : quelle dose cumulée viser ?",
    ["120 à 150 mg/kg"],
    ["Éviter les rechutes", "0,5 mg/kg/j au départ"],
    "Quantité",
    "Durée : 6 à 9 mois.",
    ("SFD · Recommandations de prise en charge de l’acné (2015) et ANSM, programme de prévention des grossesses sous isotrétinoïne", "https://www.sfdermato.org"), saisie=unique("+120 à 150 mg/kg", "1 à 2 mg/kg", "500 à 600 mg/kg", "10 à 15 mg/kg")))
C(Carte("v70-111-16", "111-09", "sante-publique", "Acné", "unique", 7,
    "Isotrétinoïne chez la femme : quel délai entre test de grossesse et ordonnance ?",
    ["3 jours"],
    ["Test plasmatique mensuel", "Délivrance sous 7 jours"],
    "Échéance",
    "Test encore un mois après l’arrêt.",
    ("ANSM · Isotrétinoïne orale : conditions de prescription et de délivrance", "https://ansm.sante.fr"), saisie=unique("+3 jours", "15 jours", "3 mois", "6 mois")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-111-17", "111-13", "medicaments", "Dermatite séborrhéique", "unique", 7,
    "Squames grasses des sourcils et du nez : quel traitement local ?",
    ["Kétoconazole topique"],
    ["Ciclopirox possible", "Entretien hebdomadaire"],
    "Repère",
    "Chronique, poussées au stress.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Kétoconazole topique", "Aciclovir crème", "Dermocorticoïde très fort", "Mupirocine")))
C(Carte("v71-111-01", "111-08", "medicaments", "Isotrétinoïne et grossesse", "unique", 5,
    "Isotrétinoïne chez une femme : à quel rythme refaire le test de grossesse ?",
    ["Tous les mois"],
    ["Contraception efficace obligatoire", "Tératogène"],
    "Rythme",
    "Test avant chaque prescription mensuelle, dans les 3 jours précédents, et un mois après l’arrêt. Contraception de 1 mois avant à 1 mois après.",
    ("ANSM, 2024", "https://ansm.sante.fr/"), saisie=unique("+Tous les mois", "Tous les 6 mois", "Une fois par an", "Toutes les 2 semaines")))
C(Carte("v71-111-02", "111-08", "seuils", "Isotrétinoïne : ordonnance", "unique", 8,
    "Isotrétinoïne chez une femme en âge de procréer : combien de temps l’ordonnance est-elle valable ?",
    ["7 jours"],
    ["Test de grossesse négatif", "Carnet-patiente"],
    "Délai",
    "La délivrance se fait dans les 7 jours qui suivent la prescription, pour un mois de traitement, avec un test de grossesse récent.",
    ("SFD · Recommandations de prise en charge de l’acné (2015) et ANSM, programme de prévention des grossesses sous isotrétinoïne", "https://www.sfdermato.org"), saisie=unique("+7 jours", "24 heures", "1 mois", "3 mois")))
C(Carte("v71-111-03", "111-03", "maladies", "Boutons tous pareils", "unique", 4,
    "Quelle acné donne des papules toutes au même stade ?",
    ["Acné médicamenteuse"],
    ["Corticoïdes, lithium", "Pas de comédon"],
    "Acné",
    "Elle cède à l’arrêt du produit.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Acné médicamenteuse", "Acné polymorphe juvénile", "Acné conglobata", "Rosacée")))
C(Carte("v71-111-04", "111-03", "maladies", "Boutons grattés", "unique", 4,
    "Quelle acné laisse surtout des croûtes et des cicatrices de grattage ?",
    ["Acné excoriée"],
    ["Jeune femme", "Anxiété"],
    "Acné",
    "Le soutien psychologique compte autant que la crème.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Acné excoriée", "Acné fulminans", "Acné nodulaire", "Acné rétentionnelle")))
C(Carte("v71-111-05", "111-03", "complications", "Acné et fièvre", "unique", 6,
    "Quelle acné impose une hospitalisation pour fièvre et ulcères ?",
    ["Acné fulminans"],
    ["Garçon, arthralgies", "Corticoïdes d’abord"],
    "Acné",
    "L’isotrétinoïne à forte dose peut la déclencher.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Acné fulminans", "Acné excoriée", "Acné rétentionnelle", "Acné du nourrisson")))
C(Carte("v71-111-06", "111-09", "medicaments", "Contraception de l’isotrétinoïne", "unique", 4,
    "Combien de temps poursuit-on la contraception après l’isotrétinoïne ?",
    ["1 mois"],
    ["Commencée un mois avant", "Tératogène"],
    "Durée",
    "Un dernier test de grossesse se fait un mois après l’arrêt.",
    ("ANSM · Isotrétinoïne orale : conditions de prescription et de délivrance", "https://ansm.sante.fr"), saisie=unique("+1 mois", "1 jour", "1 semaine", "2 ans")))
C(Carte("v71-111-07", "111-09", "medicaments", "Ordonnance limitée", "unique", 5,
    "Quelle durée maximale a une ordonnance d’isotrétinoïne chez une femme ?",
    ["1 mois"],
    ["Test mensuel", "Délivrance sous 7 jours"],
    "Durée",
    "Le carnet-patiente est présenté au pharmacien.",
    ("ANSM · Isotrétinoïne orale : conditions de prescription et de délivrance", "https://ansm.sante.fr"), saisie=unique("+1 mois", "3 jours", "6 mois", "1 an")))
C(Carte("v71-111-08", "111-03", "maladies", "Ongles et boutons", "unique", 4,
    "Quelle acné traite-t-on aussi par un soutien psychologique ?",
    ["Acné excoriée"],
    ["Femme jeune", "Peu de comédons"],
    "Forme",
    "Le geste de gratter entretient les lésions plus que l’acné elle-même.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Acné excoriée", "Acné néonatale", "Acné conglobata", "Acné chimique")))
C(Carte("v71-111-09", "111-09", "seuils", "Un test très récent", "unique", 2,
    "Avant chaque ordonnance de rétinoïde oral : quelle ancienneté maximale pour l’hCG ?",
    ["3 jours"],
    ["Femme en âge de procréer", "Carnet de suivi"],
    "Délai",
    "Le test est noté sur le carnet, puis refait chaque mois.",
    ("ANSM · Isotrétinoïne orale : conditions de prescription et de délivrance", "https://ansm.sante.fr"), saisie=unique("+3 jours", "10 jours", "1 mois", "6 semaines")))
C(Carte("v71-111-10", "111-11", "signes", "L’élément qui manque", "unique", 1,
    "Papules et pustules du visage : qu’est-ce qui fait préférer une rosacée ?",
    ["Absence de comédons"],
    ["Érythème et télangiectasies", "Âge mûr"],
    "Argument",
    "L’érythème permanent et les bouffées complètent le tableau.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Absence de comédons", "Présence de pustules", "Atteinte du visage", "Peau grasse")))
C(Carte("v71-111-11", "111-11", "sante-publique", "L’âge des joues rouges", "unique", 1,
    "Couperose et papulopustules : quelle tranche d’âge est la plus touchée ?",
    ["Adulte de 30 à 50 ans"],
    ["Peau claire", "Femmes plus souvent"],
    "Terrain",
    "Les phototypes clairs sont les plus touchés.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Adulte de 30 à 50 ans", "Adolescent de 12 à 18 ans", "Nourrisson de moins d’un an", "Sujet de plus de 80 ans")))
C(Carte("v71-111-12", "111-11", "medicaments", "Une crème sur les joues", "unique", 1,
    "Avant la doxycycline orale, quels topiques essayer dans la rosacée ?",
    ["Ivermectine ou métronidazole"],
    ["Une fois par jour", "Pas de dermocorticoïde"],
    "Topiques",
    "Les dermocorticoïdes aggravent la maladie.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Ivermectine ou métronidazole", "Bétaméthasone ou clobétasol", "Kétoconazole ou terbinafine", "Acide salicylique ou urée")))
C(Carte("v71-111-13", "111-11", "germes", "Un hôte des follicules", "unique", 2,
    "Quel parasite microscopique des follicules abonde dans la rosacée ?",
    ["Demodex"],
    ["Cible de l’ivermectine", "Blépharite associée"],
    "Parasite",
    "Sa prolifération entretient l’inflammation, sans contagion.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Demodex", "Sarcoptes scabiei", "Malassezia", "Dermatophagoides")))
C(Carte("v71-111-14", "111-11", "complications", "Un nez qui s’épaissit", "unique", 1,
    "Nez épais, bosselé, aux pores dilatés : quel nom ?",
    ["Rhinophyma"],
    ["Glandes sébacées hypertrophiées", "Homme surtout"],
    "Nom",
    "Le laser ou la chirurgie remodèlent le nez.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Rhinophyma", "Lupus pernio", "Rhinosclérome", "Carcinome basocellulaire")))
C(Carte("v71-111-15", "111-05", "maladies", "Les ongles plus que les boutons", "unique", 2,
    "Grattage compulsif de petites lésions du visage : quelle forme d’acné ?",
    ["Acné excoriée"],
    ["Jeune femme surtout", "Terrain anxieux"],
    "Forme",
    "La prise en charge psychologique compte autant que le traitement local.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Acné excoriée", "Acné fulminans", "Acné conglobata", "Acné chlorique")))
C(Carte("v71-111-16", "111-05", "medicaments", "Toutes au même stade", "unique", 1,
    "Papulopustules identiques, sans comédon : quel traitement suspecter ?",
    ["Corticoïde"],
    ["Début en quelques semaines", "Tronc surtout"],
    "Traitement",
    "L’éruption régresse après l’arrêt.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Corticoïde", "Amoxicilline", "Paracétamol", "Metformine")))
C(Carte("v71-111-17", "111-15", "maladies", "Des squames grasses", "unique", 1,
    "Rougeurs et squames grasses de la barbe et des sillons du nez : quel diagnostic ?",
    ["Dermatite séborrhéique"],
    ["Malassezia", "Aggravée par le stress"],
    "Diagnostic",
    "Une forme profuse doit faire proposer un dépistage du VIH.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Dermatite séborrhéique", "Rosacée", "Lupus cutané", "Couperose")))
C(Carte("v71-111-18", "111-15", "medicaments", "Cibler une levure", "unique", 1,
    "Plaques squameuses du visage dues à Malassezia : quel traitement local débuter ?",
    ["Antifongique azolé local"],
    ["Kétoconazole", "Gel moussant"],
    "Traitement",
    "L’entretien prévient les rechutes, fréquentes.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Antifongique azolé local", "Antibiotique macrolide local", "Antiviral local", "Rétinoïde local")))
C(Carte("v71-111-19", "111-15", "medicaments", "Quelques jours, pas plus", "unique", 2,
    "Visage très rouge malgré le kétoconazole : quel complément sur quelques jours ?",
    ["Dermocorticoïde faible"],
    ["Désonide", "Cure courte"],
    "Complément",
    "Un usage prolongé expose à la couperose et à l’atrophie.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Dermocorticoïde faible", "Isotrétinoïne orale", "Antibiotique oral", "Dermocorticoïde très fort")))
C(Carte("v71-111-20", "111-06", "signes", "Des boutons de bon augure", "unique", 3,
    "Cétuximab : que traduit souvent une éruption acnéiforme marquée ?",
    ["Meilleure efficacité"],
    ["Traiter sans arrêter", "Cyclines, émollients"],
    "Signification",
    "On la traite sans arrêter le produit.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Meilleure efficacité", "Allergie grave", "Surdosage mortel", "Progression tumorale")))
C(Carte("v71-111-21", "111-01", "sante-publique", "Une question de cour de récréation", "unique", 1,
    "Quelle part des 12-18 ans connaît l’acné ?",
    ["≈ 80 %"],
    ["Régresse souvent avant 25 ans", "Formes sévères minoritaires"],
    "Fréquence",
    "Les formes sévères représentent environ un cas sur six.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+≈ 80 %", "≈ 5 %", "≈ 20 %", "≈ 40 %")))
C(Carte("v71-111-22", "111-01", "signes", "Un bouchon noirci", "unique", 1,
    "Bouchon de kératine oxydée à l’air : quelle lésion d’acné ?",
    ["Comédon ouvert"],
    ["1 à 3 mm", "Nez et joues"],
    "Lésion",
    "La couleur vient de l’oxydation, pas de la saleté.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Comédon ouvert", "Microkyste", "Pustule", "Nodule")))
C(Carte("v71-111-23", "111-01", "mecanismes", "La glande sous influence", "unique", 3,
    "5-alpha-réductase cutanée : quelle hormone active produit-elle ?",
    ["Dihydrotestostérone"],
    ["Récepteur des androgènes", "Sébum abondant"],
    "Hormone",
    "Les récepteurs de la glande sébacée y sont plus sensibles chez l’acnéique.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Dihydrotestostérone", "Œstradiol", "Cortisol", "Progestérone")))
C(Carte("v71-111-24", "111-10", "medicaments", "La peau qui s’arrache", "unique", 6,
    "Traitement oral d’une acné sévère et esthéticienne : quel soin refuser ?",
    ["L’épilation à la cire"],
    ["Isotrétinoïne", "Fragilité cutanée"],
    "Soin",
    "Le délai se prolonge six mois après l’arrêt, comme pour le laser et la dermabrasion.",
    ("SFD · Recommandations de prise en charge de l’acné (2015) et ANSM, programme de prévention des grossesses sous isotrétinoïne", "https://www.sfdermato.org"), saisie=unique("+L’épilation à la cire", "Le vernis à ongles", "Le maquillage non comédogène", "La manucure")))
C(Carte("v71-111-25", "111-08", "seuils", "Un feu vert très court", "unique", 8,
    "Rétinoïde oral et prévention de la grossesse : quelle validité pour l’ordonnance ?",
    ["7 jours"],
    ["Test dans les 3 jours avant", "Carnet patiente"],
    "Validité",
    "Passé ce délai, il faut un nouveau test et une nouvelle prescription.",
    ("SFD · Recommandations de prise en charge de l’acné (2015) et ANSM, programme de prévention des grossesses sous isotrétinoïne", "https://www.sfdermato.org"), saisie=unique("+7 jours", "3 jours", "30 jours", "3 mois")))
C(Carte("v71-111-26", "111-03", "signes", "Le bas du visage", "unique", 7,
    "Nodules douloureux à 35 ans, poussées prémenstruelles : où siègent-ils surtout ?",
    ["Mandibule"],
    ["Rechutes fréquentes", "Tiers inférieur du visage"],
    "Siège",
    "Cette topographie n’impose pas de bilan hormonal à elle seule.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Mandibule", "Tempes", "Paupières", "Arête du nez")))
C(Carte("v71-111-27", "111-03", "signes", "Des ongles trop actifs", "unique", 6,
    "Jeune femme qui triture ses boutons : que voit-on à la place des comédons ?",
    ["Croûtes de grattage"],
    ["Miroir grossissant", "Anxiété"],
    "Lésions",
    "Une souffrance psychique est à chercher.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Croûtes de grattage", "Bulles tendues", "Squames blanches", "Placards lichénifiés")))
C(Carte("v71-111-28", "111-14", "signes", "Bien au-delà des ailes du nez", "unique", 5,
    "Dermatite séborrhéique liée au VIH : quelle présentation ?",
    ["Étendue et sévère"],
    ["Visage, tronc et plis", "Résistance aux soins"],
    "Présentation",
    "Un test de dépistage est alors proposé.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Étendue et sévère", "Limitée au cuir chevelu", "Bulleuse", "Unilatérale")))
C(Carte("v71-111-29", "111-12", "complications", "Du sable dans les yeux", "unique", 6,
    "Rosacée avec yeux irrités et rouges : quelle atteinte des paupières chercher ?",
    ["Blépharite"],
    ["Chalazions, sécheresse", "Hygiène des paupières"],
    "Atteinte",
    "Une kératite est la complication à redouter.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Dermatologie, item 111 Dermatoses faciales", "https://www.sfdermato.org"), saisie=unique("+Blépharite", "Ptosis", "Xanthélasma", "Entropion congénital")))
