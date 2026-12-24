"""Item 271 · Reflux gastro-œsophagien chez le nourrisson, l’enfant et l’adulte. Hernie hiatale."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CDU = ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org")
ESPGHAN = ("ESPGHAN-NASPGHAN · Pediatric gastroesophageal reflux clinical practice guidelines (2018), doi:10.1097/MPG.0000000000001889", "https://doi.org/10.1097/MPG.0000000000001889")

LOT = Lot(items=[271], theme={271: "gastro"}, icone={271: "stomach"}, etiquette={271: "Reflux gastro-œsophagien"})
C = LOT.cartes.append

C(Carte("rgoh-epidemio", "271-01", "etiologies", "Facteurs de risque du RGO", "multi", 2,
    "Facteurs favorisant le reflux gastro-œsophagien de l’adulte ?",
    ["Surpoids"],
    ["Hyperpression abdominale", "Anatomie de la jonction"],
    "Prévalence élevée",
    "Le RGO est très fréquent : environ 10 % des adultes ont un pyrosis hebdomadaire (jusqu’à 30 à 40 % mensuel). Facteurs favorisants : surpoids et obésité abdominale (principal facteur modifiable), hernie hiatale, grossesse, tabac, repas copieux et gras, alcool, certains médicaments (inhibiteurs calciques, dérivés nitrés, anticholinergiques, théophylline). Chez le nourrisson, les régurgitations sont physiologiques dans plus de la moitié des cas avant 4 mois et disparaissent vers 12 à 18 mois.",
    CDU, saisie=multiple("+Surpoids", "+Hernie hiatale", "+Grossesse", "+Inhibiteurs calciques", "Infection à Helicobacter pylori", "Maigreur")))
C(Carte("rgoh-physiopatho", "271-02", "mecanismes", "Défaillance de la barrière antireflux", "truefalse", 3,
    "Vrai ou faux sur la physiopathologie du RGO ?",
    ["Relaxations transitoires du sphincter inférieur"],
    ["Sphincter inférieur", "Hernie hiatale"],
    "Relaxations",
    "Le RGO résulte d’une défaillance de la barrière antireflux : relaxations transitoires inappropriées du sphincter inférieur de l’œsophage (mécanisme principal), hypotonie permanente du sphincter (formes sévères), hernie hiatale par glissement (perte de l’angle de His et de l’effet de la pince diaphragmatique). Facteurs aggravants : hyperpression abdominale, ralentissement de la vidange gastrique, altération de la clairance œsophagienne. L’acidité gastrique est normale.",
    CDU, saisie=vrai_faux("V Les relaxations transitoires du sphincter sont le principal mécanisme", "V La hernie hiatale favorise le reflux | La hernie hiatale protège du reflux", "F Le RGO est dû à une hypersécrétion acide | Le RGO n’est pas dû à une hypersécrétion acide", "F La hernie hiatale est indispensable au diagnostic | La hernie hiatale n’est pas nécessaire au diagnostic")))
C(Carte("rgoh-symptomes", "271-03", "signes", "Symptômes de RGO et signes d’alarme", "sort", 1,
    "Symptôme typique de RGO ou signe d’alarme ?",
    ["Dysphagie : signe d’alarme"],
    ["Pyrosis", "Amaigrissement"],
    "Alarme",
    "Symptômes typiques : pyrosis (brûlure rétrosternale ascendante, postprandiale ou au décubitus et à l’antéflexion) et régurgitations acides ; leur association suffit au diagnostic. Manifestations atypiques : douleur thoracique pseudo-angineuse, toux chronique, asthme, laryngite, dysphonie, érosions dentaires. Signes d’alarme faisant craindre un cancer ou une complication : dysphagie, odynophagie, amaigrissement, anémie, hémorragie digestive, vomissements répétés, début après 50 ans.",
    CDU, saisie=tri("Typique", "Alarme", a=["Pyrosis", "Régurgitations acides"], b=["Dysphagie", "Amaigrissement", "Anémie ferriprive"])))
C(Carte("rgoh-complications", "271-04", "complications", "Complications du RGO", "multi", 1,
    "Complications du reflux gastro-œsophagien ?",
    ["Œsophage de Barrett"],
    ["Dysphagie", "Métaplasie"],
    "Barrett",
    "Complications : œsophagite peptique (classification de Los Angeles), hémorragie digestive (souvent occulte, anémie ferriprive), sténose peptique (dysphagie), endobrachyœsophage ou œsophage de Barrett (métaplasie intestinale de la muqueuse du bas œsophage, état précancéreux exposant à l’adénocarcinome, surveillance endoscopique avec biopsies selon la longueur). Chez le nourrisson : malaise, cassure pondérale, œsophagite, manifestations respiratoires.",
    CDU, saisie=multiple("+Œsophagite peptique", "+Sténose peptique", "+Endobrachyœsophage", "+Hémorragie digestive", "Achalasie", "Varices œsophagiennes")))
C(Carte("rgoh-endoscopie", "271-05", "imagerie", "Indications de l’endoscopie", "multi", 2,
    "Indications d’endoscopie œsogastroduodénale devant un RGO ?",
    ["Âge supérieur à 50 ans"],
    ["Alarme", "Présentation"],
    "Plus de 50 ans",
    "Endoscopie œsogastroduodénale indiquée : âge supérieur à 50 ans, signes d’alarme (dysphagie, amaigrissement, anémie, hémorragie), symptômes atypiques isolés, récidive ou résistance au traitement. Inutile avant 50 ans en cas de symptômes typiques sans alarme : traitement d’emblée. Une endoscopie normale n’élimine pas un RGO ; la pH-impédancemétrie des 24 heures confirme le reflux (symptômes atypiques, échec des IPP, avant chirurgie). La manométrie précède la chirurgie antireflux.",
    CDU, saisie=multiple("+Âge supérieur à 50 ans", "+Dysphagie", "+Amaigrissement", "+Symptômes atypiques isolés", "Pyrosis typique à 30 ans", "Pyrosis cédant aux IPP chez un adulte jeune")))
C(Carte("rgoh-mhd", "271-06", "prises-en-charge", "Mesures non médicamenteuses", "multi", 1,
    "Mesures non médicamenteuses d’efficacité prouvée dans le RGO de l’adulte ?",
    ["Perte de poids"],
    ["Position nocturne", "Dernier repas"],
    "Prouvées",
    "Mesures d’efficacité démontrée : perte de poids en cas de surpoids, surélévation de la tête du lit en cas de symptômes nocturnes, éviter un repas copieux dans les 2 à 3 heures précédant le coucher. Arrêt du tabac conseillé. Les régimes d’éviction systématique (café, chocolat, épices) n’ont pas fait la preuve de leur efficacité ; ils se discutent au cas par cas. Chez le nourrisson : réassurance, épaississement du lait, fractionnement, pas de surélévation ni de couchage ventral.",
    CDU, saisie=multiple("+Perte de poids", "+Surélever la tête du lit", "+Dîner 3 heures avant le coucher", "Régime sans café", "Couchage ventral du nourrisson")))
C(Carte("rgoh-medicaments", "271-07", "medicaments", "Traitement médicamenteux du RGO", "truefalse", 2,
    "Vrai ou faux sur le traitement médicamenteux du RGO ?",
    ["IPP en traitement de référence"],
    ["Antisécrétoire", "À la demande"],
    "IPP",
    "Adulte : symptômes typiques espacés (moins d’une fois par semaine) : antiacides, alginates ou anti-H2 à la demande. Symptômes fréquents : IPP à demi-dose pendant 4 semaines, puis traitement à la demande ou continu à dose minimale efficace en cas de rechute. Œsophagite sévère : IPP pleine dose 8 semaines puis entretien. Chirurgie (fundoplicature de Nissen) si dépendance aux IPP chez un patient jeune avec reflux prouvé. Nourrisson : IPP seulement en cas d’œsophagite prouvée ou de RGO compliqué ; pas d’IPP pour des pleurs ou régurgitations isolés.",
    CDU, saisie=vrai_faux("V Les IPP sont le traitement de référence | Les antiacides sont le traitement de référence", "V Le traitement à la demande est possible | Le traitement à la demande est contre-indiqué", "F Les IPP sont indiqués pour des pleurs isolés du nourrisson | Les IPP ne sont pas indiqués pour des pleurs isolés du nourrisson", "F L’endoscopie est obligatoire avant tout IPP | L’endoscopie n’est pas nécessaire avant tout IPP")))
C(Carte("rgoh-ancien", "271-06", "methodologie", "RGO du nourrisson : avant et maintenant", "sort", 3,
    "Ancienne pratique ou recommandation actuelle pour le RGO du nourrisson ?",
    ["Proclive dorsal à 30° : ancienne"],
    ["Proclive", "Couchage"],
    "Couchage à plat",
    "Anciennement : couchage en proclive dorsal à 30°, voire en décubitus ventral, et traitement fréquent par IPP ou prokinétiques (dompéridone, cisapride) des régurgitations. Actuellement (ESPGHAN 2018, prévention de la mort inattendue) : couchage sur le dos à plat, pas de proclive ni de position ventrale, pas d’IPP ni de prokinétiques pour des régurgitations ou des pleurs isolés ; réassurance, épaississement du lait, essai d’éviction des protéines du lait de vache en cas d’échec.",
    ESPGHAN, saisie=tri("Ancienne", "Actuelle", a=["Proclive dorsal à 30°", "Dompéridone systématique"], b=["Couchage sur le dos à plat", "Réassurance et épaississement du lait"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "rgoh-symptomes": "rgo-diagnostic",
    "rgoh-medicaments": "edn-271-07-v58",
    "rgoh-epidemio": "lot-271-01",
    "rgoh-physiopatho": "lot-271-02",
    "rgoh-complications": "lot-271-04",
    "rgoh-endoscopie": "lot-271-05",
    "rgoh-mhd": "lot-271-06"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("rgoh-w-plainte", "271-03", "signes", "Plaintes du RGO et signes d’alarme", "single", 6,
    "RGO après 50 ans avec dysphagie : examen à faire ?",
    ["Endoscopie digestive haute"],
    ["Signe d’alarme", "Néoplasie", "Âge"],
    "Exploration",
    "RGO typique : pyrosis, régurgitations acides. Signes d’alarme (dysphagie, amaigrissement, anémie, hémorragie, âge > 50 ans) : endoscopie digestive haute pour éliminer un cancer.",
    CDU, saisie=unique("+Endoscopie digestive haute", "pH-métrie des 24 heures", "Manométrie œsophagienne", "IPP d’épreuve")))
C(Carte("rgoh-w-cx", "271-04", "complications", "Complications du RGO", "single", 6,
    "Métaplasie intestinale de la muqueuse du bas œsophage : nom ?",
    ["Endobrachyœsophage"],
    ["Barrett", "Glandulaire", "Surveillance"],
    "Métaplasie",
    "Complications du RGO : œsophagite, hémorragie, sténose peptique, endobrachyœsophage (Barrett, métaplasie intestinale) exposant à l’adénocarcinome : surveillance endoscopique avec biopsies.",
    CDU, saisie=unique("+Endobrachyœsophage", "Œsophagite à éosinophiles", "Achalasie", "Carcinome épidermoïde du tiers moyen")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("rgoh-u-mes1", "271-06", "prises-en-charge", "Mesures hygiéno-diététiques du RGO", "multi", 5,
    "RGO de l’adulte : mesures d’efficacité démontrée ?",
    ["Surélever la tête du lit", "Perte de poids si surpoids", "Éviter un repas copieux avant le coucher"],
    ["Position", "IMC", "Horaire"],
    "Efficacité démontrée",
    "Mesures d’efficacité démontrée : surélévation de la tête du lit, perte de poids en cas de surpoids, éviter un repas copieux dans les 2 à 3 heures précédant le coucher ; arrêt du tabac conseillé ; les régimes d’éviction systématique ne sont pas recommandés.",
    CDU, saisie=multiple("+Surélever la tête du lit", "+Perte de poids si surpoids", "+Éviter un repas copieux avant le coucher", "Régime sans gluten", "Éviction stricte des épices")))
C(Carte("rgoh-u-mes2", "271-06", "prises-en-charge", "RGO du nourrisson", "single", 5,
    "RGO du nourrisson gênant malgré épaississement : mesure non médicamenteuse suivante ?",
    ["Essai d’éviction des PLV"],
    ["Lait", "Allergie", "Deux semaines"],
    "Nourrisson",
    "Chez le nourrisson, après réassurance et épaississement, un essai d’éviction des protéines du lait de vache (2 à 4 semaines) se discute en cas d’échec, avant tout IPP.",
    ESPGHAN, saisie=unique("+Essai d’éviction des PLV", "Position ventrale pour dormir", "IPP au long cours d’emblée", "Arrêt définitif de l’allaitement")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("rgoh-s-pl1", "271-03", "signes", "RGO typique", "single", 5,
    "Pyrosis et régurgitations acides : intérêt de leur association ?",
    ["Suffit à retenir un RGO"],
    ["Typique", "Clinique", "Sans examen"],
    "Démarche",
    "Pyrosis (brûlure rétrosternale ascendante) et régurgitations acides : leur association suffit au diagnostic de RGO ; manifestations atypiques (toux, douleur thoracique pseudo-angineuse) ; signes d’alarme faisant craindre un cancer : dysphagie, amaigrissement, anémie, hémorragie, âge > 50 ans.",
    CDU, saisie=unique("+Suffit au diagnostic de RGO", "Impose une pH-métrie", "Impose une endoscopie", "Évoque un cancer")))
C(Carte("rgoh-s-pl2", "271-03", "signes", "Douleur thoracique", "single", 5,
    "Douleur thoracique pseudo-angineuse attribuée au RGO : étape préalable ?",
    ["Éliminer une cause cardiaque"],
    ["ECG", "Coronaire", "Ischémie"],
    "Atypique",
    "Une douleur thoracique pseudo-angineuse peut être liée au RGO, mais seulement après avoir éliminé une origine cardiaque (ECG, troponine selon le contexte).",
    CDU, saisie=unique("+Éliminer une cause cardiaque", "Débuter un IPP double dose", "Manométrie", "Rassurer sans examen")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("rgoh-m-cpl1", "271-04", "complications", "Complications du RGO", "multiple", 4,
    "Complications du RGO ?",
    ["Œsophagite", "Sténose peptique", "Endobrachyœsophage", "Hémorragie"],
    ["Los Angeles", "Barrett"],
    "Complications",
    "Œsophagite (classification de Los Angeles), hémorragie (anémie ferriprive), sténose peptique (dysphagie, cassure pondérale), endobrachyœsophage (état précancéreux exposant à l’adénocarcinome : surveillance endoscopique avec biopsies selon la longueur) ; manifestations respiratoires et ORL.",
    CDU, saisie=multiple("+Œsophagite", "+Sténose peptique", "+Endobrachyœsophage", "+Hémorragie", "Carcinome hépatocellulaire", "Achalasie")))
C(Carte("rgoh-m-cpl2", "271-04", "complications", "Endobrachyœsophage", "single", 4,
    "Endobrachyœsophage : cancer exposé ?",
    ["Adénocarcinome"],
    ["Métaplasie", "Intestinale"],
    "Risque",
    "Endobrachyœsophage (métaplasie intestinale) : état précancéreux exposant à l’adénocarcinome du bas œsophage ; surveillance endoscopique avec biopsies dont le rythme dépend de la longueur.",
    CDU, saisie=unique("+Adénocarcinome", "Carcinome épidermoïde", "Lymphome du MALT", "Tumeur stromale")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("rgoh-t-fogd1", "271-05", "imagerie", "RGO : quand l’endoscopie ?", "multiple", 4,
    "RGO : indications de l’endoscopie ?",
    ["Âge > 50 ans", "Signes d’alarme", "Symptômes atypiques", "Résistance au traitement"],
    ["Typiques", "Dysphagie"],
    "Examens",
    "Endoscopie œsogastroduodénale indiquée si âge > 50 ans, signes d’alarme (dysphagie, amaigrissement, anémie, hémorragie), symptômes atypiques ou résistance au traitement. Inutile avant 50 ans en cas de symptômes typiques sans alarme. Une endoscopie normale n’élimine pas un RGO : la pH-impédancemétrie des 24 heures confirme le reflux. La manométrie précède la chirurgie antireflux.",
    CDU, saisie=multiple("+Âge > 50 ans", "+Signes d’alarme", "+Symptômes atypiques", "+Résistance au traitement", "Pyrosis typique à 30 ans", "Premier épisode bref")))
C(Carte("rgoh-t-fogd2", "271-05", "imagerie", "Explorations du RGO", "match", 4,
    "RGO : rôle de l’examen ?",
    ["Appariement"],
    ["Œsophage", "Exploration"],
    "Examens",
    "pH-impédancemétrie des 24 heures : confirme le reflux si endoscopie normale. Manométrie : précède la chirurgie antireflux. Endoscopie : lésions, complications.",
    CDU, saisie=appariement(("pH-impédancemétrie", "Confirmer le reflux"), ("Manométrie", "Avant chirurgie antireflux"), ("Endoscopie", "Rechercher une œsophagite"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("rgoh-i-ipp1", "271-07", "medicaments", "RGO : IPP", "match", 4,
    "Situation de RGO et traitement : appariez.",
    ["Appariement"],
    ["Œsophagite", "Rechute"],
    "IPP",
    "Symptômes typiques espacés : antiacides ou IPP à la demande. Symptômes fréquents sans œsophagite sévère : IPP à demi-dose pendant 4 semaines. Œsophagite sévère : IPP pleine dose 8 semaines. Rechutes fréquentes : traitement continu à dose minimale efficace. Dépendance aux IPP chez un patient jeune avec reflux prouvé : discuter la chirurgie.",
    CDU, saisie=appariement(("Symptômes espacés", "Traitement à la demande"), ("Œsophagite sévère", "Pleine dose 8 semaines"), ("Rechutes fréquentes", "Dose minimale efficace en continu"), ("Patient jeune IPP-dépendant", "Fundoplicature"))))
C(Carte("rgoh-i-ipp2", "271-07", "medicaments", "RGO sans œsophagite : IPP", "unique", 4,
    "RGO typique fréquent sans œsophagite sévère : traitement initial ?",
    ["IPP à demi-dose 4 semaines"],
    ["Symptômes", "Durée"],
    "Initial",
    "En l’absence d’œsophagite sévère, IPP à demi-dose pendant 4 semaines ; pleine dose 8 semaines en cas d’œsophagite sévère.",
    CDU, saisie=unique("+IPP à demi-dose 4 semaines", "IPP pleine dose 6 mois", "Anti-H2 au long cours", "Fundoplicature d’emblée")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("rgoh-l-sio1", "271-02", "mecanismes", "Mécanismes du RGO", "multiple", 3,
    "RGO : mécanismes ?",
    ["Hypotonie permanente du sphincter", "Perte de la pince diaphragmatique", "Ralentissement de la vidange gastrique"],
    ["Œsophage", "Barrière"],
    "Mécanismes",
    "Le RGO résulte d’une défaillance de la barrière antireflux : relaxations transitoires inappropriées du sphincter inférieur de l’œsophage (mécanisme principal), hypotonie permanente du sphincter, hernie hiatale avec perte de l’effet de la pince diaphragmatique, ralentissement de la vidange gastrique, altération de la clairance œsophagienne. L’acidité gastrique est normale.",
    CDU, saisie=multiple("+Hypotonie permanente du sphincter", "+Perte de la pince diaphragmatique", "+Ralentissement de la vidange gastrique", "Hypersécrétion acide gastrique", "Achalasie du cardia")))
C(Carte("rgoh-l-sio2", "271-02", "mecanismes", "Acidité dans le RGO", "unique", 3,
    "RGO : sécrétion acide gastrique ?",
    ["Normale"],
    ["Œsophage", "Barrière"],
    "Acidité",
    "Dans le RGO, l’acidité gastrique est normale : c’est la barrière antireflux qui est défaillante (relaxations transitoires du sphincter, hypotonie, hernie hiatale).",
    CDU, saisie=unique("+Normale", "Augmentée", "Effondrée", "Variable selon les repas")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("rgoh-a-epi1", "271-01", "sante-publique", "RGO : épidémiologie", "truefalse", 2,
    "Reflux gastro-œsophagien : vrai ou faux ?",
    ["Évaluer"],
    ["Nourrisson", "Adulte"],
    "Épidémiologie",
    "Le RGO est très fréquent : environ 10 % des adultes ont un pyrosis hebdomadaire, jusqu’à 30 à 40 % mensuel. L’obésité abdominale en est le principal facteur modifiable. Chez le nourrisson, les régurgitations sont physiologiques dans plus de la moitié des cas avant 4 mois et disparaissent vers 12 à 18 mois.",
    CDU, saisie=vrai_faux("V Régurgitations physiologiques avant 4 mois | Régurgitations pathologiques avant 4 mois", "V Pyrosis hebdomadaire ≈ 10 % | Pyrosis hebdomadaire ≈ 80 %", "V Disparition vers 12 à 18 mois | Disparition vers 6 ans")))
C(Carte("rgoh-a-epi2", "271-01", "etiologies", "Facteur modifiable du RGO", "unique", 3,
    "RGO de l’adulte : principal facteur de risque modifiable ?",
    ["Obésité abdominale"],
    ["Pression", "Poids"],
    "Facteurs",
    "L’obésité abdominale augmente la pression intra-abdominale et est le principal facteur modifiable du RGO ; la perte de poids améliore les symptômes.",
    CDU, saisie=unique("+Obésité abdominale", "Consommation de produits laitiers", "Activité physique", "Sommeil sur le côté gauche")))
C(Carte("rgoh-a-epi3", "271-01", "seuils", "Régurgitations du nourrisson", "unique", 2,
    "Régurgitations physiologiques du nourrisson : disparition habituelle ?",
    ["Vers 12 à 18 mois"],
    ["Maturation", "Âge"],
    "Évolution",
    "Les régurgitations, physiologiques chez plus de la moitié des nourrissons avant 4 mois, disparaissent vers 12 à 18 mois avec la maturation et la station debout.",
    ESPGHAN, saisie=unique("+Vers 12 à 18 mois", "Vers 1 mois", "Vers 6 ans", "À l’adolescence")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("rgoh-p-ala1", "271-03", "signes", "RGO : signes d’alarme", "multiple", 3,
    "RGO : signes d’alarme faisant craindre un cancer ?",
    ["Dysphagie", "Amaigrissement", "Anémie", "Début après 50 ans"],
    ["Œsophage", "Alarme"],
    "Alarme",
    "Signes d’alarme : dysphagie, amaigrissement, anémie, hémorragie digestive, début après 50 ans → endoscopie. Pyrosis = brûlure rétrosternale ascendante ; manifestations atypiques (toux, asthme, douleur thoracique pseudo-angineuse, seulement après avoir éliminé une origine cardiaque).",
    CDU, saisie=multiple("+Dysphagie", "+Amaigrissement", "+Anémie", "+Début après 50 ans", "Pyrosis postprandial", "Régurgitations acides")))
C(Carte("rgoh-p-nou1", "271-06", "prises-en-charge", "RGO du nourrisson", "truefalse", 3,
    "RGO du nourrisson : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nourrisson", "Régurgitations"],
    "Mesures",
    "Mesures d’efficacité démontrée : épaississement des biberons, éviter la suralimentation, arrêt du tabac conseillé ; essai d’éviction des protéines du lait de vache en cas d’échec ; pas de proclive ni de position ventrale (prévention de la mort inattendue du nourrisson).",
    ESPGHAN, saisie=vrai_faux("V Couchage sur le dos | Couchage en décubitus ventral", "V Épaississement du lait | Fractionnement inutile et épaississement néfaste", "V Éviction des PLV si échec | Éviction des PLV en première intention")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("rgoh-a3-aty1", "271-03", "signes", "RGO : manifestations atypiques", "multiple", 2,
    "RGO : manifestations atypiques ?",
    ["Toux chronique", "Érosions dentaires", "Laryngite"],
    ["Reflux", "Acide"],
    "Atypiques",
    "Pyrosis = brûlure rétrosternale ascendante ; avec régurgitations, suffisant au diagnostic. Manifestations atypiques : toux chronique, asthme, laryngite, érosions dentaires, douleur thoracique pseudo-angineuse (après élimination d’une cause cardiaque). Signes d’alarme faisant craindre un cancer : dysphagie, amaigrissement, anémie, hémorragie, âge > 50 ans au début.",
    CDU, saisie=multiple("+Toux chronique", "+Érosions dentaires", "+Laryngite", "Diarrhée chronique", "Ictère")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("rgoh-g3-trt1", "271-03", "medicaments", "RGO : IPP", "unique", 2,
    "RGO typique sans signe d’alarme avant 50 ans : traitement ?",
    ["IPP 4 semaines sans endoscopie"],
    ["Œsophage", "Reflux"],
    "Traitement",
    "RGO typique (pyrosis, régurgitations) sans signe d’alarme, avant 50 ans : traitement d’épreuve par IPP sans endoscopie préalable (4 semaines), mesures hygiéno-diététiques ; signes d’alarme (dysphagie, amaigrissement, anémie, hématémèse, âge > 50 ans) : endoscopie.",
    CDU, saisie=unique("+IPP 4 semaines sans endoscopie", "Endoscopie avant tout traitement", "pH-métrie préalable", "Chirurgie antireflux d’emblée")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("rgoh-m3-ala1", "271-03", "signes", "RGO : alarme", "multiple", 2,
    "Symptômes de reflux : signes d’alarme imposant une endoscopie ?",
    ["Dysphagie", "Amaigrissement", "Anémie"],
    ["Œsophage", "Reflux"],
    "Alarme",
    "Pyrosis = brûlure rétrosternale ascendante, régurgitations ; manifestations atypiques : toux chronique, asthme, laryngite, douleur thoracique pseudo-angineuse (mais seulement après avoir éliminé une origine cardiaque) ; signes d’alarme faisant craindre un cancer : dysphagie, amaigrissement, anémie, hémorragie digestive, vomissements répétés, âge > 50 ans au début des symptômes : endoscopie digestive haute pour éliminer un cancer ; sinon traitement d’épreuve et mesures hygiéno-diététiques.",
    CDU, saisie=multiple("+Dysphagie", "+Amaigrissement", "+Anémie", "Pyrosis postprandial", "Éructations")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("rgoh-o3-ala1", "271-03", "signes", "RGO : signes d’alarme", "multiple", 2,
    "Reflux gastro-œsophagien : signes imposant une endoscopie ?",
    ["Dysphagie", "Amaigrissement", "Anémie ferriprive", "Début après 50 ans"],
    ["Reflux", "Œsophage"],
    "Alarme",
    "Signes d’alarme faisant craindre un cancer : âge > 50 ans au début des symptômes, dysphagie, amaigrissement, anémie, hémorragie digestive, vomissements répétés ; ils imposent une endoscopie digestive haute pour éliminer un cancer ; sinon traitement d’épreuve par IPP et mesures hygiéno-diététiques ; manifestations atypiques : toux, asthme, douleur thoracique pseudo-angineuse (mais seulement après avoir éliminé une origine cardiaque).",
    CDU, saisie=multiple("+Dysphagie", "+Amaigrissement", "+Anémie ferriprive", "+Début après 50 ans", "Pyrosis postprandial isolé", "Régurgitations sans signe associé chez un jeune")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("rgoh-q3-pyr1", "271-03", "signes", "Pyrosis : définition", "unique", 2,
    "Reflux gastro-œsophagien : définition du pyrosis ?",
    ["Brûlure rétrosternale ascendante"],
    ["Œsophage", "Acidité"],
    "Définition",
    "RGO : pyrosis (brûlure rétrosternale ascendante) et régurgitations acides, très évocateurs quand associés ; manifestations atypiques (toux, douleur thoracique pseudo-angineuse après élimination d’une cause cardiaque, ORL) ; signes d’alarme faisant craindre un cancer : dysphagie, amaigrissement, anémie, hémorragie, âge > 50 ans ; mesures hygiéno-diététiques et IPP.",
    CDU, saisie=unique("+Brûlure rétrosternale ascendante", "Douleur épigastrique à jeun", "Régurgitation acide sans douleur", "Gêne à la déglutition")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("rgoh-r3-pyr1", "271-03", "signes", "Pyrosis : caractère évocateur", "unique", 2,
    "Pyrosis : circonstance qui le majore typiquement ?",
    ["Antéflexion du tronc"],
    ["Œsophage", "Brûlure"],
    "Pyrosis",
    "RGO : pyrosis (brûlure rétrosternale ascendante) et régurgitations, majorés en antéflexion et en décubitus et après les repas ; manifestations atypiques (toux, asthme, douleur thoracique pseudo-angineuse, ORL) ; signes d’alarme faisant craindre un cancer : dysphagie, amaigrissement, hémorragie, anémie, âge > 50 ans : endoscopie ; sinon traitement d’épreuve et mesures hygiéno-diététiques.",
    CDU, saisie=unique("+Antéflexion du tronc", "Déclenché par l’exposition au froid", "Effort physique soutenu", "Jeûne prolongé")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-271-01", "271-06", "sante-publique", "Reflux du nourrisson", "unique", 4,
    "Reflux simple du nourrisson : à quel âge disparaît-il en général ?",
    ["Vers 1 an"],
    ["Station debout", "Diversification"],
    "Repère",
    "Aucun médicament si l’enfant grossit bien.",
    ("ESPGHAN-NASPGHAN · Pediatric gastroesophageal reflux clinical practice guidelines (2018), doi:10.1097/MPG.0000000000001889", "https://doi.org/10.1097/MPG.0000000000001889"), saisie=unique("+Vers 1 an", "Vers 1 mois", "Vers 5 ans", "Vers 6 semaines")))
C(Carte("v70-271-02", "271-06", "prises-en-charge", "Reflux", "unique", 5,
    "RGO nocturne de l’adulte : sur quel côté conseiller de dormir ?",
    ["Gauche"],
    ["Tête du lit relevée", "Anatomie de l’estomac"],
    "Anatomie",
    "Sur le côté gauche, l’estomac est sous la jonction œsogastrique.",
    ("ESPGHAN-NASPGHAN · Pediatric gastroesophageal reflux clinical practice guidelines (2018), doi:10.1097/MPG.0000000000001889", "https://doi.org/10.1097/MPG.0000000000001889"), saisie=unique("+Gauche", "Droit", "Ventre", "Dos à plat")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-271-03", "271-04", "signes", "RGO", "unique", 7,
    "Endobrachyœsophage sans dysplasie : quel rythme de surveillance ?",
    ["3 à 5 ans"],
    ["Selon la longueur", "Biopsies étagées"],
    "Durée",
    "Protocole de Seattle.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+3 à 5 ans", "3 mois", "6 semaines", "20 ans")))
C(Carte("v70-271-04", "271-04", "signes", "RGO", "unique", 7,
    "Œsophagite peptique : quelle classification endoscopique ?",
    ["Los Angeles"],
    ["Grades A à D", "Longueur des érosions"],
    "Évaluation",
    "C et D : œsophagite sévère.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Los Angeles", "Paris", "Child", "Balthazar")))
C(Carte("v70-271-05", "271-07", "medicaments", "Reflux gastro-œsophagien", "unique", 7,
    "RGO résistant aux IPP bien pris : quel examen sous traitement ?",
    ["pH-impédancemétrie"],
    ["Reflux acide ou non", "Pyrosis fonctionnel"],
    "Exploration",
    "Sans IPP si diagnostic incertain.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+pH-impédancemétrie", "Scintigraphie osseuse", "Coloscopie", "Échographie")))
C(Carte("v70-271-06", "271-07", "medicaments", "Reflux gastro-œsophagien", "unique", 7,
    "IPP : à quel moment de la journée les prendre ?",
    ["Avant un repas"],
    ["30 minutes", "Pompes actives"],
    "Traitement",
    "Le matin d’ordinaire.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Avant un repas", "Pendant la digestion", "Au milieu de la nuit", "Sans importance")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-271-07", "271-01", "signes", "RGO", "unique", 7,
    "RGO : quel symptôme atypique respiratoire ?",
    ["Toux nocturne"],
    ["pH-métrie si doute", "Asthme non équilibré"],
    "Sémiologie",
    "Aussi enrouement, douleur thoracique.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Toux nocturne", "Hémoptysie", "Hoquet permanent", "Dyspnée d’effort")))
C(Carte("v71-271-01", "271-04", "scores", "Œsophagite de grade D", "unique", 6,
    "Classification de Los Angeles : quel grade touche au moins 75 % de la circonférence ?",
    ["Grade D"],
    ["Endoscopie", "Œsophagite sévère"],
    "Grade",
    "A : érosions de 5 mm au plus ; B : plus de 5 mm, sans confluence ; C : confluentes, moins de 75 % ; D : au moins 75 % de la circonférence.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Grade D", "Grade A", "Grade B", "Grade C")))
C(Carte("v71-271-02", "271-04", "prises-en-charge", "Barrett avec dysplasie", "unique", 8,
    "Endobrachyœsophage avec dysplasie de haut grade confirmée : quelle prise en charge ?",
    ["Traitement endoscopique"],
    ["Relecture par deux pathologistes", "Radiofréquence"],
    "Traitement",
    "Dysplasie confirmée par un second pathologiste : résection endoscopique des lésions visibles, puis radiofréquence du Barrett restant.",
    ("ESGE, 2023", "https://doi.org/10.1055/a-2176-2440"), saisie=unique("+Traitement endoscopique", "Contrôle dans 3 ans", "Radiochimiothérapie", "IPP seuls à vie")))
C(Carte("v71-271-03", "271-04", "seuils", "Barrett long", "unique", 7,
    "Endobrachyœsophage : à partir de quelle longueur parle-t-on de segment long ?",
    ["3 cm"],
    ["Prague", "Surveillance rapprochée"],
    "Longueur",
    "Segment long dès 3 cm : le risque de cancer est plus élevé, donc la surveillance plus rapprochée.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+3 cm", "1 cm", "5 mm", "10 cm")))
C(Carte("v71-271-04", "271-07", "medicaments", "Arrêt d’un IPP", "unique", 5,
    "Arrêt brutal d’un IPP pris plusieurs mois : quel phénomène attendre ?",
    ["Rebond acide"],
    ["Gastrine", "Quelques semaines"],
    "Sevrage",
    "L’hypergastrinémie sous IPP entraîne une hypersécrétion transitoire à l’arrêt : prévenir le patient, décroître et couvrir par un alginate.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Rebond acide", "Hypotension orthostatique", "Syndrome extrapyramidal", "Hypoglycémie")))
C(Carte("v71-271-05", "271-07", "medicaments", "Prise des alginates", "unique", 5,
    "Alginates du reflux : à quel moment les prendre ?",
    ["Après les repas"],
    ["Radeau flottant", "Coucher"],
    "Horaire",
    "L’alginate forme un gel qui flotte sur le contenu gastrique : le prendre après les repas et au coucher.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Après les repas", "À jeun le matin", "Une heure avant le repas", "Au milieu du repas")))
C(Carte("v71-271-06", "271-07", "prises-en-charge", "Chirurgie du reflux", "unique", 5,
    "RGO : quelle intervention chirurgicale propose-t-on ?",
    ["Fundoplicature"],
    ["Cœlioscopie", "Valve gastrique"],
    "Chirurgie",
    "Fundoplicature (Nissen, Toupet) après pH-métrie et manométrie, chez un patient dépendant des IPP ou gêné par des régurgitations.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Fundoplicature", "Vagotomie", "Gastrectomie partielle", "Myotomie de Heller")))
C(Carte("v71-271-07", "271-07", "complications", "Suites de fundoplicature", "unique", 7,
    "Après une fundoplicature : quel symptôme survient le plus souvent au début ?",
    ["Dysphagie"],
    ["Premières semaines", "Repas fractionnés"],
    "Complication",
    "Dysphagie transitoire habituelle ; ballonnement et impossibilité d’éructer (« gas bloat ») sont l’autre plainte classique.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Dysphagie", "Vomissements abondants", "Hématémèse", "Ictère")))
C(Carte("v71-271-08", "271-05", "seuils", "pH-métrie œsophagienne", "unique", 8,
    "pH-métrie des 24 h : quel temps d’exposition acide affirme le reflux ?",
    ["Plus de 6 %"],
    ["pH < 4", "Consensus de Lyon"],
    "Seuil",
    "Consensus de Lyon : plus de 6 % du temps à pH < 4, reflux prouvé ; moins de 4 %, normal ; entre les deux, douteux.",
    ("Consensus de Lyon 2.0, 2024", "https://doi.org/10.1136/gutjnl-2023-330616"), saisie=unique("+Plus de 6 %", "Plus de 0,5 %", "Plus de 25 %", "Plus de 50 %")))
C(Carte("v71-271-09", "271-06", "prises-en-charge", "Nourrisson régurgiteur", "unique", 3,
    "Nourrisson souriant, bonne prise de poids, régurgitations : quel examen prescrire ?",
    ["Aucun examen"],
    ["Examen normal", "Moins de 1 an"],
    "Conduite",
    "Régurgitations simples : diagnostic clinique, réassurance, fractionner et épaissir. Ni examen, ni IPP.",
    ("ESPGHAN-NASPGHAN · Pediatric gastroesophageal reflux clinical practice guidelines (2018), doi:10.1097/MPG.0000000000001889", "https://doi.org/10.1097/MPG.0000000000001889"), saisie=unique("+Aucun examen", "pH-métrie des 24 h", "Endoscopie haute", "Transit œsogastroduodénal")))
C(Carte("v71-271-10", "271-07", "medicaments", "IPP du nourrisson", "unique", 6,
    "IPP chez le nourrisson : quelle situation les justifie ?",
    ["Œsophagite érosive prouvée"],
    ["AMM à partir de 1 an", "Endoscopie"],
    "Indication",
    "Les pleurs et les régurgitations isolés ne relèvent pas d’un IPP : ils exposent à des infections digestives et respiratoires.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Œsophagite érosive prouvée", "Pleurs inexpliqués", "Régurgitations simples", "Toux nocturne isolée")))
C(Carte("v71-271-11", "271-02", "mecanismes", "Pas trop d’acide, mais au mauvais endroit", "unique", 2,
    "Reflux gastro-œsophagien : que montre la mesure de la sécrétion de l’estomac ?",
    ["Normale"],
    ["Barrière du cardia en cause", "IPP efficaces quand même"],
    "Sécrétion acide",
    "C’est la barrière du cardia qui est défaillante.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Normale", "Effondrée", "Multipliée par dix", "Absente la nuit")))
C(Carte("v71-271-12", "271-04", "complications", "Une muqueuse qui change de nature", "unique", 1,
    "Reflux ancien, obésité, biopsies étagées : quel type de cancer guette-t-on ?",
    ["Adénocarcinome"],
    ["Reflux ancien, obésité", "Biopsies étagées"],
    "Type",
    "Les biopsies suivent le protocole de Seattle.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Adénocarcinome", "Carcinome épidermoïde", "Lymphome du MALT", "Tumeur stromale")))
C(Carte("v71-271-13", "271-04", "scores", "Quatre lettres, de A à D", "unique", 1,
    "Pertes de substance du bas œsophage : quelle classification les cote de A à D ?",
    ["Los Angeles"],
    ["Longueur et circonférence", "Endoscopie"],
    "Classification",
    "Les formes sévères imposent un traitement au long cours.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Los Angeles", "Forrest", "Hinchey", "Child-Pugh")))
C(Carte("v71-271-14", "271-04", "scores", "La forme la plus étendue", "unique", 1,
    "Classification de Los Angeles : quelle forme est la plus sévère ?",
    ["Grade D"],
    ["Au moins trois quarts de la circonférence", "IPP au long cours"],
    "Forme",
    "Une endoscopie de contrôle est prévue.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Grade D", "Grade A", "Grade B", "Grade C")))
C(Carte("v71-271-15", "271-04", "medicaments", "Garder son œsophage", "unique", 2,
    "Muqueuse de Barrett en haut grade : que propose-t-on avant l’œsophagectomie ?",
    ["Traitement endoscopique"],
    ["Résection muqueuse, radiofréquence", "Relecture par un second pathologiste"],
    "Stratégie",
    "Deux pathologistes doivent être d’accord.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Traitement endoscopique", "Radiothérapie exclusive", "Chimiothérapie seule", "Simple surveillance à 5 ans")))
C(Carte("v71-271-16", "271-03", "imagerie", "Un passage qui se resserre", "unique", 1,
    "Brûlures anciennes, 58 ans, aliments qui accrochent : quel examen d’abord ?",
    ["Endoscopie digestive haute"],
    ["Biopsies", "Signe d’alarme"],
    "Examen",
    "On cherche une sténose, un endobrachyœsophage ou un cancer.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Endoscopie digestive haute", "pH-métrie", "Manométrie", "Transit baryté")))
C(Carte("v71-271-17", "271-03", "methodologie", "Le cœur avant l’estomac", "unique", 1,
    "Oppression rétrosternale et reflux connu : quel réflexe avant d’accuser l’œsophage ?",
    ["Éliminer une cause cardiaque"],
    ["ECG et troponine", "Trinitrine trompeuse"],
    "Réflexe",
    "La trinitrine soulage aussi le spasme de l’œsophage.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Éliminer une cause cardiaque", "Doubler l’IPP", "Demander une manométrie", "Prescrire un alginate")))
C(Carte("v71-271-18", "271-03", "prises-en-charge", "Un mois et on en reparle", "unique", 1,
    "Pyrosis pluri-hebdomadaire à 35 ans, bon état général : quelle conduite ?",
    ["IPP 4 semaines sans endoscopie"],
    ["Demi-dose", "Règles posturales et poids"],
    "Conduite",
    "On utilise une demi-dose, sauf oméprazole à 20 mg.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+IPP 4 semaines sans endoscopie", "Endoscopie dans la semaine", "Chirurgie antireflux", "IPP à vie")))
C(Carte("v71-271-19", "271-03", "signes", "Une flamme qui monte", "unique", 1,
    "Comment le patient décrit-il le symptôme le plus typique du reflux ?",
    ["Brûlure rétrosternale ascendante"],
    ["Part de l’épigastre", "Après un repas copieux"],
    "Description",
    "On l’appelle pyrosis.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Brûlure rétrosternale ascendante", "Crampe de la fosse iliaque", "Pesanteur pelvienne", "Striction du cou à l’effort")))
C(Carte("v71-271-20", "271-03", "signes", "Deux symptômes et c’est dit", "unique", 2,
    "Brûlure ascendante et remontées acides ensemble : que peut-on conclure ?",
    ["Suffit au diagnostic de RGO"],
    ["Spécificité de 90 %", "Pas d’examen avant cinquante ans"],
    "Valeur",
    "La spécificité de l’association approche 90 %.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Suffit au diagnostic de RGO", "Impose une pH-métrie", "Évoque un ulcère perforé", "N’a aucune valeur")))
C(Carte("v71-271-21", "271-03", "signes", "Lacer ses chaussures", "unique", 1,
    "Reflux : quelle posture de la vie courante déclenche la brûlure ?",
    ["Antéflexion du tronc"],
    ["Signe du lacet", "Décubitus aussi"],
    "Posture",
    "Surélever la tête du lit soulage la nuit.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Antéflexion du tronc", "Extension du cou", "Station debout", "Appui sur un pied")))
C(Carte("v71-271-22", "271-07", "medicaments", "Quatre semaines suffisent", "unique", 1,
    "Pyrosis trois fois par semaine à 35 ans, sans alarme : quelle ordonnance ?",
    ["IPP à demi-dose 4 semaines"],
    ["Fibroscopie inutile", "Règles de vie"],
    "Traitement",
    "En cas de rechute espacée, on peut traiter à la demande.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+IPP à demi-dose 4 semaines", "IPP à double dose à vie", "Prokinétique six mois", "Sucralfate un jour")))
C(Carte("v71-271-23", "271-07", "imagerie", "Ni acide, ni bile ?", "unique", 3,
    "Pyrosis persistant sous double dose bien prise : quel examen garder sous traitement ?",
    ["pH-impédancemétrie"],
    ["Reflux non acide aussi", "Sonde nasale 24 heures"],
    "Examen",
    "Elle distingue reflux persistant et hypersensibilité.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+pH-impédancemétrie", "Transit baryté", "Scanner thoracique", "Recherche d’H. pylori")))
C(Carte("v71-271-24", "271-07", "mecanismes", "La marche arrière", "unique", 2,
    "IPP pris huit mois et stoppé net : que ressent souvent le patient ?",
    ["Rebond acide"],
    ["Gastrine élevée", "Dégressivité utile"],
    "Phénomène",
    "On passe à demi-dose, puis un jour sur deux.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Rebond acide", "Hypoglycémie", "Diarrhée graisseuse", "Constipation opiniâtre")))
C(Carte("v71-271-25", "271-07", "medicaments", "Une cravate autour de l’œsophage", "unique", 1,
    "RGO dépendant des IPP chez un jeune : quelle intervention ?",
    ["Fundoplicature"],
    ["Nissen ou Toupet", "Cœlioscopie"],
    "Intervention",
    "Une manométrie est faite avant, pour écarter une achalasie.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Fundoplicature", "Gastrectomie", "Œsophagectomie", "Vagotomie")))
C(Carte("v71-271-26", "271-07", "complications", "Tout passe lentement", "unique", 2,
    "Nissen il y a dix jours : quelle gêne est banale et passagère ?",
    ["Dysphagie"],
    ["Œdème de la valve", "Alimentation mixée"],
    "Gêne",
    "Si elle dure au-delà de deux ou trois mois, on dilate.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Dysphagie", "Vomissements fréquents", "Hémoptysie", "Ictère")))
C(Carte("v71-271-27", "271-07", "medicaments", "Bébé régurgite, bébé sourit", "unique", 2,
    "Antisécrétoire avant un an : quel constat endoscopique l’autorise ?",
    ["Œsophagite érosive prouvée"],
    ["Pas pour des pleurs isolés", "Durée limitée"],
    "Constat",
    "Donnés à tort, ils augmentent les infections digestives et respiratoires.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Œsophagite érosive prouvée", "Régurgitations simples", "Pleurs du soir", "Hoquet")))
C(Carte("v71-271-28", "271-05", "seuils", "Six pour cent du temps", "unique", 8,
    "pH-métrie œsophagienne : au-delà de quel temps à pH < 4 l’exposition est-elle pathologique ?",
    ["Plus de 6 % du temps"],
    ["Consensus de Lyon", "Zone grise dès 4"],
    "Seuil",
    "En dessous de 4 %, l’exposition est normale.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 271 Reflux gastro-œsophagien", "https://www.snfge.org"), saisie=unique("+Plus de 6 % du temps", "Plus de 1 % du temps", "Plus de 2 % du temps", "Plus de 50 % du temps")))
C(Carte("v71-271-29", "271-06", "signes", "Des bavoirs en moins", "unique", 4,
    "Régurgitations simples du nourrisson : vers quel âge attendre la disparition ?",
    ["Vers 1 an"],
    ["Station debout", "Alimentation diversifiée"],
    "Âge",
    "Une cassure de la courbe de poids doit faire chercher autre chose.",
    ("ESPGHAN-NASPGHAN · Pediatric gastroesophageal reflux clinical practice guidelines (2018), doi:10.1097/MPG.0000000000001889", "https://doi.org/10.1097/MPG.0000000000001889"), saisie=unique("+Vers 1 an", "Vers 3 mois", "Vers 4 ans", "Vers 7 ans")))
C(Carte("v71-271-30", "271-06", "signes", "Le bon flanc", "unique", 5,
    "Brûlures la nuit au lit : quelle position latérale limite le reflux ?",
    ["À gauche"],
    ["Tête du lit surélevée", "Dîner trois heures avant"],
    "Position",
    "Dormir sur la droite place le cardia sous le niveau du liquide.",
    ("ESPGHAN-NASPGHAN · Pediatric gastroesophageal reflux clinical practice guidelines (2018), doi:10.1097/MPG.0000000000001889", "https://doi.org/10.1097/MPG.0000000000001889"), saisie=unique("+À gauche", "À droite", "Sur le ventre", "Sur le dos à plat")))
