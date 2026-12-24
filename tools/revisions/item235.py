"""Item 235 · Péricardite aiguë."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNEC = ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 235 Péricardite aiguë", "https://www.sfcardio.fr")
ESC = ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318")

LOT = Lot(items=[235], theme={235: "cardio"}, icone={235: "heart"}, etiquette={235: "Péricardite aiguë"})
C = LOT.cartes.append

C(Carte("peric-definition", "235-01", "maladies", "Critères de péricardite aiguë", "multi", 1,
    "Quels critères diagnostiques de péricardite aiguë retient l’ESC (au moins 2) ?",
    ["Douleur typique, frottement, ECG, épanchement"],
    ["Deux sur quatre", "Auscultation"],
    "Définition",
    "La péricardite aiguë est une inflammation aiguë des feuillets du péricarde, avec ou sans épanchement. Diagnostic (ESC 2015) si au moins 2 critères sur 4 : douleur thoracique typique, frottement péricardique, modifications ECG (sus-décalage ST diffus ou sous-décalage de PQ), épanchement péricardique nouveau ou aggravé. Arguments supplémentaires : élévation de la CRP, inflammation en imagerie (scanner, IRM).",
    ESC, saisie=multiple("+Douleur thoracique typique", "+Frottement péricardique", "+Sus-décalage ST diffus", "+Épanchement péricardique", "Élévation isolée de la troponine", "Souffle systolique éjectionnel")))
C(Carte("peric-douleur", "235-02", "signes", "Douleur de péricardite", "single", 1,
    "Quelle caractéristique de la douleur thoracique évoque une péricardite ?",
    ["Soulagée par l’antéflexion"],
    ["Position", "Inspiration"],
    "Symptômes et signes",
    "Douleur rétrosternale ou précordiale, prolongée, non calmée par la trinitrine, augmentée par l’inspiration profonde, la toux et le décubitus dorsal, soulagée par la position penchée en avant (antéflexion). Contexte : fièvre modérée souvent concomitante, syndrome grippal ou infection ORL dans les jours précédents, adulte jeune. Le frottement péricardique (bruit superficiel, systolo-diastolique, « crissement de cuir neuf », persistant en apnée, fugace) est pathognomonique.",
    CNEC, saisie=unique("+Soulagée par l’antéflexion du tronc", "Calmée par la trinitrine en 2 minutes", "Déclenchée par l’effort et cédant au repos", "Irradiant dans le dos en coup de poignard")))
C(Carte("peric-gravite", "235-03", "signes", "Gravité d’une péricardite", "multi", 1,
    "Quels signes imposent d’appeler pour un drainage péricardique en urgence ?",
    ["Hypotension, turgescence jugulaire, pouls paradoxal"],
    ["Tamponnade", "Drainage"],
    "Signes de gravité",
    "Signes de tamponnade : dyspnée, tachycardie, hypotension artérielle voire choc, pouls paradoxal (baisse de la PAS de plus de 10 mmHg à l’inspiration), signes d’insuffisance cardiaque droite (turgescence jugulaire, reflux hépatojugulaire), bruits du cœur assourdis. Ils imposent une échocardiographie immédiate et l’appel du cardiologue ou du chirurgien pour un drainage en urgence (ponction ou drainage chirurgical). Pas de diurétiques ni de vasodilatateurs ; remplissage prudent en attendant.",
    CNEC, saisie=multiple("+Hypotension artérielle", "+Turgescence jugulaire", "+Pouls paradoxal", "+Tachycardie", "Frottement péricardique isolé", "Douleur positionnelle")))
C(Carte("peric-bio", "235-04", "biologie", "Bilan biologique initial", "truefalse", 2,
    "Bilan biologique initial d’une péricardite aiguë : vrai ou faux ?",
    ["CRP, NFS, troponine, créatinine"],
    ["Troponine", "Myopéricardite"],
    "ECG et biologie",
    "Bilan initial : CRP (diagnostic, suivi, guide la durée du traitement), NFS, troponine (une élévation signe une myopéricardite, qui justifie l’hospitalisation et le repos), créatinine (péricardite urémique, adaptation des AINS), bilan hépatique. Pas de recherche virale systématique (sans conséquence thérapeutique). Selon le contexte : TSH, sérologie VIH, IDR ou test IGRA, anticorps antinucléaires, hémocultures si fièvre élevée.",
    ESC, saisie=vrai_faux("V La CRP aide au diagnostic et guide la durée du traitement | La CRP est sans intérêt dans la péricardite", "V Une troponine élevée évoque une myopéricardite | Une troponine élevée exclut une myopéricardite", "V La créatininémie fait partie du bilan initial | La créatininémie est inutile", "F Les sérologies virales sont systématiques | Les sérologies virales ne sont pas systématiques", "F Une CRP normale élimine la péricardite | Une CRP normale n’élimine pas la péricardite")))
C(Carte("peric-ponction", "235-05", "methodologie", "Indications de la ponction péricardique", "multi", 3,
    "Quand une ponction péricardique diagnostique est-elle indiquée ?",
    ["Suspicion purulente, tuberculeuse ou néoplasique"],
    ["Bactérienne", "Cytologie"],
    "Ponction péricardique",
    "La ponction péricardique n’est pas réalisée dans la forme usuelle. Elle est thérapeutique en cas de tamponnade, et diagnostique en cas de suspicion de péricardite purulente (bactérienne), tuberculeuse ou néoplasique, ou d’épanchement abondant persistant inexpliqué. Analyses : cytologie, biochimie, bactériologie (direct, culture, BK, PCR), adénosine désaminase. La biopsie péricardique se discute dans les formes chroniques ou tuberculeuses.",
    ESC, saisie=multiple("+Suspicion de péricardite purulente", "+Suspicion de péricardite tuberculeuse", "+Suspicion de péricardite néoplasique", "+Tamponnade", "Péricardite virale typique de l’adulte jeune", "Récidive bénigne d’une forme idiopathique")))
C(Carte("peric-imagerie", "235-06", "imagerie", "Imagerie de la péricardite", "truefalse", 2,
    "Imagerie d’une péricardite aiguë : vrai ou faux ?",
    ["Échographie systématique ; normale n’élimine pas"],
    ["Carafe", "Épanchement"],
    "Radiographie et échocardiographie",
    "Radiographie de thorax : le plus souvent normale ; cardiomégalie « en carafe » en cas d’épanchement abondant ; recherche d’une cause pleuropulmonaire. Échocardiographie transthoracique : systématique, recherche et quantifie l’épanchement (lame décollant les feuillets, abondant si > 20 mm), signes de tamponnade (compression des cavités droites, variations respiratoires des flux, VCI dilatée), cinétique (myopéricardite). Une échocardiographie normale (pas d’épanchement) n’élimine pas le diagnostic.",
    CNEC, saisie=vrai_faux("V L’échocardiographie est systématique | L’échocardiographie est inutile", "V Une échocardiographie sans épanchement n’élimine pas le diagnostic | Une échocardiographie sans épanchement élimine le diagnostic", "V La silhouette en carafe signe un épanchement abondant | La silhouette en carafe est normale", "F La radiographie est le plus souvent anormale | La radiographie est le plus souvent normale", "F L’IRM est l’examen de première intention | L’IRM est réservée aux formes atypiques ou aux myopéricardites")))
C(Carte("peric-ecg", "235-07", "signes", "ECG de péricardite aiguë", "multi", 1,
    "Quels aspects ECG sont typiques d’une péricardite aiguë ?",
    ["Sus-décalage ST diffus concave, PQ sous-décalé"],
    ["Topographie", "Différence avec le SCA"],
    "ECG de péricardite",
    "ECG (évolution en 4 stades de Holzmann) : stade 1, sus-décalage du segment ST diffus, concave vers le haut, sans image en miroir (sauf aVR et V1) et sans onde Q, sous-décalage du segment PQ (sus-décalage de PQ en aVR) ; stade 2, retour de ST à la ligne isoélectrique, ondes T aplaties ; stade 3, ondes T négatives ; stade 4, normalisation. Autres : tachycardie sinusale, microvoltage et alternance électrique si épanchement abondant. L’ECG peut être normal.",
    CNEC, saisie=multiple("+Sus-décalage ST diffus concave vers le haut", "+Sous-décalage du segment PQ", "+Absence d’image en miroir", "+Tachycardie sinusale", "Onde Q de nécrose en territoire systématisé", "Bloc de branche gauche complet")))
C(Carte("peric-hospit", "235-08", "prises-en-charge", "Critères d’hospitalisation", "multi", 1,
    "Quels éléments imposent d’hospitaliser une péricardite aiguë ?",
    ["Fièvre > 38 °C, épanchement abondant, myopéricardite"],
    ["Haut risque", "Ambulatoire"],
    "Évaluer le risque",
    "Facteurs de mauvais pronostic (ESC 2015) imposant l’hospitalisation et la recherche étiologique : majeurs, fièvre > 38 °C, début subaigu, épanchement abondant (> 20 mm) ou tamponnade, absence de réponse aux AINS après 1 semaine ; mineurs, myopéricardite, immunodépression, traumatisme, traitement anticoagulant. Sans aucun de ces facteurs, la forme usuelle se traite en ambulatoire avec réévaluation à 1 semaine.",
    ESC, saisie=multiple("+Fièvre supérieure à 38 °C", "+Épanchement de plus de 20 mm", "+Élévation de la troponine", "+Traitement anticoagulant", "Âge de 25 ans", "Douleur soulagée en antéflexion")))
C(Carte("peric-etio", "235-09", "etiologies", "Cause de la forme usuelle", "single", 1,
    "Adulte jeune, péricardite après une rhinopharyngite : étiologie la plus probable ?",
    ["Virale ou idiopathique"],
    ["Fréquence", "Pays développés"],
    "Étiologie de la forme usuelle",
    "Dans les pays développés, la cause de loin la plus fréquente (80-90 %) est virale ou idiopathique (présumée virale : entérovirus, coxsackie, adénovirus, parvovirus B19, herpès, SARS-CoV-2), chez l’adulte jeune, souvent après un épisode viral ORL ou digestif. Aucune enquête virologique n’est nécessaire. Dans les pays de forte endémie, la tuberculose est la première cause.",
    CNEC, saisie=unique("+Virale ou idiopathique", "Tuberculeuse", "Bactérienne purulente", "Néoplasique")))
C(Carte("peric-idm", "235-10", "etiologies", "Péricardites de l’infarctus", "sort", 2,
    "Classez chaque caractéristique : péricardite précoce ou syndrome de Dressler ?",
    ["Premiers jours de l’infarctus → précoce"],
    ["Délai", "Auto-immun"],
    "Péricardite et infarctus",
    "Péricardite précoce (épisténocardique) : dans les premiers jours (J1-J3) d’un infarctus transmural étendu, de plus en plus rare avec la reperfusion ; aspirine. Syndrome de Dressler : tardif, 1 à 6 semaines après l’infarctus (ou une chirurgie cardiaque : syndrome post-péricardotomie), mécanisme auto-immun, fièvre, polysérite (pleurésie), syndrome inflammatoire ; aspirine et colchicine. Un épanchement abondant après infarctus doit faire éliminer une rupture de la paroi libre du ventricule gauche. Les AINS autres que l’aspirine et les corticoïdes sont à éviter après un infarctus récent.",
    CNEC, saisie=tri("Péricardite précoce", "Syndrome de Dressler",
        a=["Dans les trois premiers jours", "Infarctus transmural étendu"],
        b=["Une à six semaines après l’infarctus", "Mécanisme auto-immun", "Pleurésie associée"])))
C(Carte("peric-autres-causes", "235-11", "etiologies", "Causes moins fréquentes de péricardite", "multi", 2,
    "Quelles causes moins fréquentes de péricardite faut-il savoir rechercher ?",
    ["Tuberculose, cancer, lupus, urémie, bactéries"],
    ["Terrain", "Maladie auto-immune"],
    "Étiologies moins fréquentes",
    "Causes à rechercher selon le contexte : tuberculose (migrant, immunodéprimé, épanchement abondant, évolution vers la constriction), bactérienne purulente (sepsis, staphylocoque, pneumocoque : urgence), néoplasique (métastases de cancer du poumon ou du sein, lymphome), maladies systémiques (lupus, polyarthrite rhumatoïde, Still), insuffisance rénale terminale (urémique, dialyse), post-chirurgie cardiaque, post-radique, hypothyroïdie (épanchement sans inflammation), médicamenteuse, traumatique, dissection aortique (hémopéricarde).",
    CNEC, saisie=multiple("+Tuberculose", "+Lupus systémique", "+Insuffisance rénale terminale", "+Métastases d’un cancer bronchique", "Hypercholestérolémie familiale", "Asthme")))
C(Carte("peric-ttt", "235-12", "medicaments", "Traitement de la péricardite bénigne", "multi", 1,
    "Quel traitement prescrire pour une péricardite aiguë virale non compliquée ?",
    ["AINS ou aspirine + colchicine, repos"],
    ["Prévention des récidives", "Trois mois"],
    "Traitement de la forme bénigne",
    "Forme usuelle, en ambulatoire : aspirine (750 à 1 000 mg toutes les 8 h) ou ibuprofène (600 mg toutes les 8 h) à dose anti-inflammatoire pendant 1 à 2 semaines puis décroissance progressive guidée par la CRP et les symptômes, avec protection gastrique (IPP) ; colchicine 3 mois (0,5 mg une ou deux fois par jour selon le poids), qui réduit de moitié les récidives ; repos et arrêt du sport jusqu’à la guérison (3 mois chez l’athlète, 6 mois en cas de myopéricardite). Les corticoïdes ne sont pas indiqués en première intention (ils favorisent les récidives).",
    ESC, saisie=multiple("+Aspirine ou ibuprofène à dose anti-inflammatoire", "+Colchicine pendant 3 mois", "+Inhibiteur de la pompe à protons", "+Arrêt du sport", "Corticoïdes en première intention", "Anticoagulation curative")))
C(Carte("peric-complications", "235-13", "complications", "Complications de la péricardite", "multi", 2,
    "Quelles sont les principales complications d’une péricardite aiguë ?",
    ["Tamponnade, récidive, constriction, myocardite"],
    ["Évolution", "Constriction"],
    "Complications",
    "Complications : récidives (15 à 30 % sans colchicine, la plus fréquente ; péricardite récidivante si nouvel épisode après 4-6 semaines sans symptôme), tamponnade (rare dans la forme virale, plus fréquente dans les formes néoplasiques, tuberculeuses et purulentes), myopéricardite, péricardite chronique constrictive (rare après une forme virale, plus fréquente après tuberculose, radiothérapie ou chirurgie : insuffisance cardiaque droite, calcifications péricardiques, dip-plateau), troubles du rythme supraventriculaires.",
    CNEC, saisie=multiple("+Récidive", "+Tamponnade", "+Péricardite chronique constrictive", "+Myopéricardite", "Endocardite infectieuse", "Rétrécissement mitral")))
C(Carte("peric-tamponnade-etio", "235-14", "etiologies", "Causes de tamponnade", "multi", 2,
    "Quelles causes évoquer en priorité devant une tamponnade ?",
    ["Néoplasique, tuberculose, dissection, rupture, iatrogène"],
    ["Hémopéricarde", "Cancer"],
    "Étiologies de la tamponnade",
    "Tamponnade : principales causes, néoplasique (première cause en pratique), tuberculeuse, bactérienne purulente, hémopéricarde (dissection aortique de type A, rupture de la paroi libre après infarctus, traumatisme thoracique, complication iatrogène : pose de pacemaker, ablation, coronarographie, chirurgie cardiaque), urémique, post-radique, plus rarement virale. La rapidité de constitution compte plus que le volume : un petit épanchement brutal (hémopéricarde) peut tamponner.",
    CNEC, saisie=multiple("+Péricardite néoplasique", "+Dissection aortique de type A", "+Rupture de la paroi libre post-infarctus", "+Perforation lors d’une procédure cardiaque", "Péricardite épisténocardique précoce bénigne", "Péricardite virale simple sans épanchement")))
C(Carte("peric-tamponnade-dx", "235-15", "imagerie", "Diagnostic de la tamponnade", "single", 1,
    "Quel examen confirme le diagnostic de tamponnade au lit du patient ?",
    ["Échocardiographie transthoracique"],
    ["Cavités droites", "Urgence"],
    "Diagnostic de la tamponnade",
    "La tamponnade est un diagnostic clinique (hypotension, turgescence jugulaire, pouls paradoxal, tachycardie, bruits du cœur assourdis : triade de Beck) confirmé en urgence par l’échocardiographie : épanchement, collapsus diastolique de l’oreillette puis du ventricule droits, « swinging heart », variations respiratoires exagérées des flux transvalvulaires, veine cave inférieure dilatée non compliante. ECG : microvoltage, alternance électrique. Ne pas retarder le drainage pour d’autres examens.",
    CNEC, saisie=unique("+Échocardiographie", "Scanner thoracique injecté", "IRM cardiaque", "Coronarographie")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "peric-definition": "edn-235-definition",
    "peric-douleur": "edn-235-position",
    "peric-gravite": "edn-235-drainage",
    "peric-bio": "edn-235-troponine",
    "peric-ponction": "edn-235-liquide",
    "peric-imagerie": "edn-235-echo",
    "peric-hospit": "edn-235-fievre",
    "peric-etio": "edn-235-virale",
    "peric-idm": "edn-235-dressler",
    "peric-autres-causes": "edn-235-tuberculose",
    "peric-ttt": "edn-235-colchicine",
    "peric-complications": "edn-235-recidive",
    "peric-tamponnade-etio": "edn-235-cause-tamponnade",
    "peric-tamponnade-dx": "edn-235-tamponnade"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("peric-w-grav", "235-03", "signes", "Gravité de la péricardite", "single", 6,
    "Péricardite : signe imposant un drainage en urgence ?",
    ["Pouls paradoxal"],
    ["Tamponnade", "Inspiration", "PAS"],
    "Signe hémodynamique",
    "Tamponnade : hypotension, turgescence jugulaire, pouls paradoxal (baisse de PAS > 10 mmHg à l’inspiration), tachycardie, dyspnée ; drainage péricardique en urgence.",
    ESC, saisie=unique("+Pouls paradoxal", "Frottement péricardique", "Douleur positionnelle", "Fièvre modérée")))
C(Carte("peric-w-tamp", "235-15", "imagerie", "Diagnostic de la tamponnade", "single", 6,
    "Tamponnade : signe échographique ?",
    ["Collapsus diastolique des cavités droites"],
    ["Compression", "Épanchement", "Variations respiratoires"],
    "Signe de compression",
    "Échographie de tamponnade : épanchement péricardique abondant, collapsus diastolique de l’OD et du VD, variations respiratoires des flux, VCI dilatée non compliante.",
    ESC, saisie=unique("+Collapsus diastolique des cavités droites", "Hypertrophie ventriculaire gauche", "Akinésie apicale", "Valve aortique calcifiée et très peu mobile")))
C(Carte("peric-w-hosp", "235-08", "signes", "Hospitalisation dans la péricardite", "single", 6,
    "Péricardite aiguë : critère majeur imposant l’hospitalisation ?",
    ["Fièvre > 38 °C"],
    ["Mauvais pronostic", "Épanchement abondant", "Échec des AINS"],
    "Critère de risque",
    "Critères de mauvais pronostic (hospitalisation) : fièvre > 38 °C, début subaigu, épanchement abondant ou tamponnade, échec des AINS ; mineurs : myocardite, immunodépression, traumatisme, anticoagulants.",
    ESC, saisie=unique("+Fièvre > 38 °C", "Âge < 40 ans", "Douleur positionnelle", "Sus-décalage ST diffus")))
C(Carte("peric-w-ttt", "235-12", "medicaments", "Traitement de la péricardite bénigne", "single", 6,
    "Péricardite aiguë virale : traitement associé aux AINS ?",
    ["Colchicine 3 mois"],
    ["Récidives", "Faible dose", "Prévention"],
    "Prévention des récidives",
    "Péricardite aiguë : AINS ou aspirine à forte dose 1-2 semaines avec décroissance, colchicine 3 mois (réduit les récidives), repos sportif ; corticoïdes en seconde intention.",
    ESC, saisie=unique("+Colchicine 3 mois", "Anticoagulants", "Antibiotiques", "Corticoïdes à forte dose d’emblée")))
C(Carte("peric-w-sign", "235-02", "signes", "Signes de péricardite", "single", 6,
    "Péricardite aiguë : signe auscultatoire pathognomonique ?",
    ["Frottement péricardique"],
    ["Superficiel", "Crissement", "Persistant en apnée"],
    "Auscultation",
    "Péricardite aiguë : douleur thoracique positionnelle (soulagée penché en avant, augmentée à l’inspiration), frottement péricardique, fièvre ; ECG, épanchement à l’échographie.",
    CNEC, saisie=unique("+Frottement péricardique", "Claquement péricardique", "Galop B3", "Roulement mitral diastolique")))
C(Carte("peric-w-ecg", "235-04", "signes", "ECG et biologie de la péricardite", "single", 6,
    "Péricardite aiguë : anomalie ECG spécifique ?",
    ["Sous-décalage du segment PQ"],
    ["Diffus", "Sans miroir", "Stade 1"],
    "Signe électrique",
    "ECG de péricardite : sus-décalage ST diffus concave sans miroir, sous-décalage PQ, puis ondes T négatives ; troponine pour rechercher une myocardite associée ; CRP pour le suivi.",
    ESC, saisie=unique("+Sous-décalage du segment PQ", "Onde Q de nécrose", "Bloc de branche gauche", "Allongement de l’intervalle QT corrigé")))
C(Carte("peric-w-etio", "235-09", "etiologies", "Étiologie de la péricardite usuelle", "single", 6,
    "Péricardite aiguë en Europe : étiologie la plus fréquente ?",
    ["Virale ou idiopathique"],
    ["Contexte infectieux", "Jeune", "Bénigne"],
    "Cause habituelle",
    "En Europe, la péricardite aiguë est le plus souvent virale ou idiopathique (≈ 80-90 %) ; autres : tuberculose, néoplasie, auto-immune, post-infarctus (Dressler), urémique.",
    ESC, saisie=unique("+Virale ou idiopathique", "Tuberculeuse", "Néoplasique", "Bactérienne purulente à staphylocoque")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("peric-h-tamp1", "235-15", "imagerie", "Tamponnade : échographie", "multi", 5,
    "Signes échographiques de tamponnade ?",
    ["Collapsus diastolique des cavités droites", "VCI dilatée non compliante", "Variations respiratoires des flux"],
    ["Épanchement", "Compression"],
    "Échographie",
    "ETT au lit : épanchement péricardique avec collapsus diastolique de l’oreillette et du ventricule droits, veine cave inférieure dilatée non compliante, variations respiratoires exagérées des flux transvalvulaires, swinging heart.",
    ESC, saisie=multiple("+Collapsus diastolique des cavités droites", "+VCI dilatée non compliante", "+Variations respiratoires des flux", "Hypertrophie ventriculaire gauche", "Insuffisance mitrale massive")))
C(Carte("peric-h-grav1", "235-03", "signes", "Pouls paradoxal", "single", 5,
    "Pouls paradoxal : définition ?",
    ["Baisse de PAS > 10 mmHg à l’inspiration"],
    ["Tamponnade", "Respiration"],
    "Gravité",
    "Signes de gravité d’une péricardite imposant un drainage urgent : tamponnade (hypotension, turgescence jugulaire, signes d’insuffisance cardiaque droite, pouls paradoxal = baisse de la PAS > 10 mmHg à l’inspiration, tachycardie).",
    CNEC, saisie=unique("+Baisse de PAS > 10 mmHg à l’inspiration", "Hausse de PAS > 10 mmHg à l’inspiration", "Pouls irrégulier en arythmie complète", "Pouls ample et bondissant")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("peric-g-sig1", "235-02", "signes", "Péricardite : contexte", "single", 5,
    "Douleur thoracique positionnelle et fièvre, une semaine après une rhinopharyngite : diagnostic ?",
    ["Péricardite aiguë virale"],
    ["Infection", "Position"],
    "Diagnostic",
    "Péricardite aiguë : douleur thoracique prolongée, augmentée à l’inspiration et au décubitus, soulagée penché en avant, fièvre, contexte viral récent, frottement péricardique ; ECG : sus-décalage diffus concave, sous-décalage de PQ.",
    ESC, saisie=unique("+Péricardite aiguë virale", "Infarctus du myocarde antérieur", "Embolie pulmonaire proximale", "Dissection aortique")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("peric-f-hosp1", "235-08", "signes", "Péricardite : échec des AINS", "single", 6,
    "Péricardite traitée en ville, douleur persistante après 1 semaine d’AINS : conduite ?",
    ["Hospitalisation"],
    ["Réponse", "Pronostic"],
    "Critère",
    "Facteurs de mauvais pronostic imposant l’hospitalisation : fièvre > 38 °C, début subaigu, épanchement abondant ou tamponnade, absence de réponse aux AINS après 1 semaine, myopéricardite, immunodépression, traumatisme, anticoagulants ; la forme usuelle se traite en ambulatoire avec réévaluation à 1 semaine.",
    ESC, saisie=unique("+Hospitalisation", "Corticothérapie orale en ville", "Arrêt de la colchicine", "Doublement des AINS")))
C(Carte("peric-f-ttt1", "235-12", "medicaments", "Péricardite : corticoïdes", "single", 6,
    "Péricardite aiguë virale : place des corticoïdes ?",
    ["Pas en première intention"],
    ["Récidive", "Deuxième ligne"],
    "Traitement",
    "Péricardite aiguë bénigne : aspirine 750 à 1 000 mg toutes les 8 h ou ibuprofène 1-2 semaines avec décroissance, + colchicine 3 mois, repos ; corticoïdes non indiqués en première intention (favorisent les récidives), réservés aux contre-indications ou échecs.",
    ESC, saisie=unique("+Pas en première intention", "Prednisone 1 mg/kg pendant 1 mois", "En association aux AINS", "Si la CRP dépasse 50 mg/L")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("peric-n-ecg1", "235-07", "imagerie", "Stades ECG de la péricardite", "order", 5,
    "Péricardite : ordre des stades ECG de Holzmann",
    ["Ordre"],
    ["Évolution", "Repolarisation"],
    "Stades",
    "Stade 1 : sus-décalage de ST diffus concave, sous-décalage de PQ ; stade 2 : retour de ST à la ligne isoélectrique, aplatissement des T ; stade 3 : T négatives ; stade 4 : normalisation. L’ECG peut être normal ; alternance électrique si épanchement abondant.",
    CNEC, saisie=ordre("Sus-décalage de ST diffus", "Retour de ST à la ligne", "Ondes T négatives", "Normalisation")))
C(Carte("peric-n-ecg2", "235-07", "imagerie", "Épanchement péricardique abondant", "single", 5,
    "Épanchement péricardique abondant : signe ECG ?",
    ["Alternance électrique"],
    ["Balancement", "Microvoltage"],
    "Signe",
    "L’alternance électrique (variation d’amplitude des QRS d’un battement à l’autre) et le microvoltage évoquent un épanchement abondant.",
    CNEC, saisie=unique("+Alternance électrique", "Onde delta", "Onde epsilon", "Bloc de branche gauche")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("peric-m-cpl1", "235-13", "complications", "Péricardite : complications", "multiple", 4,
    "Complications d’une péricardite aiguë ?",
    ["Récidive", "Tamponnade", "Constriction", "Myocardite associée"],
    ["Colchicine", "Évolution"],
    "Complications",
    "Récidive (15 à 30 % sans colchicine ; nouvel épisode après 4-6 semaines sans symptôme), tamponnade (plus fréquente dans les formes néoplasiques, tuberculeuses, purulentes), péricardite chronique constrictive (plus fréquente après tuberculose : insuffisance cardiaque droite), myopéricardite, troubles du rythme supraventriculaires.",
    ESC, saisie=multiple("+Récidive", "+Tamponnade", "+Constriction", "+Myocardite associée", "Rupture septale", "Anévrisme ventriculaire")))
C(Carte("peric-m-cpl2", "235-13", "seuils", "Péricardite récidivante", "single", 5,
    "Péricardite récidivante : délai sans symptôme avant le nouvel épisode ?",
    ["4 à 6 semaines"],
    ["Récurrence", "Colchicine"],
    "Définition",
    "Récidive : nouvel épisode après un intervalle libre de 4 à 6 semaines ; incessante si persistance > 4-6 semaines ; chronique au-delà de 3 mois.",
    ESC, saisie=unique("+4 à 6 semaines", "48 heures", "6 mois", "1 an")))
C(Carte("peric-m-eti1", "235-09", "etiologies", "Péricardite : cause usuelle", "truefalse", 4,
    "Étiologie de la péricardite aiguë : vrai ou faux ?",
    ["Évaluer"],
    ["Virus", "ORL"],
    "Cause",
    "Dans les pays développés, la cause de loin la plus fréquente est virale ou idiopathique, souvent après un épisode viral ORL ; aucune enquête virologique n’est nécessaire. Dans les pays de forte endémie, la tuberculose est la première cause.",
    CNEC, saisie=vrai_faux("V Pays développés : cause virale ou idiopathique au premier plan | Pays développés : cause tuberculeuse au premier plan", "V Forme usuelle : pas d’enquête virologique | Forme usuelle : sérologies virales à réaliser", "V Forte endémie : tuberculose en tête | Forte endémie : cause virale en tête")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("peric-ov2-def1", "235-01", "maladies", "Péricardite : deux critères suffisent", "unique", 3,
    "Douleur thoracique soulagée penché en avant, frottement systolo-diastolique, ECG normal : diagnostic ?",
    ["Péricardite aiguë"],
    ["Critères", "Thorax"],
    "Diagnostic",
    "Péricardite aiguë (ESC) si au moins 2 critères sur 4 : douleur typique (augmentée à l’inspiration, soulagée penché en avant), frottement péricardique, sus-décalage ST diffus ou sous-décalage PR, épanchement nouveau ou aggravé ; un ECG normal ou l’absence d’épanchement n’éliminent pas le diagnostic.",
    ESC, saisie=unique("+Péricardite aiguë", "Syndrome coronarien aigu", "Pleurésie avec frottement", "Embolie pulmonaire")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("peric-i-eti1", "235-11", "etiologies", "Péricardites : causes moins fréquentes", "multiple", 4,
    "Péricardite : causes à rechercher selon le contexte ?",
    ["Post-chirurgie cardiaque", "Post-radique", "Néoplasique", "Polyarthrite rhumatoïde"],
    ["Constriction", "Épanchement abondant"],
    "Étiologies",
    "Causes à rechercher selon le contexte : post-chirurgie cardiaque ou post-infarctus (Dressler), post-radique, néoplasique (épanchement abondant), tuberculeuse (évolution vers la constriction), maladies systémiques (lupus, polyarthrite rhumatoïde), insuffisance rénale, bactérienne purulente.",
    CNEC, saisie=multiple("+Post-chirurgie cardiaque", "+Post-radique", "+Néoplasique", "+Polyarthrite rhumatoïde", "Hyperthyroïdie infraclinique", "Asthme")))
C(Carte("peric-i-eti2", "235-11", "etiologies", "Péricardite constrictive", "unique", 5,
    "Péricardite au retour d’un pays d’endémie, évolution constrictive : cause ?",
    ["Tuberculose"],
    ["Calcifications", "Adénopathies"],
    "Constriction",
    "La péricardite tuberculeuse évolue fréquemment vers la constriction ; autres causes de constriction : post-radique, post-chirurgicale.",
    CNEC, saisie=unique("+Tuberculose", "Coxsackie", "Péricardite post-infarctus", "Urémie")))
C(Carte("peric-i-ecg1", "235-04", "signes", "Péricardite : ECG et bilan", "multiple", 4,
    "Péricardite aiguë : bilan initial ?",
    ["ECG", "Troponine", "CRP", "Échocardiographie"],
    ["Myocardite", "Diffus"],
    "Bilan",
    "ECG : sus-décalage ST diffus concave sans miroir, sous-décalage de PQ, puis ondes T négatives. Bilan : CRP (adaptation des AINS), troponine pour rechercher une myocardite associée (qui justifie l’hospitalisation), échocardiographie, hémocultures si fièvre élevée, radiographie thoracique.",
    ESC, saisie=multiple("+ECG", "+Troponine", "+CRP", "+Échocardiographie", "Coronarographie", "Scintigraphie myocardique")))
C(Carte("peric-i-tam1", "235-14", "etiologies", "Tamponnade : causes", "multiple", 4,
    "Tamponnade : principales causes ?",
    ["Néoplasique", "Traumatisme thoracique", "Dissection aortique", "Bactérienne purulente"],
    ["Rapidité", "Volume"],
    "Tamponnade",
    "Principales causes : néoplasique (première cause en pratique), post-chirurgie ou post-geste invasif, traumatisme thoracique, rupture de paroi ou dissection aortique, bactérienne purulente, tuberculose, urémie. La rapidité de constitution compte plus que le volume : un petit épanchement brutal peut tamponner.",
    ESC, saisie=multiple("+Néoplasique", "+Traumatisme thoracique", "+Dissection aortique", "+Bactérienne purulente", "Hypertension artérielle", "Fibrillation atriale")))
C(Carte("peric-i-tam2", "235-14", "mecanismes", "Tamponnade : volume ou vitesse", "vrai_faux", 4,
    "Tamponnade : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Péricarde", "Distensibilité"],
    "Mécanisme",
    "La rapidité de constitution compte plus que le volume : un petit épanchement brutal (hémopéricarde) peut tamponner, alors qu’un épanchement lentement constitué peut être volumineux et bien toléré.",
    ESC, saisie=vrai_faux("V Petit épanchement brutal possiblement grave | Petit épanchement brutal bien toléré", "V Rapidité plus déterminante que le volume | Volume plus déterminant que la rapidité", "V Épanchement lent parfois volumineux et toléré | Épanchement lent mal toléré dès 100 mL")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("peric-l-pon1", "235-05", "biologie", "Ponction péricardique diagnostique", "multiple", 3,
    "Liquide péricardique : analyses ?",
    ["Cytologie", "Adénosine désaminase", "Culture bactériologique"],
    ["Épanchement", "Péricarde"],
    "Analyses",
    "Ponction péricardique diagnostique : suspicion de péricardite bactérienne (purulente), tuberculeuse ou néoplasique, ou d’épanchement abondant persistant inexpliqué. Analyses : biochimie, cytologie, bactériologie et mycobactéries, adénosine désaminase (tuberculose), PCR. La biopsie péricardique se discute dans les formes chroniques.",
    ESC, saisie=multiple("+Cytologie", "+Adénosine désaminase", "+Culture bactériologique", "Dosage de la troponine du liquide", "Recherche d’IgE spécifiques")))
C(Carte("peric-l-idm1", "235-10", "complications", "Péricardite et infarctus", "match", 4,
    "Forme de péricardite post-infarctus et caractéristique : appariez.",
    ["Appariement"],
    ["Infarctus", "Péricarde"],
    "Formes",
    "Péricardite épisténocardique : précoce (J1-J4), infarctus transmural, de plus en plus rare avec la reperfusion. Syndrome de Dressler : tardif (semaines), immunologique, aussi après une chirurgie cardiaque. Un épanchement abondant après infarctus doit faire éliminer une rupture de la paroi libre du ventricule gauche. Traitement : aspirine ; les AINS autres que l’aspirine et les corticoïdes sont à éviter après un infarctus récent.",
    ESC, saisie=appariement(("Épisténocardique", "Précoce, transmurale"), ("Dressler", "Tardive, immunologique"), ("Épanchement abondant", "Rupture de paroi à éliminer"))))
C(Carte("peric-l-idm2", "235-10", "medicaments", "Traitement après infarctus", "unique", 4,
    "Péricardite après infarctus récent : anti-inflammatoire ?",
    ["Aspirine"],
    ["Infarctus", "Cicatrisation"],
    "Traitement",
    "Après un infarctus récent, l’aspirine est l’anti-inflammatoire de choix ; les AINS autres que l’aspirine et les corticoïdes sont à éviter (retard de cicatrisation, risque de rupture).",
    ESC, saisie=unique("+Aspirine", "Ibuprofène", "Prednisone", "Diclofénac")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("peric-n2-tam1", "235-15", "signes", "Tamponnade", "multiple", 3,
    "Signes cliniques de tamponnade ?",
    ["Turgescence jugulaire", "Pouls paradoxal", "Hypotension", "Tachycardie"],
    ["Péricarde", "Compression"],
    "Clinique",
    "La tamponnade est un diagnostic clinique : turgescence jugulaire, reflux hépatojugulaire, hypotension, tachycardie, pouls paradoxal, assourdissement des bruits. Échographie : épanchement abondant, collapsus diastolique de l’oreillette et du ventricule droits, veine cave inférieure dilatée non compliante. Drainage urgent, remplissage prudent en attendant.",
    CNEC, saisie=multiple("+Turgescence jugulaire", "+Pouls paradoxal", "+Hypotension", "+Tachycardie", "Bradycardie sinusale", "Crépitants bilatéraux")))
C(Carte("peric-n2-dr1", "235-03", "prises-en-charge", "Tamponnade : conduite", "unique", 3,
    "Tamponnade confirmée en échographie : traitement ?",
    ["Ponction évacuatrice urgente"],
    ["Péricarde", "Urgence"],
    "Traitement",
    "Tamponnade : appel du cardiologue ou du chirurgien pour un drainage en urgence (ponction ou drainage chirurgical) ; remplissage prudent en attendant ; éviter diurétiques et vasodilatateurs. Ne pas retarder le drainage pour d’autres examens.",
    ESC, saisie=unique("+Ponction évacuatrice urgente", "Furosémide IV à forte dose répétée", "AINS à forte dose", "Dérivés nitrés")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("peric-q2-hosp1", "235-08", "prises-en-charge", "Péricardite : hospitalisation", "multiple", 3,
    "Péricardite aiguë : critères de mauvais pronostic imposant l’hospitalisation ?",
    ["Fièvre > 38 °C", "Épanchement abondant", "Début subaigu", "Échec des AINS à 1 semaine"],
    ["Péricarde", "Gravité"],
    "Pronostic",
    "Critères majeurs : fièvre > 38 °C, début subaigu, épanchement abondant ou tamponnade, absence de réponse aux AINS après 1 semaine. Mineurs : myopéricardite, immunodépression, traumatisme, anticoagulants. Sinon la forme usuelle se traite en ambulatoire (AINS + colchicine) avec réévaluation à 1 semaine, sans recherche étiologique poussée.",
    ESC, saisie=multiple("+Fièvre > 38 °C", "+Épanchement abondant", "+Début subaigu", "+Échec des AINS à 1 semaine", "Sus-décalage ST diffus", "Frottement péricardique")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("peric-s2-trt1", "235-12", "medicaments", "Péricardite aiguë : traitement", "truefalse", 3,
    "Traitement de la péricardite aiguë bénigne : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Péricarde", "Traitement"],
    "Anti-inflammatoire",
    "Péricardite aiguë bénigne : aspirine 750 à 1 000 mg toutes les 8 h (ou ibuprofène) 1-2 semaines avec décroissance progressive guidée par la CRP, associée à la colchicine (0,5 mg une ou deux fois par jour selon le poids) pendant 3 mois, qui réduit de moitié les récidives ; repos sportif, 6 mois en cas de myopéricardite. Corticoïdes à éviter en première intention.",
    ESC, saisie=vrai_faux("V Colchicine 3 mois | Colchicine 3 jours", "V Colchicine : moins de récidives | Colchicine : plus de récidives", "V Corticoïdes évités d’emblée | Corticoïdes en première intention")))
C(Carte("peric-s2-cli1", "235-02", "signes", "Péricardite : clinique", "multiple", 2,
    "Signes cliniques d’une péricardite aiguë ?",
    ["Douleur augmentée à l’inspiration", "Soulagement penché en avant", "Frottement péricardique", "Fièvre modérée"],
    ["Thorax", "Péricarde"],
    "Clinique",
    "Péricardite aiguë : douleur thoracique positionnelle, augmentée par l’inspiration profonde et le décubitus, soulagée par la position penchée en avant ; frottement péricardique (« crissement de cuir neuf ») ; fièvre modérée souvent concomitante, contexte viral récent.",
    CNEC, saisie=multiple("+Douleur augmentée à l’inspiration", "+Soulagement penché en avant", "+Frottement péricardique", "+Fièvre modérée", "Soulagement par la trinitrine", "Douleur d’effort cédant au repos")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("peric-z2-tam1", "235-15", "prises-en-charge", "Tamponnade : conduite", "truefalse", 2,
    "Traiter une tamponnade : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Péricarde", "Choc"],
    "Conduite",
    "La tamponnade est un diagnostic clinique confirmé par l’échocardiographie (épanchement abondant, collapsus diastolique de l’oreillette et du ventricule droits, veine cave inférieure dilatée non compliante). Ne pas retarder le drainage pour d’autres examens ; remplissage prudent en attendant ; diurétiques et vasodilatateurs contre-indiqués.",
    CNEC, saisie=vrai_faux("V Remplissage prudent | Diurétiques en urgence", "V Drainage sans attendre | Scanner avant drainage", "V VCI dilatée non compliante | VCI collabée")))
C(Carte("peric-z2-icd1", "235-03", "signes", "Signes droits de la tamponnade", "multiple", 2,
    "Péricardite : signes cliniques imposant une échocardiographie immédiate ?",
    ["Reflux hépatojugulaire", "Pouls paradoxal", "Turgescence jugulaire"],
    ["Péricarde", "Choc"],
    "Gravité",
    "Signes de gravité d’une péricardite : hypotension, pouls paradoxal, signes d’insuffisance cardiaque droite (turgescence jugulaire, reflux hépatojugulaire, hépatalgie), tachycardie, polypnée. Ils imposent une échocardiographie immédiate et l’appel du chirurgien pour un drainage en urgence.",
    CNEC, saisie=multiple("+Reflux hépatojugulaire", "+Pouls paradoxal", "+Turgescence jugulaire", "Frottement péricardique isolé", "Douleur positionnelle isolée")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("peric-b3-ecg1", "235-02", "signes", "Péricardite : ECG", "unique", 2,
    "Péricardite aiguë : aspect typique du segment ST ?",
    ["Sus-décalage diffus concave"],
    ["Péricarde", "ECG"],
    "ECG",
    "Péricardite aiguë : douleur thoracique positionnelle, majorée en décubitus dorsal et à l’inspiration, soulagée penché en avant, non calmée par la trinitrine, contexte viral récent ; frottement péricardique (« crissement de cuir neuf ») ; ECG : sus-décalage diffus concave sans miroir, sous-décalage de PQ.",
    CNEC, saisie=unique("+Sus-décalage diffus concave", "Sus-décalage convexe avec miroir", "Onde Q de nécrose", "Sous-décalage localisé en V1-V3")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("peric-c3-amb1", "235-08", "prises-en-charge", "Péricardite : ambulatoire", "multiple", 2,
    "Péricardite aiguë sans critère de gravité : prise en charge ?",
    ["Traitement en ambulatoire", "Réévaluation à 1 semaine", "AINS et colchicine"],
    ["Péricarde", "Ville"],
    "Prise en charge",
    "Critères de mauvais pronostic imposant l’hospitalisation : majeurs (fièvre > 38 °C, début subaigu, épanchement abondant ou tamponnade, absence de réponse aux AINS après 1 semaine) ; mineurs (myopéricardite, immunodépression, traumatisme, anticoagulants) ; sinon la forme usuelle se traite en ambulatoire (AINS ou aspirine + colchicine), avec réévaluation à 1 semaine, sans recherche étiologique poussée.",
    ESC, saisie=multiple("+Traitement en ambulatoire", "+Réévaluation à 1 semaine", "+AINS et colchicine", "Bilan étiologique exhaustif", "Corticothérapie systématique")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("peric-d3-ttt1", "235-12", "medicaments", "Péricardite : colchicine", "truefalse", 2,
    "Colchicine dans la péricardite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Péricarde", "Inflammation"],
    "Colchicine",
    "Péricardite aiguë bénigne : repos, arrêt du sport jusqu’à guérison (au moins 3 mois chez l’athlète), aspirine ou AINS à forte dose avec diminution progressive et protection gastrique, associés à la colchicine 3 mois (6 mois si récidive), réduisant le risque de récidive ; corticoïdes non recommandés en première intention (favorisent les récidives).",
    CNEC, saisie=vrai_faux("V Réduit les récidives | Augmente les récidives", "V Durée de 3 mois | Durée de 10 jours", "F Utilisée en monothérapie | Associée aux AINS")))
C(Carte("peric-d3-eti1", "235-09", "etiologies", "Péricardite : causes non virales", "multiple", 2,
    "Péricardite aiguë : causes spécifiques à rechercher ?",
    ["Tuberculose", "Cancer", "Lupus systémique"],
    ["Péricarde", "Causes"],
    "Causes",
    "Forme clinique usuelle : péricardite virale ou idiopathique de l’adulte jeune (80 à 90 % en Europe), souvent après une infection ORL ; causes spécifiques : tuberculose, bactérienne purulente, néoplasique, post-infarctus (Dressler), post-chirurgie cardiaque, maladies systémiques (lupus), urémique, hypothyroïdie, radique.",
    CNEC, saisie=multiple("+Tuberculose", "+Cancer", "+Lupus systémique", "Hypertension artérielle", "Asthme")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("peric-e3-tamp1", "235-13", "signes", "Tamponnade : signes", "multiple", 2,
    "Tamponnade : signes cliniques ?",
    ["Pouls paradoxal", "Turgescence jugulaire", "Hypotension artérielle"],
    ["Péricarde", "Choc"],
    "Signes",
    "Complications de la péricardite aiguë : tamponnade (hypotension, pouls paradoxal, turgescence jugulaire, tachycardie, bruits du cœur assourdis : urgence, drainage), récidives (15-30 %), péricardite chronique constrictive, myopéricardite.",
    ESC, saisie=multiple("+Pouls paradoxal", "+Turgescence jugulaire", "+Hypotension artérielle", "Hypertension artérielle", "Bradycardie")))
C(Carte("peric-e3-ecg1", "235-07", "signes", "Péricardite : signe ECG spécifique", "unique", 2,
    "Péricardite : anomalie du segment PQ ?",
    ["Sous-décalage diffus"],
    ["Électrocardiogramme", "Péricarde"],
    "Signe",
    "ECG de la péricardite aiguë : sus-décalage du segment ST diffus, concave vers le haut, sans image en miroir ni onde Q, sous-décalage du segment PQ (spécifique, sauf aVR) ; évolution en 4 stades (Holzmann) ; alternance électrique si épanchement abondant ; microvoltage.",
    CNEC, saisie=unique("+Sous-décalage diffus", "Sus-décalage diffus en V1 à V6", "Allongement isolé", "Onde Q de nécrose associée")))
C(Carte("peric-e3-cau1", "235-11", "etiologies", "Péricardite : causes systémiques", "match", 2,
    "Contexte et cause de péricardite : appariez.",
    ["Appariement"],
    ["Péricarde", "Causes"],
    "Causes",
    "Causes moins fréquentes de péricardite : tuberculose (pays d’endémie, VIH, évolution constrictive), néoplasique (poumon, sein, lymphome : épanchement abondant), maladies systémiques (lupus), urémie (insuffisance rénale terminale), post-infarctus (syndrome de Dressler), post-chirurgie cardiaque, bactérienne purulente.",
    CNEC, saisie=appariement(("Insuffisance rénale terminale", "Urémie"), ("Trois semaines après un infarctus", "Syndrome de Dressler"), ("Cancer bronchique connu", "Néoplasique"), ("Femme jeune avec arthralgies et anti-ADN", "Lupus"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("peric-f3-tamp1", "235-03", "imagerie", "Tamponnade : échographie", "multiple", 3,
    "Tamponnade : signes échocardiographiques ?",
    ["Collapsus diastolique des cavités droites", "Veine cave inférieure dilatée", "Épanchement circonférentiel"],
    ["Péricarde", "Échographie"],
    "Signes",
    "Péricardite aiguë grave : tamponnade (hypotension, pouls paradoxal = baisse de PAS > 10 mmHg à l’inspiration, turgescence jugulaire, tachycardie) ; échocardiographie : épanchement circonférentiel, compression diastolique de l’oreillette et du ventricule droits, veine cave inférieure dilatée non compliante, variations respiratoires des flux ; drainage péricardique urgent.",
    ESC, saisie=multiple("+Collapsus diastolique des cavités droites", "+Veine cave inférieure dilatée", "+Épanchement circonférentiel", "Hypertrophie ventriculaire gauche", "Valve mitrale prolabée")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("peric-g3-tam1", "235-15", "signes", "Tamponnade : pouls paradoxal", "unique", 3,
    "Tamponnade : signe hémodynamique caractéristique à la palpation du pouls ?",
    ["Pouls paradoxal"],
    ["Péricarde", "Urgence"],
    "Pouls",
    "Tamponnade : hypotension, tachycardie, turgescence jugulaire, assourdissement des bruits du cœur (triade de Beck), pouls paradoxal de Kussmaul (baisse de la PAS > 10 mmHg à l’inspiration), signes droits ; ECG : microvoltage, alternance électrique ; échocardiographie : épanchement, collapsus diastolique des cavités droites ; drainage en urgence.",
    CNEC, saisie=unique("+Pouls paradoxal", "Pouls bondissant", "Pouls bisferiens", "Pouls alternant")))
C(Carte("peric-g3-trt1", "235-02", "medicaments", "Péricardite aiguë : traitement", "multiple", 2,
    "Péricardite aiguë idiopathique : traitement de référence ?",
    ["Colchicine", "AINS ou aspirine", "Repos sportif"],
    ["Péricarde", "Traitement"],
    "Traitement",
    "Péricardite aiguë virale ou idiopathique : AINS à dose anti-inflammatoire (ibuprofène) ou aspirine avec décroissance, associés à la colchicine (3 mois, réduit les récidives), repos sportif ; corticoïdes évités en première intention (favorisent les récidives) ; hospitalisation si critères de gravité.",
    ESC, saisie=multiple("+Colchicine", "+AINS ou aspirine", "+Repos sportif", "Corticothérapie de première intention", "Anticoagulation curative")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("peric-i3-trt1", "235-12", "medicaments", "Péricardite aiguë : traitement", "truefalse", 2,
    "Péricardite aiguë, décroissance des AINS et reprise du sport : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cœur", "Douleur"],
    "Traitement",
    "Péricardite aiguë bénigne : aspirine 750 à 1 000 mg toutes les 8 h ou AINS à forte dose pendant 1 à 2 semaines avec décroissance progressive guidée par la CRP ; colchicine deux fois par jour selon le poids pendant 3 mois ; arrêt du sport jusqu’à la guérison (6 mois en cas de myopéricardite).",
    ESC, saisie=vrai_faux("V Décroissance guidée par la CRP | Décroissance guidée par la troponine", "V Arrêt du sport 6 mois si myopéricardite | Reprise du sport dès 48 h si myopéricardite", "F Corticoïdes en première intention | AINS ou aspirine en première intention")))
C(Carte("peric-i3-et1", "235-09", "etiologies", "Péricardite aiguë : étiologie usuelle", "truefalse", 2,
    "Étiologies de la péricardite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cœur", "Virus"],
    "Étiologies",
    "Forme clinique usuelle : péricardite virale ou idiopathique de l’adulte jeune (80 à 90 % en Europe), souvent après un épisode viral ORL (entérovirus, SARS-CoV-2) ; autres : tuberculose, cancer, maladies systémiques (auto-immune), post-infarctus, post-chirurgie cardiaque, insuffisance rénale.",
    ESC, saisie=vrai_faux("V Virale ou idiopathique dans 80 à 90 % | Bactérienne dans 80 à 90 %", "V Souvent après un épisode ORL | Souvent après une fracture", "F Tuberculose : première cause en Europe | Tuberculose : cause rare en Europe")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("peric-j3-comp1", "235-13", "complications", "Péricardite aiguë : complications", "match", 3,
    "Associer chaque complication à sa définition ou son contexte",
    ["Appariement"],
    ["Péricarde", "Évolution"],
    "Complications",
    "Complications : tamponnade (plus fréquente dans les formes néoplasiques), récidive (15 à 30 % sans colchicine ; nouvel épisode après 4-6 semaines sans symptôme), forme incessante (persistance > 4-6 semaines), chronique au-delà de 3 mois, péricardite constrictive (plus fréquente après tuberculose, insuffisance cardiaque droite), troubles du rythme supraventriculaires.",
    ESC, saisie=appariement(("Péricardite récidivante", "Nouvel épisode après intervalle libre"), ("Péricardite chronique", "Au-delà de 3 mois"), ("Péricardite constrictive", "Insuffisance cardiaque droite"), ("Tamponnade", "Forme néoplasique"))))
C(Carte("peric-j3-ecg1", "235-07", "signes", "ECG de péricardite : épanchement", "truefalse", 2,
    "ECG de péricardite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["ECG", "Péricarde"],
    "Alternance",
    "ECG de la péricardite aiguë : évolution en 4 stades de Holzmann (stade 1 sus-décalage ST diffus concave avec sous-décalage de PR ; stade 2 retour de ST à la ligne isoélectrique) ; l’alternance électrique (variation d’amplitude des QRS d’un battement à l’autre) et le microvoltage évoquent un épanchement abondant.",
    CNEC, saisie=vrai_faux("V Alternance électrique si épanchement abondant | Alternance électrique si péricardite sèche", "V Microvoltage si épanchement abondant | Hypervoltage si épanchement abondant", "F Sous-décalage de PR absent par définition | Sous-décalage de PR fréquent")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("peric-l3-tam1", "235-03", "complications", "Tamponnade", "truefalse", 2,
    "Péricardite grave et tamponnade : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cœur", "Péricarde"],
    "Tamponnade",
    "Signes de gravité imposant un drainage urgent : tamponnade (signes d’insuffisance cardiaque droite, pouls paradoxal = baisse de la PAS > 10 mmHg à l’inspiration, hypotension, tachycardie) ; ils imposent une échocardiographie immédiate et l’appel du chirurgien ou du cardiologue pour un drainage en urgence ; remplissage prudent en attendant ; ne pas retarder le drainage pour d’autres examens ; diurétiques et vasodilatateurs à éviter.",
    ESC, saisie=vrai_faux("V Pouls paradoxal : baisse de PAS > 10 mmHg à l’inspiration | Pouls paradoxal : hausse de PAS à l’inspiration", "V Remplissage prudent en attendant | Diurétiques en attendant", "F Scanner avant drainage | Drainage sans retard pour d’autres examens")))
C(Carte("peric-l3-cli1", "235-02", "signes", "Péricardite aiguë : clinique", "truefalse", 2,
    "Clinique d’une péricardite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Péricarde", "Douleur"],
    "Péricardite",
    "Péricardite aiguë : contexte viral récent, douleur thoracique positionnelle, majorée en décubitus dorsal et augmentée par l’inspiration profonde, soulagée penché en avant ; frottement péricardique (« crissement de cuir neuf ») ; ECG : sus-décalage diffus concave sans miroir, sous-décalage de PQ ; traitement : AINS à dose anti-inflammatoire + colchicine ; corticoïdes évités en première intention.",
    ESC, saisie=vrai_faux("V Douleur majorée en décubitus dorsal | Douleur soulagée en décubitus dorsal", "V Frottement en crissement de cuir neuf | Frottement en roulement diastolique", "F Corticoïdes en première intention | Corticoïdes évités en première intention")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("peric-m3-tam2", "235-15", "imagerie", "Tamponnade : diagnostic", "truefalse", 2,
    "Diagnostic de tamponnade : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cœur", "Échographie"],
    "Diagnostic",
    "La tamponnade est un diagnostic clinique (pouls paradoxal : baisse de la PAS > 10 mmHg à l’inspiration, turgescence jugulaire, hypotension) confirmé par l’échocardiographie : épanchement péricardique abondant avec collapsus diastolique de l’oreillette et du ventricule droits, veine cave inférieure dilatée non compliante, variations respiratoires exagérées des flux transvalvulaires ; ne pas retarder le drainage pour d’autres examens ; vasodilatateurs contre-indiqués.",
    ESC, saisie=vrai_faux("V Collapsus diastolique des cavités droites | Collapsus diastolique des cavités gauches", "V Veine cave inférieure dilatée non compliante | Veine cave inférieure collabée", "F Vasodilatateurs recommandés | Vasodilatateurs contre-indiqués")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("peric-o3-cli1", "235-02", "signes", "Péricardite aiguë : clinique", "multiple", 2,
    "Péricardite aiguë : signes cliniques évocateurs ?",
    ["Douleur soulagée en antéflexion", "Douleur majorée à l’inspiration", "Frottement péricardique", "Syndrome grippal récent"],
    ["Péricarde", "Douleur"],
    "Clinique",
    "Péricardite aiguë : douleur thoracique positionnelle, augmentée par l’inspiration profonde et le décubitus, soulagée par l’antéflexion, non calmée par la trinitrine ; frottement péricardique ; contexte viral récent ou syndrome grippal, fièvre modérée ; ECG : sus-décalage diffus concave sans miroir ; traitement : AINS à dose anti-inflammatoire + colchicine ; hospitalisation si critères de gravité.",
    ESC, saisie=multiple("+Douleur soulagée en antéflexion", "+Douleur majorée à l’inspiration", "+Frottement péricardique", "+Syndrome grippal récent", "Douleur calmée par la trinitrine", "Douleur à type de brûlure épigastrique postprandiale")))
C(Carte("peric-o3-tam1", "235-03", "complications", "Tamponnade", "multiple", 2,
    "Tamponnade : signes cliniques et échographiques ?",
    ["Pouls paradoxal", "Turgescence jugulaire", "Compression diastolique des cavités droites", "Veine cave inférieure dilatée"],
    ["Péricarde", "Choc"],
    "Tamponnade",
    "Signes de gravité d’une péricardite imposant un drainage urgent : tamponnade (hypotension, tachycardie, pouls paradoxal, signes d’insuffisance cardiaque droite : turgescence jugulaire) ; ils imposent une échocardiographie immédiate : épanchement abondant, compression diastolique de l’oreillette et du ventricule droits, variations respiratoires des flux, veine cave inférieure dilatée non compliante ; l’appel du chirurgien pour un drainage en urgence.",
    ESC, saisie=multiple("+Pouls paradoxal", "+Turgescence jugulaire", "+Compression diastolique des cavités droites", "+Veine cave inférieure dilatée", "Hypertension artérielle", "Pouls bondissant")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("peric-q3-hos1", "235-02", "prises-en-charge", "Péricardite : durée de la colchicine", "unique", 2,
    "Péricardite aiguë, premier épisode : durée de la colchicine ?",
    ["3 mois"],
    ["Péricarde", "Gravité"],
    "Colchicine",
    "Péricardite aiguë : douleur thoracique positionnelle, contexte viral récent, frottement, sus-décalage ST diffus ; AINS à dose anti-inflammatoire pendant 1 à 2 semaines + colchicine pendant 3 mois (6 mois en cas de récidive) ; hospitalisation si critères de gravité (fièvre > 38 °C, début subaigu, épanchement abondant, tamponnade, échec des AINS, myocardite, immunodépression, anticoagulant, traumatisme).",
    ESC, saisie=unique("+3 mois", "7 jours", "1 an", "À vie")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("peric-r3-pos1", "235-02", "signes", "Péricardite : position antalgique", "unique", 2,
    "Péricardite aiguë : position qui soulage la douleur ?",
    ["Antéflexion du tronc"],
    ["Péricarde", "Douleur"],
    "Position",
    "Péricardite aiguë : douleur thoracique positionnelle (majorée en décubitus et à l’inspiration, soulagée par l’antéflexion), frottement péricardique, contexte viral récent ; ECG : sus-décalage ST diffus concave sans miroir, sous-décalage de PQ ; traitement : AINS à dose anti-inflammatoire pendant 1 à 2 semaines + colchicine pendant 3 mois.",
    CNEC, saisie=unique("+Antéflexion du tronc", "Décubitus dorsal", "Décubitus latéral gauche", "Position de Trendelenburg")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("peric-u3-rx1", "235-06", "imagerie", "Péricardite : radiographie", "unique", 2,
    "Péricardite aiguë sans épanchement abondant : radiographie thoracique ?",
    ["Souvent normale"],
    ["Péricarde", "Radiographie"],
    "Aspect",
    "Imagerie de la péricardite aiguë : échocardiographie systématique (épanchement, tamponnade, fonction ventriculaire), mais une échocardiographie normale n’élimine pas le diagnostic ; radiographie thoracique le plus souvent normale, cardiomégalie en carafe si épanchement abondant ; recherche d’une atteinte pleuro-pulmonaire.",
    ESC, saisie=unique("+Souvent normale", "Toujours une cardiomégalie en carafe", "Œdème pulmonaire constant", "Élargissement médiastinal")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-235-01", "235-01", "signes", "Péricardite", "unique", 5,
    "Frottement péricardique : particularité ?",
    ["Fugace, persiste en apnée"],
    ["Bruit de cuir neuf", "Bord gauche"],
    "Sémiologie",
    "Il disparaît en apnée s’il est pleural ; péricardique, il persiste.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Fugace, persiste en apnée", "Disparaît en apnée", "Audible à l’aisselle", "Diastolique, irradie au cou")))
C(Carte("v70-235-02", "235-04", "biologie", "Péricardite", "unique", 5,
    "Péricardite avec troponine élevée : diagnostic ?",
    ["Myopéricardite"],
    ["IRM cardiaque", "Repos sportif"],
    "Biologie",
    "Atteinte du myocarde associée : hospitaliser, IRM, repos.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Myopéricardite", "Infarctus certain", "Tamponnade", "Pleurésie")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-235-03", "235-01", "seuils", "Péricardite", "unique", 7,
    "Péricardite récidivante : quel intervalle libre exige la définition ?",
    ["4 à 6 semaines"],
    ["Plus court : péricardite incessante", "Colchicine 6 mois"],
    "Durée",
    "Chronique : au-delà de 3 mois.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+4 à 6 semaines", "24 heures", "6 mois", "2 ans")))
C(Carte("v70-235-04", "235-04", "imagerie", "Péricardite", "unique", 6,
    "Péricardite : dans quelle dérivation le segment ST est-il sous-décalé ?",
    ["aVR"],
    ["Partout ailleurs, sus-décalage", "Pas de miroir ailleurs"],
    "Anatomie",
    "V1 peut l’être aussi.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+aVR", "V5", "DII", "V3")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-235-05", "235-04", "signes", "Péricardite", "unique", 7,
    "Péricardite : combien de stades électriques évolutifs ?",
    ["4"],
    ["Holzmann", "Repolarisation"],
    "Nombre",
    "ST concave, puis plat, puis T négatives, puis normal.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+4", "1", "7", "12")))
C(Carte("v70-235-06", "235-05", "signes", "Péricardite", "unique", 7,
    "Ponction péricardique non urgente : quelle voie ?",
    ["Sous-xiphoïdienne échoguidée"],
    ["Aiguille à 30-45°", "Épaisseur > 20 mm"],
    "Sémiologie",
    "Ou apicale selon l’épanchement.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Sous-xiphoïdienne échoguidée", "Dorsale", "Sus-claviculaire", "Axillaire")))
C(Carte("v70-235-07", "235-08", "signes", "Péricardite", "unique", 7,
    "Péricardite : quelle élévation signe une atteinte myocardique ?",
    ["Troponine"],
    ["Myopéricardite", "Hospitalisation"],
    "Sémiologie",
    "IRM cardiaque utile.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Troponine", "D-dimères", "Lipase", "Bilirubine")))
C(Carte("v70-235-08", "235-12", "sante-publique", "Péricardite", "unique", 7,
    "Péricardite bénigne du sportif : combien de temps sans compétition ?",
    ["3 mois"],
    ["CRP, ECG et écho normalisés", "1 mois si non-sportif"],
    "Durée",
    "Myocardite : 3 à 6 mois.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+3 mois", "3 jours", "2 ans", "18 mois")))
C(Carte("v70-235-09", "235-13", "complications", "Péricardite", "unique", 7,
    "Péricardite constrictive : quel aspect de la courbe de pression ventriculaire ?",
    ["Dip-plateau"],
    ["Adiastolie", "Cathétérisme"],
    "Complication",
    "Calcifications péricardiques.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Dip-plateau", "Dents de scie", "Pic unique", "Courbe plate")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-235-10", "235-14", "etiologies", "Tamponnade", "unique", 7,
    "Tamponnade : quelle cause est la plus fréquente hors traumatisme et geste ?",
    ["Cancer"],
    ["Sein, bronche", "Récidive fréquente"],
    "Étiologie",
    "Cytologie du liquide.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Cancer", "Virus", "Lupus", "Goutte")))
C(Carte("v71-235-01", "235-08", "prises-en-charge", "Péricardite et anticoagulant", "unique", 6,
    "Péricardite aiguë chez un patient sous anticoagulant : où le traiter ?",
    ["À l’hôpital"],
    ["Risque d’hémopéricarde", "Critère mineur"],
    "Lieu",
    "Traitement anticoagulant, traumatisme récent et immunodépression sont aussi des critères d’hospitalisation.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+À l’hôpital", "Au cabinet", "En maison médicale", "À distance")))
C(Carte("v71-235-02", "235-08", "signes", "Tamponnade", "unique", 7,
    "Péricardite : quelle anomalie du pouls à l’inspiration annonce une tamponnade ?",
    ["Il faiblit"],
    ["Pouls paradoxal", "Turgescence jugulaire"],
    "Anomalie",
    "La pression systolique chute de plus de 10 mmHg à l’inspiration. L’échographie et le drainage sont urgents.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Il faiblit", "Il s’accélère seul", "Il se dédouble", "Il devient bondissant")))
C(Carte("v71-235-03", "235-08", "prises-en-charge", "Péricardite et anticoagulant", "unique", 6,
    "Quel lieu de soins pour une péricardite aiguë d’un patient sous AVK ?",
    ["Hôpital"],
    ["Hémopéricarde craint", "Facteur de risque"],
    "Lieu",
    "Fièvre élevée, début progressif, gros épanchement et échec des AINS mènent aussi à l’hôpital.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Hôpital", "Domicile", "Maison médicale", "Télésurveillance")))
C(Carte("v71-235-04", "235-08", "signes", "Pouls paradoxal", "unique", 6,
    "Dans la tamponnade, que fait le pouls quand le patient inspire ?",
    ["Il faiblit"],
    ["Chute de plus de 10 mmHg", "Jugulaires gonflées"],
    "Variation",
    "Asthme aigu grave et embolie pulmonaire donnent aussi ce signe.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Il faiblit", "Il se renforce", "Il s’accélère", "Il se dédouble")))
C(Carte("v71-235-05", "235-08", "prises-en-charge", "Péricardite rebelle", "unique", 6,
    "Une semaine d’anti-inflammatoire sans effet sur une péricardite : quelle suite ?",
    ["Hospitalisation"],
    ["Critère de gravité", "Chercher une cause"],
    "Suite",
    "On refait l’échographie et l’on cherche tuberculose, cancer ou maladie auto-immune.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Hospitalisation", "Arrêt du traitement", "Antibiotique", "Doublement de la colchicine")))
C(Carte("v71-235-06", "235-05", "prises-en-charge", "Sous l’appendice, vers l’épaule", "unique", 4,
    "Épanchement du péricarde bien toléré à prélever : quel abord choisir ?",
    ["Sous-xiphoïdienne échoguidée"],
    ["Aiguille vers l’épaule gauche", "Scopie ou échographie"],
    "Abord",
    "Le geste se fait sous contrôle d’image.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Sous-xiphoïdienne échoguidée", "Transœsophagienne", "Trans-septale", "Dorsale basse")))
C(Carte("v71-235-07", "235-15", "imagerie", "Le cœur baigne", "unique", 1,
    "Pouls paradoxal et jugulaires turgescentes : quel examen immédiat ?",
    ["Échocardiographie"],
    ["Collapsus des cavités droites", "Lit du malade"],
    "Examen",
    "Elle guide aussi la ponction.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 235 Péricardite aiguë", "https://www.sfcardio.fr"), saisie=unique("+Échocardiographie", "Radiographie du thorax de profil", "Coroscanner", "Cathétérisme")))
C(Carte("v71-235-08", "235-10", "medicaments", "L’anti-inflammatoire du coronarien", "unique", 2,
    "Frottement trois jours après un STEMI : quel anti-inflammatoire garde-t-on ?",
    ["Aspirine"],
    ["500 à 1 000 mg", "Cicatrice fragile"],
    "Médicament",
    "Les autres AINS gênent la cicatrisation.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Aspirine", "Ibuprofène", "Naproxène", "Célécoxib")))
C(Carte("v71-235-09", "235-04", "signes", "Un détail avant le QRS", "unique", 2,
    "Douleur soulagée assis penché en avant : quel signe électrique précoce, très évocateur, regarder en D2 ?",
    ["Sous-décalage du segment PQ"],
    ["Atteinte auriculaire", "Présent dès les premières heures"],
    "Signe",
    "Il traduit l’atteinte des oreillettes.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Sous-décalage du segment PQ", "Onde Q large", "Bloc de branche gauche", "Allongement du QT")))
C(Carte("v71-235-10", "235-04", "signes", "Des stades qui se suivent", "unique", 2,
    "Du ST concave au retour à la normale : combien d’étapes selon Holzmann ?",
    ["4"],
    ["Diffuses, sans miroir", "Étalées sur plusieurs semaines"],
    "Nombre",
    "Elles s’étalent sur plusieurs semaines.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+4", "2", "3", "7")))
C(Carte("v71-235-11", "235-01", "maladies", "Assis penché en avant", "unique", 1,
    "Précordialgies augmentées à l’inspiration, calmées penché en avant, après un rhume : quel diagnostic ?",
    ["Péricardite aiguë"],
    ["Frottement inconstant", "ECG parfois normal"],
    "Diagnostic",
    "L’ECG peut rester normal.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Péricardite aiguë", "Angor stable", "Pneumonie", "Dissection aortique")))
C(Carte("v71-235-12", "235-01", "signes", "Un bruit de cuir neuf", "unique", 2,
    "Péricardite : qu’est-ce qui caractérise le frottement à l’auscultation ?",
    ["Fugace, persiste en apnée"],
    ["Différence avec la plèvre", "Réausculter souvent"],
    "Caractère",
    "Le frottement pleural, lui, disparaît alors.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Fugace, persiste en apnée", "Permanent, disparaît en apnée", "Diastolique, irradié au cou", "Systolique, maximal à l’aisselle")))
C(Carte("v71-235-13", "235-01", "seuils", "Le silence entre deux crises", "unique", 3,
    "Sans cette pause, on la dit incessante : quelle pause exiger ?",
    ["4 à 6 semaines"],
    ["Sinon, péricardite incessante", "Colchicine préventive"],
    "Délai",
    "Sans cette pause, on parle de forme incessante.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+4 à 6 semaines", "2 à 3 jours", "6 à 12 mois", "2 à 5 ans")))
C(Carte("v71-235-14", "235-03", "prises-en-charge", "Une aiguille sous la xiphoïde", "unique", 1,
    "Échographie : oreillette droite écrasée, malade en collapsus : quel traitement ?",
    ["Drainage péricardique urgent"],
    ["Échoguidé ou chirurgical", "Remplir en attendant"],
    "Traitement",
    "Un remplissage aide en attendant.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Drainage péricardique urgent", "Diurétique et surveillance", "Pontage coronaire", "Colchicine seule")))
C(Carte("v71-235-15", "235-02", "maladies", "Penché en avant, il va mieux", "unique", 1,
    "Douleur rétrosternale calmée par l’antéflexion après un syndrome grippal : quelle cause ?",
    ["Péricardite aiguë virale"],
    ["Frottement", "Fièvre modérée"],
    "Cause",
    "Les coxsackies sont souvent en cause.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 235 Péricardite aiguë", "https://www.sfcardio.fr"), saisie=unique("+Péricardite aiguë virale", "Dissection aortique", "Embolie pulmonaire", "Péricardite tuberculeuse")))
C(Carte("v71-235-16", "235-02", "imagerie", "Un ECG sans miroir", "unique", 2,
    "Péricardite au premier stade : comment décrire le segment ST ?",
    ["Sus-décalage diffus concave"],
    ["Sous-décalage de PQ", "Pas de miroir"],
    "Description",
    "Le sous-décalage de PQ est un signe précoce.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 235 Péricardite aiguë", "https://www.sfcardio.fr"), saisie=unique("+Sus-décalage diffus concave", "Sous-décalage localisé horizontal", "Sus-décalage localisé convexe", "Onde de Pardee en DII")))
C(Carte("v71-235-17", "235-02", "medicaments", "Éviter la rechute", "unique", 2,
    "Prévenir la récidive d’une première péricardite : combien de temps donner la colchicine ?",
    ["3 mois"],
    ["Associée à l’aspirine ou un AINS", "Dose selon le poids"],
    "Durée",
    "En cas de récidive, on poursuit six mois au moins.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 235 Péricardite aiguë", "https://www.sfcardio.fr"), saisie=unique("+3 mois", "1 semaine", "10 jours", "2 ans")))
C(Carte("v71-235-18", "235-08", "prises-en-charge", "Sept jours après", "unique", 2,
    "Péricardite aiguë sans critère de gravité : quand revoir le patient ?",
    ["Une réévaluation à 1 semaine"],
    ["Réponse aux AINS", "CRP"],
    "Date",
    "Une mauvaise réponse est un critère de gravité.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Une réévaluation à 1 semaine", "Une réévaluation à 6 mois", "Une réévaluation à 1 an", "Une réévaluation à 3 mois")))
C(Carte("v71-235-19", "235-08", "prises-en-charge", "Il rentre chez lui", "unique", 2,
    "Péricardite aiguë bien tolérée, patient de 26 ans : où la soigner ?",
    ["Un traitement en ambulatoire"],
    ["Troponine normale", "Fièvre < 38 °C"],
    "Lieu",
    "Il est revu à une semaine.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Un traitement en ambulatoire", "Un traitement en réanimation", "Un transfert en chirurgie cardiaque", "Un isolement en infectiologie")))
C(Carte("v71-235-20", "235-08", "medicaments", "Le duo de trois mois", "unique", 2,
    "Péricardite aiguë sans critère de gravité : quelle association médicamenteuse ?",
    ["AINS et colchicine"],
    ["Trois mois", "Récidive prévenue"],
    "Association",
    "Le repos sportif s’y ajoute.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+AINS et colchicine", "Furosémide et amiodarone", "Prednisone et héparine", "Digoxine et nitrés")))
C(Carte("v71-235-21", "235-13", "signes", "Une racine carrée", "unique", 7,
    "Péricardite calcifiée : quel profil montre le cathétérisme droit ?",
    ["Dip-plateau"],
    ["Remplissage brutalement arrêté", "Égalisation des pressions"],
    "Profil",
    "Le signe de Kussmaul l’accompagne au lit du malade.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Dip-plateau", "Onde v géante", "Pouls alternant", "Gradient sous-aortique")))
C(Carte("v71-235-22", "235-12", "medicaments", "Un comprimé de côté", "unique", 6,
    "Cortisone et inflammation du péricarde : à quel moment du traitement ?",
    ["Pas en première intention"],
    ["Risque de rechute", "Aspirine et colchicine"],
    "Place",
    "Ils servent si les AINS sont contre-indiqués.",
    ("ESC 2015 · Adler Y et al. Guidelines for the diagnosis and management of pericardial diseases. Eur Heart J 2015;36:2921-64", "https://doi.org/10.1093/eurheartj/ehv318"), saisie=unique("+Pas en première intention", "Systématiques à forte dose", "En injection péricardique", "Associés d’emblée à la colchicine")))
C(Carte("v71-235-23", "235-09", "germes", "Selon où l’on vit", "unique", 4,
    "Péricardite en pays de forte endémie : quelle cause passe en tête ?",
    ["La tuberculose"],
    ["Évolution subaiguë", "Constriction possible"],
    "Cause",
    "Dans les pays développés, la cause est surtout virale ou idiopathique.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 235 Péricardite aiguë", "https://www.sfcardio.fr"), saisie=unique("+La tuberculose", "Une cause virale banale", "Un lupus", "Une hypothyroïdie")))
C(Carte("v71-235-24", "235-09", "germes", "Un rhume avant la douleur", "unique", 4,
    "Péricardite aiguë en France : quelle cause retient-on le plus souvent ?",
    ["Virale ou idiopathique"],
    ["Syndrome grippal récent", "Pas d’enquête virologique"],
    "Cause",
    "Une forme atypique ou traînante fait élargir le bilan.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 235 Péricardite aiguë", "https://www.sfcardio.fr"), saisie=unique("+Virale ou idiopathique", "Tuberculeuse", "Néoplasique", "Urémique")))
