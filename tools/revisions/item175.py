"""Item 175 · Voyage en pays tropical : conseils avant le départ, pathologies du retour."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

PILLY = ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com")
HCSP = ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr")
SPILF = ("SPILF · Recommandations paludisme d’importation (2017) et fièvre au retour de voyage", "https://www.infectiologie.com")

LOT = Lot(items=[175], theme={175: "infectio"}, icone={175: "microbe"}, etiquette={175: "Voyage en pays tropical"})
C = LOT.cartes.append

C(Carte("voy-risque", "175-01", "sante-publique", "Voyageurs à risque et sources", "multi", 2,
    "Quels voyageurs et situations exposent le plus aux maladies tropicales ?",
    ["Migrants visitant leur famille, séjours longs, aventure"],
    ["VFR", "BEH"],
    "Populations et situations à risque",
    "Voyageurs à risque : migrants retournant voir leur famille et leurs amis (« VFR » : séjours longs, en milieu rural, sans prophylaxie, se croyant immunisés), séjours longs ou en conditions précaires (aventure, humanitaire), destinations d’Afrique subsaharienne (paludisme), saison des pluies, enfants, femmes enceintes, sujets âgés ou malades chroniques. Sources : recommandations sanitaires aux voyageurs du HCSP (BEH annuel), site Conseils aux voyageurs du ministère des Affaires étrangères, Institut Pasteur, OMS. La première cause de décès en voyage reste les accidents et les maladies cardiovasculaires.",
    HCSP, saisie=multiple("+Migrant rendant visite à sa famille", "+Séjour prolongé en zone rurale", "+Voyage en Afrique subsaharienne", "+Femme enceinte", "Séjour d’une semaine en hôtel climatisé en Europe", "Croisière fluviale en Europe")))
C(Carte("voy-prevention", "175-02", "prises-en-charge", "Prévention avant le départ", "multi", 1,
    "Quelles mesures conseiller avant un séjour en Afrique subsaharienne ?",
    ["Protection antivectorielle, chimioprophylaxie, hygiène, vaccins"],
    ["Moustiques", "Hygiène alimentaire"],
    "Mesures préventives",
    "Consultation 4 à 6 semaines avant le départ : protection antivectorielle (répulsifs cutanés à base de DEET, icaridine ou IR3535, moustiquaire imprégnée, vêtements couvrants imprégnés), chimioprophylaxie antipaludique adaptée (atovaquone-proguanil, doxycycline, méfloquine), hygiène des mains et alimentaire (eau en bouteille capsulée, aliments cuits, fruits pelés), vaccinations, prévention des IST (préservatifs), de la thrombose (vols longs), des accidents et de l’exposition solaire, trousse médicale, ordonnance en DCI, adaptation des traitements chroniques, assurance rapatriement.",
    HCSP, saisie=multiple("+Répulsif cutané et moustiquaire imprégnée", "+Chimioprophylaxie antipaludique", "+Eau en bouteille capsulée", "+Assurance rapatriement", "Antibioprophylaxie de la diarrhée", "Vaccin BCG systématique")))
C(Carte("voy-fragiles", "175-03", "prises-en-charge", "Voyageurs fragiles", "match", 2,
    "Associez chaque voyageur fragile à la précaution principale.",
    ["Femme enceinte → pas de vaccin vivant"],
    ["Vaccin vivant", "Splénectomie"],
    "Personnes fragiles",
    "Femme enceinte : risque de paludisme grave, vaccins vivants contre-indiqués (fièvre jaune seulement si voyage indispensable), séjour en zone de Zika déconseillé, doxycycline contre-indiquée. Nourrisson : déshydratation rapide (solution de réhydratation orale), répulsifs adaptés à l’âge, moustiquaire. Immunodéprimé : vaccins vivants contre-indiqués (fièvre jaune), infections plus graves. Splénectomisé ou drépanocytaire : paludisme et infections à pneumocoque fulminants. Sujet âgé, cardiopathe, diabétique insulinotraité : adaptation des traitements, décalage horaire.",
    HCSP, saisie=appariement(("Femme enceinte", "Vaccins vivants contre-indiqués"), ("Nourrisson", "Sels de réhydratation orale"), ("Splénectomisé", "Paludisme et pneumocoque fulminants"), ("Patient sous immunosuppresseurs", "Pas de vaccin contre la fièvre jaune"))))
C(Carte("voy-infections", "175-04", "sante-publique", "Infections du voyageur", "order", 2,
    "Classez ces problèmes de santé du voyageur du plus fréquent au moins fréquent.",
    ["Diarrhée, infection respiratoire, dermatose, paludisme"],
    ["Fréquence", "Turista"],
    "Infections acquises en voyage",
    "La diarrhée du voyageur est de loin le problème le plus fréquent (20 à 60 % des voyageurs selon la destination), suivie des infections respiratoires et des dermatoses (pyodermites, larva migrans, piqûres). Le paludisme est moins fréquent mais c’est la première cause de fièvre au retour d’Afrique subsaharienne et la plus grave. Autres : dengue (Asie, Amériques, en expansion), hépatite A, typhoïde, rickettsioses, IST, morsures exposant à la rage.",
    PILLY, saisie=ordre("Diarrhée du voyageur", "Infection respiratoire", "Dermatose", "Paludisme")))
C(Carte("voy-vaccins", "175-05", "prises-en-charge", "Vaccinations du voyageur", "truefalse", 1,
    "Vaccinations du voyageur : vrai ou faux ?",
    ["Fièvre jaune en centre agréé, une dose"],
    ["Fièvre jaune", "Pèlerinage"],
    "Vaccinations spécifiques",
    "Vaccin contre la fièvre jaune : vaccin vivant atténué, administré dans un centre de vaccination agréé, une dose valable à vie (rappel dans certaines situations : enfant vacciné avant 2 ans, immunodépression, grossesse), efficace et valable 10 jours après, obligatoire pour certains pays (Guyane, Afrique intertropicale). Méningocoque ACWY : obligatoire pour le pèlerinage à La Mecque, recommandé dans la ceinture africaine de la méningite. Selon le séjour : hépatite A, typhoïde, rage en préexposition, encéphalite japonaise, encéphalite à tiques. Mise à jour du calendrier (DTP, ROR, hépatite B).",
    HCSP, saisie=vrai_faux("V Le vaccin contre la fièvre jaune se fait en centre agréé | Le vaccin contre la fièvre jaune se fait chez le médecin traitant", "V Une dose de vaccin fièvre jaune est valable à vie chez l’adulte immunocompétent | Le vaccin fièvre jaune impose un rappel tous les 2 ans", "V Le vaccin méningococcique ACWY est exigé pour le pèlerinage à La Mecque | Le pèlerinage à La Mecque n’exige pas de vaccin", "F Le vaccin contre la fièvre jaune est un vaccin inactivé | Le vaccin contre la fièvre jaune est un vaccin vivant atténué", "F Le vaccin contre la fièvre jaune protège dès le jour de l’injection | Le vaccin contre la fièvre jaune protège 10 jours après l’injection")))
C(Carte("voy-vha", "175-06", "biologie", "Sérologie de l’hépatite A avant vaccination", "multi", 2,
    "Chez qui doser les IgG anti-VHA avant de vacciner un voyageur ?",
    ["Né avant 1945, enfance en zone d’endémie, ictère"],
    ["Immunité naturelle", "IgG"],
    "Sérologie hépatite A",
    "La vaccination contre l’hépatite A est recommandée avant un séjour dans un pays à hygiène précaire, dès l’âge de 1 an. Une sérologie préalable (IgG anti-VHA totales) est recommandée chez les personnes ayant pu s’immuniser naturellement, pour éviter une vaccination inutile : personnes nées avant 1945, ayant passé leur enfance en zone d’endémie, ou ayant un antécédent d’ictère. Si IgG positives, la personne est immunisée à vie.",
    HCSP, saisie=multiple("+Personne née avant 1945", "+Enfance passée en zone d’endémie", "+Antécédent d’ictère", "Enfant de 2 ans né en France", "Voyageur vacciné contre l’hépatite B")))
C(Carte("voy-parasitoses-prev", "175-07", "prises-en-charge", "Prévenir les parasitoses", "match", 2,
    "Associez chaque mesure préventive au parasite qu’elle évite.",
    ["Ne pas se baigner en eau douce → schistosomes"],
    ["Pieds nus", "Eau douce"],
    "Prévention des parasitoses",
    "Transmission transcutanée : ne pas marcher pieds nus ni s’allonger directement sur le sable ou la terre humide (ankylostomes, anguillule, larva migrans : utiliser une serviette ou un transat), ne pas se baigner en eau douce stagnante (schistosomes : bilharziose). Transmission éco-orale (mains sales, eau et aliments) : lavage des mains, eau en bouteille capsulée ou traitée, cuisson des viandes (taenia, trichinose), lavage et épluchage des crudités (amibes, giardia, ascaris, douve).",
    PILLY, saisie=appariement(("Ne pas se baigner en eau douce stagnante", "Schistosomes"), ("Ne pas marcher pieds nus sur un sol humide", "Ankylostomes et anguillule"), ("Bien cuire la viande de porc", "Taenia solium"), ("Laver les mains et boire de l’eau capsulée", "Amibes et Giardia"))))
C(Carte("voy-fievre-causes", "175-08", "etiologies", "Fièvres d’importation", "multi", 1,
    "Quelles causes évoquer devant une fièvre au retour d’Afrique de l’Ouest ?",
    ["Paludisme d’abord, puis dengue, typhoïde, rickettsiose"],
    ["Urgence à éliminer d’abord", "Cosmopolite"],
    "Maladies d’importation responsables de fièvre",
    "Le paludisme est la première cause à éliminer (urgence, risque vital pour P. falciparum). Autres causes tropicales : arboviroses (dengue, chikungunya, Zika), typhoïde, rickettsioses, leptospirose, amibiase hépatique, hépatites virales, schistosomose aiguë, fièvres hémorragiques virales (rares). Ne pas oublier les causes cosmopolites, fréquentes : grippe et infections respiratoires, pyélonéphrite, primo-infection VIH (IST au cours du voyage), pneumopathie.",
    SPILF, saisie=multiple("+Paludisme", "+Dengue", "+Typhoïde", "+Rickettsiose", "+Primo-infection par le VIH", "Maladie de Lyme")))
C(Carte("voy-fievre-demarche", "175-09", "prises-en-charge", "Démarche devant une fièvre au retour", "order", 1,
    "Classez les étapes de la démarche devant une fièvre au retour d’Afrique.",
    ["Gravité, frottis-goutte épaisse urgent, bilan, traitement"],
    ["Urgence", "Frottis"],
    "Démarche diagnostique",
    "Toute fièvre dans les 3 mois suivant un retour de zone d’endémie est un paludisme jusqu’à preuve du contraire. Démarche : rechercher des signes de gravité (et une fièvre hémorragique, à isoler), réaliser en urgence un frottis sanguin et une goutte épaisse (ou test de diagnostic rapide associé au frottis), résultat dans les 2 heures, à répéter si négatif et suspicion persistante ; NFS-plaquettes (thrombopénie évocatrice), bilan hépatique, créatinine, CRP, hémocultures, bandelette urinaire ; puis traitement adapté. Interrogatoire : pays, dates, prophylaxie, vaccinations, expositions.",
    SPILF, saisie=ordre("Rechercher des signes de gravité", "Frottis et goutte épaisse en urgence", "NFS, hémocultures et bilan hépatique", "Traitement adapté au diagnostic")))
C(Carte("voy-incubation", "175-10", "seuils", "Incubations des fièvres tropicales", "sort", 2,
    "Incubation : moins de 7 jours, ou parfois plus d’un mois ?",
    ["Dengue → moins de 7 jours"],
    ["Incubation courte", "Incubation longue"],
    "Durées d’incubation",
    "Incubation courte (< 7 jours) : arboviroses (dengue, chikungunya, Zika), rickettsioses, fièvres hémorragiques (jusqu’à 21 jours), grippe. Un paludisme est impossible moins de 7 jours après la première exposition. Incubation de 1 à 3 semaines : paludisme à P. falciparum (la plupart dans les 2 mois), typhoïde, leptospirose, primo-infection VIH. Incubation longue (> 1 mois) : paludisme à P. vivax, ovale ou malariae (des mois voire des années), hépatites A, B, E, amibiase hépatique, schistosomose aiguë (3 à 6 semaines), tuberculose, leishmaniose viscérale.",
    PILLY, saisie=tri("Moins de 7 jours", "Plus d’un mois possible",
        a=["Dengue", "Chikungunya", "Rickettsiose"],
        b=["Paludisme à Plasmodium vivax", "Amibiase hépatique", "Leishmaniose viscérale"])))
C(Carte("voy-courbe", "175-11", "signes", "Courbe thermique au retour de voyage", "match", 3,
    "Associez chaque courbe thermique à l’infection qu’elle évoque.",
    ["Plateau à 40 °C, pouls dissocié → typhoïde"],
    ["Tierce", "Biphasique"],
    "Courbe thermique",
    "Fièvre en plateau à 40 °C avec pouls dissocié et tuphos : typhoïde. Fièvre tierce (pic un jour sur deux) : paludisme à P. vivax ou ovale ; quarte (un jour sur trois) : P. malariae ; P. falciparum donne une fièvre souvent irrégulière. Fièvre biphasique ou en « dos de chameau » : dengue, leptospirose. Fièvre récurrente (accès séparés de plusieurs jours d’apyrexie) : borrélioses (fièvre récurrente à poux ou à tiques). L’analyse de la courbe est un argument d’orientation, jamais suffisant.",
    PILLY, saisie=appariement(("Plateau à 40 °C avec pouls dissocié", "Typhoïde"), ("Pic fébrile un jour sur deux", "Paludisme à P. vivax"), ("Fièvre en dos de chameau", "Dengue"), ("Accès séparés de plusieurs jours sans fièvre", "Borréliose récurrente"))))
C(Carte("voy-fhv", "175-12", "prises-en-charge", "Suspicion de fièvre hémorragique virale", "multi", 2,
    "Fièvre au retour d’une zone d’épidémie d’Ebola depuis 10 jours : que faire ?",
    ["Isoler, appeler le SAMU-infectiologue référent, prélèvements sécurisés"],
    ["Précautions maximales", "Classement"],
    "Fièvre hémorragique virale",
    "Une fièvre hémorragique virale (Ebola, Marburg, Lassa, Crimée-Congo) est suspectée devant une fièvre dans les 21 jours suivant un séjour en zone d’épidémie ou un contact à risque. Conduite : isolement immédiat avec mesures de protection, ne pas adresser aux urgences par ses propres moyens, appel du SAMU-Centre 15 et de l’infectiologue référent pour classer le cas, prélèvements dans des conditions de sécurité et analyses dans un laboratoire de haute sécurité (P4, centre national de référence). Le paludisme doit être recherché en parallèle (cause la plus probable).",
    SPILF, saisie=multiple("+Isolement immédiat du patient", "+Appel du SAMU et de l’infectiologue référent", "+Prélèvements en conditions sécurisées", "+Recherche du paludisme en parallèle", "Orientation vers la salle d’attente des urgences", "Consultation différée en ville")))
C(Carte("voy-typhoide", "175-13", "maladies", "Diagnostic de la typhoïde", "multi", 2,
    "Quels éléments orientent vers une typhoïde ?",
    ["Fièvre en plateau, tuphos, leuconeutropénie, hémocultures"],
    ["Bradycardie relative", "Diagnostic bactériologique"],
    "Typhoïde",
    "Fièvre typhoïde (Salmonella enterica Typhi ou Paratyphi, transmission féco-orale, incubation 1 à 3 semaines) : fièvre progressivement croissante puis en plateau à 40 °C, céphalées, insomnie, tuphos (prostration), pouls dissocié, douleurs abdominales, diarrhée « jus de melon » ou constipation, splénomégalie, taches rosées lenticulaires. Biologie : leuconeutropénie, cytolyse modérée. Diagnostic : hémocultures (examen clé), coproculture ; la sérologie de Widal est obsolète. Complications : perforation et hémorragie digestives, myocardite. Traitement : ceftriaxone ou azithromycine (résistances aux fluoroquinolones en Asie).",
    PILLY, saisie=multiple("+Fièvre en plateau à 40 °C", "+Tuphos", "+Pouls dissocié", "+Leuconeutropénie", "+Hémocultures positives", "Sérologie de Widal indispensable")))
C(Carte("voy-diarrhee-causes", "175-14", "germes", "Agents des diarrhées d’importation", "single", 1,
    "Agent le plus fréquent de la diarrhée du voyageur (turista) ?",
    ["Escherichia coli entérotoxinogène"],
    ["Toxine", "Hydrique"],
    "Étiologies des diarrhées",
    "Diarrhée du voyageur : bactérienne le plus souvent, au premier rang Escherichia coli entérotoxinogène (diarrhée hydrique, sans fièvre), puis Campylobacter (Asie du Sud-Est, résistance aux fluoroquinolones), Salmonella, Shigella (dysenterie), plus rarement Vibrio cholerae. Virales : norovirus (épidémies, croisières). Parasitaires, plus souvent en cas de diarrhée prolongée : Giardia intestinalis, Entamoeba histolytica, Cryptosporidium, Cyclospora. Toxiques : ciguatera (poissons des récifs).",
    PILLY, saisie=unique("+E. coli entérotoxinogène", "Entamoeba histolytica", "Vibrio cholerae", "Clostridioides difficile")))
C(Carte("voy-diarrhee-demarche", "175-15", "prises-en-charge", "Démarche devant une diarrhée au retour", "multi", 2,
    "Quand faut-il prescrire une coproculture devant une diarrhée au retour de voyage ?",
    ["Fièvre, sang, sévérité, immunodépression, persistance"],
    ["Dysenterie", "Persistance"],
    "Démarche diagnostique",
    "La turista est le plus souvent bénigne et spontanément résolutive en 1 à 3 jours : réhydratation orale, ralentisseur du transit (lopéramide) si pas de fièvre ni de sang. Explorations si syndrome dysentérique (glaires, sang), fièvre, déshydratation, terrain fragile, ou persistance au-delà de quelques jours : coproculture, avec recherche de Clostridioides difficile si antibiotiques récents, examen parasitologique des selles (à répéter 3 fois) si diarrhée prolongée au-delà de 7 jours, hémocultures si fièvre ; recherche de paludisme si fièvre au retour de zone d’endémie (diarrhée fréquente dans le paludisme). Antibiotique (azithromycine) si forme dysentérique ou sévère.",
    PILLY, saisie=multiple("+Diarrhée avec sang", "+Fièvre élevée", "+Patient immunodéprimé", "+Diarrhée persistante", "Diarrhée hydrique depuis 24 heures sans fièvre", "Une selle molle isolée")))
C(Carte("voy-parasitoses-dx", "175-16", "maladies", "Parasitoses intestinales du voyageur", "match", 2,
    "Associez chaque parasitose intestinale à son tableau évocateur.",
    ["Giardiase → diarrhée chronique, ballonnements, malabsorption"],
    ["Éosinophilie", "Dysenterie"],
    "Parasitoses intestinales",
    "Giardiase : diarrhée prolongée, ballonnements, malabsorption, sans fièvre ; kystes à l’examen parasitologique des selles ; métronidazole. Amibiase intestinale : dysenterie sans fièvre (selles glairo-sanglantes, épreintes) ; formes hématophages dans des selles fraîches ; métronidazole puis amœbicide de contact ; complication : abcès amibien du foie (fièvre, hépatalgie, sérologie). Anguillulose : hyperéosinophilie, larva currens, risque d’anguillulose maligne sous corticoïdes ; sérologie et selles (technique de Baermann) ; ivermectine. Taeniasis : anneaux dans les selles ou les sous-vêtements.",
    PILLY, saisie=appariement(("Giardiase", "Diarrhée prolongée avec malabsorption"), ("Amibiase intestinale", "Dysenterie sans fièvre"), ("Anguillulose", "Hyperéosinophilie et risque sous corticoïdes"), ("Taeniasis", "Anneaux dans les sous-vêtements"))))
C(Carte("voy-parasito-presc", "175-17", "biologie", "Prescrire les recherches parasitologiques", "match", 3,
    "Associez chaque parasite à l’examen le plus adapté pour le rechercher.",
    ["Schistosoma haematobium → urines de midi après effort"],
    ["Sérologie", "Baermann"],
    "Recherches parasitologiques",
    "Schistosomose : sérologie (positive après 6 à 8 semaines), œufs dans les urines de fin de miction recueillies vers midi après un effort (S. haematobium, hématurie) ou dans les selles (S. mansoni), à au moins 2-3 mois de l’exposition. Anguillulose : sérologie et examen des selles par la technique de Baermann (extraction des larves) ; traitement présomptif par ivermectine avant corticoïdes ou immunosuppresseurs chez tout sujet ayant séjourné en zone d’endémie. Helminthoses intestinales : examens parasitologiques des selles répétés (3 fois). Hyperéosinophilie au retour : orienter selon l’exposition et le délai.",
    PILLY, saisie=appariement(("Schistosoma haematobium", "Urines de midi après un effort"), ("Strongyloides stercoralis", "Selles par technique de Baermann"), ("Schistosomose récente à 2 mois", "Sérologie"), ("Ascaris", "Examen parasitologique des selles"))))
C(Carte("voy-cutane-demarche", "175-18", "methodologie", "Lésion cutanée au retour de voyage", "multi", 2,
    "Quels éléments recueillir devant une lésion cutanée au retour d’un pays tropical ?",
    ["Expositions, aspect, fièvre, éosinophilie"],
    ["Exposition à l’eau", "Escarre"],
    "Démarche devant une lésion cutanée",
    "Interrogatoire : destination, activités et expositions (marche pieds nus, plage, baignade en eau douce, piqûres d’insectes ou de tiques, contacts animaux, relations sexuelles), délai d’apparition, prurit, douleur, évolution. Examen : type de lésion (sillon serpigineux, papule, nodule, ulcération, escarre noirâtre, éruption), siège, nombre, fièvre, adénopathies. Examens orientés : NFS (hyperéosinophilie), prélèvement bactériologique, frottis ou biopsie (leishmaniose), sérologies (rickettsioses, dengue), recherche de paludisme si fièvre.",
    PILLY, saisie=multiple("+Marche pieds nus sur une plage", "+Baignade en eau douce", "+Aspect et siège de la lésion", "+Recherche d’une hyperéosinophilie", "Dosage des IgE spécifiques au latex", "Groupe sanguin")))
C(Carte("voy-dermatoses", "175-19", "maladies", "Dermatoses d’importation", "match", 1,
    "Associez chaque dermatose d’importation à son aspect typique.",
    ["Larva migrans → sillon serpigineux prurigineux"],
    ["Sillon", "Ulcération"],
    "Dermatoses d’importation",
    "Larva migrans cutanée ankylostomienne (la plus fréquente) : sillon serpigineux, très prurigineux, mobile, au pied ou aux fesses après contact avec le sable ; ivermectine ou albendazole. Leishmaniose cutanée : ulcération chronique indolore, à bordure infiltrée, sur une zone découverte (piqûre de phlébotome). Myiase furonculoïde : nodule avec orifice laissant voir une larve mobile. Tungose : papule blanchâtre centrée par un point noir, à l’orteil. Rickettsiose : escarre d’inoculation (tache noire) avec fièvre et éruption. Pyodermites : impétigo, ecthyma (les plus fréquentes en pratique).",
    PILLY, saisie=appariement(("Larva migrans cutanée", "Sillon serpigineux très prurigineux"), ("Leishmaniose cutanée", "Ulcération chronique indolore"), ("Myiase", "Nodule avec larve mobile"), ("Rickettsiose", "Escarre noirâtre avec fièvre"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "voy-fievre-demarche": "edn-175-09-v58",
    "voy-diarrhee-causes": "edn-175-14-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("voy-w-prev", "175-02", "prises-en-charge", "Prévention avant un voyage", "single", 6,
    "Séjour en zone d’endémie palustre : mesure anti-vectorielle principale la nuit ?",
    ["Moustiquaire imprégnée"],
    ["Anophèle", "Insecticide", "Sommeil"],
    "Protection nocturne",
    "Prévention : protection anti-vectorielle (moustiquaire imprégnée, répulsifs, vêtements couvrants), chimioprophylaxie selon la zone, hygiène alimentaire et des mains, vaccinations, trousse médicale.",
    HCSP, saisie=unique("+Moustiquaire imprégnée", "Climatisation", "Vitamine B1", "Ventilateur de plafond allumé la nuit entière")))
C(Carte("voy-w-fragile", "175-03", "etiologies", "Voyageurs fragiles", "single", 6,
    "Voyageur à risque particulier de paludisme grave ?",
    ["Femme enceinte"],
    ["Grossesse", "Immunité", "Avis spécialisé"],
    "Terrain",
    "Voyageurs fragiles : femmes enceintes, enfants, sujets âgés, immunodéprimés, asplénie, maladies chroniques, migrants retournant au pays (VFR) ; conseils adaptés, voire report du voyage.",
    HCSP, saisie=unique("+Femme enceinte", "Adulte de 30 ans", "Sportif entraîné", "Voyageur avec antécédent de paludisme")))
C(Carte("voy-w-vacc", "175-05", "medicaments", "Vaccinations du voyageur", "single", 6,
    "Vaccination obligatoire pour entrer en Guyane ?",
    ["Fièvre jaune"],
    ["Amarile", "Centre agréé", "Certificat"],
    "Obligation",
    "Vaccins du voyageur : fièvre jaune (obligatoire en Guyane et dans certains pays, centre agréé), hépatite A, typhoïde, rage, encéphalite japonaise, méningocoque ACYW (pèlerinage), selon destination et durée.",
    HCSP, saisie=unique("+Fièvre jaune", "Choléra", "Rage", "Encéphalite japonaise")))
C(Carte("voy-w-fievre", "175-08", "maladies", "Maladies d’importation fébriles", "single", 6,
    "Fièvre au retour d’Afrique subsaharienne : diagnostic à éliminer en premier ?",
    ["Paludisme à P. falciparum"],
    ["Frottis", "Urgence", "Moins de 2 mois"],
    "Urgence",
    "Toute fièvre au retour de zone d’endémie palustre est un paludisme jusqu’à preuve du contraire ; autres causes : dengue, typhoïde, rickettsioses, hépatites virales, amibiase hépatique, leptospirose.",
    SPILF, saisie=unique("+Paludisme à P. falciparum", "Dengue", "Grippe", "Fièvre typhoïde à Salmonella Typhi")))
C(Carte("voy-w-dem", "175-09", "biologie", "Démarche devant une fièvre au retour", "single", 6,
    "Fièvre au retour de zone d’endémie palustre : examen en urgence ?",
    ["Frottis et goutte épaisse"],
    ["Parasitémie", "Résultat en 2 heures", "Plasmodium"],
    "Examen parasitologique",
    "Fièvre au retour : frottis sanguin et goutte épaisse (ou TDR) en urgence, NFS, plaquettes, bilan hépatique, hémocultures ; orientation selon l’incubation, la zone et les signes associés.",
    SPILF, saisie=unique("+Frottis et goutte épaisse", "Sérologie paludisme", "Coproculture", "Échographie abdominale et hépatique")))
C(Carte("voy-w-diar", "175-15", "germes", "Diarrhée au retour de voyage", "single", 6,
    "Diarrhée persistante après un voyage, ballonnements, stéatorrhée : parasite ?",
    ["Giardia intestinalis"],
    ["Protozoaire", "Malabsorption", "Examen parasitologique"],
    "Parasite",
    "Diarrhée au retour : turista (E. coli entérotoxinogène) le plus souvent ; si persistance : giardiose, amibiase, cryptosporidiose ; coproculture et examen parasitologique des selles si fièvre, sang, persistance.",
    PILLY, saisie=unique("+Giardia intestinalis", "Plasmodium falciparum", "Toxoplasma gondii", "Trichomonas vaginalis")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("voy-f-fie1", "175-08", "etiologies", "Fièvre au retour : causes cosmopolites", "single", 6,
    "Fièvre au retour du Sénégal, frottis et goutte épaisse négatifs, toux et pollakiurie : piste ?",
    ["Infection cosmopolite"],
    ["Ubiquitaire", "Banal"],
    "Démarche",
    "Fièvre au retour de zone d’endémie palustre : paludisme jusqu’à preuve du contraire ; puis dengue et arboviroses, typhoïde, rickettsioses, leptospirose, amibiase hépatique, fièvres hémorragiques virales (isolement) ; ne pas oublier les causes cosmopolites (pneumonie, pyélonéphrite, grippe).",
    PILLY, saisie=unique("+Infection cosmopolite", "Fièvre hémorragique virale", "Trypanosomose", "Fièvre jaune")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("voy-e-cdif1", "175-15", "biologie", "Diarrhée et antibiotiques récents", "single", 4,
    "Diarrhée au retour de voyage après une antibioprophylaxie : recherche à ajouter ?",
    ["Clostridioides difficile"],
    ["Toxines", "Colite", "Selles"],
    "Recherche",
    "Diarrhée au retour : coproculture si fièvre, sang, sévérité ou immunodépression ; recherche de Clostridioides difficile si antibiotiques récents ; recherche de paludisme si fièvre au retour de zone d’endémie ; la turista est spontanément résolutive en 1 à 3 jours.",
    PILLY, saisie=unique("+Clostridioides difficile", "Giardia", "Amibes", "Helicobacter pylori")))
C(Carte("voy-e-tur1", "175-15", "maladies", "Turista : évolution", "single", 3,
    "Diarrhée du voyageur non compliquée : évolution habituelle ?",
    ["Résolutive en 1 à 3 jours"],
    ["Turista", "Réhydratation", "Bénigne"],
    "Évolution",
    "La diarrhée du voyageur (turista, souvent E. coli entérotoxinogène) est spontanément résolutive en 1 à 3 jours : réhydratation, pas d’examen.",
    PILLY, saisie=unique("+Résolutive en 1 à 3 jours", "Chronique", "Mortelle sans traitement", "Résolutive en 3 semaines")))
C(Carte("voy-e-cons1", "175-02", "prises-en-charge", "Consultation avant voyage : délai", "single", 3,
    "Consultation avant un voyage tropical : délai conseillé avant le départ ?",
    ["4 à 6 semaines"],
    ["Vaccins", "Immunité", "Conseils"],
    "Délai",
    "Consultation 4 à 6 semaines avant le départ : vaccinations, chimioprophylaxie, protection antivectorielle (moustiquaire, vêtements couvrants imprégnés, répulsifs), hygiène alimentaire, adaptation des traitements chroniques.",
    HCSP, saisie=unique("+4 à 6 semaines", "La veille", "6 mois", "2 jours")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("voy-d-frag1", "175-03", "prises-en-charge", "Voyage et grossesse", "single", 4,
    "Femme enceinte : destination déconseillée ?",
    ["Zone de Zika"],
    ["Microcéphalie", "Arbovirus"],
    "Risque fœtal",
    "Voyageurs fragiles : femme enceinte (séjour en zone de Zika déconseillé, risque de paludisme grave, vaccins vivants contre-indiqués, voire report du voyage), jeune enfant (déshydratation rapide, répulsifs adaptés à l’âge), immunodéprimé, sujet âgé, malades chroniques, migrants retournant au pays (visiting friends and relatives, peu de prévention).",
    HCSP, saisie=unique("+Zone de Zika", "Europe du Nord", "Montagne en été", "Canada")))
C(Carte("voy-d-frag2", "175-03", "prises-en-charge", "Migrants retournant au pays", "single", 5,
    "Paludisme d’importation : population de voyageurs la plus touchée ?",
    ["Migrants retournant au pays"],
    ["Famille", "Prévention"],
    "Profil",
    "Les migrants retournant au pays voir leurs proches ont peu recours à la chimioprophylaxie et représentent la majorité des paludismes d’importation.",
    HCSP, saisie=unique("+Migrants retournant au pays", "Touristes en circuit organisé", "Expatriés en zone urbaine", "Militaires en mission")))
C(Carte("voy-d-frag3", "175-03", "prises-en-charge", "Jeune enfant en voyage", "multi", 5,
    "Jeune enfant en voyage tropical : risques spécifiques ?",
    ["Déshydratation rapide, répulsifs adaptés à l’âge"],
    ["Diarrhée", "Moustiques"],
    "Âge",
    "Le jeune enfant se déshydrate vite (SRO à emporter) ; les répulsifs doivent être adaptés à l’âge ; moustiquaire imprégnée.",
    HCSP, saisie=multiple("+Déshydratation rapide", "+Répulsifs adaptés à l’âge", "+Moustiquaire imprégnée", "Vaccin fièvre jaune avant 6 mois", "Chimioprophylaxie par doxycycline")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("voy-b-fv1", "175-09", "prises-en-charge", "Fièvre au retour", "single", 4,
    "Fièvre 2 mois après retour d’Afrique : premier diagnostic ?",
    ["Paludisme"],
    ["Urgence", "Frottis"],
    "Diagnostic",
    "Toute fièvre dans les 3 mois suivant un retour de zone d’endémie est un paludisme jusqu’à preuve du contraire : frottis-goutte épaisse ou test de diagnostic rapide associé au frottis, résultat dans les 2 heures, à répéter si négatif et suspicion persistante. Penser aussi aux fièvres hémorragiques (isolement).",
    SPILF, saisie=unique("+Paludisme", "Grippe", "Dengue", "Fièvre typhoïde")))
C(Carte("voy-b-fv2", "175-09", "biologie", "Frottis négatif", "single", 5,
    "Fièvre au retour, frottis négatif, doute persistant : conduite ?",
    ["Répéter le frottis"],
    ["Parasitémie faible", "12-24 h"],
    "Conduite",
    "Un premier frottis négatif n’élimine pas le paludisme : le répéter (12-24 h) si la suspicion persiste.",
    SPILF, saisie=unique("+Répéter le frottis", "Exclure le paludisme", "Traiter empiriquement en ville", "Sérologie palustre")))
C(Carte("voy-b-fv3", "175-09", "biologie", "Délai du résultat", "single", 4,
    "Frottis-goutte épaisse : délai de rendu ?",
    ["Moins de 2 heures"],
    ["Urgence", "Laboratoire"],
    "Délai",
    "Le diagnostic de paludisme est une urgence biologique : résultat en moins de 2 heures.",
    HCSP, saisie=unique("+Moins de 2 heures", "24 heures", "48 heures", "Une semaine environ")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("voy-n-dia1", "175-14", "germes", "Diarrhée du voyageur", "single", 4,
    "Diarrhée du voyageur : premier germe ?",
    ["E. coli entérotoxinogène"],
    ["Hydrique", "Turista"],
    "Germe",
    "Diarrhée du voyageur : E. coli entérotoxinogène en tête (diarrhée hydrique), puis Campylobacter (résistance aux fluoroquinolones, Asie), Salmonella, Shigella ; plus rarement Vibrio cholerae ; parasites (Giardia, amibes) plus souvent en cas de diarrhée prolongée.",
    PILLY, saisie=unique("+E. coli entérotoxinogène", "Vibrio cholerae", "Clostridioides difficile", "Entamoeba histolytica")))
C(Carte("voy-n-dia2", "175-14", "germes", "Diarrhée prolongée au retour", "single", 5,
    "Diarrhée de plus de 2 semaines au retour : évoquer ?",
    ["Parasite"],
    ["Giardia", "Persistance"],
    "Cause",
    "Une diarrhée prolongée au retour de voyage fait évoquer plus souvent une parasitose (Giardia, Cryptosporidium, Cyclospora, amibes) : examen parasitologique des selles.",
    PILLY, saisie=unique("+Parasite", "E. coli entérotoxinogène", "Toxine staphylococcique", "Norovirus")))
C(Carte("voy-n-dia3", "175-14", "germes", "Campylobacter en Asie", "single", 5,
    "Campylobacter rapporté d’Asie : résistance fréquente ?",
    ["Fluoroquinolones"],
    ["Macrolide", "Asie du Sud-Est"],
    "Résistance",
    "Les Campylobacter d’Asie sont souvent résistants aux fluoroquinolones : préférer l’azithromycine.",
    PILLY, saisie=unique("+Fluoroquinolones", "Azithromycine", "Carbapénèmes", "Aminosides")))
C(Carte("voy-n-ris1", "175-01", "sante-publique", "Risques du voyageur", "multiple", 4,
    "Voyageurs à risque élevé ?",
    ["Migrants visitant leur famille", "Séjour rural", "Femme enceinte", "Immunodéprimé"],
    ["Immunité", "Précarité"],
    "Profils",
    "À risque : migrants retournant voir leur famille (se croyant immunisés), séjours longs en milieu rural ou en conditions précaires, femmes enceintes, enfants, immunodéprimés. Première cause de décès en voyage : accidents. Sources : recommandations sanitaires du HCSP (BEH), Conseils aux voyageurs du ministère des Affaires étrangères, Institut Pasteur.",
    HCSP, saisie=multiple("+Migrants visitant leur famille", "+Séjour rural", "+Femme enceinte", "+Immunodéprimé", "Séjour en hôtel urbain court", "Voyageur d’affaires vacciné")))
C(Carte("voy-n-ris2", "175-01", "sante-publique", "Mortalité en voyage", "single", 4,
    "Voyage : première cause de décès ?",
    ["Accidents"],
    ["Route", "Noyade"],
    "Mortalité",
    "La première cause de décès en voyage reste les accidents (routiers, noyades), devant les maladies cardiovasculaires et loin devant les infections.",
    HCSP, saisie=unique("+Accidents", "Paludisme", "Diarrhées infectieuses", "Rage")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("voy-t-typ1", "175-13", "maladies", "Fièvre typhoïde", "truefalse", 4,
    "Fièvre typhoïde : vrai ou faux ?",
    ["Évaluer"],
    ["Hémocultures", "Féco-oral"],
    "Diagnostic",
    "Salmonella enterica Typhi, transmission féco-orale, incubation 1 à 3 semaines ; fièvre progressivement croissante, céphalées, tuphos, dissociation pouls-température, taches rosées lenticulaires, splénomégalie ; leuconeutropénie ; diagnostic par hémocultures puis coprocultures ; la sérologie de Widal est obsolète.",
    PILLY, saisie=vrai_faux("V Incubation 1 à 3 semaines | Incubation de 2 à 6 heures", "V Fièvre progressivement croissante | Fièvre brutale d’emblée maximale", "V Sérologie de Widal obsolète | Widal : examen de référence")))
C(Carte("voy-t-typ2", "175-13", "biologie", "Diagnostic biologique de la typhoïde", "single", 4,
    "Typhoïde : examen diagnostique de référence ?",
    ["Hémocultures"],
    ["Salmonella", "Première semaine"],
    "Biologie",
    "Hémocultures (positives dès la 1re semaine), puis coprocultures ; leuconeutropénie, cytolyse modérée.",
    PILLY, saisie=unique("+Hémocultures", "Sérologie de Widal", "Goutte épaisse", "ECBU")))
C(Carte("voy-t-typ3", "175-13", "signes", "Signes de la typhoïde", "multiple", 4,
    "Typhoïde : signes cliniques ?",
    ["Taches rosées lenticulaires", "Tuphos", "Dissociation pouls-température"],
    ["Fièvre", "Voyage"],
    "Clinique",
    "Taches rosées lenticulaires, tuphos, dissociation pouls-température, splénomégalie, troubles digestifs.",
    PILLY, saisie=multiple("+Taches rosées lenticulaires", "+Tuphos", "+Dissociation pouls-température", "Escarre d’inoculation", "Ictère franc")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("voy-o-vha1", "175-06", "biologie", "Sérologie VHA avant vaccination", "unique", 4,
    "Voyageur né en zone d’endémie : avant le vaccin hépatite A ?",
    ["Sérologie IgG anti-VHA"],
    ["Immunité naturelle", "Vaccination"],
    "Dosage préalable",
    "Vaccination contre l’hépatite A recommandée avant un séjour dans un pays à hygiène précaire, dès l’âge de 1 an. Une sérologie préalable (IgG anti-VHA totales) est recommandée chez les personnes ayant pu s’immuniser naturellement (nées avant 1945, ayant vécu en zone d’endémie, antécédent d’ictère) pour éviter une vaccination inutile.",
    HCSP, saisie=unique("+Sérologie IgG anti-VHA", "IgM anti-VHA", "PCR VHA", "Vaccin sans bilan")))
C(Carte("voy-o-vha2", "175-06", "prises-en-charge", "Vaccin hépatite A du voyageur", "truefalse", 3,
    "Vaccin hépatite A du voyageur : vrai ou faux ?",
    ["Évaluer"],
    ["Hygiène", "Âge"],
    "Vaccin",
    "Recommandé avant un séjour dans un pays à hygiène précaire, dès l’âge de 1 an ; sérologie préalable si immunisation naturelle possible (naissance avant 1945, enfance en zone d’endémie, antécédent d’ictère).",
    HCSP, saisie=vrai_faux("V Possible dès 1 an | Possible dès la naissance", "V Sérologie si immunité naturelle possible | Sérologie chez chaque voyageur", "V Pays à hygiène précaire | Pays à hygiène excellente")))
C(Carte("voy-o-fhv1", "175-12", "prises-en-charge", "Suspicion de fièvre hémorragique virale", "multiple", 4,
    "Fièvre au retour d’une zone d’épidémie d’Ebola : conduite ?",
    ["Isolement immédiat", "Appel du SAMU-centre 15", "Laboratoire de haute sécurité"],
    ["21 jours", "Référent"],
    "Conduite",
    "FHV suspectée devant une fièvre dans les 21 jours suivant un séjour en zone d’épidémie (Ebola, Marburg, Lassa, Crimée-Congo) : isolement, ne pas adresser aux urgences par ses propres moyens, appel au SAMU-centre 15 et à l’infectiologue référent ; analyses dans un laboratoire de haute sécurité (P4, centre national de référence).",
    HCSP, saisie=multiple("+Isolement immédiat", "+Appel du SAMU-centre 15", "+Laboratoire de haute sécurité", "Orientation aux urgences par ses moyens", "Prélèvements au laboratoire de ville")))
C(Carte("voy-o-fhv2", "175-12", "seuils", "FHV : délai après le séjour", "unique", 4,
    "Fièvre hémorragique virale : délai maximal après le retour ?",
    ["21 jours"],
    ["Incubation", "Ebola"],
    "Délai",
    "L’incubation des fièvres hémorragiques virales (Ebola) ne dépasse pas 21 jours : une fièvre au-delà de 21 jours après le séjour élimine ce diagnostic.",
    HCSP, saisie=unique("+21 jours", "48 heures", "3 mois", "1 an")))
C(Carte("voy-o-cut1", "175-18", "maladies", "Lésion cutanée au retour de voyage", "match", 4,
    "Lésion cutanée au retour et diagnostic : appariez.",
    ["Appariement"],
    ["Tropiques", "Interrogatoire"],
    "Orientation",
    "Démarche : interrogatoire (zone, délai d’apparition, piqûres d’insectes, contacts animaux, baignades, relations sexuelles). Sillon serpigineux : larva migrans cutanée ankylostomienne. Escarre noirâtre : rickettsiose. Furoncle avec orifice : myiase. Ulcération chronique : leishmaniose.",
    PILLY, saisie=appariement(("Sillon serpigineux", "Larva migrans"), ("Escarre noirâtre", "Rickettsiose"), ("Furoncle avec orifice", "Myiase"), ("Ulcération chronique", "Leishmaniose"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("voy-i-vac1", "175-05", "prises-en-charge", "Vaccins du voyageur", "match", 4,
    "Vaccin du voyageur et indication : appariez.",
    ["Appariement"],
    ["Destination", "Conseil"],
    "Voyage",
    "Fièvre jaune : Afrique intertropicale et Amazonie, obligatoire pour certains pays. Méningocoque ACYW : ceinture africaine de la méningite, pèlerinage. Encéphalite japonaise : séjour rural prolongé en Asie. Rage en préexposition : séjours isolés prolongés. Typhoïde, hépatite A selon l’hygiène.",
    HCSP, saisie=appariement(("Fièvre jaune", "Afrique intertropicale"), ("Méningocoque ACYW", "Ceinture de la méningite"), ("Encéphalite japonaise", "Asie rurale"), ("Rage", "Séjour isolé prolongé"))))
C(Carte("voy-i-fie1", "175-11", "signes", "Courbe thermique au retour", "match", 5,
    "Profil thermique et cause : appariez.",
    ["Appariement"],
    ["Retour", "Tropiques"],
    "Fièvre",
    "Fièvre tierce (J1, J3) : P. vivax, ovale. Fièvre quarte (J1, J4) : P. malariae. P. falciparum : fièvre souvent irrégulière. Fièvre biphasique : leptospirose, dengue. L’analyse de la courbe est un argument d’orientation, insuffisant à elle seule.",
    PILLY, saisie=appariement(("Fièvre tierce", "Plasmodium vivax"), ("Fièvre quarte", "Plasmodium malariae"), ("Fièvre irrégulière", "Plasmodium falciparum"), ("Fièvre biphasique", "Leptospirose"))))
C(Carte("voy-i-fie2", "175-11", "signes", "Courbe thermique : limites", "unique", 5,
    "Fièvre au retour du Mali sans rythme régulier : paludisme à falciparum ?",
    ["Possible"],
    ["Irrégulière", "Frottis"],
    "Rythme",
    "P. falciparum donne une fièvre souvent irrégulière, sans périodicité : l’analyse de la courbe est un argument d’orientation, jamais suffisant. Frottis et goutte épaisse en urgence.",
    PILLY, saisie=unique("+Possible", "Exclu", "Exclu sans fièvre tierce", "Exclu sans fièvre quarte")))
C(Carte("voy-i-inc1", "175-10", "seuils", "Incubation et fièvre au retour", "match", 5,
    "Durée d’incubation et cause : appariez.",
    ["Appariement"],
    ["Délai", "Retour"],
    "Incubation",
    "Incubation courte (< 7 jours) : dengue, chikungunya, rickettsioses. 1 à 3 semaines : paludisme à falciparum, leptospirose, typhoïde. 3 à 6 semaines : hépatites virales. Des mois voire des années : P. vivax, ovale, malariae, tuberculose, leishmaniose viscérale. Paludisme impossible moins de 7 jours après la première exposition ; P. falciparum la plupart dans les 2 mois.",
    PILLY, saisie=appariement(("Moins de 7 jours", "Dengue"), ("1 à 3 semaines", "Leptospirose"), ("3 à 6 semaines", "Hépatite A"), ("Plusieurs mois", "Paludisme à vivax"))))
C(Carte("voy-i-inc2", "175-10", "seuils", "Paludisme : délai minimal", "unique", 4,
    "Fièvre 4 jours après l’arrivée en zone d’endémie : paludisme ?",
    ["Impossible"],
    ["Incubation", "Sporozoïtes"],
    "Délai",
    "Un paludisme est impossible moins de 7 jours après la première exposition (incubation minimale) ; P. falciparum survient la plupart du temps dans les 2 mois suivant le retour.",
    PILLY, saisie=unique("+Impossible", "Très probable", "Probable si fièvre tierce", "Fréquent chez l’enfant")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("voy-l-par1", "175-07", "prises-en-charge", "Prévention des parasitoses du voyageur", "match", 3,
    "Mode de transmission et conseil : appariez.",
    ["Appariement"],
    ["Voyage", "Tropiques"],
    "Conseils",
    "Transmission transcutanée (larva migrans cutanée, anguillulose, ankylostomose) : ne pas marcher pieds nus ni s’allonger directement sur le sable, utiliser une serviette ou un transat ; éviter les baignades en eau douce (bilharziose). Transmission éco-orale : eau en bouteille capsulée, lavage des mains, épluchage des crudités, cuisson des aliments.",
    HCSP, saisie=appariement(("Larva migrans cutanée", "Pas de contact direct avec le sable"), ("Bilharziose", "Éviter les baignades en eau douce"), ("Amœbose", "Épluchage des crudités"))))
C(Carte("voy-l-dia1", "175-16", "biologie", "Diagnostic des parasitoses intestinales", "match", 4,
    "Parasitose et élément diagnostique : appariez.",
    ["Appariement"],
    ["Coprologie", "Parasites"],
    "Diagnostic",
    "Amœbose intestinale : selles glairo-sanglantes, formes hématophages dans des selles fraîches ; amœbicide tissulaire (métronidazole) puis amœbicide de contact. Abcès amibien du foie : sérologie et échographie. Giardiose : kystes à l’examen parasitologique des selles. Anguillulose : larva currens, larves dans les selles (Baermann).",
    SPILF, saisie=appariement(("Amœbose intestinale", "Formes hématophages"), ("Giardiose", "Kystes dans les selles"), ("Anguillulose", "Larva currens"), ("Abcès amibien du foie", "Sérologie positive"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("voy-a-par1", "175-17", "biologie", "Recherches parasitologiques", "match", 3,
    "Parasitose et examen : appariez.",
    ["Appariement"],
    ["Retour", "Tropiques"],
    "Examens",
    "Helminthoses et protozooses intestinales : examen parasitologique des selles 3 fois. Bilharziose : sérologie positive après 6 à 8 semaines, recherche d’œufs dans les urines ou les selles. Anguillulose : sérologie, extraction des larves (Baermann), et traitement présomptif par ivermectine avant corticoïdes ou immunosuppresseurs chez tout sujet ayant séjourné en zone d’endémie.",
    PILLY, saisie=appariement(("Helminthose intestinale", "Selles 3 fois"), ("Bilharziose", "Sérologie à 6-8 semaines"), ("Anguillulose", "Extraction des larves"))))
C(Carte("voy-a-par2", "175-17", "biologie", "Bilharziose : sérologie", "unique", 3,
    "Baignade en eau douce africaine : délai de positivité de la sérologie bilharzienne ?",
    ["6 à 8 semaines"],
    ["Schistosomes", "Eau douce"],
    "Examens",
    "La sérologie de bilharziose se positive après 6 à 8 semaines : la tester trop tôt donne un faux négatif.",
    PILLY, saisie=unique("+6 à 8 semaines", "24 heures", "1 an", "3 jours")))
C(Carte("voy-a-der1", "175-19", "maladies", "Dermatoses d’importation", "match", 3,
    "Dermatose et aspect : appariez.",
    ["Appariement"],
    ["Voyage", "Tropiques"],
    "Dermatoses",
    "Tungose : papule blanchâtre centrée par un point noir (orteils). Larva migrans cutanée : sillon serpigineux, aux fesses ou aux pieds après contact avec le sable. Leishmaniose cutanée : ulcération à bordure infiltrée sur une zone découverte, après piqûre de phlébotome. Rickettsiose : escarre d’inoculation (tache noire).",
    PILLY, saisie=appariement(("Tungose", "Papule centrée d’un point noir"), ("Larva migrans", "Sillon après contact avec le sable"), ("Leishmaniose cutanée", "Ulcération à bordure infiltrée"), ("Rickettsiose", "Tache noire"))))
C(Carte("voy-a-der2", "175-19", "germes", "Leishmaniose cutanée", "unique", 3,
    "Ulcération indolore à bordure infiltrée au retour du Maghreb : vecteur ?",
    ["Phlébotome"],
    ["Zone découverte", "Leishmania"],
    "Dermatose",
    "La leishmaniose cutanée est transmise par la piqûre de phlébotome ; elle donne une ulcération chronique à bordure infiltrée sur une zone découverte.",
    PILLY, saisie=unique("+Phlébotome", "Anophèle", "Tique Ixodes", "Puce du rat")))
C(Carte("voy-a-inf1", "175-04", "maladies", "Infections du voyageur", "truefalse", 3,
    "Infections du voyageur en zone tropicale : vrai ou faux ?",
    ["Évaluer"],
    ["Diarrhée", "Retour"],
    "Épidémiologie",
    "La diarrhée du voyageur est la plus fréquente (20 à 60 % des voyageurs selon la destination) ; puis dermatoses (larva migrans, pyodermites), infections respiratoires. Le paludisme est moins fréquent mais c’est la première cause de fièvre au retour d’Afrique subsaharienne ; dengue en Asie et Amériques ; morsures exposant à la rage.",
    PILLY, saisie=vrai_faux("V Diarrhée la plus fréquente | Paludisme le plus fréquent", "V Paludisme : 1re fièvre au retour d’Afrique | Dengue : 1re fièvre au retour d’Afrique", "V Morsures exposant à la rage | Rage absente des tropiques")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("voy-r2-dia1", "175-15", "prises-en-charge", "Diarrhée au retour de voyage", "truefalse", 3,
    "Diarrhée au retour de voyage : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Voyage", "Selles"],
    "Démarche",
    "Recherche de paludisme si fièvre au retour de zone d’endémie (frottis-goutte épaisse). Coprocultures si syndrome dysentérique, fièvre ou persistance au-delà de quelques jours ; examen parasitologique des selles à répéter 3 fois si diarrhée prolongée au-delà de 7 jours.",
    PILLY, saisie=vrai_faux("V Fièvre : chercher un paludisme | Fièvre : attendre une semaine", "V Parasitologie des selles 3 fois | Parasitologie unique suffisante", "V Dysenterie : coproculture | Dysenterie : surveillance simple")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("voy-s2-prv1", "175-02", "prises-en-charge", "Avant un voyage : prévention", "multiple", 2,
    "Mesures préventives avant un voyage tropical ?",
    ["Vêtements couvrants imprégnés", "Aliments cuits et fruits pelés", "Adaptation des traitements chroniques", "Prévention de la thrombose en vol long"],
    ["Voyage", "Conseil"],
    "Départ",
    "Avant un voyage : adaptation des traitements chroniques (ordonnance, décalage horaire), hygiène alimentaire (aliments cuits, fruits pelés, eau en bouteille), protection contre les moustiques (répulsifs, vêtements couvrants imprégnés, moustiquaire), chimioprophylaxie du paludisme si indiquée (atovaquone-proguanil, doxycycline), vaccins, prévention de la thrombose lors des vols longs.",
    HCSP, saisie=multiple("+Vêtements couvrants imprégnés", "+Aliments cuits et fruits pelés", "+Adaptation des traitements chroniques", "+Prévention de la thrombose en vol long", "Glaçons dans les boissons", "Arrêt des anticoagulants")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("voy-u2-vfr1", "175-03", "sante-publique", "Voyageurs fragiles", "multiple", 2,
    "Voyageurs à risque particulier ?",
    ["Migrants rendant visite à leur famille (VFR)", "Femme enceinte", "Immunodéprimé", "Splénectomisé"],
    ["Voyage", "Tropiques"],
    "Fragilité",
    "Fragilité particulière : femmes enceintes (risque de paludisme grave, voire report du voyage), enfants, immunodéprimés et splénectomisés (infections plus graves), sujets âgés, insuffisants d’organe. Les migrants retournant au pays voir leurs proches (visiting friends and relatives) ont peu recours à la chimioprophylaxie et représentent la majorité des paludismes d’importation.",
    PILLY, saisie=multiple("+Migrants rendant visite à leur famille (VFR)", "+Femme enceinte", "+Immunodéprimé", "+Splénectomisé", "Adulte jeune sans antécédent", "Voyage d’affaires de 2 jours à Londres")))
C(Carte("voy-u2-fie1", "175-08", "maladies", "Fièvre au retour de voyage", "truefalse", 2,
    "Fièvre au retour de voyage : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Retour", "Tropiques"],
    "Démarche",
    "Toute fièvre au retour de zone d’endémie palustre est un paludisme jusqu’à preuve du contraire (risque vital pour P. falciparum) : frottis-goutte épaisse en urgence. Autres causes tropicales : dengue, arboviroses, typhoïde, amoebose hépatique, rickettsioses, fièvres hémorragiques virales. Ne pas oublier les causes cosmopolites (pyélonéphrite, grippe, pneumopathie).",
    PILLY, saisie=vrai_faux("V Paludisme à éliminer en urgence | Paludisme à évoquer après les causes banales", "V Penser aussi aux causes cosmopolites | Causes cosmopolites exclues au retour", "V P. falciparum met en jeu le pronostic vital | P. vivax est l’espèce la plus grave")))
C(Carte("voy-u2-dia1", "175-14", "germes", "Diarrhée d’importation", "match", 3,
    "Associer chaque agent de diarrhée du voyageur à son type.",
    ["Appariement"],
    ["Turista", "Voyageur"],
    "Étiologies",
    "Diarrhée d’importation : surtout bactérienne, E. coli entérotoxinogène (diarrhée hydrique), puis Campylobacter, Salmonella, Shigella (syndrome dysentérique), plus rarement Vibrio cholerae. Parasites si diarrhée prolongée : Giardia intestinalis, Entamoeba histolytica (dysenterie amibienne), cryptosporidies : examen parasitologique des selles.",
    PILLY, saisie=appariement(("E. coli entérotoxinogène", "Diarrhée hydrique"), ("Shigella", "Syndrome dysentérique"), ("Giardia intestinalis", "Diarrhée prolongée"), ("Vibrio cholerae", "Selles eau de riz"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("voy-w2-dem1", "175-09", "biologie", "Fièvre au retour : démarche", "truefalse", 3,
    "Fièvre au retour de zone d’endémie palustre : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Voyage", "Frottis"],
    "Démarche",
    "Toute fièvre dans les 3 mois suivant un retour de zone d’endémie est un paludisme jusqu’à preuve du contraire : frottis-goutte épaisse (ou test de diagnostic rapide associé au frottis) en urgence. Un premier frottis négatif n’élimine pas le paludisme : le répéter si suspicion persistante (thrombopénie évocatrice). Penser aussi aux fièvres hémorragiques (isolement) et aux causes cosmopolites.",
    PILLY, saisie=vrai_faux("V Fenêtre de 3 mois après le retour | Fenêtre de 7 jours après le retour", "V Premier frottis négatif : répéter | Premier frottis négatif : paludisme exclu", "V Thrombopénie évocatrice | Polyglobulie évocatrice")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("voy-y2-prv1", "175-07", "prises-en-charge", "Prévention des parasitoses du voyage", "match", 2,
    "Associer chaque conseil au risque prévenu.",
    ["Appariement"],
    ["Voyage", "Parasite"],
    "Prévention",
    "Transmission éco-orale : lavage des mains, eau en bouteille capsulée, cuisson des aliments, fruits épelés. Transmission transcutanée : pas de baignade en eau douce (bilharziose), chaussures fermées sur sol humide (anguillulose, ankylostome), ne pas marcher pieds nus sur le sable (larva migrans), utiliser une serviette pour s’allonger, repassage du linge (myiase).",
    PILLY, saisie=appariement(("Pas de baignade en eau douce", "Bilharziose"), ("Chaussures sur sol humide", "Anguillulose"), ("Repassage du linge séché dehors", "Myiase"), ("Cuisson des aliments", "Amœbose"))))
C(Carte("voy-y2-cut1", "175-18", "signes", "Lésion cutanée au retour de voyage", "multiple", 2,
    "Dermatose au retour de voyage : interrogatoire ?",
    ["Baignades", "Contacts animaux", "Relations sexuelles"],
    ["Voyage", "Peau"],
    "Anamnèse",
    "Démarche : interrogatoire (zone visitée, activités, baignades, marche pieds nus, piqûres d’insectes, contacts animaux, relations sexuelles, délai d’apparition), examen clinique, puis examens orientés (prélèvement bactériologique, biopsie, examen parasitologique, sérologies).",
    PILLY, saisie=multiple("+Baignades", "+Contacts animaux", "+Relations sexuelles", "Groupe sanguin", "Couleur des yeux")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("voy-c3-vfr1", "175-03", "sante-publique", "VFR : paludisme", "unique", 2,
    "Migrants retournant au pays voir leurs proches : particularité ?",
    ["Peu de chimioprophylaxie"],
    ["Voyage", "Migrant"],
    "Particularité",
    "Voyageurs à risque particulier : migrants retournant au pays voir leurs proches (VFR, visiting friends and relatives), qui ont peu recours à la chimioprophylaxie et représentent la majorité des paludismes d’importation ; femmes enceintes (risque de paludisme grave, vaccins vivants contre-indiqués, voire report du voyage) ; enfants, sujets âgés, immunodéprimés (infections plus graves).",
    HCSP, saisie=unique("+Peu de chimioprophylaxie", "Immunité protectrice durable", "Risque nul de paludisme grave", "Vaccination antipalustre exigée à la frontière")))
C(Carte("voy-c3-imd1", "175-03", "prises-en-charge", "Voyageur immunodéprimé", "multiple", 2,
    "Voyageur immunodéprimé : précautions ?",
    ["Pas de vaccin vivant", "Hygiène alimentaire", "Consultation avant le départ"],
    ["Voyage", "Immunodépression"],
    "Précautions",
    "Voyageur immunodéprimé : consultation spécialisée avant le départ, vaccins vivants (fièvre jaune, ROR) contre-indiqués, mise à jour des vaccins inactivés, hygiène alimentaire stricte, chimioprophylaxie du paludisme selon la zone, infections plus graves ; certification de contre-indication à la fièvre jaune si besoin.",
    HCSP, saisie=multiple("+Pas de vaccin vivant", "+Hygiène alimentaire", "+Consultation avant le départ", "Antibioprophylaxie des diarrhées dès le départ", "Vaccin contre la fièvre jaune systématique")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("voy-d3-pal1", "175-02", "prises-en-charge", "Voyage : prévention antivectorielle", "multiple", 1,
    "Voyage en zone tropicale : protection antivectorielle ?",
    ["Répulsif cutané", "Moustiquaire imprégnée", "Vêtements imprégnés"],
    ["Voyage", "Moustiques"],
    "Protection",
    "Avant un voyage : consultation 4 à 6 semaines avant le départ, mise à jour des vaccinations, adaptation du traitement des maladies chroniques ; protection antivectorielle (répulsifs cutanés, vêtements couvrants imprégnés, moustiquaire imprégnée la nuit), chimioprophylaxie antipaludique selon la zone, hygiène alimentaire (eau en bouteille capsulée, aliments cuits) et des mains.",
    PILLY, saisie=multiple("+Répulsif cutané", "+Moustiquaire imprégnée", "+Vêtements imprégnés", "Bracelet anti-moustique", "Vitamine B1 orale")))
C(Carte("voy-d3-fie1", "175-08", "maladies", "Fièvre au retour : incubation", "match", 2,
    "Maladie d’importation et incubation : appariez.",
    ["Appariement"],
    ["Voyage", "Fièvre"],
    "Incubation",
    "Fièvre au retour de voyage : paludisme d’abord (à P. falciparum, incubation ≥ 7 jours, le plus souvent < 2 mois), dengue et arboviroses (incubation < 7 jours), typhoïde (1 à 3 semaines), rickettsioses, leptospirose, amibiase hépatique (semaines à mois) ; penser aussi aux infections cosmopolites ; une fièvre débutant moins de 7 jours après l’arrivée en zone d’endémie n’est pas un paludisme.",
    PILLY, saisie=appariement(("Dengue", "Moins de 7 jours"), ("Paludisme à P. falciparum", "7 jours à 2 mois"), ("Abcès amibien du foie", "Plusieurs mois"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("voy-e3-src1", "175-01", "sante-publique", "Voyage : sources d’information", "unique", 2,
    "Recommandations sanitaires aux voyageurs : source officielle française ?",
    ["Bulletin épidémiologique hebdomadaire annuel"],
    ["Voyage", "Conseil"],
    "Source",
    "Voyageurs à risque : migrants visitant leur famille (VFR), séjours longs, aventureux, immunodéprimés, femmes enceintes ; première cause de décès en voyage : accidents (route, noyade) ; sources : recommandations sanitaires aux voyageurs (HCSP, BEH annuel), centres de vaccinations internationales, Institut Pasteur.",
    HCSP, saisie=unique("+Bulletin épidémiologique hebdomadaire annuel", "Vidal", "Thésaurus des interactions médicamenteuses ANSM", "Notice du médicament")))
C(Carte("voy-e3-dia1", "175-14", "germes", "Diarrhée du voyageur : invasive", "multiple", 2,
    "Diarrhée du voyageur : agents invasifs ?",
    ["Shigella", "Campylobacter", "Salmonella"],
    ["Voyage", "Selles"],
    "Agents",
    "Étiologies des diarrhées d’importation : E. coli entérotoxinogène (cholériforme, la plus fréquente), agents invasifs (Campylobacter, souvent résistant aux fluoroquinolones en Asie ; Shigella ; Salmonella), virus (norovirus), parasites si > 2 semaines (Giardia, amibes, cryptosporidies).",
    PILLY, saisie=multiple("+Shigella", "+Campylobacter", "+Salmonella", "E. coli entérotoxinogène", "Norovirus")))
C(Carte("voy-e3-fhv1", "175-12", "biologie", "Fièvre hémorragique : prélèvements", "multiple", 3,
    "Suspicion de fièvre hémorragique virale : précautions des prélèvements ?",
    ["Équipement de protection", "Triple emballage", "Laboratoire de haute sécurité"],
    ["Voyage", "Sang"],
    "Précautions",
    "Suspicion de fièvre hémorragique virale (Ebola, Lassa, Marburg, CCHF) : retour < 21 jours d’une zone d’épidémie ; isolement, appel du SAMU et de l’infectiologue référent ; prélèvements limités, réalisés avec équipement de protection, triple emballage, transport vers un laboratoire P4 (CNR) ; rechercher d’abord le paludisme.",
    PILLY, saisie=multiple("+Équipement de protection", "+Triple emballage", "+Laboratoire de haute sécurité", "Bilan complet au laboratoire de ville", "Envoi par courrier simple")))
C(Carte("voy-e3-cut1", "175-18", "maladies", "Dermatose de retour : larva migrans", "unique", 2,
    "Retour des tropiques, sillon serpigineux du pied après plage : diagnostic ?",
    ["Larva migrans cutanée"],
    ["Voyage", "Peau"],
    "Diagnostic",
    "Lésion cutanée au retour : interrogatoire (baignades, marche pieds nus, piqûres, contacts sexuels), aspect (sillon, nodule, ulcération, escarre) ; larva migrans cutanée ankylostomienne (sillon serpigineux mobile, pied, plage), myiase, tungose, leishmaniose cutanée (ulcération indolore), rickettsiose (escarre).",
    PILLY, saisie=unique("+Larva migrans cutanée", "Leishmaniose cutanée", "Tungose", "Myiase furonculoïde à Cordylobia")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("voy-h3-vfr1", "175-03", "sante-publique", "Voyageurs VFR", "truefalse", 2,
    "Migrants voyageant voir leurs proches (VFR) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Voyage", "Moustique"],
    "VFR",
    "Les VFR (visiting friends and relatives) représentent la majorité des paludismes d’importation : ils ont peu recours à la chimioprophylaxie ; voyageurs à risque particulier : femme enceinte (risque de paludisme grave, voire report du voyage), immunodéprimés, âgés ; mise à jour des vaccins inactivés.",
    HCSP, saisie=vrai_faux("V Majorité des paludismes d’importation | Minorité des paludismes d’importation", "V Peu de recours à la chimioprophylaxie | Recours fréquent à la chimioprophylaxie", "F Protégés par une immunité durable | Pas d’immunité durable après l’expatriation")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-175-01", "175-05", "sante-publique", "Voyage", "unique", 5,
    "Vaccin contre la fièvre jaune : délai avant l’entrée en zone ?",
    ["10 jours"],
    ["Centre agréé", "Validité à vie"],
    "Échéance",
    "Le certificat est valable 10 jours après l’injection, puis à vie.",
    ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr"), saisie=unique("+10 jours", "3 heures", "1 mois", "6 mois")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-175-02", "175-05", "sante-publique", "Voyageur", "unique", 7,
    "Pèlerinage à La Mecque : quel vaccin exigé pour le visa ?",
    ["Méningocoque ACYW"],
    ["Certificat de moins de 3 ou 5 ans", "Foule"],
    "Vaccination",
    "À faire au moins 10 jours avant l’arrivée.",
    ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr"), saisie=unique("+Méningocoque ACYW", "Hépatite A", "Typhoïde", "Encéphalite japonaise")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-175-03", "175-02", "sante-publique", "Voyage", "unique", 7,
    "Vol de plus de 6 heures avec antécédent de phlébite : quelle prévention ?",
    ["Chaussettes de compression"],
    ["Boire, bouger", "HBPM au cas par cas"],
    "Santé publique",
    "Classe 2.",
    ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr"), saisie=unique("+Chaussettes de compression", "Aspirine systématique", "Antibiotique", "Vitamine K")))
C(Carte("v70-175-04", "175-05", "medicaments", "Voyage", "unique", 7,
    "Rage : que change la vaccination préventive après morsure ?",
    ["Pas d’immunoglobulines"],
    ["Deux rappels, J0 et J3", "Séjour isolé"],
    "Traitement",
    "Lavage au savon 15 minutes toujours.",
    ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr"), saisie=unique("+Pas d’immunoglobulines", "Aucune injection", "Pas de lavage", "Traitement plus long")))
C(Carte("v70-175-05", "175-08", "signes", "Voyage", "unique", 7,
    "Fièvre et hépatomégalie douloureuse au retour des tropiques : quelle parasitose ?",
    ["Amibiase hépatique"],
    ["Douleur à l’ébranlement", "Sérologie, échographie"],
    "Sémiologie",
    "Métronidazole puis amœbicide de contact.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+Amibiase hépatique", "Giardiose", "Schistosomiase urinaire", "Oxyurose")))
C(Carte("v70-175-06", "175-08", "signes", "Voyage", "unique", 7,
    "Tache noire, fièvre et adénopathie après un safari : quelle maladie ?",
    ["Rickettsiose africaine"],
    ["Tique", "Escarres multiples"],
    "Sémiologie",
    "Doxycycline.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+Rickettsiose africaine", "Dengue", "Paludisme", "Typhoïde")))
C(Carte("v70-175-07", "175-09", "signes", "Voyage", "unique", 7,
    "Fièvre au retour : quel délai élimine presque la dengue ?",
    ["Plus de 14 jours"],
    ["Incubation 4 à 10 jours", "Aedes"],
    "Échéance",
    "Paludisme : reste possible des mois.",
    ("SPILF · Recommandations paludisme d’importation (2017) et fièvre au retour de voyage", "https://www.infectiologie.com"), saisie=unique("+Plus de 14 jours", "Plus de 2 jours", "Plus de 5 jours", "Plus de 12 heures")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-175-08", "175-06", "sante-publique", "Voyage", "unique", 7,
    "Vaccin de l’hépatite A : combien de temps avant le départ au plus tard ?",
    ["15 jours"],
    ["Une dose suffit pour partir", "Rappel 6-12 mois après"],
    "Délai",
    "Protection durable.",
    ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr"), saisie=unique("+15 jours", "24 heures", "6 mois", "3 mois")))
C(Carte("v70-175-09", "175-12", "prises-en-charge", "Fièvres hémorragiques", "unique", 7,
    "Fièvre au retour d’une zone d’Ebola : quelle maladie courante chercher d’abord ?",
    ["Paludisme"],
    ["Test rapide en isolement", "Peut coexister"],
    "Prise en charge",
    "Laboratoire P4 pour le virus.",
    ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr"), saisie=unique("+Paludisme", "Tuberculose", "Leishmaniose", "Amoebose")))
C(Carte("v70-175-10", "175-13", "complications", "Typhoïde", "unique", 7,
    "Typhoïde, troisième semaine : quelle complication digestive ?",
    ["Perforation du grêle"],
    ["Plaques de Peyer", "Hémorragie possible"],
    "Repère",
    "C3G ou azithromycine.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+Perforation du grêle", "Volvulus", "Cirrhose", "Pancréatite")))
C(Carte("v70-175-11", "175-16", "medicaments", "Parasitoses intestinales", "unique", 7,
    "Giardiose : quel traitement ?",
    ["Métronidazole"],
    ["Nitro-imidazolé", "Ballonnement, selles grasses"],
    "Repère",
    "Tinidazole : dose unique.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+Métronidazole", "Ciprofloxacine", "Pyrantel", "Mébendazole")))
C(Carte("v70-175-12", "175-17", "medicaments", "Parasitoses", "unique", 7,
    "Bilharziose : quel traitement ?",
    ["Praziquantel"],
    ["Dose unique, adultes seuls sensibles", "Pas en phase d’invasion"],
    "Repère",
    "À distance de 6-8 semaines.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+Praziquantel", "Métronidazole", "Ivermectine", "Chloroquine")))
C(Carte("v70-175-13", "175-19", "medicaments", "Dermatoses d’importation", "unique", 7,
    "Larva migrans cutanée : quel traitement oral ?",
    ["Ivermectine en dose unique"],
    ["Ou albendazole 3 jours", "Prurit vite calmé"],
    "Repère",
    "Prévention : chaussures, serviette.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+Ivermectine en dose unique", "Praziquantel", "Terbinafine", "Doxycycline")))
C(Carte("v71-175-01", "175-05", "seuils", "Certificat antiamaril", "unique", 7,
    "Fièvre jaune : quelle est la durée de validité du certificat international de vaccination ?",
    ["À vie"],
    ["Valable dès le dixième jour", "Centre agréé"],
    "Durée",
    "Depuis 2016, une seule dose suffit au regard du règlement sanitaire international. Une seconde dose reste conseillée dans certains cas (immunodépression, première dose avant 2 ans).",
    ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr"), saisie=unique("+À vie", "1 an", "5 ans", "10 ans")))
C(Carte("v71-175-02", "175-08", "mecanismes", "Phase critique de la dengue", "unique", 8,
    "Dengue : à quel moment surveiller la fuite plasmatique ?",
    ["À la chute de la fièvre"],
    ["Entre le quatrième et le sixième jour", "Hématocrite qui monte"],
    "Moment",
    "La phase critique débute quand la fièvre tombe : douleurs abdominales, vomissements, hémoconcentration et thrombopénie annoncent la forme grave.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+À la chute de la fièvre", "Avant la fièvre", "Au premier jour", "Après deux semaines")))
C(Carte("v71-175-03", "175-16", "medicaments", "Anaérobies et parasites", "unique", 3,
    "Quel antibiotique traite vaginose, amibes et anaérobies ?",
    ["Métronidazole"],
    ["Effet antabuse", "Goût métallique"],
    "Antibiotique",
    "La giardiose y répond aussi, avec une seconde cure à quinze jours.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+Métronidazole", "Amoxicilline", "Doxycycline", "Fosfomycine")))
C(Carte("v71-175-04", "175-08", "etiologies", "Banal, même après les tropiques", "unique", 3,
    "Fièvre du voyageur, bilan tropical négatif : quelle origine reste probable ?",
    ["Infection cosmopolite"],
    ["Paludisme écarté", "Radiographie et ECBU"],
    "Origine",
    "Grippe, pneumonie et pyélonéphrite sont fréquentes au retour.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+Infection cosmopolite", "Arbovirose tardive", "Parasitose intestinale", "Fièvre hémorragique virale")))
C(Carte("v71-175-05", "175-08", "maladies", "Un foie à ne pas secouer", "unique", 3,
    "Quelle maladie tropicale donne un abcès du foie couleur chocolat ?",
    ["Amibiase hépatique"],
    ["Douleur à l’ébranlement", "Sérologie positive"],
    "Maladie",
    "Le métronidazole en est le traitement de référence.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+Amibiase hépatique", "Hydatidose compliquée", "Paludisme viscéral", "Bilharziose à Schistosoma mansoni")))
C(Carte("v71-175-06", "175-08", "maladies", "Une croûte noire au mollet", "unique", 4,
    "Escarre d’inoculation après une piqûre de tique en brousse : quelle maladie ?",
    ["Rickettsiose africaine"],
    ["Adénopathie satellite", "Doxycycline"],
    "Maladie",
    "Les escarres sont souvent multiples.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+Rickettsiose africaine", "Borréliose de Lyme", "Maladie du sommeil", "Fièvre hémorragique de Crimée")))
C(Carte("v71-175-07", "175-08", "complications", "La phase critique", "unique", 3,
    "Dengue : quand survient la phase critique ?",
    ["À la chute de la fièvre"],
    ["Hématocrite qui monte", "Douleurs abdominales"],
    "Moment",
    "Elle se situe entre le 3e et le 7e jour.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+À la chute de la fièvre", "Dès la première heure", "Pendant l’incubation", "Trois semaines après la guérison")))
C(Carte("v71-175-08", "175-09", "maladies", "Même longtemps après", "unique", 1,
    "Fièvre et thrombopénie après un voyage en zone tropicale : quelle maladie éliminer ?",
    ["Paludisme"],
    ["Trois mois surtout", "Chimioprophylaxie incomplète"],
    "Maladie",
    "Une prophylaxie bien prise ne l’élimine pas.",
    ("SPILF · Recommandations paludisme d’importation (2017) et fièvre au retour de voyage", "https://www.infectiologie.com"), saisie=unique("+Paludisme", "Fièvre typhoïde", "Hépatite A", "Leptospirose")))
C(Carte("v71-175-09", "175-09", "seuils", "Un résultat qui n’attend pas", "unique", 1,
    "Recherche de Plasmodium demandée en urgence : quel délai de réponse exiger ?",
    ["Moins de 2 heures"],
    ["Frottis et goutte épaisse", "Laboratoire de garde"],
    "Délai",
    "Un test négatif est refait si le doute persiste.",
    ("SPILF · Recommandations paludisme d’importation (2017) et fièvre au retour de voyage", "https://www.infectiologie.com"), saisie=unique("+Moins de 2 heures", "Moins de 24 heures", "Moins de 12 heures", "Moins de 48 heures")))
C(Carte("v71-175-10", "175-09", "seuils", "Un calendrier qui innocente", "unique", 2,
    "Arbovirose suspectée : au-delà de quel délai après le retour l’écarter ?",
    ["Plus de 14 jours"],
    ["Incubation courte", "Dengue, chikungunya"],
    "Délai",
    "L’incubation de la dengue est de 3 à 14 jours.",
    ("SPILF · Recommandations paludisme d’importation (2017) et fièvre au retour de voyage", "https://www.infectiologie.com"), saisie=unique("+Plus de 14 jours", "Plus de 48 heures", "Plus de 5 jours", "Plus de 3 jours")))
C(Carte("v71-175-11", "175-06", "biologie", "Peut-être déjà protégé", "unique", 2,
    "Adulte né au Mali, départ prochain : quel dosage évite un vaccin hépatite A inutile ?",
    ["Sérologie IgG anti-VHA"],
    ["Immunité ancienne", "Immunité à vie"],
    "Dosage",
    "L’immunité acquise dure toute la vie.",
    ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr"), saisie=unique("+Sérologie IgG anti-VHA", "Sérologie IgM anti-VHA", "Antigène HBs", "ALAT")))
C(Carte("v71-175-12", "175-06", "prises-en-charge", "Boire sans danger", "unique", 1,
    "Eau du robinet douteuse en voyage, pas de bouteille : quel geste la rend sûre ?",
    ["La faire bouillir"],
    ["Une minute sur le réchaud", "Glaçons à refuser"],
    "Geste",
    "Une minute à gros bouillons suffit.",
    ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr"), saisie=unique("+La faire bouillir", "La mettre au réfrigérateur", "Y ajouter du citron", "La laisser décanter")))
C(Carte("v71-175-13", "175-13", "biologie", "Le sang avant les selles", "unique", 2,
    "Retour d’Inde, fièvre en plateau depuis cinq jours : quel prélèvement est le plus rentable ?",
    ["Hémocultures"],
    ["Première semaine", "Salmonella Typhi"],
    "Prélèvement",
    "La coproculture se positive plus tard.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+Hémocultures", "Coproculture", "Sérodiagnostic de Widal", "Goutte épaisse")))
C(Carte("v71-175-14", "175-13", "complications", "Les plaques de Peyer s’ulcèrent", "unique", 3,
    "Plaques de Peyer ulcérées par Salmonella Typhi : quelle urgence chirurgicale redouter ?",
    ["Perforation du grêle"],
    ["Troisième semaine", "Contracture abdominale"],
    "Complication",
    "Elle survient quand la fièvre semblait céder.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+Perforation du grêle", "Volvulus du sigmoïde", "Invagination du côlon", "Hernie étranglée")))
C(Carte("v71-175-15", "175-12", "seuils", "Trois semaines sous thermomètre", "unique", 2,
    "Soignant exposé à un malade d’Ebola : combien de temps surveiller sa température ?",
    ["21 jours"],
    ["Incubation maximale", "Deux mesures quotidiennes"],
    "Durée",
    "Au-delà, la contamination est écartée.",
    ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr"), saisie=unique("+21 jours", "3 jours", "7 jours", "60 jours")))
C(Carte("v71-175-16", "175-12", "germes", "Le suspect le plus banal", "unique", 1,
    "Alerte Ebola levée, fièvre après un séjour en Guinée : quelle explication la plus fréquente ?",
    ["Paludisme"],
    ["Prophylaxie mal suivie", "Test rapide immédiat"],
    "Explication",
    "Son retard de diagnostic tue plus que le virus redouté.",
    ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr"), saisie=unique("+Paludisme", "Dengue", "Grippe aviaire", "Fièvre jaune")))
C(Carte("v71-175-17", "175-02", "prises-en-charge", "Avant de boucler la valise", "unique", 1,
    "Séjour tropical : combien de temps avant le départ prendre rendez-vous ?",
    ["4 à 6 semaines"],
    ["Immunité à acquérir", "Certificat antiamaril dix jours avant"],
    "Délai",
    "Certains vaccins demandent plusieurs injections.",
    ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr"), saisie=unique("+4 à 6 semaines", "2 à 3 jours", "6 à 8 mois", "1 an")))
C(Carte("v71-175-18", "175-02", "prises-en-charge", "Douze heures assis", "unique", 2,
    "Vol long-courrier et thrombose veineuse ancienne : quel dispositif conseiller ?",
    ["Chaussettes de compression"],
    ["15 à 20 mmHg à la cheville", "Marcher et boire"],
    "Dispositif",
    "Bouger les chevilles et s’hydrater complètent la mesure.",
    ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr"), saisie=unique("+Chaussettes de compression", "Minerve souple", "Semelles orthopédiques", "Ceinture lombaire")))
C(Carte("v71-175-19", "175-14", "etiologies", "Le passager clandestin", "unique", 2,
    "Retour du Népal, selles molles depuis un mois : quelle famille d’agents chercher ?",
    ["Parasite"],
    ["Examen des selles à répéter trois fois", "Giardia en tête"],
    "Agent",
    "Giardia est le plus fréquent.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+Parasite", "Rotavirus", "Toxine staphylococcique", "Vibrion")))
C(Carte("v71-175-20", "175-14", "medicaments", "L’antibiotique usé en Asie", "unique", 3,
    "Diarrhée du voyageur asiatique : quelle classe échoue souvent sur Campylobacter ?",
    ["Fluoroquinolones"],
    ["Préférer l’azithromycine", "Usage massif en élevage"],
    "Classe",
    "L’azithromycine est le traitement de choix.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+Fluoroquinolones", "Macrolides", "Aminosides", "Carbapénèmes")))
C(Carte("v71-175-21", "175-05", "medicaments", "Un certificat pour le visa", "unique", 7,
    "Hadj : quel vaccin conjugué l’Arabie saoudite réclame-t-elle ?",
    ["Méningocoque ACYW"],
    ["Dix jours avant l’arrivée", "Carnet international"],
    "Vaccin",
    "Des épidémies ont suivi des pèlerinages.",
    ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr"), saisie=unique("+Méningocoque ACYW", "Pneumocoque", "Haemophilus influenzae b", "Typhoïde")))
C(Carte("v71-175-22", "175-05", "medicaments", "Déjà vacciné, puis mordu", "unique", 7,
    "Voyageur vacciné contre la rage puis mordu : que n’injecte-t-on pas ?",
    ["Les immunoglobulines"],
    ["J0 et J3", "Mémoire immunitaire"],
    "Produit",
    "Deux doses de rappel suffisent.",
    ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr"), saisie=unique("+Les immunoglobulines", "Le rappel antirabique", "Le rappel antitétanique", "Les deux doses de vaccin")))
C(Carte("v71-175-23", "175-15", "germes", "Malabsorption au retour", "unique", 6,
    "Quel protozoaire du duodénum donne une malabsorption ?",
    ["Giardia intestinalis"],
    ["Eau souillée", "Métronidazole"],
    "Parasite",
    "Plusieurs examens de selles sont parfois nécessaires.",
    ("CMIT · E. Pilly, item 175 Voyage en pays tropical", "https://www.infectiologie.com"), saisie=unique("+Giardia intestinalis", "Entamoeba histolytica", "Trichomonas vaginalis", "Leishmania infantum")))
C(Carte("v71-175-24", "175-01", "sante-publique", "La route avant les microbes", "unique", 4,
    "Jeune adulte en voyage sous les tropiques : de quoi meurt-il le plus souvent ?",
    ["D’un accident"],
    ["Deux-roues sans casque", "Route de nuit à éviter"],
    "Cause",
    "Les infections tuent bien moins que la route et la noyade.",
    ("HCSP · Recommandations sanitaires aux voyageurs (BEH, mise à jour annuelle)", "https://www.hcsp.fr"), saisie=unique("+D’un accident", "D’un paludisme", "D’une typhoïde", "D’une rage")))
