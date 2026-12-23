"""Item 222 · Facteurs de risque cardiovasculaire et prévention."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

CNEC = ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr")
ESC = ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484")
HAS_LDL = ("HAS 2017 · Principales dyslipidémies : stratégies de prise en charge", "https://www.has-sante.fr")
SPF = ("Santé publique France · Repères alcool et activité physique", "https://www.santepubliquefrance.fr")
OMS_AP = ("OMS 2020 · Lignes directrices sur l’activité physique et la sédentarité", "https://www.who.int")
INTERHEART = ("Yusuf S et al. · INTERHEART (Lancet 2004)", "https://doi.org/10.1016/S0140-6736(04)17018-9")
NCEP = ("NCEP-ATP III · Définition du syndrome métabolique", "https://doi.org/10.1161/CIRCULATIONAHA.105.169404")

LOT = Lot(items=[222], theme={222: "cardio"}, icone={222: "heart"}, etiquette={222: "Risque cardiovasculaire"})
C = LOT.cartes.append

C(Carte("fdr-prev", "222-01", "sante-publique", "Prévention primaire, secondaire, primo-secondaire", "match", 1,
    "Associe chaque situation au type de prévention cardiovasculaire.",
    ["Primaire, primo-secondaire, secondaire"],
    ["Avant ou après l’événement", "Lésion infraclinique"],
    "Moment",
    "Prévention primaire : avant toute maladie cardiovasculaire, chez un sujet ayant des facteurs de risque. Primo-secondaire : lésions athéromateuses asymptomatiques (plaque carotidienne, IPS < 0,9, calcifications coronaires) chez un sujet sans événement clinique. Secondaire : après un événement (infarctus, AVC ischémique, AOMI symptomatique) pour prévenir la récidive.",
    CNEC, saisie=appariement(("Hypertendu sans maladie cardiovasculaire", "Primaire"), ("Plaque carotidienne asymptomatique", "Primo-secondaire"),
                             ("Après un infarctus", "Secondaire"))))
C(Carte("fdr-prev-def", "222-01", "sante-publique", "Prévention secondaire", "truefalse", 2,
    "Prévention cardiovasculaire secondaire : vrai ou faux ?",
    ["Après un événement, très haut risque, objectifs stricts"],
    ["Statine forte dose", "Statine et antiagrégant"],
    "Après un événement",
    "En prévention secondaire, le patient est d’emblée à très haut risque cardiovasculaire : contrôle strict de tous les facteurs de risque, statine à forte dose, antiagrégant plaquettaire, réadaptation cardiovasculaire, éducation thérapeutique. L’aspirine n’est pas indiquée en prévention primaire systématique.",
    ESC, saisie=vrai_faux("V Le patient est à très haut risque | Le patient est à faible risque", "V Un antiagrégant est indiqué | Un antiagrégant est contre-indiqué", "F L’aspirine est systématique en prévention primaire | L’aspirine n’est pas systématique en prévention primaire",
                          "V La réadaptation cardiovasculaire en fait partie | La réadaptation cardiovasculaire est inutile")))
C(Carte("fdr-majeurs", "222-02", "etiologies", "Facteurs de risque majeurs", "sort", 1,
    "Range chaque facteur de risque : modifiable ou non modifiable ?",
    ["Modifiables : tabac, HTA, diabète, dyslipidémie ; non : âge, sexe, hérédité"],
    ["Facteurs indépendants", "Prévention possible"],
    "Action possible",
    "Facteurs de risque majeurs et indépendants. Modifiables : tabagisme, HTA, diabète, dyslipidémie (LDL élevé, HDL bas). Non modifiables : âge (homme ≥ 50 ans, femme ≥ 60 ans), sexe masculin, antécédents familiaux d’accident cardiovasculaire précoce.",
    CNEC, saisie=tri("Modifiable", "Non modifiable", a=["Tabagisme", "HTA", "Diabète de type 2", "LDL élevé"], b=["Âge", "Sexe masculin", "Infarctus précoce du père"])))
C(Carte("fdr-heredite", "222-02", "seuils", "Antécédent familial précoce", "match", 2,
    "Associe chaque apparenté à l’âge limite d’un accident précoce.",
    ["Homme du 1er degré : 55 ans ; femme : 65 ans"],
    ["Infarctus ou mort subite", "Premier degré"],
    "Âge",
    "Antécédent familial d’accident cardiovasculaire précoce : infarctus ou mort subite avant 55 ans chez le père ou un frère, avant 65 ans chez la mère ou une sœur (parents du 1er degré).",
    CNEC, saisie=appariement(("Père ou frère", "Avant 55 ans"), ("Mère ou sœur", "Avant 65 ans"), ("Grand-père", "Ne compte pas")),
    precisions=[P("Limite d’âge d’un infarctus précoce chez la mère ?", ["65 ans", "65"])]))
C(Carte("fdr-age", "222-02", "seuils", "Âge comme facteur de risque", "single", 3,
    "Âge à partir duquel l’âge est un facteur de risque chez l’homme ?",
    ["50 ans"],
    ["Femme : 60 ans", "Non modifiable"],
    "Âge",
    "L’âge est un facteur de risque à partir de 50 ans chez l’homme et de 60 ans chez la femme (ou après la ménopause), selon les référentiels français.",
    CNEC, saisie=unique("+50 ans", "40 ans", "60 ans", "70 ans"),
    precisions=[P("Même seuil chez la femme ?", ["60 ans", "60"])]))
C(Carte("fdr-tabac", "222-02", "etiologies", "Tabac et risque cardiovasculaire", "truefalse", 1,
    "Tabac et risque cardiovasculaire : vrai ou faux ?",
    ["Pas de seuil sans risque, bénéfice rapide du sevrage"],
    ["Tabagisme passif", "Cigarette légère inutile"],
    "Sevrage",
    "Le tabac augmente le risque cardiovasculaire dès quelques cigarettes par jour, sans seuil sans risque, y compris le tabagisme passif. Le sevrage est l’intervention de prévention la plus efficace : le risque coronarien baisse nettement dès la 1re année. Réduire sa consommation ou fumer des cigarettes légères ne suffit pas.",
    ESC, saisie=vrai_faux("V Il n’existe pas de seuil sans risque | Moins de 5 cigarettes par jour sont sans risque", "V Le bénéfice du sevrage est rapide | Le bénéfice du sevrage n’apparaît qu’après 20 ans", "F Les cigarettes légères suppriment le risque | Les cigarettes légères ne suppriment pas le risque",
                          "V Le tabagisme passif augmente le risque | Le tabagisme passif est sans risque")))
C(Carte("fdr-score2", "222-04", "scores", "Estimer le risque", "match", 2,
    "Associe chaque situation à l’outil d’évaluation du risque.",
    ["SCORE2, SCORE2-OP, très haut risque d’emblée"],
    ["Prévention primaire", "France : pays à bas risque"],
    "Âge et contexte",
    "En prévention primaire, le risque à 10 ans d’événement cardiovasculaire se calcule par SCORE2 (40 à 69 ans) ou SCORE2-OP (70 ans et plus), selon l’âge, le sexe, le tabac, la PAS et le cholestérol non-HDL ; la France est une région à bas risque. Pas de calcul en prévention secondaire, diabète avec atteinte d’organe, insuffisance rénale chronique sévère ou hypercholestérolémie familiale : risque élevé ou très élevé d’emblée.",
    ESC, saisie=appariement(("Homme de 55 ans sans maladie cardiovasculaire", "SCORE2"), ("Femme de 75 ans sans maladie cardiovasculaire", "SCORE2-OP"),
                            ("Antécédent d’infarctus", "Très haut risque d’emblée"))))
C(Carte("fdr-agreg", "222-03", "etiologies", "Agrégation des facteurs", "truefalse", 2,
    "Agrégation des facteurs de risque : vrai ou faux ?",
    ["Effet multiplicatif, approche globale du risque"],
    ["Risque global", "Facteurs indirects"],
    "Multiplicatif",
    "Les facteurs de risque s’associent souvent chez un même patient et leurs effets se multiplient plus qu’ils ne s’additionnent : un patient avec plusieurs facteurs modérés peut avoir un risque plus élevé qu’un patient avec un seul facteur marqué. D’où l’évaluation du risque global plutôt que facteur par facteur.",
    CNEC, saisie=vrai_faux("V Leurs effets se multiplient | Leurs effets s’additionnent sans se renforcer", "V On évalue le risque global | On évalue chaque facteur séparément", "F Chaque facteur se traite isolément sans tenir compte des autres | Les facteurs se traitent en tenant compte du risque global",
                           "V Ils sont souvent associés chez un même patient | Ils sont rarement associés chez un même patient")))
C(Carte("fdr-indirects", "222-03", "etiologies", "Facteurs prédisposants", "multi", 2,
    "Facteurs de risque indirects ou prédisposants ?",
    ["Obésité abdominale, sédentarité, syndrome métabolique, facteurs psychosociaux"],
    ["Agissent via les facteurs majeurs", "Insulinorésistance"],
    "Tour de taille",
    "Facteurs indirects ou prédisposants : obésité, surtout abdominale, sédentarité, syndrome métabolique, facteurs psychosociaux, alcool en excès, précarité. Ils agissent en partie en favorisant les facteurs majeurs (HTA, diabète, dyslipidémie). L’insuffisance rénale chronique et les maladies inflammatoires chroniques augmentent aussi le risque.",
    CNEC, saisie=multiple("+Obésité abdominale", "+Sédentarité", "+Syndrome métabolique", "Vie de couple", "Hypothyroïdie traitée", "Asthme contrôlé")))
C(Carte("fdr-sdm", "222-03", "seuils", "Syndrome métabolique", "multi", 2,
    "Critères du syndrome métabolique (NCEP-ATP III) ?",
    ["Tour de taille, TG, HDL bas, PA, glycémie"],
    ["Au moins 3 sur 5", "Insulinorésistance"],
    "Obésité abdominale",
    "Syndrome métabolique : au moins 3 critères parmi : tour de taille > 102 cm chez l’homme ou > 88 cm chez la femme, triglycérides ≥ 1,5 g/L, HDL < 0,40 g/L chez l’homme ou < 0,50 g/L chez la femme, PA ≥ 130/85 mmHg, glycémie à jeun ≥ 1,10 g/L. Il traduit l’insulinorésistance et augmente le risque de diabète et d’événement cardiovasculaire.",
    NCEP, saisie=multiple("+Tour de taille élevé", "+Triglycérides ≥ 1,5 g/L", "HDL élevé", "+PA ≥ 130/85 mmHg", "LDL élevé", "Tabagisme"),
    precisions=[P("Nombre minimal de critères du syndrome métabolique ?", ["3", "trois"])]))

C(Carte("fdr-mhd", "222-04", "prises-en-charge", "Mesures hygiéno-diététiques", "multi", 1,
    "Mesures hygiéno-diététiques de prévention cardiovasculaire ?",
    ["Sevrage tabagique, activité physique, alimentation méditerranéenne, poids, alcool"],
    ["Pour tous", "Associées aux médicaments"],
    "Sevrage tabagique",
    "Pour tous les patients : arrêt du tabac, activité physique régulière et réduction de la sédentarité, alimentation de type méditerranéen (fruits, légumes, légumineuses, poisson, huile d’olive, moins de graisses saturées, de sel et de sucres ajoutés), contrôle du poids, réduction de l’alcool. Elles sont la base de la prévention et s’associent aux médicaments.",
    ESC, saisie=multiple("+Arrêt du tabac", "+Alimentation méditerranéenne", "+Activité physique régulière", "Hausse du sel", "Régime sans graisses strict", "Repos physique")))
C(Carte("fdr-medic", "222-04", "medicaments", "Traitements de prévention", "match", 2,
    "Associe chaque situation au traitement médicamenteux de prévention.",
    ["Statine, antihypertenseur, iSGLT2 ou aGLP1, antiagrégant"],
    ["Selon le niveau de risque", "Prévention secondaire"],
    "Indication",
    "Traitements selon le risque : statine (LDL au-dessus de la cible), antihypertenseurs (HTA), antidiabétiques à bénéfice cardiovasculaire (inhibiteurs de SGLT2, agonistes du GLP-1) chez le diabétique à haut risque, antiagrégant plaquettaire en prévention secondaire seulement, substituts nicotiniques pour le sevrage.",
    ESC, saisie=appariement(("LDL au-dessus de la cible", "Statine"), ("Diabète de type 2 avec maladie coronaire", "Inhibiteur de SGLT2 ou agoniste du GLP-1"),
                            ("Après un AVC ischémique", "Antiagrégant plaquettaire"), ("Fumeur motivé", "Substituts nicotiniques"))))
C(Carte("fdr-ldl-cible", "222-04", "seuils", "Cible de LDL au très haut risque", "sort", 3,
    "Range chaque cible de LDL au très haut risque selon sa source.",
    ["HAS 2017 : < 0,70 g/L ; ESC 2019 et 2023 : < 0,55 g/L"],
    ["Divergence entre sources", "Nommer la source"],
    "Source",
    "Au très haut risque cardiovasculaire, la HAS (2017) fixe une cible de LDL < 0,70 g/L (1,8 mmol/L) ; l’ESC (2019, reprise en 2023) fixe < 0,55 g/L (1,4 mmol/L) avec une baisse d’au moins 50 %. Les annales mélangent les deux : toujours vérifier la source citée.",
    HAS_LDL, saisie=tri("HAS 2017", "ESC 2019-2023", a=["LDL < 0,70 g/L", "LDL < 1,8 mmol/L"], b=["LDL < 0,55 g/L", "LDL < 1,4 mmol/L", "Baisse d’au moins 50 %"])))

C(Carte("fdr-epid", "222-05", "sante-publique", "Poids des facteurs de risque", "truefalse", 3,
    "Épidémiologie des facteurs de risque cardiovasculaire : vrai ou faux ?",
    ["Neuf facteurs modifiables expliquent 90 % des infarctus"],
    ["INTERHEART", "Deuxième cause de décès en France"],
    "Évitable",
    "Les maladies cardiovasculaires sont la 2e cause de décès en France (environ 140 000 par an), la 1re chez la femme. L’étude INTERHEART attribue environ 90 % du risque d’infarctus à 9 facteurs modifiables (tabac, dyslipidémie, HTA, diabète, obésité abdominale, facteurs psychosociaux, faible consommation de fruits et légumes, sédentarité, alcool). Une large part des événements est donc évitable.",
    INTERHEART, saisie=vrai_faux("V La majorité du risque d’infarctus est modifiable | La majorité du risque d’infarctus est non modifiable", "V Les maladies cardiovasculaires sont la 2e cause de décès en France | Les maladies cardiovasculaires sont une cause rare de décès en France", "F L’hérédité explique la majorité des infarctus | L’hérédité n’explique pas la majorité des infarctus",
                                 "V Les facteurs psychosociaux en font partie | Les facteurs psychosociaux n’en font pas partie")))
C(Carte("fdr-prevalence", "222-05", "seuils", "Prévalence de l’HTA", "range", 3,
    "Prévalence de l’HTA chez l’adulte en France ?",
    ["Environ 30 %"],
    ["Souvent méconnue", "Facteur le plus fréquent"],
    "Un adulte sur 3",
    "Environ 30 % des adultes en France sont hypertendus, dont près de la moitié l’ignorent. Environ un quart des adultes fument quotidiennement, et le diabète traité touche environ 5 à 6 % de la population.",
    SPF, saisie=curseur("Prévalence", 30, 5, 60, 5, "%")))

C(Carte("fdr-alcool", "222-06", "etiologies", "Alcool et risque cardiovasculaire", "multi", 2,
    "Effets cardiovasculaires d’une consommation excessive d’alcool ?",
    ["HTA, fibrillation atriale, cardiomyopathie dilatée, AVC hémorragique"],
    ["Pas de dose protectrice", "Hypertriglycéridémie"],
    "Effet dose-dépendant",
    "L’alcool en excès augmente la PA, favorise la fibrillation atriale (y compris après une alcoolisation aiguë), la cardiomyopathie dilatée, l’AVC hémorragique et l’hypertriglycéridémie. Repères actuels : au maximum 10 verres par semaine, pas plus de 2 par jour et pas tous les jours.",
    SPF, saisie=multiple("+HTA", "+Fibrillation atriale", "Cardiomyopathie hypertrophique", "+AVC hémorragique", "Hypotension chronique", "Baisse des triglycérides")))
C(Carte("fdr-alcool-ancien", "222-06", "etiologies", "Ancienne règle ou règle actuelle ?", "sort", 2,
    "Ancienne règle ou règle actuelle ? Range chaque énoncé sur l’alcool.",
    ["Ancien : courbe en J protectrice ; actuel : pas de dose bénéfique"],
    ["Biais des études observationnelles", "Repères de consommation"],
    "Date",
    "Anciennement, une consommation faible était considérée comme protectrice (courbe en J, « French paradox »). Aujourd’hui, cet effet est attribué à des biais (anciens buveurs malades classés abstinents) : il n’existe pas de dose bénéfique et on ne conseille jamais de boire pour protéger son cœur. Repères : au plus 10 verres par semaine, 2 par jour, avec des jours sans alcool.",
    SPF, saisie=tri("Ancienne règle", "Règle actuelle", a=["Un verre de vin par jour protège le cœur", "Courbe en J protectrice"],
                    b=["Aucune dose n’est bénéfique", "Au plus 10 verres par semaine"])))
C(Carte("fdr-psy", "222-07", "etiologies", "Facteurs psychosociaux", "multi", 2,
    "Facteurs psychosociaux associés au risque cardiovasculaire ?",
    ["Stress au travail, isolement, dépression, faible niveau socio-économique"],
    ["Modulateurs du risque", "Adhésion aux traitements"],
    "Facteurs psychosociaux",
    "Facteurs psychosociaux : stress professionnel (forte demande et faible latitude), isolement social, dépression, anxiété, hostilité, faible niveau socio-économique. Ils augmentent le risque cardiovasculaire (environ 1,5 à 2 fois), favorisent les comportements à risque et la mauvaise observance. Ils modulent l’estimation du risque et doivent être pris en charge.",
    ESC, saisie=multiple("+Stress professionnel", "+Isolement social", "+Dépression", "Niveau socio-économique élevé", "Groupe sanguin O", "Personnalité extravertie")))
C(Carte("fdr-tg", "222-08", "biologie", "Hypertriglycéridémie", "truefalse", 2,
    "Hypertriglycéridémie : vrai ou faux ?",
    ["Facteur de risque modeste, pancréatite si très élevée"],
    ["Syndrome métabolique", "LDL reste la cible"],
    "Pancréatite",
    "L’hypertriglycéridémie est un facteur de risque cardiovasculaire modeste (lipoprotéines riches en triglycérides, remnants), souvent marqueur du syndrome métabolique. Au-delà de 10 g/L, le risque principal est la pancréatite aiguë. Traitement : réduction de l’alcool, des sucres et du poids ; fibrate si très élevée. La cible thérapeutique principale reste le LDL.",
    CNEC, saisie=vrai_faux("V Elle expose à une pancréatite si très élevée | Elle n’expose pas à la pancréatite", "V L’alcool l’aggrave | L’alcool l’améliore", "F Elle est la cible lipidique principale | Le LDL-cholestérol est la cible lipidique principale",
                           "V Elle accompagne souvent le syndrome métabolique | Elle est rare dans le syndrome métabolique"),
    precisions=[P("Seuil de triglycérides exposant à la pancréatite ?", ["10 g/L", "10", "11 mmol/L"])]))
C(Carte("fdr-poids", "222-09", "mecanismes", "Excès de poids", "multi", 2,
    "Mécanismes reliant obésité et risque cardiovasculaire ?",
    ["Insulinorésistance, HTA, dyslipidémie, SAOS, inflammation"],
    ["Obésité abdominale", "Perte de 5 à 10 %"],
    "Graisse viscérale",
    "L’excès de poids, surtout abdominal (tour de taille), favorise l’insulinorésistance et le diabète, l’HTA, la dyslipidémie (TG élevés, HDL bas), une inflammation chronique, le SAOS, la fibrillation atriale et l’insuffisance cardiaque. Une perte de 5 à 10 % du poids améliore PA, glycémie et lipides.",
    CNEC, saisie=multiple("+Insulinorésistance", "+HTA", "HDL élevé", "+Syndrome d’apnées du sommeil", "Baisse de la PA", "LDL effondré")))
C(Carte("fdr-imc", "222-09", "seuils", "IMC et tour de taille", "match", 2,
    "Associe chaque seuil à sa signification.",
    ["IMC 25 : surpoids ; 30 : obésité ; tour de taille"],
    ["Obésité abdominale", "IMC = poids/taille²"],
    "Seuil",
    "IMC (poids/taille²) : surpoids de 25 à 29,9 kg/m², obésité à partir de 30 kg/m². Obésité abdominale : tour de taille > 94 cm chez l’homme et > 80 cm chez la femme (IDF), ou > 102 et > 88 cm (NCEP). Le tour de taille prédit mieux le risque cardiovasculaire que l’IMC.",
    CNEC, saisie=appariement(("IMC de 27 kg/m²", "Surpoids"), ("IMC de 32 kg/m²", "Obésité"), ("Tour de taille de 105 cm chez un homme", "Obésité abdominale"))))

C(Carte("fdr-ap-benef", "222-10", "prises-en-charge", "Bénéfices de l’activité physique", "multi", 1,
    "Bénéfices de l’activité physique régulière sur le risque cardiovasculaire ?",
    ["Baisse de PA, de TG, de poids, hausse du HDL, sensibilité à l’insuline"],
    ["Pronostic", "Réadaptation après infarctus"],
    "Bénéfice global démontré",
    "L’activité physique régulière diminue la mortalité cardiovasculaire et totale (de l’ordre de 20 à 35 %), baisse la PA (environ 5 mmHg), les triglycérides et le poids, augmente le HDL, améliore la sensibilité à l’insuline, la fonction endothéliale, le sommeil et le stress. En prévention secondaire, la réadaptation cardiovasculaire réduit la mortalité. La sédentarité est un facteur de risque indépendant.",
    ESC, saisie=multiple("+Baisse de la PA", "Baisse du HDL", "+Baisse de la mortalité", "+Meilleure sensibilité à l’insuline", "Hausse du LDL", "Hausse des triglycérides")))
C(Carte("fdr-ap-sed", "222-10", "etiologies", "Sédentarité", "truefalse", 2,
    "Sédentarité : vrai ou faux ?",
    ["Facteur indépendant de l’activité physique"],
    ["Position assise", "Interrompre les périodes assises"],
    "Temps assis",
    "La sédentarité (temps passé assis ou allongé éveillé) est un facteur de risque indépendant du niveau d’activité physique : une personne active peut être sédentaire. Il faut limiter le temps assis et l’interrompre régulièrement (se lever toutes les heures environ).",
    OMS_AP, saisie=vrai_faux("V Elle est indépendante de l’activité physique | Elle se confond avec l’inactivité physique", "V Il faut interrompre les périodes assises | Il est inutile d’interrompre les périodes assises", "F Une heure de sport annule l’effet du temps assis | Une heure de sport n’annule pas l’effet du temps assis",
                             "V Elle se mesure en temps assis | Elle se mesure en nombre de pas")))
C(Carte("fdr-ap-dose", "222-11", "seuils", "Activité physique recommandée", "interval", 1,
    "Durée hebdomadaire d’activité d’intensité modérée recommandée chez l’adulte ?",
    ["150 à 300 minutes par semaine"],
    ["Moitié moins si intensité élevée", "Renforcement musculaire 2 jours"],
    "Recommandation OMS",
    "Adulte : 150 à 300 minutes par semaine d’activité d’intensité modérée (marche rapide, possibilité de parler mais pas de chanter), ou 75 à 150 minutes d’intensité élevée, ou une combinaison, plus du renforcement musculaire au moins 2 jours par semaine, et moins de temps assis. Toute activité vaut mieux qu’aucune.",
    OMS_AP, saisie=intervalle("Durée", 150, 300, 30, 600, 30, "minutes"),
    precisions=[P("Fréquence minimale du renforcement musculaire ?", ["2 jours par semaine", "2 fois par semaine", "2"])]))
C(Carte("fdr-ap-intensite", "222-11", "seuils", "Intensité de l’activité", "sort", 2,
    "Range chaque activité : intensité modérée ou élevée ?",
    ["Modérée : marche rapide ; élevée : course"],
    ["Test de la parole", "3 à 6 METs"],
    "Essoufflement",
    "Intensité modérée (3 à 6 METs) : on peut parler mais pas chanter (marche rapide, vélo tranquille, jardinage). Intensité élevée (plus de 6 METs) : on ne peut prononcer que quelques mots (course, vélo rapide, natation soutenue).",
    OMS_AP, saisie=tri("Modérée", "Élevée", a=["Marche rapide", "Jardinage", "Vélo tranquille"], b=["Course à pied", "Natation soutenue", "Vélo en côte rapide"])))
C(Carte("fdr-soins-prim", "222-12", "prises-en-charge", "Prévention centrée sur le patient", "multi", 2,
    "Éléments d’une prévention cardiovasculaire efficace en soins primaires ?",
    ["Décision partagée, entretien motivationnel, suivi régulier, équipe"],
    ["Observance", "Infirmière, pharmacien"],
    "Centrée sur le patient",
    "Une prévention centrée sur le patient en soins primaires est plus efficace : estimation et explication du risque global, décision médicale partagée, entretien motivationnel, objectifs réalistes et progressifs, éducation thérapeutique, suivi régulier, coordination avec les infirmières (protocoles de coopération), pharmaciens et diététiciens, attention à l’observance et aux déterminants sociaux.",
    ESC, saisie=multiple("+Décision partagée", "+Entretien motivationnel", "Suivi ponctuel", "+Travail en équipe pluriprofessionnelle", "Objectifs imposés sans discussion",
                         "Prescription sans explication du risque")))
C(Carte("fdr-soins-efficacite", "222-12", "sante-publique", "Efficacité de la prévention", "truefalse", 3,
    "Efficacité de la prévention cardiovasculaire en soins primaires : vrai ou faux ?",
    ["Efficace si globale, durable et centrée sur le patient"],
    ["Combinaison de mesures", "Observance faible au long cours"],
    "Approche globale",
    "La prévention en soins primaires réduit les événements cardiovasculaires quand elle agit sur l’ensemble des facteurs (risque global), associe mesures hygiéno-diététiques et médicaments, et maintient l’adhésion dans le temps. La moitié des patients arrêtent leur statine ou leur antihypertenseur dans l’année : l’éducation et le suivi sont essentiels.",
    ESC, saisie=vrai_faux("V L’approche globale du risque est plus efficace | L’approche facteur par facteur est plus efficace", "V L’observance diminue avec le temps | L’observance augmente avec le temps", "F Une seule consultation suffit à changer durablement les comportements | Une seule consultation ne suffit pas à changer durablement les comportements",
                          "V Les mesures hygiéno-diététiques et les médicaments s’associent | Les médicaments remplacent les mesures hygiéno-diététiques")))

LOT.combos += [("Facteurs de risque cardiovasculaire", ["fdr-majeurs", "fdr-heredite", "fdr-indirects", "fdr-sdm", "fdr-score2"]),
               ("Prévenir le risque cardiovasculaire", ["fdr-prev", "fdr-mhd", "fdr-ap-benef", "fdr-ap-dose", "fdr-soins-prim"])]

# --- variantes 2026-12 ---
C(Carte("fdr-v-ap", "222-10", "prises-en-charge", "Activité physique et risque cardiovasculaire", "single", 5,
    "Activité physique recommandée à l’adulte pour la prévention cardiovasculaire ?",
    ["150 minutes modérées par semaine"],
    ["OMS", "Hebdomadaire", "Endurance"],
    "Volume minimal",
    "OMS et ESC : au moins 150 à 300 minutes par semaine d’activité modérée (ou 75 à 150 minutes d’activité intense), plus du renforcement musculaire 2 fois par semaine, et réduire la sédentarité. Bénéfices : baisse de la PA, des triglycérides et du poids, hausse du HDL, meilleure sensibilité à l’insuline.",
    OMS_AP, saisie=unique("+150 minutes modérées par semaine", "30 minutes intenses par mois", "10 minutes de marche par semaine", "60 minutes de yoga par semaine")))
C(Carte("fdr-w-ap1", "222-10", "prises-en-charge", "Activité physique et risque cardiovasculaire", "single", 6,
    "Activité physique régulière : effet sur le profil lipidique ?",
    ["HDL-cholestérol augmenté"],
    ["Lipoprotéines", "Endurance", "Protecteur"],
    "Effet biologique",
    "Activité physique régulière : baisse de la PA, des triglycérides, du poids, de l’insulinorésistance, hausse du HDL-c ; réduction de la mortalité cardiovasculaire d’environ 30 %.",
    OMS_AP, saisie=unique("+HDL-cholestérol augmenté", "LDL-cholestérol augmenté", "Triglycérides augmentés", "Lipoprotéine(a) fortement abaissée")))
C(Carte("fdr-w-ap2", "222-10", "prises-en-charge", "Activité physique et risque cardiovasculaire", "single", 6,
    "Adulte : renforcement musculaire recommandé par l’OMS, fréquence hebdomadaire ?",
    ["Au moins 2 jours"],
    ["Grands groupes musculaires", "Force", "Semaine"],
    "Fréquence",
    "OMS 2020 : 150-300 min d’intensité modérée ou 75-150 min d’intensité élevée par semaine, plus du renforcement musculaire au moins 2 jours par semaine ; limiter la sédentarité.",
    OMS_AP, saisie=unique("+Au moins 2 jours", "1 jour par mois", "7 jours sur 7", "Une séance d’une heure par mois")))
C(Carte("fdr-w-ap3", "222-10", "prises-en-charge", "Activité physique et risque cardiovasculaire", "single", 6,
    "Coronarien stable : programme structuré d’activité physique recommandé ?",
    ["Réadaptation cardiaque"],
    ["Réentraînement", "Éducation", "Après syndrome coronarien"],
    "Programme encadré",
    "Après un syndrome coronarien ou une insuffisance cardiaque : réadaptation cardiaque (réentraînement à l’effort encadré, éducation thérapeutique, sevrage tabagique) ; réduit la mortalité et les réhospitalisations.",
    ESC, saisie=unique("+Réadaptation cardiaque", "Repos prolongé", "Kinésithérapie respiratoire", "Contre-indication à l’effort physique")))
C(Carte("fdr-w-prim", "222-01", "sante-publique", "Prévention primaire et secondaire", "single", 6,
    "Statine chez un patient ayant eu un infarctus : type de prévention ?",
    ["Secondaire"],
    ["Après événement", "Récidive", "Maladie avérée"],
    "Moment",
    "Prévention primaire : avant tout événement cardiovasculaire ; secondaire : après un événement (éviter la récidive) ; primo-secondaire : maladie athéromateuse asymptomatique avérée (plaques, diabète avec atteinte d’organe).",
    CNEC, saisie=unique("+Secondaire", "Primaire", "Tertiaire", "Quaternaire")))
C(Carte("fdr-w-prim2", "222-01", "sante-publique", "Prévention primaire et secondaire", "single", 6,
    "Plaque carotidienne asymptomatique découverte à l’échographie : type de prévention ?",
    ["Primo-secondaire"],
    ["Athérome infraclinique", "Asymptomatique", "Lésion"],
    "Lésion sans événement",
    "Prévention primo-secondaire : patient sans événement clinique mais avec une maladie athéromateuse documentée (plaque, sténose, score calcique élevé) ; objectifs proches de la prévention secondaire.",
    CNEC, saisie=unique("+Primo-secondaire", "Primaire", "Secondaire", "Tertiaire, après un événement")))
C(Carte("fdr-w-sp1", "222-12", "sante-publique", "Prévention cardiovasculaire en soins primaires", "single", 6,
    "Prévention cardiovasculaire en soins primaires : approche la plus efficace ?",
    ["Décision médicale partagée"],
    ["Patient acteur", "Objectifs négociés", "Éducation"],
    "Centrée sur le patient",
    "L’efficacité repose sur une prévention centrée sur le patient : décision partagée, entretien motivationnel, éducation thérapeutique, suivi régulier par le médecin généraliste et l’équipe pluriprofessionnelle.",
    ESC, saisie=unique("+Décision médicale partagée", "Prescription d’autorité", "Consultation annuelle unique", "Remise d’une brochure sans discussion")))
C(Carte("fdr-w-sp2", "222-12", "sante-publique", "Prévention cardiovasculaire en soins primaires", "single", 6,
    "Fumeur peu motivé : technique d’entretien recommandée en soins primaires ?",
    ["Entretien motivationnel"],
    ["Ambivalence", "Questions ouvertes", "Changement"],
    "Communication",
    "Entretien motivationnel : explorer l’ambivalence, questions ouvertes, reformulations, renforcer le sentiment d’efficacité personnelle ; plus efficace qu’un conseil directif isolé.",
    ESC, saisie=unique("+Entretien motivationnel", "Injonction directive", "Hypnose", "Menace sur les complications sans dialogue")))
C(Carte("fdr-w-sm", "222-03", "etiologies", "Facteurs de risque indirects", "single", 6,
    "Syndrome métabolique : critère de tour de taille chez la femme (NCEP) ?",
    ["> 88 cm"],
    ["Obésité abdominale", "Centimètres", "Femme"],
    "Seuil",
    "Syndrome métabolique (NCEP-ATP III, ≥ 3 critères) : tour de taille > 102 cm (homme) ou > 88 cm (femme), TG ≥ 1,5 g/L, HDL < 0,4 (H) ou < 0,5 g/L (F), PA ≥ 130/85, glycémie ≥ 1,10 g/L.",
    NCEP, saisie=unique("+> 88 cm", "> 70 cm", "> 102 cm", "> 120 cm")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("fdr-x-ap1", "222-10", "sante-publique", "Repères d’activité physique", "match", 4,
    "Associez la recommandation OMS à sa dose hebdomadaire pour l’adulte.",
    ["Intensité modérée : 150-300 min", "Intensité élevée : 75-150 min", "Renforcement : 2 jours"],
    ["Semaine", "Endurance", "Muscles"],
    "Repères",
    "OMS 2020 : 150 à 300 min d’activité d’intensité modérée ou 75 à 150 min d’intensité élevée par semaine, renforcement musculaire au moins 2 jours par semaine, et réduire la sédentarité.",
    OMS_AP, saisie=appariement(("Intensité modérée", "150 à 300 min"), ("Intensité élevée", "75 à 150 min"), ("Renforcement musculaire", "Au moins 2 jours"))))
C(Carte("fdr-x-ap2", "222-10", "sante-publique", "Sédentarité", "truefalse", 5,
    "Sédentarité et activité physique : vrai ou faux ?",
    ["Vrai"],
    ["Assis", "Écrans", "Pauses"],
    "Comportement",
    "La sédentarité (temps passé assis ou allongé éveillé, faible dépense) est un facteur de risque indépendant : une personne active peut être sédentaire. Conseil : se lever toutes les heures environ.",
    SPF, saisie=vrai_faux("V Une personne active peut être sédentaire | Une personne active ne peut pas être sédentaire",
                         "V La position allongée éveillée compte comme sédentarité | La position allongée éveillée compte comme activité",
                         "V Il est conseillé de se lever environ toutes les heures | Il est conseillé de se lever environ une fois par demi-journée")))
C(Carte("fdr-x-ap3", "222-10", "mecanismes", "Effets de l’activité physique", "multi", 5,
    "Activité physique régulière : effets cardiovasculaires démontrés ?",
    ["Baisse de la PA d’environ 5 mmHg", "Amélioration de la fonction endothéliale", "Meilleure sensibilité à l’insuline"],
    ["Endothélium", "Pression", "Glucose"],
    "Mécanismes",
    "L’activité physique régulière abaisse la pression artérielle d’environ 5 mmHg, élève le HDL, abaisse les triglycérides, améliore la fonction endothéliale et la sensibilité à l’insuline ; réduction du risque cardiovasculaire de l’ordre de 20 à 35 %.",
    ESC, saisie=multiple("+Baisse de la PA d’environ 5 mmHg", "+Amélioration de la fonction endothéliale", "+Meilleure sensibilité à l’insuline", "Baisse du HDL-cholestérol", "Hausse des triglycérides")))
C(Carte("fdr-x-ap4", "222-10", "sante-publique", "Réduction du risque", "range", 5,
    "Réduction approximative du risque cardiovasculaire chez les actifs (%) ?",
    ["20 à 35"],
    ["Épidémiologie", "Actifs", "Événements"],
    "Bénéfice",
    "Les personnes physiquement actives ont un risque cardiovasculaire réduit de l’ordre de 20 à 35 % par rapport aux inactives.",
    ESC, saisie=intervalle("Réduction (%)", 20, 35, 0, 80, 5, "%")))
C(Carte("fdr-x-ap5", "222-10", "prises-en-charge", "Réadaptation cardiaque", "truefalse", 5,
    "Réadaptation cardiaque : vrai ou faux ?",
    ["Vrai"],
    ["Coronarien", "Effort", "Encadré"],
    "Prévention secondaire",
    "Après un syndrome coronarien, et en prévention secondaire, la réadaptation cardiaque (réentraînement à l’effort encadré, éducation thérapeutique) réduit la mortalité cardiovasculaire et les réhospitalisations.",
    ESC, saisie=vrai_faux("V Elle est recommandée après un syndrome coronarien | Elle est contre-indiquée après un syndrome coronarien",
                         "V Le réentraînement à l’effort y est encadré | Le réentraînement à l’effort y est libre",
                         "V Elle réduit les réhospitalisations | Elle augmente les réhospitalisations")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("fdr-y-pv1", "222-04", "scores", "SCORE2 en France", "truefalse", 5,
    "Évaluation du risque cardiovasculaire : vrai ou faux ?",
    ["Vrai"],
    ["Région", "Prévention secondaire", "Âge"],
    "SCORE2",
    "SCORE2 en prévention primaire de 40 à 69 ans (SCORE2-OP au-delà) ; la France est une région à bas risque. Pas de calcul en prévention secondaire ni en cas de risque très élevé d’emblée (diabète avec atteinte d’organe, insuffisance rénale chronique sévère, hypercholestérolémie familiale).",
    ESC, saisie=vrai_faux("V La France est une région à bas risque | La France est une région à très haut risque",
                        "V Pas de calcul en prévention secondaire | Le score est indispensable en prévention secondaire",
                        "V SCORE2 s’applique de 40 à 69 ans | SCORE2 s’applique de 18 à 30 ans")))
C(Carte("fdr-y-pv2", "222-04", "scores", "Risque élevé d’emblée", "multi", 5,
    "Situations classant d’emblée à haut ou très haut risque sans SCORE2 ?",
    ["Hypercholestérolémie familiale", "Insuffisance rénale chronique sévère", "Diabète avec atteinte d’organe", "Maladie athéromateuse avérée"],
    ["Génétique", "Rein", "Prévention secondaire"],
    "Sans calcul",
    "Pas de calcul en prévention secondaire ni en cas d’hypercholestérolémie familiale, d’insuffisance rénale chronique sévère ou de diabète avec atteinte d’organe : risque élevé ou très élevé d’emblée.",
    ESC, saisie=multiple("+Hypercholestérolémie familiale", "Insuffisance rénale chronique légère", "+Diabète avec atteinte d’organe", "+Maladie athéromateuse avérée", "Tabagisme sevré depuis 20 ans", "IMC à 24")))
C(Carte("fdr-y-pv3", "222-04", "methodologie", "Cibles de LDL selon la source", "single", 6,
    "Très haut risque cardiovasculaire : pourquoi deux cibles de LDL publiées ?",
    ["Deux sources différentes"],
    ["HAS", "ESC", "Année"],
    "Litige",
    "HAS 2017 : LDL < 0,70 g/L au très haut risque ; ESC 2019 et 2023 : < 0,55 g/L. Ce sont deux recommandations différentes, la plus récente étant la plus stricte.",
    HAS_LDL, saisie=unique("+Deux sources différentes", "Deux méthodes de dosage", "Hommes et femmes", "Avant et après 65 ans")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("fdr-u-agr", "222-03", "etiologies", "Agrégation des facteurs de risque", "truefalse", 5,
    "Facteurs de risque cardiovasculaire : vrai ou faux ?",
    ["Ils se potentialisent"],
    ["Multiplication", "Indirects", "Score"],
    "Agrégation",
    "Les facteurs de risque se potentialisent : un patient avec plusieurs facteurs modérés peut avoir un risque plus élevé qu’un patient avec un seul facteur marqué. Les facteurs indirects (obésité, sédentarité, stress) agissent en partie en favorisant les facteurs majeurs ; les maladies inflammatoires chroniques augmentent aussi le risque.",
    CNEC, saisie=vrai_faux("V Plusieurs facteurs modérés peuvent dépasser un facteur isolé marqué | Le risque dépend du facteur le plus marqué",
                           "V La sédentarité agit en partie via les facteurs majeurs | La sédentarité est sans lien avec les facteurs majeurs",
                           "V Les maladies inflammatoires chroniques augmentent le risque | Les maladies inflammatoires chroniques le diminuent")))
C(Carte("fdr-u-sm", "222-03", "seuils", "Syndrome métabolique", "single", 5,
    "Syndrome métabolique (NCEP) : seuil de HDL-cholestérol chez l’homme ?",
    ["< 0,40 g/L"],
    ["Critères", "Sexe", "Lipides"],
    "Critère lipidique",
    "Syndrome métabolique (NCEP-ATP III) : au moins 3 critères parmi tour de taille élevé, triglycérides ≥ 1,50 g/L, HDL < 0,40 g/L chez l’homme (< 0,50 g/L chez la femme), PA ≥ 130/85, glycémie à jeun ≥ 1,10 g/L.",
    NCEP, saisie=unique("+< 0,40 g/L", "< 0,20 g/L", "< 0,80 g/L", "> 1,60 g/L")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("fdr-q-ap1", "222-11", "seuils", "Renforcement musculaire", "single", 4,
    "Adulte : fréquence recommandée du renforcement musculaire ?",
    ["2 jours par semaine"],
    ["Muscles", "Hebdomadaire", "OMS"],
    "Fréquence",
    "Adulte : 150 à 300 min/semaine d’activité d’intensité modérée (possibilité de parler mais pas de chanter) ou 75 à 150 min d’intensité élevée, plus du renforcement musculaire au moins 2 jours par semaine ; réduire la sédentarité ; toute activité vaut mieux qu’aucune.",
    OMS_AP, saisie=unique("+2 jours par semaine", "1 jour par mois", "Une fois par an", "1 jour par trimestre")))
C(Carte("fdr-q-ap2", "222-11", "seuils", "Intensité élevée", "single", 5,
    "Activité d’intensité élevée : durée hebdomadaire équivalente recommandée ?",
    ["75 à 150 minutes"],
    ["Vigoureux", "Course", "Équivalence"],
    "Durée",
    "75 à 150 minutes d’activité d’intensité élevée équivalent à 150 à 300 minutes d’intensité modérée.",
    OMS_AP, saisie=unique("+75 à 150 minutes", "10 à 20 minutes", "500 à 600 minutes", "20 heures")))
C(Carte("fdr-q-ap3", "222-11", "signes", "Test de la parole", "single", 4,
    "Intensité modérée : repère du test de la parole ?",
    ["Parler mais pas chanter"],
    ["Essoufflement", "Effort", "Conversation"],
    "Repère",
    "Pendant une activité d’intensité modérée, on peut parler mais pas chanter ; à intensité élevée, on ne peut prononcer que quelques mots.",
    OMS_AP, saisie=unique("+Parler mais pas chanter", "Chanter sans difficulté", "Ne plus pouvoir parler", "Respirer bouche fermée")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("fdr-g-prev1", "222-01", "methodologie", "Prévention primaire", "single", 5,
    "Statine chez un hypertendu fumeur sans maladie athéromateuse connue : type de prévention ?",
    ["Primaire"],
    ["Facteurs", "Sans lésion"],
    "Définition",
    "Prévention primaire : avant tout événement et sans athérome documenté ; primo-secondaire : athérome infraclinique documenté (plaque) ; secondaire : après un événement clinique (SCA, AVC, AOMI symptomatique).",
    ESC, saisie=unique("+Primaire", "Secondaire", "Primo-secondaire", "Tertiaire")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("fdr-f-poids1", "222-09", "biologie", "Obésité : tour de taille", "single", 6,
    "Excès de poids : mesure la mieux corrélée au risque cardiovasculaire ?",
    ["Tour de taille"],
    ["Graisse viscérale", "Abdomen"],
    "Mesure",
    "L’excès de poids augmente le risque cardiovasculaire via insulinorésistance, HTA, dyslipidémie, SAOS, inflammation ; le tour de taille (adiposité viscérale) prédit mieux le risque que l’IMC ; une perte de 5 à 10 % du poids améliore PA, glycémie et lipides.",
    ESC, saisie=unique("+Tour de taille", "Indice de masse corporelle", "Poids absolu", "Pli cutané tricipital")))
C(Carte("fdr-f-sp1", "222-12", "methodologie", "Prévention : auto-efficacité", "single", 6,
    "Entretien motivationnel : levier psychologique à renforcer chez le patient ?",
    ["Sentiment d’efficacité personnelle"],
    ["Confiance", "Changement"],
    "Levier",
    "Prévention cardiovasculaire en soins primaires : efficace si globale, durable, centrée sur le patient (décision partagée, entretien motivationnel renforçant le sentiment d’efficacité personnelle) ; plus efficace qu’un conseil directif isolé et maintient l’adhésion dans le temps.",
    HAS_LDL, saisie=unique("+Sentiment d’efficacité personnelle", "Peur des complications", "Autorité du médecin", "Culpabilité")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("fdr-n-alc1", "222-06", "mecanismes", "Alcool et cœur", "truefalse", 5,
    "Alcool et risque cardiovasculaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Biais", "Abstinents"],
    "Notions",
    "Une consommation faible était considérée comme protectrice ; cet effet est attribué à des biais (anciens buveurs malades classés abstinents). L’alcool en excès augmente la PA, la FA (y compris après une alcoolisation aiguë), la cardiomyopathie et les AVC hémorragiques ; on ne conseille pas de boire pour protéger son cœur.",
    ESC, saisie=vrai_faux("V L’effet protecteur d’une faible consommation est attribué à des biais | L’effet protecteur d’une faible consommation est démontré", "V L’alcool en excès augmente la pression artérielle | L’alcool en excès diminue la pression artérielle", "V Une alcoolisation aiguë peut déclencher une FA | Une alcoolisation aiguë protège de la FA")))
C(Carte("fdr-n-alc2", "222-06", "mecanismes", "Biais du buveur modéré", "single", 5,
    "Biais expliquant le faux effet protecteur de l’alcool ?",
    ["Anciens buveurs abstinents"],
    ["Courbe en J", "Classement"],
    "Biais",
    "La courbe en J est attribuée à des biais, notamment d’anciens buveurs malades classés abstinents (biais de l’abstinent malade).",
    ESC, saisie=unique("+Anciens buveurs abstinents", "Effet du resvératrol du vin rouge", "Hausse du HDL-cholestérol", "Baisse de l’agrégation plaquettaire")))
C(Carte("fdr-n-psy1", "222-07", "mecanismes", "Facteurs psychosociaux", "single", 5,
    "Stress, dépression, isolement : risque cardiovasculaire multiplié par ?",
    ["1,5 à 2"],
    ["Psychosocial", "Comportements"],
    "Ampleur",
    "Les facteurs psychosociaux (stress, dépression, isolement, précarité) augmentent le risque cardiovasculaire d’environ 1,5 à 2 fois, favorisent les comportements à risque, modulent l’estimation du risque et doivent être pris en charge.",
    INTERHEART, saisie=unique("+1,5 à 2", "Moins de 1,1", "5 à 10", "Plus de 20")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("fdr-t-maj1", "222-02", "etiologies", "Facteurs de risque cardiovasculaire", "match", 3,
    "Facteur de risque cardiovasculaire : type ?",
    ["Appariement"],
    ["Majeurs", "Indépendants"],
    "Classification",
    "Facteurs de risque majeurs selon les référentiels français : modifiables (tabac, HTA, diabète, dyslipidémie) et non modifiables (âge, sexe masculin, antécédents familiaux d’accident cardiovasculaire précoce). Le sevrage tabagique est l’intervention de prévention la plus efficace : le risque coronarien baisse nettement dès la 1re année.",
    CNEC, saisie=appariement(("Tabac", "Modifiable, comportemental"), ("Sexe masculin", "Non modifiable"), ("Diabète", "Modifiable, métabolique"))))
C(Carte("fdr-t-tab1", "222-02", "prises-en-charge", "Bénéfice du sevrage", "single", 4,
    "Arrêt du tabac : baisse nette du risque coronarien après ?",
    ["Un an"],
    ["Sevrage", "Prévention"],
    "Prévention",
    "Le sevrage est l’intervention de prévention la plus efficace : le risque coronarien baisse nettement dès la 1re année ; réduire sa consommation ne suffit pas.",
    CNEC, saisie=unique("+Un an", "Dix ans", "Vingt ans", "Trente ans")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("fdr-l-tg1", "222-08", "seuils", "Hypertriglycéridémie", "truefalse", 3,
    "Triglycérides : remnants et pancréatite, vrai ou faux ?",
    ["Évaluer"],
    ["Lipides", "Pancréas"],
    "Rôle",
    "Les lipoprotéines riches en triglycérides et leurs remnants sont athérogènes. Au-delà de 10 g/L, le risque de pancréatite aiguë domine. Traitement : règles hygiéno-diététiques (alcool, sucres rapides, poids), contrôle du diabète, fibrates si hypertriglycéridémie sévère.",
    ESC, saisie=vrai_faux("V Remnants athérogènes | Remnants protecteurs", "V Pancréatite au-delà de 10 g/L | Pancréatite au-delà de 1,5 g/L", "V Réduire alcool et sucres | Augmenter les sucres rapides")))
C(Carte("fdr-l-epi1", "222-05", "seuils", "Facteurs de risque en population", "match", 3,
    "Facteur de risque et prévalence : appariez.",
    ["Appariement"],
    ["Population", "Évitable"],
    "Prévalences",
    "Environ un quart des adultes fument quotidiennement ; l’HTA touche ≈ 30 % des adultes, dont près de la moitié l’ignorent ; le diabète traité touche environ 5 à 6 % de la population. ≈ 140 000 décès cardiovasculaires par an. Une large part des événements est donc évitable (INTERHEART : 9 facteurs modifiables ≈ 90 % du risque d’infarctus).",
    SPF, saisie=appariement(("Tabagisme quotidien", "≈ un quart des adultes"), ("HTA", "≈ 30 % des adultes"), ("Diabète traité", "≈ 5 à 6 %"))))
C(Carte("fdr-l-epi2", "222-05", "seuils", "Part évitable des maladies cardiovasculaires", "unique", 3,
    "INTERHEART : part du risque d’infarctus expliquée par 9 facteurs modifiables ?",
    ["≈ 90 %"],
    ["Population", "Évitable"],
    "Ordre de grandeur",
    "Dans INTERHEART, 9 facteurs modifiables (tabac, lipides, HTA, diabète, obésité abdominale, facteurs psychosociaux, faible consommation de fruits et légumes, alcool, sédentarité) expliquent ≈ 90 % du risque d’infarctus : une large part des événements est évitable.",
    INTERHEART, saisie=unique("+≈ 90 %", "≈ 10 %", "≈ 30 %", "≈ 50 %")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("fdr-s2-ap1", "222-11", "prises-en-charge", "Activité physique : recommandations", "truefalse", 2,
    "Activité physique en prévention cardiovasculaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sport", "Prévention"],
    "Quantité",
    "Adulte : au moins 150 à 300 min par semaine d’activité d’intensité modérée (3 à 6 METs, on peut parler mais pas chanter) ou 75 à 150 min d’intensité élevée (on ne peut prononcer que quelques mots), ou une combinaison ; renforcement musculaire 2 fois par semaine ; réduire la sédentarité et le temps assis. Toute activité vaut mieux qu’aucune.",
    OMS_AP, saisie=vrai_faux("V 150 à 300 min modérée par semaine | 30 min modérée par semaine", "V Modérée : 3 à 6 METs | Modérée : 10 à 12 METs", "V Réduire le temps assis | Temps assis sans incidence")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("fdr-u2-poi1", "222-09", "etiologies", "Excès de poids et risque cardiovasculaire", "truefalse", 3,
    "Excès de poids et risque cardiovasculaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Obésité", "Tour de taille"],
    "Adiposité",
    "L’excès de poids, surtout l’adiposité viscérale (tour de taille > 94 cm chez l’homme, > 80 cm chez la femme), augmente HTA, dyslipidémie, glycémie, diabète, et le risque de coronaropathie, d’insuffisance cardiaque et de fibrillation atriale. Une perte de 5 à 10 % du poids améliore PA, glycémie et lipides.",
    CNEC, saisie=vrai_faux("V Tour de taille > 80 cm chez la femme | Tour de taille > 102 cm chez la femme", "V Perte de 5 à 10 % bénéfique | Bénéfice seulement au-delà de 30 % de perte", "V Favorise la fibrillation atriale | Protège de la fibrillation atriale")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("fdr-x2-psy1", "222-07", "etiologies", "Facteurs psychosociaux et risque cardiovasculaire", "truefalse", 2,
    "Facteurs psychosociaux et cœur : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cœur", "Stress"],
    "Psychosocial",
    "Facteurs psychosociaux (stress, forte demande avec faible latitude au travail, isolement, dépression, bas niveau socio-économique) : ils augmentent le risque cardiovasculaire, favorisent les comportements à risque, modulent l’estimation du risque et doivent être pris en charge.",
    INTERHEART, saisie=vrai_faux("V Augmentent le risque cardiovasculaire | Sans effet sur le risque cardiovasculaire", "V Forte demande et faible latitude | Faible demande et forte latitude", "V Modulent l’estimation du risque | Exclus de l’estimation du risque")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("fdr-a3-ps1", "222-01", "sante-publique", "Prévention primo-secondaire", "unique", 2,
    "Statine chez un patient avec plaque carotidienne asymptomatique : type de prévention ?",
    ["Primo-secondaire"],
    ["Athérome", "Statine"],
    "Type",
    "Primaire : chez un sujet sans événement clinique ayant des facteurs de risque. Primo-secondaire : patient sans événement clinique mais avec une maladie athéromateuse documentée (lésions athéromateuses asymptomatiques, diabète avec atteinte d’organe). Secondaire : après un événement, très haut risque, statine à forte dose.",
    ESC, saisie=unique("+Primo-secondaire", "Primaire", "Secondaire", "Tertiaire, après complication")))
C(Carte("fdr-a3-obs1", "222-12", "prises-en-charge", "Prévention CV : observance des statines", "unique", 2,
    "Statines en prévention : proportion de patients arrêtant leur traitement ?",
    ["Environ la moitié"],
    ["Observance", "Statine"],
    "Proportion",
    "Prévention efficace en soins primaires : décision médicale partagée, objectifs réalistes, entretien motivationnel (plus efficace qu’un conseil directif isolé), éducation thérapeutique, coordination avec les infirmières ; la moitié des patients arrêtent leur statine dans les premières années, d’où un suivi qui maintient l’adhésion dans le temps.",
    HAS_LDL, saisie=unique("+Environ la moitié", "Moins de 5 %", "Environ 10 %", "Plus de 90 % dès la 1re année")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("fdr-f3-prim1", "222-01", "sante-publique", "Prévention : quaternaire", "unique", 3,
    "Prévention évitant le surdiagnostic et la surmédicalisation : nom ?",
    ["Quaternaire"],
    ["Prévention", "Santé publique"],
    "Type",
    "Prévention cardiovasculaire (OMS) : primaire (éviter la survenue de la maladie chez un sujet sans maladie : facteurs de risque), secondaire (dépistage précoce ou prévention des récidives après un événement), tertiaire (limiter les séquelles, réadaptation) ; prévention quaternaire : éviter la surmédicalisation et les interventions inutiles.",
    OMS_AP, saisie=unique("+Quaternaire", "Primaire", "Secondaire", "Tertiaire avec réadaptation")))
C(Carte("fdr-f3-sp1", "222-12", "sante-publique", "Prévention en soins primaires : outils", "multiple", 2,
    "Prévention cardiovasculaire en soins primaires : outils efficaces ?",
    ["Estimation du risque global", "Entretien motivationnel", "Suivi régulier"],
    ["Prévention", "Médecin traitant"],
    "Outils",
    "Efficacité de la prévention cardiovasculaire en soins primaires : estimation du risque global (SCORE2), décision médicale partagée, entretien motivationnel (sentiment d’efficacité personnelle), éducation thérapeutique, suivi régulier des facteurs de risque, coordination pluriprofessionnelle, lutte contre l’inobservance (environ la moitié des patients arrêtent leur statine en 1 an).",
    HAS_LDL, saisie=multiple("+Estimation du risque global", "+Entretien motivationnel", "+Suivi régulier", "Examens d’imagerie annuels de principe", "Coronarographie systématique")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("fdr-m3-prev1", "222-01", "sante-publique", "Prévention cardiovasculaire : niveaux", "match", 2,
    "Associer chaque situation au niveau de prévention cardiovasculaire",
    ["Appariement"],
    ["Statine", "Cœur"],
    "Niveaux",
    "Prévention primaire : éviter la survenue de la maladie chez un sujet sans maladie, ayant des facteurs de risque ; prévention secondaire : après un événement clinique (infarctus, AVC) ; prévention « primaire-secondaire » ou du patient à très haut risque : patient sans événement clinique mais avec une maladie athéromateuse documentée (lésions athéromateuses asymptomatiques, plaque carotidienne) ou diabète avec atteinte d’organe : statine à forte dose.",
    ESC, saisie=appariement(("Fumeur hypertendu sans maladie", "Prévention primaire"), ("Antécédent d’infarctus", "Prévention secondaire"), ("Plaque carotidienne asymptomatique", "Athérome documenté"), ("Diabète avec atteinte d’organe", "Très haut risque"))))
C(Carte("fdr-m3-obs1", "222-12", "prises-en-charge", "Prévention cardiovasculaire : adhésion", "truefalse", 2,
    "Prévention cardiovasculaire centrée sur le patient : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Prévention", "Patient"],
    "Adhésion",
    "La moitié des patients arrêtent leur statine dans les premières années : lutte contre l’inobservance par l’éducation thérapeutique, l’entretien motivationnel (plus efficace qu’un conseil directif isolé), des objectifs réalistes et partagés, la coordination pluriprofessionnelle (médecin, pharmacien, infirmier, équipe pluriprofessionnelle), d’où un suivi qui maintient l’adhésion dans le temps.",
    HAS_LDL, saisie=vrai_faux("V Arrêt fréquent des statines | Arrêt rare des statines", "V Entretien motivationnel plus efficace | Conseil directif plus efficace", "F Objectifs imposés par le médecin | Objectifs réalistes partagés")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("fdr-r3-pri1", "222-01", "sante-publique", "Prévention primaire : définition", "unique", 2,
    "Prévention primaire : définition ?",
    ["Éviter la survenue de la maladie"],
    ["Prévention", "Santé publique"],
    "Définition",
    "Prévention primaire : éviter la survenue de la maladie chez un sujet sans maladie, en agissant sur les facteurs de risque (chez un sujet sans événement clinique ayant des facteurs de risque) ; prévention secondaire : dépister et traiter tôt ou éviter la récidive ; prévention quaternaire : éviter la surmédicalisation ; en cardiovasculaire, la plaque athéromateuse ou un score calcique élevé font parfois traiter comme en prévention secondaire (statine à forte dose).",
    CNEC, saisie=unique("+Éviter la survenue de la maladie", "Dépister la maladie à un stade précoce", "Éviter la récidive", "Éviter la surmédicalisation")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("fdr-s3-obs1", "222-12", "sante-publique", "Statines : obstacle", "unique", 2,
    "Prévention cardiovasculaire : principal obstacle à l’efficacité des statines en vie réelle ?",
    ["Inobservance"],
    ["Prévention", "Observance"],
    "Obstacle",
    "Efficacité de la prévention cardiovasculaire : la moitié des patients arrêtent leur statine dans les premières années ; lutte contre l’inobservance par l’éducation thérapeutique, l’entretien motivationnel et la coordination avec les infirmières, d’où un suivi qui maintient l’adhésion dans le temps.",
    CNEC, saisie=unique("+Inobservance", "Résistance pharmacologique", "Prix", "Interactions")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-222-01", "222-01", "maladies", "Prévention cardiovasculaire", "unique", 5,
    "Réadaptation cardiaque après infarctus : niveau de prévention ?",
    ["Tertiaire"],
    ["Limiter les séquelles", "Réinsertion"],
    "Diagnostic",
    "Réduit handicap et récidives après la maladie : tertiaire (et secondaire pour les récidives).",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Tertiaire", "Primaire", "Quaternaire", "Primordiale")))
C(Carte("v70-222-02", "222-02", "etiologies", "Prévention cardiovasculaire", "unique", 5,
    "Facteur de risque de l’infarctus du sujet jeune ?",
    ["Tabac"],
    ["Avant 45 ans", "80 % des cas"],
    "Étiologie",
    "Huit infarctus sur dix avant 45 ans surviennent chez des fumeurs ; penser aussi cocaïne.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Tabac", "Alcool", "Diabète de type 1", "Sel")))
C(Carte("v70-222-03", "222-02", "etiologies", "Prévention cardiovasculaire", "unique", 5,
    "Antécédent familial d’AVC : compte-t-il parmi les hérédités cardiovasculaires ?",
    ["Oui, avant 45 ans"],
    ["Constitué", "Parent du 1er degré"],
    "Principe",
    "Hérédité : infarctus père < 55 ans, mère < 65 ans, AVC < 45 ans.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Oui, avant 45 ans", "Oui, à tout âge", "Oui, après 80 ans", "Non, sauf jumeau")))
C(Carte("v70-222-04", "222-03", "seuils", "Prévention cardiovasculaire", "unique", 5,
    "Syndrome métabolique : nombre de critères exigés ?",
    ["3 sur 5"],
    ["Taille, TG, HDL, PA, glycémie", "NCEP"],
    "Proportion",
    "Au moins 3 des 5 : tour de taille, TG, HDL, PA, glycémie.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+3 sur 5", "1 sur 5", "5 sur 5", "2 sur 10")))
C(Carte("v70-222-05", "222-03", "seuils", "Prévention cardiovasculaire", "unique", 5,
    "Syndrome métabolique : seuil de triglycérides ?",
    ["≥ 1,5 g/L"],
    ["À jeun", "Un des cinq critères"],
    "Repère",
    "TG ≥ 1,5 g/L, HDL bas, glycémie ≥ 1 g/L, PA ≥ 130/85.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+≥ 1,5 g/L", "≥ 0,5 g/L", "≥ 5 g/L", "≥ 10 g/L")))
C(Carte("v70-222-06", "222-03", "etiologies", "Prévention cardiovasculaire", "unique", 5,
    "Facteur psychosocial associé à l’infarctus dans INTERHEART ?",
    ["Stress et dépression"],
    ["Neuf facteurs", "Niveau mondial"],
    "Risque",
    "INTERHEART : 9 facteurs expliquent 90 % du risque, dont les facteurs psychosociaux.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Stress et dépression", "Célibat et timidité", "Perfectionnisme", "Bilinguisme")))
C(Carte("v70-222-07", "222-04", "scores", "Prévention cardiovasculaire", "unique", 5,
    "Diabétique avec infarctus : cible de LDL-cholestérol ?",
    ["< 0,55 g/L"],
    ["Et baisse ≥ 50 %", "Très haut risque"],
    "Seuil",
    "Très haut risque : < 0,55 g/L et réduction d’au moins 50 %.",
    ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484"), saisie=unique("+< 0,55 g/L", "< 1,6 g/L", "< 1,3 g/L", "< 1,15 g/L")))
C(Carte("v70-222-08", "222-04", "prises-en-charge", "Prévention cardiovasculaire", "unique", 5,
    "Prévention : quel régime a réduit les événements cardiovasculaires ?",
    ["Méditerranéen"],
    ["Huile d’olive, noix", "PREDIMED"],
    "Nutrition",
    "Fruits, légumes, légumineuses, noix, huile d’olive, poissons.",
    ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484"), saisie=unique("+Méditerranéen", "Cétogène", "Hyperprotéiné", "Sans gluten")))
C(Carte("v70-222-09", "222-04", "medicaments", "Prévention cardiovasculaire", "unique", 5,
    "Aspirine en prévention primaire chez un sujet sans maladie : place ?",
    ["Non recommandée"],
    ["Hémorragies", "Bénéfice faible"],
    "Principe",
    "Le risque hémorragique annule le bénéfice ; discuté au cas par cas si diabète à très haut risque.",
    ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484"), saisie=unique("+Non recommandée", "Systématique après 50 ans", "Recommandée dès l’HTA", "Obligatoire si tabac")))
C(Carte("v70-222-10", "222-08", "medicaments", "Prévention cardiovasculaire", "unique", 5,
    "Triglycérides à 12 g/L : objectif immédiat du traitement ?",
    ["Éviter une pancréatite"],
    ["Régime sans graisse", "Arrêt de l’alcool"],
    "Repère",
    "> 10 g/L : urgence métabolique, régime < 20 g de lipides, fibrate.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Éviter une pancréatite", "Éviter un AVC", "Prévenir la goutte", "Traiter l’HTA")))
C(Carte("v70-222-11", "222-10", "sante-publique", "Activité physique", "unique", 5,
    "Marche rapide : intensité ?",
    ["Modérée"],
    ["3 à 6 METs", "Peut parler, pas chanter"],
    "Santé publique",
    "Modérée : 3-6 METs, essoufflement léger, conversation possible.",
    ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484"), saisie=unique("+Modérée", "Très faible", "Maximale", "Sédentaire")))
C(Carte("v70-222-12", "222-10", "sante-publique", "Activité physique", "unique", 5,
    "Sédentarité : définition ?",
    ["Temps assis éveillé"],
    ["≤ 1,5 MET", "Indépendant du sport"],
    "Santé publique",
    "Temps éveillé assis ou allongé ≤ 1,5 MET ; un sportif peut être sédentaire.",
    ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484"), saisie=unique("+Temps assis éveillé", "Absence de sport", "Sommeil long", "Obésité")))
C(Carte("v70-222-13", "222-10", "prises-en-charge", "Activité physique", "unique", 5,
    "Reprise du sport intense à 60 ans avec facteurs de risque : examen préalable ?",
    ["Épreuve d’effort"],
    ["Avis cardiologique", "Symptômes"],
    "Exploration",
    "Bilan médical, ECG et épreuve d’effort si risque élevé ou symptômes.",
    ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484"), saisie=unique("+Épreuve d’effort", "IRM cardiaque", "Coronarographie", "Holter glycémique")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-222-14", "222-02", "sante-publique", "Risque cardiovasculaire", "unique", 4,
    "Femme : à partir de quel âge l’âge devient-il un facteur de risque ?",
    ["60 ans"],
    ["Homme : dix ans plus tôt", "HAS"],
    "Repère",
    "Homme ≥ 50 ans, femme ≥ 60 ans.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+60 ans", "40 ans", "50 ans", "80 ans")))
C(Carte("v70-222-15", "222-02", "sante-publique", "Risque cardiovasculaire", "unique", 4,
    "Ancien fumeur : combien d’années reste-t-il compté comme fumeur ?",
    ["3 ans"],
    ["Sevrage", "Calcul du risque"],
    "Durée",
    "Tabagisme actuel ou arrêté depuis moins de 3 ans.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+3 ans", "1 mois", "15 ans", "Toute la vie")))
C(Carte("v70-222-16", "222-03", "sante-publique", "Risque cardiovasculaire", "unique", 4,
    "Score européen de risque chez une personne saine de 40 à 69 ans ?",
    ["SCORE2"],
    ["Dix ans", "Mortels et non mortels"],
    "Évaluation",
    "SCORE2 (40-69 ans), SCORE2-OP (≥ 70 ans).",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+SCORE2", "CHA₂DS₂-VA", "Wells", "Genève")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-222-17", "222-04", "medicaments", "Prévention secondaire", "unique", 5,
    "Prévention secondaire cardiovasculaire : quelle cible de LDL ?",
    ["< 0,55 g/L"],
    ["Très haut risque", "Baisse d’au moins 50 %"],
    "Seuil",
    "Haut risque : 0,70 g/L ; risque modéré : 1 g/L.",
    ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484"), saisie=unique("+< 0,55 g/L", "< 1,0 g/L", "< 1,3 g/L", "< 1,6 g/L")))
C(Carte("v70-222-18", "222-09", "complications", "Obésité", "unique", 5,
    "Combien de kilos perdre pour améliorer la tension d’un obèse ?",
    ["5 à 10 % du poids"],
    ["Bénéfice précoce", "Glycémie améliorée aussi"],
    "Proportion",
    "Un kilo perdu fait gagner environ 1 mmHg.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+5 à 10 % du poids", "1 % du poids", "30 % du poids", "La moitié du poids")))
C(Carte("v70-222-19", "222-10", "sante-publique", "Activité physique", "unique", 4,
    "Combien de pas par jour sont associés à une moindre mortalité ?",
    ["≈ 7 000"],
    ["Bénéfice dès 4 000", "Plateau ensuite"],
    "Santé publique",
    "Le gain croît vite au départ puis se stabilise vers 7 000 à 10 000.",
    ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484"), saisie=unique("+≈ 7 000", "≈ 500", "≈ 1 000", "≈ 30 000")))
C(Carte("v70-222-20", "222-10", "sante-publique", "Activité physique", "unique", 5,
    "Enfant et adolescent : quelle durée d’activité physique par jour ?",
    ["60 minutes"],
    ["Intensité modérée à soutenue", "OMS"],
    "Repère",
    "Pour l’adulte : 150 à 300 minutes par semaine.",
    ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484"), saisie=unique("+60 minutes", "10 minutes", "20 minutes", "3 heures")))
C(Carte("v70-222-21", "222-12", "sante-publique", "Sevrage tabagique", "unique", 5,
    "Conseil d’arrêt du tabac en consultation : quelle durée est déjà utile ?",
    ["Moins de 5 minutes"],
    ["Conseil minimal", "Chaque consultation"],
    "Repère",
    "Le conseil minimal augmente le taux d’arrêt à un an.",
    ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484"), saisie=unique("+Moins de 5 minutes", "1 heure", "30 minutes", "Une hospitalisation")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-222-22", "222-01", "sante-publique", "Prévention cardiovasculaire", "unique", 6,
    "Dépistage d’un anévrisme aortique chez un fumeur : quel niveau de prévention ?",
    ["Secondaire"],
    ["Maladie déjà là, sans signe", "Diagnostic précoce"],
    "Santé publique",
    "L’arrêt du tabac avant toute maladie est primaire.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Secondaire", "Primaire", "Tertiaire", "Quaternaire")))
C(Carte("v70-222-23", "222-02", "seuils", "Facteurs de risque cardiovasculaire", "unique", 7,
    "Père victime d’un infarctus : avant quel âge cela compte-t-il ?",
    ["55 ans"],
    ["Premier degré", "Parent masculin"],
    "Repère",
    "Mère ou sœur : avant 65 ans.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+55 ans", "40 ans", "70 ans", "50 ans")))
C(Carte("v70-222-24", "222-02", "sante-publique", "Facteurs de risque cardiovasculaire", "unique", 7,
    "Étude INTERHEART : combien de facteurs expliquent 90 % des infarctus ?",
    ["9"],
    ["Modifiables", "Tabac et lipides en tête"],
    "Nombre",
    "Tabac, lipides, HTA, diabète, obésité, stress, alimentation, sédentarité, alcool.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+9", "2", "20", "50")))
C(Carte("v70-222-25", "222-03", "etiologies", "Facteurs de risque indirects", "unique", 7,
    "Quelle maladie du sommeil augmente le risque cardiovasculaire ?",
    ["Apnées obstructives"],
    ["Obésité", "HTA résistante"],
    "Étiologie",
    "L’hypoxie intermittente active le sympathique.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Apnées obstructives", "Somnambulisme", "Hypersomnie idiopathique", "Terreurs nocturnes")))
C(Carte("v70-222-26", "222-03", "mecanismes", "Facteurs de risque indirects", "unique", 7,
    "Quelle graisse corporelle est la plus athérogène ?",
    ["Viscérale"],
    ["Tour de taille", "Insulinorésistance"],
    "Mécanisme",
    "D’où l’intérêt de mesurer la taille plutôt que le poids seul.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Viscérale", "Sous-cutanée des cuisses", "Mammaire", "Brune")))
C(Carte("v70-222-27", "222-04", "seuils", "Prévention cardiovasculaire", "unique", 7,
    "Sel et prévention cardiovasculaire : quel maximum par jour ?",
    ["5 g"],
    ["OMS", "Attention au pain et aux plats préparés"],
    "Dose",
    "En France, la moyenne dépasse 8 g.",
    ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484"), saisie=unique("+5 g", "15 g", "12 g", "20 g")))
C(Carte("v70-222-28", "222-12", "sante-publique", "Prévention en soins premiers", "unique", 7,
    "Prévention : que veut dire un NNT de 50 ?",
    ["50 traités, 1 événement évité"],
    ["Efficacité absolue", "Sur une durée donnée"],
    "Seuil",
    "Plus le risque de base est élevé, plus le NNT est bas.",
    ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484"), saisie=unique("+50 traités, 1 événement évité", "50 traités, 50 guéris", "50 effets indésirables pour 100", "1 traité, 50 évités")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-222-29", "222-11", "seuils", "Activité physique", "unique", 6,
    "Activité physique intense : combien de MET ?",
    ["Plus de 6"],
    ["Course, natation rapide", "Parole difficile"],
    "Nombre",
    "1 MET = dépense au repos assis.",
    ("OMS 2020 · Lignes directrices sur l’activité physique et la sédentarité", "https://www.who.int"), saisie=unique("+Plus de 6", "Moins de 1,5", "Entre 1,5 et 3", "Plus de 20")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-222-30", "222-01", "sante-publique", "Prévention cardiovasculaire", "unique", 6,
    "Interdire de fumer dans les lieux publics : quel niveau de prévention ?",
    ["Primaire"],
    ["Population entière", "Avant la maladie"],
    "Santé publique",
    "C’est une stratégie populationnelle.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Primaire", "Secondaire", "Tertiaire", "Quaternaire")))
C(Carte("v70-222-31", "222-01", "sante-publique", "Prévention cardiovasculaire", "unique", 7,
    "Paradoxe de prévention (Rose) : qui fournit le plus de cas d’infarctus ?",
    ["Les sujets à risque modéré"],
    ["Groupe le plus nombreux", "Action collective utile"],
    "Acteur",
    "D’où l’intérêt de baisser le sel de toute la population.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Les sujets à risque modéré", "Les sujets à très haut risque", "Les sportifs", "Les moins de 30 ans")))
C(Carte("v70-222-32", "222-02", "sante-publique", "Prévention cardiovasculaire", "unique", 7,
    "HTA : quel accident vasculaire est le plus lié à la pression ?",
    ["AVC"],
    ["Premier facteur de risque modifiable", "Hémorragie ou infarctus"],
    "Santé publique",
    "Baisse de 10 mmHg : environ −27 % du risque.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+AVC", "Embolie pulmonaire", "Phlébite", "Ischémie mésentérique")))
C(Carte("v70-222-33", "222-03", "sante-publique", "Prévention cardiovasculaire", "unique", 7,
    "Lipoprotéine(a) : combien de fois la doser dans la vie ?",
    ["Une seule fois"],
    ["Taux déterminé génétiquement", "Stable à l’âge adulte"],
    "Santé publique",
    "Risque net au-delà de 125 nmol/L.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Une seule fois", "Chaque année", "Tous les 3 mois", "À chaque infarctus")))
C(Carte("v70-222-34", "222-04", "sante-publique", "Prévention cardiovasculaire", "unique", 6,
    "Activité physique modérée conseillée à l’adulte : durée par semaine ?",
    ["150 à 300 minutes"],
    ["Ou moitié moins si intense", "Renforcement 2 fois"],
    "Repère",
    "Réduire aussi le temps assis.",
    ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484"), saisie=unique("+150 à 300 minutes", "30 à 60 minutes", "10 à 20 minutes", "600 à 900 minutes")))
C(Carte("v70-222-35", "222-12", "sante-publique", "Prévention cardiovasculaire", "unique", 7,
    "Polypill (statine, aspirine, IEC) : quel effet principal en prévention secondaire ?",
    ["Meilleure observance"],
    ["Un seul comprimé", "Essai SECURE"],
    "Santé publique",
    "Moins d’événements majeurs à 3 ans.",
    ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484"), saisie=unique("+Meilleure observance", "Moins de diabète", "Guérison des plaques", "Suppression des bilans")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-222-36", "222-10", "prises-en-charge", "Activité physique", "unique", 7,
    "Activité physique et risque cardiovasculaire : quand obtient-on le plus grand gain ?",
    ["En quittant la sédentarité"],
    ["Courbe dose-effet non linéaire", "Premières minutes utiles"],
    "Prise en charge",
    "Chaque pas compte.",
    ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484"), saisie=unique("+En quittant la sédentarité", "En doublant un marathon", "Au-delà de 10 heures par semaine", "Avec la seule musculation")))
C(Carte("v70-222-37", "222-10", "mecanismes", "Activité physique", "unique", 7,
    "Endurance régulière : quel effet sur la sensibilité à l’insuline ?",
    ["Augmentée"],
    ["Captation musculaire du glucose", "Dure 48 heures"],
    "Mécanisme",
    "D’où un rythme d’au moins trois fois par semaine.",
    ("ESC 2021 · Prévention des maladies cardiovasculaires", "https://doi.org/10.1093/eurheartj/ehab484"), saisie=unique("+Augmentée", "Abolie", "Diminuée", "Inchangée")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-222-38", "222-07", "etiologies", "Risque cardiovasculaire", "unique", 7,
    "Travail et cœur : quelle organisation du temps augmente l’AVC ?",
    ["Plus de 55 heures par semaine"],
    ["Risque accru d’un tiers", "Étude de l’OMS"],
    "Durée",
    "Infarctus également.",
    ("Yusuf S et al. · INTERHEART (Lancet 2004)", "https://doi.org/10.1016/S0140-6736(04)17018-9"), saisie=unique("+Plus de 55 heures par semaine", "Mi-temps", "Télétravail", "Horaires fixes")))
C(Carte("v70-222-39", "222-07", "etiologies", "Risque cardiovasculaire", "unique", 7,
    "Après un infarctus : quel trouble psychique double la mortalité ?",
    ["Dépression"],
    ["Observance diminuée", "À dépister"],
    "Étiologie",
    "PHQ-2 en consultation.",
    ("Yusuf S et al. · INTERHEART (Lancet 2004)", "https://doi.org/10.1016/S0140-6736(04)17018-9"), saisie=unique("+Dépression", "TOC", "Hypomanie", "Mythomanie")))
C(Carte("v70-222-40", "222-08", "biologie", "Hypertriglycéridémie", "unique", 7,
    "Triglycérides élevés : dans quelle condition confirmer le dosage ?",
    ["Après 12 heures de jeûne"],
    ["Deux dosages", "Alcool la veille proscrit"],
    "Délai",
    "Seuil : 1,5 g/L.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Après 12 heures de jeûne", "Juste après un repas", "Après un effort intense", "Deux heures après le dîner")))
C(Carte("v70-222-41", "222-08", "etiologies", "Hypertriglycéridémie", "unique", 7,
    "Hypertriglycéridémie sévère : quelle hormone orale arrêter ?",
    ["Œstrogènes oraux"],
    ["Rétinoïdes et corticoïdes aussi", "Arrêt"],
    "Biologie",
    "Isotrétinoïne à contrôler.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Œstrogènes oraux", "Progestérone locale", "Lévothyroxine", "Insuline")))
C(Carte("v70-222-42", "222-08", "complications", "Hypertriglycéridémie", "unique", 7,
    "Hypertriglycéridémie majeure : quel signe cutané ?",
    ["Xanthomes éruptifs"],
    ["Papules jaunes des fesses", "Sérum lactescent"],
    "Complication",
    "Chute avec les triglycérides.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Xanthomes éruptifs", "Xanthélasma", "Acanthosis nigricans", "Vitiligo")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-222-43", "222-07", "sante-publique", "Risque cardiovasculaire", "unique", 7,
    "Risque cardiovasculaire : à quelle durée de sommeil augmente-t-il ?",
    ["Moins de 6 heures"],
    ["Aussi plus de 9 heures", "HTA, diabète"],
    "Repère",
    "Courbe en U.",
    ("Yusuf S et al. · INTERHEART (Lancet 2004)", "https://doi.org/10.1016/S0140-6736(04)17018-9"), saisie=unique("+Moins de 6 heures", "Entre 7 et 8 heures", "7 heures exactement", "Aucune")))
C(Carte("v71-222-01", "222-09", "prises-en-charge", "Objectif de poids", "unique", 3,
    "Obèse hypertendu : quelle perte de poids abaisse déjà nettement la pression ?",
    ["5 à 10 %"],
    ["Objectif réaliste", "Six mois"],
    "Perte",
    "Environ 1 mmHg de moins par kilo perdu. Le diabète et l’apnée s’améliorent aussi.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+5 à 10 %", "0,5 à 1 %", "40 à 50 %", "60 à 70 %")))
C(Carte("v71-222-02", "222-01", "sante-publique", "Trop de médecine", "unique", 4,
    "Quel niveau de prévention protège des examens et traitements inutiles ?",
    ["Prévention quaternaire"],
    ["Surdiagnostic", "Déprescription"],
    "Niveau",
    "Son principe : d’abord ne pas nuire.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Prévention quaternaire", "Prévention primaire", "Prévention secondaire", "Prévention tertiaire")))
C(Carte("v71-222-03", "222-01", "sante-publique", "Après l’infarctus", "unique", 3,
    "Quelle prévention réduit séquelles et rechutes d’une maladie installée ?",
    ["Tertiaire"],
    ["Limiter les séquelles", "Réinsertion"],
    "Niveau",
    "Le dépistage est la prévention secondaire au sens de l’OMS.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Tertiaire", "Primaire", "Primordiale", "Quaternaire")))
C(Carte("v71-222-04", "222-01", "sante-publique", "Avant la maladie", "unique", 2,
    "Quel exemple relève de la prévention primaire ?",
    ["Vaccination"],
    ["Avant la survenue", "Baisser l’incidence"],
    "Exemple",
    "Elle agit sur l’incidence, le dépistage sur la prévalence des formes graves.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Vaccination", "Mammographie", "Kinésithérapie après AVC", "Coloscopie de surveillance")))
C(Carte("v71-222-05", "222-03", "scores", "Score d’Europe", "unique", 5,
    "Quel score estime le risque cardiovasculaire à 10 ans entre 40 et 69 ans ?",
    ["SCORE2"],
    ["Tabac, pression, cholestérol non-HDL", "Sujet sain"],
    "Score",
    "Après 70 ans, on utilise SCORE2-OP.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+SCORE2", "CHA2DS2-VA", "GRACE", "HAS-BLED")))
C(Carte("v71-222-06", "222-03", "biologie", "Une fois suffit", "unique", 6,
    "Pourquoi ne pas répéter le dosage de la lipoprotéine(a) : combien de mesures suffisent ?",
    ["Une seule fois"],
    ["Génétique, stable", "Antécédent familial précoce"],
    "Nombre",
    "Au-dessus de 500 mg/L environ, le risque est nettement augmenté.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Une seule fois", "Chaque mois", "Chaque année", "Tous les six mois")))
C(Carte("v71-222-07", "222-03", "mecanismes", "Ventre dangereux", "unique", 3,
    "Quelle graisse menace le plus les artères ?",
    ["Graisse viscérale"],
    ["Tour de taille", "Insulinorésistance"],
    "Graisse",
    "Une perte de poids modeste la réduit en premier.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Graisse viscérale", "Graisse des cuisses", "Graisse brune", "Graisse du dos")))
C(Carte("v71-222-08", "222-03", "etiologies", "Stress et cœur", "unique", 3,
    "Quels facteurs psychiques augmentent le risque d’infarctus ?",
    ["Stress et dépression"],
    ["Étude INTERHEART", "Isolement"],
    "Facteurs",
    "Ils pèsent autant que la pression artérielle dans cette étude.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Stress et dépression", "Timidité et rêverie", "Phobies et tics", "Colère d’enfant et bégaiement")))
C(Carte("v71-222-09", "222-03", "seuils", "Tour de taille féminin", "unique", 5,
    "Quel tour de taille définit l’obésité abdominale chez la femme (NCEP) ?",
    ["88 cm"],
    ["Homme : 102 cm", "Syndrome métabolique"],
    "Seuil",
    "La fédération internationale du diabète retient 80 cm en Europe.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+88 cm", "60 cm", "72 cm", "120 cm")))
C(Carte("v71-222-10", "222-01", "sante-publique", "Avant la maladie", "unique", 2,
    "Vacciner, ne pas fumer, bouger : quel est le but commun ?",
    ["Éviter la survenue de la maladie"],
    ["Prévention primaire", "Incidence diminuée"],
    "But",
    "La prévention secondaire agit, elle, sur une maladie déjà là.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Éviter la survenue de la maladie", "Dépister au stade précoce", "Limiter les séquelles", "Réinsérer le patient")))
C(Carte("v71-222-11", "222-02", "etiologies", "Infarctus à 38 ans", "unique", 1,
    "Coronaires bouchées avant 45 ans : quel facteur est presque constant ?",
    ["Tabac"],
    ["Modifiable", "Effet dès une cigarette par jour"],
    "Facteur",
    "Le bénéfice de l’arrêt est rapide.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Tabac", "Diabète de type 2", "Hypothyroïdie", "Hyperuricémie")))
C(Carte("v71-222-12", "222-02", "seuils", "Dix ans après l’homme", "unique", 2,
    "Risque cardiovasculaire féminin : quel seuil d’âge retient-on ?",
    ["60 ans"],
    ["Dix ans après l’homme", "Ménopause précoce à part"],
    "Âge",
    "Une ménopause précoce avance ce risque.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+60 ans", "50 ans", "40 ans", "75 ans")))
C(Carte("v71-222-13", "222-02", "seuils", "Encore un peu fumeur", "unique", 3,
    "Sevrage tabagique : combien d’années avant de ne plus compter ce facteur ?",
    ["3 ans"],
    ["Arrêt complet", "Risque coronarien qui baisse vite"],
    "Durée",
    "Le risque de cancer baisse plus lentement.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+3 ans", "3 mois", "10 ans", "20 ans")))
C(Carte("v71-222-14", "222-02", "seuils", "L’infarctus du père", "unique", 2,
    "Hérédité coronaire masculine : quel âge limite au premier degré ?",
    ["55 ans"],
    ["Mère : 65 ans", "Mort subite aussi"],
    "Âge",
    "Pour la mère ou la sœur, la limite est de 65 ans.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+55 ans", "45 ans", "75 ans", "80 ans")))
C(Carte("v71-222-15", "222-02", "sante-publique", "Peu de causes, beaucoup d’infarctus", "unique", 4,
    "INTERHEART : combien de facteurs modifiables ont été retenus ?",
    ["9"],
    ["52 pays", "90 % des infarctus"],
    "Nombre",
    "Tabac et rapport ApoB/ApoA1 arrivent en tête.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+9", "3", "15", "27")))
C(Carte("v71-222-16", "222-02", "seuils", "L’anniversaire qui compte", "unique", 2,
    "Risque cardiovasculaire masculin : à partir de quel anniversaire l’âge compte-t-il ?",
    ["50 ans"],
    ["Non modifiable", "Dix ans avant la femme"],
    "Âge",
    "Chez la femme, le seuil est de 60 ans.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+50 ans", "30 ans", "40 ans", "70 ans")))
C(Carte("v71-222-17", "222-02", "sante-publique", "Un frère, un AVC", "unique", 4,
    "Accident cérébral d’un frère : fait-il partie des hérédités à risque ?",
    ["Oui, avant 45 ans"],
    ["Premier degré", "Forme précoce"],
    "Hérédité",
    "L’infarctus d’un père compte, lui, avant 55 ans.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Oui, avant 45 ans", "Non, seul l’infarctus compte", "Oui, avant 75 ans", "Oui, quel que soit l’âge")))
C(Carte("v71-222-18", "222-03", "etiologies", "Ronfler abîme les artères", "unique", 2,
    "HTA résistante, somnolence et gros cou : quelle maladie nocturne ?",
    ["Apnées obstructives"],
    ["Polygraphie", "Obésité"],
    "Maladie",
    "La pression positive continue améliore surtout la somnolence.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+Apnées obstructives", "Narcolepsie", "Somnambulisme", "Insomnie d’endormissement")))
C(Carte("v71-222-19", "222-03", "seuils", "Le bon cholestérol trop bas", "unique", 4,
    "Homme au tour de taille de 104 cm : quel HDL compte pour le syndrome métabolique ?",
    ["< 0,40 g/L"],
    ["Seuil plus haut chez la femme", "Trois critères sur cinq"],
    "Seuil",
    "Le seuil est de 0,50 g/L chez la femme.",
    ("Collège national des enseignants de cardiologie · Référentiel", "https://www.sfcardio.fr"), saisie=unique("+< 0,40 g/L", "< 1,60 g/L", "< 1,30 g/L", "< 2 g/L")))
