"""Item 172 · Parasitoses digestives : giardiose, amoebose, téniasis, ascaridiose, oxyurose, anguillulose, cryptosporidiose."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

PILLY = ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com")
ANOFEL = ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net")

LOT = Lot(items=[172], theme={172: "infectio"}, icone={172: "microbe"}, etiquette={172: "Parasitoses digestives"})
C = LOT.cartes.append

C(Carte("pdig-frequentes", "172-01", "germes", "Parasitoses intestinales fréquentes", "sort", 1,
    "Parasite intestinal : protozoaire ou helminthe ?",
    ["Giardia : protozoaire"],
    ["Ver", "Unicellulaire"],
    "Fréquence",
    "Parasitoses intestinales les plus fréquentes. Protozoaires : giardiose (Giardia intestinalis, la plus fréquente des protozooses en France), amoebose (Entamoeba histolytica, surtout après séjour tropical), cryptosporidiose (Cryptosporidium). Helminthes : oxyurose (Enterobius vermicularis, l’helminthose la plus fréquente en France, enfants), téniasis (Taenia saginata surtout), ascaridiose (Ascaris lumbricoides), anguillulose (Strongyloides stercoralis, tropicale).",
    ANOFEL, saisie=tri("Protozoaire", "Helminthe", a=["Giardia intestinalis", "Entamoeba histolytica", "Cryptosporidium"], b=["Enterobius vermicularis", "Taenia saginata", "Ascaris lumbricoides", "Strongyloides stercoralis"])))
C(Carte("pdig-hepatique", "172-02", "germes", "Parasitoses à atteinte hépatique", "multi", 2,
    "Parasites pouvant donner une atteinte hépatique ?",
    ["Entamoeba histolytica, Fasciola hepatica, échinocoques"],
    ["Abcès", "Kyste"],
    "Foie",
    "Atteinte hépatique : amoebose hépatique (abcès amibien à Entamoeba histolytica, la principale de l’item), distomatose (Fasciola hepatica, cresson sauvage), échinococcoses (kyste hydatique à Echinococcus granulosus ; échinococcose alvéolaire à E. multilocularis). Selon les référentiels, les « deux parasitoses hépatiques » citées sont l’amoebose hépatique et la distomatose ou l’échinococcose : retenir les agents des trois. Giardia et les oxyures n’atteignent pas le foie.",
    PILLY, saisie=multiple("+Entamoeba histolytica", "+Fasciola hepatica", "+Echinococcus granulosus", "Giardia intestinalis", "Enterobius vermicularis", "Cryptosporidium hominis")))
C(Carte("pdig-transmission", "172-03", "germes", "Modes de transmission", "match", 1,
    "Associez chaque parasite à son mode de contamination.",
    ["Taenia saginata → viande de bœuf mal cuite"],
    ["Féco-oral", "Peau"],
    "Transmission",
    "Féco-orale (mains sales, eau, aliments souillés) : giardiose, amoebose, cryptosporidiose (épidémies hydriques), ascaridiose (crudités), oxyurose (auto-réinfestation par les mains après grattage, linge). Viande mal cuite : Taenia saginata (bœuf), Taenia solium (porc). Voie transcutanée : anguillulose (larves du sol, marche pieds nus), ankylostomes.",
    ANOFEL, saisie=appariement(("Taenia saginata", "Viande de bœuf mal cuite"), ("Anguillule", "Pénétration cutanée pieds nus"), ("Oxyure", "Auto-réinfestation par les mains"), ("Cryptosporidium", "Eau de boisson contaminée"))))
C(Carte("pdig-clinique", "172-04", "signes", "Manifestations cliniques des parasitoses intestinales", "match", 1,
    "Associez chaque parasitose à sa manifestation typique.",
    ["Oxyurose → prurit anal vespéral"],
    ["Prurit", "Löffler"],
    "Clinique",
    "Giardiose : diarrhée chronique, ballonnement, malabsorption (retard staturo-pondéral chez l’enfant). Oxyurose : prurit anal vespéral et nocturne, vulvovaginite chez la fillette, irritabilité. Téniasis : souvent asymptomatique, sortie d’anneaux à la marge anale, troubles digestifs vagues. Ascaridiose : syndrome de Löffler (toux, infiltrat pulmonaire labile, éosinophilie) lors de la migration larvaire, puis troubles digestifs ; complications mécaniques (occlusion, angiocholite, pancréatite). Anguillulose : larva currens, troubles digestifs, éosinophilie. Cryptosporidiose : diarrhée aqueuse.",
    ANOFEL, saisie=appariement(("Oxyurose", "Prurit anal vespéral"), ("Ascaridiose", "Syndrome de Löffler"), ("Giardiose", "Diarrhée de malabsorption"), ("Téniasis", "Anneaux à la marge anale"))))
C(Carte("pdig-anguillulose", "172-05", "maladies", "Évoquer une anguillulose", "multi", 2,
    "Quand évoquer une anguillulose ?",
    ["Séjour tropical même ancien, éosinophilie"],
    ["Corticoïdes", "Rétrovirus"],
    "Anguillulose",
    "Évoquer une anguillulose devant : séjour en zone tropicale même très ancien (le cycle d’auto-infestation permet une persistance pendant des décennies), éosinophilie (parfois oscillante), larva currens, troubles digestifs. Situation critique : immunodépression, surtout corticothérapie, greffe, HTLV-1, qui expose à l’anguillulose maligne (hyperinfestation, dissémination, septicémies à bacilles Gram négatif, mortelle). Traitement présomptif par ivermectine avant toute corticothérapie chez un sujet exposé.",
    PILLY, saisie=multiple("+Séjour tropical datant de 20 ans", "+Éosinophilie inexpliquée", "+Corticothérapie prévue", "Prise d’IPP", "Séjour récent en Scandinavie", "Consommation de bœuf cru")))
C(Carte("pdig-crypto", "172-06", "maladies", "Évoquer une cryptosporidiose", "multi", 2,
    "Quand évoquer une cryptosporidiose ?",
    ["Diarrhée aqueuse chez l’immunodéprimé"],
    ["VIH", "Eau"],
    "Cryptosporidiose",
    "Cryptosporidiose : diarrhée aqueuse, parfois profuse, avec douleurs abdominales. Chez l’immunocompétent : diarrhée spontanément résolutive en 1 à 2 semaines (enfants, épidémies d’origine hydrique, piscines, contact avec des veaux). Chez l’immunodéprimé (VIH avec CD4 bas, greffe, déficit immunitaire) : diarrhée chronique profuse avec déshydratation et dénutrition, atteinte biliaire possible. Elle doit être évoquée et recherchée spécifiquement.",
    PILLY, saisie=multiple("+Patient VIH avec CD4 effondrés", "+Épidémie de diarrhée d’origine hydrique", "+Diarrhée aqueuse prolongée chez un greffé", "Contact avec des chats", "Prurit anal nocturne", "Anneaux dans les selles")))
C(Carte("pdig-amoebose", "172-07", "signes", "Amoebose intestinale et hépatique", "sort", 2,
    "Amoebose intestinale ou hépatique ?",
    ["Fièvre et hépatomégalie douloureuse : hépatique"],
    ["Dysenterie", "Foie"],
    "Amoebose",
    "Amoebose intestinale : dysenterie amibienne, selles glairo-sanglantes fréquentes, épreintes, ténesme, sans fièvre ; colite amibienne parfois grave. Amoebose hépatique : abcès amibien, fièvre élevée, douleur de l’hypochondre droit, hépatomégalie douloureuse (triade de Fontan), hyperleucocytose à neutrophiles, CRP élevée, parfois des mois après le séjour et souvent sans antécédent de dysenterie.",
    PILLY, saisie=tri("Intestinale", "Hépatique", a=["Selles glairo-sanglantes", "Épreintes et ténesme", "Absence de fièvre"], b=["Fièvre élevée", "Hépatomégalie douloureuse", "Hyperleucocytose à neutrophiles"])))
C(Carte("pdig-cysticercose", "172-08", "complications", "Complications de Taenia solium", "single", 2,
    "Complication grave de Taenia solium ?",
    ["Neurocysticercose"],
    ["Œufs", "Épilepsie"],
    "Cysticercose",
    "L’ingestion d’œufs de Taenia solium (péril fécal, auto-infestation) entraîne une cysticercose : larves enkystées dans les muscles, l’œil et surtout le cerveau (neurocysticercose : épilepsie, hypertension intracrânienne, hydrocéphalie). C’est la première cause d’épilepsie acquise dans les pays d’endémie (Amérique latine, Afrique, Asie). Le téniasis intestinal à T. solium vient de la viande de porc mal cuite.",
    ANOFEL, saisie=unique("+Neurocysticercose", "Abcès hépatique", "Syndrome de Löffler", "Anémie par carence en B12", "Kyste hydatique")))
C(Carte("pdig-amoebose-diag", "172-09", "biologie", "Diagnostic de l’amoebose", "match", 3,
    "Associez chaque forme d’amoebose à son examen diagnostique clé.",
    ["Abcès hépatique → sérologie et échographie"],
    ["Selles", "Sérologie"],
    "Diagnostic",
    "Amoebose intestinale : examen parasitologique des selles fraîches (formes végétatives hématophages d’E. histolytica), PCR dans les selles (distingue E. histolytica pathogène d’E. dispar non pathogène), rectoscopie (ulcérations en coup d’ongle). Amoebose hépatique : échographie hépatique (abcès), sérologie amibienne (positive précocement), l’examen des selles étant souvent négatif ; la ponction n’est pas nécessaire sauf doute (pus « chocolat »).",
    PILLY, saisie=appariement(("Amoebose hépatique", "Échographie et sérologie amibienne"), ("Amoebose intestinale", "Formes hématophages dans les selles"), ("Distinguer E. histolytica d’E. dispar", "PCR dans les selles"))))
C(Carte("pdig-diag", "172-10", "biologie", "Diagnostic des parasitoses intestinales", "match", 2,
    "Associez chaque parasitose à son examen diagnostique.",
    ["Oxyurose → scotch-test anal"],
    ["Selles", "Marge anale"],
    "Diagnostic",
    "Examen parasitologique des selles, répété 3 fois à quelques jours d’intervalle (émission intermittente) : kystes de Giardia, œufs d’Ascaris, œufs de Taenia. Oxyurose : scotch-test anal (test de Graham) le matin avant la toilette, ou vers visibles. Téniasis : anneaux dans les selles ou les sous-vêtements, scotch-test (œufs). Ascaridiose en phase d’invasion : éosinophilie et sérologie (les œufs n’apparaissent qu’après 2 mois). Éosinophilie présente avec les helminthes, absente avec les protozoaires.",
    ANOFEL, saisie=appariement(("Oxyurose", "Scotch-test anal le matin"), ("Giardiose", "Kystes dans les selles"), ("Ascaridiose en phase d’invasion", "Éosinophilie et sérologie"), ("Téniasis", "Anneaux dans les sous-vêtements"))))
C(Carte("pdig-anguillule-prescription", "172-11", "biologie", "Recherche d’anguillulose", "multi", 3,
    "Prescription d’une recherche d’anguillulose ?",
    ["Mentionner l’anguillule, technique de Baermann"],
    ["Larves vivantes", "Biologie"],
    "Prescription",
    "L’examen parasitologique standard détecte mal les larves d’anguillule : il faut demander spécifiquement une recherche d’anguillule par la technique d’extraction de Baermann, sur selles fraîches, à répéter, associée à une sérologie (± PCR). L’éosinophilie est un argument mais peut manquer chez l’immunodéprimé.",
    ANOFEL, saisie=multiple("+Mentionner la recherche d’anguillule", "Technique de Kato-Katz isolée", "+Selles fraîches répétées", "+Sérologie associée", "Scotch-test anal", "Coloration de Ziehl-Neelsen")))
C(Carte("pdig-crypto-prescription", "172-12", "biologie", "Recherche de cryptosporidies", "single", 3,
    "Comment rechercher des cryptosporidies dans les selles ?",
    ["Demande spécifique : Ziehl-Neelsen modifiée ou PCR"],
    ["Coloration", "Le préciser au laboratoire"],
    "Prescription",
    "Les oocystes de Cryptosporidium ne sont pas vus à l’examen parasitologique standard : il faut une demande spécifique au laboratoire, coloration de Ziehl-Neelsen modifiée, immunofluorescence ou PCR (souvent incluse dans les panels multiplex de diarrhée).",
    ANOFEL, saisie=unique("+Ziehl-Neelsen modifié ou PCR", "Examen standard", "Scotch-test anal", "Hémocultures", "Sérologie")))
C(Carte("pdig-taenia-aspect", "172-13", "signes", "Aspect macroscopique d’un Taenia", "single", 1,
    "Segments blancs, plats, rectangulaires de 1 à 2 cm dans les sous-vêtements ?",
    ["Anneaux de Taenia"],
    ["Ruban", "Mobile"],
    "Macroscopie",
    "Le Taenia est un ver plat en ruban de plusieurs mètres, formé d’anneaux. Les anneaux de T. saginata, blanchâtres, plats, rectangulaires (1 à 2 cm), sont mobiles et sortent activement par l’anus en dehors des selles (retrouvés dans les sous-vêtements ou la literie). Les oxyures, à l’inverse, sont de petits vers cylindriques filiformes.",
    ANOFEL, saisie=unique("+Anneaux de Taenia", "Oxyures", "Ascaris adultes", "Fausses membranes", "Kystes de Giardia")))
C(Carte("pdig-oxyure-aspect", "172-14", "signes", "Aspect macroscopique des oxyures", "single", 2,
    "Petits vers blancs filiformes d’environ 1 cm à la marge anale ?",
    ["Oxyures"],
    ["Enfant", "Soir"],
    "Macroscopie",
    "Les oxyures (Enterobius vermicularis) sont de petits vers ronds, blancs, filiformes, de 0,5 à 1 cm (« petits fils blancs » mobiles), visibles à la marge anale le soir ou dans les selles, surtout chez l’enfant. Les femelles pondent sur la marge anale, d’où le prurit vespéral.",
    ANOFEL, saisie=unique("+Oxyures", "Anneaux de Taenia", "Ascaris", "Anguillules", "Douves")))
C(Carte("pdig-traitement", "172-15", "medicaments", "Traitement des parasitoses intestinales", "match", 1,
    "Associez chaque parasitose à son traitement.",
    ["Téniasis → praziquantel"],
    ["Antiparasitaire", "Famille"],
    "Traitement",
    "Giardiose : métronidazole 5 à 7 jours ou nitro-imidazolé en dose unique (secnidazole, tinidazole). Oxyurose : flubendazole ou albendazole en prise unique, renouvelée 2 à 3 semaines plus tard, en traitant toute la famille, avec mesures d’hygiène (ongles courts, lavage des mains et du linge). Téniasis : praziquantel ou niclosamide en prise unique. Ascaridiose : albendazole en prise unique (ou flubendazole 3 jours). Anguillulose : ivermectine en prise unique.",
    PILLY, saisie=appariement(("Téniasis", "Praziquantel"), ("Giardiose", "Métronidazole"), ("Oxyurose", "Flubendazole renouvelé à 3 semaines"), ("Anguillulose", "Ivermectine"))))
C(Carte("pdig-amoebose-ttt", "172-16", "medicaments", "Traitement de l’amoebose", "order", 3,
    "Ordonnez le traitement d’une amoebose intestinale symptomatique.",
    ["Métronidazole, puis amœbicide de contact"],
    ["Tissulaire", "Contact"],
    "Traitement",
    "Amoebose intestinale ou hépatique : amœbicide diffusible tissulaire (métronidazole 7 à 10 jours, ou un autre nitro-imidazolé), suivi d’un amœbicide de contact (tiliquinol-tilbroquinol 10 jours) pour éradiquer les formes intraluminales et prévenir les rechutes. Abcès hépatique : même schéma ; drainage percutané seulement si abcès volumineux menaçant de se rompre ou échec. Porteur asymptomatique d’E. histolytica : amœbicide de contact seul.",
    PILLY, saisie=ordre("Confirmer Entamoeba histolytica", "Métronidazole 7 à 10 jours", "Amœbicide de contact 10 jours", "Contrôle parasitologique des selles")))
C(Carte("pdig-surveillance", "172-17", "prises-en-charge", "Surveillance post-thérapeutique", "multi", 3,
    "Surveillance après traitement d’une parasitose intestinale ?",
    ["EPS ou scotch-test de contrôle, éosinophilie"],
    ["Vérifier la guérison", "Délai"],
    "Surveillance",
    "Contrôle de l’efficacité : examen parasitologique des selles 3 à 4 semaines après le traitement (giardiose, amoebose), scotch-test après oxyurose, absence d’émission d’anneaux pendant 3 mois après téniasis, examens de selles répétés et normalisation de l’éosinophilie après anguillulose (la sérologie diminue lentement). Le suivi de l’abcès amibien est clinique et biologique ; l’image échographique peut persister des mois.",
    ANOFEL, saisie=multiple("+Examen des selles 3 à 4 semaines après", "+Absence d’anneaux pendant 3 mois après téniasis", "Hausse de l’éosinophilie", "+Scotch-test de contrôle après oxyurose", "Disparition échographique de l’abcès amibien en 1 semaine", "Négativation de la sérologie en 15 jours")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "pdig-traitement": "edn-172-15-v58",
    "pdig-amoebose-ttt": "edn-172-16-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("pdig-w-trt", "172-15", "medicaments", "Traitement des parasitoses digestives", "single", 6,
    "Oxyurose de l’enfant : traitement ?",
    ["Flubendazole, cure renouvelée"],
    ["Famille", "J1 et J15", "Ongles courts"],
    "Benzimidazolé",
    "Oxyurose : flubendazole ou albendazole, deuxième cure 2-3 semaines plus tard, traitement de la famille, hygiène des mains et des ongles. Giardiose : métronidazole. Taeniasis : praziquantel. Ascaridiose : albendazole.",
    ANOFEL, saisie=unique("+Flubendazole, cure renouvelée", "Métronidazole", "Praziquantel", "Ivermectine")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("pdig-d-man1", "172-04", "signes", "Ascaridiose", "single", 4,
    "Ascaridiose : manifestation pulmonaire lors de la migration larvaire ?",
    ["Syndrome de Löffler"],
    ["Infiltrat labile", "Éosinophilie"],
    "Phase",
    "Parasitoses intestinales : troubles digestifs vagues, prurit anal (oxyurose, vulvovaginite chez la fillette), syndrome de Löffler (infiltrat pulmonaire labile, ascaris lors de la migration larvaire), anémie (ankylostome), complications mécaniques (ascaris : occlusion, angiocholite), retard staturo-pondéral chez l’enfant, éosinophilie.",
    ANOFEL, saisie=unique("+Syndrome de Löffler", "Abcès pulmonaire", "Pleurésie purulente", "Pneumothorax")))
C(Carte("pdig-d-man2", "172-04", "signes", "Oxyurose de la fillette", "single", 5,
    "Fillette, prurit anal nocturne et vulvite : parasite ?",
    ["Oxyure"],
    ["Scotch-test", "Nocturne"],
    "Parasite",
    "Oxyurose : prurit anal vespéral, vulvovaginite chez la fillette ; diagnostic par scotch-test anal.",
    ANOFEL, saisie=unique("+Oxyure", "Ténia", "Giardia", "Anguillule")))
C(Carte("pdig-d-man3", "172-04", "complications", "Ascaris : complications", "multi", 5,
    "Ascaridiose massive : complications mécaniques ?",
    ["Occlusion, angiocholite, pancréatite"],
    ["Pelote", "Voies biliaires"],
    "Mécanique",
    "Les vers adultes peuvent former une pelote occlusive ou migrer dans les voies biliaires (angiocholite, pancréatite).",
    ANOFEL, saisie=multiple("+Occlusion intestinale", "+Angiocholite", "+Pancréatite aiguë", "Hépatite fulminante", "Méningite")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("pdig-b-tr1", "172-03", "etiologies", "Transmission féco-orale", "multiple", 4,
    "Parasitoses à transmission féco-orale ?",
    ["Giardiose", "Amoebose", "Oxyurose"],
    ["Mains sales", "Eau"],
    "Transmission",
    "Transmission féco-orale (mains sales, aliments souillés, épidémies hydriques) : giardiose, amoebose, oxyurose, cryptosporidiose. Voie transcutanée : anguillulose, ankylostomose. Viande : téniasis.",
    ANOFEL, saisie=multiple("+Giardiose", "+Amoebose", "+Oxyurose", "Anguillulose", "Ankylostomose")))
C(Carte("pdig-b-tr2", "172-03", "etiologies", "Voie transcutanée", "single", 4,
    "Parasitose digestive acquise par la peau ?",
    ["Anguillulose"],
    ["Marche pieds nus", "Larve"],
    "Transmission",
    "Anguillulose et ankylostomose : pénétration transcutanée des larves (marche pieds nus sur sol humide).",
    PILLY, saisie=unique("+Anguillulose", "Giardiose", "Téniasis", "Oxyurose par auto-infestation")))
C(Carte("pdig-b-am1", "172-07", "maladies", "Amoebose hépatique", "single", 4,
    "Abcès amibien du foie : triade de Fontan ?",
    ["Fièvre, douleur, hépatomégalie"],
    ["Hypochondre droit", "Retour"],
    "Triade",
    "Amoebose intestinale : dysenterie amibienne, colite parfois grave. Hépatique : abcès amibien, parfois des mois après le séjour, avec la triade de Fontan (fièvre, douleur de l’hypochondre droit, hépatomégalie douloureuse).",
    ANOFEL, saisie=unique("+Fièvre, douleur, hépatomégalie", "Ictère, prurit, fièvre", "Ascite, ictère, encéphalopathie", "Diarrhée, vomissements, fièvre")))
C(Carte("pdig-b-am2", "172-07", "maladies", "Délai de l’abcès amibien", "single", 5,
    "Abcès amibien : délai après le séjour ?",
    ["Parfois plusieurs mois"],
    ["Retard", "Dysenterie absente"],
    "Délai",
    "L’abcès amibien peut survenir des mois après le séjour, souvent sans dysenterie concomitante.",
    PILLY, saisie=unique("+Parfois plusieurs mois", "Moins de 7 jours", "Pendant le séjour", "Plus de 10 ans")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("pdig-n-trt1", "172-15", "medicaments", "Traitement des parasitoses digestives", "match", 5,
    "Associer parasite et traitement",
    ["Associer"],
    ["Ver", "Protozoaire"],
    "Traitements",
    "Giardiose : nitro-imidazolé (métronidazole 5 à 7 jours ou dose unique de tinidazole). Oxyurose : albendazole ou flubendazole, deuxième cure 2-3 semaines plus tard, toute la famille, mesures d’hygiène. Taeniasis : praziquantel ou niclosamide. Ascaridiose : albendazole en prise unique.",
    PILLY, saisie=appariement(("Giardiose", "Métronidazole"), ("Taeniasis", "Praziquantel"), ("Ascaridiose", "Albendazole"))))
C(Carte("pdig-n-oxy1", "172-15", "prises-en-charge", "Oxyurose", "multiple", 5,
    "Oxyurose : modalités du traitement ?",
    ["Deuxième cure à 2-3 semaines", "Traiter la famille", "Ongles courts"],
    ["Auto-infestation", "Prurit anal"],
    "Modalités",
    "Oxyurose : albendazole ou flubendazole, deuxième cure 2-3 semaines plus tard (cycle), traitement de toute la famille, mesures d’hygiène (ongles courts, lavage des mains, linge).",
    ANOFEL, saisie=multiple("+Deuxième cure à 2-3 semaines", "+Traiter la famille", "+Ongles courts", "Antibiothérapie associée", "Régime sans gluten")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("pdig-t-tae1", "172-13", "germes", "Taenia et oxyure", "match", 3,
    "Ver intestinal : aspect ?",
    ["Appariement"],
    ["Anneaux", "Sous-vêtements"],
    "Image",
    "Le Taenia est un ver plat en ruban de plusieurs mètres ; ses anneaux (T. saginata) sortent activement par l’anus en dehors des selles, retrouvés dans les sous-vêtements. Les oxyures sont de petits vers cylindriques filiformes blancs de 1 à 2 cm.",
    ANOFEL, saisie=appariement(("Ver plat en ruban", "Taenia"), ("Ver blanc filiforme de 1 cm", "Oxyure"), ("Ver rond de 20 cm", "Ascaris"))))
C(Carte("pdig-t-tae2", "172-13", "signes", "Anneaux de Taenia", "single", 4,
    "Anneaux mobiles dans les sous-vêtements : parasite ?",
    ["Taenia saginata"],
    ["Bœuf", "Ruban"],
    "Image",
    "T. saginata (bœuf peu cuit) : anneaux qui sortent activement par l’anus en dehors des selles, retrouvés dans les sous-vêtements ou la literie.",
    ANOFEL, saisie=unique("+Taenia saginata", "Ascaris", "Giardia", "Anguillule")))
C(Carte("pdig-t-foie1", "172-02", "germes", "Parasitoses hépatiques", "match", 4,
    "Parasitose hépatique : contamination ?",
    ["Appariement"],
    ["Foie", "Abcès"],
    "Agents",
    "Amoebose hépatique (Entamoeba histolytica, eau et aliments souillés) ; distomatose (Fasciola hepatica, cresson sauvage) ; hydatidose (Echinococcus granulosus, chien) ; les oxyures n’atteignent pas le foie.",
    ANOFEL, saisie=appariement(("Fasciola hepatica", "Cresson sauvage"), ("Entamoeba histolytica", "Eau souillée"), ("Echinococcus granulosus", "Contact avec le chien"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("pdig-o-epp1", "172-10", "biologie", "Examen parasitologique des selles", "truefalse", 3,
    "Recherche de parasites dans les selles : vrai ou faux ?",
    ["Évaluer"],
    ["Helminthes", "Protozoaires"],
    "EPS",
    "EPS répété 3 fois à quelques jours d’intervalle (émission intermittente) ; les œufs n’apparaissent qu’après la maturation du ver (≈ 2 mois pour le tænia) ; éosinophilie présente avec les helminthes en migration, absente avec les protozoaires ; anneaux ou vers visibles parfois.",
    ANOFEL, saisie=vrai_faux("V Examen répété trois fois | Examen unique suffisant", "V Éosinophilie avec les helminthes | Éosinophilie avec les protozoaires", "V Œufs absents en phase précoce | Œufs présents dès la contamination")))
C(Carte("pdig-o-ang1", "172-05", "maladies", "Anguillulose : évoquer", "multiple", 4,
    "Anguillulose : situations devant la faire évoquer ?",
    ["Larva currens", "Éosinophilie inexpliquée", "Septicémie à Gram négatif", "Corticothérapie chez un sujet exposé"],
    ["Strongyloides", "Auto-infestation"],
    "Évoquer",
    "Évoquer une anguillulose devant : éosinophilie, larva currens, troubles digestifs chez un sujet ayant séjourné en zone tropicale, même des décennies auparavant (cycle d’auto-infestation), septicémies ou méningites à bacilles Gram négatif. La corticothérapie expose à l’anguillulose maligne : traitement présomptif par ivermectine avant toute corticothérapie chez un sujet exposé.",
    ANOFEL, saisie=multiple("+Larva currens", "+Éosinophilie inexpliquée", "+Septicémie à Gram négatif", "+Corticothérapie chez un sujet exposé", "Séjour récent en Scandinavie", "Consommation de bœuf cru")))
C(Carte("pdig-o-ang2", "172-05", "prises-en-charge", "Corticothérapie et anguillulose", "unique", 4,
    "Ancien séjour tropical, corticothérapie prévue : mesure ?",
    ["Ivermectine présomptive"],
    ["Hyperinfestation", "Strongyloides"],
    "Prévention",
    "Le cycle d’auto-infestation permet une persistance pendant des décennies ; une corticothérapie déclenche une anguillulose maligne (hyperinfestation, septicémie à Gram négatif) : ivermectine présomptive avant toute corticothérapie chez un sujet exposé.",
    PILLY, saisie=unique("+Ivermectine présomptive", "Albendazole après la corticothérapie", "Sérologie isolée à 6 mois", "Corticothérapie à demi-dose")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("pdig-i-cry1", "172-06", "germes", "Cryptosporidiose : terrain", "multiple", 5,
    "Cryptosporidiose : circonstances évocatrices ?",
    ["Déficit immunitaire", "Contact avec des veaux", "Eau de boisson contaminée", "Épidémie en piscine"],
    ["Oocystes", "Zoonose"],
    "Cryptosporidium",
    "Cryptosporidiose : immunocompétent, diarrhée aqueuse avec douleurs abdominales, spontanément résolutive en 1 à 2 semaines ; immunodéprimé (VIH avec CD4 < 200, greffé), diarrhée chronique profuse avec déshydratation, atteinte biliaire possible. Contamination : eau, piscines, contact avec des veaux.",
    ANOFEL, saisie=multiple("+Déficit immunitaire", "+Contact avec des veaux", "+Eau de boisson contaminée", "+Épidémie en piscine", "Consommation de porc cru", "Baignade en eau douce africaine")))
C(Carte("pdig-i-cry2", "172-06", "complications", "Cryptosporidiose et immunodépression", "match", 5,
    "Terrain et évolution de la cryptosporidiose : appariez.",
    ["Appariement"],
    ["CD4", "Protozoaire"],
    "Terrains",
    "Immunocompétent : diarrhée spontanément résolutive en 1 à 2 semaines. Immunodéprimé : diarrhée chronique profuse, déshydratation, atteinte biliaire possible (cholangite).",
    ANOFEL, saisie=appariement(("Immunocompétent", "Guérison en 1 à 2 semaines"), ("Immunodéprimé", "Diarrhée chronique profuse"), ("VIH avancé", "Cholangite possible"))))
C(Carte("pdig-i-par1", "172-01", "germes", "Parasitoses intestinales", "match", 4,
    "Parasitose et contexte : appariez.",
    ["Appariement"],
    ["Métropole", "Tropiques"],
    "Parasites",
    "Giardiose : la plus fréquente des protozooses en France. Oxyurose : prurit anal de l’enfant. Téniasis : anneaux dans les selles, viande crue. Amoebose : surtout après séjour tropical. Anguillulose : séjour tropical, même ancien.",
    ANOFEL, saisie=appariement(("Giardiose", "Protozoose fréquente en France"), ("Oxyurose", "Prurit anal de l’enfant"), ("Téniasis", "Anneaux dans les selles"), ("Amoebose", "Séjour tropical"), ("Anguillulose", "Séjour tropical ancien"))))
C(Carte("pdig-i-par2", "172-01", "germes", "Protozoose fréquente en France", "unique", 3,
    "Protozoose intestinale la plus fréquente en France ?",
    ["Giardiose"],
    ["Diarrhée", "Malabsorption"],
    "Protozoaire",
    "La giardiose est la plus fréquente des protozooses intestinales en France (diarrhée, malabsorption) ; traitement par métronidazole. L’amoebose s’observe surtout après séjour tropical.",
    ANOFEL, saisie=unique("+Giardiose", "Amoebose", "Cryptosporidiose", "Cyclosporose")))
C(Carte("pdig-i-sol1", "172-08", "complications", "Cysticercose", "unique", 4,
    "Épilepsie acquise en pays d’endémie : parasitose en cause ?",
    ["Cysticercose"],
    ["Porc", "Larves"],
    "Neurocysticercose",
    "L’ingestion d’œufs de Taenia solium (péril fécal, auto-infestation) donne la cysticercose : larves enkystées dans les muscles et le cerveau ; première cause d’épilepsie acquise dans les pays d’endémie. Le téniasis à T. solium vient de la viande de porc mal cuite.",
    ANOFEL, saisie=unique("+Cysticercose", "Toxoplasmose", "Anguillulose", "Échinococcose alvéolaire")))
C(Carte("pdig-i-sol2", "172-08", "mecanismes", "Taenia solium : contamination", "match", 5,
    "Forme ingérée de T. solium et maladie : appariez.",
    ["Appariement"],
    ["Porc", "Péril fécal"],
    "Cycle",
    "Ingestion de cysticerques (viande de porc mal cuite) : téniasis intestinal. Ingestion d’œufs (péril fécal, auto-infestation) : cysticercose (larves enkystées dans muscles, cerveau, œil).",
    ANOFEL, saisie=appariement(("Viande de porc mal cuite", "Téniasis intestinal"), ("Œufs par péril fécal", "Cysticercose"), ("Auto-infestation", "Cysticercose chez le porteur"))))
C(Carte("pdig-i-sol3", "172-08", "complications", "Cysticercose : localisations", "multiple", 4,
    "Cysticercose : localisations des larves ?",
    ["Cerveau", "Muscles", "Œil", "Tissu sous-cutané"],
    ["Kystes", "Calcifications"],
    "Larves",
    "Les larves de T. solium s’enkystent dans les muscles, le tissu sous-cutané, le cerveau (neurocysticercose : épilepsie, hypertension intracrânienne) et l’œil ; calcifications à l’imagerie.",
    ANOFEL, saisie=multiple("+Cerveau", "+Muscles", "+Œil", "+Tissu sous-cutané", "Lumière intestinale", "Voies biliaires")))
C(Carte("pdig-i-ami1", "172-16", "medicaments", "Amoebose : traitement", "unique", 5,
    "Abcès amibien traité par métronidazole : relais ?",
    ["Tiliquinol-tilbroquinol"],
    ["Tissulaire", "Luminal"],
    "Amœbicides",
    "Amoebose intestinale ou hépatique : amœbicide diffusible tissulaire (métronidazole ou un autre nitro-imidazolé), puis amœbicide de contact (tiliquinol-tilbroquinol 10 jours) pour éradiquer les formes intraluminales. Drainage percutané seulement si abcès volumineux menaçant de se rompre.",
    ANOFEL, saisie=unique("+Tiliquinol-tilbroquinol", "Albendazole", "Ivermectine", "Praziquantel")))
C(Carte("pdig-i-ami2", "172-16", "prises-en-charge", "Abcès amibien : drainage", "unique", 5,
    "Abcès amibien du foie : indication du drainage percutané ?",
    ["Abcès volumineux menaçant de se rompre"],
    ["Nitro-imidazolé", "Échographie"],
    "Drainage",
    "L’abcès amibien guérit sous métronidazole ; le drainage percutané est réservé à l’abcès volumineux menaçant de se rompre ou à l’échec du traitement médical.",
    ANOFEL, saisie=unique("+Abcès volumineux menaçant de se rompre", "Abcès amibien non compliqué", "Abcès de moins de 3 cm", "Fièvre au premier jour")))
C(Carte("pdig-i-ang1", "172-11", "biologie", "Anguillulose : recherche", "multiple", 5,
    "Anguillulose : modalités de recherche ?",
    ["Méthode de Baermann", "Sérologie", "Demande explicite au laboratoire", "Éosinophilie comme argument"],
    ["Larves", "Corticoïdes"],
    "Strongyloïdes",
    "L’examen parasitologique standard détecte mal les larves d’anguillule : demande explicite d’extraction (méthode de Baermann) et sérologie. L’éosinophilie est un argument mais peut manquer chez l’immunodéprimé. Rechercher avant corticothérapie chez un sujet ayant séjourné en zone tropicale.",
    ANOFEL, saisie=multiple("+Méthode de Baermann", "+Sérologie", "+Demande explicite au laboratoire", "+Éosinophilie comme argument", "Scotch-test anal", "Frottis sanguin")))
C(Carte("pdig-i-ang2", "172-11", "biologie", "Anguillulose et éosinophilie", "vrai_faux", 5,
    "Recherche d’anguillulose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Corticoïdes", "Tropiques"],
    "Diagnostic",
    "L’examen parasitologique standard détecte mal les larves ; l’éosinophilie peut manquer chez l’immunodéprimé ; dépistage avant corticothérapie chez un sujet ayant séjourné en zone d’endémie.",
    ANOFEL, saisie=vrai_faux("V Examen standard peu sensible | Examen standard très sensible", "V Éosinophilie possiblement absente chez l’immunodéprimé | Éosinophilie majorée chez l’immunodéprimé", "V Recherche avant corticothérapie | Recherche après corticothérapie")))
C(Carte("pdig-i-crs1", "172-12", "biologie", "Cryptosporidiose : diagnostic", "multiple", 5,
    "Cryptosporidiose : modalités de recherche ?",
    ["Demande spécifique au laboratoire", "Coloration de Ziehl-Neelsen modifiée", "Immunofluorescence", "PCR multiplex de diarrhée"],
    ["Oocystes", "Selles"],
    "Recherche",
    "Les oocystes de Cryptosporidium ne sont pas vus à l’examen parasitologique standard : demande spécifique (coloration de Ziehl-Neelsen modifiée, immunofluorescence, PCR, souvent incluse dans les panels multiplex de diarrhée).",
    ANOFEL, saisie=multiple("+Demande spécifique au laboratoire", "+Coloration de Ziehl-Neelsen modifiée", "+Immunofluorescence", "+PCR multiplex de diarrhée", "Hémocultures", "Scotch-test anal")))
C(Carte("pdig-i-crs2", "172-12", "biologie", "Oocystes et EPS", "unique", 5,
    "Diarrhée chronique d’un patient VIH, EPS standard négatif : conduite ?",
    ["Recherche spécifique de Cryptosporidium"],
    ["Oocystes", "Immunodépression"],
    "Laboratoire",
    "Les oocystes de Cryptosporidium ne sont pas vus à l’examen parasitologique standard : demander une recherche spécifique (Ziehl-Neelsen modifié, immunofluorescence, PCR) ; idem pour microsporidies.",
    ANOFEL, saisie=unique("+Recherche spécifique de Cryptosporidium", "Conclure à une cause non infectieuse", "Coloscopie d’emblée sans autre examen", "Traitement par albendazole d’épreuve")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("pdig-a-oxy1", "172-14", "germes", "Oxyures : aspect", "truefalse", 2,
    "Oxyures : vrai ou faux ?",
    ["Évaluer"],
    ["Enfant", "Prurit"],
    "Aspect",
    "Enterobius vermicularis : petits vers ronds blancs de 0,5 à 1 cm, « petits fils blancs » mobiles visibles à la marge anale le soir. Les femelles pondent sur la marge anale, d’où le prurit anal vespéral et le diagnostic par scotch-test.",
    ANOFEL, saisie=vrai_faux("V Vers de 0,5 à 1 cm | Vers de 1 mètre", "V Ponte sur la marge anale | Ponte dans le duodénum", "V Visibles le soir | Visibles surtout à midi")))
C(Carte("pdig-a-oxy2", "172-14", "biologie", "Diagnostic d’oxyurose", "unique", 2,
    "Prurit anal vespéral de l’enfant : examen diagnostique ?",
    ["Scotch-test anal"],
    ["Œufs", "Marge"],
    "Diagnostic",
    "Les femelles d’Enterobius vermicularis pondent sur la marge anale : le scotch-test matinal recueille les œufs.",
    ANOFEL, saisie=unique("+Scotch-test anal", "Toucher anal", "Sérologie", "Coloscopie")))
C(Carte("pdig-a-oxy3", "172-14", "germes", "Agent de l’oxyurose", "unique", 2,
    "Petits vers ronds blancs mobiles à la marge anale : parasite ?",
    ["Enterobius vermicularis"],
    ["Fils", "Soir"],
    "Agent",
    "Les oxyures (Enterobius vermicularis) sont des nématodes de 0,5 à 1 cm, visibles à la marge anale le soir.",
    ANOFEL, saisie=unique("+Enterobius vermicularis", "Taenia saginata", "Ascaris lumbricoides", "Giardia intestinalis")))
C(Carte("pdig-a-sur1", "172-17", "biologie", "Suivi post-thérapeutique", "truefalse", 3,
    "Parasitoses intestinales : suivi, vrai ou faux ?",
    ["Évaluer"],
    ["Contrôle", "Échographie"],
    "Suivi",
    "Après traitement d’une giardiose ou d’une amoebose, un contrôle parasitologique des selles vérifie l’éradication. Le suivi de l’abcès amibien est clinique et biologique ; la sérologie diminue lentement, l’image échographique peut persister des mois sans signifier un échec.",
    ANOFEL, saisie=vrai_faux("V Image échographique persistante possible | Image échographique normalisée en 48 h", "V Sérologie lentement décroissante | Sérologie négativée en une semaine", "V Suivi de l’abcès clinique | Suivi de l’abcès par ponctions répétées")))
C(Carte("pdig-a-ami1", "172-09", "biologie", "Amoebose : diagnostic", "match", 3,
    "Forme d’amoebose et examen : appariez.",
    ["Appariement"],
    ["Entamoeba", "Foie"],
    "Diagnostic",
    "Amoebose intestinale : examen parasitologique des selles (formes hématophages), rectoscopie (ulcérations en coup d’ongle). Abcès amibien du foie : échographie et sérologie, positive précocement ; la ponction n’est pas nécessaire sauf doute (pus « chocolat »).",
    ANOFEL, saisie=appariement(("Amoebose intestinale", "Examen des selles"), ("Abcès hépatique", "Sérologie"), ("Rectoscopie", "Ulcérations en coup d’ongle"))))
C(Carte("pdig-a-ami2", "172-09", "biologie", "Abcès amibien : ponction", "truefalse", 3,
    "Abcès amibien du foie : vrai ou faux ?",
    ["Évaluer"],
    ["Pus", "Sérologie"],
    "Diagnostic",
    "La sérologie est positive précocement ; la ponction n’est pas nécessaire sauf doute diagnostique ou risque de rupture ; le pus est « chocolat » et ne contient habituellement pas d’amibes.",
    ANOFEL, saisie=vrai_faux("V Sérologie positive précocement | Sérologie positive après 6 mois", "V Ponction réservée au doute | Ponction de principe", "V Pus chocolat | Pus vert fétide")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("pdig-u2-par1", "172-04", "germes", "Parasitoses intestinales", "match", 3,
    "Associer chaque parasitose intestinale à sa manifestation.",
    ["Appariement"],
    ["Helminthe", "Selles"],
    "Clinique",
    "Oxyurose : prurit anal vespéral, diagnostic par scotch-test anal. Ascaridiose : syndrome de Löffler (infiltrat pulmonaire labile) lors de la migration larvaire ; les vers adultes peuvent former une pelote occlusive. Tæniasis : anneaux dans les sous-vêtements, troubles digestifs vagues. Giardiose : diarrhée, malabsorption, retard staturo-pondéral chez l’enfant.",
    ANOFEL, saisie=appariement(("Oxyurose", "Scotch-test"), ("Ascaridiose", "Löffler"), ("Tæniasis", "Anneaux mobiles"), ("Giardiose", "Malabsorption"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("pdig-w2-tra1", "172-03", "germes", "Transmission des parasitoses digestives", "match", 3,
    "Associer chaque parasite à son mode de transmission.",
    ["Appariement"],
    ["Contamination", "Hôte"],
    "Transmission",
    "Transmission féco-orale (aliments souillés, mains sales, épidémies hydriques) : oxyure, ascaris, Giardia, amibe. Consommation de viande mal cuite : tænias (bœuf, porc). Voie transcutanée, pénétration transcutanée des larves (marche pieds nus sur sol humide) : ankylostome, anguillule.",
    ANOFEL, saisie=appariement(("Anguillule", "Pieds nus sur sol humide"), ("Tænia saginata", "Bœuf mal cuit"), ("Giardia", "Eau souillée"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("pdig-x2-tae1", "172-13", "germes", "Ténia et oxyure", "match", 2,
    "Associer chaque parasite à son aspect macroscopique.",
    ["Appariement"],
    ["Intestin", "Ver"],
    "Aspect",
    "Tænia : anneaux blancs rectangulaires qui sortent activement par l’anus en dehors des selles, retrouvés dans les sous-vêtements. Oxyures : petits vers cylindriques filiformes blancs de 1 à 2 cm, prurit anal vespéral. Ascaris : grand ver rond de 15 à 30 cm.",
    ANOFEL, saisie=appariement(("Tænia", "Anneaux rectangulaires mobiles"), ("Oxyure", "Petit ver filiforme de 1 cm"), ("Ascaris", "Grand ver rond de 20 cm"))))
C(Carte("pdig-x2-amo1", "172-07", "maladies", "Amœbose intestinale et hépatique", "truefalse", 2,
    "Amœbose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Parasite", "Voyage"],
    "Formes",
    "Amœbose intestinale : dysenterie amibienne, colite amibienne parfois grave. Amœbose hépatique : triade de Fontan (fièvre, douleur de l’hypochondre droit, hépatomégalie douloureuse), souvent sans dysenterie concomitante ni antécédent de dysenterie.",
    ANOFEL, saisie=vrai_faux("V Abcès hépatique souvent sans dysenterie concomitante | Abcès hépatique précédé d’une dysenterie dans la règle", "V Triade de Fontan | Triade de Charcot", "V Colite parfois grave | Colite bénigne en règle")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("pdig-y2-am1", "172-16", "medicaments", "Traitement de l’amœbose", "order", 2,
    "Ordonner le traitement d’une amœbose hépatique.",
    ["Ordre"],
    ["Parasite", "Foie"],
    "Séquence",
    "Amœbose intestinale ou hépatique : amœbicide diffusible tissulaire (métronidazole ou autre nitro-imidazolé) puis amœbicide de contact (tiliquinol-tilbroquinol) pour éradiquer les formes intraluminales et prévenir les rechutes ; drainage réservé à l’abcès volumineux ou à l’échec du traitement médical.",
    PILLY, saisie=ordre("Nitro-imidazolé tissulaire", "Amœbicide de contact", "Contrôle de la guérison")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("pdig-d3-tae1", "172-13", "germes", "Tænia : contamination", "unique", 2,
    "Tænia saginata : mode de contamination ?",
    ["Viande de bœuf peu cuite"],
    ["Intestin", "Ver"],
    "Contamination",
    "Taenia saginata (bœuf) et Taenia solium (porc) : contamination par ingestion de viande crue ou peu cuite contenant des cysticerques ; anneaux blancs, plats, rectangulaires de 1 à 2 cm, mobiles (T. saginata) retrouvés dans les sous-vêtements ; traitement par praziquantel ou niclosamide ; T. solium expose à la cysticercose par ingestion d’œufs.",
    ANOFEL, saisie=unique("+Viande de bœuf peu cuite", "Eau de baignade douce contaminée", "Légumes crus souillés par des œufs", "Pénétration transcutanée")))
C(Carte("pdig-d3-oxy1", "172-04", "prises-en-charge", "Oxyurose : traitement", "multiple", 2,
    "Oxyurose : traitement ?",
    ["Albendazole", "Deuxième prise à 2-3 semaines", "Traiter l’entourage familial"],
    ["Anus", "Enfant"],
    "Traitement",
    "Oxyurose (Enterobius vermicularis) : prurit anal vespéral, vulvite chez la fillette ; diagnostic par scotch-test anal le matin ; traitement par flubendazole ou albendazole, à renouveler à 2-3 semaines, traiter toute la famille, ongles courts, lavage du linge.",
    ANOFEL, saisie=multiple("+Albendazole", "+Deuxième prise à 2-3 semaines", "+Traiter l’entourage familial", "Métronidazole 7 jours", "Traitement du seul enfant")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("pdig-e3-cry1", "172-06", "germes", "Cryptosporidiose : diagnostic", "unique", 2,
    "Cryptosporidiose : diagnostic biologique ?",
    ["Selles : Ziehl-Neelsen modifiée ou PCR"],
    ["Diarrhée", "Parasite"],
    "Diagnostic",
    "Cryptosporidiose : diarrhée aqueuse transmise par l’eau (oocystes résistants au chlore), sévère et chronique chez l’immunodéprimé (VIH avec CD4 < 200/mm3) ; à évoquer aussi en contexte d’épidémie hydrique ou chez l’enfant ; diagnostic : examen parasitologique des selles avec coloration de Ziehl-Neelsen modifiée ou PCR.",
    ANOFEL, saisie=unique("+Selles : Ziehl-Neelsen modifiée ou PCR", "Hémocultures", "Sérologie", "Goutte épaisse et frottis sanguin répétés")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("pdig-i3-par1", "172-04", "germes", "Parasitoses intestinales : manifestations", "match", 3,
    "Vers intestinaux : relier chaque parasite à son signe d’appel",
    ["Appariement"],
    ["Intestin", "Vers"],
    "Parasitoses",
    "Oxyurose : prurit anal vespéral, diagnostic par scotch-test anal le matin ; ascaridiose : infiltrat pulmonaire labile (syndrome de Löffler) lors de la migration larvaire, pelote occlusive, migration dans les voies biliaires ; téniasis : sortie d’anneaux à la marge anale ; giardiose : diarrhée, malabsorption, retard staturo-pondéral chez l’enfant.",
    ANOFEL, saisie=appariement(("Oxyurose", "Scotch-test anal"), ("Ascaridiose", "Infiltrat pulmonaire labile"), ("Téniasis", "Anneaux à la marge anale"), ("Giardiose", "Malabsorption de l’enfant"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("pdig-j3-trans1", "172-03", "germes", "Parasitoses digestives : transmission", "match", 3,
    "Parasites digestifs : relier chacun à sa voie de contamination",
    ["Appariement"],
    ["Intestin", "Parasite"],
    "Transmission",
    "Transmission féco-orale (eau, crudités, mains sales) : amibiase, giardiose, ascaridiose, épidémies hydriques ; oxyurose : auto-réinfestation par les mains après grattage ; voie transcutanée (pénétration transcutanée des larves, marche pieds nus sur sol humide) : anguillulose, ankylostomose ; viande peu cuite : tæniasis.",
    ANOFEL, saisie=appariement(("Oxyure", "Auto-réinfestation par grattage"), ("Anguillule", "Pénétration des larves par la peau"), ("Tænia saginata", "Viande de bœuf peu cuite"), ("Ascaris", "Crudités souillées"))))
C(Carte("pdig-ov2-tae1", "172-13", "germes", "Tænia : taille", "unique", 2,
    "Tænia adulte dans l’intestin : longueur habituelle ?",
    ["Plusieurs mètres"],
    ["Ruban", "Anneaux"],
    "Taille",
    "Le Tænia (saginata, solium) est un ver plat segmenté en ruban de plusieurs mètres, dont les anneaux blancs rectangulaires (1 à 2 cm) sortent activement par l’anus en dehors des selles ; l’ascaris est un ver rond de 15 à 30 cm, l’oxyure un ver filiforme d’environ 1 cm.",
    ANOFEL, saisie=unique("+Plusieurs mètres", "Environ 1 cm", "15 à 30 cm", "Quelques millimètres")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("pdig-k3-cry1", "172-12", "biologie", "Cryptosporidiose : recherche", "truefalse", 2,
    "Recherche de cryptosporidies : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Selles", "Immunodépression"],
    "Cryptosporidium",
    "Les oocystes de Cryptosporidium ne sont pas vus à l’examen parasitologique standard : recherche spécifique à demander (coloration de Ziehl-Neelsen modifiée, immunofluorescence, PCR, souvent incluse dans les panels multiplex de diarrhée), notamment chez l’immunodéprimé ; idem pour microsporidies.",
    ANOFEL, saisie=vrai_faux("V Recherche spécifique à demander | Vus à l’examen standard", "V Ziehl-Neelsen modifiée | Coloration de Gram", "F Microsporidies vues en standard | Microsporidies : recherche spécifique")))
C(Carte("pdig-k3-cry2", "172-06", "germes", "Cryptosporidiose : contexte", "truefalse", 2,
    "Infection à Cryptosporidium : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Diarrhée", "Eau"],
    "Cryptosporidium",
    "Cryptosporidiose : diarrhée aqueuse spontanément résolutive en 1 à 2 semaines chez l’immunocompétent ; grave et chronique chez l’immunodéprimé (VIH avec CD4 bas, greffés) avec dénutrition, atteinte biliaire possible ; épidémies hydriques (oocystes résistants au chlore), contact avec des veaux ; elle doit être recherchée spécifiquement (Ziehl-Neelsen modifiée).",
    ANOFEL, saisie=vrai_faux("V Oocystes résistants au chlore | Oocystes détruits par le chlore", "V Chronique chez l’immunodéprimé | Résolutive chez l’immunodéprimé en règle", "F Vue à l’examen standard des selles | Recherche spécifique nécessaire")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-172-01", "172-10", "biologie", "Parasitoses digestives", "unique", 5,
    "Anguillulose : méthode d’examen des selles ?",
    ["Technique de Baermann"],
    ["Larves mobiles", "Hygrotropisme"],
    "Exploration",
    "Les larves d’anguillules migrent vers l’eau tiède : Baermann ou culture ; sérologie utile.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Technique de Baermann", "Technique du scotch-test", "Coproculture", "Goutte épaisse")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-172-02", "172-02", "signes", "Abcès amibien", "unique", 5,
    "Abcès amibien du foie ponctionné : quel aspect du pus ?",
    ["Chocolat"],
    ["Inodore", "Séjour tropical"],
    "Sémiologie",
    "Le métronidazole suffit le plus souvent ; ponction si menace de rupture.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Chocolat", "Vert fétide", "Clair comme de l’eau", "Laiteux")))
C(Carte("v70-172-03", "172-02", "complications", "Kyste hydatique", "unique", 5,
    "Kyste hydatique du foie : quel risque immédiat si on le ponctionne sans précaution ?",
    ["Choc anaphylactique"],
    ["Échinococcose", "Liquide sous tension"],
    "Complication",
    "La fuite du liquide donne aussi une dissémination dans le péritoine.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Choc anaphylactique", "Coma hépatique", "Thrombose porte", "Ictère nu")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-172-04", "172-10", "biologie", "Parasitoses intestinales", "unique", 7,
    "Bilharziose digestive : où trouver les œufs si les selles sont négatives ?",
    ["Biopsie rectale"],
    ["Œufs à éperon latéral", "Schistosoma mansoni"],
    "Biologie",
    "La sérologie affirme le contact.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Biopsie rectale", "Biopsie duodénale", "Scotch-test", "Myélogramme")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-172-05", "172-01", "biologie", "Parasitoses", "unique", 7,
    "Quelle parasitose digestive autochtone ne donne pas d’éosinophilie ?",
    ["Oxyurose"],
    ["Ver confiné à la lumière", "Prurit anal"],
    "Biologie",
    "Protozooses : pas d’éosinophilie non plus.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Oxyurose", "Anguillulose", "Ascaridiose", "Trichinose")))
C(Carte("v70-172-06", "172-01", "etiologies", "Parasitoses", "unique", 7,
    "Par quel aliment attrape-t-on Taenia saginata ?",
    ["Bœuf peu cuit"],
    ["Anneaux mobiles", "Praziquantel"],
    "Nutrition",
    "Porc : T. solium.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Bœuf peu cuit", "Porc peu cuit", "Poisson cru", "Cresson")))
C(Carte("v70-172-07", "172-02", "medicaments", "Parasitoses", "unique", 7,
    "Distomatose hépatique : quel traitement ?",
    ["Triclabendazole"],
    ["Fasciola hepatica", "Éosinophilie majeure"],
    "Repère",
    "Le praziquantel échoue.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Triclabendazole", "Praziquantel", "Métronidazole", "Ivermectine")))
C(Carte("v70-172-08", "172-10", "biologie", "Parasitoses", "unique", 7,
    "Oxyurose : quand poser le scotch-test ?",
    ["Le matin avant la toilette"],
    ["Marge anale", "Œufs"],
    "Exploration",
    "Prurit anal vespéral.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Le matin avant la toilette", "Après la selle", "En soirée après le bain", "N’importe quand")))
C(Carte("v70-172-09", "172-15", "medicaments", "Parasitoses", "unique", 7,
    "Neurocysticercose : quel traitement associer à l’albendazole ?",
    ["Corticoïde"],
    ["Œdème autour des kystes", "Antiépileptique"],
    "Repère",
    "Réaction inflammatoire à la lyse.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Corticoïde", "Antibiotique", "Antiviral", "Diurétique au long cours")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-172-10", "172-06", "medicaments", "Cryptosporidiose", "unique", 7,
    "Diarrhée à cryptosporidies chez un patient au stade sida : quel traitement compte le plus ?",
    ["Trithérapie antirétrovirale"],
    ["Remontée des CD4", "Nitazoxanide, effet modeste"],
    "Repère",
    "Réhydratation.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Trithérapie antirétrovirale", "Métronidazole", "Albendazole", "Amoxicilline")))
C(Carte("v70-172-11", "172-09", "sante-publique", "Amoebose", "unique", 7,
    "Abcès amibien du foie : après quel délai du séjour peut-il survenir ?",
    ["Mois, voire années"],
    ["Pas toujours de diarrhée", "Homme jeune"],
    "Santé publique",
    "Sérologie positive dès J7-10.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Mois, voire années", "Quelques heures", "2 jours au plus", "Seulement pendant le séjour")))
C(Carte("v70-172-12", "172-14", "medicaments", "Oxyurose", "unique", 7,
    "Oxyurose : quel schéma de flubendazole ?",
    ["1 dose, répétée à J15-20"],
    ["Toute la famille le même jour", "Ongles courts"],
    "Délai",
    "Laver les draps.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+1 dose, répétée à J15-20", "3 fois par jour, 1 mois", "Une dose par an", "5 jours sans rappel")))
C(Carte("v71-172-01", "172-15", "signes", "Démangeaison du soir", "unique", 2,
    "Quel signe fait penser à une oxyurose ?",
    ["Prurit anal nocturne"],
    ["Enfant agité au coucher", "Petits vers blancs"],
    "Signe",
    "La femelle sort pondre le soir sur la marge anale.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Prurit anal nocturne", "Diarrhée sanglante", "Toux sèche", "Éruption du tronc")))
C(Carte("v71-172-02", "172-15", "imagerie", "Bande collante", "unique", 3,
    "Quel examen simple prouve une oxyurose ?",
    ["Scotch-test"],
    ["Le matin avant toilette", "Œufs de la marge anale"],
    "Examen",
    "L’examen classique des selles rate les œufs.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Scotch-test", "Coproculture", "Hémogramme", "Sérologie")))
C(Carte("v71-172-03", "172-15", "prises-en-charge", "Famille et oxyures", "unique", 3,
    "Qui traite-t-on quand un enfant a des oxyures ?",
    ["Toute la famille"],
    ["Le même jour", "Reprise à deux ou trois semaines"],
    "Personnes",
    "Ongles courts, linge et draps lavés le même jour.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Toute la famille", "L’enfant malade", "La mère", "La classe")))
C(Carte("v71-172-04", "172-15", "mecanismes", "Pourquoi deux cures", "unique", 5,
    "Pourquoi le traitement de l’oxyurose est-il répété ?",
    ["Œufs non détruits"],
    ["Cycle de trois semaines", "Auto-infestation"],
    "Raison",
    "La seconde prise tue les vers nés entre-temps.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Œufs non détruits", "Vers résistants", "Dose trop faible", "Vomissements")))
C(Carte("v71-172-05", "172-15", "medicaments", "Un sirop, puis un autre", "unique", 2,
    "Vers blancs mobiles à l’anus d’un écolier : quel traitement ?",
    ["Flubendazole, cure renouvelée"],
    ["Deuxième prise à J15", "Ongles courts"],
    "Traitement",
    "La seconde prise a lieu quinze jours après.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Flubendazole, cure renouvelée", "Ivermectine en crème", "Métronidazole, dix jours", "Praziquantel, dose unique")))
C(Carte("v71-172-06", "172-15", "medicaments", "Éviter l’œdème autour du kyste", "unique", 4,
    "Kystes cérébraux de Taenia solium traités : quel médicament limite l’inflammation ?",
    ["Corticoïde"],
    ["Lyse des larves", "Antiépileptique aussi"],
    "Médicament",
    "Il est débuté avant l’antiparasitaire.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Corticoïde", "Diurétique thiazidique", "Bêtabloquant", "Aspirine")))
C(Carte("v71-172-07", "172-15", "signes", "Le sommeil gâché", "unique", 1,
    "Quel symptôme gêne l’enfant au coucher quand les femelles pondent ?",
    ["Prurit anal nocturne"],
    ["Vers blancs mobiles", "Fratrie touchée"],
    "Symptôme",
    "Il est maximal en début de nuit.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Prurit anal nocturne", "Hématémèse", "Vomissements fécaloïdes", "Constipation opiniâtre")))
C(Carte("v71-172-08", "172-15", "biologie", "Du ruban adhésif au réveil", "unique", 1,
    "Recherche d’œufs d’Enterobius : quel prélèvement simple ?",
    ["Scotch-test"],
    ["Avant la toilette", "Marge anale"],
    "Prélèvement",
    "On le fait le matin, avant la toilette.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Scotch-test", "Coproculture", "Goutte épaisse", "Coloscopie")))
C(Carte("v71-172-09", "172-15", "prises-en-charge", "Pas seulement le malade", "unique", 1,
    "Un écolier porteur d’Enterobius : à qui étendre le traitement ?",
    ["Toute la famille"],
    ["Même jour", "Linge lavé à 60 °C"],
    "Entourage",
    "Tous sont traités le même jour.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Toute la famille", "Ses voisins", "Le chat de la maison", "Lui seul")))
C(Carte("v71-172-10", "172-15", "mecanismes", "Pourquoi deux fois ?", "unique", 2,
    "Seconde prise de flubendazole à J15 : quelle est sa raison ?",
    ["Œufs non détruits"],
    ["Vers adultes seuls tués", "Cycle de deux à trois semaines"],
    "Raison",
    "Les nouvelles larves deviennent adultes en deux semaines.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Œufs non détruits", "Résistance fréquente", "Mauvais goût du sirop", "Élimination rénale trop rapide")))
C(Carte("v71-172-11", "172-04", "complications", "Une toux en passant", "unique", 4,
    "Infiltrats labiles et éosinophilie au retour des tropiques : quel syndrome ?",
    ["Syndrome de Löffler"],
    ["Migration larvaire", "Radiographie fugace"],
    "Syndrome",
    "Les œufs n’apparaissent que deux mois plus tard dans les selles.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Syndrome de Löffler", "Syndrome de Goodpasture", "Syndrome de Mendelson", "Syndrome de Pancoast")))
C(Carte("v71-172-12", "172-04", "germes", "Petits vers blancs", "unique", 1,
    "Vers blancs d’un centimètre sur la marge anale : quel parasite ?",
    ["Oxyure"],
    ["Scotch-test", "Collectivité scolaire"],
    "Parasite",
    "Il se transmet par les mains et le linge.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Oxyure", "Ascaris", "Ténia", "Ankylostome")))
C(Carte("v71-172-13", "172-08", "complications", "Des kystes dans le cerveau", "unique", 2,
    "Porteur de Taenia solium : quelle atteinte grave si les œufs sont ingérés ?",
    ["Neurocysticercose"],
    ["Épilepsie", "Calcifications au scanner"],
    "Complication",
    "Les larves calcifiées se voient au scanner.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Neurocysticercose", "Occlusion colique", "Anémie de Biermer", "Myocardite")))
C(Carte("v71-172-14", "172-07", "signes", "Trois signes sous les côtes", "unique", 2,
    "Retour d’Inde, foie douloureux : quels signes forment la triade de Fontan ?",
    ["Fièvre, douleur, hépatomégalie"],
    ["Ébranlement douloureux", "Sérologie amibienne"],
    "Triade",
    "L’ébranlement du foie est douloureux.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Fièvre, douleur, hépatomégalie", "Ictère, prurit, urines foncées", "Diarrhée, sang, glaires", "Ascite, œdèmes, fatigue")))
C(Carte("v71-172-15", "172-07", "signes", "Un voyage déjà oublié", "unique", 3,
    "Entre un séjour tropical et un abcès amibien du foie : quel intervalle possible ?",
    ["Parfois plusieurs mois"],
    ["Amibiase intestinale souvent oubliée", "Interroger loin"],
    "Intervalle",
    "La diarrhée du voyage est souvent oubliée.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Parfois plusieurs mois", "Moins de 24 heures", "Trois jours au plus", "Une heure")))
C(Carte("v71-172-16", "172-08", "complications", "Une crise venue d’ailleurs", "unique", 2,
    "Première crise convulsive à 28 ans, enfance en Équateur, calcifications cérébrales : quelle parasitose ?",
    ["Cysticercose"],
    ["Porc mal contrôlé, eau souillée", "Praziquantel sous corticoïde"],
    "Parasitose",
    "On la traite sous couvert de corticoïde.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Cysticercose", "Paludisme", "Ascaridiose", "Trichinellose")))
C(Carte("v71-172-17", "172-06", "biologie", "Colorés en rose sur fond vert", "unique", 3,
    "Oocystes de 5 µm invisibles à l’examen parasitologique standard : quelle technique demander ?",
    ["Selles : Ziehl-Neelsen modifiée ou PCR"],
    ["CD4 effondrés", "À préciser au laboratoire"],
    "Technique",
    "Il faut la demander explicitement au laboratoire.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Selles : Ziehl-Neelsen modifiée ou PCR", "Selles : coloration de Gram", "Sang : goutte épaisse", "Urines : filtration sur membrane")))
C(Carte("v71-172-18", "172-06", "medicaments", "Remonter les CD4 avant tout", "unique", 2,
    "Cryptosporidiose chronique, CD4 à 30 : quelle mesure guérit réellement la diarrhée ?",
    ["Trithérapie antirétrovirale"],
    ["Au-delà de 100 CD4", "Nitazoxanide peu efficace"],
    "Mesure",
    "La diarrhée cède quand l’immunité remonte.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Trithérapie antirétrovirale", "Métronidazole prolongé", "Lopéramide à forte dose", "Régime sans gluten")))
C(Carte("v71-172-19", "172-10", "germes", "La muqueuse plutôt que les selles", "unique", 7,
    "Schistosoma mansoni : quel prélèvement de muqueuse montre les œufs ?",
    ["Biopsie rectale"],
    ["Hypertension portale", "Selles répétées négatives"],
    "Prélèvement",
    "L’œuf porte un éperon latéral.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Biopsie rectale", "Biopsie gastrique", "Biopsie cutanée", "Biopsie labiale")))
C(Carte("v71-172-20", "172-10", "biologie", "La cellophane du réveil", "unique", 7,
    "Cellophane adhésive à l’anus : quel moment est rentable ?",
    ["Le matin avant la toilette"],
    ["Ponte nocturne", "Trois jours de suite"],
    "Moment",
    "La femelle pond la nuit sur les plis de l’anus.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Le matin avant la toilette", "Le soir au coucher", "Après le bain", "Après une selle")))
C(Carte("v71-172-21", "172-01", "maladies", "Un ruban adhésif au réveil", "unique", 7,
    "Scotch-test anal du matin : quelle parasitose recherche-t-il ?",
    ["Oxyurose"],
    ["Prurit du soir", "Toute la famille"],
    "Parasitose",
    "On retraite deux semaines plus tard.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Oxyurose", "Ascaridiose", "Anguillulose", "Trichocéphalose")))
C(Carte("v71-172-22", "172-01", "etiologies", "Une assiette à risque", "unique", 7,
    "Ténia inerme : quelle habitude alimentaire en est la source ?",
    ["Bœuf peu cuit"],
    ["Niclosamide", "Anneaux dans les sous-vêtements"],
    "Source",
    "Le porc transmet Taenia solium, exceptionnel en France.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Bœuf peu cuit", "Porc fumé", "Poisson cru", "Cresson sauvage")))
C(Carte("v71-172-23", "172-02", "medicaments", "Après le cresson", "unique", 7,
    "Douve du foie : quel antiparasitaire prescrire ?",
    ["Triclabendazole"],
    ["Avis spécialisé", "Prise unique répétée"],
    "Molécule",
    "Le praziquantel, actif sur les autres trématodes, échoue ici.",
    ("CMIT · E. Pilly, item 172 Parasitoses digestives", "https://www.infectiologie.com"), saisie=unique("+Triclabendazole", "Praziquantel", "Mébendazole", "Pyrantel")))
C(Carte("v71-172-24", "172-03", "germes", "Pieds nus dans la terre", "unique", 4,
    "Patient né aux Antilles, éosinophilie, lésions cutanées linéaires : quelle parasitose passée par la peau ?",
    ["Anguillulose"],
    ["Larva currens", "Traiter avant toute corticothérapie"],
    "Parasitose",
    "Une forme maligne peut survenir sous corticoïdes.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+Anguillulose", "Giardiose", "Oxyurose", "Téniasis")))
C(Carte("v71-172-25", "172-03", "germes", "Le soir, ça gratte", "unique", 4,
    "Enfant grattant l’anus le soir : quel parasite se transmet par ses doigts ?",
    ["L’oxyure"],
    ["Scotch-test au réveil", "Toute la famille traitée"],
    "Parasite",
    "Les œufs survivent sous les ongles et dans les draps.",
    ("ANOFEL · Parasitologie et mycologie médicales, parasitoses digestives", "https://anofel.net"), saisie=unique("+L’oxyure", "L’anguillule", "Le schistosome", "La filaire")))
