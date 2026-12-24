"""Item 243 · Hypothyroïdie."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEEDMM = ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org")
SFE = ("SFE · Consensus sur l’hypothyroïdie fruste de l’adulte, 2019 ; HAS, hypothyroïdies frustes 2007", "https://www.sfendocrino.org")
ETA = ("ETA 2013 Guideline: management of subclinical hypothyroidism. Eur Thyroid J 2013;2:215-28", "https://doi.org/10.1159/000356507")

LOT = Lot(items=[243], theme={243: "endo"}, icone={243: "thyroid"}, etiquette={243: "Hypothyroïdie"})
C = LOT.cartes.append

C(Carte("hypot-def", "243-01", "maladies", "Définition de l’hypothyroïdie", "match", 1,
    "TSH et T4L : associe chaque profil biologique au diagnostic.",
    ["TSH haute, T4L basse : avérée ; TSH haute, T4L normale : fruste ; T4L basse, TSH non élevée : centrale"],
    ["TSH en première intention", "Hypophyse"],
    "Définition",
    "L’hypothyroïdie est une insuffisance de sécrétion des hormones thyroïdiennes. Hypothyroïdie primaire (périphérique, la plus fréquente) : TSH élevée ; avérée si la T4L est basse, fruste (infraclinique) si la T4L est normale. Hypothyroïdie centrale (hypophysaire ou hypothalamique) : T4L basse avec TSH normale ou basse, inadaptée ; dans ce cas la TSH seule est trompeuse.",
    CEEDMM, saisie=appariement(("TSH élevée, T4L basse", "Hypothyroïdie primaire avérée"), ("TSH élevée, T4L normale", "Hypothyroïdie fruste"), ("T4L basse, TSH normale", "Hypothyroïdie centrale"))))
C(Carte("hypot-prevalence", "243-02", "sante-publique", "Prévalence de l’hypothyroïdie", "truefalse", 2,
    "Prévalence de l’hypothyroïdie : vrai ou faux ?",
    ["Fréquente, surtout chez la femme et avec l’âge ; forme fruste plus fréquente"],
    ["Sex-ratio", "Âge"],
    "Prévalence",
    "L’hypothyroïdie avérée touche environ 1 à 2 % de la population (surtout les femmes, sex-ratio d’environ 1 homme pour 5 à 10 femmes) ; l’hypothyroïdie fruste concerne environ 4 à 10 % des adultes, davantage après 60 ans. La lévothyroxine fait partie des médicaments les plus prescrits en France.",
    SFE, saisie=vrai_faux("V Elle est plus fréquente chez la femme | Elle est plus fréquente chez l’homme", "V Sa fréquence augmente avec l’âge | Sa fréquence diminue avec l’âge", "F L’hypothyroïdie fruste est plus rare que l’avérée | L’hypothyroïdie fruste est plus fréquente que l’avérée", "F Elle touche moins d’une personne sur 10 000 | Elle touche plusieurs pour cent de la population")))
C(Carte("hypot-hashimoto", "243-03", "mecanismes", "Physiopathologie de la thyroïdite de Hashimoto", "multi", 2,
    "Caractéristiques de la thyroïdite de Hashimoto ?",
    ["Auto-immune, anti-TPO élevés, infiltrat lymphocytaire, goitre ferme"],
    ["Lymphocytes T", "Échographie hypoéchogène"],
    "Hashimoto",
    "Thyroïdite auto-immune chronique : infiltration lymphocytaire de la thyroïde, destruction des thyréocytes (lymphocytes T cytotoxiques, apoptose), anticorps anti-thyroperoxydase (anti-TPO) très élevés, parfois anti-thyroglobuline. Goitre ferme, irrégulier, indolore ; échographie hypoéchogène hétérogène. Évolution vers l’hypothyroïdie définitive. Terrain auto-immun (vitiligo, diabète de type 1, maladie cœliaque, Biermer). Risque rare de lymphome thyroïdien.",
    CEEDMM, saisie=multiple("+Anticorps anti-TPO élevés", "+Infiltrat lymphocytaire", "+Goitre ferme et indolore", "+Association à d’autres maladies auto-immunes", "Anticorps anti-récepteur de la TSH stimulants", "Fixation intense en scintigraphie")))
C(Carte("hypot-clinique", "243-04", "signes", "Signes cliniques d’hypothyroïdie", "multi", 1,
    "Signes cliniques d’hypothyroïdie ?",
    ["Asthénie, frilosité, constipation, bradycardie, peau sèche, prise de poids modérée, infiltration"],
    ["Hypométabolisme", "Myxœdème"],
    "Clinique",
    "Syndrome d’hypométabolisme : asthénie, ralentissement psychomoteur, frilosité, constipation, bradycardie, prise de poids modérée, crampes, ROT lents. Atteinte cutanéophanérienne et infiltration (myxœdème) : peau sèche, pâle et cireuse, chute des cheveux et de la queue des sourcils, visage bouffi, macroglossie, voix rauque, syndrome du canal carpien, hypoacousie. Troubles des règles, baisse de libido. Signes souvent frustes chez le sujet âgé.",
    CEEDMM, saisie=multiple("+Frilosité", "+Constipation", "+Bradycardie", "+Peau sèche", "Thermophobie", "Diarrhée motrice")))
C(Carte("hypot-dosages", "243-05", "biologie", "Stratégie des dosages hormonaux", "single", 1,
    "Premier dosage devant une suspicion d’hypothyroïdie ?",
    ["TSH seule"],
    ["T4L si anormale", "Sauf atteinte hypophysaire"],
    "Dosages",
    "En première intention, doser la TSH seule ; si elle est élevée, doser la T4L (avérée ou fruste) et les anticorps anti-TPO pour la cause. Exception : suspicion d’atteinte hypothalamo-hypophysaire, où il faut doser d’emblée TSH et T4L (la TSH peut être normale). La T3 n’a aucun intérêt dans l’hypothyroïdie.",
    CEEDMM, saisie=unique("+TSH seule", "T3 libre", "T4L et T3L", "Thyroglobuline")))
C(Carte("hypot-bio-nonspe", "243-06", "biologie", "Signes biologiques non spécifiques", "multi", 2,
    "Anomalies biologiques non spécifiques de l’hypothyroïdie ?",
    ["Hypercholestérolémie, anémie, hyponatrémie, CPK élevées"],
    ["LDL", "Macrocytose"],
    "Biologie",
    "Signes non spécifiques : hypercholestérolémie (LDL), anémie souvent normo- ou macrocytaire (parfois Biermer associé), hyponatrémie de dilution, élévation des CPK (atteinte musculaire), hyperprolactinémie modérée (TRH stimule la prolactine). Signes spécifiques : TSH élevée, T4L basse, anticorps anti-TPO. Penser à l’hypothyroïdie devant une hypercholestérolémie ou des CPK élevées inexpliquées.",
    CEEDMM, saisie=multiple("+Hypercholestérolémie", "+Hyponatrémie", "+Élévation des CPK", "+Anémie macrocytaire", "Hypocholestérolémie", "Hypercalcémie")))
C(Carte("hypot-complications", "243-07", "complications", "Complications de l’hypothyroïdie", "multi", 2,
    "Complications de l’hypothyroïdie ?",
    ["Coma myxœdémateux, insuffisance coronaire, péricardite, hyponatrémie, complications obstétricales"],
    ["Sujet âgé", "Grossesse"],
    "Complications",
    "Complications : cardiovasculaires (athérome favorisé par l’hypercholestérolémie, insuffisance coronaire révélée par le traitement, péricardite, insuffisance cardiaque), neuromusculaires (myopathie, canal carpien), apnées du sommeil, hyponatrémie, coma myxœdémateux (rare et grave : hypothermie, troubles de conscience, bradycardie, chez le sujet âgé après une infection, un froid ou un sédatif), complications de la grossesse (fausse couche, prématurité, troubles du neurodéveloppement fœtal si non traitée), infertilité.",
    CEEDMM, saisie=multiple("+Coma myxœdémateux", "+Péricardite", "+Insuffisance coronaire", "+Fausse couche", "Hypercalcémie maligne", "Ostéoporose par excès d’hormones")))
C(Carte("hypot-fdr", "243-08", "etiologies", "Facteurs de risque d’hypothyroïdie", "multi", 1,
    "Facteurs de risque justifiant un dosage de TSH ?",
    ["Femme âgée, auto-immunité, amiodarone, lithium, irradiation cervicale, post-partum, immunothérapie"],
    ["Dépistage ciblé", "Inhibiteurs de checkpoint"],
    "Facteurs de risque",
    "Facteurs de risque : sexe féminin, âge > 60 ans, antécédents familiaux ou personnels de maladie auto-immune (diabète de type 1, vitiligo, maladie cœliaque), antécédent de thyroïdectomie, d’iode radioactif ou d’irradiation cervicale, médicaments (amiodarone et produits iodés, lithium, interféron, inhibiteurs de points de contrôle immunitaire, inhibiteurs de tyrosine kinase), post-partum, trisomie 21, syndrome de Turner. Pas de dépistage systématique en population générale, mais un dépistage ciblé.",
    SFE, saisie=multiple("+Traitement par amiodarone", "+Traitement par lithium", "+Irradiation cervicale", "+Diabète de type 1", "Traitement par paracétamol", "Sexe masculin jeune")))
C(Carte("hypot-etiologies", "243-09", "etiologies", "Principales causes d’hypothyroïdie", "match", 2,
    "Associe chaque tableau à la cause d’hypothyroïdie.",
    ["Goitre ferme, anti-TPO : Hashimoto ; douleur cervicale fébrile : De Quervain ; après accouchement : post-partum"],
    ["Transitoire", "Iatrogène"],
    "Étiologies",
    "Causes primaires : thyroïdite de Hashimoto (goitre, anti-TPO), thyroïdite atrophique (sujet âgé, sans goitre), iatrogènes (thyroïdectomie, iode radioactif, amiodarone, lithium, immunothérapies), thyroïdites transitoires (subaiguë de De Quervain avec douleur cervicale fébrile et syndrome inflammatoire, post-partum, silencieuse), carence iodée (rare en France), troubles de l’hormonosynthèse congénitaux. Causes centrales : adénome hypophysaire, chirurgie, radiothérapie, nécrose (Sheehan).",
    CEEDMM, saisie=appariement(("Goitre ferme et anti-TPO élevés", "Thyroïdite de Hashimoto"), ("Douleur cervicale fébrile, CRP élevée", "Thyroïdite subaiguë de De Quervain"), ("Trois mois après un accouchement", "Thyroïdite du post-partum"), ("T4L basse et TSH normale après radiothérapie hypophysaire", "Hypothyroïdie centrale"))))
C(Carte("hypot-traitement", "243-10", "medicaments", "Hormonothérapie substitutive", "truefalse", 1,
    "Lévothyroxine : vrai ou faux ?",
    ["Le matin à jeun, dose 1,6 µg/kg/j, TSH contrôlée à 6-8 semaines"],
    ["Demi-vie de 7 jours", "Grossesse"],
    "Traitement",
    "Traitement par lévothyroxine (T4), une prise par jour le matin à jeun (30 minutes avant le petit-déjeuner, à distance du fer, du calcium et des inhibiteurs de la pompe à protons), à vie dans les formes définitives. Dose de substitution complète chez l’adulte jeune : environ 1,6 µg/kg/j, débutée d’emblée. Surveillance par la TSH 6 à 8 semaines après chaque changement de dose (demi-vie de 7 jours), cible dans les normes ; puis tous les ans. Grossesse : augmenter la dose d’environ 30 % dès le diagnostic de grossesse (cible TSH < 2,5 mUI/L). Hypothyroïdie centrale : surveillance par la T4L.",
    CEEDMM, saisie=vrai_faux("V La lévothyroxine se prend le matin à jeun | La lévothyroxine se prend au coucher après le repas", "V La TSH est contrôlée 6 à 8 semaines après un changement de dose | La TSH est contrôlée 48 h après un changement de dose", "F La T3 est le traitement de référence | La lévothyroxine est le traitement de référence", "V La dose augmente dès le début d’une grossesse | La dose diminue au début d’une grossesse")))
C(Carte("hypot-sujet-age", "243-11", "prises-en-charge", "Hypothyroïdie du sujet âgé ou coronarien", "multi", 2,
    "Précautions de traitement chez un coronarien hypothyroïdien ?",
    ["Faible dose initiale 12,5-25 µg/j, augmentation lente, ECG, surveillance des angors"],
    ["Démasquer l’ischémie", "Bêtabloquant"],
    "Sujet âgé",
    "Chez le sujet âgé ou coronarien, la restauration de l’euthyroïdie augmente la consommation myocardique d’oxygène et peut démasquer ou aggraver une ischémie : débuter à faible dose (12,5 à 25 µg/j), augmenter très progressivement (paliers de 12,5 à 25 µg toutes les 2 à 4 semaines), sous surveillance clinique et ECG, éventuellement sous couvert d’un bêtabloquant ; revascularisation coronaire avant substitution complète si besoin. Cible de TSH plus haute tolérée chez le très âgé. Éviter le surdosage (fibrillation atriale, ostéoporose).",
    CEEDMM, saisie=multiple("+Dose initiale de 12,5 à 25 µg par jour", "+Augmentation très progressive", "+Surveillance ECG", "+Surveillance de l’angor", "Dose complète d’emblée", "Ajout de T3")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "hypot-clinique": "hypothyro-diagnostic",
    "hypot-bio-nonspe": "hypothyro-marquage",
    "hypot-def": "edn-243-definition",
    "hypot-prevalence": "edn-243-frequence",
    "hypot-hashimoto": "edn-243-hashimoto",
    "hypot-dosages": "edn-243-biologie",
    "hypot-complications": "edn-243-coma",
    "hypot-fdr": "edn-243-autoimmunite",
    "hypot-etiologies": "edn-243-chirurgie",
    "hypot-traitement": "edn-243-levothyroxine",
    "hypot-sujet-age": "edn-243-coronarien"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("hypot-v-levo", "243-10", "medicaments", "Surveillance de la lévothyroxine", "single", 5,
    "Lévothyroxine : délai de contrôle de la TSH après un changement de dose ?",
    ["6 à 8 semaines"],
    ["Équilibre", "Demi-vie", "Palier"],
    "Pas trop tôt",
    "Lévothyroxine : une prise le matin à jeun, dose substitutive ≈ 1,6 µg/kg/j chez l’adulte jeune, TSH contrôlée 6 à 8 semaines après chaque changement de dose (état d’équilibre), puis annuellement une fois stabilisée.",
    CEEDMM, saisie=unique("+6 à 8 semaines", "48 heures après la prise", "Une semaine plus tard", "Un an après")))
C(Carte("hypot-v-age", "243-11", "medicaments", "Hypothyroïdie du coronarien", "truefalse", 6,
    "Traiter une hypothyroïdie chez un coronarien : vrai ou faux ?",
    ["Faible dose, paliers lents, ECG"],
    ["Ischémie", "Progressif", "Surveillance cardiaque"],
    "Prudence",
    "Chez le sujet âgé ou coronarien : débuter à faible dose (12,5-25 µg/j), augmenter lentement par paliers toutes les 4 à 6 semaines, sous surveillance clinique et ECG ; la normalisation de la TSH se fait lentement, et une TSH un peu haute peut être acceptée chez le sujet très âgé.",
    CEEDMM, saisie=vrai_faux("V On débute à faible dose chez le coronarien | On débute à pleine dose chez le coronarien",
                             "V L’augmentation se fait par paliers lents | L’augmentation se fait en quelques jours",
                             "F La TSH doit être normalisée en quelques jours | La TSH se normalise lentement chez le coronarien")))
C(Carte("hypot-v-clin", "243-04", "signes", "Clinique de l’hypothyroïdie", "single", 5,
    "Frilosité, constipation, bradycardie, peau sèche, prise de poids. Diagnostic ?",
    ["Hypothyroïdie"],
    ["Ralentissement", "Myxœdème", "Froid"],
    "Hypométabolisme",
    "Signes d’hypothyroïdie : asthénie, frilosité, constipation, bradycardie, prise de poids modérée, peau sèche et froide, dépilation, infiltration (myxœdème : visage bouffi, macroglossie, voix rauque), crampes, ralentissement psychomoteur, syndrome du canal carpien.",
    CEEDMM, saisie=unique("+Hypothyroïdie", "Hyperthyroïdie", "Insuffisance surrénale", "Anorexie mentale")))
C(Carte("hypot-v-centrale", "243-05", "biologie", "Dosages dans l’hypothyroïdie", "single", 6,
    "Hypothyroïdie d’origine hypophysaire : profil biologique ?",
    ["T4L basse, TSH inadaptée"],
    ["Rétrocontrôle", "Antéhypophyse", "Piège de la TSH"],
    "Centrale",
    "Hypothyroïdie périphérique : TSH élevée (premier dosage), T4L basse si avérée, normale si fruste. Hypothyroïdie centrale : T4L basse avec TSH normale ou basse, inadaptée : la TSH seule est alors trompeuse, doser la T4L si atteinte hypophysaire connue ou suspectée.",
    CEEDMM, saisie=unique("+T4L basse, TSH inadaptée", "T4L basse et TSH élevée", "T3 basse isolée", "T4L élevée et TSH effondrée")))
C(Carte("hypot-v-postpartum", "243-09", "etiologies", "Causes d’hypothyroïdie", "single", 6,
    "Hypothyroïdie transitoire quelques mois après un accouchement ?",
    ["Thyroïdite du post-partum"],
    ["Grossesse", "Lymphocytaire", "Anti-TPO"],
    "Auto-immun",
    "Causes : thyroïdite de Hashimoto (goitre ferme, anti-TPO), atrophie thyroïdienne, thyroïdite du post-partum (auto-immune, souvent biphasique, transitoire), thyroïdite de De Quervain (douloureuse), iatrogènes (amiodarone, lithium, iode, immunothérapie, chirurgie, iode 131), carence iodée.",
    CEEDMM, saisie=unique("+Thyroïdite du post-partum", "Maladie de Basedow", "Syndrome de Sheehan", "Thyroïdite de De Quervain")))
C(Carte("hypot-v-def", "243-01", "maladies", "Définition de l’hypothyroïdie", "truefalse", 6,
    "Définitions biologiques de l’hypothyroïdie : vrai ou faux ?",
    ["Fruste, avérée, centrale"],
    ["Hypophyse", "Glande", "Rétrocontrôle"],
    "TSH et T4L",
    "Hypothyroïdie avérée : TSH élevée, T4L basse. Fruste (infraclinique) : TSH élevée, T4L normale. Centrale : T4L basse avec TSH normale ou basse (inadaptée).",
    SFE, saisie=vrai_faux("V Une TSH haute avec T4L normale définit la forme fruste | Une TSH haute avec T4L basse définit la forme fruste",
                          "V Une T4L basse sans TSH élevée évoque une cause centrale | Une T4L basse sans TSH élevée évoque une cause périphérique",
                          "F La TSH est normale dans l’hypothyroïdie périphérique | La TSH est élevée dans l’hypothyroïdie périphérique")))
C(Carte("hypot-w-levo-prise", "243-10", "medicaments", "Lévothyroxine", "single", 6,
    "Lévothyroxine : modalité de prise optimale ?",
    ["Le matin à jeun"],
    ["Absorption", "Petit-déjeuner", "Horaire"],
    "Avant le repas",
    "La lévothyroxine se prend le matin à jeun, 30 minutes avant le petit-déjeuner, à distance du fer, du calcium et des IPP ; dose d’entretien ≈ 1,6 µg/kg/j, TSH contrôlée à 6-8 semaines.",
    CEEDMM, saisie=unique("+Le matin à jeun", "Le soir au coucher", "Pendant le repas", "Avec le calcium et le fer du midi")))
C(Carte("hypot-w-age-angor", "243-11", "complications", "Hypothyroïdie du coronarien", "single", 6,
    "Coronarien hypothyroïdien : risque d’une dose initiale trop forte de lévothyroxine ?",
    ["Infarctus du myocarde"],
    ["Myocarde", "Tachycardie", "Consommation en oxygène"],
    "Ischémie",
    "Chez le coronarien ou le sujet âgé, débuter par 12,5 à 25 µg/j avec augmentation lente : une dose initiale forte peut déclencher un angor, un infarctus ou un trouble du rythme.",
    CEEDMM, saisie=unique("+Infarctus du myocarde", "Hypoglycémie", "Hyperkaliémie", "Insuffisance surrénale lente")))
C(Carte("hypot-w-clin-myx", "243-04", "signes", "Signes d’hypothyroïdie", "single", 6,
    "Visage bouffi, paupières infiltrées, peau cireuse, voix rauque : signe de ?",
    ["Myxœdème"],
    ["Infiltration", "Mucopolysaccharides", "Téguments"],
    "Infiltration cutanéomuqueuse",
    "Le myxœdème (infiltration cutanéomuqueuse) donne visage bouffi, paupières infiltrées, macroglossie, voix rauque, syndrome du canal carpien. S’y ajoute l’hypométabolisme : frilosité, bradycardie, constipation.",
    CEEDMM, saisie=unique("+Myxœdème", "Syndrome de Cushing", "Acromégalie", "Exophtalmie")))
C(Carte("hypot-w-dos-amio", "243-05", "biologie", "Dosages hormonaux", "single", 6,
    "Patient sous amiodarone : TSH à 12 mUI/L, T4L basse. Diagnostic ?",
    ["Hypothyroïdie iatrogène"],
    ["Iode", "Antiarythmique", "Surcharge"],
    "Effet Wolff-Chaikoff",
    "L’amiodarone, riche en iode, peut induire une hypothyroïdie (effet Wolff-Chaikoff) ou une hyperthyroïdie ; surveillance de la TSH avant puis tous les 6 mois.",
    CEEDMM, saisie=unique("+Hypothyroïdie iatrogène", "Hyperthyroïdie", "Insuffisance hypophysaire", "Syndrome de basse T3 du malade")))
C(Carte("hypot-w-etio-quervain", "243-09", "etiologies", "Causes d’hypothyroïdie", "single", 6,
    "Douleur cervicale fébrile, hyperthyroïdie puis hypothyroïdie transitoire : cause ?",
    ["Thyroïdite de De Quervain"],
    ["Virus", "VS", "Douleur"],
    "Thyroïdite subaiguë",
    "La thyroïdite subaiguë de De Quervain, post-virale, donne une douleur cervicale fébrile, un syndrome inflammatoire, une phase de thyrotoxicose puis une hypothyroïdie transitoire.",
    CEEDMM, saisie=unique("+Thyroïdite de De Quervain", "Hashimoto", "Basedow", "Thyroïdite du post-partum")))
C(Carte("hypot-w-def-fruste", "243-01", "biologie", "Définition de l’hypothyroïdie", "single", 6,
    "TSH à 7 mUI/L et T4L normale : diagnostic ?",
    ["Hypothyroïdie fruste"],
    ["Infraclinique", "Contrôle", "T4L normale"],
    "Forme biologique",
    "Hypothyroïdie fruste : TSH élevée, T4L normale (à contrôler à 4-12 semaines) ; avérée : TSH élevée, T4L basse ; centrale : T4L basse avec TSH normale ou basse.",
    SFE, saisie=unique("+Hypothyroïdie fruste", "Hypothyroïdie avérée", "Hypothyroïdie centrale", "Hyperthyroïdie")))
C(Carte("hypot-w-bio-cpk", "243-06", "biologie", "Signes biologiques non spécifiques", "single", 6,
    "Hypothyroïdie avérée : anomalie biologique non spécifique fréquente ?",
    ["Hypercholestérolémie"],
    ["Lipides", "LDL", "Catabolisme"],
    "Lipides",
    "Anomalies non spécifiques de l’hypothyroïdie : hypercholestérolémie, élévation des CPK, anémie (souvent macrocytaire), hyponatrémie.",
    CEEDMM, saisie=unique("+Hypercholestérolémie", "Hypokaliémie", "Polyglobulie", "Hypercalcémie avec PTH effondrée")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("hypot-y-do1", "243-05", "biologie", "Profils hormonaux", "match", 4,
    "Associez le profil biologique au diagnostic.",
    ["TSH haute, T4L basse : hypothyroïdie primaire", "TSH haute, T4L normale : hypothyroïdie fruste", "TSH normale ou basse, T4L basse : origine centrale"],
    ["Hypophyse", "Infraclinique", "Périphérique"],
    "Interprétation",
    "Hypothyroïdie primaire : TSH élevée et T4L basse ; fruste (infraclinique) : TSH élevée, T4L normale ; centrale (hypothalamo-hypophysaire) : T4L basse avec TSH basse, normale ou peu élevée, donc inadaptée.",
    CEEDMM, saisie=appariement(("TSH haute, T4L basse", "Hypothyroïdie primaire avérée"), ("TSH haute, T4L normale", "Hypothyroïdie fruste"), ("T4L basse, TSH normale", "Hypothyroïdie centrale"))))
C(Carte("hypot-y-do2", "243-05", "biologie", "Origine hypophysaire", "single", 5,
    "Atteinte hypophysaire connue, suspicion d’hypothyroïdie : dosage à demander ?",
    ["T4L"],
    ["Centrale", "Inadaptée", "Hypophyse"],
    "Exception",
    "En première intention on dose la TSH seule ; en cas d’atteinte hypothalamo-hypophysaire connue ou suspectée, la TSH peut être normale : il faut doser d’emblée la T4L (avec la TSH).",
    CEEDMM, saisie=unique("+T4L", "TSH isolée", "Anticorps anti-TPO", "Thyroglobuline sérique")))
C(Carte("hypot-y-do3", "243-05", "etiologies", "Recherche de la cause", "single", 4,
    "TSH élevée confirmée : dosage pour rechercher une thyroïdite de Hashimoto ?",
    ["Anticorps anti-TPO"],
    ["Auto-immunité", "Peroxydase", "Cause"],
    "Étiologie",
    "Une fois l’hypothyroïdie primaire confirmée, les anticorps anti-thyroperoxydase (anti-TPO) orientent vers une thyroïdite auto-immune (Hashimoto), première cause en France.",
    SFE, saisie=unique("+Anticorps anti-TPO", "Anticorps anti-récepteur de la TSH", "Calcitonine sérique", "Thyroglobuline")))
C(Carte("hypot-y-do4", "243-05", "mecanismes", "Iode et thyroïde", "truefalse", 5,
    "Surcharge iodée (amiodarone, produit de contraste) et fonction thyroïdienne : vrai ou faux ?",
    ["Vrai"],
    ["Wolff-Chaikoff", "Iode", "Blocage"],
    "Mécanisme",
    "Une surcharge iodée peut bloquer l’organification de l’iode (effet Wolff-Chaikoff) et provoquer une hypothyroïdie, surtout sur thyroïdite sous-jacente ; l’amiodarone, riche en iode, peut aussi donner une hyperthyroïdie.",
    ETA, saisie=vrai_faux("V L’amiodarone est riche en iode | L’amiodarone est pauvre en iode",
                          "V L’excès d’iode peut bloquer la synthèse hormonale | L’excès d’iode accélère la synthèse hormonale",
                          "V L’amiodarone peut donner une hypothyroïdie | L’amiodarone protège de l’hypothyroïdie")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("hypot-z-cl1", "243-04", "signes", "Syndrome d’hypométabolisme", "sort", 5,
    "Hypothyroïdie : signe d’hypométabolisme ou cutanéophanérien ?",
    ["Hypométabolisme : frilosité, constipation, bradycardie ; cutané : peau sèche, chute des cheveux"],
    ["Ralenti", "Téguments", "Phanères"],
    "Sémiologie",
    "Syndrome d’hypométabolisme : asthénie, frilosité, constipation, bradycardie, prise de poids, ralentissement psychomoteur. Atteinte cutanéophanérienne : peau sèche, pâle, cireuse, chute des cheveux, ongles cassants ; myxœdème (visage bouffi, voix rauque, syndrome du canal carpien).",
    CEEDMM, saisie=tri("Hypométabolisme", "Atteinte cutanéophanérienne",
                       a=("Frilosité", "Constipation", "Bradycardie", "Ralentissement psychomoteur"),
                       b=("Peau sèche", "Chute des cheveux", "Ongles cassants"))))
C(Carte("hypot-z-cl2", "243-04", "signes", "Myxœdème", "multi", 5,
    "Signes de myxœdème dans l’hypothyroïdie ?",
    ["Visage bouffi", "Voix rauque", "Syndrome du canal carpien"],
    ["Paupières", "Larynx", "Poignet"],
    "Infiltration",
    "L’infiltration myxœdémateuse donne un visage bouffi aux paupières infiltrées, une macroglossie, une voix rauque, un syndrome du canal carpien, une hypoacousie.",
    SFE, saisie=multiple("+Visage bouffi", "+Voix rauque", "+Syndrome du canal carpien", "Exophtalmie", "Tremblement fin des extrémités")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("hypot-s-age1", "243-11", "medicaments", "Paliers", "single", 5,
    "Coronarien hypothyroïdien : rythme d’augmentation de la lévothyroxine ?",
    ["12,5 à 25 µg toutes les 2 à 4 semaines"],
    ["Progressif", "Angor", "ECG"],
    "Titration",
    "Chez le coronarien ou le sujet âgé : dose initiale faible (12,5-25 µg/j), paliers de 12,5 à 25 µg toutes les 2 à 4 semaines sous surveillance clinique et ECG, car la restauration de l’euthyroïdie augmente la consommation myocardique d’oxygène ; revascularisation coronaire avant substitution complète si besoin.",
    CEEDMM, saisie=unique("+12,5 à 25 µg toutes les 2 à 4 semaines", "100 µg d’emblée", "50 µg chaque jour", "Doublement de la dose chaque semaine jusqu’à la cible")))
C(Carte("hypot-s-age2", "243-11", "mecanismes", "Consommation d’oxygène", "single", 6,
    "Pourquoi la substitution thyroïdienne est-elle prudente chez le coronarien ?",
    ["Hausse de la consommation myocardique d’O₂"],
    ["Fréquence", "Contractilité", "Ischémie"],
    "Mécanisme",
    "Les hormones thyroïdiennes augmentent la fréquence et la contractilité cardiaques, donc la consommation myocardique d’oxygène : une substitution trop rapide peut déclencher un angor ou un infarctus.",
    CEEDMM, saisie=unique("+Hausse de la consommation myocardique d’O₂", "Risque d’hypokaliémie", "Risque d’hypoglycémie", "Effet antiagrégant plaquettaire majoré par l’aspirine")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("hypot-e-ipp1", "243-10", "medicaments", "Lévothyroxine : interactions", "single", 5,
    "Lévothyroxine : médicament diminuant son absorption ?",
    ["Inhibiteurs de la pompe à protons"],
    ["Acidité", "TSH", "Augmentation"],
    "Interaction",
    "Lévothyroxine le matin à jeun, 30 minutes avant le petit-déjeuner ; absorption diminuée par les IPP, le fer, le calcium, les résines ; contrôle de la TSH à 6-8 semaines puis annuellement une fois stabilisée.",
    SFE, saisie=unique("+Inhibiteurs de la pompe à protons", "Paracétamol", "Amoxicilline", "Metformine")))
C(Carte("hypot-e-suiv1", "243-10", "prises-en-charge", "TSH stabilisée", "single", 3,
    "Hypothyroïdie stabilisée sous lévothyroxine : rythme de contrôle de la TSH ?",
    ["Annuel"],
    ["Équilibre", "Surveillance", "Dose"],
    "Rythme",
    "Après chaque changement de dose : TSH à 6-8 semaines ; une fois stabilisée : contrôle annuel.",
    SFE, saisie=unique("+Annuel", "Hebdomadaire", "Mensuel", "Chaque décennie")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("hypot-b-cau1", "243-09", "etiologies", "Causes d’hypothyroïdie primaire", "multiple", 4,
    "Causes d’hypothyroïdie primaire ?",
    ["Thyroïdite de Hashimoto", "Iode radioactif", "Thyroïdectomie", "Carence iodée"],
    ["Périphérique", "TSH élevée"],
    "Causes",
    "Causes primaires : auto-immune (Hashimoto, première cause en France), iatrogène (thyroïdectomie, iode radioactif, amiodarone, lithium, immunothérapie), thyroïdite subaiguë (syndrome inflammatoire, phase hypothyroïdienne transitoire), post-partum, carence iodée (dans le monde), troubles de l’hormonosynthèse congénitaux. Causes centrales : atteinte hypothalamo-hypophysaire.",
    CEEDMM, saisie=multiple("+Thyroïdite de Hashimoto", "+Iode radioactif", "+Thyroïdectomie", "+Carence iodée", "Adénome toxique", "Maladie de Basedow non traitée")))
C(Carte("hypot-b-cau2", "243-09", "etiologies", "Hypothyroïdie dans le monde", "single", 4,
    "Hypothyroïdie : première cause mondiale ?",
    ["Carence iodée"],
    ["Goitre", "Alimentation"],
    "Cause",
    "Dans le monde, la carence iodée est la première cause d’hypothyroïdie ; en France, c’est la thyroïdite auto-immune de Hashimoto.",
    CEEDMM, saisie=unique("+Carence iodée", "Thyroïdite de Hashimoto", "Amiodarone", "Adénome hypophysaire")))
C(Carte("hypot-b-cau3", "243-09", "etiologies", "Thyroïdite subaiguë", "single", 5,
    "Hypothyroïdie après cervicalgie fébrile avec syndrome inflammatoire : cause ?",
    ["Thyroïdite subaiguë"],
    ["De Quervain", "Transitoire"],
    "Cause",
    "La thyroïdite subaiguë de De Quervain (douleur cervicale, fièvre, syndrome inflammatoire) passe par une thyrotoxicose puis une hypothyroïdie souvent transitoire.",
    SFE, saisie=unique("+Thyroïdite subaiguë", "Thyroïdite de Hashimoto", "Cancer anaplasique", "Maladie de Basedow")))
C(Carte("hypot-b-bio2", "243-06", "biologie", "Prolactine et hypothyroïdie", "single", 5,
    "Hypothyroïdie primaire : pourquoi une hyperprolactinémie modérée ?",
    ["La TRH stimule la prolactine"],
    ["Hypothalamus", "Lactotropes"],
    "Mécanisme",
    "Dans l’hypothyroïdie primaire, l’excès de TRH stimule les cellules lactotropes : hyperprolactinémie modérée, réversible sous lévothyroxine.",
    CEEDMM, saisie=unique("+La TRH stimule la prolactine", "Adénome à prolactine associé", "Baisse de la dopamine par la T4", "Insuffisance rénale fréquente")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("hypot-n-def1", "243-01", "maladies", "Formes d’hypothyroïdie", "match", 5,
    "Hypothyroïdie : associer bilan et forme",
    ["Associer"],
    ["TSH", "T4"],
    "Formes",
    "Hypothyroïdie : insuffisance de sécrétion des hormones thyroïdiennes ; périphérique (la plus fréquente) : TSH élevée ; infraclinique : TSH élevée, T4L normale, à contrôler à 4-12 semaines ; centrale (hypophysaire ou hypothalamique) : T4L basse, TSH normale ou basse.",
    CEEDMM, saisie=appariement(("TSH haute, T4L basse", "Périphérique"), ("TSH haute, T4L normale", "Infraclinique"), ("TSH normale, T4L basse", "Centrale"))))
C(Carte("hypot-n-def2", "243-01", "biologie", "Hypothyroïdie infraclinique", "single", 5,
    "TSH élevée isolée : contrôle quand ?",
    ["4 à 12 semaines"],
    ["T4L", "Confirmation"],
    "Délai",
    "Une TSH élevée avec T4L normale se contrôle à 4-12 semaines avec anticorps anti-TPO avant de conclure à une hypothyroïdie infraclinique.",
    SFE, saisie=unique("+4 à 12 semaines", "48 heures", "2 ans", "1 an")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("hypot-o-fdr1", "243-08", "etiologies", "Hypothyroïdie : facteurs de risque", "multiple", 4,
    "Hypothyroïdie : facteurs de risque ?",
    ["Sexe féminin", "Maladie auto-immune personnelle", "Inhibiteurs de points de contrôle", "Inhibiteurs de tyrosine kinase"],
    ["Iatrogène", "Terrain"],
    "Facteurs",
    "Facteurs de risque : sexe féminin, âge, antécédents familiaux ou personnels de maladie auto-immune, post-partum, irradiation cervicale, chirurgie thyroïdienne, médicaments (amiodarone, lithium, interféron, inhibiteurs de points de contrôle immunitaire, inhibiteurs de tyrosine kinase). Pas de dépistage systématique en population générale.",
    CEEDMM, saisie=multiple("+Sexe féminin", "+Maladie auto-immune personnelle", "+Inhibiteurs de points de contrôle", "+Inhibiteurs de tyrosine kinase", "Tabagisme actif", "Hypertension artérielle")))
C(Carte("hypot-o-fdr2", "243-08", "sante-publique", "Dépistage de l’hypothyroïdie", "unique", 3,
    "Dépistage de l’hypothyroïdie en population générale ?",
    ["Non recommandé"],
    ["TSH", "Ciblé"],
    "Dépistage",
    "Pas de dépistage systématique en population générale : TSH ciblée chez les personnes à risque (femme après 60 ans avec symptômes, antécédents auto-immuns, post-partum, médicaments à risque, irradiation cervicale).",
    SFE, saisie=unique("+Non recommandé", "TSH annuelle chez chaque adulte", "TSH à chaque grossesse", "Échographie thyroïdienne à 50 ans")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("hypot-l-cpl1", "243-07", "complications", "Complications de l’hypothyroïdie", "multiple", 3,
    "Hypothyroïdie : complications non cardiaques et cardiaques ?",
    ["Canal carpien", "Apnées du sommeil", "Athérome coronarien"],
    ["Thyroïde", "Myxœdème"],
    "Complications",
    "Complications : coronaropathie (athérome favorisé par l’hypercholestérolémie), insuffisance cardiaque, épanchements, canal carpien, apnées du sommeil, myopathie ; coma myxœdémateux (chez le sujet âgé après une infection, le froid ou des sédatifs : hypothermie, troubles de conscience) ; pendant la grossesse, troubles du neurodéveloppement fœtal si non traitée.",
    CEEDMM, saisie=multiple("+Canal carpien", "+Apnées du sommeil", "+Athérome coronarien", "Ostéoporose précoce", "Fibrillation atriale")))
C(Carte("hypot-l-cpl2", "243-07", "complications", "Coma myxœdémateux", "truefalse", 4,
    "Coma myxœdémateux : vrai ou faux ?",
    ["Évaluer"],
    ["Thyroïde", "Urgence"],
    "Coma",
    "Le coma myxœdémateux survient surtout chez le sujet âgé, après une infection, une exposition au froid ou des sédatifs : troubles de conscience, hypothermie, bradycardie, hypoventilation, hyponatrémie. Urgence vitale.",
    SFE, saisie=vrai_faux("V Hypothermie | Hyperthermie", "V Sujet âgé après une infection | Adulte jeune après un effort", "V Bradycardie | Tachycardie")))
C(Carte("hypot-l-has1", "243-03", "mecanismes", "Thyroïdite de Hashimoto", "truefalse", 3,
    "Thyroïdite de Hashimoto : vrai ou faux ?",
    ["Évaluer"],
    ["Auto-immunité", "Anti-TPO"],
    "Physiopathologie",
    "Terrain auto-immun (diabète de type 1, vitiligo, Biermer) ; infiltration lymphocytaire et destruction des thyréocytes (cytotoxicité, apoptose) ; anticorps anti-TPO ; goitre ferme, échographie hypoéchogène hétérogène. Évolution vers l’hypothyroïdie définitive.",
    CEEDMM, saisie=vrai_faux("V Échographie hypoéchogène hétérogène | Échographie hyperéchogène homogène", "V Hypothyroïdie définitive | Guérison spontanée habituelle", "V Associée au diabète de type 1 | Associée au diabète de type 2")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("hypot-a-epi1", "243-02", "sante-publique", "Hypothyroïdie : prévalence", "truefalse", 2,
    "Hypothyroïdie : terrain et fréquence, vrai ou faux ?",
    ["Évaluer"],
    ["Femme", "Âge"],
    "Épidémiologie",
    "L’hypothyroïdie est fréquente, avec un sex-ratio d’environ 1 homme pour 5 à 10 femmes, davantage après 60 ans. La lévothyroxine fait partie des médicaments les plus prescrits en France.",
    SFE, saisie=vrai_faux("V Prédominance féminine | Prédominance masculine", "V Plus fréquente après 60 ans | Plus fréquente avant 20 ans", "V Lévothyroxine très prescrite | Lévothyroxine rarement prescrite")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("hypot-q2-cor1", "243-11", "medicaments", "Lévothyroxine chez le coronarien", "truefalse", 3,
    "Hypothyroïdie du sujet âgé ou coronarien : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Thyroïde", "Cœur"],
    "Coronarien",
    "La restauration de l’euthyroïdie augmente la consommation myocardique d’oxygène : une substitution trop rapide peut déclencher un angor. Débuter à faible dose (12,5-25 µg/j) et augmenter lentement, éventuellement sous couvert d’un bêtabloquant ; revascularisation coronaire avant substitution complète si besoin. Cible de TSH plus haute tolérée chez le très âgé.",
    CEEDMM, saisie=vrai_faux("V Faible dose initiale | Pleine dose d’emblée", "V TSH un peu haute tolérée chez le très âgé | TSH basse visée chez le très âgé", "V Bêtabloquant possible | Bêtabloquant contre-indiqué")))

# --- couverture 2026-12 (vague 29) ---

# --- couverture 2026-12 (vague 31) ---
C(Carte("hypot-y2-fdr1", "243-08", "sante-publique", "Facteurs de risque d’hypothyroïdie", "multiple", 2,
    "Hypothyroïdie : terrains justifiant une TSH ?",
    ["Traitement par lithium", "Antécédent de thyroïdectomie", "Diabète de type 1"],
    ["Thyroïde", "Dépistage"],
    "Ciblage",
    "Pas de dépistage systématique en population générale ; TSH ciblée : femme après 60 ans avec symptômes, antécédents auto-immuns personnels ou familiaux, antécédent de thyroïdectomie ou d’irathérapie, irradiation cervicale, traitements (amiodarone, lithium, interféron), post-partum.",
    CEEDMM, saisie=multiple("+Traitement par lithium", "+Antécédent de thyroïdectomie", "+Diabète de type 1", "Hypertension isolée", "Myopie")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("hypot-b3-cor1", "243-11", "prises-en-charge", "Hypothyroïdie du coronarien", "truefalse", 2,
    "Substitution thyroïdienne du coronarien : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Coronarien", "Lévothyroxine"],
    "Prudence",
    "Hypothyroïdie du coronarien : la restauration de l’euthyroïdie augmente la consommation myocardique d’oxygène ; une substitution trop rapide peut déclencher un angor ou aggraver une ischémie ; débuter à 12,5-25 µg/j, augmenter lentement, éventuellement sous couvert d’un bêtabloquant ; revascularisation coronaire avant substitution complète si besoin ; éviter le surdosage.",
    SFE, saisie=vrai_faux("V Bêtabloquant associé possible | Bêtabloquant contre-indiqué", "V Revasculariser avant si besoin | Revasculariser après euthyroïdie", "V Éviter le surdosage | TSH basse recherchée")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("hypot-d3-bio1", "243-06", "biologie", "Hypothyroïdie : biologie non spécifique", "multiple", 2,
    "Hypothyroïdie avérée : anomalies biologiques non spécifiques ?",
    ["Hypercholestérolémie", "Élévation des CPK", "Hyponatrémie"],
    ["Thyroïde", "Biologie"],
    "Anomalies",
    "Anomalies biologiques non spécifiques de l’hypothyroïdie : hypercholestérolémie (LDL), anémie (normo- ou macrocytaire), hyponatrémie de dilution, élévation des CPK (myopathie), hyperprolactinémie modérée (TRH stimulant la prolactine), élévation des transaminases ; spécifique : TSH élevée, T4 libre basse (hypothyroïdie primaire).",
    CEEDMM, saisie=multiple("+Hypercholestérolémie", "+Élévation des CPK", "+Hyponatrémie", "Hypercalcémie", "Hyperkaliémie")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("hypot-h3-bio1", "243-06", "biologie", "Hypothyroïdie : biologie non spécifique", "multiple", 3,
    "Hypothyroïdie : anomalies biologiques non spécifiques ?",
    ["Hyperprolactinémie modérée", "Élévation des CPK", "Hypercholestérolémie"],
    ["Thyroïde", "Biologie"],
    "Biologie",
    "Hypothyroïdie : anémie souvent normo- ou macrocytaire (parfois Biermer associé), hypercholestérolémie, hyponatrémie, élévation des CPK (atteinte musculaire), hyperprolactinémie modérée (l’excès de TRH stimule les cellules lactotropes) ; anticorps anti-TPO dans la thyroïdite de Hashimoto.",
    CEEDMM, saisie=multiple("+Hyperprolactinémie modérée", "+Élévation des CPK", "+Hypercholestérolémie", "Hypercalcémie", "Hypoglycémie profonde")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("hypot-k3-eti1", "243-09", "etiologies", "Hypothyroïdies : causes", "match", 3,
    "Associer chaque hypothyroïdie à son contexte",
    ["Appariement"],
    ["Thyroïde", "TSH"],
    "Étiologies",
    "Causes primaires : thyroïdite de Hashimoto (première cause en France), thyroïdite subaiguë de De Quervain (syndrome inflammatoire, douleur cervicale, après une phase de thyrotoxicose), thyroïdite du post-partum, iatrogène (iode radioactif, chirurgie, amiodarone, lithium), troubles de l’hormonosynthèse congénitaux ; causes centrales : atteinte hypothalamo-hypophysaire (TSH inadaptée).",
    CEEDMM, saisie=appariement(("Anticorps anti-TPO élevés", "Hashimoto"), ("Cervicalgie fébrile après une phase de thyrotoxicose", "Thyroïdite subaiguë"), ("Après traitement d’une maladie de Basedow", "Iode radioactif"), ("TSH normale avec T4 basse", "Origine centrale"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("hypot-n3-bio1", "243-06", "biologie", "Hypothyroïdie : biologie", "multiple", 2,
    "Hypothyroïdie : quelles anomalies du bilan courant ?",
    ["Hypercholestérolémie", "Hyponatrémie", "Élévation des CPK", "Hyperprolactinémie"],
    ["Thyroïde", "Bilan"],
    "Biologie",
    "Anomalies biologiques non spécifiques de l’hypothyroïdie : anémie souvent normo- ou macrocytaire (parfois Biermer associé), hypercholestérolémie, hyponatrémie, CPK élevées (atteinte musculaire, CPK élevées inexpliquées) ; hyperprolactinémie car l’excès de TRH stimule les cellules lactotropes ; dans l’hypothyroïdie primaire TSH élevée, T4 libre basse, anticorps anti-TPO dans la thyroïdite de Hashimoto.",
    CEEDMM, saisie=multiple("+Hypercholestérolémie", "+Hyponatrémie", "+Élévation des CPK", "+Hyperprolactinémie", "Hypercalcémie", "Hyperkaliémie")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("hypot-o3-tpo1", "243-06", "biologie", "Hypothyroïdie : anticorps et réversibilité", "truefalse", 2,
    "Hypothyroïdie : biologie spécifique, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Thyroïde", "TSH"],
    "Spécifique",
    "Dans l’hypothyroïdie primaire : TSH élevée (premier examen), T4 libre basse (ou normale si infraclinique) ; anticorps anti-TPO dans la thyroïdite de Hashimoto ; les anomalies non spécifiques (hypercholestérolémie, hyponatrémie, CPK élevées, anémie) sont réversibles sous lévothyroxine.",
    SFE, saisie=vrai_faux("V TSH en premier | T3 en premier", "V Anti-TPO dans Hashimoto | Anti-récepteur de TSH dans Hashimoto", "F Anomalies non spécifiques irréversibles | Anomalies réversibles sous traitement")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("hypot-s3-dv1", "243-10", "medicaments", "Lévothyroxine : demi-vie", "unique", 2,
    "Lévothyroxine : demi-vie ?",
    ["Environ 7 jours"],
    ["Thyroïde", "Pharmacologie"],
    "Demi-vie",
    "Hormonothérapie substitutive de l’hypothyroïdie : lévothyroxine en une prise le matin à jeun, 30 minutes avant le petit-déjeuner, débutée d’emblée à pleine dose chez le sujet jeune sans cardiopathie ; demi-vie de 7 jours, d’où un contrôle de la TSH 6 à 8 semaines après tout changement ; cible TSH < 2,5 mUI/L chez la femme enceinte.",
    CEEDMM, saisie=unique("+Environ 7 jours", "Environ 2 heures seulement", "1 jour", "Environ 3 mois")))
C(Carte("hypot-s3-wc1", "243-05", "mecanismes", "Surcharge iodée : hypothyroïdie", "unique", 2,
    "Hypothyroïdie après surcharge iodée : mécanisme ?",
    ["Effet Wolff-Chaikoff"],
    ["Iode", "Thyroïde"],
    "Mécanisme",
    "Dosages hormonaux : TSH en première intention, T4L si TSH anormale ou d’emblée si atteinte hypophysaire connue ou suspectée (TSH non fiable) ; anticorps anti-TPO orientant vers une thyroïdite auto-immune ; après surcharge iodée (amiodarone, produit de contraste), hypothyroïdie par effet Wolff-Chaikoff ou hyperthyroïdie (effet Jod-Basedow).",
    SFE, saisie=unique("+Effet Wolff-Chaikoff", "Effet Jod-Basedow", "Thyroïdite auto-immune", "Résistance aux hormones thyroïdiennes")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("hypot-t3-cen1", "243-09", "mecanismes", "Hypothyroïdie centrale", "unique", 2,
    "Hypothyroïdie centrale : mécanisme ?",
    ["Atteinte de l’hypophyse"],
    ["Thyroïde", "Hypophyse"],
    "Mécanisme",
    "Étiologies des hypothyroïdies : causes primaires (thyroïdite d’Hashimoto, première cause en France ; carence iodée, première cause mondiale ; iatrogènes : amiodarone, iode, lithium, chirurgie, iode radioactif ; troubles de l’hormonosynthèse congénitaux) ; hypothyroïdie centrale par atteinte hypothalamo-hypophysaire (TSH normale ou basse, T4L basse).",
    SFE, saisie=unique("+Atteinte de l’hypophyse", "Thyroïdite auto-immune d’Hashimoto évoluée", "Carence iodée sévère prolongée", "Surcharge iodée")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("hypot-ov1-levo", "243-10", "medicaments", "Hypothyroïdie : substitution", "unique", 3,
    "Hypothyroïdie primaire avérée : traitement substitutif de référence ?",
    ["Lévothyroxine"],
    ["T4", "TSH à 6 semaines"],
    "Substitution",
    "Hypothyroïdie : substitution par lévothyroxine (T4) en une prise le matin à jeun, à dose progressive chez le sujet âgé ou coronarien (début à 12,5-25 µg/j) ; adaptation sur la TSH 6 à 8 semaines après chaque changement de dose ; la liothyronine (T3) n’est pas utilisée en routine.",
    SFE, saisie=unique("+Lévothyroxine", "Liothyronine", "Iode", "Carbimazole")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-243-01", "243-01", "sante-publique", "Hypothyroïdie", "unique", 5,
    "Première cause d’hypothyroïdie en France ?",
    ["Thyroïdite auto-immune"],
    ["Anti-TPO", "Femme"],
    "Santé publique",
    "Hashimoto et formes atrophiques, puis iatrogène ; dans le monde : carence en iode.",
    ("SFE · Consensus sur l’hypothyroïdie fruste de l’adulte, 2019 ; HAS, hypothyroïdies frustes 2007", "https://www.sfendocrino.org"), saisie=unique("+Thyroïdite auto-immune", "Carence en iode", "Adénome hypophysaire", "Tuberculose")))
C(Carte("v70-243-02", "243-04", "signes", "Hypothyroïdie", "unique", 5,
    "Hypothyroïdie : que devient le réflexe achilléen ?",
    ["Décontraction lente"],
    ["Réflexogramme", "Ralentissement"],
    "Sémiologie",
    "La relaxation musculaire est ralentie : signe classique.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Décontraction lente", "Aboli en une heure", "Très vif", "Inversé")))
C(Carte("v70-243-03", "243-04", "biologie", "Hypothyroïdie", "unique", 5,
    "Hypothyroïdie : enzyme musculaire augmentée ?",
    ["CPK"],
    ["Myalgies, crampes", "Statine à risque"],
    "Biologie",
    "Myopathie hypothyroïdienne : CPK élevées, risque accru sous statine.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+CPK", "Lipase", "PAL", "Amylase")))
C(Carte("v70-243-04", "243-10", "medicaments", "Hypothyroïdie", "unique", 5,
    "Lévothyroxine : dose substitutive complète chez l’adulte sain ?",
    ["1,6 µg/kg/j"],
    ["Selon le poids", "Contrôle de la TSH à distance"],
    "Quantité",
    "1,6 µg/kg/j si T4L effondrée chez un sujet jeune sans coronaropathie.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+1,6 µg/kg/j", "0,1 µg/kg/j", "10 µg/kg/j", "50 µg/kg/j")))
C(Carte("v70-243-05", "243-10", "medicaments", "Hypothyroïdie", "unique", 5,
    "Lévothyroxine et calcium ou fer : intervalle conseillé ?",
    ["2 à 4 heures"],
    ["Absorption diminuée", "Prise séparée"],
    "Durée",
    "Fer, calcium, pansements gastriques diminuent l’absorption : espacer.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+2 à 4 heures", "Aucun", "5 minutes", "3 jours")))
C(Carte("v70-243-06", "243-11", "signes", "Hypothyroïdie", "unique", 5,
    "Coronarien sous lévothyroxine : symptôme à signaler aussitôt ?",
    ["Douleur thoracique"],
    ["Angor", "ECG"],
    "Sémiologie",
    "Expliquer au patient de consulter en cas d’angor ou palpitations.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Douleur thoracique", "Peau sèche", "Constipation", "Frilosité accrue")))
C(Carte("v70-243-07", "243-11", "medicaments", "Hypothyroïdie", "unique", 5,
    "Coma myxœdémateux : traitement en plus de la lévothyroxine IV ?",
    ["Hydrocortisone"],
    ["Insuffisance surrénale associée", "Réchauffement passif"],
    "Repère",
    "Hydrocortisone jusqu’à exclusion d’une insuffisance surrénale, ventilation, réchauffement lent.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Hydrocortisone", "Insuline", "Glucagon", "Antithyroïdien")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-243-08", "243-04", "signes", "Hypothyroïdie", "unique", 4,
    "Hypothyroïdie : quel trouble lipidique ?",
    ["LDL élevé"],
    ["TSH avant statine", "Réversible"],
    "Sémiologie",
    "Hypercholestérolémie : doser la TSH avant toute statine.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+LDL élevé", "HDL effondré", "Triglycérides nuls", "Chylomicrons")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-243-09", "243-04", "complications", "Hypothyroïdie", "unique", 5,
    "Hypothyroïdie profonde, hypothermie et coma : quel facteur déclenche souvent ce coma ?",
    ["Infection"],
    ["Hiver", "Sédatifs aussi"],
    "Risque",
    "Froid, sédatifs, AVC et arrêt du traitement également.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Infection", "Repas riche", "Effort bref", "Exposition solaire")))
C(Carte("v70-243-10", "243-10", "seuils", "Hypothyroïdie", "unique", 5,
    "Hypothyroïdienne substituée qui débute une grossesse : quelle adaptation de dose ?",
    ["Augmenter de 25 à 30 %"],
    ["Dès le test positif", "TSH chaque mois"],
    "Repère",
    "TSH visée < 2,5 mUI/L au premier trimestre.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Augmenter de 25 à 30 %", "Passer un jour sur deux", "Réduire de moitié", "Ne rien changer")))
C(Carte("v70-243-11", "243-11", "imagerie", "Hypothyroïdie", "unique", 5,
    "Coronarien âgé : quel examen avant de débuter la lévothyroxine ?",
    ["ECG"],
    ["Ischémie à dépister", "Puis chaque semaine au début"],
    "Exploration",
    "Augmenter par paliers et surveiller l’angor.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+ECG", "Scintigraphie thyroïdienne", "Radiographie du cou", "Scanner cérébral")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-243-12", "243-01", "mecanismes", "Hypothyroïdie", "unique", 7,
    "Dans l’hypothyroïdie, pourquoi la TSH monte-t-elle avant que la T4 baisse ?",
    ["Relation logarithmique"],
    ["Hypophyse très sensible", "Rétrocontrôle"],
    "Mécanisme",
    "Une T4 divisée par deux multiplie la TSH par près de cent.",
    ("SFE · Consensus sur l’hypothyroïdie fruste de l’adulte, 2019 ; HAS, hypothyroïdies frustes 2007", "https://www.sfendocrino.org"), saisie=unique("+Relation logarithmique", "Relation linéaire", "Stockage dans la graisse", "Rythme circadien")))
C(Carte("v70-243-13", "243-04", "signes", "Hypothyroïdie", "unique", 6,
    "Hypothyroïdie : quelle modification de la pilosité du visage ?",
    ["Queue du sourcil raréfiée"],
    ["Signe de Hertoghe", "Peau sèche"],
    "Sémiologie",
    "La dépilation touche aussi aisselles et pubis.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Queue du sourcil raréfiée", "Cheveux gras épais", "Pelade ronde", "Blanchiment brusque")))
C(Carte("v70-243-14", "243-04", "complications", "Hypothyroïdie", "unique", 7,
    "Hypothyroïdie profonde : quel épanchement peut-on trouver ?",
    ["Péricardique"],
    ["Bien toléré", "Bas voltage à l’ECG"],
    "Complication",
    "Il régresse sous hormone.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Péricardique", "Articulaire fébrile", "Sous-dural", "Purulent")))
C(Carte("v70-243-15", "243-05", "etiologies", "Hypothyroïdie", "unique", 7,
    "Quels anticorps anticancéreux exposent à une hypothyroïdie ?",
    ["Anti-PD-1"],
    ["Immunothérapie", "Thyroïdite initiale"],
    "Biologie",
    "TSH à chaque cure.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Anti-PD-1", "Anti-EGFR", "Anti-HER2", "Anti-VEGF")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-243-16", "243-01", "signes", "Hypothyroïdie", "unique", 6,
    "Hypothyroïdie : quelle infiltration de la peau est typique ?",
    ["Myxœdème"],
    ["Visage bouffi, paupières gonflées", "Ne prend pas le godet"],
    "Sémiologie",
    "Macroglossie et voix rauque relèvent du même mécanisme.",
    ("SFE · Consensus sur l’hypothyroïdie fruste de l’adulte, 2019 ; HAS, hypothyroïdies frustes 2007", "https://www.sfendocrino.org"), saisie=unique("+Myxœdème", "Lipodystrophie", "Xanthome", "Vitiligo")))
C(Carte("v70-243-17", "243-05", "biologie", "Hypothyroïdie", "unique", 7,
    "Hypothyroïdie profonde : quelle anomalie du cholestérol ?",
    ["LDL élevé"],
    ["Récepteurs hépatiques moins nombreux", "Régresse sous traitement"],
    "Biologie",
    "TSH avant toute statine.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+LDL élevé", "HDL effondré", "Triglycérides nuls", "LDL bas")))
C(Carte("v70-243-18", "243-10", "medicaments", "Hypothyroïdie", "unique", 7,
    "Lévothyroxine : comprimé oublié la veille, que faire ?",
    ["Le prendre avec celui du jour"],
    ["Demi-vie d’une semaine", "Cœur sain"],
    "Traitement",
    "Double prise possible une fois si le cœur est sain (ATA) ; après plusieurs oublis, appeler le médecin (notice).",
    ("American Thyroid Association · Thyroid Hormone Treatment ; notice du Lévothyrox (ANSM)", "https://www.thyroid.org/patient-thyroid-information/thyroid-hormone-treatment/"), saisie=unique("+Le prendre avec celui du jour", "Arrêter une semaine", "Doser la TSH en urgence", "Diviser la dose")))
C(Carte("v70-243-19", "243-11", "seuils", "Hypothyroïdie", "unique", 7,
    "Hypothyroïdie du sujet de plus de 80 ans : quelle TSH tolérer ?",
    ["Jusqu’à 10 mUI/L"],
    ["Surtraitement : fibrillation, fractures", "TSH plus haute avec l’âge"],
    "Seuil",
    "Traiter une forme fruste rarement à cet âge.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Jusqu’à 10 mUI/L", "Moins de 0,1 mUI/L", "Moins de 1 mUI/L", "Jusqu’à 100 mUI/L")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-243-20", "243-05", "biologie", "Hypothyroïdie", "unique", 7,
    "Hypothyroïdie périphérique : que devient la TSH ?",
    ["Elle augmente"],
    ["Levée du rétrocontrôle", "T4 libre basse"],
    "Biologie",
    "Premier marqueur modifié.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Elle augmente", "Elle diminue", "Elle reste basse", "Elle disparaît")))
C(Carte("v70-243-21", "243-05", "biologie", "Hypothyroïdie", "unique", 7,
    "TSH à 7, T4 libre normale : que faire avant de traiter ?",
    ["Recontrôler à distance"],
    ["Hypothyroïdie fruste", "Six semaines à trois mois"],
    "Biologie",
    "HAS 2023.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Recontrôler à distance", "Traiter à vie", "Scintigraphie", "Thyroïdectomie")))
C(Carte("v70-243-22", "243-09", "etiologies", "Hypothyroïdie", "unique", 7,
    "Hypothyroïdie auto-immune sans goitre : quel nom ?",
    ["Thyroïdite atrophique"],
    ["Après la ménopause", "Anti-TPO moins élevés"],
    "Étiologie",
    "Anciennement myxœdème primaire.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Thyroïdite atrophique", "Maladie de Basedow", "Thyroïdite silencieuse", "Thyroïdite de Riedel")))
C(Carte("v70-243-23", "243-09", "etiologies", "Hypothyroïdie", "unique", 7,
    "Hypothyroïdie du nouveau-né : quelle cause la plus fréquente ?",
    ["Dysgénésie thyroïdienne"],
    ["Athyréose ou ectopie", "Dépistage à J3"],
    "Étiologie",
    "Scintigraphie et échographie.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Dysgénésie thyroïdienne", "Carence en iode", "Hashimoto", "Anticorps maternels")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-243-24", "243-03", "biologie", "Hypothyroïdie", "unique", 7,
    "Hashimoto : quel cancer rare de la thyroïde redouter ?",
    ["Lymphome"],
    ["Goitre qui grossit vite", "Femme âgée"],
    "Biologie",
    "Biopsie.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Lymphome", "Médullaire", "Anaplasique", "Papillaire diffus")))
C(Carte("v71-243-01", "243-10", "medicaments", "Ajuster la dose", "unique", 5,
    "TSH à 9 mUI/L, dose de lévothyroxine augmentée : quand la redoser ?",
    ["Après 6 à 8 semaines"],
    ["Demi-vie longue", "Équilibre hormonal"],
    "Délai",
    "Plus tôt, la TSH n’a pas eu le temps de s’équilibrer et conduit à des ajustements inutiles.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Après 6 à 8 semaines", "Après 3 jours", "Après 2 semaines", "Après 12 mois")))
C(Carte("v71-243-02", "243-10", "medicaments", "Moment de prise", "unique", 3,
    "Lévothyroxine avalée avec le café et les tartines : quel conseil donner ?",
    ["Le matin à jeun"],
    ["30 minutes avant", "Absorption variable"],
    "Conseil",
    "Les aliments, le café et le calcium diminuent l’absorption. La régularité compte autant que l’heure.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Le matin à jeun", "Au milieu du repas", "Au goûter", "Avec un laitage")))
C(Carte("v71-243-03", "243-10", "medicaments", "Interaction gastrique", "unique", 6,
    "TSH qui remonte à dose constante : quel traitement gastrique récent soupçonner ?",
    ["Inhibiteur de la pompe à protons"],
    ["Acidité nécessaire", "Dissolution du comprimé"],
    "Traitement",
    "L’acidité aide à dissoudre le comprimé. Fer, calcium et cholestyramine gênent aussi.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Inhibiteur de la pompe à protons", "Métoclopramide", "Lactulose", "Siméthicone")))
C(Carte("v71-243-04", "243-10", "prises-en-charge", "Suivi au long cours", "unique", 3,
    "TSH normale depuis deux ans sous traitement stable : quel rythme de dosage ?",
    ["Annuel"],
    ["Dose stable", "Grossesse à part"],
    "Rythme",
    "On anticipe le dosage si le poids change, en cas de grossesse ou de nouveau médicament.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Annuel", "Mensuel", "Trimestriel", "Quinquennal")))
C(Carte("v71-243-05", "243-10", "medicaments", "Demi-vie", "unique", 6,
    "Une seule prise quotidienne de lévothyroxine suffit : quelle demi-vie l’explique ?",
    ["Environ 7 jours"],
    ["T4", "Liaison aux protéines"],
    "Durée",
    "La T4 circule liée à la TBG. La T3, elle, disparaît en un jour environ.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Environ 7 jours", "Environ 7 heures", "Environ 24 heures", "Environ 2 mois")))
C(Carte("v71-243-06", "243-10", "medicaments", "Traitement substitutif", "unique", 2,
    "Thyroïdectomie totale : quelle hormone prescrire à vie ?",
    ["Lévothyroxine"],
    ["T4 de synthèse", "TSH"],
    "Hormone",
    "Elle est transformée en T3 dans les tissus. La T3 seule a une demi-vie trop courte.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Lévothyroxine", "Liothyronine", "Hydrocortisone", "Calcitonine")))
C(Carte("v71-243-07", "243-10", "medicaments", "Dose après thyroïdectomie", "unique", 6,
    "Homme de 70 kg sans thyroïde : quelle dose quotidienne de lévothyroxine ?",
    ["Environ 112 µg"],
    ["1,6 µg/kg", "Adulte sans cardiopathie"],
    "Dose",
    "70 × 1,6 = 112. Chez le sujet âgé ou coronarien, on commence à 12,5 ou 25 µg.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Environ 112 µg", "Environ 12 µg", "Environ 50 µg", "Environ 250 µg")))
C(Carte("v71-243-08", "243-10", "medicaments", "Grossesse", "unique", 6,
    "Test de grossesse positif sous lévothyroxine : que faire de la dose ?",
    ["L’augmenter d’environ 30 %"],
    ["Sans attendre la TSH", "Besoins accrus"],
    "Adaptation",
    "L’embryon dépend de la T4 maternelle au premier trimestre. On dose ensuite la TSH chaque mois.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+L’augmenter d’environ 30 %", "La diminuer de moitié", "La laisser jusqu’au terme", "L’arrêter au premier trimestre")))
C(Carte("v71-243-09", "243-10", "medicaments", "Dose chez le cardiaque", "unique", 5,
    "Comment débuter la lévothyroxine chez un coronarien âgé ?",
    ["Faible dose progressive"],
    ["12,5 à 25 µg", "ECG"],
    "Manière",
    "Une dose trop forte peut déclencher un infarctus.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Faible dose progressive", "Pleine dose d’emblée", "Dose hebdomadaire", "Dose injectable")))
C(Carte("v71-243-10", "243-10", "medicaments", "Fer et thyroïde", "unique", 4,
    "Pourquoi séparer la lévothyroxine des comprimés de fer ?",
    ["Absorption réduite"],
    ["Calcium, café aussi", "2 à 4 heures"],
    "Raison",
    "Une TSH qui remonte sans raison : penser à ce mélange.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Absorption réduite", "Douleur gastrique", "Allergie croisée", "Goût amer")))
C(Carte("v71-243-11", "243-10", "medicaments", "Demi-vie de la thyroxine", "unique", 6,
    "Pourquoi un oubli de lévothyroxine ne se ressent-il pas le jour même ?",
    ["7 jours"],
    ["Oubli peu grave", "TSH à six semaines"],
    "Durée",
    "D’où l’attente de six à huit semaines avant de redoser.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+7 jours", "2 heures", "12 heures", "3 mois")))
C(Carte("v71-243-12", "243-10", "medicaments", "Prise à jeun", "unique", 3,
    "À quel moment prend-on la lévothyroxine ?",
    ["À jeun"],
    ["Trente minutes avant", "Le matin"],
    "Moment",
    "Toujours de la même façon, pour garder un taux stable.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+À jeun", "Au milieu du repas", "Après le café", "Avec le lait")))
C(Carte("v71-243-13", "243-10", "mecanismes", "Café et comprimé", "unique", 4,
    "Que provoque un café pris avec la lévothyroxine ?",
    ["Absorption réduite"],
    ["À jeun, 30 minutes avant", "Même effet du calcium"],
    "Effet",
    "La TSH remonte sans que la dose ait changé.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Absorption réduite", "Surdosage", "Allergie", "Élimination accélérée")))
C(Carte("v71-243-14", "243-10", "medicaments", "Cœur fragile à substituer", "unique", 5,
    "Hypothyroïdie du coronarien : quelle règle de dose évite un angor ?",
    ["Faible dose progressive"],
    ["12,5 à 25 µg par jour", "ECG de contrôle"],
    "Règle",
    "L’hormone augmente la consommation d’oxygène du myocarde.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Faible dose progressive", "Pleine dose d’emblée", "Dose de charge", "Dose unique hebdomadaire")))
C(Carte("v71-243-15", "243-09", "etiologies", "Une glande mal formée", "unique", 2,
    "Dépistage du talon positif : quelle anomalie explique la plupart des hypothyroïdies ?",
    ["Dysgénésie thyroïdienne"],
    ["Glande ectopique ou absente", "Scintigraphie"],
    "Cause",
    "La glande est absente, petite ou mal placée.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Dysgénésie thyroïdienne", "Carence maternelle en iode", "Anticorps bloquants", "Panhypopituitarisme")))
C(Carte("v71-243-16", "243-09", "maladies", "La commande est en panne", "unique", 2,
    "T4 basse et TSH normale : où siège la panne ?",
    ["Atteinte hypothalamo-hypophysaire"],
    ["IRM", "Axe corticotrope à vérifier"],
    "Siège",
    "On vérifie l’axe corticotrope avant de substituer.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Atteinte hypothalamo-hypophysaire", "Destruction auto-immune de la glande", "Carence en iode", "Résistance rénale")))
C(Carte("v71-243-17", "243-05", "biologie", "Un seul tube suffit", "unique", 1,
    "Fatigue, frilosité, prise de poids : quelle ordonnance biologique en première ligne ?",
    ["TSH seule"],
    ["T4 libre au second temps", "Bilan en deux étapes"],
    "Dosage",
    "La T4 libre vient si elle est anormale.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+TSH seule", "TSH, T3 et T4", "Anticorps anti-TPO", "Thyroglobuline")))
C(Carte("v71-243-18", "243-05", "medicaments", "L’iode de trop", "unique", 1,
    "Fibrillation atriale traitée par Cordarone, TSH haute et T4L basse : quel trouble ?",
    ["Hypothyroïdie iatrogène"],
    ["Traitement cardiaque souvent poursuivi", "Lévothyroxine"],
    "Trouble",
    "Le médicament peut être poursuivi avec la lévothyroxine.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Hypothyroïdie iatrogène", "Hyperthyroïdie de type 1", "Insuffisance hypophysaire", "Goitre endémique")))
C(Carte("v71-243-19", "243-05", "biologie", "La signature auto-immune", "unique", 1,
    "Goitre ferme, TSH à 14 mUI/L : quelle recherche prouve l’origine auto-immune ?",
    ["Anticorps anti-TPO"],
    ["Hashimoto", "Dosage unique suffisant"],
    "Recherche",
    "Leur dosage n’a pas à être répété.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Anticorps anti-TPO", "Anticorps antinucléaires", "Anticorps antirécepteur de la TSH", "Thyroglobuline")))
C(Carte("v71-243-20", "243-05", "mecanismes", "Un frein par excès", "unique", 3,
    "L’excès d’iode bloque la synthèse des hormones thyroïdiennes : quel nom porte ce frein ?",
    ["Effet Wolff-Chaikoff"],
    ["Échappement habituel en deux semaines", "Produits de contraste"],
    "Nom",
    "Une thyroïde saine y échappe en deux semaines.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Effet Wolff-Chaikoff", "Effet Bohr", "Effet Somogyi", "Effet Haldane")))
C(Carte("v71-243-21", "243-05", "medicaments", "Des freins de l’immunité levés", "unique", 2,
    "Nivolumab ou pembrolizumab, TSH qui grimpe : quelle classe est en cause ?",
    ["Anti-PD-1"],
    ["Dosage de TSH à chaque cure", "Thyroïdite souvent définitive"],
    "Classe",
    "La lévothyroxine permet de poursuivre le traitement.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Anti-PD-1", "Anti-EGFR", "Anti-HER2", "Anti-CD20")))
C(Carte("v71-243-22", "243-05", "mecanismes", "L’hypophyse insiste", "unique", 1,
    "Glande thyroïde défaillante, axe hypothalamo-hypophysaire intact : que fait la TSH ?",
    ["Elle augmente"],
    ["Rétrocontrôle levé", "Premier signe biologique"],
    "Évolution",
    "C’est le premier signe biologique, avant la baisse de T4.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Elle augmente", "Elle s’effondre", "Elle reste normale", "Elle devient indétectable")))
C(Carte("v71-243-23", "243-05", "prises-en-charge", "Une anomalie parfois passagère", "unique", 2,
    "Hormone hypophysaire un peu haute, T4L normale, aucun symptôme : quelle première attitude ?",
    ["Recontrôler à distance"],
    ["Second dosage à trois mois", "Anticorps anti-TPO alors"],
    "Attitude",
    "L’anomalie se normalise souvent seule.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Recontrôler à distance", "Traiter à vie d’emblée", "Opérer la thyroïde", "Faire une scintigraphie")))
C(Carte("v71-243-24", "243-05", "biologie", "Un cholestérol qui se corrige sans statine", "unique", 1,
    "Déficit thyroïdien franc : quel résultat du bilan lipidique attendre ?",
    ["LDL élevé"],
    ["TSH à doser avant une statine", "Baisse sous lévothyroxine"],
    "Résultat",
    "Il baisse sous lévothyroxine.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+LDL élevé", "HDL effondré", "LDL effondré", "Triglycérides indosables")))
C(Carte("v71-243-25", "243-04", "maladies", "Tout est ralenti", "unique", 1,
    "TSH à 45, fatigue, crampes et peau froide : quel diagnostic ?",
    ["Hypothyroïdie"],
    ["Anti-TPO", "Lévothyroxine"],
    "Diagnostic",
    "Les anti-TPO signent souvent un Hashimoto.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Hypothyroïdie", "Hyperthyroïdie", "Insuffisance surrénale", "Hypoparathyroïdie")))
C(Carte("v71-243-26", "243-04", "signes", "Une peau qui s’épaissit", "unique", 2,
    "Mucopolysaccharides qui infiltrent le derme d’une hypothyroïdienne : quel nom à cet aspect ?",
    ["Myxœdème"],
    ["Ne prend pas le godet", "Macroglossie"],
    "Aspect",
    "Il ne prend pas le godet.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Myxœdème", "Œdème de Quincke", "Lipodystrophie", "Sclérodermie")))
C(Carte("v71-243-27", "243-04", "biologie", "Un bilan lipidique perturbé", "unique", 1,
    "Cholestérol qui monte sans changement d’alimentation, TSH élevée : quelle fraction augmente ?",
    ["LDL élevé"],
    ["Récepteurs hépatiques moins nombreux", "TSH avant statine"],
    "Anomalie",
    "On dose la TSH avant de prescrire une statine.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+LDL élevé", "HDL élevé", "Chylomicrons élevés", "Acides gras libres bas")))
C(Carte("v71-243-28", "243-04", "complications", "Un cœur dans l’eau", "unique", 2,
    "Hypothyroïdie majeure, gros cœur en carafe, bas voltage : quel épanchement confirmer à l’échographie ?",
    ["Péricardique"],
    ["Tamponnade rare", "Régression sous hormone"],
    "Siège",
    "Il régresse sous lévothyroxine.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Péricardique", "Pleural gauche isolé", "Synovial", "Sous-dural")))
C(Carte("v71-243-29", "243-04", "signes", "Le pied revient lentement", "unique", 2,
    "Coup de marteau sur le tendon d’Achille d’une hypothyroïdienne : quelle particularité ?",
    ["Décontraction lente"],
    ["Contraction normale, retour ralenti", "Myopathie hypothyroïdienne"],
    "Particularité",
    "La contraction est normale, le retour est ralenti.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Décontraction lente", "Abolition d’un seul côté", "Clonus inépuisable", "Réponse en extension")))
C(Carte("v71-243-30", "243-04", "etiologies", "La goutte de trop", "unique", 1,
    "Vieille dame hypothyroïdienne non traitée, 33 °C et comateuse en janvier : quel déclencheur chercher ?",
    ["Infection"],
    ["Pneumopathie, ECBU", "Sédatifs et froid aussi"],
    "Déclencheur",
    "Les sédatifs et le froid en sont d’autres.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Infection", "Repas trop riche", "Excès de lévothyroxine", "Exposition au soleil")))
C(Carte("v71-243-31", "243-04", "signes", "Un sourcil à moitié effacé", "unique", 2,
    "Signe de Hertoghe : que constate-t-on sur le visage ?",
    ["Queue du sourcil raréfiée"],
    ["Tiers externe", "Cheveux secs et cassants"],
    "Signe",
    "Les cheveux sont aussi secs et cassants.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Queue du sourcil raréfiée", "Cils blanchis", "Moustache épaissie", "Front dégarni en golfes")))
C(Carte("v71-243-32", "243-01", "etiologies", "Une thyroïde attaquée", "unique", 1,
    "Hypothyroïdie d’une Française de 50 ans : quelle origine est la plus courante ?",
    ["Thyroïdite auto-immune"],
    ["Anticorps anti-TPO", "Hashimoto"],
    "Cause",
    "Les anticorps anti-TPO sont élevés.",
    ("SFE · Consensus sur l’hypothyroïdie fruste de l’adulte, 2019 ; HAS, hypothyroïdies frustes 2007", "https://www.sfendocrino.org"), saisie=unique("+Thyroïdite auto-immune", "Carence iodée", "Amiodarone", "Déficit hypophysaire")))
C(Carte("v71-243-33", "243-01", "signes", "Une peau qui s’épaissit", "unique", 2,
    "Visage bouffi, langue épaisse, tibias infiltrés sans godet : quel nom pour cette infiltration ?",
    ["Myxœdème"],
    ["Mucopolysaccharides dans le derme", "TSH très haute"],
    "Signe",
    "Des mucopolysaccharides s’accumulent dans le derme.",
    ("SFE · Consensus sur l’hypothyroïdie fruste de l’adulte, 2019 ; HAS, hypothyroïdies frustes 2007", "https://www.sfendocrino.org"), saisie=unique("+Myxœdème", "Lymphœdème", "Anasarque", "Lipœdème")))
C(Carte("v71-243-34", "243-01", "seuils", "Ne pas se précipiter", "unique", 2,
    "TSH à 7 mUI/L, aucun symptôme : dans quel délai la redoser ?",
    ["4 à 12 semaines"],
    ["Élévation parfois transitoire", "T4 libre associée"],
    "Délai",
    "L’élévation est parfois transitoire.",
    ("SFE · Consensus sur l’hypothyroïdie fruste de l’adulte, 2019 ; HAS, hypothyroïdies frustes 2007", "https://www.sfendocrino.org"), saisie=unique("+4 à 12 semaines", "24 à 48 heures", "3 à 5 jours", "2 à 3 ans")))
C(Carte("v71-243-35", "243-01", "mecanismes", "Une hypophyse très sensible", "unique", 3,
    "T4 libre encore normale, TSH déjà doublée : quelle loi explique ce décalage ?",
    ["Relation logarithmique"],
    ["Petite baisse de T4, grande hausse de TSH", "Rétrocontrôle"],
    "Explication",
    "Une petite baisse de T4 fait bondir la TSH.",
    ("SFE · Consensus sur l’hypothyroïdie fruste de l’adulte, 2019 ; HAS, hypothyroïdies frustes 2007", "https://www.sfendocrino.org"), saisie=unique("+Relation logarithmique", "Relation linéaire", "Erreur de dosage", "Demi-vie de l’iode")))
C(Carte("v71-243-36", "243-03", "imagerie", "Un tissu sombre et troué", "unique", 3,
    "Hashimoto : quel aspect prend la glande à l’échographie ?",
    ["Hypoéchogène hétérogène"],
    ["Pseudo-nodules", "Vascularisation variable"],
    "Aspect",
    "Les anticorps anti-TPO confirment.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Hypoéchogène hétérogène", "Anéchogène homogène", "Hyperéchogène homogène", "Isoéchogène avec un kyste unique")))
C(Carte("v71-243-37", "243-03", "mecanismes", "Une glande envahie", "unique", 3,
    "Hashimoto : quel type d’infiltrat voit-on au microscope ?",
    ["Un infiltrat lymphocytaire"],
    ["Follicules", "Fibrose"],
    "Infiltrat",
    "Il explique le goitre ferme puis l’atrophie.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Un infiltrat lymphocytaire", "Un infiltrat à éosinophiles", "Un infiltrat graisseux", "Un infiltrat de cellules géantes")))
C(Carte("v71-243-38", "243-10", "medicaments", "Avant le café", "unique", 1,
    "Lévothyroxine : comment la prendre ?",
    ["Le matin à jeun"],
    ["30 minutes", "Absorption"],
    "Modalité",
    "Fer et calcium se prennent à distance.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Le matin à jeun", "Au milieu du repas", "Au coucher avec du calcium", "Le soir avec du fer")))
C(Carte("v71-243-39", "243-10", "biologie", "Laisser passer six semaines", "unique", 2,
    "Lévothyroxine passée de 75 à 100 µg : quand refaire une TSH ?",
    ["À 6 à 8 semaines"],
    ["Demi-vie longue", "Équilibre"],
    "Délai",
    "L’équilibre hormonal est lent à s’établir.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+À 6 à 8 semaines", "À 2 à 3 jours", "À 6 à 8 mois", "À 1 semaine")))
C(Carte("v71-243-40", "243-10", "medicaments", "Le test vient de virer", "unique", 2,
    "Lévothyroxine et test de grossesse positif : quelle dose ?",
    ["Une dose augmentée sans attendre"],
    ["TSH mensuelle", "25 à 30 %"],
    "Ajustement",
    "Le fœtus dépend de la thyroxine maternelle au premier trimestre.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Une dose augmentée sans attendre", "Une dose diminuée de moitié", "Une dose arrêtée", "Une dose inchangée")))
C(Carte("v71-243-41", "243-11", "seuils", "Un chiffre plus souple", "unique", 7,
    "TSH à 7,5 mUI/L à 86 ans, T4L normale : jusqu’où s’abstenir de traiter ?",
    ["Jusqu’à 10 mUI/L"],
    ["Surtraitement", "Fibrillation"],
    "Limite",
    "La TSH monte physiologiquement avec l’âge.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Jusqu’à 10 mUI/L", "Jusqu’à 2,5 mUI/L", "Jusqu’à 4 mUI/L", "Jusqu’à 30 mUI/L")))
C(Carte("v71-243-42", "243-11", "mecanismes", "Un moteur relancé trop vite", "unique", 7,
    "Lévothyroxine et angor stable : qu’est-ce qui augmente et fait souffrir le cœur ?",
    ["La consommation myocardique d’O₂"],
    ["Fréquence et contractilité", "Coronaires sténosées"],
    "Augmentation",
    "On commence donc à 12,5 ou 25 µg.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+La consommation myocardique d’O₂", "La viscosité du sang", "Le retour veineux passif", "La pression oncotique")))
C(Carte("v71-243-43", "243-11", "prises-en-charge", "Petites marches", "unique", 6,
    "Hypothyroïdie franche après un infarctus : comment débuter la lévothyroxine ?",
    ["À faible dose, par paliers lents"],
    ["12,5 à 25 µg", "ECG"],
    "Début",
    "On augmente toutes les 2 à 4 semaines.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+À faible dose, par paliers lents", "À pleine dose d’emblée", "Par voie intraveineuse", "Un jour sur sept")))
C(Carte("v71-243-44", "243-11", "complications", "Un cœur pris de vitesse", "unique", 6,
    "Lévothyroxine 100 µg d’emblée chez un pontage de 75 ans : que risque-t-il ?",
    ["Une décompensation de l’angor"],
    ["Demande en oxygène", "Troubles du rythme"],
    "Risque",
    "Un avis cardiologique précède parfois le traitement.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Une décompensation de l’angor", "Une embolie pulmonaire", "Une agranulocytose", "Une crise de goutte")))
C(Carte("v71-243-45", "243-11", "complications", "Réveiller le cœur trop vite", "unique", 5,
    "Lévothyroxine chez un coronarien âgé : que risque une dose de départ trop forte ?",
    ["Une décompensation de l’angor"],
    ["Paliers de quelques semaines", "ECG"],
    "Risque",
    "On commence à 12,5 ou 25 µg par jour.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Une décompensation de l’angor", "Une insuffisance rénale", "Une cirrhose", "Une surdité")))
C(Carte("v71-243-46", "243-11", "complications", "Doucement avec un vieux cœur", "unique", 6,
    "Coronarien hypothyroïdien, dose pleine d’emblée : quel accident redouter ?",
    ["Infarctus du myocarde"],
    ["12,5 à 25 µg par jour au début", "Paliers prudents"],
    "Accident",
    "Un ECG est fait avant et pendant la montée des doses.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 243", "https://www.sfendocrino.org"), saisie=unique("+Infarctus du myocarde", "Coma myxœdémateux", "Pancréatite", "Fracture du col")))
