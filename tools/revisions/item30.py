"""Item 30 · Prématurité et retard de croissance intra-utérin : facteurs de risque et prévention."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("CNGOF · Recommandations pour la pratique clinique : retard de croissance intra-utérin (2013), prévention de la prématurité spontanée (2016)", "https://www.cngof.fr")
HAS = ("HAS · Prise en charge du nouveau-né à risque d’infection néonatale bactérienne précoce (≥ 34 SA), 2017", "https://www.has-sante.fr")
PED = ("Collège national des pédiatres universitaires · Pédiatrie, items 30 et 40", "https://www.sfpediatrie.com")

LOT = Lot(items=[30], theme={30: "gyn"}, icone={30: "child"}, etiquette={30: "Prématurité et RCIU"})
C = LOT.cartes.append

C(Carte("prem-inbp", "30-01", "signes", "Infection bactérienne néonatale", "multi", 1,
    "Signes d’infection bactérienne néonatale précoce ?",
    ["Tout signe anormal sans autre cause"],
    ["Température", "Hémodynamique"],
    "INBP",
    "Tout nouveau-né qui va mal, sans cause évidente, est a priori infecté : fièvre (> 38 °C) ou hypothermie (< 36 °C), tachycardie (> 160/min) ou bradycardie, signes de détresse respiratoire, troubles hémodynamiques (temps de recoloration > 3 s, marbrures, teint gris), troubles neurologiques (hypotonie, léthargie, convulsions), troubles digestifs (refus de boire, vomissements). Facteurs de risque : portage de streptocoque B sans antibioprophylaxie complète, fièvre maternelle > 38 °C, rupture des membranes > 12 h, prématurité spontanée < 37 SA. Urgence : hémoculture, ponction lombaire si possible, antibiothérapie probabiliste (amoxicilline + aminoside ± céfotaxime).",
    HAS, saisie=multiple("+Hypothermie", "+Teint gris", "+Refus de boire", "+Temps de recoloration supérieur à 3 secondes", "Ictère apparu au troisième jour isolé", "Érythème toxique isolé")))
C(Carte("prem-inbp-ancien", "30-01", "prises-en-charge", "Infection bactérienne néonatale", "sort", 3,
    "Ancienne ou actuelle pratique face au risque d’infection néonatale ?",
    ["Surveillance clinique standardisée : actuelle"],
    ["HAS 2017", "ANAES 2002"],
    "Ancien ou actuel",
    "Les recommandations ANAES 2002 reposaient sur des critères anamnestiques majeurs et mineurs, des prélèvements gastriques et périphériques et une CRP répétée chez les nouveau-nés à risque. Les recommandations HAS 2017 (nouveau-nés ≥ 34 SA) les ont remplacées : surveillance clinique standardisée et rapprochée pendant 48 h (température, FC, FR, coloration, tonus, comportement), prélèvements et antibiothérapie seulement si signes cliniques ou risque élevé ; plus de liquide gastrique ni de CRP systématiques.",
    HAS, saisie=tri("Ancienne (ANAES 2002)", "Actuelle (HAS 2017)", a=["Liquide gastrique systématique", "CRP systématique à la naissance", "Critères anamnestiques majeurs et mineurs"], b=["Surveillance clinique standardisée 48 h", "Hémoculture si signes cliniques", "Antibiothérapie si nouveau-né symptomatique"])))
C(Carte("prem-detresse", "30-02", "signes", "Détresse respiratoire néonatale", "multi", 1,
    "Signes de détresse respiratoire du nouveau-né ?",
    ["Polypnée, signes de lutte, cyanose, apnées"],
    ["Silverman", "Fréquence"],
    "Détresse respiratoire",
    "Détresse respiratoire néonatale : polypnée (> 60/min), signes de lutte cotés par le score de Silverman (battement des ailes du nez, tirage intercostal, entonnoir xiphoïdien, balancement thoraco-abdominal, geignement expiratoire ; 0 à 10), cyanose ou désaturation, apnées (signe de gravité, surtout chez le prématuré). Causes : retard de résorption du liquide pulmonaire (césarienne), maladie des membranes hyalines (prématuré, déficit en surfactant), inhalation méconiale, infection, pneumothorax, hernie diaphragmatique, cardiopathie.",
    PED, saisie=multiple("+Polypnée supérieure à 60 par minute", "+Geignement expiratoire", "+Battement des ailes du nez", "+Balancement thoraco-abdominal", "Fréquence respiratoire de 40 par minute", "Bradypnée isolée à 30 par minute rassurante")))
C(Carte("prem-rciu", "30-03", "maladies", "RCIU : définition et facteurs de risque", "truefalse", 2,
    "Retard de croissance intra-utérin : vrai ou faux ?",
    ["PAG : poids < 10e percentile"],
    ["Percentile", "Croissance"],
    "RCIU",
    "Petit poids pour l’âge gestationnel (PAG) : poids (ou estimation échographique) < 10e percentile ; sévère < 3e percentile. RCIU : PAG avec arguments en faveur d’un défaut de croissance pathologique (arrêt ou infléchissement de la croissance, anomalies Doppler) ; un PAG peut être constitutionnel (CNGOF 2013). Facteurs de risque : maternels (HTA, prééclampsie, tabac, alcool, drogues, dénutrition, âge > 35 ans, maladie chronique, antécédent de RCIU), fœtaux (aneuploïdies, infection à CMV, malformations, grossesse multiple), placentaires (insuffisance vasculaire). Prévention : arrêt du tabac, aspirine 100-160 mg/j avant 16 SA si antécédent de prééclampsie sévère ou de RCIU vasculaire.",
    CNGOF, saisie=vrai_faux("V Le seuil du PAG est le 10e percentile | Le seuil du PAG est le 50e percentile", "V Le tabac est un facteur de risque | Le tabac protège du RCIU", "V L’infection à CMV peut le provoquer | L’infection à CMV est sans effet sur la croissance fœtale", "F Un PAG est pathologique par définition | Un PAG peut être constitutionnel", "F L’aspirine se débute après 30 SA | L’aspirine se débute avant 16 SA")))
C(Carte("prem-prematurite", "30-04", "maladies", "Prématurité : définition et facteurs de risque", "multi", 1,
    "Prématurité : vrais énoncés ?",
    ["Naissance avant 37 SA"],
    ["Seuil", "Col"],
    "Prématurité",
    "Prématurité : naissance avant 37 SA révolues (OMS) ; tardive 34-36 SA, modérée 32-33 SA, grande 28-31 SA, extrême < 28 SA ; ≈ 7 % des naissances en France. Prématurité spontanée (travail ou rupture prématurée des membranes) : antécédent d’accouchement prématuré (principal facteur), col court < 25 mm, grossesse multiple, infections (urinaire, vaginose), malformations utérines, conisation, précarité, âges extrêmes, tabac, travail pénible. Prématurité induite (décision médicale) : prééclampsie, RCIU, hématome rétroplacentaire, placenta prævia. Prévention : progestérone vaginale si col court, cerclage selon antécédents, arrêt du tabac, dépistage de la bactériurie ; corticothérapie anténatale avant 34 SA et sulfate de magnésium avant 32 SA pour limiter les complications.",
    CNGOF, saisie=multiple("+Naissance avant 37 semaines d’aménorrhée", "+L’antécédent d’accouchement prématuré est le principal facteur", "+Le col court est un facteur de risque", "+La corticothérapie anténatale réduit les complications", "La grande prématurité est avant 24 SA", "La prééclampsie cause une prématurité spontanée")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "prem-inbp": "lot-030-01",
    "prem-detresse": "lot-030-02",
    "prem-rciu": "lot-030-03",
    "prem-prematurite": "lot-030-04"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("prem-v-silv", "030-02", "scores", "Détresse respiratoire du nouveau-né", "single", 6,
    "Nouveau-né : score évaluant les signes de lutte respiratoire ?",
    ["Score de Silverman"],
    ["Balancement", "Tirage", "Geignement"],
    "Lutte",
    "Détresse respiratoire du nouveau-né : polypnée (> 60/min), signes de lutte cotés par le score de Silverman (balancement thoraco-abdominal, tirage, entonnoir xiphoïdien, battement des ailes du nez, geignement expiratoire), cyanose, apnées.",
    PED, saisie=unique("+Score de Silverman", "Score d’Apgar", "Score de Glasgow", "Score de Wells")))
C(Carte("prem-v-rciu", "030-03", "etiologies", "Facteurs de risque du RCIU", "single", 6,
    "Facteur de risque maternel de retard de croissance intra-utérin ?",
    ["Tabagisme"],
    ["Cigarette", "Placenta", "Vasoconstriction"],
    "Évitable",
    "RCIU : petit poids pour l’âge gestationnel (< 10e percentile) avec arguments de restriction de croissance. Facteurs : tabac, alcool, drogues, HTA et pré-éclampsie, maladie chronique maternelle, infections (CMV), anomalies chromosomiques, grossesse multiple, dénutrition.",
    CNGOF, saisie=unique("+Tabagisme", "Diabète gestationnel", "Multiparité", "Grande taille maternelle")))
C(Carte("prem-v-def", "030-04", "seuils", "Définition de la prématurité", "truefalse", 6,
    "Prématurité : vrai ou faux ?",
    ["Avant 37 SA, grande avant 32"],
    ["Terme", "Seuils", "Jumeaux"],
    "Définitions",
    "Prématurité : naissance avant 37 SA ; grande prématurité avant 32 SA ; très grande prématurité avant 28 SA. Facteurs : grossesse multiple, infection, rupture prématurée des membranes, pré-éclampsie, malformations utérines, antécédent de prématurité, conditions socio-économiques.",
    CNGOF, saisie=vrai_faux("V La prématurité est une naissance avant 37 SA | La prématurité est une naissance avant 32 SA",
                            "V La grande prématurité est avant 32 SA | La grande prématurité est avant 37 SA",
                            "F Une grossesse gémellaire protège de la prématurité | Une grossesse gémellaire expose à la prématurité")))
C(Carte("prem-w-detr", "030-02", "signes", "Détresse respiratoire néonatale", "single", 6,
    "Nouveau-né : signe de lutte respiratoire du score de Silverman ?",
    ["Geignement expiratoire"],
    ["Expiration", "Bruit", "Lutte"],
    "Signe audible",
    "Score de Silverman : battement des ailes du nez, tirage intercostal, entonnoir xiphoïdien, balancement thoracoabdominal, geignement expiratoire (0 à 2 chacun). Associer polypnée (> 60/min), cyanose, apnées.",
    PED, saisie=unique("+Geignement expiratoire", "Bradypnée", "Toux", "Hoquet")))
C(Carte("prem-w-rciu", "030-03", "seuils", "RCIU", "single", 6,
    "Petit poids pour l’âge gestationnel : seuil ?",
    ["< 10e percentile"],
    ["Courbe", "Biométrie", "Sévère < 3e"],
    "Définition",
    "Petit pour l’âge gestationnel : poids (ou biométrie) < 10e percentile ; sévère < 3e percentile. RCIU : PAG associé à un défaut de croissance (arrêt ou infléchissement de la croissance, anomalies Doppler). Facteurs : vasculaires (HTA, pré-éclampsie), tabac, infections, anomalies chromosomiques.",
    CNGOF, saisie=unique("+< 10e percentile", "< 50e percentile", "< 25e percentile", "< 2 500 g")))
C(Carte("prem-w-prema", "030-04", "seuils", "Prématurité", "single", 6,
    "Grande prématurité : terme ?",
    ["28 à 31 SA + 6 j"],
    ["Classes", "Semaines", "Pronostic"],
    "Classification",
    "Prématurité : naissance < 37 SA. Prématurité moyenne 32-36 SA, grande prématurité 28-31 SA, très grande prématurité < 28 SA. Facteurs de risque : antécédent d’accouchement prématuré, grossesse multiple, infection, béance cervicale, conditions socio-économiques.",
    PED, saisie=unique("+28 à 31 SA + 6 j", "32 à 36 SA", "< 24 SA", "37 à 38 SA")))
C(Carte("prem-w-inn", "030-01", "signes", "Infection néonatale", "single", 6,
    "Infection bactérienne néonatale précoce : germe principal ?",
    ["Streptocoque du groupe B"],
    ["Portage vaginal", "Antibioprophylaxie", "Accouchement"],
    "Germe principal",
    "Infection néonatale précoce : streptocoque du groupe B, E. coli. Signes : tout signe anormal (température instable, détresse respiratoire, troubles hémodynamiques, geignement, troubles neurologiques). Facteurs : portage SGB, rupture prolongée des membranes, fièvre maternelle.",
    HAS, saisie=unique("+Streptocoque du groupe B", "Staphylococcus aureus", "Pneumocoque", "Pseudomonas aeruginosa")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("prem-x-in1", "030-01", "etiologies", "Infection néonatale précoce", "multi", 5,
    "Facteurs de risque d’infection bactérienne néonatale précoce ?",
    ["Fièvre maternelle > 38 °C", "Rupture des membranes > 12 h", "Prématurité spontanée < 37 SA", "Portage du streptocoque B non couvert"],
    ["Mère", "Poche des eaux", "Terme"],
    "Anamnèse infectieuse",
    "Facteurs de risque d’infection néonatale précoce : portage de streptocoque B sans antibioprophylaxie complète, fièvre maternelle > 38 °C pendant le travail, rupture des membranes > 12 h, prématurité spontanée < 37 SA, antécédent d’infection néonatale à streptocoque B.",
    HAS, saisie=multiple("+Fièvre maternelle > 38 °C", "+Rupture des membranes > 12 h", "+Prématurité spontanée < 37 SA", "+Portage du streptocoque B non couvert", "Césarienne programmée", "Diabète gestationnel équilibré")))
C(Carte("prem-x-in2", "030-01", "signes", "Infection néonatale précoce", "match", 5,
    "Associe chaque appareil à un signe d’infection néonatale.",
    ["Respiratoire : geignement"],
    ["Poumon", "Circulation", "Cerveau", "Ventre"],
    "Sémiologie",
    "Tout nouveau-né qui va mal est a priori infecté : signes de détresse respiratoire (geignement, polypnée), troubles hémodynamiques (allongement du temps de recoloration, tachycardie, marbrures), troubles neurologiques (hypotonie, convulsions), troubles digestifs (refus de boire, vomissements), fièvre ou hypothermie.",
    HAS, saisie=appariement(("Respiratoire", "Geignement expiratoire"), ("Hémodynamique", "Temps de recoloration allongé"), ("Neurologique", "Hypotonie"), ("Digestif", "Refus de boire"))))
C(Carte("prem-x-in3", "030-01", "prises-en-charge", "Infection néonatale précoce", "order", 5,
    "Nouveau-né symptomatique suspect d’infection : ordonne la prise en charge.",
    ["Hémoculture"],
    ["Prélèvements", "Méninges", "Probabiliste"],
    "Séquence",
    "Nouveau-né symptomatique : hémoculture, ponction lombaire si l’état le permet, puis antibiothérapie IV probabiliste sans délai (amoxicilline + aminoside ± céfotaxime), réévaluée à 48 h selon les cultures.",
    HAS, saisie=ordre("Hémoculture", "Ponction lombaire si possible", "Antibiothérapie IV probabiliste", "Réévaluation à 48 heures")))
C(Carte("prem-x-in4", "030-01", "medicaments", "Infection néonatale précoce", "single", 5,
    "Infection néonatale précoce : antibiothérapie probabiliste ?",
    ["Amoxicilline + aminoside"],
    ["Streptocoque B", "E. coli", "Listeria"],
    "Probabiliste",
    "Antibiothérapie probabiliste de l’infection néonatale précoce : amoxicilline + aminoside (gentamicine), ± céfotaxime si suspicion de méningite ou de E. coli ; elle couvre streptocoque B, E. coli et Listeria.",
    HAS, saisie=unique("+Amoxicilline + aminoside", "Vancomycine", "Azithromycine", "Ceftriaxone orale")))
C(Carte("prem-x-in5", "030-01", "prises-en-charge", "Nouveau-né asymptomatique à risque", "truefalse", 5,
    "Nouveau-né asymptomatique avec facteur de risque infectieux : vrai ou faux ?",
    ["Vrai"],
    ["Clinique", "Durée", "Prélèvements"],
    "Conduite",
    "Nouveau-né asymptomatique à terme avec facteur de risque : surveillance clinique standardisée rapprochée pendant 48 h (température, FC, FR, coloration, tonus, alimentation) ; les prélèvements gastriques et la CRP systématiques sont abandonnés.",
    HAS, saisie=vrai_faux("V Une surveillance clinique rapprochée de 48 h suffit | Une antibiothérapie IV est débutée d’emblée",
                         "V Le liquide gastrique n’est plus prélevé | Le liquide gastrique est prélevé chez chaque nouveau-né",
                         "V L’apparition d’un signe impose des prélèvements | L’apparition d’un signe justifie d’attendre 48 h")))
C(Carte("prem-x-in6", "030-01", "signes", "Infection néonatale précoce", "single", 5,
    "Nouveau-né à H12, geignement et teint gris, mère fébrile : conduite ?",
    ["Prélèvements puis antibiotiques IV"],
    ["A priori infecté", "Urgence", "Sans délai"],
    "Réflexe",
    "Tout nouveau-né qui présente un signe anormal sans autre cause est a priori infecté : hémoculture, ponction lombaire si possible, puis antibiothérapie IV sans délai.",
    HAS, saisie=unique("+Prélèvements puis antibiotiques IV", "Surveillance clinique 48 h", "Radiographie puis attendre", "Sortie de maternité")))
C(Carte("prem-x-in7", "030-01", "germes", "Infection néonatale précoce", "multi", 5,
    "Germes de l’infection néonatale précoce ?",
    ["Streptocoque du groupe B", "Escherichia coli", "Listeria monocytogenes"],
    ["Voie vaginale", "Entérobactérie", "Bacille Gram positif"],
    "Microbiologie",
    "Infection néonatale précoce : streptocoque du groupe B (premier germe), Escherichia coli (surtout chez le prématuré), Listeria monocytogenes (rare) ; d’où l’association amoxicilline + aminoside.",
    HAS, saisie=multiple("+Streptocoque du groupe B", "+Escherichia coli", "+Listeria monocytogenes", "Staphylocoque blanc", "Pneumocoque")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("prem-z-dr1", "030-02", "scores", "Score de Silverman", "multi", 5,
    "Critères du score de Silverman ?",
    ["Tirage intercostal", "Entonnoir xiphoïdien", "Geignement expiratoire"],
    ["Côtes", "Sternum", "Expiration"],
    "Score",
    "Le score de Silverman cote 5 signes de lutte de 0 à 2 chacun : balancement thoraco-abdominal, tirage intercostal, entonnoir xiphoïdien, battement des ailes du nez, geignement expiratoire.",
    PED, saisie=multiple("+Tirage intercostal", "+Entonnoir xiphoïdien", "+Geignement expiratoire", "Fréquence cardiaque", "Coloration des extrémités")))
C(Carte("prem-z-dr2", "030-02", "maladies", "Causes chez le prématuré", "match", 5,
    "Associez la détresse respiratoire néonatale à son mécanisme.",
    ["Maladie des membranes hyalines : déficit en surfactant", "Détresse transitoire : retard de résorption du liquide pulmonaire"],
    ["Prématurité", "Césarienne", "Méconium"],
    "Causes",
    "Maladie des membranes hyalines : déficit en surfactant du grand prématuré ; détresse respiratoire transitoire : retard de résorption du liquide pulmonaire (césarienne programmée) ; inhalation méconiale ; infection néonatale.",
    PED, saisie=appariement(("Maladie des membranes hyalines", "Déficit en surfactant"), ("Détresse respiratoire transitoire", "Retard de résorption du liquide pulmonaire"), ("Inhalation méconiale", "Liquide amniotique teinté"))))
C(Carte("prem-z-dr3", "030-02", "seuils", "Cotation", "single", 5,
    "Score de Silverman : cotation de chaque critère ?",
    ["0 à 2"],
    ["Points", "Gravité", "Cinq signes"],
    "Score",
    "Chaque critère est coté de 0 à 2 (total 0 à 10) ; plus le score est élevé, plus la détresse est sévère.",
    PED, saisie=unique("+0 à 2", "0 à 10", "1 à 5", "0 à 1")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("prem-s-def1", "030-04", "seuils", "Prématurité tardive", "single", 5,
    "Naissance à 35 SA : catégorie de prématurité ?",
    ["Prématurité tardive"],
    ["34-36 SA", "Classe", "Terme"],
    "Définition",
    "Prématurité : naissance avant 37 SA ; tardive 34-36 SA, modérée 32-33 SA, grande prématurité 28-31 SA, très grande avant 28 SA ; sulfate de magnésium avant 32 SA pour la neuroprotection, corticothérapie anténatale avant 34 SA.",
    CNGOF, saisie=unique("+Prématurité tardive", "Prématurité modérée", "Grande prématurité", "Très grande")))
C(Carte("prem-s-fdr1", "030-04", "etiologies", "Facteurs de risque", "single", 5,
    "Principal facteur de risque d’accouchement prématuré spontané ?",
    ["Antécédent d’accouchement prématuré"],
    ["Histoire obstétricale", "Récidive", "Col"],
    "Facteurs",
    "Facteurs de risque de prématurité spontanée : antécédent d’accouchement prématuré, col court, grossesse multiple, infection (vaginose, infection urinaire), malformation utérine, tabac, précarité, âges extrêmes.",
    CNGOF, saisie=unique("+Antécédent d’accouchement prématuré", "Groupe sanguin O", "Parité élevée", "Taille maternelle > 1,70 m")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("prem-g-rci1", "030-03", "methodologie", "RCIU : prévention", "single", 5,
    "Antécédent de prééclampsie sévère avec RCIU : prévention à la grossesse suivante ?",
    ["Aspirine avant 16 SA"],
    ["Placenta", "Dose"],
    "Prévention",
    "RCIU : PAG (< 10e percentile) avec arguments pour un défaut de croissance pathologique (infléchissement, Doppler anormal). Facteurs de risque : tabac, HTA, prééclampsie, malformations, infections, grossesse multiple. Aspirine 100-160 mg/j avant 16 SA si antécédent de prééclampsie sévère ou RCIU vasculaire.",
    CNGOF, saisie=unique("+Aspirine avant 16 SA", "Héparine", "Repos strict au lit", "Corticoïdes à 20 SA")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("prem-p-def1", "030-04", "seuils", "Degrés de prématurité", "match", 3,
    "Terme de naissance et degré de prématurité : appariez.",
    ["Appariement"],
    ["Naissance", "Terme"],
    "Classification",
    "Extrême prématurité : < 28 SA. Grande prématurité : 28-31 SA. Prématurité modérée : 32-33 SA. Prématurité tardive : 34-36 SA. Environ 7 % des naissances en France.",
    CNGOF, saisie=appariement(("Avant 28 SA", "Extrême prématurité"), ("28 à 31 SA", "Grande prématurité"), ("32 à 33 SA", "Prématurité modérée"), ("34 à 36 SA", "Prématurité tardive"))))
C(Carte("prem-p-pre1", "030-04", "medicaments", "Neuroprotection du prématuré", "unique", 4,
    "Accouchement imminent avant 32 SA : traitement neuroprotecteur ?",
    ["Sulfate de magnésium"],
    ["Naissance", "Cerveau"],
    "Prévention",
    "Le sulfate de magnésium avant 32 SA limite les complications neurologiques (paralysie cérébrale) ; corticothérapie anténatale avant 34 SA ; progestérone vaginale si col court.",
    CNGOF, saisie=unique("+Sulfate de magnésium", "Progestérone intramusculaire", "Aspirine à faible dose", "Nifédipine au long cours")))
C(Carte("prem-p-dr1", "030-02", "signes", "Détresse respiratoire néonatale", "multiple", 4,
    "Nouveau-né en détresse respiratoire : causes à évoquer ?",
    ["Infection néonatale", "Pneumothorax", "Hernie diaphragmatique", "Retard de résorption après césarienne"],
    ["Nouveau-né", "Silverman"],
    "Étiologies",
    "Score de Silverman (total 0 à 10) pour la gravité ; causes : retard de résorption du liquide pulmonaire (césarienne programmée), maladie des membranes hyalines du prématuré, infection néonatale, inhalation méconiale, pneumothorax, hernie diaphragmatique.",
    PED, saisie=multiple("+Infection néonatale", "+Pneumothorax", "+Hernie diaphragmatique", "+Retard de résorption après césarienne", "Asthme du nourrisson", "Bronchiolite à VRS à J1")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("prem-q2-rciu1", "030-03", "maladies", "PAG ou RCIU", "truefalse", 3,
    "Petit poids pour l’âge gestationnel et RCIU : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Croissance", "Fœtus"],
    "Définition",
    "PAG : poids (ou estimation échographique) < 10e percentile. RCIU (restriction de croissance) : PAG avec arguments en faveur d’un défaut de croissance pathologique (infléchissement, doppler anormal). Facteurs : maladie chronique maternelle, HTA, tabac, anomalie chromosomique, infection.",
    CNGOF, saisie=vrai_faux("V PAG sous le 10e percentile | PAG sous le 50e percentile", "V RCIU : défaut de croissance pathologique | RCIU : synonyme strict de PAG", "V HTA maternelle : facteur | HTA maternelle : protectrice")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("prem-z2-rciu1", "030-03", "maladies", "PAG et RCIU", "truefalse", 2,
    "RCIU : Doppler et seuil de sévérité, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fœtus", "Croissance"],
    "Définitions",
    "Petit poids pour l’âge gestationnel : poids ou estimation échographique < 10e percentile. RCIU : PAG avec arguments de restriction de croissance (infléchissement de la croissance, anomalies Doppler) ; sévère < 3e percentile. Causes : vasculaires (prééclampsie), maladie chronique maternelle, tabac, infections, anomalies chromosomiques.",
    CNGOF, saisie=vrai_faux("V RCIU : anomalies Doppler possibles | RCIU : Doppler sans intérêt", "V Sévère < 3e percentile | Sévère < 50e percentile", "V Maladie chronique maternelle | Maladie maternelle protectrice")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("prem-a3-dr1", "030-02", "etiologies", "Détresse respiratoire néonatale : causes", "multiple", 2,
    "Détresse respiratoire du nouveau-né : causes possibles ?",
    ["Inhalation méconiale", "Hernie diaphragmatique", "Cardiopathie"],
    ["Silverman", "Polypnée"],
    "Causes",
    "Détresse respiratoire néonatale : maladie des membranes hyalines (prématuré), retard de résorption du liquide pulmonaire, inhalation méconiale, infection néonatale, pneumothorax, hernie diaphragmatique, cardiopathie.",
    PED, saisie=multiple("+Inhalation méconiale", "+Hernie diaphragmatique", "+Cardiopathie", "Ictère physiologique", "Hypocalcémie tardive de J10")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("prem-i3-silv1", "030-02", "scores", "Score de Silverman", "truefalse", 2,
    "Score de Silverman du nouveau-né : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nouveau-né", "Respiration"],
    "Silverman",
    "Le score de Silverman cote 5 signes de lutte de 0 à 2 chacun (total 0 à 10) : battement des ailes du nez, tirage, entonnoir xiphoïdien, balancement thoraco-abdominal, geignement ; plus il est élevé, plus la détresse est grave ; associer cyanose et désaturation.",
    PED, saisie=vrai_faux("V Cinq signes cotés de 0 à 2 | Cinq signes cotés de 0 à 4", "V Total de 0 à 10 | Total de 0 à 20", "F Score élevé : détresse légère | Score élevé : détresse grave")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("prem-t3-rciu1", "030-03", "maladies", "RCIU : définition", "unique", 2,
    "RCIU : définition par rapport au petit poids pour l’âge gestationnel ?",
    ["PAG avec arguments de restriction"],
    ["Fœtus", "Croissance"],
    "Définition",
    "Petit poids pour l’âge gestationnel (PAG) : estimation échographique < 10e percentile ; retard de croissance intra-utérin (RCIU) : PAG avec arguments de restriction de croissance (arrêt ou infléchissement de la croissance, anomalies Doppler) (CNGOF 2013) ; facteurs de risque maternels, placentaires et fœtaux.",
    CNGOF, saisie=unique("+PAG avec arguments de restriction", "Poids de naissance inférieur à 2 500 g quel que soit le terme", "Tout PAG sous le 3e percentile, sans autre critère", "Naissance avant 37 SA")))
C(Carte("prem-t3-prog1", "030-04", "medicaments", "Col court : prévention", "unique", 2,
    "Col court asymptomatique au 2e trimestre : prévention de l’accouchement prématuré ?",
    ["Progestérone vaginale"],
    ["Grossesse", "Col"],
    "Prévention",
    "Prématurité : ≈ 7 % des naissances en France ; facteurs de risque : antécédent d’accouchement prématuré, grossesse multiple, infections, rupture prématurée des membranes, conditions socio-économiques ; progestérone vaginale si col court ; pas de repos strict au lit.",
    CNGOF, saisie=unique("+Progestérone vaginale", "Repos strict au lit", "Tocolyse prolongée", "Cerclage systématique")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-030-01", "030-03", "etiologies", "RCIU", "unique", 5,
    "RCIU précoce et harmonieux : quelle famille de causes évoquer d’abord ?",
    ["Causes fœtales"],
    ["Périmètre crânien également petit", "Avant 24 SA"],
    "Étiologie",
    "Un RCIU précoce touchant tous les paramètres évoque une anomalie chromosomique, un syndrome ou une infection (CMV) ; tardif et dysharmonieux, une cause vasculaire.",
    ("CNGOF · Recommandations pour la pratique clinique : retard de croissance intra-utérin (2013), prévention de la prématurité spontanée (2016)", "https://www.cngof.fr"), saisie=unique("+Causes fœtales", "Tabagisme maternel", "Prééclampsie", "Dénutrition maternelle")))
C(Carte("v70-030-02", "030-03", "imagerie", "RCIU", "unique", 5,
    "RCIU vasculaire : quel Doppler s’altère en premier dans la surveillance fœtale ?",
    ["Artère ombilicale"],
    ["Résistances placentaires", "Diastole diminuée"],
    "Imagerie",
    "La baisse puis l’inversion du flux diastolique ombilical traduisent des résistances placentaires élevées.",
    ("CNGOF · Recommandations pour la pratique clinique : retard de croissance intra-utérin (2013), prévention de la prématurité spontanée (2016)", "https://www.cngof.fr"), saisie=unique("+Artère ombilicale", "Veine cave inférieure", "Artère rénale", "Aorte thoracique")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-030-03", "030-04", "sante-publique", "Prématurité", "unique", 4,
    "Naissances prématurées en France : quelle fréquence ?",
    ["≈ 7 %"],
    ["Avant 37 SA", "Une majorité tardive"],
    "Santé publique",
    "Environ 7 % des naissances, dont la plupart entre 32 et 36 SA.",
    ("CNGOF · Recommandations pour la pratique clinique : retard de croissance intra-utérin (2013), prévention de la prématurité spontanée (2016)", "https://www.cngof.fr"), saisie=unique("+≈ 7 %", "≈ 1 %", "≈ 15 %", "≈ 25 %")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-030-04", "030-03", "imagerie", "Retard de croissance", "unique", 7,
    "RCIU : quel Doppler maternel dépiste un placenta à risque ?",
    ["Artères utérines"],
    ["Notch", "22 SA"],
    "Imagerie",
    "Le Doppler ombilical, lui, étudie le fœtus.",
    ("CNGOF · Recommandations pour la pratique clinique : retard de croissance intra-utérin (2013), prévention de la prématurité spontanée (2016)", "https://www.cngof.fr"), saisie=unique("+Artères utérines", "Veines iliaques", "Artère rénale", "Aorte abdominale")))
C(Carte("v70-030-05", "030-04", "scores", "Prématurité", "unique", 6,
    "Né à 32 SA, il a 4 mois : quel âge corrigé ?",
    ["2 mois"],
    ["Terme théorique 41 SA", "Utile les premières années"],
    "Repère",
    "Le développement s’évalue en âge corrigé, les vaccins en âge réel.",
    ("CNGOF · Recommandations pour la pratique clinique : retard de croissance intra-utérin (2013), prévention de la prématurité spontanée (2016)", "https://www.cngof.fr"), saisie=unique("+2 mois", "4 mois", "6 mois", "3 semaines")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-030-06", "030-02", "signes", "Détresse respiratoire néonatale", "unique", 7,
    "Cyanose du nouveau-né : quel siège est banal à la naissance ?",
    ["Mains et pieds"],
    ["Acrocyanose des premières heures", "SpO2 normale"],
    "Anatomie",
    "La cyanose centrale est toujours anormale.",
    ("Collège national des pédiatres universitaires · Pédiatrie, items 30 et 40", "https://www.sfpediatrie.com"), saisie=unique("+Mains et pieds", "Langue", "Lèvres", "Tronc")))
C(Carte("v70-030-07", "030-02", "signes", "Détresse respiratoire néonatale", "unique", 7,
    "Score de Silverman : à partir de quelle valeur la détresse est-elle franche ?",
    ["Au-delà de 3"],
    ["Coté sur 10", "Assistance ventilatoire à discuter"],
    "Évaluation",
    "Un score de 0 est normal.",
    ("Collège national des pédiatres universitaires · Pédiatrie, items 30 et 40", "https://www.sfpediatrie.com"), saisie=unique("+Au-delà de 3", "Au-delà de 0", "Au-delà de 8", "Exactement 10")))
C(Carte("v71-030-01", "030-01", "medicaments", "Deux antibiotiques à l’aveugle", "unique", 1,
    "Sepsis des trois premiers jours de vie : quelle association débuter ?",
    ["Amoxicilline + aminoside"],
    ["Streptocoque B, E. coli, Listeria", "Voie veineuse"],
    "Traitement",
    "Elle couvre streptocoque B, Listeria et la plupart des E. coli.",
    ("HAS · Prise en charge du nouveau-né à risque d’infection néonatale bactérienne précoce (≥ 34 SA), 2017", "https://www.has-sante.fr"), saisie=unique("+Amoxicilline + aminoside", "Vancomycine + métronidazole", "Macrolide seul", "Ceftriaxone + rifampicine")))
C(Carte("v71-030-02", "030-01", "prises-en-charge", "Ne pas attendre la CRP", "unique", 1,
    "Nouveau-né symptomatique avec facteur de risque infectieux : que faire aussitôt ?",
    ["Prélèvements puis antibiotiques IV"],
    ["Hémoculture", "Ponction lombaire si stable"],
    "Conduite",
    "On arrête à 48 heures si l’hémoculture est stérile.",
    ("HAS · Prise en charge du nouveau-né à risque d’infection néonatale bactérienne précoce (≥ 34 SA), 2017", "https://www.has-sante.fr"), saisie=unique("+Prélèvements puis antibiotiques IV", "Simple surveillance six heures", "Antibiotique oral", "CRP à J3")))
C(Carte("v71-030-03", "030-02", "signes", "Dix points, mais à l’envers", "unique", 1,
    "Nouveau-né qui geint et creuse le thorax : quel score évalue sa lutte ?",
    ["Score de Silverman"],
    ["Cinq critères", "Zéro est le meilleur résultat"],
    "Score",
    "Il a cinq critères et zéro est normal.",
    ("Collège national des pédiatres universitaires · Pédiatrie, items 30 et 40", "https://www.sfpediatrie.com"), saisie=unique("+Score de Silverman", "Score de Glasgow", "Score d’Apgar", "Score de Bishop")))
C(Carte("v71-030-04", "030-02", "scores", "De rien à beaucoup", "unique", 2,
    "Détresse néonatale : entre quelles valeurs cote-t-on un item de Silverman ?",
    ["0 à 2"],
    ["Cinq items", "Total sur dix"],
    "Cotation",
    "Le total est sur dix.",
    ("Collège national des pédiatres universitaires · Pédiatrie, items 30 et 40", "https://www.sfpediatrie.com"), saisie=unique("+0 à 2", "0 à 1", "1 à 5", "0 à 4")))
C(Carte("v71-030-05", "030-02", "scores", "La barre de l’inquiétude", "unique", 2,
    "Score de Silverman : au-dessus de combien appelle-t-on le réanimateur ?",
    ["Au-delà de 3"],
    ["Détresse modérée puis sévère", "Support ventilatoire"],
    "Limite",
    "Il faut discuter un support ventilatoire.",
    ("Collège national des pédiatres universitaires · Pédiatrie, items 30 et 40", "https://www.sfpediatrie.com"), saisie=unique("+Au-delà de 3", "Au-delà de 0", "Au-delà de 8", "Au-delà de 9")))
C(Carte("v71-030-06", "030-02", "signes", "Des extrémités bleues", "unique", 1,
    "Dix minutes de vie, bébé rose et vigoureux : où une teinte bleue reste-t-elle normale ?",
    ["Mains et pieds"],
    ["Acrocyanose", "Quelques jours"],
    "Siège",
    "C’est l’acrocyanose, banale quelques jours.",
    ("Collège national des pédiatres universitaires · Pédiatrie, items 30 et 40", "https://www.sfpediatrie.com"), saisie=unique("+Mains et pieds", "Lèvres et langue", "Tronc et abdomen", "Visage entier")))
C(Carte("v71-030-07", "030-03", "sante-publique", "Deux cents grammes de moins", "unique", 6,
    "Quelle habitude maternelle réduit le poids de naissance d’environ 200 g ?",
    ["Tabagisme"],
    ["Dose-dépendant", "Vasoconstriction placentaire"],
    "Habitude",
    "L’arrêt avant 15 semaines efface une grande partie du risque.",
    ("CNGOF · Recommandations pour la pratique clinique : retard de croissance intra-utérin (2013), prévention de la prématurité spontanée (2016)", "https://www.cngof.fr"), saisie=unique("+Tabagisme", "Sédentarité", "Végétarisme", "Travail de bureau")))
C(Carte("v71-030-08", "030-04", "complications", "Deux bébés, un terme écourté", "unique", 6,
    "Grossesse gémellaire : quelle complication est la plus fréquente ?",
    ["Prématurité avant 37 SA"],
    ["Près d’une sur deux", "Utérus distendu"],
    "Complication",
    "Le suivi est donc rapproché dès le deuxième trimestre.",
    ("CNGOF · Recommandations pour la pratique clinique : retard de croissance intra-utérin (2013), prévention de la prématurité spontanée (2016)", "https://www.cngof.fr"), saisie=unique("+Prématurité avant 37 SA", "Dépassement de terme", "Macrosomie", "Oligoamnios isolé")))
C(Carte("v71-030-09", "030-04", "seuils", "Ce que l’on retire au calendrier", "unique", 6,
    "Né huit semaines trop tôt : combien retirer à son âge civil ?",
    ["2 mois"],
    ["Terme théorique", "Développement"],
    "Durée",
    "On applique cette correction pour juger les acquisitions.",
    ("CNGOF · Recommandations pour la pratique clinique : retard de croissance intra-utérin (2013), prévention de la prématurité spontanée (2016)", "https://www.cngof.fr"), saisie=unique("+2 mois", "1 mois", "3 mois", "6 mois")))
C(Carte("v71-030-10", "030-01", "signes", "Un bruit à chaque souffle", "unique", 5,
    "Infection néonatale : quel signe respiratoire s’entend sans stéthoscope ?",
    ["Geignement expiratoire"],
    ["Silverman", "Glotte freinée"],
    "Signe",
    "Le refus de boire et l’hypotonie sont aussi évocateurs.",
    ("HAS · Prise en charge du nouveau-né à risque d’infection néonatale bactérienne précoce (≥ 34 SA), 2017", "https://www.has-sante.fr"), saisie=unique("+Geignement expiratoire", "Rire étouffé", "Toux rauque", "Ronflement nasal")))
C(Carte("v71-030-11", "030-01", "prises-en-charge", "Un bébé qui va bien", "unique", 5,
    "Nouveau-né asymptomatique avec facteur de risque infectieux : quelle conduite ?",
    ["Surveillance clinique rapprochée de 48 h"],
    ["Toutes les quatre heures", "Fiche horaire"],
    "Conduite",
    "Le moindre signe fait prélever une hémoculture.",
    ("HAS · Prise en charge du nouveau-né à risque d’infection néonatale bactérienne précoce (≥ 34 SA), 2017", "https://www.has-sante.fr"), saisie=unique("+Surveillance clinique rapprochée de 48 h", "Antibiotique d’emblée dix jours", "Ponction lombaire systématique", "Retour immédiat au domicile")))
C(Carte("v71-030-12", "030-01", "prises-en-charge", "Des flacons muets", "unique", 5,
    "Nouveau-né suspect d’infection, antibiotique débuté : quelle étape ensuite ?",
    ["Réévaluation à 48 heures"],
    ["Hémoculture lue", "CRP répétée"],
    "Étape",
    "On arrête tout si l’enquête reste négative.",
    ("HAS · Prise en charge du nouveau-né à risque d’infection néonatale bactérienne précoce (≥ 34 SA), 2017", "https://www.has-sante.fr"), saisie=unique("+Réévaluation à 48 heures", "Relais oral le soir même", "Arrêt dès l’apyrexie", "Cure fixe de trois semaines")))
C(Carte("v71-030-13", "030-01", "etiologies", "Une colonisation maternelle", "unique", 5,
    "Infection bactérienne néonatale précoce : quel portage en est un facteur de risque ?",
    ["Streptocoque B non couvert"],
    ["Pénicilline quatre heures avant", "Prélèvement à 35 SA"],
    "Facteur",
    "Fièvre maternelle et rupture prolongée comptent aussi.",
    ("HAS · Prise en charge du nouveau-né à risque d’infection néonatale bactérienne précoce (≥ 34 SA), 2017", "https://www.has-sante.fr"), saisie=unique("+Streptocoque B non couvert", "Candida des plis", "Herpès labial guéri", "Lactobacille vaginal")))
C(Carte("v71-030-14", "030-03", "etiologies", "Un petit bien proportionné", "unique", 5,
    "Petit fœtus harmonieux dès 20 SA : quel groupe d’étiologies en premier ?",
    ["Causes fœtales"],
    ["Caryotype et CMV", "Alcool"],
    "Groupe",
    "Une origine vasculaire donne plutôt un retard tardif et dysharmonieux.",
    ("CNGOF · Recommandations pour la pratique clinique : retard de croissance intra-utérin (2013), prévention de la prématurité spontanée (2016)", "https://www.cngof.fr"), saisie=unique("+Causes fœtales", "Causes placentaires", "Causes nutritionnelles", "Causes utérines")))
C(Carte("v71-030-15", "030-04", "medicaments", "Protéger un cerveau fragile", "unique", 4,
    "Prévention de la paralysie cérébrale du grand prématuré : quelle perfusion maternelle ?",
    ["Sulfate de magnésium"],
    ["Avant 32 SA", "Réflexes surveillés"],
    "Perfusion",
    "Les corticoïdes protègent surtout les poumons.",
    ("CNGOF · Recommandations pour la pratique clinique : retard de croissance intra-utérin (2013), prévention de la prématurité spontanée (2016)", "https://www.cngof.fr"), saisie=unique("+Sulfate de magnésium", "Nifédipine", "Atosiban", "Ocytocine")))
C(Carte("v71-030-16", "030-04", "sante-publique", "Naître trop tôt", "unique", 4,
    "Avant 37 SA en France : quelle part des naissances ?",
    ["≈ 7 %"],
    ["Stable", "Grossesses multiples"],
    "Part",
    "La grande majorité naît entre 32 et 36 SA.",
    ("CNGOF · Recommandations pour la pratique clinique : retard de croissance intra-utérin (2013), prévention de la prématurité spontanée (2016)", "https://www.cngof.fr"), saisie=unique("+≈ 7 %", "≈ 1 %", "≈ 20 %", "≈ 35 %")))
C(Carte("v71-030-17", "030-03", "medicaments", "Une deuxième grossesse", "unique", 5,
    "Première grossesse compliquée d’éclampsie : quelle prévention la fois suivante ?",
    ["Aspirine avant 16 SA"],
    ["100 à 160 mg", "Jusqu’à 36 SA"],
    "Prévention",
    "Elle agit sur l’invasion trophoblastique.",
    ("CNGOF · Recommandations pour la pratique clinique : retard de croissance intra-utérin (2013), prévention de la prématurité spontanée (2016)", "https://www.cngof.fr"), saisie=unique("+Aspirine avant 16 SA", "Héparine dès la conception", "Corticoïde au long cours", "Fer dès 28 SA")))
C(Carte("v71-030-18", "030-04", "maladies", "Un bébé aux tétées lentes", "unique", 5,
    "Naître entre 34 et 36 SA : quelle catégorie ?",
    ["Prématurité tardive"],
    ["Ictère et hypoglycémie", "Succion fragile"],
    "Catégorie",
    "Ces enfants paraissent mûrs mais gardent des risques.",
    ("CNGOF · Recommandations pour la pratique clinique : retard de croissance intra-utérin (2013), prévention de la prématurité spontanée (2016)", "https://www.cngof.fr"), saisie=unique("+Prématurité tardive", "Grande prématurité", "Très grande prématurité", "Postmaturité")))
