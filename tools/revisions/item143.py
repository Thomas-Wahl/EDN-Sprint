"""Item 143 · Aspects spécifiques des soins palliatifs en réanimation."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SRLF = ("SRLF · Limitation et arrêt des traitements en réanimation adulte, actualisation des recommandations (2010) ; loi n° 2016-87 du 2 février 2016", "https://www.srlf.org")
CSP = ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[143], theme={143: "prevention"}, icone={143: "care"}, etiquette={143: "Soins palliatifs en réanimation"})
C = LOT.cartes.append

C(Carte("larea-processus", "143-01", "prises-en-charge", "Processus de limitation ou d’arrêt thérapeutique", "order", 2,
    "Ordonnez le processus de LAT chez un patient hors d’état de s’exprimer.",
    ["Volonté, collégialité, décision motivée, information"],
    ["Directives", "Collégiale"],
    "Processus",
    "Patient hors d’état d’exprimer sa volonté : 1) rechercher sa volonté (directives anticipées, qui s’imposent sauf urgence vitale le temps d’évaluer ou si elles sont manifestement inappropriées ; à défaut, témoignage de la personne de confiance, puis de la famille ou des proches) ; 2) procédure collégiale : concertation avec l’équipe soignante et avis motivé d’au moins un médecin consultant sans lien hiérarchique ; 3) décision prise par le médecin en charge du patient, motivée et inscrite dans le dossier ; 4) information de la personne de confiance ou des proches ; 5) mise en œuvre avec soins de confort, analgésie et sédation adaptées, accompagnement des proches.",
    CSP, saisie=ordre("Rechercher les directives anticipées", "Recueillir le témoignage de la personne de confiance", "Procédure collégiale avec consultant extérieur", "Décision motivée du médecin en charge", "Information des proches et soins de confort")))
C(Carte("larea-regles", "143-01", "prises-en-charge", "Processus de limitation ou d’arrêt thérapeutique", "truefalse", 2,
    "Limitation et arrêt des thérapeutiques en réanimation : vrai ou faux ?",
    ["La décision finale revient au médecin en charge"],
    ["Famille", "Sédation"],
    "Règles",
    "Chez le patient incapable de s’exprimer, la décision de LAT revient au médecin en charge, après procédure collégiale ; les proches sont consultés pour témoigner de la volonté du patient, pas pour décider à sa place. Un patient conscient peut refuser tout traitement : le médecin l’informe des conséquences et respecte sa décision après un délai raisonnable. La nutrition et l’hydratation artificielles sont des traitements. Une sédation profonde et continue maintenue jusqu’au décès, associée à une analgésie, peut accompagner l’arrêt des traitements de maintien en vie (loi Claeys-Leonetti 2016). Les soins de confort sont toujours poursuivis.",
    SRLF, saisie=vrai_faux("V La décision revient au médecin en charge | La décision revient à l’équipe paramédicale", "V La nutrition artificielle est un traitement | La nutrition artificielle n’est pas un traitement", "V Les soins de confort sont maintenus | Les soins de confort sont arrêtés", "F La famille décide à la place du patient | La famille est consultée sans décider", "F L’avis d’un consultant extérieur est facultatif | L’avis d’un consultant extérieur est requis")))
C(Carte("larea-obstination", "143-02", "prises-en-charge", "Obstination déraisonnable", "multi", 2,
    "Situations d’obstination déraisonnable en réanimation ?",
    ["Traitements inutiles ou disproportionnés"],
    ["Absence d’espoir", "Patient"],
    "Obstination déraisonnable",
    "Obstination déraisonnable : actes inutiles, disproportionnés ou n’ayant d’autre effet que le seul maintien artificiel de la vie (art. L. 1110-5-1 CSP). Situations : défaillances multiviscérales réfractaires malgré un traitement maximal, pronostic neurologique catastrophique (coma post-anoxique, AVC massif), maladie chronique évoluée sans projet thérapeutique, qualité de vie future jugée inacceptable par le patient, poursuite contre la volonté exprimée du patient.",
    CSP, saisie=multiple("+Défaillance multiviscérale réfractaire au traitement maximal", "Coma post-anoxique de bon pronostic", "+Poursuite contre la volonté exprimée du patient", "+Maintien artificiel de la vie sans objectif", "Antibiothérapie d’une pneumopathie chez un patient jeune", "Ventilation d’un asthme aigu grave")))
C(Carte("larea-non-admission", "143-03", "prises-en-charge", "Non-admission en réanimation", "multi", 3,
    "Principes justifiant une non-admission en réanimation ?",
    ["Absence de bénéfice attendu, refus du patient"],
    ["Proportionnalité", "Collégialité"],
    "Non-admission",
    "La non-admission se justifie lorsque la réanimation n’apporterait pas de bénéfice au patient : pronostic très défavorable malgré la réanimation (comorbidités lourdes, fragilité, dépendance sévère, maladie terminale), ou à l’inverse état ne nécessitant pas de suppléance, ou refus exprimé par le patient ou ses directives anticipées. Elle respecte les principes de bienfaisance, de non-malfaisance, d’autonomie et de justice. Décision médicale, idéalement anticipée et collégiale, tracée dans le dossier, avec mise en place de soins palliatifs ou d’une prise en charge adaptée hors réanimation.",
    SRLF, saisie=multiple("+Absence de bénéfice attendu", "+Refus exprimé par le patient", "+Directives anticipées refusant la réanimation", "Décision orale non tracée", "Âge supérieur à 80 ans", "Demande de la famille contre l’avis médical")))

# --- variantes 2026-12 ---
C(Carte("larea-v-coll", "143-01", "sante-publique", "Processus de limitation thérapeutique", "single", 6,
    "Patient hors d’état de s’exprimer : qui décide l’arrêt des traitements ?",
    ["Médecin, après collégialité"],
    ["Procédure", "Avis", "Responsabilité"],
    "Décision médicale",
    "Processus de LAT : rechercher la volonté du patient (directives anticipées, personne de confiance, famille), procédure collégiale (avis motivé d’au moins un médecin consultant extérieur, équipe), décision prise par le médecin en charge, motivée et tracée, information des proches, soins palliatifs maintenus.",
    CSP, saisie=unique("+Médecin, après collégialité", "La famille", "Le juge", "La personne de confiance")))
C(Carte("larea-v-nonadm", "143-03", "sante-publique", "Non-admission en réanimation", "truefalse", 6,
    "Non-admission en réanimation : vrai ou faux ?",
    ["Bénéfice nul, refus du patient"],
    ["Pronostic", "Volonté", "Âge"],
    "Proportionnalité",
    "Principes de non-admission : absence de bénéfice attendu (pronostic, état antérieur), refus exprimé du patient, obstination déraisonnable. Décision collégiale, tracée. L’âge ne suffit pas à justifier une non-admission.",
    SRLF, saisie=vrai_faux("V L’absence de bénéfice attendu justifie une non-admission | L’absence de bénéfice attendu impose l’admission",
                           "V Le refus du patient est respecté | Le refus du patient est ignoré",
                           "F L’âge suffit à justifier la non-admission | L’âge ne suffit pas à justifier la non-admission")))
C(Carte("larea-v-obst", "143-02", "sante-publique", "Obstination déraisonnable", "single", 6,
    "Traitements inutiles ou disproportionnés, maintenant artificiellement la vie ?",
    ["Obstination déraisonnable"],
    ["Acharnement", "Proportion", "Claeys-Leonetti"],
    "À éviter",
    "Obstination déraisonnable (acharnement thérapeutique) : actes inutiles, disproportionnés ou n’ayant d’autre effet que le maintien artificiel de la vie. La loi permet de les suspendre ou de ne pas les entreprendre, en maintenant les soins de confort.",
    CSP, saisie=unique("+Obstination déraisonnable", "Sédation profonde et continue", "Euthanasie", "Soins palliatifs de confort")))
C(Carte("larea-w-proc1", "143-01", "methodologie", "Processus de limitation", "single", 6,
    "Limitation des traitements, patient inconscient : nature de la décision ?",
    ["Prise après procédure collégiale"],
    ["Équipe", "Consultant extérieur", "Traçabilité"],
    "Mode de décision",
    "Patient hors d’état d’exprimer sa volonté : décision de limitation ou d’arrêt prise par le médecin en charge à l’issue d’une procédure collégiale (équipe soignante et au moins un médecin consultant sans lien hiérarchique), après consultation des directives anticipées, de la personne de confiance ou des proches ; motifs tracés dans le dossier.",
    CSP, saisie=unique("+Prise après procédure collégiale", "Prise par la famille", "Prise par le directeur", "Prise par l’infirmier de garde")))
C(Carte("larea-w-proc2", "143-01", "prises-en-charge", "Processus de limitation", "single", 6,
    "Après une décision d’arrêt des traitements : soin à maintenir ?",
    ["Soins palliatifs et confort"],
    ["Sédation", "Douleur", "Accompagnement"],
    "Continuité",
    "L’arrêt des traitements de suppléance n’est pas un arrêt des soins : soulagement de la douleur et de la souffrance, sédation proportionnée ou profonde et continue si indiquée, accompagnement du patient et des proches.",
    SRLF, saisie=unique("+Soins palliatifs et confort", "Arrêt des soins de nursing", "Ventilation intensifiée", "Transfusions quotidiennes")))
C(Carte("larea-w-nonadm", "143-03", "methodologie", "Non-admission en réanimation", "single", 6,
    "Non-admission en réanimation : critère principal ?",
    ["Bénéfice attendu faible"],
    ["Proportionnalité", "Pronostic", "Volonté"],
    "Principe",
    "Non-admission en réanimation : justifiée si le bénéfice attendu est nul ou disproportionné (pronostic, comorbidités, qualité de vie antérieure) ou si le patient l’a refusé ; décision médicale argumentée, collégiale si possible, tracée, avec poursuite des soins adaptés.",
    SRLF, saisie=unique("+Bénéfice attendu faible", "Âge supérieur à 80 ans", "Manque de lits disponibles", "Absence de famille présente")))
C(Carte("larea-w-obst", "143-02", "maladies", "Obstination déraisonnable", "single", 6,
    "Obstination déraisonnable : définition légale ?",
    ["Actes inutiles ou disproportionnés"],
    ["Loi Leonetti", "Acharnement", "Proportionnalité"],
    "Notion légale",
    "Obstination déraisonnable (CSP L1110-5-1) : actes inutiles, disproportionnés ou n’ayant d’autre effet que le maintien artificiel de la vie ; ils peuvent être suspendus ou ne pas être entrepris, selon la volonté du patient ou après procédure collégiale.",
    CSP, saisie=unique("+Actes inutiles ou disproportionnés", "Refus de soins du patient", "Euthanasie", "Sédation profonde")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("larea-u-od1", "143-02", "sante-publique", "Obstination déraisonnable", "multi", 5,
    "Réanimation : situations pouvant relever de l’obstination déraisonnable ?",
    ["Maladie chronique évoluée sans projet", "Qualité de vie jugée inacceptable", "Traitement inutile ou disproportionné"],
    ["Thérapeutique", "Volonté", "Proportion"],
    "Situations",
    "Obstination déraisonnable (article L.1110-5-1 du CSP) : traitements inutiles, disproportionnés ou n’ayant d’autre effet que le maintien artificiel de la vie ; par exemple maladie chronique évoluée sans projet thérapeutique, qualité de vie future jugée inacceptable par le patient. Limitation ou arrêt après procédure collégiale, en maintenant les soins de confort.",
    SRLF, saisie=multiple("+Maladie chronique évoluée sans projet", "+Qualité de vie jugée inacceptable", "+Traitement inutile ou disproportionné", "Choc septique récent répondant au traitement", "Pneumonie chez un jeune sans antécédent")))
C(Carte("larea-u-od2", "143-02", "sante-publique", "Arrêt des traitements", "single", 5,
    "Patient non communicant en réanimation : comment décider l’arrêt des traitements ?",
    ["Procédure collégiale"],
    ["Directives anticipées", "Équipe", "Consultant"],
    "Procédure",
    "Chez un patient hors d’état d’exprimer sa volonté, la limitation ou l’arrêt des traitements est décidé après une procédure collégiale (avis motivé d’un consultant, recueil des directives anticipées ou du témoignage de la personne de confiance), en maintenant les soins de confort.",
    CSP, saisie=unique("+Procédure collégiale", "Décision du réanimateur de garde, sans avis", "Accord du directeur de l’hôpital", "Décision de la famille")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("larea-j-nad1", "143-03", "methodologie", "Non-admission en réanimation", "truefalse", 5,
    "Décision de non-admission en réanimation : vrai ou faux ?",
    ["Décision collégiale, tracée, réévaluable"],
    ["Proportionnalité", "Directives anticipées"],
    "Éthique",
    "La non-admission repose sur l’absence de bénéfice attendu (pronostic très défavorable malgré la réanimation) ou le refus du patient (directives anticipées, personne de confiance) ; décision collégiale, tracée dans le dossier, avec poursuite d’une prise en charge adaptée hors réanimation.",
    SRLF, saisie=vrai_faux("V Le refus exprimé du patient justifie une non-admission | Le refus exprimé du patient ne compte pas en urgence",
                          "V La décision est tracée dans le dossier | La décision reste orale pour préserver la famille",
                          "F L’âge isolé justifie la non-admission | L’âge isolé ne justifie pas la non-admission")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("larea-b-pro1", "143-01", "prises-en-charge", "Refus de traitement", "single", 5,
    "Patient conscient refusant un traitement vital : conduite ?",
    ["Respecter après délai raisonnable"],
    ["Information", "Réitération"],
    "Loi",
    "Un patient conscient peut refuser tout traitement : le médecin l’informe des conséquences, lui laisse un délai raisonnable pour réitérer, puis respecte sa décision et assure les soins de confort (loi Claeys-Leonetti 2016).",
    CSP, saisie=unique("+Respecter après délai raisonnable", "Traiter malgré le refus", "Saisir le juge des tutelles", "Demander l’accord de la famille")))
C(Carte("larea-b-pro2", "143-01", "prises-en-charge", "Directives anticipées", "single", 4,
    "Directives anticipées en réanimation : valeur ?",
    ["S’imposent au médecin"],
    ["Urgence vitale", "Inappropriées"],
    "Portée",
    "Les directives anticipées s’imposent au médecin, sauf en urgence vitale le temps d’évaluer la situation, ou si elles sont manifestement inappropriées (décision collégiale).",
    CSP, saisie=unique("+S’imposent au médecin", "Simple avis consultatif", "Valables un an seulement", "Remplacées par l’avis de la famille")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("larea-n2-obs1", "143-02", "prises-en-charge", "Obstination déraisonnable en réanimation", "multiple", 3,
    "Réanimation : situations évocatrices d’obstination déraisonnable ?",
    ["Coma post-anoxique de pronostic catastrophique", "Défaillances multiples réfractaires"],
    ["Réanimation", "Fin de vie"],
    "Situations",
    "Traitements inutiles, disproportionnés ou n’ayant d’autre effet que le seul maintien artificiel de la vie (CSP L1110-5-1) : coma post-anoxique de pronostic neurologique catastrophique, défaillances multiples réfractaires ; limitation après procédure collégiale avec avis motivé d’un consultant, en maintenant les soins de confort.",
    SRLF, saisie=multiple("+Coma post-anoxique de pronostic catastrophique", "+Défaillances multiples réfractaires", "Pneumonie en voie de guérison", "Choc septique répondant au remplissage")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("larea-r2-nad1", "143-03", "prises-en-charge", "Non-admission en réanimation", "truefalse", 3,
    "Non-admission en réanimation : motifs et suites, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Éthique", "Pronostic"],
    "Triage",
    "La non-admission se justifie si le pronostic est très défavorable malgré la réanimation ou, à l’inverse, si l’état ne nécessite pas de suppléance. Décision médicale argumentée, collégiale si possible, respectant bienfaisance, non-malfaisance et autonomie (volontés du patient), tracée, avec poursuite d’une prise en charge adaptée hors réanimation (soins palliatifs si besoin).",
    SRLF, saisie=vrai_faux("V Décision argumentée et tracée | Décision orale non tracée", "V Prise en charge poursuivie hors réa | Retour à domicile sans suivi", "V État trop peu grave : motif possible | Âge avancé : motif suffisant")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("larea-b3-cons1", "143-02", "sante-publique", "Procédure collégiale : consultant", "unique", 2,
    "Limitation en réanimation : avis requis dans la procédure collégiale ?",
    ["Confrère sans lien hiérarchique"],
    ["Réanimation", "Fin de vie"],
    "Avis",
    "Obstination déraisonnable (article L.1110-5-1 du CSP) : actes inutiles, disproportionnés ou n’ayant d’autre effet que le seul maintien artificiel de la vie. Patient non communicant : recueil des directives anticipées, avis de la personne de confiance ou des proches ; limitation après procédure collégiale avec avis motivé d’un consultant sans lien hiérarchique, en maintenant les soins de confort.",
    CSP, saisie=unique("+Confrère sans lien hiérarchique", "Juge des tutelles", "Directeur de l’hôpital", "Médecin traitant désigné par la famille")))
C(Carte("larea-b3-nonad1", "143-03", "sante-publique", "Non-admission en réanimation : suites", "truefalse", 2,
    "Non-admission en réanimation : justification et suites, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Réanimation", "Décision"],
    "Non-admission",
    "La non-admission se justifie si le pronostic est très défavorable malgré la réanimation (bénéfice attendu nul ou faible), ou à l’inverse état ne nécessitant pas de suppléance, ou refus du patient ; décision collégiale tracée, avec poursuite des soins adaptés et mise en place de soins palliatifs si besoin ; elle respecte les principes de bienfaisance, non-malfaisance, autonomie et justice.",
    SRLF, saisie=vrai_faux("V Soins palliatifs si besoin | Arrêt de tout soin", "V Décision tracée | Décision orale non tracée", "V Refus du patient respecté | Refus du patient ignoré")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("larea-g3-col1", "143-03", "sante-publique", "Non-admission en réanimation : procédure", "multiple", 2,
    "Décision de non-admission en réanimation : éléments de la procédure ?",
    ["Recherche des directives anticipées", "Procédure collégiale", "Traçabilité dans le dossier"],
    ["Réanimation", "Éthique"],
    "Procédure",
    "Non-admission en réanimation : décision fondée sur le bénéfice attendu, la volonté du patient (directives anticipées, personne de confiance), procédure collégiale, traçabilité dans le dossier, réévaluation possible, poursuite des soins et accompagnement (soins palliatifs).",
    SRLF, saisie=multiple("+Recherche des directives anticipées", "+Procédure collégiale", "+Traçabilité dans le dossier", "Accord écrit de la famille", "Décision prise seule par l’infirmier")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("larea-h3-obs1", "143-02", "sante-publique", "Obstination déraisonnable : loi", "multiple", 2,
    "Obstination déraisonnable : principes légaux ?",
    ["Procédure collégiale", "Recherche des directives anticipées", "Maintien des soins de confort"],
    ["Réanimation", "Loi"],
    "Loi",
    "Obstination déraisonnable (acharnement thérapeutique) : actes inutiles, disproportionnés ou n’ayant d’autre effet que le maintien artificiel de la vie (article L.1110-5-1 du CSP) ; limitation ou arrêt après procédure collégiale avec avis motivé d’un consultant sans lien hiérarchique, recueil des directives anticipées, du témoignage de la personne de confiance ou des proches, en maintenant les soins de confort.",
    CSP, saisie=multiple("+Procédure collégiale", "+Recherche des directives anticipées", "+Maintien des soins de confort", "Accord écrit de la famille suffisant", "Arrêt des soins de confort")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("larea-m3-obs1", "143-02", "sante-publique", "Obstination déraisonnable", "truefalse", 2,
    "Obstination déraisonnable en réanimation : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fin de vie", "Loi"],
    "Obstination",
    "Article L.1110-5-1 du CSP : les actes ne doivent pas être poursuivis par une obstination déraisonnable (acharnement thérapeutique) lorsqu’ils apparaissent inutiles, disproportionnés ou n’ayant d’autre effet que le maintien artificiel de la vie : ils peuvent être suspendus ou ne pas être entrepris ; patient hors d’état d’exprimer sa volonté : limitation après procédure collégiale avec avis motivé d’un consultant sans lien hiérarchique, en tenant compte des directives anticipées, à défaut du témoignage de la personne de confiance, de la famille ; exemple : défaillances multiviscérales réfractaires malgré un traitement maximal.",
    CSP, saisie=vrai_faux("V Consultant sans lien hiérarchique | Consultant choisi dans l’équipe sous l’autorité du chef", "V Traitements suspendus ou non entrepris | Traitements maintenus par principe", "F Décision prise par la famille | Procédure collégiale")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("larea-t3-eth1", "143-03", "sante-publique", "Non-admission : principes", "multiple", 2,
    "Non-admission en réanimation : principes éthiques invoqués ?",
    ["Bienfaisance", "Non-malfaisance", "Justice distributive"],
    ["Éthique", "Réanimation"],
    "Principes",
    "La non-admission se justifie si le pronostic est très défavorable malgré la réanimation (comorbidités lourdes, souhait du patient), ou à l’inverse état ne nécessitant pas de suppléance ; elle respecte les principes de bienfaisance, de non-malfaisance, d’autonomie et de justice distributive ; décision collégiale, tracée, avec soins adaptés.",
    SRLF, saisie=multiple("+Bienfaisance", "+Non-malfaisance", "+Justice distributive", "Volonté de la famille", "Rentabilité du service")))

# --- questions nouvelles v69 ---
C(Carte("v69-143-01", "143-01", "sante-publique", "Trace de la décision", "unique", 3,
    "Arrêt des traitements décidé : où en écrire les motifs ?",
    ["Dossier du patient"],
    ["Avis recueillis notés", "Accès de la famille"],
    "Traçabilité",
    "Avis, arguments, décision motivée et information des proches sont inscrits dans le dossier médical : c’est une obligation légale.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Dossier du patient", "Registre de la mairie", "Ordonnance de sortie", "Courrier à l’assurance")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-143-01", "143-01", "sante-publique", "Limitation des traitements", "unique", 5,
    "Procédure collégiale : qui consulter hors du service ?",
    ["Un médecin sans lien hiérarchique"],
    ["Avis motivé", "Consultant"],
    "Acteur",
    "La loi exige l’avis motivé d’au moins un médecin extérieur, sans lien hiérarchique.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Un médecin sans lien hiérarchique", "Le préfet", "Un juge", "Le directeur")))
C(Carte("v70-143-02", "143-01", "sante-publique", "Limitation des traitements", "unique", 5,
    "Limitation des traitements : rôle de la famille d’un patient inconscient ?",
    ["Témoigner de sa volonté"],
    ["Personne de confiance d’abord", "Avis consultatif"],
    "Santé publique",
    "Personne de confiance, sinon famille : elles témoignent, le médecin décide.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Témoigner de sa volonté", "Décider seule", "Signer un accord", "Aucun")))
C(Carte("v70-143-03", "143-01", "sante-publique", "Limitation des traitements", "unique", 5,
    "Arrêter ou ne pas débuter un traitement : différence éthique ?",
    ["Aucune"],
    ["Loi Claeys-Leonetti", "Obstination déraisonnable"],
    "Santé publique",
    "La loi met sur le même plan limitation, abstention et arrêt.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Aucune", "L’arrêt est interdit", "L’abstention est interdite", "L’arrêt exige un juge")))
C(Carte("v70-143-04", "143-01", "sante-publique", "Limitation des traitements", "unique", 5,
    "Critères de l’obstination déraisonnable : inutile, disproportionné ou ?",
    ["Maintien artificiel de la vie"],
    ["Loi de 2016", "Trois critères"],
    "Santé publique",
    "Actes inutiles, disproportionnés ou n’ayant d’autre effet que le seul maintien artificiel de la vie.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Maintien artificiel de la vie", "Trop coûteux", "Refusé par la mutuelle", "Trop risqué pour l’équipe")))
C(Carte("v70-143-05", "143-01", "medicaments", "Limitation des traitements", "unique", 5,
    "Sédation profonde et continue jusqu’au décès : médicament de choix ?",
    ["Midazolam"],
    ["Titration IV", "Analgésie associée"],
    "Traitement",
    "Midazolam titré jusqu’à Richmond -4/-5, avec antalgique ; jamais de curare.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Midazolam", "Propranolol", "Halopéridol", "Kétamine")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-143-06", "143-01", "methodologie", "Fin de vie en réanimation", "unique", 7,
    "Procédure collégiale : que prévoit la loi si l’équipe soignante est en désaccord ?",
    ["Le médecin tranche et motive"],
    ["Concertation tracée", "Information de la personne de confiance"],
    "Cadre légal",
    "Un second consultant peut être demandé.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Le médecin tranche et motive", "Un vote majoritaire", "L’avis du directeur", "Le tirage au sort")))
C(Carte("v70-143-07", "143-01", "signes", "Fin de vie en réanimation", "unique", 7,
    "Extubation compassionnelle : quel bruit respiratoire anticiper et expliquer aux proches ?",
    ["Râles d’encombrement"],
    ["Scopolamine", "Sans inconfort prouvé"],
    "Sémiologie",
    "Réduire l’hydratation limite l’encombrement.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Râles d’encombrement", "Wheezing d’asthme", "Stridor permanent", "Toux quinteuse")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-143-08", "143-01", "sante-publique", "Fin de vie en réanimation", "unique", 7,
    "Désaccord persistant entre famille et équipe : quel recours juridique d’urgence ?",
    ["Référé-liberté"],
    ["Tribunal administratif", "Décision en 48 heures"],
    "Santé publique",
    "Dans un hôpital public.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Référé-liberté", "Plainte au conseil de l’ordre seul", "Cour d’assises", "Prud’hommes")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-143-09", "143-03", "signes", "Réanimation", "unique", 7,
    "Admission en réanimation : quel état antérieur pèse le plus ?",
    ["Autonomie"],
    ["Fragilité clinique", "Avant l’épisode aigu"],
    "Sémiologie",
    "Échelle de fragilité clinique.",
    ("SRLF · Limitation et arrêt des traitements en réanimation adulte, actualisation des recommandations (2010) ; loi n° 2016-87 du 2 février 2016", "https://www.srlf.org"), saisie=unique("+Autonomie", "Profession", "Niveau de revenus", "Poids")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-143-10", "143-01", "sante-publique", "Limitation des traitements", "unique", 7,
    "Limitation décidée : quel recours pour une famille en désaccord ?",
    ["Juge administratif en référé"],
    ["Hôpital public", "Affaire Lambert"],
    "Santé publique",
    "Délai laissé à la famille avant l’application.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Juge administratif en référé", "Conseil départemental de l’Ordre", "Médiateur de la République", "Agence de santé")))
C(Carte("v71-143-01", "143-02", "sante-publique", "Vocabulaire légal", "unique", 4,
    "« Acharnement thérapeutique » : quel terme emploie la loi ?",
    ["Obstination déraisonnable"],
    ["Actes inutiles ou disproportionnés", "Loi de 2016"],
    "Terme",
    "Les actes peuvent être suspendus ou non entrepris, les soins de confort sont maintenus.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Obstination déraisonnable", "Non-assistance", "Aléa thérapeutique", "Sédation profonde")))
C(Carte("v71-143-02", "143-01", "prises-en-charge", "Qui tranche ?", "unique", 3,
    "Malade inconscient, traitements devenus vains : à qui revient la décision d’arrêt ?",
    ["Médecin, après collégialité"],
    ["Loi Claeys-Leonetti", "Volonté recherchée"],
    "Décideur",
    "La famille témoigne, elle ne décide pas.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Médecin, après collégialité", "Personne de confiance seule", "Famille réunie à l’unanimité", "Directeur de l’hôpital")))
C(Carte("v71-143-03", "143-01", "sante-publique", "Plusieurs regards", "unique", 2,
    "Arrêter un respirateur chez un malade sédaté : quelle procédure impose la loi ?",
    ["Collégiale"],
    ["Avis d’un confrère extérieur", "Traçabilité"],
    "Procédure",
    "Un consultant sans lien hiérarchique donne son avis.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Collégiale", "Judiciaire", "Notariale", "Administrative")))
C(Carte("v71-143-04", "143-01", "prises-en-charge", "Arrêter sans abandonner", "unique", 1,
    "Ventilation arrêtée : quelle prise en charge continue jusqu’au bout ?",
    ["Soins palliatifs et confort"],
    ["Dyspnée et douleur traitées", "Présence des proches"],
    "Prise en charge",
    "L’arrêt ne signifie jamais l’abandon.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Soins palliatifs et confort", "Antibiotiques à large spectre", "Dialyse quotidienne", "Nutrition hypercalorique")))
C(Carte("v71-143-05", "143-01", "sante-publique", "Non, je ne veux pas", "unique", 3,
    "Témoin de Jéhovah lucide, transfusion refusée : quelle attitude légale ?",
    ["Respecter après délai raisonnable"],
    ["Informer des conséquences", "Volonté réitérée"],
    "Attitude",
    "Le malade doit réitérer sa volonté.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Respecter après délai raisonnable", "Traiter de force si la mort menace", "Demander l’accord du conjoint", "Faire sortir le malade aussitôt")))
C(Carte("v71-143-06", "143-01", "sante-publique", "Écrit il y a deux ans", "unique", 3,
    "Volontés écrites d’un malade devenu comateux : quelle force ont-elles ?",
    ["S’imposent au médecin"],
    ["Exceptions : urgence vitale, texte inapproprié", "Révocables"],
    "Force",
    "Deux exceptions : urgence vitale et texte manifestement inapproprié.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+S’imposent au médecin", "Simple avis sans portée", "Valables trois ans seulement", "Soumises au vote des proches")))
C(Carte("v71-143-07", "143-01", "sante-publique", "Laisser une trace", "unique", 2,
    "Limitation thérapeutique : où consigner l’avis du consultant et les raisons ?",
    ["Dossier du patient"],
    ["Traçabilité", "Accessible en cas de litige"],
    "Support",
    "La famille peut en demander communication.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Dossier du patient", "Registre de la mairie", "Carnet de santé des enfants", "Courrier adressé à l’ARS")))
C(Carte("v71-143-08", "143-01", "prises-en-charge", "Un regard indépendant", "unique", 4,
    "Réunion avant un arrêt de traitement : quel avis extérieur exige la loi ?",
    ["Un médecin sans lien hiérarchique"],
    ["Avis motivé", "Second avis possible"],
    "Consultant",
    "Un deuxième avis peut être demandé.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Un médecin sans lien hiérarchique", "Un avocat du patient", "Un représentant du culte", "Le chef de service lui-même")))
C(Carte("v71-143-09", "143-01", "sante-publique", "Parler pour lui", "unique", 3,
    "Malade comateux sans écrit : qu’attend-on de ses proches ?",
    ["Témoigner de sa volonté"],
    ["Pas de vote", "Personne de confiance prioritaire"],
    "Rôle",
    "La personne de confiance est entendue en premier.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Témoigner de sa volonté", "Signer la décision d’arrêt", "Choisir le jour du décès", "Payer les frais de séjour")))
C(Carte("v71-143-10", "143-01", "sante-publique", "Trois critères", "unique", 4,
    "Actes inutiles, disproportionnés : quel troisième cas la loi nomme-t-elle ?",
    ["Maintien artificiel de la vie"],
    ["Obstination déraisonnable", "Seul effet obtenu"],
    "Critère",
    "Il suffit que ce soit le seul effet obtenu.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Maintien artificiel de la vie", "Traitement non remboursé", "Patient de plus de 90 ans", "Hospitalisation de plus d’un mois")))
C(Carte("v71-143-11", "143-01", "medicaments", "Dormir jusqu’à la fin", "unique", 2,
    "Sédation profonde maintenue jusqu’à la mort : quel produit perfuser d’abord ?",
    ["Midazolam"],
    ["Analgésie associée", "Demi-vie courte"],
    "Produit",
    "Un opioïde lui est associé.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Midazolam", "Chlorure de potassium", "Succinylcholine", "Naloxone")))
C(Carte("v71-143-12", "143-01", "sante-publique", "Avis partagés", "unique", 5,
    "Avis divergents dans l’équipe soignante sur une limitation : comment la décision est-elle prise ?",
    ["Le médecin tranche et motive"],
    ["Avis tous écrits", "Consultant extérieur"],
    "Règle",
    "Les avis divergents sont consignés.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Le médecin tranche et motive", "Le tribunal est saisi d’office", "La majorité l’emporte", "Le directeur décide")))
C(Carte("v71-143-13", "143-01", "signes", "Prévenir l’entourage", "unique", 4,
    "Retrait du tube en fin de vie : quel phénomène sonore expliquer à la famille ?",
    ["Râles d’encombrement"],
    ["Scopolamine", "Peu gênants pour le malade"],
    "Phénomène",
    "La scopolamine peut les réduire.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Râles d’encombrement", "Sifflement expiratoire de l’asthme", "Hoquet permanent", "Toux aboyante")))
C(Carte("v71-143-14", "143-01", "sante-publique", "Deux gestes, une morale", "unique", 4,
    "Ne pas intuber ou retirer le tube : que valent ces deux choix éthiquement ?",
    ["Aucune différence"],
    ["Même intention", "Ressenti des soignants variable"],
    "Comparaison",
    "Les soignants les vivent pourtant différemment.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Aucune différence", "Le retrait équivaut à un homicide", "L’abstention est interdite", "Le retrait exige un juge")))
C(Carte("v71-143-15", "143-03", "prises-en-charge", "Avant la maladie", "unique", 1,
    "Admettre un sujet âgé en réanimation : que demande-t-on d’abord aux proches ?",
    ["Autonomie"],
    ["Activités du quotidien", "Un mois plus tôt"],
    "Critère",
    "L’âge seul ne doit pas décider.",
    ("SRLF · Limitation et arrêt des traitements en réanimation adulte, actualisation des recommandations (2010) ; loi n° 2016-87 du 2 février 2016", "https://www.srlf.org"), saisie=unique("+Autonomie", "Lieu de naissance", "Profession passée", "Niveau d’études")))
C(Carte("v71-143-16", "143-02", "prises-en-charge", "Quand continuer n’a plus de sens", "unique", 2,
    "Arrêt cardiaque récupéré, réanimation poursuivie malgré tout : quel état rend cela déraisonnable ?",
    ["Coma post-anoxique de pronostic catastrophique"],
    ["Évaluation multimodale", "Collégialité"],
    "État",
    "Le pronostic repose sur plusieurs examens concordants, à distance de la sédation.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Coma post-anoxique de pronostic catastrophique", "Coma toxique aux benzodiazépines", "Coma hypoglycémique récent", "État de mal épileptique débutant")))
C(Carte("v71-143-17", "143-02", "prises-en-charge", "Le mur thérapeutique", "unique", 2,
    "Réanimation : quelle évolution fait discuter une limitation malgré des soins optimaux ?",
    ["Défaillance multiviscérale réfractaire"],
    ["Aucune amélioration", "Catécholamines croissantes"],
    "Évolution",
    "La décision se prend au cours d’une procédure collégiale.",
    ("Code de la santé publique, art. L. 1110-5-1, L. 1111-11 et R. 4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Défaillance multiviscérale réfractaire", "Défaillance rénale isolée sous dialyse", "Défaillance respiratoire en sevrage", "Infection urinaire résistante")))
C(Carte("v71-143-18", "143-03", "prises-en-charge", "Ce qu’il aurait voulu", "unique", 3,
    "Décision de non-admission en réanimation : quel document rechercher avant de trancher ?",
    ["Les directives anticipées"],
    ["Volonté du patient", "Décision collégiale tracée"],
    "Document",
    "À défaut, on interroge la personne de confiance puis les proches.",
    ("SRLF · Limitation et arrêt des traitements en réanimation adulte, actualisation des recommandations (2010) ; loi n° 2016-87 du 2 février 2016", "https://www.srlf.org"), saisie=unique("+Les directives anticipées", "Le contrat de mutuelle", "Le certificat de décès", "Le bon de transport")))
C(Carte("v71-143-19", "143-03", "sante-publique", "Un lit pour deux", "unique", 3,
    "Non-admission en réanimation : quel principe éthique concerne la répartition des lits ?",
    ["La justice distributive"],
    ["Équité", "Ressources limitées"],
    "Principe",
    "La non-malfaisance vise, elle, à éviter un traitement déraisonnable.",
    ("SRLF · Limitation et arrêt des traitements en réanimation adulte, actualisation des recommandations (2010) ; loi n° 2016-87 du 2 février 2016", "https://www.srlf.org"), saisie=unique("+La justice distributive", "L’autonomie", "La bienfaisance", "La confidentialité")))
