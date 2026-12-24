"""Item 112 · Dermatose bulleuse touchant la peau et/ou les muqueuses externes."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CEDEF = ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org")
PNDS = ("HAS-Centres de référence MALIBUL · PNDS pemphigoïde bulleuse (2021) et pemphigus (2018)", "https://www.has-sante.fr")

LOT = Lot(items=[112], theme={112: "derm"}, icone={112: "skin"}, etiquette={112: "Dermatoses bulleuses"})
C = LOT.cartes.append

C(Carte("dbai-def", "112-01", "maladies", "Dermatoses bulleuses auto-immunes", "sort", 1,
    "Dermatose bulleuse intraépidermique ou sous-épidermique ?",
    ["Intraépidermique : pemphigus ; sous-épidermique : pemphigoïdes, épidermolyse acquise"],
    ["Desmosomes", "Jonction dermo-épidermique"],
    "Définition",
    "Les dermatoses bulleuses auto-immunes sont dues à des autoanticorps dirigés contre des protéines d’adhésion de la peau. Intraépidermiques (pemphigus) : anticorps contre les desmosomes (desmogléines 1 et 3), perte de cohésion entre kératinocytes (acantholyse). Sous-épidermiques : anticorps contre la jonction dermo-épidermique (BP180, BP230 dans la pemphigoïde bulleuse ; collagène VII dans l’épidermolyse bulleuse acquise) : pemphigoïde bulleuse, pemphigoïde des muqueuses, pemphigoïde de la grossesse, épidermolyse bulleuse acquise, dermatose à IgA linéaire, dermatite herpétiforme.",
    CEDEF, saisie=tri("Intraépidermique", "Sous-épidermique", a=["Pemphigus vulgaire", "Pemphigus superficiel", "Anticorps anti-desmogléine 3"], b=["Pemphigoïde bulleuse", "Épidermolyse bulleuse acquise", "Anticorps anti-BP180"])))
C(Carte("dbai-diag", "112-02", "biologie", "Diagnostic d’une dermatose bulleuse auto-immune", "multi", 1,
    "Quels examens confirment une dermatose bulleuse auto-immune ?",
    ["Biopsie d’une bulle récente, immunofluorescence directe, anticorps sériques"],
    ["Site du prélèvement", "Sérologie"],
    "Modalités du diagnostic",
    "Le diagnostic associe : biopsie d’une bulle récente (moins de 48 heures) pour l’histologie standard (niveau du clivage), biopsie de peau périlésionnelle saine pour l’immunofluorescence directe (dépôts d’immunoglobulines et de complément, examen clé), et recherche d’autoanticorps sériques par immunofluorescence indirecte et ELISA (anti-BP180 et BP230, anti-desmogléines 1 et 3). On recherche aussi des facteurs déclenchants (médicaments) et le terrain.",
    CEDEF, saisie=multiple("+Histologie d’une bulle récente", "+Immunofluorescence directe sur peau périlésionnelle", "+ELISA anti-BP180", "+Immunofluorescence indirecte sur sérum", "Prélèvement bactériologique du liquide de bulle", "Test de Tzanck isolé suffisant")))
C(Carte("dbai-diag-terrain", "112-02", "signes", "Orientation clinique", "single", 1,
    "Sujet âgé, prurit intense, bulles tendues des membres : diagnostic le plus probable ?",
    ["Pemphigoïde bulleuse"],
    ["Sujet âgé", "Prurit"],
    "Orientation",
    "La pemphigoïde bulleuse est la plus fréquente des dermatoses bulleuses auto-immunes : sujet âgé (plus de 70 ans), prurit intense souvent inaugural (parfois isolé, avec lésions urticariennes ou eczématiformes), bulles tendues sur peau érythémateuse ou saine, faces de flexion des membres et abdomen, signe de Nikolsky négatif, atteinte muqueuse rare. Terrain : troubles neurologiques (démence, Parkinson, AVC), médicaments (gliptines, diurétiques).",
    PNDS, saisie=unique("+Pemphigoïde bulleuse", "Pemphigus vulgaire", "Impétigo bulleux", "Syndrome de Lyell")))
C(Carte("dbai-argumenter", "112-03", "maladies", "Pemphigoïde bulleuse ou pemphigus vulgaire", "sort", 2,
    "Argument en faveur d’une pemphigoïde bulleuse ou d’un pemphigus vulgaire ?",
    ["Pemphigoïde : sujet âgé, prurit, bulles tendues ; pemphigus : érosions buccales, Nikolsky positif"],
    ["Nikolsky", "Muqueuses"],
    "Argumentation",
    "Pemphigoïde bulleuse : sujet âgé, prurit, bulles tendues, Nikolsky négatif, muqueuses rarement atteintes, IFD : dépôts linéaires d’IgG et de C3 à la jonction dermo-épidermique. Pemphigus vulgaire : adulte de 40 à 60 ans, érosions buccales douloureuses souvent inaugurales et traînantes, bulles flasques sur peau saine, signe de Nikolsky positif, IFD : dépôts d’IgG intercellulaires en résille dans l’épiderme. Pemphigoïde des muqueuses : atteinte muqueuse prédominante cicatricielle (risque oculaire). Dermatite herpétiforme : vésicules prurigineuses des coudes et genoux, maladie cœliaque, IgA.",
    CEDEF, saisie=tri("Pemphigoïde bulleuse", "Pemphigus vulgaire", a=["Prurit intense", "Bulles tendues", "Dépôts linéaires à la jonction dermo-épidermique"], b=["Érosions buccales inaugurales", "Signe de Nikolsky positif", "Dépôts intercellulaires en résille"])))
C(Carte("dbai-biopsie", "112-04", "methodologie", "Biopsie devant une dermatose bulleuse", "match", 1,
    "Associe chaque biopsie à son site et son examen.",
    ["Bulle récente : histologie ; peau périlésionnelle : immunofluorescence directe"],
    ["Bulle récente", "Transport"],
    "Intérêt de la biopsie",
    "Deux biopsies sont nécessaires. Une bulle récente entière (moins de 48 heures), fixée dans le formol, pour l’histologie standard : niveau du clivage (intraépidermique avec acantholyse ou sous-épidermique) et infiltrat (éosinophiles dans la pemphigoïde). Une biopsie de peau périlésionnelle non bulleuse, adressée sans formol (sérum physiologique ou congelée), pour l’immunofluorescence directe : type et topographie des dépôts. Une biopsie d’une bulle ancienne ou de la peau lésée pour l’IFD est mal interprétable.",
    CEDEF, saisie=appariement(("Bulle récente fixée dans le formol", "Histologie standard"), ("Peau périlésionnelle sans formol", "Immunofluorescence directe"), ("Sérum du patient", "Immunofluorescence indirecte et ELISA"))))
C(Carte("dbai-biopsie-vf", "112-04", "methodologie", "Règles de la biopsie", "truefalse", 2,
    "Biopsies d’une dermatose bulleuse : vrai ou faux ?",
    ["Bulle récente pour l’histologie, peau périlésionnelle sans formol pour l’IFD"],
    ["Pas de formol", "Bulle récente"],
    "Biopsie",
    "On biopsie une bulle récente pour l’histologie et la peau périlésionnelle pour l’IFD ; le fragment destiné à l’IFD ne doit jamais être mis dans le formol. Les biopsies sont faites avant tout traitement immunosuppresseur si possible. L’IFD positive confirme le caractère auto-immun ; une IFD négative fait reconsidérer le diagnostic.",
    CEDEF, saisie=vrai_faux("V La biopsie pour histologie porte sur une bulle récente | La biopsie pour histologie porte sur une érosion ancienne", "V L’IFD se fait sur de la peau périlésionnelle | L’IFD se fait au cœur d’une bulle", "V Le fragment pour l’IFD n’est pas fixé dans le formol | Le fragment pour l’IFD est fixé dans le formol", "F L’IFD se fait sur une bulle ancienne | L’IFD se fait en peau périlésionnelle saine", "F Une biopsie dans le formol suffit | Deux biopsies distinctes sont nécessaires")))
C(Carte("dbai-autres", "112-05", "etiologies", "Autres causes de bulles", "multi", 2,
    "Quelles causes non auto-immunes peuvent donner des bulles ?",
    ["Impétigo bulleux, herpès, toxidermies, érythème polymorphe, brûlures, porphyrie"],
    ["Toxidermie", "Infection"],
    "Autres étiologies",
    "Autres causes de bulles : infections (impétigo bulleux staphylococcique, épidermolyse staphylococcique, herpès, varicelle, zona), toxidermies (syndromes de Stevens-Johnson et de Lyell, érythème pigmenté fixe bulleux), érythème polymorphe, causes physiques (brûlures, phototoxicité, frottement, bulles de coma), piqûres d’insectes, dermatite de contact bulleuse, porphyrie cutanée tardive et pseudoporphyries, maladies génétiques (épidermolyses bulleuses héréditaires), bulles sur œdème.",
    CEDEF, saisie=multiple("+Impétigo bulleux", "+Syndrome de Stevens-Johnson", "+Érythème polymorphe", "+Porphyrie cutanée tardive", "+Brûlure", "Psoriasis en plaques")))
C(Carte("dbai-lesion", "112-06", "signes", "Reconnaître une lésion bulleuse", "single", 1,
    "Quelle taille distingue une bulle d’une vésicule ?",
    ["Plus de 5 mm"],
    ["Liquide clair", "Érosion post-bulleuse"],
    "Lésion élémentaire",
    "La bulle est un décollement cutané ou muqueux, saillant, de plus de 5 mm, à contenu liquide clair, hémorragique ou trouble ; en dessous de 5 mm, on parle de vésicule. Elle peut être tendue (clivage sous-épidermique, toit épais) ou flasque (clivage intraépidermique, toit fragile). Sur les muqueuses, les bulles se rompent vite et laissent des érosions ; une érosion arrondie à collerette épidermique témoigne d’une bulle rompue.",
    CEDEF, saisie=unique("+Plus de 5 mm", "Plus de 1 mm", "Plus de 1 cm", "Plus de 2 cm")))
C(Carte("dbai-photo-pb", "112-07", "signes", "Photographie de pemphigoïde bulleuse", "multi", 2,
    "Sur une photographie de pemphigoïde bulleuse, que voit-on typiquement ?",
    ["Bulles tendues sur plaques érythémateuses urticariennes, faces de flexion"],
    ["Clivage sous-épidermique", "Prurit intense"],
    "Photographie",
    "Aspect typique : bulles tendues, à contenu clair, de grande taille, reposant sur des plaques érythémateuses urticariennes ou sur peau saine, à la face interne des cuisses, aux faces de flexion des avant-bras et à l’abdomen, avec érosions post-bulleuses et excoriations de grattage ; muqueuse buccale habituellement respectée.",
    PNDS, saisie=multiple("+Bulles tendues", "+Plaques urticariennes", "+Face interne des cuisses", "+Excoriations de grattage", "Érosions buccales étendues", "Bulles flasques")))
C(Carte("dbai-photo-pemphigus", "112-08", "signes", "Photographie de pemphigus vulgaire", "multi", 2,
    "Sur une photographie de pemphigus vulgaire, que voit-on typiquement ?",
    ["Érosions buccales post-bulleuses, bulles flasques, érosions cutanées"],
    ["Bouche", "Clivage intra-épidermique"],
    "Photographie",
    "Aspect typique : érosions post-bulleuses douloureuses de la muqueuse buccale (joues, palais, gencives), parfois génitales, précédant souvent l’atteinte cutanée ; sur la peau, bulles flasques sur peau non inflammatoire, se rompant rapidement en érosions étendues (cuir chevelu, tronc, plis), avec signe de Nikolsky positif (décollement de l’épiderme sain par frottement).",
    PNDS, saisie=multiple("+Érosions buccales", "+Bulles flasques", "+Érosions cutanées étendues", "+Signe de Nikolsky positif", "Bulles tendues sur plaques urticariennes", "Vésicules groupées en bouquet")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "dbai-def": "edn-112-01-v56"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("dbai-v-nikolsky", "112-01", "signes", "Définition des dermatoses bulleuses auto-immunes", "single", 5,
    "Bulles flasques, érosions buccales, signe de Nikolsky positif : diagnostic ?",
    ["Pemphigus vulgaire"],
    ["Muqueuses", "Acantholyse", "Fragilité"],
    "Clivage intraépidermique",
    "Pemphigus : bulles flasques sur clivage intraépidermique (acantholyse, anticorps anti-desmogléines), érosions muqueuses fréquentes, signe de Nikolsky. Pemphigoïde bulleuse : sujet âgé, prurit, bulles tendues sur base érythémateuse, clivage sous-épidermique, muqueuses rarement touchées.",
    CEDEF, saisie=unique("+Pemphigus vulgaire", "Pemphigoïde bulleuse du sujet âgé", "Dermatite herpétiforme", "Épidermolyse bulleuse acquise")))
C(Carte("dbai-v-bulle", "112-06", "signes", "Reconnaître une lésion bulleuse", "single", 5,
    "Bulle tendue sur peau érythémateuse et prurigineuse chez un sujet âgé : diagnostic ?",
    ["Pemphigoïde bulleuse"],
    ["Âge", "Prurit", "Sous-épidermique"],
    "Bulle tendue",
    "Bulle : collection liquidienne de plus de 5 mm (vésicule si plus petite). La pemphigoïde bulleuse, dermatose bulleuse auto-immune la plus fréquente, touche le sujet âgé : prurit, bulles tendues sur placards urticariens ou eczématiformes, Nikolsky négatif. Biopsie (histologie + IFD) et sérologie anti-BP180/BP230.",
    PNDS, saisie=unique("+Pemphigoïde bulleuse", "Pemphigus vulgaire", "Impétigo bulleux de l’adulte", "Érythème polymorphe majeur")))
C(Carte("dbai-w-def", "112-01", "maladies", "Définition", "single", 6,
    "Dermatose bulleuse auto-immune : mécanisme ?",
    ["Autoanticorps contre l’adhésion cutanée"],
    ["Desmosomes", "Jonction dermo-épidermique", "Clivage"],
    "Physiopathologie",
    "Dermatoses bulleuses auto-immunes : autoanticorps dirigés contre des protéines d’adhésion, soit des desmosomes (pemphigus : bulle intraépidermique, acantholyse), soit de la jonction dermo-épidermique (pemphigoïde : bulle sous-épidermique).",
    CEDEF, saisie=unique("+Autoanticorps contre l’adhésion cutanée", "Infection virale", "Brûlure", "Réaction toxique médicamenteuse immédiate")))
C(Carte("dbai-w-lesion", "112-06", "signes", "Lésion bulleuse", "single", 6,
    "Bulle : taille qui la distingue d’une vésicule ?",
    ["> 5 mm"],
    ["Diamètre", "Liquide clair", "Décollement"],
    "Seuil",
    "Bulle : soulèvement épidermique à contenu liquide (clair, trouble ou hémorragique) de plus de 5 mm ; vésicule : < 5 mm. Bulle tendue (sous-épidermique) ou flasque (intraépidermique) ; l’érosion post-bulleuse est arrondie.",
    CEDEF, saisie=unique("+> 5 mm", "> 1 mm", "> 5 cm", "> 2 cm de diamètre")))
C(Carte("dbai-w-diag1", "112-02", "biologie", "Diagnostic", "single", 6,
    "Dermatose bulleuse auto-immune : examen sur peau péribulleuse ?",
    ["Immunofluorescence directe"],
    ["Dépôts", "Biopsie", "IgG"],
    "Examen clé",
    "Diagnostic : biopsie d’une bulle récente pour histologie (niveau du clivage) et biopsie de peau périlésionnelle pour immunofluorescence directe (dépôts d’IgG et C3 : intercellulaires dans le pemphigus, linéaires à la jonction dans la pemphigoïde) ; sérologie (ELISA anti-BP180, anti-desmogléines).",
    PNDS, saisie=unique("+Immunofluorescence directe", "Culture virale", "Patch-test", "Test au cytodiagnostic de Tzanck")))
C(Carte("dbai-w-diag2", "112-02", "biologie", "Diagnostic", "single", 6,
    "Pemphigoïde bulleuse : autoanticorps dosés par ELISA ?",
    ["Anti-BP180"],
    ["Jonction", "Sérologie", "Hémidesmosome"],
    "Sérologie",
    "Pemphigoïde bulleuse : anticorps anti-BP180 (et BP230) dosés par ELISA, corrélés à l’activité. Pemphigus : anti-desmogléine 1 et 3. Ils complètent l’immunofluorescence directe.",
    PNDS, saisie=unique("+Anti-BP180", "Anti-desmogléine 3", "Anti-transglutaminase", "Anticorps antinucléaires")))
C(Carte("dbai-w-bio1", "112-04", "methodologie", "Intérêt de la biopsie", "single", 6,
    "Biopsie pour histologie standard : lésion à prélever ?",
    ["Bulle récente entière"],
    ["Moins de 48 h", "Niveau du clivage", "Intacte"],
    "Choix du site",
    "Histologie : biopsie d’une bulle récente (< 48 h) entière, pour situer le clivage (intra- ou sous-épidermique). Immunofluorescence directe : peau péribulleuse saine, transportée dans du sérum physiologique ou un milieu adapté (pas de formol).",
    CEDEF, saisie=unique("+Bulle récente entière", "Érosion ancienne", "Croûte", "Cicatrice pigmentée d’une ancienne bulle")))
C(Carte("dbai-w-bio2", "112-04", "methodologie", "Intérêt de la biopsie", "single", 6,
    "Biopsie pour immunofluorescence directe : conditionnement ?",
    ["Sans formol"],
    ["Congélation", "Transport", "Milieu adapté"],
    "Piège technique",
    "Le fragment destiné à l’immunofluorescence directe ne doit pas être fixé dans le formol : il est envoyé congelé ou dans un milieu de transport adapté (ou sérum physiologique pour un acheminement rapide).",
    CEDEF, saisie=unique("+Sans formol", "Dans du formol", "Dans l’alcool", "À sec, à température ambiante")))
C(Carte("dbai-w-arg", "112-03", "signes", "Diagnostic différentiel", "single", 6,
    "Érosions buccales douloureuses précédant des bulles flasques : diagnostic ?",
    ["Pemphigus vulgaire"],
    ["Muqueuses", "Nikolsky", "Desmogléine 3"],
    "Atteinte muqueuse",
    "Pemphigus vulgaire : érosions muqueuses (buccales) souvent inaugurales, bulles flasques, signe de Nikolsky, adulte de 40-60 ans. Pemphigoïde bulleuse : sujet âgé, prurit, bulles tendues sur placards urticariens, muqueuses rarement atteintes.",
    PNDS, saisie=unique("+Pemphigus vulgaire", "Pemphigoïde bulleuse", "Dermatite herpétiforme", "Épidermolyse bulleuse acquise")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("dbai-x-pb1", "112-02", "signes", "Pemphigoïde bulleuse", "truefalse", 4,
    "Pemphigoïde bulleuse : vrai ou faux ?",
    ["Vrai"],
    ["Âge", "Prurit", "Topographie"],
    "Sémiologie",
    "Pemphigoïde bulleuse : la plus fréquente des dermatoses bulleuses auto-immunes, sujet âgé, prurit intense souvent inaugural, bulles tendues sur peau érythémateuse ou lésions urticariennes, faces de flexion des membres ; muqueuses rarement atteintes.",
    CEDEF, saisie=vrai_faux("V Le prurit est souvent inaugural | Le prurit est rare",
                           "V Les bulles sont tendues | Les bulles sont flasques",
                           "V Les muqueuses sont rarement atteintes | Les muqueuses sont atteintes en premier")))
C(Carte("dbai-x-pb2", "112-02", "signes", "Pemphigoïde : phase prébulleuse", "single", 5,
    "Sujet âgé, prurit intense avec plaques urticariennes sans bulle : diagnostic à évoquer ?",
    ["Pemphigoïde bulleuse"],
    ["Prurit", "Âge", "Biopsie"],
    "Phase prébulleuse",
    "La pemphigoïde peut débuter par une phase prébulleuse : prurit et lésions urticariennes ou eczématiformes. Biopsie et immunofluorescence directe font le diagnostic.",
    CEDEF, saisie=unique("+Pemphigoïde bulleuse", "Pemphigus vulgaire", "Urticaire chronique spontanée", "Gale commune du sujet jeune")))
C(Carte("dbai-x-ifd", "112-02", "biologie", "Biopsie des dermatoses bulleuses", "match", 5,
    "Associez chaque examen à son résultat typique.",
    ["IFD pemphigoïde : linéaire", "IFD pemphigus : résille", "Histologie pemphigoïde : sous-épidermique", "Histologie pemphigus : intraépidermique"],
    ["Peau péribulleuse", "IgG", "C3"],
    "Niveau",
    "Immunofluorescence directe sur peau péribulleuse : dépôts linéaires d’IgG et C3 à la jonction dermo-épidermique dans la pemphigoïde, dépôts intercellulaires en résille dans le pemphigus. Histologie d’une bulle récente : sous-épidermique dans la pemphigoïde, intraépidermique par acantholyse dans le pemphigus.",
    CEDEF, saisie=appariement(("IFD de la pemphigoïde", "Dépôts linéaires jonctionnels"), ("IFD du pemphigus", "Dépôts intercellulaires en résille"), ("Histologie de la pemphigoïde", "Bulle sous-épidermique"), ("Histologie du pemphigus", "Acantholyse intraépidermique"))))
C(Carte("dbai-x-ac", "112-02", "biologie", "Anticorps du pemphigus", "single", 5,
    "Pemphigus : autoanticorps recherchés par ELISA ?",
    ["Anti-desmogléines 1 et 3"],
    ["Desmosome", "Kératinocytes", "Acantholyse"],
    "Cible",
    "Pemphigus : anticorps anti-desmogléine 3 (muqueux) et anti-desmogléine 1 (cutané). Pemphigoïde : anti-BP180 et anti-BP230.",
    PNDS, saisie=unique("+Anti-desmogléines 1 et 3", "Anti-BP180 et anti-BP230", "Anti-transglutaminase", "Anti-nucléaires et anti-ADN natif")))
C(Carte("dbai-x-bio", "112-02", "biologie", "Biopsie de bulle", "single", 5,
    "Dermatose bulleuse : quelle bulle biopsier pour l’histologie ?",
    ["Bulle récente"],
    ["Délai", "Clivage", "Intacte"],
    "48 heures",
    "Biopsie d’une bulle récente (moins de 48 heures) pour l’histologie standard ; biopsie de peau péribulleuse saine pour l’immunofluorescence directe.",
    CEDEF, saisie=unique("+Bulle récente", "Bulle ancienne croûteuse", "Érosion surinfectée", "Cicatrice de bulle ancienne")))
C(Carte("dbai-x-dec", "112-02", "medicaments", "Facteurs déclenchants", "single", 6,
    "Pemphigoïde bulleuse : classe médicamenteuse déclenchante à rechercher ?",
    ["Gliptines"],
    ["Diabète", "Inhibiteurs", "Interrogatoire"],
    "Iatrogénie",
    "On recherche aussi des facteurs déclenchants de pemphigoïde : médicaments (gliptines, diurétiques, neuroleptiques), maladies neurologiques associées (démence, Parkinson, AVC).",
    PNDS, saisie=unique("+Gliptines", "Inhibiteurs de la pompe à protons", "Statines", "Antihistaminiques")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("dbai-u-bul1", "112-06", "signes", "Lésion bulleuse", "single", 4,
    "Érosion arrondie bordée d’une collerette épidermique : lésion initiale ?",
    ["Bulle rompue"],
    ["Toit", "Érosion", "Liquide"],
    "Lésion élémentaire",
    "La bulle est un soulèvement épidermique à contenu liquide de plus de 5 mm ; une érosion arrondie à collerette épidermique témoigne d’une bulle rompue.",
    CEDEF, saisie=unique("+Bulle rompue", "Pustule folliculaire", "Papule excoriée", "Ulcération profonde")))
C(Carte("dbai-u-pb1", "112-06", "maladies", "Pemphigoïde bulleuse", "single", 5,
    "Sujet âgé, bulles tendues sur placards urticariens, prurit : diagnostic ?",
    ["Pemphigoïde bulleuse"],
    ["Prurit", "Âge", "Jonction"],
    "Bulles tendues",
    "La pemphigoïde bulleuse est la dermatose bulleuse auto-immune la plus fréquente : sujet âgé, prurit, bulles tendues sur placards urticariens ; biopsie avec immunofluorescence directe et sérologie anti-BP180/BP230.",
    PNDS, saisie=unique("+Pemphigoïde bulleuse", "Pemphigus vulgaire", "Dermatite herpétiforme", "Impétigo bulleux")))
C(Carte("dbai-u-pb2", "112-06", "biologie", "Diagnostic de la pemphigoïde", "multi", 5,
    "Suspicion de pemphigoïde bulleuse : examens diagnostiques ?",
    ["Biopsie cutanée", "Immunofluorescence directe", "Anticorps anti-BP180"],
    ["Peau", "Jonction", "Sérologie"],
    "Confirmation",
    "Diagnostic : biopsie d’une bulle récente (histologie), immunofluorescence directe en peau péribulleuse (IgG et C3 linéaires à la jonction) et sérologie anti-BP180/BP230.",
    PNDS, saisie=multiple("+Biopsie cutanée", "+Immunofluorescence directe", "+Anticorps anti-BP180", "Dosage des IgE spécifiques", "Patch-tests")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("dbai-g-def1", "112-01", "biologie", "DBAI : diagnostic", "single", 5,
    "Bulle cutanée suspecte de maladie auto-immune : examen confirmant le mécanisme ?",
    ["Immunofluorescence directe"],
    ["Biopsie", "Dépôts"],
    "Diagnostic",
    "Dermatose bulleuse auto-immune : autoanticorps dirigés contre les protéines d’adhésion de l’épiderme (pemphigus, clivage intraépidermique) ou de la jonction dermo-épidermique (pemphigoïdes) ; diagnostic par biopsie (histologie) et immunofluorescence directe.",
    CEDEF, saisie=unique("+Immunofluorescence directe", "Prélèvement bactériologique", "Dosage des IgE totales", "Patch-tests")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("dbai-f-bio1", "112-04", "methodologie", "Biopsie : timing", "single", 5,
    "Dermatose bulleuse : moment idéal des biopsies ?",
    ["Avant tout immunosuppresseur"],
    ["Traitement", "Faux négatif"],
    "Chronologie",
    "Biopsies d’une dermatose bulleuse : bulle récente entière pour l’histologie (formol), peau périlésionnelle pour l’immunofluorescence directe (sans formol : azote liquide, ou sérum physiologique pour un acheminement rapide), si possible avant tout traitement immunosuppresseur ; l’IFD positive confirme le caractère auto-immun.",
    CEDEF, saisie=unique("+Avant tout immunosuppresseur", "Après 1 mois de corticoïdes", "À la guérison", "Après les dermocorticoïdes")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("dbai-b-aut1", "112-05", "etiologies", "Bulles non auto-immunes", "multi", 4,
    "Causes de bulles non auto-immunes ?",
    ["Brûlure, contact, toxidermie, impétigo, épidermolyse staphylococcique"],
    ["Physique", "Infection"],
    "Causes",
    "Autres causes de bulles : causes physiques (brûlures, gelures, bulles de coma, frottements), dermatite de contact bulleuse, piqûres d’insectes, infections (impétigo bulleux, épidermolyse staphylococcique, herpès, varicelle), toxidermies (érythème pigmenté fixe, syndromes de Stevens-Johnson/Lyell), porphyrie cutanée tardive, épidermolyses bulleuses héréditaires.",
    CEDEF, saisie=multiple("+Dermatite de contact bulleuse", "+Épidermolyse staphylococcique", "+Bulles de coma", "Psoriasis en plaques", "Vitiligo")))
C(Carte("dbai-b-aut2", "112-05", "maladies", "Épidermolyse héréditaire", "single", 5,
    "Bulles aux frottements depuis la naissance : diagnostic ?",
    ["Épidermolyse bulleuse héréditaire"],
    ["Génétique", "Collagène"],
    "Congénital",
    "Les épidermolyses bulleuses héréditaires donnent des bulles aux frottements dès la naissance.",
    CEDEF, saisie=unique("+Épidermolyse bulleuse héréditaire", "Pemphigoïde bulleuse", "Impétigo", "Porphyrie cutanée tardive")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("bul-m-pem1", "112-08", "signes", "Pemphigus vulgaire", "multiple", 5,
    "Pemphigus vulgaire : aspect typique ?",
    ["Érosions buccales", "Bulles flasques", "Signe de Nikolsky"],
    ["Acantholyse", "Muqueuses"],
    "Aspect",
    "Pemphigus vulgaire : érosions muqueuses buccales (gencives, palais) précédant souvent l’atteinte cutanée, parfois génitales ; bulles flasques, érosions post-bulleuses (cuir chevelu, tronc) ; signe de Nikolsky (décollement de l’épiderme sain par frottement).",
    PNDS, saisie=multiple("+Érosions buccales", "+Bulles flasques", "+Signe de Nikolsky", "Bulles tendues sur peau urticarienne", "Prurit intense isolé")))
C(Carte("bul-m-pem2", "112-08", "maladies", "Pemphigus et pemphigoïde", "match", 5,
    "Associer maladie bulleuse et caractéristique",
    ["Associer"],
    ["Bulle", "Clivage"],
    "Distinction",
    "Pemphigus : bulles flasques, intraépidermiques, Nikolsky positif, atteinte muqueuse fréquente. Pemphigoïde bulleuse : sujet âgé, bulles tendues sur placards urticariens, prurit, sous-épidermiques, muqueuses rarement atteintes.",
    PNDS, saisie=appariement(("Pemphigus", "Bulles flasques"), ("Pemphigoïde bulleuse", "Bulles tendues"), ("Pemphigus vulgaire", "Érosions buccales"))))

# --- couverture 2026-12 (vague 16) ---
C(Carte("dbai-r-dg1", "112-03", "maladies", "Maladies bulleuses auto-immunes", "match", 5,
    "Associer tableau et maladie bulleuse",
    ["Associer"],
    ["Bulles", "Terrain"],
    "Diagnostic",
    "Pemphigoïde bulleuse : sujet âgé, grandes bulles tendues prurigineuses, muqueuses rarement atteintes ; pemphigus vulgaire : adulte de 40 à 60 ans, érosions buccales, bulles flasques sur peau saine ; pemphigoïde des muqueuses : atteinte muqueuse prédominante cicatricielle, risque oculaire ; dermatite herpétiforme : vésicules prurigineuses des coudes, maladie cœliaque.",
    CEDEF, saisie=appariement(("Bulles tendues du sujet âgé", "Pemphigoïde bulleuse"), ("Érosions buccales, bulles flasques", "Pemphigus vulgaire"), ("Synéchies conjonctivales", "Pemphigoïde des muqueuses"), ("Vésicules des coudes", "Dermatite herpétiforme"))))
C(Carte("dbai-r-pb1", "112-07", "signes", "Pemphigoïde bulleuse : aspect", "multiple", 4,
    "Pemphigoïde bulleuse : à quoi ressemblent les lésions ?",
    ["Bulles tendues", "Contenu clair", "Fond érythémateux", "Prurit"],
    ["Âgé", "Grande taille"],
    "Aspect",
    "Grandes bulles tendues à contenu clair, sur fond érythémateux ou sur peau saine, avec érosions post-bulleuses, plaques urticariennes, prurit intense ; muqueuse buccale habituellement respectée.",
    CEDEF, saisie=multiple("+Bulles tendues", "+Contenu clair", "+Fond érythémateux", "+Prurit", "Atteinte buccale au premier plan", "Signe de Nikolsky en peau saine")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("dbai-c-bul1", "112-06", "signes", "Définition de la bulle", "unique", 2,
    "Bulle : taille minimale ?",
    ["Plus de 5 mm"],
    ["Liquide", "Lésion élémentaire"],
    "Définition",
    "La bulle est un soulèvement épidermique à contenu liquide clair de plus de 5 mm ; en dessous, c’est une vésicule ; les bulles se rompent vite, l’érosion post-bulleuse est arrondie.",
    CEDEF, saisie=unique("+Plus de 5 mm", "Plus de 5 cm", "Moins de 1 mm", "Plus de 20 mm")))
C(Carte("dbai-c-bul2", "112-06", "maladies", "Pemphigoïde bulleuse", "multiple", 3,
    "Pemphigoïde bulleuse : aspect typique ?",
    ["Bulles tendues", "Placards urticariens", "Prurit"],
    ["Sujet âgé", "Auto-immun"],
    "Sémiologie",
    "La pemphigoïde bulleuse est la dermatose bulleuse auto-immune la plus fréquente : sujet âgé, prurit, bulles tendues à contenu clair sur placards urticariens ou eczématiformes, sans atteinte muqueuse habituelle, Nikolsky négatif.",
    PNDS, saisie=multiple("+Bulles tendues", "+Placards urticariens", "+Prurit", "Atteinte buccale habituelle", "Signe de Nikolsky positif")))
C(Carte("dbai-c-bul3", "112-06", "maladies", "Bulle tendue ou flasque", "match", 3,
    "Dermatose bulleuse auto-immune et aspect : appariez.",
    ["Appariement"],
    ["Clivage", "Auto-immun"],
    "Comparaison",
    "Pemphigoïde bulleuse : bulles tendues, clivage sous-épidermique, sujet âgé, la plus fréquente. Pemphigus : bulles flasques et érosions, atteinte muqueuse buccale, clivage intraépidermique, Nikolsky positif.",
    PNDS, saisie=appariement(("Pemphigoïde bulleuse", "Bulles tendues"), ("Pemphigus vulgaire", "Érosions buccales"), ("Clivage intraépidermique", "Nikolsky positif"))))
C(Carte("dbai-c-bul4", "112-06", "maladies", "Dermatose bulleuse la plus fréquente", "unique", 2,
    "Dermatose bulleuse auto-immune la plus fréquente ?",
    ["Pemphigoïde bulleuse"],
    ["Âgé", "Fréquence"],
    "Épidémiologie",
    "La pemphigoïde bulleuse est la plus fréquente, surtout chez le sujet âgé.",
    PNDS, saisie=unique("+Pemphigoïde bulleuse", "Pemphigus vulgaire", "Dermatite herpétiforme", "Épidermolyse bulleuse acquise")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("dbai-p-def1", "112-01", "maladies", "Pemphigus et pemphigoïde", "match", 3,
    "Caractéristique et dermatose bulleuse : appariez.",
    ["Appariement"],
    ["Peau", "Bulles"],
    "Définition",
    "Pemphigus : bulles flasques sur clivage intraépidermique (perte de cohésion entre kératinocytes, acantholyse), érosions muqueuses fréquentes. Pemphigoïde bulleuse : bulles tendues sur base érythémateuse, clivage sous-épidermique, sujet âgé, muqueuses rarement touchées. Dermatose à IgA linéaire : dépôts linéaires d’IgA à la jonction.",
    CEDEF, saisie=appariement(("Bulles flasques, érosions muqueuses", "Pemphigus"), ("Bulles tendues du sujet âgé", "Pemphigoïde bulleuse"), ("Dépôts linéaires d’IgA", "Dermatose à IgA linéaire"))))
C(Carte("dbai-p-def2", "112-01", "mecanismes", "Clivage du pemphigus", "unique", 4,
    "Pemphigus : mécanisme de la bulle ?",
    ["Perte de cohésion entre kératinocytes"],
    ["Peau", "Desmosomes"],
    "Mécanisme",
    "Dans le pemphigus, les auto-anticorps anti-desmogléines entraînent une perte de cohésion entre kératinocytes (acantholyse) avec un clivage intraépidermique et des bulles flasques.",
    CEDEF, saisie=unique("+Perte de cohésion entre kératinocytes", "Décollement de la jonction dermo-épidermique", "Nécrose du derme profond", "Vascularite des petits vaisseaux")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("dbai-x2-pb1", "112-07", "maladies", "Pemphigoïde bulleuse", "truefalse", 2,
    "Signes d’une pemphigoïde bulleuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bulle", "Sujet âgé"],
    "Aspect",
    "Pemphigoïde bulleuse : sujet âgé, prurit, bulles tendues de grande taille sur peau saine ou érythémateuse, avec érosions post-bulleuses, signe de Nikolsky négatif ; muqueuse buccale habituellement respectée.",
    CEDEF, saisie=vrai_faux("V Bulles tendues | Bulles flasques", "V Muqueuse buccale habituellement respectée | Atteinte buccale habituelle", "V Prurit fréquent | Prurit absent")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("dbai-z2-bul1", "112-06", "signes", "Bulle ou vésicule", "match", 2,
    "Associer chaque lésion élémentaire à sa définition.",
    ["Appariement"],
    ["Peau", "Sémiologie"],
    "Lésions",
    "Bulle : soulèvement épidermique à contenu liquide clair de plus de 5 mm ; vésicule : moins de 5 mm ; pustule : contenu purulent ; érosion : perte de substance épidermique (bulle rompue, collerette). Les bulles se rompent vite dans les atteintes intraépidermiques (pemphigus).",
    CEDEF, saisie=appariement(("Bulle", "Liquide clair de plus de 5 mm"), ("Vésicule", "Liquide clair de moins de 5 mm"), ("Pustule", "Contenu purulent"), ("Érosion", "Perte de substance superficielle"))))

# --- couverture 2026-12 (vague 33) ---
C(Carte("dbai-a3-ifd1", "112-04", "biologie", "Biopsie pour immunofluorescence directe", "unique", 2,
    "Dermatose bulleuse : site de la biopsie pour l’immunofluorescence directe ?",
    ["Peau périlésionnelle saine"],
    ["Bulle", "Auto-immun"],
    "Site",
    "Biopsies avant tout immunosuppresseur si possible : bulle récente entière pour l’histologie (formol) ; peau péribulleuse saine pour l’IFD, sans formol (congelée ou sérum physiologique pour un acheminement rapide) ; l’IFD sur peau lésée est mal interprétable ; une IFD positive confirme le caractère auto-immun.",
    CEDEF, saisie=unique("+Peau périlésionnelle saine", "Peau de la bulle récente", "Érosion post-bulleuse fraîche du tronc", "Cicatrice ancienne")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("dbai-b3-pb1", "112-01", "maladies", "Pemphigoïde bulleuse : clinique", "unique", 2,
    "Sujet âgé, bulles tendues prurigineuses, muqueuses épargnées : diagnostic ?",
    ["Pemphigoïde bulleuse"],
    ["Bulle", "Âgé"],
    "Diagnostic",
    "Dermatoses bulleuses auto-immunes : autoanticorps dirigés soit contre les desmosomes (intraépidermiques : pemphigus, bulles flasques, érosions muqueuses, signe de Nikolsky), soit contre la jonction dermo-épidermique (sous-épidermiques : pemphigoïde bulleuse du sujet âgé, bulles tendues prurigineuses, muqueuses rarement touchées) ; diagnostic par biopsie et immunofluorescence directe.",
    CEDEF, saisie=unique("+Pemphigoïde bulleuse", "Pemphigus vulgaire", "Syndrome de Lyell", "Impétigo bulleux staphylococcique")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("dbai-f3-sero1", "112-04", "biologie", "Dermatose bulleuse : sérologie", "unique", 3,
    "Pemphigoïde bulleuse : anticorps sériques recherchés ?",
    ["Anti-BP180 et anti-BP230"],
    ["Bulle", "Anticorps"],
    "Anticorps",
    "Dermatose bulleuse auto-immune : biopsie d’une bulle récente (histologie : clivage sous-épidermique ou intraépidermique), biopsie de peau périlésionnelle sans formol (immunofluorescence directe : dépôts linéaires IgG et C3 à la jonction dans la pemphigoïde, en mailles dans le pemphigus) ; sérologie : ELISA anti-BP180 et BP230 (pemphigoïde), anti-desmogléines 1 et 3 (pemphigus).",
    PNDS, saisie=unique("+Anti-BP180 et anti-BP230", "Anti-desmogléine 3", "Anti-transglutaminase épidermique", "Anti-ADN natif")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("dbai-g3-bp1", "112-01", "prises-en-charge", "Pemphigoïde bulleuse : traitement", "unique", 2,
    "Pemphigoïde bulleuse : traitement de première intention ?",
    ["Dermocorticoïde très fort"],
    ["Bulles", "Sujet âgé"],
    "Traitement",
    "Pemphigoïde bulleuse : dermatose bulleuse auto-immune sous-épidermique la plus fréquente (sujet âgé, terrain neurologique) ; traitement de première intention : dermocorticoïdes très forts (propionate de clobétasol) en applications sur tout le corps, décroissance progressive ; corticoïdes généraux réservés ; éviter les facteurs (gliptines).",
    PNDS, saisie=unique("+Dermocorticoïde très fort", "Antihistaminique oral", "Antibiotique local", "Photothérapie UVB trois fois par semaine")))
C(Carte("dbai-g3-nik1", "112-06", "signes", "Bulles : signe de Nikolsky", "multiple", 3,
    "Signe de Nikolsky positif : dermatoses évoquées ?",
    ["Syndrome de Lyell", "Pemphigus vulgaire", "Épidermolyse staphylococcique"],
    ["Bulles", "Peau"],
    "Nikolsky",
    "Signe de Nikolsky : décollement cutané provoqué par une pression tangentielle sur peau saine ; positif dans les nécroses épidermiques (Stevens-Johnson, Lyell), le pemphigus (clivage intraépidermique) et l’épidermolyse staphylococcique ; négatif dans la pemphigoïde bulleuse (bulles tendues).",
    CEDEF, saisie=multiple("+Syndrome de Lyell", "+Pemphigus vulgaire", "+Épidermolyse staphylococcique", "Pemphigoïde bulleuse", "Dermatite herpétiforme")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("dbai-l3-bio1", "112-04", "prises-en-charge", "Dermatose bulleuse : biopsie", "multiple", 2,
    "Biopsies d’une dermatose bulleuse : modalités correctes ?",
    ["Biopsie avant immunosuppresseur si possible", "Fragment d’IFD non fixé dans le formol", "IFD sur peau péri-bulleuse"],
    ["Bulle", "Auto-immun"],
    "Prélèvements",
    "Deux biopsies avant tout traitement immunosuppresseur si possible : une bulle récente entière pour l’histologie (formol), une biopsie de peau péri-bulleuse pour l’immunofluorescence directe, non fixée dans le formol (azote liquide, ou sérum physiologique pour un acheminement rapide) ; la peau lésée est mal interprétable en IFD ; l’IFD positive confirme le caractère auto-immun, une IFD négative fait reconsidérer le diagnostic ; sérologie ELISA anti-BP180, anti-desmogléines.",
    CEDEF, saisie=multiple("+Biopsie avant immunosuppresseur si possible", "+Fragment d’IFD non fixé dans le formol", "+IFD sur peau péri-bulleuse", "IFD au centre de la lésion", "Biopsie d’une bulle ancienne surinfectée")))
C(Carte("dbai-l3-ac1", "112-01", "mecanismes", "Dermatoses bulleuses : cibles", "single", 2,
    "Pemphigus : cible des autoanticorps ?",
    ["Desmogléines des desmosomes"],
    ["Bulle", "Anticorps"],
    "Cible",
    "Les dermatoses bulleuses auto-immunes sont dues à des autoanticorps dirigés contre des protéines d’adhésion : soit contre les desmosomes (desmogléines : pemphigus, bulle intra-épidermique par acantholyse, muqueuses souvent touchées), soit contre la jonction dermo-épidermique (hémidesmosomes BP180/BP230 : pemphigoïde bulleuse du sujet âgé, terrain neurologique, muqueuses rarement touchées, dermocorticoïdes en première intention) ; diagnostic par biopsie et IFD.",
    CEDEF, saisie=unique("+Desmogléines des desmosomes", "BP180 des hémidesmosomes", "Collagène VII", "Transglutaminase épidermique")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("dbai-m3-bul1", "112-06", "signes", "Lésion bulleuse : sémiologie", "truefalse", 2,
    "Sémiologie d’une lésion bulleuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bulle", "Peau"],
    "Bulle",
    "La bulle est un soulèvement épidermique à contenu liquide clair de plus de 5 mm ; une érosion arrondie à collerette épidermique témoigne d’une bulle rompue ; bulle sous-épidermique (pemphigoïde : toit épais, bulles tendues, sujet âgé, sans atteinte muqueuse habituelle) ; bulle intraépidermique (pemphigus : toit fragile, les bulles se rompent vite, érosions muqueuses) ; signe de Nikolsky : décollement cutané provoqué par une pression tangentielle sur peau saine.",
    CEDEF, saisie=vrai_faux("V Bulle : plus de 5 mm | Bulle : moins de 1 mm", "V Intraépidermique : toit fragile | Intraépidermique : toit épais tendu", "F Nikolsky : pression sur une bulle | Nikolsky : pression tangentielle sur peau saine")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("dbai-o3-bio1", "112-04", "biologie", "Dermatose bulleuse : biopsies", "match", 2,
    "Associer chaque biopsie de dermatose bulleuse à son site et son transport",
    ["Appariement"],
    ["Dermatologie", "Histologie"],
    "Biopsie",
    "Deux biopsies avant tout traitement immunosuppresseur si possible : une biopsie d’une bulle récente fixée dans le formol pour l’histologie (niveau du clivage) ; une biopsie en peau péribulleuse non lésée pour l’immunofluorescence directe (IFD), ne doit pas être fixée dans le formol mais congelée ou transportée dans du sérum physiologique ou un milieu adapté ; l’IFD positive confirme le caractère auto-immun ; une IFD négative fait reconsidérer le diagnostic.",
    CEDEF, saisie=appariement(("Histologie standard", "Bulle récente fixée au formol"), ("Immunofluorescence directe", "Peau péribulleuse non fixée"), ("IFD positive", "Caractère auto-immun"), ("IFD négative", "Reconsidérer le diagnostic"))))
C(Carte("dbai-o3-def1", "112-01", "maladies", "Dermatoses bulleuses auto-immunes : niveau du clivage", "match", 2,
    "Associer chaque dermatose bulleuse auto-immune à ses caractéristiques",
    ["Appariement"],
    ["Bulle", "Autoanticorps"],
    "Définition",
    "Les dermatoses bulleuses auto-immunes sont dues à des autoanticorps dirigés contre des protéines d’adhésion de la peau : pemphigus (bulle intra-épidermique par acantholyse, les auto-anticorps anti-desmogléines entraînent une perte de cohésion entre kératinocytes, atteinte muqueuse fréquente) ; pemphigoïde bulleuse (bulle sous-épidermique, anti-BP180/BP230, sujet âgé, terrain neurologique, muqueuses rarement touchées ; dermocorticoïdes forts en traitement de première intention).",
    CEDEF, saisie=appariement(("Anti-desmogléines", "Pemphigus"), ("Bulle sous-épidermique du sujet âgé", "Pemphigoïde bulleuse"), ("Clivage par acantholyse", "Bulle intra-épidermique"), ("Dermocorticoïdes forts en première intention", "Pemphigoïde"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("dbai-q3-ifd1", "112-04", "biologie", "Dermatose bulleuse : biopsie pour IFD", "truefalse", 2,
    "Biopsie pour immunofluorescence directe d’une dermatose bulleuse : site et transport, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Dermatologie", "Histologie"],
    "Biopsie",
    "Dermatose bulleuse : biopsie d’une bulle récente entière pour l’histologie standard (formol) ; biopsie de peau péri-bulleuse (non lésée) pour l’immunofluorescence directe, transportée dans un milieu de transport adapté (Michel) ou dans du sérum physiologique pour un acheminement rapide ; une biopsie de la peau lésée pour l’IFD est mal interprétable.",
    CEDEF, saisie=vrai_faux("V Peau péri-bulleuse | Bulle elle-même", "V Sérum physiologique si acheminement rapide | Formol pour l’IFD", "F Peau lésée bien interprétable en IFD | Peau lésée mal interprétable en IFD")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("dbai-r3-neu1", "112-02", "maladies", "Pemphigoïde bulleuse : terrain", "multiple", 2,
    "Pemphigoïde bulleuse : maladies associées fréquentes ?",
    ["Démence", "Maladie de Parkinson", "Antécédent d’AVC"],
    ["Bulles", "Sujet âgé"],
    "Terrain",
    "La pemphigoïde bulleuse est la plus fréquente des dermatoses bulleuses auto-immunes : sujet âgé, prurit, bulles tendues sur base érythémateuse aux faces de flexion des membres ; maladies neurologiques associées (démence, maladie de Parkinson, AVC) ; on recherche aussi des facteurs déclenchants de pemphigoïde (gliptines, diurétiques).",
    CEDEF, saisie=multiple("+Démence", "+Maladie de Parkinson", "+Antécédent d’AVC", "Maladie de Crohn", "Sarcoïdose")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("dbai-s3-ifd1", "112-04", "biologie", "Biopsie pour IFD : transport", "unique", 2,
    "Biopsie pour immunofluorescence directe : milieu de transport ?",
    ["Liquide de Michel ou congélation"],
    ["Peau", "Bulles"],
    "Transport",
    "Dermatose bulleuse : deux biopsies : une bulle récente (moins de 48 heures) pour l’histologie standard (niveau du clivage) et une en peau péribulleuse pour l’immunofluorescence directe, dans un milieu de transport adapté (liquide de Michel ou congelée) ; anticorps sériques par ELISA (anti-BP180/BP230 ; anti-desmogléines 1 et 3 du pemphigus).",
    CEDEF, saisie=unique("+Liquide de Michel ou congélation", "Formol tamponné comme l’histologie standard", "Alcool", "Sérum physiologique 7 jours")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-112-01", "112-02", "signes", "Pemphigoïde bulleuse", "unique", 6,
    "Pemphigoïde : que montre la recherche du signe de Nikolsky ?",
    ["Négatif"],
    ["Clivage sous-épidermique", "Bulles tendues"],
    "Sémiologie",
    "Il est positif dans le pemphigus et le Lyell.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Négatif", "Positif partout", "Positif sur les plaques", "Positif aux paumes")))
C(Carte("v70-112-02", "112-03", "maladies", "Dermatoses bulleuses", "unique", 7,
    "Vésicules des coudes et des fesses, maladie cœliaque : quel diagnostic cutané ?",
    ["Dermatite herpétiforme"],
    ["IgA au sommet des papilles", "Prurit intense"],
    "Diagnostic",
    "Régime sans gluten et dapsone.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Dermatite herpétiforme", "Eczéma nummulaire", "Pemphigoïde", "Gale")))
C(Carte("v70-112-03", "112-05", "etiologies", "Bulles", "unique", 6,
    "Bulles du dos des mains au soleil, peau fragile : quelle maladie ?",
    ["Porphyrie cutanée tardive"],
    ["Alcool, hépatite C, fer", "Hyperpilosité des tempes"],
    "Étiologie",
    "Porphyrines urinaires élevées, saignées efficaces.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Porphyrie cutanée tardive", "Pemphigus vulgaire", "Lupus aigu", "Lyell")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-112-04", "112-03", "maladies", "Dermatoses bulleuses", "unique", 7,
    "Bulles autour de l’ombilic chez une femme enceinte : quelle maladie ?",
    ["Pemphigoïde gestationnelle"],
    ["Prurit", "C3 linéaire à la jonction"],
    "Diagnostic",
    "Autrefois appelée herpès gestationis, sans lien avec un virus.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Pemphigoïde gestationnelle", "Pemphigus vulgaire", "Prurigo", "Gale")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-112-05", "112-04", "biologie", "Dermatose bulleuse", "unique", 7,
    "Dermatose bulleuse auto-immune : quel test sanguin cherche les anticorps en premier ?",
    ["Immunofluorescence indirecte"],
    ["Sérum du patient sur peau humaine", "ELISA ensuite"],
    "Biologie",
    "Le taux d’anticorps suit l’activité du pemphigus.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Immunofluorescence indirecte", "Électrophorèse", "Complément total", "Tryptase")))
C(Carte("v70-112-06", "112-07", "imagerie", "Pemphigoïde", "unique", 8,
    "Pemphigoïde : quel aspect du dépôt d’IgG en immunofluorescence ?",
    ["Linéaire sur la membrane basale"],
    ["Fragment de peau saine péribulleuse", "C3 associé"],
    "Imagerie",
    "En mailles : pemphigus. Granuleux à IgA : dermatite herpétiforme.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Linéaire sur la membrane basale", "En mailles entre kératinocytes", "Granuleux aux pointes des papilles", "En cible autour des poils")))
C(Carte("v70-112-07", "112-08", "signes", "Pemphigus", "unique", 7,
    "Pemphigus vulgaire : quelle zone est atteinte en premier ?",
    ["Muqueuse buccale"],
    ["Mange douloureusement", "Précède la peau de plusieurs mois"],
    "Sémiologie",
    "Tout aphte traînant plus d’un mois se biopsie.",
    ("HAS-Centres de référence MALIBUL · PNDS pemphigoïde bulleuse (2021) et pemphigus (2018)", "https://www.has-sante.fr"), saisie=unique("+Muqueuse buccale", "Plantes des pieds", "Cuir chevelu", "Plis inguinaux")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-112-08", "112-02", "imagerie", "Dermatose bulleuse", "unique", 7,
    "Bulle fraîche : où prélever pour l’immunofluorescence directe ?",
    ["Peau péribulleuse"],
    ["Transport à l’état congelé", "Non dans le formol"],
    "Imagerie",
    "Deuxième biopsie pour l’histologie.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Peau péribulleuse", "Centre de la bulle", "Croûte", "Muqueuse saine à distance")))
C(Carte("v70-112-09", "112-03", "biologie", "Dermatoses bulleuses", "unique", 7,
    "Pemphigus : quel aspect en immunofluorescence directe ?",
    ["Résille"],
    ["IgG entre les kératinocytes", "Acantholyse"],
    "Biologie",
    "Pemphigoïde : linéaire.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Résille", "Ligne continue", "Granuleux papillaire", "Absence de dépôt")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-112-10", "112-05", "etiologies", "Dermatoses bulleuses", "unique", 7,
    "Bulles après la prise d’un même médicament, au même endroit : quel diagnostic ?",
    ["Érythème pigmenté fixe"],
    ["Placard rond violacé", "Séquelle brune"],
    "Étiologie",
    "Paracétamol, AINS, sulfamides.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Érythème pigmenté fixe", "Pemphigus", "Dermite des prés", "Impétigo")))
C(Carte("v70-112-11", "112-08", "mecanismes", "Dermatoses bulleuses", "unique", 7,
    "Pemphigus vulgaire : où est le clivage ?",
    ["Dans l’épiderme"],
    ["Suprabasal", "Bulles fragiles"],
    "Mécanisme",
    "Pemphigoïde : jonctionnel.",
    ("HAS-Centres de référence MALIBUL · PNDS pemphigoïde bulleuse (2021) et pemphigus (2018)", "https://www.has-sante.fr"), saisie=unique("+Dans l’épiderme", "Sous l’épiderme", "Dans le derme", "Dans l’hypoderme")))
C(Carte("v71-112-01", "112-01", "imagerie", "Peau sous fluorescence", "unique", 5,
    "Comment met-on en évidence les dépôts d’anticorps d’une pemphigoïde ?",
    ["Immunofluorescence directe"],
    ["Biopsie en peau péribulleuse", "Dépôts d’IgG et C3"],
    "Examen",
    "Un second fragment part en histologie standard.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Immunofluorescence directe", "Culture virale", "Cytologie", "Lampe de Wood")))
C(Carte("v71-112-02", "112-01", "mecanismes", "Ciment des cellules", "unique", 7,
    "Quelle protéine attaquent les anticorps du pemphigus ?",
    ["Desmogléine"],
    ["Desmosomes", "Bulle dans l’épiderme"],
    "Protéine",
    "La pemphigoïde vise l’hémidesmosome, sous l’épiderme.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Desmogléine", "Collagène VII", "Filaggrine", "Élastine")))
C(Carte("v71-112-03", "112-01", "medicaments", "Crème très forte", "unique", 5,
    "Quel traitement local soigne la pemphigoïde bulleuse ?",
    ["Dermocorticoïde très fort"],
    ["Clobétasol", "10 à 30 g par jour"],
    "Traitement",
    "Aussi efficace qu’un corticoïde oral, avec moins de décès.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Dermocorticoïde très fort", "Antifongique", "Rétinoïde", "Antiseptique iodé")))
C(Carte("v71-112-04", "112-01", "maladies", "Bulles fragiles", "unique", 4,
    "Quelle dermatose bulleuse débute souvent par la bouche ?",
    ["Pemphigus vulgaire"],
    ["Bulles flasques", "Nikolsky positif"],
    "Dermatose",
    "Sans traitement, elle était mortelle ; rituximab et corticoïdes l’ont changée.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Pemphigus vulgaire", "Pemphigoïde bulleuse", "Dermatite herpétiforme", "Porphyrie")))
C(Carte("v71-112-05", "112-03", "maladies", "Bulles et grossesse", "unique", 7,
    "Quelle maladie bulleuse débute autour de l’ombilic pendant la grossesse ?",
    ["Pemphigoïde gestationnelle"],
    ["Deuxième moitié", "Récidive aux grossesses suivantes"],
    "Maladie",
    "Dermocorticoïdes, et surveillance de la croissance du fœtus.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Pemphigoïde gestationnelle", "Pemphigus vulgaire", "Impétigo herpétiforme", "Prurigo gravidique")))
C(Carte("v71-112-06", "112-03", "imagerie", "Dessin de résille", "unique", 6,
    "Quelle maladie dessine une résille en immunofluorescence cutanée ?",
    ["Pemphigus"],
    ["IgG entre les kératinocytes", "Desmogléines"],
    "Maladie",
    "Un dépôt linéaire de la jonction évoque la pemphigoïde.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Pemphigus", "Pemphigoïde", "Lupus", "Dermatite herpétiforme")))
C(Carte("v71-112-07", "112-03", "maladies", "Coudes et gluten", "unique", 5,
    "Quelle maladie bulleuse accompagne la maladie cœliaque ?",
    ["Dermatite herpétiforme"],
    ["IgA dans les papilles", "Dapsone"],
    "Maladie",
    "Le régime sans gluten est le traitement de fond.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Dermatite herpétiforme", "Pemphigus foliacé", "Porphyrie", "Impétigo")))
C(Carte("v71-112-08", "112-06", "signes", "Rond, humide, collerette", "unique", 4,
    "Une érosion ronde à bordure décollée : quelle lésion l’a précédée ?",
    ["Bulle rompue"],
    ["Lésion primitive disparue", "Chercher des éléments intacts"],
    "Lésion",
    "La biopsie se fait en bordure d’un élément récent.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Bulle rompue", "Papule excoriée", "Nodule ulcéré", "Plaque squameuse")))
C(Carte("v71-112-09", "112-01", "mecanismes", "Des anticorps contre soi", "unique", 4,
    "Pemphigoïde ou pemphigus : quel est le point commun immunologique ?",
    ["Autoanticorps contre l’adhésion cutanée"],
    ["IFD indispensable", "IgG ou IgA"],
    "Mécanisme",
    "La cible change selon la maladie.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Autoanticorps contre l’adhésion cutanée", "Lymphocytes contre les kératinocytes infectés", "Complexes immuns dans les vaisseaux du derme", "IgE contre un allergène de contact")))
C(Carte("v71-112-10", "112-01", "mecanismes", "Le ciment lâche", "unique", 4,
    "Acantholyse : que se passe-t-il dans l’épiderme ?",
    ["Perte de cohésion entre kératinocytes"],
    ["Desmogléines", "Bulle flasque"],
    "Mécanisme",
    "Le signe de Nikolsky en est la traduction clinique.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Perte de cohésion entre kératinocytes", "Décollement sous la membrane basale", "Œdème du derme papillaire", "Prolifération de la couche cornée")))
C(Carte("v71-112-11", "112-03", "imagerie", "Un grillage entre les cellules", "unique", 4,
    "IgG et C3 autour de chaque kératinocyte : quel dessin en fluorescence ?",
    ["Résille"],
    ["Anti-desmogléines", "Clivage intraépidermique"],
    "Dessin",
    "La pemphigoïde donne un dépôt linéaire sur la membrane basale.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Résille", "Bande linéaire", "Amas granuleux", "Cercle unique")))
C(Carte("v71-112-12", "112-02", "biologie", "La colle entre les cellules", "unique", 2,
    "Bulles flasques et érosions buccales : quels anticorps doser ?",
    ["Anti-desmogléines 1 et 3"],
    ["Acantholyse", "Signe de Nikolsky"],
    "Anticorps",
    "Leur taux suit l’activité de la maladie.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Anti-desmogléines 1 et 3", "Anti-BP180 et BP230", "Anti-transglutaminase", "Anti-Ro et La")))
C(Carte("v71-112-13", "112-02", "imagerie", "Choisir la bonne lésion", "unique", 2,
    "Histologie d’une dermatose à bulles : quelle lésion prélever ?",
    ["Bulle récente"],
    ["Moins de 48 heures", "Formol"],
    "Lésion",
    "Une lésion ancienne est réépithélialisée et trompeuse.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Bulle récente", "Bulle ancienne croûteuse", "Érosion surinfectée", "Cicatrice")))
C(Carte("v71-112-14", "112-02", "etiologies", "Un antidiabétique suspect", "unique", 2,
    "Diabétique octogénaire, bulles tendues : quelle classe récemment ajoutée suspecter ?",
    ["Gliptines"],
    ["Inhibiteur de DPP-4", "Arrêt définitif"],
    "Classe",
    "L’arrêt du médicament aide à la rémission.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Gliptines", "Biguanides", "Sulfamides hypoglycémiants", "Insulines")))
C(Carte("v71-112-15", "112-02", "signes", "La peau ne glisse pas", "unique", 2,
    "Bulles tendues du sujet âgé : que donne le frottement de la peau saine ?",
    ["Négatif"],
    ["Clivage sous l’épiderme", "Peau urticarienne"],
    "Résultat",
    "Le clivage est profond, sous l’épiderme.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Négatif", "Positif sur le tronc", "Positif sur les muqueuses", "Douteux")))
C(Carte("v71-112-16", "112-02", "imagerie", "Juste à côté", "unique", 2,
    "Chercher des dépôts d’IgG et C3 : quel fragment prélever ?",
    ["Peau péribulleuse"],
    ["Transport à l’état frais", "Un centimètre du bord"],
    "Fragment",
    "Au centre de la lésion, les dépôts sont détruits.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Peau péribulleuse", "Toit de la bulle", "Peau du pli controlatéral", "Liquide de vésicule")))
C(Carte("v71-112-17", "112-08", "signes", "Des mois d’ulcérations avant la peau", "unique", 1,
    "Érosions douloureuses traînantes puis bulles flasques : où le pemphigus a-t-il débuté ?",
    ["Muqueuse buccale"],
    ["Gêne à l’alimentation", "Biopsie en bordure"],
    "Siège",
    "Le dentiste est souvent consulté en premier.",
    ("HAS-Centres de référence MALIBUL · PNDS pemphigoïde bulleuse (2021) et pemphigus (2018)", "https://www.has-sante.fr"), saisie=unique("+Muqueuse buccale", "Cuir chevelu", "Paume des mains", "Plis inguinaux")))
C(Carte("v71-112-18", "112-08", "mecanismes", "Le toit se décolle", "unique", 2,
    "Acantholyse à la biopsie : à quel niveau la peau se fend-elle ?",
    ["Dans l’épiderme"],
    ["Anticorps anti-desmogléines", "Bulle flasque"],
    "Niveau",
    "Les desmosomes ne tiennent plus.",
    ("HAS-Centres de référence MALIBUL · PNDS pemphigoïde bulleuse (2021) et pemphigus (2018)", "https://www.has-sante.fr"), saisie=unique("+Dans l’épiderme", "Sous la membrane basale", "Dans le derme profond", "Dans l’hypoderme")))
C(Carte("v71-112-19", "112-05", "maladies", "Toujours au même endroit", "unique", 2,
    "Tache brune résiduelle qui se ravive à chaque prise d’un comprimé : quel diagnostic ?",
    ["Érythème pigmenté fixe"],
    ["Moins de 48 heures après la prise", "Lèvres et organes génitaux"],
    "Diagnostic",
    "Le médicament responsable est contre-indiqué à vie.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Érythème pigmenté fixe", "Érythème polymorphe", "Eczéma de contact", "Urticaire chronique")))
C(Carte("v71-112-20", "112-04", "imagerie", "Une cloque de moins d’un jour", "unique", 2,
    "Histologie d’une maladie bulleuse : quelle lésion confier au pathologiste ?",
    ["Bulle récente entière"],
    ["Moins de vingt-quatre heures", "Fixée dans le formol"],
    "Lésion",
    "Une lésion âgée réépithélialise et trompe le pathologiste.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Bulle récente entière", "Croûte ancienne", "Peau grattée", "Érosion surinfectée")))
C(Carte("v71-112-21", "112-04", "imagerie", "Le flacon à ne pas utiliser", "unique", 2,
    "IFD cutanée : quelle erreur de flacon rend le prélèvement inexploitable ?",
    ["Fixation au formol"],
    ["Dépôts masqués", "Congélation ou Michel"],
    "Erreur",
    "Le fixateur habituel masque les immunoglobulines.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Fixation au formol", "Transport dans la glace", "Gaze humidifiée de sérum", "Azote liquide")))
C(Carte("v71-112-22", "112-04", "biologie", "Deux cibles de l’hémidesmosome", "unique", 3,
    "Bulles tendues prurigineuses à 82 ans : quels anticorps doser par ELISA ?",
    ["Anti-BP180 et anti-BP230"],
    ["Suivi de l’activité", "Hémidesmosome"],
    "Anticorps",
    "Le taux d’anti-BP180 suit l’activité de la maladie.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Anti-BP180 et anti-BP230", "Anti-desmogléines 1 et 3", "Anti-transglutaminase et anti-gliadine", "Anti-SSA et anti-SSB")))
C(Carte("v71-112-23", "112-04", "imagerie", "Le bon voyage du fragment", "unique", 3,
    "Fragment de peau pour IFD, laboratoire à deux heures de route : comment l’acheminer ?",
    ["Liquide de Michel ou congélation"],
    ["Jamais de formaldéhyde", "Stable plusieurs jours"],
    "Acheminement",
    "Le milieu de Michel garde le tissu stable plusieurs jours.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Liquide de Michel ou congélation", "Formol tamponné", "Alcool à 70 degrés", "Paraffine liquide")))
C(Carte("v71-112-24", "112-04", "biologie", "Le sérum sur la lame", "unique", 3,
    "Quel test met le sérum du patient au contact d’une peau clivée ?",
    ["Immunofluorescence indirecte"],
    ["Titre des anticorps circulants", "Œsophage de singe"],
    "Test",
    "On utilise aussi l’œsophage de singe comme substrat.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Immunofluorescence indirecte", "Immunofluorescence directe", "Cytodiagnostic de Tzanck", "Test au KOH")))
C(Carte("v71-112-25", "112-07", "imagerie", "Un trait vert sous l’épiderme", "unique", 2,
    "IFD d’une pemphigoïde : comment se répartissent IgG et C3 ?",
    ["Linéaire sur la membrane basale"],
    ["Bulle sous-épidermique", "Peau périlésionnelle"],
    "Répartition",
    "Une résille interkératinocytaire évoque un pemphigus.",
    ("Collège des enseignants en dermatologie de France (CEDEF) · Référentiel, item 112 Dermatoses bulleuses", "https://www.sfdermato.org"), saisie=unique("+Linéaire sur la membrane basale", "En résille entre les kératinocytes", "Granuleux dans les papilles", "Autour des vaisseaux")))
