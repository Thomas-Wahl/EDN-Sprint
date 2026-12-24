"""Item 197 · Spondyloarthrite."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

COFER = ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org")
SFR = ("Société française de rhumatologie · Recommandations pour la prise en charge des spondyloarthrites, 2022", "https://sfr.larhumatologie.fr")
ASAS = ("ASAS · Classification criteria for axial spondyloarthritis, Ann Rheum Dis 2009", "https://doi.org/10.1136/ard.2009.108233")

LOT = Lot(items=[197], theme={197: "rhumato"}, icone={197: "spine"}, etiquette={197: "Spondyloarthrite"})
C = LOT.cartes.append

C(Carte("spa-def", "197-01", "maladies", "Définition des spondyloarthrites", "multi", 1,
    "Atteintes caractéristiques des spondyloarthrites ?",
    ["Axiale, enthésites, arthrites périphériques, dactylite, uvéite, psoriasis, MICI"],
    ["HLA-B27", "Rhumatisme inflammatoire"],
    "Définition",
    "Les spondyloarthrites sont des rhumatismes inflammatoires chroniques partageant une atteinte axiale (sacro-iliaques, rachis), des enthésites, des arthrites périphériques (oligoarthrite asymétrique des membres inférieurs), des dactylites, des manifestations extra-articulaires (uvéite antérieure, psoriasis, maladies inflammatoires chroniques de l’intestin) et une association au HLA-B27.",
    COFER, saisie=multiple("+Sacro-iliite", "Tophus", "+Oligoarthrite des membres inférieurs", "+Uvéite antérieure aiguë", "Polyarthrite symétrique des interphalangiennes distales", "Nodules sous-cutanés")))
C(Carte("spa-epid", "197-02", "sante-publique", "Épidémiologie", "truefalse", 2,
    "Épidémiologie des spondyloarthrites : vrai ou faux ?",
    ["Prévalence environ 0,3 %, adulte jeune, début avant 45 ans"],
    ["Sex-ratio proche de 1", "Formes radiographiques plus masculines"],
    "Épidémiologie",
    "Prévalence d’environ 0,3 % en France, comparable à celle de la polyarthrite rhumatoïde. Début chez l’adulte jeune, vers 25 ans, presque toujours avant 45 ans. Sex-ratio proche de 1, mais les formes axiales radiographiques (spondylarthrite ankylosante) sont plus fréquentes chez l’homme. Retard diagnostique fréquent de plusieurs années.",
    COFER, saisie=vrai_faux("V Elle débute habituellement avant 45 ans | Elle débute habituellement après 60 ans", "V La prévalence est d’environ 0,3 % | La prévalence est d’environ 10 %", "F Elle touche surtout les femmes après 60 ans | Elle touche surtout l’adulte jeune", "V Le retard diagnostique est fréquent | Le diagnostic est le plus souvent rapide")))
C(Carte("spa-b27", "197-03", "mecanismes", "Rôle du HLA-B27", "truefalse", 2,
    "HLA-B27 et spondyloarthrite : vrai ou faux ?",
    ["Présent chez 80 % des SpA axiales et 6-8 % de la population ; ni nécessaire ni suffisant"],
    ["Prédisposition", "Valeur diagnostique limitée"],
    "HLA-B27",
    "Le HLA-B27 est présent chez environ 80 % des spondyloarthrites axiales contre 6 à 8 % de la population générale en France ; seule une petite minorité (environ 5 %) des porteurs développe la maladie. Il n’est ni nécessaire ni suffisant : sa recherche n’est utile qu’en cas de doute diagnostique.",
    COFER, saisie=vrai_faux("V Il est présent chez environ 80 % des formes axiales | Il est présent chez environ 10 % des formes axiales", "F Sa présence suffit au diagnostic | Sa présence ne suffit pas au diagnostic", "V 6 à 8 % de la population générale le porte | La moitié de la population générale le porte", "F Il doit être recherché chez tous les lombalgiques | Il n’est pas à rechercher chez tous les lombalgiques")))
C(Carte("spa-enthese", "197-04", "mecanismes", "Enthésite", "multi", 2,
    "Enthèse et enthésite : caractéristiques ?",
    ["Insertion osseuse des tendons et ligaments ; inflammation puis ossification"],
    ["Talon", "Syndesmophyte"],
    "Enthèse",
    "L’enthèse est la zone d’insertion sur l’os des tendons, ligaments et capsules. L’enthésite, lésion élémentaire des spondyloarthrites, est une inflammation de l’enthèse qui évolue vers l’érosion puis l’ossification (syndesmophytes au rachis, enthésophytes). Cliniquement : talalgies (tendon d’Achille, aponévrose plantaire) inflammatoires, douleurs de la paroi thoracique antérieure.",
    COFER, saisie=multiple("+Zone d’insertion osseuse des tendons", "+Talalgie inflammatoire", "+Évolution vers l’ossification", "Atteinte des ménisques", "Inflammation de la synoviale", "Dépôts de cristaux d’urate")))
C(Carte("spa-lombalgie", "197-05", "signes", "Rachialgie inflammatoire", "multi", 1,
    "Caractéristiques d’une rachialgie inflammatoire ?",
    ["Réveils en fin de nuit, raideur matinale > 30 min, amélioration par l’activité, fessalgies à bascule"],
    ["Avant 45 ans", "AINS efficaces"],
    "Rachialgie",
    "Rachialgie inflammatoire : début progressif avant 45 ans, durée de plus de 3 mois, réveils nocturnes en deuxième partie de nuit, raideur matinale de plus de 30 minutes, amélioration par l’exercice et non par le repos, fessalgies à bascule (sacro-iliite), bonne réponse aux AINS en 48 heures.",
    COFER, saisie=multiple("+Réveils en fin de nuit", "+Raideur matinale prolongée", "+Amélioration par l’activité", "Fessalgies mécaniques du soir", "Aggravation à l’effort et soulagement au repos", "Début après 60 ans")))
C(Carte("spa-peripherique", "197-05", "signes", "Atteintes périphériques", "multi", 2,
    "Atteintes articulaires et périarticulaires des spondyloarthrites ?",
    ["Oligoarthrite asymétrique des membres inférieurs, enthésites, dactylite, paroi thoracique antérieure"],
    ["Coxite", "Grosses articulations"],
    "Périphérique",
    "Atteintes périphériques : oligoarthrite asymétrique prédominant aux membres inférieurs (genoux, chevilles), coxite (facteur de mauvais pronostic), enthésites (talalgies, épicondyles), dactylite (orteil ou doigt en saucisse), atteinte de la paroi thoracique antérieure (sterno-costo-claviculaire, manubrio-sternale).",
    COFER, saisie=multiple("+Oligoarthrite asymétrique des genoux", "+Talalgie", "+Orteil en saucisse", "Atteinte des IPD des mains", "Polyarthrite symétrique des mains", "Ténosynovite des extenseurs du poignet")))
C(Carte("spa-extra", "197-06", "signes", "Signes extra-articulaires", "match", 2,
    "Associe chaque atteinte extra-articulaire à son organe.",
    ["Œil : uvéite antérieure aiguë ; peau : psoriasis ; intestin : MICI ; cœur : insuffisance aortique, BAV"],
    ["À rechercher", "Bascule"],
    "Extra-articulaire",
    "Uvéite antérieure aiguë unilatérale, récidivante, à bascule (œil rouge douloureux, photophobie : urgence ophtalmologique). Psoriasis cutané ou unguéal. Maladie de Crohn ou rectocolite hémorragique. Atteinte cardiaque : insuffisance aortique, troubles de conduction. Rarement fibrose pulmonaire apicale.",
    COFER, saisie=appariement(("Œil", "Uvéite antérieure aiguë"), ("Peau", "Psoriasis"), ("Intestin", "Maladie de Crohn"), ("Cœur", "Insuffisance aortique et troubles de conduction"))))
C(Carte("spa-asas", "197-07", "scores", "Critères ASAS axiaux", "multi", 3,
    "Bras d’entrée des critères ASAS de spondyloarthrite axiale ?",
    ["Rachialgie ≥ 3 mois avant 45 ans ; sacro-iliite à l’imagerie ou HLA-B27"],
    ["Deux voies d’entrée", "Signes de spondyloarthrite"],
    "ASAS",
    "Critères ASAS de spondyloarthrite axiale (rachialgie depuis au moins 3 mois, début avant 45 ans) : sacro-iliite en imagerie (radiographie ou IRM) et au moins un signe de spondyloarthrite, ou HLA-B27 et au moins deux autres signes. Signes : rachialgie inflammatoire, arthrite, enthésite, uvéite, dactylite, psoriasis, MICI, bonne réponse aux AINS, antécédents familiaux, HLA-B27, CRP élevée. Ce sont des critères de classification, pas de diagnostic.",
    ASAS, saisie=multiple("+Rachialgie depuis au moins 3 mois", "Début après 60 ans révolus", "+Sacro-iliite en imagerie", "+HLA-B27 avec deux autres signes", "Facteur rhumatoïde positif", "Début après 60 ans")))
C(Carte("spa-types", "197-08", "maladies", "Types de spondyloarthrites", "match", 2,
    "Associe chaque forme de spondyloarthrite à son contexte.",
    ["Arthrite réactionnelle : après infection digestive ou urogénitale ; rhumatisme psoriasique : psoriasis ; entéropathique : MICI"],
    ["Formes cliniques", "Infection déclenchante"],
    "Forme",
    "Formes : spondyloarthrite axiale (radiographique, ancienne spondylarthrite ankylosante, ou non radiographique), périphérique, rhumatisme psoriasique, arthrite réactionnelle (après infection urogénitale à Chlamydia trachomatis ou digestive à Salmonella, Shigella, Yersinia, Campylobacter, avec parfois conjonctivite et urétrite), spondyloarthrite associée aux MICI, formes juvéniles.",
    COFER, saisie=appariement(("Oligoarthrite trois semaines après une diarrhée à Salmonella", "Arthrite réactionnelle"), ("Atteinte des interphalangiennes distales avec psoriasis", "Rhumatisme psoriasique"), ("Sacro-iliite chez un patient atteint de Crohn", "Spondyloarthrite entéropathique"), ("Syndesmophytes et sacro-iliite radiographique", "Spondyloarthrite axiale radiographique"))))
C(Carte("spa-dactylite", "197-09", "signes", "Dactylite", "single", 1,
    "Photographie : orteil entier tuméfié, rouge, en saucisse. Diagnostic sémiologique ?",
    ["Dactylite"],
    ["Ténosynovite et arthrite", "Spondyloarthrite, psoriasis"],
    "Doigt ou orteil entier",
    "La dactylite (doigt ou orteil en saucisse) est une tuméfaction globale d’un doigt ou d’un orteil, liée à une ténosynovite des fléchisseurs et à des arthrites. Très évocatrice de spondyloarthrite, surtout de rhumatisme psoriasique et d’arthrite réactionnelle. Diagnostic différentiel : goutte, infection.",
    COFER, saisie=unique("+Dactylite", "Panaris", "Tophus goutteux", "Nodosité d’Heberden")))
C(Carte("spa-radio-rachis", "197-10", "imagerie", "Radiographie du rachis", "multi", 1,
    "Signes radiographiques rachidiens de spondyloarthrite ?",
    ["Syndesmophytes, mise au carré des vertèbres, colonne bambou"],
    ["Ossification", "Tardifs"],
    "Rachis",
    "Radiographies du rachis : érosions des coins vertébraux (Romanus) puis mise au carré des vertèbres, syndesmophytes (ossifications fines et verticales unissant deux vertèbres, à distinguer des ostéophytes horizontaux de l’arthrose), ossification ligamentaire, ankylose en colonne bambou au stade évolué. Ces signes sont tardifs.",
    COFER, saisie=multiple("+Syndesmophytes", "+Mise au carré des vertèbres", "+Colonne bambou", "Ostéophytes horizontaux", "Tassements cunéiformes multiples", "Pincement discal isolé")))
C(Carte("spa-radio-bassin", "197-11", "imagerie", "Radiographie du bassin", "multi", 2,
    "Signes de sacro-iliite sur la radiographie du bassin ?",
    ["Pseudo-élargissement, érosions, condensation, puis ankylose, bilatérale"],
    ["Stades", "IRM si normale"],
    "Sacro-iliite",
    "Sacro-iliite radiographique, habituellement bilatérale et symétrique : flou des berges, pseudo-élargissement de l’interligne, érosions, condensation des berges, puis fusion (ankylose). Une radiographie normale n’élimine pas le diagnostic : l’IRM des sacro-iliaques montre précocement l’œdème osseux sous-chondral.",
    COFER, saisie=multiple("+Pseudo-élargissement de l’interligne", "+Érosions des berges", "+Condensation", "Atteinte du sacrum isolée", "Atteinte unilatérale", "Calcification du ligament sacro-épineux")))
C(Carte("spa-examens", "197-12", "imagerie", "Utilisation rationnelle des examens", "order", 2,
    "Classe la démarche d’examens devant une rachialgie inflammatoire suspecte.",
    ["CRP, radiographie du bassin, IRM sacro-iliaque si normale, HLA-B27 si doute"],
    ["Pas d’examen inutile", "Avant 45 ans"],
    "Démarche",
    "CRP (élevée dans environ la moitié des cas), radiographie du bassin de face et du rachis ; si la radiographie est normale avec une suspicion clinique, IRM des sacro-iliaques (œdème osseux) ; HLA-B27 seulement en cas de doute diagnostique. Pas d’IRM répétée ni de scanner systématique. Échographie pour les enthésites et arthrites périphériques.",
    SFR, saisie=ordre("CRP", "Radiographie du bassin", "IRM des sacro-iliaques si radiographie normale", "HLA-B27 si doute persistant")))
C(Carte("spa-ains", "197-13", "medicaments", "Traitement de première ligne", "multi", 1,
    "Traitement de première intention d’une spondyloarthrite axiale ?",
    ["AINS à dose efficace, activité physique, kinésithérapie, éducation, arrêt du tabac"],
    ["Pas de méthotrexate axial", "Échec après deux molécules"],
    "Anti-inflammatoire",
    "Première ligne : AINS à dose maximale tolérée (au moins deux AINS successifs avant de conclure à l’échec), avec activité physique régulière, kinésithérapie (auto-exercices, posture, ampliation thoracique), éducation thérapeutique et arrêt du tabac. Les traitements de fond conventionnels (méthotrexate, sulfasalazine) sont inefficaces sur l’atteinte axiale ; la corticothérapie générale n’est pas recommandée.",
    SFR, saisie=multiple("+AINS à dose efficace", "+Activité physique régulière", "+Kinésithérapie", "Corticothérapie au long cours", "Méthotrexate pour l’atteinte axiale", "Corticothérapie générale prolongée")))
C(Carte("spa-biotherapie", "197-13", "medicaments", "Après échec des AINS", "sort", 2,
    "Traitement adapté à la forme axiale ou périphérique ?",
    ["Axiale : anti-TNF, anti-IL-17 ; périphérique : aussi méthotrexate, sulfasalazine, infiltrations"],
    ["BASDAI ≥ 4", "Traitement de fond conventionnel"],
    "Forme",
    "Forme axiale active malgré au moins deux AINS (BASDAI au moins 4 et CRP élevée ou inflammation IRM) : anti-TNF, anti-IL-17 (sécukinumab, ixékizumab), ou inhibiteur de JAK. Forme périphérique : AINS, infiltrations, puis traitement de fond conventionnel (méthotrexate, sulfasalazine, léflunomide) et biothérapies si échec. Les anti-TNF monoclonaux sont préférés en cas d’uvéite ou de MICI.",
    SFR, saisie=tri("Forme axiale", "Forme périphérique", a=["Anti-TNF après échec de deux AINS", "Anti-IL-17", "Méthotrexate inefficace"], b=["Infiltration d’un genou", "Méthotrexate possible", "Sulfasalazine possible"])))
C(Carte("spa-pronostic", "197-14", "complications", "Pronostic à long terme", "truefalse", 2,
    "Pronostic de la spondyloarthrite : vrai ou faux ?",
    ["Évolution variable ; ankylose minoritaire ; facteurs : coxite, CRP, tabac, syndesmophytes"],
    ["Fracture du rachis ankylosé", "Risque cardiovasculaire"],
    "Pronostic",
    "L’évolution se fait par poussées ; une minorité évolue vers l’ankylose rachidienne. Facteurs de mauvais pronostic : coxite, début précoce, syndesmophytes initiaux, CRP élevée, tabac, réponse insuffisante aux AINS. Complications : fractures du rachis ankylosé même après un traumatisme minime (lésion médullaire), ostéoporose, risque cardiovasculaire accru. L’espérance de vie est peu réduite.",
    COFER, saisie=vrai_faux("V La coxite est de mauvais pronostic | La coxite est de bon pronostic", "V Un rachis ankylosé peut se fracturer après un traumatisme minime | Un rachis ankylosé est protégé des fractures", "F L’ankylose survient chez la majorité des patients | L’ankylose ne survient que chez une minorité de patients", "V Le tabac aggrave la progression structurale | Le tabac est sans effet sur la progression structurale")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "spa-def": "edn-197-axiale",
    "spa-epid": "edn-197-debut",
    "spa-b27": "edn-197-hla",
    "spa-enthese": "edn-197-enthesite",
    "spa-lombalgie": "edn-197-lombalgie",
    "spa-extra": "edn-197-uveite",
    "spa-asas": "edn-197-sacroiliite",
    "spa-types": "edn-197-reactive",
    "spa-examens": "edn-197-irm",
    "spa-ains": "edn-197-ains",
    "spa-pronostic": "edn-197-ankylose"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("spa-v-irm", "197-12", "imagerie", "Examens d’une rachialgie inflammatoire", "single", 6,
    "Lombalgie inflammatoire, radiographie du bassin normale, CRP élevée. Examen suivant ?",
    ["IRM des sacro-iliaques"],
    ["Œdème osseux", "Précoce", "Bassin"],
    "Avant les lésions radiographiques",
    "Démarche : CRP, radiographie du bassin (sacro-iliite), IRM des sacro-iliaques si radiographie normale (œdème osseux précoce), HLA-B27 en appoint. Pas de répétition inutile des examens ; la scintigraphie n’a pas d’intérêt.",
    SFR, saisie=unique("+IRM des sacro-iliaques", "Scintigraphie osseuse", "Scanner lombaire", "Électromyogramme")))
C(Carte("spa-v-def", "197-01", "maladies", "Définition des spondyloarthrites", "truefalse", 6,
    "Reconnaître une spondyloarthrite : vrai ou faux ?",
    ["Axiale, enthésites, arthrites, uvéite"],
    ["Insertion", "Œil", "Génétique"],
    "Famille",
    "Spondyloarthrites : rhumatismes inflammatoires associant atteinte axiale (sacro-iliite, rachis), enthésites, arthrites périphériques, dactylites, et manifestations extra-articulaires (uvéite antérieure aiguë, psoriasis, MICI). HLA-B27 fréquent mais insuffisant au diagnostic.",
    ASAS, saisie=vrai_faux("V L’uvéite antérieure en est une manifestation | L’uvéite postérieure en est la manifestation habituelle",
                           "V L’enthésite est caractéristique | L’enthésite est exceptionnelle",
                           "F Le HLA-B27 suffit au diagnostic | Le HLA-B27 ne suffit pas au diagnostic")))
C(Carte("spa-v-dact", "197-09", "signes", "Dactylite", "single", 6,
    "Photographie : orteil entier tuméfié en saucisse. Rhumatisme à évoquer ?",
    ["Spondyloarthrite"],
    ["Psoriasis", "Gaine", "Enthèse"],
    "Dactylite",
    "La dactylite (doigt ou orteil « en saucisse », tuméfaction globale par ténosynovite et arthrite) est évocatrice d’une spondyloarthrite, en particulier du rhumatisme psoriasique. Diagnostics différentiels : goutte, infection, sarcoïdose.",
    COFER, saisie=unique("+Spondyloarthrite", "Goutte", "Polyarthrite", "Arthrose")))
C(Carte("spa-v-syndesmo", "197-10", "imagerie", "Radiographie du rachis", "single", 6,
    "Radiographie du rachis : ponts osseux fins et verticaux entre vertèbres ?",
    ["Syndesmophytes"],
    ["Ossification", "Annulus", "Bambou"],
    "Pas d’arthrose",
    "Signes rachidiens de spondyloarthrite : mise au carré des vertèbres, syndesmophytes (ossifications fines et verticales de l’annulus), colonne « bambou » au stade évolué, arthrite interapophysaire. Ostéophytes (arthrose) : horizontaux puis recourbés.",
    COFER, saisie=unique("+Syndesmophytes", "Ostéophytes", "Tassements", "Calcinose")))
C(Carte("spa-w-bio", "197-12", "biologie", "Examens dans la spondyloarthrite", "single", 6,
    "Suspicion de spondyloarthrite axiale : marqueur génétique utile ?",
    ["HLA-B27"],
    ["Génotype", "Prédisposition", "Non diagnostique"],
    "Terrain génétique",
    "Bilan : CRP (élevée dans ≈ 50 %), HLA-B27 (≈ 80-90 % des spondylarthrites axiales, mais 7 % de la population générale porteuse) ; radiographie du bassin puis IRM des sacro-iliaques si normale.",
    COFER, saisie=unique("+HLA-B27", "Facteur rhumatoïde", "Anticorps anti-CCP", "Anticorps antinucléaires à titre élevé")))
C(Carte("spa-w-def", "197-01", "maladies", "Définition", "single", 6,
    "Lésion élémentaire des spondyloarthrites ?",
    ["Enthésite"],
    ["Insertion", "Tendon", "Ligament"],
    "Cible anatomique",
    "Spondyloarthrites : rhumatismes inflammatoires chroniques ayant en commun l’enthésite (inflammation de l’insertion osseuse des tendons, ligaments et capsules), l’atteinte axiale, des signes extra-articulaires et une association au HLA-B27.",
    COFER, saisie=unique("+Enthésite", "Synovite érosive", "Microcristaux", "Vascularite des petits vaisseaux")))
C(Carte("spa-w-dacty", "197-09", "signes", "Dactylite", "single", 6,
    "Photographie : orteil en saucisse. Lésion à décrire ?",
    ["Dactylite"],
    ["Tuméfaction globale", "Doigt entier", "Ténosynovite"],
    "Atteinte du rayon entier",
    "Dactylite (orteil ou doigt « en saucisse ») : tuméfaction globale d’un doigt ou d’un orteil par ténosynovite et arthrite. Évocatrice d’une spondyloarthrite (psoriasique, réactionnelle).",
    COFER, saisie=unique("+Dactylite", "Panaris collecté du doigt", "Tophus", "Nodosités d’Heberden sur les doigts")))
C(Carte("spa-w-rx", "197-10", "imagerie", "Radiographie du rachis", "single", 6,
    "Radiographie : érosion des coins vertébraux antérieurs dans une spondylarthrite ?",
    ["Signe de Romanus"],
    ["Coin vertébral", "Enthèse", "Profil"],
    "Lésion précoce",
    "Signes rachidiens : signe de Romanus (érosion puis ostéocondensation des coins antérieurs), mise au carré des vertèbres, syndesmophytes (ponts osseux fins et verticaux), aspect en « colonne bambou » à un stade évolué.",
    COFER, saisie=unique("+Signe de Romanus", "Ostéophyte", "Tassement en galette", "Pincement discal avec géode sous-chondrale")))
C(Carte("spa-w-ttt1", "197-13", "medicaments", "Traitement", "single", 6,
    "Spondyloarthrite axiale : délai d’évaluation d’un AINS avant d’en changer ?",
    ["2 à 4 semaines"],
    ["Dose maximale", "Efficacité", "Deux AINS"],
    "Évaluation de l’efficacité",
    "Spondyloarthrite axiale : AINS en première intention à dose maximale tolérée, évaluer à 2-4 semaines ; essai d’au moins 2 AINS avant de conclure à l’échec. Puis biothérapie (anti-TNF, anti-IL17) ou inhibiteur de JAK si activité persistante.",
    SFR, saisie=unique("+2 à 4 semaines", "3 jours", "6 mois", "Douze mois")))
C(Carte("spa-w-ttt2", "197-13", "prises-en-charge", "Traitement", "truefalse", 6,
    "Prise en charge non pharmacologique de la spondyloarthrite : vrai ou faux ?",
    ["Exercice et arrêt du tabac"],
    ["Kinésithérapie", "Mobilité", "Autoexercices"],
    "Non pharmacologique",
    "Traitement non pharmacologique : éducation, exercice physique régulier et autoexercices (posture, mobilité, respiration), kinésithérapie, arrêt du tabac (aggrave la maladie et réduit la réponse aux traitements). Le méthotrexate n’agit pas sur l’atteinte axiale.",
    SFR, saisie=vrai_faux("V L’activité physique régulière est recommandée | Le repos au lit prolongé est recommandé",
                           "V Le tabac aggrave la progression structurale | Le tabac ralentit la progression structurale",
                           "F Le méthotrexate est efficace sur l’atteinte axiale | Le méthotrexate est inefficace sur l’atteinte axiale")))
C(Carte("spa-w-talal", "197-05", "signes", "Signes périarticulaires", "single", 6,
    "Talalgie inflammatoire matinale dans une spondyloarthrite : mécanisme ?",
    ["Enthésite calcanéenne"],
    ["Insertion", "Aponévrose plantaire", "Achille"],
    "Talon",
    "Atteintes périphériques : enthésites (talalgie : insertion du tendon calcanéen ou de l’aponévrose plantaire), oligoarthrite asymétrique des membres inférieurs, dactylite. Atteinte thoracique antérieure (sterno-costo-claviculaire).",
    COFER, saisie=unique("+Enthésite calcanéenne", "Fracture de fatigue", "Arthrose sous-talienne", "Névrome de Morton entre deux métatarsiens")))
C(Carte("spa-w-oligo", "197-05", "signes", "Signes articulaires", "single", 6,
    "Atteinte articulaire périphérique typique d’une spondyloarthrite ?",
    ["Oligoarthrite asymétrique des membres inférieurs"],
    ["Genou", "Cheville", "Quelques articulations"],
    "Distribution",
    "Arthrite périphérique des spondyloarthrites : oligoarthrite (< 5 articulations), asymétrique, prédominant aux membres inférieurs (genoux, chevilles). Polyarthrite symétrique des mains : évoquer plutôt une polyarthrite rhumatoïde.",
    COFER, saisie=unique("+Oligoarthrite asymétrique des membres inférieurs", "Polyarthrite symétrique des mains", "Monoarthrite de l’épaule", "Atteinte des interphalangiennes distales")))
C(Carte("spa-w-uveite", "197-06", "signes", "Signes extra-articulaires", "single", 6,
    "Œil rouge douloureux dans une spondyloarthrite : diagnostic à évoquer ?",
    ["Uvéite antérieure aiguë"],
    ["Unilatérale", "Récidivante", "Ophtalmologiste"],
    "Atteinte oculaire",
    "Signes extra-articulaires : uvéite antérieure aiguë (unilatérale, récidivante, à bascule), psoriasis, maladie inflammatoire chronique de l’intestin, insuffisance aortique et troubles de conduction (rares).",
    COFER, saisie=unique("+Uvéite antérieure aiguë", "Glaucome chronique à angle ouvert", "Kératite herpétique", "Conjonctivite bactérienne purulente bilatérale")))
C(Carte("spa-w-asas", "197-07", "scores", "Critères diagnostiques", "single", 6,
    "Critères ASAS axiaux : âge maximal du début des lombalgies ?",
    ["45 ans"],
    ["Rachialgie", "Trois mois", "Adulte jeune"],
    "Condition d’entrée",
    "Critères ASAS de spondyloarthrite axiale : rachialgie ≥ 3 mois débutant avant 45 ans, plus soit sacro-iliite à l’imagerie et ≥ 1 signe de spondyloarthrite, soit HLA-B27 et ≥ 2 autres signes.",
    ASAS, saisie=unique("+45 ans", "30 ans environ", "60 ans", "Pas de limite d’âge pour le début")))
C(Carte("spa-w-types", "197-08", "maladies", "Types de spondyloarthrites", "single", 6,
    "Arthrite après urétrite à Chlamydia : forme de spondyloarthrite ?",
    ["Arthrite réactionnelle"],
    ["Infection à distance", "Post-infectieuse", "Stérile"],
    "Forme post-infectieuse",
    "Spondyloarthrites : axiale (spondylarthrite ankylosante), rhumatisme psoriasique, arthrites réactionnelles (après infection urogénitale ou digestive), arthrites des entérocolopathies (MICI), forme juvénile.",
    COFER, saisie=unique("+Arthrite réactionnelle", "Arthrite septique gonococcique", "Rhumatisme psoriasique", "Spondyloarthrite associée aux MICI")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("spa-z-ar1", "197-05", "signes", "Rachialgie inflammatoire", "truefalse", 5,
    "Rachialgie inflammatoire de spondyloarthrite : vrai ou faux ?",
    ["Vrai"],
    ["Nuit", "AINS", "Âge"],
    "Sémiologie",
    "Rachialgie inflammatoire : début progressif avant 45 ans, durée de plus de 3 mois, réveils nocturnes en deuxième partie de nuit, raideur matinale > 30 min, amélioration par l’exercice, bonne réponse aux AINS en 48 heures.",
    ASAS, saisie=vrai_faux("V Elle débute avant 45 ans | Elle débute après 70 ans",
                           "V Elle réveille en deuxième partie de nuit | Elle est soulagée par le repos nocturne",
                           "V Elle répond aux AINS en 48 heures | Elle ne répond pas aux AINS")))
C(Carte("spa-z-ar2", "197-05", "signes", "Atteinte des doigts", "single", 5,
    "Spondyloarthrite : doigt entièrement gonflé « en saucisse » ?",
    ["Dactylite"],
    ["Orteil", "Saucisse", "Ténosynovite"],
    "Périarticulaire",
    "La dactylite (doigt ou orteil en saucisse) associe arthrite et ténosynovite ; elle évoque une spondyloarthrite, surtout psoriasique. Une polyarthrite symétrique des petites articulations évoque plutôt une polyarthrite rhumatoïde.",
    COFER, saisie=unique("+Dactylite", "Nodule d’Heberden", "Doigt à ressaut", "Panaris")))
C(Carte("spa-z-ar3", "197-05", "signes", "Enthésites", "multi", 5,
    "Spondyloarthrite : localisations fréquentes d’enthésite ?",
    ["Talon", "Tubérosité tibiale antérieure", "Grand trochanter"],
    ["Calcanéum", "Genou", "Hanche"],
    "Enthèses",
    "Enthésites fréquentes : talon (insertion du tendon calcanéen et de l’aponévrose plantaire, talalgie matinale), tubérosité tibiale antérieure, grand trochanter, paroi thoracique antérieure.",
    ASAS, saisie=multiple("+Talon", "+Tubérosité tibiale antérieure", "+Grand trochanter", "Interphalangienne distale", "Ongle")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("spa-s-ex1", "197-12", "biologie", "HLA-B27", "single", 5,
    "HLA-B27 : fréquence dans la population générale en France ?",
    ["Environ 7 %"],
    ["Prévalence", "Valeur diagnostique", "Porteurs"],
    "Interprétation",
    "HLA-B27 : présent chez 80-90 % des spondyloarthrites axiales mais chez 7 % de la population générale : sa présence seule n’affirme pas le diagnostic ; pas d’IRM répétée ni de scanner systématique.",
    COFER, saisie=unique("+Environ 7 %", "Environ 0,1 %", "Environ 50 %", "Environ 90 %")))
C(Carte("spa-s-ex2", "197-12", "imagerie", "Signes IRM", "single", 6,
    "IRM des sacro-iliaques : signe d’atteinte inflammatoire active ?",
    ["Œdème osseux sous-chondral"],
    ["Hypersignal", "STIR", "Sacro-iliite"],
    "Imagerie",
    "La sacro-iliite active à l’IRM se traduit par un œdème osseux sous-chondral (hypersignal STIR) ; la radiographie montre des lésions plus tardives (érosions, condensation, ankylose).",
    ASAS, saisie=unique("+Œdème osseux sous-chondral", "Ostéophytes", "Pincement articulaire", "Chondrocalcinose")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("spa-h-ttt1", "197-13", "medicaments", "SpA : uvéite et biothérapie", "single", 6,
    "Spondyloarthrite axiale avec uvéites récidivantes : anti-TNF à préférer ?",
    ["Anticorps monoclonal"],
    ["Étanercept", "Œil"],
    "Traitement",
    "AINS à dose efficace + activité physique en première intention, puis biothérapie (anti-TNF, anti-IL-17) si échec dans la forme axiale. En cas d’uvéite ou de MICI, on préfère un anti-TNF monoclonal (adalimumab, infliximab) à l’étanercept.",
    ASAS, saisie=unique("+Anticorps monoclonal", "Récepteur soluble", "Anti-IL-17 sous-cutané", "Méthotrexate en monothérapie prolongée")))
C(Carte("spa-h-def1", "197-01", "maladies", "SpA : manifestations extra-articulaires", "multi", 5,
    "Manifestations extra-articulaires des spondyloarthrites ?",
    ["Uvéite antérieure", "Psoriasis", "MICI"],
    ["Enthésite", "HLA-B27"],
    "Définition",
    "Rhumatismes inflammatoires chroniques partageant l’enthésite, une atteinte axiale (sacro-iliite, rachis), des arthrites périphériques, des dactylites, et des manifestations extra-articulaires : uvéite antérieure aiguë, psoriasis, MICI.",
    COFER, saisie=multiple("+Uvéite antérieure", "+Psoriasis", "+MICI", "Nodules sous-cutanés", "Syndrome sec buccal")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("spa-g-rx1", "197-10", "imagerie", "Syndesmophyte vs ostéophyte", "single", 5,
    "Syndesmophyte : aspect radiographique ?",
    ["Pont osseux fin et vertical"],
    ["Bambou", "Coin vertébral"],
    "Radiographie",
    "Spondyloarthrite : syndesmophytes (ossifications fines verticales unissant deux vertèbres), mise au carré des vertèbres, signe de Romanus (érosion des coins antérieurs), ankylose en colonne bambou au stade évolué ; à distinguer des ostéophytes, horizontaux puis recourbés.",
    COFER, saisie=unique("+Pont osseux fin et vertical", "Bec horizontal recourbé", "Pincement discal isolé", "Tassement cunéiforme")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("spa-d-asas1", "197-07", "scores", "Critères ASAS", "single", 4,
    "Critères ASAS axiaux : âge de début de la lombalgie ?",
    ["Avant 45 ans"],
    ["Rachialgie", "Trois mois"],
    "Entrée",
    "Critères ASAS de spondyloarthrite axiale : lombalgie ≥ 3 mois débutant avant 45 ans, puis sacro-iliite à l’imagerie (radiographie ou IRM) + ≥ 1 signe de spondyloarthrite, ou HLA-B27 + ≥ 2 signes (lombalgie inflammatoire, arthrite, enthésite, uvéite, dactylite, psoriasis, MICI, bonne réponse aux AINS, antécédents familiaux, CRP élevée). Ce sont des critères de classification, pas de diagnostic.",
    ASAS, saisie=unique("+Avant 45 ans", "Après 60 ans", "Avant 10 ans", "Entre 50 et 70 ans")))
C(Carte("spa-d-asas2", "197-07", "scores", "Nature des critères ASAS", "single", 5,
    "Critères ASAS : usage prévu ?",
    ["Classification"],
    ["Recherche", "Population homogène"],
    "Finalité",
    "Les critères ASAS sont des critères de classification (études), non de diagnostic individuel.",
    ASAS, saisie=unique("+Classification", "Diagnostic individuel", "Suivi de l’activité", "Choix du traitement de fond")))
C(Carte("spa-d-asas3", "197-07", "scores", "Signes de spondyloarthrite", "multi", 5,
    "Critères ASAS : signes de spondyloarthrite ?",
    ["Uvéite, enthésite, réponse aux AINS, antécédents familiaux"],
    ["Liste", "Bras clinique"],
    "Items",
    "Signes : lombalgie inflammatoire, arthrite, enthésite (talon), uvéite, dactylite, psoriasis, MICI, bonne réponse aux AINS, antécédents familiaux, HLA-B27, CRP élevée.",
    ASAS, saisie=multiple("+Uvéite antérieure", "+Bonne réponse aux AINS", "+Antécédents familiaux", "Nodules sous-cutanés", "Phénomène de Raynaud")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("spa-b-ext2", "197-06", "signes", "Atteinte cardiaque", "single", 5,
    "Spondylarthrite ankylosante : atteinte cardiaque classique ?",
    ["Insuffisance aortique"],
    ["Aortite", "Conduction"],
    "Cœur",
    "Atteinte cardiaque de la spondyloarthrite : insuffisance aortique (aortite) et troubles de conduction ; la fibrose pulmonaire apicale est rare.",
    COFER, saisie=unique("+Insuffisance aortique", "Rétrécissement mitral", "Péricardite constrictive", "Myocardite virale")))
C(Carte("spa-b-ext3", "197-06", "signes", "MICI et spondyloarthrite", "multiple", 4,
    "Manifestations extra-articulaires de la spondyloarthrite ?",
    ["Uvéite", "Psoriasis", "Maladie de Crohn", "Rectocolite hémorragique"],
    ["Digestif", "Peau"],
    "Extra-articulaire",
    "Uvéite antérieure, psoriasis cutané ou unguéal, MICI (Crohn, rectocolite hémorragique) font partie du spectre des spondyloarthrites.",
    ASAS, saisie=multiple("+Uvéite", "+Psoriasis", "+Maladie de Crohn", "+Rectocolite hémorragique", "Vitiligo", "Goitre")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("spa-n-typ1", "197-08", "maladies", "Formes de spondyloarthrite", "multiple", 5,
    "Spondyloarthrites : formes reconnues ?",
    ["Axiale", "Périphérique", "Rhumatisme psoriasique", "Arthrite réactionnelle"],
    ["Enthèse", "HLA-B27"],
    "Formes",
    "Spondyloarthrites : forme axiale (ancienne spondylarthrite ankylosante, radiographique ou non), périphérique, rhumatisme psoriasique, arthrites réactionnelles (après Shigella, Salmonella, Yersinia, Campylobacter ou Chlamydia, avec parfois conjonctivite et urétrite), associées aux MICI.",
    ASAS, saisie=multiple("+Axiale", "+Périphérique", "+Rhumatisme psoriasique", "+Arthrite réactionnelle", "Polyarthrite rhumatoïde", "Chondrocalcinose")))
C(Carte("spa-n-typ2", "197-08", "germes", "Arthrite réactionnelle", "multiple", 5,
    "Arthrite réactionnelle post-digestive : germes ?",
    ["Shigella", "Yersinia", "Campylobacter", "Salmonella"],
    ["Diarrhée", "Entérique"],
    "Germes",
    "Arthrites réactionnelles après infection digestive (Shigella, Salmonella, Yersinia, Campylobacter) ou génitale (Chlamydia trachomatis) ; parfois conjonctivite et urétrite.",
    COFER, saisie=multiple("+Shigella", "+Yersinia", "+Campylobacter", "+Salmonella", "Clostridioides difficile", "Helicobacter pylori")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("spa-t-rx1", "197-11", "imagerie", "Sacro-iliite radiographique", "truefalse", 4,
    "Spondyloarthrite : vrai ou faux ?",
    ["Évaluer"],
    ["Bassin", "Œdème"],
    "Imagerie",
    "Sacro-iliite radiographique : bilatérale, symétrique (flou, érosions, condensation, puis ankylose). Une radiographie normale n’élimine pas le diagnostic : l’IRM des sacro-iliaques montre précocement l’œdème osseux sous-chondral.",
    ASAS, saisie=vrai_faux("V Sacro-iliite souvent symétrique | Sacro-iliite unilatérale typique", "V Radiographie normale : n’élimine pas | Radiographie normale : élimine", "V IRM : œdème osseux précoce | IRM : sans intérêt précoce")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("spa-o-ent1", "197-04", "signes", "Enthésites", "multiple", 4,
    "Spondyloarthrite : sites d’enthésite ?",
    ["Insertion du tendon d’Achille", "Aponévrose plantaire", "Paroi thoracique antérieure"],
    ["Talalgie", "Os"],
    "Enthèse",
    "Enthèse = zone d’insertion des tendons, ligaments et capsules sur l’os ; l’enthésite est la lésion élémentaire des spondyloarthrites. Cliniquement : talalgies (tendon d’Achille, aponévrose plantaire), douleurs de la paroi thoracique antérieure ; radiologiquement : érosions puis ossification (syndesmophytes au rachis).",
    COFER, saisie=multiple("+Insertion du tendon d’Achille", "+Aponévrose plantaire", "+Paroi thoracique antérieure", "Synoviale du poignet", "Cartilage rotulien")))
C(Carte("spa-o-ent2", "197-04", "mecanismes", "Enthésite et syndesmophytes", "unique", 4,
    "Spondyloarthrite : traduction radiologique de l’enthésite rachidienne ?",
    ["Syndesmophytes"],
    ["Ossification", "Rachis"],
    "Radiologie",
    "L’enthésite évolue vers l’érosion puis l’ossification : au rachis, syndesmophytes (ponts osseux verticaux entre vertèbres, colonne bambou) ; à distinguer des ostéophytes horizontaux de l’arthrose.",
    ASAS, saisie=unique("+Syndesmophytes", "Ostéophytes horizontaux", "Géodes sous-chondrales", "Liseré calcique")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("spa-i-b27a", "197-03", "mecanismes", "HLA-B27 : pénétrance", "unique", 4,
    "Porteurs de HLA-B27 développant une spondyloarthrite ?",
    ["Environ 5 %"],
    ["Pénétrance", "Population générale"],
    "Génétique",
    "HLA-B27 est présent chez environ 7 % de la population générale française et chez 80 à 90 % des spondyloarthrites axiales ; seule une petite minorité des porteurs (environ 5 %) développe la maladie.",
    COFER, saisie=unique("+Environ 5 %", "Environ 50 %", "Environ 90 %", "Environ 25 %")))
C(Carte("spa-i-b27b", "197-03", "mecanismes", "HLA-B27 : interprétation", "vrai_faux", 4,
    "Typage HLA-B27 : interprétation, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pénétrance", "Dépistage"],
    "Génétique",
    "Facteur de susceptibilité, non diagnostique : une petite minorité des porteurs développe la maladie ; présent chez 80 à 90 % des spondyloarthrites axiales ; le typage n’est pas un test de dépistage.",
    COFER, saisie=vrai_faux("V Petite minorité de porteurs malades | Majorité de porteurs malades", "V Facteur de susceptibilité | Facteur diagnostique suffisant", "V Fréquent dans la spondyloarthrite axiale | Rare dans la spondyloarthrite axiale")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("spa-l-pro1", "197-14", "complications", "Pronostic de la spondyloarthrite", "truefalse", 3,
    "Spondyloarthrite : espérance de vie et risques, vrai ou faux ?",
    ["Évaluer"],
    ["Rachis", "Évolution"],
    "Pronostic",
    "Facteurs de mauvais pronostic : début précoce, coxite, réponse insuffisante aux AINS, CRP élevée, syndesmophytes précoces, tabac. Complications : ostéoporose et fractures rachidiennes avec risque de lésion médullaire, risque cardiovasculaire accru, amylose rare. L’espérance de vie est peu réduite.",
    ASAS, saisie=vrai_faux("V Espérance de vie peu réduite | Espérance de vie réduite de 20 ans", "V Début précoce de mauvais pronostic | Début précoce de bon pronostic", "V Risque cardiovasculaire accru | Risque cardiovasculaire diminué")))
C(Carte("spa-l-pro2", "197-14", "complications", "Fracture du rachis ankylosé", "unique", 4,
    "Rachis ankylosé, traumatisme mineur : risque redouté ?",
    ["Fracture avec lésion médullaire"],
    ["Rachis", "Ankylose"],
    "Risque",
    "Le rachis ankylosé et ostéoporotique de la spondyloarthrite évoluée se fracture lors de traumatismes mineurs, avec un risque de lésion médullaire : imagerie (scanner, IRM) au moindre doute.",
    COFER, saisie=unique("+Fracture avec lésion médullaire", "Hernie discale", "Entorse bénigne", "Tassement vertébral sans conséquence neurologique")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("spa-c-exa1", "197-12", "biologie", "HLA-B27 et spondyloarthrite", "truefalse", 3,
    "HLA-B27 : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Génétique", "Rachis"],
    "Interprétation",
    "Présent chez 80-90 % des spondyloarthrites axiales mais chez 7 % de la population générale : sa présence seule n’affirme pas le diagnostic ; à demander seulement en cas de doute diagnostique.",
    COFER, saisie=vrai_faux("V 7 % de la population générale | 0,1 % de la population générale", "V Ne suffit pas au diagnostic | Suffit au diagnostic", "V Seulement en cas de doute | Pour chaque lombalgie")))
C(Carte("spa-c-exa2", "197-12", "imagerie", "Imagerie de la spondyloarthrite", "multiple", 3,
    "Spondyloarthrite axiale : utilisation rationnelle de l’imagerie ?",
    ["IRM sacro-iliaque si radiographie normale", "Pas de répétition inutile"],
    ["Bassin", "Rachis"],
    "Imagerie",
    "Radiographie du bassin d’abord (lésions plus tardives), IRM des sacro-iliaques si radiographie normale et suspicion forte (inflammation précoce) ; pas d’IRM répétée ni de scanner systématique ; pas de répétition inutile des examens.",
    ASAS, saisie=multiple("+IRM sacro-iliaque si radiographie normale", "+Pas de répétition inutile", "Scanner rachidien annuel", "IRM répétée trimestrielle")))
C(Carte("spa-c-sig1", "197-05", "signes", "Lombalgie inflammatoire", "multiple", 3,
    "Lombalgie inflammatoire de spondyloarthrite : caractéristiques ?",
    ["Début avant 45 ans", "Durée de plus de 3 mois", "Début progressif"],
    ["Rachis", "Raideur matinale"],
    "Critères",
    "Rachialgie inflammatoire : début progressif avant 45 ans, durée de plus de 3 mois, réveils nocturnes, raideur matinale, amélioration à l’effort et sous AINS.",
    ASAS, saisie=multiple("+Début avant 45 ans", "+Durée de plus de 3 mois", "+Début progressif", "Aggravation à l’effort", "Soulagement au repos")))
C(Carte("spa-c-sig2", "197-05", "signes", "Atteintes périphériques", "match", 3,
    "Atteinte et signification : appariez.",
    ["Appariement"],
    ["Articulation", "Enthèse"],
    "Sémiologie",
    "Enthésite de l’insertion du tendon calcanéen : spondyloarthrite. Atteinte sterno-costo-claviculaire : spondyloarthrite. Coxite : facteur de mauvais pronostic. Polyarthrite symétrique des petites articulations : évoque plutôt une polyarthrite rhumatoïde.",
    COFER, saisie=appariement(("Talalgie d’insertion calcanéenne", "Enthésite"), ("Coxite", "Mauvais pronostic"), ("Polyarthrite symétrique des mains", "Polyarthrite rhumatoïde"))))
C(Carte("spa-c-epi1", "197-02", "sante-publique", "Épidémiologie des spondyloarthrites", "truefalse", 3,
    "Spondyloarthrites : âge, sexe, prévalence, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Prévalence", "Âge"],
    "Épidémiologie",
    "Prévalence comparable à celle de la polyarthrite rhumatoïde (≈ 0,3 %) ; début vers 25 ans ; sex-ratio proche de 1, mais les formes axiales radiographiques (spondylarthrite ankylosante) prédominent chez l’homme.",
    COFER, saisie=vrai_faux("V Début vers 25 ans | Début vers 65 ans", "V Formes radiographiques masculines | Formes radiographiques féminines", "V Prévalence proche de la PR | Prévalence 100 fois celle de la PR")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("spa-n2-trt1", "197-13", "prises-en-charge", "Traitement de la spondyloarthrite axiale", "order", 3,
    "Spondyloarthrite axiale : ordonnez les étapes thérapeutiques.",
    ["Ordre"],
    ["Rachis", "Biothérapie"],
    "Stratégie",
    "Kinésithérapie et exercice (ampliation thoracique) + arrêt du tabac (qui réduit la réponse aux traitements), AINS en 1re ligne à dose efficace ; si activité persistante : anti-TNF, anti-IL-17 ou inhibiteur de JAK. Le méthotrexate n’a pas d’efficacité axiale ; corticothérapie générale non recommandée.",
    ASAS, saisie=ordre("Exercice et kinésithérapie", "AINS à dose efficace", "Réévaluation de l’activité", "Biothérapie ou anti-JAK")))
C(Carte("spa-n2-dac1", "197-09", "signes", "Dactylite", "multiple", 2,
    "Dactylite (« orteil en saucisse ») : maladies évocatrices ?",
    ["Rhumatisme psoriasique", "Arthrite réactionnelle", "Spondyloarthrite"],
    ["Doigt", "Tuméfaction"],
    "Doigt entier",
    "Dactylite = tuméfaction globale d’un doigt ou d’un orteil, liée à une ténosynovite des fléchisseurs et à une arthrite ; très évocatrice de spondyloarthrite, en particulier du rhumatisme psoriasique et de l’arthrite réactionnelle. Diagnostic différentiel : goutte, infection.",
    SFR, saisie=multiple("+Rhumatisme psoriasique", "+Arthrite réactionnelle", "+Spondyloarthrite", "Polyarthrite rhumatoïde débutante", "Arthrose digitale")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("spa-q2-def1", "197-01", "maladies", "Spondyloarthrites : définition", "multiple", 2,
    "Maladies du groupe des spondyloarthrites ?",
    ["Spondylarthrite ankylosante", "Rhumatisme psoriasique", "Arthrite réactionnelle", "Rhumatisme des MICI"],
    ["Rachis", "Enthèse"],
    "Groupe",
    "Rhumatismes inflammatoires chroniques ayant en commun l’enthésite (inflammation de l’insertion osseuse des tendons), une atteinte axiale et/ou périphérique, des manifestations extra-articulaires (uvéite, psoriasis, maladies inflammatoires chroniques de l’intestin). HLA-B27 fréquent mais insuffisant au diagnostic.",
    ASAS, saisie=multiple("+Spondylarthrite ankylosante", "+Rhumatisme psoriasique", "+Arthrite réactionnelle", "+Rhumatisme des MICI", "Polyarthrite rhumatoïde", "Chondrocalcinose")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("spa-u2-asas1", "197-07", "scores", "Critères ASAS de spondyloarthrite axiale", "truefalse", 3,
    "Critères ASAS de spondyloarthrite axiale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rachis", "Sacro-iliaques"],
    "Classification",
    "Critères ASAS de spondyloarthrite axiale (rachialgie ≥ 3 mois, début avant 45 ans) : sacro-iliite à l’imagerie (radiographie ou IRM) + ≥ 1 signe de spondyloarthrite (lombalgie inflammatoire, arthrite, enthésite, uvéite, psoriasis, MICI, HLA-B27, CRP élevée, réponse aux AINS, antécédents familiaux), ou HLA-B27 + ≥ 2 signes. Ce sont des critères de classification, non de diagnostic individuel.",
    ASAS, saisie=vrai_faux("V Début avant 45 ans | Début après 45 ans", "V Sacro-iliite à l’IRM acceptée | Radiographie exigée pour la sacro-iliite", "V Critères de classification | Critères de diagnostic individuel")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("spa-w2-ext1", "197-06", "signes", "Signes extra-articulaires des spondyloarthrites", "multiple", 2,
    "Spondyloarthrite : quelles atteintes en dehors des articulations ?",
    ["Uvéite antérieure aiguë", "Psoriasis", "MICI", "Insuffisance aortique"],
    ["Rachis", "HLA-B27"],
    "Spectre",
    "Signes extra-articulaires : uvéite antérieure aiguë (œil rouge douloureux, urgence ophtalmologique), psoriasis et MICI qui font partie du spectre des spondyloarthrites, atteinte cardiaque de la spondyloarthrite (insuffisance aortique, troubles de conduction). Rarement fibrose pulmonaire apicale.",
    COFER, saisie=multiple("+Uvéite antérieure aiguë", "+Psoriasis", "+MICI", "+Insuffisance aortique", "Sclérite nécrosante", "Nodules sous-cutanés rhumatoïdes")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("spa-z2-img1", "197-12", "imagerie", "Imagerie raisonnée de la spondyloarthrite", "truefalse", 2,
    "Spondyloarthrite : imagerie, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rachis", "Sacro-iliaque"],
    "Imagerie",
    "La radiographie montre des lésions plus tardives ; IRM des sacro-iliaques si radiographie normale ; pas d’IRM répétée ni de scanner systématique ; échographie pour les enthésites. HLA-B27 présent chez 80-90 % des spondyloarthrites axiales mais chez 7 % de la population générale : sa présence ne suffit pas au diagnostic ; CRP élevée dans environ la moitié des cas.",
    COFER, saisie=vrai_faux("V Radiographie tardive | Radiographie précoce", "V Échographie des enthésites | Échographie des sacro-iliaques", "V CRP élevée dans la moitié des cas | CRP élevée chez tous")))
C(Carte("spa-z2-dac1", "197-09", "mecanismes", "Mécanisme de la dactylite", "unique", 2,
    "Dactylite : lésion anatomique principale ?",
    ["Ténosynovite des fléchisseurs"],
    ["Doigt", "Saucisse"],
    "Mécanisme",
    "Dactylite : tuméfaction globale d’un doigt ou d’un orteil (« en saucisse »), liée à une ténosynovite des fléchisseurs et à des enthésites ; évocatrice de rhumatisme psoriasique ou de spondyloarthrite. Diagnostic différentiel : goutte, infection, sarcoïdose.",
    COFER, saisie=unique("+Ténosynovite des fléchisseurs", "Fracture de phalange", "Ostéonécrose", "Arthrose interphalangienne distale évoluée")))
C(Carte("spa-z2-syn1", "197-10", "imagerie", "Syndesmophytes et ostéophytes", "match", 2,
    "Associer chaque image rachidienne à sa maladie.",
    ["Appariement"],
    ["Rachis", "Radiographie"],
    "Ossifications",
    "Syndesmophytes : ossifications fines verticales unissant deux vertèbres (spondyloarthrite), à distinguer des ostéophytes horizontaux de l’arthrose ; ankylose en colonne bambou au stade évolué ; érosions et ostéocondensation des coins antérieurs (Romanus).",
    COFER, saisie=appariement(("Syndesmophyte vertical", "Spondyloarthrite"), ("Ostéophyte horizontal", "Arthrose"), ("Colonne bambou", "Ankylose évoluée"))))

# --- couverture 2026-12 (vague 34) ---
C(Carte("spa-b3-def1", "197-01", "maladies", "Spondyloarthrites : liste", "multiple", 2,
    "Spondyloarthrites : maladies apparentées autres que la spondylarthrite ?",
    ["Rhumatisme psoriasique", "Arthrite réactionnelle", "Rhumatisme des MICI"],
    ["Rachis", "Inflammation"],
    "Groupe",
    "Spondyloarthrites : rhumatismes inflammatoires chroniques ayant en commun l’enthésite (inflammation de l’insertion osseuse des tendons), atteinte axiale, arthrites périphériques et des manifestations extra-articulaires (uvéite, psoriasis, MICI) ; groupe : spondylarthrite ankylosante, rhumatisme psoriasique, arthrites réactionnelles, rhumatismes des maladies inflammatoires chroniques de l’intestin ; HLA-B27 fréquent mais insuffisant au diagnostic.",
    COFER, saisie=multiple("+Rhumatisme psoriasique", "+Arthrite réactionnelle", "+Rhumatisme des MICI", "Polyarthrite rhumatoïde", "Goutte")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("spa-c3-ster1", "197-05", "signes", "Spondyloarthrite : atteintes thoraciques", "multiple", 2,
    "Spondyloarthrite : atteintes thoraciques possibles ?",
    ["Sterno-costo-claviculaire", "Manubrio-sternale", "Thoracique antérieure"],
    ["Thorax", "Rachis"],
    "Atteintes",
    "Signes articulaires des spondyloarthrites : rachialgie inflammatoire, sacro-iliite (fessalgies à bascule), atteinte de la paroi thoracique (sterno-costo-claviculaire, manubrio-sternale, douleurs thoraciques antérieures), arthrites périphériques (oligoarthrite asymétrique des membres inférieurs), enthésites (talon), dactylites.",
    COFER, saisie=multiple("+Sterno-costo-claviculaire", "+Manubrio-sternale", "+Thoracique antérieure", "Polyarthrite symétrique des mains", "Arthrose des genoux")))
C(Carte("spa-c3-fess1", "197-05", "signes", "Sacro-iliite : douleur", "unique", 2,
    "Sacro-iliite : douleur typique ?",
    ["Fessalgie à bascule"],
    ["Bassin", "Spondyloarthrite"],
    "Douleur",
    "Sacro-iliite des spondyloarthrites : fessalgies inflammatoires, uni- ou bilatérales, volontiers à bascule, pouvant irradier à la face postérieure de la cuisse sans dépasser le genou ; une polyarthrite symétrique des petites articulations évoque plutôt une polyarthrite rhumatoïde.",
    COFER, saisie=unique("+Fessalgie à bascule", "Sciatalgie jusqu’au gros orteil", "Douleur inguinale mécanique", "Cruralgie de la face antérieure")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("spa-d3-ext1", "197-06", "complications", "Spondyloarthrite : atteintes extra-articulaires", "match", 2,
    "Atteinte extra-articulaire de spondyloarthrite et organe : appariez.",
    ["Appariement"],
    ["Rachis", "Organes"],
    "Atteintes",
    "Manifestations extra-articulaires des spondyloarthrites : œil (uvéite antérieure aiguë, unilatérale, à bascule), peau (psoriasis), intestin (MICI), cœur (insuffisance aortique, troubles de conduction), poumon (fibrose apicale, rare).",
    SFR, saisie=appariement(("Œil", "Uvéite antérieure aiguë"), ("Peau", "Psoriasis"), ("Intestin", "Maladie de Crohn"), ("Cœur", "Insuffisance aortique"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("spa-f3-ent1", "197-09", "signes", "Spondyloarthrite : enthésites", "multiple", 2,
    "Spondyloarthrite : enthésites périphériques typiques ?",
    ["Talalgie achilléenne", "Talalgie plantaire inférieure", "Tubérosité tibiale antérieure"],
    ["Tendon", "Inflammation"],
    "Enthésites",
    "Spondyloarthrites : atteinte axiale (sacro-iliite, rachis), périphérique (oligoarthrite asymétrique des membres inférieurs), dactylite (orteil en saucisse : ténosynovite et arthrite), enthésites (talalgie inférieure ou postérieure : enthésite calcanéenne, achilléenne, tubérosité tibiale) ; extra-articulaires : uvéite, psoriasis, MICI.",
    ASAS, saisie=multiple("+Talalgie achilléenne", "+Talalgie plantaire inférieure", "+Tubérosité tibiale antérieure", "Épicondylite du joueur de tennis isolée", "Canal carpien")))
C(Carte("spa-f3-sac1", "197-10", "imagerie", "Sacro-iliite : IRM", "unique", 2,
    "Spondyloarthrite débutante, radiographie normale : examen de la sacro-iliite ?",
    ["IRM des sacro-iliaques"],
    ["Bassin", "Inflammation"],
    "Examen",
    "Imagerie des spondyloarthrites : radiographie du bassin (sacro-iliite : pseudo-élargissement, érosions, condensation, ankylose ; tardive), radiographie du rachis (syndesmophytes, mise au carré, signe de Romanus, colonne bambou) ; IRM des sacro-iliaques (œdème osseux sous-chondral en STIR) : diagnostic précoce quand la radiographie est normale.",
    SFR, saisie=unique("+IRM des sacro-iliaques", "Scintigraphie thyroïdienne", "Radiographie sacro-iliaque répétée", "Densitométrie osseuse")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("spa-h3-def1", "197-01", "maladies", "Spondyloarthrites : définition", "truefalse", 2,
    "Spondyloarthrites : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rachis", "Inflammation"],
    "Définition",
    "Spondyloarthrites : rhumatismes inflammatoires chroniques ayant en commun l’enthésite (inflammation de l’insertion osseuse des tendons), avec atteinte axiale et/ou périphérique (oligoarthrite asymétrique des membres inférieurs) et des manifestations extra-articulaires ; incluent rhumatisme psoriasique, arthrites réactionnelles, rhumatismes des MICI ; HLA-B27 fréquent mais insuffisant au diagnostic.",
    SFR, saisie=vrai_faux("V Enthésite : lésion commune | Synovite érosive : lésion commune", "V Oligoarthrite asymétrique des membres inférieurs | Polyarthrite symétrique des mains", "F HLA-B27 suffisant au diagnostic | HLA-B27 insuffisant au diagnostic")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("spa-i3-extra1", "197-06", "maladies", "Spondyloarthrites : signes extra-articulaires", "multiple", 2,
    "Spondylarthrite : atteintes de l’œil, du cœur et de l’intestin ?",
    ["Uvéite antérieure aiguë", "Troubles de conduction", "Rectocolite hémorragique"],
    ["Rachis", "Œil"],
    "Extra-articulaires",
    "Manifestations extra-articulaires des spondyloarthrites : uvéite antérieure aiguë (œil rouge douloureux, urgence ophtalmologique), psoriasis, MICI (maladie de Crohn, rectocolite hémorragique) qui font partie du spectre ; atteinte cardiaque (insuffisance aortique, troubles de conduction) ; rarement fibrose pulmonaire apicale.",
    SFR, saisie=multiple("+Uvéite antérieure aiguë", "+Troubles de conduction", "+Rectocolite hémorragique", "Sclérite nécrosante de règle", "Glaucome congénital")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("spa-l3-dac1", "197-09", "signes", "Dactylite", "truefalse", 2,
    "Dactylite (doigt ou orteil en saucisse) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Doigt", "Saucisse"],
    "Dactylite",
    "Dactylite : tuméfaction globale d’un doigt ou d’un orteil (« en saucisse ») liée à une ténosynovite des fléchisseurs associée à une arthrite ; très évocatrice de spondyloarthrite (rhumatisme psoriasique, arthrite réactionnelle), avec oligoarthrite asymétrique des membres inférieurs ; diagnostic différentiel : goutte, sarcoïdose, infection (ténosynovite septique), drépanocytose chez l’enfant.",
    ASAS, saisie=vrai_faux("V Liée à une ténosynovite des fléchisseurs | Liée à une arthrite isolée de l’IPD", "V Orteil en saucisse | Orteil en griffe", "F Très évocatrice de polyarthrite rhumatoïde | Très évocatrice de spondyloarthrite")))
C(Carte("spa-l3-rx1", "197-10", "imagerie", "Spondyloarthrite : rachis", "truefalse", 2,
    "Imagerie du rachis dans la spondyloarthrite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rachis", "Imagerie"],
    "Rachis",
    "Radiographie du rachis : érosions des coins vertébraux puis ostéocondensation des coins antérieurs (« coins brillants »), puis mise au carré des vertèbres, syndesmophytes (ossifications fines verticales unissant deux vertèbres, ponts osseux fins) jusqu’à l’ankylose en colonne bambou au stade évolué ; IRM : œdème osseux sous-chondral en STIR, diagnostic précoce quand la radiographie est normale.",
    COFER, saisie=vrai_faux("V Syndesmophytes fins verticaux | Ostéophytes grossiers horizontaux", "V Colonne bambou au stade évolué | Colonne bambou au stade précoce", "F IRM : graisse sous-chondrale aiguë en STIR | IRM : œdème osseux sous-chondral en STIR")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("spa-n3-ext1", "197-06", "signes", "Spondyloarthrite : extra-articulaire", "match", 2,
    "Associer chaque manifestation extra-articulaire de spondyloarthrite à son organe",
    ["Appariement"],
    ["Organes", "Rhumatisme"],
    "Extra-articulaire",
    "Manifestations extra-articulaires des spondyloarthrites : uvéite antérieure aiguë (œil rouge douloureux unilatéral, urgence ophtalmologique), psoriasis cutané et unguéal, MICI qui font partie du spectre des spondyloarthrites ; atteinte cardiaque de la spondyloarthrite : insuffisance aortique, troubles de conduction ; rarement fibrose pulmonaire apicale.",
    COFER, saisie=appariement(("Œil rouge douloureux", "Uvéite antérieure"), ("Diarrhée chronique sanglante", "MICI"), ("Souffle diastolique", "Insuffisance aortique"), ("Ongles ponctués", "Psoriasis"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("spa-o3-dac1", "197-09", "signes", "Dactylite", "truefalse", 2,
    "Dactylite (orteil en saucisse) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Doigt", "Gonflement"],
    "Photographie",
    "Dactylite = tuméfaction globale d’un doigt ou d’un orteil (doigt ou orteil en saucisse) par ténosynovite des fléchisseurs et arthrite ; évocatrice des spondyloarthrites, en particulier du rhumatisme psoriasique ; associée à oligoarthrite asymétrique des membres inférieurs, enthésites (talalgie inférieure), atteinte axiale ; diagnostic différentiel : goutte, infection, sarcoïdose.",
    COFER, saisie=vrai_faux("V Tuméfaction globale du doigt | Tuméfaction limitée à une articulation", "V Évoque le rhumatisme psoriasique | Évoque l’arthrose digitale", "F Polyarthrite symétrique associée | Oligoarthrite asymétrique associée")))
C(Carte("spa-o3-rx1", "197-10", "imagerie", "Spondyloarthrite : radiographie du rachis", "order", 2,
    "Spondyloarthrite axiale : ordre d’apparition des signes radiographiques vertébraux",
    ["Ordre"],
    ["Rachis", "Radiographie"],
    "Radiographie",
    "Radiographies du rachis dans la spondyloarthrite : érosions des coins vertébraux (signe de Romanus), ostéocondensation des coins antérieurs, puis mise au carré des vertèbres, puis syndesmophytes (ossifications fines verticales unissant deux vertèbres), puis ankylose en colonne bambou (ossification ligamentaire) ; l’IRM des sacro-iliaques permet un diagnostic précoce quand la radiographie est normale.",
    ASAS, saisie=ordre("Érosion des coins vertébraux", "Mise au carré des vertèbres", "Syndesmophytes", "Colonne bambou")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("spa-p3-uve1", "197-06", "signes", "Spondyloarthrite : uvéite et poumon", "truefalse", 2,
    "Spondyloarthrite : caractères de l’uvéite et de l’atteinte pulmonaire, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Rachis"],
    "Extra-articulaire",
    "Manifestations extra-articulaires des spondyloarthrites : uvéite antérieure aiguë (œil rouge douloureux unilatéral, récidivante, à bascule, urgence ophtalmologique), psoriasis, MICI (qui font partie du spectre), atteinte cardiaque (insuffisance aortique, troubles de conduction) ; rarement fibrose pulmonaire apicale.",
    SFR, saisie=vrai_faux("V Uvéite antérieure aiguë unilatérale, récidivante | Uvéite postérieure bilatérale chronique", "V Fibrose pulmonaire apicale, rare | Fibrose pulmonaire basale, fréquente", "F Uvéite à traiter sans urgence | Uvéite = urgence ophtalmologique")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("spa-s3-b27v1", "197-12", "biologie", "HLA-B27 : valeur", "unique", 2,
    "Lombalgie inflammatoire, HLA-B27 positif : valeur de ce résultat ?",
    ["Ne suffit pas au diagnostic"],
    ["Gène", "Rachis"],
    "Valeur",
    "HLA-B27 : présent chez 80-90 % des spondyloarthrites axiales mais chez 7 % de la population générale ; sa présence seule n’affirme pas le diagnostic ; radiographie du bassin puis IRM des sacro-iliaques si normale ; pas d’IRM répétée ni de scanner systématique ; radiographies des arthrites périphériques.",
    COFER, saisie=unique("+Ne suffit pas au diagnostic", "Affirme une spondyloarthrite", "Impose une IRM annuelle", "Contre-indique les AINS")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-197-01", "197-11", "imagerie", "Spondyloarthrites", "unique", 5,
    "Sacro-iliite radiographique : critères de quelle ville ?",
    ["New York"],
    ["Grade 0 à 4", "Bilatérale ≥ 2"],
    "Imagerie",
    "New York modifié : sacro-iliite bilatérale ≥ grade 2 ou unilatérale ≥ grade 3.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+New York", "Rome", "Budapest", "Berlin")))
C(Carte("v70-197-02", "197-13", "medicaments", "Spondyloarthrites", "unique", 5,
    "Spondyloarthrite axiale : place du méthotrexate ?",
    ["Inefficace sur le rachis"],
    ["Utile si arthrites périphériques", "Biothérapie ensuite"],
    "Traitement",
    "Les traitements de fond classiques n’agissent pas sur l’atteinte axiale.",
    ("Société française de rhumatologie · Recommandations pour la prise en charge des spondyloarthrites, 2022", "https://sfr.larhumatologie.fr"), saisie=unique("+Inefficace sur le rachis", "Réservé aux enfants", "Obligatoire avec les AINS", "Dès le diagnostic")))
C(Carte("v70-197-03", "197-13", "medicaments", "Spondyloarthrites", "unique", 5,
    "Spondyloarthrite avec Crohn actif : biothérapie à éviter ?",
    ["Anti-IL-17"],
    ["Sécukinumab", "Poussée digestive"],
    "Traitement",
    "Les anti-IL-17 peuvent déclencher ou aggraver une MICI ; préférer un anti-TNF monoclonal.",
    ("Société française de rhumatologie · Recommandations pour la prise en charge des spondyloarthrites, 2022", "https://sfr.larhumatologie.fr"), saisie=unique("+Anti-IL-17", "Infliximab", "Adalimumab", "Anti-TNF monoclonal")))
C(Carte("v70-197-04", "197-13", "medicaments", "Spondyloarthrites", "unique", 5,
    "Spondyloarthrite axiale : nombre d’AINS à essayer avant une biothérapie ?",
    ["2"],
    ["Dose maximale tolérée", "4 semaines au total"],
    "Quantité",
    "Échec d’au moins deux AINS sur 4 semaines au total, avec maladie active.",
    ("Société française de rhumatologie · Recommandations pour la prise en charge des spondyloarthrites, 2022", "https://sfr.larhumatologie.fr"), saisie=unique("+2", "1", "4", "10")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-197-05", "197-13", "medicaments", "Spondyloarthrite", "unique", 6,
    "Spondyloarthrite axiale en échec de deux AINS : quelle classe ensuite ?",
    ["Anti-TNF"],
    ["Biothérapie", "Au moins 3 mois d’essai"],
    "Traitement",
    "Anti-IL-17 et inhibiteurs de JAK sont les autres options.",
    ("Société française de rhumatologie · Recommandations pour la prise en charge des spondyloarthrites, 2022", "https://sfr.larhumatologie.fr"), saisie=unique("+Anti-TNF", "Corticoïde oral", "Méthotrexate", "Anti-IL-6")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-197-06", "197-01", "maladies", "Spondyloarthrites", "unique", 6,
    "Oligoarthrite trois semaines après une urétrite : quelle maladie ?",
    ["Arthrite réactionnelle"],
    ["Conjonctivite", "Chlamydia, Salmonella"],
    "Diagnostic",
    "Ancien syndrome de Fiessinger-Leroy-Reiter.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Arthrite réactionnelle", "Goutte", "Polyarthrite rhumatoïde", "Lupus")))
C(Carte("v70-197-07", "197-13", "medicaments", "Spondyloarthrite", "unique", 7,
    "Spondyloarthrite et maladie de Crohn active : quels antidouleurs déconseiller ?",
    ["Tous les AINS"],
    ["Risque de poussée digestive", "Préférer une biothérapie"],
    "Traitement",
    "Un anti-TNF anticorps traite les deux maladies.",
    ("Société française de rhumatologie · Recommandations pour la prise en charge des spondyloarthrites, 2022", "https://sfr.larhumatologie.fr"), saisie=unique("+Tous les AINS", "Kétoprofène seul", "Naproxène seul", "Aucun")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-197-08", "197-12", "imagerie", "Spondyloarthrite", "unique", 8,
    "Critères de New York : quelle sacro-iliite radiographique suffit ?",
    ["Grade 2 bilatérale"],
    ["Ou grade 3-4 d’un côté", "Radiographie du bassin"],
    "Imagerie",
    "Le grade 4 correspond à l’ankylose.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Grade 2 bilatérale", "Grade 1 bilatérale", "Grade 1 unilatérale", "Grade 2 unilatérale")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-197-09", "197-13", "medicaments", "Spondyloarthrite", "unique", 7,
    "Spondyloarthrite axiale : place des corticoïdes par voie générale ?",
    ["Aucune"],
    ["Infiltration locale possible", "AINS d’abord"],
    "Traitement",
    "Infiltration des sacro-iliaques envisageable.",
    ("Société française de rhumatologie · Recommandations pour la prise en charge des spondyloarthrites, 2022", "https://sfr.larhumatologie.fr"), saisie=unique("+Aucune", "En première ligne", "À vie", "En cure annuelle")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-197-10", "197-05", "signes", "Spondyloarthrite", "unique", 7,
    "Fesses douloureuses à bascule : quel horaire ?",
    ["Réveil nocturne en seconde partie"],
    ["Dérouillage matinal prolongé", "Mieux en bougeant"],
    "Sémiologie",
    "Horaire inflammatoire.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Réveil nocturne en seconde partie", "Après l’effort", "À l’effort seul", "En fin de journée")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-197-11", "197-08", "signes", "Spondyloarthrites", "unique", 7,
    "Arthrite, conjonctivite et urétrite : quel syndrome ?",
    ["Fiessinger-Leroy-Reiter"],
    ["Après infection génitale ou digestive", "HLA-B27"],
    "Sémiologie",
    "Balanite circinée, kératodermie.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Fiessinger-Leroy-Reiter", "Sjögren", "Behçet", "Löfgren")))
C(Carte("v70-197-12", "197-14", "complications", "Spondyloarthrite", "unique", 7,
    "Spondyloarthrite ancienne : quelle valve peut fuir ?",
    ["Aortique"],
    ["Aortite", "BAV aussi"],
    "Complication",
    "Échographie si souffle.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Aortique", "Tricuspide", "Rétrécissement mitral", "Mitrale seule")))
C(Carte("v71-197-01", "197-12", "biologie", "Uvéites à répétition", "unique", 4,
    "Quel antigène va avec des uvéites antérieures aiguës à répétition ?",
    ["HLA-B27"],
    ["Rachialgie nocturne", "7 % de la population"],
    "Antigène",
    "Il oriente vers une spondyloarthrite sans la prouver.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+HLA-B27", "HLA-DR4", "HLA-DQ8", "HLA-DQ2")))
C(Carte("v71-197-02", "197-04", "imagerie", "Des ponts entre vertèbres", "unique", 1,
    "Spondyloarthrite évoluée : quelles ossifications relient les vertèbres ?",
    ["Syndesmophytes"],
    ["Colonne bambou", "Verticaux et fins"],
    "Lésion",
    "Ils aboutissent à la colonne bambou.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Syndesmophytes", "Ostéophytes en bec de perroquet", "Tassements", "Géodes")))
C(Carte("v71-197-03", "197-10", "imagerie", "Un coin rongé", "unique", 2,
    "Spondyloarthrite précoce, coins antérieurs des vertèbres rongés puis denses : quel signe ?",
    ["Signe de Romanus"],
    ["Vertèbre au carré ensuite", "Radiographie de profil"],
    "Signe",
    "La vertèbre devient ensuite carrée.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Signe de Romanus", "Signe de Schober", "Signe de Scheuermann", "Signe de Baastrup")))
C(Carte("v71-197-04", "197-10", "imagerie", "Avant que la radiographie parle", "unique", 1,
    "Fessalgies à bascule, clichés du bassin normaux : quel examen voit l’inflammation ?",
    ["IRM des sacro-iliaques"],
    ["Œdème osseux en séquence STIR", "Homme jeune"],
    "Examen",
    "Un œdème osseux sous-chondral est recherché.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+IRM des sacro-iliaques", "Scanner cérébral", "Ostéodensitométrie", "Échographie hépatique")))
C(Carte("v71-197-05", "197-13", "medicaments", "Œil et rachis", "unique", 2,
    "Uvéites à répétition dans une spondyloarthrite : quel type d’anti-TNF choisir ?",
    ["Anticorps monoclonal"],
    ["Adalimumab, infliximab", "Étanercept moins efficace sur l’œil"],
    "Type",
    "L’étanercept protège moins l’œil.",
    ("Société française de rhumatologie · Recommandations pour la prise en charge des spondyloarthrites, 2022", "https://sfr.larhumatologie.fr"), saisie=unique("+Anticorps monoclonal", "Récepteur soluble", "Anti-IL-1", "Interféron")))
C(Carte("v71-197-06", "197-13", "medicaments", "Une poussée à ne pas provoquer", "unique", 2,
    "Dos inflammatoire et diarrhée glairosanglante par maladie de Crohn : quelle classe éviter ?",
    ["Tous les AINS"],
    ["Risque de poussée digestive", "Coxibs compris"],
    "Classe",
    "Les coxibs ne font pas exception pendant une poussée.",
    ("Société française de rhumatologie · Recommandations pour la prise en charge des spondyloarthrites, 2022", "https://sfr.larhumatologie.fr"), saisie=unique("+Tous les AINS", "Tous les anti-TNF", "Le paracétamol", "Les opioïdes faibles")))
C(Carte("v71-197-07", "197-13", "medicaments", "Ni comprimé ni bolus de cortisone", "unique", 1,
    "Cortancyl réclamé pour une forme axiale de spondyloarthrite : quelle indication ?",
    ["Aucune"],
    ["Infiltration locale possible", "AINS d’abord"],
    "Indication",
    "L’infiltration sacro-iliaque reste possible.",
    ("Société française de rhumatologie · Recommandations pour la prise en charge des spondyloarthrites, 2022", "https://sfr.larhumatologie.fr"), saisie=unique("+Aucune", "En première intention", "En relais des AINS", "En cure de trois mois")))
C(Carte("v71-197-08", "197-13", "medicaments", "Bon pour les mains, pas pour le dos", "unique", 2,
    "Méthotrexate et lombalgies inflammatoires : quel résultat attendre ?",
    ["Inefficace sur le rachis"],
    ["Utile aux formes périphériques", "Anti-TNF après échec des AINS"],
    "Résultat",
    "Il garde un intérêt dans les arthrites périphériques.",
    ("Société française de rhumatologie · Recommandations pour la prise en charge des spondyloarthrites, 2022", "https://sfr.larhumatologie.fr"), saisie=unique("+Inefficace sur le rachis", "Efficace en deux semaines", "Curatif de l’ankylose", "Équivalent aux AINS")))
C(Carte("v71-197-09", "197-07", "methodologie", "Fait pour les études", "unique", 3,
    "Critères de spondyloarthrite de 2009 : dans quel but les a-t-on construits ?",
    ["Classification"],
    ["Groupes homogènes pour la recherche", "Diagnostic laissé au clinicien"],
    "But",
    "Le diagnostic reste clinique.",
    ("ASAS · Classification criteria for axial spondyloarthritis, Ann Rheum Dis 2009", "https://doi.org/10.1136/ard.2009.108233"), saisie=unique("+Classification", "Remboursement", "Dépistage de masse", "Pronostic vital")))
C(Carte("v71-197-10", "197-12", "imagerie", "Le talon à la sonde", "unique", 2,
    "Spondyloarthrite : quelle imagerie sans rayons pour un talon douloureux ?",
    ["L’échographie des enthésites"],
    ["Doppler", "Insertion tendineuse"],
    "Imagerie",
    "La radiographie reste longtemps normale.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+L’échographie des enthésites", "La scintigraphie osseuse", "La radiographie du calcanéum", "Le scanner du pied")))
C(Carte("v71-197-11", "197-08", "maladies", "Trois organes après l’infection", "unique", 7,
    "Triade oculo-urétro-synoviale après une diarrhée : quel éponyme ?",
    ["Fiessinger-Leroy-Reiter"],
    ["HLA-B27", "Chlamydia ou Yersinia"],
    "Éponyme",
    "On parle aujourd’hui d’arthrite réactionnelle.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Fiessinger-Leroy-Reiter", "Sjögren", "Behçet", "Still")))
C(Carte("v71-197-12", "197-05", "signes", "Trois heures du matin", "unique", 6,
    "Pygalgie de spondyloarthrite : à quel moment réveille-t-elle ?",
    ["En seconde partie de nuit"],
    ["Rythme inflammatoire", "Dérouillage"],
    "Moment",
    "Se lever et bouger soulage.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+En seconde partie de nuit", "À l’endormissement", "En milieu d’après-midi", "Après un repas")))
C(Carte("v71-197-13", "197-12", "imagerie", "Des deux côtés", "unique", 8,
    "Spondylarthrite dite radiographique : quel stade minimal au bassin ?",
    ["Un grade 2 bilatéral"],
    ["1984", "Bassin de face"],
    "Stade",
    "D’un seul côté, il faut un grade 3 ou 4.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Un grade 2 bilatéral", "Un grade 1 unilatéral", "Un grade 1 bilatéral", "Un grade 2 unilatéral")))
C(Carte("v71-197-14", "197-14", "complications", "Une racine qui s’élargit", "unique", 7,
    "HLA-B27 et cœur : quelle valve se dégrade avec les années ?",
    ["Aortique"],
    ["Fuite", "Bloc auriculoventriculaire"],
    "Valve",
    "Le tissu de conduction voisin peut aussi être touché.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Aortique", "Mitrale", "Tricuspide", "Pulmonaire")))
C(Carte("v71-197-15", "197-10", "imagerie", "Une colonne en bambou", "unique", 6,
    "Colonne bambou : quelles ossifications la forment ?",
    ["Syndesmophytes"],
    ["Fins et verticaux", "HLA-B27 fréquent"],
    "Ossifications",
    "Les becs horizontaux et épais appartiennent à l’arthrose.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Syndesmophytes", "Ostéophytes", "Nodules de Schmorl", "Tophus calcifiés")))
C(Carte("v71-197-16", "197-12", "imagerie", "Avant la radiographie", "unique", 6,
    "Spondyloarthrite axiale débutante : quel hypersignal en STIR du bassin ?",
    ["Œdème osseux sous-chondral"],
    ["Sacro-iliaques", "Radiographies encore normales"],
    "Hypersignal",
    "Un œdème isolé se voit aussi chez le sportif.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Œdème osseux sous-chondral", "Épanchement du Douglas", "Graisse sous-cutanée", "Fracture du sacrum")))
C(Carte("v71-197-17", "197-11", "imagerie", "Des fesses douloureuses au réveil", "unique", 4,
    "Spondyloarthrite axiale : quelle répartition a l’atteinte des sacro-iliaques ?",
    ["Souvent symétrique"],
    ["Condensation des berges", "Stades 0 à 4"],
    "Répartition",
    "Une forme d’un seul côté fait évoquer une infection.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Souvent symétrique", "Limitée au coccyx", "Étendue au pubis seul", "Le plus souvent à droite")))
C(Carte("v71-197-18", "197-11", "scores", "Une ville dans un score", "unique", 5,
    "Critères radiologiques modifiés de 1984 : quelle ville leur a donné son nom ?",
    ["New York"],
    ["Sacro-iliaques", "Grade 2 bilatéral"],
    "Ville",
    "Les critères ASAS y ont ajouté l’IRM.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+New York", "Berlin", "Amsterdam", "Rome")))
C(Carte("v71-197-19", "197-05", "signes", "Sous la rotule", "unique", 5,
    "Spondyloarthrite, douleur osseuse sous la rotule : quelle enthésite ?",
    ["Tubérosité tibiale antérieure"],
    ["Insertion patellaire", "Douleur à la pression"],
    "Localisation",
    "Chez l’adolescent sportif, penser à Osgood-Schlatter.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Tubérosité tibiale antérieure", "Grand trochanter", "Épicondyle latéral", "Styloïde radiale")))
C(Carte("v71-197-20", "197-09", "signes", "Derrière la chaussure", "unique", 5,
    "HLA-B27, douleur du talon au premier pas : quelle enthésite en arrière ?",
    ["Talalgie achilléenne"],
    ["Calcanéum", "Rechute à l’arrêt des AINS"],
    "Enthésite",
    "Une atteinte des deux côtés est évocatrice.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Talalgie achilléenne", "Pubalgie", "Épicondylalgie", "Gonalgie externe")))
C(Carte("v71-197-21", "197-05", "signes", "Une horloge particulière", "unique", 5,
    "Rachialgie inflammatoire : à quel moment réveille-t-elle ?",
    ["En deuxième partie de nuit"],
    ["Dérouillage matinal", "Avant 45 ans"],
    "Moment",
    "Le patient se lève pour se soulager.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+En deuxième partie de nuit", "Dès l’endormissement", "Au premier changement de position", "Une heure après le coucher")))
C(Carte("v71-197-22", "197-05", "signes", "Un orteil tout entier", "unique", 5,
    "Doigt « en saucisse » d’une spondyloarthrite : quel terme médical ?",
    ["Dactylite"],
    ["Doigt entier", "Plusieurs structures atteintes"],
    "Terme",
    "Elle associe arthrite et ténosynovite.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Dactylite", "Podagre", "Onychomycose", "Hallux valgus")))
C(Carte("v71-197-23", "197-01", "signes", "Un œil rouge et un dos raide", "unique", 5,
    "Spondyloarthrite : quelle atteinte oculaire peut l’accompagner ?",
    ["Uvéite antérieure aiguë"],
    ["Œil rouge et douloureux", "Unilatérale, à bascule"],
    "Atteinte",
    "Elle se traite par collyres corticoïdes et mydriatiques.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Uvéite antérieure aiguë", "Glaucome aigu", "Cataracte", "Rétinite pigmentaire")))
C(Carte("v71-197-24", "197-01", "signes", "Une fesse puis l’autre", "unique", 4,
    "Spondyloarthrite axiale : quelle lésion du bassin cherche-t-on à l’IRM ?",
    ["Sacro-iliite"],
    ["Douleur fessière à bascule", "IRM si radio normale"],
    "Atteinte",
    "Elle donne des douleurs inflammatoires, surtout en fin de nuit.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Sacro-iliite", "Coxarthrose", "Nécrose de la tête fémorale", "Sciatique")))
C(Carte("v71-197-25", "197-10", "imagerie", "Une colonne de bambou", "unique", 5,
    "Spondyloarthrite évoluée : quelle image relie deux vertèbres ?",
    ["Syndesmophyte"],
    ["Fin, vertical", "Ankylose en bambou"],
    "Image",
    "L’ostéophyte de l’arthrose est épais et horizontal.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Syndesmophyte", "Ostéophyte", "Nodule de Schmorl", "Hernie")))
C(Carte("v71-197-26", "197-12", "sante-publique", "Un gène sans la maladie", "unique", 5,
    "HLA-B27 en France : quelle part de gens bien portants le porte ?",
    ["Environ 7 %"],
    ["Présent chez 90 % des malades axiaux", "Ne suffit pas au diagnostic"],
    "Part",
    "La majorité des porteurs n’auront jamais de spondyloarthrite.",
    ("Collège français des enseignants en rhumatologie (COFER) · Référentiel, item 197", "https://www.lecofer.org"), saisie=unique("+Environ 7 %", "Environ 0,1 %", "Environ 40 %", "Environ 70 %")))
