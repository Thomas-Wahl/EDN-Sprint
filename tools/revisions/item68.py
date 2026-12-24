"""Item 68 · Troubles du comportement de l’enfant et de l’adolescent."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNUP = ("Collège national des universitaires de psychiatrie · Référentiel, item 68 Troubles du comportement de l’enfant et de l’adolescent", "https://www.asso-aesp.fr")
HAS = ("HAS · Trouble des conduites chez l’enfant et l’adolescent (2021)", "https://www.has-sante.fr")

LOT = Lot(items=[68], theme={68: "psy"}, icone={68: "child"}, etiquette={68: "Troubles du comportement de l’enfant"})
C = LOT.cartes.append

C(Carte("tcea-adolescence", "68-01", "signes", "Adolescence normale", "sort", 1,
    "Comportement habituel de l’adolescence ou signe d’alerte ?",
    ["Repli total et déscolarisation : alerte"],
    ["Opposition", "Changement brutal"],
    "Rupture",
    "L’adolescence normale associe des remaniements physiques (puberté), psychiques et sociaux : quête d’autonomie et d’identité, opposition modérée aux parents, importance du groupe de pairs, fluctuations de l’humeur, prises de risque limitées, expérimentation possible de substances. Signes d’alerte : rupture avec le fonctionnement antérieur, repli et isolement, déscolarisation, chute brutale des résultats, conduites à risque répétées, consommation régulière, violence, idées suicidaires, troubles alimentaires.",
    CNUP, saisie=tri("Normal", "Alerte", a=["Opposition modérée aux parents", "Importance du groupe de pairs", "Fluctuations de l’humeur"], b=["Déscolarisation", "Repli et isolement", "Idées suicidaires"])))
C(Carte("tcea-definition", "68-02", "maladies", "Troubles du comportement", "match", 2,
    "Associez chaque trouble du comportement à sa caractéristique.",
    ["Trouble des conduites → violation des droits d’autrui"],
    ["Opposition", "Hyperactivité"],
    "Définitions",
    "Troubles du comportement de l’enfant et de l’adolescent : trouble oppositionnel avec provocation (humeur colérique, irritable, comportement querelleur, provocateur, vindicatif envers les adultes, au moins 6 mois), trouble des conduites (violation répétée des droits d’autrui et des normes sociales : agressions, destruction de biens, vols, fugues, au moins 12 mois), trouble déficit de l’attention avec ou sans hyperactivité (TDAH), trouble explosif intermittent. Comorbidités fréquentes (TDAH, troubles des apprentissages, dépression, usage de substances).",
    HAS, saisie=appariement(("Trouble oppositionnel avec provocation", "Provocation envers les adultes"), ("Trouble des conduites", "Violation des droits d’autrui"), ("TDAH", "Inattention et impulsivité"))))
C(Carte("tcea-fdr", "68-03", "etiologies", "Facteurs de risque", "multi", 2,
    "Facteurs de risque de troubles du comportement chez l’enfant ?",
    ["Maltraitance"],
    ["Familial", "Tempérament"],
    "Multifactoriel",
    "Facteurs de risque : individuels (sexe masculin, tempérament difficile, TDAH, troubles des apprentissages ou du langage, prématurité, exposition prénatale à l’alcool ou au tabac), familiaux (maltraitance, négligence, violences conjugales, pratiques éducatives incohérentes ou punitives, psychopathologie parentale, conduites antisociales des parents), sociaux (précarité, pairs déviants, échec scolaire). Facteurs protecteurs : lien d’attachement sécure, soutien social, réussite scolaire.",
    HAS, saisie=multiple("+Maltraitance", "+Violences conjugales", "+TDAH", "+Pratiques éducatives incohérentes", "Enfant unique", "Fratrie nombreuse et unie")))
C(Carte("tcea-diagnostic", "68-04", "signes", "Diagnostic positif", "truefalse", 2,
    "Vrai ou faux sur le diagnostic d’un trouble du comportement de l’enfant ?",
    ["Persistance et retentissement nécessaires"],
    ["Plusieurs milieux", "Durée"],
    "Retentissement",
    "Diagnostic clinique : comportements persistants (au moins 6 mois pour le trouble oppositionnel, 12 mois pour le trouble des conduites), excessifs pour l’âge et le niveau de développement, observés dans plusieurs milieux (famille, école), avec retentissement sur le fonctionnement scolaire, familial et social. Recueil auprès de l’enfant, des parents et de l’école (questionnaires), examen somatique, recherche de comorbidités (TDAH, dépression, troubles du langage, déficience intellectuelle) et de maltraitance. Une crise isolée ne suffit pas.",
    HAS, saisie=vrai_faux("V Les troubles sont observés dans plusieurs milieux | Les troubles sont limités à un milieu", "V Une maltraitance doit être recherchée | La maltraitance n’a pas à être recherchée", "F Une colère isolée suffit au diagnostic | Les troubles doivent être persistants", "F L’avis de l’école est inutile | L’avis de l’école est utile")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "tcea-definition": "edn-068-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("tcea-w-diag", "68-04", "signes", "Diagnostic des troubles du comportement", "single", 6,
    "Enfant défiant, colérique, contestant l’adulte depuis 6 mois, sans violence grave : diagnostic ?",
    ["Trouble oppositionnel avec provocation"],
    ["Adulte", "Opposition", "Durée"],
    "Défi",
    "Trouble oppositionnel avec provocation : colère, opposition et défi envers l’adulte ≥ 6 mois. Trouble des conduites : violation des droits d’autrui (agressions, destructions, vols).",
    CNUP, saisie=unique("+Trouble oppositionnel avec provocation", "Trouble des conduites", "TDAH", "Trouble du spectre de l’autisme sans déficit intellectuel")))
C(Carte("tcea-w-ado", "68-01", "signes", "Adolescence normale", "single", 6,
    "Adolescent, conflits avec ses parents, bons résultats et amis : interprétation ?",
    ["Adolescence normale"],
    ["Autonomisation", "Pairs", "Scolarité préservée"],
    "Pas de rupture",
    "Adolescence normale : conflits avec les parents, besoin d’autonomie, investissement des pairs, variations d’humeur. Alerte : rupture scolaire, isolement, conduites à risque répétées, idées suicidaires.",
    CNUP, saisie=unique("+Adolescence normale", "Trouble des conduites", "Épisode dépressif", "Trouble de la personnalité borderline débutant")))
C(Carte("tcea-w-def", "68-02", "signes", "Définition des troubles du comportement", "single", 6,
    "Critère distinguant un trouble du comportement d’une conduite normale de l’enfant ?",
    ["Retentissement fonctionnel durable"],
    ["Durée", "Scolarité", "Famille"],
    "Impact",
    "Trouble du comportement : comportements inadaptés persistants (≥ 6 mois) avec retentissement sur la scolarité, la famille ou la socialisation, excédant ce qui est attendu pour l’âge.",
    HAS, saisie=unique("+Retentissement fonctionnel durable", "Crise isolée", "Âge de l’enfant", "Plainte des enseignants lors d’un trimestre")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("tcea-f-def1", "068-02", "maladies", "Trouble oppositionnel", "single", 6,
    "Enfant, colères fréquentes, défie l’adulte, refuse les règles depuis {7-12} mois : trouble ?",
    ["Trouble oppositionnel avec provocation"],
    ["Défi", "Colères"],
    "Diagnostic",
    "Troubles du comportement : comportements inadaptés persistants avec retentissement fonctionnel ; trouble oppositionnel avec provocation (colère, défi, ≥ 6 mois), trouble des conduites (violation des droits d’autrui et des règles), trouble explosif intermittent, souvent associés à un TDAH.",
    CNUP, saisie=unique("+Trouble oppositionnel avec provocation", "Trouble des conduites", "Trouble du spectre autistique", "Épisode dépressif")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("tcea-e-ado1", "068-01", "signes", "Adolescence : substances", "single", 4,
    "Adolescent ayant essayé l’alcool une fois en soirée : interprétation ?",
    ["Expérimentation possible"],
    ["Normal", "Prise de risque", "Limitée"],
    "Interprétation",
    "L’adolescence normale associe remaniements physiques et psychiques, conflits avec les parents, prises de risque limitées et expérimentation possible de substances ; alerte si repli, déscolarisation, usage régulier.",
    CNUP, saisie=unique("+Expérimentation possible", "Dépendance installée", "Trouble des conduites", "Trouble bipolaire")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("tcea-n-dg1", "068-04", "maladies", "Trouble oppositionnel", "single", 4,
    "Trouble oppositionnel avec provocation : durée minimale ?",
    ["6 mois"],
    ["Défi", "Adulte"],
    "Durée",
    "Trouble oppositionnel avec provocation : humeur colérique, défi envers l’adulte, esprit vindicatif ≥ 6 mois. Trouble des conduites : violation des droits d’autrui et des normes sociales ≥ 12 mois. Diagnostic clinique : recueil auprès de l’enfant, des parents et de l’école, selon le niveau de développement, avec retentissement sur le fonctionnement scolaire ; examen somatique.",
    CNUP, saisie=unique("+6 mois", "2 semaines", "1 mois", "5 ans")))
C(Carte("tcea-n-dg2", "068-04", "maladies", "Trouble des conduites", "single", 5,
    "Violation répétée des droits d’autrui chez un adolescent : diagnostic ?",
    ["Trouble des conduites"],
    ["Normes", "12 mois"],
    "Diagnostic",
    "Le trouble des conduites associe violation des droits d’autrui et des normes sociales (agressions, destructions, vols, fugues) depuis au moins 12 mois.",
    HAS, saisie=unique("+Trouble des conduites", "Trouble oppositionnel", "TDAH", "Trouble anxieux")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("tcea-l-fdr1", "068-03", "etiologies", "Troubles des conduites : facteurs de risque", "multiple", 3,
    "Troubles des conduites : facteurs prénatals et familiaux ?",
    ["Exposition prénatale à l’alcool", "Conduites antisociales des parents", "Tempérament difficile"],
    ["Enfant", "Environnement"],
    "Facteurs",
    "Facteurs de risque : sexe masculin, tempérament difficile, TDAH, exposition prénatale à l’alcool ou au tabac, conduites antisociales des parents, maltraitance, discipline incohérente, précarité. Facteur protecteur : lien d’attachement sécure.",
    CNUP, saisie=multiple("+Exposition prénatale à l’alcool", "+Conduites antisociales des parents", "+Tempérament difficile", "Lien d’attachement sécure", "Sexe féminin")))
C(Carte("tcea-l-fdr2", "068-03", "etiologies", "Facteur protecteur", "unique", 3,
    "Troubles des conduites : facteur protecteur ?",
    ["Attachement sécure"],
    ["Enfant", "Parents"],
    "Protection",
    "Un lien d’attachement sécure est protecteur ; les facteurs de risque sont le sexe masculin, le tempérament difficile, l’exposition prénatale à l’alcool et les conduites antisociales des parents.",
    HAS, saisie=unique("+Attachement sécure", "Sexe masculin", "Discipline incohérente", "Tabagisme pendant la grossesse")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("tcea-s2-ado1", "068-01", "signes", "Adolescence normale ou pathologique", "match", 3,
    "Associer chaque signe au caractère normal ou d’alerte à l’adolescence.",
    ["Appariement"],
    ["Adolescent", "Développement"],
    "Repères",
    "L’adolescence normale associe remaniements physiques, quête d’autonomie, conflits avec les parents, prises de risque limitées, fluctuations de l’humeur. Signaux d’alerte : rupture avec le fonctionnement antérieur, chute brutale des résultats scolaires, isolement, conduites à risque répétées, idées suicidaires.",
    CNUP, saisie=appariement(("Conflits avec les parents", "Normal"), ("Chute brutale des résultats", "Alerte scolaire"), ("Conduites à risque répétées", "Alerte comportementale"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("tcea-u2-tc1", "068-02", "maladies", "Troubles du comportement de l’enfant", "match", 3,
    "Associer chaque trouble du comportement de l’enfant à sa description.",
    ["Appariement"],
    ["Enfant", "Conduite"],
    "Définitions",
    "Trouble oppositionnel avec provocation : humeur colérique, comportement querelleur ou provocateur, esprit vindicatif, depuis au moins 6 mois. Trouble des conduites : violation répétée des droits d’autrui et des normes sociales (agressions, destructions, vols). Trouble explosif intermittent : accès de colère impulsifs disproportionnés. TDAH souvent associé.",
    CNUP, saisie=appariement(("Opposition avec provocation", "Colère et provocation envers l’adulte"), ("Trouble des conduites", "Violation des droits d’autrui"), ("Explosif intermittent", "Accès de rage impulsifs"))))

# --- couverture 2026-12 (vague 35) ---
C(Carte("tcea-c3-toc1", "068-04", "signes", "Troubles du comportement : durée", "match", 2,
    "Trouble de l’enfant et durée minimale : appariez.",
    ["Appariement"],
    ["Enfant", "Comportement"],
    "Durée",
    "Trouble oppositionnel avec provocation : colère, défi envers l’adulte ≥ 6 mois ; trouble des conduites : violation répétée des droits d’autrui et des normes sociales ≥ 12 mois ; avec retentissement sur le fonctionnement scolaire, familial ; recueil auprès de l’enfant, des parents et de l’école ; en tenant compte du niveau de développement.",
    CNUP, saisie=appariement(("Trouble oppositionnel avec provocation", "Au moins 6 mois"), ("Trouble des conduites", "Au moins 12 mois"), ("Trouble de l’adaptation", "Moins de 6 mois après le stress"))))

# --- couverture 2026-12 (vague 36) ---
C(Carte("tcea-d3-top1", "068-02", "signes", "Trouble oppositionnel", "multiple", 2,
    "Trouble oppositionnel avec provocation : critères ?",
    ["Humeur colérique", "Comportement querelleur", "Depuis au moins 6 mois"],
    ["Enfant", "Alimentation"],
    "Critères",
    "Troubles du comportement de l’enfant : trouble oppositionnel avec provocation (depuis au moins 6 mois : humeur colérique, comportement querelleur ou provocateur, esprit vindicatif), trouble des conduites (violation des droits d’autrui et des normes sociales : agressions, destruction de biens, vols, fugues), souvent associés au trouble déficit de l’attention avec hyperactivité.",
    CNUP, saisie=multiple("+Humeur colérique", "+Comportement querelleur", "+Depuis au moins 6 mois", "Destruction de biens", "Durée de 1 semaine")))
C(Carte("tcea-d3-ado1", "068-01", "signes", "Adolescence : signes d’alerte", "multiple", 2,
    "Adolescence : signes d’alerte ?",
    ["Rupture avec le fonctionnement antérieur", "Consommation régulière", "Troubles alimentaires"],
    ["Adolescent", "Alimentation"],
    "Alerte",
    "Adolescence : processus normal avec besoin d’autonomie, conflits, prises de risque limitées, quête d’autonomie ; signes d’alerte : rupture avec le fonctionnement antérieur, repli, déscolarisation, consommation régulière de toxiques, idées suicidaires, troubles alimentaires.",
    CNUP, saisie=multiple("+Rupture avec le fonctionnement antérieur", "+Consommation régulière", "+Troubles alimentaires", "Conflits avec les parents", "Recherche d’autonomie")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("tcea-e3-prot1", "068-03", "etiologies", "Troubles des conduites : protecteurs", "multiple", 2,
    "Troubles des conduites de l’enfant : facteurs protecteurs ?",
    ["Attachement sécure", "Parentalité cohérente", "Réussite scolaire"],
    ["Enfant", "Comportement"],
    "Protecteurs",
    "Facteurs de risque des troubles du comportement : individuels (tempérament difficile, TDAH, exposition prénatale à l’alcool ou au tabac), familiaux (maltraitance, carences éducatives, violences, psychopathologie parentale), sociaux (précarité, pairs déviants) ; protecteurs : attachement sécure, parentalité cohérente, réussite scolaire, soutien social.",
    CNUP, saisie=multiple("+Attachement sécure", "+Parentalité cohérente", "+Réussite scolaire", "Exposition aux écrans violents", "Négligence parentale")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("tcea-j3-ado1", "068-01", "signes", "Adolescence normale", "truefalse", 2,
    "Adolescence normale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Adolescent", "Identité"],
    "Normal",
    "L’adolescence normale associe des remaniements physiques, psychiques et relationnels : quête d’autonomie et d’identité, conflits modérés, prises de risque limitées ; signes d’alerte : chute brutale des résultats scolaires, isolement, violence, conduites à risque répétées.",
    CNUP, saisie=vrai_faux("V Quête d’autonomie normale | Quête d’autonomie pathologique", "V Chute brutale des résultats : signe d’alerte | Chute brutale des résultats : banale", "F Violence répétée habituelle à cet âge | Violence répétée : signe d’alerte")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("tcea-k3-tc1", "068-04", "scores", "Troubles du comportement de l’enfant", "match", 2,
    "Associer chaque trouble à sa caractéristique",
    ["Appariement"],
    ["Enfant", "Conduite"],
    "Diagnostic",
    "Trouble oppositionnel avec provocation : humeur colérique, défi envers l’adulte ≥ 6 mois ; trouble des conduites : violation répétée des droits d’autrui et des normes sociales ≥ 12 mois ; diagnostic en tenant compte du niveau de développement, avec retentissement sur le fonctionnement scolaire ; recueil auprès de l’enfant, des parents et de l’école, examen somatique.",
    CNUP, saisie=appariement(("Trouble oppositionnel avec provocation", "Défi envers l’adulte pendant 6 mois"), ("Trouble des conduites", "Violation des droits d’autrui pendant 12 mois"), ("TDAH", "Inattention et hyperactivité avant 12 ans"))))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-068-01", "068-04", "signes", "Trouble des conduites", "unique", 7,
    "Trouble des conduites : quel signe précoce est de mauvais pronostic ?",
    ["Cruauté envers les animaux"],
    ["Absence de remords", "Début avant 10 ans"],
    "Sémiologie",
    "Risque de personnalité antisociale à l’âge adulte.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 68 Troubles du comportement de l’enfant et de l’adolescent", "https://www.asso-aesp.fr"), saisie=unique("+Cruauté envers les animaux", "Énurésie isolée", "Colères à 2 ans", "Peur du noir")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-068-02", "068-01", "signes", "Adolescence", "unique", 7,
    "Adolescence : quel changement de sommeil est normal ?",
    ["Retard de phase"],
    ["Se couche et se lève tard", "Mélatonine décalée"],
    "Sémiologie",
    "Besoin : 9 heures.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 68 Troubles du comportement de l’enfant et de l’adolescent", "https://www.asso-aesp.fr"), saisie=unique("+Retard de phase", "Insomnie totale", "Sommeil polyphasique", "Avance de phase")))
C(Carte("v70-068-03", "068-02", "maladies", "Troubles du comportement", "unique", 7,
    "Enfant : vols, bagarres, cruauté envers les animaux : quel trouble ?",
    ["Trouble des conduites"],
    ["Droits d’autrui bafoués", "Risque antisocial"],
    "Diagnostic",
    "Plus grave que l’opposition simple.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 68 Troubles du comportement de l’enfant et de l’adolescent", "https://www.asso-aesp.fr"), saisie=unique("+Trouble des conduites", "TDAH", "Trouble oppositionnel", "Dyslexie")))
C(Carte("v71-068-01", "068-04", "prises-en-charge", "Trouble des conduites", "unique", 6,
    "Trouble des conduites de l’enfant : quel traitement en première intention ?",
    ["Guidance parentale"],
    ["Psychosocial", "Avec l’école"],
    "Prise en charge",
    "Programmes d’aide à la parentalité, thérapie familiale et lien avec l’école passent avant tout médicament.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 68 Troubles du comportement de l’enfant et de l’adolescent", "https://www.asso-aesp.fr"), saisie=unique("+Guidance parentale", "Méthylphénidate", "Rispéridone", "Placement")))
C(Carte("v71-068-02", "068-02", "maladies", "Irritabilité de l’enfant", "unique", 7,
    "Colères extrêmes et irritabilité permanente avant 10 ans : quel diagnostic du DSM-5 ?",
    ["Dysrégulation d’humeur explosive"],
    ["Trois accès par semaine", "Depuis un an"],
    "Diagnostic",
    "Créé pour éviter le surdiagnostic de trouble bipolaire chez l’enfant. L’irritabilité est continue, sans épisodes.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 68 Troubles du comportement de l’enfant et de l’adolescent", "https://www.asso-aesp.fr"), saisie=unique("+Dysrégulation d’humeur explosive", "Trouble bipolaire", "Schizophrénie précoce", "Mutisme sélectif")))
C(Carte("v71-068-03", "068-02", "maladies", "Enfant cruel", "unique", 5,
    "Quel diagnostic désigne un enfant qui vole, frappe et torture des animaux ?",
    ["Trouble des conduites"],
    ["Droits d’autrui bafoués", "Depuis douze mois"],
    "Trouble",
    "À l’âge adulte, une partie évolue vers une personnalité antisociale.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 68 Troubles du comportement de l’enfant et de l’adolescent", "https://www.asso-aesp.fr"), saisie=unique("+Trouble des conduites", "TDAH", "Autisme", "Trouble oppositionnel")))
C(Carte("v71-068-04", "068-02", "maladies", "Colères géantes", "unique", 7,
    "Quel diagnostic du DSM-5 associe grosses colères et irritabilité constante ?",
    ["Dysrégulation d’humeur explosive"],
    ["Début avant 10 ans", "Trois colères par semaine"],
    "Diagnostic",
    "Ce diagnostic évite d’étiqueter bipolaires trop d’enfants irritables.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 68 Troubles du comportement de l’enfant et de l’adolescent", "https://www.asso-aesp.fr"), saisie=unique("+Dysrégulation d’humeur explosive", "Trouble bipolaire de l’humeur", "Trouble des conduites", "Phobie scolaire")))
C(Carte("v71-068-05", "068-02", "signes", "Normal ou trouble", "unique", 4,
    "À partir de quand le mauvais comportement d’un enfant devient-il un trouble ?",
    ["Retentissement durable"],
    ["École, famille, amis", "Plusieurs lieux"],
    "Critère",
    "Opposition à 2 ans et bouderie de l’adolescent sont normales.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 68 Troubles du comportement de l’enfant et de l’adolescent", "https://www.asso-aesp.fr"), saisie=unique("+Retentissement durable", "Première colère", "Refus d’un légume", "Pleurs du soir")))
C(Carte("v71-068-06", "068-01", "mecanismes", "Une horloge décalée", "unique", 2,
    "Un lycéen s’endort à minuit et peine à se lever : quel phénomène physiologique ?",
    ["Retard de phase"],
    ["Sécrétion tardive de mélatonine", "Écrans aggravants"],
    "Phénomène",
    "La mélatonine est sécrétée plus tard.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 68 Troubles du comportement de l’enfant et de l’adolescent", "https://www.asso-aesp.fr"), saisie=unique("+Retard de phase", "Avance de phase", "Narcolepsie", "Insomnie de maintien")))
C(Carte("v71-068-07", "068-01", "signes", "Des portes qui claquent", "unique", 1,
    "Quinze ans, disputes sur l’heure de sortie, notes stables, copains nombreux : que penser ?",
    ["Adolescence normale"],
    ["Conflits limités à la maison", "Investissements conservés"],
    "Interprétation",
    "Les investissements sont conservés.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 68 Troubles du comportement de l’enfant et de l’adolescent", "https://www.asso-aesp.fr"), saisie=unique("+Adolescence normale", "Trouble des conduites", "Dépression masquée", "Entrée dans la schizophrénie")))
C(Carte("v71-068-08", "068-01", "signes", "Une première gorgée", "unique", 2,
    "Un seul verre partagé à une fête, sans récidive : comment qualifier ce comportement ?",
    ["Expérimentation possible"],
    ["Information sans dramatiser", "Répétition à surveiller"],
    "Interprétation",
    "On informe sans dramatiser.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 68 Troubles du comportement de l’enfant et de l’adolescent", "https://www.asso-aesp.fr"), saisie=unique("+Expérimentation possible", "Alcoolodépendance", "Usage nocif", "Trouble des conduites")))
C(Carte("v71-068-09", "068-04", "maladies", "Des règles sans cesse bafouées", "unique", 1,
    "Vols, fugues, bagarres et vandalisme depuis un an à 14 ans : quel diagnostic ?",
    ["Trouble des conduites"],
    ["Droits d’autrui violés", "Durée de plus de 12 mois"],
    "Diagnostic",
    "Le trouble oppositionnel ne comporte ni vol ni agression grave.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 68 Troubles du comportement de l’enfant et de l’adolescent", "https://www.asso-aesp.fr"), saisie=unique("+Trouble des conduites", "Trouble oppositionnel avec provocation", "Trouble de l’attention", "Trouble dépressif")))
C(Carte("v71-068-10", "068-04", "prises-en-charge", "Aider les adultes d’abord", "unique", 2,
    "Enfant de 8 ans qui frappe et vole : par quoi commencer le soin ?",
    ["Guidance parentale"],
    ["Règles claires, renforcement positif", "École associée"],
    "Première étape",
    "Un médicament ne se discute qu’en cas d’échec ou d’agressivité majeure.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 68 Troubles du comportement de l’enfant et de l’adolescent", "https://www.asso-aesp.fr"), saisie=unique("+Guidance parentale", "Neuroleptique retard", "Placement immédiat", "Hospitalisation en psychiatrie")))
C(Carte("v71-068-11", "068-02", "signes", "Toujours prêt à se disputer", "unique", 2,
    "Trouble oppositionnel avec provocation : quelle attitude envers les adultes ?",
    ["Un comportement querelleur"],
    ["Défi", "Au moins 6 mois"],
    "Attitude",
    "L’humeur est colérique, sans violation grave des droits d’autrui.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 68 Troubles du comportement de l’enfant et de l’adolescent", "https://www.asso-aesp.fr"), saisie=unique("+Un comportement querelleur", "Un mutisme sélectif", "Une indifférence affective", "Une obéissance excessive")))
C(Carte("v71-068-12", "068-04", "signes", "Avant dix ans, sans remords", "unique", 7,
    "Trouble des conduites grave : quel acte précoce inquiète le plus ?",
    ["Cruauté envers les animaux"],
    ["Insensibilité", "Début avant 10 ans"],
    "Acte",
    "Le manque de remords aggrave le pronostic.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 68 Troubles du comportement de l’enfant et de l’adolescent", "https://www.asso-aesp.fr"), saisie=unique("+Cruauté envers les animaux", "Mensonge isolé", "Refus des devoirs", "Dispute avec la fratrie")))
