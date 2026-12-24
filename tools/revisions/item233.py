"""Item 233 · Valvulopathies."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

ESC = ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395")
CNEC = ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr")

LOT = Lot(items=[233], theme={233: "cardio"}, icone={233: "heart"}, etiquette={233: "Valvulopathies"})
C = LOT.cartes.append

C(Carte("valv-def", "233-01", "maladies", "Définitions des valvulopathies", "match", 1,
    "Associe chaque valvulopathie à sa définition.",
    ["IM : reflux systolique VG vers OG ; RA : obstacle à l’éjection ; IA : reflux diastolique aorte vers VG"],
    ["Systole ou diastole", "Fuite ou obstacle"],
    "Définition",
    "Insuffisance mitrale : reflux de sang du ventricule gauche vers l’oreillette gauche en systole, par défaut de coaptation des feuillets mitraux. Rétrécissement aortique : obstacle à l’éjection ventriculaire gauche par réduction de la surface valvulaire aortique. Insuffisance aortique : reflux de sang de l’aorte vers le ventricule gauche en diastole.",
    CNEC, saisie=appariement(("Insuffisance mitrale", "Reflux systolique du VG vers l’OG"), ("Rétrécissement aortique", "Obstacle à l’éjection du VG"), ("Insuffisance aortique", "Reflux diastolique de l’aorte vers le VG"))))
C(Carte("valv-ra-seuils", "233-01", "seuils", "Rétrécissement aortique serré", "match", 2,
    "Associe chaque paramètre échographique à son seuil de RA serré.",
    ["Surface < 1 cm², gradient moyen > 40 mmHg, vitesse max > 4 m/s"],
    ["Bas débit", "Indexée 0,6 cm²/m²"],
    "Seuils",
    "Rétrécissement aortique serré : surface valvulaire inférieure à 1 cm² (ou 0,6 cm²/m² indexée), gradient moyen supérieur à 40 mmHg, vitesse maximale transvalvulaire supérieure à 4 m/s. En cas de bas débit, le gradient peut être faussement bas (échographie de stress à la dobutamine, score calcique au scanner).",
    ESC, saisie=appariement(("Surface valvulaire", "Moins de 1 cm²"), ("Gradient moyen", "Plus de 40 mmHg"), ("Vitesse maximale", "Plus de 4 m/s"))))
C(Carte("valv-physio", "233-02", "mecanismes", "Conséquences ventriculaires", "match", 2,
    "Associe chaque valvulopathie à sa conséquence sur le ventricule gauche.",
    ["RA : surcharge de pression, HVG concentrique ; IA : volume et pression, dilatation ; IM : volume, OG dilatée"],
    ["Adaptation puis décompensation", "FA dans l’IM"],
    "Surcharge",
    "Rétrécissement aortique : surcharge de pression, hypertrophie concentrique du VG, dysfonction diastolique, ischémie par réduction de la réserve coronaire, puis altération systolique. Insuffisance aortique : surcharge de volume et de pression, hypertrophie excentrique, dilatation du VG, pression artérielle différentielle élargie. Insuffisance mitrale : surcharge de volume du VG et de l’OG, dilatation de l’OG (fibrillation atriale), hypertension pulmonaire, puis dysfonction ventriculaire gauche.",
    CNEC, saisie=appariement(("Rétrécissement aortique", "Hypertrophie concentrique"), ("Insuffisance aortique", "Dilatation avec pression différentielle élargie"), ("Insuffisance mitrale", "Dilatation de l’oreillette gauche"))))
C(Carte("valv-etio", "233-03", "etiologies", "Étiologies des valvulopathies", "match", 2,
    "Associe chaque terrain à l’étiologie la plus probable.",
    ["RA du sujet âgé : dégénératif ; RA de 50 ans : bicuspidie ; IM : prolapsus ; IA aiguë : endocardite, dissection"],
    ["Rhumatisme articulaire aigu", "Marfan"],
    "Étiologie",
    "Rétrécissement aortique : dégénératif calcifié du sujet âgé (le plus fréquent), bicuspidie (sujet plus jeune), rhumatismal. Insuffisance mitrale primaire : dégénérative (prolapsus, maladie de Barlow, dégénérescence fibro-élastique), rhumatismale, endocardite ; secondaire : cardiopathie ischémique ou dilatée. Insuffisance aortique : dystrophique (maladie annulo-ectasiante, Marfan, bicuspidie), endocardite et dissection aortique (formes aiguës), rhumatismale, aortites (spondyloarthrite, syphilis).",
    CNEC, saisie=appariement(("Rétrécissement aortique à 82 ans", "Dégénératif calcifié"), ("Rétrécissement aortique à 50 ans", "Bicuspidie"), ("Insuffisance mitrale avec prolapsus", "Dégénérative"), ("Insuffisance aortique aiguë fébrile", "Endocardite infectieuse"))))
C(Carte("valv-im-secondaire", "233-03", "etiologies", "IM primaire ou secondaire", "sort", 3,
    "Insuffisance mitrale primaire ou secondaire ?",
    ["Primaire : lésion valvulaire ; secondaire : valve saine, VG dilaté ou ischémique"],
    ["Mécanisme", "Fonctionnelle"],
    "Valve",
    "IM primaire (organique) : atteinte de l’appareil valvulaire lui-même (prolapsus, rupture de cordage, rhumatisme, endocardite). IM secondaire (fonctionnelle) : valve anatomiquement normale, fuite liée à la dilatation ou à la dysfonction du ventricule gauche (cardiomyopathie dilatée, séquelle d’infarctus avec restriction des feuillets, dilatation annulaire).",
    ESC, saisie=tri("Primaire", "Secondaire", a=["Prolapsus de la valve mitrale", "Rupture de cordage", "Perforation par endocardite"], b=["Cardiomyopathie dilatée", "Séquelle d’infarctus inférieur", "Dilatation de l’anneau dans une FA"])))
C(Carte("valv-auscult", "233-04", "signes", "Auscultation des valvulopathies", "match", 1,
    "Associe chaque souffle à la valvulopathie.",
    ["RA : systolique éjectionnel aortique ; IM : holosystolique apexien ; IA : diastolique aspiratif"],
    ["Irradiation", "Position"],
    "Souffle",
    "Rétrécissement aortique : souffle mésosystolique éjectionnel, rude, râpeux, au foyer aortique, irradiant aux carotides, avec diminution ou abolition de B2 si serré. Insuffisance mitrale : souffle holosystolique apexien, en jet de vapeur, irradiant vers l’aisselle. Insuffisance aortique : souffle diastolique précoce, doux, humé, aspiratif, au bord gauche du sternum, mieux entendu assis penché en avant en expiration.",
    CNEC, saisie=appariement(("Souffle systolique râpeux irradiant aux carotides", "Rétrécissement aortique"), ("Souffle holosystolique apexien irradiant à l’aisselle", "Insuffisance mitrale"), ("Souffle diastolique doux au bord gauche du sternum", "Insuffisance aortique"))))
C(Carte("valv-ra-symptomes", "233-04", "signes", "Symptômes du rétrécissement aortique", "multi", 1,
    "Symptômes d’un rétrécissement aortique serré ?",
    ["Dyspnée, angor et syncope d’effort"],
    ["Pronostic péjoratif", "Indication opératoire"],
    "Effort",
    "Les symptômes du rétrécissement aortique serré surviennent à l’effort : dyspnée, angor (même à coronaires saines), syncope ou lipothymie. Leur apparition marque un tournant pronostique (mortalité élevée sans intervention) et constitue une indication opératoire. Un B2 aboli et un souffle tardif sont des signes de sévérité.",
    ESC, saisie=multiple("+Dyspnée d’effort", "+Angor d’effort", "+Syncope d’effort", "+Abolition de B2", "Pression artérielle différentielle élargie", "Souffle diastolique")))
C(Carte("valv-ia-signes", "233-04", "signes", "Signes de l’insuffisance aortique", "multi", 2,
    "Signes d’une insuffisance aortique volumineuse chronique ?",
    ["Pression diastolique basse, pouls bondissant, souffle diastolique, longtemps asymptomatique"],
    ["Divergence tensionnelle", "Danse des artères"],
    "Divergence",
    "L’insuffisance aortique chronique est longtemps bien tolérée. Signes : souffle diastolique doux et aspiratif, pression artérielle différentielle élargie avec pression diastolique basse, pouls bondissant, hyperpulsatilité artérielle (danse des artères), parfois roulement de Flint. Les symptômes (dyspnée) apparaissent tardivement, souvent avec une dysfonction du VG.",
    CNEC, saisie=multiple("+Pression diastolique basse", "+Pouls bondissant", "+Souffle diastolique aspiratif", "+Longue tolérance", "Abolition de B2", "Pouls paradoxal")))
C(Carte("valv-examens", "233-05", "imagerie", "ECG, radiographie et épreuve d’effort", "truefalse", 2,
    "Examens complémentaires non échographiques : vrai ou faux ?",
    ["ECG : HVG, FA ; épreuve d’effort utile si RA serré asymptomatique, contre-indiquée si symptomatique"],
    ["Démasquer les symptômes", "Radiographie"],
    "Effort",
    "ECG : hypertrophie ventriculaire gauche (RA, IA), hypertrophie atriale gauche et fibrillation atriale (IM), troubles conductifs (RA calcifié). Radiographie : cardiomégalie, signes de surcharge, calcifications, dilatation aortique. Épreuve d’effort : utile chez le patient porteur d’une valvulopathie sévère asymptomatique pour démasquer des symptômes ou une mauvaise adaptation tensionnelle ; contre-indiquée en cas de RA serré symptomatique.",
    ESC, saisie=vrai_faux("V L’ECG peut montrer une hypertrophie ventriculaire gauche | L’ECG est normal par définition", "V La fibrillation atriale est fréquente dans l’IM | La fibrillation atriale est exceptionnelle dans l’IM", "F L’épreuve d’effort est indiquée dans un RA serré symptomatique | L’épreuve d’effort est contre-indiquée dans un RA serré symptomatique", "V L’épreuve d’effort démasque des symptômes | L’épreuve d’effort ne démasque pas de symptômes")))
C(Carte("valv-echo", "233-06", "imagerie", "Place de l’échocardiographie", "multi", 1,
    "Apports de l’échocardiographie dans une valvulopathie ?",
    ["Diagnostic, mécanisme, étiologie, sévérité, retentissement VG, pressions pulmonaires"],
    ["Examen clé", "ETO"],
    "Échographie",
    "L’échocardiographie transthoracique est l’examen clé : diagnostic positif, mécanisme, étiologie, quantification de la sévérité (surfaces, gradients, volume régurgité, surface de l’orifice régurgitant), retentissement (dimensions et fraction d’éjection du VG, taille de l’OG), pression artérielle pulmonaire, autres valves et aorte. L’échographie transœsophagienne précise le mécanisme mitral, recherche une endocardite et guide les traitements percutanés.",
    ESC, saisie=multiple("+Quantifier la sévérité", "+Évaluer la fraction d’éjection", "+Préciser le mécanisme", "+Estimer la pression pulmonaire", "Doser le BNP", "Mesurer la calcémie")))
C(Carte("valv-complications", "233-07", "complications", "Complications des valvulopathies", "match", 2,
    "Associe chaque complication à la valvulopathie qui l’expose le plus.",
    ["RA : mort subite ; IM : fibrillation atriale ; toutes : insuffisance cardiaque et endocardite"],
    ["Endocardite", "OAP"],
    "Évolution",
    "Complications : insuffisance cardiaque, endocardite infectieuse (toutes), mort subite (RA serré symptomatique), fibrillation atriale et embolies (IM avec dilatation de l’OG), hypertension pulmonaire (IM), OAP brutal en cas d’IM aiguë (rupture de cordage ou de pilier) ou d’IA aiguë (endocardite, dissection), troubles conductifs (RA calcifié).",
    CNEC, saisie=appariement(("RA serré symptomatique", "Mort subite"), ("IM avec oreillette gauche dilatée", "Fibrillation atriale"), ("Rupture de cordage mitral", "OAP brutal"), ("Dissection aortique", "IA aiguë"))))
C(Carte("valv-chirurgie", "233-08", "prises-en-charge", "Principes chirurgicaux", "match", 2,
    "Associe chaque valvulopathie à la technique chirurgicale privilégiée.",
    ["RA : remplacement valvulaire ; IM primaire : plastie mitrale ; IA : remplacement ± aorte"],
    ["Mécanique : AVK à vie", "Bioprothèse : dégénérescence"],
    "Chirurgie",
    "Rétrécissement aortique : remplacement valvulaire aortique. Insuffisance mitrale primaire : plastie (réparation) mitrale privilégiée, sinon remplacement. Insuffisance aortique : remplacement valvulaire, associé au remplacement de l’aorte ascendante si dilatée (ou plastie dans certains cas). Prothèse mécanique : durable mais anticoagulation par AVK à vie ; bioprothèse : pas d’anticoagulation au long cours mais dégénérescence en 10 à 15 ans.",
    ESC, saisie=appariement(("Rétrécissement aortique", "Remplacement valvulaire"), ("Prolapsus mitral avec fuite sévère", "Plastie mitrale"), ("IA avec aorte ascendante dilatée", "Remplacement valve et aorte"))))
C(Carte("valv-protheses", "233-08", "medicaments", "Prothèse mécanique ou biologique", "sort", 2,
    "Caractéristique d’une prothèse mécanique ou d’une bioprothèse ?",
    ["Mécanique : durable, AVK à vie ; bioprothèse : sans anticoagulation au long cours, dégénère"],
    ["AOD contre-indiqués", "Âge"],
    "Prothèse",
    "Prothèse mécanique : longévité, mais anticoagulation par AVK à vie (les anticoagulants oraux directs sont contre-indiqués), risque hémorragique et thrombotique ; plutôt chez le sujet jeune. Bioprothèse : pas d’anticoagulation au long cours (antiagrégant ou AVK les premiers mois), mais dégénérescence en 10 à 15 ans ; plutôt chez le sujet âgé ou en cas de contre-indication aux AVK ou de désir de grossesse.",
    ESC, saisie=tri("Prothèse mécanique", "Bioprothèse", a=["AVK à vie", "Longévité", "AOD contre-indiqués"], b=["Dégénérescence en 10 à 15 ans", "Pas d’anticoagulation au long cours", "Sujet âgé"])))
C(Carte("valv-percutane", "233-09", "prises-en-charge", "Traitements percutanés", "match", 2,
    "Associe chaque technique percutanée à son principe.",
    ["TAVI : valve aortique implantée par voie fémorale ; réparation bord à bord : clip mitral"],
    ["Sans circulation extracorporelle", "Heart Team"],
    "Percutané",
    "TAVI : implantation percutanée d’une bioprothèse aortique, le plus souvent par voie fémorale, déployée dans la valve native calcifiée, sans sternotomie ni circulation extracorporelle. Réparation mitrale bord à bord percutanée : un clip, mis en place par voie veineuse fémorale et transseptale, rapproche les feuillets antérieur et postérieur pour réduire la fuite. Décision en Heart Team.",
    ESC, saisie=appariement(("TAVI", "Bioprothèse aortique par voie fémorale"), ("Réparation mitrale bord à bord", "Clip rapprochant les feuillets"), ("Valve-in-valve", "Valve implantée dans une bioprothèse dégénérée"))))
C(Carte("valv-indic-chir", "233-10", "prises-en-charge", "Indications opératoires", "multi", 2,
    "Indications d’intervention dans une valvulopathie sévère ?",
    ["Symptômes ; ou asymptomatique avec dysfonction ou dilatation du VG"],
    ["Retentissement ventriculaire", "Diamètre télésystolique"],
    "Indication",
    "RA serré : intervention si symptômes, ou asymptomatique avec FEVG inférieure à 50 %, épreuve d’effort anormale, RA très serré ou rapidement progressif. IM primaire sévère : chirurgie (plastie) si symptômes, ou asymptomatique avec FEVG inférieure ou égale à 60 %, diamètre télésystolique du VG d’au moins 40 mm, FA ou hypertension pulmonaire. IA sévère : si symptômes, FEVG inférieure ou égale à 50 %, diamètre télésystolique supérieur à 50 mm, ou dilatation de l’aorte ascendante d’au moins 55 mm.",
    ESC, saisie=multiple("+RA serré avec angor d’effort", "+IM sévère avec FEVG à 55 %", "+IA sévère avec FEVG à 45 %", "+IM sévère avec fibrillation atriale récente", "IM minime asymptomatique", "RA modéré découvert par hasard")))
C(Carte("valv-indic-tavi", "233-11", "prises-en-charge", "TAVI ou chirurgie", "sort", 3,
    "Rétrécissement aortique serré : TAVI ou remplacement chirurgical privilégié ?",
    ["TAVI : âgé ou à haut risque, voie fémorale possible ; chirurgie : jeune, faible risque, bicuspidie"],
    ["Décision collégiale", "Âge"],
    "Heart Team",
    "Le choix entre TAVI et chirurgie est fait par la Heart Team selon l’âge, le risque opératoire, l’anatomie et l’accès fémoral. TAVI privilégié chez le patient âgé ou à risque chirurgical élevé avec voie fémorale accessible ; chirurgie chez le patient plus jeune à faible risque, en cas de bicuspidie, d’anatomie défavorable ou de chirurgie cardiaque associée (pontages, autre valve). Réparation mitrale bord à bord percutanée : IM primaire sévère chez un patient inopérable ou à haut risque, ou IM secondaire sévère persistante malgré un traitement médical optimal.",
    ESC, saisie=tri("TAVI privilégié", "Chirurgie privilégiée", a=["Patient de 86 ans fragile", "Haut risque chirurgical, voie fémorale accessible"], b=["Patient de 58 ans à faible risque", "Bicuspidie du sujet jeune", "Pontages coronaires associés"])))
C(Carte("valv-ia-medical", "233-12", "medicaments", "Traitement médical de l’IA", "multi", 3,
    "Traitement médical d’une insuffisance aortique ?",
    ["Vasodilatateurs si HTA ou inopérable, bêtabloquant ou sartan si Marfan, hygiène bucco-dentaire, surveillance"],
    ["Ne remplace pas la chirurgie", "Endocardite"],
    "Médical",
    "Le traitement médical de l’IA ne retarde pas la chirurgie quand elle est indiquée. Il comporte : traitement de l’HTA par vasodilatateurs (IEC, sartans, dihydropyridines), traitement de l’insuffisance cardiaque chez le patient inopérable, bêtabloquant ou sartan dans le syndrome de Marfan pour freiner la dilatation aortique, prévention de l’endocardite (hygiène bucco-dentaire, antibioprophylaxie seulement pour les porteurs de prothèse ou antécédent d’endocardite), surveillance échographique régulière.",
    ESC, saisie=multiple("+Vasodilatateurs si HTA", "+Bêtabloquant ou sartan dans le Marfan", "+Hygiène bucco-dentaire", "+Surveillance échographique", "Antibioprophylaxie avant soin dentaire sans prothèse", "Diurétiques au long cours systématiques")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "valv-def": "edn-233-01-v58",
    "valv-etio": "edn-233-03-v58",
    "valv-physio": "lot-233-02",
    "valv-auscult": "lot-233-04",
    "valv-examens": "lot-233-05",
    "valv-echo": "lot-233-06",
    "valv-percutane": "lot-233-09"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("valv-v-echo", "233-06", "imagerie", "Échocardiographie des valvulopathies", "single", 5,
    "Souffle systolique éjectionnel chez un sujet âgé : examen de référence ?",
    ["Échocardiographie transthoracique"],
    ["Doppler", "Gradient", "Surface"],
    "Examen clé",
    "L’échocardiographie transthoracique est l’examen clé des valvulopathies : diagnostic, mécanisme, étiologie, sévérité (surface, gradient, vitesse pour le rétrécissement aortique ; volume régurgité pour les fuites), retentissement sur le VG (FEVG, diamètres) et pressions pulmonaires. ETO si doute ou avant chirurgie.",
    ESC, saisie=unique("+Échocardiographie transthoracique", "Coroscanner avec calcul du score calcique", "Épreuve d’effort sur tapis roulant", "IRM cardiaque avec injection de gadolinium")))
C(Carte("valv-w-eco1", "233-06", "imagerie", "Échocardiographie des valvulopathies", "single", 6,
    "Rétrécissement aortique serré : surface valvulaire seuil à l’échocardiographie ?",
    ["< 1 cm²"],
    ["Gradient moyen", "Vitesse maximale", "Doppler"],
    "Critère de sévérité",
    "RA serré : surface < 1 cm² (< 0,6 cm²/m²), gradient moyen ≥ 40 mmHg, vitesse maximale ≥ 4 m/s. L’ETT est l’examen clé du diagnostic, de la sévérité et du retentissement (FEVG).",
    ESC, saisie=unique("+< 1 cm²", "< 2 cm²", "< 3 cm² au repos", "< 0,2 cm² indexée à la surface corporelle")))
C(Carte("valv-w-eco2", "233-06", "imagerie", "Échocardiographie des valvulopathies", "single", 6,
    "IM : examen précisant le mécanisme quand l’ETT est insuffisante ?",
    ["Échographie transœsophagienne"],
    ["Prolapsus", "Feuillets", "Plastie"],
    "Voie d’abord",
    "Échographie transœsophagienne (ETO) : analyse fine de l’appareil mitral avant plastie (prolapsus, rupture de cordage), recherche d’endocardite, de thrombus.",
    ESC, saisie=unique("+Échographie transœsophagienne", "Coronarographie", "Scintigraphie myocardique", "Holter ECG")))
C(Carte("valv-w-etio1", "233-03", "etiologies", "Étiologies des valvulopathies", "single", 6,
    "Rétrécissement aortique du sujet de plus de 70 ans : étiologie principale ?",
    ["Dégénérative calcifiante"],
    ["Âge", "Calcifications", "Maladie de Mönckeberg"],
    "Cause la plus fréquente",
    "RA : dégénératif calcifié (sujet âgé, première cause en Europe), bicuspidie (sujet plus jeune), rhumatismal (rare en France, associé à une atteinte mitrale).",
    CNEC, saisie=unique("+Dégénérative calcifiante", "Rhumatismale post-streptococcique", "Endocarditique", "Congénitale par bicuspidie chez l’enfant")))
C(Carte("valv-w-etio2", "233-03", "etiologies", "Étiologies des valvulopathies", "single", 6,
    "Insuffisance aortique avec dilatation de l’aorte ascendante chez un homme grand : cause ?",
    ["Syndrome de Marfan"],
    ["Morphotype", "Ectasie annulo-aortique", "Fibrilline"],
    "Cause génétique",
    "Causes d’IA : dystrophique (Marfan, ectasie annulo-aortique), bicuspidie, endocardite, rhumatismale, dissection aortique (IA aiguë), aortites (Takayasu, syphilis, spondyloarthrite).",
    CNEC, saisie=unique("+Syndrome de Marfan", "Rhumatisme articulaire aigu", "Cardiopathie ischémique", "Rétrécissement mitral d’origine rhumatismale")))
C(Carte("valv-w-def", "233-01", "maladies", "Définition des valvulopathies", "single", 6,
    "Insuffisance aortique : définition ?",
    ["Reflux diastolique vers le ventricule gauche"],
    ["Fuite", "Diastole", "Surcharge volumétrique"],
    "Sens du flux",
    "IA : fuite diastolique de l’aorte vers le VG (surcharge de volume). IM : fuite systolique du VG vers l’OG. RA : obstacle à l’éjection systolique du VG.",
    CNEC, saisie=unique("+Reflux diastolique vers le ventricule gauche", "Reflux systolique vers l’oreillette gauche", "Obstacle à l’éjection systolique", "Obstacle au remplissage du VG")))
C(Carte("valv-w-perc", "233-09", "prises-en-charge", "Traitements percutanés des valvulopathies", "single", 6,
    "Traitement percutané d’une IM : principe ?",
    ["Clip bord à bord des feuillets"],
    ["MitraClip", "Alfieri", "Voie transseptale"],
    "Plastie mitrale percutanée",
    "IM : réparation bord à bord percutanée (MitraClip) par voie veineuse transseptale, sur le principe de la plastie d’Alfieri. RA : TAVI (bioprothèse implantée par voie transfémorale).",
    ESC, saisie=unique("+Clip bord à bord des feuillets", "Dilatation percutanée au ballon", "Prothèse mécanique implantée", "Remplacement valvulaire sous circulation extracorporelle")))
C(Carte("valv-w-chir", "233-10", "prises-en-charge", "Indications chirurgicales des valvulopathies", "single", 6,
    "RA serré asymptomatique : indication d’intervention ?",
    ["FEVG < 50 %"],
    ["Dysfonction", "Ventricule gauche", "Échographie"],
    "Retentissement",
    "RA serré : intervention si symptômes ; si asymptomatique : FEVG < 50 %, épreuve d’effort anormale, RA très sévère (Vmax ≥ 5 m/s), ou chirurgie cardiaque associée.",
    ESC, saisie=unique("+FEVG < 50 %", "Souffle intense 4/6", "Âge > 65 ans", "Fibrillation atriale paroxystique isolée bien tolérée")))
C(Carte("valv-w-tavi", "233-11", "prises-en-charge", "Indications du traitement percutané", "single", 6,
    "RA serré symptomatique : profil orientant vers le TAVI plutôt que la chirurgie ?",
    ["Âge élevé ou haut risque"],
    ["Heart Team", "Voie fémorale", "Comorbidités"],
    "Critère de choix",
    "ESC 2021 : TAVI préféré si âge ≥ 75 ans ou risque chirurgical élevé et voie transfémorale possible ; les recommandations ESC/EACTS 2025 abaissent ce seuil à 70 ans. Chirurgie chez le sujet plus jeune à faible risque. Décision par la Heart Team.",
    ESC, saisie=unique("+Âge élevé ou haut risque", "Âge < 65 ans", "Bicuspidie du sujet jeune", "Pontage coronaire associé nécessaire au même temps")))
C(Carte("valv-w-trt", "233-12", "medicaments", "Traitement médical de l’IA", "single", 6,
    "IA chronique symptomatique non opérable : classe médicamenteuse recommandée ?",
    ["IEC ou ARA2"],
    ["Vasodilatateur", "Post-charge", "Pression artérielle"],
    "Réduction de la post-charge",
    "IA : traitement médical (IEC/ARA2, ou dihydropyridine) si HTA ou contre-indication à la chirurgie ; bêtabloquant et losartan dans le Marfan pour freiner la dilatation aortique ; prévention de l’endocardite.",
    ESC, saisie=unique("+IEC ou ARA2", "Digoxine", "Dérivés nitrés", "Antiarythmique de classe I en continu")))
C(Carte("valv-w-aus1", "233-04", "signes", "Auscultation des valvulopathies", "single", 6,
    "Souffle holosystolique apexien irradiant vers l’aisselle : valvulopathie ?",
    ["Insuffisance mitrale"],
    ["Apex", "Aisselle", "En jet de vapeur"],
    "Foyer mitral",
    "IM : souffle holosystolique apexien en jet de vapeur irradiant à l’aisselle. RA : souffle mésosystolique éjectionnel au foyer aortique irradiant aux carotides. IA : souffle diastolique au bord gauche du sternum.",
    CNEC, saisie=unique("+Insuffisance mitrale", "Rétrécissement aortique", "Insuffisance aortique", "Communication interauriculaire de type ostium secundum")))
C(Carte("valv-w-aus2", "233-04", "signes", "Auscultation des valvulopathies", "single", 6,
    "RA serré : signe auscultatoire de sévérité ?",
    ["Abolition du B2"],
    ["Bruit du cœur", "Foyer aortique", "Calcifications"],
    "Bruit diastolique",
    "RA serré : souffle mésosystolique tardif et rude, abolition de B2 (valve calcifiée, immobile). Symptômes : dyspnée d’effort, angor, syncope d’effort.",
    CNEC, saisie=unique("+Abolition du B2", "Éclat de B2", "Roulement diastolique", "Claquement d’ouverture mitrale suivi d’un roulement")))
C(Carte("valv-w-ecg", "233-05", "imagerie", "Examens non échographiques des valvulopathies", "single", 6,
    "RA serré asymptomatique : intérêt de l’épreuve d’effort ?",
    ["Démasquer des symptômes"],
    ["Asymptomatique", "Effort", "Indication opératoire"],
    "Indication",
    "Épreuve d’effort dans les valvulopathies sévères asymptomatiques : révéler des symptômes, une chute tensionnelle, une arythmie, orientant vers la chirurgie. Contre-indiquée dans le RA serré symptomatique.",
    ESC, saisie=unique("+Démasquer des symptômes", "Mesurer la surface valvulaire", "Diagnostiquer une bicuspidie", "Remplacer l’échocardiographie annuelle")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("valv-x-ra1", "233-06", "seuils", "Rétrécissement aortique serré", "truefalse", 5,
    "Critères échographiques du rétrécissement aortique serré : vrai ou faux ?",
    ["Vrai"],
    ["Vitesse", "Gradient", "Surface"],
    "Sévérité",
    "RA serré : surface < 1 cm² (< 0,6 cm²/m²), gradient moyen ≥ 40 mmHg, vitesse maximale ≥ 4 m/s.",
    ESC, saisie=vrai_faux("V Gradient moyen ≥ 40 mmHg | Gradient moyen ≥ 20 mmHg",
                         "V Vitesse maximale ≥ 4 m/s | Vitesse maximale ≥ 2 m/s",
                         "V Surface indexée < 0,6 cm²/m² | Surface indexée < 1,5 cm²/m²")))
C(Carte("valv-x-ra2", "233-06", "seuils", "Vitesse transaortique", "range", 5,
    "Vitesse maximale transaortique du rétrécissement aortique serré (m/s) ?",
    ["4"],
    ["Doppler", "Gradient", "Surface"],
    "Seuil",
    "RA serré : vitesse maximale ≥ 4 m/s, gradient moyen ≥ 40 mmHg, surface < 1 cm².",
    ESC, saisie=curseur("Vitesse (m/s)", 4, 1, 6, 0.5, "m/s")))
C(Carte("valv-x-ra3", "233-06", "seuils", "Gradient aortique", "range", 5,
    "Gradient moyen du rétrécissement aortique serré (mmHg) ?",
    ["40"],
    ["Doppler", "Vitesse", "Surface"],
    "Seuil",
    "RA serré : gradient moyen ≥ 40 mmHg, vitesse maximale ≥ 4 m/s, surface < 1 cm² (< 0,6 cm²/m²).",
    ESC, saisie=curseur("Gradient moyen (mmHg)", 40, 10, 80, 5, "mmHg")))
C(Carte("valv-x-fu", "233-06", "imagerie", "Quantification des fuites", "multi", 5,
    "Fuite valvulaire : paramètres échographiques de sévérité ?",
    ["Surface de l’orifice régurgitant", "Volume régurgité", "Dimensions du ventricule gauche"],
    ["PISA", "Quantification", "Retentissement"],
    "Fuite",
    "Quantification d’une fuite (IM, IA) : surface de l’orifice régurgitant (PISA), volume régurgité, et retentissement (dimensions et fraction d’éjection du VG, pression pulmonaire).",
    ESC, saisie=multiple("+Surface de l’orifice régurgitant", "+Volume régurgité", "+Dimensions du ventricule gauche", "Surface valvulaire aortique", "Épaisseur du péricarde")))
C(Carte("valv-x-ett", "233-06", "imagerie", "Échographie transœsophagienne", "multi", 5,
    "Valvulopathie : indications de l’échographie transœsophagienne ?",
    ["Recherche d’endocardite", "Analyse mitrale avant plastie", "Guidage des traitements percutanés"],
    ["Œsophage", "Sonde", "Végétation"],
    "Imagerie fine",
    "L’ETO précise le mécanisme (prolapsus, rupture de cordage), permet une analyse fine de l’appareil mitral avant plastie, recherche une endocardite et guide les traitements percutanés.",
    ESC, saisie=multiple("+Recherche d’endocardite", "+Analyse mitrale avant plastie", "+Guidage des traitements percutanés", "Dépistage de l’HTA", "Suivi annuel d’un souffle innocent")))
C(Carte("valv-x-im", "233-06", "imagerie", "Mécanisme de l’IM", "single", 6,
    "IM aiguë, feuillet mitral flottant à l’échographie : mécanisme ?",
    ["Rupture de cordage"],
    ["Prolapsus", "Valve", "Aigu"],
    "Mécanisme",
    "L’échographie précise le mécanisme de la fuite mitrale : prolapsus, rupture de cordage (feuillet flottant), restriction ischémique, endocardite.",
    ESC, saisie=unique("+Rupture de cordage", "Calcification annulaire", "Dilatation de l’aorte ascendante", "Péricardite constrictive chronique")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("valv-y-au1", "233-04", "signes", "Souffle d’IA", "single", 5,
    "Insuffisance aortique : position pour mieux entendre le souffle ?",
    ["Assis penché en avant, en expiration"],
    ["Diastole", "Bord sternal", "Respiration"],
    "Auscultation",
    "Le souffle d’insuffisance aortique, diastolique, doux, aspiratif, au bord gauche du sternum, s’entend mieux patient assis penché en avant, en expiration.",
    CNEC, saisie=unique("+Assis penché en avant, en expiration", "Décubitus latéral gauche", "Debout après un effort prolongé", "Couché à plat en apnée inspiratoire")))
C(Carte("valv-y-au2", "233-04", "signes", "Symptômes du RA", "truefalse", 5,
    "Rétrécissement aortique serré symptomatique : vrai ou faux ?",
    ["Vrai"],
    ["Tournant", "Coronaires", "Chirurgie"],
    "Pronostic",
    "L’apparition de symptômes (dyspnée, angor même à coronaires saines, syncope d’effort) marque un tournant pronostique avec une mortalité élevée sans intervention et constitue une indication de remplacement valvulaire.",
    ESC, saisie=vrai_faux("V L’angor peut survenir à coronaires saines | L’angor exige une sténose coronaire",
                          "V La mortalité est élevée sans intervention | Le pronostic est bon sans intervention",
                          "V Les symptômes indiquent un remplacement valvulaire | Les symptômes indiquent une simple surveillance")))
C(Carte("valv-y-au3", "233-04", "signes", "Signes périphériques d’IA", "multi", 5,
    "Insuffisance aortique volumineuse : signes périphériques ?",
    ["Hyperpulsatilité artérielle", "Danse des artères", "Pression différentielle élargie"],
    ["Pouls", "Cou", "Diastolique basse"],
    "Signes périphériques",
    "L’IA volumineuse chronique donne une hyperpulsatilité artérielle (pouls bondissant, danse des artères du cou) et une pression artérielle diastolique basse avec pression différentielle élargie.",
    CNEC, saisie=multiple("+Hyperpulsatilité artérielle", "+Danse des artères", "+Pression différentielle élargie", "Pouls paradoxal", "Turgescence jugulaire isolée")))
C(Carte("valv-y-au4", "233-04", "signes", "Sévérité du RA", "multi", 6,
    "Rétrécissement aortique : signes auscultatoires de sévérité ?",
    ["Abolition du B2", "Souffle à maximum tardif"],
    ["Fermeture", "Pic", "Serré"],
    "Sévérité",
    "Une abolition du B2 (fermeture aortique) et un souffle à maximum mésotélésystolique tardif sont des signes de sévérité ; l’intensité du souffle n’est pas corrélée à la sévérité.",
    ESC, saisie=multiple("+Abolition du B2", "+Souffle à maximum tardif", "Souffle très intense, frémissant", "Clic protosystolique", "Roulement diastolique apexien")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("valv-z-et1", "233-03", "etiologies", "IM primaire", "multi", 5,
    "Causes d’insuffisance mitrale primaire ?",
    ["Dégénérescence myxoïde", "Endocardite", "Rhumatisme articulaire aigu"],
    ["Prolapsus", "Infection", "Streptocoque"],
    "Primaire",
    "IM primaire (atteinte de l’appareil valvulaire lui-même) : dégénérative (maladie de Barlow myxoïde, dégénérescence fibro-élastique), endocardite, rhumatisme articulaire aigu, rupture de cordage. IM secondaire : valve anatomiquement normale, fuite liée à la dilatation ou à la dysfonction du ventricule gauche.",
    ESC, saisie=multiple("+Dégénérescence myxoïde", "+Endocardite infectieuse", "+Rhumatisme articulaire aigu", "Cardiomyopathie dilatée", "Infarctus avec dilatation du VG")))
C(Carte("valv-z-et2", "233-03", "etiologies", "Causes d’IA", "match", 5,
    "Associez le contexte à la cause d’insuffisance aortique.",
    ["Dilatation de l’anneau : maladie annulo-ectasiante", "Fièvre et souffle nouveau : endocardite", "Douleur thoracique brutale : dissection"],
    ["Racine", "Infection", "Aorte"],
    "Étiologies",
    "Causes d’IA : maladie annulo-ectasiante (Marfan), bicuspidie, dégénérative, endocardite, dissection aortique (IA aiguë), rhumatisme articulaire aigu.",
    CNEC, saisie=appariement(("Racine aortique dilatée, homme grand", "Maladie annulo-ectasiante"), ("Fièvre et souffle diastolique nouveau", "Endocardite infectieuse"), ("Douleur thoracique déchirante", "Dissection aortique"))))

# --- couverture 2026-12 (vague 5) ---
C(Carte("valv-s-def1", "233-01", "maladies", "Insuffisance mitrale", "single", 5,
    "Insuffisance mitrale : mécanisme du reflux ?",
    ["Défaut de coaptation mitrale"],
    ["Systole", "Feuillets", "Oreillette"],
    "Définition",
    "Insuffisance mitrale : reflux systolique du VG vers l’OG par défaut de coaptation des feuillets mitraux ; RA : obstacle à l’éjection VG (serré si surface < 1 cm² ou 0,6 cm²/m² indexée, gradient moyen > 40 mmHg, Vmax > 4 m/s ; gradient faussement bas si FE basse) ; IA : reflux diastolique de l’aorte vers le VG.",
    ESC, saisie=unique("+Défaut de coaptation mitrale", "Obstacle à l’éjection ventriculaire", "Reflux diastolique de l’aorte vers le VG", "Sténose mitrale")))
C(Carte("valv-s-def2", "233-01", "imagerie", "RA bas débit", "single", 6,
    "RA serré avec FE altérée : piège du gradient ?",
    ["Gradient faussement bas"],
    ["Débit", "Dobutamine", "Surface"],
    "Seuils",
    "En cas de FE altérée (bas débit), le gradient transvalvulaire peut être faussement bas malgré un RA serré : échographie de stress à la dobutamine ou score calcique.",
    ESC, saisie=unique("+Gradient faussement bas", "Surface surestimée", "Vitesse majorée", "Pas de piège")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("valv-h-ia1", "233-12", "medicaments", "IA : place du traitement médical", "truefalse", 5,
    "Traitement médical de l’insuffisance aortique : vrai ou faux ?",
    ["Ne retarde pas la chirurgie indiquée"],
    ["Marfan", "Prothèse"],
    "Traitement",
    "Traitement médical : vasodilatateurs (IEC, ARA2) si HTA ou IA symptomatique inopérable, bêtabloquant ou sartan dans le Marfan ; il ne retarde pas la chirurgie quand elle est indiquée. Hygiène bucco-dentaire ; antibioprophylaxie seulement pour les porteurs de prothèse ou antécédent d’endocardite.",
    ESC, saisie=vrai_faux("V Le Marfan justifie un bêtabloquant ou un sartan | Le Marfan contre-indique les bêtabloquants",
                          "V Une hygiène bucco-dentaire est recommandée | L’hygiène bucco-dentaire n’a pas d’intérêt",
                          "F Une IA native justifie une antibioprophylaxie dentaire | Une IA native sans antécédent ne justifie pas d’antibioprophylaxie")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("valv-g-tav1", "233-09", "methodologie", "TAVI : principe", "truefalse", 5,
    "TAVI : vrai ou faux ?",
    ["Sans sternotomie ni CEC"],
    ["Fémoral", "Valve native"],
    "Percutané",
    "TAVI : bioprothèse aortique montée sur stent, déployée dans la valve native calcifiée, le plus souvent par voie fémorale, sans sternotomie ni circulation extracorporelle. Réparation mitrale percutanée bord à bord (clip) pour IM sévère chez les patients à haut risque chirurgical.",
    ESC, saisie=vrai_faux("V La voie fémorale est la plus utilisée | La voie fémorale est exceptionnelle",
                          "V La prothèse est déployée dans la valve native | La valve native est retirée avant la prothèse",
                          "F Une circulation extracorporelle est nécessaire | Aucune circulation extracorporelle n’est nécessaire")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("valv-d-chir1", "233-08", "prises-en-charge", "Prothèse mécanique", "single", 4,
    "Prothèse valvulaire mécanique : anticoagulant ?",
    ["AVK"],
    ["INR", "AOD contre-indiqués"],
    "Molécule",
    "Chirurgie valvulaire : réparation mitrale si possible ; remplacement par prothèse mécanique (durable, plutôt chez le sujet jeune, AVK à vie : les anticoagulants oraux directs sont contre-indiqués) ou biologique (dégénère, AVK les premiers mois, préférée chez le sujet âgé, en cas de risque hémorragique ou de désir de grossesse). RA : RVA chirurgical ou TAVI.",
    ESC, saisie=unique("+AVK", "Apixaban", "Rivaroxaban", "Aspirine à faible dose")))
C(Carte("valv-d-chir2", "233-08", "prises-en-charge", "Bioprothèse", "multi", 5,
    "Situations faisant préférer une bioprothèse ?",
    ["Sujet âgé, risque hémorragique, désir de grossesse"],
    ["AVK", "Dégénérescence"],
    "Choix",
    "Bioprothèse : pas d’AVK au long cours ; préférée chez le sujet âgé, si risque hémorragique ou désir de grossesse.",
    ESC, saisie=multiple("+Sujet âgé", "+Risque hémorragique élevé", "+Désir de grossesse", "Patient de 30 ans sans projet", "Bonne observance des AVK")))
C(Carte("valv-d-chir3", "233-08", "prises-en-charge", "IM dégénérative", "single", 5,
    "Insuffisance mitrale dégénérative opérée : technique privilégiée ?",
    ["Réparation valvulaire"],
    ["Plastie", "Conservation"],
    "Technique",
    "La plastie mitrale (réparation) est préférée au remplacement quand elle est faisable.",
    ESC, saisie=unique("+Réparation valvulaire", "Prothèse mécanique", "Bioprothèse", "TAVI")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("valv-n-per1", "233-11", "prises-en-charge", "Traitement percutané de l’IM", "single", 5,
    "IM primaire sévère, patient inopérable : option ?",
    ["Bord à bord percutané"],
    ["Mitrale", "Clip"],
    "Option",
    "Réparation mitrale bord à bord percutanée : IM primaire sévère chez un patient inopérable ou à haut risque, ou IM secondaire sévère persistante malgré un traitement médical optimal. RA : TAVI préféré au-delà de 75 ans (ESC 2021), seuil abaissé à 70 ans par les recommandations ESC/EACTS 2025 ; décision par la Heart Team.",
    ESC, saisie=unique("+Bord à bord percutané", "Remplacement mitral chirurgical", "Valvuloplastie au ballon", "Abstention et diurétiques")))
C(Carte("valv-n-per2", "233-11", "seuils", "Âge et TAVI", "single", 5,
    "ESC/EACTS 2025 : âge à partir duquel le TAVI est préféré ?",
    ["70 ans"],
    ["Heart Team", "Bioprothèse"],
    "Seuil",
    "Les recommandations ESC/EACTS 2025 abaissent de 75 à 70 ans l’âge à partir duquel le TAVI est préféré à la chirurgie, selon l’anatomie et l’avis de la Heart Team.",
    ESC, saisie=unique("+70 ans", "60 ans", "85 ans", "90 ans")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("valv-m-cpl1", "233-07", "complications", "Complications des valvulopathies", "match", 5,
    "Associer valvulopathie et complication typique",
    ["Associer"],
    ["Évolution", "Pronostic"],
    "Complications",
    "IM avec dilatation de l’OG : fibrillation atriale et embolies ; RA calcifié : troubles conductifs et mort subite ; IA : dilatation ventriculaire gauche puis insuffisance cardiaque ; valvulopathie mitrale évoluée : hypertension pulmonaire. Toutes : endocardite.",
    CNEC, saisie=appariement(("IM avec OG dilatée", "Fibrillation atriale"), ("RA calcifié", "Bloc auriculoventriculaire"), ("IA volumineuse", "Dilatation du VG"), ("RM serré", "Hypertension pulmonaire"))))

# --- couverture 2026-12 (vague 16) ---
C(Carte("valv-r-ex1", "233-05", "imagerie", "Valvulopathies : examens simples", "match", 5,
    "Associer examen et apport dans les valvulopathies",
    ["Associer"],
    ["Asymptomatique", "Effort"],
    "Examens",
    "ECG : HVG, troubles conductifs (RA calcifié), FA ; radiographie : cardiomégalie, dilatation aortique, surcharge ; épreuve d’effort dans un RA serré asymptomatique : symptômes, mauvaise adaptation ou chute tensionnelle orientant vers la chirurgie.",
    ESC, saisie=appariement(("Épreuve d’effort", "Démasquer les symptômes"), ("ECG", "Troubles conductifs"), ("Radiographie", "Dilatation aortique"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("valv-i-phy1", "233-02", "mecanismes", "Valvulopathies : conséquences", "match", 5,
    "Valvulopathie et conséquence : appariez.",
    ["Appariement"],
    ["Surcharge", "Ventricule"],
    "Mécanismes",
    "RA : surcharge de pression, hypertrophie concentrique, dysfonction diastolique, ischémie par réduction de la réserve coronaire, puis altération systolique. IA : surcharge de volume et de pression, dilatation et hypertrophie excentrique. IM : surcharge de volume, dilatation de l’OG, fibrillation atriale, hypertension pulmonaire.",
    ESC, saisie=appariement(("Rétrécissement aortique", "Hypertrophie concentrique"), ("Insuffisance aortique", "Dilatation du VG"), ("Insuffisance mitrale", "Dilatation de l’oreillette gauche"))))
C(Carte("valv-i-phy2", "233-02", "mecanismes", "RA : angor", "unique", 5,
    "Rétrécissement aortique serré à coronaires saines : cause de l’angor ?",
    ["Réduction de la réserve coronaire"],
    ["Hypertrophie", "Effort"],
    "Ischémie",
    "Dans le RA, l’hypertrophie concentrique augmente la consommation d’O2 et la pression intramyocardique, ce qui réduit la réserve coronaire : angor d’effort même sans sténose coronaire.",
    ESC, saisie=unique("+Réduction de la réserve coronaire", "Spasme coronaire de type Prinzmetal", "Embolie coronaire", "Anémie associée")))
C(Carte("valv-i-phy3", "233-02", "complications", "IM : complications", "multiple", 4,
    "Insuffisance mitrale chronique : conséquences ?",
    ["Dilatation de l’oreillette gauche", "Fibrillation atriale", "Hypertension pulmonaire", "Dysfonction ventriculaire gauche"],
    ["Volume", "Régurgitation"],
    "IM",
    "IM chronique : surcharge de volume, dilatation de l’OG et du VG, fibrillation atriale, hypertension pulmonaire, puis altération de la fonction systolique (FEVG ≤ 60 % ou DTSVG ≥ 40 mm : seuils d’intervention).",
    ESC, saisie=multiple("+Dilatation de l’oreillette gauche", "+Fibrillation atriale", "+Hypertension pulmonaire", "+Dysfonction ventriculaire gauche", "Hypertrophie concentrique pure", "Bradycardie sinusale")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("valv-r2-chi1", "233-10", "prises-en-charge", "Valvulopathies : chirurgie", "match", 4,
    "Associer chaque seuil à la valvulopathie où il indique la chirurgie.",
    ["Appariement"],
    ["Valve", "Échographie"],
    "Indications",
    "Asymptomatique : IM sévère primitive si FEVG ≤ 60 % ou diamètre télésystolique ≥ 40 mm ; IA sévère si FEVG ≤ 50 % ou diamètre télésystolique > 50 mm ; RA serré si FEVG < 50 %, épreuve d’effort anormale ou RA très serré rapidement progressif. Les symptômes indiquent toujours l’intervention dans une fuite ou sténose sévère.",
    ESC, saisie=appariement(("Télésystolique ≥ 40 mm", "Insuffisance mitrale"), ("Télésystolique > 50 mm", "Insuffisance aortique"), ("Effort anormal", "Rétrécissement aortique"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("valv-u2-pro1", "233-08", "prises-en-charge", "Prothèse mécanique ou biologique", "match", 3,
    "Associer chaque prothèse valvulaire à ses caractéristiques.",
    ["Appariement"],
    ["Valve", "Chirurgie"],
    "Choix",
    "Prothèse mécanique : durable, plutôt chez le sujet jeune, risque thrombotique, AVK à vie (les anticoagulants oraux directs sont contre-indiqués). Bioprothèse : dégénère avec le temps, sujet plus âgé, AVK les premiers mois puis antiagrégant. Dans l’IM primaire, la plastie mitrale est préférée au remplacement quand elle est faisable.",
    ESC, saisie=appariement(("Prothèse mécanique", "AVK à vie"), ("Bioprothèse", "Dégénérescence avec le temps"), ("Plastie mitrale", "Préférée si faisable"))))
C(Carte("valv-u2-perc1", "233-09", "prises-en-charge", "Traitements percutanés valvulaires", "match", 3,
    "Associer chaque traitement percutané à son principe.",
    ["Appariement"],
    ["Cathéter", "Heart Team"],
    "Percutané",
    "TAVI : bioprothèse aortique implantée par voie fémorale dans le RA serré. Réparation mitrale bord à bord (MitraClip) : par voie veineuse transseptale, sur le principe de la plastie d’Alfieri, clip rapprochant les feuillets antérieur et postérieur pour réduire la fuite, pour IM sévère chez les patients à haut risque chirurgical. Décision en Heart Team.",
    ESC, saisie=appariement(("TAVI", "Rétrécissement aortique"), ("MitraClip", "Insuffisance mitrale"), ("Voie transseptale", "Accès à l’oreillette gauche"))))

# --- couverture 2026-12 (vague 33) ---
C(Carte("valv-a3-ra1", "233-01", "imagerie", "RA bas débit : échographie de stress", "unique", 3,
    "RA à bas gradient avec FE altérée : examen de confirmation ?",
    ["Échographie de stress à la dobutamine"],
    ["Valve", "Gradient"],
    "Examen",
    "RA serré : surface < 1 cm² ou 0,6 cm²/m² indexée, gradient moyen > 40 mmHg, Vmax > 4 m/s. FE altérée : gradient faussement bas, échographie de stress à la dobutamine ; FE préservée à bas débit : score calcique au scanner. IM et IA : surcharge de volume.",
    ESC, saisie=unique("+Échographie de stress à la dobutamine", "Épreuve d’effort sur tapis", "Scintigraphie myocardique au thallium", "Holter ECG des 24 heures")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("valv-c3-mec1", "233-06", "imagerie", "IM : mécanismes à l’écho", "match", 3,
    "Mécanisme d’insuffisance mitrale et aspect échographique : appariez.",
    ["Appariement"],
    ["Mitrale", "Échographie"],
    "Mécanismes",
    "L’échocardiographie précise le mécanisme de l’IM : prolapsus ou feuillet flottant (rupture de cordage, dystrophie), restriction ischémique ou fonctionnelle (dilatation du VG), rétraction rhumatismale ; ETO avant chirurgie ou si l’ETT est insuffisante ; elle quantifie la sévérité (SOR, volume régurgité) et le retentissement (FEVG, PAPs).",
    ESC, saisie=appariement(("Rupture de cordage", "Feuillet flottant"), ("Cardiopathie ischémique", "Restriction ischémique"), ("Rhumatisme articulaire", "Valves épaissies, rétractées"))))
C(Carte("valv-c3-ira1", "233-10", "prises-en-charge", "RA asymptomatique : chirurgie", "multiple", 3,
    "RA serré sans symptôme : situations imposant le remplacement valvulaire ?",
    ["FEVG < 50 %", "Vmax ≥ 5 m/s", "Épreuve d’effort anormale"],
    ["Valve", "Aorte"],
    "Indications",
    "Indications d’intervention dans une valvulopathie sévère : symptômes ; ou asymptomatique avec retentissement : RA serré avec FEVG < 50 %, RA très serré (Vmax ≥ 5 m/s), RA très serré rapidement progressif, épreuve d’effort anormale, ou chirurgie cardiaque associée ; IM sévère : FEVG ≤ 60 %, DTSVG ≥ 40 mm, FA, hypertension pulmonaire.",
    ESC, saisie=multiple("+FEVG < 50 %", "+Vmax ≥ 5 m/s", "+Épreuve d’effort anormale", "Souffle intense 4/6", "Âge supérieur à 50 ans")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("valv-d3-tavi1", "233-11", "prises-en-charge", "Traitement percutané valvulaire", "match", 2,
    "Valvulopathie et technique percutanée : appariez.",
    ["Appariement"],
    ["Valve", "Cathéter"],
    "Techniques",
    "Traitement percutané : rétrécissement aortique serré symptomatique : TAVI (âge ≥ 70 ans selon ESC/EACTS 2025, haut risque chirurgical, voie fémorale possible) ; insuffisance mitrale primaire sévère chez un patient inopérable ou à haut risque : réparation bord à bord percutanée (clip mitral) ; rétrécissement mitral : commissurotomie mitrale percutanée si anatomie favorable.",
    ESC, saisie=appariement(("Rétrécissement aortique serré", "TAVI"), ("Insuffisance mitrale primaire", "Bord à bord"), ("Rétrécissement mitral", "Commissurotomie percutanée"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("valv-f3-ra1", "233-01", "signes", "RA : signes de gravité", "multiple", 2,
    "Rétrécissement aortique : symptômes signant la gravité ?",
    ["Angor d’effort", "Syncope d’effort", "Dyspnée d’effort"],
    ["Valve", "Cœur"],
    "Symptômes",
    "Valvulopathies : IM (reflux systolique du VG vers l’OG), RA (obstacle à l’éjection du VG : surface < 1 cm², gradient moyen > 40 mmHg, vitesse > 4 m/s si serré), IA (reflux diastolique de l’aorte vers le VG) ; RA serré symptomatique : angor d’effort, syncope d’effort, dyspnée (insuffisance cardiaque) : indication de remplacement valvulaire (chirurgical ou TAVI).",
    ESC, saisie=multiple("+Angor d’effort", "+Syncope d’effort", "+Dyspnée d’effort", "Douleur du mollet à l’effort", "Céphalée")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("valv-g3-ri1", "233-06", "imagerie", "Échocardiographie : endocardite", "multiple", 2,
    "Échocardiographie : signes d’endocardite ?",
    ["Végétation", "Abcès péri-valvulaire", "Désinsertion de prothèse"],
    ["Valve", "Infection"],
    "Signes",
    "Endocardite : échocardiographie transthoracique puis transœsophagienne (plus sensible : prothèse, abcès) : végétations, abcès péri-valvulaire, perforation ou destruction valvulaire, désinsertion de prothèse ; critères de Duke ; TEP-scanner si prothèse.",
    ESC, saisie=multiple("+Végétation", "+Abcès péri-valvulaire", "+Désinsertion de prothèse", "Calcifications aortiques diffuses", "Prolapsus mitral sans fuite")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("valv-l3-def1", "233-01", "maladies", "Valvulopathies : définitions", "match", 2,
    "Associer chaque valvulopathie à sa définition",
    ["Appariement"],
    ["Valve", "Souffle"],
    "Définitions",
    "Insuffisance mitrale : reflux de sang du ventricule gauche vers l’oreillette gauche en systole (surcharge de volume) ; rétrécissement aortique : obstacle à l’éjection ventriculaire gauche par réduction de la surface valvulaire (serré si < 1 cm² ou 0,6 cm²/m² indexée ; forme à bas débit à FE préservée : score calcique au scanner) ; insuffisance aortique : reflux de l’aorte vers le VG en diastole ; RA serré symptomatique : indication de remplacement valvulaire.",
    ESC, saisie=appariement(("Insuffisance mitrale", "Reflux VG vers OG en systole"), ("Insuffisance aortique", "Reflux aorte vers VG en diastole"), ("Rétrécissement aortique serré", "Surface < 1 cm²"), ("RA à bas débit à FE préservée", "Score calcique au scanner"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("valv-m3-eto1", "233-06", "imagerie", "Valvulopathies : échocardiographie", "multiple", 2,
    "Échocardiographie dans les valvulopathies : apports ?",
    ["Surface de l’orifice régurgitant", "Diamètres et FEVG", "ETO avant plastie mitrale"],
    ["Valve", "Échographie"],
    "Échocardiographie",
    "L’échocardiographie a une valeur primordiale : mécanisme (prolapsus, dystrophie, rhumatismal), quantification (surface de l’orifice régurgitant, gradient et surface aortique), retentissement (diamètres et FEVG, PAPS), recherche de thrombus et de végétations (critères de Duke) ; ETO pour l’analyse fine de l’appareil mitral avant plastie et avant chirurgie.",
    ESC, saisie=multiple("+Surface de l’orifice régurgitant", "+Diamètres et FEVG", "+ETO avant plastie mitrale", "Calcifications coronaires", "Pression artérielle au bras")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("valv-o3-eco1", "233-06", "imagerie", "Valvulopathies : apport de l’échocardiographie", "multiple", 2,
    "Valvulopathie : informations apportées par l’échocardiographie ?",
    ["Mécanisme de la fuite", "Surface valvulaire aortique", "Fraction d’éjection du VG", "Pression artérielle pulmonaire"],
    ["Valves", "Échographie"],
    "Échocardiographie",
    "L’échocardiographie a une valeur primordiale dans l’IM, l’IA et le RA : diagnostic positif, mécanisme (organique ou fonctionnelle ; analyse fine de l’appareil mitral avant plastie, ETO), quantification (surface valvulaire, gradients, volume régurgité), retentissement (dilatation et fraction d’éjection du VG, pression artérielle pulmonaire), recherche de végétations (critères de Duke) ; elle guide le moment de la chirurgie, avec coronarographie avant chirurgie.",
    ESC, saisie=multiple("+Mécanisme de la fuite", "+Surface valvulaire aortique", "+Fraction d’éjection du VG", "+Pression artérielle pulmonaire", "Lésions coronaires", "Nature histologique des plaques")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("valv-s3-bic1", "233-03", "etiologies", "RA du sujet jeune", "unique", 2,
    "Rétrécissement aortique avant 65 ans : cause principale ?",
    ["Bicuspidie aortique"],
    ["Valve", "Aorte"],
    "Cause",
    "Étiologies des valvulopathies : rétrécissement aortique dégénératif calcifiant du sujet âgé, bicuspidie aortique chez le plus jeune, rhumatismal ; insuffisance mitrale primaire (atteinte de l’appareil valvulaire lui-même : dégénérescence fibro-élastique ou maladie de Barlow, endocardite, rhumatismale) ou secondaire (valve anatomiquement normale, fuite liée à la dilatation du VG) ; insuffisance aortique par dilatation de l’aorte ascendante.",
    ESC, saisie=unique("+Bicuspidie aortique", "Dégénérescence calcifiante", "Rhumatisme articulaire aigu", "Coarctation aortique")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-233-01", "233-03", "etiologies", "Valvulopathie", "unique", 5,
    "Insuffisance mitrale primaire : cause dominante en Europe ?",
    ["Prolapsus dégénératif"],
    ["Barlow, feuillet ballonisé", "Réparable"],
    "Étiologie",
    "Prolapsus : première cause d’IM primaire ; IM secondaire : ventricule dilaté.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Prolapsus dégénératif", "Rhumatisme", "Infarctus", "Rupture de pilier")))
C(Carte("v70-233-02", "233-03", "etiologies", "Valvulopathie", "unique", 5,
    "Rétrécissement mitral : cause presque exclusive ?",
    ["Rhumatisme articulaire aigu"],
    ["Migrant", "Commissures fusionnées"],
    "Étiologie",
    "RAA dans l’enfance ; symptômes à la grossesse, FA, OAP.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Rhumatisme articulaire aigu", "Calcification sénile", "Syphilis", "Endocardite infectieuse")))
C(Carte("v70-233-03", "233-04", "signes", "Valvulopathie", "unique", 5,
    "Souffle systolique éjectionnel râpeux au 2e espace droit irradiant aux carotides ?",
    ["Rétrécissement aortique"],
    ["B2 diminué", "Triade d’effort"],
    "Sémiologie",
    "Mésosystolique, râpeux, irradiant aux carotides ; B2 aboli si serré.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Rétrécissement aortique", "Canal artériel", "Insuffisance aortique", "CIV")))
C(Carte("v70-233-04", "233-04", "signes", "Valvulopathie", "unique", 5,
    "Pression artérielle dans l’insuffisance aortique importante ?",
    ["Différentielle élargie"],
    ["Diastolique basse", "Pouls bondissant"],
    "Sémiologie",
    "Diastolique effondrée : signe de sévérité de l’IA chronique.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Différentielle élargie", "Différentielle pincée", "Normale toujours", "Asymétrique")))
C(Carte("v70-233-05", "233-07", "complications", "Valvulopathie", "unique", 5,
    "RA serré : saignement digestif associé ?",
    ["Angiodysplasies"],
    ["Heyde", "Willebrand acquis"],
    "Complication",
    "Syndrome de Heyde : RA, angiodysplasies, déficit acquis en Willebrand.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Angiodysplasies", "Ulcère", "Varices", "Hémorroïdes")))
C(Carte("v70-233-06", "233-12", "medicaments", "Valvulopathie", "unique", 5,
    "Insuffisance aortique sévère : pourquoi éviter une bradycardie ?",
    ["Allonge la fuite diastolique"],
    ["Bêtabloquant prudent", "Remplissage prolongé"],
    "Traitement",
    "Bradycardie = diastole longue = plus de régurgitation, surtout si IA aiguë.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Allonge la fuite diastolique", "Augmente la fréquence sinusale", "Baisse la fièvre", "Épaissit la valve")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-233-07", "233-04", "signes", "Rétrécissement mitral", "unique", 6,
    "Roulement diastolique et éclat de B1 à la pointe : quelle valvulopathie ?",
    ["Rétrécissement mitral"],
    ["Claquement d’ouverture", "Femme migrante"],
    "Sémiologie",
    "Triade de Durozier ; la FA est la complication classique.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Rétrécissement mitral", "Insuffisance aortique", "Rétrécissement aortique", "Insuffisance mitrale")))
C(Carte("v70-233-08", "233-09", "prises-en-charge", "Rétrécissement aortique", "unique", 5,
    "RA serré à 82 ans, voie fémorale possible : quel traitement ?",
    ["TAVI"],
    ["Heart team", "Bioprothèse"],
    "Prise en charge",
    "TAVI privilégié dès 70-75 ans selon les recommandations récentes.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+TAVI", "Chirurgie ouverte", "Dilatation au ballon seule", "Diurétique seul")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-233-09", "233-01", "mecanismes", "Valvulopathies", "unique", 6,
    "Rétrécissement aortique : comment le ventricule gauche s’adapte-t-il ?",
    ["Il s’épaissit"],
    ["Surcharge de pression", "Hypertrophie concentrique"],
    "Mécanisme",
    "Les surcharges de volume, elles, le dilatent.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Il s’épaissit", "Il s’amincit", "Il s’arrondit d’emblée", "Il se calcifie")))
C(Carte("v70-233-10", "233-03", "etiologies", "Valvulopathies", "unique", 7,
    "Quel ancien coupe-faim a provoqué des valvulopathies ?",
    ["Benfluorex"],
    ["Fuites mitrales et aortiques", "Retiré en 2009"],
    "Étiologie",
    "Affaire du Mediator.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Benfluorex", "Orlistat", "Metformine", "Liraglutide")))
C(Carte("v70-233-11", "233-04", "signes", "Valvulopathies", "unique", 7,
    "Insuffisance aortique : quel signe se voit sur l’ongle pressé ?",
    ["Pouls capillaire de Quincke"],
    ["Hyperpulsatilité", "Pression différentielle large"],
    "Sémiologie",
    "La tête qui bat au rythme du pouls : signe de Musset.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Pouls capillaire de Quincke", "Hippocratisme", "Hémorragies en flammèche", "Leuconychie")))
C(Carte("v70-233-12", "233-05", "imagerie", "Bilan des valvulopathies", "unique", 6,
    "Avant de remplacer une valve après 40 ans : quel examen vasculaire ?",
    ["Coronarographie"],
    ["Pontage associé possible", "Coroscanner si faible risque"],
    "Exploration",
    "Consultation dentaire également obligatoire.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Coronarographie", "Épreuve d’effort", "Holter", "IRM cérébrale")))
C(Carte("v70-233-13", "233-12", "sante-publique", "Insuffisance aortique", "unique", 7,
    "IA modérée : à quel rythme refaire l’échographie ?",
    ["Tous les 1 à 2 ans"],
    ["Diamètres ventriculaires", "Sans symptôme"],
    "Durée",
    "Fuite sévère : tous les 6 à 12 mois.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Tous les 1 à 2 ans", "Toutes les semaines", "Tous les 15 ans", "Jamais")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-233-14", "233-01", "seuils", "Rétrécissement aortique", "unique", 7,
    "RA serré : quelle surface indexée ?",
    ["Moins de 0,6 cm²/m²"],
    ["Petite taille", "Ou surface < 1 cm²"],
    "Seuil",
    "Vitesse maximale > 4 m/s et gradient > 40 mmHg.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Moins de 0,6 cm²/m²", "Moins de 2 cm²/m²", "Moins de 0,1 cm²/m²", "Moins de 1,5 cm²/m²")))
C(Carte("v70-233-15", "233-05", "imagerie", "Rétrécissement aortique", "unique", 8,
    "RA à gradient discordant, FE normale : quel examen sans injection tranche ?",
    ["Score calcique"],
    ["Scanner", "Seuils différents selon le sexe"],
    "Exploration",
    "Sévère probable : > 2 000 chez l’homme, > 1 200 chez la femme.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Score calcique", "Coronarographie seule", "Doppler carotidien", "Scintigraphie osseuse")))
C(Carte("v70-233-16", "233-07", "sante-publique", "Rétrécissement aortique", "unique", 7,
    "RA serré révélé par une insuffisance cardiaque : quelle survie sans valve neuve ?",
    ["Environ 2 ans"],
    ["Pire que l’angor ou la syncope", "Avis rapide"],
    "Durée",
    "Angor : 5 ans ; syncope : 3 ans.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Environ 2 ans", "Environ 10 ans", "Environ 20 ans", "Environ 2 semaines")))
C(Carte("v70-233-17", "233-10", "prises-en-charge", "Insuffisance mitrale", "unique", 7,
    "IM par prolapsus à opérer : quel geste préférer ?",
    ["Plastie mitrale"],
    ["Conserve l’appareil sous-valvulaire", "Pas d’AVK à vie"],
    "Prise en charge",
    "Centre expert, avant dysfonction du VG.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Plastie mitrale", "Prothèse mécanique", "Bioprothèse", "Remplacement mitral percutané")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-233-18", "233-03", "etiologies", "Valvulopathie", "unique", 7,
    "Insuffisance mitrale fonctionnelle : quel est l’état des feuillets ?",
    ["Normaux"],
    ["Ventricule dilaté", "Tenting"],
    "Étiologie",
    "Traiter d’abord l’insuffisance cardiaque et la resynchronisation.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Normaux", "Calcifiés", "Perforés", "Épaissis et soudés")))
C(Carte("v70-233-19", "233-03", "etiologies", "Valvulopathie", "unique", 7,
    "Diarrhée motrice, flush, fuite tricuspide : quelle cause de valvulopathie ?",
    ["Tumeur carcinoïde"],
    ["Sérotonine", "Métastases hépatiques"],
    "Étiologie",
    "Le cœur gauche est épargné : la sérotonine est inactivée dans le poumon.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Tumeur carcinoïde", "Rhumatisme articulaire aigu", "Syphilis", "Syndrome de Marfan")))
C(Carte("v70-233-20", "233-04", "signes", "Valvulopathies", "unique", 7,
    "Rétrécissement aortique : quel pouls est caractéristique ?",
    ["Faible et retardé"],
    ["Parvus et tardus", "Carotide"],
    "Sémiologie",
    "Peut manquer chez le sujet âgé rigide.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Faible et retardé", "Bondissant", "Alternant", "Bisferiens")))
C(Carte("v70-233-21", "233-09", "complications", "Valvulopathie", "unique", 7,
    "TAVI : quel trouble de conduction peut suivre la pose ?",
    ["Bloc auriculoventriculaire"],
    ["Pacemaker une fois sur dix environ", "Faisceau de His voisin"],
    "Complication",
    "Scope prolongé si un bloc de branche apparaît.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Bloc auriculoventriculaire", "Fibrillation ventriculaire", "QT court", "Préexcitation")))
C(Carte("v70-233-22", "233-10", "sante-publique", "Valvulopathie", "unique", 7,
    "Valve mécanique ou biologique : quel âge fait préférer la biologique en aortique ?",
    ["Après 65 ans"],
    ["Durée de vie 10 à 15 ans", "Pas d’AVK au long cours"],
    "Repère",
    "Avant 60 ans : plutôt mécanique, sauf choix contraire.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Après 65 ans", "Avant 30 ans", "Avant 50 ans", "À tout âge")))
C(Carte("v70-233-23", "233-11", "imagerie", "Valvulopathie", "unique", 7,
    "Avant un TAVI : quel examen mesure l’anneau et les accès ?",
    ["Angioscanner"],
    ["Synchronisé au cœur", "Artères iliaques incluses"],
    "Exploration",
    "La créatininémie est contrôlée avant l’injection.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Angioscanner", "Scintigraphie", "Écho-Doppler carotidien", "Épreuve d’effort")))
C(Carte("v70-233-24", "233-12", "seuils", "Valvulopathie", "unique", 7,
    "Marfan : quel diamètre aortique fait opérer sans attendre les symptômes ?",
    ["50 mm"],
    ["45 mm si facteur de risque", "Bêtabloquant auparavant"],
    "Seuil",
    "Bicuspidie et sujets sans maladie du tissu : 55 mm.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+50 mm", "30 mm", "35 mm", "70 mm")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-233-25", "233-01", "signes", "Valvulopathies", "unique", 7,
    "Insuffisance aortique importante : que devient la pression différentielle ?",
    ["Elle s’élargit"],
    ["Diastolique basse", "Pouls bondissant"],
    "Sémiologie",
    "Pouls de Corrigan.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Elle s’élargit", "Elle se pince", "Elle s’annule", "Elle reste fixe")))
C(Carte("v70-233-26", "233-08", "complications", "Valvulopathies", "unique", 7,
    "Bioprothèse : au bout de combien de temps se dégrade-t-elle en général ?",
    ["10 à 15 ans"],
    ["Plus vite chez le jeune", "Pas d’AVK à vie"],
    "Délai",
    "Valve dans valve possible.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+10 à 15 ans", "1 an", "3 ans", "40 ans")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-233-27", "233-02", "mecanismes", "Valvulopathies", "unique", 7,
    "Insuffisance aortique chronique : quelle surcharge du ventricule gauche ?",
    ["De volume et de pression"],
    ["Dilatation-hypertrophie excentrique", "PA divergente"],
    "Mécanisme",
    "IM : volume seulement.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+De volume et de pression", "De pression seule", "Aucune", "Du ventricule droit")))
C(Carte("v70-233-28", "233-02", "mecanismes", "Valvulopathies", "unique", 7,
    "RA serré : quelle adaptation du ventricule gauche ?",
    ["Hypertrophie concentrique"],
    ["Surcharge de pression", "Dyspnée d’effort"],
    "Mécanisme",
    "FEVG longtemps conservée.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Hypertrophie concentrique", "Dilatation d’emblée", "Amincissement", "Hypertrophie du ventricule droit")))
C(Carte("v70-233-29", "233-07", "complications", "Valvulopathies", "unique", 7,
    "IM par rupture de cordage : quel tableau brutal ?",
    ["Œdème aigu du poumon"],
    ["Oreillette gauche non dilatée", "Souffle apexien"],
    "Complication",
    "Chirurgie rapide.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Œdème aigu du poumon", "Syncope", "Bloc auriculoventriculaire", "Embolie systémique")))
C(Carte("v70-233-30", "233-07", "sante-publique", "Valvulopathies", "unique", 7,
    "RA serré : quelle survie moyenne après une première syncope ?",
    ["≈ 3 ans"],
    ["Angor : 5 ans", "Dyspnée : 2 ans"],
    "Santé publique",
    "Remplacement valvulaire.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+≈ 3 ans", "≈ 15 ans", "≈ 1 semaine", "≈ 30 ans")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-233-31", "233-04", "signes", "Valvulopathie", "unique", 7,
    "RA serré : que devient le souffle si le débit s’effondre ?",
    ["Il diminue"],
    ["Ventricule défaillant", "Piège"],
    "Sémiologie",
    "L’échographie tranche.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Il diminue", "Il se renforce", "Il devient diastolique", "Il devient continu")))
C(Carte("v70-233-32", "233-04", "signes", "Valvulopathie", "unique", 7,
    "IM : quel bruit surajouté témoigne d’une fuite importante ?",
    ["B3"],
    ["Protodiastolique", "Remplissage rapide"],
    "Sémiologie",
    "Un roulement de débit peut s’y associer.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+B3", "Clic d’éjection", "Claquement d’ouverture", "B4 isolé")))
C(Carte("v71-233-01", "233-10", "medicaments", "Prolapsus mitral", "unique", 5,
    "Valve qui fuit par prolapsus : quelle chirurgie choisir d’abord ?",
    ["Plastie mitrale"],
    ["Garder sa valve", "Pas d’anticoagulant à vie"],
    "Chirurgie",
    "On répare dès les symptômes, ou plus tôt si le ventricule se dilate.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Plastie mitrale", "Prothèse mécanique", "Homogreffe", "Commissurotomie chirurgicale")))
C(Carte("v71-233-02", "233-10", "medicaments", "Âge et prothèse", "unique", 5,
    "À partir de quel âge choisit-on plutôt une bioprothèse aortique ?",
    ["65 ans"],
    ["Dégénère en dix à quinze ans", "Pas d’AVK au long cours"],
    "Âge",
    "Avant 60 ans, la valve mécanique dure plus mais impose un AVK à vie.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+65 ans", "40 ans", "50 ans", "90 ans")))
C(Carte("v71-233-03", "233-04", "signes", "L’oreille contre le sternum", "unique", 3,
    "Souffle diastolique du bord gauche du sternum : quelle position le renforce ?",
    ["Assis penché en avant, en expiration"],
    ["Souffle doux, aspiratif", "Différentielle élargie"],
    "Position",
    "Le décubitus latéral gauche sert à la valve mitrale.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Assis penché en avant, en expiration", "Décubitus latéral gauche, en inspiration", "Debout, en apnée inspiratoire", "Couché, jambes surélevées, bras au corps")))
C(Carte("v71-233-04", "233-04", "signes", "Le deuxième bruit a disparu", "unique", 2,
    "Syncope d’effort et B2 aboli : quelle valvulopathie ?",
    ["Rétrécissement aortique"],
    ["Dyspnée", "Angor"],
    "Valvulopathie",
    "L’abolition de B2 traduit des valves calcifiées et peu mobiles.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Rétrécissement aortique", "Insuffisance aortique", "Rétrécissement mitral", "Insuffisance mitrale fonctionnelle")))
C(Carte("v71-233-05", "233-04", "signes", "Une grande différentielle", "unique", 4,
    "Différentielle tensionnelle très large : quel signe chercher au bout des doigts ?",
    ["Pouls capillaire de Quincke"],
    ["Insuffisance aortique", "Hyperpulsatilité"],
    "Signe",
    "Il s’associe à des artères du cou qui battent visiblement.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Pouls capillaire de Quincke", "Faux panaris d’Osler", "Hippocratisme digital", "Hémorragies en flammèches sous-unguéales")))
C(Carte("v71-233-06", "233-04", "signes", "Parvus et tardus", "unique", 4,
    "Rétrécissement aortique serré : comment est le pouls carotidien ?",
    ["Faible et retardé"],
    ["Obstacle à l’éjection", "Différentielle pincée"],
    "Pouls",
    "Des artères rigides peuvent masquer ce signe chez le sujet âgé.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Faible et retardé", "Ample et bondissant", "Irrégulier et rapide", "Paradoxal, effacé à l’inspiration")))
C(Carte("v71-233-07", "233-04", "signes", "Souffler bouche fermée", "unique", 5,
    "Rétrécissement aortique et manœuvre de Valsalva : que devient le souffle ?",
    ["Il diminue"],
    ["Volume éjecté moindre", "Retour veineux réduit"],
    "Évolution",
    "Dans la cardiomyopathie obstructive, il s’intensifie au contraire.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Il diminue", "Il s’intensifie", "Il devient diastolique", "Il irradie à l’aisselle")))
C(Carte("v71-233-08", "233-04", "signes", "Un galop après B2", "unique", 3,
    "Quel bruit traduit un remplissage ventriculaire rapide en protodiastole ?",
    ["B3"],
    ["Galop", "Apex"],
    "Bruit",
    "Il est physiologique chez l’enfant et l’adulte jeune.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+B3", "B4", "Clic mésosystolique", "Claquement d’ouverture mitrale")))
C(Carte("v71-233-09", "233-03", "etiologies", "Le calcaire du grand âge", "unique", 1,
    "Valve aortique d’un octogénaire serrée et dure : quel mécanisme lésionnel ?",
    ["Dégénérative calcifiante"],
    ["Maladie de Monckeberg", "TAVI"],
    "Étiologie",
    "Le remplacement percutané est proposé aux plus âgés.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Dégénérative calcifiante", "Rhumatismale", "Congénitale isolée", "Infectieuse")))
C(Carte("v71-233-10", "233-03", "etiologies", "Grand, mince, ectasie", "unique", 2,
    "Longs doigts, luxation du cristallin, racine de l’aorte à 50 mm : quelle maladie ?",
    ["Syndrome de Marfan"],
    ["FBN1", "Losartan ou bêtabloquant"],
    "Maladie",
    "La chirurgie est discutée à partir de 50 mm.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Syndrome de Marfan", "Syndrome de Turner", "Syndrome de Down", "Syndrome de Noonan")))
C(Carte("v71-233-11", "233-03", "mecanismes", "La valve est innocente", "unique", 4,
    "Fuite mitrale d’un ventricule dilaté : comment sont les feuillets ?",
    ["Normaux"],
    ["Anneau élargi", "Cordages tirés"],
    "État",
    "On traite d’abord l’insuffisance cardiaque.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Normaux", "Perforés", "Calcifiés", "Myxoïdes et redondants")))
C(Carte("v71-233-12", "233-03", "etiologies", "Le foie laisse passer la sérotonine", "unique", 4,
    "Rougeurs du visage, diarrhée et cœur droit atteint : quelle tumeur ?",
    ["Tumeur carcinoïde"],
    ["5-HIAA urinaires", "Métastases hépatiques"],
    "Tumeur",
    "Les métastases du foie libèrent la sérotonine vers le cœur.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Tumeur carcinoïde", "Myxome de l’oreillette", "Tumeur stromale gastrique", "Insulinome")))
C(Carte("v71-233-13", "233-03", "etiologies", "Deux feuillets au lieu de trois", "unique", 2,
    "Souffle éjectionnel serré dès 55 ans : quelle malformation valvulaire chercher ?",
    ["Bicuspidie aortique"],
    ["1 à 2 % de la population", "Dépistage des apparentés"],
    "Malformation",
    "Une dilatation de l’aorte ascendante l’accompagne souvent.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Bicuspidie aortique", "Coarctation isolée", "Communication interatriale", "Tétralogie de Fallot")))
C(Carte("v71-233-14", "233-03", "medicaments", "Un scandale sanitaire", "unique", 2,
    "Quel dérivé de la fenfluramine fut retiré en 2009, trop toxique pour les valves ?",
    ["Benfluorex"],
    ["Agoniste 5-HT2B", "Mediator"],
    "Molécule",
    "Il épaissit et rétracte les feuillets.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Benfluorex", "Sibutramine", "Orlistat", "Rimonabant")))
C(Carte("v71-233-15", "233-01", "imagerie", "Bas débit trompeur", "unique", 3,
    "RA serré avec bas débit : que montre à tort l’échographie ?",
    ["Gradient faussement bas"],
    ["FE altérée", "Surface sous 1 cm²"],
    "Piège",
    "Un test sous dobutamine tranche.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Gradient faussement bas", "Fuite mitrale massive", "Surface trop grande", "Aorte dilatée")))
C(Carte("v71-233-16", "233-01", "imagerie", "Pseudo-sévère ou vrai ?", "unique", 2,
    "RA à FE basse, sévère ou pseudo-sévère : quel examen ?",
    ["Échographie de stress à la dobutamine"],
    ["Réserve contractile", "Score calcique en complément"],
    "Examen",
    "La surface reste petite si la sténose est vraie.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Échographie de stress à la dobutamine", "Épreuve d’effort maximale", "Scintigraphie osseuse", "Holter de 24 heures")))
C(Carte("v71-233-17", "233-01", "mecanismes", "Un muscle sous pression", "unique", 1,
    "HTA ancienne ou RA : que fait la paroi du ventricule gauche ?",
    ["Il s’épaissit"],
    ["Hypertrophie concentrique", "Remplissage gêné"],
    "Adaptation",
    "L’hypertrophie concentrique gêne le remplissage.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Il s’épaissit", "Il se calcifie", "Il s’amincit d’emblée", "Il se vide mal à droite")))
C(Carte("v71-233-18", "233-01", "mecanismes", "L’anneau est trop large", "unique", 2,
    "Cardiopathie dilatée : pourquoi la valve gauche fuit-elle ?",
    ["Défaut de coaptation mitrale"],
    ["Anneau élargi", "Feuillets normaux"],
    "Mécanisme",
    "Les feuillets sont normaux : la fuite est fonctionnelle.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Défaut de coaptation mitrale", "Perforation infectieuse", "Calcification de l’aorte", "Fusion des commissures")))
C(Carte("v71-233-19", "233-02", "mecanismes", "Un moteur trop musclé", "unique", 2,
    "Douleur d’effort, valve aortique calcifiée, coronarographie normale : quel mécanisme ?",
    ["Réduction de la réserve coronaire"],
    ["Ventricule hypertrophié", "Pression de perfusion basse"],
    "Mécanisme",
    "Le muscle épais demande plus que l’artère ne donne.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Réduction de la réserve coronaire", "Spasme coronaire", "Thrombus", "Dissection")))
C(Carte("v71-233-20", "233-02", "mecanismes", "Deux contraintes à la fois", "unique", 3,
    "Fuite aortique ancienne : pourquoi le ventricule se dilate-t-il et s’épaissit-il ?",
    ["De volume et de pression"],
    ["Hypertrophie excentrique", "Pression différentielle large"],
    "Surcharge",
    "C’est ce qui la distingue d’une fuite mitrale.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+De volume et de pression", "De pression seule", "Par ischémie", "De volume droit")))
C(Carte("v71-233-21", "233-05", "imagerie", "Les artères avant la valve", "unique", 1,
    "Remplacement aortique prévu à 65 ans : quelles artères vérifier, par quel examen ?",
    ["Coronarographie"],
    ["Pontage associé possible", "Coroscanner si risque faible"],
    "Examen",
    "Un pontage peut être fait dans le même temps.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Coronarographie", "Écho-Doppler rénal", "Artériographie des jambes", "Angio-IRM cérébrale")))
C(Carte("v71-233-22", "233-05", "imagerie", "Mesurer le calcaire", "unique", 3,
    "Sténose aortique douteuse, chiffres d’échographie contradictoires : quelle mesure au scanner tranche ?",
    ["Score calcique"],
    ["Seuil plus bas chez la femme", "Unités Agatston"],
    "Mesure",
    "Le seuil est plus bas chez la femme.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Score calcique", "Fraction d’éjection", "Diamètre de l’anneau", "Épaisseur du septum")))
C(Carte("v71-233-23", "233-09", "prises-en-charge", "Une valve par l’aine", "unique", 1,
    "Aorte calcifiée serrée, 86 ans, dyspnée d’effort : quelle intervention préférer ?",
    ["TAVI"],
    ["Dès 70-75 ans selon l’avis", "Heart Team"],
    "Intervention",
    "L’équipe cardiaque la choisit selon l’âge et l’anatomie.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+TAVI", "Commissurotomie", "Plastie mitrale", "Pontage seul")))
C(Carte("v71-233-24", "233-09", "complications", "Le faisceau de His voisin", "unique", 2,
    "Prothèse aortique posée par cathéter hier, pouls à 32 : quel trouble ?",
    ["Bloc auriculoventriculaire"],
    ["Stimulateur parfois définitif", "Scope 48 heures"],
    "Trouble",
    "Il peut imposer un stimulateur définitif.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Bloc auriculoventriculaire", "Fibrillation ventriculaire", "Dysfonction sinusale", "Flutter")))
C(Carte("v71-233-25", "233-12", "medicaments", "Soulager un cœur qui fuit", "unique", 2,
    "IA chronique et hypertension associée : quelle classe préférer pour la pression ?",
    ["IEC ou ARA2"],
    ["Postcharge réduite", "Fréquence cardiaque non ralentie"],
    "Classe",
    "Ils baissent la postcharge sans ralentir le cœur.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+IEC ou ARA2", "Bêtabloquant", "Alphabloquant", "Antihypertenseur central")))
C(Carte("v71-233-26", "233-12", "prises-en-charge", "Un rendez-vous d’écho", "unique", 2,
    "IA de grade moyen, sans symptôme, ventricule normal : à quel rythme refaire l’échocardiographie ?",
    ["Tous les 1 à 2 ans"],
    ["Diamètres et FEVG", "Plus rapprochée si sévère"],
    "Rythme",
    "Elle est plus rapprochée si la fuite est sévère.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Tous les 1 à 2 ans", "Tous les mois", "Tous les 10 ans", "Seulement en cas de syncope")))
C(Carte("v71-233-27", "233-12", "medicaments", "Ralentir n’est pas toujours bon", "unique", 3,
    "Pourquoi un bêtabloquant peut-il gêner un malade dont la valve aortique régurgite beaucoup ?",
    ["Allonge la fuite diastolique"],
    ["Bradycardie, remplissage plus long", "Exception : maladie de Marfan"],
    "Raison",
    "La maladie de Marfan reste une exception.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Allonge la fuite diastolique", "Dilate la racine aortique", "Augmente la contractilité", "Rétrécit la valve")))
C(Carte("v71-233-28", "233-12", "seuils", "Un ventricule qui s’élargit", "unique", 2,
    "IA sévère asymptomatique : quel diamètre télésystolique du ventricule gauche fait opérer ?",
    ["50 mm"],
    ["Ou FEVG abaissée", "Ou apparition d’une dyspnée"],
    "Seuil",
    "Une FEVG ≤ 50 % fait aussi opérer.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+50 mm", "25 mm", "35 mm", "90 mm")))
C(Carte("v71-233-29", "233-06", "imagerie", "Une surveillance sans rayons", "unique", 1,
    "Valvulopathie modérée sans symptôme : quel examen assure le suivi ?",
    ["Échocardiographie transthoracique"],
    ["Gradient, surface, FEVG", "Non invasif"],
    "Suivi",
    "Le rythme dépend de la sévérité.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Échocardiographie transthoracique", "Coronarographie", "Cathétérisme cardiaque droit", "Scintigraphie myocardique")))
C(Carte("v71-233-30", "233-06", "seuils", "Une valve qui rétrécit", "unique", 2,
    "Gradient moyen aortique supérieur à 40 mmHg : quelle surface valvulaire attendre ?",
    ["< 1 cm²"],
    ["Rétrécissement serré", "Débit cardiaque normal"],
    "Surface",
    "Rapportée à la surface corporelle, la limite est de 0,6 cm²/m².",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+< 1 cm²", "< 3 cm²", "> 2 cm²", "> 4 cm²")))
C(Carte("v71-233-31", "233-06", "imagerie", "Passer par derrière", "unique", 1,
    "Prothèse mitrale suspecte de fuite : quelle échographie la montre le mieux ?",
    ["Échographie transœsophagienne"],
    ["Patient à jeun", "Sonde proche de l’oreillette gauche"],
    "Voie",
    "La prothèse masque les images par voie antérieure.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Échographie transœsophagienne", "Échographie transthoracique", "Échographie d’effort", "Échographie de contraste")))
C(Carte("v71-233-32", "233-06", "seuils", "Le sang accélère", "unique", 2,
    "Doppler continu aortique : dès quelle vitesse parler de sténose serrée ?",
    ["4 m/s"],
    ["Gradient calculé par Bernoulli", "Valve calcifiée"],
    "Vitesse",
    "Une vitesse normale est proche de 1 m/s.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+4 m/s", "1 m/s", "2 m/s", "12 m/s")))
C(Carte("v71-233-33", "233-07", "complications", "Le cœur fait saigner l’intestin", "unique", 3,
    "Syndrome de Heyde : quelles lésions digestives saignent ?",
    ["Angiodysplasies"],
    ["Facteur Willebrand clivé", "Côlon droit et grêle"],
    "Lésions",
    "Le remplacement valvulaire peut tarir le saignement.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Angiodysplasies", "Ulcères de stress", "Varices œsophagiennes", "Polypes hamartomateux")))
C(Carte("v71-233-34", "233-07", "sante-publique", "Le temps est compté", "unique", 3,
    "Obstacle aortique serré et premier OAP : quelle espérance de vie sans intervention ?",
    ["Environ 2 ans"],
    ["Plus court qu’après un angor", "TAVI ou chirurgie"],
    "Espérance de vie",
    "L’angor et la syncope laissent un peu plus de temps.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Environ 2 ans", "Environ 2 mois", "Environ 10 ans", "Environ 20 ans")))
C(Carte("v71-233-35", "233-07", "complications", "La corde lâche", "unique", 2,
    "Prolapsus mitral connu, douleur brève puis suffocation : quelle conséquence immédiate ?",
    ["Œdème aigu du poumon"],
    ["Fuite massive soudaine", "Oreillette non dilatée"],
    "Conséquence",
    "L’oreillette non dilatée ne peut amortir la surpression.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+Œdème aigu du poumon", "Tamponnade", "Embolie systémique", "Bloc auriculoventriculaire")))
C(Carte("v71-233-36", "233-07", "sante-publique", "Un malaise qui compte", "unique", 3,
    "Obstacle aortique serré et perte de connaissance d’effort : quelle survie moyenne sans geste ?",
    ["≈ 3 ans"],
    ["Cinq ans après un angor", "Indication opératoire"],
    "Survie",
    "Après un angor, elle est proche de cinq ans.",
    ("Collège national des enseignants de cardiologie · Référentiel, item 233", "https://www.sfcardio.fr"), saisie=unique("+≈ 3 ans", "≈ 3 mois", "≈ 12 ans", "≈ 25 ans")))
C(Carte("v71-233-37", "233-10", "prises-en-charge", "Le cœur souffre à la marche", "unique", 2,
    "Rétrécissement aortique serré : quelle douleur impose l’intervention ?",
    ["Une douleur angineuse d’effort"],
    ["Syncope", "Dyspnée"],
    "Douleur",
    "Tout symptôme d’effort change le pronostic.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Une douleur angineuse d’effort", "Une douleur au réveil", "Une douleur à la palpation", "Une douleur postprandiale")))
C(Carte("v71-233-38", "233-10", "seuils", "La mitrale à l’écho", "unique", 3,
    "Insuffisance mitrale sévère : quelle mesure ventriculaire indique la chirurgie ?",
    ["Diamètre télésystolique ≥ 40 mm"],
    ["FEVG ≤ 60 %", "Patient sans symptôme"],
    "Mesure",
    "Pour l’insuffisance aortique, le seuil est de 50 mm.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Diamètre télésystolique ≥ 40 mm", "Diamètre télésystolique ≥ 25 mm", "Épaisseur septale ≥ 9 mm", "Diamètre aortique ≥ 30 mm")))
C(Carte("v71-233-39", "233-01", "signes", "Un pouls qui bondit", "unique", 7,
    "Fuite aortique chronique sévère : comment évolue l’écart entre systole et diastole ?",
    ["Il s’élargit"],
    ["Diastolique effondrée", "Hyperpulsatilité"],
    "Évolution",
    "Signe de Musset et pouls capillaire en découlent.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Il s’élargit", "Il se pince", "Il s’annule", "Il varie avec la respiration")))
C(Carte("v71-233-40", "233-11", "imagerie", "Mesurer avant de poser", "unique", 7,
    "Choix de la taille d’une valve percutanée : quel examen est indispensable ?",
    ["Un angioscanner"],
    ["Artères fémorales", "Anneau aortique"],
    "Examen",
    "Il recherche aussi des calcifications et des tortuosités.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Un angioscanner", "Une scintigraphie", "Une radiographie de face", "Un test d’effort")))
C(Carte("v71-233-41", "233-01", "seuils", "Une valve à la mesure du corps", "unique", 7,
    "Rétrécissement aortique d’un petit gabarit : quel seuil indexé retient-on ?",
    ["Moins de 0,6 cm²/m²"],
    ["Surface corporelle", "Sténose serrée"],
    "Seuil",
    "Sans indexer, le seuil est de 1 cm².",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Moins de 0,6 cm²/m²", "Moins de 1,5 cm²/m²", "Moins de 2 cm²/m²", "Moins de 0,1 cm²/m²")))
C(Carte("v71-233-42", "233-08", "seuils", "Une valve qui vieillit", "unique", 7,
    "Prothèse porcine posée à 66 ans : quand s’attendre à sa dégénérescence ?",
    ["Après 10 à 15 ans"],
    ["Calcifications", "Plus rapide chez le jeune"],
    "Échéance",
    "Une réintervention par cathéter est parfois possible.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Après 10 à 15 ans", "Après 1 à 2 ans", "Après 3 à 5 ans", "Après 30 à 40 ans")))
C(Carte("v71-233-43", "233-11", "medicaments", "Sans ouvrir le thorax", "unique", 6,
    "Valve aortique par voie fémorale : quel profil de patient ?",
    ["Âge élevé ou haut risque"],
    ["Décision en Heart Team", "Dès 75 ans environ"],
    "Profil",
    "Avant 70 ans, on préfère la chirurgie si le risque est faible.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Âge élevé ou haut risque", "Âge jeune et bicuspidie", "Endocardite active", "Insuffisance mitrale pure")))
C(Carte("v71-233-44", "233-06", "imagerie", "Guider le clip", "unique", 5,
    "Pose d’un clip mitral par voie veineuse : à quoi sert l’ETO pendant la procédure ?",
    ["Guidage des traitements percutanés"],
    ["Fuite paravalvulaire à fermer aussi", "Contrôle en direct"],
    "Rôle",
    "Elle sert aussi à chercher une endocardite.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Guidage des traitements percutanés", "Dépistage des carotides", "Surveillance de la tension", "Mesure du souffle")))
C(Carte("v71-233-45", "233-06", "imagerie", "Par la gorge, au plus près", "unique", 5,
    "Prolapsus à réparer : quel but vise l’échographie transœsophagienne avant l’opération ?",
    ["Analyse mitrale avant plastie"],
    ["Mécanisme et segments P1 à P3", "Sonde à jeun"],
    "But",
    "Elle cherche aussi une végétation ou un abcès.",
    ("ESC/EACTS · Guidelines for the management of valvular heart disease, Eur Heart J 2021", "https://doi.org/10.1093/eurheartj/ehab395"), saisie=unique("+Analyse mitrale avant plastie", "Mesure de la pression pulmonaire", "Recherche de caillot jambier", "Mesure de la PA")))
