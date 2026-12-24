"""Item 14 · La mort."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SHS = ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Médecine, santé et sciences humaines, item 14 La mort", "https://www.cnem.fr")
SFAP = ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org")

LOT = Lot(items=[14], theme={14: "prevention"}, icone={14: "ethics"}, etiquette={14: "La mort"})
C = LOT.cartes.append

C(Carte("mort-pratiques", "14-01", "sante-publique", "Représentations sociales de la mort", "truefalse", 3,
    "Représentations et pratiques sociales autour de la mort : vrai ou faux ?",
    ["La mort s’est médicalisée et institutionnalisée"],
    ["Hôpital", "Rites"],
    "Anthropologie",
    "Les historiens (Philippe Ariès) décrivent le passage d’une mort « apprivoisée », publique et ritualisée au domicile, à une mort « interdite » ou « ensauvagée », cachée, médicalisée et institutionnalisée : en France, plus de la moitié des décès surviennent en établissement de santé, environ un quart à domicile, une part croissante en EHPAD. Les rites funéraires (toilette, veillée, obsèques, deuil) donnent sens à la perte et soutiennent les endeuillés ; ils se sécularisent et s’individualisent (crémation en forte hausse). Le soignant respecte les rites et croyances du patient et de ses proches.",
    SHS, saisie=vrai_faux("V La majorité des décès surviennent en institution", "V Les rites funéraires aident au deuil | Les rites funéraires gênent le deuil", "V La crémation progresse en France | La crémation recule en France", "F La plupart des Français meurent à domicile | Environ un quart des Français meurent à domicile", "F Les croyances du patient sont hors du champ du soin | Les croyances du patient font partie du champ du soin")))
C(Carte("mort-kubler-ross", "14-02", "signes", "Horizon de la mort : approche psychologique", "multi", 2,
    "Étapes décrites par Kübler-Ross face à la mort annoncée ?",
    ["Déni, colère, marchandage, dépression, acceptation"],
    ["Étapes", "Non linéaire"],
    "Kübler-Ross",
    "Élisabeth Kübler-Ross (1969) a décrit cinq étapes psychiques face à l’annonce d’une maladie mortelle : déni, colère, marchandage, dépression, acceptation. Ces étapes ne sont ni obligatoires ni successives : elles se chevauchent, reviennent, et certains patients n’atteignent jamais l’acceptation. Le modèle, peu validé empiriquement, reste un repère pour comprendre les réactions du patient sans les juger.",
    SFAP, saisie=multiple("+Déni", "+Colère", "Euphorie maniaque", "+Acceptation", "Euphorie", "Indifférence")))
C(Carte("mort-defenses", "14-02", "signes", "Horizon de la mort : approche psychologique", "match", 3,
    "Associez chaque mécanisme de défense à son expression.",
    ["Déni → ignore le diagnostic annoncé"],
    ["Protection", "Angoisse"],
    "Mécanismes de défense",
    "Face à la mort, le patient met en place des mécanismes de défense inconscients qui le protègent d’une angoisse intolérable : déni (ne pas avoir entendu ou intégré le diagnostic), isolation (récit sans émotion), déplacement (angoisse reportée sur un détail), régression (dépendance accrue, comportement infantile), maîtrise (besoin de tout contrôler), projection agressive (colère contre les soignants), sublimation. Le soignant les respecte et ne les force pas, tout en restant disponible et honnête.",
    SFAP, saisie=appariement(("Déni", "Ignore le diagnostic annoncé"), ("Isolation", "Récit de la maladie sans émotion"), ("Déplacement", "Angoisse reportée sur un détail matériel"), ("Régression", "Dépendance accrue envers les soignants"), ("Projection agressive", "Colère dirigée contre l’équipe"))))
C(Carte("mort-existentiel", "14-02", "prises-en-charge", "Horizon de la mort : approche existentielle", "multi", 2,
    "Accompagner un patient face à l’horizon de la mort ?",
    ["Écoute, vérité progressive, non-abandon"],
    ["Sens", "Volontés écrites"],
    "Existentiel",
    "La maladie grave confronte à la finitude : souffrance existentielle et spirituelle (perte de sens, culpabilité, peur de la dépendance, de la douleur, d’être un fardeau, atteinte de la dignité, bilan de vie). Une demande de mort ou d’euthanasie exprime souvent cette souffrance et doit être écoutée et explorée. Attitudes : écoute active, disponibilité, vérité délivrée progressivement selon ce que le patient veut savoir, non-abandon, soulagement des symptômes, soutien des proches, accompagnement spirituel si souhaité, recueil des directives anticipées et désignation d’une personne de confiance (loi Claeys-Leonetti 2016).",
    SFAP, saisie=multiple("+Écoute active", "Information brutale d’emblée", "+Exploration d’une demande de mort", "+Proposer de rédiger des directives anticipées", "Éviter d’évoquer la mort", "Imposer l’acceptation du diagnostic")))

# --- variantes 2026-12 ---
C(Carte("mort-v-deni", "014-02", "sante-publique", "Mécanismes de défense face à la mort", "single", 6,
    "Patient qui parle de projets lointains juste après l’annonce d’un cancer terminal ?",
    ["Déni"],
    ["Défense", "Protection", "Respect"],
    "Mécanisme psychique",
    "Face à la mort annoncée, Kübler-Ross décrit des étapes non linéaires : déni, colère, marchandage, dépression, acceptation. Mécanismes de défense (déni, isolation, projection, régression) à respecter sans les forcer, avec une vérité progressive et un non-abandon.",
    SHS, saisie=unique("+Déni", "Acceptation", "Marchandage", "Sublimation")))
C(Carte("mort-v-accomp", "014-02", "sante-publique", "Accompagner face à la mort", "truefalse", 6,
    "Accompagner un patient face à la mort : vrai ou faux ?",
    ["Écoute, vérité progressive, non-abandon"],
    ["Parole", "Rythme", "Présence"],
    "Approche existentielle",
    "Accompagner : écouter, laisser s’exprimer les peurs, délivrer une vérité progressive au rythme du patient, ne pas abandonner (continuité des soins), respecter les mécanismes de défense, soutenir les proches, s’appuyer sur l’équipe et les ressources (psychologue, soins palliatifs).",
    SFAP, saisie=vrai_faux("V La vérité se délivre au rythme du patient | La vérité se délivre d’un bloc, quel que soit le patient",
                           "V Les étapes de Kübler-Ross ne sont pas linéaires | Les étapes de Kübler-Ross se suivent dans un ordre fixe",
                           "F Il faut briser le déni rapidement | Le déni se respecte sans être forcé")))
C(Carte("mort-v-social", "014-01", "sante-publique", "Pratiques sociales autour de la mort", "single", 6,
    "Lieu de décès le plus fréquent en France aujourd’hui ?",
    ["Établissement de santé"],
    ["Médicalisation", "Institution", "Domicile"],
    "Anthropologie",
    "La mort s’est médicalisée et institutionnalisée : plus de la moitié des décès surviennent en établissement de santé, environ un quart à domicile, le reste en EHPAD. Les rites funéraires se transforment (crémation en hausse), le deuil est moins ritualisé.",
    SHS, saisie=unique("+Établissement de santé", "Domicile", "Voie publique", "EHPAD")))
C(Carte("mort-w-def1", "014-02", "mecanismes", "Horizon de la mort", "single", 6,
    "Patient en fin de vie qui refuse d’en parler : mécanisme psychique ?",
    ["Déni"],
    ["Défense", "Protection", "Respect"],
    "Mécanisme de défense",
    "Mécanismes de défense face à la mort : déni, isolation, déplacement, régression, ambivalence ; ils protègent le patient et doivent être respectés, sans les forcer. Le soignant accompagne en s’adaptant au rythme du patient.",
    SHS, saisie=unique("+Déni", "Délire", "Démence", "Dissociation psychotique")))
C(Carte("mort-w-def2", "014-02", "prises-en-charge", "Horizon de la mort", "single", 6,
    "Patient grave qui exprime une peur de mourir : attitude du soignant ?",
    ["Écoute active sans fausse réassurance"],
    ["Présence", "Questions ouvertes", "Accompagnement"],
    "Posture",
    "Accompagnement face à la mort : écoute active, disponibilité, questions ouvertes, respect des défenses, éviter la fausse réassurance et la banalisation, aborder les souhaits (directives anticipées, personne de confiance), recours à l’équipe de soins palliatifs.",
    SFAP, saisie=unique("+Écoute active sans fausse réassurance", "Changer de sujet", "Rassurer d’emblée", "Prescrire une benzodiazépine d’emblée")))
C(Carte("mort-w-def3", "014-02", "sante-publique", "Horizon de la mort", "single", 6,
    "Décès en France : part survenant à domicile ?",
    ["Environ un quart"],
    ["Minoritaire", "Médicalisation", "Soins palliatifs"],
    "Proportion",
    "En France, la majorité des décès surviennent en établissement de santé (≈ 55 %), puis à domicile (≈ 25 %) et en EHPAD ; la mort s’est médicalisée et éloignée du quotidien, alors que beaucoup souhaitent mourir chez eux.",
    SHS, saisie=unique("+Environ un quart", "Environ 5 %", "Environ 75 %", "Environ 60 %")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("mort-x-kr1", "014-02", "mecanismes", "Étapes de Kübler-Ross", "truefalse", 5,
    "Étapes de Kübler-Ross : vrai ou faux ?",
    ["Faux"],
    ["Ordre", "Repère", "Acceptation"],
    "Usage",
    "Elisabeth Kübler-Ross a décrit cinq étapes psychiques face à l’annonce d’une maladie mortelle (déni, colère, marchandage, dépression, acceptation). Ces étapes ne sont ni obligatoires ni successives, certains patients n’atteignent jamais l’acceptation : le modèle reste un repère pour comprendre les réactions du patient sans les juger.",
    SHS, saisie=vrai_faux("F Les étapes se succèdent dans un ordre fixe | Les étapes ne suivent pas un ordre fixe",
                         "V Certains patients n’atteignent pas l’acceptation | Chaque patient atteint l’acceptation",
                         "V Le modèle aide à comprendre sans juger | Le modèle sert à évaluer la normalité du patient")))
C(Carte("mort-x-kr2", "014-02", "mecanismes", "Étapes de Kübler-Ross", "order", 4,
    "Ordonne les étapes décrites par Kübler-Ross.",
    ["Déni"],
    ["Psychologie", "Annonce", "Cinq"],
    "Modèle",
    "Étapes décrites par Kübler-Ross : déni, colère, marchandage, dépression, acceptation ; elles ne sont ni obligatoires ni strictement successives.",
    SHS, saisie=ordre("Déni", "Colère", "Marchandage", "Dépression", "Acceptation")))
C(Carte("mort-x-md1", "014-02", "mecanismes", "Mécanismes de défense", "single", 5,
    "Mécanismes de défense face à la mort annoncée : fonction ?",
    ["Protéger d’une angoisse intolérable"],
    ["Inconscient", "Psychisme", "Adaptation"],
    "Rôle",
    "Face à l’annonce d’une maladie grave, le patient met en place des mécanismes de défense inconscients (déni, isolation, projection, régression…) qui le protègent d’une angoisse intolérable ; le soignant les respecte sans les forcer.",
    SHS, saisie=unique("+Protéger d’une angoisse intolérable", "Tromper volontairement le médecin", "Refuser consciemment les soins", "Manipuler l’entourage")))
C(Carte("mort-x-eu1", "014-02", "sante-publique", "Demande de mort", "single", 5,
    "Patient en fin de vie qui demande l’euthanasie : première attitude ?",
    ["Explorer la souffrance exprimée"],
    ["Écoute", "Douleur", "Détresse"],
    "Accompagnement",
    "Une demande d’euthanasie exprime souvent une souffrance (douleur, angoisse, sentiment d’indignité, isolement) : l’explorer, soulager les symptômes, laisser s’exprimer les peurs, recourir à l’équipe de soins palliatifs, informer sur les droits (loi Claeys-Leonetti 2016).",
    SFAP, saisie=unique("+Explorer la souffrance exprimée", "Refuser d’en parler", "Programmer la sédation", "Transfert en psychiatrie")))
C(Carte("mort-x-ac1", "014-02", "prises-en-charge", "Accompagnement en fin de vie", "multi", 5,
    "Accompagner un patient confronté à la finitude : éléments ?",
    ["Laisser s’exprimer les peurs", "Accompagnement spirituel si souhaité", "Désignation d’une personne de confiance", "Équipe de soins palliatifs"],
    ["Écoute", "Sens", "Droits", "Présence"],
    "Soutien global",
    "La maladie grave confronte à la finitude : écoute, laisser s’exprimer les peurs, accompagnement spirituel si souhaité, information sur la personne de confiance et les directives anticipées (loi Claeys-Leonetti 2016), recours à l’équipe de soins palliatifs, non-abandon.",
    SFAP, saisie=multiple("+Laisser s’exprimer les peurs", "Interdire l’accompagnement spirituel", "+Désignation d’une personne de confiance", "+Équipe de soins palliatifs", "Fausse réassurance", "Éviter le sujet de la mort")))
C(Carte("mort-x-li1", "014-02", "sante-publique", "Lieux de décès", "single", 4,
    "France : lieu où survient la majorité des décès ?",
    ["Établissement de santé"],
    ["Hôpital", "Clinique", "Statistiques"],
    "Épidémiologie",
    "En France, la majorité des décès surviennent en établissement de santé (environ 55 % à l’hôpital ou en clinique), environ un quart à domicile, une part croissante en EHPAD, alors que la plupart des personnes souhaitent mourir chez elles.",
    SHS, saisie=unique("+Établissement de santé", "Domicile de la personne décédée", "EHPAD", "Voie publique ou lieu de travail")))
C(Carte("mort-x-lg1", "014-02", "sante-publique", "Loi Claeys-Leonetti", "truefalse", 5,
    "Loi Claeys-Leonetti de 2016 : vrai ou faux ?",
    ["Vrai"],
    ["Sédation", "Directives", "Opposable"],
    "Droits",
    "La loi Claeys-Leonetti (2016) crée un droit à la sédation profonde et continue jusqu’au décès dans certaines situations et rend les directives anticipées contraignantes pour le médecin (sauf urgence ou inadaptation manifeste) ; la parole de la personne de confiance prévaut sur tout autre témoignage.",
    SFAP, saisie=vrai_faux("V Elle crée un droit à la sédation profonde et continue | Elle autorise l’euthanasie active",
                         "V Les directives anticipées s’imposent au médecin | Les directives anticipées restent indicatives",
                         "V La personne de confiance prime sur les autres proches | La famille prime sur la personne de confiance")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("mort-n-rep2", "014-01", "sante-publique", "Ariès", "single", 5,
    "Mort « apprivoisée » puis « interdite » : auteur ?",
    ["Philippe Ariès"],
    ["Historien", "Occident"],
    "Auteur",
    "L’historien Philippe Ariès décrit le passage d’une mort « apprivoisée », publique et ritualisée, à une mort « interdite », cachée et médicalisée.",
    SHS, saisie=unique("+Philippe Ariès", "Michel Foucault", "Élisabeth Kübler-Ross", "Émile Durkheim")))
C(Carte("mort-n-rep3", "014-01", "sante-publique", "Rites funéraires", "single", 4,
    "Rites funéraires : fonction ?",
    ["Donner sens à la perte"],
    ["Deuil", "Collectif"],
    "Fonction",
    "Les rites donnent sens à la perte et accompagnent le deuil ; le soignant respecte les rites et convictions du défunt et des proches.",
    SFAP, saisie=unique("+Donner sens à la perte", "Fixer la cause du décès", "Hâter l’inhumation", "Remplacer le deuil")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("mort-c3-lieu1", "014-01", "sante-publique", "Mort en France : pratiques", "multiple", 3,
    "Pratiques sociales autour de la mort en France ?",
    ["Crémation en hausse", "Décès en EHPAD en hausse", "Médicalisation de la fin de vie"],
    ["Mort", "Société"],
    "Pratiques",
    "Représentations : Philippe Ariès décrivent le passage d’une mort « apprivoisée » à une mort « interdite », médicalisée ; décès majoritairement en établissement de santé, une part croissante en EHPAD, le reste au domicile ; crémation en forte hausse ; rites funéraires qui donnent sens à la perte et soutiennent les endeuillés ; le soignant respecte les rites.",
    SHS, saisie=multiple("+Crémation en hausse", "+Décès en EHPAD en hausse", "+Médicalisation de la fin de vie", "Décès majoritaires au domicile", "Disparition des rites funéraires")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("mort-r3-kub1", "014-02", "mecanismes", "Kübler-Ross : étapes", "order", 2,
    "Étapes psychiques décrites par Kübler-Ross face à la maladie grave : ordonner",
    ["Ordre"],
    ["Annonce", "Psychologie"],
    "Étapes",
    "Elisabeth Kübler-Ross a décrit cinq étapes psychiques face à l’annonce d’une maladie grave : déni, colère, marchandage, dépression, acceptation ; elles ne sont ni obligatoires ni toujours successives ; la maladie grave confronte à la finitude, l’accompagnement repose sur l’écoute et les soins palliatifs.",
    SHS, saisie=ordre("Déni", "Colère", "Marchandage", "Dépression", "Acceptation")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-014-01", "014-01", "sante-publique", "Mort et société", "unique", 5,
    "Critères de mort encéphalique : quel test respiratoire ?",
    ["Épreuve d’hypercapnie"],
    ["Coma, réflexes absents", "Deux EEG"],
    "Exploration",
    "Absence de ventilation malgré PaCO₂ > 60 mmHg.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Médecine, santé et sciences humaines, item 14 La mort", "https://www.cnem.fr"), saisie=unique("+Épreuve d’hypercapnie", "Test de marche", "Test à l’exercice", "Capnographie d’effort")))
C(Carte("v70-014-02", "014-02", "maladies", "Fin de vie", "unique", 4,
    "Kübler-Ross : combien d’étapes devant la mort ?",
    ["5"],
    ["Déni, colère", "Marchandage"],
    "Nombre",
    "Déni, colère, marchandage, dépression, acceptation.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+5", "2", "8", "12")))
C(Carte("v70-014-03", "014-02", "signes", "Fin de vie", "unique", 4,
    "« Si je guéris, je promets d’arrêter de fumer » : quelle étape du mourir ?",
    ["Marchandage"],
    ["Kübler-Ross", "Négociation"],
    "Sémiologie",
    "Négociation avec le destin ou la médecine.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Marchandage", "Déni", "Colère", "Acceptation")))
C(Carte("v70-014-04", "014-02", "signes", "Fin de vie", "unique", 4,
    "Patient mourant agressif envers les soignants : quelle étape ?",
    ["Colère"],
    ["« Pourquoi moi ? »", "Accueillir"],
    "Sémiologie",
    "Ne pas la prendre pour soi : écouter et contenir.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Colère", "Marchandage", "Acceptation", "Rémission")))
C(Carte("v70-014-05", "014-02", "signes", "Fin de vie", "unique", 5,
    "Patient qui parle de sa mort sans émotion, en termes techniques : quel mécanisme ?",
    ["Isolation"],
    ["Affect séparé", "Intellectualisation"],
    "Sémiologie",
    "L’affect est coupé de la représentation.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Isolation", "Déni", "Projection", "Régression")))
C(Carte("v70-014-06", "014-02", "signes", "Fin de vie", "unique", 5,
    "Malade adulte qui se comporte en enfant dépendant : quelle défense ?",
    ["Régression"],
    ["Attente d’être pris en charge", "Passivité"],
    "Sémiologie",
    "Retour à une position infantile pour se protéger.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Régression", "Sublimation", "Isolation", "Projection")))
C(Carte("v70-014-07", "014-02", "mecanismes", "Fin de vie", "unique", 5,
    "Souffrance globale de Cicely Saunders : combien de dimensions ?",
    ["4"],
    ["Physique, psychique", "Sociale, spirituelle"],
    "Nombre",
    "Total pain : physique, psychologique, sociale, spirituelle.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+4", "1", "7", "9")))
C(Carte("v70-014-08", "014-02", "complications", "Fin de vie", "unique", 4,
    "Deuil commencé avant le décès : quel nom ?",
    ["Deuil anticipé"],
    ["Maladie longue", "Proches"],
    "Complication",
    "Deuil anticipé : détachement avant la mort.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Deuil anticipé", "Deuil pathologique", "Deuil bloqué", "Deuil blanc")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-014-09", "014-01", "sante-publique", "Soins après la mort", "unique", 4,
    "Soin de conservation du corps par injection de formol : quel nom ?",
    ["Thanatopraxie"],
    ["Présentation à la famille", "Professionnel diplômé"],
    "Santé publique",
    "Le thanatopracteur retarde la décomposition ; la toilette mortuaire est faite par les soignants.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Médecine, santé et sciences humaines, item 14 La mort", "https://www.cnem.fr"), saisie=unique("+Thanatopraxie", "Toilette mortuaire", "Autopsie", "Crémation")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-014-10", "014-02", "mecanismes", "Fin de vie", "unique", 7,
    "« Sublimation » face à une maladie grave : que désigne-t-elle ?",
    ["Créer ou aider les autres"],
    ["Mécanisme mature", "Peinture, bénévolat"],
    "Mécanisme",
    "Voisin de l’humour et de l’altruisme.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Créer ou aider les autres", "Oublier le nom du traitement", "Se replier sur soi", "Accuser le médecin")))
C(Carte("v70-014-11", "014-02", "sante-publique", "Fin de vie", "unique", 7,
    "Kübler-Ross : quelle critique fait-on au modèle ?",
    ["Étapes non linéaires"],
    ["Retours et mélanges", "Aucune étape obligatoire"],
    "Santé publique",
    "Ne jamais « classer » un patient.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Étapes non linéaires", "Trop peu de patients", "Valable chez l’enfant seul", "Limité aux cancers")))
C(Carte("v70-014-12", "014-02", "signes", "Fin de vie", "unique", 7,
    "« À quoi bon vivre ? » chez un malade incurable : quelle souffrance ?",
    ["Existentielle"],
    ["Quête de sens", "Dignité, spiritualité"],
    "Sémiologie",
    "Thérapie centrée sur le sens de la vie.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Existentielle", "Physique", "Sociale", "Professionnelle")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-014-13", "014-01", "sante-publique", "Mort", "unique", 7,
    "Décès à domicile en France : quelle proportion ?",
    ["≈ 1 sur 4"],
    ["Souhait majoritaire des Français", "Hôpital en tête"],
    "Santé publique",
    "Un décès sur deux environ à l’hôpital.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Médecine, santé et sciences humaines, item 14 La mort", "https://www.cnem.fr"), saisie=unique("+≈ 1 sur 4", "≈ 1 sur 20", "≈ 3 sur 4", "≈ 9 sur 10")))
C(Carte("v71-014-01", "014-02", "prises-en-charge", "« Je vais mourir ? »", "unique", 2,
    "« Docteur, j’ai peur de mourir » : quelle réponse relationnelle ?",
    ["Écoute active sans fausse réassurance"],
    ["Question ouverte", "Silence accepté"],
    "Attitude",
    "Le silence du soignant peut aussi soutenir.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Écoute active sans fausse réassurance", "Promesse de guérison", "Changement de sujet", "Sédation immédiate")))
C(Carte("v71-014-02", "014-02", "sante-publique", "Mourir chez soi", "unique", 3,
    "Quelle proportion des Français meurt à la maison ?",
    ["Environ un quart"],
    ["Souhait majoritaire", "Établissements en tête"],
    "Proportion",
    "C’est pourtant le souhait le plus exprimé.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Environ un quart", "Environ deux tiers", "Environ la moitié", "Moins de 2 %")))
C(Carte("v71-014-03", "014-02", "mecanismes", "Un bouclier psychique", "unique", 3,
    "Déni, colère, marchandage : à quoi servent ces réactions du malade ?",
    ["Protéger d’une angoisse intolérable"],
    ["Inconscientes", "À respecter"],
    "Fonction",
    "On ne les affronte pas brutalement.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Protéger d’une angoisse intolérable", "Tromper volontairement le médecin", "Obtenir un bénéfice financier", "Raccourcir le deuil")))
C(Carte("v71-014-04", "014-02", "prises-en-charge", "Derrière la demande", "unique", 3,
    "« Faites que ça s’arrête » en soins palliatifs : que faire d’abord ?",
    ["Explorer la souffrance exprimée"],
    ["Douleur, solitude, peur", "Demande souvent fluctuante"],
    "Démarche",
    "La demande change souvent quand les symptômes sont soulagés.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Explorer la souffrance exprimée", "Rappeler la loi", "Débuter une sédation profonde", "Transférer le patient")))
C(Carte("v71-014-05", "014-02", "sante-publique", "Le lieu du dernier jour", "unique", 2,
    "Où meurt plus d’un Français sur deux ?",
    ["Établissement de santé"],
    ["Hôpital ou clinique", "EHPAD ensuite"],
    "Lieu",
    "Un quart environ des décès ont lieu à la maison.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Établissement de santé", "Domicile", "Voie publique", "Lieu de travail")))
C(Carte("v71-014-06", "014-02", "mecanismes", "Déni, colère, marchandage…", "unique", 1,
    "Du déni à l’acceptation : combien de stades ?",
    ["5"],
    ["Déni en premier", "Acceptation en dernier"],
    "Nombre",
    "Déni, colère, marchandage, dépression, acceptation.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+5", "3", "4", "7")))
C(Carte("v71-014-07", "014-02", "mecanismes", "Sans une larme", "unique", 4,
    "Annoncer sa propre mort comme un fait divers : quelle défense ?",
    ["Isolation"],
    ["Affect séparé de l’idée", "Ton neutre"],
    "Défense",
    "L’idée est présente, mais l’émotion est coupée.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Isolation", "Projection agressive", "Sublimation", "Déplacement")))
C(Carte("v71-014-08", "014-02", "mecanismes", "Redevenir petit", "unique", 3,
    "Il réclame qu’on le nourrisse alors qu’il le peut : quelle défense ?",
    ["Régression"],
    ["Dépendance", "Parfois utile un temps"],
    "Défense",
    "Elle permet parfois d’accepter les soins.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Régression", "Rationalisation", "Sublimation", "Projection agressive")))
C(Carte("v71-014-09", "014-02", "mecanismes", "Pleurer avant", "unique", 3,
    "L’épouse d’un malade en fin de vie se détache déjà : quel phénomène ?",
    ["Deuil anticipé"],
    ["Avant le décès", "Risque d’abandon"],
    "Phénomène",
    "Il peut éloigner la famille trop tôt.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Deuil anticipé", "Deuil pathologique", "Déni familial", "Burn-out du soignant")))
C(Carte("v71-014-10", "014-02", "mecanismes", "Transformer l’épreuve", "unique", 4,
    "Il fonde une association après son cancer : que fait la sublimation ?",
    ["Créer ou aider les autres"],
    ["Défense mature", "Énergie canalisée"],
    "Contenu",
    "C’est l’une des défenses les plus adaptées.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Créer ou aider les autres", "Nier la maladie", "Accuser l’équipe", "Se replier dans l’enfance")))
C(Carte("v71-014-11", "014-02", "mecanismes", "Une échelle qui n’en est pas une", "unique", 4,
    "Stades de Kübler-Ross : pourquoi ne pas les attendre dans l’ordre ?",
    ["Étapes non linéaires"],
    ["Allers-retours", "Variabilité individuelle"],
    "Critique",
    "Un patient peut revenir au déni après l’acceptation.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Étapes non linéaires", "Étapes réservées aux enfants", "Étapes valables pour les soignants", "Étapes liées à la durée du séjour")))
C(Carte("v71-014-12", "014-02", "mecanismes", "À quoi bon ?", "unique", 3,
    "Perte de sens et de dignité en fin de vie : quel type de souffrance ?",
    ["Existentielle"],
    ["Accompagnement spirituel", "Biographie"],
    "Type",
    "Un accompagnement spirituel peut être proposé.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+Existentielle", "Neuropathique", "Nociceptive", "Sociale et financière")))
C(Carte("v71-014-13", "014-02", "mecanismes", "Total pain", "unique", 3,
    "« Total pain » : combien de facettes compte-t-on ?",
    ["4"],
    ["Physique, sociale", "Psychique, spirituelle"],
    "Nombre",
    "Physique, psychologique, sociale et spirituelle.",
    ("SFAP · Accompagnement psychologique en fin de vie ; loi n° 2016-87 du 2 février 2016 (Claeys-Leonetti)", "https://www.sfap.org"), saisie=unique("+4", "2", "6", "10")))
C(Carte("v71-014-14", "014-01", "sante-publique", "Mourir loin de chez soi", "unique", 1,
    "Beaucoup souhaiteraient le contraire : où meurt-on le plus en France ?",
    ["Établissement de santé"],
    ["Transfert du XXe siècle", "Souhait contraire souvent exprimé"],
    "Lieu",
    "Beaucoup souhaitent pourtant mourir chez eux.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Médecine, santé et sciences humaines, item 14 La mort", "https://www.cnem.fr"), saisie=unique("+Établissement de santé", "Domicile", "Voie publique", "Maison de retraite")))
C(Carte("v71-014-15", "014-01", "sante-publique", "De la chambre pleine à la chambre close", "unique", 3,
    "Quel historien a décrit le passage de la mort familière à la mort cachée ?",
    ["Philippe Ariès"],
    ["« L’Homme devant la mort », 1977", "Mort apprivoisée"],
    "Historien",
    "Son livre « L’Homme devant la mort » date de 1977.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Médecine, santé et sciences humaines, item 14 La mort", "https://www.cnem.fr"), saisie=unique("+Philippe Ariès", "Michel Foucault", "Georges Canguilhem", "Claude Bernard")))
C(Carte("v71-014-16", "014-01", "sante-publique", "Un geste pour les vivants", "unique", 2,
    "Veillée, cortège, cérémonie : à quoi servent ces rites pour l’entourage ?",
    ["Donner sens à la perte"],
    ["Soutien du groupe", "Séparer morts et vivants"],
    "Fonction",
    "Ils mobilisent le soutien du groupe.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Médecine, santé et sciences humaines, item 14 La mort", "https://www.cnem.fr"), saisie=unique("+Donner sens à la perte", "Certifier le décès", "Accélérer l’héritage", "Empêcher la contagion")))
C(Carte("v71-014-17", "014-01", "maladies", "Retenir le gaz pour prouver", "unique", 2,
    "Prélèvement d’organes envisagé, plus aucun réflexe du tronc : quel test confirme l’arrêt respiratoire ?",
    ["Épreuve d’hypercapnie"],
    ["PaCO₂ au-delà de 60 mmHg", "Respirateur débranché sous oxygène"],
    "Test",
    "La PaCO₂ doit dépasser 60 mmHg.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Médecine, santé et sciences humaines, item 14 La mort", "https://www.cnem.fr"), saisie=unique("+Épreuve d’hypercapnie", "Épreuve d’effort", "Test à l’atropine seul", "Spirométrie")))
C(Carte("v71-014-18", "014-01", "sante-publique", "Retarder le temps", "unique", 2,
    "Famille qui veut une présentation de plusieurs jours : quel soin du défunt proposer ?",
    ["Thanatopraxie"],
    ["Produit formolé", "Diplôme exigé"],
    "Soin",
    "Il exige un professionnel diplômé.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Médecine, santé et sciences humaines, item 14 La mort", "https://www.cnem.fr"), saisie=unique("+Thanatopraxie", "Autopsie", "Crémation", "Mise en bière hermétique")))
C(Carte("v71-014-19", "014-01", "sante-publique", "Un quart chez eux", "unique", 3,
    "Quelle fraction des Français meurt dans son propre logement ?",
    ["≈ 1 sur 4"],
    ["Stable depuis trente ans", "Hôpital : plus de la moitié"],
    "Fraction",
    "L’hôpital en compte plus de la moitié.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Médecine, santé et sciences humaines, item 14 La mort", "https://www.cnem.fr"), saisie=unique("+≈ 1 sur 4", "≈ 1 sur 20", "≈ 1 sur 2", "≈ 3 sur 4")))
