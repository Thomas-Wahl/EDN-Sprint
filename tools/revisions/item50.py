"""Item 50 · Pathologie génito-scrotale chez le garçon et chez l’homme."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

AFU = ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org")
SFCP = ("Société française de chirurgie pédiatrique · Collège", "https://www.chirpediatric.fr")
SPILF = ("SPILF · Infections sexuellement transmissibles et orchi-épididymites", "https://www.infectiologie.com")
HAS = ("Haute Autorité de santé", "https://www.has-sante.fr")

LOT = Lot(items=[50], theme={50: "uro"}, icone={50: "bladder"}, etiquette={50: "Bourses"})
C = LOT.cartes.append

C(Carte("scrot-orientation", "50-01", "signes", "Orientation devant une grosse bourse", "sort", 2,
    "Grosse bourse : aiguë douloureuse ou chronique indolore ?",
    ["Aiguë : torsion, orchi-épididymite, Fournier ; chronique : hydrocèle, varicocèle, tumeur"],
    ["Âge", "Mode d’installation"],
    "Douleur",
    "Devant une grosse bourse, deux situations : aiguë et douloureuse (torsion du cordon jusqu’à preuve du contraire chez l’enfant et l’adulte jeune, orchi-épididymite, torsion d’hydatide, hernie étranglée, gangrène de Fournier) ; chronique et indolore (hydrocèle, kyste du cordon ou de l’épididyme, varicocèle, tumeur du testicule à évoquer systématiquement chez l’adulte jeune).",
    AFU, saisie=tri("Aiguë douloureuse", "Chronique indolore", a=["Torsion du cordon", "Orchi-épididymite", "Hernie inguino-scrotale étranglée"], b=["Hydrocèle", "Varicocèle", "Tumeur du testicule"])))
C(Carte("scrot-examen", "50-01", "signes", "Examen d’une bourse", "multi", 2,
    "Éléments de l’examen clinique d’une bourse ?",
    ["Inspection, palpation bilatérale comparative, transillumination, réflexe crémastérien, orifices herniaires"],
    ["Debout et couché", "Comparaison"],
    "Comparatif",
    "Examen bilatéral et comparatif, debout et couché : inspection (volume, peau, position du testicule), palpation du testicule, de l’épididyme et du cordon, recherche d’une masse séparable ou non du testicule, transillumination, réflexe crémastérien, orifices inguinaux, touchers pelviens chez l’adulte (prostatite associée), recherche d’adénopathies.",
    AFU, saisie=multiple("+Transillumination", "+Réflexe crémastérien", "+Palpation des orifices inguinaux", "+Examen du testicule controlatéral", "Toucher rectal chez le nourrisson", "Ponction de la bourse")))
C(Carte("scrot-urgences", "50-02", "prises-en-charge", "Trois urgences génitales", "multi", 1,
    "Urgences chirurgicales génitales chez l’homme ?",
    ["Torsion du cordon, gangrène de Fournier, paraphimosis"],
    ["Ischémie", "Nécrose"],
    "Urgence",
    "Trois urgences : la torsion du cordon spermatique (ischémie testiculaire, chirurgie sans délai), la fasciite nécrosante des organes génitaux externes ou gangrène de Fournier (pronostic vital, réanimation et débridement), le paraphimosis (réduction en urgence pour éviter la nécrose du gland). Le phimosis et l’hydrocèle ne sont pas des urgences.",
    AFU, saisie=multiple("+Torsion du cordon spermatique", "+Gangrène de Fournier", "+Paraphimosis", "Phimosis", "Hydrocèle", "Varicocèle")))
C(Carte("scrot-delai-torsion", "50-02", "seuils", "Délai de détorsion", "slider", 1,
    "Délai au-delà duquel la viabilité testiculaire chute après torsion ?",
    ["6"],
    ["Unité de temps", "Bloc opératoire"],
    "Heures",
    "La viabilité testiculaire est proche de 100 % si la détorsion a lieu dans les 6 heures, puis chute rapidement (moins de 20 % après 24 heures). La torsion est une urgence chirurgicale : aucune imagerie ne doit retarder l’exploration.",
    AFU, saisie=curseur("Délai (heures)", 6, 1, 24, 1, "h")))
C(Carte("scrot-photo-transillu", "50-03", "signes", "Bourse transilluminable", "single", 2,
    "Bourse augmentée de volume, lumineuse à la lampe : diagnostic le plus probable ?",
    ["Hydrocèle"],
    ["Collection", "Testicule non palpable"],
    "Liquide",
    "Une bourse qui s’illumine uniformément à la transillumination contient du liquide clair : hydrocèle (ou kyste du cordon ou de l’épididyme s’il est séparé du testicule). Une bourse non transilluminable évoque une masse solide (tumeur), du sang (hématocèle) ou une hernie avec anse intestinale.",
    AFU, saisie=unique("+Hydrocèle", "Tumeur du testicule", "Hématocèle", "Hernie inguino-scrotale")))
C(Carte("scrot-photo-nontrans", "50-03", "signes", "Bourse non transilluminable", "sort", 2,
    "Transilluminable ou non transilluminable ?",
    ["Transilluminable : hydrocèle, kyste du cordon, spermatocèle"],
    ["Liquide clair", "Masse solide ou sang"],
    "Lumière",
    "Transilluminables : hydrocèle vaginale, hydrocèle communicante, kyste du cordon, kyste de l’épididyme ou spermatocèle. Non transilluminables : tumeur du testicule, hématocèle, hernie inguino-scrotale, orchi-épididymite, torsion.",
    AFU, saisie=tri("Transilluminable", "Non transilluminable", a=["Hydrocèle vaginale", "Kyste du cordon", "Spermatocèle"], b=["Tumeur du testicule", "Hématocèle", "Hernie inguino-scrotale"])))
C(Carte("scrot-oe-clinique", "50-04", "signes", "Orchi-épididymite", "multi", 2,
    "Arguments cliniques pour une orchi-épididymite ?",
    ["Installation progressive, fièvre, signes urinaires, épididyme induré, Prehn positif"],
    ["Écoulement urétral", "Réflexe crémastérien présent"],
    "Progressif",
    "Orchi-épididymite : douleur scrotale d’installation progressive, fièvre, signes fonctionnels urinaires ou urétrite, épididyme augmenté de volume et induré, réflexe crémastérien conservé, signe de Prehn positif (soulever la bourse soulage). Elle est rare chez l’enfant prépubère, chez qui toute bourse aiguë est une torsion jusqu’à preuve du contraire.",
    AFU, saisie=multiple("+Fièvre", "+Signes urinaires", "+Épididyme induré", "+Prehn positif", "Début brutal nocturne", "Testicule ascensionné horizontal")))
C(Carte("scrot-oe-germes", "50-04", "germes", "Germes selon l’âge", "match", 2,
    "Associe le terrain au germe le plus probable d’orchi-épididymite.",
    ["Jeune : Chlamydia, gonocoque ; âgé : entérobactéries"],
    ["IST avant 35 ans", "Uropathie après 35 ans"],
    "Âge",
    "Avant 35 ans, ou partenaire à risque : IST (Chlamydia trachomatis, Neisseria gonorrhoeae). Après 35 ans, ou uropathie, sondage, chirurgie : entérobactéries (Escherichia coli), contexte d’infection urinaire ou de prostatite. Causes rares : tuberculose, oreillons (orchite ourlienne), BCG intravésical.",
    SPILF, saisie=appariement(("Homme de 25 ans, partenaires multiples", "Chlamydia trachomatis"), ("Homme de 70 ans, adénome prostatique", "Escherichia coli"), ("Adolescent non vacciné, parotidite", "Virus ourlien"), ("Instillations de BCG pour tumeur de vessie", "Mycobacterium bovis"))))
C(Carte("scrot-oe-examens", "50-05", "biologie", "Bilan d’orchi-épididymite", "multi", 2,
    "Examens devant une orchi-épididymite d’un homme jeune ?",
    ["ECBU, PCR Chlamydia et gonocoque sur premier jet, sérologies IST"],
    ["Premier jet d’urine", "Doppler si doute"],
    "IST",
    "Bilan : ECBU, PCR Chlamydia trachomatis et Neisseria gonorrhoeae sur le premier jet d’urine (avec prélèvement urétral si écoulement, pour culture et antibiogramme du gonocoque), sérologies VIH, syphilis, hépatite B. Échographie-doppler en cas de doute avec une torsion ou d’évolution défavorable (abcès). Hémocultures si fièvre élevée.",
    SPILF, saisie=multiple("+ECBU", "+PCR Chlamydia et gonocoque sur premier jet", "+Sérologie VIH", "+Sérologie syphilis", "Marqueurs tumoraux systématiques", "Scanner abdominopelvien")))
C(Carte("scrot-oe-doppler", "50-05", "imagerie", "Doppler et orchi-épididymite", "truefalse", 3,
    "Échographie-doppler et orchi-épididymite : vrai ou faux ?",
    ["Hypervascularisation épididymaire ; utile si doute ou complication"],
    ["Abcès", "Torsion"],
    "Hyperhémie",
    "À l’échographie-doppler, l’orchi-épididymite montre un épididyme augmenté de volume et hypervascularisé, parfois une hydrocèle réactionnelle. Elle n’est pas systématique si la clinique est typique chez l’adulte ; elle est utile en cas de doute avec une torsion, d’évolution défavorable (abcès, nécrose) ou pour éliminer une tumeur à distance.",
    AFU, saisie=vrai_faux("V L’épididyme est hypervascularisé | L’épididyme est hypovascularisé", "F Elle est obligatoire avant tout antibiotique | Elle n’est pas obligatoire avant l’antibiotique", "V Elle recherche un abcès si l’évolution est défavorable | Elle est inutile si l’évolution est défavorable", "F Une vascularisation diminuée est typique | Une hypervascularisation est typique")))
C(Carte("scrot-oe-ttt-ist", "50-06", "medicaments", "Orchi-épididymite d’origine sexuelle", "single", 2,
    "Traitement probabiliste d’une orchi-épididymite à 25 ans ?",
    ["Ceftriaxone IM dose unique et doxycycline 10 jours"],
    ["Gonocoque et Chlamydia", "Partenaires"],
    "IST",
    "Orchi-épididymite probablement sexuelle : ceftriaxone 1 g en dose unique (IM ou IV) associée à la doxycycline 100 mg deux fois par jour pendant 10 jours. Mesures associées : repos, suspensoir, antalgiques, préservatifs, dépistage et traitement des partenaires, dépistage des autres IST.",
    SPILF, saisie=unique("+Ceftriaxone et doxycycline", "Amoxicilline 7 jours", "Fosfomycine dose unique", "Azithromycine 3 jours"),
    precisions=[P("Dose", "Ceftriaxone 1 g en dose unique selon les recommandations françaises actuelles (500 mg dans certaines recommandations anciennes).")]))
C(Carte("scrot-oe-ttt-uri", "50-06", "medicaments", "Orchi-épididymite urinaire", "single", 2,
    "Traitement d’une orchi-épididymite à E. coli à 70 ans ?",
    ["Fluoroquinolone ou C3G, 10 jours"],
    ["Comme une IU masculine", "Adapter à l’antibiogramme"],
    "IU masculine",
    "Orchi-épididymite à germe urinaire : fluoroquinolone ou C3G injectable, puis adaptation à l’antibiogramme, 10 jours au total (SPILF 2026 ; 14 jours ou plus dans les recommandations antérieures). Chlamydia et gonocoque sont recherchés chez tout homme sexuellement actif, quel que soit l’âge. Rechercher une cause (obstacle, rétention).",
    ("SPILF 2026 · Infections urinaires masculines communautaires", "https://medqual.fr/images/PRO/SLIDESHOW/2026-Synthese-reco-SPILF-IUMACA-VF.pdf"), saisie=unique("+Fluoroquinolone 10 jours", "Fosfomycine dose unique", "Ceftriaxone dose unique", "Nitrofurantoïne pendant 5 jours")))
C(Carte("scrot-torsion-ttt", "50-07", "prises-en-charge", "Prise en charge d’une torsion", "order", 2,
    "Ordonne la prise en charge d’une torsion du cordon.",
    ["Bloc sans imagerie, détorsion, évaluation, orchidopexie bilatérale"],
    ["Testicule controlatéral", "Orchidectomie si nécrose"],
    "Bloc",
    "Torsion suspectée : à jeun, antalgiques, exploration chirurgicale immédiate sans attendre d’imagerie, détorsion, évaluation de la viabilité après réchauffement, orchidopexie du côté atteint (ou orchidectomie si nécrose) et orchidopexie controlatérale systématique dans le même temps (anomalie de fixation souvent bilatérale). Une détorsion manuelle peut être tentée en attendant mais ne dispense pas du bloc.",
    AFU, saisie=ordre("Suspicion clinique", "Bloc opératoire en urgence", "Détorsion du cordon", "Évaluation de la viabilité", "Orchidopexie bilatérale")))
C(Carte("scrot-fournier", "50-07", "prises-en-charge", "Gangrène de Fournier", "multi", 2,
    "Prise en charge d’une gangrène de Fournier ?",
    ["Réanimation, antibiothérapie large IV, débridement chirurgical large en urgence"],
    ["Crépitants", "Diabétique"],
    "Chirurgie",
    "La gangrène de Fournier est une fasciite nécrosante polymicrobienne du périnée et des organes génitaux externes (terrain : diabète, alcoolisme, immunodépression). Signes : douleur intense, crépitation, nécrose cutanée, sepsis. Traitement : réanimation, antibiothérapie probabiliste large IV (pipéracilline-tazobactam ou carbapénème, avec un anti-toxinique comme la clindamycine), débridement chirurgical large en urgence répété, parfois dérivation urinaire ou digestive.",
    AFU, saisie=multiple("+Débridement chirurgical en urgence", "+Antibiothérapie large intraveineuse", "+Réanimation", "+Équilibre du diabète", "Antibiothérapie orale", "Attente d’une IRM")))
C(Carte("scrot-phimosis-ttt", "50-07", "prises-en-charge", "Phimosis de l’enfant", "truefalse", 2,
    "Phimosis du garçon : vrai ou faux ?",
    ["Physiologique jusqu’à 3 à 5 ans ; dermocorticoïde puis chirurgie si échec"],
    ["Pas de décalottage forcé", "Lichen scléreux"],
    "Physiologique",
    "Le phimosis est physiologique chez le petit garçon (adhérences balano-préputiales) et régresse spontanément dans la majorité des cas. Le décalottage forcé est proscrit (fissures, cicatrices). Traitement si persistant et gênant : dermocorticoïde local 4 à 8 semaines, puis posthectomie ou plastie préputiale en cas d’échec. Un phimosis cicatriciel (lichen scléreux) relève de la chirurgie.",
    SFCP, saisie=vrai_faux("V Il est physiologique chez le nourrisson | Il est pathologique chez le nourrisson", "F Le décalottage forcé est recommandé | Le décalottage forcé est proscrit", "V Un dermocorticoïde est le premier traitement | La circoncision est le premier traitement", "V Le lichen scléreux en est une cause acquise | Le lichen scléreux n’est pas une cause")))
C(Carte("scrot-hydrocele-diag", "50-08", "maladies", "Hydrocèle", "multi", 2,
    "Caractéristiques cliniques d’une hydrocèle vaginale ?",
    ["Indolore, rénitente, transilluminable, testicule difficile à palper"],
    ["Vaginale testiculaire", "Communicante chez l’enfant"],
    "Liquide",
    "Hydrocèle vaginale : épanchement liquidien dans la vaginale, bourse augmentée de volume, indolore, rénitente, transilluminable, testicule souvent non palpable au sein de l’épanchement. Chez le nourrisson, hydrocèle communicante par persistance du canal péritonéo-vaginal (volume variable dans la journée). Chez l’adulte, elle peut être secondaire (tumeur, infection, traumatisme).",
    AFU, saisie=multiple("+Indolore", "+Transilluminable", "+Rénitente", "+Testicule difficile à palper", "Masse dure du testicule", "Réflexe crémastérien aboli")))
C(Carte("scrot-kyste-cordon", "50-08", "maladies", "Kyste du cordon", "single", 3,
    "Masse transilluminable du cordon, séparée du testicule, chez un enfant ?",
    ["Kyste du cordon"],
    ["Canal péritonéo-vaginal", "Testicule palpable en dessous"],
    "Séparée",
    "Le kyste du cordon est une collection liquidienne enkystée sur le trajet du canal péritonéo-vaginal, au-dessus du testicule qui reste palpable et séparé : masse arrondie, indolore, transilluminable, mobile avec le cordon. Diagnostic différentiel : hernie inguinale (non transilluminable, réductible, impulsive à la toux).",
    SFCP, saisie=unique("+Kyste du cordon", "Hernie inguinale", "Tumeur du testicule", "Varicocèle")))
C(Carte("scrot-hydrocele-enfant", "50-08", "prises-en-charge", "Hydrocèle du nourrisson", "slider", 2,
    "Âge jusqu’auquel on surveille une hydrocèle communicante du nourrisson ?",
    ["2 ans"],
    ["Régression spontanée", "Puis chirurgie"],
    "Surveiller",
    "L’hydrocèle du nourrisson régresse spontanément dans la majorité des cas par fermeture du canal péritonéo-vaginal. On surveille jusqu’à 18 mois à 2 ans ; au-delà, ou si hernie associée, cure chirurgicale par voie inguinale (ligature du canal). Chez l’adulte, la cure est proposée si gêne.",
    SFCP, saisie=curseur("Âge (ans)", 2, 0, 6, 1, "ans")))
C(Carte("scrot-hydrocele-echo", "50-09", "imagerie", "Imagerie d’une hydrocèle", "sort", 3,
    "Échographie scrotale indiquée ou non ?",
    ["Adulte : écho pour éliminer une tumeur ; enfant typique : pas d’écho"],
    ["Testicule non palpable", "Hydrocèle réactionnelle"],
    "Tumeur",
    "Chez l’adulte, l’échographie scrotale est indiquée devant une hydrocèle, surtout si le testicule n’est pas palpable, pour éliminer une cause secondaire (tumeur, orchi-épididymite). Chez le nourrisson, une hydrocèle typique communicante ne nécessite pas d’imagerie : le diagnostic est clinique.",
    AFU, saisie=tri("Échographie indiquée", "Pas d’imagerie", a=["Hydrocèle de l’adulte, testicule non palpable", "Hydrocèle récente de l’adulte jeune", "Hydrocèle avec doute sur une masse"], b=["Hydrocèle communicante typique du nourrisson", "Kyste du cordon typique de l’enfant", "Hydrocèle du nourrisson régressive"])))
C(Carte("scrot-cryptorchidie-diag", "50-10", "maladies", "Testicule non descendu", "sort", 2,
    "Cryptorchidie vraie ou testicule oscillant ?",
    ["Oscillant : abaissable en bourse, y reste ; cryptorchidie : non abaissable"],
    ["Réflexe crémastérien", "Examen au calme"],
    "Abaissable",
    "Examen au calme, mains chaudes, en position assise ou accroupie. Testicule oscillant (rétractile) : abaissable au fond de la bourse et y restant, variante physiologique à surveiller (risque d’ascension secondaire). Cryptorchidie : testicule arrêté sur le trajet de migration, non abaissable ou remontant immédiatement ; ectopie : en dehors du trajet ; bourse vide et hypoplasique du côté atteint.",
    SFCP, saisie=tri("Testicule oscillant", "Cryptorchidie", a=["Abaissable et reste en bourse", "Bourse bien développée", "Remonte au réflexe crémastérien"], b=["Non abaissable", "Bourse hypoplasique", "Testicule palpé dans le canal inguinal"])))
C(Carte("scrot-crypto-bilan", "50-10", "biologie", "Cryptorchidie bilatérale non palpable", "multi", 3,
    "Nouveau-né, testicules non palpables des deux côtés : à faire en urgence ?",
    ["Caryotype, bilan hormonal : éliminer une hyperplasie congénitale des surrénales"],
    ["Fille virilisée", "Hyperplasie congénitale des surrénales"],
    "Différence du développement sexuel",
    "Des testicules non palpables bilatéralement chez un nouveau-né imposent d’éliminer en urgence une différence du développement génital, notamment une fille 46,XX virilisée par hyperplasie congénitale des surrénales (risque de perte de sel) : caryotype, 17-OH-progestérone, ionogramme, bilan hormonal (AMH, testostérone), échographie pelvienne. Une cryptorchidie associée à un hypospade impose la même démarche.",
    SFCP, saisie=multiple("+Caryotype", "+17-OH-progestérone", "+Ionogramme sanguin", "+Avis spécialisé rapide", "Simple surveillance à 2 ans", "Scanner abdominal")))
C(Carte("scrot-crypto-imagerie", "50-11", "imagerie", "Imagerie et cryptorchidie", "truefalse", 3,
    "Imagerie devant une cryptorchidie unilatérale : vrai ou faux ?",
    ["Pas d’imagerie systématique ; testicule non palpable : cœlioscopie"],
    ["Échographie peu contributive", "Diagnostic clinique"],
    "Clinique",
    "L’imagerie (échographie, IRM) n’est pas recommandée en routine devant un testicule non descendu : elle ne change pas la prise en charge et une échographie négative n’élimine pas un testicule intra-abdominal. Le testicule non palpable est exploré par cœlioscopie. Échographie pelvienne seulement dans le cadre d’une suspicion de différence du développement sexuel.",
    SFCP, saisie=vrai_faux("F L’échographie est systématique | L’échographie n’est pas systématique", "V Une échographie normale n’élimine pas un testicule abdominal | Une échographie normale élimine un testicule abdominal", "V Le testicule non palpable est exploré par cœlioscopie | Le testicule non palpable est exploré par scanner", "V Une échographie pelvienne se discute si bilatéral non palpable | Une échographie pelvienne est inutile si bilatéral non palpable")))
C(Carte("scrot-crypto-age", "50-12", "seuils", "Âge de l’orchidopexie", "range", 2,
    "Fenêtre d’âge recommandée pour l’orchidopexie d’une cryptorchidie ?",
    ["Entre 6 et 18 mois"],
    ["Fertilité", "Descente spontanée encore possible juste après la naissance"],
    "Mois",
    "Une descente spontanée reste possible jusqu’à 6 mois (âge corrigé). L’orchidopexie est ensuite recommandée entre 6 et 12 mois, au plus tard avant 18 mois, pour préserver la fertilité et faciliter la surveillance. Le risque de cancer du testicule reste augmenté malgré l’abaissement : apprendre l’autopalpation à l’adolescence.",
    SFCP, saisie=intervalle("Âge (mois)", 6, 18, 0, 36, 6, "mois")))
C(Carte("scrot-crypto-risques", "50-12", "complications", "Risques de la cryptorchidie", "multi", 2,
    "Complications d’une cryptorchidie ?",
    ["Infertilité, cancer du testicule, torsion, hernie inguinale"],
    ["Autopalpation", "Même opérée"],
    "Long terme",
    "Complications : hypofertilité (surtout si bilatérale ou opérée tardivement), risque de tumeur germinale du testicule multiplié par 3 à 5 (aussi du côté controlatéral), torsion du testicule non descendu, hernie inguinale associée (canal péritonéo-vaginal perméable), retentissement psychologique.",
    SFCP, saisie=multiple("+Hypofertilité", "+Cancer du testicule", "+Torsion", "+Hernie inguinale", "Varicocèle gauche", "Insuffisance rénale")))
C(Carte("scrot-paraphimosis-diag", "50-13", "maladies", "Paraphimosis", "single", 2,
    "Prépuce rétracté, anneau serré, gland œdématié non recalottable : diagnostic ?",
    ["Paraphimosis"],
    ["Après décalottage", "Sondage urinaire"],
    "Anneau",
    "Le paraphimosis est l’étranglement du gland par un anneau préputial trop étroit resté en position décalottée (souvent après un décalottage forcé ou un sondage urinaire non recalotté) : œdème du gland et du prépuce en « bouée », douleur, risque de nécrose. Le phimosis est l’impossibilité de décalotter.",
    AFU, saisie=unique("+Paraphimosis", "Phimosis", "Balanoposthite", "Lichen scléreux")))
C(Carte("scrot-balanite", "50-13", "germes", "Balanoposthite", "multi", 2,
    "Balanoposthite : vrai pour quels éléments ?",
    ["Inflammation du gland et du prépuce ; Candida chez le diabétique, streptocoque chez l’enfant"],
    ["Glycémie", "Hygiène"],
    "Topographie",
    "La balanoposthite est l’inflammation du gland (balanite) et du prépuce (posthite) : rougeur, douleur, écoulement purulent. Causes : Candida (rechercher un diabète chez l’adulte), bactéries (streptocoque chez l’enfant), IST, dermatoses (lichen scléreux, psoriasis), irritation. Traitement : toilette, antifongique local ou antiseptique, antibiotique si cellulite.",
    AFU, saisie=multiple("+Candida chez le diabétique", "+Atteinte du gland et du prépuce", "+Rechercher un diabète", "+Soins locaux", "Une IST", "Circoncision en urgence")))
C(Carte("scrot-phimosis-sort", "50-13", "signes", "Phimosis ou paraphimosis", "sort", 1,
    "Phimosis ou paraphimosis ?",
    ["Phimosis : décalottage impossible ; paraphimosis : recalottage impossible"],
    ["Urgence", "Pas d’urgence"],
    "Décalotter",
    "Phimosis : anneau préputial trop étroit empêchant le décalottage ; pas d’urgence ; ballonnement du prépuce à la miction possible. Paraphimosis : prépuce décalotté bloqué en arrière du gland, avec œdème ; urgence de réduction.",
    AFU, saisie=tri("Phimosis", "Paraphimosis", a=["Décalottage impossible", "Ballonnement préputial à la miction", "Traitement par dermocorticoïde"], b=["Recalottage impossible", "Gland œdématié et douloureux", "Réduction en urgence"])))
C(Carte("scrot-paraphimosis-ttt", "50-14", "prises-en-charge", "Réduction du paraphimosis", "order", 2,
    "Ordonne la prise en charge d’un paraphimosis.",
    ["Antalgie, compression de l’œdème, réduction manuelle, chirurgie si échec"],
    ["Ischémie du gland", "Incision de l’anneau"],
    "Urgence",
    "Paraphimosis : urgence. Antalgie (anesthésie locale, bloc pénien ou MEOPA chez l’enfant), compression douce et prolongée du gland pour réduire l’œdème, puis réduction manuelle en repoussant le gland tout en ramenant le prépuce. En cas d’échec : incision chirurgicale de l’anneau constricteur. À distance : posthectomie ou plastie si phimosis sous-jacent.",
    AFU, saisie=ordre("Antalgie", "Compression de l’œdème", "Réduction manuelle", "Incision de l’anneau si échec", "Posthectomie à distance")))
C(Carte("scrot-prepuce-ttt", "50-14", "prises-en-charge", "Traitements préputiaux", "match", 2,
    "Associe chaque situation à son traitement de première intention.",
    ["Phimosis : dermocorticoïde ; paraphimosis : réduction ; balanite candidosique : antifongique"],
    ["Pas de décalottage forcé", "Urgence"],
    "Prépuce",
    "Phimosis gênant de l’enfant : dermocorticoïde local plusieurs semaines, chirurgie en cas d’échec. Paraphimosis : réduction manuelle en urgence. Balanoposthite candidosique : antifongique local (et recherche de diabète). Phimosis cicatriciel par lichen scléreux : dermocorticoïde fort, puis posthectomie.",
    AFU, saisie=appariement(("Phimosis de l’enfant de 6 ans", "Dermocorticoïde local"), ("Paraphimosis", "Réduction manuelle en urgence"), ("Balanite candidosique", "Antifongique local"), ("Échec du traitement local du phimosis", "Posthectomie"))))
C(Carte("scrot-torsion-clinique", "50-15", "signes", "Torsion du cordon", "multi", 1,
    "Signes évocateurs d’une torsion du cordon spermatique ?",
    ["Douleur brutale, testicule ascensionné horizontal, réflexe crémastérien aboli, Prehn négatif"],
    ["Adolescent", "Sans fièvre"],
    "Installation",
    "Torsion du cordon : pic de fréquence à la puberté (et période néonatale), douleur scrotale brutale, intense, parfois nocturne ou irradiant à l’abdomen, nausées, vomissements, absence de fièvre et de signes urinaires. Examen : testicule ascensionné, horizontalisé, douloureux, réflexe crémastérien aboli, Prehn négatif (soulever n’apaise pas). Toute bourse aiguë de l’enfant est une torsion jusqu’à preuve du contraire.",
    AFU, saisie=multiple("+Début brutal", "+Testicule ascensionné", "+Réflexe crémastérien aboli", "+Vomissements", "Fièvre élevée", "Brûlures mictionnelles")))
C(Carte("scrot-torsion-diff", "50-15", "signes", "Torsion ou orchi-épididymite", "sort", 2,
    "Torsion du cordon ou orchi-épididymite ?",
    ["Torsion : brutal, apyrétique, crémastérien aboli ; épididymite : progressif, fébrile, Prehn positif"],
    ["Âge", "Signes urinaires"],
    "Brutal ou progressif",
    "Torsion : enfant ou adolescent, début brutal, apyrexie, testicule ascensionné horizontal, réflexe crémastérien aboli, Prehn négatif. Orchi-épididymite : adulte, début progressif, fièvre, signes urinaires ou urétrite, épididyme induré, Prehn positif. En cas de doute, c’est l’exploration chirurgicale qui tranche.",
    AFU, saisie=tri("Torsion", "Orchi-épididymite", a=["Début brutal", "Réflexe crémastérien aboli", "Testicule horizontalisé"], b=["Fièvre", "Brûlures mictionnelles", "Prehn positif"])))
C(Carte("scrot-torsion-hydatide", "50-15", "maladies", "Torsion d’hydatide", "single", 3,
    "Garçon prépubère, douleur au pôle supérieur, point bleu sous la peau : diagnostic ?",
    ["Torsion d’hydatide"],
    ["Blue dot sign", "Testicule en place"],
    "Point bleu",
    "La torsion d’hydatide (appendice testiculaire) touche l’enfant prépubère : douleur localisée au pôle supérieur, testicule en position normale, réflexe crémastérien souvent conservé, parfois « point bleu » visible par transparence. Traitement symptomatique si le diagnostic est certain ; en cas de doute avec une torsion du cordon, exploration chirurgicale.",
    SFCP, saisie=unique("+Torsion d’hydatide", "Torsion du cordon", "Orchite ourlienne", "Hernie étranglée")))
C(Carte("scrot-torsion-imagerie", "50-16", "imagerie", "Imagerie et torsion", "truefalse", 2,
    "Échographie-doppler et suspicion de torsion : vrai ou faux ?",
    ["Ne doit jamais retarder la chirurgie ; un doppler normal n’élimine pas une torsion"],
    ["Torsion incomplète", "Signe du tourbillon"],
    "Ne pas retarder",
    "Devant une suspicion clinique de torsion, l’exploration chirurgicale est immédiate et aucune imagerie ne doit la retarder. L’échographie-doppler peut se discuter seulement si le doute clinique est réel et qu’elle est disponible sans délai : diminution ou absence de flux, signe du tourbillon (whirlpool) sur le cordon. Un flux conservé n’élimine pas une torsion incomplète ou intermittente. Elle aide au diagnostic différentiel (orchi-épididymite hypervascularisée, torsion d’hydatide, tumeur, hernie).",
    AFU, saisie=vrai_faux("V L’imagerie ne doit pas retarder la chirurgie | L’imagerie doit précéder l’exploration chirurgicale", "F Un flux doppler conservé élimine la torsion | Un flux doppler conservé n’élimine pas la torsion", "V Le signe du tourbillon évoque une torsion | Le signe du tourbillon évoque une épididymite", "V L’épididymite apparaît hypervascularisée | L’épididymite apparaît hypovascularisée")))
C(Carte("scrot-diff-imagerie", "50-16", "imagerie", "Diagnostics différentiels au doppler", "match", 3,
    "Associe chaque aspect échographique au diagnostic.",
    ["Absence de flux : torsion ; hyperhémie : épididymite ; masse hypoéchogène : tumeur"],
    ["Doppler couleur", "Comparatif"],
    "Flux",
    "Échographie-doppler scrotale : torsion, flux testiculaire diminué ou absent et tourbillon du cordon ; orchi-épididymite, épididyme épaissi hypervascularisé ; tumeur, masse hypoéchogène intratesticulaire vascularisée ; hydrocèle, épanchement anéchogène autour d’un testicule normal ; hernie, anses digestives péristaltiques dans la bourse.",
    AFU, saisie=appariement(("Absence de flux testiculaire", "Torsion du cordon"), ("Épididyme hypervascularisé", "Orchi-épididymite"), ("Masse hypoéchogène intratesticulaire", "Tumeur du testicule"), ("Épanchement anéchogène autour du testicule", "Hydrocèle"))))
C(Carte("scrot-photo-phimosis", "50-17", "signes", "Photographie de prépuce", "single", 2,
    "Photo : gland violacé gonflé, anneau serré en arrière du gland. Diagnostic ?",
    ["Paraphimosis"],
    ["Prépuce en bouée", "Décalotté"],
    "Bouée",
    "Sur une photographie, le paraphimosis montre un gland décalotté, œdématié, parfois violacé, avec un bourrelet préputial œdémateux en « bouée » et un anneau serré en arrière du gland. Le phimosis montre un prépuce recouvrant le gland, avec un orifice préputial étroit, parfois blanchâtre et scléreux (lichen).",
    AFU, saisie=unique("+Paraphimosis", "Phimosis", "Hypospade", "Balanite candidosique")))
C(Carte("scrot-photo-phimosis2", "50-17", "signes", "Photographie de phimosis", "single", 2,
    "Photo : prépuce fermé, orifice punctiforme blanchâtre, gland invisible. Diagnostic ?",
    ["Phimosis"],
    ["Anneau scléreux", "Lichen scléreux"],
    "Orifice étroit",
    "Un prépuce recouvrant entièrement le gland avec un orifice étroit, parfois blanc nacré et scléreux, correspond à un phimosis ; l’aspect blanchâtre cicatriciel évoque un lichen scléreux (balanite xérotique oblitérante), qui relève d’un dermocorticoïde fort et souvent de la posthectomie.",
    AFU, saisie=unique("+Phimosis", "Paraphimosis", "Balanoposthite", "Épispade")))

# Reprise de l’historique des anciennes cartes de l’item (retirées avant la révision).
HISTORIQUE = {
    "scrot-oe-examens": "edn-050-05-v58",
    "scrot-paraphimosis-ttt": "edn-050-14-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("scrot-w-urg", "50-02", "prises-en-charge", "Urgences génito-scrotales", "single", 6,
    "Suspicion clinique de torsion du cordon spermatique : conduite ?",
    ["Exploration chirurgicale immédiate"],
    ["Délai de 6 heures", "Sans attendre l’imagerie", "Viabilité"],
    "Urgence",
    "Torsion du cordon : exploration chirurgicale en urgence (détorsion et orchidopexie bilatérale), sans retarder par une échographie ; viabilité compromise au-delà de 6 h. Gangrène de Fournier : chirurgie et antibiotiques.",
    AFU, saisie=unique("+Exploration chirurgicale immédiate", "Échographie programmée", "Antibiotiques et surveillance", "Antalgiques et réévaluation à vingt-quatre heures")))
C(Carte("scrot-w-oe-tt", "50-06", "medicaments", "Prise en charge de l’orchi-épididymite", "single", 6,
    "Orchi-épididymite du sujet âgé : germes habituels ?",
    ["Entérobactéries"],
    ["Voies urinaires", "Prostate", "Sondage"],
    "Sujet âgé",
    "Orchi-épididymite du sujet jeune (IST) : ceftriaxone 1 g IM + doxycycline 10 jours ; sujet âgé (entérobactéries) : fluoroquinolone ou selon l’antibiogramme ; repos, suspensoir, antalgiques.",
    SPILF, saisie=unique("+Entérobactéries", "Gonocoque", "Chlamydia", "Virus ourlien de l’adulte jeune")))
C(Carte("scrot-w-paraph", "50-14", "prises-en-charge", "Phimosis et paraphimosis", "single", 6,
    "Paraphimosis : premier geste ?",
    ["Réduction manuelle"],
    ["Compression", "Œdème", "Recalottage"],
    "Urgence",
    "Paraphimosis : urgence ; réduction manuelle après compression de l’œdème (± anesthésie locale) ; incision de l’anneau si échec ; posthectomie à distance. Phimosis de l’enfant : dermocorticoïdes.",
    SFCP, saisie=unique("+Réduction manuelle", "Antibiotiques", "Surveillance", "Posthectomie programmée")))
C(Carte("scrot-w-dg", "50-01", "signes", "Diagnostic des pathologies génito-scrotales", "single", 6,
    "Grosse bourse indolore, transilluminable, testicule non palpable séparément : diagnostic ?",
    ["Hydrocèle vaginale"],
    ["Liquide", "Lampe", "Chronique"],
    "Épanchement",
    "Grosse bourse indolore : hydrocèle (transilluminable), kyste du cordon ou de l’épididyme, varicocèle, hernie inguino-scrotale, tumeur du testicule (dure, non transilluminable : échographie).",
    AFU, saisie=unique("+Hydrocèle vaginale", "Tumeur testiculaire", "Torsion du cordon", "Hernie inguino-scrotale étranglée")))
C(Carte("scrot-w-oe-dg", "50-04", "signes", "Diagnostic de l’orchi-épididymite", "single", 6,
    "Orchi-épididymite : signe clinique en faveur par rapport à la torsion ?",
    ["Soulagement à l’élévation du testicule"],
    ["Signe de Prehn", "Fièvre", "Brûlures"],
    "Manœuvre",
    "Orchi-épididymite : début progressif, fièvre, signes urinaires, épididyme induré, douleur soulagée par l’élévation (Prehn positif). Torsion : début brutal, testicule ascensionné, réflexe crémastérien aboli.",
    AFU, saisie=unique("+Soulagement à l’élévation du testicule", "Début brutal", "Testicule ascensionné", "Réflexe crémastérien aboli du côté douloureux")))
C(Carte("scrot-w-crypto", "50-10", "signes", "Testicule non descendu", "single", 6,
    "Testicule non palpable dans la bourse, abaissable et restant en place : diagnostic ?",
    ["Testicule oscillant"],
    ["Crémaster", "Rétractile", "Normal"],
    "Variante physiologique",
    "Testicule oscillant : abaissable dans la bourse où il reste ; pas de traitement, surveillance. Cryptorchidie vraie : non abaissable ou remonte ; orchidopexie entre 6 et 18 mois.",
    SFCP, saisie=unique("+Testicule oscillant", "Cryptorchidie vraie", "Anorchidie", "Testicule ectopique périnéal")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("scrot-z-hy1", "050-08", "signes", "Hydrocèle ou kyste du cordon", "sort", 5,
    "Hydrocèle vaginale ou kyste du cordon ?",
    ["Hydrocèle : testicule non palpable dans l’épanchement ; kyste : au-dessus du testicule palpable"],
    ["Position", "Gonade", "Trajet"],
    "Différencier",
    "L’hydrocèle vaginale entoure le testicule, souvent non palpable au sein de l’épanchement ; le kyste du cordon est une collection enkystée sur le trajet du canal péritonéo-vaginal, au-dessus du testicule qui reste palpable. Les deux sont transilluminables.",
    AFU, saisie=tri("Hydrocèle vaginale", "Kyste du cordon",
                    a=("Testicule difficile à palper", "Épanchement entourant le testicule"),
                    b=("Masse au-dessus du testicule", "Testicule palpable séparément", "Masse sur le trajet du cordon"))))
C(Carte("scrot-z-hy2", "050-08", "prises-en-charge", "Hydrocèle du nourrisson", "truefalse", 5,
    "Hydrocèle du nourrisson : vrai ou faux ?",
    ["Vrai"],
    ["Canal", "Âge", "Voie"],
    "Évolution",
    "L’hydrocèle communicante du nourrisson (persistance du canal péritonéo-vaginal) régresse spontanément dans la majorité des cas ; on surveille jusqu’à 2 ans environ, puis cure chirurgicale par voie inguinale si persistance.",
    SFCP, saisie=vrai_faux("V Elle régresse spontanément le plus souvent | Elle impose une chirurgie dès le diagnostic",
                           "V Elle est liée à la persistance du canal péritonéo-vaginal | Elle est liée à une tumeur testiculaire",
                           "V La chirurgie se fait par voie inguinale | La chirurgie se fait par voie scrotale chez l’enfant")))
C(Carte("scrot-z-hy3", "050-08", "imagerie", "Hydrocèle de l’adulte", "single", 5,
    "Hydrocèle récente de l’adulte, testicule non palpable : examen à demander ?",
    ["Échographie scrotale"],
    ["Ultrasons", "Tumeur", "Contenu"],
    "Bilan",
    "Chez l’adulte, une hydrocèle récente empêchant de palper le testicule impose une échographie scrotale pour éliminer une tumeur testiculaire ou une orchi-épididymite sous-jacente.",
    AFU, saisie=unique("+Échographie scrotale", "Scanner cérébral", "Spermogramme isolé", "Urétrocystographie rétrograde")))
C(Carte("scrot-z-oe1", "050-04", "signes", "Orchi-épididymite ou torsion", "truefalse", 5,
    "Examen d’une orchi-épididymite : vrai ou faux ?",
    ["Vrai"],
    ["Crémaster", "Élévation", "Enfant"],
    "Différentiel",
    "Arguments pour l’orchi-épididymite : installation progressive, fièvre, contexte d’infection urinaire, épididyme augmenté de volume, réflexe crémastérien conservé, soulever la bourse soulage (signe de Prehn). Elle est rare chez l’enfant prépubère, chez qui toute bourse aiguë est une torsion jusqu’à preuve du contraire.",
    AFU, saisie=vrai_faux("V Le réflexe crémastérien est conservé | Le réflexe crémastérien est aboli",
                          "V Soulever la bourse soulage | Soulever la bourse aggrave la douleur",
                          "V Elle est rare chez l’enfant prépubère | Elle est la première cause de bourse aiguë de l’enfant")))
C(Carte("scrot-z-oe2", "050-04", "biologie", "Bilan microbiologique", "multi", 5,
    "Orchi-épididymite : examens microbiologiques ?",
    ["ECBU", "PCR Chlamydia et gonocoque", "Hémocultures si fièvre élevée"],
    ["Urine", "IST", "Sang"],
    "Bilan",
    "Bilan : ECBU, PCR Chlamydia trachomatis et gonocoque sur premier jet d’urine (sujet jeune), hémocultures si fièvre élevée ; échographie si doute avec une torsion ou un abcès.",
    SPILF, saisie=multiple("+ECBU", "+PCR Chlamydia et gonocoque", "+Hémocultures si fièvre élevée", "Biopsie testiculaire", "Spermoculture de première intention")))
C(Carte("scrot-z-ur1", "050-02", "maladies", "Trois urgences", "match", 5,
    "Associez l’urgence génitale à son risque.",
    ["Torsion du cordon : ischémie testiculaire", "Gangrène de Fournier : choc septique", "Paraphimosis : nécrose du gland"],
    ["Rotation", "Fasciite", "Prépuce"],
    "Urgences",
    "Trois urgences : torsion du cordon (ischémie testiculaire, viabilité élevée avant 6 h puis chute rapide ; aucune imagerie ne doit retarder l’exploration), fasciite nécrosante des organes génitaux externes (gangrène de Fournier), paraphimosis (réduction en urgence pour éviter la nécrose du gland).",
    AFU, saisie=appariement(("Torsion du cordon spermatique", "Ischémie testiculaire"), ("Gangrène de Fournier", "Sepsis grave"), ("Paraphimosis", "Nécrose du gland"))))
C(Carte("scrot-z-ur2", "050-02", "prises-en-charge", "Gangrène de Fournier", "single", 5,
    "Fasciite nécrosante du périnée : traitement ?",
    ["Débridement chirurgical et antibiotiques"],
    ["Bloc", "Nécrose", "Large spectre"],
    "Urgence",
    "La gangrène de Fournier impose réanimation, antibiothérapie à large spectre et débridement chirurgical large en urgence, répété si besoin.",
    SPILF, saisie=unique("+Débridement chirurgical et antibiotiques", "Antibiotique oral à domicile isolé", "Surveillance clinique simple pendant les 48 premières heures", "Pommade antiseptique locale isolée")))
C(Carte("scrot-z-tt1", "050-06", "medicaments", "Selon le contexte", "match", 5,
    "Associez le contexte d’orchi-épididymite au traitement.",
    ["Sujet jeune, contexte sexuel : ceftriaxone et doxycycline", "Plus de 35 ans sans contexte sexuel : traitement d’infection urinaire masculine"],
    ["IST", "Entérobactéries", "Âge"],
    "Antibiothérapie",
    "Orchi-épididymite probablement sexuelle : ceftriaxone IM dose unique associée à la doxycycline 100 mg deux fois par jour pendant 10 jours, dépistage des IST et traitement du partenaire. Sans contexte sexuel chez l’homme de plus de 35 ans : traitement d’une infection urinaire (fluoroquinolone ou C3G injectable, 10 jours au total, SPILF 2026).",
    SPILF, saisie=appariement(("Homme jeune, partenaire récent", "Ceftriaxone et doxycycline"), ("Homme de 70 ans, infection urinaire", "Fluoroquinolone ou C3G injectable"), ("Partenaire sexuel", "Dépistage et traitement"))))
C(Carte("scrot-z-tt2", "050-06", "prises-en-charge", "Mesures associées", "multi", 4,
    "Orchi-épididymite : mesures associées ?",
    ["Repos", "Suspensoir", "Antalgiques"],
    ["Lit", "Soutien", "Douleur"],
    "Symptomatique",
    "Mesures associées : repos, suspensoir ou slip serré, antalgiques et anti-inflammatoires, dépistage des IST et traitement des partenaires si contexte sexuel.",
    SPILF, saisie=multiple("+Repos", "+Suspensoir", "+Antalgiques", "Massage du testicule", "Bain chaud prolongé")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("scrot-u-crypt1", "050-10", "signes", "Testicule non descendu", "single", 5,
    "Testicule oscillant : conduite à tenir ?",
    ["Surveillance jusqu’à la puberté"],
    ["Rétractile", "Ascension", "Crémaster"],
    "Suivi",
    "Le testicule oscillant (rétractile) s’abaisse et reste au fond de la bourse : variante physiologique à surveiller (risque d’ascension secondaire). La cryptorchidie est un testicule arrêté sur le trajet de migration, avec bourse souvent hypoplasique du côté atteint ; associée à un hypospade, elle impose la recherche d’un trouble du développement sexuel.",
    SFCP, saisie=unique("+Surveillance jusqu’à la puberté", "Orchidopexie avant l’âge de 1 an", "Échographie mensuelle", "Hormonothérapie par hCG")))
C(Carte("scrot-u-crypt2", "050-10", "signes", "Cryptorchidie et hypospade", "truefalse", 5,
    "Testicule non descendu : vrai ou faux ?",
    ["Bourse hypoplasique, bilan si hypospade"],
    ["Migration", "Trajet", "Palpation"],
    "Cryptorchidie",
    "Cryptorchidie : testicule arrêté sur le trajet de migration, bourse hypoplasique du côté atteint ; associée à un hypospade, elle impose la même démarche qu’une ambiguïté sexuelle (caryotype, bilan hormonal).",
    AFU, saisie=vrai_faux("V La bourse est souvent hypoplasique du côté atteint | La bourse est augmentée de volume du côté atteint",
                          "V Le testicule oscillant peut remonter secondairement | Le testicule oscillant ne remonte pas",
                          "V Un hypospade associé impose un bilan | Un hypospade associé est sans conséquence")))
C(Carte("scrot-u-phim1", "050-13", "maladies", "Paraphimosis", "single", 5,
    "Gland œdématié étranglé par le prépuce resté décalotté après un sondage : diagnostic ?",
    ["Paraphimosis"],
    ["Anneau", "Décalottage", "Nécrose"],
    "Urgence",
    "Le paraphimosis est l’étranglement du gland par un anneau préputial trop étroit resté en position décalottée (souvent après un décalottage forcé ou un sondage urinaire non recalotté) : risque de nécrose, réduction manuelle en urgence. Le phimosis est un anneau préputial trop étroit empêchant le décalottage.",
    AFU, saisie=unique("+Paraphimosis", "Phimosis serré", "Balanoposthite", "Hypospade")))
C(Carte("scrot-u-phim2", "050-13", "maladies", "Phimosis", "match", 5,
    "Associe chaque anomalie préputiale à sa définition.",
    ["Phimosis : décalottage impossible ; paraphimosis : étranglement"],
    ["Anneau", "Rétraction", "Inflammation"],
    "Définitions",
    "Phimosis : anneau préputial trop étroit empêchant le décalottage. Paraphimosis : étranglement du gland par l’anneau resté décalotté. Balanoposthite : infection du gland et du prépuce.",
    AFU, saisie=appariement(("Phimosis", "Décalottage impossible"), ("Paraphimosis", "Gland étranglé décalotté"), ("Balanoposthite", "Infection du gland et du prépuce"))))

# --- couverture 2026-12 (vague 10) ---
C(Carte("scrot-f-phi1", "050-17", "signes", "Phimosis : lichen", "single", 6,
    "Phimosis de l’adulte avec anneau préputial blanchâtre, scléreux : cause ?",
    ["Lichen scléreux"],
    ["Cicatriciel", "Blanc nacré"],
    "Étiologie",
    "Phimosis : prépuce recouvrant le gland avec orifice étroit, non rétractable ; chez l’adulte, aspect blanchâtre cicatriciel évocateur de lichen scléreux (biopsie si doute). Paraphimosis : anneau préputial serré en arrière du gland avec bourrelet œdémateux « en bouée » : réduction urgente.",
    AFU, saisie=unique("+Lichen scléreux", "Balanite à Candida albicans", "Psoriasis génital", "Herpès génital")))
C(Carte("scrot-f-para1", "050-17", "complications", "Paraphimosis : risque", "single", 6,
    "Paraphimosis non réduit : complication redoutée ?",
    ["Nécrose du gland"],
    ["Garrot", "Ischémie"],
    "Urgence",
    "Paraphimosis : prépuce décalotté bloqué en arrière du gland formant un bourrelet œdémateux en « bouée » ; risque d’ischémie et de nécrose du gland ; réduction manuelle urgente, sinon incision du collet sous anesthésie.",
    AFU, saisie=unique("+Nécrose du gland", "Rétention aiguë d’urine", "Torsion du testicule", "Hydrocèle réactionnelle")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("scrot-b-tor1", "050-15", "maladies", "Bourse aiguë de l’enfant", "single", 4,
    "Bourse aiguë douloureuse chez un adolescent : diagnostic à retenir ?",
    ["Torsion du cordon"],
    ["Urgence", "Exploration"],
    "Principe",
    "Toute bourse aiguë de l’enfant est une torsion jusqu’à preuve du contraire : exploration chirurgicale en urgence, c’est l’exploration chirurgicale qui tranche ; l’échographie ne doit pas la retarder. La torsion d’hydatide touche l’enfant prépubère : douleur localisée au pôle supérieur, parfois « point bleu » visible par transparence ; traitement symptomatique si le diagnostic est certain.",
    AFU, saisie=unique("+Torsion du cordon", "Orchi-épididymite", "Torsion d’hydatide", "Hernie inguinale")))
C(Carte("scrot-b-gen1", "050-01", "maladies", "Masse testiculaire de l’adulte jeune", "single", 4,
    "Homme jeune, masse testiculaire indolore : diagnostic à évoquer d’abord ?",
    ["Tumeur du testicule"],
    ["Germinale", "Masse non séparable"],
    "Âge",
    "Pathologies génito-scrotales : deux situations : chez l’enfant, torsion du cordon jusqu’à preuve du contraire ; chez l’adulte jeune, tumeur du testicule à évoquer systématiquement ; recherche d’une masse séparable (épididyme, kyste) ou non du testicule, transillumination (hydrocèle), touchers pelviens chez l’adulte (prostatite associée à une orchi-épididymite).",
    AFU, saisie=unique("+Tumeur du testicule", "Kyste de l’épididyme", "Hydrocèle vaginale", "Varicocèle gauche")))
C(Carte("scrot-b-gen2", "050-01", "signes", "Orchi-épididymite", "single", 5,
    "Orchi-épididymite de l’adulte : examen associé ?",
    ["Toucher rectal"],
    ["Prostatite", "Pelvien"],
    "Examen",
    "Toucher rectal à la recherche d’une prostatite associée.",
    AFU, saisie=unique("+Toucher rectal", "Fond d’œil", "Examen des aires axillaires", "Otoscopie")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("scrot-n-cry1", "050-12", "prises-en-charge", "Âge de l’orchidopexie", "single", 4,
    "Cryptorchidie : âge de l’abaissement chirurgical ?",
    ["6 à 12 mois"],
    ["Fertilité", "Nourrisson"],
    "Âge",
    "Une descente spontanée reste possible jusqu’à 6 mois ; orchidopexie entre 6 et 12 mois (avant 18 mois) pour préserver la fertilité et faciliter la surveillance ; cure du canal péritonéo-vaginal perméable. Le risque de tumeur germinale du testicule (multiplié par 3 à 5) reste augmenté malgré l’abaissement : apprendre l’autopalpation à l’adolescence.",
    AFU, saisie=unique("+6 à 12 mois", "À la naissance", "À la puberté", "Après 5 ans")))
C(Carte("scrot-n-cry2", "050-12", "prises-en-charge", "Cancer et cryptorchidie", "single", 4,
    "Testicule abaissé pour cryptorchidie : risque de cancer ?",
    ["Reste augmenté"],
    ["Germinale", "Autopalpation"],
    "Risque",
    "Le risque de tumeur germinale reste multiplié par 3 à 5 malgré l’abaissement ; l’orchidopexie facilite la surveillance (autopalpation à l’adolescence).",
    AFU, saisie=unique("+Reste augmenté", "Redevient normal", "Disparaît", "Est divisé par deux")))
C(Carte("scrot-n-cry3", "050-12", "prises-en-charge", "Descente spontanée", "single", 5,
    "Testicule non descendu à la naissance : jusqu’à quand attendre ?",
    ["6 mois"],
    ["Spontanée", "Surveillance"],
    "Délai",
    "La descente spontanée reste possible jusqu’à 6 mois ; au-delà, avis chirurgical pour orchidopexie.",
    SFCP, saisie=unique("+6 mois", "1 mois", "3 ans", "6 ans")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("prep-m-ph1", "050-14", "maladies", "Phimosis de l’adulte", "single", 5,
    "Phimosis acquis de l’adulte : cause classique ?",
    ["Lichen scléreux"],
    ["Cicatriciel", "Blanc"],
    "Cause",
    "Phimosis cicatriciel acquis de l’adulte : lichen scléreux, à traiter par dermocorticoïde fort ou posthectomie.",
    AFU, saisie=unique("+Lichen scléreux", "Psoriasis", "Eczéma de contact", "Herpès")))
C(Carte("hydr-m-img1", "050-09", "imagerie", "Échographie et hydrocèle", "single", 5,
    "Hydrocèle de l’adulte : échographie pour ?",
    ["Cause secondaire"],
    ["Testicule", "Tumeur"],
    "Indication",
    "Le diagnostic d’hydrocèle est clinique (transillumination) ; l’échographie est indiquée pour éliminer une cause secondaire (tumeur testiculaire, orchi-épididymite) chez l’adulte ou si le testicule n’est pas palpable.",
    AFU, saisie=unique("+Cause secondaire", "Confirmer le liquide", "Mesurer le volume", "Préparer la ponction")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("scrot-o-tor1", "050-07", "prises-en-charge", "Torsion du cordon spermatique", "multiple", 3,
    "Suspicion de torsion testiculaire : conduite ?",
    ["Exploration chirurgicale immédiate", "Orchidopexie bilatérale"],
    ["Six heures", "Ischémie"],
    "Urgence",
    "Torsion suspectée : exploration chirurgicale en urgence sans attendre d’imagerie (viabilité menacée après ≈ 6 h), détorsion, orchidopexie bilatérale (ou orchidectomie si nécrose avec fixation controlatérale).",
    AFU, saisie=multiple("+Exploration chirurgicale immédiate", "+Orchidopexie bilatérale", "Échographie Doppler préalable", "Antalgiques et réévaluation à 24 h", "Antibiothérapie probabiliste")))
C(Carte("scrot-o-phi1", "050-07", "medicaments", "Phimosis de l’enfant", "unique", 3,
    "Phimosis pathologique de l’enfant : traitement de première intention ?",
    ["Dermocorticoïde 4 à 8 semaines"],
    ["Prépuce", "Décalottage"],
    "Phimosis",
    "Phimosis physiologique jusqu’à ≈ 3-5 ans. Phimosis pathologique : dermocorticoïde local quotidien 4 à 8 semaines ; circoncision ou plastie si échec ou balanite xérotique. Décalottage forcé à proscrire.",
    AFU, saisie=unique("+Dermocorticoïde 4 à 8 semaines", "Décalottage forcé en consultation", "Circoncision immédiate", "Antibiotique oral 10 jours")))
C(Carte("scrot-o-cry1", "050-11", "imagerie", "Cryptorchidie et imagerie", "unique", 3,
    "Testicule non descendu : place de l’échographie ?",
    ["Non indiquée en routine"],
    ["Palpation", "Cryptorchidie"],
    "Cryptorchidie",
    "Le diagnostic est clinique ; l’échographie n’est pas recommandée en routine (ne change pas la conduite). Orchidopexie avant 18 mois ; testicules non palpables bilatéraux : bilan hormonal et caryotype en urgence néonatale.",
    HAS, saisie=unique("+Non indiquée en routine", "Recommandée dès la naissance", "IRM préopératoire", "Scanner abdominal")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("scrot-p-orc2", "050-06", "medicaments", "Orchi-épididymite d’origine IST", "unique", 4,
    "Orchi-épididymite du sujet jeune, contexte d’IST : traitement ?",
    ["Ceftriaxone et doxycycline"],
    ["Bourse", "IST"],
    "Antibiothérapie",
    "Chez le sujet jeune avec suspicion d’IST : ceftriaxone (gonocoque) et doxycycline (Chlamydia), traitement du partenaire ; chez le sujet plus âgé d’origine urinaire : fluoroquinolone adaptée à l’antibiogramme.",
    SPILF, saisie=unique("+Ceftriaxone et doxycycline", "Amoxicilline orale", "Fosfomycine monodose", "Métronidazole oral")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("scrot-n2-urg1", "050-02", "prises-en-charge", "Urgences génitales masculines", "match", 3,
    "Urgence génitale et geste : appariez.",
    ["Appariement"],
    ["Bourse", "Urgence"],
    "Trois urgences",
    "Torsion du testicule : exploration chirurgicale immédiate, aucune imagerie ne doit la retarder (viabilité élevée avant 6 h puis chute rapidement). Fasciite nécrosante des organes génitaux externes (Fournier) : débridement chirurgical et antibiothérapie à large spectre, pronostic vital. Paraphimosis : réduction manuelle urgente.",
    AFU, saisie=appariement(("Torsion du testicule", "Exploration chirurgicale"), ("Gangrène de Fournier", "Débridement et antibiotiques"), ("Paraphimosis", "Réduction manuelle"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("scrot-q2-phi1", "050-17", "signes", "Phimosis ou paraphimosis", "match", 2,
    "Aspect du prépuce et diagnostic : appariez.",
    ["Appariement"],
    ["Prépuce", "Gland"],
    "Aspect",
    "Phimosis : prépuce recouvrant le gland avec un orifice préputial étroit (physiologique chez le petit, pathologique si cicatriciel : balanite xérotique oblitérante). Paraphimosis : prépuce décalotté bloqué en arrière du gland avec bourrelet œdémateux « en bouée » : réduction manuelle urgente, sinon incision du collet sous anesthésie.",
    AFU, saisie=appariement(("Orifice préputial étroit", "Phimosis"), ("Bourrelet en bouée", "Paraphimosis"), ("Gland rouge et suintant", "Balanite"))))
C(Carte("scrot-q2-epi1", "050-04", "signes", "Orchi-épididymite", "multiple", 3,
    "Arguments en faveur d’une orchi-épididymite ?",
    ["Fièvre", "Épididyme augmenté de volume", "Contexte d’infection urinaire", "Début progressif"],
    ["Bourse", "Urologie"],
    "Diagnostic",
    "Douleur scrotale d’installation progressive, fièvre, épididyme augmenté de volume, signes urinaires. Sujet jeune : Chlamydia et Neisseria gonorrhoeae (PCR sur premier jet d’urine). Chez l’enfant et l’adolescent, toute bourse aiguë est une torsion jusqu’à preuve du contraire ; échographie si doute.",
    AFU, saisie=multiple("+Fièvre", "+Épididyme augmenté de volume", "+Contexte d’infection urinaire", "+Début progressif", "Testicule ascensionné horizontal", "Abolition du réflexe crémastérien")))
C(Carte("scrot-q2-cry1", "050-10", "signes", "Testicule non descendu", "truefalse", 3,
    "Testicule oscillant ou cryptorchide : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bourse", "Migration"],
    "Cryptorchidie",
    "Cryptorchidie : testicule arrêté sur le trajet de migration. Testicule oscillant : variante physiologique à surveiller (risque d’ascension secondaire). Examen au calme, mains réchauffées. Cryptorchidie bilatérale non palpable ou associée à un hypospadias : même démarche qu’une ambiguïté sexuelle (trouble du développement sexuel).",
    SFCP, saisie=vrai_faux("V Testicule oscillant : surveillance | Testicule oscillant : chirurgie urgente", "V Bilatéral non palpable : bilan du développement sexuel | Bilatéral non palpable : simple surveillance", "V Examen au calme | Examen debout pendant les pleurs")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("scrot-s2-phi1", "050-13", "signes", "Phimosis et paraphimosis", "match", 2,
    "Associer chaque situation préputiale à sa description.",
    ["Appariement"],
    ["Verge", "Urologie"],
    "Prépuce",
    "Phimosis : anneau préputial trop étroit empêchant le décalottage (physiologique chez le petit garçon, sinon lichen scléreux). Paraphimosis : anneau préputial bloqué en arrière du gland, souvent après un décalottage forcé ou un sondage urinaire non recalotté, œdème et risque de nécrose : réduction en urgence. Balanoposthite : inflammation avec écoulement purulent.",
    AFU, saisie=appariement(("Phimosis", "Décalottage impossible"), ("Paraphimosis", "Anneau bloqué derrière le gland"), ("Balanoposthite", "Écoulement purulent"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("scrot-u2-bou1", "050-01", "signes", "Bourse aiguë de l’enfant", "unique", 2,
    "Adolescent, douleur scrotale brutale : diagnostic à retenir d’abord ?",
    ["Torsion du cordon spermatique"],
    ["Testicule", "Urgence"],
    "Jusqu’à preuve du contraire",
    "Bourse aiguë de l’enfant : torsion du cordon spermatique jusqu’à preuve du contraire, exploration chirurgicale sans délai (pas d’échographie retardant le geste). Bourse augmentée de volume non douloureuse : recherche d’une masse séparable du testicule (kyste, hydrocèle) ou testiculaire (tumeur : échographie, marqueurs), recherche d’adénopathies.",
    AFU, saisie=unique("+Torsion du cordon spermatique", "Orchi-épididymite", "Torsion d’hydatide", "Hernie inguinale étranglée du garçon")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("scrot-x2-cry1", "050-12", "prises-en-charge", "Cryptorchidie", "truefalse", 2,
    "Cryptorchidie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Testicule", "Enfant"],
    "Pronostic",
    "Orchidopexie avant 18 mois (avec cure du canal péritonéo-vaginal perméable). Le risque de tumeur germinale reste multiplié par 3 à 5 malgré l’abaissement ; l’orchidopexie facilite la surveillance : apprendre l’autopalpation à l’adolescence.",
    SFCP, saisie=vrai_faux("V Risque tumoral persistant après abaissement | Risque tumoral annulé par l’abaissement", "V Autopalpation à apprendre | Autopalpation inutile après chirurgie", "V Chirurgie avant 18 mois | Chirurgie après la puberté")))
C(Carte("scrot-x2-hyd1", "050-09", "imagerie", "Imagerie d’une hydrocèle", "unique", 2,
    "Hydrocèle typique transilluminable de l’enfant : imagerie ?",
    ["Aucune en règle"],
    ["Bourse", "Enfant"],
    "Clinique",
    "Le diagnostic d’hydrocèle est clinique (masse liquidienne transilluminable). Échographie seulement si testicule non palpable, doute avec une hernie, contexte d’orchi-épididymite ou de traumatisme.",
    SFCP, saisie=unique("+Aucune en règle", "Échographie de principe", "IRM scrotale", "Scanner abdominopelvien")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("scrot-z2-oe1", "050-06", "prises-en-charge", "Mesures associées dans l’orchi-épididymite", "multiple", 2,
    "Orchi-épididymite : mesures associées à l’antibiothérapie ?",
    ["Suspensoir", "Traitement du partenaire", "Antalgiques"],
    ["Testicule", "Infection"],
    "Mesures",
    "Mesures associées : repos, suspensoir, antalgiques, anti-inflammatoires ; dépistage des IST et traitement du partenaire chez le sujet jeune ; rechercher une cause urologique (obstacle, prostatite) chez le sujet âgé ; échographie si doute avec torsion ou abcès.",
    AFU, saisie=multiple("+Suspensoir", "+Traitement du partenaire", "+Antalgiques", "Ponction testiculaire de routine", "Orchidectomie")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("scrot-b3-bal1", "050-13", "prises-en-charge", "Balanoposthite : traitement", "unique", 2,
    "Balanoposthite candidosique : traitement ?",
    ["Antifongique local"],
    ["Gland", "Prépuce"],
    "Traitement",
    "Phimosis : décalottage impossible, physiologique chez le petit garçon, sinon lichen scléreux. Paraphimosis : prépuce décalotté bloqué (souvent après un décalottage forcé ou un sondage urinaire non recalotté), risque de nécrose. Balanoposthite : inflammation du gland et du prépuce ; candidose : antifongique local, toilette.",
    AFU, saisie=unique("+Antifongique local", "Circoncision en urgence", "Corticoïde oral", "Fluoroquinolone orale")))
C(Carte("scrot-b3-lic1", "050-17", "medicaments", "Lichen scléreux préputial", "unique", 2,
    "Phimosis par lichen scléreux : traitement de première intention ?",
    ["Corticoïde local fort"],
    ["Prépuce", "Scléreux"],
    "Traitement",
    "Phimosis acquis de l’adulte avec anneau préputial blanchâtre, parfois blanc nacré : lichen scléreux (balanite xérotique oblitérante), qui relève d’un dermocorticoïde fort, voire d’une posthectomie. Paraphimosis (bourrelet œdémateux en « collier ») : réduction manuelle urgente, sinon incision du collet sous anesthésie.",
    SFCP, saisie=unique("+Corticoïde local fort", "Antifongique local", "Antibiotique local en crème", "Œstrogène local")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("scrot-c3-para1", "050-14", "prises-en-charge", "Paraphimosis : réduction", "order", 2,
    "Paraphimosis : ordonnez la prise en charge.",
    ["Ordre"],
    ["Prépuce", "Urgence"],
    "Réduction",
    "Paraphimosis : antalgie (anesthésie locale), compression manuelle prolongée du gland pour réduire l’œdème, puis réduction manuelle en repoussant le gland tout en ramenant le prépuce ; incision du collet si échec ; plastie si phimosis sous-jacent à distance. Phimosis cicatriciel acquis de l’adulte : lichen scléreux.",
    AFU, saisie=ordre("Antalgie locale", "Compression de l’œdème", "Réduction manuelle", "Plastie différée")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("scrot-d3-tor1", "050-07", "prises-en-charge", "Torsion : orchidopexie", "multiple", 2,
    "Torsion du cordon : geste chirurgical ?",
    ["Détorsion", "Orchidopexie controlatérale", "Orchidopexie du côté atteint"],
    ["Testicule", "Urgence"],
    "Geste",
    "Torsion du cordon : exploration chirurgicale sans délai (viabilité menacée après ≈ 6 h), sans échographie retardant le geste ; détorsion, orchidopexie du côté atteint et orchidopexie controlatérale systématique dans le même temps, ou orchidectomie si nécrose avec fixation controlatérale ; une détorsion manuelle peut être tentée en attendant mais ne dispense pas de la chirurgie.",
    AFU, saisie=multiple("+Détorsion", "+Orchidopexie controlatérale", "+Orchidopexie du côté atteint", "Échographie doppler avant le bloc", "Attente de 24 heures")))
C(Carte("scrot-d3-four1", "050-07", "maladies", "Gangrène de Fournier", "multiple", 2,
    "Gangrène de Fournier : caractéristiques ?",
    ["Polymicrobienne", "Débridement chirurgical", "Terrain diabétique"],
    ["Périnée", "Nécrose"],
    "Caractéristiques",
    "La gangrène de Fournier est une fasciite nécrosante polymicrobienne du périnée et des organes génitaux externes (terrain : diabète, alcool, immunodépression) ; urgence : réanimation, antibiothérapie large, débridement chirurgical étendu répété.",
    AFU, saisie=multiple("+Polymicrobienne", "+Débridement chirurgical", "+Terrain diabétique", "Antibiothérapie orale exclusive", "Évolution toujours bénigne")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("scrot-e3-cryp1", "050-12", "prises-en-charge", "Cryptorchidie : principes", "truefalse", 2,
    "Cryptorchidie : âge de la chirurgie et risques, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Testicule", "Enfant"],
    "Cryptorchidie",
    "Cryptorchidie : testicule non descendu dans la bourse ; descente spontanée possible jusqu’à 6 mois ; orchidopexie recommandée entre 6 et 18 mois (avant 12 mois idéalement) pour préserver la fertilité et faciliter la surveillance ; le risque de cancer du testicule reste augmenté après abaissement (autopalpation) ; testicules non palpables bilatéraux : rechercher un trouble du développement sexuel.",
    AFU, saisie=vrai_faux("V Orchidopexie avant 18 mois | Orchidopexie à la puberté", "V Risque de cancer persistant après chirurgie | Risque de cancer supprimé par la chirurgie", "F Attente jusqu’à 5 ans | Attente au-delà de 6 mois inutile")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("scrot-f3-orch1", "050-06", "prises-en-charge", "Orchi-épididymite : partenaires", "multiple", 2,
    "Orchi-épididymite d’origine sexuelle : mesures associées ?",
    ["Dépistage VIH et syphilis", "Traitement des partenaires", "Rapports protégés"],
    ["Testicule", "IST"],
    "Mesures",
    "Orchi-épididymite : sujet jeune, contexte d’IST (Chlamydia, gonocoque) : ceftriaxone IM et doxycycline 10 jours, dépistage des autres IST (VIH, syphilis, hépatites), traitement et dépistage des partenaires, rapports protégés ; sujet âgé : entérobactéries (fluoroquinolone 14 jours ou plus), recherche d’un obstacle ; repos, suspensoir, antalgiques.",
    SPILF, saisie=multiple("+Dépistage VIH et syphilis", "+Traitement des partenaires", "+Rapports protégés", "Orchidectomie de principe", "Abstention de dépistage")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("scrot-g3-para1", "050-17", "prises-en-charge", "Paraphimosis : conduite", "unique", 2,
    "Paraphimosis : conduite immédiate ?",
    ["Réduction manuelle en urgence"],
    ["Prépuce", "Garçon"],
    "Conduite",
    "Paraphimosis : anneau préputial rétracté et serré en arrière du gland, œdème du gland ; réduction manuelle en urgence (compression de l’œdème puis remise en place du prépuce), sinon incision chirurgicale de l’anneau ; posthectomie à distance ; phimosis : dermocorticoïdes chez l’enfant.",
    AFU, saisie=unique("+Réduction manuelle en urgence", "Dermocorticoïde et réévaluation", "Antibiothérapie et surveillance", "Circoncision programmée à 3 mois")))
C(Carte("scrot-g3-tor1", "050-15", "prises-en-charge", "Torsion du cordon : délai", "unique", 2,
    "Torsion du cordon : délai au-delà duquel la viabilité testiculaire chute ?",
    ["6 heures"],
    ["Bourse", "Urgence"],
    "Délai",
    "Torsion du cordon spermatique : urgence chirurgicale (exploration, détorsion et orchidopexie bilatérale) sans examen complémentaire retardant la chirurgie ; viabilité ≈ 100 % avant 6 h, chute ensuite, faible après 12-24 h ; échographie-doppler seulement si doute et sans retarder.",
    SFCP, saisie=unique("+6 heures", "24 heures", "48 heures", "30 minutes")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("scrot-h3-phim1", "050-13", "maladies", "Phimosis et paraphimosis", "match", 2,
    "Associer chaque anomalie préputiale à sa définition",
    ["Appariement"],
    ["Verge", "Enfant"],
    "Définitions",
    "Phimosis : anneau préputial trop étroit empêchant le décalottage, physiologique chez le petit garçon, sinon lichen scléreux ; paraphimosis : anneau préputial bloqué en arrière du gland, souvent après un décalottage forcé ou un sondage urinaire non recalotté, risque de nécrose ; balanoposthite : infection préputiale, antibiotique si cellulite.",
    AFU, saisie=appariement(("Phimosis", "Décalottage impossible"), ("Paraphimosis", "Anneau bloqué en arrière du gland"), ("Balanoposthite", "Infection du prépuce et du gland"))))
C(Carte("scrot-h3-para1", "050-13", "etiologies", "Paraphimosis : causes", "multiple", 2,
    "Paraphimosis : circonstances favorisantes ?",
    ["Décalottage forcé", "Sondage urinaire non recalotté"],
    ["Verge", "Sonde"],
    "Causes",
    "Paraphimosis : souvent après un décalottage forcé ou un sondage urinaire non recalotté ; risque de nécrose du gland ; réduction manuelle urgente.",
    AFU, saisie=multiple("+Décalottage forcé", "+Sondage urinaire non recalotté", "Circoncision récente", "Varicocèle gauche")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("scrot-i3-bour1", "050-01", "prises-en-charge", "Bourse aiguë de l’enfant", "truefalse", 2,
    "Grosse bourse aiguë de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Testicule", "Enfant"],
    "Torsion",
    "Bourse aiguë de l’enfant : torsion du cordon jusqu’à preuve du contraire, exploration chirurgicale sans délai, pas d’échographie retardant le geste ; chez l’adulte : orchi-épididymite (toucher rectal à la recherche d’une prostatite associée) ; tumeur du testicule à évoquer systématiquement chez l’adulte jeune devant une masse.",
    AFU, saisie=vrai_faux("V Torsion jusqu’à preuve du contraire | Orchite jusqu’à preuve du contraire", "V Exploration chirurgicale sans délai | Exploration après échographie programmée", "F Échographie avant la chirurgie | Pas d’échographie retardant le geste")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("scrot-j3-hyd1", "050-09", "imagerie", "Hydrocèle : imagerie", "truefalse", 2,
    "Hydrocèle et échographie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Testicule", "Bourse"],
    "Hydrocèle",
    "Le diagnostic d’hydrocèle est clinique : masse liquidienne transilluminable ; une hydrocèle typique communicante du nourrisson ne nécessite pas d’imagerie ; l’échographie scrotale est indiquée si le testicule n’est pas palpable, en contexte d’orchi-épididymite, de traumatisme ou de suspicion de tumeur (hydrocèle réactionnelle).",
    AFU, saisie=vrai_faux("V Diagnostic clinique par transillumination | Diagnostic d’abord échographique", "V Échographie si testicule non palpable | Échographie inutile si testicule non palpable", "F Échographie nécessaire pour une hydrocèle communicante typique | Pas d’imagerie pour une hydrocèle communicante typique")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("scrot-k3-crypt1", "050-10", "signes", "Testicule non descendu : diagnostic", "truefalse", 3,
    "Bourse vide à l’examen du garçon, conduite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Testicule", "Bourse"],
    "Cryptorchidie",
    "La cryptorchidie est un testicule arrêté sur le trajet de migration ; le testicule oscillant (abaissable, remonte au réflexe crémastérien) est une variante physiologique à surveiller (risque d’ascension secondaire) ; examen avec mains chaudes, en position assise ou accroupie ; des testicules non palpables bilatéralement chez un nouveau-né imposent d’éliminer en urgence une différence du développement génital, notamment une fille 46,XX virilisée par hyperplasie congénitale des surrénales : même démarche qu’une ambiguïté sexuelle.",
    AFU, saisie=vrai_faux("V Testicule oscillant : variante à surveiller | Testicule oscillant : chirurgie urgente", "V Examen avec mains chaudes | Examen avec mains froides", "F Non palpables bilatéraux : simple surveillance | Non palpables bilatéraux : bilan urgent")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("scrot-l3-hyd1", "050-15", "signes", "Torsion d’hydatide vs cordon", "truefalse", 2,
    "Torsion d’hydatide et torsion du cordon : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Testicule", "Enfant"],
    "Hydatide",
    "Toute bourse aiguë de l’enfant est une torsion du cordon jusqu’à preuve du contraire : douleur scrotale brutale, exploration chirurgicale sans examen complémentaire retardant la chirurgie (viabilité faible après 12-24 h) ; la torsion d’hydatide touche l’enfant prépubère : douleur localisée au pôle supérieur, parfois « point bleu » visible par transparence ; traitement symptomatique si le diagnostic est certain.",
    AFU, saisie=vrai_faux("V Hydatide : douleur au pôle supérieur | Hydatide : douleur diffuse du testicule", "V Hydatide : point bleu visible | Hydatide : testicule ascensionné horizontal", "F Cordon : écho-doppler avant la chirurgie | Cordon : chirurgie sans examen retardant")))
C(Carte("scrot-l3-phi1", "050-17", "signes", "Phimosis et paraphimosis", "truefalse", 2,
    "Phimosis et paraphimosis : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Prépuce", "Gland"],
    "Prépuce",
    "Phimosis : prépuce recouvrant entièrement le gland avec un orifice étroit ; phimosis acquis de l’adulte avec anneau préputial blanchâtre scléreux : balanite xérotique oblitérante (lichen scléreux) ; paraphimosis : anneau préputial serré en arrière du gland décalotté bloqué avec bourrelet œdémateux « en bouée » ; urgence : réduction manuelle après compression, sinon incision chirurgicale de l’anneau sous anesthésie.",
    AFU, saisie=vrai_faux("V Paraphimosis : bourrelet œdémateux en bouée | Paraphimosis : prépuce non décalottable", "V Anneau blanchâtre : lichen scléreux | Anneau blanchâtre : candidose", "F Paraphimosis : simple surveillance | Paraphimosis : réduction en urgence")))
C(Carte("scrot-l3-oe1", "050-06", "prises-en-charge", "Orchi-épididymite : prise en charge", "truefalse", 2,
    "Orchi-épididymite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Testicule", "Infection"],
    "Orchi-épididymite",
    "Orchi-épididymite d’origine sexuelle (homme jeune) : ceftriaxone IM dose unique associée à la doxycycline 100 mg deux fois par jour pendant 10 jours, dépistage des IST et traitement du partenaire ; sans contexte sexuel chez l’homme de plus de 35 ans : origine urinaire, fluoroquinolone adaptée à l’antibiogramme (ou C3G parentérale si signes de gravité), rechercher une cause urologique ; échographie si doute avec torsion ; mesures associées : repos, suspensoir ou slip serré, antalgiques.",
    AFU, saisie=vrai_faux("V IST : ceftriaxone et doxycycline | IST : amoxicilline", "V Échographie si doute avec torsion | Échographie avant l’antibiotique", "F Après 35 ans sans contexte sexuel : origine IST | Après 35 ans sans contexte sexuel : origine urinaire")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("scrot-t3-tor1", "050-02", "prises-en-charge", "Torsion du cordon : conduite", "truefalse", 2,
    "Torsion du cordon spermatique : prise en charge, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Testicule", "Urgence"],
    "Conduite",
    "Torsion du cordon spermatique : urgence chirurgicale, la viabilité testiculaire est bonne dans les premières heures puis chute rapidement après 6 heures ; aucune imagerie ne doit retarder l’exploration ; détorsion et orchidopexie bilatérale ; la fasciite nécrosante des organes génitaux externes impose chirurgie et antibiothérapie à large spectre.",
    AFU, saisie=vrai_faux("V Exploration chirurgicale sans attendre l’imagerie | Écho-Doppler requis avant la chirurgie", "V Viabilité qui chute après 6 heures | Viabilité préservée pendant 48 heures", "V Fixation du testicule controlatéral | Testicule controlatéral laissé sans fixation")))
C(Carte("scrot-t3-c3g1", "050-06", "medicaments", "Orchi-épididymite grave", "unique", 2,
    "Orchi-épididymite non liée aux IST, signes de gravité : antibiothérapie initiale ?",
    ["C3G parentérale"],
    ["Testicule", "Gravité"],
    "Antibiothérapie",
    "Orchi-épididymite : sujet jeune, contexte d’IST : ceftriaxone + doxycycline ; sinon, origine urinaire : fluoroquinolone adaptée à l’antibiogramme, ou C3G parentérale si signes de gravité ; mesures associées : repos, suspensoir, antalgiques ; rechercher une cause urologique, dépister et traiter le partenaire si IST.",
    SPILF, saisie=unique("+C3G parentérale", "Amoxicilline orale", "Doxycycline seule", "Fosfomycine monodose")))
C(Carte("scrot-t3-hyd1", "050-15", "prises-en-charge", "Torsion d’hydatide : traitement", "unique", 2,
    "Torsion d’hydatide certaine cliniquement : traitement ?",
    ["Symptomatique"],
    ["Garçon", "Bourse"],
    "Traitement",
    "La torsion d’hydatide touche l’enfant prépubère (douleur au pôle supérieur, point bleu) : traitement symptomatique si le diagnostic est certain ; en cas de doute avec une torsion du cordon (viabilité faible après 12-24 h), c’est l’exploration chirurgicale qui tranche.",
    AFU, saisie=unique("+Symptomatique", "Orchidectomie en urgence systématique", "Antibiothérapie probabiliste", "Détorsion manuelle")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-050-01", "050-04", "signes", "Bourses aiguës", "unique", 5,
    "Réflexe crémastérien aboli et testicule ascensionné : diagnostic ?",
    ["Torsion du cordon"],
    ["Douleur brutale", "Vomissements"],
    "Sémiologie",
    "Testicule rétracté, douleur non calmée par l’élévation et abolition du crémastérien : torsion jusqu’à preuve du contraire.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Torsion du cordon", "Orchi-épididymite", "Hydrocèle", "Varicocèle")))
C(Carte("v70-050-02", "050-11", "prises-en-charge", "Testicule non descendu", "unique", 5,
    "Testicule non descendu : âge idéal de l’orchidopexie ?",
    ["Vers 1 an"],
    ["Fertilité préservée", "Descente possible jusqu’à 6 mois"],
    "Repère",
    "Après 6 mois la descente spontanée est rare : chirurgie vers 1 an pour la fertilité et la surveillance du risque tumoral.",
    ("Société française de chirurgie pédiatrique · Collège", "https://www.chirpediatric.fr"), saisie=unique("+Vers 1 an", "Vers 3 mois", "Vers 6 ans", "Après la puberté")))
C(Carte("v70-050-03", "050-14", "prises-en-charge", "Prépuce", "unique", 4,
    "Phimosis physiologique : jusqu’à quel âge peut-on attendre sans traiter ?",
    ["Vers 5 à 7 ans"],
    ["Pas de décalottage forcé", "Absence d’infection"],
    "Repère",
    "Les adhérences sont physiologiques chez le petit garçon ; dermocorticoïde local si gêne, chirurgie en cas d’échec.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Vers 5 à 7 ans", "3 mois", "1 an", "6 mois")))
C(Carte("v70-050-04", "050-14", "medicaments", "Prépuce", "unique", 5,
    "Phimosis gênant de l’enfant : premier traitement ?",
    ["Dermocorticoïde"],
    ["Application locale quelques semaines", "Décalottage doux"],
    "Repère",
    "Un dermocorticoïde local de 4 à 8 semaines règle la majorité des phimosis ; la chirurgie vient ensuite.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Dermocorticoïde", "Circoncision", "Bains de bétadine", "Antifongique IV")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-050-05", "050-05", "biologie", "Orchiépididymite", "unique", 4,
    "Orchiépididymite du jeune adulte : quel prélèvement urinaire pour la PCR ?",
    ["Premier jet"],
    ["Chlamydia, gonocoque", "Sans miction depuis 2 h"],
    "Exploration",
    "PCR sur premier jet ; ECBU sur milieu de jet.",
    ("SPILF · Infections sexuellement transmissibles et orchi-épididymites", "https://www.infectiologie.com"), saisie=unique("+Premier jet", "Milieu de jet", "Dernier jet", "Urines de 24 h")))
C(Carte("v70-050-06", "050-08", "signes", "Grosse bourse", "unique", 4,
    "Hydrocèle : quel test simple au lit du patient ?",
    ["Transillumination"],
    ["Lampe", "Liquide clair"],
    "Exploration",
    "Lumière qui traverse : contenu liquidien.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Transillumination", "Signe de Prehn", "Test à la toux", "Réflexe crémastérien")))
C(Carte("v70-050-07", "050-16", "imagerie", "Bourse aiguë", "unique", 4,
    "Doppler normal mais forte suspicion de torsion : que faire ?",
    ["Opérer sans attendre"],
    ["Faux négatifs", "Torsion intermittente"],
    "Imagerie",
    "Un Doppler normal n’élimine pas la torsion.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Opérer sans attendre", "Refaire demain", "Antibiotiques et retour", "Scintigraphie")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-050-08", "050-02", "prises-en-charge", "Traumatisme scrotal", "unique", 6,
    "Traumatisme du testicule, albuginée rompue en échographie : quelle conduite ?",
    ["Exploration chirurgicale"],
    ["Hématocèle", "Douleur vive"],
    "Prise en charge",
    "L’évacuation de l’hématome et la suture de l’albuginée sauvent le testicule.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Exploration chirurgicale", "Suspensoir et repos", "Ponction de l’hématome", "Contrôle à 1 mois")))
C(Carte("v70-050-09", "050-04", "complications", "Orchite ourlienne", "unique", 5,
    "Oreillons après la puberté : quand l’orchite suit-elle la parotidite ?",
    ["4 à 8 jours après"],
    ["Unilatérale souvent", "Risque d’atrophie"],
    "Délai",
    "La stérilité est rare car l’atteinte est le plus souvent d’un seul côté.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+4 à 8 jours après", "Avant toute fièvre", "2 mois après", "1 an après")))
C(Carte("v70-050-10", "050-10", "maladies", "Testicule non descendu", "unique", 6,
    "Deux testicules non palpables et hypospade : que rechercher ?",
    ["Trouble du développement sexuel"],
    ["Nouveau-né", "Caryotype"],
    "Diagnostic",
    "L’association impose caryotype et bilan hormonal : hyperplasie des surrénales chez une fille virilisée.",
    ("Société française de chirurgie pédiatrique · Collège", "https://www.chirpediatric.fr"), saisie=unique("+Trouble du développement sexuel", "Hernie inguinale simple", "Phimosis serré", "Hydrocèle communicante")))
C(Carte("v70-050-11", "050-14", "etiologies", "Balanite", "unique", 4,
    "Balanite à Candida récidivante de l’adulte : quelle maladie chercher ?",
    ["Diabète"],
    ["Glande rouge, enduit blanc", "Phimosis acquis"],
    "Étiologie",
    "La glycosurie nourrit le Candida ; les gliflozines aussi en donnent.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Diabète", "Hypothyroïdie", "Psoriasis", "Goutte")))
C(Carte("v70-050-12", "050-15", "signes", "Bourse aiguë", "unique", 5,
    "Bourse aiguë : soulever le testicule ne soulage pas, quel diagnostic ?",
    ["Torsion du cordon"],
    ["Signe de Prehn négatif", "Début brutal"],
    "Sémiologie",
    "Dans l’orchi-épididymite, l’élévation soulage (signe de Prehn positif).",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Torsion du cordon", "Orchi-épididymite", "Hydrocèle", "Varicocèle")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-050-13", "050-01", "signes", "Varicocèle", "unique", 5,
    "Palpation du scrotum « comme un sac de vers » : quel diagnostic ?",
    ["Varicocèle"],
    ["À gauche surtout", "Augmente debout"],
    "Sémiologie",
    "Elle s’efface en position couchée.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Varicocèle", "Hydrocèle", "Torsion", "Kyste de l’épididyme")))
C(Carte("v70-050-14", "050-02", "etiologies", "Gangrène de Fournier", "unique", 5,
    "Gangrène de Fournier : quel terrain est le plus fréquent ?",
    ["Diabète"],
    ["Alcool, immunodépression", "Obésité"],
    "Risque",
    "Les gliflozines sont un facteur rapporté.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Diabète", "Asthme", "Hypothyroïdie", "Migraine")))
C(Carte("v70-050-15", "050-08", "seuils", "Hydrocèle", "unique", 6,
    "Hydrocèle du nourrisson : jusqu’à quel âge attendre avant d’opérer ?",
    ["2 ans"],
    ["Canal péritonéovaginal", "Fermeture spontanée"],
    "Repère",
    "Au-delà, la persistance du canal impose la chirurgie.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+2 ans", "3 mois", "8 ans", "15 ans")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-050-16", "050-14", "medicaments", "Phimosis", "unique", 6,
    "Phimosis de l’enfant : combien de temps appliquer la crème corticoïde ?",
    ["4 à 8 semaines"],
    ["Une à deux fois par jour", "Prépuce ramené sans forcer"],
    "Durée",
    "Succès dans la plupart des cas ; plastie sinon.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+4 à 8 semaines", "2 jours", "6 mois", "1 an")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-050-17", "050-03", "signes", "Grosse bourse", "unique", 6,
    "Bourse indolore, dure, opaque à la lumière : que craindre ?",
    ["Tumeur testiculaire"],
    ["Homme de 15 à 40 ans", "Échographie rapide"],
    "Sémiologie",
    "Doser AFP, hCG et LDH avant l’orchidectomie.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Tumeur testiculaire", "Hydrocèle", "Kyste du cordon", "Varicocèle")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-050-18", "050-01", "signes", "Bourses", "unique", 7,
    "Bourse volumineuse qui se réduit en position couchée : quel diagnostic ?",
    ["Hernie inguino-scrotale"],
    ["Impulsion à la toux", "Bruits hydroaériques"],
    "Diagnostic",
    "Pas de limite supérieure palpable.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Hernie inguino-scrotale", "Tumeur du testicule", "Hydrocèle", "Orchite")))
C(Carte("v70-050-19", "050-02", "signes", "Urgences génitales", "unique", 7,
    "Érection douloureuse de plus de 4 heures : quelle urgence ?",
    ["Priapisme ischémique"],
    ["Drépanocytose, injections intracaverneuses", "Gazométrie"],
    "Sémiologie",
    "Ponction des corps caverneux.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Priapisme ischémique", "Paraphimosis", "Fracture de verge", "Maladie de La Peyronie")))
C(Carte("v70-050-20", "050-04", "etiologies", "Orchi-épididymite", "unique", 7,
    "Orchi-épididymite du sujet jeune : quel germe domine ?",
    ["Chlamydia trachomatis"],
    ["Moins de 35 ans, partenaires multiples", "TAAN urinaire"],
    "Microbiologie",
    "Gonocoque ensuite.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Chlamydia trachomatis", "Escherichia coli", "Staphylocoque", "Mycoplasma pneumoniae")))
C(Carte("v70-050-21", "050-08", "mecanismes", "Hydrocèle et kyste du cordon", "unique", 7,
    "Hydrocèle du nourrisson : quelle anomalie anatomique ?",
    ["Canal péritonéo-vaginal perméable"],
    ["Volume variable dans la journée", "Même origine que la hernie"],
    "Mécanisme",
    "Fermeture spontanée avant 2 ans.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Canal péritonéo-vaginal perméable", "Atrésie du déférent", "Varices du cordon", "Tumeur du testicule")))
C(Carte("v70-050-22", "050-10", "complications", "Cryptorchidie", "unique", 7,
    "Cryptorchidie opérée : quel risque persiste à l’âge adulte ?",
    ["Cancer du testicule"],
    ["Autopalpation à enseigner", "Diminué par l’opération précoce"],
    "Complication",
    "Fertilité diminuée si atteinte des deux côtés.",
    ("Société française de chirurgie pédiatrique · Collège", "https://www.chirpediatric.fr"), saisie=unique("+Cancer du testicule", "Cancer de la prostate", "Cancer du rein", "Phimosis")))
C(Carte("v70-050-23", "050-10", "etiologies", "Cryptorchidie", "unique", 7,
    "Cryptorchidie : quel terrain néonatal la favorise ?",
    ["Prématurité"],
    ["Un tiers des garçons nés avant terme", "Petit poids aussi"],
    "Risque",
    "Descente au dernier trimestre.",
    ("Société française de chirurgie pédiatrique · Collège", "https://www.chirpediatric.fr"), saisie=unique("+Prématurité", "Présentation du siège", "Post-maturité", "Naissance par césarienne")))
C(Carte("v70-050-24", "050-15", "etiologies", "Torsion du cordon", "unique", 7,
    "Torsion du cordon : quel facteur anatomique favorise ?",
    ["Testicule en battant de cloche"],
    ["Insertion haute de la vaginale", "Souvent des deux côtés"],
    "Risque",
    "D’où la fixation controlatérale.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Testicule en battant de cloche", "Hernie inguinale", "Verge courte", "Phimosis")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-050-25", "050-03", "imagerie", "Bourses de l’enfant", "unique", 7,
    "Bourse opaque à la lumière : quel examen demander ?",
    ["Échographie"],
    ["Masse solide possible", "Marqueurs"],
    "Exploration",
    "Ne jamais ponctionner.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Échographie", "Scanner", "IRM cérébrale", "Ponction")))
C(Carte("v71-050-01", "050-05", "imagerie", "Orchi-épididymite du sujet âgé", "unique", 7,
    "Orchi-épididymite après 60 ans : que chercher à l’échographie vésicale ?",
    ["Résidu post-mictionnel"],
    ["Obstacle prostatique", "Entérobactéries"],
    "Anomalie",
    "Après 60 ans, une mauvaise vidange vésicale favorise l’infection. Traiter l’obstacle prévient les récidives.",
    ("SPILF · Infections sexuellement transmissibles et orchi-épididymites", "https://www.infectiologie.com"), saisie=unique("+Résidu post-mictionnel", "Pneumopéritoine", "Ascite", "Globe oculaire")))
C(Carte("v71-050-02", "050-05", "imagerie", "Orchi-épididymite", "unique", 6,
    "Orchi-épididymite non améliorée après 72 heures : quel examen ?",
    ["Échographie scrotale"],
    ["Fièvre persistante", "Traitement bien pris"],
    "Examen",
    "On cherche un abcès, une ischémie du testicule ou une tumeur sous-jacente.",
    ("SPILF · Infections sexuellement transmissibles et orchi-épididymites", "https://www.infectiologie.com"), saisie=unique("+Échographie scrotale", "IRM lombaire", "Spermogramme", "Biopsie testiculaire")))
C(Carte("v71-050-03", "050-05", "biologie", "Urines de l’homme jeune", "unique", 4,
    "Quel recueil urinaire sert à la PCR des IST chez l’homme ?",
    ["Premier jet"],
    ["Dix millilitres initiaux", "Deux heures sans uriner"],
    "Recueil",
    "L’ECBU, lui, se fait sur le milieu du jet.",
    ("SPILF · Infections sexuellement transmissibles et orchi-épididymites", "https://www.infectiologie.com"), saisie=unique("+Premier jet", "Milieu de jet", "Dernier jet", "Urines de 24 heures")))
C(Carte("v71-050-04", "050-05", "prises-en-charge", "Bourse qui reste grosse", "unique", 5,
    "Orchi-épididymite toujours douloureuse après trois jours d’antibiotique : quel examen ?",
    ["Échographie scrotale"],
    ["Abcès, tumeur, ischémie", "Germe résistant"],
    "Examen",
    "On revoit aussi le germe et l’antibiogramme.",
    ("SPILF · Infections sexuellement transmissibles et orchi-épididymites", "https://www.infectiologie.com"), saisie=unique("+Échographie scrotale", "IRM lombaire", "Cystoscopie", "Urographie")))
C(Carte("v71-050-05", "050-05", "etiologies", "Vessie mal vidée", "unique", 5,
    "Orchi-épididymite du sujet âgé : quelle anomalie de la vessie la favorise ?",
    ["Résidu post-mictionnel"],
    ["Adénome de prostate", "Échographie"],
    "Anomalie",
    "Débitmétrie et traitement de l’obstacle évitent la récidive.",
    ("SPILF · Infections sexuellement transmissibles et orchi-épididymites", "https://www.infectiologie.com"), saisie=unique("+Résidu post-mictionnel", "Diverticule de l’urètre", "Vessie rétractée", "Reflux du nourrisson")))
C(Carte("v71-050-06", "050-10", "signes", "Testicule qui monte et descend", "unique", 4,
    "Un testicule descendu à la main reste dans la bourse, puis remonte : que faire ?",
    ["Surveillance jusqu’à la puberté"],
    ["Réflexe crémastérien", "Testicule oscillant"],
    "Conduite",
    "Un tiers peut s’ascensionner : examen chaque année.",
    ("Société française de chirurgie pédiatrique · Collège", "https://www.chirpediatric.fr"), saisie=unique("+Surveillance jusqu’à la puberté", "Orchidopexie immédiate", "Hormones", "Orchidectomie")))
C(Carte("v71-050-07", "050-10", "complications", "Avenir de l’enfant opéré", "unique", 4,
    "Quel cancer guette un homme opéré enfant d’une cryptorchidie ?",
    ["Cancer du testicule"],
    ["Risque multiplié par quatre environ", "Autopalpation"],
    "Cancer",
    "Opérer avant un an réduit ce risque sans l’annuler. L’infertilité est l’autre crainte.",
    ("Société française de chirurgie pédiatrique · Collège", "https://www.chirpediatric.fr"), saisie=unique("+Cancer du testicule", "Cancer de la prostate", "Cancer du pénis", "Cancer de la vessie")))
C(Carte("v71-050-08", "050-10", "etiologies", "Terrain de cryptorchidie", "unique", 4,
    "Chez quels nouveau-nés trouve-t-on dix fois plus de testicules non descendus ?",
    ["Prématurés"],
    ["Descente au troisième trimestre", "Petit poids"],
    "Nouveau-nés",
    "La descente continue souvent jusqu’à six mois d’âge corrigé.",
    ("Société française de chirurgie pédiatrique · Collège", "https://www.chirpediatric.fr"), saisie=unique("+Prématurés", "Macrosomes", "Jumelles", "Nés après terme")))
C(Carte("v71-050-09", "050-10", "etiologies", "Bourses vides", "unique", 3,
    "Quelle circonstance de naissance multiplie la cryptorchidie ?",
    ["Prématuré"],
    ["Descente au troisième trimestre", "Un tiers environ"],
    "Terrain",
    "La plupart descendent seuls avant six mois.",
    ("Société française de chirurgie pédiatrique · Collège", "https://www.chirpediatric.fr"), saisie=unique("+Prématuré", "Né par césarienne", "Post-terme", "Gros bébé")))
C(Carte("v71-050-10", "050-13", "medicaments", "Gland rouge", "unique", 3,
    "Quel traitement local d’une balanite à Candida ?",
    ["Antifongique"],
    ["Crème", "Glycémie à vérifier"],
    "Traitement",
    "Le partenaire est traité s’il a des symptômes.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Antifongique", "Antiviral", "Antiparasitaire", "Dermocorticoïde fort")))
C(Carte("v71-050-11", "050-10", "etiologies", "Aine du tout-petit", "unique", 4,
    "Quel contexte de naissance expose à la hernie inguinale du garçon ?",
    ["Prématurité"],
    ["Canal péritonéo-vaginal ouvert", "Testicule parfois non descendu"],
    "Contexte",
    "Le canal se ferme en fin de grossesse.",
    ("Société française de chirurgie pédiatrique · Collège", "https://www.chirpediatric.fr"), saisie=unique("+Prématurité", "Post-terme", "Césarienne", "Macrosomie")))
C(Carte("v71-050-12", "050-02", "seuils", "Six heures pour sauver", "unique", 2,
    "Bourse douloureuse depuis ce matin : sous combien d’heures détordre ?",
    ["6 heures"],
    ["Course contre l’ischémie", "Exploration sans imagerie"],
    "Délai",
    "Au-delà de 24 heures, la perte est presque certaine.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+6 heures", "24 heures", "48 heures", "1 heure")))
C(Carte("v71-050-13", "050-02", "medicaments", "Le bistouri d’abord", "unique", 3,
    "Périnée noirâtre et crépitant, choc débutant : quel couple thérapeutique ?",
    ["Débridement chirurgical et antibiotiques"],
    ["Heure par heure", "Réanimation"],
    "Couple",
    "L’excision se répète souvent le lendemain.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Débridement chirurgical et antibiotiques", "Antibiotiques oraux et repos", "Ponction et glace", "Corticoïdes et drainage postural")))
C(Carte("v71-050-14", "050-02", "etiologies", "Le sucre nourrit la gangrène", "unique", 3,
    "Nécrose fulgurante des bourses : quelle maladie chronique retrouve-t-on dans la moitié des cas ?",
    ["Diabète"],
    ["HbA1c à demander", "Petits vaisseaux"],
    "Terrain",
    "Alcoolisme et immunodépression suivent.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Diabète", "Asthme", "Maladie cœliaque", "Hypothyroïdie")))
C(Carte("v71-050-15", "050-02", "complications", "Rigide et douloureux", "unique", 3,
    "Drépanocytaire, verge en érection depuis cinq heures sans désir : quelle urgence ?",
    ["Priapisme ischémique"],
    ["Bas débit", "Sang noir à la ponction"],
    "Urgence",
    "Ponction puis injection d’un alpha-stimulant.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Priapisme ischémique", "Maladie de La Peyronie", "Paraphimosis", "Fracture de verge")))
C(Carte("v71-050-16", "050-08", "imagerie", "Voir derrière l’eau", "unique", 2,
    "Bourse pleine de liquide chez un homme de 30 ans : quel examen vérifie la gonade ?",
    ["Échographie scrotale"],
    ["Tumeur cachée", "Indolore, sans rayons"],
    "Examen",
    "On cherche une tumeur masquée par le liquide.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Échographie scrotale", "Scanner thoracique", "Ponction à l’aiguille", "Urographie")))
C(Carte("v71-050-17", "050-08", "signes", "La lampe contre la bourse", "unique", 1,
    "Grosse bourse indolore : quelle manœuvre distingue liquide et masse pleine ?",
    ["Transillumination"],
    ["Lumière qui traverse", "Dans l’obscurité"],
    "Manœuvre",
    "La lumière traverse le liquide, pas la tumeur.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Transillumination", "Auscultation au stéthoscope", "Percussion du pubis", "Réflexe crémastérien")))
C(Carte("v71-050-18", "050-08", "signes", "Une petite boule d’eau", "unique", 3,
    "Garçon de 3 ans, bille liquidienne au-dessus d’un testicule normal : quelle lésion ?",
    ["Kyste du cordon"],
    ["Reliquat du canal péritonéo-vaginal", "Mobile à la traction"],
    "Lésion",
    "On opère s’il persiste après 2 à 3 ans.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Kyste du cordon", "Hydrocèle communicante", "Hernie étranglée", "Tumeur du testicule")))
C(Carte("v71-050-19", "050-04", "signes", "Le signe de Prehn", "unique", 2,
    "Que décrit un signe de Prehn positif devant une grosse bourse ?",
    ["Soulagement à l’élévation du testicule"],
    ["Épididyme infecté", "Peu fiable seul"],
    "Signe",
    "Ce signe ne suffit pas pour écarter une torsion.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Soulagement à l’élévation du testicule", "Absence du réflexe crémastérien", "Transillumination du scrotum", "Nodule bleuté du pôle supérieur")))
C(Carte("v71-050-20", "050-04", "maladies", "Six heures pour sauver", "unique", 1,
    "Bourse brutalement douloureuse : quelle urgence opérer avant la sixième heure ?",
    ["Torsion du cordon"],
    ["Adolescent", "Exploration chirurgicale"],
    "Urgence",
    "L’opération ne doit pas attendre une échographie.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Torsion du cordon", "Hydrocèle communicante", "Orchite ourlienne", "Varicocèle")))
C(Carte("v71-050-21", "050-04", "germes", "Bourse et partenaires", "unique", 1,
    "Urétrite claire puis épididymite à 22 ans : quel germe ?",
    ["Chlamydia trachomatis"],
    ["PCR du premier jet", "Partenaires à traiter"],
    "Germe",
    "Après 35 ans, les entérobactéries dominent.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Chlamydia trachomatis", "Escherichia coli", "Staphylococcus aureus", "Pseudomonas aeruginosa")))
C(Carte("v71-050-22", "050-06", "medicaments", "Quand le colibacille remonte", "unique", 2,
    "Orchi-épididymite à colibacille sensible après 60 ans : quelle molécule, combien de temps ?",
    ["Fluoroquinolone 10 jours"],
    ["Diffusion génitale", "Antibiogramme"],
    "Traitement",
    "Elle diffuse bien dans les tissus génitaux.",
    ("SPILF · Infections sexuellement transmissibles et orchi-épididymites", "https://www.infectiologie.com"), saisie=unique("+Fluoroquinolone 10 jours", "Fosfomycine en dose unique", "Doxycycline 21 jours", "Nitrofurantoïne 5 jours")))
C(Carte("v71-050-23", "050-06", "germes", "Un obstacle en aval", "unique", 1,
    "Bourse infectée d’un homme prostatique : quelle famille de bactéries domine ?",
    ["Entérobactéries"],
    ["Obstacle urinaire", "ECBU"],
    "Famille",
    "L’urine infectée reflue vers l’épididyme.",
    ("SPILF · Infections sexuellement transmissibles et orchi-épididymites", "https://www.infectiologie.com"), saisie=unique("+Entérobactéries", "Chlamydiae", "Gonocoques", "Mycobactéries")))
C(Carte("v71-050-24", "050-06", "medicaments", "Frissons et bourse rouge", "unique", 2,
    "Bourse infectée, frissons, tension basse, pas de risque sexuel : quel antibiotique débuter ?",
    ["C3G parentérale"],
    ["Aminoside associé si sepsis", "Hospitalisation"],
    "Antibiotique",
    "Un aminoside s’y ajoute en cas de sepsis.",
    ("SPILF · Infections sexuellement transmissibles et orchi-épididymites", "https://www.infectiologie.com"), saisie=unique("+C3G parentérale", "Cotrimoxazole oral", "Doxycycline", "Pénicilline V")))
C(Carte("v71-050-25", "050-15", "seuils", "La montre en main", "unique", 1,
    "Testicule tordu : au-delà de quel délai ses chances s’effondrent-elles ?",
    ["6 heures"],
    ["Exploration sans imagerie", "Heure de début à noter"],
    "Délai",
    "L’heure du début se note dès l’accueil.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+6 heures", "24 heures", "48 heures", "12 jours")))
C(Carte("v71-050-26", "050-15", "prises-en-charge", "Rien à détordre", "unique", 2,
    "Point bleuté du pôle supérieur, doppler normal : quel type de traitement ?",
    ["Symptomatique"],
    ["Repos et AINS", "Hydatide de Morgagni"],
    "Traitement",
    "Le repos et un AINS suffisent quelques jours.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Symptomatique", "Chirurgical en urgence", "Antibiotique", "Hormonal")))
C(Carte("v71-050-27", "050-15", "mecanismes", "Une fixation trop haute", "unique", 2,
    "Vaginale insérée trop haut : quelle anomalie prédispose à la torsion ?",
    ["Testicule en battant de cloche"],
    ["Souvent des deux côtés", "Fixation controlatérale"],
    "Anomalie",
    "Elle justifie de fixer aussi l’autre côté.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Testicule en battant de cloche", "Varicocèle gauche ancienne", "Canal péritonéovaginal", "Ectopie crurale")))
C(Carte("v71-050-28", "050-14", "etiologies", "Une peau blanche et rigide", "unique", 2,
    "Anneau blanc nacré et décalottage impossible à 50 ans : quelle maladie ?",
    ["Lichen scléreux"],
    ["Risque de carcinome", "Dermocorticoïde fort"],
    "Maladie",
    "Une surveillance s’impose, car un cancer peut s’y développer.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Lichen scléreux", "Psoriasis inversé", "Vitiligo", "Candidose")))
C(Carte("v71-050-29", "050-14", "seuils", "Laisser le temps", "unique", 1,
    "Prépuce non rétractable et indolore chez un garçon : attendre jusqu’à quel âge ?",
    ["Vers 5 à 7 ans"],
    ["Adhérences banales", "Pas de décalottage forcé"],
    "Âge",
    "Un décalottage forcé crée des cicatrices.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Vers 5 à 7 ans", "Vers 6 à 9 mois", "Vers 2 à 3 ans", "Vers 16 à 18 ans")))
C(Carte("v71-050-30", "050-14", "medicaments", "Avant la chirurgie", "unique", 1,
    "Prépuce serré gênant la miction à 8 ans : quel traitement local essayer ?",
    ["Dermocorticoïde"],
    ["Quelques semaines", "Succès dans trois cas sur quatre"],
    "Traitement",
    "La posthectomie est proposée en cas d’échec.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Dermocorticoïde", "Antifongique", "Antiseptique", "Anesthésique local")))
C(Carte("v71-050-31", "050-14", "etiologies", "Le gland qui rougit souvent", "unique", 1,
    "Candidoses génitales répétées chez un homme de 55 ans : quelle maladie dépister ?",
    ["Diabète"],
    ["Glycémie à jeun", "Gliflozine possible"],
    "Maladie",
    "Une gliflozine peut aussi en être la cause.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Diabète", "Hyperthyroïdie", "Goutte", "Hémochromatose")))
C(Carte("v71-050-32", "050-14", "seuils", "Quelques semaines de patience", "unique", 2,
    "Corticoïde local sur un prépuce serré : quelle durée de traitement prévoir ?",
    ["4 à 8 semaines"],
    ["Une à deux applications par jour", "Décalottage doux associé"],
    "Durée",
    "On associe un décalottage doux et progressif.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+4 à 8 semaines", "2 à 3 jours", "6 à 9 mois", "1 à 2 ans")))
C(Carte("v71-050-33", "050-01", "mecanismes", "Entre deux feuillets", "unique", 1,
    "Liquide clair collecté entre les deux feuillets autour du testicule : quel nom ?",
    ["Hydrocèle vaginale"],
    ["Bourse translucide", "Indolore"],
    "Nom",
    "Une échographie vérifie le testicule sous-jacent.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Hydrocèle vaginale", "Spermatocèle de l’épididyme", "Hématocèle ancienne", "Varicocèle gauche")))
C(Carte("v71-050-34", "050-01", "biologie", "Trois marqueurs sanguins", "unique", 1,
    "Alpha-fœtoprotéine et hCG élevées chez un homme de 28 ans : quelle cause évoquer ?",
    ["Tumeur du testicule"],
    ["LDH également", "Cryopréservation du sperme"],
    "Cause",
    "L’orchidectomie se fait par voie inguinale.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Tumeur du testicule", "Torsion du testicule", "Abcès du testicule", "Traumatisme du testicule")))
C(Carte("v71-050-35", "050-01", "signes", "Un réflexe disparu", "unique", 1,
    "Douleur scrotale brutale, réflexe crémastérien aboli : quelle urgence ?",
    ["Torsion du cordon spermatique"],
    ["Testicule ascensionné", "Moins de 6 heures"],
    "Urgence",
    "Soulever la bourse ne soulage pas.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Torsion du cordon spermatique", "Orchi-épididymite aiguë", "Torsion d’une hydatide", "Hydrocèle réactionnelle")))
C(Carte("v71-050-36", "050-01", "complications", "Une infertilité à examiner debout", "unique", 2,
    "Spermogramme altéré, veines scrotales gauches dilatées : quelle anomalie ?",
    ["Varicocèle"],
    ["Majorée par la manœuvre de Valsalva", "Reflux veineux spermatique"],
    "Anomalie",
    "À droite ou d’apparition brutale, elle fait chercher une tumeur du rein.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Varicocèle", "Hydrocèle", "Spermatocèle", "Cryptorchidie")))
C(Carte("v71-050-37", "050-01", "signes", "Chercher la prostate", "unique", 2,
    "Épididymite avec brûlures urinaires : quel geste recherche une prostatite associée ?",
    ["Toucher rectal"],
    ["ECBU et PCR Chlamydia", "Prostate douloureuse"],
    "Geste",
    "Il se fait avec douceur, sans massage.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Toucher rectal", "Transillumination", "Percussion lombaire", "Réflexe crémastérien")))
C(Carte("v71-050-38", "050-12", "complications", "Descendu, mais à surveiller", "unique", 2,
    "Orchidopexie réussie à 1 an : que devient le risque de cancer testiculaire ?",
    ["Reste augmenté"],
    ["Autopalpation enseignée", "Moindre si chirurgie précoce"],
    "Risque",
    "Le testicule abaissé devient surtout accessible à la palpation.",
    ("Société française de chirurgie pédiatrique · Collège", "https://www.chirpediatric.fr"), saisie=unique("+Reste augmenté", "Disparaît après la puberté", "Devient nul aussitôt", "Passe sous celui des autres")))
C(Carte("v71-050-39", "050-10", "biologie", "Et si c’était une fille ?", "unique", 3,
    "Nouveau-né, testicules non palpables des deux côtés : quel dosage en urgence ?",
    ["La 17-OH-progestérone"],
    ["Hyperplasie des surrénales", "Perte de sel"],
    "Dosage",
    "On ajoute caryotype et ionogramme.",
    ("Société française de chirurgie pédiatrique · Collège", "https://www.chirpediatric.fr"), saisie=unique("+La 17-OH-progestérone", "La calcitonine", "La TSH", "L’insuline")))
C(Carte("v71-050-40", "050-10", "complications", "Pas perdu de vue", "unique", 2,
    "Testicule oscillant : pourquoi le surveiller jusqu’à la puberté ?",
    ["Il peut remonter secondairement"],
    ["Ascension", "Croissance"],
    "Raison",
    "Il faut alors l’opérer.",
    ("Société française de chirurgie pédiatrique · Collège", "https://www.chirpediatric.fr"), saisie=unique("+Il peut remonter secondairement", "Il devient douloureux", "Il produit trop d’hormones", "Il se dédouble")))
C(Carte("v71-050-41", "050-10", "signes", "Main chaude, genoux pliés", "unique", 2,
    "Testicule parfois absent à la palpation : quel constat écarte une cryptorchidie ?",
    ["Abaissable et reste en bourse"],
    ["Main chaude", "Enfant détendu"],
    "Constat",
    "On le surveille quand même jusqu’à la puberté.",
    ("Société française de chirurgie pédiatrique · Collège", "https://www.chirpediatric.fr"), saisie=unique("+Abaissable et reste en bourse", "Remonte dès qu’on le lâche", "Jamais palpé", "Bloqué à l’aine")))
C(Carte("v71-050-42", "050-13", "maladies", "Un mot, deux tissus", "unique", 1,
    "Balanoposthite : que désigne ce mot ?",
    ["Atteinte du gland et du prépuce"],
    ["Rougeur", "Écoulement"],
    "Définition",
    "On recherche un diabète si elle récidive.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Atteinte du gland et du prépuce", "Atteinte du testicule", "Atteinte de l’urètre seul", "Atteinte des bourses")))
C(Carte("v71-050-43", "050-13", "etiologies", "L’oubli après la sonde", "unique", 1,
    "Paraphimosis à l’hôpital : quel geste l’a favorisé ?",
    ["Un sondage urinaire non recalotté"],
    ["Prépuce laissé rétracté", "Œdème du gland"],
    "Geste",
    "Il faut toujours recalotter après une pose de sonde.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Un sondage urinaire non recalotté", "Une ponction de vessie", "Une toilette au savon", "Un lavement")))
C(Carte("v71-050-44", "050-05", "biologie", "Le début du pipi", "unique", 1,
    "Orchi-épididymite d’un homme jeune : que chercher dans l’urine initiale ?",
    ["PCR Chlamydia et gonocoque"],
    ["Premier jet", "IST"],
    "Examen",
    "L’ECBU et les sérologies IST complètent.",
    ("SPILF · Infections sexuellement transmissibles et orchi-épididymites", "https://www.infectiologie.com"), saisie=unique("+PCR Chlamydia et gonocoque", "PCR tuberculose et BK virus", "Cytologie tumorale", "Protéinurie de Bence-Jones")))
C(Carte("v71-050-45", "050-05", "imagerie", "Des couleurs vives", "unique", 2,
    "Orchi-épididymite à l’échographie-doppler : quel aspect prend l’organe infecté ?",
    ["Il est hypervascularisé"],
    ["Flux augmenté", "Gonflé"],
    "Aspect",
    "Une vascularisation nulle ferait craindre une torsion.",
    ("SPILF · Infections sexuellement transmissibles et orchi-épididymites", "https://www.infectiologie.com"), saisie=unique("+Il est hypervascularisé", "Il est avasculaire", "Il est calcifié", "Il est absent")))
C(Carte("v71-050-46", "050-03", "imagerie", "Une enveloppe déchirée ?", "unique", 7,
    "Traumatisme des bourses : quel examen cherche une rupture de l’albuginée ?",
    ["Échographie"],
    ["Sans irradiation", "Au lit du patient"],
    "Examen",
    "Une rupture impose une exploration chirurgicale rapide.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Échographie", "IRM cérébrale", "Scintigraphie", "Cystographie")))
C(Carte("v71-050-47", "050-17", "complications", "Penser à recalotter", "unique", 6,
    "Décalotter sans recalotter : quel risque ultime ?",
    ["Nécrose du gland"],
    ["Anneau serré", "Œdème croissant"],
    "Risque",
    "La réduction manuelle est urgente après antalgie.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Nécrose du gland", "Torsion du cordon", "Rupture de l’urètre", "Infertilité définitive")))
C(Carte("v71-050-48", "050-11", "seuils", "La bourse vide", "unique", 5,
    "Cryptorchidie persistante : vers quel âge opérer ?",
    ["Vers 1 an"],
    ["Descente spontanée possible jusqu’à 6 mois", "Fertilité"],
    "Âge",
    "L’abaissement facilite aussi le dépistage d’une tumeur.",
    ("Société française de chirurgie pédiatrique · Collège", "https://www.chirpediatric.fr"), saisie=unique("+Vers 1 an", "Vers 4 ans", "Vers 8 ans", "Vers 14 ans")))
C(Carte("v71-050-49", "050-16", "prises-en-charge", "Une nuit aux urgences", "unique", 4,
    "Bourse aiguë très évocatrice, flux conservé à l’écho : quelle décision ?",
    ["Opérer sans attendre"],
    ["Six heures", "Pexie des deux côtés"],
    "Décision",
    "Un Doppler retrouve parfois un flux en début de torsion.",
    ("Collège français des urologues · Référentiel d’urologie, item 50", "https://www.urofrance.org"), saisie=unique("+Opérer sans attendre", "Refaire l’image demain", "Prescrire un antibiotique", "Attendre la bandelette")))
