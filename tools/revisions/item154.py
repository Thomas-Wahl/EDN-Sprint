"""Item 154 · Infections bronchopulmonaires communautaires de l’adulte et de l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

SPILF = ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com")
HAS = ("HAS · Bronchiolite aiguë du nourrisson (2019)", "https://www.has-sante.fr")
HASB = ("HAS · Choix et durées d’antibiothérapie : PAC", "https://www.has-sante.fr")
CALV = ("Ministère de la santé · Calendrier vaccinal", "https://sante.gouv.fr")

LOT = Lot(items=[154], theme={154: "pneumo"}, icone={154: "lungs"}, etiquette={154: "Infections respiratoires basses"})
C = LOT.cartes.append

C(Carte("irb-cadres", "154-01", "maladies", "Cadres des infections respiratoires basses", "match", 2,
    "Associe chaque infection respiratoire basse à sa définition",
    ["Appariement infections respiratoires basses"],
    ["Pneumonie : parenchyme", "Bronchite : bronches"],
    "Nosologie",
    "Bronchite aiguë : inflammation bronchique, virale, bénigne ; pneumonie : infection du parenchyme ; bronchiolite : nourrisson, VRS ; exacerbation de BPCO.",
    SPILF, saisie=appariement(("Infection du parenchyme pulmonaire", "Pneumonie"), ("Toux fébrile virale chez l’adulte sain", "Bronchite aiguë"),
                              ("Nourrisson de 3 mois, sibilants en hiver", "Bronchiolite"))))
C(Carte("irb-germes", "154-02", "germes", "Germes des pneumonies", "match", 2,
    "Associe chaque tableau de pneumonie à son germe",
    ["Appariement germes des pneumonies"],
    ["Pneumocoque : le premier", "Atypiques : mycoplasme, légionelle"],
    "Germes",
    "Pneumocoque : début brutal, fièvre élevée, douleur ; mycoplasme : jeune, progressif, signes extrapulmonaires ; légionelle : grave, digestif, neurologique ; virus : grippe, VRS, SARS-CoV-2.",
    SPILF, saisie=appariement(("Début brutal, frissons, douleur thoracique", "Pneumocoque"), ("Étudiant, toux sèche traînante, myalgies", "Mycoplasma pneumoniae"),
                              ("Climatisation, diarrhée, hyponatrémie", "Legionella pneumophila"), ("Post-grippe, nécrose", "Staphylococcus aureus"))))
C(Carte("irb-germe1", "154-02", "germes", "Premier germe des pneumonies", "recall", 1,
    "Premier germe des pneumonies aiguës communautaires de l’adulte ?",
    ["Pneumocoque", "Streptococcus pneumoniae"],
    ["Mortalité la plus élevée", "Amoxicilline", "Vaccin"],
    "Fréquence",
    "Le pneumocoque est le premier germe des PAC et le plus létal ; il est toujours couvert par l’antibiothérapie probabiliste.",
    SPILF))
C(Carte("irb-physio", "154-03", "mecanismes", "Physiopathologie des IRB", "recall", 4,
    "Mode de contamination principal des pneumonies communautaires ?",
    ["Inhalation", "Micro-inhalation", "Voie aérienne"],
    ["Colonisation oropharyngée", "Défenses altérées", "Hématogène rare"],
    "Colonisation oropharyngée préalable",
    "Les infections respiratoires basses résultent surtout de la micro-inhalation de germes colonisant l’oropharynx ou de l’inhalation d’aérosols, favorisée par l’altération des défenses.",
    SPILF))
C(Carte("irb-diag-pneu", "154-04", "maladies", "Pneumonie aiguë communautaire", "diagnosis", 1,
    "Fièvre, toux, douleur thoracique, crépitants localisés : quel diagnostic ?",
    ["Pneumonie aiguë communautaire", "PAC", "Pneumonie"],
    ["Foyer de crépitants", "Radiographie de confirmation", "Polypnée"],
    "Foyer",
    "Fièvre, signes respiratoires et signes en foyer (crépitants, souffle tubaire, matité) évoquent une pneumonie, confirmée par la radiographie thoracique.",
    SPILF))
C(Carte("irb-diag-bronchite", "154-04", "maladies", "Bronchite aiguë", "diagnosis", 2,
    "Adulte sain, toux fébrile après une rhinopharyngite, auscultation normale ou ronchi diffus ?",
    ["Bronchite aiguë", "Bronchite virale"],
    ["Origine", "Pas d’antibiotique", "Pas de radiographie"],
    "Pas de foyer",
    "La bronchite aiguë de l’adulte sain est virale : toux, fièvre modérée, auscultation sans foyer ; ni radiographie ni antibiotique.",
    SPILF))
C(Carte("irb-bronchiolite", "154-05", "maladies", "Bronchiolite aiguë", "diagnosis", 1,
    "Nourrisson, rhinite puis toux, polypnée, sibilants et crépitants en hiver ?",
    ["Bronchiolite aiguë", "Bronchiolite", "Bronchiolite à VRS"],
    ["VRS", "Premier épisode avant 12 mois", "Lavages de nez"],
    "Premier épisode",
    "La bronchiolite est le premier épisode de dyspnée sifflante virale (VRS) du nourrisson de moins de 12 mois, en période épidémique.",
    HAS, precisions=[P("Virus le plus fréquent ?", ["VRS", "Virus respiratoire syncytial"])]))
C(Carte("irb-signes", "154-05", "signes", "Pneumonie ou bronchite", "sort", 2,
    "Range chaque signe : en faveur d’une pneumonie ou d’une bronchite ?",
    ["Pneumonie : foyer, polypnée, fièvre élevée ; bronchite : ronchi diffus, pas de foyer"],
    ["Auscultation", "Radiographie si doute"],
    "Foyer",
    "Pneumonie : fièvre > 37,8 °C, tachycardie > 100, polypnée > 25, foyer auscultatoire ; bronchite : toux, ronchi diffus, pas de signe en foyer.",
    SPILF, saisie=tri("Pneumonie", "Bronchite", a=["Crépitants localisés", "Polypnée", "Matité"],
                      b=["Ronchi diffus", "Auscultation sans foyer", "Fièvre modérée"])))
C(Carte("irb-gravite", "154-06", "signes", "Signes de gravité d’une pneumonie", "multi", 2,
    "Critères de gravité imposant l’hospitalisation d’une pneumonie ?",
    ["Confusion, FR > 30, PAS < 90, SpO2 < 90 %, FC > 120, atteinte bilatérale"],
    ["CRB-65", "Terrain et contexte social"],
    "Hospitaliser",
    "Gravité : confusion, FR ≥ 30/min, PAS < 90 mmHg, FC > 120/min, SpO2 < 90 %, température < 35 ou > 40 °C, atteinte bilatérale, sepsis ; plus le terrain (âge, comorbidités) et l’isolement.",
    SPILF, saisie=multiple("+Confusion", "+Fréquence respiratoire > 30/min", "+PAS < 90 mmHg", "SpO2 à 96 %", "Toux productive", "Âge de 40 ans")))
C(Carte("irb-crb65", "154-06", "scores", "CRB-65", "recall", 3,
    "Score de gravité simple d’une pneumonie, utilisable en ville ?",
    ["CRB-65", "CRB65"],
    ["Confusion, FR ≥ 30, PA basse, âge ≥ 65 ans", "0 : ambulatoire", "≥ 1 : discuter l’hospitalisation"],
    "Score",
    "Le CRB-65 (Confusion, FR ≥ 30, PAS < 90 ou PAD ≤ 60, âge ≥ 65 ans) : 0 critère, prise en charge ambulatoire possible ; ≥ 1, évaluation hospitalière.",
    SPILF))
C(Carte("irb-bronchiolite-grave", "154-06", "signes", "Bronchiolite grave", "multi", 3,
    "Critères d’hospitalisation d’une bronchiolite ?",
    ["Âge < 2 mois, SpO2 < 92 %, FR > 70, apnées, alimentation < 50 %, mauvaise tolérance"],
    ["Terrain", "Signes de lutte"],
    "Hospitalisation",
    "Hospitalisation si SpO2 < 92 %, FR > 70/min, apnées, signes de lutte marqués, alimentation < 50 %, âge < 2 mois, prématurité ou cardiopathie, contexte défavorable.",
    HAS, saisie=multiple("+SpO2 à 90 %", "+Apnées", "+Alimentation < 50 % des apports habituels", "Âge de 5 mois", "Rhinite claire isolée", "Fièvre à 38 °C isolée")))
C(Carte("irb-rx", "154-07", "imagerie", "Indications de la radiographie thoracique", "truefalse", 2,
    "Radiographie thoracique et infections respiratoires : vrai ou faux ?",
    ["Systématique si pneumonie suspectée ; inutile dans bronchite et bronchiolite typiques"],
    ["Confirmer la pneumonie", "Rechercher une complication"],
    "Indications",
    "La radiographie thoracique confirme toute suspicion de pneumonie ; elle n’est pas indiquée dans la bronchite aiguë de l’adulte sain ni dans la bronchiolite typique.",
    SPILF, saisie=vrai_faux("V Elle est indiquée devant toute suspicion de pneumonie | Elle est inutile devant une suspicion de pneumonie", "F Elle est systématique dans la bronchiolite | Elle n’est pas systématique dans la bronchiolite",
                            "F Elle est indispensable dans une bronchite aiguë simple | Elle est inutile dans une bronchite aiguë simple", "V Elle est utile si l’évolution est défavorable | Elle est inutile si l’évolution est défavorable")))
C(Carte("irb-micro", "154-08", "biologie", "Documentation microbiologique", "multi", 4,
    "Examens microbiologiques d’une pneumonie hospitalisée en réanimation ?",
    ["Hémocultures, antigénuries pneumocoque et légionelle, ECBC ou aspiration, PCR multiplex"],
    ["Pas en ambulatoire", "Selon la gravité"],
    "Documentation",
    "Aucun examen microbiologique en ambulatoire ; à l’hôpital : hémocultures, antigénurie légionelle si gravité, ECBC ; en réanimation : antigénuries, prélèvement profond, PCR virales et atypiques.",
    SPILF, saisie=multiple("+Hémocultures", "+Antigénurie légionelle", "+Antigénurie pneumocoque", "Sérologies virales", "Coproculture", "ECBU")))
C(Carte("irb-echo", "154-09", "imagerie", "Échographie pleuropulmonaire", "imaging", 4,
    "Imagerie non irradiante utile en pédiatrie pour une pneumonie ou un épanchement ?",
    ["Échographie pleuropulmonaire", "Échographie pulmonaire", "Échographie thoracique"],
    ["Consolidation", "Épanchement pleural", "Guidage de ponction"],
    "Non irradiant",
    "L’échographie pleuropulmonaire montre consolidations et épanchements ; non irradiante, elle est très utile chez l’enfant.",
    SPILF))
C(Carte("irb-tdm", "154-10", "imagerie", "Scanner thoracique dans les IRB", "multi", 4,
    "Indications du scanner thoracique dans une infection respiratoire basse ?",
    ["Doute diagnostique, complication, échec, immunodépression, suspicion d’obstacle"],
    ["Pas en première intention", "Abcès, empyème"],
    "Seconde intention",
    "Scanner si radiographie douteuse, évolution défavorable, suspicion de complication (abcès, empyème), immunodépression ou obstacle endobronchique.",
    SPILF, saisie=multiple("+Doute diagnostique sur la radiographie", "+Échec du traitement à 72 h", "+Suspicion d’abcès", "+Immunodépression", "Pneumonie communautaire simple", "Bronchite aiguë du sujet sain")))
C(Carte("irb-pfla", "154-11", "imagerie", "Pneumonie franche lobaire aiguë", "diagnosis", 2,
    "Radiographie : opacité homogène systématisée lobaire avec bronchogramme aérique ?",
    ["Pneumonie franche lobaire aiguë", "PFLA", "Pneumonie à pneumocoque"],
    ["Bronchogramme aérique", "Limite scissurale", "Bactérie"],
    "Lobaire",
    "La PFLA montre une opacité alvéolaire homogène, systématisée, avec bronchogramme aérique, limitée par une scissure : pneumocoque.",
    SPILF))
C(Carte("irb-pleuro-enfant", "154-12", "imagerie", "Pleuropneumopathie de l’enfant", "diagnosis", 3,
    "Enfant fébrile, opacité basale avec ligne bordante et comblement du cul-de-sac ?",
    ["Pleuropneumopathie", "Pleurésie purulente", "Épanchement pleural parapneumonique"],
    ["Pneumocoque, streptocoque A", "Échographie", "Drainage si abondant"],
    "Ligne bordante",
    "Une pneumonie avec épanchement pleural (ligne bordante, comblement du cul-de-sac) chez l’enfant fait évoquer une pleuropneumopathie (pneumocoque, streptocoque A, staphylocoque).",
    SPILF))
C(Carte("irb-atb-adulte", "154-13", "medicaments", "Antibiothérapie de la PAC", "match", 2,
    "Associe chaque situation à l’antibiothérapie de première intention",
    ["Appariement PAC et antibiotique"],
    ["Pneumocoque toujours couvert", "Réévaluer à 48-72 h"],
    "Probabiliste",
    "Adulte sain : amoxicilline ; comorbidités : amoxicilline-acide clavulanique ; post-grippale : amoxicilline-clavulanate ; réanimation : C3G + macrolide ; atypique suspecté chez le jeune : macrolide.",
    HASB, saisie=appariement(("Adulte sain, PAC non grave", "Amoxicilline"), ("Patient avec comorbidités", "Amoxicilline-acide clavulanique"),
                             ("PAC grave en réanimation", "C3G et macrolide"), ("Suspicion de mycoplasme chez un jeune", "Macrolide"))))
C(Carte("irb-duree", "154-13", "seuils", "Durée de traitement d’une PAC", "range", 3,
    "Pneumonie non grave, patient stable au 3e jour : durée totale d’antibiotique ?",
    ["3 jours"],
    ["Apyrexie", "Pouls et souffle normaux", "Courte"],
    "Durée courte",
    "Pneumonie non grave (SPILF-SPLF 2025) : 3 jours si les critères de stabilité sont réunis à J3 (température ≤ 37,8 °C, PAS ≥ 90 mmHg, pouls ≤ 100/min, fréquence respiratoire ≤ 24/min, SpO2 ≥ 90 %), 5 jours s’ils le sont entre J3 et J5, 7 jours sinon.",
    ("SPILF-SPLF 2025 · Pneumonies aiguës communautaires de l’adulte", "https://recospilf.infectiologie.com/pathologie/respiratoires-basses/pneumonies-aigues-communautaires-de-ladulte/"), saisie=curseur("Durée", 3, 1, 14, 1, "jours")))
C(Carte("irb-atb-enfant", "154-13", "medicaments", "PAC de l’enfant", "treatment", 2,
    "Antibiotique de première intention d’une pneumonie de l’enfant ?",
    ["Amoxicilline"],
    ["80-100 mg/kg/j", "Pneumocoque", "Macrolide si plus de 3 ans et atypique"],
    "Enfant",
    "Chez l’enfant, la pneumonie se traite par amoxicilline 80-100 mg/kg/j en 2 à 3 prises, 5 jours ; macrolide si suspicion de bactérie atypique après 3 ans.",
    HASB))
C(Carte("irb-bronchiolite-tt", "154-13", "prises-en-charge", "Traitement de la bronchiolite", "truefalse", 2,
    "Bronchiolite du nourrisson : vrai ou faux ?",
    ["Désobstruction nasale et fractionnement ; pas de bronchodilatateur, kiné ni antibiotique"],
    ["Confort et hydratation", "Oxygène si SpO2 basse"],
    "Symptomatique",
    "Traitement symptomatique : désobstruction rhinopharyngée, fractionnement de l’alimentation, oxygène si SpO2 < 92 % ; pas de bronchodilatateur, corticoïde, kinésithérapie respiratoire ni antibiotique.",
    HAS, saisie=vrai_faux("V La désobstruction nasale est recommandée | La désobstruction nasale est déconseillée", "F Le salbutamol est recommandé | Le salbutamol n’est pas recommandé", "F La kinésithérapie respiratoire est systématique | La kinésithérapie respiratoire n’est pas systématique",
                          "V L’oxygène est indiqué si la SpO2 est < 92 % | L’oxygène est indiqué si la SpO2 est < 98 %")))
C(Carte("irb-bronchite-tt", "154-14", "prises-en-charge", "Traitement de la bronchite aiguë", "truefalse", 2,
    "Bronchite aiguë de l’adulte sain : vrai ou faux ?",
    ["Ni antibiotique, ni AINS, ni corticoïde, ni antitussif systématique"],
    ["Virale", "Toux possible plusieurs semaines"],
    "Abstention",
    "La bronchite aiguë est virale : pas d’antibiotique, pas d’AINS ni de corticoïdes, pas de mucolytiques ; information sur la durée de la toux (2-3 semaines).",
    SPILF, saisie=vrai_faux("F Un antibiotique raccourcit la maladie | Un antibiotique ne raccourcit pas la maladie", "F Les AINS sont recommandés | Les AINS ne sont pas recommandés", "V La toux peut durer 2 à 3 semaines | La toux dure au plus 3 jours",
                            "V Une réévaluation s’impose si fièvre persistante au-delà de 3 jours | Une fièvre persistante au-delà de 3 jours est banale")))
C(Carte("irb-reeval", "154-15", "prises-en-charge", "Réévaluation à 48-72 heures", "multi", 3,
    "Causes d’échec d’une antibiothérapie de PAC à 72 heures ?",
    ["Germe non couvert, complication (pleurésie, abcès), obstacle, autre diagnostic, observance"],
    ["Réévaluation systématique", "Scanner"],
    "Échec",
    "Réévaluation à 48-72 h ; en cas d’échec : germe non couvert (atypique, résistant), complication (empyème, abcès), obstacle tumoral, diagnostic différentiel (EP, cancer), mauvaise observance.",
    SPILF, saisie=multiple("+Bactérie atypique non couverte", "+Pleurésie purulente", "+Obstacle tumoral bronchique", "+Embolie pulmonaire méconnue", "Guérison spontanée", "Bonne observance avec apyrexie")))
C(Carte("irb-complic", "154-16", "complications", "Complications des pneumonies", "multi", 3,
    "Complications d’une pneumonie aiguë communautaire ?",
    ["Pleurésie, empyème, abcès, SDRA, sepsis, décompensation de comorbidités"],
    ["Locales et générales", "Cardiovasculaires"],
    "Complications",
    "Complications locales (épanchement, empyème, abcès), générales (sepsis, SDRA) et décompensation de comorbidités (insuffisance cardiaque, SCA).",
    SPILF, saisie=multiple("+Empyème pleural", "+Abcès pulmonaire", "+Choc septique", "Diarrhée aiguë", "Pancréatite constante", "Thyroïdite")))
C(Carte("irb-prevention", "154-17", "prises-en-charge", "Prévention vaccinale des pneumonies", "multi", 2,
    "Vaccinations qui préviennent les infections respiratoires basses graves de l’adulte à risque ?",
    ["Pneumocoque, grippe, COVID-19, VRS après 75 ans"],
    ["Terrains à risque", "Sevrage tabagique"],
    "Vaccins",
    "Vaccination antipneumococcique (VPC20 ou VPC21) des sujets à risque et de tous les adultes de 65 ans et plus, antigrippale annuelle, COVID-19, VRS chez le sujet âgé ; sevrage tabagique.",
    CALV, saisie=multiple("+Vaccin antipneumococcique", "+Vaccin antigrippal annuel", "Vaccin contre la rage", "+Vaccin contre la COVID-19",
                          "Vaccin BCG", "Vaccin contre la fièvre jaune")))
C(Carte("irb-hygiene", "154-18", "prises-en-charge", "Hygiène en collectivité", "multi", 2,
    "Mesures d’hygiène pour limiter la transmission des infections respiratoires en collectivité ?",
    ["Lavage des mains, masque, tousser dans le coude, aération, éviction si symptomatique"],
    ["Gouttelettes", "Crèches"],
    "Hygiène",
    "Hygiène des mains, port du masque par les malades, tousser dans le coude, mouchoirs à usage unique, aération des locaux, limitation des contacts des nourrissons en période épidémique.",
    HAS, saisie=multiple("+Lavage des mains", "+Port du masque par la personne malade", "Calfeutrage des pièces", "+Tousser dans le coude", "Antibioprophylaxie collective", "Fermeture des fenêtres")))

LOT.combos += [
    ("Pneumonie de l’adulte", ["irb-diag-pneu", "irb-germe1", "irb-crb65", "irb-gravite", "irb-atb-adulte", "irb-duree"]),
    ("Bronchiolite", ["irb-bronchiolite", "irb-bronchiolite-grave", "irb-bronchiolite-tt", "irb-hygiene"]),
    ("Imagerie et échec", ["irb-rx", "irb-pfla", "irb-reeval", "irb-tdm", "irb-complic"]),
]

# --- variantes 2026-12 ---
C(Carte("irb-v-bronchite", "154-14", "prises-en-charge", "Bronchite aiguë de l’adulte", "single", 5,
    "Bronchite aiguë de l’adulte sain, toux depuis 5 jours. Traitement ?",
    ["Symptomatique seul"],
    ["Virale", "Antibiotique", "Durée"],
    "Abstention",
    "La bronchite aiguë de l’adulte sain est virale dans la grande majorité des cas : pas d’antibiotique, pas d’AINS ni de corticoïde, pas d’antitussif systématique. Antalgique-antipyrétique si besoin, information sur la durée de la toux (jusqu’à 3 semaines) et sur les signes devant faire reconsulter.",
    SPILF, saisie=unique("+Symptomatique seul", "Amoxicilline", "Corticoïde oral", "AINS et mucolytique")))
C(Carte("irb-v-rx", "154-07", "imagerie", "Indications de la radiographie thoracique", "match", 5,
    "Associe chaque situation à la conduite pour la radiographie thoracique.",
    ["Pneumonie suspectée : radio ; bronchite : aucune"],
    ["Indication", "Bronchiolite", "Diagnostic"],
    "Quand imager",
    "Radiographie thoracique : indiquée devant toute suspicion de pneumonie (confirmation, complications, diagnostic différentiel). Inutile dans une bronchite aiguë typique ou une bronchiolite typique du nourrisson. Chez l’enfant, indiquée si fièvre élevée avec signes respiratoires, suspicion de pneumonie ou de complication. Contrôle à 6-8 semaines chez le fumeur de plus de 50 ans.",
    SPILF, saisie=appariement(("Suspicion de pneumonie", "Radiographie indiquée"), ("Bronchite aiguë typique", "Pas de radiographie"), ("Bronchiolite typique", "Pas de radiographie systématique"), ("Fumeur de 60 ans guéri", "Contrôle à 6-8 semaines"))))
C(Carte("irb-v-cadres", "154-01", "maladies", "Cadres des infections respiratoires basses", "truefalse", 5,
    "Infections respiratoires basses : vrai ou faux ?",
    ["Bronchite, pneumonie, bronchiolite, exacerbation de BPCO"],
    ["Parenchyme", "Nourrisson", "Bronches"],
    "Nosologie",
    "Infections respiratoires basses : bronchite aiguë (bronches, virale, bénigne), pneumonie (atteinte du parenchyme pulmonaire, foyer radiologique), bronchiolite (nourrisson < 12 mois, VRS), exacerbation de BPCO d’origine infectieuse, coqueluche. La distinction bronchite-pneumonie conditionne l’antibiothérapie.",
    SPILF, saisie=vrai_faux("V La pneumonie touche le parenchyme | La pneumonie se limite aux bronches",
                            "V La bronchiolite concerne le nourrisson | La bronchiolite concerne surtout l’adulte",
                            "F La bronchite aiguë est en général bactérienne | La bronchite aiguë est en général virale")))
C(Carte("irb-v-pfla", "154-11", "imagerie", "Pneumonie franche lobaire aiguë", "truefalse", 5,
    "Pneumonie franche lobaire aiguë sur la radiographie : vrai ou faux ?",
    ["Opacité systématisée, bronchogramme aérique"],
    ["Pneumocoque", "Lobe", "Air"],
    "Alvéolaire",
    "La PFLA (pneumocoque typiquement) donne une opacité alvéolaire dense, homogène, systématisée à un lobe ou un segment, à limites nettes (scissure), avec bronchogramme aérique, sans rétraction. Le début est brutal (fièvre élevée, frissons, douleur thoracique, herpès labial).",
    SPILF, saisie=vrai_faux("V Une scissure peut limiter l’opacité | L’opacité franchit les scissures",
                            "V Le pneumocoque en est l’agent typique | Le mycoplasme en est l’agent typique",
                            "F Une rétraction du lobe est typique | L’absence de rétraction est typique")))
C(Carte("irb-v-pleuro-enfant", "154-12", "imagerie", "Pleuropneumopathie de l’enfant", "single", 6,
    "Enfant, pneumonie traitée, fièvre persistante à 48 h, matité. Complication à rechercher ?",
    ["Épanchement pleural"],
    ["Ligne bordante", "Échographie", "Ponction"],
    "Plèvre",
    "Chez l’enfant, une fièvre persistante au-delà de 48-72 h sous antibiotique adapté, une matité ou une douleur doivent faire rechercher une pleuropneumopathie : comblement du cul-de-sac, ligne bordante à la radiographie, échographie pleurale. Germes : pneumocoque, streptocoque A, staphylocoque. Ponction ou drainage selon l’abondance.",
    SPILF, saisie=unique("+Épanchement pleural", "Bronchiolite aiguë", "Asthme du nourrisson", "Corps étranger bronchique")))
C(Carte("irb-v-prevention", "154-17", "sante-publique", "Prévention vaccinale", "truefalse", 5,
    "Prévention des pneumonies chez l’adulte à risque : vrai ou faux ?",
    ["Vaccins pneumocoque, grippe, COVID, VRS"],
    ["Âge", "Comorbidités", "Calendrier"],
    "Vaccination",
    "Terrains à risque de pneumonie : âge > 65 ans, BPCO, insuffisance cardiaque, diabète, immunodépression, alcoolisme, tabagisme, troubles de déglutition. Vaccinations : pneumocoque (conjugué 20-valent), grippe annuelle, COVID-19 selon les recommandations, VRS chez les plus de 75 ans et les 65 ans et plus à risque. Arrêt du tabac.",
    CALV, saisie=vrai_faux("V La vaccination grippale est annuelle | La vaccination grippale est unique à vie",
                           "V Le vaccin VRS est proposé aux sujets âgés | Le vaccin VRS est contre-indiqué chez les sujets âgés",
                           "F Le diabète n’augmente pas le risque de pneumonie | Le diabète augmente le risque de pneumonie")))
C(Carte("irb-v-hygiene", "154-18", "sante-publique", "Hygiène en collectivité", "multi", 5,
    "Mesures limitant la transmission respiratoire en collectivité ?",
    ["Mains, masque, aération, éviction si besoin"],
    ["Gouttelettes", "Toux", "Ventilation"],
    "Barrière",
    "Mesures : hygiène des mains (eau et savon ou solution hydroalcoolique), port du masque par la personne symptomatique, tousser dans son coude, mouchoirs à usage unique, aération régulière des locaux, éviction temporaire selon la pathologie (coqueluche), vaccination des personnels et résidents (grippe, COVID).",
    SPILF, saisie=multiple("+Masque pour la personne qui tousse", "+Aération des locaux", "+Hygiène des mains", "Antibiothérapie préventive collective", "Fermeture des fenêtres")))
C(Carte("irb-w-bronch-abx", "154-14", "medicaments", "Traitement de la bronchite aiguë", "single", 6,
    "Bronchite aiguë, adulte sain, expectoration purulente : antibiotique ?",
    ["Non"],
    ["Viral", "Couleur", "Abstention"],
    "Origine virale",
    "La bronchite aiguë de l’adulte sain est le plus souvent virale ; une expectoration purulente ne justifie pas d’antibiotique. Traitement symptomatique (antalgique, antipyrétique), sans AINS ni corticoïde.",
    HASB, saisie=unique("+Non", "Amoxicilline 7 jours", "Macrolide 5 jours", "Amoxicilline-acide clavulanique pendant 10 jours")))
C(Carte("irb-w-bronch-vf", "154-14", "prises-en-charge", "Traitement de la bronchite aiguë", "truefalse", 6,
    "Bronchite aiguë de l’adulte sain : vrai ou faux ?",
    ["Traitement symptomatique"],
    ["Paracétamol", "Viral", "Évolution"],
    "Guérison spontanée",
    "Bronchite aiguë : guérison spontanée en 10 à 15 jours, la toux pouvant durer 3 semaines. Paracétamol si besoin ; pas d’antibiotique, d’AINS, de corticoïde ni de mucolytique.",
    HASB, saisie=vrai_faux("V Le paracétamol peut soulager | Le paracétamol aggrave l’évolution",
                           "V Les AINS sont à éviter | Les AINS sont recommandés",
                           "V Une toux de 2 à 3 semaines reste compatible | Une toux de 2 à 3 semaines impose un scanner")))
C(Carte("irb-w-rx-enfant", "154-07", "imagerie", "Radiographie thoracique de l’enfant", "single", 6,
    "Nourrisson avec bronchiolite typique sans gravité : radiographie thoracique ?",
    ["Non indiquée"],
    ["Clinique", "Irradiation", "Diagnostic"],
    "Diagnostic clinique",
    "La bronchiolite est un diagnostic clinique : la radiographie n’est pas indiquée dans les formes typiques. Chez l’enfant, elle se discute devant une suspicion de pneumonie (fièvre élevée, polypnée, foyer).",
    HAS, saisie=unique("+Non indiquée", "De face et de profil", "En inspiration et en expiration", "Répétée chaque jour jusqu’à la guérison")))
C(Carte("irb-w-cadres-age", "154-01", "maladies", "Cadres des infections respiratoires basses", "single", 6,
    "Infection respiratoire basse virale épidémique du nourrisson de moins de 12 mois ?",
    ["Bronchiolite"],
    ["Sibilants", "Hiver", "VRS"],
    "Petites bronches",
    "La bronchiolite est la première infection respiratoire basse du nourrisson de moins de 12 mois, épidémique en hiver (VRS surtout). Chez l’adulte : bronchite, pneumonie, exacerbation de BPCO.",
    HAS, saisie=unique("+Bronchiolite", "Bronchite chronique", "Pneumonie franche lobaire", "Pleuropneumopathie à staphylocoque doré")))
C(Carte("irb-w-pfla-rx", "154-11", "imagerie", "Radiographie de PFLA", "single", 6,
    "Signe radiologique d’une PFLA visible au sein de l’opacité ?",
    ["Bronchogramme aérique"],
    ["Bronches", "Alvéoles", "Air"],
    "Comblement alvéolaire",
    "La pneumonie franche lobaire aiguë donne une opacité homogène systématisée, à limites nettes, avec bronchogramme aérique (bronches aérées dans des alvéoles comblées), sans rétraction.",
    SPILF, saisie=unique("+Bronchogramme aérique", "Ligne de Kerley B", "Image en grelot", "Rétraction lobaire avec attraction du médiastin")))
C(Carte("irb-w-pleuro-enf", "154-12", "imagerie", "Pleuropneumopathie de l’enfant", "single", 6,
    "Enfant, opacité basale avec comblement du cul-de-sac : examen complémentaire ?",
    ["Échographie pleurale"],
    ["Épanchement", "Non irradiant", "Ponction"],
    "Quantification",
    "Devant une pleuropneumopathie de l’enfant, l’échographie confirme et quantifie l’épanchement, recherche des cloisons et guide une éventuelle ponction.",
    HAS, saisie=unique("+Échographie pleurale", "IRM thoracique", "Scintigraphie pulmonaire", "Radiographie de profil répétée chaque jour")))
C(Carte("irb-w-prev-vf", "154-17", "sante-publique", "Prévention des pneumonies", "truefalse", 6,
    "Terrains à risque de pneumonie : vrai ou faux ?",
    ["Âge, BPCO, immunodépression, alcool"],
    ["Vaccins", "Terrain", "Risque"],
    "Facteurs d’hôte",
    "Terrains à risque : âge > 65 ans, comorbidités (BPCO, insuffisance cardiaque, diabète), immunodépression, alcoolisme, tabac, troubles de déglutition. Prévention : vaccins pneumocoque, grippe, COVID, VRS chez les plus âgés, arrêt du tabac.",
    CALV, saisie=vrai_faux("V L’alcoolisme majore le risque | L’alcoolisme protège des pneumonies",
                           "V Les troubles de déglutition exposent à l’inhalation | Les troubles de déglutition protègent des pneumonies",
                           "V Le vaccin antipneumococcique est recommandé chez l’immunodéprimé | Le vaccin antipneumococcique est déconseillé chez l’immunodéprimé")))
C(Carte("irb-w-hyg-masque", "154-18", "sante-publique", "Hygiène en collectivité", "single", 6,
    "Soignant enrhumé au contact de patients fragiles : mesure ?",
    ["Masque chirurgical"],
    ["Gouttelettes", "Protection", "Patients"],
    "Barrière",
    "En collectivité ou au contact de personnes fragiles, une personne présentant des symptômes respiratoires porte un masque chirurgical, se lave les mains (friction hydroalcoolique) et tousse dans le coude.",
    HAS, saisie=unique("+Masque chirurgical", "Antibiotique préventif", "Gants stériles", "Éviction des soignants pendant un mois")))
C(Carte("irb-w-diag-pneu-vf", "154-04", "signes", "Diagnostic d’une pneumonie", "truefalse", 6,
    "Diagnostic clinique d’une pneumonie : vrai ou faux ?",
    ["Fièvre, toux, foyer auscultatoire"],
    ["Crépitants", "Radiographie", "Sujet âgé"],
    "Confirmation",
    "La pneumonie associe fièvre, signes respiratoires et foyer auscultatoire ; la radiographie thoracique confirme le diagnostic. Chez le sujet âgé, le tableau est souvent trompeur (confusion, chute, sans fièvre).",
    SPILF, saisie=vrai_faux("V Des crépitants localisés orientent vers une pneumonie | Des ronchi diffus orientent vers une pneumonie",
                            "V La radiographie confirme le diagnostic | La radiographie n’apporte rien au diagnostic",
                            "V Le sujet âgé peut se présenter par une confusion | Le sujet âgé se présente par une fièvre élevée")))
C(Carte("irb-w-diag-bronch", "154-04", "maladies", "Diagnostic d’une bronchite", "single", 6,
    "Toux fébrile après rhume, auscultation normale, adulte sain : diagnostic ?",
    ["Bronchite aiguë"],
    ["Ronchi", "Virus", "Grosses bronches"],
    "Épidémie hivernale",
    "Bronchite aiguë : toux, parfois fébricule et brûlure rétrosternale, auscultation normale ou ronchi diffus, souvent après une rhinopharyngite. L’absence de signe de foyer et un terrain sain dispensent de radiographie.",
    HASB, saisie=unique("+Bronchite aiguë", "Pneumonie franche lobaire aiguë", "Embolie pulmonaire", "Exacerbation de BPCO chez un fumeur")))
C(Carte("irb-w-signes-bronchio", "154-05", "signes", "Signes de bronchiolite", "multi", 6,
    "Signes d’une bronchiolite du nourrisson ?",
    ["Rhinite, toux, sibilants, crépitants"],
    ["Wheezing", "Hiver", "Nourrisson"],
    "Obstruction distale",
    "Bronchiolite : rhinite puis toux, polypnée, signes de lutte, sibilants et/ou crépitants, chez un nourrisson de moins de 12 mois. Fièvre souvent modérée.",
    HAS, saisie=multiple("+Rhinite initiale", "+Sibilants", "+Crépitants fins", "Purpura des membres inférieurs", "Raideur méningée à la flexion de la nuque")))
C(Carte("irb-w-signes-pneu-enf", "154-05", "signes", "Pneumonie de l’enfant", "single", 6,
    "Enfant fébrile : signe clinique le plus évocateur de pneumonie ?",
    ["Polypnée"],
    ["Fréquence", "Respiration", "Seuil selon l’âge"],
    "Sensibilité",
    "Chez l’enfant fébrile, la polypnée (seuils selon l’âge : > 50/min avant 1 an, > 40/min de 1 à 5 ans) est le meilleur signe clinique de pneumonie ; l’auscultation est souvent pauvre.",
    HAS, saisie=unique("+Polypnée", "Rhinorrhée claire", "Otalgie", "Éruption maculopapuleuse du tronc et des membres")))
C(Carte("irb-w-gravite-bio", "154-06", "biologie", "Gravité d’une pneumonie", "single", 6,
    "Pneumonie : signe paraclinique de gravité ?",
    ["Lactates élevés"],
    ["Hypoperfusion", "Sepsis", "Gaz du sang"],
    "Choc",
    "Signes paracliniques de gravité : hypoxémie (SpO2 < 90 %), hypercapnie, lactates élevés, insuffisance rénale, thrombopénie, atteinte multilobaire ou bilatérale, épanchement.",
    SPILF, saisie=unique("+Lactates élevés", "CRP à 40 mg/L", "Éosinophilie modérée", "Hyperleucocytose isolée à 11 G/L sans autre anomalie")))
C(Carte("irb-w-germe-legio", "154-02", "germes", "Germes des pneumonies", "single", 6,
    "Pneumonie grave, troubles digestifs, hyponatrémie, exposition à de l’eau en aérosol : germe ?",
    ["Legionella pneumophila"],
    ["Antigénurie", "Climatisation", "Macrolide"],
    "Germe intracellulaire",
    "La légionellose évoque : pneumonie sévère, troubles digestifs et neurologiques, hyponatrémie, cytolyse, exposition à des aérosols. Diagnostic par antigénurie (sérogroupe 1), traitement par macrolide ou fluoroquinolone.",
    SPILF, saisie=unique("+Legionella pneumophila", "Haemophilus influenzae", "Streptococcus pyogenes", "Mycoplasma pneumoniae de l’adulte jeune")))
C(Carte("irb-w-reeval-delai", "154-15", "prises-en-charge", "Réévaluation d’une pneumonie", "single", 6,
    "Pneumonie traitée en ville : délai de réévaluation clinique ?",
    ["48 à 72 heures"],
    ["Apyrexie", "Échec", "Contrôle"],
    "Efficacité",
    "Toute pneumonie traitée est réévaluée à 48-72 h. Persistance de la fièvre : chercher une complication (épanchement, abcès), un germe non couvert ou un autre diagnostic.",
    SPILF, saisie=unique("+48 à 72 heures", "24 heures", "10 jours", "En fin de traitement seulement")))
C(Carte("irb-w-micro-ville", "154-08", "germes", "Documentation microbiologique", "single", 6,
    "Pneumonie sans gravité traitée en ville : examens microbiologiques ?",
    ["Pas d’examen"],
    ["Ambulatoire", "Probabiliste", "Terrain"],
    "Traitement empirique",
    "En ville, sans gravité ni terrain particulier, aucune documentation microbiologique n’est nécessaire. À l’hôpital : hémocultures, ECBC ; en réanimation ou si gravité : antigénuries pneumocoque et légionelle, PCR multiplex.",
    SPILF, saisie=unique("+Pas d’examen", "Hémocultures en ville", "Lavage bronchoalvéolaire", "Antigénurie légionelle chez chaque patient en ville")))
C(Carte("irb-w-echo-avantage", "154-09", "imagerie", "Échographie pleuropulmonaire", "single", 6,
    "Avantage principal de l’échographie pleuropulmonaire chez l’enfant ?",
    ["Absence d’irradiation"],
    ["Rayons", "Lit du patient", "Épanchement"],
    "Radioprotection",
    "L’échographie pleuropulmonaire, non irradiante et réalisable au lit, détecte consolidations et épanchements ; elle est particulièrement utile chez l’enfant.",
    HAS, saisie=unique("+Absence d’irradiation", "Meilleure analyse du médiastin", "Réalisation sous sédation", "Analyse fine de l’interstitium et des petites voies aériennes")))
C(Carte("irb-w-tdm-indic", "154-10", "imagerie", "Scanner thoracique", "single", 6,
    "Pneumonie : situation justifiant un scanner thoracique ?",
    ["Échec du traitement"],
    ["Complication", "Doute", "Abcès"],
    "Évolution défavorable",
    "Le scanner thoracique est indiqué en cas de doute diagnostique, d’échec ou de complication suspectée (abcès, empyème), d’immunodépression ou pour rechercher un obstacle.",
    SPILF, saisie=unique("+Échec du traitement", "PFLA typique du sujet jeune", "Bronchite aiguë", "Contrôle chez un patient guéri sans facteur de risque")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("irb-y-gr1", "154-06", "scores", "CRB-65 à 0", "single", 5,
    "Pneumonie, CRB-65 à 0, contexte favorable : prise en charge ?",
    ["Ambulatoire"],
    ["Score nul", "Domicile", "Réévaluation"],
    "Orientation",
    "CRB-65 : confusion, FR ≥ 30/min, PAS < 90 ou PAD ≤ 60 mmHg, âge ≥ 65 ans. 0 critère : prise en charge ambulatoire possible si le contexte n’est pas défavorable ; ≥ 1 critère : évaluation hospitalière.",
    SPILF, saisie=unique("+Ambulatoire", "Réanimation", "Hospitalisation en soins intensifs", "Unité de soins continus")))
C(Carte("irb-y-gr2", "154-06", "biologie", "Signes paracliniques", "multi", 5,
    "Pneumonie : signes paracliniques de gravité ?",
    ["Lactates élevés", "Insuffisance rénale", "Atteinte bilatérale"],
    ["Hypoperfusion", "Créatinine", "Radiographie"],
    "Paraclinique",
    "Signes paracliniques de gravité : hypoxémie, hyperlactatémie, insuffisance rénale aiguë, atteinte radiologique bilatérale ou multilobaire, leucopénie, thrombopénie.",
    SPILF, saisie=multiple("+Lactates élevés", "+Insuffisance rénale aiguë", "+Atteinte multilobaire", "Hyperleucocytose modérée isolée", "CRP à 40 mg/L")))
C(Carte("irb-y-gr3", "154-06", "signes", "Signes cliniques de gravité", "truefalse", 5,
    "Signes de gravité d’une pneumonie : vrai ou faux ?",
    ["Vrai"],
    ["Hypothermie", "Muscles", "Contexte"],
    "Clinique",
    "Signes cliniques de gravité : confusion, FR > 30/min, PAS < 90 mmHg, FC > 120/min, température < 35 ou > 40 °C, signes de lutte marqués ; un contexte défavorable (isolement, comorbidité) pèse aussi.",
    SPILF, saisie=vrai_faux("V Une température < 35 °C est un signe de gravité | Une température < 35 °C est rassurante",
                            "V Des signes de lutte marqués sont un signe de gravité | Des signes de lutte sont normaux dans la pneumonie",
                            "V L’isolement social pèse dans l’orientation | L’isolement social est sans effet sur l’orientation")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("irb-z-si1", "154-05", "seuils", "Polypnée de l’enfant", "match", 5,
    "Associez l’âge au seuil de polypnée chez l’enfant.",
    ["Moins de 2 mois : 60/min", "2 à 12 mois : 50/min", "1 à 5 ans : 40/min"],
    ["Fréquence", "Nourrisson", "OMS"],
    "Seuils",
    "La polypnée est le meilleur signe clinique de pneumonie chez l’enfant : > 60/min avant 2 mois, > 50/min de 2 à 12 mois, > 40/min de 1 à 5 ans (OMS).",
    HASB, saisie=appariement(("Avant 2 mois", "> 60/min"), ("De 2 à 12 mois", "> 50/min"), ("De 1 à 5 ans", "> 40/min"))))
C(Carte("irb-z-si2", "154-05", "maladies", "Définition de la bronchiolite", "truefalse", 4,
    "Bronchiolite aiguë : vrai ou faux ?",
    ["Vrai"],
    ["Virus", "Âge", "Hiver"],
    "Définition",
    "La bronchiolite est le premier épisode de dyspnée sifflante (ou crépitante) d’origine virale du nourrisson de moins de 12 mois, en période épidémique, après une rhinite.",
    HAS, saisie=vrai_faux("V Elle touche le nourrisson de moins de 12 mois | Elle touche surtout l’adolescent",
                          "V C’est un premier épisode sifflant | C’est le troisième épisode sifflant",
                          "V Elle survient en période épidémique | Elle survient surtout en été chez l’adulte")))
C(Carte("irb-z-si3", "154-05", "signes", "Pneumonie de l’adulte", "multi", 5,
    "Pneumonie de l’adulte : signes cliniques en faveur, face à une bronchite ?",
    ["Fièvre > 37,8 °C", "Tachycardie > 100/min", "Foyer de crépitants"],
    ["Température", "Pouls", "Auscultation"],
    "Clinique",
    "En faveur d’une pneumonie : fièvre > 37,8 °C, tachycardie > 100/min, polypnée > 25/min, douleur thoracique, signes en foyer (crépitants localisés) ; la bronchite aiguë donne une toux sans signe de foyer.",
    SPILF, saisie=multiple("+Fièvre > 37,8 °C", "+Tachycardie > 100/min", "+Foyer de crépitants", "Toux sèche isolée sans fièvre", "Rhinorrhée claire")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("irb-s-g1", "154-02", "germes", "Pneumocoque", "single", 5,
    "Pneumonie communautaire : pourquoi le pneumocoque est-il couvert par l’antibiothérapie probabiliste ?",
    ["Premier germe et le plus grave"],
    ["Mortalité", "Fréquence", "Amoxicilline"],
    "Germes",
    "Le pneumocoque est le premier germe des pneumonies communautaires de l’adulte et le plus létal : il est toujours couvert par l’antibiothérapie probabiliste (amoxicilline) ; autres agents : bactéries atypiques (Mycoplasma, Legionella), virus (grippe, SARS-CoV-2), Haemophilus.",
    SPILF, saisie=unique("+Premier germe et le plus grave", "Résistant aux bêtalactamines", "Seulement chez l’enfant", "Germe intracellulaire non cultivable")))
C(Carte("irb-s-g2", "154-02", "germes", "Mycoplasma", "single", 5,
    "Pneumonie progressive de l’adulte jeune, toux sèche, contexte épidémique familial : germe ?",
    ["Mycoplasma pneumoniae"],
    ["Atypique", "Macrolide", "Intracellulaire"],
    "Germes",
    "Mycoplasma pneumoniae : adulte jeune, début progressif, toux sèche, signes extrapulmonaires, petites épidémies familiales ou en collectivité ; résistant aux bêtalactamines (macrolide).",
    SPILF, saisie=unique("+Mycoplasma pneumoniae", "Streptococcus pneumoniae", "Klebsiella pneumoniae", "Staphylococcus aureus")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("irb-j-bro1", "154-14", "medicaments", "Bronchite aiguë : AINS", "single", 5,
    "Bronchite aiguë de l’adulte sain : place des AINS ?",
    ["Non recommandés"],
    ["Inflammation", "Symptômes"],
    "Conduite",
    "Bronchite aiguë de l’adulte sain : virale dans la grande majorité des cas ; ni antibiotique, ni AINS, ni corticoïde ; antitussif seulement si toux gênante ; une expectoration purulente ne justifie pas d’antibiotique.",
    SPILF, saisie=unique("+Non recommandés", "À dose anti-inflammatoire 5 jours", "En relais du paracétamol", "Si expectoration purulente")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("irb-h-atb1", "154-13", "medicaments", "Pneumonie de l’enfant : dose", "single", 5,
    "Pneumonie de l’enfant : posologie d’amoxicilline ?",
    ["80-100 mg/kg/j"],
    ["Pneumocoque", "Prises"],
    "Traitement",
    "Chez l’enfant, la pneumonie se traite par amoxicilline 80-100 mg/kg/j en 2 à 3 prises (cible : pneumocoque), macrolide si suspicion de bactérie atypique après 3 ans. Adulte sain : amoxicilline 1 g × 3/j, 5 jours si évolution favorable.",
    SPILF, saisie=unique("+80-100 mg/kg/j", "25 mg/kg/j", "150-200 mg/kg/j", "50 mg/kg/j")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("irb-g-pl1", "154-12", "germes", "Pleuropneumopathie de l’enfant : germe", "single", 6,
    "Pleuropneumopathie de l’enfant après varicelle : germe à couvrir ?",
    ["Streptocoque du groupe A"],
    ["Varicelle", "Toxine"],
    "Germe",
    "Pleuropneumopathie de l’enfant : pneumocoque surtout, streptocoque du groupe A (notamment après varicelle), staphylocoque doré (PVL) ; radiographie : opacité avec ligne bordante, comblement du cul-de-sac ; échographie pleurale ; avis spécialisé.",
    SPILF, saisie=unique("+Streptocoque du groupe A", "Mycoplasma pneumoniae", "Haemophilus influenzae b", "Bordetella pertussis")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("irb-e-nour1", "154-18", "prises-en-charge", "Nourrisson en période épidémique", "single", 4,
    "Bronchiolite : mesure préventive pour les nourrissons en période épidémique ?",
    ["Limiter les contacts"],
    ["Collectivité", "VRS", "Fratrie"],
    "Mesure",
    "Mesures d’hygiène en collectivité : lavage des mains, masque si symptômes, mouchoirs à usage unique, aération, limitation des contacts des nourrissons en période épidémique, éviction temporaire selon la pathologie.",
    HASB, saisie=unique("+Limiter les contacts", "Antibioprophylaxie", "Kinésithérapie", "Corticoïdes inhalés")))
C(Carte("irb-e-rx1", "154-07", "imagerie", "Bronchiolite : radio", "single", 5,
    "Bronchiolite : situation justifiant une radiographie thoracique ?",
    ["Doute diagnostique"],
    ["Complication", "Atypique", "Différentiel"],
    "Indication",
    "La bronchiolite est un diagnostic clinique : radiographie seulement en cas de doute diagnostique (diagnostic différentiel), de forme grave ou de complication suspectée.",
    HASB, saisie=unique("+Doute diagnostique", "Premier épisode", "Fièvre à 38 °C", "Toux sèche")))
C(Carte("irb-e-reev1", "154-15", "etiologies", "Échec de PAC : épanchement", "single", 5,
    "PAC, fièvre persistante à 72 h, matité de la base : complication ?",
    ["Pleurésie"],
    ["Ponction", "Épanchement", "Échographie"],
    "Complication",
    "Persistance de la fièvre à 72 h : germe non couvert ou résistant, complication (épanchement pleural, abcès), obstacle, autre diagnostic ; radiographie, ponction pleurale si épanchement.",
    SPILF, saisie=unique("+Pleurésie", "Asthme", "Embolie graisseuse", "Pneumothorax")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("irb-b-vac1", "154-17", "sante-publique", "Vaccin pneumococcique adulte", "single", 4,
    "Vaccin pneumococcique de l’adulte à risque (2025) ?",
    ["Conjugué 20-valent"],
    ["VPC20", "Dose unique"],
    "Vaccin",
    "Depuis 2025 : vaccin pneumococcique conjugué 20-valent (VPC20), ou 21-valent (VPC21) depuis 2026, une dose, pour les adultes à risque et tous les adultes de 65 ans et plus ; grippe annuelle ; arrêt du tabac. Terrains : âge, BPCO, insuffisance cardiaque, alcool, immunodépression.",
    CALV, saisie=unique("+Conjugué 20-valent", "Polyosidique 23-valent", "Conjugué 13-valent puis 23", "Vaccin vivant atténué")))
C(Carte("irb-b-vac2", "154-17", "sante-publique", "Âge de la vaccination pneumococcique", "single", 5,
    "Vaccin pneumococcique : âge recommandé chez tous les adultes ?",
    ["65 ans et plus"],
    ["Calendrier 2025", "Population"],
    "Âge",
    "Le calendrier 2026 recommande une dose de VPC20 ou de VPC21 pour tous les adultes de 65 ans et plus, et pour les adultes à risque quel que soit l’âge.",
    CALV, saisie=unique("+65 ans et plus", "50 ans et plus", "75 ans et plus", "80 ans et plus")))
C(Carte("irb-b-doc1", "154-08", "biologie", "PAC ambulatoire", "single", 4,
    "PAC sans gravité en ville : documentation microbiologique ?",
    ["Pas nécessaire"],
    ["Ambulatoire", "Probabiliste"],
    "Examens",
    "PAC sans gravité ni terrain particulier traitée en ville : aucune documentation microbiologique n’est nécessaire. À l’hôpital : hémocultures, ECBC, antigénuries (légionelle, pneumocoque) ; en réanimation : prélèvement profond, PCR multiplex (virus, atypiques).",
    SPILF, saisie=unique("+Pas nécessaire", "Hémocultures", "ECBC", "Antigénurie légionelle")))
C(Carte("irb-b-doc2", "154-08", "biologie", "PAC en réanimation", "single", 5,
    "PAC en réanimation intubée : prélèvement ?",
    ["Prélèvement profond"],
    ["LBA", "Aspiration"],
    "Documentation",
    "En réanimation, la documentation est maximale : hémocultures, antigénuries, prélèvement respiratoire profond (aspiration trachéale, LBA), PCR multiplex virus et bactéries atypiques.",
    SPILF, saisie=unique("+Prélèvement profond", "ECBC simple", "Examen direct des urines", "Sérologies seules")))
C(Carte("irb-b-eco1", "154-09", "imagerie", "Échographie pulmonaire de l’enfant", "single", 4,
    "Pneumonie de l’enfant : intérêt de l’échographie pleuro-pulmonaire ?",
    ["Évite l’irradiation"],
    ["Au lit", "Consolidation"],
    "Imagerie",
    "L’échographie pleuro-pulmonaire est très utile chez l’enfant : non irradiante, réalisable au lit, elle détecte consolidations et épanchements pleuraux et guide la ponction.",
    HAS, saisie=unique("+Évite l’irradiation", "Remplace l’examen clinique", "Inutile avant 15 ans", "Plus sensible que le scanner au sommet")))
C(Carte("irb-b-eco2", "154-09", "imagerie", "Échographie et épanchement", "multiple", 5,
    "Ce que détecte l’échographie pleuro-pulmonaire ?",
    ["Consolidation", "Épanchement pleural", "Guidage de ponction"],
    ["Au lit", "Bronchogramme"],
    "Apports",
    "Échographie pleuro-pulmonaire : consolidation (bronchogramme aérien), épanchement pleural (quantité, cloisons), guidage de ponction, au lit du patient.",
    HAS, saisie=multiple("+Consolidation", "+Épanchement pleural", "+Guidage de ponction", "Nodule central profond", "Emphysème centrolobulaire")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("pnp-m-dg1", "154-04", "signes", "Bronchite ou pneumonie", "match", 5,
    "Associer infection respiratoire et signe",
    ["Associer"],
    ["Clinique", "Radiographie"],
    "Distinction",
    "Bronchite aiguë : souvent après une rhinopharyngite, toux, brûlure rétrosternale, auscultation normale ou râles bronchiques ; un terrain sain dispense de radiographie. Pneumonie : fièvre, polypnée, foyer de crépitants, souffle tubaire. Bronchiolite du nourrisson : sibilants, crépitants, détresse respiratoire. Chez le sujet âgé, le tableau est souvent trompeur.",
    SPILF, saisie=appariement(("Bronchite aiguë", "Brûlure rétrosternale"), ("Pneumonie", "Souffle tubaire"), ("Bronchiolite", "Sibilants du nourrisson"))))

# --- couverture 2026-12 (vague 16) ---
C(Carte("irb-r-cpl1", "154-16", "complications", "Complications de la pneumonie", "match", 4,
    "Associer complication de la PAC et type",
    ["Associer"],
    ["Plèvre", "Terrain"],
    "Complications",
    "Complications locales : épanchement pleural, empyème, abcès pulmonaire ; générales : sepsis, choc, SDRA, décompensation d’une comorbidité (insuffisance cardiaque, BPCO, diabète).",
    SPILF, saisie=appariement(("Empyème", "Locale"), ("Choc septique", "Générale"), ("Insuffisance cardiaque", "Décompensation"), ("Abcès pulmonaire", "Parenchymateuse"))))
C(Carte("irb-r-def1", "154-01", "maladies", "Infections respiratoires basses : cadres", "single", 4,
    "Toux fébrile, pas de foyer radiologique ni auscultatoire : diagnostic ?",
    ["Bronchite aiguë"],
    ["Foyer", "Antibiotique"],
    "Nosologie",
    "Bronchite aiguë (virale, pas d’antibiotique) vs pneumonie (foyer radiologique) ; la distinction conditionne l’antibiothérapie ; autres cadres : exacerbation de BPCO, coqueluche, bronchiolite chez le nourrisson.",
    HAS, saisie=unique("+Bronchite aiguë", "Pneumonie franche lobaire", "Pleurésie", "Abcès pulmonaire")))
C(Carte("irb-r-pfla1", "154-11", "imagerie", "Pneumonie franche lobaire aiguë", "multiple", 4,
    "PFLA : éléments typiques ?",
    ["Opacité alvéolaire systématisée", "Bronchogramme aérien", "Début brutal", "Herpès labial"],
    ["Pneumocoque", "Lobe"],
    "Radiographie",
    "Pneumocoque : début brutal, fièvre élevée, douleur thoracique, herpès labial ; radiographie : opacité alvéolaire dense systématisée avec bronchogramme aérien (bronches aérées dans des alvéoles comblées).",
    SPILF, saisie=multiple("+Opacité alvéolaire systématisée", "+Bronchogramme aérien", "+Début brutal", "+Herpès labial", "Opacités réticulaires bilatérales", "Début progressif sur 3 semaines")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("irb-t-phy1", "154-03", "mecanismes", "Infections respiratoires basses : mécanisme", "single", 4,
    "Pneumonie communautaire : mécanisme principal ?",
    ["Micro-inhalation oropharyngée"],
    ["Défenses", "Colonisation"],
    "Physiopathologie",
    "Les infections respiratoires basses résultent surtout de la micro-inhalation de germes colonisant l’oropharynx, favorisée par l’altération des défenses (clairance mucociliaire, toux, immunité) ; plus rarement inhalation d’aérosols ou voie hématogène.",
    SPILF, saisie=unique("+Micro-inhalation oropharyngée", "Voie hématogène", "Contiguïté depuis un foyer pleural", "Voie lymphatique")))
C(Carte("irb-t-phy2", "154-03", "mecanismes", "Défenses respiratoires", "multiple", 4,
    "Altération des défenses respiratoires : facteurs ?",
    ["Tabac", "Troubles de déglutition", "Alcoolisme"],
    ["Mucociliaire", "Toux"],
    "Physiopathologie",
    "Facteurs altérant les défenses : tabac (clairance mucociliaire), troubles de déglutition et de conscience (inhalation), alcoolisme, BPCO, immunodépression, infection virale préalable.",
    SPILF, saisie=multiple("+Tabac", "+Troubles de déglutition", "+Alcoolisme", "Activité physique", "Vaccination")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("irb-c-ag1", "154-02", "germes", "Pneumonie à légionelle", "multiple", 3,
    "Légionellose : arguments d’orientation ?",
    ["Exposition à des aérosols", "Troubles digestifs", "Fièvre élevée"],
    ["Atypique", "Eau"],
    "Orientation",
    "Légionellose : exposition à des aérosols (eau chaude, climatisation), fièvre élevée, troubles digestifs et neurologiques, hyponatrémie, cytolyse ; antigénurie ; pas couverte par l’amoxicilline. Mycoplasme : sujet jeune, petites épidémies familiales. Pneumocoque : il est toujours couvert par l’antibiothérapie probabiliste. Virus : grippe, VRS, SARS-CoV-2.",
    SPILF, saisie=multiple("+Exposition à des aérosols", "+Troubles digestifs", "+Fièvre élevée", "Épidémie en crèche", "Début progressif sur 3 semaines")))
C(Carte("irb-c-ag2", "154-02", "germes", "Germe et pneumonie", "match", 3,
    "Germe de pneumonie et argument : appariez.",
    ["Appariement"],
    ["Poumon", "Orientation"],
    "Germes",
    "Pneumocoque : début brutal, le plus fréquent, couvert par toute antibiothérapie probabiliste. Mycoplasme : sujet jeune, petites épidémies familiales. Légionelle : aérosols, troubles digestifs. Bronchiolite du nourrisson : VRS.",
    SPILF, saisie=appariement(("Pneumocoque", "Début brutal"), ("Mycoplasme", "Épidémie familiale"), ("Légionelle", "Aérosols d’eau"), ("VRS", "Bronchiolite du nourrisson"))))
C(Carte("irb-c-ag3", "154-02", "germes", "Germe le plus fréquent", "unique", 2,
    "Pneumonie communautaire de l’adulte : germe le plus fréquent ?",
    ["Pneumocoque"],
    ["Poumon", "Fréquence"],
    "Épidémiologie",
    "Le pneumocoque est le plus fréquent et le plus grave ; il est couvert par l’antibiothérapie probabiliste.",
    SPILF, saisie=unique("+Pneumocoque", "Légionelle", "Mycoplasme", "Staphylocoque doré")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("irb-s2-ppn1", "154-15", "prises-en-charge", "Pneumonie de l’enfant : échec", "multiple", 3,
    "Fièvre persistante à 72 h d’antibiotique chez l’enfant : démarche ?",
    ["Réexamen clinique", "Radiographie thoracique", "Échographie pleurale si épanchement", "Ponction pleurale si épanchement"],
    ["Enfant", "Poumon"],
    "Réévaluation",
    "Persistance de la fièvre à 72 h ou douleur doivent faire rechercher une pleuropneumopathie (ligne bordante à la radiographie) ; l’échographie précise l’épanchement, recherche des cloisons et guide une éventuelle ponction ; drainage selon l’abondance. Évoquer aussi un germe résistant ou atypique, un abcès ou un corps étranger.",
    SPILF, saisie=multiple("+Réexamen clinique", "+Radiographie thoracique", "+Échographie pleurale si épanchement", "+Ponction pleurale si épanchement", "Arrêt de l’antibiotique", "Ajout d’un corticoïde")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("irb-w2-doc1", "154-08", "germes", "Documentation microbiologique des PAC", "match", 3,
    "Associer chaque situation de pneumonie au niveau de documentation.",
    ["Appariement"],
    ["Poumon", "Microbiologie"],
    "Selon la gravité",
    "PAC sans gravité ni terrain particulier traitée en ville : pas d’examen microbiologique. Hospitalisation : hémocultures, ECBC, antigénuries pneumocoque et Legionella. En réanimation, la documentation est maximale : prélèvements profonds (LBA), PCR multiplex virales et bactéries atypiques.",
    SPILF, saisie=appariement(("PAC traitée en ville", "Pas de prélèvement"), ("PAC hospitalisée", "Hémocultures et antigénuries"), ("PAC en réanimation", "Prélèvements profonds et PCR"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("irb-x2-eco1", "154-09", "imagerie", "Échographie pleuro-pulmonaire", "truefalse", 2,
    "Échographie pleuro-pulmonaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poumon", "Enfant"],
    "Échographie",
    "Échographie pleuro-pulmonaire : non irradiante, réalisable au lit, particulièrement utile chez l’enfant ; elle détecte un épanchement pleural et une condensation (hépatisation avec bronchogramme aérien), et guide la ponction.",
    SPILF, saisie=vrai_faux("V Réalisable au lit | Réalisable en salle dédiée", "V Bronchogramme aérien visible | Bronchogramme invisible en échographie", "V Non irradiante | Irradiante")))
C(Carte("irb-x2-phy1", "154-03", "mecanismes", "Physiopathologie des pneumonies", "unique", 2,
    "Pneumonie : mécanisme d’infection le plus fréquent ?",
    ["Micro-inhalation oropharyngée"],
    ["Poumon", "Germe"],
    "Voie",
    "Les infections respiratoires basses résultent surtout de la micro-inhalation de germes colonisant l’oropharynx, favorisée par l’altération des défenses (clairance mucociliaire, tabac, infection virale préalable, troubles de déglutition) ; plus rarement inhalation d’aérosols (légionelle, tuberculose) ou voie hématogène.",
    SPILF, saisie=unique("+Micro-inhalation oropharyngée", "Voie hématogène", "Inoculation directe", "Extension depuis la cavité pleurale")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("irb-a3-toux1", "154-14", "prises-en-charge", "Bronchite aiguë : durée de la toux", "unique", 2,
    "Bronchite aiguë : durée habituelle de la toux à annoncer ?",
    ["10 à 15 jours, parfois plus"],
    ["Bronches", "Viral"],
    "Durée",
    "La bronchite aiguë de l’adulte sain est virale dans la grande majorité des cas : ni antibiotique, ni AINS, ni corticoïde, ni mucolytique ; une expectoration purulente ne justifie pas d’antibiotique ; information sur la durée de la toux (guérison spontanée en 10 à 15 jours, parfois plus) ; antalgique-antipyrétique si besoin.",
    SPILF, saisie=unique("+10 à 15 jours, parfois plus", "2 à 3 jours", "Moins de 48 heures", "Au moins 3 mois, souvent davantage")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("irb-b3-ppe1", "154-12", "imagerie", "Pleuropneumopathie : échographie", "unique", 2,
    "Pleuropneumopathie de l’enfant : intérêt de l’échographie pleurale ?",
    ["Cloisons et guidage de ponction"],
    ["Plèvre", "Enfant"],
    "Intérêt",
    "Une fièvre persistante au-delà de 48-72 h sous antibiotique adapté ou une douleur doivent faire rechercher une pleuropneumopathie (ligne bordante à la radiographie). L’échographie pleurale quantifie l’épanchement, recherche des cloisons et guide une éventuelle ponction ; drainage selon l’abondance ; après varicelle, couvrir le streptocoque du groupe A.",
    CALV, saisie=unique("+Cloisons et guidage de ponction", "Remplace la radiographie initiale", "Mesure de la CRP pleurale", "Diagnostic du germe")))
C(Carte("irb-b3-atyp1", "154-13", "medicaments", "Pneumonie de l’enfant : atypique", "unique", 2,
    "Pneumonie de l’enfant de plus de 3 ans, bactérie atypique suspectée : antibiotique ?",
    ["Macrolide"],
    ["Poumon", "Enfant"],
    "Atypique",
    "Pneumonie de l’enfant : amoxicilline 80-100 mg/kg/j, 5 jours si évolution favorable, jusqu’à 7 jours si amélioration plus lente ; macrolide si suspicion de bactérie atypique (mycoplasme) après 3 ans ; amoxicilline-acide clavulanique si post-grippale. Bronchiolite : traitement symptomatique (désobstruction nasale, fractionnement).",
    SPILF, saisie=unique("+Macrolide", "Amoxicilline", "Ceftriaxone", "Fluoroquinolone")))
C(Carte("irb-b3-leg1", "154-02", "biologie", "Légionellose : antigénurie", "truefalse", 2,
    "Légionellose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pneumonie", "Aérosols"],
    "Diagnostic",
    "Pneumocoque : premier germe des PAC, il est toujours couvert par l’antibiothérapie probabiliste (gravité). Légionellose : exposition à des aérosols, troubles digestifs, hyponatrémie, cytolyse ; diagnostic par antigénurie (sérogroupe 1), traitement par macrolide ou fluoroquinolone ; déclaration obligatoire. Mycoplasme : adulte jeune, contexte épidémique, bactéries atypiques.",
    SPILF, saisie=vrai_faux("V Antigénurie : sérogroupe 1 | Antigénurie : tous les sérogroupes", "V Macrolide efficace | Amoxicilline efficace", "V Hyponatrémie évocatrice | Hypernatrémie évocatrice")))
C(Carte("irb-b3-eche1", "154-15", "prises-en-charge", "Échec de PAC : causes", "multiple", 2,
    "Pneumonie, fièvre persistante à 72 h : causes à évoquer ?",
    ["Pleurésie", "Germe atypique", "Abcès pulmonaire"],
    ["Poumon", "Fièvre"],
    "Échec",
    "Persistance de la fièvre à 72 h : réexamen clinique et radiographie ; causes : germe non couvert (atypique) ou résistant, complication (pleurésie, abcès), obstacle bronchique, autre diagnostic (embolie, néoplasie), mauvaise observance ; pleuropneumopathie : ligne bordante, échographie qui guide une éventuelle ponction et recherche des cloisons.",
    SPILF, saisie=multiple("+Pleurésie", "+Germe atypique", "+Abcès pulmonaire", "Virose intercurrente bénigne", "Allergie au paracétamol")))

# --- couverture 2026-12 (vague 35) ---

# --- couverture 2026-12 (vague 36) ---
C(Carte("irb-d3-def1", "154-03", "mecanismes", "IRB : défenses", "multiple", 2,
    "Pneumonie : facteurs altérant les défenses respiratoires ?",
    ["Tabagisme", "Troubles de déglutition", "Infection virale préalable"],
    ["Poumon", "Défenses"],
    "Facteurs",
    "Les infections respiratoires basses résultent surtout de la micro-inhalation de germes colonisant l’oropharynx, plus rarement de l’inhalation d’aérosols ou d’une dissémination hématogène, favorisée par l’altération des défenses : tabac (clairance mucociliaire), alcool, troubles de déglutition et de conscience, infection virale préalable, BPCO, immunodépression.",
    SPILF, saisie=multiple("+Tabagisme", "+Troubles de déglutition", "+Infection virale préalable", "Vaccination antigrippale", "Activité physique")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("irb-e3-bron1", "154-16", "complications", "Bronchiolite : complications", "multiple", 2,
    "Bronchiolite du nourrisson : complications aiguës ?",
    ["Apnées", "Difficultés alimentaires", "Otite moyenne aiguë"],
    ["Nourrisson", "Respiration"],
    "Complications",
    "Complications de la bronchiolite : déshydratation et difficultés alimentaires, apnées (prématuré, < 6 semaines), insuffisance respiratoire aiguë, surinfection bactérienne (otite moyenne aiguë fréquente, pneumonie), atélectasie ; à distance : épisodes sifflants récidivants.",
    HAS, saisie=multiple("+Apnées", "+Difficultés alimentaires", "+Otite moyenne aiguë", "Bronchectasies dès le premier épisode", "Asthme sévère systématique")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("irb-f3-ppn1", "154-12", "prises-en-charge", "Pleuropneumopathie de l’enfant : traitement", "multiple", 3,
    "Pleuropneumopathie purulente de l’enfant : traitement ?",
    ["Antibiothérapie intraveineuse prolongée", "Drainage si épanchement mal toléré", "Hospitalisation"],
    ["Enfant", "Plèvre"],
    "Traitement",
    "Pleuropneumopathie de l’enfant : opacité avec ligne bordante et comblement du cul-de-sac ; germes : pneumocoque, streptocoque du groupe A (varicelle), S. aureus ; échographie pleurale (cloisons, guidage) ; traitement : hospitalisation, antibiothérapie IV prolongée (céfotaxime ± anti-staphylococcique/toxinique : clindamycine ou rifampicine), ponction ou drainage si épanchement abondant ou mal toléré, kinésithérapie.",
    HAS, saisie=multiple("+Antibiothérapie intraveineuse prolongée", "+Drainage si épanchement mal toléré", "+Hospitalisation", "Corticothérapie de première intention", "Abstention thérapeutique")))
C(Carte("irb-f3-bron1", "154-14", "prises-en-charge", "Bronchite aiguë : signes faisant reconsidérer", "multiple", 2,
    "Bronchite aiguë présumée : signes faisant évoquer une pneumonie ?",
    ["Fièvre persistante au-delà de 3 jours", "Crépitants en foyer", "Polypnée"],
    ["Toux", "Poumon"],
    "Pneumonie",
    "Bronchite aiguë de l’adulte sain : virale, traitement symptomatique seul (ni antibiotique, ni AINS, ni corticoïde, ni mucolytique), toux pouvant durer 2-3 semaines ; reconsidérer le diagnostic si fièvre élevée persistante au-delà de 3 jours, polypnée, tachycardie, signes auscultatoires en foyer, altération de l’état général : radiographie thoracique (pneumonie) ; terrain : BPCO (exacerbation).",
    SPILF, saisie=multiple("+Fièvre persistante au-delà de 3 jours", "+Crépitants en foyer", "+Polypnée", "Expectoration purulente isolée", "Toux sèche isolée")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("irb-h3-tdm1", "154-10", "imagerie", "Infection respiratoire basse : scanner", "multiple", 2,
    "Pneumonie : indications du scanner thoracique ?",
    ["Radiographie douteuse", "Évolution défavorable sous traitement", "Immunodépression"],
    ["Poumon", "Infection"],
    "Scanner",
    "Le scanner thoracique est indiqué en cas de doute diagnostique (radiographie douteuse ou normale avec forte suspicion), d’évolution défavorable (complication, abcès, épanchement) ou de terrain particulier (immunodépression).",
    SPILF, saisie=multiple("+Radiographie douteuse", "+Évolution défavorable sous traitement", "+Immunodépression", "Pneumonie typique du sujet jeune", "Bronchite aiguë")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("irb-j3-reev1", "154-15", "complications", "Pneumonie de l’enfant : réévaluation", "truefalse", 2,
    "Pneumonie de l’enfant non améliorée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Poumon"],
    "Réévaluation",
    "Toute pneumonie traitée est réévaluée à 48-72 h ; persistance de la fièvre à 72 h et douleur doivent faire rechercher une pleuropneumopathie (ligne bordante à la radiographie), un abcès ou un corps étranger ; échographie pleurale qui guide une éventuelle ponction, recherche des cloisons, drainage selon l’abondance.",
    SPILF, saisie=vrai_faux("V Réévaluation à 48-72 h | Réévaluation à 10 jours", "V Fièvre persistante : chercher une pleurésie | Fièvre persistante : arrêter l’antibiotique", "F Échographie pleurale sans intérêt | Échographie pleurale guidant la ponction")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("irb-k3-phy1", "154-03", "mecanismes", "Infections respiratoires basses : mécanismes", "match", 2,
    "Associer chaque voie de contamination à son exemple",
    ["Appariement"],
    ["Poumon", "Germe"],
    "Voies",
    "Les infections respiratoires basses résultent surtout de la micro-inhalation de germes colonisant l’oropharynx, favorisée par l’altération des défenses (clairance mucociliaire, toux, immunité, infection virale préalable) ; plus rarement inhalation d’aérosols (légionelle, tuberculose) ou dissémination hématogène (staphylocoque).",
    SPILF, saisie=appariement(("Micro-inhalation oropharyngée", "Pneumocoque"), ("Inhalation d’aérosols", "Légionelle"), ("Voie hématogène", "Staphylocoque sur cathéter"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("irb-l3-ppe1", "154-12", "complications", "Pleuropneumopathie de l’enfant", "truefalse", 2,
    "Pleuropneumopathie de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Plèvre"],
    "Pleuropneumopathie",
    "Une fièvre persistante au-delà de 48-72 h sous antibiotique adapté et une douleur doivent faire rechercher une pleuropneumopathie (ligne bordante à la radiographie, échographie pleurale qui guide une éventuelle ponction) ; germes : pneumocoque, streptocoque du groupe A (notamment après varicelle), staphylocoque ; traitement : céfotaxime ± anti-staphylococcique/antitoxinique (clindamycine), drainage si épanchement abondant.",
    SPILF, saisie=vrai_faux("V Fièvre persistante sous antibiotique adapté | Fièvre résolutive en 24 h", "V Streptocoque A après varicelle | Mycoplasme après varicelle", "F Échographie pleurale inutile | Échographie pleurale guidant la ponction")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("irb-n3-tdm1", "154-10", "imagerie", "Infection respiratoire basse : scanner", "multiple", 2,
    "Infection respiratoire basse : indications du scanner thoracique ?",
    ["Radiographie normale avec forte suspicion", "Évolution défavorable sous traitement", "Immunodépression", "Suspicion d’épanchement compliqué"],
    ["Poumon", "Scanner"],
    "Scanner",
    "Le scanner thoracique est indiqué en cas de doute diagnostique (radiographie normale avec forte suspicion, ou difficile à interpréter), d’évolution défavorable (abcès, épanchement compliqué), de terrain particulier (immunodépression), de suspicion d’embolie pulmonaire ou de cancer sous-jacent ; non systématique dans la pneumonie typique.",
    SPILF, saisie=multiple("+Radiographie normale avec forte suspicion", "+Évolution défavorable sous traitement", "+Immunodépression", "+Suspicion d’épanchement compliqué", "Pneumonie typique d’évolution favorable", "Toux isolée de 3 jours sans fièvre")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("irb-s3-sym1", "154-14", "prises-en-charge", "Bronchite aiguë : traitement", "unique", 2,
    "Bronchite aiguë de l’adulte sain : traitement recommandé ?",
    ["Symptomatique seul"],
    ["Toux", "Virus"],
    "Traitement",
    "La bronchite aiguë de l’adulte sain est virale dans la grande majorité des cas : traitement symptomatique seul, sans antibiotique ni corticoïde ni AINS ; une expectoration purulente ne justifie pas d’antibiotique ; information sur la durée de la toux (jusqu’à 2-3 semaines) ; réévaluer si fièvre persistante ou signes de pneumonie.",
    SPILF, saisie=unique("+Symptomatique seul", "Amoxicilline 7 jours", "Corticoïdes oraux", "Fluoroquinolone")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("irb-t3-bro1", "154-01", "medicaments", "Bronchite aiguë : antibiotique", "unique", 2,
    "Bronchite aiguë de l’adulte sain : antibiothérapie ?",
    ["Non indiquée"],
    ["Bronches", "Virus"],
    "Antibiothérapie",
    "Infections respiratoires basses : bronchite aiguë (virale, pas de foyer radiologique, pas d’antibiotique chez l’adulte sain), pneumonie (foyer radiologique, antibiothérapie), exacerbation de BPCO, bronchiolite, coqueluche ; la distinction bronchite-pneumonie conditionne l’antibiothérapie.",
    SPILF, saisie=unique("+Non indiquée", "Amoxicilline 7 jours", "Macrolide systématique", "Fluoroquinolone")))
C(Carte("irb-t3-lb1", "154-12", "imagerie", "Pleuropneumopathie : radiographie", "unique", 2,
    "Radiographie de l’enfant : signe d’épanchement pleural associé à une pneumopathie ?",
    ["Ligne bordante"],
    ["Plèvre", "Enfant"],
    "Signe",
    "Pleuropneumopathie de l’enfant : une fièvre persistante sous antibiotique et une douleur doivent faire rechercher une pleuropneumopathie ; radiographie : opacité avec comblement du cul-de-sac, ligne bordante à la radiographie ; échographie pleurale ; germes : pneumocoque, staphylocoque doré (après varicelle) : céfotaxime ± anti-staphylococcique/toxinique, ponction ou drainage si besoin.",
    SPILF, saisie=unique("+Ligne bordante", "Bronchogramme aérique", "Lignes de Kerley", "Image en grelot")))
C(Carte("irb-t3-prv1", "154-17", "prises-en-charge", "Pneumonie : prévention", "multiple", 2,
    "Adulte à risque de pneumonie : mesures de prévention ?",
    ["Vaccination antipneumococcique", "Vaccination antigrippale", "Arrêt du tabac"],
    ["Poumon", "Prévention"],
    "Prévention",
    "Terrains à risque de pneumonie : âge, BPCO, insuffisance cardiaque, immunodépression, alcool, troubles de déglutition ; prévention : vaccination antipneumococcique (schéma depuis 2025), antigrippale annuelle, contre la COVID et le VRS selon l’âge, sevrage tabagique ; arrêt du tabac.",
    HAS, saisie=multiple("+Vaccination antipneumococcique", "+Vaccination antigrippale", "+Arrêt du tabac", "Antibioprophylaxie hivernale", "Corticoïdes inhalés")))
C(Carte("irb-t3-sha1", "154-18", "prises-en-charge", "Hygiène des mains : méthode", "unique", 2,
    "Collectivité ou soins : méthode de référence pour l’hygiène des mains ?",
    ["Friction hydroalcoolique"],
    ["Mains", "Hygiène"],
    "Méthode",
    "Mesures d’hygiène en collectivité : friction hydroalcoolique (solution hydroalcoolique) ou lavage des mains, mouchoirs à usage unique, tousser dans le coude, port du masque par les personnes symptomatiques, aération, éviction temporaire selon la pathologie.",
    HAS, saisie=unique("+Friction hydroalcoolique", "Lavage à l’eau seule", "Port de gants en permanence", "Savon antiseptique iodé")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("irb-ov1-amox", "154-13", "medicaments", "PAC de l’adulte sain : antibiotique", "unique", 3,
    "Pneumonie communautaire, adulte sain, sans signe de gravité : antibiotique ?",
    ["Amoxicilline orale"],
    ["Pneumocoque", "5 jours"],
    "Ambulatoire",
    "Pneumonie aiguë communautaire de l’adulte sain sans gravité, traitée en ambulatoire : amoxicilline orale 1 g × 3/j, 5 jours (pneumocoque, première cause) ; amoxicilline-acide clavulanique en cas de comorbidité ; macrolide ou pristinamycine si une bactérie atypique est suspectée ; réévaluation à 48-72 heures.",
    SPILF, saisie=unique("+Amoxicilline orale", "Ceftriaxone IV", "Azithromycine", "Amoxicilline-acide clavulanique")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("irb-ov4-legio1", "154-08", "biologie", "Pneumonie avec diarrhée et hyponatrémie : antigénurie Legionella", "unique", 6,
    "Tabagisme, pneumonie, diarrhée, natrémie à {124-130} mmol/L : examen ciblé ?",
    ["Antigénurie Legionella"],
    ["Signes extrarespiratoires", "Hyponatrémie"],
    "Pneumonie avec signes digestifs",
    "Une pneumonie avec signes extrarespiratoires (diarrhée, confusion, myalgies), hyponatrémie, cytolyse ou élévation des CPK doit faire rechercher une légionellose : antigénurie Legionella pneumophila sérogroupe 1, rapide, et PCR sur un prélèvement respiratoire si possible (elle détecte les autres sérogroupes et permet l’enquête). La sérologie, rétrospective, n’aide pas au diagnostic initial. Maladie à déclaration obligatoire ; traitement par macrolide ou fluoroquinolone.",
    SPILF, saisie=unique("+Antigénurie Legionella", "Sérologie de Legionella", "Antigénurie pneumococcique", "Procalcitonine")))
C(Carte("irb-ov4-crb1", "154-06", "scores", "CRB-65 : confusion, FR ≥ 30/min, PA basse, âge ≥ 65 ans", "unique", 7,
    "{70-85} ans, pneumonie, FR à {30-36}/min, confusion, PA normale : CRB-65 ?",
    ["Score à 3"],
    ["Un point par critère", "Âge, confusion, fréquence respiratoire"],
    "Pression artérielle normale",
    "CRB-65 : un point pour la confusion, la fréquence respiratoire ≥ 30/min, la pression artérielle basse (systolique < 90 ou diastolique ≤ 60 mmHg) et l’âge ≥ 65 ans. Ici confusion, polypnée et âge : 3 points. À 0, un traitement ambulatoire est possible ; dès 1, le patient est évalué à l’hôpital ; un score élevé impose de rechercher des critères de réanimation.",
    SPILF, saisie=unique("+Score à 3", "Score à 2", "Score à 1", "Score à 4")))
C(Carte("irb-ov4-amc1", "154-13", "medicaments", "Pneumonie avec comorbidité traitée en ville : amoxicilline-acide clavulanique", "unique", 4,
    "Insuffisance cardiaque, pneumonie sans gravité, traitée à domicile : antibiotique ?",
    ["Amoxicilline-acide clavulanique orale"],
    ["Comorbidité", "Couvrir Haemophilus et entérobactéries"],
    "Terrain à risque",
    "Pneumonie aiguë communautaire sans gravité traitée en ambulatoire : amoxicilline chez l’adulte sans comorbidité ; en présence d’une comorbidité (insuffisance cardiaque, BPCO, insuffisance rénale, cirrhose, diabète déséquilibré, immunodépression), amoxicilline-acide clavulanique pour couvrir aussi Haemophilus influenzae et les entérobactéries. L’âge seul ne justifie pas de changer de molécule. Réévaluation à 48-72 heures.",
    SPILF, saisie=unique("+Amoxicilline-acide clavulanique orale", "Amoxicilline orale", "Clarithromycine", "Lévofloxacine orale en première intention")))
C(Carte("irb-ov4-reev1", "154-15", "prises-en-charge", "Échec de l’amoxicilline à 48-72 h chez l’adulte sain : relais par un macrolide", "unique", 5,
    "Adulte jeune, pneumonie sans gravité, fébrile à {48|72} h d’amoxicilline : antibiotique ?",
    ["Relais par un macrolide"],
    ["Bactérie intracellulaire", "Mycoplasma pneumoniae"],
    "Échec d’une bêtalactamine",
    "Pneumonie sans gravité de l’adulte sans comorbidité qui ne s’améliore pas à 48-72 heures d’amoxicilline : vérifier l’observance et l’absence de complication, puis remplacer par un macrolide pour couvrir les bactéries intracellulaires (Mycoplasma pneumoniae, Chlamydophila, Legionella). Une imagerie recherche une complication (épanchement, abcès) ou un autre diagnostic si l’évolution reste défavorable.",
    SPILF, saisie=unique("+Relais par un macrolide", "Doubler la dose d’amoxicilline", "Ajout d’un aminoside", "Céphalosporine orale")))
C(Carte("irb-ov4-vac1", "154-17", "prises-en-charge", "Adulte de 65 ans et plus non vacciné : une dose de VPC20", "unique", 6,
    "{65-80} ans, sans comorbidité, jamais vacciné contre le pneumocoque : vaccination ?",
    ["Une dose de VPC20"],
    ["Vaccin conjugué 20-valent", "Recommandé dès 65 ans"],
    "Vaccin conjugué",
    "La vaccination contre le pneumocoque est recommandée chez tous les adultes de 65 ans et plus, comme chez les adultes à risque quel que soit leur âge : une seule dose de vaccin conjugué 20-valent (VPC20), sans rappel ; le vaccin 21-valent (VPC21) est une alternative depuis 2026. L’ancien schéma VPC13 puis VPP23 est abandonné. Y associer la vaccination antigrippale annuelle et, selon l’âge et le terrain, contre la COVID-19 et le VRS.",
    CALV, saisie=unique("+Une dose de VPC20", "VPC13 puis VPP23", "VPP23 à renouveler à 5 ans", "Pas d’indication avant 75 ans")))
C(Carte("irb-ov4-tdm1", "154-10", "imagerie", "Pneumonies récidivantes du même lobe chez un fumeur : scanner thoracique", "unique", 5,
    "Tabagisme, {deuxième|troisième} pneumonie du même lobe en un an : examen ?",
    ["Scanner thoracique"],
    ["Obstacle bronchique", "Cancer à éliminer"],
    "Récidive au même endroit",
    "Des pneumonies qui récidivent dans le même territoire évoquent un obstacle bronchique (cancer, corps étranger) ou une anomalie locale (bronchectasies, séquestration) : scanner thoracique injecté, puis fibroscopie bronchique. Chez un fumeur de plus de 40 ans, toute pneumonie impose de plus un contrôle radiologique à distance (6 à 8 semaines) pour ne pas méconnaître un cancer.",
    SPILF, saisie=unique("+Scanner thoracique", "Spirométrie", "Scintigraphie pulmonaire", "Échographie pleurale")))
C(Carte("irb-ov4-asp1", "154-02", "germes", "Pneumonie d’inhalation : anaérobies de la flore buccale", "unique", 5,
    "Éthylisme, troubles de déglutition, pneumonie basale droite : germes à couvrir ?",
    ["Anaérobies buccaux"],
    ["Inhalation", "Flore oropharyngée"],
    "Terrain favorisant l’inhalation",
    "Troubles de déglutition, éthylisme, troubles de conscience, mauvais état buccodentaire : pneumonie d’inhalation, volontiers basale droite. Germes : flore oropharyngée avec anaérobies et streptocoques, entérobactéries chez le patient fragile ou hospitalisé. Traitement : amoxicilline-acide clavulanique ; rechercher un abcès ou un empyème si l’évolution traîne.",
    SPILF, saisie=unique("+Anaérobies buccaux", "Legionella pneumophila", "Mycoplasma pneumoniae", "Pseudomonas aeruginosa")))
C(Carte("irb-ov4-rx1", "154-07", "imagerie", "Suspicion clinique de pneumonie de l’adulte : radiographie thoracique", "unique", 7,
    "Toux fébrile, crépitants en foyer : examen de 1re intention ?",
    ["Radiographie thoracique"],
    ["Confirmer le diagnostic", "Sans retarder l’antibiotique"],
    "Imagerie standard",
    "Devant une suspicion clinique de pneumonie chez l’adulte (toux, fièvre, signes auscultatoires en foyer), la radiographie thoracique de face confirme le diagnostic (opacité alvéolaire systématisée) sans retarder l’antibiothérapie ; l’échographie pleuropulmonaire peut la remplacer chez un opérateur entraîné. Le scanner est réservé aux doutes diagnostiques, aux échecs et aux complications.",
    SPILF, saisie=unique("+Radiographie thoracique", "Scanner thoracique", "Gaz du sang artériel", "Scintigraphie pulmonaire")))

# --- questions nouvelles v69 ---
C(Carte("v69-154-01", "154-04", "signes", "Pneumonie peu probable", "unique", 6,
    "Toux aiguë : quelle combinaison rend une pneumonie très improbable ?",
    ["Constantes et auscultation normales"],
    ["Pouls, fréquence respiratoire, température", "Stéthoscope sans foyer"],
    "Pas de radiographie alors",
    "Pouls < 100, moins de 30 cycles par minute, température < 37,9 °C et aucun foyer : le risque de pneumonie est très faible, la radiographie est inutile en général.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Constantes et auscultation normales", "Crachats verts et fièvre", "Absence de point de côté", "Toux depuis moins de trois jours")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-154-01", "154-01", "maladies", "Infections respiratoires", "unique", 4,
    "Infection respiratoire basse avec foyer radiologique : quel nom ?",
    ["Pneumonie"],
    ["Parenchyme", "Crépitants"],
    "Diagnostic",
    "Pneumonie : parenchyme ; bronchite : bronches ; bronchiolite : bronchioles du nourrisson.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Pneumonie", "Rhinopharyngite", "Bronchiolite", "Trachéite")))
C(Carte("v70-154-02", "154-01", "sante-publique", "Infections respiratoires", "unique", 5,
    "Pneumonie nosocomiale : délai minimal après l’admission ?",
    ["48 heures"],
    ["Pas en incubation à l’entrée", "Germes hospitaliers"],
    "Échéance",
    "Survenant après 48 h d’hospitalisation : germes et antibiotiques différents.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+48 heures", "6 heures", "12 heures", "7 jours")))
C(Carte("v70-154-03", "154-04", "signes", "Infections respiratoires", "unique", 5,
    "Percussion d’un foyer de pneumonie : quel son ?",
    ["Matité"],
    ["Vibrations vocales augmentées", "Souffle tubaire"],
    "Sémiologie",
    "Condensation : matité, vibrations vocales augmentées, souffle tubaire, crépitants.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Matité", "Tympanisme", "Sonorité normale", "Bruit de pot fêlé")))
C(Carte("v70-154-04", "154-04", "signes", "Infections respiratoires", "unique", 5,
    "Pleurésie ou pneumonie : vibrations vocales dans la seconde ?",
    ["Augmentées"],
    ["Matité dans les deux", "Main à plat"],
    "Sémiologie",
    "Condensation : vibrations augmentées ; épanchement liquidien : abolies.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Augmentées", "Absentes la nuit", "Diminuées", "Inversées")))
C(Carte("v70-154-05", "154-04", "signes", "Infections respiratoires", "unique", 5,
    "Pneumonie de la base droite chez l’enfant : douleur trompeuse ?",
    ["Abdominale"],
    ["Pseudo-appendicite", "Fièvre brutale"],
    "Sémiologie",
    "Toute douleur abdominale fébrile de l’enfant fait ausculter les poumons.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Abdominale", "Dentaire", "De hanche", "Scapulaire seule")))
C(Carte("v70-154-06", "154-05", "signes", "Infections respiratoires", "unique", 5,
    "Bronchiolite : à quel jour de la toux est-elle au pire ?",
    ["2e ou 3e jour"],
    ["Surveillance", "Amélioration ensuite"],
    "Durée",
    "Pic à J2-J3 de la gêne respiratoire puis amélioration ; toux résiduelle 2-3 semaines.",
    ("HAS · Bronchiolite aiguë du nourrisson (2019)", "https://www.has-sante.fr"), saisie=unique("+2e ou 3e jour", "1er mois", "10e jour", "15e jour")))
C(Carte("v70-154-07", "154-05", "signes", "Infections respiratoires", "unique", 5,
    "Battement des ailes du nez chez un nourrisson : que traduit-il ?",
    ["Lutte respiratoire"],
    ["Tirage", "Geignement"],
    "Sémiologie",
    "Score de Silverman : balancement, tirage, entonnoir, ailes du nez, geignement.",
    ("HAS · Bronchiolite aiguë du nourrisson (2019)", "https://www.has-sante.fr"), saisie=unique("+Lutte respiratoire", "Rhinite allergique", "Douleur", "Faim")))
C(Carte("v70-154-08", "154-06", "seuils", "Infections respiratoires", "unique", 5,
    "SpO2 d’une bronchiolite imposant l’hospitalisation ?",
    ["< 92 %"],
    ["Air ambiant", "Éveil"],
    "Seuil",
    "< 92 % à l’éveil : forme grave, oxygène et hospitalisation ; 92-94 % : forme modérée.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+< 92 %", "< 99 %", "< 97 %", "< 80 %")))
C(Carte("v70-154-09", "154-06", "seuils", "Infections respiratoires", "unique", 5,
    "Pression systolique de gravité dans le CRB-65 ?",
    ["< 90 mmHg"],
    ["Diastolique ≤ 60", "Un point"],
    "Seuil",
    "Confusion, fréquence ≥ 30, PAS < 90 ou PAD ≤ 60, âge ≥ 65 ans.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+< 90 mmHg", "< 120 mmHg", "< 110 mmHg", "< 140 mmHg")))
C(Carte("v70-154-10", "154-07", "imagerie", "Radiographie et infections", "unique", 5,
    "Pneumonie de l’enfant sans gravité : faut-il une radiographie de contrôle ?",
    ["Non, si guérison clinique"],
    ["Évolution simple", "Irradiation"],
    "Principe",
    "Contrôle réservé aux formes compliquées, rondes, atélectasie ou récidive.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Non, si guérison clinique", "Non, même si la fièvre persiste", "Oui, à J3", "Oui, à 1 mois")))
C(Carte("v70-154-11", "154-07", "imagerie", "Radiographie et infections", "unique", 5,
    "Pneumonie de l’adulte ambulatoire : délai pour la radiographie ?",
    ["Dans les 72 heures"],
    ["Ne pas retarder l’antibiotique", "Confirmation"],
    "Imagerie",
    "Cliché dans les 3 jours, sans retarder l’antibiotique ; échographie possible.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Dans les 72 heures", "Avant toute prise en charge", "Dans les 30 minutes", "Aucune")))
C(Carte("v70-154-12", "154-07", "imagerie", "Radiographie et infections", "unique", 5,
    "Fumeur guéri d’une pneumonie : que cherche le cliché de contrôle ?",
    ["Cancer bronchique"],
    ["Plus de 50 ans", "Persistance de l’opacité"],
    "Imagerie",
    "Contrôle à 6-8 semaines, scanner si opacité persistante chez le fumeur > 50 ans.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Cancer bronchique", "Tuberculose ancienne", "Asthme", "Côte cervicale")))
C(Carte("v70-154-13", "154-11", "imagerie", "Radiographies pulmonaires", "unique", 5,
    "Opacité effaçant le bord droit du cœur : quel lobe ?",
    ["Moyen"],
    ["Signe de la silhouette", "Profil"],
    "Anatomie",
    "Bord droit effacé : lobe moyen ; bord gauche : lingula ; coupole : lobe inférieur.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Moyen", "Inférieur droit", "Supérieur gauche", "Lingula")))
C(Carte("v70-154-14", "154-11", "imagerie", "Radiographies pulmonaires", "unique", 5,
    "Opacité effaçant la coupole diaphragmatique gauche : quel lobe ?",
    ["Inférieur gauche"],
    ["Bord cardiaque net", "Postérieur"],
    "Anatomie",
    "La coupole disparaît quand le lobe inférieur adjacent est condensé.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Inférieur gauche", "Lingula", "Lobe moyen", "Supérieur gauche")))
C(Carte("v70-154-15", "154-11", "imagerie", "Radiographies pulmonaires", "unique", 5,
    "Pneumonie ou atélectasie : que fait la scissure dans la seconde ?",
    ["Elle est attirée"],
    ["Perte de volume", "Médiastin dévié"],
    "Imagerie",
    "L’atélectasie rétracte ; la pneumonie garde le volume, voire bombe la scissure.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Elle est attirée", "Elle est repoussée", "Elle disparaît toujours", "Elle se calcifie")))
C(Carte("v70-154-16", "154-13", "medicaments", "Infections respiratoires", "unique", 5,
    "Pneumonie : réévaluer l’antibiotique au bout de ?",
    ["72 heures"],
    ["Fièvre, constantes", "Arrêt possible à J3"],
    "Délai",
    "À J3, si stabilité clinique, traitement court possible ; sinon chercher complication ou autre germe.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+72 heures", "6 heures", "10 jours", "24 minutes")))
C(Carte("v70-154-17", "154-14", "medicaments", "Bronchite aiguë", "unique", 5,
    "Bronchite aiguë : sirop antitussif opioïde chez le nourrisson ?",
    ["Contre-indiqué"],
    ["Dépression respiratoire", "Âge < 2 ans"],
    "Traitement",
    "Antitussifs opiacés et mucolytiques sont à proscrire chez le nourrisson.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Contre-indiqué", "Autorisé la nuit", "Une cuillère le soir", "Si fièvre")))
C(Carte("v70-154-18", "154-18", "sante-publique", "Hygiène", "unique", 5,
    "Nourrisson atteint de bronchiolite : combien de temps survit le VRS sur les surfaces ?",
    ["Plusieurs heures"],
    ["Jouets, poignées", "Lavage"],
    "Santé publique",
    "Environ 6 h sur les surfaces, 30 min sur la peau : lavage des mains et des jouets.",
    ("HAS · Bronchiolite aiguë du nourrisson (2019)", "https://www.has-sante.fr"), saisie=unique("+Plusieurs heures", "1 mois", "1 an", "6 mois")))
C(Carte("v70-154-19", "154-18", "sante-publique", "Hygiène", "unique", 5,
    "Rhume en collectivité : que faire du mouchoir utilisé ?",
    ["Le jeter aussitôt"],
    ["Usage unique", "Mains ensuite"],
    "Santé publique",
    "Mouchoir à usage unique jeté immédiatement, puis friction des mains.",
    ("HAS · Bronchiolite aiguë du nourrisson (2019)", "https://www.has-sante.fr"), saisie=unique("+Le jeter aussitôt", "Le garder en poche", "Le laver", "Le sécher")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-154-20", "154-13", "medicaments", "Pneumonie grave", "unique", 7,
    "Pneumonie grave en réanimation : quel corticoïde ajouter dans les 24 heures ?",
    ["Hydrocortisone"],
    ["Baisse de la mortalité", "Hors grippe"],
    "Traitement",
    "200 mg par jour réduisent la mortalité des pneumonies communautaires graves.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Hydrocortisone", "Prednisone orale", "Budésonide inhalé", "Aucun")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-154-21", "154-01", "maladies", "Infections respiratoires basses", "unique", 6,
    "Pneumonie de l’homme alcoolique, crachats sanglants et épais, lobe supérieur bombé : quel germe ?",
    ["Klebsiella"],
    ["Bacille Gram négatif", "Abcès"],
    "Microbiologie",
    "Pneumonie de Friedländer ; le crachat rouillé évoque plutôt le pneumocoque.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Klebsiella", "Chlamydia", "Coxiella", "Rhinovirus")))
C(Carte("v70-154-22", "154-04", "signes", "Pneumonie", "unique", 6,
    "Pneumonie du pneumocoque : quel début ?",
    ["Brutal"],
    ["Frisson solennel", "Point de côté"],
    "Sémiologie",
    "La forme atypique s’installe plutôt en quelques jours.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Brutal", "Insidieux", "Cyclique", "Sur plusieurs mois")))
C(Carte("v70-154-23", "154-04", "signes", "Pneumonie", "unique", 7,
    "Quel souffle s’entend sur un foyer de pneumonie ?",
    ["Tubaire"],
    ["Rude, inspiratoire", "Condensation"],
    "Sémiologie",
    "Le souffle pleurétique est doux, expiratoire.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Tubaire", "Pleurétique", "Amphorique", "Systolique")))
C(Carte("v70-154-24", "154-05", "signes", "Bronchiolite", "unique", 6,
    "Bronchiolite : quel bruit s’entend à l’auscultation ?",
    ["Sibilants"],
    ["Expiration freinée", "Crépitants possibles avant 6 mois"],
    "Sémiologie",
    "Un silence auscultatoire est un signe de gravité.",
    ("HAS · Bronchiolite aiguë du nourrisson (2019)", "https://www.has-sante.fr"), saisie=unique("+Sibilants", "Souffle tubaire", "Frottement pleural", "Silence total")))
C(Carte("v70-154-25", "154-05", "seuils", "Infections respiratoires de l’enfant", "unique", 6,
    "Nouveau-né : à partir de quelle fréquence parle-t-on de polypnée ?",
    ["60 par minute"],
    ["Compter une minute entière", "Seuil OMS"],
    "Durée",
    "Elle diminue avec l’âge.",
    ("HAS · Bronchiolite aiguë du nourrisson (2019)", "https://www.has-sante.fr"), saisie=unique("+60 par minute", "20 par minute", "30 par minute", "100 par minute")))
C(Carte("v70-154-26", "154-06", "signes", "Gravité d’une pneumonie", "unique", 6,
    "CRB-65 : que désigne la lettre R ?",
    ["Fréquence respiratoire"],
    ["≥ 30 par minute", "Un point"],
    "Sémiologie",
    "C confusion, B pression artérielle, 65 l’âge.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Fréquence respiratoire", "Récidive", "Rythme cardiaque", "Rein")))
C(Carte("v70-154-27", "154-06", "prises-en-charge", "Gravité d’une pneumonie", "unique", 7,
    "Pneumonie, SpO2 à 86 % malgré un masque simple : quelle étape ?",
    ["Oxygène à haut débit"],
    ["Réanimation", "Avant l’intubation"],
    "Prise en charge",
    "L’échec impose une intubation sans retard.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Oxygène à haut débit", "Aérosol salin", "Kinésithérapie", "Retour à domicile")))
C(Carte("v70-154-28", "154-07", "imagerie", "Infection respiratoire", "unique", 6,
    "Toux fébrile : quel signe d’auscultation justifie une radiographie ?",
    ["Crépitants localisés"],
    ["Foyer", "Pneumonie probable"],
    "Imagerie",
    "Une fréquence cardiaque > 100/min plaide aussi pour la pneumonie.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Crépitants localisés", "Ronchi diffus", "Murmure normal", "Sibilants isolés")))
C(Carte("v70-154-29", "154-07", "imagerie", "Pneumonie de l’enfant", "unique", 7,
    "Pneumonie de l’enfant : quand répéter la radiographie ?",
    ["Si l’évolution est mauvaise"],
    ["Fièvre à 48-72 h", "Atélectasie"],
    "Imagerie",
    "Une pneumonie simple guérie ne se contrôle pas.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Si l’évolution est mauvaise", "Chaque semaine", "Au 2e jour toujours", "À la sortie toujours")))
C(Carte("v70-154-30", "154-11", "imagerie", "PFLA", "unique", 6,
    "Cliché : opacité du lobe supérieur droit limitée en bas par une ligne nette : laquelle ?",
    ["Petite scissure"],
    ["Horizontale", "Bord convexe ou droit"],
    "Anatomie",
    "Entre lobe supérieur et lobe moyen.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Petite scissure", "Grande scissure gauche", "Diaphragme", "Clavicule")))
C(Carte("v70-154-31", "154-13", "medicaments", "Pneumonie", "unique", 7,
    "Légionellose sans gravité : quel antibiotique ?",
    ["Azithromycine"],
    ["Germe intracellulaire", "Bêtalactamines inactives"],
    "Antibiothérapie",
    "Forme grave : lévofloxacine.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Azithromycine", "Amoxicilline", "Vancomycine", "Métronidazole")))
C(Carte("v70-154-32", "154-14", "prises-en-charge", "Bronchite aiguë", "unique", 5,
    "Bronchite aiguë : que conseiller au fumeur ?",
    ["Arrêter de fumer"],
    ["Toux prolongée par la fumée", "Occasion d’en parler"],
    "Prise en charge",
    "Un traitement substitutif peut être proposé d’emblée.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Arrêter de fumer", "Fumer moins fort", "Mucolytique au long cours", "Rester alité")))
C(Carte("v70-154-33", "154-14", "signes", "Bronchite aiguë", "unique", 6,
    "Bronchite aiguë : que signifient des crachats verdâtres ?",
    ["Pas forcément une bactérie"],
    ["Cellules mortes", "Aucun antibiotique pour autant"],
    "Sémiologie",
    "La couleur vient des enzymes des polynucléaires.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Pas forcément une bactérie", "Pneumonie certaine", "Tuberculose", "Cancer probable")))
C(Carte("v70-154-34", "154-17", "sante-publique", "Prévention de la pneumonie", "unique", 6,
    "Asplénie : quels vaccins en priorité contre les infections foudroyantes ?",
    ["Pneumocoque et Haemophilus"],
    ["Germes capsulés", "Méningocoque aussi"],
    "Vaccination",
    "La grippe annuelle s’y ajoute, car elle précède la surinfection.",
    ("Ministère de la santé · Calendrier vaccinal", "https://sante.gouv.fr"), saisie=unique("+Pneumocoque et Haemophilus", "Rotavirus et coqueluche", "Fièvre jaune et typhoïde", "Zona et rage")))
C(Carte("v70-154-35", "154-18", "sante-publique", "Hygiène en collectivité", "unique", 5,
    "Épidémie de grippe en EHPAD : quelle mesure pour les visiteurs ?",
    ["Masque"],
    ["Hygiène des mains", "Visites limitées si symptômes"],
    "Santé publique",
    "Dès trois cas en quatre jours, on parle de cas groupés.",
    ("HAS · Bronchiolite aiguë du nourrisson (2019)", "https://www.has-sante.fr"), saisie=unique("+Masque", "Combinaison étanche", "Gants stériles", "Vaccin contre la rage")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-154-36", "154-06", "signes", "Pneumonie", "unique", 6,
    "Pneumonie de l’enfant : quel signe pousse à hospitaliser quel que soit l’âge ?",
    ["Difficulté à s’alimenter"],
    ["Moins de la moitié des apports", "Fatigue"],
    "Sémiologie",
    "SpO2 < 95 % et tirage aussi.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Difficulté à s’alimenter", "Toux nocturne", "Fièvre à 38,5 °C", "Rhinorrhée")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-154-37", "154-04", "signes", "Pneumonie", "unique", 7,
    "Pneumonie : quel trouble digestif accompagne la légionellose ?",
    ["Diarrhée"],
    ["Confusion", "Hyponatrémie"],
    "Sémiologie",
    "Penser à l’eau chaude.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Diarrhée", "Constipation", "Rectorragies", "Dysphagie")))
C(Carte("v70-154-38", "154-05", "signes", "Bronchiolite", "unique", 7,
    "Bronchiolite : quel signe alimentaire fait hospitaliser ?",
    ["Prise de moins de la moitié"],
    ["Trois repas consécutifs", "Risque de déshydratation"],
    "Sémiologie",
    "HAS 2019.",
    ("HAS · Bronchiolite aiguë du nourrisson (2019)", "https://www.has-sante.fr"), saisie=unique("+Prise de moins de la moitié", "Refus d’un repas", "Appétit vorace", "Régurgitation isolée")))
C(Carte("v70-154-39", "154-07", "imagerie", "Pneumonie", "unique", 7,
    "Pneumonie : quel examen remplace la radiographie au lit ?",
    ["Échographie pulmonaire"],
    ["Hépatisation", "Sans irradiation"],
    "Exploration",
    "Utile chez l’enfant et en réanimation.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Échographie pulmonaire", "Radiocinéma", "Scintigraphie", "Spirométrie")))
C(Carte("v70-154-40", "154-13", "medicaments", "Pneumonie", "unique", 7,
    "Allergie vraie à la pénicilline, pneumonie sans comorbidité : quelle alternative ?",
    ["Pristinamycine"],
    ["Pneumocoque à couvrir", "Voie orale"],
    "Traitement",
    "Lévofloxacine en dernier recours.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Pristinamycine", "Amoxicilline-acide clavulanique", "Ciprofloxacine", "Gentamicine orale")))
C(Carte("v70-154-41", "154-14", "signes", "Bronchite aiguë", "unique", 7,
    "Bronchite aiguë : quel bruit surajouté est habituel ?",
    ["Ronchi"],
    ["Bilatéraux", "Modifiés par la toux"],
    "Sémiologie",
    "Brûlure rétrosternale fréquente.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Ronchi", "Crépitants en foyer", "Souffle tubaire", "Stridor")))
C(Carte("v70-154-42", "154-14", "etiologies", "Bronchite aiguë", "unique", 7,
    "Bronchite aiguë de l’adulte sain : quelle origine la plus fréquente ?",
    ["Virale"],
    ["Plus de 9 cas sur 10", "Épidémies hivernales"],
    "Étiologie",
    "Rhinovirus, grippe, VRS.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Virale", "Bactérienne", "Fongique", "Allergique")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-154-43", "154-08", "biologie", "Pneumonie", "unique", 7,
    "Antigénurie légionelle : quel sérogroupe détecte-t-elle ?",
    ["1"],
    ["Plus de 80 % des cas", "Négative, elle n’exclut pas"],
    "Seuil",
    "PCR sur prélèvement respiratoire.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+1", "4", "6", "13")))
C(Carte("v70-154-44", "154-10", "imagerie", "Pneumonie", "unique", 7,
    "Pneumonie : quand refaire une radiographie chez un fumeur de 60 ans ?",
    ["Vers 6 à 8 semaines"],
    ["Cancer sous-jacent", "Opacité persistante"],
    "Délai",
    "Pas de contrôle si jeune et guéri.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Vers 6 à 8 semaines", "À 24 heures", "À 5 ans", "Chaque jour")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-154-45", "154-17", "sante-publique", "Pneumonie", "unique", 7,
    "Quels médicaments augmentent le risque de pneumonie du sujet âgé ?",
    ["Inhibiteurs de la pompe à protons"],
    ["Acidité gastrique perdue", "Neuroleptiques aussi"],
    "Santé publique",
    "Réévaluer leur indication.",
    ("Ministère de la santé · Calendrier vaccinal", "https://sante.gouv.fr"), saisie=unique("+Inhibiteurs de la pompe à protons", "Antispasmodiques", "Bêtabloquants", "Diurétiques")))
C(Carte("v71-154-01", "154-13", "medicaments", "Amoxicilline et pneumonie", "unique", 4,
    "Pneumonie communautaire ambulatoire : quelle posologie d’amoxicilline chez l’adulte ?",
    ["1 g trois fois par jour"],
    ["Pneumocoque", "Réévaluation à 72 h"],
    "Dose",
    "3 g par jour en 3 prises. Réévaluer à 48-72 h ; 3, 5 ou 7 jours selon le délai de stabilité.",
    ("SPILF-SPLF, 2025", "https://www.infectiologie.com/"), saisie=unique("+1 g trois fois par jour", "250 mg deux fois par jour", "4 g en une prise", "500 mg par jour")))
C(Carte("v71-154-02", "154-13", "medicaments", "Légionellose grave", "unique", 7,
    "Légionellose grave : quelle classe d’antibiotiques en première intention ?",
    ["Fluoroquinolone"],
    ["Germe intracellulaire", "Antigénurie"],
    "Classe",
    "Lévofloxacine dans les formes graves, macrolide (azithromycine) dans les formes modérées. Les bêta-lactamines sont inefficaces.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Fluoroquinolone", "Bêta-lactamine", "Aminoside", "Glycopeptide")))
C(Carte("v71-154-03", "154-10", "imagerie", "Pneumonie qui dure", "unique", 5,
    "Pneumonie, toujours 39 °C au troisième jour d’antibiotique : quelle imagerie ?",
    ["Scanner thoracique"],
    ["Abcès, pleurésie, obstacle", "Doute diagnostique"],
    "Examen",
    "On cherche une complication, un obstacle ou un autre diagnostic, et l’on reprend les prélèvements.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Scanner thoracique", "Échographie rénale", "IRM cardiaque", "Scintigraphie osseuse")))
C(Carte("v71-154-04", "154-10", "imagerie", "Scanner secondaire", "unique", 5,
    "Dans une pneumonie, qu’est-ce qui mène au scanner après trois jours d’antibiotique ?",
    ["Échec du traitement"],
    ["Complication ou autre diagnostic", "Abcès, embolie"],
    "Motif",
    "On cherche un épanchement cloisonné, un abcès, un cancer ou une embolie.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Échec du traitement", "Expectoration sale", "Toux persistante", "Fièvre tombée")))
C(Carte("v71-154-05", "154-10", "imagerie", "Contrôle à distance", "unique", 5,
    "Combien de temps attendre avant la radiographie de contrôle d’une pneumonie du fumeur ?",
    ["6 à 8 semaines"],
    ["Cancer sous-jacent", "Après 50 ans"],
    "Délai",
    "Les images disparaissent lentement. Une opacité restante fait demander un scanner.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+6 à 8 semaines", "2 à 3 jours", "10 à 14 jours", "12 à 18 mois")))
C(Carte("v71-154-06", "154-07", "imagerie", "Enfant guéri", "unique", 4,
    "Refait-on une radiographie à l’enfant guéri d’une pneumonie simple ?",
    ["Non, si guérison clinique"],
    ["Pneumonie ronde ou atélectasie : oui", "Irradiation inutile"],
    "Réponse",
    "On la répète seulement si l’évolution est mauvaise.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Non, si guérison clinique", "Oui, à un mois", "Oui, à trois jours", "Oui, tous les ans")))
C(Carte("v71-154-07", "154-07", "imagerie", "Écouter puis voir", "unique", 3,
    "Quels bruits à l’auscultation font demander une radiographie de thorax ?",
    ["Crépitants localisés"],
    ["Fièvre, toux", "Foyer"],
    "Bruits",
    "Des ronchi qui changent avec la toux évoquent une bronchite.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Crépitants localisés", "Sibilants diffus", "Ronchi mobiles", "Souffle cardiaque")))
C(Carte("v71-154-08", "154-07", "imagerie", "Sonde sur les côtes", "unique", 5,
    "Quelle imagerie sans rayons montre une condensation du poumon ?",
    ["Échographie pulmonaire"],
    ["Hépatisation", "Patient intransportable"],
    "Examen",
    "Sa sensibilité dépasse celle du cliché au lit.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Échographie pulmonaire", "Spirométrie", "Scintigraphie", "Bronchoscopie")))
C(Carte("v71-154-09", "154-07", "imagerie", "Poumon du fumeur", "unique", 4,
    "Quelle tumeur peut se cacher derrière une pneumonie du fumeur ?",
    ["Cancer bronchique"],
    ["Six à huit semaines après", "Même territoire"],
    "Lésion",
    "Une pneumonie récidivante au même endroit mène au scanner.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Cancer bronchique", "Embolie", "Asthme", "Emphysème")))
C(Carte("v71-154-10", "154-07", "imagerie", "Ne pas irradier pour rien", "unique", 1,
    "Première bronchiolite simple de l’hiver : que vaut un cliché du thorax ?",
    ["Non indiquée"],
    ["Diagnostic clinique", "Pas de prise de sang non plus"],
    "Place",
    "Elle conduit à des antibiotiques inutiles.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Non indiquée", "Systématique", "Obligatoire avant 1 an", "Répétée chaque jour")))
C(Carte("v71-154-11", "154-07", "imagerie", "Quand le tableau cloche", "unique", 2,
    "Quel motif fait demander un cliché devant une bronchiolite ?",
    ["Doute diagnostique"],
    ["Souffle cardiaque", "Crépitants en foyer"],
    "Motif",
    "Une cardiopathie peut se cacher derrière des sibilants.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Doute diagnostique", "Rhinite claire", "Demande de la crèche", "Premier épisode")))
C(Carte("v71-154-12", "154-07", "imagerie", "Un foyer à confirmer", "unique", 1,
    "Fièvre et râles d’une base : quel examen d’imagerie demander en ville ?",
    ["Radiographie thoracique"],
    ["Face seule le plus souvent", "Opacité systématisée"],
    "Examen",
    "Un cliché de face suffit le plus souvent.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Radiographie thoracique", "Scanner avec injection", "IRM pulmonaire", "Scintigraphie de perfusion")))
C(Carte("v71-154-13", "154-07", "seuils", "Traiter avant l’image", "unique", 3,
    "Pneumonie traitée à domicile : quel délai laisser au patient pour son cliché ?",
    ["Dans les 72 heures"],
    ["Antibiotique sans attendre", "Adulte sans gravité"],
    "Délai",
    "Le traitement n’attend pas l’image.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Dans les 72 heures", "Dans l’heure", "Après 3 semaines", "Après guérison")))
C(Carte("v71-154-14", "154-07", "imagerie", "Un seul cliché suffit", "unique", 3,
    "Pneumonie d’un écolier : qu’est-ce qui justifie un second cliché ?",
    ["Si l’évolution est mauvaise"],
    ["Fièvre à 48 heures", "Épanchement"],
    "Justification",
    "Une guérison clinique dispense de tout contrôle.",
    ("SPILF-SPLF · Pneumonies aiguës communautaires (2025)", "https://www.infectiologie.com"), saisie=unique("+Si l’évolution est mauvaise", "Avant le retour en classe", "Chaque semaine", "Dès l’apyrexie")))
