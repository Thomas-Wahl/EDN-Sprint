"""Item 5 · Responsabilités médicales ; gestion des erreurs et des plaintes ; aléa thérapeutique."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CML = ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr")
L2002 = ("Loi n° 2002-303 du 4 mars 2002 relative aux droits des malades (art. L. 1142-1 et suivants CSP)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006171028")
HASR = ("HAS · Gestion des risques et sécurité du patient : erreur humaine, barrières, culture de sécurité", "https://www.has-sante.fr")

LOT = Lot(items=[5], theme={5: "prevention"}, icone={5: "ethics"}, etiquette={5: "Responsabilités"})
C = LOT.cartes.append

C(Carte("rmed-sanction", "5-01", "sante-publique", "Sanction ou indemnisation", "sort", 1,
    "Responsabilité de sanction ou d’indemnisation ?",
    ["Pénale : sanction"],
    ["Punir", "Réparer"],
    "Deux finalités",
    "Responsabilités de sanction (punir une faute, personnelles, non assurables) : pénale et disciplinaire. Responsabilités d’indemnisation (réparer un dommage, assurables) : civile (exercice libéral, établissements privés) et administrative (établissements publics). Une même affaire peut engager plusieurs responsabilités simultanément.",
    CML, saisie=tri("Sanction", "Indemnisation", a=["Responsabilité pénale", "Responsabilité disciplinaire"], b=["Responsabilité civile", "Responsabilité administrative"])))
C(Carte("rmed-penale", "5-02", "sante-publique", "Responsabilité pénale", "multi", 1,
    "Responsabilité pénale du médecin : vrais énoncés ?",
    ["Infraction, sanction personnelle, non assurable"],
    ["Infraction", "Prison"],
    "Pénale",
    "La responsabilité pénale sanctionne une infraction prévue par le Code pénal (homicide ou blessures involontaires, non-assistance à personne en péril, violation du secret professionnel, faux certificat, mise en danger d’autrui…). Elle est personnelle (pas de substitution par l’employeur) et non assurable. Juridiction : tribunal de police, tribunal correctionnel ou cour d’assises. Peines : amende, emprisonnement, interdiction d’exercer. Prescription : 6 ans pour les délits (depuis 2017), 20 ans pour les crimes.",
    CML, saisie=multiple("+Elle sanctionne une infraction du Code pénal", "+Elle est personnelle", "+Elle n’est pas assurable", "+La prescription des délits est de 6 ans", "L’hôpital public paie l’amende du praticien", "Elle vise à indemniser la victime avant tout")))
C(Carte("rmed-civile", "5-03", "sante-publique", "Responsabilité civile", "truefalse", 2,
    "Responsabilité civile médicale : vrai ou faux ?",
    ["Faute, préjudice, lien de causalité"],
    ["Libéral", "Assurance"],
    "Civile",
    "La responsabilité civile concerne le médecin libéral et les établissements de santé privés. Elle vise à réparer un dommage et suppose la preuve d’une faute, d’un préjudice et d’un lien de causalité. Fondée historiquement sur le contrat de soins (arrêt Mercier, 1936 : obligation de moyens), elle est devenue légale avec la loi du 4 mars 2002 (art. L. 1142-1 CSP). Juridiction : tribunal judiciaire. Assurance en responsabilité civile professionnelle obligatoire. Prescription : 10 ans à compter de la consolidation du dommage. Le salarié d’une clinique est couvert par son employeur.",
    L2002, saisie=vrai_faux("V Elle exige faute, préjudice et lien de causalité | Elle n’exige pas de lien de causalité", "V Le médecin libéral doit être assuré | L’assurance est facultative pour le médecin libéral", "V La prescription est de 10 ans après consolidation | La prescription est de 2 ans après consolidation", "F Le médecin a une obligation de résultat pour guérir | Le médecin a une obligation de moyens", "F Elle relève du tribunal administratif | Pour un médecin libéral elle relève du tribunal judiciaire")))
C(Carte("rmed-administrative", "5-04", "sante-publique", "Responsabilité administrative", "multi", 2,
    "Responsabilité administrative : vrais énoncés ?",
    ["L’hôpital public répond de ses agents"],
    ["Juridiction", "Exception personnelle"],
    "Administrative",
    "Pour les médecins agents publics (hôpital public), c’est l’établissement qui indemnise les dommages causés par une faute de service, devant le tribunal administratif (recours préalable auprès du directeur). Le praticien n’est personnellement responsable qu’en cas de faute détachable du service (faute personnelle d’une extrême gravité, intentionnelle ou étrangère au service). Activité libérale à l’hôpital public : responsabilité civile. Prescription de 10 ans (loi de 2002).",
    CML, saisie=multiple("+L’établissement public indemnise la faute de service", "+Le tribunal administratif est compétent", "+La faute détachable engage le praticien", "Le praticien hospitalier paie lui-même", "La cour d’assises est compétente")))
C(Carte("rmed-disciplinaire", "5-05", "sante-publique", "Responsabilité disciplinaire", "order", 2,
    "Classez les sanctions disciplinaires ordinales de la moins à la plus grave.",
    ["Avertissement, blâme, interdiction, radiation"],
    ["Ordre", "Sanction"],
    "Disciplinaire",
    "La responsabilité disciplinaire sanctionne un manquement au Code de déontologie. Elle est jugée par la chambre disciplinaire de première instance de l’Ordre (régionale), en appel par la chambre disciplinaire nationale, en cassation par le Conseil d’État. Sanctions : avertissement, blâme, interdiction temporaire d’exercer (avec ou sans sursis, 3 ans maximum), radiation du tableau. Une conciliation au conseil départemental précède la saisine quand un patient porte plainte. Pour un praticien hospitalier public, seules certaines autorités (ministre, préfet, directeur de l’ARS, procureur, conseil de l’Ordre) peuvent saisir la juridiction pour des actes de sa fonction publique.",
    CML, saisie=ordre("Avertissement", "Blâme", "Interdiction temporaire d’exercer", "Radiation du tableau")))
C(Carte("rmed-sans-faute", "5-06", "sante-publique", "Responsabilité sans faute", "multi", 2,
    "Situations d’indemnisation sans faute ?",
    ["Aléa grave, infection nosocomiale, produit défectueux"],
    ["ONIAM", "Plein droit"],
    "Sans faute",
    "Indemnisation sans faute : aléa thérapeutique grave (ONIAM, solidarité nationale), infections nosocomiales (responsabilité de plein droit de l’établissement sauf cause étrangère ; ONIAM si taux d’atteinte permanente > 25 % ou décès), produits de santé défectueux (responsabilité du producteur), vaccinations obligatoires, contamination transfusionnelle (VIH, VHC), recherche biomédicale. Le médecin libéral n’est responsable d’une infection nosocomiale qu’en cas de faute.",
    L2002, saisie=multiple("+Aléa thérapeutique grave", "+Infection nosocomiale en établissement", "+Dommage lié à une vaccination obligatoire", "+Produit de santé défectueux", "Défaut d’information du patient", "Erreur de diagnostic fautive")))
C(Carte("rmed-faute", "5-07", "sante-publique", "Définition de la faute", "multi", 1,
    "Qu’est-ce qu’une faute médicale ?",
    ["Manquement à une obligation"],
    ["Moyens", "Science"],
    "Faute",
    "La faute est un manquement à une obligation : obligation de moyens (soins consciencieux, attentifs et conformes aux données acquises de la science) dans la plupart des cas, obligation de sécurité de résultat pour le matériel et les produits utilisés. Types : faute technique (diagnostic, traitement, surveillance), faute d’humanisme (défaut d’information ou de consentement, violation du secret), faute de négligence ou d’organisation. Un résultat décevant n’est pas une faute.",
    CML, saisie=multiple("+Défaut d’information du patient", "+Prescription non conforme aux données acquises", "+Défaut de surveillance", "Échec d’un traitement bien conduit", "Complication rare non fautive")))
C(Carte("rmed-erreur", "5-08", "sante-publique", "Définition de l’erreur médicale", "single", 2,
    "Erreur médicale : définition ?",
    ["Écart non intentionnel par rapport à l’attendu"],
    ["Intention", "Faute"],
    "Erreur",
    "L’erreur médicale est un acte ou une omission non intentionnel, écart entre ce qui a été fait et ce qui aurait dû être fait, pouvant ou non entraîner un dommage. Une erreur n’est pas forcément une faute au sens juridique (elle peut être excusable, par exemple un diagnostic difficile malgré une démarche conforme). Les erreurs sont surtout étudiées pour prévenir les événements indésirables associés aux soins.",
    HASR, saisie=unique("+Écart non intentionnel à l’attendu", "Synonyme de faute pénale", "Violation délibérée d’une règle", "Complication inévitable sans écart")))
C(Carte("rmed-accident", "5-09", "sante-publique", "Accident médical et affection iatrogène", "match", 2,
    "Accident, affection iatrogène, infection : associez chaque notion à sa définition.",
    ["Affection iatrogène → dommage causé par un soin"],
    ["Soin", "Imprévu"],
    "Définitions",
    "Accident médical : événement imprévu causant un dommage accidentel ayant un lien de causalité certain avec un acte de prévention, de diagnostic ou de soins. Affection iatrogène : dommage subi par le patient directement causé par un professionnel de santé ou un traitement (« iatrogène » : provoqué par le médecin), avec ou sans faute. Événement indésirable grave associé aux soins (EIGS) : événement inattendu au regard de l’état de santé, entraînant décès, mise en jeu du pronostic vital ou déficit fonctionnel permanent ; déclaration obligatoire à l’ARS.",
    CML, saisie=appariement(("Accident médical", "Événement imprévu lié à un acte de soins"), ("Affection iatrogène", "Dommage causé par un traitement ou un soignant"), ("EIGS", "Événement grave inattendu à déclarer à l’ARS"))))
C(Carte("rmed-nosocomiale", "5-10", "maladies", "Infection nosocomiale", "multi", 2,
    "Infection nosocomiale : vrais énoncés ?",
    ["Absente à l’admission, après 48 h"],
    ["Délai", "Matériel implanté"],
    "Nosocomiale",
    "Infection nosocomiale (aujourd’hui infection associée aux soins en établissement) : infection absente et non en incubation à l’admission, apparue au cours ou au décours d’une prise en charge, classiquement après 48 h d’hospitalisation ; pour une infection du site opératoire, dans les 30 jours après l’intervention, ou dans l’année en cas de prothèse ou d’implant. Responsabilité de plein droit de l’établissement, sauf cause étrangère.",
    L2002, saisie=multiple("+Absente à l’admission", "+Délai classique de 48 heures", "+Jusqu’à 1 an après pose de prothèse", "Présente dès l’entrée", "Délai minimal de 30 jours")))
C(Carte("rmed-alea", "5-11", "sante-publique", "Aléa thérapeutique", "multi", 1,
    "Conditions d’indemnisation d’un aléa thérapeutique par l’ONIAM ?",
    ["Absence de faute, dommage anormal et grave"],
    ["CCI", "Gravité"],
    "Aléa",
    "Aléa thérapeutique : accident médical non fautif, conséquences anormales au regard de l’état de santé du patient et de son évolution prévisible. Indemnisation par l’ONIAM au titre de la solidarité nationale (loi du 4 mars 2002) si le dommage dépasse un seuil de gravité : atteinte permanente à l’intégrité physique ou psychique > 24 %, ou arrêt des activités professionnelles ou gêne temporaire ≥ 50 % pendant au moins 6 mois sur 12, ou inaptitude définitive à l’activité professionnelle, ou troubles exceptionnellement graves. Saisine gratuite de la commission de conciliation et d’indemnisation (CCI).",
    L2002, saisie=multiple("+Absence de faute", "+Conséquences anormales au regard de l’évolution prévisible", "+Seuil de gravité atteint", "+Saisine possible de la CCI", "Faute prouvée du médecin", "Paiement par l’assureur privé")))
C(Carte("rmed-contentieux", "5-12", "sante-publique", "Facteurs de contentieux", "multi", 3,
    "Facteurs favorisant une plainte après un accident médical ?",
    ["Défaut d’information, relation dégradée, absence d’annonce"],
    ["Communication", "Dommage"],
    "Plainte",
    "Les patients portent plainte surtout quand la relation est dégradée : défaut d’information avant l’acte, absence d’annonce ou d’explication après le dommage, sentiment d’abandon ou de mépris, dissimulation, gravité du dommage, besoin de comprendre et d’éviter que cela se reproduise. L’annonce d’un dommage associé aux soins (HAS 2011), transparente et empathique, réduit le risque de contentieux.",
    HASR, saisie=multiple("+Absence d’annonce du dommage", "+Défaut d’information préalable", "+Sentiment d’abandon", "+Gravité du dommage", "Explication rapide et transparente", "Présentation d’excuses sincères")))
C(Carte("rmed-erreur-humaine", "5-13", "methodologie", "Erreur humaine", "match", 3,
    "Associez chaque type d’erreur humaine à son exemple.",
    ["Raté → geste mal exécuté par inattention"],
    ["Reason", "Violation"],
    "Typologie",
    "Typologie de Reason : ratés (« slips », erreur d’exécution par inattention : prendre une ampoule pour une autre), lapsus ou oublis (« lapses », défaut de mémoire : oublier un médicament), fautes ou méprises (« mistakes », mauvaise règle ou connaissance insuffisante : mauvaise posologie par méconnaissance), violations (écart délibéré à une règle, sans intention de nuire : sauter une check-list). Facteurs favorisants : fatigue, charge de travail, interruptions de tâche, défaut de communication (transmissions), inexpérience, organisation, environnement.",
    HASR, saisie=appariement(("Raté", "Ampoule confondue par inattention"), ("Lapsus", "Oubli d’administrer un traitement"), ("Méprise", "Posologie erronée par méconnaissance"), ("Violation", "Check-list sautée délibérément"))))
C(Carte("rmed-barrieres", "5-14", "prises-en-charge", "Barrières de sécurité", "sort", 3,
    "Barrière de prévention ou de récupération ?",
    ["Double contrôle avant injection : récupération"],
    ["Avant", "Détection"],
    "Barrières",
    "Modèle de Reason (« fromage suisse ») : un accident survient quand les failles de plusieurs barrières s’alignent. Barrières de prévention (empêcher l’erreur : protocole, formation, détrompeurs), de récupération (détecter et corriger l’erreur avant le dommage : double contrôle, check-list au bloc, alarmes), d’atténuation (limiter les conséquences du dommage : antidote, plan d’urgence, annonce). Les EIAS sont analysés (RMM, CREX, méthode ALARM) pour renforcer ces barrières.",
    HASR, saisie=tri("Prévention", "Récupération", a=["Formation des équipes", "Protocole écrit", "Prescription informatisée"], b=["Double contrôle avant injection", "Check-list au bloc opératoire", "Alarme de pompe"])))
C(Carte("rmed-culture", "5-15", "methodologie", "Culture positive de l’erreur", "truefalse", 3,
    "Culture positive de l’erreur : vrai ou faux ?",
    ["Signaler et analyser sans chercher de coupable"],
    ["RMM", "Système"],
    "Culture juste",
    "L’approche systémique considère que l’erreur est humaine et que la plupart des accidents ont des causes organisationnelles. La culture positive (ou « juste ») de l’erreur encourage le signalement sans sanction des erreurs non intentionnelles, leur analyse collective (revue de morbi-mortalité, comité de retour d’expérience, méthode ALARM) pour en tirer des actions correctrices, tout en sanctionnant les violations délibérées et répétées. Les RMM font partie de l’accréditation et de la certification.",
    HASR, saisie=vrai_faux("V Le signalement est encouragé | Le signalement est découragé", "V L’analyse porte sur l’organisation | L’analyse porte sur la personne fautive", "V La RMM en est un outil | La RMM n’en fait pas partie", "F Le but est d’identifier le coupable", "F Une erreur signalée entraîne une sanction")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "rmed-sanction": "edn-005-01-v58",
    "rmed-penale": "edn-005-02-v58",
    "rmed-civile": "lot-005-03",
    "rmed-administrative": "lot-005-04",
    "rmed-disciplinaire": "lot-005-05",
    "rmed-sans-faute": "lot-005-06",
    "rmed-faute": "lot-005-07",
    "rmed-erreur": "lot-005-08",
    "rmed-accident": "lot-005-09",
    "rmed-nosocomiale": "lot-005-10",
    "rmed-alea": "lot-005-11",
    "rmed-contentieux": "lot-005-12",
    "rmed-erreur-humaine": "lot-005-13",
    "rmed-barrieres": "lot-005-14",
    "rmed-culture": "lot-005-15"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 14) ---
C(Carte("rmed-n-err1", "005-13", "sante-publique", "Typologie de Reason", "single", 4,
    "Oublier un médicament prévu : type d’erreur (Reason) ?",
    ["Raté"],
    ["Mémoire", "Exécution"],
    "Type",
    "Typologie de Reason : raté (défaut de mémoire, ex. oublier un médicament), lapsus (défaut d’attention dans l’exécution), faute (mauvaise règle ou connaissance insuffisante), violation (écart délibéré à une règle).",
    HASR, saisie=unique("+Raté", "Lapsus", "Faute", "Violation")))
C(Carte("rmed-n-err2", "005-13", "sante-publique", "Violation", "single", 4,
    "Écart délibéré à une règle connue : nom ?",
    ["Violation"],
    ["Intention", "Procédure"],
    "Type",
    "La violation est un écart délibéré à une règle ou une procédure, sans intention de nuire ; les erreurs (ratés, lapsus, fautes) sont involontaires.",
    HASR, saisie=unique("+Violation", "Lapsus", "Raté", "Faute de connaissance")))
C(Carte("rmed-n-err3", "005-13", "sante-publique", "Faute", "single", 5,
    "Erreur de raisonnement par connaissance insuffisante : type ?",
    ["Faute"],
    ["Règle", "Planification"],
    "Type",
    "La faute (mistake) est une erreur de planification : mauvaise règle appliquée ou connaissance insuffisante ; à distinguer des erreurs d’exécution (ratés, lapsus).",
    HASR, saisie=unique("+Faute", "Raté", "Lapsus", "Violation")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("resp-m-typ1", "005-01", "sante-publique", "Responsabilités du médecin", "match", 4,
    "Associer responsabilité et finalité",
    ["Associer"],
    ["Juridiction", "Finalité"],
    "Finalités",
    "Responsabilités de sanction (punir une faute) : pénale, disciplinaire. Responsabilités d’indemnisation (réparer un dommage) : civile (exercice libéral, établissements privés), administrative (établissements publics). Une même affaire peut engager plusieurs responsabilités simultanément.",
    CML, saisie=appariement(("Pénale", "Punir une infraction"), ("Civile", "Indemniser en libéral"), ("Administrative", "Indemniser à l’hôpital public"), ("Disciplinaire", "Sanction ordinale"))))
C(Carte("resp-m-typ2", "005-01", "sante-publique", "Cumul des responsabilités", "single", 5,
    "Une même faute : plusieurs responsabilités possibles ?",
    ["Oui, simultanément"],
    ["Cumul", "Affaire"],
    "Cumul",
    "Une même affaire peut engager plusieurs responsabilités simultanément (pénale, disciplinaire et civile ou administrative).",
    CML, saisie=unique("+Oui, simultanément", "Non, une à la fois", "Oui, mais pas en même temps", "Seulement si décès")))
C(Carte("resp-m-pen1", "005-02", "sante-publique", "Infractions pénales médicales", "multiple", 5,
    "Responsabilité pénale du médecin : infractions ?",
    ["Non-assistance à personne en péril", "Violation du secret", "Faux certificat", "Blessures involontaires"],
    ["Code pénal", "Personnelle"],
    "Infractions",
    "Responsabilité pénale (personnelle, pas de substitution par l’employeur) : homicide et blessures involontaires, mise en danger d’autrui, non-assistance à personne en péril, violation du secret professionnel, faux certificat.",
    CML, saisie=multiple("+Non-assistance à personne en péril", "+Violation du secret", "+Faux certificat", "+Blessures involontaires", "Résultat décevant", "Retard de paiement")))
C(Carte("resp-m-pen2", "005-02", "sante-publique", "Pénal et employeur", "single", 5,
    "Médecin hospitalier condamné au pénal : qui répond ?",
    ["Le médecin lui-même"],
    ["Personnelle", "Substitution"],
    "Titulaire",
    "La responsabilité pénale est personnelle : pas de substitution par l’employeur, à la différence de l’indemnisation.",
    CML, saisie=unique("+Le médecin lui-même", "L’hôpital employeur du médecin", "L’ONIAM", "L’assureur du patient")))
C(Carte("resp-m-dis1", "005-05", "sante-publique", "Juridictions disciplinaires", "order", 5,
    "Plainte ordinale : ordre des instances",
    ["Ordre"],
    ["Ordre des médecins", "Appel"],
    "Instances",
    "Responsabilité disciplinaire : manquement au Code de déontologie ; conciliation au conseil départemental quand un patient porte plainte, puis chambre disciplinaire de première instance, appel devant la chambre disciplinaire nationale, cassation devant le Conseil d’État. Le médecin du service public ne peut être poursuivi pour des actes de sa fonction publique que par certaines autorités.",
    CML, saisie=ordre("Conciliation départementale", "Chambre de première instance", "Chambre nationale", "Conseil d’État")))
C(Carte("resp-m-sf2", "005-06", "seuils", "ONIAM et infection nosocomiale", "single", 5,
    "Infection nosocomiale : ONIAM si atteinte permanente supérieure à ?",
    ["25 %"],
    ["Solidarité", "Gravité"],
    "Seuil",
    "Infection nosocomiale : l’établissement répond de plein droit ; l’ONIAM prend le relais au titre de la solidarité nationale si le taux d’atteinte permanente dépasse 25 % ou en cas de décès.",
    L2002, saisie=unique("+25 %", "5 %", "50 %", "80 %")))
C(Carte("resp-m-fau1", "005-07", "sante-publique", "Faute médicale", "truefalse", 5,
    "Faute médicale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Moyens", "Résultat"],
    "Notions",
    "Le médecin a une obligation de moyens (soins consciencieux, attentifs, conformes aux données acquises de la science), mais une obligation de sécurité de résultat pour le matériel et les produits utilisés. Un résultat décevant n’est pas une faute. Fautes : technique, d’humanisme (défaut d’information, de consentement).",
    CML, saisie=vrai_faux("V Un résultat décevant n’est pas une faute | Un résultat décevant constitue une faute", "V L’obligation est de résultat pour le matériel | L’obligation est de moyens pour le matériel", "V Le défaut d’information est une faute d’humanisme | Le défaut d’information est une faute technique")))
C(Carte("resp-m-acc1", "005-09", "sante-publique", "Accident médical", "match", 5,
    "Dommages liés aux soins : associer terme et définition",
    ["Associer"],
    ["Préjudice", "Causalité"],
    "Définitions",
    "Accident médical : événement imprévu causant un dommage accidentel ayant un lien de causalité certain avec un acte de prévention, de diagnostic ou de soins. Affection iatrogène : dommage subi par le patient directement causé par un professionnel de santé, provoqué par le médecin. Événement indésirable grave : inattendu au regard de l’état de santé, avec décès, mise en jeu du pronostic vital ou déficit fonctionnel permanent.",
    CML, saisie=appariement(("Accident médical", "Dommage lié à un acte"), ("Affection iatrogène", "Causée par un soignant"), ("Événement indésirable grave", "Pronostic vital engagé"))))
C(Carte("resp-m-nos1", "005-10", "sante-publique", "Infection nosocomiale et responsabilité", "single", 5,
    "Infection nosocomiale en clinique : responsabilité ?",
    ["De plein droit"],
    ["Cause étrangère", "Faute"],
    "Régime",
    "Infection nosocomiale (aujourd’hui infection associée aux soins en établissement) : survenant au cours ou au décours d’une prise en charge, dans les 30 jours après l’intervention pour une infection du site opératoire ; responsabilité de plein droit de l’établissement sauf cause étrangère.",
    L2002, saisie=unique("+De plein droit", "Sur faute prouvée", "Responsabilité du chirurgien", "Du patient")))
C(Carte("resp-m-alea1", "005-11", "seuils", "Seuils de gravité de l’aléa", "multiple", 5,
    "Aléa thérapeutique : critères de gravité pour l’ONIAM ?",
    ["Atteinte permanente > 24 %", "Gêne temporaire ≥ 50 % sur 6 mois", "Inaptitude professionnelle définitive"],
    ["Solidarité", "Commission"],
    "Gravité",
    "Aléa thérapeutique (accident médical non fautif) indemnisé par l’ONIAM au titre de la solidarité nationale si : atteinte permanente à l’intégrité physique > 24 %, gêne temporaire ≥ 50 % pendant au moins 6 mois sur 12, inaptitude définitive à l’activité professionnelle, ou troubles exceptionnellement graves. Saisine gratuite de la commission de conciliation et d’indemnisation.",
    L2002, saisie=multiple("+Atteinte permanente > 24 %", "+Gêne temporaire ≥ 50 % sur 6 mois", "+Inaptitude professionnelle définitive", "Arrêt de travail d’une semaine", "Cicatrice de 2 cm")))
C(Carte("resp-m-alea2", "005-11", "sante-publique", "Saisine de la CCI", "single", 5,
    "Commission de conciliation et d’indemnisation : coût pour le patient ?",
    ["Gratuite"],
    ["Avocat", "Expertise"],
    "Coût",
    "La saisine de la CCI est gratuite, l’expertise est prise en charge ; l’avocat n’est pas obligatoire.",
    L2002, saisie=unique("+Gratuite", "Forfait de 500 €", "Proportionnelle au préjudice", "Payante avec avocat")))
C(Carte("resp-m-err1", "005-08", "sante-publique", "Erreur et faute", "single", 5,
    "Erreur médicale : est-ce une faute ?",
    ["Pas forcément"],
    ["Juridique", "Démarche"],
    "Distinction",
    "L’erreur médicale est un acte, ou une omission, qui s’écarte de ce qui aurait dû être fait ; elle peut ou non entraîner un dommage. Une erreur n’est pas forcément une faute au sens juridique, par exemple un diagnostic difficile malgré une démarche conforme. Les erreurs sont surtout étudiées pour prévenir les événements indésirables associés aux soins.",
    HASR, saisie=unique("+Pas forcément", "Oui, par définition", "Seulement si décès", "Non, par principe")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("resp-r-adm1", "005-04", "sante-publique", "Responsabilité administrative", "multiple", 5,
    "Responsabilité administrative du praticien hospitalier : caractéristiques ?",
    ["Recours préalable auprès du directeur", "Tribunal administratif", "Prescription de 10 ans"],
    ["Hôpital public", "Service"],
    "Définition",
    "À l’hôpital public, l’établissement répond des fautes de service : recours préalable auprès du directeur, puis tribunal administratif ; prescription de 10 ans (loi de 2002). Faute détachable du service (personnelle d’une extrême gravité, intentionnelle) : responsabilité civile personnelle du praticien.",
    HASR, saisie=multiple("+Recours préalable auprès du directeur", "+Tribunal administratif", "+Prescription de 10 ans", "Tribunal correctionnel", "Prescription de 3 mois")))
C(Carte("resp-r-adm2", "005-04", "sante-publique", "Faute détachable", "single", 5,
    "Praticien hospitalier, faute personnelle d’une extrême gravité : responsabilité ?",
    ["Civile, sur ses propres deniers"],
    ["Détachable", "Intentionnelle"],
    "Exception",
    "Faute détachable du service (extrême gravité, intentionnelle) : responsabilité civile personnelle du praticien devant le juge judiciaire, et non de l’établissement.",
    CML, saisie=unique("+Civile, sur ses propres deniers", "Administrative de l’hôpital", "Ordinale", "Contractuelle de l’ARS")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("resp-l-civ1", "005-03", "sante-publique", "Responsabilité civile", "truefalse", 3,
    "Responsabilité civile : fondement et périmètre, vrai ou faux ?",
    ["Évaluer"],
    ["Indemnisation", "Libéral"],
    "Principes",
    "La responsabilité civile vise à réparer un dommage ; fondée historiquement sur le contrat de soins (arrêt Mercier 1936), elle est devenue légale avec la loi du 4 mars 2002 et suppose la preuve d’une faute. Elle concerne les libéraux et les établissements de santé privés ; le salarié d’une clinique est couvert par son employeur.",
    L2002, saisie=vrai_faux("V Vise à réparer un dommage | Vise à punir le médecin", "V Suppose la preuve d’une faute | Engagée sans faute en règle", "V Le salarié de clinique est couvert par l’employeur | Le salarié de clinique répond sur ses biens propres")))
C(Carte("resp-l-civ2", "005-03", "sante-publique", "Fondement de la responsabilité civile", "unique", 4,
    "Responsabilité civile médicale : fondement actuel ?",
    ["Loi du 4 mars 2002"],
    ["Contrat", "Historique"],
    "Fondement",
    "Fondée historiquement sur le contrat de soins (arrêt Mercier, 1936), la responsabilité médicale est devenue légale (article L1142-1 du CSP) avec la loi du 4 mars 2002 : responsabilité pour faute, sauf infections nosocomiales et produits défectueux.",
    L2002, saisie=unique("+Loi du 4 mars 2002", "Arrêt Mercier de 1936", "Code pénal", "Loi Leonetti de 2005")))
C(Carte("resp-l-sys1", "005-15", "sante-publique", "Approche systémique de l’erreur", "multiple", 3,
    "Culture positive de l’erreur : principes ?",
    ["L’erreur est humaine", "Causes surtout organisationnelles", "Sanction des violations délibérées"],
    ["Retour", "Expérience"],
    "Principes",
    "L’approche systémique considère que l’erreur est humaine et que la plupart des accidents ont des causes organisationnelles ; on analyse collectivement (revue de morbi-mortalité, comité de retour d’expérience) pour en tirer des actions correctrices, sans chercher un coupable, tout en sanctionnant les violations délibérées.",
    HASR, saisie=multiple("+L’erreur est humaine", "+Causes surtout organisationnelles", "+Sanction des violations délibérées", "Recherche d’un coupable", "Confidentialité de l’analyse vis-à-vis de l’équipe")))
C(Carte("resp-l-sys2", "005-15", "sante-publique", "Outils du retour d’expérience", "match", 3,
    "Outil et définition : appariez.",
    ["Appariement"],
    ["Analyse", "Équipe"],
    "Outils",
    "RMM : analyse collective et rétrospective de cas marqués par un décès ou une complication. CREX : comité de retour d’expérience qui analyse les événements signalés et décide des actions. Analyse des causes (ALARM, ORION) : recherche des facteurs contributifs.",
    HASR, saisie=appariement(("Revue de morbi-mortalité", "Cas de décès ou complication"), ("Comité de retour d’expérience", "Événements signalés, actions décidées"), ("Méthode ALARM", "Facteurs contributifs"))))
C(Carte("resp-l-bar1", "005-14", "sante-publique", "Barrières de sécurité", "match", 3,
    "Barrière et fonction : appariez.",
    ["Appariement"],
    ["Reason", "Sécurité"],
    "Barrières",
    "Modèle de Reason (« fromage suisse ») : un accident survient quand les failles de plusieurs barrières s’alignent. Barrière de prévention : empêcher l’erreur. Barrière de récupération : corriger l’erreur avant le dommage. Barrière d’atténuation : limiter les conséquences du dommage.",
    HASR, saisie=appariement(("Prévention", "Empêcher l’erreur"), ("Récupération", "Corriger avant le dommage"), ("Atténuation", "Limiter les conséquences"))))
C(Carte("resp-l-bar2", "005-14", "sante-publique", "Modèle de Reason", "unique", 3,
    "Modèle de Reason : mécanisme de l’accident ?",
    ["Alignement de failles successives"],
    ["Fromage", "Barrières"],
    "Modèle",
    "Le modèle de Reason (« fromage suisse ») représente les défenses comme des tranches percées : un accident survient quand les failles de plusieurs barrières s’alignent, combinant défaillances latentes (organisation) et erreurs patentes (opérateur).",
    HASR, saisie=unique("+Alignement de failles successives", "Faute individuelle d’un opérateur isolé", "Fatalité imprévisible", "Défaut de matériel")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("resp-c-con1", "005-12", "sante-publique", "Pourquoi un patient porte plainte", "multiple", 3,
    "Accident médical : motifs qui poussent au contentieux ?",
    ["Dissimulation perçue", "Besoin de comprendre", "Éviter la récidive"],
    ["Plainte", "Communication"],
    "Motivations",
    "Le contentieux naît surtout d’une communication défaillante : besoin de comprendre, sentiment de dissimulation, volonté d’éviter que cela se reproduise, besoin de reconnaissance. Une annonce transparente du dommage associé aux soins (HAS 2011) réduit le risque de contentieux.",
    HASR, saisie=multiple("+Dissimulation perçue", "+Besoin de comprendre", "+Éviter la récidive", "Annonce transparente", "Excuses présentées")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("resp-w2-err1", "005-08", "methodologie", "Définition de l’erreur médicale", "truefalse", 3,
    "Erreur médicale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Soins", "Dommage"],
    "Définition",
    "L’erreur médicale est un acte ou une omission qui s’écarte de ce qui aurait dû être fait ; elle peut entraîner ou non un dommage. Elle peut être excusable (par exemple un diagnostic difficile malgré une démarche conforme) et ne constitue pas forcément une faute. Les erreurs sont surtout étudiées pour prévenir les événements indésirables associés aux soins.",
    HASR, saisie=vrai_faux("V Peut ne pas entraîner de dommage | Entraîne par définition un dommage", "V Peut être excusable | Équivaut à une faute", "V Analysée pour prévenir les EIAS | Analysée pour sanctionner")))
C(Carte("resp-w2-ssf1", "005-06", "sante-publique", "Responsabilité sans faute", "match", 3,
    "Associer chaque situation au régime d’indemnisation sans faute.",
    ["Appariement"],
    ["Indemnisation", "Responsabilité"],
    "Sans faute",
    "Indemnisation sans faute : infection nosocomiale (responsabilité de plein droit de l’établissement sauf cause étrangère ; l’ONIAM prend le relais au titre de la solidarité nationale si le taux d’atteinte permanente dépasse 25 % ou en cas de décès), aléa thérapeutique grave (ONIAM), produits de santé défectueux (responsabilité du producteur), contamination transfusionnelle (ONIAM).",
    L2002, saisie=appariement(("Infection nosocomiale", "Établissement de plein droit"), ("Aléa thérapeutique grave", "ONIAM"), ("Produit défectueux", "Producteur"))))
C(Carte("resp-w2-reas1", "005-13", "methodologie", "Typologie de Reason", "match", 3,
    "Associer chaque type d’erreur humaine (Reason) à son exemple.",
    ["Appariement"],
    ["Facteurs humains", "Sécurité"],
    "Typologie",
    "Typologie de Reason : raté (défaut d’attention dans l’exécution, ex. inverser deux seringues), lapsus (défaut de mémoire, ex. oublier un médicament), faute de règle (mauvaise règle appliquée), faute de connaissance (connaissance insuffisante). Facteurs favorisants : fatigue, interruptions, charge de travail, communication.",
    HASR, saisie=appariement(("Raté", "Inattention à l’exécution"), ("Lapsus", "Oubli d’une étape"), ("Faute de règle", "Mauvaise règle appliquée"), ("Faute de connaissance", "Savoir insuffisant"))))
C(Carte("resp-w2-noso1", "005-10", "seuils", "Infection nosocomiale : délais", "match", 2,
    "Associer chaque situation au délai définissant l’infection nosocomiale.",
    ["Appariement"],
    ["Hôpital", "Infection"],
    "Délais",
    "Infection nosocomiale, aujourd’hui infection associée aux soins en établissement : absente à l’admission, survenant au cours ou au décours d’une prise en charge ; délai d’au moins 48 h après l’admission si l’état initial est inconnu ; dans les 30 jours après l’intervention pour une infection du site opératoire, 1 an en cas de prothèse. Responsabilité de plein droit de l’établissement sauf cause étrangère.",
    L2002, saisie=appariement(("État initial inconnu", "48 heures"), ("Site opératoire", "30 jours"), ("Prothèse implantée", "1 an"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("resp-x2-pen1", "005-02", "sante-publique", "Responsabilité pénale", "truefalse", 2,
    "Responsabilité pénale du médecin : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Justice", "Faute"],
    "Sanction",
    "Responsabilité pénale : sanctionne une infraction (homicide ou blessures involontaires, mise en danger d’autrui, non-assistance…), jugée par le tribunal de police, le tribunal correctionnel ou la cour d’assises ; peines d’amende, de prison, interdiction d’exercer. Elle est personnelle : pas de substitution par l’employeur.",
    CML, saisie=vrai_faux("V Responsabilité personnelle | Employeur substitué au médecin", "V Tribunal correctionnel possible | Tribunal administratif compétent", "V Interdiction d’exercer possible | Pas de peine complémentaire possible")))
C(Carte("resp-x2-dis1", "005-05", "sante-publique", "Responsabilité disciplinaire", "unique", 2,
    "Responsabilité disciplinaire : sanctionne quoi ?",
    ["Manquement au Code de déontologie"],
    ["Ordre", "Médecin"],
    "Sanction",
    "La responsabilité disciplinaire sanctionne un manquement au Code de déontologie, devant la chambre disciplinaire de l’Ordre (avertissement, blâme, interdiction d’exercer jusqu’à 3 ans, radiation). Pour un praticien hospitalier public, seules certaines autorités peuvent la saisir pour des actes de sa fonction publique.",
    CML, saisie=unique("+Manquement au Code de déontologie", "Dommage indemnisable par l’assureur", "Infraction au Code pénal", "Accident médical non fautif")))
C(Carte("resp-x2-ale1", "005-11", "sante-publique", "Aléa thérapeutique", "multiple", 2,
    "Aléa thérapeutique : caractéristiques ?",
    ["Accident médical sans faute", "Indemnisé par l’ONIAM", "Loi du 4 mars 2002"],
    ["Indemnisation", "Solidarité"],
    "Non fautif",
    "Aléa thérapeutique : accident médical non fautif, indemnisé par l’ONIAM au titre de la solidarité nationale (loi du 4 mars 2002) si le dommage est grave (seuils d’incapacité, arrêt des activités professionnelles, troubles exceptionnellement graves). La procédure passe par la CCI, l’expertise est prise en charge.",
    L2002, saisie=multiple("+Accident médical sans faute", "+Indemnisé par l’ONIAM", "+Loi du 4 mars 2002", "Indemnisé par l’assureur du médecin", "Faute caractérisée")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("resp-d3-err1", "005-08", "methodologie", "Erreur et faute", "truefalse", 2,
    "Erreur médicale, faute et aléa : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Erreur", "Responsabilité"],
    "Distinction",
    "L’erreur médicale est un acte ou une omission qui s’écarte de ce qui aurait dû être fait, non intentionnel ; elle n’est pas toujours fautive (par exemple un diagnostic difficile malgré une démarche conforme) ; les erreurs sont surtout étudiées pour prévenir les événements indésirables associés aux soins ; l’aléa est un accident sans faute.",
    HASR, saisie=vrai_faux("V Erreur possible sans faute | Erreur fautive par nature", "V Acte ou omission non intentionnel | Acte intentionnel", "F Aléa thérapeutique fautif | Aléa sans faute")))
C(Carte("resp-d3-disc1", "005-05", "sante-publique", "Praticien hospitalier : plainte ordinale", "unique", 3,
    "Praticien hospitalier public : qui peut saisir la chambre disciplinaire ?",
    ["Certaines autorités publiques"],
    ["Ordre", "Hôpital"],
    "Saisine",
    "Responsabilité disciplinaire devant l’Ordre (manquement au Code de déontologie) : sanctions de l’avertissement à la radiation, interdiction d’exercice jusqu’à 3 ans maximum ; pour un praticien hospitalier public, pour des actes de sa fonction publique, seules certaines autorités peuvent saisir la chambre (ministre, préfet, directeur de l’ARS, procureur, conseil de l’Ordre), pas le patient directement.",
    CML, saisie=unique("+Certaines autorités publiques", "Tout patient directement", "L’assureur de l’hôpital", "Le juge civil saisi par la famille")))
C(Carte("resp-d3-alea1", "005-11", "sante-publique", "Aléa : procédure CCI", "multiple", 2,
    "Procédure amiable en CCI : caractéristiques ?",
    ["Gratuite", "Expertise prise en charge", "Avocat non obligatoire"],
    ["ONIAM", "Indemnisation"],
    "Procédure",
    "Aléa thérapeutique : accident médical sans faute, indemnisé par l’ONIAM au titre de la solidarité nationale si anormal et grave (AIPP > 24 %, ITT ≥ 6 mois, ou arrêt des activités professionnelles, ou troubles exceptionnellement graves) ; procédure en CCI gratuite : l’expertise est prise en charge, l’avocat n’est pas obligatoire.",
    L2002, saisie=multiple("+Gratuite", "+Expertise prise en charge", "+Avocat non obligatoire", "Réservée aux fautes médicales", "Payante")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("resp-e3-fac1", "005-13", "methodologie", "Erreur humaine : facteurs", "multiple", 2,
    "Facteurs favorisant l’erreur humaine en soins ?",
    ["Interruptions de tâche", "Fatigue", "Défaut de transmissions"],
    ["Erreur", "Soins"],
    "Facteurs",
    "Erreur humaine (Reason) : ratés (inattention), lapsus (oubli), fautes (erreur de raisonnement), violations (écarts délibérés) ; facteurs favorisants : fatigue, charge de travail, interruptions de tâche, défaut de communication (transmissions), inexpérience, stress, organisation défaillante (erreurs latentes) ; modèle du fromage suisse.",
    HASR, saisie=multiple("+Interruptions de tâche", "+Fatigue", "+Défaut de transmissions", "Double vérification", "Check-list")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("resp-j3-disc1", "005-05", "sante-publique", "Responsabilité disciplinaire", "truefalse", 2,
    "Responsabilité disciplinaire du médecin : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ordre", "Sanction"],
    "Disciplinaire",
    "Responsabilité disciplinaire devant l’Ordre (chambre disciplinaire régionale puis nationale) ; une conciliation au conseil départemental précède la saisine quand un patient porte plainte ; sanctions jusqu’à l’interdiction d’exercice jusqu’à 3 ans maximum ou la radiation ; un praticien hospitalier public n’est poursuivi pour des actes de sa fonction publique que par certaines autorités.",
    CML, saisie=vrai_faux("V Conciliation départementale avant saisine sur plainte | Saisine directe sans conciliation sur plainte", "V Interdiction temporaire possible jusqu’à 3 ans | Interdiction temporaire possible jusqu’à 10 ans", "F Praticien hospitalier poursuivi par un patient pour ses actes publics | Praticien hospitalier poursuivi par certaines autorités pour ses actes publics")))
C(Carte("resp-j3-alea1", "005-11", "sante-publique", "Aléa thérapeutique", "truefalse", 3,
    "Aléa thérapeutique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Patient", "Indemnisation"],
    "Aléa",
    "Aléa thérapeutique : accident médical non fautif, indemnisé par l’ONIAM au titre de la solidarité nationale si anormal au regard de l’état de santé et grave (seuils d’incapacité : AIPP > 24 %, gêne temporaire ≥ 50 % pendant au moins 6 mois sur 12, arrêt des activités professionnelles, ou troubles exceptionnellement graves) ; la procédure passe par la CCI.",
    L2002, saisie=vrai_faux("V Indemnisé par l’ONIAM | Indemnisé par l’assureur du médecin", "V Procédure via la CCI | Procédure via le conseil de l’Ordre", "F Suppose une faute du médecin | Survient sans faute du médecin")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("resp-n3-ale1", "005-11", "sante-publique", "Aléa thérapeutique", "truefalse", 2,
    "Aléa thérapeutique : indemnisation, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Indemnisation", "ONIAM"],
    "Aléa",
    "L’aléa thérapeutique (accident médical non fautif) est indemnisé par l’ONIAM au titre de la solidarité nationale si conséquences anormales au regard de l’état de santé du patient et de son évolution prévisible et au-delà de seuils d’incapacité : AIPP > 24 %, ou gêne temporaire ≥ 50 % pendant au moins 6 mois sur 12, ou arrêt des activités professionnelles ou troubles exceptionnellement graves ; saisine de la CCI.",
    L2002, saisie=vrai_faux("V Indemnisé par l’ONIAM | Indemnisé par l’assureur du médecin", "V AIPP > 24 % | AIPP > 5 %", "F Une faute du médecin est requise | Pas de faute requise")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-005-01", "005-07", "maladies", "Responsabilité médicale", "unique", 4,
    "Diagnostic erroné malgré des moyens adaptés : est-ce une faute ?",
    ["Non, faute à prouver"],
    ["Obligation de moyens", "Données acquises"],
    "Principe",
    "L’erreur n’est fautive que si les moyens nécessaires n’ont pas été mis en œuvre.",
    ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr"), saisie=unique("+Non, faute à prouver", "Non, sauf si le patient se plaint", "Oui, dans tous les cas", "Oui, si le patient décède")))
C(Carte("v70-005-02", "005-07", "maladies", "Responsabilité médicale", "unique", 4,
    "Quelle juridiction juge la faute au sein de l’Ordre ?",
    ["Disciplinaire"],
    ["Déontologie", "Avertissement à radiation"],
    "Cadre légal",
    "Chambre disciplinaire : avertissement, blâme, interdiction, radiation.",
    ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr"), saisie=unique("+Disciplinaire", "Pénale", "Administrative", "Commerciale")))
C(Carte("v70-005-03", "005-09", "maladies", "Responsabilité médicale", "unique", 5,
    "Accident médical grave sans faute : qui indemnise ?",
    ["ONIAM"],
    ["Solidarité nationale", "Seuil de gravité"],
    "Acteur",
    "Aléa thérapeutique grave : ONIAM après avis de la CCI.",
    ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr"), saisie=unique("+ONIAM", "Le praticien et son assureur", "L’Assurance maladie", "L’Ordre des médecins")))
C(Carte("v70-005-04", "005-09", "maladies", "Responsabilité médicale", "unique", 5,
    "Où le patient dépose-t-il une demande amiable d’indemnisation ?",
    ["Commission de conciliation"],
    ["CCI", "Expertise gratuite"],
    "Diagnostic",
    "CCI : règlement amiable, expertise gratuite, avis en 6 mois.",
    ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr"), saisie=unique("+Commission de conciliation", "Conseil national de l’Ordre", "Tribunal correctionnel", "Conseil d’administration")))
C(Carte("v71-005-01", "005-07", "sante-publique", "Tribunal de l’Ordre", "unique", 5,
    "Devant quelle juridiction de l’Ordre répond un médecin qui a manqué à la déontologie ?",
    ["Disciplinaire"],
    ["Avertissement à radiation", "Appel national"],
    "Juridiction",
    "Elle punit mais n’indemnise pas la victime.",
    ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr"), saisie=unique("+Disciplinaire", "Civile", "Pénale", "Administrative")))
C(Carte("v71-005-02", "005-07", "sante-publique", "Erreur et faute", "unique", 5,
    "Se tromper de diagnostic après des examens bien conduits : est-ce fautif ?",
    ["Non, erreur sans négligence"],
    ["Obligation de moyens", "Données acquises de la science"],
    "Réponse",
    "La faute serait de ne pas avoir cherché ni pris avis.",
    ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr"), saisie=unique("+Non, erreur sans négligence", "Oui, dans tous les cas", "Oui, si plainte", "Oui, si séquelle")))
C(Carte("v71-005-03", "005-05", "sante-publique", "Devant le conseil de l’Ordre", "unique", 1,
    "Que juge la chambre disciplinaire de l’Ordre des médecins ?",
    ["Manquement au Code de déontologie"],
    ["Blâme, interdiction d’exercer", "Pas d’indemnité"],
    "Objet",
    "Elle ne verse pas d’indemnité à la victime.",
    ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr"), saisie=unique("+Manquement au Code de déontologie", "Accident médical sans faute", "Conflit de voisinage", "Erreur de facturation fiscale")))
C(Carte("v71-005-04", "005-10", "sante-publique", "Prouver la faute, ou pas", "unique", 2,
    "Infection après une arthroscopie en clinique : le patient doit-il démontrer une faute ? Quel régime ?",
    ["De plein droit"],
    ["Cause étrangère seule exonératoire", "Loi du 4 mars 2002"],
    "Régime",
    "La clinique s’exonère en prouvant une cause étrangère.",
    ("Loi n° 2002-303 du 4 mars 2002 relative aux droits des malades (art. L. 1142-1 et suivants CSP)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006171028"), saisie=unique("+De plein droit", "Pour faute prouvée", "Pour risque pénal", "Pour défaut d’assurance")))
C(Carte("v71-005-05", "005-13", "methodologie", "L’automatisme dérape", "unique", 2,
    "Reason : action bien prévue mais mal exécutée par inattention. Quelle catégorie ?",
    ["Raté"],
    ["Interruption de tâche", "Geste routinier"],
    "Catégorie",
    "Limiter les interruptions réduit ce type d’erreur.",
    ("HAS · Gestion des risques et sécurité du patient : erreur humaine, barrières, culture de sécurité", "https://www.has-sante.fr"), saisie=unique("+Raté", "Violation", "Faute", "Erreur latente")))
C(Carte("v71-005-06", "005-13", "methodologie", "Pour aller plus vite", "unique", 2,
    "Check-list sautée volontairement pour gagner du temps : quelle catégorie de Reason ?",
    ["Violation"],
    ["Intention présente", "Dérive collective possible"],
    "Catégorie",
    "Une dérive tolérée devient vite la norme du service.",
    ("HAS · Gestion des risques et sécurité du patient : erreur humaine, barrières, culture de sécurité", "https://www.has-sante.fr"), saisie=unique("+Violation", "Raté", "Oubli", "Erreur de diagnostic")))
C(Carte("v71-005-07", "005-13", "methodologie", "Sûr de lui, mais à tort", "unique", 3,
    "Mauvais raisonnement suivi avec application : quelle catégorie de Reason ?",
    ["Faute"],
    ["Plan inadapté dès le départ", "Formation et recours à un senior"],
    "Catégorie",
    "Le plan était mauvais alors que son exécution était correcte.",
    ("HAS · Gestion des risques et sécurité du patient : erreur humaine, barrières, culture de sécurité", "https://www.has-sante.fr"), saisie=unique("+Faute", "Raté", "Violation", "Oubli")))
C(Carte("v71-005-08", "005-07", "maladies", "L’ordonnance fautive", "unique", 2,
    "Faute médicale : quel exemple à propos d’une ordonnance ?",
    ["Prescription non conforme aux données acquises"],
    ["État de la science", "Recommandations"],
    "Exemple",
    "Un mauvais résultat ne suffit pas à prouver une faute.",
    ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr"), saisie=unique("+Prescription non conforme aux données acquises", "Prescription d’un générique", "Prescription dactylographiée", "Prescription renouvelée par téléphone")))
C(Carte("v71-005-09", "005-07", "maladies", "Il ne lui a rien dit", "unique", 2,
    "Responsabilité médicale : comment classe-t-on un défaut d’information ?",
    ["Une faute d’humanisme"],
    ["Perte de chance", "Dignité"],
    "Catégorie",
    "Le geste peut avoir été parfaitement réalisé.",
    ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr"), saisie=unique("+Une faute d’humanisme", "Une faute technique", "Un aléa thérapeutique", "Une infraction routière")))
C(Carte("v71-005-10", "005-01", "sante-publique", "Un certificat de trop", "unique", 5,
    "Sanction disciplinaire et poursuite pénale : peuvent-elles viser les mêmes faits ?",
    ["Oui, simultanément"],
    ["Juridictions indépendantes", "Buts différents"],
    "Cumul",
    "L’Ordre protège la profession, le juge pénal protège la société.",
    ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr"), saisie=unique("+Oui, simultanément", "Non, l’Ordre passe en premier", "Non, le pénal suspend tout", "Oui, après accord du patient")))
C(Carte("v71-005-11", "005-03", "sante-publique", "Le texte qui a créé l’ONIAM", "unique", 4,
    "Quel texte a créé l’ONIAM et les commissions de conciliation et d’indemnisation ?",
    ["Loi du 4 mars 2002"],
    ["Dite loi Kouchner", "Droits des malades"],
    "Texte",
    "Elle a aussi inscrit la responsabilité pour faute dans le code de la santé publique.",
    ("Loi n° 2002-303 du 4 mars 2002 relative aux droits des malades (art. L. 1142-1 et suivants CSP)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006171028"), saisie=unique("+Loi du 4 mars 2002", "Loi du 22 avril 2005", "Loi du 21 juillet 2009", "Loi du 2 février 2016")))
C(Carte("v71-005-12", "005-04", "sante-publique", "Une étape obligée", "unique", 5,
    "Dommage à l’hôpital public : quelle démarche avant de saisir le juge ?",
    ["Recours préalable auprès du directeur"],
    ["Demande chiffrée", "Silence de deux mois valant rejet"],
    "Démarche",
    "Sans cette étape, la requête est irrecevable.",
    ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr"), saisie=unique("+Recours préalable auprès du directeur", "Plainte auprès du procureur", "Lettre auprès de l’assureur", "Signalement auprès de l’Ordre")))
C(Carte("v71-005-13", "005-04", "sante-publique", "Le chirurgien public en privé", "unique", 5,
    "Praticien hospitalier en consultation libérale à l’hôpital : quelle responsabilité ?",
    ["Civile personnelle"],
    ["Contrat avec le patient", "Assurance propre"],
    "Responsabilité",
    "L’hôpital répond des actes publics, pas de l’activité libérale.",
    ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr"), saisie=unique("+Civile personnelle", "Administrative du service", "Civile de l’hôpital", "Pénale de l’établissement")))
C(Carte("v71-005-14", "005-06", "seuils", "Le relais entre deux payeurs", "unique", 5,
    "Infection nosocomiale : au-delà de quel taux d’incapacité la solidarité nationale paie-t-elle ?",
    ["25 %"],
    ["Relais de l’assureur", "Décès aussi couvert"],
    "Taux",
    "En dessous, l’assureur de l’établissement indemnise.",
    ("Loi n° 2002-303 du 4 mars 2002 relative aux droits des malades (art. L. 1142-1 et suivants CSP)", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006171028"), saisie=unique("+25 %", "10 %", "50 %", "66 %")))
C(Carte("v71-005-15", "005-02", "sante-publique", "La prison ne se paie pas", "unique", 5,
    "Hôpital public, blessure involontaire jugée au pénal : qui est condamné ?",
    ["Le médecin lui-même"],
    ["Responsabilité personnelle", "Aucune assurance de la peine"],
    "Condamné",
    "Au civil ou devant le juge administratif, l’hôpital peut payer pour lui.",
    ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr"), saisie=unique("+Le médecin lui-même", "L’assureur de l’hôpital", "Le directeur à sa place", "La Sécurité sociale")))
C(Carte("v71-005-16", "005-08", "sante-publique", "Se tromper n’est pas toujours fauter", "unique", 5,
    "Diagnostic inexact malgré des soins conformes : la faute est-elle établie ?",
    ["Pas forcément"],
    ["Obligation de moyens", "Conforme aux données de la science"],
    "Réponse",
    "La faute suppose un écart aux règles de l’art.",
    ("HAS · Gestion des risques et sécurité du patient : erreur humaine, barrières, culture de sécurité", "https://www.has-sante.fr"), saisie=unique("+Pas forcément", "Oui, dès l’erreur", "Oui, si le patient porte plainte", "Oui, si le malade est grave")))
C(Carte("v71-005-17", "005-09", "sante-publique", "Personne n’a mal fait", "unique", 5,
    "Aléa thérapeutique avec 30 % de séquelles : quel organisme verse l’indemnité ?",
    ["ONIAM"],
    ["Solidarité nationale", "Seuil de gravité"],
    "Organisme",
    "En cas de faute, c’est l’assureur du responsable qui paie.",
    ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr"), saisie=unique("+ONIAM", "ANSM", "HAS", "ARS")))
C(Carte("v71-005-18", "005-09", "sante-publique", "Sans avocat ni procès", "unique", 5,
    "Victime d’un accident médical : devant quelle instance demander un règlement amiable ?",
    ["Commission de conciliation"],
    ["Gratuite, dans chaque région", "Expertise en six mois environ"],
    "Instance",
    "Elle rend un avis, puis l’assureur ou l’ONIAM fait une offre.",
    ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr"), saisie=unique("+Commission de conciliation", "Cour d’assises", "Conseil constitutionnel", "Chambre disciplinaire")))
C(Carte("v71-005-19", "005-02", "sante-publique", "Il n’a pas porté secours", "unique", 5,
    "Médecin qui refuse d’examiner un homme en danger de mort : quelle infraction ?",
    ["Non-assistance à personne en péril"],
    ["Danger immédiat", "Sans risque pour lui"],
    "Infraction",
    "Elle relève du tribunal correctionnel.",
    ("Collège des enseignants de médecine légale · Référentiel, item 5 Responsabilités médicales", "https://www.legifrance.gouv.fr"), saisie=unique("+Non-assistance à personne en péril", "Violation du secret", "Escroquerie", "Exercice illégal")))
