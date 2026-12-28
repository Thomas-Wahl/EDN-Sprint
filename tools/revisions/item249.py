"""Item 249 · Modifications thérapeutiques du mode de vie (alimentation et activité physique) chez l’adulte et l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEN = ("Collège des enseignants de nutrition · Référentiel, item 249 Modifications thérapeutiques du mode de vie", "https://www.sfnutrition.org")
HAS = ("HAS · Guide de promotion, consultation et prescription médicale d’activité physique et sportive pour la santé (2022)", "https://www.has-sante.fr")

LOT = Lot(items=[249], theme={249: "prevention"}, icone={249: "metabolism"}, etiquette={249: "Mode de vie : alimentation et activité physique"})
C = LOT.cartes.append

C(Carte("mtmv-comportement", "249-01", "signes", "Évaluer le comportement alimentaire", "multi", 2,
    "Éléments de l’évaluation du comportement alimentaire ?",
    ["Rythme et structure des repas"],
    ["Grignotage", "Compulsions"],
    "Comportement",
    "Évaluer le comportement alimentaire : rythme et structure des repas (saut du petit-déjeuner), prises alimentaires extraprandiales (grignotage, compulsions, hyperphagie boulimique, restrictions cognitives), sensations de faim et de satiété, vitesse de prise, contexte (écrans, seul ou en famille), choix des aliments (relevé ou carnet alimentaire sur plusieurs jours, rappel des 24 h), boissons sucrées et alcool, facteurs émotionnels, représentations et motivation, contraintes socio-économiques. Rechercher un trouble des conduites alimentaires.",
    CEN, saisie=multiple("+Rythme des repas", "+Prises extraprandiales", "+Sensations de faim et de satiété", "+Carnet alimentaire", "Dosage de la leptine", "IRM cérébrale")))
C(Carte("mtmv-benefices", "249-02", "prises-en-charge", "Bénéfices de l’activité physique", "multi", 1,
    "Effets bénéfiques de l’activité physique régulière dans les maladies chroniques ?",
    ["Amélioration de l’insulinosensibilité"],
    ["Survie", "Cardiovasculaire"],
    "Bénéfices",
    "L’activité physique régulière réduit la mortalité toutes causes (environ 30 %) et améliore : l’insulinosensibilité et l’équilibre glycémique, la pression artérielle, le profil lipidique (HDL), la capacité cardiorespiratoire, la masse et la force musculaires, la densité osseuse, l’humeur, l’anxiété et le sommeil, la fatigue liée au cancer et le risque de récidive (sein, côlon), la capacité fonctionnelle et l’autonomie (prévention des chutes) ; elle aide au maintien du poids après amaigrissement. À expliquer au patient en termes concrets, en lien avec sa maladie.",
    HAS, saisie=multiple("+Amélioration de l’insulinosensibilité", "+Baisse de la pression artérielle", "+Réduction de la mortalité", "+Amélioration de l’humeur", "Augmentation du LDL-cholestérol", "Baisse de la densité osseuse")))
C(Carte("mtmv-psychosociales", "249-03", "prises-en-charge", "Compétences psychosociales", "truefalse", 3,
    "Vrai ou faux sur le renforcement des compétences psychosociales ?",
    ["Renforcer le sentiment d’efficacité personnelle"],
    ["Confiance en soi", "Émotions"],
    "Auto-efficacité",
    "Renforcer les compétences psychosociales aide au changement durable du mode de vie : sentiment d’efficacité personnelle (fixer des objectifs atteignables, valoriser les réussites), gestion des émotions et du stress (alimentation émotionnelle), capacité à résoudre des problèmes et à anticiper les situations à risque, communication et affirmation de soi (repas sociaux), esprit critique face à la publicité. Méthodes : entretien motivationnel, éducation thérapeutique, thérapies cognitivo-comportementales.",
    CEN, saisie=vrai_faux("V Fixer des objectifs atteignables renforce l’auto-efficacité | Fixer des objectifs ambitieux renforce l’auto-efficacité", "V La gestion des émotions limite les prises alimentaires émotionnelles | La gestion des émotions est sans effet sur l’alimentation", "F Culpabiliser le patient renforce sa motivation | Culpabiliser le patient réduit sa motivation", "F Ces compétences ne s’apprennent pas | Ces compétences s’apprennent")))
C(Carte("mtmv-objectifs", "249-04", "prises-en-charge", "Objectifs éducatifs partagés", "single", 2,
    "Caractéristique d’un objectif éducatif bien défini avec le patient ?",
    ["Concret, réaliste et négocié"],
    ["SMART", "Progressif"],
    "Avec le patient",
    "Les objectifs d’éducation thérapeutique sont déterminés avec le patient à partir du diagnostic éducatif : concrets, précis, mesurables, réalistes, limités en nombre, datés (type SMART), négociés plutôt qu’imposés, progressifs (par exemple remplacer les boissons sucrées par de l’eau, marcher 20 min trois fois par semaine). Ils sont réévalués et ajustés à chaque consultation, en valorisant les progrès.",
    CEN, saisie=unique("+Concret, réaliste et négocié", "Ambitieux et imposé", "Global et sans échéance", "Uniforme")))
C(Carte("mtmv-alimentation", "249-05", "prises-en-charge", "Alimentation adaptée aux maladies chroniques", "match", 2,
    "Associez chaque maladie chronique à la mesure alimentaire prioritaire.",
    ["HTA → réduction du sel"],
    ["Sel", "Glucides"],
    "Adapter",
    "Prescriptions alimentaires : HTA (réduction des apports sodés, moins de 6 g de sel par jour, régime de type DASH riche en fruits, légumes et produits laitiers allégés, limitation de l’alcool) ; diabète de type 2 (répartition des glucides sur la journée, index glycémique bas, limitation des sucres simples et des boissons sucrées, fibres) ; dyslipidémie et prévention cardiovasculaire (alimentation de type méditerranéen, réduction des graisses saturées, acides gras oméga-3) ; maladie rénale chronique (limitation des protéines et du sel, surveillance du potassium) ; obésité (déficit énergétique modéré, sans régime restrictif).",
    CEN, saisie=appariement(("HTA", "Réduction du sel"), ("Diabète de type 2", "Limitation des sucres simples"), ("Prévention cardiovasculaire", "Alimentation méditerranéenne"), ("Maladie rénale chronique", "Limitation des protéines"))))
C(Carte("mtmv-promouvoir", "249-06", "prises-en-charge", "Promouvoir l’activité physique", "truefalse", 1,
    "Vrai ou faux sur les recommandations d’activité physique de l’adulte ?",
    ["150 minutes d’intensité modérée par semaine"],
    ["Sédentarité", "Renforcement musculaire"],
    "150 minutes",
    "Recommandations adulte (OMS 2020, HAS) : au moins 150 à 300 minutes par semaine d’activité d’intensité modérée (ou 75 à 150 minutes d’intensité soutenue), renforcement musculaire au moins 2 jours par semaine, exercices d’équilibre chez le sujet âgé, et réduction du temps sédentaire (interrompre la position assise toutes les heures). Enfant et adolescent : au moins 60 minutes par jour d’activité modérée à soutenue. Toute augmentation de l’activité est bénéfique, même en deçà des seuils.",
    HAS, saisie=vrai_faux("V L’adulte doit viser au moins 150 minutes modérées par semaine | L’adulte doit viser au moins 30 minutes modérées par semaine", "V L’enfant doit viser 60 minutes par jour | L’enfant doit viser 60 minutes par semaine", "F Le renforcement musculaire est déconseillé après 65 ans | Le renforcement musculaire est conseillé après 65 ans", "F Seule une activité au-delà des seuils est bénéfique | Toute activité, même sous les seuils, est bénéfique")))
C(Carte("mtmv-apa", "249-07", "prises-en-charge", "Orienter vers une activité physique adaptée", "truefalse", 2,
    "Vrai ou faux sur l’activité physique adaptée (APA) ?",
    ["Prescriptible par tout médecin"],
    ["Ordonnance", "Maisons sport-santé"],
    "Prescription",
    "Depuis 2016 (loi de modernisation du système de santé), tout médecin peut prescrire une activité physique adaptée aux patients en affection de longue durée, étendue aux maladies chroniques et facteurs de risque (obésité, HTA). La prescription précise le type d’activité, l’intensité, la fréquence et la durée, sur un formulaire dédié, après une consultation d’évaluation (risque cardiovasculaire, épreuve d’effort selon le niveau de risque). Orientation selon les limitations fonctionnelles vers un enseignant en APA, un kinésithérapeute ou une association sport-santé ; maisons sport-santé. Non remboursée par l’assurance maladie obligatoire.",
    HAS, saisie=vrai_faux("V Tout médecin peut prescrire une APA | Seul un spécialiste peut prescrire une APA", "V Les maisons sport-santé orientent les patients | Les maisons sport-santé sont réservées aux sportifs", "F L’APA est remboursée par l’assurance maladie obligatoire | L’APA n’est pas remboursée par l’assurance maladie obligatoire", "F Elle est réservée au cardiologue")))

# --- variantes 2026-12 ---
C(Carte("mtmv-w-ap", "249-02", "prises-en-charge", "Activité physique et maladies chroniques", "single", 6,
    "Diabète de type 2 : effet métabolique de l’activité physique régulière ?",
    ["Meilleure sensibilité à l’insuline"],
    ["Muscle", "HbA1c", "Glucose"],
    "Insulinorésistance",
    "Activité physique : baisse de l’HbA1c (meilleure sensibilité à l’insuline), de la pression artérielle, du risque cardiovasculaire, de la dépression ; bénéfice dans le cancer, la BPCO, l’arthrose.",
    HAS, saisie=unique("+Meilleure sensibilité à l’insuline", "Hausse de l’HbA1c", "Baisse du HDL", "Néoglucogenèse accrue")))
C(Carte("mtmv-w-alim", "249-01", "signes", "Évaluer le comportement alimentaire", "single", 6,
    "Outil simple pour évaluer le comportement alimentaire en consultation ?",
    ["Carnet de repas sur quelques jours"],
    ["Plusieurs jours", "Horaires", "Grignotage"],
    "Recueil écrit",
    "Évaluer le comportement alimentaire : journal alimentaire sur plusieurs jours (prises, horaires, contexte), rythme des repas, grignotage, compulsions, restriction cognitive, sensations de faim et satiété.",
    CEN, saisie=unique("+Carnet de repas sur quelques jours", "Impédancemétrie", "Questionnaire de fréquence sur un an", "Calorimétrie")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("mtmv-h-ap1", "249-02", "methodologie", "Activité physique et cancer", "truefalse", 5,
    "Activité physique dans les maladies chroniques : vrai ou faux ?",
    ["Elle réduit la fatigue liée au cancer"],
    ["Insulinosensibilité", "Poids"],
    "Bénéfices",
    "L’activité physique régulière améliore l’insulinosensibilité, la pression artérielle, le profil lipidique, la capacité cardiorespiratoire, l’humeur ; elle aide au maintien du poids après amaigrissement et réduit la fatigue liée au cancer.",
    HAS, saisie=vrai_faux("V Elle aide au maintien du poids après amaigrissement | Elle n’a pas d’effet sur le maintien du poids",
                          "V Elle diminue la fatigue liée au cancer | Elle aggrave la fatigue liée au cancer",
                          "F Elle est déconseillée dans l’insuffisance cardiaque stable | Elle est recommandée dans l’insuffisance cardiaque stable")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("mtmv-g-com1", "249-01", "methodologie", "Comportement alimentaire : grignotage", "truefalse", 5,
    "Évaluation du comportement alimentaire : vrai ou faux ?",
    ["Rechercher un trouble des conduites alimentaires"],
    ["Journal", "Rythme"],
    "Évaluation",
    "Évaluer rythme et structure des repas (saut du petit-déjeuner), grignotages, prises alimentaires nocturnes, quantités, boissons sucrées, contexte émotionnel ; outil : journal alimentaire ; rechercher un trouble des conduites alimentaires (hyperphagie boulimique).",
    HAS, saisie=vrai_faux("V Le journal alimentaire aide l’évaluation | Le journal alimentaire est inutile",
                          "V Les boissons sucrées sont à quantifier | Les boissons ne comptent pas dans l’évaluation",
                          "F Le contexte émotionnel est hors sujet | Le contexte émotionnel fait partie de l’évaluation")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("mtmv-t-etp1", "249-04", "prises-en-charge", "Objectifs d’éducation thérapeutique", "truefalse", 3,
    "Objectifs d’ETP : vrai ou faux ?",
    ["Évaluer"],
    ["Diagnostic éducatif", "Négociés"],
    "Éducation",
    "Les objectifs d’éducation thérapeutique sont déterminés avec le patient à partir du diagnostic éducatif ; concrets et mesurables (par exemple remplacer les boissons sucrées par de l’eau, marcher 20 min trois fois par semaine), négociés plutôt qu’imposés, limités en nombre et ajustés à chaque consultation.",
    HAS, saisie=vrai_faux("V Négociés avec le patient | Imposés par le médecin", "V Limités en nombre | Le plus nombreux possible", "V Concrets et mesurables | Généraux et vagues")))
C(Carte("mtmv-t-etp2", "249-04", "prises-en-charge", "Objectif éducatif concret", "single", 3,
    "Objectif d’ETP le mieux formulé ?",
    ["Marcher 20 min 3 fois par semaine"],
    ["Mesurable", "Concret"],
    "Éducation",
    "Un objectif éducatif est concret, mesurable, réaliste et négocié : « marcher 20 min trois fois par semaine » plutôt que « faire du sport ».",
    HAS, saisie=unique("+Marcher 20 min 3 fois par semaine", "Faire plus de sport", "Manger mieux", "Perdre du poids rapidement et durablement")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("mtmv-o-reg1", "249-05", "prises-en-charge", "Alimentation et maladies chroniques", "match", 4,
    "Maladie chronique et conseil alimentaire : appariez.",
    ["Appariement"],
    ["Assiette", "Prévention"],
    "Conseils",
    "HTA : régime de type DASH riche en fruits, légumes et produits laitiers allégés, réduction des apports sodés. Diabète : répartition des glucides sur la journée, index glycémique bas. Dyslipidémie et prévention cardiovasculaire : réduction des graisses saturées, acides gras oméga-3.",
    HAS, saisie=appariement(("HTA", "Régime DASH"), ("Diabète de type 2", "Glucides répartis sur la journée"), ("Hypercholestérolémie", "Moins de graisses saturées"), ("Insuffisance cardiaque", "Apports sodés réduits"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("mtmv-i-cps1", "249-03", "prises-en-charge", "Compétences psychosociales", "multiple", 4,
    "Compétences psychosociales à renforcer ?",
    ["Capacité à résoudre des problèmes", "Esprit critique face à la publicité", "Anticipation des situations à risque", "Gestion du stress"],
    ["Changement durable", "Mode de vie"],
    "Compétences",
    "Renforcer les compétences psychosociales aide au changement durable du mode de vie : capacité à résoudre des problèmes et à prendre des décisions, esprit critique face à la publicité, gestion du stress et des émotions, affirmation de soi, anticipation des situations à risque. Moyens : entretien motivationnel, valoriser les réussites, thérapies cognitivo-comportementales.",
    HAS, saisie=multiple("+Capacité à résoudre des problèmes", "+Esprit critique face à la publicité", "+Anticipation des situations à risque", "+Gestion du stress", "Capacité à mémoriser des listes", "Évitement des émotions")))
C(Carte("mtmv-i-cps2", "249-03", "prises-en-charge", "Renforcer les compétences : moyens", "multiple", 4,
    "Renforcer les compétences psychosociales : moyens ?",
    ["Valoriser les réussites", "Thérapies cognitivo-comportementales", "Entretien motivationnel", "Ateliers d’éducation"],
    ["Autonomie", "Patient"],
    "Moyens",
    "Moyens : entretien motivationnel, valorisation des réussites, fixation d’objectifs réalistes, ateliers d’éducation à la santé ou thérapeutique, thérapies cognitivo-comportementales.",
    HAS, saisie=multiple("+Valoriser les réussites", "+Thérapies cognitivo-comportementales", "+Entretien motivationnel", "+Ateliers d’éducation", "Culpabilisation des écarts", "Injonctions répétées")))
C(Carte("mtmv-i-apa1", "249-07", "prises-en-charge", "Prescription d’APA", "multiple", 4,
    "Activité physique adaptée sur prescription : règles ?",
    ["Prévue par la loi depuis 2016", "Étendue aux maladies chroniques", "Consultation d’évaluation préalable", "Orientation selon les limitations fonctionnelles"],
    ["Enseignant", "Épreuve d’effort"],
    "APA",
    "Depuis 2016 (loi de modernisation du système de santé), le médecin peut prescrire une activité physique adaptée aux patients en ALD, étendue aux maladies chroniques et facteurs de risque ; après une consultation d’évaluation (épreuve d’effort selon le niveau de risque), orientation selon les limitations fonctionnelles vers un enseignant en APA, un kinésithérapeute ou un éducateur sportif formé.",
    HAS, saisie=multiple("+Prévue par la loi depuis 2016", "+Étendue aux maladies chroniques", "+Consultation d’évaluation préalable", "+Orientation selon les limitations fonctionnelles", "Réservée aux sportifs licenciés", "Épreuve d’effort imposée à chaque patient")))
C(Carte("mtmv-i-apa2", "249-07", "prises-en-charge", "APA : intervenant", "unique", 4,
    "Limitations fonctionnelles modérées : intervenant en APA ?",
    ["Enseignant en APA"],
    ["Prescription", "Sport-santé"],
    "Orientation",
    "L’orientation dépend des limitations fonctionnelles : sévères, kinésithérapeute ou ergothérapeute ; modérées, enseignant en activité physique adaptée ; minimes, éducateur sportif formé.",
    HAS, saisie=unique("+Enseignant en APA", "Ergothérapeute", "Diététicien", "Infirmier")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("mtmv-a-pro1", "249-06", "prises-en-charge", "Promouvoir l’activité physique", "truefalse", 2,
    "Sédentarité et activité physique de l’adulte : vrai ou faux ?",
    ["Évaluer"],
    ["Adulte", "Assis"],
    "Recommandations",
    "OMS 2020 : adulte 150 à 300 minutes d’activité d’intensité modérée par semaine, renforcement musculaire 2 jours par semaine, exercices d’équilibre chez le sujet âgé, réduction du temps sédentaire (interrompre la position assise toutes les heures). Enfant et adolescent : 60 minutes par jour.",
    HAS, saisie=vrai_faux("V Adolescent : 60 minutes par jour | Adolescent : 60 minutes par semaine", "V Équilibre travaillé chez le sujet âgé | Équilibre déconseillé chez le sujet âgé", "V Interrompre l’assise toutes les heures | Rester assis sans pause recommandé")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("mtmv-u2-ap1", "249-02", "prises-en-charge", "Effets de l’activité physique", "multiple", 2,
    "Effets positifs de l’activité physique dans les maladies chroniques ?",
    ["Meilleur équilibre glycémique", "Amélioration du profil lipidique", "Augmentation de la capacité cardiorespiratoire", "Gain de densité osseuse"],
    ["Sport", "Prescription"],
    "Bénéfices",
    "Activité physique : améliore l’équilibre glycémique, le profil lipidique, la pression artérielle, la capacité cardiorespiratoire, la force musculaire, la densité osseuse, l’humeur et la qualité de vie, réduit la mortalité. À expliquer au patient en termes concrets ; prescriptible (sport sur ordonnance).",
    HAS, saisie=multiple("+Meilleur équilibre glycémique", "+Amélioration du profil lipidique", "+Augmentation de la capacité cardiorespiratoire", "+Gain de densité osseuse", "Hausse de la pression artérielle de repos", "Baisse du HDL-cholestérol")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("mtmv-d3-ap1", "249-02", "prises-en-charge", "Activité physique : effets", "multiple", 1,
    "Activité physique régulière : effets dans les maladies chroniques ?",
    ["Baisse de la pression artérielle", "Hausse du HDL-cholestérol", "Moins de fatigue liée au cancer"],
    ["Sport", "Santé"],
    "Effets",
    "Effets positifs de l’activité physique dans les maladies chroniques : amélioration de l’insulinosensibilité et de l’équilibre glycémique, baisse de la pression artérielle, amélioration du profil lipidique (HDL), réduction de la fatigue liée au cancer et de certaines récidives, amélioration de la capacité aérobie, de la masse musculaire, de l’humeur et de la qualité de vie, prévention de la sarcopénie et des chutes.",
    HAS, saisie=multiple("+Baisse de la pression artérielle", "+Hausse du HDL-cholestérol", "+Moins de fatigue liée au cancer", "Hausse de la fréquence cardiaque de repos", "Hausse du LDL-cholestérol")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("mtmv-e3-ali1", "249-05", "prises-en-charge", "Insuffisance rénale chronique : alimentation", "multiple", 2,
    "Maladie rénale chronique : conseils alimentaires ?",
    ["Apports protidiques modérés", "Sel limité", "Surveillance du potassium"],
    ["Rein", "Régime"],
    "Conseils",
    "Alimentation adaptée aux maladies chroniques : HTA (sel < 6 g/j, régime DASH), diabète (glucides complexes répartis, limitation des sucres rapides), dyslipidémie (graisses saturées réduites), maladie rénale chronique (sel limité, apports protidiques modérés ≈ 0,8 g/kg/j, potassium et phosphore surveillés), insuffisance cardiaque (sel limité), goutte (alcool, fructose).",
    HAS, saisie=multiple("+Apports protidiques modérés", "+Sel limité", "+Surveillance du potassium", "Régime hyperprotidique à 2 g/kg/j", "Sel à volonté")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("mtmv-i3-ap1", "249-02", "prises-en-charge", "Activité physique et maladie chronique", "multiple", 2,
    "Activité physique dans les maladies chroniques : bénéfices ?",
    ["Meilleure sensibilité à l’insuline", "Prévention des chutes", "Baisse du risque de récidive"],
    ["Sport", "Santé"],
    "Bénéfices",
    "Effets positifs de l’activité physique dans les maladies chroniques : meilleure sensibilité à l’insuline (améliore l’équilibre glycémique), baisse de la PA, gain de capacité aérobie et de force musculaire, prévention des chutes, baisse du risque de récidive (cancer, coronaropathie), effet sur l’humeur ; à expliquer au patient en termes concrets en lien avec sa maladie.",
    HAS, saisie=multiple("+Meilleure sensibilité à l’insuline", "+Prévention des chutes", "+Baisse du risque de récidive", "Hausse du LDL-cholestérol", "Baisse de la densité osseuse")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("mtmv-k3-ali1", "249-05", "prises-en-charge", "Alimentation et maladies chroniques", "match", 2,
    "Associer chaque maladie chronique à son conseil alimentaire",
    ["Appariement"],
    ["Nutrition", "Chronique"],
    "Alimentation",
    "HTA : moins de 6 g de sel par jour, régime de type DASH riche en fruits, légumes et produits laitiers allégés ; diabète de type 2 : index glycémique bas, éviter les boissons sucrées, déficit énergétique modéré si surpoids ; maladie rénale chronique : apports protidiques modérés ≈ 0,8 g/kg/j ; maladie coronaire : acides gras oméga-3, régime méditerranéen.",
    HAS, saisie=appariement(("HTA", "Moins de 6 g de sel par jour"), ("Diabète de type 2", "Index glycémique bas"), ("Maladie rénale chronique", "Protéines ≈ 0,8 g/kg/j"), ("Maladie coronaire", "Régime méditerranéen"))))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-249-01", "249-01", "scores", "Nutrition", "unique", 4,
    "Enquête alimentaire : rappel des repas de quelle période, au minimum ?",
    ["Les 24 dernières heures"],
    ["Interrogatoire", "Diététicien"],
    "Nutrition",
    "Le rappel des 24 heures, ou un relevé sur 3 à 7 jours, évalue les apports.",
    ("Collège des enseignants de nutrition · Référentiel, item 249 Modifications thérapeutiques du mode de vie", "https://www.sfnutrition.org"), saisie=unique("+Les 24 dernières heures", "Le dernier petit déjeuner", "Les six derniers mois", "La dernière année")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-249-02", "249-01", "sante-publique", "Alimentation", "unique", 4,
    "Alimentation équilibrée : quelle part de l’énergie doit venir des glucides ?",
    ["≈ 50 %"],
    ["Lipides 35-40 %", "Protéines 10-20 %"],
    "Nutrition",
    "Sucres simples limités à 100 g par jour hors lactose.",
    ("Collège des enseignants de nutrition · Référentiel, item 249 Modifications thérapeutiques du mode de vie", "https://www.sfnutrition.org"), saisie=unique("+≈ 50 %", "≈ 5 %", "≈ 15 %", "≈ 85 %")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-249-03", "249-01", "methodologie", "Alimentation", "unique", 6,
    "Que mesure l’échelle de faim avant et après le repas ?",
    ["Sensations alimentaires"],
    ["Satiété, rassasiement", "Envie contre besoin"],
    "Évaluation",
    "Aide à repérer la restriction cognitive.",
    ("Collège des enseignants de nutrition · Référentiel, item 249 Modifications thérapeutiques du mode de vie", "https://www.sfnutrition.org"), saisie=unique("+Sensations alimentaires", "Teneur en calories", "Masse grasse", "Qualité du sommeil")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-249-04", "249-01", "sante-publique", "Nutrition", "unique", 7,
    "Fruits et légumes : quelle quantité quotidienne recommandée ?",
    ["5 portions"],
    ["80 à 100 g chacune", "Frais, surgelés ou en conserve"],
    "Seuil",
    "Programme national nutrition santé.",
    ("Collège des enseignants de nutrition · Référentiel, item 249 Modifications thérapeutiques du mode de vie", "https://www.sfnutrition.org"), saisie=unique("+5 portions", "1 portion", "2 portions", "12 portions")))
C(Carte("v70-249-05", "249-02", "sante-publique", "Nutrition", "unique", 7,
    "Sédentarité : tous les combien se lever quand on travaille assis ?",
    ["30 à 60 minutes"],
    ["Quelques pas suffisent", "Indépendant du sport pratiqué"],
    "Délai",
    "Sédentarité et inactivité : deux risques.",
    ("HAS · Guide de promotion, consultation et prescription médicale d’activité physique et sportive pour la santé (2022)", "https://www.has-sante.fr"), saisie=unique("+30 à 60 minutes", "5 minutes", "Une fois par jour", "6 heures")))
C(Carte("v71-249-01", "249-01", "scores", "« Racontez-moi hier »", "unique", 1,
    "Interrogatoire nutritionnel en cinq minutes : quelle période passer en revue ?",
    ["Les 24 dernières heures"],
    ["Portions en photos", "Semaine et week-end"],
    "Période",
    "Un carnet de trois à sept jours est plus précis.",
    ("Collège des enseignants de nutrition · Référentiel, item 249 Modifications thérapeutiques du mode de vie", "https://www.sfnutrition.org"), saisie=unique("+Les 24 dernières heures", "Les 6 derniers mois", "Les 3 dernières années", "L’enfance")))
C(Carte("v71-249-02", "249-01", "seuils", "La moitié de l’assiette énergétique", "unique", 2,
    "Répartition calorique du PNNS : quelle place pour les sucres lents et rapides ?",
    ["≈ 50 %"],
    ["Lipides 35 à 40 %", "Protéines 10 à 20 %"],
    "Part",
    "Le reste vient des lipides et des protéines.",
    ("Collège des enseignants de nutrition · Référentiel, item 249 Modifications thérapeutiques du mode de vie", "https://www.sfnutrition.org"), saisie=unique("+≈ 50 %", "≈ 10 %", "≈ 85 %", "≈ 25 %")))
C(Carte("v71-249-03", "249-01", "seuils", "Le slogan de la télévision", "unique", 1,
    "Quel nombre quotidien de végétaux frais le PNNS conseille-t-il ?",
    ["5 portions"],
    ["400 g environ", "Frais, surgelés ou en conserve"],
    "Repère",
    "Une portion pèse 80 à 100 g.",
    ("Collège des enseignants de nutrition · Référentiel, item 249 Modifications thérapeutiques du mode de vie", "https://www.sfnutrition.org"), saisie=unique("+5 portions", "2 portions", "12 portions", "1 portion")))
C(Carte("v71-249-04", "249-02", "prises-en-charge", "Se lever souvent", "unique", 1,
    "Travail de bureau : à quel rythme interrompre la position assise ?",
    ["30 à 60 minutes"],
    ["Quelques pas suffisent", "Distinct du sport"],
    "Rythme",
    "Le sport du soir n’efface pas une journée assise.",
    ("HAS · Guide de promotion, consultation et prescription médicale d’activité physique et sportive pour la santé (2022)", "https://www.has-sante.fr"), saisie=unique("+30 à 60 minutes", "2 à 3 heures", "4 à 5 heures", "Une fois par jour")))
C(Carte("v71-249-05", "249-05", "prises-en-charge", "Moins de viande", "unique", 2,
    "Néphropathie chronique avant la dialyse : quel conseil alimentaire concerne la viande ?",
    ["Des apports protidiques modérés"],
    ["0,8 g/kg/j", "Pas de dénutrition"],
    "Conseil",
    "En dialyse, les besoins remontent au contraire.",
    ("HAS · Guide de promotion, consultation et prescription médicale d’activité physique et sportive pour la santé (2022)", "https://www.has-sante.fr"), saisie=unique("+Des apports protidiques modérés", "Des apports protidiques doublés", "Un régime sans aucune protéine", "Des apports limités au soir")))
C(Carte("v71-249-06", "249-05", "prises-en-charge", "Le régime qui baisse la tension", "unique", 2,
    "Quel modèle alimentaire porte le nom d’un essai sur l’hypertension ?",
    ["Le régime DASH"],
    ["Fruits, légumes", "Laitages maigres"],
    "Modèle",
    "Il est proche du modèle méditerranéen, avec moins de sel.",
    ("HAS · Guide de promotion, consultation et prescription médicale d’activité physique et sportive pour la santé (2022)", "https://www.has-sante.fr"), saisie=unique("+Le régime DASH", "Le régime cétogène", "Le régime paléolithique", "Le régime dissocié")))
C(Carte("v71-249-07", "249-05", "prises-en-charge", "Pas tout d’un coup", "unique", 2,
    "Diabète de type 2 : comment placer les féculents ?",
    ["Glucides répartis sur la journée"],
    ["Index bas", "Fibres"],
    "Conseil",
    "On choisit des aliments à index glycémique bas.",
    ("HAS · Guide de promotion, consultation et prescription médicale d’activité physique et sportive pour la santé (2022)", "https://www.has-sante.fr"), saisie=unique("+Glucides répartis sur la journée", "Glucides réservés au dîner", "Glucides supprimés", "Glucides pris entre les repas")))
C(Carte("v71-249-08", "249-05", "prises-en-charge", "Lentilles plutôt que riz blanc", "unique", 2,
    "Diabète de type 2 : quel conseil alimentaire guide le choix du féculent ?",
    ["Un index glycémique bas"],
    ["Légumes secs", "Pain complet"],
    "Critère",
    "Les fibres ralentissent l’absorption.",
    ("HAS · Guide de promotion, consultation et prescription médicale d’activité physique et sportive pour la santé (2022)", "https://www.has-sante.fr"), saisie=unique("+Un index glycémique bas", "Un indice de masse élevé", "Une cuisson prolongée", "Un prix modéré")))
C(Carte("v71-249-09", "249-05", "prises-en-charge", "Moins de sodas", "unique", 1,
    "Diabète de type 2 : quelle mesure alimentaire est prioritaire ?",
    ["La limitation des sucres simples"],
    ["Boissons sucrées", "Pâtisseries"],
    "Mesure",
    "On répartit aussi les féculents sur la journée.",
    ("HAS · Guide de promotion, consultation et prescription médicale d’activité physique et sportive pour la santé (2022)", "https://www.has-sante.fr"), saisie=unique("+La limitation des sucres simples", "La limitation des légumes verts", "La suppression des œufs", "La limitation des fibres")))
C(Carte("v71-249-10", "249-05", "prises-en-charge", "Huile d’olive et poisson", "unique", 2,
    "Maladie coronaire : quel conseil alimentaire réduit les récidives ?",
    ["Le régime méditerranéen"],
    ["Noix", "Légumineuses"],
    "Conseil",
    "L’étude de Lyon et PREDIMED l’ont montré.",
    ("HAS · Guide de promotion, consultation et prescription médicale d’activité physique et sportive pour la santé (2022)", "https://www.has-sante.fr"), saisie=unique("+Le régime méditerranéen", "Le régime cétogène", "Le régime hyposodé strict à vie", "Le régime sans gluten")))
C(Carte("v71-249-11", "249-06", "prises-en-charge", "Huit heures au bureau", "unique", 4,
    "Journée passée assis : quelle habitude limite la sédentarité ?",
    ["Interrompre l’assise toutes les heures"],
    ["Quelques minutes de marche", "Actifs aussi concernés"],
    "Habitude",
    "On peut être actif et sédentaire à la fois.",
    ("HAS · Guide de promotion, consultation et prescription médicale d’activité physique et sportive pour la santé (2022)", "https://www.has-sante.fr"), saisie=unique("+Interrompre l’assise toutes les heures", "Courir une heure le dimanche", "Dormir dix heures", "Porter un podomètre")))
