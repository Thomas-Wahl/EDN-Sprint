"""Item 18 · Santé et numérique."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SIM = ("Collège des enseignants d’informatique médicale · Référentiel, item 18 Santé et numérique", "https://www.cimes-sante.fr")
CNIL = ("RGPD (règlement UE 2016/679) ; Code de la santé publique L1111-8 (hébergement de données de santé) ; règlement UE 2024/1689 sur l’IA", "https://www.cnil.fr")

LOT = Lot(items=[18], theme={18: "prevention"}, icone={18: "study"}, etiquette={18: "Santé et numérique"})
C = LOT.cartes.append

C(Carte("snum-sources", "18-01", "methodologie", "Supports numériques de la pratique clinique", "multi", 3,
    "Ressources numériques fiables pour la pratique clinique ?",
    ["Base de données publique des médicaments"],
    ["Sources institutionnelles", "Bibliographie"],
    "Sources de qualité",
    "Supports : bases de données sur le médicament (base de données publique des médicaments, Thériaque, Vidal), recommandations (HAS, sociétés savantes), bases bibliographiques (PubMed/MEDLINE, Cochrane Library), terminologies (CISMeF pour les sites francophones). Critères de qualité d’un site : auteur identifié, sources citées, date de mise à jour, financement déclaré, confidentialité (anciens principes HONcode, la certification HON n’étant plus délivrée par la HAS depuis 2013). Les réseaux sociaux et forums ne sont pas des sources validées.",
    SIM, saisie=multiple("+Base de données publique des médicaments", "+Recommandations de la HAS", "+PubMed", "Forum de patients non modéré", "Site sans auteur ni date")))
C(Carte("snum-integration", "18-02", "methodologie", "Intégration du numérique", "match", 2,
    "Associez chaque outil numérique à son usage.",
    ["DMP → dossier partagé du patient"],
    ["Messagerie sécurisée", "Aide à la prescription"],
    "Outils",
    "Outils du numérique en santé : dossier patient informatisé (traçabilité des soins), dossier médical partagé (DMP) intégré à « Mon espace santé », messagerie sécurisée de santé (MSSanté) pour échanger entre professionnels, logiciel d’aide à la prescription certifié (alertes interactions, contre-indications), ordonnance numérique, télémédecine (téléconsultation, téléexpertise, télésurveillance), m-santé. La carte CPS ou e-CPS authentifie le professionnel ; l’identifiant national de santé (INS) garantit l’identité du patient.",
    SIM, saisie=appariement(("DMP", "Dossier partagé dans Mon espace santé"), ("MSSanté", "Messagerie sécurisée entre professionnels"), ("Logiciel d’aide à la prescription", "Alertes d’interactions"), ("Téléexpertise", "Avis à distance entre médecins"), ("INS", "Identité unique du patient"))))
C(Carte("snum-ethique", "18-03", "sante-publique", "Enjeux éthiques du numérique", "multi", 2,
    "Enjeux éthiques de la santé numérique ?",
    ["Confidentialité des données"],
    ["Inégalités d’accès", "Supervision"],
    "Éthique",
    "Enjeux éthiques : confidentialité et sécurité des données, consentement éclairé et information du patient, fracture numérique (âge, précarité, handicap : risque d’inégalités d’accès), transparence et biais des algorithmes, responsabilité en cas d’erreur, maintien de la relation humaine (principe de garantie humaine de l’IA en santé, loi de bioéthique de 2021 : information du patient et contrôle humain d’un traitement algorithmique), risque de surveillance et d’exploitation commerciale des données.",
    SIM, saisie=multiple("+Confidentialité des données", "+Fracture numérique", "+Garantie humaine des algorithmes", "Suppression de l’information du patient", "Remplacement du médecin par l’algorithme")))
C(Carte("snum-organisation", "18-04", "sante-publique", "Impact sur l’organisation des soins", "multi", 3,
    "Effets du numérique sur l’organisation des soins ?",
    ["Télémédecine"],
    ["Compétences", "Big data"],
    "Transformation",
    "Impacts : télémédecine et coordination à distance (accès aux soins dans les déserts médicaux), parcours coordonnés et partage d’informations, nouveaux métiers et compétences (data scientists, infirmiers en télésurveillance, délégués à la protection des données), transformation de la recherche (entrepôts de données de santé, Health Data Hub, essais décentralisés), risques nouveaux (cyberattaques d’hôpitaux, surcharge informationnelle, dépendance aux outils).",
    SIM, saisie=multiple("+Développement de la télémédecine", "+Nouveaux métiers", "+Recherche sur entrepôts de données", "Disparition des cyber-risques", "Suppression de la coordination")))
C(Carte("snum-rgpd", "18-05", "sante-publique", "Protection des données de santé", "multi", 2,
    "Règles de protection des données de santé ?",
    ["Données sensibles selon le RGPD"],
    ["Hébergement", "Patient acteur"],
    "Cadre européen",
    "Le RGPD (2018) classe les données de santé parmi les données sensibles : traitement interdit sauf exceptions (soins, recherche encadrée, consentement), principes de finalité, minimisation, sécurité, durée de conservation limitée ; droits d’accès, de rectification, d’opposition. Hébergement des données de santé par un hébergeur certifié HDS (article L1111-8). Délégué à la protection des données dans les établissements. Contrôle par la CNIL. Secret médical et secret partagé au sein de l’équipe de soins.",
    CNIL, saisie=multiple("+Données sensibles selon le RGPD", "+Hébergeur certifié HDS", "+Droit d’accès du patient", "Libre revente aux assureurs", "Conservation illimitée sans finalité")))
C(Carte("snum-codage", "18-06", "methodologie", "Traitement de l’information en santé", "match", 3,
    "Associez chaque terminologie à son usage.",
    ["CIM-10 → codage des diagnostics (PMSI)"],
    ["CCAM", "ATC"],
    "Codage",
    "Codage : CIM-10 pour les diagnostics (programme de médicalisation des systèmes d’information, PMSI, à l’origine des groupes homogènes de malades et de la tarification à l’activité), CCAM pour les actes médicaux, ATC pour les médicaments, LOINC pour les examens biologiques, SNOMED CT (terminologie clinique), MeSH pour l’indexation bibliographique. Données exploitées dans le Système national des données de santé (SNDS : SNIIRAM, PMSI, causes de décès).",
    SIM, saisie=appariement(("CIM-10", "Codage des diagnostics"), ("CCAM", "Codage des actes"), ("ATC", "Classification des médicaments"), ("MeSH", "Indexation bibliographique"))))
C(Carte("snum-snds", "18-06", "sante-publique", "Système national des données de santé", "single", 3,
    "Bases réunies dans le SNDS ?",
    ["Assurance maladie, PMSI, causes de décès"],
    ["SNIIRAM", "Données pseudonymisées"],
    "Données médico-administratives",
    "Le SNDS réunit les données de l’Assurance maladie (SNIIRAM : soins de ville remboursés), des hôpitaux (PMSI), des causes médicales de décès (CépiDc), du handicap (MDPH) et un échantillon des complémentaires ; données pseudonymisées, accès encadré (CNIL, Health Data Hub) pour la recherche et l’évaluation. Il ne contient pas de résultats d’examens biologiques ni de données cliniques détaillées.",
    CNIL, saisie=unique("+Assurance maladie, PMSI, causes de décès", "Dossiers cliniques complets des médecins", "Résultats de biologie nominatifs", "Données des réseaux sociaux")))
C(Carte("snum-ia", "18-07", "methodologie", "Intelligence artificielle et données massives", "multi", 3,
    "Applications et limites de l’IA en santé ?",
    ["Aide à l’interprétation d’images"],
    ["Représentativité", "Généralisabilité"],
    "Apprentissage automatique",
    "Applications : aide à l’interprétation d’images (radiologie, dermatologie, rétinographie, anatomopathologie), prédiction de risque, pharmacovigilance et épidémiologie sur données massives, traitement du langage (comptes rendus), assistants de rédaction. Limites : biais des données d’apprentissage (populations sous-représentées), boîte noire et explicabilité, surapprentissage, validation externe et clinique nécessaire, dérive dans le temps, responsabilité. Encadrement : marquage CE des dispositifs médicaux logiciels, règlement européen sur l’IA (2024).",
    CNIL, saisie=multiple("+Aide à l’interprétation d’images", "+Biais des données d’apprentissage", "+Validation externe nécessaire", "Infaillibilité des algorithmes", "Absence de réglementation")))
C(Carte("snum-automesure", "18-08", "prises-en-charge", "Auto-mesure numérique", "multi", 2,
    "Implications de l’auto-mesure connectée ?",
    ["Autonomisation du patient"],
    ["Qualité des capteurs", "Anxiété"],
    "Quantified self",
    "Auto-mesure numérique (tensiomètre, glucomètre ou capteur de glucose, montre connectée, balance) : autonomisation du patient, données en vie réelle (automesure tensionnelle validée pour le diagnostic d’HTA), télésurveillance remboursée de certaines maladies chroniques (insuffisance cardiaque, diabète). Limites : fiabilité variable des objets non certifiés dispositifs médicaux, surinterprétation et anxiété, faux positifs (fibrillation atriale détectée par montre à confirmer par ECG), charge de travail pour l’analyse, protection des données.",
    SIM, saisie=multiple("+Autonomisation du patient", "+Fiabilité variable des objets", "+Risque d’anxiété", "Diagnostic de FA sans ECG de confirmation", "Données certifiées")))
C(Carte("snum-msante", "18-09", "methodologie", "m-santé et médias sociaux", "truefalse", 2,
    "Vrai ou faux sur la m-santé et les réseaux sociaux ?",
    ["Le secret médical s’applique en ligne"],
    ["Messagerie grand public", "Déontologie"],
    "Déontologie numérique",
    "Applications mobiles et réseaux sociaux : utiles pour l’éducation, l’observance, la communication avec le patient, mais le secret médical et la déontologie s’appliquent : ne pas échanger de données de santé identifiantes par messagerie grand public non sécurisée (préférer MSSanté), ne pas publier de cas identifiables, distinguer expression personnelle et professionnelle, vigilance sur la désinformation. Une application à finalité médicale est un dispositif médical soumis au marquage CE.",
    SIM, saisie=vrai_faux("V Le secret médical s’applique sur les réseaux | Le secret médical ne s’applique pas sur les réseaux", "V Une application médicale peut être un dispositif médical | Une application médicale n’est pas un dispositif médical", "F Une messagerie grand public suffit pour les données de santé | Les données de santé exigent une messagerie sécurisée", "F Publier un cas identifiable est autorisé | Publier un cas identifiable est interdit")))
C(Carte("snum-aide-decision", "18-10", "methodologie", "Outils d’aide à la décision", "multi", 3,
    "Évaluer de façon critique un outil d’aide à la décision ?",
    ["Performances validées en vie réelle"],
    ["Transposabilité", "Bénéfice patient"],
    "Lecture critique",
    "Évaluation d’un outil d’aide à la décision : qualité et représentativité des données d’apprentissage, performances diagnostiques (sensibilité, spécificité, aire sous la courbe ROC) en validation externe sur une population proche de la sienne, calibration, impact démontré sur les décisions et les résultats cliniques (essai randomisé idéalement), intégration dans le flux de travail, explicabilité, marquage CE. Le médecin reste responsable de la décision et doit en informer le patient.",
    SIM, saisie=multiple("+Validation externe", "+Population d’apprentissage comparable", "+Impact clinique démontré", "Simple notoriété de l’éditeur", "Performance sur les données d’apprentissage")))
C(Carte("snum-nouveaux-outils", "18-11", "methodologie", "Usage des nouveaux outils numériques", "multi", 3,
    "Points à vérifier avant d’adopter un outil numérique en cabinet ?",
    ["Conformité RGPD et hébergement HDS"],
    ["Organisation", "Utilisateurs"],
    "Juridique, organisationnel, technique",
    "Avant d’adopter un outil (logiciel, téléconsultation, IA) : aspects juridiques (conformité RGPD, hébergeur HDS, marquage CE si dispositif médical, responsabilité, information du patient), organisationnels (intégration au parcours et au dossier, interopérabilité, temps médical), techniques (sécurité, authentification e-CPS, sauvegardes, cybersécurité), humains (formation, acceptabilité, accessibilité pour les patients), économiques (coût, prise en charge).",
    CNIL, saisie=multiple("+Conformité RGPD et HDS", "+Interopérabilité avec le dossier", "+Formation des utilisateurs", "Popularité sur les réseaux", "Absence de sauvegarde")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "snum-sources": "lot-018-01",
    "snum-integration": "lot-018-02",
    "snum-ethique": "lot-018-03",
    "snum-organisation": "lot-018-04",
    "snum-rgpd": "lot-018-05",
    "snum-codage": "lot-018-06",
    "snum-ia": "lot-018-07",
    "snum-automesure": "lot-018-08",
    "snum-msante": "lot-018-09",
    "snum-aide-decision": "lot-018-10",
    "snum-nouveaux-outils": "lot-018-11"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 21) ---
C(Carte("snum-a-mes1", "018-08", "methodologie", "Auto-mesure numérique", "truefalse", 2,
    "Auto-mesure numérique : vrai ou faux ?",
    ["Évaluer"],
    ["Objets", "Capteur"],
    "Usage",
    "L’automesure tensionnelle validée sert au diagnostic d’HTA ; une fibrillation atriale détectée par montre est à confirmer par ECG ; le capteur de glucose aide le diabétique ; la télésurveillance de certaines maladies chroniques est remboursée. Ces données imposent une charge de travail d’analyse au médecin.",
    SIM, saisie=vrai_faux("V Fibrillation sur montre à confirmer par ECG | Fibrillation sur montre suffit au diagnostic", "V Automesure tensionnelle utile au diagnostic | Automesure tensionnelle sans valeur diagnostique", "V Analyse chronophage pour le médecin | Analyse sans surcharge pour le médecin")))
C(Carte("snum-a-mes2", "018-08", "methodologie", "Télésurveillance", "multiple", 3,
    "Suivi numérique utile : exemples validés ?",
    ["Capteur de glucose", "Automesure tensionnelle", "Télésurveillance de l’insuffisance cardiaque"],
    ["Chronique", "Remboursé"],
    "Exemples",
    "Exemples validés : capteur de glucose en continu, automesure tensionnelle avec appareil validé, télésurveillance remboursée de maladies chroniques (insuffisance cardiaque, diabète, insuffisance rénale, insuffisance respiratoire).",
    SIM, saisie=multiple("+Capteur de glucose", "+Automesure tensionnelle", "+Télésurveillance de l’insuffisance cardiaque", "Podomètre pour diagnostiquer l’HTA", "Montre pour doser la kaliémie")))
C(Carte("snum-a-mes3", "018-08", "methodologie", "Montre et arythmie", "unique", 2,
    "Montre connectée signalant une fibrillation atriale : conduite ?",
    ["Confirmer par ECG"],
    ["Alerte", "Rythme"],
    "Conduite",
    "Une alerte de fibrillation atriale par montre connectée est une donnée de dépistage : le diagnostic doit être confirmé par un ECG (12 dérivations ou enregistrement ≥ 30 s) avant toute décision d’anticoagulation.",
    SIM, saisie=unique("+Confirmer par ECG", "Débuter une anticoagulation", "Ignorer l’alerte", "Prescrire un bêtabloquant d’emblée")))
C(Carte("snum-a-pmsi1", "018-06", "methodologie", "PMSI", "truefalse", 3,
    "PMSI : vrai ou faux ?",
    ["Évaluer"],
    ["Codage", "Séjour"],
    "Information",
    "Le programme de médicalisation des systèmes d’information (PMSI) code les séjours hospitaliers (CIM-10, CCAM), à l’origine des groupes homogènes de malades et de la T2A. Il ne contient pas de résultats biologiques ni de données cliniques détaillées. Il alimente le SNDS avec les soins de ville remboursés.",
    SIM, saisie=vrai_faux("V Contient les diagnostics codés | Contient les résultats biologiques", "V Origine des groupes homogènes de malades | Origine du dossier médical partagé", "V Alimente le SNDS | Exclu du SNDS")))
C(Carte("snum-a-cod1", "018-06", "methodologie", "Terminologies", "match", 3,
    "Terminologie et usage : appariez.",
    ["Appariement"],
    ["Codage", "Standard"],
    "Codage",
    "CIM-10 : diagnostics. CCAM : actes médicaux. LOINC : examens biologiques. ATC : médicaments.",
    SIM, saisie=appariement(("CIM-10", "Diagnostics"), ("CCAM", "Actes médicaux"), ("LOINC", "Examens biologiques"), ("ATC", "Médicaments"))))
C(Carte("snum-a-snds1", "018-06", "methodologie", "SNDS", "multiple", 3,
    "Système national des données de santé : sources ?",
    ["PMSI hospitalier", "Soins de ville remboursés", "Causes médicales de décès"],
    ["Base", "Chaînage"],
    "SNDS",
    "Le SNDS chaîne les données de l’Assurance maladie (soins de ville remboursés, SNIIRAM), le PMSI hospitalier, les causes médicales de décès (CépiDc) et des données médico-sociales ; il ne contient pas les résultats d’examens.",
    SIM, saisie=multiple("+PMSI hospitalier", "+Soins de ville remboursés", "+Causes médicales de décès", "Résultats de glycémie", "Comptes rendus opératoires")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("snum-c-ia1", "018-07", "methodologie", "Usages de l’IA en santé", "multiple", 3,
    "Intelligence artificielle en santé : applications ?",
    ["Prédiction de risque", "Traitement du langage", "Épidémiologie sur données massives"],
    ["Algorithme", "Santé"],
    "Applications",
    "Individuel : aide au diagnostic (imagerie), prédiction de risque, traitement du langage des comptes rendus, assistants de rédaction. Collectif : épidémiologie sur données massives, pharmacovigilance. Marquage CE des dispositifs médicaux logiciels.",
    SIM, saisie=multiple("+Prédiction de risque", "+Traitement du langage", "+Épidémiologie sur données massives", "Signature de l’ordonnance", "Examen clinique")))
C(Carte("snum-c-num1", "018-02", "methodologie", "Outils numériques du parcours", "match", 3,
    "Outil de télémédecine et définition : appariez.",
    ["Appariement"],
    ["Soins", "Numérique"],
    "Télémédecine",
    "Téléconsultation : consultation à distance. Télé-expertise : avis d’un confrère à distance. Télésurveillance : interprétation à distance de données recueillies chez le patient. Prescription connectée et ordonnance numérique : traçabilité, alertes de contre-indications.",
    SIM, saisie=appariement(("Téléconsultation", "Consultation à distance"), ("Télé-expertise", "Avis entre professionnels"), ("Télésurveillance", "Suivi de données à domicile"))))
C(Carte("snum-c-eth1", "018-03", "sante-publique", "Éthique du numérique en santé", "multiple", 3,
    "Numérique en santé : risques éthiques et sociaux ?",
    ["Inégalités d’accès", "Exploitation commerciale des données", "Responsabilité en cas d’erreur"],
    ["Fracture", "Éthique"],
    "Enjeux",
    "Risque d’inégalités d’accès (fracture numérique), confidentialité et exploitation commerciale des données, consentement éclairé, responsabilité en cas d’erreur, maintien de la relation humaine.",
    CNIL, saisie=multiple("+Inégalités d’accès", "+Exploitation commerciale des données", "+Responsabilité en cas d’erreur", "Baisse du coût des écrans", "Vitesse du réseau")))
C(Carte("snum-c-aid1", "018-10", "methodologie", "Évaluer un outil d’IA", "truefalse", 4,
    "Évaluer un outil d’aide à la décision : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Algorithme", "Validation"],
    "Critères",
    "Évaluation : performance (aire sous la courbe ROC), représentativité des données d’apprentissage, validation externe, impact clinique par essai randomisé idéalement, intégration dans le flux de travail. Le médecin reste responsable de la décision.",
    SIM, saisie=vrai_faux("V Médecin responsable de la décision | Éditeur responsable de la décision", "V Données d’apprentissage représentatives | Données d’apprentissage indifférentes", "V Aire sous la courbe ROC utile | Aire sous la courbe ROC sans intérêt")))
C(Carte("snum-c-out1", "018-11", "methodologie", "Adopter un outil numérique", "multiple", 3,
    "Outil numérique au cabinet : critères avant adoption ?",
    ["Aspects juridiques", "Intégration au parcours", "Formation des utilisateurs"],
    ["Déploiement", "Pratique"],
    "Prérequis",
    "Aspects juridiques (RGPD, hébergement agréé, marquage CE si dispositif médical), organisationnels (intégration au parcours, temps médical, prise en charge financière), techniques (interopérabilité, sécurité) et pédagogiques (formation des professionnels et des patients).",
    CNIL, saisie=multiple("+Aspects juridiques", "+Intégration au parcours", "+Formation des utilisateurs", "Couleur de l’interface", "Notoriété de l’éditeur")))
C(Carte("snum-c-sit1", "018-01", "methodologie", "Qualité d’un site de santé", "truefalse", 3,
    "Information de santé en ligne : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Internet", "Fiabilité"],
    "Sources",
    "La certification HON n’est plus délivrée par la HAS depuis 2013 ; CISMeF répertorie les sites francophones ; critères de qualité : auteurs, date, sources, financement (anciens principes HONcode) ; les forums ne sont pas des sources validées ; privilégier HAS et sociétés savantes.",
    SIM, saisie=vrai_faux("V HON plus délivré par la HAS | HON délivré par la HAS en 2025", "V Forums non validés | Forums validés par la HAS", "V CISMeF : sites francophones | CISMeF : sites anglophones")))
C(Carte("snum-c-imp1", "018-04", "sante-publique", "Numérique et organisation des soins", "multiple", 3,
    "Numérique et parcours de soins : changements apportés ?",
    ["Accès en déserts médicaux", "Coordination à distance", "Nouveaux métiers"],
    ["Transformation", "Acteurs"],
    "Impact",
    "Accès aux soins dans les déserts médicaux, coordination à distance et partage d’informations dans des parcours coordonnés, nouveaux métiers (data scientists, délégués à la protection des données), nouvelles responsabilités.",
    SIM, saisie=multiple("+Accès en déserts médicaux", "+Coordination à distance", "+Nouveaux métiers", "Fin du secret médical", "Suppression des consultations")))
C(Carte("snum-c-rgpd1", "018-05", "sante-publique", "RGPD et données de santé", "truefalse", 3,
    "Protection des données de santé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Données sensibles", "Hébergement"],
    "Réglementation",
    "Données sensibles : traitement interdit sauf exceptions (soins, recherche encadrée, consentement) ; principes de finalité, minimisation, durée de conservation limitée ; hébergement par un hébergeur certifié (article L1111-8 CSP) ; secret partagé au sein de l’équipe de soins.",
    CNIL, saisie=vrai_faux("V Traitement interdit sauf exceptions | Traitement libre par principe", "V Durée de conservation limitée | Durée de conservation illimitée", "V Hébergeur certifié exigé | Hébergeur au choix du médecin")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("snum-e3-ia1", "018-07", "methodologie", "IA en santé : limites", "multiple", 2,
    "Intelligence artificielle en santé : limites ?",
    ["Biais des données d’apprentissage", "Opacité des décisions", "Validation clinique nécessaire"],
    ["Algorithme", "Numérique"],
    "Limites",
    "Applications de l’IA en santé : aide à l’interprétation d’images (radiologie, dermatologie, rétinographie), prédiction de risque, aide à la décision, traitement du langage ; limites : biais des données d’apprentissage, défaut de généralisation, opacité (boîte noire), responsabilité, protection des données, nécessité d’une validation clinique et d’une supervision humaine.",
    CNIL, saisie=multiple("+Biais des données d’apprentissage", "+Opacité des décisions", "+Validation clinique nécessaire", "Absence totale d’erreur", "Remplacement du médecin")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("snum-k3-outil1", "018-11", "sante-publique", "Outils numériques : points clés", "multiple", 2,
    "Avant d’adopter un outil numérique en santé : éléments à vérifier ?",
    ["Conformité RGPD", "Marquage CE si dispositif médical", "Impact sur le temps médical"],
    ["Numérique", "Logiciel"],
    "Adoption",
    "Avant d’adopter un outil : aspects juridiques (conformité RGPD, hébergement de données de santé, marquage CE si dispositif médical), sécurité, interopérabilité, prise en charge financière (téléconsultation), impact sur le temps médical et l’organisation, formation, éthique.",
    CNIL, saisie=multiple("+Conformité RGPD", "+Marquage CE si dispositif médical", "+Impact sur le temps médical", "Nombre de téléchargements grand public", "Couleur de l’interface")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("snum-u3-res1", "018-09", "sante-publique", "Médias sociaux : cas patient", "unique", 2,
    "Discussion d’un cas clinique sur un réseau social public : condition ?",
    ["Aucune donnée identifiante"],
    ["Réseau", "Secret"],
    "Condition",
    "m-santé (applications, objets connectés) et médias sociaux : utiles pour l’information et la coordination, mais le secret médical s’applique ; aucun élément permettant d’identifier un patient sur un réseau public ; messageries sécurisées de santé pour les échanges entre professionnels ; une application à finalité médicale peut être un dispositif médical (marquage CE).",
    CNIL, saisie=unique("+Aucune donnée identifiante", "Accord oral du patient suffisant", "Profil professionnel vérifié", "Interdite dans tous les cas")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-018-01", "018-05", "sante-publique", "Santé numérique", "unique", 7,
    "Violation de données personnelles : quel délai de notification ?",
    ["72 heures"],
    ["RGPD", "Prévenir les patients si risque élevé"],
    "Échéance",
    "Registre interne.",
    ("RGPD (règlement UE 2016/679) ; Code de la santé publique L1111-8 (hébergement de données de santé) ; règlement UE 2024/1689 sur l’IA", "https://www.cnil.fr"), saisie=unique("+72 heures", "15 minutes", "1 heure", "30 jours")))
C(Carte("v71-018-01", "018-05", "seuils", "Mon espace santé", "unique", 7,
    "Mon espace santé : de quel délai dispose l’usager pour s’opposer à l’ouverture de son profil ?",
    ["1 mois"],
    ["Ouverture automatique", "Clôture possible ensuite"],
    "Délai",
    "Sans opposition sous un mois, le profil est créé. L’usager peut ensuite le fermer, masquer un document ou bloquer un professionnel.",
    ("RGPD (règlement UE 2016/679) ; Code de la santé publique L1111-8 (hébergement de données de santé) ; règlement UE 2024/1689 sur l’IA", "https://www.cnil.fr"), saisie=unique("+1 mois", "48 heures", "6 mois", "1 an")))
C(Carte("v71-018-02", "018-05", "sante-publique", "Hébergement des données", "unique", 7,
    "Données de santé confiées à un prestataire informatique : quelle certification exiger ?",
    ["HDS"],
    ["Code de la santé publique", "Serveurs"],
    "Certification",
    "Tout prestataire qui stocke des données de santé pour un tiers doit être certifié « hébergeur de données de santé ».",
    ("RGPD (règlement UE 2016/679) ; Code de la santé publique L1111-8 (hébergement de données de santé) ; règlement UE 2024/1689 sur l’IA", "https://www.cnil.fr"), saisie=unique("+HDS", "ISO 9001", "Marquage CE", "HACCP")))
C(Carte("v71-018-03", "018-06", "sante-publique", "Identité nationale de santé", "unique", 8,
    "Identité nationale de santé : sur quel numéro repose le matricule ?",
    ["NIR"],
    ["Numéro de sécurité sociale", "Traits d’identité"],
    "Numéro",
    "Le matricule INS est le NIR, ou le NIA en attente. L’IPP est propre à un établissement ; le RPPS identifie le professionnel.",
    ("Collège des enseignants d’informatique médicale · Référentiel, item 18 Santé et numérique", "https://www.cimes-sante.fr"), saisie=unique("+NIR", "IPP", "RPPS", "FINESS")))
C(Carte("v71-018-04", "018-09", "sante-publique", "Secret et réseaux", "unique", 3,
    "Photo de radiographie partagée sur un groupe de messagerie : quelle condition ?",
    ["Aucune donnée identifiante"],
    ["Nom, date, visage", "Secret professionnel"],
    "Condition",
    "Nom, date, tatouage ou anecdote suffisent parfois à reconnaître quelqu’un. Une messagerie sécurisée est préférable.",
    ("Collège des enseignants d’informatique médicale · Référentiel, item 18 Santé et numérique", "https://www.cimes-sante.fr"), saisie=unique("+Aucune donnée identifiante", "Groupe de moins de dix personnes", "Photo en couleur", "Accord du chef de service")))
C(Carte("v71-018-05", "018-03", "sante-publique", "L’algorithme et le médecin", "unique", 3,
    "IA en médecine : quel principe impose un contrôle par un soignant ?",
    ["La garantie humaine"],
    ["Loi de bioéthique 2021", "Supervision"],
    "Principe",
    "Le patient doit aussi être informé de l’usage de l’outil.",
    ("Collège des enseignants d’informatique médicale · Référentiel, item 18 Santé et numérique", "https://www.cimes-sante.fr"), saisie=unique("+La garantie humaine", "La neutralité du réseau", "La portabilité des données", "Le droit à l’oubli")))
C(Carte("v71-018-06", "018-03", "sante-publique", "Vos pas valent de l’argent", "unique", 2,
    "Applications de santé : quel risque pèse sur les informations collectées ?",
    ["Une exploitation commerciale"],
    ["Revente", "Consentement"],
    "Risque",
    "Le RGPD encadre leur usage.",
    ("Collège des enseignants d’informatique médicale · Référentiel, item 18 Santé et numérique", "https://www.cimes-sante.fr"), saisie=unique("+Une exploitation commerciale", "Une usure du téléphone", "Une perte de poids", "Une erreur de traduction")))
C(Carte("v71-018-07", "018-09", "sante-publique", "Pas sur cette application-là", "unique", 2,
    "Réseaux sociaux et m-santé : que penser de WhatsApp pour un résultat ?",
    ["Messagerie grand public à éviter"],
    ["MSSanté", "Hébergement agréé"],
    "Avis",
    "On utilise une messagerie sécurisée de santé.",
    ("Collège des enseignants d’informatique médicale · Référentiel, item 18 Santé et numérique", "https://www.cimes-sante.fr"), saisie=unique("+Messagerie grand public à éviter", "Outil sécurisé recommandé", "Canal obligatoire", "Moyen réservé aux internes")))
C(Carte("v71-018-08", "018-09", "sante-publique", "Reconnaissable, donc interdit", "unique", 2,
    "Publier un cas clinique sur un réseau social : quelle règle s’impose ?",
    ["Le secret médical s’applique"],
    ["Anonymat réel", "Sanction pénale"],
    "Règle",
    "Un tatouage ou une date peuvent suffire à identifier quelqu’un.",
    ("Collège des enseignants d’informatique médicale · Référentiel, item 18 Santé et numérique", "https://www.cimes-sante.fr"), saisie=unique("+Le secret médical s’applique", "Le droit à l’image suffit", "Le pseudonyme autorise tout", "Le patient décédé n’est plus protégé")))
