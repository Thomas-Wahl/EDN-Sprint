"""Item 153 · Surveillance des porteurs de prothèses valvulaires."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNEC = ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 153 Prothèses valvulaires", "https://www.sfcardio.fr")
ESC = ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395")
ESC_EI = ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193")

LOT = Lot(items=[153], theme={153: "cardio"}, icone={153: "heart"}, etiquette={153: "Prothèses valvulaires"})
C = LOT.cartes.append

C(Carte("prov-types", "153-01", "prises-en-charge", "Types de prothèses valvulaires", "sort", 1,
    "Classez chaque caractéristique : prothèse mécanique ou bioprothèse ?",
    ["Anticoagulation à vie → mécanique"],
    ["Durabilité", "Dégénérescence"],
    "Types de prothèses",
    "Prothèses mécaniques (à double ailette le plus souvent, autrefois à bille) : durabilité quasi illimitée mais anticoagulation par AVK à vie, bruit de clic audible ; préférées chez le sujet jeune (< 60-65 ans) sans contre-indication aux AVK. Bioprothèses (hétérogreffes porcines ou en péricarde bovin, homogreffes) : pas d’anticoagulation au long cours (seulement les premiers mois), mais dégénérescence structurelle après 10 à 15 ans (plus rapide chez le jeune) ; préférées après 65-70 ans, chez la femme désirant une grossesse ou en cas de contre-indication aux AVK. Les TAVI sont des bioprothèses implantées par voie percutanée.",
    ESC, saisie=tri("Prothèse mécanique", "Bioprothèse",
        a=["Anticoagulation par AVK à vie", "Durabilité quasi illimitée", "Clic audible à l’auscultation"],
        b=["Dégénérescence après 10 à 15 ans", "Préférée après 65-70 ans", "Implantation percutanée possible (TAVI)"])))
C(Carte("prov-complications", "153-02", "complications", "Complications des prothèses valvulaires", "multi", 1,
    "Quelles sont les principales complications des prothèses valvulaires ?",
    ["Thrombose, embolie, endocardite, hémorragie, désinsertion"],
    ["Anticoagulation", "Dégénérescence"],
    "Complications",
    "Complications : thrombose de prothèse (surtout mécanique avec anticoagulation insuffisante : dyspnée, disparition des clics, embolie ; urgence), accidents emboliques (AVC), hémorragies sous AVK (première complication en fréquence), endocardite infectieuse sur prothèse (gravissime), désinsertion avec fuite paraprothétique et hémolyse, dégénérescence de bioprothèse (fuite ou sténose), mismatch patient-prothèse, troubles conductifs (TAVI).",
    CNEC, saisie=multiple("+Thrombose de prothèse", "+Endocardite infectieuse", "+Hémorragie sous AVK", "+Désinsertion avec hémolyse", "Calcification coronaire", "Hypertension artérielle pulmonaire primitive")))
C(Carte("prov-surveillance", "153-03", "prises-en-charge", "Surveillance d’un porteur de prothèse", "truefalse", 2,
    "Surveillance d’un porteur de prothèse valvulaire : vrai ou faux ?",
    ["ETT de référence post-opératoire, puis régulière"],
    ["Échographie de référence", "Carte"],
    "Modalités de surveillance",
    "Surveillance : échocardiographie transthoracique de référence 6 à 12 semaines après l’intervention (gradients, surface, fuites), puis clinique au moins annuelle (cardiologue), avec ETT annuelle pour les bioprothèses après 5 ans (ou si symptôme, nouveau souffle, modification des bruits). Surveillance de l’INR (autosurveillance possible), éducation (carte de porteur de prothèse, signes d’alerte, interactions, hygiène bucco-dentaire, consultation dentaire semestrielle ou annuelle), prise en charge des facteurs de risque. Les AOD sont contre-indiqués avec une valve mécanique.",
    ESC, saisie=vrai_faux("V Une ETT de référence est réalisée après l’intervention | Une ETT n’est pas réalisée après l’intervention", "V Les bioprothèses sont surveillées annuellement par ETT après 5 ans | Les bioprothèses ne sont plus surveillées après 5 ans", "V Le patient porte une carte de porteur de prothèse | Le patient ne reçoit pas de carte de porteur de prothèse", "F Un AOD peut remplacer l’AVK sur valve mécanique | Les AOD sont contre-indiqués sur valve mécanique", "F La surveillance s’arrête après un an sans complication | La surveillance se poursuit à vie")))
C(Carte("prov-ei-risque", "153-04", "prises-en-charge", "Prévention de l’endocardite sur prothèse", "multi", 1,
    "Quelles mesures préviennent l’endocardite chez un porteur de prothèse valvulaire ?",
    ["Hygiène bucco-dentaire, antibioprophylaxie dentaire, asepsie"],
    ["Haut risque", "Dentiste"],
    "Sujet à risque infectieux",
    "Tout porteur de prothèse valvulaire (ou de matériel de réparation, TAVI) est à haut risque d’endocardite infectieuse. Prévention : hygiène bucco-dentaire rigoureuse et suivi dentaire régulier (au moins une à deux fois par an), antibioprophylaxie avant les soins dentaires avec manipulation gingivale ou de la région périapicale ou effraction muqueuse (amoxicilline 2 g per os 30 à 60 minutes avant), asepsie stricte des gestes invasifs, éviter piercings et tatouages, traitement rapide des foyers infectieux cutanés, prudence avec les cathéters. Divergence : en cas d’allergie, la clindamycine (référentiels français) n’est plus recommandée par l’ESC 2023 (céphalexine ou azithromycine).",
    ESC_EI, saisie=multiple("+Hygiène bucco-dentaire rigoureuse", "+Suivi dentaire régulier", "+Amoxicilline avant un détartrage", "+Asepsie stricte des gestes invasifs", "Antibioprophylaxie avant une fibroscopie digestive simple", "Pénicilline orale au long cours")))
C(Carte("prov-ei-fievre", "153-04", "prises-en-charge", "Fièvre chez un porteur de prothèse", "single", 1,
    "Fièvre chez un porteur de valve mécanique : quel examen avant tout antibiotique ?",
    ["Hémocultures répétées"],
    ["Documentation microbiologique", "Endocardite"],
    "Sujet à risque infectieux",
    "Toute fièvre inexpliquée chez un porteur de prothèse valvulaire doit faire évoquer une endocardite : hémocultures répétées (au moins 3 séries) avant toute antibiothérapie, puis échocardiographie transthoracique et transœsophagienne (indispensable sur prothèse), voire TEP-TDM (critère majeur sur prothèse dans les critères ESC 2023). Une antibiothérapie « à l’aveugle » sans hémocultures décapite le diagnostic. Une prothèse est aussi exposée à la greffe bactérienne lors d’une bactériémie (cathéter, infection urinaire, cutanée).",
    ESC_EI, saisie=unique("+Hémocultures répétées", "Procalcitonine", "ECBU", "Radiographie")))
C(Carte("prov-inr", "153-05", "seuils", "INR cible des prothèses mécaniques", "match", 2,
    "Associez chaque situation à son INR cible (ESC 2021).",
    ["Mécanique aortique, faible thrombogénicité, sans facteur → 2,5"],
    ["Thrombogénicité", "Facteurs patient"],
    "Cibles d’INR",
    "L’INR cible dépend de la thrombogénicité de la prothèse (faible : double ailette type On-X, St Jude ; moyenne : autres double ailette ; élevée : prothèses anciennes à bille ou disque) et des facteurs de risque du patient (position mitrale ou tricuspide, antécédent thromboembolique, fibrillation atriale, rétrécissement mitral, FEVG < 35 %). Faible thrombogénicité : 2,5 sans facteur, 3,0 avec facteur ; moyenne : 3,0 et 3,5 ; élevée : 3,5 et 4,0. Bioprothèse : AVK (INR 2,5) ou aspirine pendant 3 mois selon la position, puis aspirine (ou anticoagulation au long cours si FA).",
    ESC, saisie=appariement(("Mécanique aortique à double ailette, sans facteur de risque", "INR 2,5"), ("Mécanique à double ailette en position mitrale", "INR 3,0"), ("Prothèse ancienne à bille avec fibrillation atriale", "INR 4,0"))))
C(Carte("prov-desinsertion", "153-06", "biologie", "Désinsertion de prothèse et hémolyse", "multi", 2,
    "Quels éléments évoquent une désinsertion de prothèse valvulaire ?",
    ["Nouveau souffle, hémolyse, insuffisance cardiaque"],
    ["Hémolyse mécanique", "Fuite paraprothétique"],
    "Désinsertion et hémolyse",
    "La désinsertion (souvent sur endocardite ou fragilité de l’anneau) crée une fuite paraprothétique : apparition d’un souffle de régurgitation, insuffisance cardiaque, et hémolyse mécanique intravasculaire (anémie régénérative, LDH élevées, haptoglobine effondrée, bilirubine libre augmentée, schizocytes au frottis, hémoglobinurie, test de Coombs négatif). Diagnostic par échocardiographie transthoracique puis transœsophagienne (indispensable pour localiser la fuite). Toujours rechercher une endocardite (hémocultures). Traitement : réintervention ou fermeture percutanée selon le retentissement.",
    CNEC, saisie=multiple("+Nouveau souffle de régurgitation", "+Haptoglobine effondrée", "+Schizocytes au frottis", "+LDH élevées", "Test de Coombs direct positif", "Haptoglobine élevée")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "prov-complications": "edn-153-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("prov-v-type", "153-01", "medicaments", "Types de prothèses valvulaires", "single", 5,
    "Valve aortique mécanique : anticoagulant oral à utiliser ?",
    ["Antivitamine K"],
    ["INR", "Mécanique", "Durée"],
    "AOD contre-indiqués",
    "Prothèse mécanique : durable mais thrombogène, anticoagulation par AVK à vie (INR cible selon la position et la prothèse) ; les AOD sont contre-indiqués. Bioprothèse : moins durable (dégénérescence), anticoagulation de quelques mois seulement, préférée chez le sujet âgé ou en cas de contre-indication aux AVK.",
    ESC, saisie=unique("+Antivitamine K", "Apixaban à dose pleine", "Rivaroxaban 20 mg", "Dabigatran 150 mg deux fois")))
C(Carte("prov-v-compl", "153-02", "complications", "Complications des prothèses valvulaires", "single", 6,
    "Porteur de prothèse mécanique, fièvre depuis 10 jours : diagnostic à éliminer ?",
    ["Endocardite infectieuse"],
    ["Hémocultures", "Échographie", "Fièvre"],
    "Urgence diagnostique",
    "Toute fièvre chez un porteur de prothèse valvulaire est une endocardite jusqu’à preuve du contraire : hémocultures répétées avant antibiotique, ETT et ETO. Autres complications : thrombose de prothèse (abolition des clics), embolies, hémorragies sous AVK, désinsertion (fuite paraprothétique), hémolyse, dégénérescence des bioprothèses.",
    ESC_EI, saisie=unique("+Endocardite infectieuse", "Thrombose de prothèse", "Hémolyse mécanique", "Désinsertion")))
C(Carte("prov-w-types", "153-01", "medicaments", "Types de prothèses", "single", 6,
    "Bioprothèse valvulaire : inconvénient principal ?",
    ["Dégénérescence avec le temps"],
    ["Durabilité", "Réintervention", "Tissu animal"],
    "Limite",
    "Prothèses mécaniques : durables, mais anticoagulation à vie par AVK (AOD contre-indiqués). Bioprothèses (tissu porcin ou bovin) : pas d’anticoagulation au long cours, mais dégénérescence (10-15 ans), surtout chez le sujet jeune ; préférées après 65 ans (aortique).",
    ESC, saisie=unique("+Dégénérescence avec le temps", "Anticoagulation à vie", "Bruit de clic", "Thrombogénicité élevée")))
C(Carte("prov-w-comp", "153-02", "complications", "Complications", "single", 6,
    "Prothèse mécanique, INR bas, dyspnée et disparition du clic : complication ?",
    ["Thrombose de prothèse"],
    ["Blocage", "Échocardiographie", "Urgence"],
    "Complication thrombotique",
    "Complications des prothèses : thrombose (disparition des bruits de clic, dyspnée, choc), embolies, hémorragies sous AVK, endocardite, désinsertion (fuite paraprothétique, hémolyse), dégénérescence des bioprothèses.",
    ESC, saisie=unique("+Thrombose de prothèse", "Péricardite", "Endocardite", "Désinsertion de prothèse")))
C(Carte("prov-w-ei1", "153-04", "prises-en-charge", "Risque infectieux", "single", 6,
    "Porteur de prothèse valvulaire : soin dentaire nécessitant une antibioprophylaxie ?",
    ["Geste gingival ou périapical"],
    ["Amoxicilline", "Une heure avant", "Saignement"],
    "Prophylaxie",
    "Porteur de prothèse valvulaire (haut risque d’endocardite) : antibioprophylaxie (amoxicilline 2 g, 30-60 min avant) pour les gestes dentaires touchant la gencive ou la région périapicale ; hygiène buccodentaire, suivi dentaire semestriel, éviter piercings et tatouages.",
    ESC_EI, saisie=unique("+Geste gingival ou périapical", "Anesthésie locale non intraligamentaire", "Radiographie dentaire", "Brossage des dents quotidien")))
C(Carte("prov-w-ei2", "153-04", "prises-en-charge", "Risque infectieux", "single", 6,
    "Prothèse valvulaire et fièvre inexpliquée : examen avant tout antibiotique ?",
    ["Hémocultures"],
    ["Endocardite", "Trois paires", "Germe"],
    "Règle d’or",
    "Toute fièvre chez un porteur de prothèse valvulaire est une endocardite jusqu’à preuve du contraire : hémocultures répétées avant tout antibiotique, échocardiographie transthoracique puis transœsophagienne, ± TEP-scanner.",
    ESC_EI, saisie=unique("+Hémocultures", "ECBU", "Radiographie thoracique", "Échographie abdominale")))
C(Carte("prov-w-surv", "153-03", "methodologie", "Surveillance", "single", 6,
    "Porteur de prothèse valvulaire : échocardiographie de référence ?",
    ["2 à 3 mois après la chirurgie"],
    ["Gradients", "Référence", "Comparaison"],
    "Examen de base",
    "Surveillance : consultation cardiologique annuelle, échocardiographie de référence 6 semaines à 3 mois après la chirurgie (gradients de base), puis en cas de symptômes ou annuellement pour les bioprothèses après 5 ans ; suivi de l’INR ; hygiène dentaire.",
    ESC, saisie=unique("+2 à 3 mois après la chirurgie", "Une fois par mois", "Une fois par décennie", "Avant la sortie")))
C(Carte("prov-w-inr", "153-05", "seuils", "INR cible", "single", 6,
    "Prothèse mécanique mitrale : INR cible habituel ?",
    ["3"],
    ["Position mitrale", "AVK", "Thrombogénicité"],
    "Cible",
    "INR cibles (ESC 2021) selon la thrombogénicité de la prothèse et les facteurs de risque du patient : prothèse aortique peu thrombogène sans facteur de risque : 2,5 ; position mitrale ou facteurs de risque (FA, antécédent embolique, FEVG basse) : 3 à 3,5.",
    ESC, saisie=unique("+3", "1,5", "2", "5")))
C(Carte("prov-w-desins", "153-06", "biologie", "Désinsertion de prothèse", "single", 6,
    "Désinsertion de prothèse : signe biologique d’hémolyse ?",
    ["Haptoglobine effondrée"],
    ["Schizocytes", "LDH", "Fuite paraprothétique"],
    "Hémolyse mécanique",
    "Désinsertion de prothèse : souffle nouveau, insuffisance cardiaque, hémolyse mécanique (anémie, schizocytes, LDH élevées, haptoglobine effondrée, bilirubine libre élevée) ; diagnostic par échocardiographie transœsophagienne (fuite paraprothétique) ; rechercher une endocardite.",
    CNEC, saisie=unique("+Haptoglobine effondrée", "Ferritine basse", "Réticulocytes bas", "Thrombocytose")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("prov-x-ei1", "153-04", "medicaments", "Antibioprophylaxie de l’endocardite", "single", 5,
    "Porteur de prothèse valvulaire, détartrage : antibioprophylaxie ?",
    ["Amoxicilline 2 g per os"],
    ["Dentaire", "Avant le geste", "Dose unique"],
    "Prophylaxie",
    "Antibioprophylaxie chez un porteur de prothèse valvulaire avant un geste dentaire avec manipulation gingivale, périapicale ou effraction muqueuse : amoxicilline 2 g per os 30 à 60 minutes avant (clindamycine n’est plus recommandée en cas d’allergie).",
    ESC_EI, saisie=unique("+Amoxicilline 2 g per os", "Abstention de prophylaxie", "Vancomycine IV 7 jours", "Amoxicilline 1 g pendant 6 jours après")))
C(Carte("prov-x-ei2", "153-04", "prises-en-charge", "Prothèse valvulaire et fièvre", "order", 5,
    "Porteur de prothèse valvulaire fébrile : ordonne la démarche.",
    ["Hémocultures répétées"],
    ["Avant antibiotiques", "Écho", "Endocardite"],
    "Séquence",
    "Toute fièvre inexpliquée chez un porteur de prothèse valvulaire doit faire évoquer une endocardite : hémocultures répétées avant tout antibiotique, puis échocardiographie transthoracique et transœsophagienne, TEP-TDM si doute (critère majeur sur prothèse dans les critères ESC 2023).",
    ESC_EI, saisie=ordre("Hémocultures répétées", "Échocardiographie transthoracique", "Échocardiographie transœsophagienne", "TEP-TDM si doute")))
C(Carte("prov-x-ei3", "153-04", "prises-en-charge", "Prothèse valvulaire et fièvre", "truefalse", 5,
    "Fièvre chez un porteur de prothèse valvulaire : vrai ou faux ?",
    ["Faux"],
    ["Aveugle", "Diagnostic", "TEP"],
    "Pièges",
    "Une antibiothérapie « à l’aveugle » sans hémocultures décapite le diagnostic d’endocardite. La TEP-TDM est un critère majeur d’endocardite sur prothèse dans les critères ESC 2023.",
    ESC_EI, saisie=vrai_faux("F Une antibiothérapie d’épreuve précède les hémocultures | Les hémocultures précèdent toute antibiothérapie",
                         "V La TEP-TDM est un critère majeur sur prothèse | La TEP-TDM est sans intérêt sur prothèse",
                         "V Une fièvre inexpliquée fait évoquer une endocardite | Une fièvre inexpliquée fait évoquer une simple virose")))
C(Carte("prov-x-ei4", "153-04", "prises-en-charge", "Prévention de l’endocardite sur prothèse", "multi", 5,
    "Porteur de prothèse valvulaire : mesures de prévention infectieuse ?",
    ["Contrôle dentaire une à deux fois par an", "Traitement rapide des infections cutanées", "Asepsie des gestes invasifs", "Pas de piercing ni tatouage"],
    ["Bouche", "Peau", "Cathéters"],
    "Prévention",
    "Tout porteur de prothèse valvulaire ou de matériel de réparation est à haut risque d’endocardite : hygiène bucco-dentaire avec contrôle au moins une à deux fois par an, traitement rapide des foyers infectieux cutanés, asepsie des gestes invasifs, éviter piercings et tatouages ; une prothèse est aussi exposée à la greffe bactérienne lors d’une bactériémie (cathéter).",
    ESC_EI, saisie=multiple("+Contrôle dentaire une à deux fois par an", "+Traitement rapide des infections cutanées", "Gestes invasifs sans asepsie", "+Pas de piercing ni tatouage", "Antibiotique mensuel au long cours", "Arrêt de l’anticoagulant")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("prov-z-meca", "153-01", "medicaments", "Prothèse mécanique", "truefalse", 4,
    "Prothèse valvulaire mécanique : vrai ou faux ?",
    ["Durable, AVK à vie"],
    ["Ailettes", "Anticoagulation", "Longévité"],
    "Mécanique",
    "Les prothèses mécaniques (à double ailette le plus souvent) sont très durables mais imposent une anticoagulation par AVK à vie (AOD contre-indiqués) ; on les préfère chez le sujet jeune, sauf désir de grossesse.",
    ESC, saisie=vrai_faux("V Elle est préférée chez le sujet jeune | Elle est préférée chez le sujet très âgé",
                          "V Les anticoagulants oraux directs y sont contre-indiqués | Les anticoagulants oraux directs y sont recommandés",
                          "V Le modèle à double ailette est le plus répandu | Le modèle à double ailette a disparu de la pratique")))
C(Carte("prov-z-bio", "153-01", "medicaments", "Prothèse biologique", "single", 5,
    "Femme désirant une grossesse, valve aortique à remplacer : prothèse ?",
    ["Prothèse biologique"],
    ["Tératogénicité", "Grossesse", "Anticoagulation"],
    "Choix",
    "Les bioprothèses n’imposent qu’une anticoagulation de quelques mois ; on les choisit chez le sujet âgé ou la femme désirant une grossesse (AVK tératogènes), au prix d’une dégénérescence avec le temps.",
    ESC, saisie=unique("+Prothèse biologique", "Prothèse mécanique à double ailette", "Prothèse mécanique à bille", "Anneau tricuspide")))
C(Carte("prov-z-anticoag", "153-01", "medicaments", "Anticoagulation des bioprothèses", "single", 5,
    "Bioprothèse chirurgicale en rythme sinusal : durée de l’anticoagulation ?",
    ["Quelques mois"],
    ["Postopératoire", "Endothélialisation", "Rythme sinusal"],
    "Bioprothèse",
    "Après bioprothèse chirurgicale, une anticoagulation (ou un antiagrégant selon la position) est prescrite les premiers mois seulement ; pas d’anticoagulation au long cours en rythme sinusal sans autre indication.",
    ESC, saisie=unique("+Quelques mois", "À vie, par AVK", "Dix ans, par AOD", "Jusqu’à 75 ans, par héparine")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("prov-g-inr1", "153-05", "seuils", "INR : facteur de risque", "single", 6,
    "Prothèse mécanique aortique peu thrombogène, FA associée : INR cible ?",
    ["3"],
    ["Facteur", "Majoration"],
    "Cible",
    "INR cibles (ESC) : selon thrombogénicité de la prothèse et facteurs de risque (remplacement mitral ou tricuspide, antécédent thromboembolique, FA, sténose mitrale, FEVG < 35 %) ; aortique peu thrombogène sans facteur : 2,5, avec facteur : 3 ; mitrale : 3 à 3,5.",
    ESC, saisie=unique("+3", "2", "4", "2,5")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("prov-d-des1", "153-06", "biologie", "Hémolyse sur prothèse", "multi", 4,
    "Désinsertion de prothèse : signes biologiques d’hémolyse ?",
    ["LDH hautes, haptoglobine basse, schizocytes"],
    ["Mécanique", "Intravasculaire"],
    "Bilan",
    "Désinsertion de prothèse : crée une fuite paraprothétique et une hémolyse mécanique intravasculaire (LDH augmentées, haptoglobine effondrée, bilirubine libre augmentée, schizocytes, test de Coombs négatif). Souffle nouveau ; diagnostic par échocardiographie transthoracique puis transœsophagienne.",
    ESC, saisie=multiple("+LDH augmentées", "+Haptoglobine effondrée", "+Schizocytes", "Test de Coombs positif", "Réticulocytes effondrés")))
C(Carte("prov-d-des2", "153-06", "biologie", "Test de Coombs", "single", 5,
    "Hémolyse mécanique sur prothèse : test de Coombs ?",
    ["Négatif"],
    ["Immunologique", "Antiglobuline"],
    "Mécanisme",
    "L’hémolyse est mécanique, non immune : test de Coombs négatif.",
    ESC, saisie=unique("+Négatif", "Positif IgG", "Positif complément", "Positif IgM froid")))
C(Carte("prov-d-des3", "153-06", "imagerie", "Fuite paraprothétique", "single", 5,
    "Fuite paraprothétique mitrale : examen qui la précise ?",
    ["ETO"],
    ["Transœsophagien", "Postérieur"],
    "Fenêtre",
    "L’échocardiographie transthoracique dépiste ; l’ETO localise la fuite paraprothétique, surtout mitrale, masquée par les artefacts.",
    ESC, saisie=unique("+ETO", "Radiographie thoracique", "Holter ECG", "Épreuve d’effort")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("prov-n-sur1", "153-03", "prises-en-charge", "Suivi d’une prothèse valvulaire", "single", 5,
    "Prothèse valvulaire : ETT de référence quand ?",
    ["6 à 12 semaines après"],
    ["Postopératoire", "Gradient"],
    "Délai",
    "Après remplacement valvulaire : ETT de référence 6 à 12 semaines après l’intervention, consultation cardiologique annuelle, consultation dentaire semestrielle, hygiène bucco-dentaire, facteurs de risque ; consulter si nouveau souffle, fièvre, dyspnée.",
    ESC, saisie=unique("+6 à 12 semaines après", "Avant la sortie", "Au bout de 2 ans", "Seulement si symptômes")))
C(Carte("prov-n-sur2", "153-03", "prises-en-charge", "Prothèse et dentiste", "single", 4,
    "Porteur de prothèse valvulaire : consultation dentaire ?",
    ["Semestrielle"],
    ["Endocardite", "Bucco-dentaire"],
    "Rythme",
    "Prévention de l’endocardite : hygiène bucco-dentaire, consultation dentaire deux fois par an, antibioprophylaxie lors des gestes dentaires à risque.",
    ESC, saisie=unique("+Semestrielle", "Biennale", "Annuelle seulement si douleur", "Quinquennale")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("prov-m-cpl1", "153-02", "complications", "Complications des prothèses valvulaires", "multiple", 5,
    "Prothèses valvulaires : complications ?",
    ["Thrombose de valve", "Endocardite", "Fuite paraprothétique", "Hémorragie sous AVK"],
    ["Clic", "Anticoagulation"],
    "Complications",
    "Complications : accidents hémorragiques sous anticoagulant (première complication en fréquence), thrombose de valve (surtout mécanique avec anticoagulation insuffisante : disparition des bruits de clic), embolies, endocardite (hémocultures répétées avant antibiotique), désinsertion avec fuite paraprothétique, dégénérescence des bioprothèses, hémolyse.",
    ESC, saisie=multiple("+Thrombose de valve", "+Endocardite", "+Fuite paraprothétique", "+Hémorragie sous AVK", "Rétrécissement mitral rhumatismal", "Péricardite constrictive")))
C(Carte("prov-m-cpl2", "153-02", "signes", "Thrombose de prothèse", "single", 5,
    "Valve mécanique, dyspnée, clic disparu : diagnostic ?",
    ["Thrombose de valve"],
    ["Anticoagulation", "INR"],
    "Diagnostic",
    "La disparition des clics d’une valve mécanique avec dyspnée évoque une thrombose de valve, souvent sur anticoagulation insuffisante : échographie, scopie.",
    ESC_EI, saisie=unique("+Thrombose de valve", "Désinsertion de valve", "Péricardite aiguë", "Pneumopathie")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("prov-s2-inr1", "153-05", "seuils", "INR cible des prothèses mécaniques", "match", 4,
    "Associer chaque situation à l’INR cible d’une prothèse mécanique.",
    ["Appariement"],
    ["Valve", "AVK"],
    "INR",
    "Prothèse mécanique (ESC) : INR cible selon la thrombogénicité de la prothèse et les facteurs de risque du patient (remplacement mitral ou tricuspide, antécédent embolique, FA, sténose mitrale, FEVG < 35 %). Prothèse aortique peu thrombogène sans facteur de risque : 2,5 ; avec facteur de risque : 3 ; prothèse mitrale : 3 à 3,5. Bioprothèse : AVK ou aspirine pendant 3 mois selon la position, ou anticoagulation au long cours si FA.",
    ESC, saisie=appariement(("Aortique sans facteur de risque", "2,5"), ("Aortique avec FA", "3"), ("Mitrale avec antécédent embolique", "3,5"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("prov-w2-des1", "153-06", "biologie", "Désinsertion de prothèse valvulaire", "multiple", 3,
    "Désinsertion de prothèse valvulaire : arguments diagnostiques ?",
    ["Fuite paraprothétique à l’échographie", "LDH élevées et haptoglobine effondrée", "Schizocytes", "Bilirubine libre augmentée"],
    ["Valve", "Prothèse"],
    "Hémolyse mécanique",
    "Désinsertion de prothèse : crée une fuite paraprothétique et hémolyse mécanique intravasculaire (LDH élevées, haptoglobine effondrée, bilirubine libre augmentée, schizocytes, Coombs négatif). Diagnostic par échocardiographie transthoracique puis transœsophagienne, indispensable pour localiser la fuite. Rechercher une endocardite.",
    CNEC, saisie=multiple("+Fuite paraprothétique à l’échographie", "+LDH élevées et haptoglobine effondrée", "+Schizocytes", "+Bilirubine libre augmentée", "Test de Coombs positif", "Ferritine basse isolée")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("prov-c3-surv1", "153-03", "prises-en-charge", "Prothèse valvulaire : conseils", "multiple", 2,
    "Porteur de prothèse valvulaire : conseils de suivi ?",
    ["Consultation dentaire semestrielle", "Consultation cardiologique annuelle", "Consulter si fièvre"],
    ["Prothèse", "Suivi"],
    "Suivi",
    "Surveillance d’une prothèse valvulaire : ETT de référence 6 à 12 semaines après la chirurgie, consultation cardiologique annuelle, consultation dentaire deux fois par an, hygiène bucco-dentaire, antibioprophylaxie lors des gestes dentaires à risque, prise en charge des facteurs de risque, surveillance de l’INR si mécanique, consulter si nouveau souffle, fièvre ou dyspnée.",
    ESC, saisie=multiple("+Consultation dentaire semestrielle", "+Consultation cardiologique annuelle", "+Consulter si fièvre", "Piercing sans précaution", "Arrêt de l’anticoagulation lors des soins dentaires")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("prov-d3-hem1", "153-06", "biologie", "Hémolyse mécanique", "multiple", 2,
    "Désinsertion de prothèse : signes d’hémolyse ?",
    ["Schizocytes", "Haptoglobine effondrée", "LDH élevées"],
    ["Prothèse", "Sang"],
    "Hémolyse",
    "Désinsertion de prothèse valvulaire (fragilité de l’anneau, endocardite) : nouveau souffle de régurgitation, insuffisance cardiaque, hémolyse mécanique intravasculaire (LDH élevées, haptoglobine effondrée, bilirubine libre, schizocytes, test de Coombs négatif) ; diagnostic par échocardiographie transthoracique puis transœsophagienne, indispensable pour localiser la fuite ; réintervention ou fermeture percutanée selon le retentissement.",
    CNEC, saisie=multiple("+Schizocytes", "+Haptoglobine effondrée", "+LDH élevées", "Coombs direct positif", "Ferritine basse")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("prov-h3-des1", "153-06", "imagerie", "Désinsertion de prothèse : diagnostic", "multiple", 3,
    "Désinsertion de prothèse valvulaire : éléments du diagnostic ?",
    ["Souffle de régurgitation nouveau", "Hémolyse mécanique intravasculaire", "ETO pour localiser la fuite"],
    ["Valve", "Prothèse"],
    "Désinsertion",
    "Désinsertion de prothèse valvulaire : crée une fuite paraprothétique (apparition d’un souffle de régurgitation) et une hémolyse mécanique intravasculaire (LDH élevées, haptoglobine effondrée, schizocytes) ; diagnostic par ETT puis ETO, indispensable pour localiser la fuite ; réintervention ou fermeture percutanée selon le retentissement.",
    ESC, saisie=multiple("+Souffle de régurgitation nouveau", "+Hémolyse mécanique intravasculaire", "+ETO pour localiser la fuite", "Haptoglobine augmentée", "Coombs positif")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("prov-n3-des1", "153-06", "complications", "Désinsertion de prothèse valvulaire", "truefalse", 2,
    "Désinsertion de prothèse valvulaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Valve", "Hémolyse"],
    "Désinsertion",
    "La désinsertion de prothèse (fragilité de l’anneau, endocardite) crée une fuite paraprothétique et hémolyse mécanique intravasculaire : anémie régénérative, schizocytes, LDH élevées, haptoglobine effondrée ; nouveau souffle ; diagnostic par échocardiographie transthoracique puis transœsophagienne ; réintervention ou fermeture percutanée selon le retentissement.",
    ESC, saisie=vrai_faux("V Anémie régénérative | Anémie arégénérative", "V Haptoglobine effondrée | Haptoglobine augmentée", "F Fuite intraprothétique | Fuite paraprothétique")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-153-01", "153-02", "biologie", "Prothèses valvulaires", "unique", 5,
    "Prothèse valvulaire, anémie, LDH haute, haptoglobine effondrée : complication ?",
    ["Hémolyse mécanique"],
    ["Schizocytes", "Fuite paraprothétique"],
    "Biologie",
    "Une fuite paraprothétique fracture les hématies : schizocytes, LDH élevées.",
    ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193"), saisie=unique("+Hémolyse mécanique", "Thrombose", "Hémodilution mécanique", "Carence martiale")))
C(Carte("v70-153-02", "153-03", "prises-en-charge", "Prothèses valvulaires", "unique", 5,
    "Porteur de bioprothèse : durée de l’AVK après la chirurgie, sans FA ?",
    ["3 mois"],
    ["Temps d’endothélialisation", "Puis aspirine ou rien"],
    "Délai",
    "AVK 3 mois après bioprothèse (mitrale surtout), puis arrêt si pas d’autre indication.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+3 mois", "À vie", "10 jours", "5 ans")))
C(Carte("v70-153-03", "153-04", "etiologies", "Prothèses valvulaires", "unique", 5,
    "Valve mécanique : ordre de grandeur du risque annuel d’endocardite ?",
    ["Moins de 1 %"],
    ["Risque à vie", "Mécanique et biologique proches"],
    "Proportion",
    "Environ 0,3 à 1,2 % par patient et par an.",
    ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193"), saisie=unique("+Moins de 1 %", "10 %", "25 %", "50 %")))
C(Carte("v70-153-04", "153-05", "medicaments", "INR et prothèses", "unique", 5,
    "Valve mécanique : un AOD peut-il remplacer l’AVK ?",
    ["Non, contre-indiqué"],
    ["Thromboses avec dabigatran", "RE-ALIGN"],
    "Principe",
    "Les AOD exposent à des thromboses de prothèse mécanique : AVK obligatoire.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Non, contre-indiqué", "Non, sauf insuffisance rénale", "Oui, à demi-dose", "Oui, après 1 an")))
C(Carte("v70-153-05", "153-05", "medicaments", "INR et prothèses", "unique", 5,
    "Valve mécanique et projet de grossesse : quel est le problème de l’AVK ?",
    ["Embryopathie"],
    ["6 à 12 SA", "Relais par héparine"],
    "Traitement",
    "Tératogénicité entre 6 et 12 SA : relais discuté en centre spécialisé.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Embryopathie", "Stérilité", "Prématurité seule", "Gémellité")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-153-06", "153-01", "prises-en-charge", "TAVI", "unique", 5,
    "Valve aortique percutanée : quelle voie d’accès habituelle ?",
    ["Artère fémorale"],
    ["Sujet âgé", "Sans sternotomie"],
    "Prise en charge",
    "Autres accès possibles : carotide, sous-clavière, apex.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Artère fémorale", "Veine jugulaire", "Artère pulmonaire", "Veine cave")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-153-07", "153-02", "complications", "Prothèses valvulaires", "unique", 6,
    "Bioprothèse : quelle complication tardive la limite ?",
    ["Dégénérescence"],
    ["Calcification et sténose", "Dix à quinze ans"],
    "Repère",
    "Elle est plus rapide chez le sujet jeune.",
    ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193"), saisie=unique("+Dégénérescence", "Hémolyse majeure", "Thrombose massive", "Bruit gênant")))
C(Carte("v70-153-08", "153-04", "prises-en-charge", "Prothèses valvulaires", "unique", 6,
    "Porteur de valve, soin dentaire à risque : quand prendre l’amoxicilline ?",
    ["Dans l’heure avant"],
    ["Dose unique", "Deux grammes"],
    "Prise en charge",
    "Si oubli : possible jusqu’à 2 heures après le geste.",
    ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193"), saisie=unique("+Dans l’heure avant", "La veille", "Pendant huit jours", "Deux jours après")))
C(Carte("v70-153-09", "153-04", "sante-publique", "Prothèses valvulaires", "unique", 6,
    "Porteur de valve : quel document porter sur soi ?",
    ["Carte de prothèse"],
    ["Type et date de pose", "Prophylaxie rappelée"],
    "Santé publique",
    "Un carnet de suivi d’AVK s’y ajoute pour une valve mécanique.",
    ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193"), saisie=unique("+Carte de prothèse", "Livret de famille", "Carte de groupe", "Permis de conduire")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-153-10", "153-05", "seuils", "Prothèse valvulaire", "unique", 7,
    "INR cible 3 sur valve mécanique : quelle marge tolérer ?",
    ["± 0,5"],
    ["Entre 2,5 et 3,5", "Temps passé dans la zone"],
    "Seuil",
    "Vérifier tous les mois une fois stable.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+± 0,5", "± 0,1", "± 1,5", "± 2")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-153-11", "153-01", "signes", "Prothèse valvulaire", "unique", 6,
    "Valve mécanique aortique : que doit-on entendre à l’auscultation ?",
    ["Un clic de fermeture"],
    ["Bruit métallique", "Audible à distance"],
    "Sémiologie",
    "Son assourdissement fait craindre une thrombose.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Un clic de fermeture", "Un roulement diastolique", "Un frottement", "Un silence complet")))
C(Carte("v70-153-12", "153-02", "imagerie", "Prothèse valvulaire", "unique", 8,
    "Ailette bloquée suspectée, ETT douteuse : quel examen sans injection la montre ?",
    ["Radiocinéma de valve"],
    ["Amplificateur de brillance", "Angle d’ouverture"],
    "Exploration",
    "Le scanner cardiaque synchronisé est une alternative.",
    ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193"), saisie=unique("+Radiocinéma de valve", "IRM de stress", "Coronarographie", "Échographie pulmonaire")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-153-13", "153-03", "biologie", "Prothèses valvulaires", "unique", 7,
    "Prothèse mécanique : quel bilan sanguin dépiste une désinsertion débutante ?",
    ["Bilan d’hémolyse"],
    ["Schizocytes", "Haptoglobine effondrée"],
    "Exploration",
    "Fuite paraprothétique.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Bilan d’hémolyse", "Bilan phosphocalcique", "Bilan martial seul", "Bilan thyroïdien")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-153-14", "153-04", "signes", "Prothèse valvulaire", "unique", 7,
    "Porteur de valve : quand prendre sa température ?",
    ["Au moindre frisson"],
    ["Avant tout antibiotique", "Hémocultures"],
    "Sémiologie",
    "Pas d’antibiotique à l’aveugle.",
    ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193"), saisie=unique("+Au moindre frisson", "Une fois par mois", "Le soir seulement", "Chaque matin à jeun")))
C(Carte("v71-153-01", "153-05", "complications", "Warfarine en début de grossesse", "unique", 7,
    "Warfarine entre 6 et 12 SA : quel risque pour l’enfant ?",
    ["Embryopathie"],
    ["Nez hypoplasique", "Épiphyses ponctuées"],
    "Risque",
    "Un relais par héparine se discute avant la sixième semaine.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Embryopathie", "Macrosomie", "Trisomie", "Prématurité")))
C(Carte("v71-153-02", "153-01", "medicaments", "Ni l’un ni l’autre des récents", "unique", 1,
    "Prothèse à disques sur la valve aortique : quelle classe prescrire à vie ?",
    ["Antivitamine K"],
    ["INR cible 2,5 à 3", "Apixaban contre-indiqué"],
    "Classe",
    "L’INR cible dépend de la prothèse et du terrain.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Antivitamine K", "Anticoagulants directs", "Antiagrégant seul", "Héparine non fractionnée")))
C(Carte("v71-153-03", "153-01", "complications", "Quinze ans plus tard", "unique", 1,
    "Prothèse en tissu animal : quelle limite explique une réintervention ?",
    ["Dégénérescence avec le temps"],
    ["Calcification des feuillets", "Plus rapide chez le jeune"],
    "Limite",
    "Elle est plus rapide chez le sujet jeune.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Dégénérescence avec le temps", "Bruit métallique gênant", "Anticoagulation à vie", "Rejet en quelques jours")))
C(Carte("v71-153-04", "153-01", "prises-en-charge", "Protéger l’embryon", "unique", 2,
    "Rétrécissement aortique serré à 28 ans, désir d’enfant : quel type de valve discuter ?",
    ["Bioprothèse"],
    ["Pas d’AVK au long cours", "Réopération acceptée"],
    "Type",
    "Elle évite l’AVK, tératogène au premier trimestre.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Bioprothèse", "Prothèse mécanique", "Anneau de plastie", "Assistance ventriculaire")))
C(Carte("v71-153-05", "153-01", "medicaments", "Le temps de l’endothélium", "unique", 3,
    "Valve biologique posée au bloc, pas de fibrillation : combien de temps anticoaguler ?",
    ["Quelques mois"],
    ["Trois mois en position mitrale", "Aspirine ensuite"],
    "Durée",
    "L’endothélium recouvre alors la collerette.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Quelques mois", "Quelques heures", "Au moins dix ans", "À vie")))
C(Carte("v71-153-06", "153-01", "prises-en-charge", "Du pli de l’aine au cœur", "unique", 1,
    "TAVI : par quel vaisseau introduit-on le plus souvent la prothèse ?",
    ["Artère fémorale"],
    ["Scanner préalable des axes", "Hématome au point de ponction"],
    "Vaisseau",
    "Son calibre se mesure au scanner avant le geste.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Artère fémorale", "Veine jugulaire", "Artère humérale", "Veine sous-clavière")))
C(Carte("v71-153-07", "153-01", "signes", "Un silence inquiétant", "unique", 2,
    "Porteur d’une valve à disques : quel bruit normal cherche le stéthoscope ?",
    ["Un clic de fermeture"],
    ["Thrombose si aboli", "Audible sans appareil"],
    "Bruit",
    "Sa disparition fait craindre une thrombose de la prothèse.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Un clic de fermeture", "Un galop présystolique", "Un frottement péricardique", "Un roulement diastolique")))
C(Carte("v71-153-08", "153-03", "seuils", "Une image de départ", "unique", 2,
    "Valve posée ce mois : quand programmer l’échographie qui servira de référence ?",
    ["6 à 12 semaines après"],
    ["Gradients de base", "Cicatrisation terminée"],
    "Moment",
    "Elle sert de point de comparaison pour toute la vie.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+6 à 12 semaines après", "2 à 3 jours après", "5 à 6 ans après", "3 à 4 ans après")))
C(Carte("v71-153-09", "153-03", "biologie", "Une fuite qui casse les globules", "unique", 2,
    "Fuite autour d’une valve mécanique : quel bilan sanguin est perturbé ?",
    ["Bilan d’hémolyse"],
    ["LDH et haptoglobine", "Schizocytes"],
    "Bilan",
    "Les globules rouges se brisent contre le bord de l’anneau.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Bilan d’hémolyse", "Bilan lipidique", "Bilan phosphocalcique", "Bilan hépatique")))
C(Carte("v71-153-10", "153-04", "prises-en-charge", "Avant que le dentiste ne touche la gencive", "unique", 2,
    "Prothèse aortique : pour quel type de soin de bouche donner une dose d’amoxicilline avant ?",
    ["Geste gingival ou périapical"],
    ["Détartrage, extraction", "Muqueuse perforée"],
    "Soin",
    "Le détartrage et l’extraction en font partie.",
    ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193"), saisie=unique("+Geste gingival ou périapical", "Anesthésie en gencive saine", "Radiographie", "Pose d’un appareil amovible")))
C(Carte("v71-153-11", "153-04", "sante-publique", "Un risque petit mais présent", "unique", 3,
    "Porteur de valve mécanique : quel risque d’infection de la prothèse chaque année ?",
    ["Moins de 1 %"],
    ["Maximal la première année", "Hygiène dentaire"],
    "Risque",
    "Il culmine la première année.",
    ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193"), saisie=unique("+Moins de 1 %", "Environ 5 %", "Environ 20 %", "Près de 50 %")))
C(Carte("v71-153-12", "153-04", "prises-en-charge", "Une heure pour protéger", "unique", 2,
    "Prothèse valvulaire, extraction dentaire cet après-midi : à quel moment avaler l’antibiotique ?",
    ["Dans l’heure avant"],
    ["Pic sanguin pendant le geste", "Dose unique"],
    "Moment",
    "Le pic sanguin doit coïncider avec le geste.",
    ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193"), saisie=unique("+Dans l’heure avant", "La veille au soir", "Trois jours avant", "Le lendemain")))
C(Carte("v71-153-13", "153-04", "prises-en-charge", "À montrer partout", "unique", 1,
    "Opéré d’une valve qui voyage ou va chez le dentiste : que garder dans le portefeuille ?",
    ["Carte de prothèse"],
    ["Type de valve, date, INR cible", "Prévenir l’endocardite"],
    "Document",
    "Elle porte le type de valve et l’INR cible.",
    ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193"), saisie=unique("+Carte de prothèse", "Carnet de vaccination", "Compte rendu d’IRM", "Certificat d’arrêt")))
C(Carte("v71-153-14", "153-04", "medicaments", "Deux grammes d’un coup", "unique", 1,
    "Valve biologique, détartrage prévu, aucune allergie : que prescrire en dose unique ?",
    ["Amoxicilline 2 g per os"],
    ["Une prise avant le geste", "Adulte non allergique"],
    "Prescription",
    "Une seule prise suffit avant le geste.",
    ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193"), saisie=unique("+Amoxicilline 2 g per os", "Ceftriaxone 1 g/j une semaine", "Clindamycine 600 mg/j", "Pénicilline V au long cours")))
C(Carte("v71-153-15", "153-04", "signes", "Un frisson n’est pas anodin", "unique", 1,
    "Valve mécanique posée l’an dernier : dans quelle circonstance sortir le thermomètre ?",
    ["Au moindre frisson"],
    ["Hémocultures avant antibiotique", "Endocardite à craindre"],
    "Circonstance",
    "Des hémocultures précèdent tout antibiotique.",
    ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193"), saisie=unique("+Au moindre frisson", "Chaque soir", "Avant chaque repas", "Une fois par mois")))
C(Carte("v71-153-16", "153-05", "seuils", "Un demi-point de part et d’autre", "unique", 7,
    "Prothèse mitrale mécanique : l’INR visé est 3, jusqu’où peut-il osciller ?",
    ["± 0,5"],
    ["Fourchette", "Autosurveillance"],
    "Marge",
    "On vise donc 2,5 à 3,5.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+± 0,5", "± 0,1", "± 1,5", "± 2,5")))
C(Carte("v71-153-17", "153-02", "imagerie", "Compter les battements d’ailettes", "unique", 7,
    "Prothèse mécanique thrombosée : quel examen rapide montre l’ouverture des ailettes ?",
    ["Le radiocinéma de valve"],
    ["Amplificateur de brillance", "Aucune injection"],
    "Examen",
    "L’ETO précise ensuite thrombus et pannus.",
    ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193"), saisie=unique("+Le radiocinéma de valve", "La scintigraphie osseuse", "L’IRM de stress", "Le doppler cervical")))
C(Carte("v71-153-18", "153-02", "mecanismes", "Pourquoi l’âge compte", "unique", 6,
    "Pourquoi éviter une valve biologique chez un sujet jeune ?",
    ["Dégénérescence"],
    ["Dix à quinze ans", "Réintervention"],
    "Raison",
    "Le tissu se calcifie plus vite avant 60 ans.",
    ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193"), saisie=unique("+Dégénérescence", "Hémolyse", "Thrombose massive", "Rejet immunitaire aigu")))
C(Carte("v71-153-19", "153-02", "complications", "Une valve qui broie", "unique", 5,
    "Fuite autour d’une prothèse valvulaire, anémie, schizocytes : quelle cause ?",
    ["Une hémolyse mécanique"],
    ["Haptoglobine effondrée", "LDH hautes"],
    "Cause",
    "Une désinsertion paravalvulaire en est souvent la cause.",
    ("ESC 2023 · Delgado V et al. Guidelines for the management of endocarditis. Eur Heart J 2023;44:3948-4042", "https://doi.org/10.1093/eurheartj/ehad193"), saisie=unique("+Une hémolyse mécanique", "Une aplasie médullaire", "Une carence en B12", "Une hémolyse auto-immune")))
C(Carte("v71-153-20", "153-05", "medicaments", "Un seul choix pour le métal", "unique", 5,
    "INR instable sur prothèse à ailettes : passer au dabigatran ?",
    ["Non, contre-indiqué"],
    ["AVK à vie", "Thrombose de prothèse"],
    "Réponse",
    "Une bioprothèse n’en demande que quelques mois.",
    ("ESC/EACTS 2021 · Vahanian A et al. Guidelines for the management of valvular heart disease. Eur Heart J 2022;43:561-632", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Non, contre-indiqué", "Oui, à demi-dose", "Oui, après trois mois", "Oui, avec aspirine")))
