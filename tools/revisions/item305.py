"""Item 305 · Tumeurs de l’œsophage."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CDU = ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 305 Tumeurs de l’œsophage", "https://www.snfge.org")
TNCD = ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd")
INCA = ("INCa · Panorama des cancers en France, édition 2024", "https://www.e-cancer.fr")

LOT = Lot(items=[305], theme={305: "gastro"}, icone={305: "onco"}, etiquette={305: "Cancer de l’œsophage"})
C = LOT.cartes.append

C(Carte("oeso-types", "305-01", "maladies", "Types histologiques", "sort", 2,
    "Carcinome épidermoïde ou adénocarcinome de l’œsophage ?",
    ["Endobrachyœsophage : adénocarcinome"],
    ["Alcool", "Reflux"],
    "Histologie",
    "Carcinome épidermoïde : tiers supérieur et moyen, alcool et tabac (effet synergique), associé aux cancers ORL et bronchiques, en baisse. Adénocarcinome : tiers inférieur et jonction œsogastrique, sur endobrachyœsophage (RGO chronique), obésité, sexe masculin, tabac ; en hausse, il représente désormais environ la moitié des cas en France.",
    TNCD, saisie=tri("Carcinome épidermoïde", "Adénocarcinome", a=["Alcool et tabac", "Tiers moyen", "Cancer ORL associé"], b=["Endobrachyœsophage", "Obésité", "Jonction œsogastrique"])))
C(Carte("oeso-lesions", "305-02", "etiologies", "Lésions à risque de cancer", "multi", 1,
    "Lésions augmentant le risque de cancer de l’œsophage ?",
    ["Endobrachyœsophage, sténose caustique, achalasie"],
    ["Barrett", "Prénéoplasique"],
    "Lésions à risque",
    "Adénocarcinome : endobrachyœsophage (EBO, métaplasie intestinale de type Barrett, surtout avec dysplasie). Carcinome épidermoïde : œsophagite caustique ancienne, achalasie (mégaœsophage), antécédent de cancer ORL ou bronchique (cancers synchrones ou métachrones), radiothérapie médiastinale, kératodermie palmoplantaire héréditaire (tylose), syndrome de Plummer-Vinson. La surveillance endoscopique de l’EBO (avec biopsies) dépend de sa longueur et de la présence de dysplasie.",
    CDU, saisie=multiple("+Endobrachyœsophage", "+Sténose caustique ancienne", "+Achalasie", "+Antécédent de cancer ORL", "Diverticule de Meckel", "Hernie hiatale par roulement")))
C(Carte("oeso-incidence", "305-03", "sante-publique", "Incidence du cancer de l’œsophage", "single", 3,
    "Nombre de nouveaux cancers de l’œsophage par an en France ?",
    ["Environ 5 000"],
    ["Hommes", "Pronostic"],
    "Épidémiologie",
    "Environ 5 000 à 5 500 nouveaux cas par an en France, avec une nette prédominance masculine (≈ 3 à 4 hommes pour 1 femme), surtout après 60 ans. Pronostic sombre (survie à 5 ans ≈ 15 à 20 %), d’où une prévalence faible. L’incidence du carcinome épidermoïde baisse (moins d’alcool et de tabac) et celle de l’adénocarcinome augmente.",
    INCA, saisie=unique("+Environ 5 000", "Environ 500", "Environ 50 000", "Environ 150 000")))
C(Carte("oeso-decouverte", "305-04", "signes", "Circonstances de découverte", "multi", 1,
    "Circonstances de découverte d’un cancer de l’œsophage ?",
    ["Dysphagie progressive, amaigrissement"],
    ["Aliments", "Lésion prénéoplasique"],
    "Découverte",
    "Symptôme révélateur principal : dysphagie progressive, élective aux solides puis aux liquides (signe souvent tardif, la tumeur occupant déjà une grande partie de la lumière), avec amaigrissement. Autres : odynophagie, régurgitations, hypersialorrhée, anémie, hématémèse. Découverte possible lors de la surveillance d’un endobrachyœsophage ou du bilan d’un cancer ORL. Toute dysphagie impose une endoscopie œsogastroduodénale.",
    CDU, saisie=multiple("+Dysphagie progressive aux solides", "+Amaigrissement", "+Odynophagie", "+Surveillance d’un endobrachyœsophage", "Dysphagie paradoxale plus marquée aux liquides", "Ictère cutanéo-muqueux isolé")))
C(Carte("oeso-extension", "305-04", "signes", "Manifestations d’extension", "match", 2,
    "Associez chaque signe à son mécanisme d’extension.",
    ["Dysphonie → paralysie récurrentielle"],
    ["Voisinage", "Ganglion"],
    "Extension",
    "Signes d’extension locorégionale ou à distance : dysphonie (paralysie du nerf récurrent, surtout gauche), toux à la déglutition et pneumopathies (fistule œso-trachéale ou bronchique), hoquet (atteinte du nerf phrénique), syndrome de Claude Bernard-Horner (atteinte du sympathique cervical), adénopathie sus-claviculaire gauche (de Troisier), hépatomégalie métastatique.",
    CDU, saisie=appariement(("Dysphonie", "Paralysie récurrentielle"), ("Toux à la déglutition", "Fistule œso-trachéale"), ("Hoquet persistant", "Atteinte du nerf phrénique"), ("Adénopathie sus-claviculaire gauche", "Ganglion de Troisier"))))
C(Carte("oeso-imagerie", "305-05", "imagerie", "Stratégie d’imagerie", "order", 2,
    "Ordonnez la stratégie d’exploration d’une tumeur de l’œsophage.",
    ["Endoscopie et biopsies, scanner, TEP, écho-endoscopie"],
    ["Diagnostic", "Extension"],
    "Imagerie",
    "1) Endoscopie œsogastroduodénale avec biopsies (diagnostic histologique, siège par rapport aux arcades dentaires, longueur). 2) Scanner thoraco-abdomino-pelvien injecté (métastases, extension locorégionale). 3) Si tumeur potentiellement résécable : TEP-TDM au FDG (métastases occultes) et écho-endoscopie (extension pariétale T et ganglionnaire N, surtout pour les petites tumeurs). Carcinome épidermoïde : examen ORL et fibroscopie bronchique (tiers supérieur et moyen). Le transit baryté n’est plus indiqué.",
    TNCD, saisie=ordre("Endoscopie avec biopsies", "Scanner thoraco-abdomino-pelvien", "TEP-TDM si résécable", "Écho-endoscopie pour le bilan locorégional")))
C(Carte("oeso-fogd", "305-06", "imagerie", "Indications de la fibroscopie", "multi", 1,
    "Indications d’une endoscopie œsogastroduodénale ?",
    ["Dysphagie, hématémèse, surveillance d’EBO"],
    ["Alarme", "Caustique"],
    "Fibroscopie",
    "Indications : toute dysphagie ou odynophagie, hématémèse, anémie ferriprive inexpliquée, symptômes de reflux avec signes d’alarme (amaigrissement, dysphagie, anémie) ou début après 50 ans, surveillance d’un endobrachyœsophage, bilan d’un cancer ORL (cancer synchrone), ingestion de caustiques (entre la 6e et la 24e heure), suspicion de corps étranger. Elle permet biopsies et colorations (Lugol, chromoendoscopie).",
    CDU, saisie=multiple("+Dysphagie", "+Surveillance d’un endobrachyœsophage", "+Bilan d’un cancer ORL", "+Reflux avec amaigrissement", "Pyrosis typique isolé à 30 ans", "Douleur thoracique avec sus-décalage du ST")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "oeso-fogd": "edn-305-06-v58",
    "oeso-types": "lot-305-01",
    "oeso-lesions": "lot-305-02",
    "oeso-incidence": "lot-305-03",
    "oeso-decouverte": "lot-305-04",
    "oeso-imagerie": "lot-305-05"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("oeso-v-ebo", "305-02", "maladies", "Lésions précancéreuses de l’œsophage", "single", 5,
    "RGO ancien, métaplasie intestinale du bas œsophage : risque de quel cancer ?",
    ["Adénocarcinome de l’œsophage"],
    ["Barrett", "Glandulaire", "Reflux"],
    "Métaplasie",
    "L’endobrachyœsophage (Barrett) expose à l’adénocarcinome du bas œsophage : surveillance endoscopique avec biopsies étagées. Le carcinome épidermoïde est favorisé par l’alcool et le tabac, la sténose caustique, l’achalasie, les antécédents de cancer ORL et la tylose.",
    CDU, saisie=unique("+Adénocarcinome de l’œsophage", "Carcinome épidermoïde", "Carcinome neuroendocrine de l’œsophage", "Tumeur stromale gastrique")))
C(Carte("oeso-w-risque", "305-02", "maladies", "Lésions précancéreuses de l’œsophage", "single", 6,
    "Lésion augmentant le risque de carcinome épidermoïde de l’œsophage ?",
    ["Œsophagite caustique ancienne"],
    ["Sténose", "Cicatrice", "Ingestion"],
    "Lésion acquise",
    "Carcinome épidermoïde : alcool, tabac, séquelles d’œsophagite caustique, achalasie, cancers ORL. Adénocarcinome : endobrachyœsophage (Barrett), RGO, obésité.",
    TNCD, saisie=unique("+Œsophagite caustique ancienne", "Hernie hiatale", "Varices œsophagiennes", "Œsophagite à éosinophiles")))
C(Carte("oeso-w-circ1", "305-04", "signes", "Manifestations du cancer de l’œsophage", "single", 6,
    "Cancer de l’œsophage : symptôme révélateur le plus fréquent ?",
    ["Dysphagie progressive"],
    ["Solides puis liquides", "Amaigrissement", "Blocage"],
    "Trouble de la déglutition",
    "Cancer de l’œsophage : dysphagie progressive (solides puis liquides), amaigrissement, odynophagie, dysphonie (récurrent), toux à la déglutition (fistule).",
    CDU, saisie=unique("+Dysphagie progressive", "Pyrosis isolé", "Hématémèse", "Douleur épigastrique")))
C(Carte("oeso-w-circ2", "305-04", "signes", "Manifestations du cancer de l’œsophage", "single", 6,
    "Cancer de l’œsophage, voix bitonale : structure envahie ?",
    ["Nerf récurrent"],
    ["Dysphonie", "Corde vocale", "Paralysie"],
    "Extension locale",
    "Signes d’extension : dysphonie (nerf récurrent gauche), toux à la déglutition (fistule œso-trachéale), adénopathie sus-claviculaire, syndrome cave supérieur.",
    CDU, saisie=unique("+Nerf récurrent", "Nerf phrénique", "Nerf vague cervical", "Nerf hypoglosse droit")))
C(Carte("oeso-w-img", "305-05", "imagerie", "Imagerie du cancer de l’œsophage", "single", 6,
    "Cancer de l’œsophage : examen du bilan d’extension de première intention ?",
    ["Scanner thoraco-abdomino-pelvien"],
    ["Métastases", "Extension", "Injection"],
    "Bilan initial",
    "Bilan d’extension : scanner thoraco-abdomino-pelvien, puis TEP-scanner si projet curatif, écho-endoscopie pour les petites tumeurs, fibroscopie bronchique si tumeur des tiers supérieur et moyen, examen ORL.",
    TNCD, saisie=unique("+Scanner thoraco-abdomino-pelvien", "IRM cérébrale", "Scintigraphie osseuse", "Transit œsogastroduodénal baryté")))
C(Carte("oeso-w-fogd", "305-06", "imagerie", "Indications de la fibroscopie", "single", 6,
    "Dysphagie récente chez un fumeur : examen à demander ?",
    ["Endoscopie œsogastroduodénale"],
    ["Biopsies", "Visualisation", "Tube digestif haut"],
    "Examen diagnostique",
    "Toute dysphagie récente impose une endoscopie œsogastroduodénale avec biopsies. Autres indications : signes d’alarme d’un RGO, anémie ferriprive, hémorragie digestive haute, surveillance de Barrett.",
    CDU, saisie=unique("+Endoscopie œsogastroduodénale", "Échographie abdominale", "Manométrie œsophagienne", "pH-métrie")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("oeso-y-ci1", "305-04", "signes", "Extension locorégionale", "match", 5,
    "Associez le signe à la structure envahie par le cancer de l’œsophage.",
    ["Claude Bernard-Horner : sympathique cervical", "Œdème en pèlerine : veine cave supérieure", "Toux à la déglutition : fistule trachéale"],
    ["Myosis", "Cou", "Fausse route"],
    "Extension",
    "Signes d’extension locorégionale : dysphonie (nerf récurrent), syndrome de Claude Bernard-Horner (sympathique cervical), syndrome cave supérieur, toux à la déglutition (fistule œso-trachéale ou bronchique), hoquet (phrénique).",
    CDU, saisie=appariement(("Ptosis, myosis, énophtalmie", "Chaîne sympathique cervicale"), ("Œdème en pèlerine", "Veine cave supérieure"), ("Toux pendant les repas", "Fistule œso-trachéale"), ("Voix bitonale", "Nerf récurrent"))))
C(Carte("oeso-y-ci2", "305-04", "signes", "Dysphagie tardive", "truefalse", 5,
    "Dysphagie du cancer de l’œsophage : vrai ou faux ?",
    ["Vrai"],
    ["Lumière", "Endoscopie", "Évolution"],
    "Clinique",
    "La dysphagie, progressive et d’abord aux solides, est le symptôme révélateur principal ; elle survient tard, la tumeur occupant déjà une grande partie de la lumière. Toute dysphagie impose une endoscopie œsogastroduodénale.",
    CDU, saisie=vrai_faux("V Elle est d’abord aux solides | Elle est d’abord aux liquides",
                          "V Elle traduit souvent une tumeur déjà volumineuse | Elle traduit une tumeur débutante",
                          "V Elle impose une endoscopie | Elle se contente d’un transit baryté")))
C(Carte("oeso-y-ci3", "305-04", "signes", "Découverte lors d’un bilan ORL", "single", 6,
    "Cancer ORL chez un alcoolotabagique : pourquoi faire une endoscopie œsophagienne ?",
    ["Seconde tumeur synchrone"],
    ["Facteurs communs", "Muqueuse", "Simultané"],
    "Dépistage",
    "Le cancer épidermoïde de l’œsophage partage les facteurs de risque alcool-tabac des cancers ORL : il est souvent découvert lors du bilan d’un cancer ORL (fibroscopie œsophagienne systématique à la recherche d’un second cancer synchrone).",
    TNCD, saisie=unique("+Seconde tumeur synchrone", "Recherche d’une hernie hiatale", "Bilan d’une anémie ferriprive", "Évaluation d’une gastrite à Helicobacter")))
C(Carte("oeso-y-ci4", "305-04", "signes", "Signes à distance", "multi", 5,
    "Cancer de l’œsophage : signes évoquant des métastases ?",
    ["Hépatomégalie nodulaire", "Adénopathie sus-claviculaire", "Douleurs osseuses"],
    ["Foie", "Troisier", "Squelette"],
    "Extension",
    "Signes d’extension à distance : hépatomégalie métastatique, adénopathie sus-claviculaire (ganglion de Troisier), signes respiratoires (métastases pulmonaires), douleurs osseuses.",
    CDU, saisie=multiple("+Hépatomégalie nodulaire", "+Adénopathie sus-claviculaire", "+Douleurs osseuses", "Splénomégalie isolée", "Ictère néonatal")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("oeso-h-les1", "305-02", "methodologie", "Endobrachyœsophage : surveillance", "single", 5,
    "Endobrachyœsophage : surveillance recommandée ?",
    ["Endoscopie avec biopsies étagées"],
    ["Dysplasie", "Adénocarcinome"],
    "Suivi",
    "Lésions précancéreuses : endobrachyœsophage (adénocarcinome), sténose caustique, achalasie, tylose (carcinome épidermoïde, favorisé aussi par l’alcool et le tabac). L’endobrachyœsophage impose une surveillance endoscopique avec biopsies étagées (protocole de Seattle).",
    TNCD, saisie=unique("+Endoscopie avec biopsies étagées", "Scanner thoracique annuel injecté", "Transit œsogastroduodénal", "Dosage semestriel de l’ACE sérique")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("oeso-n-img1", "305-05", "imagerie", "Bilan d’un cancer de l’œsophage", "order", 5,
    "Cancer de l’œsophage : ordre du bilan",
    ["Ordre"],
    ["Biopsies", "Curatif"],
    "Bilan",
    "Endoscopie avec biopsies (diagnostic histologique, siège par rapport aux arcades dentaires), scanner thoraco-abdominal, puis TEP-scanner si projet curatif (métastases occultes), écho-endoscopie selon les cas ; fibroscopie bronchique si tumeur des tiers supérieur et moyen. Le transit baryté n’est plus indiqué.",
    TNCD, saisie=ordre("Endoscopie avec biopsies", "Scanner thoraco-abdominal", "TEP-scanner")))
C(Carte("oeso-n-img2", "305-05", "imagerie", "Fibroscopie bronchique", "single", 5,
    "Cancer de l’œsophage : fibroscopie bronchique si ?",
    ["Tumeur haute ou moyenne"],
    ["Trachée", "Fistule"],
    "Indication",
    "La fibroscopie bronchique recherche un envahissement trachéobronchique en cas de tumeur des tiers supérieur et moyen de l’œsophage.",
    TNCD, saisie=unique("+Tumeur haute ou moyenne", "Adénocarcinome du cardia", "Tumeur du bas œsophage", "Endobrachyœsophage")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("oeso-m-fog1", "305-06", "imagerie", "Indications de la gastroscopie", "multiple", 4,
    "Indications de la fibroscopie œsogastrique ?",
    ["Dysphagie", "Anémie ferriprive inexpliquée", "Hémorragie digestive haute", "Ingestion de caustiques"],
    ["Alarme", "50 ans"],
    "Indications",
    "Dysphagie, anémie ferriprive inexpliquée, hémorragie digestive haute, symptômes de reflux avec signes d’alarme ou début après 50 ans, dyspepsie avec signes d’alarme, ingestion de caustiques (après 6 h), suspicion de corps étranger, surveillance d’un endobrachyœsophage.",
    CDU, saisie=multiple("+Dysphagie", "+Anémie ferriprive inexpliquée", "+Hémorragie digestive haute", "+Ingestion de caustiques", "Pyrosis typique à 30 ans sans alarme", "Constipation")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("oeso-r-his1", "305-01", "maladies", "Cancers de l’œsophage", "match", 4,
    "Cancer de l’œsophage : associer type histologique et caractéristique",
    ["Associer"],
    ["Tiers", "Synergie"],
    "Histologie",
    "Carcinome épidermoïde : tabac et alcool (effet synergique), sexe masculin, tiers moyen, cancers associés ORL et bronchiques ; adénocarcinome : RGO chronique, endobrachyœsophage, obésité, tiers inférieur ; il représente désormais environ la moitié des cas en France.",
    CDU, saisie=appariement(("Épidermoïde", "Alcool-tabac"), ("Adénocarcinome", "Endobrachyœsophage"), ("Tiers inférieur", "Adénocarcinome"), ("Cancers ORL associés", "Épidermoïde"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("oeso-i-epi1", "305-03", "sante-publique", "Cancer de l’œsophage : épidémiologie", "multiple", 4,
    "Cancer de l’œsophage en France : épidémiologie ?",
    ["Environ 3 à 4 hommes pour 1 femme", "Surtout après 60 ans", "Survie à 5 ans d’environ 15 à 20 %", "Baisse du carcinome épidermoïde"],
    ["Adénocarcinome", "Pronostic"],
    "Épidémiologie",
    "Environ 5 000 nouveaux cas par an, avec une nette prédominance masculine (≈ 3 à 4 hommes pour 1 femme), surtout après 60 ans. Pronostic sombre : survie à 5 ans ≈ 15 à 20 %. L’incidence du carcinome épidermoïde baisse (alcool, tabac), celle de l’adénocarcinome augmente (RGO, obésité, endobrachyœsophage).",
    INCA, saisie=multiple("+Environ 3 à 4 hommes pour 1 femme", "+Surtout après 60 ans", "+Survie à 5 ans d’environ 15 à 20 %", "+Baisse du carcinome épidermoïde", "Survie à 5 ans d’environ 80 %", "Prédominance féminine")))
C(Carte("oeso-i-epi2", "305-03", "sante-publique", "Œsophage : évolution des types", "match", 4,
    "Type histologique et tendance : appariez.",
    ["Appariement"],
    ["Évolution", "Facteurs"],
    "Tendances",
    "Carcinome épidermoïde : incidence en baisse, lié à l’alcool et au tabac. Adénocarcinome : incidence en hausse, lié au RGO, à l’obésité et à l’endobrachyœsophage.",
    INCA, saisie=appariement(("Carcinome épidermoïde", "Incidence en baisse"), ("Adénocarcinome", "Incidence en hausse"), ("Endobrachyœsophage", "Adénocarcinome"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("oeso-p-fdr1", "305-02", "etiologies", "Lésions précancéreuses de l’œsophage", "match", 3,
    "Lésion ou terrain et cancer de l’œsophage : appariez.",
    ["Appariement"],
    ["Œsophage", "Risque"],
    "Facteurs",
    "Endobrachyœsophage (métaplasie intestinale de type Barrett) : adénocarcinome, risque dépendant de sa longueur. Alcool et tabac : carcinome épidermoïde. Syndrome de Plummer-Vinson, kératodermie palmoplantaire héréditaire, achalasie, sténose caustique, radiothérapie médiastinale : carcinome épidermoïde.",
    CDU, saisie=appariement(("Métaplasie de Barrett", "Adénocarcinome"), ("Alcool et tabac", "Carcinome épidermoïde"), ("Kératodermie palmoplantaire héréditaire", "Carcinome épidermoïde familial"))))
C(Carte("oeso-p-fdr2", "305-02", "etiologies", "Facteurs du carcinome épidermoïde", "multiple", 3,
    "Carcinome épidermoïde de l’œsophage : facteurs de risque ?",
    ["Alcool", "Tabac", "Syndrome de Plummer-Vinson", "Radiothérapie médiastinale"],
    ["Œsophage", "Épidermoïde"],
    "Facteurs",
    "Le carcinome épidermoïde est favorisé par l’alcool et le tabac (synergie), le syndrome de Plummer-Vinson, l’achalasie, les sténoses caustiques, la kératodermie palmoplantaire héréditaire, la radiothérapie médiastinale.",
    TNCD, saisie=multiple("+Alcool", "+Tabac", "+Syndrome de Plummer-Vinson", "+Radiothérapie médiastinale", "Obésité abdominale", "Reflux sans Barrett")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("oeso-w2-bil1", "305-05", "imagerie", "Bilan du cancer de l’œsophage", "multiple", 2,
    "Cancer de l’œsophage : examens du bilan ?",
    ["Fibroscopie avec biopsies", "Scanner thoraco-abdominal", "TEP-scanner si projet curatif"],
    ["Œsophage", "Extension"],
    "Bilan",
    "Diagnostic par fibroscopie avec biopsies (siège par rapport aux arcades dentaires), scanner thoraco-abdominal, puis TEP-scanner si projet curatif (métastases occultes), écho-endoscopie selon le cas, fibroscopie bronchique pour les tumeurs des tiers supérieur et moyen. Le transit baryté n’est plus indiqué.",
    TNCD, saisie=multiple("+Fibroscopie avec biopsies", "+Scanner thoraco-abdominal", "+TEP-scanner si projet curatif", "Transit baryté", "Scintigraphie osseuse")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("oeso-c3-fogd1", "305-06", "imagerie", "Fibroscopie : reflux", "multiple", 2,
    "Reflux gastro-œsophagien : indications de l’endoscopie ?",
    ["Début après 50 ans", "Amaigrissement", "Dysphagie"],
    ["Œsophage", "Endoscopie"],
    "Indications",
    "Indications de l’endoscopie œsogastroduodénale : dysphagie, hématémèse, anémie ferriprive, symptômes de reflux avec signes d’alarme (amaigrissement, dysphagie, anémie) ou début après 50 ans, dyspepsie avec signes d’alarme, suspicion de corps étranger, surveillance d’un endobrachyœsophage, ingestion de caustiques.",
    CDU, saisie=multiple("+Début après 50 ans", "+Amaigrissement", "+Dysphagie", "Pyrosis typique isolé chez un sujet de 30 ans", "Régurgitations post-prandiales chez un jeune")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("oeso-d3-bil1", "305-05", "imagerie", "Cancer de l’œsophage : bilan", "order", 2,
    "Tumeur de l’œsophage : examens dans l’ordre ?",
    ["Ordre"],
    ["Œsophage", "Bilan"],
    "Ordre",
    "Stratégie d’exploration d’une tumeur de l’œsophage : endoscopie œsogastroduodénale avec biopsies (diagnostic), scanner thoraco-abdomino-pelvien (bilan d’extension de première intention), TEP-scanner si tumeur potentiellement opérable, écho-endoscopie (extension pariétale et ganglionnaire) si pas de métastase ; fibroscopie bronchique si tumeur des tiers supérieur ou moyen ; panendoscopie ORL pour le carcinome épidermoïde.",
    CDU, saisie=ordre("Endoscopie avec biopsies", "Scanner thoraco-abdomino-pelvien", "TEP-scanner", "Écho-endoscopie")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("oeso-j3-fog1", "305-06", "imagerie", "Fibroscopie œsogastrique : indications", "multiple", 2,
    "Fibroscopie œsogastrique : indications ?",
    ["Odynophagie", "Anémie ferriprive inexpliquée", "Reflux débutant après 50 ans"],
    ["Œsophage", "Endoscopie"],
    "FOGD",
    "Indications : dysphagie, odynophagie, symptômes de reflux avec signes d’alarme ou début après 50 ans, dyspepsie avec signes d’alarme, anémie ferriprive inexpliquée, hémorragie digestive haute, suspicion de corps étranger, ingestion de caustique (entre la 6e et la 24e heure) ; biopsies et colorations pour le dépistage.",
    CDU, saisie=multiple("+Odynophagie", "+Anémie ferriprive inexpliquée", "+Reflux débutant après 50 ans", "Rectorragie isolée", "Constipation chronique")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("oeso-t3-ebo1", "305-02", "etiologies", "EBO : risque de cancer", "multiple", 2,
    "Endobrachyœsophage : facteurs modulant le risque d’adénocarcinome ?",
    ["Longueur de l’endobrachyœsophage", "Présence de dysplasie"],
    ["Œsophage", "Reflux"],
    "Risque",
    "Lésions précancéreuses de l’œsophage : endobrachyœsophage (métaplasie intestinale), risque d’adénocarcinome dépendant de sa longueur et de la présence de dysplasie, surveillance endoscopique avec biopsies selon le protocole de Seattle ; carcinome épidermoïde : alcool-tabac, antécédent de cancer ORL ou bronchique, achalasie, œsophagite caustique.",
    TNCD, saisie=multiple("+Longueur de l’endobrachyœsophage", "+Présence de dysplasie", "Prise d’IPP au long cours", "Infection à Helicobacter pylori")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-305-01", "305-01", "maladies", "Cancer de l’œsophage", "unique", 4,
    "Carcinome épidermoïde de l’œsophage : quel tiers touche-t-il surtout ?",
    ["Tiers moyen et supérieur"],
    ["Tabac, alcool", "Près de la trachée"],
    "Diagnostic",
    "Épidermoïde : deux tiers supérieurs ; adénocarcinome : tiers inférieur.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+Tiers moyen et supérieur", "Cardia uniquement", "Jonction œso-gastrique", "Tiers inférieur seul")))
C(Carte("v70-305-02", "305-02", "etiologies", "Cancer de l’œsophage", "unique", 5,
    "Adénocarcinome de l’œsophage : quel facteur de risque pondéral ?",
    ["Obésité abdominale"],
    ["Reflux", "Homme"],
    "Étiologie",
    "L’obésité favorise reflux et endobrachyœsophage.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+Obésité abdominale", "Dénutrition", "Maigreur de l’enfance", "Perte de poids rapide")))
C(Carte("v70-305-03", "305-04", "complications", "Cancer de l’œsophage", "unique", 5,
    "Cancer de l’œsophage : toux à chaque gorgée, quelle complication ?",
    ["Fistule œso-trachéale"],
    ["Pneumopathies", "Prothèse"],
    "Repère",
    "Fistule œso-trachéale ou bronchique : endoprothèse couverte.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 305 Tumeurs de l’œsophage", "https://www.snfge.org"), saisie=unique("+Fistule œso-trachéale", "Œsophagite à Candida", "Reflux biliaire", "Asthme")))
C(Carte("v70-305-04", "305-04", "imagerie", "Cancer de l’œsophage", "unique", 5,
    "Tumeur du tiers moyen de l’œsophage : quel examen vérifie la trachée ?",
    ["Fibroscopie bronchique"],
    ["Envahissement", "Second cancer"],
    "Exploration",
    "Obligatoire pour les tumeurs sus-carénaires et les fumeurs.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 305 Tumeurs de l’œsophage", "https://www.snfge.org"), saisie=unique("+Fibroscopie bronchique", "Coloscopie", "Échographie cardiaque", "Laryngogramme")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-305-05", "305-02", "sante-publique", "Cancer de l’œsophage", "unique", 5,
    "Cancer de l’œsophage lié à l’alcool et au tabac : quel type ?",
    ["Épidermoïde"],
    ["Tiers moyen", "Second cancer ORL"],
    "Santé publique",
    "L’adénocarcinome touche le tiers inférieur sur endobrachyœsophage.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+Épidermoïde", "Adénocarcinome", "Lymphome", "GIST")))
C(Carte("v70-305-06", "305-04", "imagerie", "Cancer de l’œsophage", "unique", 6,
    "Cancer de l’œsophage opérable : quel examen précise la profondeur ?",
    ["Échoendoscopie"],
    ["Classement T et N", "Après scanner"],
    "Exploration",
    "Impossible si sténose infranchissable.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 305 Tumeurs de l’œsophage", "https://www.snfge.org"), saisie=unique("+Échoendoscopie", "IRM cérébrale", "Manométrie", "Échographie abdominale")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-305-07", "305-02", "prises-en-charge", "Endobrachyœsophage", "unique", 8,
    "Barrett de 4 cm sans dysplasie : quel intervalle d’endoscopie ?",
    ["3 ans"],
    ["Moins de 3 cm : 5 ans", "Biopsies étagées"],
    "Durée",
    "Au-delà de 10 cm : centre expert.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+3 ans", "3 mois", "10 ans", "1 mois")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-305-08", "305-04", "signes", "Cancer de l’œsophage", "unique", 7,
    "Cancer de l’œsophage : quelle triade oculaire traduit une atteinte sympathique ?",
    ["Claude Bernard-Horner"],
    ["Myosis, ptosis, énophtalmie", "Tiers supérieur"],
    "Sémiologie",
    "Envahissement local, donc non opérable souvent.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 305 Tumeurs de l’œsophage", "https://www.snfge.org"), saisie=unique("+Claude Bernard-Horner", "Argyll Robertson", "Sjögren", "Parinaud")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-305-09", "305-01", "mecanismes", "Cancer de l’œsophage", "unique", 7,
    "Endobrachyœsophage : quelle muqueuse remplace l’épithélium malpighien ?",
    ["Glandulaire intestinale"],
    ["Reflux ancien", "Dysplasie"],
    "Mécanisme",
    "Surveillance par biopsies étagées.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+Glandulaire intestinale", "Urothéliale", "Kératinisée", "Respiratoire")))
C(Carte("v70-305-10", "305-01", "etiologies", "Cancer de l’œsophage", "unique", 7,
    "Achalasie ancienne : quel cancer craindre ?",
    ["Épidermoïde de l’œsophage"],
    ["Stase alimentaire", "Après 15 à 20 ans"],
    "Étiologie",
    "Caustiques : même risque.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+Épidermoïde de l’œsophage", "Adénocarcinome gastrique", "Lymphome du grêle", "Adénocarcinome de l’œsophage")))
C(Carte("v70-305-11", "305-04", "signes", "Cancer de l’œsophage", "unique", 7,
    "Dysphagie : à partir de quelle obstruction apparaît-elle ?",
    ["Plus de la moitié"],
    ["Découverte tardive", "Solides d’abord"],
    "Proportion",
    "D’où un stade souvent avancé.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 305 Tumeurs de l’œsophage", "https://www.snfge.org"), saisie=unique("+Plus de la moitié", "Un dixième", "Un quart", "Obstruction complète")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-305-12", "305-01", "signes", "Cancer de l’œsophage", "unique", 7,
    "Adénocarcinome de l’œsophage : quel terrain ?",
    ["Homme obèse avec reflux"],
    ["Endobrachyœsophage", "Tiers inférieur"],
    "Risque",
    "Épidermoïde : alcool-tabac.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+Homme obèse avec reflux", "Femme jeune anorexique", "Enfant", "Dénutri alcoolique")))
C(Carte("v70-305-13", "305-03", "mecanismes", "Cancer de l’œsophage", "unique", 7,
    "Achalasie ancienne : quel cancer de l’œsophage ?",
    ["Carcinome épidermoïde"],
    ["Stase chronique", "Surveillance discutée"],
    "Mécanisme",
    "Caustiques aussi.",
    ("INCa · Panorama des cancers en France, édition 2024", "https://www.e-cancer.fr"), saisie=unique("+Carcinome épidermoïde", "Adénocarcinome", "Lymphome", "Tumeur neuroendocrine")))
C(Carte("v70-305-14", "305-06", "signes", "Cancer de l’œsophage", "unique", 7,
    "Dysphagie : à quel aliment débute-t-elle dans un cancer ?",
    ["Solides"],
    ["Puis liquides", "Amaigrissement"],
    "Nutrition",
    "Trouble moteur : les deux d’emblée.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 305 Tumeurs de l’œsophage", "https://www.snfge.org"), saisie=unique("+Solides", "Liquides", "Boissons gazeuses", "Aliments froids")))
C(Carte("v71-305-01", "305-02", "etiologies", "Verre et cigarette", "unique", 3,
    "Quel type histologique domine au tiers moyen de l’œsophage ?",
    ["Carcinome épidermoïde"],
    ["Deux tiers supérieurs", "Bilan ORL"],
    "Cancer",
    "La panendoscopie cherche un second cancer des voies aériennes supérieures.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+Carcinome épidermoïde", "Adénocarcinome", "Léiomyome", "Lymphome")))
C(Carte("v71-305-02", "305-02", "etiologies", "Ventre et reflux", "unique", 4,
    "Quel état corporel favorise l’adénocarcinome de l’œsophage ?",
    ["Obésité abdominale"],
    ["Reflux", "Homme de plus de 50 ans"],
    "État",
    "Maigreur, alcool et tabac vont plutôt avec le carcinome épidermoïde.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+Obésité abdominale", "Maigreur", "Grande taille", "Musculature forte")))
C(Carte("v71-305-03", "305-02", "maladies", "Barrett", "unique", 4,
    "Quel cancer naît d’une muqueuse de Barrett ?",
    ["Adénocarcinome de l’œsophage"],
    ["Reflux ancien", "Homme de plus de 50 ans"],
    "Cancer",
    "Le carcinome épidermoïde dépend surtout du tabac et de l’alcool.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+Adénocarcinome de l’œsophage", "Carcinome épidermoïde", "Lymphome du MALT", "Tumeur stromale")))
C(Carte("v71-305-04", "305-06", "imagerie", "Ça ne passe plus", "unique", 2,
    "Gêne à avaler récente chez un alcoolotabagique : quelle exploration en premier ?",
    ["Endoscopie œsogastroduodénale"],
    ["Biopsies", "Avant la manométrie"],
    "Exploration",
    "Elle doit avoir lieu sans traitement d’épreuve.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 305 Tumeurs de l’œsophage", "https://www.snfge.org"), saisie=unique("+Endoscopie œsogastroduodénale", "Manométrie de l’œsophage", "Transit baryté du grêle", "pHmétrie de 24 heures")))
C(Carte("v71-305-05", "305-06", "signes", "La viande avant la soupe", "unique", 2,
    "Sténose tumorale de l’œsophage : quels aliments bloquent en premier ?",
    ["Solides"],
    ["Progression ensuite vers la soupe", "Amaigrissement"],
    "Texture",
    "Un trouble moteur gêne d’emblée liquides et solides.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 305 Tumeurs de l’œsophage", "https://www.snfge.org"), saisie=unique("+Solides", "Liquides", "Mixés", "Gazeux")))
C(Carte("v71-305-06", "305-04", "complications", "L’eau passe dans les bronches", "unique", 1,
    "Accès de suffocation en buvant, pneumonies répétées, tumeur œsophagienne connue : quelle complication ?",
    ["Fistule œso-trachéale"],
    ["Prothèse couverte", "Contre-indication chirurgicale"],
    "Complication",
    "Une prothèse couverte la ferme.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 305 Tumeurs de l’œsophage", "https://www.snfge.org"), saisie=unique("+Fistule œso-trachéale", "Paralysie phrénique", "Embolie pulmonaire", "Reflux nocturne")))
C(Carte("v71-305-07", "305-04", "imagerie", "Regarder de l’autre côté", "unique", 2,
    "Tumeur œsophagienne au contact de la carène au scanner : quel examen avant d’opérer ?",
    ["Fibroscopie bronchique"],
    ["Envahissement de l’arbre respiratoire", "Résécabilité"],
    "Examen",
    "Un envahissement contre-indique l’exérèse.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 305 Tumeurs de l’œsophage", "https://www.snfge.org"), saisie=unique("+Fibroscopie bronchique", "Spirométrie", "Scintigraphie osseuse", "Coronarographie")))
C(Carte("v71-305-08", "305-04", "imagerie", "Une sonde au bout du tube", "unique", 1,
    "Classer T1, T2 ou T3 une tumeur œsophagienne sans métastase : par quel examen ?",
    ["Échoendoscopie"],
    ["Couches de la paroi", "Ganglions voisins"],
    "Examen",
    "Elle voit aussi les ganglions voisins.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 305 Tumeurs de l’œsophage", "https://www.snfge.org"), saisie=unique("+Échoendoscopie", "Transit baryté", "IRM hépatique", "TEP au FDG")))
C(Carte("v71-305-09", "305-04", "signes", "Une pupille trop petite", "unique", 2,
    "Tumeur œsophagienne haute, myosis, ptosis, œil enfoncé : quel syndrome ?",
    ["Claude Bernard-Horner"],
    ["Ptosis, myosis, énophtalmie", "Chaîne sympathique cervicale"],
    "Syndrome",
    "La chaîne sympathique cervicale est envahie.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 305 Tumeurs de l’œsophage", "https://www.snfge.org"), saisie=unique("+Claude Bernard-Horner", "Pancoast-Tobias", "Adie", "Argyll-Robertson")))
C(Carte("v71-305-10", "305-04", "seuils", "Un symptôme tardif", "unique", 2,
    "Blocage des aliments solides : quelle réduction de la lumière œsophagienne suppose-t-il ?",
    ["Plus de la moitié"],
    ["Diagnostic tardif", "Solides avant liquides"],
    "Obstruction",
    "Le diagnostic est donc souvent tardif.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 305 Tumeurs de l’œsophage", "https://www.snfge.org"), saisie=unique("+Plus de la moitié", "Moins d’un dixième", "Environ un cinquième", "Totale")))
C(Carte("v71-305-11", "305-04", "etiologies", "Le même poison, deux tumeurs", "unique", 2,
    "Tabac et alcool : que cherche-t-on dans l’œsophage d’un cancer du larynx ?",
    ["Seconde tumeur synchrone"],
    ["Champ de cancérisation", "Lugol"],
    "But",
    "Le lugol aide à voir les lésions débutantes.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 305 Tumeurs de l’œsophage", "https://www.snfge.org"), saisie=unique("+Seconde tumeur synchrone", "Reflux acide", "Varices", "Hernie hiatale")))
C(Carte("v71-305-12", "305-05", "imagerie", "La trachée est si proche", "unique", 2,
    "Cancer épidermoïde œsophagien à 24 cm des arcades dentaires : pourquoi une endoscopie bronchique ?",
    ["Tumeur haute ou moyenne"],
    ["Envahissement trachéobronchique", "Second cancer du fumeur"],
    "Indication",
    "On cherche un envahissement de la trachée.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+Tumeur haute ou moyenne", "Tumeur du cardia", "Tumeur superficielle distale", "Tumeur métastatique au foie")))
C(Carte("v71-305-13", "305-02", "etiologies", "Des paumes épaisses", "unique", 3,
    "Cancer de l’œsophage familial : quel terrain cutané y expose ?",
    ["Une kératodermie palmoplantaire héréditaire"],
    ["Tylose", "Transmission dominante"],
    "Terrain",
    "Une surveillance endoscopique est proposée aux familles.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+Une kératodermie palmoplantaire héréditaire", "Un psoriasis en gouttes", "Un vitiligo généralisé", "Une ichtyose du nourrisson")))
C(Carte("v71-305-14", "305-02", "etiologies", "Fer bas et gorge serrée", "unique", 3,
    "Carcinome épidermoïde de l’œsophage : quelle maladie avec carence en fer y expose ?",
    ["Le syndrome de Plummer-Vinson"],
    ["Membranes cervicales", "Femme"],
    "Maladie",
    "Alcool et tabac restent les premiers facteurs.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+Le syndrome de Plummer-Vinson", "Le syndrome de Zollinger-Ellison", "Le syndrome de Rendu-Osler", "Le syndrome de Mallory-Weiss")))
C(Carte("v71-305-15", "305-02", "etiologies", "Ce que voit le pathologiste", "unique", 2,
    "Endobrachyœsophage : quel facteur histologique module le risque d’adénocarcinome ?",
    ["La présence de dysplasie"],
    ["Biopsies étagées", "Bas ou haut grade"],
    "Facteur",
    "La longueur atteinte compte aussi.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+La présence de dysplasie", "La couleur de la muqueuse", "Le nombre d’anneaux", "Le pH gastrique")))
C(Carte("v71-305-16", "305-02", "seuils", "Trois ans de répit", "unique", 8,
    "Endobrachyœsophage de 4 cm, biopsies sans dysplasie : quand revenir ?",
    ["Dans 3 ans"],
    ["Entre 3 et 10 cm", "Protocole de Seattle"],
    "Rendez-vous",
    "Au-delà de 10 cm, un centre expert est conseillé.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+Dans 3 ans", "Dans 3 mois", "Dans 6 mois", "Dans 10 ans")))
C(Carte("v71-305-17", "305-01", "etiologies", "Le malade du XXIe siècle", "unique", 7,
    "Cancer du cardia : quel profil en Occident ?",
    ["Homme obèse avec reflux"],
    ["Barrett", "Incidence en hausse"],
    "Profil",
    "Le carcinome épidermoïde vise plutôt le fumeur buveur.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+Homme obèse avec reflux", "Femme jeune et maigre", "Fumeur alcoolique dénutri", "Enfant atopique")))
C(Carte("v71-305-18", "305-01", "mecanismes", "Un épithélium de remplacement", "unique", 7,
    "Reflux chronique : quelle muqueuse prend place au-dessus du cardia ?",
    ["Glandulaire intestinale"],
    ["Biopsies étagées", "Cellules caliciformes"],
    "Muqueuse",
    "On surveille la dysplasie selon la longueur atteinte.",
    ("TNCD · Thésaurus national de cancérologie digestive, cancer de l’œsophage", "https://www.snfge.org/tncd"), saisie=unique("+Glandulaire intestinale", "Malpighienne kératinisée", "Urothéliale", "Respiratoire ciliée")))
