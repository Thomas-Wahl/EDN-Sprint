"""Item 65 · Trouble délirant persistant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNUP = ("Collège national des universitaires de psychiatrie · Référentiel, item 65 Trouble délirant persistant", "https://www.asso-aesp.fr")
DSM = ("American Psychiatric Association · DSM-5-TR, Delusional disorder (2022)", "https://www.psychiatry.org")

LOT = Lot(items=[65], theme={65: "psy"}, icone={65: "mind"}, etiquette={65: "Trouble délirant persistant"})
C = LOT.cartes.append

C(Carte("tdpe-idee", "65-01", "signes", "Définition d’une idée délirante", "single", 1,
    "Définition d’une idée délirante ?",
    ["Conviction inébranlable non partagée"],
    ["Irréductible", "Culture"],
    "Certitude",
    "Idée délirante : croyance fausse, fondée sur une déduction incorrecte concernant la réalité extérieure, fermement soutenue malgré les preuves contraires (conviction inébranlable, irréductible au raisonnement), et non partagée par le groupe socioculturel du sujet. Elle se distingue d’une croyance culturelle ou religieuse partagée, et d’une idée surinvestie (conviction moins absolue).",
    CNUP, saisie=unique("+Conviction inébranlable", "Perception sans objet", "Doute obsédant reconnu absurde", "Croyance religieuse partagée")))
C(Carte("tdpe-definition", "65-02", "maladies", "Définition du trouble délirant persistant", "truefalse", 1,
    "Vrai ou faux sur le trouble délirant persistant ?",
    ["Délire d’au moins 1 mois"],
    ["Paranoïa", "Fonctionnement préservé"],
    "Délire isolé",
    "Trouble délirant persistant (paranoïa) : présence d’une ou plusieurs idées délirantes pendant au moins 1 mois, sans autre symptôme de schizophrénie (hallucinations absentes ou en rapport avec le thème délirant), délire systématisé et cohérent, fonctionnement global peu altéré en dehors de l’impact du délire, absence de désorganisation et de symptômes négatifs. Début à l’âge adulte moyen ou tardif.",
    DSM, saisie=vrai_faux("V Le délire dure au moins 1 mois | Le délire dure au moins 6 mois", "V Le fonctionnement est relativement préservé | Le fonctionnement est très altéré", "F Une désorganisation importante est attendue", "F Des hallucinations auditives envahissantes sont typiques | Les hallucinations sont absentes ou au second plan")))
C(Carte("tdpe-fdr", "65-03", "etiologies", "Facteurs de risque et évolution", "multi", 3,
    "Facteurs de risque d’un trouble délirant persistant ?",
    ["Personnalité paranoïaque"],
    ["Vie sociale", "Déficit sensoriel"],
    "Terrain",
    "Facteurs de risque : âge moyen ou avancé, personnalité paranoïaque ou schizoïde préexistante, isolement social, immigration, déficit sensoriel (surdité), antécédents familiaux de trouble délirant ou de personnalité paranoïaque, faible niveau socio-économique. Évolution chronique, avec fluctuations ; faible conscience du trouble ; risque de passage à l’acte hétéro-agressif (délire de persécution, érotomanie, jalousie) et de dépression ; pronostic meilleur que celui de la schizophrénie sur le plan fonctionnel.",
    CNUP, saisie=multiple("+Personnalité paranoïaque", "+Isolement social", "+Surdité", "+Âge avancé", "Consommation de café", "Bonne audition")))
C(Carte("tdpe-semiologie", "65-04", "signes", "Analyse sémiologique d’un délire", "match", 2,
    "Associez chaque dimension de l’analyse d’un délire à un exemple.",
    ["Mécanisme → interprétatif"],
    ["Thème", "Systématisation"],
    "Quatre dimensions",
    "Analyse sémiologique d’un syndrome délirant : thème(s) (persécution, jalousie, érotomanie, grandeur, mystique, somatique, filiation), mécanisme(s) (interprétatif, intuitif, imaginatif, hallucinatoire), systématisation (organisation logique et cohérente, en secteur ou en réseau, ou non systématisé), adhésion (totale ou partielle), retentissement émotionnel et comportemental (anxiété, passages à l’acte, procédures judiciaires). Dans le trouble délirant persistant, le délire est systématisé, interprétatif ou passionnel, avec adhésion totale.",
    CNUP, saisie=appariement(("Thème", "Persécution"), ("Mécanisme", "Interprétatif"), ("Systématisation", "Construction logique et cohérente"), ("Adhésion", "Conviction totale"))))
C(Carte("tdpe-dsm", "65-05", "methodologie", "Critères DSM-5 du trouble délirant", "multi", 3,
    "Critères DSM-5 du trouble délirant ?",
    ["Idées délirantes depuis au moins 1 mois"],
    ["Exclusion", "Vie quotidienne"],
    "DSM-5",
    "Critères DSM-5 : A. une ou plusieurs idées délirantes pendant au moins 1 mois ; B. le critère A de la schizophrénie n’a jamais été rempli (hallucinations absentes ou liées au thème délirant) ; C. en dehors de l’impact du délire, le fonctionnement n’est pas altéré de façon marquée et le comportement n’est pas bizarre ; D. les épisodes thymiques éventuels ont été brefs par rapport au délire ; E. non attribuable à une substance, une affection médicale ou un autre trouble mental. Spécifier le type (érotomaniaque, mégalomaniaque, jalousie, persécution, somatique, mixte).",
    DSM, saisie=multiple("+Idées délirantes depuis au moins 1 mois", "+Critère A de schizophrénie jamais rempli", "+Fonctionnement peu altéré hors délire", "+Non dû à une substance", "Durée d’au moins 6 mois", "Hallucinations au premier plan")))
C(Carte("tdpe-formes", "65-06", "maladies", "Formes cliniques", "match", 1,
    "Associez chaque forme de trouble délirant à sa conviction.",
    ["Érotomanie → être aimé d’une personne"],
    ["Jalousie", "Persécution"],
    "Formes",
    "Formes cliniques : persécution (forme la plus fréquente, conviction d’être victime d’un complot, de malveillance ; quérulence processive avec procès répétés), jalousie (conviction de l’infidélité du conjoint, risque de violence conjugale), érotomanie (conviction d’être aimé d’une personne, souvent de rang social élevé, phases d’espoir, de dépit puis de rancune), mégalomaniaque (talent ou découverte méconnus), somatique (infestation parasitaire du syndrome d’Ekbom, dysmorphie), délire de relation des sensitifs (Kretschmer).",
    CNUP, saisie=appariement(("Érotomanie", "Être aimé d’une personne"), ("Jalousie", "Infidélité du conjoint"), ("Persécution", "Être victime d’un complot"), ("Forme somatique", "Être infesté par des parasites"))))
C(Carte("tdpe-differentiels", "65-07", "maladies", "Diagnostics différentiels", "multi", 2,
    "Diagnostics différentiels d’un trouble délirant persistant ?",
    ["Trouble neurocognitif débutant"],
    ["Psychiatrique", "Organique"],
    "Éliminer",
    "Diagnostics différentiels psychiatriques : schizophrénie (désorganisation, hallucinations, symptômes négatifs), trouble de l’humeur avec caractéristiques psychotiques (délire congruent à l’humeur), personnalité paranoïaque (sans délire), TOC (insight conservé), trouble dysmorphique corporel. Non psychiatriques : trouble neurocognitif (maladie d’Alzheimer, démence à corps de Lewy, démence frontotemporale), tumeur ou lésion cérébrale, épilepsie temporale, causes endocriniennes et métaboliques, toxiques (cocaïne, amphétamines, alcool), médicaments (corticoïdes, dopaminergiques). Bilan somatique et imagerie cérébrale indispensables chez le sujet âgé.",
    CNUP, saisie=multiple("+Trouble neurocognitif", "+Schizophrénie", "+Épisode dépressif avec caractéristiques psychotiques", "+Intoxication à la cocaïne", "Trouble anxieux généralisé", "Insomnie isolée")))
C(Carte("tdpe-pec", "65-08", "prises-en-charge", "Principes de prise en charge", "truefalse", 2,
    "Vrai ou faux sur la prise en charge du trouble délirant persistant ?",
    ["Alliance thérapeutique difficile mais centrale"],
    ["Antipsychotique", "Dangerosité"],
    "Alliance",
    "Prise en charge : alliance thérapeutique prudente, sans adhérer au délire ni le confronter frontalement, en s’appuyant sur la souffrance (anxiété, insomnie, conflits) ; évaluation de la dangerosité (passage à l’acte contre un persécuteur désigné, risque suicidaire) ; antipsychotique de seconde génération à faible dose, efficacité souvent partielle ; psychothérapie de soutien ou cognitive ; traitement des comorbidités (dépression) ; hospitalisation, éventuellement sans consentement, en cas de danger. Prise en charge sociale (isolement).",
    CNUP, saisie=vrai_faux("V La dangerosité doit être évaluée | La dangerosité n’a pas à être évaluée", "V Un antipsychotique de seconde génération est proposé | Un antipsychotique de première génération est le premier choix", "F Il faut confronter le patient pour corriger le délire | Il ne faut pas confronter le patient à son délire", "F Le pronostic fonctionnel est pire que celui de la schizophrénie | Le pronostic fonctionnel est meilleur que celui de la schizophrénie")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "tdpe-idee": "edn-065-01-v55",
    "tdpe-definition": "edn-065-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("tdpe-w-sem", "65-04", "signes", "Analyse sémiologique d’un délire", "single", 6,
    "Délire organisé, cohérent, en secteur, crédible : mécanisme typique ?",
    ["Interprétatif"],
    ["Paranoïa", "Systématisé", "Faits réels"],
    "Raisonnement",
    "Analyse d’un délire : thème, mécanisme (interprétatif, intuitif, imaginatif, hallucinatoire), systématisation, adhésion, retentissement. Le délire paranoïaque est interprétatif, systématisé, en secteur ou en réseau.",
    CNUP, saisie=unique("+Interprétatif", "Hallucinatoire", "Imaginatif", "Intuitif avec des idées flottantes et floues")))
C(Carte("tdpe-w-formes", "65-06", "maladies", "Formes cliniques des délires", "single", 6,
    "Conviction délirante d’être aimée par une personne de rang élevé : forme ?",
    ["Érotomanie"],
    ["Passionnel", "Phases", "Espoir"],
    "Délire passionnel",
    "Trouble délirant persistant : forme érotomaniaque (espoir, dépit, rancune), de jalousie, de persécution, somatique, mégalomaniaque. Risque de passage à l’acte hétéroagressif.",
    DSM, saisie=unique("+Érotomanie", "Délire de jalousie", "Hypocondrie", "Syndrome de Cotard avec négation d’organes")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("tdpe-b-sem1", "065-04", "signes", "Analyse d’un délire", "multi", 4,
    "Syndrome délirant : axes d’analyse sémiologique ?",
    ["Mécanismes, thèmes, systématisation, adhésion, retentissement"],
    ["Structure", "Conviction"],
    "Analyse",
    "Analyse d’un délire : mécanismes (interprétatif, intuitif, imaginatif, hallucinatoire), thèmes (persécution, jalousie, érotomanie, grandeur…), systématisation, degré d’adhésion, retentissement émotionnel et comportemental (passages à l’acte, procédures judiciaires). Dans le trouble délirant persistant, le délire est systématisé, peu hallucinatoire, sans déficit.",
    CNUP, saisie=multiple("+Mécanismes", "+Thèmes", "+Systématisation", "Taille du patient", "Groupe sanguin")))
C(Carte("tdpe-b-sem2", "065-04", "signes", "Trouble délirant persistant", "single", 5,
    "Trouble délirant persistant : caractère du délire ?",
    ["Systématisé"],
    ["Cohérent", "Paranoïaque"],
    "Organisation",
    "Délire systématisé, logique en apparence, peu hallucinatoire, avec conservation du fonctionnement hors du thème.",
    CNUP, saisie=unique("+Systématisé", "Désorganisé et flou", "Polythématique incohérent", "Purement hallucinatoire")))
C(Carte("tdpe-b-for1", "065-06", "maladies", "Délire de jalousie", "single", 4,
    "Délire de jalousie : risque principal ?",
    ["Passage à l’acte hétéroagressif"],
    ["Conjoint", "Violence"],
    "Danger",
    "Trouble délirant persistant, formes : persécution, quérulence processive avec procès répétés, jalousie (risque de violence conjugale), érotomanie, mégalomanie, délire de relation des sensitifs (souvent de rang social modeste, vulnérables), hypocondriaque. Risque de passage à l’acte hétéroagressif.",
    CNUP, saisie=unique("+Passage à l’acte hétéroagressif", "Automutilation isolée", "Dénutrition", "Fugue dissociative")))
C(Carte("tdpe-b-for2", "065-06", "maladies", "Quérulence", "single", 5,
    "Délire de revendication avec procès répétés : forme ?",
    ["Quérulence processive"],
    ["Préjudice", "Justice"],
    "Forme",
    "Quérulent processif : se dit victime d’un préjudice et multiplie les procédures judiciaires.",
    CNUP, saisie=unique("+Quérulence processive", "Érotomanie", "Délire de relation des sensitifs", "Délire hypocondriaque")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("del-m-def1", "065-01", "signes", "Idée délirante", "multiple", 4,
    "Idée délirante : caractéristiques ?",
    ["Croyance fausse", "Inébranlable", "Non partagée par le groupe"],
    ["Conviction", "Culture"],
    "Définition",
    "Idée délirante : croyance fausse, fondée sur une déduction incorrecte concernant la réalité extérieure, fermement soutenue malgré les preuves contraires, et non partagée par le groupe socioculturel du sujet ; elle se distingue d’une croyance culturelle.",
    DSM, saisie=multiple("+Croyance fausse", "+Inébranlable", "+Non partagée par le groupe", "Critiquée par le patient", "Partagée par la communauté")))
C(Carte("del-m-def2", "065-01", "signes", "Croyance culturelle", "single", 5,
    "Croyance partagée par toute la communauté du patient : délire ?",
    ["Non"],
    ["Socioculturel", "Groupe"],
    "Distinction",
    "Une croyance partagée par le groupe socioculturel n’est pas une idée délirante.",
    DSM, saisie=unique("+Non", "Oui, délire paranoïaque", "Oui, délire collectif", "Non, sauf chez le sujet âgé")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("tdpe-o-dsm1", "065-05", "signes", "Trouble délirant : critères DSM-5", "truefalse", 4,
    "Trouble délirant (DSM-5) : vrai ou faux ?",
    ["Évaluer"],
    ["Un mois", "Fonctionnement"],
    "Critères",
    "Une ou plusieurs idées délirantes ≥ 1 mois ; critère A de la schizophrénie jamais rempli (hallucinations absentes ou liées au thème délirant) ; fonctionnement peu altéré en dehors de l’impact du délire, comportement non bizarre ; épisodes thymiques brefs par rapport au délire ; pas dû à une substance ou affection médicale.",
    DSM, saisie=vrai_faux("V Comportement non bizarre | Comportement franchement bizarre", "V Hallucinations liées au thème délirant | Hallucinations sans lien au délire", "V Durée d’au moins un mois | Durée d’au moins deux ans", "V Fonctionnement peu altéré hors délire | Fonctionnement très altéré d’emblée")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("tdpe-l-def1", "065-02", "maladies", "Trouble délirant persistant", "truefalse", 3,
    "Trouble délirant : hallucinations et âge de début, vrai ou faux ?",
    ["Évaluer"],
    ["Paranoïa", "Systématisé"],
    "Définition",
    "Trouble délirant persistant (ex-paranoïa) : délire systématisé d’au moins 1 mois, sans autre symptôme de schizophrénie (pas de désorganisation, pas de symptômes négatifs), hallucinations rares et en rapport avec le thème délirant ; fonctionnement peu altéré hors du thème. Début à l’âge adulte moyen.",
    DSM, saisie=vrai_faux("V Pas de symptômes négatifs | Symptômes négatifs marqués", "V Hallucinations liées au thème | Hallucinations au premier plan", "V Début à l’âge adulte moyen | Début dans l’enfance")))
C(Carte("tdpe-l-def2", "065-02", "maladies", "Trouble délirant et schizophrénie", "match", 3,
    "Trouble et caractéristique : appariez.",
    ["Appariement"],
    ["Psychose", "Durée"],
    "Distinctions",
    "Trouble délirant persistant : délire systématisé ≥ 1 mois, fonctionnement préservé. Schizophrénie : ≥ 6 mois, désorganisation, symptômes négatifs. Trouble psychotique bref : < 1 mois, retour à l’état antérieur.",
    CNUP, saisie=appariement(("Trouble délirant persistant", "Délire systématisé, fonctionnement préservé"), ("Schizophrénie", "Symptômes négatifs, ≥ 6 mois"), ("Trouble psychotique bref", "Moins d’un mois"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("tdpe-a-fdr1", "065-03", "etiologies", "Trouble délirant persistant : facteurs", "multiple", 3,
    "Paranoïa délirante : terrain favorisant ?",
    ["Antécédents familiaux de trouble délirant", "Isolement social", "Déficit sensoriel"],
    ["Paranoïa", "Âge"],
    "Facteurs",
    "Facteurs de risque : antécédents familiaux de trouble délirant, personnalité paranoïaque, isolement social, faible niveau socio-économique, migration, déficit sensoriel (surdité) chez le sujet âgé.",
    CNUP, saisie=multiple("+Antécédents familiaux de trouble délirant", "+Isolement social", "+Déficit sensoriel", "Haut niveau d’insight", "Jeune âge")))
C(Carte("tdpe-a-pro1", "065-03", "complications", "Trouble délirant : évolution", "truefalse", 3,
    "Trouble délirant persistant : vrai ou faux ?",
    ["Évaluer"],
    ["Persécuteur", "Fonctionnement"],
    "Évolution",
    "Évolution chronique, avec faible conscience du trouble ; pronostic meilleur que celui de la schizophrénie sur le plan fonctionnel ; risque de passage à l’acte hétéro-agressif contre un persécuteur désigné et risque suicidaire.",
    CNUP, saisie=vrai_faux("V Meilleur fonctionnement que la schizophrénie | Fonctionnement plus altéré que la schizophrénie", "V Passage à l’acte hétéro-agressif possible | Passage à l’acte hétéro-agressif inconnu", "V Faible conscience du trouble | Forte conscience du trouble")))
C(Carte("tdpe-a-pro2", "065-03", "complications", "Trouble délirant : risque", "unique", 3,
    "Délire de persécution persistant : risque majeur ?",
    ["Passage à l’acte contre le persécuteur"],
    ["Victime", "Violence"],
    "Risque",
    "Le patient persécuté peut devenir persécuteur : risque de passage à l’acte hétéro-agressif contre un persécuteur désigné, à évaluer à chaque consultation.",
    CNUP, saisie=unique("+Passage à l’acte contre le persécuteur", "Démence rapide", "Suicide du persécuteur", "Syndrome malin")))
C(Carte("tdpe-a-pec1", "065-08", "prises-en-charge", "Trouble délirant : prise en charge", "multiple", 3,
    "Délire paranoïaque chronique : comment soigner ?",
    ["Alliance appuyée sur la souffrance", "Antipsychotique à faible dose", "Évaluer le risque hétéro-agressif"],
    ["Délire", "Persécuteur"],
    "Principes",
    "On construit l’alliance en s’appuyant sur la souffrance (anxiété, insomnie) plutôt que sur le délire ; antipsychotique à efficacité souvent partielle ; évaluation du risque suicidaire et de passage à l’acte contre un persécuteur désigné ; traitement des comorbidités ; prise en charge sociale.",
    CNUP, saisie=multiple("+Alliance appuyée sur la souffrance", "+Antipsychotique à faible dose", "+Évaluer le risque hétéro-agressif", "Confronter le patient à son délire", "Électroconvulsivothérapie d’emblée")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("tdpe-u2-for1", "065-06", "maladies", "Formes du trouble délirant", "match", 3,
    "Associer chaque forme de trouble délirant persistant à son thème.",
    ["Appariement"],
    ["Paranoïa", "Délire"],
    "Thèmes",
    "Trouble délirant persistant (paranoïaque) : délire de jalousie (risque de violence conjugale), érotomanie (phases d’espoir, de dépit puis de rancune), délire de revendication (quérulence : multiplie les procédures judiciaires), délire de relation des sensitifs (persécution vécue sur un mode dépressif), délire de filiation.",
    CNUP, saisie=appariement(("Érotomanie", "Conviction d’être aimé"), ("Quérulence", "Procès multiples"), ("Jalousie", "Infidélité supposée du conjoint"), ("Sensitif", "Humiliation et persécution vécues"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("tdpe-w2-sem1", "065-04", "signes", "Analyse sémiologique d’un délire", "match", 2,
    "Associer chaque axe d’analyse d’un délire à son exemple.",
    ["Appariement"],
    ["Psychose", "Conviction"],
    "Analyse",
    "Analyse sémiologique d’un syndrome délirant : thèmes (persécution, jalousie, érotomanie, mégalomanie), mécanismes (intuitif, interprétatif, hallucinatoire, imaginatif), structure (systématisée ou non), adhésion, retentissement (passages à l’acte, procédures judiciaires). Dans le trouble délirant persistant, délire systématisé avec conservation du fonctionnement hors du thème.",
    CNUP, saisie=appariement(("Thème", "Persécution"), ("Mécanisme", "Interprétatif"), ("Structure", "Systématisé"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("tdpe-x2-dd1", "065-07", "maladies", "Différentiels des troubles délirants", "match", 3,
    "Associer chaque situation au diagnostic évoqué.",
    ["Appariement"],
    ["Psychose", "Délire"],
    "Distinction",
    "Diagnostics différentiels : délire congruent à l’humeur (trouble de l’humeur avec caractéristiques psychotiques), symptômes négatifs (schizophrénie), conviction sur un défaut physique (trouble dysmorphique corporel), hallucinations visuelles et fluctuations chez le sujet âgé (démence à corps de Lewy) ; examen et imagerie cérébrale indispensables chez le sujet âgé.",
    CNUP, saisie=appariement(("Délire congruent à l’humeur", "Dépression ou manie psychotique"), ("Symptômes négatifs", "Schizophrénie"), ("Défaut physique imaginaire", "Trouble dysmorphique corporel"), ("Hallucinations visuelles et fluctuations", "Démence à corps de Lewy"))))

# --- couverture 2026-12 (vague 36) ---

# --- couverture 2026-12 (vague 41) ---
C(Carte("tdpe-i3-del1", "065-04", "signes", "Syndrome délirant : analyse", "match", 2,
    "Associer chaque critère d’analyse d’un délire à son contenu",
    ["Appariement"],
    ["Psychose", "Délire"],
    "Analyse",
    "Analyse sémiologique d’un syndrome délirant : thème (persécution, jalousie, mégalomanie), mécanisme (interprétatif, hallucinatoire, intuitif, imaginatif), organisation (systématisé avec organisation logique, ou non systématisé), adhésion, retentissement émotionnel et comportemental (passages à l’acte, procédures judiciaires).",
    CNUP, saisie=appariement(("Thème", "Jalousie"), ("Mécanisme", "Interprétatif"), ("Systématisation", "Organisation logique"), ("Retentissement", "Passages à l’acte"))))
C(Carte("tdpe-i3-form1", "065-06", "maladies", "Trouble délirant persistant : formes", "match", 3,
    "Associer chaque forme de trouble délirant à sa caractéristique",
    ["Appariement"],
    ["Psychose", "Délire"],
    "Formes",
    "Trouble délirant persistant : jalousie (risque de violence conjugale, passage à l’acte hétéroagressif), érotomanie, quérulence (multiplie les procédures judiciaires), délire de relation des sensitifs (persécution vécue sur un mode dépressif), syndrome d’Ekbom (infestation parasitaire) ; patients souvent de rang social élevé, bien insérés.",
    DSM, saisie=appariement(("Délire de jalousie", "Violence conjugale"), ("Quérulence", "Procédures judiciaires multiples"), ("Délire des sensitifs", "Persécution vécue sur un mode dépressif"), ("Syndrome d’Ekbom", "Infestation parasitaire"))))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-065-01", "065-04", "signes", "Délire", "unique", 7,
    "Délire : quel mécanisme repose sur une perception sans objet ?",
    ["Hallucinatoire"],
    ["Voix commentant les actes", "Schizophrénie"],
    "Sémiologie",
    "Interprétatif : perception juste, sens faux.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 65 Trouble délirant persistant", "https://www.asso-aesp.fr"), saisie=unique("+Hallucinatoire", "Interprétatif", "Démonstratif", "Intuitif")))
C(Carte("v70-065-02", "065-06", "signes", "Délire", "unique", 7,
    "Délire hypocondriaque d’infestation cutanée par des parasites : quel syndrome ?",
    ["Ekbom"],
    ["Boîte d’allumettes remplie de débris", "Sujet âgé seul"],
    "Diagnostic",
    "Cocaïne et carence à écarter.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 65 Trouble délirant persistant", "https://www.asso-aesp.fr"), saisie=unique("+Ekbom", "Cotard", "Capgras", "Clérambault")))
C(Carte("v70-065-03", "065-08", "medicaments", "Troubles délirants persistants", "unique", 7,
    "Trouble délirant : pourquoi éviter de contredire frontalement ?",
    ["Rupture de l’alliance"],
    ["Persécuteur désigné", "Écoute neutre"],
    "Traitement",
    "Ne pas valider non plus.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 65 Trouble délirant persistant", "https://www.asso-aesp.fr"), saisie=unique("+Rupture de l’alliance", "Effet épileptogène", "Hallucination immédiate", "Risque de surdosage")))
C(Carte("v71-065-01", "065-06", "signes", "Érotomanie", "unique", 7,
    "Délire érotomaniaque : quelle est la première phase de son évolution ?",
    ["Espoir"],
    ["Conviction d’être aimé", "Personne souvent de rang supérieur"],
    "Phase",
    "L’évolution classique suit trois phases : espoir, dépit, puis rancune, avec un risque de passage à l’acte lors des deux dernières.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 65 Trouble délirant persistant", "https://www.asso-aesp.fr"), saisie=unique("+Espoir", "Rancune", "Dépit", "Indifférence")))
C(Carte("v71-065-02", "065-06", "maladies", "Délire et entourage", "unique", 8,
    "Conjoint qui adopte les idées du patient puis guérit une fois séparé : quel trouble ?",
    ["Folie à deux"],
    ["Relation étroite", "Sujet dominant"],
    "Trouble",
    "Aussi appelée délire partagé : un proche influençable adhère au délire du sujet dominant. La séparation suffit souvent.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 65 Trouble délirant persistant", "https://www.asso-aesp.fr"), saisie=unique("+Folie à deux", "Érotomanie", "Syndrome de Capgras", "Trouble factice")))
C(Carte("v71-065-03", "065-07", "etiologies", "Délire tardif", "unique", 6,
    "Premier délire après 60 ans : quel examen d’imagerie demander ?",
    ["IRM cérébrale"],
    ["Cause organique", "Bilan cognitif associé"],
    "Imagerie",
    "Un délire tardif fait chercher une démence, une tumeur, une cause vasculaire ou iatrogène avant de conclure à un trouble psychiatrique.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 65 Trouble délirant persistant", "https://www.asso-aesp.fr"), saisie=unique("+IRM cérébrale", "Scanner thoracique", "Échographie cardiaque", "Scintigraphie osseuse")))
C(Carte("v71-065-04", "065-07", "etiologies", "Délire et toxiques", "unique", 6,
    "Délire de persécution d’un homme jeune sous stimulants : quel toxique suspecter ?",
    ["Cocaïne"],
    ["Mydriase, tachycardie", "Dépistage urinaire"],
    "Toxique",
    "Cocaïne et amphétamines donnent des délires de persécution qui cèdent en quelques jours d’abstinence.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 65 Trouble délirant persistant", "https://www.asso-aesp.fr"), saisie=unique("+Cocaïne", "Héroïne", "Tabac", "Caféine")))
C(Carte("v71-065-05", "065-07", "imagerie", "Délire tardif", "unique", 5,
    "Délire inaugural à 67 ans : quel examen cherche une lésion ?",
    ["IRM cérébrale"],
    ["Démence, tumeur", "Bilan organique"],
    "Examen",
    "On ajoute un bilan biologique et une évaluation des fonctions cognitives.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 65 Trouble délirant persistant", "https://www.asso-aesp.fr"), saisie=unique("+IRM cérébrale", "Radiographie du crâne", "Doppler carotidien", "Scintigraphie thyroïdienne")))
C(Carte("v71-065-06", "065-07", "etiologies", "Toxique et délire", "unique", 5,
    "Sensation d’insectes sous la peau et persécution : quel stimulant ?",
    ["Cocaïne"],
    ["Hallucinations tactiles", "Mydriase"],
    "Toxique",
    "Le délire cède en général à l’arrêt. La toxicologie urinaire aide au diagnostic.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 65 Trouble délirant persistant", "https://www.asso-aesp.fr"), saisie=unique("+Cocaïne", "Héroïne", "Cannabidiol", "Alcool à faible dose")))
C(Carte("v71-065-07", "065-04", "signes", "Un message dans le silence", "unique", 1,
    "Entendre un ordre dans le silence et y croire : quel mécanisme délirant ?",
    ["Hallucinatoire"],
    ["Voix, visions, odeurs", "Fréquent dans la schizophrénie"],
    "Mécanisme",
    "Les voix peuvent être acoustiques ou purement psychiques.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 65 Trouble délirant persistant", "https://www.asso-aesp.fr"), saisie=unique("+Hallucinatoire", "Interprétatif", "Imaginatif", "Intuitif")))
C(Carte("v71-065-08", "065-07", "maladies", "Triste et persuadé d’être ruiné", "unique", 3,
    "Idée délirante de ruine chez un patient mélancolique : quel diagnostic ?",
    ["Épisode dépressif avec caractéristiques psychotiques"],
    ["Congruence à l’humeur", "Suicide"],
    "Diagnostic",
    "C’est un diagnostic différentiel du trouble délirant persistant.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 65 Trouble délirant persistant", "https://www.asso-aesp.fr"), saisie=unique("+Épisode dépressif avec caractéristiques psychotiques", "Trouble délirant persistant", "Bouffée délirante", "Trouble schizotypique")))
C(Carte("v71-065-09", "065-07", "etiologies", "Des insectes sous la peau", "unique", 3,
    "Persécution et sensation d’insectes cutanés : quelle intoxication chercher ?",
    ["Une intoxication à la cocaïne"],
    ["Mydriase", "Tachycardie"],
    "Intoxication",
    "Un trouble neurocognitif débutant est l’autre piège après 60 ans.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 65 Trouble délirant persistant", "https://www.asso-aesp.fr"), saisie=unique("+Une intoxication à la cocaïne", "Une intoxication au paracétamol", "Une intoxication au plomb", "Une intoxication au fer")))
C(Carte("v71-065-10", "065-06", "maladies", "À deux dans l’erreur", "unique", 7,
    "Des sœurs recluses, même conviction, l’une guérit loin de l’autre : quel syndrome ?",
    ["Une folie à deux"],
    ["Lasègue et Falret", "Séparation"],
    "Syndrome",
    "Le sujet inducteur est malade, l’induit s’améliore avec l’éloignement.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 65 Trouble délirant persistant", "https://www.asso-aesp.fr"), saisie=unique("+Une folie à deux", "Une schizophrénie débutante", "Une hystérie collective", "Une mythomanie")))
C(Carte("v71-065-11", "065-08", "complications", "Avoir raison trop vite", "unique", 7,
    "Paranoïaque : que risque le médecin qui réfute ses idées point par point ?",
    ["Rupture de l’alliance"],
    ["Écoute neutre", "Souffrance reconnue"],
    "Risque",
    "On reconnaît la souffrance sans valider l’idée.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 65 Trouble délirant persistant", "https://www.asso-aesp.fr"), saisie=unique("+Rupture de l’alliance", "Virage maniaque", "État catatonique", "Sédation excessive")))
C(Carte("v71-065-12", "065-02", "signes", "Des voix discrètes", "unique", 3,
    "Trouble délirant : à quelles hallucinations peut-on s’attendre ?",
    ["Rares et liées au thème"],
    ["Peu intenses", "Fonctionnement préservé"],
    "Hallucinations",
    "Si elles dominent, on pense à une schizophrénie.",
    ("American Psychiatric Association · DSM-5-TR, Delusional disorder (2022)", "https://www.psychiatry.org"), saisie=unique("+Rares et liées au thème", "Permanentes et bizarres", "Visuelles et colorées", "Hypnagogiques et joyeuses")))
