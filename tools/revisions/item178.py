"""Item 178 · Risques émergents, bioterrorisme, maladies hautement transmissibles."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

PILLY = ("CMIT · ECN Pilly, item 178 Risques émergents, bioterrorisme, maladies hautement transmissibles", "https://www.infectiologie.com")
CDC = ("CDC · Bioterrorism agents/diseases by category ; HCSP-COREB · Prise en charge des patients suspects de maladie infectieuse émergente", "https://www.coreb.infectiologie.com")

LOT = Lot(items=[178], theme={178: "prevention"}, icone={178: "coronavirus"}, etiquette={178: "Risques émergents et bioterrorisme"})
C = LOT.cartes.append

C(Carte("remg-risque", "178-01", "sante-publique", "Définition d’un risque émergent", "single", 2,
    "Définition d’un risque émergent ?",
    ["Menace nouvelle ou en augmentation"],
    ["Incertitude", "Santé publique"],
    "Nouveau ou croissant",
    "Risque émergent : menace sanitaire nouvelle, ou connue mais dont l’incidence, l’extension géographique ou la gravité augmente, ou nouvellement identifiée, avec une part d’incertitude sur son ampleur ; d’origine infectieuse, environnementale, chimique ou technologique. Facteurs favorisants : mondialisation des échanges, changements climatiques et écologiques, urbanisation, résistance aux anti-infectieux, interface homme-animal (approche « One Health »).",
    PILLY, saisie=unique("+Menace nouvelle ou croissante", "Risque connu et stable", "Maladie infectieuse connue", "Risque chimique")))
C(Carte("remg-infection", "178-02", "germes", "Infection émergente", "multi", 2,
    "Qu’est-ce qu’une infection émergente ou réémergente ?",
    ["Agent nouvellement apparu chez l’homme"],
    ["Zoonose", "Extension géographique"],
    "Émergence",
    "Infection émergente : maladie due à un agent nouvellement identifié ou nouvellement apparu dans une population (SARS-CoV-2, MERS-CoV, nouveaux virus grippaux zoonotiques), ou infection connue dont l’incidence augmente ou dont l’aire géographique s’étend. Réémergente : maladie qui réapparaît après une phase de déclin (rougeole, tuberculose multirésistante, diphtérie). Environ 70 % sont des zoonoses.",
    PILLY, saisie=multiple("+Agent nouvellement identifié", "+Infection connue qui s’étend", "+Majoritairement zoonotiques", "D’origine bactérienne", "En pays tropical")))
C(Carte("remg-agents", "178-03", "germes", "Agents émergents ou réémergents", "multi", 3,
    "Exemples d’agents émergents ou réémergents récents ?",
    ["SARS-CoV-2"],
    ["Orthopoxvirus", "Arboviroses"],
    "Exemples",
    "Exemples : coronavirus (SARS-CoV en 2003, MERS-CoV depuis 2012, SARS-CoV-2 depuis 2019), virus Ebola (Afrique de l’Ouest 2014-2016, RDC), virus grippaux aviaires (H5N1, H7N9), virus mpox (épidémie mondiale 2022, clade I en Afrique centrale 2024), arbovirus (dengue, chikungunya et Zika avec transmission autochtone en France métropolitaine par Aedes albopictus, West Nile), bactéries multirésistantes (entérobactéries productrices de carbapénémases), Candida auris.",
    PILLY, saisie=multiple("+SARS-CoV-2", "+Virus mpox", "+Dengue autochtone en métropole", "Variole humaine circulant en 2025", "Peste bubonique en Europe")))
C(Carte("remg-mht", "178-04", "germes", "Maladie hautement transmissible", "single", 2,
    "Définition d’une maladie infectieuse hautement transmissible ?",
    ["Infection grave à transmission interhumaine"],
    ["REB", "Haut niveau de protection"],
    "MIE-REB",
    "Maladie infectieuse hautement transmissible (risque épidémique et biologique, REB) : infection transmissible d’homme à homme, grave (létalité élevée), sans traitement ou vaccin largement disponible, nécessitant des mesures de protection et une prise en charge spécifiques en établissement de santé de référence (ESR). Exemples : fièvres hémorragiques virales (Ebola, Marburg, Lassa, Crimée-Congo), MERS-CoV, grippe aviaire zoonotique, variole.",
    CDC, saisie=unique("+Infection grave à transmission interhumaine", "Infection contagieuse banale", "Infection transmise par vecteur", "Infection sans transmission interhumaine")))
C(Carte("remg-mht-agents", "178-05", "germes", "Agents de maladies hautement transmissibles", "multi", 3,
    "Agents responsables de maladies hautement transmissibles ?",
    ["Virus Ebola"],
    ["Coronavirus émergent", "Afrique de l’Ouest"],
    "Fièvres hémorragiques",
    "Agents : virus des fièvres hémorragiques virales à transmission interhumaine (Ebola, Marburg, Lassa, Crimée-Congo), MERS-CoV, SARS-CoV (1 et 2 à leur émergence), virus grippaux aviaires zoonotiques (H5N1, H7N9), virus de la variole, Yersinia pestis forme pulmonaire. Devant un cas suspect : isolement immédiat, port d’équipements de protection, appel du SAMU-centre 15 et de l’infectiologue référent, transfert en ESR, signalement à l’ARS. Le paludisme reste le premier diagnostic à éliminer devant une fièvre au retour d’Afrique.",
    CDC, saisie=multiple("+Virus Ebola", "+MERS-CoV", "+Virus de Lassa", "Plasmodium falciparum", "Virus de la dengue")))
C(Carte("remg-suspect", "178-05", "prises-en-charge", "Patient suspect de fièvre hémorragique", "order", 3,
    "Ordonnez la conduite devant un patient suspect de fièvre Ebola.",
    ["Isoler le patient"],
    ["Protection", "Centre 15"],
    "Isoler, protéger, alerter",
    "Démarche (COREB) : repérer (fièvre au retour d’une zone d’épidémie dans les 21 jours, exposition à risque), isoler immédiatement le patient (chambre individuelle, masque chirurgical pour le patient), se protéger (équipements de protection individuelle adaptés, limiter les intervenants), alerter (SAMU-centre 15, infectiologue référent de l’ESR, ARS) pour classement du cas, transférer vers l’ESR si cas possible. Ne pas réaliser de prélèvements hors ESR, sauf test diagnostique rapide du paludisme selon procédure.",
    CDC, saisie=ordre("Isoler le patient", "Se protéger (EPI)", "Alerter le centre 15 et l’infectiologue", "Transférer vers l’ESR")))
C(Carte("remg-bioterrorisme", "178-06", "sante-publique", "Définition du bioterrorisme", "single", 2,
    "Définition du bioterrorisme ?",
    ["Usage intentionnel d’agents biologiques"],
    ["Peur", "Population civile"],
    "Intention de nuire",
    "Bioterrorisme : utilisation intentionnelle, ou menace d’utilisation, d’agents biologiques (bactéries, virus, toxines) pour provoquer maladie ou décès chez l’homme, l’animal ou les plantes, dans le but de créer la peur et de désorganiser la société. Indices d’alerte : cas groupés inhabituels, agent rare ou hors zone d’endémie, présentation atypique (forme pulmonaire), cas simultanés dans des lieux différents. Réponse : plan Biotox et dispositif ORSAN.",
    CDC, saisie=unique("+Usage intentionnel d’agents pathogènes", "Épidémie naturelle grave et soudaine", "Accident de laboratoire", "Infection nosocomiale grave")))
C(Carte("remg-classes", "178-07", "germes", "Classification CDC des agents biologiques", "sort", 3,
    "Classez chaque agent dans la catégorie CDC.",
    ["Catégorie A : charbon"],
    ["Variole", "Fièvre Q"],
    "A = priorité maximale",
    "Catégorie A (priorité maximale : dissémination facile ou transmission interhumaine, forte mortalité, panique) : charbon (Bacillus anthracis), variole, peste (Yersinia pestis), tularémie, toxine botulique, fièvres hémorragiques virales (Ebola, Marburg, Lassa). Catégorie B (dissémination modérée, morbidité modérée, mortalité faible) : fièvre Q (Coxiella burnetii), brucellose, morve, ricine, entérotoxine B staphylococcique, salmonelles, choléra. Catégorie C : agents émergents manipulables (virus Nipah, hantavirus).",
    CDC, saisie=tri("Catégorie A", "Catégorie B", a=["Charbon", "Variole", "Peste", "Toxine botulique"], b=["Fièvre Q", "Brucellose", "Ricine"])))
C(Carte("remg-charbon", "178-07", "germes", "Charbon d’inhalation", "single", 3,
    "Médiastinite hémorragique avec élargissement médiastinal après enveloppe suspecte ?",
    ["Charbon d’inhalation"],
    ["Bacillus anthracis", "Bioterrorisme"],
    "Catégorie A",
    "Le charbon d’inhalation (spores de Bacillus anthracis, envois postaux aux États-Unis en 2001) donne un syndrome pseudo-grippal puis une médiastinite hémorragique avec élargissement médiastinal radiologique, choc et méningite, très létale. Pas de transmission interhumaine. Traitement : fluoroquinolone (ciprofloxacine) ou doxycycline, en association, prolongé ; prophylaxie des exposés par ciprofloxacine ou doxycycline 60 jours et vaccination.",
    CDC, saisie=unique("+Charbon d’inhalation", "Tuberculose miliaire", "Légionellose", "Grippe saisonnière")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "remg-risque": "edn-178-01-v58",
    "remg-infection": "edn-178-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 20) ---
C(Carte("remg-l-eme1", "178-01", "sante-publique", "Risque émergent", "truefalse", 3,
    "Risque infectieux émergent : vrai ou faux ?",
    ["Évaluer"],
    ["Alerte", "Nouveauté"],
    "Définition",
    "Risque émergent : maladie nouvellement apparue, ou connue mais dont l’incidence ou l’extension géographique augmente, avec une part d’incertitude sur son ampleur. Facteurs : interface homme-animal, voyages, changement climatique, résistance aux anti-infectieux.",
    PILLY, saisie=vrai_faux("V Inclut une maladie connue en extension | Limité aux maladies nouvelles", "V Incertitude sur l’ampleur | Ampleur connue d’avance", "V Interface homme-animal en cause | Interface homme-animal sans rôle")))
C(Carte("remg-l-eme2", "178-01", "sante-publique", "Facteurs d’émergence", "multiple", 3,
    "Facteurs favorisant l’émergence infectieuse ?",
    ["Interface homme-animal", "Résistance aux anti-infectieux", "Changement climatique"],
    ["Alerte", "Nouveauté"],
    "Facteurs",
    "L’émergence est favorisée par l’interface homme-animal (déforestation, élevage), les voyages et échanges, le changement climatique (vecteurs), l’urbanisation et la résistance aux anti-infectieux.",
    CDC, saisie=multiple("+Interface homme-animal", "+Résistance aux anti-infectieux", "+Changement climatique", "Couverture vaccinale élevée", "Assainissement de l’eau")))
C(Carte("remg-l-mht1", "178-04", "maladies", "Maladie hautement transmissible", "truefalse", 3,
    "Maladie infectieuse hautement transmissible : vrai ou faux ?",
    ["Évaluer"],
    ["Contagion", "ESR"],
    "Définition",
    "Maladie à risque épidémique, souvent grave, sans traitement ni vaccin largement disponible, nécessitant des mesures de protection et une prise en charge spécifiques en établissement de santé de référence (ESR) : fièvres hémorragiques virales (Ebola), MERS-CoV, grippe aviaire zoonotique, variole.",
    PILLY, saisie=vrai_faux("V Prise en charge en établissement de référence | Prise en charge en cabinet de ville", "V Sans vaccin largement disponible | Vaccin largement disponible", "V Fièvres hémorragiques virales incluses | Grippe saisonnière incluse")))
C(Carte("remg-l-bio1", "178-06", "sante-publique", "Bioterrorisme", "multiple", 3,
    "Bioterrorisme : signes d’alerte ?",
    ["Cas simultanés dans des lieux différents", "Maladie hors zone d’endémie", "Agent inhabituel"],
    ["Menace", "Peur"],
    "Alerte",
    "Bioterrorisme : utilisation ou menace d’utilisation d’agents biologiques pour provoquer maladie ou décès chez l’homme, l’animal ou les plantes, dans le but de créer la peur. Signes d’alerte : cas simultanés dans des lieux différents, maladie hors zone d’endémie, agent inhabituel ou résistant, cluster inexpliqué.",
    CDC, saisie=multiple("+Cas simultanés dans des lieux différents", "+Maladie hors zone d’endémie", "+Agent inhabituel", "Épidémie hivernale de grippe", "Gastro-entérite en crèche")))
C(Carte("remg-l-bio2", "178-06", "sante-publique", "Définition du bioterrorisme", "unique", 3,
    "Bioterrorisme : finalité ?",
    ["Créer la peur"],
    ["Menace", "Agents biologiques"],
    "Définition",
    "Le bioterrorisme est l’utilisation ou la menace d’utilisation d’agents biologiques pour provoquer maladie ou décès chez l’homme, l’animal ou les plantes, dans le but de créer la peur dans la population.",
    PILLY, saisie=unique("+Créer la peur", "Tester un vaccin", "Contrôler une épidémie", "Étudier un agent pathogène")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("remg-a-def1", "178-02", "maladies", "Infection émergente", "truefalse", 2,
    "Infection émergente : vrai ou faux ?",
    ["Évaluer"],
    ["Zoonose", "Nouveau"],
    "Définition",
    "Une infection émergente est nouvelle (SARS-CoV-2, nouveaux virus grippaux zoonotiques), ou dont l’incidence augmente, dont l’aire géographique s’étend, ou une maladie qui réapparaît après une phase de déclin (ré-émergente) ; la tuberculose multirésistante en est un exemple. Environ 70 % sont des zoonoses.",
    PILLY, saisie=vrai_faux("V Environ 70 % de zoonoses | Environ 5 % de zoonoses", "V Ré-émergence après déclin incluse | Ré-émergence exclue de la définition", "V Extension géographique incluse | Extension géographique exclue")))
C(Carte("remg-a-def2", "178-02", "maladies", "Exemples d’émergence", "multiple", 3,
    "Exemples d’infections émergentes ou ré-émergentes ?",
    ["SARS-CoV-2", "Grippe aviaire zoonotique", "Tuberculose multirésistante"],
    ["Zoonose", "Extension"],
    "Exemples",
    "Exemples : SARS-CoV-2, nouveaux virus grippaux zoonotiques (H5N1), mpox, arboviroses en extension (dengue, chikungunya), tuberculose multirésistante.",
    PILLY, saisie=multiple("+SARS-CoV-2", "+Grippe aviaire zoonotique", "+Tuberculose multirésistante", "Varicelle de l’enfant", "Rhume banal")))
C(Carte("remg-a-bio1", "178-07", "germes", "Agents du bioterrorisme", "match", 3,
    "Agent et forme du bioterrorisme : appariez.",
    ["Appariement"],
    ["Catégorie A", "Arme"],
    "Agents",
    "Charbon (spores de Bacillus anthracis) : envois postaux aux États-Unis en 2001, forme pulmonaire. Variole : éradiquée, population non immunisée. Peste : forme pulmonaire. Fièvres hémorragiques virales (Ebola). Toxine botulique. Catégorie C : agents émergents manipulables.",
    CDC, saisie=appariement(("Bacillus anthracis", "Envois postaux de 2001"), ("Toxine botulique", "Paralysie descendante"), ("Ebola", "Fièvre hémorragique virale"), ("Variole", "Virus éradiqué"))))
C(Carte("remg-a-bio2", "178-07", "maladies", "Charbon pulmonaire", "truefalse", 3,
    "Charbon pulmonaire : vrai ou faux ?",
    ["Évaluer"],
    ["Spores", "Médiastin"],
    "Clinique",
    "Le charbon d’inhalation débute par un syndrome pseudo-grippal puis évolue vers une médiastinite hémorragique avec élargissement médiastinal radiologique, choc et méningite ; pas de transmission interhumaine.",
    CDC, saisie=vrai_faux("V Début pseudo-grippal | Début par une éruption", "V Élargissement médiastinal | Médiastin normal à la radiographie", "V Pas de transmission interhumaine | Transmission interhumaine aérienne")))
C(Carte("remg-a-bio3", "178-07", "imagerie", "Signe radiologique du charbon", "unique", 3,
    "Charbon d’inhalation : signe radiologique évocateur ?",
    ["Élargissement médiastinal"],
    ["Spores", "Hémorragique"],
    "Imagerie",
    "La médiastinite hémorragique se traduit par un élargissement médiastinal à la radiographie, souvent avec épanchements pleuraux.",
    CDC, saisie=unique("+Élargissement médiastinal", "Pneumothorax", "Images en verre dépoli périphériques", "Cavernes apicales")))
C(Carte("remg-a-bio4", "178-07", "germes", "Catégories d’agents", "unique", 3,
    "Bioterrorisme catégorie C : type d’agents ?",
    ["Agents émergents manipulables"],
    ["CDC", "Classement"],
    "Classification",
    "Classification CDC : catégorie A (charbon, variole, peste, tularémie, toxine botulique, fièvres hémorragiques), B (moins graves), C (agents émergents manipulables comme Nipah).",
    CDC, saisie=unique("+Agents émergents manipulables", "Agents les plus létaux", "Toxines chimiques", "Agents disparus")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("remg-c-eme1", "178-03", "germes", "Agents émergents", "match", 3,
    "Agent émergent et événement : appariez.",
    ["Appariement"],
    ["Émergence", "Veille"],
    "Événements",
    "Ebola : Afrique de l’Ouest 2014-2016. Mpox : épidémie mondiale 2022, clade I en Afrique centrale 2024. MERS-CoV : depuis 2012. Dengue, chikungunya, Zika : transmission autochtone en France métropolitaine par Aedes albopictus. Virus grippaux aviaires : risque pandémique.",
    PILLY, saisie=appariement(("Ebola", "Afrique de l’Ouest 2014-2016"), ("Mpox", "Épidémie mondiale 2022"), ("MERS-CoV", "Depuis 2012"), ("Aedes albopictus", "Cas autochtones en métropole"))))
C(Carte("remg-c-ht1", "178-05", "prises-en-charge", "Fièvre au retour d’une zone d’épidémie", "truefalse", 3,
    "Suspicion de maladie hautement transmissible : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Retour", "Isolement"],
    "Conduite",
    "Fièvre au retour d’une zone d’épidémie dans les 21 jours : isolement, équipements de protection individuelle adaptés, appel du SAMU et de l’infectiologue référent, pas de prélèvement sauf test diagnostique rapide du paludisme selon procédure ; le paludisme reste le premier diagnostic à éliminer devant une fièvre au retour d’Afrique.",
    PILLY, saisie=vrai_faux("V Fenêtre de 21 jours | Fenêtre de 3 jours", "V Paludisme à éliminer d’abord | Paludisme à éliminer en dernier", "V Prélèvements limités selon procédure | Bilan sanguin complet aux urgences")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("remg-y2-bio1", "178-06", "sante-publique", "Indices d’alerte de bioterrorisme", "multiple", 2,
    "Indices évoquant une attaque biologique ?",
    ["Cas groupés inhabituels", "Présentation atypique", "Maladie hors zone d’endémie"],
    ["Menace", "Agent"],
    "Alerte",
    "Bioterrorisme : utilisation ou menace d’utilisation d’agents biologiques pour provoquer maladie ou décès et désorganiser la société. Indices d’alerte : cas groupés inhabituels, présentation atypique, maladie hors de sa zone d’endémie ou hors saison, souche inhabituelle ou résistante.",
    CDC, saisie=multiple("+Cas groupés inhabituels", "+Présentation atypique", "+Maladie hors zone d’endémie", "Épidémie hivernale de grippe", "Gastro-entérite estivale")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("remg-e3-agt1", "178-05", "germes", "Maladies hautement transmissibles : agents", "multiple", 2,
    "Agents de maladies infectieuses émergentes hautement transmissibles ?",
    ["MERS-CoV", "Virus Marburg", "Grippe aviaire H5N1"],
    ["Émergence", "Isolement"],
    "Agents",
    "Maladies infectieuses émergentes à haut risque : fièvres hémorragiques virales (Ebola, Marburg, Lassa, Crimée-Congo), MERS-CoV, grippe aviaire (H5N1, H7N9), variole, peste pulmonaire ; prise en charge en établissement de santé de référence (ESR), isolement strict.",
    CDC, saisie=multiple("+MERS-CoV", "+Virus Marburg", "+Grippe aviaire H5N1", "Rhinovirus", "Staphylococcus epidermidis")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-178-01", "178-03", "sante-publique", "Infections émergentes", "unique", 7,
    "Moustique tigre : quelle période de surveillance renforcée en France ?",
    ["Mai à novembre"],
    ["Dengue, chikungunya, Zika", "Déclaration obligatoire"],
    "Santé publique",
    "Démoustication autour des cas.",
    ("CMIT · ECN Pilly, item 178 Risques émergents, bioterrorisme, maladies hautement transmissibles", "https://www.infectiologie.com"), saisie=unique("+Mai à novembre", "Décembre à février", "Toute l’année à l’identique", "Mars seulement")))
C(Carte("v71-178-01", "178-03", "complications", "Chikungunya", "unique", 6,
    "Chikungunya : quelle est la séquelle la plus fréquente ?",
    ["Arthralgies chroniques"],
    ["Mains et chevilles", "Raideur matinale"],
    "Séquelle",
    "Les douleurs articulaires durent des mois, parfois des années, surtout après 40 ans ou en cas de forme initiale sévère.",
    ("CMIT · ECN Pilly, item 178 Risques émergents, bioterrorisme, maladies hautement transmissibles", "https://www.infectiologie.com"), saisie=unique("+Arthralgies chroniques", "Cirrhose", "Insuffisance rénale", "Surdité")))
C(Carte("v71-178-02", "178-03", "complications", "Zika et grossesse", "unique", 5,
    "Infection à Zika pendant la grossesse : quelle malformation fœtale redouter ?",
    ["Microcéphalie"],
    ["Moustique Aedes", "Transmission sexuelle possible"],
    "Malformation",
    "Le virus détruit les progéniteurs neuronaux du fœtus. Échographies rapprochées, IRM fœtale et préservatif pendant toute la grossesse.",
    ("CMIT · ECN Pilly, item 178 Risques émergents, bioterrorisme, maladies hautement transmissibles", "https://www.infectiologie.com"), saisie=unique("+Microcéphalie", "Spina bifida", "Fente labiale", "Hernie diaphragmatique")))
C(Carte("v71-178-03", "178-05", "seuils", "Incubation d’Ebola", "unique", 7,
    "Ebola : pendant combien de jours surveiller une personne exposée ?",
    ["21 jours"],
    ["Température deux fois par jour", "Non contagieux avant les signes"],
    "Durée",
    "L’incubation va de 2 à 21 jours. Un patient n’est pas contagieux avant l’apparition des symptômes.",
    ("CDC · Bioterrorism agents/diseases by category ; HCSP-COREB · Prise en charge des patients suspects de maladie infectieuse émergente", "https://www.coreb.infectiologie.com"), saisie=unique("+21 jours", "3 jours", "7 jours", "60 jours")))
C(Carte("v71-178-04", "178-05", "germes", "Réservoir du MERS", "unique", 7,
    "MERS-CoV : quel animal transmet le virus à l’homme ?",
    ["Dromadaire"],
    ["Péninsule arabique", "Syndrome respiratoire aigu"],
    "Animal",
    "Ce coronavirus circule dans la péninsule arabique. Isolement air et contact, PCR sur prélèvement respiratoire profond.",
    ("CDC · Bioterrorism agents/diseases by category ; HCSP-COREB · Prise en charge des patients suspects de maladie infectieuse émergente", "https://www.coreb.infectiologie.com"), saisie=unique("+Dromadaire", "Pangolin", "Civette", "Vison")))
C(Carte("v71-178-05", "178-07", "maladies", "De la poudre dans le courrier", "unique", 2,
    "Bacille à Gram positif sporulé inhalé, médiastin élargi : quelle maladie ?",
    ["Charbon d’inhalation"],
    ["Ciprofloxacine soixante jours", "Hémocultures positives"],
    "Maladie",
    "Les spores germent dans les ganglions du médiastin.",
    ("CDC · Bioterrorism agents/diseases by category ; HCSP-COREB · Prise en charge des patients suspects de maladie infectieuse émergente", "https://www.coreb.infectiologie.com"), saisie=unique("+Charbon d’inhalation", "Peste pulmonaire", "Légionellose", "Psittacose")))
C(Carte("v71-178-06", "178-07", "germes", "La menace de demain", "unique", 3,
    "Classification américaine du bioterrorisme : que regroupe la catégorie C ?",
    ["Agents émergents manipulables"],
    ["Hantavirus et Nipah", "Disponibles et modifiables"],
    "Contenu",
    "Ils pourraient être produits et diffusés plus tard.",
    ("CDC · Bioterrorism agents/diseases by category ; HCSP-COREB · Prise en charge des patients suspects de maladie infectieuse émergente", "https://www.coreb.infectiologie.com"), saisie=unique("+Agents émergents manipulables", "Agents déjà éradiqués", "Toxines végétales", "Agents à forte mortalité immédiate")))
