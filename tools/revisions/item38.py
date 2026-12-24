"""Item 38 · Infertilité du couple : conduite de la première consultation."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr")
OMS = ("WHO laboratory manual for the examination and processing of human semen, 6th edition (2021)", "https://www.who.int/publications/i/item/9789240030787")
CEU = ("CFEF · Collège français d’urologie · Andrologie, infertilité masculine, item 38", "https://www.urofrance.org")

LOT = Lot(items=[38], theme={38: "gyn"}, icone={38: "family"}, etiquette={38: "Infertilité"})
C = LOT.cartes.append

C(Carte("ifer-definitions", "38-01", "methodologie", "Fertilité, fécondité, fécondabilité", "match", 2,
    "Fertilité, fécondité, fécondabilité : associez chaque terme à sa définition.",
    ["Fécondabilité → probabilité de concevoir par cycle"],
    ["Aptitude", "Cycle"],
    "Définitions",
    "Fertilité : aptitude d’un couple à concevoir. Fécondité : fait d’avoir conçu (état constaté). Fécondabilité : probabilité de concevoir au cours d’un cycle menstruel (≈ 25 % chez un couple jeune, diminue avec l’âge de la femme). Les termes anglais « fertility » et « fecundity » sont employés en sens inverse, source de confusion fréquente.",
    CNGOF, saisie=appariement(("Fertilité", "Aptitude à concevoir"), ("Fécondité", "Fait d’avoir conçu"), ("Fécondabilité", "Probabilité de concevoir par cycle"))))
C(Carte("ifer-couple", "38-02", "seuils", "Définition d’un couple infertile", "single", 1,
    "Délai définissant un couple infertile chez une femme de {25-33} ans ?",
    ["12 mois"],
    ["Rapports", "Âge"],
    "Définition",
    "Couple infertile : absence de grossesse après 12 mois de rapports sexuels réguliers (2 à 3 par semaine) et sans contraception (OMS). Le bilan peut être débuté dès 6 mois si la femme a 35 ans ou plus, ou d’emblée en cas de facteur évident (aménorrhée, antécédent de salpingite, cryptorchidie, chimiothérapie). L’infertilité est primaire (jamais de grossesse) ou secondaire.",
    CNGOF, saisie=unique("+12 mois", "3 mois", "6 mois", "24 mois")))
C(Carte("ifer-epidemio", "38-03", "sante-publique", "Fertilité dans la population", "truefalse", 3,
    "Fertilité des couples en population générale : vrai ou faux ?",
    ["Environ 85 % de grossesses en 1 an"],
    ["Âge", "Consultations"],
    "Épidémiologie",
    "La fécondabilité est d’environ 25 % par cycle à 25 ans ; ≈ 80-85 % des couples obtiennent une grossesse en un an et ≈ 90 % en deux ans. Environ 1 couple sur 6 consulte pour infertilité. La fertilité féminine décroît à partir de 30 ans et nettement après 35 ans (réserve ovarienne, qualité ovocytaire), plus modestement chez l’homme. Répartition des causes : féminine ≈ 1/3, masculine ≈ 1/5, mixte ≈ 1/3, inexpliquée ≈ 10-15 %.",
    CNGOF, saisie=vrai_faux("V La fécondabilité est de 25 % par cycle à 25 ans | La fécondabilité est de 75 % par cycle à 25 ans", "V Un couple sur six consulte pour infertilité | Un couple sur cent consulte pour infertilité", "V La fertilité féminine baisse après 35 ans | La fertilité féminine augmente après 35 ans", "F La moitié des couples conçoivent au premier cycle", "F Les causes masculines sont exceptionnelles | Un facteur masculin est impliqué dans environ la moitié des cas")))
C(Carte("ifer-femme", "38-04", "signes", "Interrogatoire et examen de la femme", "multi", 2,
    "Éléments à recueillir chez la femme à la première consultation ?",
    ["Âge, cycles, antécédents infectieux, poids"],
    ["Ovulation", "Pelvis"],
    "Femme",
    "Chez la femme : âge (facteur pronostique majeur), durée d’infertilité, régularité des cycles (troubles de l’ovulation), antécédents d’infection génitale, de chirurgie pelvienne, de grossesse extra-utérine, de fausses couches, dysménorrhée et dyspareunie (endométriose), galactorrhée, hirsutisme, IMC, tabac, toxiques, fréquence des rapports. Examen : poids, signes d’hyperandrogénie, examen gynécologique et des seins. Ne pas oublier frottis, vaccination rubéole et acide folique.",
    CNGOF, saisie=multiple("+Régularité des cycles", "+Antécédent de salpingite", "+Dysménorrhée", "+Indice de masse corporelle", "Groupe sanguin du conjoint", "Antécédent d’appendicectomie non compliquée comme cause principale")))
C(Carte("ifer-homme", "38-05", "signes", "Interrogatoire et examen de l’homme", "multi", 2,
    "Éléments à rechercher chez l’homme à la première consultation ?",
    ["Cryptorchidie, toxiques, testicules, varicocèle"],
    ["Testicules", "Androgènes"],
    "Homme",
    "Chez l’homme : antécédents de cryptorchidie, torsion, orchite ourlienne, infections génitales, chirurgie inguinale ou scrotale, chimiothérapie ou radiothérapie, mucoviscidose, toxiques (tabac, cannabis, alcool, anabolisants et testostérone exogène), exposition à la chaleur ou professionnelle, troubles de l’érection ou de l’éjaculation. Examen : caractères sexuels secondaires, volume et consistance des testicules, palpation des déférents (agénésie), varicocèle, gynécomastie.",
    CEU, saisie=multiple("+Antécédent de cryptorchidie", "+Prise de testostérone exogène", "+Volume testiculaire", "+Palpation des canaux déférents", "Groupe sanguin", "Mesure de la taille du pénis comme critère principal")))
C(Carte("ifer-orientation", "38-06", "etiologies", "Orientation selon le contexte", "match", 3,
    "Associez chaque contexte à la cause d’infertilité évoquée.",
    ["Agénésie des déférents → mutation CFTR"],
    ["Contexte", "Cause"],
    "Orientation",
    "Orientations : cycles longs avec hyperandrogénie → SOPK ; aménorrhée avec bouffées de chaleur avant 40 ans → insuffisance ovarienne prématurée ; galactorrhée → hyperprolactinémie ; dysménorrhée et dyspareunie profonde → endométriose ; antécédent de salpingite ou de GEU → cause tubaire ; agénésie bilatérale des déférents → mutation CFTR ; petits testicules fermes avec gynécomastie → syndrome de Klinefelter ; anosmie → syndrome de Kallmann.",
    CNGOF, saisie=appariement(("Agénésie bilatérale des déférents", "Mutation CFTR"), ("Petits testicules et gynécomastie", "Syndrome de Klinefelter"), ("Galactorrhée et aménorrhée", "Hyperprolactinémie"), ("Dysménorrhée et dyspareunie profonde", "Endométriose"))))
C(Carte("ifer-bilan", "38-07", "biologie", "Bilan de première intention", "multi", 1,
    "Bilan de première intention d’un couple infertile ?",
    ["Spermogramme, hormones J3, échographie, hystérosalpingographie"],
    ["Couple", "Trompes"],
    "Bilan",
    "Le bilan concerne toujours le couple. Femme : dosages hormonaux en début de cycle (J2-J4 : FSH, LH, œstradiol) et AMH (réserve ovarienne), échographie pelvienne endovaginale (compte des follicules antraux, utérus, ovaires), exploration tubaire par hystérosalpingographie (ou hystérosonographie), sérologie chlamydia. Homme : spermogramme avec spermocytogramme (2 à 7 jours d’abstinence). Divergence : le test post-coïtal de Hühner et la courbe de température ne sont plus recommandés en première intention (CNGOF 2010).",
    CNGOF, saisie=multiple("+Spermogramme", "+FSH, LH et œstradiol en début de cycle", "+Échographie pelvienne endovaginale", "+Hystérosalpingographie", "Test post-coïtal", "Cœlioscopie d’emblée")))
C(Carte("ifer-spermogramme", "38-08", "biologie", "Interprétation du spermogramme", "match", 2,
    "Associez chaque anomalie du sperme à sa définition.",
    ["Azoospermie → absence de spermatozoïdes"],
    ["Numération", "Mobilité"],
    "Spermogramme",
    "Seuils OMS 2021 (5e percentile) : volume ≥ 1,4 mL, concentration ≥ 16 millions/mL, numération totale ≥ 39 millions par éjaculat, mobilité progressive ≥ 30 %, vitalité ≥ 54 %, formes typiques ≥ 4 %. Anomalies : azoospermie (absence, à confirmer après centrifugation), oligozoospermie (numération basse), asthénozoospermie (mobilité), tératozoospermie (morphologie), nécrozoospermie (vitalité), hypospermie (volume). Un spermogramme anormal doit être contrôlé 3 mois plus tard (cycle de la spermatogenèse ≈ 74 jours).",
    OMS, saisie=appariement(("Azoospermie", "Absence de spermatozoïdes"), ("Asthénozoospermie", "Mobilité diminuée"), ("Tératozoospermie", "Formes typiques diminuées"), ("Nécrozoospermie", "Vitalité diminuée"))))
C(Carte("ifer-oms-ancien", "38-08", "seuils", "Interprétation du spermogramme", "sort", 3,
    "Seuil de spermogramme : OMS 2010 ou OMS 2021 ?",
    ["Concentration 16 M/mL : OMS 2021"],
    ["Édition", "Concentration"],
    "Ancien ou actuel",
    "L’OMS a révisé ses valeurs de référence en 2021 (6e édition) : volume 1,4 mL (1,5 en 2010), concentration 16 millions/mL (15 en 2010), mobilité progressive 30 % (32 % en 2010), vitalité 54 % (58 % en 2010) ; numération totale 39 millions et formes typiques 4 % inchangées. Beaucoup de référentiels et d’annales citent encore les seuils de 2010 ; la 6e édition insiste aussi sur le fait que ce sont des limites basses de référence, pas des seuils de fertilité.",
    OMS, saisie=tri("OMS 2010", "OMS 2021", a=["Concentration ≥ 15 millions/mL", "Volume ≥ 1,5 mL", "Mobilité progressive ≥ 32 %"], b=["Concentration ≥ 16 millions/mL", "Volume ≥ 1,4 mL", "Mobilité progressive ≥ 30 %"])))
C(Carte("ifer-causes-femme", "38-09", "etiologies", "Causes féminines", "multi", 2,
    "Principales causes d’infertilité féminine ?",
    ["Ovulatoires, tubaires, endométriose, utérines"],
    ["Ovulation", "Trompes"],
    "Causes féminines",
    "Causes féminines : troubles de l’ovulation (SOPK, la plus fréquente ; insuffisance ovarienne prématurée ; hypogonadisme hypogonadotrope, dont aménorrhée hypothalamique fonctionnelle ; hyperprolactinémie ; dysthyroïdie), causes tubaires (séquelles d’infection à Chlamydia trachomatis, chirurgie, GEU), endométriose, causes utérines (fibromes sous-muqueux, polypes, synéchies, malformations), et l’âge (diminution de la réserve ovarienne).",
    CNGOF, saisie=multiple("+Syndrome des ovaires polykystiques", "+Séquelles d’infection à Chlamydia", "+Endométriose", "+Synéchies utérines", "Fibrome sous-séreux de 2 cm", "Rétroversion utérine isolée")))
C(Carte("ifer-causes-homme", "38-10", "etiologies", "Causes masculines", "sort", 3,
    "Infertilité masculine : cause sécrétoire ou excrétoire ?",
    ["Klinefelter : sécrétoire"],
    ["Testicule", "Voies"],
    "Causes masculines",
    "Causes sécrétoires (non obstructives, testiculaires) : cryptorchidie, syndrome de Klinefelter (47,XXY), microdélétions du chromosome Y, orchite ourlienne, chimiothérapie, radiothérapie, varicocèle, toxiques ; FSH élevée, testicules petits. Causes excrétoires (obstructives) : agénésie bilatérale des déférents (mutation CFTR), séquelles d’infection (épididymite), vasectomie, chirurgie ; FSH et volume testiculaire normaux. Causes prétesticulaires : hypogonadisme hypogonadotrope (syndrome de Kallmann, testostérone exogène).",
    CEU, saisie=tri("Sécrétoire", "Excrétoire", a=["Syndrome de Klinefelter", "Microdélétion du chromosome Y", "Orchite ourlienne"], b=["Agénésie bilatérale des déférents", "Séquelle d’épididymite", "Vasectomie"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "ifer-couple": "edn-038-02-v57",
    "ifer-definitions": "edn-038-01-v58",
    "ifer-epidemio": "lot-038-03",
    "ifer-femme": "lot-038-04",
    "ifer-homme": "lot-038-05",
    "ifer-orientation": "lot-038-06",
    "ifer-bilan": "lot-038-07",
    "ifer-spermogramme": "lot-038-08",
    "ifer-causes-femme": "lot-038-09",
    "ifer-causes-homme": "lot-038-10"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("ifer-v-fecond", "038-01", "sante-publique", "Fertilité, fécondité, fécondabilité", "single", 5,
    "Probabilité de concevoir au cours d’un cycle menstruel : quel terme ?",
    ["Fécondabilité"],
    ["Cycle", "Probabilité", "Démographie"],
    "Environ 25 %",
    "Fécondabilité : probabilité de concevoir au cours d’un cycle (≈ 25 % chez un couple jeune). Fertilité : aptitude à concevoir. Fécondité : fait d’avoir eu un enfant (taux de fécondité = naissances rapportées aux femmes en âge de procréer).",
    CNGOF, saisie=unique("+Fécondabilité", "Fertilité du couple", "Taux de fécondité", "Taux de natalité")))
C(Carte("ifer-v-35", "038-02", "seuils", "Définition du couple infertile", "single", 5,
    "Femme de {36-40} ans sans grossesse malgré des rapports réguliers : délai avant bilan ?",
    ["6 mois"],
    ["Âge", "Réserve", "Délai"],
    "Après 35 ans",
    "Infertilité : absence de grossesse après 12 mois de rapports réguliers sans contraception. Le bilan est débuté après 6 mois si la femme a plus de 35 ans, ou d’emblée en cas de cause évidente (aménorrhée, antécédent de salpingite, chimiothérapie, anomalie spermatique connue).",
    CNGOF, saisie=unique("+6 mois", "24 mois", "36 mois", "18 mois")))
C(Carte("ifer-w-fecond", "038-01", "sante-publique", "Fertilité, fécondité, fécondabilité", "single", 6,
    "Fécondité d’un couple : définition ?",
    ["Avoir déjà obtenu une naissance"],
    ["Constat", "Passé", "Accouchement"],
    "Fait constaté",
    "Fertilité : aptitude à concevoir ; fécondité : fait d’avoir eu un enfant ; fécondabilité : probabilité de concevoir par cycle (≈ 25 % à 25 ans).",
    CNGOF, saisie=unique("+Avoir déjà obtenu une naissance", "Aptitude à concevoir", "Probabilité de concevoir par cycle", "Nombre de rapports sexuels par semaine du couple")))
C(Carte("ifer-w-def", "038-02", "seuils", "Définition du couple infertile", "single", 6,
    "Couple infertile, femme de moins de 35 ans : durée sans grossesse ?",
    ["12 mois"],
    ["Rapports réguliers", "Sans contraception", "Un an"],
    "Délai",
    "Infertilité : absence de grossesse après 12 mois de rapports réguliers sans contraception ; bilan dès 6 mois si femme ≥ 35 ans ou cause évidente.",
    CNGOF, saisie=unique("+12 mois", "3 mois", "24 mois", "36 mois")))
C(Carte("ifer-w-femme", "038-04", "signes", "Examen de la femme infertile", "single", 6,
    "Infertilité féminine : élément de l’interrogatoire orientant vers un trouble de l’ovulation ?",
    ["Cycles irréguliers"],
    ["Oligoménorrhée", "Aménorrhée", "Courbe thermique"],
    "Interrogatoire",
    "Femme : âge, durée d’infertilité, cycles (irréguliers : dysovulation, SOPK), antécédents d’IST ou de chirurgie pelvienne (cause tubaire), dysménorrhée (endométriose), IMC, signes d’hyperandrogénie, galactorrhée.",
    CNGOF, saisie=unique("+Cycles irréguliers", "Dysménorrhée primaire", "Antécédent d’appendicectomie", "Leucorrhées physiologiques en milieu de cycle")))
C(Carte("ifer-w-homme", "038-05", "signes", "Examen de l’homme infertile", "single", 6,
    "Infertilité masculine : anomalie scrotale à rechercher à l’examen ?",
    ["Varicocèle"],
    ["Palpation", "Valsalva", "Veines"],
    "Examen debout",
    "Homme : antécédents (cryptorchidie, oreillons, chimiothérapie, chirurgie), toxiques, volume testiculaire, varicocèle, présence des canaux déférents, caractères sexuels secondaires.",
    CEU, saisie=unique("+Varicocèle", "Hydrocèle vaginale", "Phimosis", "Kyste de l’épididyme de petite taille")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("ifer-j-def1", "038-01", "methodologie", "Fertilité", "single", 4,
    "Aptitude d’un couple à concevoir : terme ?",
    ["Fertilité"],
    ["Aptitude", "Potentiel", "Concevoir"],
    "Terme",
    "Fertilité : aptitude à concevoir ; fécondité : fait d’avoir déjà obtenu une naissance ; fécondabilité : probabilité de concevoir par cycle (≈ 25 % à 25 ans) ; taux de fécondité = naissances rapportées aux femmes en âge de procréer ; en anglais « fertility » et « fecundity » sont employés en sens inverse.",
    CNGOF, saisie=unique("+Fertilité", "Fécondité", "Fécondabilité", "Taux de natalité")))
C(Carte("ifer-j-def2", "038-01", "seuils", "Fécondabilité", "single", 5,
    "Fécondabilité d’un couple jeune : valeur approximative par cycle ?",
    ["Environ 25 %"],
    ["Cycle", "Probabilité", "Âge"],
    "Valeur",
    "La fécondabilité d’un couple jeune est d’environ 25 % par cycle et diminue avec l’âge de la femme.",
    CNGOF, saisie=unique("+Environ 25 %", "Environ 2 %", "Environ 75 %", "Environ 95 %")))
C(Carte("ifer-j-cpl1", "038-02", "methodologie", "Fréquence des rapports", "single", 4,
    "Désir de grossesse : fréquence de rapports conseillée ?",
    ["2 à 3 par semaine"],
    ["Ovulation", "Conseil", "Régularité"],
    "Conseil",
    "Infertilité : absence de grossesse après 12 mois de rapports réguliers (2 à 3 par semaine) sans contraception ; 6 mois après 35 ans, ou d’emblée en cas de facteur évident (aménorrhée, antécédent de salpingite, chimiothérapie).",
    CNGOF, saisie=unique("+2 à 3 par semaine", "1 par mois", "1 le jour de l’ovulation", "Plusieurs par jour")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("ifer-d-fem1", "038-04", "signes", "Facteur pronostique", "single", 4,
    "Infertilité du couple : facteur pronostique majeur côté féminin ?",
    ["Âge de la femme"],
    ["Réserve", "Pronostic"],
    "Le temps",
    "Interrogatoire de la femme : âge (facteur pronostique majeur), durée d’infertilité, fréquence des rapports, cycles (troubles de l’ovulation), antécédents de grossesse extra-utérine, d’infection ou de chirurgie pelvienne, de fausses couches ; puis examen gynécologique.",
    CNGOF, saisie=unique("+Âge de la femme", "Groupe sanguin", "Poids du conjoint", "Parité de la mère")))
C(Carte("ifer-d-fem2", "038-04", "signes", "Atteinte tubaire", "multi", 5,
    "Antécédents orientant vers une cause tubaire d’infertilité ?",
    ["GEU, infection et chirurgie pelviennes"],
    ["Trompes", "Adhérences"],
    "Trompes",
    "Antécédents orientant vers une cause tubaire : grossesse extra-utérine, salpingite ou IST (Chlamydia), chirurgie pelvienne (appendicite compliquée), endométriose. Des cycles irréguliers orientent vers un trouble de l’ovulation.",
    CNGOF, saisie=multiple("+Grossesse extra-utérine", "+Infection à Chlamydia", "+Chirurgie pelvienne", "Cycles réguliers", "Contraception orale ancienne")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("ifer-b-hom1", "038-05", "signes", "Infertilité masculine : interrogatoire", "multi", 4,
    "Infertilité masculine : antécédents à rechercher ?",
    ["Cryptorchidie, orchite ourlienne, chirurgie inguinale, infections"],
    ["Testicule", "Exposition"],
    "Antécédents",
    "Infertilité masculine : interrogatoire : cryptorchidie, orchite ourlienne, torsion, chirurgie inguinale, infections génitales, chimiothérapie, médicaments, toxiques, exposition à la chaleur, troubles de l’érection ou de l’éjaculation ; examen : caractères sexuels secondaires, volume testiculaire, varicocèle, déférents, gynécomastie.",
    CNGOF, saisie=multiple("+Cryptorchidie", "+Orchite ourlienne", "+Chirurgie inguinale", "Appendicectomie", "Amygdalectomie")))
C(Carte("ifer-b-hom2", "038-05", "signes", "Infertilité masculine : examen", "multi", 5,
    "Infertilité masculine : éléments de l’examen ?",
    ["Volume testiculaire, varicocèle, déférents, caractères sexuels"],
    ["Bourses", "Scrotum"],
    "Examen",
    "Caractères sexuels secondaires, volume testiculaire, varicocèle, palpation des déférents (agénésie), gynécomastie.",
    CNGOF, saisie=multiple("+Volume testiculaire", "+Recherche de varicocèle", "+Palpation des déférents", "Toucher rectal de dépistage à 30 ans", "Fond d’œil")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("ifer-n-ori1", "038-06", "etiologies", "Kallmann", "single", 4,
    "Infertilité avec anosmie : diagnostic ?",
    ["Syndrome de Kallmann"],
    ["Odorat", "Gonadotropes"],
    "Orientation",
    "Orientations : aménorrhée avec bouffées de chaleur avant 40 ans → insuffisance ovarienne prématurée ; cycles longs avec hyperandrogénie → SOPK ; anosmie → syndrome de Kallmann (hypogonadisme hypogonadotrope) ; antécédent de salpingite ou de GEU → cause tubaire ; galactorrhée → hyperprolactinémie.",
    CNGOF, saisie=unique("+Syndrome de Kallmann", "SOPK", "Syndrome de Turner", "Endométriose")))
C(Carte("ifer-n-ori2", "038-06", "etiologies", "Infertilité tubaire", "single", 4,
    "Infertilité après salpingite : cause probable ?",
    ["Tubaire"],
    ["Chlamydia", "Trompes"],
    "Orientation",
    "Un antécédent de salpingite, de GEU ou de chirurgie pelvienne oriente vers une cause tubaire, explorée par hystérosalpingographie.",
    OMS, saisie=unique("+Tubaire", "Ovulatoire", "Cervicale", "Masculine")))
C(Carte("ifer-n-cau1", "038-09", "etiologies", "Causes féminines d’infertilité", "multiple", 4,
    "Causes féminines d’infertilité ?",
    ["Troubles de l’ovulation", "Cause tubaire", "Endométriose", "Fibrome sous-muqueux"],
    ["Ovaire", "Utérus"],
    "Causes",
    "Causes féminines : troubles de l’ovulation (SOPK, hypogonadisme hypogonadotrope dont aménorrhée hypothalamique fonctionnelle, hyperprolactinémie, insuffisance ovarienne prématurée, diminution de la réserve ovarienne), causes tubaires, endométriose, causes utérines (fibromes sous-muqueux, synéchies, polypes).",
    CNGOF, saisie=multiple("+Troubles de l’ovulation", "+Cause tubaire", "+Endométriose", "+Fibrome sous-muqueux", "Kyste fonctionnel isolé", "Rétroversion utérine")))
C(Carte("ifer-n-cau2", "038-09", "etiologies", "Aménorrhée hypothalamique", "single", 5,
    "Sportive maigre, aménorrhée et infertilité : mécanisme ?",
    ["Hypogonadotrope"],
    ["GnRH", "Fonctionnelle"],
    "Mécanisme",
    "L’aménorrhée hypothalamique fonctionnelle (sport intensif, dénutrition, stress) est un hypogonadisme hypogonadotrope.",
    CEU, saisie=unique("+Hypogonadotrope", "Hypergonadotrope", "Hyperandrogénique", "Utérin")))
C(Carte("ifer-n-bil1", "038-07", "biologie", "Bilan d’infertilité", "multiple", 4,
    "Infertilité du couple : bilan de 1re intention ?",
    ["Spermogramme", "Hystérosalpingographie", "Compte des follicules antraux", "AMH"],
    ["Couple", "Réserve"],
    "Bilan",
    "Le bilan concerne toujours le couple : spermogramme-spermocytogramme (2 à 7 jours d’abstinence) ; chez la femme, bilan hormonal en début de cycle, AMH, compte des follicules antraux à l’échographie, exploration tubaire par hystérosalpingographie. Le test post-coïtal de Hühner et la courbe de température ne sont plus recommandés en première intention.",
    CNGOF, saisie=multiple("+Spermogramme", "+Hystérosalpingographie", "+Compte des follicules antraux", "+AMH", "Test de Hühner", "Courbe de température")))
C(Carte("ifer-n-bil2", "038-07", "biologie", "Spermogramme", "single", 5,
    "Spermogramme : abstinence préalable ?",
    ["2 à 7 jours"],
    ["Recueil", "Laboratoire"],
    "Condition",
    "Le spermogramme se fait après 2 à 7 jours d’abstinence ; à contrôler à 3 mois si anormal.",
    OMS, saisie=unique("+2 à 7 jours", "12 heures", "1 mois", "Sans abstinence")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("ifer-r-spg1", "038-08", "seuils", "Spermogramme OMS 2021", "match", 5,
    "Associer paramètre du spermogramme et limite basse (OMS 2021)",
    ["Associer"],
    ["Référence", "2021"],
    "Seuils",
    "OMS 2021 (6e édition, limites basses de référence) : volume ≥ 1,4 mL ; concentration ≥ 16 millions/mL ; numération totale ≥ 39 millions par éjaculat ; mobilité progressive ≥ 30 % ; formes typiques ≥ 4 %. Des annales citent encore les seuils de 2010. Un spermogramme anormal doit être contrôlé 3 mois plus tard ; azoospermie à confirmer après centrifugation.",
    OMS, saisie=appariement(("Volume", "≥ 1,4 mL"), ("Concentration", "≥ 16 M/mL"), ("Mobilité progressive", "≥ 30 %"), ("Formes typiques", "≥ 4 %"))))
C(Carte("ifer-r-spg2", "038-08", "seuils", "Contrôle du spermogramme", "single", 4,
    "Spermogramme anormal : délai du contrôle ?",
    ["3 mois"],
    ["Spermatogenèse", "Cycle"],
    "Interprétation",
    "Un spermogramme anormal doit être contrôlé environ 3 mois plus tard (durée d’un cycle de spermatogenèse).",
    OMS, saisie=unique("+3 mois", "1 semaine", "1 an", "48 heures")))
C(Carte("ifer-r-hom1", "038-10", "etiologies", "Infertilité masculine : causes", "match", 5,
    "Associer présentation et cause d’infertilité masculine",
    ["Associer"],
    ["Testicules", "FSH"],
    "Étiologies",
    "Prétesticulaires : hypogonadisme hypogonadotrope (FSH et LH basses), testostérone exogène ; testiculaires : testicules petits, FSH élevée (Klinefelter, cryptorchidie) ; post-testiculaires (obstructives) : volume testiculaire et FSH normaux, agénésie des canaux déférents (mutation CFTR).",
    CEU, saisie=appariement(("FSH et LH basses", "Hypogonadotrope"), ("Petits testicules, FSH haute", "Klinefelter"), ("Agénésie des déférents", "Mutation CFTR"), ("Anabolisants", "Testostérone exogène"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("ifer-p-def1", "038-01", "methodologie", "Fertilité, fécondité, fécondabilité", "match", 3,
    "Fertilité et fécondité, terme et définition : appariez.",
    ["Appariement"],
    ["Couple", "Procréation"],
    "Définitions",
    "Fertilité : aptitude à concevoir. Fécondité : état constaté d’avoir eu un enfant ; taux de fécondité = naissances rapportées aux femmes en âge de procréer. Fécondabilité : probabilité de concevoir par cycle (≈ 25 %), diminue avec l’âge de la femme. Les termes anglais « fertility » et « fecundity » sont employés en sens inverse, source de confusion.",
    OMS, saisie=appariement(("Fertilité", "Aptitude à concevoir"), ("Fécondité", "Naissance constatée"), ("Fécondabilité", "Probabilité de conception par cycle"))))
C(Carte("ifer-p-inf1", "038-02", "seuils", "Couple infertile", "unique", 3,
    "Bilan d’infertilité sans attendre 12 mois : situation ?",
    ["Antécédent de salpingite"],
    ["Couple", "Délai"],
    "Définition",
    "Couple infertile : absence de grossesse après 12 mois de rapports réguliers ; bilan après 6 mois si la femme a 35 ans ou plus, ou d’emblée en cas de cause évidente (antécédent de salpingite, aménorrhée, anomalie spermatique connue). Infertilité primaire si aucune grossesse antérieure.",
    OMS, saisie=unique("+Antécédent de salpingite", "Femme de 28 ans sans antécédent", "Cycles réguliers de 28 jours", "Rapports deux fois par semaine")))
C(Carte("ifer-p-inf2", "038-02", "methodologie", "Infertilité primaire et secondaire", "truefalse", 3,
    "Infertilité du couple : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Couple", "Grossesse"],
    "Définition",
    "Infertilité primaire : aucune grossesse antérieure ; secondaire : après une grossesse ; bilan à 12 mois, 6 mois si 35 ans ou plus.",
    OMS, saisie=vrai_faux("V Primaire : aucune grossesse antérieure | Primaire : aucune naissance vivante", "V Bilan à 6 mois si 35 ans ou plus | Bilan à 24 mois si 35 ans ou plus", "V Seuil de 12 mois de rapports réguliers | Seuil de 3 mois de rapports réguliers")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("ifer-u2-int1", "038-04", "signes", "Interrogatoire de l’infertilité féminine", "multiple", 2,
    "Infertilité du couple : éléments d’interrogatoire de la femme ?",
    ["Âge", "Durée d’infertilité", "Antécédents de salpingite ou chirurgie pelvienne", "Fréquence des rapports"],
    ["Couple", "Conception"],
    "Anamnèse",
    "Interrogatoire de la femme : âge (facteur pronostique majeur), durée d’infertilité, antécédents orientant vers une cause tubaire (salpingite, IST, chirurgie pelvienne, GEU), antécédents de fausses couches, cycle (régularité), fréquence des rapports, toxiques. Puis examen général (IMC, hyperandrogénie) et examen gynécologique.",
    CNGOF, saisie=multiple("+Âge", "+Durée d’infertilité", "+Antécédents de salpingite ou chirurgie pelvienne", "+Fréquence des rapports", "Groupe sanguin du conjoint", "Couleur des yeux")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("ifer-w2-ori1", "038-06", "etiologies", "Orientation d’une infertilité féminine", "match", 3,
    "Associer chaque contexte d’infertilité à la cause évoquée.",
    ["Appariement"],
    ["Couple", "Ovulation"],
    "Orientation",
    "Cycles longs avec hyperandrogénie → SOPK. Aménorrhée avec bouffées de chaleur avant 40 ans → insuffisance ovarienne prématurée. Antécédent de salpingite, de GEU ou de chirurgie pelvienne oriente vers une cause tubaire, explorée par hystérosalpingographie. Aménorrhée avec FSH basse (sport, anorexie) → hypogonadisme hypogonadotrope.",
    CNGOF, saisie=appariement(("Hyperandrogénie et cycles longs", "SOPK"), ("Bouffées de chaleur avant 40 ans", "Insuffisance ovarienne prématurée"), ("Antécédent de salpingite", "Cause tubaire"), ("Anorexie mentale", "Hypogonadisme hypogonadotrope"))))
C(Carte("ifer-w2-bil1", "038-07", "biologie", "Bilan d’infertilité de première intention", "truefalse", 3,
    "Bilan d’infertilité de première intention : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Couple", "Conception"],
    "Bilan",
    "Le bilan concerne toujours le couple : spermogramme (à contrôler à 3 mois si anormal), réserve ovarienne (AMH, compte folliculaire), ovulation, échographie pelvienne, exploration tubaire par hystérosalpingographie, sérologies. Le test post-coïtal de Hühner et la courbe de température ne sont plus recommandés en première intention.",
    CNGOF, saisie=vrai_faux("V Spermogramme contrôlé à 3 mois si anormal | Spermogramme anormal confirmé à 1 semaine", "V Hystérosalpingographie pour les trompes | Hystéroscopie diagnostique pour les trompes", "V Test de Hühner abandonné | Test de Hühner de première intention")))

# --- couverture 2026-12 (vague 30) ---

# --- couverture 2026-12 (vague 32) ---
C(Carte("ifer-z2-ang1", "038-01", "sante-publique", "Termes anglais et français de fertilité", "truefalse", 3,
    "Fertilité, fécondité : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Couple", "Démographie"],
    "Vocabulaire",
    "Fertilité : aptitude à concevoir ; fécondité : état constaté d’avoir eu un enfant ; fécondabilité : probabilité de concevoir par cycle (≈ 25 % chez le couple jeune, diminue avec l’âge de la femme). Taux de fécondité = naissances rapportées aux femmes en âge de procréer. Les termes anglais « fertility » et « fecundity » sont employés en sens inverse, source de confusion.",
    CNGOF, saisie=vrai_faux("V « Fertility » anglais = fécondité | « Fertility » anglais = fertilité", "V Fécondabilité baisse avec l’âge | Fécondabilité stable avec l’âge", "V Fécondité : enfant déjà né | Fécondité : aptitude théorique")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("ifer-c3-del1", "038-02", "seuils", "Infertilité : bilan d’emblée", "multiple", 2,
    "Infertilité : situations justifiant un bilan sans attendre 12 mois ?",
    ["Antécédent de salpingite", "Aménorrhée", "Anomalie spermatique connue"],
    ["Fertilité", "Couple"],
    "D’emblée",
    "Couple infertile : absence de grossesse après 12 mois de rapports réguliers et sans contraception (6 mois après 35 ans), ou d’emblée en cas de facteur évident : antécédent de salpingite, aménorrhée, anomalie spermatique connue, cause évidente.",
    CNGOF, saisie=multiple("+Antécédent de salpingite", "+Aménorrhée", "+Anomalie spermatique connue", "Femme de 25 ans sans antécédent", "Couple de 25 ans essayant depuis 3 mois")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("ifer-d3-iop1", "038-09", "etiologies", "Infertilité : causes ovulatoires", "multiple", 2,
    "Infertilité féminine : causes ovulatoires ?",
    ["SOPK", "Insuffisance ovarienne prématurée", "Hyperprolactinémie"],
    ["Ovulation", "Hormones"],
    "Causes",
    "Causes féminines d’infertilité : troubles de l’ovulation (SOPK, la plus fréquente ; hypogonadisme hypogonadotrope dont aménorrhée hypothalamique fonctionnelle : sport intensif, anorexie ; hyperprolactinémie ; insuffisance ovarienne prématurée ; diminution de la réserve ovarienne), causes tubaires, endométriose, utérines.",
    CNGOF, saisie=multiple("+SOPK", "+Insuffisance ovarienne prématurée", "+Hyperprolactinémie", "Synéchies utérines", "Varicocèle")))
C(Carte("ifer-d3-tub1", "038-06", "imagerie", "Cause tubaire : exploration", "unique", 2,
    "Infertilité après chirurgie pelvienne : examen d’orientation ?",
    ["Hystérosalpingographie"],
    ["Trompe", "Infertilité"],
    "Examen",
    "Orientation diagnostique : un antécédent d’infection génitale haute, de GEU, d’endométriose ou de chirurgie pelvienne oriente vers une cause tubaire explorée par hystérosalpingographie (ou hystérosonographie) ; anosmie : Kallmann ; galactorrhée : hyperprolactinémie.",
    CNGOF, saisie=unique("+Hystérosalpingographie", "Dosage de la prolactine", "Courbe de température", "Test post-coïtal")))
C(Carte("ifer-d3-int1", "038-04", "signes", "Infertilité : bilan clinique", "multiple", 2,
    "Infertilité : éléments de l’interrogatoire et examen féminins ?",
    ["Antécédents de fausses couches", "Statut vaccinal rubéole", "Frottis à jour"],
    ["Infertilité", "Femme"],
    "Éléments",
    "Interrogatoire : âge (facteur pronostique majeur), durée d’infertilité, cycles, antécédents orientant vers une cause tubaire (GEU, infection, chirurgie), antécédents de fausses couches, tabac, poids ; examen général (IMC, hyperandrogénie, galactorrhée) puis examen gynécologique ; ne pas oublier frottis, vaccination rubéole, sérologies, acide folique.",
    CNGOF, saisie=multiple("+Antécédents de fausses couches", "+Statut vaccinal rubéole", "+Frottis à jour", "Groupe sanguin du conjoint", "Couleur des cheveux")))
C(Carte("ifer-d3-bil1", "038-07", "biologie", "Infertilité : bilan de première intention", "multiple", 2,
    "Infertilité du couple : examens de première intention ?",
    ["Spermogramme", "AMH", "Sérologie chlamydia"],
    ["Couple", "Bilan"],
    "Bilan",
    "Le bilan concerne toujours le couple : spermogramme, bilan hormonal (FSH, LH, estradiol J2-J4, AMH : réserve ovarienne), échographie pelvienne, exploration tubaire par hystérosalpingographie, sérologie chlamydia ; la courbe de température et le test post-coïtal ne sont plus recommandés en première intention.",
    CEU, saisie=multiple("+Spermogramme", "+AMH", "+Sérologie chlamydia", "Courbe de température", "Caryotype systématique")))

# --- couverture 2026-12 (vague 37) ---

# --- couverture 2026-12 (vague 38) ---
C(Carte("ifer-f3-def1", "038-01", "sante-publique", "Infertilité : définition", "unique", 1,
    "Infertilité du couple : délai de définition (OMS) ?",
    ["12 mois"],
    ["Couple", "Conception"],
    "Définition",
    "Infertilité (OMS) : absence de grossesse après 12 mois de rapports sexuels réguliers non protégés (6 mois si la femme a plus de 35 ans : bilan plus précoce) ; fertilité : aptitude à concevoir ; fécondité : avoir obtenu une naissance ; fécondabilité : probabilité de concevoir par cycle (≈ 25 % chez un couple jeune).",
    OMS, saisie=unique("+12 mois", "3 mois", "6 semaines", "5 ans")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("ifer-ov2-iop1", "038-06", "etiologies", "Infertilité : insuffisance ovarienne prématurée", "unique", 3,
    "Femme de {30-38} ans, aménorrhée, bouffées de chaleur, FSH élevée : cause d’infertilité ?",
    ["Insuffisance ovarienne prématurée"],
    ["Cycle", "Hormones"],
    "Orientation",
    "Orientation d’une infertilité féminine : aménorrhée avec bouffées de chaleur et FSH élevée avant 40 ans → insuffisance ovarienne prématurée ; spanioménorrhée avec hyperandrogénie → SOPK ; galactorrhée → hyperprolactinémie ; antécédent d’infection génitale haute ou de chirurgie pelvienne → cause tubaire (hystérosalpingographie).",
    CNGOF, saisie=unique("+Insuffisance ovarienne prématurée", "Syndrome des ovaires polykystiques", "Hyperprolactinémie", "Aménorrhée hypothalamique")))
C(Carte("ifer-j3-cau1", "038-09", "etiologies", "Infertilité féminine : causes", "multiple", 2,
    "Infertilité féminine : causes principales ?",
    ["SOPK", "Séquelles d’infection à Chlamydia", "Aménorrhée hypothalamique du sport intensif"],
    ["Ovaire", "Trompe"],
    "Causes",
    "Causes féminines d’infertilité : troubles de l’ovulation (SOPK, la plus fréquente ; hypogonadisme hypogonadotrope dont aménorrhée hypothalamique fonctionnelle liée au sport intensif ou à l’anorexie ; hyperprolactinémie ; dysthyroïdie ; insuffisance ovarienne prématurée, diminution de la réserve ovarienne), causes tubaires (séquelles d’infection à Chlamydia trachomatis), endométriose, causes utérines.",
    CNGOF, saisie=multiple("+SOPK", "+Séquelles d’infection à Chlamydia", "+Aménorrhée hypothalamique du sport intensif", "Hypertrophie bénigne de prostate", "Varicocèle")))
C(Carte("ifer-j3-spg1", "038-08", "seuils", "Spermogramme : interprétation", "truefalse", 3,
    "Spermogramme : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sperme", "Homme"],
    "OMS",
    "L’OMS a révisé ses valeurs de référence en 2021 (6e édition, limites basses de référence : volume 1,4 mL contre 1,5 en 2010, numération totale ≥ 39 millions par éjaculat) ; des sujets d’annales citent encore les seuils de 2010 ; un spermogramme anormal doit être contrôlé 3 mois plus tard (cycle de la spermatogenèse ≈ 74 jours) ; azoospermie à confirmer après centrifugation.",
    OMS, saisie=vrai_faux("V Contrôle à 3 mois si anormal | Contrôle à 1 semaine si anormal", "V Spermatogenèse d’environ 74 jours | Spermatogenèse d’environ 7 jours", "F Azoospermie retenue sans centrifugation | Azoospermie confirmée après centrifugation")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("ifer-k3-hom1", "038-10", "etiologies", "Infertilité masculine : causes", "match", 3,
    "Associer chaque profil à la cause d’infertilité masculine",
    ["Appariement"],
    ["Homme", "Sperme"],
    "Causes",
    "Causes sécrétoires (non obstructives) : cryptorchidie, varicocèle, chimiothérapie, radiothérapie, syndrome de Klinefelter 47,XXY, microdélétions du chromosome Y, hypogonadisme hypogonadotrope ; causes excrétoires (obstructives) : FSH et volume testiculaire normaux, agénésie des canaux déférents (mucoviscidose), séquelles infectieuses.",
    CNGOF, saisie=appariement(("Azoospermie avec FSH et testicules normaux", "Cause obstructive"), ("Petits testicules et gynécomastie", "Klinefelter 47,XXY"), ("Agénésie des canaux déférents", "Mutation CFTR"), ("Azoospermie après traitement d’un lymphome", "Chimiothérapie"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("ifer-m3-def1", "038-01", "sante-publique", "Fertilité : définitions", "truefalse", 2,
    "Fertilité, fécondité, fécondabilité : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Couple", "Grossesse"],
    "Définitions",
    "Infertilité : absence de grossesse après 12 mois de rapports sexuels réguliers non protégés (6 mois si la femme a plus de 35 ans) ; fécondabilité : probabilité de concevoir par cycle, environ 25 % pour un couple jeune, diminue avec l’âge de la femme ; fécondité : fait d’avoir déjà obtenu une naissance ; taux de fécondité = naissances rapportées aux femmes en âge de procréer ; en anglais « fertility » et « fecundity » sont employés en sens inverse, source de confusion fréquente.",
    CNGOF, saisie=vrai_faux("V Fécondabilité ≈ 25 % par cycle | Fécondabilité ≈ 75 % par cycle", "V Infertilité après 6 mois si plus de 35 ans | Infertilité après 24 mois si plus de 35 ans", "F Fécondité : probabilité par cycle | Fécondité : naissance déjà obtenue")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("ifer-o3-def1", "038-01", "sante-publique", "Fertilité, fécondité, fécondabilité", "match", 2,
    "Associer chaque terme de reproduction à sa définition",
    ["Appariement"],
    ["Couple", "Grossesse"],
    "Définitions",
    "Fertilité : aptitude à concevoir ; fécondité : état constaté d’avoir eu un enfant (taux de fécondité = naissances rapportées aux femmes en âge de procréer) ; fécondabilité : probabilité de concevoir au cours d’un cycle (≈ 25 %), qui diminue avec l’âge de la femme ; infertilité : absence de grossesse après 12 mois de rapports sexuels réguliers non protégés (bilan plus précoce après 35 ans) ; en anglais « fertility » et « fecundity » sont employés en sens inverse, source de confusion fréquente.",
    CNGOF, saisie=appariement(("Aptitude à concevoir", "Fertilité"), ("Avoir eu un enfant", "Fécondité"), ("Probabilité de grossesse par cycle", "Fécondabilité"), ("Pas de grossesse après 12 mois", "Infertilité"))))

# --- couverture 2026-12 (vague 53) ---
C(Carte("ifer-u3-del1", "038-03", "seuils", "Délai de conception habituel", "unique", 2,
    "Couple fertile en population générale : proportion de grossesses obtenues en 12 mois ?",
    ["Environ 85 %"],
    ["Couple", "Conception"],
    "Proportion",
    "Fécondabilité : probabilité de concevoir par cycle, ≈ 25 % chez un couple jeune ; environ 80 à 85 % des couples conçoivent en 12 mois, d’où la définition de l’infertilité (absence de grossesse après 12 mois de rapports réguliers, 6 mois après 35 ans) ; la fertilité féminine baisse nettement après 35 ans.",
    CNGOF, saisie=unique("+Environ 85 %", "Environ 25 %", "Environ 50 %", "Environ 99 %")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-038-01", "038-02", "maladies", "Infertilité", "unique", 7,
    "Infertilité secondaire : quelle définition ?",
    ["Grossesse antérieure"],
    ["Quelle que soit son issue", "Même délai de 12 mois"],
    "Diagnostic",
    "Fausse couche comprise.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+Grossesse antérieure", "Deux ans d’attente", "Un premier traitement", "Cause masculine")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-038-02", "038-03", "sante-publique", "Fertilité", "unique", 7,
    "Après 40 ans : quelle fécondabilité par cycle ?",
    ["≈ 5 %"],
    ["Réserve ovarienne", "À 25 ans : un quart"],
    "Santé publique",
    "Fausses couches plus fréquentes.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+≈ 5 %", "≈ 25 %", "≈ 50 %", "≈ 15 à 20 %")))
C(Carte("v70-038-03", "038-05", "signes", "Infertilité", "unique", 7,
    "Infertilité, déférents non palpés : quelle maladie génétique ?",
    ["Mucoviscidose"],
    ["Azoospermie obstructive", "Gène CFTR"],
    "Sémiologie",
    "Tester aussi la partenaire.",
    ("CFEF · Collège français d’urologie · Andrologie, infertilité masculine, item 38", "https://www.urofrance.org"), saisie=unique("+Mucoviscidose", "Klinefelter", "Hémochromatose", "Kartagener")))
C(Carte("v70-038-04", "038-05", "signes", "Infertilité", "unique", 7,
    "Homme grand, petits testicules fermes, gynécomastie : quel caryotype ?",
    ["47,XXY"],
    ["Klinefelter", "Azoospermie"],
    "Seuil",
    "FSH élevée.",
    ("CFEF · Collège français d’urologie · Andrologie, infertilité masculine, item 38", "https://www.urofrance.org"), saisie=unique("+47,XXY", "45,X", "46,XX", "47,XYY")))
C(Carte("v71-038-01", "038-07", "imagerie", "Hystérosalpingographie", "unique", 5,
    "Hystérosalpingographie : que vérifie-t-elle surtout dans un bilan d’infertilité ?",
    ["Perméabilité des trompes"],
    ["Produit de contraste iodé", "Première partie du cycle"],
    "Objectif",
    "Elle se fait hors grossesse et hors infection, entre la fin des règles et l’ovulation. Elle montre aussi la cavité utérine.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+Perméabilité des trompes", "Réserve ovarienne", "Qualité de la glaire", "Date de l’ovulation")))
C(Carte("v71-038-02", "038-07", "biologie", "Réserve ovarienne", "unique", 6,
    "Bilan d’infertilité : quel dosage sérique reflète le mieux la réserve ovarienne ?",
    ["Hormone antimüllérienne"],
    ["Dosable à tout moment du cycle", "Compte des follicules antraux"],
    "Dosage",
    "L’AMH est produite par les petits follicules. Elle s’interprète avec l’âge, la FSH au troisième jour et le compte des follicules antraux.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+Hormone antimüllérienne", "Prolactine", "Progestérone", "Testostérone")))
C(Carte("v71-038-03", "038-09", "scores", "Critères de Rotterdam", "unique", 5,
    "Syndrome des ovaires polykystiques : combien de critères de Rotterdam faut-il ?",
    ["2 sur 3"],
    ["Oligo-anovulation", "Hyperandrogénie"],
    "Nombre",
    "Oligo-anovulation, hyperandrogénie clinique ou biologique, aspect échographique (ou AMH élevée chez l’adulte), après exclusion des autres causes.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+2 sur 3", "1 sur 3", "3 sur 3", "4 sur 5")))
C(Carte("v71-038-04", "038-03", "seuils", "Fertilité de l’âge", "unique", 5,
    "Femme de 41 ans : quelle chance de grossesse par cycle ?",
    ["Environ 5 %"],
    ["Réserve ovarienne", "Fausses couches"],
    "Chance",
    "À 25 ans, elle est d’environ 25 %. On explore dès six mois d’essais après 35 ans.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+Environ 5 %", "Environ 25 %", "Environ 50 %", "Environ 85 %")))
C(Carte("v71-038-05", "038-03", "seuils", "Un an d’essais", "unique", 4,
    "Cent couples sans contraception pendant un an : combien de grossesses ?",
    ["Environ 85"],
    ["Définition de l’infertilité", "Un an"],
    "Nombre",
    "Les quinze autres répondent à la définition de l’infertilité, mais la moitié d’entre eux concevront l’année suivante.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+Environ 85", "Environ 25", "Environ 50", "Environ 60")))
C(Carte("v71-038-06", "038-05", "maladies", "Pas de spermatozoïdes, testicules normaux", "unique", 2,
    "Azoospermie obstructive congénitale : quelle maladie héréditaire ?",
    ["Mucoviscidose"],
    ["CFTR", "Dépister aussi la conjointe"],
    "Maladie",
    "On dépiste aussi la conjointe avant une FIV.",
    ("CFEF · Collège français d’urologie · Andrologie, infertilité masculine, item 38", "https://www.urofrance.org"), saisie=unique("+Mucoviscidose", "Drépanocytose", "Hémochromatose", "Maladie de Wilson")))
C(Carte("v71-038-07", "038-05", "mecanismes", "Syndrome de Klinefelter", "unique", 1,
    "Syndrome de Klinefelter : quelle formule chromosomique ?",
    ["47,XXY"],
    ["Azoospermie", "FSH élevée"],
    "Formule",
    "C’est la première cause génétique d’azoospermie non obstructive.",
    ("CFEF · Collège français d’urologie · Andrologie, infertilité masculine, item 38", "https://www.urofrance.org"), saisie=unique("+47,XXY", "45,X", "46,XX", "47,XYY")))
C(Carte("v71-038-08", "038-07", "seuils", "Ni trop court, ni trop long", "unique", 1,
    "Recueil de sperme au laboratoire : combien de jours sans éjaculation avant ?",
    ["2 à 7 jours"],
    ["Recueil sur place", "Contrôle à trois mois si anomalie"],
    "Délai",
    "Un résultat anormal se contrôle trois mois plus tard.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+2 à 7 jours", "12 à 24 heures", "3 à 4 semaines", "2 à 3 mois")))
C(Carte("v71-038-09", "038-07", "imagerie", "Un produit qui passe ou non", "unique", 1,
    "Produit de contraste injecté par le col : que cherche-t-on dans l’infertilité ?",
    ["Perméabilité des trompes"],
    ["Épreuve de Cotte", "Première partie du cycle"],
    "But",
    "Le produit doit passer dans le péritoine.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+Perméabilité des trompes", "Réserve ovarienne", "Qualité de la glaire", "Épaisseur du myomètre")))
C(Carte("v71-038-10", "038-07", "biologie", "Combien d’ovocytes reste-t-il ?", "unique", 1,
    "Quel dosage, stable pendant le cycle, estime le stock de follicules ?",
    ["Hormone antimüllérienne"],
    ["Comptage des follicules antraux associé", "Basse après 40 ans"],
    "Dosage",
    "On l’interprète avec le compte des follicules antraux.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+Hormone antimüllérienne", "Progestérone", "Prolactine", "Testostérone")))
C(Carte("v71-038-11", "038-02", "sante-publique", "Combien de fois ?", "unique", 1,
    "Projet de bébé sans calcul d’ovulation : quel rythme de rapports proposer ?",
    ["2 à 3 par semaine"],
    ["Spermatozoïdes viables plusieurs jours", "Sans calcul d’ovulation"],
    "Rythme",
    "Les spermatozoïdes survivent plusieurs jours.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+2 à 3 par semaine", "1 par mois", "1 tous les quinze jours", "3 par jour")))
C(Carte("v71-038-12", "038-02", "seuils", "Ne pas attendre un an", "unique", 1,
    "Couple sans grossesse, femme de 38 ans : au bout de combien de temps explorer ?",
    ["6 mois"],
    ["Réserve ovarienne qui chute", "Un an avant 35 ans"],
    "Délai",
    "Avant 35 ans, on attend un an.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+6 mois", "1 mois", "2 ans", "5 ans")))
C(Carte("v71-038-13", "038-02", "sante-publique", "Elle a déjà été enceinte", "unique", 1,
    "Fausse couche ancienne, plus rien depuis : qu’est-ce qui rend cette infertilité secondaire ?",
    ["Grossesse antérieure"],
    ["Quelle qu’en soit l’issue", "Primaire dans le cas contraire"],
    "Critère",
    "Peu importe l’issue de cette grossesse.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+Grossesse antérieure", "Âge supérieur à 40 ans", "Échec d’une FIV", "Cause masculine identifiée")))
C(Carte("v71-038-14", "038-09", "mecanismes", "Le cerveau coupe le signal", "unique", 1,
    "IMC à 17, marathon chaque mois, FSH et LH basses : quel type d’aménorrhée ?",
    ["Hypogonadotrope"],
    ["Pulsatilité de la GnRH ralentie", "Reprise de poids"],
    "Mécanisme",
    "La reprise de poids relance l’axe.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+Hypogonadotrope", "Hypergonadotrope", "Utérine", "Hyperandrogénique")))
C(Carte("v71-038-15", "038-09", "scores", "Deux arguments suffisent", "unique", 1,
    "Cycles de 60 jours, acné sévère, échographie non faite : combien de critères exiger ?",
    ["2 sur 3"],
    ["Autres causes écartées", "Oligo-anovulation, hyperandrogénie, échographie"],
    "Nombre",
    "Il faut aussi écarter les autres causes.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+2 sur 3", "1 sur 3", "3 sur 3", "2 sur 5")))
C(Carte("v71-038-16", "038-03", "sante-publique", "Le temps qui passe", "unique", 2,
    "Couples en population générale : quel effet de l’âge maternel ?",
    ["Fertilité en baisse après 35 ans"],
    ["Réserve ovarienne", "Fausses couches"],
    "Effet",
    "L’âge du père compte aussi, plus tardivement.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+Fertilité en baisse après 35 ans", "Fertilité stable jusqu’à 45 ans", "Fertilité en hausse après 40 ans", "Fertilité nulle dès 30 ans")))
C(Carte("v71-038-17", "038-03", "sante-publique", "Un sur quatre", "unique", 2,
    "Couple jeune en population générale : quelle probabilité de grossesse par cycle ?",
    ["Environ 25 %"],
    ["Fécondabilité", "Baisse après 35 ans"],
    "Probabilité",
    "Après un an, plus de huit couples sur dix ont conçu.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+Environ 25 %", "Environ 75 %", "Environ 50 %", "Environ 5 %")))
C(Carte("v71-038-18", "038-01", "methodologie", "Fertile ou fécond", "unique", 6,
    "Couple dit fécond : quelle preuve faut-il ?",
    ["Avoir déjà obtenu une naissance"],
    ["Résultat constaté", "Différent d’une aptitude"],
    "Preuve",
    "La fertilité est une capacité, la fécondité un résultat.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+Avoir déjà obtenu une naissance", "Avoir un spermogramme normal", "Avoir des rapports réguliers", "Avoir une ovulation mensuelle")))
C(Carte("v71-038-19", "038-04", "signes", "Une question sur le calendrier", "unique", 6,
    "Couple infertile : quelle réponse sur les règles oriente vers les ovaires ?",
    ["Cycles irréguliers"],
    ["Hirsutisme", "Courbe de température plate"],
    "Élément",
    "Des cycles réguliers de 28 jours suggèrent une ovulation.",
    ("CNGOF · Gynécologie obstétrique, référentiel du Collège, item 38 Infertilité du couple ; recommandations 2010", "https://www.cngof.fr"), saisie=unique("+Cycles irréguliers", "Règles douloureuses", "Règles à jour fixe", "Pertes blanches")))
