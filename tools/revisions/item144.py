"""Item 144 · Deuil normal et pathologique."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNUP = ("Collège national des universitaires de psychiatrie · Référentiel, item 144 Deuil normal et pathologique", "https://www.asso-aesp.fr")
DSM = ("American Psychiatric Association · DSM-5-TR, Prolonged grief disorder (2022)", "https://www.psychiatry.org")

LOT = Lot(items=[144], theme={144: "psy"}, icone={144: "mind"}, etiquette={144: "Deuil"})
C = LOT.cartes.append

C(Carte("deui-normal", "144-01", "signes", "Deuil normal et pathologique", "sort", 1,
    "Caractéristique d’un deuil normal ou d’un deuil compliqué ?",
    ["Culpabilité centrée sur le défunt : normal"],
    ["Durée", "Fonctionnement"],
    "Évolution",
    "Deuil normal : réaction attendue à la perte d’un proche, avec tristesse, pleurs, ruminations centrées sur le défunt, culpabilité limitée à ce qu’on aurait pu faire pour lui, troubles du sommeil et de l’appétit, phases (choc et déni, détresse et protestation, désorganisation, réorganisation), atténuation progressive en quelques mois, estime de soi préservée, persistance du fonctionnement. Deuil compliqué : trouble du deuil prolongé (DSM-5-TR : détresse intense et invalidante au-delà de 12 mois chez l’adulte, 6 mois chez l’enfant, nostalgie envahissante du défunt, sentiment d’identité brisée, impossibilité d’accepter la mort), épisode dépressif caractérisé, deuil traumatique (état de stress post-traumatique), idées suicidaires.",
    DSM, saisie=tri("Deuil normal", "Deuil compliqué", a=["Tristesse par vagues liées au défunt", "Estime de soi préservée", "Atténuation progressive"], b=["Détresse invalidante après 12 mois", "Dévalorisation globale de soi", "Idées suicidaires persistantes"])))
C(Carte("deui-fdr", "144-02", "etiologies", "Facteurs de risque de deuil compliqué", "multi", 2,
    "Facteurs de risque de complication du deuil ?",
    ["Mort brutale ou violente"],
    ["Mode du décès", "Vulnérabilité psychiatrique"],
    "Circonstances",
    "Facteurs de risque : liés aux circonstances (mort brutale, violente, inattendue, suicide, homicide, mort d’un enfant, corps non retrouvé, impossibilité de dire au revoir, comme lors de la pandémie de COVID-19), à la relation (dépendance ou ambivalence envers le défunt, perte d’un enfant ou d’un conjoint), à l’endeuillé (antécédents psychiatriques, dépression, deuils antérieurs non résolus, isolement social, faible soutien), aux conséquences de la perte (difficultés financières, pertes multiples).",
    CNUP, saisie=multiple("+Mort brutale ou violente", "+Décès par suicide", "+Antécédent dépressif", "+Isolement social", "Décès attendu après une longue maladie accompagnée", "Bon soutien familial")))
C(Carte("deui-pec", "144-03", "prises-en-charge", "Prise en charge du deuil", "truefalse", 1,
    "Vrai ou faux sur la prise en charge du deuil ?",
    ["Deuil normal : soutien, pas d’antidépresseur"],
    ["Benzodiazépines", "Psychothérapie"],
    "Ne pas médicaliser",
    "Deuil normal : ne pas médicaliser ; écoute, soutien, information sur le processus de deuil, mobilisation de l’entourage, associations d’endeuillés, suivi régulier par le médecin généraliste ; pas d’antidépresseur ; un hypnotique ponctuel de courte durée peut se discuter, les benzodiazépines prolongées sont à éviter (elles freinent le travail de deuil). Deuil compliqué : psychothérapie spécifique du deuil prolongé (thérapie cognitivo-comportementale), traitement d’un épisode dépressif caractérisé (antidépresseur et psychothérapie), prise en charge d’un état de stress post-traumatique, évaluation et prévention du risque suicidaire.",
    CNUP, saisie=vrai_faux("V Un deuil normal ne justifie pas d’antidépresseur | Un deuil normal justifie un antidépresseur", "V Le risque suicidaire doit être évalué en cas de deuil compliqué | Le risque suicidaire n’est pas à évaluer", "F Les benzodiazépines prolongées facilitent le deuil | Les benzodiazépines prolongées sont à éviter", "F Un endeuillé doit être adressé au psychiatre | Le médecin traitant accompagne la plupart des deuils")))
C(Carte("deui-ancien", "144-01", "methodologie", "Deuil et dépression : DSM-IV ou DSM-5", "sort", 3,
    "Règle du DSM-IV ou règle du DSM-5 et DSM-5-TR ?",
    ["Exclusion du deuil pour l’épisode dépressif : DSM-IV"],
    ["Exclusion", "Deuil prolongé"],
    "Exclusion levée",
    "DSM-IV : un épisode dépressif majeur ne pouvait pas être diagnostiqué dans les 2 mois suivant un décès (critère d’exclusion du deuil). DSM-5 (2013) : cette exclusion est supprimée ; un épisode dépressif caractérisé peut être diagnostiqué pendant un deuil si les critères sont remplis, en s’appuyant sur le jugement clinique. DSM-5-TR (2022) et CIM-11 : création du trouble du deuil prolongé (12 mois chez l’adulte dans le DSM-5-TR, 6 mois dans la CIM-11). Les durées diffèrent donc selon la classification utilisée.",
    DSM, saisie=tri("DSM-IV", "DSM-5 ou DSM-5-TR", a=["Exclusion du deuil pour la dépression", "Pas de diagnostic de dépression avant 2 mois"], b=["Dépression diagnosticable pendant le deuil", "Trouble du deuil prolongé"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "deui-fdr": "edn-144-02-v58",
    "deui-pec": "edn-144-03-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("deui-v-pec", "144-03", "prises-en-charge", "Prise en charge du deuil", "single", 5,
    "Deuil normal récent, tristesse et pleurs sans idée suicidaire : conduite ?",
    ["Soutien et réévaluation"],
    ["Écoute", "Temps", "Suivi"],
    "Pas de médicament",
    "Deuil normal : soutien, écoute, information sur le processus, réévaluation ; pas d’antidépresseur ni de benzodiazépine prolongée. Deuil compliqué (prolongé au-delà de 12 mois, dépression caractérisée, risque suicidaire) : psychothérapie spécifique, antidépresseur si épisode dépressif caractérisé.",
    CNUP, saisie=unique("+Soutien et réévaluation", "Antidépresseur d’emblée", "Hospitalisation en psychiatrie", "Benzodiazépine pendant 3 mois")))
C(Carte("deui-w-pec", "144-03", "prises-en-charge", "Prise en charge du deuil", "single", 6,
    "Deuil normal : place des benzodiazépines ?",
    ["Pas de prescription systématique"],
    ["Processus naturel", "Accompagnement", "Écoute"],
    "Médicament",
    "Deuil normal : accompagnement, écoute, information sur le processus, soutien social ; pas de psychotrope systématique (hypnotique bref possible). Deuil compliqué ou épisode dépressif : psychothérapie ± antidépresseur.",
    CNUP, saisie=unique("+Pas de prescription systématique", "Prescription d’emblée", "Benzodiazépine pour six mois", "Association benzodiazépine et antidépresseur")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("deui-f-def1", "144-01", "maladies", "Deuil traumatique", "single", 6,
    "Deuil après décès violent avec reviviscences et cauchemars : complication à rechercher ?",
    ["État de stress post-traumatique"],
    ["Mort violente", "Intrusions"],
    "Complication",
    "Deuil normal : réaction attendue à la perte d’un proche, tristesse, culpabilité centrée sur le défunt, atténuation progressive ; deuil compliqué : trouble du deuil prolongé (≥ 12 mois DSM-5-TR, ≥ 6 mois CIM-11), épisode dépressif, état de stress post-traumatique si mort violente ; les durées diffèrent selon la classification.",
    DSM, saisie=unique("+État de stress post-traumatique", "Trouble panique", "Trouble bipolaire", "Schizophrénie")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("deui-t-pec1", "144-03", "prises-en-charge", "Prise en charge du deuil", "truefalse", 4,
    "Deuil : hypnotique, antidépresseur et seuil de 12 mois ?",
    ["Évaluer"],
    ["Processus", "12 mois"],
    "Prise en charge",
    "Deuil normal : information sur le processus de deuil, suivi régulier par le médecin généraliste, un hypnotique ponctuel de courte durée peut se discuter ; pas d’antidépresseur systématique. Deuil prolongé au-delà de 12 mois : psychothérapie spécifique ; traitement d’un épisode dépressif caractérisé ; prise en charge d’un état de stress post-traumatique.",
    CNUP, saisie=vrai_faux("V Hypnotique ponctuel de courte durée possible | Benzodiazépine au long cours conseillée", "V Antidépresseur si épisode dépressif caractérisé | Antidépresseur dès le décès", "V Deuil prolongé : au-delà de 12 mois | Deuil prolongé : au-delà de 2 semaines")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("deui-u2-pat1", "144-01", "maladies", "Deuil normal ou prolongé", "match", 3,
    "Associer chaque élément au deuil normal ou au deuil prolongé.",
    ["Appariement"],
    ["Perte", "Proche"],
    "Durée",
    "Le deuil normal est une réaction attendue à la perte d’un proche : tristesse, culpabilité limitée à ce qu’on aurait pu faire pour lui, atténuation progressive. Deuil prolongé : nostalgie envahissante du défunt, sentiment d’identité brisée, détresse intense, au-delà de 12 mois chez l’adulte (6 mois chez l’enfant) selon le DSM-5-TR, 6 mois selon la CIM-11 : les durées diffèrent donc selon la classification utilisée.",
    DSM, saisie=appariement(("Culpabilité sur ce qu’on aurait pu faire", "Normal"), ("Identité brisée", "Prolongé"), ("12 mois chez l’adulte (DSM-5-TR)", "Seuil du prolongé"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("deui-x2-fdr1", "144-02", "etiologies", "Facteurs de risque de deuil compliqué", "multiple", 2,
    "Facteurs de risque de deuil compliqué ?",
    ["Mort par suicide", "Ambivalence envers le défunt", "Deuils antérieurs non résolus"],
    ["Perte", "Endeuillé"],
    "Circonstances",
    "Facteurs de risque : liés aux circonstances (mort brutale, violente, suicide, enfant, impossibilité de dire au revoir comme lors de la pandémie de COVID-19), à la relation (dépendance, ambivalence envers le défunt) et à l’endeuillé (deuils antérieurs non résolus, antécédents psychiatriques, isolement).",
    CNUP, saisie=multiple("+Mort par suicide", "+Ambivalence envers le défunt", "+Deuils antérieurs non résolus", "Décès attendu bien accompagné", "Soutien familial solide")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("deui-d3-prol1", "144-01", "maladies", "Deuil prolongé", "truefalse", 2,
    "Trouble du deuil prolongé (DSM-5-TR) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Deuil", "Perte"],
    "Deuil",
    "Le deuil normal est une réaction attendue à la perte d’un proche. Le trouble du deuil prolongé (DSM-5-TR) exige au moins 12 mois après le décès chez l’adulte (6 mois chez l’enfant), avec nostalgie envahissante du défunt ou préoccupation, et des symptômes comme impossibilité d’accepter la mort, détresse émotionnelle, sentiment de vide ; la CIM-11 retient 6 mois. Les durées diffèrent donc selon la classification utilisée.",
    DSM, saisie=vrai_faux("V Au moins 12 mois chez l’adulte | Au moins 2 mois chez l’adulte", "V Nostalgie envahissante du défunt | Tristesse transitoire", "F Même durée dans la CIM-11 | Durée de 6 mois dans la CIM-11")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("deui-e3-pro1", "144-02", "etiologies", "Deuil compliqué : facteurs liés au survivant", "multiple", 2,
    "Deuil compliqué : facteurs de risque liés à l’endeuillé ?",
    ["Isolement social", "Antécédent de dépression", "Relation de dépendance au défunt"],
    ["Perte", "Endeuillé"],
    "Facteurs",
    "Facteurs de risque de deuil compliqué : liés aux circonstances (mort brutale, violente, suicide, mort d’un enfant), à la relation (dépendance, ambivalence), à l’endeuillé (antécédents psychiatriques, dépression, isolement social, deuils antérieurs non résolus, stress concomitants).",
    CNUP, saisie=multiple("+Isolement social", "+Antécédent de dépression", "+Relation de dépendance au défunt", "Entourage soutenant", "Bonne santé mentale antérieure")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-144-01", "144-03", "signes", "Deuil", "unique", 5,
    "Entendre brièvement la voix du conjoint décédé depuis un mois : normal ?",
    ["Oui, fréquent"],
    ["Critique conservée", "Endormissement"],
    "Principe",
    "Des hallucinations fugaces du défunt, critiquées, font partie du deuil normal.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 144 Deuil normal et pathologique", "https://www.asso-aesp.fr"), saisie=unique("+Oui, fréquent", "Oui, si la famille l’entend aussi", "Non, schizophrénie", "Non, démence")))
C(Carte("v70-144-02", "144-03", "maladies", "Deuil", "unique", 5,
    "Culpabilité généralisée, idées de mort et ralentissement 3 mois après un deuil : diagnostic ?",
    ["Épisode dépressif caractérisé"],
    ["Autodépréciation", "Antidépresseur possible"],
    "Repère",
    "Ralentissement, dévalorisation et idées suicidaires dépassent le deuil : traiter comme une dépression.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 144 Deuil normal et pathologique", "https://www.asso-aesp.fr"), saisie=unique("+Épisode dépressif caractérisé", "Deuil normal", "Trouble de l’adaptation", "Anxiété généralisée")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-144-03", "144-03", "complications", "Deuil", "unique", 5,
    "Douleur thoracique après l’annonce d’un décès, coronaires normales : quel diagnostic ?",
    ["Tako-tsubo"],
    ["Femme ménopausée", "Apex ballonisé"],
    "Complication",
    "Cardiomyopathie de stress, réversible en quelques semaines.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 144 Deuil normal et pathologique", "https://www.asso-aesp.fr"), saisie=unique("+Tako-tsubo", "Péricardite", "Dissection aortique", "Embolie pulmonaire")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-144-04", "144-01", "signes", "Deuil", "unique", 7,
    "Deuil prolongé de l’enfant : à partir de quelle durée ?",
    ["6 mois"],
    ["Deux fois moins que l’adulte", "Nostalgie intense"],
    "Repère",
    "Chez l’adulte, le DSM-5-TR exige 12 mois.",
    ("American Psychiatric Association · DSM-5-TR, Prolonged grief disorder (2022)", "https://www.psychiatry.org"), saisie=unique("+6 mois", "1 mois", "3 ans", "2 semaines")))
C(Carte("v70-144-05", "144-03", "prises-en-charge", "Deuil", "unique", 7,
    "Annoncer un décès à un jeune enfant : quelle phrase éviter ?",
    ["« Il s’est endormi »"],
    ["Mots clairs", "Peur du coucher"],
    "Prise en charge",
    "Les métaphores créent confusion et angoisse.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 144 Deuil normal et pathologique", "https://www.asso-aesp.fr"), saisie=unique("+« Il s’est endormi »", "« Il est mort »", "« Tu peux poser des questions »", "« Ce n’est pas ta faute »")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-144-06", "144-01", "signes", "Deuil", "unique", 7,
    "Deuil normal : que devient l’estime de soi ?",
    ["Conservée"],
    ["Tristesse par vagues", "Dépression : dévalorisation"],
    "Sémiologie",
    "Capacité de plaisir intermittente.",
    ("American Psychiatric Association · DSM-5-TR, Prolonged grief disorder (2022)", "https://www.psychiatry.org"), saisie=unique("+Conservée", "Effondrée", "Exaltée", "Oscillante par cycles")))
C(Carte("v70-144-07", "144-01", "signes", "Deuil", "unique", 7,
    "Endeuillé qui entend un instant la voix du défunt : que penser ?",
    ["Phénomène normal"],
    ["Critique conservée", "Fréquent les premiers mois"],
    "Sémiologie",
    "Alarmant si injonctions suicidaires.",
    ("American Psychiatric Association · DSM-5-TR, Prolonged grief disorder (2022)", "https://www.psychiatry.org"), saisie=unique("+Phénomène normal", "Schizophrénie", "Démence", "Délire chronique")))
C(Carte("v71-144-01", "144-02", "maladies", "Deuil périnatal", "unique", 7,
    "Mort fœtale in utero : quel professionnel associer pour accompagner les parents ?",
    ["Psychologue de maternité"],
    ["Rencontre possible avec l’enfant", "Rituels"],
    "Accompagnement",
    "Voir l’enfant, le nommer et garder des traces est proposé, jamais imposé. Un suivi psychologique est offert aux deux parents.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 144 Deuil normal et pathologique", "https://www.asso-aesp.fr"), saisie=unique("+Psychologue de maternité", "Assistante sociale seule", "Médecin du travail", "Généticien")))
C(Carte("v71-144-02", "144-02", "sante-publique", "Deuil périnatal", "unique", 5,
    "Service de maternité, deuil périnatal : qui propose un soutien aux parents ?",
    ["Psychologue"],
    ["Équipe de maternité", "Associations"],
    "Professionnel",
    "On propose de voir l’enfant, de le prénommer, de garder des traces, sans imposer.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 144 Deuil normal et pathologique", "https://www.asso-aesp.fr"), saisie=unique("+Psychologue", "Notaire", "Kinésithérapeute", "Assistant dentaire")))
C(Carte("v71-144-03", "144-01", "maladies", "Le film qui revient", "unique", 1,
    "Flash-back, évitement et hypervigilance depuis plus d’un mois : quel trouble ?",
    ["Trouble de stress post-traumatique"],
    ["Événement violent", "Psychothérapie centrée"],
    "Trouble",
    "L’EMDR et les TCC centrées sont les premiers choix.",
    ("American Psychiatric Association · DSM-5-TR, Prolonged grief disorder (2022)", "https://www.psychiatry.org"), saisie=unique("+Trouble de stress post-traumatique", "Trouble anxieux généralisé", "Trouble panique", "Trouble de l’adaptation")))
C(Carte("v71-144-04", "144-01", "signes", "Rêver de l’absent", "unique", 1,
    "Rêver du défunt ou lui parler tout bas : comment l’interpréter ?",
    ["Phénomène normal"],
    ["Critique conservée", "Deuil récent"],
    "Interprétation",
    "L’endeuillé sait que la personne est morte.",
    ("American Psychiatric Association · DSM-5-TR, Prolonged grief disorder (2022)", "https://www.psychiatry.org"), saisie=unique("+Phénomène normal", "Début de psychose délirante", "Trouble dissociatif", "Signe de démence")))
C(Carte("v71-144-05", "144-03", "prises-en-charge", "Accompagner sans médicaliser", "unique", 1,
    "Deuil sans complication : que propose le médecin traitant ?",
    ["Soutien et réévaluation"],
    ["Écoute", "Rendez-vous rapproché"],
    "Conduite",
    "Un deuil qui se fige après un an doit faire adresser au psychiatre.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 144 Deuil normal et pathologique", "https://www.asso-aesp.fr"), saisie=unique("+Soutien et réévaluation", "Antidépresseur d’emblée", "Hospitalisation", "Anxiolytique au long cours")))
C(Carte("v71-144-06", "144-03", "medicaments", "L’ordonnance réflexe", "unique", 2,
    "Insomnie du deuil : quelle règle pour les benzodiazépines ?",
    ["Pas de prescription systématique"],
    ["Risque de dépendance", "Travail de deuil respecté"],
    "Règle",
    "Une prescription courte reste possible si l’angoisse est envahissante.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 144 Deuil normal et pathologique", "https://www.asso-aesp.fr"), saisie=unique("+Pas de prescription systématique", "Traitement continu de trois mois", "Dose double le soir", "Prise avant l’enterrement")))
C(Carte("v71-144-07", "144-03", "signes", "Une voix familière", "unique", 2,
    "Sentir la présence du défunt dans la maison : est-ce normal les premières semaines ?",
    ["Oui, fréquent"],
    ["Critique conservée", "Transitoire"],
    "Normalité",
    "Le patient craint souvent de devenir fou, il faut le rassurer.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 144 Deuil normal et pathologique", "https://www.asso-aesp.fr"), saisie=unique("+Oui, fréquent", "Non, signe de schizophrénie", "Non, début de démence", "Oui, chez l’enfant seulement")))
C(Carte("v71-144-08", "144-03", "maladies", "Le cœur brisé", "unique", 1,
    "Cœur en ampoule après un choc émotionnel : quelle cardiomyopathie ?",
    ["Tako-tsubo"],
    ["Femme ménopausée", "Récupération en quelques semaines"],
    "Cardiomyopathie",
    "Le nom vient d’un piège à poulpe japonais.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 144 Deuil normal et pathologique", "https://www.asso-aesp.fr"), saisie=unique("+Tako-tsubo", "Cardiomyopathie hypertrophique", "Myocardite virale", "Cardiopathie amyloïde")))
C(Carte("v71-144-09", "144-03", "prises-en-charge", "Les mots justes", "unique", 1,
    "Parler de la mort à un enfant de 5 ans : quelle formule créerait une angoisse ?",
    ["« Il s’est endormi »"],
    ["Peur du soir", "Mots simples et vrais préférés"],
    "Formule",
    "L’enfant prend les mots au pied de la lettre.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 144 Deuil normal et pathologique", "https://www.asso-aesp.fr"), saisie=unique("+« Il s’est endormi »", "« Son cœur s’est arrêté »", "« Il est mort »", "« On ne le verra plus »")))
C(Carte("v71-144-10", "144-02", "etiologies", "Les pertes qui s’additionnent", "unique", 2,
    "Quel antécédent de vie expose à un deuil compliqué ?",
    ["Des deuils antérieurs non résolus"],
    ["Pertes multiples", "Enfance"],
    "Antécédent",
    "Une dépression passée compte également.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 144 Deuil normal et pathologique", "https://www.asso-aesp.fr"), saisie=unique("+Des deuils antérieurs non résolus", "Des voyages fréquents", "Des études longues", "Des deuils anciens bien traversés")))
C(Carte("v71-144-11", "144-02", "etiologies", "Sans au revoir", "unique", 1,
    "Quelles circonstances de décès compliquent le plus le deuil ?",
    ["Une mort brutale ou violente"],
    ["Accident", "Suicide"],
    "Circonstances",
    "Un suivi plus rapproché est proposé aux proches.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 144 Deuil normal et pathologique", "https://www.asso-aesp.fr"), saisie=unique("+Une mort brutale ou violente", "Une fin attendue en soins palliatifs", "Une fin à un âge avancé", "Une fin entourée au domicile")))
C(Carte("v71-144-12", "144-02", "etiologies", "Aimer et en vouloir", "unique", 3,
    "Deuil compliqué : quel lien avec la personne disparue est un facteur de risque ?",
    ["Une ambivalence envers le défunt"],
    ["Culpabilité", "Conflits anciens"],
    "Relation",
    "Une dépendance affective ou matérielle est l’autre relation à risque.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 144 Deuil normal et pathologique", "https://www.asso-aesp.fr"), saisie=unique("+Une ambivalence envers le défunt", "Une relation lointaine", "Une relation professionnelle", "Une relation éloignée et cordiale")))
C(Carte("v71-144-13", "144-02", "etiologies", "Sans elle, je ne sais rien faire", "unique", 2,
    "Deuil compliqué : quel facteur de risque tient au lien entre époux ?",
    ["Une relation de dépendance au défunt"],
    ["Isolement", "Démarches impossibles"],
    "Lien",
    "L’isolement social et une dépression passée s’y ajoutent.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 144 Deuil normal et pathologique", "https://www.asso-aesp.fr"), saisie=unique("+Une relation de dépendance au défunt", "Une différence d’âge", "Une langue maternelle différente", "Une séparation ancienne")))
C(Carte("v71-144-14", "144-01", "signes", "Un chagrin normal", "unique", 7,
    "Deuil ou dépression : comment est l’image de soi dans le premier ?",
    ["Conservée"],
    ["Tristesse par vagues", "Liée aux souvenirs"],
    "Image de soi",
    "L’autodépréciation oriente vers un épisode dépressif.",
    ("American Psychiatric Association · DSM-5-TR, Prolonged grief disorder (2022)", "https://www.psychiatry.org"), saisie=unique("+Conservée", "Effondrée", "Délirante", "Exaltée")))
C(Carte("v71-144-15", "144-01", "seuils", "Plus court que chez l’adulte", "unique", 7,
    "Deuil prolongé avant 18 ans : quelle durée minimale selon le DSM ?",
    ["6 mois"],
    ["Douze mois chez l’adulte", "Retentissement scolaire"],
    "Durée",
    "La CIM-11 retient la même durée à tout âge.",
    ("American Psychiatric Association · DSM-5-TR, Prolonged grief disorder (2022)", "https://www.psychiatry.org"), saisie=unique("+6 mois", "2 semaines", "2 mois", "24 mois")))
