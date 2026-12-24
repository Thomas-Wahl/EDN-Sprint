"""Item 145 · Surveillance des maladies infectieuses transmissibles."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SPF = ("Santé publique France · Maladies à déclaration obligatoire", "https://www.santepubliquefrance.fr")
PILLY = ("CMIT · ECN Pilly, item 145 Surveillance des maladies infectieuses transmissibles", "https://www.infectiologie.com")
HCSP = ("HCSP · Guide des conduites à tenir en cas de maladies infectieuses dans une collectivité d’enfants (2012)", "https://www.hcsp.fr")

LOT = Lot(items=[145], theme={145: "infectio"}, icone={145: "microbe"}, etiquette={145: "Surveillance des maladies transmissibles"})
C = LOT.cartes.append

C(Carte("smit-epidemie", "145-01", "sante-publique", "Épidémie, endémie, pandémie", "match", 1,
    "Épidémie, endémie, pandémie : associez chaque terme à sa définition.",
    ["Pandémie → épidémie sur plusieurs continents"],
    ["Attendu", "Mondial"],
    "Définitions",
    "Maladie infectieuse transmissible : due à un agent infectieux transmis d’un hôte (homme ou animal) ou de l’environnement à un autre. Endémie : présence habituelle d’une maladie dans une population. Épidémie : augmentation du nombre de cas au-delà de ce qui est attendu, en un lieu et une période donnés. Pandémie : épidémie touchant une large zone géographique (plusieurs continents). Indicateurs : incidence, prévalence, létalité, taux d’attaque, R0 (nombre de reproduction de base).",
    PILLY, saisie=appariement(("Endémie", "Présence habituelle dans une population"), ("Épidémie", "Excès de cas par rapport à l’attendu"), ("Pandémie", "Épidémie sur plusieurs continents"))))
C(Carte("smit-organisation", "145-02", "sante-publique", "Organisation de la surveillance", "truefalse", 3,
    "Vrai ou faux sur l’organisation de la surveillance des maladies transmissibles ?",
    ["Règlement sanitaire international de l’OMS"],
    ["Échelle mondiale", "ECDC"],
    "RSI",
    "Surveillance : recueil systématique, continu, analyse et diffusion de données pour l’action. Niveau international : Règlement sanitaire international (OMS, 2005), qui impose la notification des urgences de santé publique de portée internationale ; ECDC au niveau européen. Niveau national : Santé publique France coordonne, avec les ARS (signalement, investigation, gestion), les CNR, les réseaux de laboratoires et de cliniciens (Sentinelles), les CPias pour les infections associées aux soins. Surveillance passive (déclaration) ou active (recherche des cas).",
    SPF, saisie=vrai_faux("V Le RSI impose de notifier certaines urgences à l’OMS | Le RSI n’impose pas de notification à l’OMS", "V L’ECDC coordonne la surveillance européenne | La surveillance européenne n’a pas d’organisme coordinateur", "F La surveillance nationale relève de l’OMS | La surveillance nationale relève de Santé publique France", "F Une surveillance est forcément exhaustive | Une surveillance peut reposer sur un échantillon")))
C(Carte("smit-structures", "145-03", "sante-publique", "Acteurs de la surveillance en France", "match", 2,
    "Associez chaque structure à son rôle.",
    ["ARS → reçoit les signalements"],
    ["Santé publique France", "CNR"],
    "Acteurs",
    "Agences régionales de santé (ARS) : réception des signalements et notifications, investigation et mesures de gestion autour des cas. Santé publique France : surveillance, analyse, alerte nationale. Centres nationaux de référence (CNR) : expertise microbiologique. Réseau Sentinelles : médecins généralistes volontaires. CPias : infections associées aux soins. OMS (RSI) et ECDC au niveau international et européen.",
    SPF, saisie=appariement(("ARS", "Réception des signalements locaux"), ("Santé publique France", "Analyse et alerte nationales"), ("CNR", "Expertise microbiologique"), ("Réseau Sentinelles", "Médecins généralistes volontaires"))))
C(Carte("smit-indicateurs", "145-04", "methodologie", "Indicateurs épidémiologiques", "match", 2,
    "Mesurer une épidémie : associez chaque indicateur à sa définition.",
    ["Létalité → décès parmi les malades"],
    ["Incidence", "Prévalence"],
    "Indicateurs",
    "Incidence : nombre de nouveaux cas sur une période dans une population (taux d’incidence). Prévalence : nombre de cas présents à un instant donné. Létalité : proportion de décès parmi les malades. Mortalité : décès rapportés à la population totale. Taux d’attaque : incidence au cours d’une épidémie. R0 : nombre moyen de cas secondaires générés par un cas dans une population entièrement réceptive ; l’épidémie croît si R supérieur à 1.",
    PILLY, saisie=appariement(("Incidence", "Nouveaux cas sur une période"), ("Prévalence", "Cas présents à un instant"), ("Létalité", "Décès parmi les malades"), ("R0", "Cas secondaires par cas"))))
C(Carte("smit-performance", "145-05", "methodologie", "Performances d’un test diagnostique", "single", 2,
    "Quel indicateur dépend de la prévalence de la maladie ?",
    ["Valeur prédictive positive"],
    ["Prévalence", "Sensibilité"],
    "VPP",
    "Sensibilité : probabilité que le test soit positif chez un malade (vrais positifs / malades). Spécificité : probabilité que le test soit négatif chez un non-malade. Ces deux paramètres sont intrinsèques au test. Valeurs prédictives positive et négative : probabilité d’être malade si le test est positif, ou indemne s’il est négatif ; elles dépendent de la prévalence (la VPP baisse quand la prévalence baisse). Test de dépistage : sensible ; test de confirmation : spécifique.",
    PILLY, saisie=unique("+Valeur prédictive positive", "Sensibilité", "Spécificité", "Rapport de vraisemblance positif")))
C(Carte("smit-spf", "145-06", "sante-publique", "Missions de Santé publique France", "multi", 3,
    "Missions de Santé publique France dans le champ des maladies infectieuses ?",
    ["Surveillance et observation épidémiologique"],
    ["Signaux", "Crises"],
    "Quatre missions",
    "Santé publique France (créée en 2016) a pour missions : l’observation épidémiologique et la surveillance de l’état de santé des populations ; la veille sur les risques sanitaires et le lancement de l’alerte sanitaire ; la promotion de la santé et la prévention ; la préparation et la réponse aux menaces, alertes et crises sanitaires (dont la réserve sanitaire et les stocks stratégiques). L’autorisation des médicaments relève de l’ANSM.",
    SPF, saisie=multiple("+Surveillance épidémiologique", "+Veille et alerte sanitaire", "+Prévention et promotion de la santé", "+Préparation et réponse aux crises", "Autorisation de mise sur le marché", "Fixation du prix des vaccins")))
C(Carte("smit-physiopatho", "145-07", "mecanismes", "Réservoirs des maladies transmissibles", "sort", 2,
    "Maladie à réservoir humain ou zoonose ?",
    ["Rage : zoonose"],
    ["Origine de l’agent", "Animal"],
    "Réservoir",
    "Maladie transmissible interhumaine : le réservoir est l’homme (malade ou porteur asymptomatique), transmission directe ou indirecte (tuberculose, rougeole, grippe saisonnière, IST). Zoonose : réservoir animal, transmission à l’homme par contact, morsure, aliment ou vecteur (rage, leptospirose, brucellose, maladie de Lyme, fièvre Q, toxoplasmose). Maladie à réservoir environnemental : légionellose, tétanos. Chaîne de transmission : réservoir, porte de sortie, mode de transmission, porte d’entrée, hôte réceptif.",
    PILLY, saisie=tri("Réservoir humain", "Zoonose", a=["Rougeole", "Tuberculose", "Gonococcie"], b=["Rage", "Leptospirose", "Brucellose"])))
C(Carte("smit-transmission", "145-08", "mecanismes", "Modes de transmission", "match", 1,
    "Associez chaque mode de transmission à son exemple type.",
    ["Air → tuberculose"],
    ["Gouttelettes", "Contact"],
    "Air ou gouttelettes",
    "Contact (direct par les mains ou indirect par l’environnement) : bactéries multirésistantes, Clostridioides difficile, gale. Gouttelettes (particules de plus de 5 µm, portée d’environ 1 à 2 m) : grippe, méningocoque, coqueluche, VRS. Air (aérosols de moins de 5 µm, restant en suspension) : tuberculose, rougeole, varicelle. Environnement (eau, aliments) : légionellose, salmonellose. Sang et sexuel : VIH, VHB, VHC. Vecteurs : paludisme, dengue.",
    PILLY, saisie=appariement(("Air", "Tuberculose"), ("Gouttelettes", "Grippe"), ("Contact", "Clostridioides difficile"), ("Environnement", "Légionellose"))))
C(Carte("smit-classement", "145-09", "germes", "Précautions selon la maladie", "sort", 2,
    "Précautions complémentaires air ou gouttelettes ?",
    ["Rougeole : air"],
    ["Taille des particules", "Masque chirurgical"],
    "FFP2",
    "Précautions air (appareil de protection respiratoire FFP2 pour le soignant, chambre individuelle porte fermée) : tuberculose pulmonaire bacillifère, rougeole, varicelle. Précautions gouttelettes (masque chirurgical, chambre individuelle) : grippe, méningocoque, coqueluche, mycoplasme, VRS. Précautions contact : BMR, BHRe, Clostridioides difficile (lavage des mains au savon), gale.",
    PILLY, saisie=tri("Air", "Gouttelettes", a=["Rougeole", "Tuberculose bacillifère", "Varicelle"], b=["Grippe", "Méningocoque", "Coqueluche"])))
C(Carte("smit-mdo", "145-10", "sante-publique", "Maladies à déclaration obligatoire", "order", 2,
    "Ordonnez les étapes de la déclaration obligatoire.",
    ["Signalement sans délai à l’ARS"],
    ["Signalement", "Notification"],
    "Deux procédures",
    "La déclaration obligatoire comporte deux procédures. Signalement : urgent, sans délai, à l’ARS, par tout moyen, pour les maladies nécessitant une intervention urgente (méningococcie invasive, rougeole, tuberculose, légionellose, TIAC, hépatite A…), afin de prendre des mesures autour du cas. Notification : formulaire nominatif anonymisé transmis à l’ARS puis à Santé publique France, pour le suivi épidémiologique (toutes les MDO ; VIH et hépatite B aiguë sont notifiés sans signalement). Déclarants : médecins et biologistes. Environ 38 MDO, dont le mpox.",
    SPF, saisie=ordre("Diagnostic clinique ou biologique", "Signalement sans délai à l’ARS", "Mesures de gestion autour du cas", "Notification anonymisée", "Analyse par Santé publique France")))
C(Carte("smit-cnr", "145-11", "sante-publique", "Centres nationaux de référence", "truefalse", 3,
    "Vrai ou faux sur les centres nationaux de référence ?",
    ["Laboratoires experts nommés par le ministère"],
    ["Expertise", "Santé publique France"],
    "Expertise microbiologique",
    "Les centres nationaux de référence (CNR) sont des laboratoires désignés par arrêté du ministre de la Santé sur proposition de Santé publique France, pour 5 ans. Missions : expertise microbiologique (identification, typage, résistances), conseil, contribution à la surveillance épidémiologique et alerte en cas de phénomène anormal. Ils reçoivent les souches envoyées par les laboratoires (ex. méningocoque, Legionella, résistance aux antibiotiques).",
    SPF, saisie=vrai_faux("V Ils assurent une expertise microbiologique | Ils n’ont pas de rôle d’expertise microbiologique", "V Ils participent à l’alerte sanitaire | Ils ne participent pas à l’alerte sanitaire", "F Ils prennent en charge les patients | Ils ne prennent pas en charge les patients", "F Ils délivrent les autorisations de mise sur le marché")))
C(Carte("smit-prevention", "145-12", "prises-en-charge", "Mesures de prévention", "multi", 1,
    "Mesures de prévention des maladies infectieuses transmissibles interhumaines ?",
    ["Hygiène des mains"],
    ["Prévention primaire", "Mesures de base"],
    "Socle d’hygiène",
    "Prévention : agir sur la chaîne de transmission. Précautions standard pour tout patient (hygiène des mains par friction hydroalcoolique, gants si contact avec liquides biologiques, masque et protection, gestion des excreta et des déchets, prévention des AES), précautions complémentaires (contact, gouttelettes, air), isolement, vaccination (individuelle et collective), prophylaxie des sujets contacts (antibioprophylaxie, vaccination post-exposition), éducation, contrôle de l’environnement (eau, aliments, vecteurs).",
    PILLY, saisie=multiple("+Hygiène des mains", "+Vaccination", "+Prophylaxie des sujets contacts", "+Précautions complémentaires", "Antibiothérapie de masse", "Interdiction de toute visite")))
C(Carte("smit-eviction", "145-13", "sante-publique", "Éviction des collectivités", "truefalse", 2,
    "Vrai ou faux sur l’éviction des collectivités d’enfants ?",
    ["Liste dans le guide du HCSP"],
    ["Collectivité", "Guide"],
    "HCSP",
    "Certaines maladies imposent une éviction temporaire de la collectivité (crèche, école) : coqueluche, gastro-entérite à E. coli entérohémorragique ou shigelle, gale (jusqu’à 3 jours après le traitement), impétigo étendu, méningocoque, rougeole, scarlatine et angine streptococcique (jusqu’à 24 heures d’antibiotique, HCSP 2023), teigne, tuberculose bacillifère, hépatite A, oreillons. La liste est fixée par le guide du Haut Conseil de la santé publique. Varicelle : pas d’éviction obligatoire, fréquentation déconseillée en phase aiguë.",
    HCSP, saisie=vrai_faux("V La liste figure dans un guide du HCSP", "V La scarlatine impose une éviction | La scarlatine n’impose pas d’éviction", "F La varicelle impose une éviction obligatoire | La varicelle n’impose pas d’éviction obligatoire", "F L’éviction dure 15 jours quelle que soit la maladie")))
C(Carte("smit-sentinelles", "145-14", "sante-publique", "Réseau Sentinelles", "single", 2,
    "Définition d’un réseau sentinelle ?",
    ["Médecins volontaires déclarant certaines pathologies"],
    ["Échantillon", "Tendances"],
    "Participation",
    "Réseau sentinelle : réseau de professionnels de santé volontaires (en France, le réseau Sentinelles de médecins généralistes et pédiatres libéraux, Inserm-Sorbonne Université) qui déclarent régulièrement les cas de pathologies cibles (syndromes grippaux, diarrhées aiguës, varicelle, zona, IST…). Surveillance non exhaustive, sur échantillon, qui estime l’incidence, décrit les tendances et détecte précocement les épidémies.",
    SPF, saisie=unique("+Médecins volontaires déclarants", "Déclaration exhaustive des maladies", "Laboratoires experts d’un agent pathogène", "Hôpitaux d’isolement des maladies émergentes")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "smit-physiopatho": "edn-145-07-v58",
    "smit-cnr": "edn-145-11-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("smit-w-def", "145-01", "sante-publique", "Épidémie et pandémie", "single", 6,
    "Épidémie étendue à plusieurs continents : terme ?",
    ["Pandémie"],
    ["Mondial", "OMS", "COVID-19"],
    "Échelle géographique",
    "Endémie : présence habituelle d’une maladie dans une région. Épidémie : augmentation inhabituelle du nombre de cas dans un lieu et un temps donnés. Pandémie : épidémie à l’échelle mondiale.",
    SPF, saisie=unique("+Pandémie", "Endémie", "Sporadie", "Épidémie localisée à une région unique")))
C(Carte("smit-w-prev", "145-12", "prises-en-charge", "Prévention des maladies transmissibles", "single", 6,
    "Mesure de prévention individuelle visant l’hôte réceptif ?",
    ["Vaccination"],
    ["Immunité", "Calendrier", "Rappels"],
    "Protection acquise",
    "Prévention : agir sur le réservoir (traitement, isolement), la transmission (hygiène des mains, masques, préservatif, lutte antivectorielle) et l’hôte (vaccination, chimioprophylaxie).",
    HCSP, saisie=unique("+Vaccination", "Isolement du malade", "Lutte antivectorielle", "Désinfection des surfaces de l’environnement")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("smit-e-gant1", "145-12", "prises-en-charge", "Précautions standard : gants", "single", 3,
    "Précautions standard : indication du port de gants ?",
    ["Contact avec liquides biologiques"],
    ["Hygiène", "Soignant", "Exposition"],
    "Indication",
    "Précautions standard : hygiène des mains, gants si contact avec liquides biologiques ou peau lésée, masque et lunettes si risque de projection ; elles agissent sur la chaîne de transmission.",
    HCSP, saisie=unique("+Contact avec liquides biologiques", "Contact avec peau saine", "Prise de tension", "Distribution des repas")))
C(Carte("smit-e-pep1", "145-12", "prises-en-charge", "Vaccination post-exposition", "single", 5,
    "Prévention après contact avec un cas de rougeole chez un non-vacciné : mesure ?",
    ["Vaccination post-exposition"],
    ["72 heures", "Contage", "ROR"],
    "Mesure",
    "Mesures de prévention : sur la source (isolement, traitement), la transmission (hygiène, précautions complémentaires) et l’hôte (vaccination, y compris post-exposition, prophylaxie antibiotique).",
    HCSP, saisie=unique("+Vaccination post-exposition", "Antibioprophylaxie", "Corticothérapie", "Surveillance clinique")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("smit-n-r01", "145-01", "seuils", "Nombre de reproduction de base", "single", 5,
    "R0 supérieur à 1 : signification ?",
    ["Extension"],
    ["Cas secondaires", "Susceptibles"],
    "Dynamique",
    "R0 = nombre moyen de cas secondaires générés par un cas dans une population entièrement susceptible ; R0 > 1 : l’épidémie s’étend ; R < 1 : elle régresse.",
    SPF, saisie=unique("+Extension", "Régression de l’épidémie", "Stabilité endémique", "Immunité de groupe acquise")))
C(Carte("smit-n-def1", "145-01", "maladies", "Maladie transmissible", "single", 4,
    "Maladie infectieuse transmissible : définition ?",
    ["Agent transmis d’un hôte"],
    ["Contagion", "Réservoir"],
    "Définition",
    "Maladie infectieuse transmissible : due à un agent infectieux transmis d’un hôte (humain, animal) ou d’un réservoir environnemental à un autre hôte.",
    SPF, saisie=unique("+Agent transmis d’un hôte", "Maladie due à une prédisposition génétique héréditaire", "Infection par la flore commensale du patient", "Intoxication par une toxine alimentaire préformée")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("smit-r-tr1", "145-08", "mecanismes", "Modes de transmission", "match", 4,
    "Associer mode de transmission et caractéristique",
    ["Associer"],
    ["Microns", "Distance"],
    "Transmission",
    "Contact : direct par les mains ou indirect par l’environnement (bactéries multirésistantes, Clostridioides difficile) ; gouttelettes : particules de plus de 5 µm, portée d’environ 1 à 2 m (grippe, méningocoque) ; air : aérosols de moins de 5 µm restant en suspension (tuberculose, rougeole, varicelle).",
    PILLY, saisie=appariement(("Gouttelettes", "Portée de 1 à 2 m"), ("Air", "Aérosols en suspension"), ("Contact", "Mains"), ("Rougeole", "Voie aérienne"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("smit-i-do1", "145-10", "sante-publique", "Déclaration obligatoire : procédures", "match", 4,
    "Étape ou acteur de la DO et rôle : appariez.",
    ["Appariement"],
    ["ARS", "Santé publique France"],
    "MDO",
    "Deux procédures : le signalement, sans délai, à l’ARS pour les maladies nécessitant une intervention urgente (méningococcie invasive, rougeole) ; la notification, par formulaire nominatif anonymisé transmis à l’ARS puis à Santé publique France, pour le suivi épidémiologique.",
    SPF, saisie=appariement(("Signalement", "Intervention urgente"), ("Notification", "Suivi épidémiologique"), ("Santé publique France", "Analyse nationale"))))
C(Carte("smit-i-do2", "145-10", "sante-publique", "Signalement urgent", "unique", 4,
    "Méningococcie invasive : premier destinataire du signalement ?",
    ["ARS"],
    ["Sans délai", "Prophylaxie"],
    "Signalement",
    "Le signalement des maladies à déclaration obligatoire nécessitant une intervention urgente se fait sans délai à l’ARS, qui organise les mesures (prophylaxie des contacts) ; la notification suit vers Santé publique France.",
    SPF, saisie=unique("+ARS", "Préfecture", "Conseil départemental", "Ministère de la Santé directement")))
C(Carte("smit-i-sen1", "145-14", "sante-publique", "Réseau Sentinelles", "multiple", 4,
    "Réseau Sentinelles : caractéristiques ?",
    ["Médecins généralistes libéraux", "Pédiatres libéraux", "Surveillance non exhaustive", "Détection précoce des épidémies"],
    ["Inserm", "Volontaires"],
    "Sentinelles",
    "Réseau Sentinelles (Inserm-Sorbonne Université) : médecins généralistes et pédiatres libéraux volontaires ; surveillance non exhaustive en continu (syndromes grippaux, diarrhées aiguës, varicelle…) ; détecte précocement les épidémies.",
    SPF, saisie=multiple("+Médecins généralistes libéraux", "+Pédiatres libéraux", "+Surveillance non exhaustive", "+Détection précoce des épidémies", "Déclaration nominative", "Participation imposée aux médecins")))
C(Carte("smit-i-sen2", "145-14", "sante-publique", "Sentinelles : pathologies", "multiple", 4,
    "Pathologies suivies par le réseau Sentinelles ?",
    ["Syndromes grippaux", "Diarrhées aiguës", "Varicelle", "Zona"],
    ["Ville", "Épidémie"],
    "Surveillance",
    "Le réseau Sentinelles suit notamment les syndromes grippaux (infections respiratoires aiguës), les diarrhées aiguës, la varicelle, le zona, la maladie de Lyme. La tuberculose et la rougeole relèvent de la déclaration obligatoire.",
    SPF, saisie=multiple("+Syndromes grippaux", "+Diarrhées aiguës", "+Varicelle", "+Zona", "Tuberculose", "Rage")))
C(Carte("smit-i-evi1", "145-13", "sante-publique", "Éviction : source", "unique", 4,
    "Liste des maladies imposant une éviction de collectivité : source ?",
    ["Guide du HCSP"],
    ["Crèche", "École"],
    "Éviction",
    "La liste est fixée par le guide du Haut Conseil de la santé publique (conduites à tenir en collectivités d’enfants) : éviction pour coqueluche, gastro-entérite à E. coli entérohémorragique, impétigo étendu, rougeole, scarlatine, tuberculose bacillifère… ; fréquentation déconseillée en phase aiguë pour d’autres.",
    HCSP, saisie=unique("+Guide du HCSP", "Code de l’éducation", "Liste de l’OMS", "Règlement intérieur de l’établissement")))
C(Carte("smit-i-evi2", "145-13", "sante-publique", "Éviction : maladies", "multiple", 4,
    "Collectivité d’enfants : éviction prévue ?",
    ["Scarlatine", "Impétigo étendu", "Coqueluche", "Gastro-entérite à E. coli entérohémorragique"],
    ["HCSP", "Crèche"],
    "Éviction",
    "Éviction : scarlatine et angine streptococcique (jusqu’à 24 heures d’antibiotique, HCSP 2023), impétigo étendu (jusqu’à 3 jours après le traitement), coqueluche (5 jours d’antibiotique), E. coli entérohémorragique, rougeole, tuberculose bacillifère. Varicelle et bronchiolite : fréquentation déconseillée en phase aiguë, sans éviction.",
    HCSP, saisie=multiple("+Scarlatine", "+Impétigo étendu", "+Coqueluche", "+Gastro-entérite à E. coli entérohémorragique", "Varicelle", "Pédiculose")))
C(Carte("smit-i-se1", "145-05", "methodologie", "Sensibilité et VPP", "match", 4,
    "Performance d’un test, indicateur et définition : appariez.",
    ["Appariement"],
    ["Test", "Prévalence"],
    "Indicateurs",
    "Sensibilité : probabilité que le test soit positif chez un malade (VP / malades). Spécificité : probabilité qu’il soit négatif chez un non-malade. VPP : probabilité d’être malade si le test est positif. VPN : probabilité d’être indemne s’il est négatif. Se et Sp sont intrinsèques ; VPP et VPN dépendent de la prévalence.",
    SPF, saisie=appariement(("Sensibilité", "Positif chez un malade"), ("Spécificité", "Négatif chez un non-malade"), ("VPP", "Malade si positif"), ("VPN", "Indemne si négatif"))))
C(Carte("smit-i-se2", "145-05", "methodologie", "Prévalence et VPP", "vrai_faux", 4,
    "Indicateurs diagnostiques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Intrinsèque", "Population"],
    "Prévalence",
    "Sensibilité et spécificité sont intrinsèques au test. VPP et VPN dépendent de la prévalence : la VPP baisse quand la prévalence baisse, la VPN augmente.",
    SPF, saisie=vrai_faux("V VPP plus basse si prévalence basse | VPP plus haute si prévalence basse", "V Sensibilité intrinsèque au test | Sensibilité dépendante de la prévalence", "V VPN plus haute si prévalence basse | VPN plus basse si prévalence basse")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("smit-l-sur1", "145-03", "sante-publique", "Surveillance des maladies infectieuses", "match", 3,
    "Surveillance des infections, structure et rôle : appariez.",
    ["Appariement"],
    ["Épidémies", "Veille"],
    "Structures",
    "Santé publique France : surveillance nationale et alerte. Agences régionales de santé : réception des notifications (MDO) et mesures de gestion autour des cas. Centres nationaux de référence : expertise microbiologique. CPias : infections associées aux soins. ECDC et OMS au niveau international.",
    SPF, saisie=appariement(("Agences régionales de santé", "Mesures autour des cas"), ("Centres nationaux de référence", "Expertise microbiologique"), ("CPias", "Infections associées aux soins"), ("ECDC", "Niveau européen"))))
C(Carte("smit-l-ind1", "145-04", "seuils", "Indicateurs épidémiologiques", "match", 3,
    "Épidémie, indicateur et définition : appariez.",
    ["Appariement"],
    ["Épidémies", "Calcul"],
    "Indicateurs",
    "R0 : nombre moyen de cas secondaires générés par un cas dans une population entièrement réceptive ; l’épidémie croît si R supérieur à 1. Taux d’attaque : incidence au cours d’une épidémie. Mortalité : décès rapportés à la population totale. Létalité : décès rapportés aux cas.",
    SPF, saisie=appariement(("R0", "Cas secondaires par cas"), ("Taux d’attaque", "Incidence pendant l’épidémie"), ("Mortalité", "Décès / population totale"), ("Létalité", "Décès / malades"))))
C(Carte("smit-l-cnr1", "145-11", "sante-publique", "Centres nationaux de référence", "truefalse", 3,
    "CNR : désignation et missions, vrai ou faux ?",
    ["Évaluer"],
    ["Laboratoire", "Veille"],
    "Missions",
    "Les CNR sont des laboratoires désignés par arrêté du ministre de la Santé sur proposition de Santé publique France. Missions : expertise microbiologique (typage, résistance aux antibiotiques), contribution à la surveillance épidémiologique, alerte en cas de phénomène anormal, conseil. Ils reçoivent les souches envoyées par les laboratoires.",
    SPF, saisie=vrai_faux("V Désignés par arrêté ministériel | Désignés par l’OMS", "V Reçoivent des souches | Reçoivent les déclarations des patients", "V Alerte sur phénomène anormal | Prescription des traitements")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("smit-a-tra1", "145-07", "germes", "Transmission des maladies", "match", 3,
    "Maladie et mode de transmission : appariez.",
    ["Appariement"],
    ["Réservoir", "Contamination"],
    "Transmission",
    "Grippe saisonnière : transmission directe interhumaine (gouttelettes), y compris par porteur asymptomatique. Maladie de Lyme : vecteur (tique). Légionellose : environnement (eau). Leptospirose : transmission à l’homme par contact avec l’eau souillée par des animaux.",
    PILLY, saisie=appariement(("Grippe saisonnière", "Interhumaine directe"), ("Maladie de Lyme", "Tique"), ("Légionellose", "Eau chaude contaminée"), ("Leptospirose", "Eau souillée par les animaux"))))
C(Carte("smit-a-spf1", "145-06", "sante-publique", "Santé publique France", "multiple", 3,
    "Agence nationale de santé publique : rôle en infectiologie ?",
    ["Surveillance épidémiologique", "Alerte sanitaire", "Gestion des stocks stratégiques"],
    ["Agence", "2016"],
    "Missions",
    "Créée en 2016, Santé publique France a pour missions la surveillance épidémiologique, la veille et l’alerte sanitaire, la prévention et promotion de la santé, la préparation et réponse aux crises (stocks stratégiques, réserve sanitaire). L’autorisation des médicaments relève de l’ANSM.",
    SPF, saisie=multiple("+Surveillance épidémiologique", "+Alerte sanitaire", "+Gestion des stocks stratégiques", "Autorisation des médicaments", "Certification des hôpitaux")))
C(Carte("smit-a-spf2", "145-06", "sante-publique", "SPF ou ANSM", "unique", 3,
    "Autorisation des médicaments en France : agence ?",
    ["ANSM"],
    ["AMM", "Sécurité"],
    "Agences",
    "L’ANSM autorise et surveille les produits de santé ; Santé publique France surveille, alerte, prévient et gère les stocks stratégiques et la réserve sanitaire.",
    SPF, saisie=unique("+ANSM", "Santé publique France", "HCSP", "Conférence nationale de santé")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("smit-c-pre1", "145-09", "prises-en-charge", "Précautions complémentaires", "match", 3,
    "Mode de transmission et précautions : appariez.",
    ["Appariement"],
    ["Isolement", "Hygiène"],
    "Précautions",
    "Air (tuberculose, rougeole, varicelle) : chambre individuelle porte fermée, appareil de protection respiratoire FFP2 pour le soignant. Gouttelettes (grippe, méningocoque) : masque chirurgical. Contact (BMR, gale) : tablier, gants ; Clostridioides difficile : lavage des mains au savon et eau de Javel.",
    PILLY, saisie=appariement(("Tuberculose pulmonaire", "FFP2 et porte fermée"), ("Grippe", "Masque chirurgical"), ("Clostridioides difficile", "Lavage au savon"))))
C(Carte("smit-c-pre2", "145-09", "germes", "Transmission aérienne", "multiple", 3,
    "Infections à transmission aérienne ?",
    ["Tuberculose", "Rougeole", "Varicelle"],
    ["Isolement", "FFP2"],
    "Air",
    "Transmission aérienne (fines particules) : tuberculose, rougeole, varicelle ; précautions air : chambre individuelle porte fermée, FFP2.",
    PILLY, saisie=multiple("+Tuberculose", "+Rougeole", "+Varicelle", "Grippe", "Gale")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("smit-r2-prv1", "145-12", "sante-publique", "Prévention en collectivité", "match", 2,
    "Associer chaque mesure de prévention au maillon de transmission visé.",
    ["Appariement"],
    ["Contagion", "Collectivité"],
    "Chaîne",
    "Prévention des infections transmissibles : agir sur le réservoir (traitement, éviction, lutte antivectorielle), sur la transmission (hygiène des mains, masque, lunettes si risque de projection, gestion des excreta, contrôle de l’environnement : eau, air, surfaces) et sur l’hôte réceptif (vaccination, prophylaxie).",
    HCSP, saisie=appariement(("Éviction d’un enfant malade", "Réservoir"), ("Friction hydroalcoolique", "Transmission"), ("Vaccination", "Hôte réceptif"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("smit-u2-epi1", "145-01", "sante-publique", "Endémie, épidémie, pandémie", "match", 2,
    "Associer chaque terme épidémiologique à sa définition.",
    ["Appariement"],
    ["Transmission", "Population"],
    "Définitions",
    "Épidémie : augmentation inhabituelle du nombre de cas dans un lieu et une période, au-delà de ce qui est attendu. Pandémie : épidémie à l’échelle mondiale, touchant une large zone géographique. Endémie : présence habituelle d’une maladie dans une région. R0 (nombre de reproduction de base) : nombre moyen de cas secondaires générés par un cas dans une population entièrement susceptible.",
    SPF, saisie=appariement(("Épidémie", "Excès de cas localisé"), ("Pandémie", "Extension mondiale"), ("Endémie", "Présence habituelle"), ("R0", "Cas secondaires par cas"))))

# --- couverture 2026-12 (vague 34) ---
C(Carte("smit-b3-ps1", "145-12", "prises-en-charge", "Précautions standard : lunettes et excreta", "multiple", 2,
    "Précautions standard : mesures ?",
    ["Lunettes si risque de projection", "Gestion des excreta", "Friction hydroalcoolique"],
    ["Hygiène", "Soignant"],
    "Mesures",
    "Prévention : agir sur la chaîne de transmission (réservoir, transmission, hôte). Précautions standard : hygiène des mains (friction hydroalcoolique), gants si contact avec liquides biologiques, masque et lunettes si risque de projection, gestion des excreta, contrôle de l’environnement, gestion des accidents d’exposition au sang. Autres : vaccination, isolement, lutte antivectorielle.",
    HCSP, saisie=multiple("+Lunettes si risque de projection", "+Gestion des excreta", "+Friction hydroalcoolique", "Gants pour les poignées de main", "Masque FFP2 pour tout patient")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("smit-d3-r01", "145-01", "sante-publique", "R0 et Re", "unique", 2,
    "R effectif inférieur à 1 : signification ?",
    ["Décroissance de l’épidémie"],
    ["Épidémie", "Transmission"],
    "Signification",
    "R0 = nombre moyen de cas secondaires générés par un cas dans une population entièrement susceptible ; le taux de reproduction effectif (Re) tient compte de l’immunité et des mesures ; Re > 1 : extension, Re < 1 : décroissance de l’épidémie ; épidémie : augmentation du nombre de cas au-delà de l’attendu ; endémie : présence habituelle ; pandémie : épidémie sur plusieurs continents.",
    SPF, saisie=unique("+Décroissance de l’épidémie", "Extension exponentielle de l’épidémie", "Passage au stade de pandémie mondiale", "Endémie stable")))
C(Carte("smit-d3-def1", "145-01", "sante-publique", "Endémie, épidémie", "match", 1,
    "Terme épidémiologique et définition : appariez.",
    ["Appariement"],
    ["Population", "Cas"],
    "Termes",
    "Endémie : présence habituelle d’une maladie dans une zone ; épidémie : augmentation inhabituelle du nombre de cas dans un lieu et un temps donnés ; pandémie : épidémie touchant une large zone géographique (plusieurs continents) ; cas sporadique : cas isolé sans lien.",
    SPF, saisie=appariement(("Endémie", "Présence habituelle dans une zone"), ("Épidémie", "Excès de cas dans un lieu et un temps"), ("Pandémie", "Épidémie sur plusieurs continents"), ("Cas sporadique", "Cas isolé sans lien"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("smit-e3-goutt1", "145-08", "mecanismes", "Transmission gouttelettes : caractéristiques", "unique", 2,
    "Transmission par gouttelettes : distance de projection habituelle ?",
    ["Moins de 1 à 2 mètres"],
    ["Contagion", "Respiration"],
    "Distance",
    "Gouttelettes (> 5 µm) : projetées à moins d’environ 1 à 2 mètres, ne restent pas en suspension (grippe, méningocoque, coqueluche) : masque chirurgical ; aérosols/air (< 5 µm, noyaux de condensation) : restent en suspension, diffusent à distance (tuberculose, rougeole, varicelle) : masque FFP2 et chambre en pression négative.",
    SPF, saisie=unique("+Moins de 1 à 2 mètres", "Plus de 10 mètres en suspension", "Plusieurs dizaines de mètres", "Seulement par contact direct de la peau")))
C(Carte("smit-e3-cnr1", "145-11", "sante-publique", "CNR : missions", "multiple", 2,
    "Centres nationaux de référence : missions ?",
    ["Expertise microbiologique", "Surveillance épidémiologique", "Alerte"],
    ["Laboratoire", "Réseau"],
    "Missions",
    "Centres nationaux de référence (CNR) : laboratoires désignés par le ministère de la Santé sur proposition de Santé publique France, pour 5 ans ; missions : expertise microbiologique (identification, typage, résistance), contribution à la surveillance épidémiologique, alerte (signalement de phénomènes inhabituels), conseil.",
    HCSP, saisie=multiple("+Expertise microbiologique", "+Surveillance épidémiologique", "+Alerte", "Délivrance des AMM", "Fixation des prix")))
C(Carte("smit-e3-cnr2", "145-11", "sante-publique", "CNR : désignation", "unique", 2,
    "Centres nationaux de référence : qui les désigne ?",
    ["Ministre chargé de la Santé"],
    ["Laboratoire", "Tutelle"],
    "Désignation",
    "Les CNR sont désignés par le ministre chargé de la Santé, sur proposition de Santé publique France, pour une durée de 5 ans ; ils travaillent en réseau avec les laboratoires et transmettent leurs données à Santé publique France.",
    HCSP, saisie=unique("+Ministre chargé de la Santé", "Organisation mondiale de la santé", "Ordre des médecins", "Assurance maladie régionale")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("smit-h3-prev1", "145-12", "sante-publique", "Prévention des infections : chaîne de transmission", "multiple", 2,
    "Mesures agissant sur la chaîne de transmission des infections ?",
    ["Lutte antivectorielle", "Contrôle de l’environnement", "Prophylaxie des sujets contacts"],
    ["Infection", "Prévention"],
    "Transmission",
    "Mesures de prévention des infections transmissibles : agir sur la chaîne de transmission (réservoir, transmission, hôte) : hygiène des mains, précautions standard (gants si contact avec liquides biologiques ou peau lésée), précautions complémentaires, contrôle de l’environnement, lutte antivectorielle, gestion des accidents d’exposition au sang, vaccination et prophylaxie des sujets contacts.",
    HCSP, saisie=multiple("+Lutte antivectorielle", "+Contrôle de l’environnement", "+Prophylaxie des sujets contacts", "Antibiothérapie de la population générale du secteur", "Fermeture des frontières systématique")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("smit-n3-prev1", "145-12", "sante-publique", "Prévention des infections transmissibles", "match", 2,
    "Associer chaque mode de transmission à la mesure de prévention",
    ["Appariement"],
    ["Transmission", "Hygiène"],
    "Prévention",
    "Mesures de prévention : agir sur la chaîne de transmission ; précautions standard pour tous (hygiène des mains par friction hydroalcoolique, gants si contact avec liquides biologiques ou peau lésée, protection, gestion des accidents d’exposition au sang) ; précautions complémentaires : contact (surblouse), gouttelettes (masque chirurgical), air (masque FFP2, chambre en pression négative) ; isolement ; vaccination.",
    SPF, saisie=appariement(("Gouttelettes (grippe)", "Masque chirurgical"), ("Air (tuberculose)", "Masque FFP2"), ("Contact (BMR)", "Surblouse et gants"), ("Précautions standard", "Friction hydroalcoolique"))))

# --- couverture 2026-12 (vague 53) ---
C(Carte("smit-u3-sur1", "145-02", "sante-publique", "Surveillance : sources", "multiple", 2,
    "Surveillance des maladies transmissibles en France : sources de données ?",
    ["Déclaration obligatoire", "Réseau Sentinelles", "Centres nationaux de référence"],
    ["Surveillance", "Données"],
    "Sources",
    "Surveillance : déclaration obligatoire (ARS puis Santé publique France), réseaux sentinelles de médecins, centres nationaux de référence, laboratoires, données hospitalières ; objectifs : alerte, suivi des tendances, évaluation des mesures ; RSI (OMS) et ECDC au niveau international.",
    SPF, saisie=multiple("+Déclaration obligatoire", "+Réseau Sentinelles", "+Centres nationaux de référence", "Dossier pharmaceutique", "Registre des naissances")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-145-01", "145-08", "sante-publique", "Transmission des infections", "unique", 7,
    "Varicelle hospitalisée : quelles précautions ajouter aux précautions standard ?",
    ["Air et contact"],
    ["Chambre seule, porte fermée", "Masque FFP2"],
    "Santé publique",
    "Jusqu’aux croûtes.",
    ("CMIT · ECN Pilly, item 145 Surveillance des maladies infectieuses transmissibles", "https://www.infectiologie.com"), saisie=unique("+Air et contact", "Gouttelettes seules", "Contact seul", "Aucune")))
C(Carte("v70-145-02", "145-13", "sante-publique", "Éviction scolaire", "unique", 7,
    "Scarlatine : quand l’enfant peut-il retourner à l’école ?",
    ["Après 24 h d’antibiotique"],
    ["Guide du HCSP", "Contagiosité interrompue"],
    "Délai",
    "HCSP 2023 : 24 h après le début de l’antibiotique (48 h auparavant). Impétigo étendu : 72 h.",
    ("HCSP · Conduite à tenir autour des infections à streptocoque A (2023)", "https://www.hcsp.fr"), saisie=unique("+Après 24 h d’antibiotique", "Après un prélèvement négatif", "Après 10 jours", "Après desquamation")))
C(Carte("v70-145-03", "145-13", "sante-publique", "Éviction scolaire", "unique", 7,
    "Varicelle : quelle éviction de l’école en France ?",
    ["Fréquentation déconseillée en phase aiguë"],
    ["Guide du HCSP", "Informer les immunodéprimées"],
    "Santé publique",
    "Pas d’éviction obligatoire.",
    ("HCSP · Guide des conduites à tenir en cas de maladies infectieuses dans une collectivité d’enfants (2012)", "https://www.hcsp.fr"), saisie=unique("+Fréquentation déconseillée en phase aiguë", "Éviction légale de 21 jours", "Fermeture de la classe", "Éviction jusqu’au vaccin")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-145-04", "145-04", "sante-publique", "Surveillance des infections", "unique", 7,
    "R0 à 4 : quelle couverture vaccinale interrompt la transmission ?",
    ["75 %"],
    ["Formule 1 − 1/R0", "Vaccin parfait supposé"],
    "Proportion",
    "Rougeole : 95 %.",
    ("CMIT · ECN Pilly, item 145 Surveillance des maladies infectieuses transmissibles", "https://www.infectiologie.com"), saisie=unique("+75 %", "25 %", "40 %", "50 %")))
C(Carte("v70-145-05", "145-04", "methodologie", "Surveillance des infections", "unique", 7,
    "Épidémie en collectivité : quel graphique montre sa dynamique ?",
    ["Histogramme des cas"],
    ["Un bâton par jour de début", "Source ponctuelle : pic unique"],
    "Méthode",
    "Dit « courbe épidémique ».",
    ("CMIT · ECN Pilly, item 145 Surveillance des maladies infectieuses transmissibles", "https://www.infectiologie.com"), saisie=unique("+Histogramme des cas", "Courbe ROC", "Forest plot", "Boîte à moustaches")))
C(Carte("v70-145-06", "145-05", "methodologie", "Tests diagnostiques", "unique", 7,
    "Sensibilité 90 %, spécificité 90 % : quel rapport de vraisemblance positif ?",
    ["9"],
    ["Se / (1 − Sp)", "> 10 : apport fort"],
    "Seuil",
    "RV négatif : 0,11.",
    ("Santé publique France · Maladies à déclaration obligatoire", "https://www.santepubliquefrance.fr"), saisie=unique("+9", "0,9", "1", "81")))
C(Carte("v71-145-01", "145-04", "seuils", "L’immunité de groupe", "unique", 4,
    "Un cas en contamine quatre : quelle proportion immunisée arrête l’épidémie ?",
    ["75 %"],
    ["Calcul par 1 − 1/R0", "Efficacité supposée parfaite"],
    "Proportion",
    "Avec R0 à 15, il faudrait dépasser 90 %.",
    ("CMIT · ECN Pilly, item 145 Surveillance des maladies infectieuses transmissibles", "https://www.infectiologie.com"), saisie=unique("+75 %", "25 %", "40 %", "95 %")))
C(Carte("v71-145-02", "145-04", "methodologie", "Dessiner l’épidémie", "unique", 3,
    "Investigation d’une TIAC : que trace-t-on pour voir le pic des malades ?",
    ["Histogramme des cas"],
    ["Date de début en abscisse", "Source commune ou propagée"],
    "Graphique",
    "Un pic unique évoque une source commune.",
    ("CMIT · ECN Pilly, item 145 Surveillance des maladies infectieuses transmissibles", "https://www.infectiologie.com"), saisie=unique("+Histogramme des cas", "Courbe de survie de Kaplan-Meier", "Diagramme en secteurs", "Forest plot")))
C(Carte("v71-145-03", "145-01", "mecanismes", "Au-dessus de un", "unique", 1,
    "Chaque malade contamine deux personnes : que va faire l’épidémie ?",
    ["Extension"],
    ["R0 supérieur à 1", "Seuil d’immunité collective"],
    "Évolution",
    "Le nombre de cas croît tant que R dépasse 1.",
    ("Santé publique France · Maladies à déclaration obligatoire", "https://www.santepubliquefrance.fr"), saisie=unique("+Extension", "Extinction", "Stabilité", "Disparition saisonnière")))
C(Carte("v71-145-04", "145-01", "mecanismes", "La courbe se retourne", "unique", 2,
    "Confinement, le R effectif passe à 0,7 : que devient le nombre de nouveaux cas ?",
    ["Décroissance de l’épidémie"],
    ["Moins d’un cas secondaire par malade", "Mesures ou immunité"],
    "Signification",
    "Chaque malade contamine moins d’une personne.",
    ("Santé publique France · Maladies à déclaration obligatoire", "https://www.santepubliquefrance.fr"), saisie=unique("+Décroissance de l’épidémie", "Croissance exponentielle", "Plateau durable", "Second pic immédiat")))
C(Carte("v71-145-05", "145-01", "mecanismes", "Passer d’un être à l’autre", "unique", 2,
    "Rage, grippe ou gale : quel point commun les réunit malgré des voies différentes ?",
    ["Agent transmis d’un hôte"],
    ["Direct, vecteur ou environnement", "Homme ou animal"],
    "Définition",
    "La voie peut être directe, vectorielle ou environnementale.",
    ("Santé publique France · Maladies à déclaration obligatoire", "https://www.santepubliquefrance.fr"), saisie=unique("+Agent transmis d’un hôte", "Fièvre obligatoire", "Vaccin disponible", "Origine virale")))
C(Carte("v71-145-06", "145-12", "prises-en-charge", "Rester à la maison", "unique", 1,
    "Prévention des infections : quelle mesure agit sur le réservoir à l’école ?",
    ["L’éviction d’un enfant malade"],
    ["Scarlatine, rougeole", "Durée réglementée"],
    "Mesure",
    "La vaccination, elle, protège l’hôte réceptif.",
    ("HCSP · Guide des conduites à tenir en cas de maladies infectieuses dans une collectivité d’enfants (2012)", "https://www.hcsp.fr"), saisie=unique("+L’éviction d’un enfant malade", "La vaccination des camarades", "Le port de gants par le maître", "Le lavage des tables")))
C(Carte("v71-145-07", "145-12", "prises-en-charge", "Le moustique est un maillon", "unique", 2,
    "Chaîne de transmission du chikungunya : quelle mesure la rompt ?",
    ["La lutte antivectorielle"],
    ["Eaux stagnantes", "Aedes"],
    "Mesure",
    "Le contrôle de l’environnement en est un autre exemple.",
    ("HCSP · Guide des conduites à tenir en cas de maladies infectieuses dans une collectivité d’enfants (2012)", "https://www.hcsp.fr"), saisie=unique("+La lutte antivectorielle", "L’isolement aérien", "L’éviction scolaire", "La désinfection des selles")))
C(Carte("v71-145-08", "145-12", "prises-en-charge", "Traiter avant la fièvre", "unique", 2,
    "Prévention des maladies interhumaines : que proposer autour d’un méningocoque ?",
    ["La prophylaxie des sujets contacts"],
    ["Rifampicine", "Moins de dix jours"],
    "Mesure",
    "La vaccination la complète selon le sérogroupe.",
    ("HCSP · Guide des conduites à tenir en cas de maladies infectieuses dans une collectivité d’enfants (2012)", "https://www.hcsp.fr"), saisie=unique("+La prophylaxie des sujets contacts", "La lutte antivectorielle", "La fermeture de l’hôpital", "Un régime alimentaire")))
C(Carte("v71-145-09", "145-12", "prises-en-charge", "Les yeux aussi", "unique", 1,
    "Aspiration trachéale en réanimation : quel équipement complète le masque ?",
    ["Des lunettes en cas de projection"],
    ["Visage", "Gestes éclaboussants"],
    "Équipement",
    "Les excreta et le linge sont aussi gérés avec précaution.",
    ("HCSP · Guide des conduites à tenir en cas de maladies infectieuses dans une collectivité d’enfants (2012)", "https://www.hcsp.fr"), saisie=unique("+Des lunettes en cas de projection", "Un casque antibruit", "Une blouse stérile", "Des gants plombés")))
C(Carte("v71-145-10", "145-08", "prises-en-charge", "Des vésicules partout chez un greffé", "unique", 7,
    "Zona disséminé de l’immunodéprimé : quelles précautions complémentaires ?",
    ["Air et contact"],
    ["Chambre à pression négative", "Masque FFP2"],
    "Précautions",
    "Le soignant non immunisé n’entre pas.",
    ("CMIT · ECN Pilly, item 145 Surveillance des maladies infectieuses transmissibles", "https://www.infectiologie.com"), saisie=unique("+Air et contact", "Gouttelettes seules", "Contact seul", "Aucune en plus des précautions standard")))
C(Carte("v71-145-11", "145-13", "prises-en-charge", "Des croûtes à attendre", "unique", 7,
    "Varicelle, fréquentation de l’école déconseillée : jusqu’à quel stade de l’éruption ?",
    ["Lésions toutes en croûtes"],
    ["Contagieuse 48 h avant l’éruption", "Femme enceinte à protéger"],
    "Stade",
    "L’éviction n’est pas obligatoire, mais conseillée en phase aiguë.",
    ("HCSP · Guide des conduites à tenir en cas de maladies infectieuses dans une collectivité d’enfants (2012)", "https://www.hcsp.fr"), saisie=unique("+Lésions toutes en croûtes", "Premières vésicules", "Chute des croûtes", "Fin du prurit")))
