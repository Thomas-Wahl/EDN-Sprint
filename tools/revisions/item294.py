"""Item 294 · Traitement des cancers : modalités, classes thérapeutiques, complications, décision pluridisciplinaire."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNEC = ("Collège national des enseignants de cancérologie (CNEC) · Référentiel de cancérologie, item 294 Traitement des cancers", "https://www.sfcancer.org")
SFRO = ("SFRO · Collège des enseignants de cancérologie, radiothérapie : principes et toxicités", "https://www.sfro.fr")
INCA = ("INCa · Dispositif d’annonce et réunion de concertation pluridisciplinaire (plan cancer)", "https://www.e-cancer.fr")

LOT = Lot(items=[294], theme={294: "prevention"}, icone={294: "onco"}, etiquette={294: "Traitement des cancers"})
C = LOT.cartes.append

C(Carte("tcan-bilan", "294-01", "methodologie", "Bilan avant traitement d’un cancer", "multi", 2,
    "Quels éléments réunir avant de décider du traitement d’un cancer ?",
    ["Preuve histologique, bilan d’extension, état général"],
    ["Histologie", "OMS"],
    "Avant la RCP",
    "Avant tout traitement : preuve histologique (biopsie, sauf rares exceptions), avec caractéristiques moléculaires utiles aux thérapies ciblées ; bilan d’extension locorégionale et à distance adapté au cancer (scanner TAP, IRM, TEP-TDM, marqueurs) pour établir le stade TNM ; évaluation du patient : état général (score OMS ou Karnofsky), comorbidités, fonctions d’organes (rein, foie, cœur, moelle), évaluation gériatrique (G8) chez le sujet âgé, préservation de la fertilité, souhaits du patient.",
    CNEC, saisie=multiple("+Preuve histologique", "+Bilan d’extension pour le stade TNM", "+Indice de performance OMS", "+Évaluation des comorbidités", "Accord préalable du médecin-conseil", "Avis du pharmacien d’officine")))
C(Carte("tcan-rt-types", "294-02", "prises-en-charge", "Types de radiothérapie", "match", 1,
    "Associez chaque technique de radiothérapie à sa définition.",
    ["Curiethérapie → source radioactive au contact"],
    ["Externe", "Contact"],
    "Types de radiothérapie",
    "Radiothérapie externe (transcutanée) : faisceaux de photons X de haute énergie produits par un accélérateur linéaire, la plus utilisée (conformationnelle 3D, modulation d’intensité, stéréotaxique à fortes doses par fraction sur de petits volumes). Curiethérapie : sources radioactives scellées placées au contact ou à l’intérieur de la tumeur (col utérin, prostate, sein). Radiothérapie interne vectorisée : radio-isotope administré par voie générale (iode 131 dans le cancer thyroïdien). Protonthérapie : protons, intérêt chez l’enfant et près d’organes critiques.",
    SFRO, saisie=appariement(("Radiothérapie externe", "Accélérateur linéaire"), ("Curiethérapie", "Source radioactive au contact de la tumeur"), ("Radiothérapie interne vectorisée", "Isotope administré par voie générale"), ("Radiothérapie stéréotaxique", "Fortes doses sur un petit volume"))))
C(Carte("tcan-medicaments", "294-03", "medicaments", "Familles de traitements systémiques", "match", 1,
    "Associez chaque médicament à sa famille thérapeutique.",
    ["Pembrolizumab → immunothérapie"],
    ["Cible", "Système immunitaire"],
    "Thérapeutiques médicamenteuses",
    "Chimiothérapie cytotoxique : agit sur toutes les cellules en division (cisplatine, 5-FU, docétaxel, anthracyclines). Thérapies ciblées : agissent sur une anomalie moléculaire de la tumeur ou son environnement (anticorps monoclonaux comme le trastuzumab anti-HER2 et le bévacizumab anti-VEGF ; inhibiteurs de tyrosine kinase comme l’osimertinib anti-EGFR). Hormonothérapie : cancers hormonosensibles (tamoxifène, inhibiteurs de l’aromatase, analogues de la LH-RH). Immunothérapie : inhibiteurs de points de contrôle immunitaire (anti-PD-1 pembrolizumab, nivolumab ; anti-CTLA-4 ipilimumab).",
    CNEC, saisie=appariement(("Cisplatine", "Chimiothérapie cytotoxique"), ("Trastuzumab", "Thérapie ciblée"), ("Tamoxifène", "Hormonothérapie"), ("Pembrolizumab", "Immunothérapie"))))
C(Carte("tcan-rx-facteurs", "294-04", "mecanismes", "Facteurs de l’effet des rayons", "multi", 3,
    "Quels facteurs augmentent l’efficacité des rayonnements sur les cellules tumorales ?",
    ["Oxygénation, phase G2-M, fractionnement adapté"],
    ["Oxygène", "Cycle cellulaire"],
    "Facteurs influençant l’effet des rayons X",
    "Les rayonnements ionisants lèsent l’ADN (cassures double brin), directement ou via les radicaux libres de l’eau. Facteurs : oxygénation (l’oxygène fixe les lésions : les tumeurs hypoxiques sont radiorésistantes), phase du cycle (G2-M radiosensible, phase S tardive radiorésistante), capacité de réparation (meilleure dans les tissus sains, base du fractionnement), débit de dose, étalement (repopulation tumorale si traitement interrompu), radiosensibilité propre (lymphome, séminome très radiosensibles), association à une chimiothérapie radiosensibilisante (cisplatine, 5-FU).",
    SFRO, saisie=multiple("+Bonne oxygénation tumorale", "+Cellules en phase G2-M", "+Chimiothérapie radiosensibilisante", "+Respect de l’étalement prévu", "Hypoxie tumorale", "Interruption prolongée du traitement")))
C(Carte("tcan-rx-doses", "294-05", "seuils", "Doses de radiothérapie", "single", 3,
    "Fractionnement classique d’une radiothérapie externe curative ?",
    ["2 Gy par séance, 5 séances par semaine"],
    ["Gray", "Fractionnement"],
    "Doses d’efficacité et de tolérance",
    "Le gray (Gy) est l’unité de dose absorbée. Fractionnement classique : 1,8 à 2 Gy par séance, 5 séances par semaine. Doses curatives : 45-50 Gy pour une maladie microscopique (adjuvant), 60-70 Gy pour une tumeur macroscopique (carcinome épidermoïde), 30-40 Gy pour un lymphome. Organes à risque avec doses de tolérance : moelle épinière (≈ 45-50 Gy), rein (≈ 20 Gy), poumon (dose moyenne ≈ 20 Gy), cristallin (quelques Gy). L’hypofractionnement (doses par séance plus élevées) se développe (sein, prostate).",
    SFRO, saisie=unique("+2 Gy par séance, 5 séances par semaine", "20 Gy par séance, une fois par mois", "0,2 Gy par séance, 2 fois par jour", "10 Gy en une séance unique")))
C(Carte("tcan-rtiv", "294-06", "prises-en-charge", "Radiothérapie interne vectorisée", "truefalse", 3,
    "Radiothérapie interne vectorisée : vrai ou faux ?",
    ["Iode 131 dans le cancer différencié thyroïdien"],
    ["Vecteur", "Radioprotection"],
    "Radiothérapie interne vectorisée",
    "La radiothérapie interne vectorisée administre par voie générale (orale ou IV) un radionucléide, seul ou couplé à un vecteur qui le concentre dans les cellules cibles : iode 131 dans le cancer différencié de la thyroïde (après thyroïdectomie), lutétium 177 couplé à un analogue de la somatostatine (tumeurs neuroendocrines) ou au PSMA (cancer de la prostate), radium 223 (métastases osseuses). Contraintes : radioprotection (chambre protégée, élimination urinaire), contre-indiquée pendant la grossesse et l’allaitement.",
    SFRO, saisie=vrai_faux("V L’iode 131 traite le cancer différencié de la thyroïde | L’iode 131 traite le cancer anaplasique de la thyroïde", "V Le lutétium 177 peut être couplé au PSMA | Le lutétium 177 est couplé à la thyroglobuline", "V Elle est contre-indiquée pendant la grossesse | Elle est autorisée pendant la grossesse", "F Elle utilise un accélérateur linéaire | Elle utilise un radiopharmaceutique administré au patient", "F Elle n’impose pas de radioprotection | Elle impose des mesures de radioprotection")))
C(Carte("tcan-rx-toxicites", "294-07", "complications", "Effets radio-induits", "sort", 2,
    "Classez chaque toxicité : aiguë ou tardive ?",
    ["Radiodermite érythémateuse → aiguë"],
    ["Délai", "Fibrose"],
    "Effets secondaires radio-induits",
    "Toxicités aiguës (pendant et jusqu’à 3 mois après, tissus à renouvellement rapide, réversibles) : radiodermite, mucite, œsophagite, diarrhée, cystite, asthénie. Toxicités tardives (après 6 mois, tissus à renouvellement lent, souvent irréversibles) : fibrose, xérostomie, rectite radique, sténoses, ostéoradionécrose, hypothyroïdie, cardiopathie, cancers radio-induits (après plusieurs années), stérilité. Les effets ne concernent que les tissus situés dans le champ d’irradiation.",
    SFRO, saisie=tri("Aiguë", "Tardive",
        a=["Radiodermite érythémateuse", "Mucite", "Diarrhée pendant le traitement"],
        b=["Fibrose cutanée", "Xérostomie définitive", "Cancer radio-induit", "Rectite radique hémorragique"])))
C(Carte("tcan-chimio-general", "294-08", "medicaments", "Considérations générales sur la chimiothérapie", "truefalse", 2,
    "Chimiothérapie anticancéreuse : vrai ou faux ?",
    ["Index thérapeutique étroit, dose selon surface corporelle"],
    ["Surface corporelle", "Cycles"],
    "Considérations générales",
    "Les cytotoxiques ont un index thérapeutique étroit : doses calculées selon la surface corporelle (ou l’AUC pour le carboplatine), adaptées aux fonctions rénale et hépatique et aux toxicités. Administration en cycles (cures) espacés pour permettre la récupération des tissus sains (moelle), le plus souvent en polychimiothérapie (mécanismes et toxicités différents, limite des résistances), souvent par voie IV via une chambre implantable, en hôpital de jour, ou per os. Vérification de l’hémogramme avant chaque cure.",
    CNEC, saisie=vrai_faux("V Les doses se calculent selon la surface corporelle | Les doses sont fixes quel que soit le gabarit", "V Les cures sont espacées pour permettre la récupération médullaire | Les cures sont rapprochées sans délai de récupération", "V Un hémogramme précède chaque cure | L’hémogramme n’est fait qu’en fin de traitement", "F Une monochimiothérapie à dose maximale continue est la règle | Une polychimiothérapie par cures espacées est la règle", "F La fonction rénale n’intervient pas dans le choix des doses | La fonction rénale intervient dans le choix des doses")))
C(Carte("tcan-types-ttt", "294-09", "methodologie", "Types de traitement selon le moment", "match", 1,
    "Associez chaque type de traitement à sa définition.",
    ["Néoadjuvant → avant le traitement local"],
    ["Avant", "Après"],
    "Définitions des traitements",
    "Traitement néoadjuvant (ou d’induction) : avant le traitement locorégional (chirurgie), pour réduire la taille tumorale et permettre une chirurgie conservatrice, et tester la chimiosensibilité. Adjuvant : après le traitement local à visée curative, pour éradiquer la maladie micrométastatique et réduire le risque de rechute. Concomitant : chimiothérapie et radiothérapie simultanées (radiosensibilisation). Palliatif : situation métastatique incurable, pour prolonger la vie et contrôler les symptômes. Curatif : intention de guérison. Entretien : après une réponse, pour la maintenir.",
    CNEC, saisie=appariement(("Néoadjuvant", "Avant la chirurgie pour réduire la tumeur"), ("Adjuvant", "Après la chirurgie pour réduire le risque de rechute"), ("Concomitant", "Chimiothérapie pendant la radiothérapie"), ("Palliatif", "Maladie métastatique incurable"))))
C(Carte("tcan-initiation", "294-10", "prises-en-charge", "Initier un traitement systémique", "multi", 2,
    "Quelles mesures précèdent la première cure de chimiothérapie ?",
    ["RCP, consentement, chambre implantable, bilan, fertilité"],
    ["Bilan pré-thérapeutique", "Projet parental"],
    "Mesures d’initiation",
    "Avant de débuter : décision en RCP et programme personnalisé de soins remis au patient, information et consentement, pose d’une chambre à cathéter implantable si traitement IV prolongé, bilan pré-thérapeutique (hémogramme, fonctions rénale et hépatique, échographie cardiaque avant anthracyclines ou trastuzumab, audiogramme selon le cas, sérologies VHB avant rituximab ou immunosuppression), soins dentaires, préservation de la fertilité (autoconservation de sperme ou d’ovocytes), contraception, mise à jour vaccinale (vaccins vivants contre-indiqués ensuite), demande d’ALD.",
    INCA, saisie=multiple("+Décision en RCP", "+Échographie cardiaque avant anthracyclines", "+Préservation de la fertilité", "+Pose d’une chambre implantable", "Vaccination par le vaccin vivant contre la fièvre jaune après la cure", "Arrêt de l’alimentation")))
C(Carte("tcan-mecanismes", "294-11", "mecanismes", "Mécanismes d’action des cytotoxiques", "match", 3,
    "Associez chaque famille de chimiothérapie à son mécanisme.",
    ["Taxanes → stabilisation des microtubules"],
    ["ADN", "Fuseau"],
    "Mécanismes d’action",
    "Alkylants (cyclophosphamide) et sels de platine (cisplatine, oxaliplatine) : liaisons covalentes avec l’ADN (adduits, pontages). Antimétabolites (5-FU, méthotrexate, gemcitabine) : inhibent la synthèse des bases nucléiques. Inhibiteurs de topo-isomérases : I (irinotécan), II (anthracyclines, étoposide). Poisons du fuseau : vinca-alcaloïdes (vincristine : inhibition de la polymérisation des microtubules) et taxanes (paclitaxel, docétaxel : stabilisation des microtubules).",
    CNEC, saisie=appariement(("Sels de platine", "Adduits et pontages de l’ADN"), ("5-fluorouracile", "Antimétabolite"), ("Anthracyclines", "Inhibition de la topo-isomérase II"), ("Taxanes", "Stabilisation des microtubules"))))
C(Carte("tcan-complications", "294-12", "complications", "Complications des traitements médicamenteux", "multi", 1,
    "Quelles complications des traitements anticancéreux sont des urgences ?",
    ["Neutropénie fébrile, lyse tumorale, extravasation"],
    ["Fièvre", "Urgence"],
    "Complications",
    "Complications urgentes : neutropénie fébrile (antibiothérapie probabiliste en urgence dans l’heure), syndrome de lyse tumorale, extravasation d’un vésicant (anthracyclines), réaction d’hypersensibilité à la perfusion (taxanes, sels de platine, anticorps), mucite ou diarrhée sévère avec déshydratation (irinotécan, 5-FU, surtout en cas de déficit en DPD), toxicités immunologiques sévères des immunothérapies (colite, pneumopathie, hépatite, endocrinopathies), thrombose sur chambre implantable, hypercalcémie.",
    CNEC, saisie=multiple("+Neutropénie fébrile", "+Syndrome de lyse tumorale", "+Extravasation d’une anthracycline", "+Diarrhée sévère sous irinotécan", "Alopécie", "Nausées modérées")))
C(Carte("tcan-chimio-ei", "294-13", "complications", "Toxicités spécifiques des cytotoxiques", "match", 2,
    "Associez chaque cytotoxique à sa toxicité spécifique.",
    ["Anthracyclines → cardiotoxicité"],
    ["Dose cumulée", "Neuropathie"],
    "Effets secondaires des chimiothérapies",
    "Effets communs : myélotoxicité (nadir vers J10-J14), nausées-vomissements, mucite, alopécie, asthénie, stérilité. Toxicités spécifiques : anthracyclines, cardiotoxicité dose-cumulée (FEVG avant et pendant) ; cisplatine, néphrotoxicité, ototoxicité, neuropathie, fort potentiel émétisant (hyperhydratation) ; oxaliplatine, neuropathie aggravée par le froid ; taxanes, neuropathie et hypersensibilité ; vincristine, neuropathie, constipation ; 5-FU, diarrhée, syndrome main-pied, cardiotoxicité (vasospasme), toxicité grave si déficit en DPD (phénotypage obligatoire) ; méthotrexate, mucite, toxicité rénale et hépatique ; bléomycine, fibrose pulmonaire ; cyclophosphamide, cystite hémorragique.",
    CNEC, saisie=appariement(("Anthracyclines", "Insuffisance cardiaque dose-cumulée"), ("Cisplatine", "Néphrotoxicité et ototoxicité"), ("Bléomycine", "Fibrose pulmonaire"), ("Cyclophosphamide", "Cystite hémorragique"), ("Oxaliplatine", "Neuropathie déclenchée par le froid"))))
C(Carte("tcan-lyse", "294-14", "biologie", "Syndrome de lyse tumorale", "multi", 2,
    "Quelles anomalies biologiques caractérisent un syndrome de lyse tumorale ?",
    ["Hyperkaliémie, hyperphosphorémie, hypocalcémie, hyperuricémie"],
    ["Potassium", "Rasburicase"],
    "Syndrome de lyse tumorale",
    "Le syndrome de lyse tumorale résulte de la destruction massive de cellules tumorales, spontanée ou à l’initiation du traitement, dans les tumeurs à prolifération rapide et à forte masse (lymphome de Burkitt, leucémies aiguës hyperleucocytaires, LAL). Biologie : hyperkaliémie (risque de trouble du rythme), hyperphosphorémie, hypocalcémie secondaire, hyperuricémie, élévation des LDH, insuffisance rénale aiguë (précipitation d’urates et de phosphates de calcium). Prévention : hyperhydratation, rasburicase (ou allopurinol si risque faible), surveillance biologique rapprochée ; dialyse si besoin.",
    CNEC, saisie=multiple("+Hyperkaliémie", "+Hyperphosphorémie", "+Hypocalcémie", "+Hyperuricémie", "Hypercalcémie", "Hypophosphorémie")))
C(Carte("tcan-ciblees", "294-15", "medicaments", "Thérapies ciblées", "sort", 2,
    "Classez chaque thérapie ciblée : anticorps monoclonal ou inhibiteur de tyrosine kinase ?",
    ["Suffixe -mab → anticorps monoclonal"],
    ["-mab", "-nib"],
    "Classes de thérapies ciblées",
    "Les thérapies ciblées agissent sur une anomalie moléculaire de la cellule tumorale ou de son environnement. Anticorps monoclonaux (suffixe -mab, IV ou SC, cible extracellulaire) : trastuzumab (HER2), cétuximab (EGFR, colon RAS sauvage), bévacizumab (VEGF, anti-angiogénique), rituximab (CD20). Petites molécules inhibitrices de kinases (suffixe -nib, per os, cible intracellulaire) : imatinib (BCR-ABL), osimertinib (EGFR muté), crizotinib (ALK), vémurafénib (BRAF), sunitinib (anti-angiogénique). Leur prescription repose souvent sur un test moléculaire préalable (théranostique).",
    CNEC, saisie=tri("Anticorps monoclonal", "Inhibiteur de tyrosine kinase",
        a=["Trastuzumab", "Bévacizumab", "Cétuximab"],
        b=["Imatinib", "Osimertinib", "Sunitinib"])))
C(Carte("tcan-hormono", "294-16", "medicaments", "Principes de l’hormonothérapie", "match", 2,
    "Associez chaque hormonothérapie à son mécanisme d’action.",
    ["Tamoxifène → modulateur sélectif du récepteur aux estrogènes"],
    ["Récepteur", "Aromatase"],
    "Hormonothérapie",
    "Cancers hormonosensibles (sein avec récepteurs hormonaux, prostate). Sein : tamoxifène (modulateur sélectif du récepteur aux estrogènes, antagoniste sur le sein, risque thromboembolique et de cancer de l’endomètre), inhibiteurs de l’aromatase chez la femme ménopausée (létrozole, anastrozole : arthralgies, ostéoporose), agonistes de la LH-RH (suppression ovarienne). Prostate : agonistes ou antagonistes de la LH-RH (castration chimique : bouffées de chaleur, ostéoporose, syndrome métabolique), anti-androgènes de nouvelle génération (enzalutamide), inhibiteur de la synthèse des androgènes (abiratérone).",
    CNEC, saisie=appariement(("Tamoxifène", "Modulateur du récepteur aux estrogènes"), ("Létrozole", "Inhibition de l’aromatase"), ("Leuproréline", "Agoniste de la LH-RH"), ("Abiratérone", "Inhibition de la synthèse des androgènes"))))
C(Carte("tcan-immuno", "294-17", "medicaments", "Immunothérapie par inhibiteurs de points de contrôle", "truefalse", 2,
    "Inhibiteurs de points de contrôle immunitaire : vrai ou faux ?",
    ["Réactivent les lymphocytes T, toxicités auto-immunes"],
    ["PD-1", "Auto-immunité"],
    "Immunothérapie",
    "Les inhibiteurs de points de contrôle (anti-PD-1 : nivolumab, pembrolizumab ; anti-PD-L1 : atézolizumab ; anti-CTLA-4 : ipilimumab) lèvent les freins physiologiques de l’activation des lymphocytes T, qui peuvent alors détruire les cellules tumorales (mélanome, cancer bronchique, rein, ORL…). Leurs effets indésirables sont immunologiques (auto-immuns), pouvant toucher tous les organes : colite, hépatite, pneumopathie, thyroïdite, hypophysite, diabète insulinodépendant, myocardite. Traitement des formes sévères : corticoïdes et suspension. Réponses parfois prolongées.",
    CNEC, saisie=vrai_faux("V Ils réactivent les lymphocytes T antitumoraux | Ils inhibent les lymphocytes T antitumoraux", "V Ils peuvent provoquer une thyroïdite | Ils ne provoquent pas de thyroïdite", "V Une colite sévère se traite par corticoïdes | Une colite sévère se traite par lopéramide", "F Ils agissent directement sur l’ADN tumoral | Ils agissent sur le système immunitaire, pas sur l’ADN tumoral", "F Leur toxicité principale est la myélosuppression | Leur toxicité principale est auto-immune")))
C(Carte("tcan-rcp", "294-18", "prises-en-charge", "Réunion de concertation pluridisciplinaire", "truefalse", 1,
    "Décision thérapeutique en cancérologie : vrai ou faux ?",
    ["Tout dossier passe en RCP, PPS remis"],
    ["Quorum", "Annonce"],
    "Décision en RCP",
    "Tout nouveau cas de cancer doit être présenté en réunion de concertation pluridisciplinaire (RCP) avant le traitement (ou après en cas d’urgence), avec au moins trois spécialités (chirurgien, oncologue médical, radiothérapeute, radiologue, pathologiste…). L’avis, fondé sur les référentiels, est tracé dans le dossier ; la décision finale est prise avec le patient lors de la consultation d’annonce, puis formalisée dans le programme personnalisé de soins (PPS) remis au patient. Le dossier est rediscuté en cas de changement de stratégie. Le dispositif d’annonce comprend un temps d’accompagnement soignant.",
    INCA, saisie=vrai_faux("V Tout nouveau cas est présenté en RCP | Seuls les cas complexes sont présentés en RCP", "V Au moins trois spécialités sont représentées | Un spécialiste suffit", "V Un programme personnalisé de soins est remis au patient | Le patient ne reçoit pas de document", "F L’avis de RCP s’impose au patient sans discussion | Le patient peut discuter et refuser l’avis de RCP", "F La RCP est réservée aux cancers métastatiques | La RCP concerne tous les stades")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "tcan-bilan": "lot-294-01",
    "tcan-rt-types": "lot-294-02",
    "tcan-rx-facteurs": "lot-294-04",
    "tcan-rx-doses": "lot-294-05",
    "tcan-rtiv": "lot-294-06",
    "tcan-rx-toxicites": "lot-294-07",
    "tcan-chimio-general": "lot-294-08",
    "tcan-types-ttt": "lot-294-09",
    "tcan-initiation": "lot-294-10",
    "tcan-mecanismes": "lot-294-11",
    "tcan-complications": "lot-294-12",
    "tcan-chimio-ei": "lot-294-13",
    "tcan-lyse": "lot-294-14",
    "tcan-ciblees": "lot-294-15",
    "tcan-hormono": "lot-294-16",
    "tcan-immuno": "lot-294-17",
    "tcan-rcp": "lot-294-18"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("tcan-v-rcp", "294-18", "sante-publique", "Décision thérapeutique en cancérologie", "single", 5,
    "Document remis au patient après la RCP, détaillant son traitement prévu ?",
    ["Programme personnalisé de soins"],
    ["Annonce", "Calendrier", "Plan cancer"],
    "Remis au patient",
    "Tout dossier de cancer est discuté en réunion de concertation pluridisciplinaire (au moins 3 spécialités), qui propose un traitement selon les référentiels. La proposition est expliquée au patient lors de la consultation d’annonce et formalisée dans le programme personnalisé de soins (PPS), remis au patient.",
    INCA, saisie=unique("+Programme personnalisé de soins", "Plan d’accompagnement personnalisé", "Projet d’accueil individualisé", "Directives anticipées")))
C(Carte("tcan-w-rcp", "294-18", "sante-publique", "Décision thérapeutique en cancérologie", "single", 6,
    "RCP de cancérologie : nombre minimal de spécialités différentes représentées ?",
    ["Trois"],
    ["Quorum", "Pluridisciplinaire", "Spécialistes"],
    "Composition",
    "RCP : au moins trois spécialités différentes (dont chirurgie, oncologie médicale ou radiothérapie, radiologie ou anatomopathologie) ; proposition tracée dans le dossier puis présentée au patient (PPS).",
    INCA, saisie=unique("+Trois", "Une", "Deux", "Quatre")))
C(Carte("tcan-w-rt", "294-02", "prises-en-charge", "Types de radiothérapie", "single", 6,
    "Radiothérapie où la source est placée au contact ou dans la tumeur ?",
    ["Curiethérapie"],
    ["Source scellée", "Col utérin", "Prostate"],
    "Contact",
    "Radiothérapie externe (faisceaux d’un accélérateur), curiethérapie (sources radioactives au contact : col utérin, prostate, sein), radiothérapie interne vectorisée (iode 131, lutétium).",
    SFRO, saisie=unique("+Curiethérapie", "Radiothérapie externe", "Protonthérapie", "Radiothérapie stéréotaxique extracrânienne")))
C(Carte("tcan-w-ici", "294-03", "medicaments", "Thérapeutiques des cancers", "single", 6,
    "Anticorps anti-PD-1 : classe thérapeutique ?",
    ["Immunothérapie"],
    ["Points de contrôle", "Lymphocytes T", "Pembrolizumab"],
    "Mécanisme",
    "Inhibiteurs de points de contrôle immunitaire (anti-PD-1, anti-PD-L1, anti-CTLA-4) : immunothérapie levant le frein des lymphocytes T ; toxicités auto-immunes (colite, thyroïdite, pneumopathie, hépatite, hypophysite).",
    CNEC, saisie=unique("+Immunothérapie", "Chimiothérapie", "Hormonothérapie", "Inhibiteur de tyrosine kinase oral")))
C(Carte("tcan-w-comp", "294-12", "complications", "Complications des traitements des cancers", "single", 6,
    "Fièvre à J10 d’une chimiothérapie : complication à éliminer en urgence ?",
    ["Neutropénie fébrile"],
    ["Nadir", "PNN", "Antibiotique"],
    "Toxicité hématologique",
    "Neutropénie fébrile : nadir 7 à 15 jours après la cure ; NFS en urgence, hémocultures, antibiothérapie probabiliste dans l’heure si PNN < 0,5 G/L. Autres toxicités : mucite, nausées, cardiotoxicité, neuropathie.",
    CNEC, saisie=unique("+Neutropénie fébrile", "Syndrome de lyse tumorale", "Mucite", "Cardiotoxicité des anthracyclines")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("tcan-j-th1", "294-03", "medicaments", "Trastuzumab", "single", 4,
    "Trastuzumab : cible thérapeutique ?",
    ["HER2"],
    ["Anticorps", "Sein", "Récepteur"],
    "Cible",
    "Thérapeutiques spécifiques : chimiothérapie cytotoxique, hormonothérapie (tamoxifène, anti-aromatases, analogues de la LH-RH), thérapies ciblées (anticorps monoclonaux comme le trastuzumab anti-HER2 ou le bévacizumab anti-VEGF ; inhibiteurs de tyrosine kinase comme l’osimertinib anti-EGFR), immunothérapie (anti-PD-1, anti-PD-L1, anti-CTLA-4).",
    INCA, saisie=unique("+HER2", "EGFR", "VEGF", "PD-1")))
C(Carte("tcan-j-th2", "294-03", "complications", "Trastuzumab : cœur", "single", 5,
    "Trastuzumab : toxicité justifiant une surveillance échocardiographique ?",
    ["Dysfonction ventriculaire gauche"],
    ["FEVG", "Cardiaque", "Surveillance"],
    "Toxicité",
    "Le trastuzumab expose à une dysfonction ventriculaire gauche, surveillée par échocardiographie (FEVG) pendant le traitement.",
    CNEC, saisie=unique("+Dysfonction ventriculaire gauche", "Fibrose pulmonaire", "Neuropathie périphérique", "Cystite hémorragique sous ifosfamide")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("tcan-e-rte1", "294-02", "mecanismes", "Radiothérapie externe", "single", 4,
    "Radiothérapie externe : rayonnement produit par l’accélérateur linéaire ?",
    ["Photons X de haute énergie"],
    ["Faisceaux", "Séances", "Fractionnement"],
    "Rayonnement",
    "Radiothérapie externe : faisceaux de photons X de haute énergie produits par un accélérateur linéaire ; curiethérapie : source au contact ; radiothérapie métabolique : iode 131 dans le cancer thyroïdien ; stéréotaxie : haute précision près d’organes critiques.",
    SFRO, saisie=unique("+Photons X de haute énergie", "Rayons ultraviolets", "Ondes radio", "Ultrasons")))
C(Carte("tcan-e-rti1", "294-02", "medicaments", "Radiothérapie métabolique", "single", 4,
    "Cancer thyroïdien différencié après thyroïdectomie : radiothérapie métabolique ?",
    ["Iode 131"],
    ["Vectorisée", "Captation", "Reliquat"],
    "Isotope",
    "La radiothérapie interne vectorisée (métabolique) utilise l’iode 131 dans le cancer thyroïdien différencié.",
    SFRO, saisie=unique("+Iode 131", "Technétium 99m", "Fluor 18", "Césium 137")))
C(Carte("tcan-e-nadir1", "294-12", "seuils", "Nadir de chimiothérapie", "single", 4,
    "Chimiothérapie : délai habituel du nadir des neutrophiles ?",
    ["7 à 15 jours"],
    ["Après la cure", "Neutropénie", "Fièvre"],
    "Délai",
    "Le nadir survient 7 à 15 jours après la cure ; neutropénie fébrile : antibiothérapie probabiliste dans l’heure si PNN < 0,5 G/L ; autres complications : lyse tumorale, extravasation, réaction d’hypersensibilité à la perfusion.",
    CNEC, saisie=unique("+7 à 15 jours", "1 à 2 heures", "2 mois", "6 mois")))
C(Carte("tcan-e-hs1", "294-12", "complications", "Réaction à la perfusion", "single", 4,
    "Rougeur, dyspnée et hypotension pendant la perfusion d’un taxane : complication ?",
    ["Hypersensibilité"],
    ["Perfusion", "Immédiate", "Prémédication"],
    "Complication",
    "Les réactions d’hypersensibilité à la perfusion (taxanes, sels de platine, anticorps) imposent l’arrêt de la perfusion et un traitement adapté.",
    CNEC, saisie=unique("+Hypersensibilité", "Lyse tumorale", "Extravasation", "Neutropénie fébrile")))
C(Carte("tcan-e-ann1", "294-18", "prises-en-charge", "Décision finale", "single", 4,
    "Proposition de la RCP : où la décision finale est-elle prise ?",
    ["Consultation d’annonce"],
    ["Patient", "Médecin", "Accord"],
    "Lieu",
    "La RCP émet une proposition ; la décision finale est prise avec le patient lors de la consultation d’annonce ; le dispositif d’annonce comprend un temps d’accompagnement soignant ; le dossier est rediscuté en cas de changement de stratégie.",
    INCA, saisie=unique("+Consultation d’annonce", "Réunion de service", "Comité d’éthique", "Visite de sortie")))
C(Carte("tcan-e-ann2", "294-18", "prises-en-charge", "Dispositif d’annonce", "single", 4,
    "Dispositif d’annonce : temps succédant à la consultation médicale ?",
    ["Accompagnement soignant"],
    ["Infirmier", "Écoute", "Plan cancer"],
    "Temps",
    "Dispositif d’annonce : temps médical, temps d’accompagnement soignant (infirmier), accès aux soins de support, articulation avec le médecin traitant.",
    INCA, saisie=unique("+Accompagnement soignant", "Expertise juridique", "Bilan d’imagerie", "Hospitalisation")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("tcan-n-lys1", "294-14", "complications", "Syndrome de lyse tumorale", "multiple", 5,
    "Syndrome de lyse : anomalies biologiques ?",
    ["Hyperkaliémie", "Hyperphosphatémie", "Hyperuricémie", "Hypocalcémie"],
    ["Destruction", "Cellules"],
    "Biologie",
    "Le syndrome de lyse tumorale résulte de la destruction massive de cellules tumorales, dans les tumeurs à prolifération rapide (lymphome de Burkitt, leucémies aiguës hyperleucocytaires) : hyperkaliémie (risque de trouble du rythme), hyperphosphatémie, hyperuricémie, hypocalcémie, insuffisance rénale. Prévention : hydratation, rasburicase ou allopurinol si risque faible, surveillance biologique rapprochée.",
    CNEC, saisie=multiple("+Hyperkaliémie", "+Hyperphosphatémie", "+Hyperuricémie", "+Hypocalcémie", "Hypokaliémie", "Hyponatrémie")))
C(Carte("tcan-n-lys2", "294-14", "medicaments", "Prévention de la lyse", "single", 5,
    "Lyse tumorale à haut risque : hypo-uricémiant ?",
    ["Rasburicase"],
    ["Urate oxydase", "Haut risque"],
    "Molécule",
    "Haut risque de lyse : hydratation et rasburicase (urate oxydase) ; risque faible : allopurinol ; surveillance biologique rapprochée.",
    CNEC, saisie=unique("+Rasburicase", "Colchicine", "Furosémide", "Probénécide")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("tcan-r-bil1", "294-01", "prises-en-charge", "Avant traitement d’un cancer", "multiple", 4,
    "Avant tout traitement d’un cancer : étapes ?",
    ["Preuve histologique", "Bilan d’extension", "Fonctions d’organes", "Préservation de la fertilité"],
    ["RCP", "Moléculaire"],
    "Bilans",
    "Preuve histologique, sauf rares exceptions, avec caractéristiques moléculaires utiles aux thérapies ciblées ; bilan d’extension locorégional et à distance adapté au cancer ; bilan pré-thérapeutique (état général, fonctions d’organes, comorbidités) ; préservation de la fertilité ; RCP puis consultation d’annonce.",
    INCA, saisie=multiple("+Preuve histologique", "+Bilan d’extension", "+Fonctions d’organes", "+Préservation de la fertilité", "Marqueurs tumoraux pour le diagnostic", "TEP pour chaque patient")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("tcan-t-ini1", "294-10", "prises-en-charge", "Avant un traitement systémique", "multiple", 4,
    "Avant une chimiothérapie : mesures ?",
    ["Chambre implantable", "Soins dentaires", "Sérologie VHB", "Bilan rénal et hépatique"],
    ["Programme personnalisé", "Vaccins vivants"],
    "Initiation",
    "Mesures d’initiation : programme personnalisé de soins remis au patient, consultation d’annonce, pose d’une chambre à cathéter implantable si traitement IV prolongé, bilan des fonctions rénale, hépatique et cardiaque, sérologies VHB avant rituximab, soins dentaires, mise à jour vaccinale (vaccins vivants contre-indiqués ensuite), préservation de la fertilité.",
    INCA, saisie=multiple("+Chambre implantable", "+Soins dentaires", "+Sérologie VHB", "+Bilan rénal et hépatique", "Vaccin vivant pendant la chimiothérapie", "Arrêt de l’activité physique")))
C(Carte("tcan-t-ini2", "294-10", "sante-publique", "Programme personnalisé de soins", "single", 3,
    "Document remis au patient au début du traitement ?",
    ["Programme personnalisé de soins"],
    ["Annonce", "RCP"],
    "Initiation",
    "Le programme personnalisé de soins (PPS), issu de la RCP, est remis au patient lors du dispositif d’annonce.",
    INCA, saisie=unique("+Programme personnalisé de soins", "Directives anticipées", "Protocole de soins d’affection de longue durée", "Ordonnance bizone")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("tcan-i-chi1", "294-11", "medicaments", "Chimiothérapie : mécanismes", "match", 4,
    "Famille de chimiothérapie et mécanisme : appariez.",
    ["Appariement"],
    ["ADN", "Mitose"],
    "Mécanismes",
    "Alkylants (cyclophosphamide) et sels de platine : liaisons covalentes avec l’ADN. Antimétabolites (5-FU, méthotrexate) : inhibent la synthèse des bases nucléiques. Poisons du fuseau (vinca-alcaloïdes, taxanes) : bloquent la mitose. Inhibiteurs de topo-isomérases (anthracyclines, irinotécan).",
    INCA, saisie=appariement(("Cyclophosphamide", "Liaison covalente à l’ADN"), ("Méthotrexate", "Synthèse des bases bloquée"), ("Vincristine", "Poison du fuseau"), ("Irinotécan", "Inhibiteur de topo-isomérase"))))
C(Carte("tcan-i-tci1", "294-15", "medicaments", "Thérapies ciblées : principes", "match", 5,
    "Thérapie ciblée et cible : appariez.",
    ["Appariement"],
    ["Moléculaire", "Test"],
    "Cibles",
    "Les thérapies ciblées agissent sur une anomalie moléculaire de la cellule tumorale ; leur prescription repose souvent sur un test moléculaire préalable. Anticorps (cible extracellulaire) : trastuzumab (HER2), cétuximab (EGFR, côlon RAS sauvage), bévacizumab (VEGF, anti-angiogénique). Inhibiteurs de tyrosine kinase (cible intracellulaire) : imatinib, osimertinib (EGFR muté).",
    INCA, saisie=appariement(("Trastuzumab", "HER2"), ("Cétuximab", "EGFR, côlon RAS sauvage"), ("Bévacizumab", "VEGF"), ("Imatinib", "BCR-ABL"))))
C(Carte("tcan-i-tci2", "294-15", "medicaments", "Cétuximab : prérequis", "unique", 5,
    "Cancer colorectal métastatique : prérequis au cétuximab ?",
    ["Statut RAS sauvage"],
    ["Test moléculaire", "EGFR"],
    "Prérequis",
    "Les anti-EGFR (cétuximab, panitumumab) ne sont efficaces qu’en l’absence de mutation RAS (KRAS, NRAS) : test moléculaire préalable obligatoire.",
    INCA, saisie=unique("+Statut RAS sauvage", "Mutation BRAF", "Surexpression HER2", "Instabilité microsatellitaire")))
C(Carte("tcan-i-tox1", "294-13", "complications", "Toxicités spécifiques", "match", 5,
    "Chimiothérapie et toxicité spécifique : appariez.",
    ["Appariement"],
    ["Organe", "Spécifique"],
    "Toxicités",
    "Effets communs : nausées-vomissements, alopécie, myélosuppression, mucite. Toxicités spécifiques : anthracyclines (cardiotoxicité), cisplatine (néphrotoxicité, fort potentiel émétisant, ototoxicité), oxaliplatine (neuropathie au froid), capécitabine (syndrome main-pied), 5-FU (toxicité grave si déficit en DPD), bléomycine (fibrose pulmonaire).",
    INCA, saisie=appariement(("Doxorubicine", "Cardiotoxicité"), ("Cisplatine", "Néphrotoxicité"), ("Capécitabine", "Syndrome main-pied"), ("Bléomycine", "Fibrose pulmonaire"), ("Oxaliplatine", "Neuropathie au froid"))))
C(Carte("tcan-i-tox2", "294-13", "biologie", "DPD et fluoropyrimidines", "unique", 5,
    "Avant 5-FU ou capécitabine : dosage obligatoire ?",
    ["Uracilémie"],
    ["DPD", "Toxicité grave"],
    "Dépistage",
    "Un déficit en dihydropyrimidine déshydrogénase (DPD) expose à une toxicité grave, voire mortelle, des fluoropyrimidines : dosage de l’uracilémie obligatoire avant traitement.",
    INCA, saisie=unique("+Uracilémie", "Troponine", "Clairance de la créatinine isolée", "Bilirubine")))
C(Carte("tcan-i-rx1", "294-05", "seuils", "Radiothérapie : doses", "match", 5,
    "Situation et dose de radiothérapie : appariez.",
    ["Appariement"],
    ["Gray", "Fractionnement"],
    "Doses",
    "Le gray (Gy) est l’unité de dose absorbée. Maladie microscopique (adjuvant) : 45-50 Gy. Tumeur macroscopique (carcinome) : 60-70 Gy. Lymphome : 30-40 Gy. Organes à risque avec doses de tolérance : moelle ≈ 45-50 Gy, poumon (dose moyenne ≈ 20 Gy), cœur, rein.",
    SFRO, saisie=appariement(("Maladie microscopique", "45 à 50 Gy"), ("Tumeur macroscopique", "60 à 70 Gy"), ("Lymphome", "30 à 40 Gy"), ("Poumon, dose moyenne", "Environ 20 Gy"))))
C(Carte("tcan-i-rx2", "294-05", "seuils", "Gray", "unique", 3,
    "Unité de dose absorbée en radiothérapie ?",
    ["Gray"],
    ["Joule", "Kilogramme"],
    "Unité",
    "Le gray (Gy) est l’unité de dose absorbée : 1 Gy = 1 joule par kilogramme. Le sievert mesure la dose efficace (radioprotection).",
    SFRO, saisie=unique("+Gray", "Sievert", "Becquerel", "Curie")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("tcan-l-def1", "294-09", "prises-en-charge", "Types de traitement anticancéreux", "match", 3,
    "Type de traitement et objectif : appariez.",
    ["Appariement"],
    ["Stratégie", "Oncologie"],
    "Définitions",
    "Néoadjuvant (ou d’induction) : avant le traitement local, pour réduire la taille tumorale et permettre une chirurgie conservatrice. Adjuvant : après le traitement local, pour éradiquer la maladie micrométastatique. Curatif : intention de guérison. Palliatif : contrôler les symptômes et la maladie.",
    INCA, saisie=appariement(("Néoadjuvant", "Réduire la tumeur avant chirurgie"), ("Adjuvant", "Maladie micrométastatique"), ("Palliatif", "Contrôler les symptômes"))))
C(Carte("tcan-l-rx1", "294-04", "mecanismes", "Radiobiologie", "truefalse", 4,
    "Effets des rayons X : vrai ou faux ?",
    ["Évaluer"],
    ["Radiothérapie", "ADN"],
    "Facteurs",
    "Les rayonnements ionisants lèsent l’ADN (cassures double brin létales) ; l’oxygène fixe les lésions : les tumeurs hypoxiques sont radiorésistantes. Sensibilité variable selon le cycle (phase G2-M radiosensible, phase S tardive radiorésistante). L’étalement compte : repopulation tumorale si traitement interrompu.",
    SFRO, saisie=vrai_faux("V Tumeurs hypoxiques radiorésistantes | Tumeurs hypoxiques radiosensibles", "V Phase S tardive radiorésistante | Phase S tardive la plus sensible", "V Interruption : repopulation tumorale | Interruption sans conséquence")))
C(Carte("tcan-l-tox1", "294-07", "complications", "Toxicités de la radiothérapie", "match", 3,
    "Toxicité et caractéristique : appariez.",
    ["Appariement"],
    ["Radiothérapie", "Délai"],
    "Toxicités",
    "Les effets ne concernent que les tissus situés dans le champ d’irradiation. Toxicités aiguës (jusqu’à 3 mois après) : tissus à renouvellement rapide (peau, muqueuses), réversibles. Toxicités tardives (après plusieurs mois ou années) : fibrose, sténoses, souvent irréversibles. Cancers radio-induits après plusieurs années.",
    SFRO, saisie=appariement(("Aiguë", "Jusqu’à 3 mois, réversible"), ("Tardive", "Fibrose, irréversible"), ("Radio-induite", "Cancer après plusieurs années"))))
C(Carte("tcan-l-imm1", "294-17", "medicaments", "Inhibiteurs de points de contrôle", "truefalse", 3,
    "Anti-PD-1 et anti-CTLA-4 : principe et toxicité, vrai ou faux ?",
    ["Évaluer"],
    ["Lymphocytes", "Tolérance"],
    "Principes",
    "Les inhibiteurs de points de contrôle (anti-PD-1, anti-PD-L1, anti-CTLA-4) lèvent les freins physiologiques de l’activation des lymphocytes T, qui peuvent alors détruire les cellules tumorales. Leurs effets indésirables sont immunologiques (auto-immuns), pouvant toucher tous les organes (colite, thyroïdite, hypophysite, pneumopathie, hépatite).",
    CNEC, saisie=vrai_faux("V Activent les lymphocytes T | Inhibent les lymphocytes T", "V Effets indésirables auto-immuns | Effets indésirables surtout hématologiques", "V Cible les lymphocytes plutôt que la tumeur | Cible directement l’ADN tumoral")))
C(Carte("tcan-l-hor1", "294-16", "medicaments", "Hormonothérapie", "match", 4,
    "Hormonothérapie et caractéristique : appariez.",
    ["Appariement"],
    ["Hormonosensible", "Récepteurs"],
    "Principes",
    "Cancers hormonosensibles (sein RH+, prostate). Tamoxifène : antagoniste sur le sein, agoniste partiel sur l’endomètre (risque de cancer de l’endomètre) et risque thromboembolique. Anti-aromatases : chez la femme ménopausée (ostéoporose, arthralgies) ou avec suppression ovarienne. Prostate : agonistes ou antagonistes de la LH-RH, anti-androgènes de nouvelle génération.",
    INCA, saisie=appariement(("Tamoxifène", "Risque de cancer de l’endomètre"), ("Anti-aromatase", "Femme ménopausée"), ("Enzalutamide", "Anti-androgène nouvelle génération"), ("Analogue de la LH-RH", "Suppression ovarienne ou testiculaire"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("tcan-a-chi1", "294-08", "medicaments", "Principes de chimiothérapie", "truefalse", 3,
    "Chimiothérapie antitumorale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cycles", "Dose"],
    "Principes",
    "Administration en cycles (récupération des tissus sains), souvent IV via une chambre implantable ; associations de mécanismes et de toxicités différents pour limiter les résistances ; dose selon la surface corporelle ou l’AUC pour le carboplatine, adaptée aux fonctions rénale et hépatique.",
    CNEC, saisie=vrai_faux("V Carboplatine dosé selon l’AUC | Carboplatine dosé selon le poids", "V Associations de toxicités différentes | Associations de toxicités identiques", "V Cycles pour laisser récupérer les tissus sains | Perfusion continue sans pause habituelle")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("tcan-c-cib1", "294-03", "medicaments", "Classes de traitements anticancéreux", "match", 3,
    "Traitement anticancéreux et cible : appariez.",
    ["Appariement"],
    ["Oncologie", "Cible"],
    "Classes",
    "Thérapies ciblées : agissent sur une anomalie moléculaire de la tumeur, anticorps monoclonaux (trastuzumab anti-HER2) ou inhibiteurs de tyrosine kinase (osimertinib anti-EGFR). Immunothérapie : inhibiteurs de points de contrôle immunitaire (anti-PD-1 pembrolizumab, anti-CTLA-4 ipilimumab) levant le frein des lymphocytes T. Hormonothérapie : tamoxifène, anti-aromatases.",
    CNEC, saisie=appariement(("Trastuzumab", "HER2"), ("Osimertinib", "EGFR muté"), ("Pembrolizumab", "PD-1"), ("Ipilimumab", "CTLA-4"))))
C(Carte("tcan-c-cib2", "294-03", "medicaments", "Immunothérapie anticancéreuse", "truefalse", 3,
    "Immunothérapie anti-PD-1 ou anti-CTLA-4 : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lymphocytes T", "Toxicité"],
    "Mécanisme",
    "Ils lèvent le frein des lymphocytes T (anti-PD-1, anti-PD-L1, anti-CTLA-4) ; leurs toxicités sont auto-immunes (colite, thyroïdite, pneumopathie, hypophysite).",
    CNEC, saisie=vrai_faux("V Lèvent le frein des lymphocytes T | Bloquent les lymphocytes T", "V Toxicités auto-immunes | Toxicités hématologiques surtout", "V Thyroïdite possible | Thyroïdite exclue par le mécanisme")))
C(Carte("tcan-c-cib3", "294-03", "medicaments", "Thérapies ciblées", "unique", 3,
    "Thérapie ciblée : principe ?",
    ["Anomalie moléculaire de la tumeur"],
    ["Oncologie", "Mutation"],
    "Définition",
    "Les thérapies ciblées agissent sur une anomalie moléculaire de la tumeur (mutation, amplification, réarrangement) recherchée avant traitement.",
    CNEC, saisie=unique("+Anomalie moléculaire de la tumeur", "Division cellulaire des tissus sains", "Récepteurs hormonaux", "Lymphocytes T")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("tcan-q2-rcp1", "294-18", "sante-publique", "RCP en cancérologie", "truefalse", 2,
    "Réunion de concertation pluridisciplinaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cancer", "Décision"],
    "RCP",
    "Tout dossier de cancer est présenté en RCP avant le traitement (ou après en cas d’urgence), qui propose un traitement selon les référentiels ; proposition tracée dans le dossier, remise au patient via le PPS lors du dispositif d’annonce. Le dossier est rediscuté en cas de changement de stratégie. Articulation avec le médecin traitant, accès aux soins de support.",
    INCA, saisie=vrai_faux("V Avant le traitement sauf urgence | Après le traitement en règle", "V Proposition tracée dans le dossier | Proposition orale suffisante", "V Rediscutée si changement de stratégie | Décision figée au premier passage")))
C(Carte("tcan-q2-cpl1", "294-12", "complications", "Complications des traitements anticancéreux", "match", 3,
    "Traitement anticancéreux et complication : appariez.",
    ["Appariement"],
    ["Cancer", "Toxicité"],
    "Toxicités",
    "Chimiothérapie : neutropénie fébrile (antibiothérapie probabiliste dans l’heure si PNN < 0,5 G/L), mucite, nausées. Sels de platine : néphrotoxicité, neuropathie, ototoxicité. Anthracyclines : cardiotoxicité. Immunothérapies : toxicités immunologiques (colite, thyroïdite, pneumopathie). Réactions d’hypersensibilité qui imposent l’arrêt de la perfusion ; thrombose sur chambre implantable.",
    CNEC, saisie=appariement(("Cisplatine", "Néphrotoxicité"), ("Anthracycline", "Cardiotoxicité"), ("Anti-PD-1", "Colite immunologique"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("tcan-s2-rt1", "294-02", "prises-en-charge", "Types de radiothérapie", "match", 3,
    "Associer chaque technique de radiothérapie à sa caractéristique.",
    ["Appariement"],
    ["Rayons", "Cancer"],
    "Techniques",
    "Radiothérapie externe (transcutanée) : conformationnelle 3D, avec modulation d’intensité (RCMI), stéréotaxique (haute précision près d’organes critiques, petites lésions). Curiethérapie : source radioactive au contact de la tumeur (col utérin, prostate). Protonthérapie : intérêt chez l’enfant. Radiothérapie métabolique : iode 131.",
    SFRO, saisie=appariement(("Curiethérapie", "Source au contact de la tumeur"), ("Stéréotaxie", "Petites lésions, haute précision"), ("Protonthérapie", "Intérêt pédiatrique"))))

# --- couverture 2026-12 (vague 31) ---
C(Carte("tcan-y2-dos1", "294-05", "seuils", "Unités de dose en radiothérapie", "match", 2,
    "Associer chaque notion de dose à sa définition.",
    ["Appariement"],
    ["Rayonnement", "Radiothérapie"],
    "Unités",
    "Le gray (1 Gy = 1 joule par kilogramme) est l’unité de dose absorbée ; le sievert mesure la dose efficace (risque stochastique). Fractionnement classique : 1,8 à 2 Gy par séance, 5 séances par semaine ; hypofractionnement : doses par séance plus élevées. Organes à risque avec doses de tolérance.",
    SFRO, saisie=appariement(("Gray", "Énergie absorbée par kilogramme"), ("Sievert", "Dose efficace"), ("Fractionnement classique", "2 Gy par séance"), ("Hypofractionnement", "Séances moins nombreuses"))))

# --- couverture 2026-12 (vague 33) ---
C(Carte("tcan-a3-cyt1", "294-03", "medicaments", "Chimiothérapie cytotoxique : principe", "unique", 2,
    "Chimiothérapie cytotoxique : cellules ciblées ?",
    ["Les cellules en division"],
    ["Cancer", "Toxicité"],
    "Cible",
    "Chimiothérapie cytotoxique : agit sur toutes les cellules en division. Thérapies ciblées : anticorps monoclonaux comme le trastuzumab anti-HER2, le bévacizumab anti-VEGF, inhibiteurs de tyrosine kinase comme l’osimertinib anti-EGFR. Immunothérapie : inhibiteurs de points de contrôle immunitaire (anti-PD-1). Hormonothérapie : tamoxifène, inhibiteurs de l’aromatase.",
    CNEC, saisie=unique("+Les cellules en division", "Les cellules HER2+", "Les lymphocytes T épuisés", "Les cellules hormonosensibles")))
C(Carte("tcan-a3-ki1", "294-12", "complications", "Complications urgentes des anticancéreux", "multiple", 2,
    "Traitements anticancéreux : complications urgentes ?",
    ["Neutropénie fébrile", "Thrombose sur chambre implantable", "Extravasation"],
    ["Chimiothérapie", "Urgence"],
    "Urgentes",
    "Complications urgentes : neutropénie fébrile (antibiothérapie probabiliste dans l’heure si PNN < 0,5 G/L), réactions d’hypersensibilité qui imposent l’arrêt de la perfusion (taxanes, sels de platine), thrombose sur chambre implantable, extravasation, syndrome de lyse, toxicités immunologiques des immunothérapies ; chacune impose un traitement adapté.",
    CNEC, saisie=multiple("+Neutropénie fébrile", "+Thrombose sur chambre implantable", "+Extravasation", "Alopécie", "Asthénie modérée")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("tcan-d3-rt1", "294-02", "prises-en-charge", "Radiothérapie : types", "match", 2,
    "Type de radiothérapie et exemple : appariez.",
    ["Appariement"],
    ["Rayons", "Oncologie"],
    "Types",
    "Types de radiothérapie : externe (transcutanée, photons X de haute énergie produits par un accélérateur linéaire, radiothérapie conformationnelle, avec modulation d’intensité, stéréotaxique), curiethérapie (source radioactive au contact ou dans la tumeur : col de l’utérus, prostate), radiothérapie métabolique ou interne vectorisée (iode 131 du cancer thyroïdien différencié, lutétium 177), protonthérapie.",
    SFRO, saisie=appariement(("Curiethérapie", "Cancer du col utérin"), ("Radiothérapie métabolique", "Iode 131"), ("Stéréotaxie", "Métastase cérébrale unique"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("tcan-e3-lys1", "294-14", "prises-en-charge", "Lyse tumorale : prévention", "multiple", 2,
    "Syndrome de lyse tumorale : prévention ?",
    ["Hyperhydratation", "Rasburicase si haut risque", "Surveillance biologique rapprochée"],
    ["Tumeur", "Rein"],
    "Prévention",
    "Syndrome de lyse tumorale : hyperkaliémie, hyperphosphorémie, hypocalcémie, hyperuricémie, insuffisance rénale aiguë ; risque : tumeurs à prolifération rapide et chimiosensibles (Burkitt, leucémie aiguë, forte masse tumorale, LDH élevées) ; prévention : hyperhydratation, rasburicase (haut risque) ou allopurinol, surveillance biologique rapprochée, pas d’apport de potassium.",
    SFRO, saisie=multiple("+Hyperhydratation", "+Rasburicase si haut risque", "+Surveillance biologique rapprochée", "Supplémentation potassique", "Restriction hydrique")))
C(Carte("tcan-e3-ini1", "294-10", "methodologie", "Chimiothérapie : dispositif d’annonce", "multiple", 2,
    "Dispositif d’annonce d’un cancer : que comprend-il ?",
    ["Temps d’accompagnement soignant", "Accès aux soins de support", "Lien avec le médecin traitant"],
    ["Cancer", "Annonce"],
    "Annonce",
    "Initiation d’un traitement systémique : décision en RCP, dispositif d’annonce (consultation médicale, temps d’accompagnement soignant, accès aux soins de support, articulation avec le médecin traitant), programme personnalisé de soins remis au patient, consentement, pose de chambre implantable, bilan préthérapeutique, préservation de la fertilité.",
    INCA, saisie=multiple("+Temps d’accompagnement soignant", "+Accès aux soins de support", "+Lien avec le médecin traitant", "Signature d’un formulaire de non-recours", "Annonce par courrier")))
C(Carte("tcan-e3-ici1", "294-17", "complications", "Immunothérapie : toxicités", "multiple", 2,
    "Inhibiteurs de checkpoint : toxicités immunologiques ?",
    ["Thyroïdite", "Colite", "Pneumopathie"],
    ["Immunité", "Cancer"],
    "Toxicités",
    "Immunothérapie par inhibiteurs de points de contrôle (anti-PD-1, anti-PD-L1, anti-CTLA-4) : lèvent l’inhibition des lymphocytes T anti-tumoraux ; toxicités dysimmunitaires : thyroïdite, hypophysite, colite, hépatite, pneumopathie, dermatite, diabète auto-immun, myocardite ; traitement : corticoïdes selon le grade.",
    CNEC, saisie=multiple("+Thyroïdite", "+Colite", "+Pneumopathie", "Alopécie totale quasi constante", "Hyperleucocytose")))
C(Carte("tcan-e3-chim1", "294-11", "medicaments", "Chimiothérapie : toxicités spécifiques", "match", 2,
    "Cytotoxique et toxicité spécifique : appariez.",
    ["Appariement"],
    ["Chimiothérapie", "Toxicité"],
    "Toxicités",
    "Familles de chimiothérapie : alkylants (cyclophosphamide : cystite hémorragique), sels de platine (cisplatine : néphrotoxicité, ototoxicité), antimétabolites (méthotrexate, 5-FU), poisons du fuseau (vinca-alcaloïdes et taxanes : neuropathie), inhibiteurs de topo-isomérases (anthracyclines : cardiotoxicité), bléomycine (fibrose pulmonaire).",
    CNEC, saisie=appariement(("Doxorubicine", "Cardiotoxicité"), ("Cisplatine", "Ototoxicité"), ("Bléomycine", "Fibrose pulmonaire"), ("Cyclophosphamide", "Cystite hémorragique"))))
C(Carte("tcan-e3-rt1", "294-05", "mecanismes", "Radiothérapie : radiosensibilité", "multiple", 3,
    "Radiothérapie : facteurs augmentant la radiosensibilité tumorale ?",
    ["Bonne oxygénation", "Prolifération rapide", "Chimiothérapie concomitante"],
    ["Rayons", "Tumeur"],
    "Radiosensibilité",
    "Radiothérapie : dose en gray (Gy), fractionnement classique 2 Gy par séance, 5 séances par semaine (permet la réparation des tissus sains) ; doses curatives 60-70 Gy ; radiosensibilité accrue par l’oxygénation tumorale (effet oxygène), la prolifération rapide (phases G2/M), la chimiothérapie concomitante (radiosensibilisante).",
    SFRO, saisie=multiple("+Bonne oxygénation", "+Prolifération rapide", "+Chimiothérapie concomitante", "Hypoxie tumorale", "Interruption prolongée du traitement")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("tcan-f3-hor1", "294-03", "medicaments", "Hormonothérapie : cancers", "match", 2,
    "Hormonothérapie et cancer : appariez.",
    ["Appariement"],
    ["Hormones", "Cancer"],
    "Hormonothérapie",
    "Thérapeutiques médicamenteuses spécifiques : chimiothérapies cytotoxiques (cellules en division), thérapies ciblées (anomalie moléculaire : trastuzumab anti-HER2, inhibiteurs de tyrosine kinase), immunothérapies (anti-PD-1, anti-CTLA-4), hormonothérapies : tamoxifène et inhibiteurs de l’aromatase (sein RH+), agonistes ou antagonistes de la LH-RH et antiandrogènes (prostate).",
    INCA, saisie=appariement(("Tamoxifène", "Sein hormonosensible"), ("Analogue de la LH-RH", "Prostate"), ("Létrozole", "Sein après ménopause"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("tcan-g3-ext1", "294-12", "complications", "Chimiothérapie : extravasation", "multiple", 3,
    "Extravasation de chimiothérapie : conduite ?",
    ["Arrêt immédiat de la perfusion", "Aspiration par le cathéter laissé en place", "Avis spécialisé"],
    ["Chimiothérapie", "Voie veineuse"],
    "Extravasation",
    "Complications urgentes des traitements anticancéreux : neutropénie fébrile, réactions d’hypersensibilité (taxanes, platine), syndrome de lyse, extravasation (arrêt de la perfusion, aspiration par le cathéter laissé en place, antidote selon le produit, avis spécialisé), toxicités immunologiques des immunothérapies, mucite, diarrhée.",
    SFRO, saisie=multiple("+Arrêt immédiat de la perfusion", "+Aspiration par le cathéter laissé en place", "+Avis spécialisé", "Massage vigoureux de la zone", "Application de chaleur systématique pour toutes les molécules")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("tcan-j3-lyse1", "294-14", "complications", "Syndrome de lyse tumorale", "truefalse", 2,
    "Syndrome de lyse tumorale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cancer", "Rein"],
    "Lyse",
    "Le syndrome de lyse tumorale résulte de la destruction massive de cellules tumorales, dans les tumeurs à prolifération rapide (lymphome de Burkitt, leucémies aiguës hyperleucocytaires) : hyperkaliémie (risque de trouble du rythme), hyperphosphorémie, hypocalcémie, hyperuricémie, insuffisance rénale ; prévention : hydratation, rasburicase si haut risque de lyse ou allopurinol si risque faible, surveillance biologique rapprochée.",
    CNEC, saisie=vrai_faux("V Hyperkaliémie avec risque de trouble du rythme | Hypokaliémie avec risque de trouble du rythme", "V Rasburicase si haut risque | Allopurinol si haut risque, rasburicase si faible", "F Hypercalcémie typique | Hypocalcémie typique")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("tcan-k3-chimio1", "294-11", "medicaments", "Chimiothérapies : mécanismes", "match", 3,
    "Associer chaque famille de chimiothérapie à son mécanisme",
    ["Appariement"],
    ["Cancer", "Cellule"],
    "Familles",
    "Familles : alkylants et sels de platine (oxaliplatine, cisplatine) créent des liaisons covalentes avec l’ADN ; antimétabolites (méthotrexate, 5-FU, gemcitabine) inhibent la synthèse des bases nucléiques ; poisons du fuseau : vinca-alcaloïdes (inhibition de la polymérisation des microtubules), taxanes (stabilisation) ; inhibiteurs de topo-isomérases (étoposide, irinotécan) ; anthracyclines (intercalants).",
    SFRO, saisie=appariement(("Gemcitabine", "Inhibition de la synthèse des bases"), ("Vincristine", "Inhibition de la polymérisation des microtubules"), ("Cisplatine", "Liaisons covalentes à l’ADN"), ("Étoposide", "Inhibition de la topo-isomérase II"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("tcan-m3-cib1", "294-03", "medicaments", "Thérapies ciblées", "match", 2,
    "Associer chaque thérapie ciblée à sa cible",
    ["Appariement"],
    ["Cancer", "Cible"],
    "Thérapies ciblées",
    "Les thérapies ciblées agissent sur une anomalie moléculaire de la tumeur : anticorps monoclonaux comme le trastuzumab anti-HER2 (dysfonction ventriculaire gauche : surveillance de la FEVG), le bévacizumab anti-VEGF (HTA, protéinurie, perforation) ; inhibiteurs de tyrosine kinase comme l’osimertinib anti-EGFR ; inhibiteurs de points de contrôle immunitaire (anti-PD-1, anti-CTLA-4) ; hormonothérapie : anti-aromatases, tamoxifène.",
    INCA, saisie=appariement(("Trastuzumab", "HER2"), ("Bévacizumab", "VEGF"), ("Osimertinib", "EGFR"), ("Nivolumab", "PD-1"))))
C(Carte("tcan-m3-cpl1", "294-12", "complications", "Anticancéreux : complications", "match", 2,
    "Associer chaque complication de traitement anticancéreux à sa conduite ou son repère",
    ["Appariement"],
    ["Cancer", "Toxicité"],
    "Complications",
    "Complications urgentes des traitements anticancéreux : neutropénie fébrile (le nadir survient 7 à 15 jours après la cure ; antibiothérapie probabiliste dans l’heure si PNN < 0,5 G/L), réactions d’hypersensibilité (sels de platine, taxanes, anticorps) qui imposent l’arrêt de la perfusion, extravasation (antidote selon le produit), syndrome de lyse, toxicités immunologiques des immunothérapies ; chacune impose un traitement adapté.",
    INCA, saisie=appariement(("Nadir", "7 à 15 jours après la cure"), ("Neutropénie fébrile", "Antibiotique dans l’heure"), ("Hypersensibilité", "Arrêt de la perfusion"), ("Extravasation", "Antidote selon le produit"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("tcan-o3-cib1", "294-03", "medicaments", "Thérapies ciblées : exemples", "match", 2,
    "Associer chaque traitement anticancéreux à sa cible ou sa toxicité",
    ["Appariement"],
    ["Cancer", "Molécule"],
    "Thérapies ciblées",
    "Les thérapies ciblées agissent sur une anomalie moléculaire de la tumeur : anticorps monoclonaux comme le trastuzumab anti-HER2 (expose à une dysfonction ventriculaire gauche, surveillée par échocardiographie), bévacizumab anti-VEGF (HTA, protéinurie), inhibiteurs de tyrosine kinase comme l’osimertinib anti-EGFR ou l’imatinib anti-BCR-ABL ; immunothérapie par inhibiteurs de points de contrôle immunitaire (anti-PD1) : effets auto-immuns ; hormonothérapie : tamoxifène, anti-aromatases.",
    INCA, saisie=appariement(("Trastuzumab", "HER2"), ("Imatinib", "BCR-ABL"), ("Bévacizumab", "VEGF"), ("Anti-PD1", "Effets auto-immuns"))))
C(Carte("tcan-o3-cpl1", "294-12", "complications", "Traitements anticancéreux : urgences", "match", 2,
    "Associer chaque complication d’un traitement anticancéreux à sa conduite",
    ["Appariement"],
    ["Chimiothérapie", "Urgence"],
    "Complications",
    "Complications urgentes des traitements anticancéreux : neutropénie fébrile (antibiothérapie probabiliste dans l’heure si PNN < 0,5 G/L), réactions d’hypersensibilité qui imposent l’arrêt de la perfusion (taxanes, sels de platine), extravasation (arrêt, aspiration par le cathéter laissé en place, antidote selon le produit), syndrome de lyse, colite immuno-induite sous immunothérapie (corticoïdes) ; chacune impose un traitement adapté.",
    INCA, saisie=appariement(("Fièvre et PNN à 0,3 G/L", "Antibiothérapie dans l’heure"), ("Dyspnée pendant la perfusion de taxane", "Arrêt de la perfusion"), ("Extravasation d’anthracycline", "Aspiration par le cathéter"), ("Diarrhée sous anti-PD1", "Corticoïdes"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("tcan-q3-tra1", "294-03", "medicaments", "Trastuzumab : surveillance", "unique", 2,
    "Trastuzumab : surveillance spécifique au cours du traitement ?",
    ["FEVG en échocardiographie"],
    ["Cancer", "Cœur"],
    "Surveillance",
    "Traitements spécifiques des cancers : chimiothérapie cytotoxique, hormonothérapie (tamoxifène, inhibiteurs de l’aromatase), thérapies ciblées (trastuzumab anti-HER2 dont la cardiotoxicité est surveillée par échocardiographie de la FEVG, inhibiteurs de tyrosine kinase comme l’osimertinib anti-EGFR), immunothérapie par inhibiteurs de points de contrôle immunitaire (toxicités auto-immunes).",
    INCA, saisie=unique("+FEVG en échocardiographie", "Audiogramme tonal", "Fond d’œil dilaté", "Épreuves fonctionnelles respiratoires")))
C(Carte("tcan-q3-cpl2", "294-12", "complications", "Anticancéreux : toxicités par classe", "match", 2,
    "Anticancéreux : relier chaque classe à sa complication caractéristique",
    ["Appariement"],
    ["Cancer", "Toxicité"],
    "Complications",
    "Complications des traitements anticancéreux : neutropénie fébrile (chimiothérapie, nadir vers J10), néphrotoxicité et ototoxicité des sels de platine, cardiotoxicité des anthracyclines et du trastuzumab, réactions à la perfusion des anticorps et des taxanes, toxicités auto-immunes des inhibiteurs de points de contrôle immunitaire ; chacune impose un traitement adapté.",
    INCA, saisie=appariement(("Sels de platine", "Néphrotoxicité"), ("Anthracyclines", "Cardiotoxicité"), ("Anticorps monoclonaux", "Réaction à la perfusion"), ("Inhibiteurs de points de contrôle", "Toxicités auto-immunes"))))

# --- couverture 2026-12 (vague 50) ---
C(Carte("tcan-r3-ai1", "294-03", "medicaments", "Inhibiteurs de l’aromatase", "unique", 2,
    "Inhibiteurs de l’aromatase : indication principale ?",
    ["Cancer du sein RH+ ménopausée"],
    ["Hormonothérapie", "Sein"],
    "Indication",
    "Traitements spécifiques des cancers : chimiothérapie cytotoxique, hormonothérapie (tamoxifène, inhibiteurs de l’aromatase chez la femme ménopausée pour un cancer du sein à récepteurs hormonaux positifs, suppression androgénique de la prostate), thérapies ciblées (trastuzumab anti-HER2, inhibiteurs de tyrosine kinase comme l’osimertinib anti-EGFR), immunothérapie par inhibiteurs de points de contrôle immunitaire.",
    INCA, saisie=unique("+Cancer du sein RH+ ménopausée", "Cancer du sein HER2+ sans récepteurs hormonaux", "Cancer de la prostate", "Leucémie myéloïde chronique")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("tcan-u3-irv1", "294-06", "prises-en-charge", "Radiothérapie interne vectorisée : exemple", "unique", 2,
    "Radiothérapie interne vectorisée : indication historique de l’iode 131 ?",
    ["Cancer différencié de la thyroïde"],
    ["Isotope", "Thyroïde"],
    "Indication",
    "Radiothérapie interne vectorisée : administration d’un radiopharmaceutique ciblant les cellules tumorales (iode 131 : cancer différencié de la thyroïde et hyperthyroïdie ; lutétium 177 couplé au PSMA dans le cancer de la prostate, ou aux analogues de la somatostatine dans les tumeurs neuroendocrines) ; précautions de radioprotection, contre-indiquée pendant la grossesse.",
    SFRO, saisie=unique("+Cancer différencié de la thyroïde", "Cancer médullaire de la thyroïde", "Glioblastome", "Mélanome métastatique de l’adulte jeune")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-294-01", "294-01", "imagerie", "Bilan d’extension", "unique", 5,
    "Quel examen recherche des métastases avec du glucose marqué ?",
    ["TEP au FDG"],
    ["Fluor 18", "Hypermétabolisme"],
    "Exploration",
    "Faux positifs : infections et inflammations.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel de cancérologie, item 294 Traitement des cancers", "https://www.sfcancer.org"), saisie=unique("+TEP au FDG", "IRM", "Scintigraphie osseuse", "Échographie")))
C(Carte("v70-294-02", "294-01", "mecanismes", "Classification TNM", "unique", 4,
    "Classification TNM : que désigne la lettre N ?",
    ["Ganglions"],
    ["Extension régionale", "N0 à N3"],
    "Évaluation",
    "T : tumeur ; M : métastases à distance.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel de cancérologie, item 294 Traitement des cancers", "https://www.sfcancer.org"), saisie=unique("+Ganglions", "Nodules cutanés", "Nombre de tumeurs", "Nerfs")))
C(Carte("v70-294-03", "294-01", "scores", "Bilan préthérapeutique", "unique", 5,
    "Quel score de 0 à 4 mesure l’état général en cancérologie ?",
    ["OMS"],
    ["Performance status", "Activité quotidienne"],
    "Évaluation",
    "Au-delà de 2, la chimiothérapie est rarement utile.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel de cancérologie, item 294 Traitement des cancers", "https://www.sfcancer.org"), saisie=unique("+OMS", "Glasgow", "Karnofsky", "Apgar")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-294-04", "294-18", "prises-en-charge", "Parcours en cancérologie", "unique", 7,
    "Cancer opéré en urgence : quand passer le dossier en RCP ?",
    ["Après le geste"],
    ["Occlusion, compression", "Discussion a posteriori"],
    "Exploration",
    "L’urgence ne dispense pas de la discussion.",
    ("INCa · Dispositif d’annonce et réunion de concertation pluridisciplinaire (plan cancer)", "https://www.e-cancer.fr"), saisie=unique("+Après le geste", "Jamais", "Un an plus tard", "Avant, quoi qu’il arrive")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-294-05", "294-18", "methodologie", "Parcours de soins en cancérologie", "unique", 7,
    "Personne âgée atteinte d’un cancer : quel outil oriente vers l’oncogériatre ?",
    ["Score G8"],
    ["Huit questions", "Seuil ≤ 14"],
    "Méthode",
    "Rempli dès 75 ans avant la décision de traitement.",
    ("INCa · Dispositif d’annonce et réunion de concertation pluridisciplinaire (plan cancer)", "https://www.e-cancer.fr"), saisie=unique("+Score G8", "Score de Gleason", "Score APGAR", "Score de Child-Pugh")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-294-06", "294-02", "medicaments", "Radiothérapie", "unique", 7,
    "Radiothérapie stéréotaxique : quel schéma de dose ?",
    ["Fortes doses, peu de séances"],
    ["Petite cible", "Précision millimétrique"],
    "Traitement",
    "Métastase cérébrale, petit cancer du poumon.",
    ("SFRO · Collège des enseignants de cancérologie, radiothérapie : principes et toxicités", "https://www.sfro.fr"), saisie=unique("+Fortes doses, peu de séances", "Faibles doses, quarante séances", "Dose unique corporelle totale", "Dose continue sur un mois")))
C(Carte("v70-294-07", "294-02", "medicaments", "Radiothérapie", "unique", 7,
    "Protonthérapie : quel avantage physique ?",
    ["Arrêt net en profondeur"],
    ["Pic de Bragg", "Enfant, base du crâne"],
    "Traitement",
    "Tissus situés derrière la cible épargnés.",
    ("SFRO · Collège des enseignants de cancérologie, radiothérapie : principes et toxicités", "https://www.sfro.fr"), saisie=unique("+Arrêt net en profondeur", "Source radioactive avalée", "Absence de coût", "Traitement sans repérage")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-294-08", "294-08", "medicaments", "Chimiothérapie", "unique", 7,
    "Quel chiffre minimal de neutrophiles autorise d’ordinaire une cure ?",
    ["1 à 1,5 G/L"],
    ["Plaquettes > 100 G/L", "Hémogramme de la veille"],
    "Seuil",
    "Sinon report d’une semaine.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel de cancérologie, item 294 Traitement des cancers", "https://www.sfcancer.org"), saisie=unique("+1 à 1,5 G/L", "0,1 G/L", "0,2 G/L", "10 G/L")))
C(Carte("v70-294-09", "294-11", "medicaments", "Chimiothérapie", "unique", 7,
    "Vincristine : quelle toxicité dose-limitante ?",
    ["Neuropathie périphérique"],
    ["Constipation, iléus", "Jamais intrathécale"],
    "Pharmacologie",
    "Taxanes également.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel de cancérologie, item 294 Traitement des cancers", "https://www.sfcancer.org"), saisie=unique("+Neuropathie périphérique", "Cardiopathie", "Cystite", "Surdité")))
C(Carte("v70-294-10", "294-11", "medicaments", "Chimiothérapie", "unique", 7,
    "Capécitabine : quelle toxicité cutanée ?",
    ["Syndrome mains-pieds"],
    ["Érythème, douleur, desquamation", "Crèmes émollientes"],
    "Pharmacologie",
    "Réduire la dose.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel de cancérologie, item 294 Traitement des cancers", "https://www.sfcancer.org"), saisie=unique("+Syndrome mains-pieds", "Érythème noueux", "Lupus", "Pemphigus")))
C(Carte("v70-294-11", "294-14", "medicaments", "Lyse tumorale", "unique", 7,
    "Syndrome de lyse : quel médicament est contre-indiqué si déficit en G6PD ?",
    ["Rasburicase"],
    ["Hémolyse", "Méthémoglobine"],
    "Traitement",
    "Allopurinol à la place.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel de cancérologie, item 294 Traitement des cancers", "https://www.sfcancer.org"), saisie=unique("+Rasburicase", "Allopurinol", "Hyperhydratation", "Furosémide")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-294-12", "294-05", "sante-publique", "Radiothérapie", "unique", 7,
    "Moelle épinière : quelle dose maximale tolérée ?",
    ["≈ 45 à 50 Gy"],
    ["Myélite radique", "Organe en série"],
    "Santé publique",
    "Poumon : V20 < 30-35 %.",
    ("SFRO · Collège des enseignants de cancérologie, radiothérapie : principes et toxicités", "https://www.sfro.fr"), saisie=unique("+≈ 45 à 50 Gy", "≈ 2 Gy", "≈ 120 Gy", "≈ 10 Gy")))
C(Carte("v70-294-13", "294-06", "sante-publique", "Radiothérapie interne", "unique", 7,
    "Iode 131 : pendant combien de temps éviter une grossesse ?",
    ["6 mois"],
    ["Contraception", "Allaitement interdit"],
    "Durée",
    "Homme : 4 mois.",
    ("SFRO · Collège des enseignants de cancérologie, radiothérapie : principes et toxicités", "https://www.sfro.fr"), saisie=unique("+6 mois", "1 mois", "5 ans", "48 heures")))
C(Carte("v70-294-14", "294-07", "complications", "Radiothérapie", "unique", 7,
    "Radiothérapie du bassin : quel symptôme tardif du rectum ?",
    ["Rectorragies"],
    ["Télangiectasies", "Mois ou années après"],
    "Complication",
    "Argon plasma.",
    ("SFRO · Collège des enseignants de cancérologie, radiothérapie : principes et toxicités", "https://www.sfro.fr"), saisie=unique("+Rectorragies", "Prurit", "Dysphagie", "Vomissements")))
C(Carte("v70-294-15", "294-16", "medicaments", "Hormonothérapie", "unique", 7,
    "Anti-aromatase : quel examen avant de débuter ?",
    ["Ostéodensitométrie"],
    ["Perte osseuse", "Vitamine D, calcium"],
    "Exploration",
    "Arthralgies fréquentes.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel de cancérologie, item 294 Traitement des cancers", "https://www.sfcancer.org"), saisie=unique("+Ostéodensitométrie", "Échographie cardiaque", "Spirométrie", "Fond d’œil")))
C(Carte("v70-294-16", "294-17", "signes", "Immunothérapie", "unique", 7,
    "Anti-PD-1 : quelle toxicité endocrinienne est la plus fréquente ?",
    ["Dysthyroïdie"],
    ["TSH avant chaque cure", "Hypophysite plus rare"],
    "Pharmacologie",
    "Lévothyroxine, poursuite possible.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel de cancérologie, item 294 Traitement des cancers", "https://www.sfcancer.org"), saisie=unique("+Dysthyroïdie", "Diabète insipide", "Cushing", "Phéochromocytome")))
C(Carte("v71-294-01", "294-16", "imagerie", "Os sous hormonothérapie", "unique", 4,
    "Quel examen suit la perte osseuse sous hormonothérapie de prostate ?",
    ["Ostéodensitométrie"],
    ["Avant puis tous les deux ans", "Vitamine D"],
    "Examen",
    "Privation d’androgènes et anti-aromatases fragilisent l’os de la même façon.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel de cancérologie, item 294 Traitement des cancers", "https://www.sfcancer.org"), saisie=unique("+Ostéodensitométrie", "Scintigraphie", "Radiographie du crâne", "IRM du rachis")))
C(Carte("v71-294-02", "294-05", "seuils", "Un joule par kilo", "unique", 2,
    "Dans quelle unité prescrit-on une irradiation tumorale ?",
    ["Gray"],
    ["Un joule par kilogramme", "Dose absorbée"],
    "Unité",
    "Le sievert exprime le risque biologique.",
    ("SFRO · Collège des enseignants de cancérologie, radiothérapie : principes et toxicités", "https://www.sfro.fr"), saisie=unique("+Gray", "Sievert", "Becquerel", "Curie")))
C(Carte("v71-294-03", "294-05", "seuils", "La limite à ne pas franchir", "unique", 4,
    "Irradiation d’une vertèbre : quel plafond pour la moelle ?",
    ["≈ 45 à 50 Gy"],
    ["Myélopathie radique", "Fractionnement classique"],
    "Plafond",
    "Une myélopathie radique peut survenir des mois après.",
    ("SFRO · Collège des enseignants de cancérologie, radiothérapie : principes et toxicités", "https://www.sfro.fr"), saisie=unique("+≈ 45 à 50 Gy", "≈ 5 à 10 Gy", "≈ 90 à 100 Gy", "≈ 120 à 130 Gy")))
C(Carte("v71-294-04", "294-05", "seuils", "Cinq jours sur sept", "unique", 2,
    "Tumeur ORL traitée par rayons à visée curative : quel rythme habituel ?",
    ["2 Gy, 5 fois par semaine"],
    ["Six à sept semaines", "Tissus sains épargnés"],
    "Rythme",
    "Le repos entre les séances laisse les tissus sains se réparer.",
    ("SFRO · Collège des enseignants de cancérologie, radiothérapie : principes et toxicités", "https://www.sfro.fr"), saisie=unique("+2 Gy, 5 fois par semaine", "20 Gy, 1 fois par mois", "0,2 Gy, 7 fois par semaine", "10 Gy, 5 fois par semaine")))
C(Carte("v71-294-05", "294-02", "mecanismes", "Que sort-il de la machine ?", "unique", 2,
    "Accélérateur d’un service d’oncologie : quel type de rayonnement délivre-t-il le plus souvent ?",
    ["Photons X de haute énergie"],
    ["Mégavolts", "Pénétration profonde, peau épargnée"],
    "Rayonnement",
    "Leur énergie épargne la peau et atteint la profondeur.",
    ("SFRO · Collège des enseignants de cancérologie, radiothérapie : principes et toxicités", "https://www.sfro.fr"), saisie=unique("+Photons X de haute énergie", "Ultraviolets B", "Ultrasons focalisés de haute fréquence", "Neutrons lents")))
C(Carte("v71-294-06", "294-02", "prises-en-charge", "Trois séances et c’est tout", "unique", 2,
    "Petite tumeur pulmonaire inopérable, stéréotaxie : comment la dose est-elle répartie ?",
    ["Fortes doses, peu de séances"],
    ["Précision millimétrique", "Repérage à chaque passage"],
    "Schéma",
    "Le repérage est refait à chaque passage.",
    ("SFRO · Collège des enseignants de cancérologie, radiothérapie : principes et toxicités", "https://www.sfro.fr"), saisie=unique("+Fortes doses, peu de séances", "Faibles doses, trente-cinq séances quotidiennes", "Dose unique au corps entier", "Doses croissantes chaque mois")))
C(Carte("v71-294-07", "294-02", "mecanismes", "Rien derrière la cible", "unique", 3,
    "Chordome de la base du crâne : pourquoi choisir des protons ?",
    ["Arrêt net en profondeur"],
    ["Pic de Bragg", "Tissus en aval épargnés"],
    "Avantage",
    "Les tissus situés derrière la tumeur sont épargnés.",
    ("SFRO · Collège des enseignants de cancérologie, radiothérapie : principes et toxicités", "https://www.sfro.fr"), saisie=unique("+Arrêt net en profondeur", "Pénétration illimitée des tissus", "Absence de rayonnement ionisant", "Coût plus faible")))
C(Carte("v71-294-08", "294-12", "seuils", "Le creux de la vague", "unique", 1,
    "Après une cure de chimiothérapie, quand les polynucléaires sont-ils au plus bas ?",
    ["7 à 15 jours"],
    ["Remontée vers la troisième semaine", "NFS avant la cure suivante"],
    "Délai",
    "La remontée se fait vers la troisième semaine.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel de cancérologie, item 294 Traitement des cancers", "https://www.sfcancer.org"), saisie=unique("+7 à 15 jours", "12 à 24 heures", "2 à 3 mois", "6 à 12 mois")))
C(Carte("v71-294-09", "294-12", "complications", "La perfusion à arrêter", "unique", 1,
    "Paclitaxel débuté il y a cinq minutes, malaise, bouffée de chaleur, sifflements : quelle réaction ?",
    ["Hypersensibilité"],
    ["Prémédication par corticoïdes", "Arrêt immédiat"],
    "Réaction",
    "Une prémédication par corticoïdes la prévient.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel de cancérologie, item 294 Traitement des cancers", "https://www.sfcancer.org"), saisie=unique("+Hypersensibilité", "Extravasation", "Lyse tumorale", "Cardiotoxicité tardive")))
C(Carte("v71-294-10", "294-12", "complications", "Trente-huit cinq et zéro globule", "unique", 1,
    "Chimiothérapie il y a dix jours, frissons, 39 °C : quelle urgence confirmer ?",
    ["Neutropénie fébrile"],
    ["Hémocultures puis antibiotique dans l’heure", "Score MASCC"],
    "Complication",
    "L’antibiotique est donné dans l’heure.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel de cancérologie, item 294 Traitement des cancers", "https://www.sfcancer.org"), saisie=unique("+Neutropénie fébrile", "Lyse tumorale", "Réaction allergique", "Hypercalcémie")))
C(Carte("v71-294-11", "294-18", "sante-publique", "Un plan écrit noir sur blanc", "unique", 1,
    "Après la réunion d’experts : quel document le cancérologue remet-il au malade ?",
    ["Programme personnalisé de soins"],
    ["Dates, lieux, contacts", "Copie au médecin traitant"],
    "Document",
    "Il indique dates, lieux et contacts.",
    ("INCa · Dispositif d’annonce et réunion de concertation pluridisciplinaire (plan cancer)", "https://www.e-cancer.fr"), saisie=unique("+Programme personnalisé de soins", "Compte rendu d’autopsie", "Livret thérapeutique", "Certificat initial")))
C(Carte("v71-294-12", "294-18", "methodologie", "Autour de la table", "unique", 2,
    "RCP valable en cancérologie : combien de disciplines au minimum ?",
    ["Trois"],
    ["Avis collégial", "Quorum réglementaire"],
    "Nombre",
    "C’est le quorum réglementaire.",
    ("INCa · Dispositif d’annonce et réunion de concertation pluridisciplinaire (plan cancer)", "https://www.e-cancer.fr"), saisie=unique("+Trois", "Une", "Deux", "Huit")))
C(Carte("v71-294-13", "294-18", "prises-en-charge", "Proposer n’est pas décider", "unique", 2,
    "Avis de la RCP connu : à quelle étape le malade choisit-il avec son médecin ?",
    ["Consultation d’annonce"],
    ["Avis et non ordre", "Personne de confiance bienvenue"],
    "Étape",
    "La RCP ne donne qu’un avis.",
    ("INCa · Dispositif d’annonce et réunion de concertation pluridisciplinaire (plan cancer)", "https://www.e-cancer.fr"), saisie=unique("+Consultation d’annonce", "Pendant la RCP", "À la pharmacie", "Lors du bilan sanguin")))
C(Carte("v71-294-14", "294-18", "prises-en-charge", "L’urgence d’abord, la réunion ensuite", "unique", 2,
    "Occlusion sur cancer colique, opération cette nuit : à quel moment présenter le dossier en RCP ?",
    ["Après le geste"],
    ["Urgence vitale", "Pièce opératoire analysée"],
    "Moment",
    "L’anatomopathologie sera alors disponible.",
    ("INCa · Dispositif d’annonce et réunion de concertation pluridisciplinaire (plan cancer)", "https://www.e-cancer.fr"), saisie=unique("+Après le geste", "Avant l’anesthésie", "Jamais", "Un an plus tard")))
C(Carte("v71-294-15", "294-18", "scores", "Huit questions avant la chimiothérapie", "unique", 2,
    "Cancer à 82 ans : quel questionnaire rapide indique une évaluation gériatrique ?",
    ["Score G8"],
    ["Seuil à 14 sur 17", "Appétit, poids, mobilité"],
    "Outil",
    "Un résultat de 14 ou moins est anormal.",
    ("INCa · Dispositif d’annonce et réunion de concertation pluridisciplinaire (plan cancer)", "https://www.e-cancer.fr"), saisie=unique("+Score G8", "Score de Glasgow", "Score de Child", "Score d’Apgar")))
C(Carte("v71-294-16", "294-18", "prises-en-charge", "Reprendre après le médecin", "unique", 2,
    "Diagnostic de cancer expliqué par le médecin : quel temps infirmier suit ?",
    ["Accompagnement soignant"],
    ["Reformuler, écouter", "Soins de support repérés"],
    "Temps",
    "L’infirmière reformule et repère les besoins.",
    ("INCa · Dispositif d’annonce et réunion de concertation pluridisciplinaire (plan cancer)", "https://www.e-cancer.fr"), saisie=unique("+Accompagnement soignant", "Bilan éducatif scolaire", "Consentement notarié", "Bilan orthophonique")))
C(Carte("v71-294-17", "294-01", "scores", "Au microscope, sept sur douze", "unique", 1,
    "Compte rendu opératoire « pN2 » : quelle atteinte ce chiffre traduit-il ?",
    ["Atteinte des ganglions"],
    ["Curage", "Lettre N du TNM"],
    "Atteinte",
    "Le « p » signifie analyse par le pathologiste.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel de cancérologie, item 294 Traitement des cancers", "https://www.sfcancer.org"), saisie=unique("+Atteinte des ganglions", "Taille de la tumeur", "Atteinte des organes à distance", "Atteinte des marges")))
C(Carte("v71-294-18", "294-08", "biologie", "Le feu vert de la chimiothérapie", "unique", 7,
    "Hémogramme de la veille : quel taux de neutrophiles permet la chimiothérapie ?",
    ["1 à 1,5 G/L"],
    ["Plaquettes au-dessus de 100 G/L", "Report d’une semaine"],
    "Taux",
    "Le seuil varie selon le protocole.",
    ("Collège national des enseignants de cancérologie (CNEC) · Référentiel de cancérologie, item 294 Traitement des cancers", "https://www.sfcancer.org"), saisie=unique("+1 à 1,5 G/L", "0,1 à 0,2 G/L", "4 à 5 G/L", "7 à 7,5 G/L")))
C(Carte("v71-294-19", "294-06", "medicaments", "Six mois de patience", "unique", 7,
    "Traitement par iode 131 chez une femme jeune : que faut-il exclure juste avant ?",
    ["Une grossesse"],
    ["hCG le jour même", "Contraception six mois"],
    "Précaution",
    "L’allaitement doit aussi être arrêté.",
    ("SFRO · Collège des enseignants de cancérologie, radiothérapie : principes et toxicités", "https://www.sfro.fr"), saisie=unique("+Une grossesse", "Une carie", "Une myopie", "Une allergie au pollen")))
C(Carte("v71-294-20", "294-07", "complications", "Du sang des années après", "unique", 7,
    "Rectorragies deux ans après l’irradiation d’un cancer de prostate : quelle cause évoquer ?",
    ["Une rectite radique"],
    ["Télangiectasies en coloscopie", "Cancer à écarter"],
    "Cause",
    "Une coloscopie est faite avant de conclure.",
    ("SFRO · Collège des enseignants de cancérologie, radiothérapie : principes et toxicités", "https://www.sfro.fr"), saisie=unique("+Une rectite radique", "Une appendicite", "Une angine", "Une gastrite")))
