"""Item 345 · Malaise grave du nourrisson et mort inattendue du nourrisson."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

HAS = ("HAS · Prise en charge en cas de mort inattendue du nourrisson (moins de 2 ans), recommandations (2007)", "https://www.has-sante.fr")
SFP = ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 345", "https://www.sfpediatrie.com")

LOT = Lot(items=[345], theme={345: "ped"}, icone={345: "child"}, etiquette={345: "Malaise et mort inattendue du nourrisson"})
C = LOT.cartes.append

C(Carte("mgn-min-definition", "345-01", "maladies", "Définition de la mort inattendue du nourrisson", "single", 1,
    "Définition de la mort inattendue du nourrisson ?",
    ["Décès brutal imprévisible avant 2 ans"],
    ["2 ans", "Inexpliquée"],
    "Inattendue",
    "Mort inattendue du nourrisson (MIN) : décès survenant brutalement chez un enfant de moins de 2 ans (de 1 mois à 1 an le plus souvent) alors que rien dans ses antécédents connus ni dans l’histoire des faits ne le laissait prévoir. La mort subite du nourrisson (MSN) est une MIN qui reste inexpliquée après une enquête complète (autopsie, examen des lieux, revue de l’histoire).",
    HAS, saisie=unique("+Décès brutal imprévisible avant 2 ans", "Décès avant 28 jours de vie", "Décès inexpliqué après autopsie seulement", "Décès d’un nourrisson malade chronique")))
C(Carte("mgn-min-fdr", "345-02", "etiologies", "Facteurs de risque de mort inattendue", "multi", 1,
    "Facteurs de risque de mort inattendue du nourrisson ?",
    ["Couchage sur le ventre"],
    ["Position de sommeil", "Exposition passive"],
    "Position",
    "Environ 250 à 350 MIN par an en France, pic entre 2 et 4 mois, prédominance masculine, en hiver. Facteurs de risque : couchage en décubitus ventral ou latéral, partage du lit (cosleeping), literie molle (oreiller, couette, tour de lit, peluches), surchauffe, tabagisme maternel pendant la grossesse ou passif, prématurité et petit poids de naissance, mère jeune, précarité, absence d’allaitement. La campagne « couché sur le dos » a réduit la MSN de plus de 75 %.",
    HAS, saisie=multiple("+Couchage sur le ventre", "+Partage du lit parental", "+Tabagisme maternel", "+Prématurité", "Allaitement maternel", "Couchage sur le dos")))
C(Carte("mgn-min-causes", "345-03", "etiologies", "Causes de mort inattendue", "multi", 2,
    "Causes fréquentes retrouvées après une mort inattendue du nourrisson ?",
    ["Infection"],
    ["Environnement du sommeil", "Lésions à rechercher"],
    "Enquête",
    "Une cause est retrouvée dans environ la moitié des cas : infections (respiratoires, méningite, sepsis), accidents de couchage (asphyxie, confinement), maltraitance (syndrome du bébé secoué, étouffement), causes cardiaques (troubles du rythme, QT long), métaboliques (déficit de bêta-oxydation des acides gras), neurologiques, malformatives. Les autres restent des morts subites inexpliquées. D’où l’obligation d’adresser tout enfant décédé à un centre de référence MIN, avec autopsie proposée systématiquement.",
    HAS, saisie=multiple("+Infection", "+Accident de couchage", "+Maltraitance", "+Trouble du rythme cardiaque", "Allergie aux protéines du lait", "Excès de lait maternel")))
C(Carte("mgn-malaise-definition", "345-04", "maladies", "Définition du malaise grave", "single", 2,
    "Définition du malaise grave du nourrisson ?",
    ["Événement brutal inquiétant pour l’entourage"],
    ["Entourage", "Tonus"],
    "Témoin",
    "Malaise grave du nourrisson : événement brutal et inattendu qui inquiète l’entourage, associant de façon variable une modification du tonus (hypotonie ou hypertonie), de la coloration (pâleur, cyanose), de la respiration (apnée, pause) et de la conscience, parfois résolutif à l’arrivée des soins. Équivalent anglo-saxon : ALTE, remplacé en 2016 par BRUE (événement bref résolutif inexpliqué, avec critères de bas risque).",
    SFP, saisie=unique("+Événement brutal inquiétant pour l’entourage", "Convulsion fébrile de plus de 15 minutes", "Apnée de plus de 20 secondes au sommeil", "Perte de connaissance d’origine cardiaque prouvée")))
C(Carte("mgn-identifier", "345-05", "signes", "Reconnaître un malaise", "multi", 2,
    "Éléments évocateurs d’un malaise grave du nourrisson ?",
    ["Hypotonie brutale"],
    ["Coloration", "Respiration"],
    "Tonus, teint, souffle",
    "Identifier un malaise : interrogatoire précis du témoin (circonstances, horaire par rapport au repas, position, sommeil ou éveil, durée, mesures prises), modification du tonus (hypotonie, raideur), de la coloration (pâleur, cyanose, marbrures), de la respiration (apnée, pauses) et de la réactivité. Diagnostics différentiels : régurgitation banale, hoquet, respiration périodique physiologique du nouveau-né, spasme du sanglot.",
    SFP, saisie=multiple("+Hypotonie brutale", "+Cyanose ou pâleur", "+Apnée", "+Absence de réactivité", "Hoquet isolé", "Éternuements")))
C(Carte("mgn-urgence", "345-06", "complications", "Signes de gravité d’un malaise", "multi", 2,
    "Situations imposant une prise en charge urgente après un malaise du nourrisson ?",
    ["Âge inférieur à 1 mois"],
    ["Histoire du malaise", "Anomalie de l’examen"],
    "Hospitaliser",
    "Tout malaise grave justifie une hospitalisation, surtout si : âge inférieur à 1 mois ou prématurité, malaise ayant nécessité une stimulation vigoureuse ou une réanimation, récidive, anomalie de l’examen (fièvre, troubles hémodynamiques, détresse respiratoire, troubles neurologiques, bombement de la fontanelle), signes de maltraitance (ecchymoses, lésions du frein de langue, hémorragies rétiniennes). Urgences : sepsis, méningite, hématome sous-dural, trouble du rythme, hypoglycémie.",
    SFP, saisie=multiple("+Âge inférieur à 1 mois", "+Réanimation nécessaire", "+Récidive", "+Ecchymose chez un nourrisson qui ne se déplace pas", "Régurgitation après le biberon", "Hoquet bref")))
C(Carte("mgn-enquete", "345-07", "biologie", "Enquête étiologique du malaise", "sort", 3,
    "Examen de première intention ou orienté par le contexte ?",
    ["Glycémie capillaire : première intention"],
    ["ECG", "Glycémie"],
    "Bilan initial",
    "Bilan de première intention : glycémie capillaire, ECG (QT long, troubles du rythme), hémogramme, CRP, ionogramme et calcémie, gaz du sang et lactates, examen clinique complet avec fond d’œil si suspicion de maltraitance. Examens orientés : ponction lombaire (fièvre, signes neurologiques), imagerie cérébrale (suspicion de bébé secoué), EEG (convulsion), pH-métrie (reflux), polygraphie du sommeil, bilan métabolique, toxiques.",
    SFP, saisie=tri("Première intention", "Selon le contexte", a=["Glycémie capillaire", "ECG", "Hémogramme et CRP"], b=["Ponction lombaire", "Scanner cérébral", "EEG"])))
C(Carte("mgn-prevention", "345-08", "prises-en-charge", "Prévention de la mort inattendue", "truefalse", 1,
    "Vrai ou faux sur la prévention de la mort inattendue du nourrisson ?",
    ["Couchage sur le dos"],
    ["Turbulette", "Chambre parentale"],
    "Sur le dos",
    "Conseils : coucher le nourrisson sur le dos, sur un matelas ferme, dans un lit à barreaux, sans oreiller, couette, tour de lit ni peluche, en turbulette ; dans la chambre des parents les 6 premiers mois mais dans son propre lit (pas de partage du lit) ; température de la chambre 18 à 20 °C ; pas de tabagisme ; favoriser l’allaitement. La sucette au coucher est un facteur protecteur. Le couchage sur le côté n’est pas recommandé.",
    HAS, saisie=vrai_faux("V Coucher sur le dos dans une turbulette | Coucher sur le ventre dans une turbulette", "V Dormir dans la chambre parentale, dans son propre lit | Dormir dans le lit des parents", "F Coucher sur le côté pour éviter les fausses routes", "F Un tour de lit protège le nourrisson | Le lit ne contient ni tour de lit ni oreiller")))

# --- variantes 2026-12 ---
C(Carte("mgn-w-urg", "345-06", "complications", "Urgences après malaise du nourrisson", "single", 6,
    "Malaise du nourrisson : signe imposant l’hospitalisation ?",
    ["Âge < 1 mois"],
    ["Nouveau-né", "Prématuré", "Haut risque"],
    "Terrain",
    "Malaise à haut risque : âge < 1 mois (ou prématuré), malaises répétés, réanimation nécessaire, anomalie à l’examen, suspicion de maltraitance. Hospitalisation et surveillance scopée.",
    SFP, saisie=unique("+Âge < 1 mois", "Régurgitation", "Pleurs du soir", "Hoquet survenant après chaque tétée")))
C(Carte("mgn-w-prev", "345-08", "prises-en-charge", "Prévention de la MIN", "single", 6,
    "Prévention de la mort inattendue du nourrisson : position de couchage ?",
    ["Sur le dos"],
    ["Couchage", "Lit nu", "Turbulette"],
    "Décubitus",
    "Prévention : couchage sur le dos, sur un matelas ferme, dans son lit dans la chambre des parents, sans oreiller ni couette ni tour de lit, turbulette, 18-20 °C, pas de tabac, pas de partage du lit.",
    HAS, saisie=unique("+Sur le dos", "Sur le ventre", "Sur le côté", "Sur le ventre avec la tête surélevée")))
C(Carte("mgn-w-id", "345-05", "signes", "Identifier un malaise", "single", 6,
    "Malaise grave du nourrisson : signe évocateur rapporté par les parents ?",
    ["Changement de couleur"],
    ["Pâleur", "Cyanose", "Brutal"],
    "Teint",
    "Malaise grave du nourrisson : épisode brutal et inquiétant associant changement de couleur (pâleur, cyanose), modification du tonus (hypotonie, raideur), troubles respiratoires (apnée), ± perte de contact.",
    SFP, saisie=unique("+Changement de couleur", "Fièvre isolée", "Éruption cutanée", "Pleurs prolongés le soir sans autre signe")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("mgn-f-urg1", "345-06", "signes", "Malaise : maltraitance", "single", 6,
    "Malaise du nourrisson avec lésion du frein de langue : hypothèse à évoquer ?",
    ["Maltraitance"],
    ["Signe d’alerte", "Bouche"],
    "Urgence",
    "Malaise du nourrisson : hospitaliser si âge < 1 mois, prématurité, malaise ayant nécessité une stimulation vigoureuse ou une réanimation, récidive, anomalie de l’examen, signes évoquant une maltraitance (ecchymoses, lésions du frein de langue) ; tout malaise grave justifie une hospitalisation.",
    HAS, saisie=unique("+Maltraitance", "Reflux gastro-œsophagien", "Coqueluche", "Convulsion fébrile")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("mgn-e-rpp1", "345-05", "signes", "Respiration périodique", "single", 5,
    "Nouveau-né, pauses respiratoires < 20 s sans changement de couleur : interprétation ?",
    ["Respiration périodique physiologique"],
    ["Bénin", "Normal", "Immaturité"],
    "Interprétation",
    "Identifier un malaise : interrogatoire précis du témoin (couleur, tonus, respiration, horaire par rapport au repas) ; ne pas confondre avec la respiration périodique physiologique du nouveau-né.",
    HAS, saisie=unique("+Respiration périodique physiologique", "Malaise grave", "Apnée centrale", "Convulsion")))
C(Carte("mgn-e-rep1", "345-05", "signes", "Malaise et repas", "single", 4,
    "Malaise du nourrisson pendant ou juste après le biberon : orientation ?",
    ["Reflux ou fausse route"],
    ["Horaire", "Repas", "Régurgitation"],
    "Orientation",
    "L’horaire par rapport au repas oriente : pendant ou juste après le biberon, reflux gastro-œsophagien ou fausse route.",
    HAS, saisie=unique("+Reflux ou fausse route", "Épilepsie", "Hypoglycémie de jeûne", "Maltraitance")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("mgn-n-cau2", "345-03", "seuils", "Part des MIN expliquées", "single", 5,
    "MIN : proportion de cas avec cause retrouvée ?",
    ["Environ la moitié"],
    ["Inexpliquée", "Bilan"],
    "Proportion",
    "Une cause est retrouvée dans environ la moitié des cas après bilan complet en centre de référence.",
    HAS, saisie=unique("+Environ la moitié", "Moins de 5 %", "Plus de 95 %", "Environ 10 %")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("mgn-m-def1", "345-04", "maladies", "Malaise grave du nourrisson", "truefalse", 4,
    "Malaise du nourrisson : vrai ou faux ?",
    ["Évaluer"],
    ["Tonus", "Coloration"],
    "Définition",
    "Malaise grave du nourrisson : événement brutal et inattendu associant de façon variable une modification du tonus, de la coloration (pâleur, cyanose) et de la respiration, parfois résolutif à l’arrivée des soins ; équivalent anglo-saxon ALTE, remplacé en 2016 par BRUE (événement bref résolutif inexpliqué).",
    HAS, saisie=vrai_faux("V Modification du tonus possible | Tonus normal par définition", "V ALTE remplacé par BRUE en 2016 | BRUE remplacé par ALTE en 2016", "V Peut être résolutif à l’arrivée des secours | Persiste à l’arrivée des secours par définition")))
C(Carte("mgn-m-def2", "345-04", "maladies", "BRUE", "single", 4,
    "Que signifie BRUE ?",
    ["Événement bref résolutif inexpliqué"],
    ["ALTE", "2016"],
    "Terminologie",
    "BRUE (brief resolved unexplained event) remplace ALTE depuis 2016.",
    SFP, saisie=unique("+Événement bref résolutif inexpliqué", "Bronchiolite récidivante", "Reflux du nourrisson", "Bradycardie réflexe")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("mgn-r-min1", "345-01", "maladies", "MIN et mort subite du nourrisson", "match", 5,
    "Mort inattendue du nourrisson : associer terme et définition",
    ["Associer"],
    ["Nourrisson", "Autopsie"],
    "Définitions",
    "Mort inattendue du nourrisson (MIN) : décès subit d’un enfant de 1 mois à 1 an le plus souvent, alors que rien dans ses antécédents connus ni dans l’histoire des faits ne le laissait prévoir ; mort subite du nourrisson : MIN qui reste inexpliquée après une enquête complète (examen des lieux, autopsie, examens complémentaires, revue de l’histoire) en centre de référence.",
    HAS, saisie=appariement(("MIN", "Décès imprévisible"), ("Mort subite du nourrisson", "Inexpliquée après enquête"), ("Âge le plus fréquent", "1 mois à 1 an"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("mgn-t-prev1", "345-08", "prises-en-charge", "Prévention de la mort inattendue du nourrisson", "multiple", 3,
    "Couchage sûr du nourrisson ?",
    ["Sur le dos", "Matelas ferme", "Chambre à 18-20 °C", "Lit à barreaux"],
    ["Turbulette", "Sucette"],
    "Prévention",
    "Conseils : coucher sur le dos, sur un matelas ferme, dans un lit à barreaux sans oreiller, couette ni tour de lit, avec une turbulette, température de la chambre 18 à 20 °C, dans la chambre des parents sans partage du lit, pas de tabac ; favoriser l’allaitement. La sucette au coucher est un facteur protecteur.",
    HAS, saisie=multiple("+Sur le dos", "+Matelas ferme", "+Chambre à 18-20 °C", "+Lit à barreaux", "Sur le ventre", "Couette épaisse")))
C(Carte("mgn-t-prev2", "345-08", "prises-en-charge", "Facteurs protecteurs", "truefalse", 3,
    "Sucette, allaitement et partage du lit : vrai ou faux ?",
    ["Évaluer"],
    ["Couchage", "Allaitement"],
    "Prévention",
    "La sucette au coucher est un facteur protecteur ; l’allaitement est favorisé ; partager le lit des parents augmente le risque.",
    HAS, saisie=vrai_faux("V Sucette au coucher protectrice | Sucette au coucher dangereuse", "V Allaitement favorisé | Allaitement à risque", "V Lit séparé dans la chambre des parents | Partage du lit parental conseillé")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("mgn-i-enq1", "345-07", "biologie", "Malaise grave du nourrisson : enquête", "multiple", 4,
    "Malaise grave du nourrisson : examens orientés ?",
    ["ECG", "Fond d’œil si suspicion de maltraitance", "Glycémie et bilan métabolique", "pH-métrie ou polygraphie selon le contexte"],
    ["Bébé secoué", "Rythme"],
    "Enquête",
    "Examen clinique complet avec fond d’œil si suspicion de maltraitance (bébé secoué : imagerie cérébrale). Examens orientés : ECG (troubles du rythme, QT long), glycémie, bilan métabolique, ionogramme, bilan infectieux, EEG, polygraphie du sommeil, pH-métrie selon le contexte.",
    HAS, saisie=multiple("+ECG", "+Fond d’œil si suspicion de maltraitance", "+Glycémie et bilan métabolique", "+pH-métrie ou polygraphie selon le contexte", "Coloscopie", "Biopsie musculaire de première intention")))
C(Carte("mgn-i-enq2", "345-07", "maladies", "Malaise du nourrisson : causes", "match", 4,
    "Cause de malaise du nourrisson et examen : appariez.",
    ["Appariement"],
    ["Orientation", "Enquête"],
    "Causes",
    "QT long : ECG. Bébé secoué : fond d’œil, scanner ou IRM cérébrale. Reflux gastro-œsophagien : pH-métrie. Crise convulsive : EEG. Apnées : polygraphie du sommeil. Maladie métabolique : glycémie, lactates, ammoniémie.",
    SFP, saisie=appariement(("QT long", "ECG"), ("Bébé secoué", "Fond d’œil"), ("Apnées obstructives", "Polygraphie du sommeil"), ("Erreur innée du métabolisme", "Ammoniémie"))))
C(Carte("mgn-i-enq3", "345-07", "sante-publique", "Malaise et maltraitance", "unique", 4,
    "Malaise grave du nourrisson, hématome inexpliqué : examen prioritaire ?",
    ["Imagerie cérébrale"],
    ["Bébé secoué", "Protection"],
    "Maltraitance",
    "Devant un malaise avec suspicion de bébé secoué : fond d’œil (hémorragies rétiniennes), imagerie cérébrale (hématomes sous-duraux), bilan osseux, protection de l’enfant.",
    HAS, saisie=unique("+Imagerie cérébrale", "pH-métrie", "Échographie abdominale", "EEG de sommeil")))
C(Carte("mgn-i-min2", "345-02", "seuils", "MIN : épidémiologie", "match", 4,
    "Donnée sur la MIN et valeur : appariez.",
    ["Appariement"],
    ["France", "Prévention"],
    "Chiffres",
    "Environ 250 à 350 MIN par an en France ; pic vers 2 à 4 mois ; prédominance masculine ; la campagne « couché sur le dos » a réduit la MSN de plus de 75 %.",
    HAS, saisie=appariement(("Nombre annuel en France", "250 à 350"), ("Pic d’âge", "2 à 4 mois"), ("Effet du couchage sur le dos", "Baisse de plus de 75 %"))))

# --- couverture 2026-12 (vague 26) ---
C(Carte("mgn-r2-hr1", "345-06", "prises-en-charge", "Malaise du nourrisson à haut risque", "multiple", 3,
    "Malaise du nourrisson : éléments de haut risque ?",
    ["Stimulation vigoureuse nécessaire", "Âge < 2 mois", "Épisodes répétés", "Lésion du frein de langue"],
    ["Nourrisson", "Gravité"],
    "Haut risque",
    "Malaise à haut risque : âge < 2 mois, prématurité, épisodes répétés, durée > 1 minute, malaise ayant nécessité une stimulation vigoureuse ou une réanimation, anomalie de l’examen, troubles hémodynamiques, signes de maltraitance (lésions du frein de langue, ecchymoses). Tout malaise grave justifie une hospitalisation.",
    HAS, saisie=multiple("+Stimulation vigoureuse nécessaire", "+Âge < 2 mois", "+Épisodes répétés", "+Lésion du frein de langue", "Régurgitation après le biberon", "Hoquet")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("mgn-s2-idt1", "345-05", "signes", "Malaise du nourrisson : identifier", "truefalse", 3,
    "Identifier un malaise du nourrisson : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nourrisson", "Témoin"],
    "Interrogatoire",
    "Malaise grave du nourrisson : épisode brutal et inquiétant pour le témoin (changement de teint, de tonus, de respiration). L’interrogatoire précis du témoin est essentiel ; l’horaire par rapport au repas oriente (juste après le biberon : reflux gastro-œsophagien, fausse route) ; rechercher des signes de maltraitance.",
    HAS, saisie=vrai_faux("V Interroger le témoin | Témoin sans intérêt", "V Après biberon : reflux possible | Après biberon : épilepsie certaine", "V Rechercher une maltraitance | Maltraitance hors sujet")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("mgn-u2-cau1", "345-03", "etiologies", "Mort inattendue du nourrisson : causes", "truefalse", 3,
    "Mort inattendue d’un nourrisson, causes et conduite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nourrisson", "Décès"],
    "Étiologies",
    "Une cause est retrouvée dans environ la moitié des cas après bilan complet en centre de référence : infections, maltraitance (syndrome du bébé secoué), maladie métabolique (déficit de bêta-oxydation des acides gras), cardiopathie, accidents (couchage). Les autres restent des morts subites inexpliquées. D’où l’obligation d’adresser tout enfant décédé à un centre de référence MIN, avec autopsie proposée systématiquement.",
    HAS, saisie=vrai_faux("V Cause trouvée dans la moitié des cas | Cause trouvée dans 5 % des cas", "V Bébé secoué parmi les causes | Maltraitance écartée d’emblée", "V Transfert vers un centre de référence | Certificat sans transfert si nourrisson sain")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("mgn-w2-dem1", "345-01", "prises-en-charge", "Démarche après une MIN", "multiple", 2,
    "Mort inattendue du nourrisson : démarche ?",
    ["Examen des lieux", "Autopsie", "Examens complémentaires"],
    ["Nourrisson", "Référence"],
    "Enquête",
    "Après une MIN : transport au centre de référence, examen des lieux, revue de l’histoire, examens complémentaires (imagerie, biologie), autopsie proposée, accompagnement des parents. Un obstacle médico-légal est posé si doute.",
    HAS, saisie=multiple("+Examen des lieux", "+Autopsie", "+Examens complémentaires", "Garde à vue des parents", "Inhumation immédiate")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("mgn-y2-cam1", "345-02", "sante-publique", "Impact du couchage sur le dos", "unique", 2,
    "Campagne « couché sur le dos » : baisse de la mort subite ?",
    ["Plus de 75 %"],
    ["Sommeil", "Nourrisson"],
    "Prévention",
    "La campagne de couchage sur le dos (années 1990) a réduit la mort subite du nourrisson de plus de 75 %.",
    SFP, saisie=unique("+Plus de 75 %", "Environ 5 %", "Environ 15 %", "Environ 30 %")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("mgn-c3-haut1", "345-06", "signes", "Malaise du nourrisson : haut risque", "multiple", 2,
    "Malaise du nourrisson : critères de haut risque ?",
    ["Durée de plus de 1 minute", "Épisodes répétés", "Prématurité"],
    ["Nourrisson", "Urgence"],
    "Critères",
    "Malaise à haut risque : âge < 2 mois, prématurité, épisodes répétés, durée > 1 minute, réanimation par un professionnel, anomalie de l’examen, troubles hémodynamiques, détresse respiratoire, suspicion de maltraitance ; tout malaise grave justifie une hospitalisation.",
    HAS, saisie=multiple("+Durée de plus de 1 minute", "+Épisodes répétés", "+Prématurité", "Régurgitation isolée après le biberon", "Âge de 10 mois sans antécédent")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("mgn-d3-min1", "345-01", "prises-en-charge", "MIN : démarche", "multiple", 2,
    "Mort inattendue du nourrisson : démarche initiale ?",
    ["Examen des lieux du décès", "Transfert vers un centre de référence", "Autopsie proposée"],
    ["Nourrisson", "Urgence"],
    "Démarche",
    "Mort inattendue du nourrisson : décès brutal survenant chez un nourrisson (moins de 2 ans) alors que rien dans ses antécédents connus ne pouvait le laisser prévoir ; démarche : transport vers un centre de référence MIN, examen des lieux du décès, entretien avec les parents, examen clinique complet, bilan (imagerie, prélèvements), autopsie proposée, obstacle médico-légal si suspicion, accompagnement du deuil, prévention (couchage sur le dos).",
    SFP, saisie=multiple("+Examen des lieux du décès", "+Transfert vers un centre de référence", "+Autopsie proposée", "Inhumation sans examen", "Crémation immédiate")))
C(Carte("mgn-d3-mal1", "345-05", "signes", "Malaise du nourrisson", "multiple", 2,
    "Malaise grave du nourrisson : éléments rapportés ?",
    ["Cyanose ou pâleur", "Hypotonie brutale", "Pause respiratoire"],
    ["Nourrisson", "Malaise"],
    "Éléments",
    "Malaise du nourrisson (BRUE) : épisode brutal et inattendu, rapporté par l’entourage, associant changement de couleur (cyanose, pâleur), anomalie respiratoire (apnée, pause), anomalie du tonus (hypotonie, hypertonie) et/ou altération de la réactivité ; à distinguer de la respiration périodique physiologique du nouveau-né (pauses < 20 s sans changement de couleur) ; orientation si pendant le biberon : reflux ou fausse route.",
    SFP, saisie=multiple("+Cyanose ou pâleur", "+Hypotonie brutale", "+Pause respiratoire", "Pause respiratoire < 20 s sans changement de couleur", "Hoquet")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("mgn-e3-prev1", "345-02", "prises-en-charge", "MIN : prévention", "multiple", 1,
    "Mort inattendue du nourrisson : conseils de couchage ?",
    ["Sur le dos", "Matelas ferme", "Turbulette"],
    ["Nourrisson", "Sommeil"],
    "Prévention",
    "Mort inattendue du nourrisson (pic entre 2 et 4 mois, ≈ 250-350 décès par an en France) : prévention : couchage sur le dos, dans un lit à barreaux, sur matelas ferme, sans oreiller, couette ni tour de lit, turbulette, température 18-20 °C, dans la chambre des parents sans partage du lit, pas de tabagisme, allaitement maternel.",
    HAS, saisie=multiple("+Sur le dos", "+Matelas ferme", "+Turbulette", "Oreiller", "Couette épaisse")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("mgn-j3-hr1", "345-06", "signes", "Malaise du nourrisson à haut risque", "multiple", 2,
    "Nourrisson après un malaise : éléments imposant une prise en charge urgente ?",
    ["Stimulation vigoureuse nécessaire", "Lésion du frein de langue", "Détresse respiratoire"],
    ["Nourrisson", "Urgence"],
    "Haut risque",
    "Malaise grave : tout malaise grave justifie une hospitalisation ; haut risque si anomalie de l’examen, troubles hémodynamiques, détresse respiratoire, troubles neurologiques, malaise ayant nécessité une stimulation vigoureuse ou une réanimation, récidive, âge < 2 mois, signes de maltraitance (lésions du frein de langue, ecchymoses).",
    SFP, saisie=multiple("+Stimulation vigoureuse nécessaire", "+Lésion du frein de langue", "+Détresse respiratoire", "Régurgitation isolée après biberon", "Hoquet bref")))
C(Carte("mgn-j3-min1", "345-01", "maladies", "Mort inattendue du nourrisson", "truefalse", 2,
    "Mort inattendue du nourrisson : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nourrisson", "Décès"],
    "MIN",
    "MIN : décès survenant brutalement chez un enfant de moins de 2 ans alors que rien dans ses antécédents connus ni dans l’histoire des faits ne le laissait prévoir ; mort subite du nourrisson = MIN qui reste inexpliquée après une enquête complète ; transfert en centre de référence, entretien avec les parents, revue de l’histoire, accompagnement des parents ; un obstacle médico-légal est posé si doute.",
    SFP, saisie=vrai_faux("V Enfant de moins de 2 ans | Enfant de moins de 6 mois", "V Mort subite : MIN inexpliquée après enquête | Mort subite : synonyme de MIN avant enquête", "F Obstacle médico-légal exclu | Obstacle médico-légal posé si doute")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("mgn-k3-fdr1", "345-02", "etiologies", "MIN : facteurs de risque", "multiple", 2,
    "Mort inattendue du nourrisson : facteurs de risque ?",
    ["Couchage en décubitus ventral", "Tabagisme maternel pendant la grossesse", "Petit poids de naissance"],
    ["Nourrisson", "Sommeil"],
    "Prévention",
    "Facteurs de risque : couchage en décubitus ventral ou latéral, literie molle, partage du lit, température > 18-20 °C, tabagisme maternel pendant la grossesse et passif, prématurité et petit poids de naissance, prédominance masculine, pic entre 2 et 4 mois ; le couchage sur le dos a réduit la mort subite du nourrisson de plus de 75 %.",
    SFP, saisie=multiple("+Couchage en décubitus ventral", "+Tabagisme maternel pendant la grossesse", "+Petit poids de naissance", "Allaitement maternel", "Couchage sur le dos")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-345-01", "345-03", "etiologies", "Mort inattendue du nourrisson", "unique", 7,
    "Mort inattendue : quel premier facteur évitable de couchage ?",
    ["Sommeil sur le ventre"],
    ["Lit sans oreiller", "Campagne de 1994"],
    "Risque",
    "Baisse des décès depuis 1994.",
    ("HAS · Prise en charge en cas de mort inattendue du nourrisson (moins de 2 ans), recommandations (2007)", "https://www.has-sante.fr"), saisie=unique("+Sommeil sur le ventre", "Chambre des parents", "Turbulette", "Matelas ferme")))
C(Carte("v70-345-02", "345-03", "sante-publique", "Mort inattendue du nourrisson", "unique", 7,
    "Décès d’un nourrisson à domicile : où faire transporter le corps ?",
    ["Centre de référence"],
    ["Bilan et autopsie proposés", "Parents accompagnés"],
    "Santé publique",
    "Transport médicalisé par le SAMU.",
    ("HAS · Prise en charge en cas de mort inattendue du nourrisson (moins de 2 ans), recommandations (2007)", "https://www.has-sante.fr"), saisie=unique("+Centre de référence", "Chambre funéraire", "Commissariat", "Cabinet du pédiatre")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-345-03", "345-05", "maladies", "Malaise du nourrisson", "unique", 7,
    "Malaise du nourrisson pendant les pleurs avec cyanose : quel mécanisme bénin ?",
    ["Spasme du sanglot"],
    ["6 mois à 4 ans", "Contrariété"],
    "Diagnostic",
    "Rechercher une carence martiale.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 345", "https://www.sfpediatrie.com"), saisie=unique("+Spasme du sanglot", "Convulsion", "Bronchiolite", "Fausse route")))
C(Carte("v70-345-04", "345-08", "sante-publique", "Mort inattendue du nourrisson", "unique", 7,
    "Nourrisson : quel objet retirer du lit ?",
    ["Tour de lit"],
    ["Étouffement", "Ni oreiller ni couverture"],
    "Santé publique",
    "Peluches également.",
    ("HAS · Prise en charge en cas de mort inattendue du nourrisson (moins de 2 ans), recommandations (2007)", "https://www.has-sante.fr"), saisie=unique("+Tour de lit", "Matelas ferme", "Gigoteuse", "Drap-housse")))
C(Carte("v71-345-01", "345-03", "etiologies", "Malaise et cœur", "unique", 7,
    "Mort inattendue du nourrisson : quelle canalopathie rechercher dans la fratrie ?",
    ["QT long congénital"],
    ["ECG des proches", "Sommeil ou effort"],
    "Trouble du rythme",
    "Le QT long explique une part des morts inattendues. Un ECG est proposé aux parents et à la fratrie.",
    ("HAS · Prise en charge en cas de mort inattendue du nourrisson (moins de 2 ans), recommandations (2007)", "https://www.has-sante.fr"), saisie=unique("+QT long congénital", "Wolff-Parkinson-White", "Bloc de branche droit", "Extrasystolie atriale")))
C(Carte("v71-345-02", "345-08", "sante-publique", "Tétine et sommeil", "unique", 5,
    "Pour réduire la mort inattendue : quel accessoire proposer à l’endormissement ?",
    ["La sucette"],
    ["Effet protecteur", "Une fois l’allaitement installé"],
    "Objet",
    "La sucette à l’endormissement réduit le risque. Oreiller, cale-bébé, couverture et tour de lit exposent à l’étouffement.",
    ("HAS · Prise en charge en cas de mort inattendue du nourrisson (moins de 2 ans), recommandations (2007)", "https://www.has-sante.fr"), saisie=unique("+La sucette", "L’oreiller plat", "Le cale-bébé", "La couverture légère")))
C(Carte("v71-345-03", "345-02", "sante-publique", "Âge et mort inattendue", "unique", 5,
    "Mort inattendue du nourrisson : après quel âge devient-elle rare ?",
    ["6 mois"],
    ["Pic entre 2 et 4 mois", "Sommeil"],
    "Âge",
    "Environ neuf cas sur dix surviennent avant 6 mois. La définition va pourtant jusqu’à 2 ans.",
    ("HAS · Prise en charge en cas de mort inattendue du nourrisson (moins de 2 ans), recommandations (2007)", "https://www.has-sante.fr"), saisie=unique("+6 mois", "1 mois", "18 mois", "2 ans")))
C(Carte("v71-345-04", "345-06", "seuils", "Âge et malaise", "unique", 5,
    "Malaise bref d’un bébé de trois semaines : pourquoi le garder ?",
    ["Âge inférieur à 1 mois"],
    ["Haut risque", "Hospitalisation"],
    "Raison",
    "Avant deux mois, et surtout le premier mois, le risque de récidive et de cause grave est plus élevé.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 345", "https://www.sfpediatrie.com"), saisie=unique("+Âge inférieur à 1 mois", "Sexe masculin", "Allaitement maternel", "Rang de naissance")))
C(Carte("v71-345-05", "345-06", "etiologies", "Lésion évocatrice", "unique", 4,
    "Ecchymoses du thorax découvertes après un malaise à 3 mois : quelle hypothèse ?",
    ["Maltraitance"],
    ["Fond d’œil, scanner", "Protection"],
    "Hypothèse",
    "Un bébé qui ne se déplace pas ne se fait pas de bleus. On hospitalise pour bilan et protection.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 345", "https://www.sfpediatrie.com"), saisie=unique("+Maltraitance", "Hémangiome", "Purpura fulminans", "Reflux")))
C(Carte("v71-345-06", "345-08", "prises-en-charge", "Un lit nu", "unique", 1,
    "Couchage d’un bébé de 3 mois : quel accessoire décoratif faut-il supprimer ?",
    ["Tour de lit"],
    ["Risque d’enfouissement", "Couette aussi"],
    "Accessoire",
    "Il expose à l’enfouissement du visage.",
    ("HAS · Prise en charge en cas de mort inattendue du nourrisson (moins de 2 ans), recommandations (2007)", "https://www.has-sante.fr"), saisie=unique("+Tour de lit", "Turbulette", "Matelas ferme", "Thermomètre de chambre")))
C(Carte("v71-345-07", "345-08", "prises-en-charge", "Un petit bouchon utile", "unique", 2,
    "Allaitement bien installé : quel objet, au coucher, réduit la mort inattendue ?",
    ["La sucette"],
    ["Après la mise en place du sein", "Sans la remettre"],
    "Objet",
    "Il est inutile de la remettre pendant la nuit.",
    ("HAS · Prise en charge en cas de mort inattendue du nourrisson (moins de 2 ans), recommandations (2007)", "https://www.has-sante.fr"), saisie=unique("+La sucette", "La couverture", "Le doudou volumineux", "Le biberon d’eau")))
C(Carte("v71-345-08", "345-03", "sante-publique", "Quand le bilan reste muet", "unique", 2,
    "Après autopsie et bilan complet, quelle part des MIN reste inexpliquée ?",
    ["Environ la moitié"],
    ["Enquête et bilan systématiques", "Annonce délicate aux parents"],
    "Proportion",
    "Une enquête complète est indispensable pour toutes.",
    ("HAS · Prise en charge en cas de mort inattendue du nourrisson (moins de 2 ans), recommandations (2007)", "https://www.has-sante.fr"), saisie=unique("+Environ la moitié", "Environ un dixième", "Environ neuf dixièmes", "La quasi-totalité")))
C(Carte("v71-345-09", "345-03", "sante-publique", "Une campagne qui a tout changé", "unique", 1,
    "Années 1990 : quelle habitude de couchage combattue a fait chuter la MIN ?",
    ["Sommeil sur le ventre"],
    ["Matelas ferme", "Division des décès par trois"],
    "Habitude",
    "Le dos est la seule position conseillée.",
    ("HAS · Prise en charge en cas de mort inattendue du nourrisson (moins de 2 ans), recommandations (2007)", "https://www.has-sante.fr"), saisie=unique("+Sommeil sur le ventre", "Sommeil en turbulette", "Sommeil dans la chambre parentale", "Sommeil avec une tétine")))
C(Carte("v71-345-10", "345-03", "prises-en-charge", "Une porte ouverte aux parents", "unique", 2,
    "Après une MIN, qui propose l’autopsie et revoit les parents ?",
    ["Centre de référence régional"],
    ["Transport par le SMUR", "Suivi de la grossesse suivante"],
    "Structure",
    "Il coordonne le bilan puis le suivi familial.",
    ("HAS · Prise en charge en cas de mort inattendue du nourrisson (moins de 2 ans), recommandations (2007)", "https://www.has-sante.fr"), saisie=unique("+Centre de référence régional", "Médecin de PMI", "Institut médico-légal", "Crèche d’accueil")))
C(Carte("v71-345-11", "345-03", "etiologies", "Un tracé pour toute la famille", "unique", 3,
    "Décès inexpliqué d’un nourrisson : que cherche-t-on sur l’ECG des parents ?",
    ["QT long congénital"],
    ["Canal ionique muté", "Fratrie à dépister"],
    "Anomalie",
    "Un bêtabloquant peut protéger les apparentés porteurs.",
    ("HAS · Prise en charge en cas de mort inattendue du nourrisson (moins de 2 ans), recommandations (2007)", "https://www.has-sante.fr"), saisie=unique("+QT long congénital", "Péricardite", "Hypertrophie atriale", "Séquelle d’infarctus")))
C(Carte("v71-345-12", "345-06", "signes", "Un bleu avant de marcher", "unique", 2,
    "Malaise du nourrisson : quelle lésion cutanée impose une prise en charge urgente ?",
    ["Une ecchymose"],
    ["Enfant qui ne se déplace pas", "Fond d’œil"],
    "Lésion",
    "Un bébé qui ne marche pas ne se cogne pas seul.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 345", "https://www.sfpediatrie.com"), saisie=unique("+Une ecchymose", "Un angiome plan", "Une dermite séborrhéique", "Une tache mongoloïde")))
C(Carte("v71-345-13", "345-06", "scores", "Plus d’une minute", "unique", 3,
    "Malaise inexpliqué du nourrisson : quelle durée classe l’épisode à haut risque ?",
    ["Une durée d’au moins 1 minute"],
    ["Prématurité", "Récidive"],
    "Durée",
    "Un âge inférieur à deux mois et un besoin de réanimation y concourent aussi.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 345", "https://www.sfpediatrie.com"), saisie=unique("+Une durée d’au moins 1 minute", "Une durée d’au moins 5 secondes", "Une durée d’au moins 1 heure", "Une durée d’au moins 20 minutes")))
C(Carte("v71-345-14", "345-06", "etiologies", "Né trop tôt", "unique", 2,
    "Malaise du nourrisson : quel antécédent néonatal le classe à haut risque ?",
    ["La prématurité"],
    ["Moins de 32 SA", "Âge corrigé"],
    "Antécédent",
    "Des épisodes répétés comptent également.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 345", "https://www.sfpediatrie.com"), saisie=unique("+La prématurité", "La présentation du sommet", "Le poids élevé", "L’allaitement maternel")))
C(Carte("v71-345-15", "345-05", "mecanismes", "Bleu de colère", "unique", 7,
    "Pleurs, apnée en expiration, cyanose brève à 10 mois : quel mécanisme ?",
    ["Spasme du sanglot"],
    ["Reprise spontanée", "Facteur déclenchant constant"],
    "Mécanisme",
    "Une carence en fer en augmente la fréquence.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 345", "https://www.sfpediatrie.com"), saisie=unique("+Spasme du sanglot", "Crise d’épilepsie", "Fausse route", "Bronchospasme")))
C(Carte("v71-345-16", "345-04", "sante-publique", "Un sigle en a chassé un autre", "unique", 4,
    "Malaise du nourrisson : quel sigle a remplacé ALTE en 2016 ?",
    ["BRUE"],
    ["Moins d’une minute", "Académie américaine"],
    "Sigle",
    "Il suppose un examen normal et aucune explication.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 345", "https://www.sfpediatrie.com"), saisie=unique("+BRUE", "MIN", "SBS", "RGO")))
C(Carte("v71-345-17", "345-04", "maladies", "Tout est rentré dans l’ordre", "unique", 4,
    "Nourrisson redevenu normal, examen et histoire muets : quel diagnostic ?",
    ["Événement bref résolutif inexpliqué"],
    ["Diagnostic d’exclusion", "Risque faible ou non"],
    "Diagnostic",
    "Après 60 jours et un premier épisode court, le risque est faible.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 345", "https://www.sfpediatrie.com"), saisie=unique("+Événement bref résolutif inexpliqué", "Syndrome du bébé secoué", "Spasme du sanglot", "Convulsion hyperthermique")))
