'use strict';

// Cours et mini-jeux proposés d’après les erreurs (Thomas, 2026-12-28) : sur l’écran de
// départ, sur la pause, et une ligne dans la correction. Chaque erreur est reliée à ce
// qui l’explique ; le tirage est proportionnel aux erreurs, donc le premier n’est pas
// toujours le même. Une erreur perd la moitié de son poids en 7 jours et s’oublie au bout
// de 28. La mauvaise réponse choisie compte pour moitié : répondre « cytolyse » à une
// question d’hématologie veut dire que le foie n’est pas clair.
//
// Textes comparés sans accents ni ponctuation (labelKey). Pour un cours :
//   items, idea : l’item, puis l’énoncé et la bonne réponse, disent que l’idée est en jeu ;
//   except : même vocabulaire, autre idée ;
//   wrong : mauvaises réponses qui trahissent l’idée mal comprise.
// Pour un mini-jeu : drugs reconnaît le médicament, dans une question qui en demande un.
// Nouveau cours : ajouter une entrée ici, puis relire un échantillon des questions reliées
// (/mnt/project-files/aide-et-cours/controles/liens.cjs).
const courses = [
  {
    key: 'cours-robinet',
    name: 'Le robinet du rein',
    page: 'cours/robinet-du-rein.html',
    theme: 'nephro',
    items: ['71', '90', '224', '231', '234', '237', '244', '245', '251', '257', '258', '264', '267', '269', '274', '279', '280', '330', '348', '354'],
    idea: /renine|aldosteron|natriurese|kaliurese|pre ?renal|(insuffisance renale|\bira) (aigue )?fonctionnelle|alcalose (metabolique|hypo)|perte de sel|fraction d excretion|(surrenal|addison|corticotrope|\bacth\b).*(natremi|kaliemi|ionogramme|deshydrat|\bsel\b|hypotension|fludrocortisone|choc)|(\biec\b|\bara ?2\b|sartan|\w+pril\b|diuretique|furosemide|thiazid|spironolactone|vomi|laxatif|pylore|reglisse|\bhta\b|hypertension|boulimi|purges?\b).*(kaliemi|trouble ionique|ionogramme|\bk \d|\bcreatinine\b)|kaliemi.*(\biec\b|\bara ?2\b|\w+pril\b|diuretique|thiazid|spironolactone|vomi|reglisse|\bhta\b|hypertension|surrenal)/,
    except: /epuration|dialyser|rhabdomyolyse|salbutamol|bronchodilat|lyse\b|digital|torsade|hypercalcemi|hospitalis|\bimc\b|acidose tubulaire|hepatorenal|preeclampsie|pre eclampsie|lithium/,
    wrong: /aldosteron|renine|insuffisance surrenal|addison|alcalose metabolique|hypokaliemi|hyperkaliemi|insuffisance renale fonctionnelle/,
  },
  {
    key: 'cours-foie',
    name: 'Le foie et la bile',
    page: 'cours/foie-et-bile.html',
    theme: 'gastro',
    items: ['24', '116', '167', '213', '214', '215', '216', '251', '277', '278', '279', '304', '330', '337', '344', '358'],
    idea: /bilirubin|ictere|cholestas|cytolyse|haptoglobine|gilbert|\b(asat|alat|ggt)\b|transaminas|phosphatases alcalines|voies? biliaires?|angiocholite|cholangite|insuffisance hepatocell|malabsorption.*vitamine k|selles decolorees|urines foncees|facteur v\b|\btp\b|taux de prothrombine|paracetamol|hepatite (aigue|fulminante|grave)|anti ?mitochondri/,
    except: /nouveau ne|neonat|nourrisson|bebe|phototherapie|semaines de vie|maternite|methotrexate|sulfate de magnesium|serolog|vaccin|\baghbs\b|ag hbs|palier|antalgi|douleur (aigue|chronique|moderee)|\bfievre\b.*paracetamol|statine|colique hepatique|tumeur de l ampoule|cephalhematome/,
    wrong: /cholestas|cytolyse|hemolyse|gilbert|bilirubin|insuffisance hepato|hepatite (aigue|medicament|alcool|fulminante)|angiocholite|cholangite/,
  },
  {
    key: 'cours-filtre',
    name: 'Le filtre du rein',
    page: 'cours/filtre-du-rein.html',
    theme: 'nephro',
    items: ['24', '155', '190', '191', '194', '224', '247', '257', '258', '259', '260', '261', '262', '263', '264', '310', '314', '320', '330', '334', '341', '347', '348'],
    idea: /proteinuri|albuminuri|hematuri|leucocyturi|nephrotique|nephritique|glomerul|tubulaire|nephrite interstit|tubulo ?interstit|necrose tub|fraction d excretion|natriurese|cavites pyelo|pyelocalic|anurie|insuffisance renale (aigue|fonctionnelle|organique)|\bira\b|cylindre|hypoalbuminemi|creatinine.*(fonctionnel|obstacle|globe|prostat|interstitiel|gastro enterite|deshydrat)|globe.*(obstacle|polyurie|sonde|creatinine)|levee d obstacle|obstacle (ureteral|urinaire)|tumeurs? de (la )?vessie|cancer de (la )?vessie|urine rouge|reins dilates/,
    except: /pyelonephrite|sonde (a |3 )|bcg|cystectomie|tnm|resection|lavage|proportion|frequence|formules d estimation|respiration|apres une ira|alport|dexamethasone|histologique|full house|glitazone|debit de filtration glomerulaire (estime|normal)|physiologique|dialyser|hypercalcemi|contraception|colique nephretique|tolvaptan|biopsie|kaliemie/,
    wrong: /nephrotique|nephritique|glomerul|nephrite|necrose tubulaire|insuffisance renale (aigue|obstructive|organique)|proteinuri|hematuri/,
  },
  {
    key: 'cours-courant',
    name: 'Le courant du cœur',
    page: 'cours/courant-du-coeur.html',
    theme: 'cardio',
    items: ['231', '232', '236', '237', '267', '330', '342', '354'],
    idea: /\bqrs\b|\bbav\b|bloc (auriculo ?ventriculaire|atrio ?ventriculaire|de branche|alternant|du (premier|deuxieme|troisieme) degre)|\bondes? [fp]\b|\brr\b|espace pr\b|\bpr (long|court|fixe|qui)|dents de scie|flutter|wenckebach|mobitz|dissociation|echappement|wolff|\bwpw\b|pre ?excit|kent|voie accessoire|faisceau accessoire|bouveret|jonctionnelle|reentree|manoeuvres? vagal|stimulation vagale|\badenosine|tachycardie (ventriculaire|sinusale|reguliere|irreguliere|a qrs)|complexes de capture|extrasystole|bigeminisme|bradycardie.*(stimula|gravite|atropine|isoprenaline|hyperkaliemi)|(fibrillation|\bfa\b).*(aspect|\becg\b|electrocardio|\brr\b|lent|reguli|bav|qrs)|(kaliemi|potassium).*(\becg\b|electrocardio|\bonde|\bqrs\b)|(\becg\b|electrocardio).*(kaliemi|potassium)|pauses sinusales|bradycardie tachycardie|bradycardie sinusale|maladie rythmique|irregulierement irregulier|\bbb[gd]\b/,
    except: /pericard|infarctus|\bidm\b|sus ?decal|hypertrophi|brugada|torsade|qt (long|corrige)|allongement du qt|fibrillation ventriculaire|holter|implantable|anticoagul|cha2ds2|ablation|multifocale|hemibloc|\bax(e|iale)\b|ischemi|occlusion|syncopes? (rare|inexpli|recidiv)|lyme|steinert|causes? de tachycardie sinusale|calcemi|post operatoire|grossesse|prothese|valvul|bilan de premiere|perfusion|formes? de (fa\b|fibrillation)|(modes?|types?) de stimulation|activite physique|obese|prelevement|garrot|chlorure de potassium|per os|montre connectee|fortuite|infiltrative|cafeine|examens? de premiere intention devant des palpitations|traitements imposant|revelation|avis (urgent|cardiolog)|deficit de pouls/,
    wrong: /flutter|fibrillation (atriale|auriculaire)|bouveret|tachycardie (jonctionnelle|ventriculaire|sinusale|atriale)|wolff|extrasystole|\bbav\b|bloc (de branche|auriculo ?ventriculaire|atrio ?ventriculaire|sino)|mobitz|wenckebach/,
  },
  {
    key: 'cours-fabrique',
    name: 'La fabrique du sang',
    page: 'cours/fabrique-du-sang.html',
    theme: 'hemato',
    items: ['192', '212', '213', '214', '219', '264', '275', '278', '303', '316', '355'],
    idea: /reticulocyt|regenerative|microcyt|macrocyt|normocyt|\bvgm\b|ferritin|martial|ferriprive|transferrine|hepcidine|haptoglobine|coombs|schizocyt|microangiopathi|\bptt\b|biermer|facteur intrinseque|\bb12\b|folates|folique|erythroblastopeni|parvovirus|thalassemi|electrophorese de l hemoglobine|anemie (hemolytique|inflammatoire|auto immune)|hemolyse|erythropoietine|\bepo\b|myelodysplasi|\bsmd\b|(anemie|hemoglobine).*(hemorragi|hemodilution|insuffisance renale|\bdfg\b|\birc\b|\bmrc\b)|(hemorragi|insuffisance renale|\birc\b|\bmrc\b).*anemie/,
    except: /transfus|\bcgr\b|culot|hemochromatose|hepatosiderose|surcharge|saignee|nouveau ne|neonat|nourrisson|bebe|maternite|grossesse|enceinte|heure|premier jour|1er jour|conflit abo|methotrexate|vaccin|\bhellp\b|hypomethylant|azacitidine|\bipss|score|pronostic|chromosom|deletion|benzene|sideroblast|favoris|secondaire a|professionnel|hebdomadaire|premiere ligne|dysplasie medullaire|pylori|meckel|cancer|papille|ampullome|cholestase|\bg6pd\b|feves|dysphagie|langue|levres|ongle|cheveu|\bpica\b|perleche|sommeil|jambes sans repos|gamma gt|agglutinine|ferroportine|par injection|insuffisance cardiaque|\bic\b|lait|enfant.*(expose|situations|risque|retentissement)|scolaire|monde|adamts|sjogren|\bmai\b|surveillance|rhesus|allergi|cible|classification/,
    wrong: /carence martiale|manque de fer|anemie|biermer|thalassemi|hemolyse|hemolytique|erythroblastopeni|microangiopathi|myelodysplasi|aplasie medullaire|carence en (b12|folates|vitamine b12)|reticulocyt|ferritin|haptoglobine|coombs/,
  },
  {
    key: 'cours-caillot',
    name: 'Le caillot',
    page: 'cours/caillot.html',
    theme: 'hemato',
    items: ['151', '192', '194', '212', '214', '215', '216', '226', '278', '315', '329', '330'],
    idea: /hemostase|thrombopeni|thrombotique thrombo|\bpt[it]\b|purpura|petechie|hemarthrose|hemophil|willebrand|\btca\b|\btp\b|temps (de quick|d occlusion)|hematome (tardif|profond)|facteurs? (de coagulation|v|vii|viii|ix|x|xi|xii)\b|(manque|deficit|carence|malabsorption).*vitamine k|\bcivd\b|coagulation intravasculaire|fibrinogene|d dimeres|virchow|anticoagulant (lupique|circulant)|antiphospholipid|\bsapl\b|\btih\b|chute immuno allergique|\bedta\b|citrat|amas (plaquett|de plaquett)|plaquettes? (basses|normales|effondrees|detruites|a \d|en chute)|plaquettes chutent|production des plaquettes|\bpfa\b|thrombopathi|leiden|moschcowitz|faussement basses|facteur tissulaire|reseau solide|proteine c\b/,
    except: /khellaf|score|immunoglobulines (iv|intra|polyval|quand)|prednisone|thrombopoietine|seuil|minim(um|ale?)|combien|sous quel|a partir de quel|en dessous de quel|au dessous|quel chiffre|a quel niveau de plaquettes|les maintenir|operation|operer|cholecystectomie|ponction (lombaire|programmee|du lcr)|neurochirurg|peridurale|voie centrale|catheter|warfarine|protamine|idarucizumab|complexe prothromb|clairance|dose (curative|preventive|de)|quelle dose|duree|jusqu a quand|age ?x|years|wells|\bperc\b|huit criteres|octogenaire|\b(70|80|85|86) ans|80 89|gestationnelle|pylori|myh9|wiskott|glanzmann|gpiib|ehlers|bulleuse|rugby|\bsport|brossage|avulsion|antalgique|intramusculaire|fond d oeil|retinien|ophtalmo|scorbut|vitamine c\b|tire bouchon|ceftriaxone|\bc3g\b|cephalospor|amoxicilline|antibiotique|meningite|raideur|conjonctives|stylo|contour|deshabill|vetements|\bsamu\b|hemoculture|prealable|ordonnez|contacts|dengue|virus|\bvih\b|virale|serolog|anticorps antinucleaires|cholesterol|livedo|enceinte|contracepti|pilule|oestroprog|hydroxychloroquine|catastrophique|anticardiolipine compte|rivaroxaban|\baod\b|avk (associe|et aspirine)|surrenale|recoloration|satellit|filtre cave|\bbas\b apres|sox|maddrey|encephalopath|fulminante|transfert|transplant|bateman|ocre|biligeni|vomissement|toux|fragilite|vitropression|lame de verre|mot du dossier|terme|quel nom|chevilles$|caissiere|debutent|ou (regarder|chercher)|topographie|localisation|grabataire|alite|prise de tension|gynecologique|menorragies mesure|hormonal|urines rouges|hematurie|meurt|mortalite|hemorragie (cerebrale|intracranienne)|adamts|caplacizumab|nanocorps|agitation|conserv|phenotype|post transfusionnel|\bhla\b|bacteri|leucemie|leucemique|hemogramme en urgence|indications d un hemogramme|imposant un hemogramme|nfs en urgence|transfuser en plus|produit associe|temperature|minirin|desmopressine|calcium|transmission|volume de citrate|dilution|nouveau ne|nourrisson|valve|prothese|metastas|(sur|de) cancer actif|massive|plasma frais/,
    wrong: /thrombopeni|hemophil|willebrand|\bcivd\b|coagulation intravasculaire|purpura (thromb|immuno|vasculaire|rhumato)|\btih\b|anticoagulant (lupique|circulant)|antiphospholipid|thrombopathi|vitamine k|hemostase (primaire|secondaire)|facteur (v|vii|viii|ix|xi)\b/,
  },
  {
    key: 'cours-nerfs',
    name: 'Les nerfs',
    page: 'cours/nerfs.html',
    theme: 'neuro',
    items: ['56', '91', '92', '93', '94', '95', '96', '97', '98', '101', '102', '309', '363'],
    idea: /reflexes?\b|babinski|achille|rotulien|tricipital|areflexi|\brot\b|niveau sensitif|queue de cheval|en selle|cone terminal|brown sequard|hemisection|(moitie|hemi) (de la )?moelle|hemi moelle|syndrome (alterne|centromedullaire|medullaire|cordonal|radiculaire|lesionnel)|centromedullaire|choc spinal|spinale anterieure|ischemie medullaire|infarctus medullaire|sclerose combinee|thermoalg|proprioceptive (reste|est)|sensibilite (est |reste )?(epargnee|intacte|persiste)|cavite au centre|moelle (cervicale|epiniere|dorsale|intacte|comprimee)|\bmoelle$|irm medullaire|rachis entier|compression medullaire|comprimant la moelle|tetrapleg|quadripar|quatre membres|parapleg|parapares|pied tombant|steppage|fibulaire|racines?\b|quelle racine|marcher sur (la pointe|les talons)|terminent? la moelle|moelle (spinale|au dessus)|au dessus de c4|irm cervicale|myelopathie|spinothalamique|sciatique (paralysante|bilaterale|jusqu)|morphiniques|myotome|dermatome|radiculopathie|polyneuropath|chaussettes|longueur dependante|nerf peripherique|fasciculation|\bsla\b|sclerose laterale|charcot|motoneurone|corne anterieure|guillain|miller fisher|polyradiculo|\bpidc\b|dissociation albumino|jonction neuromusculaire|myasthenie|fatigabilite|myasthenique|varie|lambert eaton|\bmuscle$|charles bell|ophtalmoplegie|noyau facial|diplegie faciale|osseux|\bfront\b|paralysie faciale|\bpfp?\b|double innervation|tonus|hemicorps|hemipleg|hemipares|origine centrale|\bcentrale$|deficit (moteur|central|distal|proximal)|tronc cerebral|protuberance|nerf median|canal carpien|thenar|auriculaire|ulnaire|latence distale/,
    except: /combien|proportion|pourcentage|probabilite|score|echelle|a partir de quand|quel seuil|(quel|dans quel) delai (operer|chirurg|de decompression|d atteinte)|semestre|idiopathique$|dexameth|immunoglobuline|plasmaphere|echanges plasm|riluzole|antispastique|baclofene|botuli|anticholinesteras|pyridostig|aminoside|transitoire|thym(ectomie|ome|us)|du mediastin|intub|ventilation|reanimation|thromboly|altepl|thrombectom|aspirine|antiagreg|antiplaquet|anticoagulant|heparine|\bhbpm|cholesterol|pression arter|195 105|perfusion|hypertensi|holter|echo(cardio|graphi)|foramen|dissection|carotid|lacun|hematome|hemorragi|saignement|nihss|rankin|regulat|\bsamu\b|heure (de|du) (debut|la derniere)|auto ?sond|sondage|residu|hypogastre|vesicosph|escarre|phlebite|dysreflexie|globe vesical|sonde coudee|erectile|sexuel|medico legal|adresser|quel (chirurgien|specialiste)|laminectomie|a jeun|infiltration epidurale|kinesi|reeduc|attelle|section du ligament|professionnel|57$|menopause|enceinte|endocrin|metabolique|hypothyro|tenosynovite|cause locale|patient type|tunnel|parkinson|glycorachie|nadir|campylobacter|declench|semaines precedentes|\basie\b|anti ?(rach|musk|corps)|\brach\b|glac(e|on)|stimulation repet|decrement|physiopatholog|house brackmann|schirmer|lacrym|\bgout\b|stapedien|hyperacousie|petreux|geniculee?\b|syncines|spasme|crocodile|souffleur|grossesse|\bhsv|valaciclovir|zona|vesicul|(irm|scanner) (du rocher|des rochers|du nerf)|\brocher\b|parotid|pretragien|melkersson|cholesteatome|otite|otorrhee|tympan|audition|fluorescein|recuperation (complete)?$|sequelle|pronosti|defavorable|primo infection|retro auriculaire|kerat|epilep|aura|migraine|sclerose en plaques|\bsep\b|\bnorb\b|vascularit|amylose|alcool|chimiotherap|meralgie|genou cote externe|pancoast|defile|duchenne|plexo|parsonage|spondylodisc|epidurite|abces|meningiome|tumeur|chirurgie puis radio|stabilis|instabil|myelite|schwannome|claudication|decharge electrique|lhermitte|kystes? arachno|bulbocaver|hypersignal|axiale t2|t2|liquidiens|myeloscanner|scanner (lombaire|rachidien)|irm (impossible|contre indiquee)|stimulateur|pacemaker|pileur|hierarchiser|scoliose|statine|pupill|iii intrinseque|diplopie binoculaire quel|pouteau|fourchette|gravite immediate|nodule|fonctionnel(le)? *(signes|somato|$)|hoover|incoherent|osteo articul|porphyrie|basilaire|putamen|territoire sylvien|territoire sylvien superficiel|quelle artere|cerebrale (moyenne|anterieure)|negligence|cardio ?embol|charcot marie|neuronopathie sensitive|romberg|macroglossie|buvard|susceptibilite|canal de guyon|griffe|duree maximale|tendon extenseur|(avec|de) aphasie|aphasie (et|chez|de)|corticotherapie risque|hypothyreo|proteinorachie du|seuil parle|souffrance medullaire|mydriase areflexique|syndrome de wallenberg|latence|conduction|denervation$|radio ulnaire|styloide|radiographies|\bphases\b|phase d extension|internucleaire|apoplexie|scanner thoracique|medicaments|medicamenteuse|\b2 ans\b|dose de|mg kg|6 mois|trajet du nerf|fruste|siffler|joues|orbiculaire|papier filtre|corneen|posture|attitude$|quel conseil|inhalation|glucose|vih ou lyme|grosses fibres|variations tensionnelles|\bstatique|mecanismes de la lombalgie|drapeaux rouges|foraminale|debord|centre avec|quel nerf cranien voisin|glycemi|hypoglycemi|dose de corticoide|pli nasogenien$|conque$|avertir|compter|eponyme|2 h du debut|douleurs neuropathiques|sujet agedoses reduites/,
    wrong: /queue de cheval|compression medullaire|moelle|polyneuropath|polyradiculo|guillain|myasthenie|sclerose laterale|\bsla\b|radiculopath|\bracine|jonction neuromusculaire|brown sequard|paralysie faciale (centrale|peripherique)|\bperipherique$|babinski|reflexes? (vifs?|abolis?|normaux)/,
  },
  {
    key: 'cours-hormones',
    name: 'Les hormones',
    page: 'cours/hormones.html',
    theme: 'endo',
    items: ['32', '35', '38', '42', '49', '53', '74', '124', '128', '151', '188', '192', '215', '218', '219', '223', '232', '241', '242', '243', '244', '245', '253', '292', '312', '322', '330', '332'],
    idea: /\btsh\b|\bt4l?\b|\bt3l?\b|t[34] libre|thyreotrope|hypothyroid|hyperthyroid|thyrotox|thyroidite|basedow|hashimoto|quervain|scintigraph|nodule (chaud|hyperfix)|adenome toxique|anti tpo|\btrak\b|anti recepteur|thyroglobuline|wolff|surcharge iodee|insuffisance surrenal|glandes? (peut saigner|est detruite|necrose)|cortisol|\bacth\b|corticotrope|addison|melanoderm|aldosterone|hyperplasie congenitale|17 (oh|hydroxy)|synacthene|hydrocortisone|fludrocortisone|peuvent freiner la surrenale|cushing|hypercorti|gonadotro|\bfsh\b|\blh\b|lhrh|gnrh|insuffisance ovarienne|ovaires epuises|prolactin|dopamin|tige|kallmann|anosmi|bulbes olfactifs|odorat|odeur|\bturner\b|klinefelter|mccune|hamartome|stimulation centrale|activation hypophysaire|synechie|progestatifs?\b.{0,25}(prouve|negatif|positif|test)|test aux progestatif|asherman|curetage|insuffisance (antehypophys|hypophys)|antehypophys|sheehan|montee (de lait|laiteuse)|marathon|sport intensif|restriction alimentaire|testosterone basse|corticotherapie (generale )?(prolongee|au long)|corticoides?.{0,60}(arret|sevrage)|(arret|sevrage).{0,60}corticoides?|corticoide inhale a (forte|haute)|freinage surrenal|surrenal(ienne|e|es)?$|surrenales detruites|insuffisant surrenal|crise surrenal|atteinte surrenale|hemorragie surrenal|hydroxylase|puberte precoce.{0,60}(central|peripher|origine|cause|mecanisme|kyste|bilan)|(retard pubertaire|impuber).{0,60}(bilan|origine|cause|cadre|examens|lh|hypogonad)|lesion hypothalamique|hypothalamus|amenorrhee.{0,40}hypothalam|insuffisance gonadotrope|hypogonadisme|visage bouffi|levothyrox|hormones thyroidiennes|deficit thyroidien|carence en oe?strogenes?|carence en strogenes|hypo ?o?e?strogenie|red s|secheresse vaginale|iode amiodarone|decroitre les doses|arret brutal d une corticotherapie|perte de sel|quelle glande|compression de la tige|puberte precoce non traitee|risque adulte|puberte precoce$|menopause precoce|rokitansky/,
    except: /insipide|polyur|desmopress|\badh\b|copeptine|acromegal|igf|hormone de croissance|gigantisme|champ visuel|hemianops|chiasma|sinus caverneux|prevalence|sex ratio|epidemiolog|combien de (femmes|filles)|filles pour un garcon|quelle frequence|\bscore\b|burch|crise (aigue )?thyrotoxique|decompensation thyroidienne|orbitopath|(limiter|aggrave).{0,40}exophtalm|oculopalpebral|\btabac\b|propranolol|propylthio|goitre.{0,60}compress|plongeant|endothoracique|scanner cervico|tirads|lymphome|cancer papillaire|phalange|pendred|manioc|stades 0|triade de cushing|hemochromat|hyperferritin|ferritine|wolff parkinson|transaminase|digoxin|\binr\b|premenstruel|menometrorrag|saignements uterins|densitometr|tassement vertebral|dysgenesie|talon|anti pd 1|mkrn3|gynecomastie|bouffees|apnees du sommeil|\bthm\b|ettt?\b|pointures|kyste ovarien|hydrosadenite|pic (hormonal|de lh)|volume (testiculaire|thyroid)|souffle a l auscultation|rapport cortisol|meningite|asthme|decharges electriques|\btnm\b|cancer du sein|stade t\b|rhinite|narine|\bfeno\b|il 4|proportion de femmes|purpura thrombopenique|decouvre une hta|prise de poids quelle classe|antialdosterone|calcium/,
    wrong: /hypothyroid|hyperthyroid|thyreotrope|basedow|hashimoto|thyroidite|adenome toxique|goitre multinodulaire|insuffisance (surrenal|corticotrope|ovarienne|gonadotrope|hypophysaire)|addison|cushing|hypercorticisme|prolactin|kallmann|\bturner|hypothalamique|synechie|\bacth\b|\btsh\b|\bfsh\b/,
  },
  {
    key: 'cours-choc',
    name: 'Le choc',
    page: 'cours/choc.html',
    theme: 'cardio',
    items: ['25', '35', '40', '93', '103', '114', '115', '131', '146', '147', '149', '151', '158', '164', '176', '177', '187', '203', '206', '213', '215', '225', '226', '230', '231', '232', '234', '235', '236', '237', '264', '267', '268', '269', '279', '329', '332', '334', '337', '338', '339', '342', '354', '355', '357', '359', '360'],
    idea: /\bchoc\b|collapsus|hypovolem|jugulaires?\b|veines? (du cou|plates|cave collabee)|marbrures|marbree|mottling|recoloration|tamponnade|bruits du coeur assourdis|beck|pouls paradoxal|compression cardiaque|neurogen|anaphyla|adrenaline|exsuffl|murmure (vesiculaire )?aboli|haut risque.{0,30}(ep|embolie)|(ep|embolie).{0,40}haut risque|altepl|brul(ure|e)|parkland|baxter|(orthostatique|debout).{0,60}(pouls|cardiaque)|couche debout|hypotension orthostatique|glucagon|malaise vagal|vasovagal|reflexe vagal|contre pression|derives nitres|oedeme (aigu du poumon|pulmonaire cardiogenique)|\boap\b.{0,40}(mecanisme|\bpas\b|position)|expectoration rosee|ventricule droit|coeur droit|\bv3r\b|inhibiteurs? calciques?|verapamil|mal toleree?|isoprenaline|bradycardie mal|stimulation transcutanee|entrainement electrosystolique|rupture septale|complication mecanique|hypoperfusion|perfusion des tissus|mauvaise perfusion|noradrenaline|remplissage|remplir|pression arterielle moyenne|hemodilution|arret rapide du saignement|saignement controle|rupture de rate|rupture d anevrisme|hypotension.{0,20}confusion|tension.{0,30}effondre|vasoplegie|vasoconstriction cutanee|regles.{0,60}(fievre|hypotension|collapsus|erythro)|toxine tsst|lactates?.{0,40}(perfusion|hypoperf|choc|normal)|resistances (vasculaires|peripheriques)|debit cardiaque|production de toxines/,
    except: /choc (sur|cranien|frontal|temporal|facial|orbitaire|rotulien|direct|anterieur|emotionnel|spinal|de l orbite|minime|lateral|a la tete|sur le|thoracique sur|au flanc|abdominal leger)|(apres|depuis|d|avant) (un|le) choc (a|au|sur|sur la|ophtalm|l oeil)?$|onde de choc|sans choc|sans (peritonite ni )?signe de choc|c3g|cephalosporine|carbapenem|amoxicilline (sous|et)|vancomycine|amikacine|aminoside|clindamycine et|penicilline|hemoculture|\bgermes?\b|bacterie|\bsarm\b|blse|foyer|catheter|sequelle|survivant|mortalite|proportion|\bcivd\b|fibrinogene|tranexamique|scai\b|\bgrade|ring et|tryptase|corticoide|hydrocortisone|vasopressine|hormone post|amidon|sepsis 3|definit(ion)? .{0,20}septique|complete la definition|entre dans la definition|defini(ssant|t) le choc septique|index cardiaque|pas prolongee|tests? cutane|desensibilis|immunotherapie|stylo|biphasique|surveill|curare|prurit|picotement|\bige\b|bradykin|angioedeme|\blcs\b|splenectom|mesenterique|arteritique|transfusion de plaquettes|\biga\b|zona|retrosternale|profondeur|inhalation|incendie|suies|cyanure|damage|triade letale|lemierre|fusobacterium|thrombophlebite|angine\b|amygdales|vertig|laryngite|asthme|fevg (preservee|conservee)|fe preservee|rapport doppler|quelle phase|echocardiographie transthoracique dans|dissection|ischemie aigue|claudication|fv choquee|torsades|apres le choc|qui suit un choc|defibrill|energie|arret cardiaque|reprendre le massage|programme|dans quels cas enregistrer|\becg evocateur|alternance electrique|gaz du sang|trou anionique|metformine|haleine|fumees|rhabdomyo|chute|facteurs? favoris|stimulateur|greffe|transplant|recepteur|aorte abdominale vrai|peritonite ni|transfusionnel|colchicine|organophosph|neurotoxique|\be e\b|(quel|quelle|delai|adapt|injecter l|large|quand).{0,40}antibio|antibio.{0,30}(probabil|adapt|delai|associ|ajout|immediat|emblee|retard|dans l heure|sans attendre)|antibiotherapie|\bspasme|contamination bacterienne|patient et poche|purpura (fulminans|extensif|necrotique)|meningite (virale|suspectee|avec choc|avec etat|bacterienne|suspecte)|ponction lombaire|controle de la source|\bstade\b|occlusion.{0,60}lactate|ischemie|voie (veineuse|centrale)|voie orale|rupture d anevrisme.{0,40}(vrai|associ)|brul.{0,80}(soin|pansement|phlyct|cloque|locaux|local\b|refroidi|degre|superficielle|profonde|quelle surface|surface (cutanee|de brulure|approx|corporelle)|pourcentage|localisation|terrain|voies aeriennes|dysphonie|mictionnelle|bijoux|complications|que ressent|circulaire)|(cloque|phlyct).{0,80}|pneumothorax (spontane|primaire)|exsuffle\b|site d(e|u) (ponction|geste)|associez le geste|ras inferieur|sous une cote|decollement|hemothorax|effets indesirables des vaccins|vaccin(al|ation)|frequence .{0,10}million|apres un vaccin frequence|hepatite b|langue framboisee|exantheme|mastoide|amnesie|perte de memoire|scanner dans quel delai|examen fait le bilan|sous combien de jours|dyspnee laryngee|clindamycine caracteristiques|engagement|dysfonction sinusale|causes reversibles|midodrine|alpha ?1? (bloquant|agoniste)|alphabloquant|contention|reviser les traitements|inclinaison|stenose|fracture de membre|amputation|\bsmur\b|antidote si choc|retarder|quel vaisseau|saignement uterin.{0,20}urgences|esc elements|enchainement|apports? .{0,20}echocardiographie|informations apportees|ponction pericardique diagnostique|frequence .*million/,
    wrong: /choc (hypovolemi|cardiogeni|obstructi|distributi|septi|toxi|anaphylacti|hemorragi|neurogeni)|^(hypovolemique|cardiogenique|distributif|neurogenique|anaphylactique)\b|tamponnade|pneumothorax (compressif|suffocant)|vasoplegie|vasodilatation peripherique|hypovolemie/,
  },
  {
    key: 'cours-souffle',
    name: 'Le souffle',
    page: 'cours/souffle.html',
    theme: 'pneumo',
    items: ['74', '75', '77', '78', '81', '91', '97', '98', '108', '135', '170', '188', '203', '206', '208', '209', '210', '211', '226', '230', '234', '253', '267', '279', '330', '332', '336', '337', '342', '351', '352', '359'],
    idea: /gaz du sang|gazometri|hypercapni|hypocapni|normocapni|hypoxemi|\bshunt|hypoventilation|hyperventilation|gradient alveolo|inegalites ventilation|effet espace mort|trouble de (la )?diffusion|\bdlco\b|\btlco\b|transfert du co|(trouble|syndrome|insuffisance respiratoire|ventilatoire|fibrose|deficit|atteinte).{0,40}(obstructif|restrictif|restrictive|obstructive|restriction)|^(restrictif|obstructif)|vems|capacite vitale|\bcpt\b|capacite pulmonaire totale|volume residuel|\befr\b|spirometrie|alpha ?1 antitrypsine|coupoles aplaties|crepitants (velcro|secs)|velcro|rayon de miel|hippocratisme.{0,40}(crepitants|dyspnee|fibros)|hypersensibilite.{0,40}(eleveur|oiseau|foin|voliere|pneumopathie)|pneumopathie d hypersensibilite|(eleveur|oiseaux|voliere|foin moisi)|precipitines|silence auscultatoire|balancement thoraco|respiration (abdominale )?paradoxale|stridor|cornage|dyspnee (inspiratoire|laryngee|expiratoire)|(inspiration|expiration).{0,30}(allonge|long|bruyant)|temps respiratoire|vni\b|ventilation non invasive|somnolen.{0,40}(bpco|oxygene)|bpco.{0,40}(somnolen|oxygene|hypercapn)|methacholine|opio.{0,60}(bradypnee|respir|apnee|coma)|platypnee|hepatopulmonaire|obesite hypoventilation|zone ventilee non perfusee|dyspnee.{0,60}(auscultation|radiographie|radio).{0,20}normale|oedeme lesionnel|^lesionnel|pression capillaire pulmonaire|^pneumothorax|\bpa?co2?\b|(respiration|dyspnee) (ample|de kussmaul)|kussmaul|polypn.{0,40}(ample|normale?|normaux|libres|auscultation|haleine|deshydrat)|haleine de pomme|acidocetose|acidose (respiratoire|mixte|aigue|metabolique.{0,40}(paco|respir|compens|attendue|reponse|primitif))|acidose hypercapnique|alcalose (respiratoire|metabolique.{0,40}(respir|hypoventil|compens)|que|qu est)|aspirine.{0,60}(gaz|trouble|alcalose)|winter|monoxyde de carbone.{0,40}(mecanisme|proteine|fix|oxymetr)|\bco\b.{0,40}(proteine|oxymetr|fixe|saturation)|oxymetrie de pouls|carboxyhemoglobine|(crise d angoisse|panique|anxieu).{0,60}(gaz|fourmill|paresthes|hyperventil|acidobas|alcalose)|panique pourquoi|(sibilants|sifflements|sifflante)|asthme .{0,60}(definition|mecanisme|menace|gravite|epuis|arret|spo2)|reversib|distension|emphyseme (avant|pan|cause|familial|tres|lobaire)|emphyseme emphyseme|composante predominante|asterixis.{0,40}(hypercapn|bpco)|bpco.{0,60}(asterixis|epuisement|courbe|venturi|masque|definition|obstruct|exacerbation de)|masque (venturi|delivre)|venturi|augmenter la paco|espace clair|expiratoire concave|bradypnee.{0,50}(epuis|somnol|opio|arret|myosis)|(epuis|somnol|opio|arret|myosis).{0,50}bradypnee|(sommeil|coma|myosis|pupilles).{0,60}(respiration lente|frequence respiratoire|opio)|intoxication aux opi|surdosage (en|aux?) (morphine|opi)|overdose|interstiti|poumon de fermier|etable|b2 eclatant|(scintigraphie|dyspnee).{0,60}(maladie thromboembolique chronique|ventilation perfusion|thromboembolique chronique|htap?\b)|hypertension pulmonaire.{0,40}(dlco|diffusion|vascul)|(dyspnee|syncope|essouffl).{0,80}hypertension pulmonaire|crepitants bilateraux|orthopnee|expectoration oriente|\boap\b.{0,40}(gaz|vni|ventil|support|somnol|mecanisme)|sdra|(ptosis|ventilatoire|gaz).{0,40}myasthenie|crise myasthenique|guillain.{0,40}(lit|reanimation|surveill)|longiligne|tympanisme|accident pleural|sous ventilation quel accident|quelle complication mecanique|trouble acido ?basique|(debit|courbe).{0,20}volume|opacites bilaterales.{0,60}(sdra|sepsis)|(peau|cyanose).{0,40}bleue|paleur|dyspnee.{0,60}examen biologique|hemoglobine.{0,30}reduite|(diaphragme|abdomen).{0,30}(creuse|epuis|inspiration)|epuisement (du diaphragme|respiratoire|$)|(a )?quel etage bronches|sous quelle valeur|fentanyl|myosis|naloxone.{0,60}(surveill|duree|demi vie|recidive|rendormissement|bolus|petites doses|titre)|(rendormissement|risque|reveillee?|surveill|titrer).{0,40}naloxone|naloxone.{0,40}reveil|baisse de cvf|(alcalose|tetanie).{0,60}calcium ionise|crachats devenus verts|88 a? ?92|carbonarcose|soupcon d htp|(baisse|passe de).{0,40}epuisement|craindre epuisement|annonce l epuisement|vems.{0,20}non reversible|quelle proteine du sang le co|type d irc|nouvelle bradypnee|cetonemie capillaire/,
    except: /gold\b|\bstade\b|ald\b|combien de|seuil|fourchette|(moins de|du vems|en) .{0,12}theorique|quelle valeur (est|du vems est)|semaines d ecart|longue duree|long cours|a domicile|domicile|teneur|ppm|rythme controler|frequence de la spirometrie|au moins une fois|prednisolone|mg kg|corticosteroide|corticoide|formoterol|ipratropium|salbutamol( nebulise)? .{0,20}salbutamol|ketamine|beta 2 mimetique|lama\b|bronchodilatateurs? (de|a|quel|courte|nebul|anticho|associ|qui|fait)|nebuliser un|anticholinergique|valves|overlap|apnees obstructives|cannabis|sevrage tabagique|scanner thoracique a un|indication d un scanner|imagerie|fumeur.{0,30}(comorbid|examen depiste)|bilan (minimal|biologique|en urgence|etiolog|d une insuff)|examens (de|etiologiques?|en urgence|complementaires|a realiser|simples)|examens etiologiques|epreuve d effort metabolique|deconditionnement|associez la situation|associe chaque (urgence|examen|composant|malaise|age)|associer chaque dyspnee laryngee|causes de dyspnee|causes moins|causes metaboliques|\bage et\b|quelle frequence signe|retard de resorption|bronchiolite|pneumocyst|nourrisson|\bchat|^pneumonie|haut debit|naloxone.{0,30}(voie|quantite|modalit|narine|kit|remis|emploi)|dose initiale|antidote d une|quelle molecule|placebo|apres (un )?sevrage|flumazenil|(contre indication|mesusage).{0,30}benzodiazep|tricycl|glasgow|score de vigilance|aspirine (antiagreg|a faible)|thromboxane|cox 1|p2y12|metformine|morphine surdosage et terrain|methanol|ethylene|vision floue|ferreux|toxiques?( possibles| evoque)|alcool frel|lithia|tubulaire|trou anionique|hyperchlorem|chronique de l enfant|insuffisance renale chronique|\birc\b (avec|kaliemie)|\bmrc\b|bicarbonate de sodium|collapsus|arret cardiaque|menace (la vie|le)|\bion\b|kaliemi|potassium|convulsions|lactique|lactate|fonte musculaire|test d allen|sang veineux|veineuse|quand le ionogramme|situations (indiquant|imposant)|a traitement|cause au traitement|\bperte\b|encephalopathie (hepa|avec|chron)|cirrh.{0,40}(asterixis|flapping|battement|confusion|encephal|tremblement)|west haven|lactulose|insuffisance hepatocellulaire|mort encephalique|definit on le coma|vigilance non reversi|cataracte|cecite|protoxyde|demence|allen|sans cause reversible|pacemaker|stimulateur|epuisement (professionnel|emotionnel)|burn|emphyseme (sous|cervical|mediastinal)|boerhaave|oesophage|palustre|paludisme a falc|sarcoidose (stade|pulmonaire quel|quel)|granulomatoses|quelle evolution|pancreatite aigue recente|amiante|anticorps|medicamenteuses|cd4|lymphocytose|aspect evoque|quel aspect mele|grandes categories|mosaique|harzer|bruit du coeur|deuxieme|catheterisme.{0,10}seuil|papm|esc 2022|polyglobulie|furosemide|derives nitres|position assise et|traitement (initial|d urgence)|examens|asthme cardiaque|exsuffl|decompress|masque (de )?vni.{0,30}quand|quand (controler|refaire)|des quelle saturation|associe chaque terrain|spo2? ?< 90|contre indication|antibiotique|bronchite chronique$|facteurs de risque|quelle radiographie|courbes de debit de pointe|variabilite|installation facilite|ordonne|ordonnez|ecg\b.{0,20}(palpitation|cause)|anxiolytique|alprazolam|voie orale|epiglott|imagerie avant|hypersialorrhee|souffle pleuretique|evacuation|epanchement|quel service|trois (symptomes|semaines)|apres une intoxication|postinterval|pallidum|detecteur|narguil|hyperbare|occupants|oxygenotherapie|contreassocie chaque terrain|\bracine\b|tabacologie|glut2|sglt2|rebord costal|adrenaline|hemorragique$|mecanisme cardiogenique|crise epileptique|debuter a faible|paracetamol|quelle glycemie|lymphatiques|sacubitril|quelle phase|quelle phase de|granulomatose la plus|fe preservee|scanner sans injection|facteurs declenchants|mauvaise observance|corps etranger$|immunoglobulines|quel dep|quelle posture|frequence cardiaque|quel terme exacerbation|definition d une exacerbation|berlin|a son rapport|oreillers|traine|lignes b|bloodstream|carboxyhemoglobine quel|facteur de retention|le plus frequente|scissures|organophosph|sans myosis|eviction allerg|fasciculations|agitation|patient agite|fumeur a 30/,
    wrong: /^(hypercapnie|hypocapnie|normocapnie)|^(acidose|alcalose) (respiratoire|metabolique|mixte)|^(effet shunt|shunt vrai|shunt|hypoventilation|trouble de (la )?diffusion|espace mort)\b|trouble ventilatoire (obstructif|restrictif)/,
  },
  {
    key: 'centre-de-vaccination',
    name: 'Le centre de vaccination',
    page: 'vaccins/centre-de-vaccination.html',
    theme: 'prevention',
    items: ['146'],
    idea: /./,
  },
  {
    key: 'le-spectre-antibiotiques',
    name: 'Le spectre',
    family: 'Antibiotiques',
    page: 'medicaments/le-spectre.html',
    theme: 'infectio',
    drugs: /(cilline|penicillines?|penem|cycline|micine|mycine|floxacine|ceftri\w+|cefo\w+|cefa\w+|cefi\w+|cefepime|ceftazidime|cephalosporines?|\bc3g|\bc1g|acide clavulanique|tazobactam|sulfamethoxazole|cotrimoxazole|fosfomycine|nitrofurantoine|metronidazole|rifampicine|vancomycine|linezolide|daptomycine|colistine|aztreonam|macrolides?|aminosides?|fluoroquinolones?|beta ?lactamines?|glycopeptides?)\b/,
  },
  {
    key: 'la-cascade',
    name: 'La cascade',
    family: 'Caillot',
    page: 'medicaments/la-cascade.html',
    theme: 'hemato',
    drugs: /\b(heparines?|hbpm|hnf|enoxaparine|tinzaparine|fondaparinux|danaparoide|argatroban|warfarine|fluindione|avk|anti ?vitamines? k|aod|apixaban|rivaroxaban|dabigatran|idarucizumab|clopidogrel|ticagrelor|prasugrel|antiagregants?|anticoagul\w+|thrombolyse|fibrinolyse|fibrinolytiques?|alteplase|tenecteplase|protamine)\b/,
  },
  {
    key: 'le-compas',
    name: 'Le compas',
    family: 'ECG',
    page: 'ecg/le-compas.html',
    theme: 'cardio',
    items: ['224', '231', '232', '236', '237', '267', '342'],
    idea: /\bax(e|iale)\b.*(\bqrs\b|electrique|\becg\b|\d)|(\bqrs\b|\becg\b|hypertension pulmonaire).*\bax(e|iale)\b|sokolow|parametre de l ecg|ecg normal vrai|lecture systematique d un ecg|(seuil|valeur|duree|limite|normal|homme|femme|combien|longue?).*(\bqtc?\b|qt corrige|\bpr\b|\bqrs\b)|(\bqtc\b|qt corrige).*(normal|seuil|limite|homme|femme)|seuil st\b|sus decalage st minimal|(frequence|rythme).*(grands? carreau|300)/,
    except: /medicament|traitement|torsade|torsion|congenital|syncope|depression|kaliemie|brugada|angioplastie|risque|ivabradine|amiodarone|methadone|\bfa\b|flutter|tricuspide/,
    wrong: /sokolow|deviation axiale|\b(35|440|450|460) (mm|ms)\b/,
  },
  {
    key: 'le-dechiffrage',
    name: 'Le déchiffrage',
    family: 'ECG',
    page: 'ecg/le-dechiffrage.html',
    theme: 'cardio',
    items: ['224', '226', '230', '231', '234', '235', '236', '237', '267', '268', '339', '342', '348'],
    idea: /(pericardi\w*|embolie pulmonaire|tamponn?ade|\w*calcemie|\w*kaliemie|infarctus|\bidm\b|\bsca\b|syndrome coronar\w+|hypertrophie|\bhv[gd]\b|digital\w*|douleur|potassium|calcium).*(\becg\b|electrocardio\w*|\bst\b|\bpq\b|\bondes? [pqrtu]\b|\bqtc?\b|derivations?)|(\becg\b|electrocardio\w*|\bst\b|\bpq\b|\bondes? [pqrtu]\b|\bqtc?\b|derivations?|trace).*(pericardi\w*|embolie pulmonaire|tamponn?ade|\w*calcemie|\w*kaliemie|infarctus|\bidm\b|\bsca\b|syndrome coronar\w+|hypertrophie|\bhv[gd]\b|digital\w*|potassium|calcium)|s1q3|alternance electrique|hemibloc|bifascic|brugada|torsades? de pointes?$|fibrillation ventriculaire|sans qrs|\bonde p bifide|stimulation.*(ecg|aspect)|spicule|\bqt (long|court|raccourci|tres long)|\bv3r\b|\bv7\b/,
    except: /examens?\b|bilan|dosage|dosages?|troponine|\bbnp\b|delai|dans les \d+|traitement|therapeutique|magnesium|angioplastie|coronarographie|thrombolyse|aspirine|statine|holter|implantable|anticoagul|surveill|monitor|defibrillat|choc (electrique|externe)|medicaments?|ordonner|hospitalis|conduite|cause|congenital|familial|jeune|bruit|reveil|sonnerie|methadone|gluconate|insuline|deces|mortalite|massage|normal n elimine|wellens|epsilon|spasme|\bgeste|prescri|injecter|dose\b|clinique|toux|frottement|ordre|stades?|etapes?|fibrinolyse|smur|prehospital|prise en charge|meurt|garrot|prelevement|derives nitres|tolerance|redout|craindre|mort subite|trouble du rythme|troubles du rythme possibles|risque rythmique|repet|intervalle repeter|corrige le calcium|paroxystique|hemodynamique|favorisee|doser/,
    wrong: /pericardite|infarctus (inferieur|anterieur|posterieur|lateral)|brugada|torsade|hemibloc|hypertrophie (atriale|ventriculaire)|bifascic/,
  },
  {
    key: 'le-stethoscope',
    name: 'Le stéthoscope',
    family: 'Auscultation',
    page: 'auscultation/le-stethoscope.html',
    theme: 'cardio',
    items: ['152', '153', '154', '188', '203', '204', '206', '209', '210', '224', '230', '232', '233', '234', '235', '238', '241', '354', '357', '359'],
    idea: /\bsouffles? (\w+ ){0,2}(systol|diastol|cardiaque|continu|carotid|abdominal|tubaire|pleuretique|innocent|fonctionnel|anorganique|aortique|mitral|irradi|nouveau|orbit|vasculaire|au foyer|proto|holo|meso|ejection|regurgit)\w*|\b(nouveau|quel|aucun) souffle|\bsouffle\b.*(auscult|foyer|\bb[12]\b|valv|irradi)|\bb[1-4]\b (eclat|dedoubl|aboli|diminu|protodias|presys|galop)|(eclat|dedoubl|aboli)\w* (de |du )?b[12]\b|\bgalop|crepitant|\bronchi\b|\bronchus\b|\bsibil|\bwheez|\bstridor|\bcornage|murmure vesiculaire|\bfrottement|\bmatite|tympanisme|\bpercussion|\bpercuter|roulement diastol|claquement d ouverture|carvallo|(quel|signe|bruit)\w* .*\bauscult/,
    except: /vitamine|hemocultures?\b|echocardiograph|radiographi|antibio|traitement|traiter|imagerie|scanner|prelevement|prednisolone|biologique|son souffle|fin de souffle|souffle (plus )?court/,
    wrong: /\bsouffle|crepitant|ronchi|sibilant|stridor|cornage|frottement|galop|retrecissement (aortique|mitral)|insuffisance (aortique|mitrale|tricuspide)/,
  },
  {
    key: 'la-lesion',
    name: 'La lésion',
    family: 'Examen neurologique',
    page: 'neurologie/la-lesion.html',
    theme: 'neuro',
    items: ['56', '91', '92', '93', '94', '95', '96', '97', '98', '101', '102', '103', '109', '118', '131', '135', '309', '340', '363'],
    idea: /quelle racine|racines? (nerveuse|est|touchee|atteinte|comprimee|motrice)|\b(l[345]|s1|c[5678])\b|queue de cheval|cone terminal|en selle|brown sequard|hemi ?(section|moelle)|(moitie|hemi) (de la )?moelle|centromedullaire|syringomyel|niveau sensitif|spinale anterieure|ischemie medullaire|infarctus medullaire|sclerose combinee|cordonal|proprioceptive|thermoalg|mamelon|ombilic|tetrapleg|parapleg|parapares|quadripar|quatre membres|compression medullaire|comprimant la moelle|syndrome (alterne|lesionnel|pyramidal|neurogene)|pied tombant|steppage|fibulaire|nerf (median|ulnaire|radial|axillaire|tibial|cutane|musculo)|(paralysie|compression|atteinte) (radiale|ulnaire|mediane|tronculaire)|canal carpien|guyon|meralgie|main tombante|main qui tombe|thenar|interosseux|auriculaire|froment|griffe|polyneuropath|chaussettes|longueur dependante|guillain|polyradiculo|motoneurone|corne anterieure|\bsla\b|sclerose laterale|fasciculation|jonction neuromusculaire|myasthen|fatigabilite|neuronopathie|ganglion|dandinante|myopathie|deficit proximal|babinski|reflexes? (vifs?|abolis?|absents?|achilleen|rotulien|tricipital|bicipital)|areflexi|motoneurone (central|peripherique)|origine centrale|wallenberg|\bweber\b|millard|capsule interne|thalam|cerebrale (moyenne|anterieure|posterieure)|territoire|sylvien|hemianops|negligence|broca|wernicke|cerebell|lacun|tronc cerebral|protuberance|bulbe|pedoncul|\biii\b|horner|paralysie faciale (centrale|peripherique)|\bfront\b|hemipleg|hemipares|hemicorps|quelle artere|gerstmann|quel territoire/,
    except: /combien|proportion|pourcentage|score|echelle|nihss|rankin|delai|dexameth|corticoid|immunoglobuline|plasmaphere|echanges plasm|riluzole|baclofene|botuli|anticholinesteras|pyridostig|thym(ectomie|ome|us)|mediastin|thromboly|altepl|thrombectom|aspirine|antiagreg|anticoagul|heparine|statine|reeduc|kinesi|attelle|infiltration|professionnel|(quel|quels) (examen|traitement|bilan|geste|anticorps|medicament)|traitement|anti ?(rach|musk)|glacon|decrement|conduction|emg|ponction|\blcr\b|albumino|campylobacter|declench|pronosti|recuperation|sequelle|syncines|schirmer|lacrym|\bgout\b|stapedien|geniculee?\b|crocodile|zona|vesicul|otite|parotid|rocher|kerat|lyme|\bvih\b|epilep|migraine|sclerose en plaques|\bsep\b|parkinson|tremblement|demence|adenopath|protoxyde|\birm\b|scanner|imagerie|radiographi|sequence|hypersignal|t2|enmg|escarre|sondage|sonde|erectile|medicament|aminoside|gentamicine|\bcauses?\b|facteurs?|grossesse|enceinte|hypothyro|dialyse|chirurg|operer|liberation|metasta|cancer|hernie median|chute|fracture|pouteau|garden|poignet douloureux|\bavk\b|hematome|hemorragi|saignement|noyau|malin|oedeme|\bappel|\b15\b|alerte|\bsamu\b|195|carotid|rideau|monoculaire|cardio ?embol|fibrillation|mecanisme|vascularit|\basie\b|semestre|remarcher|intub|reanimation|prevention|coussin|conseil|diabet|proprement|signes de gravite|complication|hoover|somatomorphe|fonctionnel|nouveau ne|enfant|idiopathique|a frigore|apoplexi|aneurysm|anevrisme|communicante|microangi|angio|vestibul|acouphene|audio|surdite|astasie|escalier|ordre$|contre indiqu|surveill|auto ?anticorps|recepteur|mi(gne|ction)|residu|tonus anal|frequen|formes?\b|pesticid|heredit|charcot marie|premiere heure|flasque|attitude antalgique|lombalgie|rachialgie|proteinorachie|cephalorachidien|\blcs\b|curar|rocuronium|duree maximale|\d semaines|semaine\b|semaines precedentes|hypogastre|phlebite|medico legal|regime general|patient type|amylose|transthyretine|\btsh\b|dosage|bilan biologique|carence depister|physiopatholog|toucher rectal|risque (vasculaire|principal)|abces|\bleri\b|dysautonom|electro(neuro)?myogramme|phase d extension|duchenne|\bcif\b|solliciter|\bsmur\b|ambulance|perfusion|apixaban|lipohyalin|perforantes|heure de debut|prestation/,
    wrong: /queue de cheval|cone terminal|brown sequard|syringomyel|\bracines? [clst]\d|radiculopath|plexopath|nerf (median|ulnaire|radial|fibulaire|axillaire|cutane)|canal carpien|guyon|polyneuropath|polyradiculo|guillain|myasthenie|\bsla\b|sclerose laterale|jonction neuromusculaire|wallenberg|\bweber\b|millard|capsule interne|cerebrale (moyenne|anterieure|posterieure)|sylvien|tronc cerebral|paralysie faciale (centrale|peripherique)/,
  },
  {
    key: 'l-oeil-sous-pression',
    name: 'L’œil sous pression',
    family: 'Médicaments de l’œil',
    page: 'medicaments/l-oeil-sous-pression.html',
    theme: 'ophtalmo',
    items: ['81', '83', '84'],
    idea: /prostaglandine|latanoprost|timolol|collyres? beta ?bloquant|beta ?bloquants? (en )?collyre|brimonidine|anhydrase carbonique|acetazolamide|mannitol|hyperosmol|osmotique|pilocarpine|hypotonisant|humeur aqueuse|uveoscleral|trabeculum|iridotomie|percer aussi|oeil (sain|adelphe|indemne|encore sain)|(fermeture|crise) (aigue )?(de|d) (l )?angle|angle (ferme|etroit)|glaucome aigu|glaucome cortisonique|comprimer|20 a 30|(anticholinergique|mydriatique|corticoide).*(glaucome|angle|pression|tension)|(glaucome|angle|pression|tension).*(anticholinergique|mydriatique|corticoide)/,
    except: /adie\b|horner|hypermetrop|terrain|asi(e|atique)|chinois|ethni|trijumeau|halos|atrophie optique|gonioscop|lentille a miroirs|trabeculoplast|trabeculectom|laser slt|tableau digestif|diagnostic|chambre anterieure|combien|sans conservateur|suivi|benzalkonium|obscurite|cataracte et glaucome|herpetique|echelle|prelevement|bilan|appariez|depist|hyperhemie|avec ou sans baisse|resiste a la pilocarpine/,
    wrong: /anhydrase carbonique|uveoscleral|humeur aqueuse|prostaglandine en collyre|collyre (prostaglandine|beta ?bloquant)|timolol|latanoprost|brimonidine|iridotomie|acetazolamide|mannitol/,
  },
  {
    key: 'l-escalier',
    name: 'L’escalier',
    family: 'Souffle et allergie',
    page: 'medicaments/l-escalier.html',
    theme: 'pneumo',
    items: ['188', '209'],
    idea: /traitement de fond|corticoides? inhales?|corticotherapie inhalee|\bcsi\b|\blabas?\b|\blamas?\b|formoterol|salmeterol|indacaterol|tiotropium|longue duree|(triple|double) (association|therapie|bronchodilat)|tritherapie|omalizumab|mepolizumab|benralizumab|dupilumab|tezepelumab|biotherap|biomedicament|anti ?ige|anti ?il|\btslp\b|desescal|(monter|augment|diminu|baisser|descend|escalad).{0,30}(palier|traitement|dose)|\bpalier|controle de l asthme|asthme (non |mal |bien |partiellement )?(controle|equilibre)|observance|technique d inhalation|inhalat(eur|ion)|traitement de secours|montelukast|antileucotriene/,
    except: /antibio|oxygenotherapie|\bpao2\b|modifient l evolution|precipitants|macrolide|azithro|brooks|chlore|irritants|methacholine|croissantes|\bfeno\b|\bppb\b|spirometrie|valeur du vems|controler le vems|surrenal|cortisol|endocrin|immunotherapie allergenique|crise a domicile|crise d asthme|sifflant spray|nebuliseur|deces par|urinaire|inflammation eosinophile|effort|acariens (et|quelle eviction)|ordre$/,
    wrong: /corticoides? inhales?|\blaba\b|\blama\b|formoterol|salmeterol|tiotropium|omalizumab|mepolizumab|benralizumab|dupilumab|tezepelumab|montelukast/,
  },
  {
    key: 'la-crise',
    name: 'La crise',
    family: 'Souffle et allergie',
    page: 'medicaments/la-crise.html',
    theme: 'pneumo',
    items: ['188', '209', '338', '187', '359', '204'],
    idea: /adrenaline|anaphyla|icatibant|bradykini|angio ?oedeme|(crise|attaque)s? d asthme|asthme aigu|exacerbation|poussee de bpco|nebulis|88 a ?92|bouffees|salbutamol|ipratropium|sulfate de magnesium|glucagon|choc allergique/,
    except: /embolie|\becg\b|\bbnp\b|radio(graphie)?\b|examens|gold\b|anthonisen|mortalite|haemophilus|\bvirus\b|septembre|rhinovirus|(quel|quelle) (terme|lesion|maladie|evenement)|definition|definit\b|caracterise|\bc4\b|fraction|tryptase|dosage|prelevement|mediateur|photo|place par rapport|72 heures|combien de temps dure|localisation|vasodilatation|prurit\b|prurigineux|sensation|signe (psychique|digestif|precurseur|d atteinte)|signes d atteinte|grade|ige dependante|categorie d allergene|bilan allergo|prevention apres|laryngite|dyspnee laryngee|betamethasone|spirometr|vems|reversib|pneumothorax|hypocapni|gaz du sang|gazometri|paco2|asterixis|reflux|potassium|\bion\b|electrolyte|ketamine|hypnotique|air medical|phosphodiesterase|double bronchodilat|deux bronchodilat|trither|technique d inhalation|controle$|non controle|bien controle|mecanisme|quel phenomene|caracteristiques|facteurs?|causes?|cause la plus|exacerbation d origine|exacerbation$|exacerbation de (bpco|bronchopneumo\w+)$|encephalopathie|dans le mois|soins intensifs|hospitalis(er|ation)|transport|smur|transfert|dard|expose|exposition|allergene|sifflements nocturnes|graves$|sprays? de secours|vrai faux$|reduit exacerbations|flacons|curares?|latex|gants|gliadine|\bble\b|peremption|\bpai\b|scolaris|a l ecole|voie veineuse|vomissements|biphasique|lethargi|alpha 1|dpp|tests cutanes|a distance d|30 minutes|survient elle|difficiles|sacubitril|immunotherapie|c1 inhibiteur$|\bfio2\b|\becbc\b|complications?/,
    wrong: /adrenaline|icatibant|ipratropium|salbutamol/,
  },
  {
    key: 'la-cure',
    name: 'La cure',
    family: 'Chimiothérapie',
    page: 'medicaments/la-cure.html',
    theme: 'prevention',
    items: ['158', '191', '229', '291', '292', '294', '295', '296', '297', '309', '312', '316', '317', '319', '325', '39', '270'],
    idea: /neutropeni\w+ (febrile|apres)|neutropenique febrile|(fievre|38 \d c?|39 \d c?).{0,40}(chimiotherap|neutropeni)|(chimiotherap|neutropeni|aplasie).{0,60}(fievre|febrile|38 \d|39 \d)|\bmascc\b|g csf|facteurs? de croissance|lyse tumorale|rasburicase|extravasation|anthracyclines?|cardiotoxi|cisplatine|carboplatine|oxaliplatine|bleomycine|vincristine|intrathecale|methotrexate a forte|acide folinique|cyclophosphamide|ifosfamide|cystite hemorragique|mesna|5 fu\b|fluorouracile|uracil|\bdpd\b|irinotecan|paclitaxel|taxanes?|mucite|alopecie|toxicite.{0,30}chimio|chimiotherap.{0,40}(toxicite|effets?|complication|bilan|preserv|fertilit)|complications? des traitements anticancereux|cecos|vomissements chimio|setron|aprepitant/,
    except: /radiotherap\w*$|radiochimio|curage|portes? d entree|typhlite|enterocolite|caecum|scanner|aspergill|galactomann|candid|germe|bacterie|staphylo|vancomycine|catheter|toux|pneumocyst|chambre implantable|abord|dermite|preuve histologique|definition|signature|cellules? souches?|autogreffe|allogreffe|corticosurrenal|mitotane|lupus|vascularite|polyarthrite|azathioprine|carence|megalobl|agranulocytose (medicamenteuse|aigue)|clozapine|definit|quel seuil|isolement|epoque|metaplasie|hemocultures?|examen(s)? a|ecbu|protocole|\brcp\b|quel nom|therapies? ciblees?|immunotherap|\bhormon|\bblse\b|ecthyma|abces|amikacine|infiltrat|vaccin|champignon|anaerobie|asplenie|discrets|quelle caracteristique|analyse constitutionnelle|antibiotique ajoute|bilan d extension|signes de sepsis|100 mm3|marqueur/,
  },
  {
    key: 'le-tri',
    name: 'Le tri',
    family: 'Tension et cœur',
    page: 'medicaments/le-tri.html',
    theme: 'cardio',
    drugs: /\b(iec|ara ?2|ara ii|sartans?|\w+pril|\w+sartan|furosemide|diuretiques?|thiazidiques?|\w*thiazide|indapamide|spironolactone|eplerenone|amiloride|beta ?bloquants?|bisoprolol|propranolol|carvedilol|sotalol|labetalol|atenolol|inhibiteurs? calciques?|amlodipine|nicardipine|nifedipine|verapamil|diltiazem)\b/,
  },
  {
    key: 'le-tri-metabolisme',
    name: 'Le tri',
    family: 'Métabolisme',
    page: 'medicaments/le-tri.html?famille=metabolisme',
    theme: 'endo',
    drugs: /\b(statines?|\w+vastatine|ezetimibe|fibrates?|fenofibrate|anti pcsk9|metformine|sulfamides? hypoglycemiants?|gliclazide|repaglinide|\w*gliptines?|glp 1|\w+glutide|\w*gliflozines?|i?sglt2|insulines?|insulinotherapie)\b/,
  },
  {
    key: 'le-tri-douleur',
    name: 'Le tri',
    family: 'Douleur et inflammation',
    page: 'medicaments/le-tri.html?famille=douleur',
    theme: 'rhumato',
    drugs: /\b(ains|ibuprofene|ketoprofene|naproxene|diclofenac|\w*coxibs?|corticoides?|corticotherapie|prednisone|\w*prednisolone|dexamethasone|betamethasone|hydrocortisone|opioides?|opiaces?|morphine|morphiniques?|oxycodone|fentanyl|tramadol|codeine|nefopam|paracetamol)\b/,
  },
  {
    key: 'le-tri-psy',
    name: 'Le tri',
    family: 'Psychiatrie',
    page: 'medicaments/le-tri.html?famille=psy',
    theme: 'psy',
    drugs: /\b(antipsychotiques?|neuroleptiques?|haloperidol|loxapine|cyamemazine|risperidone|olanzapine|quetiapine|aripiprazole|amisulpride|clozapine|antidepresseurs?|isrs|irsna|fluoxetine|paroxetine|sertraline|(es)?citalopram|venlafaxine|duloxetine|amitriptyline|clomipramine|imipraminiques?|tricycliques?|imao|mirtazapine|mianserine|lithium|thymoregulateurs?|benzodiazepines?|oxazepam|lorazepam|diazepam|hydroxyzine|zolpidem|zopiclone|methylphenidate|flumazenil)\b/,
  },
  {
    key: 'le-tri-neuro',
    name: 'Le tri',
    family: 'Neurologie',
    page: 'medicaments/le-tri.html?famille=neuro',
    theme: 'neuro',
    drugs: /\b(antiepileptiques?|carbamazepine|lamotrigine|phenytoine|ethosuximide|gabapentine|pregabaline|phenobarbital|clobazam|clonazepam|vigabatrin|levetiracetam|valproate|topiramate|levodopa|agonistes? dopaminergiques?|ropinirole|pramipexole|apomorphine|entacapone|amantadine|\w*triptans?|natalizumab|ocrelizumab|fingolimod|interferon beta|anticholinesterasiques?|pyridostigmine|donepezil|rivastigmine|memantine|baclofene|toxine botulique|riluzole)\b/,
  },
  {
    key: 'le-tri-virus',
    name: 'Le tri',
    family: 'Virus, champignons',
    page: 'medicaments/le-tri.html?famille=virus',
    theme: 'infectio',
    drugs: /\b(\w*ciclovir|foscarnet|oseltamivir|nirmatrelvir|remdesivir|ribavirine|sofosbuvir|entecavir|tenofovir|emtricitabine|lamivudine|abacavir|zidovudine|dolutegravir|bictegravir|darunavir|efavirenz|antiretroviral|antiretroviraux|prep|\w+conazole|amphotericine b|caspofungine|echinocandines?|terbinafine|antifongiques?|antiviral|antiviraux|artesunate|artemether|artenimol|atovaquone|mefloquine|primaquine|albendazole|ivermectine|praziquantel|permethrine)\b/,
  },
  {
    key: 'le-tri-immuno',
    name: 'Le tri',
    family: 'Immunité',
    page: 'medicaments/le-tri.html?famille=immuno',
    theme: 'rhumato',
    drugs: /\b(methotrexate|azathioprine|mycophenolate|leflunomide|cyclophosphamide|ciclosporine|tacrolimus|sirolimus|everolimus|inhibiteurs? de jak|tofacitinib|baricitinib|hydroxychloroquine|sulfasalazine|anti tnf\w*|infliximab|adalimumab|etanercept|anakinra|tocilizumab|ustekinumab|secukinumab|dupilumab|rituximab|belimumab|abatacept|eculizumab|immunosuppresseurs?|immunoglobulines? polyvalentes?)\b/,
  },
  {
    key: 'le-tri-os',
    name: 'Le tri',
    family: 'Os et goutte',
    page: 'medicaments/le-tri.html?famille=os',
    theme: 'rhumato',
    drugs: /\b(bisphosphonates?|alendronate|risedronate|acide zoledronique|denosumab|raloxifene|teriparatide|romosozumab|vitamine d|cholecalciferol|calcifediol|alfacalcidol|calcitriol|colchicine|allopurinol|febuxostat|rasburicase)\b/,
  },
  {
    key: 'le-tri-gyneco',
    name: 'Le tri',
    family: 'Contraception et grossesse',
    page: 'medicaments/le-tri.html?famille=gyneco',
    theme: 'gyn',
    drugs: /\b(o?estroprogestatifs?|progestatifs?|ethinylestradiol|levonorgestrel|desogestrel|etonogestrel|drospirenone|ulipristal|contraception d urgence|contraception (o?estro)?progestative|diu|dispositifs? intra uterins?|mifepristone|misoprostol|dinoprostone|sulprostone|prostaglandines?|ocytocine|atosiban|tocoly\w+|sulfate de magnesium|methyldopa|acide folique|(immunoglobulines?|gammaglobulines?) anti (rh )?d|estradiol|progesterone|traitement hormonal( substitutif)? de la menopause|thm|clomifene|gonadotrophines?|(agonistes?|analogues?|antagonistes?) de la (gnrh|lh rh)|triptoreline|leuproreline|fezolinetant)\b/,
  },
  {
    key: 'le-tri-souffle',
    name: 'Le tri',
    family: 'Souffle et allergie',
    page: 'medicaments/le-tri.html?famille=souffle',
    theme: 'pneumo',
    items: ['187', '188', '209', '148', '204', '154', '45', '338'],
    idea: /antihistaminique|desloratadine|cetirizine|corticoides? nasa|spray nasal|vasoconstricteur|decongestionnant|pseudoephedrine|oxymetazoline|rhinite medicamenteuse|immunotherapie (allergenique|specifique)|desensibilisation|antitussif|codeine|dextromethorphane|fluidifiant|mucolytique|dornase|(modulateur|correcteur|potentiateur)s?.{0,20}cftr|elexacaftor|ivacaftor|elexacaftor|omalizumab|montelukast|antileucotriene|theophylline|tiotropium|anticholinergique|\blaba\b|\blama\b/,
    except: /tests? cutane|prick|histamine et|bradykini|tryptase|iridoc|sueur|depistage|spirometri|gene\b/,
    drugs: /\b(beta ?2 (mimetiques?|agonistes?)( inhales?)?|salbutamol|terbutaline|formoterol|salmeterol|indacaterol|olodaterol|ipratropium|tiotropium|glycopyrronium|umeclidinium|anticholinergiques? inhales?|corticoides? inhales?|beclometasone|budesonide|fluticasone|ciclesonide|montelukast|antileucotrienes?|theophylline|dexchlorpheniramine|promethazine|oxomemazine|desloratadine|cetirizine|levocetirizine|loratadine|bilastine|ebastine|fexofenadine|rupatadine|adrenaline|pseudoephedrine|oxymetazoline|vasoconstricteurs? nasa\w+|corticoides? nasa\w+|mometasone|immunotherapie allergenique|desensibilisation|omalizumab|mepolizumab|benralizumab|tezepelumab|icatibant|lanadelumab|berotralstat|ivacaftor|elexacaftor|modulateurs? (de |du )?cftr|dornase\w*|acetylcysteine|carbocisteine|mucolytiques?|dextromethorphane|antitussifs?)\b/,
  },
  {
    key: 'le-tri-chimio',
    name: 'Le tri',
    family: 'Chimiothérapie',
    page: 'medicaments/le-tri.html?famille=chimio',
    theme: 'prevention',
    items: ['294', '295', '309', '301', '312', '313', '316', '317', '319', '274'],
    idea: /alkylant|sels? de platine|antimetabolite|antifol|antipyrimid|antipuri|topo ?isomerase|anthracycline|vinca|fuseau|taxane|mecanisme.{0,30}chimiotherap|chimiotherap.{0,40}mecanisme|chimiotherap.{0,40}(famille|classe)|folfox|folfiri|folfirinox|r chop|\bbep\b/,
    except: /neuropathie|fevg|fraction d ejection|toxicite|radio|curage|cardiotox|reste|complications?|quelles mesures|dix jours|rapide/,
    drugs: /\b(alkylants?|cyclophosphamide|ifosfamide|melphalan|bendamustine|dacarbazine|temozolomide|sels? de platine|cisplatine|carboplatine|oxaliplatine|bleomycine|mitomycine( c)?|methotrexate a forte dose|pemetrexed|raltitrexed|5 fu|fluorouracile|capecitabine|cytarabine|gemcitabine|azacitidine|fludarabine|mercaptopurine|hydroxyuree|hydroxycarbamide|irinotecan|topotecan|etoposide|anthracyclines?|doxorubicine|daunorubicine|epirubicine|idarubicine|mitoxantrone|vincristine|vinblastine|vinorelbine|vinca alcaloides?|paclitaxel|docetaxel|taxanes?|mesna|dexrazoxane|acide folinique|rasburicase|g csf|filgrastim|setrons?|ondansetron|aprepitant)\b/,
  },
  {
    key: 'le-tri-oeil',
    name: 'Le tri',
    family: 'Médicaments de l’œil',
    page: 'medicaments/le-tri.html?famille=oeil',
    theme: 'ophtalmo',
    items: ['81', '82', '83'],
    idea: /collyre|larmes artificielles|anesthesique|valaciclovir|aciclovir|anti ?vegf|intravitre/,
    except: /blanchit|prelev|glaucome|angle|horner|adie|pilocarpine|tension oculaire|mydriase|neosynephrine|sans collyre/,
    drugs: /\b(collyres?|timolol|carteolol|betaxolol|latanoprost|bimatoprost|travoprost|brimonidine|apraclonidine|dorzolamide|brinzolamide|mydriatiques?|tropicamide|cyclopentolate|oxybuprocaine|tetracaine|fluoresceine|aflibercept|ranibizumab|faricimab|anti vegf intra\w+|cromoglicate|ketotifene|larmes artificielles|hyaluronate)\b/,
  },
];
const courseWindow = 28 * day;
// Une erreur isolée ne dit rien : rien n’est proposé avant la deuxième, et la correction
// n’en parle qu’à partir de la troisième.
const minCourseErrors = 2;
const courseNoteFrom = 3;
const isMiss = (attempt) => attempt.outcome === 'incorrect' || attempt.outcome === 'timeout';

// Ce qui explique une question : les cours d’abord, sinon les mini-jeux.
const coursesByCard = new Map();
function coursesOf(card) {
  let found = coursesByCard.get(card.id);
  if (found) return found;
  const right = labelKey(
    [...card.answers, ...(card.input?.options ?? []).filter((option) => option.correct).map((option) => option.label)].join(' ; '),
  );
  const text = labelKey(card.opening?.context ?? '') + ' ' + right;
  found = courses.filter(
    ({ items, idea, except }) => items?.includes(String(card.item)) && idea.test(text) && !except?.test(text),
  );
  if (!found.length && kindByCard.get(card.id) === 'medicaments')
    found = courses.filter(({ drugs }) => drugs?.test(right));
  coursesByCard.set(card.id, found);
  return found;
}
// Ce qui explique la mauvaise réponse donnée : gardée en clair (confusions.js), sinon
// retrouvée parmi les propositions.
function coursesOfWrongAnswer(card, { faux, rate }) {
  const chosen =
    faux ?? (rate && card.input?.options?.find((option) => !option.correct && textPrint(option.label) === rate)?.label);
  if (!chosen) return [];
  const label = labelKey(chosen);
  return courses.filter(({ wrong, drugs }) => (wrong ?? drugs)?.test(label));
}

// Progression des cours et des mini-jeux, tenue par leurs pages. Un cours réussi efface
// les erreurs d’avant ; un mini-jeu pèse d’autant moins qu’il est su.
function readStored(key) {
  try {
    return JSON.parse(localStorage.getItem(key)) ?? {};
  } catch {
    return {};
  }
}
function courseTally(now = Date.now()) {
  if (demoAttempts) return [];
  const games = readStored('edn-sprint-mini-bilans');
  const tally = new Map(
    courses.map((course) => {
      const levels = course.key.startsWith('cours-') ? [] : (games[course.key] ?? []);
      const total = levels.reduce((sum, level) => sum + level[2], 0);
      return [
        course,
        {
          course,
          errors: 0,
          weight: 0,
          since: readStored('edn-sprint-' + course.key).reussi ?? 0,
          left: total ? 1 - levels.reduce((sum, level) => sum + level[1], 0) / total : 1,
        },
      ];
    }),
  );
  for (let index = attempts.length - 1; index >= 0; index--) {
    const attempt = attempts[index];
    if (now - attempt.date > courseWindow) break;
    const card = isMiss(attempt) && cardsById.get(attempt.card);
    if (!card) continue;
    const direct = coursesOf(card);
    const indirect = coursesOfWrongAnswer(card, attempt).filter((course) => !direct.includes(course));
    const recent = 2 ** (-Math.max(0, now - attempt.date) / errorHalfLife);
    for (const [list, share] of [[direct, 1], [indirect, 0.5]])
      for (const course of list) {
        const entry = tally.get(course);
        if (attempt.date <= entry.since) continue;
        entry.errors++;
        entry.weight += recent * share * entry.left;
      }
  }
  return [...tally.values()].filter((entry) => entry.errors >= minCourseErrors && entry.weight > 0);
}

// Tirage sans remise, en proportion des erreurs. « kept » : ce que l’écran montrait déjà.
function drawCourses(tally, kept = []) {
  const drawn = kept.flatMap((course) => tally.find((entry) => entry.course === course) ?? []);
  while (drawn.length < Math.min(3, tally.length))
    drawn.push(weightedPick(tally.filter((entry) => !drawn.includes(entry)), (entry) => entry.weight));
  return drawn;
}
const coursePage = (course) => 'mini-jeux/' + course.page;
function courseRow({ course, errors }, newTab) {
  const row = dashboardNode('a', undefined, 'course-link');
  row.href = coursePage(course);
  // Depuis une partie en pause, le cours s’ouvre à côté : la partie attend.
  if (newTab) row.target = '_blank';
  row.style.setProperty('--theme-hue', themes[course.theme].hue);
  row.style.setProperty('--share', Math.min(100, errors * 5) + '%');
  const name = dashboardNode('strong', course.name);
  if (course.family) name.append(' ', dashboardNode('small', course.family));
  const chance = pertinence.dePage(course.page, { court: true });
  if (chance) name.append(' ', chance);
  row.append(glyph(themes[course.theme].emblem), name, dashboardNode('span', errors + ' erreurs', 'course-errors'), dashboardNode('i'));
  return row;
}

// Les écrans « Cours » et « Mini-jeux » n’ont pas la banque : ils lisent cette liste (navigation.js).
function storeProposals(tally) {
  if (demoAttempts) return;
  const list = [...tally]
    .sort((a, b) => b.weight - a.weight)
    .map(({ course }) => ({ page: course.page, nom: course.name, famille: course.family, theme: course.theme }));
  try {
    localStorage.setItem('edn-sprint-proposes', JSON.stringify(list));
  } catch {}
}

// Un bloc par écran (départ, pause). Il montre ce que la place permet, du plus au moins
// d’erreurs : trois lignes au plus, sans jamais pousser le bouton hors de l’écran.
function createCourseLinks(screen, newTab) {
  const box = dashboardNode('nav', undefined, 'course-links');
  box.setAttribute('aria-label', 'Cours proposés d’après tes erreurs');
  screen.append(box);
  let shown = [];
  const fit = () => {
    const title = dashboardNode('small', 'D’après tes erreurs récentes');
    for (let count = shown.length; count >= 0; count--) {
      const rows = shown.slice(0, count).sort((a, b) => b.errors - a.errors);
      // Une ligne seule se passe de titre si la place manque.
      for (const heading of count === 1 ? [[title], []] : [count ? [title] : []]) {
        box.replaceChildren(...heading, ...rows.map((entry) => courseRow(entry, newTab)));
        box.hidden = !count;
        const edge = screen.getBoundingClientRect().top + 6;
        if (screen.firstElementChild.getBoundingClientRect().top >= edge) return;
      }
    }
  };
  const refresh = (fresh) => {
    const tally = courseTally();
    storeProposals(tally);
    shown = drawCourses(tally, fresh ? [] : shown.map((entry) => entry.course));
    fit();
  };
  // L’écran vient de s’ouvrir : nouveau tirage. Il a changé de taille : mêmes lignes.
  let open = false;
  new ResizeObserver(() => {
    const visible = screen.clientHeight > 0;
    if (visible && saveLoaded) open ? fit() : refresh(true);
    open = visible;
  }).observe(screen);
  // De retour d’un cours, ouvert ici ou à côté : ses erreurs sont effacées.
  const back = () => document.visibilityState === 'visible' && open && refresh(false);
  addEventListener('pageshow', back);
  document.addEventListener('visibilitychange', back);
  return () => open && refresh(true);
}
const refreshLaunchCourses = createCourseLinks(document.getElementById('launch'), false);

// Une ligne dans la correction, quand la même idée fait trébucher pour la troisième fois
// au moins. La partie n’est jamais interrompue.
function courseNote(attempt) {
  if (demoAttempts || !isMiss(attempt)) return null;
  const linked = coursesOf(cardsById.get(attempt.card));
  const entry = courseTally()
    .filter(({ course, errors }) => linked.includes(course) && errors >= courseNoteFrom)
    .sort((a, b) => b.weight - a.weight)[0];
  if (!entry) return null;
  const note = dashboardNode('p', entry.errors + ' erreurs récentes sur ce sujet · ', 'contrast');
  const link = dashboardNode('a', entry.course.name + (entry.course.family ? ' · ' + entry.course.family : ''));
  link.href = coursePage(entry.course);
  link.target = '_blank';
  link.onclick = () => pausedAt === null && togglePause(); // la partie attend
  note.append(link);
  return note;
}
