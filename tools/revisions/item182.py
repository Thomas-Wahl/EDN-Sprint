"""Item 182 · Environnement professionnel et santé au travail."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CIMT = ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 182", "https://www.chu-rouen.fr/cismef")
INRS = ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr")
LEGI = ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[182], theme={182: "prevention"}, icone={182: "shield"}, etiquette={182: "Santé au travail"})
C = LOT.cartes.append

C(Carte("hst-cursus", "182-01", "methodologie", "Évoquer une origine professionnelle", "multi", 1,
    "Quels éléments de l’interrogatoire orientent vers une origine professionnelle ?",
    ["Cursus laboris, amélioration en congés"],
    ["Chronologie", "Cas groupés"],
    "Étiologies professionnelles",
    "Toute pathologie doit faire poser la question du métier. L’interrogatoire professionnel retrace le cursus laboris (tous les postes occupés, même anciens : latence de 30 à 40 ans pour les cancers de l’amiante), les tâches réelles, les produits manipulés (fiches de données de sécurité), les protections. Arguments d’imputabilité : rythme professionnel (amélioration pendant les week-ends et congés, aggravation à la reprise, typique de l’asthme professionnel et des dermatoses), collègues atteints, chronologie compatible. Contacter le médecin du travail avec l’accord du patient.",
    INRS, saisie=multiple("+Reconstitution du cursus laboris complet", "+Amélioration pendant les congés", "+Collègues présentant les mêmes symptômes", "+Produits manipulés au poste", "Âge de début des symptômes avant 20 ans", "Groupe sanguin")))
C(Carte("hst-expositions", "182-01", "etiologies", "Expositions professionnelles et maladies", "match", 1,
    "Associez chaque exposition professionnelle à la maladie qu’elle provoque.",
    ["Amiante → mésothéliome"],
    ["Cancer", "Latence"],
    "Étiologies professionnelles",
    "Couples classiques : amiante (bâtiment, chantiers navals, freins) → plaques pleurales, asbestose, mésothéliome, cancer bronchopulmonaire ; silice (mines, carrières, prothésistes dentaires, sablage) → silicose ; poussières de bois (menuisiers, ébénistes) → adénocarcinome de l’ethmoïde ; benzène → leucémies aiguës myéloïdes ; bruit > 80 dB(A) → surdité de perception bilatérale symétrique (encoche à 4 000 Hz) ; ciment (chrome) → eczéma de contact ; farines → asthme du boulanger ; amines aromatiques → cancer de vessie.",
    INRS, saisie=appariement(("Amiante", "Mésothéliome pleural"), ("Poussières de bois", "Adénocarcinome de l’ethmoïde"), ("Benzène", "Leucémie aiguë myéloïde"), ("Silice cristalline", "Silicose"), ("Bruit lésionnel", "Surdité avec encoche à 4 000 Hz"))))
C(Carte("hst-reprise", "182-02", "prises-en-charge", "Visites de pré-reprise et de reprise", "sort", 1,
    "Classez chaque caractéristique : visite de pré-reprise ou visite de reprise ?",
    ["Pendant l’arrêt → pré-reprise"],
    ["Pendant l’arrêt", "Huit jours"],
    "Organisation de la reprise",
    "Visite de pré-reprise : pendant l’arrêt de travail de plus de 30 jours, à l’initiative du salarié, du médecin traitant, du médecin-conseil ou du médecin du travail ; elle anticipe la reprise (aménagements, reclassement, formation) ; pas d’avis d’aptitude. Visite de reprise : obligatoire, organisée par l’employeur dans les 8 jours suivant la reprise, après maternité, maladie professionnelle, accident du travail ≥ 30 jours, maladie ou accident non professionnel ≥ 60 jours (depuis 2022) ; le médecin du travail peut proposer des aménagements ou déclarer une inaptitude. Le rendez-vous de liaison (arrêt > 30 jours) maintient le lien pendant l’arrêt.",
    LEGI, saisie=tri("Pré-reprise", "Reprise",
        a=["Réalisée pendant l’arrêt de travail", "Demandée par le salarié ou le médecin traitant", "Anticipe les aménagements"],
        b=["Organisée par l’employeur", "Dans les 8 jours suivant le retour", "Peut conclure à une inaptitude"])))
C(Carte("hst-reprise-seuil", "182-02", "seuils", "Visite de reprise après maladie", "slider", 2,
    "Durée d’arrêt pour maladie non professionnelle imposant une visite de reprise, en jours ?",
    ["60"],
    ["Depuis 2022", "Non professionnel"],
    "Organisation de la reprise",
    "Depuis le 31 mars 2022 (loi du 2 août 2021), la visite de reprise est obligatoire après un arrêt pour maladie ou accident non professionnel d’au moins 60 jours (auparavant 30 jours), après un accident du travail d’au moins 30 jours, après une maladie professionnelle quelle qu’en soit la durée et après un congé de maternité. Divergence : des référentiels antérieurs à 2022 indiquent encore 30 jours pour la maladie non professionnelle.",
    LEGI, saisie=curseur("Arrêt", 60, 15, 120, 15, "j")))
C(Carte("hst-atmp", "182-03", "prises-en-charge", "Maintien dans l’emploi après AT ou MP", "truefalse", 2,
    "Salarié en arrêt pour accident du travail : vrai ou faux ?",
    ["Protection renforcée contre le licenciement"],
    ["Suspension du contrat", "Inaptitude"],
    "Spécificités AT-MP",
    "Pendant l’arrêt pour accident du travail ou maladie professionnelle, le contrat est suspendu et le salarié est protégé : licenciement impossible sauf faute grave ou impossibilité de maintenir le contrat pour un motif étranger. En cas d’inaptitude d’origine professionnelle : obligation de reclassement après avis du CSE, et si licenciement, indemnité spéciale doublée et indemnité compensatrice de préavis ; indemnité temporaire d’inaptitude versée par l’Assurance maladie pendant au plus un mois. Le temps de l’arrêt AT-MP compte pour l’ancienneté.",
    LEGI, saisie=vrai_faux("V Son contrat de travail est suspendu | Son contrat de travail est rompu", "V Il est protégé contre le licenciement hors faute grave | Il peut être licencié librement", "V L’indemnité de licenciement pour inaptitude professionnelle est doublée | L’indemnité de licenciement pour inaptitude professionnelle est réduite", "F L’employeur peut le licencier pour absence prolongée | L’employeur ne peut pas le licencier pour absence prolongée", "F L’inaptitude professionnelle dispense de recherche de reclassement | L’inaptitude professionnelle impose une recherche de reclassement")))
C(Carte("hst-maintien", "182-04", "prises-en-charge", "Outils du maintien dans l’emploi", "multi", 2,
    "Quelles mesures favorisent le maintien dans l’emploi d’un salarié malade ?",
    ["Aménagement de poste, temps partiel thérapeutique, RQTH"],
    ["MDPH", "Reprise progressive"],
    "Mesures de maintien dans l’emploi",
    "Mesures : visite de pré-reprise précoce, aménagement du poste ou des horaires (proposé par le médecin du travail), temps partiel thérapeutique (prescrit par le médecin traitant, accord du médecin-conseil, indemnités journalières complémentaires), reconnaissance de la qualité de travailleur handicapé (RQTH, MDPH : aides de l’Agefiph, obligation d’emploi), essai encadré et convention de rééducation professionnelle en entreprise pendant l’arrêt, formation et reclassement, cellule de prévention de la désinsertion professionnelle du SPST, invalidité de catégorie 1 compatible avec un travail.",
    INRS, saisie=multiple("+Aménagement du poste de travail", "+Temps partiel thérapeutique", "+Reconnaissance de la qualité de travailleur handicapé", "+Essai encadré pendant l’arrêt", "Prolongation de l’arrêt", "Licenciement pour inaptitude d’emblée")))

# --- variantes 2026-12 ---
C(Carte("hst-v-asthme", "182-01", "maladies", "Origine professionnelle", "single", 6,
    "Asthme qui s’améliore pendant les congés et récidive à la reprise. Évoquer ?",
    ["Asthme professionnel"],
    ["Travail", "Rythme", "Exposition"],
    "Rythme congés-travail",
    "Interrogatoire orientant vers une origine professionnelle : cursus laboris (postes successifs, expositions), rythme des symptômes (amélioration en congés, aggravation au travail), collègues atteints. Exemples : asthme (boulangers, coiffeurs, isocyanates), mésothéliome (amiante), surdité (bruit), TMS.",
    CIMT, saisie=unique("+Asthme professionnel", "Asthme allergique aux acariens", "Reflux gastro-œsophagien", "Bronchite chronique")))
C(Carte("hst-v-amiante", "182-01", "etiologies", "Exposition et maladie professionnelle", "single", 6,
    "Mésothéliome pleural : exposition professionnelle à rechercher ?",
    ["Amiante"],
    ["Fibres", "Flocage", "Bâtiment"],
    "Tableau 30",
    "Expositions professionnelles classiques : amiante (mésothéliome, cancer bronchique, plaques pleurales, asbestose), silice (silicose), poussières de bois (adénocarcinome de l’ethmoïde), benzène (leucémies), bruit (surdité), vibrations, gestes répétitifs (TMS).",
    INRS, saisie=unique("+Amiante", "Silice", "Benzène", "Bois")))
C(Carte("hst-v-reprise", "182-02", "sante-publique", "Visites de pré-reprise et de reprise", "truefalse", 6,
    "Reprise du travail avec le médecin du travail : vrai ou faux ?",
    ["Pré-reprise pendant, reprise après 60 jours"],
    ["Arrêt", "Durée", "Demande"],
    "Deux visites",
    "Visite de pré-reprise : pendant un arrêt de plus de 30 jours, à la demande du salarié, du médecin traitant, du médecin conseil ou du médecin du travail, pour préparer le retour (aménagements). Visite de reprise : après un arrêt de plus de 60 jours pour maladie non professionnelle, 30 jours pour accident du travail, après congé maternité, maladie professionnelle.",
    LEGI, saisie=vrai_faux("V La visite de pré-reprise a lieu pendant l’arrêt | La visite de pré-reprise a lieu après la reprise",
                           "V Une visite de reprise suit un arrêt maladie de plus de 60 jours | Une visite de reprise suit un arrêt maladie de plus de 8 jours",
                           "F La pré-reprise se demande par l’employeur | La pré-reprise se demande par le salarié ou un médecin")))
C(Carte("hst-v-tpt", "182-04", "sante-publique", "Maintien dans l’emploi", "single", 6,
    "Après un long arrêt, reprise à horaires réduits pour raison médicale ?",
    ["Temps partiel thérapeutique"],
    ["Progressif", "Indemnités", "Prescription"],
    "Maintien dans l’emploi",
    "Maintien dans l’emploi : visite de pré-reprise, aménagement de poste, temps partiel thérapeutique, reclassement, reconnaissance de la qualité de travailleur handicapé (RQTH), essai encadré, cellule de prévention de la désinsertion professionnelle.",
    CIMT, saisie=unique("+Temps partiel thérapeutique", "Licenciement", "Invalidité", "Congé sans solde")))
C(Carte("hst-w-tableau", "182-01", "sante-publique", "Pathologies professionnelles", "single", 6,
    "Reconnaissance d’une maladie professionnelle : document de référence ?",
    ["Tableaux du régime général"],
    ["Sécurité sociale", "Présomption", "Délai de prise en charge"],
    "Système de présomption",
    "Maladie professionnelle : présomption d’origine si elle figure dans un tableau (désignation, délai de prise en charge, liste des travaux). Hors tableau : comité régional (CRRMP). Déclaration par le salarié avec un certificat médical initial.",
    INRS, saisie=unique("+Tableaux du régime général", "Dossier médical partagé", "Fiche d’aptitude", "Liste des affections de longue durée")))
C(Carte("hst-w-orient", "182-01", "sante-publique", "Pathologies professionnelles", "single", 6,
    "Symptômes améliorés le week-end et en congés : évoquer ?",
    ["Origine professionnelle"],
    ["Rythme", "Travail", "Exposition"],
    "Chronologie",
    "Indices d’une origine professionnelle : rythme des symptômes avec le travail (amélioration en congés, récidive à la reprise), collègues atteints, exposition connue (amiante, solvants, bruit, postures). Interroger sur le curriculum laboris complet.",
    CIMT, saisie=unique("+Origine professionnelle", "Trouble anxieux", "Allergie saisonnière", "Infection récidivante")))
C(Carte("hst-w-preprise", "182-02", "methodologie", "Reprise du travail", "single", 6,
    "Arrêt de plus de 30 jours : visite pour préparer le retour pendant l’arrêt ?",
    ["Visite de pré-reprise"],
    ["Anticiper", "Pendant l’arrêt", "Aménagements"],
    "Avant la reprise",
    "Visite de pré-reprise : possible pendant un arrêt de plus de 30 jours, à l’initiative du salarié, du médecin traitant, du médecin conseil ou du médecin du travail, pour préparer le retour (aménagements, reclassement). Visite de reprise : dans les 8 jours suivant la reprise.",
    LEGI, saisie=unique("+Visite de pré-reprise", "Visite d’embauche", "Visite de reprise", "Visite de fin")))
C(Carte("hst-w-reprise", "182-02", "seuils", "Reprise du travail", "single", 6,
    "Visite de reprise : délai après la reprise effective ?",
    ["8 jours"],
    ["Médecin du travail", "Retour", "Obligation"],
    "Délai réglementaire",
    "Visite de reprise obligatoire : après congé maternité, maladie professionnelle, accident du travail ≥ 30 jours, maladie ou accident non professionnel ≥ 60 jours ; organisée par l’employeur dans les 8 jours suivant la reprise.",
    LEGI, saisie=unique("+8 jours", "1 mois", "3 mois", "Jour 1")))
C(Carte("hst-w-maintien", "182-04", "prises-en-charge", "Maintien dans l’emploi", "single", 6,
    "Mesure favorisant le maintien dans l’emploi d’un salarié malade ?",
    ["Aménagement du poste"],
    ["Ergonomie", "Médecin du travail", "Adapter"],
    "Adapter le travail",
    "Maintien dans l’emploi : aménagement du poste ou des horaires, temps partiel thérapeutique, reconnaissance de la qualité de travailleur handicapé (RQTH), formation, reclassement ; cellule de prévention de la désinsertion professionnelle.",
    CIMT, saisie=unique("+Aménagement du poste", "Licenciement", "Prolongation de l’arrêt", "Retraite anticipée dès le diagnostic de maladie chronique")))
C(Carte("hst-w-at", "182-03", "sante-publique", "Accident du travail", "single", 6,
    "Accident du travail : avantage financier pour le salarié ?",
    ["Soins pris en charge à 100 %"],
    ["Tiers payant", "Indemnités", "Sécurité sociale"],
    "Couverture des frais",
    "AT/MP : soins pris en charge à 100 % (tarif sécurité sociale) avec tiers payant, indemnités journalières majorées, protection contre le licenciement pendant l’arrêt, rente ou capital en cas d’incapacité permanente.",
    INRS, saisie=unique("+Soins pris en charge à 100 %", "Trois jours de carence", "Indemnités journalières réduites de moitié", "Remboursement au taux habituel de l’assurance maladie")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("hst-x-cu1", "182-01", "sante-publique", "Recherche d’une origine professionnelle", "multi", 5,
    "Recherche d’une origine professionnelle : éléments du cursus laboris ?",
    ["Tous les postes occupés", "Postes anciens", "Tâches réellement effectuées", "Fiches de données de sécurité"],
    ["Carrière", "Produits", "Description"],
    "Interrogatoire",
    "Cursus laboris : tous les postes occupés, même anciens, avec les tâches réelles (pas seulement l’intitulé du poste), les produits manipulés (fiches de données de sécurité), les protections, et le rythme des symptômes avec le travail (amélioration en congés).",
    INRS, saisie=multiple("+Tous les postes occupés", "+Postes anciens", "Tâches théoriques du contrat", "+Fiches de données de sécurité", "Nombre d’enfants à charge", "Intitulé du poste actuel")))
C(Carte("hst-x-cu2", "182-01", "sante-publique", "Recherche d’une origine professionnelle", "truefalse", 5,
    "Origine professionnelle d’une maladie : vrai ou faux ?",
    ["Vrai"],
    ["Métier", "Médecin du travail", "Accord"],
    "Démarche",
    "Toute pathologie doit faire poser la question du métier. Le médecin traitant peut contacter le médecin du travail avec l’accord du patient ; les arguments d’imputabilité sont l’exposition, le délai et le rythme des symptômes avec le travail.",
    INRS, saisie=vrai_faux("V Le médecin du travail est contacté avec l’accord du patient | Le médecin du travail est contacté sans informer le patient",
                         "V Les postes anciens sont recherchés | Le poste actuel suffit à l’enquête",
                         "V Le rythme des symptômes avec le travail est un argument | Le rythme des symptômes est sans intérêt")))
C(Carte("hst-x-ex1", "182-01", "etiologies", "Expositions professionnelles", "match", 5,
    "Associe chaque exposition professionnelle à sa maladie.",
    ["Bruit : surdité de perception"],
    ["Industrie", "Agent", "Organe"],
    "Couples classiques",
    "Expositions classiques : bruit → surdité de perception bilatérale symétrique ; amines aromatiques → cancer de vessie ; farines → asthme du boulanger ; poussières de bois → adénocarcinome de l’ethmoïde ; benzène → leucémie ; silice → silicose ; amiante → mésothéliome et cancer bronchique.",
    INRS, saisie=appariement(("Bruit", "Surdité de perception bilatérale"), ("Amines aromatiques", "Cancer de vessie"), ("Farines", "Asthme du boulanger"), ("Poussières de bois", "Adénocarcinome de l’ethmoïde"))))
C(Carte("hst-x-ex2", "182-01", "etiologies", "Expositions professionnelles", "single", 5,
    "Cancers liés à l’amiante : latence habituelle après l’exposition ?",
    ["30 à 40 ans"],
    ["Délai", "Mésothéliome", "Retraite"],
    "Latence",
    "Les cancers de l’amiante (mésothéliome, cancer bronchopulmonaire) surviennent avec une latence de 30 à 40 ans : l’exposition est souvent ancienne, d’où la nécessité de rechercher tous les postes, même anciens, y compris chez le retraité.",
    INRS, saisie=unique("+30 à 40 ans", "6 mois", "2 à 3 ans", "5 ans")))
C(Carte("hst-x-ex3", "182-01", "etiologies", "Expositions professionnelles", "single", 5,
    "Surdité liée au bruit professionnel : caractéristiques audiométriques ?",
    ["Perception, bilatérale, symétrique"],
    ["Cochlée", "4 000 Hz", "Audiogramme"],
    "Audiométrie",
    "La surdité professionnelle par le bruit est une surdité de perception bilatérale et symétrique, débutant par une encoche sur les fréquences aiguës (autour de 4 000 Hz), irréversible.",
    INRS, saisie=unique("+Perception, bilatérale, symétrique", "Transmission unilatérale", "Mixte asymétrique", "Transmission bilatérale")))
C(Carte("hst-x-mp1", "182-01", "sante-publique", "Maladie professionnelle", "order", 5,
    "Ordonne la démarche de déclaration d’une maladie professionnelle.",
    ["Certificat médical initial"],
    ["Médecin", "Salarié", "Caisse"],
    "Procédure",
    "Maladie professionnelle : le médecin rédige un certificat médical initial ; la déclaration est faite par le salarié auprès de sa caisse d’assurance maladie ; la caisse instruit, avec présomption d’origine si la maladie figure dans un tableau et que ses conditions sont remplies.",
    LEGI, saisie=ordre("Certificat médical initial", "Déclaration par le salarié", "Instruction par la caisse")))
C(Carte("hst-x-mp2", "182-01", "sante-publique", "Maladie professionnelle", "multi", 5,
    "Tableau de maladie professionnelle : conditions à remplir pour la présomption d’origine ?",
    ["Désignation de la maladie", "Délai de prise en charge", "Liste des travaux"],
    ["Colonnes", "Temps", "Exposition"],
    "Présomption d’origine",
    "Un tableau de maladie professionnelle comporte la désignation de la maladie, le délai de prise en charge (temps maximal entre la fin de l’exposition et la constatation) et la liste des travaux. Si toutes les conditions sont remplies, l’origine professionnelle est présumée ; sinon recours au comité régional (CRRMP).",
    LEGI, saisie=multiple("+Désignation de la maladie", "+Délai de prise en charge", "+Liste des travaux", "Avis de l’employeur", "Ancienneté de 10 ans dans l’entreprise")))
C(Carte("hst-x-mp3", "182-01", "sante-publique", "Maladie professionnelle", "single", 6,
    "Maladie hors tableau, taux d’incapacité ≥ 25 % : instance de reconnaissance ?",
    ["Comité régional (CRRMP)"],
    ["Système complémentaire", "Expertise", "Région"],
    "Hors tableau",
    "Système complémentaire : une maladie ne remplissant pas toutes les conditions d’un tableau, ou hors tableau avec incapacité permanente d’au moins 25 % ou décès, peut être reconnue après avis du comité régional de reconnaissance des maladies professionnelles (CRRMP).",
    LEGI, saisie=unique("+Comité régional (CRRMP)", "Médecin du travail", "Inspection du travail", "Ordre des médecins")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("hst-u-sp1", "182-01", "etiologies", "Surdité professionnelle", "single", 5,
    "Audiogramme d’un ouvrier exposé au bruit : aspect débutant typique ?",
    ["Encoche à 4 000 Hz"],
    ["Fréquences aiguës", "Bruit", "Tableau"],
    "Surdité",
    "La surdité professionnelle par le bruit est une surdité de perception bilatérale débutant par une encoche sur les fréquences aiguës (4 000 Hz) ; toute pathologie doit faire poser la question du métier (tâches réelles, pas seulement l’intitulé du poste) ; reconnaissance par tableau ou hors tableau avec incapacité permanente d’au moins 25 %.",
    INRS, saisie=unique("+Encoche à 4 000 Hz", "Atteinte des fréquences graves", "Surdité de transmission", "Courbe plate unilatérale")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("hst-s-me1", "182-04", "sante-publique", "Prévention de la désinsertion", "single", 6,
    "Service de santé au travail : structure dédiée au risque de perte d’emploi ?",
    ["Cellule de prévention de la désinsertion"],
    ["SPST", "Arrêt long", "Repérage"],
    "Dispositifs",
    "Maintien dans l’emploi : visite de préreprise pendant l’arrêt, aménagement de poste, temps partiel thérapeutique, convention de rééducation professionnelle en entreprise pendant l’arrêt, reconnaissance de travailleur handicapé, cellule de prévention de la désinsertion professionnelle du SPST, invalidité de catégorie 1 compatible avec un travail.",
    CIMT, saisie=unique("+Cellule de prévention de la désinsertion", "Inspection du travail", "Conseil de prud’hommes", "Comité social et économique")))
C(Carte("hst-s-me2", "182-04", "sante-publique", "Visite de préreprise", "single", 5,
    "Salarié en arrêt long : visite pour anticiper le retour au travail ?",
    ["Visite de préreprise"],
    ["Médecin du travail", "Anticipation", "Arrêt"],
    "Dispositifs",
    "La visite de préreprise, pendant l’arrêt de travail, permet au médecin du travail de préparer le retour (aménagement de poste, formation, temps partiel thérapeutique).",
    LEGI, saisie=unique("+Visite de préreprise", "Visite d’embauche", "Contre-visite", "Expertise judiciaire")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("hst-b-rep2", "182-02", "sante-publique", "Reprise après maladie professionnelle", "single", 4,
    "Maladie professionnelle : visite de reprise selon la durée d’arrêt ?",
    ["Sans condition de jours"],
    ["Code du travail", "Reprise"],
    "Règle",
    "Après une maladie professionnelle, la visite de reprise est obligatoire quelle que soit la durée de l’arrêt.",
    LEGI, saisie=unique("+Sans condition de jours", "Si arrêt ≥ 30 jours", "Si arrêt ≥ 60 jours", "Sur demande du salarié")))
C(Carte("hst-b-rep3", "182-02", "sante-publique", "Rendez-vous de liaison", "single", 5,
    "Rendez-vous de liaison : rôle ?",
    ["Informer le salarié pendant l’arrêt"],
    ["Employeur", "Loi 2021"],
    "Dispositif",
    "Le rendez-vous de liaison (loi du 2 août 2021), facultatif, réunit pendant l’arrêt le salarié et l’employeur, avec le service de prévention, pour l’informer des mesures de préreprise et d’aménagement.",
    CIMT, saisie=unique("+Informer le salarié pendant l’arrêt", "Contrôler la réalité de l’arrêt", "Déclarer l’inaptitude", "Remplacer la visite de reprise")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("hst-o-at1", "182-03", "sante-publique", "Inaptitude après AT-MP", "truefalse", 4,
    "Inaptitude d’origine professionnelle : vrai ou faux ?",
    ["Évaluer"],
    ["Licenciement", "Reclassement"],
    "Maintien",
    "Après AT-MP : obligation de reclassement après avis du CSE ; indemnité temporaire d’inaptitude versée par l’Assurance maladie pendant au plus un mois ; licenciement seulement si reclassement impossible ou refusé, avec indemnité spéciale (doublée) et indemnité compensatrice de préavis. Le temps de l’arrêt AT-MP compte pour l’ancienneté.",
    LEGI, saisie=vrai_faux("V Reclassement après avis du CSE | Reclassement sans consultation du CSE", "V Arrêt compté pour l’ancienneté | Arrêt exclu de l’ancienneté", "V Indemnité de licenciement doublée | Indemnité de licenciement réduite")))
C(Carte("hst-o-at2", "182-03", "seuils", "Indemnité temporaire d’inaptitude", "unique", 4,
    "Indemnité temporaire d’inaptitude : durée maximale ?",
    ["Un mois"],
    ["Assurance maladie", "AT-MP"],
    "ITI",
    "L’indemnité temporaire d’inaptitude est versée par l’Assurance maladie au salarié déclaré inapte après AT-MP, pendant au plus un mois, le temps que l’employeur reclasse ou licencie.",
    LEGI, saisie=unique("+Un mois", "Une semaine", "Six mois", "Trois ans")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("hst-p-emp1", "182-04", "sante-publique", "Outils du maintien dans l’emploi", "match", 4,
    "Outil et acteur qui le met en œuvre : appariez.",
    ["Appariement"],
    ["Arrêt maladie", "Retour"],
    "Acteurs",
    "Visite de préreprise : permet au médecin du travail de préparer le retour pendant l’arrêt. Temps partiel thérapeutique : prescrit par le médecin traitant, accord du médecin-conseil. Aménagement de poste : proposé par le médecin du travail. Convention de rééducation professionnelle en entreprise pendant l’arrêt. Invalidité de catégorie 1 compatible avec un travail.",
    CIMT, saisie=appariement(("Visite de préreprise", "Médecin du travail"), ("Temps partiel thérapeutique", "Médecin traitant"), ("Accord du temps partiel", "Médecin-conseil"))))
C(Carte("hst-p-emp2", "182-04", "sante-publique", "Invalidité catégorie 1", "unique", 4,
    "Invalidité de catégorie 1 : activité professionnelle ?",
    ["Compatible avec un travail"],
    ["Travail", "Pension"],
    "Protection sociale",
    "L’invalidité de catégorie 1 correspond à un invalide capable d’exercer une activité rémunérée : elle est compatible avec un travail (souvent à temps partiel).",
    LEGI, saisie=unique("+Compatible avec un travail", "Incompatible avec un travail", "Réservée aux plus de 62 ans", "Assistance d’une tierce personne")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("hst-b3-crp1", "182-04", "sante-publique", "Maintien dans l’emploi : CRPE", "unique", 3,
    "Arrêt de travail long : dispositif de remise au travail en entreprise pendant l’arrêt ?",
    ["Convention de rééducation professionnelle"],
    ["Arrêt", "Reprise"],
    "Dispositif",
    "Maintien dans l’emploi : visite de préreprise, aménagement du poste, temps partiel thérapeutique, reclassement ; convention de rééducation professionnelle en entreprise (CRPE) pendant l’arrêt avec indemnités journalières complémentaires ; reconnaissance de la qualité de travailleur handicapé (obligation d’emploi, aides de l’Agefiph) ; invalidité de catégorie 1 compatible avec une activité.",
    CIMT, saisie=unique("+Convention de rééducation professionnelle", "Congé sabbatique", "Rupture conventionnelle", "Mise à pied conservatoire décidée par l’employeur")))
C(Carte("hst-b3-rqth1", "182-04", "sante-publique", "RQTH : intérêts", "multiple", 2,
    "Reconnaissance de la qualité de travailleur handicapé : intérêts ?",
    ["Aides de l’Agefiph", "Obligation d’emploi de l’employeur"],
    ["Handicap", "Travail"],
    "Statut",
    "RQTH (attribuée par la MDPH) : accès à l’obligation d’emploi des travailleurs handicapés (6 %), aides financières de l’Agefiph (aménagement de poste), accompagnement spécialisé (Cap emploi) ; outil du maintien dans l’emploi avec la visite de préreprise et le temps partiel thérapeutique.",
    LEGI, saisie=multiple("+Aides de l’Agefiph", "+Obligation d’emploi de l’employeur", "Exonération d’impôt sur le revenu", "Retraite anticipée automatique")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("hst-r3-pre1", "182-01", "sante-publique", "Tableau de maladie professionnelle", "unique", 2,
    "Maladie inscrite à un tableau, conditions remplies : preuve à apporter par le salarié ?",
    ["Aucune (présomption d’origine)"],
    ["Travail", "Reconnaissance"],
    "Preuve",
    "Maladie professionnelle : maladie inscrite à un tableau dont les conditions sont remplies (délai de prise en charge, durée d’exposition, liste des travaux) : présomption d’origine, le salarié n’a pas à prouver le lien ; sinon CRRMP (hors tableau avec incapacité permanente d’au moins 25 % ou décès) ; toute pathologie doit faire poser la question du métier, pas seulement l’intitulé du poste.",
    CIMT, saisie=unique("+Aucune (présomption d’origine)", "Le lien direct avec le travail", "L’absence d’autre cause", "Une expertise judiciaire")))

# --- questions nouvelles v69 ---
C(Carte("v69-182-01", "182-02", "seuils", "Après l’avis d’inaptitude", "unique", 6,
    "Salarié déclaré inapte : combien de temps l’employeur a-t-il avant de reprendre le salaire ?",
    ["1 mois"],
    ["Reclasser ou licencier", "Médecin du travail"],
    "Délai légal",
    "À défaut de reclassement ou de licenciement dans le mois suivant l’avis d’inaptitude, l’employeur doit reprendre le versement du salaire.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+1 mois", "1 semaine", "6 mois", "1 an")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-182-01", "182-02", "sante-publique", "Reprise du travail", "unique", 5,
    "Temps partiel thérapeutique : qui le prescrit ?",
    ["Médecin traitant"],
    ["Accord de la caisse et de l’employeur", "Avis du médecin du travail"],
    "Acteur",
    "Prescrit par le médecin traitant, validé par la caisse, organisé avec employeur et médecin du travail.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Médecin traitant", "Employeur", "Inspecteur du travail", "Pharmacien")))
C(Carte("v70-182-02", "182-02", "sante-publique", "Reprise du travail", "unique", 5,
    "Visite de pré-reprise : à partir de quelle durée d’arrêt ?",
    ["30 jours"],
    ["Pendant l’arrêt", "À l’initiative du salarié ou du médecin"],
    "Repère",
    "Possible dès 30 jours d’arrêt, demandée par le salarié, le médecin traitant, le médecin-conseil.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+30 jours", "7 jours", "10 jours", "6 mois")))
C(Carte("v70-182-03", "182-02", "sante-publique", "Reprise du travail", "unique", 5,
    "Qui peut déclarer un salarié inapte à son poste ?",
    ["Médecin du travail"],
    ["Étude de poste", "Échange avec l’employeur"],
    "Acteur",
    "Seul le médecin du travail prononce l’inaptitude, après étude de poste et échange.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Médecin du travail", "Médecin traitant", "Employeur", "Médecin-conseil")))
C(Carte("v70-182-04", "182-02", "sante-publique", "Reprise du travail", "unique", 5,
    "RQTH : que signifie ce sigle ?",
    ["Qualité de travailleur handicapé"],
    ["MDPH", "Aides de l’Agefiph"],
    "Santé publique",
    "La RQTH, délivrée par la MDPH, ouvre aménagement de poste et obligation d’emploi de 6 %.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Qualité de travailleur handicapé", "Retraite anticipée", "Rente d’invalidité", "Quotité de travail hebdomadaire")))
C(Carte("v70-182-05", "182-03", "sante-publique", "Maintien dans l’emploi", "unique", 5,
    "Salarié en arrêt pour accident du travail : peut-il être licencié ?",
    ["Non, sauf faute grave"],
    ["Suspension du contrat", "Protection"],
    "Principe",
    "Licenciement nul sauf faute grave ou impossibilité étrangère à l’accident.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Non, sauf faute grave", "Non, jamais même après faute", "Oui, après 1 mois", "Oui, avec préavis")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-182-06", "182-02", "prises-en-charge", "Santé au travail", "unique", 4,
    "Après un congé maternité : quelle visite est obligatoire ?",
    ["Visite de reprise"],
    ["Médecin du travail", "Sous 8 jours"],
    "Repère",
    "Reprise obligatoire : maternité, maladie professionnelle, AT ≥ 30 jours, maladie > 60 jours.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Visite de reprise", "Visite d’embauche", "Contre-visite", "Expertise")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-182-07", "182-01", "etiologies", "Dermatose professionnelle", "unique", 5,
    "Eczéma des mains chez un maçon : quel métal du ciment ?",
    ["Chrome"],
    ["Tests épicutanés", "Tableau de maladies professionnelles"],
    "Étiologie",
    "Les chromates du ciment sont un allergène de contact majeur.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Chrome", "Plomb", "Fer", "Aluminium")))
C(Carte("v70-182-08", "182-01", "signes", "Saturnisme", "unique", 6,
    "Liseré bleu-gris des gencives chez un ouvrier : quelle intoxication ?",
    ["Plomb"],
    ["Coliques", "Anémie microcytaire"],
    "Sémiologie",
    "Le liseré de Burton signe une exposition ancienne ; doser la plombémie.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Plomb", "Mercure", "Arsenic", "Cadmium")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-182-09", "182-03", "sante-publique", "Accident du travail", "unique", 7,
    "Inaptitude après accident du travail : quelle indemnité de licenciement ?",
    ["Doublée"],
    ["Indemnité spéciale", "Reclassement impossible"],
    "Santé publique",
    "Au moins deux fois l’indemnité légale.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Doublée", "Supprimée", "Divisée par deux", "Triplée")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-182-10", "182-04", "methodologie", "Maintien dans l’emploi", "unique", 7,
    "Travailleur handicapé : quelle commission accorde ce statut ?",
    ["CDAPH"],
    ["Siège à la MDPH", "Dossier et certificat"],
    "Acteur",
    "Elle ouvre l’accès à Cap emploi et aux aides de l’Agefiph.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 182", "https://www.chu-rouen.fr/cismef"), saisie=unique("+CDAPH", "Médecin conseil", "CSE", "Conseil de prud’hommes")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-182-11", "182-01", "etiologies", "Maladies professionnelles", "unique", 7,
    "Boulanger, rhinite puis sifflements au pétrin : quel allergène ?",
    ["Farine de blé"],
    ["Première cause d’asthme professionnel", "IgE spécifiques"],
    "Étiologie",
    "Alpha-amylase ajoutée : autre allergène.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Farine de blé", "Levure sèche seule", "Sucre glace", "Beurre")))
C(Carte("v70-182-12", "182-02", "sante-publique", "Retour au travail", "unique", 7,
    "Invalidité de la Sécurité sociale : combien de catégories ?",
    ["3"],
    ["Capacité réduite d’au moins deux tiers", "Avant la retraite"],
    "Nombre",
    "3e : aide d’une tierce personne.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+3", "2", "5", "8")))
C(Carte("v70-182-13", "182-02", "sante-publique", "Retour au travail", "unique", 7,
    "Salarié inapte sans poste adapté : quelle issue du contrat ?",
    ["Licenciement pour inaptitude"],
    ["Après recherche de reclassement", "Indemnités"],
    "Santé publique",
    "Doublées si origine professionnelle.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Licenciement pour inaptitude", "Démission forcée", "Mise à la retraite d’office", "Mutation internationale")))
C(Carte("v70-182-14", "182-02", "sante-publique", "Retour au travail", "unique", 7,
    "Arrêt maladie : durée maximale des indemnités journalières pour une ALD ?",
    ["3 ans"],
    ["De date à date", "Puis reprise ou invalidité"],
    "Repère",
    "Hors ALD : 360 jours sur trois ans.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+3 ans", "6 mois", "1 an", "10 ans")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-182-15", "182-03", "sante-publique", "Accident du travail", "unique", 7,
    "Essai d’un poste pendant l’arrêt de travail : quelle durée maximale ?",
    ["14 jours"],
    ["Indemnités maintenues", "Renouvelable une fois"],
    "Repère",
    "Essai encadré.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+14 jours", "3 mois", "2 mois", "45 jours")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-182-16", "182-02", "sante-publique", "Reprise du travail", "unique", 7,
    "Essai encadré pendant l’arrêt de travail : quel est son but ?",
    ["Tester sa capacité à reprendre"],
    ["14 jours", "Indemnités maintenues"],
    "Santé publique",
    "Accord de la caisse nécessaire.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Tester sa capacité à reprendre", "Contrôler l’arrêt", "Remplacer un collègue", "Allonger les congés")))
C(Carte("v71-182-01", "182-03", "sante-publique", "Prise en charge", "unique", 3,
    "Entorse au travail : quelle part des soins l’assurance maladie rembourse-t-elle ?",
    ["100 %"],
    ["Tiers payant", "Tarif de base"],
    "Part",
    "Le salarié n’avance rien. Les dépassements d’honoraires ne sont pas couverts.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+100 %", "65 %", "70 %", "30 %")))
C(Carte("v71-182-02", "182-03", "sante-publique", "Licenciement", "unique", 5,
    "Contrat suspendu après un accident du travail : quel motif de licenciement reste valable ?",
    ["Faute grave"],
    ["Contrat suspendu", "Protection"],
    "Motif",
    "Le seul autre motif est l’impossibilité de maintenir le contrat, étrangère à l’accident.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Faute grave", "Absence prolongée", "Baisse d’activité temporaire", "Âge")))
C(Carte("v71-182-03", "182-03", "sante-publique", "Reprise à l’essai", "unique", 7,
    "Tester son poste sans rompre l’arrêt de travail : pour combien de jours ?",
    ["14 jours"],
    ["Essai encadré", "Renouvelable dans la limite de 28"],
    "Durée",
    "Le salarié garde ses indemnités. La demande passe par l’assurance maladie.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+14 jours", "2 jours", "60 jours", "90 jours")))
C(Carte("v71-182-04", "182-01", "etiologies", "Boulanger qui siffle", "unique", 3,
    "Quel allergène donne l’asthme du boulanger ?",
    ["Farine de blé"],
    ["Rhinite d’abord", "Au pétrin"],
    "Allergène",
    "L’alpha-amylase ajoutée à la pâte peut aussi sensibiliser.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Farine de blé", "Levure chimique", "Sucre", "Sel")))
C(Carte("v71-182-05", "182-01", "etiologies", "Ciment et peau", "unique", 5,
    "Quel métal contenu dans le ciment provoque un eczéma ?",
    ["Chrome"],
    ["Maçon", "Patch-test positif"],
    "Métal",
    "Le sulfate ferreux ajouté au ciment en diminue le risque.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Chrome", "Fer", "Aluminium", "Zinc")))
C(Carte("v71-182-06", "182-01", "etiologies", "Gencives bleutées", "unique", 6,
    "Quelle intoxication professionnelle donne coliques, anémie et liseré de Burton ?",
    ["Plomb"],
    ["Batteries, vieilles peintures", "Coliques, anémie"],
    "Métal",
    "La plombémie confirme ; le saturnisme de l’enfant se déclare.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Plomb", "Mercure", "Cadmium", "Arsenic")))
C(Carte("v71-182-07", "182-01", "sante-publique", "Hors tableau", "unique", 7,
    "Quelle instance examine une maladie du travail absente des tableaux ?",
    ["Comité régional (CRRMP)"],
    ["Incapacité d’au moins 25 %", "Lien direct et essentiel"],
    "Instance",
    "Il est aussi saisi quand une condition du tableau manque.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Comité régional (CRRMP)", "Conseil des prud’hommes", "Ordre des médecins", "Haute Autorité")))
C(Carte("v71-182-08", "182-01", "sante-publique", "Fibre et décennies", "unique", 4,
    "Combien d’années séparent l’exposition à l’amiante et le mésothéliome ?",
    ["30 à 40 ans"],
    ["Interrogatoire de toute la carrière", "Interdite en 1997"],
    "Durée",
    "Des cas continueront donc d’apparaître pendant des décennies.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+30 à 40 ans", "1 à 2 ans", "3 à 5 ans", "80 à 90 ans")))
C(Carte("v71-182-09", "182-01", "signes", "Mieux le week-end", "unique", 2,
    "Quelle amélioration oriente vers un asthme lié au travail ?",
    ["Pendant les congés"],
    ["Rechute à la reprise", "DEP répétés"],
    "Moment",
    "On compare le DEP les jours travaillés et les jours chômés.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Pendant les congés", "Pendant l’hiver", "Après le repas", "Pendant la nuit")))
C(Carte("v71-182-10", "182-01", "imagerie", "Oreille et bruit", "unique", 5,
    "Sur quelle fréquence commence la surdité due au bruit ?",
    ["4 000 Hz"],
    ["Encoche", "Des deux côtés"],
    "Fréquence",
    "Elle cesse de s’aggraver quand l’exposition s’arrête.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+4 000 Hz", "250 Hz", "500 Hz", "1 000 Hz")))
C(Carte("v71-182-11", "182-01", "sante-publique", "Preuve inutile", "unique", 5,
    "Que doit prouver le salarié dont la maladie remplit un tableau ?",
    ["Aucune preuve"],
    ["Présomption d’origine", "Trois conditions"],
    "Charge",
    "La faute inexcusable de l’employeur est un autre recours.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Aucune preuve", "La faute de l’employeur", "Le lien de causalité", "La durée de l’arrêt")))
C(Carte("v71-182-12", "182-03", "sante-publique", "Reclasser ou licencier", "unique", 7,
    "Inaptitude : au bout de quel délai l’employeur reprend-il le salaire ?",
    ["Un mois"],
    ["Sans reclassement ni licenciement", "Court dès l’avis d’inaptitude"],
    "Délai",
    "Ce délai laisse chercher un poste compatible.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Un mois", "Une semaine", "Trois mois", "Six mois")))
C(Carte("v71-182-13", "182-01", "maladies", "Mieux en vacances", "unique", 2,
    "Boulanger qui siffle au pétrin et respire l’été : quel diagnostic ?",
    ["Asthme professionnel"],
    ["Farine", "DEP répété au travail"],
    "Diagnostic",
    "Tableau 66 du régime général.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Asthme professionnel", "BPCO tabagique", "Bronchiolite", "Silicose")))
C(Carte("v71-182-14", "182-01", "etiologies", "Trente ans après", "unique", 2,
    "Plaques pleurales : quelle exposition ancienne chercher ?",
    ["Amiante"],
    ["Tableaux 30 et 30 bis", "Latence de 30 à 40 ans"],
    "Exposition",
    "Calorifugeurs et ouvriers des chantiers navals sont concernés.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Amiante", "Silice", "Plomb", "Benzène")))
C(Carte("v71-182-15", "182-01", "sante-publique", "Trois colonnes", "unique", 2,
    "Désignation, délai, liste des travaux : quel document ?",
    ["Tableaux de maladies professionnelles"],
    ["Annexe du Code de la Sécurité sociale", "Numérotés"],
    "Document",
    "Hors de ces critères, un comité régional peut statuer.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Tableaux de maladies professionnelles", "Document unique de l’employeur", "Certificat médical initial", "Fiche d’aptitude")))
C(Carte("v71-182-16", "182-01", "signes", "Une surdité qui ressemble des deux côtés", "unique", 3,
    "Trente ans de presse à emboutir : quelle surdité à l’audiogramme ?",
    ["Perception, bilatérale, symétrique"],
    ["Encoche à 4 000 Hz", "Tableau 42"],
    "Surdité",
    "L’encoche à 4 000 Hz est le premier signe.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Perception, bilatérale, symétrique", "Transmission, unilatérale, fluctuante", "Mixte, à prédominance gauche", "Perception, brutale, unilatérale")))
C(Carte("v71-182-17", "182-01", "signes", "Un calendrier révélateur", "unique", 2,
    "Quel rythme des symptômes fait penser à une affection liée au poste ?",
    ["Pendant les congés"],
    ["Reprise le lundi", "Collègues touchés"],
    "Moment de l’amélioration",
    "Au début, un week-end suffit ; plus tard, il faut des semaines.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Pendant les congés", "Pendant la nuit de travail", "Pendant les pauses du matin", "Pendant les règles")))
C(Carte("v71-182-18", "182-01", "sante-publique", "Rien à prouver", "unique", 3,
    "Conditions du tableau réunies : quelle démonstration demander au salarié ?",
    ["Aucune (présomption d’origine)"],
    ["Délai et travaux respectés", "Certificat médical initial"],
    "Preuve",
    "Hors tableau, il faut prouver le lien.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Aucune (présomption d’origine)", "Une expertise toxicologique", "Le témoignage de deux collègues", "La faute de l’employeur")))
C(Carte("v71-182-19", "182-02", "seuils", "Le retour au poste", "unique", 2,
    "Arrêt pour grippe compliquée ou dépression : au-delà de combien de jours une visite de reprise ?",
    ["60"],
    ["Accident du travail : 30", "Dans les huit jours"],
    "Durée",
    "Après un accident du travail, le seuil est plus court.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+60", "15", "30", "90")))
C(Carte("v71-182-20", "182-02", "sante-publique", "Même un seul jour", "unique", 3,
    "Tableau professionnel reconnu, arrêt bref : quand la visite de reprise s’impose-t-elle ?",
    ["Quelle que soit la durée"],
    ["Lien avec le poste", "Médecin du travail"],
    "Condition",
    "Le poste lui-même peut être en cause.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Quelle que soit la durée", "Au-delà de 30 jours", "Au-delà de 60 jours", "Sur demande de l’employeur")))
C(Carte("v71-182-21", "182-02", "sante-publique", "Un délai pour décider", "unique", 2,
    "Inaptitude prononcée, ni poste ni licenciement : quand le salaire est-il de nouveau versé ?",
    ["Après 1 mois"],
    ["Recherche de reclassement", "Code du travail"],
    "Délai",
    "L’employeur doit chercher un reclassement.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Après 1 mois", "Après 1 semaine", "Après 6 mois", "Après 1 an")))
C(Carte("v71-182-22", "182-02", "sante-publique", "Qui signe l’ordonnance", "unique", 1,
    "Reprise à mi-temps pour raison de santé : quel professionnel rédige la prescription ?",
    ["Médecin traitant"],
    ["Accord de l’employeur", "Indemnités maintenues"],
    "Professionnel",
    "L’employeur donne son accord sur l’organisation.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Médecin traitant", "Médecin-conseil", "Inspecteur du travail", "Assistante sociale")))
C(Carte("v71-182-23", "182-02", "sante-publique", "Une compétence exclusive", "unique", 1,
    "Inaptitude définitive au poste : quel professionnel est seul compétent ?",
    ["Médecin du travail"],
    ["Étude de poste obligatoire", "Recours aux prud’hommes"],
    "Professionnel",
    "Il étudie le poste avant de conclure.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Médecin du travail", "Médecin-conseil", "Chirurgien", "Directeur des ressources humaines")))
C(Carte("v71-182-24", "182-02", "sante-publique", "Une clé pour des aides", "unique", 2,
    "RQTH accordée par la CDAPH : quel statut la personne obtient-elle ?",
    ["Travailleur handicapé"],
    ["Aménagement du poste", "Agefiph"],
    "Statut",
    "Il ouvre des aides à l’aménagement du poste.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Travailleur handicapé", "Invalide de 3e catégorie", "Retraité anticipé", "Salarié protégé syndical")))
C(Carte("v71-182-25", "182-02", "sante-publique", "Un essai grandeur nature", "unique", 3,
    "Quel objectif a ce dispositif où les indemnités journalières continuent ?",
    ["Capacité à reprendre"],
    ["Indemnités maintenues", "Caisse d’assurance maladie"],
    "Objectif",
    "Les indemnités journalières continuent.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Capacité à reprendre", "Réalité de la maladie", "Productivité du service", "Fidélité à l’entreprise")))
C(Carte("v71-182-26", "182-02", "sante-publique", "Garder le contact", "unique", 2,
    "Absence de plus de 30 jours : à quoi sert l’entretien facultatif avec l’employeur ?",
    ["Informer le salarié pendant l’arrêt"],
    ["Refus sans sanction", "Prévention de la désinsertion"],
    "But",
    "Le refuser n’entraîne aucune sanction.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Informer le salarié pendant l’arrêt", "Contrôler le bien-fondé médical", "Préparer un licenciement", "Réduire les indemnités")))
C(Carte("v71-182-27", "182-02", "sante-publique", "Quand rien ne convient", "unique", 2,
    "Aucun reclassement possible après l’avis du médecin du travail : comment finit le contrat ?",
    ["Licenciement pour inaptitude"],
    ["Indemnités dues", "Consultation du CSE"],
    "Issue",
    "Les indemnités de rupture sont dues.",
    ("Code du travail · Articles R4624-29 à R4624-34 (visites de pré-reprise et de reprise) et L1226-7 à L1226-17", "https://www.legifrance.gouv.fr"), saisie=unique("+Licenciement pour inaptitude", "Démission d’office", "Retraite forcée", "Suspension sans fin")))
C(Carte("v71-182-28", "182-01", "signes", "Mieux en vacances", "unique", 1,
    "Rhinite qui disparaît pendant les vacances : quelle cause suspecter ?",
    ["Origine professionnelle"],
    ["Rythme avec le travail", "Déclaration possible"],
    "Cause",
    "L’interrogatoire note le calendrier des symptômes et les postes occupés.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Origine professionnelle", "Origine psychogène", "Origine alimentaire", "Origine hormonale")))
C(Carte("v71-182-29", "182-01", "sante-publique", "Une présomption utile", "unique", 2,
    "Maladie inscrite à un tableau : quelle démonstration du lien le salarié doit-il fournir ?",
    ["Aucune preuve"],
    ["Présomption d’origine", "Conditions du tableau remplies"],
    "Charge",
    "Délai, durée d’exposition et travaux doivent correspondre au tableau.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Aucune preuve", "Preuve par expertise", "Témoignage de l’employeur", "Mesure d’exposition")))
C(Carte("v71-182-30", "182-04", "sante-publique", "Garder son emploi", "unique", 2,
    "Arrêt prolongé avec crainte d’inaptitude : quelle structure du service de santé au travail contacter ?",
    ["Cellule de prévention de la désinsertion"],
    ["Loi du 2 août 2021", "Équipe pluridisciplinaire"],
    "Structure",
    "Elle existe dans chaque service interentreprises.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 182", "https://www.chu-rouen.fr/cismef"), saisie=unique("+Cellule de prévention de la désinsertion", "Cellule d’urgence médico-psychologique", "Commission de réforme", "Comité social de l’entreprise")))
C(Carte("v71-182-31", "182-04", "sante-publique", "Première des trois catégories", "unique", 2,
    "Pension d’invalidité de catégorie 1 : qu’en est-il de l’emploi ?",
    ["Compatible avec un travail réduit"],
    ["Perte de gain d’au moins deux tiers", "30 % du salaire de référence"],
    "Emploi",
    "La catégorie 3 suppose l’aide d’une tierce personne.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 182", "https://www.chu-rouen.fr/cismef"), saisie=unique("+Compatible avec un travail réduit", "Interdiction de toute activité salariée", "Retraite d’office à taux plein", "Reclassement imposé en ESAT")))
C(Carte("v71-182-32", "182-04", "sante-publique", "Apprendre un autre poste chez son employeur", "unique", 3,
    "Salarié inapte à son poste, formation sur le terrain pendant l’arrêt : quel dispositif ?",
    ["Convention de rééducation professionnelle"],
    ["Accord employeur, salarié, caisse", "18 mois au plus"],
    "Dispositif",
    "Les indemnités journalières continuent d’être versées.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 182", "https://www.chu-rouen.fr/cismef"), saisie=unique("+Convention de rééducation professionnelle", "Temps partiel thérapeutique", "Contrat de travail intérimaire", "Congé individuel sans solde")))
C(Carte("v71-182-33", "182-04", "sante-publique", "Une commission, plusieurs droits", "unique", 1,
    "RQTH et allocation aux adultes handicapés : quelle commission les attribue ?",
    ["CDAPH"],
    ["Siège à la MDPH", "Dossier et certificat médical"],
    "Commission",
    "Le dossier est déposé à la MDPH.",
    ("Collège des enseignants hospitalo-universitaires de médecine et santé au travail · Référentiel, item 182", "https://www.chu-rouen.fr/cismef"), saisie=unique("+CDAPH", "CPAM", "CODERST", "CRRMP")))
C(Carte("v71-182-34", "182-01", "sante-publique", "Un numéro au Journal officiel", "unique", 6,
    "Salarié atteint d’une surdité de forge : où vérifier qu’elle ouvre droit à réparation ?",
    ["Tableaux du régime général"],
    ["Délai et travaux listés", "Annexés au Code de la sécurité sociale"],
    "Référence",
    "Hors tableau, le dossier passe devant un comité régional.",
    ("INRS · Tableaux des maladies professionnelles et prévention de la désinsertion professionnelle", "https://www.inrs.fr"), saisie=unique("+Tableaux du régime général", "Vidal", "Code du sport", "Classification internationale des maladies")))
