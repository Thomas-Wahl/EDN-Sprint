"""Item 328 · Thérapeutiques non médicamenteuses et dispositifs médicaux."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

COFEMER = ("COFEMER · Référentiel de médecine physique et de réadaptation, item 328", "https://www.cofemer.fr")
HAS = ("HAS · Développement de la prescription de thérapeutiques non médicamenteuses validées (2011) ; règlement (UE) 2017/745 sur les dispositifs médicaux", "https://www.has-sante.fr")

LOT = Lot(items=[328], theme={328: "prevention"}, icone={328: "cane"}, etiquette={328: "Thérapeutiques non médicamenteuses"})
C = LOT.cartes.append

C(Carte("tnmd-evaluation", "328-01", "methodologie", "Évaluation des thérapeutiques non médicamenteuses", "multi", 3,
    "Difficultés d’évaluation des thérapeutiques non médicamenteuses ?",
    ["Aveugle souvent impossible"],
    ["Savoir-faire du thérapeute", "Plusieurs composantes"],
    "Essai pragmatique",
    "Les thérapeutiques non médicamenteuses (rééducation, activité physique, psychothérapie, éducation thérapeutique, règles hygiéno-diététiques, dispositifs) s’évaluent par essais contrôlés randomisés comme les médicaments, mais avec des difficultés propres : double aveugle souvent impossible (évaluateur en aveugle à privilégier), placebo difficile à construire, effet opérateur et effet centre (randomisation en grappes, standardisation), interventions complexes à plusieurs composantes, adhésion variable. Recommandations de rapport : CONSORT extension non pharmacologique. Essais pragmatiques pour l’efficacité en vie réelle.",
    HAS, saisie=multiple("+Double aveugle souvent impossible", "+Effet opérateur", "+Interventions complexes", "Randomisation interdite", "Évaluation impossible")))
C(Carte("tnmd-dm", "328-02", "medicaments", "Définition d’un dispositif médical", "single", 2,
    "Ce qui distingue un dispositif médical d’un médicament ?",
    ["Action principale non pharmacologique"],
    ["Marquage CE", "Finalité médicale"],
    "Mode d’action",
    "Dispositif médical : instrument, appareil, équipement, logiciel, implant, réactif ou matière destiné par le fabricant à être utilisé chez l’homme à des fins médicales (diagnostic, prévention, surveillance, traitement, compensation d’un handicap), dont l’action principale n’est obtenue ni par des moyens pharmacologiques ou immunologiques ni par métabolisme. Mise sur le marché après marquage CE (organisme notifié selon la classe de risque I, IIa, IIb, III), pas d’AMM. Exemples : pansements, sondes, prothèses, pacemakers, lecteurs de glycémie, logiciels d’aide au diagnostic.",
    HAS, saisie=unique("+Action non pharmacologique", "Nécessite une AMM", "Dispositif implantable", "À usage diagnostique")))
C(Carte("tnmd-remboursement", "328-03", "sante-publique", "Remboursement des dispositifs médicaux", "multi", 3,
    "Aspects réglementaires du remboursement des dispositifs médicaux ?",
    ["Inscription à la LPPR"],
    ["Commission de la HAS", "Marquage CE"],
    "Liste",
    "Marquage CE : condition de mise sur le marché (sécurité et performance), pas de remboursement automatique. Remboursement : inscription sur la liste des produits et prestations remboursables (LPPR) après avis de la CNEDiMTS (commission de la HAS : service attendu, amélioration du service attendu), prix ou tarif fixé par le CEPS. Matériovigilance assurée par l’ANSM. Les séances de kinésithérapie, d’orthophonie ou de psychologie (dispositif « Mon soutien psy ») relèvent de la nomenclature des actes, sur prescription.",
    HAS, saisie=multiple("+Inscription à la LPPR", "+Avis de la CNEDiMTS", "+Matériovigilance par l’ANSM", "AMM délivrée par l’EMA", "Remboursement dès le marquage CE")))
C(Carte("tnmd-appareillage", "328-04", "prises-en-charge", "Petit et grand appareillage", "sort", 3,
    "Classez chaque dispositif : petit ou grand appareillage ?",
    ["Grand : prothèse de membre"],
    ["Orthèse de série", "Fabrication individuelle"],
    "Sur mesure",
    "Petit appareillage : dispositifs de série ou adaptés, prescrits par tout médecin (orthèses de série, ceintures lombaires, colliers cervicaux, bas de compression, semelles orthopédiques, orthèses plantaires). Grand appareillage : dispositifs sur mesure, conçus et réalisés par un orthoprothésiste ou podo-orthésiste (prothèses de membre, orthèses sur mesure du tronc ou des membres, chaussures orthopédiques sur mesure, fauteuils roulants électriques), prescription souvent réservée aux spécialistes (MPR notamment) pour la première mise.",
    COFEMER, saisie=tri("Petit appareillage", "Grand appareillage", a=["Collier cervical de série", "Bas de compression", "Semelles orthopédiques"], b=["Prothèse de membre inférieur", "Corset sur mesure", "Chaussures orthopédiques sur mesure"])))
C(Carte("tnmd-orthese-def", "328-05", "prises-en-charge", "Généralités sur les orthèses", "single", 2,
    "Définition d’une orthèse ?",
    ["Appareil externe suppléant une fonction"],
    ["Contact cutané", "Membre présent"],
    "Supplée",
    "Orthèse : dispositif externe appliqué sur un segment du corps existant pour le stabiliser, l’immobiliser, le corriger, le soulager ou suppléer une fonction déficiente (attelle, corset, releveur). Objectifs : antalgie, protection, prévention ou correction d’une déformation, compensation fonctionnelle. Elle se distingue de la prothèse, qui remplace un segment absent. Statique (immobilisation, posture) ou dynamique (mouvement assisté). Surveillance : points d’appui cutanés, tolérance, observance.",
    COFEMER, saisie=unique("+Appareil externe suppléant une fonction", "Dispositif remplaçant un membre amputé", "Implant chirurgical articulaire", "Aide technique au déplacement")))
C(Carte("tnmd-ortheses", "328-06", "prises-en-charge", "Principales orthèses", "match", 3,
    "Associez chaque orthèse à son indication.",
    ["Releveur de pied → steppage"],
    ["Attelle de repos", "Corset"],
    "Indication",
    "Exemples : releveur (orthèse anti-équin) dans le steppage par paralysie des releveurs (atteinte du nerf fibulaire commun) ; attelle de repos de poignet nocturne dans le syndrome du canal carpien ou la polyarthrite ; corset dans la scoliose évolutive de l’enfant ; collier cervical après traumatisme ; genouillère articulée après entorse ; orthèse plantaire dans les troubles statiques du pied ; contention veineuse.",
    COFEMER, saisie=appariement(("Releveur de pied", "Steppage"), ("Attelle nocturne de poignet", "Canal carpien"), ("Corset", "Scoliose évolutive de l’enfant"), ("Orthèse plantaire", "Pied plat symptomatique"))))
C(Carte("tnmd-prescription", "328-07", "prises-en-charge", "Prescription d’une orthèse", "multi", 3,
    "Éléments d’une prescription d’orthèse ?",
    ["Type et segment concerné"],
    ["Fabrication", "Modalités d’utilisation"],
    "Ordonnance précise",
    "Prescription sur ordonnance séparée : type d’orthèse et segment, côté, de série ou sur mesure, objectif (immobilisation, correction), position du segment, durée et horaires de port (jour, nuit), matériau si utile ; mention du code LPPR par le fournisseur. Petit appareillage par tout médecin ; grand appareillage par certains spécialistes pour la première mise. Contrôle de la conformité et de la tolérance (rougeurs, compression nerveuse) après livraison, réévaluation régulière.",
    COFEMER, saisie=multiple("+Type et segment concerné", "+Série ou sur mesure", "+Durée et horaires de port", "Avis de la MDPH", "Prescription orale suffisante")))
C(Carte("tnmd-prothese", "328-08", "prises-en-charge", "Généralités sur les prothèses", "multi", 2,
    "Généralités sur les prothèses de membre ?",
    ["Remplace un segment absent"],
    ["Interface", "Appareillage"],
    "Amputation",
    "Prothèse externe : remplace un segment de membre absent (amputation, agénésie). Composants : emboîture (interface avec le moignon, sur mesure), effecteurs (genou, pied, main), système de suspension. Conditions : moignon cicatrisé, stable, indolore ; appareillage précoce par l’orthoprothésiste dans un parcours de MPR ; rééducation à la marche. Surveillance : état cutané du moignon, douleurs (fantôme, névrome), variations de volume nécessitant d’adapter l’emboîture. Les prothèses internes (articulaires, implants) relèvent de la chirurgie.",
    COFEMER, saisie=multiple("+Remplace un segment absent", "+Emboîture sur mesure", "+Rééducation à la marche associée", "Appliquée sur un membre présent", "Pas de surveillance cutanée")))
C(Carte("tnmd-chaussage", "328-09", "prises-en-charge", "Chaussage orthopédique", "multi", 3,
    "Indications du chaussage orthopédique ?",
    ["Pied diabétique à risque"],
    ["Pied atypique", "Sur mesure ou de série"],
    "Protéger le pied",
    "Chaussage orthopédique : chaussures thérapeutiques de série (à usage temporaire, CHUT, après chirurgie ou ulcère ; ou à usage prolongé, CHTP) ou chaussures orthopédiques sur mesure (grand appareillage, podo-orthésiste) quand le pied ne peut se chausser dans le commerce : pied diabétique à risque de grade 2-3, déformations importantes (polyarthrite, séquelles neurologiques), inégalité de longueur, troubles trophiques. Objectifs : protéger, décharger les zones d’hyperappui, compenser.",
    COFEMER, saisie=multiple("+Pied diabétique à risque élevé", "+Déformations rhumatismales majeures", "+Inégalité de longueur des membres", "Entorse de cheville bénigne", "Pied normal du sportif")))
C(Carte("tnmd-aides", "328-10", "prises-en-charge", "Aides techniques", "match", 2,
    "Associez chaque aide technique à son objectif.",
    ["Canne → soulager et stabiliser la marche"],
    ["Déambulateur", "Barre d’appui"],
    "Compensation",
    "Aides techniques : tout produit compensant une limitation d’activité pour l’autonomie et la sécurité, aux déplacements (cannes simples ou anglaises, déambulateur, fauteuil roulant), à l’habillage et à la toilette (enfile-bas, barres d’appui, siège de douche, rehausse-WC), au repas (couverts adaptés), à la communication, aux transferts (lève-personne), à la prévention d’escarre (matelas, coussins). Évaluation par un ergothérapeute ; financement partiel LPPR, PCH ou APA.",
    COFEMER, saisie=appariement(("Canne simple", "Soulager un membre inférieur"), ("Déambulateur", "Élargir le polygone de sustentation"), ("Barre d’appui", "Sécuriser les transferts"), ("Lève-personne", "Transfert d’une personne non autonome"))))
C(Carte("tnmd-fauteuil", "328-11", "prises-en-charge", "Prescription d’un fauteuil roulant", "multi", 3,
    "Modalités de prescription d’un fauteuil roulant ?",
    ["Location ou achat précisé"],
    ["Type", "Essai préalable"],
    "Adaptation",
    "Fauteuil roulant : manuel (prescription par tout médecin, location pour un usage temporaire ou achat pour un usage durable) ou électrique (prescription réservée aux médecins MPR ou à une équipe pluridisciplinaire, après essai et évaluation de l’aptitude à la conduite). Depuis 2025, réforme de la prise en charge : remboursement intégral de nombreux fauteuils avec évaluation des besoins (ergothérapeute). Préciser le type, les options (dossier, coussin anti-escarre, accoudoirs), la durée. Compléments possibles : PCH (MDPH).",
    COFEMER, saisie=multiple("+Manuel ou électrique précisé", "+Location ou achat", "+Essai et évaluation avant l’électrique", "Électrique prescrit sans essai", "Non remboursable")))
C(Carte("tnmd-cure", "328-12", "prises-en-charge", "Cure thermale", "multi", 3,
    "Définition et modalités d’une cure thermale ?",
    ["Soins par eaux minérales, 18 jours"],
    ["Prescription médicale", "Spécialité de la station"],
    "Crénothérapie",
    "Cure thermale : traitement par les eaux minérales naturelles et leurs dérivés (boues, gaz), dans une station agréée, d’une durée de 18 jours de soins (3 semaines), sur prescription médicale précisant l’orientation thérapeutique (rhumatologie, voies respiratoires, phlébologie, dermatologie, etc.) et la station ; prise en charge partielle par l’Assurance maladie après accord préalable (soins, et selon ressources hébergement et transport). Contre-indications : affections aiguës, cancers évolutifs, insuffisances viscérales décompensées.",
    COFEMER, saisie=multiple("+Eaux minérales en station agréée", "+18 jours de soins", "+Prescription avec orientation", "Sans prescription médicale", "Contre-indiquée dans l’arthrose")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "tnmd-dm": "edn-328-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 20) ---
C(Carte("tnmd-l-ort1", "328-05", "prises-en-charge", "Orthèse ou prothèse", "match", 3,
    "Appareillage et définition : appariez.",
    ["Appariement"],
    ["Appareillage", "Rééducation"],
    "Définitions",
    "Orthèse : dispositif externe appliqué sur un segment du corps existant pour le stabiliser, le mettre au repos, corriger une déformation ou permettre un mouvement assisté ; risque lié aux points d’appui cutanés. Elle se distingue de la prothèse, qui remplace un segment absent.",
    COFEMER, saisie=appariement(("Orthèse", "Segment existant"), ("Prothèse", "Segment absent"), ("Points d’appui cutanés", "Risque d’escarre"))))
C(Carte("tnmd-l-ort2", "328-05", "prises-en-charge", "Fonctions des orthèses", "multiple", 3,
    "Orthèse : objectifs possibles ?",
    ["Stabiliser un segment", "Corriger une déformation", "Assister un mouvement"],
    ["Appareillage", "Rééducation"],
    "Objectifs",
    "Une orthèse peut immobiliser ou stabiliser, mettre au repos, corriger ou prévenir une déformation, assister un mouvement (releveur de pied). Surveillance des points d’appui cutanés.",
    HAS, saisie=multiple("+Stabiliser un segment", "+Corriger une déformation", "+Assister un mouvement", "Remplacer un membre amputé", "Traiter une infection")))
C(Carte("tnmd-l-pro1", "328-08", "prises-en-charge", "Prothèse de membre", "truefalse", 3,
    "Prothèse externe de membre : vrai ou faux ?",
    ["Évaluer"],
    ["Amputation", "Moignon"],
    "Généralités",
    "Prothèse externe : emboîture (interface avec le moignon), système de suspension, éléments articulaires et pied ou main. Appareillage précoce par l’orthoprothésiste dans un parcours de MPR ; surveillance de l’état cutané du moignon ; variations de volume nécessitant d’adapter l’emboîture.",
    COFEMER, saisie=vrai_faux("V Emboîture = interface avec le moignon | Emboîture = articulation du genou", "V Appareillage précoce | Appareillage après un an", "V Volume du moignon variable | Volume du moignon stable dès la chirurgie")))
C(Carte("tnmd-l-fau1", "328-11", "prises-en-charge", "Prescription d’un fauteuil roulant", "truefalse", 3,
    "Prescription de fauteuil roulant : vrai ou faux ?",
    ["Évaluer"],
    ["Mobilité", "Remboursement"],
    "Modalités",
    "Location pour un usage temporaire, achat pour un usage durable. La réforme de la prise en charge (2025) permet le remboursement intégral de nombreux fauteuils avec évaluation des besoins ; les fauteuils électriques et complexes nécessitent une évaluation pluridisciplinaire, prescription réservée aux médecins MPR pour certains, avec évaluation de l’aptitude à la conduite.",
    HAS, saisie=vrai_faux("V Location si usage temporaire | Achat si usage temporaire", "V Aptitude à la conduite évaluée pour l’électrique | Pas d’évaluation pour l’électrique", "V Évaluation des besoins | Prescription sans évaluation")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("tnmd-a-dm1", "328-02", "sante-publique", "Dispositif médical", "truefalse", 3,
    "Dispositif médical : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fabricant", "Marquage"],
    "Définition",
    "Instrument, appareil, logiciel ou matière destiné par le fabricant à être utilisé chez l’homme à des fins médicales (diagnostic, traitement, compensation d’un handicap), sans action principale pharmacologique ; mise sur le marché après marquage CE, avec organisme notifié selon la classe de risque (sauf classe I).",
    HAS, saisie=vrai_faux("V Logiciel d’aide au diagnostic possible | Logiciel exclu de la définition", "V Mise sur le marché après marquage CE | Mise sur le marché après AMM", "V Compensation d’un handicap incluse | Compensation d’un handicap exclue")))
C(Carte("tnmd-a-dm2", "328-02", "sante-publique", "Accès au marché d’un dispositif médical", "unique", 3,
    "Dispositif médical : condition de mise sur le marché ?",
    ["Marquage CE"],
    ["Fabricant", "Europe"],
    "Réglementation",
    "Le dispositif médical est mis sur le marché après marquage CE (organisme notifié selon la classe de risque), et non après AMM comme un médicament.",
    HAS, saisie=unique("+Marquage CE", "AMM de l’ANSM", "Avis de la CNIL", "Visa de l’ARS")))
C(Carte("tnmd-a-eva1", "328-01", "methodologie", "Évaluer une thérapeutique non médicamenteuse", "truefalse", 3,
    "Évaluation des thérapeutiques non médicamenteuses : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Essai", "Comparateur"],
    "Évaluation",
    "Elles s’évaluent par essais contrôlés randomisés comme les médicaments, mais le placebo est difficile à construire et l’insu difficile ; essais pragmatiques pour l’efficacité en vie réelle ; extension CONSORT non pharmacologique.",
    HAS, saisie=vrai_faux("V Essais randomisés applicables | Essais randomisés inapplicables", "V Placebo difficile à construire | Placebo simple à construire", "V Extension CONSORT dédiée | Grille CONSORT inutilisable")))
C(Carte("tnmd-a-cha1", "328-09", "prises-en-charge", "Chaussage orthopédique", "match", 3,
    "Chaussage et usage : appariez.",
    ["Appariement"],
    ["Chaussure", "Appui"],
    "Types",
    "Chaussures thérapeutiques de série à usage temporaire (après chirurgie, décharge) ou à usage prolongé ; chaussures orthopédiques sur mesure pour les déformations importantes ; but : décharger les zones d’hyperappui (pied diabétique).",
    COFEMER, saisie=appariement(("Usage temporaire", "Décharge après chirurgie"), ("Usage prolongé", "Pied fragile chronique"), ("Sur mesure", "Déformation importante"))))
C(Carte("tnmd-a-reg1", "328-03", "sante-publique", "Remboursement d’un dispositif médical", "order", 4,
    "Dispositif médical remboursé : étapes ?",
    ["Marquage CE", "Avis de la CNEDiMTS", "Tarif fixé par le CEPS", "Inscription à la LPP"],
    ["Accès", "Prise en charge"],
    "Étapes",
    "Marquage CE (condition de mise sur le marché), avis de la CNEDiMTS (service attendu, amélioration du service attendu), tarif fixé par le CEPS, inscription sur la liste des produits et prestations ; les actes relèvent de la nomenclature des actes ; pas de remboursement automatique.",
    HAS, saisie=ordre("Marquage CE", "Avis de la CNEDiMTS", "Tarif fixé par le CEPS", "Inscription à la LPP")))
C(Carte("tnmd-a-ort1", "328-07", "prises-en-charge", "Prescrire une orthèse", "truefalse", 3,
    "Prescription d’orthèse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Appareillage", "Ordonnance"],
    "Modalités",
    "Prescription sur ordonnance séparée ; petit appareillage par tout médecin ; grand appareillage par certains spécialistes pour la première mise ; préciser type, côté, matériau si utile ; code LPPR mentionné par le fournisseur ; contrôle de la conformité.",
    COFEMER, saisie=vrai_faux("V Ordonnance séparée | Ordonnance commune aux médicaments", "V Petit appareillage : tout médecin | Petit appareillage : chirurgien orthopédiste", "V Code LPPR noté par le fournisseur | Code LPPR noté par le médecin")))
C(Carte("tnmd-a-ort2", "328-06", "prises-en-charge", "Orthèses usuelles", "match", 3,
    "Orthèse et indication : appariez.",
    ["Appariement"],
    ["Appareillage", "Membre"],
    "Exemples",
    "Releveur anti-équin : atteinte du nerf fibulaire commun ; collier cervical après traumatisme ; genouillère articulée après entorse ; contention veineuse.",
    COFEMER, saisie=appariement(("Releveur anti-équin", "Paralysie du nerf fibulaire"), ("Collier cervical", "Traumatisme du rachis cervical"), ("Genouillère articulée", "Entorse du genou"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("tnmd-c-app1", "328-04", "prises-en-charge", "Petit appareillage", "multiple", 3,
    "Dispositifs du petit appareillage, prescriptibles par tout médecin ?",
    ["Ceinture lombaire", "Orthèses plantaires"],
    ["Handicap", "Prescription"],
    "Classement",
    "Petit appareillage, prescrit par tout médecin : ceintures lombaires, orthèses plantaires. Grand appareillage, prescription souvent réservée aux spécialistes : orthèses sur mesure du tronc, fauteuils roulants électriques.",
    COFEMER, saisie=multiple("+Ceinture lombaire", "+Orthèses plantaires", "Fauteuil roulant électrique", "Corset sur mesure du tronc")))
C(Carte("tnmd-c-aid1", "328-10", "prises-en-charge", "Aides techniques", "unique", 3,
    "Siège de douche, couverts adaptés : de quoi s’agit-il ?",
    ["Aides techniques"],
    ["Autonomie", "Handicap"],
    "Compensation",
    "Une aide technique est tout produit compensant une limitation d’activité pour l’autonomie (fauteuil roulant, siège de douche, couverts adaptés) ; financement partiel par la LPPR, complété par la PCH.",
    HAS, saisie=unique("+Aides techniques", "Aides humaines à domicile", "Adaptations du logement par l’architecte", "Soins de rééducation")))
C(Carte("tnmd-c-cur1", "328-12", "prises-en-charge", "Cure thermale", "truefalse", 3,
    "Cure thermale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Station", "Remboursement"],
    "Prescription",
    "La cure thermale dure 3 semaines, sur prescription médicale précisant l’orientation thérapeutique (voies respiratoires, rhumatologie…), avec prise en charge partielle par l’Assurance maladie après accord préalable ; contre-indiquée en cas d’insuffisances viscérales décompensées.",
    HAS, saisie=vrai_faux("V Durée de 3 semaines | Durée de 3 mois", "V Accord préalable de l’Assurance maladie | Remboursement sans démarche préalable", "V Contre-indiquée si insuffisance viscérale décompensée | Indiquée si insuffisance viscérale décompensée")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("tnmd-e3-orth1", "328-05", "prises-en-charge", "Orthèses : types", "match", 2,
    "Appareillage, orthèse et indication : appariez.",
    ["Appariement"],
    ["Appareillage", "Membre"],
    "Orthèses",
    "Orthèses : appareils externes qui maintiennent, stabilisent, immobilisent, corrigent ou suppléent une fonction (≠ prothèse qui remplace un segment) ; exemples : attelle de poignet (canal carpien), releveur de pied (paralysie des releveurs), corset (scoliose), genouillère, semelles orthopédiques ; prescription médicale, remboursement LPPR.",
    COFEMER, saisie=appariement(("Releveur de pied", "Steppage"), ("Attelle nocturne de poignet", "Canal carpien"), ("Corset", "Scoliose"))))
C(Carte("tnmd-e3-lppr1", "328-03", "sante-publique", "Dispositifs médicaux : remboursement", "unique", 3,
    "Dispositif médical : commission HAS donnant l’avis de remboursement ?",
    ["CNEDiMTS"],
    ["Dispositif", "Remboursement"],
    "Commission",
    "Dispositifs médicaux : marquage CE (mise sur le marché), évaluation par la CNEDiMTS (HAS : service attendu, amélioration du service attendu), inscription sur la LPPR (liste des produits et prestations remboursables), tarif fixé par le CEPS ; prescription médicale nécessaire au remboursement.",
    HAS, saisie=unique("+CNEDiMTS", "Commission de la transparence", "Comité de protection des personnes", "Conseil national de l’ordre")))
C(Carte("tnmd-e3-aide1", "328-10", "prises-en-charge", "Aides techniques : financement", "unique", 3,
    "Aides techniques d’une personne handicapée : prestation de la MDPH ?",
    ["Prestation de compensation du handicap"],
    ["Handicap", "Aide"],
    "Financement",
    "Aides techniques : produits destinés à compenser une limitation d’activité (cannes, déambulateur, fauteuil roulant, siège de douche, couverts adaptés, aides à la communication) ; prescription médicale, essai, préconisation par l’ergothérapeute ; financement : LPPR, PCH (prestation de compensation du handicap, MDPH), APA chez la personne âgée.",
    COFEMER, saisie=unique("+Prestation de compensation du handicap", "Prestation d’accueil du jeune enfant", "Indemnités journalières", "Revenu de solidarité active majoré pour handicap")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("tnmd-k3-orth1", "328-05", "prises-en-charge", "Orthèses", "truefalse", 2,
    "Orthèses : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Appareillage", "Segment"],
    "Orthèses",
    "Orthèse : dispositif externe appliqué sur un segment du corps existant pour le stabiliser, le mettre au repos, le soulager, corriger ou suppléer une fonction déficiente (attelles, corsets, semelles orthopédiques) ; prescription médicale, remboursement LPPR ; risque lié aux points d’appui cutanés (escarres) ; à distinguer de la prothèse qui remplace un segment absent.",
    COFEMER, saisie=vrai_faux("V Appliquée sur un segment existant | Remplace un segment amputé", "V Prescription médicale | Délivrance sans prescription par principe", "F Pas de risque cutané | Risque lié aux points d’appui")))
C(Carte("tnmd-k3-aide1", "328-10", "prises-en-charge", "Aides techniques", "match", 2,
    "Associer chaque aide technique à sa fonction",
    ["Appariement"],
    ["Autonomie", "Handicap"],
    "Aides",
    "Une aide technique est tout produit compensant une limitation d’activité pour l’autonomie : déplacement (fauteuil roulant, déambulateur), toilette (siège de douche), repas (couverts adaptés), prévention d’escarre (matelas, coussin) ; financement partiel LPPR, prestation de compensation du handicap (MDPH).",
    COFEMER, saisie=appariement(("Fauteuil roulant", "Déplacement"), ("Siège de douche", "Toilette"), ("Couverts adaptés", "Repas"), ("Matelas à air", "Prévention d’escarre"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("tnmd-n3-aid1", "328-10", "prises-en-charge", "Aides techniques", "truefalse", 2,
    "Aides techniques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Handicap", "Autonomie"],
    "Aides techniques",
    "Une aide technique est tout produit compensant une limitation d’activité pour l’autonomie (fauteuil roulant, déambulateur, canne, aides à la toilette) ; évaluation par un ergothérapeute en situation, préconisation par l’ergothérapeute, prescription médicale ; financement partiel LPPR par l’assurance maladie, complété par la prestation de compensation du handicap (MDPH) ou l’APA.",
    COFEMER, saisie=vrai_faux("V Évaluation par un ergothérapeute | Évaluation par un orthophoniste", "V PCH possible | PCH réservée aux enfants", "F Financement intégral par la LPPR | Financement partiel par la LPPR")))
C(Carte("v71-328-01", "328-02", "sante-publique", "Ni molécule ni hormone", "unique", 2,
    "Stent, pansement ou lit médicalisé : qu’est-ce qui les sépare d’un médicament ?",
    ["Action non pharmacologique"],
    ["Effet mécanique ou physique", "Marquage CE"],
    "Critère",
    "Un préservatif est aussi un dispositif médical.",
    ("HAS · Développement de la prescription de thérapeutiques non médicamenteuses validées (2011) ; règlement (UE) 2017/745 sur les dispositifs médicaux", "https://www.has-sante.fr"), saisie=unique("+Action non pharmacologique", "Prix plus élevé", "Vente hors pharmacie", "Usage unique")))
C(Carte("v71-328-02", "328-10", "prises-en-charge", "Vivre chez soi", "unique", 1,
    "Barre d’appui, lève-personne, enfile-bas : quelle catégorie de matériel ?",
    ["Aides techniques"],
    ["Ergothérapeute", "Compenser une limitation"],
    "Catégorie",
    "Un essai au domicile évite les achats inutiles.",
    ("COFEMER · Référentiel de médecine physique et de réadaptation, item 328", "https://www.cofemer.fr"), saisie=unique("+Aides techniques", "Aides humaines", "Dispositifs implantables", "Aides financières")))
C(Carte("v71-328-03", "328-05", "medicaments", "Aider sans remplacer", "unique", 1,
    "Attelle releveuse d’un pied tombant : à quelle définition répond-elle ?",
    ["Appareil externe suppléant une fonction"],
    ["Orthèse", "Ne remplace pas un segment"],
    "Famille",
    "La prothèse, elle, remplace un segment absent.",
    ("COFEMER · Référentiel de médecine physique et de réadaptation, item 328", "https://www.cofemer.fr"), saisie=unique("+Appareil externe suppléant une fonction", "Implant remplaçant un os", "Greffon biologique autologue", "Médicament à libération lente")))
C(Carte("v71-328-04", "328-10", "sante-publique", "Qui paie le lève-personne ?", "unique", 2,
    "Fauteuil et aménagement du logement : quel droit ouvert à la MDPH les finance ?",
    ["Prestation de compensation du handicap"],
    ["Aides humaines aussi", "Avant 60 ans sauf exception"],
    "Droit",
    "Elle n’est pas soumise à condition de ressources.",
    ("COFEMER · Référentiel de médecine physique et de réadaptation, item 328", "https://www.cofemer.fr"), saisie=unique("+Prestation de compensation du handicap", "Allocation de rentrée", "Prime d’activité", "Pension de réversion")))
