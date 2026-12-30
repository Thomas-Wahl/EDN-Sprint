'use strict';

// Associations posées une par une (src/paires.js). « Relie chaque maladie à son âge »
// devient « Épiphysiolyse : quel âge ? » : les noms se lisent dans l’énoncé, le genre
// vient de l’article (« à sa cause ») ou, à défaut, de cette liste de noms féminins.
const feminineNouns = new Set(`
métrorragies structures lésions caractéristiques gammaglobulines précautions dérivations
absence acidocétose acquisition action activité acuité adaptation addiction adénite adénopathie affection
agence aide allergie altération amiodarone amétropie analyse angine année anomalie antagonisation
antibiothérapie anémie aphasie appellation appendicite approche arthropathie arthrose articulation artère
arythmie association atteinte attitude autonomie autopsie autorisation bactérie bactériémie baisse bandelette
barrière base biopsie biothérapie boiterie bonne bradycardie bronchite brûlure c3g calcémie candidose capacité
caractéristique cardiopathie carence catégorie cause cellularité cellule chimiothérapie chirurgie chorée
chronologie cible cinétique circonstance classe classification claudication clinique clé coagulopathie
coloscopie comparaison compensation complication composante composition compression compulsion conclusion
condition conduite conjonctivite connectivite conservation constatation conséquence contamination contention
contraception contre-indication conviction corticothérapie cotation coupe courbe couverture croissance
cytopénie céphalée dent dermatophytie dermatose description difficulté dimension diplopie discordance
dissociation donnée dose douleur drogue durée dysarthrie dyskinésie dyslipidémie dysphagie dysphonie dyspnée
dystonie dystrophie décision déclaration défaillance déficience définition démarche démence dénomination
dépendance dépense dépression dérivation détresse déviation eau ectoparasitose efficacité endocardite entité
enzyme erreur espèce exigence explication exploration exposition expression extension fa famille fausse
fertilité fevg fibrose filière finalité fièvre folliculite fonction forme formule fourchette fracture
fréquence gastrite gestion glande glomérulonéphrite glomérulopathie grande grandeur gravité grille grosse
grossesse gynécomastie génération hauteur helminthose hernie histoire histologie hormone hormonothérapie hta
hypernatrémie hypersensibilité hypertrophie hypoglycémie hyponatrémie hypothyroïdie hypothèse hématurie
hémopathie hémophilie hémorragie hépatite hépatomégalie identité image imagerie immobilité immunité
immunodépression incontinence incubation indication infection infertilité information instance institution
insuffisance insuline intensité intention interaction interprétation intervention intoxication ira ist lecture
lettre leucorrhée leucémie lignée limite localisation loi lombalgie longueur luxation lésion maculopathie mai
maladie maltraitance manie manifestation manœuvre marche marge masse maternité mensuration mesure mici
microangiopathie migraine mise mission modalité modification molécule morsure mortalité mutation mycose
myopathie méningite méthode métrorragie natrémie nature neuronopathie neuropathie nomenclature norme notion
nouvelle néoplasie néphropathie névralgie obligation observance obsession occlusion offre onde option
opération orientation origine orthèse otalgie otite ouverture paralysie parasitose part particularité partie
pathologie pensée personnalité personne perte perturbation petite phase phobie piste place plainte plexopathie
pneumoconiose pneumonie pneumopathie pollution ponction population porte position posologie pratique première
prestation principale prise probabilité procédure profondeur prophylaxie propriété prothèse protéine
précaution prédisposition présentation prévalence prévention psychothérapie pédiculose pénicilline période
péritonite qualification qualité quantité question rachialgie racine radiographie recommandation
responsabilité ressource restriction revascularisation rhinite rubrique règle réaction région rémunération
répartition réponse résistance sclérose section signature signification sinusite situation source
splénomégalie spécification spécificité stimulation stratégie structure substance suite surcharge surdité
surface surveillance suspicion syncope syntaxe séquelle sérologie sévérité tachycardie taille technique
tendance terminologie thrombopénie thrombose thérapie topographie toux toxi-infection toxicité toxidermie
traduction trajectoire tranche transfusion transmission tropie trouvaille tumeur tuméfaction ulcération unité
urgence urticaire vaccination valeur valve valvulopathie variable vascularite veine vertèbre victime vigilance
violence vitamine voie vraie zone zoonose échelle échinococcose échographie échéance élévation épaisseur
épilepsie épistaxis éruption étape étendue étiologie étude évaluation évolution
`.trim().split(/\s+/));
// Noms qui gardent leur capitale au milieu d’une question.
const properNouns = /^(?:Le Fort|Glasgow|Apgar|Gleason|Bosniak)/u;

// Cartes dont aucun énoncé ne donne les deux noms. Une ligne par carte :
//   carte | question devant un élément de droite | question devant un élément de gauche
// Contrôle : node tools/formats.js
const ednPaires = new Map(`
r61-tnmd-e3-orth1 | quel appareillage | quelle indication
r61-valp-l-eth2 | quelle notion | quelle définition
r61-dbai-o3-bio1 | quelle biopsie | quel prélèvement
r61-vsx-msf | quel type de mutilation | quelle description
r61-imob-l-phy1 | quelle complication de l’alitement | quel mécanisme
r61-vieil-y2-dec1 | quelle échelle | quel domaine évalué
r61-incu-d3-type1 | quel type d’incontinence | quel mécanisme
r61-pag-123 | quel chiffre du modèle 1 + 2 + 3 | quel contenu dans le modèle 1 + 2 + 3
r61-tme-t-fdr1 | quel facteur de chute | quel type de facteur de chute
r61-tnc-reperage | quel outil | quelle cible
r61-depa-echelles | quelle échelle gériatrique | quel domaine évalué
r61-deui-u2-pat1 | quel élément du deuil | deuil normal ou prolongé
r61-ioa-imagerie | quel examen d’imagerie | quel intérêt ou quelle limite
r61-infl-o3-mrq1 | quel marqueur inflammatoire | quelle particularité
r61-mrar-b3-err1 | quelle notion | quelle définition
r61-adp-t-cer1 | quelle adénite | quel traitement ou quelle évolution
r61-ivc-d3-ceap1 | quelle classe CEAP | quel signe
r61-ic-t-bnp1 | quelle situation | sous quel seuil écarter l’insuffisance cardiaque
r61-peric-j3-comp1 | quelle complication d’une péricardite | quelle définition ou quel contexte
r61-pnut-a-def1 | quelle notion | quelle définition
r61-crea-o3-ira1 | quel argument | insuffisance rénale aiguë ou chronique
r61-snep-t-oed1 | quel mécanisme | quelle théorie des œdèmes
r61-dage-l3-dou1 | quelle situation de la femme enceinte | quel diagnostic ou quel traitement
r61-nglo-j3-eti1 | quelle glomérulopathie | quelle cause ou quel contexte
r61-rfoet-c-irr1 | quel type d’effet des rayons | quelle dose ou quel terme
lot-295-04 | quel outil d’évaluation | quel domaine évalué
r61-etpo-l-obs1 | quelle notion | quelle définition
r61-mb-f3-bru1 | quelle région du corps | quelle part de la surface du corps
r61-hmen-z-cl1 | quel score de l’hémorragie méningée | quel élément évalué
r61-sui-p-def1 | quel terme | quelle définition
r61-hdig-n-enf1 | quel âge ou quel contexte | quelle cause d’hématémèse
r61-hgen-x-sp1 | quel temps de l’examen | quel renseignement
r61-suiv-bilans | quel bilan de santé | quel acteur
r61-suiv-t-vis1 | quel test visuel | quel trouble dépisté
r61-suiv-t-aud1 | quel âge | quel test auditif
r61-ehan-e3-str1 | quelle structure | quel public
r61-prpsy-a-fdr1 | quelle notion | quelle définition
r61-opsy-a-pen1 | quel dispositif | quel rôle
r61-p66-t-anxc1 | quel trouble anxieux | quel critère propre
r61-dopg-e3-form1 | quelle substance dopante | quel effet recherché
r61-glc-classes | quel collyre | quel effet gênant ou quelle contre-indication
lot-009-04 | quel principe éthique | quelle définition
lot-009-22 | quelle catégorie de recherche | quelle exigence de consentement
r61-ethi-d3-def1 | quelle notion | quelle définition
r61-npp-s2-sla1 | quel élément évocateur | que lui associer
r61-lca-pico-cas | quelle lettre du PICO | quel élément de l’essai
r61-lca-rv-calcul | quel rapport de vraisemblance | quelle formule ou quelle interprétation
r61-smit-l-sur1 | quelle structure | quel rôle
r61-smit-l-ind1 | quel indicateur | quelle définition
r61-kepi-d3-prev1 | quel type de prévention | quel exemple
r61-hormonotherapie | quelle hormonothérapie | quelle indication ou quel risque
r61-secs-l-vei1 | quelle vigilance | quelle définition
r61-secs-a-pre2 | que lui associer | que lui associer
r61-phan-c-heb1 | quelle structure | quel public
r61-ist-t-syp1 | quel stade de syphilis | combien d’injections
r61-ist-t-hpv1 | quelle lésion à HPV | quelle prise en charge
r61-ist-t-dia1 | quel agent | quel test
r61-ist-t-gon1 | quel agent | quel traitement
r61-ist-j3-par1 | quel parasite | quelle manifestation ou quel traitement
r61-vihi-n-neu1 | quelle image ou quel signe | quel diagnostic
r61-mai-organe | quelle maladie auto-immune | quel autoanticorps
r61-acg2-examens | quel examen | quel résultat
r61-el-o3-na1 | quelle situation d’hyponatrémie | quelle sévérité ou quelle conduite
r61-pchr-a-eti1 | quelle pancréatite | quelle association
r61-ebm-t-bnr1 | que lui associer | que lui associer
r61-med-y-in1 | quelle insuline | quels délai et durée d’action
r61-tox-v-toxidromes | quel toxidrome | quel signe pupillaire ou cutané
r61-tox-l3-ant1 | quelle intoxication | quel antidote ou traitement
r61-envi-t-sbe2 | quelle mesure | quel type de surveillance
r61-envi-u2-met1 | quelle mesure des polluants | que renseigne cette mesure
r61-envi-m3-exp1 | quel polluant | quelle source ou quel effet
r61-alc-o3-sev1 | quel accident du sevrage alcoolique | quelle prévention ou quel signe
r61-depa-n2-aid1 | quelle aide | quel organisme ou quel principe
r61-eaux-t-eau1 | quelle maladie liée à l’eau | quelle voie d’exposition
r61-amen-o3-pro1 | quel résultat du test aux progestatifs | quelle interprétation
r61-suiv-cert-items | quel certificat de santé | quel contenu
lot-075-31 | quel médicament d’aide à l’arrêt du tabac | quelle particularité
r61-taba-o3-tt1 | quel traitement ou quelle situation | quelle place ou quel effet
r61-abzd-b3-reb1 | quel phénomène à l’arrêt des benzodiazépines | quelle définition
r61-ix-cardiotropes | quel cardiotrope en cause | quel antidote ou traitement spécifique
r61-surd-t-tr1 | quel patient | quelle cause de surdité
`.trim().split('\n').filter(Boolean).map((line) => {
  const [id, left, right] = line.split(' | ');
  return [id, [left, right]];
}));

// Classements par fréquence, coût, gravité… : « qu’est-ce qui vient en premier ? » ne dit
// pas selon quoi. Chaque ligne donne la question de la première place puis de la dernière.
const ednRanks = new Map(`
r61-psor-traitement | Psoriasis en plaques : par lequel de ces traitements commencer ? | Psoriasis en plaques : lequel de ces traitements réserver aux échecs des autres ?
r61-tnc-c-eti2 | Laquelle de ces causes de démence est la plus fréquente ? | Laquelle de ces causes de démence est la moins fréquente ?
r61-sedx-i-rec2 | Laquelle de ces offres de soins palliatifs est la moins spécialisée ? | Laquelle de ces offres de soins palliatifs est la plus spécialisée ?
r61-sep3-n-inf1 | Sepsis de l’adulte : lequel de ces foyers est le plus fréquent ? | Sepsis de l’adulte : lequel de ces foyers est le moins fréquent ?
r61-ssan-depenses | Consommation de soins : lequel de ces postes coûte le plus ? | Consommation de soins : lequel de ces postes coûte le moins ?
r61-ssan-y2-dep1 | Dépenses de santé : lequel de ces postes coûte le plus ? | Dépenses de santé : lequel de ces postes coûte le moins ?
r61-smt-pgp | Prévention au travail : lequel de ces principes prime sur les autres ? | Prévention au travail : lequel de ces principes vient en dernier recours ?
r61-infl-cinetique | Fin d’une inflammation : lequel de ces marqueurs se normalise le plus vite ? | Fin d’une inflammation : lequel de ces marqueurs se normalise le plus lentement ?
r61-infl-e3-prot1 | Début d’une inflammation : lequel de ces marqueurs s’élève le plus vite ? | Début d’une inflammation : lequel de ces marqueurs s’élève le plus lentement ?
lot-020-17 | Recrutement d’une étude : lequel de ces groupes est le plus large ? | Recrutement d’une étude : lequel de ces groupes est le plus restreint ?
edn-211-ebus | Sarcoïdose : lequel de ces prélèvements est le moins invasif ? | Sarcoïdose : lequel de ces prélèvements est le plus invasif ?
lot-227-07 | Insuffisance veineuse, CEAP : lequel de ces signes est le moins sévère ? | Insuffisance veineuse, CEAP : lequel de ces signes est le plus sévère ?
r61-ic-v2-radio-stades | La pression capillaire monte : lequel de ces signes de radio apparaît le premier ? | La pression capillaire monte : lequel de ces signes de radio apparaît le dernier ?
r61-irc-causes | IRC terminale : laquelle de ces causes est la plus fréquente ? | IRC terminale : laquelle de ces causes est la moins fréquente ?
lot-028-05 | Colonisation urinaire gravidique : lequel de ces antibiotiques préférer ? | Colonisation urinaire gravidique : lequel de ces antibiotiques vient en dernier choix ?
r61-rais-i-ebm1 | Laquelle de ces études a le plus haut niveau de preuve ? | Laquelle de ces études a le plus faible niveau de preuve ?
r61-allm-o-epi1 | Allaitement en France : auquel de ces moments le taux est-il le plus élevé ? | Allaitement en France : auquel de ces moments le taux est-il le plus bas ?
r61-mb-y2-mor1 | Traumatisme grave : laquelle de ces causes de décès est la plus précoce ? | Traumatisme grave : laquelle de ces causes de décès est la plus tardive ?
lot-358-14 | Nécrose pancréatique infectée : par laquelle de ces mesures commencer ? | Nécrose pancréatique infectée : laquelle de ces mesures vient en dernier recours ?
r61-panc-n-nec1 | Nécrose infectée du pancréas : par laquelle de ces mesures commencer ? | Nécrose infectée du pancréas : laquelle de ces mesures vient en dernier recours ?
r61-ctr-pearl | Usage courant : laquelle de ces contraceptions est la plus efficace ? | Usage courant : laquelle de ces contraceptions est la moins efficace ?
r61-ctr-c-pea2 | Indice de Pearl pratique : laquelle de ces contraceptions échoue le moins ? | Indice de Pearl pratique : laquelle de ces contraceptions échoue le plus ?
r61-pa-y-bu2 | Bursite septique : lequel de ces germes est le plus fréquent ? | Bursite septique : lesquels de ces germes sont les moins fréquents ?
lot-005-05 | Laquelle de ces sanctions ordinales est la plus légère ? | Laquelle de ces sanctions ordinales est la plus lourde ?
edn-055-08-v58 | Lequel de ces troubles du neurodéveloppement est le plus fréquent ? | Lequel de ces troubles du neurodéveloppement est le moins fréquent ?
r61-p66-anx-age | Lequel de ces troubles anxieux débute le plus tôt ? | Lequel de ces troubles anxieux débute le plus tard ?
r61-taba-o-mor2 | Laquelle de ces causes de décès liés au tabac est la plus fréquente ? | Laquelle de ces causes de décès liés au tabac est la moins fréquente ?
r61-paup-chalazion-ttt | Chalazion : par lequel de ces traitements commencer ? | Chalazion : laquelle de ces mesures garder pour la fin ?
r61-myas-n-dia2 | Myasthénie suspectée : lequel de ces anticorps doser en premier ? | Myasthénie suspectée : lequel de ces anticorps doser en dernier ?
r61-niveaux-preuve | Lequel de ces types d’étude prouve le plus ? | Lequel de ces types d’étude prouve le moins ?
r61-lca-population-cible | Essai clinique : laquelle de ces populations est la plus large ? | Essai clinique : laquelle de ces populations est la plus restreinte ?
r61-lca-pyramide | Pyramide des sources : laquelle de celles-ci est la plus synthétique ? | Pyramide des sources : laquelle de celles-ci est la plus élémentaire ?
r61-vacc-nourrisson | Lequel de ces vaccins le nourrisson reçoit-il en premier ? | Lequel de ces vaccins le nourrisson reçoit-il en dernier ?
r61-kepi-freq2 | Lequel de ces cancers tue le plus chaque année ? | Lequel de ces cancers tue le moins chaque année ?
r61-kepi-fdr | Lequel de ces facteurs cause le plus de cancers en France ? | Lequel de ces facteurs cause le moins de cancers en France ?
r61-kepi-n2-att1 | Cancers évitables : lequel de ces facteurs pèse le plus en France ? | Cancers évitables : lequel de ces facteurs pèse le moins en France ?
r61-ivg-g3-loi1 | IVG et contraception : laquelle de ces lois est la plus ancienne ? | IVG et contraception : laquelle de ces lois est la plus récente ?
r61-ivg-n3-his1 | Histoire de l’IVG : laquelle de ces étapes est la plus ancienne ? | Histoire de l’IVG : laquelle de ces étapes est la plus récente ?
r61-phan-a-def1 | Handicap : laquelle de ces définitions est la plus ancienne ? | Handicap : laquelle de ces définitions est la plus récente ?
r61-anst-r-al2 | Surdosage en anesthésique local : lequel de ces signes alerte en premier ? | Surdosage en anesthésique local : lequel de ces signes est le plus grave ?
r61-anst-o-al2 | Anesthésique local : lesquelles de ces fibres sont bloquées en premier ? | Anesthésique local : lesquelles de ces fibres sont bloquées en dernier ?
r61-vihi-cinetique | Après une contamination par le VIH : lequel de ces marqueurs apparaît en premier ? | Après une contamination par le VIH : lequel de ces marqueurs apparaît en dernier ?
r61-voy-infections | Retour de voyage : lequel de ces problèmes est le plus fréquent ? | Retour de voyage : lequel de ces problèmes est le moins fréquent ?
lot-019-03 | Prestations sociales : lequel de ces risques coûte le plus ? | Prestations sociales : lequel de ces risques coûte le moins ?
r61-dt-q2-rd1 | Rétinopathie diabétique : laquelle de ces lésions apparaît en premier ? | Rétinopathie diabétique : laquelle de ces lésions est la plus grave ?
r61-dt-r2-nep1 | Néphropathie diabétique : lequel de ces stades est le plus précoce ? | Néphropathie diabétique : lequel de ces stades est le plus tardif ?
r61-dnut-ttt | Lequel de ces moyens de renutrition est le moins invasif ? | Lequel de ces moyens de renutrition est le plus invasif ?
r61-k-ecg-sequence | Le potassium monte : lequel de ces signes ECG apparaît en premier ? | Le potassium monte : lequel de ces signes ECG est le plus grave ?
r61-el-b3-ecg1 | Hyperkaliémie croissante : lequel de ces signes ECG apparaît en premier ? | Hyperkaliémie croissante : lequel de ces signes ECG apparaît en dernier ?
r61-el-o-ab2 | Équilibre acide-base : lequel de ces systèmes réagit le plus vite ? | Équilibre acide-base : lequel de ces systèmes réagit le plus lentement ?
r61-cnst-o-trt1 | Constipation chronique : par laquelle de ces mesures commencer ? | Constipation chronique : laquelle de ces mesures essayer en dernier ?
lot-323-11 | Laquelle de ces études a le niveau de preuve le plus élevé ? | Laquelle de ces études a le niveau de preuve le plus faible ?
r61-anaph-x-ri1 | Anaphylaxie : lequel de ces tableaux est le moins grave ? | Anaphylaxie : lequel de ces tableaux est le plus grave ?
r61-frenf-y-pc2 | Douleur de fracture chez l’enfant : lequel de ces antalgiques est le moins puissant ? | Douleur de fracture chez l’enfant : lequel de ces antalgiques est le plus puissant ?
lot-078-05 | Laquelle de ces drogues illicites est la plus expérimentée en France ? | Laquelle de ces drogues illicites est la moins expérimentée en France ?
r61-adro-i-pre1 | Laquelle de ces drogues les adultes ont-ils le plus essayée ? | Laquelle de ces drogues les adultes ont-ils le moins essayée ?
r61-refr-o-av1 | Lequel de ces âges a l’acuité visuelle la plus basse ? | Lequel de ces âges a l’acuité visuelle la plus haute ?
`.trim().split('\n').filter(Boolean).map((line) => {
  const [id, first, last] = line.split(' | ');
  return [id, [first, last]];
}));
