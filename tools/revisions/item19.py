"""Item 19 · La sécurité sociale, l’assurance maladie, les complémentaires, la CSS, la consommation médicale."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CUESP = ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 19", "https://www.cuesp.fr")
DREES = ("DREES · La protection sociale en France et en Europe (édition 2024)", "https://drees.solidarites-sante.gouv.fr")
AMELI = ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr")

LOT = Lot(items=[19], theme={19: "prevention"}, icone={19: "shield"}, etiquette={19: "Sécurité sociale"})
C = LOT.cartes.append

C(Carte("secu-principes", "19-01", "sante-publique", "Principes de la protection sociale", "sort", 2,
    "Logique d’assurance ou d’assistance ?",
    ["Cotisations liées au travail : assurance"],
    ["Bismarck", "Beveridge"],
    "Principes",
    "La protection sociale regroupe les mécanismes de prévoyance collective qui permettent de faire face financièrement aux risques sociaux (maladie, vieillesse, famille, accidents du travail, chômage, logement, pauvreté). Deux logiques : assurance (modèle bismarckien : droits ouverts par des cotisations sur le travail, prestations proportionnelles) et assistance ou solidarité (modèle beveridgien : protection universelle, financement fiscal, prestations sous condition de ressources). La Sécurité sociale française naît des ordonnances d’octobre 1945 et combine les deux logiques.",
    CUESP, saisie=tri("Assurance", "Assistance", a=["Droits ouverts par les cotisations", "Prestations liées aux revenus du travail", "Modèle bismarckien"], b=["Financement par l’impôt", "Prestations sous condition de ressources", "Modèle beveridgien"])))
C(Carte("secu-prestations", "19-02", "sante-publique", "Nature des prestations", "multi", 2,
    "Branches de la Sécurité sociale ?",
    ["Maladie, AT-MP, vieillesse, famille, autonomie"],
    ["Branches", "2021"],
    "Prestations",
    "La Sécurité sociale comprend cinq branches de prestations : maladie, accidents du travail et maladies professionnelles, vieillesse, famille, autonomie (créée en 2021, gérée par la CNSA), plus une branche recouvrement (URSSAF). Le chômage (Unédic, France Travail) et les minima sociaux (RSA) relèvent de la protection sociale mais pas de la Sécurité sociale. Les prestations sont en nature (remboursement de soins, services) ou en espèces (indemnités, pensions, allocations).",
    DREES, saisie=multiple("+Branche maladie", "Branche logement", "+Branche famille", "+Branche vieillesse", "Assurance chômage", "Revenu de solidarité active")))
C(Carte("secu-poids", "19-03", "sante-publique", "Poids des prestations", "order", 3,
    "Classez les risques par part décroissante des prestations sociales.",
    ["Vieillesse-survie, santé, famille, emploi"],
    ["PIB", "Retraites"],
    "Poids",
    "Les prestations de protection sociale représentent environ 30 à 32 % du PIB (plus de 850 milliards d’euros). Le risque vieillesse-survie est le premier poste (≈ 45 %), suivi de la santé (maladie, invalidité, AT-MP : ≈ 35 %), puis de la famille (≈ 7-8 %), de l’emploi (≈ 5-6 %), du logement et de la pauvreté.",
    DREES, saisie=ordre("Vieillesse-survie", "Santé", "Famille", "Emploi")))
C(Carte("secu-financement", "19-04", "sante-publique", "Financement de la protection sociale", "multi", 2,
    "Sources de financement de la protection sociale ?",
    ["Cotisations, impôts affectés dont CSG, contributions de l’État"],
    ["Impôts affectés", "Fiscalisation"],
    "Financement",
    "Financement : cotisations sociales des employeurs et des salariés (encore la première ressource, ≈ 55-60 %), impôts et taxes affectés (CSG, première d’entre eux, CRDS, taxes sur le tabac et l’alcool, fraction de TVA), contributions publiques de l’État. La part fiscale a fortement progressé depuis la création de la CSG en 1991 (fiscalisation).",
    DREES, saisie=multiple("+Cotisations sociales", "+CSG", "+Taxes sur le tabac", "Recettes des cliniques privées", "Dons des mutuelles", "Droits de succession")))
C(Carte("secu-regime-general", "19-05", "sante-publique", "Régime général", "truefalse", 1,
    "Régime général de la Sécurité sociale : vrai ou faux ?",
    ["Couvre la grande majorité de la population"],
    ["Salariés", "PUMa"],
    "Régime général",
    "Le régime général couvre les salariés du secteur privé, les indépendants (intégrés depuis 2018-2020) et, pour la maladie, la quasi-totalité de la population (≈ 88 %). Organisation : caisses nationales (CNAM, CNAV, CNAF, URSSAF Caisse nationale) et caisses locales (CPAM, CAF, CARSAT). Depuis 2016, la protection universelle maladie (PUMa) garantit la prise en charge des frais de santé à toute personne qui travaille ou réside en France de manière stable et régulière.",
    CUESP, saisie=vrai_faux("V Il couvre les salariés du privé | Il exclut les salariés du privé", "V Les indépendants y ont été intégrés", "V La PUMa repose sur l’activité ou la résidence", "F Il exclut les indépendants depuis 2018", "F La PUMa exige d’avoir cotisé 10 ans | La PUMa n’exige pas de durée de cotisation")))
C(Carte("secu-lfss", "19-06", "sante-publique", "Loi de financement de la Sécurité sociale", "multi", 3,
    "Loi de financement de la Sécurité sociale : vrais énoncés ?",
    ["Votée chaque année par le Parlement depuis 1996"],
    ["Vote annuel", "ONDAM"],
    "LFSS",
    "La LFSS, créée par la réforme constitutionnelle de 1996 (plan Juppé), est votée chaque automne par le Parlement. Elle fixe les conditions de l’équilibre financier de la Sécurité sociale, les prévisions de recettes, les objectifs de dépenses par branche et l’ONDAM. À la différence de la loi de finances, ses objectifs de dépenses ne sont pas des plafonds limitatifs.",
    CUESP, saisie=multiple("+Votée chaque année par le Parlement", "Créée en 1945", "+Fixe l’ONDAM", "+Prévoit les recettes", "Votée par les caisses d’assurance maladie", "Fixe des plafonds de dépenses impossibles à dépasser")))
C(Carte("secu-ondam", "19-07", "sante-publique", "ONDAM", "single", 3,
    "Définition de l’ONDAM ?",
    ["Objectif de dépenses d’assurance maladie voté en LFSS"],
    ["Ville", "Hôpital"],
    "ONDAM",
    "L’ONDAM (objectif national des dépenses d’assurance maladie) est le montant prévisionnel des dépenses de l’assurance maladie obligatoire, voté dans la LFSS et réparti en sous-objectifs (soins de ville, établissements de santé, établissements médico-sociaux, autres). Il dépasse 250 milliards d’euros. Ce n’est pas une enveloppe fermée : un comité d’alerte signale les risques de dépassement.",
    CUESP, saisie=unique("+Objectif de dépenses voté en LFSS", "Budget fermé de l’hôpital public", "Taux de remboursement des médicaments", "Impôt finançant la Sécurité sociale")))
C(Carte("secu-regimes", "19-08", "sante-publique", "Différents régimes", "match", 2,
    "Associez chaque population à son régime de Sécurité sociale.",
    ["Exploitant agricole → MSA"],
    ["Agricole", "Spéciaux"],
    "Régimes",
    "Régime général : salariés du privé et indépendants (≈ 88 % de la population pour la maladie). Régime agricole (MSA) : exploitants et salariés agricoles. Régimes spéciaux : agents de la SNCF, de la RATP, des industries électriques et gazières, marins, militaires, clercs de notaire… Les fonctionnaires relèvent du régime général pour la maladie (gestion par des mutuelles) et d’un régime spécial pour la retraite.",
    CUESP, saisie=appariement(("Exploitant agricole", "Mutualité sociale agricole"), ("Salarié d’une entreprise privée", "Régime général"), ("Agent de la SNCF", "Régime spécial"), ("Artisan indépendant", "Régime général depuis 2020"))))
C(Carte("secu-missions", "19-09", "sante-publique", "Missions de l’assurance maladie", "multi", 1,
    "Missions de l’assurance maladie du régime général ?",
    ["Rembourser, indemniser, gérer le risque, prévenir"],
    ["Négociation", "Santé publique"],
    "Missions",
    "Missions : prise en charge des soins (prestations en nature) et versement de revenus de remplacement (indemnités journalières), gestion du risque et maîtrise des dépenses (contrôle médical, profils de prescription), négociation des conventions avec les professionnels de santé, prévention et dépistage (dépistages organisés, M’T dents, vaccination), accompagnement des malades chroniques, accès aux droits et lutte contre la fraude.",
    AMELI, saisie=multiple("+Rembourser les soins", "+Verser les indemnités journalières", "Fixer les prix des médicaments en officine", "+Financer des actions de prévention", "Fixer le salaire des praticiens hospitaliers", "Délivrer l’autorisation de mise sur le marché")))
C(Carte("secu-reste-a-charge", "19-10", "sante-publique", "Restes à charge et tiers payant", "match", 1,
    "Associez chaque terme à sa définition.",
    ["Tiers payant → pas d’avance de frais"],
    ["Ticket modérateur", "Forfait"],
    "Définitions",
    "Ticket modérateur : part du tarif de convention restant à la charge de l’assuré après remboursement par l’assurance maladie (prise en charge possible par la complémentaire). Forfait hospitalier : participation aux frais d’hébergement pour chaque journée d’hospitalisation. Participation forfaitaire : somme non remboursable par consultation ou acte (2 € depuis 2024). Franchise médicale : somme déduite par boîte de médicament, acte paramédical ou transport (1 € par boîte depuis 2024), plafonnée chaque année. Tiers payant : dispense d’avance de frais. La complémentaire santé solidaire (CSS) est gratuite ou à faible coût selon les ressources, avec tiers payant intégral et sans dépassements d’honoraires.",
    AMELI, saisie=appariement(("Ticket modérateur", "Part du tarif restant à charge"), ("Forfait hospitalier", "Participation aux frais d’hébergement"), ("Participation forfaitaire", "Somme non remboursable par consultation"), ("Tiers payant", "Dispense d’avance de frais"))))
C(Carte("secu-parcours", "19-11", "prises-en-charge", "Parcours de soins coordonnés", "multi", 1,
    "Parcours de soins coordonnés : vrais énoncés ?",
    ["Déclarer un médecin traitant, sinon remboursement moindre"],
    ["Accès direct", "Majoration"],
    "Parcours",
    "Depuis 2004-2005, l’assuré de 16 ans ou plus déclare un médecin traitant qu’il consulte en premier, celui-ci l’orientant si besoin vers un spécialiste. Hors parcours, le remboursement est diminué (majoration du ticket modérateur, non prise en charge par les contrats responsables). Accès direct autorisé : gynécologue, ophtalmologue, psychiatre et neuropsychiatre de 16 à 25 ans, stomatologue (sauf chirurgie), ainsi qu’en urgence ou loin du domicile.",
    AMELI, saisie=multiple("+Déclaration d’un médecin traitant", "+Remboursement réduit hors parcours", "+Accès direct au gynécologue", "Accès direct au rhumatologue", "Accès direct au cardiologue sans pénalité", "Obligation avant 16 ans")))
C(Carte("secu-ald", "19-12", "prises-en-charge", "Protocole de soins ALD", "truefalse", 1,
    "Protocole de soins ALD : vrai ou faux ?",
    ["Rédigé par le médecin traitant, validé par le médecin-conseil"],
    ["100 %", "Ordonnance bizone"],
    "ALD",
    "Le protocole de soins est rédigé par le médecin traitant (en lien avec les spécialistes), validé par le médecin-conseil de l’assurance maladie et signé par le patient. Il liste les soins liés à l’affection de longue durée, exonérés du ticket modérateur (prise en charge à 100 % du tarif de convention, mais pas des dépassements, du forfait hospitalier, des participations forfaitaires ni des franchises), prescrits sur ordonnance bizone. ALD de la liste (ALD 30), hors liste (ALD 31), polypathologie (ALD 32). Durée limitée et renouvelable.",
    AMELI, saisie=vrai_faux("V Le médecin-conseil le valide | Le médecin traitant le valide", "V Il utilise l’ordonnance bizone | Il utilise une ordonnance simple", "V Seuls les soins liés à l’ALD sont exonérés", "F Il couvre les dépassements d’honoraires | Il ne couvre pas les dépassements d’honoraires", "F L’ensemble des soins du patient est pris en charge à 100 %")))
C(Carte("secu-especes-nature", "19-13", "sante-publique", "Prestations en espèces et en nature", "sort", 2,
    "Prestation en nature ou en espèces ?",
    ["Indemnités journalières : en espèces"],
    ["Remboursement", "Revenu"],
    "Prestations",
    "Prestations en nature : remboursement ou prise en charge directe des soins (consultations, médicaments, hospitalisation, transports, dispositifs). Prestations en espèces : revenus de remplacement versés à l’assuré (indemnités journalières maladie, maternité, paternité et AT-MP, pension d’invalidité, rente AT-MP, capital décès).",
    AMELI, saisie=tri("En nature", "En espèces", a=["Remboursement d’une consultation", "Prise en charge d’une hospitalisation", "Remboursement de médicaments"], b=["Indemnités journalières", "Pension d’invalidité", "Capital décès"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "secu-reste-a-charge": "edn-019-10-v57",
    "secu-ondam": "edn-019-07-v58",
    "secu-principes": "lot-019-01",
    "secu-prestations": "lot-019-02",
    "secu-poids": "lot-019-03",
    "secu-financement": "lot-019-04",
    "secu-regime-general": "lot-019-05",
    "secu-lfss": "lot-019-06",
    "secu-regimes": "lot-019-08",
    "secu-missions": "lot-019-09",
    "secu-parcours": "lot-019-11",
    "secu-ald": "lot-019-12",
    "secu-especes-nature": "lot-019-13"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 15) ---
C(Carte("ps-m-pre2", "019-02", "sante-publique", "Branche autonomie", "single", 5,
    "Cinquième branche « autonomie » : gestionnaire ?",
    ["CNSA"],
    ["2021", "Handicap"],
    "Gestion",
    "La branche autonomie, créée en 2021, est gérée par la Caisse nationale de solidarité pour l’autonomie (CNSA).",
    CUESP, saisie=unique("+CNSA", "CNAM", "URSSAF", "France Travail")))
C(Carte("ps-m-pcs1", "019-11", "sante-publique", "Parcours de soins coordonnés", "truefalse", 5,
    "Parcours de soins coordonnés : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Médecin traitant", "Ticket modérateur"],
    "Règles",
    "Depuis 2004-2005, l’assuré de 16 ans et plus déclare un médecin traitant, celui-ci l’orientant si besoin vers un spécialiste. Hors parcours : majoration du ticket modérateur, non prise en charge par les contrats responsables. Accès direct : gynécologue, ophtalmologue, psychiatre et neuropsychiatre de 16 à 25 ans, stomatologue.",
    AMELI, saisie=vrai_faux("V Il concerne les assurés dès 16 ans | Il concerne les assurés dès 18 ans", "V L’ophtalmologue est en accès direct | L’ophtalmologue impose une orientation", "V Hors parcours, le ticket modérateur est majoré | Hors parcours, le ticket modérateur est réduit")))
C(Carte("ps-m-pcs2", "019-11", "sante-publique", "Accès direct", "multiple", 5,
    "Spécialistes en accès direct ?",
    ["Gynécologue", "Ophtalmologue", "Psychiatre de 16 à 25 ans"],
    ["Parcours", "Exception"],
    "Exceptions",
    "Accès direct sans pénalité : gynécologue, ophtalmologue, psychiatre et neuropsychiatre pour les 16-25 ans, stomatologue.",
    AMELI, saisie=multiple("+Gynécologue", "+Ophtalmologue", "+Psychiatre de 16 à 25 ans", "Cardiologue", "Dermatologue")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("secu-t-reg1", "019-08", "sante-publique", "Régimes de sécurité sociale", "match", 4,
    "Régime d’assurance maladie ?",
    ["Appariement"],
    ["Population", "Affiliation"],
    "Régimes",
    "Régime général (≈ 88 % de la population pour la maladie, salariés et fonctionnaires pour la maladie), régime agricole (MSA : exploitants et salariés agricoles), régimes spéciaux (SNCF, RATP, industries électriques et gazières, militaires, clercs de notaire…).",
    CUESP, saisie=appariement(("Salarié du privé", "Régime général"), ("Exploitant agricole", "MSA"), ("Agent de la RATP", "Régime spécial"))))
C(Carte("secu-t-tm1", "019-10", "sante-publique", "Restes à charge", "match", 4,
    "Reste à charge : définition ?",
    ["Appariement"],
    ["Assuré", "2024"],
    "Définitions",
    "Ticket modérateur : part non remboursée, prise en charge possible par la complémentaire. Participation forfaitaire : 2 € par consultation depuis 2024. Franchise médicale : 1 € par boîte de médicament depuis 2024. Forfait hospitalier : frais d’hébergement par jour.",
    AMELI, saisie=appariement(("Ticket modérateur", "Part non remboursée"), ("Franchise médicale", "Somme par boîte"), ("Participation forfaitaire", "Somme par consultation"), ("Forfait hospitalier", "Hébergement par jour"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("secu-o-rg1", "019-05", "sante-publique", "Régime général", "truefalse", 3,
    "Régime général : population et financement, vrai ou faux ?",
    ["Évaluer"],
    ["PUMa", "URSSAF"],
    "Sécurité sociale",
    "Protection universelle maladie (2016) : garantit la prise en charge des frais de santé à toute personne qui travaille ou réside en France de manière stable ; le régime général couvre la quasi-totalité de la population ; cotisations collectées par l’URSSAF Caisse nationale ; CNAM et caisses locales (CPAM).",
    CUESP, saisie=vrai_faux("V Couverture des résidents stables | Couverture réservée aux salariés", "V Collecte par l’URSSAF | Collecte par les mutuelles", "V CPAM : caisses locales | CPAM : caisses privées")))
C(Carte("secu-o-ald1", "019-12", "sante-publique", "Protocole de soins ALD", "truefalse", 3,
    "ALD : rôle de chaque acteur, vrai ou faux ?",
    ["Évaluer"],
    ["Médecin traitant", "100 %"],
    "ALD",
    "Rédigé par le médecin traitant en lien avec les spécialistes, il liste les soins liés à l’affection de longue durée, pris en charge à 100 % du tarif de convention, exonérés du ticket modérateur ; ne dispense ni des participations forfaitaires ni des franchises, ni du forfait hospitalier ; dépassements non couverts.",
    AMELI, saisie=vrai_faux("V Exonère du ticket modérateur | Exonère des franchises", "V Rédigé par le médecin traitant | Rédigé par la CPAM", "V Forfait hospitalier dû | Forfait hospitalier supprimé")))
C(Carte("secu-o-ps1", "019-01", "sante-publique", "Protection sociale", "match", 3,
    "Protection sociale : notion ?",
    ["Appariement"],
    ["Risques", "1945"],
    "Principes",
    "La protection sociale regroupe les mécanismes de prévoyance collective qui permettent de faire face financièrement aux risques sociaux (maladie, vieillesse, famille, chômage, logement). Logique d’assurance (Bismarck, cotisations) et d’assistance (Beveridge, protection universelle) : le système français combine les deux logiques. La Sécurité sociale française naît des ordonnances d’octobre 1945.",
    CUESP, saisie=appariement(("Bismarck", "Assurance par cotisations"), ("Beveridge", "Protection universelle"), ("Octobre 1945", "Ordonnances fondatrices"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("secu-l-poi1", "019-03", "seuils", "Poids de la protection sociale", "unique", 4,
    "Prestations de protection sociale : part du PIB ?",
    ["≈ 30 à 32 %"],
    ["Dépenses", "Richesse"],
    "Ordre de grandeur",
    "Les prestations de protection sociale représentent environ 30 à 32 % du PIB (plus de 850 milliards d’euros). Vieillesse-survie ≈ 45 % des prestations, santé (maladie, invalidité, accidents du travail) ≈ 35 %, famille ≈ 7-8 %, emploi ≈ 5-6 %.",
    DREES, saisie=unique("+≈ 30 à 32 %", "≈ 10 %", "≈ 50 %", "≈ 20 %")))
C(Carte("secu-l-poi2", "019-03", "seuils", "Répartition des prestations", "match", 4,
    "Risque et part des prestations : appariez.",
    ["Appariement"],
    ["Dépenses", "Répartition"],
    "Répartition",
    "Vieillesse-survie ≈ 45 % des prestations sociales ; santé (maladie, invalidité, AT-MP) ≈ 35 % ; famille ≈ 7-8 % ; emploi ≈ 5-6 %.",
    DREES, saisie=appariement(("Vieillesse-survie", "≈ 45 %"), ("Santé", "≈ 35 %"), ("Famille", "≈ 7-8 %"), ("Emploi", "≈ 5-6 %"))))
C(Carte("secu-l-lfss1", "019-06", "sante-publique", "LFSS", "truefalse", 4,
    "Loi de financement de la Sécurité sociale : vrai ou faux ?",
    ["Évaluer"],
    ["Parlement", "Budget"],
    "LFSS",
    "La LFSS, créée par la réforme constitutionnelle de 1996 (plan Juppé), est votée chaque année par le Parlement : prévisions de recettes, objectifs de dépenses par branche et ONDAM. À la différence de la loi de finances, ses objectifs de dépenses ne sont pas des plafonds limitatifs.",
    CUESP, saisie=vrai_faux("V Créée en 1996 | Créée en 1945", "V Objectifs non limitatifs | Plafonds de dépenses limitatifs", "V Votée par le Parlement | Fixée par l’Assurance maladie")))
C(Carte("secu-l-fin1", "019-04", "sante-publique", "Financement de la protection sociale", "unique", 4,
    "Protection sociale : première ressource ?",
    ["Cotisations sociales"],
    ["Recettes", "Salaires"],
    "Ressources",
    "Les cotisations sociales (employeurs, salariés) restent la première ressource (≈ 55-60 %). La part fiscale a fortement progressé depuis la création de la CSG en 1991 (impôts et taxes affectés, fraction de TVA) ; s’y ajoutent les contributions publiques de l’État.",
    CUESP, saisie=unique("+Cotisations sociales", "CSG", "Fraction de TVA", "Impôts affectés à la Sécurité sociale")))
C(Carte("secu-l-fin2", "019-04", "sante-publique", "Création de la CSG", "unique", 4,
    "CSG : année de création ?",
    ["1991"],
    ["Fiscalisation", "Recettes"],
    "Date",
    "La contribution sociale généralisée (CSG), créée en 1991, a fortement augmenté la part fiscale du financement de la protection sociale, qui reste toutefois majoritairement financée par les cotisations (≈ 55-60 %).",
    CUESP, saisie=unique("+1991", "1945", "1967", "2004")))
C(Carte("secu-l-ond1", "019-07", "sante-publique", "ONDAM", "truefalse", 4,
    "ONDAM : vrai ou faux ?",
    ["Évaluer"],
    ["Dépenses", "Assurance maladie"],
    "ONDAM",
    "L’ONDAM, voté dans la LFSS, dépasse 250 milliards d’euros ; il est réparti en sous-objectifs (soins de ville, établissements de santé, établissements médico-sociaux…). Ce n’est pas une enveloppe fermée : un comité d’alerte signale les risques de dépassement.",
    CUESP, saisie=vrai_faux("V Pas une enveloppe fermée | Enveloppe fermée", "V Comité d’alerte en cas de dépassement | Pas de suivi en cours d’année", "V Dépasse 250 milliards d’euros | Environ 50 milliards d’euros")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("secu-a-pre1", "019-13", "sante-publique", "Prestations en espèces et en nature", "match", 3,
    "Prestation et type : appariez.",
    ["Appariement"],
    ["Assurance", "Branche"],
    "Prestations",
    "Prestations en nature : remboursement des soins, médicaments, dispositifs, transports. Prestations en espèces : revenus de remplacement versés à l’assuré (indemnités journalières maladie, maternité, paternité, pension d’invalidité).",
    AMELI, saisie=appariement(("Indemnités journalières", "En espèces"), ("Remboursement des transports", "En nature"), ("Pension d’invalidité", "Revenu de remplacement"))))
C(Carte("secu-a-pre2", "019-13", "sante-publique", "Prestations en espèces", "multiple", 3,
    "Prestations en espèces de l’assurance maladie ?",
    ["Indemnités journalières maladie", "Indemnités de maternité", "Pension d’invalidité"],
    ["Revenu", "Remplacement"],
    "Espèces",
    "Les prestations en espèces sont des revenus de remplacement versés à l’assuré : indemnités journalières (maladie, maternité, paternité), pension d’invalidité. Les prestations en nature remboursent les soins, médicaments, dispositifs et transports.",
    AMELI, saisie=multiple("+Indemnités journalières maladie", "+Indemnités de maternité", "+Pension d’invalidité", "Remboursement des médicaments", "Prise en charge des transports")))

# --- couverture 2026-12 (vague 29) ---

# --- couverture 2026-12 (vague 30) ---
C(Carte("secu-x2-pro1", "019-02", "sante-publique", "Protection sociale et Sécurité sociale", "truefalse", 2,
    "Protection sociale en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Protection sociale", "Prestations"],
    "Périmètre",
    "Sécurité sociale : branches maladie, AT-MP, vieillesse, famille et autonomie (2021). L’assurance chômage et les minima sociaux relèvent de la protection sociale mais pas de la Sécurité sociale.",
    CUESP, saisie=vrai_faux("V Branche autonomie créée en 2021 | Branche autonomie créée en 1945", "V Chômage hors Sécurité sociale | Chômage géré par la Sécurité sociale", "V Accidents du travail : branche de la Sécurité sociale | Accidents du travail : hors Sécurité sociale")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("secu-c3-mis1", "019-09", "sante-publique", "Assurance maladie : missions", "multiple", 2,
    "Assurance maladie du régime général : missions ?",
    ["Négociation des conventions", "Indemnités journalières", "Lutte contre la fraude"],
    ["Sécurité sociale", "Missions"],
    "Missions",
    "Assurance maladie : prise en charge des soins (prestations en nature) et versement de revenus de remplacement (indemnités journalières, prestations en espèces), négociation des conventions avec les professionnels de santé, gestion du risque, accompagnement des malades chroniques (Sophia), prévention, lutte contre la fraude.",
    AMELI, saisie=multiple("+Négociation des conventions", "+Indemnités journalières", "+Lutte contre la fraude", "Versement des prestations familiales", "Allocations chômage")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("secu-e3-fin1", "019-04", "sante-publique", "Protection sociale : financement", "match", 2,
    "Ressource de la protection sociale et nature : appariez.",
    ["Appariement"],
    ["Budget", "Financement"],
    "Ressources",
    "Financement de la protection sociale : cotisations sociales (assises sur les salaires, première ressource), impôts et taxes affectés (CSG créée en 1991, taxes sur le tabac et l’alcool), contributions publiques de l’État ; la CRDS finance le remboursement de la dette sociale ; la LFSS vote chaque année l’ONDAM.",
    CUESP, saisie=appariement(("Cotisations sociales", "Assises sur les salaires"), ("CSG", "Impôt affecté"), ("CRDS", "Remboursement de la dette sociale"), ("ONDAM", "Objectif de dépenses voté"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("secu-i3-cpam1", "019-09", "sante-publique", "Assurance maladie : missions", "multiple", 2,
    "Que fait la CPAM, au-delà du remboursement des soins ?",
    ["Négociation des conventions", "Contrôle médical", "Versement des indemnités journalières"],
    ["Sécurité sociale", "Soins"],
    "Missions",
    "Missions de l’assurance maladie : prise en charge des soins (prestations en nature) et versement de revenus de remplacement (indemnités journalières), accompagnement des malades chroniques, maîtrise des dépenses, contrôle médical, négociation des conventions avec les professionnels de santé, lutte contre la fraude.",
    AMELI, saisie=multiple("+Négociation des conventions", "+Contrôle médical", "+Versement des indemnités journalières", "Délivrance des autorisations de mise sur le marché", "Allocations chômage")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("secu-n3-mis1", "019-09", "sante-publique", "Assurance maladie : missions", "multiple", 2,
    "Assurance maladie : lesquelles relèvent de ses missions ?",
    ["Remboursement des soins", "Indemnités journalières", "Lutte contre la fraude", "Gestion du risque"],
    ["Sécurité sociale", "Assurance"],
    "Missions",
    "Missions de l’assurance maladie : prise en charge des soins (prestations en nature : remboursement) et versement de revenus de remplacement (indemnités journalières, pensions d’invalidité : prestations en espèces), gestion du risque et maîtrise des dépenses, prévention, accompagnement des malades chroniques (programmes d’accompagnement), lutte contre la fraude.",
    AMELI, saisie=multiple("+Remboursement des soins", "+Indemnités journalières", "+Lutte contre la fraude", "+Gestion du risque", "Versement des pensions de retraite", "Allocations chômage")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-019-01", "019-01", "sante-publique", "Protection sociale", "unique", 4,
    "Quelle branche de la Sécurité sociale a été créée en 2020 ?",
    ["Autonomie"],
    ["Gérée par la CNSA", "Cinquième"],
    "Santé publique",
    "Loi du 7 août 2020 : 5e branche, perte d’autonomie, gérée par la CNSA.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 19", "https://www.cuesp.fr"), saisie=unique("+Autonomie", "Vieillesse", "Chômage", "Famille")))
C(Carte("v70-019-02", "019-01", "sante-publique", "Protection sociale", "unique", 4,
    "Quel principe : chacun cotise selon ses moyens, reçoit selon ses besoins ?",
    ["Solidarité"],
    ["1945", "Sécurité sociale"],
    "Santé publique",
    "Principe fondateur de la Sécurité sociale.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 19", "https://www.cuesp.fr"), saisie=unique("+Solidarité", "Assurance privée", "Capitalisation", "Charité")))
C(Carte("v70-019-03", "019-05", "sante-publique", "Protection sociale", "unique", 4,
    "Protection universelle maladie : quelle condition pour un sans-emploi ?",
    ["Résidence stable en France"],
    ["Trois mois", "PUMa"],
    "Santé publique",
    "Résidence stable et régulière depuis 3 mois.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 19", "https://www.cuesp.fr"), saisie=unique("+Résidence stable en France", "Nationalité française", "Dix ans de cotisation", "Inscription à France Travail")))
C(Carte("v70-019-04", "019-08", "sante-publique", "Protection sociale", "unique", 4,
    "Régime local plus favorable : dans quelle région ?",
    ["Alsace-Moselle"],
    ["Histoire", "Remboursement à 90 %"],
    "Santé publique",
    "Régime local d’Alsace-Moselle : complément obligatoire.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 19", "https://www.cuesp.fr"), saisie=unique("+Alsace-Moselle", "Corse", "Bretagne", "Île-de-France")))
C(Carte("v70-019-05", "019-10", "sante-publique", "Protection sociale", "unique", 4,
    "Quelle part le patient en ALD continue-t-il de payer ?",
    ["Franchises et forfait hospitalier"],
    ["Exonération partielle", "Dépassements aussi"],
    "Santé publique",
    "ALD : pas de ticket modérateur, mais franchises, participations et forfait hospitalier.",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+Franchises et forfait hospitalier", "Rien, tout est couvert", "La moitié des consultations", "Le ticket modérateur")))
C(Carte("v70-019-06", "019-12", "sante-publique", "Protection sociale", "unique", 4,
    "Combien d’affections dans la liste officielle des ALD ?",
    ["30 environ"],
    ["ALD 31 et 32 hors liste", "Diabète, cancer"],
    "Nombre",
    "Liste de 30 affections (29 depuis le retrait de l’HTA sévère).",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+30 environ", "5", "100", "300")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-019-07", "019-03", "sante-publique", "Protection sociale", "unique", 7,
    "France : quelle part du PIB pour les dépenses de santé au sens international ?",
    ["≈ 11 à 12 %"],
    ["Parmi les plus hautes d’Europe", "CSBM : ≈ 9 %"],
    "Santé publique",
    "Reste à charge faible.",
    ("DREES · La protection sociale en France et en Europe (édition 2024)", "https://drees.solidarites-sante.gouv.fr"), saisie=unique("+≈ 11 à 12 %", "≈ 2 %", "≈ 25 %", "≈ 45 %")))
C(Carte("v70-019-08", "019-13", "sante-publique", "Assurance maladie", "unique", 7,
    "Arrêt de travail du salarié : combien de jours de carence avant indemnisation ?",
    ["3"],
    ["Indemnité : 50 % du salaire de base", "ALD : une seule carence"],
    "Nombre",
    "AT-MP : aucune.",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+3", "7", "1", "15")))
C(Carte("v71-019-01", "019-13", "seuils", "Pension d’invalidité", "unique", 8,
    "Pension d’invalidité : quelle réduction de la capacité de travail ou de gain exige-t-on ?",
    ["Au moins deux tiers"],
    ["Avant l’âge de la retraite", "Médecin-conseil"],
    "Seuil",
    "La capacité de travail ou de gain doit être réduite d’au moins 66 %. Trois catégories selon la possibilité de travailler et le besoin d’une tierce personne.",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+Au moins deux tiers", "Au moins un quart", "Au moins un tiers", "Au moins 90 %")))
C(Carte("v71-019-02", "019-09", "sante-publique", "Recouvrement des cotisations", "unique", 4,
    "Quel organisme recouvre les cotisations sociales ?",
    ["URSSAF"],
    ["Employeurs", "Sécurité sociale"],
    "Organisme",
    "L’URSSAF collecte, la CPAM rembourse. Les fonds sont répartis entre les branches.",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+URSSAF", "CPAM", "CARSAT", "ARS")))
C(Carte("v71-019-03", "019-09", "sante-publique", "Retour à domicile", "unique", 7,
    "Assurance maladie : quel programme organise le retour à domicile après hospitalisation ?",
    ["PRADO"],
    ["Conseiller de l’assurance maladie", "Maternité, chirurgie, insuffisance cardiaque"],
    "Programme",
    "Un conseiller prend les rendez-vous avec l’infirmier, la sage-femme ou le médecin avant la sortie.",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+PRADO", "PMSI", "ONDAM", "PUMA")))
C(Carte("v71-019-04", "019-09", "sante-publique", "CARSAT", "unique", 7,
    "Quelle caisse gère la prévention des risques professionnels en région ?",
    ["CARSAT"],
    ["Retraite", "Conseils aux entreprises"],
    "Caisse",
    "Elle conseille et contrôle les entreprises, et verse les retraites. La CPAM indemnise les accidents du travail.",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+CARSAT", "URSSAF", "CAF", "MDPH")))
C(Carte("v71-019-05", "019-05", "sante-publique", "Branches de la Sécurité sociale", "unique", 5,
    "Régime général de la Sécurité sociale : combien de branches ?",
    ["5"],
    ["Maladie, famille, retraite", "Depuis 2020"],
    "Nombre",
    "Maladie, accidents du travail, famille, retraite et autonomie. Le recouvrement est assuré par l’URSSAF.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 19", "https://www.cuesp.fr"), saisie=unique("+5", "2", "3", "10")))
C(Carte("v71-019-06", "019-05", "sante-publique", "Régime agricole", "unique", 3,
    "Agriculteurs : quel organisme gère leur protection sociale ?",
    ["MSA"],
    ["Guichet unique", "Exploitants et salariés agricoles"],
    "Organisme",
    "La Mutualité sociale agricole réunit maladie, famille, retraite et recouvrement.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 19", "https://www.cuesp.fr"), saisie=unique("+MSA", "CPAM", "ONIAM", "CNSA")))
C(Carte("v71-019-07", "019-09", "sante-publique", "Recouvrement", "unique", 4,
    "Employeur versant ses cotisations chaque mois : à quel organisme ?",
    ["URSSAF"],
    ["Union de recouvrement", "Régime général"],
    "Organisme",
    "Elle collecte, l’assurance maladie et les autres branches dépensent.",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+URSSAF", "CPAM", "CARSAT", "ARS")))
C(Carte("v71-019-08", "019-09", "sante-publique", "Sortie accompagnée", "unique", 6,
    "Sage-femme à domicile organisée par la CPAM après l’accouchement : quel programme ?",
    ["PRADO"],
    ["Retour à domicile", "Assurance maladie"],
    "Programme",
    "Il existe aussi pour l’insuffisance cardiaque, la BPCO, l’AVC et la chirurgie.",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+PRADO", "HAD", "PAERPA", "ALD")))
C(Carte("v71-019-09", "019-09", "sante-publique", "Accidents du travail", "unique", 7,
    "Cotisation d’accident du travail et conseil aux entreprises : quelle caisse régionale ?",
    ["CARSAT"],
    ["Retraite aussi", "Prévention"],
    "Caisse",
    "Elle gère aussi les retraites en région. Les CPAM indemnisent les victimes.",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+CARSAT", "CPAM", "URSSAF", "MDPH")))
C(Carte("v71-019-10", "019-05", "sante-publique", "Branches de la Sécu", "unique", 4,
    "Quelle cinquième branche est née pour l’âge et le handicap ?",
    ["Autonomie"],
    ["Cinquième, 2021", "CNSA"],
    "Branche",
    "Les autres : maladie, accidents du travail, famille, retraite, plus le recouvrement.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 19", "https://www.cuesp.fr"), saisie=unique("+Autonomie", "Famille", "Retraite", "Recouvrement")))
C(Carte("v71-019-11", "019-05", "sante-publique", "Trois mois de résidence", "unique", 6,
    "Combien de temps faut-il résider en France avant la protection universelle maladie ?",
    ["3 mois"],
    ["Pas de délai pour un salarié", "Séjour régulier"],
    "Durée",
    "Les demandeurs d’asile sont soumis à ce délai, sauf les mineurs.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 19", "https://www.cuesp.fr"), saisie=unique("+3 mois", "1 semaine", "2 ans", "5 ans")))
C(Carte("v71-019-12", "019-05", "sante-publique", "Caisse nationale de solidarité", "unique", 4,
    "Quelle branche de la Sécurité sociale gère la CNSA ?",
    ["Autonomie"],
    ["Cinquième branche", "Créée en 2020"],
    "Branche",
    "Elle finance l’APA et la PCH.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 19", "https://www.cuesp.fr"), saisie=unique("+Autonomie", "Famille", "Maladie", "Retraite")))
C(Carte("v71-019-13", "019-05", "sante-publique", "Vivre en France", "unique", 4,
    "Sur quoi se fonde le droit aux soins sans activité professionnelle ?",
    ["Résidence stable en France"],
    ["Trois mois sur place", "PUMa depuis 2016"],
    "Critère",
    "Plus besoin d’avoir cotisé.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 19", "https://www.cuesp.fr"), saisie=unique("+Résidence stable en France", "Âge de plus de 60 ans", "Nationalité française", "Propriété d’un logement")))
C(Carte("v71-019-14", "019-05", "sante-publique", "Une branche de plus", "unique", 1,
    "Avec la branche autonomie : quel est le total des branches du régime général ?",
    ["5"],
    ["Maladie, vieillesse, famille…", "Depuis 2020"],
    "Total",
    "Maladie, AT-MP, vieillesse, famille et autonomie.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 19", "https://www.cuesp.fr"), saisie=unique("+5", "2", "4", "7")))
C(Carte("v71-019-15", "019-05", "sante-publique", "Le délai de résidence", "unique", 2,
    "Étranger arrivant sans emploi : quelle durée de séjour ouvre la PUMa ?",
    ["3 mois"],
    ["Résidence stable et régulière", "Dispense pour certains"],
    "Durée",
    "Demandeurs d’asile mineurs et bénéficiaires d’aides en sont dispensés.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 19", "https://www.cuesp.fr"), saisie=unique("+3 mois", "15 jours", "1 an", "5 ans")))
C(Carte("v71-019-16", "019-13", "sante-publique", "Deux tiers perdus", "unique", 2,
    "Assuré de 45 ans après un AVC : quelle perte de capacité ouvre droit à l’invalidité ?",
    ["Au moins deux tiers"],
    ["Médecin-conseil", "Trois catégories"],
    "Réduction",
    "Le médecin-conseil fixe ensuite la catégorie.",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+Au moins deux tiers", "Au moins un dixième", "Au moins un quart", "La totalité")))
C(Carte("v71-019-17", "019-13", "sante-publique", "Les premiers jours sans rien", "unique", 1,
    "Salarié grippé du privé : pendant combien de jours la Sécurité sociale ne verse-t-elle rien ?",
    ["3"],
    ["Certificat envoyé sous 48 heures", "Accident du travail : aucun"],
    "Nombre de jours",
    "Un accident du travail n’en comporte pas.",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+3", "1", "7", "10")))
C(Carte("v71-019-18", "019-09", "sante-publique", "Payé quand on ne travaille pas", "unique", 1,
    "Assurance maladie : que verse-t-elle pendant un arrêt de travail ?",
    ["Des indemnités journalières"],
    ["Trois jours de carence", "Certificat"],
    "Prestation",
    "Elle rembourse aussi les soins et finance la prévention.",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+Des indemnités journalières", "Une allocation chômage", "Une pension de retraite", "Une prime d’activité")))
C(Carte("v71-019-19", "019-09", "sante-publique", "Payer pour éviter", "unique", 1,
    "Assurance maladie : quel rôle joue-t-elle avant la maladie ?",
    ["Financer des actions de prévention"],
    ["Dépistages", "M’T dents"],
    "Rôle",
    "Elle prend en charge à 100 % certains dépistages.",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+Financer des actions de prévention", "Juger les fautes médicales", "Fixer les études de médecine", "Nommer les chefs de service")))
C(Carte("v71-019-20", "019-02", "sante-publique", "La plus jeune des branches", "unique", 5,
    "Perte d’autonomie et handicap : quelle caisse finance cette branche de la Sécurité sociale ?",
    ["CNSA"],
    ["Créée après la canicule de 2003", "Branche depuis 2021"],
    "Caisse",
    "Elle finance l’APA et la PCH avec les départements.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 19", "https://www.cuesp.fr"), saisie=unique("+CNSA", "CNAF", "CNAV", "CNAM")))
C(Carte("v71-019-21", "019-08", "sante-publique", "Un héritage de l’histoire", "unique", 4,
    "Assurance maladie : quel territoire garde un régime local complémentaire obligatoire ?",
    ["Alsace-Moselle"],
    ["90 % des consultations", "Hérité de Bismarck"],
    "Territoire",
    "Une cotisation supplémentaire le finance.",
    ("CUESP · Santé publique, référentiel du Collège universitaire des enseignants de santé publique, item 19", "https://www.cuesp.fr"), saisie=unique("+Alsace-Moselle", "Bretagne-Vendée", "Corse-du-Sud", "Nord-Pas-de-Calais")))
C(Carte("v71-019-22", "019-12", "sante-publique", "Une liste officielle", "unique", 4,
    "Affections de longue durée exonérantes : combien de groupes dans la liste ?",
    ["30 environ"],
    ["Décret", "Ticket modérateur supprimé"],
    "Nombre",
    "S’y ajoutent les maladies hors liste et les polypathologies.",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+30 environ", "5 environ", "100 environ", "300 environ")))
C(Carte("v71-019-23", "019-11", "sante-publique", "Sans déclaration à la caisse", "unique", 5,
    "Parcours de soins coordonnés : quelle conséquence financière pour qui l’ignore ?",
    ["Ticket modérateur majoré"],
    ["Remboursement abaissé", "Médecin traitant absent"],
    "Conséquence",
    "L’urgence et l’éloignement du domicile échappent à cette pénalité.",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+Ticket modérateur majoré", "Franchise médicale supprimée", "Tiers payant intégral", "Exonération des actes lourds")))
C(Carte("v71-019-24", "019-11", "sante-publique", "Une tranche d’âge", "unique", 5,
    "Spécialistes en accès direct : lequel l’est seulement pour les jeunes ?",
    ["Psychiatre, de 16 à 25 ans"],
    ["Sans pénalité", "Souffrance de l’étudiant"],
    "Spécialiste",
    "Gynécologue et ophtalmologue sont accessibles à tout âge.",
    ("Assurance maladie · ameli.fr : participation forfaitaire, franchises, ALD, parcours de soins", "https://www.ameli.fr"), saisie=unique("+Psychiatre, de 16 à 25 ans", "Dermatologue, de 18 à 30 ans", "Cardiologue, de 20 à 35 ans", "Endocrinologue, de 12 à 18 ans")))
