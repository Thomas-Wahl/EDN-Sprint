"""Item 34 · Suites de couches pathologiques : pathologie maternelle dans les 40 jours."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr")
RPC = ("CNGOF · RPC Hémorragies du post-partum (2014) et Prévention de la maladie thromboembolique veineuse en post-partum (2015)", "https://cngof.fr")

LOT = Lot(items=[34], theme={34: "gyn"}, icone={34: "uterus"}, etiquette={34: "Suites de couches"})
C = LOT.cartes.append

C(Carte("spp-surveillance", "34-01", "prises-en-charge", "Surveillance des suites de couches", "multi", 1,
    "Quels éléments surveiller quotidiennement en suites de couches ?",
    ["Température, pouls, utérus, lochies, mollets"],
    ["Involution", "Pertes"],
    "Surveillance clinique",
    "Surveillance quotidienne : température, pouls (une accélération isolée peut révéler une thrombose ou une hémorragie), tension artérielle (prééclampsie du post-partum), involution utérine (globe ferme, sous l’ombilic, puis intrapelvien vers J10-J15), aspect et abondance des lochies (sanglantes puis séreuses, non fétides), périnée et cicatrice, seins et allaitement, mollets, mictions et transit, douleur, humeur et sommeil (baby blues à J3-J5, dépression, psychose puerpérale). Examen post-natal entre 6 et 8 semaines.",
    CNGOF, saisie=multiple("+Température et pouls", "+Hauteur et consistance de l’utérus", "+Aspect des lochies", "+Mollets", "+Humeur", "Dosage quotidien des hCG")))
C(Carte("spp-fievre", "34-02", "etiologies", "Fièvre du post-partum selon l’origine", "match", 2,
    "Associez chaque tableau fébrile du post-partum à son diagnostic.",
    ["Lochies fétides, utérus douloureux → endométrite"],
    ["Lochies", "Sein"],
    "Diagnostic d’une hyperthermie",
    "Endométrite : fièvre, lochies fétides ou purulentes, utérus mou, douloureux, gros (subinvolution), surtout après césarienne ou rupture prolongée des membranes ; ECBU et prélèvement vaginal. Engorgement mammaire : J3-J5, seins tendus bilatéraux, fièvre modérée. Lymphangite : J5-J10, fièvre élevée brutale, placard rouge douloureux unilatéral. Abcès : masse fluctuante après lymphangite. Pyélonéphrite : signes urinaires, lombalgie. Fièvre résistante aux antibiotiques avec douleur latéro-utérine : thrombophlébite pelvienne. Penser aussi à l’infection de cicatrice et à la thrombose.",
    CNGOF, saisie=appariement(("Lochies fétides, utérus mou et douloureux", "Endométrite"), ("Placard rouge unilatéral du sein à J7", "Lymphangite"), ("Seins tendus bilatéraux à J3, fébricule", "Engorgement mammaire"), ("Fièvre persistante sous antibiotiques, douleur latéro-utérine", "Thrombophlébite pelvienne"))))
C(Carte("spp-fievre-ttt", "34-03", "prises-en-charge", "Traiter la fièvre du post-partum", "truefalse", 2,
    "Traitement des infections du post-partum : vrai ou faux ?",
    ["Lymphangite : poursuivre l’allaitement"],
    ["Allaitement", "Antibiotique"],
    "Traitement d’une hyperthermie",
    "Endométrite : antibiothérapie compatible avec l’allaitement (amoxicilline-acide clavulanique, ou association avec un aminoside / clindamycine et gentamicine si forme sévère), utérotoniques, recherche de rétention. Engorgement : tétées fréquentes et efficaces, antalgiques. Lymphangite : poursuivre l’allaitement en vidant bien le sein, antalgiques et anti-inflammatoires, antibiotique antistaphylococcique si pas d’amélioration en 24-48 h. Abcès : ponction-aspiration ou drainage, antibiotique ; l’allaitement continue du côté sain. Pyélonéphrite : selon les recommandations habituelles.",
    CNGOF, saisie=vrai_faux("V L’allaitement est poursuivi en cas de lymphangite | L’allaitement est arrêté en cas de lymphangite", "V L’endométrite se traite par amoxicilline-acide clavulanique | L’endométrite se traite par simple surveillance", "V Un abcès du sein se ponctionne ou se draine | Un abcès du sein guérit sous antibiotiques", "F L’allaitement doit être arrêté en cas d’engorgement | L’allaitement est poursuivi en cas d’engorgement", "F L’endométrite contre-indique l’allaitement | L’endométrite permet de poursuivre l’allaitement")))
C(Carte("spp-hpp-cause", "34-04", "etiologies", "Hémorragie génitale tardive", "single", 1,
    "Métrorragies abondantes à J10 du post-partum : première cause à évoquer ?",
    ["Rétention placentaire"],
    ["Échographie", "Utérus"],
    "Diagnostic d’une hémorragie génitale",
    "Une hémorragie du post-partum secondaire (de 24 h à 6 semaines) a pour causes : rétention placentaire (la plus fréquente, souvent associée à une endométrite : utérus gros et mou, col ouvert), endométrite, subinvolution utérine, faux anévrysme de l’artère utérine ou malformation artérioveineuse (après césarienne ou geste), retour de couches hémorragique (vers 6-8 semaines), plus rarement choriocarcinome (dosage des hCG), coagulopathie (Willebrand). Examen : échographie pelvienne, NFS, hémostase, hCG si doute.",
    CNGOF, saisie=unique("+Rétention placentaire", "Retour de couches", "Choriocarcinome", "Placenta prævia")))
C(Carte("spp-hpp-dx", "34-04", "imagerie", "Bilan d’une hémorragie du post-partum secondaire", "multi", 2,
    "Quels examens réaliser devant une hémorragie génitale à J15 du post-partum ?",
    ["NFS, hémostase, échographie pelvienne, hCG"],
    ["Rétention", "Vascularisation"],
    "Diagnostic d’une hémorragie génitale",
    "Bilan : évaluation hémodynamique, NFS, bilan d’hémostase, groupe-rhésus et RAI, échographie pelvienne avec Doppler (rétention, vascularisation, faux anévrysme), dosage des hCG (grossesse molaire ou choriocarcinome si saignements persistants), prélèvements bactériologiques si fièvre. L’angioscanner recherche un faux anévrysme ou une malformation artérioveineuse si l’échographie-Doppler l’évoque. Un saignement persistant au-delà de 6 semaines doit faire doser les hCG.",
    CNGOF, saisie=multiple("+NFS et bilan d’hémostase", "+Échographie pelvienne avec Doppler", "+Dosage des hCG", "+Groupe-rhésus et RAI", "Hystérosalpingographie", "Scanner cérébral")))
C(Carte("spp-hpp-ttt", "34-05", "prises-en-charge", "Traiter une hémorragie du post-partum secondaire", "match", 2,
    "Associez chaque cause d’hémorragie tardive à son traitement.",
    ["Rétention → aspiration sous échographie"],
    ["Embolisation", "Utérotonique"],
    "Traitement d’une hémorragie génitale",
    "Rétention placentaire : évacuation utérine par aspiration ou curetage prudent sous contrôle échographique, sous antibiotiques (risque de synéchies, d’Asherman et de perforation). Endométrite : antibiothérapie. Subinvolution : utérotoniques (ocytocine, sulprostone). Faux anévrysme ou malformation artérioveineuse : embolisation artérielle sélective. Dans tous les cas : réanimation adaptée, transfusion si besoin, correction de l’anémie (fer).",
    RPC, saisie=appariement(("Rétention placentaire", "Aspiration sous contrôle échographique"), ("Faux anévrysme de l’artère utérine", "Embolisation sélective"), ("Atonie avec subinvolution", "Utérotoniques"), ("Endométrite", "Antibiothérapie"))))
C(Carte("spp-tvp", "34-06", "signes", "Thrombose veineuse du post-partum", "multi", 1,
    "Quels signes évoquent une thrombose veineuse profonde dans le post-partum ?",
    ["Douleur du mollet, fébricule, pouls accéléré"],
    ["Signe de Mahler", "Fièvre"],
    "Diagnostic d’une thrombose veineuse",
    "Le risque thromboembolique est maximal dans les 6 semaines suivant l’accouchement (surtout après césarienne). Signes : douleur ou œdème du mollet, fébricule à 38 °C, pouls accéléré dissocié de la température (« pouls grimpant » de Mahler), signes d’embolie pulmonaire. Diagnostic par échographie-Doppler veineuse. Thrombose veineuse cérébrale : céphalées inhabituelles, crises convulsives, déficit, à explorer en IRM avec séquences veineuses. Facteurs de risque : césarienne, prééclampsie, HPP, obésité, âge > 35 ans, thrombophilie.",
    CNGOF, saisie=multiple("+Douleur du mollet", "+Fébricule", "+Pouls accéléré dissocié de la température", "+Dyspnée brutale", "Lochies fétides", "Seins tendus et douloureux")))
C(Carte("spp-tv-pelvienne", "34-06", "maladies", "Thromboses veineuses atypiques du post-partum", "match", 3,
    "Associez chaque thrombose du post-partum à son tableau et son examen.",
    ["Veine ovarienne → fièvre résistante, scanner"],
    ["Ovarienne", "Cérébrale"],
    "Thromboses atypiques",
    "Thrombophlébite pelvienne (veine ovarienne, plus souvent droite) : fièvre persistant malgré une antibiothérapie bien conduite pour endométrite, douleur latéro-utérine ou de la fosse iliaque, parfois masse ; diagnostic au scanner injecté. Thrombose veineuse cérébrale : céphalées, crises, déficit focal, hypertension intracrânienne ; IRM avec angio-IRM veineuse. Thrombose veineuse profonde des membres : échographie-Doppler. Thrombose veineuse superficielle : cordon induré rouge sur une varice.",
    CNGOF, saisie=appariement(("Thrombose de la veine ovarienne", "Scanner abdomino-pelvien injecté"), ("Thrombose veineuse cérébrale", "IRM avec angio-IRM veineuse"), ("Thrombose veineuse profonde du mollet", "Échographie-Doppler veineuse"))))
C(Carte("spp-tv-ttt", "34-07", "medicaments", "Traiter une thrombose du post-partum", "truefalse", 2,
    "Anticoagulation d’une thrombose veineuse chez une femme qui allaite : vrai ou faux ?",
    ["HBPM puis AVK compatibles allaitement"],
    ["Allaitement", "AOD"],
    "Traitement d’une thrombose veineuse",
    "Traitement par héparine de bas poids moléculaire à dose curative, puis relais possible par AVK (warfarine), tous deux compatibles avec l’allaitement ; les anticoagulants oraux directs sont déconseillés pendant l’allaitement. Durée : au moins 3 mois et au moins jusqu’à 6 semaines après l’accouchement. Thrombophlébite pelvienne : anticoagulation associée à l’antibiothérapie. Thrombose veineuse cérébrale : anticoagulation même en cas d’infarctus hémorragique. Contraception ultérieure : pas d’estroprogestatif (progestatif seul ou DIU).",
    RPC, saisie=vrai_faux("V Les HBPM sont compatibles avec l’allaitement | Les HBPM sont contre-indiquées pendant l’allaitement", "V La warfarine est compatible avec l’allaitement | La warfarine est contre-indiquée pendant l’allaitement", "V L’anticoagulation dure au moins 3 mois | L’anticoagulation dure 10 jours", "F Les anticoagulants oraux directs sont le premier choix pendant l’allaitement | Les AOD sont déconseillés pendant l’allaitement", "F Une contraception estroprogestative est ensuite possible | Une contraception estroprogestative est ensuite contre-indiquée")))

# --- variantes 2026-12 ---
C(Carte("spp-w-hem1", "34-04", "etiologies", "Hémorragie des suites de couches", "single", 6,
    "Hémorragie génitale à J10 avec utérus mou et lochies fétides : diagnostic ?",
    ["Endométrite du post-partum"],
    ["Fièvre", "Sous-involution", "Rétention"],
    "Cause infectieuse",
    "Hémorragie des suites de couches tardive : rétention placentaire, endométrite (utérus mou, lochies fétides, fièvre), retour de couches hémorragique, plus rarement choriocarcinome ou faux anévrisme.",
    CNGOF, saisie=unique("+Endométrite du post-partum", "Retour de couches", "Atonie utérine immédiate", "Rupture utérine pendant le travail")))
C(Carte("spp-w-hem2", "34-04", "imagerie", "Hémorragie des suites de couches", "single", 6,
    "Hémorragie génitale à J15 du post-partum : examen d’imagerie de première intention ?",
    ["Échographie pelvienne"],
    ["Rétention", "Doppler", "Cavité utérine"],
    "Imagerie simple",
    "Hémorragie secondaire du post-partum : échographie pelvienne (rétention placentaire, vascularisation au Doppler), NFS, hCG si doute (choriocarcinome), prélèvement vaginal.",
    CNGOF, saisie=unique("+Échographie pelvienne", "Scanner abdominal", "IRM pelvienne", "Hystérosalpingographie de contrôle")))
C(Carte("spp-w-tvp1", "34-06", "signes", "Thrombose veineuse du post-partum", "single", 6,
    "Fièvre persistante du post-partum sous antibiotiques, sans foyer : diagnostic à évoquer ?",
    ["Thrombophlébite pelvienne"],
    ["Ovarienne", "Scanner injecté", "Anticoagulation"],
    "Cause veineuse",
    "Thrombophlébite pelvienne (veine ovarienne) : fièvre résistant aux antibiotiques, douleur latéro-utérine ; angioscanner ; anticoagulation curative. TVP des membres : risque maximal dans les 6 semaines du post-partum.",
    CNGOF, saisie=unique("+Thrombophlébite pelvienne", "Endométrite", "Mastite", "Pyélonéphrite aiguë gravidique tardive")))
C(Carte("spp-w-tvp2", "34-06", "imagerie", "Thrombose veineuse du post-partum", "single", 6,
    "Suspicion de TVP du mollet dans le post-partum : examen de confirmation ?",
    ["Écho-Doppler veineux"],
    ["Compression", "Membre inférieur", "D-dimères peu utiles"],
    "Imagerie",
    "TVP du post-partum : écho-Doppler veineux (incompressibilité) ; les D-dimères sont peu contributifs (élevés physiologiquement). Facteurs de risque : césarienne, âge, obésité, thrombophilie.",
    CNGOF, saisie=unique("+Écho-Doppler veineux", "Phlébographie", "IRM", "Scintigraphie pulmonaire de perfusion")))
C(Carte("spp-w-fievre-tt", "34-03", "medicaments", "Hyperthermie des suites de couches", "single", 6,
    "Endométrite du post-partum non compliquée : antibiothérapie ?",
    ["Amoxicilline-acide clavulanique"],
    ["Polymicrobien", "Anaérobies", "Allaitement compatible"],
    "Spectre",
    "Endométrite du post-partum : amoxicilline-acide clavulanique (compatible avec l’allaitement), ou clindamycine + gentamicine si allergie ; durée 7-14 jours selon la gravité.",
    CNGOF, saisie=unique("+Amoxicilline-acide clavulanique", "Fluconazole", "Doxycycline", "Fosfomycine trométamol en dose unique")))
C(Carte("spp-w-hem-tt", "34-05", "prises-en-charge", "Traitement de l’hémorragie des suites de couches", "single", 6,
    "Hémorragie secondaire par rétention placentaire : traitement ?",
    ["Aspiration endo-utérine"],
    ["Évacuation", "Antibiotiques", "Utérotoniques"],
    "Geste",
    "Rétention placentaire : évacuation utérine (aspiration ou hystéroscopie) sous antibioprophylaxie, utérotoniques ; transfusion si besoin. Endométrite : antibiotiques.",
    RPC, saisie=unique("+Aspiration endo-utérine", "Hystérectomie d’emblée", "Abstention", "Pose d’un dispositif intra-utérin")))
C(Carte("spp-w-tvp-tt", "34-07", "medicaments", "Traitement de la thrombose du post-partum", "single", 6,
    "TVP du post-partum chez une femme qui allaite : anticoagulant compatible ?",
    ["HBPM puis AVK"],
    ["Allaitement", "Warfarine", "Relais"],
    "Compatibilité",
    "TVP du post-partum : HBPM puis relais AVK (warfarine compatible avec l’allaitement) ; AOD déconseillés pendant l’allaitement ; durée ≥ 3 mois et au moins 6 semaines après l’accouchement.",
    CNGOF, saisie=unique("+HBPM puis AVK", "Apixaban", "Rivaroxaban", "Aspirine à faible dose isolée")))
C(Carte("spp-w-fievre-dg", "34-02", "signes", "Diagnostic de l’hyperthermie du post-partum", "single", 6,
    "Fièvre à J8, sein rouge, douloureux, induré, en secteur : diagnostic ?",
    ["Lymphangite mammaire"],
    ["Allaitement", "Inflammation", "Brutale"],
    "Cause mammaire",
    "Fièvre du post-partum : endométrite, infection urinaire, lymphangite ou abcès du sein, infection de cicatrice, thrombophlébite, engorgement mammaire (fébricule bilatéral).",
    CNGOF, saisie=unique("+Lymphangite mammaire", "Engorgement mammaire", "Endométrite", "Abcès du sein collecté et fluctuant")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("spp-x-hem1", "034-04", "etiologies", "Hémorragie tardive du post-partum", "multi", 5,
    "Hémorragie des suites de couches tardive : causes ?",
    ["Rétention placentaire", "Endométrite", "Subinvolution utérine", "Faux anévrysme de l’artère utérine"],
    ["Utérus", "Infection", "Vaisseau"],
    "Étiologies",
    "Hémorragie tardive (de 24 h à 6 semaines) : rétention placentaire, endométrite, subinvolution utérine (utérus gros), faux anévrysme de l’artère utérine (surtout après césarienne), malformation artérioveineuse, retour de couches hémorragique, plus rarement choriocarcinome.",
    CNGOF, saisie=multiple("+Rétention placentaire", "+Endométrite", "+Subinvolution utérine", "+Faux anévrysme de l’artère utérine", "Placenta prævia", "Grossesse extra-utérine")))
C(Carte("spp-x-hem2", "034-04", "seuils", "Hémorragie tardive du post-partum", "single", 4,
    "Hémorragie du post-partum tardive : période de survenue ?",
    ["De 24 h à 6 semaines"],
    ["Après l’accouchement", "Suites de couches", "Délai"],
    "Définition",
    "L’hémorragie du post-partum tardive survient entre 24 heures et 6 semaines après l’accouchement ; l’hémorragie immédiate survient dans les 24 premières heures.",
    CNGOF, saisie=unique("+De 24 h à 6 semaines", "Dans les 2 premières heures", "Après 6 mois", "Pendant la délivrance")))
C(Carte("spp-x-hem3", "034-04", "biologie", "Hémorragie tardive du post-partum", "single", 5,
    "Saignements persistant au-delà de 6 semaines du post-partum : dosage à faire ?",
    ["hCG"],
    ["Trophoblaste", "Tumeur", "Grossesse"],
    "Cause rare",
    "Un saignement persistant au-delà de 6 semaines après l’accouchement doit faire doser les hCG à la recherche d’un choriocarcinome (ou d’une nouvelle grossesse).",
    CNGOF, saisie=unique("+hCG", "Prolactine", "TSH", "Œstradiol")))
C(Carte("spp-x-hem4", "034-04", "imagerie", "Hémorragie tardive du post-partum", "match", 5,
    "Associe chaque cause d’hémorragie tardive à l’examen clé.",
    ["Faux anévrysme : angioscanner"],
    ["Vaisseau", "Germe", "Trophoblaste"],
    "Examens orientés",
    "Échographie pelvienne en première intention (rétention, subinvolution) ; écho-Doppler évoquant une malformation artérioveineuse ou un faux anévrysme de l’artère utérine : angioscanner, puis embolisation ; prélèvements bactériologiques si fièvre ; hCG si saignements persistants.",
    CNGOF, saisie=appariement(("Faux anévrysme de l’artère utérine", "Angioscanner"), ("Endométrite fébrile", "Prélèvements bactériologiques"), ("Choriocarcinome", "Dosage des hCG"))))
C(Carte("spp-x-tv1", "034-06", "signes", "Thrombose du post-partum", "single", 5,
    "Post-partum : pouls qui s’accélère progressivement sans fièvre franche. Nom du signe ?",
    ["Pouls grimpant de Mahler"],
    ["Tachycardie", "Thrombose", "Signe ancien"],
    "Signe d’alerte",
    "Le pouls grimpant de Mahler (accélération progressive du pouls, souvent avec fébricule) évoque une thrombose veineuse du post-partum ; le risque thromboembolique est maximal dans les 6 semaines suivant l’accouchement, surtout après césarienne.",
    CNGOF, saisie=unique("+Pouls grimpant de Mahler", "Signe de Homans", "Triade de Virchow", "Signe de Lasègue controlatéral croisé")))
C(Carte("spp-x-tv2", "034-06", "maladies", "Thrombose du post-partum", "match", 5,
    "Associe chaque thrombose du post-partum à son tableau.",
    ["Superficielle : cordon induré sur varice"],
    ["Topographie", "Infection", "Neurologie"],
    "Tableaux",
    "Thrombophlébite superficielle : cordon induré rouge sur une varice. Thrombose de la veine ovarienne : fièvre persistant malgré une antibiothérapie bien conduite pour endométrite, douleur latéro-utérine ou de la fosse iliaque, surtout après césarienne. Thrombophlébite cérébrale : céphalées inhabituelles, crises convulsives, déficit focal, hypertension intracrânienne.",
    CNGOF, saisie=appariement(("Thrombophlébite superficielle", "Cordon induré sur une varice"), ("Thrombose de la veine ovarienne", "Fièvre malgré antibiotiques"), ("Thrombophlébite cérébrale", "Céphalées inhabituelles et convulsions"))))
C(Carte("spp-x-tv3", "034-06", "imagerie", "Thrombose du post-partum", "single", 5,
    "Post-partum, céphalées inhabituelles puis crise convulsive : examen à demander ?",
    ["IRM cérébrale avec angio-IRM veineuse"],
    ["Sinus", "Veines", "Encéphale"],
    "Imagerie",
    "Une thrombophlébite cérébrale du post-partum se révèle par des céphalées inhabituelles, des crises convulsives, un déficit focal ou une HTIC : IRM cérébrale avec séquences veineuses (angio-IRM) en urgence.",
    CNGOF, saisie=unique("+IRM cérébrale avec angio-IRM veineuse", "Électroencéphalogramme", "Ponction lombaire", "Doppler des troncs supra-aortiques et du polygone de Willis")))
C(Carte("spp-x-tv4", "034-06", "etiologies", "Thrombose du post-partum", "truefalse", 5,
    "Risque thromboembolique du post-partum : vrai ou faux ?",
    ["Vrai"],
    ["Période", "Césarienne", "Embolie"],
    "Facteurs de risque",
    "Le risque thromboembolique est maximal dans les 6 semaines du post-partum ; facteurs de risque : césarienne, âge, obésité, alitement, prééclampsie, hémorragie, antécédent personnel ou familial, thrombophilie. Rechercher des signes d’embolie pulmonaire.",
    CNGOF, saisie=vrai_faux("V Il est maximal dans les 6 semaines du post-partum | Il disparaît dès la sortie de maternité",
                         "V La césarienne majore le risque | La césarienne réduit le risque",
                         "V Une embolie pulmonaire est à rechercher | Une embolie pulmonaire est exclue après l’accouchement")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("spp-e-mav1", "034-05", "prises-en-charge", "Malformation artérioveineuse utérine", "single", 6,
    "Hémorragie tardive du post-partum sur malformation artérioveineuse utérine : traitement ?",
    ["Embolisation"],
    ["Doppler", "Radiologie", "Vascularisation"],
    "Traitement",
    "Les malformations artérioveineuses utérines se traitent par embolisation ; l’aspiration ou le curetage sont à éviter (aggravation du saignement, risque de synéchies).",
    CNGOF, saisie=unique("+Embolisation", "Curetage", "Ocytocine", "Hystéroscopie")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("spp-b-fiev1", "034-02", "maladies", "Endométrite du post-partum", "single", 4,
    "Fièvre du post-partum, lochies fétides, utérus douloureux : diagnostic ?",
    ["Endométrite"],
    ["Prélèvement vaginal", "Membranes"],
    "Diagnostic",
    "Fièvre du post-partum : endométrite (lochies fétides, utérus mou et douloureux ; facteurs : rupture prolongée des membranes, césarienne, révision utérine ; prélèvement vaginal), infection urinaire, pathologie mammaire (lymphangite : fièvre élevée brutale, placard inflammatoire ; abcès : masse fluctuante après lymphangite), thrombose veineuse. Penser aussi à l’infection de cicatrice, surtout après césarienne.",
    CNGOF, saisie=unique("+Endométrite", "Lymphangite mammaire", "Thrombophlébite pelvienne", "Pyélonéphrite aiguë")))
C(Carte("spp-b-fiev2", "034-02", "maladies", "Lymphangite mammaire", "single", 5,
    "J10 du post-partum : fièvre élevée brutale, placard rouge du sein : diagnostic ?",
    ["Lymphangite"],
    ["Allaitement", "Tétées"],
    "Sein",
    "Lymphangite mammaire : fièvre élevée brutale, placard inflammatoire ; poursuivre l’allaitement, anti-inflammatoires ; l’abcès donne une masse fluctuante après lymphangite.",
    CNGOF, saisie=unique("+Lymphangite", "Abcès du sein", "Engorgement", "Mastite carcinomateuse")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("spp-n-sur1", "034-01", "signes", "Surveillance des suites de couches", "multiple", 4,
    "Suites de couches : surveillance quotidienne ?",
    ["Involution utérine", "Lochies", "Tension artérielle", "Mollets"],
    ["Pouls", "Température"],
    "Surveillance",
    "Surveillance quotidienne : pouls (une accélération isolée peut révéler une thrombose), tension artérielle (prééclampsie du post-partum), température, involution utérine, lochies, mollets, périnée, seins, mictions, humeur. Examen post-natal entre 6 et 8 semaines.",
    CNGOF, saisie=multiple("+Involution utérine", "+Lochies", "+Tension artérielle", "+Mollets", "Glycémie capillaire horaire", "Radiographie pulmonaire")))
C(Carte("spp-n-sur2", "034-01", "signes", "Pouls et thrombose", "single", 5,
    "Post-partum : tachycardie isolée sans fièvre, à évoquer ?",
    ["Thrombose veineuse"],
    ["Pouls grimpant", "Mahler"],
    "Signe",
    "Une accélération isolée du pouls (pouls grimpant de Mahler) peut révéler une thrombose veineuse ou une embolie pulmonaire.",
    CNGOF, saisie=unique("+Thrombose veineuse", "Endométrite", "Mastite", "Dépression du post-partum")))
C(Carte("spp-n-sur3", "034-01", "signes", "Examen post-natal", "single", 4,
    "Examen post-natal : moment ?",
    ["6 à 8 semaines"],
    ["Consultation", "Rééducation"],
    "Délai",
    "L’examen post-natal a lieu entre 6 et 8 semaines après l’accouchement.",
    RPC, saisie=unique("+6 à 8 semaines", "48 heures", "6 mois", "1 an après la naissance")))
C(Carte("spp-n-sur4", "034-01", "complications", "Prééclampsie du post-partum", "single", 5,
    "Post-partum J3, céphalées et PA à 165/110 : diagnostic ?",
    ["Prééclampsie du post-partum"],
    ["Tension", "Éclampsie"],
    "Diagnostic",
    "La prééclampsie peut survenir ou s’aggraver dans le post-partum : surveillance tensionnelle quotidienne.",
    CNGOF, saisie=unique("+Prééclampsie du post-partum", "Migraine", "Thrombose veineuse cérébrale du post-partum", "Anémie")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("spp-r-inf1", "034-03", "medicaments", "Fièvre du post-partum : traitement", "match", 5,
    "Associer infection du post-partum et traitement",
    ["Associer"],
    ["Allaitement", "Allergie"],
    "Traitement",
    "Endométrite : amoxicilline-acide clavulanique, gentamicine si forme sévère ; allergie : clindamycine + gentamicine ; durée 7-14 jours selon la gravité. Lymphangite : AINS, antalgiques, antibiotique antistaphylococcique si pas d’amélioration en 24-48 h. Abcès du sein : drainage, l’allaitement continue du côté sain.",
    CNGOF, saisie=appariement(("Endométrite", "Amoxicilline-acide clavulanique"), ("Endométrite et allergie", "Clindamycine-gentamicine"), ("Lymphangite persistante", "Antistaphylococcique"), ("Abcès du sein", "Drainage"))))
C(Carte("spp-r-thr1", "034-07", "medicaments", "Thrombose du post-partum", "truefalse", 5,
    "Thrombose veineuse du post-partum : vrai ou faux ?",
    ["Évaluer"],
    ["HBPM", "Semaines"],
    "Traitement",
    "TVP ou EP : héparine de bas poids moléculaire à dose curative, relais possible par AVK (compatibles avec l’allaitement), au moins jusqu’à 6 semaines après l’accouchement et 3 mois au total. Thrombose veineuse cérébrale : anticoagulation même en cas d’infarctus hémorragique. Thrombophlébite pelvienne : anticoagulation associée à l’antibiothérapie.",
    RPC, saisie=vrai_faux("V TVC : anticoagulation malgré l’infarctus hémorragique | TVC : anticoagulation contre-indiquée si infarctus hémorragique", "V Thrombophlébite pelvienne : anticoagulant et antibiotique | Thrombophlébite pelvienne : antibiotique sans anticoagulant", "V Durée minimale jusqu’à 6 semaines après l’accouchement | Durée limitée à 10 jours après l’accouchement")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("spp-u2-fev1", "034-02", "etiologies", "Fièvre du post-partum", "match", 3,
    "Associer chaque cause de fièvre du post-partum à son argument.",
    ["Appariement"],
    ["Accouchée", "Hyperthermie"],
    "Orientation",
    "Fièvre du post-partum : endométrite (lochies fétides, utérus mal involué, facteurs : rupture prolongée des membranes, césarienne ; prélèvement vaginal), pyélonéphrite (signes urinaires, ECBU), mastite et abcès du sein (fièvre élevée brutale, sein inflammatoire ; l’abcès donne une masse fluctuante après lymphangite), thrombophlébite pelvienne, infection de cicatrice surtout après césarienne.",
    CNGOF, saisie=appariement(("Endométrite", "Lochies fétides"), ("Lymphangite du sein", "Placard inflammatoire"), ("Abcès du sein", "Masse fluctuante"), ("Infection de cicatrice", "Césarienne"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("spp-w2-sur1", "034-01", "signes", "Surveillance des suites de couches", "truefalse", 3,
    "Surveillance des suites de couches : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Accouchée", "Lochies"],
    "Surveillance",
    "Surveillance : pouls, température, PA, involution utérine (globe ferme, sous l’ombilic, puis intrapelvien vers J10-J15), lochies, périnée, seins, mollets, humeur (baby blues à J3-J5, à distinguer de la dépression et de la psychose puerpérale). Une accélération isolée du pouls (pouls grimpant de Mahler) doit faire évoquer une thrombose veineuse.",
    CNGOF, saisie=vrai_faux("V Pouls grimpant : thrombose veineuse | Pouls grimpant : baby blues", "V Utérus intrapelvien vers J10-J15 | Utérus intrapelvien dès J2", "V Baby blues vers J3-J5 | Baby blues vers J30")))
C(Carte("spp-w2-hem1", "034-05", "prises-en-charge", "Hémorragie des suites de couches", "match", 3,
    "Associer chaque cause d’hémorragie des suites de couches à son traitement.",
    ["Appariement"],
    ["Saignement", "Post-partum"],
    "Étiologies",
    "Hémorragie des suites de couches : endométrite (antibiothérapie), rétention placentaire (aspiration prudente ; le curetage sont à éviter car risque de synéchies), sub-involution utérine (utérotoniques), faux anévrisme artériel (embolisation). Réanimation adaptée, transfusion si besoin, correction de l’anémie (fer).",
    CNGOF, saisie=appariement(("Endométrite", "Antibiotiques"), ("Rétention placentaire", "Aspiration prudente"), ("Faux anévrisme utérin", "Embolisation"))))

# --- couverture 2026-12 (vague 34) ---

# --- couverture 2026-12 (vague 39) ---
C(Carte("spp-g3-endo1", "034-04", "prises-en-charge", "Endométrite du post-partum : traitement", "unique", 2,
    "Endométrite du post-partum : traitement de référence ?",
    ["Amoxicilline-acide clavulanique"],
    ["Post-partum", "Infection"],
    "Traitement",
    "Endométrite du post-partum (fièvre, lochies fétides, utérus mou douloureux) : prélèvement vaginal, hémocultures si fièvre élevée, échographie (rétention) ; antibiothérapie amoxicilline-acide clavulanique (compatible allaitement) ; évacuation d’une rétention associée.",
    RPC, saisie=unique("+Amoxicilline-acide clavulanique", "Fluoroquinolone sans prélèvement", "Doxycycline au long cours", "Abstention et surveillance")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("spp-l3-hem1", "034-04", "etiologies", "Hémorragie des suites de couches", "match", 2,
    "Associer chaque situation hémorragique du post-partum à son repère",
    ["Appariement"],
    ["Accouchement", "Saignement"],
    "Délais",
    "Hémorragie du post-partum immédiate : dans les 24 premières heures ; secondaire (tardive) : entre 24 heures et 6 semaines (rétention placentaire, endométrite, malformation artérioveineuse si l’échographie-Doppler l’évoque) ; un saignement persistant au-delà de 6 semaines doit faire doser les hCG à la recherche d’un choriocarcinome ; retour de couches hémorragique.",
    CNGOF, saisie=appariement(("Hémorragie immédiate", "24 premières heures"), ("Hémorragie secondaire", "Entre 24 h et 6 semaines"), ("Saignement au-delà de 6 semaines", "Dosage des hCG"), ("Doppler évocateur", "Malformation artérioveineuse"))))

# --- couverture 2026-12 (vague 50) ---
C(Carte("spp-r3-rdc1", "034-04", "signes", "Retour de couches : délai", "unique", 2,
    "Retour de couches sans allaitement : délai habituel après l’accouchement ?",
    ["6 à 8 semaines"],
    ["Post-partum", "Règles"],
    "Délai",
    "Hémorragies des suites de couches tardives : rétention placentaire, endométrite (hémocultures si fièvre élevée), retour de couches hémorragique (environ 6 à 8 semaines après l’accouchement en l’absence d’allaitement) ; un saignement persistant au-delà de 6 semaines après l’accouchement doit faire doser l’hCG (choriocarcinome).",
    CNGOF, saisie=unique("+6 à 8 semaines", "48 heures après la naissance", "6 mois", "1 an")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-034-01", "034-06", "sante-publique", "Thrombose du post-partum", "unique", 5,
    "Facteur obstétrical qui augmente le plus le risque de thrombose du post-partum ?",
    ["Césarienne en urgence"],
    ["Chirurgie", "Alitement"],
    "Santé publique",
    "Césarienne, surtout en urgence, hémorragie, infection, obésité, thrombophilie et antécédent personnel majorent le risque.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Césarienne en urgence", "Allaitement", "Primiparité", "Accouchement à domicile")))
C(Carte("v70-034-02", "034-06", "imagerie", "Thrombose du post-partum", "unique", 5,
    "Fièvre et douleur pelvienne post-partum sous antibiotiques : quel examen montre une veine ovarique thrombosée ?",
    ["Scanner injecté"],
    ["Thrombophlébite pelvienne", "Veine ovarique droite"],
    "Imagerie",
    "La thrombophlébite pelvienne touche souvent la veine ovarique droite ; le scanner injecté ou l’IRM la montre.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Scanner injecté", "Phlébographie des jambes", "Hystéroscopie", "Écho-Doppler des jambes")))
C(Carte("v70-034-03", "034-07", "medicaments", "Thrombose du post-partum", "unique", 5,
    "Anticoagulants oraux directs chez une femme qui allaite : que faire ?",
    ["Les éviter"],
    ["Passage dans le lait", "Données insuffisantes"],
    "Traitement",
    "Les AOD sont déconseillés pendant l’allaitement ; HBPM et warfarine sont compatibles.",
    ("CNGOF · RPC Hémorragies du post-partum (2014) et Prévention de la maladie thromboembolique veineuse en post-partum (2015)", "https://cngof.fr"), saisie=unique("+Les éviter", "Les donner à demi-dose", "Les préférer aux HBPM", "Les associer à la warfarine")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-034-04", "034-03", "prises-en-charge", "Fièvre du post-partum", "unique", 3,
    "Fébricule à J3, deux seins tendus, sans rougeur : quel traitement ?",
    ["Tétées plus fréquentes"],
    ["Montée de lait", "Bilatéral"],
    "Prise en charge",
    "C’est un engorgement : vider les seins, massages et chaleur suffisent.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Tétées plus fréquentes", "Amoxicilline 7 jours", "Arrêt de l’allaitement", "Drainage chirurgical")))
C(Carte("v70-034-05", "034-03", "medicaments", "Fièvre du post-partum", "unique", 6,
    "Thrombophlébite pelvienne du post-partum : quel traitement associer aux antibiotiques ?",
    ["Héparine"],
    ["Fièvre persistante", "Douleur latéro-utérine"],
    "Traitement",
    "Fièvre malgré les antibiotiques d’une endométrite : scanner, puis anticoagulation.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Héparine", "Corticoïdes", "Ocytocine", "Aspirine seule")))
C(Carte("v70-034-06", "034-05", "complications", "Rétention placentaire", "unique", 6,
    "Aspiration du post-partum pour rétention : quelle séquelle utérine redouter ?",
    ["Synéchies"],
    ["Utérus gravide récent", "Aménorrhée secondaire"],
    "Complication",
    "Le geste traumatise l’endomètre fragile : aménorrhée et infertilité possibles.",
    ("CNGOF · RPC Hémorragies du post-partum (2014) et Prévention de la maladie thromboembolique veineuse en post-partum (2015)", "https://cngof.fr"), saisie=unique("+Synéchies", "Fibromes", "Endométriose", "Polypes")))
C(Carte("v70-034-07", "034-06", "signes", "Thrombose du post-partum", "unique", 5,
    "TVP de la grossesse et du post-partum : quel côté est le plus touché ?",
    ["Gauche"],
    ["Veine iliaque comprimée", "Artère iliaque droite"],
    "Anatomie",
    "L’artère iliaque droite croise et écrase la veine iliaque gauche.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Gauche", "Droit", "Les deux ensemble", "Aucune différence")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-034-08", "034-04", "signes", "Suites de couches", "unique", 5,
    "Accouchement : en combien de temps l’utérus redevient-il pelvien ?",
    ["≈ 2 semaines"],
    ["Fond sous le pubis", "Involution"],
    "Sémiologie",
    "Une involution lente fait chercher une endométrite.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+≈ 2 semaines", "≈ 1 jour", "≈ 2 jours", "≈ 6 mois")))
C(Carte("v70-034-09", "034-06", "mecanismes", "Thrombose du post-partum", "unique", 7,
    "Pourquoi la jambe gauche thrombose-t-elle plus pendant la grossesse ?",
    ["Veine iliaque comprimée"],
    ["Croisement artériel", "Syndrome de Cockett"],
    "Mécanisme",
    "Elle est coincée entre l’artère iliaque droite et la vertèbre.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Veine iliaque comprimée", "Artère fémorale étroite", "Position du cœur", "Rate volumineuse")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-034-10", "034-07", "medicaments", "Thrombose du post-partum", "unique", 7,
    "Embolie pulmonaire du post-partum, mère allaitante : quel oral compatible ?",
    ["Warfarine"],
    ["Passage minime dans le lait", "INR 2 à 3"],
    "Traitement",
    "Relais après quelques jours d’HBPM.",
    ("CNGOF · RPC Hémorragies du post-partum (2014) et Prévention de la maladie thromboembolique veineuse en post-partum (2015)", "https://cngof.fr"), saisie=unique("+Warfarine", "Rivaroxaban", "Dabigatran", "Fluindione")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-034-11", "034-04", "imagerie", "Post-partum", "unique", 7,
    "Utérus vide mais saignement pulsatile à J20 d’une césarienne : quelle lésion vasculaire ?",
    ["Faux anévrisme"],
    ["Artère utérine", "Embolisation"],
    "Imagerie",
    "Éviter le curetage avant le Doppler.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Faux anévrisme", "Varice vulvaire", "Hémangiome", "Angiome stellaire")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-034-12", "034-06", "medicaments", "Thrombose du post-partum", "unique", 7,
    "TVP du post-partum et allaitement : quel traitement oral est déconseillé ?",
    ["Anticoagulant oral direct"],
    ["Passage dans le lait mal connu", "HBPM préférée"],
    "Traitement",
    "Durée : au moins 6 semaines après.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Anticoagulant oral direct", "Paracétamol oral", "Warfarine", "Tinzaparine")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-034-13", "034-02", "maladies", "Post-partum", "unique", 7,
    "Fièvre et douleur du mollet à J7 d’une césarienne : quel diagnostic ?",
    ["Thrombose veineuse profonde"],
    ["Risque maximal après l’accouchement", "Écho-Doppler"],
    "Repère",
    "HBPM sans attendre si forte suspicion.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Thrombose veineuse profonde", "Érysipèle", "Rupture de kyste poplité", "Endométrite")))
C(Carte("v70-034-14", "034-04", "signes", "Suites de couches", "unique", 7,
    "Endométrite du post-partum : quel aspect des lochies ?",
    ["Malodorantes"],
    ["Utérus sensible", "Fièvre"],
    "Sémiologie",
    "Cause infectieuse la plus fréquente à J3-J5.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Malodorantes", "Laiteuses", "Transparentes", "Mousseuses")))
C(Carte("v70-034-15", "034-05", "etiologies", "Post-partum", "unique", 7,
    "Reprise de saignements vers J12, courte, utérus normal : quelle cause bénigne ?",
    ["Petit retour de couches"],
    ["Durée 48 heures environ", "Rien à traiter"],
    "Traitement",
    "Retour de couches vrai : 6 à 8 semaines.",
    ("CNGOF · RPC Hémorragies du post-partum (2014) et Prévention de la maladie thromboembolique veineuse en post-partum (2015)", "https://cngof.fr"), saisie=unique("+Petit retour de couches", "Rétention placentaire", "Rupture utérine", "Cancer du col")))
C(Carte("v70-034-16", "034-06", "medicaments", "Suites de couches", "unique", 7,
    "Prévention par HBPM après un accouchement à haut risque : quelle durée ?",
    ["6 semaines"],
    ["Antécédent de phlébite", "Césarienne avec facteurs"],
    "Délai",
    "Risque maximal pendant cette période.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+6 semaines", "2 jours", "2 semaines", "6 mois")))
C(Carte("v70-034-17", "034-07", "imagerie", "Post-partum", "unique", 7,
    "Embolie pulmonaire du post-partum : quel examen même chez une femme allaitante ?",
    ["Angioscanner thoracique"],
    ["Iode compatible avec l’allaitement", "Sans délai"],
    "Exploration",
    "Scintigraphie : suspendre 12 à 24 heures.",
    ("CNGOF · RPC Hémorragies du post-partum (2014) et Prévention de la maladie thromboembolique veineuse en post-partum (2015)", "https://cngof.fr"), saisie=unique("+Angioscanner thoracique", "Radiographie seule", "IRM cardiaque", "Coronarographie")))
C(Carte("v71-034-01", "034-05", "complications", "Utérus collé", "unique", 6,
    "Quelle séquelle laisse un curetage énergique du post-partum ?",
    ["Synéchies"],
    ["Règles rares ou absentes", "Hystéroscopie"],
    "Séquelle",
    "On préfère une aspiration douce, sous échographie.",
    ("CNGOF · RPC Hémorragies du post-partum (2014) et Prévention de la maladie thromboembolique veineuse en post-partum (2015)", "https://cngof.fr"), saisie=unique("+Synéchies", "Fibromes", "Endométriose", "Kystes ovariens")))
C(Carte("v71-034-02", "034-05", "signes", "Saignement bénin", "unique", 4,
    "Quel saignement physiologique survient vers le douzième jour après l’accouchement ?",
    ["Petit retour de couches"],
    ["Dure deux à trois jours", "Pas de fièvre"],
    "Nom",
    "Le vrai retour de couches, ce sont les premières règles, vers six à huit semaines.",
    ("CNGOF · RPC Hémorragies du post-partum (2014) et Prévention de la maladie thromboembolique veineuse en post-partum (2015)", "https://cngof.fr"), saisie=unique("+Petit retour de couches", "Retour de couches", "Lochies fétides", "Ménorragie")))
C(Carte("v71-034-03", "034-05", "medicaments", "Vaisseaux de l’utérus", "unique", 7,
    "Fistule artérioveineuse de l’utérus qui saigne après l’accouchement : quel traitement ?",
    ["Embolisation"],
    ["Doppler avant tout geste", "Radiologie interventionnelle"],
    "Traitement",
    "Un curetage sur cette malformation déclencherait une hémorragie massive.",
    ("CNGOF · RPC Hémorragies du post-partum (2014) et Prévention de la maladie thromboembolique veineuse en post-partum (2015)", "https://cngof.fr"), saisie=unique("+Embolisation", "Curetage", "Méthotrexate", "Ocytocine seule")))
C(Carte("v71-034-04", "034-06", "signes", "Pouls grimpant", "unique", 5,
    "Quel signe est un pouls qui accélère sans fièvre après l’accouchement ?",
    ["Signe de Mahler"],
    ["Phlébite débutante", "Post-partum"],
    "Signe",
    "Il oriente vers une thrombose, même sans douleur du mollet.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Signe de Mahler", "Signe de Noble", "Signe de Hegar", "Signe de Chadwick")))
C(Carte("v71-034-05", "034-06", "etiologies", "Césarienne et veine", "unique", 3,
    "Quel mode d’accouchement expose le plus à la phlébite ?",
    ["Césarienne en urgence"],
    ["HBPM ensuite", "Lever précoce"],
    "Mode",
    "Obésité, hémorragie et infection s’ajoutent au risque.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Césarienne en urgence", "Voie basse", "Forceps", "Voie basse sous péridurale")))
C(Carte("v71-034-06", "034-06", "seuils", "HBPM après naissance", "unique", 5,
    "Quelle durée d’énoxaparine préventive après l’accouchement en cas d’antécédent d’embolie ?",
    ["6 semaines"],
    ["Antécédent de phlébite", "Compatible avec l’allaitement"],
    "Durée",
    "Risque modéré : au moins sept jours.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+6 semaines", "2 jours", "5 jours", "1 an")))
C(Carte("v71-034-07", "034-06", "signes", "Côté de la phlébite", "unique", 4,
    "Quelle jambe fait le plus de phlébites pendant la grossesse ?",
    ["Gauche"],
    ["Veine iliaque comprimée", "Souvent haut située"],
    "Côté",
    "L’artère iliaque droite croise et écrase cette veine.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Gauche", "Droite", "Les deux à égalité", "Celle du placenta")))
C(Carte("v71-034-08", "034-06", "complications", "Fièvre sans foyer", "unique", 7,
    "Fièvre du post-partum qui résiste aux antibiotiques : que chercher ?",
    ["Thrombophlébite pelvienne"],
    ["Veine ovarique droite", "Scanner injecté"],
    "Cause",
    "Héparine et antibiotiques associés.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Thrombophlébite pelvienne", "Endométriose", "Kyste ovarien", "Mastose")))
C(Carte("v71-034-09", "034-05", "prises-en-charge", "Utérus à vider", "unique", 4,
    "Fausse couche incomplète qui saigne beaucoup : quel geste ?",
    ["Aspiration endo-utérine"],
    ["Sous échographie", "Risque de synéchies"],
    "Geste",
    "C’est aussi le traitement d’un débris placentaire hémorragique.",
    ("CNGOF · RPC Hémorragies du post-partum (2014) et Prévention de la maladie thromboembolique veineuse en post-partum (2015)", "https://cngof.fr"), saisie=unique("+Aspiration endo-utérine", "Cerclage", "Hystérectomie", "Laparotomie")))
C(Carte("v71-034-10", "034-06", "imagerie", "Un mollet après la maternité", "unique", 2,
    "Accouchée depuis huit jours, mollet dur : quel examen confirme la thrombose ?",
    ["Écho-Doppler veineux"],
    ["Non irradiant", "Compatible avec l’allaitement"],
    "Examen",
    "Les D-dimères restent élevés après l’accouchement.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Écho-Doppler veineux", "D-dimères seuls", "Phlébographie", "Scanner abdominal")))
C(Carte("v71-034-11", "034-06", "imagerie", "Une fièvre qui résiste", "unique", 5,
    "Thrombophlébite pelvienne suspectée en suites de couches : quelle imagerie ?",
    ["Scanner injecté"],
    ["Fosse iliaque droite", "Fièvre sous antibiotiques"],
    "Imagerie",
    "L’IRM est une alternative.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Scanner injecté", "Radiographie du bassin", "Hystérosalpingographie", "Échographie vésicale")))
C(Carte("v71-034-12", "034-06", "mecanismes", "Pourquoi la gauche ?", "unique", 4,
    "Quel conflit anatomique favorise la phlébite gauche de la femme enceinte ?",
    ["Veine iliaque comprimée"],
    ["Croisement artériel", "Utérus gravide"],
    "Conflit",
    "Le croisement artériel droit explique l’asymétrie.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Veine iliaque comprimée", "Artère fémorale thrombosée", "Veine rénale dilatée", "Nerf sciatique étiré")))
C(Carte("v71-034-13", "034-06", "medicaments", "Elle allaite", "unique", 4,
    "Phlébite et allaitement : quelle classe éviter ?",
    ["Anticoagulant oral direct"],
    ["Passage dans le lait", "Données insuffisantes"],
    "Classe",
    "HBPM et warfarine sont compatibles.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Anticoagulant oral direct", "Héparine de bas poids moléculaire", "Warfarine", "Héparine non fractionnée")))
C(Carte("v71-034-14", "034-04", "imagerie", "Image hétérogène dans l’utérus", "unique", 2,
    "Saignement à J8 et image échogène vascularisée de l’utérus : quelle cause ?",
    ["Rétention placentaire"],
    ["Aspiration ou curage prudent", "Infection associée possible"],
    "Cause",
    "L’échographie Doppler guide le geste.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Rétention placentaire", "Synéchie utérine", "Placenta prævia", "Polype cervical")))
C(Carte("v71-034-15", "034-04", "maladies", "Après la césarienne", "unique", 1,
    "Première cause infectieuse de fièvre après une césarienne ?",
    ["Endométrite du post-partum"],
    ["Utérus sensible", "J3 à J5"],
    "Diagnostic",
    "L’abcès de paroi et la phlébite sont les autres pistes.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Endométrite du post-partum", "Pyélonéphrite gravidique", "Appendicite aiguë", "Angine streptococcique")))
C(Carte("v71-034-16", "034-04", "medicaments", "Mère qui allaite", "unique", 2,
    "Utérus infecté après la naissance, sein maintenu : quel antibiotique ?",
    ["Amoxicilline-acide clavulanique"],
    ["Compatible avec l’allaitement", "Anaérobies couverts"],
    "Antibiotique",
    "Il couvre streptocoques, entérobactéries et anaérobies.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Amoxicilline-acide clavulanique", "Doxycycline", "Ofloxacine", "Thiamphénicol")))
C(Carte("v71-034-17", "034-04", "seuils", "Le fond disparaît sous le pubis", "unique", 3,
    "Après une naissance, à partir de quand ne palpe-t-on plus le fond utérin ?",
    ["≈ 2 semaines"],
    ["Involution d’un travers de doigt par jour", "À l’ombilic au début"],
    "Délai",
    "Un utérus encore gros fait chercher une rétention.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+≈ 2 semaines", "≈ 2 jours", "≈ 3 mois", "≈ 24 heures")))
C(Carte("v71-034-18", "034-04", "maladies", "Embolisation tardive", "unique", 3,
    "Hémorragie retardée après césarienne : quelle lésion artérielle embolise-t-on ?",
    ["Faux anévrisme"],
    ["Image pulsatile au Doppler", "Artère utérine"],
    "Lésion",
    "Un curetage à l’aveugle serait dangereux.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Faux anévrisme", "Fistule carotido-caverneuse", "Varice ovarienne", "Angiome placentaire")))
C(Carte("v71-034-19", "034-04", "signes", "L’odeur renseigne", "unique", 1,
    "Infection utérine des suites de couches : comment sont les pertes ?",
    ["Malodorantes"],
    ["Avec utérus douloureux", "Fièvre associée"],
    "Pertes",
    "Des lochies normales ont une odeur fade.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Malodorantes", "Verdâtres et mousseuses", "Transparentes et filantes", "Blanches et caillebottées")))
C(Carte("v71-034-20", "034-02", "maladies", "Sept jours après la naissance", "unique", 1,
    "Accouchée récente, mollet tendu et 38 °C : quel diagnostic chercher d’abord ?",
    ["Thrombose veineuse profonde"],
    ["Écho-doppler", "Risque maximal en post-partum"],
    "Diagnostic",
    "Le post-partum est la période la plus à risque.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Thrombose veineuse profonde", "Rupture du tendon d’Achille", "Crampe musculaire", "Érysipèle")))
C(Carte("v71-034-21", "034-07", "medicaments", "Du premier jour au relais", "unique", 2,
    "Phlébite douze jours après l’accouchement, sein donné : quel schéma anticoagulant ?",
    ["HBPM puis AVK"],
    ["Passage lacté négligeable", "Relais selon l’INR"],
    "Traitement",
    "Leur passage dans le lait est négligeable.",
    ("CNGOF · RPC Hémorragies du post-partum (2014) et Prévention de la maladie thromboembolique veineuse en post-partum (2015)", "https://cngof.fr"), saisie=unique("+HBPM puis AVK", "Rivaroxaban seul", "Aspirine puis clopidogrel", "Fluindione seule d’emblée")))
C(Carte("v71-034-22", "034-07", "medicaments", "Pas de données, pas de prise", "unique", 1,
    "Apixaban avant la grossesse, tétées exclusives aujourd’hui : que faire des AOD ?",
    ["Les éviter"],
    ["Passage dans le lait", "Alternative : AVK"],
    "Conduite",
    "Une AVK les remplace.",
    ("CNGOF · RPC Hémorragies du post-partum (2014) et Prévention de la maladie thromboembolique veineuse en post-partum (2015)", "https://cngof.fr"), saisie=unique("+Les éviter", "Les reprendre à demi-dose", "Les prendre le soir", "Les associer à l’aspirine")))
C(Carte("v71-034-23", "034-07", "medicaments", "Un vieux médicament rassurant", "unique", 2,
    "Mère qui nourrit au sein, relais oral d’une héparine : quelle molécule choisir ?",
    ["Warfarine"],
    ["INR à surveiller", "Passage lacté quasi nul"],
    "Molécule",
    "L’INR reste à surveiller.",
    ("CNGOF · RPC Hémorragies du post-partum (2014) et Prévention de la maladie thromboembolique veineuse en post-partum (2015)", "https://cngof.fr"), saisie=unique("+Warfarine", "Apixaban", "Dabigatran", "Phénindione")))
C(Carte("v71-034-24", "034-07", "imagerie", "Le sein attendra une tétée ?", "unique", 2,
    "Dyspnée brutale à J8 d’une césarienne, mère qui nourrit au sein : quelle image demander ?",
    ["Angioscanner thoracique"],
    ["Allaitement poursuivi", "Passage de l’iode dans le lait infime"],
    "Examen",
    "Le passage de l’iode dans le lait est infime.",
    ("CNGOF · RPC Hémorragies du post-partum (2014) et Prévention de la maladie thromboembolique veineuse en post-partum (2015)", "https://cngof.fr"), saisie=unique("+Angioscanner thoracique", "IRM mammaire", "Radiographie seule", "Échographie abdominale")))
C(Carte("v71-034-25", "034-03", "medicaments", "La fièvre qui résiste", "unique", 3,
    "Fièvre du post-partum malgré les antibiotiques, veine ovarienne thrombosée : quoi ajouter ?",
    ["Héparine"],
    ["Scanner injecté", "Anticoagulation de quelques semaines"],
    "Ajout",
    "La fièvre tombe souvent en deux jours.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Héparine", "Corticoïde", "Fibrinolytique", "Aspirine")))
C(Carte("v71-034-26", "034-03", "prises-en-charge", "Vider plutôt qu’arrêter", "unique", 1,
    "Engorgement mammaire bilatéral à la montée de lait : que conseiller ?",
    ["Tétées plus fréquentes"],
    ["Expression manuelle, douche chaude", "Fièvre brève sous 38,5 °C"],
    "Conseil",
    "Un arrêt brutal aggraverait la stase.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 34 Suites de couches pathologiques", "https://cngof.fr"), saisie=unique("+Tétées plus fréquentes", "Arrêt immédiat du sein", "Antibiotique d’emblée", "Bandage serré des seins")))
