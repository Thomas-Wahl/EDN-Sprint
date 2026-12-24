"""Item 287 · Diverticulose colique et diverticulite aiguë du sigmoïde."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

HAS = ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr")
CDU = ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 287, diverticulose et diverticulite", "https://www.snfge.org")

LOT = Lot(items=[287], theme={287: "gastro"}, icone={287: "stomach"}, etiquette={287: "Diverticulite"})
C = LOT.cartes.append

C(Carte("div-def", "287-01", "maladies", "Définitions de la maladie diverticulaire", "match", 1,
    "Diverticules du côlon : associe chaque terme à sa définition.",
    ["Diverticule : hernie muqueuse ; diverticulose : diverticules multiples ; diverticulite : inflammation ; compliquée : abcès, péritonite, fistule, sténose"],
    ["Faux diverticule", "Sigmoïde"],
    "Définitions",
    "Un diverticule colique est une hernie de la muqueuse et de la sous-muqueuse à travers la musculeuse, aux points faibles de pénétration des vaisseaux (faux diverticule). La diverticulose est la présence de diverticules, asymptomatique le plus souvent. La diverticulite est l’inflammation ou l’infection d’un diverticule avec atteinte péricolique, surtout sigmoïdienne. La diverticulite compliquée associe un abcès, une péritonite (purulente ou stercorale), une fistule (colovésicale le plus souvent) ou une sténose.",
    CDU, saisie=appariement(("Diverticule", "Hernie de la muqueuse à travers la musculeuse"), ("Diverticulose", "Présence de diverticules"), ("Diverticulite", "Inflammation d’un diverticule"), ("Diverticulite compliquée", "Abcès, péritonite, fistule ou sténose"))))
C(Carte("div-epid", "287-02", "sante-publique", "Incidence et histoire naturelle", "truefalse", 2,
    "Diverticulose : vrai ou faux ?",
    ["Fréquente après 60 ans, asymptomatique en majorité, une minorité fait une diverticulite"],
    ["Âge", "Pays occidentaux"],
    "Épidémiologie",
    "La diverticulose est très fréquente dans les pays occidentaux et augmente avec l’âge : environ un tiers des personnes de plus de 60 ans et la moitié après 80 ans. Elle reste asymptomatique chez la grande majorité ; une minorité (moins de 5 à 20 % selon les études, probablement autour de 4 %) fera une diverticulite, plus rarement une hémorragie diverticulaire. La plupart des diverticulites sont non compliquées ; la récidive est possible mais la majorité des patients ne récidivent pas.",
    HAS, saisie=vrai_faux("V Sa fréquence augmente avec l’âge | Sa fréquence diminue avec l’âge", "V Elle est le plus souvent asymptomatique | Elle est le plus souvent symptomatique", "F La majorité des patients feront une diverticulite | La majorité des patients ne feront pas de diverticulite", "F Elle impose une coloscopie annuelle | Elle n’impose pas de surveillance endoscopique")))
C(Carte("div-physio", "287-03", "mecanismes", "Physiopathologie de la maladie diverticulaire", "multi", 3,
    "Mécanismes favorisant la formation des diverticules ?",
    ["Hyperpression intraluminale, faiblesse pariétale aux points vasculaires, alimentation pauvre en fibres"],
    ["Sigmoïde", "Complication inflammatoire"],
    "Physiopathologie",
    "Les diverticules se forment aux points de faiblesse de la paroi colique (pénétration des vaisseaux droits), sous l’effet d’une hyperpression intraluminale (segmentation, contractions du sigmoïde, de petit calibre) et d’altérations du tissu conjonctif liées à l’âge, favorisées par une alimentation pauvre en fibres, l’obésité et la sédentarité. La diverticulite résulte d’une inflammation ou d’une microperforation du diverticule ; l’hémorragie, d’une rupture de l’artériole au collet du diverticule.",
    CDU, saisie=multiple("+Hyperpression intraluminale", "+Faiblesse pariétale aux points de pénétration vasculaire", "+Alimentation pauvre en fibres", "+Microperforation dans la diverticulite", "Infection à Helicobacter pylori", "Carence en vitamine B12")))
C(Carte("div-diag", "287-04", "signes", "Diagnostic d’une diverticulite", "multi", 1,
    "Éléments du diagnostic d’une diverticulite sigmoïdienne ?",
    ["Douleur de la fosse iliaque gauche, fièvre, défense, CRP élevée, confirmation au scanner"],
    ["Tableau en miroir", "Imagerie"],
    "Diagnostic",
    "Diverticulite : douleur de la fosse iliaque gauche (« appendicite à gauche »), fièvre, troubles du transit, défense localisée, syndrome inflammatoire (hyperleucocytose, CRP élevée). Le diagnostic est confirmé par un scanner abdominopelvien avec injection, recommandé devant toute suspicion (sauf récidive typique chez un patient connu, selon le contexte). La diverticulose est une découverte d’examen (coloscopie, scanner) sans symptôme. Les formes compliquées associent signes péritonéaux, masse, pneumaturie ou fécalurie (fistule colovésicale), occlusion.",
    HAS, saisie=multiple("+Douleur de la fosse iliaque gauche", "+Fièvre", "+CRP élevée", "+Confirmation par scanner injecté", "Douleur épigastrique transfixiante", "Lipasémie à 10 fois la normale")))
C(Carte("div-differentiel", "287-05", "maladies", "Diagnostics différentiels", "multi", 2,
    "Diagnostics différentiels d’une diverticulite sigmoïdienne ?",
    ["Cancer colique, appendicite, colite ischémique, MICI, pyélonéphrite, pathologie gynécologique"],
    ["Coloscopie à distance", "β-hCG"],
    "Différentiel",
    "Diagnostics différentiels : cancer du côlon sigmoïde (épaississement pariétal, perforation tumorale ; coloscopie à distance si doute ou forme compliquée), appendicite (appendice pelvien ou sigmoïde long), colite ischémique, colite infectieuse, maladie de Crohn, pyélonéphrite ou colique néphrétique gauche, salpingite, grossesse extra-utérine, torsion ou kyste ovarien, épiploïte.",
    CDU, saisie=multiple("+Cancer du sigmoïde", "+Colite ischémique", "+Pyélonéphrite gauche", "+Salpingite", "Ulcère duodénal", "Cholécystite")))
C(Carte("div-urgences", "287-06", "signes", "Deux urgences de la maladie diverticulaire", "match", 1,
    "Associe chaque urgence diverticulaire à ses signes de gravité.",
    ["Péritonite : contracture, sepsis, pneumopéritoine ; hémorragie : rectorragie abondante, choc"],
    ["Chirurgie", "Embolisation"],
    "Urgences",
    "Deux urgences compliquent la maladie diverticulaire. Péritonite (perforation) : douleur diffuse, contracture abdominale généralisée, fièvre, signes de sepsis ou de choc, pneumopéritoine et épanchement au scanner. Hémorragie diverticulaire (sans diverticulite, souvent colon droit, sujet âgé sous antiagrégant ou anticoagulant) : rectorragie abondante, indolore, tachycardie, hypotension, anémie aiguë ; arrêt spontané fréquent mais récidive possible.",
    CDU, saisie=appariement(("Péritonite diverticulaire", "Contracture généralisée et sepsis"), ("Hémorragie diverticulaire", "Rectorragie abondante indolore"), ("Choc hémorragique", "Tachycardie et hypotension"), ("Pneumopéritoine", "Perforation colique"))))
C(Carte("div-fdr", "287-07", "etiologies", "Facteurs de risque de complication", "multi", 2,
    "Facteurs de risque de diverticulite compliquée ?",
    ["Immunodépression, corticothérapie, AINS, insuffisance rénale chronique, obésité"],
    ["Immunodéprimé", "Forme grave d’emblée"],
    "Facteurs de risque",
    "Facteurs de risque de complication ou de forme sévère : immunodépression (corticothérapie, immunosuppresseurs, chimiothérapie, transplantation, VIH à un stade avancé), insuffisance rénale chronique, AINS et aspirine (perforation, hémorragie), opioïdes, obésité, tabac. Le nombre d’épisodes antérieurs n’augmente pas le risque de complication : la première poussée est souvent la plus grave.",
    HAS, saisie=multiple("+Corticothérapie au long cours", "+Transplantation rénale", "+Prise d’AINS", "+Insuffisance rénale chronique", "Troisième épisode non compliqué", "Âge de 40 ans sans comorbidité")))
C(Carte("div-imagerie-indic", "287-08", "imagerie", "Indications des examens d’imagerie", "sort", 2,
    "Range chaque situation : scanner ou coloscopie ?",
    ["Scanner injecté : diagnostic de diverticulite ; coloscopie : à distance après une forme compliquée ou atypique"],
    ["Pas en phase aiguë", "6 à 8 semaines"],
    "Imagerie",
    "Le scanner abdominopelvien avec injection est l’examen de référence pour diagnostiquer une diverticulite et ses complications. La coloscopie est contre-indiquée en phase aiguë (risque de perforation) ; elle est recommandée à distance (6 à 8 semaines) après une diverticulite compliquée, en cas de doute avec un cancer ou de dépistage non à jour. La diverticulose asymptomatique ne justifie aucun examen de surveillance.",
    HAS, saisie=tri("Scanner injecté", "Coloscopie à distance", a=["Suspicion de diverticulite aiguë", "Recherche d’un abcès", "Fièvre et douleur de la fosse iliaque gauche"], b=["Deux mois après une diverticulite compliquée", "Doute avec un cancer du sigmoïde"])))
C(Carte("div-scanner", "287-09", "imagerie", "Sémiologie scanographique", "match", 2,
    "Associe chaque image scanographique à sa signification.",
    ["Épaississement et infiltration de la graisse : diverticulite ; collection : abcès ; air libre : perforation ; air vésical : fistule"],
    ["Classification de Hinchey", "Diverticules"],
    "Scanner",
    "Scanner : diverticules (petites images d’addition aériques), épaississement pariétal sigmoïdien et densification de la graisse péricolique (diverticulite) ; complications : abcès péricolique ou pelvien (collection à paroi rehaussée, parfois aérique), bulles d’air extradigestives ou pneumopéritoine (perforation), épanchement péritonéal (péritonite), air dans la vessie (fistule colovésicale), dilatation d’amont (sténose). La classification de Hinchey décrit la gravité des formes compliquées.",
    CDU, saisie=appariement(("Densification de la graisse péricolique", "Diverticulite"), ("Collection à paroi rehaussée", "Abcès"), ("Pneumopéritoine", "Perforation"), ("Air dans la vessie", "Fistule colovésicale"))))
C(Carte("div-non-compliquee", "287-10", "prises-en-charge", "Diverticulite non compliquée", "truefalse", 2,
    "Diverticulite non compliquée chez un patient sans comorbidité : vrai ou faux ?",
    ["Ambulatoire, antalgiques, antibiotiques non systématiques, pas de régime sans résidus"],
    ["HAS 2017", "Réévaluation"],
    "Non compliquée",
    "Diverticulite non compliquée (confirmée au scanner), sans signe de gravité ni comorbidité, alimentation possible : traitement ambulatoire, antalgiques (paracétamol, éviter les AINS), hydratation ; l’antibiothérapie n’est plus systématique (HAS 2017) et reste indiquée chez l’immunodéprimé, la femme enceinte, en cas de sepsis, de score ASA élevé ou d’échec ; réévaluation clinique à 48-72 heures. Pas de régime sans résidus prolongé ni d’éviction des graines. Ancienne règle : antibiothérapie systématique par amoxicilline-acide clavulanique 7 à 10 jours.",
    HAS, saisie=vrai_faux("V Le traitement est le plus souvent ambulatoire | Le traitement se fait habituellement à l’hôpital", "V Les antibiotiques ne sont pas systématiques sans facteur de risque | Les antibiotiques sont systématiques", "F Un régime sans résidus est obligatoire pendant 6 mois | Aucun régime prolongé n’est nécessaire", "V Une réévaluation est prévue à 48-72 heures | Une réévaluation n’est pas prévue")))
C(Carte("div-compliquee", "287-11", "prises-en-charge", "Diverticulite compliquée : traitement initial", "match", 3,
    "Associe chaque forme compliquée à sa prise en charge initiale.",
    ["Abcès < 3 cm : antibiotiques ; abcès > 3-5 cm : drainage percutané ; péritonite : chirurgie urgente"],
    ["Hospitalisation", "C3G + métronidazole"],
    "Compliquée",
    "Diverticulite compliquée : hospitalisation, antibiothérapie intraveineuse active sur entérobactéries et anaérobies (amoxicilline-acide clavulanique, ou céphalosporine de 3e génération associée au métronidazole), à jeun puis réalimentation. Abcès de petite taille (moins de 3 cm) : antibiothérapie seule ; abcès plus volumineux (plus de 3 à 5 cm) : drainage percutané radioguidé. Péritonite purulente ou stercorale : réanimation et chirurgie en urgence. Hémorragie : réanimation, coloscopie, embolisation ou chirurgie si saignement persistant.",
    HAS, saisie=appariement(("Abcès de 2 cm", "Antibiothérapie intraveineuse seule"), ("Abcès de 6 cm", "Drainage percutané radioguidé"), ("Péritonite stercorale", "Chirurgie en urgence"), ("Hémorragie persistante", "Embolisation ou chirurgie"))))
C(Carte("div-chirurgie", "287-12", "prises-en-charge", "Indications chirurgicales", "sort", 3,
    "Range chaque situation : chirurgie indiquée ou non ?",
    ["Chirurgie : péritonite, fistule, sténose, abcès non drainable ; pas de chirurgie sur le seul nombre de poussées"],
    ["Sigmoïdectomie", "Hartmann"],
    "Chirurgie",
    "Indications chirurgicales : péritonite généralisée (intervention de Hartmann ou résection-anastomose avec stomie de protection), abcès non drainable ou échec du drainage, fistule (colovésicale), sténose symptomatique, hémorragie non contrôlée, récidives altérant la qualité de vie (sigmoïdectomie élective par cœlioscopie, discutée au cas par cas). Ancienne règle : sigmoïdectomie prophylactique après 2 poussées (ou 1 chez le sujet jeune), abandonnée car le nombre de poussées ne prédit pas les complications. Une chirurgie élective se discute aussi après un abcès drainé ou chez l’immunodéprimé.",
    HAS, saisie=tri("Chirurgie indiquée", "Pas de chirurgie d’emblée", a=["Péritonite stercorale", "Fistule colovésicale", "Sténose sigmoïdienne symptomatique"], b=["Deuxième épisode non compliqué", "Patient de 40 ans après une première poussée", "Diverticulose asymptomatique"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "div-def": "edn-287-01-v58",
    "div-non-compliquee": "edn-287-10-v58",
    "div-epid": "lot-287-02",
    "div-physio": "lot-287-03",
    "div-diag": "lot-287-04",
    "div-urgences": "lot-287-06",
    "div-fdr": "lot-287-07",
    "div-imagerie-indic": "lot-287-08",
    "div-scanner": "lot-287-09",
    "div-compliquee": "lot-287-11",
    "div-chirurgie": "lot-287-12"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("div-v-hemo", "287-06", "prises-en-charge", "Hémorragie diverticulaire grave", "single", 6,
    "Rectorragie abondante, PA 85/50, diverticulose connue. Premier temps ?",
    ["Réanimation et transfusion"],
    ["Voies veineuses", "Hémodynamique", "Stabiliser"],
    "Avant l’enquête",
    "Urgences de la maladie diverticulaire : péritonite (contracture, sepsis, pneumopéritoine : chirurgie urgente) et hémorragie diverticulaire (rectorragie abondante, choc : réanimation, transfusion, puis angioscanner et embolisation ou coloscopie, chirurgie si échec). Elle cède spontanément le plus souvent.",
    CDU, saisie=unique("+Réanimation et transfusion", "Coloscopie à un mois", "Colectomie d’emblée", "Antibiothérapie")))
C(Carte("div-v-ambu", "287-10", "medicaments", "Diverticulite non compliquée", "single", 6,
    "Diverticulite non compliquée, patient sans comorbidité ni immunodépression. Antibiotiques ?",
    ["Non systématiques"],
    ["Ambulatoire", "Surveillance", "Terrain"],
    "Recommandation récente",
    "Diverticulite non compliquée chez un patient sans comorbidité, sans immunodépression ni signe de gravité : traitement ambulatoire, antalgiques, antibiotiques non systématiques, surveillance clinique. Antibiotiques (amoxicilline-acide clavulanique) si terrain fragile, grossesse, sepsis ou échec.",
    HAS, saisie=unique("+Non systématiques", "IV pendant 10 jours", "Oraux pendant 3 semaines", "Associés à des corticoïdes")))
C(Carte("div-v-chir", "287-12", "prises-en-charge", "Chirurgie de la maladie diverticulaire", "truefalse", 6,
    "Chirurgie de la maladie diverticulaire : vrai ou faux ?",
    ["Péritonite, fistule, sténose, abcès non drainable"],
    ["Selles", "Drain", "Récidive"],
    "Indications",
    "Chirurgie indiquée : péritonite généralisée (purulente ou stercorale), abcès non drainable ou échec du drainage, fistule (colovésicale), sténose, hémorragie non contrôlée. Le nombre de poussées ne suffit plus à poser l’indication d’une colectomie prophylactique, décidée au cas par cas.",
    HAS, saisie=vrai_faux("V Une péritonite stercorale relève de la chirurgie | Une péritonite stercorale relève des antibiotiques",
                          "V Un abcès accessible se draine par voie percutanée | Un abcès accessible se draine par laparotomie",
                          "F Deux poussées suffisent à indiquer une colectomie | Le nombre de poussées ne suffit pas à l’indication")))
C(Carte("div-v-diag", "287-04", "imagerie", "Diagnostic de la diverticulite", "single", 5,
    "Suspicion de diverticulite sigmoïdienne : examen de confirmation ?",
    ["Scanner injecté"],
    ["Coupes", "Infiltration", "Complications"],
    "Confirmer et classer",
    "Diverticule : hernie de la muqueuse colique. Diverticulose : présence de diverticules. Diverticulite : inflammation (douleur de la fosse iliaque gauche, fièvre, défense, CRP élevée), confirmée par scanner abdominopelvien injecté, qui recherche aussi les complications (abcès, perforation). Pas de coloscopie en phase aiguë.",
    CDU, saisie=unique("+Scanner injecté", "Coloscopie en urgence", "Lavement baryté", "Échographie endorectale")))
C(Carte("div-v-colo", "287-05", "imagerie", "Diagnostic différentiel de la diverticulite", "single", 6,
    "Diverticulite traitée : examen à distance pour éliminer un cancer ?",
    ["Coloscopie"],
    ["Muqueuse", "Biopsie", "Six semaines"],
    "Diagnostic différentiel",
    "Diagnostics différentiels : cancer colique (coloscopie à distance si diverticulite compliquée ou doute), appendicite, colite ischémique, MICI, pyélonéphrite, colique néphrétique, pathologie gynécologique (torsion, GEU, salpingite).",
    HAS, saisie=unique("+Coloscopie", "Scanner thoracique", "Dosage de l’ACE", "Échographie abdominale")))
C(Carte("div-w-hemorr", "287-06", "complications", "Hémorragie diverticulaire", "single", 6,
    "Sujet âgé sous antiagrégant, rectorragie abondante indolore : cause fréquente ?",
    ["Hémorragie diverticulaire"],
    ["Côlon droit", "Indolore", "Antiagrégant"],
    "Saignement artériel",
    "L’hémorragie diverticulaire est une cause fréquente de rectorragie abondante indolore du sujet âgé, favorisée par AINS et antithrombotiques ; souvent spontanément résolutive ; signes de gravité à rechercher.",
    CDU, saisie=unique("+Hémorragie diverticulaire", "Diverticulite", "Fissure anale", "Cancer du rectum")))
C(Carte("div-w-ttt-simple", "287-10", "medicaments", "Diverticulite non compliquée", "single", 6,
    "Diverticulite non compliquée chez un patient immunocompétent sans gravité : antibiothérapie ?",
    ["Pas systématiquement"],
    ["Symptomatique", "Ambulatoire", "Sélection"],
    "Traitement possible sans antibiotique",
    "La HAS 2017 : la diverticulite non compliquée, sans signe de gravité ni terrain particulier, peut être traitée sans antibiotique (antalgiques, surveillance) ; antibiothérapie si immunodépression, grossesse, gravité.",
    HAS, saisie=unique("+Pas systématiquement", "Oui, 6 semaines", "Oui, IV en réanimation", "Oui, chirurgie et antibiotiques pendant trois mois")))
C(Carte("div-w-chir", "287-12", "prises-en-charge", "Chirurgie de la diverticulite", "single", 6,
    "Diverticulite compliquée de péritonite stercorale : traitement ?",
    ["Chirurgie en urgence"],
    ["Hartmann", "Colectomie", "Lavage"],
    "Péritonite",
    "Une péritonite stercorale impose une chirurgie en urgence (intervention de Hartmann ou résection-anastomose protégée) ; une péritonite purulente peut relever d’un lavage-drainage ou d’une résection.",
    HAS, saisie=unique("+Chirurgie en urgence", "Antibiotique oral", "Drainage percutané", "Surveillance")))
C(Carte("div-w-diag-tdm", "287-04", "imagerie", "Diagnostic de diverticulite", "single", 6,
    "Suspicion de diverticulite : examen de confirmation recommandé ?",
    ["Scanner abdominopelvien injecté"],
    ["Infiltration", "Abcès", "Sigmoïde"],
    "Imagerie de référence",
    "Le diagnostic de diverticulite repose sur le scanner injecté (épaississement pariétal, infiltration de la graisse, recherche d’abcès, de perforation) ; la coloscopie est contre-indiquée en phase aiguë.",
    HAS, saisie=unique("+Scanner abdominopelvien injecté", "Coloscopie", "ASP", "Lavement baryté")))
C(Carte("div-w-ddx", "287-05", "maladies", "Diagnostic différentiel de la diverticulite", "single", 6,
    "Diverticulite compliquée : délai de la coloscopie à distance ?",
    ["6 à 8 semaines"],
    ["Inflammation", "Perforation", "Différé"],
    "Délai",
    "Un cancer colique peut mimer une diverticulite ; une coloscopie est recommandée à distance (6 à 8 semaines) en cas de forme compliquée ou de doute, ou si elle n’a pas été faite récemment.",
    HAS, saisie=unique("+6 à 8 semaines", "Dans les 24 heures", "Pendant la crise", "Au bout de deux ans de suivi")))
C(Carte("div-w-def", "287-01", "maladies", "Définitions", "single", 6,
    "Présence de multiples diverticules coliques asymptomatiques : terme ?",
    ["Diverticulose"],
    ["Hernie muqueuse", "Fréquente", "Âge"],
    "Sans inflammation",
    "Un diverticule est une hernie de la muqueuse à travers la musculeuse ; la diverticulose est la présence de diverticules ; la diverticulite est leur inflammation ; compliquée : abcès, péritonite, fistule, sténose.",
    CDU, saisie=unique("+Diverticulose", "Diverticulite", "Polypose", "Colite inflammatoire chronique")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("div-y-ur1", "287-06", "signes", "Péritonite diverticulaire", "multi", 4,
    "Signes de gravité d’une péritonite par perforation diverticulaire ?",
    ["Défense ou raideur généralisée", "Hypotension avec fièvre", "Air extradigestif au scanner"],
    ["Ventre de bois", "Choc", "Air libre"],
    "Urgence chirurgicale",
    "La péritonite généralisée associe douleur diffuse, contracture, fièvre et sepsis voire choc ; le scanner montre pneumopéritoine et épanchement. Elle impose une chirurgie urgente après réanimation et antibiothérapie.",
    HAS, saisie=multiple("+Défense ou raideur généralisée", "+Hypotension avec fièvre", "+Air extradigestif au scanner", "Douleur limitée à la fosse iliaque gauche", "Constipation récente isolée")))
C(Carte("div-y-ur2", "287-06", "prises-en-charge", "Hémorragie diverticulaire", "order", 5,
    "Rectorragie abondante d’origine diverticulaire : ordre de la prise en charge ?",
    ["Réanimation", "Angioscanner", "Embolisation ou chirurgie"],
    ["Stabiliser", "Localiser", "Traiter"],
    "Séquence",
    "D’abord réanimation (voies veineuses, remplissage, transfusion), puis localisation (endoscopie haute pour éliminer une cause haute si besoin, angioscanner), puis hémostase endoscopique ou radiologique ; chirurgie en cas d’échec.",
    HAS, saisie=ordre("Remplissage et transfusion", "Angioscanner abdominal", "Embolisation radiologique", "Colectomie si échec")))
C(Carte("div-y-ur3", "287-06", "maladies", "Hémorragie diverticulaire", "truefalse", 4,
    "Hémorragie diverticulaire : vrai ou faux ?",
    ["Vrai"],
    ["Évolution", "Côlon", "Douleur"],
    "Caractéristiques",
    "L’hémorragie diverticulaire, indolore, touche le sujet âgé souvent sous antiagrégant ou anticoagulant ; elle siège volontiers sur le côlon droit ; l’arrêt spontané est fréquent mais la récidive est possible.",
    HAS, saisie=vrai_faux("V Elle s’arrête souvent spontanément | Elle ne s’arrête que par chirurgie",
                          "V Elle peut récidiver | Elle ne récidive pas après un premier épisode",
                          "V Elle est le plus souvent indolore | Elle est le plus souvent très douloureuse")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("div-u-dg1", "287-04", "imagerie", "Diverticulite", "single", 5,
    "Diverticulite sigmoïdienne : délai de la coloscopie après l’épisode aigu ?",
    ["6 à 8 semaines"],
    ["Cancer", "Inflammation", "Perforation"],
    "À distance",
    "Coloscopie contre-indiquée en phase aiguë ; elle se fait à distance (6 à 8 semaines) en cas de forme compliquée ou de doute, pour éliminer un cancer ; le diagnostic initial repose sur le scanner abdominopelvien injecté.",
    HAS, saisie=unique("+6 à 8 semaines", "Dès l’entrée", "48 heures", "1 an")))
C(Carte("div-u-dg2", "287-04", "maladies", "Diverticule et diverticulose", "truefalse", 5,
    "Diverticules du côlon : vrai ou faux ?",
    ["Hernie muqueuse, diverticulose fortuite"],
    ["Paroi", "Découverte", "Endoscopie"],
    "Définitions",
    "Le diverticule est une hernie de la muqueuse colique à travers la musculeuse ; la diverticulose (diverticules multiples) est une découverte d’examen, asymptomatique ; la diverticulite est l’inflammation d’un diverticule ; les formes compliquées associent signes péritonéaux, abcès, fistule ou sténose.",
    CDU, saisie=vrai_faux("V Le diverticule est une hernie de la muqueuse colique | Le diverticule est une tumeur bénigne de la muqueuse",
                          "V La diverticulose est souvent une découverte d’examen | La diverticulose donne des douleurs quotidiennes",
                          "V La coloscopie est contre-indiquée en phase aiguë | La coloscopie se fait en urgence dans la diverticulite")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("div-s-ddx1", "287-05", "maladies", "Diverticulite et cancer", "single", 5,
    "Scanner : épaississement pariétal sigmoïdien court et irrégulier : diagnostic à redouter ?",
    ["Cancer colique"],
    ["Coloscopie", "Tumeur", "Perforation"],
    "Différentiel",
    "Diagnostics différentiels de la diverticulite : cancer colique (épaississement pariétal court, perforation tumorale), appendicite, colite ischémique ou infectieuse, MICI, pyélonéphrite, chez la femme salpingite, torsion d’annexe, grossesse extra-utérine.",
    HAS, saisie=unique("+Cancer colique", "Diverticulose simple", "Colite ischémique", "Appendicite")))
C(Carte("div-s-ddx2", "287-05", "maladies", "Femme jeune", "single", 5,
    "Femme en âge de procréer, douleur de fosse iliaque gauche : diagnostic gynécologique à éliminer d’abord ?",
    ["Grossesse extra-utérine"],
    ["hCG", "Annexe", "Âge de procréer"],
    "Différentiel",
    "Chez la femme jeune, avant de retenir une diverticulite, éliminer une grossesse extra-utérine (hCG), une salpingite ou une torsion d’annexe.",
    HAS, saisie=unique("+Grossesse extra-utérine", "Diverticulite", "Hernie inguinale", "Colique hépatique")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("div-g-ttt1", "287-10", "medicaments", "Diverticulite : antibiotique", "single", 6,
    "Diverticulite non compliquée chez un immunodéprimé : antibiothérapie de référence ?",
    ["Amoxicilline-acide clavulanique"],
    ["Terrain", "Indication"],
    "Molécule",
    "Diverticulite aiguë non compliquée : traitement ambulatoire, antalgiques, antibiotiques non systématiques chez l’immunocompétent sans gravité ; si indiqués (immunodépression, gravité, comorbidité) : amoxicilline-acide clavulanique 7 jours, ou fluoroquinolone + métronidazole si allergie.",
    HAS, saisie=unique("+Amoxicilline-acide clavulanique", "Vancomycine orale", "Fosfomycine-trométamol", "Pivmécillinam")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("div-d-def1", "287-01", "maladies", "Diverticule", "single", 4,
    "Diverticule colique : mécanisme de formation ?",
    ["Hernie muqueuse aux points de pénétration vasculaire"],
    ["Paroi", "Faiblesse"],
    "Mécanisme",
    "Diverticule : hernie de la muqueuse et de la sous-muqueuse à travers la musculeuse, aux points faibles de pénétration des vaisseaux. Diverticulose : présence de diverticules, surtout sigmoïdienne, asymptomatique le plus souvent. Diverticulite : l’infection d’un diverticule avec atteinte péricolique. Compliquée : abcès, péritonite purulente ou stercorale, fistule, sténose ; l’hémorragie complique la diverticulose.",
    HAS, saisie=unique("+Hernie muqueuse aux points de pénétration vasculaire", "Dilatation lymphatique", "Duplication intestinale congénitale", "Ulcération infectieuse")))
C(Carte("div-d-def2", "287-01", "maladies", "Péritonite diverticulaire", "single", 5,
    "Diverticulite perforée avec matières dans le péritoine : type de péritonite ?",
    ["Stercorale"],
    ["Hinchey IV", "Fécale"],
    "Contenu",
    "Péritonite purulente (Hinchey III) ou stercorale (Hinchey IV), plus grave.",
    HAS, saisie=unique("+Stercorale", "Biliaire", "Chimique", "Primitive")))
C(Carte("div-d-def3", "287-01", "maladies", "Diverticulose", "single", 5,
    "Diverticulose colique : expression habituelle ?",
    ["Asymptomatique"],
    ["Sigmoïde", "Âge"],
    "Clinique",
    "La diverticulose, surtout sigmoïdienne, est le plus souvent asymptomatique ; elle peut saigner.",
    HAS, saisie=unique("+Asymptomatique", "Douleur permanente", "Diarrhée chronique", "Occlusion")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("div-m-im1", "287-08", "imagerie", "Diverticulite : imagerie", "truefalse", 4,
    "Imagerie de la diverticulite : vrai ou faux ?",
    ["Évaluer"],
    ["Perforation", "Scanner"],
    "Imagerie",
    "Scanner abdominopelvien injecté pour confirmer et chercher les complications ; coloscopie contre-indiquée en phase aiguë (risque de perforation), proposée à 6-8 semaines si dépistage non à jour ou doute ; diverticulose asymptomatique : pas de surveillance.",
    HAS, saisie=vrai_faux("V Coloscopie contre-indiquée en phase aiguë | Coloscopie recommandée en phase aiguë", "V Coloscopie à distance si dépistage non à jour | Coloscopie à distance quel que soit le dépistage", "V Diverticulose asymptomatique : pas de surveillance | Diverticulose asymptomatique : coloscopie de contrôle à 5 ans", "V Scanner injecté pour confirmer | Échographie pour confirmer en première intention chez l’adulte")))
C(Carte("div-m-im2", "287-08", "seuils", "Coloscopie après diverticulite", "single", 4,
    "Délai de la coloscopie après une diverticulite ?",
    ["6 à 8 semaines"],
    ["Distance", "Dépistage"],
    "Délai",
    "Coloscopie proposée 6 à 8 semaines après l’épisode si dépistage du cancer colorectal non à jour ou doute diagnostique.",
    CDU, saisie=unique("+6 à 8 semaines", "48 heures", "6 mois", "2 ans")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("div-r-fdr1", "287-07", "etiologies", "Diverticulite : risque de complication", "truefalse", 5,
    "Diverticulite, risque de complication : vrai ou faux ?",
    ["Évaluer"],
    ["Immunodépression", "Récidive"],
    "Facteurs",
    "Facteurs de risque de complication : immunodépression (corticoïdes, chimiothérapie, transplantation, VIH à un stade avancé), AINS, aspirine ; la première poussée est souvent la plus grave et le nombre d’épisodes antérieurs n’augmente pas le risque de complication.",
    HAS, saisie=vrai_faux("V Première poussée souvent la plus grave | Troisième poussée souvent la plus grave", "V Nombre d’épisodes sans effet sur le risque | Risque croissant avec chaque épisode", "V Corticoïdes : risque accru | Corticoïdes : risque diminué")))
C(Carte("div-r-chir1", "287-12", "prises-en-charge", "Diverticulite : chirurgie", "match", 5,
    "Associer situation et chirurgie",
    ["Associer"],
    ["Péritonite", "Stomie"],
    "Indications",
    "Péritonite stercorale ou patient instable : intervention de Hartmann ; péritonite purulente : résection-anastomose avec stomie de protection ou Hartmann ; sigmoïdectomie élective par cœlioscopie si récidives altérant la qualité de vie, après une forme compliquée d’abcès, ou après 1 poussée chez l’immunodéprimé.",
    HAS, saisie=appariement(("Péritonite stercorale", "Hartmann"), ("Péritonite purulente stable", "Résection-anastomose protégée"), ("Récidives invalidantes", "Sigmoïdectomie élective"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("div-t-img1", "287-09", "imagerie", "Scanner de diverticulite", "multiple", 4,
    "Diverticulite au scanner : signes ?",
    ["Épaississement pariétal sigmoïdien", "Infiltration de la graisse", "Diverticules"],
    ["Hinchey", "Addition"],
    "Imagerie",
    "Diverticulose : petites images d’addition aériques. Diverticulite : épaississement pariétal sigmoïdien, infiltration de la graisse péricolique ; complications : abcès, bulles d’air extradigestives (perforation), épanchement péritonéal, fistule, sténose avec dilatation d’amont. La classification de Hinchey décrit la gravité des formes compliquées.",
    HAS, saisie=multiple("+Épaississement pariétal sigmoïdien", "+Infiltration de la graisse", "+Diverticules", "Calcifications pancréatiques", "Aérobilie")))
C(Carte("div-t-img2", "287-09", "imagerie", "Diverticulite compliquée au scanner", "match", 4,
    "Signe scanographique : complication ?",
    ["Appariement"],
    ["Hinchey", "Gravité"],
    "Imagerie",
    "Bulles d’air extradigestives : perforation. Collection : abcès. Dilatation d’amont : sténose. Épanchement péritonéal diffus : péritonite.",
    HAS, saisie=appariement(("Air extradigestif", "Perforation"), ("Collection péricolique", "Abcès"), ("Dilatation d’amont", "Sténose"))))
C(Carte("div-t-ttt1", "287-11", "medicaments", "Diverticulite compliquée : antibiotiques", "truefalse", 4,
    "Diverticulite compliquée : vrai ou faux ?",
    ["Évaluer"],
    ["Anaérobies", "Hospitalisation"],
    "Traitement",
    "Diverticulite compliquée : hospitalisation, antibiothérapie IV couvrant les entérobactéries et les anaérobies (amoxicilline-acide clavulanique, ou céphalosporine de 3e génération associée au métronidazole) ; abcès de petite taille (< 3-5 cm) : antibiotiques seuls ; plus volumineux : drainage percutané ; péritonite : chirurgie.",
    HAS, saisie=vrai_faux("V Couverture des anaérobies | Couverture des anaérobies inutile", "V Petit abcès : antibiotiques seuls | Petit abcès : colectomie d’emblée", "V C3G associée au métronidazole | C3G sans métronidazole")))
C(Carte("div-t-ttt2", "287-11", "prises-en-charge", "Abcès diverticulaire", "match", 4,
    "Diverticulite compliquée : traitement ?",
    ["Appariement"],
    ["Taille", "Hinchey"],
    "Traitement",
    "Abcès de petite taille : antibiothérapie seule ; abcès volumineux : drainage percutané radioguidé ; péritonite purulente ou stercorale : chirurgie en urgence.",
    HAS, saisie=appariement(("Abcès < 3 cm", "Antibiothérapie seule"), ("Abcès de 6 cm", "Drainage percutané"), ("Péritonite stercorale", "Chirurgie urgente"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("div-l-phy1", "287-03", "mecanismes", "Physiopathologie diverticulaire", "match", 4,
    "Phénomène et mécanisme : appariez.",
    ["Appariement"],
    ["Côlon", "Sigmoïde"],
    "Mécanismes",
    "Diverticules : hernies muqueuses aux points de faiblesse de la paroi (pénétration des vaisseaux droits), favorisées par l’hyperpression des contractions du sigmoïde (côlon de petit calibre) et d’altérations du tissu conjonctif liées à l’âge. Hémorragie diverticulaire : rupture de l’artériole au collet du diverticule. Diverticulite : inflammation (micro-perforation) du diverticule.",
    CDU, saisie=appariement(("Formation du diverticule", "Point de pénétration des vaisseaux droits"), ("Hémorragie diverticulaire", "Rupture artériolaire au collet"), ("Diverticulite", "Inflammation péridiverticulaire"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("div-a-epi1", "287-02", "sante-publique", "Fréquence de la diverticulose", "match", 3,
    "Âge et fréquence de la diverticulose : appariez.",
    ["Appariement"],
    ["Côlon", "Âge"],
    "Prévalence",
    "Diverticulose très fréquente en Occident : environ un tiers des personnes de plus de 60 ans, la moitié après 80 ans. Complications (diverticulite ≈ 4 %, plus rarement hémorragie) chez une minorité.",
    HAS, saisie=appariement(("Plus de 60 ans", "Un tiers"), ("Plus de 80 ans", "La moitié"), ("Diverticulite au cours de la vie", "Environ 4 %"))))

# --- couverture 2026-12 (vague 24) ---
C(Carte("div-n2-abs1", "287-10", "prises-en-charge", "Diverticulite non compliquée", "truefalse", 3,
    "Diverticulite non compliquée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Côlon", "Antibiotique"],
    "Traitement",
    "Diverticulite non compliquée confirmée au scanner, sans signe de gravité ni comorbidité : traitement ambulatoire, antibiotique non indispensable (antalgiques, surveillance). Antibiothérapie indiquée chez l’immunodéprimé, la femme enceinte, si comorbidité ou sepsis : amoxicilline-acide clavulanique, ou fluoroquinolone + métronidazole si allergie.",
    HAS, saisie=vrai_faux("V Sans antibiotique possible | Antibiotique indispensable ici", "V Antibiotique chez l’immunodéprimé | Pas d’antibiotique chez l’immunodéprimé", "V Prise en charge ambulatoire possible | Hospitalisation dans les cas simples")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("div-q2-dd1", "287-05", "maladies", "Diverticulite : différentiels", "truefalse", 3,
    "Diverticulite sigmoïdienne : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Côlon", "Scanner"],
    "Différentiels",
    "Diagnostics différentiels : cancer colique (épaississement pariétal court, perforation tumorale), maladie de Crohn, colite ischémique, appendicite, pyélonéphrite, chez la femme kyste ovarien ou salpingite. Coloscopie à distance si doute avec un cancer ou si elle n’a pas été faite récemment.",
    HAS, saisie=vrai_faux("V Épaississement court : craindre un cancer | Épaississement court : typique de diverticulite", "V Coloscopie à distance si doute | Coloscopie en urgence", "V Kyste ovarien : différentiel | Kyste ovarien : hors champ")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("div-r2-dgn1", "287-04", "imagerie", "Diverticulite : diagnostic", "truefalse", 3,
    "Diagnostic de diverticulite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Côlon", "Fosse iliaque"],
    "Scanner",
    "Diverticulose : présence de diverticules (asymptomatique). Diverticulite : douleur de fosse iliaque gauche, fièvre, troubles du transit, syndrome inflammatoire. Scanner abdominopelvien injecté recommandé devant toute suspicion (sauf récidive typique chez un patient connu) ; formes compliquées : abcès, péritonite (signes péritonéaux), fistule colovésicale, sténose.",
    HAS, saisie=vrai_faux("V Scanner devant toute suspicion | Coloscopie en urgence", "V Fistule colovésicale possible | Fistule exclue", "V Diverticulose souvent asymptomatique | Diverticulose douloureuse en règle")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("div-s2-urg1", "287-06", "complications", "Urgences de la maladie diverticulaire", "match", 3,
    "Associer chaque élément à la complication diverticulaire concernée.",
    ["Appariement"],
    ["Côlon", "Urgence"],
    "Deux urgences",
    "Deux urgences compliquent la maladie diverticulaire : la péritonite (purulente ou stercorale par perforation : contracture, pneumopéritoine, chirurgie) et l’hémorragie diverticulaire (indolore, rectorragies abondantes, sujet âgé souvent sous antiagrégant ; elle siège volontiers sur le côlon droit ; arrêt spontané fréquent mais récidive possible ; endoscopie haute pour éliminer une cause haute si besoin, coloscopie puis hémostase endoscopique).",
    CDU, saisie=appariement(("Pneumopéritoine", "Péritonite"), ("Rectorragies indolores", "Hémorragie diverticulaire"), ("Côlon droit", "Siège fréquent du saignement"))))

# --- couverture 2026-12 (vague 34) ---
C(Carte("div-b3-abs1", "287-10", "prises-en-charge", "Diverticulite simple : sans antibiotique", "truefalse", 2,
    "Diverticulite non compliquée : place des antibiotiques, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Côlon", "Antibiotique"],
    "Simple",
    "Diverticulite non compliquée confirmée au scanner, sans signe de gravité ni comorbidité : traitement ambulatoire symptomatique, antibiothérapie non systématique ; elle reste indiquée chez l’immunodéprimé ou en cas de terrain particulier (amoxicilline-acide clavulanique, ou fluoroquinolone + métronidazole si allergie).",
    HAS, saisie=vrai_faux("V Antibiotique non systématique sans comorbidité | Antibiotique pour chacun", "V Antibiotique chez l’immunodéprimé | Pas d’antibiotique chez l’immunodéprimé", "V Diagnostic confirmé au scanner | Diagnostic confirmé à la coloscopie aiguë")))
C(Carte("div-b3-scan1", "287-04", "imagerie", "Diverticulite : scanner", "multiple", 2,
    "Diverticulite : signes au scanner ?",
    ["Épaississement pariétal", "Infiltration de la graisse", "Abcès éventuel"],
    ["Côlon", "Scanner"],
    "Scanner",
    "Diverticulite : douleur de la fosse iliaque gauche, fièvre, troubles du transit, syndrome inflammatoire ; scanner abdominopelvien injecté (sauf récidive typique chez un patient connu), qui montre l’épaississement pariétal, l’infiltration de la graisse péricolique et recherche aussi les complications (abcès, perforation) ; les formes compliquées associent signes péritonéaux ; coloscopie à distance.",
    CDU, saisie=multiple("+Épaississement pariétal", "+Infiltration de la graisse", "+Abcès éventuel", "Image en pile d’assiettes", "Image en cocarde du grêle")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("div-c3-hem1", "287-06", "prises-en-charge", "Hémorragie diverticulaire : démarche", "multiple", 2,
    "Rectorragie abondante diverticulaire : prise en charge ?",
    ["Endoscopie haute si besoin", "Coloscopie après préparation", "Réanimation et transfusion"],
    ["Côlon", "Saignement"],
    "Prise en charge",
    "Deux urgences compliquent la maladie diverticulaire : péritonite (perforation) et hémorragie ; l’hémorragie diverticulaire touche le sujet âgé souvent sous antiagrégant, favorisée par AINS et anticoagulants ; réanimation et transfusion, endoscopie haute pour éliminer une cause haute si besoin, coloscopie après préparation puis hémostase endoscopique, angioscanner et embolisation si instable ; arrêt spontané fréquent.",
    HAS, saisie=multiple("+Endoscopie haute si besoin", "+Coloscopie après préparation", "+Réanimation et transfusion", "Laparotomie exploratrice d’emblée", "Antiagrégant plaquettaire")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("div-d3-cplx1", "287-01", "maladies", "Diverticulite compliquée", "match", 2,
    "Forme de diverticulite et définition : appariez.",
    ["Appariement"],
    ["Côlon", "Sigmoïde"],
    "Formes",
    "Diverticule : hernie de la muqueuse colique à travers la musculeuse aux points de pénétration vasculaire ; diverticulose : présence de diverticules, asymptomatique le plus souvent ; diverticulite : inflammation ou infection d’un diverticule ; diverticulite compliquée : abcès, péritonite (purulente ou stercorale), fistule (colovésicale : pneumaturie, fécalurie), occlusion, hémorragie.",
    CDU, saisie=appariement(("Diverticulose", "Diverticules sans inflammation"), ("Diverticulite", "Inflammation d’un diverticule"), ("Fistule colovésicale", "Pneumaturie"), ("Péritonite stercorale", "Matières dans le péritoine"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("div-i3-hem1", "287-06", "prises-en-charge", "Hémorragie diverticulaire", "truefalse", 2,
    "Rectorragie abondante sur diverticulose, évolution et facteurs : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Côlon", "Sang"],
    "Hémorragie",
    "Hémorragie diverticulaire : rectorragie abondante indolore, favorisée par AINS et antithrombotiques, anémie aiguë ; arrêt spontané fréquent mais récidive possible ; deux voies veineuses, transfusion si besoin, coloscopie puis hémostase endoscopique, angioscanner si saignement actif.",
    CDU, saisie=vrai_faux("V Arrêt spontané fréquent | Arrêt spontané exceptionnel", "V Favorisée par les AINS | Prévenue par les AINS", "F Douleur intense de règle | Rectorragie habituellement indolore")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("div-t3-all1", "287-10", "medicaments", "Diverticulite : allergie", "unique", 2,
    "Diverticulite non compliquée à traiter, allergie aux bêtalactamines : antibiothérapie ?",
    ["Fluoroquinolone + métronidazole"],
    ["Côlon", "Allergie"],
    "Schéma",
    "Diverticulite aiguë non compliquée : antibiothérapie non systématique sans signe de gravité ni terrain particulier, elle reste indiquée chez l’immunodéprimé, la femme enceinte, en cas de sepsis : amoxicilline-acide clavulanique, ou fluoroquinolone + métronidazole si allergie ; antalgiques, éviter les AINS.",
    HAS, saisie=unique("+Fluoroquinolone + métronidazole", "Amoxicilline seule à forte dose", "Vancomycine orale", "Fosfomycine monodose")))
C(Carte("div-t3-rec1", "287-04", "imagerie", "Diverticulite récidivante : scanner", "unique", 2,
    "Récidive typique de diverticulite chez un patient connu : scanner ?",
    ["Pas toujours nécessaire"],
    ["Côlon", "Scanner"],
    "Scanner",
    "Diverticulose : présence de diverticules ; diverticulite : douleur de la fosse iliaque gauche, fièvre, syndrome inflammatoire, troubles du transit ; scanner pour confirmer et rechercher une complication, sauf récidive typique chez un patient connu ; les formes compliquées associent signes péritonéaux, abcès, fistule ; coloscopie à distance.",
    HAS, saisie=unique("+Pas toujours nécessaire", "Obligatoire à chaque épisode", "Remplacé par une coloscopie en urgence", "Contre-indiqué")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-287-01", "287-05", "imagerie", "Diverticulose", "unique", 5,
    "Diverticulite du sujet âgé : quel signe scanographique évoque plutôt un cancer ?",
    ["Épaississement court et asymétrique"],
    ["Ganglions voisins", "Coloscopie"],
    "Imagerie",
    "Un raccordement brusque et des adénopathies évoquent une tumeur.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Épaississement court et asymétrique", "Graisse infiltrée étendue", "Bulle d’air extradigestive", "Diverticules multiples")))
C(Carte("v70-287-02", "287-12", "medicaments", "Diverticulite", "unique", 5,
    "Fistule entre côlon et vessie d’origine diverticulaire : quel signe l’évoque ?",
    ["Pneumaturie"],
    ["Bulles dans les urines", "Infections répétées"],
    "Traitement",
    "Gaz et parfois matières dans les urines : fistule colovésicale, à opérer.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Pneumaturie", "Pollakiurie", "Dysurie initiale", "Anurie")))
C(Carte("v70-287-03", "287-12", "medicaments", "Diverticulite", "unique", 4,
    "Diverticulite récidivante non compliquée : la chirurgie est-elle systématique ?",
    ["Non, au cas par cas"],
    ["Qualité de vie", "Décision partagée"],
    "Principe",
    "L’indication ne dépend plus du nombre de poussées mais du retentissement.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Non, au cas par cas", "Non, elle est interdite", "Oui, dès la deuxième", "Oui, avant 40 ans")))
C(Carte("v70-287-04", "287-12", "medicaments", "Diverticulite", "unique", 5,
    "Immunodéprimé guéri d’une diverticulite : quelle proposition chirurgicale ?",
    ["Sigmoïdectomie prophylactique"],
    ["Risque de forme grave", "À froid"],
    "Traitement",
    "Greffé, corticoïdes, chimiothérapie : l’intervention à froid se discute dès une poussée.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Sigmoïdectomie prophylactique", "Colostomie définitive", "Appendicectomie", "Coloplastie droite")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-287-05", "287-05", "etiologies", "Diverticulite", "unique", 6,
    "Sigmoïdite supposée, scanner : ovale graisseux au contact du côlon, quelle cause ?",
    ["Appendagite épiploïque"],
    ["CRP peu élevée", "Guérison en une semaine"],
    "Étiologie",
    "Torsion d’une frange graisseuse : antalgiques seuls.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Appendagite épiploïque", "Abcès diverticulaire", "Lymphome", "Volvulus")))
C(Carte("v70-287-06", "287-07", "sante-publique", "Diverticulose", "unique", 5,
    "Diverticulose colique après 80 ans : quelle fréquence ?",
    ["Plus de la moitié"],
    ["Souvent muette", "Sigmoïde"],
    "Proportion",
    "Moins de 5 % feront une diverticulite.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Plus de la moitié", "Un sur cent", "Un sur vingt", "Un sur dix")))
C(Carte("v70-287-07", "287-07", "complications", "Diverticulose", "unique", 5,
    "Diverticules coliques : quelle complication non infectieuse ?",
    ["Hémorragie"],
    ["Rectorragie abondante", "Côlon droit"],
    "Repère",
    "Elle s’arrête seule dans 80 % des cas.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Hémorragie", "Occlusion du grêle", "Cancer", "Fissure anale")))
C(Carte("v70-287-08", "287-07", "complications", "Diverticulose", "unique", 5,
    "Quel antalgique favorise les complications des diverticules ?",
    ["AINS"],
    ["Perforation", "Saignement"],
    "Repère",
    "Corticoïdes et opioïdes augmentent aussi le risque de perforation.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+AINS", "Paracétamol", "Codéine faible dose", "Néfopam")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-287-09", "287-10", "signes", "Diverticulite", "unique", 6,
    "Diverticulite non compliquée : quand revoir le patient sans antibiotique ?",
    ["Après 2 ou 3 jours"],
    ["Reprise si fièvre ou douleur", "Traitement symptomatique"],
    "Délai",
    "Une aggravation fait répéter le scanner.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Après 2 ou 3 jours", "Après 6 semaines", "À la demande seule", "Aucun contrôle")))
C(Carte("v70-287-10", "287-12", "prises-en-charge", "Maladie diverticulaire", "unique", 7,
    "Diverticulite, abcès de plus de 3 cm : quel geste avec l’antibiotique ?",
    ["Drainage radiologique"],
    ["Guidé par scanner", "Stade Hinchey I-II"],
    "Geste",
    "La colectomie se discute ensuite, à froid.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Drainage radiologique", "Embolisation", "Coloscopie", "Stomie d’emblée")))
C(Carte("v70-287-11", "287-12", "prises-en-charge", "Maladie diverticulaire", "unique", 7,
    "Sténose diverticulaire du côlon gauche : quel traitement ?",
    ["Sigmoïdectomie élective"],
    ["Cancer à exclure", "Anastomose en un temps"],
    "Prise en charge",
    "Six à huit semaines après la poussée.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Sigmoïdectomie élective", "Laxatifs à vie", "Dilatation annuelle", "Antibiotique prolongé")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-287-12", "287-10", "medicaments", "Diverticulite", "unique", 7,
    "Diverticulite simple à domicile : quel antalgique éviter ?",
    ["AINS"],
    ["Risque de perforation", "Réévaluation à 48-72 h"],
    "Traitement",
    "Corticoïdes et opiacés augmentent aussi ce risque.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+AINS", "Paracétamol", "Phloroglucinol", "Trimébutine")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-287-13", "287-04", "scores", "Diverticulite", "unique", 7,
    "Classification de Hinchey : que désigne le stade IV ?",
    ["Péritonite stercorale"],
    ["Chirurgie en urgence", "Selles dans le ventre"],
    "Évaluation",
    "Stade I : abcès péricolique.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Péritonite stercorale", "Abcès péricolique", "Abcès pelvien", "Péritonite purulente")))
C(Carte("v70-287-14", "287-05", "maladies", "Diverticulite", "unique", 7,
    "Douleur en fosse iliaque droite, 45 ans, appendice normal : quel diverticule ?",
    ["Diverticule de Meckel"],
    ["Reste du canal vitellin", "Muqueuse gastrique"],
    "Diagnostic",
    "Hémorragie chez l’enfant, inflammation chez l’adulte.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Diverticule de Meckel", "Diverticule de Zenker", "Diverticule vésical", "Diverticule épiphrénique")))
C(Carte("v70-287-15", "287-06", "medicaments", "Diverticulite", "unique", 7,
    "Hémorragie diverticulaire : quel traitement reprendre sans tarder chez le coronarien ?",
    ["Aspirine en prévention secondaire"],
    ["Risque d’infarctus à l’arrêt", "Cinq jours au plus"],
    "Repère",
    "Aspirine de prévention primaire : arrêt définitif.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 287, diverticulose et diverticulite", "https://www.snfge.org"), saisie=unique("+Aspirine en prévention secondaire", "Ibuprofène", "AVK à double dose", "Corticoïde oral")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-287-16", "287-01", "mecanismes", "Diverticules", "unique", 7,
    "Diverticules coliques : quel segment est presque toujours atteint ?",
    ["Sigmoïde"],
    ["Pression maximale", "Rectum épargné"],
    "Anatomie",
    "Côlon droit : fréquent en Asie.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 287, diverticulose et diverticulite", "https://www.snfge.org"), saisie=unique("+Sigmoïde", "Cæcum", "Appendice", "Transverse")))
C(Carte("v70-287-17", "287-01", "mecanismes", "Diverticules", "unique", 7,
    "Diverticule colique : quelles couches composent sa paroi ?",
    ["Muqueuse et séreuse"],
    ["Pas de musculeuse", "Pseudo-diverticule"],
    "Mécanisme",
    "Hernie au passage des vaisseaux droits.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 287, diverticulose et diverticulite", "https://www.snfge.org"), saisie=unique("+Muqueuse et séreuse", "Toutes les couches", "Muscle seul", "Séreuse et muscle")))
C(Carte("v70-287-18", "287-11", "medicaments", "Diverticulite", "unique", 7,
    "Hémorragie diverticulaire : quelle évolution la plus fréquente ?",
    ["Arrêt spontané"],
    ["Trois cas sur quatre", "Coloscopie ensuite"],
    "Traitement",
    "Angioscanner si instable.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Arrêt spontané", "Choc constant", "Colectomie en urgence", "Récidive quotidienne")))
C(Carte("v70-287-19", "287-11", "medicaments", "Diverticulite", "unique", 7,
    "Péritonite diverticulaire : quelle opération classique ?",
    ["Hartmann"],
    ["Résection du sigmoïde", "Colostomie terminale"],
    "Traitement",
    "Rétablissement après 3 à 6 mois.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Hartmann", "Whipple", "Lichtenstein", "Nissen")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-287-20", "287-07", "etiologies", "Diverticulose", "unique", 7,
    "Quel facteur alimentaire protège des complications diverticulaires ?",
    ["Fibres"],
    ["Activité physique aussi", "Obésité délétère"],
    "Risque",
    "Noix et graines : autorisées.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Fibres", "Viande rouge", "Alcool", "Graines à éviter")))
C(Carte("v70-287-21", "287-11", "prises-en-charge", "Diverticulite", "unique", 7,
    "Diverticulite non compliquée sans terrain à risque : quels antibiotiques ?",
    ["Aucun"],
    ["Antalgiques", "Recontrôle à 48-72 h"],
    "Antibiothérapie",
    "Terrain fragile : traiter.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Aucun", "Céfotaxime-métronidazole", "Vancomycine", "Carbapénème")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-287-22", "287-02", "sante-publique", "Diverticulose", "unique", 7,
    "Diverticulose : quelle part des porteurs aura une diverticulite ?",
    ["< 5 %"],
    ["Le plus souvent muette", "Pas de régime sans pépins"],
    "Seuil",
    "Récidive : ≈ 20 %.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+< 5 %", "≈ 50 %", "≈ 90 %", "≈ 30 %")))
C(Carte("v70-287-23", "287-03", "sante-publique", "Diverticulose", "unique", 7,
    "Diverticules sigmoïdiens en Europe : quel type anatomique ?",
    ["Faux diverticules"],
    ["Muqueuse sans musculeuse", "Zones de passage des vaisseaux"],
    "Anatomie",
    "Asie : côlon droit, vrais.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 287, diverticulose et diverticulite", "https://www.snfge.org"), saisie=unique("+Faux diverticules", "Vrais diverticules", "Diverticules de Meckel", "Duplications")))
C(Carte("v71-287-01", "287-10", "medicaments", "Chimiothérapie et sigmoïde", "unique", 3,
    "Diverticulite simple sous chimiothérapie : quel antibiotique en première intention ?",
    ["Amoxicilline-acide clavulanique"],
    ["Anaérobies et entérobactéries", "7 jours"],
    "Antibiotique",
    "Terrain fragile et grossesse justifient aussi de traiter.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Amoxicilline-acide clavulanique", "Fluoroquinolone seule", "Azithromycine orale", "Vancomycine orale")))
C(Carte("v71-287-02", "287-10", "medicaments", "Choc sous pénicilline", "unique", 4,
    "Diverticulite et antécédent d’anaphylaxie à la pénicilline : quelle association ?",
    ["Fluoroquinolone + métronidazole"],
    ["Anaérobies couverts", "Voie orale possible"],
    "Association",
    "Le métronidazole couvre les anaérobies.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Fluoroquinolone + métronidazole", "Ceftriaxone + métronidazole", "Amoxicilline + gentamicine", "Pipéracilline + tazobactam")))
C(Carte("v71-287-03", "287-10", "prises-en-charge", "Rendez-vous de contrôle", "unique", 3,
    "Diverticulite simple non traitée par antibiotique : quel délai de réévaluation ?",
    ["Après 2 ou 3 jours"],
    ["Fièvre à surveiller", "Domicile"],
    "Délai",
    "Une aggravation impose un nouveau scanner.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Après 2 ou 3 jours", "Après 2 ou 3 semaines", "Après 6 mois", "Le jour même, toutes les six heures")))
C(Carte("v71-287-04", "287-10", "medicaments", "Le comprimé de trop", "unique", 2,
    "Quels médicaments augmentent le risque de perforation d’un diverticule ?",
    ["AINS"],
    ["Ibuprofène", "Hémorragie possible"],
    "Classe",
    "Le paracétamol est l’antalgique à préférer.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+AINS", "Paracétamol", "Phloroglucinol", "Antihistaminiques H1")))
C(Carte("v71-287-05", "287-06", "medicaments", "Deux raisons de prendre de l’aspirine", "unique", 4,
    "Saignement colique contrôlé : quelle prescription d’un patient stenté rétablir en quelques jours ?",
    ["Aspirine en prévention secondaire"],
    ["Bénéfice cardiaque", "Reprise précoce"],
    "Prescription",
    "L’arrêt prolongé augmente la mortalité cardiaque.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 287, diverticulose et diverticulite", "https://www.snfge.org"), saisie=unique("+Aspirine en prévention secondaire", "Aspirine en prévention primaire", "Ibuprofène au long cours", "Corticoïde oral")))
C(Carte("v71-287-06", "287-10", "prises-en-charge", "Une ordonnance allégée", "unique", 2,
    "Sigmoïdite simple au scanner, terrain sain : faut-il prescrire un antibiotique ?",
    ["Pas systématiquement"],
    ["Ni abcès ni perforation", "Réévaluation à 48 heures"],
    "Conduite",
    "On le réserve aux terrains fragiles, aux signes de gravité et aux échecs.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Pas systématiquement", "Oui, pendant sept jours", "Oui, en intraveineux", "Non, contre-indiqué")))
C(Carte("v71-287-07", "287-12", "prises-en-charge", "Du pus et des selles", "unique", 1,
    "Diverticulite de stade Hinchey IV : quel traitement ?",
    ["Chirurgie en urgence"],
    ["Péritonite stercorale", "Hartmann possible"],
    "Traitement",
    "L’intervention de Hartmann est une option classique.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Chirurgie en urgence", "Antibiotique oral à domicile", "Drainage radiologique seul", "Régime sans résidu")))
C(Carte("v71-287-08", "287-12", "signes", "Des bulles dans les urines", "unique", 1,
    "Infections urinaires à répétition après une diverticulite : quel signe urinaire évocateur ?",
    ["Pneumaturie"],
    ["Fistule colovésicale", "Selles parfois visibles"],
    "Signe",
    "Le patient décrit des bulles dans les urines.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Pneumaturie", "Oligurie", "Nycturie", "Glycosurie")))
C(Carte("v71-287-09", "287-12", "prises-en-charge", "Avant la prochaine poussée", "unique", 3,
    "Greffé rénal remis d’une poussée diverticulaire : quelle option discuter à froid ?",
    ["Sigmoïdectomie prophylactique"],
    ["Risque de perforation accru", "Chirurgie à froid"],
    "Option",
    "Chez lui, la prochaine poussée se perfore plus souvent.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Sigmoïdectomie prophylactique", "Colectomie totale", "Antibiotique à vie", "Colostomie définitive")))
C(Carte("v71-287-10", "287-12", "prises-en-charge", "Trop gros pour les comprimés", "unique", 2,
    "Hinchey II, collection de 5 cm : quel geste associer aux antibiotiques ?",
    ["Drainage radiologique"],
    ["Guidé par scanner", "À partir de 3 cm"],
    "Geste",
    "En dessous de cette taille, les antibiotiques suffisent souvent.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Drainage radiologique", "Coloscopie", "Lavement", "Colostomie")))
C(Carte("v71-287-11", "287-04", "prises-en-charge", "Attendre que le côlon refroidisse", "unique", 2,
    "Sigmoïdite guérie : à quelle échéance programmer l’endoscopie du côlon ?",
    ["6 à 8 semaines"],
    ["Risque de perforation à chaud", "Cancer à écarter"],
    "Échéance",
    "À chaud, l’insufflation pourrait perforer.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+6 à 8 semaines", "2 à 3 jours", "10 à 12 jours", "9 à 12 mois")))
C(Carte("v71-287-12", "287-04", "imagerie", "Il reconnaît sa douleur", "unique", 2,
    "Sigmoïdite déjà documentée, même douleur sans gravité : quelle place pour l’imagerie ?",
    ["Pas toujours nécessaire"],
    ["Tableau typique", "Aucun signe de complication"],
    "Imagerie",
    "Une complication suspectée, elle, impose le scanner.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Pas toujours nécessaire", "Obligatoire dans les deux heures", "Répétée deux fois par semaine", "Remplacée par une coloscopie")))
C(Carte("v71-287-13", "287-04", "complications", "Des selles dans la cavité", "unique", 2,
    "Diverticule largement perforé avec selles dans le ventre : quelle complication ?",
    ["Péritonite stercorale"],
    ["Choc septique", "Intervention de Hartmann"],
    "Complication",
    "C’est le stade le plus grave de Hinchey.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Péritonite stercorale", "Abcès pelvien", "Fistule colovésicale", "Sténose sigmoïdienne")))
C(Carte("v71-287-14", "287-01", "signes", "Un S sous pression", "unique", 6,
    "Diverticulose en Occident : où prédomine-t-elle ?",
    ["Au sigmoïde"],
    ["Pression élevée", "Fosse iliaque gauche"],
    "Siège",
    "Le rectum est toujours épargné.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 287, diverticulose et diverticulite", "https://www.snfge.org"), saisie=unique("+Au sigmoïde", "Au cæcum", "Au rectum", "Au transverse")))
C(Carte("v71-287-15", "287-01", "mecanismes", "Une paroi incomplète", "unique", 7,
    "Pseudo-diverticule du côlon : quelles tuniques le constituent ?",
    ["La muqueuse et la séreuse"],
    ["Point de pénétration vasculaire", "Fragilité"],
    "Tuniques",
    "L’absence de musculeuse explique saignement et perforation.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 287, diverticulose et diverticulite", "https://www.snfge.org"), saisie=unique("+La muqueuse et la séreuse", "La musculeuse seule", "Les quatre tuniques", "La sous-muqueuse et la musculeuse")))
C(Carte("v71-287-16", "287-05", "maladies", "La règle des deux", "unique", 7,
    "Reliquat du canal omphalo-mésentérique enflammé : quel diverticule ?",
    ["Le diverticule de Meckel"],
    ["Iléon", "60 cm de la valvule"],
    "Diverticule",
    "Il peut aussi saigner, par hétérotopie gastrique.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Le diverticule de Meckel", "Le diverticule de Zenker", "Un diverticule sigmoïdien", "Un diverticule duodénal")))
C(Carte("v71-287-17", "287-05", "imagerie", "Vérifier derrière l’inflammation", "unique", 6,
    "Paroi sigmoïdienne épaissie, crise guérie : quel examen écarte une tumeur ?",
    ["Coloscopie"],
    ["Six semaines après", "Biopsies possibles"],
    "Examen",
    "On l’évite en pleine crise pour ne pas perforer.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Coloscopie", "Lavement baryté", "Échographie", "Transit du grêle")))
C(Carte("v71-287-18", "287-05", "seuils", "Laisser refroidir", "unique", 6,
    "Abcès sigmoïdien traité : après combien de temps faire l’endoscopie ?",
    ["6 à 8 semaines"],
    ["Risque de perforation", "Cancer à écarter"],
    "Délai",
    "Une chirurgie peut suivre cette vérification.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+6 à 8 semaines", "6 à 8 jours", "6 à 8 mois", "6 à 8 heures")))
C(Carte("v71-287-19", "287-05", "maladies", "Un petit pendentif graisseux", "unique", 6,
    "Fosse iliaque gauche douloureuse, CRP presque normale, nodule graisseux : quel diagnostic ?",
    ["Appendagite épiploïque"],
    ["Bénin", "Guérison en dix jours"],
    "Diagnostic",
    "Un antalgique suffit, sans antibiotique.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Appendagite épiploïque", "Diverticulite perforée", "Colite ischémique", "Volvulus du sigmoïde")))
C(Carte("v71-287-20", "287-08", "imagerie", "Le bon examen, le bon moment", "unique", 4,
    "Imagerie de la diverticulite : quelle exploration est à proscrire au début ?",
    ["Coloscopie en phase aiguë"],
    ["Risque de perforation", "À reporter"],
    "Examen",
    "Le scanner injecté confirme le diagnostic.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Coloscopie en phase aiguë", "Échographie au lit", "Scanner injecté", "IRM avec gadolinium")))
C(Carte("v71-287-21", "287-09", "imagerie", "Un côlon en coupe", "unique", 4,
    "Diverticulite au scanner : quel signe touche la paroi du côlon ?",
    ["Épaississement pariétal sigmoïdien"],
    ["Graisse infiltrée", "Produit de contraste"],
    "Signe",
    "L’infiltration de la graisse voisine complète le tableau.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Épaississement pariétal sigmoïdien", "Amincissement cæcal", "Calcification rectale", "Pneumatose du grêle")))
C(Carte("v71-287-22", "287-09", "imagerie", "Une poche à ponctionner", "unique", 4,
    "Diverticulite compliquée d’un abcès : quel signe scanographique ?",
    ["Collection péricolique"],
    ["Paroi rehaussée", "Drainage au-delà de 3 cm"],
    "Signe",
    "Un air hors du tube digestif signe une perforation.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Collection péricolique", "Dilatation d’amont", "Bulles à distance", "Thrombus porte")))
C(Carte("v71-287-23", "287-11", "complications", "Un saignement impressionnant", "unique", 7,
    "Rectorragie diverticulaire abondante : comment se termine-t-elle le plus souvent ?",
    ["Arrêt spontané"],
    ["Quatre fois sur cinq", "Récidive possible"],
    "Évolution",
    "Un quart environ des patients saigne à nouveau.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Arrêt spontané", "Colectomie en urgence", "Choc mortel", "Perforation secondaire")))
C(Carte("v71-287-24", "287-11", "prises-en-charge", "Deux temps opératoires", "unique", 7,
    "Sigmoïdite perforée avec choc : quelle intervention sans anastomose ?",
    ["Hartmann"],
    ["Colostomie terminale", "Rétablissement plus tard"],
    "Intervention",
    "Le rétablissement a lieu trois à six mois après.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Hartmann", "Whipple", "Lewis-Santy", "Miles")))
C(Carte("v71-287-25", "287-11", "medicaments", "Une ordonnance à rédiger", "unique", 7,
    "Sigmoïdite Hinchey Ia sans comorbidité : quels antibiotiques ?",
    ["Aucun"],
    ["Paracétamol", "Réévaluation à 48-72 heures"],
    "Antibiotiques",
    "L’immunodépression et la grossesse font exception.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Aucun", "Amoxicilline-clavulanate dix jours", "Métronidazole seul", "Céphalosporine et aminoside")))
C(Carte("v71-287-26", "287-08", "prises-en-charge", "Le bon délai", "unique", 4,
    "Diverticulite traitée, test de dépistage jamais fait : quand examiner le côlon ?",
    ["6 à 8 semaines"],
    ["Inflammation éteinte", "Cancer à écarter"],
    "Délai",
    "Un cancer peut prendre l’aspect d’une diverticulite.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+6 à 8 semaines", "2 à 3 jours", "5 à 6 ans", "12 à 18 mois")))
C(Carte("v71-287-27", "287-12", "prises-en-charge", "Le bloc sans discuter", "unique", 6,
    "Chirurgie de la maladie diverticulaire : quelle situation en relève d’emblée ?",
    ["Une péritonite stercorale"],
    ["Matières dans l’abdomen", "Choc possible"],
    "Situation",
    "Un abcès accessible se draine d’abord par voie percutanée.",
    ("HAS · Prise en charge médicale et chirurgicale de la diverticulite colique, recommandations 2017", "https://www.has-sante.fr"), saisie=unique("+Une péritonite stercorale", "Une première poussée simple", "Une diverticulose découverte par hasard", "Un abcès de 2 cm")))
C(Carte("v71-287-28", "287-03", "mecanismes", "Une paroi incomplète", "unique", 7,
    "Sigmoïde : comment nommer une hernie de la muqueuse sans musculeuse ?",
    ["Faux diverticule"],
    ["Points d’entrée des vaisseaux", "Pression élevée"],
    "Terme",
    "Le diverticule de Meckel, lui, a toutes les couches.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 287, diverticulose et diverticulite", "https://www.snfge.org"), saisie=unique("+Faux diverticule", "Vrai polype", "Duplication colique", "Volvulus partiel")))
C(Carte("v71-287-29", "287-06", "signes", "Un ventre de bois", "unique", 4,
    "Diverticulite perforée : que donne la palpation du ventre ?",
    ["Défense ou raideur généralisée"],
    ["Hypotension", "Air extradigestif"],
    "Signe",
    "Le stade Hinchey III ou IV impose la chirurgie.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 287, diverticulose et diverticulite", "https://www.snfge.org"), saisie=unique("+Défense ou raideur généralisée", "Masse pulsatile", "Ventre souple et ballonné", "Douleur limitée au flanc droit")))
C(Carte("v71-287-30", "287-06", "complications", "Un saignement tari", "unique", 4,
    "Hémorragie diverticulaire arrêtée seule : que dire de la suite ?",
    ["Elle peut récidiver"],
    ["Aspirine et AINS", "Environ un quart"],
    "Pronostic",
    "On réévalue l’intérêt des AINS et de l’aspirine.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 287, diverticulose et diverticulite", "https://www.snfge.org"), saisie=unique("+Elle peut récidiver", "Elle annonce un cancer", "Elle impose une colectomie", "Elle protège d’une autre")))
C(Carte("v71-287-31", "287-06", "prises-en-charge", "Une fuite au temps artériel", "unique", 5,
    "Rectorragie abondante, extravasation au scanner : quel geste ?",
    ["Embolisation radiologique"],
    ["Avant la chirurgie", "Cathéter sélectif"],
    "Geste",
    "La colectomie se discute en cas d’échec.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 287, diverticulose et diverticulite", "https://www.snfge.org"), saisie=unique("+Embolisation radiologique", "Anuscopie", "Drainage percutané", "Lavement froid")))
C(Carte("v71-287-32", "287-01", "signes", "Des poches silencieuses", "unique", 6,
    "Diverticules sigmoïdiens vus par hasard, aucun symptôme : quel nom ?",
    ["Une diverticulose"],
    ["Fréquente après 60 ans", "Aucun traitement"],
    "Nom",
    "La diverticulite suppose une inflammation.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 287, diverticulose et diverticulite", "https://www.snfge.org"), saisie=unique("+Une diverticulose", "Une diverticulite", "Une sigmoïdite", "Une polypose")))
