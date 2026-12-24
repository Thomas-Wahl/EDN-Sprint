"""Item 306 · Tumeurs de l’ovaire."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("CNGOF · Référentiel de gynécologie-obstétrique, item 306 Tumeurs de l’ovaire", "https://www.cngof.fr")
INCA = ("INCa · Cancer de l’ovaire ; CNGOF-FRANCOGYN · Tumeurs de l’ovaire présumées bénignes (2013) et cancers de l’ovaire (2019)", "https://www.e-cancer.fr")

LOT = Lot(items=[306], theme={306: "gyn"}, icone={306: "uterus"}, etiquette={306: "Tumeurs de l’ovaire"})
C = LOT.cartes.append

C(Carte("tovr-types", "306-01", "maladies", "Tumeurs ovariennes bénignes et malignes", "sort", 2,
    "Classez chaque tumeur ovarienne : bénigne ou maligne ?",
    ["Bénigne : tératome mature"],
    ["Cystadénome séreux", "Cystadénocarcinome séreux"],
    "Kyste organique",
    "Kystes fonctionnels (folliculaire, corps jaune) : non tumoraux, régressent spontanément. Tumeurs bénignes (kystes organiques) : cystadénome séreux, cystadénome mucineux, tératome mature (kyste dermoïde), endométriome, fibrome ovarien. Tumeurs malignes : carcinomes épithéliaux (90 %, dont séreux de haut grade le plus fréquent), tumeurs germinales malignes (dysgerminome, femme jeune), tumeurs des cordons sexuels (granulosa), métastases (Krukenberg d’origine digestive). Tumeurs frontières (borderline) : intermédiaires.",
    INCA, saisie=tri("Bénigne", "Maligne", a=["Tératome mature", "Cystadénome séreux", "Endométriome"], b=["Cystadénocarcinome séreux", "Dysgerminome", "Tumeur de Krukenberg"])))
C(Carte("tovr-fonctionnel", "306-01", "prises-en-charge", "Kyste fonctionnel", "single", 2,
    "Kyste ovarien uniloculaire anéchogène de 4 cm : conduite ?",
    ["Échographie de contrôle à 3 mois"],
    ["Kyste fonctionnel", "Régression spontanée"],
    "Patience",
    "Un kyste uniloculaire, anéchogène, à paroi fine, de moins de 10 cm, chez une femme non ménopausée, est probablement fonctionnel : contrôle échographique à 3 mois, en début de cycle ; la plupart régressent. La pilule œstroprogestative ne fait pas régresser un kyste fonctionnel existant. Persistance au-delà de 3 mois : kyste organique, à caractériser (IRM) et à discuter en chirurgie.",
    CNGOF, saisie=unique("+Échographie à 3 mois", "Kystectomie en urgence", "CA 125 et TEP-scanner d’emblée", "Ponction échoguidée")))
C(Carte("tovr-histo", "306-02", "maladies", "Types histologiques ovariens", "match", 3,
    "Associez chaque tumeur à son origine histologique.",
    ["Tératome → cellules germinales"],
    ["Granulosa", "Cystadénome"],
    "Trois contingents",
    "Tumeurs épithéliales (surface ou trompe) : cystadénomes, tumeurs frontières, carcinomes séreux, mucineux, endométrioïdes, à cellules claires. Tumeurs germinales : tératome mature (kyste dermoïde, le plus fréquent avant 30 ans), dysgerminome, tumeur du sac vitellin (alphafœtoprotéine). Tumeurs des cordons sexuels et du stroma : tumeur de la granulosa (sécrète des œstrogènes : métrorragies, hyperplasie endométriale), fibrome-thécome (syndrome de Demons-Meigs). Métastases ovariennes : tumeur de Krukenberg (cancer gastrique ou colique).",
    CNGOF, saisie=appariement(("Tératome mature", "Germinale"), ("Tumeur de la granulosa", "Cordons sexuels"), ("Cystadénome séreux", "Épithéliale"), ("Tumeur de Krukenberg", "Métastase digestive"))))
C(Carte("tovr-epidemio", "306-03", "sante-publique", "Épidémiologie du cancer de l’ovaire", "multi", 3,
    "Épidémiologie du cancer de l’ovaire en France ?",
    ["Diagnostic tardif, stade avancé"],
    ["≈ 5 000 cas par an", "Pronostic sombre"],
    "Diagnostic tardif",
    "Cancer de l’ovaire : environ 5 000 à 5 500 nouveaux cas et 3 500 décès par an en France ; âge médian au diagnostic ≈ 65 ans ; 75 % découverts à un stade avancé (FIGO III-IV, carcinose péritonéale) car longtemps asymptomatique ; survie à 5 ans ≈ 40-45 % tous stades confondus, > 90 % au stade I. Les tumeurs bénignes sont bien plus fréquentes et touchent surtout la femme jeune. Aucun dépistage organisé n’est recommandé en population générale.",
    INCA, saisie=multiple("+75 % découverts à un stade avancé", "+Survie à 5 ans < 50 %", "+Pas de dépistage organisé", "Pic de fréquence avant 30 ans", "Dépistage par CA 125 recommandé")))
C(Carte("tovr-physio", "306-04", "mecanismes", "Physiopathologie du cancer de l’ovaire", "multi", 3,
    "Physiopathologie des carcinomes séreux de haut grade ?",
    ["Origine tubaire fréquente"],
    ["Gène suppresseur", "Ovulation incessante"],
    "Origine",
    "Les carcinomes séreux de haut grade naissent souvent de lésions précancéreuses de l’épithélium tubaire (STIC, carcinome tubaire intra-épithélial séreux) qui essaiment sur l’ovaire et le péritoine ; mutation TP53 quasi constante, déficit de recombinaison homologue (BRCA). Théorie de l’ovulation incessante : chaque ovulation lèse l’épithélium, d’où la protection par la grossesse et la contraception. Extension surtout péritonéale (carcinose), puis lymphatique.",
    INCA, saisie=multiple("+Origine dans la trompe fréquente", "+Mutation TP53 quasi constante", "+Extension péritonéale", "Origine virale HPV", "Extension surtout hématogène")))
C(Carte("tovr-salpingectomie", "306-04", "prises-en-charge", "Salpingectomie opportuniste", "truefalse", 3,
    "Vrai ou faux sur la salpingectomie opportuniste ?",
    ["Réduit le risque de cancer ovarien"],
    ["Origine tubaire", "Prévention"],
    "Trompe",
    "L’origine tubaire d’une grande partie des carcinomes séreux de haut grade justifie la salpingectomie bilatérale opportuniste lors d’une chirurgie pelvienne (hystérectomie, stérilisation tubaire) plutôt que la simple ligature, avec conservation des ovaires chez la femme non ménopausée.",
    CNGOF, saisie=vrai_faux("V Elle réduit le risque de cancer ovarien | Elle augmente le risque de cancer ovarien", "V Elle se discute lors d’une hystérectomie | Elle est interdite lors d’une hystérectomie", "F Elle impose une ovariectomie associée | Elle conserve les ovaires", "F La ligature tubaire est préférable | Elle est préférable à la ligature tubaire")))
C(Carte("tovr-fdr", "306-05", "etiologies", "Facteurs de risque du cancer de l’ovaire", "sort", 2,
    "Classez chaque facteur : risque ou protection vis-à-vis du cancer ovarien ?",
    ["Risque : mutation BRCA1"],
    ["Contraception œstroprogestative", "Nulliparité"],
    "Ovulation incessante",
    "Facteurs de risque : âge, mutation BRCA1 (risque cumulé ≈ 40 %) ou BRCA2 (≈ 15-20 %), syndrome de Lynch, antécédents familiaux, nulliparité, infertilité, endométriose (carcinomes endométrioïdes et à cellules claires), obésité, puberté précoce et ménopause tardive. Facteurs protecteurs : contraception œstroprogestative (réduction durable ≈ 50 % après 5 ans), multiparité, allaitement, ligature ou salpingectomie. Chez BRCA : annexectomie bilatérale prophylactique vers 40 ans (BRCA1) ou 45 ans (BRCA2).",
    INCA, saisie=tri("Risque", "Protection", a=["Mutation BRCA1", "Syndrome de Lynch", "Nulliparité", "Endométriose"], b=["Pilule œstroprogestative", "Multiparité", "Allaitement"])))
C(Carte("tovr-brca", "306-05", "prises-en-charge", "Prévention chez les porteuses BRCA", "single", 3,
    "Porteuse BRCA1 : prévention du cancer ovarien recommandée ?",
    ["Annexectomie bilatérale vers 40 ans"],
    ["Pas de dépistage efficace", "Après projet parental"],
    "Chirurgie prophylactique",
    "Aucun dépistage du cancer de l’ovaire (échographie, CA 125) n’a montré d’efficacité, même chez les porteuses de mutation. Recommandation : annexectomie bilatérale prophylactique à partir de 40 ans chez BRCA1 et de 45 ans chez BRCA2, une fois le projet parental accompli ; elle réduit aussi le risque de cancer du sein avant la ménopause. Une contraception œstroprogestative est possible en attendant.",
    INCA, saisie=unique("+Annexectomie bilatérale vers 40 ans", "Échographie pelvienne annuelle", "CA 125 tous les 6 mois", "Hystérectomie totale à 30 ans")))
C(Carte("tovr-coelio", "306-06", "prises-en-charge", "Indications de la cœlioscopie", "multi", 3,
    "Indications de la cœlioscopie devant une tumeur ovarienne ?",
    ["Kyste organique persistant"],
    ["Urgence", "Diagnostic et exérèse"],
    "Kystectomie",
    "Cœlioscopie : voie de référence de l’exérèse d’un kyste présumé bénin persistant ou symptomatique (kystectomie conservatrice chez la femme jeune, annexectomie après la ménopause), en urgence en cas de complication (torsion d’annexe, rupture, hémorragie). Devant une suspicion de cancer : cœlioscopie première pour biopsies, stadification et évaluation de la résécabilité de la carcinose (score de Fagotti). Le kyste fonctionnel non compliqué ne s’opère pas. Extraction protégée (sac) pour éviter toute rupture intrapéritonéale.",
    CNGOF, saisie=multiple("+Kyste organique persistant", "+Suspicion de torsion d’annexe", "+Évaluation d’une carcinose", "Kyste fonctionnel de 3 cm", "Dépistage chez la femme BRCA")))
C(Carte("tovr-torsion", "306-06", "complications", "Torsion d’annexe", "single", 2,
    "Douleur pelvienne brutale et vomissements sur kyste ovarien : conduite ?",
    ["Cœlioscopie en urgence"],
    ["Torsion d’annexe", "Détorsion"],
    "Délai",
    "La torsion d’annexe (douleur pelvienne brutale, latéralisée, vomissements, masse à l’échographie, Doppler parfois normal) est une urgence chirurgicale : cœlioscopie en urgence pour détorsion et conservation de l’ovaire, même d’aspect nécrotique, chez la femme jeune, puis kystectomie. Le Doppler normal n’élimine pas le diagnostic.",
    CNGOF, saisie=unique("+Cœlioscopie en urgence", "Antalgiques et contrôle à 3 mois", "IRM pelvienne programmée", "Ponction du kyste")))
C(Carte("tovr-imagerie", "306-07", "imagerie", "Imagerie d’une masse ovarienne", "order", 2,
    "Ordonnez l’imagerie devant une masse ovarienne.",
    ["Échographie pelvienne endovaginale"],
    ["IRM", "Scanner TAP"],
    "Caractériser puis étendre",
    "Première intention : échographie pelvienne sus-pubienne et endovaginale (règles simples IOTA, score O-RADS). Masse indéterminée : IRM pelvienne (classification O-RADS IRM). Suspicion de malignité : scanner thoraco-abdomino-pelvien pour le bilan d’extension (carcinose, adénopathies, épanchements). Le TEP-scanner n’est pas un examen de première intention.",
    CNGOF, saisie=ordre("Échographie pelvienne endovaginale", "IRM pelvienne si indéterminée", "Scanner TAP si suspicion maligne")))
C(Carte("tovr-malin", "306-07", "imagerie", "Signes échographiques de malignité", "multi", 2,
    "Signes échographiques évocateurs de malignité ovarienne ?",
    ["Végétations endokystiques"],
    ["Épanchement", "Doppler"],
    "IOTA",
    "Signes en faveur de la malignité (règles IOTA) : tumeur solide irrégulière, végétations endokystiques (≥ 4), cloisons épaisses, multiloculaire solide de plus de 10 cm, vascularisation centrale abondante au Doppler, ascite, bilatéralité, nodules péritonéaux. En faveur de la bénignité : kyste uniloculaire anéchogène, cône d’ombre (tératome), absence de flux Doppler, taille < 7 cm.",
    CNGOF, saisie=multiple("+Végétations endokystiques", "+Ascite", "+Vascularisation centrale abondante", "Kyste uniloculaire anéchogène", "Cône d’ombre postérieur")))
C(Carte("tovr-anapath", "306-08", "methodologie", "Intérêt de l’anatomopathologie", "multi", 3,
    "Apports de l’anatomopathologie d’une tumeur ovarienne ?",
    ["Diagnostic de certitude"],
    ["Classification", "Agressivité"],
    "Seule preuve",
    "L’histologie (pièce opératoire ou biopsies per-cœlioscopiques) apporte le diagnostic de certitude, le type (séreux de haut ou bas grade, mucineux, endométrioïde, cellules claires, germinal), le grade, et oriente la recherche de mutations BRCA tumorales et constitutionnelles (proposée à toute femme atteinte d’un carcinome épithélial non mucineux de haut grade), dont dépend l’indication des inhibiteurs de PARP. L’examen extemporané aide à décider de l’étendue du geste. La cytologie du liquide péritonéal participe à la stadification FIGO.",
    INCA, saisie=multiple("+Diagnostic de certitude", "+Type et grade histologiques", "+Indication de recherche BRCA", "Inutile si CA 125 élevé", "Remplacée par l’IRM")))
C(Carte("tovr-ca125", "306-09", "biologie", "Bon usage du CA 125", "multi", 3,
    "Bon usage du CA 125 dans les tumeurs ovariennes ?",
    ["Suivi sous traitement"],
    ["Non spécifique", "Pas de dépistage"],
    "Usage",
    "CA 125 : marqueur des carcinomes épithéliaux séreux, utile au bilan initial d’une masse suspecte (score ROMA, RMI), pour suivre la réponse au traitement et dépister la récidive. Non spécifique : élevé dans l’endométriose, les règles, la grossesse, les épanchements de toute cause (cirrhose, insuffisance cardiaque), les autres cancers. Il n’est pas un outil de dépistage. Chez la femme jeune avec masse solide : alphafœtoprotéine, hCG, LDH (tumeurs germinales), inhibine (granulosa), ACE et CA 19-9 (mucineux).",
    INCA, saisie=multiple("+Suivi de la réponse au traitement", "+Élevé aussi dans l’endométriose", "+Élevé dans les épanchements", "Dépistage en population générale", "Spécifique du cancer ovarien")))
C(Carte("tovr-germinaux", "306-09", "biologie", "Marqueurs des tumeurs germinales", "single", 3,
    "Masse ovarienne solide à 20 ans : marqueurs à doser ?",
    ["AFP, hCG et LDH"],
    ["Tumeur germinale", "Femme jeune"],
    "Germinales",
    "Chez la femme jeune avec une masse solide, penser aux tumeurs germinales malignes : alphafœtoprotéine (sac vitellin), β-hCG (choriocarcinome), LDH (dysgerminome) ; inhibine B et AMH pour les tumeurs de la granulosa. Ces tumeurs sont très chimiosensibles et permettent souvent une chirurgie conservatrice de la fertilité.",
    INCA, saisie=unique("+AFP, hCG et LDH", "CA 15-3", "PSA", "Chromogranine A")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "tovr-physio": "edn-306-04-v58",
    "tovr-types": "lot-306-01",
    "tovr-histo": "lot-306-02",
    "tovr-epidemio": "lot-306-03",
    "tovr-fdr": "lot-306-05",
    "tovr-coelio": "lot-306-06",
    "tovr-imagerie": "lot-306-07",
    "tovr-anapath": "lot-306-08",
    "tovr-ca125": "lot-306-09"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 18) ---
C(Carte("tovr-o-pro1", "306-05", "etiologies", "Cancer de l’ovaire : prévention chez BRCA", "truefalse", 4,
    "Femme porteuse BRCA1 : vrai ou faux ?",
    ["Évaluer"],
    ["Annexectomie", "Projet parental"],
    "Prévention",
    "Aucun dépistage du cancer de l’ovaire n’est efficace, même chez les porteuses de mutation : annexectomie bilatérale prophylactique une fois le projet parental accompli (vers 40 ans pour BRCA1, 45 ans pour BRCA2). Une contraception œstroprogestative est possible en attendant : elle réduit durablement le risque (≈ 50 % après 5 ans).",
    CNGOF, saisie=vrai_faux("V Annexectomie après le projet parental | Annexectomie dès la puberté", "V Contraception œstroprogestative possible | Contraception œstroprogestative interdite", "V Échographie inefficace pour dépister | Échographie annuelle efficace")))
C(Carte("tovr-o-pro2", "306-05", "seuils", "Pilule et cancer de l’ovaire", "unique", 3,
    "Pilule œstroprogestative 5 ans : effet sur le risque de cancer de l’ovaire ?",
    ["Baisse d’environ 50 %"],
    ["Protection", "Ovulation"],
    "Protection",
    "La contraception œstroprogestative réduit durablement le risque de cancer de l’ovaire (≈ 50 % après 5 ans d’utilisation) ; multiparité et allaitement sont aussi protecteurs.",
    INCA, saisie=unique("+Baisse d’environ 50 %", "Hausse d’environ 50 %", "Effet neutre", "Doublement du risque")))
C(Carte("tovr-o-typ1", "306-01", "maladies", "Tumeurs de l’ovaire : types", "match", 4,
    "Tumeur ovarienne et catégorie : appariez.",
    ["Appariement"],
    ["Histologie", "Origine"],
    "Types",
    "Kystes fonctionnels (folliculaire, corps jaune) ; tumeurs épithéliales (bénignes, borderline, malignes dont séreux de haut grade le plus fréquent) ; tumeurs germinales (tératome mature) ; tumeurs des cordons sexuels (granulosa) ; métastases (Krukenberg d’origine digestive).",
    CNGOF, saisie=appariement(("Corps jaune", "Kyste fonctionnel"), ("Séreux de haut grade", "Épithéliale maligne"), ("Tératome mature", "Germinale bénigne"), ("Krukenberg", "Métastase digestive"))))
C(Carte("tovr-o-typ2", "306-01", "medicaments", "Kyste fonctionnel et pilule", "unique", 4,
    "Kyste fonctionnel ovarien : effet d’une pilule œstroprogestative ?",
    ["Pas de régression du kyste"],
    ["Contrôle", "Échographie"],
    "Piège",
    "La pilule œstroprogestative ne fait pas régresser un kyste fonctionnel existant ; il disparaît spontanément en 2-3 cycles : échographie de contrôle à distance.",
    CNGOF, saisie=unique("+Pas de régression du kyste", "Régression en 8 jours", "Croissance du kyste", "Rupture favorisée")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("tovr-a-ana1", "306-08", "biologie", "BRCA et cancer de l’ovaire", "truefalse", 3,
    "Anatomopathologie du cancer de l’ovaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Génétique", "Histologie"],
    "Intérêt",
    "Consultation d’oncogénétique proposée à toute femme atteinte d’un carcinome épithélial non mucineux de haut grade ; l’histologie oriente la recherche de mutations BRCA tumorales, dont dépend l’indication des inhibiteurs de PARP ; l’extemporané aide à décider de l’étendue du geste ; la cytologie péritonéale participe à la stadification FIGO.",
    INCA, saisie=vrai_faux("V BRCA conditionne les inhibiteurs de PARP | BRCA conditionne l’hormonothérapie", "V Extemporané : étendue du geste | Extemporané : choix de la chimiothérapie", "V Cytologie péritonéale utile au stade FIGO | Cytologie urinaire utile au stade FIGO")))
C(Carte("tovr-a-ana2", "306-08", "biologie", "Oncogénétique ovarienne", "unique", 4,
    "Cancer de l’ovaire : quand proposer l’oncogénétique ?",
    ["Épithélial non mucineux de haut grade"],
    ["Hérédité", "BRCA"],
    "Indication",
    "La consultation d’oncogénétique est proposée à toute femme atteinte d’un carcinome épithélial non mucineux de haut grade, quel que soit l’âge.",
    INCA, saisie=unique("+Épithélial non mucineux de haut grade", "Tumeur borderline", "Tumeur germinale", "Mucineux de bas grade après 70 ans")))
C(Carte("tovr-a-mar1", "306-09", "biologie", "Marqueurs des tumeurs de l’ovaire", "match", 3,
    "Marqueur et tumeur ovarienne : appariez.",
    ["Appariement"],
    ["Sérum", "Ovaire"],
    "Marqueurs",
    "CA 125 : carcinomes épithéliaux séreux, utile au bilan initial d’une masse suspecte et au suivi. Chez la femme jeune avec masse solide : penser aux tumeurs germinales (alpha-fœtoprotéine, hCG, LDH), très chimiosensibles, permettant souvent une chirurgie conservatrice.",
    CNGOF, saisie=appariement(("CA 125", "Carcinome séreux"), ("Alpha-fœtoprotéine", "Tumeur du sac vitellin"), ("hCG", "Choriocarcinome"))))
C(Carte("tovr-a-mar2", "306-09", "maladies", "Masse ovarienne solide de la jeune femme", "unique", 3,
    "Jeune femme, masse ovarienne solide : diagnostic à évoquer ?",
    ["Tumeur germinale maligne"],
    ["Âge", "Marqueurs"],
    "Orientation",
    "Chez la femme jeune avec masse solide, penser aux tumeurs germinales malignes (AFP, hCG, LDH) : très chimiosensibles, elles permettent souvent une chirurgie conservatrice de la fertilité.",
    CNGOF, saisie=unique("+Tumeur germinale maligne", "Carcinome séreux de haut grade", "Endométriome", "Kyste fonctionnel")))
C(Carte("tovr-a-coe1", "306-06", "prises-en-charge", "Cœlioscopie et kyste ovarien", "truefalse", 3,
    "Kyste ovarien et cœlioscopie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Annexe", "Chirurgie"],
    "Indications",
    "Cœlioscopie : voie de référence de l’exérèse d’un kyste présumé bénin persistant (kystectomie conservatrice chez la femme jeune, annexectomie après la ménopause) ; urgence si torsion suspectée (un Doppler normal ne l’élimine pas) ; biopsies si carcinose. Le kyste fonctionnel non compliqué ne s’opère pas.",
    CNGOF, saisie=vrai_faux("V Kyste fonctionnel simple : surveillance | Kyste fonctionnel simple : cœlioscopie", "V Doppler normal n’écarte pas une torsion | Doppler normal écarte une torsion", "V Femme jeune : kystectomie conservatrice | Femme jeune : annexectomie d’emblée")))
C(Carte("tovr-a-ima1", "306-07", "imagerie", "Imagerie d’une masse ovarienne", "order", 3,
    "Masse annexielle : séquence d’imagerie ?",
    ["Échographie pelvienne", "IRM pelvienne", "Scanner thoraco-abdomino-pelvien"],
    ["Annexe", "Caractérisation"],
    "Séquence",
    "Échographie pelvienne (règles simples IOTA) en première intention, IRM (O-RADS) si masse indéterminée, scanner TAP pour le bilan d’extension si suspicion de malignité ; le TEP-scanner n’est pas de première intention.",
    CNGOF, saisie=ordre("Échographie pelvienne", "IRM pelvienne", "Scanner thoraco-abdomino-pelvien")))
C(Carte("tovr-a-ima2", "306-07", "imagerie", "Signes échographiques de malignité ovarienne", "multiple", 3,
    "Masse ovarienne : signes échographiques suspects ?",
    ["Tumeur solide irrégulière", "Multiloculaire solide > 10 cm", "Ascite"],
    ["IOTA", "Ovaire"],
    "Règles simples",
    "Signes M des règles simples IOTA : tumeur solide irrégulière, ascite, au moins 4 végétations, tumeur multiloculaire solide de plus de 10 cm, vascularisation très importante.",
    CNGOF, saisie=multiple("+Tumeur solide irrégulière", "+Multiloculaire solide > 10 cm", "+Ascite", "Kyste uniloculaire anéchogène", "Cône d’ombre postérieur")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("tovr-c-his1", "306-02", "biologie", "Tumeurs de l’ovaire", "match", 3,
    "Tumeur ovarienne et particularité : appariez.",
    ["Appariement"],
    ["Ovaire", "Histologie"],
    "Types",
    "Kyste dermoïde (tératome mature) : le plus fréquent avant 30 ans. Tumeur de la granulosa : sécrète des œstrogènes, hyperplasie endométriale. Fibrome ovarien : syndrome de Demons-Meigs (ascite, épanchement pleural). Tumeur du sac vitellin : alphafœtoprotéine.",
    CNGOF, saisie=appariement(("Kyste dermoïde", "Fréquent avant 30 ans"), ("Tumeur de la granulosa", "Sécrétion d’œstrogènes"), ("Fibrome ovarien", "Syndrome de Demons-Meigs"), ("Tumeur du sac vitellin", "Alphafœtoprotéine"))))
C(Carte("tovr-c-epi1", "306-03", "sante-publique", "Cancer de l’ovaire en chiffres", "truefalse", 3,
    "Cancer de l’ovaire en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pronostic", "Incidence"],
    "Épidémiologie",
    "Environ 5 000 à 5 500 nouveaux cas et 3 500 décès par an ; âge médian au diagnostic ≈ 65 ans ; survie à 5 ans ≈ 40-45 % tous stades confondus ; aucun dépistage organisé recommandé ; les tumeurs bénignes sont bien plus fréquentes.",
    INCA, saisie=vrai_faux("V Pas de dépistage organisé | Dépistage organisé par CA 125", "V Survie à 5 ans ≈ 40-45 % | Survie à 5 ans ≈ 95 %", "V Âge médian ≈ 65 ans | Âge médian ≈ 25 ans")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("tovr-ov1-ca125", "306-09", "biologie", "Masse ovarienne : marqueur", "unique", 3,
    "Masse ovarienne suspecte chez une femme ménopausée : marqueur sérique de référence ?",
    ["CA-125"],
    ["Score ROMA", "Épithélial"],
    "Marqueur",
    "Tumeur de l’ovaire : le CA-125 est le marqueur des cancers épithéliaux (séreux), utile pour l’orientation chez la femme ménopausée (score ROMA avec HE4) et pour le suivi ; il n’est pas spécifique (endométriose, grossesse, ascite, cirrhose) ; ACE et CA 19-9 pour les tumeurs mucineuses ; alpha-fœtoprotéine et hCG pour les tumeurs germinales de la femme jeune.",
    CNGOF, saisie=unique("+CA-125", "ACE", "CA 19-9", "Alpha-fœtoprotéine")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-306-01", "306-05", "sante-publique", "Cancer de l’ovaire", "unique", 7,
    "Cancer de l’ovaire : quel passé obstétrical en protège ?",
    ["Plusieurs grossesses"],
    ["Moins d’ovulations", "Allaitement aussi"],
    "Santé publique",
    "Nulliparité : risque accru.",
    ("INCa · Cancer de l’ovaire ; CNGOF-FRANCOGYN · Tumeurs de l’ovaire présumées bénignes (2013) et cancers de l’ovaire (2019)", "https://www.e-cancer.fr"), saisie=unique("+Plusieurs grossesses", "Aucune", "Une fausse couche", "Grossesse après 45 ans seule")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-306-02", "306-01", "biologie", "Tumeurs de l’ovaire", "unique", 7,
    "Adolescente, masse ovarienne solide, alpha-fœtoprotéine élevée : quelle tumeur ?",
    ["Tumeur du sac vitellin"],
    ["Germinale maligne", "Chimiosensible"],
    "Biologie",
    "Dysgerminome : LDH, hCG.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 306 Tumeurs de l’ovaire", "https://www.cngof.fr"), saisie=unique("+Tumeur du sac vitellin", "Cystadénome", "Tumeur de la granulosa", "Fibrome")))
C(Carte("v70-306-03", "306-04", "sante-publique", "Cancer de l’ovaire", "unique", 7,
    "Quel geste gynécologique courant réduit le risque de cancer séreux ?",
    ["Salpingectomie"],
    ["Origine tubaire", "Opportuniste lors d’une hystérectomie"],
    "Santé publique",
    "Pilule : protectrice aussi.",
    ("INCa · Cancer de l’ovaire ; CNGOF-FRANCOGYN · Tumeurs de l’ovaire présumées bénignes (2013) et cancers de l’ovaire (2019)", "https://www.e-cancer.fr"), saisie=unique("+Salpingectomie", "Pose d’un DIU", "Ligature des veines", "Myomectomie")))
C(Carte("v71-306-01", "306-07", "scores", "Classification O-RADS", "unique", 8,
    "Masse annexielle classée O-RADS 5 à l’IRM : quelle signification ?",
    ["Malignité très probable"],
    ["Valeur prédictive environ 90 %", "Centre expert"],
    "Score",
    "O-RADS IRM : 1 ovaire normal, 2 bénin, 3 risque faible, 4 intermédiaire, 5 élevé (environ 90 % de malignité).",
    ("O-RADS MRI, 2020", "https://doi.org/10.1001/jamanetworkopen.2019.19896"), saisie=unique("+Malignité très probable", "Kyste fonctionnel banal", "Lésion bénigne certaine", "Examen incomplet")))
C(Carte("v71-306-02", "306-09", "biologie", "HE4", "unique", 7,
    "Cancer de l’ovaire : quel marqueur complète le CA 125 dans le score ROMA ?",
    ["HE4"],
    ["Moins élevé dans l’endométriose", "Statut ménopausique"],
    "Marqueur",
    "Le score ROMA associe HE4, CA 125 et le statut ménopausique. HE4 est moins souvent élevé dans l’endométriose.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 306 Tumeurs de l’ovaire", "https://www.cngof.fr"), saisie=unique("+HE4", "CA 15-3", "SCC", "PSA")))
C(Carte("v71-306-03", "306-04", "medicaments", "Cancer de l’ovaire : entretien", "unique", 7,
    "Cancer ovarien avancé avec mutation BRCA : quelle classe en traitement d’entretien ?",
    ["Inhibiteur de PARP"],
    ["Réparation de l’ADN", "Olaparib"],
    "Classe",
    "Olaparib ou niraparib après réponse à la chimiothérapie par platine : ils exploitent le défaut de réparation de l’ADN.",
    ("INCa · Cancer de l’ovaire ; CNGOF-FRANCOGYN · Tumeurs de l’ovaire présumées bénignes (2013) et cancers de l’ovaire (2019)", "https://www.e-cancer.fr"), saisie=unique("+Inhibiteur de PARP", "Inhibiteur de l’aromatase", "Anticorps anti-HER2", "Anticorps anti-CD20")))
C(Carte("v71-306-04", "306-06", "prises-en-charge", "Stadification ovarienne", "unique", 8,
    "Cancer de l’ovaire avancé : quel objectif de la chirurgie première ?",
    ["Aucun résidu macroscopique"],
    ["Laparotomie", "Survie"],
    "Objectif",
    "L’absence de résidu tumoral visible est le premier facteur pronostique accessible au traitement. Si ce n’est pas possible d’emblée, chimiothérapie puis chirurgie.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 306 Tumeurs de l’ovaire", "https://www.cngof.fr"), saisie=unique("+Aucun résidu macroscopique", "Retirer un seul ovaire", "Drainer l’ascite", "Dériver le côlon")))
C(Carte("v71-306-05", "306-02", "maladies", "Tumeur de Krukenberg", "unique", 7,
    "Tumeur de Krukenberg : de quel organe vient-elle le plus souvent ?",
    ["Estomac"],
    ["Métastases ovariennes", "Cellules en bague à chaton"],
    "Origine",
    "Métastases ovariennes, souvent bilatérales, d’un adénocarcinome à cellules en bague à chaton, gastrique surtout.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 306 Tumeurs de l’ovaire", "https://www.cngof.fr"), saisie=unique("+Estomac", "Thyroïde", "Rein", "Poumon")))
C(Carte("v71-306-06", "306-06", "prises-en-charge", "Torsion d’annexe", "unique", 4,
    "Kyste ovarien tordu : quel geste sauve l’ovaire ?",
    ["Cœlioscopie en urgence"],
    ["Détorsion", "Avant six heures"],
    "Geste",
    "On détord même si l’ovaire est noir : il récupère souvent.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 306 Tumeurs de l’ovaire", "https://www.cngof.fr"), saisie=unique("+Cœlioscopie en urgence", "Ponction sous échographie", "Contraception orale", "Antibiotiques")))
C(Carte("v71-306-07", "306-06", "prises-en-charge", "But de la chirurgie", "unique", 6,
    "Chirurgie d’un cancer ovarien avancé : que doit-il rester à la fin ?",
    ["Aucun résidu macroscopique"],
    ["Facteur pronostique majeur", "Centre expert"],
    "Objectif",
    "Si ce but est hors d’atteinte, on commence par la chimiothérapie.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 306 Tumeurs de l’ovaire", "https://www.cngof.fr"), saisie=unique("+Aucun résidu macroscopique", "Un résidu de moins de 5 cm", "Le grand épiploon", "Un ovaire")))
C(Carte("v71-306-08", "306-05", "prises-en-charge", "Une chirurgie avant la maladie", "unique", 2,
    "Mutation BRCA1, projet parental accompli : quelle chirurgie de réduction de risque pelvienne ?",
    ["Annexectomie bilatérale vers 40 ans"],
    ["Échographie de dépistage inefficace", "Ménopause induite"],
    "Chirurgie",
    "Aucun dépistage ovarien n’a prouvé son efficacité.",
    ("INCa · Cancer de l’ovaire ; CNGOF-FRANCOGYN · Tumeurs de l’ovaire présumées bénignes (2013) et cancers de l’ovaire (2019)", "https://www.e-cancer.fr"), saisie=unique("+Annexectomie bilatérale vers 40 ans", "Hystérectomie seule dès 25 ans", "Ligature des trompes à 30 ans", "Conisation annuelle")))
C(Carte("v71-306-09", "306-05", "sante-publique", "L’ovaire au repos", "unique", 2,
    "Cinq ans sans ovuler grâce à la contraception : quel effet sur le cancer ovarien ?",
    ["Baisse d’environ 50 %"],
    ["Effet prolongé après l’arrêt", "Moins d’ovulations"],
    "Effet",
    "La protection persiste des années après l’arrêt.",
    ("INCa · Cancer de l’ovaire ; CNGOF-FRANCOGYN · Tumeurs de l’ovaire présumées bénignes (2013) et cancers de l’ovaire (2019)", "https://www.e-cancer.fr"), saisie=unique("+Baisse d’environ 50 %", "Hausse d’environ 50 %", "Aucun effet", "Hausse d’environ 10 %")))
C(Carte("v71-306-10", "306-05", "sante-publique", "Neuf mois sans ovulation, puis encore", "unique", 2,
    "Facteurs protecteurs du cancer de l’ovaire : lequel tient à l’histoire obstétricale ?",
    ["Plusieurs grossesses"],
    ["Ovulations moins nombreuses", "Allaitement aussi"],
    "Facteur",
    "Moins d’ovulations, moins de réparations épithéliales.",
    ("INCa · Cancer de l’ovaire ; CNGOF-FRANCOGYN · Tumeurs de l’ovaire présumées bénignes (2013) et cancers de l’ovaire (2019)", "https://www.e-cancer.fr"), saisie=unique("+Plusieurs grossesses", "Infertilité primaire", "Puberté précoce", "Ménopause tardive")))
