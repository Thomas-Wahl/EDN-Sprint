"""Item 184 · Accidents du travail et maladies professionnelles."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CSS = ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr")
AMELI = ("Assurance maladie · Accident du travail, accident de trajet, maladie professionnelle : démarches", "https://www.ameli.fr")
INRS = ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr")
COLL = ("Collège des enseignants de médecine et santé au travail · Item 184", "https://www.chu-rouen.fr")

LOT = Lot(items=[184], theme={184: "prevention"}, icone={184: "care"}, etiquette={184: "AT et MP"})
C = LOT.cartes.append

C(Carte("atmp-organisation", "184-01", "sante-publique", "Organisation de la branche AT/MP", "truefalse", 2,
    "Branche accidents du travail et maladies professionnelles : vrai ou faux ?",
    ["Financée par les employeurs, réparation forfaitaire, soins à 100 % sans avance de frais"],
    ["CPAM", "Faute inexcusable"],
    "Organisation",
    "Dans le régime général, la branche AT/MP de la Sécurité sociale est financée uniquement par les cotisations des employeurs (taux modulé selon la sinistralité). La reconnaissance ouvre une réparation forfaitaire : soins pris en charge à 100 % des tarifs sans avance de frais, indemnités journalières majorées sans délai de carence, rente ou capital en cas d’incapacité permanente. Réparation complémentaire en cas de faute inexcusable de l’employeur. La CPAM instruit les dossiers, les CARSAT assurent la prévention.",
    CSS, saisie=vrai_faux("V La branche est financée par les cotisations des employeurs | La branche est financée par les cotisations des salariés", "V Les soins sont pris en charge sans avance de frais | Le patient avance les frais de soins", "F Les indemnités journalières ont 3 jours de carence | Les indemnités journalières sont versées sans jour de carence", "F La réparation est intégrale | La réparation est forfaitaire, sauf faute inexcusable")))
C(Carte("atmp-at", "184-02", "methodologie", "Accident du travail et présomption d’imputabilité", "multi", 1,
    "Éléments qui définissent un accident du travail ?",
    ["Fait soudain, lésion, survenu par le fait ou à l’occasion du travail"],
    ["Présomption d’imputabilité", "Charge de la preuve"],
    "Accident du travail",
    "Est un accident du travail, quelle qu’en soit la cause, l’accident survenu par le fait ou à l’occasion du travail à tout salarié (article L.411-1) : un fait accidentel soudain, daté, à l’origine d’une lésion corporelle ou psychique. Présomption d’imputabilité : toute lésion survenue au temps et au lieu du travail est présumée d’origine professionnelle ; c’est à la caisse ou à l’employeur de prouver une cause totalement étrangère au travail. Un malaise ou un infarctus sur le lieu de travail peut ainsi être reconnu.",
    CSS, saisie=multiple("+Fait soudain et daté", "+Lésion corporelle ou psychique", "+Survenue au temps et au lieu du travail", "Exposition prolongée sur plusieurs années", "Inscription à un tableau", "Faute de la victime exclue")))
C(Carte("atmp-trajet", "184-03", "methodologie", "Accident de trajet", "sort", 1,
    "Range chaque situation : accident de trajet ou non ?",
    ["Trajet normal domicile-travail ou travail-restaurant"],
    ["Détour", "Covoiturage"],
    "Trajet",
    "Accident de trajet (article L.411-2) : accident survenu pendant le trajet aller-retour entre la résidence (principale ou secondaire stable) et le lieu de travail, ou entre le lieu de travail et le lieu de repas habituel, sur le parcours normal. Un détour est admis s’il est justifié par les nécessités de la vie courante (dépôt d’un enfant chez la nourrice, covoiturage régulier). Un détour pour un motif personnel interrompt la protection. Il est réparé comme un accident du travail, mais sans faute inexcusable de l’employeur ni protection particulière du contrat.",
    CSS, saisie=tri("Accident de trajet", "Pas un accident de trajet", a=["Chute dans le métro entre domicile et travail", "Accident en déposant son enfant chez la nourrice", "Accident en allant de l’entreprise au restaurant habituel"], b=["Accident lors d’un détour pour aller au cinéma", "Chute le dimanche pendant une randonnée"])))
C(Carte("atmp-mp", "184-04", "methodologie", "Maladie professionnelle et tableaux", "match", 2,
    "Associe chaque élément d’un tableau de maladie professionnelle à son contenu.",
    ["Désignation de la maladie, délai de prise en charge, liste des travaux"],
    ["Présomption d’origine", "CRRMP"],
    "Maladie professionnelle",
    "Une maladie est présumée d’origine professionnelle si elle remplit toutes les conditions d’un tableau du régime général : désignation de la maladie, délai de prise en charge (délai maximal entre la fin de l’exposition et la première constatation médicale, parfois durée minimale d’exposition), liste des travaux (limitative ou indicative). Système complémentaire : comité régional de reconnaissance des maladies professionnelles (CRRMP) si une condition n’est pas remplie (lien direct) ou pour une maladie hors tableau grave (incapacité permanente ≥ 25 % ou décès, lien direct et essentiel).",
    INRS, saisie=appariement(("Désignation de la maladie", "Symptômes ou lésions précis"), ("Délai de prise en charge", "Délai maximal depuis la fin de l’exposition"), ("Liste des travaux", "Activités exposant au risque"), ("CRRMP", "Reconnaissance hors conditions du tableau"))))
C(Carte("atmp-declaration-at", "184-05", "prises-en-charge", "Déclaration d’un accident du travail", "order", 1,
    "Classe les étapes de la déclaration d’un accident du travail.",
    ["Victime informe l’employeur en 24 h, employeur déclare en 48 h, médecin rédige le certificat initial"],
    ["Feuille d’accident", "Certificat médical initial"],
    "Déclaration AT",
    "Accident du travail : la victime informe son employeur dans les 24 heures ; l’employeur déclare l’accident à la CPAM dans les 48 heures (même s’il a des réserves) et remet la feuille d’accident (tiers payant) ; le médecin consulté rédige le certificat médical initial décrivant précisément les lésions et prescrivant un éventuel arrêt de travail ; certificats de prolongation, puis certificat final (guérison ou consolidation). La CPAM statue sur le caractère professionnel.",
    AMELI, saisie=ordre("Victime informe l’employeur dans les 24 heures", "Employeur déclare à la CPAM dans les 48 heures", "Médecin rédige le certificat médical initial", "CPAM statue sur le caractère professionnel", "Certificat final de guérison ou de consolidation")))
C(Carte("atmp-declaration-mp", "184-05", "prises-en-charge", "Déclaration d’une maladie professionnelle", "truefalse", 2,
    "Déclaration d’une maladie professionnelle : vrai ou faux ?",
    ["Le patient déclare lui-même à la CPAM, avec un certificat médical initial"],
    ["15 jours", "2 ans"],
    "Déclaration MP",
    "La maladie professionnelle est déclarée par la victime elle-même (pas par l’employeur) à la CPAM, accompagnée du certificat médical initial rédigé par n’importe quel médecin, dans les 15 jours suivant la cessation de travail ; le délai de prescription est de 2 ans à partir de la date où la victime a été informée du lien possible entre sa maladie et son travail. Le médecin informe le patient de cette possibilité. Tout médecin doit par ailleurs signaler une maladie à caractère professionnel non indemnisable (article L.461-6) au médecin inspecteur du travail.",
    CSS, saisie=vrai_faux("V La victime déclare elle-même la maladie à la CPAM", "F C’est l’employeur qui déclare une maladie professionnelle | Ce n’est pas l’employeur qui déclare une maladie professionnelle", "V Tout médecin peut rédiger le certificat médical initial", "F Le certificat est rédigé par le médecin du travail | Le certificat initial peut être rédigé hors médecine du travail")))
C(Carte("atmp-incapacites", "184-06", "methodologie", "Types d’incapacité", "match", 2,
    "Associe chaque notion à sa définition en AT/MP.",
    ["Incapacité temporaire : indemnités journalières ; consolidation ; IPP : rente ou capital"],
    ["Médecin-conseil", "Taux d’IPP"],
    "Incapacités",
    "Incapacité temporaire : période d’arrêt de travail indemnisée par des indemnités journalières (60 % du salaire journalier les 28 premiers jours puis 80 %), jusqu’à la guérison ou la consolidation. Consolidation : stabilisation des lésions, qui ne sont plus susceptibles d’évoluer rapidement ; des séquelles peuvent persister. Incapacité permanente partielle : taux fixé par le médecin-conseil selon un barème indicatif ; capital si taux < 10 %, rente si taux ≥ 10 %. À distinguer de l’ITT pénale (incapacité totale de travail) des certificats de coups et blessures.",
    CSS, saisie=appariement(("Incapacité temporaire", "Indemnités journalières"), ("Consolidation", "Stabilisation des lésions"), ("IPP inférieure à 10 %", "Indemnité en capital"), ("IPP d’au moins 10 %", "Rente viagère"))))
C(Carte("atmp-medtravail", "184-07", "prises-en-charge", "Rôle du médecin du travail", "multi", 1,
    "Missions du médecin du travail ?",
    ["Prévention, aptitude, visites de reprise et de pré-reprise, aménagement de poste"],
    ["Rôle exclusivement préventif", "Avis sur le poste"],
    "Médecin du travail",
    "Le médecin du travail a un rôle exclusivement préventif : éviter l’altération de la santé des salariés du fait de leur travail. Il réalise les visites (d’information et de prévention, suivi renforcé), les visites de pré-reprise et de reprise, propose des aménagements de poste ou un reclassement, prononce les inaptitudes, conduit des actions en milieu de travail (étude de postes). Il ne prescrit pas d’arrêt de travail et ne contrôle pas les arrêts maladie. Il est soumis au secret médical, y compris vis-à-vis de l’employeur.",
    INRS, saisie=multiple("+Prononcer une inaptitude", "+Proposer un aménagement de poste", "+Réaliser la visite de reprise", "Prescrire un arrêt de travail", "Contrôler un arrêt maladie pour l’employeur", "Transmettre le diagnostic à l’employeur")))
C(Carte("atmp-communication", "184-07", "prises-en-charge", "Communiquer avec le médecin du travail", "truefalse", 2,
    "Communication avec le médecin du travail : vrai ou faux ?",
    ["Avec l’accord du patient ; pré-reprise possible dès 30 jours d’arrêt ; reprise obligatoire"],
    ["Secret médical", "Maintien dans l’emploi"],
    "Communication",
    "Le médecin traitant ou le médecin-conseil peut échanger avec le médecin du travail, avec l’accord du patient (secret médical partagé dans l’intérêt du maintien dans l’emploi). Visite de pré-reprise : possible pour tout arrêt de plus de 30 jours, à l’initiative du salarié, du médecin traitant ou du médecin-conseil, pour préparer le retour au travail. Visite de reprise obligatoire après un arrêt pour accident du travail d’au moins 30 jours, pour maladie professionnelle quelle que soit la durée, pour maladie non professionnelle d’au moins 60 jours, et après un congé maternité.",
    INRS, saisie=vrai_faux("V L’échange se fait avec l’accord du patient | L’échange se fait sans l’accord du patient", "V La visite de reprise est obligatoire après toute maladie professionnelle | La visite de reprise est facultative après une maladie professionnelle", "F Le médecin traitant transmet le dossier à l’employeur | Le médecin traitant ne transmet rien à l’employeur", "V Le médecin traitant peut demander une visite de pré-reprise | L’employeur est le demandeur exclusif d’une visite de pré-reprise")))
C(Carte("atmp-ancien", "184-07", "prises-en-charge", "Visites de pré-reprise : ancienne ou actuelle ?", "sort", 3,
    "Ancienne règle ou règle actuelle (loi du 2 août 2021, applicable en 2022) ?",
    ["Pré-reprise dès 30 jours d’arrêt, reprise après 60 jours de maladie : règles actuelles"],
    ["Loi santé au travail", "Rendez-vous de liaison"],
    "Ancienne règle",
    "La loi du 2 août 2021 (décrets de mars 2022) a modifié le suivi : visite de pré-reprise possible dès 30 jours d’arrêt (avant : plus de 3 mois) ; visite de reprise après une maladie non professionnelle d’au moins 60 jours (avant : 30 jours) ; création du rendez-vous de liaison entre salarié et employeur pendant l’arrêt ; visite de mi-carrière à 45 ans. Pour l’accident du travail, le seuil de 30 jours pour la visite de reprise est inchangé.",
    INRS, saisie=tri("Règle actuelle", "Ancienne règle", a=["Pré-reprise possible dès 30 jours d’arrêt", "Reprise après 60 jours d’arrêt maladie", "Rendez-vous de liaison pendant l’arrêt"], b=["Pré-reprise après 3 mois d’arrêt", "Reprise après 30 jours d’arrêt maladie non professionnelle"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "atmp-at": "edn-184-02-v58",
    "atmp-trajet": "edn-184-03-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("atmp-v-presomp", "184-02", "sante-publique", "Présomption d’imputabilité", "truefalse", 6,
    "Accident du travail et présomption d’imputabilité : vrai ou faux ?",
    ["Fait soudain, lésion, présomption"],
    ["Imputabilité", "Preuve", "Poste"],
    "Charge de la preuve",
    "Accident du travail : fait soudain, survenu par le fait ou à l’occasion du travail, entraînant une lésion. Survenu au temps et au lieu du travail, il bénéficie d’une présomption d’imputabilité : c’est à l’employeur ou à la caisse de prouver une cause totalement étrangère au travail (un malaise au poste peut être reconnu).",
    CSS, saisie=vrai_faux("V Un accident au temps et lieu de travail est présumé professionnel | Un accident au temps et lieu de travail doit être prouvé professionnel",
                          "V Un malaise cardiaque au poste peut être reconnu | Un malaise cardiaque au poste est exclu des accidents du travail",
                          "F La victime doit prouver le lien avec le travail | La caisse doit prouver l’absence de lien")))
C(Carte("atmp-v-trajet", "184-03", "sante-publique", "Accident de trajet", "single", 6,
    "Salarié blessé en allant déjeuner à son restaurant habituel ?",
    ["Accident de trajet"],
    ["Itinéraire", "Pause", "Détour"],
    "Parcours protégé",
    "Accident de trajet : survenu sur le parcours normal (sans détour pour un motif personnel) entre la résidence et le lieu de travail, ou entre le lieu de travail et le restaurant ou la cantine habituels. Il est indemnisé comme un accident du travail mais sans faute inexcusable de l’employeur.",
    AMELI, saisie=unique("+Accident de trajet", "Accident du travail", "Accident de la vie privée", "Maladie professionnelle")))
C(Carte("atmp-v-tableau", "184-04", "sante-publique", "Présomption d’origine", "single", 6,
    "Maladie inscrite dans un tableau, toutes conditions remplies : conséquence ?",
    ["Présomption d’origine"],
    ["Preuve", "Automatique", "Délai"],
    "Pas de lien à démontrer",
    "Maladie professionnelle : si la maladie et les conditions du tableau (désignation, délai de prise en charge, durée d’exposition, liste des travaux) sont remplies, elle est présumée d’origine professionnelle. Sinon : comité régional de reconnaissance des maladies professionnelles (CRRMP).",
    INRS, saisie=unique("+Présomption d’origine", "Passage en CRRMP", "Rejet du dossier", "Enquête pénale")))
C(Carte("atmp-v-ipp", "184-06", "sante-publique", "Incapacités en AT/MP", "single", 6,
    "Accident du travail consolidé avec séquelles : indemnisation ?",
    ["Rente ou capital"],
    ["Taux d’incapacité", "10 %", "Barème"],
    "Après consolidation",
    "Incapacité temporaire : arrêt de travail avec indemnités journalières jusqu’à guérison ou consolidation. Après consolidation avec séquelles : incapacité permanente partielle (IPP), indemnisée par un capital (taux < 10 %) ou une rente (≥ 10 %).",
    CSS, saisie=unique("+Rente ou capital", "Indemnités journalières illimitées", "Allocation chômage", "Pension d’invalidité")))
C(Carte("atmp-v-decl-mp", "184-05", "sante-publique", "Déclaration d’une maladie professionnelle", "single", 6,
    "Qui déclare une maladie professionnelle à la CPAM ?",
    ["Le patient"],
    ["Victime", "Certificat initial", "Deux ans"],
    "Pas l’employeur",
    "Accident du travail : la victime informe l’employeur dans les 24 h, l’employeur déclare à la CPAM dans les 48 h, le médecin rédige le certificat médical initial. Maladie professionnelle : la victime déclare elle-même à la CPAM avec le certificat médical initial, dans les 2 ans suivant l’information du lien possible avec le travail.",
    AMELI, saisie=unique("+Le patient", "L’employeur", "Le médecin du travail", "L’inspection du travail")))
C(Carte("atmp-w-at-presomp", "184-02", "sante-publique", "Accident du travail", "single", 6,
    "Accident survenu au temps et au lieu du travail : charge de la preuve contraire ?",
    ["L’employeur ou la caisse"],
    ["Présomption", "Imputabilité", "Contestation"],
    "Renversement de la preuve",
    "La présomption d’imputabilité fait considérer comme accident du travail toute lésion survenue au temps et au lieu du travail ; c’est à l’employeur ou à la caisse de prouver une cause étrangère.",
    CSS, saisie=unique("+L’employeur ou la caisse", "Le salarié", "Le médecin traitant du salarié", "Le médecin du travail de l’entreprise")))
C(Carte("atmp-w-trajet", "184-03", "sante-publique", "Accident de trajet", "single", 6,
    "Salarié blessé lors d’un détour personnel pour faire ses courses : accident de trajet ?",
    ["Non, en principe"],
    ["Détour", "Itinéraire", "Intérêt personnel"],
    "Interruption du trajet",
    "L’accident de trajet survient sur le trajet normal domicile-travail ou travail-restaurant ; un détour ou une interruption pour un motif personnel le fait en principe sortir de la protection (sauf nécessités de la vie courante).",
    AMELI, saisie=unique("+Non, en principe", "Oui, quel que soit le détour", "Non, sauf accord de l’employeur", "Oui, comme un accident du travail sur le lieu même")))
C(Carte("atmp-w-mp-hors", "184-04", "sante-publique", "Maladie professionnelle", "single", 6,
    "Maladie non inscrite dans un tableau, IPP ≥ 25 % : reconnaissance possible par ?",
    ["CRRMP"],
    ["Comité régional", "Lien direct et essentiel", "Expertise"],
    "Système complémentaire",
    "Hors tableau, une maladie peut être reconnue si elle est directement et essentiellement causée par le travail et entraîne une IPP ≥ 25 % ou le décès, après avis du comité régional (CRRMP).",
    CSS, saisie=unique("+CRRMP", "Tribunal pénal", "Médecin traitant", "Inspection du travail")))
C(Carte("atmp-w-incap-it", "184-06", "sante-publique", "Incapacités", "single", 6,
    "Accident du travail en arrêt : indemnisation pendant l’incapacité temporaire ?",
    ["Indemnités journalières majorées"],
    ["Délai de carence", "Salaire", "Soins gratuits"],
    "Avant consolidation",
    "Pendant l’incapacité temporaire : indemnités journalières sans délai de carence, plus élevées qu’en maladie, et soins pris en charge à 100 % sans avance de frais ; après consolidation, rente ou capital selon l’IPP.",
    AMELI, saisie=unique("+Indemnités journalières majorées", "Rente viagère", "Capital", "Arrêt non indemnisé")))
C(Carte("atmp-w-decl-delai", "184-05", "sante-publique", "Déclaration d’un AT", "single", 6,
    "Accident du travail : délai pour l’employeur pour déclarer à la CPAM ?",
    ["48 heures"],
    ["Employeur", "Caisse", "Délai légal"],
    "Déclaration",
    "La victime informe l’employeur dans les 24 heures ; l’employeur déclare à la CPAM dans les 48 heures ; le médecin rédige le certificat médical initial.",
    CSS, saisie=unique("+48 heures", "15 jours ouvrables", "3 mois", "1 an après la consolidation")))
C(Carte("atmp-w-decl-cmi", "184-05", "sante-publique", "Déclaration d’un AT", "single", 6,
    "Rôle du médecin consulté après un accident du travail ?",
    ["Rédiger le certificat médical initial"],
    ["Lésions", "Description", "Arrêt"],
    "Description des lésions",
    "Le médecin rédige le certificat médical initial décrivant précisément les lésions et prescrit un éventuel arrêt ; il ne se prononce pas sur le caractère professionnel, qui relève de la caisse.",
    AMELI, saisie=unique("+Rédiger le certificat médical initial", "Déclarer à l’employeur", "Décider de la reconnaissance", "Fixer le taux d’IPP")))
C(Carte("atmp-w-mt-prereprise", "184-07", "sante-publique", "Médecin du travail", "single", 6,
    "Arrêt de travail de plus de 30 jours : visite permettant de préparer le retour ?",
    ["Visite de pré-reprise"],
    ["Maintien en emploi", "Aménagement", "Pendant l’arrêt"],
    "Anticipation",
    "La visite de pré-reprise, possible pendant un arrêt de plus de 30 jours à l’initiative du salarié, du médecin traitant ou du médecin-conseil, prépare le retour (aménagement, reclassement).",
    INRS, saisie=unique("+Visite de pré-reprise", "Visite d’embauche anticipée", "Visite d’information", "Contre-visite de l’employeur")))
C(Carte("atmp-w-mt-secret", "184-07", "sante-publique", "Communication avec le médecin du travail", "single", 6,
    "Médecin traitant souhaitant joindre le médecin du travail : condition ?",
    ["Accord du patient"],
    ["Secret", "Consentement", "Échange"],
    "Secret médical",
    "Les échanges entre médecin traitant et médecin du travail se font avec l’accord du patient ; ils favorisent le maintien dans l’emploi (aménagement, temps partiel thérapeutique).",
    COLL, saisie=unique("+Accord du patient", "Accord de l’employeur", "Pas d’accord nécessaire", "Décision du juge")))
C(Carte("atmp-w-org", "184-01", "sante-publique", "Organisation de la branche AT-MP", "single", 6,
    "Financement de la branche AT-MP du régime général ?",
    ["Cotisations des employeurs"],
    ["Taux", "Sinistralité", "Entreprise"],
    "Responsabilité de l’employeur",
    "La branche AT-MP est financée exclusivement par les cotisations des employeurs, dont le taux dépend de la sinistralité de l’entreprise ; elle indemnise et finance la prévention.",
    CSS, saisie=unique("+Cotisations des employeurs", "Cotisations des salariés", "Impôt sur le revenu", "Mutuelles")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("atmp-z-faute", "184-03", "sante-publique", "Régime de l’accident de trajet", "truefalse", 5,
    "Accident de trajet : vrai ou faux ?",
    ["Réparation comme un AT"],
    ["L.411-2", "Employeur", "Indemnisation"],
    "Régime",
    "L’accident de trajet (article L.411-2 du Code de la sécurité sociale) est indemnisé comme un accident du travail, mais sans faute inexcusable de l’employeur ni protection particulière du contrat de travail.",
    CSS, saisie=vrai_faux("V Il est indemnisé comme un accident du travail | Il est indemnisé comme un accident de la vie privée",
                          "V La faute inexcusable de l’employeur ne s’y applique pas | La faute inexcusable de l’employeur s’y applique comme pour l’AT",
                          "V Il relève du Code de la sécurité sociale | Il relève du Code pénal")))
C(Carte("atmp-z-detour", "184-03", "sante-publique", "Détour sur le trajet", "single", 5,
    "Salarié blessé en déposant son enfant chez la nourrice sur son trajet : qualification ?",
    ["Accident de trajet"],
    ["Vie courante", "Nécessité", "Itinéraire"],
    "Détour admis",
    "Un détour est admis s’il est justifié par les nécessités de la vie courante (garde d’enfant, covoiturage régulier) ; une interruption pour un motif personnel fait en principe sortir de la protection.",
    AMELI, saisie=unique("+Accident de trajet", "Accident de la vie privée", "Accident du travail sur le lieu de travail", "Maladie professionnelle")))
C(Carte("atmp-z-delai", "184-04", "sante-publique", "Délai de prise en charge", "single", 5,
    "Tableau de MP : le délai de prise en charge sépare la fin d’exposition de ?",
    ["La première constatation médicale"],
    ["Diagnostic", "Certificat", "Chronologie"],
    "Tableau",
    "Le délai de prise en charge est le délai maximal entre la fin de l’exposition au risque et la première constatation médicale de la maladie ; certains tableaux exigent aussi une durée minimale d’exposition.",
    INRS, saisie=unique("+La première constatation médicale", "La déclaration par l’employeur", "Le début de l’exposition", "La consolidation des lésions")))
C(Carte("atmp-z-hors", "184-04", "sante-publique", "Maladie hors tableau", "truefalse", 5,
    "Maladie professionnelle hors tableau : vrai ou faux ?",
    ["CRRMP si IPP ≥ 25 %"],
    ["Comité", "Lien direct", "Incapacité"],
    "Système complémentaire",
    "Une maladie hors tableau peut être reconnue si elle est essentiellement et directement causée par le travail et entraîne une incapacité permanente prévisible d’au moins 25 % (ou un décès), après avis du comité régional (CRRMP) ; pas de présomption d’origine.",
    CSS, saisie=vrai_faux("V Elle doit être essentiellement et directement causée par le travail | Elle bénéficie de la présomption d’origine",
                          "V Une incapacité permanente prévisible d’au moins 25 % est requise | Une incapacité permanente prévisible d’au moins 5 % suffit",
                          "V Le comité régional rend un avis | Le médecin traitant décide de la reconnaissance")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("atmp-s-inc1", "184-06", "sante-publique", "Indemnités journalières", "single", 6,
    "Accident du travail : indemnités journalières les 28 premiers jours ?",
    ["60 % du salaire journalier"],
    ["Taux", "Arrêt", "Majoration"],
    "Incapacité temporaire",
    "Incapacité temporaire (AT/MP) : indemnités journalières (60 % du salaire journalier les 28 premiers jours, 80 % ensuite), soins pris en charge à 100 % sans avance de frais ; incapacité permanente après consolidation : taux fixé par le médecin-conseil selon un barème indicatif (capital si < 10 %, rente au-delà).",
    CSS, saisie=unique("+60 % du salaire journalier", "100 % du salaire brut journalier", "30 % du salaire", "Indemnité versée après 3 jours de carence")))
C(Carte("atmp-s-inc2", "184-06", "sante-publique", "Taux d’IPP", "single", 6,
    "Accident du travail consolidé : qui fixe le taux d’incapacité permanente ?",
    ["Le médecin-conseil"],
    ["Barème", "Sécurité sociale", "Consolidation"],
    "Incapacité permanente",
    "Après consolidation, le taux d’incapacité permanente partielle est fixé par le médecin-conseil de l’Assurance maladie selon un barème indicatif ; indemnisation en capital (< 10 %) ou en rente.",
    CSS, saisie=unique("+Le médecin-conseil", "Le médecin traitant", "L’employeur", "Le médecin du travail")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("atmp-h-mt1", "184-07", "methodologie", "Médecin du travail : rôle", "single", 5,
    "Médecin du travail : rôle principal ?",
    ["Prévenir l’altération de la santé par le travail"],
    ["Aptitude", "Poste"],
    "Missions",
    "Rôle exclusivement préventif : éviter l’altération de la santé des salariés du fait de leur travail ; visites (embauche, périodiques, pré-reprise dès 30 jours d’arrêt, reprise après 60 jours), aménagement de poste, aptitude. Il ne prescrit pas d’arrêt ; échanges avec l’accord du patient, secret partagé dans l’intérêt du maintien dans l’emploi.",
    CSS, saisie=unique("+Prévenir l’altération de la santé par le travail", "Prescrire les arrêts de travail", "Contrôler les arrêts maladie", "Soigner les maladies professionnelles")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("atmp-i-org1", "184-01", "sante-publique", "Régime AT/MP : organisation", "match", 4,
    "Acteur du régime AT/MP et rôle : appariez.",
    ["Appariement"],
    ["Régime général", "Branche"],
    "Organisation",
    "Dans le régime général, la branche AT/MP est financée par les cotisations des seuls employeurs, dont le taux dépend de la sinistralité de l’entreprise. La CPAM instruit les dossiers et verse les prestations (rente ou capital en cas d’incapacité permanente) ; les CARSAT assurent la prévention et la tarification.",
    CSS, saisie=appariement(("CPAM", "Instruction des dossiers"), ("CARSAT", "Prévention et tarification"), ("Employeur", "Cotisation selon la sinistralité"))))
C(Carte("atmp-i-org2", "184-01", "sante-publique", "AT/MP : financement", "vrai_faux", 4,
    "Régime AT/MP : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cotisation", "Entreprise"],
    "Financement",
    "Financé par les employeurs, avec un taux modulé selon la sinistralité. Incapacité permanente : capital si taux < 10 %, rente au-delà. La CPAM instruit, les CARSAT préviennent.",
    CSS, saisie=vrai_faux("V Taux modulé selon la sinistralité | Taux identique quelle que soit la sinistralité", "V Capital si incapacité inférieure à 10 % | Rente si incapacité inférieure à 10 %", "F Cotisation à la charge du salarié | Cotisation à la charge de l’employeur")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("atmp-n2-ipp1", "184-06", "sante-publique", "Incapacités après accident du travail", "order", 3,
    "Accident du travail : remettez les étapes dans l’ordre.",
    ["Ordre"],
    ["Travail", "Séquelles"],
    "Chronologie",
    "Incapacité temporaire (arrêt de travail, indemnités journalières, soins pris en charge à 100 % sans avance de frais) → consolidation (lésions qui ne sont plus susceptibles d’évoluer rapidement) → si séquelles, taux d’incapacité permanente partielle (IPP) fixé par le médecin-conseil → rente ou capital.",
    CSS, saisie=ordre("Incapacité temporaire", "Consolidation", "Taux d’IPP fixé", "Rente ou capital")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("atmp-z2-mt1", "184-07", "sante-publique", "Médecin du travail : limites", "truefalse", 2,
    "Arrêts maladie et secret : médecin du travail, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Entreprise", "Santé"],
    "Rôle",
    "Le médecin du travail conduit des actions en milieu de travail, prévient l’altération de la santé ; il ne contrôle pas les arrêts maladie ; il est soumis au secret médical ; visite de reprise après accident du travail ou maladie professionnelle quelle que soit la durée ; visite de pré-reprise pour préparer le retour au travail ; secret médical partagé avec le médecin traitant avec l’accord du patient.",
    CSS, saisie=vrai_faux("V Ne contrôle pas les arrêts maladie | Contrôle les arrêts maladie", "V Soumis au secret médical | Délié du secret envers l’employeur", "V Actions en milieu de travail | Activité limitée au cabinet")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("atmp-s3-tra1", "184-03", "maladies", "Accident de trajet : limites", "truefalse", 2,
    "Accident de trajet : limites de la protection, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Trajet", "Travail"],
    "Protection",
    "Accident de trajet : survenu sur le parcours normal entre la résidence (ou le lieu de repas habituel) et le lieu de travail ; un détour est admis s’il est justifié par les nécessités de la vie courante (covoiturage, garde d’enfant) ; une interruption pour un motif personnel le fait en principe sortir de la protection.",
    CSS, saisie=vrai_faux("V Détour pour garde d’enfant admis | Détour pour garde d’enfant non couvert", "V Interruption pour motif personnel : protection perdue | Interruption pour motif personnel couverte", "V Trajet vers le lieu de repas habituel couvert | Trajet vers le lieu de repas habituel non couvert")))
C(Carte("atmp-s3-con1", "184-06", "maladies", "Accident du travail : consolidation", "unique", 2,
    "Accident du travail : définition de la consolidation ?",
    ["Stabilisation des lésions"],
    ["Travail", "Indemnisation"],
    "Consolidation",
    "Accident du travail : soins pris en charge à 100 % sans avance de frais, indemnités journalières pendant l’incapacité temporaire ; la consolidation est le moment où les lésions ne sont plus susceptibles d’évoluer rapidement ; après consolidation avec séquelles, le médecin-conseil fixe un taux d’incapacité permanente (rente ou capital).",
    CSS, saisie=unique("+Stabilisation des lésions", "Guérison complète sans aucune séquelle", "Reprise effective du travail à temps plein", "Fin des indemnités au 28e jour d’arrêt")))

# --- questions nouvelles v69 ---
C(Carte("v69-184-01", "184-02", "sante-publique", "Domicile et travail", "unique", 3,
    "Accident sur la route du bureau : comment la loi le nomme-t-elle ?",
    ["Accident de trajet"],
    ["Parcours habituel", "Même prise en charge des soins"],
    "Entre deux lieux",
    "L’accident survenu sur le parcours normal domicile-travail est un accident de trajet : soins pris en charge comme un accident du travail, sans certaines garanties (protection de l’emploi moindre).",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Accident de trajet", "Accident domestique", "Maladie professionnelle", "Accident de la vie privée")))
C(Carte("v69-184-02", "184-02", "sante-publique", "Accident ou maladie", "unique", 4,
    "Accident du travail ou maladie professionnelle : quel critère les sépare ?",
    ["Caractère soudain"],
    ["Date certaine", "Exposition prolongée pour l’autre"],
    "Événement daté",
    "L’accident du travail est un fait soudain à date certaine ; la maladie professionnelle résulte d’une exposition prolongée et suit des tableaux.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Caractère soudain", "Gravité des lésions", "Durée de l’arrêt", "Âge du salarié")))
C(Carte("v69-184-03", "184-05", "sante-publique", "Prescription de deux ans", "unique", 6,
    "Maladie professionnelle : quel délai pour la déclarer après le certificat médical ?",
    ["2 ans"],
    ["Démarche de la victime", "Formulaire de la CPAM"],
    "Droit prescrit ensuite",
    "La victime a 2 ans à partir du certificat qui l’informe du lien possible entre sa maladie et son travail.",
    ("Assurance maladie · Accident du travail, accident de trajet, maladie professionnelle : démarches", "https://www.ameli.fr"), saisie=unique("+2 ans", "1 mois", "10 ans", "30 ans")))
C(Carte("v69-184-04", "184-05", "sante-publique", "Contenu du certificat initial", "unique", 4,
    "Certificat initial d’accident du travail : que doit-il décrire ?",
    ["Lésions constatées"],
    ["Siège, nature, suites probables", "Envoi à la CPAM"],
    "Écrit du médecin",
    "Le certificat médical initial décrit précisément les lésions (siège, nature) et leurs suites probables ; le médecin rapporte les faits sans désigner de fautif.",
    ("Assurance maladie · Accident du travail, accident de trajet, maladie professionnelle : démarches", "https://www.ameli.fr"), saisie=unique("+Lésions constatées", "Faute de l’employeur", "Taux d’incapacité définitif", "Nom du responsable")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-184-01", "184-02", "sante-publique", "Accident du travail", "unique", 5,
    "Malaise au bureau sans témoin externe : qui doit prouver l’absence de lien avec le travail ?",
    ["La caisse ou l’employeur"],
    ["Présomption", "Charge inversée"],
    "Acteur",
    "La présomption joue pour la victime ; c’est à la caisse ou l’employeur de prouver le contraire.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+La caisse ou l’employeur", "La victime", "Le syndicat", "Le salarié et ses collègues")))
C(Carte("v70-184-02", "184-02", "sante-publique", "Accident du travail", "unique", 5,
    "Télétravail : une chute pendant les heures de travail est-elle un accident du travail ?",
    ["Oui, présumée"],
    ["Horaires contractuels", "Même règle"],
    "Principe",
    "L’accident survenu sur le lieu et pendant le télétravail est présumé accident du travail.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Oui, présumée", "Oui, si l’employeur est présent", "Non, domicile", "Non, accident de trajet")))
C(Carte("v70-184-03", "184-02", "sante-publique", "Accident du travail", "unique", 5,
    "Infarctus au poste de travail : accident du travail ?",
    ["Oui, par présomption"],
    ["Fait soudain", "Contestation possible"],
    "Principe",
    "La survenue au temps et au lieu du travail suffit ; la caisse peut prouver une cause étrangère.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Oui, par présomption", "Oui, si effort violent seulement", "Non, maladie", "Non, sauf décès")))
C(Carte("v70-184-04", "184-03", "sante-publique", "Accident de trajet", "unique", 5,
    "Crèche sur la route du travail, chute devant la porte : qualification ?",
    ["Accident de trajet"],
    ["Détour lié aux nécessités", "Vie courante"],
    "Santé publique",
    "Un détour pour les nécessités essentielles de la vie courante reste couvert.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Accident de trajet", "Accident domestique", "Accident de mission", "Aucune")))
C(Carte("v70-184-05", "184-03", "sante-publique", "Accident de trajet", "unique", 5,
    "Accident de trajet : le contrat est-il protégé comme après un accident du travail ?",
    ["Non, licenciement possible"],
    ["Soins à 100 %", "Contrat de travail"],
    "Principe",
    "Indemnisation identique par la caisse mais sans la protection spécifique du contrat de travail.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Non, licenciement possible", "Non, contrat rompu d’office", "Oui, protection identique", "Oui, pendant 1 an")))
C(Carte("v70-184-06", "184-04", "sante-publique", "Maladie professionnelle", "unique", 5,
    "Tableau de maladie professionnelle : combien de colonnes ?",
    ["3"],
    ["Maladie, délai, travaux", "Présomption"],
    "Nombre",
    "Désignation de la maladie, délai de prise en charge, liste des travaux.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+3", "1", "5", "10")))
C(Carte("v70-184-07", "184-04", "sante-publique", "Maladie professionnelle", "unique", 5,
    "Travaux non cités au tableau, maladie désignée : quelle voie ?",
    ["CRRMP, lien direct"],
    ["Alinéa 6", "Dossier motivé"],
    "Santé publique",
    "Si une condition manque : comité régional, lien direct suffit ; hors tableau : lien direct et essentiel, IPP ≥ 25 %.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+CRRMP, lien direct", "Refus définitif", "Tribunal pénal", "Accident du travail")))
C(Carte("v70-184-08", "184-04", "sante-publique", "Maladie professionnelle", "unique", 5,
    "Burn-out : comment peut-il être reconnu maladie professionnelle ?",
    ["Par le CRRMP"],
    ["Aucun tableau", "Taux d’incapacité prévisible de 25 %"],
    "Santé publique",
    "Pas de tableau : dossier au comité si lien direct et essentiel et IPP prévisible ≥ 25 %.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Par le CRRMP", "Par un tableau", "Par la médecine scolaire", "Automatiquement")))
C(Carte("v70-184-09", "184-05", "sante-publique", "Déclarations AT-MP", "unique", 5,
    "Accident du travail : délai du salarié pour prévenir l’employeur ?",
    ["24 heures"],
    ["Sauf force majeure", "Puis 48 h pour l’employeur"],
    "Échéance",
    "Le salarié informe dans les 24 h ; l’employeur déclare à la caisse dans les 48 h.",
    ("Assurance maladie · Accident du travail, accident de trajet, maladie professionnelle : démarches", "https://www.ameli.fr"), saisie=unique("+24 heures", "1 heure", "15 jours", "72 heures")))
C(Carte("v70-184-10", "184-05", "sante-publique", "Déclarations AT-MP", "unique", 5,
    "Certificat d’accident du travail : le médecin peut-il écrire « dû au travail » ?",
    ["Non, il décrit les lésions"],
    ["Dires du patient entre guillemets", "Neutralité"],
    "Principe",
    "Le médecin constate les lésions, sans attester de l’origine qu’il n’a pas vue.",
    ("Assurance maladie · Accident du travail, accident de trajet, maladie professionnelle : démarches", "https://www.ameli.fr"), saisie=unique("+Non, il décrit les lésions", "Non, il refuse tout certificat", "Oui, toujours", "Oui, si témoin")))
C(Carte("v70-184-11", "184-05", "sante-publique", "Déclarations AT-MP", "unique", 5,
    "Employeur qui refuse de déclarer l’accident : que peut faire la victime ?",
    ["Saisir elle-même la caisse"],
    ["Dans les 2 ans", "CPAM"],
    "Santé publique",
    "La victime dispose de 2 ans pour déclarer elle-même l’accident à la CPAM.",
    ("Assurance maladie · Accident du travail, accident de trajet, maladie professionnelle : démarches", "https://www.ameli.fr"), saisie=unique("+Saisir elle-même la caisse", "Rien", "Démissionner", "Attendre un an")))
C(Carte("v70-184-12", "184-05", "sante-publique", "Déclarations AT-MP", "unique", 5,
    "Feuille d’accident du travail : à quoi sert-elle ?",
    ["Éviter l’avance de frais"],
    ["Remise par l’employeur", "Médecin, pharmacien"],
    "Santé publique",
    "Présentée aux soignants, elle permet la gratuité des soins liés à l’accident.",
    ("Assurance maladie · Accident du travail, accident de trajet, maladie professionnelle : démarches", "https://www.ameli.fr"), saisie=unique("+Éviter l’avance de frais", "Obtenir un congé", "Justifier l’absence au travail", "Toucher une prime")))
C(Carte("v70-184-13", "184-05", "sante-publique", "Déclarations AT-MP", "unique", 5,
    "Accident du travail consolidé puis aggravé : quel certificat rédiger ?",
    ["Certificat de rechute"],
    ["Aggravation après consolidation", "Lien avec l’accident"],
    "Santé publique",
    "La rechute rouvre les droits de l’accident initial après avis du médecin-conseil.",
    ("Assurance maladie · Accident du travail, accident de trajet, maladie professionnelle : démarches", "https://www.ameli.fr"), saisie=unique("+Certificat de rechute", "Nouveau certificat initial", "Arrêt simple", "Certificat de décès")))
C(Carte("v70-184-14", "184-06", "sante-publique", "Incapacités", "unique", 5,
    "Faute inexcusable de l’employeur : effet pour la victime ?",
    ["Rente majorée"],
    ["Danger connu, rien de fait", "Pôle social"],
    "Santé publique",
    "Elle ouvre une majoration de rente et la réparation de préjudices personnels.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Rente majorée", "Rente supprimée", "Licenciement", "Aucun")))
C(Carte("v70-184-15", "184-07", "sante-publique", "Médecin du travail", "unique", 5,
    "Le médecin du travail peut-il révéler un diagnostic à l’employeur ?",
    ["Non, secret médical"],
    ["Avis d’aptitude seulement", "Restrictions possibles"],
    "Principe",
    "Il ne transmet que l’aptitude et les aménagements, jamais la maladie.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Non, secret médical", "Non, sauf arrêt long", "Oui, s’il le demande", "Oui, au DRH")))
C(Carte("v70-184-16", "184-07", "sante-publique", "Médecin du travail", "unique", 5,
    "Arrêt long, poste à adapter : qui demande la visite de pré-reprise ?",
    ["Médecin traitant"],
    ["Accord du salarié", "Pré-reprise"],
    "Acteur",
    "Le médecin traitant peut solliciter la visite de pré-reprise pour anticiper l’aménagement.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Médecin traitant", "Pharmacien", "Notaire", "Kinésithérapeute")))
C(Carte("v70-184-17", "184-07", "sante-publique", "Médecin du travail", "unique", 5,
    "Un médecin du travail peut-il exercer dans une entreprise sans la visiter ?",
    ["Non, un tiers-temps est requis"],
    ["Études de poste", "Milieu de travail"],
    "Principe",
    "Un tiers de son temps est consacré aux actions en milieu de travail.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Non, un tiers-temps est requis", "Non, une visite par semaine", "Oui, à distance", "Oui, sur dossier")))
C(Carte("v70-184-18", "184-07", "sante-publique", "Médecin du travail", "unique", 5,
    "Médecin du travail et arrêt maladie : peut-il le contrôler ?",
    ["Non"],
    ["Rôle préventif", "Médecin-conseil ou contre-visite"],
    "Principe",
    "Le contrôle relève du médecin-conseil ou d’un médecin mandaté, jamais du médecin du travail.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Non", "Non, sauf plainte", "Oui, à domicile", "Oui, sur ordre du patron")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-184-19", "184-07", "sante-publique", "Santé au travail", "unique", 4,
    "Contester un avis d’inaptitude : auprès de qui ?",
    ["Conseil de prud’hommes"],
    ["15 jours", "Médecin inspecteur consulté"],
    "Acteur",
    "Saisine en référé sous 15 jours.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Conseil de prud’hommes", "Ordre des médecins", "Tribunal correctionnel", "Caisse d’assurance maladie")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-184-20", "184-02", "sante-publique", "Accident du travail", "unique", 7,
    "Suicide au bureau : quelle qualification a priori ?",
    ["Accident du travail"],
    ["Présomption d’imputabilité", "Preuve contraire à la caisse"],
    "Santé publique",
    "Même hors du lieu, le lien peut être prouvé par la famille.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Accident du travail", "Maladie professionnelle", "Accident de trajet", "Aucune")))
C(Carte("v70-184-21", "184-03", "sante-publique", "Accident de trajet", "unique", 6,
    "Covoiturage régulier entre collègues : que devient la couverture du détour ?",
    ["Protection maintenue"],
    ["Nécessité admise", "Trajet domicile-travail"],
    "Santé publique",
    "Un détour pour motif personnel fait perdre la protection.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Protection maintenue", "Protection supprimée", "Protection du seul conducteur", "Protection des seuls cadres")))
C(Carte("v70-184-22", "184-04", "sante-publique", "Maladie professionnelle", "unique", 7,
    "Mésothéliome après amiante : quel délai de prise en charge ?",
    ["40 ans"],
    ["Latence très longue", "Tableau 30"],
    "Échéance",
    "Le FIVA indemnise en complément.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+40 ans", "1 an", "5 ans", "10 ans")))
C(Carte("v70-184-23", "184-04", "sante-publique", "Maladie professionnelle", "unique", 6,
    "France : quel groupe de maladies professionnelles est le plus fréquent ?",
    ["TMS"],
    ["Tableau 57", "Canal carpien, épaule"],
    "Santé publique",
    "Près de neuf maladies reconnues sur dix.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+TMS", "Cancers", "Surdités", "Allergies")))
C(Carte("v70-184-24", "184-05", "sante-publique", "Maladie professionnelle", "unique", 7,
    "Dossier de maladie professionnelle : quel document remet le médecin ?",
    ["Certificat médical initial"],
    ["La victime déclare elle-même", "Constat et tableau"],
    "Santé publique",
    "Il mentionne la date de première constatation.",
    ("Assurance maladie · Accident du travail, accident de trajet, maladie professionnelle : démarches", "https://www.ameli.fr"), saisie=unique("+Certificat médical initial", "Déclaration signée", "Avis du CRRMP", "Contrat de travail")))
C(Carte("v70-184-25", "184-06", "sante-publique", "Incapacité", "unique", 7,
    "Accident du travail : quel organisme fixe le taux d’IPP ?",
    ["Caisse d’assurance maladie"],
    ["Avis du médecin-conseil", "Barème indicatif"],
    "Acteur",
    "Recours possible devant la commission médicale puis le juge.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Caisse d’assurance maladie", "Tribunal administratif", "Médecin traitant", "Prud’hommes")))
C(Carte("v70-184-26", "184-06", "sante-publique", "Incapacité", "unique", 7,
    "Accident du travail : les indemnités augmentent après combien de jours ?",
    ["28 jours"],
    ["De 60 à 80 %", "Pas de carence"],
    "Délai",
    "Salaire journalier de base plafonné.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+28 jours", "3 jours", "90 jours", "365 jours")))
C(Carte("v70-184-27", "184-07", "sante-publique", "Médecin du travail", "unique", 7,
    "Avis d’inaptitude : que doit proposer l’employeur ensuite ?",
    ["Un reclassement"],
    ["Dans le mois", "Consulter le CSE"],
    "Santé publique",
    "Dispense possible si l’avis la mentionne expressément.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Un reclassement", "Une retraite forcée", "Un arrêt maladie", "Une mutation à l’étranger")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-184-28", "184-03", "methodologie", "Accident de trajet", "unique", 6,
    "Trajet du travail : quel arrêt en route reste couvert ?",
    ["Acheter son pain"],
    ["Nécessité de la vie courante", "Trajet normal"],
    "Méthode",
    "Déposer un enfant à la crèche est aussi couvert.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Acheter son pain", "Dîner chez un ami", "Aller au cinéma", "Partir en week-end")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-184-29", "184-02", "sante-publique", "Accident du travail", "unique", 7,
    "Accident du travail non déclaré par l’employeur : quel délai a la victime ?",
    ["2 ans"],
    ["Directement à la caisse", "Certificat médical initial"],
    "Échéance",
    "L’employeur défaillant risque une amende.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+2 ans", "48 heures", "1 mois", "10 ans")))
C(Carte("v70-184-30", "184-03", "sante-publique", "Accident de trajet", "unique", 7,
    "Accident de trajet : quelle protection manque par rapport à l’accident du travail ?",
    ["Contre le licenciement"],
    ["Absence de suspension protégée", "Même caisse"],
    "Santé publique",
    "La faute inexcusable de l’employeur n’est pas invocable non plus.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Contre le licenciement", "Soins remboursés à 100 %", "Indemnités journalières", "Rente d’incapacité")))
C(Carte("v70-184-31", "184-04", "sante-publique", "Maladie professionnelle", "unique", 7,
    "Sciatique par hernie d’un manutentionnaire : quelle durée d’exposition exige le tableau ?",
    ["5 ans"],
    ["Tableau 98", "Port de charges lourdes"],
    "Repère",
    "Tableau 97 : vibrations du corps entier.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+5 ans", "6 mois", "20 ans", "40 ans")))
C(Carte("v70-184-32", "184-05", "sante-publique", "Santé au travail", "unique", 6,
    "Accident du travail : combien de temps a la caisse pour statuer sans enquête ?",
    ["30 jours"],
    ["Silence : prise en charge", "90 jours avec investigations"],
    "Durée",
    "L’employeur a 10 jours pour émettre des réserves.",
    ("Assurance maladie · Accident du travail, accident de trajet, maladie professionnelle : démarches", "https://www.ameli.fr"), saisie=unique("+30 jours", "2 jours", "10 jours", "5 ans")))
C(Carte("v70-184-33", "184-06", "sante-publique", "Incapacité", "unique", 7,
    "Séquelles d’accident du travail : à partir de quel taux verse-t-on une rente ?",
    ["10 %"],
    ["En dessous : capital unique", "Taux d’IPP"],
    "Proportion",
    "La rente dépend aussi du salaire antérieur.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+10 %", "1 %", "33 %", "80 %")))
C(Carte("v70-184-34", "184-07", "sante-publique", "Santé au travail", "unique", 7,
    "Dossier médical en santé au travail : l’employeur peut-il le consulter ?",
    ["Non, jamais"],
    ["Seul l’avis lui est transmis", "Secret médical"],
    "Principe",
    "Le salarié peut en obtenir une copie.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Non, jamais", "Oui, sur demande écrite", "Non, sauf accident grave", "Oui, après inaptitude")))
C(Carte("v70-184-35", "184-07", "sante-publique", "Santé au travail", "unique", 7,
    "Service de santé au travail : quel professionnel étudie l’ergonomie des postes ?",
    ["IPRP"],
    ["Équipe pluridisciplinaire", "Prévention technique"],
    "Acteur",
    "Intervenant en prévention des risques professionnels.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+IPRP", "Expert judiciaire", "Inspecteur du travail", "Délégué syndical")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-184-36", "184-02", "sante-publique", "Accident du travail", "unique", 7,
    "Accident du travail : qui rédige le certificat médical initial ?",
    ["Tout médecin"],
    ["Lésions décrites avec précision", "Durée des soins"],
    "Acteur",
    "Transmis à la caisse et au patient.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Tout médecin", "Médecin du travail seul", "Le collègue témoin", "L’inspecteur")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-184-37", "184-01", "sante-publique", "Accidents du travail", "unique", 7,
    "Entreprise de plus de 150 salariés : quelle tarification des accidents du travail ?",
    ["Individuelle"],
    ["Selon ses propres sinistres", "Incite à prévenir"],
    "Santé publique",
    "Moins de 20 : taux collectif.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Individuelle", "Collective", "À la charge de l’État", "Régionale")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-184-38", "184-05", "sante-publique", "Maladie professionnelle", "unique", 7,
    "Affection hors tableau : quel taux d’incapacité permet une reconnaissance ?",
    ["≥ 25 %"],
    ["Avis du CRRMP", "Lien direct et essentiel"],
    "Seuil",
    "Voie complémentaire de l’article L461-1.",
    ("Assurance maladie · Accident du travail, accident de trajet, maladie professionnelle : démarches", "https://www.ameli.fr"), saisie=unique("+≥ 25 %", "≥ 5 %", "≥ 66 %", "≥ 100 %")))
C(Carte("v70-184-39", "184-07", "sante-publique", "Santé au travail", "unique", 7,
    "Avis d’inaptitude : quel délai pour le contester ?",
    ["15 jours"],
    ["Conseil de prud’hommes", "Référé"],
    "Échéance",
    "Contre les éléments de nature médicale.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+15 jours", "48 heures", "6 mois", "2 ans")))
C(Carte("v71-184-01", "184-07", "sante-publique", "Deux médecins, un secret", "unique", 2,
    "Généraliste et médecin du travail : que faut-il pour échanger ?",
    ["Accord du patient"],
    ["Secret professionnel", "Lettre remise en main propre"],
    "Condition",
    "Le plus simple est de confier le courrier au salarié.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Accord du patient", "Ordre de l’employeur", "Avis du préfet", "Accord de la mutuelle")))
C(Carte("v71-184-02", "184-07", "sante-publique", "Poste impossible", "unique", 3,
    "Salarié déclaré inapte à son poste : que doit chercher l’employeur ?",
    ["Un reclassement"],
    ["Poste adapté", "Licenciement en dernier recours"],
    "Obligation",
    "Sans solution en un mois, le salaire reprend.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Un reclassement", "Une amende", "Un nouvel arrêt", "Une démission")))
C(Carte("v71-184-03", "184-07", "sante-publique", "Pas d’accord", "unique", 5,
    "Salarié en désaccord avec son inaptitude : qui saisir ?",
    ["Conseil de prud’hommes"],
    ["Dans les 15 jours", "Médecin inspecteur consulté"],
    "Juridiction",
    "L’employeur a le même droit de recours.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Conseil de prud’hommes", "Tribunal de police", "Ordre des médecins", "Préfecture")))
C(Carte("v71-184-04", "184-07", "sante-publique", "Chaise, écran, geste", "unique", 4,
    "Mal d’épaule d’une caissière : qui vient étudier son poste ?",
    ["IPRP"],
    ["Ergonome, toxicologue", "Équipe pluridisciplinaire"],
    "Professionnel",
    "Le médecin du travail coordonne son intervention.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+IPRP", "DRH", "Médecin conseil", "Kinésithérapeute de ville")))
C(Carte("v71-184-05", "184-06", "sante-publique", "Paye pendant l’arrêt", "unique", 4,
    "Accident du travail : quelle part du salaire touche-t-on le premier mois ?",
    ["60 % du salaire journalier"],
    ["Sans délai de carence", "Majoration ensuite"],
    "Montant",
    "L’arrêt maladie ordinaire donne moins.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+60 % du salaire journalier", "50 % du salaire journalier", "80 % du salaire journalier", "100 % du salaire journalier")))
C(Carte("v71-184-06", "184-06", "sante-publique", "Changement de taux", "unique", 5,
    "Accident du travail : à partir de quel jour les indemnités passent-elles à 80 % ?",
    ["Après 28 jours"],
    ["60 % avant", "Sans démarche du salarié"],
    "Jour",
    "Elles cessent à la consolidation.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Après 28 jours", "Après 3 jours", "Après 90 jours", "Après un an")))
C(Carte("v71-184-07", "184-06", "sante-publique", "État qui ne bouge plus", "unique", 4,
    "Que constate un certificat de consolidation ?",
    ["Stabilisation des lésions"],
    ["Séquelles possibles", "Taux d’IPP fixé ensuite"],
    "Constat",
    "La rechute reste possible après elle.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Stabilisation des lésions", "Guérison sans trace", "Reprise du sport", "Fin du contrat")))
C(Carte("v71-184-08", "184-06", "sante-publique", "Capital ou rente", "unique", 5,
    "Incapacité permanente : à partir de quel taux la rente remplace-t-elle le capital ?",
    ["10 %"],
    ["En dessous, somme unique", "Médecin-conseil"],
    "Taux",
    "Elle est versée à vie.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+10 %", "1 %", "25 %", "66 %")))
C(Carte("v71-184-09", "184-04", "sante-publique", "Sans avoir à prouver", "unique", 1,
    "Toutes les cases d’un tableau du régime général sont cochées : quel avantage juridique ?",
    ["Présomption d’origine"],
    ["Imputabilité", "CPAM"],
    "Conséquence",
    "Le salarié n’a pas à démontrer le lien.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Présomption d’origine", "Indemnité triplée", "Retraite d’office", "Secret levé")))
C(Carte("v71-184-10", "184-04", "sante-publique", "Lire un tableau", "unique", 1,
    "Tableau du code de la Sécurité sociale : en combien de parties se présente-t-il ?",
    ["3"],
    ["Maladie, délai, travaux", "Régime général ou agricole"],
    "Nombre",
    "Maladie, délai, liste des travaux.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+3", "1", "7", "10")))
C(Carte("v71-184-11", "184-04", "sante-publique", "Une latence démesurée", "unique", 2,
    "Ancien calorifugeur, cancer de la plèvre : jusqu’à combien d’années après l’exposition est-il indemnisé ?",
    ["40 ans"],
    ["Tableau 30", "Latence très longue"],
    "Délai",
    "C’est l’un des délais les plus longs des tableaux.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+40 ans", "2 ans", "6 mois", "15 ans")))
C(Carte("v71-184-12", "184-04", "sante-publique", "Porter pendant des années", "unique", 2,
    "Hernie discale L5-S1 d’un déménageur : combien d’années de port de charges ?",
    ["5 ans"],
    ["Tableau 98", "Topographie concordante"],
    "Durée",
    "Le conflit doit correspondre à la douleur.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+5 ans", "1 mois", "20 ans", "30 ans")))
C(Carte("v71-184-13", "184-04", "sante-publique", "Le bon repère de date", "unique", 3,
    "Délai de prise en charge : à quel moment s’arrête le compte ?",
    ["La première constatation médicale"],
    ["Certificat ou examen daté", "Après la fin d’exposition"],
    "Repère",
    "Un ancien examen daté peut servir de preuve.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+La première constatation médicale", "La guérison", "La date d’embauche", "Le départ définitif en retraite")))
C(Carte("v71-184-14", "184-01", "sante-publique", "Qui paie l’accident", "unique", 1,
    "Accidents du travail : quelle ressource alimente la caisse qui les indemnise ?",
    ["Cotisations des employeurs"],
    ["Taux selon le risque", "Aucune part salariale"],
    "Ressource",
    "Le salarié ne verse rien pour cette branche.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Cotisations des employeurs", "TVA", "Cotisations des salariés", "Dons des mutuelles")))
C(Carte("v71-184-15", "184-01", "sante-publique", "Chacun paie ses accidents", "unique", 3,
    "Usine de 400 personnes : comment est fixé son taux de cotisation accidents ?",
    ["Tarification individuelle"],
    ["Coût réel des sinistres", "Prévention encouragée"],
    "Mode de calcul",
    "Le taux suit le coût réel des sinistres.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Tarification individuelle", "Tarification collective", "Tarification au forfait national", "Tarification selon le bénéfice")))
C(Carte("v71-184-16", "184-07", "prises-en-charge", "Pendant l’arrêt", "unique", 1,
    "Quelle visite peut se tenir pendant l’arrêt de travail lui-même ?",
    ["Visite de pré-reprise"],
    ["Aménagements anticipés", "À l’initiative du salarié"],
    "Visite",
    "Elle anticipe aménagements, reclassement ou formation.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Visite de pré-reprise", "Visite de reprise", "Visite d’embauche", "Visite de mi-carrière")))
C(Carte("v71-184-17", "184-07", "sante-publique", "Une mission de prévention", "unique", 1,
    "Quelle mission exclusive la loi confie-t-elle au médecin du travail ?",
    ["Prévenir l’altération de la santé"],
    ["Conseil de l’employeur", "Indépendance"],
    "Mission",
    "Il conseille employeur et salariés, sans rôle de contrôle.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Prévenir l’altération de la santé", "Contrôler les arrêts maladie", "Soigner les salariés malades", "Fixer le taux d’invalidité")))
C(Carte("v71-184-18", "184-07", "prises-en-charge", "Qui peut appeler", "unique", 2,
    "Qui, avec le salarié et le service médical, peut demander la pré-reprise ?",
    ["Médecin traitant"],
    ["Arrêt de plus d’un mois", "Pas l’entreprise"],
    "Demandeur",
    "L’entreprise ne peut pas la demander.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Médecin traitant", "L’employeur", "Délégué syndical", "Inspecteur du travail")))
C(Carte("v71-184-19", "184-07", "sante-publique", "Sortir du cabinet", "unique", 3,
    "Le médecin du travail peut-il rester dans son cabinet toute la semaine ?",
    ["Non, un tiers-temps est requis"],
    ["Étude des postes", "Visites d’ateliers"],
    "Réponse",
    "Il étudie les postes et participe aux comités sociaux.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Non, un tiers-temps est requis", "Oui, si l’employeur l’accepte", "Oui, dans les petites entreprises", "Oui, en télétravail")))
C(Carte("v71-184-20", "184-07", "prises-en-charge", "Un dossier fermé", "unique", 1,
    "Un chef d’entreprise peut-il lire les données du service de santé au travail ?",
    ["Non, jamais"],
    ["Secret professionnel", "Avis sans diagnostic"],
    "Réponse",
    "Il reçoit seulement l’avis d’aptitude et les aménagements.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+Non, jamais", "Oui, avec un motif", "Oui, après une inaptitude", "Oui, pour les accidents")))
C(Carte("v71-184-21", "184-07", "seuils", "Contester vite", "unique", 3,
    "Salarié déclaré inapte : combien de temps pour saisir les prud’hommes ?",
    ["15 jours"],
    ["Référé", "Médecin inspecteur du travail"],
    "Délai",
    "Le conseil peut confier l’instruction au médecin inspecteur du travail.",
    ("INRS · Tableaux des maladies professionnelles ; visites de reprise et de pré-reprise (loi du 2 août 2021)", "https://www.inrs.fr"), saisie=unique("+15 jours", "48 heures", "3 mois", "1 an")))
C(Carte("v71-184-22", "184-06", "prises-en-charge", "Mieux payé qu’en maladie", "unique", 1,
    "Arrêt après accident du travail : que verse la caisse au salarié ?",
    ["Indemnités journalières majorées"],
    ["Sans carence", "Taux plus élevé après un mois"],
    "Versement",
    "Pas de jour de carence, et un taux relevé après 28 jours.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Indemnités journalières majorées", "Salaire intégral de l’employeur", "Pension d’invalidité", "Allocation adulte handicapé")))
C(Carte("v71-184-23", "184-06", "sante-publique", "Après la consolidation", "unique", 2,
    "Séquelles d’un accident du travail : quel praticien propose le taux d’incapacité ?",
    ["Le médecin-conseil"],
    ["Certificat final", "Contestation possible"],
    "Personne",
    "Il examine le salarié après le certificat final.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Le médecin-conseil", "L’inspecteur du travail", "Le chirurgien opérateur", "Le directeur des ressources humaines")))
C(Carte("v71-184-24", "184-06", "sante-publique", "Qui notifie la rente", "unique", 2,
    "De quel organisme vient le courrier fixant l’incapacité permanente ?",
    ["Caisse d’assurance maladie"],
    ["Consolidation", "Recours en deux mois"],
    "Organisme",
    "Le salarié peut le contester dans les deux mois.",
    ("Code de la sécurité sociale · Livre IV, accidents du travail et maladies professionnelles (articles L.411-1, L.411-2, L.461-1)", "https://www.legifrance.gouv.fr"), saisie=unique("+Caisse d’assurance maladie", "Pôle emploi", "Conseil de prud’hommes", "Inspection du travail")))
