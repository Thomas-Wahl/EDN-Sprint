"""Item 169 · Infections à VIH."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

PILLY = ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com")
CNS = ("CNS et ANRS-MIE · Prise en charge médicale des personnes vivant avec le VIH, recommandations du groupe d’experts", "https://cns.sante.fr")
SPF = ("Santé publique France · Bulletin de santé publique VIH et IST", "https://www.santepubliquefrance.fr")
HASV = ("HAS · Calendrier des vaccinations et recommandations vaccinales, personnes immunodéprimées", "https://www.has-sante.fr")

LOT = Lot(items=[169], theme={169: "infectio"}, icone={169: "immune"}, etiquette={169: "VIH"})
C = LOT.cartes.append

C(Carte("vihi-epid", "169-01", "sante-publique", "Épidémiologie du VIH en France", "truefalse", 2,
    "Épidémiologie du VIH en France : vrai ou faux ?",
    ["Environ 5 000 découvertes par an, diagnostic tardif fréquent, HSH et personnes nées à l’étranger"],
    ["Diagnostic tardif", "Épidémie cachée"],
    "Épidémiologie",
    "En France, environ 5 000 découvertes de séropositivité par an, chez des hommes ayant des relations sexuelles avec des hommes et des hétérosexuels nés à l’étranger (Afrique subsaharienne) surtout ; environ un quart à un tiers des diagnostics sont tardifs (CD4 inférieurs à 200 ou stade sida). Environ 200 000 personnes vivent avec le VIH, dont plusieurs milliers l’ignorent. Dans le monde, environ 40 millions.",
    SPF, saisie=vrai_faux("V Environ 5 000 diagnostics sont faits chaque année | Environ 50 000 diagnostics sont faits chaque année", "V Un diagnostic sur quatre environ est tardif | La plupart des diagnostics sont faits précocement", "F L’usage de drogues injectables est le premier mode de transmission | Les rapports sexuels sont le premier mode de transmission", "V Des milliers de personnes ignorent leur infection | Les personnes infectées connaissent leur statut")))
C(Carte("vihi-transmission", "169-02", "sante-publique", "Modes de transmission", "multi", 1,
    "Modes de transmission du VIH ?",
    ["Sexuel, sanguin, mère-enfant"],
    ["Liquides biologiques", "Pas de transmission par la salive"],
    "Transmission",
    "Le VIH se transmet par voie sexuelle (la plus fréquente ; risque maximal lors d’un rapport anal réceptif), sanguine (partage de matériel d’injection, accident d’exposition au sang ; transfusion devenue exceptionnelle en France) et de la mère à l’enfant (fin de grossesse, accouchement, allaitement). Pas de transmission par la salive, la sueur, les larmes, les piqûres d’insecte ni les contacts de la vie courante.",
    PILLY, saisie=multiple("+Rapport sexuel non protégé", "+Partage de seringues", "+Transmission de la mère à l’enfant", "Baiser", "Piqûre de moustique", "Partage de couverts")))
C(Carte("vihi-prevention", "169-02", "sante-publique", "Outils de prévention", "match", 1,
    "Associe chaque outil de prévention du VIH à son principe.",
    ["PrEP : avant exposition ; TPE : dans les 48 h ; TasP : charge virale indétectable"],
    ["Prévention combinée", "I = I"],
    "Prévention",
    "Prévention combinée : préservatif ; prophylaxie préexposition (PrEP, ténofovir disoproxil et emtricitabine) chez les personnes à risque élevé ; traitement post-exposition (TPE) débuté au plus tôt, idéalement dans les 4 heures et au plus tard 48 heures, pour 28 jours ; traitement comme prévention (une personne sous traitement avec charge virale indétectable ne transmet pas le VIH par voie sexuelle : indétectable = intransmissible) ; dépistage ; réduction des risques chez les usagers de drogues.",
    CNS, saisie=appariement(("PrEP", "Antirétroviral pris avant l’exposition"), ("Traitement post-exposition", "Débuté dans les 48 heures pour 28 jours"), ("Traitement comme prévention", "Charge virale indétectable, pas de transmission"), ("Réduction des risques", "Matériel d’injection stérile"))))
C(Carte("vihi-tpe", "169-02", "prises-en-charge", "Traitement post-exposition", "single", 2,
    "Délai maximal pour débuter un traitement post-exposition au VIH ?",
    ["48 heures"],
    ["Idéalement 4 heures", "Urgences"],
    "Délai",
    "Le traitement post-exposition se débute le plus tôt possible, idéalement dans les 4 heures et au plus tard dans les 48 heures après l’exposition, aux urgences ou en CeGIDD, après évaluation du risque et si possible du statut de la personne source ; durée de 28 jours, avec suivi sérologique.",
    CNS, saisie=unique("+48 heures", "7 jours", "1 mois", "12 heures après l’exposition au plus tard")))
C(Carte("vihi-maladies", "169-03", "maladies", "Maladies associées hors infections opportunistes", "multi", 2,
    "Maladies associées au VIH hors infections opportunistes ?",
    ["Cancers viro-induits, maladies cardiovasculaires, troubles neurocognitifs, néphropathie"],
    ["Inflammation chronique", "Vieillissement"],
    "Comorbidités",
    "Même contrôlée, l’infection par le VIH s’accompagne d’une inflammation chronique : maladies cardiovasculaires, cancers (lymphomes, Kaposi, cancers du col et de l’anus liés au HPV, cancer du poumon, hépatocarcinome sur co-infection), troubles neurocognitifs, néphropathie, ostéoporose, thrombopénie immunologique. Co-infections fréquentes par les hépatites B et C.",
    PILLY, saisie=multiple("+Lymphome non hodgkinien", "+Cancer du canal anal", "Maladies auto-immunes systémiques", "+Troubles neurocognitifs", "Diabète de type 1", "Mucoviscidose")))
C(Carte("vihi-cycle", "169-04", "mecanismes", "Cycle du VIH et antirétroviraux", "match", 2,
    "Associe chaque étape du cycle du VIH à la classe qui la bloque.",
    ["Transcription inverse : INTI, INNTI ; intégration : anti-intégrase ; maturation : antiprotéase"],
    ["CD4 et CCR5", "Rétrovirus"],
    "Cible",
    "Cycle du VIH : attachement de la gp120 au CD4 et à un corécepteur (CCR5 ou CXCR4), fusion (gp41), rétrotranscription de l’ARN en ADN (transcriptase inverse), intégration dans le génome (intégrase), transcription et traduction, maturation par la protéase, bourgeonnement. Antirétroviraux : inhibiteurs nucléosidiques et non nucléosidiques de la transcriptase inverse, inhibiteurs d’intégrase, inhibiteurs de protéase, anti-CCR5, inhibiteurs de fusion.",
    PILLY, saisie=appariement(("Rétrotranscription", "Inhibiteurs de la transcriptase inverse"), ("Intégration dans le génome", "Inhibiteurs d’intégrase"), ("Maturation des protéines", "Inhibiteurs de protéase"), ("Liaison au corécepteur", "Anti-CCR5"))))
C(Carte("vihi-primo", "169-05", "signes", "Primo-infection VIH", "multi", 1,
    "Signes évocateurs d’une primo-infection par le VIH ?",
    ["Fièvre, pharyngite, adénopathies, éruption, ulcérations, 2 à 6 semaines après"],
    ["Syndrome mononucléosique", "Contamination récente"],
    "Primo-infection",
    "Primo-infection symptomatique dans plus de la moitié des cas, 2 à 6 semaines après la contamination : fièvre, syndrome pseudo-grippal, pharyngite, adénopathies, éruption maculopapuleuse du tronc, ulcérations buccales ou génitales, diarrhée, parfois méningite lymphocytaire. Biologie : thrombopénie, lymphopénie puis syndrome mononucléosique, cytolyse. Tout tableau mononucléosique impose un test VIH.",
    PILLY, saisie=multiple("+Fièvre", "+Pharyngite", "+Éruption maculopapuleuse", "+Ulcérations buccales", "+Adénopathies", "Ictère cholestatique", "Hémiplégie")))
C(Carte("vihi-stades", "169-05", "signes", "Stades de l’infection VIH", "match", 2,
    "Associe chaque manifestation au stade de l’infection VIH.",
    ["Éruption fébrile : primo-infection ; zona, muguet : phase chronique ; pneumocystose : sida"],
    ["CD4", "Infections classantes"],
    "Stade",
    "Primo-infection : syndrome fébrile avec éruption et pharyngite. Phase chronique, longtemps asymptomatique, avec adénopathies persistantes puis manifestations mineures (zona, candidose buccale, leucoplasie chevelue de la langue, dermite séborrhéique, thrombopénie). Sida : infections opportunistes et cancers classants (pneumocystose, toxoplasmose cérébrale, Kaposi, lymphome), le plus souvent avec CD4 inférieurs à 200/mm³.",
    PILLY, saisie=appariement(("Éruption fébrile avec pharyngite", "Primo-infection"), ("Zona et candidose buccale", "Phase chronique symptomatique"), ("Pneumocystose", "Stade sida"))))
C(Carte("vihi-neuro", "169-06", "maladies", "Atteintes neurologiques du sida", "match", 3,
    "Associe chaque atteinte neurologique du sida à son agent ou mécanisme.",
    ["Toxoplasmose : Toxoplasma ; LEMP : virus JC ; lymphome cérébral : EBV ; méningite : cryptocoque"],
    ["CD4 bas", "Imagerie"],
    "Agent",
    "Toxoplasmose cérébrale (Toxoplasma gondii) : abcès multiples. Leucoencéphalopathie multifocale progressive (virus JC) : lésions de la substance blanche sans effet de masse ni prise de contraste. Lymphome cérébral primitif (lié à l’EBV). Méningite à cryptocoque : céphalées fébriles, hypertension intracrânienne, antigène cryptococcique. Encéphalite à CMV. Troubles neurocognitifs liés au VIH lui-même.",
    PILLY, saisie=appariement(("Toxoplasmose cérébrale", "Toxoplasma gondii"), ("Leucoencéphalopathie multifocale progressive", "Virus JC"), ("Lymphome cérébral primitif", "Virus d’Epstein-Barr"), ("Méningite à CD4 effondrés", "Cryptococcus neoformans"))))
C(Carte("vihi-io-cd4", "169-07", "seuils", "Infections opportunistes et CD4", "match", 1,
    "Associe chaque infection opportuniste au seuil de CD4 habituel.",
    ["Tuberculose : tout seuil ; pneumocystose : < 200 ; toxoplasmose, cryptococcose : < 100 ; CMV : < 50"],
    ["Prophylaxie", "Immunodépression"],
    "CD4",
    "Tuberculose et pneumocoque : quel que soit le taux de CD4. Pneumocystose : CD4 inférieurs à 200/mm³. Toxoplasmose cérébrale et cryptococcose : CD4 inférieurs à 100. Infection à CMV (rétinite) et mycobactéries atypiques : CD4 inférieurs à 50. La candidose œsophagienne et le Kaposi surviennent surtout sous 200.",
    PILLY, saisie=appariement(("Tuberculose", "Quel que soit le taux de CD4"), ("Pneumocystose", "Moins de 200 CD4"), ("Toxoplasmose cérébrale", "Moins de 100 CD4"), ("Rétinite à CMV", "Moins de 50 CD4"))))
C(Carte("vihi-pneumocystose", "169-07", "maladies", "Pneumocystose", "multi", 2,
    "Caractéristiques de la pneumocystose du sida ?",
    ["Dyspnée progressive, toux sèche, fièvre, hypoxémie, LBA"],
    ["Pneumocystis jirovecii", "Cotrimoxazole"],
    "Pneumocystose",
    "Pneumocystose (Pneumocystis jirovecii) : toux sèche, dyspnée d’aggravation progressive sur plusieurs semaines, fièvre, hypoxémie contrastant avec une auscultation pauvre, LDH élevées. Diagnostic sur le lavage bronchoalvéolaire (PCR, immunofluorescence). Traitement : cotrimoxazole à forte dose 21 jours, corticoïdes si PaO2 inférieure à 70 mmHg.",
    PILLY, saisie=multiple("+Toux sèche", "+Dyspnée progressive", "+Hypoxémie", "Hémocultures", "Expectoration purulente abondante", "Début brutal en quelques heures")))
C(Carte("vihi-toxo", "169-07", "maladies", "Toxoplasmose cérébrale", "single", 2,
    "Fièvre, céphalées, hémiparésie, CD4 à 40 : diagnostic le plus probable ?",
    ["Toxoplasmose cérébrale"],
    ["Abcès", "Traitement d’épreuve"],
    "Parasitose opportuniste",
    "La toxoplasmose cérébrale, réactivation chez un patient séropositif pour le toxoplasme avec CD4 inférieurs à 100-200, se présente par des signes focaux, des céphalées, une fièvre, des crises. Imagerie : abcès multiples. Traitement d’épreuve par pyriméthamine et sulfadiazine (avec acide folinique) ; l’amélioration en 10 à 15 jours confirme le diagnostic, sinon biopsie (lymphome).",
    PILLY, saisie=unique("+Toxoplasmose cérébrale", "Leucoencéphalopathie multifocale progressive", "Méningite à cryptocoque", "AVC ischémique")))
C(Carte("vihi-prophylaxie", "169-08", "medicaments", "Prophylaxie des infections opportunistes", "single", 2,
    "Prophylaxie primaire si CD4 inférieurs à 200 ?",
    ["Cotrimoxazole"],
    ["Pneumocystose et toxoplasmose", "Arrêt quand CD4 remontent"],
    "Prophylaxie",
    "Le cotrimoxazole prévient la pneumocystose (CD4 inférieurs à 200/mm³ ou 15 %) et la toxoplasmose cérébrale (sérologie toxoplasmique positive et CD4 inférieurs à 100-200). Il est arrêté quand les CD4 dépassent durablement 200 sous traitement efficace avec charge virale indétectable. Alternatives en cas d’allergie : atovaquone, aérosols de pentamidine.",
    CNS, saisie=unique("+Cotrimoxazole", "Fluconazole", "Valganciclovir", "Azithromycine")))
C(Carte("vihi-io-ttt", "169-08", "medicaments", "Traitement des infections opportunistes", "match", 3,
    "Associe chaque infection opportuniste à son traitement.",
    ["Pneumocystose : cotrimoxazole ; toxoplasmose : pyriméthamine-sulfadiazine ; cryptococcose : amphotéricine B-flucytosine"],
    ["Puis prophylaxie secondaire", "Antirétroviraux ensuite"],
    "Traitement",
    "Pneumocystose : cotrimoxazole forte dose 21 jours, plus corticoïdes si hypoxémie. Toxoplasmose cérébrale : pyriméthamine et sulfadiazine, avec acide folinique, 6 semaines. Cryptococcose neuroméningée : amphotéricine B liposomale et flucytosine, ponctions lombaires évacuatrices. Rétinite à CMV : ganciclovir ou valganciclovir. Puis prophylaxie secondaire et antirétroviraux (délai adapté pour la cryptococcose et la tuberculose méningée).",
    PILLY, saisie=appariement(("Pneumocystose", "Cotrimoxazole à forte dose"), ("Toxoplasmose cérébrale", "Pyriméthamine et sulfadiazine"), ("Cryptococcose neuroméningée", "Amphotéricine B et flucytosine"), ("Rétinite à CMV", "Ganciclovir"))))
C(Carte("vihi-kaposi", "169-09", "maladies", "Sarcome de Kaposi", "multi", 2,
    "Caractéristiques du sarcome de Kaposi associé au VIH ?",
    ["Nodules et plaques violacés cutanéomuqueux, HHV-8"],
    ["Photographie", "Examen de la bouche"],
    "Kaposi",
    "Sarcome de Kaposi : prolifération vasculaire liée à l’herpèsvirus humain 8 (HHV-8), en macules, plaques ou nodules violacés, infiltrés, indolores, des membres inférieurs, du visage et des muqueuses (palais, à rechercher systématiquement), avec parfois lymphœdème ; atteintes viscérales (digestive, pulmonaire). Régresse souvent sous antirétroviraux ; chimiothérapie si forme étendue.",
    PILLY, saisie=multiple("+Nodules violacés", "Atteinte du cuir chevelu", "+Virus HHV-8", "+Régression sous antirétroviraux", "Lésions prurigineuses squameuses", "Virus d’Epstein-Barr")))
C(Carte("vihi-toxo-img", "169-10", "imagerie", "Imagerie de la toxoplasmose cérébrale", "single", 2,
    "Aspect typique de la toxoplasmose cérébrale en imagerie ?",
    ["Abcès multiples à prise de contraste annulaire avec œdème"],
    ["Noyaux gris", "Jonction cortico-sous-corticale"],
    "Image",
    "Toxoplasmose cérébrale : lésions multiples, arrondies, avec prise de contraste annulaire en cocarde et œdème périlésionnel, aux noyaux gris centraux et à la jonction cortico-sous-corticale. Une lésion unique, périventriculaire, évoque plutôt un lymphome. La LEMP donne des hypersignaux de la substance blanche sans prise de contraste ni effet de masse.",
    PILLY, saisie=unique("+Abcès multiples à prise de contraste annulaire avec œdème", "Hypersignaux de la substance blanche sans prise de contraste", "Atrophie cortico-sous-corticale isolée", "Hémorragie méningée")))
C(Carte("vihi-pcp-img", "169-11", "imagerie", "Imagerie de la pneumocystose", "single", 2,
    "Aspect scanographique typique d’une pneumocystose ?",
    ["Verre dépoli bilatéral diffus"],
    ["Radiographie parfois normale", "Interstitiel"],
    "Image",
    "Pneumocystose : radiographie parfois normale au début, puis opacités interstitielles bilatérales et symétriques, péri-hilaires. Au scanner : plages de verre dépoli bilatérales, diffuses ou en carte de géographie, épargnant souvent la périphérie, parfois kystes. Pas d’épanchement pleural ni d’adénopathie significative.",
    PILLY, saisie=unique("+Verre dépoli bilatéral diffus", "Condensation lobaire unique", "Excavation apicale", "Épanchement pleural abondant")))
C(Carte("vihi-depistage", "169-12", "biologie", "Tests de dépistage", "match", 1,
    "Associe chaque test de dépistage du VIH à sa caractéristique.",
    ["ELISA combiné : Ag p24 et Ac, 6 semaines ; TROD et autotest : Ac, 3 mois ; Western blot : confirmation"],
    ["Fenêtre sérologique", "Second prélèvement"],
    "Test",
    "Test de référence : ELISA combiné de 4e génération (anticorps anti-VIH 1 et 2 et antigène p24), qui exclut l’infection 6 semaines après l’exposition. Tout test positif est confirmé par Western blot ou immunoblot sur le même prélèvement, puis un second prélèvement élimine une erreur d’identité. TROD et autotests (anticorps seuls) : résultat négatif fiable seulement 3 mois après l’exposition ; un résultat positif doit être confirmé.",
    PILLY, saisie=appariement(("ELISA combiné de 4e génération", "Fiable 6 semaines après l’exposition"), ("TROD ou autotest", "Fiable 3 mois après l’exposition"), ("Western blot", "Confirmation d’un dépistage positif"), ("Charge virale ARN", "Primo-infection avant les anticorps"))))
C(Carte("vihi-depistage-strat", "169-12", "sante-publique", "Stratégie de dépistage", "truefalse", 2,
    "Dépistage du VIH : vrai ou faux ?",
    ["Au moins une fois dans la vie, répété si risque, sans ordonnance au laboratoire"],
    ["Dépistage tardif", "Accès facilité"],
    "Dépistage",
    "Un dépistage est proposé au moins une fois dans la vie à toute personne de 15 à 70 ans, et répété selon l’exposition (tous les 3 mois chez les personnes très exposées), ainsi qu’en cas de grossesse, d’IST, de tuberculose, de zona du sujet jeune, de lymphome ou de signe évocateur. Depuis 2022, il est réalisable sans ordonnance, pris en charge, dans tout laboratoire (VIH Test).",
    HASV, saisie=vrai_faux("V Un dépistage est proposé au moins une fois dans la vie | Le dépistage est réservé aux personnes à risque", "V Il est possible sans ordonnance au laboratoire | Il exige une ordonnance", "F Un TROD négatif 15 jours après le risque est fiable | Un TROD négatif n’est fiable que 3 mois après le risque", "V Une IST doit faire proposer un test VIH | Une IST ne justifie pas de test VIH")))
C(Carte("vihi-cinetique", "169-13", "biologie", "Cinétique des marqueurs", "order", 2,
    "Classe les marqueurs du VIH par ordre d’apparition après la contamination.",
    ["ARN viral, antigène p24, anticorps ELISA, Western blot complet"],
    ["Fenêtre", "Primo-infection"],
    "Cinétique",
    "Après contamination : ARN viral plasmatique détectable vers le 10e jour, antigène p24 vers le 15e jour (transitoire, disparaissant avec les anticorps), anticorps détectés en ELISA vers la 3e-4e semaine, Western blot complet en quelques semaines. Au stade chronique : anticorps persistants, Western blot complet, charge virale variable, p24 en général négatif.",
    PILLY, saisie=ordre("ARN viral plasmatique", "Antigène p24", "Anticorps détectés en ELISA", "Western blot complet")))
C(Carte("vihi-arv", "169-14", "medicaments", "Principes du traitement antirétroviral", "truefalse", 1,
    "Traitement antirétroviral : vrai ou faux ?",
    ["Pour tous, dès le diagnostic, à vie, trithérapie, charge virale indétectable"],
    ["Observance", "Indétectable = intransmissible"],
    "Traitement",
    "Le traitement antirétroviral est indiqué chez toute personne vivant avec le VIH, quel que soit le taux de CD4, le plus tôt possible après le diagnostic (le jour même si possible), à vie. Schéma usuel : deux inhibiteurs nucléosidiques plus un inhibiteur d’intégrase (bithérapie possible dans certains cas). Objectif : charge virale inférieure à 50 copies/mL à 6 mois et restauration des CD4. Observance, interactions et tolérance sont essentielles.",
    CNS, saisie=vrai_faux("V Il est indiqué quel que soit le taux de CD4 | Il attend que les CD4 baissent", "V Il est pris à vie | Il est pris pour une durée limitée", "F Il est arrêté une fois la charge virale indétectable | Il est poursuivi même avec une charge virale indétectable", "V L’objectif est une charge virale indétectable à 6 mois | L’objectif est une charge virale indétectable dès la première semaine")))
C(Carte("vihi-arv-bilan", "169-14", "biologie", "Bilan avant traitement", "multi", 2,
    "Examens avant de débuter un traitement antirétroviral ?",
    ["Génotype de résistance, HLA-B*57:01, sérologies hépatites, CD4, charge virale"],
    ["Abacavir", "Ténofovir et hépatite B"],
    "Bilan",
    "Bilan initial : CD4, charge virale, génotypage de résistance, HLA-B*57:01 (contre-indication de l’abacavir si positif, risque d’hypersensibilité), sérologies des hépatites A, B et C (le ténofovir est aussi actif sur l’hépatite B), syphilis, toxoplasmose, CMV, bilan rénal, hépatique et lipidique, test de grossesse, dépistage de la tuberculose.",
    CNS, saisie=multiple("+Génotypage de résistance", "HLA-DR4", "+Sérologie de l’hépatite B", "+Charge virale et CD4", "HLA-B27", "Électromyogramme")))
C(Carte("vihi-vaccins", "169-15", "medicaments", "Vaccins chez la personne vivant avec le VIH", "sort", 1,
    "Vaccin contre-indiqué ou autorisé si VIH avec CD4 à 150 ?",
    ["Contre-indiqués : vivants (BCG, ROR, varicelle, fièvre jaune) ; autorisés : inactivés"],
    ["CD4 < 200", "Vaccins vivants atténués"],
    "Vaccin",
    "Les vaccins vivants atténués sont contre-indiqués si les CD4 sont inférieurs à 200/mm³ (ou 15 % ; 25 % chez l’enfant de moins de 1 an) : ROR, varicelle, fièvre jaune, zona vivant. Le BCG est contre-indiqué quel que soit le taux de CD4. Les vaccins inactivés sont recommandés : pneumocoque, grippe, hépatite B, hépatite A selon le risque, HPV, COVID-19, zona recombinant.",
    HASV, saisie=tri("Contre-indiqué", "Autorisé", a=["BCG", "Fièvre jaune", "ROR", "Varicelle"], b=["Pneumocoque", "Grippe inactivé", "Hépatite B", "HPV"])))
C(Carte("vihi-bcg", "169-15", "medicaments", "BCG et VIH", "single", 2,
    "Personne vivant avec le VIH, CD4 à 600 : BCG possible ?",
    ["Non, contre-indiqué quels que soient les CD4"],
    ["Bécégite disséminée", "Vaccin vivant"],
    "BCG",
    "Le BCG est contre-indiqué chez toute personne vivant avec le VIH, quel que soit son taux de CD4, en raison du risque de bécégite disséminée. Les autres vaccins vivants (ROR, varicelle, fièvre jaune) sont possibles si les CD4 sont supérieurs à 200/mm³.",
    HASV, saisie=unique("+Non, contre-indiqué chez le VIH+", "Oui, car CD4 supérieurs à 200", "Oui, après avis du médecin traitant", "Non, sauf charge virale indétectable")))
C(Carte("vihi-candidose", "169-16", "signes", "Candidose buccale", "multi", 1,
    "Candidose buccale (muguet) : caractéristiques ?",
    ["Dépôts blanchâtres détachables, langue et palais, immunodépression"],
    ["Photographie", "Azolé"],
    "Muguet",
    "Muguet : dépôts blanchâtres crémeux, se détachant au grattage, sur une muqueuse érythémateuse (langue, palais, face interne des joues), avec brûlures et gêne alimentaire. Chez l’adulte sans autre cause (corticoïdes inhalés, antibiotiques, diabète, prothèse), il doit faire rechercher une infection par le VIH. Dysphagie : candidose œsophagienne, classante sida. Traitement local ou fluconazole.",
    PILLY, saisie=multiple("+Dépôts blanchâtres détachables", "+Langue et palais", "Évoque une hyperthyroïdie", "+Traitement par fluconazole possible", "Plaques blanches adhérentes non détachables", "Lésions vésiculeuses en bouquet")))
C(Carte("vihi-leucoplasie", "169-16", "signes", "Muguet ou leucoplasie chevelue", "sort", 3,
    "Candidose buccale ou leucoplasie chevelue ?",
    ["Candidose : se détache ; leucoplasie chevelue : bords de langue, adhérente, EBV"],
    ["Grattage", "Bords latéraux"],
    "Lésion blanche",
    "La candidose buccale donne des dépôts blancs qui se détachent au grattage. La leucoplasie chevelue, liée à l’EBV, forme des stries blanches verticales, adhérentes, sur les bords latéraux de la langue, ne se détachant pas ; elle témoigne aussi d’une immunodépression.",
    PILLY, saisie=tri("Candidose buccale", "Leucoplasie chevelue", a=["Dépôts détachables au grattage", "Muqueuse érythémateuse", "Traitée par antifongique"], b=["Stries des bords latéraux de la langue", "Ne se détache pas", "Liée à l’EBV"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "vihi-arv": "edn-169-14-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("vihi-w-arv", "169-14", "medicaments", "Traitement antirétroviral", "single", 6,
    "Personne vivant avec le VIH : quand débuter le traitement antirétroviral ?",
    ["Dès le diagnostic"],
    ["Quel que soit le taux de CD4", "Précoce", "I = I"],
    "Moment",
    "TAR : recommandé pour tous dès le diagnostic, quel que soit le taux de CD4 ; trithérapie (souvent 2 INTI + 1 inhibiteur d’intégrase), à vie ; charge virale indétectable = intransmissible.",
    CNS, saisie=unique("+Dès le diagnostic", "CD4 < 200/mm³", "Au stade sida", "Après la première infection opportuniste")))
C(Carte("vihi-w-vacc", "169-15", "medicaments", "Vaccins et VIH", "single", 6,
    "VIH avec CD4 < 200/mm³ : vaccin contre-indiqué ?",
    ["Fièvre jaune"],
    ["Vaccin vivant", "Atténué", "Immunodépression"],
    "Vaccin vivant",
    "VIH : vaccins vivants (fièvre jaune, ROR, varicelle) contre-indiqués si CD4 < 200/mm³ ; BCG contre-indiqué quel que soit le taux ; vaccins inertes autorisés (pneumocoque, grippe, VHB, HPV).",
    HASV, saisie=unique("+Fièvre jaune", "Grippe inactivée", "Pneumocoque conjugué", "Hépatite B recombinante")))
C(Carte("vihi-w-sida", "169-05", "maladies", "Stades de l’infection VIH", "single", 6,
    "Stade sida : définition ?",
    ["Infection opportuniste ou tumeur classante"],
    ["Stade C", "CD4 bas", "Kaposi"],
    "Événement classant",
    "Sida (stade C) : survenue d’une pathologie opportuniste ou tumorale classante (pneumocystose, toxoplasmose cérébrale, Kaposi, lymphome, tuberculose…), généralement avec CD4 < 200/mm³.",
    PILLY, saisie=unique("+Infection opportuniste ou tumeur classante", "Charge virale détectable", "Séropositivité isolée", "Syndrome mononucléosique de primo-infection")))
C(Carte("vihi-w-test", "169-12", "biologie", "Tests de dépistage du VIH", "single", 6,
    "Dépistage du VIH : test de référence au laboratoire ?",
    ["ELISA combiné antigène p24 et anticorps"],
    ["Quatrième génération", "Fenêtre", "Confirmation"],
    "Test",
    "Dépistage : ELISA de 4e génération (Ac anti-VIH 1 et 2 + Ag p24), positif ≈ 6 semaines après l’exposition ; confirmation par Western blot ou immunoblot sur le même prélèvement et contrôle sur un second ; TROD et autotests.",
    CNS, saisie=unique("+ELISA combiné antigène p24 et anticorps", "Western blot sans ELISA", "Numération des CD4", "Charge virale plasmatique isolée par PCR")))
C(Carte("vihi-w-epid", "169-01", "sante-publique", "Épidémiologie du VIH", "single", 6,
    "VIH en France : mode de transmission majoritaire des nouveaux diagnostics ?",
    ["Rapports sexuels"],
    ["Hétérosexuels", "HSH", "Préservatif"],
    "Voie",
    "Nouvelles découvertes de séropositivité VIH en France (≈ 5 000/an) : transmission sexuelle très majoritaire (hétérosexuelle et HSH), usage de drogues injectables minoritaire ; ≈ 10 000 personnes ignorent leur infection.",
    SPF, saisie=unique("+Rapports sexuels", "Transfusion sanguine", "Transmission materno-fœtale", "Usage de drogues injectables")))
C(Carte("vihi-w-assoc", "169-03", "maladies", "Maladies associées au VIH", "single", 6,
    "VIH : complication non infectieuse au long cours ?",
    ["Maladies cardiovasculaires"],
    ["Inflammation chronique", "Vieillissement", "Athérome"],
    "Comorbidité",
    "Maladies associées au VIH hors IO : cardiovasculaires, cancers non classants (poumon, anus, foie), troubles neurocognitifs, néphropathies, ostéoporose, troubles métaboliques.",
    PILLY, saisie=unique("+Maladies cardiovasculaires", "Hémophilie", "Myopie", "Mucoviscidose de révélation tardive")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("vihi-y-io1", "169-07", "maladies", "Pneumocystose", "truefalse", 4,
    "Pneumocystose au cours du VIH : vrai ou faux ?",
    ["Vrai"],
    ["Semaines", "Auscultation", "PaO2"],
    "Pneumocystis",
    "Pneumocystose : dyspnée d’aggravation progressive sur plusieurs semaines, toux sèche, fièvre, hypoxémie contrastant avec une auscultation pauvre ; diagnostic au LBA ; cotrimoxazole à forte dose 21 jours, corticoïdes si PaO2 inférieure à 70 mmHg.",
    PILLY, saisie=vrai_faux("V La dyspnée s’aggrave sur plusieurs semaines | La dyspnée apparaît en quelques minutes",
                          "V L’auscultation est pauvre | L’auscultation retrouve des crépitants massifs",
                          "V Des corticoïdes s’ajoutent si PaO2 < 70 mmHg | Les corticoïdes sont contre-indiqués")))
C(Carte("vihi-y-io2", "169-07", "medicaments", "Toxoplasmose cérébrale", "truefalse", 5,
    "Toxoplasmose cérébrale au cours du VIH : vrai ou faux ?",
    ["Vrai"],
    ["Épreuve", "Délai", "Biopsie"],
    "Traitement d’épreuve",
    "Traitement d’épreuve par pyriméthamine-sulfadiazine (ou cotrimoxazole) : l’amélioration clinique et radiologique en 10 à 15 jours confirme le diagnostic ; sinon biopsie (lymphome cérébral).",
    PILLY, saisie=vrai_faux("V L’amélioration en 10 à 15 jours confirme le diagnostic | L’amélioration en 24 heures est attendue",
                          "V Le traitement d’épreuve associe pyriméthamine et sulfadiazine | Le traitement d’épreuve repose sur l’amphotéricine B",
                          "V L’échec fait discuter un lymphome cérébral | L’échec confirme la toxoplasmose cérébrale")))
C(Carte("vihi-y-io3", "169-07", "seuils", "Infections opportunistes et CD4", "sort", 5,
    "Range chaque infection opportuniste selon son seuil de CD4 typique.",
    ["< 200 : pneumocystose, candidose œsophagienne, Kaposi", "< 50 : CMV, mycobactéries atypiques"],
    ["Immunité", "Seuil", "Profond"],
    "CD4",
    "Pneumocystose, candidose œsophagienne et Kaposi surviennent surtout sous 200 CD4/mm3 ; toxoplasmose cérébrale sous 100 ; CMV et mycobactéries atypiques sous 50.",
    PILLY, saisie=tri("Sous 200 CD4", "Sous 50 CD4", a=("Pneumocystose", "Candidose œsophagienne"), b=("Rétinite à CMV", "Mycobactéries atypiques"))))
C(Carte("vihi-y-io4", "169-07", "germes", "Rétinite à CMV", "single", 5,
    "Patient VIH à 30 CD4/mm3, baisse visuelle progressive : infection opportuniste ?",
    ["Rétinite à CMV"],
    ["Œil", "Herpèsvirus", "Fond d’œil"],
    "CD4 < 50",
    "La rétinite à CMV survient sous 50 CD4/mm3 : baisse visuelle, myodésopsies ; fond d’œil en urgence.",
    PILLY, saisie=unique("+Rétinite à CMV", "Candidose œsophagienne", "Pneumocystose", "Zona ophtalmique")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("vihi-s-st1", "169-05", "signes", "Phase chronique", "single", 5,
    "VIH : lésion buccale de la phase symptomatique mineure ?",
    ["Leucoplasie chevelue de la langue"],
    ["EBV", "Bords latéraux", "Blanchâtre"],
    "Stades",
    "VIH : primo-infection (syndrome pseudo-grippal ou mononucléosique, éruption, pharyngite, adénopathies, ulcérations), phase chronique avec manifestations mineures (zona, muguet, leucoplasie chevelue de la langue), sida (infection opportuniste ou tumeur classante) ; tout tableau mononucléosique impose un test VIH.",
    PILLY, saisie=unique("+Leucoplasie chevelue de la langue", "Langue géographique", "Aphtose bipolaire", "Lichen plan buccal érosif chronique")))
C(Carte("vihi-s-st2", "169-05", "biologie", "Syndrome mononucléosique", "single", 5,
    "Syndrome mononucléosique avec MNI-test négatif : test à prescrire ?",
    ["Test VIH avec antigène p24"],
    ["Primo-infection", "Combiné", "Dépistage"],
    "Démarche",
    "Tout tableau mononucléosique impose un test VIH (test combiné anticorps + antigène p24, voire charge virale si primo-infection très précoce).",
    HASV, saisie=unique("+Test VIH avec antigène p24", "Sérologie de Lyme", "Myélogramme", "Recherche de cryoglobuline")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("vihi-q-vac1", "169-15", "seuils", "Seuil CD4 vaccins vivants", "single", 5,
    "Adulte VIH : seuil de CD4 sous lequel les vaccins vivants sont contre-indiqués ?",
    ["200/mm³"],
    ["Lymphocytes", "Immunodépression", "Vivants atténués"],
    "Seuil",
    "Vaccins vivants (ROR, varicelle, fièvre jaune) contre-indiqués si CD4 < 200/mm³ (ou < 25 % chez l’enfant de moins de 1 an, < 15 % ensuite) ; le BCG est contre-indiqué quel que soit le taux de CD4, en raison du risque de bécégite disséminée ; vaccins inactivés autorisés et recommandés (pneumocoque, grippe, hépatite B, HPV).",
    HASV, saisie=unique("+200/mm³", "50/mm³", "500/mm³", "1 000/mm³")))
C(Carte("vihi-q-vac2", "169-15", "medicaments", "Vaccins recommandés", "multi", 4,
    "Vaccins recommandés chez une personne vivant avec le VIH ?",
    ["Pneumocoque", "Grippe", "Hépatite B"],
    ["Inactivés", "Protection", "Recommandés"],
    "Vaccins",
    "Les vaccins inactivés sont autorisés quel que soit le taux de CD4 et recommandés : pneumocoque, grippe annuelle, hépatite B, HPV ; le BCG reste contre-indiqué.",
    HASV, saisie=multiple("+Pneumocoque", "+Grippe", "+Hépatite B", "BCG", "Fièvre jaune à CD4 bas")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("vihi-g-arv1", "169-14", "medicaments", "ARV : objectif", "single", 5,
    "Traitement antirétroviral : objectif virologique à 6 mois ?",
    ["Charge virale indétectable"],
    ["Transmission", "Observance"],
    "Objectif",
    "Traitement pour toutes les personnes vivant avec le VIH, dès le diagnostic et à vie : trithérapie, souvent 2 INTI + 1 inhibiteur d’intégrase. Objectif : charge virale indétectable à 6 mois, restauration des CD4 ; indétectable = intransmissible.",
    PILLY, saisie=unique("+Charge virale indétectable", "CD4 > 1 000/mm³", "Sérologie négative", "Disparition de l’antigène p24")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("vihi-e-cand1", "169-16", "signes", "Muguet : localisation", "single", 4,
    "Photographie : dépôts blanchâtres détachables de la face interne des joues. Diagnostic ?",
    ["Candidose buccale"],
    ["Grattage", "Immunodépression", "Langue"],
    "Diagnostic",
    "Candidose buccale (muguet) : dépôts blanchâtres détachables (langue, palais, face interne des joues), gêne alimentaire ; chez l’adulte sans autre cause, rechercher une immunodépression (VIH).",
    PILLY, saisie=unique("+Candidose buccale", "Leucoplasie chevelue", "Lichen plan", "Aphtose")))
C(Carte("vihi-e-cand2", "169-16", "biologie", "Muguet de l’adulte", "single", 4,
    "Muguet chez un adulte sans antibiotique ni corticoïde : examen à proposer ?",
    ["Sérologie VIH"],
    ["Immunodépression", "Dépistage", "Lymphocytes"],
    "Examen",
    "Une candidose buccale chez l’adulte sans autre cause (antibiotiques, corticoïdes inhalés, prothèse) doit faire rechercher une immunodépression, en particulier une infection par le VIH.",
    PILLY, saisie=unique("+Sérologie VIH", "Lipasémie", "Ferritine", "TSH")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("vihi-n-neu1", "169-06", "maladies", "Atteintes neurologiques au stade SIDA", "match", 5,
    "SIDA : associer imagerie ou clinique et diagnostic",
    ["Associer"],
    ["CD4", "IRM"],
    "Neuro-SIDA",
    "Toxoplasmose : abcès multiples avec prise de contraste en cocarde. LEMP : lésions de la substance blanche sans effet de masse ni prise de contraste. Cryptococcose : céphalées fébriles, HTIC. Lymphome primitif : lésion unique périventriculaire. Encéphalite à CMV ; troubles neurocognitifs liés au VIH.",
    PILLY, saisie=appariement(("Abcès multiples en cocarde", "Toxoplasmose"), ("Substance blanche sans contraste", "LEMP"), ("Céphalées et HTIC", "Cryptococcose"), ("Lésion périventriculaire unique", "Lymphome"))))
C(Carte("vihi-n-io1", "169-08", "prises-en-charge", "Arrêt d’une prophylaxie d’IO", "single", 5,
    "VIH : arrêt de la prophylaxie par cotrimoxazole quand ?",
    ["CD4 > 200 durablement"],
    ["Charge virale", "Indétectable"],
    "Critère",
    "Prophylaxie primaire de la pneumocystose et de la toxoplasmose (si sérologie positive) dès CD4 < 200 ; arrêt quand les CD4 dépassent durablement 200 avec charge virale indétectable. Cryptococcose : ponctions lombaires évacuatrices, puis prophylaxie secondaire ; délai d’introduction des ARV adapté.",
    PILLY, saisie=unique("+CD4 > 200 durablement", "Après 1 mois de traitement antirétroviral", "Dès que la charge virale baisse", "Après la première sérologie négative")))
C(Carte("vihi-n-io2", "169-08", "prises-en-charge", "Cryptococcose neuroméningée", "single", 5,
    "Cryptococcose méningée avec HTIC : geste associé ?",
    ["Ponctions lombaires évacuatrices"],
    ["Pression", "Encre de Chine"],
    "Geste",
    "Cryptococcose neuroméningée : amphotéricine B + flucytosine, ponctions lombaires évacuatrices si pression élevée, puis fluconazole en prophylaxie secondaire ; introduction des antirétroviraux différée.",
    PILLY, saisie=unique("+Ponctions lombaires évacuatrices", "Dérivation ventriculaire d’emblée", "Corticoïdes à forte dose", "Mannitol au long cours")))
C(Carte("vihi-n-tr1", "169-02", "sante-publique", "Risque de transmission du VIH", "single", 5,
    "Rapport sexuel : pratique au risque maximal de VIH ?",
    ["Anal réceptif"],
    ["Muqueuse", "Exposition"],
    "Risque",
    "Le risque de transmission est maximal lors d’un rapport anal réceptif ; transmission sanguine (partage de seringues, accident d’exposition au sang), materno-fœtale ; transfusion devenue exceptionnelle en France ; pas de transmission par piqûres d’insecte ni contacts de la vie courante.",
    SPF, saisie=unique("+Anal réceptif", "Vaginal insertif protégé", "Oral sans éjaculation", "Baiser profond")))
C(Carte("vihi-n-tr2", "169-02", "sante-publique", "Modes de transmission du VIH", "truefalse", 4,
    "Transmission du VIH : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sang", "Sexuel"],
    "Transmission",
    "Le VIH se transmet par voie sexuelle, sanguine et materno-fœtale (dont l’allaitement), jamais par piqûres d’insecte ni contacts de la vie courante.",
    SPF, saisie=vrai_faux("V Les piqûres d’insecte ne transmettent pas le VIH | Les piqûres d’insecte transmettent le VIH", "V L’allaitement peut transmettre le VIH | L’allaitement ne peut pas transmettre le VIH", "V La transfusion est devenue exceptionnelle comme mode de contamination | La transfusion reste le premier mode de contamination")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("vihi-r-tox1", "169-10", "imagerie", "Lésions cérébrales du VIH", "match", 5,
    "VIH, CD4 bas : associer aspect en imagerie et diagnostic",
    ["Associer"],
    ["Contraste", "Effet de masse"],
    "Imagerie",
    "Toxoplasmose cérébrale : lésions multiples en cocarde (prise de contraste annulaire) avec œdème, aux noyaux gris centraux et à la jonction cortico-sous-corticale ; une lésion unique, périventriculaire, évoque plutôt un lymphome ; LEMP : hypersignaux de la substance blanche sans prise de contraste ni effet de masse.",
    PILLY, saisie=appariement(("Abcès multiples en cocarde", "Toxoplasmose"), ("Lésion unique périventriculaire", "Lymphome"), ("Substance blanche sans contraste", "LEMP"))))
C(Carte("vihi-r-dep1", "169-12", "biologie", "Dépistage du VIH", "order", 4,
    "Dépistage du VIH : ordonner la démarche",
    ["Ordonner"],
    ["Combiné", "Identité"],
    "Tests",
    "Test ELISA combiné (anticorps anti-VIH 1 et 2 + antigène p24) ; si positif : Western blot ou immunoblot sur le même prélèvement ; puis contrôle sur un second prélèvement pour éliminer une erreur d’identité. Depuis 2022, dépistage sans ordonnance en laboratoire.",
    HASV, saisie=ordre("ELISA combiné", "Immunoblot sur le même tube", "Second prélèvement")))
C(Carte("vihi-r-cin1", "169-13", "biologie", "Cinétique des marqueurs du VIH", "order", 5,
    "Après contamination : ordonner l’apparition des marqueurs",
    ["Ordonner"],
    ["Fenêtre", "Primo-infection"],
    "Évolution",
    "Après contamination : ARN viral plasmatique (J10), puis antigène p24 (J15, transitoire), puis anticorps (J22-J26). Au stade chronique : anticorps positifs, charge virale variable, p24 en général négatif.",
    PILLY, saisie=ordre("ARN viral", "Antigène p24", "Anticorps")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("vihi-t-kap1", "169-09", "maladies", "Sarcome de Kaposi", "truefalse", 4,
    "Sarcome de Kaposi : vrai ou faux ?",
    ["Évaluer"],
    ["HHV-8", "Viscéral"],
    "Image",
    "Sarcome de Kaposi : prolifération vasculaire liée à l’herpèsvirus humain 8 ; macules ou nodules violacés angiomateux, des membres inférieurs ou de la muqueuse buccale, avec parfois lymphœdème ; atteintes viscérales (digestives, pulmonaires) à rechercher systématiquement.",
    PILLY, saisie=vrai_faux("V Lié à l’herpèsvirus humain 8 | Lié au papillomavirus", "V Lésions violacées | Lésions blanches nacrées", "V Atteintes viscérales à rechercher | Atteinte cutanée exclusive")))
C(Carte("vihi-t-pcp1", "169-11", "imagerie", "Pneumocystose : imagerie", "multiple", 4,
    "Pneumocystose : aspect au scanner ?",
    ["Verre dépoli bilatéral", "Prédominance péri-hilaire", "Épargne de la périphérie"],
    ["Carte de géographie", "Normale"],
    "Image",
    "Pneumocystose : radiographie parfois normale au début, puis opacités interstitielles bilatérales péri-hilaires ; scanner : verre dépoli bilatéral en carte de géographie, épargnant souvent la périphérie. Pas d’épanchement pleural ni d’adénopathie significative.",
    PILLY, saisie=multiple("+Verre dépoli bilatéral", "+Prédominance péri-hilaire", "+Épargne de la périphérie", "Épanchement pleural abondant", "Adénopathies volumineuses")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("vihi-i-ass1", "169-03", "maladies", "VIH : comorbidités hors IO", "multiple", 4,
    "Patient VIH à charge virale indétectable : comorbidités à surveiller ?",
    ["Maladies cardiovasculaires", "Cancers de l’anus liés au HPV", "Hépatocarcinome sur co-infection", "Thrombopénie immunologique"],
    ["Inflammation chronique", "Vieillissement"],
    "Comorbidités",
    "Même contrôlée, l’infection par le VIH s’accompagne d’une inflammation chronique : maladies cardiovasculaires, cancers non classant (anus et col liés au HPV, Hodgkin, poumon), hépatocarcinome sur co-infection VHB/VHC, ostéoporose, troubles neurocognitifs, thrombopénie immunologique, insuffisance rénale.",
    CNS, saisie=multiple("+Maladies cardiovasculaires", "+Cancers de l’anus liés au HPV", "+Hépatocarcinome sur co-infection", "+Thrombopénie immunologique", "Pneumocystose", "Toxoplasmose cérébrale")))
C(Carte("vihi-i-ass2", "169-03", "mecanismes", "VIH : inflammation chronique", "vrai_faux", 4,
    "VIH sous traitement efficace : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Charge virale", "Comorbidités"],
    "Inflammation",
    "Même avec une charge virale indétectable, l’infection par le VIH s’accompagne d’une inflammation chronique qui majore le risque cardiovasculaire. Co-infections fréquentes par les hépatites B et C.",
    CNS, saisie=vrai_faux("V Inflammation chronique persistante | Inflammation chronique éteinte", "V Risque cardiovasculaire majoré | Risque cardiovasculaire diminué", "V Co-infections VHB et VHC fréquentes | Co-infections VHB et VHC rares")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("vihi-a-cyc1", "169-04", "mecanismes", "Cycle du VIH", "order", 3,
    "Cycle de réplication du VIH : étapes ?",
    ["Attachement gp120-CD4", "Fusion par gp41", "Transcription inverse", "Intégration", "Bourgeonnement"],
    ["Rétrovirus", "Cible"],
    "Cycle",
    "Attachement de la gp120 au CD4 puis au corécepteur (CCR5 ou CXCR4), fusion par la gp41, transcription inverse, intégration dans le génome (intégrase), transcription et traduction, maturation (protéase), bourgeonnement. Chaque étape est une cible d’antirétroviraux.",
    PILLY, saisie=ordre("Attachement gp120-CD4", "Fusion par gp41", "Transcription inverse", "Intégration", "Bourgeonnement")))
C(Carte("vihi-a-cyc2", "169-04", "medicaments", "Cibles des antirétroviraux", "match", 3,
    "Étape du cycle et classe d’antirétroviral : appariez.",
    ["Appariement"],
    ["Cycle", "Traitement"],
    "Cibles",
    "Corécepteur CCR5 : maraviroc. Transcription inverse : inhibiteurs nucléosidiques et non nucléosidiques. Intégration : inhibiteurs d’intégrase (dolutégravir). Maturation : inhibiteurs de protéase.",
    PILLY, saisie=appariement(("Corécepteur CCR5", "Maraviroc"), ("Intégration", "Dolutégravir"), ("Maturation", "Inhibiteurs de protéase"), ("Transcription inverse", "Ténofovir"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("vihi-p-pri1", "169-05", "signes", "Primo-infection VIH", "multiple", 3,
    "Primo-infection VIH : manifestations possibles ?",
    ["Syndrome pseudo-grippal", "Syndrome mononucléosique", "Méningite lymphocytaire"],
    ["Rétrovirus", "Début"],
    "Primo-infection",
    "Primo-infection : syndrome pseudo-grippal, éruption, angine, adénopathies, ulcérations, parfois méningite lymphocytaire, syndrome mononucléosique ; diagnostic par test combiné, voire charge virale si primo-infection très précoce. Puis phase chronique longtemps asymptomatique ; SIDA = survenue d’une pathologie opportuniste.",
    PILLY, saisie=multiple("+Syndrome pseudo-grippal", "+Syndrome mononucléosique", "+Méningite lymphocytaire", "Ictère néonatal", "Goutte aiguë")))
C(Carte("vihi-p-pri2", "169-05", "maladies", "Stades de l’infection VIH", "match", 3,
    "Stade de l’infection VIH et présentation : appariez.",
    ["Appariement"],
    ["Rétrovirus", "Évolution"],
    "Stades",
    "Primo-infection : syndrome pseudo-grippal 2 à 6 semaines après l’exposition. Phase chronique : longtemps asymptomatique (adénopathies, thrombopénie possibles). SIDA : survenue d’une pathologie opportuniste (pneumocystose, toxoplasmose cérébrale, Kaposi).",
    PILLY, saisie=appariement(("Primo-infection", "Syndrome pseudo-grippal"), ("Phase chronique", "Longtemps asymptomatique"), ("SIDA", "Pathologie opportuniste"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("vihi-q2-arv1", "169-14", "medicaments", "Traitement antirétroviral", "truefalse", 3,
    "Antirétroviraux : HLA-B*5701 et ténofovir, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Virus", "Trithérapie"],
    "Principes",
    "Traitement le plus tôt possible après le diagnostic, quel que soit le taux de CD4 ; souvent 2 INTI + 1 inhibiteur d’intégrase ; bithérapie possible dans certains cas. HLA-B*5701 avant abacavir (contre-indication si positif). Le ténofovir est aussi actif sur l’hépatite B. Objectif : charge virale indétectable (I = I).",
    CNS, saisie=vrai_faux("V Débuter le plus tôt possible | Débuter si CD4 < 200", "V HLA-B*5701 avant abacavir | HLA-B*5701 avant ténofovir", "V Ténofovir actif sur le VHB | Ténofovir inactif sur le VHB")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("vihi-u2-can1", "169-16", "germes", "Candidose buccale", "truefalse", 2,
    "Candidose buccale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Muguet", "Bouche"],
    "Terrain",
    "Candidose buccale (muguet) : dépôts blanchâtres détachables sur la face interne des joues, la langue, le palais, gêne alimentaire. Facteurs : antibiotiques, corticoïdes inhalés, prothèse dentaire, diabète. Sans cause locale, il doit faire rechercher une infection par le VIH ; la candidose œsophagienne est classante sida.",
    PILLY, saisie=vrai_faux("V Dépôts blanchâtres détachables | Plaques blanches adhérentes non détachables", "V Favorisée par les corticoïdes inhalés | Favorisée par les bêtabloquants", "V Sans cause locale : sérologie VIH | Sans cause locale : biopsie d’emblée")))
C(Carte("vihi-u2-io1", "169-08", "prises-en-charge", "Prophylaxie des infections opportunistes", "match", 3,
    "Associer chaque prophylaxie à son seuil ou sa règle dans le VIH.",
    ["Appariement"],
    ["CD4", "Opportuniste"],
    "Prophylaxies",
    "Prophylaxie primaire de la pneumocystose (cotrimoxazole) si CD4 < 200 ; elle protège aussi de la toxoplasmose si CD4 < 100 et sérologie toxoplasmique positive. Il est arrêté quand les CD4 dépassent durablement 200 sous traitement efficace avec charge virale indétectable. Cryptococcose : traitement d’attaque puis fluconazole en prophylaxie secondaire ; antirétroviraux débutés après un délai adapté pour la cryptococcose (4 à 6 semaines).",
    PILLY, saisie=appariement(("Cotrimoxazole contre Pneumocystis", "CD4 < 200"), ("Cotrimoxazole contre Toxoplasma", "CD4 < 100 et sérologie positive"), ("Fluconazole", "Prophylaxie secondaire cryptococcose"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("vihi-x2-tox1", "169-10", "imagerie", "Imagerie de la toxoplasmose cérébrale", "match", 3,
    "Associer chaque image cérébrale du sida à son diagnostic.",
    ["Appariement"],
    ["Cerveau", "Immunodépression"],
    "Imagerie",
    "Toxoplasmose : abcès multiples avec prise de contraste en cocarde et œdème, aux noyaux gris centraux et à la jonction cortico-sous-corticale. Lésion unique périventriculaire : évoque plutôt un lymphome. LEMP : hypersignaux de la substance blanche sans prise de contraste ni effet de masse.",
    PILLY, saisie=appariement(("Abcès multiples en cocarde", "Toxoplasmose"), ("Lésion unique périventriculaire", "Lymphome cérébral"), ("Substance blanche sans contraste", "LEMP"))))
C(Carte("vihi-x2-pcp1", "169-11", "imagerie", "Imagerie de la pneumocystose", "truefalse", 2,
    "Pneumocystose, imagerie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poumon", "Immunodépression"],
    "Aspect",
    "Pneumocystose : radiographie parfois normale au début, puis opacités interstitielles bilatérales ; scanner : verre dépoli bilatéral. Pas d’épanchement pleural ni d’adénopathie significative.",
    PILLY, saisie=vrai_faux("V Verre dépoli bilatéral | Condensation lobaire unique", "V Radiographie parfois normale au début | Radiographie anormale dès le début", "V Pas d’épanchement pleural | Épanchement pleural abondant")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("vihi-b3-sch1", "169-14", "medicaments", "Antirétroviraux : schéma usuel", "unique", 2,
    "Trithérapie antirétrovirale de première ligne habituelle ?",
    ["2 INTI et 1 inhibiteur d’intégrase"],
    ["VIH", "Traitement"],
    "Schéma",
    "Traitement antirétroviral : pour toute personne vivant avec le VIH dès le diagnostic, à vie ; trithérapie le plus souvent 2 INTI + 1 inhibiteur d’intégrase (bithérapie possible dans certains cas) ; avant de débuter : génotype de résistance, HLA-B*57:01 (contre-indication de l’abacavir si positif) ; objectif charge virale indétectable à 6 mois ; observance et tolérance sont essentielles.",
    CNS, saisie=unique("+2 INTI et 1 inhibiteur d’intégrase", "3 inhibiteurs de protéase", "1 INTI à forte dose", "2 INNTI sans inhibiteur nucléosidique")))
C(Carte("vihi-b3-hla1", "169-14", "biologie", "HLA-B*57:01 : molécule", "unique", 2,
    "Recherche de HLA-B*57:01 positive : antirétroviral contre-indiqué ?",
    ["Abacavir"],
    ["VIH", "Génétique"],
    "Allèle",
    "Avant tout traitement antirétroviral : génotype de résistance et recherche de HLA-B*57:01 ; si positif, l’abacavir est contre-indiqué (risque d’hypersensibilité grave). Surveillance de la tolérance (rein et ténofovir, poids, lipides).",
    CNS, saisie=unique("+Abacavir", "Ténofovir", "Dolutégravir", "Emtricitabine")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("vihi-d3-tox1", "169-08", "prises-en-charge", "VIH : prophylaxie primaire", "multiple", 2,
    "VIH, CD4 < 200/mm³ : cotrimoxazole prévient ?",
    ["Pneumocystose", "Toxoplasmose cérébrale"],
    ["VIH", "Immunodépression"],
    "Prévention",
    "Prophylaxie primaire par cotrimoxazole si CD4 < 200/mm³ (ou < 15 %) : pneumocystose et toxoplasmose cérébrale (si sérologie toxoplasmose positive) ; arrêtée quand les CD4 dépassent durablement 200 sous traitement efficace avec charge virale indétectable ; alternatives en cas d’allergie (atovaquone, dapsone, pentamidine aérosols).",
    PILLY, saisie=multiple("+Pneumocystose", "+Toxoplasmose cérébrale", "Cryptococcose méningée", "Tuberculose")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("vihi-j3-io1", "169-08", "prises-en-charge", "Infections opportunistes : traitement", "match", 3,
    "Associer chaque infection opportuniste à un élément de prise en charge",
    ["Appariement"],
    ["VIH", "CD4"],
    "IO",
    "Pneumocystose : cotrimoxazole forte dose 21 jours (alternatives en cas d’allergie : atovaquone, pentamidine) ; cryptococcose neuroméningée : ponctions lombaires évacuatrices si pression élevée, antirétroviraux débutés après un délai adapté (4 à 6 semaines) ; tuberculose méningée : introduction des antirétroviraux différée ; prophylaxie primaire par cotrimoxazole arrêtée quand les CD4 dépassent durablement 200 sous traitement efficace avec charge virale indétectable.",
    PILLY, saisie=appariement(("Pneumocystose", "Cotrimoxazole forte dose 21 jours"), ("Cryptococcose neuroméningée", "Ponctions lombaires évacuatrices"), ("Toxoplasmose cérébrale", "Pyriméthamine et sulfadiazine"))))

# --- couverture 2026-12 (vague 51) ---
C(Carte("vihi-s3-arv1", "169-14", "medicaments", "Antirétroviraux : principes", "truefalse", 2,
    "Traitement antirétroviral : principes généraux, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Virus", "Traitement"],
    "Principes",
    "Traitement antirétroviral : débuté chez toute personne vivant avec le VIH, à vie ; schéma usuel en trithérapie (2 INTI + inhibiteur d’intégrase), bithérapie possible dans certains cas ; abacavir contre-indiqué si HLA-B*57:01 (risque d’hypersensibilité grave) ; observance et tolérance sont essentielles ; objectif : charge virale indétectable à 6 mois.",
    CNS, saisie=vrai_faux("V Bithérapie possible dans certains cas | Bithérapie interdite", "V Traitement à vie, sans interruption | Interruptions programmées recommandées", "V Observance essentielle au succès | Oublis répétés sans conséquence")))
C(Carte("vihi-s3-bcg1", "169-15", "complications", "VIH : risque du BCG", "unique", 2,
    "Personne vivant avec le VIH : risque justifiant la contre-indication du BCG ?",
    ["Bécégite disséminée"],
    ["Vaccin", "Immunité"],
    "Risque",
    "Vaccins chez la personne vivant avec le VIH : le BCG est contre-indiqué quel que soit le taux de CD4, en raison du risque de bécégite disséminée ; les autres vaccins vivants (ROR, varicelle, fièvre jaune) sont possibles si les CD4 sont supérieurs à 200/mm³ (25 % chez l’enfant de moins de 1 an).",
    HASV, saisie=unique("+Bécégite disséminée", "Encéphalite", "Thrombopénie", "Syndrome de Guillain-Barré")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("vihi-t3-pcp1", "169-07", "medicaments", "Pneumocystose : traitement", "unique", 2,
    "Pneumocystose au cours du VIH : traitement curatif ?",
    ["Cotrimoxazole à forte dose, 21 jours"],
    ["Poumon", "Immunité"],
    "Traitement",
    "Principales infections opportunistes : pneumocystose (CD4 < 200, diagnostic sur le lavage bronchoalvéolaire, cotrimoxazole à forte dose 21 jours, corticoïdes si hypoxémie), toxoplasmose cérébrale (CD4 < 100, se présente par des signes focaux, abcès multiples), CMV (CD4 < 50).",
    PILLY, saisie=unique("+Cotrimoxazole à forte dose, 21 jours", "Amoxicilline à forte dose pendant 7 jours", "Fluconazole", "Pyriméthamine seule")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("vihi-ov1-tmf", "169-02", "seuils", "VIH et grossesse : transmission", "unique", 3,
    "VIH maternel, charge virale indétectable à l’accouchement : risque de transmission à l’enfant ?",
    ["Moins de 1 %"],
    ["Antirétroviraux", "Prévention"],
    "Grossesse",
    "Transmission mère-enfant du VIH : 20 à 25 % sans traitement, moins de 1 % sous traitement antirétroviral efficace avec charge virale indétectable, quasi nulle si la charge virale est indétectable dès la conception ; dépistage proposé à toute femme enceinte ; traitement prophylactique du nouveau-né.",
    CNS, saisie=unique("+Moins de 1 %", "Environ 5 %", "Environ 15 %", "Environ 25 %")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-169-01", "169-01", "sante-publique", "VIH", "unique", 5,
    "VIH en France : part des personnes diagnostiquées à un stade avancé ?",
    ["Près d’un tiers"],
    ["CD4 < 200 ou sida", "Dépistage tardif"],
    "Santé publique",
    "Environ 30 % des découvertes se font à un stade avancé : intérêt du dépistage large.",
    ("Santé publique France · Bulletin de santé publique VIH et IST", "https://www.santepubliquefrance.fr"), saisie=unique("+Près d’un tiers", "Les trois quarts", "5 %", "90 %")))
C(Carte("v70-169-02", "169-06", "maladies", "VIH et cerveau", "unique", 5,
    "CD4 à 40, masse périventriculaire unique, PCR EBV positive : diagnostic ?",
    ["Lymphome cérébral"],
    ["Échec du traitement d’épreuve", "Stade sida"],
    "Repère",
    "Lésion unique, périventriculaire, EBV dans le LCS, pas de réponse antitoxoplasmique en 10-15 jours.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Lymphome cérébral", "Toxoplasmose", "LEMP", "Abcès à pyogènes")))
C(Carte("v70-169-03", "169-12", "biologie", "Dépistage du VIH", "unique", 5,
    "ELISA de 4e génération négatif : fiable combien de temps après le risque ?",
    ["6 semaines"],
    ["Antigène p24", "TROD à 3 mois"],
    "Délai",
    "Test combiné négatif 6 semaines après l’exposition : infection exclue ; 3 mois pour un TROD.",
    ("HAS · Calendrier des vaccinations et recommandations vaccinales, personnes immunodéprimées", "https://www.has-sante.fr"), saisie=unique("+6 semaines", "10 jours", "2 semaines", "1 an")))
C(Carte("v70-169-04", "169-12", "biologie", "Dépistage du VIH", "unique", 5,
    "ELISA VIH positif : que faire avant d’annoncer ?",
    ["Confirmer et second prélèvement"],
    ["Western blot", "Erreur d’identité"],
    "Biologie",
    "Western blot (ou immunoblot) puis nouveau prélèvement pour écarter une erreur d’identité.",
    ("HAS · Calendrier des vaccinations et recommandations vaccinales, personnes immunodéprimées", "https://www.has-sante.fr"), saisie=unique("+Confirmer et second prélèvement", "Tester le conjoint d’abord", "Doser les CD4 seuls", "Débuter le traitement le jour même")))
C(Carte("v70-169-05", "169-12", "biologie", "Dépistage du VIH", "unique", 5,
    "Primo-infection VIH : premier marqueur sanguin détectable ?",
    ["ARN viral"],
    ["Vers le 10e jour", "Avant l’antigène p24"],
    "Biologie",
    "ARN vers J8-J10, p24 vers J15, anticorps vers J20-J22.",
    ("HAS · Calendrier des vaccinations et recommandations vaccinales, personnes immunodéprimées", "https://www.has-sante.fr"), saisie=unique("+ARN viral", "Anticorps", "Baisse des CD4", "Antigène p24")))
C(Carte("v70-169-06", "169-13", "biologie", "Suivi du VIH", "unique", 5,
    "Sous traitement efficace : que devient la sérologie VIH ?",
    ["Reste positive"],
    ["Charge virale indétectable", "Réservoir"],
    "Biologie",
    "Le traitement rend la charge virale indétectable mais les anticorps persistent.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Reste positive", "Se négative", "Devient douteuse", "Fluctue")))
C(Carte("v70-169-07", "169-15", "sante-publique", "VIH et vaccins", "unique", 5,
    "Personne vivant avec le VIH : vaccin pneumococcique ?",
    ["Recommandé"],
    ["Conjugué", "Infections invasives"],
    "Vaccination",
    "Pneumocoque, grippe, hépatites A et B, HPV jusqu’à 26 ans, dTcaP : recommandés.",
    ("HAS · Calendrier des vaccinations et recommandations vaccinales, personnes immunodéprimées", "https://www.has-sante.fr"), saisie=unique("+Recommandé", "Contre-indiqué", "Inutile", "Réservé aux CD4 bas")))
C(Carte("v70-169-08", "169-15", "sante-publique", "VIH et vaccins", "unique", 5,
    "ROR chez un adulte VIH à 450 CD4 non immunisé ?",
    ["Possible"],
    ["Seuil de 200", "Stable"],
    "Santé publique",
    "Les vaccins vivants (hors BCG) sont possibles au-dessus de 200 CD4/mm³.",
    ("HAS · Calendrier des vaccinations et recommandations vaccinales, personnes immunodéprimées", "https://www.has-sante.fr"), saisie=unique("+Possible", "Contre-indiqué à vie", "Interdit sous traitement", "Dangereux pour l’entourage")))
C(Carte("v70-169-09", "169-16", "signes", "Candidose", "unique", 5,
    "Candidose buccale avec dysphagie chez un patient VIH : atteinte associée ?",
    ["Œsophagienne"],
    ["Fluconazole oral", "Classe sida"],
    "Sémiologie",
    "Odynophagie + muguet = candidose œsophagienne : traitement d’épreuve par fluconazole.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Œsophagienne", "Gastrique", "Colique", "Anale")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-169-10", "169-01", "sante-publique", "VIH", "unique", 4,
    "Personnes vivant avec le VIH dans le monde : combien ?",
    ["≈ 40 millions"],
    ["Afrique subsaharienne", "Trois quarts traités"],
    "Santé publique",
    "Les deux tiers vivent en Afrique ; environ 1,3 million de nouvelles infections par an.",
    ("Santé publique France · Bulletin de santé publique VIH et IST", "https://www.santepubliquefrance.fr"), saisie=unique("+≈ 40 millions", "≈ 400 000", "≈ 4 millions", "≈ 400 millions")))
C(Carte("v70-169-11", "169-14", "sante-publique", "VIH", "unique", 4,
    "Charge virale indétectable depuis 6 mois : quel risque de transmission sexuelle ?",
    ["Nul"],
    ["Observance", "Partenaire séronégatif"],
    "Santé publique",
    "Indétectable = intransmissible ; le préservatif protège des autres IST.",
    ("CNS et ANRS-MIE · Prise en charge médicale des personnes vivant avec le VIH, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+Nul", "≈ 1 % par rapport", "≈ 10 %", "≈ 5 %")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-169-12", "169-05", "signes", "Infection par le VIH", "unique", 6,
    "Primo-infection VIH : quel signe digestif ou buccal est évocateur ?",
    ["Ulcérations"],
    ["Muqueuses buccale ou génitale", "Rash du tronc"],
    "Sémiologie",
    "Elles s’associent à fièvre, pharyngite et adénopathies.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Ulcérations", "Langue noire", "Gencives bleues", "Caries")))
C(Carte("v70-169-13", "169-07", "etiologies", "Infections opportunistes", "unique", 7,
    "VIH, CD4 à 20, fièvre, hépatosplénomégalie, anémie : quelle mycobactérie ?",
    ["Avium"],
    ["Hémocultures spéciales", "Clarithromycine"],
    "Étiologie",
    "Survient surtout sous 50 CD4.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Avium", "Leprae", "Bovis", "Ulcerans")))
C(Carte("v70-169-14", "169-07", "seuils", "Infections opportunistes", "unique", 6,
    "VIH : sous quel seuil de CD4 craint-on la toxoplasmose ?",
    ["100/mm³"],
    ["Réactivation cérébrale", "Prévention par cotrimoxazole"],
    "Repère",
    "Pneumocystose : sous 200/mm³ ; CMV : sous 50/mm³.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+100/mm³", "400/mm³", "600/mm³", "800/mm³")))
C(Carte("v70-169-15", "169-09", "signes", "Sarcome de Kaposi", "unique", 6,
    "Photo de Kaposi : que devient la lésion à la vitropression ?",
    ["Elle persiste"],
    ["Violacée", "Angiomateuse, sans prurit"],
    "Sémiologie",
    "On inspecte aussi le palais.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Elle persiste", "Elle disparaît", "Elle blanchit en entier", "Elle saigne")))
C(Carte("v70-169-16", "169-09", "signes", "Sarcome de Kaposi", "unique", 7,
    "Kaposi méditerranéen : quel territoire est atteint d’abord ?",
    ["Jambes"],
    ["Homme âgé", "Évolution lente"],
    "Sémiologie",
    "Lié au HHV-8, sans infection VIH.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Jambes", "Visage", "Paupières", "Aisselles")))
C(Carte("v70-169-17", "169-12", "sante-publique", "Dépistage du VIH", "unique", 5,
    "Test VIH chez un adulte : quel consentement ?",
    ["Oral, après information"],
    ["Jamais à son insu", "Résultat remis en personne"],
    "Exploration",
    "Sans ordonnance possible en laboratoire.",
    ("HAS · Calendrier des vaccinations et recommandations vaccinales, personnes immunodéprimées", "https://www.has-sante.fr"), saisie=unique("+Oral, après information", "Écrit devant témoin", "Aucun", "Celui du partenaire")))
C(Carte("v70-169-18", "169-15", "medicaments", "VIH et vaccination", "unique", 7,
    "VIH et CD4 bas : quel type de vaccin reste possible ?",
    ["Inactivé"],
    ["Réponse parfois plus faible", "Grippe, pneumocoque"],
    "Vaccination",
    "Refaire la vaccination quand les CD4 remontent.",
    ("HAS · Calendrier des vaccinations et recommandations vaccinales, personnes immunodéprimées", "https://www.has-sante.fr"), saisie=unique("+Inactivé", "Vivant atténué", "Fièvre jaune", "Varicelle")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-169-19", "169-05", "signes", "VIH", "unique", 7,
    "VIH avancé : quelle dermatose grasse du visage devient profuse ?",
    ["Dermite séborrhéique"],
    ["Sourcils, ailes du nez", "Squames jaunes"],
    "Sémiologie",
    "Une forme étendue ou résistante doit faire proposer un test.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Dermite séborrhéique", "Rosacée", "Mélasma", "Acné du nourrisson")))
C(Carte("v70-169-20", "169-06", "medicaments", "VIH neurologique", "unique", 7,
    "Abcès cérébraux à CD4 bas : quand juger le traitement d’épreuve ?",
    ["À 10 à 14 jours"],
    ["Pyriméthamine-sulfadiazine", "Clinique et IRM"],
    "Délai",
    "Sans amélioration, biopsie : lymphome à éliminer.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+À 10 à 14 jours", "À 24 heures", "À 3 mois", "À 6 mois")))
C(Carte("v70-169-21", "169-16", "scores", "VIH", "unique", 7,
    "Candidose buccale chez un séropositif : quelle catégorie CDC ?",
    ["B"],
    ["Non définissante du sida", "Zona récidivant aussi"],
    "Évaluation",
    "La candidose œsophagienne classe, elle, en C.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+B", "A", "E", "D")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-169-22", "169-12", "biologie", "VIH", "unique", 6,
    "Autotest VIH : quel délai après le risque pour s’y fier ?",
    ["3 mois"],
    ["Sang au bout du doigt", "Pharmacie sans ordonnance"],
    "Échéance",
    "ELISA au laboratoire : 6 semaines.",
    ("HAS · Calendrier des vaccinations et recommandations vaccinales, personnes immunodéprimées", "https://www.has-sante.fr"), saisie=unique("+3 mois", "3 jours", "2 semaines", "2 ans")))
C(Carte("v70-169-23", "169-14", "medicaments", "VIH", "unique", 7,
    "Antirétroviral injectable tous les deux mois : quelle association ?",
    ["Cabotégravir-rilpivirine"],
    ["Charge virale déjà contrôlée", "Voie intramusculaire"],
    "Traitement",
    "Contre-indiqué si hépatite B : pas de ténofovir.",
    ("CNS et ANRS-MIE · Prise en charge médicale des personnes vivant avec le VIH, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+Cabotégravir-rilpivirine", "Ténofovir-emtricitabine", "Abacavir-lamivudine", "Darunavir-ritonavir")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-169-24", "169-05", "signes", "VIH", "unique", 7,
    "VIH : quel cancer viro-induit de la peau signe le sida ?",
    ["Sarcome de Kaposi"],
    ["HHV-8", "Plaques violacées"],
    "Sémiologie",
    "Muqueuses et viscères possibles.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Sarcome de Kaposi", "Lymphangite", "Carcinome basocellulaire", "Dermatofibrome")))
C(Carte("v70-169-25", "169-05", "signes", "VIH", "unique", 7,
    "Zona du sujet jeune : quel dépistage proposer ?",
    ["VIH"],
    ["Baisse de l’immunité cellulaire", "Accord du patient"],
    "Sémiologie",
    "Aussi si zona étendu ou récidivant.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+VIH", "Hépatite A", "Toxoplasmose", "Lyme")))
C(Carte("v70-169-26", "169-15", "medicaments", "VIH", "unique", 7,
    "VIH : vaccin contre l’hépatite B, quel schéma renforcé ?",
    ["4 doubles doses"],
    ["Mois 0, 1, 2 et 6", "Réponse plus faible"],
    "Seuil",
    "Contrôler les anti-HBs ensuite.",
    ("HAS · Calendrier des vaccinations et recommandations vaccinales, personnes immunodéprimées", "https://www.has-sante.fr"), saisie=unique("+4 doubles doses", "1 dose unique", "2 doses simples", "Aucun vaccin")))
C(Carte("v70-169-27", "169-15", "medicaments", "VIH", "unique", 7,
    "VIH traité, CD4 à 500 : que décider contre la fièvre jaune ?",
    ["Vaccination possible"],
    ["Au-dessus du seuil de 200", "Virus vivant atténué"],
    "Principe",
    "Charge virale contrôlée de préférence.",
    ("HAS · Calendrier des vaccinations et recommandations vaccinales, personnes immunodéprimées", "https://www.has-sante.fr"), saisie=unique("+Vaccination possible", "Contre-indication à vie", "Dose réduite", "Attendre deux ans")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-169-28", "169-01", "sante-publique", "VIH", "unique", 7,
    "VIH en France : combien de découvertes de séropositivité par an ?",
    ["≈ 5 000"],
    ["Tiers à un stade avancé", "Hétérosexuels nés à l’étranger, HSH"],
    "Santé publique",
    "Santé publique France.",
    ("Santé publique France · Bulletin de santé publique VIH et IST", "https://www.santepubliquefrance.fr"), saisie=unique("+≈ 5 000", "≈ 50", "≈ 40 000", "≈ 500 000")))
C(Carte("v70-169-29", "169-04", "mecanismes", "VIH", "unique", 7,
    "VIH : quelle enzyme copie l’ARN en ADN ?",
    ["Transcriptase inverse"],
    ["Cible du ténofovir", "Nombreuses erreurs"],
    "Biologie",
    "Intégrase : insertion.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Transcriptase inverse", "Intégrase", "Protéase", "Polymérase humaine")))
C(Carte("v70-169-30", "169-06", "signes", "VIH", "unique", 7,
    "VIH, CD4 bas, déficit progressif et substance blanche sans prise de contraste : quelle maladie ?",
    ["LEMP"],
    ["Virus JC", "Pas d’effet de masse"],
    "Sémiologie",
    "Restaurer l’immunité.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+LEMP", "Toxoplasmose", "Lymphome", "Méningiome")))
C(Carte("v70-169-31", "169-11", "medicaments", "Pneumocystose", "unique", 7,
    "Pneumocystose : à partir de quelle PaO2 ajouter des corticoïdes ?",
    ["< 70 mmHg"],
    ["Air ambiant", "Dans les 72 premières heures"],
    "Seuil",
    "Réduit la mortalité.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+< 70 mmHg", "< 95 mmHg", "< 30 mmHg", "< 88 mmHg")))
C(Carte("v70-169-32", "169-11", "biologie", "Pneumocystose", "unique", 7,
    "Pneumocystose : quel marqueur sanguin est élevé ?",
    ["Bêta-D-glucane"],
    ["LDH aussi", "Très bonne valeur négative"],
    "Biologie",
    "Lavage : kystes, PCR.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Bêta-D-glucane", "Galactomannane", "Antigène cryptocoque", "Procalcitonine")))
C(Carte("v70-169-33", "169-13", "biologie", "VIH", "unique", 7,
    "VIH : quel examen avant de choisir les antirétroviraux ?",
    ["Génotypage de résistance"],
    ["Avant la première trithérapie", "HLA-B*5701 aussi"],
    "Exploration",
    "HLA : hypersensibilité à l’abacavir.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Génotypage de résistance", "Caryotype", "Électrophorèse", "Test à la tuberculine seul")))
C(Carte("v71-169-01", "169-08", "biologie", "Cryptococcose", "unique", 7,
    "Méningite à cryptocoque : quelle coloration du LCR montre la capsule ?",
    ["Encre de Chine"],
    ["CD4 inférieurs à 100", "Hypertension intracrânienne"],
    "Coloration",
    "La capsule du champignon apparaît en clair sur fond noir. L’antigène cryptococcique, plus sensible, se dose dans le sang et le LCR.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Encre de Chine", "Ziehl-Neelsen", "Rouge Congo", "Bleu de Prusse")))
C(Carte("v71-169-02", "169-07", "germes", "Cryptococcose", "unique", 7,
    "VIH, céphalées depuis trois semaines, pression du LCR très haute : quelle levure ?",
    ["Cryptocoque"],
    ["CD4 < 100/mm³", "Encre de Chine"],
    "Levure",
    "La méningite est subaiguë, avec peu de cellules. Des ponctions évacuatrices font baisser la pression.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Cryptocoque", "Candida", "Aspergillus", "Histoplasma")))
C(Carte("v71-169-03", "169-07", "signes", "Candidose œsophagienne", "unique", 5,
    "Candidose œsophagienne du VIH : quel symptôme domine ?",
    ["Douleur à la déglutition"],
    ["Muguet associé", "Fluconazole"],
    "Symptôme",
    "L’odynophagie avec muguet suffit pour traiter d’épreuve. L’endoscopie se fait en cas d’échec.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Douleur à la déglutition", "Vomissement de sang", "Diarrhée", "Toux grasse")))
C(Carte("v71-169-04", "169-16", "signes", "Perlèche", "unique", 4,
    "Fissures blanchâtres aux coins des lèvres : quel nom ?",
    ["Perlèche"],
    ["Candida", "Salive, prothèse dentaire"],
    "Lésion",
    "Elle accompagne souvent un muguet. Diabète, carences et prothèse mal adaptée la favorisent.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Perlèche", "Aphte", "Herpès labial", "Chéilite actinique")))
C(Carte("v71-169-05", "169-07", "maladies", "Lésions cérébrales multiples", "unique", 6,
    "VIH, lésions multiples en cocarde des noyaux gris : quelle première hypothèse ?",
    ["Toxoplasmose cérébrale"],
    ["CD4 sous 100", "Traitement d’épreuve"],
    "Hypothèse",
    "On traite sans attendre, et l’on réévalue à l’imagerie après dix à quatorze jours.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Toxoplasmose cérébrale", "Lymphome unique", "LEMP", "Neurosyphilis")))
C(Carte("v71-169-06", "169-07", "medicaments", "Pneumocystose", "unique", 5,
    "Pneumocystis au lavage alvéolaire d’un patient VIH : quel antibiotique ?",
    ["Cotrimoxazole"],
    ["21 jours", "Corticoïdes si hypoxémie"],
    "Antibiotique",
    "On ajoute des corticoïdes si la PaO2 est inférieure à 70 mmHg.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Cotrimoxazole", "Amoxicilline", "Azithromycine", "Céfotaxime")))
C(Carte("v71-169-07", "169-07", "germes", "Mycobactérie atypique", "unique", 7,
    "Hémoculture spécifique positive à mycobactérie atypique, CD4 à 15 : laquelle ?",
    ["Mycobacterium avium"],
    ["Fièvre, diarrhée, anémie", "Clarithromycine"],
    "Espèce",
    "Le traitement associe clarithromycine et éthambutol, et la remontée des CD4 est décisive.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Mycobacterium avium", "Mycobacterium leprae", "Mycobacterium bovis", "Mycobacterium marinum")))
C(Carte("v71-169-08", "169-07", "seuils", "Prophylaxie", "unique", 6,
    "IgG antitoxoplasmiques positives, VIH : quel seuil de CD4 déclenche la prophylaxie ?",
    ["100/mm³"],
    ["Cotrimoxazole", "Réactivation"],
    "Seuil",
    "La pneumocystose se prévient plus tôt, dès 200/mm³, avec le même médicament.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+100/mm³", "50/mm³", "350/mm³", "500/mm³")))
C(Carte("v71-169-09", "169-07", "germes", "Levure encapsulée", "unique", 6,
    "Encre de Chine positive dans le LCR d’un patient VIH : quel agent ?",
    ["Cryptocoque"],
    ["Antigène sanguin", "Ponctions évacuatrices"],
    "Agent",
    "L’antigène cryptococcique se cherche dans le sang quand les CD4 passent sous 100.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Cryptocoque", "Candida", "Aspergillus", "Histoplasma")))
C(Carte("v71-169-10", "169-07", "signes", "Œsophagite", "unique", 4,
    "VIH, muguet et odynophagie : que traduit ce second signe ?",
    ["Douleur à la déglutition"],
    ["Œsophage", "Fluconazole"],
    "Signe",
    "On traite par fluconazole oral sans fibroscopie d’emblée. On explore en cas d’échec.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Douleur à la déglutition", "Douleur à la mastication", "Toux au repas", "Régurgitation nasale")))
C(Carte("v71-169-11", "169-16", "signes", "Enduit blanc", "unique", 3,
    "Dépôts blancs qui se détachent à l’abaisse-langue, corticoïdes inhalés : diagnostic ?",
    ["Candidose buccale"],
    ["Rincer la bouche", "Muqueuse rouge dessous"],
    "Diagnostic",
    "La leucoplasie ne se détache pas et justifie une biopsie.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Candidose buccale", "Leucoplasie", "Lichen plan", "Aphte")))
C(Carte("v71-169-12", "169-16", "biologie", "Que cherche-t-on", "unique", 4,
    "Muguet d’un homme de 30 ans sans traitement : quel examen sanguin ?",
    ["Sérologie VIH"],
    ["Immunodépression", "Test combiné"],
    "Examen",
    "Diabète, corticoïdes et antibiotiques sont les autres causes à chercher.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Sérologie VIH", "Sérologie de l’hépatite A", "Sérologie de Lyme", "Sérologie des oreillons")))
C(Carte("v71-169-13", "169-16", "scores", "Stade du VIH", "unique", 8,
    "Muguet persistant d’un patient séropositif : dans quelle catégorie CDC le classer ?",
    ["B"],
    ["Symptomatique hors sida", "Œsophage en C"],
    "Catégorie",
    "L’atteinte de l’œsophage fait passer en catégorie C, c’est-à-dire au stade sida.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+B", "A", "C", "D")))
C(Carte("v71-169-14", "169-16", "signes", "Extension basse", "unique", 4,
    "Muguet et repas douloureux derrière le sternum : quelle localisation s’y ajoute ?",
    ["Œsophagienne"],
    ["Odynophagie", "Traitement général"],
    "Localisation",
    "Un traitement local ne suffit plus : on donne du fluconazole par voie orale.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Œsophagienne", "Trachéale", "Gastrique", "Thyroïdienne")))
C(Carte("v71-169-15", "169-05", "maladies", "Bord de langue strié", "unique", 7,
    "Quelle lésion à EBV dessine des stries blanches au bord de la langue ?",
    ["Leucoplasie chevelue"],
    ["VIH", "Ne se détache pas"],
    "Lésion",
    "Elle marque l’immunodépression, sans être précancéreuse.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Leucoplasie chevelue", "Muguet", "Lichen", "Langue géographique")))
C(Carte("v71-169-16", "169-05", "maladies", "Tumeur violette", "unique", 4,
    "Quel cancer de la peau à HHV-8 classe un patient au stade sida ?",
    ["Sarcome de Kaposi"],
    ["Plaques violacées", "Palais"],
    "Cancer",
    "Il régresse souvent sous antirétroviraux seuls.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Sarcome de Kaposi", "Mélanome", "Carcinome basocellulaire", "Lymphome T")))
C(Carte("v71-169-17", "169-05", "signes", "Visage qui pèle", "unique", 5,
    "Quelle dermatose banale devient étendue dans le VIH avancé ?",
    ["Dermite séborrhéique"],
    ["Sourcils, sillon du nez", "Squames grasses"],
    "Dermatose",
    "Une forme explosive doit faire proposer un test VIH.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Dermite séborrhéique", "Pityriasis rosé", "Vitiligo", "Acné")))
C(Carte("v71-169-18", "169-05", "germes", "Mononucléose sans EBV", "unique", 5,
    "Quel virus donne un syndrome mononucléosique avec sérologie EBV ancienne ?",
    ["VIH"],
    ["Primo-infection", "Antigène p24"],
    "Virus",
    "CMV et toxoplasme sont les autres causes à tester.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+VIH", "Hépatite C", "Rougeole", "Grippe")))
C(Carte("v71-169-19", "169-16", "maladies", "Coins de bouche", "unique", 4,
    "Chéilite angulaire : quel est son autre nom ?",
    ["Perlèche"],
    ["Commissure fissurée", "Candida ou staphylocoque"],
    "Nom",
    "Une carence en fer ou un appareil dentaire mal adapté la favorise.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Perlèche", "Muguet", "Aphte", "Glossite")))
C(Carte("v71-169-20", "169-05", "mecanismes", "Entrée dans le stade C", "unique", 3,
    "Que faut-il observer pour parler de sida et non de simple séropositivité ?",
    ["Infection opportuniste ou tumeur classante"],
    ["Pneumocystose, Kaposi", "Classification CDC"],
    "Critère",
    "Le traitement peut restaurer l’immunité.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Infection opportuniste ou tumeur classante", "Charge virale détectable", "Première fièvre", "CD4 à 450")))
C(Carte("v71-169-21", "169-05", "biologie", "Tableau de mononucléose", "unique", 4,
    "Fièvre, ganglions, éruption, MNI-test négatif : quel test ne pas oublier ?",
    ["Test VIH avec antigène p24"],
    ["Primo-infection", "Dès deux semaines"],
    "Test",
    "À ce stade la contagiosité est maximale.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Test VIH avec antigène p24", "Sérologie rubéole seule", "Test au Synacthène", "Sérologie de la brucellose")))
C(Carte("v71-169-22", "169-13", "biologie", "Une trace pour la vie", "unique", 2,
    "VIH indétectable depuis dix ans : que devient la sérologie ELISA ?",
    ["Reste positive"],
    ["Anticorps persistants", "Charge virale seule utile"],
    "Résultat",
    "Le suivi se fait par la charge virale.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Reste positive", "Se négative en un an", "Devient douteuse", "Fluctue avec les CD4")))
C(Carte("v71-169-23", "169-13", "biologie", "Avant la première ordonnance", "unique", 2,
    "VIH découvert : quel examen cherche des mutations transmises ?",
    ["Génotypage de résistance"],
    ["Avant traitement", "Refait en cas d’échec"],
    "Examen",
    "Il est aussi demandé en cas d’échec virologique.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Génotypage de résistance", "Dosage plasmatique des médicaments", "Phénotype HLA", "Typage des CD4")))
C(Carte("v71-169-24", "169-14", "medicaments", "Sans attendre les CD4", "unique", 1,
    "CD4 à 700/mm³, aucune plainte, séropositivité confirmée : à quel moment traiter ?",
    ["Dès le diagnostic"],
    ["Bénéfice individuel et collectif", "Quel que soit le taux de CD4"],
    "Moment",
    "Le traitement protège aussi les partenaires.",
    ("CNS et ANRS-MIE · Prise en charge médicale des personnes vivant avec le VIH, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+Dès le diagnostic", "Sous 200 CD4", "Au premier symptôme", "Après un an de recul")))
C(Carte("v71-169-25", "169-14", "medicaments", "Deux plus un", "unique", 2,
    "Dolutégravir, ténofovir, emtricitabine : à quel schéma répond cette association ?",
    ["2 INTI et 1 inhibiteur d’intégrase"],
    ["Un comprimé par jour", "Barrière génétique élevée"],
    "Schéma",
    "Un seul comprimé par jour suffit souvent.",
    ("CNS et ANRS-MIE · Prise en charge médicale des personnes vivant avec le VIH, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+2 INTI et 1 inhibiteur d’intégrase", "3 INTI", "2 inhibiteurs de protéase", "1 INNTI et 1 anti-CCR5")))
C(Carte("v71-169-26", "169-14", "medicaments", "Un gène à tester avant", "unique", 2,
    "Hypersensibilité avec fièvre et éruption prévisible par un test génétique : quel antirétroviral ?",
    ["Abacavir"],
    ["Réintroduction mortelle", "HLA de classe I"],
    "Molécule",
    "Le réintroduire peut être mortel.",
    ("CNS et ANRS-MIE · Prise en charge médicale des personnes vivant avec le VIH, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+Abacavir", "Ténofovir", "Dolutégravir", "Rilpivirine")))
C(Carte("v71-169-27", "169-14", "medicaments", "Deux piqûres tous les deux mois", "unique", 3,
    "VIH contrôlé, lassitude des comprimés : quelle bithérapie intramusculaire espacée ?",
    ["Cabotégravir-rilpivirine"],
    ["Charge virale indétectable au préalable", "Longue durée d’action"],
    "Association",
    "La charge virale doit être indétectable avant le relais.",
    ("CNS et ANRS-MIE · Prise en charge médicale des personnes vivant avec le VIH, recommandations du groupe d’experts", "https://cns.sante.fr"), saisie=unique("+Cabotégravir-rilpivirine", "Dolutégravir-lamivudine", "Enfuvirtide-ténofovir", "Darunavir-ritonavir")))
C(Carte("v71-169-28", "169-01", "sante-publique", "Le mode de contamination", "unique", 1,
    "Nouveaux diagnostics de VIH en France : comment la plupart ont-ils été contaminés ?",
    ["Rapports sexuels"],
    ["Hétérosexuels et HSH", "Usage de drogues : moins de 2 %"],
    "Mode",
    "L’usage de drogues représente moins de 2 % des cas.",
    ("Santé publique France · Bulletin de santé publique VIH et IST", "https://www.santepubliquefrance.fr"), saisie=unique("+Rapports sexuels", "Transfusion", "Injection de drogues", "Transmission de la mère à l’enfant")))
C(Carte("v71-169-29", "169-01", "sante-publique", "Trop tard", "unique", 2,
    "Sida ou CD4 sous 200 dès l’annonce de la séropositivité : quelle fréquence en France ?",
    ["Près d’un tiers"],
    ["Dépistage insuffisant", "Pronostic moins bon"],
    "Proportion",
    "Un dépistage plus large réduirait ce retard.",
    ("Santé publique France · Bulletin de santé publique VIH et IST", "https://www.santepubliquefrance.fr"), saisie=unique("+Près d’un tiers", "Près de la totalité", "Environ un sur cinquante", "Environ un sur vingt")))
C(Carte("v71-169-30", "169-01", "sante-publique", "À l’échelle de la planète", "unique", 1,
    "Onusida : combien d’êtres humains sont porteurs du VIH ?",
    ["≈ 40 millions"],
    ["Afrique australe la plus touchée", "Trois quarts traités"],
    "Nombre",
    "Environ trois sur quatre reçoivent un traitement.",
    ("Santé publique France · Bulletin de santé publique VIH et IST", "https://www.santepubliquefrance.fr"), saisie=unique("+≈ 40 millions", "≈ 4 millions", "≈ 400 millions", "≈ 400 000")))
C(Carte("v71-169-31", "169-01", "sante-publique", "Chaque année en France", "unique", 2,
    "Déclaration obligatoire du VIH : combien de nouveaux cas recense-t-on par an en France ?",
    ["≈ 5 000"],
    ["HSH et personnes nées à l’étranger", "Stabilité récente"],
    "Nombre",
    "HSH et personnes nées à l’étranger sont les plus touchés.",
    ("Santé publique France · Bulletin de santé publique VIH et IST", "https://www.santepubliquefrance.fr"), saisie=unique("+≈ 5 000", "≈ 500", "≈ 50 000", "≈ 200 000")))
C(Carte("v71-169-32", "169-10", "imagerie", "Des couronnes dans le cerveau", "unique", 2,
    "VIH à 60 CD4, convulsions, scanner injecté : quel aspect évoque Toxoplasma gondii ?",
    ["Abcès multiples en anneau, œdème"],
    ["Noyaux gris souvent touchés", "Traitement d’épreuve"],
    "Imagerie",
    "Un traitement d’épreuve est débuté sans biopsie.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Abcès multiples en anneau, œdème", "Lésion unique homogène périventriculaire", "Atrophie diffuse", "Démyélinisation sans effet de masse")))
C(Carte("v71-169-33", "169-15", "medicaments", "Un vaccin vivant interdit", "unique", 2,
    "Enfant né avec le VIH, parents venus de zone d’endémie tuberculeuse : le BCG est-il possible ?",
    ["Non, contre-indiqué chez le VIH+"],
    ["Bacille vivant atténué", "Infection disséminée"],
    "Réponse",
    "Le bacille est vivant et peut se disséminer.",
    ("HAS · Calendrier des vaccinations et recommandations vaccinales, personnes immunodéprimées", "https://www.has-sante.fr"), saisie=unique("+Non, contre-indiqué chez le VIH+", "Oui, si CD4 normaux", "Oui, à demi-dose", "Oui, après dix ans")))
C(Carte("v71-169-34", "169-15", "seuils", "La barre des vaccins vivants", "unique", 2,
    "Séropositif non immunisé contre la rougeole : sous quel taux de CD4 ne pas le vacciner ?",
    ["200/mm³"],
    ["ROR, varicelle, fièvre jaune", "Recontrôler après traitement"],
    "Seuil",
    "Il vaut aussi pour la varicelle et la fièvre jaune.",
    ("HAS · Calendrier des vaccinations et recommandations vaccinales, personnes immunodéprimées", "https://www.has-sante.fr"), saisie=unique("+200/mm³", "50/mm³", "800/mm³", "1 200/mm³")))
C(Carte("v71-169-35", "169-15", "medicaments", "Contre le germe des sinus et du poumon", "unique", 1,
    "Consultation VIH, CD4 à 480 : que dire du vaccin contre le pneumocoque ?",
    ["Recommandé"],
    ["Vaccin inerte conjugué", "Risque d’infection invasive accru"],
    "Avis",
    "Le risque d’infection invasive est augmenté.",
    ("HAS · Calendrier des vaccinations et recommandations vaccinales, personnes immunodéprimées", "https://www.has-sante.fr"), saisie=unique("+Recommandé", "Interdit", "Réservé aux enfants", "Inutile sous traitement")))
C(Carte("v71-169-36", "169-15", "medicaments", "Frapper deux fois plus fort", "unique", 3,
    "Séropositif jamais immunisé contre le VHB : quel schéma vaccinal améliore la réponse ?",
    ["4 doubles doses"],
    ["0, 1, 2 et 6 mois", "Contrôle des anti-HBs"],
    "Schéma",
    "Les injections ont lieu à 0, 1, 2 et 6 mois.",
    ("HAS · Calendrier des vaccinations et recommandations vaccinales, personnes immunodéprimées", "https://www.has-sante.fr"), saisie=unique("+4 doubles doses", "1 dose unique", "2 demi-doses", "3 doses intradermiques")))
C(Carte("v71-169-37", "169-15", "complications", "Un vaccin qui se répand", "unique", 2,
    "BCG injecté par erreur à un patient au stade sida : quel accident craindre ?",
    ["Bécégite disséminée"],
    ["Fièvre, ganglions, foie", "Bacille vivant atténué"],
    "Accident",
    "Le bacille vivant gagne ganglions, foie et moelle.",
    ("HAS · Calendrier des vaccinations et recommandations vaccinales, personnes immunodéprimées", "https://www.has-sante.fr"), saisie=unique("+Bécégite disséminée", "Anaphylaxie retardée", "Syndrome de Guillain-Barré", "Myocardite")))
C(Carte("v71-169-38", "169-03", "complications", "Vieillir avec le VIH", "unique", 2,
    "VIH contrôlé depuis vingt ans : de quelles maladies non infectieuses se méfier surtout ?",
    ["Maladies cardiovasculaires"],
    ["Inflammation persistante", "Tabac, dyslipidémie"],
    "Maladies",
    "L’inflammation persistante y contribue.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Maladies cardiovasculaires", "Maladies prostatiques", "Hernies inguinales", "Glaucomes")))
C(Carte("v71-169-39", "169-06", "seuils", "Le rendez-vous de l’IRM", "unique", 2,
    "Toxoplasmose cérébrale traitée : quand refaire l’imagerie pour confirmer le diagnostic ?",
    ["À 10 à 14 jours"],
    ["Traitement d’épreuve", "Biopsie si échec"],
    "Délai",
    "Sans amélioration, on discute une biopsie.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+À 10 à 14 jours", "À 24 heures", "À 3 mois", "À 6 mois")))
C(Carte("v71-169-40", "169-06", "maladies", "Le virus JC réveillé", "unique", 3,
    "Virus JC et immunodépression : quelle maladie de la substance blanche ?",
    ["LEMP"],
    ["Déficit progressif", "Restauration immunitaire seul traitement"],
    "Maladie",
    "Seule la restauration immunitaire la freine.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+LEMP", "Sclérose en plaques", "Toxoplasmose", "Maladie de Creutzfeldt-Jakob")))
C(Carte("v71-169-41", "169-11", "seuils", "Des corticoïdes sous condition", "unique", 3,
    "Prednisone associée au cotrimoxazole dans une pneumocystose : pour quelle PaO2 ?",
    ["< 70 mmHg"],
    ["Gaz du sang en air ambiant", "Lyse des kystes"],
    "Seuil",
    "La lyse des kystes aggrave l’inflammation alvéolaire.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+< 70 mmHg", "< 90 mmHg", "< 100 mmHg", "< 40 mmHg")))
C(Carte("v71-169-42", "169-11", "biologie", "Le sucre d’une paroi fongique", "unique", 3,
    "Composant de paroi fongique dosable dans le sang d’une pneumocystose : lequel ?",
    ["Bêta-D-glucane"],
    ["Valeur prédictive négative élevée", "LDH souvent hautes"],
    "Marqueur",
    "Un dosage négatif rend la maladie peu probable.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Bêta-D-glucane", "Galactomannane", "Procalcitonine", "Antigène polysaccharidique capsulaire")))
C(Carte("v71-169-43", "169-06", "maladies", "Le virus d’Epstein-Barr s’invite", "unique", 3,
    "VIH très immunodéprimé, échec du traitement antitoxoplasmique : quelle tumeur évoquer ?",
    ["Lymphome cérébral"],
    ["Lésion unique périventriculaire", "Biopsie stéréotaxique"],
    "Diagnostic",
    "L’EBV y est presque toujours retrouvé.",
    ("CMIT · E. Pilly, ECN Pilly, item 169", "https://www.infectiologie.com"), saisie=unique("+Lymphome cérébral", "Abcès à pyogènes", "Neurosyphilis", "Méningiome")))
