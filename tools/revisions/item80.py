"""Item 80 · Dopage et conduites dopantes."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

MS = ("Collège de médecine du sport · Référentiel, item 80 Dopage et conduites dopantes", "https://www.sfmes.org")
AMA = ("AMA · Liste des interdictions (mise à jour annuelle) ; Code du sport L232-1 et suivants ; AFLD", "https://www.wada-ama.org")

LOT = Lot(items=[80], theme={80: "prevention"}, icone={80: "drug"}, etiquette={80: "Dopage et conduites dopantes"})
C = LOT.cartes.append

C(Carte("dopg-definition", "80-01", "sante-publique", "Dopage et conduite dopante", "match", 2,
    "Dopage et conduites dopantes : associez chaque terme à sa définition.",
    ["Dopage → produit interdit en compétition sportive"],
    ["Conduite dopante", "Sportif"],
    "Sport ou vie courante",
    "Dopage : utilisation, par un sportif, de substances ou méthodes interdites figurant sur la liste de l’Agence mondiale antidopage (AMA), ou violation des règles antidopage (refus de contrôle, manquements de localisation, détention, trafic). Conduite dopante : consommation d’un produit pour affronter un obstacle réel ou ressenti (examen, travail, entretien) ou améliorer ses performances, dans tout domaine de la vie, hors cadre sportif (psychostimulants chez l’étudiant, anabolisants pour l’apparence).",
    MS, saisie=appariement(("Dopage", "Produit interdit chez le sportif"), ("Conduite dopante", "Améliorer ses performances au quotidien"), ("AUT", "Autorisation d’usage thérapeutique"))))
C(Carte("dopg-criteres", "80-02", "methodologie", "Critères d’inscription sur la liste", "multi", 3,
    "Critères pour inscrire une substance sur la liste de l’AMA ?",
    ["Amélioration de la performance"],
    ["Dangerosité", "Éthique"],
    "Deux critères sur trois",
    "Une substance ou méthode est inscrite sur la liste de l’AMA si elle remplit au moins deux des trois critères : potentiel d’amélioration de la performance sportive, risque réel ou potentiel pour la santé, contraire à l’esprit sportif ; ou si elle masque l’usage d’autres produits. La liste est mise à jour chaque année (entrée en vigueur le 1er janvier), distinguant les produits interdits en permanence et ceux interdits seulement en compétition, et certains sports.",
    AMA, saisie=multiple("+Amélioration de la performance", "+Risque pour la santé", "+Contraire à l’esprit sportif", "Prix élevé du produit", "Origine étrangère du produit")))
C(Carte("dopg-substances", "80-03", "medicaments", "Principales substances dopantes", "sort", 3,
    "Classez chaque produit : interdit en permanence ou seulement en compétition ?",
    ["Permanence : EPO"],
    ["Stimulants", "Anabolisants"],
    "Liste AMA",
    "Interdits en permanence : agents anabolisants (stéroïdes androgènes), hormones peptidiques et facteurs de croissance (EPO, hormone de croissance, hCG chez l’homme), β2-agonistes (sauf salbutamol, salmétérol, formotérol inhalés aux doses autorisées), modulateurs hormonaux et métaboliques (insuline, antiestrogènes), diurétiques et agents masquants, méthodes (manipulation sanguine, autotransfusion, dopage génétique). Interdits en compétition : stimulants (amphétamines, cocaïne, éphédrine), narcotiques (morphiniques), cannabinoïdes, glucocorticoïdes par voie systémique ou injectable.",
    AMA, saisie=tri("En permanence", "En compétition", a=["EPO", "Stéroïdes anabolisants", "Diurétiques", "Autotransfusion"], b=["Amphétamines", "Cannabis", "Corticoïdes injectables", "Morphine"])))
C(Carte("dopg-formes", "80-04", "sante-publique", "Formes de dopage", "multi", 3,
    "Diverses formes de dopage ?",
    ["Dopage sanguin"],
    ["Méthodes interdites", "Manipulations"],
    "Produits et méthodes",
    "Formes : dopage pharmacologique (substances), sanguin (EPO, transfusions autologues ou homologues), génétique (transfert de gènes, édition génomique), méthodes de manipulation (falsification d’échantillons urinaires, perfusions de plus de 100 mL par 12 heures sauf soins hospitaliers), dopage technologique (matériel non réglementaire, moteurs dissimulés). Conduites dopantes hors sport : psychostimulants, anabolisants en salle de musculation, compléments contaminés.",
    AMA, saisie=multiple("+Dopage sanguin", "+Dopage génétique", "+Falsification d’échantillon", "Hydratation orale", "Entraînement en altitude naturelle")))
C(Carte("dopg-prevalence", "80-05", "sante-publique", "Prévalence du dopage", "single", 3,
    "Prévalence du dopage selon les contrôles et les enquêtes ?",
    ["Sous-estimée par les contrôles"],
    ["≈ 1 % de contrôles positifs", "Enquêtes anonymes"],
    "Iceberg",
    "Les contrôles antidopage ne sont positifs que dans environ 1 à 2 % des cas, mais les enquêtes anonymes suggèrent une prévalence bien supérieure chez les sportifs de haut niveau (jusqu’à 30-40 % dans certaines études), et les conduites dopantes sont fréquentes chez les amateurs, les adolescents et en salle de musculation. La prévalence réelle reste mal connue.",
    MS, saisie=unique("+Sous-estimée par les contrôles", "Égale aux contrôles", "Nulle chez les amateurs", "Supérieure à 90 % des sportifs")))
C(Carte("dopg-organisation", "80-06", "sante-publique", "Organisation de la lutte antidopage", "match", 3,
    "Associez chaque organisme à son rôle.",
    ["AMA → liste des interdictions"],
    ["AFLD", "AMPD"],
    "Acteurs",
    "Agence mondiale antidopage (AMA, 1999) : code mondial et liste des interdictions. Agence française de lutte contre le dopage (AFLD, autorité publique indépendante) : contrôles, analyses (laboratoire), sanctions, autorisations d’usage thérapeutique, prévention. Antennes médicales de prévention du dopage (AMPD) : consultations ouvertes et anonymes, prise en charge et prévention. Le médecin qui décèle des signes de dopage doit refuser de délivrer un certificat de non-contre-indication, informer le patient des risques, et transmettre obligatoirement à l’antenne médicale (article L232-3 du Code du sport, dans le respect du secret).",
    AMA, saisie=appariement(("AMA", "Liste mondiale des interdictions"), ("AFLD", "Contrôles et sanctions en France"), ("AMPD", "Consultation de prévention et de soin"))))
C(Carte("dopg-medecin", "80-06", "prises-en-charge", "Obligations du médecin face au dopage", "multi", 3,
    "Obligations du médecin qui suspecte un dopage ?",
    ["Transmettre à l’antenne médicale"],
    ["Information", "Aptitude"],
    "Code du sport",
    "Article L232-3 du Code du sport : le médecin qui constate des signes évoquant un dopage doit refuser la délivrance des certificats de non-contre-indication, informer le patient des risques, lui proposer de l’orienter vers une antenne médicale de prévention du dopage (AMPD) et transmettre obligatoirement ses constatations au médecin responsable de l’antenne (données nominatives, secret médical préservé). Il ne dénonce pas le sportif à la police ni à la fédération.",
    AMA, saisie=multiple("+Transmettre ses constatations à l’AMPD", "+Informer le patient des risques", "+Refuser le certificat d’aptitude", "Dénoncer le sportif à sa fédération", "Prévenir la police")))
C(Carte("dopg-champ", "80-07", "sante-publique", "Champ de la réglementation antidopage", "single", 3,
    "À qui s’applique la réglementation antidopage française ?",
    ["Tout sportif en compétition ou entraînement"],
    ["Licenciés", "Manifestations autorisées"],
    "Pas seulement l’élite",
    "La réglementation antidopage s’applique à tout sportif participant à une manifestation sportive organisée ou autorisée par une fédération, ou s’y préparant, qu’il soit professionnel ou amateur, licencié ou non, ainsi qu’à son entourage (prescription, administration, incitation, trafic : délits pénaux). Les sportifs du groupe cible doivent transmettre leur localisation pour les contrôles inopinés.",
    MS, saisie=unique("+Tout sportif licencié ou en compétition", "Sportifs professionnels", "Seulement les athlètes olympiques", "Seulement les majeurs")))
C(Carte("dopg-prescription", "80-08", "medicaments", "Prescription chez le sportif", "multi", 2,
    "Prescription chez un sportif licencié : bonnes pratiques ?",
    ["Vérifier la liste des interdictions"],
    ["AUT", "Pictogramme sur la boîte"],
    "Règlement antidopage",
    "Avant toute prescription chez un sportif : vérifier le statut du médicament (liste de l’AMA, base de données de l’AFLD ou du ministère, pictogramme « sport » sur la boîte indiquant une substance à surveiller), préférer une alternative autorisée, sinon demander une autorisation d’usage thérapeutique (AUT) auprès de l’AFLD si le traitement est indispensable, et informer le sportif (il est responsable de ce qu’il absorbe). Pièges : corticoïdes injectables, β2-agonistes hors doses autorisées, pseudoéphédrine, diurétiques, certains collyres ou compléments alimentaires contaminés.",
    AMA, saisie=multiple("+Vérifier la liste des interdictions", "+Demander une AUT si indispensable", "+Informer le sportif", "Ne rien prescrire aux sportifs", "Ignorer les compléments alimentaires")))
C(Carte("dopg-pseudoephedrine", "80-08", "medicaments", "Médicaments pièges", "single", 3,
    "Médicament courant contenant un stimulant interdit en compétition ?",
    ["Pseudoéphédrine (décongestionnant)"],
    ["Rhume", "Seuil urinaire"],
    "Automédication",
    "La pseudoéphédrine, vasoconstricteur présent dans des décongestionnants contre le rhume, est un stimulant interdit en compétition au-delà d’un seuil urinaire. D’autres pièges : corticoïdes injectables (infiltration) en compétition, diurétiques (agents masquants, interdits en permanence), salbutamol au-delà des doses inhalées autorisées. Le paracétamol et l’ibuprofène ne sont pas interdits.",
    AMA, saisie=unique("+Pseudoéphédrine", "Paracétamol", "Ibuprofène", "Oméprazole")))
C(Carte("dopg-risques", "80-09", "complications", "Risques du dopage", "match", 3,
    "Associez chaque produit à son risque principal.",
    ["EPO → thromboses"],
    ["Stéroïdes anabolisants", "Stimulants"],
    "Iatrogénie",
    "EPO et transfusions : polyglobulie, hyperviscosité, thromboses artérielles et veineuses. Stéroïdes anabolisants : atteinte hépatique (cholestase, adénomes), dyslipidémie, cardiomyopathie, infertilité et atrophie testiculaire, gynécomastie, virilisation chez la femme, troubles de l’humeur et agressivité, ruptures tendineuses. Stimulants (amphétamines, cocaïne) : troubles du rythme, infarctus, coup de chaleur, dépendance. Hormone de croissance : acromégalie, diabète. Diurétiques : déshydratation, hypokaliémie. Risques sociaux et psychologiques : dépendance, sanctions.",
    MS, saisie=appariement(("EPO", "Thromboses"), ("Stéroïdes anabolisants", "Atrophie testiculaire"), ("Amphétamines", "Troubles du rythme, coup de chaleur"), ("Diurétiques", "Hypokaliémie"))))
C(Carte("dopg-prevention", "80-10", "sante-publique", "Prévention du dopage", "multi", 3,
    "Principes de la politique de prévention du dopage ?",
    ["Éducation des jeunes sportifs"],
    ["Ligne d’aide", "Entourage"],
    "Prévenir",
    "Prévention : éducation et information des sportifs dès le plus jeune âge et de leur entourage (entraîneurs, parents, médecins), programmes de l’AFLD, numéro d’appel anonyme Écoute Dopage, AMPD, formation des professionnels de santé à la prescription chez le sportif, lutte contre les compléments alimentaires contaminés, promotion des valeurs du sport. Repérage des conduites dopantes en population générale (étudiants, travailleurs).",
    MS, saisie=multiple("+Éducation des jeunes sportifs", "+Numéro Écoute Dopage", "+Formation des prescripteurs", "Suppression des contrôles", "Promotion des compléments non contrôlés")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "dopg-definition": "edn-080-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 21) ---
C(Carte("dopg-a-pre1", "080-08", "medicaments", "Prescription chez un sportif", "multiple", 3,
    "Prescription à un sportif : produits à surveiller ?",
    ["Pseudoéphédrine", "Corticoïdes systémiques", "Bêta-2 agonistes hors doses autorisées"],
    ["Liste", "Compétition"],
    "Dopage",
    "Repérer le pictogramme « sport » sur la boîte et consulter la liste de l’AMA. La pseudoéphédrine, vasoconstricteur présent dans des décongestionnants contre le rhume, est un stimulant interdit en compétition au-delà d’un seuil urinaire. Bêta-2 agonistes (salbutamol) interdits au-delà des doses inhalées autorisées. Sinon, demander une autorisation d’usage thérapeutique.",
    AMA, saisie=multiple("+Pseudoéphédrine", "+Corticoïdes systémiques", "+Bêta-2 agonistes hors doses autorisées", "Paracétamol", "Amoxicilline")))
C(Carte("dopg-a-pre2", "080-08", "medicaments", "Autorisation d’usage thérapeutique", "unique", 2,
    "Sportif nécessitant un produit interdit : démarche ?",
    ["Autorisation d’usage thérapeutique"],
    ["AUT", "Agence"],
    "Démarche",
    "Faute d’alternative autorisée, le médecin demande une autorisation d’usage thérapeutique (AUT) auprès de l’AFLD ou de la fédération internationale.",
    AMA, saisie=unique("+Autorisation d’usage thérapeutique", "Certificat de non-contre-indication", "Déclaration à la CPAM", "Arrêt de la compétition à vie")))
C(Carte("dopg-a-pre3", "080-08", "medicaments", "Pictogramme sport", "truefalse", 3,
    "Médicament et sportif : vrai ou faux ?",
    ["Évaluer"],
    ["Boîte", "Rhume"],
    "Repérage",
    "Le pictogramme « sport » sur la boîte indique une substance à surveiller. La pseudoéphédrine des décongestionnants est interdite en compétition au-delà d’un seuil urinaire. Le salbutamol inhalé est autorisé dans les limites de dose.",
    AMA, saisie=vrai_faux("V Pictogramme signalant une substance à surveiller | Pictogramme garantissant l’absence de risque", "V Pseudoéphédrine interdite au-delà d’un seuil | Pseudoéphédrine libre quelle que soit la dose", "V Salbutamol inhalé autorisé en dose limitée | Salbutamol inhalé interdit même à faible dose")))
C(Carte("dopg-a-def1", "080-01", "sante-publique", "Dopage et conduite dopante", "match", 3,
    "Dopage, notion et définition : appariez.",
    ["Appariement"],
    ["Sport", "AMA"],
    "Définitions",
    "Dopage : usage de substances ou méthodes interdites figurant sur la liste de l’Agence mondiale antidopage, ou violation des règles antidopage (refus de contrôle, manquements de localisation). Conduite dopante : consommation d’un produit pour affronter un obstacle réel ou ressenti (examen, travail), hors cadre sportif.",
    AMA, saisie=appariement(("Dopage", "Liste de l’AMA"), ("Conduite dopante", "Affronter un obstacle"), ("Refus de contrôle", "Violation des règles"))))
C(Carte("dopg-a-def2", "080-01", "sante-publique", "Violations antidopage", "multiple", 3,
    "Violations des règles antidopage ?",
    ["Refus de contrôle", "Manquements de localisation", "Présence d’une substance interdite"],
    ["Sportif", "Agence"],
    "Dopage",
    "Constituent une violation : présence d’une substance interdite, usage d’une méthode interdite, refus de contrôle, manquements aux obligations de localisation, falsification, trafic.",
    AMA, saisie=multiple("+Refus de contrôle", "+Manquements de localisation", "+Présence d’une substance interdite", "Prise de paracétamol", "Consultation d’un médecin du sport")))
C(Carte("dopg-a-def3", "080-01", "sante-publique", "Conduite dopante", "unique", 2,
    "Étudiant prenant un psychostimulant avant un concours : terme ?",
    ["Conduite dopante"],
    ["Examen", "Performance"],
    "Définition",
    "La conduite dopante est la consommation d’un produit pour affronter un obstacle réel ou ressenti, hors cadre sportif (examen, travail).",
    AMA, saisie=unique("+Conduite dopante", "Dopage sportif", "Pharmacodépendance", "Usage thérapeutique")))
C(Carte("dopg-a-qua1", "080-02", "sante-publique", "Inscription sur la liste AMA", "multiple", 3,
    "Inscription d’une substance sur la liste AMA : critères ?",
    ["Améliore la performance", "Risque pour la santé", "Contraire à l’esprit sportif"],
    ["Deux sur trois", "Masquage"],
    "Liste",
    "Une substance ou méthode est inscrite sur la liste de l’AMA si elle remplit au moins deux des trois critères (amélioration de la performance, risque pour la santé, contraire à l’esprit sportif), ou si elle masque l’usage d’autres produits.",
    AMA, saisie=multiple("+Améliore la performance", "+Risque pour la santé", "+Contraire à l’esprit sportif", "Coût élevé", "Origine naturelle")))
C(Carte("dopg-a-qua2", "080-02", "sante-publique", "Liste AMA", "truefalse", 3,
    "Liste de l’AMA : vrai ou faux ?",
    ["Évaluer"],
    ["Annuelle", "Compétition"],
    "Liste",
    "La liste est mise à jour chaque année, avec entrée en vigueur le 1er janvier ; elle distingue les produits interdits en permanence et ceux interdits seulement en compétition.",
    AMA, saisie=vrai_faux("V Mise à jour chaque année | Fixée pour dix ans", "V Entrée en vigueur au 1er janvier | Entrée en vigueur au 1er juillet", "V Distingue hors compétition et compétition | Interdictions identiques hors et en compétition")))
C(Carte("dopg-a-pre4", "080-10", "sante-publique", "Prévention du dopage", "multiple", 3,
    "Lutte antidopage : actions de prévention ?",
    ["Information des jeunes sportifs", "Lutte contre les compléments contaminés", "Promotion des valeurs du sport"],
    ["AFLD", "Prévention"],
    "Prévention",
    "Prévention : information des sportifs dès le plus jeune âge, promotion des valeurs du sport, lutte contre les compléments alimentaires contaminés, programmes de l’AFLD, repérage des conduites dopantes en population générale.",
    MS, saisie=multiple("+Information des jeunes sportifs", "+Lutte contre les compléments contaminés", "+Promotion des valeurs du sport", "Autorisation des compléments sans contrôle", "Suppression des contrôles")))
C(Carte("dopg-a-pre5", "080-10", "sante-publique", "Compléments alimentaires", "unique", 3,
    "Contrôle positif involontaire chez un sportif : source fréquente ?",
    ["Complément alimentaire contaminé"],
    ["Prévention", "Étiquette"],
    "Prévention",
    "Des compléments alimentaires peuvent contenir des substances interdites non déclarées ; la prévention passe par l’information et des produits certifiés.",
    MS, saisie=unique("+Complément alimentaire contaminé", "Eau du robinet", "Vaccin antigrippal", "Crème solaire")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("dopg-c-app1", "080-07", "sante-publique", "Champ de la réglementation antidopage", "truefalse", 3,
    "Réglementation antidopage : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sportif", "Code du sport"],
    "Champ",
    "Elle s’applique à tout sportif participant ou se préparant à une compétition autorisée par une fédération, qu’il soit professionnel ou amateur, ainsi qu’à son entourage (délits pénaux de trafic ou d’administration) ; les sportifs du groupe cible transmettent leur localisation pour les contrôles inopinés.",
    MS, saisie=vrai_faux("V Amateurs concernés | Professionnels seulement", "V Entourage passible de délits | Entourage hors champ", "V Localisation pour le groupe cible | Localisation pour chaque licencié")))
C(Carte("dopg-c-ris1", "080-09", "complications", "Risques des produits dopants", "match", 3,
    "Produit dopant et risque : appariez.",
    ["Appariement"],
    ["Santé", "Sport"],
    "Risques",
    "Stéroïdes anabolisants : atteinte hépatique, virilisation chez la femme, ruptures tendineuses, troubles cardiovasculaires. EPO et transfusions : thromboses. Hormone de croissance : acromégalie, diabète. Risques sociaux : sanctions, dépendance.",
    MS, saisie=appariement(("Anabolisants", "Ruptures tendineuses"), ("EPO", "Thromboses"), ("Hormone de croissance", "Acromégalie"))))
C(Carte("dopg-c-for1", "080-04", "medicaments", "Méthodes interdites", "multiple", 3,
    "Méthodes dopantes interdites ?",
    ["Transfusion autologue", "Perfusion > 100 mL par 12 h", "Transfert de gènes"],
    ["Liste", "Sport"],
    "Méthodes",
    "Méthodes interdites : manipulation sanguine (transfusions autologues), perfusions de plus de 100 mL par 12 heures sauf soins hospitaliers, dopage génétique (transfert de gènes, édition génomique). Conduites dopantes hors sport : anabolisants en salle de musculation.",
    AMA, saisie=multiple("+Transfusion autologue", "+Perfusion > 100 mL par 12 h", "+Transfert de gènes", "Hydratation orale", "Massage")))
C(Carte("dopg-c-sub1", "080-03", "medicaments", "Bêta-2 agonistes et sport", "truefalse", 4,
    "Substances dopantes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Liste", "Asthme"],
    "Substances",
    "Interdits : anabolisants, hormones peptidiques et facteurs de croissance (EPO, hormone de croissance), β2-agonistes sauf salbutamol et formotérol inhalés aux doses autorisées, glucocorticoïdes par voie systémique en compétition, diurétiques (masquants).",
    AMA, saisie=vrai_faux("V Salbutamol inhalé autorisé à dose limitée | Salbutamol inhalé interdit même à faible dose", "V Corticoïdes systémiques interdits en compétition | Corticoïdes systémiques autorisés en compétition", "V Diurétiques : agents masquants | Diurétiques : agents autorisés")))
C(Carte("dopg-c-pre1", "080-05", "sante-publique", "Prévalence du dopage", "truefalse", 3,
    "Prévalence du dopage : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Contrôles", "Enquêtes"],
    "Épidémiologie",
    "Les contrôles antidopage ne sont positifs que dans environ 1 à 2 % des cas, mais les enquêtes anonymes suggèrent une prévalence bien supérieure chez les sportifs de haut niveau (jusqu’à 30-40 % dans certaines études) ; conduites dopantes fréquentes chez les amateurs (salle de musculation) ; prévalence réelle mal connue.",
    AMA, saisie=vrai_faux("V Contrôles positifs ≈ 1 à 2 % | Contrôles positifs ≈ 30 à 40 %", "V Prévalence réelle sous-estimée | Prévalence réelle surestimée par les contrôles", "V Amateurs concernés | Amateurs épargnés")))
C(Carte("dopg-c-org1", "080-06", "sante-publique", "Organisation antidopage", "match", 3,
    "Organisme et rôle : appariez.",
    ["Appariement"],
    ["Sport", "Règles"],
    "Organisation",
    "Agence mondiale antidopage : établit la liste des interdictions. Agence française de lutte contre le dopage : autorité publique indépendante, contrôles et autorisations d’usage thérapeutique. Médecin : article L232-3 du Code du sport, oriente vers une antenne médicale ; il ne dénonce pas le sportif à la police ni à la fédération.",
    MS, saisie=appariement(("AMA", "Liste des interdictions"), ("AFLD", "Contrôles en France"), ("Médecin", "Orientation vers une antenne"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("dopg-e3-form1", "080-04", "sante-publique", "Dopage : formes", "match", 2,
    "Substance ou méthode dopante et effet recherché : appariez.",
    ["Appariement"],
    ["Sport", "Dopage"],
    "Effets",
    "Formes de dopage : substances (EPO et transfusions : transport d’oxygène ; stéroïdes anabolisants : masse musculaire ; stimulants (amphétamines) : vigilance ; bêtabloquants : précision dans les sports d’adresse ; diurétiques : perte de poids et masquage ; hormone de croissance), méthodes (dopage sanguin, manipulation des échantillons, dopage génétique) ; liste de l’AMA.",
    AMA, saisie=appariement(("EPO", "Transport de l’oxygène"), ("Stéroïdes anabolisants", "Masse musculaire"), ("Bêtabloquants", "Sports d’adresse"), ("Diurétiques", "Masquage"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("dopg-k3-form1", "080-04", "sante-publique", "Formes de dopage", "truefalse", 2,
    "Formes de dopage : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sport", "Produits"],
    "Dopage",
    "Le dopage inclut les substances interdites (anabolisants, EPO, stimulants) mais aussi les méthodes de manipulation (transfusion, perfusions de plus de 100 mL par 12 heures sauf soins hospitaliers, falsification d’échantillons urinaires, édition génomique) et le dopage technologique (matériel non réglementaire, moteurs dissimulés) ; conduites dopantes hors sport : anabolisants en salle de musculation, psychostimulants pour les examens.",
    AMA, saisie=vrai_faux("V Perfusions > 100 mL par 12 h interdites hors soins | Perfusions autorisées sans limite", "V Falsification d’échantillons : dopage | Falsification d’échantillons : simple fraude administrative", "F Conduites dopantes limitées au sport | Conduites dopantes aussi hors sport")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-080-01", "080-03", "medicaments", "Dopage", "unique", 7,
    "Produit masquant classique : lequel ?",
    ["Furosémide"],
    ["Dilue les urines", "Perte de poids rapide"],
    "Traitement",
    "Interdit en tout temps.",
    ("AMA · Liste des interdictions (mise à jour annuelle) ; Code du sport L232-1 et suivants ; AFLD", "https://www.wada-ama.org"), saisie=unique("+Furosémide", "Paracétamol", "Oméprazole", "Fer")))
C(Carte("v70-080-02", "080-09", "complications", "Dopage", "unique", 7,
    "EPO : quel paramètre sanguin doit alerter ?",
    ["Hématocrite élevé"],
    ["Hyperviscosité, thromboses", "Passeport biologique"],
    "Complication",
    "Réticulocytes variables.",
    ("Collège de médecine du sport · Référentiel, item 80 Dopage et conduites dopantes", "https://www.sfmes.org"), saisie=unique("+Hématocrite élevé", "Plaquettes basses", "Leucocytes hauts", "VGM bas")))
C(Carte("v71-080-01", "080-09", "complications", "Anabolisants", "unique", 6,
    "Homme sous stéroïdes anabolisants : que devient le spermogramme ?",
    ["Azoospermie"],
    ["Freinage de l’axe", "Testicules petits"],
    "Résultat",
    "Les androgènes exogènes freinent LH et FSH : atrophie testiculaire et arrêt de la spermatogenèse, souvent réversible en quelques mois.",
    ("Collège de médecine du sport · Référentiel, item 80 Dopage et conduites dopantes", "https://www.sfmes.org"), saisie=unique("+Azoospermie", "Hyperspermie", "Aucun changement", "Sperme infecté")))
C(Carte("v71-080-02", "080-09", "complications", "Hormone de croissance", "unique", 7,
    "Dopage à l’hormone de croissance : quelle maladie endocrinienne imite-t-il ?",
    ["Acromégalie"],
    ["Mains et visage élargis", "Diabète"],
    "Maladie",
    "Élargissement des extrémités, diabète, HTA et cardiomyopathie : le tableau d’un excès de GH.",
    ("Collège de médecine du sport · Référentiel, item 80 Dopage et conduites dopantes", "https://www.sfmes.org"), saisie=unique("+Acromégalie", "Maladie d’Addison", "Hyperthyroïdie", "Hypoparathyroïdie")))
