"""Item 117 · Psoriasis."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CEDEF = ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org")
SFD = ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org")
COFER = ("COFER · Rhumatisme psoriasique ; critères CASPAR 2006", "https://www.rhumatologie.asso.fr")

LOT = Lot(items=[117], theme={117: "derm"}, icone={117: "skin"}, etiquette={117: "Psoriasis"})
C = LOT.cartes.append

C(Carte("psor-frequence", "117-01", "sante-publique", "Fréquence du psoriasis", "single", 2,
    "Quelle proportion de la population française est atteinte de psoriasis ?",
    ["Environ 2 à 4 %"],
    ["Fréquent", "Deux pics"],
    "Épidémiologie",
    "Le psoriasis touche environ 2 à 4 % de la population française (selon les études), sans prédominance de sexe, avec deux pics de début (adolescence et adulte jeune, puis vers 50-60 ans). Environ un tiers des patients ont des antécédents familiaux. Il débute dans l’enfance dans environ un tiers des cas.",
    CEDEF, saisie=unique("+Environ 2 à 4 %", "Moins de 0,1 %", "Environ 15 %", "Environ 30 %")))
C(Carte("psor-physio", "117-02", "mecanismes", "Physiopathologie du psoriasis", "multi", 2,
    "Quels mécanismes interviennent dans le psoriasis ?",
    ["Hyperprolifération kératinocytaire, axe IL-23/Th17, terrain génétique, facteurs déclenchants"],
    ["Voie cytokinique", "Traumatisme cutané"],
    "Physiopathologie",
    "Le psoriasis est une dermatose inflammatoire chronique à médiation immunitaire : activation des cellules dendritiques et de l’axe IL-23/Th17 (et du TNF-alpha), entraînant une hyperprolifération et un trouble de la différenciation des kératinocytes (renouvellement épidermique en 3 à 4 jours au lieu de 28). Terrain génétique (HLA-C*06:02). Facteurs déclenchants : stress, infections (angine streptococcique pour le psoriasis en gouttes), traumatismes cutanés (phénomène de Koebner), médicaments (lithium, bêtabloquants, antipaludéens de synthèse, interféron, sevrage de corticoïdes), alcool et tabac.",
    CEDEF, saisie=multiple("+Hyperprolifération des kératinocytes", "+Activation de l’axe IL-23/Th17", "+Prédisposition génétique", "+Phénomène de Koebner", "Infection par un dermatophyte", "Allergie alimentaire")))
C(Carte("psor-plaques", "117-03", "signes", "Psoriasis en plaques", "multi", 1,
    "Quelles caractéristiques décrivent le psoriasis en plaques classique ?",
    ["Plaques érythématosquameuses bien limitées, symétriques, coudes, genoux, cuir chevelu"],
    ["Zones bastions", "Squames blanches épaisses"],
    "Diagnostic clinique",
    "Le psoriasis en plaques associe des plaques érythémateuses bien limitées, recouvertes de squames blanches épaisses, souvent symétriques, siégeant sur les zones bastions : faces d’extension des coudes et des genoux, région lombosacrée, cuir chevelu (plaques ne dépassant pas la lisière, sans alopécie), ongles. Le prurit est possible. Le diagnostic est clinique ; la biopsie n’est faite qu’en cas de doute.",
    CEDEF, saisie=multiple("+Plaques érythématosquameuses bien limitées", "+Faces d’extension des coudes et genoux", "+Région lombosacrée", "+Atteinte du cuir chevelu sans alopécie", "Lésions vésiculeuses suintantes des plis de flexion", "Bulles tendues")))
C(Carte("psor-ongles", "117-03", "signes", "Atteintes particulières", "match", 2,
    "Associe chaque localisation de psoriasis à son aspect.",
    ["Ongles : dépressions en dé à coudre ; plis : psoriasis inversé rouge vernissé ; paumes : kératodermie"],
    ["Dé à coudre", "Inversé"],
    "Formes topographiques",
    "Ongles : dépressions ponctuées en dé à coudre, onycholyse, tache saumonée, hyperkératose sous-unguéale (associés au rhumatisme psoriasique). Plis (psoriasis inversé) : plaques rouges, vernissées, bien limitées, peu squameuses (aisselles, plis sous-mammaires, inguinaux, interfessier). Paumes et plantes : kératodermie fissuraire ou pustulose palmoplantaire. Cuir chevelu : plaques épaisses ou casque engainant les cheveux.",
    CEDEF, saisie=appariement(("Ongles", "Dépressions en dé à coudre"), ("Plis", "Plaques rouges vernissées peu squameuses"), ("Paumes et plantes", "Kératodermie fissuraire"), ("Cuir chevelu", "Plaques épaisses respectant la lisière"))))
C(Carte("psor-graves", "117-04", "maladies", "Formes graves du psoriasis", "multi", 2,
    "Quelles sont les trois formes graves du psoriasis ?",
    ["Érythrodermie, psoriasis pustuleux généralisé, rhumatisme psoriasique"],
    ["Atteinte cutanée totale", "Forme fébrile"],
    "Formes graves",
    "Les trois formes graves sont : l’érythrodermie psoriasique (atteinte de plus de 90 % de la surface cutanée, risque de déshydratation, d’hypothermie, de surinfection), le psoriasis pustuleux généralisé (pustules amicrobiennes sur fond érythémateux, fièvre, altération de l’état général, parfois après arrêt de corticoïdes généraux) et le rhumatisme psoriasique (destructeur). Les formes étendues ou altérant la qualité de vie sont aussi considérées comme sévères.",
    CEDEF, saisie=multiple("+Érythrodermie psoriasique", "+Psoriasis pustuleux généralisé", "+Rhumatisme psoriasique", "Psoriasis en gouttes", "Psoriasis du cuir chevelu")))
C(Carte("psor-dd", "117-05", "maladies", "Diagnostics différentiels", "match", 2,
    "Associe chaque diagnostic différentiel à son élément distinctif.",
    ["Dermite séborrhéique : squames grasses du visage ; pityriasis rosé : médaillon initial ; dermatophytie : bordure active"],
    ["Bordure", "Médaillon"],
    "Diagnostics différentiels",
    "Diagnostics différentiels : dermite séborrhéique (squames grasses jaunâtres des ailes du nez, sourcils, cuir chevelu ; formes frontières appelées sébopsoriasis), eczéma (vésicules, prurit, limites floues), pityriasis rosé de Gibert (médaillon initial puis éruption en sapin), dermatophytie (lésion annulaire à bordure active, prélèvement mycologique), lichen plan, syphilis secondaire (syphilides psoriasiformes : sérologie), lupus subaigu, mycosis fongoïde.",
    CEDEF, saisie=appariement(("Dermite séborrhéique", "Squames grasses des ailes du nez"), ("Pityriasis rosé de Gibert", "Médaillon initial puis éruption en sapin"), ("Dermatophytie", "Lésion annulaire à bordure active"), ("Syphilis secondaire", "Lésions palmoplantaires avec sérologie positive"))))
C(Carte("psor-rhumatisme", "117-06", "signes", "Rhumatisme psoriasique", "multi", 2,
    "Quels éléments évoquent un rhumatisme psoriasique ?",
    ["Atteinte des IPD, oligoarthrite asymétrique, dactylite, enthésite, atteinte axiale"],
    ["Orteil en saucisse", "CASPAR"],
    "Formes articulaires",
    "Le rhumatisme psoriasique touche 20 à 30 % des patients : oligoarthrite asymétrique, atteinte des interphalangiennes distales (souvent avec atteinte unguéale), polyarthrite proche de la polyarthrite rhumatoïde mais séronégative, atteinte axiale (spondyloarthrite), forme mutilante. Signes évocateurs : dactylite (orteil ou doigt en saucisse), enthésite (talalgie). Radiographies : association d’érosions et d’ossifications (destruction et reconstruction), aspect en pointe de crayon dans un godet. Classification CASPAR. Facteur rhumatoïde et anti-CCP négatifs.",
    COFER, saisie=multiple("+Atteinte des interphalangiennes distales", "+Dactylite", "+Enthésite", "+Oligoarthrite asymétrique", "Anti-CCP fortement positifs", "Tophus goutteux")))
C(Carte("psor-enfant", "117-07", "signes", "Psoriasis de l’enfant", "multi", 2,
    "Quelles particularités du psoriasis de l’enfant ?",
    ["Psoriasis en gouttes post-angine, psoriasis des langes, atteinte du visage, cuir chevelu"],
    ["Streptocoque", "Siège"],
    "Psoriasis de l’enfant",
    "Chez l’enfant : psoriasis en gouttes (petites papules érythématosquameuses du tronc), souvent 2 à 3 semaines après une angine streptococcique ; psoriasis des langes du nourrisson (nappe rouge vif bien limitée du siège, atteignant les plis) ; atteinte plus fréquente du visage et des plis ; fausse teigne amiantacée du cuir chevelu. Le traitement est surtout local.",
    CEDEF, saisie=multiple("+Psoriasis en gouttes après une angine", "+Psoriasis des langes du nourrisson", "+Atteinte du visage", "+Fausse teigne amiantacée", "Plaques vésiculeuses des joues du nourrisson", "Prurit féroce nocturne familial")))
C(Carte("psor-associations", "117-08", "complications", "Pathologies associées au psoriasis", "multi", 1,
    "Quelles pathologies sont associées au psoriasis ?",
    ["Syndrome métabolique, maladie cardiovasculaire, rhumatisme, MICI, dépression, alcool, tabac"],
    ["Maladie systémique inflammatoire", "Risque vasculaire"],
    "Comorbidités",
    "Le psoriasis, surtout sévère, est associé à : rhumatisme psoriasique, syndrome métabolique (obésité, diabète de type 2, dyslipidémie, HTA), stéatose hépatique, maladies cardiovasculaires (risque accru d’infarctus), maladie de Crohn, uvéite, dépression et anxiété, consommation excessive d’alcool et tabagisme. Leur dépistage fait partie de la prise en charge.",
    CEDEF, saisie=multiple("+Syndrome métabolique", "+Maladie cardiovasculaire", "+Maladie de Crohn", "+Dépression", "+Consommation excessive d’alcool", "Maladie cœliaque")))
C(Carte("psor-traitement", "117-09", "medicaments", "Principes du traitement", "order", 2,
    "Classe l’escalade thérapeutique d’un psoriasis en plaques.",
    ["Traitement local, photothérapie, traitement systémique classique, biothérapie"],
    ["Dermocorticoïde et calcipotriol", "Méthotrexate"],
    "Principes",
    "Le traitement est suspensif. Formes limitées : traitement local (dermocorticoïdes, souvent associés au calcipotriol, analogue de la vitamine D ; kératolytiques). Formes étendues ou résistantes : photothérapie (UVB à spectre étroit, PUVA), puis traitements systémiques classiques (méthotrexate en première intention, ciclosporine en cure courte, acitrétine qui impose une contraception jusqu’à 3 ans après l’arrêt, aprémilast), puis biothérapies (anti-TNF, anti-IL-12/23, anti-IL-17, anti-IL-23). Les corticoïdes généraux sont contre-indiqués (rebond, forme pustuleuse). On prend aussi en charge les comorbidités.",
    SFD, saisie=ordre("Dermocorticoïde associé au calcipotriol", "Photothérapie UVB", "Méthotrexate", "Biothérapie anti-IL-17 ou anti-IL-23")))
C(Carte("psor-ci", "117-09", "medicaments", "Pièges thérapeutiques", "truefalse", 2,
    "Traitement du psoriasis : vrai ou faux ?",
    ["Pas de corticoïdes généraux ; acitrétine tératogène"],
    ["Rebond", "Contraception"],
    "Pièges",
    "Les corticoïdes par voie générale sont contre-indiqués dans le psoriasis : leur arrêt provoque un rebond, voire un psoriasis pustuleux généralisé. L’acitrétine est tératogène : contraception efficace pendant et 3 ans après l’arrêt chez la femme en âge de procréer. Le méthotrexate est hépatotoxique et tératogène, associé à l’acide folique. Le lithium et les bêtabloquants peuvent aggraver le psoriasis.",
    SFD, saisie=vrai_faux("V Les corticoïdes généraux sont contre-indiqués | Les corticoïdes généraux sont un traitement de fond", "V L’acitrétine impose une contraception prolongée après l’arrêt | L’acitrétine ne demande pas de contraception après l’arrêt", "V Le méthotrexate est associé à l’acide folique | Le méthotrexate se prescrit sans acide folique", "F Le lithium améliore le psoriasis | Le lithium peut aggraver le psoriasis", "F Les biothérapies sont le traitement de première intention d’un psoriasis limité | Un psoriasis limité se traite d’abord localement")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "psor-plaques": "psoriasis-plaques",
    "psor-frequence": "edn-117-01-v58",
    "psor-physio": "edn-117-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("psor-v-plaque", "117-03", "signes", "Diagnostic du psoriasis en plaques", "single", 5,
    "Plaques rouges bien limitées couvertes de squames épaisses aux coudes et genoux : diagnostic ?",
    ["Psoriasis en plaques"],
    ["Convexités", "Symétrie", "Grattage"],
    "Signe de la tache de bougie",
    "Psoriasis en plaques classique : plaques érythématosquameuses bien limitées, squames épaisses blanchâtres, symétriques, sur les zones bastion (coudes, genoux, région lombosacrée, cuir chevelu), atteinte unguéale fréquente. Diagnostic clinique ; biopsie seulement si doute.",
    CEDEF, saisie=unique("+Psoriasis en plaques", "Eczéma de contact chronique", "Dermatite séborrhéique", "Pityriasis rosé de Gibert")))
C(Carte("psor-v-assoc", "117-08", "complications", "Pathologies associées au psoriasis", "truefalse", 5,
    "Comorbidités du psoriasis : vrai ou faux ?",
    ["Syndrome métabolique, rhumatisme, MICI, dépression"],
    ["Inflammation", "Cœur", "Humeur"],
    "Terrain",
    "Le psoriasis, surtout sévère, est associé au syndrome métabolique (obésité, diabète, dyslipidémie, HTA), à un sur-risque cardiovasculaire, au rhumatisme psoriasique (≈ 20-30 %), aux MICI, à la dépression, à l’alcoolisme et au tabagisme. Les dépister et les prendre en charge.",
    CEDEF, saisie=vrai_faux("V Le psoriasis sévère augmente le risque cardiovasculaire | Le psoriasis sévère diminue le risque cardiovasculaire",
                            "V Le rhumatisme psoriasique touche environ un quart des patients | Le rhumatisme psoriasique touche moins de 1 % des patients",
                            "V Les MICI sont plus fréquentes en cas de psoriasis | Les MICI sont moins fréquentes en cas de psoriasis")))
C(Carte("psor-w-diag1", "117-03", "signes", "Psoriasis en plaques", "single", 6,
    "Psoriasis en plaques : localisations typiques ?",
    ["Coudes, genoux, cuir chevelu"],
    ["Convexités", "Symétrie", "Lombes"],
    "Topographie",
    "Psoriasis en plaques : plaques érythématosquameuses bien limitées, squames épaisses, symétriques, sur les zones de frottement (coudes, genoux, région lombosacrée), cuir chevelu, ongles ; phénomène de Koebner. Diagnostic clinique.",
    CEDEF, saisie=unique("+Coudes, genoux, cuir chevelu", "Plis de flexion des coudes", "Visage isolé", "Paumes et plantes sans autre atteinte")))
C(Carte("psor-w-diag2", "117-03", "signes", "Psoriasis en plaques", "single", 6,
    "Psoriasis : apparition de lésions sur une zone de traumatisme cutané ?",
    ["Phénomène de Koebner"],
    ["Cicatrice", "Grattage", "Isomorphisme"],
    "Signe clinique",
    "Phénomène de Koebner : apparition de lésions psoriasiques sur un site de traumatisme cutané (cicatrice, grattage, frottement). Facteurs déclenchants : infections (streptocoque), médicaments (lithium, bêtabloquants), stress, alcool, tabac.",
    CEDEF, saisie=unique("+Phénomène de Koebner", "Signe de Nikolsky", "Signe de Darier", "Dermographisme urticarien après grattage")))
C(Carte("psor-w-asso", "117-08", "maladies", "Pathologies associées", "single", 6,
    "Psoriasis sévère : comorbidité à dépister ?",
    ["Syndrome métabolique"],
    ["Cardiovasculaire", "Obésité", "Inflammation"],
    "Comorbidité",
    "Pathologies associées au psoriasis : rhumatisme psoriasique, syndrome métabolique et risque cardiovasculaire, stéatose hépatique, MICI, dépression, consommation d’alcool et de tabac.",
    SFD, saisie=unique("+Syndrome métabolique", "Hypothyroïdie", "Anémie de Biermer", "Ostéoporose post-ménopausique précoce")))
C(Carte("psor-w-grav", "117-04", "maladies", "Formes graves", "single", 6,
    "Psoriasis avec érythème de plus de 90 % de la surface corporelle : forme ?",
    ["Érythrodermie psoriasique"],
    ["Diffus", "Thermorégulation", "Hospitalisation"],
    "Forme grave",
    "Trois formes graves : érythrodermie psoriasique (> 90 % de la surface, risques hydroélectrolytiques, infectieux, thermiques), psoriasis pustuleux généralisé (fièvre, pustules amicrobiennes), rhumatisme psoriasique sévère.",
    CEDEF, saisie=unique("+Érythrodermie psoriasique", "Psoriasis en gouttes", "Psoriasis inversé", "Psoriasis du cuir chevelu")))
C(Carte("psor-w-diff", "117-05", "maladies", "Diagnostics différentiels", "single", 6,
    "Plaques squameuses du cuir chevelu débordant peu, ailes du nez squameuses : diagnostic ?",
    ["Dermatite séborrhéique"],
    ["Visage", "Squames grasses", "Sillons nasogéniens"],
    "Différentiel",
    "Diagnostics différentiels : dermatite séborrhéique (visage, squames grasses), eczéma (prurit, vésicules, limites floues), lichen plan, pityriasis rosé de Gibert, mycoses (examen mycologique), lupus, toxidermie, mycosis fongoïde.",
    CEDEF, saisie=unique("+Dermatite séborrhéique", "Psoriasis en plaques", "Lichen plan", "Pityriasis versicolor du tronc")))
C(Carte("psor-w-rhum", "117-06", "signes", "Rhumatisme psoriasique", "single", 6,
    "Rhumatisme psoriasique : atteinte articulaire évocatrice ?",
    ["Interphalangiennes distales"],
    ["Ongles", "Mains", "Distal"],
    "Topographie",
    "Rhumatisme psoriasique : atteinte des interphalangiennes distales (souvent avec onychopathie), oligoarthrite asymétrique, dactylite, enthésites, atteinte axiale ; facteur rhumatoïde négatif ; critères CASPAR.",
    COFER, saisie=unique("+Interphalangiennes distales", "Métacarpophalangiennes symétriques", "Épaules", "Hanches")))
C(Carte("psor-w-enf", "117-07", "signes", "Psoriasis de l’enfant", "single", 6,
    "Psoriasis du nourrisson : localisation typique ?",
    ["Siège"],
    ["Couches", "Napkin", "Plis"],
    "Particularité pédiatrique",
    "Psoriasis de l’enfant : nourrisson (psoriasis du siège, des langes), enfant (psoriasis en gouttes après infection streptococcique, atteinte du visage et du cuir chevelu plus fréquente). Retentissement psychologique important.",
    CEDEF, saisie=unique("+Siège", "Paumes", "Ongles", "Plantes")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("psor-y-dg1", "117-03", "signes", "Diagnostic clinique", "truefalse", 4,
    "Diagnostic du psoriasis en plaques : vrai ou faux ?",
    ["Vrai"],
    ["Histologie", "Démangeaison", "Doigts"],
    "Diagnostic",
    "Le diagnostic est clinique ; la biopsie n’est faite qu’en cas de doute. Le prurit est possible. L’atteinte unguéale (dépressions ponctuées, onycholyse) est fréquente.",
    SFD, saisie=vrai_faux("V Le diagnostic est clinique | Le diagnostic exige une biopsie",
                          "V Le prurit est possible | Le prurit oriente contre le psoriasis",
                          "V L’atteinte des ongles est fréquente | L’atteinte des ongles est exceptionnelle")))
C(Carte("psor-y-dg2", "117-03", "signes", "Cuir chevelu", "single", 5,
    "Psoriasis du cuir chevelu : aspect typique ?",
    ["Casque engainant les cheveux"],
    ["Squames", "Lisière", "Alopécie absente"],
    "Localisation",
    "Au cuir chevelu, le psoriasis forme des plaques squameuses, parfois un casque engainant les cheveux, débordant sur la lisière, sans alopécie.",
    CEDEF, saisie=unique("+Casque engainant les cheveux", "Plaques alopéciques cicatricielles", "Vésicules groupées en bouquet", "Pustules folliculaires isolées")))
C(Carte("psor-y-dg3", "117-03", "signes", "Zones bastions", "multi", 4,
    "Psoriasis en plaques : zones bastions ?",
    ["Coudes", "Genoux", "Région lombosacrée"],
    ["Extension", "Dos", "Frottement"],
    "Topographie",
    "Le psoriasis en plaques siège sur les zones bastions : faces d’extension des coudes et des genoux, région lombosacrée, cuir chevelu, ongles ; plaques érythématosquameuses bien limitées, symétriques.",
    CEDEF, saisie=multiple("+Coudes", "+Genoux", "+Région lombosacrée", "Paupières", "Paumes en premier")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("psor-h-rhu1", "117-06", "signes", "Rhumatisme psoriasique : fréquence", "truefalse", 5,
    "Rhumatisme psoriasique : vrai ou faux ?",
    ["Concerne 20 à 30 % des patients"],
    ["IPD", "Séronégatif"],
    "Formes",
    "Le rhumatisme psoriasique touche 20 à 30 % des patients : atteinte des interphalangiennes distales, oligoarthrite asymétrique, polyarthrite proche de la PR mais séronégative, forme axiale, dactylite, enthésite, rhumatisme mutilant. Peut précéder la dermatose.",
    COFER, saisie=vrai_faux("V Il peut précéder les lésions cutanées | Il succède aux lésions cutanées par définition",
                          "V Le facteur rhumatoïde est habituellement négatif | Le facteur rhumatoïde est habituellement positif",
                          "F L’atteinte est classiquement symétrique des MCP | L’atteinte est volontiers asymétrique")))
C(Carte("psor-h-enf1", "117-07", "maladies", "Psoriasis en gouttes", "single", 5,
    "Enfant, éruption de petites papules squameuses du tronc 2 semaines après une angine : diagnostic ?",
    ["Psoriasis en gouttes"],
    ["Streptocoque", "Squames"],
    "Enfant",
    "Particularités de l’enfant : psoriasis en gouttes 2 à 3 semaines après une angine streptococcique, psoriasis des langes du nourrisson (nappe rouge vif bien limitée du siège), atteinte du visage et du cuir chevelu plus fréquente.",
    CEDEF, saisie=unique("+Psoriasis en gouttes", "Pityriasis rosé de Gibert", "Varicelle", "Scarlatine")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("psor-g-gr1", "117-04", "maladies", "Psoriasis pustuleux : déclenchant", "single", 6,
    "Pustules amicrobiennes généralisées, fièvre, après arrêt d’une corticothérapie générale : forme ?",
    ["Psoriasis pustuleux de von Zumbusch"],
    ["Sevrage", "Stérile"],
    "Forme grave",
    "Trois formes graves de psoriasis : érythrodermie (> 90 % de la surface), psoriasis pustuleux généralisé (pustules amicrobiennes, fièvre, parfois déclenché par l’arrêt d’une corticothérapie générale), rhumatisme psoriasique sévère.",
    CEDEF, saisie=unique("+Psoriasis pustuleux de von Zumbusch", "Impétigo bulleux staphylococcique", "Varicelle de l’adulte immunodéprimé", "Dermatite herpétiforme")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("psor-e-seb1", "117-05", "maladies", "Sébopsoriasis", "single", 5,
    "Lésions intermédiaires entre psoriasis et dermatite séborrhéique : terme ?",
    ["Sébopsoriasis"],
    ["Frontière", "Visage", "Squames"],
    "Terme",
    "Diagnostics différentiels du psoriasis : dermatite séborrhéique (formes frontières appelées sébopsoriasis), eczéma, pityriasis rosé de Gibert, mycose, lymphome cutané.",
    SFD, saisie=unique("+Sébopsoriasis", "Parapsoriasis", "Pityriasis versicolor", "Lichen plan")))
C(Carte("psor-e-cc1", "117-05", "maladies", "Cuir chevelu squameux", "single", 5,
    "Plaques squameuses épaisses du cuir chevelu dépassant la lisière frontale : diagnostic ?",
    ["Psoriasis"],
    ["Bien limitées", "Lisière", "Couronne"],
    "Diagnostic",
    "Au cuir chevelu, le psoriasis forme des plaques épaisses bien limitées, débordant sur la lisière (couronne séborrhéique) ; la dermatite séborrhéique donne des squames fines et grasses peu infiltrées.",
    SFD, saisie=unique("+Psoriasis", "Teigne", "Pelade", "Lupus discoïde")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("psor-d-com1", "117-08", "complications", "Comorbidités du psoriasis", "multi", 4,
    "Psoriasis : comorbidités à dépister ?",
    ["Syndrome métabolique, coronaropathie, stéatose"],
    ["Inflammation systémique", "Cardiovasculaire"],
    "Dépistage",
    "Psoriasis : pathologies associées : rhumatisme psoriasique (≈ 20-30 %), syndrome métabolique (obésité, diabète de type 2, dyslipidémie, HTA), risque accru d’infarctus, stéatose hépatique, MICI, dépression, alcool, tabac. Leur dépistage fait partie de la prise en charge.",
    SFD, saisie=multiple("+Diabète de type 2", "+Stéatose hépatique", "+Infarctus du myocarde", "Ostéogenèse imparfaite", "Mucoviscidose")))
C(Carte("psor-d-com2", "117-08", "complications", "Rhumatisme psoriasique", "single", 5,
    "Psoriasis cutané : fréquence du rhumatisme associé ?",
    ["20 à 30 %"],
    ["Articulaire", "Proportion"],
    "Fréquence",
    "Le rhumatisme psoriasique touche environ 20 à 30 % des patients psoriasiques.",
    SFD, saisie=unique("+20 à 30 %", "Moins de 2 %", "60 à 70 %", "Plus de 90 %")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("psor-r-phy1", "117-02", "mecanismes", "Physiopathologie du psoriasis", "truefalse", 4,
    "Psoriasis, physiopathologie : vrai ou faux ?",
    ["Évaluer"],
    ["Kératinocytes", "Th17"],
    "Mécanismes",
    "Dermatose inflammatoire chronique à médiation immunitaire : activation des cellules dendritiques, axe IL-23/Th17, hyperprolifération et trouble de la différenciation des kératinocytes (renouvellement épidermique en 3 à 4 jours au lieu de 28) ; terrain génétique (HLA-C*06:02) ; facteurs déclenchants : angine streptococcique pour le psoriasis en gouttes, médicaments, stress.",
    CEDEF, saisie=vrai_faux("V Renouvellement épidermique en 3 à 4 jours | Renouvellement épidermique en 60 jours", "V Axe IL-23/Th17 | Axe IgE/mastocytes", "V Psoriasis en gouttes après angine | Psoriasis en gouttes après piqûre d’insecte")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("psor-o-epi1", "117-01", "sante-publique", "Épidémiologie du psoriasis", "truefalse", 3,
    "Psoriasis : vrai ou faux ?",
    ["Évaluer"],
    ["Prévalence", "Familial"],
    "Épidémiologie",
    "Psoriasis : ≈ 2 à 3 % de la population française, sans prédominance de sexe ; deux pics de début (adulte jeune, puis vers 50-60 ans) ; début dans l’enfance dans ≈ un tiers des cas ; ≈ un tiers des patients ont des antécédents familiaux.",
    CEDEF, saisie=vrai_faux("V Sans prédominance de sexe | Nette prédominance féminine", "V Deux pics d’âge de début | Pic unique après 80 ans", "V Antécédents familiaux chez un tiers | Antécédents familiaux exceptionnels")))
C(Carte("psor-o-epi2", "117-01", "seuils", "Prévalence du psoriasis", "unique", 3,
    "Prévalence du psoriasis en France ?",
    ["≈ 2 à 3 %"],
    ["Population", "Chronique"],
    "Prévalence",
    "Le psoriasis touche ≈ 2 à 3 % de la population française ; rhumatisme psoriasique chez ≈ 20 % des patients.",
    SFD, saisie=unique("+≈ 2 à 3 %", "≈ 0,02 %", "≈ 20 %", "≈ 40 %")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("psor-r2-grv1", "117-04", "complications", "Psoriasis : formes graves", "match", 3,
    "Associer chaque forme grave de psoriasis à son risque principal.",
    ["Appariement"],
    ["Peau", "Sévérité"],
    "Formes graves",
    "Trois formes graves : érythrodermie (> 90 % de la surface cutanée, risques hydroélectrolytiques, hypothermie, infection), psoriasis pustuleux généralisé (fièvre, altération de l’état général, hyperleucocytose) et rhumatisme psoriasique (destruction articulaire). Les formes étendues ou altérant la qualité de vie sont aussi considérées comme sévères.",
    CEDEF, saisie=appariement(("Érythrodermie", "Hypothermie et déshydratation"), ("Pustuleux généralisé", "Fièvre et altération générale"), ("Rhumatisme psoriasique", "Destruction articulaire"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("psor-u2-dd1", "117-05", "maladies", "Diagnostics différentiels du psoriasis", "match", 3,
    "Associer chaque diagnostic différentiel du psoriasis à son indice.",
    ["Appariement"],
    ["Plaques", "Squames"],
    "Différentiels",
    "Diagnostics différentiels : dermatite séborrhéique (visage, cuir chevelu ; formes frontières appelées sébopsoriasis), eczéma (limites floues, vésicules, prurit), dermatophytie (bordure active, prélèvement mycologique), lichen plan, lupus subaigu (photodistribution), pityriasis rosé de Gibert (médaillon initial).",
    CEDEF, saisie=appariement(("Eczéma", "Limites floues"), ("Dermatophytie", "Prélèvement mycologique"), ("Pityriasis rosé", "Médaillon initial"), ("Lupus subaigu", "Zones photoexposées"))))
C(Carte("psor-u2-enf1", "117-07", "signes", "Psoriasis de l’enfant", "multiple", 3,
    "Psoriasis de l’enfant : particularités ?",
    ["Nappe rouge vif bien limitée du siège chez le nourrisson", "Psoriasis en gouttes après une angine", "Atteinte des plis", "Traitement surtout local"],
    ["Pédiatrie", "Couches"],
    "Particularités",
    "Particularités de l’enfant : psoriasis des langes (nappe rouge vif bien limitée du siège, atteignant les plis), psoriasis en gouttes (petites papules érythématosquameuses du tronc après une infection streptococcique), atteinte du visage et du cuir chevelu. Retentissement psychologique important. Le traitement est surtout local (dermocorticoïdes, calcipotriol).",
    CEDEF, saisie=multiple("+Nappe rouge vif bien limitée du siège chez le nourrisson", "+Psoriasis en gouttes après une angine", "+Atteinte des plis", "+Traitement surtout local", "Méthotrexate en première intention", "Biothérapie d’emblée")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("psor-a3-koe1", "117-03", "signes", "Psoriasis : biopsie", "unique", 2,
    "Psoriasis en plaques typique : place de la biopsie cutanée ?",
    ["En cas de doute diagnostique"],
    ["Squames", "Plaques"],
    "Diagnostic",
    "Psoriasis en plaques : plaques érythémato-squameuses bien limitées sur les zones bastions (coudes, genoux, lombes, cuir chevelu), phénomène de Koebner, atteinte unguéale ; diagnostic clinique, la biopsie n’est faite qu’en cas de doute.",
    CEDEF, saisie=unique("+En cas de doute diagnostique", "Avant tout traitement local", "Chaque année pour surveiller", "Au diagnostic, avant traitement")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("psor-c3-grav1", "117-04", "complications", "Psoriasis érythrodermique : risques", "multiple", 2,
    "Érythrodermie psoriasique : risques ?",
    ["Troubles hydroélectrolytiques", "Surinfection", "Hypothermie"],
    ["Psoriasis", "Gravité"],
    "Risques",
    "Formes graves du psoriasis : érythrodermie (atteinte de plus de 90 % de la surface cutanée), psoriasis pustuleux généralisé (fièvre, souvent après arrêt d’une corticothérapie générale), rhumatisme psoriasique sévère ; risques hydroélectrolytiques, de surinfection, d’hypothermie, de défaillance cardiaque ; les formes étendues altérant la qualité de vie sont aussi considérées comme sévères.",
    SFD, saisie=multiple("+Troubles hydroélectrolytiques", "+Surinfection", "+Hypothermie", "Cancer cutané immédiat", "Hypertension artérielle")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("psor-e3-enf1", "117-07", "maladies", "Psoriasis de l’enfant", "match", 2,
    "Forme de psoriasis de l’enfant et particularité : appariez.",
    ["Appariement"],
    ["Enfant", "Squames"],
    "Formes",
    "Psoriasis de l’enfant : nourrisson : psoriasis des langes (nappe rouge vif bien limitée du siège) ; enfant : psoriasis en gouttes (petites papules squameuses du tronc 2 à 3 semaines après une angine streptococcique), atteinte fréquente du visage et du cuir chevelu (fausse teigne amiantacée), plaques plus petites et moins squameuses.",
    CEDEF, saisie=appariement(("Nourrisson", "Psoriasis des langes"), ("Après une angine", "Psoriasis en gouttes"), ("Cuir chevelu", "Fausse teigne amiantacée"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("psor-i3-grav1", "117-04", "maladies", "Psoriasis : formes graves", "match", 2,
    "Associer chaque forme grave de psoriasis à sa description",
    ["Appariement"],
    ["Peau", "Squames"],
    "Formes graves",
    "Formes graves de psoriasis : érythrodermie (plus de 90 % de la surface cutanée ; risque infectieux, hypothermie, défaillance cardiaque) ; psoriasis pustuleux généralisé (pustules amicrobiennes sur fond érythémateux, fièvre, hyperleucocytose, parfois après arrêt de corticoïdes généraux) ; rhumatisme psoriasique sévère ; les formes étendues altérant la qualité de vie sont aussi sévères.",
    CEDEF, saisie=appariement(("Érythrodermie psoriasique", "Plus de 90 % de la surface cutanée"), ("Psoriasis pustuleux généralisé", "Pustules amicrobiennes fébriles"), ("Rhumatisme psoriasique", "Atteinte articulaire destructrice"))))
C(Carte("psor-i3-enf1", "117-07", "maladies", "Psoriasis de l’enfant", "multiple", 2,
    "Plaques squameuses chez un enfant : ce qui diffère de l’adulte ?",
    ["Atteinte du visage plus fréquente", "Nappe rouge vif du siège", "Gouttes après angine streptococcique"],
    ["Enfant", "Squames"],
    "Enfant",
    "Particularités de l’enfant : plaques plus petites, atteinte plus fréquente du visage, psoriasis des langes (nappe rouge vif bien limitée du siège), psoriasis en gouttes (petites papules érythématosquameuses du tronc 2 à 3 semaines après une angine streptococcique) ; retentissement psychologique important ; traitement : dermocorticoïdes.",
    CEDEF, saisie=multiple("+Atteinte du visage plus fréquente", "+Nappe rouge vif du siège", "+Gouttes après angine streptococcique", "Pustulose palmo-plantaire de règle", "Atteinte unguéale constante")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("psor-n3-enf1", "117-07", "signes", "Psoriasis de l’enfant", "truefalse", 2,
    "Psoriasis de l’enfant : particularités, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Squames"],
    "Pédiatrie",
    "Particularités de l’enfant : plaques plus petites et moins squameuses, atteinte du visage et des plis plus fréquente, psoriasis des langes chez le nourrisson, psoriasis en gouttes (petites papules érythématosquameuses du tronc 2 à 3 semaines après une angine streptococcique) ; retentissement psychologique important ; traitement surtout local (dermocorticoïdes, analogues de la vitamine D).",
    CEDEF, saisie=vrai_faux("V Forme en gouttes après une angine | Forme en gouttes après une varicelle", "V Atteinte des plis fréquente | Atteinte des plis exceptionnelle", "F Traitement surtout systémique | Traitement surtout local")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("psor-t3-cmb1", "117-08", "maladies", "Psoriasis : comorbidités métaboliques", "multiple", 2,
    "Psoriasis : comorbidités cardiométaboliques associées ?",
    ["Dyslipidémie", "Diabète de type 2", "Obésité"],
    ["Peau", "Métabolisme"],
    "Comorbidités",
    "Pathologies associées au psoriasis : rhumatisme psoriasique, maladie de Crohn, syndrome métabolique (obésité, diabète de type 2, dyslipidémie, HTA), risque cardiovasculaire, stéatose, dépression, consommation d’alcool et de tabac ; leur dépistage fait partie de la prise en charge.",
    SFD, saisie=multiple("+Dyslipidémie", "+Diabète de type 2", "+Obésité", "Ostéoporose", "Hypothyroïdie")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("psor-ov1-cc", "117-09", "medicaments", "Psoriasis : galénique adaptée", "unique", 3,
    "Psoriasis : localisation traitée par shampoing ou lotion de dermocorticoïde ?",
    ["Psoriasis du cuir chevelu"],
    ["Zone pileuse", "Kératolytique"],
    "Galénique",
    "Psoriasis du cuir chevelu : plaques épaisses débordant sur la lisière, sans alopécie ; traitement local adapté à la zone pileuse : shampoings kératolytiques, dermocorticoïdes en lotion, gel ou shampoing (clobétasol), association calcipotriol-bétaméthasone en gel ; les plis justifient des dermocorticoïdes moins puissants ; les ongles et les paumes répondent mal aux traitements locaux.",
    CEDEF, saisie=unique("+Psoriasis du cuir chevelu", "Psoriasis palmoplantaire", "Psoriasis des plis", "Psoriasis unguéal")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-117-01", "117-03", "signes", "Psoriasis", "unique", 5,
    "Grattage d’une plaque de psoriasis : aspect obtenu après les squames ?",
    ["Rosée sanglante"],
    ["Signe d’Auspitz", "Tache de bougie"],
    "Sémiologie",
    "Curetage : signe de la tache de bougie, pellicule décollable, puis rosée sanglante.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Rosée sanglante", "Sérosités claires", "Bulle", "Purpura")))
C(Carte("v70-117-02", "117-03", "signes", "Psoriasis", "unique", 4,
    "Psoriasis en gouttes : quel facteur déclenchant chez l’enfant ?",
    ["Angine à streptocoque"],
    ["Petites papules du tronc", "2 semaines après"],
    "Risque",
    "Le psoriasis en gouttes suit souvent une infection streptococcique ORL ou périanale.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Angine à streptocoque", "Varicelle", "Otite virale", "Gastro-entérite")))
C(Carte("v70-117-03", "117-06", "imagerie", "Rhumatisme psoriasique", "unique", 5,
    "Radiographie des doigts : érosion et construction osseuse. Quel rhumatisme ?",
    ["Psoriasique"],
    ["IPD", "Pencil in cup"],
    "Imagerie",
    "Association d’érosions et de proliférations périostées, pouvant aller à l’aspect en « pencil in cup ».",
    ("COFER · Rhumatisme psoriasique ; critères CASPAR 2006", "https://www.rhumatologie.asso.fr"), saisie=unique("+Psoriasique", "Rhumatoïde", "Lupique", "Microcristallin")))
C(Carte("v70-117-04", "117-08", "etiologies", "Psoriasis", "unique", 5,
    "Psoriasis : quel cardiovasculaire courant peut l’aggraver ?",
    ["Bêtabloquant"],
    ["Lithium et antipaludéens aussi", "Interrogatoire"],
    "Étiologie",
    "Bêtabloquants, lithium, antipaludéens de synthèse, IEC, interféron et arrêt des corticoïdes peuvent aggraver un psoriasis.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+Bêtabloquant", "Dérivé nitré", "Aspirine", "Clopidogrel")))
C(Carte("v70-117-05", "117-09", "medicaments", "Psoriasis", "unique", 4,
    "Psoriasis en plaques limité : traitement local de première intention ?",
    ["Dermocorticoïde et vitamine D"],
    ["Association fixe", "Moins de 10 % de surface"],
    "Repère",
    "Dermocorticoïde fort associé à un analogue de la vitamine D, en cure courte puis entretien.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+Dermocorticoïde et vitamine D", "Rétinoïde seul", "Antifongique", "Corticoïde oral")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-117-06", "117-02", "mecanismes", "Psoriasis", "unique", 7,
    "Psoriasis précoce et familial : quel allèle HLA y est lié ?",
    ["HLA-Cw6"],
    ["Début avant 40 ans", "Forme en gouttes"],
    "Mécanisme",
    "Le HLA-B27 est lié à la forme axiale du rhumatisme psoriasique.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+HLA-Cw6", "HLA-B51", "HLA-DR4", "HLA-B5801")))
C(Carte("v70-117-07", "117-06", "scores", "Rhumatisme psoriasique", "unique", 6,
    "Critères de classification du rhumatisme psoriasique : quel nom ?",
    ["CASPAR"],
    ["Atteinte articulaire requise", "Ongles et dactylite"],
    "Évaluation",
    "Psoriasis, ongles, dactylite, facteur rhumatoïde absent, ossification juxta-articulaire.",
    ("COFER · Rhumatisme psoriasique ; critères CASPAR 2006", "https://www.rhumatologie.asso.fr"), saisie=unique("+CASPAR", "ACR-EULAR", "Jones", "Duke")))
C(Carte("v70-117-08", "117-08", "maladies", "Psoriasis", "unique", 5,
    "Psoriasis et diarrhée chronique glaireuse : quelle maladie associée évoquer ?",
    ["Maladie de Crohn"],
    ["Terrain génétique commun", "Anti-IL-17 déconseillés"],
    "Diagnostic",
    "Les anti-IL-17 peuvent aggraver une MICI.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+Maladie de Crohn", "Maladie cœliaque", "Côlon irritable", "Maladie de Whipple")))
C(Carte("v70-117-09", "117-09", "complications", "Psoriasis", "unique", 5,
    "PUVAthérapie au long cours : quel risque limite le nombre de séances ?",
    ["Carcinomes cutanés"],
    ["Dose cumulée", "150 à 200 séances"],
    "Complication",
    "Le nombre total de séances est plafonné et la peau surveillée à vie.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+Carcinomes cutanés", "Vitiligo", "Insuffisance rénale", "Ostéoporose")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-117-10", "117-03", "mecanismes", "Psoriasis", "unique", 6,
    "Psoriasis : quelle cytokine est la cible des biothérapies actuelles ?",
    ["IL-17"],
    ["Voie IL-23", "Lymphocytes Th17"],
    "Biologie",
    "Les anti-TNF sont une autre option.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+IL-17", "IL-2", "IL-5", "Érythropoïétine")))
C(Carte("v70-117-11", "117-03", "imagerie", "Psoriasis", "unique", 7,
    "Biopsie d’un psoriasis : quel aspect de la couche cornée ?",
    ["Parakératose"],
    ["Noyaux persistants", "Acanthose"],
    "Imagerie",
    "Des amas de polynucléaires forment les microabcès de Munro.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Parakératose", "Atrophie", "Acantholyse", "Absence de cornée")))
C(Carte("v70-117-12", "117-08", "complications", "Psoriasis", "unique", 7,
    "Psoriasis étendu : quel virus dépister avant biothérapie ?",
    ["VIH"],
    ["Peut révéler un psoriasis grave", "Hépatites B et C aussi"],
    "Microbiologie",
    "Le dépistage de la tuberculose latente est également obligatoire.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+VIH", "Parvovirus", "Rotavirus", "Oreillons")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-117-13", "117-03", "signes", "Psoriasis", "unique", 7,
    "Psoriasis : quelle atteinte des ongles rappelle un dé à coudre ?",
    ["Dépressions ponctuées"],
    ["Ongles des mains", "Risque de rhumatisme"],
    "Sémiologie",
    "Tache saumonée et onycholyse s’y ajoutent.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Dépressions ponctuées", "Onychogryphose", "Hippocratisme", "Ligne de Beau")))
C(Carte("v70-117-14", "117-09", "medicaments", "Psoriasis", "unique", 7,
    "Méthotrexate dans le psoriasis : que prendre le lendemain ?",
    ["Acide folique"],
    ["Moins de cytopénies", "Une prise par semaine"],
    "Traitement",
    "NFS, transaminases et créatinine à surveiller.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+Acide folique", "Vitamine D", "Potassium", "Fer")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-117-15", "117-04", "complications", "Psoriasis", "unique", 7,
    "Érythrodermie : quel trouble de la température ?",
    ["Hypothermie ou fièvre"],
    ["Thermorégulation perdue", "Hospitalisation"],
    "Complication",
    "Pertes hydriques et protéiques.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Hypothermie ou fièvre", "Température toujours normale", "Fièvre à jour fixe", "Hyperthermie maligne")))
C(Carte("v70-117-16", "117-05", "signes", "Psoriasis", "unique", 7,
    "Plaque des plis, rouge vif, sans squames : quel psoriasis ?",
    ["Inversé"],
    ["Bords nets", "Pli interfessier, aisselles"],
    "Sémiologie",
    "À distinguer d’une candidose.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Inversé", "En gouttes", "Pustuleux", "Érythrodermique")))
C(Carte("v70-117-17", "117-05", "biologie", "Psoriasis", "unique", 7,
    "Plaque annulaire squameuse à bord actif : quel prélèvement ?",
    ["Mycologique"],
    ["Dermatophytie", "Avant tout corticoïde"],
    "Exploration",
    "Examen direct et culture.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Mycologique", "Biopsie d’emblée", "Sérologie", "Prick-test")))
C(Carte("v70-117-18", "117-05", "signes", "Psoriasis", "unique", 7,
    "Pityriasis rosé : quelle première lésion précède l’éruption ?",
    ["Médaillon initial"],
    ["Lésion unique, plus grande", "Disposition en sapin"],
    "Sémiologie",
    "Disparaît en 6 à 8 semaines.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Médaillon initial", "Chancre", "Plaque de lichen", "Bulle")))
C(Carte("v70-117-19", "117-06", "signes", "Rhumatisme psoriasique", "unique", 7,
    "Rhumatisme psoriasique : quel aspect d’un orteil entier gonflé ?",
    ["Dactylite"],
    ["Doigt en saucisse", "Ténosynovite et arthrite"],
    "Sémiologie",
    "Enthésite associée.",
    ("COFER · Rhumatisme psoriasique ; critères CASPAR 2006", "https://www.rhumatologie.asso.fr"), saisie=unique("+Dactylite", "Tophus", "Hygroma", "Hallux rigidus")))
C(Carte("v70-117-20", "117-06", "sante-publique", "Rhumatisme psoriasique", "unique", 7,
    "Rhumatisme psoriasique : quel questionnaire dépistage chez le dermatologue ?",
    ["PEST"],
    ["Cinq questions", "Avis rhumatologique si ≥ 3"],
    "Évaluation",
    "À remplir chaque année.",
    ("COFER · Rhumatisme psoriasique ; critères CASPAR 2006", "https://www.rhumatologie.asso.fr"), saisie=unique("+PEST", "MMSE", "DLQI", "Fagerström")))
C(Carte("v70-117-21", "117-08", "complications", "Psoriasis", "unique", 7,
    "Psoriasis : quel trouble psychique dépister ?",
    ["Dépression"],
    ["Qualité de vie altérée", "Idées suicidaires"],
    "Complication",
    "Échelle DLQI.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+Dépression", "Schizophrénie", "Démence", "Anorexie mentale")))
C(Carte("v70-117-22", "117-08", "complications", "Psoriasis", "unique", 7,
    "Psoriasis : quelle maladie du foie associée ?",
    ["Stéatose métabolique"],
    ["Obésité, diabète", "Prudence avec le méthotrexate"],
    "Complication",
    "Doser les transaminases.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+Stéatose métabolique", "Hémochromatose", "Kyste hydatique", "Cholangite")))
C(Carte("v70-117-23", "117-09", "medicaments", "Psoriasis", "unique", 7,
    "Acitrétine : combien de temps poursuivre la contraception après l’arrêt ?",
    ["3 ans"],
    ["Tératogène", "Stockage en étrétinate"],
    "Délai",
    "Isotrétinoïne : un mois.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+3 ans", "1 mois", "6 mois", "10 ans")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-117-24", "117-01", "sante-publique", "Psoriasis", "unique", 7,
    "Quel risque pour l’enfant si les deux parents ont un psoriasis ?",
    ["≈ 40 à 50 %"],
    ["Un parent : ≈ 10 à 15 %", "Polygénique"],
    "Santé publique",
    "HLA-Cw6.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+≈ 40 à 50 %", "≈ 1 %", "≈ 100 %", "≈ 5 %")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-117-25", "117-03", "signes", "Psoriasis", "unique", 7,
    "Psoriasis des plis : quel aspect particulier ?",
    ["Rouge vernissé sans squames"],
    ["Pli interfessier", "Fissure au fond"],
    "Sémiologie",
    "À distinguer d’un intertrigo à Candida.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Rouge vernissé sans squames", "Croûtes jaunes", "Nodules sous-cutanés", "Plaques noires")))
C(Carte("v71-117-01", "117-08", "sante-publique", "La peau puis les doigts", "unique", 1,
    "Psoriasique interrogé sur ses articulations : quelle probabilité d’un rhumatisme ?",
    ["20 à 30 %"],
    ["Ongles atteints", "Souvent dix ans après la peau"],
    "Fréquence",
    "L’atteinte des ongles et du cuir chevelu augmente ce risque.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+20 à 30 %", "1 à 2 %", "4 à 5 %", "70 à 80 %")))
C(Carte("v71-117-02", "117-08", "medicaments", "Un cachet pour le cœur", "unique", 1,
    "Poussée de psoriasis après un infarctus : quelle classe prescrite suspecter ?",
    ["Bêtabloquant"],
    ["Comme le lithium", "Propranolol"],
    "Classe",
    "Le lithium et les antipaludéens ont le même effet.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+Bêtabloquant", "Statine", "Antiagrégant", "Inhibiteur calcique")))
C(Carte("v71-117-03", "117-08", "complications", "Au-delà des plaques", "unique", 1,
    "Retentissement psychique du psoriasis : quelle maladie rechercher ?",
    ["Dépression"],
    ["Idées suicidaires", "Isolement social"],
    "Maladie",
    "Le DLQI mesure le retentissement sur la vie quotidienne.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+Dépression", "Schizophrénie", "Trouble bipolaire", "Démence")))
C(Carte("v71-117-04", "117-06", "maladies", "Pointe dans un encrier", "unique", 1,
    "Aspect « pencil in cup » d’une phalange : quel rhumatisme ?",
    ["Psoriasique"],
    ["Ongles atteints", "Interphalangienne distale"],
    "Type",
    "Destruction et reconstruction osseuses coexistent.",
    ("COFER · Rhumatisme psoriasique ; critères CASPAR 2006", "https://www.rhumatologie.asso.fr"), saisie=unique("+Psoriasique", "Polyarthrite rhumatoïde", "Goutteux", "Lupique")))
C(Carte("v71-117-05", "117-06", "scores", "Trois points suffisent", "unique", 2,
    "Atteinte unguéale, dactylite, facteur rhumatoïde absent : quels critères additionnent ces points ?",
    ["CASPAR"],
    ["Score d’au moins 3", "Antécédent familial compté"],
    "Critères",
    "Trois points suffisent devant une atteinte inflammatoire.",
    ("COFER · Rhumatisme psoriasique ; critères CASPAR 2006", "https://www.rhumatologie.asso.fr"), saisie=unique("+CASPAR", "ASAS", "ACR-EULAR 2010", "Amsel")))
C(Carte("v71-117-06", "117-06", "scores", "Cinq questions au cabinet", "unique", 3,
    "Repérage d’un rhumatisme chez un porteur de plaques : quel auto-questionnaire ?",
    ["PEST"],
    ["Cinq questions", "Avis rhumatologique à partir de 3"],
    "Outil",
    "À partir de trois réponses positives, on adresse au rhumatologue.",
    ("COFER · Rhumatisme psoriasique ; critères CASPAR 2006", "https://www.rhumatologie.asso.fr"), saisie=unique("+PEST", "DLQI", "PASI", "EVA")))
C(Carte("v71-117-07", "117-03", "signes", "Coudes, genoux, sacrum", "unique", 1,
    "Lésions érythématosquameuses symétriques des zones d’extension : quelle maladie ?",
    ["Psoriasis en plaques"],
    ["Bords nets, squames blanches", "Cuir chevelu et ombilic"],
    "Maladie",
    "Cuir chevelu et ombilic sont aussi à examiner.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Psoriasis en plaques", "Eczéma atopique", "Lichen plan", "Pityriasis rosé")))
C(Carte("v71-117-08", "117-03", "signes", "Sur la cicatrice", "unique", 1,
    "Lésions nouvelles alignées sur une griffure récente : quel nom propre ?",
    ["Phénomène de Koebner"],
    ["Lichen, vitiligo aussi", "Traumatisme cutané récent"],
    "Phénomène",
    "Il existe aussi dans le lichen et le vitiligo.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Phénomène de Koebner", "Signe de Nikolsky", "Signe de Darier", "Phénomène de Raynaud")))
C(Carte("v71-117-09", "117-03", "signes", "Un bonnet de squames", "unique", 2,
    "Squames épaisses en carapace sur la tête, sans chute capillaire : comment les décrire ?",
    ["Casque engainant les cheveux"],
    ["Lisière frontale dépassée", "Pas d’alopécie"],
    "Aspect",
    "Il déborde souvent sur la lisière frontale.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Casque engainant les cheveux", "Plaques glabres et lisses", "Croûtes jaunes mellicériques", "Cheveux cassés courts")))
C(Carte("v71-117-10", "117-03", "medicaments", "Secukinumab et compagnie", "unique", 2,
    "Sécukinumab, ixékizumab : quelle interleukine neutralisent-ils ?",
    ["IL-17"],
    ["Lymphocytes Th17", "IL-23 en amont"],
    "Cytokine",
    "L’IL-23 agit en amont.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+IL-17", "IL-4", "IL-5", "IL-1")))
C(Carte("v71-117-11", "117-03", "signes", "Des noyaux là où il n’y en a plus", "unique", 3,
    "Noyaux persistants dans la couche cornée : quel terme histologique ?",
    ["Parakératose"],
    ["Renouvellement accéléré de l’épiderme", "Acanthose et microabcès"],
    "Terme",
    "Elle traduit un renouvellement trop rapide de l’épiderme.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Parakératose", "Spongiose", "Acantholyse", "Papillomatose")))
C(Carte("v71-117-12", "117-03", "signes", "Des petits trous sur l’ongle", "unique", 1,
    "Ongle « en dé à coudre » : quelles lésions élémentaires le composent ?",
    ["Dépressions ponctuées"],
    ["Onycholyse, tache saumonée", "Rhumatisme psoriasique plus probable"],
    "Lésions",
    "Elles annoncent un risque articulaire plus élevé.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Dépressions ponctuées", "Stries noires", "Lunules rouges", "Hématomes linéaires")))
C(Carte("v71-117-13", "117-03", "signes", "Un pli brillant", "unique", 2,
    "Psoriasis inversé sous les seins ou entre les fesses : à quoi ressemble-t-il ?",
    ["Rouge vernissé sans squames"],
    ["Humidité du pli", "Bords nets, absence de pustules"],
    "Aspect",
    "L’humidité du pli efface l’aspect blanc habituel.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Rouge vernissé sans squames", "Blanc épais et squameux", "Brun fluorescent", "Vésiculeux et suintant")))
C(Carte("v71-117-14", "117-03", "prises-en-charge", "L’œil suffit", "unique", 2,
    "Prélever la peau d’un psoriasis : dans quelle circonstance ?",
    ["En cas de doute diagnostique"],
    ["Aspect clinique suffisant d’habitude", "Lésion atypique ou résistante"],
    "Indication",
    "Le diagnostic est clinique dans la forme habituelle.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+En cas de doute diagnostique", "Avant toute crème", "À chaque poussée", "Tous les cinq ans")))
C(Carte("v71-117-15", "117-03", "signes", "Gratter méthodiquement", "unique", 2,
    "Signe d’Auspitz : qu’obtient-on en dernier à la curette ?",
    ["Rosée sanglante"],
    ["Tache de bougie, pellicule décollable, puis saignement", "Papilles dermiques affleurantes"],
    "Résultat",
    "Les papilles dermiques affleurent sous un épiderme aminci.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Rosée sanglante", "Perle d’eau claire", "Pus crémeux", "Poudre grise")))
C(Carte("v71-117-16", "117-03", "etiologies", "Quinze jours après la gorge", "unique", 1,
    "Petites lésions du tronc apparues d’un coup à 12 ans : quelle infection a précédé ?",
    ["Angine à streptocoque"],
    ["Deux semaines avant", "ASLO parfois élevés"],
    "Infection",
    "Elle date souvent de deux semaines.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Angine à streptocoque", "Gastro-entérite à rotavirus", "Varicelle", "Otite séreuse")))
C(Carte("v71-117-17", "117-02", "mecanismes", "Un gène du chromosome 6", "unique", 3,
    "Plaques squameuses avant 40 ans, plusieurs parents atteints : quel terrain génétique ?",
    ["HLA-Cw6"],
    ["Formes en gouttes également", "Début avant 40 ans"],
    "Allèle",
    "Il est aussi lié au psoriasis en gouttes.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+HLA-Cw6", "HLA-B27", "HLA-DQ2", "HLA-B*57:01")))
C(Carte("v71-117-18", "117-01", "sante-publique", "Un Français sur trente", "unique", 1,
    "Dermatose à squames argentées : quelle fréquence dans la population adulte ?",
    ["Environ 2 à 4 %"],
    ["Hommes et femmes à égalité", "Deux pics d’âge"],
    "Fréquence",
    "Elle touche autant les hommes que les femmes.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Environ 2 à 4 %", "Environ 0,1 %", "Environ 15 %", "Environ 30 %")))
C(Carte("v71-117-19", "117-01", "sante-publique", "Quand les deux parents transmettent", "unique", 2,
    "Père et mère psoriasiques : quelle probabilité pour leur enfant ?",
    ["≈ 40 à 50 %"],
    ["Hérédité polygénique", "HLA-Cw6"],
    "Probabilité",
    "Avec un seul parent atteint, elle est d’environ 10 à 15 %.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+≈ 40 à 50 %", "≈ 1 à 2 %", "≈ 5 à 10 %", "≈ 90 à 100 %")))
C(Carte("v71-117-20", "117-09", "signes", "Des pellicules épaisses", "unique", 1,
    "Plaques squameuses débordant sur la nuque et le front : quelle forme de psoriasis ?",
    ["Psoriasis du cuir chevelu"],
    ["Lotion ou shampoing au clobétasol", "Cheveux conservés"],
    "Forme",
    "Il ne fait pas tomber durablement les cheveux.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+Psoriasis du cuir chevelu", "Psoriasis en gouttes", "Psoriasis inversé", "Psoriasis pustuleux")))
C(Carte("v71-117-21", "117-09", "medicaments", "Deux tubes en un", "unique", 1,
    "Coudes et genoux seulement : quelle association locale pour un psoriasis ?",
    ["Dermocorticoïde et vitamine D"],
    ["Une application par jour", "Mousse ou gel"],
    "Association",
    "Quatre semaines d’une application par jour suffisent souvent.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+Dermocorticoïde et vitamine D", "Antifongique et urée", "Antibiotique et zinc", "Rétinoïde et peroxyde")))
C(Carte("v71-117-22", "117-09", "medicaments", "Un capital soleil qui s’épuise", "unique", 2,
    "Psoralène et UVA : pourquoi s’arrêter vers deux cents séances ?",
    ["Carcinomes cutanés"],
    ["Peau à surveiller toute la vie", "Effet cumulatif des ultraviolets"],
    "Risque",
    "Une surveillance dermatologique annuelle reste nécessaire.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+Carcinomes cutanés", "Diabète", "Surdité", "Ostéonécrose")))
C(Carte("v71-117-23", "117-09", "medicaments", "Le lendemain de la piqûre", "unique", 1,
    "Quelle supplémentation limite les aphtes et la cytopénie sous méthotrexate ?",
    ["Acide folique"],
    ["Pas le même jour", "Une prise hebdomadaire"],
    "Supplémentation",
    "Prise le même jour, elle gênerait l’absorption.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+Acide folique", "Acide urique", "Vitamine C", "Fer")))
C(Carte("v71-117-24", "117-09", "medicaments", "Trois ans, pas trois mois", "unique", 3,
    "Rétinoïde oral du psoriasis : quelle durée de contraception après la dernière gélule ?",
    ["3 ans"],
    ["Tératogène", "Alcool à éviter"],
    "Durée",
    "L’alcool prolonge sa présence dans l’organisme.",
    ("SFD 2019 · Recommandations sur le traitement systémique du psoriasis de l’adulte (actualisées)", "https://www.sfdermato.org"), saisie=unique("+3 ans", "1 semaine", "2 mois", "6 mois")))
C(Carte("v71-117-25", "117-05", "maladies", "Autour du nez", "unique", 1,
    "Malassezia, stress : quel diagnostic ?",
    ["Dermatite séborrhéique"],
    ["Malassezia", "Stress"],
    "Diagnostic",
    "Une forme profuse doit faire proposer un test VIH.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Dermatite séborrhéique", "Rosacée", "Lupus cutané", "Impétigo")))
C(Carte("v71-117-26", "117-05", "maladies", "Entre deux maladies", "unique", 3,
    "Plaques du cuir chevelu et du visage à mi-chemin entre deux dermatoses : quel terme ?",
    ["Sébopsoriasis"],
    ["Squames mixtes", "Dermocorticoïde et antifongique"],
    "Terme",
    "Les ongles et les coudes aident à trancher.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Sébopsoriasis", "Parapsoriasis", "Pityriasis versicolor", "Eczéma nummulaire")))
C(Carte("v71-117-27", "117-05", "maladies", "Il franchit la lisière", "unique", 1,
    "Croûtes blanches épaisses du cuir chevelu, coudes atteints : quel diagnostic ?",
    ["Psoriasis"],
    ["Dépasse sur le front", "Cheveux conservés"],
    "Diagnostic",
    "Le méthotrexate est réservé aux formes étendues.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Psoriasis", "Teigne", "Pelade", "Dermatite séborrhéique")))
C(Carte("v71-117-28", "117-05", "maladies", "Rouge et sans squame", "unique", 2,
    "Plaque lisse et vernissée du pli sous-mammaire : quelle forme de psoriasis ?",
    ["Inversé"],
    ["Plis", "Confusion avec le candida"],
    "Forme",
    "Les squames sont absentes à cause de la macération.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Inversé", "En gouttes", "Pustuleux", "Érythrodermique")))
C(Carte("v71-117-29", "117-05", "biologie", "Gratter le bord", "unique", 1,
    "Anneau squameux à bordure vive : quel prélèvement avant un antifongique ?",
    ["Mycologique"],
    ["Dermatophyte", "Trois semaines de culture"],
    "Prélèvement",
    "Un dermocorticoïde à tort modifie l’aspect.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Mycologique", "Bactériologique", "Virologique", "Histologique")))
C(Carte("v71-117-30", "117-07", "signes", "Sous la couche", "unique", 1,
    "Psoriasis avant 1 an : où le trouve-t-on le plus souvent ?",
    ["Siège"],
    ["Bordure nette", "Résiste aux crèmes pour le change"],
    "Localisation",
    "Il dépasse souvent sur le ventre et les cuisses.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Siège", "Cuir chevelu seul", "Paumes", "Genoux")))
C(Carte("v71-117-31", "117-07", "maladies", "Après l’angine", "unique", 1,
    "Streptocoque puis dizaines de petites taches squameuses à 9 ans : quel diagnostic ?",
    ["Psoriasis en gouttes"],
    ["Tronc", "Guérison en quelques mois"],
    "Diagnostic",
    "Un sur trois gardera un psoriasis chronique.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 117 Psoriasis", "https://www.sfdermato.org"), saisie=unique("+Psoriasis en gouttes", "Pityriasis rosé de Gibert", "Syphilis secondaire", "Varicelle")))
