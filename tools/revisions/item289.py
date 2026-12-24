"""Item 289 · Hernie pariétale chez l’enfant et l’adulte."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CFCD = ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org")
HAS = ("HAS · Hernie inguinale de l’adulte, prise en charge chirurgicale", "https://www.has-sante.fr")

LOT = Lot(items=[289], theme={289: "gastro"}, icone={289: "stomach"}, etiquette={289: "Hernie pariétale"})
C = LOT.cartes.append

C(Carte("hern-definitions", "289-01", "maladies", "Hernie, éventration, éviscération", "match", 1,
    "Paroi abdominale : associez chaque terme à sa définition.",
    ["Éventration → hernie sur cicatrice"],
    ["Orifice naturel", "Cicatrice"],
    "Orifice",
    "Hernie : issue de viscères ou de graisse, recouverts de péritoine (sac herniaire), à travers un orifice naturel de la paroi (inguinal, crural, ombilical, ligne blanche). Éventration : même issue à travers un orifice acquis, le plus souvent cicatriciel (incisionnel), dans un sac péritonéal sous la peau. Éviscération : issue des viscères hors de la cavité abdominale sans sac, par désunion d’une laparotomie récente ; urgence chirurgicale.",
    CFCD, saisie=appariement(("Hernie", "Orifice naturel"), ("Éventration", "Cicatrice de laparotomie"), ("Éviscération", "Désunion pariétale sans sac"))))
C(Carte("hern-epidemio", "289-02", "sante-publique", "Épidémiologie des hernies", "truefalse", 2,
    "Vrai ou faux sur l’épidémiologie des hernies pariétales ?",
    ["La hernie inguinale prédomine chez l’homme"],
    ["Siège le plus fréquent", "Homme"],
    "Inguinale",
    "La hernie inguinale est la plus fréquente (≈ 75 % des hernies pariétales), avec une nette prédominance masculine (environ 8 à 9 hommes pour 1 femme) ; la cure de hernie inguinale est l’une des interventions les plus fréquentes en France (≈ 150 000 par an). La hernie crurale (fémorale) est plus fréquente chez la femme âgée et s’étrangle plus souvent. Chez l’enfant, la hernie inguinale est fréquente, surtout chez le garçon et le prématuré ; la hernie ombilicale est fréquente chez le nourrisson et se ferme souvent spontanément.",
    CFCD, saisie=vrai_faux("V La hernie inguinale est la plus fréquente | La hernie crurale est la plus fréquente", "V La hernie crurale concerne surtout la femme âgée | La hernie crurale concerne surtout l’homme jeune", "F La hernie inguinale prédomine chez la femme | La hernie inguinale prédomine chez l’homme", "F La hernie crurale s’étrangle rarement | La hernie crurale s’étrangle souvent")))
C(Carte("hern-fdr", "289-03", "etiologies", "Facteurs de risque de hernie", "multi", 1,
    "Facteurs de risque de hernie ou d’éventration ?",
    ["Hyperpression abdominale"],
    ["Pression abdominale", "Cicatrisation"],
    "Hyperpression",
    "Hernie : hyperpression abdominale (toux chronique, BPCO, constipation, dysurie, efforts, ascite, dialyse péritonéale, grossesse), faiblesse pariétale (âge, tabac, anomalies du collagène), persistance du canal péritonéo-vaginal (enfant, prématurité). Éventration : infection du site opératoire (premier facteur), obésité, tabac, diabète, corticoïdes, dénutrition, incision médiane, technique de fermeture.",
    CFCD, saisie=multiple("+Toux chronique", "+Ascite", "+Infection du site opératoire", "+Prématurité", "Hypertension artérielle", "Hypothyroïdie")))
C(Carte("hern-anatomie", "289-04", "mecanismes", "Hernies inguinales directe et indirecte", "sort", 3,
    "Hernie inguinale indirecte (oblique externe) ou directe ?",
    ["Enfant : indirecte"],
    ["Repère vasculaire", "Canal péritonéo-vaginal"],
    "Vaisseaux épigastriques",
    "Hernie indirecte (oblique externe) : passe par l’orifice inguinal profond, en dehors des vaisseaux épigastriques inférieurs, dans le cordon ; congénitale par persistance du canal péritonéo-vaginal ; seule forme de l’enfant, fréquente chez l’adulte jeune ; peut descendre dans la bourse. Hernie directe : traverse le fascia transversalis en dedans des vaisseaux épigastriques, acquise par faiblesse pariétale, chez l’homme âgé, rarement étranglée. Hernie crurale : sous le ligament inguinal, en dedans de la veine fémorale.",
    CFCD, saisie=tri("Indirecte", "Directe", a=["Canal péritonéo-vaginal perméable", "En dehors des vaisseaux épigastriques", "Forme de l’enfant"], b=["Faiblesse du fascia transversalis", "En dedans des vaisseaux épigastriques", "Homme âgé"])))
C(Carte("hern-clinique", "289-05", "signes", "Diagnostic clinique d’une hernie", "single", 1,
    "Hernie inguinale non compliquée : signe clinique typique ?",
    ["Tuméfaction impulsive et expansive à la toux"],
    ["Réductible", "Debout"],
    "Toux",
    "Hernie non compliquée : tuméfaction inguinale, crurale ou ombilicale, souple, indolore ou peu douloureuse, apparaissant à l’effort ou en position debout, impulsive et expansive à la toux, réductible. Examen debout puis couché, bilatéral et comparatif. Hernie inguinale : au-dessus de la ligne de Malgaigne (ligament inguinal) ; hernie crurale : en dessous. Diagnostic clinique ; l’imagerie n’est pas nécessaire dans la forme typique.",
    CFCD, saisie=unique("+Tuméfaction impulsive à la toux", "Masse dure irréductible", "Tuméfaction pulsatile", "Masse visible seulement couché")))
C(Carte("hern-enfant", "289-06", "signes", "Hernie inguinale de l’enfant", "truefalse", 2,
    "Vrai ou faux sur la hernie inguinale non compliquée de l’enfant ?",
    ["Tuméfaction intermittente lors des pleurs"],
    ["Cris", "Canal péritonéo-vaginal"],
    "Pleurs",
    "Chez l’enfant, la hernie inguinale est due à la persistance du canal péritonéo-vaginal. Signe typique : tuméfaction inguino-scrotale (garçon) ou de la grande lèvre (fille, souvent contenant l’ovaire), intermittente, apparaissant lors des pleurs ou des efforts, indolore et réductible. La transillumination est négative (positive dans l’hydrocèle). Indication opératoire systématique, rapidement, sans attendre (risque d’étranglement maximal avant 1 an) ; pas de bandage.",
    CFCD, saisie=vrai_faux("V Elle apparaît lors des pleurs | Elle disparaît lors des pleurs", "V Elle est due à un canal péritonéo-vaginal perméable | Elle est due à une faiblesse du fascia transversalis", "F La transillumination est positive | La transillumination est négative", "F On surveille jusqu’à 5 ans avant d’opérer | On opère sans attendre l’âge de 5 ans")))
C(Carte("hern-photo", "289-07", "imagerie", "Aspect d’une hernie inguinale du garçon", "single", 2,
    "Garçon, tuméfaction inguino-scrotale réductible, transillumination négative : diagnostic ?",
    ["Hernie inguinale"],
    ["Inguino-scrotale", "Lampe"],
    "Transillumination",
    "Sur une photographie, la hernie inguinale du garçon apparaît comme une tuméfaction de la région inguinale, s’étendant parfois dans la bourse (inguino-scrotale), augmentant aux pleurs. On perçoit le testicule séparé de la masse. Diagnostics différentiels : hydrocèle (transillumination positive, testicule non palpable séparément, pas de réduction), kyste du cordon, testicule non descendu, adénopathie.",
    CFCD, saisie=unique("+Hernie inguinale", "Hydrocèle vaginale", "Torsion du testicule", "Ectopie testiculaire")))
C(Carte("hern-etranglee", "289-08", "complications", "Signes d’étranglement herniaire", "multi", 1,
    "Signes évocateurs d’une hernie étranglée ?",
    ["Hernie douloureuse, dure, irréductible"],
    ["Irréductibilité", "Occlusion"],
    "Réduction impossible",
    "Hernie étranglée : constriction du contenu (intestin, épiploon) au collet, menace de nécrose. Signes : tuméfaction herniaire devenue douloureuse, tendue, dure, non impulsive à la toux, irréductible, avec ou sans syndrome occlusif (vomissements, arrêt des matières et des gaz, météorisme) ; chez le nourrisson, pleurs, refus du biberon, vomissements. Urgence chirurgicale ; ne pas forcer la réduction chez l’adulte (risque de réduction en masse d’une anse nécrosée). Toujours examiner les orifices herniaires devant une occlusion.",
    CFCD, saisie=multiple("+Douleur de la tuméfaction", "+Tuméfaction irréductible", "+Absence d’impulsivité à la toux", "+Vomissements", "Transillumination positive", "Tuméfaction réductible indolore")))
C(Carte("hern-imagerie", "289-09", "imagerie", "Indications d’imagerie", "truefalse", 3,
    "Vrai ou faux sur l’imagerie devant une hernie pariétale ?",
    ["Inutile si diagnostic clinique certain"],
    ["Examen physique", "Doute"],
    "Clinique",
    "Le diagnostic de hernie est clinique : pas d’imagerie devant une hernie typique. Échographie dynamique en cas de doute (douleur inguinale sans tuméfaction, obésité, diagnostic différentiel). Scanner abdomino-pelvien : éventration (taille de l’orifice, contenu, perte de domicile, préparation chirurgicale), hernie rare (obturatrice, de Spiegel) ou complication (occlusion) si doute diagnostique, sans retarder la chirurgie d’un étranglement évident.",
    HAS, saisie=vrai_faux("V Une hernie typique ne nécessite pas d’imagerie | Une hernie typique nécessite une imagerie", "V L’échographie est utile en cas de doute | L’échographie est inutile en cas de doute", "F Un scanner est recommandé avant une cure de hernie typique", "F Un étranglement évident impose un scanner avant chirurgie | Un étranglement évident est opéré sans imagerie préalable")))
C(Carte("hern-traitement", "289-10", "prises-en-charge", "Principes de prise en charge", "truefalse", 2,
    "Vrai ou faux sur la prise en charge des hernies ?",
    ["Hernie étranglée : chirurgie en urgence"],
    ["Prothèse", "Surveillance"],
    "Urgence",
    "Hernie inguinale de l’adulte : cure chirurgicale, le plus souvent avec renfort prothétique (voie ouverte type Lichtenstein ou cœlioscopie) ; surveillance possible chez l’homme peu ou pas symptomatique. Hernie crurale : opérer (risque d’étranglement élevé). Enfant : cure sans prothèse (ligature du sac), dès le diagnostic. Hernie ombilicale du nourrisson : surveillance, fermeture spontanée fréquente avant 4-5 ans. Étranglement : chirurgie en urgence, résection si nécrose. Bandage : non recommandé.",
    HAS, saisie=vrai_faux("V Une hernie crurale doit être opérée | Une hernie crurale peut être surveillée", "V La hernie ombilicale du nourrisson se ferme souvent spontanément | La hernie ombilicale du nourrisson impose une chirurgie précoce", "F L’enfant est opéré avec une prothèse | L’enfant est opéré sans prothèse", "F Le bandage herniaire est le traitement de référence")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "hern-definitions": "edn-289-01-v58",
    "hern-fdr": "edn-289-03-v58",
    "hern-epidemio": "lot-289-02",
    "hern-anatomie": "lot-289-04",
    "hern-clinique": "lot-289-05",
    "hern-enfant": "lot-289-06",
    "hern-etranglee": "lot-289-08",
    "hern-imagerie": "lot-289-09",
    "hern-traitement": "lot-289-10"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("hern-w-etr", "289-08", "complications", "Hernie étranglée", "single", 6,
    "Hernie inguinale devenue dure, douloureuse, irréductible : diagnostic ?",
    ["Hernie étranglée"],
    ["Urgence chirurgicale", "Occlusion", "Ischémie"],
    "Constriction",
    "Hernie étranglée : tuméfaction douloureuse, tendue, irréductible, non impulsive à la toux, ± occlusion. Urgence chirurgicale (risque de nécrose intestinale). Ne pas forcer la réduction chez l’adulte.",
    CFCD, saisie=unique("+Hernie étranglée", "Hydrocèle", "Adénopathie inguinale", "Hernie engouée réductible sans douleur")))
C(Carte("hern-w-tab", "289-05", "signes", "Tableaux cliniques typiques", "single", 6,
    "Hernie inguinale non compliquée : signe d’examen debout typique ?",
    ["Impulsive à la toux"],
    ["Debout", "Effort", "Expansion"],
    "Manœuvre",
    "Hernie non compliquée : tuméfaction inguinale indolore, impulsive et expansive à la toux, réductible, apparaissant debout ou à l’effort. Hernie crurale : sous la ligne de Malgaigne, plus à risque d’étranglement.",
    HAS, saisie=unique("+Impulsive à la toux", "Fixe et dure", "Inflammatoire", "Douloureuse au repos en position allongée")))
C(Carte("hern-w-enf", "289-06", "signes", "Hernie inguinale de l’enfant", "single", 6,
    "Hernie inguinale du nourrisson : mécanisme ?",
    ["Canal péritonéo-vaginal perméable"],
    ["Congénitale", "Oblique externe", "Garçon"],
    "Défaut de fermeture",
    "Hernie de l’enfant : congénitale, oblique externe, par persistance du canal péritonéo-vaginal ; plus fréquente chez le garçon et le prématuré ; chirurgie programmée rapidement (risque d’étranglement).",
    CFCD, saisie=unique("+Canal péritonéo-vaginal perméable", "Faiblesse musculaire", "Effort de toux", "Faiblesse acquise du fascia transversalis")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("hern-g-etr1", "289-08", "signes", "Hernie étranglée : nourrisson", "single", 6,
    "Nourrisson, pleurs, vomissements, tuméfaction inguinale dure : diagnostic ?",
    ["Hernie inguinale étranglée"],
    ["Inguinal", "Irréductible"],
    "Urgence",
    "Hernie étranglée : tuméfaction douloureuse, dure, irréductible, non impulsive à la toux ± syndrome occlusif ; chez le nourrisson : pleurs, vomissements, risque d’ischémie testiculaire ou ovarienne ; urgence chirurgicale.",
    CFCD, saisie=unique("+Hernie inguinale étranglée", "Torsion du cordon spermatique", "Hydrocèle communicante", "Adénite inguinale")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("hern-e-malg1", "289-05", "mecanismes", "Hernie inguinale : repère", "single", 5,
    "Hernie inguinale : position par rapport à la ligne de Malgaigne ?",
    ["Au-dessus"],
    ["Pli", "Crurale", "Repère"],
    "Position",
    "La hernie inguinale émerge au-dessus de la ligne de Malgaigne (épine iliaque antérosupérieure-épine du pubis) ; la hernie crurale, en dessous. L’imagerie n’est pas nécessaire dans la forme typique.",
    CFCD, saisie=unique("+Au-dessus", "En dessous", "Sur la ligne", "En arrière")))
C(Carte("hern-e-img1", "289-05", "imagerie", "Hernie typique : imagerie", "single", 3,
    "Hernie inguinale non compliquée typique : imagerie ?",
    ["Pas nécessaire"],
    ["Clinique", "Toux", "Debout"],
    "Imagerie",
    "Le diagnostic de hernie inguinale typique est clinique ; échographie seulement si doute diagnostique.",
    HAS, saisie=unique("+Pas nécessaire", "Scanner abdominal", "IRM pelvienne", "Radiographie")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("hern-n-gar1", "289-07", "signes", "Hernie ou hydrocèle", "match", 5,
    "Garçon, tuméfaction inguinoscrotale : associer signe et diagnostic",
    ["Associer"],
    ["Bourse", "Pleurs"],
    "Différentiel",
    "Hernie inguinale : tuméfaction inguinale s’étendant parfois dans la bourse, augmentant aux pleurs, réductible, on perçoit le testicule séparé de la masse. Hydrocèle : transillumination positive, testicule non palpable séparément. Testicule non descendu : bourse vide.",
    CFCD, saisie=appariement(("Augmente aux pleurs", "Hernie"), ("Transillumination positive", "Hydrocèle"), ("Bourse vide", "Testicule non descendu"))))
C(Carte("hern-n-gar2", "289-07", "signes", "Testicule et hernie", "single", 5,
    "Hernie inguinale du garçon : palpation du testicule ?",
    ["Séparé de la masse"],
    ["Bourse", "Distinct"],
    "Signe",
    "Dans la hernie inguinale, on perçoit le testicule séparé de la masse ; dans l’hydrocèle vaginale, le testicule n’est pas palpable séparément.",
    CFCD, saisie=unique("+Séparé de la masse", "Inclus dans la masse", "Non palpable", "Ascensionné et douloureux")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("hern-m-def1", "289-01", "maladies", "Hernie, éventration, éviscération", "match", 4,
    "Associer définition et terme",
    ["Associer"],
    ["Paroi", "Péritoine"],
    "Définitions",
    "Hernie : issue de viscères recouverts de péritoine (sac) à travers un orifice naturel (inguinal, ombilical, ligne blanche) ; éventration : même issue à travers un orifice acquis (cicatrice), dans un sac péritonéal sous la peau ; éviscération : issue des viscères hors de la cavité abdominale sans sac, par désunion pariétale postopératoire, urgence chirurgicale.",
    CFCD, saisie=appariement(("Orifice naturel", "Hernie"), ("Cicatrice de laparotomie", "Éventration"), ("Désunion sans sac", "Éviscération"))))
C(Carte("hern-m-def2", "289-01", "prises-en-charge", "Éviscération postopératoire", "single", 4,
    "Éviscération postopératoire : prise en charge ?",
    ["Réintervention urgente"],
    ["Sac", "Désunion"],
    "Urgence",
    "Éviscération : urgence chirurgicale ; champ humide stérile sur les viscères, à jeun, puis réintervention.",
    HAS, saisie=unique("+Réintervention urgente", "Bandage herniaire", "Surveillance à 1 mois", "Ceinture abdominale")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("hern-r-enf1", "289-06", "prises-en-charge", "Hernie inguinale de l’enfant", "truefalse", 4,
    "Hernie inguinale de l’enfant, délai opératoire : vrai ou faux ?",
    ["Évaluer"],
    ["Canal péritonéo-vaginal", "Ovaire"],
    "Hernie de l’enfant",
    "Persistance du canal péritonéo-vaginal ; tuméfaction inguinale ou de la grande lèvre (souvent contenant l’ovaire chez la fille) ; risque d’étranglement maximal avant 1 an ; indication opératoire même asymptomatique, chirurgie programmée rapidement (urgente si ovaire non réductible).",
    CFCD, saisie=vrai_faux("V Risque d’étranglement maximal avant 1 an | Risque d’étranglement maximal à l’adolescence", "V Chirurgie programmée rapidement | Surveillance jusqu’à 5 ans", "V Ovaire possible dans la hernie | Ovaire non concerné chez la fille")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("hern-a-ana1", "289-04", "mecanismes", "Hernie oblique externe", "multiple", 3,
    "Hernie inguinale oblique externe : caractéristiques ?",
    ["Orifice inguinal profond", "Adulte jeune", "Descente scrotale possible"],
    ["Indirecte", "Canal"],
    "Anatomie",
    "Hernie oblique externe (indirecte) : passe par l’orifice inguinal profond, en dehors des vaisseaux épigastriques, fréquente chez l’adulte jeune, peut descendre dans la bourse. Directe : acquise par faiblesse pariétale. Crurale : en dedans de la veine fémorale.",
    CFCD, saisie=multiple("+Orifice inguinal profond", "+Adulte jeune", "+Descente scrotale possible", "En dedans de la veine fémorale", "Sous l’arcade crurale")))
C(Carte("hern-a-ana2", "289-04", "mecanismes", "Types de hernies de l’aine", "match", 3,
    "Type de hernie et trait : appariez.",
    ["Appariement"],
    ["Aine", "Paroi"],
    "Types",
    "Oblique externe : orifice profond, adulte jeune, enfant (canal péritonéo-vaginal). Directe : faiblesse pariétale du sujet âgé. Crurale : sous l’arcade, en dedans de la veine fémorale, femme âgée, risque d’étranglement.",
    CFCD, saisie=appariement(("Oblique externe", "Orifice inguinal profond"), ("Directe", "Faiblesse pariétale acquise"), ("Crurale", "En dedans de la veine fémorale"))))
C(Carte("hern-a-pec1", "289-10", "prises-en-charge", "Hernie ombilicale de l’enfant", "unique", 3,
    "Hernie ombilicale du nourrisson : évolution habituelle ?",
    ["Fermeture avant 4-5 ans"],
    ["Ombilic", "Nourrisson"],
    "Pronostic",
    "La hernie ombilicale de l’enfant se ferme spontanément le plus souvent avant 4-5 ans ; la hernie crurale, à risque d’étranglement élevé, est opérée rapidement ; résection intestinale si nécrose.",
    CFCD, saisie=unique("+Fermeture avant 4-5 ans", "Chirurgie dès le diagnostic", "Étranglement fréquent", "Fermeture après 15 ans")))
C(Carte("hern-a-fdr1", "289-03", "sante-publique", "Facteurs de hernies", "match", 3,
    "Hernie et facteur favorisant : appariez.",
    ["Appariement"],
    ["Paroi", "Pression"],
    "Facteurs",
    "Hernie inguinale de l’enfant : persistance du canal péritonéo-vaginal. Éventration : incision médiane, infection de paroi. Hernie ombilicale de l’adulte : dialyse péritonéale, ascite. Anomalies du collagène et tabac favorisent toutes les hernies.",
    CFCD, saisie=appariement(("Hernie inguinale de l’enfant", "Canal péritonéo-vaginal"), ("Éventration", "Laparotomie médiane"), ("Hernie ombilicale adulte", "Dialyse péritonéale"))))

# --- couverture 2026-12 (vague 24) ---
C(Carte("hern-n2-etr1", "289-08", "prises-en-charge", "Hernie étranglée", "truefalse", 3,
    "Hernie étranglée de l’adulte : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Aine", "Occlusion"],
    "Urgence",
    "Hernie douloureuse, dure, irréductible, non impulsive à la toux, ± occlusion. Ne pas forcer la réduction chez l’adulte (risque de réduction en masse d’une anse nécrosée) : chirurgie en urgence. Examiner les orifices herniaires devant toute occlusion. Chez le garçon : risque d’ischémie testiculaire.",
    CFCD, saisie=vrai_faux("V Hernie non impulsive à la toux | Hernie impulsive à la toux", "V Réduction forcée à éviter | Réduction forcée sous morphine", "V Orifices examinés devant une occlusion | Orifices examinés en option")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("hern-s2-ing1", "289-05", "signes", "Hernie inguinale : diagnostic", "truefalse", 2,
    "Hernie inguinale non compliquée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Aine", "Paroi"],
    "Clinique",
    "Le diagnostic de hernie inguinale typique est clinique : tuméfaction de l’aine apparaissant à l’effort et en position debout, impulsive à la toux, réductible, au-dessus de la ligne épine iliaque antérosupérieure-épine du pubis (la hernie crurale est en dessous). Échographie seulement si doute diagnostique.",
    CFCD, saisie=vrai_faux("V Diagnostic clinique | Scanner exigé", "V Au-dessus de la ligne de Malgaigne | Au-dessous de l’arcade crurale", "V Impulsive à la toux | Non impulsive à la toux")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("hern-b3-nec1", "289-08", "complications", "Hernie étranglée : risques", "multiple", 2,
    "Hernie étranglée : risques ?",
    ["Nécrose intestinale", "Réduction en masse d’une anse nécrosée", "Ischémie testiculaire"],
    ["Hernie", "Urgence"],
    "Risques",
    "Hernie étranglée : hernie douloureuse, dure, irréductible, non impulsive à la toux, avec signes d’occlusion (vomissements, arrêt des matières) ; constriction du contenu avec menace de nécrose : risque de nécrose intestinale, de réduction en masse d’une anse nécrosée, d’ischémie testiculaire chez le nourrisson ; chirurgie urgente.",
    CFCD, saisie=multiple("+Nécrose intestinale", "+Réduction en masse d’une anse nécrosée", "+Ischémie testiculaire", "Occlusion colique par volvulus", "Varicocèle")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("hern-d3-crur1", "289-05", "signes", "Hernie crurale", "unique", 2,
    "Hernie de l’aine sous la ligne de Malgaigne, femme âgée : type ?",
    ["Hernie crurale"],
    ["Aine", "Paroi"],
    "Type",
    "Hernie inguinale : tuméfaction impulsive et expansive à la toux, au-dessus de la ligne de Malgaigne (arcade crurale), réductible, examen debout et couché, imagerie non nécessaire si typique ; hernie crurale (fémorale) : sous la ligne de Malgaigne, plus fréquente chez la femme âgée, risque élevé d’étranglement.",
    CFCD, saisie=unique("+Hernie crurale", "Hernie inguinale directe de l’homme âgé", "Hernie ombilicale", "Éventration")))
C(Carte("hern-d3-etr1", "289-05", "complications", "Hernie étranglée", "multiple", 2,
    "Hernie étranglée : signes ?",
    ["Irréductible", "Non impulsive à la toux", "Douloureuse"],
    ["Aine", "Urgence"],
    "Signes",
    "Hernie étranglée : tuméfaction douloureuse, tendue, non impulsive à la toux, irréductible, avec syndrome occlusif possible ; urgence chirurgicale (risque de nécrose intestinale) ; ne pas tenter de réduction forcée.",
    CFCD, saisie=multiple("+Irréductible", "+Non impulsive à la toux", "+Douloureuse", "Expansive à la toux", "Indolore")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("hern-e3-fdr1", "289-03", "etiologies", "Hernie inguinale : facteurs", "multiple", 2,
    "Hernie inguinale de l’adulte : facteurs favorisants ?",
    ["Toux chronique", "Dysurie par adénome prostatique", "Sexe masculin"],
    ["Paroi", "Abdomen"],
    "Facteurs",
    "Facteurs de risque des hernies et éventrations : hyperpression abdominale (toux chronique, BPCO, constipation, dysurie, efforts, ascite, grossesse), faiblesse pariétale (âge, sexe masculin pour la hernie inguinale, collagénopathies, tabac), cicatrice (éventration : infection de paroi, obésité, corticoïdes) ; hernie crurale : femme âgée.",
    CFCD, saisie=multiple("+Toux chronique", "+Dysurie par adénome prostatique", "+Sexe masculin", "Sexe féminin", "Maigreur")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("hern-h3-etr1", "289-08", "signes", "Hernie étranglée : signes", "multiple", 2,
    "Hernie étranglée : signes cliniques ?",
    ["Tuméfaction douloureuse irréductible", "Arrêt des matières et des gaz", "Refus du biberon chez le nourrisson"],
    ["Hernie", "Urgence"],
    "Signes",
    "Hernie étranglée (constriction du contenu avec menace de nécrose : intestin, épiploon) : tuméfaction herniaire devenue douloureuse, dure, irréductible, non impulsive à la toux ; syndrome occlusif (vomissements, arrêt des matières et des gaz) ; nourrisson : pleurs, refus du biberon ; urgence chirurgicale (risque de réduction en masse d’une anse nécrosée).",
    CFCD, saisie=multiple("+Tuméfaction douloureuse irréductible", "+Arrêt des matières et des gaz", "+Refus du biberon chez le nourrisson", "Expansion à la toux conservée", "Tuméfaction réductible indolore")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("hern-p3-tab1", "289-05", "signes", "Hernies de l’aine : tableaux typiques", "match", 2,
    "Relier chaque tableau clinique de l’aine au diagnostic",
    ["Appariement"],
    ["Aine", "Examen"],
    "Tableaux",
    "Hernie inguinale : tuméfaction de l’aine apparaissant à l’effort, impulsive et expansive à la toux, réductible, au-dessus de la ligne de Malgaigne (épine iliaque antérosupérieure-épine du pubis) ; hernie crurale : sous la ligne, plus fréquente chez la femme âgée, risque élevé d’étranglement ; hernie étranglée : tuméfaction douloureuse, irréductible, non impulsive, avec syndrome occlusif possible ; chez le nourrisson, hernie inguinale par persistance du canal péritonéo-vaginal.",
    CFCD, saisie=appariement(("Tuméfaction de l’aine à l’effort, réductible", "Hernie inguinale non compliquée"), ("Tuméfaction douloureuse irréductible, vomissements", "Hernie étranglée"), ("Femme âgée, tuméfaction sous la ligne de Malgaigne", "Hernie crurale"), ("Nourrisson, tuméfaction inguinoscrotale aux pleurs", "Hernie congénitale par canal péritonéo-vaginal"))))

# --- couverture 2026-12 (vague 53) ---
C(Carte("hern-u3-cru1", "289-02", "maladies", "Hernie crurale : terrain", "unique", 2,
    "Hernie crurale : terrain le plus typique ?",
    ["Femme âgée"],
    ["Hernie", "Étranglement"],
    "Terrain",
    "Épidémiologie des hernies pariétales : hernie inguinale la plus fréquente, surtout chez l’homme ; hernie crurale surtout chez la femme âgée, à fort risque d’étranglement ; hernie ombilicale fréquente chez le nourrisson (régresse souvent) et l’adulte (cirrhose, obésité).",
    CFCD, saisie=unique("+Femme âgée", "Homme jeune sportif", "Nourrisson", "Adolescent")))
C(Carte("hern-u3-img1", "289-09", "imagerie", "Hernie typique : imagerie", "unique", 2,
    "Hernie inguinale cliniquement typique : imagerie avant chirurgie ?",
    ["Aucune"],
    ["Hernie", "Clinique"],
    "Imagerie",
    "Imagerie des hernies : diagnostic clinique, aucune imagerie si hernie typique ; échographie en cas de doute (petite hernie, douleur inguinale sans tuméfaction) ; scanner en cas de suspicion de complication (étranglement, occlusion) ou de hernie complexe.",
    CFCD, saisie=unique("+Aucune", "Scanner systématique", "IRM pelvienne", "Herniographie")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-289-01", "289-06", "signes", "Hernie", "unique", 4,
    "Tuméfaction inguinale de l’enfant qui s’illumine : quel diagnostic ?",
    ["Hydrocèle"],
    ["Transillumination", "Liquide"],
    "Sémiologie",
    "La transillumination positive traduit du liquide, non une anse.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Hydrocèle", "Adénite inguinale", "Hernie étranglée", "Torsion du testicule")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-289-02", "289-06", "sante-publique", "Hernie inguinale de l’enfant", "unique", 6,
    "Hernie inguinale de l’enfant : quel côté est le plus touché ?",
    ["Droit"],
    ["Fermeture plus tardive du canal", "Prématuré"],
    "Anatomie",
    "Bilatérale dans environ 10 % des cas.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Droit", "Gauche", "Les deux également", "Médian")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-289-03", "289-01", "maladies", "Hernies", "unique", 7,
    "Hernie : quelles trois structures la composent ?",
    ["Orifice, sac, contenu"],
    ["Collet", "Péritoine pariétal"],
    "Diagnostic",
    "Contenu : grêle, épiploon…",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Orifice, sac, contenu", "Fascia, cartilage, bourse", "Muscle, nerf, veine", "Kyste, pus, coque")))
C(Carte("v70-289-04", "289-01", "maladies", "Hernies", "unique", 7,
    "Hernie par glissement : que contient la paroi du sac ?",
    ["Un viscère"],
    ["Côlon ou vessie accolés", "Risque de plaie opératoire"],
    "Diagnostic",
    "Fréquente chez l’homme âgé.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Un viscère", "Un muscle", "Un os", "Un ganglion")))
C(Carte("v70-289-05", "289-01", "maladies", "Hernies", "unique", 7,
    "Éventration : quel facteur de risque domine ?",
    ["Infection du site opératoire"],
    ["Obésité, toux, dénutrition", "Laparotomie médiane"],
    "Diagnostic",
    "Petites bouchées de suture.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Infection du site opératoire", "Sexe féminin", "Groupe sanguin", "Peau claire")))
C(Carte("v70-289-06", "289-07", "signes", "Hernie de l’enfant", "unique", 7,
    "Hernie du nourrisson devenue dure et irréductible : quelle conduite ?",
    ["Avis chirurgical urgent"],
    ["Vomissements", "Souffrance testiculaire"],
    "Sémiologie",
    "Réduction douce puis opération rapide.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Avis chirurgical urgent", "Surveillance à un an", "Bandage herniaire", "Ceinture élastique")))
C(Carte("v70-289-07", "289-07", "signes", "Hernie de l’enfant", "unique", 7,
    "Petite fille avec boule inguinale ferme et mobile : quel organe hernié ?",
    ["Ovaire"],
    ["Ne pas forcer la réduction", "Risque de torsion"],
    "Anatomie",
    "Échographie, chirurgie rapide.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Ovaire", "Vessie", "Vésicule", "Rate")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-289-08", "289-06", "medicaments", "Hernie", "unique", 7,
    "Hernie inguinale de l’enfant : quand opérer ?",
    ["Dès le diagnostic"],
    ["Risque d’étranglement", "Hernie ombilicale : attendre"],
    "Traitement",
    "Garçon ancien prématuré : priorité.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Dès le diagnostic", "À 6 ans", "Après la marche", "Si douleur seulement")))
C(Carte("v70-289-09", "289-07", "etiologies", "Hernie inguinale de l’enfant", "unique", 7,
    "Hernie inguinale du garçon : quelle anomalie anatomique ?",
    ["Canal péritonéovaginal perméable"],
    ["Congénitale", "Oblique externe"],
    "Étiologie",
    "Adulte : paroi faible.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Canal péritonéovaginal perméable", "Faiblesse musculaire", "Cicatrice", "Obésité")))
C(Carte("v70-289-10", "289-08", "signes", "Hernie", "unique", 7,
    "Hernie crurale : quel siège par rapport à la ligne de Malgaigne ?",
    ["Au-dessous"],
    ["Femme âgée", "S’étrangle souvent"],
    "Anatomie",
    "Petite, manquée chez l’obèse.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Au-dessous", "Au-dessus", "Sur l’ombilic", "Dans le scrotum")))
C(Carte("v70-289-11", "289-10", "prises-en-charge", "Hernies", "unique", 7,
    "Hernie étranglée réduite par le patient : quelle conduite ?",
    ["Surveillance hospitalière et chirurgie rapide"],
    ["Risque d’anse souffrante", "Récidive"],
    "Prise en charge",
    "Ne pas forcer une réduction.",
    ("HAS · Hernie inguinale de l’adulte, prise en charge chirurgicale", "https://www.has-sante.fr"), saisie=unique("+Surveillance hospitalière et chirurgie rapide", "Retour à domicile sans suite", "Bandage à vie", "Coloscopie")))
C(Carte("v70-289-12", "289-10", "medicaments", "Hernies", "unique", 7,
    "Hernie inguinale : quelle prothèse limite les récidives ?",
    ["Filet synthétique"],
    ["Lichtenstein ou cœlioscopie", "Sans tension"],
    "Traitement",
    "Récidive ≈ 2 %.",
    ("HAS · Hernie inguinale de l’adulte, prise en charge chirurgicale", "https://www.has-sante.fr"), saisie=unique("+Filet synthétique", "Clip métallique", "Colle seule", "Greffe d’os")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-289-13", "289-03", "sante-publique", "Hernies", "unique", 7,
    "Hernie étranglée : quel type s’étrangle le plus ?",
    ["Crurale"],
    ["Orifice étroit et rigide", "Femme âgée"],
    "Santé publique",
    "Opérer toujours.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Crurale", "Inguinale directe", "Ligne blanche", "Ombilicale du nourrisson")))
C(Carte("v70-289-14", "289-04", "mecanismes", "Hernies", "unique", 7,
    "Hernie directe : par où passe-t-elle par rapport aux vaisseaux épigastriques ?",
    ["En dedans"],
    ["Triangle de Hesselbach", "Homme mûr"],
    "Mécanisme",
    "Indirecte : en dehors.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+En dedans", "En dehors", "En arrière du psoas", "Au-dessus de l’ombilic")))
C(Carte("v71-289-01", "289-05", "medicaments", "Hernie inguinale de l’adulte", "unique", 5,
    "Hernie inguinale symptomatique de l’adulte : quel traitement de référence ?",
    ["Cure avec prothèse"],
    ["Voie ouverte ou cœlioscopie", "Ambulatoire"],
    "Traitement",
    "Le renfort prothétique réduit nettement les récidives. Le bandage ne traite pas la hernie.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Cure avec prothèse", "Bandage herniaire", "Suture simple", "Kinésithérapie")))
C(Carte("v71-289-02", "289-05", "complications", "Chirurgie herniaire", "unique", 7,
    "Après cure de hernie inguinale : quelle complication tardive est la plus fréquente ?",
    ["Douleur chronique"],
    ["Nerf ilio-inguinal", "Au-delà de 3 mois"],
    "Complication",
    "Environ un opéré sur dix garde une douleur de l’aine, souvent neuropathique. Les récidives sont devenues rares avec les prothèses.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Douleur chronique", "Stérilité", "Occlusion", "Embolie")))
C(Carte("v71-289-03", "289-05", "maladies", "Hernie obturatrice", "unique", 9,
    "Occlusion chez une femme âgée maigre, douleur à la face interne de cuisse : quelle hernie ?",
    ["Hernie obturatrice"],
    ["Signe de Howship-Romberg", "Scanner"],
    "Hernie",
    "La hernie comprime le nerf obturateur. Elle ne se palpe pas et se découvre au scanner, devant une occlusion.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Hernie obturatrice", "Hernie ombilicale", "Hernie hiatale", "Hernie épigastrique")))
C(Carte("v71-289-04", "289-10", "seuils", "Le nombril qui bombe", "unique", 1,
    "Bosse du nombril à 8 mois, molle et réductible : que prédire aux parents ?",
    ["Fermeture avant 4-5 ans"],
    ["Pas de bandage", "Chirurgie si persistance"],
    "Pronostic",
    "Aucun bandage ni pièce de monnaie n’est utile.",
    ("HAS · Hernie inguinale de l’adulte, prise en charge chirurgicale", "https://www.has-sante.fr"), saisie=unique("+Fermeture avant 4-5 ans", "Étranglement avant 1 an", "Persistance à vie", "Rupture spontanée")))
C(Carte("v71-289-05", "289-10", "medicaments", "Sans tension", "unique", 2,
    "Lichtenstein ou cœlioscopie de l’aine : quel matériel renforce la paroi ?",
    ["Filet synthétique"],
    ["Polypropylène", "Réparation sans tension"],
    "Matériel",
    "Des douleurs chroniques touchent environ un opéré sur dix.",
    ("HAS · Hernie inguinale de l’adulte, prise en charge chirurgicale", "https://www.has-sante.fr"), saisie=unique("+Filet synthétique", "Plaque vissée", "Peau de porc fraîche", "Ciment osseux")))
C(Carte("v71-289-06", "289-10", "prises-en-charge", "Rentrée toute seule, et après ?", "unique", 3,
    "Hernie bloquée quatre heures puis rentrée à la maison : quelle suite ?",
    ["Surveillance hospitalière et chirurgie rapide"],
    ["Risque de nécrose", "Récidive"],
    "Suite",
    "Une anse abîmée peut se perforer après coup.",
    ("HAS · Hernie inguinale de l’adulte, prise en charge chirurgicale", "https://www.has-sante.fr"), saisie=unique("+Surveillance hospitalière et chirurgie rapide", "Retour au sport immédiat", "Bandage pendant un an", "Contrôle dans six mois")))
C(Carte("v71-289-07", "289-01", "prises-en-charge", "Les anses dans le pansement", "unique", 1,
    "Anses visibles au huitième jour d’une laparotomie : que faire ?",
    ["Réintervention urgente"],
    ["Champ stérile humide", "À jeun"],
    "Conduite",
    "On protège les anses par des champs humides en attendant.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Réintervention urgente", "Pansement gras simple", "Ceinture abdominale", "Cicatrisation dirigée")))
C(Carte("v71-289-08", "289-01", "mecanismes", "Trois mots pour une hernie", "unique", 1,
    "Décrire une hernie au bloc : quels éléments nommer ?",
    ["Orifice, sac, contenu"],
    ["Collet", "Péritoine évaginé"],
    "Éléments",
    "Le collet étroit favorise l’étranglement.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Orifice, sac, contenu", "Peau, muscle, os", "Artère, veine, nerf", "Pli, crête, aine")))
C(Carte("v71-289-09", "289-01", "mecanismes", "Le côlon fait la paroi", "unique", 3,
    "Hernie inguinale par glissement : quel danger en ouvrant le sac ?",
    ["Un viscère"],
    ["Côlon, vessie", "Plaie opératoire"],
    "Structure",
    "Côlon ou vessie forment une partie de sa paroi.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Un viscère", "Un tendon", "Le canal déférent", "Le nerf sciatique")))
C(Carte("v71-289-10", "289-01", "etiologies", "L’abcès de paroi d’il y a un an", "unique", 1,
    "Bosse sur une cicatrice ancienne : quelle complication précoce l’explique ?",
    ["Infection du site opératoire"],
    ["Obésité, toux aussi", "Paroi fragile"],
    "Facteur",
    "Obésité, toux et tabac s’y ajoutent.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Infection du site opératoire", "Allergie au fil", "Transfusion", "Anesthésie locale")))
C(Carte("v71-289-11", "289-02", "sante-publique", "Petite et sous le pli", "unique", 1,
    "Tuméfaction sous l’arcade crurale : chez quel patient la rencontre-t-on surtout ?",
    ["Femme âgée"],
    ["Étranglement fréquent", "Oubliée en cas d’occlusion"],
    "Terrain",
    "L’étranglement en est souvent le mode de découverte.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Femme âgée", "Nourrisson garçon", "Homme jeune sportif", "Adolescente")))
C(Carte("v71-289-12", "289-05", "complications", "Un an après, toujours mal", "unique", 2,
    "Opéré de l’aine en 2023, brûlure et décharge à la marche : quelle séquelle fréquente ?",
    ["Douleur chronique"],
    ["Nerfs ilio-inguinal ou génitofémoral", "Un opéré sur dix environ"],
    "Séquelle",
    "Les nerfs ilio-inguinal et génitofémoral sont en cause.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Douleur chronique", "Ascite cloisonnée", "Paralysie du quadriceps", "Fistule digestive")))
C(Carte("v71-289-13", "289-05", "sante-publique", "Le palper suffit", "unique", 1,
    "Tuméfaction de l’aine réductible, impulsive à la toux : quelle place pour l’échographie ?",
    ["Pas nécessaire"],
    ["Diagnostic clinique", "Utile si doute ou obésité"],
    "Avis",
    "On la réserve aux cas douteux.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Pas nécessaire", "Obligatoire avant la chirurgie", "À répéter chaque semestre", "Utile pour mesurer le collet")))
C(Carte("v71-289-14", "289-05", "maladies", "En dessous de la ligne", "unique", 2,
    "Petite tuméfaction à la racine de la cuisse, femme mince : quelle hernie ?",
    ["Hernie crurale"],
    ["Étranglement fréquent", "Anneau fémoral étroit"],
    "Type",
    "Son collet étroit l’expose à l’étranglement.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Hernie crurale", "Hernie ombilicale", "Hernie inguinale directe", "Hernie de Spiegel")))
C(Carte("v71-289-15", "289-05", "prises-en-charge", "Un filet plutôt que des points", "unique", 1,
    "Hernie de l’aine gênante d’un maçon : quelle opération diminue le plus les récidives ?",
    ["Cure avec prothèse"],
    ["Lichtenstein ou cœlioscopie", "Treillis synthétique"],
    "Traitement",
    "Elle se fait par voie ouverte ou cœlioscopique.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Cure avec prothèse", "Suture simple du collet", "Port d’un bandage", "Résection du testicule")))
C(Carte("v71-289-16", "289-05", "maladies", "Un signe à la cuisse", "unique", 3,
    "Signe de Howship-Romberg et grêle dilaté chez une nonagénaire : quelle hernie ?",
    ["Hernie obturatrice"],
    ["Maigreur extrême", "Scanner décisif"],
    "Type",
    "Le scanner fait le diagnostic.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Hernie obturatrice", "Hernie de Littré", "Hernie périnéale", "Hernie diaphragmatique")))
C(Carte("v71-289-17", "289-07", "maladies", "Une bosse qui va et vient", "unique", 1,
    "Pleurs, tuméfaction de l’aine qui rentre avec un gargouillis : quel diagnostic chez le nourrisson ?",
    ["Hernie inguinale"],
    ["Canal péritonéovaginal perméable", "Chirurgie programmée"],
    "Diagnostic",
    "La hernie contient surtout du grêle.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Hernie inguinale", "Hydrocèle", "Ectopie testiculaire", "Adénite")))
C(Carte("v71-289-18", "289-07", "signes", "Deux choses distinctes sous les doigts", "unique", 3,
    "Bourse gonflée par du contenu intestinal : où est la glande par rapport à la tuméfaction ?",
    ["Séparé de la masse"],
    ["Pôle supérieur non palpable", "Transillumination négative"],
    "Position du testicule",
    "Dans l’hydrocèle, il est enveloppé par le liquide.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Séparé de la masse", "Noyé dans la masse", "Absent de la bourse", "Remonté dans l’abdomen")))
C(Carte("v71-289-19", "289-07", "prises-en-charge", "Elle ne rentre plus", "unique", 1,
    "Tuméfaction de l’aine dure, vomissements, nourrisson inconsolable : quelle décision ?",
    ["Avis chirurgical urgent"],
    ["Souffrance du testicule et du grêle", "Réduction sous analgésie"],
    "Décision",
    "Le testicule et le grêle peuvent souffrir en quelques heures.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Avis chirurgical urgent", "Bandage et contrôle à un mois", "Antalgique et retour", "Ponction évacuatrice")))
C(Carte("v71-289-20", "289-07", "complications", "Une olive dans l’aine", "unique", 2,
    "Hernie de la grande lèvre chez un nourrisson fille : quel organe contient-elle volontiers ?",
    ["Ovaire"],
    ["Risque de torsion", "Ne pas forcer la réduction"],
    "Contenu",
    "On ne force pas la réduction, on opère vite.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Ovaire", "Vessie", "Appendice", "Rein")))
C(Carte("v71-289-21", "289-07", "mecanismes", "Un passage resté ouvert", "unique", 2,
    "Hernie de l’enfant, hydrocèle communicante, kyste du cordon : quelle anomalie commune ?",
    ["Canal péritonéovaginal perméable"],
    ["Fermeture habituelle autour de la naissance", "Prématurité"],
    "Anomalie",
    "La prématurité augmente donc le risque.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Canal péritonéovaginal perméable", "Faiblesse musculaire acquise", "Anneau ombilical large", "Gubernaculum absent")))
C(Carte("v71-289-22", "289-06", "prises-en-charge", "Pas de temps d’observation", "unique", 6,
    "Garçon de 5 mois, hernie inguinale réductible : quel moment pour la cure ?",
    ["Dès le diagnostic"],
    ["Étranglement", "Testicule menacé"],
    "Moment",
    "La hernie ombilicale, elle, s’observe jusqu’à 4 ans environ.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Dès le diagnostic", "À l’âge de 2 ans", "À la puberté", "À la première douleur")))
C(Carte("v71-289-23", "289-08", "signes", "Sous la ligne du pli", "unique", 7,
    "Ligne de Malgaigne : où siège une tuméfaction fémorale ?",
    ["Au-dessous"],
    ["Femme maigre", "Étranglement fréquent"],
    "Siège",
    "La hernie inguinale, elle, est au-dessus.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Au-dessous", "Au-dessus", "En pleine ligne", "En dedans du pubis")))
C(Carte("v71-289-24", "289-06", "signes", "Un côté descend plus tard", "unique", 6,
    "Hernie par canal péritonéovaginal perméable : de quel côté surtout ?",
    ["Droit"],
    ["Garçon", "Prématuré"],
    "Côté",
    "Le testicule y descend plus tardivement.",
    ("Collège français de chirurgie digestive · Référentiel, item 289 Hernie pariétale", "https://www.snfcp.org"), saisie=unique("+Droit", "Gauche", "Médian", "Bilatéral d’emblée")))
