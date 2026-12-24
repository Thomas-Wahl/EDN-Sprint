"""Item 2 · Les valeurs professionnelles du médecin et des autres professions de santé."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SHS = ("Collège des enseignants de sciences humaines et sociales en médecine · Référentiel, item 2 Valeurs professionnelles", "https://www.cnfu-shs.fr")
CNOM = ("Conseil national de l’Ordre des médecins · Code de déontologie médicale (articles R4127-1 et suivants du CSP)", "https://www.conseil-national.medecin.fr")

LOT = Lot(items=[2], theme={2: "prevention"}, icone={2: "ethics"}, etiquette={2: "Valeurs professionnelles"})
C = LOT.cartes.append

C(Carte("valp-roles", "2-01", "sante-publique", "Professionnels et rôles dans une organisation de santé", "match", 2,
    "Associez chaque professionnel à son rôle dans un établissement de santé.",
    ["Cadre de santé → organisation de l’unité de soins"],
    ["Pharmacien", "Assistant social"],
    "Rôles",
    "Dans une organisation de santé, chaque professionnel a des compétences et un rôle : médecin (diagnostic, prescription, coordination médicale), infirmier (soins, rôle propre et prescrit, surveillance, éducation), aide-soignant (soins d’hygiène et de confort), cadre de santé (organisation de l’unité, gestion de l’équipe), pharmacien (analyse et dispensation), assistant de service social (accès aux droits, retour à domicile), secrétaire médicale, psychologue, rééducateurs. Les ressources incluent les instances (commission médicale d’établissement, comité d’éthique).",
    SHS, saisie=appariement(("Cadre de santé", "Organisation de l’unité de soins"), ("Pharmacien", "Analyse des prescriptions"), ("Assistant de service social", "Accès aux droits et retour à domicile"), ("Aide-soignant", "Soins d’hygiène et de confort"))))
C(Carte("valp-ethique", "2-02", "methodologie", "Pratique médicale et éthique", "single", 2,
    "Définition de l’éthique en médecine ?",
    ["Réflexion sur les valeurs guidant l’action"],
    ["Morale", "Déontologie"],
    "Questionnement",
    "La pratique médicale associe savoirs scientifiques, savoir-faire et savoir-être, au service de la personne malade. L’éthique est une réflexion critique sur les valeurs et les finalités qui guident l’action, en particulier dans les situations de conflit de valeurs ; elle se distingue de la morale (ensemble de normes du bien et du mal d’une société) et de la déontologie (règles professionnelles codifiées). Principes de l’éthique biomédicale (Beauchamp et Childress) : autonomie, bienfaisance, non-malfaisance, justice.",
    SHS, saisie=unique("+Réflexion sur les valeurs guidant l’action", "Ensemble des règles du Code de déontologie", "Ensemble des lois sur la santé", "Jugement moral du médecin sur le patient")))
C(Carte("valp-normes", "2-03", "methodologie", "Normes et valeurs professionnelles", "sort", 3,
    "Norme ou valeur professionnelle ?",
    ["Secret médical codifié : norme"],
    ["Règle", "Idéal"],
    "Règle ou idéal",
    "Les valeurs professionnelles sont des idéaux partagés qui orientent la conduite (altruisme, intégrité, respect, compétence, honnêteté, compassion, responsabilité). Les normes sont des règles explicites, souvent écrites et sanctionnées, qui traduisent ces valeurs en obligations (Code de déontologie, lois, recommandations de bonne pratique). Le professionnalisme désigne l’engagement à incarner ces valeurs et normes.",
    SHS, saisie=tri("Norme", "Valeur", a=["Secret médical codifié", "Obligation d’information", "Recommandation de bonne pratique"], b=["Altruisme", "Intégrité", "Compassion"])))
C(Carte("valp-organisation", "2-04", "sante-publique", "Organisation de la profession médicale", "truefalse", 3,
    "Vrai ou faux sur l’organisation de la profession médicale ?",
    ["Inscription à l’Ordre obligatoire pour exercer"],
    ["Ordre", "Syndicats"],
    "Régulation",
    "La profession médicale est une profession réglementée : exercice conditionné par le diplôme et l’inscription au tableau de l’Ordre des médecins, régulée par l’État (numerus apertus, autorisations, conventionnement avec l’assurance maladie négocié par les syndicats représentatifs), encadrée par le Code de la santé publique et le Code de déontologie. Elle s’organise en représentations distinctes : Ordre (déontologie), syndicats (défense des intérêts, négociation conventionnelle), sociétés savantes (scientifique), unions régionales des professionnels de santé.",
    CNOM, saisie=vrai_faux("V L’inscription à l’Ordre est obligatoire | L’inscription à l’Ordre est facultative", "V Les syndicats négocient la convention médicale", "F L’Ordre négocie les tarifs avec l’assurance maladie", "F La profession n’est pas réglementée par l’État | La profession est réglementée par l’État")))
C(Carte("valp-ebm", "2-05", "methodologie", "Médecine fondée sur les preuves", "multi", 1,
    "Composantes de la médecine fondée sur les preuves ?",
    ["Meilleures données de la recherche"],
    ["Clinicien", "Patient"],
    "Trois piliers",
    "La médecine fondée sur les preuves (Sackett) intègre trois piliers : les meilleures données scientifiques disponibles (niveaux de preuve, recommandations), l’expertise clinique du médecin (expérience, jugement) et les valeurs et préférences du patient, dans un contexte donné. La responsabilité et l’expérience du praticien restent indispensables pour adapter les preuves à chaque situation singulière.",
    SHS, saisie=multiple("+Données de la recherche", "+Expertise clinique", "+Préférences du patient", "Avis du laboratoire pharmaceutique", "Habitudes du service sans évaluation")))
C(Carte("valp-deontologie", "2-06", "methodologie", "Déontologie et conflits", "match", 2,
    "Conflits en éthique médicale : associez chaque notion à sa définition.",
    ["Conflit d’intérêts → intérêt secondaire influençant le jugement"],
    ["Conflit de valeurs", "Déontologie"],
    "Conflits",
    "Déontologie médicale : ensemble des devoirs du médecin (Code de déontologie, intégré au Code de la santé publique) : respect de la vie et de la dignité, secret professionnel, indépendance, information et consentement, non-discrimination, continuité des soins, confraternité. Conflit de valeurs : situation où deux valeurs légitimes s’opposent (autonomie du patient et bienfaisance). Conflit d’intérêts : situation où un intérêt secondaire (financier, personnel) peut influencer le jugement professionnel ; prévention par la déclaration publique des liens d’intérêts et la base Transparence-Santé.",
    CNOM, saisie=appariement(("Conflit d’intérêts", "Intérêt secondaire influençant le jugement"), ("Conflit de valeurs", "Deux valeurs légitimes s’opposent"), ("Déontologie", "Devoirs professionnels codifiés"))))
C(Carte("valp-statuts", "2-07", "sante-publique", "Statuts d’exercice", "sort", 3,
    "Exercice libéral ou salarié ?",
    ["Praticien hospitalier : salarié"],
    ["Honoraires", "Statut"],
    "Statuts",
    "Modes d’exercice des professionnels de santé : libéral (rémunération à l’acte ou forfaitaire par l’assurance maladie, secteur 1 aux tarifs conventionnels ou secteur 2 avec dépassements maîtrisés, exercice seul, en groupe ou en maison de santé pluriprofessionnelle), salarié (praticien hospitalier, centre de santé, médecine du travail, PMI, industrie) ou mixte. Le statut ne modifie pas les obligations déontologiques.",
    SHS, saisie=tri("Libéral", "Salarié", a=["Médecin généraliste en secteur 1", "Spécialiste en secteur 2"], b=["Praticien hospitalier", "Médecin de centre de santé", "Médecin du travail"])))
C(Carte("valp-ordres", "2-08", "sante-publique", "Rôle des ordres professionnels", "multi", 2,
    "Missions de l’Ordre des médecins ?",
    ["Tenue du tableau"],
    ["Sanctions", "Code"],
    "Missions",
    "Missions de l’Ordre des médecins (et des autres ordres : pharmaciens, infirmiers, sages-femmes, kinésithérapeutes, chirurgiens-dentistes, pédicures-podologues) : tenue du tableau (inscription, qualification), élaboration et respect du Code de déontologie, défense de l’honneur et de l’indépendance de la profession, juridiction disciplinaire (chambres disciplinaires de première instance et nationale), conciliation entre patients et médecins, contrôle des contrats, avis aux pouvoirs publics, entraide. L’Ordre ne négocie pas les tarifs.",
    CNOM, saisie=multiple("+Tenue du tableau", "+Juridiction disciplinaire", "+Respect du Code de déontologie", "+Conciliation", "Négociation des tarifs conventionnels", "Remboursement des soins")))
C(Carte("valp-acteurs", "2-09", "sante-publique", "Acteurs de santé et interactions", "truefalse", 2,
    "Vrai ou faux sur les acteurs de santé et leurs interactions ?",
    ["Le patient est un acteur de sa santé"],
    ["Usagers", "Coordination"],
    "Interactions",
    "Les acteurs de santé comprennent les professionnels de santé (médicaux, pharmaceutiques, paramédicaux), les établissements et structures (hôpitaux, maisons de santé, CPTS, médico-social), les financeurs (assurance maladie obligatoire et complémentaire), les autorités (ministère, ARS, agences), les usagers et leurs représentants (associations agréées, représentants des usagers dans les établissements, démocratie sanitaire depuis la loi de 2002), les aidants. La coordination pluriprofessionnelle et le partenariat avec le patient sont au cœur des parcours de soins.",
    SHS, saisie=vrai_faux("V Les usagers sont représentés dans les établissements | Les usagers ne sont pas représentés dans les établissements", "V La coordination pluriprofessionnelle structure les parcours | La coordination pluriprofessionnelle est inutile aux parcours", "F Le patient n’est qu’un bénéficiaire passif | Le patient est acteur de sa santé", "F L’assurance maladie n’est pas un acteur de santé | L’assurance maladie est un acteur de santé")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "valp-ethique": "edn-002-02-v58",
    "valp-ordres": "edn-002-08-v58",
    "valp-roles": "lot-002-01",
    "valp-organisation": "lot-002-04",
    "valp-ebm": "lot-002-05",
    "valp-deontologie": "lot-002-06",
    "valp-statuts": "lot-002-07",
    "valp-acteurs": "lot-002-09"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 19) ---
C(Carte("valp-i-ebm1", "002-05", "methodologie", "Piliers de la médecine fondée sur les preuves", "multiple", 3,
    "Médecine fondée sur les preuves : piliers ?",
    ["Données de la recherche", "Expérience du praticien", "Préférences du patient"],
    ["EBM", "Décision"],
    "Piliers",
    "La médecine fondée sur les preuves intègre trois piliers : les meilleures données de la recherche (niveaux de preuve, recommandations), l’expérience du praticien et les préférences du patient, dans un contexte donné. L’expérience du malade et celle du praticien restent indispensables pour adapter les preuves à chaque situation singulière.",
    SHS, saisie=multiple("+Données de la recherche", "+Expérience du praticien", "+Préférences du patient", "Avis du laboratoire", "Coût pour l’hôpital")))
C(Carte("valp-i-ebm2", "002-05", "methodologie", "EBM et situation singulière", "truefalse", 3,
    "Médecine fondée sur les preuves : vrai ou faux ?",
    ["Évaluer"],
    ["Singulier", "Contexte"],
    "Limites",
    "Les recommandations s’appliquent dans un contexte donné ; l’expérience du praticien et celle du malade restent indispensables pour adapter les preuves à chaque situation singulière.",
    CNOM, saisie=vrai_faux("V Adaptation à la situation singulière | Application identique à chaque patient", "V Préférences du patient intégrées | Préférences du patient ignorées", "V Recommandations datées dans un contexte | Recommandations valables hors contexte")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("valp-l-eth1", "002-02", "sante-publique", "Éthique : définition", "unique", 3,
    "Éthique médicale : définition ?",
    ["Réflexion sur les finalités de l’action"],
    ["Valeurs", "Conflit"],
    "Définition",
    "La pratique médicale associe savoirs scientifiques, compétences techniques et relationnelles au service de la personne malade. L’éthique est la réflexion sur les finalités qui guident l’action, en particulier dans les situations de conflit de valeurs ; la morale est un ensemble de normes du bien ; la déontologie des règles professionnelles codifiées.",
    SHS, saisie=unique("+Réflexion sur les finalités de l’action", "Ensemble de règles professionnelles codifiées", "Recueil de sanctions disciplinaires", "Liste des droits du patient")))
C(Carte("valp-l-eth2", "002-02", "sante-publique", "Morale, éthique, déontologie", "match", 3,
    "Valeurs du médecin, notion et définition : appariez.",
    ["Appariement"],
    ["Valeurs", "Philosophie"],
    "Distinctions",
    "Morale : ensemble de normes du bien et du mal. Éthique : réflexion sur les finalités de l’action en situation de conflit de valeurs. Déontologie : règles professionnelles codifiées (Code de déontologie, intégré au Code de la santé publique). Droit : règles imposées par l’État et sanctionnées.",
    SHS, saisie=appariement(("Morale", "Normes du bien"), ("Éthique", "Réflexion sur les finalités"), ("Déontologie", "Règles professionnelles codifiées"), ("Droit", "Règles sanctionnées par l’État"))))
C(Carte("valp-l-nor1", "002-03", "sante-publique", "Normes et valeurs professionnelles", "truefalse", 3,
    "Normes et valeurs professionnelles : vrai ou faux ?",
    ["Évaluer"],
    ["Conduite", "Médecin"],
    "Définitions",
    "Les valeurs professionnelles sont des idéaux partagés qui orientent la conduite (compétence, honnêteté, respect, altruisme). Les normes sont des règles explicites (Code de déontologie). Le professionnalisme désigne l’engagement à incarner ces valeurs.",
    CNOM, saisie=vrai_faux("V Les normes sont des règles explicites | Les normes sont des idéaux implicites", "V L’honnêteté est une valeur professionnelle | L’honnêteté relève du droit pénal plutôt que de l’éthique", "V Professionnalisme = engagement à incarner les valeurs | Professionnalisme = ancienneté dans le métier")))
C(Carte("valp-l-org1", "002-01", "sante-publique", "Instances d’un établissement", "match", 3,
    "Instance hospitalière et rôle : appariez.",
    ["Appariement"],
    ["Hôpital", "Gouvernance"],
    "Instances",
    "Commission médicale d’établissement (CME) : représente les médecins, élabore la politique qualité. Directoire : appuie le directeur dans la gestion. Conseil de surveillance : stratégie et contrôle. Rôle propre infirmier : soins relevant de l’initiative de l’infirmier.",
    SHS, saisie=appariement(("Commission médicale d’établissement", "Représente les médecins"), ("Conseil de surveillance", "Contrôle et stratégie"), ("Directoire", "Appuie le directeur"))))
C(Carte("valp-l-org2", "002-01", "sante-publique", "Rôle propre infirmier", "unique", 3,
    "Rôle propre infirmier : définition ?",
    ["Soins accomplis de sa seule initiative"],
    ["Paramédical", "Compétences"],
    "Définition",
    "Le rôle propre de l’infirmier recouvre les soins qu’il peut réaliser de sa propre initiative (hygiène, confort, surveillance) ; le rôle prescrit nécessite une prescription médicale. Chaque professionnel a des compétences définies réglementairement ; le cadre de santé assure la gestion de l’équipe soignante.",
    CNOM, saisie=unique("+Soins accomplis de sa seule initiative", "Soins sur prescription médicale", "Actes délégués par protocole de coopération", "Gestion administrative du service")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("valp-a-deo1", "002-06", "sante-publique", "Déontologie et liens d’intérêts", "unique", 2,
    "Liens d’intérêts des médecins : base publique de déclaration ?",
    ["Transparence-Santé"],
    ["Industrie", "Conflit"],
    "Prévention",
    "La déontologie est l’ensemble des devoirs du médecin (code intégré au Code de la santé publique) : indépendance, continuité des soins. Les conflits d’intérêts sont prévenus par la déclaration publique des liens d’intérêts, consultable sur la base Transparence-Santé.",
    SHS, saisie=unique("+Transparence-Santé", "Base Ameli Pro", "Répertoire RPPS", "Base de données publique des médicaments")))
C(Carte("valp-a-deo2", "002-06", "sante-publique", "Déontologie : principes", "truefalse", 2,
    "Code de déontologie médicale : vrai ou faux ?",
    ["Évaluer"],
    ["Devoirs", "Ordre"],
    "Code",
    "Le code de déontologie médicale rassemble les devoirs du médecin ; il est intégré au Code de la santé publique (partie réglementaire) et impose notamment l’indépendance professionnelle et la continuité des soins.",
    SHS, saisie=vrai_faux("V Intégré au Code de la santé publique | Indépendant du Code de la santé publique", "V Impose la continuité des soins | Autorise l’abandon d’un patient en cours de soins", "V Exige l’indépendance professionnelle | Autorise la subordination aux intérêts d’un laboratoire")))
C(Carte("valp-a-ord1", "002-08", "sante-publique", "Missions de l’Ordre", "multiple", 2,
    "Conseil de l’Ordre : rôles disciplinaire et consultatif ?",
    ["Discipline", "Avis aux pouvoirs publics", "Tenue du tableau"],
    ["Chambres", "Profession"],
    "Missions",
    "L’Ordre veille à la déontologie, tient le tableau, exerce la discipline (chambres disciplinaires de première instance puis nationale) et donne des avis aux pouvoirs publics. Il ne négocie pas les tarifs (rôle des syndicats avec l’Assurance maladie).",
    CNOM, saisie=multiple("+Discipline", "+Avis aux pouvoirs publics", "+Tenue du tableau", "Négociation des tarifs", "Gestion des hôpitaux")))
C(Carte("valp-a-ord2", "002-08", "sante-publique", "Professions à ordre", "multiple", 3,
    "Professions de santé dotées d’un ordre ?",
    ["Sages-femmes", "Chirurgiens-dentistes", "Pharmaciens"],
    ["Profession", "Inscription"],
    "Ordres",
    "Disposent d’un ordre : médecins, chirurgiens-dentistes, sages-femmes, pharmaciens, infirmiers, masseurs-kinésithérapeutes et pédicures-podologues. Les aides-soignants et les ambulanciers n’en ont pas.",
    CNOM, saisie=multiple("+Sages-femmes", "+Chirurgiens-dentistes", "+Pharmaciens", "Aides-soignants", "Ambulanciers")))
C(Carte("valp-a-ord3", "002-08", "sante-publique", "Discipline ordinale", "unique", 3,
    "Plainte contre un médecin : quelle juridiction ordinale est saisie d’abord ?",
    ["Chambre disciplinaire de première instance"],
    ["Région", "Sanction"],
    "Discipline",
    "La plainte est d’abord examinée en conciliation par le conseil départemental, puis jugée par la chambre disciplinaire de première instance (régionale), avec appel devant la chambre disciplinaire nationale et cassation devant le Conseil d’État.",
    CNOM, saisie=unique("+Chambre disciplinaire de première instance", "Tribunal correctionnel", "Conseil d’État", "Chambre disciplinaire nationale d’appel")))
C(Carte("valp-a-org1", "002-04", "sante-publique", "Régulation de la profession", "multiple", 3,
    "Régulation étatique de la profession médicale : éléments ?",
    ["Exercice conditionné par le diplôme", "Numerus apertus", "Code de la santé publique"],
    ["Encadrement", "État"],
    "Régulation",
    "La profession est encadrée par le Code de la santé publique : exercice conditionné par le diplôme et l’inscription à l’Ordre, nombre d’étudiants fixé (numerus apertus), code de déontologie. Elle s’organise en représentations distinctes (Ordre, syndicats, unions régionales des professionnels de santé).",
    SHS, saisie=multiple("+Exercice conditionné par le diplôme", "+Numerus apertus", "+Code de la santé publique", "Élection des médecins par les patients", "Publicité commerciale libre")))
C(Carte("valp-a-act1", "002-09", "sante-publique", "Acteurs et démocratie sanitaire", "unique", 2,
    "Démocratie sanitaire : loi fondatrice ?",
    ["Loi du 4 mars 2002"],
    ["Usagers", "Associations"],
    "Acteurs",
    "Les acteurs de santé sont médicaux, paramédicaux, pharmaceutiques, médico-sociaux, institutionnels et associatifs. La démocratie sanitaire, depuis la loi du 4 mars 2002, donne une place aux associations agréées d’usagers ; le partenariat avec le patient est au cœur des parcours.",
    SHS, saisie=unique("+Loi du 4 mars 2002", "Loi de 1975 sur le handicap", "Loi de bioéthique de 2021", "Ordonnances de 1945")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("valp-c-sta1", "002-07", "sante-publique", "Modes de rémunération des médecins", "match", 3,
    "Mode d’exercice et rémunération habituelle : appariez.",
    ["Appariement"],
    ["Statut", "Exercice"],
    "Rémunération",
    "Libéral : rémunération à l’acte, complétée de forfaits versés par l’assurance maladie (médecin traitant, ROSP), exercice isolé ou en maison de santé pluriprofessionnelle. Salarié : hôpital, centre de santé, industrie. Le statut ne modifie pas les obligations déontologiques.",
    SHS, saisie=appariement(("Libéral", "Paiement à l’acte"), ("Praticien hospitalier", "Traitement mensuel"), ("Médecin traitant", "Forfait de l’assurance maladie"))))
C(Carte("valp-c-sta2", "002-07", "sante-publique", "Statut et déontologie", "truefalse", 2,
    "Exercice des professionnels de santé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Statut", "Organisation"],
    "Exercice",
    "Les médecins exercent en libéral (acte et forfaits), en salariat (hôpital, centre de santé, industrie) ou en mode mixte ; l’exercice regroupé en maison de santé pluriprofessionnelle progresse ; le statut ne modifie pas les obligations déontologiques.",
    CNOM, saisie=vrai_faux("V Déontologie identique quel que soit le statut | Déontologie allégée pour le salarié", "V Forfaits possibles en libéral | Forfaits réservés au salariat", "V Maison de santé : exercice regroupé | Maison de santé : exercice hospitalier")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("valp-e3-inst1", "002-01", "sante-publique", "Instances hospitalières", "match", 2,
    "Instance de l’hôpital public et rôle : appariez.",
    ["Appariement"],
    ["Hôpital", "Gouvernance"],
    "Instances",
    "Hôpital public : le directeur dirige l’établissement, assisté du directoire ; le conseil de surveillance se prononce sur la stratégie ; la commission médicale d’établissement (CME) élabore la politique médicale et la politique qualité ; la commission des usagers (CDU) veille au respect des droits des usagers.",
    CNOM, saisie=appariement(("Directeur", "Dirige l’établissement"), ("Conseil de surveillance", "Se prononce sur la stratégie"), ("CME", "Politique médicale"), ("Commission des usagers", "Droits des usagers"))))
C(Carte("v71-002-01", "002-06", "sante-publique", "Tout est en ligne", "unique", 2,
    "Repas offert par un laboratoire : sur quelle base publique figure-t-il ?",
    ["Transparence-Santé"],
    ["Accessible au public", "Depuis 2014"],
    "Base",
    "Elle recense avantages, conventions et rémunérations.",
    ("Collège des enseignants de sciences humaines et sociales en médecine · Référentiel, item 2 Valeurs professionnelles", "https://www.cnfu-shs.fr"), saisie=unique("+Transparence-Santé", "Ameli direct", "Légifrance", "Data ICU")))
C(Carte("v71-002-02", "002-01", "sante-publique", "Sans ordonnance", "unique", 1,
    "Prévenir une escarre par des changements de position : de quel cadre s’agit-il ?",
    ["Soins à l’initiative de l’infirmier"],
    ["Sans prescription", "Toilette, surveillance"],
    "Cadre",
    "Ce rôle propre est inscrit dans le code de la santé publique.",
    ("Collège des enseignants de sciences humaines et sociales en médecine · Référentiel, item 2 Valeurs professionnelles", "https://www.cnfu-shs.fr"), saisie=unique("+Soins à l’initiative de l’infirmier", "Soins sur prescription du médecin", "Soins délégués à la famille", "Soins réservés au pharmacien")))
C(Carte("v71-002-03", "002-08", "sante-publique", "Devant ses pairs", "unique", 2,
    "Patient qui porte plainte à l’Ordre contre son généraliste : qui juge d’abord ?",
    ["Chambre disciplinaire de première instance"],
    ["Échelon régional", "Après conciliation"],
    "Juridiction",
    "L’appel se fait devant la chambre nationale.",
    ("Conseil national de l’Ordre des médecins · Code de déontologie médicale (articles R4127-1 et suivants du CSP)", "https://www.conseil-national.medecin.fr"), saisie=unique("+Chambre disciplinaire de première instance", "Tribunal de commerce", "Conseil constitutionnel", "Cour d’assises")))
C(Carte("v71-002-04", "002-09", "sante-publique", "La voix des usagers", "unique", 1,
    "Associations d’usagers dans les instances hospitalières : quelle loi les y installe ?",
    ["Loi du 4 mars 2002"],
    ["Démocratie sanitaire", "Droits collectifs"],
    "Loi",
    "Les lois suivantes ont complété cette représentation.",
    ("Collège des enseignants de sciences humaines et sociales en médecine · Référentiel, item 2 Valeurs professionnelles", "https://www.cnfu-shs.fr"), saisie=unique("+Loi du 4 mars 2002", "Loi du 21 juillet 2009", "Loi du 26 janvier 2016", "Loi du 24 juillet 2019")))
