"""Item 88 · Trouble aigu de la parole. Dysphonie."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

ORL = ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 88 Dysphonie", "https://www.orlfrance.org")
CEN = ("Collège des enseignants de neurologie · Troubles de la parole et dysarthries", "https://www.cen-neurologie.fr")

LOT = Lot(items=[88], theme={88: "orl"}, icone={88: "speech"}, etiquette={88: "Dysphonie"})
C = LOT.cartes.append

C(Carte("voix-larynx", "88-01", "mecanismes", "Fonctions du larynx", "multi", 2,
    "Fonctions du larynx ?",
    ["Protection des voies aériennes"],
    ["Carrefour aérodigestif", "Cordes vocales"],
    "Trois fonctions",
    "Le larynx assure trois fonctions : respiratoire (passage de l’air, ouverture de la glotte par le muscle crico-aryténoïdien postérieur, seul abducteur), sphinctérienne de protection des voies aériennes inférieures lors de la déglutition (fermeture glottique, bascule de l’épiglotte, toux réflexe) et phonatoire (production du son par la vibration des cordes vocales). Innervation motrice par le nerf récurrent (laryngé inférieur), branche du X.",
    ORL, saisie=multiple("+Respiration", "+Protection des voies aériennes", "+Phonation", "Déglutition du bol alimentaire", "Olfaction")))
C(Carte("voix-son", "88-02", "mecanismes", "Émission d’un son", "order", 3,
    "Ordonnez les étapes de la production de la voix.",
    ["Fermeture des cordes vocales"],
    ["Souffle", "Résonateurs"],
    "Souffleur, vibrateur, résonateurs",
    "Production de la voix : le souffle expiratoire (soufflerie pulmonaire) met en vibration les cordes vocales rapprochées (vibrateur glottique, fermeture par les muscles adducteurs), produisant un son laryngé dont la hauteur dépend de la tension et de la masse des cordes vocales (muscle crico-thyroïdien) ; ce son est ensuite amplifié et modulé par les cavités de résonance (pharynx, bouche, fosses nasales) et articulé (langue, lèvres, voile) pour former la parole.",
    ORL, saisie=ordre("Expiration pulmonaire", "Fermeture des cordes vocales", "Vibration de la muqueuse glottique", "Résonance et articulation")))
C(Carte("voix-parole", "88-03", "signes", "Trouble aigu de la parole", "match", 2,
    "Associez chaque trouble aigu de la parole à son mécanisme.",
    ["Aphasie → trouble du langage"],
    ["Dysarthrie", "Dysphonie"],
    "Distinguer",
    "Trouble aigu de la parole : altération récente de l’expression orale. Distinguer : aphasie (trouble du langage par atteinte des aires corticales de l’hémisphère dominant, manque du mot, paraphasies, troubles de compréhension, urgence neurovasculaire), dysarthrie (trouble de l’articulation par atteinte motrice : paralytique, cérébelleuse, extrapyramidale, AVC du tronc, myasthénie), dysphonie (trouble de la voix, origine laryngée). Une aphasie ou une dysarthrie brutales imposent l’alerte AVC.",
    CEN, saisie=appariement(("Aphasie", "Trouble du langage"), ("Dysarthrie", "Trouble de l’articulation"), ("Dysphonie", "Trouble de la voix"))))
C(Carte("voix-definition", "88-04", "signes", "Définition de la dysphonie", "single", 1,
    "Définition d’une dysphonie ?",
    ["Altération de la voix"],
    ["Timbre", "Hauteur"],
    "Larynx",
    "Dysphonie : altération de la voix dans au moins un de ses paramètres, la hauteur, l’intensité ou le timbre (voix rauque, voilée, bitonale, cassée, fatigable). L’aphonie est la perte totale de la voix. Toute dysphonie persistant plus de 3 semaines, surtout chez un fumeur, impose un examen laryngé à la recherche d’un cancer.",
    ORL, saisie=unique("+Altération de la voix", "Trouble articulaire", "Trouble du langage", "Difficulté à avaler")))
C(Carte("voix-demarche", "88-05", "methodologie", "Démarche diagnostique", "truefalse", 1,
    "Vrai ou faux sur la démarche devant une dysphonie ?",
    ["Examen laryngé si plus de 3 semaines"],
    ["Tabac", "Nasofibroscopie"],
    "3 semaines",
    "Démarche : interrogatoire (mode d’installation, ancienneté, tabac et alcool, surmenage vocal, chirurgie cervicale ou thoracique récente, intubation, reflux, signes associés : dysphagie, dyspnée, otalgie réflexe, amaigrissement, adénopathie), examen ORL complet et palpation cervicale, puis examen du larynx par nasofibroscopie. Toute dysphonie de plus de 3 semaines, en particulier chez un fumeur, impose un examen laryngé spécialisé (cancer).",
    ORL, saisie=vrai_faux("V Une dysphonie de plus de 3 semaines impose un examen laryngé | Une dysphonie de plus de 3 semaines peut se surveiller sans examen laryngé", "V La palpation cervicale fait partie de l’examen | La palpation cervicale est inutile", "F Une dysphonie chez un fumeur se surveille plusieurs mois | Une dysphonie chez un fumeur impose un examen laryngé rapide", "F L’examen du larynx n’est utile qu’en cas de dyspnée | L’examen du larynx est utile même sans dyspnée")))
C(Carte("voix-causes", "88-06", "etiologies", "Principales causes de dysphonie", "multi", 1,
    "Principales causes de dysphonie ?",
    ["Laryngite"],
    ["Tabac", "Nerf récurrent"],
    "Quatre causes",
    "Quatre grandes causes de dysphonie : inflammatoires et infectieuses (laryngites aiguës et chroniques), tumorales (cancer du larynx, lésions précancéreuses, papillomatose), neurologiques (paralysie laryngée, maladie de Parkinson, dysphonie spasmodique), et lésions bénignes de la corde vocale ou dysfonctionnelles (nodules, polype, kyste, œdème de Reinke, malmenage vocal).",
    ORL, saisie=multiple("+Laryngite", "+Cancer du larynx", "+Paralysie laryngée", "+Nodules des cordes vocales", "Otite séromuqueuse", "Rhinite allergique")))
C(Carte("voix-examens", "88-07", "imagerie", "Examens de première intention", "single", 2,
    "Examen de première intention devant une dysphonie persistante ?",
    ["Nasofibroscopie laryngée"],
    ["Mobilité", "Muqueuse"],
    "Voir le larynx",
    "Examen de première intention : laryngoscopie indirecte au miroir ou, plus souvent, nasofibroscopie laryngée en consultation ORL, qui analyse la muqueuse des cordes vocales (lésion, inflammation) et leur mobilité. Stroboscopie pour étudier la vibration. Laryngoscopie directe en suspension sous anesthésie générale si lésion suspecte (biopsie, bilan d’extension, panendoscopie).",
    ORL, saisie=unique("+Nasofibroscopie laryngée", "Scanner cervical", "IRM cérébrale", "Radiographie du thorax")))
C(Carte("voix-paralysie-orientation", "88-08", "etiologies", "Orientation devant une paralysie laryngée", "match", 3,
    "Associez chaque contexte de paralysie récurrentielle à sa cause.",
    ["Après thyroïdectomie → lésion chirurgicale"],
    ["Côté gauche", "Médiastin"],
    "Trajet du récurrent",
    "Paralysie récurrentielle : orientation selon le contexte. Après chirurgie (thyroïdectomie, chirurgie cardiaque, carotidienne, œsophagienne ou du rachis cervical) : lésion iatrogène. Côté gauche (trajet thoracique sous la crosse aortique) : cancer bronchopulmonaire ou de l’œsophage, adénopathies médiastinales, anévrisme de l’aorte. Avec atteinte d’autres nerfs crâniens : lésion de la base du crâne ou du tronc cérébral (syndrome de Wallenberg). Avec masse cervicale : cancer de la thyroïde. Restent les causes idiopathiques (virales).",
    ORL, saisie=appariement(("Après thyroïdectomie", "Lésion chirurgicale du récurrent"), ("Paralysie gauche chez un fumeur", "Cancer bronchopulmonaire"), ("Atteinte de plusieurs nerfs crâniens", "Lésion de la base du crâne"))))
C(Carte("voix-imagerie", "88-09", "imagerie", "Imagerie devant une dysphonie", "truefalse", 3,
    "Vrai ou faux sur l’imagerie devant une dysphonie ?",
    ["Paralysie inexpliquée : scanner de la base du crâne au médiastin"],
    ["Trajet nerveux", "Cancer"],
    "Trajet du X",
    "L’imagerie n’est pas systématique devant une dysphonie. Paralysie laryngée inexpliquée : scanner injecté explorant tout le trajet du nerf vague et du récurrent, de la base du crâne au médiastin (jusqu’à la crosse aortique à gauche), éventuellement IRM du tronc cérébral et échographie thyroïdienne. Cancer du larynx : scanner cervico-thoracique pour le bilan d’extension, TEP selon le cas.",
    ORL, saisie=vrai_faux("V Une paralysie inexpliquée impose une imagerie du trajet nerveux | Une paralysie inexpliquée se surveille sans imagerie", "V Le scanner explore jusqu’au médiastin | Le scanner s’arrête au larynx", "F L’imagerie est systématique devant toute dysphonie | L’imagerie n’est pas systématique devant une dysphonie", "F Une radiographie cervicale suffit | Une radiographie cervicale est insuffisante")))
C(Carte("voix-trainante", "88-10", "etiologies", "Orientation devant une dysphonie traînante", "multi", 2,
    "Éléments orientant vers un cancer du larynx devant une dysphonie traînante ?",
    ["Tabagisme"],
    ["Douleur projetée", "Cou"],
    "Cancer",
    "Dysphonie traînante (plus de 3 semaines) : rechercher en priorité un cancer du larynx chez le fumeur et buveur (homme de plus de 50 ans), surtout en cas de dysphagie, otalgie réflexe, dyspnée laryngée, hémoptysie, adénopathie cervicale, amaigrissement. Autres orientations : surmenage vocal chez un professionnel de la voix (nodules), reflux laryngo-pharyngé, laryngite chronique tabagique, œdème de Reinke (fumeuse), corticoïdes inhalés (mycose laryngée), hypothyroïdie, maladie neurologique.",
    ORL, saisie=multiple("+Tabagisme", "+Otalgie réflexe", "+Adénopathie cervicale", "+Dysphagie", "Rhinorrhée claire", "Fièvre aiguë")))
C(Carte("voix-paralysie", "88-11", "signes", "Paralysie laryngée uni ou bilatérale", "sort", 3,
    "Signe de paralysie laryngée unilatérale ou bilatérale ?",
    ["Dyspnée laryngée : bilatérale"],
    ["Voix bitonale", "Dyspnée"],
    "Uni ou bilatérale",
    "Paralysie laryngée unilatérale : dysphonie (voix soufflée, bitonale, fatigable), fausses routes aux liquides, toux inefficace ; la dyspnée est rare. Diagnostic par nasofibroscopie (corde vocale immobile en position paramédiane ou latérale). Paralysie bilatérale (en fermeture, après thyroïdectomie totale) : voix souvent peu altérée mais dyspnée laryngée avec stridor inspiratoire, pouvant imposer une trachéotomie en urgence ; en ouverture : aphonie et fausses routes graves.",
    ORL, saisie=tri("Unilatérale", "Bilatérale", a=["Voix bitonale", "Voix soufflée"], b=["Dyspnée laryngée", "Stridor inspiratoire", "Risque de trachéotomie"])))
C(Carte("voix-parkinson", "88-12", "signes", "Voix et parole parkinsoniennes", "single", 2,
    "Caractéristiques de la dysarthrie parkinsonienne ?",
    ["Voix monotone de faible intensité"],
    ["Hypophonie", "Réduction des mouvements"],
    "Hypokinétique",
    "Dans le syndrome parkinsonien, la dysarthrie est hypokinétique : voix de faible intensité (hypophonie), monotone (perte de la prosodie), débit accéléré avec accélérations paroxystiques, articulation imprécise, parfois palilalie ; dysphonie avec voix voilée. Rééducation orthophonique intensive (méthode LSVT, centrée sur l’intensité vocale). Distinguer la dysarthrie cérébelleuse (voix scandée, explosive) et paralytique (voix nasonnée, pseudobulbaire).",
    CEN, saisie=unique("+Voix monotone et faible", "Voix scandée", "Voix bitonale", "Voix nasonnée isolée")))
C(Carte("voix-laryngite", "88-13", "maladies", "Laryngites aiguës et chroniques", "truefalse", 2,
    "Vrai ou faux sur les laryngites ?",
    ["Laryngite aiguë virale : repos vocal"],
    ["Virale", "Chronique"],
    "Aiguë ou chronique",
    "Laryngite aiguë de l’adulte : le plus souvent virale, dans un contexte de rhinopharyngite, dysphonie avec toux, guérison spontanée en quelques jours ; traitement : repos vocal, humidification, arrêt du tabac, pas d’antibiotique. Laryngite aiguë de l’enfant : risque de dyspnée (laryngite sous-glottique, épiglottite). Laryngite chronique : liée au tabac, à l’alcool, au reflux, au surmenage vocal ; lésions blanches (leucoplasies) ou rouges, précancéreuses, à biopsier ; surveillance prolongée.",
    ORL, saisie=vrai_faux("V La laryngite aiguë de l’adulte est surtout virale | La laryngite aiguë de l’adulte est surtout bactérienne", "V Une leucoplasie laryngée doit être biopsiée | Une leucoplasie laryngée se surveille sans biopsie", "F Une antibiothérapie est systématique | Une antibiothérapie n’est pas systématique", "F La laryngite chronique est sans risque de cancer | La laryngite chronique expose au cancer")))
C(Carte("voix-urgence", "88-14", "complications", "Risque vital d’une immobilité laryngée", "multi", 2,
    "Signes de gravité d’une immobilité laryngée bilatérale ?",
    ["Dyspnée inspiratoire avec stridor"],
    ["Signes de lutte", "Trachéotomie"],
    "Dyspnée laryngée",
    "Une immobilité laryngée bilatérale en fermeture (après thyroïdectomie, intubation prolongée, atteinte neurologique, ankylose crico-aryténoïdienne, cancer) expose à l’asphyxie : dyspnée inspiratoire avec stridor ou cornage, tirage, bradypnée inspiratoire, cyanose, sueurs, agitation. Urgence : position assise, oxygène, corticoïdes, avis ORL et anesthésiste immédiat, intubation ou trachéotomie. Une immobilité en ouverture expose aux fausses routes et aux pneumopathies d’inhalation.",
    ORL, saisie=multiple("+Stridor inspiratoire", "+Tirage", "+Cyanose", "+Agitation", "Toux productive isolée", "Voix rauque isolée")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "voix-definition": "edn-088-04-v55",
    "voix-parole": "edn-088-03-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 16) ---
C(Carte("voix-r-imm1", "088-14", "complications", "Immobilité laryngée", "match", 5,
    "Associer immobilité laryngée et risque",
    ["Associer"],
    ["Récurrent", "Glotte"],
    "Urgence",
    "Immobilité laryngée bilatérale en fermeture : dyspnée laryngée, risque asphyxique (trachéotomie) ; immobilité en ouverture : fausses routes ; unilatérale : dysphonie. Causes : après thyroïdectomie (récurrent), intubation prolongée (ankylose crico-aryténoïdienne), atteinte neurologique.",
    ORL, saisie=appariement(("Bilatérale en fermeture", "Asphyxie"), ("Bilatérale en ouverture", "Fausses routes"), ("Unilatérale", "Dysphonie"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("voix-o-cau1", "088-06", "etiologies", "Dysphonie : grandes causes", "match", 3,
    "Dysphonie : exemple et grande cause, appariez.",
    ["Appariement"],
    ["Voix rauque", "Larynx"],
    "Causes",
    "Quatre grandes causes : inflammatoires (laryngites aiguës et chroniques), tumorales (cancer du larynx et lésions bénignes de la corde vocale : nodules, polype, œdème de Reinke), neurologiques (paralysie récurrentielle, Parkinson, dysphonie spasmodique), fonctionnelles (malmenage vocal).",
    ORL, saisie=appariement(("Œdème de Reinke", "Lésion bénigne de la corde vocale"), ("Paralysie récurrentielle", "Neurologique"), ("Malmenage vocal", "Fonctionnelle"), ("Laryngite aiguë", "Inflammatoire"))))
C(Carte("voix-o-cau2", "088-06", "maladies", "Dysphonie neurologique", "multiple", 4,
    "Dysphonie : causes neurologiques ?",
    ["Maladie de Parkinson", "Dysphonie spasmodique", "Paralysie récurrentielle"],
    ["Voix", "Laryngoscopie"],
    "Neurologie",
    "Causes neurologiques de dysphonie : paralysie récurrentielle (tumeur, chirurgie thyroïdienne), maladie de Parkinson (voix faible, monotone), dysphonie spasmodique (dystonie laryngée), SLA, myasthénie.",
    CEN, saisie=multiple("+Maladie de Parkinson", "+Dysphonie spasmodique", "+Paralysie récurrentielle", "Nodules vocaux", "Laryngite aiguë virale")))
C(Carte("voix-o-or1", "088-10", "maladies", "Dysphonie traînante du fumeur", "unique", 3,
    "Fumeur, dysphonie depuis 4 semaines : diagnostic à éliminer d’abord ?",
    ["Cancer du larynx"],
    ["Tabac", "Laryngoscopie"],
    "Priorité",
    "Dysphonie traînante (> 3 semaines) : examen du larynx par un ORL (nasofibroscopie). Chez le fumeur, rechercher en priorité un cancer du larynx ; autres causes : laryngite chronique tabagique, reflux laryngo-pharyngé, surmenage vocal chez un professionnel de la voix.",
    ORL, saisie=unique("+Cancer du larynx", "Reflux laryngo-pharyngé", "Nodules vocaux", "Laryngite virale")))
C(Carte("voix-o-or2", "088-10", "seuils", "Dysphonie traînante : délai", "unique", 3,
    "Dysphonie : durée imposant une laryngoscopie ?",
    ["Plus de 3 semaines"],
    ["Traînante", "ORL"],
    "Délai",
    "Toute dysphonie de plus de 3 semaines (traînante) impose un examen ORL avec visualisation du larynx, surtout chez le fumeur (cancer du larynx).",
    ORL, saisie=unique("+Plus de 3 semaines", "Plus de 3 jours", "Plus de 6 mois", "Plus d’un an")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("voix-i-def1", "088-04", "signes", "Dysphonie : définition", "truefalse", 3,
    "Dysphonie : vrai ou faux ?",
    ["Évaluer"],
    ["Timbre", "Aphonie"],
    "Définition",
    "Dysphonie : altération de la voix (timbre, intensité, hauteur), voix rauque, bitonale (paralysie récurrentielle), fatigable ; l’aphonie est la perte totale de la voix. Toute dysphonie persistant plus de 3 semaines impose un examen laryngé à la recherche d’un cancer.",
    ORL, saisie=vrai_faux("V Aphonie : perte totale de la voix | Aphonie : voix rauque", "V Voix bitonale dans la paralysie récurrentielle | Voix bitonale dans la laryngite aiguë", "V Examen laryngé après 3 semaines | Examen laryngé après 6 mois")))
C(Carte("voix-i-def2", "088-04", "signes", "Voix bitonale", "unique", 3,
    "Voix bitonale : évoquer ?",
    ["Paralysie récurrentielle"],
    ["Corde vocale", "Nerf"],
    "Sémiologie",
    "Une voix bitonale (deux tons simultanés) traduit un défaut d’accolement des cordes vocales, typiquement une paralysie récurrentielle unilatérale.",
    ORL, saisie=unique("+Paralysie récurrentielle", "Nodules vocaux", "Laryngite virale", "Reflux pharyngé")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("voix-l-def1", "088-03", "signes", "Trouble aigu de la parole", "match", 3,
    "Trouble et mécanisme : appariez.",
    ["Appariement"],
    ["Langage", "Urgence"],
    "Distinctions",
    "Trouble aigu de la parole : altération récente de l’expression orale. Distinguer l’aphasie (trouble du langage par atteinte des aires corticales de l’hémisphère dominant), la dysarthrie (trouble de l’articulation) et la dysphonie (trouble de la voix d’origine laryngée). Une aphasie ou une dysarthrie brutales imposent l’alerte AVC (urgence neurovasculaire).",
    CEN, saisie=appariement(("Aphasie", "Atteinte corticale de l’hémisphère dominant"), ("Dysarthrie", "Articulation"), ("Dysphonie", "Origine laryngée"))))
C(Carte("voix-l-def2", "088-03", "prises-en-charge", "Aphasie brutale", "unique", 3,
    "Aphasie brutale depuis 30 min : conduite ?",
    ["Appel du 15, alerte AVC"],
    ["Langage", "Urgence"],
    "Conduite",
    "Une aphasie ou une dysarthrie brutales imposent l’alerte AVC : appel du 15 et orientation vers une unité neurovasculaire pour imagerie en urgence et thrombolyse ou thrombectomie si indiquées.",
    CEN, saisie=unique("+Appel du 15, alerte AVC", "Consultation ORL dans la semaine", "Bilan orthophonique", "IRM programmée sous 1 mois")))
C(Carte("voix-l-dys1", "088-07", "imagerie", "Bilan d’une dysphonie", "match", 3,
    "Examen et objectif : appariez.",
    ["Appariement"],
    ["Larynx", "Voix"],
    "Examens",
    "Examen de première intention : nasofibroscopie ou laryngoscopie indirecte au miroir. Stroboscopie : étudier la vibration de la muqueuse des cordes vocales. Laryngoscopie directe en suspension sous anesthésie générale si lésion suspecte : biopsies et bilan d’extension.",
    ORL, saisie=appariement(("Nasofibroscopie", "Première intention"), ("Stroboscopie", "Vibration des cordes vocales"), ("Laryngoscopie directe en suspension", "Biopsie sous anesthésie générale"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("voix-a-par1", "088-12", "signes", "Dysarthrie parkinsonienne", "multiple", 3,
    "Syndrome parkinsonien : caractéristiques de la parole ?",
    ["Voix voilée de faible intensité", "Débit accéléré par paroxysmes", "Prosodie monotone"],
    ["Hypokinésie", "Voix"],
    "Dysarthrie",
    "Dans le syndrome parkinsonien, la dysarthrie hypokinétique associe dysphonie avec voix voilée et faible intensité, prosodie monotone, débit accéléré avec accélérations paroxystiques. Rééducation orthophonique intensive centrée sur l’intensité vocale (LSVT). Distinguer la dysarthrie cérébelleuse (scandée, explosive).",
    CEN, saisie=multiple("+Voix voilée de faible intensité", "+Débit accéléré par paroxysmes", "+Prosodie monotone", "Voix scandée explosive", "Voix nasonnée isolée")))
C(Carte("voix-a-par2", "088-12", "prises-en-charge", "Rééducation de la voix parkinsonienne", "unique", 3,
    "Dysarthrie parkinsonienne : axe de la rééducation orthophonique ?",
    ["Intensité vocale"],
    ["LSVT", "Orthophonie"],
    "Rééducation",
    "La rééducation orthophonique intensive (méthode LSVT) est centrée sur l’intensité vocale.",
    CEN, saisie=unique("+Intensité vocale", "Déglutition", "Articulation des consonnes labiales", "Respiration abdominale isolée")))
C(Carte("voix-a-par3", "088-12", "signes", "Dysarthries comparées", "match", 3,
    "Dysarthrie et cause : appariez.",
    ["Appariement"],
    ["Parole", "Sémiologie"],
    "Dysarthries",
    "Hypokinétique (voix faible, monotone, débit accéléré) : syndrome parkinsonien. Cérébelleuse (scandée, explosive) : syndrome cérébelleux. Paralytique (nasonnée) : atteinte bulbaire.",
    CEN, saisie=appariement(("Voix faible et monotone", "Syndrome parkinsonien"), ("Voix scandée et explosive", "Syndrome cérébelleux"), ("Voix nasonnée", "Atteinte bulbaire"))))
C(Carte("voix-a-dem1", "088-05", "signes", "Dysphonie : interrogatoire", "multiple", 3,
    "Dysphonie : éléments d’interrogatoire ?",
    ["Mode d’installation", "Tabagisme", "Chirurgie cervicale ou thoracique récente"],
    ["Voix", "Laryngoscopie"],
    "Démarche",
    "Interrogatoire : mode d’installation, durée, surmenage vocal, tabagisme et alcool, reflux, intubation ou chirurgie cervicale ou thoracique récente, signes associés (dysphagie, dyspnée, otalgie réflexe). Toute dysphonie persistante au-delà de 3 semaines impose un examen laryngé.",
    ORL, saisie=multiple("+Mode d’installation", "+Tabagisme", "+Chirurgie cervicale ou thoracique récente", "Groupe sanguin", "Vaccination contre la rougeole")))
C(Carte("voix-a-plg1", "088-11", "signes", "Paralysie laryngée", "truefalse", 3,
    "Paralysie laryngée : vrai ou faux ?",
    ["Évaluer"],
    ["Récurrent", "Glotte"],
    "Diagnostic",
    "Le diagnostic se fait par nasofibroscopie : corde vocale immobile. Unilatérale : voix bitonale, fausses routes aux liquides, toux inefficace. Bilatérale (après thyroïdectomie totale) : cordes en position paramédiane, dyspnée laryngée pouvant imposer une trachéotomie en urgence, voix peu altérée.",
    ORL, saisie=vrai_faux("V Diagnostic par nasofibroscopie | Diagnostic par radiographie", "V Fausses routes aux liquides | Fausses routes aux solides surtout", "V Bilatérale : dyspnée au premier plan | Bilatérale : dysphonie au premier plan")))
C(Carte("voix-a-plg2", "088-11", "complications", "Paralysie bilatérale", "unique", 3,
    "Dyspnée laryngée après thyroïdectomie totale : mécanisme ?",
    ["Paralysie récurrentielle bilatérale"],
    ["Paramédiane", "Glotte"],
    "Urgence",
    "Une paralysie récurrentielle bilatérale fixe les cordes en position paramédiane : la voix est peu altérée mais la dyspnée laryngée peut imposer une trachéotomie en urgence.",
    ORL, saisie=unique("+Paralysie récurrentielle bilatérale", "Hypocalcémie isolée", "Œdème de Quincke", "Hématome sous-cutané cervical compressif")))
C(Carte("voix-a-plg3", "088-11", "signes", "Paralysie unilatérale", "multiple", 3,
    "Paralysie laryngée unilatérale : signes ?",
    ["Voix bitonale", "Fausses routes aux liquides", "Toux inefficace"],
    ["Corde", "Fuite"],
    "Clinique",
    "La paralysie unilatérale entraîne une fuite glottique : voix bitonale, soufflée, fausses routes aux liquides, toux inefficace.",
    ORL, saisie=multiple("+Voix bitonale", "+Fausses routes aux liquides", "+Toux inefficace", "Stridor permanent sévère", "Otalgie pulsatile")))
C(Carte("voix-a-fct2", "088-01", "mecanismes", "Muscle abducteur", "unique", 3,
    "Muscle abducteur de la glotte ?",
    ["Crico-aryténoïdien postérieur"],
    ["Respiration", "Récurrent"],
    "Anatomie",
    "Le muscle crico-aryténoïdien postérieur est l’abducteur (ouverture de la glotte) ; il est innervé par le nerf récurrent.",
    ORL, saisie=unique("+Crico-aryténoïdien postérieur", "Crico-thyroïdien", "Thyro-aryténoïdien", "Crico-aryténoïdien latéral")))
C(Carte("voix-a-fct3", "088-01", "mecanismes", "Protection laryngée", "truefalse", 3,
    "Larynx et déglutition : vrai ou faux ?",
    ["Évaluer"],
    ["Fausse route", "Nerf"],
    "Fonctions",
    "Pendant la déglutition, la glotte se ferme et l’épiglotte bascule pour protéger les voies aériennes ; l’innervation motrice est assurée par le nerf récurrent (sauf crico-thyroïdien : nerf laryngé supérieur).",
    ORL, saisie=vrai_faux("V Fermeture glottique à la déglutition | Ouverture glottique à la déglutition", "V Bascule de l’épiglotte | Épiglotte immobile", "V Innervation motrice récurrentielle | Innervation motrice par le facial")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("voix-c-par1", "088-08", "etiologies", "Paralysie récurrentielle gauche", "multiple", 3,
    "Paralysie récurrentielle gauche : causes thoraciques à rechercher ?",
    ["Cancer bronchique", "Adénopathies médiastinales", "Anévrisme de l’aorte"],
    ["Larynx", "Médiastin"],
    "Trajet",
    "Le récurrent gauche a un trajet thoracique sous la crosse aortique : cancer bronchique, adénopathies médiastinales, anévrisme de l’aorte, chirurgie cardiothoracique ; ailleurs : thyroïde (chirurgie, cancer), œsophage, base du crâne, rachis cervical ; restent les causes idiopathiques.",
    ORL, saisie=multiple("+Cancer bronchique", "+Adénopathies médiastinales", "+Anévrisme de l’aorte", "Otite moyenne", "Sinusite maxillaire")))
C(Carte("voix-c-par2", "088-08", "mecanismes", "Trajet du récurrent", "unique", 3,
    "Nerf récurrent gauche : particularité anatomique ?",
    ["Passe sous la crosse aortique"],
    ["Larynx", "Thorax"],
    "Anatomie",
    "Le récurrent gauche descend dans le thorax et passe sous la crosse aortique, d’où une paralysie possible par lésion médiastinale ; le droit passe sous l’artère subclavière.",
    ORL, saisie=unique("+Passe sous la crosse aortique", "Reste cervical strict", "Passe sous la clavicule droite", "Traverse le diaphragme")))
C(Carte("voix-c-ima1", "088-09", "imagerie", "Imagerie d’une paralysie laryngée", "multiple", 3,
    "Paralysie laryngée sans cause évidente : imagerie ?",
    ["Scanner jusqu’à la crosse aortique", "Échographie thyroïdienne"],
    ["Récurrent", "Trajet"],
    "Imagerie",
    "Scanner cervico-thoracique couvrant le trajet du récurrent, jusqu’à la crosse aortique à gauche, échographie thyroïdienne, éventuellement IRM du tronc cérébral si atteinte haute ; scanner cervico-thoracique pour le bilan d’extension d’un cancer laryngé.",
    ORL, saisie=multiple("+Scanner jusqu’à la crosse aortique", "+Échographie thyroïdienne", "Radiographie des sinus", "Scintigraphie osseuse")))
C(Carte("voix-c-son1", "088-02", "mecanismes", "Production de la voix", "order", 3,
    "Émission d’un son : étapes ?",
    ["Fermeture glottique par les adducteurs", "Vibration des plis vocaux sous le souffle", "Résonance dans les cavités"],
    ["Larynx", "Phonation"],
    "Mécanisme",
    "Fermeture par les muscles adducteurs, vibration des plis vocaux sous la pression de l’air expiré, produisant un son laryngé dont la hauteur dépend de la tension (muscle crico-thyroïdien) ; ce son est ensuite amplifié et modulé par les cavités de résonance.",
    ORL, saisie=ordre("Fermeture glottique par les adducteurs", "Vibration des plis vocaux sous le souffle", "Résonance dans les cavités")))
C(Carte("voix-c-son2", "088-02", "mecanismes", "Hauteur de la voix", "unique", 3,
    "Hauteur du son laryngé : facteur déterminant ?",
    ["Tension des plis vocaux"],
    ["Fréquence", "Phonation"],
    "Physiologie",
    "La hauteur du son dépend de la tension des plis vocaux (muscle crico-thyroïdien) ; l’intensité dépend de la pression sous-glottique.",
    ORL, saisie=unique("+Tension des plis vocaux", "Volume des sinus", "Ouverture buccale", "Position de la langue")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("voix-x2-imm1", "088-14", "complications", "Immobilité laryngée bilatérale", "unique", 2,
    "Dyspnée laryngée après thyroïdectomie : conduite immédiate ?",
    ["Appel ORL et anesthésiste immédiat"],
    ["Larynx", "Respiration"],
    "Urgence",
    "Une immobilité laryngée bilatérale en fermeture (paralysie récurrentielle après thyroïdectomie, intubation prolongée, ankylose crico-aryténoïdienne, atteinte neurologique) menace le pronostic vital : position assise, oxygène, appel ORL et anesthésiste immédiat, intubation ou trachéotomie.",
    ORL, saisie=unique("+Appel ORL et anesthésiste immédiat", "Retour à domicile avec corticoïdes", "Orthophonie programmée", "Laryngoscopie à un mois")))
C(Carte("voix-x2-dys1", "088-10", "etiologies", "Dysphonie traînante", "truefalse", 2,
    "Dysphonie traînante : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Voix", "Larynx"],
    "Orientation",
    "Dysphonie traînante (> 3 semaines) : impose un examen ORL avec visualisation du larynx, surtout chez un homme de plus de 50 ans fumeur (cancer du larynx). Autres causes : laryngite chronique tabagique, surmenage vocal chez un professionnel de la voix (nodules), reflux laryngo-pharyngé, paralysie récurrentielle.",
    ORL, saisie=vrai_faux("V Visualisation du larynx | Antibiothérapie d’épreuve sans examen", "V Homme fumeur de plus de 50 ans : cancer à éliminer | Homme fumeur de plus de 50 ans : surveillance simple", "V Surmenage vocal : nodules | Surmenage vocal : paralysie récurrentielle")))

# --- couverture 2026-12 (vague 37) ---

# --- couverture 2026-12 (vague 42) ---
C(Carte("voix-j3-imm1", "088-14", "complications", "Immobilité laryngée : risque vital", "multiple", 2,
    "Immobilité laryngée : situations menaçant le pronostic vital ?",
    ["Paralysie récurrentielle bilatérale après thyroïdectomie", "Ankylose crico-aryténoïdienne après intubation prolongée", "Immobilité bilatérale en fermeture"],
    ["Larynx", "Respiration"],
    "Immobilité",
    "Une immobilité laryngée bilatérale en fermeture menace le pronostic vital (dyspnée laryngée) : causes : paralysie récurrentielle après thyroïdectomie, ankylose crico-aryténoïdienne après intubation prolongée, atteinte neurologique ; une immobilité en ouverture expose aux fausses routes ; position assise, avis ORL urgent, trachéotomie si besoin.",
    ORL, saisie=multiple("+Paralysie récurrentielle bilatérale après thyroïdectomie", "+Ankylose crico-aryténoïdienne après intubation prolongée", "+Immobilité bilatérale en fermeture", "Laryngite aiguë virale de l’adulte", "Nodule de corde vocale")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("voix-k3-exa1", "088-07", "imagerie", "Dysphonie : examens", "truefalse", 2,
    "Examens d’une dysphonie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Larynx", "Voix"],
    "Laryngoscopie",
    "Première intention : examen ORL avec laryngoscopie indirecte au miroir ou nasofibroscopie (aspect des cordes vocales et leur mobilité), stroboscopie pour étudier la vibration de la muqueuse des cordes vocales ; laryngoscopie directe en suspension sous anesthésie générale si lésion suspecte (biopsie, panendoscopie, bilan d’extension).",
    ORL, saisie=vrai_faux("V Nasofibroscopie en première intention | Scanner en première intention", "V Stroboscopie : vibration muqueuse | Stroboscopie : sensibilité laryngée", "F Laryngoscopie en suspension pour une dysphonie banale | Laryngoscopie en suspension si lésion suspecte")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("voix-n3-lar1", "088-14", "complications", "Immobilité laryngée : risque vital", "match", 2,
    "Associer chaque immobilité laryngée à son risque principal",
    ["Appariement"],
    ["Larynx", "Cordes vocales"],
    "Risque vital",
    "Une immobilité laryngée bilatérale en fermeture (adduction) menace le pronostic vital par dyspnée laryngée : avis ORL urgent, position assise, trachéotomie si besoin ; une immobilité en ouverture expose aux fausses routes et aux pneumopathies d’inhalation ; causes : atteinte neurologique (nerfs récurrents, chirurgie thyroïdienne), ankylose crico-aryténoïdienne après intubation prolongée.",
    ORL, saisie=appariement(("Bilatérale en fermeture", "Dyspnée laryngée"), ("Bilatérale en ouverture", "Fausses routes"), ("Après thyroïdectomie", "Atteinte récurrentielle"), ("Après intubation prolongée", "Ankylose crico-aryténoïdienne"))))

# --- couverture 2026-12 (vague 53) ---
C(Carte("voix-u3-lar1", "088-13", "maladies", "Laryngite chronique : terrain", "unique", 2,
    "Laryngite chronique de l’adulte : facteur principal ?",
    ["Tabagisme"],
    ["Larynx", "Voix"],
    "Facteur",
    "Laryngites : aiguë de l’adulte souvent virale, repos vocal, pas d’antibiotique systématique ; laryngite chronique : tabac (premier facteur), alcool, reflux, surmenage vocal ; dysphonie > 3 semaines chez un fumeur : laryngoscopie ; leucoplasie : lésion précancéreuse à biopsier.",
    ORL, saisie=unique("+Tabagisme", "Virus respiratoire saisonnier", "Allergie aux pollens", "Rhume récent")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-088-01", "088-05", "signes", "Dysphonie", "unique", 7,
    "Voix éteinte brutale, cordes normales à l’examen, toux sonore : quelle cause ?",
    ["Dysphonie fonctionnelle"],
    ["Contexte émotionnel", "Orthophonie"],
    "Exploration",
    "Aphonie psychogène.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 88 Dysphonie", "https://www.orlfrance.org"), saisie=unique("+Dysphonie fonctionnelle", "Paralysie récurrentielle", "Cancer", "Laryngite chronique")))
C(Carte("v70-088-02", "088-06", "signes", "Dysphonie", "unique", 7,
    "Enfant de 4 ans enroué depuis des mois : quelle lésion virale redouter ?",
    ["Papillomatose laryngée"],
    ["HPV 6 et 11", "Récidives, dyspnée"],
    "Sémiologie",
    "Laser répété.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 88 Dysphonie", "https://www.orlfrance.org"), saisie=unique("+Papillomatose laryngée", "Cancer", "Diphtérie", "Abcès")))
C(Carte("v70-088-03", "088-13", "signes", "Laryngites", "unique", 7,
    "Voix rauque et tache blanche d’une corde vocale : que faire ?",
    ["Biopsie"],
    ["Leucoplasie", "Tabac"],
    "Sémiologie",
    "Risque de cancer.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 88 Dysphonie", "https://www.orlfrance.org"), saisie=unique("+Biopsie", "Antibiotique", "Repos vocal seul", "Aérosols")))
C(Carte("v70-088-04", "088-14", "prises-en-charge", "Immobilité laryngée", "unique", 7,
    "Paralysie bilatérale en adduction asphyxiante : quel geste ?",
    ["Intubation ou trachéotomie"],
    ["Dyspnée inspiratoire", "Voix presque normale"],
    "Prise en charge",
    "Cordotomie à distance.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 88 Dysphonie", "https://www.orlfrance.org"), saisie=unique("+Intubation ou trachéotomie", "Corticoïdes oraux", "Rééducation", "Injection de graisse")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-088-05", "088-02", "mecanismes", "Voix", "unique", 7,
    "Timbre de la voix : que lui apportent pharynx et bouche ?",
    ["Résonance"],
    ["Soufflerie : poumons", "Vibrateur : plis vocaux"],
    "Mécanisme",
    "Articulation : langue, lèvres.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 88 Dysphonie", "https://www.orlfrance.org"), saisie=unique("+Résonance", "Vibration", "Pression d’air", "Innervation")))
C(Carte("v71-088-01", "088-08", "etiologies", "Récurrent gauche", "unique", 7,
    "Paralysie laryngée gauche sans chirurgie préalable : quel cancer rechercher en priorité ?",
    ["Cancer bronchique"],
    ["Trajet sous la crosse de l’aorte", "Scanner du cou et du thorax"],
    "Cancer",
    "Le nerf récurrent gauche descend dans le médiastin et contourne la crosse aortique : tumeur pulmonaire ou ganglions peuvent le léser.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 88 Dysphonie", "https://www.orlfrance.org"), saisie=unique("+Cancer bronchique", "Cancer de la langue", "Cancer de la parotide", "Mélanome")))
C(Carte("v71-088-02", "088-06", "etiologies", "Œdème de Reinke", "unique", 6,
    "Voix grave d’une femme et cordes vocales gonflées (œdème de Reinke) : quelle cause ?",
    ["Tabac"],
    ["Bilatéral", "Lésion bénigne"],
    "Cause",
    "L’œdème de Reinke régresse en partie à l’arrêt de l’intoxication. Une laryngoscopie élimine un cancer associé.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 88 Dysphonie", "https://www.orlfrance.org"), saisie=unique("+Tabac", "Alcool", "Reflux biliaire", "Virus de l’herpès")))
C(Carte("v71-088-03", "088-10", "maladies", "Nodules des cordes vocales", "unique", 5,
    "Institutrice enrouée en fin de semaine : quelle lésion des cordes vocales ?",
    ["Nodules"],
    ["Surmenage vocal", "Tiers antérieur, bilatéraux"],
    "Lésion",
    "Les nodules « kissing nodules » naissent du malmenage vocal. L’orthophonie vient avant la chirurgie.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 88 Dysphonie", "https://www.orlfrance.org"), saisie=unique("+Nodules", "Leucoplasie", "Papillomes", "Carcinome")))
C(Carte("v71-088-04", "088-10", "medicaments", "Nodules vocaux", "unique", 5,
    "Nodules des cordes vocales : quel traitement en première intention ?",
    ["Rééducation orthophonique"],
    ["Malmenage vocal", "Repos de la voix"],
    "Traitement",
    "On corrige d’abord le geste vocal. La microchirurgie s’adresse aux nodules qui persistent.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 88 Dysphonie", "https://www.orlfrance.org"), saisie=unique("+Rééducation orthophonique", "Microchirurgie", "Radiothérapie", "Corticoïdes au long cours")))
C(Carte("v71-088-05", "088-08", "complications", "Lobectomie thyroïdienne", "unique", 6,
    "Voix bitonale persistante après thyroïdectomie : quel nerf est lésé ?",
    ["Nerf récurrent"],
    ["Branche du X", "Corde immobile"],
    "Nerf",
    "Le nerf laryngé récurrent longe la face postérieure de la thyroïde. Sa lésion fige la corde en position paramédiane.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 88 Dysphonie", "https://www.orlfrance.org"), saisie=unique("+Nerf récurrent", "Nerf hypoglosse", "Nerf phrénique", "Nerf facial")))
C(Carte("v71-088-06", "088-05", "signes", "Voix perdue, toux sonore", "unique", 7,
    "Aphonie soudaine mais toux bien timbrée : quelle origine ?",
    ["Dysphonie fonctionnelle"],
    ["Cordes mobiles", "Stress"],
    "Origine",
    "Les cordes se rapprochent en toussant : le nerf fonctionne. Orthophonie.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 88 Dysphonie", "https://www.orlfrance.org"), saisie=unique("+Dysphonie fonctionnelle", "Cancer du larynx", "Paralysie récurrentielle", "Laryngite")))
C(Carte("v71-088-07", "088-05", "signes", "La voix d’après l’opération", "unique", 2,
    "Dysphonie récente : quel antécédent chirurgical chercher à l’interrogatoire ?",
    ["Une chirurgie cervicale ou thoracique"],
    ["Nerf récurrent", "Voix bitonale"],
    "Antécédent",
    "La corde vocale est alors paralysée.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 88 Dysphonie", "https://www.orlfrance.org"), saisie=unique("+Une chirurgie cervicale ou thoracique", "Une chirurgie du genou", "Une chirurgie de la cataracte", "Une chirurgie de la main")))
C(Carte("v71-088-08", "088-05", "prises-en-charge", "Trois semaines, un miroir", "unique", 1,
    "Démarche devant une dysphonie : quelle durée impose un examen laryngé ?",
    ["Plus de 3 semaines"],
    ["Fumeur", "Nasofibroscopie"],
    "Durée",
    "Chez le fumeur, on craint un cancer glottique.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 88 Dysphonie", "https://www.orlfrance.org"), saisie=unique("+Plus de 3 semaines", "Plus de 3 mois", "Plus de 6 mois", "Plus de 3 jours")))
C(Carte("v71-088-09", "088-05", "signes", "Toucher le cou", "unique", 2,
    "Dysphonie : quel geste clinique fait partie de l’examen ?",
    ["La palpation cervicale"],
    ["Adénopathies", "Thyroïde"],
    "Geste",
    "L’examen du larynx reste indispensable.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 88 Dysphonie", "https://www.orlfrance.org"), saisie=unique("+La palpation cervicale", "La percussion du thorax", "La palpation des mollets", "Le toucher rectal")))
C(Carte("v71-088-10", "088-13", "prises-en-charge", "Un bout de tissu avant tout", "unique", 7,
    "Leucoplasie laryngée du fumeur : quel geste s’impose ?",
    ["Biopsie"],
    ["Laryngoscopie en suspension", "Dysplasie"],
    "Geste",
    "On retire la lésion entière si elle est petite.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, item 88 Dysphonie", "https://www.orlfrance.org"), saisie=unique("+Biopsie", "Corticoïdes inhalés", "Rééducation vocale", "Antifongique")))
