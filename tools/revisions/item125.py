"""Item 125 · Troubles de la miction et incontinence urinaire de l’adulte et du sujet âgé."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CFU = ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org")
ICS = ("International Continence Society · Standardisation de la terminologie des symptômes du bas appareil urinaire (2002)", "https://www.ics.org")

LOT = Lot(items=[125], theme={125: "uro"}, icone={125: "bladder"}, etiquette={125: "Incontinence urinaire"})
C = LOT.cartes.append

C(Carte("incu-sbau", "125-01", "signes", "Symptômes du bas appareil urinaire", "sort", 1,
    "Symptôme de la phase de remplissage ou de la phase mictionnelle ?",
    ["Jet faible : phase mictionnelle"],
    ["Stockage", "Vidange"],
    "SBAU",
    "Symptômes du bas appareil urinaire (SBAU) : de la phase de remplissage (pollakiurie diurne, nycturie, urgenturie, incontinence), de la phase mictionnelle ou dysurie (retard au démarrage, jet faible ou haché, poussée abdominale, gouttes terminales), et post-mictionnels (sensation de vidange incomplète, gouttes retardataires). Démarche : calendrier mictionnel, scores (IPSS chez l’homme), examen clinique (globe, toucher rectal, périnée, examen neurologique), bandelette urinaire, mesure du résidu post-mictionnel.",
    ICS, saisie=tri("Remplissage", "Mictionnelle", a=["Pollakiurie", "Urgenturie", "Nycturie"], b=["Jet faible", "Retard au démarrage", "Poussée abdominale"])))
C(Carte("incu-definition", "125-02", "maladies", "Définition de l’incontinence urinaire", "single", 1,
    "Définition de l’incontinence urinaire ?",
    ["Toute perte involontaire d’urine"],
    ["Abondance", "ICS"],
    "Définition",
    "L’incontinence urinaire est définie par toute perte involontaire d’urine dont se plaint le patient (ICS 2002), quelle qu’en soit l’abondance. Sa gêne est évaluée par le retentissement sur la qualité de vie (questionnaires) et sa sévérité par le nombre de protections ou un pad-test.",
    ICS, saisie=unique("+Toute perte involontaire d’urine", "Perte d’urine de plus de 100 mL par jour", "Perte d’urine nocturne", "Perte d’urine nécessitant des protections")))
C(Carte("incu-types", "125-03", "maladies", "Types d’incontinence", "match", 1,
    "Associez chaque type d’incontinence à sa description.",
    ["IUE → fuite à la toux sans besoin"],
    ["Effort", "Urgence"],
    "Types",
    "Incontinence urinaire d’effort (IUE) : fuite lors d’un effort (toux, éternuement, rire, sport) sans besoin préalable. Incontinence urinaire par urgenturie (IUU) : fuite précédée d’un besoin urgent. Incontinence mixte (IUM) : association des deux. Incontinence par regorgement : fuites par trop-plein sur rétention chronique. Incontinence permanente : fistule, insuffisance sphinctérienne majeure. Chez l’homme : IUU (hyperactivité vésicale, HBP) et incontinence après prostatectomie.",
    CFU, saisie=appariement(("Incontinence d’effort", "Fuite à la toux sans besoin"), ("Incontinence par urgenturie", "Fuite précédée d’un besoin pressant"), ("Incontinence par regorgement", "Fuite par trop-plein sur rétention"), ("Incontinence permanente", "Fistule vésicovaginale"))))
C(Carte("incu-diagnostic", "125-04", "signes", "Diagnostic de l’IUE et de l’IUU", "multi", 2,
    "Éléments du diagnostic d’une incontinence urinaire d’effort ?",
    ["Fuite à la toux vessie pleine, calendrier"],
    ["Effort", "Manœuvre"],
    "Diagnostic",
    "Interrogatoire (circonstances des fuites, urgenturie associée), calendrier mictionnel sur 3 jours, questionnaires de symptômes et de qualité de vie. Examen gynécologique vessie pleine : test à la toux (fuite synchrone de l’effort), manœuvre de soutènement de l’urètre moyen (qui corrige la fuite), recherche d’un prolapsus, testing des muscles du périnée, examen neurologique périnéal. Bandelette urinaire et résidu post-mictionnel. Le bilan urodynamique n’est utile qu’avant une chirurgie ou en cas de doute.",
    CFU, saisie=multiple("+Test à la toux vessie pleine", "Manœuvre de Valsalva rectale", "+Calendrier mictionnel", "+Bandelette urinaire", "Bilan urodynamique de première intention", "Cystoscopie")))
C(Carte("incu-epidemio", "125-05", "sante-publique", "Prévalence et facteurs de risque", "sort", 3,
    "Facteur de risque d’incontinence plutôt féminin ou masculin ?",
    ["Prostatectomie : masculin"],
    ["Accouchement", "Prostate"],
    "Épidémiologie",
    "L’incontinence touche 25 à 45 % des femmes, avec une prévalence qui augmente avec l’âge ; l’IUE prédomine chez la femme jeune, l’IUU et l’IUM augmentent après la ménopause et chez le sujet âgé. Facteurs de risque féminins : grossesse et accouchement par voie basse, obésité, ménopause, toux chronique, constipation, sports à impact. Chez l’homme (moins fréquente) : prostatectomie totale, radiothérapie pelvienne, HBP, maladies neurologiques. Chez le sujet âgé : troubles cognitifs et de la mobilité, médicaments.",
    CFU, saisie=tri("Plutôt féminin", "Plutôt masculin", a=["Accouchement par voie basse", "Ménopause", "Sport à impact"], b=["Prostatectomie totale", "Radiothérapie prostatique", "Hypertrophie bénigne de la prostate"])))
C(Carte("incu-physiopath", "125-06", "mecanismes", "Mécanismes de l’IUE et de l’urgenturie", "sort", 3,
    "Mécanisme d’incontinence d’effort ou par urgenturie ?",
    ["Hyperactivité détrusorienne : urgenturie"],
    ["Urètre", "Détrusor"],
    "Physiopathologie",
    "IUE : défaut de transmission des pressions abdominales à l’urètre par hypermobilité urétrale (défaut de soutènement : fascia, muscles du périnée) et/ou insuffisance sphinctérienne. Urgenturie et IUU : hyperactivité détrusorienne (contractions involontaires) idiopathique, neurologique (AVC, SEP, Parkinson, lésion médullaire), secondaire à une obstruction ou à une irritation vésicale (infection, tumeur, calcul).",
    CFU, saisie=tri("Incontinence d’effort", "Urgenturie", a=["Hypermobilité urétrale", "Insuffisance sphinctérienne"], b=["Hyperactivité détrusorienne", "Lésion neurologique centrale", "Irritation vésicale"])))
C(Carte("incu-alerte", "125-07", "signes", "Signes d’alerte", "multi", 2,
    "Signes d’alerte devant une incontinence urinaire ?",
    ["Hématurie, signes neurologiques, résidu, infections"],
    ["Tumeur", "Neurologie"],
    "Alerte",
    "Signes d’alerte faisant rechercher une cause grave : hématurie (tumeur vésicale : cytologie, cystoscopie, uroscanner), urgenturie récente chez un fumeur (carcinome in situ), infections urinaires récidivantes, douleur pelvienne, signes neurologiques (SEP, compression médullaire, syndrome de la queue de cheval), rétention ou résidu post-mictionnel important, antécédent de radiothérapie ou de chirurgie pelvienne, incontinence permanente (fistule), installation brutale.",
    CFU, saisie=multiple("+Hématurie", "+Résidu post-mictionnel important", "+Signes neurologiques", "Fuite à l’effort isolée", "Fuite à l’éternuement après deux accouchements", "Incontinence d’effort ancienne et stable")))
C(Carte("incu-bilan", "125-08", "biologie", "Bilan de première ligne", "multi", 1,
    "Bilan de première ligne d’une incontinence urinaire ?",
    ["Calendrier mictionnel, BU, résidu post-mictionnel"],
    ["Première intention", "Urodynamique"],
    "Bilan",
    "Après le diagnostic, la quantification et l’évaluation du retentissement : calendrier mictionnel, examen clinique (abdomen, périnée, toucher pelvien, examen neurologique), bandelette urinaire (et ECBU si positive), mesure du résidu post-mictionnel (échographie ou sondage), débitmétrie chez l’homme. Le bilan urodynamique, la cystoscopie et l’imagerie ne sont pas systématiques.",
    CFU, saisie=multiple("+Calendrier mictionnel", "+Bandelette urinaire", "+Résidu post-mictionnel", "Cystoscopie d’emblée", "Uroscanner", "Bilan urodynamique avant rééducation")))
C(Carte("incu-imagerie", "125-09", "imagerie", "Imagerie des troubles mictionnels", "match", 3,
    "Associez chaque situation à l’imagerie utile.",
    ["Hématurie → uroscanner"],
    ["Retentissement", "Moelle"],
    "Imagerie",
    "Échographie de l’appareil urinaire (réno-vésicale ± prostatique) : résidu post-mictionnel, retentissement sur le haut appareil (dilatation), épaisseur de la paroi vésicale, calcul, volume prostatique. Uroscanner : hématurie. IRM médullaire : signes neurologiques évoquant une atteinte médullaire. IRM pelvienne dynamique : prolapsus complexe. L’imagerie n’est pas systématique dans l’incontinence simple.",
    CFU, saisie=appariement(("Hématurie", "Uroscanner"), ("Dysurie avec suspicion de retentissement rénal", "Échographie rénale et vésicale"), ("Troubles mictionnels avec signe de Babinski", "IRM médullaire"), ("Prolapsus complexe", "IRM pelvienne dynamique"))))
C(Carte("incu-nycturie", "125-10", "etiologies", "Nycturie", "multi", 3,
    "Causes de nycturie à rechercher ?",
    ["Polyurie nocturne, HBP, apnées du sommeil, diabète"],
    ["Calendrier", "Desmopressine"],
    "Nycturie",
    "Nycturie : besoin de se lever la nuit pour uriner (gênante à partir de 2 levers). Le calendrier mictionnel distingue : polyurie nocturne (> 33 % de la diurèse sur la nuit chez le sujet âgé : insuffisance cardiaque, œdèmes, syndrome d’apnées du sommeil, apports hydriques ou diurétiques le soir), polyurie des 24 h (diabète sucré ou insipide, potomanie), capacité vésicale réduite (HBP, hyperactivité vésicale), troubles du sommeil. Bilan : glycémie, créatinine, natrémie. Traitement étiologique, réduction des boissons le soir, diurétiques le matin, desmopressine prudente (risque d’hyponatrémie chez le sujet âgé).",
    CFU, saisie=multiple("+Syndrome d’apnées du sommeil", "+Insuffisance cardiaque", "+Hypertrophie bénigne de la prostate", "Hypothyroïdie fruste", "Hypothyroïdie", "Hypokaliémie isolée")))
C(Carte("incu-dysurie", "125-11", "etiologies", "Étiologies de la dysurie", "sort", 2,
    "Cause de dysurie plutôt masculine ou féminine ?",
    ["Cystocèle : féminine"],
    ["Prostate", "Prolapsus"],
    "Dysurie",
    "Homme : hypertrophie bénigne de la prostate (la plus fréquente), sténose de l’urètre (infectieuse, traumatique, iatrogène), cancer de la prostate, prostatite, sclérose du col vésical. Femme : prolapsus (cystocèle), sténose urétrale ou méatique (atrophie post-ménopausique), complication d’une chirurgie de l’incontinence (bandelette), fécalome. Dans les deux sexes : vessie neurologique (diabète, SEP, Parkinson, lésion médullaire), hypoactivité du détrusor, médicaments anticholinergiques et opioïdes.",
    CFU, saisie=tri("Plutôt masculine", "Plutôt féminine", a=["Hypertrophie bénigne de la prostate", "Sclérose du col vésical", "Prostatite"], b=["Cystocèle", "Bandelette sous-urétrale trop serrée", "Sténose méatique post-ménopausique"])))
C(Carte("incu-dysurie-ttt", "125-12", "prises-en-charge", "Traitement des principales dysuries", "match", 3,
    "Associez chaque cause de dysurie à son traitement.",
    ["Vessie neurologique hypoactive → autosondages"],
    ["Endoscopie", "Sondage"],
    "Traitement",
    "HBP : alpha-bloquants, inhibiteurs de la 5-alpha-réductase, chirurgie endoscopique. Sténose urétrale : urétrotomie interne endoscopique, urétroplastie si récidive. Vessie neurologique hypoactive ou dyssynergie vésico-sphinctérienne : autosondages intermittents propres. Cystocèle symptomatique : rééducation, pessaire ou chirurgie. Arrêter les médicaments responsables (anticholinergiques).",
    CFU, saisie=appariement(("Vessie neurologique hypoactive", "Autosondages intermittents"), ("Sténose de l’urètre", "Urétrotomie interne endoscopique"), ("Hypertrophie bénigne de la prostate", "Alpha-bloquant"), ("Cystocèle symptomatique", "Pessaire ou chirurgie"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "incu-sbau": "edn-125-01-qc",
    "incu-definition": "edn-125-02-qc",
    "incu-types": "edn-125-03-qc",
    "incu-diagnostic": "edn-125-04-qc",
    "incu-epidemio": "edn-125-05-qc",
    "incu-physiopath": "edn-125-06-qc",
    "incu-alerte": "edn-125-07-qc",
    "incu-bilan": "edn-125-08-qc",
    "incu-imagerie": "edn-125-09-qc",
    "incu-nycturie": "edn-125-10-qc",
    "incu-dysurie": "edn-125-11-qc",
    "incu-dysurie-ttt": "edn-125-12-qc"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("incu-w-sbau", "125-01", "signes", "Symptômes du bas appareil urinaire", "single", 6,
    "Besoin soudain, impérieux et difficile à différer d’uriner : terme ?",
    ["Urgenturie"],
    ["Phase de remplissage", "Hyperactivité vésicale", "Impériosité"],
    "Symptôme de stockage",
    "SBAU : phase de remplissage (pollakiurie, nycturie, urgenturie, incontinence), phase mictionnelle (dysurie, jet faible), post-mictionnelle (gouttes retardataires, vidange incomplète).",
    ICS, saisie=unique("+Urgenturie", "Dysurie", "Pollakiurie", "Gouttes retardataires après la miction")))
C(Carte("incu-w-bilan", "125-08", "biologie", "Bilan de première ligne", "single", 6,
    "Incontinence urinaire : examen biologique de première ligne ?",
    ["Bandelette urinaire"],
    ["Infection", "Hématurie", "ECBU si positive"],
    "Test au lit",
    "Bilan de première ligne : calendrier mictionnel, BU (± ECBU), mesure du résidu post-mictionnel par échographie ; bilan urodynamique seulement si chirurgie envisagée ou échec.",
    CFU, saisie=unique("+Bandelette urinaire", "Cytologie urinaire", "PSA", "Bilan urodynamique complet en première intention")))
C(Carte("incu-w-dys", "125-11", "etiologies", "Étiologies de la dysurie", "single", 6,
    "Dysurie chez la femme : cause à évoquer en premier ?",
    ["Prolapsus génital"],
    ["Obstacle", "Cystocèle", "Femme"],
    "Cause anatomique",
    "Dysurie : homme = HBP, sténose urétrale, cancer de prostate, vessie neurologique ; femme = prolapsus (cystocèle), sténose du méat, vessie neurologique, chirurgie anti-incontinence.",
    CFU, saisie=unique("+Prolapsus génital", "HBP", "Sténose urétrale", "Cancer de la prostate localement avancé")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("incu-f-bil1", "125-08", "methodologie", "Incontinence : urodynamique", "single", 6,
    "Incontinence urinaire d’effort : indication du bilan urodynamique ?",
    ["Avant une chirurgie"],
    ["Pré-thérapeutique", "Pression"],
    "Indication",
    "Bilan de première ligne d’une incontinence urinaire : calendrier mictionnel, questionnaire de retentissement, bandelette urinaire, mesure du résidu post-mictionnel ; bilan urodynamique seulement si chirurgie envisagée ou échec du traitement de première ligne.",
    CFU, saisie=unique("+Avant une chirurgie", "En première intention", "Après chaque épisode", "Dès la première consultation")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("incu-d-sbau1", "125-01", "signes", "SBAU de remplissage", "multi", 4,
    "SBAU : symptômes de la phase de remplissage ?",
    ["Urgenturie, pollakiurie, nycturie"],
    ["Stockage", "Vessie pleine"],
    "Phase",
    "SBAU : phase de remplissage (pollakiurie, nycturie, urgenturie, incontinence), phase mictionnelle (dysurie, jet faible, poussée), phase postmictionnelle (sensation de vidange incomplète, gouttes retardataires). Évaluation : examen clinique (TR chez l’homme), BU, calendrier mictionnel, score IPSS chez l’homme, mesure du résidu post-mictionnel.",
    CFU, saisie=multiple("+Urgenturie", "+Pollakiurie", "+Nycturie", "Gouttes retardataires", "Jet urinaire faible")))
C(Carte("incu-d-sbau2", "125-01", "scores", "Score IPSS", "single", 5,
    "SBAU de l’homme : questionnaire de sévérité ?",
    ["IPSS"],
    ["Prostate", "Score international"],
    "Questionnaire",
    "IPSS : 7 questions cotées 0 à 5 (+ qualité de vie) ; léger 0-7, modéré 8-19, sévère 20-35.",
    CFU, saisie=unique("+IPSS", "MMSE", "Score de Glasgow", "Score de Wells")))
C(Carte("incu-d-sbau3", "125-01", "imagerie", "Résidu post-mictionnel", "single", 5,
    "Sensation de vidange incomplète : examen simple à réaliser ?",
    ["Mesure du résidu post-mictionnel"],
    ["Échographie", "Bladder scan"],
    "Après miction",
    "Le résidu post-mictionnel se mesure par échographie sus-pubienne ou bladder scan.",
    CFU, saisie=unique("+Mesure du résidu post-mictionnel", "Urétrocystographie rétrograde", "Scanner abdomino-pelvien injecté", "Cystoscopie sous anesthésie")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("incu-n-dys1", "125-11", "etiologies", "Dysurie des deux sexes", "multiple", 4,
    "Causes de dysurie communes aux deux sexes ?",
    ["Vessie neurologique", "Anticholinergiques", "Sténose urétrale"],
    ["Détrusor", "Médullaire"],
    "Communes",
    "Dans les deux sexes : vessie neurologique (lésion médullaire, diabète) avec hypoactivité du détrusor, médicaments anticholinergiques, sténose urétrale. Chez la femme : complication d’une chirurgie de l’incontinence, prolapsus. Chez l’homme : HBP, cancer de prostate.",
    CFU, saisie=multiple("+Vessie neurologique", "+Anticholinergiques", "+Sténose urétrale", "Hypertrophie prostatique bénigne", "Prolapsus génital")))
C(Carte("incu-n-dys2", "125-11", "etiologies", "Dysurie chez la femme", "single", 4,
    "Femme, dysurie après bandelette sous-urétrale : cause ?",
    ["Obstruction iatrogène"],
    ["Chirurgie", "Incontinence"],
    "Cause",
    "Chez la femme, la dysurie peut compliquer une chirurgie de l’incontinence (bandelette trop serrée) ; autres causes : prolapsus, vessie neurologique.",
    CFU, saisie=unique("+Obstruction iatrogène", "Hyperactivité vésicale idiopathique", "Cystite interstitielle chronique", "Carence œstrogénique vulvaire")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("incu-m-def2", "125-02", "scores", "Sévérité de l’incontinence", "single", 5,
    "Incontinence : sévérité évaluée par ?",
    ["Nombre de protections"],
    ["Quantité", "Quotidien"],
    "Critère",
    "La sévérité s’évalue par le nombre de protections (et le pad-test), la gêne par des questionnaires de qualité de vie.",
    CFU, saisie=unique("+Nombre de protections", "Débitmétrie", "ECBU", "Échographie rénale")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("incu-o-ale1", "125-07", "signes", "Incontinence : signes d’alerte", "multiple", 4,
    "Troubles urinaires : signes d’alerte d’une cause grave ?",
    ["Hématurie", "Urgenturie récente chez un fumeur", "Anesthésie en selle", "Douleur pelvienne"],
    ["Tumeur", "Neurologie"],
    "Alerte",
    "Signes d’alerte : hématurie, urgenturie récente chez un fumeur (tumeur vésicale, carcinome in situ), infections récidivantes, douleur pelvienne, rétention, signes neurologiques (syndrome de la queue de cheval, anesthésie en selle, compression médullaire), antécédent de radiothérapie pelvienne.",
    CFU, saisie=multiple("+Hématurie", "+Urgenturie récente chez un fumeur", "+Anesthésie en selle", "+Douleur pelvienne", "Fuites à l’effort après accouchement", "Nycturie isolée à un lever")))
C(Carte("incu-o-ale2", "125-07", "prises-en-charge", "Urgenturie du fumeur", "unique", 4,
    "Fumeur, urgenturie récente sans infection : examen à demander ?",
    ["Cytologie urinaire et cystoscopie"],
    ["Carcinome in situ", "Vessie"],
    "Bilan",
    "Une urgenturie ou pollakiurie récente chez un fumeur, sans infection, fait rechercher une tumeur vésicale, notamment un carcinome in situ : cytologie urinaire et cystoscopie.",
    CFU, saisie=unique("+Cytologie urinaire et cystoscopie", "Anticholinergique d’emblée", "Rééducation périnéale d’emblée", "Bilan urodynamique avec débitmétrie isolé")))
C(Carte("incu-o-noc1", "125-10", "seuils", "Polyurie nocturne", "unique", 4,
    "Polyurie nocturne du sujet âgé : définition ?",
    ["> 33 % de la diurèse la nuit"],
    ["Calendrier mictionnel", "Diurèse"],
    "Définition",
    "Nycturie : besoin de se lever la nuit pour uriner, gênante à partir de 2 levers. Le calendrier mictionnel distingue polyurie nocturne (> 33 % de la diurèse sur la nuit chez le sujet âgé, > 20 % chez le jeune), polyurie des 24 h et capacité vésicale réduite.",
    ICS, saisie=unique("+> 33 % de la diurèse la nuit", "> 5 % de la diurèse la nuit", "> 75 % de la diurèse la nuit", "Plus de 4 litres par nuit")))
C(Carte("incu-o-noc2", "125-10", "prises-en-charge", "Nycturie : prise en charge", "multiple", 3,
    "Nycturie par polyurie nocturne : mesures ?",
    ["Réduire les boissons le soir", "Calendrier mictionnel", "Traiter une cause"],
    ["Levers", "Diurèse"],
    "Traitement",
    "Bilan : calendrier mictionnel, recherche de causes (insuffisance cardiaque, apnées du sommeil, diabète, diurétiques le soir, HBP). Traitement : réduction des boissons le soir, surélévation des jambes l’après-midi, traitement de la cause ; desmopressine avec prudence chez le sujet âgé (hyponatrémie).",
    CFU, saisie=multiple("+Réduire les boissons le soir", "+Calendrier mictionnel", "+Traiter une cause", "Diurétique au coucher", "Sondage à demeure")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("incu-i-dia1", "125-04", "signes", "Incontinence : examen", "multiple", 4,
    "Incontinence urinaire de la femme : examen clinique ?",
    ["Manœuvre de soutènement de l’urètre moyen", "Testing des muscles du périnée", "Examen neurologique périnéal", "Résidu post-mictionnel"],
    ["Toux", "Prolapsus"],
    "Examen",
    "Interrogatoire (circonstances des fuites, calendrier mictionnel, questionnaires de retentissement), examen vessie pleine (fuite à la toux, manœuvre de soutènement de l’urètre moyen), testing des muscles du périnée, prolapsus, examen neurologique périnéal, résidu post-mictionnel, ECBU. Le bilan urodynamique n’est utile qu’avant une chirurgie.",
    CFU, saisie=multiple("+Manœuvre de soutènement de l’urètre moyen", "+Testing des muscles du périnée", "+Examen neurologique périnéal", "+Résidu post-mictionnel", "Cystoscopie de principe", "Scanner pelvien")))
C(Carte("incu-i-dia2", "125-04", "imagerie", "Bilan urodynamique", "unique", 4,
    "Incontinence urinaire : quand faire un bilan urodynamique ?",
    ["Avant une chirurgie"],
    ["Débitmétrie", "Cystomanométrie"],
    "Urodynamique",
    "Le bilan urodynamique n’est pas nécessaire au diagnostic : il est utile avant une chirurgie (bandelette sous-urétrale), en cas d’échec thérapeutique ou d’incontinence complexe ou neurologique.",
    CFU, saisie=unique("+Avant une chirurgie", "Au premier épisode", "Avant la rééducation périnéale", "Chez la femme ménopausée")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("incu-l-img1", "125-09", "imagerie", "Imagerie des troubles mictionnels", "truefalse", 3,
    "Troubles mictionnels : imagerie, vrai ou faux ?",
    ["Évaluer"],
    ["Vessie", "Résidu"],
    "Indications",
    "L’imagerie n’est pas systématique dans l’incontinence simple. Échographie de l’appareil urinaire (réno-vésicale ± prostatique) : résidu post-mictionnel, retentissement sur le haut appareil, lithiase, épaississement vésical. IRM médullaire si signes neurologiques évoquant une atteinte médullaire.",
    CFU, saisie=vrai_faux("V Pas d’imagerie dans l’incontinence simple | Échographie pour une incontinence simple", "V Échographie : résidu post-mictionnel | Échographie : débit maximal", "V IRM médullaire si signes neurologiques | IRM médullaire dans chaque dysurie")))
C(Carte("incu-l-trt1", "125-12", "prises-en-charge", "Traitement des dysuries", "match", 4,
    "Cause de dysurie et traitement : appariez.",
    ["Appariement"],
    ["Vessie", "Obstacle"],
    "Traitements",
    "Hypertrophie bénigne de prostate : alpha-bloquants, inhibiteurs de la 5-alpha-réductase, chirurgie. Dyssynergie vésico-sphinctérienne (neurologique) : autosondages, alpha-bloquants. Dysurie médicamenteuse (anticholinergiques, opioïdes) : arrêter les médicaments responsables. Dysurie fonctionnelle de la femme : rééducation.",
    CFU, saisie=appariement(("Prostate augmentée de volume", "Inhibiteurs de la 5-alpha-réductase"), ("Dyssynergie vésico-sphinctérienne", "Autosondages"), ("Dysurie sous anticholinergique", "Arrêt du médicament"), ("Dysurie fonctionnelle féminine", "Rééducation"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("incu-a-epi1", "125-05", "sante-publique", "Incontinence urinaire : épidémiologie", "truefalse", 3,
    "Incontinence urinaire : vrai ou faux ?",
    ["Évaluer"],
    ["Femme", "Âge"],
    "Épidémiologie",
    "L’incontinence touche 25 à 45 % des femmes, avec une prévalence qui augmente avec l’âge. L’IUE prédomine chez la femme jeune ; l’IUU et l’IUM augmentent après la ménopause. Facteurs : grossesse, accouchement, obésité, toux chronique, maladies neurologiques, chirurgie prostatique chez l’homme.",
    CFU, saisie=vrai_faux("V IUE prédominante chez la femme jeune | IUU prédominante chez la femme jeune", "V Prévalence croissante avec l’âge | Prévalence décroissante avec l’âge", "V Toux chronique favorisante | Toux chronique protectrice")))
C(Carte("incu-a-epi2", "125-05", "etiologies", "Facteurs d’incontinence", "multiple", 3,
    "Incontinence urinaire d’effort : facteurs de risque ?",
    ["Accouchement par voie basse", "Obésité", "Toux chronique"],
    ["Périnée", "Pression"],
    "Facteurs",
    "Facteurs de l’IUE : grossesse et accouchement par voie basse, obésité, toux chronique, constipation, sport à impact, ménopause.",
    CFU, saisie=multiple("+Accouchement par voie basse", "+Obésité", "+Toux chronique", "Nulliparité", "Âge de 20 ans")))
C(Carte("incu-a-typ1", "125-03", "maladies", "Types d’incontinence", "match", 3,
    "Type d’incontinence et mécanisme : appariez.",
    ["Appariement"],
    ["Fuites", "Classification"],
    "Types",
    "Incontinence d’effort : fuite à la toux, à l’éternuement. Incontinence par urgenterie : hyperactivité vésicale. Incontinence mixte : association des deux. Chez l’homme : incontinence après prostatectomie, par insuffisance sphinctérienne majeure, ou par regorgement.",
    ICS, saisie=appariement(("Effort", "Fuite à l’éternuement"), ("Urgenterie", "Hyperactivité vésicale"), ("Mixte", "Association des deux"), ("Post-prostatectomie", "Insuffisance sphinctérienne"))))
C(Carte("incu-a-typ2", "125-03", "maladies", "Incontinence de l’homme", "unique", 3,
    "Incontinence d’effort chez l’homme : cause principale ?",
    ["Prostatectomie"],
    ["Sphincter", "Chirurgie"],
    "Types",
    "Chez l’homme, l’incontinence d’effort survient surtout après prostatectomie totale (insuffisance sphinctérienne).",
    CFU, saisie=unique("+Prostatectomie", "Hypertrophie bénigne non opérée", "Cystite aiguë", "Phimosis")))
C(Carte("incu-a-mec1", "125-06", "mecanismes", "Mécanismes de l’incontinence", "match", 3,
    "Incontinence et mécanisme : appariez.",
    ["Appariement"],
    ["Urètre", "Détrusor"],
    "Physiopathologie",
    "Incontinence d’effort : défaut de transmission des pressions abdominales à l’urètre par hypermobilité urétrale (défaut de soutènement, muscles du périnée), ou insuffisance sphinctérienne. Urgenterie : contractions involontaires du détrusor (hyperactivité), idiopathique, neurologique ou secondaire à une obstruction.",
    CFU, saisie=appariement(("Hypermobilité urétrale", "Incontinence d’effort"), ("Contractions involontaires du détrusor", "Urgenterie"), ("Obstruction sous-vésicale", "Hyperactivité secondaire"))))
C(Carte("incu-a-mec2", "125-06", "mecanismes", "Hyperactivité vésicale", "multiple", 3,
    "Hyperactivité détrusorienne : causes ?",
    ["Idiopathique", "Neurologique", "Obstruction sous-vésicale"],
    ["Urgenterie", "Contractions"],
    "Mécanisme",
    "Les contractions involontaires du détrusor sont idiopathiques, neurologiques (SEP, AVC, Parkinson) ou secondaires à une obstruction (hypertrophie prostatique).",
    CFU, saisie=multiple("+Idiopathique", "+Neurologique", "+Obstruction sous-vésicale", "Hypermobilité urétrale", "Accouchement par voie basse")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("incu-s2-bil1", "125-08", "prises-en-charge", "Incontinence urinaire : bilan", "truefalse", 3,
    "Incontinence urinaire : examens utiles d’emblée, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vessie", "Femme"],
    "Première ligne",
    "Après le diagnostic, la quantification (calendrier mictionnel, pad-test) et l’évaluation du retentissement (questionnaires), le bilan de première ligne comprend l’examen clinique (toucher pelvien, test à la toux, examen neurologique périnéal), la bandelette ou l’ECBU et la mesure du résidu post-mictionnel. Le bilan urodynamique est réservé à l’échec du traitement de première ligne ou avant chirurgie.",
    CFU, saisie=vrai_faux("V Bandelette urinaire | Cystoscopie de première ligne", "V Résidu post-mictionnel | Scanner abdominopelvien", "V Urodynamique après échec | Urodynamique d’emblée")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("incu-u2-def1", "125-02", "maladies", "Définition de l’incontinence urinaire", "truefalse", 2,
    "Incontinence urinaire (ICS 2002) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fuite", "Vessie"],
    "Définition",
    "Incontinence urinaire (ICS 2002) : toute perte involontaire d’urine dont se plaint le patient, quelle qu’en soit l’abondance. Sa gêne est évaluée par le retentissement sur la qualité de vie (questionnaires). Types : effort, urgenturie, mixte.",
    CFU, saisie=vrai_faux("V Quelle qu’en soit l’abondance | Seulement au-delà d’un volume minimal", "V Gêne évaluée par la qualité de vie | Gêne évaluée par le volume du pad-test", "V Plainte exprimée par le patient | Constat objectif requis par le médecin")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("incu-w2-ipss1", "125-01", "scores", "Score IPSS et SBAU", "match", 2,
    "Associer chaque total du score IPSS à sa sévérité.",
    ["Appariement"],
    ["Prostate", "Questionnaire"],
    "Gravité",
    "Symptômes du bas appareil urinaire : phase de remplissage (pollakiurie, urgenturie, nycturie), de vidange (dysurie, jet faible), post-mictionnels (sensation de vidange incomplète, gouttes retardataires). Score IPSS : 7 questions cotées 0 à 5, total 0-35 : léger 0-7, modéré 8-19, sévère 20-35 ; plus une question de qualité de vie.",
    CFU, saisie=appariement(("IPSS 5", "Léger"), ("IPSS 12", "Modéré"), ("IPSS 25", "Sévère"))))

# --- couverture 2026-12 (vague 31) ---
C(Carte("incu-y2-dia1", "125-04", "signes", "Diagnostic d’une incontinence urinaire", "truefalse", 2,
    "Incontinence urinaire, diagnostic : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vessie", "Fuites"],
    "Clinique",
    "Diagnostic clinique : circonstances des fuites (effort : toux, rire ; urgenturie associée), calendrier mictionnel, questionnaires de symptômes et de retentissement, examen avec test à la toux, recherche d’un prolapsus, ECBU, résidu post-mictionnel. Le bilan urodynamique n’est pas nécessaire au diagnostic (avant chirurgie seulement).",
    CFU, saisie=vrai_faux("V Bilan urodynamique non nécessaire au diagnostic | Bilan urodynamique indispensable au diagnostic", "V Calendrier mictionnel utile | Calendrier mictionnel inutile", "V Rechercher un prolapsus | Prolapsus sans lien")))
C(Carte("incu-y2-nyc1", "125-10", "prises-en-charge", "Nycturie", "multiple", 3,
    "Nycturie : causes et mesures ?",
    ["Apnées du sommeil", "Surélever les jambes l’après-midi", "Hyponatrémie sous desmopressine"],
    ["Nuit", "Vessie"],
    "Nocturne",
    "Nycturie : besoin de se lever la nuit pour uriner, gênante à partir de 2 levers. Causes : polyurie nocturne (œdèmes, insuffisance cardiaque, apnées du sommeil), capacité vésicale réduite (hyperactivité vésicale, obstacle), troubles du sommeil. Mesures : limiter les boissons le soir, surélévation des jambes l’après-midi, traiter la cause ; desmopressine avec prudence chez le sujet âgé (risque d’hyponatrémie).",
    CFU, saisie=multiple("+Apnées du sommeil", "+Surélever les jambes l’après-midi", "+Hyponatrémie sous desmopressine", "Boire davantage le soir", "Diurétique au coucher")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("incu-d3-mict1", "125-01", "signes", "SBAU : phase mictionnelle", "multiple", 1,
    "SBAU de la phase mictionnelle (vidange) ?",
    ["Retard au démarrage", "Poussée abdominale", "Miction en plusieurs temps"],
    ["Urines", "Vessie"],
    "Vidange",
    "Les symptômes du bas appareil urinaire (SBAU, LUTS) se classent en symptômes de remplissage (pollakiurie, nycturie, urgenturie), de vidange ou phase mictionnelle (dysurie, jet faible, retard au démarrage, poussée abdominale, miction en plusieurs temps) et post-mictionnels (sensation de vidange incomplète, gouttes retardataires) ; score IPSS chez l’homme.",
    CFU, saisie=multiple("+Retard au démarrage", "+Poussée abdominale", "+Miction en plusieurs temps", "Nycturie", "Urgenturie")))
C(Carte("incu-d3-post1", "125-01", "signes", "SBAU post-mictionnels", "unique", 2,
    "SBAU : symptôme de la phase post-mictionnelle ?",
    ["Gouttes retardataires"],
    ["Miction", "Vessie"],
    "Phase",
    "Les symptômes post-mictionnels sont la sensation de vidange incomplète et les gouttes retardataires ; la pollakiurie, la nycturie et l’urgenturie sont des symptômes de remplissage ; le jet faible et la dysurie sont des symptômes mictionnels.",
    CFU, saisie=unique("+Gouttes retardataires", "Urgenturie", "Pollakiurie diurne et nocturne", "Jet faible avec poussée abdominale")))
C(Carte("incu-d3-type1", "125-02", "maladies", "Incontinence : types", "match", 1,
    "Fuites d’urine, type d’incontinence et mécanisme : appariez.",
    ["Appariement"],
    ["Fuites", "Vessie"],
    "Types",
    "Incontinence urinaire (ICS 2002) : toute perte involontaire d’urine ; incontinence d’effort (fuite à la toux, à l’effort, insuffisance sphinctérienne ou hypermobilité urétrale), par urgenturie (hyperactivité détrusorienne), mixte (association des deux), par regorgement (rétention chronique avec vessie distendue).",
    CFU, saisie=appariement(("Effort", "Fuite à la toux sans besoin"), ("Urgenturie", "Fuite précédée d’un besoin impérieux"), ("Regorgement", "Fuite sur rétention chronique"), ("Mixte", "Association effort et urgenturie"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("incu-e3-dys1", "125-11", "etiologies", "Dysurie : causes", "match", 2,
    "Terrain et cause de dysurie : appariez.",
    ["Appariement"],
    ["Miction", "Obstacle"],
    "Causes",
    "Étiologies de la dysurie : homme : HBP, cancer de prostate, sténose urétrale (antécédent d’urétrite ou de sondage), sclérose du col vésical ; femme : prolapsus génital (cystocèle), obstruction après bandelette sous-urétrale, sténose du méat ; communes : vessie neurologique (hypoactive ou dyssynergie vésico-sphinctérienne), médicaments anticholinergiques, fécalome.",
    CFU, saisie=appariement(("Antécédent d’urétrite", "Sténose urétrale"), ("Femme après bandelette sous-urétrale", "Obstruction iatrogène"), ("Femme ménopausée avec boule vaginale", "Cystocèle"), ("Diabète ancien", "Vessie neurologique hypoactive"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("incu-i3-bil1", "125-08", "biologie", "Incontinence urinaire : bilan", "truefalse", 2,
    "Bilan de première ligne de l’incontinence urinaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vessie", "Fuites"],
    "Bilan",
    "Incontinence urinaire : interrogatoire, calendrier mictionnel, évaluation du retentissement, examen clinique (toucher pelvien, examen neurologique périnéal), bandelette urinaire et ECBU si positive, résidu post-mictionnel, débitmétrie chez l’homme ; le bilan urodynamique (seulement si chirurgie envisagée) et l’imagerie ne sont pas systématiques.",
    ICS, saisie=vrai_faux("V Bilan urodynamique si chirurgie envisagée | Bilan urodynamique en première ligne", "V ECBU si bandelette positive | ECBU inutile si bandelette positive", "F Imagerie de première ligne | Imagerie réservée à certains cas")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("incu-k3-dys1", "125-12", "prises-en-charge", "Dysurie : traitements", "match", 3,
    "Associer chaque cause de dysurie à son traitement",
    ["Appariement"],
    ["Vessie", "Miction"],
    "Dysurie",
    "Dysurie : arrêter les médicaments responsables (anticholinergiques, opioïdes) ; HBP : alphabloquants, inhibiteurs de la 5-alpha-réductase, chirurgie ; sténose urétrale : urétrotomie interne endoscopique ; vessie hypoactive neurologique : autosondages ; prolapsus chez la femme : chirurgie.",
    CFU, saisie=appariement(("Hypertrophie bénigne de prostate volumineuse", "Inhibiteur de la 5-alpha-réductase"), ("Sténose urétrale", "Urétrotomie interne endoscopique"), ("Vessie neurologique hypoactive", "Autosondages"), ("Dysurie sous opioïdes", "Arrêt du médicament"))))
C(Carte("incu-k3-nyc1", "125-10", "prises-en-charge", "Nycturie", "truefalse", 3,
    "Nycturie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nuit", "Vessie"],
    "Calendrier",
    "Nycturie : besoin de se lever la nuit pour uriner, gênante à partir de 2 levers ; le calendrier mictionnel distingue polyurie nocturne (> 33 % de la diurèse sur la nuit chez le sujet âgé), capacité vésicale réduite, polyurie globale ; traitement : apports hydriques du soir, cause ; desmopressine avec prudence chez le sujet âgé (risque d’hyponatrémie).",
    CFU, saisie=vrai_faux("V Calendrier mictionnel | Débitmétrie en première intention", "V Polyurie nocturne : > 33 % de la diurèse la nuit chez l’âgé | Polyurie nocturne : > 5 % la nuit", "F Desmopressine sans risque chez l’âgé | Desmopressine : risque d’hyponatrémie")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-125-01", "125-08", "biologie", "Incontinence urinaire", "unique", 7,
    "Incontinence de l’homme de 70 ans : quel examen d’imagerie ajouter ?",
    ["Échographie avec résidu"],
    ["Regorgement", "Reins et vessie"],
    "Exploration",
    "Créatinine si rétention chronique.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Échographie avec résidu", "Scanner cérébral", "IRM lombaire", "Cystographie systématique")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-125-02", "125-02", "signes", "Incontinence", "unique", 7,
    "Fuites permanentes jour et nuit après un accouchement ou une chirurgie : quelle cause ?",
    ["Fistule vésicovaginale"],
    ["Test au bleu", "Vagin mouillé"],
    "Sémiologie",
    "Réparation chirurgicale.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Fistule vésicovaginale", "Incontinence d’effort", "Vessie hyperactive", "Énurésie")))
C(Carte("v70-125-03", "125-10", "medicaments", "Nycturie", "unique", 7,
    "Nycturie par œdèmes des jambes : quand prendre le furosémide ?",
    ["En milieu d’après-midi"],
    ["Mobiliser les œdèmes avant la nuit", "Bas de contention"],
    "Traitement",
    "Limiter les boissons du soir.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+En milieu d’après-midi", "Au réveil et au coucher", "Pendant la nuit", "À jeun le matin seul")))
C(Carte("v70-125-04", "125-11", "etiologies", "Dysurie", "unique", 7,
    "Dysurie de l’homme jeune, ancien sondage : quelle cause ?",
    ["Sténose de l’urètre"],
    ["Jet en plateau", "Urétrocystographie"],
    "Étiologie",
    "Urétrotomie ou urétroplastie.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Sténose de l’urètre", "Adénome", "Cancer de la prostate", "Calcul rénal")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-125-05", "125-03", "mecanismes", "Troubles mictionnels", "unique", 7,
    "Fuite précédée d’un besoin impérieux : quel muscle est en cause ?",
    ["Détrusor"],
    ["Contractions non inhibées", "Anticholinergique"],
    "Anatomie",
    "Bilan urodynamique si doute.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Détrusor", "Sphincter strié", "Releveur de l’anus", "Psoas")))
C(Carte("v71-125-01", "125-11", "maladies", "Pousser pour uriner", "unique", 1,
    "Jet faible chez une femme de 70 ans, boule vaginale : quelle cause ?",
    ["Prolapsus génital"],
    ["Cystocèle", "Refouler la boule pour uriner"],
    "Cause",
    "Refouler la boule facilite la miction.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Prolapsus génital", "Hypertrophie du col utérin", "Sténose de l’urètre", "Tumeur de l’ovaire")))
C(Carte("v71-125-02", "125-11", "maladies", "Un jet qui s’affine", "unique", 2,
    "Jet fin à 32 ans après une fracture du bassin et sondage : quelle cause ?",
    ["Sténose de l’urètre"],
    ["Débitmétrie en plateau", "Urétrographie"],
    "Cause",
    "L’urétrographie précise la longueur.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Sténose de l’urètre", "Hypertrophie bénigne de prostate", "Phimosis", "Cancer de vessie")))
C(Carte("v71-125-03", "125-08", "imagerie", "Mesurer avant d’opérer", "unique", 1,
    "Fuites à la toux, échec de la rééducation : quand demander des mesures de pression vésicale ?",
    ["Avant une chirurgie"],
    ["Bandelette sous-urétrale", "Pression de clôture"],
    "Moment",
    "On évalue la pression de clôture de l’urètre.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Avant une chirurgie", "Dès la première plainte", "Après la guérison", "Avant les séances de kinésithérapie")))
C(Carte("v71-125-04", "125-08", "imagerie", "Regarder après la miction", "unique", 1,
    "Fuites nocturnes chez un homme de 72 ans : quelle imagerie ?",
    ["Échographie avec résidu"],
    ["Regorgement", "Juste après la miction"],
    "Examen",
    "Une vessie qui déborde se soigne autrement.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Échographie avec résidu", "Scanner sans injection", "Urographie intraveineuse", "IRM du rachis")))
C(Carte("v71-125-05", "125-01", "imagerie", "Que reste-t-il après ?", "unique", 1,
    "Impression de ne pas vider sa vessie : quelle mesure en consultation ?",
    ["Échographie du résidu post-mictionnel"],
    ["Bladder-scan", "Quelques secondes"],
    "Examen",
    "Au-delà de 150 mL, il est anormal.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Échographie du résidu post-mictionnel", "Cystoscopie sous anesthésie générale", "Dosage du PSA seul", "Urographie")))
C(Carte("v71-125-06", "125-01", "signes", "Encore quelques gouttes", "unique", 2,
    "Slip mouillé juste après avoir quitté les toilettes : quel symptôme ?",
    ["Gouttes retardataires"],
    ["Phase d’après miction", "Bénin"],
    "Symptôme",
    "Presser le périnée vers l’avant aide à les éviter.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Gouttes retardataires", "Urgenturie", "Dysurie", "Pollakiurie")))
C(Carte("v71-125-07", "125-02", "scores", "Compter pour mesurer", "unique", 1,
    "Retentissement de fuites urinaires : quel chiffre simple demander à la patiente ?",
    ["Nombre de protections"],
    ["Pad-test", "Calendrier mictionnel"],
    "Mesure",
    "Le pad-test, plus précis, pèse la garniture.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Nombre de protections", "Poids du matin", "Volume bu au dîner", "Nombre de grossesses")))
C(Carte("v71-125-08", "125-02", "etiologies", "Mouillée en continu", "unique", 2,
    "Perte d’urine continue par le vagin après une hystérectomie : quelle lésion ?",
    ["Fistule vésicovaginale"],
    ["Épreuve au bleu", "Accouchement dystocique"],
    "Lésion",
    "Un test au bleu dans la vessie la met en évidence.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Fistule vésicovaginale", "Cystocèle", "Hyperactivité vésicale", "Diverticule de l’urètre")))
C(Carte("v71-125-09", "125-02", "signes", "Même quelques gouttes", "unique", 1,
    "Fuites urinaires, quelle que soit la quantité : quelle définition internationale ?",
    ["Toute perte involontaire d’urine"],
    ["Ni volume ni fréquence minimale", "Énurésie comprise"],
    "Définition",
    "Aucun volume minimal n’est exigé.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Toute perte involontaire d’urine", "Toute miction de plus de 300 mL", "Tout réveil nocturne pour uriner", "Toute envie pressante")))
C(Carte("v71-125-10", "125-07", "imagerie", "Une vessie irritée chez un fumeur", "unique", 2,
    "Urgenturie nouvelle à 65 ans, 40 paquets-années, ECBU stérile : quels examens ?",
    ["Cytologie urinaire et cystoscopie"],
    ["Carcinome in situ", "Même sans hématurie"],
    "Examens",
    "Un anticholinergique masquerait le cancer.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Cytologie urinaire et cystoscopie", "Urographie et scintigraphie", "PSA et testostérone", "Calendrier et rééducation seuls")))
C(Carte("v71-125-11", "125-04", "prises-en-charge", "Mesurer avant d’opérer", "unique", 2,
    "Fuites d’effort de la femme : à quel moment faire le bilan urodynamique ?",
    ["Avant une chirurgie"],
    ["Sphincter à évaluer", "Pas en première intention"],
    "Moment",
    "Il dépiste une hyperactivité ou une vessie qui se vide mal.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Avant une chirurgie", "Avant tout interrogatoire", "Avant la rééducation périnéale", "Avant l’ECBU")))
C(Carte("v71-125-12", "125-03", "etiologies", "Après l’opération", "unique", 1,
    "Homme qui fuit en toussant : quelle intervention chercher ?",
    ["Prostatectomie"],
    ["Sphincter strié", "Sphincter artificiel parfois"],
    "Cause",
    "La rééducation débute souvent avant l’opération.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Prostatectomie", "Vasectomie", "Appendicectomie", "Cure de hernie")))
C(Carte("v71-125-13", "125-03", "mecanismes", "Un muscle trop pressé", "unique", 1,
    "Vessie hyperactive : quel muscle se contracte sans prévenir ?",
    ["Détrusor"],
    ["Récepteurs muscariniques", "Mirabégron"],
    "Muscle",
    "Les anticholinergiques le relâchent.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Détrusor", "Sphincter strié", "Releveur de l’anus", "Psoas")))
C(Carte("v71-125-14", "125-10", "etiologies", "Le barrage du soir", "unique", 1,
    "Nycturie avec jet faible chez l’homme : quelle cause rechercher ?",
    ["Une hypertrophie bénigne de la prostate"],
    ["Pollakiurie", "Vidange incomplète"],
    "Cause",
    "Un toucher rectal et un débit urinaire orientent.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Une hypertrophie bénigne de la prostate", "Un diabète insipide", "Une insuffisance surrénale", "Un syndrome néphrotique")))
C(Carte("v71-125-15", "125-10", "prises-en-charge", "Vider les chevilles avant la nuit", "unique", 2,
    "Nycturie par œdèmes : quelle mesure simple dans la journée ?",
    ["Surélever les jambes l’après-midi"],
    ["Mobiliser l’eau", "Contention"],
    "Mesure",
    "L’eau des chevilles est ainsi éliminée avant le coucher.",
    ("Collège français des urologues · Référentiel, item 125 Troubles de la miction et incontinence urinaire", "https://www.urofrance.org"), saisie=unique("+Surélever les jambes l’après-midi", "Boire davantage au dîner", "Prendre le diurétique au coucher", "Marcher pieds nus")))
