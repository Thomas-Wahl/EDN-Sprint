"""Item 333 · Situations sanitaires exceptionnelles."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SFMU = ("SFMU · Référentiel de médecine d’urgence, item 333 Situations sanitaires exceptionnelles", "https://www.sfmu.org")
ORSAN = ("Ministère de la santé · Guide d’aide à la préparation et à la gestion des tensions et SSE (ORSAN, plan blanc, 2019-2024)", "https://sante.gouv.fr")

LOT = Lot(items=[333], theme={333: "prevention"}, icone={333: "urgent"}, etiquette={333: "Situations sanitaires exceptionnelles"})
C = LOT.cartes.append

C(Carte("ssex-definition", "333-01", "sante-publique", "Définition d’une SSE", "single", 2,
    "Définition d’une situation sanitaire exceptionnelle ?",
    ["Événement dépassant les capacités habituelles"],
    ["Inadéquation besoins-moyens", "Afflux de victimes"],
    "Besoins > moyens",
    "Situation sanitaire exceptionnelle (SSE) : événement, quelle qu’en soit l’origine (accident collectif, attentat, catastrophe naturelle, épidémie, accident NRBC, canicule), dont l’ampleur, la nature ou la soudaineté crée une inadéquation entre les besoins et les moyens disponibles et impose une organisation spécifique du système de santé. Elle peut être brève (afflux massif de blessés) ou prolongée (pandémie).",
    ORSAN, saisie=unique("+Dépasse les capacités habituelles", "Garde chargée aux urgences", "Épidémie saisonnière habituelle", "Panne informatique isolée")))
C(Carte("ssex-orsan", "333-02", "sante-publique", "Organisation face à une SSE", "match", 3,
    "Associez chaque dispositif à son niveau d’action.",
    ["Plan blanc → établissement de santé"],
    ["ORSAN", "Plan ORSEC"],
    "Niveaux",
    "Organisation : dispositif ORSEC (préfet, coordination de tous les secours, plan NOVI pour les nombreuses victimes), dispositif ORSAN (ARS, organisation de la réponse du système de santé : volets AMAVI afflux massif de victimes, CLIM climatique, EPI-VAC épidémique et vaccination, BIO risque biologique, NRC nucléaire-radiologique-chimique, MEDIC, PSY urgence médico-psychologique), plan blanc (établissement de santé : cellule de crise, rappel du personnel, déprogrammation, libération de lits), plan bleu (EHPAD). SAMU : régulation et engagement des moyens pré-hospitaliers.",
    ORSAN, saisie=appariement(("Plan blanc", "Établissement de santé"), ("Dispositif ORSAN", "Système de santé, piloté par l’ARS"), ("Dispositif ORSEC", "Ensemble des secours, piloté par le préfet"), ("Plan bleu", "Établissement médico-social"))))
C(Carte("ssex-planblanc", "333-02", "prises-en-charge", "Plan blanc hospitalier", "multi", 2,
    "Mesures d’un plan blanc hospitalier ?",
    ["Cellule de crise"],
    ["Renfort humain", "Libérer des lits"],
    "Établissement",
    "Plan blanc : déclenché par le directeur de l’établissement ; activation de la cellule de crise, rappel du personnel, déprogrammation des activités non urgentes, libération de lits (sorties anticipées), renforcement de l’accueil des urgences et du bloc, circuit des victimes et des familles, sécurisation de l’établissement, communication, identito-vigilance (numéros SINUS des victimes).",
    ORSAN, saisie=multiple("+Activation d’une cellule de crise", "+Rappel du personnel", "+Déprogrammation des activités non urgentes", "Fermeture des urgences", "Arrêt des admissions")))
C(Carte("ssex-protection", "333-03", "prises-en-charge", "Se protéger en SSE", "order", 2,
    "Ordonnez les actions face à un accident collectif.",
    ["Se protéger et baliser"],
    ["Alerter", "Secourir"],
    "Protéger, alerter, secourir",
    "Premier réflexe : se protéger soi-même (ne pas devenir une victime : sur-accident, effondrement, incendie, menace terroriste persistante : s’échapper, se cacher, alerter), protéger les victimes et baliser, puis alerter (15, 18, 17, 112 : nature, lieu, nombre de victimes, dangers), puis secourir dans la limite de ses compétences. En risque NRBC : ne pas s’approcher sans équipement adapté, se placer en amont du vent, déshabillage et décontamination avant tout soin.",
    SFMU, saisie=ordre("Se protéger et baliser", "Alerter les secours", "Secourir les victimes")))
C(Carte("ssex-nrbc", "333-03", "prises-en-charge", "Risque NRBC", "multi", 3,
    "Mesures de protection face à une victime contaminée chimique ?",
    ["Déshabillage"],
    ["Déshabillage", "Soignants"],
    "Décontaminer avant de soigner",
    "Risque chimique (NRBC-E) : zone d’exclusion, approche par des équipes équipées (tenues et appareils respiratoires), déshabillage (élimine une grande partie de la contamination), décontamination (sèche puis douche) avant l’entrée à l’hôpital, antidotes (atropine et pralidoxime pour les organophosphorés, hydroxocobalamine pour les cyanures). À l’hôpital : chaîne de décontamination dédiée, ne pas faire entrer une victime non décontaminée aux urgences.",
    SFMU, saisie=multiple("+Déshabillage de la victime", "+Décontamination avant l’hôpital", "+Équipement de protection respiratoire", "Soins sans protection au plus vite", "Entrée directe aux urgences")))
C(Carte("ssex-prehospitalier", "333-04", "prises-en-charge", "Aide en pré-hospitalier", "multi", 2,
    "Gestes de sauveteur face à un blessé hémorragique en tuerie de masse ?",
    ["Garrot si hémorragie de membre"],
    ["Point d’appui", "Position d’attente"],
    "Damage control",
    "Médecin ou témoin non intégré au dispositif : se signaler aux secours, se mettre à disposition du directeur des secours médicaux. Gestes prioritaires (damage control) : contrôle des hémorragies (compression directe, pansement compressif, garrot sur un membre, noter l’heure), libération des voies aériennes, position latérale de sécurité ou demi-assise, protection contre l’hypothermie. Ne pas entreprendre de réanimation prolongée au détriment d’autres victimes.",
    SFMU, saisie=multiple("+Garrot sur hémorragie de membre", "+Compression directe", "+Protection contre l’hypothermie", "Réanimation cardiaque prolongée d’une victime en arrêt", "Évacuation individuelle sans régulation")))
C(Carte("ssex-chaine", "333-04", "prises-en-charge", "Chaîne de secours en afflux de victimes", "order", 3,
    "Ordonnez la chaîne médicale de l’avant.",
    ["Ramassage sur le chantier"],
    ["PMA", "Point de régulation"],
    "Chaîne de l’avant",
    "Chaîne médicale de l’avant (plan NOVI) : relevage sur le chantier (zone d’exclusion) et petite noria vers le point de rassemblement des victimes, poste médical avancé (PMA : tri, catégorisation, soins de stabilisation, identification par fiche médicale de l’avant et numéro SINUS), point de régulation et grande noria (évacuation vers les hôpitaux selon la catégorie, régulée par le SAMU). La CUMP prend en charge les impliqués.",
    SFMU, saisie=ordre("Ramassage sur le chantier", "Poste médical avancé et tri", "Régulation SAMU", "Évacuation vers l’hôpital")))
C(Carte("ssex-tri", "333-05", "prises-en-charge", "Catégories de tri", "match", 3,
    "Associez chaque catégorie de tri à sa définition.",
    ["UA extrême urgence → soin immédiat"],
    ["U2", "Impliqué"],
    "Catégoriser",
    "Tri des victimes : urgences absolues (UA), avec extrême urgence (EU, détresse vitale nécessitant un geste immédiat) et U1 (soins dans les 6 heures) ; urgences relatives (UR), U2 (blessure grave, chirurgie dans les 18 heures) et U3 (blessé léger) ; impliqués (non blessés, prise en charge psychologique par la CUMP) ; décédés (dépôt mortuaire). Le tri est répété car l’état évolue. Il permet de traiter d’abord les victimes graves sauvables et d’éviter la saturation de l’hôpital le plus proche.",
    SFMU, saisie=appariement(("Extrême urgence", "Geste vital immédiat"), ("U1", "Soins dans les 6 heures"), ("U2", "Chirurgie différable de quelques heures"), ("U3", "Blessé léger"), ("Impliqué", "Prise en charge psychologique"))))
C(Carte("ssex-tri-delai", "333-05", "methodologie", "Impact du tri sur les délais", "truefalse", 3,
    "Vrai ou faux sur le tri des victimes ?",
    ["Il réduit le délai des plus graves"],
    ["Répété", "Régulation"],
    "Juste soin au bon endroit",
    "Le tri vise le plus grand bénéfice pour le plus grand nombre : il raccourcit le délai d’accès aux soins des victimes graves sauvables, en différant les urgences relatives, et répartit les évacuations entre hôpitaux pour éviter qu’un seul centre soit saturé (les blessés légers arrivent souvent en premier par leurs propres moyens à l’hôpital le plus proche). Il est répété au PMA et à l’entrée de l’hôpital (sur-triage et sous-triage).",
    SFMU, saisie=vrai_faux("V Il réduit le délai des victimes graves sauvables | Il allonge le délai des victimes graves sauvables", "V Il doit être répété | Il se fait une fois", "F Il suit l’ordre d’arrivée des victimes | Il suit la gravité des victimes", "F Il évacue les victimes vers l’hôpital le plus proche | Il répartit les évacuations entre plusieurs hôpitaux")))
C(Carte("ssex-entrainement", "333-06", "methodologie", "Entraînement et débriefing", "multi", 2,
    "Comment se préparer et apprendre d’une SSE ?",
    ["Exercices réguliers"],
    ["RETEX", "Après l’action"],
    "Apprentissage",
    "Préparation : formation aux SSE (attestation de formation aux gestes et soins d’urgence AFGSU spécialisée), exercices réguliers (sur table, simulation grandeur réelle) testant le plan blanc et la chaîne de secours. Après l’événement ou l’exercice : débriefing à chaud et à froid des équipes, retour d’expérience (RETEX) pour corriger les procédures, soutien psychologique des soignants (CUMP, risque de stress post-traumatique).",
    SFMU, saisie=multiple("+Exercices de simulation réguliers", "+Retour d’expérience écrit", "+Débriefing des équipes", "Pas d’analyse après l’événement", "Formation réservée aux urgentistes")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "ssex-definition": "edn-333-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 21) ---
C(Carte("ssex-a-def1", "333-01", "sante-publique", "Situation sanitaire exceptionnelle", "multiple", 2,
    "Situation sanitaire exceptionnelle : caractéristiques ?",
    ["Inadéquation besoins-moyens", "Organisation spécifique", "Origine indifférente"],
    ["Afflux", "Crise"],
    "Définition",
    "Événement, quelle qu’en soit l’origine (accident collectif, attentat, épidémie, catastrophe), dont la soudaineté crée une inadéquation entre les besoins et les moyens et impose une organisation spécifique du système de santé (ORSAN, plan blanc).",
    ORSAN, saisie=multiple("+Inadéquation besoins-moyens", "+Organisation spécifique", "+Origine indifférente", "Origine infectieuse exigée", "Moyens habituels suffisants")))
C(Carte("ssex-a-def2", "333-01", "sante-publique", "Exemples de SSE", "multiple", 2,
    "Situations sanitaires exceptionnelles : exemples ?",
    ["Accident collectif", "Afflux massif de blessés", "Épidémie"],
    ["Crise", "Victimes"],
    "Exemples",
    "Accident collectif, afflux massif de blessés (attentat), épidémie, risque NRBC, catastrophe naturelle, canicule.",
    ORSAN, saisie=multiple("+Accident collectif", "+Afflux massif de blessés", "+Épidémie", "Grève administrative", "Panne informatique isolée")))
C(Carte("ssex-a-pro1", "333-03", "prises-en-charge", "Se protéger en SSE", "order", 3,
    "Témoin d’une situation NRBC : ordre des priorités ?",
    ["Se protéger", "Alerter", "Secourir"],
    ["Sécurité", "Menace"],
    "Priorités",
    "Se protéger d’abord (ne pas s’approcher sans équipement adapté, se placer en amont du vent, menace terroriste persistante), alerter, puis secourir dans la limite de ses compétences ; le déshabillage élimine une grande partie de la contamination, puis chaîne de décontamination dédiée.",
    SFMU, saisie=ordre("Se protéger", "Alerter", "Secourir")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("ssex-c-pla1", "333-02", "sante-publique", "Volets ORSAN", "match", 4,
    "Volet ORSAN et situation : appariez.",
    ["Appariement"],
    ["Crise", "Organisation"],
    "Plans",
    "ORSAN AMAVI : afflux massif de victimes. NRC : risque nucléaire, radiologique, chimique. PSY : urgence médico-psychologique. EPI-CLIM : épidémie ou événement climatique. Le plan blanc est déclenché par le directeur de l’établissement.",
    ORSAN, saisie=appariement(("AMAVI", "Afflux massif de victimes"), ("NRC", "Risque nucléaire ou chimique"), ("PSY", "Urgence médico-psychologique"))))
C(Carte("ssex-c-ent1", "333-06", "sante-publique", "Préparation aux SSE", "multiple", 3,
    "Préparation des soignants aux situations sanitaires exceptionnelles ?",
    ["AFGSU spécialisée", "Exercices testant le plan blanc", "Soutien psychologique des soignants"],
    ["Formation", "Simulation"],
    "Entraînement",
    "Attestation de formation aux gestes et soins d’urgence (AFGSU) spécialisée, simulation grandeur réelle et exercices testant le plan blanc, débriefing ; soutien psychologique des soignants (risque de stress post-traumatique).",
    SFMU, saisie=multiple("+AFGSU spécialisée", "+Exercices testant le plan blanc", "+Soutien psychologique des soignants", "Formation théorique sans exercice", "Débriefing évité pour ne pas raviver le stress")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("ssex-y2-pre1", "333-04", "prises-en-charge", "Médecin témoin d’un accident collectif", "multiple", 2,
    "Médecin témoin d’une catastrophe : conduite ?",
    ["Se signaler aux secours", "Gestes de sauvetage", "Arrêt des hémorragies"],
    ["Afflux", "Victimes"],
    "Intervention",
    "Médecin témoin non intégré au dispositif : alerter, se signaler et se mettre à disposition du directeur des secours médicaux, gestes de sauvetage (hémorragie, libération des voies aériennes, PLS), petite noria vers le point de rassemblement des victimes ; ne pas entreprendre de réanimation prolongée au détriment d’autres victimes. La CUMP prend en charge les impliqués.",
    SFMU, saisie=multiple("+Se signaler aux secours", "+Gestes de sauvetage", "+Arrêt des hémorragies", "Massage cardiaque prolongé devant plusieurs blessés", "Évacuation immédiate de toutes les victimes par ses propres moyens")))
C(Carte("ssex-y2-cump1", "333-04", "prises-en-charge", "Cellule d’urgence médico-psychologique", "unique", 2,
    "Prise en charge psychologique des impliqués : quelle structure ?",
    ["CUMP"],
    ["Afflux", "Psychotrauma"],
    "Soutien",
    "La CUMP (cellule d’urgence médico-psychologique, rattachée au SAMU) prend en charge les impliqués et les victimes psychiques : défusing, orientation, suivi.",
    SFMU, saisie=unique("+CUMP", "CHSCT", "CMP de secteur", "PMI")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("ssex-e3-tri1", "333-04", "prises-en-charge", "Catastrophe : triage", "match", 2,
    "Catégorie de triage et exemple : appariez.",
    ["Appariement"],
    ["Catastrophe", "Victimes"],
    "Triage",
    "Prise en charge préhospitalière en situation sanitaire exceptionnelle : sécurité, alerte, chaîne médicale des secours (ramassage, poste médical avancé, régulation, évacuation) ; triage : urgence absolue (UA : extrême urgence ou première urgence, ex. hémorragie active), urgence relative (UR : blessé stable), impliqué (indemne, prise en charge psychologique par la CUMP), décédé.",
    ORSAN, saisie=appariement(("Hémorragie active de cuisse", "Urgence absolue"), ("Fracture de poignet isolée", "Urgence relative"), ("Témoin indemne choqué", "Impliqué"))))
C(Carte("ssex-e3-orsan1", "333-01", "sante-publique", "SSE : plans", "match", 2,
    "Plan sanitaire et niveau : appariez.",
    ["Appariement"],
    ["Catastrophe", "Organisation"],
    "Plans",
    "Situation sanitaire exceptionnelle : événement dont l’ampleur ou la nature dépasse les capacités habituelles du système de santé (inadéquation besoins-moyens) : accident collectif, attentat, épidémie, risque NRBC, catastrophe naturelle ; organisation : dispositif ORSAN (ARS, régional), plan blanc (établissement), plan ORSEC (préfet), plan rouge/NOVI (secours).",
    ORSAN, saisie=appariement(("Établissement de santé", "Plan blanc"), ("Organisation régionale par l’ARS", "ORSAN"), ("Préfet et secours", "ORSEC"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("ssex-k3-pre1", "333-04", "prises-en-charge", "SSE : aide préhospitalière", "truefalse", 2,
    "Médecin témoin d’un événement à nombreuses victimes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Victimes", "Secours"],
    "Préhospitalier",
    "Médecin témoin non intégré au dispositif : se mettre à disposition du directeur des secours médicaux ; gestes simples (libération des voies aériennes, garrot, position latérale), petite noria vers le point de rassemblement des victimes ; ne pas entreprendre de réanimation prolongée au détriment d’autres victimes ; la CUMP (cellule d’urgence médico-psychologique) prend en charge les impliqués.",
    ORSAN, saisie=vrai_faux("V Se mettre à disposition du DSM | Agir sans se signaler", "V Pas de réanimation prolongée au détriment des autres | Réanimation prolongée de la première victime", "F CUMP réservée aux blessés graves | CUMP pour les impliqués")))
C(Carte("ssex-k3-def1", "333-01", "sante-publique", "Situation sanitaire exceptionnelle", "truefalse", 2,
    "Situation sanitaire exceptionnelle : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Crise", "Victimes"],
    "SSE",
    "Situation sanitaire exceptionnelle : événement, quelle qu’en soit l’origine, dont la nature ou l’ampleur dépasse les capacités habituelles du système de santé et impose une organisation spécifique du système de santé (ORSAN, plan blanc, plan rouge/NOVI) ; exemples : attentat, catastrophe naturelle, épidémie, risque NRBC ; elle peut être brève ou durable.",
    ORSAN, saisie=vrai_faux("V Quelle qu’en soit l’origine | Origine infectieuse par définition", "V Dépasse les capacités habituelles | Reste dans les capacités habituelles", "F Durée longue par définition | Peut être brève")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-333-01", "333-03", "prises-en-charge", "Situation sanitaire exceptionnelle", "unique", 7,
    "Exposition chimique : quel premier geste retire l’essentiel du toxique ?",
    ["Déshabillage"],
    ["≈ 80 %", "Avant la douche"],
    "Prise en charge",
    "Zone d’exclusion, soignants protégés.",
    ("SFMU · Référentiel de médecine d’urgence, item 333 Situations sanitaires exceptionnelles", "https://www.sfmu.org"), saisie=unique("+Déshabillage", "Perfusion", "Vaccination", "Antibiotique")))
C(Carte("v71-333-01", "333-02", "sante-publique", "Plan blanc", "unique", 6,
    "Plan blanc d’un hôpital : qui le déclenche ?",
    ["Directeur de l’établissement"],
    ["Afflux de victimes", "Rappel du personnel"],
    "Autorité",
    "Le directeur déclenche le plan blanc, de lui-même ou à la demande du préfet. Le préfet, lui, active le dispositif ORSEC.",
    ("Ministère de la santé · Guide d’aide à la préparation et à la gestion des tensions et SSE (ORSAN, plan blanc, 2019-2024)", "https://sante.gouv.fr"), saisie=unique("+Directeur de l’établissement", "Maire", "Chef des urgences", "Procureur de la République")))
