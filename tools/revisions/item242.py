"""Item 242 · Hyperthyroïdie."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEEDMM = ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org")
SFE = ("SFE · Consensus sur la prise en charge de la maladie de Basedow, Ann Endocrinol 2016;77:621-30", "https://doi.org/10.1016/j.ando.2016.10.001")
ETA = ("EUGOGO 2021 · Clinical practice guidelines for the management of thyroid eye disease. Eur J Endocrinol 2021;185:G43-67", "https://doi.org/10.1530/EJE-21-0479")

LOT = Lot(items=[242], theme={242: "endo"}, icone={242: "thyroid"}, etiquette={242: "Hyperthyroïdie"})
C = LOT.cartes.append

C(Carte("thyx-def", "242-01", "maladies", "Hyperthyroïdie et thyrotoxicose", "match", 2,
    "Excès d’hormones thyroïdiennes : associe chaque terme à sa définition.",
    ["Thyrotoxicose : excès d’hormones et ses effets ; hyperthyroïdie : hyperfonctionnement de la glande"],
    ["Thyroïdite", "Surdosage"],
    "Définitions",
    "La thyrotoxicose désigne l’ensemble des manifestations liées à l’excès d’hormones thyroïdiennes dans les tissus, quelle qu’en soit l’origine. L’hyperthyroïdie désigne un hyperfonctionnement de la glande thyroïde (Basedow, nodule toxique, goitre multinodulaire toxique). Il existe des thyrotoxicoses sans hyperthyroïdie : thyroïdites (libération d’hormones stockées) et prise excessive d’hormones thyroïdiennes.",
    CEEDMM, saisie=appariement(("Thyrotoxicose", "Effets de l’excès d’hormones thyroïdiennes"), ("Hyperthyroïdie", "Hyperfonctionnement de la glande"), ("Thyroïdite subaiguë", "Thyrotoxicose sans hyperthyroïdie"), ("Surdosage en lévothyroxine", "Thyrotoxicose exogène"))))
C(Carte("thyx-prevalence", "242-02", "sante-publique", "Prévalence de l’hyperthyroïdie", "single", 3,
    "Prévalence de l’hyperthyroïdie dans la population générale ?",
    ["Environ 1 %"],
    ["Femme", "Basedow avant 40 ans"],
    "Prévalence",
    "L’hyperthyroïdie touche environ 1 % de la population (0,5 à 2 %), avec une nette prédominance féminine (environ 5 à 10 femmes pour un homme). La maladie de Basedow prédomine chez la femme jeune, les goitres multinodulaires et adénomes toxiques chez le sujet plus âgé, surtout dans les régions de carence iodée.",
    CEEDMM, saisie=unique("+Environ 1 %", "Environ 10 %", "Environ 0,01 %", "Environ 25 %")))
C(Carte("thyx-clinique", "242-03", "signes", "Signes cliniques de thyrotoxicose", "multi", 1,
    "Signes cliniques de thyrotoxicose ?",
    ["Tachycardie, amaigrissement, thermophobie, tremblement fin, diarrhée motrice, nervosité"],
    ["Hypermétabolisme", "Amyotrophie"],
    "Clinique",
    "Signes de thyrotoxicose : troubles cardiovasculaires (tachycardie sinusale de repos, palpitations, éréthisme, fibrillation atriale), amaigrissement malgré un appétit conservé ou augmenté, thermophobie, hypersudation, mains chaudes et moites, tremblement fin des extrémités, nervosité, insomnie, anxiété, diarrhée motrice, polydipsie, amyotrophie et faiblesse musculaire proximale (signe du tabouret), troubles des règles. Formes apathiques ou cardiaques chez le sujet âgé.",
    CEEDMM, saisie=multiple("+Tachycardie de repos", "+Thermophobie", "+Tremblement fin des extrémités", "+Amaigrissement avec appétit conservé", "Frilosité", "Constipation")))
C(Carte("thyx-crise", "242-04", "signes", "Crise aiguë thyrotoxique", "multi", 2,
    "Signes évocateurs d’une crise aiguë thyrotoxique ?",
    ["Fièvre élevée, déshydratation, agitation ou coma, tachyarythmie, insuffisance cardiaque"],
    ["Facteur déclenchant", "Réanimation"],
    "Crise thyrotoxique",
    "La crise aiguë thyrotoxique (tempête thyroïdienne) est rare et grave : hyperthermie, sueurs profuses, déshydratation, troubles digestifs (vomissements, diarrhée, ictère), troubles neuropsychiques (agitation, confusion, délire, coma), tachycardie extrême, fibrillation atriale, insuffisance cardiaque. Facteurs déclenchants : chirurgie, accouchement, infection, surcharge iodée, iode radioactif ou arrêt des antithyroïdiens. Traitement en réanimation.",
    CEEDMM, saisie=multiple("+Hyperthermie", "+Confusion ou agitation", "+Fibrillation atriale rapide", "+Déshydratation", "Hypothermie", "Bradycardie")))
C(Carte("thyx-orbitopathie", "242-05", "complications", "Complications de l’orbitopathie basedowienne", "match", 3,
    "Associe chaque complication de l’orbitopathie à ses signes.",
    ["Neuropathie optique : baisse d’acuité, dyschromatopsie ; kératite : occlusion palpébrale incomplète"],
    ["Urgence", "Corticoïdes IV"],
    "Orbitopathie",
    "Deux complications de l’orbitopathie dysthyroïdienne menacent la vision et imposent un avis ophtalmologique urgent : la neuropathie optique compressive (baisse d’acuité visuelle, dyschromatopsie, déficit du champ visuel, œdème papillaire, par compression du nerf optique à l’apex par les muscles hypertrophiés) et la kératite d’exposition (occlusion palpébrale incomplète, douleur, ulcère cornéen). Traitement : corticoïdes intraveineux à forte dose, décompression orbitaire chirurgicale si échec ; arrêt du tabac indispensable.",
    ETA, saisie=appariement(("Neuropathie optique compressive", "Baisse d’acuité et dyschromatopsie"), ("Kératite d’exposition", "Occlusion palpébrale incomplète"), ("Traitement d’urgence", "Corticoïdes intraveineux à forte dose"))))
C(Carte("thyx-dosages", "242-06", "biologie", "Interprétation des dosages hormonaux", "match", 2,
    "Associe chaque profil biologique au diagnostic.",
    ["TSH effondrée, T4L élevée : hyperthyroïdie ; TSH basse, T4L normale : fruste ; TSH normale, T4L élevée : origine hypophysaire"],
    ["TSH en première intention", "T3 toxicose"],
    "Dosages",
    "La TSH seule est le dosage de première intention. Hyperthyroïdie périphérique avérée : TSH effondrée, T4L élevée (T3L élevée, parfois isolément : T3-toxicose). Hyperthyroïdie fruste : TSH basse, T4L et T3L normales. TSH normale ou élevée avec T4L élevée : adénome hypophysaire thyréotrope ou résistance aux hormones thyroïdiennes (rares), à distinguer d’une interférence de dosage. Ne pas doser pendant une pathologie aiguë sévère sans contexte.",
    CEEDMM, saisie=appariement(("TSH effondrée, T4L élevée", "Hyperthyroïdie avérée"), ("TSH basse, T4L normale", "Hyperthyroïdie fruste"), ("TSH normale, T4L élevée", "Adénome thyréotrope ou résistance"), ("TSH effondrée, T4L normale, T3L élevée", "T3-toxicose"))))
C(Carte("thyx-bio", "242-07", "biologie", "Biologie spécifique et non spécifique", "sort", 2,
    "Range chaque anomalie : spécifique ou non spécifique d’une maladie de Basedow ?",
    ["Spécifique : anticorps anti-récepteur de la TSH ; non spécifiques : leucopénie, hypercalcémie, cholestérol bas"],
    ["TRAK", "Anti-TPO"],
    "Biologie",
    "Signe biologique spécifique : anticorps anti-récepteur de la TSH (TRAK), positifs dans la maladie de Basedow (sensibilité et spécificité > 95 %), dont le dosage doit être fait d’emblée devant une hyperthyroïdie. Les anti-TPO sont fréquents mais non spécifiques. Anomalies non spécifiques : leucopénie avec neutropénie modérée, hypercalcémie modérée, hypocholestérolémie, élévation des transaminases ou de la cholestase, intolérance au glucose.",
    CEEDMM, saisie=tri("Spécifique du Basedow", "Non spécifique", a=["Anticorps anti-récepteur de la TSH"], b=["Leucopénie", "Hypercalcémie modérée", "Hypocholestérolémie", "Élévation des transaminases"])))
C(Carte("thyx-imagerie", "242-08", "imagerie", "Scintigraphie et échographie thyroïdiennes", "multi", 2,
    "Indications de la scintigraphie thyroïdienne devant une hyperthyroïdie ?",
    ["Cause incertaine, nodule ou goitre nodulaire, suspicion de thyroïdite"],
    ["Pas si Basedow typique", "Hypofixation"],
    "Imagerie",
    "La scintigraphie (iode 123 ou technétium) n’est pas nécessaire devant une maladie de Basedow évidente (orbitopathie, TRAK positifs). Elle est indiquée quand la cause est incertaine : nodule ou goitre nodulaire (nodule hyperfixant), suspicion de thyroïdite ou de surcharge iodée (scintigraphie blanche), TRAK négatifs. Contre-indiquée pendant la grossesse et l’allaitement. L’échographie avec Doppler précise le volume, les nodules et la vascularisation (hypervascularisation diffuse du Basedow).",
    CEEDMM, saisie=multiple("+Nodule thyroïdien palpable", "+Goitre multinodulaire", "+Suspicion de thyroïdite", "+TRAK négatifs", "Grossesse en cours", "Basedow typique avec orbitopathie")))
C(Carte("thyx-causes", "242-09", "etiologies", "Trois causes les plus fréquentes d’hyperthyroïdie", "multi", 1,
    "Trois causes les plus fréquentes d’hyperthyroïdie ?",
    ["Maladie de Basedow, goitre multinodulaire toxique, adénome toxique"],
    ["Femme jeune", "Sujet âgé"],
    "Étiologies",
    "Les trois causes les plus fréquentes d’hyperthyroïdie sont : la maladie de Basedow (auto-immune, première cause, femme jeune), le goitre multinodulaire toxique (sujet âgé, souvent après une surcharge iodée) et l’adénome toxique (nodule hypersécrétant). Viennent ensuite les thyroïdites (subaiguë de De Quervain, post-partum, silencieuse) et les causes iatrogènes (iode, amiodarone, immunothérapies, surdosage en lévothyroxine).",
    CEEDMM, saisie=multiple("+Maladie de Basedow", "+Goitre multinodulaire toxique", "+Adénome toxique", "Adénome thyréotrope", "Thyroïdite de Hashimoto", "Cancer médullaire")))
C(Carte("thyx-basedow", "242-10", "maladies", "Critères de la maladie de Basedow", "multi", 1,
    "Éléments du diagnostic de maladie de Basedow ?",
    ["Thyrotoxicose, goitre diffus vasculaire, orbitopathie, TRAK positifs"],
    ["Auto-immune", "Souffle"],
    "Basedow",
    "Diagnostic de maladie de Basedow : thyrotoxicose avec goitre diffus, homogène, élastique, vasculaire (thrill, souffle), et/ou orbitopathie (rétraction palpébrale, exophtalmie bilatérale, œdème, diplopie), et/ou dermopathie (myxœdème prétibial), confirmé par des anticorps anti-récepteur de la TSH positifs. La scintigraphie, si elle est faite, montre une hyperfixation diffuse et homogène. L’orbitopathie peut précéder, accompagner ou suivre l’hyperthyroïdie.",
    SFE, saisie=multiple("+Goitre diffus vasculaire", "+Exophtalmie bilatérale", "+Anticorps anti-récepteur de la TSH positifs", "+Myxœdème prétibial", "Nodule unique hyperfixant", "Scintigraphie blanche")))
C(Carte("thyx-nodule", "242-11", "imagerie", "Nodule hypersécrétant", "single", 2,
    "Aspect scintigraphique d’un adénome toxique ?",
    ["Nodule hyperfixant, reste de la thyroïde éteint"],
    ["Hyperfixation focale", "TRAK négatifs"],
    "Freinage du parenchyme",
    "Adénome toxique : nodule palpable ou visible à l’échographie, thyrotoxicose sans orbitopathie, TRAK négatifs ; la scintigraphie montre un nodule hyperfixant (chaud) avec extinction du reste du parenchyme thyroïdien (freiné par l’excès d’hormones). Un nodule chaud est presque toujours bénin : la cytoponction n’est pas nécessaire. Le goitre multinodulaire toxique donne une fixation hétérogène en damier.",
    CEEDMM, saisie=unique("+Nodule chaud extinctif", "Hyperfixation diffuse homogène", "Absence de fixation globale", "Fixation en damier")))
C(Carte("thyx-iatrogene", "242-12", "medicaments", "Hyperthyroïdie à l’amiodarone", "match", 3,
    "Associe chaque type de thyrotoxicose à l’amiodarone à ses caractéristiques.",
    ["Type 1 : thyroïde pathologique, surcharge iodée ; type 2 : thyroïdite destructrice, corticoïdes"],
    ["Iode", "Scintigraphie blanche"],
    "Iatrogène",
    "L’amiodarone, très riche en iode, peut induire une thyrotoxicose : type 1 sur thyroïde préalablement pathologique (nodule, Basedow latent), par excès d’iode, avec parenchyme vascularisé à l’échographie, traité par antithyroïdiens à forte dose ; type 2, thyroïdite destructrice sur thyroïde saine, parenchyme non vascularisé, traitée par corticoïdes. La scintigraphie est souvent blanche (surcharge iodée). Autres causes iatrogènes : produits de contraste iodés, surdosage en lévothyroxine (thyroglobuline basse), interféron, immunothérapies.",
    CEEDMM, saisie=appariement(("Amiodarone type 1", "Thyroïde pathologique, antithyroïdiens"), ("Amiodarone type 2", "Thyroïdite destructrice, corticoïdes"), ("Prise cachée de lévothyroxine", "Thyroglobuline basse"))))
C(Carte("thyx-traitement", "242-13", "prises-en-charge", "Principes du traitement de l’hyperthyroïdie", "truefalse", 2,
    "Traitement de l’hyperthyroïdie : vrai ou faux ?",
    ["Bêtabloquant symptomatique, antithyroïdiens avec surveillance de l’hémogramme ; radioiode ou chirurgie selon la cause"],
    ["Agranulocytose", "Thiamazole"],
    "Traitement",
    "Traitement symptomatique : repos, bêtabloquant non cardiosélectif (propranolol), contraception efficace. Antithyroïdiens de synthèse (thiamazole, carbimazole ; propylthiouracile au premier trimestre de grossesse) : surveillance de l’hémogramme (agranulocytose : hémogramme en urgence si fièvre ou angine) et du bilan hépatique. Maladie de Basedow : antithyroïdiens 12 à 18 mois, puis iode radioactif ou thyroïdectomie totale en cas de rechute. Adénome toxique et goitre multinodulaire toxique : traitement radical (iode 131 ou chirurgie) après retour à l’euthyroïdie, les antithyroïdiens ne guérissant pas.",
    SFE, saisie=vrai_faux("V Un hémogramme s’impose en cas de fièvre sous antithyroïdien | Une fièvre sous antithyroïdien se surveille sans examen", "V Le Basedow est traité 12 à 18 mois par antithyroïdiens | Le Basedow est traité 1 mois par antithyroïdiens", "F Les antithyroïdiens guérissent l’adénome toxique | Les antithyroïdiens ne guérissent pas l’adénome toxique", "F L’iode radioactif est autorisé pendant la grossesse | L’iode radioactif est contre-indiqué pendant la grossesse")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "thyx-clinique": "hyperthyro-diagnostic",
    "thyx-bio": "hyperthyro-marquage",
    "thyx-def": "edn-242-definition",
    "thyx-prevalence": "edn-242-frequence",
    "thyx-crise": "edn-242-crise",
    "thyx-orbitopathie": "edn-242-optique",
    "thyx-dosages": "edn-242-hormones",
    "thyx-imagerie": "edn-242-scintigraphie",
    "thyx-causes": "edn-242-causes",
    "thyx-basedow": "edn-242-basedow",
    "thyx-nodule": "edn-242-chaud",
    "thyx-iatrogene": "edn-242-amiodarone",
    "thyx-traitement": "edn-242-agranulocytose"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("thyx-v-crise", "242-04", "complications", "Crise aiguë thyrotoxique", "single", 6,
    "Basedow, chirurgie récente, fièvre à 40 °C, agitation, FA rapide. Diagnostic ?",
    ["Crise aiguë thyrotoxique"],
    ["Orage", "Hyperthermie", "Réanimation"],
    "Décompensation",
    "Crise aiguë thyrotoxique : fièvre élevée, déshydratation, agitation, confusion ou coma, tachyarythmie, insuffisance cardiaque, troubles digestifs, ictère. Facteurs : chirurgie, iode, infection, arrêt des antithyroïdiens. Réanimation, antithyroïdiens, bêtabloquants, corticoïdes.",
    CEEDMM, saisie=unique("+Crise aiguë thyrotoxique", "Sepsis postopératoire", "Hypocalcémie", "Hématome cervical compressif")))
C(Carte("thyx-v-clin", "242-03", "signes", "Clinique de la thyrotoxicose", "truefalse", 5,
    "Clinique de la thyrotoxicose : vrai ou faux ?",
    ["Tachycardie, amaigrissement, thermophobie, tremblement"],
    ["Chaleur", "Mains", "Transit"],
    "Hypermétabolisme",
    "Thyrotoxicose : tachycardie, palpitations, amaigrissement malgré un appétit conservé, thermophobie, sueurs, tremblement fin des extrémités, diarrhée motrice (selles fréquentes), nervosité, insomnie, faiblesse musculaire proximale.",
    CEEDMM, saisie=vrai_faux("V La thermophobie est un signe de thyrotoxicose | La frilosité est un signe de thyrotoxicose",
                             "V Un tremblement fin des extrémités est fréquent | Un tremblement de repos est fréquent",
                             "F Les selles sont plutôt rares et dures | Les selles sont plutôt fréquentes")))
C(Carte("thyx-v-fruste", "242-06", "biologie", "Dosages de la thyrotoxicose", "single", 6,
    "TSH effondrée, T4L et T3L normales ?",
    ["Hyperthyroïdie fruste"],
    ["Infraclinique", "Rétrocontrôle", "Recontrôler"],
    "Hormones normales",
    "Interprétation : TSH effondrée et T4L élevée = hyperthyroïdie ; TSH basse avec T4L et T3L normales = hyperthyroïdie fruste (infraclinique) ; TSH normale ou élevée avec T4L élevée = adénome thyréotrope ou résistance aux hormones thyroïdiennes (rares).",
    CEEDMM, saisie=unique("+Hyperthyroïdie fruste", "Hypothyroïdie centrale", "Euthyroïdie", "Résistance aux hormones")))
C(Carte("thyx-v-trak", "242-10", "biologie", "Diagnostic de Basedow", "single", 6,
    "Thyrotoxicose avec goitre diffus : dosage confirmant une maladie de Basedow ?",
    ["Anticorps anti-récepteur de la TSH"],
    ["Auto-immun", "Stimulant", "Spécifique"],
    "Signature",
    "Maladie de Basedow : thyrotoxicose, goitre diffus homogène vasculaire (souffle), orbitopathie, myxœdème prétibial, anticorps anti-récepteur de la TSH (TRAK) positifs, spécifiques. Scintigraphie (fixation diffuse) seulement si doute.",
    SFE, saisie=unique("+Anticorps anti-récepteur de la TSH", "Anticorps anti-thyroglobuline circulants", "Thyroglobuline", "Calcitonine")))
C(Carte("thyx-v-nod", "242-11", "imagerie", "Nodule hypersécrétant", "truefalse", 6,
    "Adénome toxique de la thyroïde : vrai ou faux ?",
    ["Nodule chaud, parenchyme éteint, TSH basse"],
    ["Isotope", "Extinction", "Rétrocontrôle"],
    "Scintigraphie",
    "Nodule hypersécrétant (adénome toxique) : TSH basse, scintigraphie montrant un nodule hyperfixant (chaud) avec extinction du reste du parenchyme. Un nodule chaud est presque toujours bénin. Traitement : iode 131 ou chirurgie.",
    CEEDMM, saisie=vrai_faux("V La scintigraphie montre un nodule hyperfixant | La scintigraphie montre un nodule hypofixant",
                             "V Le reste du parenchyme est éteint | Le reste du parenchyme est hyperfixant",
                             "F La TSH est élevée dans l’adénome toxique | La TSH est effondrée dans l’adénome toxique")))
C(Carte("thyx-w-crise", "242-04", "signes", "Décompensation thyroïdienne aiguë", "single", 6,
    "Thyrotoxicose avec fièvre à 40 °C, confusion et fibrillation atriale rapide : diagnostic ?",
    ["Décompensation thyroïdienne aiguë"],
    ["Défaillance", "Hyperthermie", "Réanimation"],
    "Urgence endocrinienne",
    "La crise aiguë thyrotoxique associe hyperthermie, troubles neuropsychiques, défaillance cardiaque ou arythmie, troubles digestifs, souvent après un facteur déclenchant (chirurgie, infection, iode) : réanimation.",
    CEEDMM, saisie=unique("+Décompensation thyroïdienne aiguë", "Sepsis urinaire simple", "Coup de chaleur", "Syndrome malin des neuroleptiques")))
C(Carte("thyx-w-signes", "242-03", "signes", "Signes d’hyperthyroïdie", "single", 6,
    "Signe cardiovasculaire le plus fréquent de l’hyperthyroïdie ?",
    ["Tachycardie sinusale"],
    ["Repos", "Palpitations", "Fréquence"],
    "Hyperadrénergie",
    "Thyrotoxicose : tachycardie sinusale de repos, palpitations, amaigrissement malgré l’appétit, thermophobie, sueurs, tremblement fin, diarrhée motrice, nervosité, amyotrophie proximale.",
    CEEDMM, saisie=unique("+Tachycardie sinusale", "Bradycardie", "Hypotension orthostatique", "Bloc auriculoventriculaire complet")))
C(Carte("thyx-w-dosage-t3", "242-06", "biologie", "Dosages hormonaux", "single", 6,
    "TSH effondrée, T4L normale : dosage complémentaire ?",
    ["T3 libre"],
    ["Hormone active", "T3-toxicose", "Conversion"],
    "Forme dissociée",
    "Devant une TSH basse, on dose la T4L ; si elle est normale, la T3L recherche une T3-toxicose. TSH basse avec T4L et T3L normales : hyperthyroïdie infraclinique.",
    SFE, saisie=unique("+T3 libre", "Thyroglobuline", "Calcitonine", "Anticorps anti-thyroperoxydase")))
C(Carte("thyx-w-basedow-trab", "242-10", "biologie", "Maladie de Basedow", "single", 6,
    "Examen biologique confirmant une maladie de Basedow ?",
    ["Anticorps anti-récepteur de la TSH"],
    ["Auto-immunité", "Stimulation", "Spécifique"],
    "Anticorps stimulants",
    "Les anticorps anti-récepteur de la TSH (TRAK) confirment la maladie de Basedow ; associés à un goitre diffus et une orbitopathie, ils dispensent de scintigraphie.",
    SFE, saisie=unique("+Anticorps anti-récepteur de la TSH", "Anti-TPO", "Facteur rhumatoïde", "Anticorps antinucléaires de type moucheté")))
C(Carte("thyx-w-nodule-scinti", "242-11", "imagerie", "Nodule hypersécrétant", "single", 6,
    "Nodule thyroïdien avec TSH basse : examen confirmant son caractère hypersécrétant ?",
    ["Scintigraphie thyroïdienne"],
    ["Fixation", "Iode", "Extinction"],
    "Nodule chaud",
    "Un nodule toxique apparaît hyperfixant (chaud) à la scintigraphie, avec extinction du reste du parenchyme ; un nodule chaud est presque toujours bénin, sans cytoponction nécessaire.",
    SFE, saisie=unique("+Scintigraphie thyroïdienne", "Cytoponction", "IRM thyroïdienne", "Échographie Doppler des artères carotides")))
C(Carte("thyx-w-etio-gmnt", "242-09", "etiologies", "Causes d’hyperthyroïdie", "single", 6,
    "Femme âgée, goitre ancien nodulaire, hyperthyroïdie progressive : cause ?",
    ["Goitre multinodulaire toxique"],
    ["Nodules", "Âge", "Scintigraphie"],
    "Hyperfonctionnement nodulaire",
    "Les trois causes les plus fréquentes : maladie de Basedow (femme jeune), goitre multinodulaire toxique (sujet âgé), adénome toxique ; puis thyroïdites et causes iatrogènes (iode, amiodarone).",
    CEEDMM, saisie=unique("+Goitre multinodulaire toxique", "Maladie de Basedow", "Thyroïdite du post-partum", "Goitre diffus basedowien")))
C(Carte("thyx-w-def-thyrotox", "242-01", "maladies", "Thyrotoxicose et hyperthyroïdie", "single", 6,
    "Thyrotoxicose par prise excessive de lévothyroxine : hyperthyroïdie ?",
    ["Non"],
    ["Glande", "Production", "Exogène"],
    "Origine externe",
    "La thyrotoxicose désigne l’excès d’hormones thyroïdiennes, quelle qu’en soit la cause ; l’hyperthyroïdie implique une hyperproduction par la thyroïde. Une prise exogène donne une thyrotoxicose sans hyperthyroïdie.",
    CEEDMM, saisie=unique("+Non", "Oui", "Oui, forme auto-immune", "Non, simple anxiété")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("thyx-z-cr1", "242-04", "signes", "Tempête thyroïdienne", "truefalse", 5,
    "Crise aiguë thyrotoxique : vrai ou faux ?",
    ["Vrai"],
    ["Déclencheur", "Digestif", "Cerveau"],
    "Clinique",
    "La crise aiguë thyrotoxique (tempête thyroïdienne) survient souvent après un facteur déclenchant (chirurgie, infection, iode, arrêt des ATS) : fièvre élevée, sueurs profuses, tachycardie extrême ou FA, troubles digestifs, troubles neuropsychiques (agitation, confusion, coma), déshydratation.",
    ETA, saisie=vrai_faux("V Un facteur déclenchant est fréquent | Elle survient sans déclencheur dans la grande majorité des cas",
                          "V Les troubles digestifs sont fréquents | Les troubles digestifs excluent le diagnostic",
                          "V Une confusion peut survenir | La conscience reste normale par définition")))
C(Carte("thyx-z-cr2", "242-04", "etiologies", "Facteurs déclenchants", "multi", 5,
    "Facteurs déclenchants d’une crise aiguë thyrotoxique ?",
    ["Chirurgie récente", "Infection", "Surcharge iodée"],
    ["Bloc", "Fièvre", "Contraste"],
    "Déclencheurs",
    "Facteurs déclenchants : chirurgie (thyroïdienne ou autre), infection, surcharge iodée, accouchement, arrêt brutal des antithyroïdiens, irathérapie sans préparation.",
    SFE, saisie=multiple("+Chirurgie récente", "+Infection", "+Surcharge iodée", "Régime sans sel", "Exercice physique modéré")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("thyx-u-bas1", "242-10", "signes", "Maladie de Basedow", "multi", 5,
    "Maladie de Basedow : éléments diagnostiques ?",
    ["Goitre diffus", "Orbitopathie", "Anticorps anti-récepteur de la TSH"],
    ["Thyroïde", "Yeux", "Auto-immunité"],
    "Diagnostic",
    "Diagnostic de maladie de Basedow : thyrotoxicose avec goitre diffus vasculaire, orbitopathie (rétraction palpébrale, exophtalmie), anticorps anti-récepteur de la TSH positifs ; la scintigraphie (hyperfixation diffuse) seulement si doute.",
    SFE, saisie=multiple("+Goitre diffus", "+Orbitopathie", "+Anticorps anti-récepteur de la TSH", "Nodule unique hyperfixant", "Thyroïde douloureuse")))
C(Carte("thyx-u-bas2", "242-10", "imagerie", "Scintigraphie", "single", 5,
    "Basedow, anticorps anti-récepteur de la TSH positifs : place de la scintigraphie ?",
    ["Seulement si doute"],
    ["Fixation", "Diffuse", "Iode"],
    "Imagerie",
    "Les anticorps anti-récepteur de la TSH confirment le diagnostic et permettent de suivre l’hyperthyroïdie ; la scintigraphie (hyperfixation diffuse) n’est réalisée qu’en cas de doute.",
    SFE, saisie=unique("+Seulement si doute", "Indispensable au diagnostic", "Contre-indiquée dans la maladie de Basedow", "Répétée chaque mois")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("thyx-j-dos1", "242-06", "biologie", "TSH haute, T4L haute", "single", 6,
    "TSH normale ou élevée avec T4 libre élevée : hypothèse ?",
    ["Adénome thyréotrope"],
    ["Hypophyse", "Discordance"],
    "Interprétation",
    "La TSH seule est le dosage de première intention. Un profil discordant (TSH non freinée avec T4L élevée) évoque un adénome hypophysaire à TSH, une résistance aux hormones thyroïdiennes ou une interférence de dosage.",
    CEEDMM, saisie=unique("+Adénome thyréotrope", "Maladie de Basedow", "Thyroïdite du post-partum", "Surdosage en lévothyroxine")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("thyx-h-def1", "242-01", "maladies", "Thyroïdite : thyrotoxicose", "single", 5,
    "Thyroïdite subaiguë de De Quervain avec thyrotoxicose : mécanisme ?",
    ["Lyse des vésicules"],
    ["Scintigraphie blanche", "Hyperfonctionnement"],
    "Définition",
    "La thyrotoxicose désigne l’ensemble des manifestations liées à l’excès d’hormones thyroïdiennes dans les tissus, quelle qu’en soit l’origine ; l’hyperthyroïdie est l’hyperfonctionnement de la glande (Basedow, nodule toxique). Une thyroïdite donne une thyrotoxicose par lyse, sans hyperthyroïdie (scintigraphie blanche).",
    CEEDMM, saisie=unique("+Lyse des vésicules", "Anticorps anti-récepteur de la TSH", "Nodule autonome", "Adénome thyréotrope")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("thyx-g-eti1", "242-09", "etiologies", "Adénome toxique", "single", 5,
    "Nodule unique hyperfixant avec extinction du reste de la thyroïde : cause ?",
    ["Adénome toxique"],
    ["Scintigraphie", "Nodule chaud"],
    "Étiologie",
    "Les trois causes les plus fréquentes d’hyperthyroïdie : maladie de Basedow (fixation homogène), goitre multinodulaire toxique (souvent après une surcharge iodée, sujet âgé) et adénome toxique (nodule chaud avec extinction du parenchyme).",
    CEEDMM, saisie=unique("+Adénome toxique", "Maladie de Basedow", "Thyroïdite de De Quervain", "Thyroïdite du post-partum")))
C(Carte("thyx-g-cli1", "242-03", "signes", "Thyrotoxicose : muscle", "truefalse", 5,
    "Signes de thyrotoxicose : vrai ou faux ?",
    ["Faiblesse musculaire proximale"],
    ["Tabouret", "Amyotrophie"],
    "Clinique",
    "Thyrotoxicose : tachycardie, palpitations, amaigrissement malgré l’appétit, thermophobie, sueurs, tremblement fin, diarrhée motrice, nervosité, insomnie, faiblesse musculaire proximale (signe du tabouret), troubles cardiovasculaires (FA chez le sujet âgé).",
    CEEDMM, saisie=vrai_faux("V Le signe du tabouret traduit une amyotrophie proximale | Le signe du tabouret traduit une neuropathie distale",
                          "V Une FA peut révéler une hyperthyroïdie du sujet âgé | Une FA écarte une hyperthyroïdie du sujet âgé",
                          "F La constipation est typique | La diarrhée motrice est typique")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("thyx-f-nod1", "242-11", "imagerie", "Goitre multinodulaire toxique", "single", 6,
    "Scintigraphie : fixation hétérogène en damier, TSH basse : diagnostic ?",
    ["Goitre multinodulaire toxique"],
    ["Plusieurs nodules", "Hétérogène"],
    "Scintigraphie",
    "Nodule hypersécrétant (adénome toxique) : TSH basse, nodule visible à l’échographie, hyperfixant à la scintigraphie avec parenchyme éteint (freiné par l’excès d’hormones) ; le goitre multinodulaire toxique donne une fixation hétérogène en damier ; Basedow : fixation homogène diffuse.",
    SFE, saisie=unique("+Goitre multinodulaire toxique", "Maladie de Basedow", "Thyroïdite subaiguë", "Adénome toxique")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("thyx-m-orb1", "242-05", "complications", "Orbitopathie menaçant la vision", "multiple", 5,
    "Orbitopathie dysthyroïdienne : complications menaçant la vision ?",
    ["Neuropathie optique", "Kératite d’exposition"],
    ["Apex", "Lagophtalmie"],
    "Urgence",
    "Deux complications menacent la vision : neuropathie optique compressive (muscles hypertrophiés à l’apex : baisse d’acuité, dyschromatopsie, déficit du champ visuel) et kératite d’exposition (lagophtalmie). Avis ophtalmologique urgent, bolus de corticoïdes IV, décompression orbitaire si échec ; arrêt du tabac indispensable.",
    CEEDMM, saisie=multiple("+Neuropathie optique", "+Kératite d’exposition", "Cataracte", "Décollement de rétine", "Glaucome aigu")))
C(Carte("thyx-m-orb2", "242-05", "prises-en-charge", "Neuropathie optique dysthyroïdienne", "single", 5,
    "Neuropathie optique dysthyroïdienne : traitement de première ligne ?",
    ["Bolus de corticoïdes"],
    ["Dyschromatopsie", "Apex"],
    "Urgence",
    "Neuropathie optique compressive : bolus de méthylprednisolone IV en urgence ; décompression orbitaire chirurgicale si échec à 1-2 semaines.",
    ETA, saisie=unique("+Bolus de corticoïdes", "Radiothérapie orbitaire différée", "Collyre bêtabloquant", "Iode radioactif")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("thyx-r-trak1", "242-07", "biologie", "Anticorps anti-récepteur de la TSH", "truefalse", 5,
    "Biologie de la maladie de Basedow : vrai ou faux ?",
    ["Évaluer"],
    ["Spécifique", "D’emblée"],
    "Biologie",
    "Anticorps anti-récepteurs de la TSH (TRAK) : spécifiques, très bonne sensibilité, dosage à faire d’emblée devant une hyperthyroïdie. Signes non spécifiques : leucopénie, cytolyse, hypercalcémie, baisse du cholestérol, intolérance au glucose.",
    SFE, saisie=vrai_faux("V TRAK dosés d’emblée | TRAK dosés après échec du traitement", "V Hypocholestérolémie possible | Hypercholestérolémie typique", "V Intolérance au glucose possible | Hypoglycémies typiques")))
C(Carte("thyx-r-iod1", "242-12", "maladies", "Hyperthyroïdie à l’iode", "match", 5,
    "Associer type d’hyperthyroïdie à l’amiodarone et caractéristique",
    ["Associer"],
    ["Iode", "Doppler"],
    "Iatrogène",
    "Amiodarone (très riche en iode) ou produits de contraste iodés : type 1 (surcharge iodée sur goitre ou Basedow latent, parenchyme vascularisé à l’échographie, traité par antithyroïdiens à forte dose) ; type 2 (thyroïdite destructrice, parenchyme non vascularisé, corticoïdes). La lévothyroxine en excès peut induire une thyrotoxicose factice (thyroglobuline basse).",
    SFE, saisie=appariement(("Type 1", "Parenchyme vascularisé"), ("Type 2", "Thyroïdite destructrice"), ("Thyrotoxicose factice", "Thyroglobuline basse"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("thyx-t-scin1", "242-08", "imagerie", "Scintigraphie et échographie thyroïdiennes", "truefalse", 4,
    "Imagerie de l’hyperthyroïdie : vrai ou faux ?",
    ["Évaluer"],
    ["Iode 123", "Doppler"],
    "Indications",
    "Scintigraphie (iode 123 ou technétium) : distingue hyperfixation (Basedow, nodule toxique) et hypofixation (thyroïdite, surcharge iodée) ; n’est pas nécessaire devant une maladie de Basedow évidente ; contre-indiquée pendant la grossesse et l’allaitement. L’échographie avec Doppler précise le volume, les nodules, l’hypervascularisation diffuse du Basedow.",
    SFE, saisie=vrai_faux("V Contre-indiquée pendant la grossesse | Recommandée pendant la grossesse", "V Inutile si Basedow évident | Indispensable devant un Basedow évident", "V Hypofixation si surcharge iodée | Hyperfixation si surcharge iodée")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("thyx-l-epi1", "242-02", "seuils", "Épidémiologie de l’hyperthyroïdie", "truefalse", 3,
    "Hyperthyroïdie : épidémiologie, vrai ou faux ?",
    ["Évaluer"],
    ["Thyroïde", "Femme"],
    "Épidémiologie",
    "Prévalence de l’hyperthyroïdie 0,5 à 2 %, avec une nette prédominance féminine. La maladie de Basedow prédomine chez la femme jeune (environ 5 à 10 femmes pour un homme) ; goitres multinodulaires toxiques et adénomes toxiques chez le sujet plus âgé, surtout dans les régions de carence iodée.",
    CEEDMM, saisie=vrai_faux("V Basedow chez la femme jeune | Basedow chez l’homme âgé", "V Nodules toxiques chez le sujet âgé | Nodules toxiques chez l’enfant", "V Prévalence 0,5 à 2 % | Prévalence 15 à 20 %")))
C(Carte("thyx-l-epi2", "242-02", "seuils", "Sex-ratio du Basedow", "unique", 3,
    "Maladie de Basedow : sex-ratio ?",
    ["5 à 10 femmes pour 1 homme"],
    ["Thyroïde", "Auto-immunité"],
    "Sex-ratio",
    "La maladie de Basedow prédomine chez la femme jeune : environ 5 à 10 femmes pour un homme.",
    CEEDMM, saisie=unique("+5 à 10 femmes pour 1 homme", "1 femme pour 1 homme", "2 hommes pour 1 femme", "50 femmes pour 1 homme")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("thyx-n2-def1", "242-01", "maladies", "Thyrotoxicose ou hyperthyroïdie", "truefalse", 3,
    "Thyrotoxicose et hyperthyroïdie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Thyroïde", "Définition"],
    "Définition",
    "Thyrotoxicose : manifestations liées à l’excès d’hormones thyroïdiennes dans les tissus, quelle qu’en soit l’origine. Hyperthyroïdie : hyperproduction par la thyroïde (Basedow, goitre multinodulaire toxique, nodule toxique). Thyrotoxicose sans hyperthyroïdie : thyroïdite (libération d’hormones stockées), prise d’hormones.",
    CEEDMM, saisie=vrai_faux("V Thyroïdite : thyrotoxicose sans hyperthyroïdie | Thyroïdite : hyperthyroïdie vraie", "V Nodule toxique : hyperthyroïdie | Nodule toxique : thyrotoxicose sans hyperproduction", "V Prise de lévothyroxine : thyrotoxicose | Prise de lévothyroxine : hyperthyroïdie")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("thyx-q2-cau1", "242-09", "etiologies", "Causes d’hyperthyroïdie", "match", 2,
    "Cause d’hyperthyroïdie et caractéristique : appariez.",
    ["Appariement"],
    ["Thyroïde", "Scintigraphie"],
    "Causes",
    "Trois causes les plus fréquentes : maladie de Basedow (auto-immune, anticorps anti-récepteur de la TSH, première cause chez le sujet jeune), goitre multinodulaire toxique (sujet âgé, souvent après une surcharge iodée), adénome toxique (nodule chaud avec extinction du parenchyme). Viennent ensuite les thyroïdites.",
    CEEDMM, saisie=appariement(("Basedow", "Anticorps anti-récepteur de la TSH"), ("Adénome toxique", "Nodule chaud extinctif"), ("Goitre multinodulaire toxique", "Sujet âgé après iode"))))

# --- couverture 2026-12 (vague 26) ---
C(Carte("thyx-r2-bas1", "242-10", "signes", "Maladie de Basedow : critères", "multiple", 3,
    "Thyrotoxicose : ce qui signe un Basedow ?",
    ["Orbitopathie", "Anticorps anti-récepteur de la TSH", "Goitre diffus vasculaire", "Hyperfixation diffuse"],
    ["Thyroïde", "Auto-immunité"],
    "Critères",
    "Diagnostic de maladie de Basedow : thyrotoxicose avec goitre diffus, homogène, élastique, vasculaire (souffle) et orbitopathie (rétraction palpébrale, exophtalmie). Les anticorps anti-récepteurs de la TSH (TRAK) confirment ; positifs, ils dispensent de scintigraphie, qui montre sinon une hyperfixation diffuse.",
    SFE, saisie=multiple("+Orbitopathie", "+Anticorps anti-récepteur de la TSH", "+Goitre diffus vasculaire", "+Hyperfixation diffuse", "Nodule unique hyperfixant", "Fixation effondrée")))

# --- couverture 2026-12 (vague 27) ---

# --- couverture 2026-12 (vague 32) ---
C(Carte("thyx-z2-io1", "242-09", "etiologies", "Hyperthyroïdie après surcharge iodée", "unique", 2,
    "Goitre multinodulaire : facteur déclenchant fréquent d’hyperthyroïdie ?",
    ["Surcharge iodée"],
    ["Thyroïde", "Iode"],
    "Déclenchant",
    "Les trois causes les plus fréquentes d’hyperthyroïdie sont la maladie de Basedow, le goitre multinodulaire toxique (souvent révélé après une surcharge iodée : produit de contraste, amiodarone) et l’adénome toxique. Viennent ensuite les thyroïdites (subaiguë de De Quervain, post-partum, iatrogènes).",
    SFE, saisie=unique("+Surcharge iodée", "Carence en sélénium", "Vaccination antigrippale", "Grossesse molaire")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("thyx-a3-int1", "242-06", "biologie", "Interférence de dosage thyroïdien", "unique", 3,
    "Profil TSH et T4 libre discordant, cliniquement euthyroïdien : hypothèse ?",
    ["Interférence de dosage"],
    ["Thyroïde", "Laboratoire"],
    "Discordance",
    "La TSH seule est le dosage de première intention ; ne pas doser pendant une pathologie aiguë sévère sans contexte. Un profil discordant (TSH normale ou élevée avec T4 libre élevée) évoque un adénome thyréotrope ou une résistance aux hormones, à distinguer d’une interférence de dosage (anticorps, biotine).",
    SFE, saisie=unique("+Interférence de dosage", "Hyperthyroïdie de Basedow", "Hypothyroïdie primaire fruste", "Thyroïdite du post-partum")))
C(Carte("thyx-a3-bas1", "242-10", "signes", "Basedow : orbitopathie", "multiple", 2,
    "Maladie de Basedow : signes spécifiques ?",
    ["Exophtalmie", "Myxœdème prétibial", "Rétraction palpébrale"],
    ["Thyroïde", "Auto-immun"],
    "Spécifiques",
    "Diagnostic de maladie de Basedow : thyrotoxicose, goitre diffus vasculaire, orbitopathie (exophtalmie, rétraction palpébrale), myxœdème prétibial ; anticorps anti-récepteur de la TSH positifs, ils dispensent de scintigraphie ; T4L et T3L pour suivre l’hyperthyroïdie.",
    SFE, saisie=multiple("+Exophtalmie", "+Myxœdème prétibial", "+Rétraction palpébrale", "Nodule thyroïdien unique chaud", "Tremblement fin des extrémités")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("thyx-b3-cat1", "242-04", "etiologies", "Crise thyrotoxique : déclenchants", "multiple", 2,
    "Tempête thyroïdienne : circonstances déclenchantes ?",
    ["Arrêt brutal des antithyroïdiens", "Iode radioactif", "Infection"],
    ["Thyroïde", "Urgence"],
    "Déclenchants",
    "Crise aiguë thyrotoxique (tempête thyroïdienne) : fièvre élevée, sueurs profuses, tachycardie extrême ou FA, agitation, confusion, troubles digestifs, insuffisance cardiaque ; déclenchée par une chirurgie, une infection, l’arrêt brutal des antithyroïdiens, l’iode radioactif ou une surcharge iodée ; traitement en réanimation.",
    CEEDMM, saisie=multiple("+Arrêt brutal des antithyroïdiens", "+Iode radioactif", "+Infection", "Introduction de lévothyroxine faible dose", "Repos au lit")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("thyx-c3-cyto1", "242-11", "biologie", "Nodule chaud : cytoponction", "unique", 2,
    "Nodule hyperfixant à la scintigraphie : cytoponction ?",
    ["Non nécessaire"],
    ["Thyroïde", "Nodule"],
    "Cytoponction",
    "Adénome toxique : nodule visible à l’échographie, hyperfixant à la scintigraphie, reste du parenchyme freiné par l’excès d’hormones (éteint), TSH basse, thyrotoxicose sans orbitopathie, TRAK négatifs ; la cytoponction n’est pas nécessaire (risque de cancer très faible) ; Basedow : fixation homogène diffuse ; thyroïdite : scintigraphie blanche.",
    SFE, saisie=unique("+Non nécessaire", "À faire en première intention", "Seulement si le nodule fait 5 mm", "À faire avant la scintigraphie")))
C(Carte("thyx-c3-defin1", "242-01", "maladies", "Thyrotoxicose sans hyperthyroïdie", "multiple", 2,
    "Thyrotoxicose sans hyperthyroïdie : causes ?",
    ["Thyroïdite subaiguë", "Prise excessive de lévothyroxine", "Thyroïdite du post-partum"],
    ["Thyroïde", "Hormones"],
    "Causes",
    "La thyrotoxicose désigne l’ensemble des manifestations liées à l’excès d’hormones thyroïdiennes, quelle qu’en soit l’origine ; l’hyperthyroïdie est l’hyperfonctionnement de la glande (Basedow, goitre multinodulaire toxique, adénome toxique) ; thyrotoxicose sans hyperthyroïdie : thyroïdites (libération d’hormones stockées, scintigraphie blanche), surcharge iodée de type 2, prise excessive de lévothyroxine.",
    CEEDMM, saisie=multiple("+Thyroïdite subaiguë", "+Prise excessive de lévothyroxine", "+Thyroïdite du post-partum", "Maladie de Basedow", "Adénome toxique")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("thyx-e3-orb1", "242-05", "signes", "Orbitopathie : neuropathie optique", "multiple", 3,
    "Neuropathie optique dysthyroïdienne : signes d’alerte ?",
    ["Dyschromatopsie", "Baisse d’acuité visuelle", "Déficit pupillaire afférent"],
    ["Œil", "Thyroïde"],
    "Signes",
    "Complications de l’orbitopathie dysthyroïdienne : neuropathie optique compressive (baisse d’acuité, dyschromatopsie, déficit du champ visuel, déficit pupillaire afférent), kératite d’exposition (lagophtalmie), diplopie ; urgence : bolus de corticoïdes, décompression orbitaire si échec ; arrêt du tabac.",
    CEEDMM, saisie=multiple("+Dyschromatopsie", "+Baisse d’acuité visuelle", "+Déficit pupillaire afférent", "Larmoiement au vent", "Œdème palpébral modéré")))
C(Carte("thyx-e3-bio1", "242-07", "biologie", "Basedow : biologie non spécifique", "multiple", 2,
    "Hyperthyroïdie : anomalies biologiques non spécifiques ?",
    ["Leuconeutropénie", "Hypocholestérolémie", "Hypercalcémie modérée"],
    ["Thyroïde", "Sang"],
    "Biologie",
    "Maladie de Basedow : biologie spécifique : anticorps anti-récepteurs de la TSH (TRAK) ; non spécifique : TSH effondrée, T4L et T3L élevées, leuconeutropénie, hypercalcémie modérée, élévation des enzymes hépatiques, baisse du cholestérol, intolérance au glucose.",
    SFE, saisie=multiple("+Leuconeutropénie", "+Hypocholestérolémie", "+Hypercalcémie modérée", "Hyperkaliémie", "Hypercholestérolémie")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("thyx-f3-iode1", "242-09", "etiologies", "Hyperthyroïdie : causes iatrogènes", "multiple", 2,
    "Hyperthyroïdie : causes médicamenteuses ?",
    ["Amiodarone", "Produit de contraste iodé", "Surdosage en lévothyroxine"],
    ["Thyroïde", "Médicament"],
    "Iatrogènes",
    "Trois causes les plus fréquentes d’hyperthyroïdie : maladie de Basedow (anticorps anti-récepteurs de la TSH), goitre multinodulaire toxique (sujet âgé, souvent déclenché par une surcharge iodée), adénome toxique (nodule hyperfixant, extinction du reste) ; autres : thyroïdites (subaiguë de De Quervain, du post-partum), iatrogènes (amiodarone, produits de contraste iodés, interféron, immunothérapies, surdosage en lévothyroxine).",
    SFE, saisie=multiple("+Amiodarone", "+Produit de contraste iodé", "+Surdosage en lévothyroxine", "Propylthiouracile", "Carbimazole")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("thyx-g3-ats1", "242-10", "medicaments", "Antithyroïdiens : agranulocytose", "truefalse", 2,
    "Antithyroïdiens de synthèse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Thyroïde", "Médicaments"],
    "Surveillance",
    "Maladie de Basedow : antithyroïdiens de synthèse (thiamazole, carbimazole ; PTU au 1er trimestre de grossesse) 12 à 18 mois ; effets : agranulocytose (NFS avant et pendant les premiers mois, NFS en urgence si fièvre ou angine), hépatotoxicité ; bêtabloquant symptomatique ; alternatives : iode 131, chirurgie.",
    SFE, saisie=vrai_faux("V NFS urgente si fièvre ou angine | NFS inutile si fièvre ou angine", "V Durée de 12 à 18 mois | Durée de 15 jours", "F Contre-indiqués en cas de Basedow | Traitement de première ligne du Basedow")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("thyx-h3-nod1", "242-11", "imagerie", "Nodule toxique : scintigraphie", "unique", 2,
    "Nodule toxique : aspect scintigraphique ?",
    ["Nodule chaud avec parenchyme freiné"],
    ["Thyroïde", "Scintigraphie"],
    "Scintigraphie",
    "Nodule toxique : thyrotoxicose sans orbitopathie, TRAK négatifs, nodule visible à l’échographie ; scintigraphie : nodule hyperfixant (chaud), reste du parenchyme freiné par l’excès d’hormones ; risque de cancer très faible, la cytoponction n’est pas nécessaire ; Basedow : fixation homogène diffuse ; goitre multinodulaire toxique : fixation hétérogène en damier.",
    SFE, saisie=unique("+Nodule chaud avec parenchyme freiné", "Fixation homogène diffuse", "Nodule froid avec parenchyme actif", "Absence de fixation sur l’ensemble de la glande")))
C(Carte("thyx-h3-tsh1", "242-06", "biologie", "Dosages thyroïdiens : interprétation", "truefalse", 2,
    "Interprétation des dosages thyroïdiens : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Thyroïde", "Hormones"],
    "Interprétation",
    "La TSH seule est le dosage de première intention ; si anormale on dose la T4L (parfois la T3L isolément) ; TSH basse et T4L élevée = hyperthyroïdie périphérique avérée ; un profil discordant (TSH normale ou haute avec T4L élevée) fait évoquer un adénome thyréotrope ou une résistance aux hormones thyroïdiennes ; ne pas doser pendant une pathologie aiguë sévère sans contexte.",
    CEEDMM, saisie=vrai_faux("V TSH seule en première intention | TSH, T4L et T3L en première intention", "V Éviter le dosage en pathologie aiguë sévère | Doser en priorité en pathologie aiguë sévère", "F TSH normale avec T4L haute : profil cohérent | TSH normale avec T4L haute : profil discordant")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("thyx-m3-eti1", "242-09", "etiologies", "Hyperthyroïdie : causes", "match", 2,
    "Associer chaque cause d’hyperthyroïdie à son trait",
    ["Appariement"],
    ["Hormone", "Cause"],
    "Étiologies",
    "Les trois causes les plus fréquentes d’hyperthyroïdie : maladie de Basedow (auto-immune, femme jeune, goitre diffus, orbitopathie, TRAK), goitre multinodulaire toxique (sujet âgé), adénome toxique (nodule chaud avec extinction du parenchyme) ; viennent ensuite les thyroïdites (subaiguë de De Quervain douloureuse, post-partum, silencieuse) et les causes iatrogènes (amiodarone, iode, interféron).",
    SFE, saisie=appariement(("Basedow", "Orbitopathie"), ("Adénome toxique", "Extinction du parenchyme"), ("De Quervain", "Thyroïde douloureuse"), ("Amiodarone", "Iatrogène"))))
C(Carte("thyx-m3-bas1", "242-10", "biologie", "Basedow : diagnostic", "truefalse", 2,
    "Diagnostic de maladie de Basedow : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Thyroïde", "Anticorps"],
    "Basedow",
    "Diagnostic de maladie de Basedow : hyperthyroïdie (TSH effondrée, T4 libre élevée), goitre diffus vasculaire, orbitopathie (rétraction palpébrale, exophtalmie) ; anticorps anti-récepteur de la TSH (TRAK) positifs : ils dispensent de scintigraphie, qui montre sinon une hyperfixation diffuse ; traitement : antithyroïdiens de synthèse (PTU au 1er trimestre de grossesse), dosages répétés de T4 libre pour suivre l’hyperthyroïdie car la TSH reste basse pendant les premiers mois.",
    SFE, saisie=vrai_faux("V TRAK positifs dispensant de scintigraphie | TRAK positifs imposant une scintigraphie", "V Suivi par T4 libre les premiers mois | Suivi par la TSH les premiers mois", "F Scintigraphie : hypofixation diffuse | Scintigraphie : hyperfixation diffuse")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("thyx-o3-bas1", "242-10", "biologie", "Maladie de Basedow : diagnostic", "truefalse", 2,
    "Maladie de Basedow : critères diagnostiques, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Thyroïde", "Anticorps"],
    "Diagnostic",
    "Diagnostic de maladie de Basedow : hyperthyroïdie (TSH effondrée, T4 libre élevée) avec goitre diffus vasculaire, orbitopathie (exophtalmie, rétraction palpébrale) ou anticorps anti-récepteur de la TSH (TRAK) positifs ; scintigraphie (fixation diffuse et homogène) seulement si doute ; traitement : bêtabloquant symptomatique, antithyroïdiens de synthèse (PTU au 1er trimestre de grossesse) ; dosages répétés de T4 libre pour suivre l’hyperthyroïdie car la TSH reste basse pendant les premiers mois.",
    SFE, saisie=vrai_faux("V Anticorps anti-récepteur de la TSH | Anticorps anti-thyroglobuline diagnostiques", "V Scintigraphie si doute | Scintigraphie indispensable", "F Suivi initial par la TSH | Suivi initial par la T4 libre")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("thyx-q3-t41", "242-10", "biologie", "Basedow : suivi biologique", "unique", 2,
    "Basedow sous antithyroïdiens : dosage de suivi les premiers mois ?",
    ["T4 libre"],
    ["Thyroïde", "Suivi"],
    "Suivi",
    "Maladie de Basedow : thyrotoxicose avec goitre diffus, signes oculaires, anticorps anti-récepteur de la TSH ; traitement : antithyroïdiens de synthèse (PTU au 1er trimestre de grossesse), bêtabloquant symptomatique ; suivi par dosages répétés de T4 libre car la TSH reste basse pendant plusieurs semaines ; surveillance de la NFS (agranulocytose).",
    SFE, saisie=unique("+T4 libre", "TSH seule", "Anticorps anti-TPO", "Thyroglobuline")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("thyx-r3-trak1", "242-10", "biologie", "Basedow : anticorps", "unique", 2,
    "Maladie de Basedow : anticorps confirmant le diagnostic ?",
    ["Anti-récepteur de la TSH"],
    ["Thyroïde", "Auto-immunité"],
    "TRAK",
    "Maladie de Basedow : hyperthyroïdie (TSH effondrée, T4 libre élevée) avec goitre diffus, orbitopathie, anticorps anti-récepteur de la TSH (TRAK) positifs ; traitement par antithyroïdiens de synthèse (PTU au 1er trimestre de grossesse) et bêtabloquant symptomatique, suivi par dosages répétés de T4 libre car la TSH reste basse pendant plusieurs semaines.",
    CEEDMM, saisie=unique("+Anti-récepteur de la TSH", "Anti-thyroperoxydase isolés à titre faible", "Antithyroglobuline", "Anticalcitonine")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("thyx-t3-cut1", "242-03", "signes", "Thyrotoxicose : peau et règles", "multiple", 2,
    "Thyrotoxicose : signes cutanés et gynécologiques ?",
    ["Mains chaudes et moites", "Troubles des règles"],
    ["Thyroïde", "Peau"],
    "Signes",
    "Signes cliniques de thyrotoxicose : troubles cardiovasculaires (tachycardie, fibrillation atriale), amaigrissement malgré un appétit conservé, thermophobie, mains chaudes et moites, tremblement fin, diarrhée motrice, nervosité, amyotrophie, troubles des règles.",
    SFE, saisie=multiple("+Mains chaudes et moites", "+Troubles des règles", "Peau sèche et froide", "Prise de poids")))
C(Carte("thyx-t3-bas1", "242-11", "imagerie", "Fixation homogène diffuse", "unique", 2,
    "Scintigraphie : fixation homogène et diffuse, TSH effondrée : diagnostic ?",
    ["Maladie de Basedow"],
    ["Thyroïde", "Scintigraphie"],
    "Diagnostic",
    "Nodule hypersécrétant : TSH basse, nodule visible à l’échographie, scintigraphie avec fixation du nodule et extinction du reste du parenchyme (adénome toxique, risque de cancer très faible) ; fixation homogène diffuse : maladie de Basedow ; fixation hétérogène en damier : goitre multinodulaire toxique ; scintigraphie blanche : thyroïdite.",
    SFE, saisie=unique("+Maladie de Basedow", "Adénome toxique", "Thyroïdite subaiguë", "Goitre multinodulaire toxique")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("thyx-u3-bb1", "242-13", "medicaments", "Hyperthyroïdie : traitement symptomatique", "unique", 2,
    "Hyperthyroïdie : traitement symptomatique immédiat des signes adrénergiques ?",
    ["Propranolol"],
    ["Thyroïde", "Cœur"],
    "Traitement",
    "Traitement de l’hyperthyroïdie : bêtabloquant non cardiosélectif (propranolol) pour les signes adrénergiques, repos ; antithyroïdiens de synthèse (Basedow : 12 à 18 mois) avec surveillance de l’hémogramme (agranulocytose : NFS si fièvre ou angine) ; iode radioactif ou chirurgie selon la cause ; contraception sous ATS.",
    SFE, saisie=unique("+Propranolol", "Lévothyroxine", "Iode radioactif en urgence", "Corticoïdes au long cours")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("thyx-ov1-scin", "242-08", "imagerie", "Hyperthyroïdie : imagerie fonctionnelle", "unique", 3,
    "Hyperthyroïdie, anticorps anti-récepteurs de la TSH négatifs : imagerie fonctionnelle à réaliser ?",
    ["Scintigraphie"],
    ["Nodule toxique", "Fixation"],
    "TRAK négatifs",
    "Hyperthyroïdie : si la maladie de Basedow n’est pas évidente (pas d’orbitopathie, anticorps anti-récepteurs de la TSH négatifs), la scintigraphie thyroïdienne (iode 123 ou technétium) distingue les causes hyperfixantes (nodule toxique, goitre multinodulaire toxique) des causes non fixantes (thyroïdite, surcharge iodée) ; l’échographie précise la morphologie.",
    SFE, saisie=unique("+Scintigraphie", "TEP-scanner", "IRM hypophysaire", "Scanner cervical")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-242-01", "242-03", "signes", "Hyperthyroïdie", "unique", 5,
    "Hyperthyroïdie du sujet âgé : présentation trompeuse ?",
    ["Apathique"],
    ["FA, amaigrissement", "Peu de signes"],
    "Sémiologie",
    "Le sujet âgé peut n’avoir qu’une FA, un amaigrissement ou une asthénie.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Apathique", "Agitée", "Boulimique", "Fébrile")))
C(Carte("v70-242-02", "242-04", "prises-en-charge", "Crise thyrotoxique", "unique", 5,
    "Crise aiguë thyrotoxique : lieu de prise en charge ?",
    ["Réanimation"],
    ["Mortalité 10-20 %", "Multi-traitements"],
    "Repère",
    "ATS à forte dose, iode après, propranolol, corticoïdes, refroidissement.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Réanimation", "Service de rééducation", "Consultation", "Maison de repos")))
C(Carte("v70-242-03", "242-12", "etiologies", "Hyperthyroïdie", "unique", 5,
    "Médicament riche en iode donnant hypo et hyperthyroïdie ?",
    ["Amiodarone"],
    ["75 mg d’iode par comprimé", "TSH semestrielle"],
    "Étiologie",
    "TSH avant, puis tous les 6 mois pendant et un an après l’arrêt.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Amiodarone", "Aspirine", "Lévothyroxine", "Ramipril")))
C(Carte("v70-242-04", "242-13", "medicaments", "Hyperthyroïdie", "unique", 5,
    "Basedow et grossesse au 1er trimestre : antithyroïdien préféré ?",
    ["Propylthiouracile"],
    ["Tératogénicité", "Hépatotoxicité"],
    "Traitement",
    "PTU au 1er trimestre ; carbimazole : aplasie du cuir chevelu ; iode 131 interdit.",
    ("SFE · Consensus sur la prise en charge de la maladie de Basedow, Ann Endocrinol 2016;77:621-30", "https://doi.org/10.1016/j.ando.2016.10.001"), saisie=unique("+Propylthiouracile", "Perchlorate", "Thiamazole", "Carbimazole à forte dose")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-242-05", "242-03", "signes", "Hyperthyroïdie", "unique", 5,
    "Hyperthyroïdie : quel signe palpébral de rétraction ?",
    ["Asynergie oculopalpébrale"],
    ["Regard brillant", "Regard vers le bas"],
    "Sémiologie",
    "Elle s’observe dans toute hyperthyroïdie ; l’exophtalmie est propre au Basedow.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Asynergie oculopalpébrale", "Myokymie", "Chalazion", "Entropion")))
C(Carte("v70-242-06", "242-04", "medicaments", "Crise thyrotoxique", "unique", 7,
    "Crise thyrotoxique : quel bêtabloquant choisir ?",
    ["Propranolol"],
    ["Non cardiosélectif", "Freine la conversion de T4 en T3"],
    "Traitement",
    "Associé à antithyroïdien, corticoïde et iode après une heure.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Propranolol", "Aténolol", "Sotalol", "Bisoprolol")))
C(Carte("v70-242-07", "242-04", "scores", "Crise thyrotoxique", "unique", 7,
    "Quel score évalue la probabilité de crise thyrotoxique ?",
    ["Burch et Wartofsky"],
    ["≥ 45 points", "Température, conscience, FC"],
    "Évaluation",
    "Mortalité de 10 à 20 % même traitée.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Burch et Wartofsky", "Glasgow", "Ranson", "Alvarado")))
C(Carte("v70-242-08", "242-06", "biologie", "Hyperthyroïdie", "unique", 6,
    "Hyperthyroïdie sans goitre, scintigraphie blanche, thyroglobuline basse : quelle cause ?",
    ["Prise cachée d’hormones"],
    ["Thyrotoxicose factice", "Régime amaigrissant"],
    "Biologie",
    "La thyroglobuline est haute dans les autres scintigraphies blanches.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Prise cachée d’hormones", "Basedow", "Adénome toxique", "Thyroïdite subaiguë")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-242-09", "242-01", "biologie", "Hyperthyroïdie", "unique", 6,
    "Hyperthyroïdie fruste : quel profil hormonal ?",
    ["TSH basse, T4 normale"],
    ["Infraclinique", "Risque de FA"],
    "Biologie",
    "À contrôler avant de traiter.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+TSH basse, T4 normale", "TSH haute, T4 basse", "TSH haute, T4 haute", "TSH normale, T4 basse")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-242-10", "242-03", "signes", "Hyperthyroïdie", "unique", 7,
    "Hyperthyroïdie de l’homme : quel signe mammaire ?",
    ["Gynécomastie"],
    ["SHBG élevée", "Œstrogènes relatifs"],
    "Sémiologie",
    "Elle régresse avec l’euthyroïdie.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Gynécomastie", "Écoulement sanglant", "Mamelon ombiliqué", "Rétraction")))
C(Carte("v70-242-11", "242-06", "biologie", "Hyperthyroïdie", "unique", 7,
    "TSH basse au premier trimestre, T4 normale : quelle hormone en cause ?",
    ["hCG"],
    ["Effet sur le récepteur de la TSH", "Vomissements"],
    "Biologie",
    "Retour à la normale vers 14-18 SA.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+hCG", "Prolactine", "Progestérone", "Ocytocine")))
C(Carte("v70-242-12", "242-11", "mecanismes", "Nodule toxique", "unique", 8,
    "Adénome toxique : quel récepteur est muté ?",
    ["Récepteur de la TSH"],
    ["Activation permanente", "AMPc"],
    "Mécanisme",
    "La mutation est somatique, limitée au nodule.",
    ("SFE · Consensus sur la prise en charge de la maladie de Basedow, Ann Endocrinol 2016;77:621-30", "https://doi.org/10.1016/j.ando.2016.10.001"), saisie=unique("+Récepteur de la TSH", "Récepteur de l’insuline", "RET", "Récepteur du calcium")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-242-13", "242-01", "signes", "Hyperthyroïdie", "unique", 7,
    "Thyrotoxicose sans hyperfonctionnement : que montre la scintigraphie ?",
    ["Fixation blanche"],
    ["Prise d’hormones, thyroïdite", "Iode non capté"],
    "Sémiologie",
    "Maladie de Basedow : diffuse.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Fixation blanche", "Fixation diffuse", "Nodule chaud", "Damier")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-242-14", "242-08", "imagerie", "Hyperthyroïdie", "unique", 7,
    "Scintigraphie blanche et VS élevée, cou douloureux : quel diagnostic ?",
    ["Thyroïdite subaiguë"],
    ["De Quervain", "Après une virose"],
    "Imagerie",
    "AINS ou corticoïdes.",
    ("SFE · Consensus sur la prise en charge de la maladie de Basedow, Ann Endocrinol 2016;77:621-30", "https://doi.org/10.1016/j.ando.2016.10.001"), saisie=unique("+Thyroïdite subaiguë", "Cancer anaplasique", "Adénome toxique", "Thyroïdite d’Hashimoto")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-242-15", "242-02", "sante-publique", "Hyperthyroïdie", "unique", 7,
    "Basedow : quel facteur aggrave l’atteinte des yeux ?",
    ["Tabac"],
    ["Après iode 131 aussi", "Arrêt impératif"],
    "Risque",
    "Sélénium si forme légère.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Tabac", "Alcool", "Sel", "Sport")))
C(Carte("v71-242-01", "242-03", "signes", "Paupière en retard", "unique", 6,
    "Que devient la paupière quand l’hyperthyroïdien regarde vers le bas ?",
    ["Asynergie oculopalpébrale"],
    ["Rétraction", "Signe de l’excès d’hormone"],
    "Signe",
    "Il existe dans toute thyrotoxicose, contrairement à l’exophtalmie.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Asynergie oculopalpébrale", "Ptosis", "Blépharospasme", "Ectropion")))
C(Carte("v71-242-02", "242-03", "signes", "Seins de l’homme", "unique", 5,
    "Quelle augmentation du sein accompagne l’hyperthyroïdie masculine ?",
    ["Gynécomastie"],
    ["Hyperthyroïdie, amaigrissement", "SHBG augmentée"],
    "Signe",
    "La glande est ferme, centrée sur l’aréole, souvent double.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Gynécomastie", "Galactorrhée sanglante", "Rétraction du mamelon", "Nodule dur")))
C(Carte("v71-242-03", "242-03", "signes", "Vieillard ralenti", "unique", 6,
    "Quelle forme d’hyperthyroïdie simule une dépression du sujet âgé ?",
    ["Forme apathique"],
    ["Amaigrissement, fibrillation", "TSH"],
    "Forme",
    "Le cœur ou l’amaigrissement parle souvent seul.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Forme apathique", "Forme agitée", "Forme goitreuse", "Forme fébrile")))
C(Carte("v71-242-04", "242-13", "medicaments", "Calmer le cœur en attendant", "unique", 1,
    "Basedow, 130 battements et tremblement : que prescrire dès aujourd’hui ?",
    ["Propranolol"],
    ["Contre-indiqué dans l’asthme", "Bloque aussi la conversion en T3"],
    "Médicament",
    "Il est arrêté une fois l’euthyroïdie obtenue.",
    ("SFE · Consensus sur la prise en charge de la maladie de Basedow, Ann Endocrinol 2016;77:621-30", "https://doi.org/10.1016/j.ando.2016.10.001"), saisie=unique("+Propranolol", "Digoxine", "Vérapamil IV", "Lévothyroxine")))
C(Carte("v71-242-05", "242-13", "medicaments", "Avant dix semaines d’aménorrhée", "unique", 3,
    "Test de grossesse positif chez une femme avec un Basedow actif : quel antithyroïdien ?",
    ["Propylthiouracile"],
    ["Hépatotoxicité", "Dose minimale"],
    "Antithyroïdien",
    "Le carbimazole expose à l’aplasie du cuir chevelu.",
    ("SFE · Consensus sur la prise en charge de la maladie de Basedow, Ann Endocrinol 2016;77:621-30", "https://doi.org/10.1016/j.ando.2016.10.001"), saisie=unique("+Propylthiouracile", "Carbimazole", "Iode radioactif 131", "Perchlorate")))
C(Carte("v71-242-06", "242-04", "prises-en-charge", "Pas en service ordinaire", "unique", 2,
    "40 °C, FA rapide, délire, T4 effondrant l’automate : où admettre ce patient ?",
    ["Réanimation"],
    ["Mortalité de 10 à 20 %", "Scope"],
    "Lieu",
    "La mortalité dépasse 10 % même traitée.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Réanimation", "Hôpital de jour", "Médecine polyvalente", "Domicile avec infirmière")))
C(Carte("v71-242-07", "242-04", "medicaments", "Un bêtabloquant à double effet", "unique", 3,
    "Tachycardie d’une tempête thyroïdienne : quelle molécule freine aussi la conversion de T4 ?",
    ["Propranolol"],
    ["Non cardiosélectif", "5’-désiodase"],
    "Molécule",
    "Il diminue la conversion périphérique de T4 en T3.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Propranolol", "Bisoprolol", "Aténolol", "Carvédilol")))
C(Carte("v71-242-08", "242-04", "scores", "Des points contre l’orage", "unique", 5,
    "Fièvre, conscience, cœur et digestif cotés dans l’hyperthyroïdie grave : quel score ?",
    ["Burch et Wartofsky"],
    ["Plus de 45 points", "Tempête thyroïdienne"],
    "Score",
    "Au-delà de 45 points, le diagnostic est très probable.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Burch et Wartofsky", "Glasgow et Blatchford", "Mayo et Truelove", "Child et Pugh")))
C(Carte("v71-242-09", "242-11", "maladies", "Des yeux trop grands", "unique", 1,
    "Hyperthyroïdie avec exophtalmie et TRAK positifs : quelle cause ?",
    ["Maladie de Basedow"],
    ["Goitre vasculaire", "Myxœdème prétibial"],
    "Cause",
    "Le tabac aggrave l’atteinte des yeux.",
    ("SFE · Consensus sur la prise en charge de la maladie de Basedow, Ann Endocrinol 2016;77:621-30", "https://doi.org/10.1016/j.ando.2016.10.001"), saisie=unique("+Maladie de Basedow", "Thyroïdite subaiguë de De Quervain", "Goitre endémique", "Adénome toxique")))
C(Carte("v71-242-10", "242-11", "mecanismes", "La serrure et la fausse clé", "unique", 2,
    "TRAK : contre quel récepteur ces anticorps sont-ils dirigés ?",
    ["Récepteur de la TSH"],
    ["Stimulation permanente", "Passage placentaire"],
    "Récepteur",
    "Ils peuvent provoquer une hyperthyroïdie néonatale.",
    ("SFE · Consensus sur la prise en charge de la maladie de Basedow, Ann Endocrinol 2016;77:621-30", "https://doi.org/10.1016/j.ando.2016.10.001"), saisie=unique("+Récepteur de la TSH", "Transporteur de l’iode", "Thyroperoxydase", "Récepteur de la TRH")))
C(Carte("v71-242-11", "242-11", "imagerie", "L’isotope tranche", "unique", 1,
    "Hyperhormonémie sans TRAK : quel examen isotopique distingue Basedow et thyrotoxicose destructrice ?",
    ["Scintigraphie thyroïdienne"],
    ["Iode 123 ou technétium", "Fixation blanche ou diffuse"],
    "Examen",
    "Une fixation effondrée évoque une inflammation ou une surcharge en iode.",
    ("SFE · Consensus sur la prise en charge de la maladie de Basedow, Ann Endocrinol 2016;77:621-30", "https://doi.org/10.1016/j.ando.2016.10.001"), saisie=unique("+Scintigraphie thyroïdienne", "Échographie du cou au Doppler", "Scanner cervical", "TEP au FDG")))
C(Carte("v71-242-12", "242-11", "maladies", "Un vieux goitre se réveille", "unique", 2,
    "Cou bosselé depuis trente ans, FA et TSH effondrée : quel diagnostic ?",
    ["Goitre multinodulaire toxique"],
    ["Injection d’iode déclenchante", "Fixation hétérogène"],
    "Diagnostic",
    "Un scanner injecté peut le déclencher.",
    ("SFE · Consensus sur la prise en charge de la maladie de Basedow, Ann Endocrinol 2016;77:621-30", "https://doi.org/10.1016/j.ando.2016.10.001"), saisie=unique("+Goitre multinodulaire toxique", "Thyroïdite de Hashimoto débutante", "Maladie de Basedow", "Cancer vésiculaire")))
C(Carte("v71-242-13", "242-03", "signes", "Un cœur pressé", "unique", 1,
    "Excès d’hormones thyroïdiennes : quel rythme cardiaque observe-t-on le plus ?",
    ["Tachycardie sinusale"],
    ["Persiste au repos et la nuit", "Propranolol"],
    "Signe",
    "Elle persiste au repos et la nuit.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Tachycardie sinusale", "Bloc auriculoventriculaire", "Fibrillation ventriculaire", "Rythme jonctionnel lent")))
C(Carte("v71-242-14", "242-01", "mecanismes", "Une glande qui se vide", "unique", 2,
    "Cou douloureux après un rhume, TSH effondrée : d’où viennent les hormones en excès ?",
    ["Lyse des vésicules"],
    ["Stock libéré dans le sang", "Hypothyroïdie ensuite"],
    "Mécanisme",
    "Les antithyroïdiens de synthèse sont donc inutiles.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Lyse des vésicules", "Synthèse accrue par des anticorps", "Nodule autonome", "Surdosage en lévothyroxine")))
C(Carte("v71-242-15", "242-01", "biologie", "Un excès discret", "unique", 1,
    "Hyperthyroïdie infraclinique : que montre la prise de sang ?",
    ["TSH basse, T4 normale"],
    ["Risque de fibrillation atriale", "Peu de symptômes"],
    "Profil",
    "Le risque de fibrillation atriale augmente après 65 ans.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+TSH basse, T4 normale", "TSH haute, T4 basse", "TSH haute, T4 haute", "TSH basse, T4 basse")))
C(Carte("v71-242-16", "242-01", "imagerie", "La thyroïde invisible", "unique", 2,
    "Prise cachée de lévothyroxine : quel aspect scintigraphique ?",
    ["Fixation blanche"],
    ["Iode non capté", "Thyroglobuline basse"],
    "Aspect",
    "La glande est au repos et ne capte pas l’iode.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Fixation blanche", "Fixation en damier", "Foyer unique intense", "Fixation diffuse et homogène")))
C(Carte("v71-242-17", "242-02", "sante-publique", "Une personne sur cent", "unique", 2,
    "Population adulte : combien ont une thyroïde trop active ?",
    ["Environ 1 %"],
    ["Femmes surtout", "Basedow et nodules"],
    "Prévalence",
    "Elle touche surtout les femmes.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Environ 1 %", "Environ 0,01 %", "Environ 12 %", "Environ 25 %")))
C(Carte("v71-242-18", "242-02", "etiologies", "Des yeux qui n’aiment pas la fumée", "unique", 1,
    "Exophtalmie de Basedow : quelle habitude faut-il arrêter pour la limiter ?",
    ["Tabac"],
    ["Moins bonne réponse au traitement", "Iode 131 également"],
    "Facteur",
    "Il diminue aussi la réponse au traitement.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Tabac", "Café", "Sport intense", "Lecture prolongée")))
C(Carte("v71-242-19", "242-02", "sante-publique", "Une maladie de femmes", "unique", 3,
    "Basedow : combien de femmes atteintes pour un homme ?",
    ["5 à 10 pour 1"],
    ["Maladie auto-immune", "Pic entre 40 et 60 ans"],
    "Rapport",
    "Le pic se situe entre 40 et 60 ans.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+5 à 10 pour 1", "1 pour 1", "2 pour 3", "1 pour 5")))
C(Carte("v71-242-20", "242-03", "signes", "Se relever sans les mains", "unique", 2,
    "Thyrotoxicose : que traduit le signe du tabouret ?",
    ["Une amyotrophie proximale"],
    ["Quadriceps", "Perte musculaire"],
    "Signification",
    "Il régresse avec le retour à l’euthyroïdie.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Une amyotrophie proximale", "Une arthrose de hanche", "Un vertige", "Une hypotension")))
C(Carte("v71-242-21", "242-03", "signes", "La poignée de main", "unique", 1,
    "Thyrotoxicose : quel signe cutané au premier contact ?",
    ["Des mains chaudes et moites"],
    ["Thermophobie", "Vasodilatation"],
    "Signe",
    "Les règles deviennent parfois rares.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Des mains chaudes et moites", "Des mains froides et sèches", "Des ongles en cuillère", "Une peau épaissie et jaune")))
C(Carte("v71-242-22", "242-06", "maladies", "Une hypophyse trop bavarde", "unique", 7,
    "T4L haute, TSH à 4, masse sellaire : quelle tumeur ?",
    ["Un adénome thyréotrope"],
    ["Sécrétion inappropriée", "IRM"],
    "Tumeur",
    "Le diagnostic différentiel est la résistance aux hormones thyroïdiennes.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Un adénome thyréotrope", "Un adénome corticotrope", "Un craniopharyngiome", "Un adénome somatotrope")))
C(Carte("v71-242-23", "242-06", "etiologies", "Maigrir en cachette", "unique", 7,
    "Thyrotoxicose factice : quelle est son origine ?",
    ["Une prise cachée d’hormones"],
    ["Fixation nulle", "Thyroglobuline effondrée"],
    "Origine",
    "Dans la thyroïdite, la thyroglobuline est au contraire élevée.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Une prise cachée d’hormones", "Une surcharge iodée", "Une thyroïdite virale", "Un goitre ovarien")))
C(Carte("v71-242-24", "242-06", "biologie", "L’hormone oubliée", "unique", 6,
    "Goitre nodulaire, palpitations, TSH < 0,01 et thyroxine normale : que mesurer ensuite ?",
    ["La T3 libre"],
    ["Nodule toxique", "Hyperthyroïdie infraclinique"],
    "Dosage",
    "Une élévation isolée traduit une sécrétion préférentielle.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+La T3 libre", "La thyroglobuline", "La calcitonine", "La parathormone")))
C(Carte("v71-242-25", "242-08", "maladies", "Un cou douloureux après un rhume", "unique", 7,
    "Cou douloureux, fièvre, scintigraphie blanche : quelle thyroïdite ?",
    ["Thyroïdite subaiguë"],
    ["De Quervain", "VS très élevée"],
    "Thyroïdite",
    "Les AINS ou la corticothérapie calment la douleur.",
    ("SFE · Consensus sur la prise en charge de la maladie de Basedow, Ann Endocrinol 2016;77:621-30", "https://doi.org/10.1016/j.ando.2016.10.001"), saisie=unique("+Thyroïdite subaiguë", "Thyroïdite de Hashimoto", "Thyroïdite du post-partum", "Thyroïdite de Riedel")))
C(Carte("v71-242-26", "242-07", "biologie", "Pas seulement la thyroïde", "unique", 5,
    "Maladie de Basedow : quelle anomalie lipidique est possible ?",
    ["Hypocholestérolémie"],
    ["Catabolisme accéléré", "Glycémie parfois haute"],
    "Anomalie",
    "L’hypothyroïdie donne le tableau inverse.",
    ("SFE · Consensus sur la prise en charge de la maladie de Basedow, Ann Endocrinol 2016;77:621-30", "https://doi.org/10.1016/j.ando.2016.10.001"), saisie=unique("+Hypocholestérolémie", "Hypertriglycéridémie majeure", "Élévation du LDL", "Élévation de la Lp(a)")))
C(Carte("v71-242-27", "242-07", "biologie", "Un dosage dès l’entrée", "unique", 5,
    "Biologie de la maladie de Basedow : que doser d’emblée ?",
    ["Les TRAK"],
    ["Évitent la scintigraphie", "Pronostic à l’arrêt"],
    "Dosage",
    "Leur négativation annonce un moindre risque de rechute.",
    ("SFE · Consensus sur la prise en charge de la maladie de Basedow, Ann Endocrinol 2016;77:621-30", "https://doi.org/10.1016/j.ando.2016.10.001"), saisie=unique("+Les TRAK", "La thyroglobuline", "La calcitonine", "La T3 reverse")))
C(Carte("v71-242-28", "242-12", "medicaments", "Un médicament du rythme", "unique", 5,
    "Thyroïde déréglée dans les deux sens : quel antiarythmique riche en iode ?",
    ["Amiodarone"],
    ["TSH semestrielle", "Demi-vie de cinquante jours"],
    "Médicament",
    "L’hyperthyroïdie peut survenir des mois après l’arrêt.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Amiodarone", "Flécaïnide", "Sotalol", "Propafénone")))
C(Carte("v71-242-29", "242-11", "imagerie", "Une glande au repos", "unique", 6,
    "Adénome toxique : que devient le reste du parenchyme à la scintigraphie ?",
    ["Il est éteint"],
    ["TSH effondrée", "Nodule chaud"],
    "Aspect",
    "La TSH effondrée ne stimule plus le tissu sain.",
    ("SFE · Consensus sur la prise en charge de la maladie de Basedow, Ann Endocrinol 2016;77:621-30", "https://doi.org/10.1016/j.ando.2016.10.001"), saisie=unique("+Il est éteint", "Il est en damier", "Il est hyperactif", "Il est inflammatoire")))
C(Carte("v71-242-30", "242-09", "etiologies", "Un examen à l’origine", "unique", 3,
    "Goitre multinodulaire : quel produit injecté peut déclencher une hyperthyroïdie ?",
    ["Un produit de contraste iodé"],
    ["Quelques semaines après", "TSH à contrôler"],
    "Cause",
    "L’amiodarone apporte aussi beaucoup d’iode.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Un produit de contraste iodé", "Un vaccin vivant", "Un sérum salé", "Un produit anesthésique local")))
C(Carte("v71-242-31", "242-09", "etiologies", "Une gélule de trop", "unique", 3,
    "TSH basse, thyroglobuline effondrée : quelle cause médicamenteuse évoquer ?",
    ["Un surdosage en lévothyroxine"],
    ["Pas de goitre", "Scintigraphie blanche"],
    "Cause",
    "Dans la thyroïdite, la thyroglobuline est élevée.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Un surdosage en lévothyroxine", "Une prise d’aspirine", "Un excès de paracétamol", "Une cure de vitamine C")))
C(Carte("v71-242-32", "242-04", "maladies", "Quarante degrés et un goitre", "unique", 6,
    "Goitre, fièvre à 40 °C, délire, tachycardie à 170 : quelle urgence endocrinienne ?",
    ["Crise aiguë thyrotoxique"],
    ["Facteur déclenchant : chirurgie, infection", "Réanimation"],
    "Urgence",
    "Antithyroïdiens, bêtabloquant, corticoïde, puis iode.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques (CEEDMM) · Item 242", "https://www.sfendocrino.org"), saisie=unique("+Crise aiguë thyrotoxique", "Coma myxœdémateux", "Crise de phéochromocytome", "Crise carcinoïde")))
