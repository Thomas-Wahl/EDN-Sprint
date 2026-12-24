"""Item 62 · Organisation de l’offre de soins en psychiatrie."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

AESP = ("AESP · Référentiel de psychiatrie, item 62 Offre de soins en psychiatrie", "https://www.asso-aesp.fr")
DREES = ("DREES · Les établissements de santé, psychiatrie ; Feuille de route santé mentale et psychiatrie (2018, actualisée)", "https://drees.solidarites-sante.gouv.fr")

LOT = Lot(items=[62], theme={62: "psy"}, icone={62: "mind"}, etiquette={62: "Offre de soins en psychiatrie"})
C = LOT.cartes.append

C(Carte("opsy-epidemio", "62-01", "sante-publique", "Épidémiologie des troubles psychiques", "multi", 2,
    "Contexte épidémiologique des troubles psychiques en France ?",
    ["Une personne sur cinq par an"],
    ["Coût", "Mortalité"],
    "Poids majeur",
    "Les troubles psychiques touchent environ une personne sur cinq chaque année (un tiers au cours de la vie) ; ils sont le premier poste de dépenses de l’Assurance maladie par pathologie (≈ 20 %), une cause majeure d’années vécues avec incapacité et d’arrêts de travail, avec environ 9 000 décès par suicide par an. Espérance de vie réduite de 15 à 20 ans dans les troubles sévères (comorbidités somatiques). Environ 2 millions de patients suivis en psychiatrie, majoritairement en ambulatoire.",
    DREES, saisie=multiple("+≈ 1 personne sur 5 chaque année", "+Premier poste de dépenses de l’Assurance maladie", "+≈ 9 000 suicides par an", "Prise en charge surtout en hospitalisation complète", "Espérance de vie normale dans la schizophrénie")))
C(Carte("opsy-secteur", "62-02", "sante-publique", "Sectorisation psychiatrique", "single", 1,
    "Principe de la sectorisation psychiatrique ?",
    ["Aire géographique, équipe pluridisciplinaire unique"],
    ["1960", "Continuité des soins"],
    "Secteur",
    "La politique de secteur (circulaire de 1960) découpe le territoire en aires géographiques (≈ 70 000 habitants pour l’adulte, 3 secteurs adultes pour un intersecteur de psychiatrie infanto-juvénile) ; une même équipe pluridisciplinaire assure prévention, soins et réinsertion, en ambulatoire et à l’hôpital, pour garantir la continuité des soins au plus près du lieu de vie. Pivot ambulatoire : le centre médico-psychologique (CMP), gratuit. Depuis la loi de 2016, la psychiatrie de secteur s’inscrit dans les projets territoriaux de santé mentale (PTSM).",
    AESP, saisie=unique("+Zone géographique, équipe unique", "Hospitalisation en asile", "Prise en charge libérale", "Répartition par pathologie")))
C(Carte("opsy-structures", "62-03", "prises-en-charge", "Structures de soins psychiatriques", "match", 2,
    "Associez chaque structure à sa fonction.",
    ["CMP → pivot ambulatoire du secteur"],
    ["CATTP", "Hôpital de jour"],
    "Ambulatoire à temps plein",
    "Centre médico-psychologique (CMP) : consultations gratuites, pivot du secteur. Centre d’accueil thérapeutique à temps partiel (CATTP) : activités thérapeutiques de groupe quelques heures par semaine, maintien de l’autonomie. Hôpital de jour : soins intensifs à la journée sans hébergement. Hospitalisation complète : crise, risque majeur. Alternatives : appartement thérapeutique, accueil familial thérapeutique, équipes mobiles, hospitalisation à domicile.",
    AESP, saisie=appariement(("CMP", "Consultations gratuites, pivot du secteur"), ("CATTP", "Activités de groupe à temps partiel"), ("Hôpital de jour", "Soins intensifs sans hébergement"), ("Hospitalisation complète", "Crise, risque majeur"))))
C(Carte("opsy-pedopsy", "62-03", "prises-en-charge", "Psychiatrie de l’enfant et de l’adolescent", "multi", 3,
    "Structures de soins en pédopsychiatrie ?",
    ["CMP infanto-juvénile"],
    ["Centres médico-psycho-pédagogiques", "Petite enfance"],
    "Intersecteur",
    "Pédopsychiatrie : intersecteurs de psychiatrie infanto-juvénile avec CMP, hôpitaux de jour et unités d’hospitalisation pour adolescents ; centres médico-psycho-pédagogiques (CMPP, médico-sociaux, enfants de 0 à 20 ans) ; centres d’action médico-sociale précoce (CAMSP, enfants de 0 à 6 ans, dépistage et prise en charge précoce des handicaps) ; maisons des adolescents (accueil généraliste des 11-25 ans). La protection maternelle et infantile (PMI) participe au repérage précoce.",
    AESP, saisie=multiple("+CMP infanto-juvénile", "+CMPP", "+CAMSP (0-6 ans)", "EHPAD", "Unité de soins de longue durée")))
C(Carte("opsy-medicosocial", "62-04", "prises-en-charge", "Structures médico-sociales hors secteur", "multi", 3,
    "Structures médico-sociales accueillant des personnes avec handicap psychique ?",
    ["SAMSAH"],
    ["MDPH", "Travail protégé"],
    "Orientation MDPH",
    "Structures médico-sociales, sur orientation de la MDPH (commission des droits et de l’autonomie) : services d’accompagnement (SAVS, SAMSAH), foyers de vie et d’hébergement, maisons d’accueil spécialisées (MAS) et foyers d’accueil médicalisés (FAM), établissements et services d’aide par le travail (ESAT), instituts médico-éducatifs (IME) et ITEP pour l’enfant. Hors médico-social : groupes d’entraide mutuelle (GEM), clubs de pairs. La reconnaissance du handicap psychique date de la loi de 2005.",
    AESP, saisie=multiple("+SAMSAH", "+ESAT", "+Groupe d’entraide mutuelle", "Centre de rééducation fonctionnelle cardiaque", "Service de réanimation")))
C(Carte("opsy-urgences", "62-05", "prises-en-charge", "Urgences psychiatriques", "multi", 2,
    "Organisation des urgences psychiatriques ?",
    ["Psychiatre au service d’accueil des urgences"],
    ["Cause organique", "CAC"],
    "Ordre des priorités",
    "Urgences psychiatriques : accueil aux urgences générales de l’hôpital avec équipe de psychiatrie dédiée (ou centre d’accueil et de crise), après élimination d’une cause organique (examen somatique systématique) ; évaluation du risque suicidaire et de dangerosité, orientation (retour à domicile avec suivi en CMP, hospitalisation libre ou sans consentement). Le SAMU-centre 15 régule les urgences à domicile, le 3114 est le numéro national de prévention du suicide.",
    AESP, saisie=multiple("+Examen somatique systématique", "+Évaluation du risque suicidaire", "+Numéro national 3114", "Pas de psychiatre aux urgences générales", "Hospitalisation sans consentement")))
C(Carte("opsy-liaison", "62-05", "prises-en-charge", "Psychiatrie de liaison", "single", 2,
    "Rôle de la psychiatrie de liaison ?",
    ["Intervenir dans les services non psychiatriques"],
    ["Hôpital général", "Avis spécialisé"],
    "Liaison",
    "La psychiatrie de liaison intervient à la demande des services de médecine, chirurgie et obstétrique de l’hôpital général : avis diagnostique et thérapeutique (dépression, confusion, tentative de suicide hospitalisée, troubles anxieux, refus de soins), soutien des équipes. L’addictologie dispose d’équipes de liaison (ELSA), de CSAPA (centres de soins, d’accompagnement et de prévention en addictologie) et de CAARUD (réduction des risques).",
    AESP, saisie=unique("+Intervenir dans les services non psychiatriques", "Gérer les urgences à domicile", "Suivre les détenus", "Assurer l’hospitalisation sans consentement")))
C(Carte("opsy-addicto", "62-05", "prises-en-charge", "Offre de soins en addictologie", "match", 3,
    "Associez chaque structure d’addictologie à sa mission.",
    ["CAARUD → réduction des risques"],
    ["CSAPA", "ELSA"],
    "Sigles",
    "CSAPA : centre de soins, d’accompagnement et de prévention en addictologie (consultations gratuites, traitements de substitution). CAARUD : accueil et réduction des risques pour usagers de drogues (matériel stérile, naloxone). ELSA : équipe de liaison et de soins en addictologie à l’hôpital. Consultations jeunes consommateurs (CJC) pour les 12-25 ans. Les haltes soins addictions (salles de consommation à moindre risque) sont expérimentées.",
    AESP, saisie=appariement(("CSAPA", "Soins et substitution ambulatoires"), ("CAARUD", "Réduction des risques"), ("ELSA", "Liaison hospitalière"), ("CJC", "Jeunes consommateurs 12-25 ans"))))
C(Carte("opsy-penitentiaire", "62-06", "prises-en-charge", "Psychiatrie pénitentiaire", "multi", 3,
    "Offre de soins psychiatriques pour les personnes détenues ?",
    ["UHSA"],
    ["Service régional", "Soins sans consentement"],
    "Prison",
    "Psychiatrie en milieu pénitentiaire : soins ambulatoires en unité sanitaire en milieu pénitentiaire (USMP), services médico-psychologiques régionaux (SMPR, hôpital de jour en détention), hospitalisation en unités hospitalières spécialement aménagées (UHSA, avec ou sans consentement) ; prévalence très élevée des troubles psychotiques, de l’humeur et addictifs. Personne âgée : équipes mobiles de psychogériatrie, unités cognitivo-comportementales (voir item 70).",
    AESP, saisie=multiple("+UHSA", "+SMPR", "+USMP", "Hospitalisation impossible pendant la détention", "Prévalence inférieure à la population générale")))

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 18) ---
C(Carte("opsy-o-sec1", "062-02", "sante-publique", "Sectorisation psychiatrique", "unique", 3,
    "Secteur de psychiatrie adulte : population couverte ?",
    ["≈ 70 000 habitants"],
    ["Aire géographique", "Intersecteur"],
    "Secteur",
    "Le secteur découpe le territoire en aires géographiques (≈ 70 000 habitants pour l’adulte) ; un intersecteur de psychiatrie infanto-juvénile correspond à ≈ 3 secteurs adultes. Une même équipe pluridisciplinaire assure prévention, soins et réinsertion, au plus près du lieu de vie.",
    DREES, saisie=unique("+≈ 70 000 habitants", "≈ 7 000 habitants", "≈ 700 000 habitants", "≈ 7 millions d’habitants")))
C(Carte("opsy-o-sec2", "062-02", "sante-publique", "Principes du secteur", "truefalse", 3,
    "Psychiatrie de secteur : vrai ou faux ?",
    ["Évaluer"],
    ["CMP", "Territoire"],
    "Organisation",
    "Une même équipe pluridisciplinaire assure prévention, soins et postcure ; continuité des soins au plus près du lieu de vie ; ≈ 3 secteurs adultes pour un intersecteur infanto-juvénile ; inscription dans les projets territoriaux de santé mentale (PTSM).",
    AESP, saisie=vrai_faux("V Même équipe de la prévention à la réinsertion | Équipes distinctes à chaque étape", "V Intersecteur infanto-juvénile pour ≈ 3 secteurs | Un intersecteur par secteur adulte", "V Inscrit dans les projets territoriaux | Indépendant des projets territoriaux")))
C(Carte("opsy-o-urg1", "062-05", "prises-en-charge", "Urgences psychiatriques", "order", 3,
    "Patient agité aux urgences : étapes dans l’ordre ?",
    ["Éliminer une cause organique", "Évaluation psychiatrique", "Orientation"],
    ["Somatique", "Psychiatre"],
    "Urgences",
    "Accueil aux urgences générales avec une équipe de psychiatrie dédiée : examen somatique pour éliminer une cause organique, puis évaluation psychiatrique, puis orientation (retour à domicile avec suivi en CMP, hospitalisation libre ou sans consentement). Le SAMU-centre 15 régule les urgences à domicile.",
    AESP, saisie=ordre("Éliminer une cause organique", "Évaluation psychiatrique", "Orientation")))
C(Carte("opsy-o-lia1", "062-05", "prises-en-charge", "Psychiatrie de liaison", "unique", 3,
    "Psychiatrie de liaison : définition ?",
    ["Interventions dans les services somatiques"],
    ["Hôpital général", "Avis"],
    "Liaison",
    "La psychiatrie de liaison intervient dans les services de médecine, chirurgie et obstétrique de l’hôpital général : avis diagnostique, aide à la prise en charge, soutien aux équipes ; les équipes de liaison en addictologie (ELSA) ont un rôle analogue.",
    AESP, saisie=unique("+Interventions dans les services somatiques", "Consultations au CMP de secteur", "Hospitalisations sans consentement", "Visites à domicile programmées")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("opsy-l-epi1", "062-01", "seuils", "Poids des troubles psychiatriques", "truefalse", 3,
    "Épidémiologie des troubles psychiques en France : vrai ou faux ?",
    ["Évaluer"],
    ["Population", "Morbidité"],
    "Épidémiologie",
    "Environ un tiers de la population présentera un trouble psychique au cours de la vie ; environ 2 millions de patients sont suivis en psychiatrie. Les troubles psychiques sont une cause majeure d’années vécues avec incapacité et d’arrêts de travail. Espérance de vie réduite de 15 à 20 ans dans les troubles sévères, surtout par comorbidités somatiques.",
    DREES, saisie=vrai_faux("V Espérance de vie réduite de 15 à 20 ans | Espérance de vie réduite de 1 à 2 ans", "V Un tiers au cours de la vie | Un sur cent au cours de la vie", "V Surmortalité surtout somatique | Surmortalité surtout par suicide")))
C(Carte("opsy-l-epi2", "062-01", "seuils", "Patients suivis en psychiatrie", "unique", 3,
    "France : patients suivis en psychiatrie par an ?",
    ["≈ 2 millions"],
    ["Population", "File active"],
    "Ordre de grandeur",
    "Environ 2 millions de patients sont suivis chaque année en psychiatrie (établissements) ; les troubles psychiques sont le premier poste de dépenses de l’Assurance maladie par pathologie.",
    DREES, saisie=unique("+≈ 2 millions", "≈ 200 000", "≈ 20 millions", "≈ 500 000")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("opsy-a-ms1", "062-04", "prises-en-charge", "Structures médico-sociales en psychiatrie", "match", 3,
    "Structure médico-sociale et public : appariez.",
    ["Appariement"],
    ["Handicap psychique", "Hors secteur"],
    "Médico-social",
    "Maisons d’accueil spécialisées (MAS) et foyers d’accueil médicalisés (FAM) : adultes très dépendants. Établissements et services d’aide par le travail (ESAT) : travail protégé. Instituts médico-éducatifs (IME) : enfants. La reconnaissance du handicap psychique date de la loi de 2005.",
    AESP, saisie=appariement(("MAS", "Adultes très dépendants"), ("ESAT", "Travail protégé"), ("IME", "Enfants et adolescents"))))
C(Carte("opsy-a-ms2", "062-04", "sante-publique", "Handicap psychique", "unique", 2,
    "Reconnaissance légale du handicap psychique : année ?",
    ["2005"],
    ["Loi", "Compensation"],
    "Cadre",
    "La loi du 11 février 2005 reconnaît le handicap psychique et ouvre l’accès aux structures médico-sociales et aux droits de compensation (MDPH).",
    AESP, saisie=unique("+2005", "1975", "1990", "2016")))
C(Carte("opsy-a-ms3", "062-04", "prises-en-charge", "Travail protégé", "unique", 3,
    "Handicap psychique stabilisé, travail en milieu protégé : structure ?",
    ["ESAT"],
    ["Insertion", "Emploi"],
    "Médico-social",
    "Les établissements et services d’aide par le travail (ESAT) permettent une activité professionnelle protégée, sur orientation de la CDAPH.",
    AESP, saisie=unique("+ESAT", "CMP", "Hôpital de jour", "UMD")))
C(Carte("opsy-a-mod1", "062-03", "prises-en-charge", "Structures de soins psychiatriques", "match", 3,
    "Structure et fonction : appariez.",
    ["Appariement"],
    ["Secteur", "Ambulatoire"],
    "Structures",
    "CATTP : activités thérapeutiques de groupe quelques heures par semaine. CMPP : consultations pour enfants (difficultés psychologiques et d’apprentissage). CAMSP : dépistage et prise en charge précoce des handicaps avant 6 ans. Maison des adolescents : accueil généraliste des 11-25 ans.",
    AESP, saisie=appariement(("CATTP", "Activités de groupe"), ("CAMSP", "Handicaps avant 6 ans"), ("Maison des adolescents", "Accueil des 11-25 ans"), ("CMPP", "Consultations pour enfants"))))
C(Carte("opsy-a-pen1", "062-06", "prises-en-charge", "Psychiatrie pénitentiaire", "match", 3,
    "Psychiatrie en prison, dispositif et rôle : appariez.",
    ["Appariement"],
    ["Justice", "Prison"],
    "Pénitentiaire",
    "USMP : soins ambulatoires en unité sanitaire en milieu pénitentiaire. SMPR : services médico-psychologiques régionaux (soins plus intensifs). UHSA : hospitalisation en unités hospitalières spécialement aménagées. La prévalence des troubles psychotiques est très élevée en détention.",
    AESP, saisie=appariement(("USMP", "Soins ambulatoires en détention"), ("SMPR", "Service régional de soins"), ("UHSA", "Hospitalisation des détenus"))))
C(Carte("opsy-a-pen2", "062-06", "prises-en-charge", "Hospitalisation d’un détenu", "unique", 3,
    "Détenu nécessitant une hospitalisation psychiatrique : unité ?",
    ["UHSA"],
    ["Prison", "Sécurisé"],
    "Pénitentiaire",
    "Les unités hospitalières spécialement aménagées (UHSA) accueillent les détenus nécessitant une hospitalisation psychiatrique, avec ou sans consentement.",
    AESP, saisie=unique("+UHSA", "CATTP", "CMPP", "EHPAD")))
C(Carte("opsy-a-ger1", "062-06", "prises-en-charge", "Psychogériatrie", "truefalse", 3,
    "Offre spécifique en psychiatrie : vrai ou faux ?",
    ["Évaluer"],
    ["Âgés", "Détenus"],
    "Offre",
    "Des équipes mobiles de psychogériatrie interviennent au domicile et en EHPAD. En milieu pénitentiaire, la prévalence des troubles psychotiques est très élevée, prise en charge par USMP, SMPR et UHSA.",
    AESP, saisie=vrai_faux("V Équipes mobiles en EHPAD | Psychogériatrie limitée à l’hôpital", "V Psychoses très fréquentes en détention | Psychoses rares en détention", "V UHSA pour les détenus | UHSA pour les enfants")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("opsy-y2-ms1", "062-04", "sante-publique", "Structures médico-sociales", "match", 2,
    "Associer chaque structure médico-sociale à son public.",
    ["Appariement"],
    ["Autonomie", "MDPH"],
    "Structures",
    "La notification MDPH ouvre l’accès aux structures médico-sociales : instituts médico-éducatifs (enfants), établissements et services d’aide par le travail (ESAT), maisons d’accueil spécialisées (adultes très dépendants), foyers d’accueil médicalisés, SAMSAH.",
    AESP, saisie=appariement(("IME", "Enfant en situation de handicap"), ("ESAT", "Activité professionnelle protégée"), ("MAS", "Adulte très dépendant"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("opsy-e3-off1", "062-05", "sante-publique", "Offre de soins psychiatriques", "match", 2,
    "Structure et mission : appariez.",
    ["Appariement"],
    ["Psychiatrie", "Offre de soins"],
    "Structures",
    "Offre de soins psychiatriques : CMP (pivot du secteur, consultations ambulatoires gratuites), CMPP, psychiatrie de liaison (interventions dans les services somatiques), urgences psychiatriques (CAC, psychiatre aux urgences), addictologie : CSAPA (soins), CAARUD (réduction des risques), ELSA (équipe de liaison hospitalière), CJC (jeunes consommateurs).",
    AESP, saisie=appariement(("CMP", "Consultations du secteur"), ("CAARUD", "Réduction des risques"), ("ELSA", "Liaison en addictologie hospitalière"), ("CJC", "Jeunes consommateurs"))))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-062-01", "062-02", "sante-publique", "Organisation psychiatrique", "unique", 7,
    "Quelle structure de secteur reçoit en ambulatoire sans hospitaliser ?",
    ["CMP"],
    ["Consultations gratuites", "Infirmiers, psychologues"],
    "Acteur",
    "CATTP, hôpital de jour ensuite.",
    ("AESP · Référentiel de psychiatrie, item 62 Offre de soins en psychiatrie", "https://www.asso-aesp.fr"), saisie=unique("+CMP", "UMJ", "USLD", "UMD")))
