"""Item 228 · Ulcère de jambe."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEDEF = ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org")
HAS = ("HAS · Prise en charge de l’ulcère de jambe à prédominance veineuse hors pansement, 2006 ; dispositifs de compression médicale, 2010", "https://www.has-sante.fr")
MPR = ("Collège des enseignants de médecine vasculaire (CEMV) · Ulcère de jambe et index de pression systolique", "https://www.portailvasculaire.fr")

LOT = Lot(items=[228], theme={228: "derm"}, icone={228: "skin"}, etiquette={228: "Ulcère de jambe"})
C = LOT.cartes.append

C(Carte("ulj-def", "228-01", "maladies", "Définition de l’ulcère de jambe", "single", 1,
    "Définition d’un ulcère de jambe ?",
    ["Plaie de jambe sans cicatrisation depuis plus d’un mois"],
    ["Plaie chronique", "Cause vasculaire"],
    "Définition",
    "L’ulcère de jambe est une perte de substance cutanée chronique siégeant sur la jambe, qui ne cicatrise pas depuis plus d’un mois (4 à 6 semaines). Il est d’origine vasculaire dans plus de 90 % des cas : veineux pur (environ 70 %), artériel pur ou mixte (artérioveineux). Il touche surtout le sujet âgé, plus souvent la femme.",
    CEDEF, saisie=unique("+Plaie de jambe non cicatrisée > 1 mois", "Plaie aiguë traumatique de moins de 8 jours", "Plaie de jambe suturée récente", "Brûlure du second degré")))
C(Carte("ulj-diag", "228-02", "signes", "Ulcère veineux, artériel ou mixte", "sort", 1,
    "Range chaque caractéristique : ulcère veineux ou ulcère artériel ?",
    ["Veineux : malléolaire interne, superficiel, peu douloureux ; artériel : creusant, douloureux, pouls abolis"],
    ["IPS", "Mixte"],
    "Diagnostic",
    "Ulcère veineux : région sus-malléolaire interne, superficiel, étendu, bords en pente douce, fond fibrineux ou bourgeonnant, peu douloureux (calmé par la surélévation), signes d’insuffisance veineuse (varices, œdème, dermite ocre, atrophie blanche, hypodermite scléreuse), pouls présents, IPS normal. Ulcère artériel : sus-malléolaire externe, dos du pied, orteils, zones d’appui, creusant, à l’emporte-pièce, fond atone ou nécrotique, tendons parfois exposés, très douloureux (soulagé jambes pendantes), peau dépilée, pouls abolis, IPS < 0,9. Ulcère mixte : ulcère veineux avec AOMI associée (IPS entre 0,7 et 0,9).",
    CEDEF, saisie=tri("Ulcère veineux", "Ulcère artériel", a=["Siège sus-malléolaire interne", "Dermite ocre et varices", "Peu douloureux, calmé en surélévation"], b=["Creusant à l’emporte-pièce", "Douleur soulagée jambes pendantes", "Pouls pédieux abolis"])))
C(Carte("ulj-physio", "228-03", "mecanismes", "Mécanismes des ulcères vasculaires", "match", 3,
    "Associe chaque type d’ulcère à son mécanisme.",
    ["Veineux : hypertension veineuse ambulatoire ; artériel : ischémie ; angiodermite : occlusion artériolaire"],
    ["Microangiopathie", "Pompe musculaire"],
    "Physiopathologie",
    "Ulcère veineux : hypertension veineuse ambulatoire (reflux par incontinence valvulaire superficielle ou profonde, séquelle de thrombose, défaillance de la pompe musculaire du mollet et ankylose de cheville) entraînant une microangiopathie : dilatation capillaire, fuite de fibrinogène, piégeage leucocytaire, inflammation et fibrose. Ulcère artériel : ischémie tissulaire par obstruction des artères de jambe (athérome, AOMI). Angiodermite nécrotique : occlusion des artérioles cutanées par artériolosclérose (HTA, diabète).",
    MPR, saisie=appariement(("Ulcère veineux", "Hypertension veineuse ambulatoire"), ("Ulcère artériel", "Ischémie par artériopathie"), ("Angiodermite nécrotique", "Occlusion des artérioles cutanées"), ("Ankylose de cheville", "Défaillance de la pompe musculaire"))))
C(Carte("ulj-photo-veineux", "228-04", "signes", "Aspect d’un ulcère veineux", "single", 1,
    "Ulcère large et superficiel sus-malléolaire interne, dermite ocre, pouls perçus : diagnostic ?",
    ["Ulcère veineux"],
    ["Atrophie blanche", "Fibrine"],
    "Insuffisance veineuse chronique",
    "L’ulcère veineux typique est une plaie superficielle, de grande taille, à bords irréguliers en pente douce, au fond fibrineux ou bourgeonnant, souvent exsudative, siégeant à la région sus-malléolaire interne, entourée de signes d’insuffisance veineuse chronique : dermite ocre (dépôts d’hémosidérine), atrophie blanche, varices, œdème, hypodermite scléreuse, eczéma. Les pouls sont perçus.",
    CEDEF, saisie=unique("+Ulcère veineux", "Ulcère artériel", "Angiodermite nécrotique", "Mal perforant plantaire")))
C(Carte("ulj-photo-arteriel", "228-05", "signes", "Aspect d’un ulcère artériel", "single", 1,
    "Ulcère creusant du dos du pied, fond noirâtre, très douloureux, pouls abolis : diagnostic ?",
    ["Ulcère artériel"],
    ["Ischémie permanente", "Revascularisation"],
    "Artériopathie",
    "L’ulcère artériel est une plaie profonde, à l’emporte-pièce, aux bords nets, au fond atone, pâle ou nécrotique (plaque noire), pouvant exposer les tendons, siégeant sur le dos du pied, les orteils, la région prétibiale ou sus-malléolaire externe, sur une peau froide, dépilée, atrophique ; la douleur est intense, permanente, soulagée par la position jambes pendantes ; les pouls distaux sont abolis. Il traduit une ischémie permanente chronique et impose un bilan de revascularisation.",
    CEDEF, saisie=unique("+Ulcère artériel", "Ulcère veineux", "Eczéma de contact", "Pyoderma gangrenosum typique")))
C(Carte("ulj-angiodermite-diag", "228-06", "maladies", "Diagnostic de l’angiodermite nécrotique", "multi", 2,
    "Éléments du diagnostic d’angiodermite nécrotique ?",
    ["Femme âgée hypertendue, début brutal, face antéroexterne, très douloureux, bordure purpurique, pouls présents"],
    ["Martorell", "IPS normal"],
    "Angiodermite nécrotique",
    "L’angiodermite nécrotique (ulcère de Martorell) touche typiquement une femme âgée, hypertendue et souvent diabétique : début brutal par une plaque purpurique ou nécrotique de la face antéroexterne de jambe, extension rapide, ulcération à bords irréguliers avec liseré purpurique, douleur intense, disproportionnée. Les pouls sont perçus et l’IPS normal. Traitement : antalgiques, détersion prudente, greffe en pastilles précoce (antalgique et cicatrisante), contrôle de l’HTA.",
    CEDEF, saisie=multiple("+Femme âgée hypertendue", "+Début brutal", "+Douleur intense", "Liseré pigmenté", "Pouls pédieux abolis", "Siège sus-malléolaire interne indolore")))
C(Carte("ulj-angiodermite-physio", "228-07", "mecanismes", "Physiopathologie de l’angiodermite", "single", 3,
    "Mécanisme de l’angiodermite nécrotique ?",
    ["Occlusion des artérioles cutanées par artériolosclérose"],
    ["HTA", "Microcirculation"],
    "Physiopathologie",
    "L’angiodermite nécrotique résulte d’une occlusion des artérioles de la peau et de l’hypoderme par une artériolosclérose (épaississement de la paroi, hyalinose, réduction de la lumière), favorisée par l’hypertension artérielle et le diabète, avec nécrose cutanée en aval ; les gros troncs artériels sont perméables (pouls perçus, IPS normal). Un traumatisme minime est souvent l’élément déclenchant.",
    MPR, saisie=unique("+Artériolosclérose cutanée occlusive", "Reflux veineux superficiel", "Athérome des artères iliaques", "Infection streptococcique")))
C(Carte("ulj-angiodermite-photo", "228-08", "signes", "Aspect d’une angiodermite nécrotique", "single", 2,
    "Plaque nécrotique à bordure purpurique, face antéroexterne de jambe, pouls perçus : diagnostic ?",
    ["Angiodermite nécrotique"],
    ["Douleur disproportionnée", "Greffe en pastilles"],
    "Femme âgée hypertendue",
    "Aspect typique : plaque nécrotique noirâtre ou ulcération superficielle de la face antéroexterne de jambe, à contours géographiques, bordée d’un liseré purpurique inflammatoire en extension, chez une femme âgée hypertendue, avec douleur très intense ; les pouls sont présents et l’échodoppler artériel ne montre pas d’obstacle.",
    CEDEF, saisie=unique("+Angiodermite nécrotique", "Ulcère veineux", "Ecthyma nécrotique", "Carcinome basocellulaire")))
C(Carte("ulj-non-vasc", "228-09", "etiologies", "Causes non vasculaires d’ulcère", "multi", 2,
    "Causes non vasculaires d’ulcère de jambe ?",
    ["Pyoderma gangrenosum, vascularite, cancer cutané, infections, hémopathies, hydroxyurée"],
    ["Biopsie", "Atypique"],
    "Causes non vasculaires",
    "Penser aux causes non vasculaires devant un ulcère atypique (siège, aspect, terrain, absence de cicatrisation) : pyoderma gangrenosum (ulcère à bordure violacée, MICI, hémopathie, aggravation après traumatisme), vascularites (purpura, nodules), carcinome épidermoïde ou basocellulaire, mélanome, lymphome, infections (ecthyma, mycobactéries, leishmaniose, mycoses profondes), hémopathies (drépanocytose, sphérocytose), médicaments (hydroxyurée), calciphylaxie de l’insuffisant rénal, neuropathie (mal perforant), pathomimie. Une biopsie est souvent nécessaire.",
    CEDEF, saisie=multiple("+Pyoderma gangrenosum", "+Carcinome épidermoïde", "+Drépanocytose", "Varices réticulaires", "Varices tronculaires", "Insuffisance veineuse superficielle")))
C(Carte("ulj-compression", "228-10", "prises-en-charge", "Compression selon l’IPS", "match", 2,
    "Associe chaque valeur d’IPS à la compression possible.",
    ["IPS > 0,9 : compression forte ; 0,6-0,9 : compression adaptée réduite ; < 0,6 : contre-indiquée"],
    ["Bandes multitypes", "30-40 mmHg"],
    "Compression",
    "La compression est le traitement de base de l’ulcère veineux : bandes de compression (systèmes multitypes ou multicouches) exerçant 30 à 40 mmHg à la cheville, portées jour et nuit jusqu’à cicatrisation, puis bas de compression au long cours. IPS > 0,9 : compression forte. IPS entre 0,6 et 0,9 (ulcère mixte) : compression adaptée à pression réduite (< 30 mmHg) sous surveillance. IPS < 0,6, pression à la cheville < 60 mmHg, phlegmatia caerulea dolens, microangiopathie diabétique évoluée : compression contre-indiquée.",
    HAS, saisie=appariement(("IPS à 1,0", "Compression forte"), ("IPS à 0,75", "Compression adaptée à pression réduite"), ("IPS à 0,45", "Compression contre-indiquée"))))
C(Carte("ulj-doppler", "228-11", "imagerie", "Imagerie de première intention", "single", 1,
    "Examen d’imagerie de première intention devant un ulcère de jambe ?",
    ["Échodoppler artériel et veineux des membres inférieurs"],
    ["IPS", "Reflux"],
    "Imagerie",
    "L’échodoppler artériel et veineux des membres inférieurs est l’examen de première intention : il recherche un reflux veineux superficiel ou profond, des séquelles de thrombose, et une artériopathie (sténoses, occlusions), complété par la mesure systématique de l’IPS. L’angioscanner ou l’artériographie ne sont réalisés qu’en vue d’une revascularisation.",
    HAS, saisie=unique("+Écho-Doppler artériel et veineux", "Phlébographie", "Angioscanner des membres inférieurs d’emblée", "IRM de jambe")))
C(Carte("ulj-ips", "228-12", "seuils", "Interprétation des pressions distales", "match", 2,
    "Associe chaque résultat de pressions distales à son interprétation.",
    ["IPS < 0,9 : AOMI ; > 1,3 : artères incompressibles, mesurer la pression d’orteil ; TcPO2 < 30 : ischémie"],
    ["Médiacalcose", "Diabète"],
    "Pressions distales",
    "Index de pression systolique cheville-bras : normal entre 0,9 et 1,3 ; < 0,9 : AOMI ; < 0,5 ou pression cheville < 50-70 mmHg : ischémie sévère ; > 1,3 : artères incompressibles (médiacalcose du diabétique ou de l’insuffisant rénal), l’IPS est alors ininterprétable et il faut mesurer la pression systolique d’orteil (ischémie si < 30 mmHg) et la TcPO2 (ischémie si < 30 mmHg).",
    MPR, saisie=appariement(("IPS à 0,7", "Artériopathie oblitérante"), ("IPS à 1,5 chez un diabétique", "Artères incompressibles"), ("Pression d’orteil à 20 mmHg", "Ischémie sévère"), ("IPS à 1,1", "Normal"))))
C(Carte("ulj-cicatrisation", "228-13", "mecanismes", "Trois phases de la cicatrisation", "order", 1,
    "Classe les trois phases de la cicatrisation d’un ulcère.",
    ["Détersion, bourgeonnement, épithélialisation"],
    ["Fibrine", "Tissu de granulation"],
    "Cicatrisation",
    "La cicatrisation d’un ulcère passe par trois phases qui peuvent coexister : détersion (élimination de la nécrose et de la fibrine), bourgeonnement (tissu de granulation rouge, comblant la perte de substance) et épithélialisation (migration des kératinocytes depuis les berges, aspect rosé). Le pansement est choisi selon la phase et l’exsudat.",
    CEDEF, saisie=ordre("Détersion", "Bourgeonnement", "Épithélialisation")))
C(Carte("ulj-soins", "228-14", "prises-en-charge", "Soins locaux d’un ulcère", "truefalse", 2,
    "Soins locaux d’un ulcère de jambe : vrai ou faux ?",
    ["Lavage à l’eau ou au sérum, pas d’antiseptique, détersion mécanique, pansement selon l’exsudat"],
    ["Alginate", "Hydrogel"],
    "Soins locaux",
    "Soins locaux : nettoyage à l’eau et au savon ou au sérum physiologique, sans antiseptique (cytotoxique et allergisant) ; détersion mécanique à la curette ou au bistouri après anesthésie locale (crème lidocaïne-prilocaïne) ; pansements adaptés : alginates ou hydrofibres pour une plaie exsudative ou hémorragique, hydrogels pour humidifier une nécrose sèche, hydrocolloïdes ou interfaces au stade de bourgeonnement ; protection de la peau périlésionnelle ; greffe en pastilles si retard de cicatrisation. Pas d’antibiotique local ni général en l’absence d’infection clinique. Vérifier la vaccination antitétanique.",
    CEDEF, saisie=vrai_faux("V Le nettoyage se fait à l’eau ou au sérum physiologique | Le nettoyage se fait à la Bétadine pure", "F Les antiseptiques sont indispensables à chaque soin | Les antiseptiques ne sont pas indispensables à chaque soin", "V Un alginate convient à une plaie très exsudative | Un alginate convient à une plaie sèche", "F Un prélèvement bactériologique positif impose des antibiotiques | Un prélèvement bactériologique positif n’impose pas d’antibiotique")))
C(Carte("ulj-complications", "228-15", "complications", "Complications des ulcères", "match", 2,
    "Associe chaque complication de l’ulcère à son signe d’alerte.",
    ["Eczéma de contact : prurit et vésicules ; infection : dermohypodermite ; cancer : bourgeon exubérant"],
    ["Biopsie", "Tests épicutanés"],
    "Complications",
    "Complications : eczéma de contact très fréquent (topiques, pansements, antiseptiques, conservateurs, baume du Pérou, lanoline ; prurit et vésicules autour de l’ulcère ; tests épicutanés) ; infection (érysipèle et dermohypodermite, ostéite ; la colonisation bactérienne est constante et ne justifie pas d’antibiotique) ; transformation maligne en carcinome épidermoïde (ulcère ancien qui bourgeonne de façon exubérante, saigne, ne cicatrise pas : biopsie) ; hémorragie sur varice, ankylose de cheville, tétanos.",
    CEDEF, saisie=appariement(("Eczéma de contact", "Prurit et vésicules périlésionnelles"), ("Dermohypodermite", "Placard inflammatoire fébrile"), ("Carcinome épidermoïde", "Bourgeonnement exubérant ancien"), ("Colonisation bactérienne", "Aucune antibiothérapie"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "ulj-def": "edn-228-01-qc",
    "ulj-diag": "edn-228-02-qc",
    "ulj-physio": "edn-228-03-qc",
    "ulj-angiodermite-diag": "edn-228-06-qc",
    "ulj-angiodermite-physio": "edn-228-07-qc",
    "ulj-non-vasc": "edn-228-09-qc",
    "ulj-compression": "edn-228-10-qc",
    "ulj-doppler": "edn-228-11-qc",
    "ulj-ips": "edn-228-12-qc",
    "ulj-cicatrisation": "edn-228-13-qc",
    "ulj-soins": "edn-228-14-qc",
    "ulj-complications": "edn-228-15-qc"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("ulj-v-ips", "228-10", "prises-en-charge", "Compression et IPS", "single", 6,
    "Ulcère de jambe, IPS à 0,5. Compression ?",
    ["Contre-indiquée"],
    ["Artériopathie", "Ischémie", "Seuil 0,6"],
    "IPS bas",
    "Compression : traitement de base de l’ulcère veineux (forte, 30-40 mmHg, si IPS entre 0,9 et 1,3), adaptée et réduite si IPS entre 0,6 et 0,9 (ulcère mixte), contre-indiquée si IPS < 0,6 (artériopathie sévère) ; IPS > 1,3 : artères incompressibles, mesurer l’index d’orteil.",
    HAS, saisie=unique("+Contre-indiquée", "Forte, 30-40 mmHg", "Moyenne", "Légère et adaptée")))
C(Carte("ulj-v-soins", "228-14", "prises-en-charge", "Soins locaux d’un ulcère", "truefalse", 6,
    "Soins locaux d’un ulcère, lavage et détersion : vrai ou faux ?",
    ["Eau, détersion, pansement adapté"],
    ["Sérum", "Fibrine", "Exsudat"],
    "Milieu humide",
    "Soins locaux : lavage à l’eau ou au sérum physiologique, pas d’antiseptique en routine, détersion mécanique de la fibrine et de la nécrose, pansement adapté au stade et à l’exsudat (alginates, hydrofibres si exsudatif, hydrocolloïdes au bourgeonnement), protection de la peau péri-ulcéreuse.",
    HAS, saisie=vrai_faux("V Le lavage se fait à l’eau ou au sérum physiologique | Le lavage se fait à l’antiseptique",
                          "V La détersion mécanique retire la fibrine | La détersion mécanique retire le bourgeon",
                          "F Les antiseptiques accélèrent la cicatrisation | Les antiseptiques n’accélèrent pas la cicatrisation")))
C(Carte("ulj-v-art", "228-02", "maladies", "Ulcère artériel", "single", 6,
    "Ulcère creusant, très douloureux, pied froid, pouls absents ?",
    ["Ulcère artériel"],
    ["Ischémie", "Décubitus", "IPS bas"],
    "Douleur et creusement",
    "Ulcère veineux : malléolaire interne, superficiel, peu douloureux, dermite ocre, varices. Ulcère artériel : suspendu ou distal, creusant, à bords nets, très douloureux (surtout en décubitus), pied froid, pouls absents, IPS bas. Ulcère mixte : composante des deux.",
    MPR, saisie=unique("+Ulcère artériel", "Ulcère veineux", "Angiodermite nécrotique", "Pyoderma gangrenosum")))
C(Carte("ulj-v-cic", "228-13", "mecanismes", "Phases de cicatrisation", "single", 6,
    "Ulcère couvert d’un tissu rouge, granuleux, qui saigne au contact. Phase ?",
    ["Bourgeonnement"],
    ["Granulation", "Néovaisseaux", "Comblement"],
    "Deuxième phase",
    "Trois phases de cicatrisation : détersion (élimination de la fibrine et de la nécrose), bourgeonnement (tissu de granulation rouge, comblement), épithélialisation (recouvrement à partir des berges, liseré rosé).",
    CEDEF, saisie=unique("+Bourgeonnement", "Détersion", "Épithélialisation", "Nécrose")))
C(Carte("ulj-w-comp", "228-10", "prises-en-charge", "Compression", "single", 6,
    "Ulcère veineux, IPS normal : compression recommandée ?",
    ["Bandes multitype, haute pression"],
    ["Forte", "Jour et nuit", "Retour veineux"],
    "Traitement de fond",
    "Ulcère veineux : compression forte (≥ 30-40 mmHg), par bandes multitypes ou multicouches, jusqu’à cicatrisation, puis bas de compression. Si IPS 0,7-0,9 : compression allégée ; IPS < 0,6 : compression contre-indiquée.",
    HAS, saisie=unique("+Bandes multitype, haute pression", "Pas de compression", "Bas de contention légère", "Compression nocturne par bas de contention légère")))
C(Carte("ulj-w-soins", "228-14", "prises-en-charge", "Soins locaux", "single", 6,
    "Ulcère fibrineux : geste de soin local ?",
    ["Détersion mécanique"],
    ["Curette", "Fibrine", "Bourgeonnement"],
    "Phase de nettoyage",
    "Soins locaux : nettoyage à l’eau ou au sérum physiologique, détersion mécanique de la fibrine et de la nécrose, pansement adapté à l’exsudat (alginates ou hydrofibres si exsudatif, hydrocolloïdes ou interfaces sinon), éviter les antiseptiques au long cours.",
    HAS, saisie=unique("+Détersion mécanique", "Antiseptique au long cours", "Antibiotique local", "Pansement sec laissé en place une semaine")))
C(Carte("ulj-w-doppler", "228-11", "imagerie", "Imagerie", "single", 6,
    "Ulcère de jambe : intérêt de l’échodoppler veineux ?",
    ["Rechercher reflux ou obstruction"],
    ["Insuffisance veineuse", "Séquelle de thrombose", "Chirurgie"],
    "Cause veineuse",
    "Devant tout ulcère : mesure de l’IPS et échodoppler veineux (reflux superficiel ou profond, séquelles de thrombose) ± artériel (sténose, occlusion) en première intention.",
    HAS, saisie=unique("+Rechercher reflux ou obstruction", "Mesurer la profondeur de l’ulcère", "Rechercher une ostéite", "Mesurer la pression transcutanée en oxygène")))
C(Carte("ulj-w-def", "228-01", "maladies", "Définition", "single", 6,
    "Ulcère de jambe : durée sans cicatrisation qui le définit ?",
    ["> 1 mois"],
    ["Chronicité", "Plaie", "Délai"],
    "Durée",
    "Ulcère de jambe : plaie de la jambe ou du pied ne cicatrisant pas depuis plus d’un mois. Causes : veineuse (≈ 70 %), artérielle, mixte, angiodermite nécrotique, causes rares (vascularites, pyoderma, cancers).",
    CEDEF, saisie=unique("+> 1 mois", "> 1 semaine", "> 1 an", "Dès le premier jour après la plaie")))
C(Carte("ulj-w-veineux", "228-04", "signes", "Ulcère veineux", "single", 6,
    "Photographie : ulcère veineux typique. Localisation ?",
    ["Sus-malléolaire interne"],
    ["Cheville", "Médial", "Dermite ocre"],
    "Topographie",
    "Ulcère veineux : large, superficiel, peu douloureux, sus-malléolaire interne, fond propre ou fibrineux, entouré de dermite ocre, d’atrophie blanche, de varices ; pouls perçus.",
    CEDEF, saisie=unique("+Sus-malléolaire interne", "Dos du pied", "Talon", "Pulpe des orteils et espaces interdigitaux")))
C(Carte("ulj-w-arteriel", "228-05", "signes", "Ulcère artériel", "single", 6,
    "Photographie : ulcère artériel typique. Aspect ?",
    ["Creusant, à bords nets"],
    ["Profond", "Pied froid", "Pouls absents"],
    "Morphologie",
    "Ulcère artériel : creusant, à l’emporte-pièce, bords nets, fond atone ou nécrotique, très douloureux (surtout en décubitus), sur le pied ou la face antérieure de jambe ; peau froide, dépilée, pouls abolis.",
    MPR, saisie=unique("+Creusant, à bords nets", "Large et superficiel", "Indolore et bourgeonnant", "Entouré de dermite ocre et de varices")))
C(Carte("ulj-w-malin", "228-15", "complications", "Complications", "single", 6,
    "Ulcère ancien qui bourgeonne exagérément : complication à éliminer ?",
    ["Transformation maligne"],
    ["Biopsie", "Épidermoïde", "Chronique"],
    "Dégénérescence",
    "Complications : eczéma de contact (topiques), infection (érysipèle, cellulite ; la colonisation bactérienne est habituelle et ne se traite pas), transformation maligne (carcinome épidermoïde : biopsie si bourgeonnement anormal ou non-cicatrisation).",
    CEDEF, saisie=unique("+Transformation maligne", "Colonisation bactérienne", "Eczéma de contact", "Dermite ocre d’origine veineuse")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("ulj-j-dg1", "228-02", "signes", "Ulcère veineux : aspect", "single", 4,
    "Ulcère de jambe veineux : localisation typique ?",
    ["Malléolaire interne"],
    ["Cheville", "Zone", "Insuffisance veineuse"],
    "Topographie",
    "Ulcère veineux : malléolaire interne, superficiel, peu douloureux, bords en pente douce, fond fibrineux, dermite ocre et eczéma autour ; ulcère artériel : creusant, très douloureux, suspendu ou distal, pied froid, pouls absents ; mixte : veineux avec IPS entre 0,7 et 0,9.",
    CEDEF, saisie=unique("+Malléolaire interne", "Face dorsale des orteils", "Talon", "Pulpe des doigts")))
C(Carte("ulj-j-dg2", "228-02", "seuils", "Ulcère mixte : IPS", "single", 6,
    "Ulcère veineux avec IPS à 0,8 : qualification ?",
    ["Ulcère mixte"],
    ["Index", "Composante", "Artériopathie"],
    "Classification",
    "Un ulcère à prédominance veineuse avec IPS entre 0,7 et 0,9 est dit mixte ; la compression doit alors être adaptée (allégée).",
    HAS, saisie=unique("+Ulcère mixte", "Ulcère veineux pur", "Ulcère artériel pur", "Angiodermite nécrotique")))
C(Carte("ulj-j-cic1", "228-13", "signes", "Détersion", "single", 4,
    "Ulcère recouvert de fibrine jaunâtre et de nécrose : phase ?",
    ["Détersion"],
    ["Fibrine", "Nettoyage", "Débris"],
    "Phase",
    "La cicatrisation d’un ulcère passe par trois phases qui peuvent coexister : détersion (fibrine, nécrose), bourgeonnement (tissu rouge, granuleux), épithélialisation (migration des kératinocytes depuis les berges).",
    CEDEF, saisie=unique("+Détersion", "Bourgeonnement", "Épithélialisation", "Maturation")))
C(Carte("ulj-j-cic2", "228-13", "signes", "Épithélialisation", "single", 4,
    "Liseré rosé progressant depuis les berges de l’ulcère : phase ?",
    ["Épithélialisation"],
    ["Kératinocytes", "Berges", "Fermeture"],
    "Phase",
    "L’épithélialisation correspond à la migration des kératinocytes depuis les berges, visible sous forme d’un liseré rosé.",
    CEDEF, saisie=unique("+Épithélialisation", "Détersion", "Bourgeonnement", "Inflammation péri-ulcéreuse")))
C(Carte("ulj-j-img1", "228-11", "biologie", "IPS systématique", "single", 4,
    "Ulcère de jambe : mesure systématique complétant l’échodoppler ?",
    ["Index de pression systolique"],
    ["Cheville", "Bras", "Artériopathie"],
    "Mesure",
    "Devant tout ulcère de jambe, échodoppler artériel et veineux des membres inférieurs complété par la mesure systématique de l’IPS ; l’angioscanner ou l’artériographie ne sont réalisés qu’en vue d’une revascularisation.",
    HAS, saisie=unique("+Index de pression systolique", "Pléthysmographie veineuse", "Capillaroscopie", "Biopsie cutanée des berges en périphérie")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("ulj-f-art1", "228-05", "signes", "Ulcère artériel : douleur", "single", 5,
    "Ulcère artériel : position soulageant la douleur ?",
    ["Jambes pendantes"],
    ["Décubitus", "Gravité"],
    "Douleur",
    "Ulcère artériel : creusant, à bords nets, fond atone ou nécrotique pouvant exposer les tendons, très douloureux, soulagé par la position jambes pendantes ; il traduit une ischémie permanente chronique (pouls abolis, IPS bas).",
    CEDEF, saisie=unique("+Jambes pendantes", "Jambes surélevées au-dessus du cœur", "Décubitus strict", "Marche prolongée")))
C(Carte("ulj-f-comp1", "228-10", "seuils", "Compression : pression", "single", 6,
    "Ulcère veineux : pression de compression recommandée à la cheville ?",
    ["30 à 40 mmHg"],
    ["Bandage", "Cheville"],
    "Modalités",
    "La compression est le traitement de base de l’ulcère veineux : bandes multitype exerçant 30 à 40 mmHg à la cheville jusqu’à cicatrisation, puis bas de compression au long cours ; adapter si IPS 0,6-0,9, contre-indiquée si IPS < 0,6.",
    HAS, saisie=unique("+30 à 40 mmHg", "5 à 10 mmHg", "60 à 80 mmHg", "Moins de 15 mmHg")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("ulj-e-bord1", "228-04", "signes", "Ulcère veineux : bords", "single", 4,
    "Ulcère veineux typique : aspect des bords ?",
    ["En pente douce"],
    ["Irrégulier", "Superficiel", "Malléole"],
    "Bords",
    "Ulcère veineux : large, superficiel, sus-malléolaire interne, peu douloureux, à bords irréguliers en pente douce, entouré de dermite ocre et de signes d’insuffisance veineuse chronique ; ulcère artériel : creusant, à l’emporte-pièce, douloureux.",
    CEDEF, saisie=unique("+En pente douce", "À l’emporte-pièce", "Surélevés indurés", "Décollés violacés")))
C(Carte("ulj-e-art1", "228-04", "signes", "Ulcère artériel", "single", 4,
    "Ulcère creusant, à l’emporte-pièce, très douloureux, pouls abolis : origine ?",
    ["Artérielle"],
    ["IPS", "Ischémie", "Nécrose"],
    "Origine",
    "Ulcère artériel : creusant, à l’emporte-pièce, douloureux, en zone d’appui ou distale, pouls abolis, IPS bas ; ulcère veineux : superficiel, en pente douce, dermite ocre.",
    CEDEF, saisie=unique("+Artérielle", "Veineuse", "Neuropathique", "Angiodermite")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("ulj-d-comp1", "228-15", "complications", "Eczéma de contact", "single", 4,
    "Ulcère de jambe et eczéma périulcéreux : examen ?",
    ["Tests épicutanés"],
    ["Allergène", "Topiques"],
    "Allergie",
    "Complications des ulcères : eczéma de contact (topiques, baume du Pérou, lanoline, antiseptiques : tests épicutanés), infection (érysipèle, ostéite), hémorragie sur varice, ankylose de cheville, transformation maligne (carcinome épidermoïde : biopsie si bourgeonnement anormal ou ulcère ne cicatrisant pas).",
    CEDEF, saisie=unique("+Tests épicutanés", "Prick-tests alimentaires", "Dosage des IgE totales", "Biopsie cutanée profonde")))
C(Carte("ulj-d-comp2", "228-15", "complications", "Dégénérescence", "single", 5,
    "Ulcère ancien qui bourgeonne anormalement : geste ?",
    ["Biopsie"],
    ["Carcinome", "Épidermoïde"],
    "Malignité",
    "Un bourgeonnement anormal ou une absence de cicatrisation impose des biopsies multiples (carcinome épidermoïde).",
    CEDEF, saisie=unique("+Biopsie", "Pansement gras", "Compression renforcée", "Antibiotique local")))
C(Carte("ulj-d-def2", "228-01", "etiologies", "Ulcère veineux", "single", 5,
    "Ulcère de jambe : part d’origine veineuse pure ?",
    ["Environ 70 %"],
    ["Insuffisance", "Proportion"],
    "Fréquence",
    "Plus de 90 % des ulcères sont vasculaires, dont environ 70 % veineux purs.",
    CEDEF, saisie=unique("+Environ 70 %", "Environ 5 %", "Environ 99 %", "Environ 30 %")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("ulj-n-loc1", "228-14", "prises-en-charge", "Soins locaux d’un ulcère", "multiple", 5,
    "Ulcère de jambe : soins locaux recommandés ?",
    ["Détersion mécanique", "Hydrogel si nécrose sèche", "Protection péri-ulcéreuse"],
    ["Exsudats", "Bourgeonnement"],
    "Soins",
    "Nettoyage à l’eau et au savon, détersion mécanique (curette, bistouri après anesthésie locale), hydrogels pour humidifier une nécrose sèche, alginates ou hydrofibres si exsudats, protection de la peau péri-ulcéreuse, greffe en pastilles si retard de cicatrisation. Éviter les antiseptiques au long cours ; pas d’antibiotique sans infection clinique.",
    CEDEF, saisie=multiple("+Détersion mécanique", "+Hydrogel si nécrose sèche", "+Protection péri-ulcéreuse", "Antiseptique quotidien prolongé", "Antibiotique local")))
C(Carte("ulj-n-loc2", "228-14", "prises-en-charge", "Ulcère très exsudatif", "single", 5,
    "Ulcère très exsudatif : pansement ?",
    ["Alginate"],
    ["Absorbant", "Exsudat"],
    "Choix",
    "Plaie très exsudative : alginate ou hydrofibre (absorbants) ; nécrose sèche : hydrogel ; bourgeonnement : interface ou hydrocolloïde.",
    CEDEF, saisie=unique("+Alginate", "Hydrogel", "Tulle gras sec", "Film transparent")))
C(Carte("ulj-n-loc3", "228-14", "prises-en-charge", "Ulcère colonisé", "single", 5,
    "Ulcère colonisé sans signe d’infection : antibiotique ?",
    ["Non"],
    ["Colonisation", "Prélèvement"],
    "Décision",
    "Pas d’antibiotique local ni général en l’absence d’infection clinique : tout ulcère est colonisé ; pas de prélèvement systématique.",
    HAS, saisie=unique("+Non", "Oui, local", "Oui, par voie orale", "Non, sauf si l’écouvillon est positif")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("ulj-m-mart1", "228-06", "maladies", "Angiodermite nécrotique", "multiple", 5,
    "Angiodermite nécrotique (ulcère de Martorell) : caractéristiques ?",
    ["Très douloureuse", "Liseré purpurique", "Extension rapide", "Terrain hypertendu"],
    ["Femme âgée", "Face externe"],
    "Diagnostic clinique",
    "Ulcère de Martorell : femme âgée hypertendue et/ou diabétique, face antéro-externe de jambe, ulcération très douloureuse à bords irréguliers avec liseré purpurique, extension rapide ; pouls présents. Traitement : détersion prudente, antalgiques, greffe en pastilles précoce.",
    CEDEF, saisie=multiple("+Très douloureuse", "+Liseré purpurique", "+Extension rapide", "+Terrain hypertendu", "Pouls abolis", "Indolore")))
C(Carte("ulj-m-mart2", "228-06", "prises-en-charge", "Martorell : traitement", "single", 5,
    "Angiodermite nécrotique : geste qui soulage la douleur ?",
    ["Greffe en pastilles"],
    ["Précoce", "Antalgie"],
    "Traitement local",
    "La greffe en pastilles précoce soulage la douleur et accélère la cicatrisation ; détersion prudente (risque d’extension) ; équilibre tensionnel.",
    CEDEF, saisie=unique("+Greffe en pastilles", "Détersion mécanique appuyée", "Pontage artériel", "Compression forte")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("ulj-r-nv1", "228-09", "etiologies", "Ulcères de jambe non vasculaires", "match", 5,
    "Associer aspect d’ulcère et cause non vasculaire",
    ["Associer"],
    ["Biopsie", "Cicatrisation"],
    "Causes",
    "Pyoderma gangrenosum : ulcère à bordure violacée, aggravation après traumatisme (pathergie), MICI ; carcinome sur ulcère ancien : absence de cicatrisation, bourgeonnement ; calciphylaxie de l’insuffisant rénal ; infections (mycoses profondes, mycobactéries) ; une biopsie est souvent nécessaire.",
    CEDEF, saisie=appariement(("Bordure violacée et pathergie", "Pyoderma gangrenosum"), ("Ulcère ancien bourgeonnant", "Carcinome"), ("Dialysé, nécrose douloureuse", "Calciphylaxie"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("ulj-i-ang1", "228-08", "signes", "Angiodermite nécrotique : aspect", "multiple", 4,
    "Angiodermite nécrotique : caractéristiques ?",
    ["Face antéroexterne de jambe", "Liseré purpurique en extension", "Douleur très intense", "Femme âgée hypertendue"],
    ["Doppler normal", "Ulcère"],
    "Martorell",
    "Angiodermite nécrotique (ulcère de Martorell) : ulcération superficielle de la face antéroexterne de jambe, bordée d’un liseré purpurique inflammatoire en extension, avec douleur très intense, chez une femme âgée hypertendue (± diabétique) ; l’échodoppler artériel ne montre pas d’obstacle.",
    CEDEF, saisie=multiple("+Face antéroexterne de jambe", "+Liseré purpurique en extension", "+Douleur très intense", "+Femme âgée hypertendue", "Zone malléolaire interne", "Indolence")))
C(Carte("ulj-i-ang2", "228-08", "imagerie", "Angiodermite : doppler", "unique", 4,
    "Ulcère de Martorell : écho-doppler artériel ?",
    ["Pas d’obstacle"],
    ["Artériolaire", "Gros troncs"],
    "Doppler",
    "Dans l’angiodermite nécrotique, l’atteinte est artériolaire : les gros troncs artériels sont perméables et l’écho-doppler ne montre pas d’obstacle.",
    CEDEF, saisie=unique("+Pas d’obstacle", "Occlusion fémorale", "Thrombose veineuse profonde", "Sténose iliaque serrée")))
C(Carte("ulj-i-phy1", "228-07", "mecanismes", "Angiodermite : mécanisme", "multiple", 5,
    "Angiodermite nécrotique : physiopathologie ?",
    ["Artériolosclérose", "Réduction de la lumière artériolaire", "Gros troncs perméables", "Traumatisme minime déclenchant"],
    ["Hypertension", "Nécrose"],
    "Microcirculation",
    "Artériolosclérose favorisée par l’hypertension artérielle (et le diabète) : épaississement de la paroi des artérioles, réduction de la lumière, avec nécrose cutanée en aval ; les gros troncs artériels sont perméables. Un traumatisme minime est souvent l’élément déclenchant.",
    CEDEF, saisie=multiple("+Artériolosclérose", "+Réduction de la lumière artériolaire", "+Gros troncs perméables", "+Traumatisme minime déclenchant", "Reflux veineux superficiel", "Vascularite à ANCA")))
C(Carte("ulj-i-phy2", "228-07", "mecanismes", "Angiodermite : facteur favorisant", "unique", 4,
    "Angiodermite nécrotique : principal facteur favorisant ?",
    ["Hypertension artérielle"],
    ["Artérioles", "Paroi"],
    "Terrain",
    "L’angiodermite nécrotique est favorisée par l’hypertension artérielle (et le diabète), responsable d’une artériolosclérose.",
    CEDEF, saisie=unique("+Hypertension artérielle", "Insuffisance veineuse superficielle", "Thrombophilie", "Hypothyroïdie")))
C(Carte("ulj-i-ips1", "228-12", "seuils", "Pressions distales", "match", 5,
    "Mesure distale et interprétation : appariez.",
    ["Appariement"],
    ["Ulcère", "Médiacalcose"],
    "Pressions",
    "IPS (index de pression systolique cheville-bras) < 0,9 : AOMI. IPS > 1,3-1,4 chez le diabétique ou l’insuffisant rénal : artères incompressibles, l’IPS est alors ininterprétable, mesurer la pression d’orteil. Pression cheville < 50-70 mmHg ou orteil < 30-50 mmHg : ischémie chronique menaçante.",
    HAS, saisie=appariement(("IPS inférieur à 0,9", "AOMI"), ("IPS supérieur à 1,3", "Artères incompressibles"), ("Pression cheville sous 50 mmHg", "Ischémie menaçante"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("ulj-a-mec1", "228-03", "mecanismes", "Mécanismes des ulcères de jambe", "match", 3,
    "Ulcère et mécanisme : appariez.",
    ["Appariement"],
    ["Jambe", "Microcirculation"],
    "Mécanismes",
    "Ulcère veineux : hyperpression veineuse par reflux (incontinence valvulaire superficielle ou profonde, séquelle de thrombose), entraînant une microangiopathie (dilatation capillaire, fuite de fibrinogène, manchons péricapillaires). Ulcère artériel : ischémie tissulaire par obstruction des artères de jambe. Ulcère mixte : association des deux.",
    CEDEF, saisie=appariement(("Ulcère veineux", "Hyperpression veineuse"), ("Ulcère artériel", "Ischémie tissulaire"), ("Ulcère mixte", "Association des deux"))))
C(Carte("ulj-a-mec2", "228-03", "mecanismes", "Microangiopathie veineuse", "multiple", 3,
    "Ulcère veineux : mécanismes microcirculatoires ?",
    ["Dilatation capillaire", "Fuite de fibrinogène", "Hyperpression veineuse"],
    ["Reflux", "Tissu"],
    "Mécanisme",
    "L’hyperpression veineuse (reflux, séquelle de thrombose) entraîne une microangiopathie : dilatation capillaire, fuite de fibrinogène et manchons péricapillaires, activation leucocytaire, hypoxie tissulaire.",
    CEDEF, saisie=multiple("+Dilatation capillaire", "+Fuite de fibrinogène", "+Hyperpression veineuse", "Vasoconstriction artérielle", "Hyperviscosité")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("ulj-p-ima2", "228-11", "imagerie", "Angioscanner des membres", "unique", 4,
    "Ulcère artériel : quand demander un angioscanner ?",
    ["En vue d’une revascularisation"],
    ["Jambe", "Artères"],
    "Indications",
    "L’angioscanner et l’artériographie ne sont réalisés qu’en vue d’une revascularisation ; l’écho-Doppler reste l’examen de première intention.",
    HAS, saisie=unique("+En vue d’une revascularisation", "En première intention", "Pour mesurer l’IPS", "Pour suivre la cicatrisation")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("ulj-n2-cic1", "228-13", "mecanismes", "Phases de cicatrisation", "order", 2,
    "Cicatrisation d’un ulcère : remettez les phases dans l’ordre.",
    ["Ordre"],
    ["Plaie", "Phases"],
    "Cicatrisation",
    "Trois phases qui peuvent coexister : détersion (élimination de la fibrine et de la nécrose), bourgeonnement (tissu de granulation rouge comblant la perte de substance), épidermisation (recouvrement à partir des berges, liseré rosé). Le pansement est choisi selon la phase.",
    CEDEF, saisie=ordre("Détersion", "Bourgeonnement", "Épidermisation")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("ulj-q2-art1", "228-05", "signes", "Ulcère artériel", "multiple", 2,
    "Caractéristiques d’un ulcère artériel de jambe ?",
    ["Creusant, à l’emporte-pièce", "Pouls distaux abolis", "Très douloureux", "Siège antérieur ou distal"],
    ["Jambe", "Ischémie"],
    "Artériel",
    "Ulcère artériel : creusant, à l’emporte-pièce, nécrotique pouvant exposer les tendons, très douloureux, sur la face antérieure de jambe, le dos du pied ou les orteils ; pouls distaux abolis. Il traduit une ischémie permanente chronique et impose un bilan de revascularisation (IPS, écho-doppler).",
    HAS, saisie=multiple("+Creusant, à l’emporte-pièce", "+Pouls distaux abolis", "+Très douloureux", "+Siège antérieur ou distal", "Siège malléolaire interne avec dermite ocre", "Superficiel et peu douloureux")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("ulj-r2-ven1", "228-04", "signes", "Ulcère veineux : aspect", "multiple", 2,
    "Aspect typique d’un ulcère veineux ?",
    ["Siège périmalléolaire interne", "Fond fibrineux", "Dermite ocre autour", "Atrophie blanche"],
    ["Jambe", "Photographie"],
    "Ulcère",
    "Ulcère veineux : périmalléolaire interne, de grande taille, peu douloureux, bords en pente douce, fond fibrineux ou bourgeonnant, entouré de signes d’insuffisance veineuse chronique : dermite ocre (dépôts d’hémosidérine), atrophie blanche, eczéma, hypodermite. L’ulcère artériel est creusant, à l’emporte-pièce, sur les zones d’appui, fond atone, très douloureux.",
    CEDEF, saisie=multiple("+Siège périmalléolaire interne", "+Fond fibrineux", "+Dermite ocre autour", "+Atrophie blanche", "Bords à l’emporte-pièce", "Siège sur les orteils")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("ulj-s2-cmp1", "228-10", "prises-en-charge", "Ulcère veineux : compression", "truefalse", 3,
    "Compression dans l’ulcère veineux : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Jambe", "Bandage"],
    "Contention",
    "La compression est le traitement de base de l’ulcère veineux : bandes multicouches jour et nuit jusqu’à cicatrisation, puis bas de compression au long cours. Mesurer l’IPS avant : compression adaptée si IPS 0,6-0,9 ; contre-indiquée si IPS < 0,6, microangiopathie diabétique évoluée (mesurer l’index d’orteil), phlegmatia caerulea dolens.",
    HAS, saisie=vrai_faux("V IPS avant compression | Compression sans bilan artériel", "V Bas au long cours ensuite | Arrêt dès cicatrisation", "V IPS < 0,6 : contre-indiquée | IPS < 0,6 : compression forte")))
C(Carte("ulj-s2-def1", "228-01", "maladies", "Ulcère de jambe : définition", "truefalse", 2,
    "Ulcère de jambe : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Jambe", "Plaie"],
    "Définition",
    "L’ulcère de jambe est une perte de substance cutanée chronique siégeant sur la jambe, sans tendance à la cicatrisation après 4 à 6 semaines. Il est d’origine vasculaire dans plus de 90 % des cas (veineux pur, mixte, artériel pur, angiodermite nécrotique) et touche surtout le sujet âgé.",
    CEDEF, saisie=vrai_faux("V Chronique au-delà de 4-6 semaines | Chronique au-delà de 4 jours", "V Vasculaire > 90 % | Vasculaire < 10 %", "V Sujet âgé surtout | Enfant surtout")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("ulj-u2-cpl1", "228-15", "complications", "Complications des ulcères de jambe", "multiple", 2,
    "Complications des ulcères de jambe ?",
    ["Eczéma de contact (baume du Pérou)", "Dégénérescence en carcinome épidermoïde", "Hémorragie sur varice", "Ankylose de cheville"],
    ["Jambe", "Cicatrisation"],
    "Complications",
    "Complications des ulcères : eczéma de contact (topiques, baume du Pérou, lanoline), infection (érysipèle), hémorragie sur varice, ankylose de cheville, ostéopériostite, transformation maligne (carcinome épidermoïde) : un ulcère ne cicatrisant pas, une absence de cicatrisation ou un bourgeonnement anormal impose des biopsies multiples.",
    CEDEF, saisie=multiple("+Eczéma de contact (baume du Pérou)", "+Dégénérescence en carcinome épidermoïde", "+Hémorragie sur varice", "+Ankylose de cheville", "Ostéoporose fracturaire", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 30) ---

# --- couverture 2026-12 (vague 32) ---
C(Carte("ulj-z2-pan1", "228-13", "prises-en-charge", "Pansement selon la phase", "match", 2,
    "Associer chaque phase de cicatrisation au pansement adapté.",
    ["Appariement"],
    ["Plaie", "Jambe"],
    "Pansements",
    "La cicatrisation passe par trois phases qui peuvent coexister : détersion (élimination de la nécrose et de la fibrine : hydrogels, alginates, détersion mécanique), bourgeonnement (tissu de granulation rouge comblant la perte de substance : hydrocolloïdes, interfaces), épithélialisation (recouvrement à partir des berges, liseré rosé : interfaces, hydrocolloïdes minces). Le pansement est choisi selon la phase.",
    CEDEF, saisie=appariement(("Plaie fibrineuse sèche", "Hydrogel"), ("Plaie très exsudative", "Alginate"), ("Épithélialisation", "Interface"))))
C(Carte("ulj-z2-dop1", "228-11", "imagerie", "Écho-doppler veineux de l’ulcère", "multiple", 2,
    "Ulcère de jambe : anomalies recherchées à l’écho-doppler veineux ?",
    ["Reflux saphène", "Séquelles de thrombose", "Obstruction veineuse"],
    ["Plaie", "Veine"],
    "Doppler",
    "Devant tout ulcère de jambe : écho-doppler artériel et veineux et IPS. Le doppler veineux recherche un reflux superficiel ou profond, une obstruction, des séquelles de thrombose ; l’angioscanner est réservé au bilan pré-revascularisation.",
    HAS, saisie=multiple("+Reflux saphène", "+Séquelles de thrombose", "+Obstruction veineuse", "Sténose carotidienne", "Anévrisme de l’aorte abdominale")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("ulj-a3-ven1", "228-02", "signes", "Ulcère veineux : aspect", "multiple", 2,
    "Ulcère veineux : caractéristiques ?",
    ["Bords en pente douce", "Atrophie blanche", "Fond fibrineux"],
    ["Jambe", "Plaie"],
    "Aspect",
    "Ulcère veineux : malléolaire interne, superficiel, bords en pente douce, fond fibrineux, peu douloureux, dermite ocre, atrophie blanche. Artériel : creusant, douloureux, zones d’appui ou dos du pied. IPS < 0,9 : ulcère mixte, la compression doit alors être adaptée.",
    HAS, saisie=multiple("+Bords en pente douce", "+Atrophie blanche", "+Fond fibrineux", "Pouls pédieux abolis", "Siège sur les orteils")))
C(Carte("ulj-a3-art1", "228-05", "prises-en-charge", "Ulcère artériel : revascularisation", "unique", 2,
    "Ulcère artériel typique : bilan à engager ?",
    ["Bilan de revascularisation"],
    ["Ischémie", "Plaie"],
    "Bilan",
    "Ulcère artériel : creusant, à l’emporte-pièce, siégeant sur le dos du pied ou les zones d’appui, au fond atone ou nécrotique (plaque noire) pouvant exposer les tendons, très douloureux, soulagé jambes pendantes ; il traduit une ischémie permanente chronique et impose un bilan de revascularisation.",
    HAS, saisie=unique("+Bilan de revascularisation", "Compression veineuse forte", "Greffe de peau immédiate", "Sclérothérapie des varices")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("ulj-b3-hemo1", "228-04", "signes", "Ulcère veineux : peau périphérique", "multiple", 2,
    "Ulcère veineux : aspect de la peau périlésionnelle ?",
    ["Dermite ocre", "Atrophie blanche", "Varices"],
    ["Ulcère", "Veine"],
    "Peau",
    "Ulcère veineux : siège périmalléolaire interne, de grande taille, superficiel, bords en pente douce, peu douloureux, entouré de signes d’insuffisance veineuse chronique (dermite ocre par dépôts d’hémosidérine, atrophie blanche, eczéma, varices) ; les pouls sont perçus. Ulcère artériel : petit, creusant, à l’emporte-pièce, en zone d’appui, très douloureux.",
    CEDEF, saisie=multiple("+Dermite ocre", "+Atrophie blanche", "+Varices", "Peau froide et pâle", "Pouls absents")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("ulj-c3-det1", "228-14", "prises-en-charge", "Ulcère : détersion", "multiple", 2,
    "Détersion d’un ulcère de jambe : modalités ?",
    ["Anesthésie locale par crème", "Curette ou bistouri", "Répétée si besoin"],
    ["Plaie", "Fibrine"],
    "Modalités",
    "Soins locaux d’un ulcère : nettoyage à l’eau ou au sérum ; détersion mécanique (curette, bistouri) après anesthésie locale (crème lidocaïne-prilocaïne) ; pansements selon le stade : alginates ou hydrofibres si exsudatif, hydrocolloïdes ou interfaces au stade de bourgeonnement ; éviter les antiseptiques au long cours ; pas d’antibiotique sans infection clinique ; greffe en pastilles si retard de cicatrisation ; compression si origine veineuse.",
    CEDEF, saisie=multiple("+Anesthésie locale par crème", "+Curette ou bistouri", "+Répétée si besoin", "Antiseptique quotidien au long cours", "Détersion sans antalgie")))
C(Carte("ulj-c3-greffe1", "228-14", "prises-en-charge", "Ulcère : retard de cicatrisation", "unique", 3,
    "Ulcère veineux propre ne cicatrisant pas malgré compression : option ?",
    ["Greffe en pastilles"],
    ["Plaie", "Chirurgie"],
    "Option",
    "Ulcère veineux bourgeonnant qui ne cicatrise pas malgré une compression bien conduite : greffe en pastilles ou en filet ; vérifier l’observance de la compression, l’absence d’artériopathie associée (IPS), et faire une biopsie si aspect atypique ou ancien (carcinome).",
    CEDEF, saisie=unique("+Greffe en pastilles", "Antibiothérapie générale prolongée", "Arrêt de la compression", "Corticothérapie locale forte")))
C(Carte("ulj-c3-necr1", "228-01", "etiologies", "Ulcère : angiodermite nécrotique", "unique", 3,
    "Ulcère très douloureux, nécrotique, chez une femme âgée hypertendue : diagnostic ?",
    ["Angiodermite nécrotique"],
    ["Jambe", "Nécrose"],
    "Diagnostic",
    "L’ulcère de jambe est une perte de substance cutanée chronique siégeant sur la jambe, sans cicatrisation depuis plus d’un mois ; causes : veineuse (≈ 70 %), artérielle, mixte, angiodermite nécrotique (femme âgée hypertendue et diabétique, très douloureux, nécrose extensive), pyoderma gangrenosum, vascularite, carcinome.",
    CEDEF, saisie=unique("+Angiodermite nécrotique", "Ulcère veineux pur", "Mal perforant plantaire", "Escarre nécrotique du talon")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("ulj-d3-comp1", "228-15", "complications", "Ulcère de jambe : complications", "match", 2,
    "Complication d’ulcère et signe d’alerte : appariez.",
    ["Appariement"],
    ["Jambe", "Ulcère"],
    "Complications",
    "Complications des ulcères de jambe : eczéma de contact (prurit, vésicules, débordant ; allergènes : baume du Pérou, lanoline, antiseptiques, conservateurs : tests épicutanés), infection (dermohypodermite : fièvre, extension de l’érythème, douleur), transformation maligne (carcinome épidermoïde : bourgeonnement exagéré, saignement, ulcère ancien ne cicatrisant pas : biopsie), hémorragie.",
    CEDEF, saisie=appariement(("Eczéma de contact", "Prurit et vésicules"), ("Dermohypodermite", "Fièvre et érythème extensif"), ("Carcinome épidermoïde", "Bourgeonnement exagéré"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("ulj-e3-mart1", "228-06", "prises-en-charge", "Angiodermite nécrotique : traitement", "multiple", 3,
    "Angiodermite nécrotique : prise en charge ?",
    ["Antalgiques puissants", "Greffe cutanée précoce", "Contrôle tensionnel"],
    ["Jambe", "Ulcère"],
    "Traitement",
    "Angiodermite nécrotique (ulcère de Martorell) : femme âgée hypertendue et diabétique, plaque nécrotique très douloureuse de la face antéro-externe de jambe, pouls perçus ; traitement : antalgiques puissants, détersion, greffe en pastilles précoce (soulage la douleur), contrôle de l’HTA et du diabète, pas de compression forte.",
    CEDEF, saisie=multiple("+Antalgiques puissants", "+Greffe cutanée précoce", "+Contrôle tensionnel", "Pontage artériel", "Compression forte d’emblée")))
C(Carte("ulj-e3-pyo1", "228-09", "maladies", "Pyoderma gangrenosum", "multiple", 3,
    "Pyoderma gangrenosum : caractéristiques ?",
    ["Bordure violacée décollée", "Phénomène de pathergie", "Association aux MICI"],
    ["Peau", "Ulcère"],
    "Caractéristiques",
    "Causes non vasculaires d’ulcère de jambe : pyoderma gangrenosum (ulcération à bordure violacée décollée, pathergie, associé aux MICI et hémopathies, traitement par corticoïdes : pas de débridement chirurgical), vascularites, carcinome épidermoïde sur ulcère chronique, infections (mycobactéries, leishmaniose), causes hématologiques (drépanocytose), hydroxyurée.",
    CEDEF, saisie=multiple("+Bordure violacée décollée", "+Phénomène de pathergie", "+Association aux MICI", "Débridement chirurgical recommandé", "Absence de douleur")))
C(Carte("ulj-e3-mart2", "228-08", "signes", "Ulcère de Martorell : douleur", "unique", 2,
    "Ulcère de jambe hyperalgique, pouls perçus, femme hypertendue : diagnostic ?",
    ["Angiodermite nécrotique"],
    ["Jambe", "Douleur"],
    "Diagnostic",
    "Angiodermite nécrotique : plaque purpurique puis nécrotique à bords irréguliers, extensive, de la face antéro-externe de jambe, hyperalgique, chez une femme âgée hypertendue (± diabétique, sous anticoagulants) ; pouls perçus, écho-doppler sans obstacle artériel.",
    CEDEF, saisie=unique("+Angiodermite nécrotique", "Ulcère veineux", "Ulcère artériel", "Mal perforant plantaire")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("ulj-f3-pans1", "228-13", "prises-en-charge", "Ulcère : pansement selon la phase", "match", 2,
    "Phase de cicatrisation et pansement : appariez.",
    ["Appariement"],
    ["Jambe", "Plaie"],
    "Pansements",
    "Trois phases de cicatrisation d’un ulcère : détersion (fibrine, nécrose : détersion mécanique, hydrogels, alginates si exsudatif), bourgeonnement (tissu rouge granuleux : interfaces, hydrocolloïdes, hydrocellulaires ; hyperbourgeonnement : corticoïde local), épithélialisation (liseré rosé depuis les berges : interfaces, hydrocolloïdes minces) ; compression si origine veineuse.",
    CEDEF, saisie=appariement(("Plaie fibrineuse sèche", "Hydrogel"), ("Plaie très exsudative", "Alginate"), ("Épithélialisation", "Hydrocolloïde mince"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("ulj-g3-art1", "228-05", "prises-en-charge", "Ulcère artériel : contre-indication", "unique", 3,
    "Ulcère artériel avec IPS à 0,45 : traitement contre-indiqué ?",
    ["Compression veineuse forte"],
    ["Artère", "Ulcère"],
    "Contre-indication",
    "Ulcère artériel : contexte d’AOMI sévère (IPS < 0,5 ou pression d’orteil basse) ; bilan artériel (écho-doppler, angioscanner) et revascularisation prioritaire, antalgie, soins locaux ; contre-indication de la compression veineuse forte (risque de nécrose) ; contrôle des facteurs de risque.",
    HAS, saisie=unique("+Compression veineuse forte", "Antalgiques de palier 2", "Statine forte dose", "Antiagrégant plaquettaire au long cours")))
C(Carte("ulj-g3-mix1", "228-02", "maladies", "Ulcère mixte : compression", "truefalse", 3,
    "Ulcère mixte à prédominance veineuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Jambe", "Ulcère"],
    "Mixte",
    "Ulcère mixte : ulcère d’allure veineuse avec AOMI modérée (IPS entre 0,7 et 0,9 environ) ; compression possible mais allégée (< 30 mmHg) et surveillée ; si IPS < 0,5 : compression contre-indiquée, revascularisation à discuter ; pansements adaptés.",
    MPR, saisie=vrai_faux("V Compression allégée possible | Compression forte habituelle", "V Mesure de l’IPS indispensable | Mesure de l’IPS inutile", "F Compression forte si IPS à 0,45 | Compression contre-indiquée si IPS à 0,45")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("ulj-h3-soin1", "228-14", "prises-en-charge", "Ulcère : soins locaux", "multiple", 2,
    "Ulcère de jambe : principes des soins locaux ?",
    ["Crème lidocaïne-prilocaïne avant détersion", "Interfaces au stade de bourgeonnement", "Protection de la peau périlésionnelle"],
    ["Jambe", "Pansement"],
    "Soins",
    "Ulcère de jambe : pas d’antibiotique local ni général en l’absence d’infection clinique ; éviter les antiseptiques au long cours ; détersion au bistouri après crème lidocaïne-prilocaïne ; hydrogels pour humidifier une nécrose sèche ; interfaces au stade de bourgeonnement ; protection de la peau périlésionnelle.",
    CEDEF, saisie=multiple("+Crème lidocaïne-prilocaïne avant détersion", "+Interfaces au stade de bourgeonnement", "+Protection de la peau périlésionnelle", "Antiseptiques quotidiens au long cours", "Pommade antibiotique sur la plaie")))
C(Carte("ulj-h3-soin2", "228-14", "prises-en-charge", "Ulcère : nécrose sèche", "unique", 2,
    "Ulcère avec nécrose sèche : pansement adapté ?",
    ["Hydrogel"],
    ["Jambe", "Pansement"],
    "Nécrose",
    "Nécrose sèche d’un ulcère : hydrogels pour humidifier avant détersion mécanique ; alginates si exsudat abondant ; interfaces au stade de bourgeonnement.",
    CEDEF, saisie=unique("+Hydrogel", "Alginate de calcium très absorbant", "Interface non adhérente au stade de bourgeonnement", "Hydrofibre pour plaie fortement exsudative")))
C(Carte("ulj-h3-ips1", "228-11", "imagerie", "Ulcère de jambe : imagerie", "unique", 2,
    "Ulcère de jambe : examen de première intention ?",
    ["Échodoppler artériel et veineux avec IPS"],
    ["Jambe", "Vaisseaux"],
    "Imagerie",
    "Devant tout ulcère de jambe : échodoppler artériel et veineux des membres inférieurs en première intention, complété par la mesure systématique de l’IPS ; recherche de sténoses ou occlusions artérielles et de reflux veineux.",
    HAS, saisie=unique("+Échodoppler artériel et veineux avec IPS", "Artériographie des membres inférieurs d’emblée", "Phlébographie bilatérale avec injection", "Angio-IRM des membres inférieurs d’emblée")))
C(Carte("ulj-h3-def1", "228-01", "maladies", "Ulcère de jambe : formes", "match", 2,
    "Associer chaque ulcère de jambe à sa présentation",
    ["Appariement"],
    ["Jambe", "Plaie"],
    "Types",
    "Ulcère de jambe : perte de substance cutanée chronique (> 1 mois) ; environ 70 % veineux purs ; artériel pur : creusant, douloureux ; angiodermite nécrotique : femme âgée hypertendue, très douloureux ; pyoderma gangrenosum : nécrose extensive à bordure violacée.",
    CEDEF, saisie=appariement(("Ulcère veineux", "70 % des cas"), ("Angiodermite nécrotique", "Femme âgée hypertendue"), ("Pyoderma gangrenosum", "Bordure violacée extensive"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("ulj-i3-pho1", "228-04", "signes", "Ulcère veineux ou artériel", "match", 2,
    "Associer chaque aspect d’ulcère à son type",
    ["Appariement"],
    ["Jambe", "Plaie"],
    "Aspect",
    "Ulcère veineux typique : plaie superficielle, de grande taille, à bords irréguliers en pente douce, sus-malléolaire, entourée de signes d’insuffisance veineuse chronique, peu douloureux, pouls perçus ; ulcère artériel : creusant, à l’emporte-pièce, en zone d’appui, douloureux, pouls abolis.",
    CEDEF, saisie=appariement(("Bords en pente douce", "Ulcère veineux"), ("À l’emporte-pièce, pouls abolis", "Ulcère artériel"), ("Femme âgée hypertendue, très douloureux", "Angiodermite nécrotique"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("ulj-j3-mart1", "228-06", "maladies", "Angiodermite nécrotique", "truefalse", 2,
    "Angiodermite nécrotique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Jambe", "Hypertension"],
    "Martorell",
    "L’angiodermite nécrotique (ulcère de Martorell) : femme âgée hypertendue et diabétique, plaque nécrotique très douloureuse de la face antéro-externe de jambe, ulcération à bords irréguliers avec liseré purpurique, douleur disproportionnée ; détersion prudente, pas de compression forte ; la greffe accélère la cicatrisation et soulage.",
    CEDEF, saisie=vrai_faux("V Douleur disproportionnée | Indolence habituelle", "V Face antéro-externe de jambe | Face interne de la cheville", "F Compression forte recommandée | Compression forte évitée")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("ulj-k3-mart2", "228-08", "signes", "Angiodermite nécrotique : aspect", "truefalse", 2,
    "Aspect d’une angiodermite nécrotique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Jambe", "Ulcère"],
    "Aspect",
    "Aspect typique de l’ulcère de Martorell : ulcération superficielle nécrotique de la face antéroexterne de jambe, à bords irréguliers et contours géographiques, bordée d’un liseré purpurique inflammatoire en extension, très douloureuse ; les pouls sont présents et les gros troncs artériels sont perméables (atteinte artériolaire).",
    CEDEF, saisie=vrai_faux("V Pouls présents | Pouls abolis", "V Contours géographiques | Contours arrondis réguliers", "F Ulcère profond creusant la face interne | Ulcération superficielle de la face antéroexterne")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("ulj-l3-art1", "228-05", "signes", "Ulcère artériel", "truefalse", 2,
    "Ulcère artériel de jambe : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Jambe", "Artère"],
    "Artériel",
    "L’ulcère artériel est une plaie profonde, à l’emporte-pièce, au fond atone ou nécrotique pouvant exposer les tendons, douloureuse, de siège distal ou suspendu ; il traduit une ischémie permanente chronique dans un contexte d’AOMI sévère (IPS bas, pression d’orteil basse) ; contre-indication de la compression veineuse forte ; revascularisation et contrôle des facteurs de risque.",
    CEDEF, saisie=vrai_faux("V Plaie profonde à l’emporte-pièce | Plaie superficielle, large, exsudative", "V Pression d’orteil basse | Pression d’orteil élevée", "F Compression veineuse forte indiquée | Compression veineuse forte contre-indiquée")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("ulj-m3-cic1", "228-13", "mecanismes", "Cicatrisation d’un ulcère", "order", 2,
    "Cicatrisation d’un ulcère : remettre les phases dans l’ordre",
    ["Ordre"],
    ["Plaie", "Cicatrice"],
    "Phases",
    "La cicatrisation d’un ulcère passe par trois phases qui peuvent coexister : détersion (élimination de la nécrose et de la fibrine), bourgeonnement (tissu de granulation rouge comblant la perte de substance), épithélialisation (migration des kératinocytes depuis les berges, visible sous forme d’un liseré rosé, recouvrement à partir des berges) ; le pansement est choisi selon la phase (hydrocolloïdes minces pour l’épithélialisation).",
    HAS, saisie=ordre("Détersion", "Bourgeonnement", "Épithélialisation", "Maturation de la cicatrice")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("ulj-n3-ulc1", "228-02", "signes", "Ulcère de jambe : orientation", "match", 2,
    "Associer chaque aspect d’ulcère de jambe à sa cause",
    ["Appariement"],
    ["Jambe", "Plaie"],
    "Diagnostic",
    "Ulcère veineux : malléolaire interne, superficiel, bords en pente douce, peu douloureux, dermite ocre ; ulcère artériel : creusant, zones d’appui ou péri-malléolaire externe, tendons parfois exposés, très douloureux, soulagé jambes pendantes, peau dépilée, pied froid ; ulcère mixte : ulcère d’allure veineuse avec AOMI modérée (IPS 0,7-0,9) : la compression doit alors être adaptée ; angiodermite nécrotique : HTA, très douloureuse.",
    CEDEF, saisie=appariement(("Bords en pente douce, dermite ocre", "Ulcère veineux"), ("Creusant, soulagé jambes pendantes", "Ulcère artériel"), ("Allure veineuse, IPS à 0,8", "Ulcère mixte"), ("Nécrose douloureuse chez une hypertendue", "Angiodermite nécrotique"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("ulj-o3-art1", "228-05", "signes", "Ulcère artériel : photographie", "multiple", 2,
    "Ulcère artériel typique : aspect clinique ?",
    ["Ulcère creusant à l’emporte-pièce", "Plaque de nécrose noire", "Pouls distaux abolis", "Peau dépilée"],
    ["Plaie", "Ischémie"],
    "Photographie",
    "L’ulcère artériel traduit une ischémie permanente chronique dans un contexte d’AOMI sévère : ulcère creusant à l’emporte-pièce, au fond atone, nécrotique (plaque noire) pouvant exposer les tendons, sur les zones d’appui ou en péri-malléolaire externe ; douleur intense soulagée par la position jambes pendantes ; peau dépilée, froide, pâle ; les pouls distaux sont abolis ; revascularisation et contrôle des facteurs de risque.",
    CEDEF, saisie=multiple("+Ulcère creusant à l’emporte-pièce", "+Plaque de nécrose noire", "+Pouls distaux abolis", "+Peau dépilée", "Dermite ocre périphérique", "Ulcère superficiel indolore malléolaire interne")))
C(Carte("ulj-o3-cic1", "228-13", "maladies", "Cicatrisation d’un ulcère : phases", "order", 2,
    "Ulcère de jambe : ordre des étapes de cicatrisation de la plaie",
    ["Ordre"],
    ["Plaie", "Cicatrisation"],
    "Phases",
    "La cicatrisation d’un ulcère passe par trois phases qui peuvent coexister : détersion (élimination de la fibrine et de la nécrose), bourgeonnement (tissu de granulation rouge comblant la perte de substance), épithélialisation (migration des kératinocytes depuis les berges, visible sous forme d’un liseré rosé) ; le pansement est choisi selon la phase ; compression si origine veineuse.",
    CEDEF, saisie=ordre("Détersion", "Bourgeonnement", "Épithélialisation")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("ulj-q3-bou1", "228-13", "maladies", "Ulcère : phase de bourgeonnement", "unique", 2,
    "Ulcère de jambe : tissu rouge vif comblant la perte de substance, phase ?",
    ["Bourgeonnement"],
    ["Plaie", "Jambe"],
    "Phase",
    "Trois phases de cicatrisation d’un ulcère : détersion (fibrine jaunâtre, nécrose noire), bourgeonnement (tissu de granulation rouge comblant la perte de substance), épidermisation (liseré rosé depuis les berges, recouvrement à partir des berges) ; le pansement est choisi selon la phase.",
    CEDEF, saisie=unique("+Bourgeonnement", "Détersion", "Épidermisation", "Inflammation")))
C(Carte("ulj-q3-art1", "228-05", "maladies", "Ulcère artériel : caractéristiques", "truefalse", 2,
    "Ulcère artériel : terrain, aspect et profondeur, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Jambe", "Artère"],
    "Caractéristiques",
    "L’ulcère artériel traduit une ischémie permanente chronique dans un contexte d’AOMI sévère : ulcère très douloureux, creusant, à bords nets, d’aspect atone ou nécrotique pouvant exposer les tendons, souvent distal (orteils, malléoles, zones d’appui) ; pouls abolis, IPS bas ; douleur soulagée jambes pendantes ; contention forte contre-indiquée si IPS < 0,6.",
    HAS, saisie=vrai_faux("V Ischémie permanente chronique | Insuffisance veineuse superficielle", "V Creusant, pouvant exposer les tendons | Superficiel et bourgeonnant", "V Contexte d’AOMI sévère | Pouls pédieux bien perçus")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("ulj-r3-epi1", "228-13", "signes", "Épidermisation : aspect", "unique", 2,
    "Ulcère en phase d’épidermisation : aspect ?",
    ["Liseré rosé depuis les berges"],
    ["Plaie", "Cicatrisation"],
    "Épidermisation",
    "Trois phases de cicatrisation d’un ulcère : détersion (tissu nécrotique noir ou fibrineux jaune), bourgeonnement (tissu de granulation rouge comblant la perte de substance), épidermisation (liseré rosé depuis les berges, recouvrement à partir des berges) ; le pansement est choisi selon la phase.",
    CEDEF, saisie=unique("+Liseré rosé depuis les berges", "Tissu rouge bourgeonnant comblant la perte", "Plaque noire de nécrose", "Tissu jaune fibrineux")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-228-01", "228-10", "medicaments", "Ulcère de jambe", "unique", 5,
    "Compression d’un ulcère veineux : quand poser les bandes ?",
    ["Le matin avant le lever"],
    ["Jambe sans œdème", "Des orteils au genou"],
    "Traitement",
    "Poser avant le lever, jambe vidée, des orteils jusqu’au genou, talon compris.",
    ("HAS · Prise en charge de l’ulcère de jambe à prédominance veineuse hors pansement, 2006 ; dispositifs de compression médicale, 2010", "https://www.has-sante.fr"), saisie=unique("+Le matin avant le lever", "Le soir au coucher", "Après la douche chaude", "Debout le midi")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-228-02", "228-10", "mecanismes", "Compression veineuse", "unique", 5,
    "Compression d’un ulcère veineux : où la pression doit-elle être maximale ?",
    ["Cheville"],
    ["Dégressive", "Loi de Laplace"],
    "Mécanisme",
    "Elle décroît vers le haut pour aider le retour veineux.",
    ("HAS · Prise en charge de l’ulcère de jambe à prédominance veineuse hors pansement, 2006 ; dispositifs de compression médicale, 2010", "https://www.has-sante.fr"), saisie=unique("+Cheville", "Mollet", "Pied seul", "Cuisse")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-228-03", "228-12", "biologie", "Artériopathie", "unique", 6,
    "Index de pression systolique : quelle pression au dénominateur ?",
    ["Humérale"],
    ["Le bras le plus haut", "Doppler de poche"],
    "Biologie",
    "Normal : entre 0,9 et 1,3.",
    ("Collège des enseignants de médecine vasculaire (CEMV) · Ulcère de jambe et index de pression systolique", "https://www.portailvasculaire.fr"), saisie=unique("+Humérale", "Tibiale", "Digitale", "Fémorale")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-228-04", "228-11", "imagerie", "Ulcère de jambe", "unique", 7,
    "Ulcère de jambe : quel IPS contre-indique la compression forte ?",
    ["Moins de 0,6"],
    ["Artériopathie associée", "Pression de cheville basse"],
    "Seuil",
    "Entre 0,6 et 0,9 : compression modérée avec surveillance.",
    ("HAS · Prise en charge de l’ulcère de jambe à prédominance veineuse hors pansement, 2006 ; dispositifs de compression médicale, 2010", "https://www.has-sante.fr"), saisie=unique("+Moins de 0,6", "Plus de 1,3", "Entre 0,9 et 1,1", "Entre 1,1 et 1,3")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-228-05", "228-10", "medicaments", "Ulcère de jambe", "unique", 7,
    "Bande inélastique : quelle pression a-t-elle au repos ?",
    ["Faible"],
    ["Forte à la marche", "Peut rester la nuit"],
    "Traitement",
    "L’élastique serre au repos.",
    ("HAS · Prise en charge de l’ulcère de jambe à prédominance veineuse hors pansement, 2006 ; dispositifs de compression médicale, 2010", "https://www.has-sante.fr"), saisie=unique("+Faible", "Très forte", "Constante", "Nulle toujours")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-228-06", "228-09", "etiologies", "Ulcères de jambe", "unique", 7,
    "Ulcère très douloureux à bordure violacée décollée : quel diagnostic ?",
    ["Pyoderma gangrenosum"],
    ["MICI, hémopathie", "Pas de débridement"],
    "Étiologie",
    "Corticoïdes.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Pyoderma gangrenosum", "Ulcère veineux", "Mal perforant", "Ecthyma")))
C(Carte("v70-228-07", "228-12", "signes", "Pressions distales", "unique", 7,
    "IPS : quelle chute après l’effort confirme une artériopathie ?",
    ["> 20 %"],
    ["IPS de repos normal", "Tapis roulant"],
    "Seuil",
    "Ou −30 mmHg à la cheville.",
    ("Collège des enseignants de médecine vasculaire (CEMV) · Ulcère de jambe et index de pression systolique", "https://www.portailvasculaire.fr"), saisie=unique("+> 20 %", "> 1 %", "> 90 %", "> 5 %")))
C(Carte("v70-228-08", "228-15", "complications", "Ulcère de jambe", "unique", 7,
    "Ulcère chronique : quel vaccin mettre à jour ?",
    ["Tétanos"],
    ["Porte d’entrée persistante", "Interroger le carnet"],
    "Vaccination",
    "Cas français : femmes âgées surtout.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Tétanos", "Fièvre jaune", "Rougeole", "Rotavirus")))
C(Carte("v71-228-01", "228-15", "complications", "Marjolin", "unique", 7,
    "Ulcère de Marjolin : que désigne ce nom ?",
    ["Transformation maligne"],
    ["Carcinome épidermoïde", "Brûlure ou plaie ancienne"],
    "Sens",
    "Une plaie de plus de dix ans qui bourgeonne doit être prélevée.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Transformation maligne", "Surinfection", "Nécrose ischémique", "Cicatrisation dirigée")))
C(Carte("v71-228-02", "228-15", "biologie", "Allergène du pansement", "unique", 5,
    "Quel examen identifie l’allergène d’un eczéma de contact ?",
    ["Tests épicutanés"],
    ["Lecture à 48 et 72 heures", "Batterie standard"],
    "Examen",
    "Baume du Pérou, lanoline et antiseptiques sont souvent en cause.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Tests épicutanés", "Prick-tests", "Dosage des IgE", "Examen mycologique")))
C(Carte("v71-228-03", "228-15", "prises-en-charge", "Plaie qui ne ferme pas", "unique", 4,
    "Quel geste affirme un carcinome sur une plaie chronique ?",
    ["Biopsie"],
    ["Plusieurs sites, bord et centre", "Anesthésie locale"],
    "Geste",
    "Elle se discute dès six mois sans amélioration sous traitement bien conduit.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Biopsie", "Écouvillon", "Écho-Doppler", "Radiographie")))
C(Carte("v71-228-04", "228-15", "germes", "Plaie souillée", "unique", 3,
    "Quelle maladie à toxine un rappel vaccinal prévient-il après une plaie souillée ?",
    ["Tétanos"],
    ["Terre ou rouille", "Trismus"],
    "Maladie",
    "Tout ulcère chronique est une porte d’entrée à couvrir.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Tétanos", "Rage", "Coqueluche", "Hépatite A")))
C(Carte("v71-228-05", "228-11", "scores", "Avant de comprimer", "unique", 3,
    "Plaie chronique de jambe d’allure veineuse : quelle mesure tensionnelle est obligatoire ?",
    ["Index de pression systolique"],
    ["Cheville sur bras", "Normal entre 0,9 et 1,3"],
    "Mesure",
    "Chez le diabétique, on mesure la pression d’orteil.",
    ("HAS · Prise en charge de l’ulcère de jambe à prédominance veineuse hors pansement, 2006 ; dispositifs de compression médicale, 2010", "https://www.has-sante.fr"), saisie=unique("+Index de pression systolique", "Pression veineuse centrale", "Tension aux deux bras", "Automesure tensionnelle de trois jours")))
C(Carte("v71-228-06", "228-11", "imagerie", "Préparer le chirurgien", "unique", 4,
    "Plaie ischémique de jambe : dans quel but demander une cartographie des artères ?",
    ["En vue d’une revascularisation"],
    ["Après l’écho-doppler", "Fonction rénale à vérifier"],
    "But",
    "Sans flux, la plaie ne cicatrise pas.",
    ("HAS · Prise en charge de l’ulcère de jambe à prédominance veineuse hors pansement, 2006 ; dispositifs de compression médicale, 2010", "https://www.has-sante.fr"), saisie=unique("+En vue d’une revascularisation", "En vue d’une contention forte", "En vue d’une greffe de peau immédiate", "En vue d’un arrêt de travail")))
C(Carte("v71-228-07", "228-11", "seuils", "Serrer ou ne pas serrer", "unique", 4,
    "Ulcère mixte : au-dessous de quel IPS renoncer aux bandes à forte pression ?",
    ["Moins de 0,6"],
    ["Risque de nécrose", "Entre les deux : pression réduite"],
    "Valeur",
    "Un avis vasculaire est alors nécessaire.",
    ("HAS · Prise en charge de l’ulcère de jambe à prédominance veineuse hors pansement, 2006 ; dispositifs de compression médicale, 2010", "https://www.has-sante.fr"), saisie=unique("+Moins de 0,6", "Moins de 0,9", "Moins de 1,1", "Moins de 1,3")))
C(Carte("v71-228-08", "228-10", "prises-en-charge", "Serrer fort, en couches", "unique", 2,
    "Plaie de jambe d’origine veineuse, artères saines : quel dispositif compressif ?",
    ["Bandes multitype, haute pression"],
    ["IPS entre 0,9 et 1,3", "Port permanent"],
    "Dispositif",
    "Plusieurs couches de bandes différentes sont superposées.",
    ("HAS · Prise en charge de l’ulcère de jambe à prédominance veineuse hors pansement, 2006 ; dispositifs de compression médicale, 2010", "https://www.has-sante.fr"), saisie=unique("+Bandes multitype, haute pression", "Bas de classe 1, pression légère", "Simple filet", "Plâtre circulaire")))
C(Carte("v71-228-09", "228-10", "seuils", "Une force à la cheville", "unique", 2,
    "Plaie veineuse sans artérite : quelle pression exercer en bas de la jambe ?",
    ["30 à 40 mmHg"],
    ["Dégressive vers le genou", "IPS normal"],
    "Pression",
    "En cas d’artérite modérée, on ne dépasse pas 30.",
    ("HAS · Prise en charge de l’ulcère de jambe à prédominance veineuse hors pansement, 2006 ; dispositifs de compression médicale, 2010", "https://www.has-sante.fr"), saisie=unique("+30 à 40 mmHg", "5 à 10 mmHg", "70 à 80 mmHg", "100 à 120 mmHg")))
C(Carte("v71-228-10", "228-10", "prises-en-charge", "Avant de poser le pied", "unique", 1,
    "Infirmière à domicile, insuffisance veineuse : à quelle heure poser la contention ?",
    ["Le matin avant le lever"],
    ["Jambe non gonflée", "Position couchée"],
    "Moment",
    "La jambe n’a pas encore gonflé.",
    ("HAS · Prise en charge de l’ulcère de jambe à prédominance veineuse hors pansement, 2006 ; dispositifs de compression médicale, 2010", "https://www.has-sante.fr"), saisie=unique("+Le matin avant le lever", "Le soir après le dîner", "Après la marche", "Au milieu de la nuit")))
C(Carte("v71-228-11", "228-10", "mecanismes", "Du bas vers le haut", "unique", 1,
    "Contention dégressive : quel endroit serrer le plus ?",
    ["Cheville"],
    ["Diminue vers le genou", "Retour veineux"],
    "Zone",
    "La force diminue ensuite jusqu’au genou.",
    ("HAS · Prise en charge de l’ulcère de jambe à prédominance veineuse hors pansement, 2006 ; dispositifs de compression médicale, 2010", "https://www.has-sante.fr"), saisie=unique("+Cheville", "Creux poplité", "Milieu de cuisse", "Orteils")))
C(Carte("v71-228-12", "228-10", "mecanismes", "Douce la nuit, forte en marchant", "unique", 3,
    "Bande à allongement court chez un patient assis : quelle force exerce-t-elle ?",
    ["Faible"],
    ["Forte pendant la marche", "Tolérée la nuit"],
    "Pression",
    "Elle travaille quand le mollet se contracte.",
    ("HAS · Prise en charge de l’ulcère de jambe à prédominance veineuse hors pansement, 2006 ; dispositifs de compression médicale, 2010", "https://www.has-sante.fr"), saisie=unique("+Faible", "Maximale", "Constante jour et nuit", "Double de la marche")))
C(Carte("v71-228-13", "228-04", "maladies", "Une plaie peu douloureuse", "unique", 1,
    "Plaie peu profonde de la cheville sur peau brune, jambes gonflées : quel diagnostic ?",
    ["Ulcère veineux"],
    ["Contention indispensable", "IPS normal"],
    "Diagnostic",
    "La contention est la base du traitement.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Ulcère veineux", "Mal perforant", "Escarre", "Carcinome")))
C(Carte("v71-228-14", "228-04", "signes", "Toujours au même endroit", "unique", 1,
    "Plaie d’origine veineuse : où la trouve-t-on le plus souvent ?",
    ["Sus-malléolaire interne"],
    ["Guêtre", "Dermite ocre autour"],
    "Siège",
    "C’est là que la pression veineuse est la plus forte.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Sus-malléolaire interne", "Plante du pied", "Orteils", "Face antérieure du genou")))
C(Carte("v71-228-15", "228-04", "etiologies", "Ne pas serrer cette jambe", "unique", 1,
    "Plaie de jambe pour laquelle la compression forte est dangereuse : quelle origine ?",
    ["Artérielle"],
    ["IPS à 0,4", "Douleur calmée jambe pendante"],
    "Origine",
    "Une compression forte aggraverait l’ischémie.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Artérielle", "Veineuse", "Lymphatique", "Allergique")))
C(Carte("v71-228-16", "228-05", "maladies", "L’index cheville-bras tranche", "unique", 2,
    "Plaie distale hyperalgique avec IPS à 0,4 : quel diagnostic ?",
    ["Ulcère artériel"],
    ["Pied froid, peau dépilée", "Tabac et claudication"],
    "Plaie",
    "La compression y est contre-indiquée.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Ulcère artériel", "Ulcère veineux", "Mal perforant plantaire", "Escarre talonnière")))
C(Carte("v71-228-17", "228-05", "signes", "Emporte-pièce", "unique", 2,
    "Ulcère de l’ischémie, opposé à celui de l’insuffisance veineuse : quelle forme ?",
    ["Creusant, à bords nets"],
    ["Fond parfois nécrotique", "Petite taille, très douloureux"],
    "Forme",
    "Il peut mettre à nu un tendon.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Creusant, à bords nets", "Superficiel, à bords irréguliers", "Étendu, très suintant", "Bourgeonnant, à bords surélevés")))
C(Carte("v71-228-18", "228-05", "prises-en-charge", "Pourquoi l’angioscanner", "unique", 2,
    "Ulcère avec IPS effondré : dans quel but demander un angioscanner des membres inférieurs ?",
    ["Bilan de revascularisation"],
    ["Doppler artériel déjà fait", "Équipe vasculaire"],
    "But",
    "Sans apport de sang, la plaie ne cicatrise pas.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Bilan de revascularisation", "Recherche d’une thrombose veineuse", "Dépistage d’un cancer cutané", "Mesure de la densité osseuse")))
C(Carte("v71-228-19", "228-05", "signes", "Dormir au fauteuil", "unique", 1,
    "Artériopathie sévère : comment le patient place-t-il ses membres la nuit pour souffrir moins ?",
    ["Jambes pendantes"],
    ["Douleur de décubitus", "Œdème déclive associé"],
    "Posture",
    "La gravité aide le sang à descendre.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Jambes pendantes", "Jambes surélevées", "Genoux repliés sur le ventre", "Pieds croisés sous un coussin")))
C(Carte("v71-228-20", "228-14", "medicaments", "Boire l’exsudat", "unique", 1,
    "Plaie qui inonde ses compresses : quel pansement choisir ?",
    ["Alginate"],
    ["Issu d’algues", "Hémostatique aussi"],
    "Pansement",
    "L’hydrogel convient aux plaies sèches, pas à celles-ci.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Alginate", "Hydrogel", "Film transparent", "Tulle gras")))
C(Carte("v71-228-21", "228-14", "medicaments", "De petits bouts de peau", "unique", 2,
    "Ulcère bourgeonnant qui stagne après six mois de bandes : quel geste proposer ?",
    ["Greffe en pastilles"],
    ["Prélevées sur la cuisse", "Anesthésie locale"],
    "Geste",
    "Elle calme aussi la douleur très vite.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Greffe en pastilles", "Amputation", "Suture directe", "Cryothérapie")))
C(Carte("v71-228-22", "228-13", "signes", "La peau avance", "unique", 1,
    "Ulcère de jambe qui guérit : que voit-on à sa périphérie ?",
    ["Liseré rosé depuis les berges"],
    ["Plaie peu suintante", "Pansement non adhérent"],
    "Aspect",
    "On protège cette peau neuve du moindre arrachement.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Liseré rosé depuis les berges", "Fibrine jaune étendue", "Croûte noire sèche", "Bourrelet violacé décollé")))
C(Carte("v71-228-23", "228-02", "maladies", "Deux coupables", "unique", 6,
    "Plaie malléolaire, varices, index de pression à 0,75 : quel type d’ulcère ?",
    ["Un ulcère mixte"],
    ["Artère et veine", "Compression réduite"],
    "Type",
    "La compression est allégée et surveillée.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Un ulcère mixte", "Un ulcère veineux pur", "Un mal perforant", "Un angiodermite nécrotique")))
C(Carte("v71-228-24", "228-02", "maladies", "Le trou sur l’orteil", "unique", 6,
    "Petite plaie profonde du dos du pied, douleur calmée jambe pendante : quelle cause ?",
    ["Un ulcère artériel"],
    ["IPS à 0,4", "Revascularisation"],
    "Cause",
    "La compression y est contre-indiquée.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Un ulcère artériel", "Un ulcère variqueux", "Un mal perforant plantaire", "Un ecthyma")))
C(Carte("v71-228-25", "228-01", "complications", "L’épanchement qui bat encore", "unique", 6,
    "Hémopéricarde après infarctus : au-delà de quel délai un faux anévrisme ?",
    ["> 1 mois"],
    ["Rupture contenue", "Collet étroit"],
    "Délai",
    "Il peut se rompre à tout moment.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+> 1 mois", "> 1 heure", "> 1 an", "> 24 heures")))
C(Carte("v71-228-26", "228-12", "seuils", "Au bout du tapis", "unique", 7,
    "Test de marche et index normal au repos : quelle baisse est pathologique ?",
    ["> 20 %"],
    ["Claudication typique", "IPS repris dès l’arrêt"],
    "Baisse",
    "Le retour à la valeur initiale demande plus de trois minutes.",
    ("Collège des enseignants de médecine vasculaire (CEMV) · Ulcère de jambe et index de pression systolique", "https://www.portailvasculaire.fr"), saisie=unique("+> 20 %", "> 2 %", "> 5 %", "> 8 %")))
C(Carte("v71-228-27", "228-02", "signes", "À l’intérieur de la cheville", "unique", 4,
    "Ulcère de jambe d’origine variqueuse : quel siège autour de la cheville ?",
    ["Malléolaire interne"],
    ["Dermite ocre", "Peu douloureuse"],
    "Siège",
    "Les plaies artérielles siègent plus loin et font plus mal.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Malléolaire interne", "Malléolaire externe", "Plantaire", "Rétrocalcanéen")))
C(Carte("v71-228-28", "228-14", "prises-en-charge", "De l’eau suffit", "unique", 5,
    "Soins locaux d’un ulcère : avec quoi le laver à chaque pansement ?",
    ["Eau ou sérum physiologique"],
    ["Sans antiseptique", "Puis détersion"],
    "Produit",
    "Les antiseptiques n’accélèrent pas la cicatrisation.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Item 228, ulcère de jambe", "https://www.sfdermato.org"), saisie=unique("+Eau ou sérum physiologique", "Eau oxygénée", "Alcool à 70°", "Povidone iodée")))
