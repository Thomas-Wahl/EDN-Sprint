"""Item 183 · Organisation de la médecine du travail. Prévention des risques professionnels."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CIMT = ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 183", "https://www.chu-rouen.fr/cismef")
INRS = ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr")
LEGI = ("Code du travail · Articles R4624-10 à R4624-34 (suivi individuel de l’état de santé)", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[183], theme={183: "prevention"}, icone={183: "shield"}, etiquette={183: "Médecine du travail"})
C = LOT.cartes.append

C(Carte("smt-spst", "183-01", "sante-publique", "Organisation des services de santé au travail", "truefalse", 2,
    "Services de prévention et de santé au travail : vrai ou faux ?",
    ["Mission exclusivement préventive"],
    ["Prévention", "Indépendance"],
    "Organisation des SPST",
    "Depuis la loi du 2 août 2021, les services de santé au travail sont devenus des services de prévention et de santé au travail (SPST) : autonomes (propres à une grande entreprise) ou interentreprises (SPSTI, la majorité), financés par les employeurs. Leur mission est exclusivement préventive : éviter toute altération de la santé des travailleurs du fait de leur travail. Le médecin du travail est salarié protégé, indépendant dans ses décisions médicales ; il ne soigne pas (sauf urgence) et ne fait pas de contrôle des arrêts maladie.",
    INRS, saisie=vrai_faux("V Leur mission est exclusivement préventive | Leur mission inclut les soins curatifs", "V Ils sont financés par les employeurs | Ils sont financés par l’Assurance maladie", "V Le médecin du travail est indépendant | Le médecin du travail est subordonné à l’employeur", "F Le médecin du travail contrôle les arrêts maladie | Le médecin du travail ne contrôle pas les arrêts maladie", "F Le médecin du travail prescrit les traitements au long cours | Le médecin du travail ne prescrit pas les traitements au long cours")))
C(Carte("smt-tiers-temps", "183-02", "prises-en-charge", "Modes d’action du SPST", "multi", 2,
    "Quels sont les modes d’action du service de santé au travail ?",
    ["Action en milieu de travail, suivi individuel"],
    ["Tiers temps", "Rôle préventif"],
    "Modes d’action",
    "Le SPST agit par : actions en milieu de travail (le « tiers temps » du médecin : visites de postes, études de postes, participation au CSE et à sa commission santé-sécurité, analyse des accidents), suivi individuel de l’état de santé des salariés, conseil auprès de l’employeur, des salariés et de leurs représentants, traçabilité des expositions et veille sanitaire, prévention de la désinsertion professionnelle (cellule PDP).",
    INRS, saisie=multiple("+Actions en milieu de travail", "+Suivi individuel de l’état de santé", "+Conseil à l’employeur et aux salariés", "+Prévention de la désinsertion professionnelle", "Délivrance des arrêts de travail", "Sanction disciplinaire")))
C(Carte("smt-equipe", "183-03", "sante-publique", "Équipe pluridisciplinaire", "multi", 2,
    "Qui compose l’équipe pluridisciplinaire de santé au travail ?",
    ["Médecin, infirmier, IPRP, assistant"],
    ["Intervenants en prévention", "Paramédical"],
    "Outils et équipe",
    "Animée et coordonnée par le médecin du travail, l’équipe pluridisciplinaire comprend : infirmiers en santé au travail, intervenants en prévention des risques professionnels (IPRP : ergonomes, toxicologues, psychologues du travail, ingénieurs, métrologues), assistants de service de santé au travail, médecins collaborateurs et internes. Outils : fiche d’entreprise, visites des lieux de travail, métrologie (mesures de bruit, prélèvements atmosphériques), biométrologie, examens complémentaires, dossier médical en santé au travail.",
    CIMT, saisie=multiple("+Infirmier en santé au travail", "+Ergonome (IPRP)", "+Psychologue du travail (IPRP)", "+Assistant de service de santé au travail", "Médecin-conseil de l’Assurance maladie", "Avocat de l’employeur")))
C(Carte("smt-suivi", "183-04", "prises-en-charge", "Suivi individuel de l’état de santé", "sort", 1,
    "Classez chaque modalité : VIP ou suivi individuel renforcé (SIR) ?",
    ["Examen d’aptitude à l’embauche → SIR"],
    ["Risque particulier", "Aptitude"],
    "Principes du suivi de santé",
    "Visite d’information et de prévention (VIP) : tout salarié, dans les 3 mois suivant la prise de poste, par le médecin ou l’infirmier, renouvelée au maximum tous les 5 ans ; pas d’avis d’aptitude, attestation de suivi. Suivi individuel renforcé (SIR) pour les postes à risques particuliers (amiante, plomb, CMR, rayonnements ionisants, risque hyperbare, chute de hauteur…) : examen médical d’aptitude par le médecin du travail avant l’embauche, renouvelé au maximum tous les 4 ans avec visite intermédiaire à 2 ans. Visites de pré-reprise (arrêt > 30 jours) et de reprise (après maladie > 60 jours, AT > 30 jours, maternité, maladie professionnelle).",
    LEGI, saisie=tri("VIP", "SIR",
        a=["Dans les 3 mois après la prise de poste", "Renouvelée au maximum tous les 5 ans", "Pas d’avis d’aptitude"],
        b=["Examen d’aptitude avant l’embauche", "Exposition à l’amiante ou au plomb", "Renouvelé au maximum tous les 4 ans"])))
C(Carte("smt-documents", "183-05", "methodologie", "Documents du médecin du travail", "multi", 2,
    "Quels documents le médecin du travail rédige-t-il ?",
    ["Fiche d’entreprise, avis d’aptitude ou d’inaptitude"],
    ["Visite des lieux de travail", "Inaptitude"],
    "Documents rédigés",
    "Le médecin du travail rédige : la fiche d’entreprise (risques et effectifs exposés, mise à jour régulière), le dossier médical en santé au travail (DMST), les attestations de suivi (VIP) et avis d’aptitude ou d’inaptitude (SIR, inaptitude après étude de poste et échange avec l’employeur), les propositions d’aménagement de poste, le rapport annuel d’activité, et les certificats de maladie professionnelle ou signalements de maladies à caractère professionnel (MCP). Le DUERP, lui, est rédigé par l’employeur.",
    CIMT, saisie=multiple("+Fiche d’entreprise", "+Avis d’inaptitude", "+Dossier médical en santé au travail", "+Propositions d’aménagement de poste", "Document unique d’évaluation des risques", "Arrêt de travail")))
C(Carte("smt-niveaux", "183-06", "sante-publique", "Niveaux de prévention en santé au travail", "match", 1,
    "Associez chaque action à son niveau de prévention.",
    ["Capotage d’une machine → primaire"],
    ["Primaire", "Tertiaire"],
    "Niveaux de prévention",
    "Prévention primaire : éviter l’apparition de la maladie en supprimant ou réduisant l’exposition (substitution d’un produit CMR, capotage d’une machine bruyante, aspiration à la source, protections individuelles, vaccination contre l’hépatite B des soignants). Secondaire : dépister précocement (audiogramme chez l’exposé au bruit, biométrologie de la plombémie, examen cutané). Tertiaire : limiter les conséquences et éviter la désinsertion (aménagement de poste, reclassement, maintien dans l’emploi). Technique (sur le poste) et médicale (sur la personne) se complètent.",
    INRS, saisie=appariement(("Substitution d’un solvant CMR", "Primaire"), ("Audiogramme chez un salarié exposé au bruit", "Secondaire"), ("Reclassement après lombalgie chronique", "Tertiaire"))))
C(Carte("smt-duerp", "183-07", "methodologie", "Évaluation des risques : le DUERP", "truefalse", 2,
    "Document unique d’évaluation des risques (DUERP) : vrai ou faux ?",
    ["Rédigé par l’employeur, mis à jour annuellement"],
    ["Employeur", "Mise à jour"],
    "Évaluation des risques",
    "L’évaluation des risques est une obligation de l’employeur (Code du travail L4121-3), qui en transcrit les résultats dans le document unique d’évaluation des risques professionnels (DUERP). Démarche : identifier les dangers, analyser les conditions d’exposition par unité de travail, classer les risques, proposer un plan d’action. Mise à jour au moins annuelle (entreprises de 11 salariés ou plus), lors de toute modification importante ou après un accident. Le médecin du travail et le CSE y contribuent mais n’en ont pas la responsabilité.",
    INRS, saisie=vrai_faux("V Il est rédigé sous la responsabilité de l’employeur | Il est rédigé sous la responsabilité du médecin du travail", "V Il est mis à jour au moins une fois par an | Il est mis à jour tous les 10 ans", "V Il est mis à jour après un accident du travail | Il n’est pas modifié après un accident du travail", "F Il est rédigé par le médecin du travail | Il est rédigé par l’employeur", "F Il est facultatif dans les petites entreprises | Il est obligatoire dès le premier salarié")))
C(Carte("smt-pgp", "183-08", "prises-en-charge", "Principes généraux de prévention", "order", 2,
    "Classez ces principes de prévention dans l’ordre de priorité du Code du travail.",
    ["Éviter, évaluer, combattre à la source…"],
    ["Collectif avant individuel", "Source"],
    "Gestion des risques",
    "Les 9 principes généraux de prévention (art. L4121-2) : 1) éviter les risques, 2) évaluer ceux qui ne peuvent être évités, 3) les combattre à la source, 4) adapter le travail à l’homme, 5) tenir compte de l’évolution de la technique, 6) remplacer ce qui est dangereux par ce qui l’est moins, 7) planifier la prévention, 8) donner la priorité aux mesures de protection collective sur les protections individuelles, 9) donner les instructions appropriées aux travailleurs. Les EPI ne viennent qu’en dernier recours.",
    INRS, saisie=ordre("Éviter les risques", "Évaluer les risques inévitables", "Combattre les risques à la source", "Protection collective avant individuelle", "Instructions aux travailleurs")))

# --- variantes 2026-12 ---
C(Carte("smt-v-vip", "183-04", "sante-publique", "Visite d’information et de prévention", "single", 5,
    "Salarié de bureau sans risque particulier : suivi de santé au travail ?",
    ["Visite d’information et de prévention"],
    ["Sans aptitude", "Infirmier", "Cinq ans"],
    "Risque standard",
    "Suivi individuel simple : visite d’information et de prévention (VIP) dans les 3 mois après l’embauche, par le médecin ou un infirmier, sans avis d’aptitude, renouvelée au plus tous les 5 ans. Suivi individuel renforcé (risques particuliers) : examen médical d’aptitude avant l’embauche par le médecin du travail.",
    LEGI, saisie=unique("+Visite d’information et de prévention", "Examen médical d’aptitude avant l’embauche", "Suivi individuel renforcé et annuel", "Visite médicale semestrielle")))
C(Carte("smt-v-sir", "183-04", "sante-publique", "Suivi individuel renforcé", "multi", 6,
    "Expositions relevant d’un suivi individuel renforcé ?",
    ["Amiante, rayonnements, cancérogènes"],
    ["Fibres", "Dosimétrie", "Mutagène"],
    "Risques particuliers",
    "Suivi individuel renforcé pour les postes à risques particuliers : amiante, plomb, agents cancérogènes, mutagènes ou toxiques pour la reproduction, agents biologiques des groupes 3 et 4, rayonnements ionisants, risque hyperbare, chute de hauteur au montage d’échafaudages. Examen d’aptitude à l’embauche.",
    LEGI, saisie=multiple("+Exposition à l’amiante", "+Rayonnements ionisants", "+Agents cancérogènes", "Travail sur écran", "Travail de bureau")))
C(Carte("smt-v-niv", "183-06", "sante-publique", "Niveaux de prévention", "single", 5,
    "Audiométrie de dépistage chez des salariés exposés au bruit : niveau de prévention ?",
    ["Secondaire"],
    ["Précoce", "Détection", "Infraclinique"],
    "Avant les symptômes",
    "Prévention primaire : éviter l’apparition (supprimer ou réduire l’exposition, capotage, protections). Secondaire : dépister tôt (audiométrie, spirométrie, surveillance biologique). Tertiaire : limiter les conséquences (aménagement de poste, reclassement, maintien dans l’emploi).",
    CIMT, saisie=unique("+Secondaire", "Primaire", "Tertiaire", "Quaternaire")))
C(Carte("smt-v-niv2", "183-06", "sante-publique", "Prévention en santé au travail", "match", 6,
    "Associe chaque action en entreprise à son niveau de prévention.",
    ["Primaire, secondaire, tertiaire"],
    ["Source", "Dépistage", "Maintien"],
    "Moment de l’action",
    "Primaire : agir sur le risque avant la maladie (substitution d’un solvant, capotage). Secondaire : détecter une atteinte précoce (spirométrie, audiométrie). Tertiaire : réduire les conséquences d’une maladie installée (aménagement de poste, reclassement).",
    CIMT, saisie=appariement(("Substitution d’un solvant toxique", "Primaire"), ("Spirométrie des salariés exposés", "Secondaire"), ("Aménagement de poste après lombalgie", "Tertiaire"))))
C(Carte("smt-v-pgp", "183-08", "prises-en-charge", "Principes généraux de prévention", "single", 6,
    "Premier principe général de prévention du Code du travail ?",
    ["Éviter les risques"],
    ["Suppression", "Article L4121-2", "Priorité"],
    "En tête de liste",
    "Les 9 principes généraux de prévention (L4121-2) : éviter les risques, évaluer ceux qui ne peuvent être évités, combattre à la source, adapter le travail à l’homme, tenir compte de l’évolution technique, remplacer le dangereux, planifier la prévention, privilégier la protection collective sur l’individuelle, donner les instructions appropriées.",
    INRS, saisie=unique("+Éviter les risques", "Former les salariés", "Évaluer les risques", "Fournir des équipements individuels")))
C(Carte("smt-v-collectif", "183-08", "prises-en-charge", "Gestion des risques", "truefalse", 6,
    "Gestion des risques professionnels : vrai ou faux ?",
    ["Collectif avant individuel, document unique"],
    ["Ordre", "Registre", "Équipement"],
    "Démarche",
    "La démarche de gestion des risques passe par l’évaluation des risques consignée dans le document unique (DUERP), mis à jour régulièrement, et par un plan d’action. Les protections collectives priment sur les équipements de protection individuelle (EPI), qui viennent en dernier recours.",
    INRS, saisie=vrai_faux("V La protection collective prime sur l’individuelle | La protection individuelle prime sur la collective",
                           "V Le document unique recense les risques évalués | Le document unique recense les arrêts maladie",
                           "F Les EPI sont la première mesure à prendre | Les EPI viennent après les mesures collectives")))
C(Carte("smt-w-suivi-delai", "183-04", "sante-publique", "Suivi de santé au travail", "single", 6,
    "Salarié sans risque particulier : délai maximal entre deux visites d’information et de prévention ?",
    ["5 ans"],
    ["Périodicité", "Infirmier", "Code du travail"],
    "Suivi simple",
    "La visite d’information et de prévention (VIP) a lieu dans les 3 mois suivant la prise de poste, puis au plus tous les 5 ans ; elle peut être faite par un infirmier. Le suivi individuel renforcé comporte un examen d’aptitude à l’embauche.",
    LEGI, saisie=unique("+5 ans", "6 mois", "1 an", "10 ans après l’embauche initiale")))
C(Carte("smt-w-suivi-reprise", "183-04", "sante-publique", "Visite de reprise", "single", 6,
    "Retour après un arrêt maladie non professionnel de 2 mois : visite obligatoire ?",
    ["Visite de reprise"],
    ["Délai", "Arrêt", "Médecin du travail"],
    "Retour au poste",
    "La visite de reprise est obligatoire après un arrêt pour maladie ou accident non professionnel d’au moins 60 jours, après un accident du travail d’au moins 30 jours, une maladie professionnelle, un congé maternité ; dans les 8 jours.",
    LEGI, saisie=unique("+Visite de reprise", "Visite d’embauche", "Visite de mi-carrière", "Visite de fin de carrière et de départ")))
C(Carte("smt-w-niv-tert", "183-06", "sante-publique", "Niveaux de prévention", "single", 6,
    "Aménagement du poste d’un salarié lombalgique chronique pour son retour : niveau ?",
    ["Tertiaire"],
    ["Handicap", "Maintien", "Séquelles"],
    "Limiter les conséquences",
    "Prévention primaire : éviter l’apparition (suppression d’un risque, EPI). Secondaire : dépistage précoce (audiométrie). Tertiaire : limiter les conséquences et favoriser le maintien en emploi (aménagement de poste).",
    INRS, saisie=unique("+Tertiaire", "Primaire", "Secondaire", "Quaternaire")))
C(Carte("smt-w-niv-prim", "183-06", "sante-publique", "Niveaux de prévention", "single", 6,
    "Remplacement d’un solvant cancérogène par un produit non toxique : niveau de prévention ?",
    ["Primaire"],
    ["Substitution", "Source", "Exposition"],
    "Éviter l’apparition",
    "La substitution d’un produit dangereux est une prévention primaire, prioritaire dans les principes généraux de prévention (éviter les risques, remplacer ce qui est dangereux).",
    INRS, saisie=unique("+Primaire", "Secondaire", "Tertiaire", "Prévention quaternaire")))
C(Carte("smt-w-pgp-epi", "183-08", "sante-publique", "Principes de prévention", "single", 6,
    "Bruit en atelier : mesure à privilégier avant les bouchons d’oreille ?",
    ["Réduire le bruit à la source"],
    ["Collectif", "Machine", "Priorité"],
    "Avant l’individuel",
    "Principes généraux de prévention : éviter les risques, évaluer ceux qui ne peuvent être évités, combattre à la source, adapter le travail à l’homme, remplacer ce qui est dangereux, protection collective avant individuelle.",
    INRS, saisie=unique("+Réduire le bruit à la source", "Bouchons d’oreille", "Audiogramme annuel", "Casque antibruit porté en permanence par chaque salarié")))
C(Carte("smt-w-pgp-vf", "183-08", "sante-publique", "Gestion des risques", "truefalse", 6,
    "Principes de gestion des risques professionnels : vrai ou faux ?",
    ["Supprimer avant de protéger"],
    ["Code du travail", "Hiérarchie", "Employeur"],
    "Ordre de priorité",
    "L’employeur doit d’abord éviter les risques, puis les évaluer, les combattre à la source, privilégier la protection collective, et seulement ensuite les équipements individuels ; il informe et forme les salariés.",
    INRS, saisie=vrai_faux("V La protection collective passe avant l’individuelle | La protection individuelle passe avant la collective",
                           "V L’employeur est responsable de la prévention | Le médecin du travail est responsable de la prévention",
                           "V La formation des salariés fait partie de la prévention | La formation des salariés relève de leur choix")))
C(Carte("smt-w-org-indep", "183-01", "sante-publique", "Services de santé au travail", "single", 6,
    "Médecin du travail : peut-il prescrire un traitement curatif au salarié ?",
    ["Non, rôle préventif"],
    ["Mission", "Indépendance", "Prévention"],
    "Pas de soins",
    "Le service de prévention et de santé au travail a une mission préventive ; le médecin du travail, indépendant, ne prescrit pas de traitement curatif (hors urgence) et oriente vers le médecin traitant.",
    CIMT, saisie=unique("+Non, rôle préventif", "Oui, sans restriction", "Oui, en remplacement du médecin traitant", "Non, sauf accord de l’employeur")))
C(Carte("smt-w-modes-amt", "183-02", "sante-publique", "Action en milieu de travail", "single", 6,
    "Visite d’un atelier par le médecin du travail pour observer les postes : nom ?",
    ["Action en milieu de travail"],
    ["Tiers-temps", "Terrain", "Étude de poste"],
    "Hors cabinet",
    "Les modes d’action du service de santé au travail sont l’action en milieu de travail (études de poste, visites d’entreprise, ex-tiers-temps) et le suivi individuel de l’état de santé des salariés.",
    CIMT, saisie=unique("+Action en milieu de travail", "Visite de reprise", "Expertise judiciaire", "Contrôle de l’inspection du travail sur place")))
C(Carte("smt-w-equipe-iprp", "183-03", "sante-publique", "Équipe pluridisciplinaire", "single", 6,
    "Professionnel de l’équipe de santé au travail spécialisé en prévention des risques (ergonome, toxicologue) ?",
    ["IPRP"],
    ["Ergonomie", "Métrologie", "Technique"],
    "Intervenant non médical",
    "L’équipe pluridisciplinaire comprend médecins du travail, infirmiers en santé au travail, intervenants en prévention des risques professionnels (IPRP : ergonomes, toxicologues, psychologues…) et assistants.",
    CIMT, saisie=unique("+IPRP", "Inspecteur du travail", "Médecin-conseil", "Contrôleur de la CARSAT régionale")))
C(Carte("smt-w-docs-fiche", "183-05", "sante-publique", "Documents du médecin du travail", "single", 6,
    "Document du médecin du travail décrivant les risques et effectifs exposés de l’entreprise ?",
    ["Fiche d’entreprise"],
    ["Établissement", "Risques", "Rédaction"],
    "Document collectif",
    "Le médecin du travail rédige la fiche d’entreprise (risques, effectifs exposés), les avis d’aptitude ou d’inaptitude, les attestations de suivi, le rapport annuel d’activité. Le DUERP est rédigé par l’employeur.",
    CIMT, saisie=unique("+Fiche d’entreprise", "DUERP", "Certificat d’arrêt", "Déclaration de maladie professionnelle")))
C(Carte("smt-w-duerp-qui", "183-07", "sante-publique", "Évaluation des risques", "single", 6,
    "Document unique d’évaluation des risques professionnels : rédacteur ?",
    ["L’employeur"],
    ["Obligation", "Responsabilité", "Entreprise"],
    "Chef d’entreprise",
    "Le DUERP, obligatoire dès le premier salarié, est rédigé et mis à jour (au moins annuellement dans les entreprises de 11 salariés et plus) par l’employeur, avec l’aide possible du service de santé au travail.",
    INRS, saisie=unique("+L’employeur", "Le médecin du travail", "L’inspecteur du travail", "Le comité social et économique")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("smt-x-pv1", "183-06", "sante-publique", "Niveaux de prévention", "match", 5,
    "Associe chaque niveau de prévention à son objectif.",
    ["Primaire : éviter l’apparition"],
    ["Avant", "Pendant", "Après"],
    "Définitions",
    "Prévention primaire : éviter l’apparition de la maladie en supprimant ou réduisant l’exposition (agir sur le risque avant la maladie). Secondaire : détecter une atteinte précoce. Tertiaire : réduire les conséquences d’une maladie installée et favoriser le maintien en emploi.",
    INRS, saisie=appariement(("Primaire", "Éviter l’apparition de la maladie"), ("Secondaire", "Détecter une atteinte précoce"), ("Tertiaire", "Réduire les conséquences"))))
C(Carte("smt-x-pv2", "183-06", "sante-publique", "Niveaux de prévention", "sort", 5,
    "Range chaque mesure selon son niveau de prévention.",
    ["Aspiration à la source"],
    ["Exposition", "Dépistage"],
    "Classement",
    "Primaire : substitution d’un produit, capotage, aspiration à la source, protections individuelles, vaccination contre l’hépatite B des soignants. Secondaire : audiométrie, biométrologie de la plombémie, examen cutané de dépistage.",
    INRS, saisie=tri("Primaire", "Secondaire", a=("Aspiration à la source", "Vaccination hépatite B des soignants", "Protections individuelles"), b=("Biométrologie de la plombémie", "Audiométrie de dépistage", "Examen cutané des mains"))))
C(Carte("smt-x-pv3", "183-06", "sante-publique", "Principes généraux de prévention", "truefalse", 5,
    "Principes généraux de prévention : vrai ou faux ?",
    ["Vrai"],
    ["Priorité", "Collectif", "Individuel"],
    "Hiérarchie",
    "La prévention primaire est prioritaire dans les principes généraux de prévention du Code du travail : supprimer le risque, puis le réduire à la source, en privilégiant les protections collectives sur les protections individuelles.",
    INRS, saisie=vrai_faux("V La prévention primaire est prioritaire | La prévention tertiaire est prioritaire",
                         "V Les protections collectives priment sur les individuelles | Les protections individuelles priment sur les collectives",
                         "V Supprimer le risque passe avant le réduire | Réduire le risque passe avant le supprimer")))
C(Carte("smt-x-pv4", "183-06", "sante-publique", "Niveaux de prévention", "single", 5,
    "Plombémie chez des salariés exposés au plomb : niveau de prévention ?",
    ["Secondaire"],
    ["Biométrologie", "Dépistage", "Précoce"],
    "Classement",
    "La biométrologie (plombémie) chez des salariés exposés vise à dépister précocement une imprégnation ou une atteinte : c’est de la prévention secondaire. Réduire l’exposition relève du primaire.",
    INRS, saisie=unique("+Secondaire", "Primaire", "Tertiaire", "Quaternaire")))
C(Carte("smt-x-sv1", "183-04", "sante-publique", "Visite de reprise", "match", 5,
    "Associe chaque arrêt de travail à la durée imposant une visite de reprise.",
    ["Accident du travail : ≥ 30 jours"],
    ["Arrêt", "Origine", "Retour"],
    "Seuils",
    "Visite de reprise obligatoire après un congé de maternité, une maladie professionnelle (quelle que soit la durée), un accident du travail d’au moins 30 jours, une maladie ou un accident non professionnel d’au moins 60 jours. Une visite de pré-reprise est possible pendant un arrêt de plus de 30 jours.",
    LEGI, saisie=appariement(("Accident du travail", "Au moins 30 jours"), ("Maladie non professionnelle", "Au moins 60 jours"), ("Maladie professionnelle", "Quelle que soit la durée"))))
C(Carte("smt-x-sv2", "183-04", "sante-publique", "Suivi individuel renforcé", "multi", 5,
    "Postes relevant d’un suivi individuel renforcé ?",
    ["Agents biologiques du groupe 3", "Toxiques pour la reproduction", "Risque hyperbare", "Montage d’échafaudages"],
    ["Risques particuliers", "Biologie", "Hauteur"],
    "SIR",
    "Suivi individuel renforcé pour les postes à risques particuliers : amiante, plomb, agents cancérogènes, mutagènes ou toxiques pour la reproduction, agents biologiques des groupes 3 et 4, rayonnements ionisants, risque hyperbare, risque de chute de hauteur au montage d’échafaudages.",
    LEGI, saisie=multiple("+Agents biologiques du groupe 3", "+Toxiques pour la reproduction", "+Risque hyperbare", "Travail de bureau", "Travail sur écran", "Poste d’accueil")))
C(Carte("smt-x-sv3", "183-04", "sante-publique", "Visite d’information et de prévention", "truefalse", 5,
    "Visite d’information et de prévention : vrai ou faux ?",
    ["Vrai"],
    ["Professionnel", "Document", "Délai"],
    "Suivi individuel simple",
    "Suivi individuel simple : visite d’information et de prévention (VIP), qui peut être faite par un infirmier, donnant lieu à une attestation de suivi (pas d’avis d’aptitude), renouvelée au maximum tous les 5 ans.",
    LEGI, saisie=vrai_faux("V Elle peut être faite par un infirmier | Elle est réservée au médecin du travail",
                         "V Elle donne lieu à une attestation de suivi | Elle donne lieu à un avis d’aptitude",
                         "V Elle se renouvelle au maximum tous les 5 ans | Elle se renouvelle au bout de 10 ans")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("smt-f-mod1", "183-02", "methodologie", "SPST : tiers temps", "single", 5,
    "Médecin du travail : part de son temps consacrée à l’action en milieu de travail ?",
    ["Un tiers"],
    ["Terrain", "Proportion"],
    "Modes d’action",
    "Le service de prévention et de santé au travail agit par l’action en milieu de travail (le « tiers temps » du médecin : visites des lieux, études de postes, participation au CSE et à sa commission santé-sécurité), le suivi individuel de l’état de santé et le conseil.",
    LEGI, saisie=unique("+Un tiers", "Un dixième", "La moitié", "Les deux tiers")))
C(Carte("smt-f-doc1", "183-05", "methodologie", "Médecin du travail : rapport", "single", 5,
    "Document annuel rédigé par le médecin du travail sur son activité ?",
    ["Rapport annuel d’activité"],
    ["Bilan", "Année"],
    "Document",
    "Documents du médecin du travail : fiche d’entreprise, avis d’aptitude ou d’inaptitude, attestations de suivi, rapport annuel d’activité, signalements de maladies à caractère professionnel, certificats de maladie professionnelle.",
    LEGI, saisie=unique("+Rapport annuel d’activité", "Document unique", "Registre du personnel", "Bilan social")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("smt-e-fiche1", "183-03", "sante-publique", "Fiche d’entreprise", "single", 5,
    "Document du service de santé au travail recensant les risques de l’entreprise ?",
    ["Fiche d’entreprise"],
    ["Médecin du travail", "Mise à jour", "Risques"],
    "Document",
    "Outils du médecin du travail : visites des lieux de travail (tiers temps), fiche d’entreprise, études de poste ; équipe pluridisciplinaire avec infirmiers et intervenants en prévention des risques professionnels (IPRP).",
    CIMT, saisie=unique("+Fiche d’entreprise", "Document unique", "Registre du personnel", "Certificat d’aptitude")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("smt-b-pgp2", "183-08", "sante-publique", "Protection collective", "single", 4,
    "Protection collective ou individuelle : ordre ?",
    ["Collective d’abord"],
    ["Hiérarchie", "EPI"],
    "Ordre",
    "Les mesures de protection collective priment ; les équipements de protection individuelle ne viennent qu’ensuite.",
    INRS, saisie=unique("+Collective d’abord", "Individuelle d’abord", "Au choix du salarié", "Au choix de l’employeur")))
C(Carte("smt-b-pgp3", "183-08", "sante-publique", "Substitution", "single", 5,
    "Remplacer un solvant toxique par un moins dangereux : principe ?",
    ["Substitution"],
    ["Dangereux", "Moins"],
    "Principe",
    "Remplacer ce qui est dangereux par ce qui ne l’est pas ou l’est moins est le 6e principe général de prévention (substitution), prioritaire notamment pour les agents CMR.",
    INRS, saisie=unique("+Substitution", "Protection individuelle", "Information", "Réparation")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("smt-o-org1", "183-01", "sante-publique", "Services de santé au travail", "truefalse", 4,
    "Médecin du travail depuis la loi de 2021 : vrai ou faux ?",
    ["Évaluer"],
    ["Loi 2021", "Indépendance"],
    "Organisation",
    "Depuis la loi du 2 août 2021 : services de prévention et de santé au travail (SPST), interentreprises ou autonomes (propres à une grande entreprise) ; équipe pluridisciplinaire animée par le médecin du travail, indépendant dans ses décisions médicales ; il ne prescrit pas, sauf urgence, et oriente vers le médecin traitant.",
    LEGI, saisie=vrai_faux("V Médecin indépendant dans ses décisions | Médecin soumis à l’employeur", "V Oriente vers le médecin traitant | Prescrit les traitements au long cours", "V Services autonomes dans les grandes entreprises | Services interentreprises exigés partout")))
C(Carte("smt-o-ev1", "183-07", "methodologie", "Évaluation des risques professionnels", "order", 3,
    "Évaluation des risques professionnels : étapes ?",
    ["Identifier les dangers", "Analyser les expositions par unité de travail", "Transcrire dans le document unique", "Proposer un plan d’action"],
    ["Employeur", "DUERP"],
    "Démarche",
    "L’employeur (Code du travail L4121-3) évalue les risques avec l’aide possible du service de santé au travail : identifier les dangers, analyser les conditions d’exposition par unité de travail, transcrire les résultats dans le document unique d’évaluation des risques professionnels, proposer un plan d’action de prévention.",
    INRS, saisie=ordre("Identifier les dangers", "Analyser les expositions par unité de travail", "Transcrire dans le document unique", "Proposer un plan d’action")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("smt-r2-out1", "183-03", "sante-publique", "Outils du médecin du travail", "multiple", 2,
    "Outils du médecin du travail ?",
    ["Visites des lieux de travail", "Mesures de bruit", "Prélèvements atmosphériques", "Examens complémentaires"],
    ["Entreprise", "Prévention"],
    "Équipe",
    "Le service de prévention et de santé au travail (SPST) agit par une équipe pluridisciplinaire (médecin du travail, infirmiers, intervenants en prévention des risques professionnels, assistants) ; outils : tiers temps (visites et études de postes, mesures de bruit, prélèvements atmosphériques), examens complémentaires, fiche d’entreprise, analyse des accidents, traçabilité des expositions, conseil au CSE et à sa commission santé-sécurité.",
    CIMT, saisie=multiple("+Visites des lieux de travail", "+Mesures de bruit", "+Prélèvements atmosphériques", "+Examens complémentaires", "Arrêt de travail prescrit", "Sanction disciplinaire")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("smt-u2-doc1", "183-05", "sante-publique", "Documents du médecin du travail", "multiple", 3,
    "Documents rédigés par le médecin du travail ?",
    ["Fiche d’entreprise", "Attestations de suivi", "Avis d’aptitude ou d’inaptitude", "Signalement de maladie à caractère professionnel", "Document unique d’évaluation des risques"],
    ["Employeur", "Salarié"],
    "Santé au travail",
    "Le médecin du travail rédige la fiche d’entreprise (risques, effectifs exposés, mise à jour régulière), les attestations de suivi et avis d’aptitude ou d’inaptitude, le dossier médical en santé au travail, les signalements de maladies à caractère professionnel et les certificats de maladie professionnelle. Le DUERP est rédigé par l’employeur.",
    CIMT, saisie=multiple("+Fiche d’entreprise", "+Attestations de suivi", "+Avis d’aptitude ou d’inaptitude", "+Signalement de maladie à caractère professionnel", "Document unique d’évaluation des risques", "Ordonnance de traitement de fond")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("smt-a3-amt1", "183-02", "sante-publique", "Action en milieu de travail", "multiple", 2,
    "Service de prévention et de santé au travail : actions en milieu de travail ?",
    ["Études de postes", "Analyse des accidents", "Fiche d’entreprise"],
    ["Salariés", "Prévention"],
    "Actions",
    "Le SPST agit par l’action en milieu de travail (visites et études de postes, fiche d’entreprise, analyse des accidents, mesures d’exposition, participation au CSE et à sa commission santé-sécurité), le suivi individuel de l’état de santé et la traçabilité des expositions.",
    CIMT, saisie=multiple("+Études de postes", "+Analyse des accidents", "+Fiche d’entreprise", "Sanction des salariés absents", "Contrôle des arrêts maladie")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("smt-b3-eq1", "183-03", "sante-publique", "Équipe de santé au travail : outils", "multiple", 2,
    "Médecin du travail : outils de l’action en milieu de travail ?",
    ["Études de postes", "Fiche d’entreprise", "Participation au CSE"],
    ["Travail", "Prévention"],
    "Outils",
    "Équipe pluridisciplinaire de santé au travail : médecin du travail, infirmiers, intervenants en prévention des risques professionnels (IPRP : ergonomes, toxicologues…), assistants ; outils : visites des lieux de travail, études de postes, fiche d’entreprise, analyse des accidents, participation au CSE et à sa commission santé-sécurité.",
    CIMT, saisie=multiple("+Études de postes", "+Fiche d’entreprise", "+Participation au CSE", "Contrôle des arrêts maladie", "Sanction des salariés")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("smt-c3-duerp1", "183-05", "sante-publique", "DUERP : rédacteur", "unique", 2,
    "Document unique d’évaluation des risques : qui le rédige ?",
    ["L’employeur"],
    ["Entreprise", "Risques"],
    "Rédacteur",
    "Documents du médecin du travail : fiche d’entreprise (risques et effectifs exposés, mise à jour régulière, transmise à l’employeur), avis d’aptitude ou d’inaptitude, attestations de suivi, rapport annuel d’activité, propositions d’aménagement de poste ; le DUERP (document unique) est rédigé par l’employeur, en échange avec le médecin du travail.",
    CIMT, saisie=unique("+L’employeur", "Le service de santé au travail", "L’inspecteur du travail", "Le médecin traitant")))
C(Carte("smt-c3-fent1", "183-05", "sante-publique", "Fiche d’entreprise : contenu", "multiple", 2,
    "Fiche d’entreprise : caractéristiques ?",
    ["Rédigée par le médecin du travail", "Effectifs exposés", "Mise à jour régulière"],
    ["Entreprise", "Document"],
    "Caractéristiques",
    "Fiche d’entreprise : établie par le médecin du travail, elle décrit les risques professionnels et les effectifs exposés ; mise à jour régulière ; transmise à l’employeur, tenue à disposition de l’inspection du travail et du CSE ; à distinguer du DUERP rédigé par l’employeur.",
    CIMT, saisie=multiple("+Rédigée par le médecin du travail", "+Effectifs exposés", "+Mise à jour régulière", "Rédigée par l’employeur", "Confidentielle vis-à-vis de l’employeur")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("smt-h3-eq1", "183-03", "sante-publique", "Service de santé au travail : équipe", "multiple", 3,
    "Équipe pluridisciplinaire de santé au travail : membres ?",
    ["Infirmiers en santé au travail", "Intervenants en prévention des risques", "Assistants de service de santé au travail"],
    ["Travail", "Équipe"],
    "Équipe",
    "L’équipe pluridisciplinaire comprend médecins du travail, infirmiers, intervenants en prévention des risques professionnels (ergonomes, toxicologues), assistants de service de santé au travail ; outils : tiers temps en milieu de travail, fiche d’entreprise, analyse des accidents, traçabilité des expositions, participation à la commission santé-sécurité.",
    CIMT, saisie=multiple("+Infirmiers en santé au travail", "+Intervenants en prévention des risques", "+Assistants de service de santé au travail", "Médecin conseil de l’Assurance maladie", "Inspecteur du travail")))
C(Carte("smt-h3-out1", "183-03", "sante-publique", "Médecin du travail : tiers temps", "unique", 3,
    "Médecin du travail : part du temps consacrée au milieu de travail ?",
    ["Un tiers"],
    ["Travail", "Entreprise"],
    "Organisation",
    "Le médecin du travail consacre un tiers de son temps à l’action en milieu de travail (tiers temps) : visites des lieux, fiche d’entreprise, analyse des accidents, traçabilité des expositions.",
    CIMT, saisie=unique("+Un tiers", "Un dixième", "La moitié", "Les trois quarts")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("smt-i3-act1", "183-02", "sante-publique", "Santé au travail : modes d’action", "multiple", 3,
    "Service de santé au travail : modes d’action ?",
    ["Visites des lieux de travail", "Mesures d’exposition", "Participation au CSE"],
    ["Travail", "Prévention"],
    "Actions",
    "Modes d’action : suivi individuel de l’état de santé des salariés, action en milieu de travail (« tiers temps » du médecin : visites des lieux, mesures d’exposition, fiche d’entreprise), traçabilité des expositions, veille sanitaire, participation au CSE et à sa commission santé-sécurité, conseil à l’employeur.",
    CIMT, saisie=multiple("+Visites des lieux de travail", "+Mesures d’exposition", "+Participation au CSE", "Délivrance des arrêts de travail", "Licenciement")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("smt-j3-doc1", "183-05", "sante-publique", "Documents du médecin du travail", "multiple", 2,
    "Médecin du travail : documents qu’il rédige ?",
    ["Dossier médical en santé au travail", "Fiche d’entreprise", "Avis d’inaptitude après étude de poste"],
    ["Employeur", "Salarié"],
    "Documents",
    "Le médecin du travail rédige le dossier médical en santé au travail, la fiche d’entreprise (tenue à disposition de l’inspection du travail), les attestations de suivi, les avis d’aptitude ou d’inaptitude après étude de poste, le rapport annuel d’activité, des propositions d’aménagement de poste.",
    CIMT, saisie=multiple("+Dossier médical en santé au travail", "+Fiche d’entreprise", "+Avis d’inaptitude après étude de poste", "Arrêt de travail de maladie", "Ordonnance de traitement")))

# --- couverture 2026-12 (vague 50) ---

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-183-01", "183-01", "sante-publique", "Santé au travail", "unique", 5,
    "Service de santé au travail : qui le finance ?",
    ["Employeurs"],
    ["Cotisation par salarié", "Gratuit pour le salarié"],
    "Acteur",
    "Les employeurs financent les services interentreprises ou autonomes.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Employeurs", "Salariés", "Départements", "État")))
C(Carte("v70-183-02", "183-04", "sante-publique", "Suivi de santé au travail", "unique", 5,
    "Suivi individuel renforcé : quel examen avant l’embauche ?",
    ["Examen médical d’aptitude"],
    ["Poste à risque", "Médecin du travail"],
    "Exploration",
    "Avant l’affectation, par le médecin du travail, renouvelé au maximum tous les 4 ans.",
    ("Code du travail · Articles R4624-10 à R4624-34 (suivi individuel de l’état de santé)", "https://www.legifrance.gouv.fr"), saisie=unique("+Examen médical d’aptitude", "Simple questionnaire", "Entretien infirmier à 3 mois", "Bilan sanguin seul")))
C(Carte("v70-183-03", "183-04", "sante-publique", "Suivi de santé au travail", "unique", 5,
    "Suivi renforcé : intervalle maximal entre deux examens par le médecin ?",
    ["4 ans"],
    ["Visite intermédiaire à 2 ans", "Risques particuliers"],
    "Durée",
    "Examen au plus tard tous les 4 ans, visite intermédiaire par un professionnel à 2 ans.",
    ("Code du travail · Articles R4624-10 à R4624-34 (suivi individuel de l’état de santé)", "https://www.legifrance.gouv.fr"), saisie=unique("+4 ans", "1 an", "6 mois", "10 ans")))
C(Carte("v70-183-04", "183-04", "sante-publique", "Suivi de santé au travail", "unique", 5,
    "Travailleur de nuit : délai maximal entre deux visites ?",
    ["3 ans"],
    ["Suivi adapté", "Mineur, handicapé aussi"],
    "Échéance",
    "Travail de nuit, handicap, invalidité : suivi adapté, au plus tous les 3 ans.",
    ("Code du travail · Articles R4624-10 à R4624-34 (suivi individuel de l’état de santé)", "https://www.legifrance.gouv.fr"), saisie=unique("+3 ans", "5 ans", "10 ans", "6 mois")))
C(Carte("v70-183-05", "183-04", "sante-publique", "Suivi de santé au travail", "unique", 5,
    "Femme enceinte au travail : que peut-elle demander à tout moment ?",
    ["Visite médicale"],
    ["Médecin du travail", "Aménagement du poste"],
    "Santé publique",
    "Tout salarié, notamment enceinte, peut demander une visite à tout moment.",
    ("Code du travail · Articles R4624-10 à R4624-34 (suivi individuel de l’état de santé)", "https://www.legifrance.gouv.fr"), saisie=unique("+Visite médicale", "Prime", "Retraite", "Changement de contrat")))
C(Carte("v70-183-06", "183-06", "sante-publique", "Prévention au travail", "unique", 5,
    "Vacciner un égoutier contre la leptospirose : niveau de prévention ?",
    ["Primaire"],
    ["Avant la maladie", "Risque professionnel"],
    "Vaccination",
    "La vaccination empêche la maladie : prévention primaire.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Primaire", "Secondaire", "Tertiaire", "Quaternaire")))
C(Carte("v70-183-07", "183-06", "sante-publique", "Prévention au travail", "unique", 5,
    "Scanner thoracique des retraités exposés à l’amiante : quel niveau de prévention ?",
    ["Secondaire"],
    ["Dépister tôt", "Suivi post-professionnel"],
    "Santé publique",
    "Repérer une maladie débutante : prévention secondaire.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Secondaire", "Primaire", "Tertiaire", "Quaternaire")))
C(Carte("v70-183-08", "183-06", "sante-publique", "Prévention au travail", "unique", 5,
    "Gants, casque, bouchons d’oreille : quel type de protection ?",
    ["Individuelle"],
    ["EPI", "Dernier recours"],
    "Santé publique",
    "Les EPI viennent après la suppression du risque et la protection collective.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Individuelle", "Collective", "Organisationnelle", "Environnementale")))
C(Carte("v70-183-09", "183-07", "sante-publique", "Risques professionnels", "unique", 5,
    "Document unique : obligatoire à partir de combien de salariés ?",
    ["1"],
    ["Toute entreprise", "Mise à jour"],
    "Nombre",
    "Le DUERP est obligatoire dès un salarié, mis à jour annuellement à partir de 11.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+1", "11", "50", "250")))
C(Carte("v70-183-10", "183-08", "sante-publique", "Risques professionnels", "unique", 5,
    "CSE : quelle mission en matière de santé au travail ?",
    ["Analyser les risques"],
    ["Élus du personnel", "Enquête après accident"],
    "Santé publique",
    "Le comité social et économique contribue à la prévention, enquête et alerte.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Analyser les risques", "Soigner les salariés", "Fixer les salaires", "Juger les accidents")))
C(Carte("v70-183-11", "183-08", "sante-publique", "Risques professionnels", "unique", 5,
    "Droit de retrait du salarié : dans quelle situation ?",
    ["Danger grave et imminent"],
    ["Alerte de l’employeur", "Sans sanction"],
    "Cadre légal",
    "Le salarié peut quitter une situation présentant un danger grave et imminent.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Danger grave et imminent", "Désaccord avec un collègue", "Matériel ancien", "Pause trop courte")))
C(Carte("v70-183-12", "183-08", "sante-publique", "Risques professionnels", "unique", 5,
    "Qui contrôle l’application du droit du travail en entreprise ?",
    ["L’inspecteur (DREETS)"],
    ["Mise en demeure", "Accès aux locaux"],
    "Cadre légal",
    "L’inspecteur du travail visite, met en demeure et peut arrêter des travaux dangereux.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+L’inspecteur (DREETS)", "L’ARS", "La Haute Autorité de santé", "Le pharmacien")))
C(Carte("v70-183-13", "183-08", "sante-publique", "Risques professionnels", "unique", 5,
    "CARSAT : rôle envers les entreprises ?",
    ["Tarifer et conseiller la prévention"],
    ["Cotisation accidents du travail", "Aides financières"],
    "Santé publique",
    "La CARSAT fixe le taux de cotisation AT-MP, conseille et subventionne la prévention.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Tarifer et conseiller la prévention", "Former les médecins", "Prononcer l’inaptitude au poste", "Recruter")))
C(Carte("v70-183-14", "183-08", "sante-publique", "Risques professionnels", "unique", 5,
    "Travail sur écran : distance conseillée entre œil et écran ?",
    ["50 à 70 cm"],
    ["Longueur d’un bras", "Haut de l’écran au niveau des yeux"],
    "Seuil",
    "Écran à 50-70 cm, bord supérieur à hauteur des yeux, pauses régulières.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+50 à 70 cm", "10 à 20 cm", "2 mètres", "1,5 mètre")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-183-15", "183-04", "seuils", "Santé au travail", "unique", 5,
    "Visite médicale de mi-carrière : vers quel âge ?",
    ["45 ans"],
    ["Usure professionnelle", "Loi de 2021"],
    "Repère",
    "Elle prévient la désinsertion et peut proposer un aménagement de poste.",
    ("Code du travail · Articles R4624-10 à R4624-34 (suivi individuel de l’état de santé)", "https://www.legifrance.gouv.fr"), saisie=unique("+45 ans", "25 ans", "35 ans", "60 ans")))
C(Carte("v70-183-16", "183-07", "sante-publique", "Document unique", "unique", 6,
    "Document unique d’évaluation des risques : durée de conservation ?",
    ["40 ans"],
    ["Traçabilité des expositions", "Loi de 2021"],
    "Repère",
    "La longue latence des cancers professionnels justifie cette durée.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+40 ans", "1 an", "5 ans", "10 ans")))
C(Carte("v70-183-17", "183-08", "seuils", "Bruit au travail", "unique", 5,
    "Bruit au travail : à partir de quel niveau la protection est-elle obligatoire ?",
    ["85 dB(A)"],
    ["Moyenne sur 8 heures", "Audiométrie"],
    "Seuil",
    "Mise à disposition dès 80 dB(A), port obligatoire dès 85.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+85 dB(A)", "50 dB(A)", "65 dB(A)", "110 dB(A)")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-183-18", "183-01", "sante-publique", "Santé au travail", "unique", 6,
    "Visite d’information et de prévention : qui peut la réaliser ?",
    ["Infirmier en santé au travail"],
    ["Sous protocole", "Dans les trois mois"],
    "Acteur",
    "Il réoriente vers le médecin du travail si besoin.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Infirmier en santé au travail", "Employeur", "Délégué syndical", "Médecin-conseil")))
C(Carte("v70-183-19", "183-06", "sante-publique", "Prévention au travail", "unique", 6,
    "Quel document recense les risques d’une entreprise ?",
    ["DUERP"],
    ["Rédigé par l’employeur", "Dès un salarié"],
    "Santé publique",
    "Mis à jour chaque année à partir de 11 salariés.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+DUERP", "CERFA", "PAI", "PPS")))
C(Carte("v70-183-20", "183-06", "sante-publique", "Prévention au travail", "unique", 7,
    "Vapeurs de soudure au poste : quel équipement installer en premier ?",
    ["Hotte"],
    ["Protection collective d’abord", "Principes généraux"],
    "Santé publique",
    "L’équipement individuel vient en dernier recours.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Hotte", "Masque", "Gants", "Lunettes")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-183-21", "183-04", "sante-publique", "Santé au travail", "unique", 6,
    "Suivi individuel renforcé : quand a lieu le premier examen ?",
    ["Avant l’affectation au poste"],
    ["Avis d’aptitude", "Exposition particulière"],
    "Exploration",
    "Travail en hauteur, plomb, amiante.",
    ("Code du travail · Articles R4624-10 à R4624-34 (suivi individuel de l’état de santé)", "https://www.legifrance.gouv.fr"), saisie=unique("+Avant l’affectation au poste", "Dans les 3 mois", "Dans l’année", "Après le premier accident")))
C(Carte("v70-183-22", "183-07", "methodologie", "Santé au travail", "unique", 7,
    "Risque professionnel : quelle mesure vient en premier ?",
    ["Supprimer le danger"],
    ["Neuf principes de prévention", "Collectif avant individuel"],
    "Méthode",
    "Substituer, puis capter à la source, puis protéger l’individu.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Supprimer le danger", "Porter un masque", "Afficher une consigne", "Former les salariés")))
C(Carte("v70-183-23", "183-08", "sante-publique", "Santé au travail", "unique", 7,
    "Document unique : à quel rythme minimal le mettre à jour (11 salariés et plus) ?",
    ["Chaque année"],
    ["Plus tôt si nouveau risque", "Employeur"],
    "Santé publique",
    "Conservation des versions pendant 40 ans.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Chaque année", "Tous les 5 ans", "Tous les 3 ans", "Tous les 2 ans")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-183-24", "183-01", "sante-publique", "Santé au travail", "unique", 7,
    "Poste à risque particulier : qui délivre l’aptitude ?",
    ["Médecin du travail"],
    ["Suivi individuel renforcé", "Avant l’embauche"],
    "Acteur",
    "Amiante, plomb, rayonnements…",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Médecin du travail", "Médecin traitant", "Infirmier du service", "Médecin légiste")))
C(Carte("v70-183-25", "183-01", "sante-publique", "Santé au travail", "unique", 7,
    "Nouveau nom des services interentreprises depuis 2022 ?",
    ["SPSTI"],
    ["Loi du 2 août 2021", "Prévention"],
    "Santé publique",
    "Service de prévention et de santé au travail.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+SPSTI", "CARSAT", "CHSCT", "ANACT")))
C(Carte("v70-183-26", "183-02", "sante-publique", "Santé au travail", "unique", 7,
    "Prévention primaire en entreprise : quel exemple ?",
    ["Capoter une machine bruyante"],
    ["Agir avant l’atteinte", "Protection collective"],
    "Santé publique",
    "Le casque vient après.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 183", "https://www.chu-rouen.fr/cismef"), saisie=unique("+Capoter une machine bruyante", "Dépister une surdité", "Appareiller un sourd", "Reclasser un malade")))
C(Carte("v70-183-27", "183-07", "sante-publique", "Santé au travail", "unique", 7,
    "Prévention des risques : que faire passer avant l’équipement individuel ?",
    ["Protection collective"],
    ["Aspiration à la source", "Principe de priorité"],
    "Santé publique",
    "Supprimer, puis collectif, puis individuel.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Protection collective", "Indemnisation", "Rotation des salariés âgés", "Prime de risque")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-183-28", "183-04", "sante-publique", "Santé au travail", "unique", 7,
    "Exposition aux rayonnements catégorie A : quel suivi du salarié ?",
    ["Suivi individuel renforcé"],
    ["Avis d’aptitude", "Examen annuel"],
    "Santé publique",
    "Comme l’amiante, le plomb ou les CMR.",
    ("Code du travail · Articles R4624-10 à R4624-34 (suivi individuel de l’état de santé)", "https://www.legifrance.gouv.fr"), saisie=unique("+Suivi individuel renforcé", "Suivi simple", "Suivi adapté", "Aucun suivi")))
C(Carte("v70-183-29", "183-06", "sante-publique", "Santé au travail", "unique", 6,
    "Former à soulever une charge sans se blesser : quel niveau de prévention ?",
    ["Primaire"],
    ["Avant toute lésion", "Agir sur le risque"],
    "Santé publique",
    "L’ergonomie du poste en fait aussi partie.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Primaire", "Secondaire", "Tertiaire", "Quaternaire")))
C(Carte("v70-183-30", "183-08", "sante-publique", "Risque professionnel", "unique", 7,
    "Risque professionnel : quel produit de deux facteurs le mesure ?",
    ["Probabilité et gravité"],
    ["Cotation dans le document unique", "Hiérarchise les actions"],
    "Santé publique",
    "Le danger est la propriété, le risque l’exposition.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Probabilité et gravité", "Âge et ancienneté", "Coût et bénéfice", "Salaire et durée")))
C(Carte("v70-183-31", "183-08", "sante-publique", "Risque professionnel", "unique", 6,
    "Danger et risque au travail : qu’ajoute la notion de risque ?",
    ["L’exposition"],
    ["Le produit est là", "Contact ou non"],
    "Santé publique",
    "Un danger sans contact ne crée pas de risque.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+L’exposition", "La faute", "L’indemnisation", "La maladie")))
C(Carte("v71-183-01", "183-08", "sante-publique", "Le premier des neuf", "unique", 2,
    "Supprimer un poste de travail en hauteur plutôt que fournir un harnais : quel principe ?",
    ["Éviter les risques"],
    ["Neuf principes", "Article L. 4121-2"],
    "Principe",
    "Viennent ensuite évaluer, puis combattre à la source.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Éviter les risques", "Évaluer les coûts", "Former les cadres", "Déclarer les accidents")))
C(Carte("v71-183-02", "183-08", "prises-en-charge", "Faire taire la machine", "unique", 2,
    "Presse à 95 dB : quelle mesure avant de distribuer des casques ?",
    ["Réduire le bruit à la source"],
    ["Capotage", "Machine moins bruyante"],
    "Mesure",
    "Encoffrer la machine protège tous les salariés.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Réduire le bruit à la source", "Augmenter les pauses", "Contrôler l’audition chaque année", "Afficher un panneau")))
C(Carte("v71-183-03", "183-08", "sante-publique", "Tous avant chacun", "unique", 2,
    "Aspiration des fumées ou masque pour le soudeur : laquelle installer en premier ?",
    ["Collective d’abord"],
    ["Protection de tous", "EPI en dernier recours"],
    "Priorité",
    "L’équipement personnel vient en dernier recours.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Collective d’abord", "Individuelle d’abord", "Les deux au choix du salarié", "Aucune sans plainte")))
C(Carte("v71-183-04", "183-08", "sante-publique", "Un produit pour un autre", "unique", 2,
    "Décapant au dichlorométhane abandonné pour une version aqueuse : quel principe ?",
    ["Substitution"],
    ["Obligatoire pour les cancérogènes si possible", "Agent CMR"],
    "Principe",
    "Elle est obligatoire pour les CMR quand elle est possible.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Substitution", "Dilution", "Rotation", "Confinement")))
C(Carte("v71-183-05", "183-08", "sante-publique", "Les élus et la sécurité", "unique", 3,
    "Comité social et économique : que fait-il après deux chutes au même poste ?",
    ["Analyser les risques"],
    ["Enquête après accident", "Avis sur le document unique"],
    "Mission",
    "Il enquête et rend un avis.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Analyser les risques", "Fixer l’incapacité", "Sanctionner le salarié", "Verser l’indemnité")))
C(Carte("v71-183-06", "183-08", "sante-publique", "Quitter son poste", "unique", 2,
    "Échafaudage qui s’effondre : quelle condition légitime l’arrêt immédiat du travail ?",
    ["Danger grave et imminent"],
    ["Alerte de l’employeur", "Sans sanction"],
    "Condition",
    "Aucune retenue de salaire n’est possible.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Danger grave et imminent", "Désaccord avec un collègue", "Salaire en retard", "Fatigue en fin de semaine")))
C(Carte("v71-183-07", "183-08", "sante-publique", "Le visiteur de l’État", "unique", 3,
    "Machine sans carter de sécurité : quel agent public peut arrêter les travaux ?",
    ["L’inspecteur (DREETS)"],
    ["Entre sans prévenir", "Procès-verbal"],
    "Agent",
    "Il peut entrer sans prévenir.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+L’inspecteur (DREETS)", "Le médecin-conseil", "Le préventeur de l’entreprise", "Le délégué syndical")))
C(Carte("v71-183-08", "183-08", "prises-en-charge", "À longueur de bras", "unique", 1,
    "Céphalées d’une comptable au bureau : à quelle distance placer le moniteur ?",
    ["50 à 70 cm"],
    ["Longueur du bras", "Haut du moniteur à hauteur des yeux"],
    "Distance",
    "Une pause visuelle régulière complète le réglage.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+50 à 70 cm", "10 à 20 cm", "1,5 à 2 m", "3 m")))
C(Carte("v71-183-09", "183-08", "sante-publique", "Le taux et le conseil", "unique", 4,
    "Accidents en hausse dans une PME : que fait la caisse régionale ?",
    ["Tarifer et conseiller la prévention"],
    ["Cotisation AT-MP", "Ingénieur de terrain"],
    "Rôle",
    "La cotisation dépend de la sinistralité.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Tarifer et conseiller la prévention", "Licencier les responsables", "Délivrer les aptitudes", "Juger les litiges")))
C(Carte("v71-183-10", "183-08", "seuils", "Assez fort pour abîmer", "unique", 3,
    "Mesure à 87 dB sur huit heures : quel niveau rend le port du casque imposé ?",
    ["85 dB(A)"],
    ["Mise à disposition dès 80", "Audiogramme"],
    "Niveau",
    "L’employeur met des bouchons à disposition dès 80.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+85 dB(A)", "60 dB(A)", "110 dB(A)", "130 dB(A)")))
C(Carte("v71-183-11", "183-08", "sante-publique", "Une photo annuelle des risques", "unique", 2,
    "Entreprise de 40 salariés, dernier DUERP en 2023 : à quelle fréquence le revoir ?",
    ["Chaque année"],
    ["Aussi après un changement important", "Conservé 40 ans"],
    "Fréquence",
    "Un accident ou une nouvelle machine l’impose aussi.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Chaque année", "Tous les cinq ans", "Chaque semaine", "Tous les dix ans")))
C(Carte("v71-183-12", "183-08", "mecanismes", "Deux facteurs à multiplier", "unique", 3,
    "Chute rare mais mortelle : quels éléments croise la matrice d’évaluation ?",
    ["Probabilité et gravité"],
    ["Cotation", "Hiérarchiser les actions"],
    "Éléments",
    "Le produit permet de classer les priorités.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Probabilité et gravité", "Âge et ancienneté", "Coût et durée", "Prévalence et incidence")))
C(Carte("v71-183-13", "183-08", "mecanismes", "La bouteille fermée", "unique", 3,
    "Acide enfermé dans une armoire verrouillée : que manque-t-il pour parler de risque ?",
    ["L’exposition"],
    ["Danger = propriété", "Contact avec le salarié"],
    "Élément",
    "Sans contact, la propriété dangereuse ne blesse pas.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+L’exposition", "La toxicité", "La réglementation", "La formation")))
C(Carte("v71-183-14", "183-01", "sante-publique", "Il ne remplace pas le généraliste", "unique", 1,
    "Médecin du travail : peut-il suivre une hypertension comme médecin traitant ?",
    ["Non, rôle préventif"],
    ["Conseil et aptitude", "Urgence mise à part"],
    "Réponse",
    "Il prescrit seulement des examens liés au poste.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Non, rôle préventif", "Oui, sur demande écrite", "Oui, dans les grandes entreprises", "Oui, si l’employeur accepte")))
C(Carte("v71-183-15", "183-01", "sante-publique", "Entre deux visites médicales", "unique", 2,
    "Suivi simple d’un salarié : quel professionnel non médecin peut le recevoir ?",
    ["Infirmier en santé au travail"],
    ["Sous protocole", "Attestation de suivi"],
    "Professionnel",
    "Il oriente vers le médecin si besoin.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Infirmier en santé au travail", "Assistant social", "Ergonome diplômé d’État", "Délégué du personnel")))
C(Carte("v71-183-16", "183-01", "sante-publique", "Un seul peut signer", "unique", 1,
    "Inaptitude au poste : quel professionnel la prononce ?",
    ["Médecin du travail"],
    ["Après étude du poste", "Échange avec l’employeur"],
    "Professionnel",
    "Un recours est possible devant les prud’hommes.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Médecin du travail", "Médecin conseil", "Médecin traitant", "Directeur des ressources humaines")))
C(Carte("v71-183-17", "183-01", "sante-publique", "Pour les petites entreprises", "unique", 2,
    "À quelle structure adhère une petite entreprise pour suivre ses salariés ?",
    ["SPSTI"],
    ["Association régionale", "Équipe pluridisciplinaire"],
    "Structure",
    "Elle regroupe médecins, infirmiers et préventeurs.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+SPSTI", "CARSAT", "MDPH départementale", "CPAM")))
C(Carte("v71-183-18", "183-06", "prises-en-charge", "Au bout de la chaîne", "unique", 1,
    "Harnais, masque FFP3, lunettes : quel niveau de protection au travail ?",
    ["Individuelle"],
    ["Dernier recours", "Fournie gratuitement par l’employeur"],
    "Type",
    "L’employeur doit la fournir gratuitement.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Individuelle", "Collective", "Intégrée à la source", "Organisationnelle")))
C(Carte("v71-183-19", "183-06", "sante-publique", "Un inventaire obligatoire", "unique", 1,
    "Employeur et évaluation des dangers de chaque poste : dans quel registre les consigne-t-il ?",
    ["DUERP"],
    ["Mise à jour annuelle dès 11 salariés", "Conservé 40 ans"],
    "Document",
    "Il est conservé quarante ans.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+DUERP", "DMST", "Registre du commerce", "Bilan social")))
C(Carte("v71-183-20", "183-06", "prises-en-charge", "Capter à la source", "unique", 1,
    "Peintre exposé à des solvants dans un atelier clos : quelle protection collective d’abord ?",
    ["Hotte"],
    ["Aspiration à la source", "Avant tout équipement individuel"],
    "Équipement",
    "Le masque ne vient qu’en complément.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Hotte", "Masque à cartouche", "Gants en nitrile", "Crème barrière")))
C(Carte("v71-183-21", "183-01", "sante-publique", "Une cotisation patronale", "unique", 1,
    "SPST interentreprises : qui paie les visites des salariés ?",
    ["Employeurs"],
    ["Gratuit pour le salarié", "Cotisation par tête"],
    "Financeur",
    "Le salarié ne paie rien.",
    ("INRS · Évaluation des risques professionnels et principes généraux de prévention (Code du travail L4121-2)", "https://www.inrs.fr"), saisie=unique("+Employeurs", "Salariés", "Assurance maladie", "Mutuelles")))
