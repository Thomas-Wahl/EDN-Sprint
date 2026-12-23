"""Item 338 · Œdème de Quincke et anaphylaxie."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

SFMU = ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf")
WAO = ("World Allergy Organization · Anaphylaxis guidance 2020", "https://doi.org/10.1016/j.waojou.2020.100472")
CREAK = ("CREAK · Centre de référence des angiœdèmes à kinines", "https://www.angioedeme-creak.fr")

LOT = Lot(items=[338], theme={338: "infectio"}, icone={338: "immune"}, etiquette={338: "Anaphylaxie"})
C = LOT.cartes.append

C(Carte("anaph-phases", "338-01", "mecanismes", "Sensibilisation puis déclenchement", "order", 2,
    "Ordonne les étapes d’une anaphylaxie IgE-dépendante.",
    ["Sensibilisation, IgE sur mastocytes, réexposition, dégranulation"],
    ["Premier contact asymptomatique", "Histamine, tryptase"],
    "Deux phases",
    "Anaphylaxie IgE-dépendante : une phase de sensibilisation, cliniquement muette (production d’IgE spécifiques qui se fixent sur mastocytes et basophiles), puis une phase de déclenchement lors d’une réexposition, l’allergène pontant les IgE et provoquant la dégranulation (histamine, tryptase, leucotriènes). Une anaphylaxie non IgE (activation directe des mastocytes) peut survenir dès le premier contact.",
    WAO, saisie=ordre("Premier contact avec l’allergène", "Production d’IgE spécifiques", "Fixation des IgE sur les mastocytes", "Réexposition", "Dégranulation des mastocytes")))
C(Carte("anaph-allergenes", "338-01", "etiologies", "Catégories d’allergènes", "match", 2,
    "Associe chaque catégorie d’allergène à un exemple typique.",
    ["Médicaments, aliments, venins, latex"],
    ["Curares au bloc", "Arachide chez l’enfant"],
    "Allergènes",
    "Principales causes : médicaments (curares, antibiotiques bêtalactamines, AINS, produits de contraste iodés), aliments (arachide, fruits à coque, lait, œuf, poissons, crustacés, sésame ; premières causes chez l’enfant), venins d’hyménoptères (guêpe, abeille, frelon), latex. Une part reste idiopathique.",
    WAO, saisie=appariement(("Médicament au bloc opératoire", "Curare"), ("Aliment chez l’enfant", "Arachide"), ("Venin", "Guêpe"), ("Matériel de soins", "Latex"))))
C(Carte("anaph-ao-hista", "338-02", "signes", "Angiœdème histaminique", "multi", 2,
    "Caractéristiques d’un angiœdème histaminique ?",
    ["Œdème ferme, pâle, du visage, associé à une urticaire, régressif en moins de 48 h"],
    ["Histamine", "Tissus lâches"],
    "Peau",
    "L’angiœdème histaminique (œdème de Quincke) est une urticaire profonde : tuméfaction ferme, blanc rosé, tendue, plus douloureuse que prurigineuse, touchant les zones lâches (paupières, lèvres, langue, larynx, organes génitaux), associée souvent à une urticaire superficielle, régressant en moins de 24 à 48 h, sensible aux antihistaminiques et aux corticoïdes.",
    SFMU, saisie=multiple("+Urticaire superficielle associée", "+Atteinte des lèvres et paupières", "+Régression en moins de 48 h", "+Efficacité des antihistaminiques", "Durée de 3 à 5 jours", "Résistance à l’adrénaline")))
C(Carte("anaph-ao-gravite", "338-02", "signes", "Angiœdème laryngé", "multi", 2,
    "Signes d’atteinte laryngée au cours d’un angiœdème ?",
    ["Dysphonie, dysphagie, hypersialorrhée, stridor"],
    ["Urgence vitale", "Adrénaline"],
    "Larynx",
    "Signes d’œdème laryngé : modification de la voix (voix rauque, dysphonie), gêne à la déglutition, hypersialorrhée, sensation de gorge serrée, stridor inspiratoire, détresse respiratoire. Ils imposent l’adrénaline en urgence.",
    SFMU, saisie=multiple("+Dysphonie", "+Hypersialorrhée", "+Stridor", "+Dysphagie", "Prurit palmaire isolé", "Rhinorrhée")))
C(Carte("anaph-criteres", "338-03", "scores", "Critères diagnostiques de l’anaphylaxie", "truefalse", 2,
    "Diagnostic d’anaphylaxie : vrai ou faux ?",
    ["Début brutal ; atteinte cutanée avec respiratoire, hémodynamique ou digestive ; ou hypotension après allergène connu"],
    ["Cutané absent dans 10 à 20 %", "Traitement sans délai"],
    "Clinique",
    "L’anaphylaxie est une réaction d’hypersensibilité systémique grave, d’installation rapide (minutes à quelques heures). Diagnostic clinique : atteinte cutanéo-muqueuse associée à une atteinte respiratoire, une hypotension ou des signes digestifs sévères ; ou, après exposition à un allergène connu du patient, hypotension ou bronchospasme ou atteinte laryngée même sans signe cutané (absent dans 10 à 20 % des cas).",
    WAO, saisie=vrai_faux("V Le diagnostic est clinique | Le diagnostic repose sur la tryptase", "V Les signes cutanés peuvent manquer | Les signes cutanés sont constants", "F Il faut attendre la tryptase pour traiter | On n’attend pas la tryptase pour traiter", "V Une hypotension après un allergène connu suffit | Une hypotension après un allergène connu ne suffit pas")))
C(Carte("anaph-grades", "338-03", "scores", "Grades de Ring et Messmer", "match", 3,
    "Associe chaque grade de réaction anaphylactique à sa description.",
    ["I cutané, II modéré multiviscéral, III menaçant, IV arrêt"],
    ["Classification de Ring et Messmer", "Guide l’adrénaline"],
    "Grade",
    "Classification de Ring et Messmer : grade I, signes cutanéo-muqueux généralisés ; grade II, atteinte multiviscérale modérée (hypotension modérée, tachycardie, toux, dyspnée, signes digestifs) ; grade III, atteinte menaçant la vie (collapsus, bronchospasme sévère, œdème laryngé) ; grade IV, arrêt cardio-respiratoire.",
    SFMU, saisie=appariement(("Grade I", "Signes cutanéo-muqueux généralisés"), ("Grade II", "Atteinte multiviscérale modérée"), ("Grade III", "Atteinte menaçant la vie"), ("Grade IV", "Arrêt cardio-respiratoire"))))
C(Carte("anaph-bradykinique", "338-04", "maladies", "Angiœdème bradykinique", "sort", 2,
    "Range ces caractéristiques : angiœdème histaminique ou bradykinique ?",
    ["Bradykinique : sans urticaire, durable, abdominal, IEC, résistant aux antihistaminiques"],
    ["Déficit en C1-inhibiteur", "Icatibant"],
    "Sans urticaire",
    "L’angiœdème bradykinique est un œdème blanc, non prurigineux, sans urticaire, durant 2 à 5 jours, avec crises abdominales douloureuses possibles, résistant aux antihistaminiques, aux corticoïdes et à l’adrénaline. Causes : IEC, sartans, gliptines, déficit héréditaire ou acquis en C1-inhibiteur. Traitement de la crise grave : icatibant ou concentré de C1-inhibiteur.",
    CREAK, saisie=tri("Histaminique", "Bradykinique", a=["Urticaire associée", "Régression en moins de 48 h", "Réponse aux antihistaminiques"], b=["Œdème sous IEC", "Douleurs abdominales récidivantes", "Durée de 3 jours"])))
C(Carte("anaph-gravite", "338-05", "signes", "Facteurs de gravité de l’anaphylaxie", "multi", 2,
    "Facteurs de gravité d’une anaphylaxie ?",
    ["Œdème laryngé, bronchospasme, hypotension, asthme, bêtabloquants, cardiopathie"],
    ["Rapidité d’installation", "Âge"],
    "Gravité",
    "Gravité clinique : atteinte laryngée, bronchospasme, hypotension, troubles de conscience, installation très rapide. Facteurs de risque de forme grave : asthme mal contrôlé, cardiopathie, âge élevé, traitement par bêtabloquant (résistance à l’adrénaline) ou IEC, mastocytose, effort, alcool, retard d’administration de l’adrénaline.",
    SFMU, saisie=multiple("+Asthme mal contrôlé", "+Traitement bêtabloquant", "+Atteinte laryngée", "+Retard à l’adrénaline", "Urticaire isolée", "Jeune âge sans antécédent")))
C(Carte("anaph-adrenaline-im", "338-06", "medicaments", "Adrénaline intramusculaire", "range", 1,
    "Dose d’adrénaline IM chez l’adulte en cas d’anaphylaxie ?",
    ["0,5 mg"],
    ["Dose selon le poids", "Face antérolatérale de la cuisse"],
    "0,01 mg/kg",
    "L’adrénaline intramusculaire est le traitement de première intention, sans délai, dès le grade II : 0,01 mg/kg (maximum 0,5 mg chez l’adulte, 0,3 mg chez l’enfant), dans la face antérolatérale de la cuisse, renouvelable toutes les 5 à 10 minutes. Auto-injecteurs : 0,15 mg (enfant de moins de 25 kg environ) et 0,3 mg.",
    SFMU, saisie=curseur("Adrénaline", 0.5, 0.1, 1, 0.05, "mg"),
    precisions=[P("Délai de renouvellement si inefficace ?", saisie=intervalle("Délai", 5, 10, 1, 30, 1, "min"))]))
C(Carte("anaph-im-site", "338-06", "prises-en-charge", "Administrer l’adrénaline", "truefalse", 1,
    "Adrénaline dans l’anaphylaxie : vrai ou faux ?",
    ["IM dans la cuisse, sans délai, même chez le coronarien ou la femme enceinte"],
    ["Aucune contre-indication absolue", "Épinéphrine"],
    "Sans délai",
    "L’adrénaline (épinéphrine) n’a pas de contre-indication absolue dans l’anaphylaxie, y compris chez le sujet âgé, coronarien ou la femme enceinte. La voie IM dans la face antérolatérale de la cuisse est préférée à la voie sous-cutanée (absorption plus rapide). Tout retard augmente la mortalité.",
    SFMU, saisie=vrai_faux("V La cuisse est le site recommandé | Le deltoïde est le site recommandé", "V Il n’y a pas de contre-indication absolue | L’insuffisance coronarienne contre-indique l’adrénaline", "F La voie sous-cutanée est préférable | La voie intramusculaire est préférable", "F Les antihistaminiques passent avant l’adrénaline | L’adrénaline passe avant les antihistaminiques")))
C(Carte("anaph-eviction", "338-07", "prises-en-charge", "Arrêter l’exposition à l’allergène", "multi", 1,
    "Gestes d’arrêt de l’exposition à l’allergène ?",
    ["Arrêter la perfusion suspecte, retirer le dard, cesser l’aliment, retirer le latex"],
    ["En même temps que l’adrénaline", "Position adaptée"],
    "Éviction",
    "Il faut immédiatement interrompre l’exposition : arrêter l’injection ou la perfusion du médicament suspect, retirer un dard d’abeille, cesser l’ingestion de l’aliment, retirer le matériel en latex, sans retarder l’adrénaline. Position : allongé jambes surélevées si hypotension, demi-assis si dyspnée, latérale si troubles de conscience, décubitus latéral gauche chez la femme enceinte.",
    SFMU, saisie=multiple("+Arrêter la perfusion du médicament suspect", "+Retirer le dard d’abeille", "+Retirer les gants en latex", "+Jambes surélevées si hypotension", "Faire vomir", "Mettre debout le patient hypotendu")))
C(Carte("anaph-symptomatique", "338-08", "prises-en-charge", "Traitement symptomatique", "sort", 2,
    "Range ces traitements : première ligne ou complément ?",
    ["Adrénaline, oxygène, remplissage d’abord ; antihistaminiques et corticoïdes en complément"],
    ["Cristalloïdes 20 mL/kg", "Surveillance 6 à 24 h"],
    "Hiérarchie",
    "Première ligne : adrénaline IM, oxygène, remplissage par cristalloïdes (20 mL/kg) si hypotension, appel à l’aide et monitorage. Compléments : salbutamol inhalé pour le bronchospasme, antihistaminiques anti-H1 pour les signes cutanés, corticoïdes (rôle incertain, pas en urgence initiale). Surveillance d’au moins 6 h (24 h si grave) car une réaction biphasique est possible.",
    SFMU, saisie=tri("Première ligne", "Complément", a=["Adrénaline IM", "Remplissage par cristalloïdes", "Oxygène"], b=["Antihistaminique H1", "Corticoïde", "Salbutamol si bronchospasme"])))
C(Carte("anaph-iv", "338-09", "medicaments", "Adrénaline intraveineuse", "truefalse", 3,
    "Adrénaline IV dans l’anaphylaxie : vrai ou faux ?",
    ["Titration par bolus de 0,05 à 0,1 mg ou perfusion, sous monitorage ; 1 mg si arrêt"],
    ["Choc réfractaire", "Risque d’arythmie"],
    "Titration",
    "La voie IV est réservée au choc réfractaire, chez un patient monitoré, par un médecin expérimenté : titration par bolus de 0,05 à 0,1 mg chez l’adulte (grade III), ou perfusion continue (0,05 à 0,1 µg/kg/min) adaptée à la réponse. En cas d’arrêt cardiaque : 1 mg IV toutes les 3 à 5 minutes. Le surdosage expose à des arythmies et à l’ischémie myocardique.",
    SFMU, saisie=vrai_faux("V La voie IV se titre par petits bolus | La voie IV se donne en bolus unique de 1 mg", "V Le monitorage est indispensable | Le monitorage est facultatif", "F Un bolus IV de 1 mg est donné au patient hypotendu | La voie IV se titre par bolus de 50 à 100 µg chez l’adulte", "V L’arrêt cardiaque impose 1 mg IV | L’arrêt cardiaque impose 0,1 mg IV")))
C(Carte("anaph-respiratoire", "338-10", "prises-en-charge", "Forme respiratoire", "match", 2,
    "Associe chaque atteinte respiratoire à son traitement complémentaire.",
    ["Bronchospasme : salbutamol ; œdème laryngé : adrénaline nébulisée ; asphyxie : intubation"],
    ["Après l’adrénaline IM", "Intubation difficile"],
    "Respiratoire",
    "Après l’adrénaline IM et l’oxygène : bronchospasme, bêta-2 mimétique inhalé ou nébulisé (salbutamol) ; œdème laryngé, adrénaline nébulisée en complément ; détresse asphyxique, intubation (difficile, matériel de voies aériennes difficiles, cricothyroïdotomie possible).",
    SFMU, saisie=appariement(("Bronchospasme", "Salbutamol nébulisé"), ("Œdème laryngé", "Adrénaline nébulisée"), ("Asphyxie", "Intubation"))))
C(Carte("anaph-tryptase", "338-11", "biologie", "Prélèvements précoces", "truefalse", 2,
    "Prélèvements dans l’anaphylaxie : vrai ou faux ?",
    ["Tryptase 30 min à 2 h après le début, contrôle à distance ; histamine très précoce"],
    ["Ne retarde pas le traitement", "Bilan allergologique"],
    "Tryptase",
    "Prélèvements sans retarder le traitement : tryptase sérique entre 30 minutes et 2 heures après le début des signes (pic), et dosage de base à distance (après 24 h) pour comparaison et recherche de mastocytose ; histamine plasmatique dans les premières 30 minutes. Ils documentent la dégranulation et sont utiles notamment au bloc opératoire.",
    SFMU, saisie=vrai_faux("V La tryptase se dose entre 30 min et 2 h | La tryptase se dose après 48 h", "V Un dosage de base est fait à distance | Un dosage de base est inutile", "F On attend la tryptase avant l’adrénaline | On n’attend pas la tryptase pour injecter l’adrénaline", "V L’histamine s’élève très précocement | L’histamine s’élève tardivement")))
C(Carte("anaph-prevention", "338-12", "prises-en-charge", "Prévenir la récidive", "multi", 2,
    "Mesures de prévention après une anaphylaxie ?",
    ["Bilan allergologique, éviction, carte d’allergie, deux auto-injecteurs, PAI"],
    ["Désensibilisation aux venins", "Pharmacovigilance"],
    "Prévention",
    "Après une anaphylaxie : consultation d’allergologie (tests cutanés 4 à 6 semaines après, IgE spécifiques), éviction de l’allergène et des réactions croisées, carte ou bracelet d’allergie, prescription de deux stylos auto-injecteurs d’adrénaline avec éducation, projet d’accueil individualisé à l’école, désensibilisation en cas d’allergie aux venins d’hyménoptères, déclaration de pharmacovigilance pour un médicament.",
    WAO, saisie=multiple("+Consultation d’allergologie", "+Deux stylos d’adrénaline", "+Carte d’allergie", "+Projet d’accueil individualisé", "Corticothérapie au long cours", "Tests cutanés dans les 48 h")))
C(Carte("anaph-ao-ttt", "338-08", "prises-en-charge", "Traitement de l’angiœdème bradykinique", "single", 3,
    "Angiœdème laryngé sous IEC, sans urticaire, résistant à l’adrénaline : traitement ?",
    ["Icatibant ou concentré de C1-inhibiteur"],
    ["Arrêt définitif de l’IEC", "Centre de référence"],
    "Bradykinine",
    "Un angiœdème bradykinique grave (atteinte laryngée) se traite par un antagoniste du récepteur B2 de la bradykinine (icatibant, sous-cutané) ou un concentré de C1-inhibiteur ; l’IEC est arrêté définitivement (sartans avec prudence). Antihistaminiques et corticoïdes sont inefficaces.",
    CREAK, saisie=unique("+Icatibant ou C1-inhibiteur", "Corticoïdes IV à forte dose", "Antihistaminique H1", "Salbutamol nébulisé")))

# Reprise de l’historique des anciennes cartes de l’item (retirées avant la révision).
HISTORIQUE = {
    "anaph-phases": "lot-338-01",
    "anaph-ao-hista": "lot-338-02",
    "anaph-criteres": "lot-338-03",
    "anaph-bradykinique": "lot-338-04",
    "anaph-gravite": "lot-338-05",
    "anaph-adrenaline-im": "lot-338-06",
    "anaph-eviction": "lot-338-07",
    "anaph-symptomatique": "lot-338-08",
    "anaph-iv": "lot-338-09",
    "anaph-respiratoire": "lot-338-10",
    "anaph-tryptase": "lot-338-11",
    "anaph-prevention": "lot-338-12"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("anaph-v-bb", "338-05", "etiologies", "Gravité d’une anaphylaxie", "single", 6,
    "Traitement qui aggrave une anaphylaxie et réduit l’effet de l’adrénaline ?",
    ["Bêtabloquant"],
    ["Récepteur", "Glucagon", "Cardiologique"],
    "Résistance",
    "Facteurs de gravité de l’anaphylaxie : œdème laryngé, bronchospasme, hypotension, asthme sévère, cardiopathie, bêtabloquants (choc plus sévère, résistance à l’adrénaline : glucagon), IEC, retard à l’adrénaline, mastocytose, effort.",
    WAO, saisie=unique("+Bêtabloquant", "Paracétamol", "Statine", "Inhibiteur de la pompe à protons")))
C(Carte("anaph-v-evic", "338-07", "prises-en-charge", "Arrêter l’exposition", "truefalse", 6,
    "Stopper l’exposition à l’allergène : vrai ou faux ?",
    ["Arrêter le produit, retirer le dard"],
    ["Perfusion", "Hyménoptère", "Seringue"],
    "Premier geste",
    "Premier geste devant une anaphylaxie : arrêter l’exposition (stopper la perfusion du médicament ou du produit de contraste suspect, retirer le dard d’abeille rapidement, arrêter l’aliment), puis adrénaline IM, position adaptée, appel à l’aide.",
    SFMU, saisie=vrai_faux("V On arrête la perfusion du produit suspect | On ralentit la perfusion du produit suspect",
                           "V On retire rapidement le dard d’abeille | On laisse le dard d’abeille en place",
                           "F On termine l’antibiotique en cours avant d’agir | On arrête l’antibiotique en cours d’emblée")))
C(Carte("anaph-v-stylos", "338-12", "prises-en-charge", "Prévention de la récidive", "single", 6,
    "Après une anaphylaxie à une piqûre de guêpe : prescription à la sortie ?",
    ["Deux stylos d’adrénaline"],
    ["Auto-injecteur", "Trousse", "Formation"],
    "Toujours sur soi",
    "Prévention : bilan allergologique à distance, éviction, carte d’allergie, deux stylos auto-injecteurs d’adrénaline avec formation, plan d’action écrit, immunothérapie au venin d’hyménoptère si indiquée, déclaration de pharmacovigilance si médicament.",
    WAO, saisie=unique("+Deux stylos d’adrénaline", "Corticoïde au long cours", "Antihistaminique quotidien à vie", "Vaccin antitétanique")))
C(Carte("anaph-w-grav1", "338-05", "signes", "Gravité de l’angiœdème", "single", 6,
    "Angiœdème : signe d’atteinte laryngée ?",
    ["Dysphonie"],
    ["Voix", "Larynx", "Obstruction"],
    "Signe ORL",
    "Signes de gravité d’un angiœdème : atteinte laryngée (dysphonie, voix rauque, dysphagie, hypersialorrhée, stridor), atteinte respiratoire (bronchospasme), signes cardiovasculaires (hypotension, tachycardie), digestifs, signant une anaphylaxie.",
    SFMU, saisie=unique("+Dysphonie", "Prurit", "Urticaire superficielle", "Œdème palpébral bilatéral isolé")))
C(Carte("anaph-w-grav2", "338-05", "seuils", "Gravité de l’anaphylaxie", "single", 6,
    "Anaphylaxie de grade III : signe caractéristique ?",
    ["Collapsus"],
    ["Hémodynamique", "Choc", "Classification"],
    "Grade",
    "Classification de Ring et Messmer : I signes cutanéomuqueux ; II atteinte multiviscérale modérée ; III atteinte mettant en jeu la vie (collapsus, bronchospasme sévère, troubles du rythme) ; IV arrêt cardiorespiratoire.",
    SFMU, saisie=unique("+Collapsus", "Urticaire généralisée", "Arrêt cardiaque", "Hypotension modérée transitoire")))
C(Carte("anaph-w-stop1", "338-07", "prises-en-charge", "Arrêt de l’exposition", "single", 6,
    "Anaphylaxie peropératoire : premier geste vis-à-vis de l’allergène ?",
    ["Arrêter les perfusions suspectes"],
    ["Curare", "Antibiotique", "Latex"],
    "Supprimer la cause",
    "Stopper l’exposition : arrêter la perfusion ou l’injection en cours (antibiotique, curare, produit de contraste), retirer le dard d’abeille, faire cracher l’aliment ; ne pas faire vomir. Puis adrénaline IM.",
    SFMU, saisie=unique("+Arrêter les perfusions suspectes", "Changer de voie veineuse", "Ralentir la perfusion", "Poursuivre la perfusion et ajouter un antihistaminique")))
C(Carte("anaph-w-stop2", "338-07", "prises-en-charge", "Arrêt de l’exposition", "single", 6,
    "Piqûre d’abeille avec dard visible : conduite ?",
    ["Retirer rapidement le dard"],
    ["Venin", "Sac", "Grattage"],
    "Limiter l’injection",
    "Après piqûre d’abeille, retirer le dard rapidement (en grattant ou à la pince), car le sac à venin continue d’injecter. La rapidité importe plus que la technique. Les guêpes ne laissent pas leur dard.",
    WAO, saisie=unique("+Retirer rapidement le dard", "Laisser le dard en place", "Appliquer de la chaleur", "Inciser la peau autour de la piqûre")))
C(Carte("anaph-w-prev", "338-12", "prises-en-charge", "Prévention de la récidive", "single", 6,
    "Après anaphylaxie : délai du bilan allergologique ?",
    ["4 à 6 semaines"],
    ["Tests cutanés", "Allergologue", "Période réfractaire"],
    "Délai des tests",
    "Prévention : éviction de l’allergène suspect, trousse d’urgence avec 2 stylos d’adrénaline auto-injectable, carte d’allergique, plan d’action écrit, consultation d’allergologie à 4-6 semaines (tests cutanés), désensibilisation aux venins si indiquée.",
    SFMU, saisie=unique("+4 à 6 semaines", "Le lendemain", "Après 1 an", "Dans les 24 heures suivant la réaction")))
C(Carte("anaph-w-adr-dose", "338-06", "medicaments", "Adrénaline IM", "single", 6,
    "Anaphylaxie de l’enfant : dose d’adrénaline IM ?",
    ["0,01 mg/kg"],
    ["Poids", "Cuisse", "Stylo"],
    "Posologie pédiatrique",
    "Adrénaline IM : 0,01 mg/kg (maximum 0,5 mg chez l’adulte), face antérolatérale de la cuisse, à répéter après 5 à 10 minutes si besoin. Stylos auto-injectables : 0,15 mg (15-30 kg), 0,3 mg (> 30 kg).",
    SFMU, saisie=unique("+0,01 mg/kg", "0,1 mg/kg", "1 mg/kg", "0,5 mg quel que soit le poids")))
C(Carte("anaph-w-adr-rep", "338-06", "medicaments", "Adrénaline IM", "single", 6,
    "Anaphylaxie : délai avant de répéter l’adrénaline IM si persistance ?",
    ["5 à 10 minutes"],
    ["Réinjection", "Absence d’amélioration", "Surveillance"],
    "Répétition",
    "L’adrénaline IM peut être répétée toutes les 5 à 10 minutes en l’absence d’amélioration. Après deux injections IM inefficaces, passer à l’adrénaline IV titrée sous scope.",
    SFMU, saisie=unique("+5 à 10 minutes", "1 heure", "24 heures", "Pas de réinjection, passage au corticoïde")))
C(Carte("anaph-w-sympt1", "338-08", "prises-en-charge", "Traitement symptomatique", "single", 6,
    "Anaphylaxie avec hypotension : position du patient ?",
    ["Allongé, jambes surélevées"],
    ["Retour veineux", "Choc", "Décubitus"],
    "Position",
    "Position : allongé jambes surélevées si hypotension, demi-assis si détresse respiratoire, PLS si troubles de conscience. Ne pas lever brutalement le patient (risque de désamorçage). Oxygène, remplissage par cristalloïdes 20 mL/kg.",
    SFMU, saisie=unique("+Allongé, jambes surélevées", "Assis", "Debout", "Demi-assis jambes pendantes au bord du lit")))
C(Carte("anaph-w-sympt2", "338-08", "medicaments", "Traitement symptomatique", "single", 6,
    "Anaphylaxie avec hypotension après adrénaline : remplissage initial ?",
    ["Cristalloïdes 20 mL/kg"],
    ["Bolus", "Sérum salé", "Volume"],
    "Expansion volémique",
    "Remplissage par cristalloïdes isotoniques (20 mL/kg, renouvelable) en cas d’hypotension. Antihistaminiques et corticoïdes : adjuvants sans effet sur le pronostic immédiat, jamais à la place de l’adrénaline.",
    SFMU, saisie=unique("+Cristalloïdes 20 mL/kg", "Albumine 20 %", "Glucosé 5 % 500 mL", "Hydroxyéthylamidon à forte dose")))
C(Carte("anaph-w-diag1", "338-02", "signes", "Angiœdème histaminique", "single", 6,
    "Angiœdème histaminique : signe associé fréquent ?",
    ["Urticaire superficielle"],
    ["Prurit", "Papules", "Peau"],
    "Signe cutané",
    "Angiœdème histaminique : œdème ferme, pâle ou rosé, des paupières, lèvres, langue, larynx, souvent associé à une urticaire superficielle prurigineuse, d’installation rapide, régressant en < 24-48 h, sensible aux antihistaminiques et à l’adrénaline.",
    WAO, saisie=unique("+Urticaire superficielle", "Douleur abdominale isolée", "Fièvre", "Œdème déclive des membres inférieurs")))
C(Carte("anaph-w-diag2", "338-02", "seuils", "Angiœdème histaminique", "single", 6,
    "Angiœdème histaminique : durée habituelle d’une poussée ?",
    ["< 24 à 48 heures"],
    ["Régression", "Fugace", "Sans séquelle"],
    "Évolution",
    "Angiœdème histaminique : régression en moins de 24-48 heures. Angiœdème bradykinique : plus durable (2 à 5 jours), sans urticaire ni prurit, résistant aux antihistaminiques et corticoïdes.",
    CREAK, saisie=unique("+< 24 à 48 heures", "2 à 5 jours", "Plusieurs semaines", "Plus de trois mois sans traitement")))
C(Carte("anaph-w-diag3", "338-03", "signes", "Diagnostic de l’anaphylaxie", "single", 6,
    "Anaphylaxie : délai typique d’apparition après l’exposition ?",
    ["Minutes à quelques heures"],
    ["Rapide", "Chronologie", "Contact"],
    "Délai",
    "Anaphylaxie : installation rapide (minutes à quelques heures) d’une atteinte cutanéomuqueuse et respiratoire ou cardiovasculaire ; ou hypotension/bronchospasme après exposition à un allergène connu, même sans signe cutané.",
    WAO, saisie=unique("+Minutes à quelques heures", "Plusieurs jours", "Plusieurs semaines", "Après un délai de dix jours environ")))
C(Carte("anaph-w-diag4", "338-03", "signes", "Diagnostic de l’anaphylaxie", "single", 6,
    "Anaphylaxie possible sans signe cutané ?",
    ["Oui"],
    ["Peau normale", "Allergène connu", "Hypotension"],
    "Piège",
    "Les signes cutanés manquent dans ≈ 10-20 % des anaphylaxies, en particulier dans les formes graves avec collapsus d’emblée. Une hypotension ou un bronchospasme après exposition à un allergène connu suffit au diagnostic.",
    WAO, saisie=unique("+Oui", "Non, l’urticaire est requise", "Non, chez l’enfant", "Oui, uniquement chez l’asthmatique")))
C(Carte("anaph-w-iv", "338-09", "medicaments", "Adrénaline IV", "single", 6,
    "Adrénaline IV dans l’anaphylaxie : mode d’administration ?",
    ["Titration par petits bolus sous scope"],
    ["Monitorage", "Réanimation", "Microgrammes"],
    "Voie spécialisée",
    "Adrénaline IV : réservée aux équipes entraînées, sous monitorage, par titration (bolus de 10-20 µg en grade II, 100-200 µg en grade III, toutes les 1-2 minutes) puis relais en perfusion continue. En arrêt cardiaque : 1 mg IV.",
    SFMU, saisie=unique("+Titration par petits bolus sous scope", "Bolus de 1 mg d’emblée", "Sous-cutanée", "Injection intramusculaire dans le deltoïde")))
C(Carte("anaph-w-resp", "338-10", "medicaments", "Forme respiratoire", "single", 6,
    "Anaphylaxie avec bronchospasme persistant après adrénaline : traitement associé ?",
    ["Salbutamol inhalé"],
    ["Bronchodilatateur", "Nébulisation", "Bêta-2"],
    "Traitement complémentaire",
    "Bronchospasme : adrénaline IM d’abord, puis bêta-2 mimétiques inhalés (salbutamol nébulisé), oxygène, position demi-assise. Œdème laryngé : adrénaline en aérosol possible en complément.",
    SFMU, saisie=unique("+Salbutamol inhalé", "Antihistaminique oral", "Antitussif", "Théophylline orale à libération prolongée")))
C(Carte("anaph-w-brady", "338-04", "medicaments", "Angiœdème bradykinique", "single", 6,
    "Médicament classiquement responsable d’angiœdème bradykinique ?",
    ["IEC"],
    ["Antihypertenseur", "Enzyme de conversion", "Bradykinine"],
    "Cause iatrogène",
    "Angiœdème bradykinique : héréditaire (déficit en C1-inhibiteur) ou acquis, médicamenteux (IEC, sartans, gliptines, inhibiteurs de mTOR) ; sans urticaire, résistant à l’adrénaline ; traitement : icatibant ou concentré de C1-inhibiteur.",
    CREAK, saisie=unique("+IEC", "Bêtabloquant", "Paracétamol", "Inhibiteur calcique dihydropyridine")))
C(Carte("anaph-w-tryp", "338-11", "biologie", "Prélèvements précoces", "single", 6,
    "Anaphylaxie : moment du premier dosage de tryptase ?",
    ["30 min à 2 h après le début"],
    ["Pic", "Mastocyte", "Dosage"],
    "Fenêtre de prélèvement",
    "Tryptase sérique : premier dosage 30 min à 2 h après le début, second à distance (≥ 24 h) pour le taux de base. Histamine : très précoce (< 30 min). Ces dosages appuient le diagnostic et le bilan allergologique.",
    SFMU, saisie=unique("+30 min à 2 h après le début", "À J7", "À 1 mois", "Avant la première injection d’adrénaline")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("anaph-x-ri1", "338-05", "scores", "Classification de Ring et Messmer", "order", 5,
    "Ordonne les grades de gravité de l’anaphylaxie.",
    ["Signes cutanéo-muqueux"],
    ["Grade I", "Grade IV", "Progression"],
    "Classification",
    "Classification de Ring et Messmer : I = signes cutanéo-muqueux ; II = atteinte multiviscérale modérée ; III = atteinte sévère menaçant la vie (collapsus, bronchospasme sévère, troubles du rythme) ; IV = arrêt cardiorespiratoire.",
    SFMU, saisie=ordre("Signes cutanéo-muqueux", "Atteinte multiviscérale modérée", "Collapsus ou bronchospasme sévère", "Arrêt cardiorespiratoire")))
C(Carte("anaph-x-la1", "338-05", "signes", "Angiœdème laryngé", "multi", 5,
    "Angiœdème : signes d’atteinte laryngée ?",
    ["Voix rauque", "Dysphagie", "Hypersialorrhée", "Stridor"],
    ["Voies aériennes", "Déglutition", "Bruit"],
    "Gravité ORL",
    "Atteinte laryngée d’un angiœdème : dysphonie ou voix rauque, dysphagie, hypersialorrhée, gêne respiratoire haute, stridor. Elle est un facteur de gravité immédiate, comme le bronchospasme, l’hypotension et les troubles de conscience.",
    WAO, saisie=multiple("+Voix rauque", "+Dysphagie", "+Hypersialorrhée", "+Stridor", "Œdème des paupières isolé", "Prurit palmaire")))
C(Carte("anaph-x-fr1", "338-05", "etiologies", "Facteurs de risque d’anaphylaxie grave", "multi", 5,
    "Facteurs de risque d’anaphylaxie grave ?",
    ["Asthme mal contrôlé", "Mastocytose", "Cardiopathie", "Bêtabloquant"],
    ["Terrain", "Mastocytes", "Traitement"],
    "Terrain",
    "Facteurs de risque de forme grave : asthme mal contrôlé, mastocytose, cardiopathie, âge avancé, prise de bêtabloquants ou d’IEC, effort ou alcool associé. L’installation très rapide est un facteur de gravité.",
    WAO, saisie=multiple("+Asthme mal contrôlé", "+Mastocytose", "+Cardiopathie", "+Bêtabloquant", "Eczéma de l’enfance guéri", "Rhinite saisonnière isolée")))
C(Carte("anaph-x-bb1", "338-05", "medicaments", "Anaphylaxie sous bêtabloquant", "single", 5,
    "Choc anaphylactique sous bêtabloquant résistant à l’adrénaline : traitement ?",
    ["Glucagon IV"],
    ["Inotrope", "Récepteurs", "Résistance"],
    "Recours",
    "Sous bêtabloquant, le choc est plus sévère et résiste à l’adrénaline : le glucagon IV (effet inotrope indépendant des récepteurs bêta) est proposé en complément du remplissage et de l’adrénaline.",
    SFMU, saisie=unique("+Glucagon IV", "Atropine IV", "Icatibant", "Naloxone en titration")))
C(Carte("anaph-x-gr1", "338-05", "signes", "Gravité de l’anaphylaxie", "truefalse", 5,
    "Gravité d’une anaphylaxie : vrai ou faux ?",
    ["Vrai"],
    ["Vitesse", "Conscience", "Grade"],
    "Critères",
    "Gravité : installation très rapide, atteinte laryngée, bronchospasme, hypotension ou choc, troubles de conscience, troubles du rythme. L’absence de signes cutanés n’exclut pas une anaphylaxie (jusqu’à 10-20 % des cas).",
    WAO, saisie=vrai_faux("V Une installation très rapide est un signe de gravité | Une installation très rapide est rassurante",
                         "V Des troubles de conscience signent la gravité | Des troubles de conscience sont sans valeur",
                         "F Les signes cutanés sont indispensables au diagnostic | Une anaphylaxie peut survenir sans signe cutané")))
C(Carte("anaph-x-po1", "338-08", "prises-en-charge", "Anaphylaxie : position", "match", 5,
    "Anaphylaxie : associe chaque situation à la position adaptée.",
    ["Hypotension : allongé, jambes surélevées"],
    ["Hémodynamique", "Respiration", "Conscience"],
    "Positionnement",
    "Position : allongé jambes surélevées si hypotension, demi-assis si détresse respiratoire, PLS si troubles de conscience. Ne pas lever brutalement le patient (risque d’arrêt par désamorçage).",
    SFMU, saisie=appariement(("Hypotension", "Allongé, jambes surélevées"), ("Détresse respiratoire", "Demi-assis"), ("Troubles de conscience", "Position latérale de sécurité"))))
C(Carte("anaph-x-su1", "338-08", "prises-en-charge", "Anaphylaxie : surveillance", "single", 5,
    "Anaphylaxie résolue : durée minimale de surveillance ?",
    ["6 heures"],
    ["Biphasique", "Rebond", "Observation"],
    "Surveillance",
    "Surveillance d’au moins 6 h après une anaphylaxie, 24 h si forme grave, car une réaction biphasique est possible ; ordonnance d’adrénaline auto-injectable et consultation d’allergologie.",
    SFMU, saisie=unique("+6 heures", "30 minutes", "1 heure", "72 heures en réanimation")))
C(Carte("anaph-x-ad1", "338-08", "medicaments", "Traitements adjuvants de l’anaphylaxie", "truefalse", 5,
    "Traitements adjuvants de l’anaphylaxie : vrai ou faux ?",
    ["Vrai"],
    ["Peau", "Pronostic", "Secondaire"],
    "Place des adjuvants",
    "Antihistaminiques anti-H1 pour les signes cutanés et corticoïdes : adjuvants sans effet sur le pronostic immédiat (rôle incertain des corticoïdes sur la réaction biphasique) ; ils ne remplacent jamais l’adrénaline et ne sont pas donnés en urgence initiale.",
    SFMU, saisie=vrai_faux("V Les anti-H1 traitent les signes cutanés | Les anti-H1 traitent le collapsus",
                         "V Les corticoïdes n’agissent pas sur le pronostic immédiat | Les corticoïdes sont le traitement de première ligne",
                         "V L’adrénaline passe avant les adjuvants | Les adjuvants passent avant l’adrénaline")))
C(Carte("anaph-x-bk1", "338-08", "medicaments", "Angiœdème bradykinique", "multi", 6,
    "Angiœdème bradykinique sous IEC : mesures ?",
    ["Icatibant", "Arrêt définitif de l’IEC", "Sartan avec prudence", "Surveillance laryngée"],
    ["Bradykinine", "Récepteur B2", "Classe"],
    "Spécificités",
    "Un angiœdème bradykinique grave (sans urticaire, peu sensible à l’adrénaline) se traite par un antagoniste du récepteur B2 de la bradykinine (icatibant) ou un concentré de C1-inhibiteur ; l’IEC est arrêté définitivement, les sartans repris avec prudence.",
    CREAK, saisie=multiple("+Icatibant", "+Arrêt définitif de l’IEC", "+Sartan avec prudence", "+Surveillance laryngée", "Réintroduction de l’IEC à demi-dose", "Antihistaminique oral et retour à domicile")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("anaph-j-ao1", "338-02", "signes", "Angiœdème histaminique", "truefalse", 5,
    "Angiœdème histaminique : vrai ou faux ?",
    ["Régression sous antihistaminique"],
    ["Zones lâches", "Urticaire"],
    "Clinique",
    "L’angiœdème histaminique touche les zones lâches (paupières, lèvres), souvent associé à une urticaire superficielle, régressif en < 24-48 h, sensible aux antihistaminiques et aux corticoïdes. Sensation de gorge serrée ou dysphonie : atteinte laryngée.",
    WAO, saisie=vrai_faux("V Il s’associe souvent à une urticaire superficielle | Il survient sans urticaire chez la plupart des patients",
                          "V Il régresse en moins de 48 heures | Il persiste plus d’une semaine",
                          "F Il résiste aux antihistaminiques | Il répond aux antihistaminiques")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("anaph-g-pre1", "338-12", "methodologie", "Anaphylaxie : enfant scolarisé", "single", 5,
    "Enfant scolarisé après anaphylaxie alimentaire : dispositif à mettre en place à l’école ?",
    ["Projet d’accueil individualisé"],
    ["Établissement", "Trousse"],
    "Prévention",
    "Prévention de la récidive : bilan allergologique à 4-6 semaines, éviction de l’allergène, carte d’allergie, deux stylos d’adrénaline et plan d’urgence écrit, PAI à l’école, désensibilisation aux venins d’hyménoptères si indiquée.",
    WAO, saisie=unique("+Projet d’accueil individualisé", "Certificat médical de non-contagion annuel", "Dossier de handicap MDPH", "Éviction scolaire de 15 jours")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("anaph-e-brad1", "338-04", "signes", "Angiœdème bradykinique : durée", "single", 4,
    "Angiœdème bradykinique : durée habituelle d’une crise ?",
    ["2 à 5 jours"],
    ["Sans urticaire", "Lent", "Abdominal"],
    "Durée",
    "Angiœdème bradykinique : sans urticaire ni prurit, d’installation lente, durant 2 à 5 jours, avec crises abdominales douloureuses possibles ; résistant aux antihistaminiques et corticoïdes ; crise grave : icatibant ou concentré de C1-inhibiteur.",
    CREAK, saisie=unique("+2 à 5 jours", "Moins d’une heure", "6 semaines", "6 heures")))
C(Carte("anaph-e-brad2", "338-04", "medicaments", "Crise bradykinique grave", "single", 5,
    "Angiœdème bradykinique laryngé : traitement spécifique ?",
    ["Icatibant"],
    ["Antagoniste", "B2", "Sous-cutané"],
    "Traitement",
    "Traitement de la crise grave : icatibant (antagoniste du récepteur B2 de la bradykinine) ou concentré de C1-inhibiteur.",
    CREAK, saisie=unique("+Icatibant", "Adrénaline IM", "Cétirizine", "Méthylprednisolone")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("anaph-b-resp2", "338-10", "prises-en-charge", "Position dans l’anaphylaxie respiratoire", "single", 4,
    "Anaphylaxie avec dyspnée sans hypotension : position ?",
    ["Demi-assise"],
    ["Respiration", "Confort"],
    "Position",
    "En cas de détresse respiratoire sans collapsus : position demi-assise ; jambes surélevées si hypotension.",
    WAO, saisie=unique("+Demi-assise", "Décubitus dorsal strict", "Trendelenburg", "Debout")))
C(Carte("anaph-b-resp3", "338-10", "prises-en-charge", "Œdème laryngé", "single", 5,
    "Œdème laryngé anaphylactique : préparation spécifique ?",
    ["Voies aériennes difficiles"],
    ["Intubation", "Cricothyroïdotomie"],
    "Préparation",
    "Œdème laryngé : prévoir le matériel de voies aériennes difficiles, intubation par un opérateur expérimenté, cricothyroïdotomie possible.",
    SFMU, saisie=unique("+Voies aériennes difficiles", "Ponction pleurale", "Sonde gastrique", "Voie intra-osseuse")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("anaph-n-iv1", "338-09", "medicaments", "Adrénaline IV dans l’anaphylaxie", "single", 5,
    "Anaphylaxie grade II réfractaire : adrénaline IV ?",
    ["Bolus de 10-20 µg"],
    ["Titration", "Scope"],
    "Posologie",
    "La voie IV est réservée au choc réfractaire, aux équipes entraînées, sous scope : bolus titrés de 10-20 µg en grade II, 100-200 µg en grade III, puis relais en perfusion continue ; arrêt cardiaque : 1 mg IV toutes les 3 à 5 minutes. Le surdosage expose à des arythmies et à l’ischémie myocardique.",
    SFMU, saisie=unique("+Bolus de 10-20 µg", "1 mg IV direct", "5 mg en sous-cutané", "0,5 mg en bolus IV")))
C(Carte("anaph-n-iv2", "338-09", "medicaments", "Adrénaline et arrêt cardiaque", "single", 5,
    "Arrêt cardiaque anaphylactique : adrénaline ?",
    ["1 mg toutes les 3-5 min"],
    ["IV", "RCP"],
    "Dose",
    "En cas d’arrêt cardiaque : 1 mg IV toutes les 3 à 5 minutes selon l’algorithme de RCP.",
    SFMU, saisie=unique("+1 mg toutes les 3-5 min", "0,01 mg/kg en sous-cutané", "10 µg en dose unique", "0,5 mg IM puis rien")))
C(Carte("anaph-n-iv3", "338-09", "complications", "Surdosage en adrénaline IV", "multiple", 5,
    "Adrénaline IV : risques d’un surdosage ?",
    ["Arythmie", "Ischémie myocardique", "Poussée hypertensive"],
    ["Titration", "Bolus"],
    "Risques",
    "Le surdosage d’adrénaline IV expose à des arythmies, une ischémie myocardique et une poussée hypertensive : titration sous scope.",
    SFMU, saisie=multiple("+Arythmie", "+Ischémie myocardique", "+Poussée hypertensive", "Hypoglycémie", "Bradycardie isolée")))
C(Carte("anaph-n-im1", "338-06", "medicaments", "Adrénaline IM", "single", 4,
    "Anaphylaxie, enfant de 20 kg : stylo d’adrénaline ?",
    ["150 µg"],
    ["Auto-injecteur", "Poids"],
    "Dose",
    "L’adrénaline intramusculaire (0,01 mg/kg, face antérolatérale de la cuisse) est le traitement de première intention ; tout retard augmente la mortalité. Stylos auto-injectables : 150 µg chez l’enfant de moins de 25 kg environ, 300 µg au-delà. Après deux injections IM inefficaces, passer à l’adrénaline IV titrée sous scope.",
    SFMU, saisie=unique("+150 µg", "1 mg", "500 µg", "50 µg")))
C(Carte("anaph-n-im2", "338-06", "prises-en-charge", "Échec de l’adrénaline IM", "single", 5,
    "Deux injections IM d’adrénaline inefficaces : suite ?",
    ["Adrénaline IV titrée"],
    ["Scope", "Réfractaire"],
    "Escalade",
    "Après deux injections IM inefficaces, passer à l’adrénaline IV titrée sous scope.",
    SFMU, saisie=unique("+Adrénaline IV titrée", "Troisième dose IM puis attente", "Corticoïdes à forte dose", "Antihistaminique IV")))
C(Carte("anaph-n-pos1", "338-07", "prises-en-charge", "Position dans l’anaphylaxie", "match", 5,
    "Anaphylaxie : associer situation et position",
    ["Associer"],
    ["Installation", "Hémodynamique"],
    "Positions",
    "Premier geste devant une anaphylaxie : interrompre immédiatement l’exposition (retirer le dard après piqûre d’abeille, arrêter la perfusion). Position : allongé jambes surélevées si choc, demi-assis si dyspnée, latérale si troubles de conscience, décubitus latéral gauche chez la femme enceinte.",
    WAO, saisie=appariement(("Choc", "Jambes surélevées"), ("Dyspnée", "Demi-assis"), ("Troubles de conscience", "Position latérale"), ("Grossesse", "Latéral gauche"))))

# --- couverture 2026-12 (vague 15) ---
C(Carte("anaph-m-dg1", "338-03", "signes", "Diagnostic de l’anaphylaxie", "truefalse", 5,
    "Anaphylaxie : vrai ou faux ?",
    ["Évaluer"],
    ["Ring", "Hypersensibilité"],
    "Diagnostic",
    "Réaction d’hypersensibilité systémique grave d’installation rapide ; l’atteinte cutanée est absente dans 10 à 20 % des cas, en particulier dans les formes graves avec collapsus d’emblée ; grades de Ring et Messmer (III : collapsus, bronchospasme sévère ; IV : arrêt).",
    SFMU, saisie=vrai_faux("V Signes cutanés absents dans 10 à 20 % des cas | Signes cutanés absents dans moins de 1 % des cas", "V Collapsus d’emblée possible sans urticaire | Collapsus précédé d’une urticaire par définition", "V Grade III : bronchospasme sévère ou collapsus | Grade III : urticaire isolée")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("anaph-t-mec1", "338-01", "mecanismes", "Phases de l’anaphylaxie", "order", 4,
    "Anaphylaxie IgE-dépendante : séquence ?",
    ["Sensibilisation", "Réexposition", "Dégranulation mastocytaire"],
    ["Allergène", "Phases"],
    "Physiopathologie",
    "Anaphylaxie IgE-dépendante : phase de sensibilisation (production d’IgE spécifiques fixées sur les mastocytes), puis une phase de déclenchement lors d’une réexposition (dégranulation, histamine). Non IgE-dépendante : activation directe des mastocytes (produits de contraste iodés, opioïdes, vancomycine). Une part reste idiopathique.",
    WAO, saisie=ordre("Sensibilisation", "Réexposition", "Dégranulation mastocytaire")))
C(Carte("anaph-t-all1", "338-01", "etiologies", "Allergènes de l’anaphylaxie", "match", 4,
    "Anaphylaxie : cause typique ?",
    ["Appariement"],
    ["Âge", "Catégories"],
    "Allergènes",
    "Aliments : premières causes chez l’enfant (arachide, fruits à coque, lait, œuf). Médicaments (bêtalactamines, curares, AINS) et venins d’hyménoptères chez l’adulte. Activation directe : produits de contraste iodés.",
    WAO, saisie=appariement(("Enfant", "Aliments"), ("Bloc opératoire", "Curares"), ("Piqûre de guêpe", "Venin d’hyménoptère"), ("Activation directe", "Produit de contraste iodé"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("anaph-i-pre1", "338-11", "biologie", "Anaphylaxie : prélèvements", "match", 4,
    "Dosage et délai de prélèvement : appariez.",
    ["Appariement"],
    ["Mastocyte", "Dégranulation"],
    "Prélèvements",
    "Prélèvements sans retarder le traitement : histamine plasmatique dans les premières 30 minutes ; tryptase sérique entre 30 minutes et 2 heures, puis tryptase de base à distance (≥ 24 h) pour la recherche de mastocytose. Ils documentent la dégranulation mastocytaire, appuient le diagnostic et sont utiles notamment au bloc opératoire.",
    SFMU, saisie=appariement(("Histamine", "Dans les 30 premières minutes"), ("Tryptase au pic", "Entre 30 minutes et 2 heures"), ("Tryptase de base", "Au-delà de 24 heures"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("anaph-s2-brad1", "338-04", "medicaments", "Angiœdème bradykinique", "truefalse", 3,
    "Angiœdème bradykinique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œdème", "C1-inhibiteur"],
    "Bradykinine",
    "Angiœdème bradykinique : œdème blanc, ferme, non prurigineux, sans urticaire, durant 2 à 5 jours, avec crises abdominales douloureuses possibles ; héréditaire (déficit en C1-inhibiteur) ou acquis (IEC, déficit acquis en C1-inhibiteur). Inefficacité des antihistaminiques, corticoïdes et adrénaline. Traitement de la crise grave : icatibant (antagoniste du récepteur B2 de la bradykinine) ou concentré de C1-inhibiteur.",
    CREAK, saisie=vrai_faux("V Pas d’urticaire associée | Urticaire habituelle", "V Icatibant dans la crise grave | Antihistaminique dans la crise grave", "V IEC : cause possible | IEC : traitement")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("anaph-u2-rec1", "338-12", "prises-en-charge", "Prévention de la récidive d’anaphylaxie", "multiple", 2,
    "Après une anaphylaxie : prévention de la récidive ?",
    ["Stylo d’adrénaline auto-injectable", "Plan d’action écrit", "Bilan allergologique", "Désensibilisation aux venins si indiquée", "Antihistaminique quotidien à vie"],
    ["Allergie", "Récidive"],
    "Prévention",
    "Après une anaphylaxie : éviction de l’allergène, prescription de 2 stylos d’adrénaline auto-injectable, plan d’action écrit, éducation, bilan allergologique, carte d’allergique, immunothérapie au venin d’hyménoptère si indiquée, déclaration de pharmacovigilance pour un médicament.",
    SFMU, saisie=multiple("+Stylo d’adrénaline auto-injectable", "+Plan d’action écrit", "+Bilan allergologique", "+Désensibilisation aux venins si indiquée", "Antihistaminique quotidien à vie", "Corticothérapie orale au long cours")))
C(Carte("anaph-u2-res1", "338-10", "prises-en-charge", "Anaphylaxie respiratoire", "order", 3,
    "Anaphylaxie avec détresse respiratoire : ordonner la prise en charge.",
    ["Ordre"],
    ["Bronchospasme", "Allergie"],
    "Séquence",
    "En cas de détresse respiratoire sans collapsus : position assise, adrénaline IM 0,01 mg/kg, oxygène, puis bêta-2 mimétiques inhalés si bronchospasme ; jambes surélevées si hypotension. Œdème laryngé menaçant : intubation par un opérateur expérimenté, cricothyroïdotomie possible.",
    SFMU, saisie=ordre("Adrénaline IM", "Oxygène", "Bêta-2 mimétiques inhalés", "Réévaluation et surveillance")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("anaph-b3-ao1", "338-02", "signes", "Angiœdème : aspect", "multiple", 2,
    "Angiœdème histaminique : aspect et évolution ?",
    ["Zones de peau lâche", "Plus douloureux que prurigineux", "Régressif en moins de 48 heures"],
    ["Œdème", "Urticaire"],
    "Œdème",
    "Angiœdème histaminique : œdème ferme, pâle, touchant les zones lâches (paupières, lèvres, organes génitaux), d’évolution fugace (< 24-48 h), plus douloureuse que prurigineuse, souvent associé à une urticaire superficielle ; signes d’atteinte laryngée (dysphonie, dysphagie, hypersialorrhée, sensation de gorge serrée) : ils imposent l’adrénaline en urgence.",
    WAO, saisie=multiple("+Zones de peau lâche", "+Plus douloureux que prurigineux", "+Régressif en moins de 48 heures", "Érythème en cocarde", "Durée de plusieurs semaines")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("anaph-d3-resp1", "338-10", "prises-en-charge", "Anaphylaxie respiratoire", "match", 2,
    "Atteinte respiratoire anaphylactique et traitement complémentaire : appariez.",
    ["Appariement"],
    ["Allergie", "Respiration"],
    "Traitements",
    "Anaphylaxie à forme respiratoire : adrénaline IM (0,01 mg/kg, maximum 0,5 mg) en premier, position demi-assise, oxygène ; bronchospasme persistant : salbutamol inhalé ou nébulisé ; œdème laryngé : adrénaline nébulisée, préparation d’une intubation difficile ; arrêt respiratoire : ventilation et RCP.",
    SFMU, saisie=appariement(("Bronchospasme persistant", "Salbutamol inhalé"), ("Œdème laryngé", "Adrénaline nébulisée"), ("Hypoxémie", "Oxygène"))))
C(Carte("anaph-d3-brad1", "338-04", "maladies", "Angiœdème bradykinique", "multiple", 2,
    "Angiœdème bradykinique : caractéristiques ?",
    ["Absence d’urticaire", "Durée de 2 à 5 jours", "Crises abdominales"],
    ["Œdème", "Bradykinine"],
    "Caractéristiques",
    "Angiœdème bradykinique : œdème blanc, ferme, sans urticaire ni prurit, durable (2 à 5 jours), récidivant, crises abdominales pseudo-occlusives, risque laryngé, résistant aux antihistaminiques et aux corticoïdes ; causes : héréditaire (déficit en C1 inhibiteur), IEC, gliptines, sartans ; traitement des crises graves : icatibant, concentré de C1 inhibiteur.",
    WAO, saisie=multiple("+Absence d’urticaire", "+Durée de 2 à 5 jours", "+Crises abdominales", "Efficacité des antihistaminiques", "Urticaire associée")))
C(Carte("anaph-d3-iv1", "338-09", "medicaments", "Adrénaline IV : modalités", "truefalse", 3,
    "Adrénaline intraveineuse : indications et doses, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Allergie", "Choc"],
    "Adrénaline",
    "Adrénaline IV dans l’anaphylaxie : réservée au choc réfractaire à l’IM, sous monitorage ; titration par bolus (10 à 20 µg en grade II, 100 à 200 µg en grade III) ou perfusion continue ; arrêt cardiaque : 1 mg toutes les 3 à 5 minutes ; risques d’un surdosage : arythmies, ischémie myocardique, poussée hypertensive.",
    SFMU, saisie=vrai_faux("V Sous monitorage cardiaque | Sans monitorage cardiaque", "V Titration par petits bolus | Bolus d’1 mg en grade II", "F En première intention avant l’IM | Après échec de l’IM")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("anaph-g3-bk1", "338-02", "maladies", "Angiœdème bradykinique", "multiple", 3,
    "Angiœdème bradykinique : caractéristiques ?",
    ["Absence d’urticaire", "Durée de plusieurs jours", "Résistance aux antihistaminiques"],
    ["Œdème", "Bradykinine"],
    "Bradykinique",
    "Angiœdème bradykinique (héréditaire par déficit en C1-inhibiteur, ou médicamenteux : IEC, gliptines, sartans) : œdème blanc, ferme, non prurigineux, sans urticaire, durant 2 à 5 jours, crises abdominales douloureuses, risque laryngé ; résistant aux antihistaminiques, corticoïdes et adrénaline ; traitement : icatibant ou concentré de C1-inhibiteur.",
    CREAK, saisie=multiple("+Absence d’urticaire", "+Durée de plusieurs jours", "+Résistance aux antihistaminiques", "Prurit intense", "Réponse rapide aux corticoïdes")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("anaph-l3-aoe1", "338-02", "signes", "Angiœdème histaminique", "truefalse", 2,
    "Angiœdème histaminique (œdème de Quincke) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œdème", "Urticaire"],
    "Histaminique",
    "Angiœdème histaminique : œdème dermo-hypodermique touchant les zones lâches (paupières, lèvres), souvent associé à une urticaire superficielle, prurigineux, régressant en moins de 24-48 h, sensible aux antihistaminiques et corticoïdes ; sensation de gorge serrée et signes de gravité imposent l’adrénaline en urgence ; l’angiœdème bradykinique (héréditaire par déficit en C1-inhibiteur, IEC) dure 2 à 5 jours, sans urticaire, avec crises abdominales douloureuses.",
    SFMU, saisie=vrai_faux("V Touche les zones lâches | Épargne les zones lâches", "V Souvent associé à une urticaire | Associé à des crises abdominales sans urticaire", "F Dure 2 à 5 jours | Régresse en moins de 48 h")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("anaph-o3-ao1", "338-02", "maladies", "Angiœdème : histaminique ou bradykinique", "match", 2,
    "Associer chaque caractéristique au type d’angiœdème",
    ["Appariement"],
    ["Œdème", "Allergie"],
    "Angiœdème",
    "Angiœdème histaminique (œdème de Quincke) : associé à une urticaire superficielle, prurit, régresse en < 24 h, efficacité des antihistaminiques et de l’adrénaline ; signes de gravité (sensation de gorge serrée, modification de la voix, dysphagie, dyspnée) imposent l’adrénaline en urgence ; angiœdème bradykinique : sans urticaire ni prurit, durée 2-5 jours, douleurs abdominales, organes génitaux, IEC ou héréditaire par déficit en C1-inhibiteur, résistant aux antihistaminiques et corticoïdes (icatibant, concentré de C1-inhibiteur).",
    CREAK, saisie=appariement(("Urticaire associée et prurit", "Histaminique"), ("Sous IEC, sans urticaire", "Bradykinique"), ("Déficit en C1-inhibiteur", "Bradykinique héréditaire"), ("Gorge serrée avec urticaire", "Adrénaline IM"))))

# --- couverture 2026-12 (vague 50) ---
C(Carte("anaph-r3-del1", "338-06", "prises-en-charge", "Anaphylaxie : délai de l’adrénaline", "unique", 2,
    "Anaphylaxie : moment d’administration de l’adrénaline IM ?",
    ["Immédiatement"],
    ["Allergie", "Urgence"],
    "Délai",
    "L’adrénaline intramusculaire est le traitement de première intention de l’anaphylaxie, à injecter immédiatement : tout retard augmente la mortalité ; répéter après 5 minutes si besoin ; après deux injections IM inefficaces, adrénaline IV titrée en milieu spécialisé ; stylos auto-injectables prescrits à la sortie.",
    SFMU, saisie=unique("+Immédiatement", "Après l’injection de corticoïdes IV", "Après les antihistaminiques", "Après le dosage de tryptase")))
C(Carte("anaph-r3-cor1", "338-08", "medicaments", "Anaphylaxie : corticoïdes", "unique", 2,
    "Anaphylaxie : place des corticoïdes ?",
    ["Adjuvants d’intérêt incertain"],
    ["Allergie", "Corticoïdes"],
    "Corticoïdes",
    "Traitement symptomatique de l’anaphylaxie : position adaptée, oxygène, remplissage, bronchodilatateurs ; les antihistaminiques traitent les signes cutanés ; rôle incertain des corticoïdes sur la réaction biphasique, jamais à la place de l’adrénaline ; un angiœdème bradykinique grave se traite par un antagoniste du récepteur B2 de la bradykinine (icatibant) ; ordonnance d’adrénaline auto-injectable.",
    SFMU, saisie=unique("+Adjuvants d’intérêt incertain", "Traitement de première intention à la place de l’adrénaline", "Contre-indiqués", "Seul traitement de la réaction biphasique")))

# --- questions nouvelles v69 ---
C(Carte("v69-338-01", "338-03", "biologie", "Tryptase de base", "unique", 7,
    "Anaphylaxie : quand prélever la tryptase de référence ?",
    ["Après 24 heures"],
    ["Comparer au pic", "Mastocytose si toujours haute"],
    "À distance",
    "On compare le dosage précoce (30 minutes à 2 heures) à un dosage à plus de 24 heures : une hausse > 1,2 × la base + 2 µg/L confirme la dégranulation.",
    ("World Allergy Organization · Anaphylaxis guidance 2020", "https://doi.org/10.1016/j.waojou.2020.100472"), saisie=unique("+Après 24 heures", "À 5 minutes", "Avant l’adrénaline", "Après un an")))
C(Carte("v69-338-02", "338-07", "prises-en-charge", "Allergène avalé", "unique", 5,
    "Anaphylaxie à l’arachide : quand faire vomir ?",
    ["Jamais"],
    ["Risque d’inhalation", "Adrénaline IM d’abord"],
    "Geste dangereux",
    "On retire l’aliment de la bouche, sans provoquer de vomissement : cela retarde l’adrénaline et expose à l’inhalation.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Jamais", "Dans la première heure", "Avant l’adrénaline", "Chez l’enfant seulement")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-338-01", "338-02", "mecanismes", "Angiœdème", "unique", 5,
    "Angiœdème bradykinique : quelle réponse attendre de l’adrénaline ?",
    ["Peu ou pas d’effet"],
    ["Icatibant", "Durée de 2 à 5 jours"],
    "Mécanisme",
    "Ni adrénaline, ni corticoïde, ni antihistaminique ne sont efficaces.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Peu ou pas d’effet", "Guérison en 5 minutes", "Aggravation constante", "Effet retardé d’un jour")))
C(Carte("v70-338-02", "338-03", "signes", "Anaphylaxie", "unique", 4,
    "Anaphylaxie du jeune enfant : quel changement de comportement alerte ?",
    ["Léthargie soudaine"],
    ["Pâleur, pleurs", "Après un aliment"],
    "Sémiologie",
    "Nourrisson : apathie, pleurs inconsolables, vomissements, pâleur.",
    ("World Allergy Organization · Anaphylaxis guidance 2020", "https://doi.org/10.1016/j.waojou.2020.100472"), saisie=unique("+Léthargie soudaine", "Bavardage inhabituel", "Appétit accru", "Sommeil paisible")))
C(Carte("v70-338-03", "338-03", "etiologies", "Anaphylaxie", "unique", 4,
    "Anaphylaxie de l’enfant : quelle cause domine ?",
    ["Aliments"],
    ["Arachide, lait, fruits à coque", "Repas"],
    "Étiologie",
    "Enfant : aliments ; adulte : médicaments et venins.",
    ("World Allergy Organization · Anaphylaxis guidance 2020", "https://doi.org/10.1016/j.waojou.2020.100472"), saisie=unique("+Aliments", "Médicaments", "Latex", "Exercice seul")))
C(Carte("v70-338-04", "338-03", "biologie", "Anaphylaxie", "unique", 5,
    "Tryptase : à quel moment le premier prélèvement ?",
    ["30 min à 2 heures"],
    ["Dégranulation", "À comparer au taux de base"],
    "Durée",
    "Pic entre 30 minutes et 2 heures, puis dosage de base après 24 heures.",
    ("World Allergy Organization · Anaphylaxis guidance 2020", "https://doi.org/10.1016/j.waojou.2020.100472"), saisie=unique("+30 min à 2 heures", "12 à 24 heures", "3 à 5 jours", "Une semaine plus tard")))
C(Carte("v70-338-05", "338-03", "maladies", "Anaphylaxie", "unique", 5,
    "Réaction deux temps après une anaphylaxie : quel qualificatif ?",
    ["Biphasique"],
    ["Récidive sans réexposition", "Dans les 72 heures"],
    "Diagnostic",
    "≈ 5 % des cas, surtout dans les 12 heures : justifie la surveillance.",
    ("World Allergy Organization · Anaphylaxis guidance 2020", "https://doi.org/10.1016/j.waojou.2020.100472"), saisie=unique("+Biphasique", "Croisée", "Paradoxale", "Retardée de type IV")))
C(Carte("v70-338-06", "338-05", "scores", "Anaphylaxie", "unique", 4,
    "Ring et Messmer : quel grade pour un arrêt cardiaque ?",
    ["Grade IV"],
    ["Quatre grades", "Gravité croissante"],
    "Évaluation",
    "I peau, II atteinte modérée de deux organes, III menace vitale, IV arrêt.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Grade IV", "Grade I", "Grade II", "Grade III")))
C(Carte("v70-338-07", "338-05", "signes", "Anaphylaxie", "unique", 5,
    "Angiœdème de la face : quel signe annonce l’asphyxie ?",
    ["Voix modifiée"],
    ["Salive non avalée", "Œdème laryngé"],
    "Sémiologie",
    "Dysphonie, dysphagie, hypersialorrhée, stridor : atteinte laryngée.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Voix modifiée", "Prurit des mains", "Larmoiement", "Rougeur du thorax")))
C(Carte("v70-338-08", "338-06", "medicaments", "Anaphylaxie", "unique", 4,
    "Adrénaline auto-injectable : quelle dose chez un adulte de 70 kg ?",
    ["300 à 500 µg"],
    ["Stylo", "Face externe de la cuisse"],
    "Quantité",
    "150 µg de 15 à 30 kg ; 300 µg au-delà ; 500 µg possible chez l’adulte.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+300 à 500 µg", "30 à 50 µg", "1 à 3 mg", "5 µg")))
C(Carte("v70-338-09", "338-06", "medicaments", "Anaphylaxie", "unique", 4,
    "Stylo d’adrénaline : peut-on piquer à travers un vêtement ?",
    ["Oui, si l’urgence l’impose"],
    ["Quelques secondes de pression", "Cuisse"],
    "Principe",
    "L’injection à travers un vêtement est possible : ne pas perdre de temps.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Oui, si l’urgence l’impose", "Oui, mais seulement au bras", "Non, peau désinfectée exigée", "Non, injection inefficace")))
C(Carte("v70-338-10", "338-06", "complications", "Anaphylaxie", "unique", 4,
    "Quelle voie d’adrénaline éviter hors réanimation dans l’anaphylaxie ?",
    ["Intraveineuse directe"],
    ["Troubles du rythme", "Dilution experte"],
    "Complication",
    "Le bolus IV non titré expose à infarctus et arythmie.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Intraveineuse directe", "Vaste externe", "Auto-injectable", "Intramusculaire dans la cuisse")))
C(Carte("v70-338-11", "338-07", "prises-en-charge", "Anaphylaxie", "unique", 4,
    "Anaphylaxie pendant une perfusion d’antibiotique : que garder en place ?",
    ["La voie veineuse"],
    ["Changer la tubulure", "Remplissage"],
    "Prise en charge",
    "Arrêter le produit, conserver l’accès veineux avec une nouvelle tubulure.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+La voie veineuse", "Le produit en cours", "La poche à débit réduit", "La sonde gastrique")))
C(Carte("v70-338-12", "338-07", "prises-en-charge", "Anaphylaxie", "unique", 4,
    "Anaphylaxie alimentaire à l’école : quel premier geste de l’enseignant ?",
    ["Injecter le stylo"],
    ["PAI", "Puis le 15"],
    "Geste",
    "Le PAI autorise l’injection par un tiers ; puis appel du 15.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Injecter le stylo", "Appeler les parents", "Donner de l’eau", "Faire vomir")))
C(Carte("v70-338-13", "338-07", "prises-en-charge", "Anaphylaxie", "unique", 5,
    "Allergie au latex : quels aliments éviter par réaction croisée ?",
    ["Banane, avocat, kiwi"],
    ["Syndrome latex-fruits", "Châtaigne"],
    "Nutrition",
    "Syndrome latex-fruits : avocat, banane, kiwi, châtaigne.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Banane, avocat, kiwi", "Lentille, pois, fève", "Bœuf, porc, agneau", "Lait, beurre, crème")))
C(Carte("v70-338-14", "338-07", "prises-en-charge", "Anaphylaxie", "unique", 4,
    "Étiquette alimentaire : combien d’allergènes doivent y figurer en évidence ?",
    ["14"],
    ["Gluten, œuf", "Lait, poisson"],
    "Nombre",
    "14 allergènes à déclaration obligatoire en Europe.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+14", "3", "40", "100")))
C(Carte("v70-338-15", "338-08", "medicaments", "Anaphylaxie", "unique", 4,
    "Anaphylaxie avec bronchospasme persistant : que nébuliser ?",
    ["Salbutamol"],
    ["Après l’adrénaline", "Oxygène"],
    "Traitement",
    "β2-mimétique nébulisé en complément de l’adrénaline IM.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Salbutamol", "Budésonide", "Sérum salé", "Acétylcystéine")))
C(Carte("v70-338-16", "338-12", "prises-en-charge", "Anaphylaxie", "unique", 4,
    "Anaphylaxie au venin de guêpe : quel traitement réduit le risque futur ?",
    ["Immunothérapie spécifique"],
    ["95 % d’efficacité", "Trois à cinq ans"],
    "Prise en charge",
    "Désensibilisation au venin : protection > 90 %.",
    ("World Allergy Organization · Anaphylaxis guidance 2020", "https://doi.org/10.1016/j.waojou.2020.100472"), saisie=unique("+Immunothérapie spécifique", "Bêtabloquant", "Vaccin antirabique", "Antihistaminique à vie")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-338-17", "338-02", "etiologies", "Angiœdème", "unique", 6,
    "Angiœdème héréditaire : quelle protéine manque ?",
    ["C1-inhibiteur"],
    ["C4 bas", "Crises abdominales"],
    "Biologie",
    "Transmission dominante ; crises favorisées par les œstrogènes.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+C1-inhibiteur", "C3", "Tryptase", "Antithrombine")))
C(Carte("v70-338-18", "338-02", "medicaments", "Angiœdème", "unique", 6,
    "Angiœdème héréditaire : quel médicament hormonal l’aggrave ?",
    ["Œstroprogestatif"],
    ["Contraception à changer", "Grossesse aussi"],
    "Traitement",
    "Un progestatif seul peut même réduire les crises. IEC contre-indiqués.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Œstroprogestatif", "Lévothyroxine", "Insuline", "Microprogestatif")))
C(Carte("v70-338-19", "338-05", "sante-publique", "Anaphylaxie", "unique", 5,
    "Anaphylaxie mortelle de l’adulte en France : quelle cause est la plus fréquente ?",
    ["Médicament"],
    ["Antibiotiques, curares", "Voie injectable"],
    "Santé publique",
    "Chez l’enfant, c’est l’aliment.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Médicament", "Aliment", "Cosmétique", "Effort")))
C(Carte("v70-338-20", "338-05", "etiologies", "Anaphylaxie", "unique", 6,
    "Anesthésie : quelle classe donne le plus d’anaphylaxies ?",
    ["Curares"],
    ["Succinylcholine", "Sensibilisation par la pholcodine"],
    "Étiologie",
    "Suivent antibiotiques et latex.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Curares", "Hypnotiques", "Opioïdes", "Anesthésiques locaux")))
C(Carte("v70-338-21", "338-08", "medicaments", "Anaphylaxie", "unique", 4,
    "Anaphylaxie : dans quel muscle injecter l’adrénaline ?",
    ["Cuisse"],
    ["Face antérolatérale", "À travers le vêtement"],
    "Anatomie",
    "Absorption plus rapide que dans le deltoïde.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Cuisse", "Fesse", "Épaule", "Mollet")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-338-22", "338-03", "signes", "Anaphylaxie", "unique", 6,
    "Anaphylaxie : quelle atteinte digestive retient-on ?",
    ["Vomissements répétés"],
    ["Douleurs abdominales", "Avec une atteinte d’un autre organe"],
    "Sémiologie",
    "Deux organes suffisent après une exposition probable.",
    ("World Allergy Organization · Anaphylaxis guidance 2020", "https://doi.org/10.1016/j.waojou.2020.100472"), saisie=unique("+Vomissements répétés", "Constipation", "Pyrosis isolé", "Ballonnement")))
C(Carte("v70-338-23", "338-03", "signes", "Anaphylaxie", "unique", 7,
    "Quelle baisse de tension suffit chez l’adulte exposé à son allergène ?",
    ["PAS < 90 mmHg"],
    ["Ou baisse de plus de 30 %", "Allergène connu"],
    "Sémiologie",
    "L’hypotension isolée est alors suffisante.",
    ("World Allergy Organization · Anaphylaxis guidance 2020", "https://doi.org/10.1016/j.waojou.2020.100472"), saisie=unique("+PAS < 90 mmHg", "PAS < 130 mmHg", "PAS < 110 mmHg", "PAD > 90 mmHg")))
C(Carte("v70-338-24", "338-06", "prises-en-charge", "Adrénaline IM", "unique", 6,
    "Adrénaline IM : dans quelle partie de la cuisse piquer ?",
    ["Face antéro-externe, tiers moyen"],
    ["Vaste latéral", "Aiguille perpendiculaire"],
    "Prise en charge",
    "Maintenir le stylo quelques secondes puis masser.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Face antéro-externe, tiers moyen", "Face interne", "Pli de l’aine", "Creux poplité")))
C(Carte("v70-338-25", "338-06", "medicaments", "Adrénaline IM", "unique", 7,
    "Patient sous bêtabloquant, adrénaline IM inefficace : quel antidote ?",
    ["Glucagon"],
    ["Action sans récepteur bêta", "Vomissements possibles"],
    "Traitement",
    "1 à 2 mg IV lente, puis relais.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Glucagon", "Atropine seule", "Naloxone", "Flumazénil")))
C(Carte("v70-338-26", "338-07", "prises-en-charge", "Anaphylaxie", "unique", 7,
    "Allergie au bloc : quelle famille de médicaments est la plus en cause ?",
    ["Curares"],
    ["Induction", "Bilan allergologique à 4-6 semaines"],
    "Prise en charge",
    "Les antibiotiques arrivent ensuite, avec le latex en recul.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Curares", "Halogénés", "Morphiniques", "Anesthésiques locaux")))
C(Carte("v70-338-27", "338-08", "medicaments", "Anaphylaxie", "unique", 6,
    "Stridor de l’anaphylaxie : quel aérosol associer à l’IM ?",
    ["Adrénaline"],
    ["Œdème laryngé", "5 mg"],
    "Traitement",
    "Prévoir une intubation difficile.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Adrénaline", "Ipratropium", "Budésonide seul", "Sérum salé")))
C(Carte("v70-338-28", "338-11", "biologie", "Anaphylaxie", "unique", 7,
    "Tryptase : à quoi sert le tube prélevé après 24 heures ?",
    ["Valeur de base"],
    ["Demi-vie de 2 heures", "Comparaison"],
    "Biologie",
    "Une base élevée fait chercher une mastocytose.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Valeur de base", "Valeur maximale", "Contrôle de qualité", "Dosage d’IgE")))
C(Carte("v70-338-29", "338-11", "biologie", "Anaphylaxie", "unique", 7,
    "Tryptase basale toujours haute : quelle maladie chercher ?",
    ["Mastocytose"],
    ["> 20 µg/L", "Mutation KIT D816V"],
    "Biologie",
    "Risque majeur avec les venins d’hyménoptères.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Mastocytose", "Myélome", "Hyperthyroïdie", "Carcinoïde")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-338-30", "338-12", "prises-en-charge", "Anaphylaxie", "unique", 5,
    "Stylo d’adrénaline : que vérifier régulièrement ?",
    ["Date de péremption"],
    ["Rappel sur le téléphone", "Solution limpide"],
    "Prise en charge",
    "S’entraîner avec un stylo factice.",
    ("World Allergy Organization · Anaphylaxis guidance 2020", "https://doi.org/10.1016/j.waojou.2020.100472"), saisie=unique("+Date de péremption", "Couleur du bouchon", "Marque", "Poids")))
C(Carte("v70-338-31", "338-12", "prises-en-charge", "Anaphylaxie", "unique", 8,
    "Anaphylaxie au blé déclenchée par l’effort : quel délai entre repas et sport ?",
    ["4 heures"],
    ["Oméga-5-gliadine", "Cofacteurs : alcool, AINS"],
    "Échéance",
    "Ne pas courir seul et garder ses stylos.",
    ("World Allergy Organization · Anaphylaxis guidance 2020", "https://doi.org/10.1016/j.waojou.2020.100472"), saisie=unique("+4 heures", "15 minutes", "24 heures", "1 heure")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-338-32", "338-06", "medicaments", "Anaphylaxie", "unique", 7,
    "Adrénaline IM : quel effet passe par les récepteurs alpha-1 ?",
    ["Vasoconstriction"],
    ["Remonte la pression", "Réduit l’œdème"],
    "Traitement",
    "Bêta-2 : bronches et mastocytes.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Vasoconstriction", "Bronchodilatation", "Tachycardie", "Lipolyse")))
C(Carte("v70-338-33", "338-07", "sante-publique", "Anaphylaxie", "unique", 7,
    "Anaphylaxie : combien de stylos d’adrénaline porter sur soi ?",
    ["2"],
    ["Défaillance ou dose insuffisante", "Plan écrit"],
    "Nombre",
    "Vérifier la date de péremption.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+2", "1", "4", "6")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-338-34", "338-07", "sante-publique", "Anaphylaxie", "unique", 7,
    "Réaction à un médicament injecté : combien de temps surveiller sur place ?",
    ["30 minutes"],
    ["Cabinet équipé en adrénaline", "Injection intramusculaire"],
    "Durée",
    "Vaccination d’un allergique.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+30 minutes", "2 minutes", "24 heures", "3 jours")))
C(Carte("v70-338-35", "338-08", "medicaments", "Anaphylaxie", "unique", 7,
    "Anaphylaxie : après combien de minutes répéter l’adrénaline ?",
    ["5"],
    ["Intramusculaire, face externe de cuisse", "Signes persistants"],
    "Nombre",
    "Perfusion si deux injections échouent.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+5", "20", "30", "45")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-338-36", "338-01", "signes", "Anaphylaxie", "unique", 7,
    "Réaction biphasique : quand peut survenir la seconde phase ?",
    ["Jusqu’à 72 heures, souvent 8"],
    ["Sans nouvelle exposition", "Surveillance hospitalière"],
    "Délai",
    "Au moins 6 heures d’observation.",
    ("World Allergy Organization · Anaphylaxis guidance 2020", "https://doi.org/10.1016/j.waojou.2020.100472"), saisie=unique("+Jusqu’à 72 heures, souvent 8", "Après 2 semaines", "Au bout d’un mois", "En moins d’une minute")))
C(Carte("v70-338-37", "338-04", "medicaments", "Angiœdème", "unique", 7,
    "Angiœdème sous IEC : quelle autre classe récente est à risque ?",
    ["Sacubitril-valsartan"],
    ["Néprilysine inhibée", "Délai de 36 heures après l’IEC"],
    "Traitement",
    "Ne jamais réintroduire l’IEC.",
    ("CREAK · Centre de référence des angiœdèmes à kinines", "https://www.angioedeme-creak.fr"), saisie=unique("+Sacubitril-valsartan", "Dapagliflozine", "Amlodipine", "Furosémide")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-338-38", "338-05", "medicaments", "Angiœdème", "unique", 7,
    "Quel antidiabétique favorise l’angiœdème bradykinique avec un IEC ?",
    ["Gliptine"],
    ["Dégradation de la bradykinine", "DPP-4"],
    "Traitement",
    "Le sacubitril aussi.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Gliptine", "Metformine", "Sulfamide", "Insuline")))
C(Carte("v70-338-39", "338-05", "signes", "Angiœdème", "unique", 7,
    "Quel siège de l’angiœdème menace la vie ?",
    ["Larynx"],
    ["Voix modifiée", "Dysphagie"],
    "Anatomie",
    "Mortalité de 25 % sans traitement dans la forme héréditaire.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Larynx", "Avant-bras", "Pieds", "Organes génitaux")))
C(Carte("v71-338-01", "338-12", "medicaments", "Stylo d’adrénaline de l’enfant", "unique", 6,
    "Enfant de 20 kg allergique : quel dosage de stylo d’adrénaline prescrire ?",
    ["0,15 mg"],
    ["Deux stylos", "Face externe de cuisse"],
    "Dose",
    "0,15 mg de 7,5 à 25 kg environ, 0,3 mg au-delà, 0,5 mg chez l’adulte corpulent. Toujours deux stylos et un plan écrit.",
    ("HAS, 2013", "https://www.has-sante.fr/jcms/c_1695744/fr/prise-en-charge-de-l-anaphylaxie"), saisie=unique("+0,15 mg", "0,5 mg", "1 mg", "0,01 mg")))
C(Carte("v71-338-02", "338-10", "medicaments", "Crise d’angiœdème héréditaire", "unique", 7,
    "Crise d’angiœdème héréditaire touchant le larynx : quel traitement sous-cutané ?",
    ["Icatibant"],
    ["Antagoniste B2", "Concentré de C1-inhibiteur"],
    "Traitement",
    "Icatibant SC ou concentré de C1-inhibiteur IV. Adrénaline, corticoïdes et antihistaminiques sont inefficaces.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Icatibant", "Adrénaline", "Dexchlorphéniramine", "Omalizumab")))
C(Carte("v71-338-03", "338-11", "mecanismes", "Tryptase", "unique", 4,
    "Quelle cellule libère la tryptase ?",
    ["Mastocyte"],
    ["Dégranulation", "Anaphylaxie"],
    "Cellule",
    "La tryptase du sang témoigne d’une activation massive des mastocytes. Les basophiles en contiennent très peu.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Mastocyte", "Plasmocyte", "Neutrophile", "Plaquette")))
C(Carte("v71-338-04", "338-11", "seuils", "Tryptase", "unique", 12,
    "Tryptase basale à 5 µg/L : quel pic signe l’activation mastocytaire ?",
    ["8 µg/L"],
    ["Formule 1,2 × base + 2", "Deux dosages"],
    "Seuil",
    "1,2 × 5 + 2 = 8. Un pic sous les normes du laboratoire peut donc être significatif chez un sujet à base faible.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+8 µg/L", "4 µg/L", "5,5 µg/L", "6,5 µg/L")))
C(Carte("v71-338-05", "338-11", "prises-en-charge", "Prélèvements et adrénaline", "unique", 3,
    "Anaphylaxie : que ne doit jamais retarder le prélèvement de tryptase ?",
    ["Adrénaline"],
    ["Traitement vital", "Priorité"],
    "Priorité",
    "L’injection intramusculaire passe avant tout. Le tube se prélève ensuite, idéalement entre 30 minutes et 2 heures.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Adrénaline", "Tests cutanés", "Consultation d’allergologie", "Compte rendu")))
C(Carte("v71-338-06", "338-11", "biologie", "Premier tube", "unique", 6,
    "Combien de temps après le début d’une anaphylaxie prélever la tryptase ?",
    ["30 minutes à 2 heures"],
    ["Pic précoce", "Deuxième tube à distance"],
    "Délai",
    "Un prélèvement tardif reste possible jusqu’à six heures.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+30 minutes à 2 heures", "24 à 48 heures", "5 à 7 jours", "2 à 4 semaines")))
C(Carte("v71-338-07", "338-11", "biologie", "Second tube", "unique", 6,
    "Pourquoi redoser la tryptase plus d’un jour après une anaphylaxie ?",
    ["Valeur de base"],
    ["Comparer au premier tube", "Mastocytose"],
    "But",
    "Un pic égal à 1,2 fois cette valeur plus 2 µg/L prouve l’activation mastocytaire.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Valeur de base", "Pic maximal", "Gravité du choc", "Dose d’adrénaline")))
C(Carte("v71-338-08", "338-11", "maladies", "Tryptase haute au repos", "unique", 7,
    "Quelle maladie garde la tryptase élevée hors de toute réaction ?",
    ["Mastocytose"],
    ["Plus de 20 µg/L", "Piqûres d’hyménoptères"],
    "Maladie",
    "On cherche des taches brunes qui gonflent au frottement et la mutation KIT D816V.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Mastocytose", "Leucémie lymphoïde chronique", "Lupus", "Hémochromatose")))
C(Carte("v71-338-09", "338-11", "mecanismes", "Cellule de l’allergie", "unique", 3,
    "De quelle cellule vient la tryptase sanguine ?",
    ["Mastocyte"],
    ["Histamine aussi", "Récepteur des IgE"],
    "Cellule",
    "Le basophile en contient très peu.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Mastocyte", "Plaquette", "Neutrophile", "Lymphocyte B")))
C(Carte("v71-338-10", "338-11", "medicaments", "Ordre des gestes", "unique", 3,
    "Choc allergique : quel médicament passe avant toute prise de sang ?",
    ["Adrénaline"],
    ["0,5 mg dans la cuisse", "Diagnostic clinique"],
    "Médicament",
    "La tryptase se prélève ensuite et ne change rien au traitement initial.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Adrénaline", "Corticoïde", "Antihistaminique", "Calcium")))
C(Carte("v71-338-11", "338-08", "prises-en-charge", "Rester aux urgences", "unique", 4,
    "Combien d’heures surveille-t-on une anaphylaxie bien guérie ?",
    ["6 heures"],
    ["Rechute biphasique", "Plus longtemps si choc"],
    "Durée",
    "Il repart avec deux stylos et une consultation d’allergologie.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+6 heures", "30 minutes", "48 heures", "5 jours")))
C(Carte("v71-338-12", "338-08", "medicaments", "Bronches serrées", "unique", 3,
    "Quel aérosol ajoute-t-on si l’anaphylaxie siffle encore ?",
    ["Salbutamol"],
    ["Après l’adrénaline IM", "Bronchospasme"],
    "Aérosol",
    "Il ne remplace en rien l’adrénaline.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Salbutamol", "Budésonide", "Sérum salé", "Acétylcystéine")))
C(Carte("v71-338-13", "338-08", "medicaments", "Voix qui siffle", "unique", 6,
    "Quel produit nébulise-t-on contre un œdème du larynx allergique ?",
    ["Adrénaline"],
    ["Stridor", "En plus de l’IM"],
    "Produit",
    "Prévoir très vite une intubation difficile.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Adrénaline", "Salbutamol", "Ipratropium", "Morphine")))
C(Carte("v71-338-14", "338-08", "medicaments", "Corticoïde secondaire", "unique", 5,
    "Que valent les corticoïdes pour prévenir une rechute d’anaphylaxie ?",
    ["Adjuvants d’intérêt incertain"],
    ["Action en plusieurs heures", "Après l’adrénaline"],
    "Place",
    "Ne pas retarder l’adrénaline pour en préparer.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Adjuvants d’intérêt incertain", "Traitement de première ligne", "Substituts de l’adrénaline", "Contre-indiqués")))
C(Carte("v71-338-15", "338-05", "medicaments", "Bêtabloquant en surdose", "unique", 6,
    "Quel antidote contourne le blocage bêta et stimule le cœur ?",
    ["Glucagon IV"],
    ["Augmente l’AMPc", "Vomissements fréquents"],
    "Antidote",
    "On l’emploie aussi dans l’anaphylaxie sous bêtabloquant.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Glucagon IV", "Flumazénil", "Naloxone", "Vitamine K")))
C(Carte("v71-338-16", "338-05", "medicaments", "Paralysés pour l’intubation", "unique", 4,
    "Quels produits d’anesthésie paralysent les muscles ?",
    ["Curares"],
    ["Suxaméthonium, rocuronium", "Première cause d’allergie au bloc"],
    "Produits",
    "Une sensibilisation croisée avec des cosmétiques est possible.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Curares", "Hypnotiques", "Morphiniques", "Halogénés")))
C(Carte("v71-338-17", "338-05", "medicaments", "DPP-4", "unique", 5,
    "Quelle famille d’antidiabétiques inhibe la DPP-4 ?",
    ["Gliptine"],
    ["Prolonge les incrétines", "Neutre sur le poids"],
    "Famille",
    "Avec un IEC, l’angiœdème bradykinique devient plus fréquent.",
    ("SFMU-SRLF 2016 · Prise en charge de l’anaphylaxie en médecine d’urgence", "https://www.sfmu.org/upload/consensus/RFE_anaphylaxie_2016.pdf"), saisie=unique("+Gliptine", "Gliflozine", "Glinide", "Sulfamide")))
