"""Item 288 · Pathologie hémorroïdaire."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CDU = ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 288 Pathologie hémorroïdaire", "https://www.snfge.org")
SNFCP = ("SNFCP · Recommandations pour la pratique clinique sur le traitement de la maladie hémorroïdaire (2016)", "https://www.snfcp.org")

LOT = Lot(items=[288], theme={288: "gastro"}, icone={288: "stomach"}, etiquette={288: "Hémorroïdes"})
C = LOT.cartes.append

C(Carte("hemr-definition", "288-01", "maladies", "Définition des hémorroïdes", "truefalse", 1,
    "Hémorroïdes : vrai ou faux ?",
    ["Structures vasculaires normales du canal anal"],
    ["Anatomie", "Maladie"],
    "Définition",
    "Les hémorroïdes sont des structures vasculaires normales du canal anal (plexus hémorroïdaires internes et externes), participant à la continence. On ne parle de maladie hémorroïdaire que lorsqu’elles deviennent symptomatiques (saignement, prolapsus, thrombose, douleur).",
    CDU, saisie=vrai_faux("V Tout le monde a des hémorroïdes | Seule une minorité de personnes a des hémorroïdes", "V Elles participent à la continence | Elles ne participent pas à la continence", "V Seules les symptomatiques sont pathologiques", "F Ce sont des varices rectales | Ce sont des structures vasculaires normales", "F Elles sont pathologiques par nature")))
C(Carte("hemr-frequence", "288-02", "sante-publique", "Fréquence", "single", 3,
    "Place de la maladie hémorroïdaire en proctologie ?",
    ["Première pathologie proctologique"],
    ["Fréquence", "Adultes"],
    "Épidémiologie",
    "La maladie hémorroïdaire est la plus fréquente des pathologies proctologiques ; elle concerne environ un tiers des adultes au cours de la vie, avec un pic entre 45 et 65 ans. Elle est sous-estimée car souvent auto-traitée.",
    CDU, saisie=unique("+Première pathologie proctologique", "Pathologie rare", "Deuxième après la fissure anale", "Surtout pédiatrique")))
C(Carte("hemr-physiopath", "288-03", "mecanismes", "Physiopathologie", "multi", 3,
    "Mécanismes de la maladie hémorroïdaire ?",
    ["Relâchement du soutien, hyperpression, thrombose"],
    ["Ligament", "Effort"],
    "Physiopathologie",
    "Mécanismes : altération du tissu de soutien (fibres musculo-élastiques, ligament de Parks) entraînant un glissement et un prolapsus des coussinets hémorroïdaires, hyperpression intra-anale (efforts de poussée, hypertonie sphinctérienne), dilatation et congestion vasculaire, et thrombose (formation d’un caillot dans un plexus).",
    CDU, saisie=multiple("+Relâchement du tissu de soutien", "+Hyperpression lors des efforts de poussée", "+Congestion vasculaire", "+Thrombose", "Infection bactérienne primitive", "Hypertension portale comme cause principale")))
C(Carte("hemr-int-ext", "288-04", "signes", "Hémorroïdes internes ou externes", "sort", 1,
    "Hémorroïdes internes ou externes ?",
    ["Sous la ligne pectinée : externes"],
    ["Ligne pectinée", "Innervation"],
    "Distinguer",
    "Hémorroïdes internes : au-dessus de la ligne pectinée, sous la muqueuse rectale, peu innervées (indolores) ; manifestations : rectorragies, prolapsus. Hémorroïdes externes : sous la ligne pectinée, sous la peau de la marge anale, innervation somatique (douloureuses) ; manifestation : thrombose hémorroïdaire externe.",
    CDU, saisie=tri("Internes", "Externes", a=["Au-dessus de la ligne pectinée", "Rectorragies indolores", "Prolapsus"], b=["Sous la peau de la marge anale", "Thrombose douloureuse", "Innervation somatique"])))
C(Carte("hemr-thrombose-diag", "288-05", "signes", "Diagnostic de la thrombose externe", "multi", 1,
    "Diagnostic d’une thrombose hémorroïdaire externe ?",
    ["Douleur brutale, tuméfaction bleutée de la marge"],
    ["Inspection", "Clinique"],
    "Thrombose",
    "Thrombose hémorroïdaire externe : douleur anale brutale, permanente, souvent après un effort ou un épisode de constipation ou de diarrhée ; à l’inspection de la marge anale, tuméfaction bleutée, ferme, douloureuse, parfois œdémateuse. Le diagnostic est clinique, à l’inspection ; aucun examen complémentaire n’est nécessaire. Ne pas forcer une anuscopie douloureuse.",
    CDU, saisie=multiple("+Douleur anale brutale", "+Tuméfaction bleutée de la marge anale", "+Diagnostic à l’inspection", "+Survenue après un effort de défécation", "Échographie endoanale", "Fièvre élevée constante")))
C(Carte("hemr-internes", "288-06", "signes", "Manifestations des hémorroïdes internes", "multi", 1,
    "Manifestations les plus fréquentes des hémorroïdes internes ?",
    ["Rectorragies rouges indolores, prolapsus"],
    ["Aspect du saignement", "Cuvette"],
    "Internes",
    "Rectorragies : sang rouge vif, en fin de selle, sur le papier ou éclaboussant la cuvette, indolores, intermittentes. Prolapsus hémorroïdaire à la défécation ou à l’effort, réductible spontanément ou manuellement, ou permanent (classification de Goligher, stades I à IV). Diagnostic par l’examen proctologique avec anuscopie.",
    CDU, saisie=multiple("+Sang rouge en fin de selle", "+Rectorragies indolores", "+Prolapsus à la défécation", "+Diagnostic par anuscopie", "Méléna", "Douleur intense permanente")))
C(Carte("hemr-diff-internes", "288-07", "etiologies", "Diagnostic différentiel des hémorroïdes internes", "multi", 2,
    "Rectorragies attribuées aux hémorroïdes : quand faire une coloscopie ?",
    ["Âge > 50 ans, anémie, ATCD familial"],
    ["Ne pas méconnaître", "Exploration"],
    "Différentiels",
    "Des rectorragies ne doivent être attribuées aux hémorroïdes qu’après élimination d’une autre cause : cancer colorectal ou anal, polype, MICI, fissure anale, rectite. Coloscopie si âge > 45-50 ans, anémie, antécédents personnels ou familiaux de cancer colorectal ou d’adénome, modification du transit, rectorragies atypiques (sang mêlé aux selles) ou persistantes malgré le traitement. Prolapsus : distinguer d’un prolapsus rectal (plis circulaires), d’un polype prolabé ou d’une papille hypertrophique.",
    CDU, saisie=multiple("+Âge supérieur à 50 ans", "+Anémie ferriprive", "+Antécédent familial de cancer colorectal", "+Sang mêlé aux selles", "Rectorragie unique à 25 ans après effort", "Hémorroïdes visibles à l’anuscopie")))
C(Carte("hemr-diff-thrombose", "288-08", "etiologies", "Diagnostic différentiel de la thrombose externe", "match", 3,
    "Associez chaque diagnostic à son élément distinctif.",
    ["Abcès anal → induration rouge fébrile"],
    ["Fièvre", "Fissure"],
    "Différentiels",
    "Devant une tuméfaction douloureuse de la marge anale : thrombose hémorroïdaire externe (tuméfaction bleutée, ferme, début brutal), abcès de la marge anale (tuméfaction rouge, chaude, indurée, douleur pulsatile, fièvre), fissure anale (douleur rythmée par la selle, ulcération en déplissant la marge, marisque sentinelle), marisque (repli cutané indolore, séquelle), mélanome anal (tuméfaction pigmentée, rare).",
    CDU, saisie=appariement(("Abcès de la marge anale", "Induration rouge et fièvre"), ("Fissure anale", "Douleur rythmée par la selle"), ("Marisque", "Repli cutané indolore"), ("Thrombose hémorroïdaire externe", "Tuméfaction bleutée brutale"))))
C(Carte("hemr-autres", "288-09", "complications", "Autres manifestations des hémorroïdes internes", "multi", 3,
    "Autres manifestations possibles des hémorroïdes internes ?",
    ["Thrombose interne, prolapsus étranglé, anémie"],
    ["Pertes chroniques", "Procidence"],
    "Autres manifestations",
    "Autres manifestations : thrombose hémorroïdaire interne (douleur, prolapsus thrombosé), prolapsus hémorroïdaire étranglé (procidence irréductible, œdémateuse et très douloureuse), anémie ferriprive (rare, à n’attribuer aux hémorroïdes qu’après exploration complète), suintement et prurit anal.",
    CDU, saisie=multiple("+Thrombose hémorroïdaire interne", "+Prolapsus étranglé", "+Anémie ferriprive rare", "+Suintement anal", "Fistule anovaginale", "Occlusion intestinale")))
C(Carte("hemr-photo-ext", "288-10", "signes", "Aspect des hémorroïdes", "match", 2,
    "Associez chaque aspect à la lésion hémorroïdaire.",
    ["Muqueuse rouge prolabée → hémorroïdes internes"],
    ["Muqueuse", "Peau"],
    "Aspect",
    "Hémorroïdes internes prolabées : tuméfactions recouvertes de muqueuse rouge violacée, extériorisées par l’anus, souvent en plusieurs paquets. Hémorroïdes externes : tuméfactions recouvertes de peau, à la marge anale, souples et indolores en dehors des thromboses. Marisque : repli cutané flasque, séquelle d’une thrombose.",
    CDU, saisie=appariement(("Muqueuse rouge prolabée par l’anus", "Hémorroïdes internes prolabées"), ("Tuméfaction cutanée souple de la marge", "Hémorroïdes externes"), ("Repli cutané flasque", "Marisque"))))
C(Carte("hemr-photo-thrombose", "288-11", "signes", "Aspect d’une thrombose hémorroïdaire", "single", 1,
    "Nodule bleuté, tendu, douloureux de la marge anale : diagnostic ?",
    ["Thrombose hémorroïdaire externe"],
    ["Couleur", "Brutal"],
    "Photographie",
    "Une thrombose hémorroïdaire externe apparaît comme un nodule bleuté ou violacé, arrondi, tendu, sous-cutané, à la marge anale, parfois entouré d’un œdème (thrombose œdémateuse) ou ulcéré laissant voir le caillot noir. Les thromboses internes prolabées sont recouvertes de muqueuse violacée.",
    CDU, saisie=unique("+Thrombose hémorroïdaire", "Abcès de la marge anale", "Fissure anale", "Condylome", "Prolapsus rectal")))
C(Carte("hemr-facteurs", "288-12", "etiologies", "Facteurs favorisants", "multi", 2,
    "Facteurs favorisant les poussées hémorroïdaires ?",
    ["Constipation, diarrhée, grossesse, post-partum"],
    ["Transit", "Effort"],
    "Facteurs",
    "Facteurs favorisants : troubles du transit (constipation avec efforts de poussée, diarrhée), grossesse et surtout post-partum (accouchement), période prémenstruelle, station assise prolongée aux toilettes, efforts physiques intenses. Le rôle de l’alimentation épicée et de l’alcool n’est pas démontré.",
    CDU, saisie=multiple("+Constipation", "+Diarrhée", "+Post-partum", "+Période prémenstruelle", "Hypertension artérielle", "Tabagisme")))
C(Carte("hemr-traitement", "288-13", "prises-en-charge", "Traitement médical et instrumental", "multi", 1,
    "Traitement d’une poussée d’hémorroïdes internes ?",
    ["Régulariser le transit, topiques, veinotoniques courts"],
    ["Transit", "Geste instrumental"],
    "Traitement",
    "Traitement médical : régularisation du transit (fibres, mucilages, hydratation, laxatifs si besoin), topiques (anesthésiques locaux, corticoïdes sur une courte durée), veinotoniques (flavonoïdes) en cure courte lors des poussées, antalgiques (paracétamol ; éviter la codéine constipante). Traitements instrumentaux en consultation pour les hémorroïdes internes symptomatiques persistantes : ligature élastique (la plus efficace), photocoagulation infrarouge, sclérothérapie.",
    SNFCP, saisie=multiple("+Fibres et mucilages", "+Topiques en cure courte", "+Ligature élastique si persistance", "+Paracétamol", "Codéine au long cours", "Veinotoniques en continu à vie")))
C(Carte("hemr-preambule", "288-14", "prises-en-charge", "Quatre règles de préambule thérapeutique", "truefalse", 1,
    "Règles de préambule au traitement des hémorroïdes : vrai ou faux ?",
    ["Ne traiter que les hémorroïdes symptomatiques"],
    ["Préventif", "Autre cause"],
    "Préambule",
    "Quatre règles : 1) les hémorroïdes sont des structures normales, on ne traite que les hémorroïdes symptomatiques ; 2) les symptômes ne doivent être attribués aux hémorroïdes qu’après avoir éliminé une autre lésion (cancer colorectal notamment) ; 3) la régularisation du transit est un préalable indispensable ; 4) aucun traitement n’a d’effet préventif sur les récidives.",
    CDU, saisie=vrai_faux("V On ne traite que les hémorroïdes symptomatiques", "V Il faut éliminer une autre cause aux symptômes | Une autre cause n’est pas à rechercher", "V La régularisation du transit est indispensable | La régularisation du transit est inutile", "F Un traitement préventif est recommandé", "F Des hémorroïdes asymptomatiques vues à l’anuscopie se traitent")))
C(Carte("hemr-thrombose-ttt", "288-15", "medicaments", "Traitement de la thrombose externe", "multi", 2,
    "Traitement d’une thrombose hémorroïdaire externe ?",
    ["AINS courts, antalgiques, excision si besoin"],
    ["Incision", "Geste au cabinet"],
    "Thrombose",
    "Traitement médical : AINS par voie orale sur une courte durée (4-5 jours, en l’absence de contre-indication, y compris hors grossesse), antalgiques (paracétamol), topiques anesthésiques ou corticoïdes, régularisation du transit. Excision ou incision sous anesthésie locale si thrombose unique, récente, très douloureuse et non œdémateuse. Pas d’anticoagulant (thrombose sans lien avec une maladie thromboembolique).",
    SNFCP, saisie=multiple("+AINS en cure courte", "+Paracétamol", "+Excision sous anesthésie locale si thrombose unique", "+Régularisation du transit", "Anticoagulation curative", "Antibiothérapie")))
C(Carte("hemr-chirurgie", "288-16", "prises-en-charge", "Indications chirurgicales", "multi", 3,
    "Indications de la chirurgie hémorroïdaire ?",
    ["Stade III-IV, échec instrumental, thromboses récidivantes"],
    ["Milligan-Morgan", "Après traitements"],
    "Chirurgie",
    "Chirurgie (hémorroïdectomie pédiculaire de Milligan-Morgan, ou techniques moins douloureuses comme la ligature artérielle Doppler-guidée) : prolapsus hémorroïdaire permanent ou stade III-IV, échec du traitement médical et instrumental, thromboses récidivantes, lésion associée nécessitant une chirurgie (fissure, fistule). Complications : douleur postopératoire, rétention urinaire, hémorragie secondaire (chute d’escarre vers J10), sténose anale, troubles de la continence.",
    SNFCP, saisie=multiple("+Prolapsus permanent", "+Échec du traitement instrumental", "+Thromboses récidivantes", "+Fissure anale associée", "Rectorragie unique", "Hémorroïdes asymptomatiques")))
C(Carte("hemr-evolution", "288-17", "complications", "Évolution de la thrombose externe", "single", 2,
    "Évolution spontanée d’une thrombose hémorroïdaire externe ?",
    ["Régression en 2 à 3 semaines"],
    ["Douleur", "Marisque"],
    "Évolution",
    "Sans traitement, la thrombose hémorroïdaire externe régresse spontanément : la douleur diminue en 2 à 4 jours et la tuméfaction disparaît en 2 à 3 semaines, laissant parfois une marisque. Elle peut s’ulcérer et évacuer le caillot. Elle ne se complique pas d’embolie.",
    CDU, saisie=unique("+Régression en 2 à 3 semaines", "Aggravation progressive vers la nécrose", "Embolie pulmonaire fréquente", "Persistance à vie sans chirurgie")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "hemr-definition": "edn-288-01-v58",
    "hemr-traitement": "edn-288-13-v58",
    "hemr-int-ext": "lot-288-04",
    "hemr-thrombose-diag": "lot-288-05",
    "hemr-internes": "lot-288-06",
    "hemr-diff-internes": "lot-288-07",
    "hemr-diff-thrombose": "lot-288-08",
    "hemr-autres": "lot-288-09",
    "hemr-facteurs": "lot-288-12",
    "hemr-preambule": "lot-288-14",
    "hemr-evolution": "lot-288-17"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 11) ---
C(Carte("hemr-e-thr1", "288-05", "biologie", "Thrombose hémorroïdaire : examens", "single", 3,
    "Thrombose hémorroïdaire externe typique : examen complémentaire ?",
    ["Aucun nécessaire"],
    ["Clinique", "Marge anale", "Inspection"],
    "Examen",
    "Thrombose hémorroïdaire externe : douleur brutale, tuméfaction bleutée, ferme et douloureuse de la marge anale ; diagnostic clinique, aucun examen complémentaire n’est nécessaire ; ne pas forcer une anuscopie douloureuse.",
    SNFCP, saisie=unique("+Aucun nécessaire", "Coloscopie", "IRM pelvienne", "Échographie endoanale")))
C(Carte("hemr-e-ano1", "288-05", "signes", "Thrombose : anuscopie", "single", 4,
    "Thrombose hémorroïdaire très douloureuse : place de l’anuscopie ?",
    ["Ne pas la forcer"],
    ["Douleur", "Examen", "Marge"],
    "Place",
    "Ne pas forcer une anuscopie douloureuse : l’inspection suffit au diagnostic de thrombose externe.",
    SNFCP, saisie=unique("+Ne pas la forcer", "Indispensable en urgence", "Sous anesthésie générale", "Avant l’antalgie")))
C(Carte("hemr-e-rect1", "288-06", "signes", "Rectorragie hémorroïdaire", "single", 3,
    "Hémorroïdes internes : aspect des rectorragies ?",
    ["Sang rouge éclaboussant la cuvette"],
    ["Fin de selle", "Indolore", "Vif"],
    "Aspect",
    "Hémorroïdes internes : rectorragies de sang rouge, en fin de selle, éclaboussant la cuvette, indolores ; prolapsus réductible spontanément ou manuellement (classification de Goligher).",
    SNFCP, saisie=unique("+Sang rouge éclaboussant la cuvette", "Méléna", "Sang mêlé aux selles", "Glaires sanglantes")))
C(Carte("hemr-e-gol1", "288-06", "scores", "Goligher", "single", 5,
    "Prolapsus hémorroïdaire réductible spontanément : stade de Goligher ?",
    ["Stade 2"],
    ["Classification", "Défécation", "Réduction"],
    "Stade",
    "Goligher : 1 pas de prolapsus ; 2 prolapsus à la défécation réductible spontanément ; 3 réduction manuelle ; 4 prolapsus permanent.",
    SNFCP, saisie=unique("+Stade 2", "Stade 1", "Stade 3", "Stade 4")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("hemr-b-thr2", "288-15", "prises-en-charge", "Hémorroïdes et anticoagulants", "single", 5,
    "Thrombose hémorroïdaire : place des anticoagulants ?",
    ["Aucune indication"],
    ["Thromboembolique", "Locale"],
    "Piège",
    "La thrombose hémorroïdaire est un caillot local sans lien avec une maladie thromboembolique : aucun anticoagulant n’est indiqué.",
    CDU, saisie=unique("+Aucune indication", "HBPM préventive 10 jours", "AOD 3 mois", "AVK au long cours")))
C(Carte("hemr-b-thr3", "288-15", "prises-en-charge", "Incision de thrombose", "single", 5,
    "Thrombose hémorroïdaire unique, récente, hyperalgique : geste ?",
    ["Incision ou excision"],
    ["Anesthésie locale", "Soulagement"],
    "Geste",
    "Une thrombose externe unique, récente et très douloureuse peut être incisée ou excisée sous anesthésie locale pour un soulagement immédiat.",
    SNFCP, saisie=unique("+Incision ou excision", "Ligature élastique", "Hémorroïdectomie de Milligan-Morgan", "Sclérothérapie")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("hemr-m-tt1", "288-13", "medicaments", "Crise hémorroïdaire : traitement", "multiple", 4,
    "Crise hémorroïdaire : traitement médical ?",
    ["Laxatifs", "Antalgiques", "Anesthésiques locaux", "Corticoïdes de courte durée"],
    ["Codéine", "Fibres"],
    "Traitement",
    "Traitement médical : régularisation du transit (fibres, laxatifs si besoin), antalgiques (paracétamol, éviter la codéine constipante), anesthésiques locaux, AINS ou corticoïdes sur une courte durée ; maladie hémorroïdaire interne persistante : photocoagulation infrarouge, ligature élastique, chirurgie.",
    SNFCP, saisie=multiple("+Laxatifs", "+Antalgiques", "+Anesthésiques locaux", "+Corticoïdes de courte durée", "Codéine au long cours", "Anticoagulants")))
C(Carte("hemr-m-ie1", "288-04", "maladies", "Hémorroïdes externes ou internes", "match", 4,
    "Associer type d’hémorroïdes et caractéristique",
    ["Associer"],
    ["Ligne pectinée", "Plexus"],
    "Anatomie",
    "Hémorroïdes internes : au-dessus de la ligne pectinée, sous la muqueuse rectale, manifestations : rectorragies, prolapsus. Hémorroïdes externes : sous la ligne pectinée, sous la peau de la marge anale, manifestation : thrombose hémorroïdaire externe douloureuse.",
    CDU, saisie=appariement(("Internes", "Sous la muqueuse rectale"), ("Externes", "Sous la peau de la marge"), ("Internes procidentes", "Prolapsus"), ("Externes thrombosées", "Tuméfaction bleutée douloureuse"))))
C(Carte("hemr-m-reg1", "288-14", "prises-en-charge", "Préambule thérapeutique", "truefalse", 5,
    "Hémorroïdes, préambule thérapeutique : vrai ou faux ?",
    ["Évaluer"],
    ["Règles", "Structures"],
    "Préambule",
    "Quatre règles : 1) les hémorroïdes sont des structures normales, on ne traite que si elles sont symptomatiques ; 2) les symptômes ne leur sont attribués qu’après avoir éliminé une autre lésion (cancer colorectal notamment) ; 3) le traitement est celui des symptômes ; 4) aucun traitement n’a d’effet préventif sur les récidives.",
    CDU, saisie=vrai_faux("V Hémorroïdes asymptomatiques : pas de traitement | Hémorroïdes asymptomatiques : traitement préventif", "V Rectorragie : éliminer un cancer colorectal selon le contexte | Rectorragie : attribuée d’emblée aux hémorroïdes", "V Le traitement ne prévient pas les récidives | Le traitement prévient les récidives")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("hemr-t-thr1", "288-11", "signes", "Thrombose hémorroïdaire externe", "multiple", 3,
    "Thrombose hémorroïdaire externe : aspect ?",
    ["Tuméfaction bleutée", "Marge anale", "Douleur brutale"],
    ["Caillot", "Œdème"],
    "Image",
    "Thrombose externe : tuméfaction bleutée, dure, douloureuse, d’apparition brutale à la marge anale, parfois entouré d’un œdème, ou ulcéré laissant voir le caillot noir. Les thromboses internes prolabées sont recouvertes de muqueuse violacée.",
    SNFCP, saisie=multiple("+Tuméfaction bleutée", "+Marge anale", "+Douleur brutale", "Ulcération indolore indurée", "Fistule purulente")))
C(Carte("hemr-t-thr2", "288-11", "signes", "Thrombose interne prolabée", "single", 4,
    "Thrombose hémorroïdaire interne prolabée : revêtement ?",
    ["Muqueuse violacée"],
    ["Prolapsus", "Caillot"],
    "Image",
    "Thrombose interne prolabée : masse recouverte de muqueuse violacée (et non de peau), souvent œdémateuse.",
    SNFCP, saisie=unique("+Muqueuse violacée", "Peau normale", "Croûte jaunâtre", "Muqueuse blanche")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("hemr-i-def1", "288-01", "maladies", "Hémorroïdes : définition", "vrai_faux", 3,
    "Plexus hémorroïdaires : normal ou pathologique, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Plexus", "Symptômes"],
    "Définition",
    "Les hémorroïdes sont des structures vasculaires normales (plexus hémorroïdaires internes et externes) ; on ne parle de maladie hémorroïdaire que lorsqu’elles deviennent symptomatiques : saignement, prolapsus, thrombose, douleur.",
    SNFCP, saisie=vrai_faux("V Structures vasculaires normales | Structures vasculaires pathologiques", "V Maladie seulement si symptômes | Maladie dès leur présence", "V Plexus internes et externes | Plexus externes isolés")))
C(Carte("hemr-i-def2", "288-01", "signes", "Maladie hémorroïdaire : symptômes", "multiple", 3,
    "Maladie hémorroïdaire : manifestations ?",
    ["Saignement", "Prolapsus", "Thrombose", "Douleur"],
    ["Plexus", "Anus"],
    "Symptômes",
    "Manifestations de la maladie hémorroïdaire : rectorragies (sang rouge en fin de selle), prolapsus, thrombose hémorroïdaire (externe ou interne) douloureuse, prurit, suintement.",
    SNFCP, saisie=multiple("+Saignement", "+Prolapsus", "+Thrombose", "+Douleur", "Méléna", "Ténesme fébrile")))
C(Carte("hemr-i-dif1", "288-07", "signes", "Rectorragies et hémorroïdes", "multiple", 4,
    "Rectorragies chez un patient hémorroïdaire : coloscopie si ?",
    ["Âge de 50 ans ou plus", "Modification du transit", "Rectorragies atypiques", "Persistance malgré le traitement"],
    ["Cancer", "Anémie"],
    "Différentiel",
    "Des rectorragies ne doivent être attribuées aux hémorroïdes qu’après élimination d’une autre cause : coloscopie si âge ≥ 50 ans, antécédent familial, anémie, modification du transit, rectorragies atypiques ou persistantes malgré le traitement. Diagnostics différentiels : fissure anale, prolapsus rectal, polype, cancer.",
    SNFCP, saisie=multiple("+Âge de 50 ans ou plus", "+Modification du transit", "+Rectorragies atypiques", "+Persistance malgré le traitement", "Sang rouge en fin de selle chez un jeune", "Prurit anal isolé")))
C(Carte("hemr-i-dif2", "288-07", "signes", "Prolapsus hémorroïdaire ou rectal", "unique", 4,
    "Prolapsus anal à plis radiés : diagnostic ?",
    ["Prolapsus hémorroïdaire"],
    ["Paquets", "Circulaire"],
    "Différentiel",
    "Distinguer d’un prolapsus rectal : le prolapsus hémorroïdaire présente des plis radiés et des paquets séparés ; le prolapsus rectal total présente des plis circulaires concentriques.",
    SNFCP, saisie=unique("+Prolapsus hémorroïdaire", "Prolapsus rectal total", "Polype pédiculé", "Fissure anale")))
C(Carte("hemr-i-dif3", "288-07", "maladies", "Douleur anale : fissure", "unique", 4,
    "Douleur anale intense à la défécation, en trois temps : diagnostic ?",
    ["Fissure anale"],
    ["Commissure", "Sphincter"],
    "Douleur",
    "La fissure anale donne une douleur à la défécation, avec accalmie puis reprise (rythme en trois temps), et des rectorragies minimes ; ulcération commissurale postérieure. Les hémorroïdes internes non compliquées sont indolores.",
    SNFCP, saisie=unique("+Fissure anale", "Hémorroïdes internes non compliquées", "Prolapsus rectal", "Condylomes")))
C(Carte("hemr-i-pho1", "288-10", "signes", "Hémorroïdes externes et internes", "match", 4,
    "Aspect et type d’hémorroïde : appariez.",
    ["Appariement"],
    ["Marge anale", "Muqueuse"],
    "Aspect",
    "Hémorroïdes externes : tuméfactions recouvertes de peau, à la marge anale, indolores en dehors des thromboses ; marisque = séquelle d’une thrombose. Hémorroïdes internes prolabées : recouvertes de muqueuse rouge, souvent en plusieurs paquets.",
    SNFCP, saisie=appariement(("Tuméfaction recouverte de peau", "Hémorroïde externe"), ("Paquets recouverts de muqueuse", "Hémorroïde interne prolabée"), ("Repli cutané résiduel", "Marisque"))))
C(Carte("hemr-i-pho2", "288-10", "complications", "Thrombose hémorroïdaire externe", "unique", 3,
    "Tuméfaction bleutée douloureuse de la marge anale : diagnostic ?",
    ["Thrombose hémorroïdaire externe"],
    ["Marisque", "Aigu"],
    "Hémorroïde",
    "La thrombose hémorroïdaire externe donne une tuméfaction bleutée, tendue, douloureuse de la marge anale ; elle peut laisser une marisque.",
    SNFCP, saisie=unique("+Thrombose hémorroïdaire externe", "Abcès de la marge anale", "Fissure anale", "Condylome")))
C(Carte("hemr-i-pho3", "288-10", "signes", "Marisque", "vrai_faux", 3,
    "Hémorroïdes externes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Séquelle"],
    "Externes",
    "Hémorroïdes externes : recouvertes de peau, indolores en dehors des thromboses ; la marisque est une séquelle de thrombose.",
    SNFCP, saisie=vrai_faux("V Recouvertes de peau | Recouvertes de muqueuse", "V Indolores hors thrombose | Douloureuses hors thrombose", "V Marisque séquelle de thrombose | Marisque signe de cancer")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("hemr-l-int1", "288-09", "signes", "Manifestations des hémorroïdes internes", "truefalse", 3,
    "Hémorroïdes internes : vrai ou faux ?",
    ["Évaluer"],
    ["Anus", "Rectorragie"],
    "Manifestations",
    "Manifestations : rectorragies (à n’attribuer aux hémorroïdes qu’après exploration complète du côlon selon l’âge et le contexte), procidence, thrombose interne ; procidence irréductible, œdémateuse et très douloureuse (prolapsus hémorroïdaire thrombosé).",
    CDU, saisie=vrai_faux("V Rectorragie attribuée après exploration | Rectorragie attribuée sans exploration", "V Procidence irréductible douloureuse | Procidence irréductible indolore", "V Thrombose interne possible | Thrombose limitée aux externes")))
C(Carte("hemr-l-chi1", "288-16", "prises-en-charge", "Chirurgie hémorroïdaire", "multiple", 3,
    "Hémorroïdectomie de Milligan-Morgan : complications ?",
    ["Douleur postopératoire", "Rétention urinaire", "Hémorragie secondaire vers J10"],
    ["Anus", "Chirurgie"],
    "Complications",
    "Indication chirurgicale : maladie hémorroïdaire interne de stade avancé ou échec du traitement instrumental. Hémorroïdectomie pédiculaire de Milligan-Morgan, ou techniques moins douloureuses comme la ligature artérielle Doppler-guidée. Complications : douleur postopératoire, rétention urinaire, hémorragie secondaire à la chute d’escarre vers J10, sténose anale.",
    SNFCP, saisie=multiple("+Douleur postopératoire", "+Rétention urinaire", "+Hémorragie secondaire vers J10", "Embolie pulmonaire fréquente", "Fistule recto-vaginale habituelle")))
C(Carte("hemr-l-thr1", "288-17", "maladies", "Thrombose hémorroïdaire externe", "truefalse", 3,
    "Thrombose hémorroïdaire externe : évolution, vrai ou faux ?",
    ["Évaluer"],
    ["Anus", "Caillot"],
    "Évolution",
    "Sans traitement, la douleur diminue en 2 à 4 jours et la thrombose se résorbe en quelques semaines, laissant parfois une marisque. L’incision ou l’excision permet d’évacuer le caillot si thrombose unique très douloureuse. Elle ne se complique pas d’embolie.",
    CDU, saisie=vrai_faux("V Douleur diminuant en 2 à 4 jours | Douleur croissante sur 3 semaines", "V Pas d’embolie | Embolie pulmonaire fréquente", "V Marisque séquellaire possible | Fistule séquellaire habituelle")))
C(Carte("hemr-l-dif1", "288-08", "maladies", "Douleur anale aiguë : diagnostic différentiel", "match", 3,
    "Diagnostic et signe : appariez.",
    ["Appariement"],
    ["Anus", "Douleur"],
    "Différentiel",
    "Thrombose hémorroïdaire externe : tuméfaction bleutée de la marge. Fissure anale : ulcération en déplissant la marge, douleur rythmée par la selle. Abcès : tuméfaction rouge, chaude, fièvre. Marisque : séquelle indolore.",
    SNFCP, saisie=appariement(("Fissure anale", "Ulcération en déplissant la marge"), ("Abcès de la marge", "Tuméfaction chaude fébrile"), ("Marisque", "Repli cutané indolore"), ("Thrombose externe", "Tuméfaction bleutée"))))
C(Carte("hemr-l-fac1", "288-12", "etiologies", "Facteurs favorisants hémorroïdaires", "multiple", 3,
    "Pathologie hémorroïdaire : facteurs favorisants ?",
    ["Station assise prolongée aux toilettes", "Troubles du transit", "Grossesse et post-partum"],
    ["Anus", "Proctologie"],
    "Facteurs",
    "Facteurs favorisants : troubles du transit (constipation, diarrhée), station assise prolongée aux toilettes et efforts de poussée, grossesse et post-partum, efforts physiques intenses. Le rôle de l’alimentation épicée et de l’alcool n’est pas démontré.",
    CDU, saisie=multiple("+Station assise prolongée aux toilettes", "+Troubles du transit", "+Grossesse et post-partum", "Hypertension portale", "Activité physique modérée")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("hemr-a-phy1", "288-03", "mecanismes", "Thrombose hémorroïdaire", "unique", 3,
    "Thrombose hémorroïdaire : mécanisme ?",
    ["Caillot dans un plexus"],
    ["Douleur", "Tuméfaction"],
    "Mécanisme",
    "La thrombose est la formation d’un caillot dans un plexus hémorroïdaire ; la maladie hémorroïdaire résulte d’un relâchement des fibres musculo-élastiques (ligament de Parks) avec glissement et prolapsus des coussinets, favorisé par l’hyperpression intra-anale.",
    CDU, saisie=unique("+Caillot dans un plexus", "Rupture d’un abcès", "Ulcération muqueuse", "Fistule anale")))
C(Carte("hemr-a-phy2", "288-03", "mecanismes", "Prolapsus hémorroïdaire", "truefalse", 3,
    "Physiopathologie hémorroïdaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Coussinets", "Glissement"],
    "Mécanisme",
    "Relâchement des fibres musculo-élastiques et du ligament de Parks entraînant un glissement et un prolapsus des coussinets ; hyperpression intra-anale lors des efforts de poussée.",
    CDU, saisie=vrai_faux("V Ligament de Parks distendu | Ligament de Parks rétracté", "V Hyperpression intra-anale favorisante | Hypotonie anale favorisante", "V Coussinets glissant vers le bas | Coussinets remontant vers le rectum")))
C(Carte("hemr-a-epi1", "288-02", "sante-publique", "Fréquence hémorroïdaire", "unique", 2,
    "Pathologie hémorroïdaire : part d’adultes concernés au cours de la vie ?",
    ["Un tiers"],
    ["Fréquence", "Vie"],
    "Prévalence",
    "Elle concerne environ un tiers des adultes au cours de la vie, avec un pic entre 45 et 65 ans ; sous-estimée car souvent auto-traitée.",
    SNFCP, saisie=unique("+Un tiers", "Un pour mille", "Un sur cent", "Neuf sur dix")))
C(Carte("hemr-a-epi2", "288-02", "sante-publique", "Âge des hémorroïdes", "unique", 3,
    "Pathologie hémorroïdaire : pic de fréquence ?",
    ["45 à 65 ans"],
    ["Âge", "Pic"],
    "Épidémiologie",
    "Pic entre 45 et 65 ans ; fréquence sous-estimée car souvent auto-traitée.",
    SNFCP, saisie=unique("+45 à 65 ans", "15 à 25 ans", "Après 85 ans", "5 à 10 ans")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("hemr-w2-gol1", "288-06", "scores", "Classification de Goligher", "match", 2,
    "Associer chaque stade de Goligher à sa description.",
    ["Appariement"],
    ["Anus", "Proctologie"],
    "Stades",
    "Hémorroïdes internes : saignements (rectorragies de sang rouge, intermittentes) et prolapsus, classification de Goligher, stades I à IV : 1 pas de prolapsus, 2 prolapsus à la défécation réintégration spontanée, 3 réduction manuelle, 4 prolapsus permanent.",
    SNFCP, saisie=appariement(("Stade I", "Pas de prolapsus"), ("Stade II", "Réintégration spontanée"), ("Stade III", "Réduction manuelle"), ("Stade IV", "Prolapsus permanent"))))
C(Carte("hemr-w2-thr1", "288-05", "signes", "Thrombose hémorroïdaire externe", "unique", 2,
    "Tuméfaction anale bleutée très douloureuse après une constipation : diagnostic ?",
    ["Thrombose hémorroïdaire externe"],
    ["Anus", "Douleur"],
    "Diagnostic",
    "Thrombose hémorroïdaire externe : tuméfaction bleutée, ferme, très douloureuse, de la marge anale, parfois œdémateuse, survenant souvent après un épisode de constipation ou de diarrhée, un effort ou l’accouchement. Douleur permanente, non rythmée par la défécation (à la différence de la fissure).",
    SNFCP, saisie=unique("+Thrombose hémorroïdaire externe", "Fissure anale aiguë", "Abcès de la marge anale", "Prolapsus rectal")))
C(Carte("hemr-w2-trt1", "288-15", "prises-en-charge", "Traitement de la thrombose hémorroïdaire", "truefalse", 3,
    "Traitement de la thrombose hémorroïdaire externe : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anus", "Douleur"],
    "Traitement",
    "La thrombose hémorroïdaire est un caillot local sans lien avec une maladie thromboembolique : pas d’anticoagulant. AINS par voie orale sur une courte durée en l’absence de contre-indication (y compris hors grossesse : contre-indiqués au 3e trimestre), antalgiques, laxatifs. Une thrombose très douloureuse peut être incisée ou excisée sous anesthésie locale pour un soulagement immédiat.",
    SNFCP, saisie=vrai_faux("V Pas d’anticoagulant | Anticoagulation curative", "V AINS oraux de courte durée | AINS au long cours", "V Excision sous anesthésie locale possible | Chirurgie sous anesthésie générale d’emblée")))
C(Carte("hemr-w2-reg1", "288-14", "prises-en-charge", "Règles de préambule des hémorroïdes", "truefalse", 2,
    "Hémorroïdes, avant de traiter : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anus", "Saignement"],
    "Quatre règles",
    "Quatre règles : 1) les hémorroïdes sont des structures normales, seules les hémorroïdes symptomatiques se traitent ; 2) les symptômes ne doivent être attribués aux hémorroïdes qu’après avoir éliminé une autre lésion (coloscopie si rectorragies selon l’âge et le contexte) ; 3) le traitement est symptomatique ; 4) la chirurgie est réservée aux échecs.",
    SNFCP, saisie=vrai_faux("V Structures anatomiques normales | Structures d’emblée pathologiques", "V Éliminer une autre lésion avant d’attribuer | Attribuer d’emblée les rectorragies aux hémorroïdes", "V Traiter les formes symptomatiques | Traiter les hémorroïdes asymptomatiques")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("hemr-x2-ttt1", "288-13", "prises-en-charge", "Traitement de la maladie hémorroïdaire", "truefalse", 2,
    "Maladie hémorroïdaire, traitement : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anus", "Traitement"],
    "Principes",
    "Traitement médical : régularisation du transit (fibres, éviter la codéine constipante), veinotoniques en cure courte, topiques. Instrumental : photocoagulation infrarouge, ligature élastique (la plus efficace des méthodes instrumentales). Chirurgie (hémorroïdectomie) si échec ou prolapsus permanent.",
    SNFCP, saisie=vrai_faux("V Éviter la codéine | Codéine de première intention", "V Ligature élastique efficace | Ligature élastique abandonnée", "V Fibres pour régulariser le transit | Régime pauvre en fibres")))
C(Carte("hemr-x2-thr1", "288-11", "maladies", "Thrombose hémorroïdaire externe", "unique", 1,
    "Photo : tuméfaction anale bleutée douloureuse, caillot noir visible ?",
    ["Thrombose hémorroïdaire externe"],
    ["Anus", "Douleur"],
    "Aspect",
    "Thrombose hémorroïdaire externe : tuméfaction bleutée douloureuse de la marge anale, parfois entourée d’un œdème, ou ulcérée laissant voir le caillot noir. Traitement : AINS courts, antalgiques, excision sous anesthésie locale si besoin.",
    SNFCP, saisie=unique("+Thrombose hémorroïdaire externe", "Fissure anale", "Abcès de la marge anale avec fièvre", "Prolapsus rectal")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("hemr-d3-thr1", "288-05", "prises-en-charge", "Thrombose hémorroïdaire : traitement", "multiple", 2,
    "Thrombose hémorroïdaire externe : traitement ?",
    ["AINS courts", "Laxatifs", "Excision sous anesthésie locale"],
    ["Anus", "Douleur"],
    "Traitement",
    "Thrombose hémorroïdaire externe : douleur brutale, tuméfaction bleutée de la marge anale ; diagnostic clinique, aucun examen nécessaire, anuscopie à ne pas forcer ; traitement : antalgiques, AINS courts (hors contre-indication), laxatifs pour régulariser le transit, topiques ; excision ou incision sous anesthésie locale si thrombose unique très douloureuse et non œdémateuse.",
    SNFCP, saisie=multiple("+AINS courts", "+Laxatifs", "+Excision sous anesthésie locale", "Anticoagulation curative", "Ligature élastique en urgence")))
C(Carte("hemr-d3-gol1", "288-06", "signes", "Goligher", "match", 2,
    "Stade de Goligher et description : appariez.",
    ["Appariement"],
    ["Anus", "Classification"],
    "Stades",
    "Hémorroïdes internes : rectorragies rouges indolores, éclaboussant la cuvette en fin de selle, et prolapsus ; classification de Goligher : stade 1 pas de prolapsus, stade 2 prolapsus à l’effort réductible spontanément, stade 3 prolapsus réductible manuellement, stade 4 prolapsus permanent non réductible.",
    SNFCP, saisie=appariement(("Stade 1", "Sans prolapsus"), ("Stade 2", "Réduction spontanée"), ("Stade 3", "Réduction manuelle"), ("Stade 4", "Prolapsus permanent"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("hemr-e3-thr1", "288-11", "prises-en-charge", "Thrombose hémorroïdaire : traitement", "multiple", 2,
    "Thrombose hémorroïdaire externe douloureuse : traitement ?",
    ["AINS de courte durée", "Laxatifs", "Excision sous anesthésie locale"],
    ["Anus", "Douleur"],
    "Traitement",
    "Thrombose hémorroïdaire externe : tuméfaction bleutée, tendue, douloureuse de la marge anale ; traitement : antalgiques, AINS courts, laxatifs (régulariser le transit), topiques ; incision ou excision sous anesthésie locale si thrombose unique très douloureuse récente.",
    SNFCP, saisie=multiple("+AINS de courte durée", "+Laxatifs", "+Excision sous anesthésie locale", "Ligature élastique", "Anticoagulation curative")))
C(Carte("hemr-e3-chir1", "288-16", "prises-en-charge", "Hémorroïdes : traitement instrumental", "unique", 2,
    "Hémorroïdes internes de stade II hémorragiques : traitement instrumental ?",
    ["Ligature élastique"],
    ["Anus", "Saignement"],
    "Instrumental",
    "Maladie hémorroïdaire : traitement médical (fibres, laxatifs, veinotoniques courts) ; instrumental (ligature élastique : stades II-III, photocoagulation infrarouge, sclérose) ; chirurgie (hémorroïdectomie de Milligan-Morgan, anopexie) si stades III-IV, échec instrumental, thromboses récidivantes ou forme hémorragique sévère.",
    SNFCP, saisie=unique("+Ligature élastique", "Hémorroïdectomie pédiculaire d’emblée", "Sphinctérotomie latérale interne", "Amputation abdominopérinéale")))
C(Carte("hemr-e3-dd1", "288-07", "maladies", "Proctologie : différentiels", "match", 2,
    "Indice proctologique et diagnostic : appariez.",
    ["Appariement"],
    ["Anus", "Diagnostic"],
    "Différentiels",
    "Diagnostic différentiel des hémorroïdes internes : fissure anale (douleur en trois temps), prolapsus rectal (plis circulaires concentriques vs plis radiés du prolapsus hémorroïdaire), tumeur anorectale, polype, MICI ; coloscopie devant des rectorragies si âge ≥ 50 ans, anémie, antécédents familiaux, symptômes atypiques.",
    SNFCP, saisie=appariement(("Plis circulaires concentriques", "Prolapsus rectal"), ("Plis radiés", "Prolapsus hémorroïdaire"), ("Douleur en trois temps", "Fissure anale"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("hemr-i3-thr1", "288-05", "maladies", "Thrombose hémorroïdaire", "truefalse", 2,
    "Thrombose hémorroïdaire externe : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anus", "Douleur"],
    "Thrombose",
    "Thrombose hémorroïdaire externe : tuméfaction bleutée de la marge anale, douloureuse, parfois œdémateuse, survenant souvent après un épisode de constipation ou de diarrhée ; à la différence de la fissure, la douleur est continue ; traitement : AINS hors contre-indication, laxatifs pour régulariser le transit, incision sous anesthésie locale si thrombose unique très douloureuse.",
    SNFCP, saisie=vrai_faux("V Tuméfaction bleutée de la marge | Ulcération de la commissure postérieure", "V Incision si thrombose unique très douloureuse | Hémorroïdectomie en urgence en règle", "F Corticoïdes oraux en première intention | AINS hors contre-indication")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("hemr-j3-int1", "288-04", "mecanismes", "Hémorroïdes internes et externes", "truefalse", 2,
    "Hémorroïdes internes et externes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anus", "Veines"],
    "Hémorroïdes",
    "Hémorroïdes internes : au-dessus de la ligne pectinée, sous la muqueuse rectale, manifestations : rectorragies, prolapsus ; externes : sous la ligne pectinée, sous la peau de la marge anale, manifestations : thrombose douloureuse.",
    SNFCP, saisie=vrai_faux("V Internes au-dessus de la ligne pectinée | Internes sous la ligne pectinée", "V Externes : thrombose douloureuse | Externes : rectorragies indolores typiques", "F Internes sous la peau de la marge anale | Internes sous la muqueuse rectale")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("hemr-k3-chir1", "288-16", "prises-en-charge", "Hémorroïdes : chirurgie", "truefalse", 2,
    "Chirurgie hémorroïdaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anus", "Chirurgie"],
    "Indication",
    "Indication chirurgicale : maladie hémorroïdaire interne de stade avancé (prolapsus permanent), échec du traitement médical (veinotoniques courts, régularisation du transit) et instrumental (ligature élastique, photocoagulation infrarouge), lésion associée nécessitant une chirurgie ; hémorroïdectomie pédiculaire de Milligan-Morgan ou techniques moins douloureuses comme la ligature artérielle Doppler-guidée ; risque : troubles de la continence, sténose.",
    SNFCP, saisie=vrai_faux("V Milligan-Morgan : technique de référence | Milligan-Morgan : traitement médical", "V Après échec du traitement instrumental | Avant le traitement médical", "F Pas de risque pour la continence | Risque de troubles de la continence")))
C(Carte("hemr-k3-freq1", "288-02", "seuils", "Hémorroïdes : fréquence", "truefalse", 1,
    "Fréquence de la maladie hémorroïdaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anus", "Fréquence"],
    "Épidémiologie",
    "La maladie hémorroïdaire est la plus fréquente des pathologies proctologiques ; elle concerne environ un tiers des adultes au cours de la vie ; fréquence sous-estimée car souvent auto-traitée.",
    SNFCP, saisie=vrai_faux("V Pathologie proctologique la plus fréquente | Pathologie proctologique rare", "V Environ un tiers des adultes | Environ 1 adulte sur 1 000", "F Fréquence surestimée | Fréquence sous-estimée")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-288-01", "288-13", "medicaments", "Hémorroïdes", "unique", 5,
    "Hémorroïdes internes gênantes malgré le transit : quel geste au cabinet ?",
    ["Ligature élastique"],
    ["Sans anesthésie", "Au-dessus de la ligne pectinée"],
    "Traitement",
    "Chirurgie en cas d’échec ou de grade 4.",
    ("SNFCP · Recommandations pour la pratique clinique sur le traitement de la maladie hémorroïdaire (2016)", "https://www.snfcp.org"), saisie=unique("+Ligature élastique", "Coloscopie", "Colostomie", "Dilatation anale")))
C(Carte("v70-288-02", "288-13", "prises-en-charge", "Hémorroïdes", "unique", 5,
    "Tuméfaction anale bleutée, très douloureuse depuis 24 h : quel geste ?",
    ["Incision-excision du caillot"],
    ["Thrombose externe", "Anesthésie locale"],
    "Prise en charge",
    "Si œdème important : antalgiques et anti-inflammatoires.",
    ("SNFCP · Recommandations pour la pratique clinique sur le traitement de la maladie hémorroïdaire (2016)", "https://www.snfcp.org"), saisie=unique("+Incision-excision du caillot", "Ligature élastique", "Hémorroïdectomie totale", "Coloscopie")))
C(Carte("v70-288-03", "288-14", "signes", "Hémorroïdes", "unique", 5,
    "Hémorroïdes de grade 3 : que doit faire le patient ?",
    ["Les réintégrer au doigt"],
    ["Prolapsus", "Classification de Goligher"],
    "Sémiologie",
    "Grade 1 saignement, 2 réduction spontanée, 4 irréductible.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 288 Pathologie hémorroïdaire", "https://www.snfge.org"), saisie=unique("+Les réintégrer au doigt", "Attendre qu’elles rentrent seules", "Porter un pansement en continu", "Prévoir une opération le jour même")))
C(Carte("v70-288-04", "288-14", "sante-publique", "Hémorroïdes", "unique", 5,
    "Rectorragies et hémorroïdes à 52 ans : quel examen reste nécessaire ?",
    ["Coloscopie"],
    ["Cancer colorectal", "Attribution trop rapide"],
    "Exploration",
    "Un saignement extériorisé contre-indique le test de dépistage.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 288 Pathologie hémorroïdaire", "https://www.snfge.org"), saisie=unique("+Coloscopie", "Aucun", "Scanner", "Test immunologique seul")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-288-05", "288-04", "signes", "Hémorroïdes", "unique", 6,
    "Hémorroïde qui sort à l’effort et rentre seule : quel grade ?",
    ["Grade 2"],
    ["Classification de Goligher", "Prolapsus"],
    "Sémiologie",
    "Si le doigt est nécessaire, le grade monte d’un cran.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 288 Pathologie hémorroïdaire", "https://www.snfge.org"), saisie=unique("+Grade 2", "Grade 1", "Grade 3", "Grade 4")))
C(Carte("v70-288-06", "288-04", "signes", "Hémorroïdes", "unique", 6,
    "Thrombose hémorroïdaire externe : quel aspect ?",
    ["Tuméfaction bleue douloureuse"],
    ["Début brutal", "Marge anale"],
    "Sémiologie",
    "Incision possible dans les 72 premières heures.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 288 Pathologie hémorroïdaire", "https://www.snfge.org"), saisie=unique("+Tuméfaction bleue douloureuse", "Fissure pâle", "Ulcère creusant", "Orifice qui suinte")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-288-07", "288-06", "signes", "Hémorroïdes", "unique", 7,
    "Hémorroïdes : quel grade reste toujours extériorisé ?",
    ["4"],
    ["Irréductible", "Chirurgie souvent"],
    "Seuil",
    "3 : réduction manuelle.",
    ("SNFCP · Recommandations pour la pratique clinique sur le traitement de la maladie hémorroïdaire (2016)", "https://www.snfcp.org"), saisie=unique("+4", "1", "2", "3")))
C(Carte("v70-288-08", "288-10", "signes", "Hémorroïdes", "unique", 7,
    "Prolapsus rectal ou hémorroïdaire : quels plis dans le prolapsus rectal ?",
    ["Circulaires, concentriques"],
    ["Toute la paroi", "Femme âgée"],
    "Sémiologie",
    "Hémorroïdes : plis radiés.",
    ("SNFCP · Recommandations pour la pratique clinique sur le traitement de la maladie hémorroïdaire (2016)", "https://www.snfcp.org"), saisie=unique("+Circulaires, concentriques", "Radiés, en paquets", "Aucun", "Longitudinaux seulement")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-288-09", "288-08", "prises-en-charge", "Hémorroïdes", "unique", 7,
    "Thrombose hémorroïdaire externe vue tôt, caillot unique : quel geste ?",
    ["Excision locale"],
    ["Avant 72 heures", "Pas d’œdème"],
    "Prise en charge",
    "Œdème : AINS et antalgiques.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 288 Pathologie hémorroïdaire", "https://www.snfge.org"), saisie=unique("+Excision locale", "Ligature élastique", "Anuscopie simple", "Sclérose")))
C(Carte("v71-288-01", "288-03", "mecanismes", "Boule bleue de l’anus", "unique", 3,
    "Que contient une hémorroïde externe soudain bleue et douloureuse ?",
    ["Un caillot"],
    ["Thrombose", "Incision ou antalgiques"],
    "Contenu",
    "Elle guérit seule en une à deux semaines.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 288 Pathologie hémorroïdaire", "https://www.snfge.org"), saisie=unique("+Un caillot", "Du pus", "De l’air", "Une tumeur")))
C(Carte("v71-288-02", "288-11", "signes", "Boule sortie, violette", "unique", 5,
    "Quel aspect a une hémorroïde interne sortie et thrombosée ?",
    ["Muqueuse violacée"],
    ["Irréductible", "Suintement"],
    "Aspect",
    "L’externe est couverte de peau, l’interne de muqueuse.",
    ("SNFCP · Recommandations pour la pratique clinique sur le traitement de la maladie hémorroïdaire (2016)", "https://www.snfcp.org"), saisie=unique("+Muqueuse violacée", "Peau normale", "Muqueuse blanche", "Ulcère creux")))
C(Carte("v71-288-03", "288-11", "prises-en-charge", "Bille douloureuse", "unique", 4,
    "Que propose-t-on à une hémorroïde externe thrombosée très douloureuse vue tôt ?",
    ["Excision sous anesthésie locale"],
    ["Caillot unique, sans œdème", "Moins de 72 heures"],
    "Traitement",
    "L’œdème important fait préférer les AINS et les laxatifs.",
    ("SNFCP · Recommandations pour la pratique clinique sur le traitement de la maladie hémorroïdaire (2016)", "https://www.snfcp.org"), saisie=unique("+Excision sous anesthésie locale", "Antibiotique", "Coloscopie", "Radiothérapie")))
C(Carte("v71-288-04", "288-06", "signes", "En fin de selle", "unique", 1,
    "Hémorroïdes : à quoi ressemble le saignement décrit par le patient ?",
    ["Sang rouge éclaboussant la cuvette"],
    ["Indolore", "Coloscopie selon l’âge"],
    "Aspect",
    "Après 45 ans, il ne dispense pas de coloscopie.",
    ("SNFCP · Recommandations pour la pratique clinique sur le traitement de la maladie hémorroïdaire (2016)", "https://www.snfcp.org"), saisie=unique("+Sang rouge éclaboussant la cuvette", "Sang noir, collant et très odorant", "Sang mêlé aux glaires", "Caillots avec fièvre")))
C(Carte("v71-288-05", "288-06", "scores", "Il sort, puis il rentre seul", "unique", 3,
    "Bourrelet anal à la poussée, qui rentre sans aide : quelle classification et quel niveau ?",
    ["Stade 2"],
    ["Goligher", "Réintégration spontanée"],
    "Niveau",
    "Au niveau suivant, il faut le repousser au doigt.",
    ("SNFCP · Recommandations pour la pratique clinique sur le traitement de la maladie hémorroïdaire (2016)", "https://www.snfcp.org"), saisie=unique("+Stade 2", "Stade 1", "Stade 4", "Stade 3")))
C(Carte("v71-288-06", "288-06", "scores", "Dehors en permanence", "unique", 2,
    "Procidence hémorroïdaire irréductible : quel numéro dans la classification de Goligher ?",
    ["4"],
    ["Chirurgie", "Non réintégrable"],
    "Numéro",
    "La chirurgie est souvent proposée.",
    ("SNFCP · Recommandations pour la pratique clinique sur le traitement de la maladie hémorroïdaire (2016)", "https://www.snfcp.org"), saisie=unique("+4", "1", "2", "3")))
C(Carte("v71-288-07", "288-14", "imagerie", "Ne pas s’arrêter à l’anus", "unique", 1,
    "Sang rouge à 55 ans, hémorroïdes visibles : quel examen reste utile ?",
    ["Coloscopie"],
    ["Cancer associé possible", "Après 45 à 50 ans surtout"],
    "Examen",
    "Hémorroïdes et cancer peuvent coexister.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 288 Pathologie hémorroïdaire", "https://www.snfge.org"), saisie=unique("+Coloscopie", "Fibroscopie gastrique", "Transit du grêle", "Scanner cérébral")))
C(Carte("v71-288-08", "288-14", "signes", "Elles ne rentrent plus seules", "unique", 2,
    "Après la selle, que fait un porteur d’hémorroïdes de grade 3 ?",
    ["Les réintégrer au doigt"],
    ["Après la selle", "Grade 4 : impossible"],
    "Geste",
    "Au grade 4, elles restent dehors.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 288 Pathologie hémorroïdaire", "https://www.snfge.org"), saisie=unique("+Les réintégrer au doigt", "Les inciser au rasoir", "Attendre leur retour spontané", "Les bander")))
C(Carte("v71-288-09", "288-13", "prises-en-charge", "Un geste de cinq minutes", "unique", 1,
    "Quel geste soulage surtout les trois premiers jours ?",
    ["Incision-excision du caillot"],
    ["Avant 72 heures", "Anesthésie locale"],
    "Geste",
    "Il soulage surtout pendant les trois premiers jours.",
    ("SNFCP · Recommandations pour la pratique clinique sur le traitement de la maladie hémorroïdaire (2016)", "https://www.snfcp.org"), saisie=unique("+Incision-excision du caillot", "Ligature élastique", "Sclérose à la polidocanol", "Hémorroïdectomie")))
C(Carte("v71-288-10", "288-03", "mecanismes", "L’amarre qui lâche", "unique", 3,
    "Physiopathologie hémorroïdaire : quelle attache cède ?",
    ["Le ligament de Parks"],
    ["Coussinets", "Prolapsus"],
    "Attache",
    "Les coussinets glissent alors vers le bas.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 288 Pathologie hémorroïdaire", "https://www.snfge.org"), saisie=unique("+Le ligament de Parks", "Le ligament rond", "Le ligament de Treitz", "Le ligament de Cooper")))
C(Carte("v71-288-11", "288-03", "mecanismes", "Vingt minutes, porte fermée", "unique", 1,
    "Maladie hémorroïdaire et constipation : quel mécanisme ?",
    ["Une hyperpression lors de la poussée"],
    ["Efforts", "Selles dures"],
    "Mécanisme",
    "Fibres et temps court aux toilettes limitent ce phénomène.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 288 Pathologie hémorroïdaire", "https://www.snfge.org"), saisie=unique("+Une hyperpression lors de la poussée", "Une infection des glandes", "Une ischémie colique", "Une allergie locale")))
C(Carte("v71-288-12", "288-04", "signes", "Elle rentre toute seule", "unique", 6,
    "Hémorroïde extériorisée à la selle, réduction spontanée : quel grade ?",
    ["Grade 2"],
    ["Classification de Goligher", "Ligature élastique possible"],
    "Grade",
    "S’il faut la main pour la rentrer, on passe au suivant.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 288 Pathologie hémorroïdaire", "https://www.snfge.org"), saisie=unique("+Grade 2", "Grade 1", "Grade 3", "Grade 4")))
C(Carte("v71-288-13", "288-10", "signes", "Lire les plis", "unique", 7,
    "Prolapsus total du rectum : comment sont disposés les plis de la muqueuse ?",
    ["Circulaires, concentriques"],
    ["Cylindre extériorisé", "Femme âgée"],
    "Disposition",
    "Des plis radiaires orientent vers des hémorroïdes.",
    ("SNFCP · Recommandations pour la pratique clinique sur le traitement de la maladie hémorroïdaire (2016)", "https://www.snfcp.org"), saisie=unique("+Circulaires, concentriques", "Radiaires, en rayons", "Longitudinaux, parallèles", "Absents, muqueuse lisse")))
C(Carte("v71-288-14", "288-15", "medicaments", "Un mot qui inquiète", "unique", 5,
    "Caillot d’une hémorroïde externe : faut-il un anticoagulant ?",
    ["Aucune indication"],
    ["Hors des veines profondes", "AINS et laxatif"],
    "Place",
    "Le mot « thrombose » trompe souvent les patients.",
    ("SNFCP · Recommandations pour la pratique clinique sur le traitement de la maladie hémorroïdaire (2016)", "https://www.snfcp.org"), saisie=unique("+Aucune indication", "Trois mois d’AOD", "HBPM préventive dix jours", "Héparine en crème")))
C(Carte("v71-288-15", "288-15", "prises-en-charge", "Une douleur à soulager", "unique", 5,
    "Caillot anal unique de 24 heures, douleur intense : quel geste au cabinet ?",
    ["Incision ou excision"],
    ["Anesthésie locale", "Soulagement immédiat"],
    "Geste",
    "On s’abstient si l’œdème domine ou en cas de caillots multiples.",
    ("SNFCP · Recommandations pour la pratique clinique sur le traitement de la maladie hémorroïdaire (2016)", "https://www.snfcp.org"), saisie=unique("+Incision ou excision", "Ligature élastique", "Injection sclérosante", "Dilatation anale")))
C(Carte("v71-288-16", "288-04", "signes", "Un réveil pénible", "unique", 6,
    "Douleur anale brutale après un effort : que voit-on dans la thrombose externe ?",
    ["Tuméfaction bleue douloureuse"],
    ["Marge anale", "Caillot palpable"],
    "Aspect",
    "Elle se résorbe seule en une à deux semaines.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 288 Pathologie hémorroïdaire", "https://www.snfge.org"), saisie=unique("+Tuméfaction bleue douloureuse", "Fente blanche postérieure", "Orifice punctiforme purulent", "Placard érythémateux")))
