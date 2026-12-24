"""Item 82 · Altération aiguë de la vision."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

COUF = ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr")
CEN = ("Collège des enseignants de neurologie · Référentiel, troubles visuels d’origine neurologique", "https://www.cen-neurologie.fr")
HASAVC = ("HAS 2018 · Accident vasculaire cérébral : prise en charge précoce ; AHA 2021, occlusion de l’artère centrale de la rétine", "https://www.has-sante.fr")

LOT = Lot(items=[82], theme={82: "ophtalmo"}, icone={82: "eye"}, etiquette={82: "Baisse de vision aiguë"})
C = LOT.cartes.append

C(Carte("avis-mono", "82-01", "signes", "Trouble visuel mono ou binoculaire", "sort", 1,
    "Trouble visuel monoculaire ou binoculaire : où siège la lésion ?",
    ["Monoculaire : œil ou nerf optique ; binoculaire : chiasma ou voies rétrochiasmatiques"],
    ["Fermer un œil", "Chiasma"],
    "Démarche",
    "On fait fermer alternativement chaque œil : un trouble qui disparaît à l’occlusion de l’œil atteint est monoculaire et oriente vers une atteinte du globe (cornée, cristallin, vitré, rétine) ou du nerf optique ; un trouble qui persiste quel que soit l’œil fermé est binoculaire et oriente vers le chiasma ou les voies rétrochiasmatiques (hémianopsie latérale homonyme). Une diplopie qui disparaît à l’occlusion d’un œil est binoculaire (atteinte oculomotrice).",
    COUF, saisie=tri("Monoculaire", "Binoculaire", a=["Occlusion de l’artère centrale de la rétine", "Névrite optique rétrobulbaire", "Décollement de rétine"], b=["AVC occipital", "Adénome hypophysaire comprimant le chiasma", "Aura migraineuse visuelle"])))
C(Carte("avis-cmt", "82-02", "maladies", "Cécité monoculaire transitoire", "single", 1,
    "Cécité monoculaire transitoire de quelques minutes : signification ?",
    ["AIT rétinien jusqu’à preuve du contraire"],
    ["Amaurose fugace", "Sténose carotidienne"],
    "Définition",
    "La cécité monoculaire transitoire (amaurose fugace) est une perte visuelle monoculaire brutale, souvent en rideau, durant quelques minutes, avec récupération complète. C’est un accident ischémique transitoire rétinien, le plus souvent embolique à partir d’une sténose carotidienne athéromateuse ou d’une cardiopathie emboligène. Elle impose le bilan urgent d’un AIT (imagerie cérébrale, écho-Doppler ou angio-scanner des troncs supra-aortiques, ECG et bilan cardiaque) et, après 50 ans, la recherche d’une maladie de Horton (VS, CRP).",
    HASAVC, saisie=unique("+AIT rétinien", "Aura migraineuse", "Décollement postérieur du vitré", "Fatigue visuelle")))
C(Carte("avis-cmt-bilan", "82-02", "prises-en-charge", "Bilan d’une cécité monoculaire transitoire", "multi", 1,
    "Quel bilan après une cécité monoculaire transitoire chez un homme de {65-80} ans ?",
    ["Imagerie cérébrale, axes carotidiens, ECG, VS et CRP"],
    ["Bilan d’AIT", "Horton"],
    "Démarche étiologique",
    "Bilan en urgence comme pour un AIT : IRM cérébrale (ou scanner), exploration des troncs supra-aortiques (écho-Doppler, angio-scanner ou angio-IRM) à la recherche d’une sténose carotidienne homolatérale, ECG et monitorage du rythme, échocardiographie, bilan des facteurs de risque vasculaire, fond d’œil (embole), et VS et CRP après 50 ans pour une maladie de Horton. Un EEG n’a pas d’intérêt.",
    HASAVC, saisie=multiple("+IRM cérébrale", "+Écho-Doppler des troncs supra-aortiques", "+ECG", "+VS et CRP", "EEG", "Électromyogramme")))
C(Carte("avis-rpm-nerf", "82-03", "signes", "Réflexe photomoteur et nerf optique", "single", 1,
    "Atteinte du nerf optique droit : que donne l’éclairement de l’œil droit ?",
    ["Pas de réflexe direct ni consensuel"],
    ["Voie afférente", "Marcus Gunn"],
    "Interprétation",
    "Le nerf optique est la voie afférente du réflexe photomoteur. Si le nerf optique droit est atteint, l’éclairement de l’œil droit ne provoque ni myosis direct à droite ni consensuel à gauche ; l’éclairement de l’œil gauche donne un réflexe direct à gauche et consensuel à droite (voie efférente intacte). Une atteinte partielle donne un déficit pupillaire afférent relatif (signe de Marcus Gunn), mis en évidence par le test de l’éclairement alterné.",
    COUF, saisie=unique("+Pas de réflexe direct ni consensuel", "Réflexe direct aboli, consensuel conservé", "Réflexe direct conservé, consensuel aboli", "Réflexes normaux")))
C(Carte("avis-rpm-iii", "82-04", "signes", "Réflexe photomoteur et nerf III", "match", 2,
    "Associe chaque atteinte au résultat du réflexe photomoteur.",
    ["Nerf optique : voie afférente ; III : voie efférente, mydriase aréactive"],
    ["Afférent", "Efférent"],
    "Interprétation",
    "Atteinte du nerf optique droit (afférente) : l’éclairement de l’œil droit n’entraîne aucun réflexe, l’éclairement de l’œil gauche entraîne un myosis bilatéral. Atteinte du III droit (efférente) : mydriase droite aréactive, sans réflexe direct ni consensuel à droite quel que soit l’œil éclairé ; à gauche, réflexes direct et consensuel conservés. Cécité corticale (lésion occipitale bilatérale) : réflexes photomoteurs normaux car la voie du réflexe quitte les voies optiques avant le corps genouillé latéral.",
    COUF, saisie=appariement(("Nerf optique droit atteint", "Éclairer l’œil gauche contracte les deux pupilles"), ("Nerf III droit atteint", "Pupille droite aréactive quel que soit l’œil éclairé"), ("Cécité corticale", "Réflexes photomoteurs normaux"))))
C(Carte("avis-examens", "82-05", "imagerie", "Examens complémentaires en ophtalmologie", "match", 2,
    "Associe chaque examen à son indication principale.",
    ["OCT : macula ; angiographie : vaisseaux rétiniens ; échographie B : milieux opaques"],
    ["OCT", "Échographie B"],
    "Examens",
    "OCT (tomographie en cohérence optique) : analyse en coupe de la macula et des fibres optiques (œdème maculaire, DMLA, glaucome). Angiographie à la fluorescéine : circulation rétinienne et choroïdienne (occlusions veineuses, rétinopathie diabétique, néovaisseaux). Échographie en mode B : rétine inaccessible au fond d’œil (hémorragie du vitré, cataracte totale) pour rechercher un décollement de rétine. Champ visuel : atteintes du nerf optique et des voies optiques. Électrorétinogramme et potentiels évoqués visuels : fonction rétinienne et conduction des voies optiques.",
    COUF, saisie=appariement(("OCT", "Œdème maculaire"), ("Angiographie à la fluorescéine", "Occlusion veineuse rétinienne"), ("Échographie en mode B", "Hémorragie du vitré masquant la rétine"), ("Champ visuel", "Atteinte des voies optiques"), ("Potentiels évoqués visuels", "Conduction du nerf optique"))))
C(Carte("avis-nerf-causes", "82-06", "etiologies", "Causes d’atteinte du nerf optique", "multi", 1,
    "Quelles atteintes des voies optiques sont des urgences ?",
    ["Horton, HTIC, apoplexie hypophysaire, compression"],
    ["Sujet âgé", "Fond d’œil"],
    "Urgences",
    "Causes d’atteinte du nerf optique et des voies optiques : neuropathie optique ischémique antérieure (artéritique : maladie de Horton ; non artéritique), névrite optique (sclérose en plaques, neuromyélite optique), compression (adénome hypophysaire, méningiome, anévrisme), œdème papillaire de l’hypertension intracrânienne, neuropathies toxiques (éthambutol, alcool-tabac) et héréditaires, AVC occipital. Urgences : maladie de Horton (risque de bilatéralisation), hypertension intracrânienne, apoplexie hypophysaire, compression rapidement évolutive, AVC. Une neuropathie optique toxique à l’éthambutol impose l’arrêt du médicament mais n’est pas une urgence vitale.",
    CEN, saisie=multiple("+Neuropathie optique de la maladie de Horton", "+Œdème papillaire d’hypertension intracrânienne", "+Apoplexie hypophysaire", "+Hémianopsie latérale homonyme brutale", "Neuropathie optique héréditaire connue", "Presbytie")))
C(Carte("avis-bav-blanc", "82-07", "prises-en-charge", "Baisse de vision brutale, œil blanc", "sort", 1,
    "Baisse de vision brutale œil blanc indolore : fond d’œil anormal ou normal ?",
    ["Anormal : OACR, OVCR, NOIA, DR ; normal : NORB"],
    ["Fond d’œil", "Œil blanc"],
    "Conduite à tenir",
    "Devant une baisse de vision brutale avec œil blanc et indolore, examen ophtalmologique en urgence avec fond d’œil dilaté. Fond d’œil anormal : occlusion de l’artère ou de la veine centrale de la rétine, NOIA (œdème papillaire), décollement de rétine, hémorragie du vitré (fond d’œil inaccessible), DMLA exsudative. Fond d’œil normal : névrite optique rétrobulbaire, neuropathie compressive, cécité corticale. Après 50 ans, VS et CRP en urgence pour la maladie de Horton.",
    COUF, saisie=tri("Fond d’œil anormal", "Fond d’œil normal", a=["Occlusion de l’artère centrale de la rétine", "Occlusion de la veine centrale de la rétine", "NOIA", "Décollement de rétine"], b=["Névrite optique rétrobulbaire", "Cécité corticale"])))
C(Carte("avis-oacr-urgence", "82-07", "prises-en-charge", "OACR : une urgence vasculaire", "truefalse", 2,
    "Occlusion de l’artère centrale de la rétine : vrai ou faux ?",
    ["AVC rétinien, bilan en unité neurovasculaire, Horton à éliminer"],
    ["AVC rétinien", "Unité neurovasculaire"],
    "Urgence",
    "L’occlusion de l’artère centrale de la rétine est un AVC ischémique rétinien : orientation urgente vers une unité neurovasculaire pour le bilan étiologique (carotides, cœur) et la prévention secondaire, car le risque d’AVC cérébral est élevé dans les semaines suivantes ; une thrombolyse dans les 4 h 30 est discutée dans certains centres (en cours d’évaluation). Après 50 ans, VS et CRP en urgence, une OACR pouvant révéler une maladie de Horton (corticothérapie immédiate si suspicion). Massages oculaires et hypotonisants ont une efficacité non démontrée.",
    HASAVC, saisie=vrai_faux("V L’OACR expose à un AVC cérébral à court terme | L’OACR n’est pas liée au risque d’AVC", "V Elle impose un bilan étiologique vasculaire urgent | Elle se passe de bilan étiologique", "V La maladie de Horton doit être recherchée après 50 ans | La maladie de Horton est exclue après 50 ans", "F Le pronostic visuel est habituellement excellent | Le pronostic visuel est habituellement mauvais", "F Le massage oculaire a fait la preuve de son efficacité | Le massage oculaire n’a pas fait la preuve de son efficacité")))
C(Carte("avis-imagerie", "82-08", "imagerie", "Imagerie devant un trouble visuel récent", "multi", 2,
    "Quels troubles visuels récents imposent une IRM cérébrale et orbitaire ?",
    ["Névrite optique, hémianopsie, œdème papillaire, atteinte chiasmatique"],
    ["IRM", "Trajet visuel"],
    "Indications de l’imagerie",
    "L’IRM cérébrale et orbitaire est indiquée devant une névrite optique (hypersignal du nerf, lésions de la substance blanche), une atteinte du champ visuel d’origine chiasmatique ou rétrochiasmatique (hémianopsie bitemporale ou latérale homonyme), un œdème papillaire bilatéral (avec angio-IRM veineuse pour une thrombophlébite), une neuropathie optique inexpliquée ou compressive. En urgence, un scanner est fait si l’IRM n’est pas accessible. Une occlusion de la veine centrale de la rétine ou un décollement de rétine ne relèvent pas de l’imagerie cérébrale.",
    CEN, saisie=multiple("+Névrite optique rétrobulbaire", "+Hémianopsie latérale homonyme", "+Œdème papillaire bilatéral", "+Hémianopsie bitemporale", "Décollement de rétine", "Conjonctivite bilatérale")))
C(Carte("avis-vasc-retine", "82-09", "signes", "Occlusions vasculaires rétiniennes", "match", 2,
    "Associe chaque affection vasculaire rétinienne à son fond d’œil.",
    ["OACR : tache rouge cerise ; OVCR : hémorragies en flammèches"],
    ["Rétine blanche", "Veines tortueuses"],
    "Signes cliniques",
    "OACR : baisse de vision brutale et massive, déficit pupillaire afférent, rétine pâle et œdémateuse avec tache rouge cerise maculaire, artères grêles, parfois embole visible. OVCR : baisse de vision variable, hémorragies rétiniennes en flammèches dans les quatre quadrants, veines dilatées et tortueuses, nodules cotonneux, œdème papillaire et maculaire ; risque de néovascularisation (glaucome néovasculaire). Occlusion de branche : signes limités au territoire de la branche.",
    COUF, saisie=appariement(("Occlusion de l’artère centrale", "Tache rouge cerise maculaire"), ("Occlusion de la veine centrale", "Hémorragies en flammèches des quatre quadrants"), ("Occlusion de branche veineuse", "Hémorragies limitées à un secteur"))))
C(Carte("avis-norb-noia", "82-10", "signes", "NOIA ou NORB", "sort", 1,
    "Signe évocateur de NOIA ou de NORB ?",
    ["NOIA : sujet âgé, œdème papillaire ; NORB : femme jeune, douleur oculaire"],
    ["Fond d’œil", "Douleur à la mobilisation"],
    "Neuropathies optiques",
    "NOIA : sujet de plus de 50 ans avec facteurs de risque vasculaire (ou maladie de Horton), baisse de vision brutale indolore, souvent au réveil, œdème papillaire (pâle en cas de Horton), déficit altitudinal du champ visuel. NORB : adulte jeune, plutôt femme, baisse de vision rapide sur quelques jours, douleur à la mobilisation du globe, fond d’œil normal (« le patient ne voit rien, le médecin non plus »), scotome central, dyschromatopsie d’axe rouge-vert, récupération fréquente ; c’est une révélation possible de sclérose en plaques.",
    CEN, saisie=tri("NOIA", "NORB", a=["Patient de 70 ans hypertendu", "Œdème papillaire", "Déficit altitudinal du champ visuel"], b=["Femme de 28 ans", "Douleur à la mobilisation du globe", "Fond d’œil normal", "Dyschromatopsie rouge-vert"])))
C(Carte("avis-aura", "82-11", "signes", "Aura migraineuse visuelle", "multi", 1,
    "Quels éléments évoquent une aura migraineuse visuelle ?",
    ["Scotome scintillant extensif, 5 à 60 minutes, puis céphalée"],
    ["Marche migraineuse", "Phénomènes positifs"],
    "Aura migraineuse",
    "L’aura visuelle typique est un scotome scintillant (phénomène positif, lignes brisées en zigzag) qui débute près du point de fixation et s’étend progressivement en plusieurs minutes (marche migraineuse) vers la périphérie d’un hémichamp, dure 5 à 60 minutes, est binoculaire, réversible, et est suivie (ou non) d’une céphalée. Les antécédents personnels ou familiaux de migraine et la répétition d’épisodes identiques renforcent le diagnostic.",
    CEN, saisie=multiple("+Scotome scintillant", "+Extension progressive sur plusieurs minutes", "+Durée de 5 à 60 minutes", "+Céphalée dans l’heure suivante", "Début brutal maximal d’emblée", "Cécité définitive d’un œil")))
C(Carte("avis-aura-dd", "82-12", "maladies", "Diagnostics différentiels de l’aura", "match", 2,
    "Associe chaque diagnostic différentiel à l’élément qui le distingue de l’aura.",
    ["AIT : déficit d’emblée maximal ; crise occipitale : quelques secondes, colorée"],
    ["Symptômes négatifs", "Début brutal"],
    "Diagnostics différentiels",
    "AIT : début brutal d’emblée maximal, symptômes négatifs (amputation du champ visuel), sans marche, à évoquer surtout à un premier épisode tardif. Crise d’épilepsie occipitale : hallucinations colorées circulaires, brèves (quelques secondes à minutes), stéréotypées. Décollement postérieur du vitré ou déchirure rétinienne : phosphènes monoculaires et corps flottants. Cécité monoculaire transitoire : monoculaire, en rideau, sans phénomène positif.",
    CEN, saisie=appariement(("AIT occipital", "Déficit négatif maximal d’emblée"), ("Crise d’épilepsie occipitale", "Hallucinations colorées de quelques secondes"), ("Déchirure rétinienne", "Éclairs monoculaires et corps flottants"), ("Cécité monoculaire transitoire", "Voile monoculaire en rideau"))))
C(Carte("avis-oedeme-papillaire", "82-13", "signes", "Œdème papillaire bilatéral", "single", 2,
    "Œdème papillaire bilatéral, acuité visuelle normale, céphalées : hypothèse ?",
    ["Hypertension intracrânienne"],
    ["Bords flous", "Imagerie urgente"],
    "Photographie",
    "Au fond d’œil, l’œdème papillaire se reconnaît à une papille saillante, aux bords flous, avec effacement des vaisseaux à son bord, hémorragies en flammèches et nodules cotonneux péripapillaires. Bilatéral avec acuité visuelle longtemps conservée et céphalées, il évoque une hypertension intracrânienne (tumeur, thrombophlébite cérébrale, hypertension intracrânienne idiopathique) : imagerie cérébrale en urgence (IRM avec angio-IRM veineuse), puis ponction lombaire si l’imagerie le permet. Un œdème papillaire unilatéral avec baisse de vision évoque une NOIA.",
    COUF, saisie=unique("+Hypertension intracrânienne", "Névrite optique rétrobulbaire", "Glaucome aigu", "Occlusion de l’artère centrale")))
C(Carte("avis-champ-visuel", "82-14", "signes", "Champ visuel et localisation", "match", 1,
    "Associe chaque déficit du champ visuel au siège de la lésion.",
    ["Bitemporale : chiasma ; homonyme : rétrochiasmatique controlatéral"],
    ["Chiasma", "Controlatéral"],
    "Champ visuel",
    "Hémianopsie bitemporale : atteinte du chiasma (adénome hypophysaire, craniopharyngiome, méningiome). Hémianopsie latérale homonyme droite : lésion rétrochiasmatique gauche (bandelette, radiations optiques ou cortex occipital, le plus souvent AVC). Quadranopsie latérale homonyme supérieure : atteinte des radiations optiques temporales controlatérales (boucle de Meyer) ; quadranopsie inférieure : radiations pariétales. Scotome central : atteinte du nerf optique ou de la macula.",
    CEN, saisie=appariement(("Hémianopsie bitemporale", "Chiasma optique"), ("Hémianopsie latérale homonyme droite", "Voies rétrochiasmatiques gauches"), ("Quadranopsie supérieure gauche", "Lobe temporal droit"), ("Scotome central", "Nerf optique ou macula"))))
C(Carte("avis-dr", "82-15", "signes", "Évoquer un décollement de rétine", "multi", 1,
    "Quels signes évoquent un décollement de rétine ?",
    ["Phosphènes, corps flottants, voile progressif du champ visuel"],
    ["Champ visuel", "Urgence chirurgicale"],
    "Décollement de rétine",
    "Le décollement de rétine rhegmatogène est précédé de signes de déchirure (phosphènes ou éclairs lumineux, myodésopsies ou corps flottants, parfois « pluie de suie »), puis apparaît une amputation du champ visuel en voile progressif, à l’opposé du siège du décollement ; la baisse d’acuité visuelle survient quand la macula se décolle. Œil blanc et indolore. C’est une urgence chirurgicale, d’autant plus que la macula est encore à plat.",
    COUF, saisie=multiple("+Phosphènes", "+Myodésopsies", "+Amputation du champ visuel en voile", "+Œil blanc et indolore", "Œil rouge douloureux", "Baisse d’acuité avec cercle périkératique")))
C(Carte("avis-dr-fdr", "82-16", "etiologies", "Facteurs de risque du décollement de rétine", "multi", 2,
    "Quels facteurs favorisent un décollement de rétine rhegmatogène ?",
    ["Myopie forte, chirurgie de cataracte, traumatisme, antécédent controlatéral"],
    ["Réfraction", "Pseudophakie"],
    "Facteurs de risque",
    "Le décollement de rétine rhegmatogène, le plus fréquent, résulte d’une déchirure rétinienne, souvent lors d’un décollement postérieur du vitré, qui laisse le liquide passer sous la rétine. Facteurs de risque : myopie forte, chirurgie de la cataracte (pseudophakie, aphakie), traumatisme oculaire, antécédent de décollement de l’autre œil, lésions dégénératives de la périphérie rétinienne (palissades). Les décollements tractionnels (rétinopathie diabétique proliférante) et exsudatifs (tumeur, inflammation) sont plus rares. L’hypermétropie n’est pas un facteur de risque.",
    COUF, saisie=multiple("+Myopie forte", "+Antécédent de chirurgie de la cataracte", "+Traumatisme oculaire", "+Décollement de rétine de l’autre œil", "Hypermétropie", "Diabète de type 1 sans rétinopathie")))
C(Carte("avis-hemorragie-vitre", "82-17", "etiologies", "Hémorragie du vitré", "multi", 2,
    "Quelles sont les principales causes d’hémorragie du vitré ?",
    ["Rétinopathie diabétique proliférante, déchirure rétinienne, occlusion veineuse, traumatisme"],
    ["Néovaisseaux", "Échographie B"],
    "Hémorragie du vitré",
    "L’hémorragie du vitré donne une baisse de vision brutale indolore, souvent précédée d’une « pluie de suie » (myodésopsies), avec un fond d’œil inaccessible si elle est dense : échographie en mode B en urgence pour rechercher un décollement de rétine associé. Causes : rétinopathie diabétique proliférante (néovaisseaux), déchirure rétinienne lors d’un décollement postérieur du vitré, occlusion veineuse rétinienne compliquée de néovaisseaux, traumatisme, DMLA exsudative. Le glaucome chronique n’en est pas une cause.",
    COUF, saisie=multiple("+Rétinopathie diabétique proliférante", "+Déchirure rétinienne", "+Occlusion veineuse rétinienne", "+Traumatisme oculaire", "Glaucome chronique à angle ouvert", "Conjonctivite allergique")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "avis-examens": "edn-082-05-v58",
    "avis-imagerie": "edn-082-08-v58",
    "avis-mono": "lot-082-01",
    "avis-cmt": "lot-082-02",
    "avis-rpm-nerf": "lot-082-03",
    "avis-rpm-iii": "lot-082-04",
    "avis-nerf-causes": "lot-082-06",
    "avis-bav-blanc": "lot-082-07",
    "avis-vasc-retine": "lot-082-09",
    "avis-norb-noia": "lot-082-10",
    "avis-aura": "lot-082-11",
    "avis-aura-dd": "lot-082-12",
    "avis-dr": "lot-082-15",
    "avis-dr-fdr": "lot-082-16",
    "avis-hemorragie-vitre": "lot-082-17"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("avis-w-dr", "82-15", "signes", "Décollement de rétine", "single", 6,
    "Myodésopsies, phosphènes puis voile progressif : diagnostic ?",
    ["Décollement de rétine"],
    ["Rhegmatogène", "Déchirure", "Myopie"],
    "Urgence ophtalmologique",
    "Décollement de rétine : myodésopsies, phosphènes, amputation du champ visuel (voile), baisse d’acuité si la macula est touchée ; facteurs : myopie forte, chirurgie de cataracte ; chirurgie urgente.",
    COUF, saisie=unique("+Décollement de rétine", "Glaucome aigu", "Migraine ophtalmique", "Névrite optique rétrobulbaire")))
C(Carte("avis-w-mono", "82-01", "signes", "Trouble visuel mono- ou binoculaire", "single", 6,
    "Trouble visuel disparaissant à l’occlusion de chaque œil : localisation ?",
    ["Binoculaire"],
    ["Diplopie", "Rétrochiasmatique", "Occlusion"],
    "Test d’occlusion",
    "Un trouble présent à l’occlusion de l’un des yeux est monoculaire (œil, nerf optique). Une diplopie qui disparaît à l’occlusion de l’un ou l’autre œil est binoculaire (oculomotricité).",
    CEN, saisie=unique("+Binoculaire", "Monoculaire", "Rétinien", "Cristallinien")))
C(Carte("avis-w-rpm1", "82-03", "signes", "Réflexe photomoteur", "single", 6,
    "Éclairement d’un œil aveugle par atteinte rétinienne totale : réponse pupillaire de cet œil ?",
    ["Absence de réflexe direct"],
    ["Voie afférente", "Consensuel conservé", "Nerf optique"],
    "Réflexe direct",
    "Atteinte afférente (rétine, nerf optique) : réflexe direct aboli de l’œil atteint, consensuel conservé quand on éclaire l’œil sain ; signe de Marcus Gunn (déficit pupillaire afférent relatif).",
    COUF, saisie=unique("+Absence de réflexe direct", "Myosis serré", "Réflexe direct normal", "Mydriase de l’œil controlatéral")))
C(Carte("avis-w-aura", "82-11", "signes", "Aura migraineuse visuelle", "single", 6,
    "Aura migraineuse visuelle : durée habituelle ?",
    ["5 à 60 minutes"],
    ["Scotome scintillant", "Progressif", "Puis céphalée"],
    "Durée",
    "Aura visuelle : scotome scintillant, phosphènes en zigzag, s’étendant progressivement en ≥ 5 min, durée 5-60 min, réversible, suivie ou non de céphalée ; binoculaire (hémichamp).",
    CEN, saisie=unique("+5 à 60 minutes", "Moins de 10 secondes", "Plus de 24 heures", "Plusieurs jours consécutifs")))
C(Carte("avis-w-no", "82-06", "maladies", "Atteintes des voies optiques", "single", 6,
    "Baisse d’acuité brutale, céphalées, claudication de la mâchoire après 70 ans : diagnostic ?",
    ["Maladie de Horton"],
    ["NOIA", "VS élevée", "Corticoïdes en urgence"],
    "Urgence",
    "Atteintes du nerf optique : NOIA (Horton : urgence, corticothérapie immédiate), névrite optique (SEP), compression (tumeur), toxiques ; œdème papillaire bilatéral = HTIC ; IRM selon le contexte.",
    CEN, saisie=unique("+Maladie de Horton", "Glaucome chronique", "Cataracte", "Dégénérescence maculaire liée à l’âge")))
C(Carte("avis-w-rpm2", "82-04", "signes", "Réflexe photomoteur", "single", 6,
    "Paralysie du III droit : réflexe photomoteur en éclairant l’œil droit ?",
    ["Direct aboli, consensuel gauche présent"],
    ["Voie efférente", "Mydriase droite", "Sphincter irien"],
    "Atteinte efférente",
    "Atteinte efférente (III) : pupille atteinte en mydriase aréactive (direct et consensuel abolis de ce côté), l’autre pupille réagit normalement (consensuel conservé à l’éclairement de l’œil atteint).",
    COUF, saisie=unique("+Direct aboli, consensuel gauche présent", "Direct présent, consensuel absent", "Direct et consensuel normaux", "Myosis serré bilatéral et symétrique aréactif")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("avis-u-dr1", "082-15", "signes", "Décollement de rétine", "truefalse", 5,
    "Signes d’un décollement de rétine : vrai ou faux ?",
    ["Précédé de signes de déchirure"],
    ["Myodésopsies", "Phosphènes", "Macula"],
    "Prodromes",
    "Le décollement de rétine rhegmatogène est précédé de signes de déchirure (myodésopsies, phosphènes), puis amputation du champ visuel à l’opposé du siège du décollement ; la baisse d’acuité survient quand la macula se décolle ; chirurgie d’autant plus urgente que la macula est encore à plat.",
    COUF, saisie=vrai_faux("V Des phosphènes peuvent le précéder | Des phosphènes l’écartent",
                           "V L’amputation du champ visuel siège à l’opposé du décollement | L’amputation du champ visuel siège du même côté",
                           "V L’urgence est plus grande si la macula est encore à plat | L’urgence est moindre si la macula est encore à plat")))
C(Carte("avis-u-dr2", "082-15", "signes", "Décollement de rétine", "single", 5,
    "Myope, éclairs lumineux puis voile noir montant depuis le bas : diagnostic ?",
    ["Décollement de rétine"],
    ["Phosphènes", "Fond d’œil", "Myopie"],
    "Voile",
    "Phosphènes et myodésopsies suivis d’une amputation progressive du champ visuel évoquent un décollement de rétine (un voile inférieur correspond à un décollement supérieur) ; fond d’œil dilaté en urgence.",
    COUF, saisie=unique("+Décollement de rétine", "Migraine avec aura visuelle", "Occlusion de l’artère centrale", "Névrite optique rétrobulbaire")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("avis-j-mono1", "082-01", "signes", "Diplopie monoculaire", "single", 5,
    "Diplopie persistant à l’occlusion de l’œil sain : origine ?",
    ["Atteinte du globe"],
    ["Monoculaire", "Cristallin", "Cornée"],
    "Localisation",
    "Un trouble qui disparaît à l’occlusion de l’un des deux yeux est binoculaire ; un trouble présent sur un seul œil (persistant quand l’autre est fermé) est monoculaire et oriente vers une atteinte du globe (cornée, cristallin, rétine) ou du nerf optique ; un trouble binoculaire du champ visuel oriente vers le chiasma ou les voies rétrochiasmatiques.",
    COUF, saisie=unique("+Atteinte du globe", "Paralysie oculomotrice", "Myasthénie", "Lésion du tronc cérébral")))
C(Carte("avis-j-rpm1", "082-03", "signes", "DPAR", "single", 6,
    "Névrite optique partielle droite : signe pupillaire attendu ?",
    ["Déficit pupillaire afférent relatif"],
    ["Marcus Gunn", "Alternance", "Lampe"],
    "Signe",
    "Si le nerf optique droit est atteint totalement, l’éclairement de l’œil droit ne donne ni réflexe direct ni consensuel, alors que l’éclairement de l’œil gauche donne les deux ; une atteinte partielle donne un déficit pupillaire afférent relatif (test de la lampe alternée).",
    CEN, saisie=unique("+Déficit pupillaire afférent relatif", "Mydriase aréactive bilatérale", "Myosis serré", "Anisocorie de Claude Bernard-Horner")))
C(Carte("avis-j-rpm2", "082-03", "signes", "Atteinte efférente", "single", 6,
    "Paralysie du III droit : éclairement de l’œil droit, réponse de l’œil gauche ?",
    ["Consensuel conservé"],
    ["Efférent", "Afférent intact", "Pupille"],
    "Interprétation",
    "Dans une atteinte efférente (III), la voie afférente est intacte : l’éclairement de l’œil atteint donne un réflexe consensuel conservé sur l’autre œil, mais pas de réflexe direct.",
    CEN, saisie=unique("+Consensuel conservé", "Consensuel aboli", "Mydriase gauche", "Nystagmus gauche horizontal")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("avis-h-aura1", "082-11", "signes", "Aura visuelle : marche", "truefalse", 5,
    "Aura migraineuse visuelle : vrai ou faux ?",
    ["Extension progressive en quelques minutes"],
    ["Scintillant", "Point de fixation"],
    "Clinique",
    "Scotome scintillant qui débute près du point de fixation et s’étend progressivement (marche migraineuse) en 5 à 60 minutes, puis régresse et est suivi d’une céphalée. Des phénomènes positifs puis négatifs et la répétition d’épisodes identiques renforcent le diagnostic.",
    CEN, saisie=vrai_faux("V Elle s’étend progressivement | Elle est maximale d’emblée",
                          "V Elle dure le plus souvent 5 à 60 minutes | Elle dure le plus souvent plusieurs heures",
                          "F Les phénomènes négatifs précèdent les positifs | Les phénomènes positifs précèdent les négatifs")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("avis-e-cmt1", "082-02", "etiologies", "CMT : mécanisme", "single", 4,
    "Cécité monoculaire transitoire du sujet âgé : mécanisme le plus fréquent ?",
    ["Embolie d’origine carotidienne"],
    ["Athérome", "Homolatéral", "AIT"],
    "Mécanisme",
    "La cécité monoculaire transitoire est une perte visuelle monoculaire brutale et régressive ; elle est le plus souvent embolique à partir d’une sténose carotidienne athéromateuse homolatérale (écho-Doppler des troncs supra-aortiques) ; penser à Horton après 50 ans.",
    HASAVC, saisie=unique("+Embolie d’origine carotidienne", "Migraine", "Hypertension intracrânienne", "Glaucome aigu")))
C(Carte("avis-e-cmt2", "082-02", "imagerie", "CMT : carotide", "single", 4,
    "Cécité monoculaire transitoire droite : quelle carotide explorer ?",
    ["Carotide du même côté"],
    ["Homolatérale", "Doppler", "Sténose"],
    "Côté",
    "La rétine est vascularisée par l’artère ophtalmique, branche de la carotide interne homolatérale : rechercher une sténose carotidienne du même côté.",
    HASAVC, saisie=unique("+Carotide du même côté", "Carotide du côté opposé", "Les deux carotides", "Artère vertébrale")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("avis-d-oacr1", "082-07", "prises-en-charge", "OACR et AVC", "single", 4,
    "OACR : pourquoi un bilan en unité neurovasculaire ?",
    ["Risque élevé d’AVC cérébral"],
    ["Embolie", "Semaines suivantes"],
    "Même maladie",
    "Baisse de vision brutale œil blanc : examen ophtalmologique en urgence avec fond d’œil dilaté. OACR = AVC rétinien : bilan en unité neurovasculaire car le risque d’AVC cérébral est élevé dans les semaines suivantes ; thrombolyse dans les 4 h 30 discutée dans certains centres ; Horton à éliminer (corticothérapie immédiate si suspicion). Massages et hypotonisants : efficacité non démontrée.",
    COUF, saisie=unique("+Risque élevé d’AVC cérébral", "Risque de glaucome aigu", "Recherche d’une uvéite associée", "Dépistage d’une rétinopathie diabétique")))
C(Carte("avis-d-oacr2", "082-07", "prises-en-charge", "Horton et baisse de vision", "single", 5,
    "Sujet de {70-85} ans, cécité brutale, céphalées, CRP élevée : traitement immédiat ?",
    ["Corticothérapie"],
    ["Artérite", "Sans attendre"],
    "Œil adelphe",
    "Suspicion de maladie de Horton devant une baisse de vision brutale (NOIA artéritique, OACR) : corticothérapie immédiate sans attendre la biopsie, pour protéger l’autre œil.",
    COUF, saisie=unique("+Corticothérapie", "Thrombolyse intraveineuse", "Hypotonisant oculaire", "Antibiothérapie probabiliste")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("avis-b-no1", "082-06", "maladies", "NOIAA artéritique", "single", 4,
    "NOIAA du sujet âgé avec céphalées et CRP élevée : traitement ?",
    ["Corticothérapie immédiate"],
    ["Horton", "Bilatéralisation"],
    "Urgence",
    "Atteinte des voies optiques : urgences : NOIAA artéritique (maladie de Horton : corticothérapie immédiate, risque de bilatéralisation), œdème papillaire (HTIC : imagerie urgente), compression rapidement évolutive (apoplexie hypophysaire) ; autres causes : névrite optique de la sclérose en plaques, neuropathie alcool-tabac, toxique (éthambutol : arrêt du médicament, pas une urgence vitale), héréditaire (Leber).",
    COUF, saisie=unique("+Corticothérapie immédiate", "Surveillance et contrôle à un mois", "Antiagrégant plaquettaire", "Laser rétinien")))
C(Carte("avis-b-no2", "082-06", "maladies", "Névrite optique", "single", 5,
    "Femme jeune, BAV unilatérale douloureuse aux mouvements oculaires : cause ?",
    ["Sclérose en plaques"],
    ["Rétrobulbaire", "Démyélinisation"],
    "Terrain",
    "La névrite optique rétrobulbaire de la femme jeune est souvent inaugurale d’une sclérose en plaques.",
    COUF, saisie=unique("+Sclérose en plaques", "Glaucome aigu", "NOIAA artéritique", "Neuropathie alcool-tabac")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("avis-t-occ1", "082-09", "signes", "Occlusions vasculaires rétiniennes", "match", 4,
    "Fond d’œil : occlusion ?",
    ["Appariement"],
    ["Brutale", "Afférent"],
    "Diagnostic",
    "OACR : baisse de vision brutale et profonde, déficit pupillaire afférent, rétine pâle œdémateuse avec tache rouge cerise, parfois embole visible. OVCR : veines dilatées et tortueuses, hémorragies en flammèches, nodules cotonneux, œdème papillaire.",
    COUF, saisie=appariement(("Tache rouge cerise", "OACR"), ("Hémorragies en flammèches", "OVCR"), ("Néovaisseaux iriens", "Glaucome néovasculaire"))))
C(Carte("avis-t-occ2", "082-09", "complications", "Complications de l’OVCR", "multiple", 4,
    "OVCR : complications ?",
    ["Œdème maculaire", "Néovascularisation", "Glaucome néovasculaire"],
    ["Ischémie", "Anti-VEGF"],
    "Complications",
    "OVCR : œdème maculaire (anti-VEGF), forme ischémique avec néovascularisation et glaucome néovasculaire (glaucome du 100e jour), prévenus par la photocoagulation panrétinienne.",
    COUF, saisie=multiple("+Œdème maculaire", "+Néovascularisation", "+Glaucome néovasculaire", "Cataracte brutale", "Kératite")))
C(Carte("avis-t-dr1", "082-16", "etiologies", "Décollement de rétine", "truefalse", 4,
    "Décollement de rétine rhegmatogène : vrai ou faux ?",
    ["Évaluer"],
    ["Déchirure", "Vitré"],
    "Mécanisme",
    "Le décollement rhegmatogène résulte d’une déchirure rétinienne, souvent lors d’un décollement postérieur du vitré, qui laisse le liquide passer sous la rétine ; facteurs : myopie forte, chirurgie de cataracte, traumatisme, lésions dégénératives de la périphérie rétinienne. L’hypermétropie n’est pas un facteur de risque.",
    COUF, saisie=vrai_faux("V Myopie forte : facteur de risque | Hypermétropie : facteur de risque", "V Chirurgie de cataracte : facteur de risque | Chirurgie de cataracte : facteur protecteur", "V Lié à une déchirure rétinienne | Lié à une occlusion veineuse")))
C(Carte("avis-t-dr2", "082-16", "signes", "Signes du décollement de rétine", "order", 4,
    "Décollement de rétine : chronologie habituelle ?",
    ["Myodésopsies et phosphènes", "Amputation du champ visuel", "Baisse d’acuité"],
    ["Macula", "Rideau"],
    "Clinique",
    "Signes : myodésopsies (corps flottants) et phosphènes (déchirure), puis amputation du champ visuel (« rideau »), puis baisse d’acuité quand la macula se soulève.",
    COUF, saisie=ordre("Myodésopsies et phosphènes", "Amputation du champ visuel", "Baisse d’acuité")))
C(Carte("avis-t-hv1", "082-17", "etiologies", "Hémorragie du vitré", "multiple", 4,
    "Hémorragie du vitré : causes ?",
    ["Rétinopathie diabétique proliférante", "Déchirure rétinienne", "OVCR ischémique", "DMLA exsudative"],
    ["Suie", "Échographie"],
    "Causes",
    "Hémorragie du vitré : baisse de vision brutale indolore, souvent précédée d’une « pluie de suie », fond d’œil inaccessible si dense ; échographie en mode B en urgence pour rechercher un décollement de rétine associé. Causes : rétinopathie diabétique proliférante, déchirure rétinienne, OVCR ischémique, DMLA exsudative, traumatisme. Le glaucome chronique n’en est pas une cause.",
    COUF, saisie=multiple("+Rétinopathie diabétique proliférante", "+Déchirure rétinienne", "+OVCR ischémique", "+DMLA exsudative", "Glaucome chronique", "Conjonctivite")))
C(Carte("avis-t-hv2", "082-17", "imagerie", "Hémorragie du vitré dense", "single", 4,
    "Hémorragie du vitré dense : examen urgent ?",
    ["Échographie en mode B"],
    ["Fond d’œil", "Décollement"],
    "Examens",
    "Fond d’œil inaccessible : échographie en mode B en urgence pour rechercher un décollement de rétine associé.",
    COUF, saisie=unique("+Échographie en mode B", "Scanner orbitaire sans injection", "Champ visuel", "Angiographie")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("avis-o-no1", "082-10", "maladies", "Neuropathies optiques", "match", 4,
    "Profil clinique et neuropathie optique : appariez.",
    ["Appariement"],
    ["Papille", "Douleur"],
    "Neuropathies",
    "NOIA : > 50 ans, facteurs de risque vasculaire, baisse brutale indolore, œdème papillaire (pâle si Horton, urgence corticoïdes). NORB : sujet jeune, baisse rapide sur quelques jours, douleur à la mobilisation, fond d’œil normal, révélation possible de sclérose en plaques. Œdème papillaire de stase : acuité longtemps conservée, bilatéral.",
    COUF, saisie=appariement(("Baisse brutale indolore après 50 ans", "NOIA"), ("Jeune, douleur à la mobilisation", "NORB"), ("Acuité conservée, bilatéral", "Œdème papillaire de stase"))))
C(Carte("avis-o-no2", "082-10", "maladies", "NOIA et Horton", "unique", 4,
    "NOIA avec papille pâle et céphalées chez un sujet âgé : évoquer ?",
    ["Maladie de Horton"],
    ["Artérite", "VS"],
    "Urgence",
    "NOIA artéritique : papille œdémateuse pâle (blanc crayeux), céphalées, claudication de la mâchoire, CRP élevée : maladie de Horton, corticothérapie en urgence sans attendre la biopsie pour protéger l’autre œil.",
    COUF, saisie=unique("+Maladie de Horton", "Sclérose en plaques", "Hypertension intracrânienne", "Glaucome aigu")))
C(Carte("avis-o-aur1", "082-12", "maladies", "Aura migraineuse : différentiels", "multiple", 4,
    "Trouble visuel transitoire : diagnostics différentiels de l’aura ?",
    ["AIT", "Décollement postérieur du vitré", "Crise d’épilepsie occipitale"],
    ["Phénomène positif", "Marche"],
    "Différentiels",
    "Aura : phénomènes positifs (scotome scintillant) avec marche progressive en 5-60 min. AIT : déficit négatif brutal (amputation du champ visuel, cécité monoculaire), sans phénomène positif, à évoquer surtout au 1er épisode tardif. Épilepsie occipitale : phénomènes colorés brefs, stéréotypés. Décollement postérieur du vitré : myodésopsies, phosphènes.",
    CEN, saisie=multiple("+AIT", "+Décollement postérieur du vitré", "+Crise d’épilepsie occipitale", "Presbytie", "Conjonctivite")))
C(Carte("avis-o-img1", "082-08", "imagerie", "Trouble visuel et imagerie", "multiple", 4,
    "Trouble visuel récent : quand une IRM cérébrale ?",
    ["Neuropathie optique inexpliquée", "Œdème papillaire bilatéral", "Hémianopsie latérale homonyme"],
    ["Angio-IRM", "Substance blanche"],
    "Indications",
    "IRM (scanner si inaccessible) : neuropathie optique inexpliquée (NORB : lésions de la substance blanche), œdème papillaire (avec angio-IRM veineuse pour une thrombophlébite), atteinte chiasmatique ou rétrochiasmatique. Une occlusion de la veine centrale de la rétine ou un décollement de rétine ne relèvent pas de l’imagerie cérébrale.",
    HASAVC, saisie=multiple("+Neuropathie optique inexpliquée", "+Œdème papillaire bilatéral", "+Hémianopsie latérale homonyme", "Décollement de rétine", "Occlusion veineuse rétinienne")))
C(Carte("avis-o-rpm1", "082-04", "signes", "Réflexe photomoteur", "unique", 4,
    "Éclairage de l’œil droit : pas de réaction ; œil gauche : myosis bilatéral. Lésion ?",
    ["Voie afférente droite"],
    ["Pupille", "Consensuel"],
    "Interprétation",
    "Atteinte afférente (nerf optique droit) : éclairer l’œil droit ne contracte aucune pupille, éclairer le gauche donne un myosis bilatéral (le droit réagit en consensuel). Atteinte efférente (III droit) : réflexes direct et consensuel abolis de ce côté, l’autre pupille réagit normalement. Cécité corticale (lésion occipitale bilatérale) : réflexes conservés.",
    COUF, saisie=unique("+Voie afférente droite", "Voie efférente droite", "Lésion occipitale bilatérale", "Voie afférente gauche")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("avis-i-oed1", "082-13", "signes", "Œdème papillaire au fond d’œil", "multiple", 3,
    "Œdème papillaire : aspect au fond d’œil ?",
    ["Papille saillante", "Bords flous", "Vaisseaux effacés au bord", "Nodules cotonneux péripapillaires"],
    ["Fond d’œil", "Hémorragies"],
    "Aspect",
    "Œdème papillaire : papille saillante, bords flous, effacement des vaisseaux à son bord, hémorragies en flammèches, nodules cotonneux péripapillaires. Bilatéral avec acuité visuelle longtemps conservée : HTIC, imagerie cérébrale en urgence puis ponction lombaire si l’imagerie le permet. Unilatéral avec baisse de vision : NOIA.",
    COUF, saisie=multiple("+Papille saillante", "+Bords flous", "+Vaisseaux effacés au bord", "+Nodules cotonneux péripapillaires", "Excavation papillaire élargie", "Papille blanche atrophique")))
C(Carte("avis-i-oed2", "082-13", "imagerie", "Œdème papillaire bilatéral", "order", 3,
    "Œdème papillaire bilatéral, acuité conservée : examens dans l’ordre ?",
    ["Imagerie cérébrale en urgence", "Ponction lombaire si possible", "Traitement de la cause"],
    ["HTIC", "Pression"],
    "Conduite",
    "Œdème papillaire bilatéral avec acuité longtemps conservée : hypertension intracrânienne ; imagerie cérébrale (IRM avec séquences veineuses) en urgence, puis ponction lombaire avec mesure de pression si l’imagerie le permet, puis traitement de la cause.",
    CEN, saisie=ordre("Imagerie cérébrale en urgence", "Ponction lombaire si possible", "Traitement de la cause")))
C(Carte("avis-i-exa1", "082-05", "imagerie", "Examens ophtalmologiques", "match", 3,
    "Examen ophtalmologique et indication : appariez.",
    ["Appariement"],
    ["Fond d’œil", "Imagerie"],
    "Examens",
    "OCT (tomographie en cohérence optique) : analyse en coupe de la macula (DMLA, œdème maculaire). Angiographie : rétinopathie diabétique, DMLA. Échographie B : rétine inaccessible au fond d’œil (cataracte totale, hémorragie du vitré) pour rechercher un décollement de rétine. Champ visuel : glaucome, neuropathies.",
    COUF, saisie=appariement(("OCT", "Coupe de la macula"), ("Échographie B", "Rétine inaccessible"), ("Champ visuel", "Suivi du glaucome"), ("Angiographie", "Rétinopathie diabétique"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("avis-a-cv1", "082-14", "signes", "Atteintes du champ visuel", "match", 3,
    "Atteinte du champ visuel et lésion : appariez.",
    ["Appariement"],
    ["Voies optiques", "Champ"],
    "Topographie",
    "Hémianopsie bitemporale : chiasma (adénome hypophysaire, craniopharyngiome, méningiome). Quadranopsie supérieure homonyme : lobe temporal (boucle de Meyer). Quadranopsie inférieure homonyme : radiations pariétales. Hémianopsie latérale homonyme avec épargne maculaire : cortex occipital.",
    COUF, saisie=appariement(("Hémianopsie bitemporale", "Chiasma"), ("Quadranopsie supérieure", "Boucle de Meyer"), ("Quadranopsie inférieure", "Radiations pariétales"), ("Épargne maculaire", "Cortex occipital"))))
C(Carte("avis-a-cv2", "082-14", "etiologies", "Hémianopsie bitemporale", "multiple", 3,
    "Hémianopsie bitemporale : causes ?",
    ["Adénome hypophysaire", "Craniopharyngiome", "Méningiome"],
    ["Chiasma", "Compression"],
    "Étiologies",
    "Une hémianopsie bitemporale traduit une compression du chiasma : adénome hypophysaire (le plus fréquent), craniopharyngiome, méningiome.",
    COUF, saisie=multiple("+Adénome hypophysaire", "+Craniopharyngiome", "+Méningiome", "AVC sylvien", "Glaucome")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("avis-r2-rpm1", "082-03", "signes", "Réflexe photomoteur", "truefalse", 4,
    "Atteinte complète du nerf optique droit : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pupille", "Afférence"],
    "Photomoteur",
    "Nerf optique droit atteint totalement : l’éclairement de l’œil droit ne donne aucun réflexe (direct ni consensuel), alors que l’éclairement de l’œil gauche donne les deux (voie efférente intacte). Atteinte partielle : déficit pupillaire afférent relatif, mis en évidence par le test de l’éclairement alterné.",
    COUF, saisie=vrai_faux("V Éclairer le gauche : deux pupilles réagissent | Éclairer le gauche : pas de réaction", "V Éclairer le droit : pas de réaction | Éclairer le droit : réaction normale", "V Test alterné : déficit afférent relatif | Test alterné : atteinte du III")))
C(Carte("avis-r2-mon1", "082-01", "signes", "Trouble visuel mono- ou binoculaire", "unique", 2,
    "Trouble visuel persistant quel que soit l’œil fermé : nature ?",
    ["Binoculaire"],
    ["Vision", "Œil"],
    "Test",
    "On fait fermer alternativement chaque œil : un trouble qui disparaît à la fermeture d’un œil est monoculaire (atteinte de cet œil : cornée, cristallin, rétine, nerf optique ; diplopie monoculaire). Un trouble qui persiste quel que soit l’œil fermé est binoculaire (hémianopsie latérale homonyme, atteinte chiasmatique ou rétrochiasmatique).",
    COUF, saisie=unique("+Binoculaire", "Monoculaire droit", "Monoculaire gauche", "Fonctionnel")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("avis-s2-cmt1", "082-02", "prises-en-charge", "Cécité monoculaire transitoire", "multiple", 3,
    "Cécité monoculaire transitoire : bilan à réaliser ?",
    ["Écho-Doppler des troncs supra-aortiques", "IRM cérébrale", "CRP après 50 ans", "ECG"],
    ["Œil", "AIT"],
    "Démarche",
    "La cécité monoculaire transitoire est une perte visuelle monoculaire brutale et régressive (AIT rétinien, l’artère ophtalmique étant une branche de la carotide interne) ; elle est le plus souvent embolique à partir d’une sténose carotidienne athéromateuse homolatérale. Bilan en urgence comme un AIT : imagerie cérébrale, écho-Doppler des troncs supra-aortiques, ECG, bilan des facteurs de risque vasculaire ; VS/CRP après 50 ans pour une maladie de Horton.",
    HASAVC, saisie=multiple("+Écho-Doppler des troncs supra-aortiques", "+IRM cérébrale", "+CRP après 50 ans", "+ECG", "Électrorétinogramme", "Champ visuel à 3 mois seulement")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("avis-u2-no1", "082-06", "etiologies", "Neuropathies optiques", "match", 3,
    "Associer chaque neuropathie optique à son contexte.",
    ["Appariement"],
    ["Papille", "Baisse visuelle"],
    "Étiologies",
    "Névrite optique rétrobulbaire de la femme jeune : souvent inaugurale d’une sclérose en plaques (IRM). NOIAA : sujet âgé, éliminer une maladie de Horton (risque de bilatéralisation, corticoïdes en urgence). Neuropathie toxique à l’éthambutol : arrêt du médicament. Neuropathie alcool-tabac : scotome central bilatéral. Compression rapidement évolutive : imagerie urgente.",
    COUF, saisie=appariement(("Névrite rétrobulbaire", "Sclérose en plaques"), ("NOIAA artéritique", "Horton"), ("Éthambutol", "Antituberculeux"), ("Alcool-tabac", "Scotome central bilatéral"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("avis-x2-hiv1", "082-17", "signes", "Hémorragie du vitré", "truefalse", 2,
    "Hémorragie du vitré : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Vision"],
    "Tableau",
    "Hémorragie du vitré : baisse de vision brutale indolore, souvent précédée d’une « pluie de suie » (myodésopsies) ; fond d’œil inaccessible si elle est dense : échographie en mode B en urgence pour rechercher un décollement de rétine associé. Causes : rétinopathie diabétique proliférante, déchirure rétinienne, occlusion veineuse. Le glaucome chronique n’en est pas une cause.",
    COUF, saisie=vrai_faux("V Indolore | Douloureuse", "V Échographie B si fond d’œil inaccessible | IRM orbitaire si fond d’œil inaccessible", "V Rétinopathie diabétique proliférante : cause | Glaucome chronique : cause")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("avis-c3-dr1", "082-15", "prises-en-charge", "Décollement de rétine : urgence", "unique", 2,
    "Décollement de rétine : facteur déterminant l’urgence chirurgicale ?",
    ["Macula encore à plat"],
    ["Rétine", "Urgence"],
    "Vision",
    "Décollement de rétine : précédé de signes de déchirure (éclairs lumineux = phosphènes, myodésopsies, parfois « pluie de suie ») puis voile progressif ; baisse d’acuité si la macula est touchée ; fond d’œil dilaté en urgence ; chirurgie d’autant plus urgente que la macula est encore à plat.",
    COUF, saisie=unique("+Macula encore à plat", "Âge du patient", "Œil dominant", "Existence d’une myopie")))
C(Carte("avis-c3-hlh1", "082-01", "signes", "Trouble binoculaire : localisation", "unique", 2,
    "Hémianopsie latérale homonyme : trouble mono- ou binoculaire ?",
    ["Binoculaire"],
    ["Champ visuel", "Localisation"],
    "Occlusion",
    "On fait fermer alternativement chaque œil : un trouble monoculaire (persistant à l’occlusion de l’œil sain) relève de l’œil ou du nerf optique ; un trouble binoculaire (diplopie disparaissant à l’occlusion d’un œil, hémianopsie latérale homonyme) relève des voies rétrochiasmatiques ou de l’oculomotricité.",
    COUF, saisie=unique("+Binoculaire", "Monoculaire", "Réfractive", "Cornéenne")))
C(Carte("avis-c3-aura1", "082-11", "signes", "Aura migraineuse : aspect", "multiple", 2,
    "Aura migraineuse visuelle : caractéristiques ?",
    ["Lignes brisées en zigzag", "Extension progressive", "Durée de 5 à 60 minutes"],
    ["Migraine", "Vision"],
    "Aura",
    "Aura migraineuse visuelle : scotome scintillant qui débute près du point de fixation et s’étend vers la périphérie d’un hémichamp (marche migraineuse), lignes brisées en zigzag, durée 5 à 60 minutes, réversible, suivie ou non de céphalée ; les antécédents personnels et la répétition d’épisodes identiques renforcent le diagnostic.",
    CEN, saisie=multiple("+Lignes brisées en zigzag", "+Extension progressive", "+Durée de 5 à 60 minutes", "Début brutal maximal d’emblée", "Durée de plusieurs jours")))
C(Carte("avis-c3-eth1", "082-06", "medicaments", "Éthambutol et nerf optique", "unique", 2,
    "Neuropathie optique sous éthambutol : conduite ?",
    ["Arrêt immédiat du médicament"],
    ["Nerf optique", "Toxique"],
    "Toxique",
    "Atteintes urgentes des voies optiques : Horton (corticothérapie immédiate), HTIC, apoplexie hypophysaire, compression rapidement évolutive (imagerie urgente) ; névrite optique de la SEP ; une neuropathie optique toxique à l’éthambutol impose l’arrêt du médicament mais n’est pas toujours réversible ; IRM selon le contexte.",
    CEN, saisie=unique("+Arrêt immédiat du médicament", "Augmentation de la dose", "Corticothérapie à vie", "Contrôle ophtalmologique à 1 an")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("avis-d3-cmt1", "082-02", "mecanismes", "Cécité monoculaire transitoire : mécanisme", "unique", 2,
    "Cécité monoculaire transitoire : pourquoi explorer la carotide homolatérale ?",
    ["Artère ophtalmique issue de la carotide interne"],
    ["Œil", "Carotide"],
    "Raison",
    "La cécité monoculaire transitoire est une perte visuelle monoculaire brutale de quelques minutes, équivalent d’AIT ; la rétine est vascularisée par l’artère ophtalmique, l’artère ophtalmique étant une branche de la carotide interne : elle est le plus souvent embolique à partir d’une sténose carotidienne athéromateuse ; rechercher une sténose carotidienne du même côté (écho-Doppler), bilan des facteurs de risque vasculaire.",
    HASAVC, saisie=unique("+Artère ophtalmique issue de la carotide interne", "Croisement des fibres au chiasma", "Origine vertébrale de l’artère rétinienne", "Drainage veineux de la rétine par le sinus caverneux homolatéral")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("avis-e3-aur1", "082-12", "maladies", "Aura : différentiels", "match", 2,
    "Trouble neurologique transitoire et diagnostic : appariez.",
    ["Appariement"],
    ["Céphalée", "Cerveau"],
    "Différentiels",
    "Diagnostics différentiels de l’aura migraineuse : AIT (déficit d’emblée maximal, négatif, sans marche progressive), crise épileptique focale (durée brève, phénomènes positifs stéréotypés, parfois suivie d’une crise généralisée), amaurose fugace (monoculaire), décollement de rétine (phosphènes, myodésopsies, voile) ; aura : marche progressive sur plusieurs minutes, symptômes positifs puis négatifs.",
    CEN, saisie=appariement(("Déficit d’emblée maximal", "AIT"), ("Marche progressive en plusieurs minutes", "Aura migraineuse"), ("Cécité monoculaire brève", "Amaurose fugace"))))

# --- couverture 2026-12 (vague 40) ---
C(Carte("avis-h3-dr1", "082-15", "signes", "Décollement de rétine : signes", "multiple", 2,
    "Décollement de rétine : signes évocateurs ?",
    ["Éclairs lumineux", "Pluie de suie", "Voile progressif du champ visuel"],
    ["Œil", "Myopie"],
    "Signes",
    "Décollement de rétine : phosphènes (éclairs lumineux), myodésopsies parfois en « pluie de suie », puis amputation du champ visuel en voile progressif ; baisse d’acuité si la macula est touchée ; terrain : myopie forte, chirurgie de cataracte ; fond d’œil dilaté en urgence ; chirurgie d’autant plus urgente que la macula est encore à plat.",
    COUF, saisie=multiple("+Éclairs lumineux", "+Pluie de suie", "+Voile progressif du champ visuel", "Œil rouge douloureux", "Douleur oculaire intense")))
C(Carte("avis-h3-dr2", "082-15", "prises-en-charge", "Décollement de rétine : urgence", "truefalse", 2,
    "Décollement de rétine : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Urgence"],
    "Urgence",
    "Décollement de rétine : fond d’œil dilaté en urgence ; chirurgie d’autant plus urgente que la macula est encore à plat ; terrain : myopie forte, chirurgie de cataracte.",
    COUF, saisie=vrai_faux("V Plus urgent si la macula est encore à plat | Moins urgent si la macula est encore à plat", "V Myopie forte : terrain favorisant | Hypermétropie forte : terrain favorisant", "F Fond d’œil sans dilatation suffisant | Fond d’œil dilaté indispensable")))
C(Carte("avis-h3-mono1", "082-01", "signes", "Trouble visuel mono ou binoculaire", "truefalse", 2,
    "Trouble visuel : mono ou binoculaire, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Examen"],
    "Occlusion",
    "On fait fermer alternativement chaque œil : un trouble qui disparaît à l’occlusion de l’œil atteint est monoculaire (cornée, cristallin, rétine) ; un trouble qui persiste quel que soit l’œil fermé est binoculaire (hémianopsie latérale homonyme) ; une diplopie persistant à l’occlusion de l’œil sain est monoculaire.",
    COUF, saisie=vrai_faux("V Persistant quel que soit l’œil fermé : binoculaire | Persistant quel que soit l’œil fermé : monoculaire", "V Hémianopsie latérale homonyme : binoculaire | Hémianopsie latérale homonyme : monoculaire", "F Cataracte : trouble binoculaire | Cataracte : trouble monoculaire")))
C(Carte("avis-h3-rpm1", "082-03", "signes", "Réflexe photomoteur : interprétation", "match", 3,
    "Associer chaque anomalie pupillaire à sa lésion",
    ["Appariement"],
    ["Œil", "Pupille"],
    "Photomoteur",
    "Atteinte afférente (nerf optique) : le direct est aboli ou diminué du côté atteint, le consensuel est conservé en éclairant l’œil sain (voie efférente intacte), signe de Marcus Gunn ; atteinte efférente (III) : mydriase aréflexique, direct et consensuel abolis de l’œil atteint.",
    COUF, saisie=appariement(("Signe de Marcus Gunn", "Atteinte du nerf optique"), ("Mydriase aréflexique", "Atteinte du III"), ("Consensuel conservé vers l’œil sain", "Voie efférente intacte"))))
C(Carte("avis-h3-aura1", "082-11", "signes", "Aura migraineuse visuelle", "truefalse", 2,
    "Aura visuelle d’une migraine : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Migraine"],
    "Aura",
    "L’aura visuelle typique est un scotome scintillant qui débute près du point de fixation et s’étend vers la périphérie d’un hémichamp en lignes brisées en zigzag, en 5 à 60 min (marche migraineuse) ; les antécédents personnels et la répétition d’épisodes identiques renforcent le diagnostic.",
    CEN, saisie=vrai_faux("V Débute près du point de fixation | Débute en périphérie du champ", "V Progression en 5 à 60 min | Installation en quelques secondes", "F Lignes droites fixes | Lignes brisées en zigzag")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("avis-i3-cmt1", "082-02", "maladies", "Cécité monoculaire transitoire", "truefalse", 2,
    "Cécité monoculaire transitoire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Carotide"],
    "AIT rétinien",
    "La cécité monoculaire transitoire est une perte visuelle monoculaire brutale de quelques minutes : c’est un accident ischémique transitoire rétinien (l’artère ophtalmique étant une branche de la carotide interne), le plus souvent embolique à partir d’une sténose carotidienne athéromateuse homolatérale ; rechercher une sténose carotidienne du même côté, bilan des facteurs de risque vasculaire ; chez le sujet âgé éliminer une ACG.",
    CEN, saisie=vrai_faux("V AIT rétinien | Migraine ophtalmique", "V Sténose carotidienne du même côté | Sténose carotidienne du côté opposé", "F Durée de plusieurs heures | Durée de quelques minutes")))
C(Carte("avis-i3-no1", "082-06", "maladies", "Atteinte du nerf optique : causes", "match", 3,
    "Baisse visuelle par atteinte du nerf optique : relier cause et terrain",
    ["Appariement"],
    ["Œil", "Nerf"],
    "Causes",
    "Causes d’atteinte du nerf optique : névrite optique rétrobulbaire de la femme jeune, souvent inaugurale d’une sclérose en plaques ; neuropathie optique ischémique antérieure (sujet âgé, ACG) ; compression (méningiome, anévrisme, adénome hypophysaire) : imagerie urgente si compression rapidement évolutive ; toxique (éthambutol : arrêt du médicament, pas une urgence vitale).",
    CEN, saisie=appariement(("Névrite optique de la femme jeune", "Sclérose en plaques"), ("Neuropathie toxique", "Éthambutol"), ("Hémianopsie bitemporale", "Adénome hypophysaire"), ("Neuropathie ischémique du sujet âgé", "Artérite à cellules géantes"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("avis-k3-oed1", "082-13", "signes", "Œdème papillaire", "truefalse", 2,
    "Œdème papillaire au fond d’œil : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Papille"],
    "Papille",
    "L’œdème papillaire se reconnaît à une papille saillante, à bords flous, avec hémorragies en flammèches ; bilatéral avec acuité longtemps conservée et céphalées : hypertension intracrânienne : imagerie en urgence (IRM avec angio-IRM veineuse) puis ponction lombaire avec mesure de pression si l’imagerie le permet ; unilatéral avec baisse de vision : évoque une NOIA ou une névrite optique.",
    COUF, saisie=vrai_faux("V Bilatéral avec acuité conservée : HTIC | Bilatéral avec acuité conservée : NOIA", "V Hémorragies en flammèches | Exsudats secs maculaires isolés", "F Ponction lombaire avant l’imagerie | Ponction lombaire après l’imagerie")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("avis-ov1-myo", "082-16", "etiologies", "Décollement de rétine : terrain réfractif", "unique", 3,
    "Décollement de rétine rhegmatogène : principal facteur de risque réfractif ?",
    ["Myopie"],
    ["Œil long", "Déchirure"],
    "Facteur de risque",
    "Décollement de rétine rhegmatogène : déchirure rétinienne favorisée par la myopie (surtout forte), la chirurgie de la cataracte, un traumatisme oculaire et un antécédent controlatéral ; signes d’alerte : myodésopsies, phosphènes, puis voile ; chirurgie urgente, surtout si la macula est encore à plat.",
    COUF, saisie=unique("+Myopie", "Hypermétropie", "Presbytie", "Astigmatisme")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-082-01", "082-07", "maladies", "Baisse de vision brutale", "unique", 5,
    "Fond d’œil : rétine blanche et macula rouge cerise. Diagnostic ?",
    ["Occlusion de l’artère centrale"],
    ["Cécité brutale indolore", "Pupille peu réactive"],
    "Repère",
    "L’OACR montre un œdème blanc ischémique épargnant la fovéa ; c’est l’équivalent d’un AVC.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Occlusion de l’artère centrale", "Occlusion de la veine centrale", "Décollement de rétine", "DMLA exsudative")))
C(Carte("v70-082-02", "082-07", "maladies", "Baisse de vision brutale", "unique", 5,
    "Fond d’œil : hémorragies en flammèches diffuses et vaisseaux dilatés. Diagnostic ?",
    ["Occlusion de la veine centrale"],
    ["HTA", "Au réveil souvent"],
    "Repère",
    "L’OVCR montre veines tortueuses, hémorragies et œdème papillaire ; risque d’œdème maculaire et de glaucome néovasculaire.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Occlusion de la veine centrale", "Occlusion de l’artère centrale", "Rétinite à CMV", "Occlusion d’une branche artérielle")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-082-03", "082-11", "mecanismes", "Aura migraineuse", "unique", 6,
    "Aura visuelle de la migraine : quelle région du cerveau est en cause ?",
    ["Cortex occipital"],
    ["Dépression corticale envahissante", "Deux yeux concernés"],
    "Anatomie",
    "Une vague de dépression électrique progresse de 3 mm par minute.",
    ("Collège des enseignants de neurologie · Référentiel, troubles visuels d’origine neurologique", "https://www.cen-neurologie.fr"), saisie=unique("+Cortex occipital", "Rétine", "Cervelet", "Lobe frontal")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-082-04", "082-04", "signes", "Œil rouge", "unique", 6,
    "Uvéite antérieure : quelle taille de pupille ?",
    ["Myosis"],
    ["Synéchies", "Pupille déformée"],
    "Sémiologie",
    "Dans le glaucome aigu, c’est l’inverse.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Myosis", "Anisocorie alternante", "Taille normale", "Mydriase aréactive")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-082-05", "082-07", "medicaments", "Baisse brutale de vision", "unique", 7,
    "OACR vue dans les 4 h 30 : quel traitement discuter en unité neurovasculaire ?",
    ["Thrombolyse"],
    ["Mêmes règles qu’un AVC", "Essais en cours"],
    "Repère",
    "Le pronostic visuel reste sombre.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Thrombolyse", "Laser", "Corticoïdes locaux", "Vitrectomie")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-082-06", "082-04", "signes", "Pupille", "unique", 7,
    "Pupille qui se dilate quand la lumière passe d’un œil à l’autre : quel signe ?",
    ["Marcus Gunn"],
    ["Déficit pupillaire afférent", "Névrite optique"],
    "Sémiologie",
    "Il prouve une atteinte du nerf optique ou une rétine très lésée.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Marcus Gunn", "Argyll Robertson", "Adie", "Claude Bernard-Horner")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-082-07", "082-01", "signes", "Troubles visuels", "unique", 7,
    "Hémianopsie latérale homonyme : que voit chaque œil seul ?",
    ["Même moitié manquante"],
    ["Atteinte rétrochiasmatique", "Persiste œil fermé"],
    "Sémiologie",
    "À ne pas prendre pour une cécité d’un œil.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Même moitié manquante", "Champ normal", "Champ central seul", "Tout noir")))
C(Carte("v70-082-08", "082-03", "signes", "Troubles visuels", "unique", 7,
    "Mydriase aréactive d’un œil, consensuel conservé en face : quelle voie est lésée ?",
    ["Efférente"],
    ["Nerf III ou collyre", "Vision normale"],
    "Sémiologie",
    "Afférente : les deux pupilles restent grandes.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Efférente", "Afférente", "Visuelle corticale", "Sympathique")))
C(Carte("v70-082-09", "082-11", "signes", "Troubles visuels", "unique", 7,
    "Aura migraineuse : quel nom porte la tache brillante bordée de zigzags ?",
    ["Scotome scintillant"],
    ["S’étend en minutes", "Spectre de fortification"],
    "Sémiologie",
    "Suivie de la céphalée.",
    ("Collège des enseignants de neurologie · Référentiel, troubles visuels d’origine neurologique", "https://www.cen-neurologie.fr"), saisie=unique("+Scotome scintillant", "Phosphène fixe", "Métamorphopsie", "Amaurose")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-082-10", "082-04", "signes", "Pupilles", "unique", 7,
    "Pupille gauche dilatée, éclairement direct et consensuel inefficaces à gauche : quelle atteinte ?",
    ["Voie efférente gauche"],
    ["Nerf III ou collyre", "L’autre pupille réagit"],
    "Sémiologie",
    "Pilocarpine : distingue atropine et paralysie.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Voie efférente gauche", "Voie afférente gauche", "Chiasma", "Cortex occipital")))
C(Carte("v70-082-11", "082-05", "imagerie", "Ophtalmologie", "unique", 7,
    "Quel examen calcule la puissance de l’implant de cataracte ?",
    ["Biométrie"],
    ["Longueur axiale, kératométrie", "Avant chirurgie"],
    "Exploration",
    "Échographie A ou optique.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Biométrie", "OCT maculaire", "Pachymétrie", "Gonioscopie")))
C(Carte("v70-082-12", "082-08", "imagerie", "Trouble visuel récent", "unique", 7,
    "Hémianopsie bitemporale : quelle imagerie demander ?",
    ["IRM hypophysaire"],
    ["Chiasma", "Adénome"],
    "Repère",
    "Bilan hormonal associé.",
    ("Collège des enseignants de neurologie · Référentiel, troubles visuels d’origine neurologique", "https://www.cen-neurologie.fr"), saisie=unique("+IRM hypophysaire", "Doppler carotidien", "Scanner des rochers", "Échographie B")))
C(Carte("v70-082-13", "082-09", "signes", "Vaisseaux rétiniens", "unique", 7,
    "OACR : quel aspect de la macula ?",
    ["Rouge cerise"],
    ["Œdème blanc rétinien", "Cécité brutale indolore"],
    "Sémiologie",
    "AVC : appeler le 15.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Rouge cerise", "Jaune d’œuf", "Cocarde noire", "Drusen")))
C(Carte("v70-082-14", "082-12", "signes", "Aura migraineuse", "unique", 7,
    "Scotome scintillant : combien de temps dure-t-il ?",
    ["5 à 60 minutes"],
    ["Extension progressive", "Les deux yeux"],
    "Durée",
    "AIT : déficit d’emblée.",
    ("Collège des enseignants de neurologie · Référentiel, troubles visuels d’origine neurologique", "https://www.cen-neurologie.fr"), saisie=unique("+5 à 60 minutes", "2 secondes", "6 heures", "3 jours")))
C(Carte("v70-082-15", "082-16", "signes", "Décollement de rétine", "unique", 7,
    "Décollement de rétine : quels signes annoncent la déchirure ?",
    ["Myodésopsies et phosphènes"],
    ["Puis voile noir", "Myope"],
    "Sémiologie",
    "Laser sur déchirure.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Myodésopsies et phosphènes", "Douleur et rougeur", "Micropsie et métamorphopsies", "Diplopie et ptosis")))
C(Carte("v70-082-16", "082-16", "prises-en-charge", "Décollement de rétine", "unique", 7,
    "Décollement de rétine, macula encore à plat : quel délai opératoire ?",
    ["24 à 48 heures"],
    ["Sauver la vision centrale", "Repos adapté"],
    "Échéance",
    "Macula soulevée : moins urgent.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+24 à 48 heures", "3 mois", "6 semaines", "1 an")))
C(Carte("v71-082-01", "082-05", "imagerie", "Longueur de l’œil", "unique", 5,
    "Quel examen mesure la longueur axiale de l’œil ?",
    ["Biométrie"],
    ["Avant l’opération du cristallin", "Laser ou ultrasons"],
    "Examen",
    "Avec la courbure de la cornée, il donne la puissance de l’implant.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Biométrie", "Campimétrie", "Tonométrie", "Gonioscopie")))
C(Carte("v71-082-02", "082-04", "medicaments", "Pilocarpine", "unique", 3,
    "Quel état de la pupille donne une goutte de pilocarpine ?",
    ["Myosis"],
    ["Parasympathomimétique", "Baisse la pression oculaire"],
    "État",
    "L’uvéite, les morphiniques et l’atteinte sympathique le donnent aussi.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Myosis", "Mydriase", "Anisocorie physiologique", "Hippus")))
C(Carte("v71-082-03", "082-06", "maladies", "La vascularite de l’octogénaire", "unique", 1,
    "Quelle vascularite menace la vue d’un octogénaire ?",
    ["Maladie de Horton"],
    ["Artère temporale indurée", "CRP élevée"],
    "Vascularite",
    "Une NOIAA peut rendre aveugle en quelques heures.",
    ("Collège des enseignants de neurologie · Référentiel, troubles visuels d’origine neurologique", "https://www.cen-neurologie.fr"), saisie=unique("+Maladie de Horton", "Maladie de Takayasu", "Maladie de Kawasaki", "Maladie de Buerger")))
C(Carte("v71-082-04", "082-06", "medicaments", "Avant même la biopsie", "unique", 1,
    "Amaurose transitoire et suspicion d’ACG : que débuter sans attendre la biopsie ?",
    ["Corticothérapie immédiate"],
    ["Sauver le second œil", "Biopsie dans les jours suivants"],
    "Traitement",
    "La biopsie reste possible les jours suivants.",
    ("Collège des enseignants de neurologie · Référentiel, troubles visuels d’origine neurologique", "https://www.cen-neurologie.fr"), saisie=unique("+Corticothérapie immédiate", "Antiagrégant seul", "Antibiothérapie intraveineuse", "Surveillance de la CRP")))
C(Carte("v71-082-05", "082-06", "maladies", "L’IRM cherche des plaques", "unique", 1,
    "Névrite optique rétrobulbaire : quelle maladie l’IRM cherche-t-elle ?",
    ["Sclérose en plaques"],
    ["Fond d’œil normal", "Femme jeune"],
    "Maladie",
    "Elle révèle la maladie une fois sur cinq environ.",
    ("Collège des enseignants de neurologie · Référentiel, troubles visuels d’origine neurologique", "https://www.cen-neurologie.fr"), saisie=unique("+Sclérose en plaques", "Maladie d’Alzheimer", "Sclérose tubéreuse", "Neurofibromatose")))
C(Carte("v71-082-06", "082-06", "prises-en-charge", "Il confond le rouge et le vert", "unique", 2,
    "Axe rouge-vert altéré sous quadrithérapie : quelle décision ?",
    ["Arrêt de l’éthambutol"],
    ["Toxicité dose-dépendante", "Insuffisance rénale favorisante"],
    "Décision",
    "La récupération est lente, parfois incomplète.",
    ("Collège des enseignants de neurologie · Référentiel, troubles visuels d’origine neurologique", "https://www.cen-neurologie.fr"), saisie=unique("+Arrêt de l’éthambutol", "Arrêt de la rifampicine", "Baisse de l’isoniazide", "Ajout de vitamine A")))
C(Carte("v71-082-07", "082-09", "signes", "Une tache sur fond blanc", "unique", 1,
    "Rétine pâle et œdémateuse après un embole : comment apparaît la fovéa ?",
    ["Rouge cerise"],
    ["Choroïde visible par transparence", "Baisse brutale"],
    "Aspect",
    "La choroïde s’y voit par transparence.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Rouge cerise", "Noire d’encre", "Jaune citron", "Grise")))
C(Carte("v71-082-08", "082-12", "seuils", "Moins d’une heure", "unique", 2,
    "Zigzags lumineux qui s’étendent avant une migraine : quelle durée attendre ?",
    ["5 à 60 minutes"],
    ["Extension progressive", "Bilatéral"],
    "Durée",
    "Au-delà, un avis neurologique s’impose.",
    ("Collège des enseignants de neurologie · Référentiel, troubles visuels d’origine neurologique", "https://www.cen-neurologie.fr"), saisie=unique("+5 à 60 minutes", "2 à 10 secondes", "6 à 12 heures", "2 à 3 jours")))
C(Carte("v71-082-09", "082-01", "signes", "Un œil caché, deux images", "unique", 2,
    "Vision double qui persiste quand on cache l’œil normal : où est la lésion ?",
    ["Atteinte du globe"],
    ["Diplopie monoculaire", "Cataracte ou cornée"],
    "Origine",
    "Une cataracte ou une cornée irrégulière l’explique.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Atteinte du globe", "Paralysie du VI", "Tronc cérébral", "Myasthénie")))
C(Carte("v71-082-10", "082-01", "signes", "La même moitié du monde", "unique", 3,
    "Lésion du tractus optique gauche : que perçoit chaque œil testé séparément ?",
    ["Même moitié manquante"],
    ["Côté droit du champ", "Acuité conservée"],
    "Constat",
    "L’acuité est conservée.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Même moitié manquante", "Moitiés opposées manquantes", "Centre manquant d’un côté", "Champ complet")))
C(Carte("v71-082-11", "082-15", "signes", "Le rideau qui tombe", "unique", 2,
    "Rétine décollée : comment évolue l’amputation du champ visuel ?",
    ["Un voile progressif"],
    ["Rideau", "Du côté opposé à la lésion"],
    "Évolution",
    "La macula encore à plat rend la chirurgie urgente.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Un voile progressif", "Une perte maximale en une seconde", "Une amélioration par paliers", "Une gêne seulement nocturne")))
C(Carte("v71-082-12", "082-15", "signes", "Cent points noirs", "unique", 2,
    "Décollement de rétine : que voit le patient quand un vaisseau se rompt ?",
    ["Une pluie de suie"],
    ["Hémorragie du vitré", "Déchirure"],
    "Symptôme",
    "Éclairs lumineux et voile progressif sont les autres signes.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Une pluie de suie", "Des halos colorés", "Une diplopie verticale", "Un voile laiteux au réveil")))
C(Carte("v71-082-13", "082-05", "imagerie", "Quand la lumière ne passe plus", "unique", 2,
    "Échographie de l’œil en mode B : quelle indication principale ?",
    ["Hémorragie du vitré masquant la rétine"],
    ["Fond d’œil impossible", "Décollement à éliminer"],
    "Indication",
    "La sonde se pose sur la paupière fermée.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Hémorragie du vitré masquant la rétine", "Conjonctivite virale", "Astigmatisme", "Chalazion de la paupière")))
C(Carte("v71-082-14", "082-05", "imagerie", "Une tranche au micron", "unique", 1,
    "Examen ophtalmologique OCT : que montre-t-il ?",
    ["Une coupe de la macula"],
    ["Sans contact", "Infrarouge"],
    "Image",
    "Il suit aussi la couche des fibres nerveuses.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Une coupe de la macula", "Une carte du champ visuel", "Un tracé électrique", "Une mesure de pression")))
C(Carte("v71-082-15", "082-04", "signes", "L’œil sain commande encore", "unique", 3,
    "Réflexe photomoteur, nerf optique droit atteint : que fait l’éclairage de l’œil gauche ?",
    ["Il contracte les deux pupilles"],
    ["Voie efférente intacte", "Réflexe consensuel"],
    "Réaction",
    "En passant la lampe à droite, les pupilles se redilatent.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Il contracte les deux pupilles", "Il ne provoque rien", "Il dilate la droite seule", "Il dilate la gauche seule")))
C(Carte("v71-082-16", "082-03", "signes", "L’œil qui n’obéit plus", "unique", 7,
    "Éclairer l’œil droit ne resserre que la pupille gauche : quelle voie est atteinte ?",
    ["La voie efférente droite"],
    ["Parasympathique du III", "Vision conservée"],
    "Voie",
    "Une atteinte afférente abolirait les deux réponses à l’éclairement droit.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+La voie efférente droite", "La voie afférente droite", "Le chiasma", "Le tractus optique gauche")))
C(Carte("v71-082-17", "082-07", "medicaments", "Quatre heures et demie", "unique", 7,
    "Cécité brutale d’un œil depuis 2 heures, tache rouge cerise : quel traitement envisager en UNV ?",
    ["Une thrombolyse intraveineuse"],
    ["Alerte AVC", "Hors contre-indication"],
    "Traitement",
    "Le niveau de preuve reste limité, la décision est collégiale.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Une thrombolyse intraveineuse", "Une vitrectomie", "Une injection d’anti-VEGF", "Une photocoagulation")))
C(Carte("v71-082-18", "082-08", "imagerie", "Voir l’adénome", "unique", 7,
    "Quel examen confirme un macroadénome responsable d’un trouble du champ visuel ?",
    ["IRM hypophysaire"],
    ["Coupes coronales", "Gadolinium"],
    "Examen",
    "Elle précise le rapport entre la tumeur et le chiasma.",
    ("Collège des enseignants de neurologie · Référentiel, troubles visuels d’origine neurologique", "https://www.cen-neurologie.fr"), saisie=unique("+IRM hypophysaire", "Scanner des sinus", "Échographie orbitaire", "Angiographie rétinienne")))
C(Carte("v71-082-19", "082-11", "mecanismes", "Des éclairs et des couleurs", "unique", 6,
    "Hallucinations visuelles élémentaires après un infarctus postérieur : quelle région ?",
    ["Cortex occipital"],
    ["Artère cérébrale postérieure", "Phosphènes"],
    "Région",
    "Les images complexes viennent plutôt du lobe temporal.",
    ("Collège des enseignants de neurologie · Référentiel, troubles visuels d’origine neurologique", "https://www.cen-neurologie.fr"), saisie=unique("+Cortex occipital", "Cortex frontal", "Cortex pariétal", "Cervelet")))
C(Carte("v71-082-20", "082-04", "mecanismes", "Deux yeux, une lampe", "unique", 7,
    "III gauche comprimé : quelle partie du réflexe photomoteur est atteinte ?",
    ["Voie efférente gauche"],
    ["Pupille large de ce côté", "Vision conservée"],
    "Partie",
    "L’autre pupille réagit dans les deux éclairements.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Voie efférente gauche", "Voie afférente gauche", "Voie afférente droite", "Voie efférente droite")))
C(Carte("v71-082-21", "082-07", "complications", "Le cerveau derrière l’œil", "unique", 5,
    "Occlusion artérielle rétinienne : pourquoi hospitaliser en neurologie vasculaire ?",
    ["Risque élevé d’infarctus cérébral"],
    ["Même mécanisme embolique", "IRM de diffusion"],
    "Raison",
    "D’où un bilan en unité neurovasculaire.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Risque élevé d’infarctus cérébral", "Risque d’infection du vitré", "Surveillance de la pression oculaire", "Attente d’une greffe de cornée")))
C(Carte("v71-082-22", "082-07", "medicaments", "Avant même la biopsie", "unique", 5,
    "Neuropathie optique d’une artérite à cellules géantes : que débuter sans délai ?",
    ["Corticothérapie"],
    ["Second œil menacé", "Bolus intraveineux"],
    "Traitement",
    "L’objectif est de sauver l’autre œil.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Corticothérapie", "Anticoagulation", "Thrombolyse", "Laser rétinien")))
C(Carte("v71-082-23", "082-04", "signes", "L’éclairage alterné", "unique", 7,
    "Vision d’un œil effondrée, fond d’œil normal : que chercher à l’éclairage alterné ?",
    ["Marcus Gunn"],
    ["Déficit afférent", "Atteinte unilatérale"],
    "Signe",
    "La pupille se dilate au lieu de se contracter.",
    ("Collège des ophtalmologistes universitaires de France (COUF) · Ophtalmologie, item 82", "https://www.sfo-online.fr"), saisie=unique("+Marcus Gunn", "Argyll Robertson", "Claude Bernard-Horner", "Pupille d’Adie")))
