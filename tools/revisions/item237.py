"""Item 237 · Palpitations."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNEC = ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr")
ESC = ("ESC 2019 Guidelines for the management of patients with supraventricular tachycardia. Eur Heart J 2020;41:655-720", "https://doi.org/10.1093/eurheartj/ehz467")

LOT = Lot(items=[237], theme={237: "cardio"}, icone={237: "heart"}, etiquette={237: "Palpitations"})
C = LOT.cartes.append

C(Carte("palp-def", "237-01", "signes", "Définition des palpitations", "single", 1,
    "Définition des palpitations ?",
    ["Perception anormale des battements cardiaques"],
    ["Symptôme", "Subjectif"],
    "Définition",
    "Les palpitations sont un symptôme subjectif : perception consciente et désagréable des battements du cœur, décrits comme rapides, forts, irréguliers ou comme un raté. Elles ne correspondent pas forcément à un trouble du rythme et un trouble du rythme n’est pas forcément ressenti.",
    CNEC, saisie=unique("+Perception anormale du cœur", "Fréquence cardiaque > 100/min", "Pouls irrégulier à la palpation", "Douleur thoracique d’effort")))
C(Carte("palp-gravite", "237-02", "signes", "Signes de gravité des palpitations", "multi", 1,
    "Signes de gravité devant des palpitations ?",
    ["Syncope, douleur thoracique, dyspnée, hypotension, cardiopathie, mort subite familiale"],
    ["Tachycardie ventriculaire", "Urgence"],
    "Gravité",
    "Signes de gravité : syncope ou lipothymie, douleur thoracique, dyspnée ou insuffisance cardiaque, hypotension ou signes de choc, fréquence très rapide ou très lente, palpitations survenant à l’effort, cardiopathie connue (infarctus ancien, cardiomyopathie), antécédent familial de mort subite. Ils font craindre une arythmie ventriculaire et imposent un ECG immédiat et une surveillance scopée.",
    CNEC, saisie=multiple("+Syncope", "+Douleur thoracique", "+Cardiopathie ischémique connue", "+Mort subite d’un frère à 30 ans", "Palpitations au repos chez une femme jeune sans antécédent", "Anxiété associée")))
C(Carte("palp-ecg-urgent", "237-02", "signes", "Diagnostics ECG urgents", "match", 2,
    "Associe chaque ECG à l’urgence rythmique.",
    ["QRS larges réguliers : TV ; FA pré-excitée ; BAV complet ; QT long"],
    ["QRS > 120 ms", "Torsades"],
    "ECG urgents",
    "Diagnostics ECG urgents : tachycardie à QRS larges régulière (tachycardie ventriculaire jusqu’à preuve du contraire), fibrillation atriale pré-excitée (QRS larges irréguliers de morphologie variable, Wolff-Parkinson-White, risque de fibrillation ventriculaire), QT long avec torsades de pointes, bradycardie extrême (BAV complet), syndrome de Brugada, ischémie aiguë.",
    CNEC, saisie=appariement(("Tachycardie régulière à QRS larges", "Tachycardie ventriculaire"), ("QRS larges irréguliers et variables", "FA pré-excitée"), ("QT allongé et salves polymorphes", "Torsades de pointes"), ("Dissociation auriculoventriculaire, bradycardie", "Bloc auriculoventriculaire complet"))))
C(Carte("palp-parallelisme", "237-03", "methodologie", "Parallélisme électro-clinique", "single", 2,
    "Qu’est-ce que le parallélisme électro-clinique ?",
    ["ECG enregistré pendant les symptômes"],
    ["Holter", "Corrélation"],
    "Parallélisme",
    "Le diagnostic d’un trouble du rythme repose sur le parallélisme électro-clinique : la concordance entre les symptômes et un enregistrement ECG réalisé au même moment. Un ECG normal entre les crises n’élimine rien ; à l’inverse, des palpitations sans trouble du rythme enregistré pendant le symptôme orientent vers une cause non rythmique.",
    CNEC, saisie=unique("+ECG pendant les symptômes", "ECG normal entre les crises", "Fréquence cardiaque de repos", "Échographie cardiaque normale au repos")))
C(Carte("palp-parallelisme-cas", "237-03", "methodologie", "Holter normal pendant les palpitations", "truefalse", 2,
    "Parallélisme électro-clinique : vrai ou faux ?",
    ["Rythme sinusal pendant le symptôme : pas de trouble du rythme responsable"],
    ["Enregistreur d’événements", "Holter implantable"],
    "Interprétation",
    "Si l’enregistrement (Holter, enregistreur d’événements, montre connectée validée, moniteur implantable) montre un rythme sinusal normal au moment des palpitations, celles-ci ne sont pas dues à un trouble du rythme. Si les symptômes sont rares, on choisit un enregistrement prolongé (enregistreur d’événements, moniteur implantable). Un ECG intercritique normal n’élimine pas une tachycardie paroxystique.",
    CNEC, saisie=vrai_faux("V Un rythme sinusal pendant le symptôme exclut un trouble du rythme responsable | Un rythme sinusal pendant le symptôme confirme un trouble du rythme", "F Un ECG normal entre les crises élimine une tachycardie paroxystique | Un ECG normal entre les crises n’élimine pas une tachycardie paroxystique", "V Des symptômes rares justifient un enregistrement prolongé | Des symptômes rares sont bien explorés par un Holter de 24 h", "F Le Holter de 24 heures suffit toujours | Le Holter de 24 heures ne suffit pas toujours")))
C(Carte("palp-examens", "237-04", "biologie", "Examens initiaux devant des palpitations", "multi", 2,
    "Examens de première intention devant des palpitations ?",
    ["ECG 12 dérivations, ionogramme, TSH, hémogramme, échographie cardiaque si besoin"],
    ["Ionogramme", "Hyperthyroïdie"],
    "Examens",
    "Examens initiaux : ECG 12 dérivations (pendant la crise si possible, et intercritique : pré-excitation, QT, onde Q, hypertrophie) ; biologie : ionogramme (kaliémie, magnésémie), TSH, hémogramme (anémie), glycémie, selon le contexte troponine ; échographie cardiaque pour rechercher une cardiopathie ; Holter, enregistreur d’événements, épreuve d’effort (palpitations d’effort), exploration électrophysiologique selon le cas.",
    CNEC, saisie=multiple("+ECG 12 dérivations", "+Kaliémie", "+TSH", "+Hémogramme", "Scanner cérébral", "Électroencéphalogramme")))
C(Carte("palp-esv", "237-05", "signes", "Extrasystoles", "match", 2,
    "Associe chaque extrasystole à son aspect ECG.",
    ["ESA : P prématurée, QRS fin ; ESV : QRS large prématuré, repos compensateur"],
    ["Repos compensateur", "Bénignes sur cœur sain"],
    "Extrasystoles",
    "Extrasystole atriale : onde P prématurée de morphologie différente, QRS fin habituellement, repos non compensateur. Extrasystole ventriculaire : QRS large (> 120 ms) prématuré, non précédé d’onde P, avec repos compensateur ; ressentie comme un raté ou un coup fort. Sur cœur sain, peu nombreuses, elles sont bénignes ; nombreuses, polymorphes ou sur cardiopathie, elles imposent un bilan (échographie, Holter).",
    CNEC, saisie=appariement(("Extrasystole atriale", "Onde P prématurée, QRS fin"), ("Extrasystole ventriculaire", "QRS large prématuré sans onde P"), ("Repos compensateur", "Pause après une extrasystole ventriculaire"))))
C(Carte("palp-sinusale", "237-06", "etiologies", "Causes de tachycardie sinusale", "multi", 1,
    "Causes de tachycardie sinusale à rechercher ?",
    ["Fièvre, anémie, hyperthyroïdie, hypovolémie, embolie pulmonaire, douleur, excitants"],
    ["P positive en DII", "Début progressif"],
    "Tachycardie sinusale",
    "Tachycardie sinusale : fréquence > 100/min, onde P sinusale (positive en DI, DII, aVF), début et fin progressifs. Toujours chercher une cause : effort, stress, anxiété, fièvre, anémie, hypovolémie, hypoxie, embolie pulmonaire, insuffisance cardiaque, hyperthyroïdie, phéochromocytome, douleur, grossesse, excitants (café, alcool, cocaïne), médicaments (bêta-2 mimétiques), sevrage en bêtabloquant.",
    CNEC, saisie=multiple("+Hyperthyroïdie", "+Anémie", "+Embolie pulmonaire", "+Hypovolémie", "Hypothyroïdie", "Hypothermie")))
C(Carte("palp-jonctionnelle", "237-07", "prises-en-charge", "Tachycardie jonctionnelle", "order", 2,
    "Classe la prise en charge d’une tachycardie jonctionnelle bien tolérée.",
    ["ECG, manœuvres vagales, adénosine IV, ablation par radiofréquence à distance"],
    ["Maladie de Bouveret", "Réentrée"],
    "Tachycardie jonctionnelle",
    "Tachycardie jonctionnelle (maladie de Bouveret) : sujet jeune, début et fin brusques, tachycardie régulière à QRS fins, 150 à 250/min, ondes P rétrogrades ou invisibles ; mécanisme de réentrée intranodale (le plus fréquent) ou par voie accessoire. Traitement de la crise : ECG, manœuvres vagales (Valsalva modifiée, massage sinocarotidien), puis adénosine (ou ATP) IV sous scope en l’absence de contre-indication (asthme) ; choc électrique si mauvaise tolérance. À distance : ablation par radiofréquence si crises répétées.",
    ESC, saisie=ordre("ECG 12 dérivations", "Manœuvres vagales", "Adénosine intraveineuse sous scope", "Ablation par radiofréquence à distance")))
C(Carte("palp-wpw", "237-08", "signes", "Wolff-Parkinson-White", "multi", 2,
    "Signes ECG de pré-excitation (Wolff-Parkinson-White) ?",
    ["PR court, onde delta, QRS élargi"],
    ["Faisceau de Kent", "FA pré-excitée"],
    "WPW",
    "Pré-excitation ventriculaire par une voie accessoire (faisceau de Kent) : PR court (< 120 ms), onde delta (empâtement initial du QRS), QRS élargi, troubles de repolarisation secondaires. Le syndrome de WPW associe la pré-excitation à des tachycardies (réentrée atrioventriculaire). Danger : fibrillation atriale pré-excitée transmise rapidement aux ventricules, risque de fibrillation ventriculaire ; ne pas donner de ralentisseurs nodaux (vérapamil, digoxine, adénosine) dans ce cas. Traitement : ablation de la voie accessoire.",
    CNEC, saisie=multiple("+PR court", "+Onde delta", "+QRS élargi", "PR allongé", "Onde Q de nécrose", "Sus-décalage du ST en dôme")))
C(Carte("palp-anxiete", "237-09", "maladies", "Palpitations d’origine anxieuse", "single", 2,
    "Palpitations anxieuses, ECG et Holter symptomatique sinusaux : conclusion ?",
    ["Palpitations sans trouble du rythme"],
    ["Diagnostic d’élimination", "Réassurance"],
    "Névrose cardiaque",
    "La « névrose cardiaque » (palpitations d’origine anxieuse, trouble panique) est un diagnostic d’élimination : on la retient seulement après un bilan normal avec parallélisme électro-clinique (rythme sinusal pendant les symptômes), en l’absence de cardiopathie et de cause organique (hyperthyroïdie, anémie). Prise en charge : réassurance, explications, traitement du trouble anxieux si besoin.",
    CNEC, saisie=unique("+Palpitations sans trouble du rythme", "Tachycardie ventriculaire probable", "Indication à une ablation", "Anticoagulation au long cours")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "palp-def": "edn-237-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("palp-v-esv", "237-05", "imagerie", "Extrasystoles", "single", 6,
    "ECG : QRS large prématuré, sans onde P avant, repos compensateur ?",
    ["Extrasystole ventriculaire"],
    ["Ventricule", "Prématuré", "Bigéminisme"],
    "Origine basse",
    "Extrasystole auriculaire : onde P prématurée de morphologie différente, QRS fin. Extrasystole ventriculaire : QRS large prématuré sans P précédente, repos compensateur. Rechercher une cardiopathie sous-jacente, un trouble ionique, des excitants.",
    CNEC, saisie=unique("+Extrasystole ventriculaire", "Extrasystole auriculaire", "Bloc de branche droit complet", "Tachycardie jonctionnelle")))
C(Carte("palp-v-sinus", "237-06", "maladies", "Tachycardie sinusale", "truefalse", 6,
    "Tachycardie sinusale : vrai ou faux ?",
    ["P sinusale, début progressif, cause"],
    ["Oreillette", "Rythme", "Fièvre"],
    "Réactionnelle",
    "Tachycardie sinusale : onde P sinusale avant chaque QRS, fréquence > 100/min, début et fin progressifs. Traitement de la cause : fièvre, anémie, hypovolémie, hyperthyroïdie, embolie pulmonaire, douleur, anxiété, excitants, médicaments.",
    CNEC, saisie=vrai_faux("V Une onde P sinusale précède chaque QRS | Les QRS ne sont pas précédés d’une onde P",
                           "V Son début et sa fin sont progressifs | Son début et sa fin sont brutaux",
                           "F Elle se traite d’abord par antiarythmique | Elle se traite d’abord par la cause")))
C(Carte("palp-v-jonct", "237-07", "prises-en-charge", "Tachycardie jonctionnelle", "single", 6,
    "Tachycardie régulière à QRS fins à 180/min, bien tolérée. Premier geste ?",
    ["Manœuvres vagales"],
    ["Valsalva", "Sinus carotidien", "Réentrée"],
    "Avant le médicament",
    "Tachycardie jonctionnelle (réentrée intranodale ou par voie accessoire) : début et fin brusques, QRS fins réguliers. Bien tolérée : manœuvres vagales, puis adénosine IV (ou vérapamil) ; choc électrique si mauvaise tolérance ; ablation par radiofréquence si récidives.",
    ESC, saisie=unique("+Manœuvres vagales", "Choc électrique externe", "Amiodarone IV", "Bêtabloquant oral")))
C(Carte("palp-v-def", "237-01", "signes", "Définition des palpitations", "single", 5,
    "Perception anormale et désagréable des battements cardiaques ?",
    ["Palpitations"],
    ["Ressenti", "Cœur", "Symptôme"],
    "Plainte fréquente",
    "Palpitations : perception anormale, désagréable, des battements cardiaques (rapides, irréguliers, forts). Symptôme fréquent, souvent bénin ; l’enregistrement ECG pendant le symptôme est la clé du diagnostic.",
    CNEC, saisie=unique("+Palpitations", "Précordialgie", "Lipothymie", "Dyspnée")))
C(Carte("palp-w-esa", "237-05", "signes", "Extrasystoles", "single", 6,
    "ECG : onde P prématurée de morphologie différente, QRS fin ?",
    ["Extrasystole auriculaire"],
    ["Prématurée", "Oreillette", "Repos non compensateur"],
    "Origine supraventriculaire",
    "Extrasystole auriculaire : P prématurée de morphologie différente, QRS fin habituellement, repos non compensateur. Extrasystole ventriculaire : QRS large prématuré sans P précédente, repos compensateur.",
    CNEC, saisie=unique("+Extrasystole auriculaire", "Extrasystole ventriculaire", "Fibrillation atriale", "Bloc auriculoventriculaire du deuxième degré")))
C(Carte("palp-w-sinus", "237-06", "signes", "Tachycardie sinusale", "single", 6,
    "Critère ECG d’une tachycardie sinusale ?",
    ["P positive en DII avant chaque QRS"],
    ["Rythme régulier", "Fréquence", "Axe de P"],
    "Origine sinusale",
    "Tachycardie sinusale : fréquence > 100/min, onde P de morphologie sinusale (positive en DI, DII, aVF) précédant chaque QRS, installation et fin progressives. Rechercher une cause (fièvre, anémie, hypovolémie, hyperthyroïdie, EP, douleur).",
    CNEC, saisie=unique("+P positive en DII avant chaque QRS", "Absence d’onde P", "Onde P négative en DII", "Dissociation entre ondes P et complexes QRS")))
C(Carte("palp-w-jonc", "237-07", "signes", "Tachycardie jonctionnelle", "single", 6,
    "Tachycardie régulière à QRS fins à 200/min de début brutal : diagnostic ?",
    ["Tachycardie jonctionnelle"],
    ["Réentrée", "Nœud", "Valsalva"],
    "Maladie de Bouveret",
    "Tachycardie jonctionnelle (maladie de Bouveret) : sujet jeune, début et fin brutaux, régulière à 150-250/min, QRS fins, P rétrogrades souvent invisibles. Manœuvres vagales puis adénosine (ou ATP) IV.",
    ESC, saisie=unique("+Tachycardie jonctionnelle", "Tachycardie sinusale", "Fibrillation atriale", "Tachycardie ventriculaire monomorphe")))
C(Carte("palp-w-def", "237-01", "signes", "Définition", "single", 6,
    "Palpitations : définition ?",
    ["Perception anormale des battements cardiaques"],
    ["Symptôme", "Subjectif", "Cœur"],
    "Symptôme ressenti",
    "Palpitations : perception anormale, consciente et souvent désagréable des battements cardiaques (rapides, irréguliers, forts). Symptôme fréquent, pas toujours lié à un trouble du rythme.",
    CNEC, saisie=unique("+Perception anormale des battements cardiaques", "Tachycardie > 100/min", "Douleur thoracique", "Arythmie objectivée sur un électrocardiogramme de repos")))
C(Carte("palp-w-grav1", "237-02", "signes", "Signes de gravité", "single", 6,
    "Palpitations : signe de gravité ?",
    ["Syncope"],
    ["Perte de connaissance", "Mauvaise tolérance", "Mort subite"],
    "Retentissement",
    "Signes de gravité : syncope, douleur thoracique, dyspnée, insuffisance cardiaque, hypotension ou choc, cardiopathie sous-jacente, antécédent familial de mort subite. ECG urgent : tachycardie à QRS larges, bloc de haut degré, QT long, Brugada, pré-excitation.",
    CNEC, saisie=unique("+Syncope", "Anxiété", "Sensation de cœur qui bat fort", "Palpitations brèves au coucher sans autre signe")))
C(Carte("palp-w-grav2", "237-02", "signes", "Signes de gravité", "single", 6,
    "Palpitations : anomalie ECG urgente parmi ces aspects ?",
    ["Tachycardie à QRS larges"],
    ["Ventriculaire", "Choc électrique", "Origine basse"],
    "Risque vital",
    "Une tachycardie à QRS larges est une tachycardie ventriculaire jusqu’à preuve du contraire : urgence (choc électrique si mal tolérée). Autres ECG urgents : pré-excitation avec FA, QT long, bloc auriculoventriculaire de haut degré.",
    CNEC, saisie=unique("+Tachycardie à QRS larges", "Arythmie sinusale respiratoire", "Extrasystoles auriculaires isolées", "Bloc de branche droit incomplet isolé")))
C(Carte("palp-w-paral1", "237-03", "methodologie", "Parallélisme électro-clinique", "single", 6,
    "Holter : palpitations ressenties pendant un rythme sinusal normal. Conclusion ?",
    ["Origine rythmique écartée"],
    ["Corrélation", "Pendant l’épisode", "Sinusal"],
    "Absence de concordance",
    "Parallélisme électro-clinique : il faut enregistrer l’ECG pendant le symptôme. Palpitations avec rythme sinusal : origine rythmique écartée pour cet épisode. Trouble du rythme asymptomatique : ne pas l’attribuer aux symptômes.",
    CNEC, saisie=unique("+Origine rythmique écartée", "Holter à refaire", "Trouble du rythme confirmé", "Étude électrophysiologique endocavitaire en urgence")))
C(Carte("palp-w-paral2", "237-03", "methodologie", "Parallélisme électro-clinique", "single", 6,
    "Palpitations rares et brèves : examen pour obtenir le parallélisme ?",
    ["Moniteur d’événements ou implantable"],
    ["Enregistrement prolongé", "Holter non contributif", "Symptôme rare"],
    "Enregistrer le symptôme",
    "Si les symptômes sont rares, le Holter 24-48 h est souvent non contributif : enregistreur d’événements déclenché par le patient, objets connectés, puis Holter implantable si symptômes graves et rares.",
    ESC, saisie=unique("+Moniteur d’événements ou implantable", "ECG de repos répété", "Échocardiographie", "Épreuve d’effort de dépistage sur tapis roulant")))
C(Carte("palp-w-bilan", "237-04", "biologie", "Examens initiaux", "single", 6,
    "Palpitations : dosage biologique de première intention ?",
    ["TSH"],
    ["Thyroïde", "Tachycardie", "Hormone"],
    "Cause endocrinienne",
    "Bilan initial des palpitations : ECG 12 dérivations, ionogramme (kaliémie, magnésémie), TSH, NFS (anémie), ± échocardiographie et Holter selon l’orientation.",
    CNEC, saisie=unique("+TSH", "Troponine", "D-dimères", "Cortisol libre urinaire des 24 h")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("palp-y-ur1", "237-02", "signes", "Palpitations d’effort", "single", 5,
    "Palpitations déclenchées par l’effort : risque à craindre ?",
    ["Arythmie ventriculaire"],
    ["Effort", "Ventricule", "Mort subite"],
    "Gravité",
    "Des palpitations à l’effort, avec syncope ou sur cardiopathie, font craindre une arythmie ventriculaire et imposent un bilan cardiologique rapide (ECG, échocardiographie, épreuve d’effort).",
    CNEC, saisie=unique("+Arythmie ventriculaire", "Extrasystoles auriculaires bénignes", "Tachycardie sinusale d’anxiété", "Crise d’angoisse avec hyperventilation")))
C(Carte("palp-y-ur2", "237-02", "maladies", "FA pré-excitée", "single", 6,
    "Tachycardie irrégulière à QRS larges variables chez un jeune : diagnostic ?",
    ["FA pré-excitée"],
    ["Wolff-Parkinson-White", "Faisceau accessoire", "Irrégulière"],
    "ECG urgent",
    "La fibrillation atriale sur faisceau accessoire (Wolff-Parkinson-White) donne des QRS larges, variables et irréguliers à fréquence très rapide : risque de fibrillation ventriculaire ; choc électrique si mal tolérée, éviter les freinateurs nodaux.",
    ESC, saisie=unique("+FA pré-excitée", "Tachycardie sinusale", "Flutter atrial commun 2/1", "Extrasystoles auriculaires")))
C(Carte("palp-y-ur3", "237-02", "prises-en-charge", "Tachycardie mal tolérée", "truefalse", 5,
    "Tachycardie mal tolérée aux urgences : vrai ou faux ?",
    ["Vrai"],
    ["Instabilité", "Électrique", "Défibrillateur"],
    "Conduite",
    "Une tachycardie avec signes de mauvaise tolérance (hypotension, insuffisance cardiaque aiguë, douleur, troubles de conscience) impose une cardioversion électrique ; en cas de FA pré-excitée, éviter vérapamil, diltiazem, digoxine et adénosine.",
    ESC, saisie=vrai_faux("V Le choc électrique est indiqué si mauvaise tolérance | Le choc électrique est contre-indiqué si mauvaise tolérance",
                          "V Les freinateurs nodaux sont évités en cas de FA pré-excitée | Les freinateurs nodaux sont préférés en cas de FA pré-excitée",
                          "V Une insuffisance cardiaque aiguë est un signe de gravité | Une insuffisance cardiaque aiguë est un signe rassurant")))
C(Carte("palp-y-ur4", "237-02", "signes", "ECG à faire en urgence", "multi", 5,
    "Aspects ECG imposant une prise en charge urgente devant des palpitations ?",
    ["Tachycardie à QRS larges régulière", "Bloc atrioventriculaire complet", "QT corrigé très allongé"],
    ["Ventricule", "Conduction", "Torsades"],
    "Diagnostics ECG",
    "Diagnostics ECG urgents : tachycardie à QRS larges (TV jusqu’à preuve du contraire), FA pré-excitée, bloc atrioventriculaire de haut degré, QT long ou syndrome de Brugada (risque de mort subite).",
    ESC, saisie=multiple("+Tachycardie à QRS larges régulière", "+Bloc atrioventriculaire complet", "+QT corrigé très allongé", "Extrasystoles auriculaires isolées", "Arythmie sinusale respiratoire")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("palp-z-jo1", "237-07", "maladies", "Maladie de Bouveret", "truefalse", 5,
    "Tachycardie jonctionnelle (maladie de Bouveret) : vrai ou faux ?",
    ["Vrai"],
    ["Jeune", "Nœud", "Fréquence"],
    "Clinique",
    "La tachycardie jonctionnelle (maladie de Bouveret) touche le sujet jeune : début et fin brutaux, tachycardie régulière à QRS fins à 150-250/min, mécanisme de réentrée intranodale (ou voie accessoire).",
    CNEC, saisie=vrai_faux("V Elle touche surtout le sujet jeune | Elle touche surtout le sujet de plus de 80 ans",
                           "V Elle est régulière à QRS fins | Elle est irrégulière à QRS larges",
                           "V Son mécanisme est une réentrée | Son mécanisme est une automaticité sinusale")))
C(Carte("palp-z-jo2", "237-07", "medicaments", "Adénosine", "single", 5,
    "Tachycardie jonctionnelle bien tolérée, échec des manœuvres vagales : traitement ?",
    ["Adénosine IV"],
    ["Nœud", "Bolus", "Scope"],
    "Réduction",
    "Après échec des manœuvres vagales : adénosine (ou ATP) IV en bolus sous scope en l’absence de contre-indication (asthme) ; choc électrique si mauvaise tolérance.",
    ESC, saisie=unique("+Adénosine IV", "Digoxine orale", "Amiodarone orale au long cours", "Atropine IV")))
C(Carte("palp-z-jo3", "237-07", "seuils", "Fréquence", "single", 5,
    "Tachycardie jonctionnelle : à quelle fréquence bat le cœur ?",
    ["150 à 250/min"],
    ["Régulière", "Rapide", "Battements"],
    "ECG",
    "La tachycardie jonctionnelle est régulière, à QRS fins, entre 150 et 250/min.",
    CNEC, saisie=unique("+150 à 250/min", "60 à 100/min", "40 à 60/min", "300 à 400/min")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("palp-q-es1", "237-05", "signes", "ESV : ressenti", "single", 4,
    "Extrasystoles : sensation typiquement décrite ?",
    ["Raté puis coup fort"],
    ["Pause", "Palpitation", "Repos compensateur"],
    "Symptôme",
    "Les extrasystoles sont ressenties comme un raté suivi d’un coup fort (repos compensateur) ; ESA : onde P prématurée de morphologie différente, QRS fin ; ESV : QRS large prématuré sans P, repos compensateur ; rechercher une cardiopathie sous-jacente si ESV nombreuses ou polymorphes.",
    CNEC, saisie=unique("+Raté puis coup fort", "Accélération progressive", "Douleur constrictive", "Malaise à l’effort")))
C(Carte("palp-q-es2", "237-05", "biologie", "ESV : bilan", "multi", 5,
    "ESV fréquentes : examens recherchant une cardiopathie ?",
    ["Échocardiographie", "Holter ECG", "Kaliémie"],
    ["Structure", "Quantification", "Ionogramme"],
    "Bilan",
    "Devant des ESV fréquentes ou polymorphes : échocardiographie (cardiopathie), Holter ECG (charge), épreuve d’effort, ionogramme (hypokaliémie).",
    ESC, saisie=multiple("+Échocardiographie", "+Holter ECG", "+Kaliémie", "Fibroscopie", "Spirométrie")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("palp-f-def1", "237-01", "methodologie", "Palpitations : diagnostic", "single", 5,
    "Palpitations : examen clé du diagnostic ?",
    ["ECG pendant le symptôme"],
    ["Enregistrement", "Concordance"],
    "Démarche",
    "Palpitations : symptôme subjectif (perception anormale des battements cardiaques), qui ne correspond pas forcément à un trouble du rythme ; l’enregistrement ECG pendant le symptôme (ECG, Holter, moniteur d’événements) est la clé du diagnostic.",
    ESC, saisie=unique("+ECG pendant le symptôme", "Échocardiographie", "Épreuve d’effort", "Dosage de la TSH")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("palp-d-nev1", "237-09", "maladies", "Névrose cardiaque", "single", 4,
    "Palpitations « névrose cardiaque » : condition pour la retenir ?",
    ["Bilan normal avec parallélisme électro-clinique"],
    ["Élimination", "Holter"],
    "Diagnostic",
    "La « névrose cardiaque » (palpitations anxieuses) est un diagnostic d’élimination : on la retient seulement après un bilan normal avec parallélisme électro-clinique (ECG ou Holter pendant les symptômes : rythme sinusal), en l’absence de cardiopathie et de cause organique. Prise en charge : réassurance, prise en charge de l’anxiété.",
    CNEC, saisie=unique("+Bilan normal avec parallélisme électro-clinique", "Âge de moins de 30 ans", "Antécédent d’anxiété", "Palpitations à l’effort")))
C(Carte("palp-d-nev2", "237-09", "prises-en-charge", "Palpitations anxieuses", "single", 5,
    "Palpitations sinusales anxieuses, bilan normal : prise en charge ?",
    ["Réassurance, prise en charge de l’anxiété"],
    ["Bénin", "Psychologique"],
    "Attitude",
    "Réassurance, explication, prise en charge de l’anxiété ; pas d’antiarythmique.",
    CNEC, saisie=unique("+Réassurance, prise en charge de l’anxiété", "Amiodarone au long cours", "Ablation par radiofréquence", "Anticoagulation curative")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("palp-b-ex1", "237-04", "biologie", "ECG pendant la crise", "single", 4,
    "Palpitations : moment idéal de l’ECG ?",
    ["Pendant la crise"],
    ["Documenter", "Tracé"],
    "Moment",
    "Bilan initial des palpitations : ECG 12 dérivations pendant la crise si possible (sinon intercritique : pré-excitation, QT long), ionogramme, TSH, NFS, selon le contexte troponine ; Holter ECG, enregistreur d’événements ou implantable si crises rares, épreuve d’effort si palpitations d’effort, échocardiographie.",
    CNEC, saisie=unique("+Pendant la crise", "À distance de 3 mois", "Après l’effort maximal", "Le matin à jeun")))
C(Carte("palp-b-ex2", "237-04", "biologie", "Crises rares", "single", 5,
    "Palpitations mensuelles brèves : enregistrement ?",
    ["Enregistreur d’événements"],
    ["Rare", "Holter"],
    "Examen",
    "Si les crises sont trop rares pour un Holter de 24-48 h : enregistreur d’événements externe, voire implantable.",
    ESC, saisie=unique("+Enregistreur d’événements", "Holter de 24 heures", "Échocardiographie de stress", "Coronarographie")))
C(Carte("palp-b-ex3", "237-04", "biologie", "Bilan biologique des palpitations", "multiple", 4,
    "Palpitations : biologie initiale ?",
    ["Kaliémie", "TSH", "Hémoglobine"],
    ["Ionogramme", "Thyroïde"],
    "Biologie",
    "Biologie initiale : ionogramme (kaliémie, magnésémie), TSH, NFS ; troponine selon le contexte.",
    CNEC, saisie=multiple("+Kaliémie", "+TSH", "+Hémoglobine", "Lipase", "Électrophorèse des protides")))
C(Carte("palp-b-wpw1", "237-08", "signes", "ECG de pré-excitation", "multiple", 4,
    "ECG de pré-excitation : signes ?",
    ["PR court", "Onde delta", "QRS large"],
    ["Voie accessoire", "Kent"],
    "ECG",
    "Pré-excitation ventriculaire par une voie accessoire (faisceau de Kent) : PR court, onde delta, QRS élargi, troubles de repolarisation secondaires. Le syndrome de WPW associe la pré-excitation à des tachycardies. Danger : fibrillation atriale pré-excitée transmise rapidement aux ventricules, risque de fibrillation ventriculaire ; ne pas donner de ralentisseurs nodaux.",
    ESC, saisie=multiple("+PR court", "+Onde delta", "+QRS large", "Onde epsilon", "Sus-décalage en dôme")))
C(Carte("palp-b-wpw2", "237-08", "prises-en-charge", "FA pré-excitée", "single", 5,
    "FA pré-excitée : classe à proscrire ?",
    ["Ralentisseurs nodaux"],
    ["Voie accessoire", "Fibrillation ventriculaire"],
    "Danger",
    "Dans une FA pré-excitée, les ralentisseurs nodaux (vérapamil, digoxine, bêtabloquants, adénosine) favorisent la conduction par la voie accessoire et la fibrillation ventriculaire ; choc électrique si instable, sinon ajmaline ou flécaïnide.",
    ESC, saisie=unique("+Ralentisseurs nodaux", "Choc électrique externe", "Flécaïnide intraveineuse", "Anticoagulation curative")))
C(Carte("palp-b-wpw3", "237-08", "maladies", "Syndrome de WPW", "single", 4,
    "Syndrome de Wolff-Parkinson-White : définition ?",
    ["Pré-excitation + tachycardies"],
    ["Voie accessoire", "Kent"],
    "Définition",
    "Le syndrome de WPW associe une pré-excitation ventriculaire à l’ECG et des tachycardies (réentrée par la voie accessoire, FA pré-excitée).",
    CNEC, saisie=unique("+Pré-excitation + tachycardies", "QT long congénital", "Bloc de branche droit et sus-décalage V1", "BAV du 2e degré Mobitz 1")))

# --- couverture 2026-12 (vague 16) ---

# --- couverture 2026-12 (vague 22) ---
C(Carte("palp-c-urg2", "237-02", "signes", "FA préexcitée", "unique", 4,
    "ECG : QRS larges irréguliers à fréquence très rapide chez un jeune : diagnostic ?",
    ["FA sur faisceau accessoire"],
    ["Wolff-Parkinson-White", "Urgence"],
    "Diagnostic ECG",
    "La fibrillation atriale sur faisceau accessoire (WPW) donne des QRS larges, irréguliers, à fréquence très rapide : risque de fibrillation ventriculaire ; éviter les bradycardisants nodaux.",
    ESC, saisie=unique("+FA sur faisceau accessoire", "Tachycardie sinusale", "Flutter 2/1", "Extrasystoles isolées")))
C(Carte("palp-c-urg3", "237-02", "signes", "Diagnostics ECG urgents", "match", 3,
    "Tracé ECG et diagnostic urgent : appariez.",
    ["Appariement"],
    ["Rythme", "Urgence"],
    "ECG",
    "Tachycardie régulière à QRS larges : tachycardie ventriculaire jusqu’à preuve du contraire. QRS larges irréguliers très rapides : FA préexcitée. Bloc atrioventriculaire complet : dissociation atrioventriculaire. QT long avec torsades : risque de mort subite.",
    CNEC, saisie=appariement(("Tachycardie régulière à QRS larges", "Tachycardie ventriculaire"), ("QRS larges irréguliers très rapides", "FA préexcitée"), ("Dissociation atrioventriculaire", "BAV complet"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("palp-p-esv1", "237-05", "etiologies", "Extrasystoles ventriculaires", "multiple", 3,
    "ESV nombreuses : bilan ?",
    ["Échocardiographie", "Ionogramme sanguin", "Épreuve d’effort"],
    ["Rythme", "Bilan"],
    "Bilan",
    "Les ESV (QRS larges > 120 ms, non précédés d’onde P) nombreuses imposent un bilan : rechercher une cardiopathie sous-jacente (échocardiographie), un trouble ionique (kaliémie, magnésémie), épreuve d’effort, Holter ; les ESA ont un QRS fin habituellement.",
    CNEC, saisie=multiple("+Échocardiographie", "+Ionogramme sanguin", "+Épreuve d’effort", "Ponction lombaire", "Fibroscopie bronchique")))
C(Carte("palp-p-esv2", "237-05", "signes", "ESA ou ESV", "match", 3,
    "Aspect ECG et type d’extrasystole : appariez.",
    ["Appariement"],
    ["Rythme", "ECG"],
    "Reconnaissance",
    "Extrasystole atriale : onde P prématurée, QRS fin habituellement. Extrasystole ventriculaire : QRS large > 120 ms, non précédé d’onde P, repos compensateur. Extrasystole jonctionnelle : QRS fin sans onde P visible ou P rétrograde.",
    CNEC, saisie=appariement(("P prématurée et QRS fin", "Extrasystole atriale"), ("QRS large sans onde P", "Extrasystole ventriculaire"), ("QRS fin avec P rétrograde", "Extrasystole jonctionnelle"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("palp-q2-def1", "237-01", "signes", "Palpitations", "truefalse", 2,
    "Palpitations : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cœur", "Perception"],
    "Définition",
    "Perception anormale des battements cardiaques, décrits comme rapides, forts ou irréguliers. Elles ne correspondent pas forcément à un trouble du rythme (anxiété, anémie, hyperthyroïdie). Documenter : ECG per-critique, Holter, moniteur d’événements ou implantable selon la fréquence.",
    CNEC, saisie=vrai_faux("V Pas forcément un trouble du rythme | Équivalent d’un trouble du rythme", "V Moniteur d’événements si rares | Holter de 24 h si mensuelles", "V Hyperthyroïdie : cause possible | Hyperthyroïdie : sans lien")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("palp-u2-nev1", "237-09", "maladies", "Névrose cardiaque", "truefalse", 3,
    "« Névrose cardiaque » devant des palpitations : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anxiété", "Palpitations"],
    "Élimination",
    "La « névrose cardiaque » (palpitations anxieuses) est un diagnostic d’élimination, posé en l’absence de cardiopathie et de cause organique (hyperthyroïdie, anémie, trouble du rythme) : ECG, Holter pendant les symptômes. Une tachycardie sinusale contemporaine des symptômes est rassurante.",
    CNEC, saisie=vrai_faux("V Diagnostic d’élimination | Diagnostic posé d’emblée sur le terrain anxieux", "V Éliminer une hyperthyroïdie | Bilan thyroïdien inutile", "V Holter pendant les symptômes | Holter inutile si anxiété")))
C(Carte("palp-u2-exa1", "237-04", "biologie", "Bilan initial des palpitations", "match", 3,
    "Associer chaque situation de palpitations à l’examen adapté.",
    ["Appariement"],
    ["Rythme", "Enregistrement"],
    "Examens",
    "Bilan initial des palpitations : ECG de repos, TSH, NFS, ionogramme, selon le contexte troponine. Holter de 24-48 h si crises quotidiennes ; si les crises sont trop rares pour un Holter de 24-48 h, moniteur d’événements ou Holter implantable. Épreuve d’effort si palpitations d’effort. Échocardiographie pour une cardiopathie ; exploration électrophysiologique selon le cas.",
    CNEC, saisie=appariement(("Crises quotidiennes", "Holter 24-48 h"), ("Crises rares et brèves", "Moniteur implantable"), ("Survenue à l’effort", "Épreuve d’effort"))))
C(Carte("palp-u2-wpw1", "237-08", "maladies", "Wolff-Parkinson-White", "multiple", 3,
    "Syndrome de Wolff-Parkinson-White : caractéristiques ?",
    ["PR court", "Onde delta", "QRS élargi", "Risque de FA pré-excitée", "Bloc auriculoventriculaire du 1er degré"],
    ["Voie accessoire", "Kent"],
    "Pré-excitation",
    "Le syndrome de WPW associe une pré-excitation ventriculaire à l’ECG (PR court, onde delta, QRS élargi, troubles de repolarisation secondaires) et des tachycardies. Pré-excitation ventriculaire par une voie accessoire (faisceau de Kent). Danger : fibrillation atriale pré-excitée transmise rapidement aux ventricules, avec risque de fibrillation ventriculaire ; éviter les ralentisseurs nodaux qui favorisent la conduction par la voie accessoire.",
    CNEC, saisie=multiple("+PR court", "+Onde delta", "+QRS élargi", "+Risque de FA pré-excitée", "Bloc auriculoventriculaire du 1er degré", "PR allongé")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("palp-b3-bouv1", "237-07", "signes", "Maladie de Bouveret : ECG", "multiple", 2,
    "Tachycardie jonctionnelle (maladie de Bouveret) : caractéristiques ?",
    ["QRS fins réguliers", "Ondes P rétrogrades", "Début et fin brutaux"],
    ["Tachycardie", "ECG"],
    "ECG",
    "Tachycardie jonctionnelle (maladie de Bouveret) : début et fin brutaux, sujet jeune, tachycardie régulière à QRS fins 150 à 250/min, ondes P rétrogrades ; réentrée intranodale ou par voie accessoire ; traitement de la crise : manœuvres vagales, adénosine (ATP) IV en bolus sous scope en l’absence de contre-indication, choc électrique si mauvaise tolérance.",
    CNEC, saisie=multiple("+QRS fins réguliers", "+Ondes P rétrogrades", "+Début et fin brutaux", "Rythme irrégulier", "QRS larges")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("palp-c3-wpw1", "237-08", "signes", "WPW : complication", "unique", 3,
    "WPW : complication rythmique la plus redoutée ?",
    ["FA dégénérant en fibrillation ventriculaire"],
    ["ECG", "Voie accessoire"],
    "Complication",
    "Syndrome de WPW : pré-excitation ventriculaire par une voie accessoire (PR court, onde delta, QRS élargi, troubles de repolarisation secondaires) associée à des tachycardies ; risque de fibrillation atriale pré-excitée transmise rapidement aux ventricules, avec risque de fibrillation ventriculaire ; éviter les ralentisseurs nodaux qui favorisent la conduction par la voie accessoire ; ablation par radiofréquence.",
    CNEC, saisie=unique("+FA dégénérant en fibrillation ventriculaire", "Bloc auriculo-ventriculaire complet", "Bradycardie sinusale isolée", "Torsades de pointes favorisées par un QT court congénital")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("palp-g3-wpw1", "237-08", "prises-en-charge", "WPW : traitement définitif", "unique", 2,
    "Syndrome de Wolff-Parkinson-White symptomatique : traitement de référence ?",
    ["Ablation par radiofréquence"],
    ["Rythme", "Pré-excitation"],
    "Traitement",
    "Syndrome de Wolff-Parkinson-White : pré-excitation (PR court, onde delta) avec tachycardies ; FA pré-excitée : risque de fibrillation ventriculaire, ralentisseurs nodaux contre-indiqués (adénosine, vérapamil, digoxine, bêtabloquants IV), cardioversion ; traitement de référence : ablation de la voie accessoire par radiofréquence.",
    ESC, saisie=unique("+Ablation par radiofréquence", "Digoxine au long cours", "Vérapamil au long cours", "Stimulateur cardiaque double chambre")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("palp-k3-sin1", "237-06", "signes", "Tachycardie sinusale", "multiple", 2,
    "Tachycardie sinusale : causes ?",
    ["Embolie pulmonaire", "Sevrage en bêtabloquant", "Phéochromocytome"],
    ["ECG", "Pouls"],
    "Sinusale",
    "Tachycardie sinusale : onde P positive en DI, DII, DIII avant chaque QRS, fréquence > 100/min, accélération et ralentissement progressifs ; causes : fièvre, anémie, hypovolémie, douleur, anxiété, hyperthyroïdie, embolie pulmonaire, insuffisance cardiaque, grossesse, phéochromocytome, bêta-2 mimétiques, sevrage en bêtabloquant.",
    CNEC, saisie=multiple("+Embolie pulmonaire", "+Sevrage en bêtabloquant", "+Phéochromocytome", "Hypothyroïdie profonde", "Hypothermie")))
C(Carte("palp-k3-jonc1", "237-07", "prises-en-charge", "Tachycardie jonctionnelle : traitement", "order", 2,
    "Tachycardie jonctionnelle bien tolérée : remettre la conduite dans l’ordre",
    ["Ordre"],
    ["Cœur", "Crise"],
    "Bouveret",
    "Maladie de Bouveret : tachycardie par réentrée intranodale ou par voie accessoire ; traitement de la crise : manœuvres vagales (Valsalva modifiée), puis adénosine IV en bolus sous scope en l’absence de contre-indication ; choc électrique si mauvaise tolérance ; ablation par radiofréquence si crises répétées.",
    ESC, saisie=ordre("Manœuvre de Valsalva modifiée", "Adénosine IV en bolus sous scope", "Ablation par radiofréquence si récidives")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("palp-m3-wpw1", "237-08", "signes", "Wolff-Parkinson-White", "truefalse", 2,
    "ECG de Wolff-Parkinson-White : vrai ou faux ?",
    ["Vrai/Faux"],
    ["ECG", "Voie"],
    "WPW",
    "Le syndrome de WPW associe une pré-excitation ventriculaire à l’ECG (PR court < 120 ms, onde delta, QRS élargi, troubles de repolarisation secondaires) par une voie accessoire et des tachycardies ; risque de fibrillation atriale pré-excitée transmise rapidement aux ventricules (mort subite) ; éviter les ralentisseurs nodaux qui favorisent la conduction par la voie accessoire ; ablation de la voie accessoire par radiofréquence.",
    ESC, saisie=vrai_faux("V PR court avec onde delta | PR long sans onde delta", "V Ablation par radiofréquence | Pacemaker définitif", "F Ralentisseurs nodaux recommandés | Ralentisseurs nodaux contre-indiqués")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("palp-o3-wpw1", "237-08", "signes", "Wolff-Parkinson-White", "truefalse", 2,
    "Syndrome de Wolff-Parkinson-White : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Voie accessoire", "ECG"],
    "WPW",
    "Le syndrome de WPW associe une pré-excitation ventriculaire à l’ECG (PR court < 120 ms, onde delta, QRS élargi, troubles de repolarisation secondaires) et des tachycardies (réciproques ; risque de fibrillation atriale pré-excitée transmise rapidement aux ventricules avec risque de fibrillation ventriculaire) ; éviter les ralentisseurs nodaux qui favorisent la conduction par la voie accessoire ; ablation de la voie.",
    CNEC, saisie=vrai_faux("V PR court | PR long", "V Onde delta | Onde U", "F Vérapamil recommandé en FA pré-excitée | Vérapamil contre-indiqué en FA pré-excitée")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("palp-q3-ecg1", "237-08", "signes", "WPW : ECG", "unique", 2,
    "Pré-excitation de Wolff-Parkinson-White : aspect ECG ?",
    ["PR court, onde delta, QRS large"],
    ["ECG", "Voie accessoire"],
    "ECG",
    "Syndrome de Wolff-Parkinson-White : pré-excitation ventriculaire à l’ECG par une voie accessoire (PR court < 120 ms, onde delta, QRS élargi) associée à des tachycardies ; risque de fibrillation atriale pré-excitée transmise rapidement aux ventricules (mort subite) ; éviter les ralentisseurs nodaux qui favorisent la conduction par la voie accessoire ; ablation de la voie accessoire.",
    CNEC, saisie=unique("+PR court, onde delta, QRS large", "PR long, onde Q, sus-décalage ST", "QT long, onde U, T plate", "PR normal, onde epsilon, BBD")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("palp-r3-gra1", "237-02", "signes", "Palpitations : signes d’alerte", "multiple", 2,
    "Palpitations : éléments imposant un bilan cardiologique rapide ?",
    ["Survenue à l’effort", "Syncope associée", "Cardiopathie connue", "Mort subite familiale"],
    ["Rythme", "Alerte"],
    "Alerte",
    "Palpitations : une syncope, une douleur thoracique, une dyspnée, une mauvaise tolérance hémodynamique, des palpitations survenant à l’effort, une cardiopathie connue ou des antécédents familiaux de mort subite imposent un bilan cardiologique rapide ; une tachycardie mal tolérée impose un ECG immédiat ; diagnostics ECG urgents : TV, FA pré-excitée, flutter 1/1.",
    CNEC, saisie=multiple("+Survenue à l’effort", "+Syncope associée", "+Cardiopathie connue", "+Mort subite familiale", "Survenue au repos chez un jeune anxieux", "Palpitations brèves après un café")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("palp-t3-sin1", "237-06", "etiologies", "Tachycardie sinusale de repos", "multiple", 2,
    "Tachycardie sinusale de repos : situations pouvant l’expliquer ?",
    ["Bêta-2 mimétiques", "Grossesse", "Insuffisance cardiaque"],
    ["Cœur", "Repos"],
    "Situations",
    "Tachycardie sinusale : fréquence > 100/min, onde P sinusale avant chaque QRS ; causes : fièvre, anémie, hypovolémie, douleur, anxiété, hyperthyroïdie, grossesse, insuffisance cardiaque, embolie pulmonaire, médicaments (bêta-2 mimétiques), excitants ; les bêtabloquants et l’hypothyroïdie ralentissent.",
    CNEC, saisie=multiple("+Bêta-2 mimétiques", "+Grossesse", "+Insuffisance cardiaque", "Bêtabloquants", "Hypothyroïdie")))
C(Carte("palp-t3-ce1", "237-07", "prises-en-charge", "Jonctionnelle mal tolérée", "unique", 2,
    "Tachycardie jonctionnelle mal tolérée : traitement ?",
    ["Choc électrique externe"],
    ["Cœur", "Instabilité"],
    "Traitement",
    "Tachycardie jonctionnelle (maladie de Bouveret), par réentrée intranodale ou par voie accessoire : QRS fins, réguliers, 150-250/min ; traitement de la crise : manœuvres vagales, puis adénosine IV si échec ; choc électrique si mauvaise tolérance ; ablation par radiofréquence si récidives.",
    ESC, saisie=unique("+Choc électrique externe", "Manœuvres vagales prolongées", "Bêtabloquant per os", "Surveillance simple")))
C(Carte("palp-t3-imp1", "237-01", "imagerie", "Palpitations rares : documentation", "unique", 2,
    "Palpitations rares et brèves, Holter normal : moyen de documentation ?",
    ["Moniteur ECG implantable"],
    ["Cœur", "Rythme"],
    "Documentation",
    "Palpitations : perception anormale des battements cardiaques, décrits comme rapides, forts ou irréguliers ; documenter le trouble du rythme : ECG pendant la crise, Holter, moniteur d’événements ou moniteur ECG implantable selon la fréquence des symptômes.",
    ESC, saisie=unique("+Moniteur ECG implantable", "Échocardiographie transthoracique de repos", "Épreuve d’effort", "Scintigraphie myocardique")))

# --- questions nouvelles v69 ---
C(Carte("v69-237-01", "237-03", "biologie", "Palpitations de chaque jour", "unique", 4,
    "Palpitations tous les jours : quel enregistrement choisir ?",
    ["Holter ECG de 24 heures"],
    ["Symptôme fréquent", "Non invasif"],
    "Enregistrer une journée",
    "La durée d’enregistrement s’adapte à la fréquence des symptômes : Holter s’ils sont quotidiens, enregistreur d’événements s’ils sont mensuels, implantable s’ils sont rares et graves.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Holter ECG de 24 heures", "Moniteur implantable", "ECG annuel", "Électroencéphalogramme")))
C(Carte("v69-237-02", "237-03", "biologie", "Palpitations d’effort", "unique", 4,
    "Palpitations seulement en courant : quel examen les reproduit sous ECG ?",
    ["Épreuve d’effort"],
    ["Tapis ou vélo", "Surveillance médicale"],
    "Reproduire la situation",
    "L’épreuve d’effort provoque le symptôme sous enregistrement : on cherche un trouble du rythme d’effort ou une ischémie.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Épreuve d’effort", "Test d’inclinaison", "ECG de repos", "Échographie de repos")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-237-01", "237-01", "maladies", "Palpitations", "unique", 5,
    "Début et fin brusques, cœur régulier à 180/min : trouble ?",
    ["Tachycardie jonctionnelle"],
    ["Maladie de Bouveret", "Manœuvre vagale"],
    "Diagnostic",
    "Bouveret : début et fin brusques, jeune, manœuvre vagale efficace.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Tachycardie jonctionnelle", "Tachycardie ventriculaire", "Tachycardie sinusale", "Extrasystoles")))
C(Carte("v70-237-02", "237-03", "prises-en-charge", "Palpitations", "unique", 5,
    "Palpitations deux fois par an avec syncope : outil ?",
    ["Holter implantable"],
    ["3 ans d’enregistrement", "Sous-cutané"],
    "Prise en charge",
    "Moniteur implantable : jusqu’à 3 ans, pour symptômes rares et graves.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Holter implantable", "Télésurveillance tensionnelle", "Holter de 24 h", "Épreuve d’effort")))
C(Carte("v70-237-03", "237-03", "sante-publique", "Palpitations", "unique", 5,
    "Patient symptomatique : que lui apprendre à faire pendant la crise ?",
    ["Prendre son pouls"],
    ["Régulier ou non", "Compter"],
    "Santé publique",
    "Noter fréquence, régularité, début et fin, et enregistrer un ECG.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Prendre son pouls", "S’allonger au soleil", "Boire du café", "Dormir")))
C(Carte("v70-237-04", "237-03", "maladies", "Palpitations", "unique", 5,
    "Palpitations avec ECG sinusal à 85/min répété pendant la crise : piste ?",
    ["Anxiété"],
    ["Trouble panique", "Rassurer"],
    "Diagnostic",
    "Le rythme sinusal en crise écarte l’arythmie : anxiété, éréthisme.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Anxiété", "TV", "Flutter", "Wolff-Parkinson-White")))
C(Carte("v70-237-05", "237-05", "prises-en-charge", "Palpitations", "unique", 5,
    "ESV isolées sur cœur sain : traitement ?",
    ["Rassurer"],
    ["Café, tabac, sommeil", "ETT normale"],
    "Prise en charge",
    "Bénignes : hygiène de vie, bêtabloquant si gêne.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Rassurer", "Défibrillateur", "Amiodarone", "Anticoagulant")))
C(Carte("v70-237-06", "237-06", "etiologies", "Tachycardie sinusale", "unique", 5,
    "Tachycardie sinusale en post-opératoire : cause grave à éliminer ?",
    ["Embolie pulmonaire"],
    ["Hémorragie aussi", "Dyspnée"],
    "Étiologie",
    "Toujours chercher : douleur, fièvre, saignement, embolie, sevrage.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Embolie pulmonaire", "Ennui", "Hypothyroïdie", "Péricardite chronique")))
C(Carte("v70-237-07", "237-06", "signes", "Tachycardie sinusale", "unique", 5,
    "Tachycardie sinusale : comment débute-t-elle ?",
    ["Progressivement"],
    ["Finit de même", "Contraire du Bouveret"],
    "Sémiologie",
    "Début et fin progressifs, fréquence variable : sinusal.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Progressivement", "Par une syncope", "Par une pause", "Par un choc")))
C(Carte("v70-237-08", "237-06", "seuils", "Tachycardie sinusale", "unique", 5,
    "Fréquence sinusale maximale théorique à 50 ans ?",
    ["170/min"],
    ["Formule d’Astrand", "Épreuve d’effort"],
    "Seuil",
    "FMT = 220 − âge : au-delà, chercher une arythmie.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+170/min", "100/min", "250/min", "300/min")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-237-09", "237-01", "etiologies", "Palpitations", "unique", 5,
    "Palpitations à début et fin progressifs, 120/min : quelle origine ?",
    ["Sinusale"],
    ["Effort, anémie, anxiété", "Causes extracardiaques"],
    "Étiologie",
    "TSH, NFS et grossesse à vérifier.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Sinusale", "Jonctionnelle", "Ventriculaire", "Atriale focale")))
C(Carte("v70-237-10", "237-03", "sante-publique", "Palpitations", "unique", 5,
    "Sur cent patients avec palpitations, combien ont un trouble du rythme prouvé ?",
    ["≈ 40"],
    ["Anxiété fréquente", "ECG per-critique"],
    "Santé publique",
    "Anxiété ou panique expliquent environ un tiers des cas.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+≈ 40", "≈ 1", "≈ 5", "≈ 95")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-237-11", "237-05", "signes", "Extrasystoles", "unique", 6,
    "Une ESV après chaque battement normal : quel terme ?",
    ["Bigéminisme"],
    ["Pouls lent trompeur", "Un sur deux"],
    "Sémiologie",
    "Trigéminisme : une extrasystole tous les trois battements.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Bigéminisme", "Doublet", "Salve", "Trigéminisme")))
C(Carte("v70-237-12", "237-06", "mecanismes", "Tachycardie sinusale", "unique", 6,
    "Fièvre : de combien monte le pouls par degré ?",
    ["10 battements/min"],
    ["Adulte", "Dissociation dans la typhoïde"],
    "Nombre",
    "Un pouls trop rapide pour la fièvre fait chercher une hypovolémie.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+10 battements/min", "1 battement/min", "40 battements/min", "60 battements/min")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-237-13", "237-01", "etiologies", "Palpitations", "unique", 6,
    "Palpitations d’un adolescent : quel produit très caféiné rechercher ?",
    ["Boisson énergisante"],
    ["Arythmies décrites", "Alcool associé"],
    "Étiologie",
    "Chercher aussi cannabis, cocaïne et décongestionnants.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Boisson énergisante", "Lait végétal", "Jus de pomme", "Eau minérale")))
C(Carte("v70-237-14", "237-02", "signes", "Palpitations", "unique", 7,
    "Palpitations : quel antécédent familial fait craindre un trouble du rythme grave ?",
    ["Mort subite avant 40 ans"],
    ["Canalopathie ou cardiomyopathie", "ECG des apparentés"],
    "Sémiologie",
    "Avis cardiologique rapide.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Mort subite avant 40 ans", "Migraine", "Varices", "Prostatite")))
C(Carte("v70-237-15", "237-02", "imagerie", "Palpitations", "unique", 7,
    "Palpitations : quel aspect ECG de V1 évoque un syndrome de Brugada ?",
    ["ST en dôme puis T négative"],
    ["Fièvre qui démasque", "Bloc droit apparent"],
    "Imagerie",
    "Éviter les bloqueurs sodiques.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+ST en dôme puis T négative", "Microvoltage", "Onde U géante", "PR allongé isolé")))
C(Carte("v70-237-16", "237-03", "signes", "Palpitations", "unique", 7,
    "Palpitations en crise : quelle manœuvre peut arrêter la tachycardie ?",
    ["Valsalva"],
    ["Nœud auriculoventriculaire", "Jambes levées juste après"],
    "Geste",
    "L’arrêt net affirme une réentrée jonctionnelle.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Valsalva", "Heimlich", "Epley", "Hallpike")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-237-17", "237-03", "sante-publique", "Palpitations", "unique", 7,
    "Montre connectée signalant une FA : que faut-il pour l’affirmer ?",
    ["Tracé ECG relu"],
    ["Au moins 30 secondes", "Validation médicale"],
    "Santé publique",
    "Puis bilan et score CHA2DS2-VA.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Tracé ECG relu", "Fréquence affichée", "Avis de l’application", "Trois alertes")))
C(Carte("v70-237-18", "237-05", "etiologies", "Extrasystoles", "unique", 7,
    "ESV : quel trouble ionique rechercher en priorité ?",
    ["Hypokaliémie"],
    ["Diurétiques", "Magnésium aussi"],
    "Étiologie",
    "Correction avant tout antiarythmique.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Hypokaliémie", "Hyponatrémie", "Hypophosphatémie", "Hyperchlorémie")))
C(Carte("v70-237-19", "237-05", "signes", "Extrasystoles", "unique", 7,
    "ESV à l’effort : quel comportement est inquiétant ?",
    ["Elles augmentent"],
    ["Cardiopathie à chercher", "Épreuve d’effort"],
    "Sémiologie",
    "Disparition : plutôt bénin.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Elles augmentent", "Elles disparaissent", "Elles ralentissent", "Elles sont anciennes")))
C(Carte("v70-237-20", "237-06", "etiologies", "Tachycardie sinusale", "unique", 7,
    "Tachycardie sinusale : quelle molécule consommée chercher ?",
    ["Caféine"],
    ["Boissons énergisantes", "Cocaïne aussi"],
    "Étiologie",
    "Traiter la cause, pas la fréquence.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Caféine", "Eau minérale", "Calcium", "Aspirine")))
C(Carte("v70-237-21", "237-07", "signes", "Tachycardie jonctionnelle", "unique", 7,
    "Après une crise jonctionnelle, quel symptôme urinaire ?",
    ["Polyurie"],
    ["Libération de peptide natriurétique", "Urines claires"],
    "Sémiologie",
    "Très évocateur.",
    ("ESC 2019 Guidelines for the management of patients with supraventricular tachycardia. Eur Heart J 2020;41:655-720", "https://doi.org/10.1093/eurheartj/ehz467"), saisie=unique("+Polyurie", "Urine brune", "Hématurie", "Dysurie")))
C(Carte("v70-237-22", "237-07", "maladies", "Tachycardie jonctionnelle", "unique", 7,
    "Tachycardie jonctionnelle récidivante : quel traitement curatif ?",
    ["Ablation par radiofréquence"],
    ["Voie lente ou accessoire", "Succès au-delà de 95 %"],
    "Diagnostic",
    "Risque faible de bloc AV.",
    ("ESC 2019 Guidelines for the management of patients with supraventricular tachycardia. Eur Heart J 2020;41:655-720", "https://doi.org/10.1093/eurheartj/ehz467"), saisie=unique("+Ablation par radiofréquence", "Stimulateur", "Amiodarone à vie", "Défibrillateur")))
C(Carte("v71-237-01", "237-07", "medicaments", "Alternative à l’adénosine", "unique", 6,
    "Tachycardie jonctionnelle chez un asthmatique : quel médicament IV si les manœuvres vagales échouent ?",
    ["Vérapamil"],
    ["Hémodynamique stable", "FEVG conservée"],
    "Traitement",
    "L’adénosine peut provoquer un bronchospasme, et le bêtabloquant est contre-indiqué : vérapamil IV si la fonction ventriculaire est normale.",
    ("ESC 2019 Guidelines for the management of patients with supraventricular tachycardia. Eur Heart J 2020;41:655-720", "https://doi.org/10.1093/eurheartj/ehz467"), saisie=unique("+Vérapamil", "Adénosine", "Propranolol", "Flécaïnide")))
C(Carte("v71-237-02", "237-03", "imagerie", "Au bon moment", "unique", 5,
    "Quand l’ECG apporte-t-il la preuve d’une origine rythmique des palpitations ?",
    ["Pendant les symptômes"],
    ["Parallélisme électro-clinique", "Holter"],
    "Moment",
    "Un tracé normal entre les crises n’élimine rien.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Pendant les symptômes", "Au réveil", "Après guérison", "Au repos complet")))
C(Carte("v71-237-03", "237-03", "imagerie", "Courir sous surveillance", "unique", 3,
    "Quel examen cherche une arythmie qui survient au sport ?",
    ["Épreuve d’effort"],
    ["Tapis ou vélo", "ECG continu"],
    "Examen",
    "On la fait après une échographie pour écarter une contre-indication.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Épreuve d’effort", "Échographie de repos", "Doppler carotidien", "Scanner thoracique")))
C(Carte("v71-237-04", "237-03", "signes", "Compter soi-même", "unique", 2,
    "Que doit apprendre un patient à noter quand son cœur s’emballe ?",
    ["Prendre son pouls"],
    ["Rapide, régulier ou non", "Début brusque"],
    "Geste",
    "Les 60 secondes de comptage orientent déjà le diagnostic.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Prendre son pouls", "Boire de l’eau", "Dormir", "Se peser")))
C(Carte("v71-237-05", "237-03", "prises-en-charge", "Pousser glotte fermée", "unique", 5,
    "Quelle manœuvre simple peut stopper une tachycardie jonctionnelle ?",
    ["Valsalva"],
    ["Souffler dans une seringue", "Jambes levées ensuite"],
    "Manœuvre",
    "La version modifiée réussit près d’une fois sur deux.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Valsalva", "Heimlich", "Lasègue", "Phalen")))
C(Carte("v71-237-06", "237-03", "etiologies", "Rythme innocent", "unique", 5,
    "Palpitations avec rythme sinusal pendant la crise : quelle cause fréquente ?",
    ["Anxiété"],
    ["Anémie, thyroïde à écarter", "Attaque de panique"],
    "Cause",
    "Expliquer le tracé normal est déjà thérapeutique.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Anxiété", "Fibrillation atriale", "Flutter", "Maladie de Bouveret")))
C(Carte("v71-237-07", "237-05", "signes", "Coup dans la poitrine", "unique", 2,
    "Comment le patient raconte-t-il ses battements prématurés ?",
    ["Raté puis coup fort"],
    ["Au repos, le soir", "Pause qui suit"],
    "Sensation",
    "C’est le battement d’après la pause qui est ressenti.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Raté puis coup fort", "Brûlure qui remonte", "Étau qui serre", "Pique à l’inspiration")))
C(Carte("v71-237-08", "237-05", "imagerie", "À l’effort", "unique", 4,
    "Quel comportement des extrasystoles fait craindre une maladie du cœur ?",
    ["Elles augmentent"],
    ["Cardiopathie à chercher", "Épreuve sur tapis"],
    "Évolution",
    "Celles du cœur sain s’effacent quand la fréquence monte.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Elles augmentent", "Elles disparaissent", "Elles diminuent", "Elles restent rares")))
C(Carte("v71-237-09", "237-05", "imagerie", "Un sur deux", "unique", 3,
    "Comment nomme-t-on une extrasystole après chaque battement normal ?",
    ["Bigéminisme"],
    ["Un sur deux", "Pouls ralenti au poignet"],
    "Nom",
    "L’oxymètre affiche alors la moitié de la fréquence réelle.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Bigéminisme", "Trigéminisme", "Doublet", "Salve")))
C(Carte("v71-237-10", "237-05", "prises-en-charge", "Des ratés sans gravité", "unique", 2,
    "Extrasystoles ventriculaires, échographie normale : quelle attitude ?",
    ["Rassurer"],
    ["Moins de café, plus de sommeil", "Bêtabloquant si gêne"],
    "Attitude",
    "On traite si elles sont très nombreuses ou mal tolérées.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Rassurer", "Implanter un défibrillateur", "Prescrire de l’amiodarone", "Interdire le sport")))
C(Carte("v71-237-11", "237-05", "biologie", "Un ion à regarder", "unique", 3,
    "Extrasystoles sous diurétique : quel résultat du ionogramme redouter ?",
    ["Hypokaliémie"],
    ["Magnésium aussi", "Torsades"],
    "Résultat",
    "On vise plus de 4 mmol/L chez le cardiaque.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Hypokaliémie", "Hypernatrémie", "Hypercalcémie", "Hyperchlorémie")))
C(Carte("v71-237-12", "237-03", "imagerie", "Le cœur bat juste", "unique", 3,
    "Symptômes présents et tracé sinusal normal au même instant : que conclure ?",
    ["Origine rythmique écartée"],
    ["Corrélation symptôme-tracé", "Anxiété possible"],
    "Conclusion",
    "C’est la corrélation qui compte, pas la durée du tracé.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Origine rythmique écartée", "Trouble paroxystique confirmé", "Ischémie coronaire probable", "Enregistrement à refaire sous effort")))
C(Carte("v71-237-13", "237-03", "imagerie", "Deux fois par an", "unique", 4,
    "Symptômes deux fois par an, Holter muet : quel enregistreur choisir ?",
    ["Moniteur d’événements ou implantable"],
    ["Corrélation avec le tracé", "Durée de plusieurs mois"],
    "Enregistreur",
    "Plus l’épisode est rare, plus l’enregistrement doit durer.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Moniteur d’événements ou implantable", "Épreuve d’effort maximale", "ECG de repos répété chaque mois", "Mesure ambulatoire de la pression")))
C(Carte("v71-237-14", "237-01", "signes", "Un battement en trop", "unique", 1,
    "Extrasystoles bénignes : quel motif de consultation les révèle le plus ?",
    ["Palpitations"],
    ["Ratés du cœur", "Repos du soir"],
    "Symptôme",
    "Elles sont ressenties comme un raté suivi d’un choc.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Palpitations", "Syncope à l’emporte-pièce", "Douleur thoracique", "Œdèmes")))
C(Carte("v71-237-15", "237-01", "imagerie", "Relier la plainte au tracé", "unique", 2,
    "Corrélation électro-clinique : quelle preuve l’établit ?",
    ["ECG pendant le symptôme"],
    ["Tracé contemporain", "Montre ou Holter utile"],
    "Preuve",
    "Un tracé normal pendant la plainte écarte un trouble du rythme.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+ECG pendant le symptôme", "Échographie cardiaque de repos", "Épreuve d’effort normale", "Troponine négative")))
C(Carte("v71-237-16", "237-01", "imagerie", "Une puce sous la peau", "unique", 2,
    "Syncopes rares et inexpliquées : quel dispositif surveille le cœur pendant trois ans ?",
    ["Moniteur ECG implantable"],
    ["Sous-cutané", "Mémoire en boucle"],
    "Dispositif",
    "Il enregistre les épisodes automatiquement ou à la demande.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Moniteur ECG implantable", "Défibrillateur sous-cutané", "Holter de 24 heures", "Stimulateur double chambre")))
C(Carte("v71-237-17", "237-01", "maladies", "La manœuvre qui arrête tout", "unique", 1,
    "Manœuvre vagale stoppant net les palpitations : quel trouble du rythme ?",
    ["Tachycardie jonctionnelle"],
    ["Réentrée nodale", "Signe de la grenouille"],
    "Trouble",
    "L’adénosine a le même effet diagnostique et thérapeutique.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Tachycardie jonctionnelle", "Fibrillation atriale permanente", "Tachycardie ventriculaire", "Flutter atypique")))
C(Carte("v71-237-18", "237-01", "etiologies", "Le cœur suit l’émotion", "unique", 1,
    "Fièvre, anémie, anxiété : quelle tachycardie provoquent-elles ?",
    ["Sinusale"],
    ["Onde P normale", "Début progressif"],
    "Origine",
    "On traite la cause, pas la fréquence.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Sinusale", "Jonctionnelle réciproque", "Ventriculaire monomorphe", "Atriale focale")))
C(Carte("v71-237-19", "237-01", "etiologies", "La canette du lycéen", "unique", 1,
    "Taurine et caféine à fortes doses : quel produit provoque ces palpitations ?",
    ["Boisson énergisante"],
    ["Canettes", "Adolescent"],
    "Produit",
    "Le mélange avec l’alcool augmente les troubles du rythme.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Boisson énergisante", "Sirop antitussif opiacé", "Cigarette électronique", "Protéines en poudre")))
C(Carte("v71-237-20", "237-06", "signes", "Comme un moteur qui accélère", "unique", 1,
    "Effort, émotion, fièvre : comment le cœur s’accélère-t-il ?",
    ["Progressivement"],
    ["Décélération douce aussi", "Pas de réentrée"],
    "Début",
    "Un début brusque évoque une réentrée.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Progressivement", "Brusquement, comme un déclic", "Par salves", "Un battement sur deux")))
C(Carte("v71-237-21", "237-06", "seuils", "Deux cent vingt moins l’âge", "unique", 1,
    "Test d’effort à 50 ans : quelle fréquence théorique atteindre au plus ?",
    ["170/min"],
    ["Formule d’Astrand", "Sous bêtabloquant, non applicable"],
    "Fréquence",
    "La formule est 220 moins l’âge.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+170/min", "220/min", "130/min", "150/min")))
C(Carte("v71-237-22", "237-06", "mecanismes", "Le pouls suit le thermomètre", "unique", 2,
    "Patient à 40 °C : de combien le cœur accélère-t-il pour chaque degré gagné ?",
    ["10 battements/min"],
    ["Typhoïde : pouls dissocié", "Adulte"],
    "Variation",
    "Un pouls trop lent pour la température évoque une typhoïde.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+10 battements/min", "2 battements/min", "40 battements/min", "60 battements/min")))
C(Carte("v71-237-23", "237-06", "etiologies", "Six cafés par jour", "unique", 1,
    "Café, thé, sodas, boissons énergisantes : quelle molécule accélère le cœur ?",
    ["Caféine"],
    ["Antagoniste de l’adénosine", "Tremblement"],
    "Molécule",
    "Elle bloque les récepteurs de l’adénosine.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Caféine", "Nicotine", "Théobromine du cacao", "Quinine")))
C(Carte("v71-237-24", "237-06", "imagerie", "Une onde avant chaque battement", "unique", 1,
    "Cœur rapide mais commandé par son centre naturel : quel aspect en DII ?",
    ["P positive avant chaque QRS"],
    ["PR constant", "Fréquence variable"],
    "Critère",
    "La fréquence varie avec l’effort et le repos.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+P positive avant chaque QRS", "Trémulation de la ligne de base", "Ondes F à 300/min", "QRS larges sans P")))
C(Carte("v71-237-25", "237-02", "signes", "Tomber en pleine course", "unique", 1,
    "Cœur qui s’emballe : quel symptôme associé impose une hospitalisation ?",
    ["Syncope"],
    ["Bas débit cérébral", "ECG sans délai"],
    "Symptôme",
    "Il traduit un bas débit cérébral.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Syncope", "Anxiété", "Éructation", "Insomnie")))
C(Carte("v71-237-26", "237-02", "complications", "Le stade et la salle d’attente", "unique", 2,
    "Emballement du cœur pendant un sprint : quel trouble grave redouter ?",
    ["Arythmie ventriculaire"],
    ["Échocardiographie", "Sport suspendu"],
    "Trouble",
    "Le sport est suspendu jusqu’au bilan.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Arythmie ventriculaire", "Extrasystole atriale isolée", "Bloc du premier degré", "Flutter ancien")))
C(Carte("v71-237-27", "237-02", "imagerie", "Des complexes de toutes tailles", "unique", 3,
    "Tachycardie irrégulière, QRS de largeurs changeantes : quel mécanisme ?",
    ["FA pré-excitée"],
    ["Voie accessoire", "Vérapamil interdit"],
    "Mécanisme",
    "Le vérapamil et la digoxine sont interdits.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+FA pré-excitée", "TV monomorphe", "Flutter 2/1", "Tachycardie jonctionnelle")))
C(Carte("v71-237-28", "237-02", "sante-publique", "L’arbre généalogique du cœur", "unique", 2,
    "Cœur qui bat trop vite : quelle histoire familiale fait craindre une cardiopathie héréditaire ?",
    ["Mort subite avant 40 ans"],
    ["Canalopathie", "Cardiomyopathie"],
    "Antécédent",
    "Une canalopathie ou une cardiomyopathie est recherchée.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Mort subite avant 40 ans", "AVC après 80 ans", "Hypertension artérielle d’un oncle", "Varices maternelles")))
C(Carte("v71-237-29", "237-02", "imagerie", "Une selle ou un dôme", "unique", 3,
    "Syndrome de Brugada de type 1 : quel aspect en V1 ?",
    ["ST en dôme puis T négative"],
    ["Mort nocturne", "Fièvre déclenchante"],
    "Aspect",
    "La fièvre peut le démasquer.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+ST en dôme puis T négative", "Onde delta et intervalle PR court", "QT long", "Onde Q large")))
C(Carte("v71-237-30", "237-02", "maladies", "Un court-circuit dangereux", "unique", 3,
    "Oreillettes anarchiques et influx passant par un pont de Kent : quel diagnostic ?",
    ["FA sur faisceau accessoire"],
    ["Choc électrique si instable", "Ablation ensuite"],
    "Diagnostic",
    "L’ablation par radiofréquence évite la récidive.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+FA sur faisceau accessoire", "Flutter commun", "TV sur cicatrice", "Rythme idioventriculaire accéléré")))
C(Carte("v71-237-31", "237-08", "maladies", "Un PR court ne suffit pas", "unique", 2,
    "Faisceau de Kent : que faut-il réunir pour parler de syndrome de Wolff-Parkinson-White ?",
    ["Pré-excitation + tachycardies"],
    ["Onde delta", "Aspect isolé possible"],
    "Définition",
    "L’onde delta seule est un simple aspect électrique.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Pré-excitation + tachycardies", "PR long + bradycardie", "Bloc de branche + syncope", "QT long + torsades")))
C(Carte("v71-237-32", "237-08", "complications", "De l’oreillette au ventricule", "unique", 2,
    "Voie accessoire à conduction très rapide : par quel enchaînement survient la mort subite ?",
    ["FA dégénérant en fibrillation ventriculaire"],
    ["RR le plus court < 250 ms", "Ablation"],
    "Enchaînement",
    "Un intervalle RR très court en signale le risque.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+FA dégénérant en fibrillation ventriculaire", "Bloc auriculo-ventriculaire complet puis asystolie", "Flutter passant en rythme sinusal", "Extrasystoles puis dissociation")))
C(Carte("v71-237-33", "237-03", "sante-publique", "Pas toujours le rythme", "unique", 2,
    "Palpitations : quelle proportion trouve une cause rythmique ?",
    ["≈ 40 %"],
    ["Anxiété fréquente", "Tracé per-critique"],
    "Proportion",
    "Anxiété, anémie et hyperthyroïdie expliquent beaucoup des autres cas.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+≈ 40 %", "≈ 5 %", "≈ 75 %", "≈ 95 %")))
C(Carte("v71-237-34", "237-03", "imagerie", "La preuve qui compte", "unique", 2,
    "Alerte d’un objet connecté : quel document valide une arythmie ?",
    ["Tracé ECG relu"],
    ["Trente secondes", "Médecin"],
    "Preuve",
    "Il faut au moins trente secondes d’enregistrement.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Tracé ECG relu", "Historique de fréquence cardiaque", "Questionnaire de symptômes", "Mesure de saturation")))
C(Carte("v71-237-35", "237-07", "signes", "Vite aux toilettes", "unique", 2,
    "Fin de crise de Bouveret : quel phénomène suit le retour au rythme sinusal ?",
    ["Polyurie"],
    ["Facteur natriurétique atrial", "Urines claires"],
    "Phénomène",
    "L’étirement des oreillettes libère un facteur natriurétique.",
    ("ESC 2019 Guidelines for the management of patients with supraventricular tachycardia. Eur Heart J 2020;41:655-720", "https://doi.org/10.1093/eurheartj/ehz467"), saisie=unique("+Polyurie", "Anurie", "Pollakiurie infectieuse", "Hématurie")))
C(Carte("v71-237-36", "237-07", "medicaments", "Pas d’adénosine chez lui", "unique", 2,
    "Manœuvres vagales inefficaces, asthme sévère, tachycardie à QRS fins : que perfuser ?",
    ["Vérapamil"],
    ["Bronchospasme à éviter", "Fonction systolique normale exigée"],
    "Molécule",
    "Il suppose une fonction ventriculaire gauche normale.",
    ("ESC 2019 Guidelines for the management of patients with supraventricular tachycardia. Eur Heart J 2020;41:655-720", "https://doi.org/10.1093/eurheartj/ehz467"), saisie=unique("+Vérapamil", "Propranolol", "Adénosine", "Digoxine")))
C(Carte("v71-237-37", "237-07", "signes", "Un métronome emballé", "unique", 1,
    "Début et fin brusques, 190/min, QRS fins sans onde P : quel trouble du rythme ?",
    ["Tachycardie jonctionnelle"],
    ["Cœur sain et sujet jeune", "Arrêt par manœuvre vagale"],
    "Rythme",
    "Elle s’arrête souvent par une manœuvre vagale.",
    ("ESC 2019 Guidelines for the management of patients with supraventricular tachycardia. Eur Heart J 2020;41:655-720", "https://doi.org/10.1093/eurheartj/ehz467"), saisie=unique("+Tachycardie jonctionnelle", "Tachycardie sinusale", "Fibrillation atriale", "Tachycardie ventriculaire")))
C(Carte("v71-237-38", "237-07", "medicaments", "Quand la tension s’effondre", "unique", 1,
    "Bouveret avec collapsus et confusion : quel geste ?",
    ["Choc électrique externe"],
    ["Sédation brève", "Synchronisé sur le QRS"],
    "Geste",
    "Il est synchronisé, sous sédation brève.",
    ("ESC 2019 Guidelines for the management of patients with supraventricular tachycardia. Eur Heart J 2020;41:655-720", "https://doi.org/10.1093/eurheartj/ehz467"), saisie=unique("+Choc électrique externe", "Compression carotidienne répétée", "Bêtabloquant oral", "Pose d’un défibrillateur implantable")))
C(Carte("v71-237-39", "237-04", "imagerie", "L’attraper sur le fait", "unique", 1,
    "Palpitations : quel tracé a la plus grande valeur diagnostique ?",
    ["Celui pris pendant la crise"],
    ["Corrélation avec les symptômes", "Montre connectée possible"],
    "Tracé",
    "Un tracé normal entre les accès n’élimine rien.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Celui pris pendant la crise", "Celui pris au repos", "Celui pris le lendemain", "Celui pris à jeun")))
C(Carte("v71-237-40", "237-04", "imagerie", "Un accès par mois", "unique", 2,
    "Accès brefs une fois par mois, Holter muet : quel dispositif prêter au patient ?",
    ["Enregistreur d’événements"],
    ["Déclenché par le malade", "Gardé plusieurs semaines"],
    "Dispositif",
    "Le malade déclenche lui-même l’enregistrement.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Enregistreur d’événements", "Brassard de MAPA", "Oxymètre nocturne", "Podomètre")))
C(Carte("v71-237-41", "237-09", "signes", "Au même instant", "unique", 5,
    "Palpitations « névrose cardiaque » : quel résultat du Holter permet d’y penser ?",
    ["Parallélisme électro-clinique"],
    ["Tachycardie sinusale au moment de la gêne", "Cœur normal"],
    "Résultat",
    "La gêne coïncide avec un simple rythme sinusal.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Parallélisme électro-clinique", "Salves de tachycardie", "Pauses de trois secondes", "Élargissement des QRS")))
C(Carte("v71-237-42", "237-09", "prises-en-charge", "Un cœur sain qui s’emballe", "unique", 5,
    "Attaques de panique avec palpitations, Holter normal : que proposer ?",
    ["Réassurance, prise en charge de l’anxiété"],
    ["TCC", "Café et excitants réduits"],
    "Conduite",
    "Répéter les examens entretient l’inquiétude.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Réassurance, prise en charge de l’anxiété", "Ablation par radiofréquence", "Amiodarone au long cours", "Implantation d’un moniteur")))
C(Carte("v71-237-43", "237-06", "imagerie", "Un tracé banal", "unique", 6,
    "Accélération progressive du cœur chez un fébrile : que voit-on avant chaque QRS ?",
    ["Une onde P sinusale"],
    ["Positive en DII", "Début progressif"],
    "Aspect",
    "La cause se traite, pas le rythme.",
    ("Collège national des enseignants de cardiologie (CNEC) · Référentiel de cardiologie, item 237", "https://www.sfcardio.fr"), saisie=unique("+Une onde P sinusale", "Une onde delta", "Une onde F en dents de scie", "Une trémulation")))
