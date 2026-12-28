"""Item 314 · Tumeurs vésicales."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CFU = ("CFU · Référentiel d’urologie, item 314 Tumeurs vésicales", "https://www.urofrance.org")
AFU = ("AFU · Recommandations du CCAFU, tumeurs de la vessie (2024-2026) ; tableaux de maladies professionnelles 15 ter et 16 bis", "https://www.urofrance.org")

LOT = Lot(items=[314], theme={314: "uro"}, icone={314: "bladder"}, etiquette={314: "Tumeurs de vessie"})
C = LOT.cartes.append

C(Carte("tves-histologie", "314-01", "maladies", "Type histologique principal", "single", 1,
    "Principal type histologique des tumeurs de vessie ?",
    ["Carcinome urothélial"],
    ["90 %", "Revêtement"],
    "Épithélium",
    "Plus de 90 % des tumeurs de vessie sont des carcinomes urothéliaux (anciennement transitionnels). Autres types rares : carcinome épidermoïde (bilharziose, sondage chronique, lithiase), adénocarcinome (ouraque, extrophie). Distinction pronostique majeure : tumeurs n’infiltrant pas le muscle (TVNIM, ≈ 75 % : Ta, T1, CIS) et tumeurs infiltrant le muscle (TVIM, ≥ T2).",
    CFU, saisie=unique("+Carcinome urothélial", "Épidermoïde", "Adénocarcinome", "Sarcome")))
C(Carte("tves-epidemio", "314-02", "etiologies", "Facteurs de risque des tumeurs vésicales", "multi", 1,
    "Facteurs de risque des tumeurs de vessie ?",
    ["Tabac"],
    ["Expositions professionnelles", "Homme âgé"],
    "Tabac d’abord",
    "Épidémiologie : ≈ 13 000 nouveaux cas par an en France, homme (sex-ratio ≈ 4-5), âge moyen ≈ 70 ans. Facteurs de risque : tabac (premier facteur, risque × 3 à 4, ≈ 50 % des cas), expositions professionnelles (amines aromatiques, HAP), radiothérapie pelvienne, cyclophosphamide, bilharziose urinaire (carcinome épidermoïde), irritation chronique (sonde à demeure), pioglitazone discutée, acide aristolochique.",
    CFU, saisie=multiple("+Tabagisme", "+Amines aromatiques", "+Cyclophosphamide", "Alcool", "Hépatite B")))
C(Carte("tves-precancer", "314-03", "maladies", "Lésions précancéreuses", "single", 3,
    "Lésion plane de haut grade à haut risque de progression ?",
    ["Carcinome in situ (CIS)"],
    ["Plane", "Cytologie positive"],
    "CIS",
    "Le carcinome in situ (CIS) est une lésion plane, non infiltrante, de haut grade, souvent multifocale, d’aspect érythémateux ou invisible en cystoscopie, avec une cytologie urinaire positive (haut grade) ; il expose à une progression vers une tumeur infiltrante et justifie des instillations de BCG. La dysplasie urothéliale et la métaplasie malpighienne (épidermoïde, sur irritation chronique ou bilharziose) sont d’autres lésions précancéreuses.",
    CFU, saisie=unique("+Carcinome in situ (CIS)", "Papillome inversé", "Cystite glandulaire", "Endométriose vésicale")))
C(Carte("tves-professions", "314-04", "etiologies", "Expositions professionnelles", "multi", 2,
    "Professions exposant au cancer de vessie ?",
    ["Industrie des colorants"],
    ["Amines aromatiques", "Hydrocarbures"],
    "Maladie professionnelle",
    "Expositions professionnelles (≈ 5-10 % des cas, latence de 20 ans ou plus) : amines aromatiques (industrie des colorants, du caoutchouc, des pneumatiques, chimie, peintures, coiffeurs exposés aux teintures anciennes) et hydrocarbures aromatiques polycycliques (goudrons, brais de houille, cokeries, fonderies d’aluminium, ramoneurs). Reconnaissance en maladie professionnelle (régime général, tableaux 15 ter et 16 bis) : à rechercher systématiquement à l’interrogatoire, déclaration par le patient avec certificat médical initial.",
    AFU, saisie=multiple("+Industrie des colorants", "+Industrie du caoutchouc", "+Exposition aux goudrons", "Travail sur écran", "Boulangerie")))
C(Carte("tves-clinique", "314-05", "signes", "Révélation des tumeurs de vessie", "multi", 1,
    "Signes révélateurs d’une tumeur de vessie ?",
    ["Hématurie macroscopique totale"],
    ["Signes irritatifs", "Examen souvent normal"],
    "Hématurie",
    "Signe révélateur le plus fréquent : hématurie macroscopique, typiquement totale, indolore, intermittente (toute hématurie impose un bilan, même sous anticoagulant). Autres : signes irritatifs vésicaux (pollakiurie, impériosités, brûlures mictionnelles sans infection, évocateurs de CIS), infections urinaires récidivantes, rétention sur caillotage, douleur lombaire (obstruction urétérale), altération de l’état général dans les formes avancées. Examen clinique souvent normal ; toucher rectal ou vaginal : masse ou blindage pelvien dans les formes évoluées.",
    CFU, saisie=multiple("+Hématurie macroscopique totale", "+Pollakiurie et impériosités", "+Caillotage avec rétention", "Hématurie terminale", "Colique néphrétique fébrile")))
C(Carte("tves-rtuv", "314-06", "prises-en-charge", "Résection transurétrale de vessie", "multi", 2,
    "Rôles de la résection transurétrale de vessie ?",
    ["Diagnostic histologique"],
    ["Stade T", "Profondeur"],
    "RTUV",
    "La résection transurétrale de vessie (RTUV) est indiquée devant toute tumeur vue en cystoscopie ou en imagerie : elle est à la fois diagnostique (type, grade), pronostique (stade T : la présence de muscle dans les copeaux est indispensable pour affirmer ou exclure l’infiltration du détrusor) et thérapeutique pour les TVNIM (exérèse complète). Elle est suivie d’une instillation postopératoire précoce de chimiothérapie pour les TVNIM à faible ou moyen risque. Seconde résection si T1 ou si résection incomplète.",
    CFU, saisie=multiple("+Diagnostic histologique", "+Stadification avec muscle présent", "+Traitement des TVNIM", "Remplacée par la cytologie", "Réservée aux tumeurs infiltrantes")))
C(Carte("tves-strategie", "314-07", "biologie", "Cystoscopie et cytologie", "order", 3,
    "Ordonnez le bilan d’une hématurie macroscopique de l’homme fumeur.",
    ["ECBU (éliminer une infection)"],
    ["Cystoscopie", "Uroscanner"],
    "Bilan d’hématurie",
    "Devant une hématurie macroscopique : ECBU (infection), créatinine, puis cystoscopie (souple, sous anesthésie locale : examen de référence pour voir la tumeur) et cytologie urinaire (sensible pour les tumeurs de haut grade et le CIS, peu sensible pour le bas grade), uroscanner pour explorer la voie excrétrice supérieure (tumeur associée), puis RTUV pour le diagnostic histologique. L’échographie peut montrer une lésion mais ne l’exclut pas.",
    CFU, saisie=ordre("ECBU (éliminer une infection)", "Cystoscopie et cytologie urinaire", "Uroscanner", "Résection transurétrale")))
C(Carte("tves-cytologie", "314-07", "biologie", "Performance de la cytologie urinaire", "truefalse", 3,
    "Vrai ou faux sur la cytologie urinaire ?",
    ["Sensible pour le haut grade"],
    ["CIS", "Bas grade"],
    "Haut grade",
    "La cytologie urinaire est sensible pour les tumeurs de haut grade et le carcinome in situ (positive alors que la cystoscopie peut être normale), peu sensible pour les tumeurs de bas grade ; une cytologie négative n’exclut donc pas une tumeur. Elle est utile au diagnostic et au suivi (classification de Paris).",
    CFU, saisie=vrai_faux("V Elle est sensible pour les tumeurs de haut grade | Elle est sensible pour les tumeurs de bas grade", "V Elle peut révéler un CIS | Elle ne révèle pas de CIS", "F Une cytologie négative exclut une tumeur | Une cytologie négative n’exclut pas une tumeur", "F Elle remplace la cystoscopie | Elle ne remplace pas la cystoscopie")))
C(Carte("tves-imagerie", "314-08", "imagerie", "Imagerie des tumeurs vésicales", "match", 3,
    "Associez chaque examen à son indication.",
    ["Uroscanner → voie excrétrice supérieure"],
    ["Scanner TAP", "IRM multiparamétrique"],
    "Imagerie",
    "Uroscanner : bilan de toute tumeur de vessie (recherche d’une tumeur de la voie excrétrice supérieure, associée dans ≈ 5 % des cas, et extension locale). TVIM : scanner thoraco-abdomino-pelvien pour le bilan d’extension (ganglions, métastases pulmonaires, hépatiques, osseuses), TEP-scanner selon les cas, IRM vésicale multiparamétrique (score VI-RADS) pour évaluer l’infiltration musculaire. Scintigraphie osseuse si douleurs osseuses.",
    AFU, saisie=appariement(("Uroscanner", "Voie excrétrice supérieure"), ("Scanner thoraco-abdomino-pelvien", "Extension d’une TVIM"), ("IRM multiparamétrique", "Infiltration du muscle"), ("Scintigraphie osseuse", "Douleurs osseuses"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "tves-histologie": "lot-314-01",
    "tves-epidemio": "lot-314-02",
    "tves-precancer": "lot-314-03",
    "tves-professions": "lot-314-04",
    "tves-clinique": "lot-314-05",
    "tves-rtuv": "lot-314-06",
    "tves-strategie": "lot-314-07",
    "tves-imagerie": "lot-314-08"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 17) ---
C(Carte("tves-t-sig2", "314-05", "signes", "Examen d’une tumeur de vessie", "truefalse", 4,
    "Tumeur de vessie : vrai ou faux ?",
    ["Évaluer"],
    ["Toucher pelvien", "Bilan"],
    "Clinique",
    "Examen clinique souvent normal ; blindage pelvien dans les formes évoluées ; toute hématurie, même isolée et unique, impose un bilan (cytologie, uroscanner, cystoscopie).",
    AFU, saisie=vrai_faux("V Examen souvent normal | Examen anormal dès le début", "V Toute hématurie impose un bilan | Hématurie unique sans bilan", "V Blindage pelvien si forme évoluée | Blindage pelvien au stade débutant")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("tves-ov2-his1", "314-01", "maladies", "Tumeur de vessie : histologie probable", "unique", 2,
    "Fumeur, hématurie, tumeur vésicale en cystoscopie : histologie probable ?",
    ["Carcinome urothélial"],
    ["Tabac", "Épithélium"],
    "Histologie",
    "Plus de 90 % des tumeurs de vessie sont des carcinomes urothéliaux, favorisés par le tabac et les expositions professionnelles (amines aromatiques, hydrocarbures) ; le carcinome épidermoïde est rare (bilharziose, sondage au long cours, lithiase), l’adénocarcinome exceptionnel (ouraque).",
    AFU, saisie=unique("+Carcinome urothélial", "Carcinome épidermoïde", "Adénocarcinome", "Lymphome vésical")))
C(Carte("tves-i-his2", "314-01", "etiologies", "Carcinome épidermoïde de vessie", "multiple", 4,
    "Carcinome épidermoïde de vessie : facteurs favorisants ?",
    ["Bilharziose urinaire", "Sondage chronique", "Lithiase vésicale", "Infections urinaires chroniques"],
    ["Inflammation", "Métaplasie"],
    "Épidermoïde",
    "Le carcinome épidermoïde vésical complique une inflammation chronique avec métaplasie : bilharziose urinaire (Schistosoma haematobium), sondage chronique (vessie neurologique), lithiase, infections chroniques.",
    AFU, saisie=multiple("+Bilharziose urinaire", "+Sondage chronique", "+Lithiase vésicale", "+Infections urinaires chroniques", "Hypertension artérielle", "Polykystose rénale")))
C(Carte("tves-i-his3", "314-01", "maladies", "Tumeur de vessie : distinction pronostique", "match", 4,
    "Catégorie de tumeur de vessie et traitement : appariez.",
    ["Appariement"],
    ["Muscle", "Urologie"],
    "Pronostic",
    "TVNIM (Ta, T1, CIS) : résection endoscopique ± instillations (BCG, mitomycine). TVIM (≥ T2) : cystectomie totale (± chimiothérapie néoadjuvante) ou traitement trimodal.",
    AFU, saisie=appariement(("TVNIM", "Résection endoscopique"), ("TVIM", "Cystectomie totale"), ("Carcinome in situ", "Instillations de BCG"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("tves-l-rtu1", "314-06", "prises-en-charge", "Résection transurétrale de vessie", "truefalse", 3,
    "RTUV : vrai ou faux ?",
    ["Évaluer"],
    ["Vessie", "Copeaux"],
    "Principes",
    "La résection transurétrale de vessie est indiquée devant toute tumeur vue en cystoscopie : diagnostic histologique, stadification et exérèse complète. La présence de muscle dans les copeaux est indispensable pour exclure l’infiltration du détrusor. Elle est suivie d’une instillation postopératoire précoce de chimiothérapie pour les TVNIM à faible risque.",
    AFU, saisie=vrai_faux("V Muscle indispensable dans les copeaux | Muscle inutile dans les copeaux", "V Instillation précoce de chimiothérapie | Instillation précoce de BCG", "V Diagnostique et thérapeutique | Diagnostique seulement")))
C(Carte("tves-l-rtu2", "314-06", "prises-en-charge", "Muscle dans les copeaux", "unique", 3,
    "RTUV : pourquoi exiger du muscle dans les copeaux ?",
    ["Exclure l’infiltration du détrusor"],
    ["Vessie", "Stadification"],
    "Raison",
    "La présence de muscle (détrusor) dans les copeaux de résection est indispensable pour distinguer une tumeur n’infiltrant pas le muscle (TVNIM) d’une tumeur infiltrante (TVIM), dont la prise en charge diffère radicalement.",
    CFU, saisie=unique("+Exclure l’infiltration du détrusor", "Doser les récepteurs hormonaux de la tumeur vésicale", "Rechercher une infection", "Mesurer la taille de la vessie")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("tves-a-pro1", "314-04", "sante-publique", "Expositions et cancer de vessie", "multiple", 3,
    "Cancer de vessie : expositions professionnelles ?",
    ["Amines aromatiques", "HAP", "Teintures anciennes"],
    ["Métier", "Carcinogène"],
    "Expositions",
    "Amines aromatiques (colorants, caoutchouc), hydrocarbures aromatiques polycycliques (goudrons, brai), coiffeurs exposés aux teintures anciennes ; ≈ 5-10 % des cas ; à rechercher à l’interrogatoire ; reconnaissance en maladie professionnelle par déclaration du patient avec certificat médical initial.",
    AFU, saisie=multiple("+Amines aromatiques", "+HAP", "+Teintures anciennes", "Bruit", "Vibrations")))
C(Carte("tves-a-pro2", "314-04", "sante-publique", "Reconnaître un cancer de vessie professionnel", "unique", 3,
    "Cancer de vessie professionnel : qui déclare la maladie ?",
    ["Le patient"],
    ["Démarche", "Certificat"],
    "Déclaration",
    "La déclaration en maladie professionnelle est faite par le patient à sa caisse, avec un certificat médical initial rédigé par le médecin.",
    AFU, saisie=unique("+Le patient", "L’employeur", "Le médecin du travail", "L’anatomopathologiste")))
C(Carte("tves-a-ima1", "314-08", "imagerie", "Imagerie d’une tumeur de vessie", "match", 3,
    "Examen et rôle dans la tumeur de vessie : appariez.",
    ["Appariement"],
    ["Urothélium", "Extension"],
    "Imagerie",
    "Uroscanner : bilan de toute tumeur de vessie, voie excrétrice supérieure (tumeur associée dans ≈ 5 % des cas). IRM vésicale (score VI-RADS) : infiltration musculaire. Scanner thoracique : métastases pulmonaires, ganglions.",
    AFU, saisie=appariement(("Uroscanner", "Voie excrétrice supérieure"), ("IRM score VI-RADS", "Infiltration musculaire"), ("Scanner thoracique", "Métastases pulmonaires"))))
C(Carte("tves-a-epi1", "314-02", "sante-publique", "Épidémiologie vésicale", "truefalse", 3,
    "Cancer de vessie en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Incidence", "Tabac"],
    "Épidémiologie",
    "≈ 13 000 nouveaux cas par an, sex-ratio ≈ 4-5, âge moyen ≈ 70 ans ; tabac premier facteur (risque × 3 à 4), puis expositions professionnelles.",
    AFU, saisie=vrai_faux("V Tabac : risque × 3 à 4 | Tabac : risque × 1,1", "V Sex-ratio ≈ 4-5 hommes pour 1 femme | Sex-ratio ≈ 1 homme pour 4 femmes", "V Âge moyen ≈ 70 ans | Âge moyen ≈ 40 ans")))
C(Carte("tves-a-epi2", "314-02", "seuils", "Incidence vésicale", "unique", 3,
    "Cancer de vessie : nouveaux cas annuels en France ?",
    ["≈ 13 000"],
    ["Incidence", "France"],
    "Chiffre",
    "≈ 13 000 nouveaux cas par an en France, sex-ratio ≈ 4-5, âge moyen ≈ 70 ans.",
    AFU, saisie=unique("+≈ 13 000", "≈ 1 300", "≈ 130 000", "≈ 500")))
C(Carte("tves-a-cis1", "314-03", "maladies", "Carcinome in situ de vessie", "multiple", 4,
    "Carcinome in situ vésical : caractéristiques ?",
    ["Lésion plane", "Cytologie urinaire positive", "Haut grade"],
    ["Urothélium", "Précancéreux"],
    "CIS",
    "Le CIS est une lésion plane de haut grade, d’aspect érythémateux ou invisible en cystoscopie, avec une cytologie urinaire positive ; il expose à une progression vers une tumeur infiltrante.",
    AFU, saisie=multiple("+Lésion plane", "+Cytologie urinaire positive", "+Haut grade", "Lésion papillaire exophytique", "Bas grade")))
C(Carte("tves-a-cis2", "314-03", "maladies", "Évolution du CIS vésical", "unique", 4,
    "CIS de vessie non traité : risque principal ?",
    ["Tumeur infiltrante"],
    ["Évolution", "Muscle"],
    "Pronostic",
    "Le carcinome in situ, lésion plane de haut grade, expose à une progression vers une tumeur infiltrant le muscle.",
    AFU, saisie=unique("+Tumeur infiltrante", "Régression spontanée", "Lithiase vésicale", "Sténose urétrale")))
C(Carte("tves-a-str1", "314-07", "prises-en-charge", "Hématurie et tumeur de vessie", "order", 3,
    "Hématurie macroscopique suspecte : séquence d’examens ?",
    ["Cystoscopie et cytologie", "Uroscanner", "RTUV"],
    ["Urothélium", "Stratégie"],
    "Séquence",
    "Cystoscopie (examen de référence pour voir la tumeur) avec cytologie urinaire (positive parfois alors que la cystoscopie est normale, CIS), uroscanner pour la voie excrétrice supérieure, puis RTUV pour le diagnostic histologique. L’échographie peut montrer une lésion mais ne l’exclut pas.",
    AFU, saisie=ordre("Cystoscopie et cytologie", "Uroscanner", "RTUV")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("tves-y2-mp2", "314-04", "sante-publique", "Déclaration en maladie professionnelle", "unique", 2,
    "Maladie professionnelle : qui fait la déclaration ?",
    ["Le patient"],
    ["Travail", "Caisse"],
    "Déclarant",
    "La déclaration en maladie professionnelle est faite par le patient à sa caisse, avec un certificat médical initial rédigé par le médecin ; l’employeur est ensuite informé par la caisse.",
    CFU, saisie=unique("+Le patient", "Le médecin du travail", "L’employeur", "Le médecin traitant")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("tves-e3-pro1", "314-04", "sante-publique", "Cancer de vessie professionnel : délai", "unique", 3,
    "Cancer de vessie professionnel : délai entre exposition et cancer ?",
    ["20 à 30 ans"],
    ["Vessie", "Travail"],
    "Délai",
    "Cancer de la vessie : tabac (principal facteur), expositions professionnelles (amines aromatiques : colorants, caoutchouc, métallurgie ; HAP : goudrons, brais de houille), maladie professionnelle (tableaux 15 ter, 16 bis) déclarée par le patient ; latence de 20 à 30 ans ; cyclophosphamide, radiothérapie pelvienne, bilharziose (carcinome épidermoïde).",
    CFU, saisie=unique("+20 à 30 ans", "Moins de 6 mois", "1 à 2 ans", "Plus de 80 ans en moyenne")))
C(Carte("tves-e3-cis1", "314-03", "biologie", "CIS vésical : cytologie", "unique", 2,
    "Carcinome in situ vésical : examen urinaire évocateur ?",
    ["Cytologie urinaire positive"],
    ["Vessie", "Urines"],
    "Examen",
    "Lésions précancéreuses de vessie : carcinome in situ (CIS : lésion plane de haut grade, risque élevé de progression vers une tumeur infiltrante ; cystoscopie souvent peu contributive, cytologie urinaire positive dans plus de 90 % ; traitement par instillations de BCG), dysplasie ; facteurs : tabac, irritation chronique.",
    AFU, saisie=unique("+Cytologie urinaire positive", "ECBU positif", "Protéinurie de 24 heures", "Bandelette urinaire négative")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("tves-k3-pro1", "314-04", "sante-publique", "Tumeur de vessie : maladie professionnelle", "truefalse", 2,
    "Tumeur de vessie d’origine professionnelle : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vessie", "Travail"],
    "Reconnaissance",
    "Expositions : amines aromatiques (colorants, caoutchouc, coiffeurs exposés aux teintures anciennes) et hydrocarbures aromatiques polycycliques, latence de 20 à 30 ans ; reconnaissance en maladie professionnelle par déclaration du patient à sa caisse avec un certificat médical initial rédigé par le médecin ; l’employeur est ensuite informé par la caisse.",
    AFU, saisie=vrai_faux("V Déclaration par le patient à sa caisse | Déclaration par le médecin à l’employeur", "V Latence de 20 à 30 ans | Latence de 2 à 3 mois", "F Employeur prévenu par le médecin | Employeur informé par la caisse")))
C(Carte("tves-k3-cys1", "314-07", "imagerie", "Tumeur de vessie : cytologie et cystoscopie", "truefalse", 2,
    "Hématurie macroscopique et vessie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vessie", "Urine"],
    "Cystoscopie",
    "Devant une hématurie macroscopique : cystoscopie (examen de référence pour voir la tumeur), cytologie urinaire (positive dans le CIS alors que la cystoscopie peut être normale), uroscanner pour explorer la voie excrétrice supérieure, puis RTUV pour le diagnostic histologique ; l’échographie peut montrer une lésion mais ne l’exclut pas ; éliminer une infection avant.",
    AFU, saisie=vrai_faux("V Cystoscopie : examen de référence | Échographie : examen de référence", "V Cytologie utile pour le CIS | Cytologie inutile pour le CIS", "F Échographie normale : tumeur exclue | Échographie normale : tumeur non exclue")))
C(Carte("tves-k3-cis1", "314-03", "maladies", "Lésions précancéreuses de vessie", "truefalse", 2,
    "Lésions précancéreuses de vessie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vessie", "Muqueuse"],
    "CIS",
    "Le CIS (carcinome in situ) est une lésion plane de haut grade, d’aspect érythémateux ou invisible en cystoscopie, à risque élevé de progression vers une tumeur infiltrant le muscle ; il justifie des instillations de BCG ; la dysplasie urothéliale est aussi une lésion précancéreuse.",
    AFU, saisie=vrai_faux("V CIS de haut grade | CIS de bas grade", "V Instillations de BCG | Abstention et surveillance", "F CIS bien visible en cystoscopie | CIS parfois invisible en cystoscopie")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-314-01", "314-01", "etiologies", "Tumeur vésicale", "unique", 7,
    "Tumeur de vessie : quel métier expose le plus ?",
    ["Teinture et caoutchouc"],
    ["Amines aromatiques", "Maladie professionnelle"],
    "Étiologie",
    "Tabac : première cause.",
    ("AFU · Recommandations du CCAFU, tumeurs de la vessie (2024-2026) ; tableaux de maladies professionnelles 15 ter et 16 bis", "https://www.urofrance.org"), saisie=unique("+Teinture et caoutchouc", "Boulangerie", "Bâtiment et maçonnerie", "Pressage de vin")))
C(Carte("v70-314-02", "314-05", "signes", "Tumeurs de la vessie", "unique", 7,
    "Hématurie : à quelle fréquence révèle-t-elle une tumeur de vessie ?",
    ["Dans 80 % des cas"],
    ["Terminale ou totale, indolore", "Fumeur"],
    "Sémiologie",
    "Irritation : carcinome in situ.",
    ("CFU · Référentiel d’urologie, item 314 Tumeurs vésicales", "https://www.urofrance.org"), saisie=unique("+Dans 80 % des cas", "Dans 1 % des cas", "Jamais", "Dans 10 % des cas")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-314-03", "314-06", "prises-en-charge", "Tumeur vésicale", "unique", 7,
    "TVNIM de haut grade : quand refaire une résection ?",
    ["4 à 6 semaines"],
    ["Résidu fréquent", "Puis BCG"],
    "Délai",
    "Surveillance par cystoscopie.",
    ("CFU · Référentiel d’urologie, item 314 Tumeurs vésicales", "https://www.urofrance.org"), saisie=unique("+4 à 6 semaines", "24 heures", "1 an", "6 mois")))
C(Carte("v71-314-01", "314-07", "prises-en-charge", "Bilan d’une TVNIM", "unique", 7,
    "Tumeur de vessie à haut risque sans infiltration : quel traitement après la résection ?",
    ["Instillations de BCG"],
    ["Traitement local", "Au moins un an"],
    "Traitement",
    "BCG endovésical : traitement d’attaque de 6 semaines puis entretien d’au moins un an. Contre-indiqué si hématurie macroscopique ou infection.",
    ("CFU · Référentiel d’urologie, item 314 Tumeurs vésicales", "https://www.urofrance.org"), saisie=unique("+Instillations de BCG", "Radiothérapie externe", "Hormonothérapie", "Antibiotique prolongé")))
C(Carte("v71-314-02", "314-02", "medicaments", "Tabac et vessie", "unique", 4,
    "Cancer de vessie : quelle part des cas est liée au tabac ?",
    ["Environ la moitié"],
    ["Premier facteur de risque", "Arrêt utile"],
    "Proportion",
    "Le tabac explique environ 50 % des cas. L’arrêt réduit aussi le risque de récidive après traitement.",
    ("AFU · Recommandations du CCAFU, tumeurs de la vessie (2024-2026) ; tableaux de maladies professionnelles 15 ter et 16 bis", "https://www.urofrance.org"), saisie=unique("+Environ la moitié", "Moins de 5 %", "Presque 100 %", "Environ 10 %")))
C(Carte("v71-314-03", "314-06", "medicaments", "Instillation précoce", "unique", 8,
    "Après résection d’une petite tumeur vésicale à faible risque : que peut-on instiller aussitôt ?",
    ["Mitomycine C"],
    ["Dans les 24 heures", "Récidive"],
    "Traitement",
    "Une instillation unique précoce de chimiothérapie réduit les récidives. Elle est contre-indiquée en cas de perforation vésicale.",
    ("CFU · Référentiel d’urologie, item 314 Tumeurs vésicales", "https://www.urofrance.org"), saisie=unique("+Mitomycine C", "BCG", "Vancomycine", "Cortisone")))
C(Carte("v71-314-04", "314-08", "medicaments", "Tumeur infiltrante", "unique", 7,
    "Tumeur de vessie infiltrant le muscle, sans métastase : que faire avant la cystectomie ?",
    ["Chimiothérapie à base de cisplatine"],
    ["Fonction rénale", "Néoadjuvant"],
    "Séquence",
    "Chimiothérapie néoadjuvante par cisplatine si la clairance le permet, puis cystectomie avec curage.",
    ("AFU · Recommandations du CCAFU, tumeurs de la vessie (2024-2026) ; tableaux de maladies professionnelles 15 ter et 16 bis", "https://www.urofrance.org"), saisie=unique("+Chimiothérapie à base de cisplatine", "Instillations hebdomadaires de BCG", "Hormonothérapie de blocage androgénique", "Irradiation prophylactique du foie")))
C(Carte("v71-314-05", "314-01", "sante-publique", "Couleurs et vessie", "unique", 3,
    "Hématurie d’un ouvrier exposé aux amines aromatiques : quel secteur d’activité ?",
    ["Teinture et caoutchouc"],
    ["Tableau 15 ter", "Délai de plusieurs décennies"],
    "Secteur",
    "La reconnaissance en maladie professionnelle est possible.",
    ("AFU · Recommandations du CCAFU, tumeurs de la vessie (2024-2026) ; tableaux de maladies professionnelles 15 ter et 16 bis", "https://www.urofrance.org"), saisie=unique("+Teinture et caoutchouc", "Boulangerie et meunerie", "Élevage bovin", "Menuiserie et ébénisterie")))
C(Carte("v71-314-06", "314-02", "sante-publique", "Un cas sur deux", "unique", 2,
    "Tumeurs de vessie : si personne ne fumait, quelle part disparaîtrait ?",
    ["Environ la moitié"],
    ["Amines aromatiques aussi", "Premier facteur de risque"],
    "Part",
    "Les amines aromatiques viennent ensuite.",
    ("AFU · Recommandations du CCAFU, tumeurs de la vessie (2024-2026) ; tableaux de maladies professionnelles 15 ter et 16 bis", "https://www.urofrance.org"), saisie=unique("+Environ la moitié", "Environ un dixième", "Presque la totalité", "Environ un vingtième")))
C(Carte("v71-314-07", "314-04", "etiologies", "Une dette contractée à l’atelier", "unique", 3,
    "Tumeur urothéliale d’un ancien teinturier : combien d’années après l’exposition ?",
    ["20 à 30 ans"],
    ["Amines aromatiques", "Interroger toute la carrière"],
    "Délai",
    "Une déclaration en maladie professionnelle reste possible.",
    ("AFU · Recommandations du CCAFU, tumeurs de la vessie (2024-2026) ; tableaux de maladies professionnelles 15 ter et 16 bis", "https://www.urofrance.org"), saisie=unique("+20 à 30 ans", "1 à 2 ans", "3 à 5 ans", "60 à 70 ans")))
C(Carte("v71-314-08", "314-05", "signes", "Le premier signe", "unique", 7,
    "Cancers vésicaux : quelle part se révèle par du sang dans les urines ?",
    ["Dans 80 % des cas"],
    ["Macroscopique, terminale", "Indolore"],
    "Fréquence",
    "Toute hématurie du fumeur fait explorer la vessie.",
    ("CFU · Référentiel d’urologie, item 314 Tumeurs vésicales", "https://www.urofrance.org"), saisie=unique("+Dans 80 % des cas", "Dans 5 % des cas", "Dans 20 % des cas", "Dans 40 % des cas")))
