"""Item 219 · Pathologie du fer chez l’adulte et l’enfant."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

HEMA = ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net")
HASF = ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr")
HASH = ("HAS · Prise en charge de l’hémochromatose liée au gène HFE, 2005", "https://www.has-sante.fr")
PED = ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr")
EASL = ("EASL · Clinical practice guidelines on haemochromatosis, J Hepatol 2022", "https://doi.org/10.1016/j.jhep.2022.03.033")

LOT = Lot(items=[219], theme={219: "hemato"}, icone={219: "droplet"}, etiquette={219: "Fer"})
C = LOT.cartes.append

C(Carte("fer-carence-def", "219-01", "biologie", "Définition de la carence martiale", "truefalse", 1,
    "Carence martiale : vrai ou faux ?",
    ["Diminution des réserves en fer ; ferritine basse, précède l’anémie"],
    ["Ferritine", "Anémie tardive"],
    "Réserves",
    "La carence martiale est une diminution du stock de fer de l’organisme, affirmée par une ferritinémie basse. Elle précède l’anémie : on distingue la carence sans anémie, puis l’anémie microcytaire hypochrome arégénérative quand la carence se prolonge.",
    HASF, saisie=vrai_faux("V Elle se définit par une baisse des réserves | Elle se définit par une hausse des réserves", "V Elle peut exister sans anémie | Elle s’accompagne d’une anémie par définition", "F Elle se définit par une anémie macrocytaire | Elle donne une anémie microcytaire", "V La ferritine basse l’affirme | La ferritine élevée l’affirme")))
C(Carte("fer-surcharge-def", "219-02", "biologie", "Définition de la surcharge en fer", "truefalse", 2,
    "Surcharge en fer : vrai ou faux ?",
    ["Excès de fer dans les tissus ; une hyperferritinémie n’est pas synonyme de surcharge"],
    ["Coefficient de saturation", "IRM hépatique"],
    "Excès tissulaire",
    "La surcharge en fer est une accumulation excessive de fer dans les tissus (foie, cœur, pancréas, hypophyse). Une hyperferritinémie isolée n’est pas une surcharge : elle est le plus souvent due à une inflammation, un syndrome métabolique, l’alcool ou une cytolyse. La surcharge est évoquée devant un coefficient de saturation de la transferrine élevé et confirmée par l’IRM hépatique (concentration en fer).",
    HASF, saisie=vrai_faux("V C’est un excès de fer tissulaire | C’est un déficit de fer tissulaire", "F Toute hyperferritinémie est une surcharge | Toute hyperferritinémie n’est pas une surcharge", "V L’IRM hépatique quantifie le fer | L’IRM hépatique ne quantifie pas le fer", "V Un coefficient de saturation élevé oriente vers une surcharge | Un coefficient de saturation bas oriente vers une surcharge")))
C(Carte("fer-metabolisme", "219-03", "mecanismes", "Métabolisme du fer", "multi", 3,
    "Métabolisme du fer : vrai pour quels éléments ?",
    ["Absorption duodénale 1-2 mg/j, transferrine, stock ferritine, recyclage macrophagique, hepcidine"],
    ["Pertes passives", "Ferroportine"],
    "Circuit fermé",
    "L’organisme contient 3 à 4 g de fer, surtout dans l’hémoglobine. L’absorption duodénale (1 à 2 mg par jour) compense les pertes, car il n’existe pas de voie d’excrétion active. Le fer circule lié à la transferrine, est stocké sous forme de ferritine (foie, macrophages) et recyclé par les macrophages à partir des hématies sénescentes (20 à 25 mg par jour). L’hepcidine, d’origine hépatique, bloque la ferroportine et diminue absorption et relargage ; elle augmente dans l’inflammation et est déficiente dans l’hémochromatose.",
    HEMA, saisie=multiple("+Absorption de 1 à 2 mg par jour", "Recyclage par les hépatocytes", "+Régulation par l’hepcidine", "+Absence d’excrétion active", "Absorption iléale terminale", "Élimination urinaire régulée")))
C(Carte("fer-absorption", "219-04", "mecanismes", "Sites d’absorption", "sort", 2,
    "Malabsorption du fer d’origine gastrique ou du grêle proximal ?",
    ["Estomac : achlorhydrie, gastrectomie ; grêle proximal : maladie cœliaque, bypass"],
    ["Acidité gastrique", "Duodénum"],
    "Absorption",
    "Deux sites : l’estomac, dont l’acidité réduit le fer ferrique en fer ferreux absorbable (carence après gastrectomie, gastrite atrophique, infection à Helicobacter pylori, inhibiteurs de la pompe à protons au long cours) ; le duodénum et le jéjunum proximal, lieu de l’absorption (maladie cœliaque, court-circuit par bypass gastrique, maladie de Crohn proximale).",
    HEMA, saisie=tri("Estomac", "Grêle proximal", a=["Gastrite atrophique", "Gastrectomie", "IPP au long cours"], b=["Maladie cœliaque", "Bypass gastrique", "Maladie de Crohn duodénale"])))
C(Carte("fer-carence-signes", "219-05", "signes", "Signes de carence martiale", "multi", 1,
    "Signes cliniques de carence martiale ?",
    ["Pâleur, asthénie, dyspnée, ongles fragiles, chute des cheveux, perlèche, pica, jambes sans repos"],
    ["Anémie et tissus", "Ongles"],
    "Tissus",
    "Signes du syndrome anémique (pâleur, asthénie, dyspnée d’effort, tachycardie, souffle fonctionnel) et signes de carence tissulaire : ongles fragiles, striés ou en cuillère (koïlonychie), cheveux secs et chute de cheveux, perlèche, glossite, pica (géophagie, pagophagie), syndrome des jambes sans repos, troubles de concentration ; dysphagie du syndrome de Plummer-Vinson.",
    HEMA, saisie=multiple("+Koïlonychie", "+Chute de cheveux", "+Pica", "Syndrome des jambes lourdes", "Ictère", "Splénomégalie")))
C(Carte("fer-surcharge-signes", "219-06", "signes", "Signes de surcharge en fer", "multi", 2,
    "Signes cliniques d’hémochromatose ?",
    ["Asthénie, arthralgies des MCP, mélanodermie, hépatomégalie, diabète, cardiopathie, hypogonadisme"],
    ["Poignée de main douloureuse", "Homme de 40 ans"],
    "Organes",
    "Signes de surcharge : asthénie chronique, arthralgies (2e et 3e métacarpo-phalangiennes, « poignée de main douloureuse »), mélanodermie, hépatomégalie puis cirrhose (risque de CHC), diabète, cardiomyopathie (insuffisance cardiaque, troubles du rythme), hypogonadisme (impuissance, aménorrhée), ostéoporose. Chez la femme, l’expression est plus tardive (pertes menstruelles).",
    HASH, saisie=multiple("+Arthralgies des métacarpo-phalangiennes", "+Mélanodermie", "+Diabète", "Hypergonadisme", "Koïlonychie", "Perlèche")))
C(Carte("fer-enfant-situations", "219-07", "etiologies", "Carence martiale de l’enfant", "multi", 2,
    "Situations faisant évoquer une carence martiale chez l’enfant ?",
    ["Prématurité, gémellité, lait de vache non adapté, alimentation végétalienne, adolescence, saignement"],
    ["6 mois à 3 ans", "Adolescence"],
    "Enfant",
    "Évoquer une carence martiale chez l’enfant en cas de prématurité, petit poids de naissance, gémellité, carence maternelle, consommation de lait de vache avant 1 an ou insuffisance de lait de croissance chez le jeune enfant, alimentation végétalienne, croissance rapide (6 mois à 3 ans, adolescence), règles abondantes, pica ou géophagie, saignement (diverticule de Meckel, allergie aux protéines du lait de vache), maladie cœliaque, troubles du comportement et des apprentissages.",
    PED, saisie=multiple("+Prématurité", "+Lait de vache avant 1 an", "+Adolescente aux règles abondantes", "Alimentation diversifiée riche en viande", "Allaitement maternel exclusif jusqu’à 6 mois", "Macrosomie")))
C(Carte("fer-photo-ongles", "219-08", "signes", "Photographie d’ongles", "single", 2,
    "Photo : ongles concaves en cuillère, minces et fragiles. Diagnostic ?",
    ["Koïlonychie de carence martiale"],
    ["Concavité", "Fer"],
    "Cuillère",
    "La koïlonychie (ongles concaves en cuillère, aplatis, minces, fragiles, parfois striés) est une manifestation tissulaire de la carence martiale prolongée. Elle régresse avec la recharge en fer.",
    HEMA, saisie=unique("+Koïlonychie", "Hippocratisme digital acquis", "Psoriasis unguéal", "Onychomycose")))
C(Carte("fer-photo-melanodermie", "219-09", "signes", "Photographie de mélanodermie", "single", 2,
    "Photo : pigmentation brun-gris diffuse, diabète et arthralgies : diagnostic ?",
    ["Hémochromatose"],
    ["Bronzé", "Coefficient de saturation"],
    "Pigmentation",
    "La mélanodermie de l’hémochromatose est une pigmentation diffuse brun grisâtre, plus marquée sur les zones exposées, les plis et les cicatrices. Associée à un diabète, une atteinte hépatique et des arthralgies, elle évoque une hémochromatose évoluée (« diabète bronzé »). Autre cause de mélanodermie : insuffisance surrénale lente.",
    HASH, saisie=unique("+Hémochromatose", "Vitiligo", "Porphyrie", "Mélanome")))
C(Carte("fer-bio-carence", "219-10", "biologie", "Biologie de la carence", "match", 2,
    "Associe chaque paramètre à son résultat dans une carence martiale.",
    ["Ferritine basse, saturation basse, microcytose, réticulocytes bas"],
    ["Inflammation", "Récepteur soluble"],
    "Ferritine",
    "Carence martiale : ferritine basse (paramètre de référence, généralement moins de 15 à 30 µg/L selon les laboratoires), coefficient de saturation de la transferrine bas (moins de 20 %), transferrine élevée, récepteur soluble de la transferrine élevé, puis anémie microcytaire hypochrome arégénérative. En cas d’inflammation, la ferritine peut être faussement normale : on s’appuie sur le coefficient de saturation.",
    HASF, saisie=appariement(("Ferritine", "Basse"), ("Coefficient de saturation de la transferrine", "Inférieur à 20 %"), ("VGM", "Microcytose"), ("Réticulocytes", "Arégénératifs"))))
C(Carte("fer-ferritine", "219-10", "seuils", "Ferritine et inflammation", "single", 3,
    "Ferritine à 80 µg/L, CRP à 120 mg/L, anémie microcytaire : paramètre utile ?",
    ["Coefficient de saturation de la transferrine"],
    ["Ferritine faussement rassurante", "Inflammation"],
    "Transport du fer",
    "La ferritine augmente dans l’inflammation : une valeur normale n’élimine pas une carence martiale associée. On utilise alors le coefficient de saturation de la transferrine (abaissé dans les deux situations), la transferrine (élevée dans la carence, basse dans l’inflammation) ou le récepteur soluble de la transferrine (élevé dans la carence, normal dans l’inflammation pure).",
    HASF, saisie=unique("+Saturation de la transferrine", "Fer sérique", "Électrophorèse", "Haptoglobine")))
C(Carte("fer-bio-surcharge", "219-11", "biologie", "Biologie de la surcharge", "sort", 2,
    "Hyperferritinémie avec ou sans surcharge en fer ?",
    ["Surcharge : saturation > 45 % ; sans surcharge : inflammation, alcool, syndrome métabolique"],
    ["Coefficient de saturation", "Hyperferritinémie métabolique"],
    "Saturation",
    "Devant une hyperferritinémie, le coefficient de saturation de la transferrine oriente : supérieur à 45 %, il évoque une surcharge génétique (hémochromatose HFE) ou une surcharge secondaire ; normal, il oriente vers une hyperferritinémie sans surcharge importante (inflammation, syndrome métabolique avec hépatosidérose dysmétabolique modérée, alcool, cytolyse, syndrome d’activation macrophagique).",
    HASF, saisie=tri("Avec surcharge", "Sans surcharge importante", a=["Coefficient de saturation à 70 %", "Homozygotie C282Y", "Transfusions répétées"], b=["Syndrome inflammatoire", "Consommation d’alcool", "Syndrome métabolique"])))
C(Carte("fer-diff", "219-12", "biologie", "Diagnostic différentiel des anémies microcytaires", "match", 2,
    "Associe chaque anémie microcytaire à son profil biologique.",
    ["Carence : ferritine basse ; inflammatoire : ferritine haute, CRP ; thalassémie : ferritine normale, HbA2"],
    ["Électrophorèse de l’hémoglobine", "Érythrocytose"],
    "Microcytose",
    "Anémie microcytaire : carence martiale (ferritine basse), anémie inflammatoire (ferritine normale ou haute, CRP élevée, coefficient de saturation bas, transferrine basse), trait thalassémique (microcytose marquée avec nombre de globules rouges normal ou élevé, ferritine normale, HbA2 augmentée dans la bêta-thalassémie hétérozygote à l’électrophorèse), anémie sidéroblastique et saturnisme plus rares.",
    HEMA, saisie=appariement(("Ferritine à 5 µg/L", "Carence martiale"), ("Ferritine haute et CRP élevée", "Anémie inflammatoire"), ("Ferritine normale et HbA2 augmentée", "Bêta-thalassémie hétérozygote"))))
C(Carte("fer-causes-carence", "219-13", "etiologies", "Causes de carence martiale", "match", 2,
    "Associe chaque terrain à la cause la plus probable de carence.",
    ["Femme réglée : ménorragies ; homme ou femme ménopausée : saignement digestif"],
    ["Cancer colorectal", "Maladie cœliaque"],
    "Saignement",
    "Chez l’adulte, la cause principale est le saignement chronique : gynécologique chez la femme réglée (ménorragies), digestif chez l’homme et la femme ménopausée (cancer colorectal, ulcère, angiodysplasies, AINS, anticoagulants). Autres causes : malabsorption (maladie cœliaque, gastrectomie, bypass, gastrite atrophique), besoins accrus (grossesse), dons de sang répétés, apports insuffisants rares chez l’adulte. Chez l’enfant : apports insuffisants et besoins de croissance dominent.",
    HEMA, saisie=appariement(("Femme de 35 ans aux règles abondantes", "Ménorragies"), ("Homme de 65 ans sans symptôme digestif", "Saignement digestif occulte"), ("Femme de 25 ans avec diarrhée chronique", "Maladie cœliaque"), ("Nourrisson de 1 an au lait de vache", "Apports insuffisants"))))
C(Carte("fer-causes-surcharge", "219-14", "etiologies", "Causes de surcharge en fer", "multi", 2,
    "Causes de surcharge en fer ?",
    ["Hémochromatose HFE, transfusions répétées, dysérythropoïèse, hémochromatoses non HFE"],
    ["Hémochromatose génétique", "Hémoglobinopathie"],
    "Surcharge",
    "Surcharges génétiques : hémochromatose liée à HFE (homozygotie C282Y, la plus fréquente maladie génétique de l’adulte en Europe du Nord), hémochromatoses non HFE (formes juvéniles). Surcharges secondaires : transfusions répétées (thalassémie majeure, drépanocytose, myélodysplasies), dysérythropoïèse, hémolyse chronique, apports parentéraux excessifs. L’hépatosidérose dysmétabolique est une surcharge modérée.",
    HASH, saisie=multiple("+Homozygotie C282Y du gène HFE", "+Transfusions répétées", "+Thalassémie majeure", "Carence martiale", "Ménorragies", "Maladie cœliaque")))
C(Carte("fer-bilan-carence", "219-15", "biologie", "Bilan de carence chez l’adulte", "order", 2,
    "Ordonne le bilan d’une carence martiale chez un homme.",
    ["Ferritine, NFS, endoscopies haute et basse avec biopsies duodénales, vidéocapsule si négatif"],
    ["Cause digestive", "Sérologie cœliaque"],
    "Digestif",
    "Bilan de première intention : ferritine seule (HAS 2011), avec NFS et réticulocytes. Chez l’homme et la femme ménopausée : fibroscopie œso-gastro-duodénale avec biopsies duodénales et coloscopie ; si négatives, vidéocapsule de l’intestin grêle. Chez la femme réglée : examen gynécologique, et endoscopies si signes digestifs, absence de cause gynécologique ou échec de la supplémentation. Sérologie de la maladie cœliaque selon le contexte.",
    HASF, saisie=ordre("Dosage de la ferritine", "NFS et réticulocytes", "Fibroscopie avec biopsies duodénales", "Coloscopie", "Vidéocapsule si bilan négatif")))
C(Carte("fer-bilan-surcharge", "219-16", "imagerie", "Bilan de surcharge", "multi", 3,
    "Bilan d’une suspicion d’hémochromatose ?",
    ["Ferritine, saturation, génotypage HFE, IRM hépatique, biopsie seulement pour la fibrose si besoin"],
    ["Consentement génétique", "Seuil de gravité"],
    "HFE",
    "Bilan : coefficient de saturation de la transferrine et ferritine ; si saturation supérieure à 45 %, recherche de la mutation C282Y du gène HFE (consentement écrit, information de la parentèle). L’IRM hépatique quantifie la surcharge (notamment si génotype non concluant ou hyperferritinémie inexpliquée). La biopsie hépatique n’est plus nécessaire au diagnostic ; elle se discute pour évaluer la fibrose si ferritine supérieure à 1 000 µg/L, transaminases élevées ou hépatomégalie, souvent remplacée par l’élastométrie.",
    EASL, saisie=multiple("+Coefficient de saturation de la transferrine", "Recherche de la mutation BRCA1", "+IRM hépatique", "+Évaluation de la fibrose si ferritine très élevée", "Biopsie hépatique", "Myélogramme")))
C(Carte("fer-bilan-enfant", "219-17", "biologie", "Bilan chez l’enfant", "multi", 2,
    "Examens de première intention d’une carence martiale chez l’enfant ?",
    ["NFS, réticulocytes, ferritine, CRP ; enquête alimentaire"],
    ["Pas d’endoscopie d’emblée", "Microcytose sans carence"],
    "Enfant",
    "Chez l’enfant : NFS avec réticulocytes, ferritine et CRP (interprétation de la ferritine), enquête alimentaire détaillée. Recherche orientée d’une cause : anticorps anti-transglutaminase si suspicion de maladie cœliaque, recherche de saignement digestif selon le contexte. Électrophorèse de l’hémoglobine si microcytose avec ferritine normale.",
    PED, saisie=multiple("+Hémogramme", "+Ferritine", "TSH", "+Enquête alimentaire", "Coloscopie", "Biopsie ostéomédullaire")))
C(Carte("fer-ttt-carence", "219-18", "medicaments", "Traitement de la carence martiale", "truefalse", 2,
    "Traitement de la carence martiale : vrai ou faux ?",
    ["Fer oral plusieurs mois jusqu’à recharge ; IV si intolérance ou malabsorption ; traiter la cause"],
    ["Selles noires", "Réticulocytes à J7-10"],
    "Fer oral",
    "Traitement : traiter la cause, fer oral (sel ferreux, une prise par jour ou un jour sur deux à distance des repas) pendant 3 à 6 mois, jusqu’à normalisation de la ferritine ; chez l’enfant, posologie en mg/kg. Effets : troubles digestifs, selles noires. Fer IV si intolérance ou inefficacité, malabsorption, MICI, insuffisance rénale, besoin de correction rapide. Transfusion seulement si anémie mal tolérée. Efficacité : crise réticulocytaire vers J7-10, normalisation de l’hémoglobine en environ 2 mois.",
    HEMA, saisie=vrai_faux("V Il dure plusieurs mois | Il dure une semaine", "F Il s’arrête dès la normalisation de l’hémoglobine | Il se poursuit après la normalisation de l’hémoglobine", "V Le fer IV est indiqué en cas de malabsorption | Le fer IV est contre-indiqué en cas de malabsorption", "V Les selles noires sont attendues | Les selles noires imposent l’arrêt")))
C(Carte("fer-ttt-surcharge", "219-19", "prises-en-charge", "Traitement de la surcharge", "match", 2,
    "Associe chaque surcharge à son traitement.",
    ["Hémochromatose : saignées ; surcharge transfusionnelle : chélateurs"],
    ["Ferritine < 50", "Déférasirox"],
    "Déplétion",
    "Hémochromatose HFE : saignées de 400 à 500 mL (7 mL/kg), hebdomadaires en phase d’induction jusqu’à une ferritine inférieure à 50 µg/L, puis espacées tous les 2 à 4 mois en entretien ; dépistage familial des apparentés du premier degré ; pas de supplémentation en fer ni en vitamine C, éviter l’alcool. Surcharge transfusionnelle (anémie, saignées impossibles) : chélateurs du fer (déférasirox per os, déféroxamine sous-cutanée, défériprone).",
    HASH, saisie=appariement(("Hémochromatose HFE", "Saignées"), ("Thalassémie majeure transfusée", "Chélateur du fer"), ("Apparentés d’un patient homozygote C282Y", "Dépistage familial"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "fer-carence-def": "edn-219-01-v58",
    "fer-surcharge-def": "edn-219-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("fer-v-ttt", "219-18", "medicaments", "Durée du fer oral", "single", 6,
    "Carence martiale traitée par fer oral bien toléré. Durée habituelle ?",
    ["3 à 6 mois"],
    ["Réserves", "Ferritine", "Recharge"],
    "Au-delà de l’hémoglobine",
    "Traitement : celui de la cause, et fer oral (sulfate ferreux, ≈ 100-200 mg/j de fer élément chez l’adulte, 3-6 mg/kg/j chez l’enfant) pendant 3 à 6 mois, jusqu’à normalisation de la ferritine. Fer IV si intolérance, malabsorption, carence sévère avant chirurgie ou insuffisance rénale.",
    HEMA, saisie=unique("+3 à 6 mois", "10 à 15 jours", "Quatre semaines", "Plusieurs années")))
C(Carte("fer-v-pica", "219-05", "signes", "Signes de carence martiale", "single", 5,
    "Envie compulsive de croquer de la glace ou de la terre ?",
    ["Pica"],
    ["Pagophagie", "Géophagie", "Fer"],
    "Carence martiale",
    "Signes de carence martiale : pâleur, asthénie, dyspnée d’effort, tachycardie, ongles fragiles et koïlonychie, chute des cheveux, perlèche, glossite, pica (pagophagie, géophagie), syndrome des jambes sans repos.",
    HEMA, saisie=unique("+Pica", "Boulimie", "Mérycisme", "Potomanie")))
C(Carte("fer-v-enfant", "219-07", "etiologies", "Carence martiale de l’enfant", "truefalse", 6,
    "Carence martiale de l’enfant : vrai ou faux ?",
    ["Prématurité, lait de vache, alimentation"],
    ["Naissance", "Biberon", "Régime"],
    "Situations",
    "Situations à risque chez l’enfant : prématurité, gémellité, petit poids de naissance, lait de vache non adapté avant 1 an ou en excès, diversification pauvre en fer, régime végétalien, saignement (digestif), adolescente avec règles abondantes.",
    PED, saisie=vrai_faux("V Le lait de vache non adapté avant 1 an favorise la carence | Le lait de vache non adapté avant 1 an protège de la carence",
                          "V La prématurité expose à la carence | La prématurité protège de la carence",
                          "F Un régime végétalien n’a pas d’impact sur le fer | Un régime végétalien expose à la carence")))
C(Carte("fer-v-surcharge", "219-11", "biologie", "Affirmer une surcharge en fer", "single", 6,
    "Ferritine 900 µg/L, coefficient de saturation 70 %. Diagnostic à évoquer ?",
    ["Hémochromatose HFE"],
    ["Génétique", "Transferrine", "Saignées"],
    "Saturation > 45 %",
    "Une hyperferritinémie avec coefficient de saturation de la transferrine > 45 % signe une surcharge en fer : hémochromatose HFE (homozygotie C282Y) à rechercher. Hyperferritinémie avec saturation normale : inflammation, alcool, syndrome métabolique, cytolyse.",
    HASH, saisie=unique("+Hémochromatose HFE", "Syndrome inflammatoire", "Syndrome métabolique", "Hépatopathie alcoolique")))
C(Carte("fer-v-bilan", "219-15", "imagerie", "Bilan d’une carence martiale", "single", 6,
    "Homme, ferritine à 8 µg/L : examen prioritaire ?",
    ["Endoscopies haute et basse"],
    ["Saignement occulte", "Côlon", "Estomac"],
    "Cause digestive",
    "Chez l’homme et la femme ménopausée, une carence martiale impose une recherche de saignement digestif : endoscopies haute (avec biopsies duodénales pour une maladie cœliaque) et basse. Chez la femme réglée, rechercher d’abord des ménorragies.",
    HASF, saisie=unique("+Endoscopies haute et basse", "Myélogramme", "Vitamine B12", "Scintigraphie")))
C(Carte("fer-v-bilan-enf", "219-17", "biologie", "Carence martiale de l’enfant : biologie", "single", 6,
    "Enfant pâle, anémie microcytaire : dosages confirmant la carence ?",
    ["Ferritine et CRP"],
    ["Réserves", "Inflammation", "Interpréter"],
    "Ensemble",
    "Chez l’enfant : NFS avec réticulocytes, ferritine (avec CRP, car l’inflammation l’élève faussement) et enquête alimentaire. Une ferritine basse affirme la carence. Électrophorèse de l’hémoglobine si microcytose sans carence (thalassémie).",
    PED, saisie=unique("+Ferritine et CRP", "Sidérémie", "Électrophorèse", "Myélogramme")))
C(Carte("fer-w-ttt-iv", "219-18", "medicaments", "Traitement de la carence martiale", "single", 6,
    "Carence martiale avec intolérance digestive au fer oral : alternative ?",
    ["Fer injectable"],
    ["Perfusion", "Intolérance", "Hôpital"],
    "Voie parentérale",
    "Le fer oral (plusieurs mois, jusqu’à normalisation de la ferritine) est la règle ; le fer IV est réservé à l’intolérance, la malabsorption, l’échec, les pertes importantes ou un besoin rapide.",
    HEMA, saisie=unique("+Fer injectable", "Transfusion", "Vitamine B12", "EPO")))
C(Carte("fer-w-signes-ongles", "219-05", "signes", "Signes de carence martiale", "single", 6,
    "Ongles concaves en cuillère chez une femme anémique : nom ?",
    ["Koïlonychie"],
    ["Ongles", "Phanères", "Forme"],
    "Signe de carence",
    "Signes de carence martiale : pâleur, asthénie, koïlonychie, ongles cassants, chute des cheveux, perlèche, glossite, pica, syndrome des jambes sans repos.",
    HEMA, saisie=unique("+Koïlonychie", "Hippocratisme digital", "Leuconychie", "Onychomycose")))
C(Carte("fer-w-enf-lait", "219-07", "etiologies", "Carence martiale de l’enfant", "single", 6,
    "Nourrisson nourri au lait de vache demi-écrémé : risque ?",
    ["Carence martiale"],
    ["Lait de croissance", "Apports", "Diversification"],
    "Alimentation inadaptée",
    "Le lait de vache non adapté avant 1 an (voire 3 ans) expose à la carence martiale ; autres facteurs : prématurité, gémellité, régime végétalien, saignements.",
    PED, saisie=unique("+Carence martiale", "Hypercalcémie", "Rachitisme hypophosphatémique", "Surcharge en fer")))
C(Carte("fer-w-surch-cst", "219-11", "biologie", "Surcharge en fer", "single", 6,
    "Paramètre biologique affirmant une surcharge en fer devant une hyperferritinémie ?",
    ["Coefficient de saturation élevé"],
    ["Transferrine", "Seuil", "Fer sérique"],
    "Au-dessus de 45 %",
    "Une hyperferritinémie avec coefficient de saturation de la transferrine > 45 % évoque une surcharge (hémochromatose) ; avec saturation normale : inflammation, alcool, syndrome métabolique, cytolyse.",
    HASF, saisie=unique("+Coefficient de saturation élevé", "CRP élevée", "VGM bas", "Réticulocytes élevés")))
C(Carte("fer-w-causes-homme", "219-13", "etiologies", "Causes de carence martiale", "single", 6,
    "Homme avec carence martiale : explorations prioritaires ?",
    ["Endoscopies digestives"],
    ["Saignement occulte", "Côlon", "Estomac"],
    "Cause digestive",
    "Chez l’homme et la femme ménopausée, une carence martiale impose la recherche d’un saignement digestif (fibroscopie et coloscopie), notamment cancer colorectal. Chez la femme réglée : ménorragies.",
    HEMA, saisie=unique("+Endoscopies digestives", "Myélogramme", "Scanner cérébral", "Vitamine B12")))
C(Carte("fer-w-def-carence", "219-01", "biologie", "Définition de la carence martiale", "single", 6,
    "Marqueur le plus précoce d’une carence martiale ?",
    ["Ferritine basse"],
    ["Réserves", "Stock", "Dosage"],
    "Avant l’anémie",
    "La carence martiale est une diminution des réserves en fer, traduite par une ferritine basse ; elle précède l’anémie microcytaire, qui n’apparaît qu’à un stade avancé.",
    HEMA, saisie=unique("+Ferritine basse", "Anémie microcytaire", "Réticulocytes bas", "Thrombocytose")))
C(Carte("fer-w-def-surch", "219-02", "maladies", "Définition de la surcharge en fer", "single", 6,
    "Hyperferritinémie à 600 µg/L avec saturation à 25 % chez un buveur : surcharge en fer ?",
    ["Pas forcément"],
    ["Alcool", "Inflammation", "Saturation normale"],
    "Hyperferritinémie isolée",
    "La surcharge en fer est un excès de fer dans les tissus ; une hyperferritinémie n’en est pas synonyme : à saturation normale, penser alcool, syndrome métabolique, inflammation, cytolyse.",
    HASF, saisie=unique("+Pas forcément", "Oui, hémochromatose", "Oui, saignées", "Oui, transfusion")))
C(Carte("fer-w-bio-recep", "219-10", "biologie", "Biologie de la carence martiale", "single", 6,
    "Anémie microcytaire avec inflammation : ferritine normale haute. Marqueur complémentaire ?",
    ["Coefficient de saturation"],
    ["Transferrine", "Fer sérique", "Interprétation"],
    "Ferritine faussée",
    "L’inflammation élève la ferritine et masque une carence : un coefficient de saturation de la transferrine bas (< 20 %) avec ferritine < 100 µg/L évoque une carence associée.",
    HEMA, saisie=unique("+Coefficient de saturation", "Haptoglobine", "LDH", "Électrophorèse")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("fer-s-sig1", "219-05", "signes", "Plummer-Vinson", "single", 6,
    "Carence martiale ancienne avec dysphagie haute : syndrome évoqué ?",
    ["Syndrome de Plummer-Vinson"],
    ["Membrane", "Œsophage", "Femme"],
    "Carence tissulaire",
    "Carence martiale : signes d’anémie (pâleur, asthénie, dyspnée, souffle fonctionnel, troubles de concentration) et de carence tissulaire (ongles fragiles, koïlonychie, chute des cheveux, perlèche, glossite, pica, dysphagie du syndrome de Plummer-Vinson).",
    HEMA, saisie=unique("+Syndrome de Plummer-Vinson", "Achalasie", "Œsophagite à éosinophiles", "Diverticule de Zenker")))
C(Carte("fer-s-sig2", "219-05", "signes", "Carence tissulaire", "truefalse", 5,
    "Signes de carence martiale : vrai ou faux ?",
    ["Perlèche, chute des cheveux, souffle"],
    ["Phanères", "Lèvres", "Auscultation"],
    "Clinique",
    "Carence martiale : pâleur, asthénie, dyspnée d’effort, souffle fonctionnel, tachycardie ; troubles des phanères (ongles fragiles, koïlonychie, chute des cheveux), perlèche, glossite, pica.",
    HEMA, saisie=vrai_faux("V Une perlèche peut s’observer | Une perlèche oriente vers une carence en fer exclue",
                           "V Un souffle fonctionnel est possible | Un souffle impose une valvulopathie",
                           "V Une chute des cheveux est possible | Les cheveux sont épargnés")))
C(Carte("fer-s-bio1", "219-10", "biologie", "Ferritine", "single", 5,
    "Carence martiale : valeur seuil de ferritine habituelle ?",
    ["< 15 à 30 µg/L"],
    ["Réserves", "Laboratoire", "Hors inflammation"],
    "Seuil",
    "Une ferritine basse (généralement < 15 à 30 µg/L selon les laboratoires) affirme la carence martiale ; une valeur normale n’élimine pas une carence associée en cas d’inflammation (coefficient de saturation de la transferrine bas, récepteur soluble de la transferrine élevé).",
    HASF, saisie=unique("+< 15 à 30 µg/L", "< 200 µg/L", "> 300 µg/L", "Entre 200 et 500 µg/L")))
C(Carte("fer-s-bio2", "219-10", "biologie", "Chronologie", "order", 6,
    "Ordonne les anomalies biologiques d’une carence martiale qui s’installe.",
    ["Ferritine basse, saturation basse, anémie microcytaire"],
    ["Réserves", "Transport", "Érythropoïèse"],
    "Chronologie",
    "Carence martiale progressive : baisse de la ferritine (réserves), puis baisse du coefficient de saturation de la transferrine, puis anémie microcytaire hypochrome arégénérative.",
    HASF, saisie=ordre("Ferritine basse", "Saturation de la transferrine basse", "Microcytose", "Anémie arégénérative")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("fer-j-sur1", "219-11", "biologie", "Hyperferritinémie sans surcharge", "single", 5,
    "Ferritine 600 µg/L, saturation 25 %, syndrome métabolique : diagnostic probable ?",
    ["Hépatosidérose dysmétabolique"],
    ["Coefficient normal", "Stéatose"],
    "Interprétation",
    "Devant une hyperferritinémie, le coefficient de saturation de la transferrine tranche : > 45 % évoque une surcharge génétique (HFE) ; normal, il oriente vers l’inflammation, l’alcool, la cytolyse ou le syndrome métabolique (hépatosidérose dysmétabolique, surcharge modérée).",
    EASL, saisie=unique("+Hépatosidérose dysmétabolique", "Hémochromatose HFE homozygote", "Anémie ferriprive", "Thalassémie majeure transfusée")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("fer-h-enf1", "219-17", "biologie", "Carence martiale : cœliaquie", "single", 5,
    "Carence martiale de l’enfant résistante au fer oral : dosage à demander ?",
    ["Anti-transglutaminase"],
    ["Malabsorption", "Gluten"],
    "Bilan",
    "Première intention : NFS, réticulocytes, ferritine, CRP ; enquête alimentaire (lait de vache en excès) ; anticorps anti-transglutaminase si suspicion de maladie cœliaque ou échec du fer oral. Électrophorèse de l’hémoglobine si microcytose avec ferritine normale.",
    PED, saisie=unique("+Anti-transglutaminase", "Électrophorèse", "Myélogramme", "Hepcidine")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("fer-g-cau1", "219-13", "etiologies", "Carence martiale : nourrisson", "single", 6,
    "Jeune enfant, anémie microcytaire, 1 L de lait de vache par jour : cause ?",
    ["Apports insuffisants en fer"],
    ["Alimentation", "Croissance"],
    "Enfant",
    "Carence martiale de l’enfant : apports insuffisants (lait de vache non enrichi, diversification pauvre) et besoins de croissance, prématurité ; adulte : saignements gynécologiques (femme réglée) ou digestifs (homme, femme ménopausée), malabsorption (maladie cœliaque, gastrite atrophique).",
    PED, saisie=unique("+Apports insuffisants en fer", "Thalassémie mineure héréditaire", "Saignement méconnu du diverticule", "Inflammation chronique sous-jacente")))
C(Carte("fer-g-bil1", "219-15", "biologie", "Carence martiale : inflammation", "single", 6,
    "Anémie microcytaire, CRP élevée, ferritine à 80 µg/L : examen complémentaire ?",
    ["Coefficient de saturation de la transferrine"],
    ["Inflammation", "Fer sérique"],
    "Bilan",
    "Bilan de carence martiale : ferritine en première intention (< 15-30 µg/L = carence) ; si inflammation, la ferritine est faussement normale : doser le coefficient de saturation de la transferrine (< 16-20 %) ou les récepteurs solubles.",
    HASF, saisie=unique("+Coefficient de saturation de la transferrine", "Électrophorèse de l’hémoglobine d’emblée", "Myélogramme avec coloration de Perls du fer", "Vitamine B12 et folates")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("fer-b-def1", "219-01", "biologie", "Étapes de la carence martiale", "order", 5,
    "Carence martiale : ordre d’apparition ?",
    ["Ferritine basse", "Fer sérique bas", "Microcytose", "Anémie"],
    ["Réserves", "Stade avancé"],
    "Séquence",
    "La carence martiale épuise d’abord les réserves (ferritine basse), puis le fer circulant baisse (fer sérique, CST), puis apparaissent microcytose et hypochromie, et enfin l’anémie microcytaire hypochrome arégénérative, qui n’apparaît qu’à un stade avancé quand la carence se prolonge.",
    HEMA, saisie=ordre("Ferritine basse", "Fer sérique bas", "Microcytose", "Anémie")))
C(Carte("fer-b-def2", "219-01", "biologie", "Anémie ferriprive", "single", 4,
    "Anémie par carence martiale : profil ?",
    ["Microcytaire arégénérative"],
    ["Hypochrome", "Réticulocytes"],
    "Profil",
    "L’anémie ferriprive est microcytaire, hypochrome et arégénérative ; elle n’apparaît qu’à un stade avancé.",
    HEMA, saisie=unique("+Microcytaire arégénérative", "Macrocytaire régénérative", "Normocytaire régénérative", "Macrocytaire arégénérative")))
C(Carte("fer-b-trt1", "219-18", "prises-en-charge", "Fer oral", "single", 4,
    "Fer oral de l’adulte : schéma moderne ?",
    ["Un jour sur deux"],
    ["Hepcidine", "Tolérance"],
    "Posologie",
    "Fer oral ≈ 100-200 mg/j de fer élément chez l’adulte, de plus en plus un jour sur deux à distance des repas (meilleure absorption, hepcidine), au moins 3 mois après normalisation de l’hémoglobine. Crise réticulocytaire vers J7-10. Fer IV si malabsorption, intolérance, besoin de correction rapide ou carence sévère avant chirurgie. Transfusion seulement si anémie mal tolérée. Toujours traiter la cause.",
    HASF, saisie=unique("+Un jour sur deux", "Trois fois par jour au repas", "Une fois par semaine", "Pendant le repas avec du thé")))
C(Carte("fer-b-trt2", "219-18", "prises-en-charge", "Fer injectable", "multiple", 4,
    "Indications du fer intraveineux ?",
    ["Malabsorption", "Intolérance au fer oral", "Carence sévère avant chirurgie"],
    ["Correction rapide", "MICI"],
    "Indications",
    "Fer IV : malabsorption (MICI, chirurgie bariatrique), intolérance ou échec du fer oral, besoin de correction rapide (carence sévère avant chirurgie, fin de grossesse).",
    HEMA, saisie=multiple("+Malabsorption", "+Intolérance au fer oral", "+Carence sévère avant chirurgie", "Ferritine à 80 µg/L", "Anémie bien tolérée à 11 g/dL")))
C(Carte("fer-b-trt3", "219-18", "prises-en-charge", "Efficacité du fer", "single", 5,
    "Fer oral : crise réticulocytaire attendue ?",
    ["Vers J7-10"],
    ["Réponse", "Contrôle"],
    "Délai",
    "La crise réticulocytaire survient vers J7-10 ; l’hémoglobine remonte en quelques semaines, la ferritine se normalise plus tard.",
    HEMA, saisie=unique("+Vers J7-10", "Dès la 6e heure", "Après 3 mois", "Au bout de 6 mois")))
C(Carte("fer-b-enf2", "219-07", "etiologies", "Diverticule de Meckel", "single", 5,
    "Enfant, anémie ferriprive et rectorragies indolores : cause ?",
    ["Diverticule de Meckel"],
    ["Muqueuse gastrique", "Scintigraphie"],
    "Saignement",
    "Le diverticule de Meckel (muqueuse gastrique ectopique) donne des rectorragies indolores et une carence martiale ; scintigraphie au technétium.",
    PED, saisie=unique("+Diverticule de Meckel", "Maladie cœliaque", "Invagination intestinale aiguë", "Fissure anale")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("fer-m-trt1", "219-19", "prises-en-charge", "Saignées de l’hémochromatose", "multiple", 5,
    "Hémochromatose : modalités des saignées ?",
    ["Hebdomadaires en induction", "400 à 500 mL", "Ferritine < 50 µg/L", "Entretien tous les 2 à 4 mois"],
    ["Phlébotomie", "Fer"],
    "Modalités",
    "Saignées de 400 à 500 mL, hebdomadaires en phase d’induction jusqu’à une ferritine inférieure à 50 µg/L, puis espacées tous les 2 à 4 mois en entretien ; pas de supplémentation en fer ni en vitamine C, éviter l’alcool. Surcharge secondaire (transfusionnelle) : chélateurs (déféroxamine sous-cutanée, déférasirox).",
    HASH, saisie=multiple("+Hebdomadaires en induction", "+400 à 500 mL", "+Ferritine < 50 µg/L", "+Entretien tous les 2 à 4 mois", "Vitamine C quotidienne", "Mensuelles en induction")))
C(Carte("fer-m-trt2", "219-19", "medicaments", "Surcharge transfusionnelle", "single", 5,
    "Surcharge en fer post-transfusionnelle : traitement ?",
    ["Chélateur du fer"],
    ["Thalassémie", "Saignée"],
    "Traitement",
    "La surcharge transfusionnelle (thalassémie) ne permet pas les saignées : chélateurs (déféroxamine sous-cutanée, déférasirox).",
    HEMA, saisie=unique("+Chélateur du fer", "Saignées hebdomadaires", "Vitamine C", "Fer IV")))
C(Carte("fer-m-def1", "219-02", "biologie", "Hyperferritinémie", "single", 5,
    "Hyperferritinémie : cause la plus fréquente ?",
    ["Inflammation"],
    ["Ferritine", "Saturation"],
    "Cause",
    "Une hyperferritinémie n’est pas synonyme de surcharge : elle est le plus souvent due à une inflammation, un syndrome métabolique, une cytolyse ou l’alcool (penser alcool) ; la surcharge vraie s’accompagne d’un coefficient de saturation de la transferrine élevé (hémochromatose) et touche foie, pancréas, cœur, hypophyse.",
    HASF, saisie=unique("+Inflammation", "Hémochromatose", "Transfusions", "Porphyrie")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("fer-r-dd1", "219-12", "biologie", "Microcytose sans carence", "match", 5,
    "Associer profil biologique et diagnostic",
    ["Associer"],
    ["Ferritine", "Électrophorèse"],
    "Différentiels",
    "Carence martiale : ferritine basse, coefficient de saturation bas ; anémie inflammatoire : ferritine normale ou haute, CRP élevée ; thalassémie : microcytose marquée avec nombre de globules rouges normal ou élevé, ferritine normale, électrophorèse de l’hémoglobine ; anémie sidéroblastique et saturnisme plus rares.",
    HEMA, saisie=appariement(("Ferritine basse", "Carence martiale"), ("Ferritine haute et CRP élevée", "Inflammation"), ("Globules rouges nombreux, VGM 62 fL", "Thalassémie"), ("Liseré gingival", "Saturnisme"))))
C(Carte("fer-r-sur1", "219-14", "etiologies", "Surcharges en fer", "match", 5,
    "Associer situation et type de surcharge en fer",
    ["Associer"],
    ["Génétique", "Secondaire"],
    "Causes",
    "Surcharges génétiques : hémochromatose HFE (C282Y homozygote), la plus fréquente maladie génétique de l’adulte en Europe du Nord ; secondaires : transfusions répétées, hémolyse chronique (thalassémie), dysérythropoïèse, apports parentéraux excessifs, hépatopathies ; l’hépatosidérose dysmétabolique est une surcharge modérée.",
    HASH, saisie=appariement(("C282Y homozygote", "Hémochromatose HFE"), ("Thalassémie majeure", "Transfusions"), ("Syndrome métabolique", "Hépatosidérose dysmétabolique"), ("Fer IV répété", "Apports parentéraux"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("fer-t-bil1", "219-16", "biologie", "Bilan de surcharge en fer", "order", 4,
    "Suspicion d’hémochromatose : ordre des examens ?",
    ["Saturation de la transferrine", "Mutation C282Y", "IRM hépatique"],
    ["45 %", "Ferritine"],
    "Démarche",
    "Saturation de la transferrine et ferritine ; si saturation supérieure à 45 % : recherche de la mutation C282Y du gène HFE (consentement écrit, information de la parentèle) ; IRM hépatique pour quantifier la surcharge si doute ; biopsie hépatique souvent remplacée par l’élastométrie, elle se discute pour évaluer la fibrose si ferritine supérieure à 1 000 µg/L.",
    HASH, saisie=ordre("Saturation de la transferrine", "Mutation C282Y", "IRM hépatique")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("fer-i-ong1", "219-08", "signes", "Ongles et carence martiale", "unique", 3,
    "Ongles concaves en cuillère : carence en cause ?",
    ["Fer"],
    ["Koïlonychie", "Ongles fragiles"],
    "Ongles",
    "La koïlonychie (ongles concaves en cuillère, fins, fragiles) est une manifestation tissulaire de la carence martiale prolongée ; elle régresse avec la recharge en fer.",
    HEMA, saisie=unique("+Fer", "Vitamine B12", "Zinc", "Vitamine C")))
C(Carte("fer-i-ong2", "219-08", "signes", "Koïlonychie", "vrai_faux", 4,
    "Koïlonychie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cuillère", "Martial"],
    "Ongles",
    "Manifestation tissulaire d’une carence martiale prolongée ; ongles fins, fragiles, concaves ; régression avec la recharge en fer.",
    HEMA, saisie=vrai_faux("V Carence martiale prolongée | Carence martiale de quelques jours", "V Régression avec la recharge en fer | Persistance malgré la recharge en fer", "V Ongles fragiles | Ongles épaissis")))
C(Carte("fer-i-mel1", "219-09", "signes", "Mélanodermie : causes", "match", 4,
    "Contexte de mélanodermie et cause : appariez.",
    ["Appariement"],
    ["Pigmentation", "Peau"],
    "Mélanodermie",
    "Mélanodermie avec diabète et atteinte hépatique (« diabète bronzé ») : hémochromatose évoluée, plus marquée sur les zones exposées. Avec asthénie, hypotension et pigmentation des muqueuses : insuffisance surrénale lente.",
    HASH, saisie=appariement(("Diabète et hépatopathie", "Hémochromatose"), ("Taches ardoisées buccales", "Insuffisance surrénale lente"), ("Diabète bronzé", "Surcharge en fer"))))
C(Carte("fer-i-mel2", "219-09", "maladies", "Diabète bronzé", "unique", 3,
    "Mélanodermie, diabète et hépatomégalie : diagnostic ?",
    ["Hémochromatose"],
    ["Ferritine", "Coefficient de saturation"],
    "Surcharge",
    "La triade mélanodermie, diabète et atteinte hépatique (« diabète bronzé ») évoque une hémochromatose évoluée : coefficient de saturation de la transferrine, ferritine, mutation C282Y.",
    HASH, saisie=unique("+Hémochromatose", "Maladie de Wilson", "Porphyrie cutanée tardive", "Insuffisance surrénale lente")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("fer-l-abs1", "219-04", "mecanismes", "Sites d’absorption du fer", "match", 3,
    "Site et rôle : appariez.",
    ["Appariement"],
    ["Carence", "Digestif"],
    "Sites",
    "Deux sites : l’estomac, dont l’acidité réduit le fer ferrique en fer ferreux absorbable (carence après gastrectomie, sous inhibiteurs de la pompe à protons au long cours, gastrite atrophique, infection à Helicobacter pylori) ; le duodénum et le jéjunum proximal, lieu de l’absorption (maladie cœliaque, bypass gastrique).",
    HEMA, saisie=appariement(("Estomac", "Acidité réduisant le fer"), ("Duodénum", "Absorption du fer"), ("Maladie cœliaque", "Atrophie de l’intestin proximal"))))
C(Carte("fer-l-abs2", "219-04", "etiologies", "Carence martiale par malabsorption", "multiple", 3,
    "Carence martiale par défaut d’absorption : causes ?",
    ["Gastrectomie", "IPP au long cours", "Helicobacter pylori"],
    ["Carence", "Digestif"],
    "Causes",
    "Défaut d’absorption du fer : gastrectomie, inhibiteurs de la pompe à protons au long cours, gastrite atrophique auto-immune, infection à Helicobacter pylori, maladie cœliaque, bypass gastrique.",
    HEMA, saisie=multiple("+Gastrectomie", "+IPP au long cours", "+Helicobacter pylori", "Ménorragies", "Saignement digestif occulte")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("fer-a-met1", "219-03", "mecanismes", "Métabolisme du fer", "truefalse", 3,
    "Métabolisme du fer : vrai ou faux ?",
    ["Évaluer"],
    ["Absorption", "Recyclage"],
    "Physiologie",
    "L’organisme contient 3 à 4 g de fer. L’essentiel du fer de l’érythropoïèse (20 à 25 mg par jour) est recyclé par les macrophages à partir des hématies sénescentes ; l’absorption duodénale (1 à 2 mg/j) compense les pertes. L’hepcidine, d’origine hépatique, bloque la ferroportine et réduit absorption et relargage.",
    HEMA, saisie=vrai_faux("V Recyclage macrophagique majoritaire | Absorption digestive majoritaire", "V Hepcidine d’origine hépatique | Hepcidine d’origine rénale", "V Hepcidine bloquant la ferroportine | Hepcidine activant la ferroportine")))
C(Carte("fer-a-met2", "219-03", "mecanismes", "Hepcidine", "unique", 3,
    "Hepcidine : mécanisme d’action ?",
    ["Blocage de la ferroportine"],
    ["Foie", "Inflammation"],
    "Régulation",
    "L’hepcidine, synthétisée par le foie (augmentée par l’inflammation), dégrade la ferroportine : moindre absorption duodénale et séquestration du fer dans les macrophages.",
    HEMA, saisie=unique("+Blocage de la ferroportine", "Stimulation de la transferrine", "Hausse de l’absorption duodénale", "Dégradation de la ferritine")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("fer-c-bil1", "219-15", "prises-en-charge", "Bilan d’une carence martiale", "order", 3,
    "Homme, carence martiale sans cause évidente : exploration ?",
    ["Gastroscopie et coloscopie", "Sérologie de la maladie cœliaque", "Vidéocapsule du grêle"],
    ["Fer", "Digestif"],
    "Séquence",
    "Chez l’homme et la femme ménopausée, une carence martiale impose une recherche de saignement digestif : gastroscopie (avec biopsies duodénales) et coloscopie, sérologie de la maladie cœliaque selon le contexte, puis vidéocapsule de l’intestin grêle si négatif. Chez la femme réglée, rechercher d’abord des ménorragies.",
    HASF, saisie=ordre("Gastroscopie et coloscopie", "Sérologie de la maladie cœliaque", "Vidéocapsule du grêle")))
C(Carte("fer-c-bil2", "219-15", "prises-en-charge", "Carence martiale de la femme réglée", "unique", 3,
    "Femme réglée, carence martiale : première cause à rechercher ?",
    ["Ménorragies"],
    ["Fer", "Saignement"],
    "Orientation",
    "Chez la femme réglée, rechercher d’abord des ménorragies ; en l’absence de cause gynécologique, explorer le tube digestif.",
    HASF, saisie=unique("+Ménorragies", "Cancer colique", "Maladie cœliaque", "Ulcère gastrique")))
C(Carte("fer-c-bil3", "219-15", "biologie", "Ferritine", "truefalse", 3,
    "Bilan martial : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fer", "Inflammation"],
    "Interprétation",
    "Une ferritine basse affirme la carence martiale ; une ferritine normale n’élimine pas une carence en cas d’inflammation (coefficient de saturation de la transferrine utile).",
    HASF, saisie=vrai_faux("V Ferritine basse : carence certaine | Ferritine basse : carence douteuse", "V Inflammation masque la carence | Inflammation abaisse la ferritine", "V Saturation de la transferrine utile si inflammation | Saturation de la transferrine inutile si inflammation")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("fer-n2-enf1", "219-17", "biologie", "Carence martiale de l’enfant", "multiple", 3,
    "Carence martiale de l’enfant : examens d’orientation étiologique ?",
    ["Anticorps anti-transglutaminase", "Recherche de saignement digestif", "Enquête alimentaire"],
    ["Fer", "Enfant"],
    "Cause",
    "Confirmer par la ferritine (avec CRP, car l’inflammation l’élève faussement). Recherche orientée d’une cause : apports (lait de vache en excès, régime), anticorps anti-transglutaminase si suspicion de maladie cœliaque, saignement digestif selon le contexte. Électrophorèse de l’hémoglobine si microcytose avec ferritine normale.",
    HEMA, saisie=multiple("+Anticorps anti-transglutaminase", "+Recherche de saignement digestif", "+Enquête alimentaire", "Myélogramme", "Scanner abdominal")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("fer-q2-cau1", "219-13", "etiologies", "Causes de carence martiale", "match", 3,
    "Terrain et cause principale de carence martiale : appariez.",
    ["Appariement"],
    ["Fer", "Terrain"],
    "Causes",
    "Femme non ménopausée : ménorragies. Homme ou femme ménopausée : saignement digestif (cancer colorectal à éliminer). Enfant : apports insuffisants et besoins de croissance dominent. Malabsorption : maladie cœliaque, gastrite atrophique. Dons de sang répétés, besoins accrus (grossesse).",
    HEMA, saisie=appariement(("Femme de 30 ans", "Ménorragies"), ("Homme de 60 ans", "Saignement digestif"), ("Nourrisson", "Apports insuffisants"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("fer-s2-sur1", "219-11", "biologie", "Surcharge en fer : biologie", "truefalse", 3,
    "Paramètres d’une surcharge en fer : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fer", "Ferritine"],
    "Surcharge",
    "Une hyperferritinémie n’affirme pas une surcharge : elle est le plus souvent due à l’inflammation, l’alcool, la cytolyse, le syndrome métabolique ou un syndrome d’activation macrophagique. Le coefficient de saturation de la transferrine > 45 % est à rechercher : élevé, il oriente vers une surcharge (hémochromatose) ; l’IRM hépatique quantifie le fer.",
    EASL, saisie=vrai_faux("V Saturation > 45 % : surcharge | Saturation > 45 % : carence", "V Ferritine élevée : souvent inflammatoire | Ferritine élevée : surcharge certaine", "V IRM hépatique quantifie le fer | IRM hépatique inutile")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("fer-w2-sur1", "219-06", "signes", "Signes de surcharge en fer", "multiple", 2,
    "Hémochromatose : signes de surcharge en fer ?",
    ["Asthénie", "Arthropathie (« poignée de main douloureuse »)", "Mélanodermie", "Insuffisance cardiaque"],
    ["Ferritine", "Foie"],
    "Surcharge",
    "Signes de surcharge : asthénie, arthropathie des 2e et 3e MCP (« poignée de main douloureuse »), mélanodermie, hépatomégalie puis cirrhose, diabète, hypogonadisme, cardiomyopathie (insuffisance cardiaque, troubles du rythme). Chez la femme, l’expression est plus tardive du fait des pertes menstruelles, des grossesses.",
    HASH, saisie=multiple("+Asthénie", "+Arthropathie (« poignée de main douloureuse »)", "+Mélanodermie", "+Insuffisance cardiaque", "Hypertrophie gingivale", "Ictère cutanéomuqueux intense")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("fer-x2-bil1", "219-16", "biologie", "Bilan d’une surcharge en fer", "truefalse", 2,
    "Surcharge en fer, bilan : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fer", "Foie"],
    "Ferritine",
    "Bilan : coefficient de saturation de la transferrine (CST) et ferritine ; génotypage HFE si saturation supérieure à 45 % (consentement écrit, information de la parentèle). IRM hépatique pour quantifier la surcharge si doute ; biopsie hépatique discutée pour évaluer la fibrose si ferritine supérieure à 1 000 µg/L, hépatomégalie ou transaminases élevées.",
    HASH, saisie=vrai_faux("V Génotypage si saturation > 45 % | Génotypage si saturation > 15 %", "V Consentement écrit au génotypage | Génotypage sans consentement", "V Biopsie si ferritine > 1 000 µg/L | Biopsie de principe au diagnostic")))
C(Carte("fer-x2-mel1", "219-09", "signes", "Mélanodermie", "unique", 2,
    "Mélanodermie avec pigmentation des muqueuses : diagnostic ?",
    ["Insuffisance surrénale primaire"],
    ["Peau", "Pigment"],
    "Muqueuses",
    "Mélanodermie de l’hémochromatose évoluée : plus marquée sur les zones exposées, sans pigmentation des muqueuses. Une pigmentation des muqueuses (taches ardoisées buccales) oriente vers l’insuffisance surrénale primaire (excès d’ACTH).",
    HASH, saisie=unique("+Insuffisance surrénale primaire", "Hémochromatose génétique évoluée", "Vitiligo", "Mélanome")))
C(Carte("fer-x2-ttt1", "219-19", "prises-en-charge", "Traitement de la surcharge en fer", "truefalse", 2,
    "Traitement de la surcharge en fer : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fer", "Foie"],
    "Déplétion",
    "Hémochromatose HFE : saignées ; pas de supplémentation en fer ni en vitamine C, éviter l’alcool. Surcharge secondaire (anémie) : chélateurs, déférasirox per os, déféroxamine sous-cutanée, défériprone.",
    HASH, saisie=vrai_faux("V Saignées dans l’hémochromatose HFE | Chélateurs en première intention dans l’hémochromatose HFE", "V Éviter la vitamine C | Supplémenter en vitamine C", "V Chélateurs si anémie | Saignées si anémie sévère")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("fer-c3-dose1", "219-18", "medicaments", "Fer oral : modalités", "multiple", 2,
    "Fer oral de l’adulte : modalités de prise ?",
    ["Un jour sur deux", "À distance des repas", "Plusieurs mois"],
    ["Fer", "Anémie"],
    "Modalités",
    "Fer oral ≈ 100-200 mg/j de fer élément chez l’adulte, un jour sur deux à distance des repas (meilleure absorption, moins de troubles digestifs), 3 à 6 mois jusqu’à recharge des réserves ; crise réticulocytaire vers J7-10, l’hémoglobine remonte en quelques semaines, la ferritine se normalise plus tard ; fer IV si intolérance, malabsorption, besoin de correction rapide ; transfusion seulement si anémie mal tolérée.",
    HASF, saisie=multiple("+Un jour sur deux", "+À distance des repas", "+Plusieurs mois", "Avec du thé pour la tolérance", "Arrêt dès normalisation de l’hémoglobine")))
C(Carte("fer-c3-trans1", "219-18", "prises-en-charge", "Carence martiale : transfusion", "unique", 2,
    "Anémie ferriprive : indication de la transfusion ?",
    ["Mauvaise tolérance clinique"],
    ["Fer", "Hémoglobine"],
    "Indication",
    "Traitement de la carence martiale : traiter la cause, fer oral (ou IV si intolérance, malabsorption, besoin de correction rapide) ; transfusion seulement si anémie mal tolérée (angor, insuffisance cardiaque, signes de choc), quel que soit le taux d’hémoglobine.",
    HASF, saisie=unique("+Mauvaise tolérance clinique", "Hémoglobine inférieure à 10 g/dL", "Ferritine indosable", "Échec du fer oral à J7")))
C(Carte("fer-c3-enf1", "219-07", "etiologies", "Carence martiale de l’enfant : terrain", "multiple", 2,
    "Enfant : situations à risque de carence martiale ?",
    ["Petit poids de naissance", "Gémellité", "Lait de vache en excès"],
    ["Enfant", "Fer"],
    "Situations",
    "Situations à risque chez l’enfant : prématurité, petit poids de naissance, gémellité, carence martiale maternelle, insuffisance de lait de croissance chez le jeune enfant (lait de vache avant 1 an ou en excès), période de 6 mois à 3 ans, adolescence (croissance, règles) ; saignement digestif (diverticule de Meckel : muqueuse gastrique ectopique qui donne des rectorragies indolores).",
    PED, saisie=multiple("+Petit poids de naissance", "+Gémellité", "+Lait de vache en excès", "Allaitement prolongé avec diversification", "Menus riches en viande")))
C(Carte("fer-c3-rstf1", "219-10", "biologie", "Carence et inflammation", "unique", 3,
    "Anémie inflammatoire avec suspicion de carence martiale associée : marqueur utile ?",
    ["Récepteur soluble de la transferrine"],
    ["Ferritine", "CRP"],
    "Marqueur",
    "La ferritine augmente dans l’inflammation : une valeur normale n’élimine pas une carence martiale associée (la ferritine peut être faussement normale) ; coefficient de saturation de la transferrine abaissé dans les deux situations ; récepteur soluble de la transferrine élevé dans la carence, normal dans l’inflammation pure.",
    HEMA, saisie=unique("+Récepteur soluble de la transferrine", "Fer sérique sans autre dosage associé", "Haptoglobine", "Vitamine B9 sérique")))
C(Carte("fer-c3-adu1", "219-13", "etiologies", "Carence martiale de l’homme", "multiple", 2,
    "Carence martiale de l’homme adulte : causes à rechercher ?",
    ["Cancer colorectal", "Maladie cœliaque", "Gastrite atrophique"],
    ["Fer", "Digestif"],
    "Causes",
    "Carence martiale de l’adulte : chez la femme réglée, ménorragies ; chez l’homme et la femme ménopausée, saignement digestif (cancer colorectal à éliminer, ulcère, angiodysplasie) ; malabsorption (maladie cœliaque, gastrite atrophique, chirurgie bariatrique) ; dons de sang répétés ; besoins accrus (grossesse) ; chez l’enfant, les besoins de croissance dominent.",
    HEMA, saisie=multiple("+Cancer colorectal", "+Maladie cœliaque", "+Gastrite atrophique", "Ménorragies", "Hémolyse")))
C(Carte("fer-c3-elec1", "219-17", "biologie", "Microcytose sans carence", "unique", 2,
    "Microcytose de l’enfant, ferritine normale sans inflammation : examen ?",
    ["Électrophorèse de l’hémoglobine"],
    ["Enfant", "Microcytose"],
    "Examen",
    "Première intention devant une suspicion de carence martiale de l’enfant : NFS, réticulocytes, ferritine avec CRP (car l’inflammation l’élève faussement) ; électrophorèse de l’hémoglobine si microcytose avec ferritine normale (thalassémie) ; anticorps anti-transglutaminase en cas d’échec du fer oral.",
    PED, saisie=unique("+Électrophorèse de l’hémoglobine", "Myélogramme", "Fibroscopie œso-gastro-duodénale", "Dosage de la vitamine B12")))
C(Carte("fer-c3-stad1", "219-01", "biologie", "Carence martiale : étapes", "order", 2,
    "Carence martiale qui s’installe : ordre des anomalies ?",
    ["Ordre"],
    ["Fer", "Ferritine"],
    "Étapes",
    "Carence martiale : diminution des réserves en fer ; d’abord la ferritine baisse (épuisement des réserves), puis le fer circulant baisse (coefficient de saturation de la transferrine bas, transferrine élevée), puis apparaissent microcytose et hypochromie, et l’anémie qui n’apparaît qu’à un stade avancé quand la carence se prolonge.",
    HEMA, saisie=ordre("Baisse de la ferritine", "Baisse du fer circulant", "Microcytose", "Anémie")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("fer-e3-hfe1", "219-06", "signes", "Hémochromatose : atteintes tardives", "multiple", 2,
    "Hémochromatose évoluée : atteintes viscérales ?",
    ["Cirrhose", "Cardiomyopathie", "Diabète"],
    ["Fer", "Organes"],
    "Atteintes",
    "Hémochromatose HFE (homozygotie C282Y) : signes précoces : asthénie, arthralgies (2e-3e MCP : « poignée de main douloureuse »), cytolyse modérée ; tardifs : mélanodermie, hépatomégalie, cirrhose (carcinome hépatocellulaire), diabète, cardiomyopathie, hypogonadisme, ostéoporose.",
    HEMA, saisie=multiple("+Cirrhose", "+Cardiomyopathie", "+Diabète", "Insuffisance surrénale", "Lithiase urinaire")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("fer-g3-trt1", "219-07", "medicaments", "Carence martiale : traitement oral", "multiple", 2,
    "Fer oral : conseils de prise ?",
    ["Prise à jeun", "Éviter le thé au moment de la prise", "Poursuivre après normalisation de l’hémoglobine"],
    ["Fer", "Traitement"],
    "Prise",
    "Carence martiale : traiter la cause ; fer oral (sulfate ou fumarate ferreux) à jeun, éventuellement un jour sur deux (meilleure absorption), éviter thé, café, IPP ; effets : selles noires, troubles digestifs ; durée 3 mois après normalisation de l’hémoglobine (reconstituer les réserves, ferritine) ; fer IV si intolérance ou malabsorption.",
    HASF, saisie=multiple("+Prise à jeun", "+Éviter le thé au moment de la prise", "+Poursuivre après normalisation de l’hémoglobine", "Arrêt dès la normalisation de l’hémoglobine", "Prise avec du café")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("fer-h3-cau1", "219-13", "etiologies", "Carence martiale : causes", "match", 2,
    "Associer chaque terrain à sa cause principale de carence martiale",
    ["Appariement"],
    ["Fer", "Anémie"],
    "Causes",
    "Carence martiale : cause gynécologique chez la femme réglée ; saignement digestif chez l’homme et la femme ménopausée ; malabsorption (maladie cœliaque, chirurgie bariatrique) ; dons de sang répétés ; chez l’enfant, besoins de croissance dominent (diversification pauvre, lait de vache non enrichi).",
    HEMA, saisie=appariement(("Femme réglée", "Pertes gynécologiques"), ("Homme adulte", "Saignement digestif"), ("Nourrisson", "Lait de vache non enrichi"), ("Après chirurgie bariatrique", "Malabsorption"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("fer-k3-mel1", "219-09", "signes", "Mélanodermie", "truefalse", 2,
    "Mélanodermie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Pigment"],
    "Hémochromatose",
    "La mélanodermie de l’hémochromatose est une pigmentation diffuse brun grisâtre, plus marquée sur les zones exposées ; elle évoque une hémochromatose évoluée (coefficient de saturation de la transferrine élevé, atteinte hépatique) ; autre cause de mélanodermie : insuffisance surrénale primaire, avec pigmentation des muqueuses (taches ardoisées buccales).",
    HEMA, saisie=vrai_faux("V Pigmentation brun grisâtre diffuse | Pigmentation rouge en plaques", "V Évoque une hémochromatose évoluée | Évoque une hémochromatose débutante", "F Taches ardoisées buccales dans l’hémochromatose | Taches ardoisées buccales dans l’insuffisance surrénale")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("fer-l3-enf1", "219-07", "etiologies", "Carence martiale de l’enfant", "multiple", 2,
    "Carence martiale chez l’enfant : situations à risque ?",
    ["Lait de vache avant 3 ans", "Prématurité", "Maladie cœliaque"],
    ["Enfant", "Fer"],
    "Situations",
    "Situations à risque chez l’enfant : prématurité et petit poids de naissance, période de 6 mois à 3 ans (croissance rapide), insuffisance de lait de croissance chez le jeune enfant (lait de vache), adolescence (règles), maladie cœliaque (malabsorption), saignements (diverticule de Meckel : muqueuse gastrique ectopique qui donne des rectorragies indolores) ; traitement martial poursuivi 3 mois après normalisation de l’hémoglobine.",
    PED, saisie=multiple("+Lait de vache avant 3 ans", "+Prématurité", "+Maladie cœliaque", "Allaitement par lait de croissance", "Diversification équilibrée")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("fer-o3-enf1", "219-07", "etiologies", "Carence martiale de l’enfant : situations", "multiple", 2,
    "Enfant : situations devant faire évoquer une carence en fer ?",
    ["Prématurité", "Lait de vache avant 1 an", "Adolescente avec règles abondantes", "Maladie cœliaque"],
    ["Fer", "Enfant"],
    "Situations à risque",
    "Situations à risque chez l’enfant : période de 6 mois à 3 ans (croissance rapide), prématurité et petit poids de naissance, insuffisance de lait de croissance chez le jeune enfant (lait de vache précoce), adolescence (règles), régime végétalien, saignements (diverticule de Meckel : muqueuse gastrique ectopique qui donne des rectorragies indolores), maladie cœliaque ; signes : pâleur, troubles du comportement, pica ; traitement martial poursuivi 3 mois après normalisation de l’hémoglobine.",
    PED, saisie=multiple("+Prématurité", "+Lait de vache avant 1 an", "+Adolescente avec règles abondantes", "+Maladie cœliaque", "Allaitement artificiel au lait de croissance", "Consommation de viande rouge régulière")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("fer-q3-age1", "219-07", "sante-publique", "Carence martiale de l’enfant : âge", "unique", 2,
    "Carence martiale de l’enfant : tranche d’âge la plus exposée ?",
    ["6 mois à 3 ans"],
    ["Enfant", "Fer"],
    "Âge",
    "Situations à risque de carence martiale chez l’enfant : prématurité, période de 6 mois à 3 ans (besoins élevés), insuffisance de lait de croissance chez le jeune enfant (lait de vache), adolescence (croissance, règles), saignements digestifs (diverticule de Meckel avec muqueuse gastrique ectopique qui donne des rectorragies indolores), maladie cœliaque.",
    PED, saisie=unique("+6 mois à 3 ans", "Naissance à 3 mois", "5 à 8 ans", "8 à 10 ans")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("fer-r3-mec1", "219-07", "etiologies", "Carence martiale et Meckel", "unique", 2,
    "Enfant, rectorragies indolores et carence martiale : cause à évoquer ?",
    ["Diverticule de Meckel"],
    ["Enfant", "Saignement"],
    "Cause",
    "Carence martiale de l’enfant : apports insuffisants (insuffisance de lait de croissance chez le jeune enfant, lait de vache précoce), besoins accrus (croissance rapide, prématurité), pertes digestives : le diverticule de Meckel, porteur d’une muqueuse gastrique ectopique, donne des rectorragies indolores ; malabsorption (maladie cœliaque).",
    PED, saisie=unique("+Diverticule de Meckel", "Fissure anale", "Invagination intestinale", "Maladie cœliaque")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("fer-t3-dur1", "219-18", "medicaments", "Fer oral : durée", "unique", 2,
    "Fer oral : jusqu’à quand poursuivre après normalisation de l’hémoglobine ?",
    ["Jusqu’à normalisation de la ferritine"],
    ["Fer", "Durée"],
    "Durée",
    "Fer oral ≈ 100-200 mg/j de fer élément chez l’adulte (ou une prise un jour sur deux), à jeun ; crise réticulocytaire vers J7-J10 ; l’hémoglobine se corrige en quelques semaines, la ferritine se normalise plus tard : poursuivre jusqu’à reconstitution des réserves ; fer IV si intolérance, malabsorption, besoin de correction rapide ; traiter la cause quel que soit le taux d’hémoglobine.",
    HASF, saisie=unique("+Jusqu’à normalisation de la ferritine", "Arrêt dès la normalisation de l’hémoglobine", "Une semaine de plus", "À vie")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("fer-ov1-ferr", "219-15", "biologie", "Bilan martial : premier examen", "unique", 3,
    "Anémie microcytaire : premier examen biologique du bilan martial ?",
    ["Ferritinémie"],
    ["Réserves", "Saturation de la transferrine"],
    "Première intention",
    "Suspicion de carence martiale : la ferritinémie est le seul examen de première intention (HAS) ; basse, elle affirme la carence ; normale ou élevée avec un syndrome inflammatoire, compléter par le coefficient de saturation de la transferrine ; le fer sérique isolé n’a pas d’intérêt ; une carence prouvée impose de rechercher un saignement digestif ou gynécologique.",
    HASF, saisie=unique("+Ferritinémie", "Fer sérique", "Électrophorèse de l’hémoglobine", "Myélogramme")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-219-01", "219-02", "mecanismes", "Fer", "unique", 5,
    "Surcharge en fer : organe le plus précocement atteint ?",
    ["Foie"],
    ["IRM", "Cirrhose possible"],
    "Anatomie",
    "Le foie stocke d’abord ; puis pancréas, cœur, hypophyse, articulations.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Foie", "Rate", "Cerveau", "Poumon")))
C(Carte("v70-219-02", "219-02", "etiologies", "Fer", "unique", 5,
    "Surcharge en fer par transfusions : à partir de combien de culots ?",
    ["20"],
    ["200 mg de fer par poche", "Chélateur"],
    "Nombre",
    "Après 10-20 CGR, ferritine > 1 000 µg/L : discuter un chélateur.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+20", "2", "5", "200")))
C(Carte("v70-219-03", "219-05", "signes", "Fer", "unique", 5,
    "Carence martiale : trouble du sommeil associé ?",
    ["Jambes sans repos"],
    ["Le soir", "Ferritine < 75 µg/L"],
    "Nutrition",
    "Le fer est utile à la voie dopaminergique : traiter si ferritine < 75 µg/L.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Jambes sans repos", "Somnambulisme", "Bruxisme", "Terreurs nocturnes")))
C(Carte("v70-219-04", "219-11", "biologie", "Fer", "unique", 5,
    "Coefficient de saturation : comment prélever pour l’interpréter ?",
    ["À jeun le matin"],
    ["Contrôle à distance", "Fer sérique variable"],
    "Biologie",
    "Le fer sérique varie dans la journée : prélèvement matinal à jeun, contrôlé.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+À jeun le matin", "Après le repas", "Pendant la fièvre", "Après l’effort")))
C(Carte("v70-219-05", "219-17", "etiologies", "Fer", "unique", 5,
    "Carence martiale du nourrisson : facteur de risque néonatal ?",
    ["Prématurité"],
    ["Réserves du 3e trimestre", "Fer dès 1 mois"],
    "Nutrition",
    "Les réserves en fer se constituent au 3e trimestre : supplémenter les prématurés.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Prématurité", "Naissance par césarienne", "Post-terme", "Sexe féminin")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-219-06", "219-05", "signes", "Carence martiale", "unique", 5,
    "Carence martiale : que devient la langue ?",
    ["Lisse et dépapillée"],
    ["Glossite", "Atrophie des muqueuses"],
    "Nutrition",
    "S’y ajoutent perlèche, cheveux cassants et ongles striés.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Lisse et dépapillée", "Noire et velue", "Gonflée avec empreintes dentaires", "Géographique")))
C(Carte("v70-219-07", "219-11", "imagerie", "Surcharge en fer", "unique", 5,
    "Quel examen mesure le fer du foie sans biopsie ?",
    ["IRM"],
    ["Séquences T2 étoile", "Suivi"],
    "Exploration",
    "La biopsie n’est plus nécessaire pour quantifier la surcharge.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+IRM", "Échographie", "Scanner injecté", "Fibroscan")))
C(Carte("v70-219-08", "219-11", "medicaments", "Hémochromatose", "unique", 5,
    "Hémochromatose HFE : quel traitement retire l’excès de fer ?",
    ["Saignées"],
    ["Hebdomadaires puis espacées", "Ferritine < 50 µg/L"],
    "Repère",
    "En cas d’anémie associée, on utilise un chélateur.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Saignées", "Régime sans viande", "Plasmaphérèse", "Dialyse")))
C(Carte("v70-219-09", "219-12", "biologie", "Anémie", "unique", 6,
    "Anémie inflammatoire : que devient la transferrine ?",
    ["Basse ou normale"],
    ["Fer sérique bas", "Ferritine haute"],
    "Biologie",
    "Dans la carence martiale, la transferrine monte.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Basse ou normale", "Toujours élevée", "Absente", "Saturée à 100 %")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-219-10", "219-10", "mecanismes", "Carence martiale", "unique", 7,
    "Carence martiale : que devient l’hepcidine ?",
    ["Elle s’effondre"],
    ["Absorption du fer favorisée", "Inverse de l’inflammation"],
    "Nutrition",
    "Elle bloque la ferroportine quand elle est haute.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Elle s’effondre", "Elle monte", "Elle reste fixe", "Elle double")))
C(Carte("v70-219-11", "219-10", "biologie", "Carence martiale", "unique", 7,
    "Carence martiale : que devient la transferrine ?",
    ["Elle augmente"],
    ["Capacité de fixation haute", "Baisse dans l’inflammation"],
    "Nutrition",
    "Le coefficient de saturation, lui, chute.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Elle augmente", "Elle s’effondre", "Elle est stable", "Elle disparaît")))
C(Carte("v70-219-12", "219-17", "seuils", "Carence martiale de l’enfant", "unique", 7,
    "Enfant : jusqu’à quel volume de lait de vache par jour est-il conseillé ?",
    ["500 mL"],
    ["Pauvre en fer", "Lait de croissance préféré"],
    "Seuil",
    "Au-delà, il aggrave la carence martiale.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+500 mL", "50 mL", "1,5 L", "100 mL")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-219-13", "219-02", "mecanismes", "Métabolisme du fer", "unique", 6,
    "Combien de fer contient un adulte sain ?",
    ["3 à 4 g"],
    ["Deux tiers dans l’hémoglobine", "Pertes 1 mg/j"],
    "Repère",
    "L’hémochromatose évoluée peut dépasser 20 g.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+3 à 4 g", "30 à 40 mg", "30 à 40 g", "300 mg")))
C(Carte("v70-219-14", "219-05", "signes", "Carence martiale", "unique", 6,
    "Carence martiale de l’enfant : quel retentissement hors du sang ?",
    ["Apprentissages"],
    ["Attention, sommeil", "Avant l’anémie"],
    "Nutrition",
    "Lait de vache avant 1 an : facteur de risque.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Apprentissages", "Puberté précoce", "Surdité", "Obésité")))
C(Carte("v70-219-15", "219-14", "etiologies", "Surcharge en fer", "unique", 7,
    "Ferritine 700, obésité, coefficient de saturation normal : quelle cause ?",
    ["Hépatosidérose dysmétabolique"],
    ["Insulinorésistance", "Fer hépatique modéré"],
    "Étiologie",
    "Traiter le poids plutôt que saigner.",
    ("HAS · Prise en charge de l’hémochromatose liée au gène HFE, 2005", "https://www.has-sante.fr"), saisie=unique("+Hépatosidérose dysmétabolique", "Hémochromatose HFE", "Transfusions", "Thalassémie")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-219-16", "219-01", "biologie", "Carence martiale", "unique", 7,
    "Inflammation et carence en fer : quel dosage départage ?",
    ["Coefficient de saturation de la transferrine"],
    ["< 20 %", "Ferritine faussement normale"],
    "Biologie",
    "Le récepteur soluble de la transferrine monte aussi.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Coefficient de saturation de la transferrine", "Fer sérique isolé", "Vitamine B12", "Haptoglobine")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-219-17", "219-01", "mecanismes", "Fer", "unique", 7,
    "Carence martiale : quelle est la dernière anomalie à apparaître ?",
    ["Anémie"],
    ["Réserves épuisées d’abord", "VGM ensuite"],
    "Nutrition",
    "D’où l’intérêt de doser la ferritine.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Anémie", "Ferritine basse", "Saturation basse", "Récepteur soluble élevé")))
C(Carte("v70-219-18", "219-02", "mecanismes", "Fer", "unique", 7,
    "Quelle hormone du foie bloque l’entrée du fer ?",
    ["Hepcidine"],
    ["Dégrade la ferroportine", "Basse dans l’hémochromatose"],
    "Biologie",
    "Élevée dans l’inflammation.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Hepcidine", "Érythropoïétine", "Thrombopoïétine", "Ferritine")))
C(Carte("v70-219-19", "219-13", "etiologies", "Carence martiale", "unique", 7,
    "Quelle boisson, prise au repas, freine l’absorption du fer ?",
    ["Thé"],
    ["Tanins", "Moment du repas"],
    "Étiologie",
    "Vitamine C : favorise.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Thé", "Jus d’orange", "Eau gazeuse", "Lait d’amande")))
C(Carte("v70-219-20", "219-13", "etiologies", "Carence martiale", "unique", 7,
    "Donneur de sang régulier : quel risque hématologique ?",
    ["Carence en fer"],
    ["Chaque don retire ≈ 200 mg", "Femme réglée surtout"],
    "Étiologie",
    "Délai de 8 semaines entre dons.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Carence en fer", "Polyglobulie", "Thrombopénie", "Déficit en vitamine K")))
C(Carte("v70-219-21", "219-15", "biologie", "Carence martiale", "unique", 7,
    "Anémie microcytaire et CRP à 80 : sous quelle ferritine affirmer la carence ?",
    ["< 100 µg/L"],
    ["Inflammation", "Coefficient de saturation bas"],
    "Seuil",
    "Sans inflammation : 15 à 30 µg/L.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+< 100 µg/L", "< 15 µg/L", "< 5 µg/L", "< 500 µg/L")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-219-22", "219-09", "signes", "Surcharge en fer", "unique", 7,
    "Mélanodermie de l’hémochromatose : où prédomine-t-elle ?",
    ["Zones découvertes et cicatrices"],
    ["Teinte grise", "Saignées"],
    "Sémiologie",
    "Addison : muqueuses.",
    ("HAS · Prise en charge de l’hémochromatose liée au gène HFE, 2005", "https://www.has-sante.fr"), saisie=unique("+Zones découvertes et cicatrices", "Muqueuse buccale", "Paumes seules", "Creux axillaires")))
C(Carte("v70-219-23", "219-14", "etiologies", "Surcharge en fer", "unique", 7,
    "Ferritine élevée et transferrine saturée à 30 % : quelle cause est la plus fréquente ?",
    ["Syndrome métabolique"],
    ["Alcool, inflammation aussi", "IRM"],
    "Étiologie",
    "Saturation > 45 % : HFE.",
    ("HAS · Prise en charge de l’hémochromatose liée au gène HFE, 2005", "https://www.has-sante.fr"), saisie=unique("+Syndrome métabolique", "Hémochromatose HFE", "Thalassémie", "Transfusions")))
C(Carte("v70-219-24", "219-16", "prises-en-charge", "Hémochromatose", "unique", 7,
    "Hémochromatose : quelle ferritine viser en entretien ?",
    ["≤ 50 µg/L"],
    ["Saignées", "Hémoglobine > 11 g/dL"],
    "Seuil",
    "Rythme : 2 à 4 mois.",
    ("HAS · Prise en charge de l’hémochromatose liée au gène HFE, 2005", "https://www.has-sante.fr"), saisie=unique("+≤ 50 µg/L", "≤ 5 µg/L", "≤ 500 µg/L", "≤ 1 000 µg/L")))
C(Carte("v71-219-01", "219-15", "imagerie", "Biopsies digestives", "unique", 6,
    "Gastroscopie pour carence martiale, aspect normal : que faut-il biopsier ?",
    ["Duodénum"],
    ["Atrophie villositaire", "Malabsorption"],
    "Siège",
    "Une maladie cœliaque peut être invisible à l’œil. On ajoute des biopsies gastriques pour H. pylori et la gastrite atrophique.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Duodénum", "Œsophage", "Cardia", "Pylore")))
C(Carte("v71-219-02", "219-15", "imagerie", "Femme ménopausée", "unique", 5,
    "Carence martiale de la femme ménopausée : quel bilan digestif ?",
    ["Endoscopies haute et basse"],
    ["Saignement occulte", "Cancer colique"],
    "Bilan",
    "Sans règles, la perte de sang est digestive jusqu’à preuve du contraire, même sans symptôme.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Endoscopies haute et basse", "Échographie du foie", "Scanner cérébral", "Transit baryté")))
C(Carte("v71-219-03", "219-15", "biologie", "Fer et inflammation", "unique", 6,
    "Ferritine rendue ininterprétable par l’inflammation : quel rapport calculer ?",
    ["Coefficient de saturation de la transferrine"],
    ["Fer sérique", "Moins de 20 %"],
    "Rapport",
    "Il est bas dans la carence comme dans l’inflammation, mais plus franchement si les deux s’associent.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Coefficient de saturation de la transferrine", "Rapport albumine/créatinine", "Index mitotique", "Clairance de la créatinine")))
C(Carte("v71-219-04", "219-15", "signes", "Cause gynécologique", "unique", 3,
    "Fibrome sous-muqueux et anémie microcytaire : quel symptôme explique la carence ?",
    ["Ménorragies"],
    ["Règles abondantes", "Score de Higham"],
    "Symptôme",
    "Changer de protection toutes les heures ou perdre des caillots oriente vers des règles trop abondantes.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Ménorragies", "Leucorrhées", "Dyspareunie", "Pollakiurie")))
C(Carte("v71-219-05", "219-15", "biologie", "Réserves en fer", "unique", 3,
    "Quel dosage chute le premier quand le fer manque ?",
    ["Ferritinémie"],
    ["Réserves", "Avant l’anémie"],
    "Dosage",
    "Les réserves s’épuisent, puis le fer circulant, puis l’hémoglobine et enfin le volume des hématies.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Ferritinémie", "Hémoglobine", "Transferrine", "Vitamine B12")))
C(Carte("v71-219-06", "219-15", "imagerie", "Biopsies et sérologie", "unique", 5,
    "Carence martiale, anticorps anti-transglutaminase positifs : quel segment digestif biopsier ?",
    ["Duodénum"],
    ["Atrophie villositaire", "Avant tout régime"],
    "Segment",
    "Chez l’adulte, la biopsie confirme la maladie avant de supprimer le gluten.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Duodénum", "Œsophage", "Iléon", "Rectum")))
C(Carte("v71-219-07", "219-18", "medicaments", "Durée du traitement", "unique", 4,
    "Hémoglobine corrigée après six semaines de fer : combien de temps traiter au total ?",
    ["3 à 6 mois"],
    ["Réserves à refaire", "Ferritine"],
    "Durée",
    "L’hémoglobine se corrige avant les réserves. Arrêter trop tôt fait rechuter.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+3 à 6 mois", "2 semaines", "1 mois", "2 ans")))
C(Carte("v71-219-08", "219-18", "medicaments", "Voie veineuse", "unique", 5,
    "Maladie de Crohn active et ferritine à 6 : quelle forme de fer ?",
    ["Fer injectable"],
    ["Malabsorption", "Surveillance de 30 minutes"],
    "Forme",
    "Une réaction d’hypersensibilité est rare mais impose un milieu équipé.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Fer injectable", "Fer oral à double dose", "Vitamine C seule", "Transfusion")))
C(Carte("v71-219-09", "219-18", "biologie", "Premier signe d’efficacité", "unique", 6,
    "Fer oral commencé il y a huit jours : quelles cellules augmentent d’abord ?",
    ["Réticulocytes"],
    ["Vers J7-10", "Moelle relancée"],
    "Cellules",
    "L’hémoglobine gagne ensuite environ 1 g/dL en deux à trois semaines.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Réticulocytes", "Plaquettes", "Lymphocytes", "Hématies âgées")))
C(Carte("v71-219-10", "219-18", "medicaments", "Quand transfuser", "unique", 4,
    "Hémoglobine à 6,5 g/dL par manque de fer, angor : quel traitement immédiat ?",
    ["Transfusion"],
    ["Anémie mal tolérée", "Coronarien"],
    "Traitement",
    "Sans signe de mauvaise tolérance, on évite de transfuser une anémie chronique.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Transfusion", "Fer oral", "Régime", "Vitamine B12")))
C(Carte("v71-219-11", "219-18", "biologie", "Fin du traitement", "unique", 4,
    "Fer oral : quel dosage dit que l’on peut arrêter ?",
    ["Ferritine"],
    ["Réserves pleines", "Contrôle à trois mois"],
    "Dosage",
    "On contrôle ensuite trois mois après l’arrêt, surtout si la cause persiste.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Ferritine", "Hémoglobine", "Transferrine", "Bilirubine")))
C(Carte("v71-219-12", "219-16", "medicaments", "Saignées d’entretien", "unique", 6,
    "Hémochromatose désaturée : quel taux de ferritine garder ?",
    ["50 µg/L ou moins"],
    ["Saignée tous les deux à quatre mois", "Hémoglobine surveillée"],
    "Taux",
    "On contrôle l’hémoglobine avant chaque saignée : au moins 11 g/dL.",
    ("HAS · Prise en charge de l’hémochromatose liée au gène HFE, 2005", "https://www.has-sante.fr"), saisie=unique("+50 µg/L ou moins", "300 à 500 µg/L", "800 µg/L", "Zéro")))
C(Carte("v71-219-13", "219-18", "biologie", "Premier signe du fer", "unique", 4,
    "Quelles cellules montent en premier quand le fer agit ?",
    ["Réticulocytes"],
    ["Entre J5 et J10", "Avant l’hémoglobine"],
    "Cellules",
    "L’hémoglobine prend 1 à 2 g/dL en trois à quatre semaines.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Réticulocytes", "Plaquettes", "Lymphocytes", "Neutrophiles")))
C(Carte("v71-219-14", "219-18", "medicaments", "Anémie et angor", "unique", 3,
    "Que faire d’une hémoglobine à 6 g/dL avec douleur thoracique ?",
    ["Transfusion"],
    ["Coronarien : seuil plus haut", "Une unité à la fois"],
    "Traitement",
    "Le fer vient ensuite, pour reconstituer les réserves.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Transfusion", "Fer oral seul", "Vitamine B12", "Érythropoïétine")))
C(Carte("v71-219-15", "219-15", "seuils", "Fer et cœur malade", "unique", 7,
    "Insuffisance cardiaque : sous quelle ferritine parle-t-on de carence martiale ?",
    ["100 µg/L"],
    ["Ou jusqu’à 299 si saturation basse", "Fer intraveineux possible"],
    "Seuil",
    "Le seuil est relevé car l’inflammation élève la ferritine.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+100 µg/L", "10 µg/L", "15 µg/L", "500 µg/L")))
C(Carte("v71-219-16", "219-07", "complications", "Le mauvais lait", "unique", 1,
    "Pourquoi préférer un lait de croissance au lait de vache avant 3 ans ?",
    ["Carence martiale"],
    ["Pauvre en fer", "Microsaignements digestifs"],
    "Risque",
    "500 mL par jour de lait enrichi couvrent les besoins.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Carence martiale", "Excès de vitamine D", "Obésité", "Intolérance au gluten")))
C(Carte("v71-219-17", "219-07", "seuils", "Des réserves épuisées", "unique", 2,
    "À quelle période de la vie les besoins en fer dépassent-ils les apports lactés ?",
    ["6 mois à 3 ans"],
    ["Diversification", "Croissance rapide"],
    "Période",
    "L’adolescence est la deuxième période à risque.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+6 mois à 3 ans", "Naissance à 1 mois", "5 à 7 ans", "8 à 10 ans")))
C(Carte("v71-219-18", "219-02", "mecanismes", "Ferritine haute, fer bas", "unique", 2,
    "Ferritine élevée avec fer sérique bas : quelle cause ?",
    ["Inflammation"],
    ["CRP élevée", "Hepcidine augmentée"],
    "Cause",
    "La saturation reste basse ou normale.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Inflammation", "Hémochromatose", "Transfusions répétées", "Hémolyse chronique")))
C(Carte("v71-219-19", "219-02", "imagerie", "Mesurer la charge sans aiguille", "unique", 2,
    "IRM de quantification du fer : quel organe explore-t-on ?",
    ["Foie"],
    ["Remplace la biopsie", "Concentration calculée"],
    "Organe",
    "Elle a remplacé la biopsie dans la plupart des cas.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Foie", "Poumon", "Cerveau", "Muscle")))
C(Carte("v71-219-20", "219-02", "seuils", "Myélodysplasie très transfusée", "unique", 3,
    "Myélodysplasie : après combien de culots discuter un chélateur du fer ?",
    ["20"],
    ["Ferritine au-dessus de 1 000", "Environ 250 mg de fer par culot"],
    "Nombre",
    "Une ferritine supérieure à 1 000 µg/L conforte la décision.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+20", "2", "5", "200")))
C(Carte("v71-219-21", "219-02", "mecanismes", "La ferroportine disparaît", "unique", 2,
    "Quelle hormone fait défaut dans l’hémochromatose HFE ?",
    ["Hepcidine"],
    ["Produite par le foie", "Stimulée par l’IL-6"],
    "Hormone",
    "Elle fait dégrader la ferroportine.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Hepcidine", "Érythropoïétine", "Aldostérone", "Thrombopoïétine")))
C(Carte("v71-219-22", "219-10", "seuils", "Les réserves au plus bas", "unique", 1,
    "Ferritine sans inflammation : sous quelle valeur les réserves sont-elles vides ?",
    ["< 15 à 30 µg/L"],
    ["Seuil relevé en cas d’inflammation", "Femme jeune"],
    "Seuil",
    "En cas d’inflammation, on relève la limite à 100.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+< 15 à 30 µg/L", "< 200 à 300 µg/L", "< 1 à 2 µg/L", "< 100 à 150 µg/L")))
C(Carte("v71-219-23", "219-10", "biologie", "Quand la ferritine ment", "unique", 3,
    "Ferritine à 90 chez un patient atteint de Crohn : quel dosage tranche ?",
    ["Récepteur soluble de la transferrine"],
    ["Insensible à l’inflammation", "Élevé si fer absent"],
    "Marqueur",
    "L’inflammation ne le modifie pas.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Récepteur soluble de la transferrine", "Hémoglobine glyquée", "Haptoglobine", "Érythropoïétine")))
C(Carte("v71-219-24", "219-10", "mecanismes", "Ouvrir la porte au fer", "unique", 2,
    "Réserves en fer vides : comment réagit l’hormone hépatique du fer ?",
    ["Elle s’effondre"],
    ["Ferroportine active", "Absorption duodénale accrue"],
    "Évolution",
    "L’absorption duodénale du fer augmente alors.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Elle s’effondre", "Elle triple", "Elle reste stable", "Elle s’accumule dans l’os")))
C(Carte("v71-219-25", "219-10", "biologie", "Des camions vides", "unique", 1,
    "Manque de fer : comment varie la protéine qui le transporte ?",
    ["Elle augmente"],
    ["Saturation basse", "Inverse dans l’inflammation"],
    "Évolution",
    "Dans l’inflammation, c’est l’inverse.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Elle augmente", "Elle disparaît", "Elle chute", "Elle est détruite")))
C(Carte("v71-219-26", "219-11", "maladies", "Un teint bronzé sans soleil", "unique", 1,
    "Ferritine à 1 200, transferrine saturée à 80 %, mélanodermie : quelle maladie ?",
    ["Hémochromatose HFE"],
    ["Mutation C282Y", "Hepcidine basse"],
    "Maladie",
    "L’hepcidine y est basse.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Hémochromatose HFE", "Hépatosidérose dysmétabolique", "Syndrome inflammatoire", "Cytolyse alcoolique")))
C(Carte("v71-219-27", "219-11", "biologie", "Plus d’une transferrine sur deux", "unique", 1,
    "Ferritine élevée : quel résultat distingue une vraie surcharge d’une inflammation ?",
    ["Coefficient de saturation élevé"],
    ["Au-dessus de 45 %", "Deux prélèvements"],
    "Paramètre",
    "On le contrôle sur un second prélèvement.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Coefficient de saturation élevé", "CRP élevée", "Transferrine nettement augmentée", "Volume globulaire bas")))
C(Carte("v71-219-28", "219-11", "maladies", "Le tour de taille parle", "unique", 1,
    "Ferritine à 700, transferrine saturée à 28 %, HTA et obésité : quelle cause ?",
    ["Hépatosidérose dysmétabolique"],
    ["Première cause en France", "Règles hygiéno-diététiques"],
    "Cause",
    "Perte de poids et exercice la corrigent.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Hépatosidérose dysmétabolique", "Hémochromatose génétique HFE", "Maladie de Still", "Thalassémie majeure")))
C(Carte("v71-219-29", "219-11", "biologie", "Avant le café", "unique", 2,
    "Transferrine à contrôler : dans quelles conditions prendre le sang ?",
    ["À jeun le matin"],
    ["Variation dans la journée", "Pas de fer la veille"],
    "Conditions",
    "Le fer sérique varie dans la journée.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+À jeun le matin", "Après le déjeuner", "Le soir au coucher", "Après un comprimé de fer")))
C(Carte("v71-219-30", "219-11", "prises-en-charge", "Comme un don de sang", "unique", 1,
    "Homozygote C282Y avec ferritine à 900 : quel traitement répété proposer ?",
    ["Saignées"],
    ["Hebdomadaires puis espacées", "Objectif ferritine 50"],
    "Traitement",
    "Elles sont hebdomadaires au début, puis espacées.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Saignées", "Régime sans fer", "Transfusions", "Vitamine C")))
C(Carte("v71-219-31", "219-02", "biologie", "Un chiffre trompeur", "unique", 1,
    "Ferritine élevée : signifie-t-elle un excès de fer ?",
    ["Pas forcément"],
    ["Alcool, inflammation, cytolyse", "Saturation à regarder"],
    "Interprétation",
    "C’est la saturation de la transferrine qui oriente vers une vraie surcharge.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Pas forcément", "Oui, au-delà de 300 µg/L", "Oui, chez l’homme", "Non, elle l’exclut")))
C(Carte("v71-219-32", "219-02", "seuils", "Un stock modeste", "unique", 2,
    "Réserves totales de fer d’un adulte : quel ordre de grandeur ?",
    ["3 à 4 g"],
    ["Hémoglobine surtout", "Pas d’élimination active"],
    "Masse",
    "Les deux tiers se trouvent dans les globules rouges.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+3 à 4 g", "30 à 40 g", "0,3 à 0,4 g", "100 à 200 g")))
C(Carte("v71-219-33", "219-17", "biologie", "Deux gènes en cause ?", "unique", 2,
    "VGM à 65 fL, fer normal, parents algériens : quel examen explique l’anomalie ?",
    ["Électrophorèse de l’hémoglobine"],
    ["HbA2 et HbF mesurées", "Recherche de bêta-thalassémie"],
    "Examen",
    "L’alpha-thalassémie peut la laisser normale.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Électrophorèse de l’hémoglobine", "Myélogramme", "Test de Coombs", "Dosage de la vitamine B12")))
C(Carte("v71-219-34", "219-17", "etiologies", "Des réserves trop courtes", "unique", 1,
    "Pourquoi donner du fer à un ancien nouveau-né de 32 SA ?",
    ["Prématurité"],
    ["Réserves du troisième trimestre", "Dès les premières semaines"],
    "Facteur",
    "Le fer s’accumule surtout au troisième trimestre.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Prématurité", "Allaitement mixte", "Ictère physiologique", "Naissance par voie basse")))
C(Carte("v71-219-35", "219-17", "seuils", "Trop de biberons", "unique", 1,
    "Lait de vache et carence martiale : quelle quantité maximale par jour à 2 ans ?",
    ["500 mL"],
    ["Pauvre en fer", "Lait de croissance possible"],
    "Quantité",
    "Au-delà, il remplace les aliments riches en fer.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+500 mL", "50 mL", "2 L", "1,5 L")))
C(Carte("v71-219-36", "219-12", "biologie", "Un transporteur qui baisse", "unique", 2,
    "CRP à 80, ferritine à 600 : que devient la protéine de transport du fer ?",
    ["Basse ou normale"],
    ["Synthèse hépatique réduite", "Élevée dans la carence martiale"],
    "Transferrine",
    "Dans la carence martiale, elle monte.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Basse ou normale", "Très élevée", "Remplacée par l’haptoglobine", "Indosable")))
C(Carte("v71-219-37", "219-06", "signes", "La poignée qui fait mal", "unique", 2,
    "Hémochromatose : quelle douleur articulaire est la plus typique ?",
    ["Arthralgies des métacarpo-phalangiennes"],
    ["2e et 3e rayons", "Main"],
    "Douleur",
    "On parle de « poignée de main douloureuse ».",
    ("HAS · Prise en charge de l’hémochromatose liée au gène HFE, 2005", "https://www.has-sante.fr"), saisie=unique("+Arthralgies des métacarpo-phalangiennes", "Arthralgies des hanches", "Rachialgies inflammatoires", "Talalgies matinales")))
C(Carte("v71-219-38", "219-06", "complications", "Le muscle rouillé", "unique", 2,
    "Surcharge génétique en fer évoluée : quelle atteinte thoracique redouter ?",
    ["Cardiomyopathie"],
    ["Troubles du rythme", "IRM T2*"],
    "Atteinte",
    "Avec la cirrhose et le diabète, elle marque les formes tardives.",
    ("HAS · Prise en charge de l’hémochromatose liée au gène HFE, 2005", "https://www.has-sante.fr"), saisie=unique("+Cardiomyopathie", "Péricardite constrictive", "Endocardite", "Fibrose pleurale")))
C(Carte("v71-219-39", "219-06", "signes", "Bronzé en hiver", "unique", 1,
    "Hémochromatose : quel signe cutané traduit la surcharge ?",
    ["Une mélanodermie"],
    ["Teint grisâtre", "Zones découvertes"],
    "Signe",
    "Elle accompagne asthénie et arthropathie des mains.",
    ("HAS · Prise en charge de l’hémochromatose liée au gène HFE, 2005", "https://www.has-sante.fr"), saisie=unique("+Une mélanodermie", "Un érythème noueux", "Un vitiligo", "Un purpura déclive")))
C(Carte("v71-219-40", "219-06", "signes", "Une fatigue de fer", "unique", 2,
    "Hémochromatose : quel signe général de surcharge en fer est le plus précoce ?",
    ["L’asthénie"],
    ["Peu spécifique", "Stade 2"],
    "Symptôme",
    "Règle des « 3 A » : elle s’accompagne d’arthralgies et d’une hausse des ALAT.",
    ("HAS · Prise en charge de l’hémochromatose liée au gène HFE, 2005", "https://www.has-sante.fr"), saisie=unique("+L’asthénie", "La fièvre", "L’amaigrissement massif", "Les sueurs nocturnes")))
C(Carte("v71-219-41", "219-15", "imagerie", "Avaler une caméra", "unique", 2,
    "Anémie ferriprive, gastroscopie et coloscopie normales : quel examen proposer ensuite ?",
    ["Une vidéocapsule du grêle"],
    ["Angiodysplasies", "Pas de sténose"],
    "Examen",
    "On la réserve aux cas récidivants ou saignant de façon occulte.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Une vidéocapsule du grêle", "Une radiographie de l’abdomen", "Une coloscopie de contrôle à un mois", "Une cholangio-IRM")))
C(Carte("v71-219-42", "219-15", "imagerie", "Des biopsies même si c’est beau", "unique", 2,
    "Fibroscopie pour carence martiale, muqueuse normale : quel geste réaliser ?",
    ["Des biopsies duodénales"],
    ["Maladie cœliaque", "Atrophie villositaire"],
    "Geste",
    "La sérologie anti-transglutaminase oriente avant l’examen.",
    ("HAS · Choix des examens du métabolisme du fer en cas de suspicion de carence ou de surcharge, 2011", "https://www.has-sante.fr"), saisie=unique("+Des biopsies duodénales", "Des biopsies œsophagiennes étagées", "Une dilatation du pylore", "Une aspiration biliaire")))
C(Carte("v71-219-43", "219-16", "prises-en-charge", "Un accord signé pour l’ADN", "unique", 3,
    "Surcharge en fer, bilan : quelle formalité avant le génotypage HFE ?",
    ["Un consentement écrit"],
    ["Génétique", "Conseil familial"],
    "Formalité",
    "On le demande si la saturation dépasse 45 %.",
    ("HAS · Prise en charge de l’hémochromatose liée au gène HFE, 2005", "https://www.has-sante.fr"), saisie=unique("+Un consentement écrit", "Une autorisation du juge", "Un jeûne de trois jours", "Un avis de l’ARS")))
C(Carte("v71-219-44", "219-18", "medicaments", "Annoncer la couleur", "unique", 1,
    "Traitement de la carence martiale : quel effet banal annoncer ?",
    ["Des selles noires"],
    ["Sans gravité", "Comprimés de fer"],
    "Effet",
    "Cela ne traduit pas un méléna.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Des selles noires", "Des urines rouges", "Une peau jaune", "Une salive verte")))
C(Carte("v71-219-45", "219-18", "medicaments", "Le comprimé ne passe pas", "unique", 2,
    "Fer intraveineux : quelle indication après des troubles digestifs répétés ?",
    ["L’intolérance au fer oral"],
    ["Nausées", "Observance impossible"],
    "Indication",
    "La malabsorption est l’autre grande indication.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+L’intolérance au fer oral", "La ferritine à 80 µg/L", "La grossesse débutante", "La polyglobulie")))
C(Carte("v71-219-46", "219-18", "medicaments", "Ni thé ni café", "unique", 2,
    "Modalités de prise du fer oral : comment le placer dans la journée ?",
    ["À distance des repas"],
    ["Estomac vide", "Absorption meilleure"],
    "Moment",
    "La prise un jour sur deux améliore aussi l’absorption.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+À distance des repas", "Pendant le dîner", "Avec le thé du matin", "Pendant le petit déjeuner lacté")))
C(Carte("v71-219-47", "219-01", "biologie", "Trancher malgré la CRP", "unique", 6,
    "Rhumatisme inflammatoire, ferritine à 90 : quel paramètre bas prouve le manque de fer ?",
    ["La saturation de la transferrine"],
    ["Inférieur à 20 %", "Fer sérique"],
    "Paramètre",
    "Le récepteur soluble augmenté aide aussi.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+La saturation de la transferrine", "La vitesse de sédimentation", "Le volume plaquettaire", "La bilirubine")))
C(Carte("v71-219-48", "219-01", "biologie", "Le dernier domino", "unique", 6,
    "Ferritine basse, puis VGM bas : qu’est-ce qui vient en dernier ?",
    ["L’anémie"],
    ["Stades successifs", "Hémoglobine"],
    "Étape",
    "Une fatigue peut exister bien avant.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+L’anémie", "La chute des réserves", "L’hyposidérémie", "La microcytose")))
C(Carte("v71-219-49", "219-13", "etiologies", "La poche généreuse", "unique", 6,
    "Femme de 35 ans, quatre dons par an, essoufflée : quelle cause d’abord ?",
    ["Une carence en fer"],
    ["Ferritine", "200 à 250 mg par poche"],
    "Cause",
    "Chaque don retire environ 200 à 250 mg.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Une carence en fer", "Une hémolyse", "Une aplasie", "Une carence en B12")))
C(Carte("v71-219-50", "219-05", "complications", "Ce que perd l’écolier", "unique", 6,
    "Carence martiale prolongée du jeune enfant : quel domaine scolaire en pâtit ?",
    ["Apprentissages"],
    ["Attention", "Développement cognitif"],
    "Domaine",
    "Un traitement précoce limite ces effets.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Apprentissages", "Audition", "Vision des couleurs", "Croissance des dents")))
C(Carte("v71-219-51", "219-05", "maladies", "Fer, gorge et membrane", "unique", 7,
    "Quel syndrome lié au manque de fer expose au carcinome œsophagien ?",
    ["Syndrome de Plummer-Vinson"],
    ["Femme", "Anneau cervical"],
    "Syndrome",
    "On surveille l’œsophage après correction du fer.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Syndrome de Plummer-Vinson", "Syndrome de Boerhaave", "Syndrome de Mallory-Weiss", "Syndrome de Zollinger-Ellison")))
C(Carte("v71-219-52", "219-14", "etiologies", "Un tour de taille et du fer", "unique", 7,
    "Obésité, HTA, ferritine à 700 : quelle cause ?",
    ["Syndrome métabolique"],
    ["Saturation normale", "Stéatose"],
    "Cause",
    "On corrige le mode de vie avant de parler de saignées.",
    ("HAS · Prise en charge de l’hémochromatose liée au gène HFE, 2005", "https://www.has-sante.fr"), saisie=unique("+Syndrome métabolique", "Hémochromatose HFE", "Anémie inflammatoire", "Porphyrie cutanée")))
C(Carte("v71-219-53", "219-13", "etiologies", "Un biberon trop blanc", "unique", 6,
    "Lait de vache avant un an : pourquoi l’anémie s’installe-t-elle ?",
    ["Apports insuffisants en fer"],
    ["Lait de croissance", "Diversification"],
    "Cause",
    "Un litre de lait de vache apporte moins de 0,5 mg de fer.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Apports insuffisants en fer", "Saignement digestif massif", "Hémolyse chronique", "Malabsorption des folates")))
C(Carte("v71-219-54", "219-13", "imagerie", "Chercher le saignement", "unique", 6,
    "Ferritine basse après la ménopause : quelles explorations ?",
    ["Endoscopies digestives"],
    ["Haut et bas", "Biopsies duodénales"],
    "Explorations",
    "Un cancer du côlon droit peut se cacher derrière.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Endoscopies digestives", "Scintigraphies osseuses", "Ponctions médullaires", "Radiographies thoraciques")))
C(Carte("v71-219-55", "219-05", "signes", "Le coin des lèvres fendu", "unique", 5,
    "Carence martiale : quel signe voit-on aux commissures des lèvres ?",
    ["Une perlèche"],
    ["Ongles cassants", "Langue lisse"],
    "Signe",
    "Cheveux et ongles souffrent également.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Une perlèche", "Un herpès", "Une leucoplasie", "Un chancre")))
C(Carte("v71-219-56", "219-05", "signes", "Une envie de terre", "unique", 5,
    "Ferritine effondrée : quel trouble du comportement alimentaire rechercher ?",
    ["Un pica"],
    ["Glace, terre, craie", "Disparaît avec le fer"],
    "Trouble",
    "Il est fréquent chez l’enfant et la femme enceinte.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Un pica", "Une boulimie", "Une potomanie", "Une anorexie")))
C(Carte("v71-219-57", "219-05", "signes", "La nuit, il faut bouger", "unique", 5,
    "Ferritine basse sans anémie : quel trouble du sommeil peut en résulter ?",
    ["Les jambes sans repos"],
    ["Besoin de bouger le soir", "Corriger le fer"],
    "Trouble",
    "On vise une ferritine au-dessus de 75 µg/L.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Les jambes sans repos", "L’apnée centrale", "La narcolepsie", "Le somnambulisme")))
C(Carte("v71-219-58", "219-05", "signes", "Plus aucun relief", "unique", 5,
    "Bouche d’une anémie ferriprive : comment est la langue ?",
    ["Lisse et dépapillée"],
    ["Glossite", "Brûlures à table"],
    "Aspect",
    "La carence en B12 donne une image voisine.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 219", "https://www.sfh.hematologie.net"), saisie=unique("+Lisse et dépapillée", "Blanche et épaisse", "Noire et velue", "Fissurée et géante")))
