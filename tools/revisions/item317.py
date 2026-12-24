"""Item 317 · Syndromes myéloprolifératifs."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SFH = ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net")
OMS = ("OMS · Arber DA et al. The 2016 revision to the WHO classification of myeloid neoplasms. Blood 2016;127:2391-405", "https://doi.org/10.1182/blood-2016-03-643544")

LOT = Lot(items=[317], theme={317: "hemato"}, icone={317: "droplet"}, etiquette={317: "Syndromes myéloprolifératifs"})
C = LOT.cartes.append

C(Carte("smp-definition", "317-01", "maladies", "Définition des syndromes myéloprolifératifs", "single", 1,
    "Comment définit-on un syndrome myéloprolifératif ?",
    ["Prolifération clonale de cellules myéloïdes matures"],
    ["Acquis", "Cellules matures"],
    "Définition",
    "Les syndromes myéloprolifératifs (néoplasmes myéloprolifératifs) sont des hémopathies malignes chroniques liées à l’atteinte clonale d’une cellule souche hématopoïétique, entraînant une prolifération excessive d’une ou plusieurs lignées myéloïdes avec maturation conservée : les cellules produites sont matures et fonctionnelles, contrairement aux leucémies aiguës (blocage de maturation, blastes). Ils peuvent évoluer vers une myélofibrose ou une leucémie aiguë.",
    SFH, saisie=unique("+Prolifération myéloïde clonale mature", "Blocage de maturation avec excès de blastes", "Prolifération de lymphocytes matures", "Insuffisance médullaire avec dysplasie")))
C(Carte("smp-classif", "317-01", "maladies", "Classification des SMP", "match", 1,
    "Associez chaque syndrome myéloprolifératif à sa lignée principalement augmentée.",
    ["Polyglobulie de Vaquez → globules rouges"],
    ["Lignée", "Philadelphie"],
    "Classification",
    "SMP classiques : leucémie myéloïde chronique (LMC, chromosome Philadelphie et transcrit BCR-ABL : granuleux), polyglobulie de Vaquez (PV : érythrocytes, mutation JAK2), thrombocytémie essentielle (TE : plaquettes, JAK2, CALR ou MPL), myélofibrose primitive (fibrose médullaire, érythromyélémie, splénomégalie). On les oppose en SMP Philadelphie positif (LMC) et Philadelphie négatifs (PV, TE, myélofibrose).",
    OMS, saisie=appariement(("Polyglobulie de Vaquez", "Globules rouges"), ("Thrombocytémie essentielle", "Plaquettes"), ("Leucémie myéloïde chronique", "Polynucléaires et précurseurs granuleux"), ("Myélofibrose primitive", "Fibrose médullaire"))))
C(Carte("smp-physio", "317-02", "mecanismes", "Bases moléculaires des SMP", "match", 2,
    "Associez chaque syndrome myéloprolifératif à son anomalie moléculaire caractéristique.",
    ["LMC → BCR-ABL"],
    ["Tyrosine kinase", "JAK2"],
    "Physiopathologie",
    "LMC : translocation t(9;22) formant le chromosome Philadelphie, créant le gène de fusion BCR-ABL1 qui code une tyrosine kinase constitutivement active (cible des inhibiteurs de tyrosine kinase). PV : mutation JAK2 V617F (plus de 95 %) ou de l’exon 12, activant la voie de signalisation des récepteurs des cytokines (EPO) indépendamment du ligand. TE : JAK2 V617F (50-60 %), CALR (25-30 %), MPL (récepteur de la thrombopoïétine, 5 %), triple négative pour le reste.",
    SFH, saisie=appariement(("Leucémie myéloïde chronique", "BCR-ABL1"), ("Polyglobulie de Vaquez", "JAK2 V617F dans plus de 95 %"), ("Thrombocytémie essentielle", "JAK2, CALR ou MPL"))))
C(Carte("smp-pv-clinique", "317-03", "signes", "Signes de polyglobulie de Vaquez", "multi", 1,
    "Quels signes cliniques évoquent une polyglobulie de Vaquez ?",
    ["Érythrose, prurit aquagénique, splénomégalie, thrombose"],
    ["Eau chaude", "Rate"],
    "Signes cliniques de la PV",
    "PV : érythrose faciale et palmaire, prurit à l’eau (aquagénique, après la douche), signes d’hyperviscosité (céphalées, vertiges, acouphènes, troubles visuels), HTA, splénomégalie (environ un tiers, elle oriente vers un SMP face à une polyglobulie secondaire), thromboses artérielles et veineuses, parfois de localisation inhabituelle (Budd-Chiari, thrombose porte), érythromélalgie. Circonstances de découverte : hémogramme systématique, thrombose. Devant une thrombose splanchnique, rechercher JAK2 même si l’hémogramme est normal.",
    SFH, saisie=multiple("+Prurit après la douche", "+Érythrose faciale", "+Splénomégalie", "+Thrombose des veines sus-hépatiques", "Adénopathies diffuses", "Ictère franc")))
C(Carte("smp-cliniques", "317-03", "signes", "Circonstances diagnostiques de LMC et TE", "sort", 2,
    "Classez chaque circonstance : plutôt LMC ou thrombocytémie essentielle ?",
    ["Splénomégalie volumineuse → LMC"],
    ["Rate", "Érythromélalgie"],
    "Circonstances de LMC et de TE",
    "LMC : découverte fortuite sur un hémogramme dans environ la moitié des cas, splénomégalie souvent volumineuse (pesanteur de l’hypocondre gauche), asthénie, amaigrissement, plus rarement leucostase. TE : découverte fortuite d’une thrombocytose, thromboses artérielles ou veineuses, érythromélalgie (brûlures des extrémités soulagées par l’aspirine), troubles microcirculatoires (céphalées, troubles visuels), hémorragies paradoxales si plaquettes très élevées (> 1 000 à 1 500 G/L, Willebrand acquis), splénomégalie modérée et rare. Évolution : myélofibrose, leucémie aiguë, ou acutisation de la LMC.",
    SFH, saisie=tri("LMC", "Thrombocytémie essentielle",
        a=["Splénomégalie volumineuse", "Hyperleucocytose de découverte fortuite", "Risque d’acutisation en leucémie aiguë"],
        b=["Érythromélalgie soulagée par l’aspirine", "Saignements si plaquettes très élevées", "Thrombose avec plaquettes à 800 G/L"])))
C(Carte("smp-biologie", "317-04", "biologie", "Hémogramme des SMP", "match", 2,
    "Associez chaque hémogramme au syndrome myéloprolifératif évoqué.",
    ["Myélémie, basophilie → LMC"],
    ["Myélémie", "Hématocrite"],
    "Anomalies biologiques",
    "LMC : hyperleucocytose à polynucléaires neutrophiles (souvent > 50 G/L) avec myélémie équilibrée (myélocytes, métamyélocytes, sans hiatus), basophilie, thrombocytose fréquente ; confirmation par biologie moléculaire (BCR-ABL dans le sang) et caryotype médullaire. PV : hémoglobine > 16,5 g/dL (homme) ou 16 g/dL (femme), hématocrite > 49 % ou 48 %, souvent hyperleucocytose et thrombocytose associées ; EPO sérique basse. TE : thrombocytose persistante > 450 G/L, après élimination d’une carence martiale, d’un syndrome inflammatoire et d’une splénectomie. Myélofibrose : érythromyélémie et hématies en larme (dacryocytes).",
    OMS, saisie=appariement(("Hyperleucocytose avec myélémie et basophilie", "Leucémie myéloïde chronique"), ("Hémoglobine à 19 g/dL, EPO basse", "Polyglobulie de Vaquez"), ("Plaquettes à 900 G/L persistantes", "Thrombocytémie essentielle"), ("Hématies en larme et érythromyélémie", "Myélofibrose primitive"))))
C(Carte("smp-itk", "317-05", "medicaments", "Inhibiteurs de tyrosine kinase", "truefalse", 2,
    "Pronostic et traitement des syndromes myéloprolifératifs : vrai ou faux ?",
    ["Imatinib : survie proche de la normale"],
    ["Imatinib", "BCR-ABL"],
    "Pronostic transformé",
    "L’imatinib (inhibiteur de la tyrosine kinase BCR-ABL, années 2000) a transformé le pronostic de la LMC : l’espérance de vie des patients en réponse est proche de celle de la population générale ; suivi par la quantification du transcrit BCR-ABL ; arrêt possible chez certains patients en réponse moléculaire profonde prolongée. Inhibiteurs de 2e génération : dasatinib, nilotinib. Dans les SMP Philadelphie négatifs, le ruxolitinib (inhibiteur de JAK1/2) améliore les symptômes et la splénomégalie de la myélofibrose. PV et TE : saignées, aspirine, hydroxyurée ou interféron selon le risque thrombotique.",
    SFH, saisie=vrai_faux("V L’imatinib cible la tyrosine kinase BCR-ABL | L’imatinib cible JAK2", "V L’espérance de vie d’une LMC en réponse est proche de la normale | L’espérance de vie d’une LMC en réponse est très réduite", "V Le suivi de la LMC repose sur la quantification de BCR-ABL | Le suivi de la LMC repose sur la ponction médullaire annuelle", "F L’allogreffe reste le traitement de première ligne de la LMC | Les inhibiteurs de tyrosine kinase sont la première ligne de la LMC", "F Le ruxolitinib cible BCR-ABL | Le ruxolitinib cible JAK2")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "smp-definition": "edn-317-01-v58",
    "smp-physio": "lot-317-02",
    "smp-pv-clinique": "lot-317-03",
    "smp-biologie": "lot-317-04",
    "smp-itk": "lot-317-05"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("smp-v-prurit", "317-03", "signes", "Clinique de la polyglobulie de Vaquez", "single", 6,
    "Prurit après la douche, érythrose, splénomégalie. Diagnostic ?",
    ["Polyglobulie de Vaquez"],
    ["Bain", "JAK2", "Visage rouge"],
    "Myéloprolifératif",
    "Polyglobulie de Vaquez : érythrose faciale, prurit aquagénique, splénomégalie, thromboses, érythromélalgie. LMC : splénomégalie volumineuse, hyperleucocytose. Thrombocytémie essentielle : thromboses ou hémorragies, souvent découverte fortuite d’une thrombocytose.",
    SFH, saisie=unique("+Polyglobulie de Vaquez", "Urticaire au froid", "Thrombocytémie", "Mastocytose")))
C(Carte("smp-v-def", "317-01", "maladies", "Définition des syndromes myéloprolifératifs", "truefalse", 6,
    "Prolifération dans les syndromes myéloprolifératifs : vrai ou faux ?",
    ["Prolifération clonale de cellules matures"],
    ["Clone", "Maturation", "Lignée"],
    "Classification",
    "Syndromes myéloprolifératifs : prolifération clonale d’une cellule souche hématopoïétique, avec cellules matures en excès : LMC (BCR-ABL, granuleux), polyglobulie de Vaquez (globules rouges, JAK2), thrombocytémie essentielle (plaquettes), myélofibrose primitive.",
    OMS, saisie=vrai_faux("V Les cellules produites sont matures | Les cellules produites sont des blastes",
                          "V La prolifération est clonale | La prolifération est polyclonale réactionnelle",
                          "F La LMC touche surtout la lignée plaquettaire | La LMC touche surtout la lignée granuleuse")))
C(Carte("smp-v-lmc", "317-04", "biologie", "Biologie de la LMC", "single", 6,
    "Hyperleucocytose à 120 G/L avec myélémie et basophilie. Diagnostic ?",
    ["Leucémie myéloïde chronique"],
    ["Philadelphie", "BCR-ABL", "Rate"],
    "Myélémie",
    "Biologie : LMC (hyperleucocytose avec myélémie, basophilie, thrombocytose fréquente, transcrit BCR-ABL), polyglobulie de Vaquez (hématocrite élevé, mutation JAK2), thrombocytémie essentielle (plaquettes > 450 G/L, JAK2, CALR ou MPL).",
    SFH, saisie=unique("+Leucémie myéloïde chronique", "Leucémie aiguë myéloïde", "Réaction leucémoïde", "Lymphome")))
C(Carte("smp-w-te", "317-03", "signes", "Thrombocytémie essentielle", "single", 6,
    "Thrombocytémie essentielle : complication révélatrice classique ?",
    ["Érythromélalgie"],
    ["Brûlure des extrémités", "Microcirculation", "Aspirine"],
    "Signe microcirculatoire",
    "Thrombocytémie essentielle : plaquettes > 450 G/L persistantes, découverte fortuite, thromboses artérielles ou veineuses, érythromélalgie (brûlures rouges des extrémités, sensible à l’aspirine), hémorragies si plaquettes très élevées. Mutations JAK2, CALR ou MPL.",
    SFH, saisie=unique("+Érythromélalgie", "Ictère", "Adénopathies diffuses", "Hépatomégalie douloureuse fébrile")))
C(Carte("smp-w-pv", "317-03", "biologie", "Polyglobulie de Vaquez", "single", 6,
    "Polyglobulie de Vaquez : mutation retrouvée dans plus de 95 % des cas ?",
    ["JAK2 V617F"],
    ["Kinase", "Moléculaire", "Diagnostic"],
    "Marqueur moléculaire",
    "Polyglobulie de Vaquez : érythrose, prurit à l’eau, splénomégalie, thromboses ; hémoglobine ou hématocrite élevés, mutation JAK2 (V617F ≈ 95 %, exon 12 sinon), EPO sérique basse. Traitement : saignées, aspirine, hydroxyurée si haut risque.",
    OMS, saisie=unique("+JAK2 V617F", "BCR-ABL", "CALR", "t(15;17)")))
C(Carte("smp-w-lmc", "317-03", "signes", "Leucémie myéloïde chronique", "single", 6,
    "Leucémie myéloïde chronique : signe clinique le plus fréquent ?",
    ["Splénomégalie"],
    ["Pesanteur", "Hypochondre gauche", "Volumineuse"],
    "Examen abdominal",
    "LMC : découverte souvent fortuite (hyperleucocytose), splénomégalie fréquente parfois volumineuse, asthénie ; hémogramme : hyperleucocytose avec myélémie, basophilie ; transcrit BCR-ABL (chromosome de Philadelphie).",
    SFH, saisie=unique("+Splénomégalie", "Adénopathies superficielles diffuses", "Purpura", "Ictère cutanéomuqueux")))
C(Carte("smp-w-def", "317-01", "maladies", "Définition", "single", 6,
    "Syndrome myéloprolifératif : définition ?",
    ["Prolifération clonale myéloïde à maturation conservée"],
    ["Cellule souche", "Lignées", "Excès"],
    "Mécanisme",
    "Syndromes myéloprolifératifs : hémopathies clonales de la cellule souche avec prolifération excessive d’une ou plusieurs lignées myéloïdes, sans blocage de maturation (≠ leucémie aiguë). Classification OMS : LMC (BCR-ABL+) et SMP BCR-ABL négatifs (Vaquez, thrombocytémie essentielle, myélofibrose primitive).",
    OMS, saisie=unique("+Prolifération clonale myéloïde à maturation conservée", "Blocage de maturation", "Aplasie médullaire", "Infiltration lymphoïde")))
C(Carte("smp-w-class", "317-01", "maladies", "Classification", "single", 6,
    "Syndrome myéloprolifératif défini par le chromosome de Philadelphie ?",
    ["Leucémie myéloïde chronique"],
    ["t(9;22)", "BCR-ABL", "Transcrit"],
    "Marqueur cytogénétique",
    "Le chromosome de Philadelphie, translocation t(9;22) produisant le gène de fusion BCR-ABL, définit la LMC. Les autres SMP (Vaquez, TE, myélofibrose) sont BCR-ABL négatifs et portent des mutations JAK2, CALR ou MPL.",
    OMS, saisie=unique("+Leucémie myéloïde chronique", "Polyglobulie de Vaquez avec prurit", "Thrombocytémie essentielle", "Myélofibrose primitive avec splénomégalie")))
C(Carte("smp-w-itk", "317-05", "medicaments", "Pronostic et inhibiteurs de tyrosine kinase", "single", 6,
    "LMC en phase chronique : traitement de première ligne ?",
    ["Inhibiteur de tyrosine kinase"],
    ["Imatinib", "Oral", "BCR-ABL"],
    "Thérapie ciblée",
    "LMC : les inhibiteurs de tyrosine kinase (imatinib, puis dasatinib, nilotinib) ont transformé le pronostic : espérance de vie proche de la population générale en réponse moléculaire. Suivi par quantification du transcrit BCR-ABL.",
    SFH, saisie=unique("+Inhibiteur de tyrosine kinase", "Allogreffe d’emblée", "Saignées", "Chimiothérapie intensive")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("smp-x-pv1", "317-03", "signes", "Polyglobulie de Vaquez", "truefalse", 5,
    "Polyglobulie de Vaquez : vrai ou faux ?",
    ["Vrai"],
    ["Rate", "Thrombose", "Mutation"],
    "Circonstances",
    "Une splénomégalie oriente vers un syndrome myéloprolifératif face à une polyglobulie secondaire. Les thromboses sont parfois de localisation inhabituelle (Budd-Chiari, veine porte) : y rechercher JAK2 même si l’hémogramme est normal. JAK2 V617F dans plus de 95 % des cas, exon 12 sinon.",
    SFH, saisie=vrai_faux("V Une splénomégalie oriente vers un syndrome myéloprolifératif | Une splénomégalie oriente vers une polyglobulie secondaire",
                         "V Un syndrome de Budd-Chiari fait rechercher JAK2 | Un syndrome de Budd-Chiari écarte un syndrome myéloprolifératif",
                         "V L’exon 12 de JAK2 est recherché si V617F absente | L’exon 12 de JAK2 est recherché en premier")))
C(Carte("smp-x-pv2", "317-03", "signes", "Polyglobulie de Vaquez", "multi", 5,
    "Polyglobulie de Vaquez : signes liés à l’hyperviscosité ?",
    ["Céphalées", "Troubles visuels", "Vertiges", "Acouphènes"],
    ["Viscosité", "Microcirculation", "Hématocrite"],
    "Sémiologie",
    "Polyglobulie de Vaquez : érythrose, prurit aquagénique, splénomégalie, thromboses artérielles ou veineuses, et signes d’hyperviscosité (céphalées, vertiges, acouphènes, troubles visuels).",
    SFH, saisie=multiple("+Céphalées", "+Troubles visuels", "+Vertiges", "+Acouphènes", "Ictère", "Ascite")))
C(Carte("smp-x-te1", "317-03", "seuils", "Thrombocytémie essentielle", "match", 5,
    "Thrombocytémie essentielle : associe chaque seuil plaquettaire à sa signification.",
    ["> 450 G/L persistantes : diagnostic évoqué"],
    ["Plaquettes", "Hémostase", "Saignement"],
    "Seuils",
    "Thrombocytémie essentielle : plaquettes > 450 G/L persistantes ; au-delà de 1 000 à 1 500 G/L, risque hémorragique par Willebrand acquis. Érythromélalgie (brûlures rouges des extrémités) ; aspirine, hydroxyurée si haut risque.",
    SFH, saisie=appariement(("> 450 G/L persistantes", "Seuil diagnostique"), ("> 1 000 à 1 500 G/L", "Willebrand acquis"), ("Haut risque thrombotique", "Hydroxyurée"))))
C(Carte("smp-x-te2", "317-03", "signes", "Thrombocytémie essentielle", "single", 5,
    "Brûlures rouges et chaudes des extrémités soulagées par l’aspirine : nom du signe ?",
    ["Érythromélalgie"],
    ["Microcirculation", "Plaquettes", "Pieds"],
    "Signe typique",
    "L’érythromélalgie (brûlures rouges et chaudes des extrémités, soulagées par l’aspirine) est un signe classique de thrombocytémie essentielle, par occlusions microvasculaires plaquettaires.",
    SFH, saisie=unique("+Érythromélalgie", "Phénomène de Raynaud", "Acrocyanose", "Livedo réticulaire")))
C(Carte("smp-x-lm1", "317-03", "signes", "Leucémie myéloïde chronique", "truefalse", 5,
    "Leucémie myéloïde chronique : vrai ou faux ?",
    ["Vrai"],
    ["Découverte", "Rate", "Myélémie"],
    "Circonstances",
    "La LMC est souvent découverte sur un hémogramme systématique (hyperleucocytose à polynucléaires avec myélémie, basophilie) ; la splénomégalie, parfois volumineuse, donne une pesanteur de l’hypocondre gauche. Diagnostic : BCR-ABL (chromosome de Philadelphie).",
    SFH, saisie=vrai_faux("V Elle est souvent découverte sur un hémogramme systématique | Elle est souvent révélée par une hémorragie",
                         "V La splénomégalie donne une pesanteur de l’hypocondre gauche | La splénomégalie donne une douleur de l’hypocondre droit",
                         "V Une myélémie est présente | Une blastose majoritaire est habituelle")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("smp-u-bio1", "317-04", "biologie", "Biologie de la LMC", "single", 5,
    "Suspicion de leucémie myéloïde chronique : examen de confirmation ?",
    ["Recherche de BCR-ABL1"],
    ["Biologie moléculaire", "Sang", "Translocation 9;22"],
    "Confirmation",
    "LMC : hyperleucocytose à polynucléaires neutrophiles avec myélémie équilibrée, basophilie, splénomégalie ; confirmation par biologie moléculaire (BCR-ABL) et caryotype médullaire (chromosome Philadelphie).",
    SFH, saisie=unique("+Recherche de BCR-ABL1", "Mutation JAK2 V617F sur sang total", "Mutation JAK2 V617F", "Biopsie ostéomédullaire")))
C(Carte("smp-u-bio2", "317-04", "seuils", "Polyglobulie de Vaquez", "single", 5,
    "Polyglobulie de Vaquez (OMS) : seuil d’hémoglobine chez l’homme ?",
    ["> 16,5 g/dL"],
    ["JAK2", "Hématocrite", "Sexe"],
    "Critère majeur",
    "PV (OMS) : hémoglobine > 16,5 g/dL chez l’homme (> 16 g/dL chez la femme) ou hématocrite élevé, mutation JAK2 ; la TE se discute après élimination d’une carence martiale (thrombocytose réactionnelle).",
    OMS, saisie=unique("+> 16,5 g/dL", "> 13 g/dL", "> 14 g/dL", "> 20,5 g/dL")))
C(Carte("smp-u-def1", "317-01", "maladies", "Définition des SMP", "truefalse", 5,
    "Syndromes myéloprolifératifs : vrai ou faux ?",
    ["Clonaux, chroniques, avec maturation"],
    ["Cellule souche", "Lignée", "Classification"],
    "Définition",
    "Les SMP sont des hémopathies malignes chroniques liées à l’atteinte clonale d’une cellule souche hématopoïétique, entraînant une prolifération excessive d’une ou plusieurs lignées avec maturation conservée, contrairement aux leucémies aiguës ; on oppose le SMP Philadelphie positif (LMC, gène de fusion BCR-ABL) aux SMP Philadelphie négatifs (PV, TE, myélofibrose).",
    OMS, saisie=vrai_faux("V La maturation des cellules est conservée | La maturation est bloquée comme dans les leucémies aiguës",
                          "V La LMC est le SMP Philadelphie positif | La polyglobulie de Vaquez est Philadelphie positive",
                          "V Ce sont des hémopathies clonales | Ce sont des proliférations réactionnelles")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("smp-b-phy1", "317-02", "maladies", "LMC", "single", 4,
    "LMC : anomalie moléculaire ?",
    ["BCR-ABL1"],
    ["Philadelphie", "9;22"],
    "Gène",
    "LMC : translocation t(9;22) formant le chromosome Philadelphie, créant le gène de fusion BCR-ABL1 qui code une tyrosine kinase constitutivement active, cible des inhibiteurs de tyrosine kinase (imatinib). PV : JAK2 V617F (> 95 %), activant la voie de signalisation des récepteurs des cytokines. TE : JAK2, CALR ou MPL, triple négative pour le reste.",
    SFH, saisie=unique("+BCR-ABL1", "JAK2 V617F", "CALR", "PML-RARA")))
C(Carte("smp-b-phy2", "317-02", "maladies", "Polyglobulie de Vaquez", "single", 4,
    "Maladie de Vaquez : mutation dans plus de 95 % des cas ?",
    ["JAK2 V617F"],
    ["Cytokines", "Signalisation"],
    "Gène",
    "La PV porte la mutation JAK2 V617F (ou exon 12) dans plus de 95 % des cas, activant la voie des récepteurs des cytokines (EPO).",
    OMS, saisie=unique("+JAK2 V617F", "BCR-ABL1", "MPL", "FLT3")))
C(Carte("smp-b-phy3", "317-02", "maladies", "Thrombocytémie essentielle", "multiple", 5,
    "Thrombocytémie essentielle : mutations motrices ?",
    ["JAK2", "CALR", "MPL"],
    ["Triple négative", "Exclusives"],
    "Gènes",
    "TE : JAK2 (≈ 55 %), CALR (≈ 25 %), MPL (≈ 5 %), mutuellement exclusives ; triple négative pour le reste.",
    OMS, saisie=multiple("+JAK2", "+CALR", "+MPL", "BCR-ABL1", "NPM1")))
C(Carte("smp-b-phy4", "317-02", "prises-en-charge", "Cible des ITK", "single", 5,
    "Imatinib : cible ?",
    ["Tyrosine kinase BCR-ABL1"],
    ["LMC", "Constitutive"],
    "Cible",
    "Les inhibiteurs de tyrosine kinase (imatinib, dasatinib, nilotinib) ciblent la kinase BCR-ABL1 constitutivement active de la LMC.",
    SFH, saisie=unique("+Tyrosine kinase BCR-ABL1", "Récepteur de l’EPO", "Protéine JAK2 mutée", "Récepteur CD20")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("smp-r-itk1", "317-05", "medicaments", "Traitement ciblé des SMP", "match", 5,
    "Associer syndrome myéloprolifératif et traitement ciblé",
    ["Associer"],
    ["Kinase", "Philadelphie"],
    "Pronostic transformé",
    "LMC : les inhibiteurs de tyrosine kinase de BCR-ABL (imatinib, années 2000) ont transformé le pronostic (espérance de vie proche de la normale), arrêt possible chez certains patients en réponse moléculaire profonde prolongée. SMP Philadelphie négatifs : hydroxyurée ou interféron selon le risque thrombotique, inhibiteur de JAK1/2 (ruxolitinib) dans la myélofibrose.",
    SFH, saisie=appariement(("LMC", "Imatinib"), ("Myélofibrose", "Ruxolitinib"), ("Polyglobulie de Vaquez à haut risque", "Hydroxyurée"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("smp-c-bio1", "317-04", "biologie", "Biologie des syndromes myéloprolifératifs", "match", 3,
    "Syndrome myéloprolifératif et anomalie : appariez.",
    ["Appariement"],
    ["Hémogramme", "Moelle"],
    "Diagnostic",
    "LMC : hyperleucocytose à polynucléaires neutrophiles avec myélémie équilibrée, transcrit BCR-ABL (biologie moléculaire) et caryotype médullaire (chromosome Philadelphie). PV : hématocrite > 49 % chez l’homme, JAK2 V617F. TE : thrombocytose > 450 G/L, se discute après élimination d’une carence martiale et d’un syndrome inflammatoire.",
    SFH, saisie=appariement(("LMC", "BCR-ABL"), ("Polyglobulie de Vaquez", "JAK2 V617F"), ("Thrombocytémie essentielle", "Plaquettes > 450 G/L"))))
C(Carte("smp-c-bio2", "317-04", "biologie", "Myélémie équilibrée", "unique", 3,
    "Hyperleucocytose à neutrophiles avec myélémie équilibrée : diagnostic ?",
    ["Leucémie myéloïde chronique"],
    ["Hémogramme", "Myélémie"],
    "Orientation",
    "Une hyperleucocytose à polynucléaires neutrophiles avec myélémie équilibrée évoque une LMC, confirmée par biologie moléculaire (BCR-ABL) et caryotype médullaire.",
    SFH, saisie=unique("+Leucémie myéloïde chronique", "Leucémie aiguë", "Myélome", "Lymphome")))
C(Carte("smp-c-bio3", "317-04", "biologie", "Thrombocytose réactionnelle", "multiple", 3,
    "Thrombocytose : causes réactionnelles à éliminer avant la TE ?",
    ["Carence martiale", "Syndrome inflammatoire", "Asplénie"],
    ["Plaquettes", "Démarche"],
    "Diagnostic différentiel",
    "La thrombocytémie essentielle se discute après élimination d’une carence martiale, d’un syndrome inflammatoire, d’une asplénie ou d’un cancer.",
    SFH, saisie=multiple("+Carence martiale", "+Syndrome inflammatoire", "+Asplénie", "Hypothyroïdie", "Hyperkaliémie")))
C(Carte("smp-c-bio4", "317-04", "seuils", "Hématocrite de la polyglobulie", "unique", 3,
    "Polyglobulie chez l’homme (OMS) : seuil d’hématocrite ?",
    ["> 49 %"],
    ["Globules rouges", "Seuil"],
    "Critère",
    "Polyglobulie : hématocrite > 49 % chez l’homme (> 48 % chez la femme) ou hémoglobine > 16,5 g/dL chez l’homme.",
    OMS, saisie=unique("+> 49 %", "> 39 %", "> 60 %", "> 30 %")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("smp-u2-phy1", "317-02", "mecanismes", "Physiopathologie des syndromes myéloprolifératifs", "match", 3,
    "Associer chaque syndrome myéloprolifératif à son anomalie moléculaire principale.",
    ["Appariement"],
    ["Kinase", "Myéloprolifératif"],
    "Mutation",
    "LMC : translocation t(9;22) formant le chromosome Philadelphie, créant le gène de fusion BCR-ABL1 qui code une tyrosine kinase constitutivement active ; les inhibiteurs de tyrosine kinase (imatinib) ciblent la kinase BCR-ABL1. Polyglobulie de Vaquez : JAK2 V617F (> 95 %), activant la voie de signalisation des récepteurs des cytokines. TE : JAK2, CALR ou MPL, triple négative pour le reste.",
    SFH, saisie=appariement(("LMC", "BCR-ABL1"), ("Polyglobulie de Vaquez", "JAK2 V617F dans plus de 95 %"), ("Thrombocytémie essentielle", "JAK2, CALR ou MPL"))))

# --- couverture 2026-12 (vague 36) ---
C(Carte("smp-d3-bio1", "317-04", "biologie", "SMP : hémogramme", "match", 2,
    "Hémogramme et syndrome myéloprolifératif : appariez.",
    ["Appariement"],
    ["Sang", "Myéloprolifératif"],
    "Hémogrammes",
    "Anomalies biologiques au diagnostic : LMC : hyperleucocytose à neutrophiles avec myélémie équilibrée, basophilie, thrombocytose fréquente ; maladie de Vaquez : hémoglobine > 16,5 g/dL ou hématocrite > 49 % chez l’homme, souvent thrombocytose et hyperleucocytose ; thrombocytémie essentielle : plaquettes ≥ 450 G/L persistantes après élimination d’une thrombocytose réactionnelle (carence martiale, inflammation, splénectomie).",
    SFH, saisie=appariement(("Myélémie et basophilie", "Leucémie myéloïde chronique"), ("Hématocrite > 49 % chez l’homme", "Maladie de Vaquez"), ("Plaquettes ≥ 450 G/L isolées", "Thrombocytémie essentielle"))))
C(Carte("smp-d3-mol1", "317-02", "mecanismes", "SMP : physiopathologie", "truefalse", 2,
    "Syndromes myéloprolifératifs, physiopathologie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Moelle", "Mutation"],
    "Mécanismes",
    "LMC : translocation t(9;22) (chromosome Philadelphie) créant le gène de fusion BCR-ABL1, tyrosine kinase constitutivement active (cible de l’imatinib) ; maladie de Vaquez : mutation JAK2 V617F (> 95 %) ou de l’exon 12 ; TE : JAK2 (≈ 60 %), CALR, MPL ; activation constitutive de la voie JAK-STAT, prolifération indépendante des facteurs de croissance.",
    SFH, saisie=vrai_faux("V Chromosome Philadelphie dans la LMC | Chromosome Philadelphie dans la TE", "V Voie JAK-STAT activée | Voie JAK-STAT inhibée", "F JAK2 absent dans la TE | JAK2 dans 60 % des TE")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("smp-i3-bio1", "317-04", "biologie", "Néoplasies myéloprolifératives : biologie", "match", 3,
    "Associer chaque anomalie biologique à la néoplasie myéloproliférative",
    ["Appariement"],
    ["Sang", "Moelle"],
    "NMP",
    "LMC : hyperleucocytose à polynucléaires neutrophiles avec myélémie équilibrée, chromosome Philadelphie (caryotype médullaire, BCR-ABL en biologie moléculaire) ; polyglobulie de Vaquez : hématocrite > 48 % chez la femme (49 % chez l’homme), JAK2 ; thrombocytémie essentielle : plaquettes ≥ 450 G/L persistantes après élimination d’une thrombocytose réactionnelle et d’une carence martiale.",
    SFH, saisie=appariement(("Myélémie équilibrée", "Leucémie myéloïde chronique"), ("Hématocrite > 48 % chez la femme", "Polyglobulie de Vaquez"), ("Plaquettes ≥ 450 G/L persistantes", "Thrombocytémie essentielle"))))

# --- couverture 2026-12 (vague 50) ---
C(Carte("smp-r3-te1", "317-01", "biologie", "Thrombocytémie essentielle : mutations", "multiple", 2,
    "Thrombocytémie essentielle : mutations conductrices possibles ?",
    ["JAK2", "CALR", "MPL"],
    ["Plaquettes", "Génétique"],
    "Mutations",
    "Les syndromes myéloprolifératifs sont des hémopathies malignes chroniques liées à l’atteinte clonale d’une cellule souche hématopoïétique entraînant une prolifération excessive d’une ou plusieurs lignées ; la LMC est définie par le chromosome de Philadelphie produisant le gène de fusion BCR-ABL ; les SMP non LMC portent des mutations JAK2 (quasi constante dans la maladie de Vaquez), CALR ou MPL (thrombocytémie essentielle, myélofibrose primitive).",
    SFH, saisie=multiple("+JAK2", "+CALR", "+MPL", "BCR-ABL", "PML-RARA")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-317-01", "317-01", "maladies", "Syndromes myéloprolifératifs", "unique", 5,
    "Quelle anomalie génétique définit la leucémie myéloïde chronique ?",
    ["Chromosome Philadelphie"],
    ["BCR::ABL1", "Tyrosine kinase"],
    "Diagnostic",
    "t(9;22) : fusion BCR::ABL1.",
    ("OMS · Arber DA et al. The 2016 revision to the WHO classification of myeloid neoplasms. Blood 2016;127:2391-405", "https://doi.org/10.1182/blood-2016-03-643544"), saisie=unique("+Chromosome Philadelphie", "Trisomie 8 isolée", "Délétion 5q", "Translocation 14;18")))
C(Carte("v70-317-02", "317-01", "maladies", "Syndromes myéloprolifératifs", "unique", 4,
    "Polyglobulie de Vaquez : quelle lignée prolifère surtout ?",
    ["Érythrocytaire"],
    ["Hématocrite élevé", "JAK2"],
    "Diagnostic",
    "Vaquez : globules rouges ; TE : plaquettes ; LMC : granuleux.",
    ("OMS · Arber DA et al. The 2016 revision to the WHO classification of myeloid neoplasms. Blood 2016;127:2391-405", "https://doi.org/10.1182/blood-2016-03-643544"), saisie=unique("+Érythrocytaire", "Plaquettaire seule", "Lymphocytaire", "Monocytaire")))
C(Carte("v70-317-03", "317-01", "maladies", "Syndromes myéloprolifératifs", "unique", 5,
    "Myélofibrose primitive : quelle forme de globule rouge au frottis ?",
    ["Dacryocyte"],
    ["Hématie en larme", "Érythromyélémie"],
    "Diagnostic",
    "Hématies en larme, érythromyélémie, grosse splénomégalie.",
    ("OMS · Arber DA et al. The 2016 revision to the WHO classification of myeloid neoplasms. Blood 2016;127:2391-405", "https://doi.org/10.1182/blood-2016-03-643544"), saisie=unique("+Dacryocyte", "Schizocyte", "Drépanocyte", "Sphérocyte")))
C(Carte("v70-317-04", "317-01", "etiologies", "Syndromes myéloprolifératifs", "unique", 5,
    "Polyglobulie : quel dosage hormonal sépare Vaquez d’une cause secondaire ?",
    ["Érythropoïétine"],
    ["Basse dans Vaquez", "Hypoxie"],
    "Biologie",
    "EPO basse : Vaquez ; normale ou haute : hypoxie, tumeur.",
    ("OMS · Arber DA et al. The 2016 revision to the WHO classification of myeloid neoplasms. Blood 2016;127:2391-405", "https://doi.org/10.1182/blood-2016-03-643544"), saisie=unique("+Érythropoïétine", "Thyroxine", "Aldostérone", "Parathormone")))
C(Carte("v70-317-05", "317-03", "complications", "Syndromes myéloprolifératifs", "unique", 4,
    "Polyglobulie de Vaquez : première complication à redouter ?",
    ["Thrombose"],
    ["Hyperviscosité", "Aspirine"],
    "Repère",
    "AVC, infarctus, thrombose veineuse : première cause de mortalité.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Thrombose", "Fracture", "Infection opportuniste", "Rupture de rate")))
C(Carte("v70-317-06", "317-03", "medicaments", "Syndromes myéloprolifératifs", "unique", 4,
    "Polyglobulie de Vaquez : quel hématocrite viser ?",
    ["< 45 %"],
    ["Saignées", "Risque thrombotique"],
    "Seuil",
    "Saignées pour maintenir l’hématocrite sous 45 %.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+< 45 %", "< 30 %", "< 55 %", "< 60 %")))
C(Carte("v70-317-07", "317-03", "etiologies", "Syndromes myéloprolifératifs", "unique", 5,
    "Thrombose des veines du foie chez une jeune femme : quelle hémopathie chercher ?",
    ["Syndrome myéloprolifératif"],
    ["JAK2", "Budd-Chiari"],
    "Étiologie",
    "Première cause de Budd-Chiari et de thrombose porte non cirrhotique.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Syndrome myéloprolifératif", "Myélome multiple", "Maladie de Waldenström", "Thalassémie")))
C(Carte("v70-317-08", "317-03", "medicaments", "Syndromes myéloprolifératifs", "unique", 5,
    "Thrombocytémie essentielle à haut risque : quel cytoréducteur ?",
    ["Hydroxyurée"],
    ["Plus de 60 ans ou thrombose", "Aspirine associée"],
    "Traitement",
    "Hydroxyurée (hydroxycarbamide) et aspirine à faible dose.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Hydroxyurée", "Méthotrexate", "Cisplatine", "Azathioprine")))
C(Carte("v70-317-09", "317-03", "biologie", "Syndromes myéloprolifératifs", "unique", 4,
    "LMC : quelle anomalie de l’hémogramme la révèle ?",
    ["Hyperleucocytose avec myélémie"],
    ["Polynucléaires", "Basophilie"],
    "Biologie",
    "Leucocytose à neutrophiles, myélémie, basophilie, sans hiatus.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Hyperleucocytose avec myélémie", "Lymphocytose isolée", "Lymphocytose avec ombres de Gumprecht", "Hyperéosinophilie pure")))
C(Carte("v70-317-10", "317-05", "complications", "Syndromes myéloprolifératifs", "unique", 5,
    "LMC non traitée : quelle phase terminale ?",
    ["Acutisation"],
    ["Blastes", "Rare sous traitement"],
    "Complication",
    "Phase chronique, accélérée, puis crise blastique ; rare depuis l’imatinib.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Acutisation", "Rémission spontanée", "Fibrose cutanée", "Transformation en myélome")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-317-11", "317-01", "medicaments", "Leucémie myéloïde chronique", "unique", 5,
    "Leucémie myéloïde chronique : quelle classe a transformé le pronostic ?",
    ["Inhibiteur de tyrosine kinase"],
    ["Imatinib", "BCR-ABL"],
    "Traitement",
    "Survie quasi normale ; suivi par quantification de BCR-ABL.",
    ("OMS · Arber DA et al. The 2016 revision to the WHO classification of myeloid neoplasms. Blood 2016;127:2391-405", "https://doi.org/10.1182/blood-2016-03-643544"), saisie=unique("+Inhibiteur de tyrosine kinase", "Interféron", "Inhibiteur du protéasome", "Anthracycline")))
C(Carte("v70-317-12", "317-03", "medicaments", "Polyglobulie de Vaquez", "unique", 5,
    "Polyglobulie de Vaquez : quels deux traitements pour tous ?",
    ["Saignées et aspirine"],
    ["Hématocrite < 45 %", "Prévention des thromboses"],
    "Repère",
    "Cytoréducteur si plus de 60 ans ou antécédent de thrombose.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Saignées et aspirine", "Fer et folates", "Corticoïdes et plasma", "Héparine et AVK")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-317-13", "317-01", "biologie", "Syndromes myéloprolifératifs", "unique", 7,
    "Thrombocytémie : après JAK2 et CALR, quel gène chercher ?",
    ["MPL"],
    ["Récepteur de la thrombopoïétine", "Environ 5 %"],
    "Génétique",
    "Une forme « triple négative » existe aussi.",
    ("OMS · Arber DA et al. The 2016 revision to the WHO classification of myeloid neoplasms. Blood 2016;127:2391-405", "https://doi.org/10.1182/blood-2016-03-643544"), saisie=unique("+MPL", "MYC", "HFE", "TP53")))
C(Carte("v70-317-14", "317-01", "maladies", "Syndromes myéloprolifératifs", "unique", 7,
    "Prurit après la douche, visage rouge, Hb 19 g/dL : quelle maladie ?",
    ["Maladie de Vaquez"],
    ["JAK2 V617F", "Splénomégalie"],
    "Diagnostic",
    "Risque principal : la thrombose.",
    ("OMS · Arber DA et al. The 2016 revision to the WHO classification of myeloid neoplasms. Blood 2016;127:2391-405", "https://doi.org/10.1182/blood-2016-03-643544"), saisie=unique("+Maladie de Vaquez", "Maladie de Cushing", "Leucémie lymphoïde", "Thalassémie")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-317-15", "317-05", "medicaments", "Leucémie myéloïde chronique", "unique", 8,
    "LMC : à quelle condition tenter l’arrêt de l’inhibiteur ?",
    ["Réponse moléculaire profonde prolongée"],
    ["BCR::ABL1 indétectable", "Au moins 2 ans"],
    "Traitement",
    "Environ un patient sur deux reste sans traitement.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Réponse moléculaire profonde prolongée", "Rate non palpable", "Leucocytes normaux un mois", "Grossesse en cours")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-317-16", "317-01", "germes", "Syndrome myéloprolifératif", "unique", 7,
    "Thrombocytémie essentielle : quelle mutation après JAK2 ?",
    ["CALR"],
    ["Calréticuline", "MPL plus rare"],
    "Génétique",
    "Un quart des cas.",
    ("OMS · Arber DA et al. The 2016 revision to the WHO classification of myeloid neoplasms. Blood 2016;127:2391-405", "https://doi.org/10.1182/blood-2016-03-643544"), saisie=unique("+CALR", "BCR-ABL", "FLT3", "NPM1")))
C(Carte("v70-317-17", "317-01", "complications", "Syndrome myéloprolifératif", "unique", 7,
    "Polyglobulie de Vaquez : quelle hémopathie tardive redouter ?",
    ["Myélofibrose"],
    ["Splénomégalie croissante", "Leucémie aiguë possible"],
    "Complication",
    "Après 10 à 20 ans.",
    ("OMS · Arber DA et al. The 2016 revision to the WHO classification of myeloid neoplasms. Blood 2016;127:2391-405", "https://doi.org/10.1182/blood-2016-03-643544"), saisie=unique("+Myélofibrose", "Myélome", "Lymphome de Hodgkin", "Hémophilie")))
C(Carte("v71-317-01", "317-02", "mecanismes", "Cible de l’imatinib", "unique", 7,
    "Leucémie myéloïde chronique : quelle activité de la protéine BCR-ABL l’imatinib bloque-t-il ?",
    ["Tyrosine kinase"],
    ["Chromosome Philadelphie", "Transcrit suivi par PCR"],
    "Cible",
    "La fusion BCR-ABL, née de la translocation t(9;22), produit une enzyme active en permanence. Son inhibition a transformé le pronostic.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Tyrosine kinase", "Topoisomérase", "ADN polymérase", "Protéasome")))
C(Carte("v71-317-02", "317-03", "maladies", "EPO basse", "unique", 5,
    "Quelle maladie associe hématocrite élevé et EPO sérique basse ?",
    ["Polyglobulie de Vaquez"],
    ["JAK2 muté", "Prurit à l’eau"],
    "Maladie",
    "Une cause secondaire donne plutôt une EPO normale ou haute.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Polyglobulie de Vaquez", "Polyglobulie du BPCO", "Tumeur du rein", "Déshydratation")))
C(Carte("v71-317-03", "317-03", "signes", "Rate de la myélofibrose", "unique", 4,
    "Quel signe d’examen domine dans la myélofibrose ?",
    ["Splénomégalie"],
    ["Pesanteur du flanc gauche", "Parfois jusqu’au bassin"],
    "Signe",
    "L’hématopoïèse quitte la moelle pour cet organe.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Splénomégalie", "Adénopathies", "Purpura", "Goitre")))
C(Carte("v71-317-04", "317-03", "maladies", "Mutation JAK2", "unique", 5,
    "Quel groupe de maladies évoque une mutation JAK2 ?",
    ["Syndrome myéloprolifératif"],
    ["Vaquez, thrombocytémie, myélofibrose", "Sang suffisant"],
    "Groupe",
    "Une thrombose splanchnique peut révéler la mutation.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Syndrome myéloprolifératif", "Lymphome", "Myélome", "Leucémie aiguë lymphoblastique")))
C(Carte("v71-317-05", "317-03", "complications", "Trop de plaquettes", "unique", 4,
    "Plaquettes à 1 100 G/L par clone JAK2 : quel accident redouter ?",
    ["Thrombose"],
    ["Artères et veines", "Aspirine à faible dose"],
    "Accident",
    "Après 60 ans ou en cas d’antécédent, on ajoute l’hydroxyurée.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Thrombose", "Fracture", "Lithiase", "Infection")))
C(Carte("v71-317-06", "317-01", "maladies", "BCR-ABL", "unique", 1,
    "Transcrit BCR-ABL dans le sang : quelle hémopathie ?",
    ["Leucémie myéloïde chronique"],
    ["Basophilie", "Grosse rate"],
    "Hémopathie",
    "Imatinib et ses successeurs la contrôlent.",
    ("OMS · Arber DA et al. The 2016 revision to the WHO classification of myeloid neoplasms. Blood 2016;127:2391-405", "https://doi.org/10.1182/blood-2016-03-643544"), saisie=unique("+Leucémie myéloïde chronique", "Leucémie lymphoïde chronique", "Maladie de Vaquez", "Myélome")))
C(Carte("v71-317-07", "317-01", "mecanismes", "Un échange entre 9 et 22", "unique", 2,
    "Translocation entre les chromosomes 9 et 22 : quel nom porte le petit dérivé ?",
    ["Chromosome Philadelphie"],
    ["BCR-ABL", "FISH ou RT-PCR"],
    "Anomalie",
    "Il code une tyrosine kinase active en permanence.",
    ("OMS · Arber DA et al. The 2016 revision to the WHO classification of myeloid neoplasms. Blood 2016;127:2391-405", "https://doi.org/10.1182/blood-2016-03-643544"), saisie=unique("+Chromosome Philadelphie", "Corps de Barr", "Isochromosome X", "Chromosome en anneau")))
C(Carte("v71-317-08", "317-01", "maladies", "Trop de rouge dans les tubes", "unique", 1,
    "Mutation JAK2 V617F et hématocrite à 58 % : quelle maladie ?",
    ["Maladie de Vaquez"],
    ["Saignées", "Aspirine"],
    "Maladie",
    "Le but est un hématocrite sous 45 %.",
    ("OMS · Arber DA et al. The 2016 revision to the WHO classification of myeloid neoplasms. Blood 2016;127:2391-405", "https://doi.org/10.1182/blood-2016-03-643544"), saisie=unique("+Maladie de Vaquez", "Thalassémie mineure", "Polyglobulie du fumeur", "Maladie de Cushing")))
C(Carte("v71-317-09", "317-01", "complications", "La moelle qui durcit", "unique", 2,
    "Vaquez ancien, grosse rate et cytopénies : quelle évolution ?",
    ["Myélofibrose"],
    ["Dacryocytes", "Moelle impossible à aspirer"],
    "Évolution",
    "L’autre évolution redoutée est la leucémie aiguë.",
    ("OMS · Arber DA et al. The 2016 revision to the WHO classification of myeloid neoplasms. Blood 2016;127:2391-405", "https://doi.org/10.1182/blood-2016-03-643544"), saisie=unique("+Myélofibrose", "Amylose AL", "Lymphome splénique", "Drépanocytose")))
C(Carte("v71-317-10", "317-01", "medicaments", "Une révolution en comprimés", "unique", 1,
    "Imatinib : à quelle classe appartient-il ?",
    ["Inhibiteur de tyrosine kinase"],
    ["BCR-ABL bloqué", "Prise orale"],
    "Classe",
    "La survie rejoint presque celle de la population générale.",
    ("OMS · Arber DA et al. The 2016 revision to the WHO classification of myeloid neoplasms. Blood 2016;127:2391-405", "https://doi.org/10.1182/blood-2016-03-643544"), saisie=unique("+Inhibiteur de tyrosine kinase", "Anticorps monoclonal anti-CD20", "Agent alkylant", "Inhibiteur du protéasome")))
C(Carte("v71-317-11", "317-01", "signes", "Une larme au frottis", "unique", 2,
    "Globule rouge en forme de larme : quel terme ?",
    ["Dacryocyte"],
    ["Fibrose de la moelle", "Érythromyélémie"],
    "Terme",
    "On le voit quand la moelle est envahie ou fibreuse.",
    ("OMS · Arber DA et al. The 2016 revision to the WHO classification of myeloid neoplasms. Blood 2016;127:2391-405", "https://doi.org/10.1182/blood-2016-03-643544"), saisie=unique("+Dacryocyte", "Schizocyte", "Drépanocyte", "Acanthocyte")))
C(Carte("v71-317-12", "317-05", "prises-en-charge", "Oser arrêter", "unique", 8,
    "Imatinib depuis six ans, BCR::ABL1 indétectable : quelle condition pour s’en passer ?",
    ["Une réponse moléculaire profonde prolongée"],
    ["Suivi PCR mensuel", "Moitié sans rechute"],
    "Condition",
    "Une reprise du traitement restaure presque toujours la réponse.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Une réponse moléculaire profonde prolongée", "Une rémission hématologique seule", "Une splénectomie préalable", "Une greffe autologue")))
C(Carte("v71-317-13", "317-03", "seuils", "Un sang moins épais", "unique", 4,
    "Vaquez et saignées : quelle cible d’hématocrite ?",
    ["< 45 %"],
    ["Aspirine associée", "Moins de thromboses"],
    "Cible",
    "Un essai a montré quatre fois moins d’accidents vasculaires.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+< 45 %", "< 25 %", "< 55 %", "< 65 %")))
C(Carte("v71-317-14", "317-03", "biologie", "Un hémogramme qui parle", "unique", 4,
    "Quel hémogramme fait découvrir une LMC sans aucun symptôme ?",
    ["Hyperleucocytose avec myélémie"],
    ["Basophilie", "Chromosome Philadelphie"],
    "Hémogramme",
    "La splénomégalie donne une pesanteur à gauche.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Hyperleucocytose avec myélémie", "Neutropénie avec monocytose", "Lymphopénie avec anémie", "Pancytopénie avec blastes")))
C(Carte("v71-317-15", "317-05", "medicaments", "La révolution des années 2000", "unique", 6,
    "BCR-ABL1 positif : quelle classe prescrire d’abord ?",
    ["Inhibiteur de tyrosine kinase"],
    ["Imatinib", "Suivi par PCR"],
    "Classe",
    "L’allogreffe est devenue un recours exceptionnel.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Inhibiteur de tyrosine kinase", "Anticorps anti-CD20", "Inhibiteur du protéasome", "Agent hypométhylant")))
C(Carte("v71-317-16", "317-03", "signes", "Un poids sous les côtes", "unique", 5,
    "Leucémie myéloïde chronique : d’où vient la pesanteur de l’hypocondre gauche ?",
    ["De la splénomégalie"],
    ["Satiété précoce", "Palper en inspiration"],
    "Origine",
    "Elle régresse en quelques semaines sous imatinib.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+De la splénomégalie", "D’une ascite", "D’un infarctus rénal", "D’un ulcère")))
C(Carte("v71-317-17", "317-03", "signes", "Un sang trop épais", "unique", 5,
    "Polyglobulie de Vaquez : quel signe d’hyperviscosité le patient entend-il ?",
    ["Acouphènes"],
    ["Visage rouge", "Prurit à l’eau"],
    "Signe",
    "Céphalées, vertiges et troubles visuels complètent la liste.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Acouphènes", "Souffle carotidien", "Craquement articulaire", "Borborygmes")))
C(Carte("v71-317-18", "317-03", "medicaments", "Un traitement de base simple", "unique", 5,
    "Vaquez du sujet jeune à faible risque : quelle association ?",
    ["Saignées et aspirine"],
    ["Hématocrite sous 45 %", "Pas de cytoréducteur"],
    "Association",
    "L’hydroxycarbamide s’ajoute après 60 ans ou après une thrombose.",
    ("Société française d’hématologie · Référentiel d’hématologie, item 317 Syndromes myéloprolifératifs", "https://sfh.hematologie.net"), saisie=unique("+Saignées et aspirine", "Fer et héparine", "Corticoïde et clopidogrel", "Rituximab et plasmaphérèse")))
