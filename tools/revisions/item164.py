"""Item 164 · Exanthèmes fébriles de l’enfant."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

SFP = ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com")
PILLY = ("CMIT · E. Pilly, ECN Pilly, item 164", "https://www.infectiologie.com")
AHA = ("AHA · Diagnosis, treatment and long-term management of Kawasaki disease, Circulation 2017", "https://doi.org/10.1161/CIR.0000000000000484")

LOT = Lot(items=[164], theme={164: "ped"}, icone={164: "fever"}, etiquette={164: "Exanthèmes de l’enfant"})
C = LOT.cartes.append

C(Carte("exan-types", "164-01", "signes", "Types d’éruption", "match", 1,
    "Morbilliforme, roséoliforme, scarlatiniforme : associe chaque type d’exanthème à sa description.",
    ["Morbilliforme : maculopapules avec peau saine ; roséoliforme : macules rosées pâles ; scarlatiniforme : nappe sans peau saine"],
    ["Peau saine entre les éléments", "Granité"],
    "Éruption",
    "Exanthème maculopapuleux morbilliforme : macules et papules rouges, parfois confluentes, laissant des intervalles de peau saine (rougeole). Roséoliforme : petites macules rose pâle, discrètes, bien séparées (exanthème subit, rubéole). Scarlatiniforme : érythème diffus en nappe, sans intervalle de peau saine, granité, prédominant aux plis (scarlatine). Autres : vésiculeux (varicelle), purpurique.",
    SFP, saisie=appariement(("Maculopapules avec intervalles de peau saine", "Morbilliforme"), ("Macules rose pâle bien séparées", "Roséoliforme"), ("Nappe rouge granitée sans peau saine", "Scarlatiniforme"), ("Vésicules d’âges différents", "Vésiculeux"))))
C(Carte("exan-gravite", "164-02", "signes", "Gravité d’un exanthème fébrile", "multi", 1,
    "Signes de gravité devant un exanthème fébrile de l’enfant ?",
    ["Purpura extensif, sepsis, troubles de conscience, détresse respiratoire, nourrisson < 3 mois"],
    ["Méningocoque", "Urgence"],
    "Gravité",
    "Rechercher d’abord : purpura (surtout extensif, nécrotique, avec un élément de plus de 3 mm : purpura fulminans, ceftriaxone immédiate), signes de sepsis ou de choc (tachycardie, temps de recoloration allongé, hypotension), troubles de conscience, signes méningés, détresse respiratoire, déshydratation, atteinte muqueuse ou décollement cutané (toxidermie grave, épidermolyse staphylococcique), terrain (nourrisson de moins de 3 mois, immunodéprimé).",
    SFP, saisie=multiple("+Purpura extensif", "+Temps de recoloration allongé", "+Troubles de conscience", "Âge de 6 ans", "Prurit", "Éruption roséoliforme après défervescence")))
C(Carte("exan-purpura", "164-02", "prises-en-charge", "Purpura fébrile", "single", 1,
    "Fièvre et purpura avec un élément nécrotique de 4 mm : premier geste ?",
    ["Ceftriaxone IV ou IM immédiate"],
    ["Purpura fulminans", "Avant le transfert"],
    "Urgence",
    "Tout purpura fébrile avec au moins un élément nécrotique ou ecchymotique de plus de 3 mm doit faire évoquer un purpura fulminans : injection immédiate de ceftriaxone (IV, ou IM à défaut), sans attendre de prélèvement, remplissage, appel du SAMU et transfert en réanimation.",
    PILLY, saisie=unique("+Ceftriaxone IV ou IM immédiate", "Ponction lombaire immédiate", "Hémocultures et attente", "Antipyrétique et surveillance")))
C(Carte("exan-orientation", "164-03", "signes", "Orientation diagnostique", "multi", 2,
    "Éléments d’orientation devant un exanthème fébrile de l’enfant ?",
    ["Âge, vaccins, contage, chronologie fièvre-éruption, énanthème, médicaments, type d’éruption"],
    ["Interrogatoire", "Toxidermie"],
    "Orientation",
    "Orientation : âge, statut vaccinal (rougeole, rubéole), contage et saison, chronologie entre fièvre et éruption (éruption après défervescence : exanthème subit), topographie et évolution de l’éruption, énanthème (Köplik, langue framboisée), signes associés (conjonctivite, adénopathies, arthralgies, angine), prises médicamenteuses (toxidermie, amoxicilline et EBV).",
    SFP, saisie=multiple("+Statut vaccinal", "+Notion de contage", "+Chronologie fièvre et éruption", "Couleur des yeux", "Groupe sanguin", "Poids de naissance")))
C(Carte("exan-rougeole", "164-04", "maladies", "Rougeole", "multi", 1,
    "Caractéristiques de la rougeole ?",
    ["Catarrhe oculo-nasal, toux, Köplik, éruption morbilliforme descendante, fièvre élevée"],
    ["Paramyxovirus", "Déclaration obligatoire"],
    "Rougeole",
    "Rougeole (paramyxovirus) : incubation de 10 à 12 jours ; phase d’invasion avec fièvre élevée, catarrhe oculo-nasal (conjonctivite, rhinite), toux, signe de Köplik (petites taches blanches sur la face interne des joues, pathognomonique) ; puis exanthème morbilliforme débutant derrière les oreilles et au visage, descendant en 3 jours jusqu’aux pieds. Diagnostic par PCR ou IgM salivaires ; maladie à déclaration obligatoire.",
    PILLY, saisie=multiple("+Signe de Köplik", "+Conjonctivite et rhinite", "Éruption ascendante depuis les pieds", "+Fièvre élevée", "Éruption après défervescence", "Langue framboisée")))
C(Carte("exan-rougeole-complic", "164-04", "complications", "Complications de la rougeole", "multi", 2,
    "Complications de la rougeole ?",
    ["Pneumonie, otite, encéphalite aiguë, PESS, kératite, décès"],
    ["Vaccination ROR", "Immunodéprimé"],
    "Complications",
    "Complications : pneumonie (virale ou surinfection, première cause de décès), otite moyenne, laryngite, kératite, diarrhée, encéphalite aiguë post-éruptive, panencéphalite sclérosante subaiguë des années plus tard, formes graves chez le nourrisson, l’immunodéprimé et la femme enceinte. Prévention : ROR à 12 mois et 16-18 mois ; contacts non immunisés : vaccination dans les 72 heures ou immunoglobulines dans les 6 jours.",
    PILLY, saisie=multiple("+Pneumonie", "+Encéphalite aiguë", "+Panencéphalite sclérosante subaiguë", "Glomérulonéphrite aiguë", "Rhumatisme articulaire aigu", "Anévrismes coronaires")))
C(Carte("exan-rubeole", "164-05", "maladies", "Rubéole", "multi", 2,
    "Caractéristiques de la rubéole ?",
    ["Éruption discrète fugace, adénopathies cervicales postérieures, arthralgies, risque fœtal"],
    ["Embryofœtopathie", "Souvent asymptomatique"],
    "Rubéole",
    "Rubéole : souvent asymptomatique ; fièvre modérée, éruption maculopapuleuse ou roséoliforme discrète et fugace (2 à 3 jours) débutant au visage, adénopathies cervicales postérieures et occipitales, arthralgies chez l’adolescente et la femme. Gravité chez la femme enceinte non immunisée : embryofœtopathie (cataracte, surdité, cardiopathie, retard de croissance), surtout avant 18 SA.",
    PILLY, saisie=multiple("+Adénopathies cervicales postérieures", "Éruption durable plusieurs semaines", "+Arthralgies chez l’adolescente", "+Risque d’embryofœtopathie", "Signe de Köplik", "Desquamation en lambeaux")))
C(Carte("exan-megalerytheme", "164-06", "maladies", "Mégalérythème épidémique", "multi", 2,
    "Mégalérythème épidémique : caractéristiques ?",
    ["Parvovirus B19, joues souffletées, éruption en guirlandes, risques chez l’hémolytique et la femme enceinte"],
    ["Cinquième maladie", "Tropisme médullaire"],
    "Parvovirus",
    "Mégalérythème épidémique (parvovirus B19) : enfant d’âge scolaire, peu fébrile ; érythème des joues en aspect souffleté, puis éruption maculeuse réticulée en guirlandes ou en dentelle sur les membres, fluctuante. Complications : érythroblastopénie aiguë grave chez les patients atteints d’hémolyse chronique (drépanocytose, sphérocytose), anasarque fœtoplacentaire chez la femme enceinte, arthralgies de l’adulte.",
    PILLY, saisie=multiple("+Joues souffletées", "+Éruption en guirlandes", "+Érythroblastopénie chez le drépanocytaire", "Hypertension portale", "Signe de Köplik", "Anévrismes coronaires")))
C(Carte("exan-subit", "164-07", "maladies", "Exanthème subit", "single", 1,
    "Nourrisson, fièvre de 3 jours puis éruption à la défervescence : diagnostic ?",
    ["Exanthème subit (roséole infantile)"],
    ["HHV-6", "Convulsions fébriles"],
    "Sixième maladie",
    "L’exanthème subit (roséole infantile), dû à l’HHV-6 (ou HHV-7), touche le nourrisson de 6 mois à 2 ans : fièvre élevée et bien tolérée pendant environ 3 jours, puis éruption roséoliforme du tronc au moment de la défervescence, fugace. Risque de convulsions fébriles. Traitement symptomatique.",
    PILLY, saisie=unique("+Exanthème subit", "Rougeole", "Scarlatine", "Kawasaki")))
C(Carte("exan-mni", "164-08", "maladies", "Mononucléose infectieuse", "multi", 1,
    "Mononucléose infectieuse : caractéristiques ?",
    ["EBV, angine, adénopathies, splénomégalie, asthénie, éruption sous amoxicilline"],
    ["Hémogramme évocateur", "Adolescent"],
    "EBV",
    "Mononucléose infectieuse (EBV), adolescent et adulte jeune : fièvre, angine (érythémateuse ou pseudomembraneuse), polyadénopathie cervicale, splénomégalie, asthénie prolongée ; exanthème maculopapuleux dans la grande majorité des cas si de l’amoxicilline est prescrite (non allergique). Biologie : syndrome mononucléosique, cytolyse ; MNI-test, IgM anti-VCA. Complications : rupture de rate, obstruction des voies aériennes, anémie hémolytique.",
    PILLY, saisie=multiple("+Angine", "+Splénomégalie", "Éruption après paracétamol", "+Syndrome mononucléosique", "Signe de Köplik", "Desquamation palmoplantaire précoce")))
C(Carte("exan-scarlatine", "164-09", "maladies", "Scarlatine", "multi", 1,
    "Scarlatine : caractéristiques ?",
    ["Angine, exanthème scarlatiniforme des plis, langue framboisée, desquamation"],
    ["Streptocoque A", "Amoxicilline"],
    "Scarlatine",
    "Scarlatine (toxine du streptocoque A), enfant de 3 à 10 ans : fièvre, angine, exanthème scarlatiniforme rugueux débutant aux plis de flexion, sans intervalle de peau saine, pâleur péribuccale, langue d’abord blanche puis framboisée, desquamation fine du tronc et en lambeaux des paumes et plantes. Test de diagnostic rapide, amoxicilline 6 jours, éviction scolaire jusqu’à 24 heures de traitement. Complications : rhumatisme articulaire aigu, glomérulonéphrite.",
    PILLY, saisie=multiple("+Langue framboisée", "+Exanthème des plis sans peau saine", "+Angine", "Prurit isolé", "Signe de Köplik", "Vésicules d’âges différents")))
C(Carte("exan-kawasaki", "164-10", "maladies", "Maladie de Kawasaki", "multi", 1,
    "Critères de la maladie de Kawasaki ?",
    ["Fièvre ≥ 5 jours + conjonctivite, lèvres et langue, éruption, extrémités, adénopathie"],
    ["Enfant < 5 ans", "Anévrismes coronaires"],
    "Kawasaki",
    "Maladie de Kawasaki : fièvre d’au moins 5 jours avec au moins 4 critères sur 5 : conjonctivite bilatérale non purulente, atteinte buccale (lèvres fissurées, langue framboisée, pharynx érythémateux), exanthème polymorphe, atteinte des extrémités (œdème, érythème palmoplantaire, puis desquamation des doigts), adénopathie cervicale de plus de 1,5 cm. Enfant de moins de 5 ans, irritable. Syndrome inflammatoire, thrombocytose secondaire.",
    AHA, saisie=multiple("+Fièvre d’au moins 5 jours", "+Conjonctivite bilatérale non purulente", "+Chéilite", "+Œdème des extrémités", "+Adénopathie cervicale", "Signe de Köplik", "Vésicules du cuir chevelu")))
C(Carte("exan-kawasaki-ttt", "164-10", "prises-en-charge", "Traitement du Kawasaki", "multi", 2,
    "Prise en charge d’une maladie de Kawasaki ?",
    ["Immunoglobulines IV 2 g/kg, aspirine, échographie cardiaque"],
    ["Avant le 10e jour", "Anévrismes coronaires"],
    "Traitement",
    "Hospitalisation, immunoglobulines intraveineuses (2 g/kg en une perfusion) au plus tôt et idéalement avant le 10e jour, aspirine, échographie cardiaque au diagnostic et pendant le suivi (anévrismes coronaires, principale complication, risque d’infarctus). Corticoïdes dans les formes à haut risque ou résistantes.",
    AHA, saisie=multiple("+Immunoglobulines intraveineuses", "+Aspirine", "+Échographie cardiaque", "Amoxicilline", "Abstention et surveillance", "Antiviral")))
C(Carte("exan-varicelle", "164-11", "maladies", "Varicelle de l’enfant", "multi", 1,
    "Varicelle de l’enfant : caractéristiques et conduite ?",
    ["Vésicules d’âges différents, cuir chevelu ; traitement symptomatique sans AINS ni aspirine"],
    ["Surinfection", "Éviction non obligatoire"],
    "Varicelle",
    "Varicelle : éruption vésiculeuse prurigineuse en plusieurs poussées (éléments d’âges différents), débutant au cuir chevelu et au visage, avec atteinte muqueuse et fièvre modérée. Traitement symptomatique : paracétamol, antihistaminique, ongles courts, toilette ; pas d’AINS (surinfections graves à streptocoque) ni d’aspirine (syndrome de Reye).",
    PILLY, saisie=multiple("+Éléments d’âges différents", "Respect du cuir chevelu", "+Paracétamol", "+Éviter les AINS", "Aspirine contre la fièvre", "Antibiotique")))
C(Carte("exan-recap", "164-03", "maladies", "Exanthèmes : diagnostics", "match", 2,
    "Associe chaque signe évocateur à la maladie éruptive.",
    ["Köplik : rougeole ; joues souffletées : parvovirus ; éruption à la défervescence : HHV-6 ; langue framboisée et angine : scarlatine"],
    ["Signe pathognomonique", "Orientation"],
    "Signe clé",
    "Signes clés : Köplik et catarrhe (rougeole) ; joues souffletées (mégalérythème, parvovirus B19) ; éruption à la défervescence chez le nourrisson (exanthème subit, HHV-6) ; angine avec langue framboisée et exanthème des plis (scarlatine) ; fièvre de plus de 5 jours avec conjonctivite et chéilite (Kawasaki) ; éruption après amoxicilline avec angine (mononucléose) ; adénopathies occipitales (rubéole).",
    SFP, saisie=appariement(("Signe de Köplik", "Rougeole"), ("Joues souffletées", "Mégalérythème épidémique"), ("Éruption à la défervescence", "Exanthème subit"), ("Angine avec langue framboisée", "Scarlatine"), ("Éruption après amoxicilline", "Mononucléose infectieuse"))))

# --- variantes 2026-12 ---
C(Carte("exan-v-rose", "164-01", "maladies", "Types d’exanthèmes fébriles", "single", 5,
    "Nourrisson, 3 jours de fièvre élevée puis éruption rosée à la défervescence : diagnostic ?",
    ["Exanthème subit"],
    ["HHV-6", "Nourrisson", "Chronologie"],
    "Roséole",
    "Exanthème subit (roséole, HHV-6) : nourrisson de 6 mois à 2 ans, fièvre élevée 3 jours, puis éruption roséoliforme fugace à la chute de la fièvre. Rougeole : morbilliforme, descendante, avec catarrhe. Scarlatine : scarlatiniforme, sans intervalle de peau saine. Mégalérythème : joues giflées.",
    PILLY, saisie=unique("+Exanthème subit", "Rougeole", "Scarlatine streptococcique", "Mégalérythème épidémique")))
C(Carte("exan-w-type", "164-01", "signes", "Types d’exanthèmes fébriles", "single", 6,
    "Éruption faite de petites papules rugueuses, sans intervalle de peau saine : type d’exanthème ?",
    ["Scarlatiniforme"],
    ["Diffus", "Rugueux au toucher", "Plis"],
    "Aspect en nappe",
    "Exanthèmes : morbilliforme (maculopapules séparées par de la peau saine : rougeole), roséoliforme (petites macules rosées pâles : rubéole, exanthème subit), scarlatiniforme (nappe sans intervalle sain, granitée : scarlatine).",
    SFP, saisie=unique("+Scarlatiniforme", "Morbilliforme", "Roséoliforme", "Vésiculeux")))
C(Carte("exan-w-rub", "164-05", "germes", "Rubéole", "single", 6,
    "Rubéole : adénopathies caractéristiques ?",
    ["Occipitales et cervicales postérieures"],
    ["Nuque", "Éruption discrète", "Arthralgies"],
    "Siège ganglionnaire",
    "Rubéole : éruption roséoliforme discrète débutant au visage, fièvre modérée, adénopathies occipitales et cervicales postérieures, arthralgies chez l’adulte ; grave pendant la grossesse (embryofœtopathie).",
    PILLY, saisie=unique("+Occipitales et cervicales postérieures", "Inguinales bilatérales", "Axillaires", "Sus-claviculaires")))
C(Carte("exan-w-mega", "164-06", "germes", "Mégalérythème épidémique", "single", 6,
    "Mégalérythème épidémique : complication chez un patient drépanocytaire ?",
    ["Érythroblastopénie aiguë"],
    ["Parvovirus B19", "Anémie", "Réticulocytes effondrés"],
    "Atteinte des précurseurs",
    "Parvovirus B19 : érythème des joues (aspect souffleté) puis éruption en guirlandes des membres. Risques : érythroblastopénie aiguë si hémolyse chronique, anasarque fœtale pendant la grossesse.",
    PILLY, saisie=unique("+Érythroblastopénie aiguë", "Syndrome thoracique aigu", "Hyperleucocytose", "Thrombocytose")))
C(Carte("exan-w-subit", "164-07", "germes", "Exanthème subit", "single", 6,
    "Exanthème subit du nourrisson : virus en cause ?",
    ["HHV-6"],
    ["Herpèsvirus", "Roséole", "Nourrisson"],
    "Agent viral",
    "Exanthème subit (roséole infantile) : HHV-6 (parfois HHV-7), nourrisson de 6 mois à 2 ans, fièvre élevée 3 jours puis éruption roséoliforme à la défervescence ; risque de convulsions fébriles.",
    PILLY, saisie=unique("+HHV-6", "Parvovirus B19", "Entérovirus", "Virus de la rougeole")))
C(Carte("exan-w-mni", "164-08", "medicaments", "Mononucléose infectieuse", "single", 6,
    "Angine, éruption généralisée après prise d’amoxicilline : diagnostic à évoquer ?",
    ["Mononucléose infectieuse"],
    ["EBV", "Rash", "Pas une allergie"],
    "Éruption provoquée",
    "MNI : éruption maculopapuleuse quasi constante après amoxicilline (sans allergie vraie). Angine, polyadénopathie, splénomégalie, asthénie ; MNI-test, sérologie EBV.",
    PILLY, saisie=unique("+Mononucléose infectieuse", "Scarlatine streptococcique", "Rougeole", "Allergie vraie aux pénicillines")))
C(Carte("exan-w-scarl", "164-09", "germes", "Scarlatine", "single", 6,
    "Scarlatine : aspect de la langue au cours de l’évolution ?",
    ["Framboisée"],
    ["Dépapillation", "Streptocoque", "Énanthème"],
    "Signe buccal",
    "Scarlatine (streptocoque A toxinogène) : angine, exanthème scarlatiniforme en nappe, langue saburrale puis framboisée, desquamation en lambeaux. Traitement : amoxicilline 6 jours.",
    SFP, saisie=unique("+Framboisée", "Géographique", "Noire villeuse", "Recouverte d’un enduit blanchâtre persistant")))
C(Carte("exan-w-vari", "164-11", "medicaments", "Varicelle", "single", 6,
    "Varicelle de l’enfant : médicament contre-indiqué ?",
    ["AINS"],
    ["Ibuprofène", "Fasciite nécrosante", "Antalgique"],
    "Risque infectieux",
    "Varicelle : paracétamol pour la fièvre ; AINS contre-indiqués (surinfections graves à streptocoque A, fasciite) ; aspirine contre-indiquée (syndrome de Reye) ; soins locaux, ongles courts.",
    PILLY, saisie=unique("+AINS", "Paracétamol", "Antihistaminique oral", "Chlorhexidine en solution aqueuse")))
C(Carte("exan-w-grav", "164-02", "signes", "Gravité des exanthèmes fébriles", "single", 6,
    "Exanthème fébrile de l’enfant : signe cutané de gravité imposant un antibiotique immédiat ?",
    ["Purpura nécrotique"],
    ["Extensif", "Vitropression", "≥ 3 mm"],
    "Élément cutané",
    "Gravité : purpura extensif ou nécrotique (purpura fulminans), troubles hémodynamiques, troubles de conscience, détresse respiratoire, terrain (nourrisson, immunodépression), décollement cutané.",
    SFP, saisie=unique("+Purpura nécrotique", "Prurit intense", "Éruption maculeuse", "Desquamation")))
C(Carte("exan-w-orient", "164-03", "signes", "Orientation diagnostique des exanthèmes", "single", 6,
    "Fièvre ≥ 5 jours, conjonctivite, chéilite, œdème des extrémités : diagnostic ?",
    ["Maladie de Kawasaki"],
    ["Vascularite", "Coronaires", "Immunoglobulines"],
    "Urgence pédiatrique",
    "Kawasaki : fièvre ≥ 5 jours + conjonctivite bilatérale non exsudative, atteinte buccale, exanthème, atteinte des extrémités, adénopathie cervicale ; risque d’anévrysmes coronaires ; IgIV et aspirine.",
    AHA, saisie=unique("+Maladie de Kawasaki", "Rougeole", "Scarlatine", "Stevens-Johnson")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("exan-z-ro1", "164-04", "signes", "Signe de Köplik", "single", 4,
    "Rougeole : aspect du signe de Köplik ?",
    ["Taches blanches sur la face interne des joues"],
    ["Bouche", "Muqueuse", "Précoce"],
    "Sémiologie",
    "Le signe de Köplik (petites taches blanches sur fond rouge à la face interne des joues) est pathognomonique et précède l’éruption.",
    SFP, saisie=unique("+Taches blanches sur la face interne des joues", "Langue framboisée", "Vésicules du palais", "Énanthème du voile du palais")))
C(Carte("exan-z-ro2", "164-04", "maladies", "Chronologie de la rougeole", "order", 5,
    "Rougeole : ordre d’apparition ?",
    ["Incubation 10-12 jours", "Catarrhe oculo-nasal et toux", "Köplik", "Éruption derrière les oreilles"],
    ["Silence", "Invasion", "Bouche", "Peau"],
    "Évolution",
    "Incubation de 10 à 12 jours, puis invasion (fièvre, catarrhe oculo-nasal, toux, signe de Köplik), puis exanthème morbilliforme débutant derrière les oreilles et descendant en 3 jours jusqu’aux pieds.",
    PILLY, saisie=ordre("Incubation silencieuse", "Catarrhe oculo-nasal fébrile", "Signe de Köplik", "Éruption rétro-auriculaire descendante")))
C(Carte("exan-z-ro3", "164-04", "sante-publique", "Rougeole et santé publique", "truefalse", 5,
    "Rougeole, déclaration et vaccin : vrai ou faux ?",
    ["Vrai"],
    ["Déclaration", "Vaccin", "Mortalité"],
    "Santé publique",
    "La rougeole est une maladie à déclaration obligatoire ; la pneumonie est la première cause de décès ; prévention par 2 doses de ROR (12 et 16-18 mois).",
    PILLY, saisie=vrai_faux("V C’est une maladie à déclaration obligatoire | Sa déclaration est facultative",
                            "V La pneumonie est la première cause de décès | L’otite est la première cause de décès",
                            "V Deux doses de ROR sont recommandées | Une dose unique suffit à 6 ans")))
C(Carte("exan-z-gr1", "164-02", "signes", "Purpura fulminans", "single", 5,
    "Enfant fébrile : taille d’un élément purpurique nécrotique ou ecchymotique qui évoque un purpura fulminans ?",
    ["Plus de 3 mm"],
    ["Ecchymose", "Taille", "Méningocoque"],
    "Gravité",
    "Un purpura fébrile avec au moins un élément nécrotique ou ecchymotique de plus de 3 mm doit faire évoquer un purpura fulminans : ceftriaxone immédiate.",
    PILLY, saisie=unique("+Plus de 3 mm", "Plus de 3 cm", "Plus de 10 cm", "Plus de 1 mètre")))
C(Carte("exan-z-gr2", "164-02", "signes", "Atteinte cutanéo-muqueuse grave", "multi", 5,
    "Exanthème fébrile de l’enfant : signes orientant vers une toxidermie grave ou une épidermolyse ?",
    ["Atteinte muqueuse", "Décollement cutané", "Signe de Nikolsky"],
    ["Bouche", "Peau", "Frottement"],
    "Gravité",
    "Rechercher d’abord les signes de gravité : purpura, sepsis, troubles de conscience, atteinte muqueuse et décollement cutané (toxidermie grave type Stevens-Johnson, épidermolyse staphylococcique).",
    SFP, saisie=multiple("+Atteinte muqueuse", "+Décollement cutané", "+Signe de Nikolsky", "Prurit isolé", "Éruption maculeuse fugace")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("exan-u-ros1", "164-01", "maladies", "Roséole", "single", 4,
    "Exanthème subit du nourrisson : virus responsable ?",
    ["HHV-6"],
    ["Herpèsviridae", "Défervescence", "Roséole"],
    "Agent",
    "Exanthème subit (HHV-6) : nourrisson de 6 mois à 2 ans, fièvre élevée 3 jours puis éruption roséoliforme fugace à la chute de la fièvre.",
    PILLY, saisie=unique("+HHV-6", "Parvovirus B19", "Virus de la rougeole", "Streptocoque A")))
C(Carte("exan-u-type", "164-01", "signes", "Types d’exanthèmes", "match", 5,
    "Associe chaque maladie à son type d’éruption.",
    ["Scarlatine : nappe ; rougeole : maculopapules"],
    ["Aspect", "Peau", "Morphologie"],
    "Type d’éruption",
    "Scarlatiniforme : érythème diffus en nappe sans intervalle de peau saine (scarlatine). Morbilliforme : maculopapules rouges avec intervalles de peau saine (rougeole). Roséoliforme : petites macules rosées pâles (exanthème subit). Vésiculeux : varicelle.",
    SFP, saisie=appariement(("Scarlatine", "Érythème en nappe"), ("Rougeole", "Maculopapules confluentes"), ("Exanthème subit", "Roséoliforme fugace"), ("Varicelle", "Vésicules d’âges différents"))))

# --- couverture 2026-12 (vague 5) ---
C(Carte("exan-s-or1", "164-03", "signes", "Orientation", "single", 5,
    "Exanthème fébrile avec adénopathies occipitales chez un enfant non vacciné : diagnostic ?",
    ["Rubéole"],
    ["Rétroauriculaire", "Discret", "ROR"],
    "Orientation",
    "Orientation devant un exanthème fébrile : âge, vaccinations, contage, chronologie fièvre-éruption, type d’éruption, signes associés ; rubéole : éruption discrète et adénopathies occipitales ; rougeole : Köplik, catarrhe ; scarlatine : angine, langue framboisée.",
    SFP, saisie=unique("+Rubéole", "Rougeole", "Scarlatine", "Varicelle")))
C(Carte("exan-s-or2", "164-03", "signes", "Exanthème et gravité", "single", 5,
    "Exanthème fébrile de l’enfant : signe imposant d’éliminer un purpura fulminans ?",
    ["Taches ne s’effaçant pas"],
    ["Vitropression", "Nécrose", "Méningocoque"],
    "Urgence",
    "Tout purpura fébrile qui ne s’efface pas à la vitropression, surtout extensif ou nécrotique, impose d’évoquer un purpura fulminans : céphalosporine de 3e génération IM ou IV immédiate et transfert en réanimation.",
    SFP, saisie=unique("+Taches ne s’effaçant pas", "Prurit intense", "Desquamation tardive des extrémités", "Éruption vésiculeuse en bouquets successifs")))
C(Carte("exan-s-kaw1", "164-10", "complications", "Kawasaki", "single", 5,
    "Maladie de Kawasaki : complication principale à dépister ?",
    ["Anévrysmes coronaires"],
    ["Échographie", "Cœur", "Artères"],
    "Complication",
    "Maladie de Kawasaki : vascularite des moyennes artères, risque d’anévrysmes coronaires (échographie cardiaque au diagnostic puis en suivi) ; traitement : immunoglobulines IV 2 g/kg et aspirine ; corticoïdes dans les formes à haut risque.",
    AHA, saisie=unique("+Anévrysmes coronaires", "Insuffisance rénale", "Encéphalite", "Hépatite fulminante")))
C(Carte("exan-s-kaw2", "164-10", "signes", "Desquamation", "single", 5,
    "Maladie de Kawasaki : signe tardif des extrémités ?",
    ["Peau qui pèle en lambeaux"],
    ["Seconde semaine", "Pulpe", "Phase tardive"],
    "Extrémités",
    "Atteinte des extrémités dans la maladie de Kawasaki : œdème et érythème palmoplantaire à la phase aiguë, puis desquamation des doigts en doigts de gant à la 2e-3e semaine.",
    AHA, saisie=unique("+Peau qui pèle en lambeaux", "Hippocratisme digital acquis", "Syndactylie", "Panaris péri-unguéal multiple")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("exan-q-vari1", "164-11", "signes", "Varicelle : poussées", "single", 4,
    "Varicelle : aspect évocateur des lésions cutanées ?",
    ["Lésions d’âges différents"],
    ["Poussées", "Vésicules", "Croûtes"],
    "Éruption",
    "Varicelle : fièvre modérée, éruption vésiculeuse prurigineuse en plusieurs poussées (lésions d’âges différents), atteinte du cuir chevelu et des muqueuses ; complication la plus fréquente = surinfection cutanée (streptocoque, staphylocoque), parfois grave ; pas d’AINS.",
    SFP, saisie=unique("+Lésions d’âges différents", "Éruption monomorphe en une poussée", "Desquamation des paumes", "Exanthème respectant le cuir chevelu")))
C(Carte("exan-q-vari2", "164-11", "complications", "Varicelle : surinfection", "single", 5,
    "Varicelle de l’enfant : complication la plus fréquente ?",
    ["Surinfection cutanée bactérienne"],
    ["Grattage", "Streptocoque", "Impétiginisation"],
    "Complication",
    "La surinfection cutanée (streptocoque A, staphylocoque) est la complication la plus fréquente de la varicelle ; elle peut être grave (dermohypodermite nécrosante, choc toxique), favorisée par les AINS.",
    PILLY, saisie=unique("+Surinfection cutanée bactérienne", "Pneumopathie varicelleuse", "Cérébellite aiguë", "Purpura thrombopénique")))
C(Carte("exan-q-vari3", "164-11", "signes", "Varicelle : fièvre", "truefalse", 3,
    "Varicelle chez l’enfant, signes et traitement : vrai ou faux ?",
    ["Fièvre modérée"],
    ["Température", "Prurit"],
    "Clinique",
    "La varicelle de l’enfant s’accompagne d’une fièvre modérée (≈ 38-38,5 °C) et d’un prurit ; une fièvre élevée et persistante doit faire chercher une surinfection.",
    SFP, saisie=vrai_faux("V La fièvre est habituellement modérée | La fièvre est habituellement supérieure à 40 °C",
                          "V Le cuir chevelu est atteint | Le cuir chevelu est épargné",
                          "F Les AINS sont recommandés contre la fièvre | Les AINS sont déconseillés")))
C(Carte("exan-q-mega1", "164-06", "signes", "Mégalérythème : visage", "single", 3,
    "Mégalérythème épidémique : aspect du visage ?",
    ["Joues souffletées"],
    ["Érythème", "Pommettes", "Parvovirus"],
    "Visage",
    "Mégalérythème épidémique (parvovirus B19) : érythème des joues (« joues souffletées »), puis éruption maculeuse réticulée en guirlandes des membres ; risque d’érythroblastopénie aiguë chez les patients atteints d’hémolyse chronique et d’anasarque fœtoplacentaire chez la femme enceinte.",
    PILLY, saisie=unique("+Joues souffletées", "Masque grisâtre périoral", "Signe de Köplik", "Pâleur circumorale")))
C(Carte("exan-q-mega2", "164-06", "complications", "Parvovirus : grossesse", "single", 5,
    "Parvovirus B19 pendant la grossesse : risque fœtal principal ?",
    ["Anasarque fœtoplacentaire"],
    ["Anémie fœtale", "Échographie", "Hydrops"],
    "Fœtus",
    "L’infection maternelle à parvovirus B19 expose à une anémie fœtale avec anasarque fœtoplacentaire (hydrops), surveillée par échographie (vélocité de l’artère cérébrale moyenne).",
    PILLY, saisie=unique("+Anasarque fœtoplacentaire", "Microcéphalie", "Cataracte congénitale", "Fente labiopalatine")))
C(Carte("exan-q-scar1", "164-09", "signes", "Scarlatine : éruption", "single", 4,
    "Scarlatine : topographie caractéristique de l’exanthème ?",
    ["Prédominant aux plis"],
    ["Coudes", "Aines", "Rugueux"],
    "Éruption",
    "Scarlatine (streptocoque A toxinogène, enfant de 3 à 10 ans) : angine, exanthème rugueux prédominant aux plis, sans intervalle de peau saine, langue blanche puis framboisée, desquamation ; éviction scolaire jusqu’à 24 h d’antibiotique.",
    SFP, saisie=unique("+Prédominant aux plis", "Débutant derrière les oreilles", "Limitée aux paumes et plantes", "Lésions vésiculeuses du tronc")))
C(Carte("exan-q-scar2", "164-09", "methodologie", "Scarlatine : éviction", "single", 4,
    "Scarlatine traitée : durée d’éviction scolaire ?",
    ["24 heures d’antibiotique"],
    ["Collectivité", "Contagiosité", "Retour"],
    "Éviction",
    "La scarlatine impose une éviction de la collectivité jusqu’à 24 heures après le début de l’antibiothérapie (amoxicilline).",
    SFP, saisie=unique("+24 heures d’antibiotique", "Jusqu’à la desquamation complète", "Dix jours après le début", "Pas d’éviction de la collectivité")))
C(Carte("exan-q-subit1", "164-07", "complications", "Exanthème subit : convulsions", "single", 4,
    "Exanthème subit : complication à redouter pendant la phase fébrile ?",
    ["Convulsions"],
    ["Hyperthermie", "Nourrisson", "Neurologique"],
    "Complication",
    "Exanthème subit (HHV-6, nourrisson de 6 mois à 2 ans) : fièvre élevée bien tolérée pendant environ 3 jours, puis éruption rosée à la défervescence ; risque de convulsions fébriles.",
    SFP, saisie=unique("+Convulsions", "Arthrite septique", "Myocardite aiguë", "Syndrome néphrotique")))
C(Carte("exan-q-subit2", "164-07", "signes", "Exanthème subit : âge", "single", 3,
    "Exanthème subit : tranche d’âge typique ?",
    ["6 mois à 2 ans"],
    ["Nourrisson", "Roséole", "HHV-6"],
    "Âge",
    "L’exanthème subit touche le nourrisson de 6 mois à 2 ans ; fièvre bien tolérée ≈ 3 jours puis éruption à la défervescence.",
    SFP, saisie=unique("+6 mois à 2 ans", "Nouveau-né", "5 à 10 ans", "Adolescence")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("exan-j-rub1", "164-05", "complications", "Rubéole congénitale", "multi", 5,
    "Embryofœtopathie rubéoleuse : atteintes classiques ?",
    ["Cataracte", "Surdité", "Cardiopathie"],
    ["Grossesse", "Premier trimestre", "Malformations"],
    "Complications",
    "Rubéole : éruption roséoliforme discrète débutant au visage, adénopathies occipitales et cervicales postérieures, arthralgies ; gravité chez la femme enceinte non immunisée (embryofœtopathie : cataracte, surdité, cardiopathie, microcéphalie), surtout au premier trimestre.",
    PILLY, saisie=multiple("+Cataracte", "+Surdité", "+Cardiopathie", "Fente labiale", "Spina bifida")))
C(Carte("exan-j-mni1", "164-08", "biologie", "MNI : NFS", "single", 5,
    "Mononucléose infectieuse : anomalie de l’hémogramme ?",
    ["Lymphocytes hyperbasophiles"],
    ["Lymphocytes", "Hyperbasophiles", "Activés"],
    "Biologie",
    "Mononucléose infectieuse (EBV) : angine, adénopathies, splénomégalie, asthénie ; syndrome mononucléosique ; exanthème maculopapuleux dans la grande majorité des cas si de l’amoxicilline est prescrite ; complications : obstruction des voies aériennes, rupture splénique, anémie hémolytique.",
    PILLY, saisie=unique("+Lymphocytes hyperbasophiles", "Neutropénie isolée profonde", "Polyglobulie", "Hyperéosinophilie supérieure à 1,5 G/L")))
C(Carte("exan-j-mni2", "164-08", "complications", "MNI : rate", "single", 5,
    "Mononucléose : complication justifiant l’éviction des sports de contact ?",
    ["Rupture splénique"],
    ["Splénomégalie", "Traumatisme", "Hémorragie"],
    "Complication",
    "La splénomégalie de la mononucléose expose à une rupture splénique : éviter les sports de contact pendant quelques semaines.",
    PILLY, saisie=unique("+Rupture splénique", "Fracture vertébrale", "Luxation de l’épaule", "Pneumothorax")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("exan-c-or1", "164-03", "signes", "Exanthème fébrile de l’enfant", "match", 3,
    "Exanthème fébrile et signe d’orientation : appariez.",
    ["Appariement"],
    ["Éruption", "Pédiatrie"],
    "Orientation",
    "Rubéole : adénopathies occipitales. Rougeole : catarrhe oculo-nasal, signe de Koplik. Kawasaki : fièvre ≥ 5 jours + conjonctivite bilatérale non exsudative, atteinte buccale et des extrémités, risque d’anévrysmes coronaires. Scarlatine : angine, langue framboisée.",
    SFP, saisie=appariement(("Rubéole", "Adénopathies occipitales"), ("Rougeole", "Signe de Koplik"), ("Kawasaki", "Fièvre ≥ 5 jours et conjonctivite"), ("Scarlatine", "Langue framboisée"))))
C(Carte("exan-c-or2", "164-03", "signes", "Exanthème grave", "multiple", 3,
    "Exanthème fébrile : signes de gravité ?",
    ["Purpura", "Fièvre prolongée ≥ 5 jours", "Atteinte muqueuse étendue"],
    ["Urgence", "Éruption"],
    "Gravité",
    "Purpura fébrile (méningocoque), fièvre prolongée ≥ 5 jours (Kawasaki), atteinte muqueuse étendue ou décollement (Stevens-Johnson), altération de l’état général.",
    SFP, saisie=multiple("+Purpura", "+Fièvre prolongée ≥ 5 jours", "+Atteinte muqueuse étendue", "Prurit modéré", "Rhinorrhée claire")))
C(Carte("exan-c-kaw2", "164-10", "maladies", "Kawasaki : chronologie des extrémités", "match", 3,
    "Phase de Kawasaki et atteinte des extrémités : appariez.",
    ["Appariement"],
    ["Mains", "Évolution"],
    "Chronologie",
    "Phase aiguë : érythème palmoplantaire et œdème. 2e-3e semaine : desquamation des doigts en doigts de gant. Complication principale : anévrysmes coronaires (vascularite des moyennes artères).",
    AHA, saisie=appariement(("Phase aiguë", "Érythème palmoplantaire"), ("2e-3e semaine", "Desquamation en doigts de gant"), ("Complication cardiaque", "Anévrysmes coronaires"))))
C(Carte("exan-c-kaw3", "164-10", "medicaments", "Traitement de Kawasaki", "truefalse", 3,
    "Maladie de Kawasaki : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vascularite", "Coronaires"],
    "Traitement",
    "Vascularite des moyennes artères ; immunoglobulines IV + aspirine dès le diagnostic ; corticoïdes dans les formes à haut risque ; échocardiographie pour les coronaires.",
    AHA, saisie=vrai_faux("V Vascularite des moyennes artères | Vascularite des petits vaisseaux cutanés", "V Corticoïdes si haut risque | Corticoïdes contre-indiqués", "V Immunoglobulines IV | Antibiotiques IV")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("exan-p-mni1", "164-08", "maladies", "Mononucléose et amoxicilline", "truefalse", 3,
    "Mononucléose infectieuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Virus", "Adulte jeune"],
    "Clinique",
    "Mononucléose de l’adolescent et de l’adulte jeune ; éruption maculopapuleuse quasi constante si de l’amoxicilline est prescrite ; complications : obstruction des voies aériennes, anémie hémolytique, rupture de rate (éviter les sports de contact pendant quelques semaines).",
    PILLY, saisie=vrai_faux("V Éruption sous amoxicilline fréquente | Éruption sous amoxicilline exceptionnelle", "V Éviter les sports de contact | Sports de contact encouragés", "V Anémie hémolytique possible | Polyglobulie fréquente")))
C(Carte("exan-p-b19a", "164-06", "complications", "Parvovirus B19", "match", 4,
    "Mégalérythème et autres atteintes du parvovirus B19 : appariez.",
    ["Appariement"],
    ["Virus", "Terrain"],
    "Complications",
    "Enfant d’âge scolaire : mégalérythème épidémique (joues souffletées puis éruption réticulée en guirlandes des membres). Hémolyse chronique : érythroblastopénie aiguë grave. Femme enceinte : anémie fœtale avec anasarque (vélocité de l’artère cérébrale moyenne).",
    PILLY, saisie=appariement(("Enfant d’âge scolaire", "Mégalérythème épidémique"), ("Hémolyse chronique", "Érythroblastopénie aiguë"), ("Femme enceinte", "Anasarque fœtoplacentaire"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("exan-q2-rub1", "164-05", "maladies", "Rubéole", "truefalse", 2,
    "Rubéole : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Éruption", "Grossesse"],
    "Rubéole",
    "Éruption roséoliforme discrète débutant au visage, durant 2 à 3 jours, fièvre modérée, adénopathies cervicales postérieures, arthralgies chez l’adulte. Bénigne chez l’enfant, grave pendant la grossesse chez la femme non immunisée (rubéole congénitale : surdité, cataracte, cardiopathie, retard de croissance).",
    SFP, saisie=vrai_faux("V Éruption débutant au visage | Éruption débutant aux pieds", "V Éruption de 2 à 3 jours | Éruption de 3 semaines", "V Grave chez la femme enceinte | Bénigne chez la femme enceinte")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("exan-r2-sca1", "164-09", "signes", "Scarlatine", "truefalse", 2,
    "Scarlatine : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Exanthème"],
    "Toxine",
    "Scarlatine : toxine du streptocoque A, enfant de 3 à 10 ans, angine fébrile puis exanthème en nappe sans intervalle de peau saine, plis renforcés ; langue d’abord blanche puis framboisée, desquamation fine du tronc puis en lambeaux aux extrémités. Test de diagnostic rapide ; amoxicilline pour prévenir le rhumatisme articulaire aigu.",
    SFP, saisie=vrai_faux("V Langue blanche puis framboisée | Langue noire villeuse", "V Pic de 3 à 10 ans | Pic avant 6 mois", "V Prévention du RAA par antibiotique | Antibiotique sans intérêt")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("exan-s2-rou1", "164-04", "signes", "Rougeole", "truefalse", 2,
    "Rougeole : éruption et vaccination, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Éruption", "Vaccin"],
    "Clinique",
    "Rougeole : catarrhe oculo-nasal, toux, fièvre élevée, signe de Köplik, puis exanthème morbilliforme débutant derrière les oreilles et descendant en 3 jours jusqu’aux pieds. Formes graves chez le nourrisson, l’immunodéprimé et l’adulte. Prévention par 2 doses de ROR (12 mois et 16-18 mois) ; vaccination dans les 72 heures après un contact.",
    SFP, saisie=vrai_faux("V Début derrière les oreilles | Début aux pieds", "V Vaccin dans les 72 h post-contact | Vaccin inutile après contact", "V Deux doses de ROR | Une dose de ROR")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("exan-u2-typ1", "164-01", "signes", "Exanthèmes fébriles de l’enfant", "match", 3,
    "Associer chaque exanthème de l’enfant à son type d’éruption.",
    ["Appariement"],
    ["Virus", "Enfant"],
    "Éruption",
    "Roséole (HHV-6) : fièvre élevée 3 jours puis éruption roséoliforme discrète à la défervescence. Mégalérythème (parvovirus B19) : joues giflées puis éruption en guirlandes. Rougeole : morbilliforme (papules rouges), descendante. Scarlatine : scarlatiniforme, prédominant aux plis. Méningocoque : purpurique.",
    SFP, saisie=appariement(("Roséole", "Après 3 jours de fièvre"), ("Parvovirus B19", "Joues giflées"), ("Scarlatine", "Prédominant aux plis"), ("Méningococcémie", "Purpura"))))

# --- couverture 2026-12 (vague 32) ---
C(Carte("exan-z2-grv1", "164-02", "signes", "Éruptions graves de l’enfant", "match", 2,
    "Associer chaque éruption grave de l’enfant à son diagnostic.",
    ["Appariement"],
    ["Fièvre", "Éruption"],
    "Gravité",
    "Rechercher d’abord les signes de gravité : purpura nécrotique extensif (purpura fulminans : ceftriaxone sans attendre de prélèvement, appel du SAMU, transfert en réanimation), décollement cutané avec atteinte muqueuse (toxidermie grave type Stevens-Johnson), décollement superficiel sans atteinte muqueuse (épidermolyse staphylococcique), érythème avec choc (choc toxique).",
    SFP, saisie=appariement(("Purpura nécrotique extensif", "Purpura fulminans"), ("Décollement avec atteinte muqueuse", "Stevens-Johnson"), ("Décollement superficiel sans muqueuse", "Épidermolyse staphylococcique"), ("Érythème diffus avec choc", "Choc toxique"))))
C(Carte("exan-z2-ros1", "164-07", "signes", "Chronologie de l’exanthème subit", "order", 1,
    "Ordonner les phases de l’exanthème subit.",
    ["Ordre"],
    ["Nourrisson", "Éruption"],
    "Chronologie",
    "Exanthème subit (HHV-6) : fièvre élevée bien tolérée pendant environ 3 jours, puis défervescence brutale et éruption rosée maculeuse du tronc ; traitement symptomatique ; risque de convulsions fébriles pendant la phase fébrile.",
    SFP, saisie=ordre("Fièvre élevée bien tolérée", "Défervescence", "Éruption rosée du tronc")))
C(Carte("exan-z2-b19", "164-06", "imagerie", "Surveillance du parvovirus B19 pendant la grossesse", "unique", 3,
    "Parvovirus B19 maternel : surveillance échographique de l’anémie fœtale ?",
    ["Vélocité de l’artère cérébrale moyenne"],
    ["Grossesse", "Virus"],
    "Doppler",
    "L’infection maternelle à parvovirus B19 expose à une anémie fœtale avec anasarque fœtoplacentaire : surveillance échographique avec mesure de la vélocité systolique de l’artère cérébrale moyenne ; transfusion in utero si anémie sévère.",
    PILLY, saisie=unique("+Vélocité de l’artère cérébrale moyenne", "Doppler des artères utérines maternelles", "Longueur du col", "Clarté nucale")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("exan-b3-kaw1", "164-03", "complications", "Maladie de Kawasaki : complication", "unique", 2,
    "Fièvre prolongée de l’enfant, chéilite, conjonctivite : complication redoutée ?",
    ["Anévrysmes coronaires"],
    ["Enfant", "Éruption"],
    "Complication",
    "Exanthème fébrile de l’enfant : orientation selon l’âge, le statut vaccinal, le contage, la topographie et les signes associés ; éliminer d’abord un purpura fulminans (céphalosporine de 3e génération IM dès le domicile). Maladie de Kawasaki : fièvre ≥ 5 jours, conjonctivite, chéilite, éruption, œdème des extrémités, adénopathie ; risque d’anévrysmes coronaires.",
    SFP, saisie=unique("+Anévrysmes coronaires", "Insuffisance rénale aiguë", "Encéphalite", "Thrombopénie profonde prolongée")))
C(Carte("exan-b3-roug1", "164-03", "signes", "Rougeole : phase d’invasion", "unique", 2,
    "Exanthème précédé de toux, larmoiement et rhinorrhée : diagnostic ?",
    ["Rougeole"],
    ["Enfant", "Fièvre"],
    "Invasion",
    "Rougeole : incubation 10-12 jours, phase d’invasion avec fièvre, catarrhe oculo-nasal (conjonctivite, rhinite, toux) et signe de Köplik, puis éruption descendante débutant derrière les oreilles ; altération de l’état général ; déclaration obligatoire.",
    PILLY, saisie=unique("+Rougeole", "Exanthème subit", "Mégalérythème épidémique", "Scarlatine streptococcique")))
C(Carte("exan-b3-purp1", "164-03", "prises-en-charge", "Purpura fulminans : premier geste", "unique", 1,
    "Fièvre et purpura extensif chez l’enfant à domicile : premier geste ?",
    ["Ceftriaxone IM immédiate"],
    ["Enfant", "Urgence"],
    "Domicile",
    "Devant tout purpura fébrile avec au moins un élément nécrotique ou ecchymotique de diamètre ≥ 3 mm : injection immédiate de céphalosporine de 3e génération (ceftriaxone IM ou IV) dès le domicile, puis transfert médicalisé ; ne pas attendre de prélèvement.",
    SFP, saisie=unique("+Ceftriaxone IM immédiate", "Hémocultures puis attendre", "Paracétamol et surveillance", "Ponction lombaire au cabinet")))
C(Carte("exan-b3-mni1", "164-08", "signes", "Mononucléose : éruption sous amoxicilline", "truefalse", 2,
    "Mononucléose et amoxicilline : vrai ou faux ?",
    ["Vrai/Faux"],
    ["EBV", "Éruption"],
    "Éruption",
    "Mononucléose infectieuse (EBV) : angine, adénopathies, splénomégalie, asthénie ; éruption maculopapuleuse érythémateuse rare spontanément mais quasi constante après amoxicilline, sans allergie vraie (pas de contre-indication ultérieure). Complications : obstruction des voies aériennes, rupture splénique, cytopénies auto-immunes.",
    PILLY, saisie=vrai_faux("V Éruption fréquente après amoxicilline | Éruption rare après amoxicilline", "V Ne traduit pas une allergie vraie | Traduit une allergie à la pénicilline", "V Splénomégalie possible | Rate de taille normale en général")))
C(Carte("exan-b3-mni2", "164-08", "complications", "Mononucléose : obstruction", "unique", 2,
    "Mononucléose avec angine obstructive et dyspnée : traitement ?",
    ["Corticothérapie"],
    ["EBV", "Angine"],
    "Obstruction",
    "Mononucléose infectieuse : complications rares mais graves, obstruction des voies aériennes par hypertrophie amygdalienne (corticothérapie), rupture splénique, anémie hémolytique, thrombopénie auto-immune, atteinte neurologique. Pas d’amoxicilline (éruption).",
    PILLY, saisie=unique("+Corticothérapie", "Amoxicilline intraveineuse", "Aciclovir oral", "Amygdalectomie en urgence d’emblée")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("exan-c3-var1", "164-11", "complications", "Varicelle : surinfection grave", "unique", 2,
    "Varicelle, fièvre persistante au-delà de 4 jours : complication à rechercher ?",
    ["Surinfection à streptocoque A"],
    ["Varicelle", "Fièvre"],
    "Recherche",
    "Varicelle de l’enfant : éruption vésiculeuse prurigineuse en plusieurs poussées, éléments d’âges différents, cuir chevelu et muqueuses ; la surinfection cutanée bactérienne est la complication la plus fréquente ; une fièvre persistante ou réapparaissant doit faire chercher une surinfection grave à streptocoque A (dermohypodermite, fasciite), favorisée par les AINS ; ongles courts, douche quotidienne, paracétamol.",
    SFP, saisie=unique("+Surinfection à streptocoque A", "Encéphalite herpétique nécrosante temporale", "Pneumopathie à pneumocoque", "Hépatite fulminante à varicelle-zona")))
C(Carte("exan-c3-reye1", "164-11", "medicaments", "Varicelle : aspirine", "unique", 2,
    "Varicelle de l’enfant : risque de l’aspirine ?",
    ["Syndrome de Reye"],
    ["Varicelle", "Enfant"],
    "Risque",
    "Varicelle de l’enfant : paracétamol pour la fièvre ; AINS contre-indiqués (surinfections graves à streptocoque) ; aspirine contre-indiquée (syndrome de Reye : encéphalopathie et atteinte hépatique) ; pas de talc ni de pommade ; antihistaminique sédatif si prurit.",
    SFP, saisie=unique("+Syndrome de Reye", "Fasciite nécrosante d’origine virale", "Thrombopénie auto-immune isolée", "Allergie croisée aux bêtalactamines")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("exan-f3-roug1", "164-03", "signes", "Rougeole : phase d’invasion", "multiple", 2,
    "Rougeole : signes de la phase d’invasion ?",
    ["Signe de Köplik", "Conjonctivite", "Toux"],
    ["Éruption", "Virus"],
    "Invasion",
    "Orientation devant un exanthème fébrile de l’enfant : âge, statut vaccinal, contage, chronologie, aspect de l’éruption, signes associés ; rougeole : phase d’invasion (catarrhe oculo-nasal, toux, fièvre, signe de Köplik), puis éruption maculo-papuleuse descendante débutant derrière les oreilles ; Kawasaki : fièvre ≥ 5 jours, conjonctivite, chéilite, œdème des extrémités.",
    SFP, saisie=multiple("+Signe de Köplik", "+Conjonctivite", "+Toux", "Adénopathies occipitales isolées", "Langue framboisée")))
C(Carte("exan-f3-meg1", "164-06", "signes", "Mégalérythème : éruption", "unique", 2,
    "Mégalérythème épidémique : aspect de l’éruption des membres ?",
    ["Réticulée en dentelle"],
    ["Éruption", "Virus"],
    "Aspect",
    "Mégalérythème épidémique (parvovirus B19, 5e maladie) : enfant d’âge scolaire, peu fébrile, joues souffletées puis éruption maculeuse réticulée « en dentelle » ou en guirlandes des membres, fluctuante (chaleur, soleil) ; complications : érythroblastopénie aiguë (drépanocytose, sphérocytose), arthrites de l’adulte, anasarque fœtale.",
    PILLY, saisie=unique("+Réticulée en dentelle", "Vésiculeuse en bouquets", "Purpurique déclive", "Squameuse en collerette")))
C(Carte("exan-f3-hhv1", "164-07", "germes", "Exanthème subit : diagnostic", "unique", 2,
    "Exanthème subit : examen complémentaire nécessaire ?",
    ["Aucun, diagnostic clinique"],
    ["Nourrisson", "Virus"],
    "Démarche",
    "Exanthème subit (roséole infantile, HHV-6, plus rarement HHV-7) : nourrisson de 6 mois à 2 ans, fièvre élevée isolée pendant 3 jours puis éruption roséoliforme fugace à la défervescence ; convulsions fébriles possibles ; diagnostic clinique, aucun examen nécessaire ; traitement symptomatique.",
    PILLY, saisie=unique("+Aucun, diagnostic clinique", "Sérologie HHV-6 d’emblée", "Ponction lombaire", "PCR sanguine en urgence")))
C(Carte("exan-f3-grav1", "164-02", "signes", "Exanthème grave : signes cutanés", "match", 2,
    "Signe cutané grave et diagnostic : appariez.",
    ["Appariement"],
    ["Enfant", "Éruption"],
    "Gravité",
    "Exanthèmes fébriles de l’enfant : signes de gravité : purpura extensif ou nécrotique (purpura fulminans : ceftriaxone immédiate), érythrodermie avec décollement (épidermolyse staphylococcique, nécrolyse épidermique toxique : signe de Nikolsky), atteinte muqueuse (Stevens-Johnson), choc toxique (érythème diffus, hypotension), signes neurologiques.",
    SFP, saisie=appariement(("Élément purpurique nécrotique de plus de 3 mm", "Purpura fulminans"), ("Décollement cutané avec érosions muqueuses", "Nécrolyse épidermique toxique"), ("Érythème diffus et hypotension", "Choc toxique"))))

# --- couverture 2026-12 (vague 40) ---
C(Carte("exan-h3-var1", "164-11", "complications", "Varicelle : complications", "truefalse", 2,
    "Varicelle de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Vésicule"],
    "Complications",
    "Varicelle : éruption vésiculeuse prurigineuse en plusieurs poussées ; la surinfection cutanée bactérienne est la complication la plus fréquente ; une fièvre réapparaissant doit faire chercher une surinfection grave à streptocoque A ; soins locaux, ongles courts, antihistaminique sédatif si prurit ; AINS contre-indiqués.",
    SFP, saisie=vrai_faux("V Surinfection cutanée : complication la plus fréquente | Pneumopathie : complication la plus fréquente", "V Fièvre réapparue : chercher un streptocoque A | Fièvre réapparue : évolution habituelle", "F Éruption en une poussée | Éruption en plusieurs poussées")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("exan-k3-mni1", "164-08", "maladies", "Mononucléose infectieuse", "truefalse", 2,
    "Angine à EBV de l’adulte jeune, éruption et rate : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Virus", "Gorge"],
    "EBV",
    "Mononucléose (EBV) de l’adulte jeune : angine, polyadénopathie cervicale, splénomégalie, asthénie ; éruption maculopapuleuse rare spontanément mais quasi constante après amoxicilline (pas de contre-indication ultérieure) ; complications : rupture splénique (éviter les sports de contact), obstruction des voies aériennes par hypertrophie amygdalienne, cytopénies auto-immunes, hépatite.",
    PILLY, saisie=vrai_faux("V Éruption fréquente sous amoxicilline | Éruption rare sous amoxicilline", "V Risque de rupture splénique | Rate de taille normale en règle", "F Amoxicilline contre-indiquée à vie ensuite | Pas de contre-indication ultérieure")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("exan-l3-ori1", "164-03", "maladies", "Exanthème fébrile de l’enfant : orientation", "match", 2,
    "Associer chaque exanthème fébrile de l’enfant à son élément clé",
    ["Appariement"],
    ["Enfant", "Peau"],
    "Orientation",
    "Orientation devant un exanthème fébrile de l’enfant : rougeole (catarrhe oculo-nasal, éruption descendante débutant derrière les oreilles) ; Kawasaki (fièvre ≥ 5 jours + conjonctivite bilatérale non exsudative) ; purpura fulminans (purpura extensif avec altération de l’état général : céphalosporine de 3e génération IM ou IV dès le domicile) ; mononucléose (éruption après amoxicilline avec angine).",
    SFP, saisie=appariement(("Rougeole", "Catarrhe oculo-nasal"), ("Kawasaki", "Fièvre ≥ 5 jours"), ("Purpura fulminans", "Céphalosporine de 3e génération"), ("Mononucléose", "Éruption sous amoxicilline"))))
C(Carte("exan-l3-b19", "164-06", "complications", "Parvovirus B19", "truefalse", 2,
    "Mégalérythème épidémique (parvovirus B19) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Joues", "Virus"],
    "Parvovirus",
    "Mégalérythème épidémique : érythème souffleté des joues puis éruption en guirlandes ; arthralgies et arthrites de l’adulte ; érythroblastopénie aiguë grave chez les patients atteints d’hémolyse chronique (drépanocytose) ; l’infection maternelle expose à une anémie fœtale avec anasarque fœtoplacentaire, surveillée par échographie avec mesure de la vélocité systolique de l’artère cérébrale moyenne ; transfusion in utero si anémie sévère.",
    SFP, saisie=vrai_faux("V Anasarque fœtale par anémie | Anasarque fœtale par cardiopathie", "V Érythroblastopénie si hémolyse chronique | Polyglobulie si hémolyse chronique", "F Anémie fœtale traitée par antiviral | Anémie fœtale sévère traitée par transfusion in utero")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("exan-m3-ros1", "164-07", "maladies", "Exanthème subit", "truefalse", 2,
    "Exanthème subit (roséole) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nourrisson", "Fièvre"],
    "Roséole",
    "Exanthème subit (HHV-6, plus rarement HHV-7) : nourrisson de 6 mois à 2 ans, fièvre élevée bien tolérée pendant environ 3 jours puis défervescence brutale et éruption maculeuse rosée du tronc, fugace ; risque de convulsions fébriles pendant la phase fébrile ; aucun examen nécessaire ; traitement symptomatique.",
    SFP, saisie=vrai_faux("V Éruption à la défervescence | Éruption au pic fébrile", "V HHV-6 | Parvovirus B19", "F Examens biologiques nécessaires | Diagnostic clinique")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("exan-o3-sub1", "164-07", "maladies", "Exanthème subit", "truefalse", 2,
    "Roséole infantile : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nourrisson", "Fièvre"],
    "Exanthème subit",
    "Exanthème subit (roséole) : nourrisson de 6 mois à 2 ans, HHV-6 (plus rarement HHV-7) ; fièvre élevée bien tolérée pendant environ 3 jours, puis défervescence brutale avec apparition d’une éruption maculopapuleuse rose pâle du tronc, fugace ; risque de convulsions fébriles pendant la phase fébrile ; traitement symptomatique.",
    SFP, saisie=vrai_faux("V Éruption à la défervescence | Éruption au début de la fièvre", "V HHV-6 | Parvovirus B19", "F Fièvre mal tolérée | Fièvre bien tolérée")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("exan-q3-hh71", "164-07", "etiologies", "Exanthème subit : virus", "unique", 2,
    "Exanthème subit : autre virus possible que HHV-6 ?",
    ["HHV-7"],
    ["Nourrisson", "Virus"],
    "Virus",
    "Exanthème subit (roséole) : nourrisson de 6 mois à 2 ans, fièvre élevée 3 jours puis défervescence brutale avec apparition d’une éruption maculopapuleuse rose pâle du tronc ; HHV-6, plus rarement HHV-7 ; risque de convulsions fébriles ; traitement symptomatique.",
    SFP, saisie=unique("+HHV-7", "EBV", "Parvovirus B19", "Virus de la rougeole")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("exan-ov1-roug", "164-04", "germes", "Köplik puis exanthème", "unique", 3,
    "Fièvre, catarrhe oculo-nasal, signe de Köplik puis exanthème descendant : agent ?",
    ["Virus de la rougeole"],
    ["Morbilliforme", "Paramyxovirus"],
    "Pathognomonique",
    "Rougeole (paramyxovirus) : incubation 10 à 12 jours, phase d’invasion (fièvre, catarrhe oculo-nasal, toux, signe de Köplik pathognomonique), puis exanthème maculo-papuleux descendant débutant derrière les oreilles ; contagiosité de 5 jours avant à 5 jours après l’éruption ; déclaration obligatoire ; prévention par le vaccin ROR (2 doses, à 12 mois et à 16-18 mois).",
    PILLY, saisie=unique("+Virus de la rougeole", "Parvovirus B19", "HHV-6", "Virus de la rubéole")))
C(Carte("exan-ov1-vzv", "164-11", "signes", "Varicelle : lésion élémentaire", "unique", 3,
    "Varicelle : aspect caractéristique de l’éruption ?",
    ["Éruption vésiculeuse"],
    ["Gouttes de rosée", "Poussées successives"],
    "Lésion élémentaire",
    "Varicelle : éruption vésiculeuse prurigineuse (vésicules en gouttes de rosée sur fond érythémateux), débutant au cuir chevelu et au tronc, évoluant en croûtes, en plusieurs poussées coexistant à des stades différents, avec atteinte muqueuse ; contagiosité de 2 jours avant l’éruption jusqu’à la phase croûteuse ; complication la plus fréquente : surinfection cutanée.",
    PILLY, saisie=unique("+Éruption vésiculeuse", "Éruption pustuleuse", "Éruption bulleuse", "Purpura pétéchial des extrémités")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-164-01", "164-01", "signes", "Éruptions fébriles", "unique", 4,
    "Rougeole : comment progresse l’éruption ?",
    ["De la tête aux pieds"],
    ["Débute derrière les oreilles", "3 à 4 jours"],
    "Sémiologie",
    "Débute derrière les oreilles et au visage, descend en 3-4 jours.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+De la tête aux pieds", "Des pieds à la tête", "Du ventre vers le dos", "Sur un dermatome")))
C(Carte("v70-164-02", "164-05", "sante-publique", "Rubéole", "unique", 5,
    "Rubéole pendant la grossesse : période la plus dangereuse pour le fœtus ?",
    ["Avant 12 SA"],
    ["Cœur, œil, oreille", "Embryopathie"],
    "Délai",
    "Avant 12 SA, transmission et malformations dépassent 80 %.",
    ("CMIT · E. Pilly, ECN Pilly, item 164", "https://www.infectiologie.com"), saisie=unique("+Avant 12 SA", "Après 30 SA", "Pendant l’accouchement", "Au 9e mois")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-164-03", "164-09", "signes", "Scarlatine", "unique", 6,
    "Scarlatine : lignes rouge foncé au pli du coude, quel signe ?",
    ["Signe de Pastia"],
    ["Ne s’efface pas", "Plis de flexion"],
    "Sémiologie",
    "Pétéchies linéaires des plis, typiques de l’exanthème scarlatineux.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Signe de Pastia", "Signe de Köplik", "Signe de Forchheimer", "Signe de Hutchinson")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-164-04", "164-01", "signes", "Exanthèmes de l’enfant", "unique", 5,
    "Éruption bulleuse des mains, des pieds et de la bouche : quel virus ?",
    ["Coxsackie"],
    ["Enfant de moins de 5 ans", "Été-automne"],
    "Microbiologie",
    "Une perte d’ongles peut survenir un mois après.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Coxsackie", "Rougeole", "Rubéole", "Parvovirus")))
C(Carte("v70-164-05", "164-01", "signes", "Exanthèmes de l’enfant", "unique", 6,
    "Éruption en guirlandes des joues et du tronc : quelle maladie ?",
    ["Mégalérythème"],
    ["Parvovirus B19", "Peu de fièvre"],
    "Sémiologie",
    "Aussi appelé cinquième maladie.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Mégalérythème", "Varicelle", "Scarlatine", "Roséole")))
C(Carte("v70-164-06", "164-02", "signes", "Exanthème fébrile", "unique", 7,
    "Enfant fébrile, éruption, œdème des mains, conjonctivite : quelle urgence cardiaque ?",
    ["Kawasaki"],
    ["Fièvre ≥ 5 jours", "Anévrisme coronaire"],
    "Sémiologie",
    "Immunoglobulines avant J10.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Kawasaki", "Rhumatisme articulaire", "Myocardite toxique", "Endocardite")))
C(Carte("v70-164-07", "164-05", "signes", "Rubéole", "unique", 6,
    "Rubéole : combien de temps dure l’éruption ?",
    ["3 jours"],
    ["Discrète, sans desquamation", "Fièvre modérée"],
    "Durée",
    "Asymptomatique une fois sur deux.",
    ("CMIT · E. Pilly, ECN Pilly, item 164", "https://www.infectiologie.com"), saisie=unique("+3 jours", "1 heure", "10 jours", "3 semaines")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-164-08", "164-02", "mecanismes", "Exanthème fébrile", "unique", 8,
    "Fièvre, érythrodermie, choc chez une adolescente sous tampon : quelle toxine ?",
    ["Toxine TSST-1"],
    ["Superantigène", "Staphylocoque doré"],
    "Mécanisme",
    "Retirer le tampon, antibiotique avec clindamycine.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Toxine TSST-1", "Toxine tétanique", "Toxine botulique", "Toxine cholérique")))
C(Carte("v70-164-09", "164-05", "complications", "Rubéole", "unique", 7,
    "Rubéole congénitale : jusqu’à quel âge l’enfant est-il contagieux ?",
    ["1 an environ"],
    ["Virus dans la gorge et les urines", "Isolement"],
    "Repère",
    "Éviter le contact avec une femme enceinte non immune.",
    ("CMIT · E. Pilly, ECN Pilly, item 164", "https://www.infectiologie.com"), saisie=unique("+1 an environ", "3 semaines", "10 ans", "1 mois")))
C(Carte("v70-164-10", "164-09", "signes", "Scarlatine", "unique", 6,
    "Scarlatine : quelle zone du visage est épargnée ?",
    ["Pourtour de la bouche"],
    ["Joues rouges", "Peau granuleuse"],
    "Sémiologie",
    "Le masque scarlatineux contraste avec la pâleur péribuccale.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Pourtour de la bouche", "Paupières", "Joues", "Oreilles")))
C(Carte("v70-164-11", "164-10", "signes", "Maladie de Kawasaki", "unique", 7,
    "Kawasaki incomplet : à quel âge y penser le plus ?",
    ["Avant 6 mois"],
    ["Fièvre prolongée sans foyer", "Risque coronaire élevé"],
    "Repère",
    "Devant une fièvre de 7 jours, demander une échographie cardiaque.",
    ("AHA · Diagnosis, treatment and long-term management of Kawasaki disease, Circulation 2017", "https://doi.org/10.1161/CIR.0000000000000484"), saisie=unique("+Avant 6 mois", "Entre 8 et 12 ans", "Vers 5 ans", "Après 20 ans")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-164-12", "164-02", "signes", "Exanthèmes fébriles", "unique", 7,
    "Exanthème avec atteinte de deux muqueuses et décollement : quel diagnostic ?",
    ["Syndrome de Stevens-Johnson"],
    ["Médicament récent", "Moins de 10 % de surface"],
    "Sémiologie",
    "Avis en centre de référence.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Syndrome de Stevens-Johnson", "Roséole", "Mégalérythème", "Rubéole")))
C(Carte("v71-164-01", "164-09", "prises-en-charge", "Scarlatine et école", "unique", 4,
    "Scarlatine : quelle durée d’éviction après le début de l’antibiotique ?",
    ["2 jours"],
    ["Collectivité", "Amoxicilline"],
    "Durée",
    "Éviction jusqu’à 48 heures après le début de l’antibiothérapie (amoxicilline 6 jours).",
    ("HCSP, 2012", "https://www.hcsp.fr/"), saisie=unique("+2 jours", "10 jours", "3 semaines", "Aucune")))
C(Carte("v71-164-02", "164-01", "maladies", "Fièvre puis boutons", "unique", 3,
    "Quelle éruption du bébé apparaît quand la fièvre tombe ?",
    ["Exanthème subit"],
    ["Trois jours à 39-40 °C", "Roséole"],
    "Éruption",
    "Elle disparaît en un ou deux jours. Convulsions fébriles possibles avant.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Exanthème subit", "Rougeole", "Scarlatine", "Varicelle")))
C(Carte("v71-164-03", "164-01", "maladies", "Joues giflées", "unique", 4,
    "Quelle maladie de l’enfant donne des joues rouges puis une dentelle sur les bras ?",
    ["Mégalérythème"],
    ["Parvovirus B19", "Femme enceinte à prévenir"],
    "Maladie",
    "Risque d’anasarque fœtale et de crise érythroblastopénique chez le drépanocytaire.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Mégalérythème", "Roséole", "Scarlatine", "Impétigo")))
C(Carte("v71-164-04", "164-01", "signes", "Peau qui râpe", "unique", 4,
    "Éruption rouge et râpeuse, sans intervalle de peau saine : quel type ?",
    ["Scarlatiniforme"],
    ["Plis de flexion", "Langue framboisée"],
    "Type",
    "La peau pèle ensuite aux doigts et aux orteils.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Scarlatiniforme", "Morbilliforme", "Roséoliforme", "Vésiculeuse")))
C(Carte("v71-164-05", "164-01", "signes", "Trajet de la rougeole", "unique", 4,
    "Où débute l’éruption de la rougeole avant de descendre ?",
    ["Derrière les oreilles"],
    ["Descend en trois jours", "Köplik avant"],
    "Point de départ",
    "Elle suit un catarrhe intense : yeux rouges, nez qui coule, toux.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Derrière les oreilles", "Sur les pieds", "Dans le dos", "Aux plis des coudes")))
C(Carte("v71-164-06", "164-01", "germes", "Voile du palais vésiculeux", "unique", 4,
    "Quel virus donne herpangine et myocardite du nourrisson ?",
    ["Coxsackie"],
    ["Entérovirus", "Été"],
    "Virus",
    "Il cause aussi le syndrome pieds-mains-bouche.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Coxsackie", "Parvovirus", "Rotavirus", "Papillomavirus")))
C(Carte("v71-164-07", "164-10", "signes", "Un nourrisson fébrile sans tableau net", "unique", 5,
    "Fièvre de sept jours, peu de signes : à quel âge craindre un Kawasaki incomplet ?",
    ["Avant 6 mois"],
    ["Anévrismes plus fréquents", "Échographie cardiaque large"],
    "Âge",
    "La CRP et les plaquettes aident au diagnostic.",
    ("AHA · Diagnosis, treatment and long-term management of Kawasaki disease, Circulation 2017", "https://doi.org/10.1161/CIR.0000000000000484"), saisie=unique("+Avant 6 mois", "Entre 5 et 8 ans", "Entre 9 et 12 ans", "Après 15 ans")))
C(Carte("v71-164-08", "164-08", "maladies", "Un exanthème trompeur", "unique", 2,
    "Étudiant avec grosses amygdales, rash au 3e jour d’un antibiotique : quelle infection ?",
    ["Mononucléose infectieuse"],
    ["EBV", "Splénomégalie"],
    "Infection",
    "L’éruption ne prouve pas une allergie.",
    ("CMIT · E. Pilly, ECN Pilly, item 164", "https://www.infectiologie.com"), saisie=unique("+Mononucléose infectieuse", "Allergie vraie à la pénicilline", "Scarlatine", "Infection à parvovirus")))
C(Carte("v71-164-09", "164-08", "medicaments", "Gorge qui se ferme", "unique", 4,
    "EBV et amygdales qui se touchent, tirage : quel traitement médicamenteux ?",
    ["Corticothérapie"],
    ["Cure brève", "Surveillance en milieu ORL"],
    "Traitement",
    "Elle est réservée aux formes compliquées.",
    ("CMIT · E. Pilly, ECN Pilly, item 164", "https://www.infectiologie.com"), saisie=unique("+Corticothérapie", "Aciclovir par voie intraveineuse", "Amoxicilline à forte dose", "Immunoglobulines polyvalentes")))
C(Carte("v71-164-10", "164-07", "maladies", "La fièvre tombe, les taches sortent", "unique", 1,
    "Neuf mois, 40 °C trois jours, puis taches rose pâle du tronc : quel diagnostic ?",
    ["Exanthème subit"],
    ["HHV-6", "Avant deux ans"],
    "Diagnostic",
    "La roséole en est l’autre nom.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Exanthème subit", "Rougeole", "Scarlatine", "Mégalérythème")))
C(Carte("v71-164-11", "164-07", "complications", "La montée trop rapide", "unique", 1,
    "Roséole à la phase thermique : quelle complication neurologique est classique ?",
    ["Convulsions fébriles"],
    ["Bénignes", "Un enfant sur dix"],
    "Complication",
    "Elles sont généralement brèves et bénignes.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Convulsions fébriles", "Hydrocéphalie", "Paralysie faciale", "Chorée")))
C(Carte("v71-164-12", "164-07", "biologie", "Ne rien demander", "unique", 1,
    "Roséole typique chez un bébé souriant : quel bilan ?",
    ["Aucun, diagnostic clinique"],
    ["Bébé en bon état", "Rassurer"],
    "Bilan",
    "Les parents sont rassurés, sans traitement.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Aucun, diagnostic clinique", "PCR HHV-6 systématique", "Ponction lombaire", "Hémocultures répétées")))
C(Carte("v71-164-13", "164-07", "germes", "Le cousin du virus", "unique", 3,
    "Seconde roséole chez le même enfant : quel autre herpèsvirus est possible ?",
    ["HHV-7"],
    ["Bêta-herpèsvirus", "Primo-infection plus tardive"],
    "Virus",
    "La primo-infection survient un peu plus tard.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+HHV-7", "HHV-8", "CMV", "EBV")))
C(Carte("v71-164-14", "164-04", "germes", "Contagieux avant les taches", "unique", 1,
    "Toux, yeux rouges et éruption qui part de derrière les oreilles : quel agent ?",
    ["Virus de la rougeole"],
    ["Paramyxovirus", "Vaccin ROR"],
    "Agent",
    "Un malade contamine 15 à 20 personnes non immunisées.",
    ("CMIT · E. Pilly, ECN Pilly, item 164", "https://www.infectiologie.com"), saisie=unique("+Virus de la rougeole", "Parvovirus B19", "Herpèsvirus 6", "Streptocoque A")))
C(Carte("v71-164-15", "164-04", "signes", "Avant l’éruption", "unique", 1,
    "Muqueuse buccale, veille d’une éruption : que voit-on dans la rougeole ?",
    ["Taches blanches sur les joues"],
    ["Signe de Köplik", "Fugace"],
    "Aspect",
    "Elles disparaissent quand l’éruption se généralise.",
    ("CMIT · E. Pilly, ECN Pilly, item 164", "https://www.infectiologie.com"), saisie=unique("+Taches blanches sur les joues", "Langue framboisée luisante", "Vésicules du palais", "Ulcères des lèvres")))
C(Carte("v71-164-16", "164-06", "imagerie", "Un doppler dans le crâne du fœtus", "unique", 3,
    "Institutrice enceinte de 20 SA, parvovirus confirmé : que mesure le doppler chaque semaine ?",
    ["Vélocité de l’artère cérébrale moyenne"],
    ["Pic systolique élevé si anémie", "Transfusion in utero possible"],
    "Mesure",
    "Un pic élevé fait discuter une transfusion in utero.",
    ("CMIT · E. Pilly, ECN Pilly, item 164", "https://www.infectiologie.com"), saisie=unique("+Vélocité de l’artère cérébrale moyenne", "Index de résistance de l’artère utérine", "Débit de l’aorte maternelle", "Longueur du col")))
C(Carte("v71-164-17", "164-06", "signes", "Des arabesques sur les bras", "unique", 1,
    "Joues rouges chez un écolier, puis cuisses et bras : quel dessin prend l’éruption ?",
    ["Réticulée en dentelle"],
    ["Réapparition au soleil ou à l’effort", "Contagion terminée à ce stade"],
    "Aspect",
    "Elle réapparaît à la chaleur ou à l’effort.",
    ("CMIT · E. Pilly, ECN Pilly, item 164", "https://www.infectiologie.com"), saisie=unique("+Réticulée en dentelle", "Vésiculeuse en bouquet", "Purpurique et infiltrée", "Scarlatiniforme sans intervalle de peau saine")))
C(Carte("v71-164-18", "164-03", "maladies", "Cinq jours, cinq signes", "unique", 1,
    "Trois ans, 39,5 °C depuis six jours, lèvres fissurées, mains gonflées : quel diagnostic ?",
    ["Maladie de Kawasaki"],
    ["Immunoglobulines et aspirine", "Échographie du cœur"],
    "Diagnostic",
    "On donne immunoglobulines et aspirine.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Maladie de Kawasaki", "Scarlatine", "Mégalérythème", "Varicelle")))
C(Carte("v71-164-19", "164-03", "maladies", "Des ganglions derrière la tête", "unique", 2,
    "Éruption pâle de trois jours, ganglions de la nuque, jamais vacciné : quel diagnostic ?",
    ["Rubéole"],
    ["Danger pour la femme enceinte", "ROR"],
    "Diagnostic",
    "Elle menace le fœtus d’une femme non immunisée.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Rubéole", "Roséole", "Scarlatine", "Mégalérythème")))
C(Carte("v71-164-20", "164-03", "signes", "Appuyer un verre", "unique", 1,
    "Enfant fébrile couvert de taches : quel aspect impose l’urgence absolue ?",
    ["Purpura ne s’effaçant pas"],
    ["Méningocoque", "Dévêtir complètement"],
    "Signe",
    "On déshabille entièrement tout enfant fébrile.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Purpura ne s’effaçant pas", "Papules prurigineuses", "Vésicules groupées", "Joues souffletées")))
C(Carte("v71-164-21", "164-03", "complications", "Le cœur après la fièvre", "unique", 1,
    "Vascularite de l’enfant traitée au douzième jour, trop tard : quelle lésion chercher à l’échographie ?",
    ["Anévrysmes coronaires"],
    ["Immunoglobulines avant J10", "Aspirine prolongée"],
    "Complication",
    "Les immunoglobulines avant J10 en réduisent le risque.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Anévrysmes coronaires", "Sténose aortique", "Communication interatriale", "Végétations mitrales")))
C(Carte("v71-164-22", "164-03", "maladies", "Le nez, les yeux, puis la peau", "unique", 1,
    "Catarrhe oculonasal, points blancs des joues, éruption descendante : quelle maladie ?",
    ["Rougeole"],
    ["Signe de Koplik", "Déclaration obligatoire"],
    "Diagnostic",
    "Elle est à déclaration obligatoire.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Rougeole", "Rubéole", "Scarlatine", "Roséole")))
C(Carte("v71-164-23", "164-03", "medicaments", "Avant l’ambulance", "unique", 1,
    "Cabinet de ville, taches violettes qui s’étendent à vue d’œil, enfant gris : quelle injection ?",
    ["Ceftriaxone IM immédiate"],
    ["50 mg/kg, sans dépasser 1 g", "Appel du 15 en parallèle"],
    "Geste",
    "On appelle le 15 en parallèle.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Ceftriaxone IM immédiate", "Corticoïde IM puis sortie", "Adrénaline SC", "Vaccin méningocoque")))
C(Carte("v71-164-24", "164-02", "prises-en-charge", "Une seringue avant l’ambulance", "unique", 1,
    "Médecin au domicile, enfant fébrile, tache purpurique qui s’étend : que faire avant le transfert ?",
    ["Ceftriaxone IV ou IM immédiate"],
    ["Appel du 15", "Remplissage ensuite"],
    "Geste",
    "On appelle le 15 et on injecte sans attendre.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Ceftriaxone IV ou IM immédiate", "Amoxicilline orale", "Ponction lombaire à domicile", "Paracétamol et surveillance")))
C(Carte("v71-164-25", "164-02", "signes", "La tache qui ne s’efface pas", "unique", 1,
    "Parmi les taches d’un enfant fébrile : laquelle fait injecter la ceftriaxone sur-le-champ ?",
    ["Purpura nécrotique"],
    ["Extension rapide", "Persiste sous le verre"],
    "Signe",
    "Il persiste sous le verre et s’étend vite.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Purpura nécrotique", "Érythème morbilliforme", "Vésicule croûteuse", "Papule ortiée")))
C(Carte("v71-164-26", "164-02", "seuils", "Une mesure au double décimètre", "unique", 2,
    "Fièvre et taches ecchymotiques : à partir de quel diamètre parler de purpura fulminans ?",
    ["Plus de 3 mm"],
    ["Un seul élément suffit", "Contour à tracer au stylo"],
    "Taille",
    "Un seul élément de cette taille suffit.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Plus de 3 mm", "Plus de 0,5 mm", "Plus de 2 cm", "Plus de 5 cm")))
C(Carte("v71-164-27", "164-02", "maladies", "Cinq jours de fièvre, des lèvres rouges", "unique", 1,
    "Bambin irritable, chéilite, gros ganglion du cou, cinq jours à 39 °C : quelle vascularite ?",
    ["Kawasaki"],
    ["Immunoglobulines et aspirine", "Anévrismes coronaires"],
    "Maladie",
    "Le risque est l’anévrisme coronaire.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Kawasaki", "Purpura rhumatoïde", "Takayasu", "Périartérite noueuse")))
C(Carte("v71-164-28", "164-02", "germes", "Une toxine de staphylocoque", "unique", 3,
    "Règles, rash scarlatiniforme, collapsus et confusion : quelle toxine de Staphylococcus aureus ?",
    ["TSST-1"],
    ["Superantigène", "Desquamation des paumes ensuite"],
    "Toxine",
    "C’est un superantigène.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+TSST-1", "Leucocidine PVL", "Exfoliatine A", "Toxine érythrogène")))
C(Carte("v71-164-29", "164-05", "signes", "Les ganglions de la rubéole", "unique", 1,
    "Éruption pâle et fugace de rubéole : quelles adénopathies palper ?",
    ["Occipitales et cervicales postérieures"],
    ["Avant l’éruption", "Persistent plusieurs semaines"],
    "Adénopathies",
    "Elles précèdent l’éruption d’environ une semaine.",
    ("CMIT · E. Pilly, ECN Pilly, item 164", "https://www.infectiologie.com"), saisie=unique("+Occipitales et cervicales postérieures", "Axillaires et épitrochléennes", "Inguinales et poplitées", "Sus-claviculaires et hilaires")))
C(Carte("v71-164-30", "164-05", "seuils", "Le moment le plus fragile", "unique", 2,
    "Embryopathie rubéolique : à quel terme l’infection maternelle est-elle la plus grave ?",
    ["Avant 12 SA"],
    ["Cœur, œil, oreille", "Risque malformatif majeur"],
    "Terme",
    "Après 18 SA, le risque devient très faible.",
    ("CMIT · E. Pilly, ECN Pilly, item 164", "https://www.infectiologie.com"), saisie=unique("+Avant 12 SA", "Après 36 SA", "Entre 24 et 28 SA", "Pendant le travail")))
C(Carte("v71-164-31", "164-05", "seuils", "Un bébé longtemps contagieux", "unique", 3,
    "Rubéole in utero : combien de temps le nouveau-né excrète-t-il le virus ?",
    ["1 an environ"],
    ["Virus dans les urines et la gorge", "Éviter les femmes enceintes"],
    "Durée",
    "Des précautions sont prises à chaque hospitalisation.",
    ("CMIT · E. Pilly, ECN Pilly, item 164", "https://www.infectiologie.com"), saisie=unique("+1 an environ", "1 semaine environ", "5 ans environ", "10 jours environ")))
C(Carte("v71-164-32", "164-09", "signes", "Une peau de papier de verre", "unique", 1,
    "Scarlatine : où l’éruption est-elle la plus marquée ?",
    ["Prédominant aux plis"],
    ["Aisselles, coudes, aines", "Peau granitée"],
    "Topographie",
    "La langue devient framboisée vers le sixième jour.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Prédominant aux plis", "Limitée aux paumes", "Limitée au cuir chevelu", "Prédominant aux chevilles")))
C(Carte("v71-164-33", "164-09", "signes", "Des traits dans le coude", "unique", 2,
    "Angine, éruption granitée, stries rouges au creux du bras : quel éponyme ?",
    ["Signe de Pastia"],
    ["Pli de flexion", "Pétéchies alignées"],
    "Éponyme",
    "Ces stries persistent parfois quand le reste s’efface.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Signe de Pastia", "Signe de Koplik", "Signe de Nikolsky", "Signe de Darier")))
C(Carte("v71-164-34", "164-09", "signes", "Un masque autour des lèvres", "unique", 1,
    "Joues écarlates de la scarlatine : quelle région reste pâle ?",
    ["Pourtour de la bouche"],
    ["Contraste avec les joues", "Masque de Filatov"],
    "Région",
    "Les joues donnent un aspect souffleté.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Pourtour de la bouche", "Sommet du front", "Bord des oreilles", "Racine du nez")))
C(Carte("v71-164-35", "164-01", "signes", "Elle descend du visage", "unique", 2,
    "Rougeole : quel type d’éruption ?",
    ["Des maculopapules confluentes"],
    ["Début derrière les oreilles", "Köplik"],
    "Type",
    "Elle s’étend de haut en bas en trois à quatre jours.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Des maculopapules confluentes", "Des vésicules groupées", "Un érythème en nappe", "Des plaques en cocarde")))
C(Carte("v71-164-36", "164-01", "signes", "Presque invisible", "unique", 2,
    "Exanthème roséoliforme : quelle description ?",
    ["Macules pâles bien séparées"],
    ["Fugace", "Tronc"],
    "Description",
    "Le type morbilliforme est plus rouge et confluent par endroits.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Macules pâles bien séparées", "Nappe granitée diffuse", "Vésicules d’âges différents", "Nodules sous-cutanés")))
C(Carte("v71-164-37", "164-01", "signes", "Il va très bien, pourtant", "unique", 1,
    "Parvovirus B19 de l’enfant : quel type d’éruption au visage ?",
    ["Des joues giflées"],
    ["Mégalérythème", "Guirlandes sur les bras"],
    "Aspect",
    "L’éviction scolaire est inutile.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+Des joues giflées", "Un masque lupique", "Des croûtes mélicériques", "Un triangle pâle autour des lèvres")))
C(Carte("v71-164-38", "164-11", "medicaments", "Le sirop à laisser au placard", "unique", 6,
    "Quelle classe favorise les surinfections streptococciques pendant la varicelle ?",
    ["AINS"],
    ["Fasciite nécrosante", "Paracétamol préféré"],
    "Classe",
    "L’aspirine expose en plus au syndrome de Reye.",
    ("Société française de pédiatrie · Référentiel de pédiatrie, item 164", "https://www.sfpediatrie.com"), saisie=unique("+AINS", "Antihistaminiques", "Antiseptiques", "Émollients")))
