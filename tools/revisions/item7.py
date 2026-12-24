"""Item 7 · Droits individuels et collectifs du patient."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CSP = ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr")
COLL = ("Collège des enseignants de médecine légale et de santé publique · Item 7, droits du patient", "https://www.uness.fr")
HAS = ("HAS · Accès aux informations concernant la santé d’une personne, 2005 ; directives anticipées, 2016", "https://www.has-sante.fr")

LOT = Lot(items=[7], theme={7: "prevention"}, icone={7: "ethics"}, etiquette={7: "Droits du patient"})
C = LOT.cartes.append

C(Carte("droi-individuels", "7-01", "sante-publique", "Droits individuels du patient", "multi", 1,
    "Droits individuels du patient reconnus par la loi du 4 mars 2002 ?",
    ["Dignité, secret, information, consentement, accès au dossier, soulagement de la douleur"],
    ["Loi Kouchner", "Non-discrimination"],
    "Droits individuels",
    "Droits individuels : respect de la dignité, non-discrimination dans l’accès à la prévention et aux soins, respect de la vie privée et du secret, droit à l’information, consentement libre et éclairé et droit au refus, accès direct au dossier médical, désignation d’une personne de confiance, rédaction de directives anticipées, droit de recevoir des soins visant à soulager la douleur, libre choix du praticien et de l’établissement, indemnisation des accidents médicaux (ONIAM, commissions de conciliation et d’indemnisation).",
    CSP, saisie=multiple("+Accès direct au dossier médical", "+Soulagement de la douleur", "+Libre choix du praticien", "+Respect du secret", "Choix imposé du traitement au médecin", "Obtention d’un arrêt de travail sur demande")))
C(Carte("droi-collectifs", "7-02", "sante-publique", "Droits collectifs des patients", "multi", 2,
    "Droits collectifs des usagers du système de santé ?",
    ["Représentants des usagers, associations agréées, commission des usagers, action de groupe"],
    ["France Assos Santé", "Démocratie sanitaire"],
    "Droits collectifs",
    "Droits collectifs (démocratie sanitaire) : représentation des usagers par des associations agréées dans les instances de santé (conseils de surveillance des hôpitaux, conférences régionales de la santé et de l’autonomie, CPAM) ; commission des usagers (CDU) dans chaque établissement, qui veille au respect des droits et examine les plaintes ; Union nationale des associations agréées (France Assos Santé) ; action de groupe en santé depuis 2016 pour les dommages sériels liés à un produit de santé.",
    CSP, saisie=multiple("+Commission des usagers dans chaque établissement", "+Associations d’usagers agréées", "+Action de groupe en santé", "+Représentants des usagers au conseil de surveillance", "Droit de vote au conseil de l’Ordre", "Choix collectif des tarifs des médicaments")))
C(Carte("droi-devoirs", "7-03", "sante-publique", "Droits et devoirs du patient", "sort", 2,
    "Range chaque élément : droit ou devoir du patient ?",
    ["Devoirs : respect des personnels, des locaux, du règlement, des autres patients"],
    ["Charte de la personne hospitalisée", "Réciprocité"],
    "Droits et devoirs",
    "La charte de la personne hospitalisée rappelle les droits du patient mais aussi ses devoirs : respecter les autres patients et les personnels (toute violence est sanctionnée), les locaux et le matériel, le règlement intérieur de l’établissement (interdiction de fumer, horaires de visite), fournir des informations exactes sur son identité et sa couverture sociale. Le patient n’a pas d’obligation légale de se soigner (droit au refus), sauf exceptions (soins sans consentement en psychiatrie, vaccinations obligatoires).",
    CSP, saisie=tri("Droit du patient", "Devoir du patient", a=["Accéder à son dossier médical", "Refuser un traitement", "Désigner une personne de confiance"], b=["Respecter les soignants", "Respecter le règlement intérieur", "Respecter les autres patients"])))
C(Carte("droi-information", "7-04", "prises-en-charge", "Grands principes de l’information médicale", "multi", 1,
    "Caractéristiques de l’information due au patient ?",
    ["Loyale, claire, appropriée, au cours d’un entretien individuel, risques fréquents ou graves"],
    ["Article L.1111-2", "Preuve par tout moyen"],
    "Information",
    "L’information porte sur l’état de santé, les investigations et traitements proposés, leur utilité, urgence, conséquences, risques fréquents ou graves normalement prévisibles, alternatives et conséquences d’un refus. Elle est loyale, claire et appropriée, délivrée par chaque professionnel dans son domaine au cours d’un entretien individuel, l’écrit n’étant qu’un complément. Exceptions : urgence, impossibilité d’informer, refus de savoir (sauf risque pour les tiers). La preuve incombe au professionnel et se fait par tout moyen. Les risques nouveaux découverts après l’acte doivent aussi être signalés.",
    CSP, saisie=multiple("+Loyale", "+Claire", "+Appropriée", "+Délivrée au cours d’un entretien individuel", "Écrite", "Réservée à la famille")))
C(Carte("droi-consentement-mineur", "7-05", "prises-en-charge", "Consentement aux soins chez le mineur", "truefalse", 2,
    "Consentement aux soins du mineur : vrai ou faux ?",
    ["Titulaires de l’autorité parentale consentent ; avis du mineur recherché ; secret possible"],
    ["Majeur accompagnant", "Urgence"],
    "Consentement",
    "Chez le mineur, le consentement est donné par les titulaires de l’autorité parentale (un seul suffit pour un acte usuel, les deux pour un acte grave non urgent), mais le consentement du mineur doit être systématiquement recherché s’il est apte à exprimer sa volonté. Le mineur peut s’opposer à la consultation de ses parents pour garder le secret sur son état de santé : le médecin s’efforce d’obtenir son accord, puis peut agir s’il est accompagné d’un majeur de son choix (contraception, IVG, dépistage). En urgence vitale, le médecin délivre les soins indispensables.",
    CSP, saisie=vrai_faux("V Le consentement du mineur est recherché | Le consentement du mineur est ignoré", "V Le mineur peut garder le secret vis-à-vis de ses parents dans certains cas | Le mineur ne peut pas garder le secret vis-à-vis de ses parents", "F Le mineur n’a pas à être informé | Le mineur doit être informé de façon adaptée", "F Un acte grave non urgent se passe de l’accord des parents | Un acte grave non urgent nécessite l’accord des deux parents")))
C(Carte("droi-secret", "7-06", "prises-en-charge", "Partage des données de santé", "match", 2,
    "Associe chaque situation de partage d’informations à la règle applicable.",
    ["Équipe de soins : partage sauf opposition ; hors équipe : consentement préalable ; famille : avec accord"],
    ["Secret partagé", "Mon espace santé"],
    "Secret médical",
    "Le secret médical couvre tout ce qui est vu, entendu, compris. Partage entre professionnels (article L.1110-4) : au sein d’une équipe de soins, les informations strictement nécessaires à la coordination ou à la continuité des soins sont partagées, le patient étant informé et pouvant s’y opposer ; hors équipe de soins, son consentement préalable est requis. La famille et les proches ne reçoivent les informations nécessaires (pronostic grave) que si le patient ne s’y oppose pas ; après le décès, les ayants droit accèdent à certaines informations (causes de la mort, défense de la mémoire, droits). Le secret n’est pas opposable au patient lui-même.",
    CSP, saisie=appariement(("Infirmier de l’équipe de soins", "Partage sauf opposition du patient"), ("Médecin hors de l’équipe de soins", "Consentement préalable du patient"), ("Employeur", "Aucune information médicale"), ("Ayants droit après le décès", "Accès limité aux causes du décès et aux droits"))))
C(Carte("droi-dossier", "7-07", "prises-en-charge", "Dossier médical", "truefalse", 2,
    "Dossier médical : vrai ou faux ?",
    ["Accès direct, délai 8 jours (2 mois si plus de 5 ans), conservation 20 ans à l’hôpital"],
    ["48 heures de réflexion", "Notes personnelles"],
    "Dossier",
    "Le dossier médical contient les informations formalisées (comptes rendus, résultats, prescriptions, consentements, correspondances) ; il est tenu par tout établissement et tout médecin. Le patient y accède directement ou par un médecin de son choix : communication au plus tôt après 48 heures de réflexion et au plus tard dans les 8 jours (2 mois si les informations datent de plus de 5 ans). En établissement de santé, conservation 20 ans après le dernier passage (prolongée chez le mineur jusqu’à ses 28 ans au moins, 10 ans après le décès).",
    HAS, saisie=vrai_faux("V Le patient peut accéder directement à son dossier | Le patient doit passer par son médecin traitant", "V Le délai est de 8 jours pour des informations récentes | Le délai est de 2 mois pour des informations récentes", "F Le patient doit passer par un avocat | Le patient y accède sans intermédiaire", "F Le dossier hospitalier est détruit après 2 ans | Le dossier hospitalier est conservé au moins 20 ans")))
C(Carte("droi-autonomie", "7-08", "methodologie", "Définitions de l’autonomie", "match", 2,
    "Associe chaque sens du mot autonomie à sa définition.",
    ["Éthique : se donner sa propre loi ; fonctionnelle : réaliser seul les activités quotidiennes"],
    ["Auto-nomos", "Dépendance"],
    "Autonomie",
    "Autonomie (du grec autos, soi-même, et nomos, la loi) : au sens éthique et juridique, capacité d’une personne à se gouverner elle-même, à décider pour elle-même de façon libre et éclairée (principe du respect de l’autonomie, consentement). Au sens fonctionnel (gériatrie, handicap), capacité à réaliser seul les activités de la vie quotidienne ; son contraire est la dépendance, évaluée par des grilles (ADL de Katz, IADL de Lawton, AGGIR). Une personne dépendante physiquement peut rester pleinement autonome dans ses décisions.",
    COLL, saisie=appariement(("Autonomie au sens éthique", "Capacité à décider pour soi-même"), ("Autonomie fonctionnelle", "Capacité à réaliser seul les actes quotidiens"), ("Dépendance", "Besoin d’aide pour les actes quotidiens"))))
C(Carte("droi-refus", "7-09", "prises-en-charge", "Refus de soins", "sort", 2,
    "Range chaque situation : refus de soins légitime ou illégal ?",
    ["Le patient peut refuser ; le médecin ne peut refuser pour un motif discriminatoire"],
    ["CSS, AME", "Continuité des soins"],
    "Refus de soins",
    "Le refus de soins désigne d’abord le droit du patient de refuser un acte ou un traitement, après information sur ses conséquences, à respecter même s’il met sa vie en danger (réitération, traçabilité). Il désigne aussi le refus d’un professionnel de soigner : possible pour des raisons professionnelles ou personnelles hors urgence (clause de conscience), à condition d’en informer le patient et d’assurer la continuité des soins ; il est illégal s’il est discriminatoire (origine, bénéficiaire de la complémentaire santé solidaire ou de l’AME, handicap, orientation sexuelle).",
    CSP, saisie=tri("Refus légitime", "Refus illégal", a=["Patient majeur informé qui refuse une transfusion", "Médecin invoquant sa clause de conscience pour une IVG en orientant", "Patient qui refuse une chimiothérapie après information"], b=["Médecin refusant un bénéficiaire de l’AME", "Refus de soigner en raison de l’origine", "Refus de soins en urgence vitale"])))
C(Carte("droi-directives", "7-10", "prises-en-charge", "Recueil et consultation des directives anticipées", "multi", 2,
    "Conditions de validité des directives anticipées ?",
    ["Écrites, datées, signées, identité de l’auteur ; majeur ; consultées si le patient ne peut s’exprimer"],
    ["Si incapacité d’écrire", "Mon espace santé"],
    "Directives anticipées",
    "Toute personne majeure peut rédiger des directives anticipées : document écrit, daté et signé, avec nom, prénom, date et lieu de naissance (sur papier libre ou modèle HAS). Si la personne ne peut écrire, deux témoins attestent que le document exprime sa volonté. Un majeur sous tutelle peut en rédiger avec l’autorisation du juge ou du conseil de famille. Elles sont conservées dans le dossier médical, Mon espace santé, par la personne de confiance ou un proche. Le médecin doit les rechercher et les consulter dès que le patient est hors d’état d’exprimer sa volonté, notamment avant une décision de limitation ou d’arrêt des traitements.",
    HAS, saisie=multiple("+Document écrit, daté et signé", "+Identité complète de l’auteur", "+Deux témoins si la personne ne peut écrire", "+Consultées si le patient ne peut s’exprimer", "Validation par un notaire", "Renouvellement tous les 3 ans")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "droi-refus": "edn-007-09-v57",
    "droi-individuels": "lot-007-01",
    "droi-collectifs": "lot-007-02",
    "droi-devoirs": "lot-007-03",
    "droi-information": "lot-007-04",
    "droi-consentement-mineur": "lot-007-05",
    "droi-secret": "lot-007-06",
    "droi-dossier": "lot-007-07",
    "droi-autonomie": "lot-007-08",
    "droi-directives": "lot-007-10"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("droi-v-mineur", "007-05", "sante-publique", "Consentement du mineur", "single", 6,
    "Mineure demandant le secret envers ses parents pour un soin nécessaire : conduite ?",
    ["Possible avec un majeur"],
    ["Secret", "Accompagnant", "Autorité parentale"],
    "Exception",
    "Consentement du mineur : les titulaires de l’autorité parentale consentent, l’avis du mineur est recherché. Exception (L1111-5) : un mineur peut s’opposer à la consultation de ses parents pour un soin nécessaire ; le médecin s’efforce d’obtenir son accord, puis le mineur se fait accompagner d’un majeur de son choix.",
    CSP, saisie=unique("+Possible avec un majeur", "Accord parental exigé", "Refus du soin par le médecin", "Attendre la majorité")))
C(Carte("droi-v-refus", "007-09", "sante-publique", "Refus de soin", "truefalse", 6,
    "Refus de soins par un patient : vrai ou faux ?",
    ["Respecté, informé, tracé"],
    ["Volonté", "Conséquences", "Dossier"],
    "Autonomie",
    "Un patient majeur capable peut refuser tout traitement. Le médecin respecte sa volonté après l’avoir informé des conséquences, peut proposer un délai de réflexion, recourir à un autre médecin, et consigne le refus dans le dossier. Le médecin ne peut refuser de soigner pour un motif discriminatoire.",
    CSP, saisie=vrai_faux("V Un patient majeur capable peut refuser un traitement | Un patient majeur capable ne peut pas refuser un traitement",
                          "V Le médecin informe des conséquences du refus | Le médecin s’abstient d’informer en cas de refus",
                          "F Le refus est respecté sans trace écrite | Le refus est consigné dans le dossier")))
C(Carte("droi-v-da", "007-10", "sante-publique", "Directives anticipées", "single", 6,
    "Directives anticipées : durée de validité ?",
    ["Illimitée"],
    ["Révisables", "Révocables", "Loi de 2016"],
    "Depuis 2016",
    "Directives anticipées : écrites, datées, signées par une personne majeure (identité de l’auteur), valables sans limite de durée, révisables et révocables à tout moment. Elles s’imposent au médecin sauf urgence vitale le temps d’évaluer, ou si elles paraissent manifestement inappropriées (procédure collégiale).",
    CSP, saisie=unique("+Illimitée", "Trois ans renouvelables", "Un an", "Cinq ans")))
C(Carte("droi-w-consent", "007-05", "methodologie", "Consentement éclairé", "single", 6,
    "Consentement aux soins : caractéristique exigée ?",
    ["Libre et éclairé"],
    ["Information préalable", "Sans contrainte", "Révocable"],
    "Qualités du consentement",
    "Consentement : libre (sans contrainte), éclairé (après information loyale, claire et appropriée), révocable à tout moment ; écrit dans certains cas (recherche, IVG, don d’organes vivant, AMP). La preuve de l’information incombe au médecin.",
    CSP, saisie=unique("+Libre et éclairé", "Écrit dans chaque situation", "Définitif", "Donné par la famille du patient majeur")))
C(Carte("droi-w-refus", "007-09", "methodologie", "Refus de soin", "single", 6,
    "Patient majeur lucide refusant un soin vital : conduite du médecin ?",
    ["Respecter le refus, réinformer"],
    ["Délai de réflexion", "Traçabilité", "Autonomie"],
    "Respect de la volonté",
    "Refus de soins : le médecin doit respecter la volonté du patient après l’avoir informé des conséquences, lui laisser un délai raisonnable, réitérer l’information, faire appel à un confrère, tracer au dossier ; poursuivre l’accompagnement et les soins palliatifs.",
    CSP, saisie=unique("+Respecter le refus, réinformer", "Passer outre", "Demander l’avis de la famille et l’imposer", "Sortir le patient contre son gré")))
C(Carte("droi-w-da", "007-10", "methodologie", "Directives anticipées", "single", 6,
    "Directives anticipées : valeur pour le médecin ?",
    ["Elles s’imposent, sauf exceptions"],
    ["Loi de 2016", "Urgence", "Inappropriées"],
    "Force contraignante",
    "Directives anticipées (loi Claeys-Leonetti 2016) : écrites, datées, signées, sans limite de durée, révocables ; elles s’imposent au médecin, sauf urgence vitale le temps d’évaluer la situation ou si elles sont manifestement inappropriées (décision collégiale).",
    CSP, saisie=unique("+Elles s’imposent, sauf exceptions", "Simple avis consultatif", "Valables 3 ans", "Valables si validées par un notaire")))
C(Carte("droi-w-indiv", "007-01", "sante-publique", "Droits individuels", "single", 6,
    "Droit du patient instauré par la loi du 4 mars 2002 ?",
    ["Accès direct au dossier médical"],
    ["Copie", "Sans intermédiaire", "Délai"],
    "Loi Kouchner",
    "Loi du 4 mars 2002 : information, consentement, accès direct au dossier médical (8 jours, 2 mois si > 5 ans), personne de confiance, secret, non-discrimination, dignité, soulagement de la douleur.",
    CSP, saisie=unique("+Accès direct au dossier médical", "Libre choix du tarif", "Droit au remboursement intégral", "Choix de l’interne de garde")))
C(Carte("droi-w-info", "007-04", "methodologie", "Information médicale", "single", 6,
    "Information du patient : forme principale requise ?",
    ["Entretien individuel oral"],
    ["Consultation", "Écrit complémentaire", "Adapté"],
    "Modalité",
    "Information : délivrée lors d’un entretien individuel, oral, loyale, claire et appropriée, portant sur les investigations, traitements, risques fréquents ou graves normalement prévisibles, alternatives et conséquences d’un refus ; un document écrit peut compléter.",
    HAS, saisie=unique("+Entretien individuel oral", "Formulaire signé sans entretien", "Affichage en salle d’attente", "Courriel envoyé après l’intervention")))
C(Carte("droi-w-partage", "007-06", "methodologie", "Partage des données", "single", 6,
    "Partage d’informations entre soignants de la même équipe de soins : condition ?",
    ["Patient informé, sans opposition"],
    ["Équipe de soins", "Nécessaire", "Prise en charge"],
    "Secret partagé",
    "Secret partagé : au sein de l’équipe de soins, échange des informations strictement nécessaires à la prise en charge, le patient étant informé et pouvant s’opposer. Hors équipe de soins : consentement préalable requis.",
    CSP, saisie=unique("+Patient informé, sans opposition", "Accord écrit de la famille", "Autorisation du directeur", "Libre accès de chaque soignant au dossier entier")))
C(Carte("droi-w-dossier", "007-07", "seuils", "Dossier médical", "single", 6,
    "Dossier hospitalier d’un adulte : durée de conservation après le dernier passage ?",
    ["20 ans"],
    ["Archivage", "Établissement", "Délai légal"],
    "Durée légale",
    "Dossier médical hospitalier : conservé 20 ans après le dernier séjour ou la dernière consultation (prolongé pour les mineurs jusqu’à leurs 28 ans ; 10 ans après le décès). Contenu : informations formalisées (observations, comptes rendus, prescriptions).",
    HAS, saisie=unique("+20 ans", "5 ans", "100 ans", "Jusqu’au décès du médecin")))
C(Carte("droi-w-auto", "007-08", "mecanismes", "Autonomie", "single", 6,
    "Principe éthique fondant le consentement aux soins ?",
    ["Autonomie"],
    ["Liberté", "Décision", "Volonté"],
    "Principe éthique",
    "Principes éthiques : autonomie (droit du patient à décider pour lui-même), bienfaisance, non-malfaisance, justice. L’autonomie fonde l’information et le consentement ; elle se distingue de l’autonomie fonctionnelle (capacités de la vie quotidienne).",
    COLL, saisie=unique("+Autonomie", "Bienfaisance", "Justice", "Non-malfaisance")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("droi-y-da1", "007-10", "methodologie", "Directives anticipées : force", "truefalse", 5,
    "Directives anticipées (loi Claeys-Leonetti 2016) : vrai ou faux ?",
    ["Vrai"],
    ["Urgence", "Inapproprié", "Collégial"],
    "Valeur",
    "Elles s’imposent au médecin sauf en cas d’urgence vitale le temps d’évaluer la situation, ou si elles paraissent manifestement inappropriées (décision collégiale) ; valables sans limite de durée, révisables à tout moment.",
    CSP, saisie=vrai_faux("V Elles sont valables sans limite de durée | Elles sont valables 3 ans",
                        "V Elles s’imposent sauf exceptions | Elles ont une valeur consultative",
                        "V L’urgence vitale permet de différer leur application | L’urgence vitale interdit d’en tenir compte ensuite")))
C(Carte("droi-y-da2", "007-10", "methodologie", "Rédaction des directives anticipées", "multi", 5,
    "Directives anticipées : conditions de rédaction ?",
    ["Sur papier libre possible", "Datées et signées", "Identité avec date et lieu de naissance"],
    ["Forme", "Signature", "État civil"],
    "Recueil",
    "Directives anticipées : écrites (modèle ou papier libre), datées, signées, avec nom, prénom, date et lieu de naissance ; si la personne ne peut écrire, deux témoins attestent. Un majeur sous tutelle peut en rédiger avec l’autorisation du juge ou du conseil de famille.",
    COLL, saisie=multiple("+Sur papier libre possible", "+Datées et signées", "+Identité avec date et lieu de naissance", "Validées par un notaire", "Renouvelées chaque année")))
C(Carte("droi-y-da3", "007-10", "methodologie", "Consultation des directives", "single", 5,
    "Quand le médecin doit-il consulter les directives anticipées ?",
    ["Patient hors d’état d’exprimer sa volonté"],
    ["Conscience", "Fin de vie", "Inconscient"],
    "Situation",
    "Le médecin doit les consulter dès que le patient est hors d’état d’exprimer sa volonté ; elles sont conservées dans le dossier médical, le DMP ou par la personne de confiance.",
    CSP, saisie=unique("+Patient hors d’état d’exprimer sa volonté", "À chaque consultation de routine du cabinet", "Après le décès pour la succession", "Sur demande écrite de la famille proche")))
C(Carte("droi-y-da4", "007-10", "methodologie", "Tutelle et directives", "single", 6,
    "Majeur sous tutelle souhaitant rédiger des directives anticipées : condition ?",
    ["Autorisation du juge"],
    ["Protection", "Conseil de famille", "Tuteur"],
    "Tutelle",
    "Un majeur sous tutelle peut rédiger des directives anticipées avec l’autorisation du juge ou du conseil de famille ; le tuteur ne peut ni l’assister ni le représenter pour cela.",
    COLL, saisie=unique("+Autorisation du juge", "Signature du tuteur", "Avis du médecin traitant", "Interdiction par la loi")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("droi-j-aut1", "007-08", "methodologie", "Autonomie et dépendance", "truefalse", 4,
    "Autonomie d’une personne dépendante : vrai ou faux ?",
    ["Deux notions distinctes"],
    ["Décision", "Physique"],
    "Distinction",
    "L’autonomie au sens éthique (se donner sa propre loi, décider pour soi) se distingue de l’autonomie fonctionnelle ; une personne dépendante physiquement peut rester pleinement autonome dans ses décisions ; l’autonomie fonde l’information et le consentement.",
    COLL, saisie=vrai_faux("V Une personne dépendante peut décider pour elle | Une personne dépendante perd le droit de décider",
                           "V L’autonomie fonde le consentement aux soins | Le consentement ne découle pas de l’autonomie",
                           "F Autonomie et indépendance fonctionnelle sont synonymes | Autonomie et indépendance fonctionnelle sont distinctes")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("droi-h-info1", "007-04", "methodologie", "Information : risques nouveaux", "truefalse", 5,
    "Information médicale du patient : vrai ou faux ?",
    ["Risques découverts après l’acte signalés"],
    ["L1111-2", "Entretien"],
    "Information",
    "L’information porte sur l’état de santé, les investigations, traitements, leur utilité, urgence, risques fréquents ou graves prévisibles, alternatives et conséquences d’un refus ; délivrée lors d’un entretien individuel ; les risques nouveaux identifiés après l’acte doivent aussi être signalés. Preuve à la charge du professionnel.",
    CSP, saisie=vrai_faux("V La preuve de l’information incombe au professionnel | La preuve de l’information incombe au patient",
                          "V Les alternatives thérapeutiques font partie de l’information | Les alternatives thérapeutiques restent hors de l’information",
                          "F Un document écrit remplace l’entretien | Un document écrit complète l’entretien")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("droi-e-min1", "007-05", "sante-publique", "Mineur : secret envers les parents", "single", 5,
    "Mineur refusant l’information de ses parents pour un soin nécessaire : condition ?",
    ["Accompagné d’un majeur"],
    ["Secret", "Article L1111-5", "Autorité parentale"],
    "Condition",
    "Le médecin s’efforce d’obtenir l’accord du mineur pour consulter ses parents ; s’il maintient son opposition, le médecin peut agir s’il est accompagné d’un majeur de son choix.",
    CSP, saisie=unique("+Accompagné d’un majeur", "Accord du juge des enfants", "Âge d’au moins 17 ans", "Avis du directeur")))
C(Carte("droi-e-min2", "007-05", "sante-publique", "Refus parental et urgence", "single", 5,
    "Refus parental mettant gravement en danger un mineur : le médecin ?",
    ["Délivre les soins indispensables"],
    ["Urgence", "Autorité parentale", "Santé du mineur"],
    "Conduite",
    "Si le refus d’un traitement par les titulaires de l’autorité parentale risque d’entraîner des conséquences graves pour la santé du mineur, le médecin délivre les soins indispensables.",
    CSP, saisie=unique("+Délivre les soins indispensables", "Attend l’accord écrit", "Transfère le dossier", "Renonce au traitement")))
C(Carte("droi-e-par1", "007-06", "sante-publique", "Partage : quelles informations", "single", 4,
    "Échange entre professionnels d’une équipe de soins : quelles informations ?",
    ["Strictement nécessaires"],
    ["Coordination", "Secret partagé", "Prise en charge"],
    "Périmètre",
    "Les professionnels d’une même équipe de soins peuvent échanger les informations strictement nécessaires à la coordination ou à la continuité des soins, sauf opposition du patient dûment informé.",
    CSP, saisie=unique("+Strictement nécessaires", "Dossier complet", "Antécédents familiaux", "Données administratives")))
C(Carte("droi-e-par2", "007-06", "sante-publique", "Diagnostic grave et proches", "single", 5,
    "Diagnostic grave : information des proches sans opposition du patient ?",
    ["Informations nécessaires au soutien"],
    ["Famille", "Personne de confiance", "Secret"],
    "Limite",
    "En cas de diagnostic ou de pronostic grave, le secret ne s’oppose pas à ce que la famille, les proches ou la personne de confiance reçoivent les informations nécessaires destinées à leur permettre d’apporter un soutien, sauf opposition du patient.",
    CSP, saisie=unique("+Informations nécessaires au soutien", "Copie du dossier", "Compte rendu opératoire", "Résultats biologiques")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("droi-n-dos1", "007-07", "sante-publique", "Accès au dossier", "single", 4,
    "Dossier médical de moins de 5 ans : délai de communication ?",
    ["8 jours"],
    ["48 heures", "Réflexion"],
    "Délai",
    "Le patient accède directement à son dossier : communication au plus tôt après 48 heures de réflexion et au plus tard dans les 8 jours (2 mois si informations de plus de 5 ans). En établissement de santé, le dossier est tenu par tout établissement et contient notamment les comptes rendus ; conservation 20 ans après le dernier séjour, prolongée chez le mineur jusqu’à ses 28 ans au moins, et 10 ans après le décès.",
    CSP, saisie=unique("+8 jours", "48 heures", "2 mois", "1 an")))
C(Carte("droi-n-dos2", "007-07", "sante-publique", "Conservation du dossier", "single", 4,
    "Dossier hospitalier : durée de conservation ?",
    ["20 ans après le dernier séjour"],
    ["Mineur", "Décès"],
    "Durée",
    "Conservation 20 ans après le dernier séjour ; chez le mineur, jusqu’à ses 28 ans au moins ; 10 ans après le décès.",
    CSP, saisie=unique("+20 ans après le dernier séjour", "5 ans", "100 ans", "Jusqu’au décès du patient, puis destruction")))
C(Carte("droi-n-dos3", "007-07", "sante-publique", "Dossier de l’enfant", "single", 5,
    "Dossier d’un patient hospitalisé à 5 ans : conservation au minimum jusqu’à ?",
    ["Ses 28 ans"],
    ["Mineur", "Majorité"],
    "Durée",
    "Pour un mineur, la conservation est prolongée au moins jusqu’à ses 28 ans (majorité + 10 ans), si cela dépasse 20 ans après le dernier séjour.",
    CSP, saisie=unique("+Ses 28 ans", "Ses 18 ans", "Ses 21 ans", "Ses 40 ans")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("droi-r-ref1", "007-09", "sante-publique", "Refus de soins", "truefalse", 5,
    "Refus de soins, patient et médecin : vrai ou faux ?",
    ["Évaluer"],
    ["Continuité", "Discrimination"],
    "Droit",
    "Le refus de soins désigne d’abord le droit du patient de refuser un acte, à respecter même s’il met sa vie en danger (après information). Le médecin peut refuser de soigner pour des raisons professionnelles ou personnelles hors urgence, à condition d’assurer la continuité des soins ; refus discriminatoire interdit (bénéficiaire de la complémentaire santé solidaire).",
    CSP, saisie=vrai_faux("V Patient : refus respecté même si sa vie est en danger | Patient : refus ignoré si sa vie est en danger", "V Médecin : refus possible hors urgence | Médecin : refus possible en urgence vitale", "V Refus d’un bénéficiaire de la C2S interdit | Refus d’un bénéficiaire de la C2S autorisé")))
C(Carte("droi-r-dev1", "007-03", "sante-publique", "Devoirs du patient", "multiple", 4,
    "Devoirs du patient hospitalisé ?",
    ["Identité exacte", "Respect du personnel", "Interdiction de fumer", "Respect des autres patients"],
    ["Charte", "Hôpital"],
    "Charte",
    "La charte de la personne hospitalisée rappelle les droits et les devoirs : fournir des informations exactes sur son identité, respecter le personnel et les autres patients (toute violence est sanctionnée), interdiction de fumer, respect des locaux. Le patient n’a pas d’obligation légale de se soigner (exceptions : soins sans consentement en psychiatrie, obligations vaccinales).",
    CSP, saisie=multiple("+Identité exacte", "+Respect du personnel", "+Interdiction de fumer", "+Respect des autres patients", "Obligation de se soigner", "Accepter les examens proposés")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("droi-t-col1", "007-02", "sante-publique", "Droits collectifs des patients", "multiple", 4,
    "Droits collectifs des usagers : dispositifs ?",
    ["Représentants des usagers", "Action de groupe", "France Assos Santé"],
    ["Démocratie", "2002"],
    "Droits collectifs",
    "Démocratie sanitaire : représentants des usagers (commission des usagers, conférences régionales de la santé et de l’autonomie), France Assos Santé, action de groupe en santé depuis 2016 pour les dommages sériels liés à un produit de santé.",
    CSP, saisie=multiple("+Représentants des usagers", "+Action de groupe", "+France Assos Santé", "Accès direct au dossier d’autrui", "Choix du chef de service")))
C(Carte("droi-t-col2", "007-02", "sante-publique", "Action de groupe en santé", "single", 4,
    "Action de groupe en santé : objet ?",
    ["Dommages sériels d’un produit"],
    ["2016", "Association agréée"],
    "Droits collectifs",
    "Action de groupe en santé (loi 2016) : portée par une association d’usagers agréée pour les dommages sériels causés par un produit de santé.",
    CSP, saisie=unique("+Dommages sériels d’un produit", "Faute individuelle d’un médecin isolé", "Retard d’un rendez-vous", "Litige d’honoraires")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("droi-c-da1", "007-10", "sante-publique", "Directives anticipées et tutelle", "truefalse", 4,
    "Directives anticipées d’un majeur sous tutelle : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Protection", "Fin de vie"],
    "Majeur protégé",
    "Le majeur sous tutelle peut rédiger des directives anticipées avec l’autorisation du juge ou du conseil de famille ; le tuteur ne peut ni l’assister ni le représenter pour cela.",
    CSP, saisie=vrai_faux("V Autorisation du juge ou du conseil de famille | Autorisation du tuteur suffisante", "V Le tuteur ne le représente pas | Le tuteur peut les rédiger à sa place", "V Rédaction possible avec autorisation | Rédaction interdite au majeur sous tutelle")))
C(Carte("droi-c-da2", "007-10", "sante-publique", "Écarter des directives anticipées", "multiple", 3,
    "Directives anticipées : situations où le médecin peut les écarter ?",
    ["Urgence vitale pendant l’évaluation", "Manifestement inappropriées"],
    ["Fin de vie", "Collégial"],
    "Loi Claeys-Leonetti 2016",
    "Les directives anticipées s’imposent au médecin (loi Claeys-Leonetti 2016), sauf en urgence vitale le temps d’évaluer la situation, ou si elles paraissent manifestement inappropriées ou non conformes à la situation médicale, après procédure collégiale. Elles sont conservées dans le dossier médical ou Mon espace santé.",
    CSP, saisie=multiple("+Urgence vitale pendant l’évaluation", "+Manifestement inappropriées", "Rédaction de plus de 3 ans", "Désaccord de la famille")))
C(Carte("droi-c-da3", "007-10", "sante-publique", "Conserver les directives anticipées", "multiple", 2,
    "Directives anticipées : lieux de conservation possibles ?",
    ["Mon espace santé", "Dossier médical", "Personne de confiance"],
    ["Accès", "Rédaction"],
    "Conservation",
    "Elles peuvent être conservées dans le dossier médical, Mon espace santé, ou confiées à la personne de confiance ou à un proche ; elles sont révisables et révocables à tout moment, sans limite de validité.",
    HAS, saisie=multiple("+Mon espace santé", "+Dossier médical", "+Personne de confiance", "Mairie", "Caisse de retraite")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("droi-n2-ind1", "007-01", "sante-publique", "Droits issus de la loi du 4 mars 2002", "multiple", 3,
    "Loi du 4 mars 2002 : droits individuels du patient ?",
    ["Désigner une personne de confiance", "Accéder directement à son dossier", "Être indemnisé d’un accident médical"],
    ["Usager", "Loi"],
    "Droits",
    "La loi du 4 mars 2002 consacre l’information et le consentement, l’accès direct au dossier, la désignation d’une personne de confiance, l’indemnisation des accidents médicaux (ONIAM) ; s’y ajoutent le droit de recevoir des soins visant à soulager la douleur, la non-discrimination dans l’accès à la prévention et aux soins, les directives anticipées (loi de 2005).",
    CSP, saisie=multiple("+Désigner une personne de confiance", "+Accéder directement à son dossier", "+Être indemnisé d’un accident médical", "Choisir le juge de son litige", "Exiger un traitement non indiqué")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("droi-q2-min1", "007-05", "sante-publique", "Consentement et mineur", "truefalse", 3,
    "Soins d’un mineur et autorité parentale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Parents", "Accord"],
    "Mineur",
    "Acte usuel : l’accord d’un seul parent suffit. Refus parental d’un traitement aux conséquences graves : le médecin délivre les soins indispensables. Mineur souhaitant le secret : le médecin s’efforce d’obtenir son accord pour consulter les parents, puis peut agir s’il est accompagné d’un majeur de son choix. La preuve de l’information incombe au médecin.",
    CSP, saisie=vrai_faux("V Acte usuel : accord d’un parent | Acte usuel : accord des deux parents requis", "V Secret possible avec un majeur accompagnant | Secret refusé au mineur ici", "V Preuve de l’information : au médecin | Preuve de l’information : au patient")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("droi-a3-dou1", "007-01", "sante-publique", "Droit au soulagement de la douleur", "truefalse", 1,
    "Droits individuels du patient : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Loi", "Patient"],
    "Droits",
    "Droits individuels : dignité, non-discrimination dans l’accès à la prévention et aux soins, soins visant à soulager la douleur, information, consentement et droit au refus, secret, accès au dossier (8 jours, 2 mois si > 5 ans), personne de confiance, directives anticipées.",
    CSP, saisie=vrai_faux("V Soulagement de la douleur | Douleur prise en charge à la demande du médecin", "V Droit au refus de soins | Refus possible si le médecin l’accepte", "V Rédiger des directives anticipées | Directives réservées aux patients en fin de vie")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("droi-c3-mort1", "007-07", "sante-publique", "Dossier médical après le décès", "unique", 2,
    "Dossier médical d’un patient décédé : durée de conservation ?",
    ["10 ans après le décès"],
    ["Dossier", "Décès"],
    "Après décès",
    "Le dossier médical est tenu par tout établissement de santé ; il contient notamment les comptes rendus ; accès direct par le patient, communication au plus tôt après 48 heures de réflexion, dans les 8 jours (2 mois si plus de 5 ans) ; conservation 20 ans après le dernier séjour, prolongée chez le mineur jusqu’à ses 28 ans au moins, et 10 ans après le décès.",
    CSP, saisie=unique("+10 ans après le décès", "1 an après le décès", "30 ans après le décès", "Destruction au décès")))
C(Carte("droi-c3-delai1", "007-07", "sante-publique", "Dossier médical : délai minimal", "unique", 2,
    "Demande d’accès au dossier médical : délai minimal avant communication ?",
    ["48 heures"],
    ["Dossier", "Accès"],
    "Réflexion",
    "Accès au dossier médical : direct ou par un médecin choisi ; communication au plus tôt après 48 heures de réflexion, au plus tard dans les 8 jours (2 mois pour les informations de plus de 5 ans).",
    CSP, saisie=unique("+48 heures", "24 heures", "8 jours", "15 jours ouvrés")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("droi-d3-pc1", "007-06", "sante-publique", "Diagnostic grave : proches", "multiple", 2,
    "Pronostic grave : qui peut recevoir les informations nécessaires ?",
    ["Famille", "Proches", "Personne de confiance"],
    ["Secret", "Information"],
    "Destinataires",
    "Secret médical (article L.1110-4) : il couvre tout ce qui est vu, entendu, compris ; partage possible au sein de l’équipe de soins, le patient pouvant s’y opposer ; en cas de diagnostic ou pronostic grave, le secret ne s’oppose pas à ce que la famille, les proches ou la personne de confiance reçoivent les informations nécessaires destinées à leur permettre de soutenir le patient, sauf opposition ; le secret n’est pas opposable au patient lui-même.",
    CSP, saisie=multiple("+Famille", "+Proches", "+Personne de confiance", "Employeur", "Assureur")))

# --- couverture 2026-12 (vague 37) ---

# --- couverture 2026-12 (vague 41) ---
C(Carte("droi-i3-sec1", "007-06", "methodologie", "Secret médical et partage", "truefalse", 2,
    "Secret médical et partage d’informations : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Secret", "Équipe"],
    "Partage",
    "Le secret médical (article L.1110-4 du CSP) couvre tout ce qui est vu, entendu, compris ; les professionnels d’une même équipe de soins peuvent échanger les informations strictement nécessaires à la coordination, le patient pouvant s’y opposer ; en cas de diagnostic grave, le secret ne s’oppose pas à ce que la famille ou la personne de confiance reçoivent les informations nécessaires destinées à leur permettre d’apporter un soutien, sauf opposition du patient ; le secret n’est pas opposable au patient lui-même.",
    CSP, saisie=vrai_faux("V Secret non opposable au patient | Secret opposable au patient", "V Partage limité au strict nécessaire | Partage libre du dossier complet", "F Partage interdit au sein de l’équipe | Partage possible au sein de l’équipe")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("droi-j3-dev1", "007-03", "sante-publique", "Droits et devoirs du patient", "truefalse", 2,
    "Droits et devoirs du patient : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Patient", "Hôpital"],
    "Devoirs",
    "La charte de la personne hospitalisée rappelle les droits du patient mais aussi ses devoirs : respect des personnels et des autres patients (toute violence est sanctionnée), des locaux, des horaires de visite, fournir des informations exactes sur son identité et sa couverture sociale ; le patient n’a pas d’obligation légale de se soigner, sauf exceptions (soins sans consentement en psychiatrie, certaines vaccinations).",
    CSP, saisie=vrai_faux("V Pas d’obligation légale de se soigner | Obligation légale de se soigner", "V Identité exacte à fournir | Identité facultative à l’hôpital", "F Violence tolérée si le patient souffre | Violence sanctionnée")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("droi-k3-info1", "007-04", "sante-publique", "Information médicale", "truefalse", 2,
    "Informer le patient avant un acte : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Patient", "Entretien"],
    "Information",
    "L’information porte sur l’état de santé, les investigations et traitements proposés, leur utilité, urgence, conséquences, risques fréquents ou graves normalement prévisibles, alternatives et conséquences d’un refus ; délivrée par chaque professionnel dans son domaine au cours d’un entretien individuel, appropriée ; le refus de savoir est respecté, sauf risque pour les tiers ; preuve par tout moyen.",
    CSP, saisie=vrai_faux("V Entretien individuel | Simple affichage en salle d’attente", "V Refus de savoir respecté sauf risque pour les tiers | Refus de savoir non respecté", "F Risques graves exceptionnels inclus | Risques graves normalement prévisibles")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("droi-s3-inf1", "007-05", "sante-publique", "Information préalable : qualités", "multiple", 2,
    "Consentement aux soins : qualités de l’information délivrée au patient ?",
    ["Loyale", "Claire", "Appropriée"],
    ["Patient", "Information"],
    "Qualités",
    "Consentement éclairé : libre, recueilli après information loyale, claire et appropriée sur l’état de santé, les traitements et leurs risques ; il peut être retiré à tout moment ; mineur : le médecin peut se dispenser du consentement parental si le mineur garde le secret, puis peut agir s’il est accompagné d’un majeur de son choix ; refus parental d’un traitement aux conséquences graves : soins indispensables délivrés.",
    CSP, saisie=multiple("+Loyale", "+Claire", "+Appropriée", "Obligatoirement écrite", "Délivrée par un tiers")))

# --- questions nouvelles v69 ---
C(Carte("v69-007-01", "007-08", "sante-publique", "Autonomie décisionnelle", "unique", 3,
    "Patient dépendant pour la toilette mais lucide : quelle autonomie garde-t-il entière ?",
    ["Autonomie décisionnelle"],
    ["Aide pour se laver", "Discernement intact"],
    "Choisir n’est pas faire",
    "L’autonomie décisionnelle (choisir pour soi) est distincte de l’autonomie fonctionnelle (faire seul les gestes du quotidien) : une personne dépendante mais lucide consent ou refuse elle-même.",
    ("Collège des enseignants de médecine légale et de santé publique · Item 7, droits du patient", "https://www.uness.fr"), saisie=unique("+Autonomie décisionnelle", "Autonomie fonctionnelle", "Autonomie motrice", "Autonomie financière")))
C(Carte("v69-007-02", "007-09", "sante-publique", "Refus d’un traitement vital", "unique", 5,
    "Patient lucide qui refuse un traitement vital : que doit-il faire de ce refus ?",
    ["Le réitérer"],
    ["Majeur capable", "Vie en danger"],
    "Délai raisonnable",
    "Si le refus met la vie en danger, le patient réitère sa décision dans un délai raisonnable ; il peut faire appel à un autre médecin. La décision est inscrite au dossier et les soins palliatifs sont garantis (Code de la santé publique, L1111-4).",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Le réitérer", "Le faire signer par un proche", "Obtenir l’accord du juge", "Le déposer chez un notaire")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-007-01", "007-01", "sante-publique", "Droits du patient", "unique", 4,
    "Quelle loi fonde les droits des malades en France ?",
    ["Loi Kouchner"],
    ["4 mars 2002", "Qualité du système de santé"],
    "Cadre légal",
    "Loi du 4 mars 2002, dite Kouchner.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Loi Kouchner", "Loi Leonetti", "Loi Evin", "Loi Huriet")))
C(Carte("v70-007-02", "007-04", "sante-publique", "Droits du patient", "unique", 4,
    "En cas de litige, qui prouve que l’information a été donnée ?",
    ["Le médecin"],
    ["Par tout moyen", "Dossier tracé"],
    "Santé publique",
    "La charge de la preuve incombe au professionnel.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Le médecin", "Le patient", "La famille", "L’assureur")))
C(Carte("v70-007-03", "007-04", "sante-publique", "Droits du patient", "unique", 4,
    "Avant un acte, quels risques le médecin doit-il annoncer ?",
    ["Fréquents ou graves prévisibles"],
    ["Rares mais sévères inclus", "Alternatives"],
    "Santé publique",
    "Risques fréquents ou graves normalement prévisibles.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Fréquents ou graves prévisibles", "Seulement ceux déjà rencontrés", "Uniquement les risques mortels", "Tous, même inconnus")))
C(Carte("v70-007-04", "007-05", "sante-publique", "Droits du patient", "unique", 4,
    "Consentement donné la veille : le patient peut-il changer d’avis au bloc ?",
    ["Oui, à tout moment"],
    ["Révocable", "Retrait sans justification"],
    "Principe",
    "Le consentement est révocable à tout moment.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Oui, à tout moment", "Oui, mais par avocat", "Non, signature engageante", "Non, après la prémédication")))
C(Carte("v70-007-05", "007-05", "sante-publique", "Droits du patient", "unique", 4,
    "Urgence vitale, patient inconscient, aucun proche : soigner sans accord ?",
    ["Oui, soins nécessaires"],
    ["Impossibilité de consentir", "Traçabilité"],
    "Principe",
    "L’urgence dispense du recueil du consentement.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Oui, soins nécessaires", "Oui, après avis du maire", "Non, attendre son réveil", "Non, sauf ordre du juge")))
C(Carte("v70-007-06", "007-08", "mecanismes", "Éthique", "unique", 4,
    "Capacité de faire seul ses gestes quotidiens : quelle autonomie ?",
    ["Fonctionnelle"],
    ["Toilette, repas", "Dépendance"],
    "Mécanisme",
    "Fonctionnelle : gestes ; décisionnelle : choix.",
    ("Collège des enseignants de médecine légale et de santé publique · Item 7, droits du patient", "https://www.uness.fr"), saisie=unique("+Fonctionnelle", "Décisionnelle", "Financière", "Morale")))
C(Carte("v70-007-07", "007-08", "mecanismes", "Éthique", "unique", 5,
    "Étymologie d’« autonomie » : que signifie-t-elle ?",
    ["Se donner sa propre loi"],
    ["Autos et nomos", "Kant"],
    "Mécanisme",
    "Autos (soi) et nomos (loi).",
    ("Collège des enseignants de médecine légale et de santé publique · Item 7, droits du patient", "https://www.uness.fr"), saisie=unique("+Se donner sa propre loi", "Vivre sans aide extérieure", "Se soigner soi-même", "Obéir au groupe")))
C(Carte("v70-007-08", "007-09", "prises-en-charge", "Refus de soins", "unique", 4,
    "Refus d’un traitement vital : combien de temps laisser avant la confirmation ?",
    ["Délai raisonnable"],
    ["Réitération", "Second avis possible"],
    "Prise en charge",
    "Le patient réitère sa décision dans un délai raisonnable.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Délai raisonnable", "Délai fixe d’une heure", "Trois mois obligatoires", "Aucun délai")))
C(Carte("v70-007-09", "007-09", "prises-en-charge", "Refus de soins", "unique", 4,
    "Refus de soins : où le tracer ?",
    ["Dossier médical"],
    ["Information donnée", "Date"],
    "Prise en charge",
    "Inscrire l’information délivrée et la décision au dossier.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Dossier médical", "Registre de la mairie", "Casier judiciaire", "Carte Vitale")))
C(Carte("v70-007-10", "007-09", "prises-en-charge", "Refus de soins", "unique", 4,
    "Patient qui refuse la chirurgie : quels soins lui doit-on encore ?",
    ["Soulagement et suivi"],
    ["Non-abandon", "Soins palliatifs"],
    "Prise en charge",
    "Le refus d’un acte n’interrompt pas l’accompagnement.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Soulagement et suivi", "Aucun soin", "Une sortie immédiate", "Un signalement")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-007-11", "007-01", "sante-publique", "Information du patient", "unique", 4,
    "Litige sur l’information donnée : à qui revient la charge de la preuve ?",
    ["Au professionnel de santé"],
    ["Contentieux", "Traçabilité dans le dossier"],
    "Acteur",
    "Le soignant prouve par tout moyen qu’il a informé : d’où l’intérêt de tracer l’entretien.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Au professionnel de santé", "Au patient plaignant", "À la personne de confiance", "À l’assurance maladie")))
C(Carte("v70-007-12", "007-09", "sante-publique", "Refus de soins", "unique", 5,
    "Femme enceinte lucide refusant une césarienne : peut-on la lui imposer ?",
    ["Non, son refus prime"],
    ["Capacité intacte", "Terme avancé"],
    "Principe",
    "La patiente capable garde seule la décision ; le soignant réinforme, réitère et trace.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Non, son refus prime", "Oui, dans l’intérêt du fœtus", "Oui, sur ordre du procureur", "Non, sauf après 37 SA")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-007-13", "007-01", "sante-publique", "Droits du patient", "unique", 7,
    "Commission des usagers : que peut y porter un patient ?",
    ["Une réclamation"],
    ["Établissement de santé", "Représentants des usagers"],
    "Santé publique",
    "La CDU veille au respect des droits et à la qualité de l’accueil.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Une réclamation", "Une demande d’arrêt", "Une ordonnance", "Un devis")))
C(Carte("v70-007-14", "007-04", "sante-publique", "Information du patient", "unique", 6,
    "Patient majeur sous tutelle : que devient son droit à l’information ?",
    ["Il le garde, de façon adaptée"],
    ["Tuteur également prévenu", "Selon la compréhension"],
    "Cadre légal",
    "Son consentement est recherché s’il peut l’exprimer.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Il le garde, de façon adaptée", "Il disparaît avec le jugement", "Il passe à un proche", "Il exige l’accord du juge")))
C(Carte("v70-007-15", "007-05", "sante-publique", "Consentement", "unique", 7,
    "Quels actes de soin exigent un accord écrit du patient ?",
    ["Recherche, don, IVG"],
    ["Exceptions légales", "Formulaire"],
    "Santé publique",
    "Pour le reste, l’accord oral suffit.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Recherche, don, IVG", "Radiographie, vaccin, pansement", "Prise de sang, ECG, plâtre", "Auscultation, conseil, ordonnance")))
C(Carte("v70-007-16", "007-06", "sante-publique", "Partage des données", "unique", 7,
    "Dossier médical partagé : qui l’ouvre depuis 2022 ?",
    ["L’Assurance maladie automatiquement"],
    ["Mon espace santé", "Opposition possible"],
    "Acteur",
    "Le patient masque un document s’il le souhaite.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+L’Assurance maladie automatiquement", "Le pharmacien", "Le maire", "L’employeur")))
C(Carte("v70-007-17", "007-08", "mecanismes", "Autonomie", "unique", 6,
    "Dépendance physique, choix intact : quelle autonomie est atteinte ?",
    ["Fonctionnelle"],
    ["Aide aux gestes", "Jugement conservé"],
    "Mécanisme",
    "Les deux dimensions ne vont pas de pair.",
    ("Collège des enseignants de médecine légale et de santé publique · Item 7, droits du patient", "https://www.uness.fr"), saisie=unique("+Fonctionnelle", "Décisionnelle", "Morale", "Juridique")))
C(Carte("v70-007-18", "007-09", "sante-publique", "Refus de soins", "unique", 7,
    "Refus de soins : quel médecin peut être appelé en renfort ?",
    ["Un confrère au choix du patient"],
    ["Deuxième avis", "Réunion possible"],
    "Acteur",
    "Le patient réitère sa décision après un délai raisonnable.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Un confrère au choix du patient", "Un expert judiciaire", "Un médecin-conseil", "Le directeur médical imposé")))
C(Carte("v71-007-01", "007-01", "seuils", "Dossier ancien", "unique", 7,
    "Dossier médical de plus de 5 ans : quel délai maximal pour le communiquer ?",
    ["2 mois"],
    ["Réflexion de 48 heures", "Demande écrite"],
    "Délai",
    "Le délai est de 8 jours pour un dossier récent et de 2 mois quand les informations datent de plus de cinq ans.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+2 mois", "8 jours", "6 mois", "1 an")))
C(Carte("v71-007-02", "007-04", "sante-publique", "Preuve de l’information", "unique", 4,
    "Devant le juge, qui doit prouver que le patient a été informé ?",
    ["Médecin"],
    ["Par tout moyen", "Dossier, courrier"],
    "Personne",
    "Un formulaire signé aide mais ne suffit pas à lui seul.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Médecin", "Patient", "Avocat", "Infirmière")))
C(Carte("v71-007-03", "007-09", "sante-publique", "Refus répété", "unique", 4,
    "Quelle étape exige la loi quand la vie est en jeu et le soin refusé ?",
    ["Réitérer son refus"],
    ["Délai raisonnable", "Tracé au dossier"],
    "Demande",
    "Il peut faire appel à un autre médecin de son choix.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Réitérer son refus", "Signer une décharge seulement", "Quitter l’hôpital", "Payer les soins")))
C(Carte("v71-007-04", "007-09", "prises-en-charge", "Soulager quand même", "unique", 3,
    "Quels soins continue-t-on malgré un refus de traitement ?",
    ["Soulagement et suivi"],
    ["Non-abandon", "Soins palliatifs"],
    "Devoir",
    "Il peut changer d’avis à tout moment.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Soulagement et suivi", "Rien de plus", "Un transfert obligatoire", "Une expertise")))
C(Carte("v71-007-05", "007-09", "prises-en-charge", "Écrire le refus", "unique", 2,
    "Où noter l’information donnée à un patient qui refuse ses soins ?",
    ["Dossier médical"],
    ["Date, contenu, témoins", "Preuve de l’information"],
    "Support",
    "C’est au médecin de prouver qu’il a informé.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Dossier médical", "Registre de police", "Carte Vitale", "Journal personnel")))
C(Carte("v71-007-06", "007-08", "sante-publique", "Le sens des mots", "unique", 3,
    "Éthique : que veulent dire « autos » et « nomos » réunis ?",
    ["Se donner sa propre loi"],
    ["Racines grecques", "Principe de Beauchamp"],
    "Sens",
    "Elle fonde l’exigence du consentement.",
    ("Collège des enseignants de médecine légale et de santé publique · Item 7, droits du patient", "https://www.uness.fr"), saisie=unique("+Se donner sa propre loi", "Vivre sans aucune règle", "Obéir à la loi commune", "Penser comme son groupe")))
C(Carte("v71-007-07", "007-10", "sante-publique", "Un écrit sans date limite", "unique", 1,
    "Quelle durée de validité la loi de 2016 a-t-elle fixée pour les directives ?",
    ["Illimitée"],
    ["Révocables à tout moment", "Loi de 2016"],
    "Durée",
    "La loi de 2016 a supprimé l’ancienne limite de trois ans.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Illimitée", "3 ans", "5 ans, renouvelable une fois", "Un an après une hospitalisation")))
C(Carte("v71-007-08", "007-10", "sante-publique", "Quand l’écrit prend la parole", "unique", 2,
    "Dans quelle situation le médecin suit-il les directives anticipées ?",
    ["Patient hors d’état d’exprimer sa volonté"],
    ["Coma, démence avancée", "Avant la personne de confiance"],
    "Situation",
    "Tant que le malade parle, sa parole prime.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Patient hors d’état d’exprimer sa volonté", "Patient en désaccord avec ses enfants", "Patient âgé de plus de 80 ans", "Patient admis aux urgences")))
C(Carte("v71-007-09", "007-09", "prises-en-charge", "La volonté du malade", "unique", 1,
    "Loi de 2002 : que doit faire le médecin si un malade décline un soin vital ?",
    ["Respecter le refus, réinformer"],
    ["Capacité de décision", "Conséquences expliquées"],
    "Conduite",
    "Il explique les conséquences, laisse du temps et trace tout au dossier.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Respecter le refus, réinformer", "Traiter sous contrainte légale", "Saisir le juge des tutelles", "Mettre fin au suivi")))
C(Carte("v71-007-10", "007-09", "seuils", "Un temps sans chiffre", "unique", 3,
    "Que prévoit la loi avant qu’un malade confirme une décision qui menace sa vie ?",
    ["Délai raisonnable"],
    ["Demande réitérée", "Dossier renseigné"],
    "Réponse",
    "Aucun nombre de jours n’est fixé par le code de la santé publique.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Délai raisonnable", "Délai de 24 heures", "Délai de sept jours", "Délai d’un mois")))
C(Carte("v71-007-11", "007-09", "prises-en-charge", "La mère avant tout", "unique", 2,
    "Un fœtus en danger autorise-t-il à opérer une femme contre sa volonté ?",
    ["Non, son refus prime"],
    ["Femme capable", "Autonomie"],
    "Réponse",
    "Le fœtus n’a pas de personnalité juridique avant la naissance.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Non, son refus prime", "Oui, sur décision du chef", "Oui, si le père accepte", "Oui, après accord du parquet")))
C(Carte("v71-007-12", "007-09", "prises-en-charge", "Un second avis", "unique", 2,
    "Décliner un traitement vital : quel avis supplémentaire le malade peut-il demander ?",
    ["Un confrère au choix du patient"],
    ["Loi Claeys-Leonetti", "Avis non contraignant"],
    "Personne",
    "Il peut faire appel à un autre membre du corps médical.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Un confrère au choix du patient", "Un expert nommé par l’hôpital", "Un médecin de l’assurance maladie", "Un magistrat du parquet")))
C(Carte("v71-007-13", "007-05", "sante-publique", "Deux adjectifs pour une signature", "unique", 1,
    "Loi Kouchner : quels deux adjectifs qualifient l’accord du malade ?",
    ["Libre et éclairé"],
    ["Aucune contrainte", "Information compréhensible"],
    "Caractéristique",
    "Il suppose l’absence de contrainte et une information claire.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Libre et éclairé", "Écrit et définitif", "Tacite et irrévocable", "Rapide et familial")))
C(Carte("v71-007-14", "007-05", "sante-publique", "Quand des parents disent non", "unique", 2,
    "Témoins de Jéhovah refusant une transfusion vitale pour leur fille : que fait le médecin ?",
    ["Délivre les soins indispensables"],
    ["Tentative de convaincre d’abord", "Procureur informé"],
    "Conduite",
    "Il cherche d’abord à convaincre et avertit le procureur.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Délivre les soins indispensables", "Respecte leur refus", "Attend sa majorité", "Transfère la décision au maire")))
C(Carte("v71-007-15", "007-05", "sante-publique", "Le droit de changer d’avis", "unique", 1,
    "Papier signé, brancard prêt : l’accord peut-il encore être retiré ?",
    ["Oui, à tout moment"],
    ["Révocabilité", "Sans justification"],
    "Réponse",
    "Aucune justification n’est exigée.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Oui, à tout moment", "Non, la signature engage", "Non, passé 24 heures", "Non, sauf urgence")))
C(Carte("v71-007-16", "007-05", "sante-publique", "Agir sans signature", "unique", 1,
    "Polytraumatisé inconscient, identité inconnue : peut-on opérer d’emblée ?",
    ["Oui, soins nécessaires"],
    ["Impossibilité de recueillir la volonté", "Proches recherchés en parallèle"],
    "Réponse",
    "On cherche ses proches en parallèle.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Oui, soins nécessaires", "Non, il faut un tuteur", "Non, il faut un juge", "Non, avant 24 heures")))
C(Carte("v71-007-17", "007-05", "sante-publique", "Là où l’oral ne suffit pas", "unique", 2,
    "Signature légalement obligatoire : pour quels gestes médicaux ?",
    ["Recherche, don, IVG"],
    ["Stérilisation, AMP aussi", "Oral dans les autres cas"],
    "Actes",
    "La stérilisation et l’AMP en font aussi partie.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Recherche, don, IVG", "Prise de sang, ECG, vaccin", "Suture, plâtre, pansement", "Auscultation, échographie, frottis")))
C(Carte("v71-007-18", "007-07", "seuils", "Avant cinq ans, on va vite", "unique", 1,
    "Patient qui réclame ses comptes rendus de l’an dernier : quel délai maximal pour l’hôpital ?",
    ["8 jours"],
    ["Informations de moins de cinq ans", "Après 48 heures de réflexion"],
    "Délai",
    "Au-delà de cinq ans, le délai passe à deux mois.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+8 jours", "24 heures", "2 mois", "1 an")))
C(Carte("v71-007-19", "007-07", "seuils", "Après la mort aussi", "unique", 2,
    "Patient mort pendant son séjour : combien de temps garder les documents médicaux ?",
    ["10 ans après le décès"],
    ["Exception aux vingt ans", "Recours de la famille possible"],
    "Durée",
    "C’est une exception à la règle des vingt ans.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+10 ans après le décès", "1 an après le décès", "5 ans après le décès", "50 ans après le décès")))
C(Carte("v71-007-20", "007-07", "seuils", "Un temps pour réfléchir", "unique", 2,
    "Accès au dossier demandé ce matin : quel délai incompressible avant l’envoi ?",
    ["48 heures"],
    ["Temps de réflexion légal", "Accompagnement possible"],
    "Délai",
    "La loi impose un temps de réflexion.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+48 heures", "2 heures", "8 jours", "1 mois")))
C(Carte("v71-007-21", "007-07", "seuils", "Majorité plus dix ans", "unique", 3,
    "Séjour à l’âge de 5 ans : jusqu’à quel anniversaire garder les documents ?",
    ["Ses 28 ans"],
    ["Vingt ans après le séjour, sinon", "Règle propre aux mineurs"],
    "Échéance",
    "La règle prolonge la durée pour les mineurs.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Ses 28 ans", "Ses 10 ans", "Ses 18 ans", "Ses 40 ans")))
C(Carte("v71-007-22", "007-01", "sante-publique", "Une ministre, une loi", "unique", 1,
    "4 mars 2002 : quel nom de ministre porte la loi sur les droits des malades ?",
    ["Kouchner"],
    ["Information, dossier, consentement", "Indemnisation des accidents médicaux"],
    "Nom",
    "Elle crée aussi l’indemnisation des accidents médicaux.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Kouchner", "Veil", "Leonetti", "Bachelot")))
C(Carte("v71-007-23", "007-01", "sante-publique", "Qui doit prouver ?", "unique", 1,
    "« On ne m’avait rien dit des risques » : devant le juge, qui doit prouver l’information ?",
    ["Professionnel de santé"],
    ["Par tout moyen", "Entretien tracé dans le dossier"],
    "Personne",
    "La preuve se fait par tout moyen.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Professionnel de santé", "Patient", "Assurance maladie", "Agence régionale de santé")))
C(Carte("v71-007-24", "007-01", "sante-publique", "Se plaindre utilement", "unique", 1,
    "Médiateur proposé, réponse écrite : quelle démarche du patient ?",
    ["Une réclamation"],
    ["Médiateur proposé", "Réponse écrite"],
    "Démarche",
    "Un médiateur peut être proposé.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Une réclamation", "Une demande de grâce", "Un permis de construire", "Un arrêt de travail")))
C(Carte("v71-007-25", "007-01", "seuils", "Un dossier des archives", "unique", 1,
    "Compte rendu de 2009 demandé par la patiente : quel délai l’hôpital a-t-il ?",
    ["2 mois"],
    ["Plus de cinq ans", "Huit jours si récent"],
    "Délai",
    "Pour un dossier récent, c’est huit jours.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+2 mois", "8 jours", "6 mois", "1 an")))
C(Carte("v71-007-26", "007-04", "sante-publique", "Il préfère ne pas savoir", "unique", 2,
    "Information du patient : quelle limite au refus de savoir ?",
    ["Un risque pour les tiers"],
    ["Infection transmissible", "Volonté respectée sinon"],
    "Exception",
    "Ce refus est noté dans le dossier.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Un risque pour les tiers", "Un accord de la famille", "Une demande de l’employeur", "Un âge avancé")))
C(Carte("v71-007-27", "007-06", "sante-publique", "Sans rien demander", "unique", 6,
    "Mon espace santé : comment se crée-t-il pour un assuré ?",
    ["Automatiquement, par l’Assurance maladie"],
    ["Opposition possible", "2022"],
    "Création",
    "L’usager peut s’y opposer ou le fermer à tout moment.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Automatiquement, par l’Assurance maladie", "À l’initiative du médecin traitant", "Sur dossier déposé en mairie", "Lors d’une hospitalisation")))
C(Carte("v71-007-28", "007-06", "sante-publique", "Le dossier circule", "unique", 6,
    "Kinésithérapeute et médecin d’un même service : à quoi tient le secret partagé ?",
    ["Patient informé, sans opposition"],
    ["Loi de 2016", "Même équipe"],
    "Condition",
    "Hors de l’équipe, il faut recueillir son consentement.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Patient informé, sans opposition", "Accord écrit du directeur", "Autorisation du juge", "Avis de l’assurance")))
C(Carte("v71-007-29", "007-04", "sante-publique", "Protégé mais pas muet", "unique", 6,
    "Déficience intellectuelle : que devient le droit d’être informé avant un soin ?",
    ["Il le garde, de façon adaptée"],
    ["Mots simples", "Avis recherché"],
    "Devenir",
    "Le protecteur est informé lui aussi, sans remplacer le patient.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Il le garde, de façon adaptée", "Il passe à la famille", "Il revient au seul tuteur", "Il s’éteint, sauf urgence")))
C(Carte("v71-007-30", "007-08", "sante-publique", "Décider n’est pas marcher", "unique", 4,
    "Autonomie d’une personne dépendante : quel droit fonde-t-elle ?",
    ["Le consentement aux soins"],
    ["Information adaptée", "Capacité de choisir"],
    "Droit",
    "Être aidé pour s’habiller n’empêche pas de choisir.",
    ("Collège des enseignants de médecine légale et de santé publique · Item 7, droits du patient", "https://www.uness.fr"), saisie=unique("+Le consentement aux soins", "L’allocation logement", "La mise sous tutelle", "Le placement d’office")))
C(Carte("v71-007-31", "007-10", "sante-publique", "Un papier en règle", "unique", 5,
    "Directives anticipées : quelles conditions de forme les rendent valables ?",
    ["Datées et signées"],
    ["Papier libre accepté", "Sans limite de durée"],
    "Forme",
    "Nom, prénom, date et lieu de naissance y figurent.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Datées et signées", "Tapées et tamponnées", "Lues et enregistrées", "Validées et facturées")))
C(Carte("v71-007-32", "007-02", "sante-publique", "Unis devant le juge", "unique", 4,
    "Implants PIP, valproate : que vise l’action collective des usagers ?",
    ["Dommages sériels d’un produit"],
    ["Association agréée", "Réparation"],
    "Objet",
    "Elle existe en santé depuis la loi de 2016.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Dommages sériels d’un produit", "Conflits d’horaires de service", "Erreurs isolées d’un soignant", "Impayés d’honoraires")))
C(Carte("v71-007-33", "007-03", "sante-publique", "Au bureau des admissions", "unique", 4,
    "Emprunter la carte Vitale d’un cousin à l’hôpital : quel devoir du patient bafoue-t-on ?",
    ["Donner son identité exacte"],
    ["Sécurité des soins", "Admission"],
    "Devoir",
    "Une identité fausse expose à une erreur de transfusion.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Donner son identité exacte", "Choisir une personne de confiance", "Rédiger des directives anticipées", "Accepter les étudiants")))
C(Carte("v71-007-34", "007-06", "sante-publique", "Une curiosité déplacée", "unique", 4,
    "Partage d’informations entre soignants d’une équipe : quelle limite fixe la loi ?",
    ["Le strictement nécessaire"],
    ["Utile à la prise en charge", "Opposition possible"],
    "Limite",
    "Hors de l’équipe, le consentement du patient est requis.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Le strictement nécessaire", "Tout le dossier", "Rien du tout", "Les seuls antécédents")))
C(Carte("v71-007-35", "007-06", "sante-publique", "Une fille inquiète", "unique", 5,
    "Proches d’un malade au diagnostic grave, sans opposition de sa part : quelle information ?",
    ["Ce qui aide au soutien"],
    ["Famille ou personne de confiance", "Oral"],
    "Contenu",
    "Son opposition, elle, s’impose au médecin.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+Ce qui aide au soutien", "Tout le dossier", "Ses antécédents intimes", "Rien, en aucun cas")))
C(Carte("v71-007-36", "007-09", "sante-publique", "« Je sors contre avis »", "unique", 6,
    "Patient majeur capable qui refuse un traitement : que doit d’abord faire le médecin ?",
    ["L’informer des conséquences"],
    ["Refus réitéré", "Trace dans le dossier"],
    "Devoir",
    "Un second avis peut lui être proposé.",
    ("Code de la santé publique · Loi du 4 mars 2002 relative aux droits des malades ; articles L.1110-1 à L.1111-11", "https://www.legifrance.gouv.fr"), saisie=unique("+L’informer des conséquences", "Appeler la police", "Saisir le procureur", "Imposer un délai d’un mois")))
