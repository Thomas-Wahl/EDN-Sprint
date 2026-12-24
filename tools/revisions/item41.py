"""Item 41 · Endométriose."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

HAS = ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr")
CNGOF = ("CNGOF · Référentiel de gynécologie-obstétrique, item 41 Endométriose", "https://www.cngof.fr")

LOT = Lot(items=[41], theme={41: "gyn"}, icone={41: "uterus"}, etiquette={41: "Endométriose"})
C = LOT.cartes.append

C(Carte("endm-definitions", "41-01", "maladies", "Endométriose, adénomyose, dysménorrhée", "match", 1,
    "Endométriose et adénomyose : associez chaque terme à sa définition.",
    ["Adénomyose → endomètre dans le myomètre"],
    ["Ectopique", "Myomètre"],
    "Localisation",
    "Endométriose : présence de tissu endométrial (glandes et stroma) en dehors de la cavité utérine, responsable de symptômes (la seule présence de lésions sans symptôme n’est pas une maladie). Adénomyose : présence de glandes endométriales dans le myomètre (endométriose interne). Dysménorrhée : douleur pelvienne cyclique rythmée par les règles ; primaire (dès les premiers cycles, sans lésion) ou secondaire (apparition ou aggravation tardive, faire rechercher une endométriose).",
    HAS, saisie=appariement(("Endométriose", "Endomètre hors de l’utérus"), ("Adénomyose", "Endomètre dans le myomètre"), ("Dysménorrhée", "Douleur rythmée par les règles"))))
C(Carte("endm-epidemio", "41-02", "sante-publique", "Épidémiologie de l’endométriose", "slider", 2,
    "Prévalence approximative de l’endométriose chez les femmes en âge de procréer ?",
    ["10 %"],
    ["Femmes en âge de procréer", "Infertilité"],
    "Affection gynécologique fréquente",
    "L’endométriose touche environ 10 % des femmes en âge de procréer (1,5 à 2,5 millions en France) et 20 à 50 % des femmes infertiles. Délai diagnostique moyen d’environ 7 ans. Maladie hormono-dépendante, de la puberté à la ménopause. L’adénomyose est plus fréquente chez la multipare de plus de 40 ans, souvent associée à l’endométriose.",
    HAS, saisie=curseur("Prévalence", 10, 0, 50, 5, "%")))
C(Carte("endm-physiopatho", "41-03", "mecanismes", "Physiopathologie de l’endométriose", "single", 2,
    "Théorie physiopathologique principale de l’endométriose ?",
    ["Reflux menstruel tubaire (implantation)"],
    ["Sampson", "Œstrogènes"],
    "Menstruation rétrograde",
    "Théorie principale de l’implantation (Sampson) : reflux rétrograde de cellules endométriales par les trompes lors des règles, qui s’implantent sur le péritoine. Facteurs favorisants : ménarche précoce, cycles courts, règles abondantes, obstacle à l’écoulement. Les lésions sont hormono-dépendantes (œstrogènes), saignent à chaque cycle, entraînent inflammation, fibrose et adhérences. Autres théories : métaplasie cœlomique, dissémination lymphatique ou vasculaire.",
    CNGOF, saisie=unique("+Reflux menstruel tubaire", "Infection pelvienne ascendante", "Carence en œstrogènes", "Anomalie chromosomique acquise des cellules")))
C(Carte("endm-diagnostic", "41-04", "signes", "Diagnostic clinique de l’endométriose", "multi", 1,
    "Symptômes évocateurs d’endométriose ?",
    ["Dysménorrhée intense"],
    ["Douleurs pendant les rapports", "Rythmées par les règles"],
    "Douleurs cycliques",
    "Symptômes évocateurs : dysménorrhée intense (absentéisme, résistance aux antalgiques), dyspareunie profonde, douleurs pelviennes chroniques, signes digestifs (dyschésie, rectorragies) ou urinaires (dysurie, hématurie) cataméniaux, infertilité, douleur scapulaire droite cataméniale (endométriose diaphragmatique). Examen : nodule du cul-de-sac vaginal postérieur ou des ligaments utéro-sacrés, utérus rétroversé fixé, masse annexielle (endométriome). Examen normal n’élimine pas le diagnostic.",
    HAS, saisie=multiple("+Dysménorrhée intense", "+Dyspareunie profonde", "+Dyschésie cataméniale", "+Infertilité", "Leucorrhées purulentes", "Prurit vulvaire")))
C(Carte("endm-consequences", "41-05", "complications", "Conséquences de l’endométriose", "truefalse", 2,
    "Vrai ou faux sur les conséquences de l’endométriose ?",
    ["Infertilité possible"],
    ["Adhérences", "Douleur chronique"],
    "Infertilité",
    "Conséquences : douleurs pelviennes chroniques avec retentissement sur la qualité de vie, la sexualité et le travail ; infertilité (adhérences, obstruction tubaire, altération de la réserve ovarienne par les endométriomes et leur chirurgie, inflammation) ; atteintes d’organes (sténose digestive, urétérale avec hydronéphrose silencieuse et risque de rein muet). L’endométriose n’est pas une maladie précancéreuse : léger sur-risque de certains cancers de l’ovaire (endométrioïde, à cellules claires), sans dépistage recommandé.",
    HAS, saisie=vrai_faux("V Elle peut entraîner une infertilité | Elle ne modifie pas la fertilité", "V Une atteinte urétérale peut détruire un rein sans douleur | Une atteinte urétérale est douloureuse par nature", "F C’est une lésion précancéreuse imposant un dépistage | Elle ne justifie pas de dépistage du cancer", "F Elle disparaît après la première grossesse | Elle peut persister après une grossesse")))
C(Carte("endm-imagerie", "41-06", "imagerie", "Imagerie de l’endométriose", "order", 2,
    "Ordonnez la stratégie d’imagerie devant une suspicion d’endométriose.",
    ["Échographie pelvienne endovaginale d’abord"],
    ["Première intention", "Cartographie"],
    "Échographie",
    "Première intention : examen clinique et échographie pelvienne (endovaginale si possible). Deuxième intention : échographie par un opérateur référent ou IRM pelvienne, pour une cartographie des lésions (endométriose profonde, endométriome) et rechercher des atteintes d’organes (écho-endoscopie rectale, uro-TDM, coloscanner selon le cas). Objectif : bilan avant décision thérapeutique, surtout chirurgicale. La cœlioscopie n’est plus nécessaire au diagnostic si l’imagerie est concluante (HAS 2017).",
    HAS, saisie=ordre("Examen clinique", "Échographie pelvienne endovaginale", "IRM pelvienne ou échographie experte", "Examens d’organes selon la localisation")))
C(Carte("endm-traitement", "41-07", "prises-en-charge", "Stratégie thérapeutique", "multi", 2,
    "Traitements hormonaux de première intention d’une endométriose douloureuse ?",
    ["Contraception œstroprogestative ou DIU-LNG"],
    ["Première intention", "Projet de grossesse"],
    "Hormonothérapie",
    "Stratégie selon les symptômes et le projet de grossesse ; pas de traitement d’une endométriose asymptomatique. Endométriose douloureuse : antalgiques (AINS) et hormonothérapie de première intention, contraception œstroprogestative (en continu possible) ou DIU au lévonorgestrel 52 mg ; deuxième intention : désogestrel, diénogest, agonistes de la GnRH avec add-back thérapie. Chirurgie (cœlioscopique, si possible en un temps) en cas d’échec, d’atteinte d’organe ou d’infertilité, après décision en RCP. Infertilité : AMP selon le bilan.",
    HAS, saisie=multiple("+Contraception œstroprogestative", "+DIU au lévonorgestrel", "Agoniste de la GnRH sans add-back", "Chirurgie", "Traitement de l’endométriose asymptomatique")))
C(Carte("endm-ancien", "41-04", "methodologie", "Diagnostic de l’endométriose : avant et après 2017", "sort", 3,
    "Ancienne règle ou règle actuelle (HAS 2017) ?",
    ["Cœlioscopie diagnostique obligatoire : ancienne"],
    ["Cœlioscopie", "Imagerie"],
    "HAS 2017",
    "Avant 2017, le diagnostic de certitude reposait sur la cœlioscopie avec histologie. Depuis les recommandations HAS-CNGOF 2017, le diagnostic est non invasif, sur la clinique et l’imagerie (échographie, IRM) ; un traitement hormonal peut être débuté sans confirmation chirurgicale, et la cœlioscopie diagnostique n’est indiquée qu’en cas de doute persistant chez une patiente symptomatique. Les référentiels plus anciens et certains manuels gardent l’ancienne formulation : retenir la règle actuelle.",
    HAS, saisie=tri("Ancienne", "Actuelle", a=["Cœlioscopie obligatoire avant traitement", "Histologie indispensable au diagnostic"], b=["Diagnostic sur clinique et imagerie", "Hormonothérapie sans preuve chirurgicale"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "endm-definitions": "edn-041-01-v54",
    "endm-physiopatho": "edn-041-03-v58",
    "endm-epidemio": "lot-041-02",
    "endm-diagnostic": "lot-041-04",
    "endm-consequences": "lot-041-05",
    "endm-imagerie": "lot-041-06",
    "endm-traitement": "lot-041-07"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("endm-w-csq", "41-05", "complications", "Conséquences de l’endométriose", "single", 6,
    "Endométriose : conséquence reproductive fréquente ?",
    ["Infertilité"],
    ["Fécondité", "Trompes", "Réserve ovarienne"],
    "Procréation",
    "Conséquences : douleurs chroniques (dysménorrhée, dyspareunie profonde, douleurs pelviennes), infertilité (30-50 % des femmes infertiles), retentissement sur la qualité de vie ; rares atteintes urinaires ou digestives obstructives.",
    CNGOF, saisie=unique("+Infertilité", "Ménopause précoce", "Cancer du col", "Grossesse gémellaire plus fréquente")))
C(Carte("endm-w-adeno", "41-01", "maladies", "Définition de l’adénomyose", "single", 6,
    "Adénomyose : localisation des glandes endométriales ectopiques ?",
    ["Dans le myomètre"],
    ["Utérus", "Muscle utérin", "Ménorragies"],
    "Paroi utérine",
    "Endométriose : tissu endométrial hors de l’utérus. Adénomyose : glandes et stroma endométriaux dans le myomètre (utérus augmenté, ménorragies, dysménorrhée). Dysménorrhée : douleurs menstruelles.",
    CNGOF, saisie=unique("+Dans le myomètre", "Dans l’ovaire", "Dans le péritoine", "Dans la cloison recto-vaginale profonde")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("endm-u-dg1", "041-04", "imagerie", "Diagnostic de l’endométriose", "truefalse", 5,
    "Diagnostic de l’endométriose (HAS-CNGOF 2017) : vrai ou faux ?",
    ["Imagerie d’abord, cœlioscopie si doute"],
    ["Échographie", "IRM", "Clinique"],
    "Démarche",
    "Depuis les recommandations HAS-CNGOF 2017, le diagnostic repose sur la clinique et l’imagerie (échographie endovaginale, IRM pelvienne) ; la cœlioscopie diagnostique n’est indiquée qu’en cas de doute persistant chez une patiente symptomatique ; un examen normal n’élimine pas le diagnostic.",
    HAS, saisie=vrai_faux("V La cœlioscopie n’est indiquée qu’en cas de doute persistant | La cœlioscopie est indispensable pour poser le diagnostic",
                          "V Un examen clinique normal n’élimine pas le diagnostic | Un examen clinique normal élimine le diagnostic",
                          "V L’IRM pelvienne fait partie du bilan | L’IRM pelvienne est contre-indiquée")))
C(Carte("endm-u-dg2", "041-04", "signes", "Endométriose thoracique", "single", 6,
    "Douleur scapulaire droite et pneumothorax récidivant pendant les règles : diagnostic ?",
    ["Endométriose thoracique"],
    ["Cataménial", "Diaphragme", "Cycle"],
    "Forme extra-pelvienne",
    "Une douleur scapulaire droite cataméniale ou un pneumothorax cataménial évoquent une endométriose diaphragmatique ou thoracique.",
    CNGOF, saisie=unique("+Endométriose thoracique", "Embolie pulmonaire", "Cholécystite aiguë lithiasique", "Péricardite virale")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("endm-f-csq1", "041-05", "complications", "Endométriome : réserve", "single", 6,
    "Endométriome ovarien : conséquence sur la fertilité ?",
    ["Altération de la réserve ovarienne"],
    ["Ovaire", "Chirurgie"],
    "Conséquence",
    "Conséquences de l’endométriose : douleurs pelviennes chroniques avec retentissement sur la qualité de vie, infertilité, altération de la réserve ovarienne par les endométriomes (et leur chirurgie), atteintes digestives et urinaires, léger sur-risque de certains cancers de l’ovaire.",
    CNGOF, saisie=unique("+Altération de la réserve ovarienne", "Ménopause précoce", "Hyperstimulation ovarienne", "Grossesse extra-utérine")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("endo-m-def1", "041-01", "maladies", "Endométriose et adénomyose", "match", 5,
    "Endométriose et dysménorrhée : associer terme et définition",
    ["Associer"],
    ["Endomètre", "Glandes"],
    "Définitions",
    "Endométriose : présence de tissu endométrial en dehors de la cavité utérine, responsable de symptômes (la seule présence de lésions sans symptôme n’est pas une maladie). Adénomyose : endomètre dans le myomètre. Dysménorrhée primaire : dès les premiers cycles ; secondaire : aggravation tardive, à explorer.",
    HAS, saisie=appariement(("Endométriose", "Hors de l’utérus"), ("Adénomyose", "Dans le myomètre"), ("Dysménorrhée primaire", "Dès les premiers cycles"), ("Dysménorrhée secondaire", "Aggravation tardive"))))
C(Carte("endo-m-def2", "041-01", "maladies", "Endométriose asymptomatique", "single", 5,
    "Lésions d’endométriose découvertes sans symptôme : conduite ?",
    ["Pas de traitement"],
    ["Fortuite", "Maladie"],
    "Conduite",
    "La seule présence de lésions sans symptôme n’est pas une maladie : pas de traitement ni de surveillance systématique.",
    HAS, saisie=unique("+Pas de traitement", "Traitement chirurgical d’emblée", "Agoniste de la GnRH", "Progestatif 6 mois")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("endm-r-str1", "041-07", "prises-en-charge", "Endométriose : stratégie", "truefalse", 5,
    "Traitement de l’endométriose : vrai ou faux ?",
    ["Évaluer"],
    ["Symptômes", "Grossesse"],
    "Stratégie",
    "Stratégie selon les symptômes et le projet de grossesse : pas de traitement d’une endométriose asymptomatique ; endométriose douloureuse : AINS et hormonothérapie de première intention (contraception estroprogestative ou progestatif, DIU au lévonorgestrel), en deuxième ligne agonistes de la GnRH avec add-back thérapie ; chirurgie si échec ou désir de grossesse avec infertilité.",
    HAS, saisie=vrai_faux("V Forme asymptomatique : pas de traitement | Forme asymptomatique : traitement hormonal", "V Agoniste de la GnRH avec add-back | Agoniste de la GnRH sans add-back au long cours", "V Hormonothérapie en première intention | Chirurgie en première intention")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("endm-t-img1", "041-06", "imagerie", "Imagerie de l’endométriose", "truefalse", 4,
    "Imagerie de l’endométriose : vrai ou faux ?",
    ["Évaluer"],
    ["Cœlioscopie", "Opérateur"],
    "Diagnostic",
    "Première intention : échographie pelvienne endovaginale (opérateur référent) ; IRM pelvienne en 2e intention ou bilan avant décision thérapeutique ; écho-endoscopie rectale ou coloscanner si atteinte digestive ; la cœlioscopie n’est plus nécessaire au diagnostic si l’imagerie est concluante.",
    HAS, saisie=vrai_faux("V Échographie endovaginale en 1re intention | Scanner en 1re intention", "V Cœlioscopie inutile si imagerie concluante | Cœlioscopie diagnostique requise", "V IRM pelvienne avant chirurgie | IRM pelvienne sans intérêt")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("endm-o-epi1", "041-02", "sante-publique", "Épidémiologie de l’endométriose", "truefalse", 3,
    "Endométriose : vrai ou faux ?",
    ["Évaluer"],
    ["Retard diagnostique", "Infertilité"],
    "Épidémiologie",
    "Endométriose : ≈ 10 % des femmes en âge de procréer (1,5 à 2,5 millions en France), 20 à 50 % des femmes infertiles, retard diagnostique moyen ≈ 7 ans. Adénomyose : plutôt multipare de plus de 40 ans.",
    HAS, saisie=vrai_faux("V Retard diagnostique ≈ 7 ans | Retard diagnostique ≈ 7 mois", "V Fréquente chez les femmes infertiles | Rare chez les femmes infertiles", "V Adénomyose plutôt après 40 ans | Adénomyose plutôt avant 20 ans")))
C(Carte("endm-o-epi2", "041-02", "seuils", "Endométriose et infertilité", "unique", 3,
    "Part des femmes infertiles atteintes d’endométriose ?",
    ["20 à 50 %"],
    ["Fertilité", "Prévalence"],
    "Prévalence",
    "L’endométriose touche ≈ 10 % des femmes en âge de procréer et 20 à 50 % des femmes infertiles ; 30 à 40 % des femmes atteintes ont une infertilité.",
    CNGOF, saisie=unique("+20 à 50 %", "Moins de 2 %", "≈ 5 %", "Plus de 90 %")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("endm-l-phy1", "041-03", "mecanismes", "Endométriose : physiopathologie", "truefalse", 3,
    "Endométriose : mécanisme, vrai ou faux ?",
    ["Évaluer"],
    ["Sampson", "Implantation"],
    "Physiopathologie",
    "Théorie principale (Sampson) : reflux rétrograde de cellules endométriales par les trompes lors des règles, puis implantation sur le péritoine. Les lésions sont hormono-dépendantes (régressent à la ménopause et sous blocage ovarien). Facteurs favorisants : ménarche précoce, cycles courts, règles abondantes, obstacle à l’écoulement.",
    HAS, saisie=vrai_faux("V Reflux rétrograde tubaire | Diffusion lymphatique d’emblée", "V Lésions hormono-dépendantes | Lésions insensibles aux hormones", "V Régresse à la ménopause | S’aggrave après la ménopause")))
C(Carte("endm-l-phy2", "041-03", "etiologies", "Endométriose : facteurs favorisants", "multiple", 3,
    "Endométriose : facteurs favorisants ?",
    ["Ménarche précoce", "Cycles courts", "Règles abondantes"],
    ["Menstruations", "Exposition"],
    "Facteurs",
    "Facteurs favorisants (exposition accrue au reflux menstruel) : ménarche précoce, cycles courts, règles abondantes et longues, obstacle à l’écoulement menstruel ; la multiparité et la contraception estroprogestative seraient plutôt protectrices.",
    CNGOF, saisie=multiple("+Ménarche précoce", "+Cycles courts", "+Règles abondantes", "Multiparité", "Ménopause précoce")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("endm-r2-csq1", "041-05", "complications", "Conséquences de l’endométriose", "multiple", 3,
    "Endométriose : conséquences possibles ?",
    ["Infertilité", "Douleurs pelviennes chroniques", "Hydronéphrose silencieuse", "Sur-risque léger de cancer de l’ovaire"],
    ["Endomètre", "Retentissement"],
    "Conséquences",
    "Douleurs pelviennes chroniques avec retentissement sur la qualité de vie, infertilité (endométriose chez 30-50 % des femmes infertiles), atteinte urétérale avec hydronéphrose silencieuse, atteinte digestive, léger sur-risque de certains cancers de l’ovaire (endométrioïde, à cellules claires).",
    HAS, saisie=multiple("+Infertilité", "+Douleurs pelviennes chroniques", "+Hydronéphrose silencieuse", "+Sur-risque léger de cancer de l’ovaire", "Ménopause précoce habituelle", "Cancer du col")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("endm-s2-dgn1", "041-04", "signes", "Endométriose : diagnostic clinique", "multiple", 3,
    "Signes évocateurs d’endométriose ?",
    ["Dysménorrhée intense", "Dyspareunie profonde", "Nodule du cul-de-sac vaginal postérieur", "Douleur scapulaire droite cataméniale"],
    ["Pelvis", "Règles"],
    "Clinique",
    "Endométriose : dysménorrhée intense, dyspareunie profonde, douleurs pelviennes chroniques, signes digestifs ou urinaires cataméniaux, infertilité ; examen : nodule du cul-de-sac vaginal postérieur, utérus rétroversé fixé. Douleur scapulaire droite ou pneumothorax cataméniaux évoquent une endométriose diaphragmatique. Échographie endovaginale et IRM en première intention (HAS-CNGOF 2017).",
    HAS, saisie=multiple("+Dysménorrhée intense", "+Dyspareunie profonde", "+Nodule du cul-de-sac vaginal postérieur", "+Douleur scapulaire droite cataméniale", "Leucorrhées malodorantes", "Galactorrhée")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("endm-c3-cons1", "041-05", "complications", "Endométriose : conséquences", "multiple", 2,
    "Endométriose : complications possibles ?",
    ["Sténose digestive", "Urétéro-hydronéphrose", "Cancer ovarien à cellules claires"],
    ["Endométriose", "Pelvis"],
    "Conséquences",
    "Conséquences de l’endométriose : douleurs, dyspareunie profonde, infertilité (endométriose chez 30-50 % des femmes infertiles), obstruction tubaire, endométriome (réserve ovarienne), atteintes urinaires (urétéro-hydronéphrose) et digestives obstructives (sténose digestive) ; rare transformation en cancer de l’ovaire (endométrioïde ou à cellules claires).",
    HAS, saisie=multiple("+Sténose digestive", "+Urétéro-hydronéphrose", "+Cancer ovarien à cellules claires", "Cancer du col utérin", "Ostéoporose")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-041-01", "041-04", "signes", "Endométriose", "unique", 5,
    "Hématurie et brûlures urinaires à chaque règle, ECBU stérile : quelle atteinte ?",
    ["Endométriose vésicale"],
    ["Rythme cataménial", "Infertilité associée"],
    "Sémiologie",
    "Des signes urinaires cycliques à urines stériles orientent vers un nodule de la vessie.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Endométriose vésicale", "Cystite interstitielle", "Tumeur de vessie", "Colique néphrétique")))
C(Carte("v70-041-02", "041-05", "complications", "Endométriose", "unique", 7,
    "Cancer de l’ovaire favorisé par l’endométriose : quel type histologique ?",
    ["À cellules claires"],
    ["Risque absolu faible", "Endométriome ancien"],
    "Complication",
    "Les carcinomes à cellules claires et endométrioïdes sont liés à l’endométriose.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+À cellules claires", "Séreux de haut grade", "Germinal", "Mucineux")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-041-03", "041-01", "signes", "Endométriose", "unique", 7,
    "Endométriose : où se situe la localisation profonde la plus fréquente ?",
    ["Ligaments utérosacrés"],
    ["Dyspareunie profonde", "Toucher vaginal"],
    "Anatomie",
    "L’ovaire donne l’endométriome.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Ligaments utérosacrés", "Trompe droite", "Diaphragme", "Foie")))
C(Carte("v70-041-04", "041-07", "medicaments", "Endométriose", "unique", 7,
    "Endométriose traitée par agoniste de la GnRH : que faut-il ajouter ?",
    ["Une hormonothérapie d’appoint"],
    ["Protéger l’os", "Bouffées de chaleur"],
    "Repère",
    "Durée limitée : souvent 12 mois au plus.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Une hormonothérapie d’appoint", "Un antibiotique", "Un bisphosphonate", "Un anticoagulant")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-041-05", "041-01", "signes", "Endométriose", "unique", 7,
    "Endométriose : quels trois types de lésion ?",
    ["Superficielle, ovarienne, profonde"],
    ["Péritoine, ovaire, sous-péritoine", "IRM"],
    "Sémiologie",
    "Profonde : > 5 mm sous le péritoine.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Superficielle, ovarienne, profonde", "Bénigne, limite, maligne", "Aiguë, subaiguë, chronique", "Primaire, secondaire, tertiaire")))
C(Carte("v70-041-06", "041-01", "signes", "Endométriose", "unique", 7,
    "Kyste ovarien « chocolat », en verre dépoli à l’échographie : quel nom ?",
    ["Endométriome"],
    ["Hypersignal T1", "Douleurs cycliques"],
    "Sémiologie",
    "Hypersignal T1 persistant après saturation.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Endométriome", "Cystadénome", "Kyste lutéal", "Tératome")))
C(Carte("v70-041-07", "041-04", "imagerie", "Endométriose", "unique", 7,
    "Endométriose profonde : quelle échographie de première intention ?",
    ["Endovaginale"],
    ["Opérateur formé", "Après l’examen clinique"],
    "Imagerie",
    "Puis IRM si besoin.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Endovaginale", "Rénale isolée", "Mammaire", "Sus-pubienne seule")))
C(Carte("v70-041-08", "041-04", "signes", "Endométriose", "unique", 7,
    "Endométriome à l’échographie : quel aspect du contenu ?",
    ["Verre dépoli"],
    ["Kyste homogène, paroi lisse", "Couleur chocolat au bloc"],
    "Sémiologie",
    "Souvent associé à des lésions profondes.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Verre dépoli", "Anéchogène pur", "Graisse et cheveux", "Végétations")))
C(Carte("v70-041-09", "041-04", "sante-publique", "Endométriose", "unique", 7,
    "Endométriose : quel délai diagnostique moyen ?",
    ["≈ 7 ans"],
    ["Banalisation des règles douloureuses", "Interroger les adolescentes"],
    "Santé publique",
    "Questions lors des consultations de contraception.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+≈ 7 ans", "≈ 6 mois", "≈ 1 mois", "≈ 25 ans")))
C(Carte("v70-041-10", "041-05", "complications", "Endométriose", "unique", 7,
    "Endométriose urétérale : quel danger silencieux ?",
    ["Destruction rénale"],
    ["Obstacle sans douleur", "Échographie des reins"],
    "Complication",
    "Hydronéphrose à dépister.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Destruction rénale", "Insuffisance hépatique", "Cécité", "Thrombose")))
C(Carte("v70-041-11", "041-05", "sante-publique", "Endométriose", "unique", 7,
    "Endométriose : quelle conséquence scolaire ou professionnelle ?",
    ["Absentéisme"],
    ["Chaque mois", "Qualité de vie"],
    "Santé publique",
    "Aménagements possibles, ALD 31.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Absentéisme", "Hyperactivité", "Dyslexie", "Phobie des nombres")))
C(Carte("v70-041-12", "041-05", "complications", "Endométriose", "unique", 7,
    "Endométriose et rapport sexuel : quelle plainte ?",
    ["Dyspareunie profonde"],
    ["Cul-de-sac postérieur", "Position-dépendante"],
    "Complication",
    "Réduire l’impact sur le couple.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Dyspareunie profonde", "Vaginisme primaire", "Anorgasmie de naissance", "Prurit")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-041-13", "041-06", "imagerie", "Endométriose", "unique", 7,
    "IRM : kystes en hypersignal T1 après saturation de la graisse, quel diagnostic ?",
    ["Endométriome"],
    ["Contenu hématique", "Shading en T2"],
    "Imagerie",
    "Tératome : signal supprimé.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Endométriome", "Tératome", "Kyste fonctionnel", "Cystadénome séreux")))
C(Carte("v70-041-14", "041-07", "medicaments", "Endométriose", "unique", 7,
    "Endométriose douloureuse : quelle contraception en première intention ?",
    ["Pilule œstroprogestative ou SIU hormonal"],
    ["Aménorrhée recherchée", "Continue si besoin"],
    "Traitement",
    "Diénogest ensuite.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Pilule œstroprogestative ou SIU hormonal", "DIU au cuivre", "Agoniste de la GnRH", "Diaphragme")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-041-15", "041-03", "mecanismes", "Endométriose", "unique", 7,
    "Endométriose : quelle hormone entretient les lésions ?",
    ["Œstrogènes"],
    ["Aromatase locale", "Aménorrhée thérapeutique"],
    "Biologie",
    "D’où la pilule en continu.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 41 Endométriose", "https://www.cngof.fr"), saisie=unique("+Œstrogènes", "Progestérone", "Prolactine", "Testostérone")))
C(Carte("v71-041-01", "041-07", "medicaments", "Agoniste de la GnRH", "unique", 7,
    "Agoniste de la GnRH pour endométriose : quel risque sans hormonothérapie d’appoint ?",
    ["Déminéralisation osseuse"],
    ["Bouffées de chaleur", "Carence en œstrogènes"],
    "Effet indésirable",
    "Ménopause artificielle : perte osseuse et bouffées de chaleur. Ajouter une add-back therapy dès le 3e mois au plus tard.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Déminéralisation osseuse", "Prise de poids massive", "Cancer du sein", "Hirsutisme")))
C(Carte("v71-041-02", "041-07", "medicaments", "Progestatif et méningiome", "unique", 6,
    "Endométriose : quel risque limite les macroprogestatifs au long cours ?",
    ["Méningiome"],
    ["Chlormadinone, nomégestrol", "IRM cérébrale"],
    "Sécurité",
    "Acétate de chlormadinone, de nomégestrol ou de cyprotérone : information signée, IRM cérébrale, durée minimale.",
    ("ANSM, 2023", "https://ansm.sante.fr/"), saisie=unique("+Méningiome", "Glioblastome", "Neurinome", "Médulloblastome")))
C(Carte("v71-041-03", "041-07", "medicaments", "Diénogest", "unique", 6,
    "Endométriose : quel progestatif à 2 mg par jour a une AMM spécifique ?",
    ["Diénogest"],
    ["En continu", "Deuxième intention"],
    "Traitement",
    "Diénogest 2 mg/j en continu, 2e intention après une œstroprogestative ou un SIU au lévonorgestrel. Il n’est pas contraceptif à cette dose.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Diénogest", "Cyprotérone", "Ulipristal", "Nomégestrol")))
C(Carte("v71-041-04", "041-07", "prises-en-charge", "Infertilité et endométriose", "unique", 7,
    "Endométriose et désir de grossesse : quel traitement est inutile pour la fertilité ?",
    ["Blocage hormonal seul"],
    ["Aménorrhée", "Délai perdu"],
    "Stratégie",
    "Le blocage hormonal calme la douleur mais empêche la grossesse sans améliorer la fertilité ensuite. Selon le cas : chirurgie ou AMP.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Blocage hormonal seul", "Fécondation in vitro", "Chirurgie des lésions superficielles", "Insémination")))
C(Carte("v71-041-05", "041-06", "imagerie", "Endométriose digestive", "unique", 7,
    "Endométriose rectosigmoïdienne suspectée : quel examen précise la profondeur ?",
    ["Écho-endoscopie rectale"],
    ["Musculeuse", "Bilan préopératoire"],
    "Imagerie",
    "Les lésions infiltrent la paroi de dehors en dedans : la muqueuse est souvent normale en coloscopie. IRM pelvienne, puis écho-endoscopie rectale.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Écho-endoscopie rectale", "Coloscopie avec biopsies", "Transit du grêle", "Hystéroscopie")))
C(Carte("v71-041-06", "041-05", "complications", "Ovaire et kyste", "unique", 6,
    "Quelle réserve l’endométriome diminue-t-il ?",
    ["Réserve ovarienne"],
    ["AMH", "Opération qui l’aggrave"],
    "Réserve",
    "On discute une congélation d’ovocytes avant de l’opérer.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Réserve ovarienne", "Réserve en fer", "Réserve coronaire", "Réserve hépatique")))
C(Carte("v71-041-07", "041-05", "complications", "Difficulté à concevoir", "unique", 3,
    "Quelle conséquence de l’endométriose fait consulter un couple ?",
    ["Infertilité"],
    ["Un tiers des patientes environ", "FIV possible"],
    "Conséquence",
    "La maladie n’empêche pas la plupart des femmes d’être enceintes.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Infertilité", "Grossesse gémellaire", "Macrosomie", "Puberté tardive")))
C(Carte("v71-041-08", "041-05", "signes", "Ligaments utérosacrés", "unique", 5,
    "Quelle plainte donnent des nodules des ligaments utérosacrés ?",
    ["Dyspareunie profonde"],
    ["Selon la position", "Persiste après le rapport"],
    "Plainte",
    "Le toucher vaginal reproduit cette douleur.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Dyspareunie profonde", "Vulvodynie", "Leucorrhées", "Prurit vulvaire")))
C(Carte("v71-041-09", "041-05", "complications", "Uretère serré sans bruit", "unique", 6,
    "Que risque un rein derrière un uretère sténosé et indolore ?",
    ["Destruction rénale"],
    ["Hydronéphrose silencieuse", "Échographie systématique"],
    "Risque",
    "Toute endométriose profonde impose de regarder les reins.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Destruction rénale", "Glomérulonéphrite", "Lithiase", "Kyste simple")))
C(Carte("v71-041-10", "041-05", "complications", "Un kyste qui dégénère", "unique", 6,
    "Endométriome ancien qui se cancérise : quel sous-type attend-on, avec l’endométrioïde ?",
    ["À cellules claires"],
    ["Risque absolu faible", "Nodule mural en IRM"],
    "Sous-type",
    "Ce risque ne justifie pas de dépistage.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+À cellules claires", "Séreux de haut grade", "Mucineux intestinal", "À cellules germinales")))
C(Carte("v71-041-11", "041-01", "mecanismes", "Des glandes dans le muscle", "unique", 2,
    "Utérus globuleux et douloureux à 42 ans : où sont les glandes en trop ?",
    ["Dans le myomètre"],
    ["IRM : zone jonctionnelle épaissie", "Ménorragies"],
    "Localisation",
    "La zone jonctionnelle dépasse 12 mm en IRM.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Dans le myomètre", "Dans la trompe", "Dans le col", "Dans la séreuse")))
C(Carte("v71-041-12", "041-01", "prises-en-charge", "Trouvée par hasard", "unique", 1,
    "Nodules bleutés vus pendant une appendicectomie, patiente sans douleur : que faire ?",
    ["Pas de traitement"],
    ["Aucun symptôme", "Aucun projet compromis"],
    "Conduite",
    "On ne traite que la douleur ou l’infertilité.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Pas de traitement", "Résection complète immédiate", "Pilule en continu", "Agoniste de la GnRH")))
C(Carte("v71-041-13", "041-01", "signes", "Derrière le col", "unique", 2,
    "Dyspareunie profonde : quel siège toucher à l’examen vaginal ?",
    ["Ligaments utérosacrés"],
    ["Douleur au cul-de-sac postérieur", "Nodule"],
    "Siège",
    "Un nodule y est palpable au toucher vaginal.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Ligaments utérosacrés", "Paroi antérieure de la vessie", "Ligaments ronds", "Clitoris")))
C(Carte("v71-041-14", "041-01", "maladies", "Chocolat dans l’ovaire", "unique", 1,
    "Kyste ovarien à contenu brun et homogène : quel nom ?",
    ["Endométriome"],
    ["Verre dépoli", "AMH à surveiller"],
    "Lésion",
    "L’opérer peut réduire la réserve ovarienne.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Endométriome", "Kyste dermoïde", "Corps jaune", "Cystadénome mucineux")))
C(Carte("v71-041-15", "041-04", "imagerie", "La sonde au bon endroit", "unique", 1,
    "Règles très douloureuses et dyspareunie profonde : quelle voie échographique choisir ?",
    ["Endovaginale"],
    ["Opérateur entraîné", "Endométriomes, nodules"],
    "Voie",
    "L’IRM pelvienne vient en seconde ligne.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Endovaginale", "Abdominale vessie vide", "Transrectale d’emblée", "Lombaire")))
C(Carte("v71-041-16", "041-04", "imagerie", "Un brouillard homogène", "unique", 1,
    "Kyste ovarien d’une femme endométriosique : à quoi ressemble son contenu ?",
    ["Verre dépoli"],
    ["Échos fins homogènes", "Peu vascularisé"],
    "Aspect",
    "Le contenu est du vieux sang.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Verre dépoli", "Eau pure anéchogène", "Mosaïque de graisse", "Nid d’abeille")))
C(Carte("v71-041-17", "041-04", "sante-publique", "Des années de douleur", "unique", 1,
    "Des premiers symptômes au nom de la maladie : quelle durée pour l’endométriose ?",
    ["≈ 7 ans"],
    ["Douleurs banalisées", "Une femme sur dix"],
    "Durée",
    "Les douleurs de règles sont trop souvent banalisées.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+≈ 7 ans", "≈ 2 mois", "≈ 30 ans", "≈ 6 semaines")))
C(Carte("v71-041-18", "041-02", "sante-publique", "Une femme sur dix", "unique", 1,
    "Douleurs de règles invalidantes : quelle proportion de femmes a une endométriose ?",
    ["10 %"],
    ["Retard diagnostique de sept ans", "Souvent méconnue"],
    "Prévalence",
    "Le retard au diagnostic est d’environ sept ans.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+10 %", "0,5 %", "40 %", "65 %")))
C(Carte("v71-041-19", "041-02", "sante-publique", "Quand la grossesse ne vient pas", "unique", 2,
    "Bilan d’infertilité féminine : quelle proportion révèle une endométriose ?",
    ["20 à 50 %"],
    ["Lésions souvent muettes", "Cœlioscopie si doute"],
    "Proportion",
    "Les lésions sont souvent peu symptomatiques.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+20 à 50 %", "1 à 2 %", "5 à 8 %", "80 à 90 %")))
C(Carte("v71-041-20", "041-03", "mecanismes", "Remonter par les trompes", "unique", 1,
    "Fragments d’endomètre retrouvés dans le péritoine : quelle théorie l’explique ?",
    ["Reflux menstruel"],
    ["Théorie de Sampson", "Implantation puis inflammation"],
    "Théorie",
    "C’est la théorie de Sampson.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 41 Endométriose", "https://www.cngof.fr"), saisie=unique("+Reflux menstruel", "Migration embryonnaire", "Dissémination aérienne", "Infection ascendante")))
C(Carte("v71-041-21", "041-06", "imagerie", "Du sang ancien dans un kyste", "unique", 7,
    "Kyste ovarien « chocolat » : quel diagnostic ?",
    ["Endométriome"],
    ["Hypersignal T1 persistant", "Verre dépoli à l’échographie"],
    "Diagnostic",
    "Le tératome contient de la graisse, qui s’efface à la saturation.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Endométriome", "Tératome mature", "Cystadénome séreux", "Corps jaune")))
C(Carte("v71-041-22", "041-06", "imagerie", "Jusqu’où va le nodule", "unique", 7,
    "Nodule d’endométriose digestive : quel examen juge l’infiltration de la paroi ?",
    ["Écho-endoscopie rectale"],
    ["Musculeuse atteinte ou non", "Avant une résection"],
    "Examen",
    "L’IRM pelvienne reste l’examen de cartographie.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Écho-endoscopie rectale", "Colposcopie", "Hystérographie", "Fibroscopie gastrique")))
C(Carte("v71-041-23", "041-05", "sante-publique", "Deux jours par mois", "unique", 7,
    "Lycéenne aux règles invalidantes : quelle répercussion scolaire rechercher ?",
    ["Absentéisme"],
    ["À quantifier", "Qualité de vie"],
    "Répercussion",
    "Une douleur qui fait manquer l’école n’est pas normale.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Absentéisme", "Dyslexie", "Hyperactivité", "Précocité")))
C(Carte("v71-041-24", "041-01", "maladies", "Une carte des lésions", "unique", 7,
    "Muqueuse utérine hors de l’utérus : comment classe-t-on les lésions ?",
    ["Superficielle, ovarienne, profonde"],
    ["Endométriome pour l’ovaire", "Plus de 5 mm pour la dernière"],
    "Classement",
    "La douleur n’est pas proportionnelle à l’étendue.",
    ("HAS-CNGOF · Prise en charge de l’endométriose, recommandations de bonne pratique (2017)", "https://www.has-sante.fr"), saisie=unique("+Superficielle, ovarienne, profonde", "Aiguë, subaiguë, chronique", "Droite, gauche, médiane", "Interne, externe, mixte")))
