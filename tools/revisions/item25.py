"""Item 25 · Grossesse extra-utérine."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

CNGOF = ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr")
NICE = ("NICE NG126 · Ectopic pregnancy and miscarriage", "https://www.nice.org.uk/guidance/ng126")
CNGOF_RH = ("CNGOF · Prévention de l’allo-immunisation anti-D (2017)", "https://www.cngof.fr")

LOT = Lot(items=[25], theme={25: "gyn"}, icone={25: "child"}, etiquette={25: "GEU"})
C = LOT.cartes.append

C(Carte("gu-def", "25-01", "maladies", "Grossesse extra-utérine", "recall", 1,
    "Localisation la plus fréquente d’une grossesse extra-utérine ?",
    ["Trompe", "Tubaire", "Ampoule tubaire", "Ampullaire"],
    ["Implantation hors de la cavité utérine", "95 % des cas"],
    "Site annexiel le plus fréquent",
    "La GEU est l’implantation de l’œuf hors de la cavité utérine : trompe dans 95 % des cas (surtout ampullaire), plus rarement ovaire, abdomen, col ou cicatrice de césarienne.",
    CNGOF, precisions=[P("Portion tubaire la plus souvent touchée ?", ["Ampoule", "Ampullaire"])]))
C(Carte("gu-evol", "25-02", "complications", "Évolution naturelle de la GEU", "multi", 3,
    "Évolutions naturelles possibles d’une GEU tubaire ?",
    ["Régression spontanée, rupture tubaire, hématosalpinx"],
    ["Avortement tubo-abdominal", "Choc hémorragique"],
    "Complication",
    "Une GEU peut régresser spontanément (résorption ou avortement tubo-abdominal), évoluer en hématosalpinx, ou se rompre avec hémopéritoine et choc hémorragique, première cause de mortalité maternelle au premier trimestre.",
    CNGOF, saisie=multiple("+Régression spontanée", "+Rupture tubaire avec hémopéritoine", "+Hématosalpinx", "Migration dans l’utérus", "Évolution à terme habituelle")))
C(Carte("gu-fdr", "25-03", "etiologies", "Facteurs de risque de GEU", "multi", 2,
    "Facteurs de risque de grossesse extra-utérine ?",
    ["Antécédent de GEU, infection tubaire, tabac, chirurgie tubaire"],
    ["Environ 2 % des grossesses", "Trompe"],
    "Mécanisme",
    "Incidence : 1 à 2 % des grossesses. Facteurs de risque : antécédent de GEU, salpingite ou infection à Chlamydia, chirurgie tubaire, tabac, AMP, âge > 35 ans, grossesse sous DIU ou microprogestatif.",
    CNGOF, saisie=multiple("+Antécédent de GEU", "+Infection à Chlamydia", "+Tabagisme", "+Chirurgie tubaire", "Multiparité", "Contraception œstroprogestative bien prise")))
C(Carte("gu-diu", "25-03", "etiologies", "GEU et dispositif intra-utérin", "truefalse", 4,
    "Vrai ou faux sur le DIU et la GEU",
    ["Grossesse sous DIU : craindre une GEU"],
    ["Risque relatif", "Peu de grossesses sous DIU"],
    "Proportion",
    "Le DIU diminue globalement le nombre de grossesses, donc de GEU ; mais une grossesse survenant sous DIU est plus souvent extra-utérine. Toute grossesse sous DIU impose d’éliminer une GEU.",
    CNGOF, saisie=vrai_faux("V Une grossesse sous DIU impose d’éliminer une GEU | Une grossesse sous DIU exclut une GEU", "F Le DIU augmente le nombre absolu de GEU | Sous DIU, la part des GEU parmi les grossesses est augmentée",
                            "V Le tabac est un facteur de risque | Le tabac est un facteur protecteur", "V L’AMP est un facteur de risque | L’AMP est un facteur protecteur")))
C(Carte("gu-clin", "25-04", "signes", "Clinique de la GEU", "multi", 1,
    "Triade évocatrice de GEU ?",
    ["Aménorrhée, douleur pelvienne, métrorragies"],
    ["Toute femme en âge de procréer", "hCG systématique"],
    "Triade",
    "Triade : retard de règles, douleur pelvienne latéralisée, métrorragies peu abondantes et noirâtres. Au toucher vaginal : douleur latéro-utérine, parfois masse, utérus moins gros que l’âge de grossesse.",
    CNGOF, saisie=multiple("+Retard de règles", "+Douleur pelvienne latéralisée", "+Métrorragies peu abondantes noirâtres", "Fièvre élevée", "Brûlures mictionnelles"),
    precisions=[P("Examen biologique devant toute douleur pelvienne d’une femme en âge de procréer ?", ["hCG", "Dosage de hCG", "Bêta-hCG", "βhCG"])]))
C(Carte("gu-diff", "25-04", "maladies", "Diagnostics différentiels de la GEU", "match", 3,
    "Associe chaque tableau au diagnostic",
    ["Utérus plein, saignements : fausse couche"],
    ["Douleur pelvienne et métrorragies", "hCG et échographie"],
    "Différentiel",
    "Devant douleur pelvienne et métrorragies : fausse couche (sac intra-utérin), GEU, kyste lutéal hémorragique, torsion d’annexe, salpingite, appendicite, pyélonéphrite.",
    CNGOF, saisie=appariement(("hCG positive, sac intra-utérin, saignements", "Fausse couche"), ("hCG négative, fièvre, leucorrhées", "Salpingite"),
                              ("hCG négative, douleur brutale, masse annexielle", "Torsion d’annexe"), ("hCG positive, utérus vide, masse latéro-utérine", "GEU"))))
C(Carte("gu-diff2", "25-04", "signes", "GEU atypique", "truefalse", 3,
    "Vrai ou faux sur les présentations de la GEU",
    ["Tableau souvent pauvre"],
    ["Pas de forme typique obligatoire", "hCG à toute femme en âge de procréer"],
    "Trompeuse",
    "La GEU peut être pauci-symptomatique, sans métrorragies, ou mimer une gastro-entérite, une appendicite, une colique néphrétique. L’absence de retard de règles perçu ne l’élimine pas.",
    CNGOF, saisie=vrai_faux("V Une GEU peut se présenter sans métrorragies | Une GEU s’accompagne de métrorragies par définition", "F Des règles récentes éliminent une GEU | Des règles récentes n’éliminent pas une GEU",
                            "V Une GEU peut mimer une appendicite | Une GEU ne mime pas une appendicite", "V Le dosage de hCG est systématique devant une douleur pelvienne | Le dosage de hCG est réservé aux retards de règles")))
C(Carte("gu-urg", "25-05", "signes", "Signes de gravité de la GEU", "multi", 1,
    "Signes de rupture de GEU imposant une chirurgie urgente ?",
    ["Choc, défense, scapulalgie, cri du Douglas"],
    ["Saignement intra-abdominal", "Ne pas attendre l’échographie"],
    "Hémopéritoine",
    "Signes de rupture : malaise, pâleur, tachycardie, hypotension, défense abdominale, douleur scapulaire (irritation phrénique), cri du Douglas. Chirurgie en urgence sans attendre les examens.",
    CNGOF, saisie=multiple("+Douleur de l’épaule", "+Tachycardie et hypotension", "+Défense abdominale", "+Cri du Douglas", "Métrorragies minimes isolées", "hCG en plateau sans douleur")))
C(Carte("gu-urg2", "25-05", "prises-en-charge", "GEU rompue", "order", 2,
    "Ordonne la prise en charge d’une GEU rompue avec choc",
    ["Voies veineuses, groupe Rh, chirurgie"],
    ["Urgence vitale", "Bloc opératoire sans délai"],
    "Urgence",
    "Choc hémorragique sur GEU rompue : deux voies veineuses, remplissage, groupe ABO-Rh-RAI et commande de culots, transfert au bloc sans attendre l’échographie, cœlioscopie ou laparotomie selon l’état.",
    CNGOF, saisie=ordre("Deux voies veineuses et remplissage", "Groupe, Rhésus, RAI, commande de sang", "Transfert au bloc", "Hémostase chirurgicale")))
C(Carte("gu-exam", "25-06", "biologie", "Examens devant une suspicion de GEU", "multi", 1,
    "Examens clés devant une suspicion de GEU stable ?",
    ["hCG plasmatique quantitative et échographie endovaginale"],
    ["Démarche combinée", "Prévention de l’allo-immunisation"],
    "Couple biologie et imagerie",
    "Le diagnostic repose sur l’hCG plasmatique quantitative couplée à l’échographie pelvienne endovaginale ; s’y ajoutent groupe ABO-Rhésus et RAI. La cœlioscopie diagnostique n’est plus systématique.",
    CNGOF, saisie=multiple("+hCG plasmatique quantitative", "+Échographie endovaginale", "+Groupe Rhésus", "Scanner abdomino-pelvien", "Cœlioscopie diagnostique")))
C(Carte("gu-echo", "25-06", "imagerie", "Échographie de la GEU", "multi", 2,
    "Signes échographiques évocateurs de GEU ?",
    ["Utérus vide, masse latéro-utérine, épanchement"],
    ["Voie endovaginale", "Sac extra-utérin avec embryon : certitude"],
    "Utérus vide",
    "Échographie endovaginale : vacuité utérine, masse latéro-utérine distincte de l’ovaire (anneau tubaire), épanchement du Douglas ; un sac extra-utérin avec embryon ou activité cardiaque est pathognomonique.",
    CNGOF, saisie=multiple("+Vacuité utérine", "+Masse latéro-utérine", "+Épanchement dans le Douglas", "Sac intra-utérin avec embryon", "Endomètre fin sans autre anomalie avec hCG négative")))
C(Carte("gu-seuil", "25-07", "seuils", "Seuil de discrimination de l’hCG", "range", 3,
    "hCG au-delà de laquelle un sac intra-utérin devrait être vu ?",
    ["1 500 UI/L"],
    ["Échographie endovaginale", "Utérus vide au-delà : GEU probable"],
    "Seuil",
    "Au-delà d’environ 1 500 UI/L (jusqu’à 3 500 selon les sources) en échographie endovaginale, une grossesse intra-utérine devrait être visible ; un utérus vide oriente alors vers une GEU. Sous le seuil : grossesse de localisation indéterminée.",
    CNGOF, saisie=curseur("hCG", 1500, 500, 4000, 500, "UI/L")))
C(Carte("gu-cinetique", "25-07", "biologie", "Cinétique de l’hCG", "single", 2,
    "Cinétique de l’hCG d’une grossesse intra-utérine évolutive ?",
    ["Doublement en 48 heures"],
    ["Contrôle à 48 h", "Grossesse de localisation indéterminée"],
    "48 h",
    "Dans une grossesse intra-utérine évolutive, l’hCG double environ toutes les 48 h. Une stagnation ou une ascension insuffisante évoque une GEU ou une grossesse non évolutive ; une décroissance franche, une fausse couche.",
    CNGOF, saisie=unique("+Doublement en 48 heures", "Doublement en 7 jours", "Stagnation", "Baisse de moitié en 48 heures")))
C(Carte("gu-gli", "25-07", "prises-en-charge", "Grossesse de localisation indéterminée", "truefalse", 3,
    "Vrai ou faux sur la grossesse de localisation indéterminée",
    ["hCG à 48 h et échographie"],
    ["Patiente stable", "Consignes de reconsultation"],
    "Surveillance",
    "hCG positive sans grossesse visible : chez une patiente stable, contrôle de l’hCG à 48 h et nouvelle échographie, avec consignes écrites de reconsultation en urgence.",
    NICE, saisie=vrai_faux("V Un contrôle de l’hCG à 48 h est indiqué | Un contrôle de l’hCG est inutile", "F Une cœlioscopie est systématique | Une cœlioscopie n’est pas systématique", "V La patiente reçoit des consignes de reconsultation | La patiente sort sans consigne",
                           "F Un méthotrexate est donné d’emblée | Le méthotrexate n’est pas donné d’emblée")))
C(Carte("gu-preop", "25-08", "biologie", "Bilan préopératoire de la GEU", "multi", 2,
    "Bilan biologique préopératoire d’une GEU ?",
    ["Groupe ABO-Rh, RAI, NFS, hémostase"],
    ["Risque hémorragique", "Immunoprophylaxie"],
    "Préopératoire",
    "Bilan : groupe ABO, Rhésus (deux déterminations), RAI, NFS-plaquettes, hémostase, hCG de référence ; ionogramme et fonction rénale si méthotrexate envisagé.",
    CNGOF, saisie=multiple("+Groupe ABO-Rhésus", "+RAI", "+NFS et plaquettes", "+Bilan d’hémostase", "Sérologie toxoplasmose en urgence", "Dosage de la TSH")))
C(Carte("gu-chir", "25-09", "prises-en-charge", "Chirurgie de la GEU", "sort", 3,
    "Range chaque situation : salpingectomie ou salpingotomie ?",
    ["Trompe controlatérale saine : salpingectomie"],
    ["Cœlioscopie", "Conservateur si trompe controlatérale altérée"],
    "Trompe controlatérale",
    "La cœlioscopie est la voie de référence. Salpingectomie si trompe controlatérale saine, rupture, saignement incontrôlé, récidive homolatérale ou absence de désir de grossesse. Salpingotomie si trompe controlatérale absente ou pathologique avec désir de grossesse, avec surveillance de l’hCG.",
    CNGOF, saisie=tri("Salpingectomie", "Salpingotomie", a=["Trompe controlatérale saine", "Hémorragie incontrôlable", "Récidive homolatérale"],
                      b=["Trompe controlatérale absente et désir de grossesse", "Trompe unique à préserver"])))
C(Carte("gu-info", "25-10", "prises-en-charge", "Information avant chirurgie", "multi", 3,
    "Informations à donner avant la cœlioscopie pour GEU ?",
    ["Salpingectomie possible, laparotomie, transfusion, suivi hCG"],
    ["Consentement éclairé", "Fertilité ultérieure"],
    "Consentement",
    "Informer sur le geste (conservateur ou radical), le risque de salpingectomie peropératoire, de conversion en laparotomie, de transfusion, la surveillance de l’hCG après traitement conservateur, la fertilité et le risque de récidive.",
    CNGOF, saisie=multiple("+Possible salpingectomie", "+Conversion en laparotomie", "+Transfusion", "+Suivi de l’hCG si traitement conservateur", "Hystérectomie", "Stérilisation tubaire bilatérale systématique")))
C(Carte("gu-info2", "25-10", "complications", "Trophoblaste persistant", "recall", 4,
    "Complication à surveiller par l’hCG après salpingotomie ?",
    ["Trophoblaste persistant", "Persistance trophoblastique", "Rétention trophoblastique"],
    ["hCG jusqu’à négativation", "Traitement médical"],
    "Complication biologique",
    "Après salpingotomie, du trophoblaste peut persister : l’hCG est surveillée jusqu’à négativation et une persistance se traite par méthotrexate.",
    CNGOF))
C(Carte("gu-mtx", "25-11", "medicaments", "Méthotrexate dans la GEU", "multi", 2,
    "Conditions d’un traitement par méthotrexate de la GEU ?",
    ["Stable, hCG < 5 000, pas d’activité cardiaque"],
    ["Injection intramusculaire unique", "Patiente compliante"],
    "Critères",
    "Méthotrexate IM (1 mg/kg ou 50 mg/m²) si patiente stable et peu douloureuse, hCG < 5 000 UI/L, hématosalpinx < 4 cm, pas d’activité cardiaque embryonnaire, pas d’hémopéritoine important, suivi possible et consentement.",
    CNGOF, saisie=multiple("+Hémodynamique stable", "+hCG inférieure à 5 000 UI/L", "+Pas d’activité cardiaque", "+Suivi possible", "Hémopéritoine abondant", "Thrombopénie sévère")))
C(Carte("gu-mtx2", "25-11", "medicaments", "Surveillance après méthotrexate", "truefalse", 3,
    "Vrai ou faux sur le méthotrexate dans la GEU",
    ["hCG jusqu’à négativation"],
    ["Augmentation possible à J4", "Contraception"],
    "Suivi",
    "Contre-indications : insuffisance hépatique ou rénale, cytopénie, allaitement. hCG à J4 et J7 puis hebdomadaire jusqu’à négativation ; une ascension transitoire à J4 est possible. Contraception pendant le suivi et quelques mois après (souvent 3 mois). Une expectative est possible si hCG basse et décroissante.",
    CNGOF, saisie=vrai_faux("V L’hCG est suivie jusqu’à négativation | L’hCG n’est plus suivie après l’injection", "V Une hausse transitoire de l’hCG à J4 est possible | Une hausse de l’hCG à J4 signe l’échec",
                            "F L’insuffisance rénale n’est pas une contre-indication | L’insuffisance rénale est une contre-indication", "V Une abstention est possible si hCG basse et décroissante | Une abstention est impossible"),
    precisions=[P("Voie d’administration du méthotrexate ?", ["Intramusculaire", "IM"])]))
C(Carte("gu-antid", "25-12", "medicaments", "Prévention anti-D", "recall", 1,
    "Prévention chez une patiente Rhésus négatif traitée pour GEU ?",
    ["Immunoglobulines anti-D", "Anti-D", "Rhophylac"],
    ["Dans les 72 heures", "Si conjoint non Rhésus négatif"],
    "Rhésus négatif",
    "Toute patiente Rhésus négatif (conjoint Rhésus positif ou inconnu) reçoit des immunoglobulines anti-D dans les 72 heures, quel que soit le traitement de la GEU.",
    CNGOF_RH, precisions=[P("Délai d’injection ?", ["72 heures", "72 h"])]))
C(Carte("gu-prev", "25-12", "prises-en-charge", "Prévention secondaire de la GEU", "multi", 2,
    "Mesures de prévention secondaire après une GEU ?",
    ["Échographie précoce, arrêt du tabac, dépistage Chlamydia"],
    ["Récidive 10 à 15 %", "Avenir obstétrical"],
    "Récidive",
    "Le risque de récidive est d’environ 10 à 15 %. Prochaine grossesse : hCG et échographie précoces. Arrêt du tabac, dépistage et traitement des IST (Chlamydia), contraception adaptée.",
    CNGOF, saisie=multiple("+Échographie précoce à la prochaine grossesse", "+Arrêt du tabac", "+Dépistage de Chlamydia", "Ligature tubaire", "Contre-indication définitive à la grossesse")))

LOT.combos += [
    ("Diagnostic de GEU", ["gu-clin", "gu-exam", "gu-echo", "gu-seuil", "gu-cinetique"]),
    ("Traitement de GEU", ["gu-chir", "gu-mtx", "gu-mtx2", "gu-antid"]),
]

# --- variantes 2026-12 ---
C(Carte("gu-v-urg", "025-05", "prises-en-charge", "GEU rompue", "single", 5,
    "Retard de règles, douleur pelvienne, scapulalgie, pouls 120, PA 80/50. Conduite ?",
    ["Chirurgie en urgence"],
    ["Hémopéritoine", "Instabilité", "Bloc"],
    "Rupture",
    "Signes de rupture : choc hémorragique, défense, scapulalgie, cri du Douglas, hémopéritoine à l’échographie. Prise en charge : deux voies veineuses, remplissage, groupe-Rhésus-RAI, chirurgie en urgence (cœlioscopie ou laparotomie si choc sévère), salpingectomie le plus souvent.",
    CNGOF, saisie=unique("+Chirurgie en urgence", "Méthotrexate IM", "Échographie de contrôle à 48 h", "Dosage d’hCG répété")))
C(Carte("gu-v-def", "025-01", "maladies", "Définition de la GEU", "truefalse", 5,
    "Grossesse extra-utérine : vrai ou faux ?",
    ["Nidation hors utérus, surtout tubaire"],
    ["Implantation", "Ampoule", "Ectopique"],
    "Définition",
    "GEU : implantation de l’œuf hors de la cavité utérine, dans la trompe dans plus de 95 % des cas (surtout l’ampoule), plus rarement ovaire, abdomen, col, cicatrice de césarienne. Facteurs de risque : antécédent d’infection génitale, de GEU, de chirurgie tubaire, tabac, PMA, DIU ; souvent aucun.",
    CNGOF, saisie=vrai_faux("V La GEU est une nidation hors de la cavité utérine | La GEU est une nidation dans la cavité utérine",
                            "V La trompe est le siège le plus fréquent | L’ovaire est le siège le plus fréquent",
                            "F Une GEU suppose un antécédent de salpingite | Une GEU survient souvent sans antécédent connu")))
C(Carte("gu-v-info", "025-10", "prises-en-charge", "Information avant chirurgie de GEU", "single", 6,
    "Avant salpingotomie pour GEU, surveillance à annoncer ?",
    ["hCG jusqu’à négativation"],
    ["Trophoblaste", "Persistance", "Hebdomadaire"],
    "Conservation tubaire",
    "Information avant chirurgie : cœlioscopie, possible conversion en laparotomie, salpingectomie ou salpingotomie, transfusion éventuelle. Après traitement conservateur (salpingotomie), surveillance de l’hCG jusqu’à négativation (risque de trophoblaste persistant), méthotrexate si besoin.",
    CNGOF, saisie=unique("+hCG jusqu’à négativation", "Échographie pelvienne annuelle", "Hystéroscopie à un mois", "Cœlioscopie de contrôle à 6 mois")))
C(Carte("gu-v-mtx", "025-11", "medicaments", "Traitement médical de la GEU", "single", 6,
    "GEU non rompue, hCG 1 500 UI/L, patiente stable et observante. Traitement ?",
    ["Méthotrexate IM"],
    ["Antimétabolite", "Ambulatoire", "Injection"],
    "Peu symptomatique",
    "Méthotrexate IM (1 mg/kg ou 50 mg/m²) si patiente stable, peu symptomatique, hCG < 5 000 UI/L, pas d’activité cardiaque embryonnaire, hématosalpinx < 4 cm, suivi possible. Surveillance de l’hCG jusqu’à négativation, contraception pendant quelques mois.",
    CNGOF, saisie=unique("+Méthotrexate IM", "Salpingectomie en urgence", "Abstention sans suivi", "Misoprostol")))
C(Carte("gu-v-prev", "025-12", "prises-en-charge", "Mesures associées après une GEU", "truefalse", 6,
    "Mesures associées à la prise en charge d’une GEU : vrai ou faux ?",
    ["Anti-D si Rh négatif, échographie précoce"],
    ["Rhésus", "Récidive", "Tabac"],
    "Prévention",
    "Mesures associées : immunoglobulines anti-D chez la femme Rhésus négatif, échographie précoce lors de la grossesse suivante (risque de récidive), arrêt du tabac, dépistage et traitement de Chlamydia trachomatis, information sur la fertilité.",
    CNGOF_RH, saisie=vrai_faux("V Les immunoglobulines anti-D sont indiquées si Rhésus négatif | Les immunoglobulines anti-D sont indiquées si Rhésus positif",
                               "V Une échographie précoce est utile à la grossesse suivante | Une échographie tardive suffit à la grossesse suivante",
                               "F Le tabac n’influence pas le risque de récidive | Le tabac augmente le risque de récidive")))
C(Carte("gu-w-urg-echo", "025-05", "imagerie", "GEU rompue", "single", 6,
    "Suspicion de GEU, échographie : signe d’hémopéritoine abondant ?",
    ["Épanchement dans l’espace de Morison"],
    ["Hépatorénal", "Sang", "Flanc droit"],
    "Abondance du saignement",
    "Un épanchement dépassant le Douglas, notamment dans l’espace de Morison (hépatorénal), signe un hémopéritoine abondant : chirurgie urgente, même si la patiente paraît stable.",
    CNGOF, saisie=unique("+Épanchement dans l’espace de Morison", "Utérus vide", "Endomètre fin", "Kyste du corps jaune hémorragique non rompu")))
C(Carte("gu-w-urg-vf", "025-05", "signes", "GEU rompue", "truefalse", 6,
    "Signes de gravité d’une GEU : vrai ou faux ?",
    ["Choc, défense, scapulalgie"],
    ["Hémorragie", "Péritoine", "Douleur projetée"],
    "Hémopéritoine",
    "Signes de rupture : choc hémorragique, défense abdominale, scapulalgie (irritation phrénique), cri du Douglas, malaise ; ils imposent une chirurgie en urgence après mise en condition.",
    CNGOF, saisie=vrai_faux("V Une scapulalgie évoque un hémopéritoine | Une scapulalgie évoque une tendinite",
                            "V Une tachycardie peut précéder l’hypotension | L’hypotension précède la tachycardie",
                            "V Une patiente jeune compense longtemps | Une patiente jeune s’effondre dès la première minute")))
C(Carte("gu-w-def-fdr", "025-01", "maladies", "Facteurs de risque de GEU", "single", 6,
    "Principal facteur de risque de GEU ?",
    ["Antécédent d’infection génitale haute"],
    ["Salpingite", "Chlamydia", "Lésions tubaires"],
    "Atteinte tubaire",
    "Facteurs de risque de GEU : antécédent d’infection génitale haute (Chlamydia), de GEU, de chirurgie tubaire, tabac, AMP, âge > 35 ans, DIU (grossesse sous DIU).",
    CNGOF, saisie=unique("+Antécédent d’infection génitale haute", "Multiparité", "Contraception orale", "Allaitement maternel prolongé au-delà de six mois")))
C(Carte("gu-w-info-salpingect", "025-10", "prises-en-charge", "Information avant chirurgie", "single", 6,
    "Avant cœlioscopie pour GEU, conversion possible à annoncer ?",
    ["Laparotomie"],
    ["Ouverture", "Hémorragie", "Voie d’abord"],
    "Changement de voie",
    "Avant la chirurgie : informer de la possibilité de salpingectomie, de conversion en laparotomie, de transfusion, et de la surveillance de l’hCG en cas de traitement conservateur.",
    CNGOF, saisie=unique("+Laparotomie", "Hystérectomie d’hémostase", "Ovariectomie bilatérale", "Césarienne")))
C(Carte("gu-w-info-fertilite", "025-10", "prises-en-charge", "Information après GEU", "single", 6,
    "Après salpingectomie pour GEU, trompe controlatérale saine : fertilité ?",
    ["Peu modifiée"],
    ["Trompe restante", "Grossesse spontanée", "Pronostic"],
    "Une trompe suffit",
    "Avec une trompe controlatérale saine, la fertilité spontanée après salpingectomie est proche de celle après salpingotomie ; risque de récidive de GEU à expliquer.",
    CNGOF, saisie=unique("+Peu modifiée", "Abolie", "Possible par FIV et non spontanément", "Diminuée de 90 % définitivement")))
C(Carte("gu-w-mtx-ci", "025-11", "medicaments", "Méthotrexate dans la GEU", "single", 6,
    "Contre-indication au méthotrexate dans une GEU ?",
    ["Activité cardiaque embryonnaire"],
    ["Échographie", "Embryon", "Échec"],
    "Grossesse évolutive",
    "Méthotrexate possible si patiente stable, observante, hCG < 5 000 UI/L, masse < 4 cm sans activité cardiaque, bilan hépatique, rénal et NFS normaux.",
    CNGOF, saisie=unique("+Activité cardiaque embryonnaire", "hCG à 1 000 UI/L", "Âge de 25 ans", "Absence d’épanchement dans le cul-de-sac de Douglas")))
C(Carte("gu-w-mtx-suivi", "025-11", "prises-en-charge", "Méthotrexate dans la GEU", "single", 6,
    "Après méthotrexate pour GEU : surveillance de l’hCG ?",
    ["Jusqu’à négativation"],
    ["Cinétique", "Décroissance", "J4-J7"],
    "Échec possible",
    "Après méthotrexate : hCG à J4 puis J7 (baisse attendue ≥ 15 %), puis hebdomadaire jusqu’à négativation ; contraception pendant 3 mois ; consulter en urgence en cas de douleur.",
    CNGOF, saisie=unique("+Jusqu’à négativation", "Une fois à J1", "Pas de surveillance", "Chaque année pendant cinq ans")))
C(Carte("gu-w-antid-dose", "025-12", "medicaments", "Prévention anti-D", "single", 6,
    "GEU, patiente Rhésus négatif : délai d’injection des anti-D ?",
    ["Dans les 72 heures"],
    ["Allo-immunisation", "Rhésus", "Fenêtre"],
    "Délai",
    "Toute patiente RhD négatif ayant une GEU reçoit des immunoglobulines anti-D dans les 72 heures, sauf si le conjoint est RhD négatif de façon certaine.",
    CNGOF_RH, saisie=unique("+Dans les 72 heures", "Dans l’heure", "Dans les 2 semaines", "Au cours de la grossesse suivante seulement")))
C(Carte("gu-w-prev-echo", "025-12", "prises-en-charge", "Prévention secondaire", "single", 6,
    "Grossesse suivante après une GEU : examen précoce recommandé ?",
    ["Échographie précoce"],
    ["Localisation", "Récidive", "5-6 SA"],
    "Vérifier la localisation",
    "Après une GEU, toute nouvelle grossesse justifie une échographie précoce pour vérifier la localisation intra-utérine ; arrêt du tabac, dépistage des IST.",
    CNGOF, saisie=unique("+Échographie précoce", "IRM pelvienne", "Hystéroscopie", "Cœlioscopie diagnostique")))
C(Carte("gu-w-exam-hcg", "025-06", "biologie", "Examens devant une GEU", "single", 6,
    "Douleur pelvienne et métrorragies chez une femme en âge de procréer : premier examen ?",
    ["hCG plasmatique"],
    ["Grossesse", "Dosage", "Quantitatif"],
    "Test de grossesse",
    "Devant toute douleur pelvienne ou métrorragie chez une femme en âge de procréer, doser l’hCG ; si positive, échographie endovaginale.",
    CNGOF, saisie=unique("+hCG plasmatique", "CA 125", "ECBU", "Scanner abdominopelvien injecté")))
C(Carte("gu-w-exam-echo", "025-06", "imagerie", "Examens devant une GEU", "single", 6,
    "Signe échographique le plus spécifique de GEU ?",
    ["Sac latéro-utérin avec embryon"],
    ["Annexe", "Activité cardiaque", "Ectopique"],
    "Visualisation directe",
    "Signe direct : sac gestationnel extra-utérin avec vésicule vitelline ou embryon. Signes indirects : utérus vide avec hCG au-dessus du seuil, masse latéro-utérine, épanchement.",
    CNGOF, saisie=unique("+Sac latéro-utérin avec embryon", "Utérus vide", "Endomètre épais", "Kyste ovarien fonctionnel avec endomètre épais")))
C(Carte("gu-w-chir-tomie", "025-09", "prises-en-charge", "Traitement chirurgical", "single", 6,
    "GEU chez une patiente à trompe controlatérale absente, désir de grossesse : geste ?",
    ["Salpingotomie"],
    ["Conservation", "Trompe unique", "Fertilité"],
    "Traitement conservateur",
    "La salpingotomie (conservatrice) est préférée si la trompe controlatérale est absente ou pathologique et que la patiente désire une grossesse ; sinon, salpingectomie.",
    CNGOF, saisie=unique("+Salpingotomie", "Salpingectomie", "Hystérectomie", "Annexectomie bilatérale")))
C(Carte("gu-w-clin-diff", "025-04", "maladies", "Diagnostic différentiel", "single", 6,
    "hCG positive, métrorragies, utérus contenant un sac sans embryon à 9 SA : diagnostic ?",
    ["Grossesse arrêtée"],
    ["Œuf clair", "Intra-utérin", "Arrêt"],
    "Localisation utérine",
    "Un sac intra-utérin sans embryon au-delà du seuil (œuf clair) signe une grossesse arrêtée ; la GEU se caractérise par un utérus vide avec hCG au-dessus du seuil de visibilité.",
    CNGOF, saisie=unique("+Grossesse arrêtée", "GEU", "Môle hydatiforme complète", "Kyste du corps jaune")))
C(Carte("gu-w-clin-pauvre", "025-04", "signes", "Clinique de la GEU", "single", 6,
    "GEU non rompue : présentation fréquente ?",
    ["Tableau pauvre"],
    ["Retard de règles", "Saignements", "Douleur modérée"],
    "Peu de signes",
    "La GEU non rompue est souvent pauvre : retard de règles, métrorragies sépia, douleur pelvienne modérée ; l’examen peut être normal. Penser GEU devant toute femme en âge de procréer.",
    CNGOF, saisie=unique("+Tableau pauvre", "Choc", "Fièvre élevée", "Hématémèse et méléna")))
C(Carte("gu-w-hcg-cin", "025-07", "biologie", "Cinétique de l’hCG", "single", 6,
    "Grossesse de localisation indéterminée, hCG en plateau à 48 h : interprétation ?",
    ["Grossesse non évolutive"],
    ["Plateau", "Doublement", "48 heures"],
    "Cinétique anormale",
    "Une hCG qui ne double pas en 48 h (plateau ou faible hausse) évoque une grossesse non évolutive, intra- ou extra-utérine ; une décroissance évoque un arrêt ; corréler à l’échographie.",
    CNGOF, saisie=unique("+Grossesse non évolutive", "Grossesse intra-utérine normale", "Grossesse gémellaire", "Erreur de laboratoire")))
C(Carte("gu-w-preop", "025-08", "biologie", "Bilan préopératoire", "single", 6,
    "GEU opérée en urgence : examen immunohématologique indispensable ?",
    ["Groupe ABO-Rh et RAI"],
    ["Transfusion", "Anti-D", "Hémorragie"],
    "Sécurité transfusionnelle",
    "Bilan préopératoire : groupe ABO-RhD (deux déterminations), RAI, NFS, hémostase ; il sert aussi à la prévention de l’allo-immunisation anti-D.",
    CNGOF, saisie=unique("+Groupe ABO-Rh et RAI", "Sérologie toxoplasmose", "Caryotype", "Électrophorèse de l’hémoglobine")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("gu-y-in1", "025-10", "prises-en-charge", "Information avant cœlioscopie", "truefalse", 5,
    "Information avant cœlioscopie pour grossesse extra-utérine : vrai ou faux ?",
    ["Vrai"],
    ["Geste", "Trompe", "Avenir"],
    "Information",
    "On informe sur le geste (cœlioscopie, conversion possible en laparotomie, risque de salpingectomie peropératoire, transfusion), sur la surveillance de l’hCG après traitement conservateur (méthotrexate si besoin) et sur le risque de récidive.",
    CNGOF, saisie=vrai_faux("V Une salpingectomie peropératoire est possible | Le geste conservateur est garanti d’avance",
                            "V Le risque de récidive de GEU est expliqué | La chirurgie supprime le risque de récidive de GEU",
                            "V Un méthotrexate peut compléter un traitement conservateur | Un méthotrexate est contre-indiqué après salpingotomie")))
C(Carte("gu-y-in2", "025-10", "prises-en-charge", "Fertilité après GEU", "single", 5,
    "Trompe controlatérale saine : fertilité spontanée après salpingectomie comparée à la salpingotomie ?",
    ["Proche"],
    ["Essais", "Comparaison", "Trompe restante"],
    "Pronostic",
    "Avec une trompe controlatérale saine, la fertilité spontanée après salpingectomie est proche de celle obtenue après salpingotomie (essais randomisés) ; la salpingotomie expose au trophoblaste persistant.",
    CNGOF_RH, saisie=unique("+Proche", "Effondrée, FIV indispensable", "Nettement supérieure", "Nulle sans chirurgie réparatrice")))
C(Carte("gu-y-in3", "025-10", "prises-en-charge", "Après traitement conservateur", "single", 5,
    "Après salpingotomie pour GEU : pourquoi suivre l’hCG jusqu’à négativation ?",
    ["Trophoblaste persistant"],
    ["Résidu", "Tissu", "Décroissance"],
    "Surveillance",
    "Après traitement conservateur (salpingotomie), l’hCG est suivie jusqu’à négativation pour dépister un trophoblaste persistant, traité par méthotrexate.",
    CNGOF, saisie=unique("+Trophoblaste persistant", "Grossesse intra-utérine associée", "Infection du site opératoire", "Récidive controlatérale immédiate")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("gu-z-ex1", "025-06", "imagerie", "Signes échographiques", "truefalse", 5,
    "Échographie endovaginale et GEU : vrai ou faux ?",
    ["Vrai"],
    ["Vitellus", "Cœur", "Anneau"],
    "Échographie",
    "Un sac gestationnel extra-utérin avec vésicule vitelline ou embryon avec activité cardiaque est pathognomonique ; l’anneau tubaire et l’hématosalpinx sont évocateurs ; la cœlioscopie diagnostique n’est plus systématique.",
    CNGOF, saisie=vrai_faux("V Un embryon avec activité cardiaque hors de l’utérus est pathognomonique | Un embryon hors de l’utérus est un aspect normal",
                            "V L’anneau tubaire est évocateur | L’anneau tubaire écarte une GEU",
                            "V La cœlioscopie diagnostique n’est plus systématique | La cœlioscopie diagnostique est indispensable")))
C(Carte("gu-z-ex2", "025-06", "biologie", "Femme en âge de procréer", "single", 4,
    "Métrorragies après 6 semaines d’aménorrhée : dosage à faire d’abord ?",
    ["hCG plasmatique quantitative"],
    ["Grossesse", "Hormone", "Sang"],
    "Réflexe",
    "Devant toute douleur pelvienne ou métrorragie chez une femme en âge de procréer, on dose l’hCG (plasmatique quantitative) pour rechercher une grossesse, puis échographie endovaginale.",
    NICE, saisie=unique("+hCG plasmatique quantitative", "Scanner abdominopelvien injecté", "CA 125 sérique", "Coloscopie")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("gu-h-mtx1", "025-11", "medicaments", "GEU : méthotrexate et contraception", "truefalse", 5,
    "Méthotrexate pour GEU : vrai ou faux ?",
    ["Contraception pendant le suivi"],
    ["Tératogène", "hCG"],
    "Après traitement",
    "Méthotrexate IM si patiente stable, observante, hCG < 5 000 UI/L, pas d’activité cardiaque embryonnaire ; surveillance de l’hCG jusqu’à négativation ; contraception pendant quelques mois (tératogène), pas d’AINS ni d’alcool.",
    CNGOF, saisie=vrai_faux("V Une contraception est prescrite après le traitement | Une grossesse est autorisée dès la fin du traitement",
                          "V Une patiente peu observante n’est pas candidate | Une patiente peu observante reste candidate",
                          "F Les AINS sont recommandés contre la douleur | Les AINS sont évités sous méthotrexate")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("gu-g-chi1", "025-09", "methodologie", "GEU : salpingotomie et suivi", "single", 5,
    "Après salpingotomie pour GEU : surveillance ?",
    ["hCG jusqu’à négativation"],
    ["Trophoblaste", "Persistance"],
    "Suivi",
    "Cœlioscopie : voie de référence. Salpingectomie si trompe controlatérale saine ou GEU volumineuse ; salpingotomie si trompe controlatérale absente ou pathologique et que la patiente désire une grossesse, avec surveillance de l’hCG jusqu’à négativation (trophoblaste persistant).",
    CNGOF, saisie=unique("+hCG jusqu’à négativation", "Échographie à 6 mois", "Hystérosalpingographie à J8", "Simple consultation à 1 an")))
C(Carte("gu-g-def1", "025-01", "etiologies", "GEU : facteurs de risque", "multi", 5,
    "Facteurs de risque de grossesse extra-utérine ?",
    ["Antécédent de salpingite", "Tabac", "Antécédent de GEU"],
    ["Trompe", "Nidation"],
    "Définition",
    "GEU : nidation de l’œuf hors de la cavité utérine, le plus souvent tubaire (ampoule) ; rarement ovarienne, abdominale, cervicale ou sur cicatrice de césarienne. Facteurs de risque : infection génitale haute, tabac, antécédent de GEU ou de chirurgie tubaire, DIU, AMP.",
    CNGOF, saisie=multiple("+Antécédent de salpingite", "+Tabac", "+Antécédent de GEU", "Multiparité", "Contraception œstroprogestative")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("gu-e-rh1", "025-08", "biologie", "Groupe et prévention anti-D", "single", 5,
    "GEU chez une femme Rh négatif : intérêt du groupage ?",
    ["Prévention de l’allo-immunisation"],
    ["Anti-D", "Rhésus", "Immunoglobulines"],
    "Intérêt",
    "Le groupe ABO-Rh (deux déterminations) et la RAI servent à la transfusion éventuelle et à la prévention de l’allo-immunisation anti-D chez la femme Rh négatif.",
    CNGOF_RH, saisie=unique("+Prévention de l’allo-immunisation", "Choix de l’anesthésie", "Datation de la grossesse", "Dosage des hCG")))
C(Carte("gu-e-mtx1", "025-08", "biologie", "Bilan avant méthotrexate", "single", 5,
    "GEU traitée par méthotrexate : bilan biologique ajouté ?",
    ["Fonctions rénale et hépatique"],
    ["Toxicité", "Élimination", "Avant injection"],
    "Bilan",
    "Avant méthotrexate : NFS, fonction rénale (créatinine) et bilan hépatique (transaminases), en plus du groupe-Rh, de la RAI et des hCG.",
    CNGOF, saisie=unique("+Fonctions rénale et hépatique", "Lipase", "Sérologie VIH", "Troponine")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("gu-b-geu1", "025-05", "prises-en-charge", "GEU rompue", "single", 4,
    "GEU avec choc hémorragique : traitement ?",
    ["Chirurgie en urgence"],
    ["Hémopéritoine", "Laparotomie"],
    "Geste",
    "Signes de GEU rompue : douleur intense, irritation phrénique (scapulalgie), défense, hémopéritoine, malaise, signes de choc : ils imposent une chirurgie en urgence après mise en condition, même si la patiente paraît stable ; cœlioscopie, laparotomie si choc sévère ou selon l’état.",
    CNGOF, saisie=unique("+Chirurgie en urgence", "Méthotrexate intramusculaire et surveillance", "Surveillance du taux d’hCG à 48 heures", "Échographie de contrôle le lendemain")))
C(Carte("gu-b-geu2", "025-05", "signes", "Irritation phrénique", "single", 5,
    "GEU : scapulalgie, signification ?",
    ["Hémopéritoine"],
    ["Diaphragme", "Épaule"],
    "Mécanisme",
    "La scapulalgie traduit une irritation phrénique par l’hémopéritoine : GEU rompue.",
    CNGOF, saisie=unique("+Hémopéritoine", "Infarctus du myocarde associé", "Tendinopathie de l’épaule", "Pneumothorax spontané")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("gu-n-dia1", "025-04", "maladies", "GEU paucisymptomatique", "single", 4,
    "GEU : forme trompeuse classique ?",
    ["Pseudo-gastro-entérite"],
    ["Pauci", "Examen normal"],
    "Piège",
    "La GEU peut être paucisymptomatique, l’examen peut être normal, ou mimer une gastro-entérite (diarrhée, vomissements). Diagnostic différentiel : fausse couche, kyste lutéal hémorragique, torsion d’annexe, appendicite, salpingite. La GEU se caractérise par un utérus vide avec hCG au-dessus du seuil de visibilité.",
    CNGOF, saisie=unique("+Pseudo-gastro-entérite", "Pseudo-angine", "Pseudo-migraine", "Pseudo-cystite")))
C(Carte("gu-n-dia2", "025-04", "maladies", "Kyste lutéal hémorragique", "single", 5,
    "Douleur pelvienne, hCG positive, grossesse intra-utérine : diagnostic différentiel ?",
    ["Kyste lutéal hémorragique"],
    ["Corps jaune", "Ovaire"],
    "Différentiel",
    "Avec une grossesse intra-utérine visible, une douleur pelvienne avec épanchement peut venir d’un kyste lutéal hémorragique (corps jaune).",
    NICE, saisie=unique("+Kyste lutéal hémorragique", "GEU", "Môle hydatiforme", "Endométriome ovarien rompu")))
C(Carte("gu-n-hcg1", "025-07", "biologie", "Seuil de visibilité", "single", 4,
    "hCG au-dessus du seuil, utérus vide à l’échographie endovaginale : orientation ?",
    ["GEU"],
    ["1 500", "Vacuité"],
    "Interprétation",
    "Au-dessus du seuil de visibilité (≈ 1 500 UI/L, jusqu’à 3 500 selon les sources), une grossesse intra-utérine devrait être visible ; un utérus vide oriente alors vers une GEU. Sous le seuil : grossesse de localisation indéterminée, contrôle à 48 h : une ascension insuffisante évoque une GEU, une décroissance un arrêt de grossesse.",
    CNGOF, saisie=unique("+GEU", "Grossesse intra-utérine débutante", "Môle", "Faux positif")))
C(Carte("gu-n-hcg2", "025-07", "biologie", "Cinétique de l’hCG", "single", 5,
    "Grossesse de localisation indéterminée : hCG qui baisse à 48 h ?",
    ["Arrêt de grossesse"],
    ["Cinétique", "Contrôle"],
    "Interprétation",
    "Une décroissance de l’hCG évoque un arrêt de grossesse (fausse couche ou GEU en régression) ; une ascension insuffisante évoque une GEU ; un doublement en 48 h une grossesse évolutive.",
    NICE, saisie=unique("+Arrêt de grossesse", "Grossesse gémellaire", "Môle hydatiforme", "Grossesse évolutive normale")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("gu-r-evo2", "025-02", "sante-publique", "GEU et mortalité", "single", 4,
    "Première cause de mortalité maternelle au premier trimestre ?",
    ["GEU"],
    ["Hémorragie", "Trimestre"],
    "Épidémiologie",
    "La grossesse extra-utérine rompue est la première cause de mortalité maternelle au premier trimestre.",
    CNGOF, saisie=unique("+GEU", "Embolie pulmonaire", "Môle hydatiforme", "Pyélonéphrite")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("gu-n2-geu1", "025-04", "imagerie", "Utérus vide et hCG", "unique", 3,
    "hCG au-dessus du seuil de visibilité, utérus vide : diagnostic ?",
    ["Grossesse extra-utérine"],
    ["Grossesse", "Échographie"],
    "Diagnostic",
    "La GEU se caractérise par un utérus vide avec hCG au-dessus du seuil de visibilité (≈ 1 500 UI/L) ; elle peut être pauci-symptomatique, l’examen peut être normal ; penser GEU devant toute femme en âge de procréer avec douleur pelvienne ou métrorragies. Un sac intra-utérin sans embryon au-delà du seuil évoque une grossesse arrêtée.",
    CNGOF, saisie=unique("+Grossesse extra-utérine", "Grossesse intra-utérine évolutive", "Môle hydatiforme", "Kyste lutéal simple")))

# --- couverture 2026-12 (vague 25) ---

# --- couverture 2026-12 (vague 26) ---
C(Carte("gu-r2-chi1", "025-09", "prises-en-charge", "GEU : chirurgie", "truefalse", 3,
    "Traitement chirurgical de la GEU : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Trompe", "Cœlioscopie"],
    "Chirurgie",
    "La cœlioscopie est la voie de référence. Traitement conservateur (salpingotomie) si la patiente désire une grossesse et que la trompe controlatérale est pathologique, avec surveillance des hCG (risque de trophoblaste persistant) ; sinon radical (salpingectomie). Laparotomie si instabilité hémodynamique majeure.",
    CNGOF, saisie=vrai_faux("V Cœlioscopie de référence | Laparotomie de référence", "V Conservateur : surveiller les hCG | Conservateur : hCG inutiles", "V Salpingectomie : traitement radical | Salpingotomie : traitement radical")))

# --- couverture 2026-12 (vague 27) ---

# --- couverture 2026-12 (vague 29) ---
C(Carte("gu-w2-evo1", "025-02", "complications", "Évolution naturelle de la GEU", "multiple", 3,
    "Évolutions naturelles possibles d’une grossesse extra-utérine ?",
    ["Résorption spontanée", "Avortement tubo-abdominal", "Rupture tubaire avec hémopéritoine", "Hématosalpinx"],
    ["Trompe", "Premier trimestre"],
    "Histoire naturelle",
    "Évolution naturelle de la GEU : résorption spontanée (régression des hCG), avortement tubo-abdominal, hématosalpinx, rupture tubaire avec hémopéritoine et choc hémorragique. La grossesse extra-utérine rompue est la première cause de mortalité maternelle au premier trimestre.",
    CNGOF, saisie=multiple("+Résorption spontanée", "+Avortement tubo-abdominal", "+Rupture tubaire avec hémopéritoine", "+Hématosalpinx", "Évolution vers une grossesse intra-utérine", "Transformation en môle hydatiforme")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("gu-z2-mtx1", "025-11", "prises-en-charge", "Surveillance après méthotrexate pour GEU", "truefalse", 2,
    "GEU sous méthotrexate : critères de suivi, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Trompe"],
    "Suivi",
    "Critères : patiente stable, hCG < 5 000 UI/L, hématosalpinx < 4 cm, pas d’activité cardiaque, pas d’hémopéritoine important, suivi possible. hCG à J4 et J7 (baisse attendue ≥ 15 % entre J4 et J7), puis hebdomadaire jusqu’à négativation ; consulter en urgence en cas de douleur ; contraception pendant le suivi et grossesse différée de quelques mois.",
    CNGOF, saisie=vrai_faux("V Baisse ≥ 15 % entre J4 et J7 | Baisse ≥ 90 % entre J4 et J7", "V Hématosalpinx < 4 cm | Hématosalpinx > 8 cm", "V Urgence si douleur | Douleur sans conséquence")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("gu-a3-fdr1", "025-01", "etiologies", "Facteurs de risque de GEU", "multiple", 2,
    "Grossesse extra-utérine : terrains favorisants ?",
    ["Grossesse sous DIU", "Tabagisme", "Chirurgie tubaire"],
    ["Trompe", "Nidation"],
    "Risque",
    "Facteurs de risque de GEU : antécédent d’infection génitale haute, tabac, antécédent de GEU, chirurgie tubaire, grossesse sous DIU, AMP. Localisation surtout tubaire (ampullaire), rarement ovarienne, abdominale ou sur cicatrice de césarienne.",
    CNGOF, saisie=multiple("+Grossesse sous DIU", "+Tabagisme", "+Chirurgie tubaire", "Multiparité sans antécédent", "Contraception œstroprogestative bien prise")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("gu-b3-bio1", "025-08", "biologie", "GEU : groupe en deux déterminations", "unique", 2,
    "Bilan préopératoire de GEU : nombre de déterminations du groupe sanguin ?",
    ["Deux"],
    ["Chirurgie", "Transfusion"],
    "Nombre",
    "Bilan préopératoire de GEU : groupe ABO-Rh en deux déterminations et RAI (transfusion éventuelle, prévention de l’allo-immunisation si Rh négatif), NFS, hémostase, hCG de référence ; si méthotrexate : fonctions rénale et hépatique (créatinine, transaminases).",
    CNGOF, saisie=unique("+Deux", "Une", "Trois", "Quatre")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("gu-g3-bilmtx1", "025-08", "biologie", "GEU : surveillance du méthotrexate", "unique", 2,
    "GEU traitée par méthotrexate : examen de suivi de l’efficacité ?",
    ["Dosages répétés de β-hCG"],
    ["Grossesse", "Suivi"],
    "Suivi",
    "GEU et méthotrexate : bilan préalable (NFS, créatinine, transaminases, groupe Rh, RAI), dosage de β-hCG à J4 et J7 (baisse ≥ 15 % entre J4 et J7 attendue) puis hebdomadaire jusqu’à négativation ; échec : seconde injection ou cœlioscopie.",
    CNGOF, saisie=unique("+Dosages répétés de β-hCG", "Échographie quotidienne", "Progestéronémie hebdomadaire", "Numération plaquettaire hebdomadaire")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("gu-k3-def1", "025-01", "maladies", "GEU : définition et risque", "truefalse", 2,
    "Œuf implanté hors de l’utérus, sièges et facteurs de risque : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Trompe"],
    "GEU",
    "GEU : implantation de l’œuf hors de la cavité utérine, surtout ampullaire (tubaire), rarement ovarienne, abdominale ou sur cicatrice de césarienne ; facteurs de risque : antécédent d’infection génitale haute (Chlamydia), de GEU, de chirurgie tubaire, tabac, DIU, PMA, âge > 35 ans.",
    CNGOF, saisie=vrai_faux("V Localisation surtout ampullaire | Localisation surtout ovarienne", "V Chlamydia : facteur de risque | Chlamydia : facteur protecteur", "F Tabac sans lien | Tabac : facteur de risque")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("gu-m3-bil1", "025-08", "biologie", "GEU : bilan préopératoire", "truefalse", 2,
    "Bilan d’une grossesse extra-utérine : vrai ou faux ?",
    ["Vrai/Faux"],
    ["GEU", "hCG"],
    "Bilan",
    "Bilan biologique : hCG de référence, NFS, groupe sanguin, Rhésus et RAI (le groupe et la RAI servent à la transfusion éventuelle et à la prévention de l’allo-immunisation anti-D chez la femme Rh négatif) ; fonction rénale et bilan hépatique si méthotrexate envisagé ; suivi du méthotrexate : hCG à J4 et J7 (baisse ≥ 15 % entre J4 et J7, sinon seconde injection) puis hebdomadaire jusqu’à négativation.",
    CNGOF, saisie=vrai_faux("V Fonction rénale si méthotrexate | Fonction rénale inutile si méthotrexate", "V Baisse ≥ 15 % entre J4 et J7 | Baisse ≥ 90 % entre J4 et J7", "F Suivi des hCG jusqu’à J7 seulement | Suivi des hCG jusqu’à négativation")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("gu-r3-dou1", "025-05", "signes", "GEU : signe d’hémopéritoine", "unique", 2,
    "Suspicion de GEU : signe d’examen évocateur d’hémopéritoine ?",
    ["Cri du Douglas"],
    ["Grossesse", "Hémorragie"],
    "Hémopéritoine",
    "GEU rompue : douleur pelvienne, cri du Douglas au toucher vaginal, défense, scapulalgie (irritation phrénique par l’hémopéritoine), signes de choc ; ils imposent une chirurgie en urgence après mise en condition, même si la patiente paraît stable ; échographie : épanchement dans le Douglas et l’espace de Morison.",
    CNGOF, saisie=unique("+Cri du Douglas", "Signe de Murphy", "Signe de Rovsing", "Signe du psoas")))
C(Carte("gu-r3-mtx1", "025-11", "prises-en-charge", "Après méthotrexate : délai de grossesse", "unique", 2,
    "Après méthotrexate pour GEU : délai conseillé avant une nouvelle grossesse ?",
    ["Quelques mois (environ 3)"],
    ["Grossesse", "Méthotrexate"],
    "Délai",
    "Traitement médical de la GEU par méthotrexate si patiente stable, hCG modérée, pas d’hémopéritoine important, observante ; surveillance de l’hCG à J4 et J7 puis hebdomadaire jusqu’à négativation ; contraception et grossesse différée de quelques mois (environ 3) en raison de l’effet antifolique.",
    CNGOF, saisie=unique("+Quelques mois (environ 3)", "Au moins deux ans de contraception", "Aucun délai", "1 semaine")))
C(Carte("gu-r3-chl1", "025-12", "prises-en-charge", "Après GEU : infection à traiter", "unique", 2,
    "Après une GEU : infection à rechercher et traiter ?",
    ["Chlamydia trachomatis"],
    ["Trompe", "Infection"],
    "Dépistage",
    "Mesures associées à la prise en charge d’une GEU : prévention de l’allo-immunisation par immunoglobulines anti-D si Rhésus négatif (sauf si le conjoint est RhD négatif de façon certaine), quel que soit le traitement de la GEU ; dépistage et traitement de Chlamydia trachomatis ; toute nouvelle grossesse justifie une échographie précoce pour vérifier la localisation.",
    CNGOF, saisie=unique("+Chlamydia trachomatis", "Toxoplasmose", "Cytomégalovirus", "Listeria monocytogenes")))
C(Carte("gu-r3-hcg1", "025-04", "biologie", "Douleur pelvienne : premier dosage", "unique", 2,
    "Femme en âge de procréer, douleur pelvienne aiguë : premier examen biologique ?",
    ["hCG"],
    ["Grossesse", "Douleur"],
    "Éliminer une GEU",
    "Penser GEU devant toute femme en âge de procréer avec douleur pelvienne ou métrorragies : dosage de l’hCG puis échographie endovaginale ; la GEU se caractérise par un utérus vide avec hCG au-dessus du seuil de visibilité ; un sac intra-utérin sans embryon au-delà du seuil évoque une grossesse arrêtée ; la GEU peut être pauci-symptomatique.",
    CNGOF, saisie=unique("+hCG", "CRP", "Lipase", "Ferritinémie")))
C(Carte("gu-r3-sac1", "025-07", "imagerie", "hCG au-dessus du seuil : image attendue", "unique", 2,
    "hCG au-dessus du seuil de visibilité : image intra-utérine attendue à l’échographie endovaginale ?",
    ["Sac gestationnel"],
    ["Grossesse", "Échographie"],
    "Seuil",
    "hCG : au-dessus du seuil de visibilité (environ 1 500, jusqu’à 3 500 selon les sources), une grossesse intra-utérine devrait être visible (sac gestationnel) à l’échographie endovaginale : un utérus vide oriente alors vers une GEU ; en dessous, contrôle de l’hCG à 48 h : une ascension insuffisante évoque une GEU.",
    CNGOF, saisie=unique("+Sac gestationnel", "Embryon d’au moins 20 mm visible", "Activité cardiaque", "Placenta")))

# --- surapprentissage 2026-12 (S3) ---
C(Carte("gu-ov3-mor1", "025-05", "prises-en-charge", "GEU avec hémopéritoine abondant", "unique", 6,
    "GEU, épanchement jusqu’à l’espace de Morison, PA {80-95}/{45-60} : conduite ?",
    ["Chirurgie en urgence"],
    ["Hémopéritoine abondant", "Instabilité hémodynamique"],
    "Rupture tubaire",
    "GEU avec hémopéritoine abondant (épanchement remontant dans l’espace de Morison) ou instabilité hémodynamique : chirurgie en urgence (cœlioscopie, laparotomie si choc), avec remplissage, groupe-RAI et transfusion si besoin ; méthotrexate et abstention sont réservés aux GEU stables, peu évolutives, sans hémopéritoine important.",
    CNGOF, saisie=unique("+Chirurgie en urgence", "Méthotrexate IM", "Contrôle de l’hCG à 48 h", "Surveillance en hospitalisation")))
C(Carte("gu-ov3-lap1", "025-10", "prises-en-charge", "Avant cœlioscopie : conversion possible", "unique", 7,
    "Cœlioscopie prévue pour GEU : risque opératoire à annoncer ?",
    ["Conversion en laparotomie"],
    ["Information préopératoire", "Hémopéritoine important"],
    "Voie d’abord élargie",
    "Information avant cœlioscopie pour GEU : conversion possible en laparotomie, salpingectomie possible même si un traitement conservateur est prévu, transfusion éventuelle, surveillance de l’hCG jusqu’à négativation après salpingotomie, risque de récidive ; hystérectomie et ovariectomie ne font pas partie des risques habituels.",
    CNGOF, saisie=unique("+Conversion en laparotomie", "Hystérectomie", "Incontinence urinaire", "Stérilité définitive")))
C(Carte("gu-ov3-hcg8", "025-09", "prises-en-charge", "GEU à hCG élevée : salpingectomie", "unique", 6,
    "GEU stable, hCG {6 000|8 000|12 000} UI/L, trompe controlatérale saine : traitement ?",
    ["Salpingectomie"],
    ["hCG > 5 000 UI/L", "Trompe controlatérale normale"],
    "Cœlioscopie radicale",
    "GEU : méthotrexate si patiente stable, hCG < 5 000 UI/L (meilleurs résultats sous 1 500-3 000), pas d’activité cardiaque et suivi possible ; au-delà, cœlioscopie : salpingectomie si la trompe controlatérale est saine (fertilité ultérieure comparable, pas de trophoblaste persistant), salpingotomie si elle est absente ou pathologique.",
    CNGOF, saisie=unique("+Salpingectomie", "Méthotrexate", "Salpingotomie", "Abstention")))
C(Carte("gu-ov3-j4", "025-11", "biologie", "Méthotrexate : hausse de l’hCG à J4", "unique", 6,
    "GEU, méthotrexate à J1, hCG en légère hausse à J4 : interprétation ?",
    ["Hausse transitoire habituelle"],
    ["Baisse ≥ 15 % entre J4 et J7", "Lyse trophoblastique"],
    "Juger entre J4 et J7",
    "Méthotrexate pour GEU : hCG à J1, J4 et J7 ; une hausse modérée à J4 est fréquente et sans valeur péjorative ; l’efficacité se juge sur une baisse ≥ 15 % entre J4 et J7 (sinon 2e injection ou chirurgie), puis surveillance hebdomadaire jusqu’à négativation.",
    CNGOF, saisie=unique("+Hausse transitoire habituelle", "Échec du traitement", "Rupture tubaire imminente", "Grossesse intra-utérine associée")))
C(Carte("gu-ov3-echo1", "025-12", "prises-en-charge", "Après une GEU : échographie précoce", "unique", 6,
    "Antécédent de GEU, test de grossesse positif : examen à 5-6 SA ?",
    ["Échographie précoce"],
    ["Récidive possible", "Localiser la grossesse"],
    "Prévention secondaire",
    "Après une GEU (risque de récidive accru) : échographie endovaginale précoce, vers 5-6 SA, à chaque grossesse pour la localiser ; arrêt du tabac ; dépistage et traitement d’une infection à Chlamydia ; un DIU reste possible comme contraception.",
    CNGOF, saisie=unique("+Échographie précoce", "Cœlioscopie diagnostique", "Hystérosalpingographie", "Dosage de la progestérone")))
C(Carte("gu-ov3-chl1", "025-12", "germes", "Après une GEU : dépister Chlamydia", "unique", 6,
    "GEU opérée, plusieurs partenaires : germe à dépister ?",
    ["Chlamydia trachomatis"],
    ["PCR sur autoprélèvement vaginal", "Salpingite séquellaire"],
    "Infection génitale haute silencieuse",
    "GEU : principal facteur de risque = séquelles d’infection génitale haute, surtout à Chlamydia trachomatis, souvent asymptomatique → dépistage par PCR (autoprélèvement vaginal) et traitement de la patiente et du partenaire ; autres facteurs : tabac, antécédent de GEU, chirurgie tubaire, PMA.",
    CNGOF, saisie=unique("+Chlamydia trachomatis", "Mycoplasma genitalium", "Gardnerella vaginalis", "Candida albicans")))
C(Carte("gu-ov3-evg1", "025-06", "imagerie", "Suspicion de GEU : échographie endovaginale", "unique", 6,
    "hCG positive, {douleur pelvienne|métrorragies} à {5-8} SA : imagerie ?",
    ["Échographie endovaginale"],
    ["Vacuité utérine", "Masse latéro-utérine"],
    "Examen de référence",
    "Suspicion de GEU : hCG plasmatique quantitative et échographie endovaginale (vacuité utérine, masse latéro-utérine, épanchement du Douglas ; sac latéro-utérin avec embryon = signe le plus spécifique) ; pas de scanner (irradiation, peu contributif) ; cœlioscopie diagnostique et thérapeutique en cas de doute ou d’instabilité.",
    CNGOF, saisie=unique("+Échographie endovaginale", "Scanner abdominopelvien", "IRM pelvienne", "Doppler des artères utérines")))
C(Carte("gu-ov3-seuil1", "025-07", "biologie", "Utérus vide au-dessus du seuil", "unique", 5,
    "Utérus vide en endovaginale, hCG {2 500|3 500|5 000} UI/L : orientation ?",
    ["GEU"],
    ["Seuil de 1 500 UI/L dépassé", "Sac intra-utérin attendu"],
    "Grossesse non visible",
    "Au-delà de 1 500 UI/L d’hCG (seuil de visibilité en endovaginale), un sac intra-utérin devrait être vu : un utérus vide fait évoquer une GEU (diagnostic différentiel : fausse couche complète, d’où la cinétique de l’hCG) ; sous le seuil : grossesse de localisation indéterminée, hCG à 48 h.",
    CNGOF, saisie=unique("+GEU", "Grossesse intra-utérine trop jeune", "Môle hydatiforme", "Grossesse multiple")))
C(Carte("gu-ov3-amp1", "025-01", "maladies", "GEU : siège ampullaire", "unique", 6,
    "GEU tubaire opérée : segment de la trompe le plus souvent atteint ?",
    ["Ampoule"],
    ["Localisation tubaire", "Environ 3 cas sur 4"],
    "Siège le plus fréquent",
    "GEU : implantation tubaire dans ≈ 95 % des cas, surtout ampullaire (≈ 70-80 %), puis isthmique, pavillonnaire et interstitielle (rare, rupture tardive et grave) ; localisations ovarienne, cervicale, abdominale ou sur cicatrice de césarienne exceptionnelles.",
    CNGOF, saisie=unique("+Ampoule", "Isthme tubaire", "Pavillon", "Portion interstitielle")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-025-01", "025-01", "etiologies", "Grossesse extra-utérine", "unique", 4,
    "Mode de contraception qui, en cas d’échec, augmente la part de GEU ?",
    ["DIU"],
    ["Grossesse sous contraception", "Nidation intra-utérine empêchée"],
    "Étiologie",
    "Le DIU protège mieux de la grossesse utérine que tubaire : une grossesse sous DIU est une GEU jusqu’à preuve du contraire.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+DIU", "Préservatif", "Diaphragme", "Spermicide")))
C(Carte("v70-025-02", "025-01", "etiologies", "Grossesse extra-utérine", "unique", 4,
    "Toxique qui multiplie le risque de GEU en ralentissant le transport tubaire ?",
    ["Tabac"],
    ["Effet dose", "Cils tubaires"],
    "Étiologie",
    "Le tabac altère la mobilité ciliaire et le péristaltisme tubaire : risque dose-dépendant de GEU.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Tabac", "Alcool", "Cannabis", "Plomb")))
C(Carte("v70-025-03", "025-04", "signes", "Grossesse extra-utérine", "unique", 4,
    "Aspect typique des métrorragies de GEU ?",
    ["Peu abondantes, sépia"],
    ["Retard de règles", "Douleur latérale"],
    "Sémiologie",
    "Les métrorragies de GEU sont classiquement minimes et noirâtres (« sépia ») ; abondantes avec caillots, elles évoquent plutôt une fausse couche.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Peu abondantes, sépia", "Rouges et massives", "Caillots avec débris", "Rouges avec vésicules")))
C(Carte("v70-025-04", "025-04", "maladies", "Grossesse extra-utérine", "unique", 5,
    "Métrorragies abondantes et douleurs médianes, col ouvert, hCG positives : diagnostic ?",
    ["Fausse couche en cours"],
    ["Expulsion de débris", "Contractions"],
    "Repère",
    "Un col ouvert avec saignements abondants et douleurs à type de contractions évoque une fausse couche spontanée en cours.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Fausse couche en cours", "Métrorragie d’implantation", "Placenta prævia", "Polype cervical")))
C(Carte("v70-025-05", "025-05", "prises-en-charge", "Grossesse extra-utérine", "unique", 5,
    "GEU rompue avec état de choc : que ne faut-il pas attendre avant d’opérer ?",
    ["Échographie au bloc d’imagerie"],
    ["Collapsus", "hCG positives"],
    "Prise en charge",
    "Instabilité hémodynamique : départ immédiat au bloc, remplissage et bilan prétransfusionnel pendant le transfert, sans imagerie qui retarde.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Échographie au bloc d’imagerie", "Deux voies veineuses", "Commande de culots globulaires", "Appel de l’anesthésiste")))
C(Carte("v70-025-06", "025-05", "prises-en-charge", "Grossesse extra-utérine", "unique", 5,
    "GEU rompue instable : voie d’abord si la cœlioscopie n’est pas possible ?",
    ["Laparotomie"],
    ["Hémopéritoine massif", "Choc persistant"],
    "Prise en charge",
    "La cœlioscopie est la voie de référence ; en cas d’instabilité majeure ou d’impossibilité, on passe en laparotomie.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Laparotomie", "Culdocentèse", "Hystéroscopie", "Embolisation")))
C(Carte("v70-025-07", "025-05", "signes", "Grossesse extra-utérine", "unique", 5,
    "GEU avec hémopéritoine mais pouls lent : quel mécanisme ?",
    ["Réflexe vagal"],
    ["Hypotension associée", "Pâleur"],
    "Sémiologie",
    "Un hémopéritoine massif peut s’accompagner d’une bradycardie réflexe : l’absence de tachycardie n’exclut pas une hémorragie grave.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Réflexe vagal", "Hypovolémie compensée", "Bloc auriculo-ventriculaire", "Effet d’un bêtabloquant")))
C(Carte("v70-025-08", "025-06", "imagerie", "Grossesse extra-utérine", "unique", 6,
    "Image liquidienne centrale dans l’utérus d’une GEU, sans couronne échogène : quel piège ?",
    ["Pseudo-sac"],
    ["Cavité utérine", "hCG positives"],
    "Imagerie",
    "Un épanchement intracavitaire peut mimer un sac gestationnel ; le vrai sac est excentré, à couronne trophoblastique et vésicule vitelline.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Pseudo-sac", "Sac vitellin", "Myome nécrosé", "Synéchie")))
C(Carte("v70-025-09", "025-06", "biologie", "Grossesse extra-utérine", "unique", 4,
    "Bilan préopératoire de GEU : quel examen est indispensable pour la prévention immunologique ?",
    ["Groupe Rhésus"],
    ["Deux déterminations", "RAI associées"],
    "Exploration",
    "Le groupe RhD et les RAI sont demandés chez toute patiente qui saigne en début de grossesse.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Groupe Rhésus", "Créatininémie", "Prolactine", "Ferritine")))
C(Carte("v70-025-10", "025-07", "biologie", "Grossesse extra-utérine", "unique", 5,
    "hCG en plateau à 48 h, utérus vide : quelle hypothèse prime ?",
    ["GEU"],
    ["Hausse de moins de 50 %", "Pas de sac visible"],
    "Biologie",
    "Une hCG qui stagne ou monte trop peu en 48 h traduit une grossesse anormale : GEU ou grossesse arrêtée.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+GEU", "Grossesse gémellaire", "Grossesse normale débutante", "Môle complète")))
C(Carte("v70-025-11", "025-07", "biologie", "Grossesse extra-utérine", "unique", 4,
    "Début de grossesse, hCG très élevées avec image en « flocons de neige » : diagnostic ?",
    ["Môle hydatiforme"],
    ["Utérus trop gros pour le terme", "Vomissements intenses"],
    "Biologie",
    "La môle associe hCG très élevées, utérus trop grand et aspect échographique floconneux ; aspiration puis suivi des hCG.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Môle hydatiforme", "GEU", "Grossesse arrêtée", "Placenta accreta")))
C(Carte("v70-025-12", "025-07", "prises-en-charge", "Grossesse extra-utérine", "unique", 4,
    "Grossesse de localisation indéterminée, patiente stable : quand recontrôler les hCG ?",
    ["À 48 heures"],
    ["Échographie non conclusive", "Aucune douleur"],
    "Délai",
    "Chez une patiente stable, on répète hCG et échographie à 48 heures, dans le même laboratoire.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+À 48 heures", "À 7 jours", "À 12 heures", "À 15 jours")))
C(Carte("v70-025-13", "025-10", "prises-en-charge", "Grossesse extra-utérine", "unique", 4,
    "Traitement chirurgical conservateur de la trompe dans la GEU : quel nom ?",
    ["Salpingotomie"],
    ["Cœlioscopie", "Trompe laissée en place"],
    "Prise en charge",
    "La salpingotomie ouvre la trompe et aspire la grossesse ; la salpingectomie l’enlève. La première impose un suivi des hCG.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Salpingotomie", "Salpingectomie", "Annexectomie", "Hystérectomie")))
C(Carte("v70-025-14", "025-10", "prises-en-charge", "Grossesse extra-utérine", "unique", 5,
    "GEU, trompe très abîmée et controlatérale saine : quel geste ?",
    ["Salpingectomie"],
    ["Récidive homolatérale", "Hémorragie"],
    "Prise en charge",
    "Une trompe très altérée, rompue ou siège d’une récidive est retirée ; la fertilité est peu modifiée si l’autre est saine.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Salpingectomie", "Salpingotomie", "Ovariectomie", "Néosalpingostomie")))
C(Carte("v70-025-15", "025-10", "sante-publique", "Grossesse extra-utérine", "unique", 4,
    "Risque de récidive après une GEU ?",
    ["Environ 10 à 20 %"],
    ["Grossesse suivante", "Échographie précoce"],
    "Proportion",
    "Le risque de récidive est de 10 à 20 % : toute nouvelle grossesse justifie une échographie précoce.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Environ 10 à 20 %", "Moins de 1 %", "Environ 50 %", "Environ 80 %")))
C(Carte("v70-025-16", "025-11", "medicaments", "Grossesse extra-utérine", "unique", 5,
    "GEU : dose habituelle de méthotrexate IM en dose unique ?",
    ["1 mg/kg"],
    ["Une seule injection", "Calculée selon le poids"],
    "Quantité",
    "Le schéma classique est une injection IM unique de 1 mg/kg (ou 50 mg/m²), renouvelable si la baisse des hCG est insuffisante.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+1 mg/kg", "10 mg/kg", "0,1 mg/kg", "20 mg/kg")))
C(Carte("v70-025-17", "025-11", "biologie", "Grossesse extra-utérine", "unique", 5,
    "Avant méthotrexate pour GEU : quel bilan demander en plus de la NFS ?",
    ["Rénal et hépatique"],
    ["Toxicité du produit", "Créatininémie, transaminases"],
    "Exploration",
    "Cytopénie, insuffisance rénale ou hépatique contre-indiquent le méthotrexate : NFS, créatininémie et transaminases avant l’injection.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Rénal et hépatique", "Lipidique", "Thyroïdien", "Martial")))
C(Carte("v70-025-18", "025-11", "medicaments", "Grossesse extra-utérine", "unique", 5,
    "Après méthotrexate pour GEU : quel médicament courant éviter ?",
    ["AINS"],
    ["Toxicité hématologique", "Interaction rénale"],
    "Traitement",
    "Les AINS diminuent l’élimination rénale du méthotrexate ; on évite aussi l’acide folique, l’alcool et les rapports pendant le suivi.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+AINS", "Paracétamol", "Phloroglucinol", "Fer")))
C(Carte("v70-025-19", "025-12", "medicaments", "Grossesse extra-utérine", "unique", 4,
    "Après une GEU opérée, quelle contraception est à éviter en première intention ?",
    ["DIU"],
    ["Antécédent tubaire", "Infection pelvienne récente"],
    "Traitement",
    "Un antécédent de GEU ne contre-indique pas formellement le DIU, mais on préfère souvent une contraception hormonale, surtout si une infection est en cause.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+DIU", "Implant", "Pilule progestative", "Préservatif")))
C(Carte("v70-025-20", "025-12", "sante-publique", "Grossesse extra-utérine", "unique", 4,
    "Salpingite à Chlamydia découverte avec une GEU : qui traiter aussi ?",
    ["Partenaires récents"],
    ["Infection sexuelle", "Risque de réinfection"],
    "Acteur",
    "L’IST impose le dépistage et le traitement des partenaires, des rapports protégés et la recherche des autres IST.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Partenaires récents", "Fratrie", "Collègues", "Personne d’autre")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-025-21", "025-05", "signes", "Grossesse extra-utérine", "unique", 4,
    "Femme jeune, lipothymie et douleur pelvienne : quel test immédiat ?",
    ["Test de grossesse"],
    ["Métrorragies", "Urgence"],
    "Exploration",
    "Toute femme en âge de procréer : hCG devant douleur ou malaise.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Test de grossesse", "Dosage des D-dimères", "Lipasémie en urgence", "Frottis cervical")))
C(Carte("v70-025-22", "025-06", "biologie", "Grossesse extra-utérine", "unique", 4,
    "Au-delà de quel taux d’hCG un utérus vide à l’échographie inquiète-t-il ?",
    ["1 500 UI/L"],
    ["Voie endovaginale", "Sac attendu"],
    "Seuil",
    "hCG > 1 500 UI/L et vacuité utérine : GEU à évoquer.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+1 500 UI/L", "50 UI/L", "100 000 UI/L", "10 UI/L")))
C(Carte("v70-025-23", "025-06", "biologie", "Grossesse extra-utérine", "unique", 4,
    "Grossesse de localisation inconnue : quand répéter l’hCG ?",
    ["À 48 heures"],
    ["Doublement attendu", "Même laboratoire"],
    "Délai",
    "hCG à 48 h : une grossesse évolutive double environ.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+À 48 heures", "À 2 heures", "À 2 semaines", "À 6 heures")))
C(Carte("v70-025-24", "025-12", "medicaments", "Grossesse extra-utérine", "unique", 4,
    "GEU sous méthotrexate : quelle vitamine éviter ?",
    ["Acide folique"],
    ["Antagonisme", "Compléments"],
    "Nutrition",
    "Pas de folates pendant le traitement : ils en annulent l’effet.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Acide folique", "Iode", "Fer", "Vitamine B12")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-025-25", "025-04", "maladies", "GEU", "unique", 6,
    "Embryon dans l’utérus et un autre dans la trompe : quel nom ?",
    ["Grossesse hétérotopique"],
    ["Après FIV surtout", "Deux localisations"],
    "Diagnostic",
    "Rare, plus fréquente après PMA : un sac intra-utérin n’exclut pas toujours une GEU.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Grossesse hétérotopique", "Grossesse gémellaire bichoriale", "Grossesse molaire", "Grossesse cervicale")))
C(Carte("v70-025-26", "025-04", "complications", "GEU", "unique", 7,
    "GEU interstitielle (cornuale) : quel est son danger particulier ?",
    ["Rupture tardive très hémorragique"],
    ["Portion dans le muscle utérin", "Rare"],
    "Complication",
    "Le myomètre se distend longtemps, puis se rompt avec une hémorragie massive.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Rupture tardive très hémorragique", "Avortement tubaire spontané", "Infection précoce", "Torsion de la trompe")))
C(Carte("v70-025-27", "025-05", "biologie", "GEU rompue", "unique", 5,
    "GEU rompue depuis une heure, hémoglobine normale : que conclure ?",
    ["Hémorragie non exclue"],
    ["Saignement récent", "Hémodilution retardée"],
    "Biologie",
    "L’hémoglobine ne baisse qu’après dilution : la clinique et l’échographie priment.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Hémorragie non exclue", "Hémorragie exclue", "GEU non rompue", "Erreur de laboratoire")))
C(Carte("v70-025-28", "025-06", "seuils", "Grossesse précoce", "unique", 5,
    "Sac gestationnel visible par voie vaginale : à partir de quel terme ?",
    ["5 SA"],
    ["Début de grossesse", "Échographie"],
    "Durée",
    "Sac à 5 SA, embryon et activité cardiaque vers 6 SA.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+5 SA", "3 SA", "7 SA", "9 SA")))
C(Carte("v70-025-29", "025-07", "biologie", "GEU", "unique", 5,
    "GEU : évolution habituelle de l’hCG en 48 heures ?",
    ["Stagnation ou hausse insuffisante"],
    ["Dosages répétés", "Même laboratoire"],
    "Biologie",
    "Moins de 50 à 66 % de hausse en 48 h évoque une grossesse non évolutive ou une GEU.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Stagnation ou hausse insuffisante", "Doublement régulier", "Effondrement complet", "Multiplication par dix")))
C(Carte("v70-025-30", "025-11", "medicaments", "GEU", "unique", 6,
    "GEU sous méthotrexate, hCG en baisse de 5 % entre J4 et J7 : conduite ?",
    ["Deuxième injection"],
    ["Patiente stable", "Réponse insuffisante"],
    "Traitement",
    "Une baisse inférieure à 15 % fait discuter une 2e dose, ou la chirurgie si aggravation.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Deuxième injection", "Arrêt de la surveillance", "Hystérectomie", "Curetage utérin")))
C(Carte("v70-025-31", "025-12", "prises-en-charge", "GEU", "unique", 4,
    "GEU chez une porteuse de stérilet : que faire du dispositif ?",
    ["Le retirer"],
    ["Contraception à revoir", "Découverte fortuite"],
    "Prise en charge",
    "Le DIU est retiré lors de la prise en charge et la contraception rediscutée.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Le retirer", "Le laisser cinq ans", "Le repositionner", "Le remplacer le jour même")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-025-32", "025-01", "sante-publique", "Grossesse extra-utérine", "unique", 4,
    "Quelle part des grossesses est extra-utérine ?",
    ["≈ 2 %"],
    ["Première cause de mort du 1er trimestre", "Stable"],
    "Santé publique",
    "Le risque de récidive dépasse 10 %.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+≈ 2 %", "≈ 0,01 %", "≈ 10 %", "≈ 25 %")))
C(Carte("v70-025-33", "025-01", "maladies", "Grossesse ectopique", "unique", 8,
    "Grossesse implantée dans une cicatrice de césarienne : quel danger ?",
    ["Rupture utérine"],
    ["Isthme antérieur", "Hémorragie massive"],
    "Diagnostic",
    "Arrêt de la grossesse en centre expert.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Rupture utérine", "Torsion d’annexe", "Allo-immunisation", "Môle")))
C(Carte("v70-025-34", "025-10", "complications", "Grossesse extra-utérine", "unique", 6,
    "Salpingotomie pour GEU : quelle fréquence de trophoblaste persistant ?",
    ["≈ 10 %"],
    ["hCG hebdomadaire", "Méthotrexate en rattrapage"],
    "Complication",
    "D’où la surveillance de l’hCG jusqu’à négativation.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+≈ 10 %", "≈ 30 %", "≈ 50 %", "≈ 80 %")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-025-35", "025-04", "maladies", "Grossesse extra-utérine", "unique", 7,
    "Grossesse sous DIU : pourquoi évoquer d’abord une GEU ?",
    ["DIU moins protecteur hors utérus"],
    ["Grossesse rare mais souvent ectopique", "Test à faire"],
    "Diagnostic",
    "Le risque absolu de GEU reste inférieur à celui sans contraception.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+DIU moins protecteur hors utérus", "DIU toujours expulsé", "DIU irradiant", "DIU provoquant l’ovulation double")))
C(Carte("v70-025-36", "025-05", "signes", "Grossesse extra-utérine", "unique", 7,
    "GEU rompue : quel aspect de l’ombilic évoque un hémopéritoine ancien ?",
    ["Signe de Cullen"],
    ["Ecchymose bleutée", "Pancréatite aussi"],
    "Sémiologie",
    "Signe rare et tardif ; Grey-Turner : flancs.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Signe de Cullen", "Signe de Murphy", "Signe de Chadwick", "Signe de Blumberg")))
C(Carte("v70-025-37", "025-06", "biologie", "Grossesse extra-utérine", "unique", 7,
    "Suspicion de GEU : quel taux de progestérone écarte une grossesse évolutive ?",
    ["Moins de 5 ng/mL"],
    ["N’indique pas le siège", "Marqueur de viabilité"],
    "Seuil",
    "Elle ne distingue pas GEU et fausse couche.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Moins de 5 ng/mL", "Plus de 25 ng/mL", "Entre 10 et 20 ng/mL", "Plus de 60 ng/mL")))
C(Carte("v70-025-38", "025-07", "biologie", "Grossesse extra-utérine", "unique", 7,
    "hCG d’une grossesse normale : à quel terme culmine-t-elle ?",
    ["8 à 10 SA"],
    ["Puis décroissance", "Corps jaune relayé par le placenta"],
    "Durée",
    "Vomissements gravidiques au même moment.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+8 à 10 SA", "3 à 4 SA", "20 à 22 SA", "38 à 40 SA")))
C(Carte("v70-025-39", "025-12", "medicaments", "Grossesse extra-utérine", "unique", 7,
    "Après méthotrexate pour GEU : quelle précaution pour le soleil ?",
    ["S’en protéger"],
    ["Photosensibilisation", "Quelques semaines"],
    "Traitement",
    "Éviter aussi alcool, AINS et acide folique au début.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+S’en protéger", "S’exposer chaque jour", "Prendre de la vitamine A", "Se bronzer en cabine")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-025-40", "025-12", "sante-publique", "GEU", "unique", 7,
    "Après une GEU : combien de temps attendre avant de retenter, sans méthotrexate ?",
    ["Aucun délai imposé"],
    ["Dès que le couple se sent prêt", "Échographie précoce ensuite"],
    "Santé publique",
    "Avec méthotrexate : environ 3 mois.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Aucun délai imposé", "6 mois", "1 an", "2 ans")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-025-41", "025-04", "signes", "Grossesse extra-utérine", "unique", 7,
    "GEU rompue : vers quelle région la douleur projette-t-elle ?",
    ["Épaule"],
    ["Irritation du diaphragme", "Hémopéritoine"],
    "Anatomie",
    "Signe de Laffont.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Épaule", "Genou", "Mâchoire", "Aine")))
C(Carte("v70-025-42", "025-07", "mecanismes", "Grossesse extra-utérine", "unique", 7,
    "Quel tissu sécrète l’hCG ?",
    ["Trophoblaste"],
    ["Dès l’implantation", "Maintien du corps jaune"],
    "Mécanisme",
    "Sous-unité bêta spécifique.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Trophoblaste", "Corps jaune", "Endomètre", "Antéhypophyse")))
C(Carte("v70-025-43", "025-09", "medicaments", "Grossesse extra-utérine", "unique", 7,
    "GEU interstitielle ou cornuale : quel risque particulier ?",
    ["Hémorragie cataclysmique"],
    ["Rupture tardive", "Myomètre très vascularisé"],
    "Traitement",
    "2 à 4 % des localisations.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Hémorragie cataclysmique", "Infertilité certaine", "Torsion", "Prolapsus")))
C(Carte("v70-025-44", "025-09", "medicaments", "Grossesse extra-utérine", "unique", 7,
    "GEU opérée chez une femme Rh négatif : quelle injection ?",
    ["Immunoglobuline anti-D"],
    ["Dans les 72 heures", "Allo-immunisation"],
    "Traitement",
    "Même règle après fausse couche.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Immunoglobuline anti-D", "Méthotrexate systématique", "Progestérone", "Ocytocine")))
C(Carte("v70-025-45", "025-10", "prises-en-charge", "Grossesse extra-utérine", "unique", 7,
    "Après cœlioscopie pour GEU : quelle douleur banale expliquer avant ?",
    ["Douleur de l’épaule"],
    ["Irritation diaphragmatique par le gaz", "Un à trois jours"],
    "Prise en charge",
    "Cède au paracétamol.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Douleur de l’épaule", "Sciatique", "Douleur au mollet", "Brûlure mictionnelle")))
C(Carte("v70-025-46", "025-10", "sante-publique", "Grossesse extra-utérine", "unique", 7,
    "GEU opérée : quelle ressource de soutien proposer ?",
    ["Accompagnement psychologique"],
    ["Deuil périnatal précoce", "Partenaire inclus"],
    "Santé publique",
    "Arrêt de travail sans carence après fausse couche.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Accompagnement psychologique", "Interdiction de grossesse", "Psychotrope systématique", "Congé longue maladie")))
C(Carte("v70-025-47", "025-11", "medicaments", "Grossesse extra-utérine", "unique", 7,
    "GEU sous méthotrexate : quel jour comparer les hCG ?",
    ["J4 et J7"],
    ["Baisse attendue d’au moins 15 %", "Pic possible au début"],
    "Traitement",
    "Puis dosage hebdomadaire.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+J4 et J7", "J1 et J2", "J14 et J30", "J10 et J20")))
C(Carte("v70-025-48", "025-11", "signes", "Grossesse extra-utérine", "unique", 7,
    "GEU sous méthotrexate, douleur à J5 : quelle attitude ?",
    ["Échographie en urgence"],
    ["Rupture encore possible", "Contrôle d’hémodynamique"],
    "Sémiologie",
    "Douleur modérée fréquente mais à vérifier.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Échographie en urgence", "Rassurer par téléphone", "Doubler le paracétamol", "Attendre J7")))
C(Carte("v70-025-49", "025-12", "prises-en-charge", "Grossesse extra-utérine", "unique", 7,
    "GEU : quel bilan avant tout traitement pour l’allo-immunisation ?",
    ["Groupe et RAI"],
    ["Deux déterminations", "Rhésus de la patiente"],
    "Exploration",
    "Anti-D si RH:−1.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Groupe et RAI", "Caryotype", "Électrophorèse", "Bilan martial")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-025-50", "025-02", "signes", "Grossesse extra-utérine", "unique", 7,
    "GEU : quel siège est le plus fréquent ?",
    ["Ampoule tubaire"],
    ["Trompe", "≈ 80 % des cas"],
    "Anatomie",
    "Interstitielle : hémorragique.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Ampoule tubaire", "Ovaire", "Col", "Péritoine")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-025-51", "025-05", "biologie", "Grossesse extra-utérine", "unique", 7,
    "GEU rompue : quel bilan prétransfusionnel avant le bloc ?",
    ["Groupe, Rhésus et RAI"],
    ["Rh négatif : immunoglobulines anti-D", "Deux déterminations"],
    "Exploration",
    "Anti-D dans les 72 heures.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Groupe, Rhésus et RAI", "Ferritine et fer", "TSH et cortisol", "Sérologie rubéole")))
C(Carte("v71-025-01", "025-12", "medicaments", "Rhésus et GEU", "unique", 4,
    "Quelle injection reçoit une femme Rhésus négatif traitée pour GEU ?",
    ["Immunoglobulines anti-D"],
    ["72 heures", "Allo-immunisation"],
    "Injection",
    "Elle se fait aussi si la GEU guérit seule.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Immunoglobulines anti-D", "Fer", "Progestérone", "Vaccin contre la rubéole")))
C(Carte("v71-025-02", "025-12", "medicaments", "Trois jours pour l’anti-D", "unique", 4,
    "Jusqu’à combien d’heures après le saignement l’anti-D reste-t-elle efficace ?",
    ["72 heures"],
    ["Rhésus négatif", "Au plus tôt"],
    "Délai",
    "Même délai après fausse couche, IVG ou traumatisme de l’abdomen.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+72 heures", "2 heures", "3 semaines", "3 mois")))
C(Carte("v71-025-03", "025-12", "prises-en-charge", "Vitamine interdite", "unique", 5,
    "Quel complément arrête-t-on pendant un traitement de GEU par méthotrexate ?",
    ["Acide folique"],
    ["Antagoniste", "Soleil et AINS aussi"],
    "Complément",
    "Après la guérison, on le reprend avant une nouvelle grossesse.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Acide folique", "Vitamine D", "Magnésium", "Fer")))
C(Carte("v71-025-04", "025-12", "prises-en-charge", "Stérilet et GEU", "unique", 4,
    "Que fait-on du stérilet quand on découvre une GEU ?",
    ["Le retirer"],
    ["DIU en place", "Contraception suivante à discuter"],
    "Conduite",
    "Une grossesse sous DIU est extra-utérine une fois sur vingt environ.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Le retirer", "Le laisser cinq ans", "Le raccourcir", "Le remplacer aussitôt")))
C(Carte("v71-025-05", "025-12", "imagerie", "Grossesse suivante", "unique", 4,
    "Quel examen programme-t-on tôt lors de la grossesse qui suit une GEU ?",
    ["Échographie précoce"],
    ["Vers 6 SA", "Vérifier le siège"],
    "Examen",
    "Le risque de récidive est d’environ 10 %.",
    ("CNGOF · Recommandations Grossesse extra-utérine (2016)", "https://www.cngof.fr"), saisie=unique("+Échographie précoce", "Amniocentèse", "Cœlioscopie", "Hystérographie")))
