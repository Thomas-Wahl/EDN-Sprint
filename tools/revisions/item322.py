"""Item 322 · Décision thérapeutique personnalisée : bon usage dans des situations à risque."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNPM = ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org")
CRAT = ("CRAT · Centre de référence sur les agents tératogènes", "https://www.lecrat.fr")
SFAR = ("SFAR · Recommandations sur la consultation pré-anesthésique, le jeûne préopératoire et la gestion périopératoire des traitements", "https://sfar.org")

LOT = Lot(items=[322], theme={322: "prevention"}, icone={322: "drug"}, etiquette={322: "Prescription à risque"})
C = LOT.cartes.append

C(Carte("dtp-obese", "322-01", "medicaments", "Adapter un traitement chez l’obèse", "truefalse", 2,
    "Adaptation des médicaments chez le patient obèse : vrai ou faux ?",
    ["Poids de référence selon la lipophilie"],
    ["Volume de distribution", "Poids"],
    "Adaptation chez l’obèse",
    "Chez l’obèse, la masse grasse augmente et modifie le volume de distribution : les médicaments lipophiles (benzodiazépines, certains anesthésiques) se distribuent davantage et s’accumulent (effet prolongé), les hydrophiles se distribuent surtout dans la masse maigre. Le poids de référence dépend donc du médicament : poids réel (HBPM à dose curative, avec surveillance de l’anti-Xa si poids extrême), poids idéal ou poids ajusté (aminosides, certains anesthésiques). La fonction rénale estimée doit être interprétée avec prudence. Les antibiotiques nécessitent souvent des doses plus élevées.",
    CNPM, saisie=vrai_faux("V Les médicaments lipophiles s’accumulent dans la masse grasse | Les médicaments hydrophiles s’accumulent dans la masse grasse", "V Le poids de référence dépend du médicament | Le poids de référence est identique d’un médicament à l’autre", "V Une surveillance de l’anti-Xa peut être utile sous HBPM | La surveillance de l’anti-Xa est inutile sous HBPM", "F Les doses se calculent sur le poids réel", "F L’obésité ne modifie pas la pharmacocinétique | L’obésité peut modifier la pharmacocinétique")))
C(Carte("dtp-enfant", "322-02", "medicaments", "Adapter un traitement chez l’enfant", "match", 1,
    "Associez chaque médicament à sa restriction pédiatrique.",
    ["Codéine → contre-indiquée avant 12 ans"],
    ["Âge", "Contre-indication"],
    "Adaptation chez l’enfant",
    "Chez l’enfant : posologie en mg/kg (ou selon la surface corporelle), formes galéniques adaptées (sirops, pipettes doseuses), immaturité enzymatique et rénale du nouveau-né et du nourrisson (glucuronoconjugaison faible : syndrome du bébé gris au chloramphénicol). Restrictions classiques : codéine et tramadol avant 12 ans, aspirine (syndrome de Reye dans une infection virale), tétracyclines avant 8 ans (coloration dentaire), fluoroquinolones (cartilage, sauf exception), mucolytiques avant 2 ans, métoclopramide. Vérifier l’AMM pédiatrique.",
    CNPM, saisie=appariement(("Codéine", "Contre-indiquée avant 12 ans"), ("Doxycycline", "Évitée avant 8 ans"), ("Aspirine", "Syndrome de Reye au cours d’une virose"), ("Mucolytiques", "Contre-indiqués avant 2 ans"))))
C(Carte("dtp-grossesse", "322-03", "medicaments", "Médicaments, grossesse et allaitement", "multi", 1,
    "Quels principes guident la prescription chez la femme enceinte ?",
    ["Consulter le CRAT, risque selon le terme"],
    ["Tératogène", "Fœtotoxique"],
    "Femme enceinte",
    "Pendant la grossesse : ne prescrire que le nécessaire, en choisissant les molécules les mieux évaluées (consulter le CRAT), en tenant compte du terme : risque malformatif (tératogène) au premier trimestre pendant l’organogenèse (valproate, isotrétinoïne, méthotrexate, mycophénolate, AVK, thalidomide), risque fœtotoxique et néonatal aux deuxième et troisième trimestres (AINS contre-indiqués à partir de 24 SA, IEC et ARA2 contre-indiqués aux 2e et 3e trimestres, aminosides). Allaitement : la plupart des médicaments sont compatibles ; vérifier le passage dans le lait et la toxicité pour le nourrisson. Le paracétamol est l’antalgique de référence.",
    CRAT, saisie=multiple("+Consulter le CRAT", "+Tenir compte du terme de la grossesse", "+Éviter les AINS à partir de 24 SA", "+Le paracétamol est l’antalgique de référence", "Les médicaments sont contre-indiqués pendant l’allaitement", "Les AINS sont sans danger au 3e trimestre")))
C(Carte("dtp-age", "322-04", "medicaments", "Adapter un traitement chez la personne âgée", "multi", 1,
    "Quelles particularités imposent d’adapter les médicaments chez la personne âgée ?",
    ["Baisse fonction rénale, polymédication, sensibilité accrue"],
    ["Start low, go slow", "Polymédication"],
    "Adaptation chez la personne âgée",
    "Chez la personne âgée : diminution de la fonction rénale (adapter selon la clairance), augmentation de la masse grasse et diminution de l’eau totale, hypoalbuminémie (fraction libre augmentée), sensibilité accrue du système nerveux central (psychotropes, anticholinergiques), polymédication et interactions. Règles : commencer à faible dose et augmenter lentement (start low, go slow), réévaluer régulièrement chaque médicament, déprescrire, éviter les médicaments potentiellement inappropriés (liste de Laroche, critères STOPP/START), vérifier l’observance et la forme galénique.",
    CNPM, saisie=multiple("+Adapter à la clairance de la créatinine", "+Commencer à faible dose", "+Réévaluer et déprescrire", "+Éviter les anticholinergiques", "Doubler les doses de benzodiazépines", "Prescrire systématiquement les doses maximales")))
C(Carte("dtp-ir", "322-05", "medicaments", "Adapter un traitement en cas d’insuffisance rénale", "sort", 1,
    "Classez chaque médicament : adaptation à la fonction rénale ou non nécessaire ?",
    ["Aminosides → adaptation"],
    ["Élimination rénale", "DFG"],
    "Adaptation chez l’insuffisant rénal",
    "Les médicaments à élimination rénale imposent une adaptation de la dose ou de l’intervalle à la fonction rénale estimée (CKD-EPI, ou Cockcroft-Gault selon le RCP) : aminosides, vancomycine, metformine (contre-indiquée sous 30 mL/min), anticoagulants oraux directs et HBPM, digoxine, lithium, allopurinol, gabapentine, certaines bêtalactamines. Éviter les néphrotoxiques (AINS, produits de contraste iodés sans précaution). Les médicaments à élimination hépatique comme l’amiodarone, la plupart des IPP ou le paracétamol à dose usuelle n’ont pas besoin d’adaptation.",
    CNPM, saisie=tri("Adaptation à la fonction rénale", "Pas d’adaptation habituelle",
        a=["Gentamicine", "Metformine", "Apixaban", "Lithium"],
        b=["Oméprazole", "Amiodarone", "Paracétamol à dose usuelle"])))
C(Carte("dtp-ih", "322-06", "medicaments", "Adapter un traitement en cas d’insuffisance hépatique", "multi", 2,
    "Quels principes guident la prescription chez le cirrhotique ?",
    ["Réduire les doses, éviter sédatifs et AINS"],
    ["Cirrhose", "Encéphalopathie"],
    "Adaptation chez l’insuffisant hépatique",
    "Il n’existe pas de marqueur simple de la capacité métabolique hépatique : on s’appuie sur la gravité (score de Child-Pugh) et le RCP. Principes : réduire les doses ou espacer les prises des médicaments à forte métabolisation hépatique, tenir compte de l’hypoalbuminémie (fraction libre augmentée), éviter les sédatifs (benzodiazépines, opioïdes : encéphalopathie hépatique), les AINS (insuffisance rénale, hémorragie digestive, rétention hydrosodée) et les hépatotoxiques ; paracétamol possible à dose réduite (2 à 3 g/j). Surveiller la fonction rénale (syndrome hépatorénal).",
    CNPM, saisie=multiple("+Tenir compte du score de Child-Pugh", "+Éviter les benzodiazépines", "+Éviter les AINS", "+Paracétamol à dose réduite", "Augmenter les doses de morphine", "Doubler la dose de paracétamol")))
C(Carte("dtp-partagee", "322-07", "methodologie", "Décision partagée avec le malade et son entourage", "truefalse", 2,
    "Décision thérapeutique partagée : vrai ou faux ?",
    ["Patient informé, préférences intégrées, entourage associé"],
    ["Préférences", "Personne de confiance"],
    "Décision partagée",
    "La décision médicale partagée repose sur une information loyale, claire et adaptée sur les options (y compris l’abstention), leurs bénéfices et risques, l’exploration des valeurs et préférences du patient, une délibération et un choix commun, révisable. L’entourage (et la personne de confiance) est associé avec l’accord du patient ; s’il est hors d’état d’exprimer sa volonté, on recherche ses directives anticipées puis le témoignage de la personne de confiance. Le patient peut refuser un traitement après information sur les conséquences.",
    CNPM, saisie=vrai_faux("V Les préférences du patient sont intégrées | Les préférences du patient sont exclues", "V L’abstention fait partie des options présentées | L’abstention n’est pas présentée comme option", "V L’entourage est associé avec l’accord du patient | L’entourage est associé sans l’accord du patient", "F La famille décide à la place d’un patient lucide | Un patient lucide décide pour lui-même", "F Un patient ne peut pas refuser un traitement | Un patient peut refuser un traitement")))
C(Carte("dtp-prescription", "322-08", "medicaments", "Principes de la prescription", "multi", 1,
    "Quels médicaments nécessitent un arrêt progressif ?",
    ["Corticoïdes, bêtabloquants, benzodiazépines, antiépileptiques"],
    ["Rebond", "Sevrage"],
    "Prescription, surveillance et arrêt",
    "Prescrire : indication validée, balance bénéfice/risque individuelle, posologie et durée définies, objectifs et critères d’efficacité, information du patient, ordonnance conforme (DCI, lisible). Surveiller l’efficacité, la tolérance, l’observance et les interactions ; réévaluer et déprescrire. Arrêt progressif nécessaire pour : corticoïdes au long cours (insuffisance surrénale), bêtabloquants (effet rebond, angor), benzodiazépines et hypnotiques (sevrage, rebond), antiépileptiques (crises), opioïdes, antidépresseurs (syndrome d’arrêt), clonidine (HTA rebond).",
    CNPM, saisie=multiple("+Corticothérapie prolongée", "+Bêtabloquants", "+Benzodiazépines au long cours", "+Antiépileptiques", "Amoxicilline pour une angine", "Paracétamol pour une fièvre de 2 jours")))
C(Carte("dtp-cpa", "322-09", "prises-en-charge", "Consultation pré-anesthésique", "truefalse", 1,
    "Consultation pré-anesthésique : vrai ou faux ?",
    ["Obligatoire, plusieurs jours avant, par un anesthésiste"],
    ["Délai", "Visite"],
    "Consultation pré-anesthésique",
    "La consultation pré-anesthésique est obligatoire avant toute anesthésie programmée, réalisée par un médecin anesthésiste-réanimateur plusieurs jours avant l’intervention (au moins 48 heures, sauf urgence). Elle évalue le risque (antécédents, score ASA, critères d’intubation difficile, traitements, allergies), prescrit les examens utiles (non systématiques), organise la gestion des traitements, informe le patient et recueille son consentement. Elle est complétée par la visite pré-anesthésique dans les heures précédant l’anesthésie.",
    SFAR, saisie=vrai_faux("V Elle est obligatoire avant une anesthésie programmée | Elle est facultative avant une anesthésie programmée", "V Elle a lieu plusieurs jours avant l’intervention | Elle a lieu le jour même de l’intervention", "V Elle évalue le risque d’intubation difficile | Elle n’évalue pas le risque d’intubation difficile", "F Elle peut être remplacée par la visite de la veille", "F Un bilan biologique complet est requis | Le bilan biologique dépend du patient et de l’intervention")))
C(Carte("dtp-jeune", "322-10", "seuils", "Jeûne préopératoire", "match", 1,
    "Associez chaque apport à la durée de jeûne avant une anesthésie programmée.",
    ["Liquides clairs → 2 heures"],
    ["Solides", "Liquides clairs"],
    "Jeûne pré-anesthésique",
    "Recommandations SFAR et européennes chez l’adulte et l’enfant : arrêt des solides (et du lait non maternel) 6 heures avant l’anesthésie, des liquides clairs (eau, thé, café sans lait, jus sans pulpe, boissons sucrées) jusqu’à 2 heures avant, lait maternel 4 heures avant chez le nourrisson. Un jeûne prolongé inutile augmente l’inconfort, la déshydratation et l’hypoglycémie. Le jeûne vise à réduire le risque d’inhalation du contenu gastrique ; il ne s’applique pas à l’urgence (estomac plein, induction en séquence rapide).",
    SFAR, saisie=appariement(("Repas solide", "6 heures"), ("Lait maternel", "4 heures"), ("Eau ou café sans lait", "2 heures"))))
C(Carte("dtp-periop", "322-11", "medicaments", "Gestion des traitements avant une intervention", "sort", 2,
    "Classez chaque traitement : habituellement poursuivi ou suspendu avant une chirurgie ?",
    ["Bêtabloquant → poursuivi"],
    ["Antiagrégant", "Anticoagulant"],
    "Gestion pluridisciplinaire des traitements",
    "Habituellement poursuivis : bêtabloquants (risque de rebond ischémique), aspirine en prévention secondaire (sauf chirurgie à haut risque hémorragique), statines, corticoïdes (avec supplémentation si besoin), antiépileptiques, antiparkinsoniens, la plupart des psychotropes. Habituellement suspendus : anticoagulants oraux directs (24 à 72 heures selon le risque hémorragique et la fonction rénale), AVK (5 jours, avec relais selon le risque thrombotique), clopidogrel (5 jours si possible), IEC et ARA2 la veille (hypotension à l’induction), metformine, iSGLT2 (acidocétose). La décision est pluridisciplinaire (anesthésiste, chirurgien, cardiologue).",
    SFAR, saisie=tri("Poursuivi", "Suspendu",
        a=["Bêtabloquant", "Aspirine en prévention secondaire", "Statine"],
        b=["Apixaban", "Warfarine", "Dapagliflozine", "Ramipril la veille"])))
C(Carte("dtp-sevrage", "322-12", "prises-en-charge", "Sevrage médicamenteux", "multi", 2,
    "Quels principes guident le sevrage d’une benzodiazépine prise depuis des années ?",
    ["Décroissance progressive sur semaines à mois"],
    ["Progressif", "Effets de l’arrêt"],
    "Sevrage médicamenteux",
    "Indications de sevrage : dépendance, usage prolongé non justifié (benzodiazépines, hypnotiques, opioïdes), effets indésirables, médicament potentiellement inapproprié chez le sujet âgé. Principes : décision partagée et information, décroissance progressive (benzodiazépines : sur 4 à 12 semaines voire plus, par paliers de 10 à 25 %), jamais d’arrêt brutal (syndrome de sevrage, convulsions, rebond d’insomnie ou d’anxiété), accompagnement psychologique (TCC), suivi rapproché, traitement des comorbidités. Opioïdes : réduction progressive ou traitement de substitution en cas d’addiction.",
    CNPM, saisie=multiple("+Décroissance progressive par paliers", "+Durée de plusieurs semaines à mois", "+Accompagnement psychologique", "+Information sur le rebond d’insomnie", "Arrêt brutal pour éviter la dépendance", "Relais par un hypnotique Z à dose croissante")))
C(Carte("dtp-mecanismes", "322-13", "mecanismes", "Mécanismes des interactions médicamenteuses", "sort", 2,
    "Classez chaque interaction : pharmacocinétique ou pharmacodynamique ?",
    ["Inhibition du CYP3A4 → pharmacocinétique"],
    ["Concentration", "Effet"],
    "Mécanismes des interactions",
    "Interactions pharmacocinétiques : modification de la concentration d’un médicament par un autre, au niveau de l’absorption (pansements gastriques, chélation des cyclines et fluoroquinolones par le calcium ou le fer), de la distribution (déplacement de la fixation protéique), du métabolisme (induction ou inhibition des cytochromes P450, de la glycoprotéine P) ou de l’élimination rénale (AINS et lithium). Interactions pharmacodynamiques : addition ou antagonisme d’effets sans changement de concentration (allongement du QT, syndrome sérotoninergique, hyperkaliémie IEC + spironolactone, sédation additive, risque hémorragique anticoagulant + AINS).",
    CNPM, saisie=tri("Pharmacocinétique", "Pharmacodynamique",
        a=["Clarithromycine augmentant la ciclosporinémie", "Calcium diminuant l’absorption de la ciprofloxacine", "AINS augmentant la lithémie"],
        b=["Deux médicaments allongeant le QT", "IEC et spironolactone : hyperkaliémie", "Tramadol et ISRS : syndrome sérotoninergique"])))
C(Carte("dtp-classes", "322-14", "medicaments", "Médicaments à risque d’interaction", "match", 1,
    "Associez chaque médicament à son rôle dans les interactions.",
    ["Rifampicine → inducteur enzymatique puissant"],
    ["Inducteur", "Marge étroite"],
    "Classes concernées",
    "Inducteurs enzymatiques (baisse des concentrations et de l’efficacité des médicaments associés : contraceptifs, AVK, AOD, immunosuppresseurs) : rifampicine, carbamazépine, phénytoïne, phénobarbital, millepertuis, efavirenz. Inhibiteurs (hausse des concentrations, toxicité) : macrolides (sauf spiramycine), antifongiques azolés, ritonavir, amiodarone, jus de pamplemousse. Médicaments à marge thérapeutique étroite, les plus exposés : AVK, digoxine, lithium, ciclosporine et tacrolimus, antiépileptiques, théophylline, colchicine.",
    CNPM, saisie=appariement(("Rifampicine", "Inducteur enzymatique"), ("Clarithromycine", "Inhibiteur enzymatique"), ("Lithium", "Marge thérapeutique étroite"), ("Millepertuis", "Inducteur d’automédication"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "dtp-obese": "lot-322-01",
    "dtp-enfant": "lot-322-02",
    "dtp-grossesse": "lot-322-03",
    "dtp-age": "lot-322-04",
    "dtp-ir": "lot-322-05",
    "dtp-ih": "lot-322-06",
    "dtp-partagee": "lot-322-07",
    "dtp-prescription": "lot-322-08",
    "dtp-cpa": "lot-322-09",
    "dtp-jeune": "lot-322-10",
    "dtp-periop": "lot-322-11",
    "dtp-sevrage": "lot-322-12",
    "dtp-mecanismes": "lot-322-13",
    "dtp-classes": "lot-322-14"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 12) ---
C(Carte("dtp-d-int1", "322-14", "prises-en-charge", "Inducteurs enzymatiques", "single", 4,
    "Rifampicine associée : effet sur les médicaments métabolisés par le CYP3A4 ?",
    ["Baisse des concentrations"],
    ["Induction", "Efficacité"],
    "Effet",
    "Interactions : inducteurs enzymatiques (rifampicine, carbamazépine, phénytoïne, millepertuis) : baisse des concentrations et de l’efficacité des médicaments associés (contraceptifs, AVK, immunosuppresseurs) ; inhibiteurs (macrolides sauf spiramycine, antifongiques azolés, inhibiteurs de protéase, jus de pamplemousse) : hausse des concentrations et toxicité (statines, colchicine, immunosuppresseurs).",
    CNPM, saisie=unique("+Baisse des concentrations", "Hausse des concentrations", "Concentrations inchangées en pratique", "Toxicité rénale")))
C(Carte("dtp-d-int2", "322-14", "prises-en-charge", "Inhibiteurs enzymatiques", "multi", 5,
    "Inhibiteurs du CYP3A4 ?",
    ["Clarithromycine, azolés, ritonavir, pamplemousse"],
    ["Toxicité", "Macrolides"],
    "Liste",
    "Inhibiteurs : macrolides (sauf spiramycine), antifongiques azolés, inhibiteurs de protéase (ritonavir), jus de pamplemousse.",
    CNPM, saisie=multiple("+Clarithromycine", "+Kétoconazole", "+Ritonavir", "Rifampicine", "Millepertuis")))
C(Carte("dtp-d-int3", "322-14", "prises-en-charge", "Contraception et inducteur", "single", 5,
    "Pilule et carbamazépine : risque ?",
    ["Échec contraceptif"],
    ["Inducteur", "Grossesse"],
    "Conséquence",
    "Les inducteurs enzymatiques baissent les concentrations des estroprogestatifs : contraception non hormonale ou DIU.",
    CNPM, saisie=unique("+Échec contraceptif", "Surdosage en carbamazépine", "Thrombose", "Hépatite")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("dtp-b-pres1", "322-08", "prises-en-charge", "Principes de prescription", "multiple", 4,
    "Principes d’une bonne prescription ?",
    ["Indication validée", "Bénéfice/risque individuel", "Durée définie", "Critères d’efficacité"],
    ["Ordonnance", "Réévaluation"],
    "Principes",
    "Prescrire : indication validée, balance bénéfice/risque individuelle, posologie et durée définies, critères d’efficacité et de tolérance, ordonnance conforme, réévaluation. Arrêt progressif nécessaire pour bêtabloquants, benzodiazépines, corticoïdes, antiépileptiques, antidépresseurs, opioïdes.",
    CNPM, saisie=multiple("+Indication validée", "+Bénéfice/risque individuel", "+Durée définie", "+Critères d’efficacité", "Prescription sans limite de durée", "Demande insistante du patient")))
C(Carte("dtp-b-pres2", "322-08", "prises-en-charge", "Arrêt progressif", "multiple", 4,
    "Médicaments à arrêter progressivement ?",
    ["Bêtabloquants", "Benzodiazépines", "Corticoïdes au long cours", "Antiépileptiques"],
    ["Rebond", "Sevrage"],
    "Arrêt",
    "Arrêt progressif nécessaire pour éviter rebond ou sevrage : bêtabloquants (rebond angineux), benzodiazépines, corticoïdes au long cours (insuffisance surrénale), antiépileptiques, antidépresseurs, opioïdes.",
    CNPM, saisie=multiple("+Bêtabloquants", "+Benzodiazépines", "+Corticoïdes au long cours", "+Antiépileptiques", "Amoxicilline", "Paracétamol")))
C(Carte("dtp-b-pre1", "322-11", "prises-en-charge", "Aspirine avant chirurgie", "single", 4,
    "Aspirine en prévention secondaire avant chirurgie : conduite ?",
    ["Maintien habituel"],
    ["Hémorragie", "Neurochirurgie"],
    "Conduite",
    "Avant une intervention : aspirine maintenue sauf chirurgie à haut risque hémorragique ; AOD arrêtés 24 à 72 heures selon le risque hémorragique et la fonction rénale, sans relais ; AVK arrêtés avec relais selon le risque thrombotique ; bêtabloquants maintenus (risque de rebond ischémique) ; corticoïdes maintenus avec supplémentation si besoin.",
    SFAR, saisie=unique("+Maintien habituel", "Arrêt 10 jours avant", "Relais par HBPM", "Remplacement par clopidogrel")))
C(Carte("dtp-b-pre2", "322-11", "prises-en-charge", "AOD avant chirurgie", "single", 4,
    "AOD avant chirurgie programmée : délai d’arrêt ?",
    ["24 à 72 heures"],
    ["Fonction rénale", "Sans relais"],
    "Délai",
    "Les AOD sont arrêtés 24 à 72 heures avant selon le risque hémorragique de l’intervention et la fonction rénale, sans relais par héparine.",
    SFAR, saisie=unique("+24 à 72 heures", "10 jours avec relais HBPM", "Le matin même", "3 semaines")))
C(Carte("dtp-b-pre3", "322-11", "prises-en-charge", "Bêtabloquant périopératoire", "single", 5,
    "Bêtabloquant au long cours avant chirurgie : conduite ?",
    ["Maintien"],
    ["Rebond", "Ischémie"],
    "Conduite",
    "Les bêtabloquants sont maintenus en périopératoire : leur arrêt expose à un rebond ischémique (tachycardie, infarctus).",
    SFAR, saisie=unique("+Maintien", "Arrêt la veille", "Arrêt 1 semaine avant", "Remplacement par un IEC")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("dtp-n-enf1", "322-02", "prises-en-charge", "Médicaments chez l’enfant", "multiple", 5,
    "Enfant : principes d’adaptation des médicaments ?",
    ["Dose au poids", "Formes galéniques adaptées", "Pipettes doseuses"],
    ["Immaturité", "Surface corporelle"],
    "Principes",
    "Chez l’enfant : posologie au poids ou selon la surface corporelle, formes galéniques adaptées, pipettes doseuses dédiées ; immaturité enzymatique hépatique et rénale du nouveau-né (syndrome du bébé gris au chloramphénicol).",
    CNPM, saisie=multiple("+Dose au poids", "+Formes galéniques adaptées", "+Pipettes doseuses", "Dose adulte divisée par deux", "Cuillère à soupe de cuisine")))
C(Carte("dtp-n-enf2", "322-02", "complications", "Bébé gris", "single", 5,
    "Syndrome du bébé gris : médicament ?",
    ["Chloramphénicol"],
    ["Glucuronoconjugaison", "Nouveau-né"],
    "Médicament",
    "Le syndrome du bébé gris (collapsus) est dû au chloramphénicol par immaturité de la glucuronoconjugaison du nouveau-né.",
    CNPM, saisie=unique("+Chloramphénicol", "Amoxicilline", "Paracétamol", "Gentamicine")))
C(Carte("dtp-n-gro1", "322-03", "prises-en-charge", "Médicaments et grossesse", "truefalse", 5,
    "Médicaments, grossesse et allaitement : vrai ou faux ?",
    ["Vrai/Faux"],
    ["CRAT", "Organogenèse"],
    "Principes",
    "Ne prescrire que le nécessaire, en choisissant les molécules les mieux évaluées (CRAT) ; risque malformatif au premier trimestre pendant l’organogenèse ; IEC et ARA2 contre-indiqués aux 2e et 3e trimestres ; allaitement : la plupart des médicaments sont compatibles, vérifier le passage dans le lait.",
    CRAT, saisie=vrai_faux("V Le risque malformatif concerne surtout le premier trimestre | Le risque malformatif concerne surtout le troisième trimestre", "V Les ARA2 sont contre-indiqués aux 2e et 3e trimestres | Les ARA2 sont recommandés aux 2e et 3e trimestres", "V La plupart des médicaments sont compatibles avec l’allaitement | La plupart des médicaments imposent l’arrêt de l’allaitement")))
C(Carte("dtp-n-age1", "322-04", "mecanismes", "Pharmacologie du sujet âgé", "multiple", 5,
    "Sujet âgé : modifications pharmacologiques ?",
    ["Plus de masse grasse", "Moins d’eau totale", "Fraction libre augmentée", "Sensibilité cérébrale accrue"],
    ["Distribution", "Albumine"],
    "Modifications",
    "Chez la personne âgée : augmentation de la masse grasse, diminution de l’eau totale, hypoalbuminémie (fraction libre augmentée), baisse de la clairance rénale, sensibilité accrue du système nerveux central ; outils : critères STOPP/START.",
    CNPM, saisie=multiple("+Plus de masse grasse", "+Moins d’eau totale", "+Fraction libre augmentée", "+Sensibilité cérébrale accrue", "Clairance rénale augmentée", "Absorption digestive accélérée")))
C(Carte("dtp-n-age2", "322-04", "scores", "Outil de prescription gériatrique", "single", 5,
    "Prescription chez le sujet âgé : outil de revue ?",
    ["STOPP/START"],
    ["Inapproprié", "Omission"],
    "Outil",
    "Les critères STOPP/START repèrent les prescriptions inappropriées et les omissions chez la personne âgée.",
    CNPM, saisie=unique("+STOPP/START", "CHA2DS2-VA", "Child-Pugh", "Glasgow")))
C(Carte("dtp-n-ir1", "322-05", "medicaments", "Médicaments et insuffisance rénale", "multiple", 5,
    "Insuffisance rénale : médicaments à adapter ?",
    ["Anticoagulants oraux directs", "Metformine", "Certaines bêtalactamines", "Aminosides"],
    ["Clairance", "Cockcroft"],
    "Adaptation",
    "Adapter selon le DFG (CKD-EPI ou Cockcroft-Gault selon le RCP) : AOD, metformine (contre-indiquée sous 30 mL/min), certaines bêtalactamines, aminosides ; éviter les néphrotoxiques (AINS, produits de contraste iodés sans précaution).",
    CNPM, saisie=multiple("+Anticoagulants oraux directs", "+Metformine", "+Certaines bêtalactamines", "+Aminosides", "Paracétamol à dose usuelle", "Ceftriaxone à dose usuelle")))
C(Carte("dtp-n-ir2", "322-05", "seuils", "Metformine et DFG", "single", 5,
    "Metformine : contre-indiquée sous quel DFG ?",
    ["30 mL/min"],
    ["Lactique", "Biguanide"],
    "Seuil",
    "La metformine est contre-indiquée sous 30 mL/min/1,73 m² (dose réduite entre 30 et 45), risque d’acidose lactique.",
    CNPM, saisie=unique("+30 mL/min", "90 mL/min", "60 mL/min", "10 mL/min")))
C(Carte("dtp-n-ih1", "322-06", "prises-en-charge", "Médicaments et insuffisance hépatique", "multiple", 5,
    "Insuffisance hépatique : principes de prescription ?",
    ["Espacer les prises", "Éviter les sédatifs", "Surveiller la fonction rénale"],
    ["Child-Pugh", "Métabolisme"],
    "Principes",
    "Pas de marqueur simple de la capacité métabolique hépatique : on s’appuie sur la gravité (Child-Pugh) ; réduire les doses ou espacer les prises des médicaments à forte métabolisation hépatique, fraction libre augmentée (hypoalbuminémie), éviter les sédatifs (encéphalopathie hépatique), AINS et néphrotoxiques ; surveiller la fonction rénale.",
    CNPM, saisie=multiple("+Espacer les prises", "+Éviter les sédatifs", "+Surveiller la fonction rénale", "AINS à dose pleine", "Benzodiazépines à demi-vie longue")))
C(Carte("dtp-n-jeu1", "322-10", "seuils", "Jeûne préopératoire", "match", 5,
    "Associer aliment et durée de jeûne avant anesthésie",
    ["Associer"],
    ["Inhalation", "Vidange"],
    "Délais",
    "SFAR et recommandations européennes chez l’adulte : solides 6 h, lait maternel 4 h, liquides clairs (eau, boissons sucrées sans pulpe) jusqu’à 2 h. Le jeûne vise à réduire le risque d’inhalation ; un jeûne prolongé inutile augmente l’inconfort ; si estomac plein : induction en séquence rapide.",
    SFAR, saisie=appariement(("Repas solide", "6 heures"), ("Lait maternel", "4 heures"), ("Liquide clair", "2 heures"))))
C(Carte("dtp-n-jeu2", "322-10", "prises-en-charge", "Estomac plein", "single", 5,
    "Chirurgie urgente, estomac plein : technique d’induction ?",
    ["Séquence rapide"],
    ["Inhalation", "Sellick"],
    "Technique",
    "Patient à estomac plein : induction en séquence rapide (crush induction) pour limiter le risque d’inhalation.",
    SFAR, saisie=unique("+Séquence rapide", "Induction inhalatoire lente", "Masque laryngé", "Sédation légère")))
C(Carte("dtp-n-int1", "322-13", "mecanismes", "Interactions médicamenteuses", "match", 5,
    "Associer interaction et mécanisme",
    ["Associer"],
    ["Pharmacocinétique", "Pharmacodynamique"],
    "Mécanismes",
    "Pharmacocinétique : modification de la concentration d’un médicament par un autre (inhibition des cytochromes P450, induction, déplacement de la fixation protéique, pansements gastriques diminuant l’absorption). Pharmacodynamique : addition ou antagonisme d’effets sans changement de concentration (risque hémorragique anticoagulant + AINS).",
    CNPM, saisie=appariement(("Clarithromycine + statine", "Inhibition CYP3A4"), ("Rifampicine + pilule", "Induction enzymatique"), ("Anticoagulant + AINS", "Addition d’effets"), ("Pansement gastrique", "Absorption diminuée"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("dtp-o-cpa1", "322-09", "prises-en-charge", "Consultation pré-anesthésique", "multiple", 3,
    "Consultation pré-anesthésique : objectifs ?",
    ["Recueillir antécédents et traitements", "Prescrire les examens utiles", "Organiser la gestion des traitements", "Informer et recueillir le consentement"],
    ["Délai", "Risque"],
    "Objectifs",
    "Obligatoire au moins 48 heures avant un acte programmé, sauf urgence : recueille antécédents et traitements, évalue le risque (ASA, intubation), prescrit les examens utiles (non systématiques), organise la gestion des traitements (anticoagulants, antiagrégants), informe le patient et recueille son consentement. Visite pré-anesthésique la veille ou le jour même.",
    SFAR, saisie=multiple("+Recueillir antécédents et traitements", "+Prescrire les examens utiles", "+Organiser la gestion des traitements", "+Informer et recueillir le consentement", "Réaliser l’induction", "Prescrire un bilan standard identique")))
C(Carte("dtp-o-cpa2", "322-09", "seuils", "Délai de la consultation d’anesthésie", "unique", 3,
    "Consultation pré-anesthésique : délai minimal avant un acte programmé ?",
    ["48 heures"],
    ["Programmé", "Réflexion"],
    "Délai",
    "La consultation d’anesthésie a lieu au moins 48 heures avant un acte programmé (sauf urgence), puis une visite pré-anesthésique est faite dans les heures précédant l’intervention.",
    SFAR, saisie=unique("+48 heures", "1 heure", "1 mois", "6 mois")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("dtp-i-sev1", "322-12", "prises-en-charge", "Sevrage médicamenteux : indications", "multiple", 4,
    "Sevrage médicamenteux : indications ?",
    ["Usage prolongé non justifié", "Médicament inapproprié chez le sujet âgé", "Addiction", "Effets indésirables"],
    ["Benzodiazépines", "Paliers"],
    "Indications",
    "Indications de sevrage : usage prolongé non justifié (benzodiazépines, opioïdes, IPP), médicament potentiellement inapproprié chez le sujet âgé, effets indésirables, mésusage ou addiction (traitement de substitution en cas d’addiction aux opioïdes). Décroissance progressive par paliers de 10 à 25 %, sur 4 à 12 semaines voire plus.",
    CNPM, saisie=multiple("+Usage prolongé non justifié", "+Médicament inapproprié chez le sujet âgé", "+Addiction", "+Effets indésirables", "Efficacité démontrée et bonne tolérance", "Demande d’un proche sans indication")))
C(Carte("dtp-i-sev2", "322-12", "prises-en-charge", "Sevrage des benzodiazépines", "unique", 4,
    "Arrêt d’une benzodiazépine au long cours : modalité ?",
    ["Paliers de 10 à 25 % sur 4 à 12 semaines"],
    ["Rebond", "Progressif"],
    "Sevrage",
    "Arrêt progressif par paliers de 10 à 25 % de la dose, sur 4 à 12 semaines voire plus, pour limiter le rebond et le syndrome de sevrage (convulsions possibles en cas d’arrêt brutal).",
    CNPM, saisie=unique("+Paliers de 10 à 25 % sur 4 à 12 semaines", "Arrêt brutal le jour même", "Remplacement par un autre hypnotique", "Paliers de 50 % chaque jour pendant une semaine")))
C(Carte("dtp-i-sev3", "322-12", "prises-en-charge", "Addiction aux opioïdes : sevrage", "unique", 4,
    "Addiction aux opioïdes : stratégie de première intention ?",
    ["Traitement de substitution"],
    ["Méthadone", "Buprénorphine"],
    "Opioïdes",
    "En cas d’addiction aux opioïdes, un traitement de substitution (méthadone, buprénorphine) est privilégié par rapport à un sevrage sec.",
    CNPM, saisie=unique("+Traitement de substitution", "Sevrage sec à domicile", "Benzodiazépine au long cours", "Naloxone quotidienne")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("dtp-l-obe1", "322-01", "medicaments", "Médicaments et obésité", "truefalse", 3,
    "Obésité : antibiotiques, HBPM et DFG, vrai ou faux ?",
    ["Évaluer"],
    ["Poids", "Pharmacocinétique"],
    "Principes",
    "L’obésité modifie le volume de distribution : les médicaments lipophiles (certains anesthésiques) se distribuent davantage dans le tissu adipeux. Les antibiotiques nécessitent souvent des doses plus élevées ; HBPM à dose curative adaptée au poids réel (avec surveillance anti-Xa si poids extrême). La fonction rénale estimée doit être interprétée avec prudence.",
    SFAR, saisie=vrai_faux("V Volume de distribution modifié | Volume de distribution inchangé", "V Antibiotiques souvent à dose plus élevée | Antibiotiques à dose réduite", "V DFG estimé à interpréter avec prudence | DFG estimé fiable sans réserve")))
C(Carte("dtp-l-dmp1", "322-07", "sante-publique", "Décision médicale partagée", "order", 3,
    "Décision médicale partagée : étapes ?",
    ["Informer sur les options", "Explorer les valeurs du patient", "Délibérer ensemble", "Faire un choix commun"],
    ["Éthique", "Préférences"],
    "Étapes",
    "Décision médicale partagée : informer sur les options, leurs bénéfices et leurs risques ; explorer les valeurs et préférences du patient ; délibérer ; aboutir à un choix commun, réévaluable. S’il est hors d’état d’exprimer sa volonté, on recherche ses directives anticipées puis le témoignage de la personne de confiance, à défaut des proches.",
    CNPM, saisie=ordre("Informer sur les options", "Explorer les valeurs du patient", "Délibérer ensemble", "Faire un choix commun")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("dtp-u2-pre1", "322-11", "medicaments", "Traitements avant une chirurgie", "match", 3,
    "Associer chaque traitement à sa gestion préopératoire.",
    ["Appariement"],
    ["Anesthésie", "Opération"],
    "Gestion",
    "Aspirine maintenue sauf chirurgie à haut risque hémorragique (neurochirurgie). Les AOD sont arrêtés 24 à 72 heures avant selon le risque hémorragique de l’intervention et la fonction rénale. AVK arrêtés avec relais selon le risque thrombotique. Bêtabloquants maintenus : leur arrêt expose à un rebond ischémique. Corticoïdes maintenus avec supplémentation si besoin.",
    SFAR, saisie=appariement(("Bêtabloquant", "Poursuivi"), ("AOD", "Arrêt 24 à 72 h avant"), ("AVK", "Relais selon le risque thrombotique"), ("Corticothérapie au long cours", "Supplémentation"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("dtp-w2-ind1", "322-14", "medicaments", "Inducteurs enzymatiques", "multiple", 2,
    "Inducteurs enzymatiques puissants ?",
    ["Rifampicine", "Carbamazépine", "Phénytoïne"],
    ["Cytochrome", "Interaction"],
    "Accélération",
    "Inducteurs enzymatiques (baisse de l’efficacité des médicaments associés) : rifampicine, carbamazépine, phénytoïne, phénobarbital, millepertuis. Inhibiteurs : macrolides sauf spiramycine, azolés, inhibiteurs de protéase, jus de pamplemousse.",
    CNPM, saisie=multiple("+Rifampicine", "+Carbamazépine", "+Phénytoïne", "Clarithromycine", "Fluconazole")))
C(Carte("dtp-w2-mac1", "322-14", "medicaments", "Macrolide sans inhibition enzymatique", "unique", 2,
    "Macrolide sans inhibition notable du CYP3A4 ?",
    ["Spiramycine"],
    ["Cytochrome", "Antibiotique"],
    "Exception",
    "Les macrolides inhibent le CYP3A4 (risque avec statines, immunosuppresseurs, alcaloïdes de l’ergot de seigle), sauf la spiramycine. La clarithromycine et l’érythromycine sont les plus inhibitrices.",
    CNPM, saisie=unique("+Spiramycine", "Clarithromycine", "Érythromycine", "Josamycine")))
C(Carte("dtp-w2-enf1", "322-02", "medicaments", "Prescription chez l’enfant", "truefalse", 2,
    "Médicaments chez l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pédiatrie", "Posologie"],
    "Immaturité",
    "Chez le nouveau-né : immaturité enzymatique hépatique (glucuronoconjugaison faible, syndrome gris du chloramphénicol) et rénale. Posologie au poids ou à la surface corporelle. Restrictions classiques : tétracyclines avant 8 ans, fluoroquinolones, aspirine (Reye), codéine avant 12 ans.",
    CNPM, saisie=vrai_faux("V Syndrome gris : chloramphénicol | Syndrome gris : amoxicilline", "V Posologie au poids ou à la surface | Posologie identique à l’adulte", "V Glucuronoconjugaison immature du nouveau-né | Glucuronoconjugaison accrue du nouveau-né")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("dtp-x2-ir1", "322-05", "medicaments", "Médicaments et insuffisance rénale", "truefalse", 2,
    "Prescription chez l’insuffisant rénal : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Posologie"],
    "Adaptation",
    "Insuffisance rénale : adapter la posologie au DFG (CKD-EPI ou Cockcroft-Gault selon le RCP), éviter les néphrotoxiques (AINS, aminosides, produits de contraste iodés sans précaution). Metformine : risque d’acidose lactique, réduire ou arrêter selon le DFG.",
    CNPM, saisie=vrai_faux("V Adapter au DFG | Posologie standard", "V Metformine : risque d’acidose lactique | Metformine : risque d’hyperkaliémie", "V Éviter les AINS | AINS préférés aux paliers 1")))
C(Carte("dtp-x2-ih1", "322-06", "medicaments", "Médicaments et insuffisance hépatique", "truefalse", 3,
    "Prescription chez l’insuffisant hépatique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Foie", "Posologie"],
    "Adaptation",
    "Il n’existe pas de marqueur simple de la capacité métabolique hépatique : on s’appuie sur la gravité (Child-Pugh). Hypoalbuminémie : fraction libre augmentée. Éviter les médicaments favorisant encéphalopathie hépatique (sédatifs), hémorragie digestive (AINS, anticoagulants) et rétention hydrosodée (AINS).",
    CNPM, saisie=vrai_faux("V Pas de marqueur simple | Créatinine comme marqueur simple", "V Score de Child-Pugh utile | Score de Child-Pugh inutile", "V Fraction libre augmentée | Fraction libre diminuée")))
C(Carte("dtp-x2-arr1", "322-08", "medicaments", "Arrêt progressif des médicaments", "match", 2,
    "Associer chaque médicament au risque d’un arrêt brutal.",
    ["Appariement"],
    ["Sevrage", "Prescription"],
    "Arrêt",
    "Arrêt progressif nécessaire pour éviter rebond ou syndrome d’arrêt : bêtabloquants (rebond angineux, troubles du rythme), corticoïdes au long cours (insuffisance surrénale), benzodiazépines (syndrome de sevrage, convulsions), antidépresseurs (syndrome d’arrêt), clonidine (poussée hypertensive).",
    CNPM, saisie=appariement(("Bêtabloquant", "Rebond angineux"), ("Corticoïde au long cours", "Insuffisance surrénale"), ("Benzodiazépine", "Convulsions"), ("Clonidine", "Poussée hypertensive"))))
C(Carte("dtp-x2-age1", "322-04", "medicaments", "Prescription chez la personne âgée", "multiple", 2,
    "Prescription chez la personne âgée : principes ?",
    ["Débuter à faible dose", "Calculer le DFG", "Vérifier l’observance"],
    ["Gériatrie", "Posologie"],
    "Prudence",
    "Personne âgée : baisse de la fonction rénale (DFG), hypoalbuminémie, sensibilité accrue du système nerveux central ; débuter à faible dose et augmenter lentement, réévaluer l’ordonnance, éviter les médicaments inappropriés (liste de Laroche) mais aussi les omissions, vérifier l’observance.",
    CNPM, saisie=multiple("+Débuter à faible dose", "+Calculer le DFG", "+Vérifier l’observance", "Doubler les doses d’attaque", "Multiplier les prescripteurs")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("dtp-y2-sev1", "322-12", "prises-en-charge", "Sevrage des benzodiazépines", "truefalse", 2,
    "Arrêter une benzodiazépine : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Dépendance", "Anxiolytique"],
    "Sevrage",
    "Indications de sevrage : traitement prolongé sans indication, effets indésirables, sujet âgé. Décision partagée, diminution progressive sur plusieurs semaines à mois (privilégiée par rapport à un sevrage sec : convulsions possibles en cas d’arrêt brutal), suivi rapproché du syndrome de sevrage.",
    CNPM, saisie=vrai_faux("V Diminution progressive | Arrêt brutal privilégié", "V Convulsions si arrêt brutal | Arrêt brutal sans risque", "V Décision partagée | Décision imposée au patient")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("dtp-c3-beta1", "322-11", "medicaments", "Périopératoire : antiagrégant", "unique", 2,
    "Aspirine en prévention secondaire avant chirurgie : exception à l’arrêt ?",
    ["Chirurgie à haut risque hémorragique"],
    ["Chirurgie", "Antiagrégant"],
    "Exception",
    "Gestion pluridisciplinaire préopératoire : les bêtabloquants sont maintenus en périopératoire (leur arrêt expose à un rebond ischémique) ; aspirine maintenue sauf chirurgie à haut risque hémorragique (neurochirurgie, prostate) ; les AOD sont arrêtés 24 à 72 heures avant selon le risque hémorragique de l’intervention et la fonction rénale ; clopidogrel arrêté 5 jours avant si possible.",
    SFAR, saisie=unique("+Chirurgie à haut risque hémorragique", "Chirurgie programmée de durée supérieure à une heure", "Chirurgie de la cataracte", "Extraction dentaire simple")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("dtp-d3-age1", "322-04", "medicaments", "Sujet âgé : pharmacocinétique", "multiple", 2,
    "Sujet âgé : modifications pharmacocinétiques ?",
    ["Baisse de la filtration glomérulaire", "Hausse de la masse grasse", "Baisse de l’albuminémie"],
    ["Âge", "Médicament"],
    "Modifications",
    "Particularités pharmacologiques du sujet âgé : baisse de la fonction rénale (adapter selon le DFG), augmentation de la masse grasse et baisse de l’eau totale (accumulation des lipophiles comme les benzodiazépines), hypoalbuminémie (fraction libre accrue), sensibilité accrue (psychotropes, anticholinergiques), polymédication ; principes : débuter à faible dose, augmenter lentement, réévaluer (STOPP/START).",
    CNPM, saisie=multiple("+Baisse de la filtration glomérulaire", "+Hausse de la masse grasse", "+Baisse de l’albuminémie", "Hausse de l’eau corporelle totale", "Hausse de la clairance hépatique")))
C(Carte("dtp-d3-int1", "322-14", "medicaments", "CYP3A4 : interactions", "match", 2,
    "Médicament et rôle dans les interactions : appariez.",
    ["Appariement"],
    ["Enzymes", "Interaction"],
    "Rôles",
    "Interactions médicamenteuses : inducteurs enzymatiques puissants (rifampicine, carbamazépine, phénytoïne, millepertuis : baisse des concentrations, échec contraceptif) ; inhibiteurs du CYP3A4 (clarithromycine, érythromycine, azolés, ritonavir, jus de pamplemousse : surdosage) ; substrats à marge étroite (ciclosporine, tacrolimus, AVK, simvastatine) ; la spiramycine et l’azithromycine inhibent peu le CYP3A4.",
    CNPM, saisie=appariement(("Millepertuis", "Inducteur enzymatique"), ("Clarithromycine", "Inhibiteur du CYP3A4"), ("Tacrolimus", "Substrat à marge étroite"), ("Spiramycine", "Macrolide peu inhibiteur"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("dtp-e3-ind1", "322-13", "medicaments", "Interactions : inducteurs", "multiple", 2,
    "Inducteurs enzymatiques du cytochrome P450 ?",
    ["Rifampicine", "Carbamazépine", "Millepertuis"],
    ["Foie", "Médicament"],
    "Inducteurs",
    "Interactions médicamenteuses : pharmacocinétiques (absorption, distribution, métabolisme hépatique : inducteurs (rifampicine, carbamazépine, phénytoïne, millepertuis) et inhibiteurs du CYP3A4 (clarithromycine, azolés, ritonavir, jus de pamplemousse), élimination rénale) et pharmacodynamiques (addition ou opposition d’effets : allongement du QT, hyperkaliémie, sédation).",
    CRAT, saisie=multiple("+Rifampicine", "+Carbamazépine", "+Millepertuis", "Clarithromycine", "Fluconazole")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("dtp-i3-aag1", "322-11", "medicaments", "Préopératoire : antiagrégants", "truefalse", 2,
    "Antiagrégants avant une chirurgie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Chirurgie", "Plaquettes"],
    "Antiagrégants",
    "Aspirine maintenue sauf chirurgie à haut risque hémorragique ; clopidogrel arrêté 5 jours avant si possible ; leur arrêt expose à un rebond ischémique (stent récent : avis cardiologique) ; bêtabloquants maintenus en périopératoire ; AOD arrêtés 24 à 72 heures avant selon le risque hémorragique et la fonction rénale.",
    SFAR, saisie=vrai_faux("V Aspirine maintenue en règle | Aspirine arrêtée 10 jours avant en règle", "V Clopidogrel arrêté 5 jours avant | Clopidogrel arrêté la veille", "F Arrêt sans risque ischémique | Arrêt avec risque de rebond ischémique")))
C(Carte("dtp-ov2-aod1", "322-11", "medicaments", "AOD : paramètre modulant l’arrêt", "unique", 3,
    "Interruption préopératoire d’un AOD : donnée biologique modulant sa durée ?",
    ["Clairance de la créatinine"],
    ["Rein", "Élimination"],
    "Délai",
    "Le délai d’arrêt d’un AOD (24 à 72 heures, davantage pour le dabigatran si la fonction rénale est altérée) dépend du risque hémorragique de l’intervention et de la clairance de la créatinine ; pas de relais par héparine en règle ; décision concertée entre chirurgien, anesthésiste et prescripteur.",
    SFAR, saisie=unique("+Clairance de la créatinine", "INR", "Temps de céphaline activée", "Numération plaquettaire")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("dtp-j3-age1", "322-04", "medicaments", "Sujet âgé : adaptation thérapeutique", "truefalse", 2,
    "Prescription chez le sujet âgé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Âgé", "Ordonnance"],
    "Adaptation",
    "Particularités pharmacologiques du sujet âgé : baisse de la fonction rénale, accumulation des lipophiles comme les benzodiazépines, sensibilité accrue du système nerveux central ; éviter les médicaments potentiellement inappropriés (liste de Laroche, psychotropes, anticholinergiques) ; les critères STOPP/START repèrent les prescriptions inappropriées et les omissions chez la personne âgée.",
    CNPM, saisie=vrai_faux("V STOPP/START repère aussi les omissions | STOPP/START ignore les omissions", "V Accumulation des benzodiazépines lipophiles | Élimination accélérée des benzodiazépines", "F Sensibilité cérébrale diminuée | Sensibilité cérébrale accrue")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-322-01", "322-01", "medicaments", "Adaptation des médicaments", "unique", 5,
    "Obèse : quel poids utiliser pour doser la gentamicine ?",
    ["Poids ajusté"],
    ["Hydrophile", "Idéal + 40 % de l’excès"],
    "Traitement",
    "Aminosides : poids ajusté = poids idéal + 0,4 × (réel − idéal).",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Poids ajusté", "Poids réel total", "Poids idéal strict", "Poids de naissance")))
C(Carte("v70-322-02", "322-03", "medicaments", "Adaptation des médicaments", "unique", 5,
    "Fin de grossesse : que deviennent les concentrations de lamotrigine ?",
    ["Elles diminuent"],
    ["Clairance augmentée", "Crises"],
    "Traitement",
    "La glucuronoconjugaison et le débit rénal augmentent : adapter la dose.",
    ("CRAT · Centre de référence sur les agents tératogènes", "https://www.lecrat.fr"), saisie=unique("+Elles diminuent", "Elles doublent", "Elles restent fixes", "Elles deviennent toxiques")))
C(Carte("v70-322-03", "322-07", "prises-en-charge", "Décision partagée", "unique", 4,
    "Quel outil présente options, bénéfices et risques au patient ?",
    ["Aide à la décision"],
    ["Brochure, vidéo", "HAS"],
    "Prise en charge",
    "Les aides à la décision améliorent connaissances et participation.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Aide à la décision", "Certificat médical", "Arbre généalogique", "Protocole de recherche")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-322-04", "322-01", "medicaments", "Adaptation des médicaments", "unique", 7,
    "Obésité : quel volume de distribution pour un médicament lipophile ?",
    ["Augmenté"],
    ["Stockage graisseux", "Demi-vie prolongée"],
    "Traitement",
    "Exemple : diazépam.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Augmenté", "Diminué", "Nul", "Inchangé par principe")))
C(Carte("v70-322-05", "322-01", "medicaments", "Adaptation des médicaments", "unique", 7,
    "HBPM curative chez un patient de 150 kg : quel dosage de contrôle ?",
    ["Activité anti-Xa"],
    ["Pic 3 à 4 heures après", "Risque de surdosage"],
    "Biologie",
    "Dose souvent plafonnée.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Activité anti-Xa", "TP", "INR", "Ferritine")))
C(Carte("v70-322-06", "322-03", "medicaments", "Adaptation des médicaments", "unique", 7,
    "Grossesse : dès quel terme les AINS sont-ils formellement contre-indiqués ?",
    ["6e mois"],
    ["24 SA", "Rein et canal artériel du fœtus"],
    "Durée",
    "Même une seule prise, collyre compris.",
    ("CRAT · Centre de référence sur les agents tératogènes", "https://www.lecrat.fr"), saisie=unique("+6e mois", "2e semaine", "9e mois seulement", "3e semaine")))
C(Carte("v70-322-07", "322-03", "medicaments", "Adaptation des médicaments", "unique", 7,
    "Allaitement : quel antalgique opioïde évite-t-on ?",
    ["Codéine"],
    ["Métaboliseurs ultrarapides", "Apnée du nourrisson"],
    "Traitement",
    "Tramadol également.",
    ("CRAT · Centre de référence sur les agents tératogènes", "https://www.lecrat.fr"), saisie=unique("+Codéine", "Paracétamol", "Ibuprofène", "Lidocaïne")))
C(Carte("v70-322-08", "322-06", "medicaments", "Adaptation des médicaments", "unique", 7,
    "Insuffisance hépatique : quelle étape du métabolisme est la mieux conservée ?",
    ["Glucuronoconjugaison"],
    ["Phase II", "Lorazépam, oxazépam"],
    "Traitement",
    "Cytochromes : phase I diminuée.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Glucuronoconjugaison", "Filtration glomérulaire", "Hydroxylation", "Désalkylation")))
C(Carte("v70-322-09", "322-06", "medicaments", "Adaptation des médicaments", "unique", 7,
    "Cirrhose : pourquoi le propranolol oral agit-il davantage ?",
    ["Premier passage réduit"],
    ["Shunts porto-caves", "Biodisponibilité accrue"],
    "Traitement",
    "Débuter à faible dose.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Premier passage réduit", "Rein accéléré", "Absorption nulle", "Albumine augmentée")))
C(Carte("v70-322-10", "322-09", "sante-publique", "Anesthésie", "unique", 7,
    "Score ASA : que mesure-t-il ?",
    ["État de santé préopératoire"],
    ["De 1 à 6", "Mortalité corrélée"],
    "Évaluation",
    "ASA 3 : maladie sévère non invalidante.",
    ("SFAR · Recommandations sur la consultation pré-anesthésique, le jeûne préopératoire et la gestion périopératoire des traitements", "https://sfar.org"), saisie=unique("+État de santé préopératoire", "Difficulté d’intubation", "Douleur", "Durée du bloc")))
C(Carte("v70-322-11", "322-09", "signes", "Anesthésie", "unique", 7,
    "Mallampati : que cherche-t-il à prévoir ?",
    ["Intubation délicate"],
    ["Bouche ouverte, langue tirée", "Quatre classes"],
    "Sémiologie",
    "Distance thyromentonnière aussi.",
    ("SFAR · Recommandations sur la consultation pré-anesthésique, le jeûne préopératoire et la gestion périopératoire des traitements", "https://sfar.org"), saisie=unique("+Intubation délicate", "Hémorragie", "Nausées", "Réveil retardé")))
C(Carte("v70-322-12", "322-10", "sante-publique", "Anesthésie", "unique", 7,
    "Jeûne préopératoire : que craint-on de l’estomac plein ?",
    ["Inhalation bronchique"],
    ["Syndrome de Mendelson", "Réflexes abolis"],
    "Santé publique",
    "Grossesse, occlusion : estomac plein.",
    ("SFAR · Recommandations sur la consultation pré-anesthésique, le jeûne préopératoire et la gestion périopératoire des traitements", "https://sfar.org"), saisie=unique("+Inhalation bronchique", "Hypoglycémie", "Hémorragie", "Retard de réveil")))
C(Carte("v70-322-13", "322-10", "sante-publique", "Anesthésie", "unique", 7,
    "Jeûne : quel délai après un lait de vache ou maternisé ?",
    ["6 heures"],
    ["Assimilé à un repas léger", "Nourrisson compris"],
    "Échéance",
    "Lait de mère : 4 heures.",
    ("SFAR · Recommandations sur la consultation pré-anesthésique, le jeûne préopératoire et la gestion périopératoire des traitements", "https://sfar.org"), saisie=unique("+6 heures", "1 heure", "2 heures", "12 heures")))
C(Carte("v70-322-14", "322-13", "medicaments", "Interactions", "unique", 7,
    "Pamplemousse : quel mécanisme augmente la simvastatine ?",
    ["Inhibition du CYP3A4"],
    ["Rhabdomyolyse", "Paroi intestinale"],
    "Traitement",
    "Même effet avec le tacrolimus.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Inhibition du CYP3A4", "Induction du CYP2D6", "Compétition rénale", "Inhibition du CYP2C9")))
C(Carte("v70-322-15", "322-13", "medicaments", "Interactions", "unique", 7,
    "Digoxine et amiodarone : quel mécanisme élève la digoxinémie ?",
    ["Inhibition de la P-glycoprotéine"],
    ["Transporteur d’efflux", "Réduire la dose de moitié"],
    "Traitement",
    "Vérapamil : même effet.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Inhibition de la P-glycoprotéine", "Induction enzymatique", "Hyperkaliémie", "Acidité gastrique")))
C(Carte("v70-322-16", "322-13", "medicaments", "Interactions", "unique", 7,
    "Lévothyroxine et calcium pris ensemble : quel mécanisme ?",
    ["Chélation digestive"],
    ["Absorption diminuée", "Espacer de 2 à 4 heures"],
    "Traitement",
    "Fer, inhibiteurs de pompe aussi.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Chélation digestive", "Induction enzymatique", "Compétition rénale", "Effet additif")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-322-17", "322-05", "medicaments", "Prescription et rein", "unique", 7,
    "DFG à 25 : quelle héparine utiliser à dose curative ?",
    ["HNF"],
    ["Accumulation des autres", "TCA ou anti-Xa"],
    "Traitement",
    "Contre-indication < 15 à 30 selon la molécule.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+HNF", "HBPM pleine dose", "Tinzaparine à vie", "Dabigatran")))
C(Carte("v70-322-18", "322-05", "medicaments", "Prescription et rein", "unique", 7,
    "Insuffisance rénale : quel antalgique opioïde s’accumule ?",
    ["Morphine"],
    ["Métabolite 6-glucuronide", "Myosis, bradypnée"],
    "Traitement",
    "Préférer oxycodone prudente, fentanyl.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Morphine", "Fentanyl", "Buprénorphine", "Paracétamol")))
C(Carte("v70-322-19", "322-08", "medicaments", "Prescription", "unique", 7,
    "Arrêt brutal d’une corticothérapie longue : quel risque ?",
    ["Insuffisance surrénale"],
    ["Freination de l’axe", "Décroissance"],
    "Traitement",
    "Hydrocortisone en relais.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Insuffisance surrénale", "Hypercorticisme", "Diabète", "Acidose")))
C(Carte("v70-322-20", "322-08", "medicaments", "Prescription", "unique", 7,
    "Clonidine arrêtée d’un coup : quel risque ?",
    ["Rebond hypertensif"],
    ["Antihypertenseur central", "Décroissance"],
    "Traitement",
    "Bêtabloquant : angor.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Rebond hypertensif", "Bradycardie", "Hypoglycémie", "Hypotension orthostatique")))
C(Carte("v71-322-01", "322-13", "mecanismes", "Fruit et statine", "unique", 6,
    "Simvastatine et crampes après des litres de jus de pamplemousse : quelle enzyme est bloquée ?",
    ["CYP3A4"],
    ["Paroi intestinale", "Rhabdomyolyse"],
    "Enzyme",
    "La dose absorbée augmente. Ciclosporine et félodipine sont aussi concernées.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+CYP3A4", "CYP2D6", "Xanthine oxydase", "HMG-CoA réductase")))
C(Carte("v71-322-02", "322-13", "mecanismes", "Pompe à médicaments", "unique", 8,
    "Nausées et bradycardie, amiodarone ajoutée à la digoxine : quelle protéine est inhibée ?",
    ["P-glycoprotéine"],
    ["Élimination rénale et biliaire", "Diviser la dose par deux"],
    "Protéine",
    "La digoxinémie peut doubler. On réduit la dose dès l’association.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+P-glycoprotéine", "Albumine", "Hémoglobine", "Pompe à protons")))
C(Carte("v71-322-03", "322-13", "mecanismes", "Métaux et comprimés", "unique", 6,
    "Ciprofloxacine avalée avec du fer : pourquoi l’antibiotique échoue-t-il ?",
    ["Chélation digestive"],
    ["Complexe non absorbé", "Deux heures d’écart"],
    "Mécanisme",
    "Calcium, magnésium et aluminium font de même avec les cyclines et la lévothyroxine.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Chélation digestive", "Induction enzymatique", "Allergie", "Élimination accélérée")))
C(Carte("v71-322-04", "322-14", "medicaments", "Un accélérateur du foie", "unique", 1,
    "Traitement antituberculeux inducteur enzymatique : que deviennent les anticoagulants oraux dans le sang ?",
    ["Baisse des concentrations"],
    ["Perte d’efficacité", "INR à rapprocher"],
    "Effet",
    "L’effet persiste environ deux semaines après l’arrêt.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Baisse des concentrations", "Accumulation toxique", "Absorption doublée", "Fixation accrue aux protéines")))
C(Carte("v71-322-05", "322-14", "medicaments", "Deux ordonnances incompatibles", "unique", 1,
    "Antiépileptique inducteur et estroprogestatif : que craindre ?",
    ["Échec contraceptif"],
    ["DIU à proposer", "Topiramate à forte dose aussi"],
    "Risque",
    "Un DIU n’est pas concerné par cette interaction.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Échec contraceptif", "Thrombose artérielle", "Surdosage en estrogènes", "Hépatite fulminante")))
C(Carte("v71-322-06", "322-14", "medicaments", "Le macrolide discret", "unique", 3,
    "Patient sous simvastatine ou colchicine : quel macrolide interagit le moins ?",
    ["Spiramycine"],
    ["Toxoplasmose de la grossesse", "Cytochromes épargnés"],
    "Molécule",
    "Elle n’interagit presque pas avec les cytochromes.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Spiramycine", "Clarithromycine", "Érythromycine", "Télithromycine")))
C(Carte("v71-322-07", "322-10", "medicaments", "Vite et sans ventiler", "unique", 1,
    "Appendicite à opérer après un repas : comment endormir sans risque d’inhalation ?",
    ["Séquence rapide"],
    ["Préoxygénation, curare d’action courte", "Pas de ventilation au masque"],
    "Technique",
    "On ne ventile pas au masque avant l’intubation.",
    ("SFAR · Recommandations sur la consultation pré-anesthésique, le jeûne préopératoire et la gestion périopératoire des traitements", "https://sfar.org"), saisie=unique("+Séquence rapide", "Induction au masque", "Sédation légère", "Rachianesthésie haute")))
C(Carte("v71-322-08", "322-10", "complications", "Ce que l’on redoute", "unique", 1,
    "Repas récent et perte des réflexes laryngés : quel accident à l’induction ?",
    ["Inhalation bronchique"],
    ["Syndrome de Mendelson", "Acidité du liquide gastrique"],
    "Accident",
    "Le liquide acide brûle les bronches et les alvéoles.",
    ("SFAR · Recommandations sur la consultation pré-anesthésique, le jeûne préopératoire et la gestion périopératoire des traitements", "https://sfar.org"), saisie=unique("+Inhalation bronchique", "Laryngite allergique", "Embolie gazeuse", "Hyperthermie maligne")))
C(Carte("v71-322-09", "322-03", "medicaments", "Le rein accélère tout", "unique", 2,
    "Épileptique enceinte de 8 mois, dose de lamotrigine inchangée : que font les taux sanguins ?",
    ["Elles diminuent"],
    ["Glucuronoconjugaison accélérée", "Crises plus fréquentes"],
    "Évolution des concentrations",
    "Il faut souvent augmenter la dose, puis la réduire après l’accouchement.",
    ("CRAT · Centre de référence sur les agents tératogènes", "https://www.lecrat.fr"), saisie=unique("+Elles diminuent", "Elles doublent", "Elles restent stables", "Elles deviennent toxiques")))
C(Carte("v71-322-10", "322-03", "seuils", "Le canal du fœtus se ferme", "unique", 1,
    "Ibuprofène chez une femme enceinte : à partir de quand l’interdiction est-elle absolue ?",
    ["6e mois"],
    ["Canal artériel, rein du fœtus", "Même en une prise ou en gel"],
    "Terme",
    "Une prise unique ou un gel suffit à nuire.",
    ("CRAT · Centre de référence sur les agents tératogènes", "https://www.lecrat.fr"), saisie=unique("+6e mois", "2e mois", "4e mois", "9e mois")))
C(Carte("v71-322-11", "322-03", "medicaments", "Une mère trop rapide", "unique", 2,
    "Nourrisson somnolent d’une mère métaboliseuse ultrarapide : quel antalgique a-t-elle pris ?",
    ["Codéine"],
    ["CYP2D6", "Morphine dans le lait"],
    "Molécule",
    "Le CYP2D6 la transforme en morphine.",
    ("CRAT · Centre de référence sur les agents tératogènes", "https://www.lecrat.fr"), saisie=unique("+Codéine", "Paracétamol", "Ibuprofène", "Néfopam")))
C(Carte("v71-322-12", "322-06", "mecanismes", "La phase II résiste", "unique", 3,
    "Oxazépam ou lorazépam chez un cirrhotique : par quelle voie restent-ils éliminés ?",
    ["Glucuronoconjugaison"],
    ["Phase II du métabolisme", "Benzodiazépines sans métabolite actif"],
    "Étape",
    "Les réactions d’oxydation, elles, sont vite altérées.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Glucuronoconjugaison", "Oxydation par le CYP3A4", "Acétylation", "Déméthylation")))
C(Carte("v71-322-13", "322-10", "seuils", "Pas un liquide clair", "unique", 2,
    "Biberon de lait infantile avant une anesthésie programmée : combien d’heures avant ?",
    ["6 heures"],
    ["Comme un repas léger", "Lait maternel : 4 heures"],
    "Délai",
    "Le lait maternel demande quatre heures.",
    ("SFAR · Recommandations sur la consultation pré-anesthésique, le jeûne préopératoire et la gestion périopératoire des traitements", "https://sfar.org"), saisie=unique("+6 heures", "1 heure", "12 heures", "24 heures")))
C(Carte("v71-322-14", "322-06", "mecanismes", "Un foie que l’on contourne", "unique", 2,
    "Shunts porto-systémiques et bêtabloquant oral : pourquoi la biodisponibilité grimpe-t-elle ?",
    ["Premier passage réduit"],
    ["Extraction hépatique forte", "Posologie initiale faible"],
    "Mécanisme",
    "On débute à faible dose.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Premier passage réduit", "Absorption gastrique doublée", "Élimination rénale bloquée", "Liaison aux protéines accrue")))
C(Carte("v71-322-15", "322-09", "sante-publique", "Pas la veille au soir", "unique", 1,
    "Opération prévue lundi : quel intervalle minimal après la consultation d’anesthésie ?",
    ["48 heures"],
    ["Obligation réglementaire", "Visite la veille ou le jour même en plus"],
    "Intervalle",
    "Le décret de 1994 l’impose hors urgence.",
    ("SFAR · Recommandations sur la consultation pré-anesthésique, le jeûne préopératoire et la gestion périopératoire des traitements", "https://sfar.org"), saisie=unique("+48 heures", "1 heure", "6 heures", "12 heures")))
C(Carte("v71-322-16", "322-09", "scores", "Une classe de 1 à 6", "unique", 1,
    "« ASA 3 » sur une feuille d’anesthésie : que décrit ce chiffre ?",
    ["État de santé préopératoire"],
    ["Maladie systémique sévère", "Risque de mortalité"],
    "Sens",
    "La classe 3 correspond à une maladie sévère non menaçante.",
    ("SFAR · Recommandations sur la consultation pré-anesthésique, le jeûne préopératoire et la gestion périopératoire des traitements", "https://sfar.org"), saisie=unique("+État de santé préopératoire", "Difficulté de la chirurgie", "Durée prévue de l’opération", "Profondeur du sommeil")))
C(Carte("v71-322-17", "322-09", "signes", "Tirer la langue", "unique", 2,
    "Bouche peu ouverte, cou court, luette invisible : que craindre à l’induction ?",
    ["Intubation délicate"],
    ["Distance thyromentonnière courte", "Vidéolaryngoscope prévu"],
    "Crainte",
    "Le matériel de secours est préparé.",
    ("SFAR · Recommandations sur la consultation pré-anesthésique, le jeûne préopératoire et la gestion périopératoire des traitements", "https://sfar.org"), saisie=unique("+Intubation délicate", "Réveil retardé", "Allergie au latex", "Hypotension prolongée")))
C(Carte("v71-322-18", "322-05", "medicaments", "Une dose banale, un sommeil profond", "unique", 2,
    "Dérivé 6-glucuronide éliminé par le rein : quel antalgique devient dangereux en cas de clairance basse ?",
    ["Morphine"],
    ["Myosis, bradypnée", "Oxycodone à réduire aussi"],
    "Antalgique",
    "On préfère fentanyl ou hydromorphone prudente.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Morphine", "Paracétamol", "Néfopam", "Fentanyl")))
C(Carte("v71-322-19", "322-05", "seuils", "Le rein commande le comprimé", "unique", 2,
    "Biguanide et insuffisance rénale : au-dessous de quelle filtration l’arrêter ?",
    ["30 mL/min"],
    ["Acidose lactique", "Dose réduite avant l’arrêt"],
    "Filtration",
    "Entre 30 et 45, la dose est réduite.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+30 mL/min", "90 mL/min", "60 mL/min", "5 mL/min")))
C(Carte("v71-322-20", "322-08", "complications", "Le comprimé qui ne reste pas", "unique", 2,
    "Prednisone au long cours, comprimés vomis depuis deux jours : quelle complication redouter ?",
    ["Insuffisance surrénale aiguë"],
    ["Hypotension et glycémie basse", "Hydrocortisone en urgence"],
    "Complication",
    "L’hydrocortisone injectable remplace alors les prises manquées.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Insuffisance surrénale aiguë", "Ulcère gastrique perforé", "Syndrome de Cushing", "Hypercalcémie aiguë")))
C(Carte("v71-322-21", "322-08", "mecanismes", "Deux jours sans la boîte", "unique", 2,
    "Antihypertenseur central, prises oubliées, céphalée et palpitations : quel phénomène ?",
    ["Rebond hypertensif"],
    ["Décharge de catécholamines", "Diminution par paliers"],
    "Phénomène",
    "Un antihypertenseur central se diminue toujours par paliers.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 322 Décision thérapeutique personnalisée", "https://pharmacomedicale.org"), saisie=unique("+Rebond hypertensif", "Hypotension orthostatique", "Syndrome sérotoninergique", "Effet nocebo")))
C(Carte("v71-322-22", "322-11", "medicaments", "Pas besoin d’héparine", "unique", 2,
    "Apixaban et polypectomie prévue : quand faire la dernière prise ?",
    ["24 à 72 heures"],
    ["Selon le risque hémorragique", "Sans relais par héparine"],
    "Délai",
    "Une anesthésie rachidienne demande le délai le plus long.",
    ("SFAR · Recommandations sur la consultation pré-anesthésique, le jeûne préopératoire et la gestion périopératoire des traitements", "https://sfar.org"), saisie=unique("+24 à 72 heures", "1 à 2 heures", "5 à 7 jours", "10 à 15 jours")))
C(Carte("v71-322-23", "322-11", "medicaments", "L’exception à la règle", "unique", 2,
    "Coronarien sous aspirine : quel type d’opération impose l’arrêt ?",
    ["Chirurgie à haut risque hémorragique"],
    ["Bloc intracrânien par exemple", "Décision partagée"],
    "Opération",
    "L’arrêt dure alors trois à cinq jours.",
    ("SFAR · Recommandations sur la consultation pré-anesthésique, le jeûne préopératoire et la gestion périopératoire des traitements", "https://sfar.org"), saisie=unique("+Chirurgie à haut risque hémorragique", "Chirurgie de la cataracte", "Chirurgie dentaire simple", "Chirurgie cutanée superficielle")))
C(Carte("v71-322-24", "322-11", "medicaments", "Le rein décide du délai", "unique", 2,
    "Dabigatran avant chirurgie : quelle donnée allonge le délai d’arrêt ?",
    ["Clairance de la créatinine"],
    ["Formule de Cockcroft", "Élimination urinaire"],
    "Donnée",
    "Le dabigatran est éliminé à 80 % par le rein.",
    ("SFAR · Recommandations sur la consultation pré-anesthésique, le jeûne préopératoire et la gestion périopératoire des traitements", "https://sfar.org"), saisie=unique("+Clairance de la créatinine", "Taux de prothrombine", "Numération plaquettaire", "Bilirubinémie")))
