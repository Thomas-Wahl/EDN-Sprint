"""Item 92 · Déficit moteur et/ou sensitif des membres."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEN = ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr")

LOT = Lot(items=[92], theme={92: "neuro"}, icone={92: "brain"}, etiquette={92: "Déficit des membres"})
C = LOT.cartes.append

C(Carte("dms-topographie", "92-01", "signes", "Démarche topographique", "match", 1,
    "Associez chaque tableau déficitaire à sa topographie lésionnelle.",
    ["Hémiplégie proportionnelle → capsule interne"],
    ["Central", "Périphérique"],
    "Démarche syndromique et topographique",
    "Première étape : distinguer atteinte centrale (syndrome pyramidal : déficit à prédominance distale et sur les extenseurs du membre supérieur, réflexes vifs, Babinski, spasticité ; troubles sensitifs à topographie hémicorporelle ou sous-lésionnelle) et périphérique (aréflexie, amyotrophie, fasciculations, déficit dans un territoire radiculaire, tronculaire ou longueur-dépendant). Puis localiser : cortex (déficit non proportionnel, prédominant face-membre supérieur ou membre inférieur, signes corticaux), capsule interne (hémiplégie proportionnelle pure), tronc cérébral (syndrome alterne), moelle (niveau sensitif, paraplégie ou tétraplégie, troubles sphinctériens), racine, plexus, tronc nerveux, polyneuropathie.",
    CEN, saisie=appariement(("Hémiplégie proportionnelle pure", "Capsule interne"), ("Déficit brachiofacial avec aphasie", "Cortex hémisphérique gauche"), ("Paraplégie avec niveau sensitif", "Moelle épinière"), ("Déficit distal symétrique longueur-dépendant", "Polyneuropathie"))))
C(Carte("dms-complications", "92-02", "complications", "Complications d’un déficit des membres inférieurs", "multi", 1,
    "Quelles complications expose un déficit moteur des deux membres inférieurs ?",
    ["Thrombose, escarres, rétention, chutes, rétractions"],
    ["Décubitus", "Sphincters"],
    "Complications",
    "Un déficit moteur d’un ou des deux membres inférieurs expose à : chutes et traumatismes, maladie thromboembolique veineuse, escarres (surtout si troubles sensitifs), troubles vésicosphinctériens (rétention, infections urinaires) et constipation, rétractions et attitudes vicieuses (équin), douleurs neuropathiques, spasticité, ostéoporose, complications du décubitus, perte d’autonomie, retentissement psychologique. Prévention : mobilisation, kinésithérapie, HBPM, matelas adapté, sondages intermittents.",
    CEN, saisie=multiple("+Thrombose veineuse profonde", "+Escarres", "+Rétention urinaire", "+Chutes", "+Rétraction en équin", "Hypertension intracrânienne")))
C(Carte("dms-examens", "92-03", "imagerie", "Hiérarchiser les examens", "match", 2,
    "Associez chaque tableau déficitaire à l’examen de première intention.",
    ["Déficit brutal hémicorporel → IRM cérébrale en urgence"],
    ["Urgence", "ENMG"],
    "Examens complémentaires",
    "L’examen dépend de la topographie et du mode d’installation. Déficit hémicorporel brutal : imagerie cérébrale en urgence (IRM, sinon scanner) pour un AVC (filière thrombolyse). Paraparésie ou syndrome médullaire : IRM médullaire en urgence (compression). Atteinte périphérique (radiculaire, tronculaire, polyneuropathie) : électroneuromyogramme, complété selon le cas par IRM rachidienne, ponction lombaire, bilan biologique (glycémie, B12, TSH, électrophorèse des protéines, créatinine). Pas d’examen avant un examen clinique soigneux qui fixe la topographie.",
    CEN, saisie=appariement(("Hémiparésie brutale depuis 1 heure", "IRM cérébrale en urgence"), ("Paraparésie avec niveau sensitif", "IRM médullaire en urgence"), ("Paresthésies distales symétriques progressives", "Électroneuromyogramme"))))
C(Carte("dms-alterne", "92-04", "signes", "Syndrome sensitif alterne", "single", 2,
    "Hypoesthésie thermoalgique de l’hémiface droite et de l’hémicorps gauche : lésion ?",
    ["Tronc cérébral droit (Wallenberg)"],
    ["Alterne", "Bulbe"],
    "Syndrome sensitif alterne",
    "Un syndrome sensitif alterne (atteinte de l’hémiface d’un côté et de l’hémicorps de l’autre) signe une lésion du tronc cérébral, du côté de l’atteinte faciale. Exemple : syndrome de Wallenberg (infarctus latéral du bulbe, par dissection vertébrale) : du côté de la lésion, hypoesthésie thermoalgique de l’hémiface (racine descendante du V), syndrome de Claude Bernard-Horner, syndrome cérébelleux, paralysie du voile et de la corde vocale (IX-X), syndrome vestibulaire ; du côté opposé, hypoesthésie thermoalgique de l’hémicorps (faisceau spinothalamique déjà croisé).",
    CEN, saisie=unique("+Tronc cérébral à droite", "Hémisphère cérébral gauche", "Moelle cervicale gauche", "Nerf trijumeau droit isolé")))
C(Carte("dms-signes-associes", "92-05", "signes", "Valeur localisatrice des signes associés", "match", 2,
    "Associez chaque signe associé au déficit à sa valeur localisatrice.",
    ["Aphasie → cortex hémisphérique dominant"],
    ["Cortex", "Moelle"],
    "Signes associés",
    "Signes associés et localisation : aphasie, héminégligence, hémianopsie, crise d’épilepsie (cortex hémisphérique) ; atteinte d’un nerf crânien du côté opposé au déficit des membres (tronc cérébral : syndrome alterne) ; niveau sensitif, troubles sphinctériens, syndrome lésionnel métamérique (moelle) ; douleur radiculaire, abolition d’un réflexe (racine) ; amyotrophie et fasciculations (corne antérieure ou nerf) ; troubles de la déglutition et de la parole (bulbaire).",
    CEN, saisie=appariement(("Aphasie", "Cortex hémisphérique dominant"), ("Paralysie faciale périphérique opposée à l’hémiplégie", "Tronc cérébral"), ("Niveau sensitif thoracique", "Moelle épinière"), ("Douleur radiculaire avec réflexe aboli", "Racine nerveuse"))))
C(Carte("dms-medullaires", "92-06", "maladies", "Syndromes médullaires", "match", 2,
    "Associez chaque syndrome médullaire à sa présentation.",
    ["Brown-Séquard → déficit homolatéral, thermoalgique controlatéral"],
    ["Hémisection", "Cordons postérieurs"],
    "Syndromes médullaires",
    "Syndrome de Brown-Séquard (hémisection médullaire) : du côté de la lésion, déficit moteur et atteinte de la sensibilité profonde (proprioceptive) ; du côté opposé, atteinte de la sensibilité thermoalgique. Syndrome cordonal postérieur : ataxie proprioceptive, Romberg, troubles de la sensibilité profonde (carence en B12 : sclérose combinée de la moelle). Syndrome centromédullaire (syringomyélie) : anesthésie thermoalgique suspendue « en cape », dissociée. Syndrome de l’artère spinale antérieure : paraplégie brutale avec anesthésie thermoalgique et respect de la sensibilité profonde. Compression médullaire : syndrome lésionnel, sous-lésionnel et rachidien.",
    CEN, saisie=appariement(("Brown-Séquard", "Déficit homolatéral, thermoalgique controlatéral"), ("Syndrome cordonal postérieur", "Ataxie proprioceptive avec Romberg"), ("Syringomyélie", "Anesthésie thermoalgique suspendue en cape"), ("Infarctus spinal antérieur", "Paraplégie avec sensibilité profonde respectée"))))
C(Carte("dms-sujet-age", "92-07", "maladies", "Déficit moteur multifactoriel du sujet âgé", "multi", 3,
    "Quels facteurs s’associent souvent chez un sujet âgé ayant une faiblesse des jambes ?",
    ["Myélopathie, neuropathie, lacunes, sarcopénie, iatrogénie"],
    ["Multifactoriel", "Fonte musculaire"],
    "Origine multifactorielle chez le sujet âgé",
    "Chez le sujet âgé, un déficit moteur d’un ou plusieurs membres est souvent multifactoriel : myélopathie cervicarthrosique, canal lombaire étroit, neuropathie périphérique (diabète, carence en B12, alcool), lésions vasculaires cérébrales multiples (état lacunaire), sarcopénie et dénutrition, arthrose, iatrogénie (statines, corticoïdes, neuroleptiques), dysthyroïdie, troubles hydroélectrolytiques (hypokaliémie). Chaque cause, même modeste, compte et peut être corrigée ; l’évaluation gériatrique globale est utile.",
    CEN, saisie=multiple("+Myélopathie cervicarthrosique", "+Neuropathie diabétique", "+Sarcopénie", "+Hypokaliémie sous diurétique", "Sclérose en plaques récente", "Hypercorticisme congénital")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "dms-complications": "edn-092-02-v58",
    "dms-topographie": "lot-092-01",
    "dms-examens": "lot-092-03",
    "dms-alterne": "lot-092-04",
    "dms-signes-associes": "lot-092-05",
    "dms-medullaires": "lot-092-06",
    "dms-sujet-age": "lot-092-07"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("dms-v-capsule", "092-01", "mecanismes", "Topographie d’un déficit moteur", "single", 6,
    "Hémiplégie proportionnelle pure, sans trouble sensitif ni aphasie. Lésion ?",
    ["Capsule interne"],
    ["Profond", "Faisceau", "Lacune"],
    "Proportionnelle",
    "Démarche topographique : hémiplégie proportionnelle (face, bras, jambe) pure : capsule interne (lacune) ; non proportionnelle avec aphasie : cortex ; syndrome alterne : tronc cérébral ; paraplégie avec niveau sensitif : moelle ; déficit distal symétrique aréflexique : polyneuropathie.",
    CEN, saisie=unique("+Capsule interne", "Cortex frontal", "Moelle cervicale", "Nerf périphérique")))
C(Carte("dms-v-compl", "092-02", "complications", "Complications d’un déficit des membres inférieurs", "truefalse", 6,
    "Complications d’un déficit moteur des membres inférieurs : vrai ou faux ?",
    ["Thrombose, escarres, rétention"],
    ["Veines", "Peau", "Vessie"],
    "Prévenir",
    "Complications : thrombose veineuse profonde et embolie pulmonaire, escarres (en quelques heures), rétention urinaire et infections, constipation, chutes, rétractions et attitudes vicieuses, douleurs, dépression. Prévention : anticoagulation, nursing, mobilisation, sondage si besoin.",
    CEN, saisie=vrai_faux("V Une paraplégie expose à la thrombose veineuse | Une paraplégie protège de la thrombose veineuse",
                          "V La rétention urinaire est fréquente | La rétention urinaire est exceptionnelle",
                          "F Les escarres apparaissent après des semaines | Les escarres peuvent apparaître en quelques heures")))
C(Carte("dms-v-aphasie", "092-05", "signes", "Valeur localisatrice des signes associés", "single", 6,
    "Déficit moteur avec aphasie chez un droitier : hémisphère atteint ?",
    ["Gauche"],
    ["Dominant", "Langage", "Broca"],
    "Cortex",
    "Signes associés localisateurs : aphasie (cortex de l’hémisphère dominant, gauche chez le droitier), négligence (hémisphère droit), hémianopsie latérale homonyme (voies optiques rétrochiasmatiques), atteinte des nerfs crâniens controlatérale (tronc cérébral), niveau sensitif (moelle).",
    CEN, saisie=unique("+Gauche", "Droit", "Cervelet", "Tronc cérébral")))
C(Carte("dms-v-brown", "092-06", "maladies", "Syndromes médullaires", "single", 6,
    "Déficit moteur droit et perte de la sensibilité thermoalgique gauche ?",
    ["Syndrome de Brown-Séquard"],
    ["Hémisection", "Croisé", "Moelle"],
    "Dissocié",
    "Syndromes médullaires : Brown-Séquard (hémisection : déficit moteur et proprioceptif homolatéral, thermoalgique controlatéral), syndrome centromédullaire (suspendu, thermoalgique), cordonal postérieur (ataxie proprioceptive), médullaire antérieur (moteur et thermoalgique, proprioception épargnée), queue de cheval (périphérique).",
    CEN, saisie=unique("+Syndrome de Brown-Séquard", "Syndrome médullaire antérieur", "Syndrome cordonal postérieur", "Syndrome de la queue de cheval")))
C(Carte("dms-w-exam", "092-03", "imagerie", "Examens d’un déficit de membre", "single", 6,
    "Déficit sensitivomoteur d’un membre, topographie radiculaire : examen d’imagerie ?",
    ["IRM rachidienne"],
    ["Racine", "Compression", "Hernie"],
    "Niveau lésionnel",
    "Hiérarchiser selon la topographie : déficit central brutal → IRM cérébrale en urgence ; radiculaire → IRM rachidienne (scanner si IRM impossible) ; tronculaire ou polyneuropathie → ENMG ; myopathie → CPK et ENMG.",
    CEN, saisie=unique("+IRM rachidienne", "IRM cérébrale", "Électroencéphalogramme", "Échographie des parties molles du membre")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("dms-z-to1", "092-01", "signes", "Démarche syndromique", "order", 5,
    "Déficit moteur des membres : ordre de la démarche diagnostique ?",
    ["Central ou périphérique", "Topographie du déficit", "Niveau lésionnel"],
    ["Syndrome", "Répartition", "Localisation"],
    "Démarche",
    "Première étape : distinguer atteinte centrale (syndrome pyramidal) et périphérique ; puis analyser la topographie (hémi-, para-, tétra-, territoire radiculaire ou tronculaire) ; enfin déduire le niveau lésionnel.",
    CEN, saisie=ordre("Distinguer central et périphérique", "Analyser la topographie du déficit", "Déduire le niveau lésionnel")))
C(Carte("dms-z-to2", "092-01", "signes", "Déficit pyramidal", "truefalse", 5,
    "Déficit moteur central : vrai ou faux ?",
    ["Vrai"],
    ["Extenseurs", "Face", "Cortex"],
    "Topographie",
    "Le déficit pyramidal prédomine sur les extenseurs du membre supérieur et les fléchisseurs du membre inférieur ; un déficit prédominant face-membre supérieur évoque une lésion corticale sylvienne ; une hémiplégie proportionnelle pure évoque la capsule interne.",
    CEN, saisie=vrai_faux("V Il prédomine sur les extenseurs du membre supérieur | Il prédomine sur les fléchisseurs du membre supérieur",
                          "V Un déficit brachiofacial évoque une lésion corticale | Un déficit brachiofacial évoque une lésion médullaire",
                          "V Une hémiplégie proportionnelle évoque la capsule interne | Une hémiplégie proportionnelle évoque un nerf périphérique")))
C(Carte("dms-z-to3", "092-01", "signes", "Niveau médullaire", "single", 5,
    "Paraplégie avec niveau sensitif thoracique : topographie lésionnelle ?",
    ["Moelle dorsale"],
    ["Niveau", "Sensibilité", "Deux membres"],
    "Topographie",
    "Une paraplégie avec niveau sensitif et troubles sphinctériens évoque une lésion médullaire au-dessus du niveau ; une tétraplégie évoque la moelle cervicale.",
    CEN, saisie=unique("+Moelle dorsale", "Capsule interne", "Cortex frontal", "Nerf sciatique poplité externe")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("dms-u-alt", "092-05", "signes", "Syndrome alterne", "single", 5,
    "Paralysie faciale droite et hémiplégie gauche : localisation ?",
    ["Tronc cérébral"],
    ["Alterne", "Nerf crânien", "Controlatéral"],
    "Valeur localisatrice",
    "Une atteinte d’un nerf crânien du côté opposé au déficit des membres (syndrome alterne) localise la lésion dans le tronc cérébral, du côté du nerf crânien atteint.",
    CEN, saisie=unique("+Tronc cérébral", "Capsule interne", "Moelle cervicale", "Cortex frontal")))
C(Carte("dms-u-hlh", "092-05", "signes", "Hémianopsie et déficit", "single", 5,
    "Hémiplégie droite avec hémianopsie latérale homonyme droite : localisation ?",
    ["Hémisphère gauche"],
    ["Voies optiques", "Rétrochiasmatique", "Controlatéral"],
    "Signes associés",
    "Une hémianopsie latérale homonyme traduit une atteinte des voies optiques rétrochiasmatiques ; associée à un déficit du même côté, elle localise la lésion dans l’hémisphère controlatéral. Un syndrome lésionnel métamérique localise une atteinte médullaire.",
    CEN, saisie=unique("+Hémisphère gauche", "Hémisphère droit", "Moelle cervicale haute", "Chiasma optique")))
C(Carte("dms-u-ex1", "092-03", "imagerie", "Hiérarchie des examens", "truefalse", 5,
    "Déficit moteur d’un membre : vrai ou faux ?",
    ["Clinique d’abord, examen selon topographie"],
    ["Localisation", "Installation", "IRM"],
    "Hiérarchie",
    "Pas d’examen avant un examen clinique soigneux qui fixe la topographie ; l’examen dépend de la topographie (IRM cérébrale ou médullaire, ENMG si atteinte périphérique) et du mode d’installation ; scanner si IRM impossible.",
    CEN, saisie=vrai_faux("V L’examen clinique fixe d’abord la topographie | L’imagerie précède l’examen clinique",
                          "V Le choix de l’examen dépend du mode d’installation | Le mode d’installation est sans intérêt",
                          "V Le scanner remplace l’IRM si elle est impossible | Le scanner est contre-indiqué en neurologie")))
C(Carte("dms-u-ex2", "092-03", "imagerie", "Atteinte périphérique", "single", 5,
    "Déficit d’un membre de topographie tronculaire : examen de référence ?",
    ["Électroneuromyogramme"],
    ["Nerf", "Conduction", "Périphérique"],
    "Atteinte périphérique",
    "Une atteinte périphérique (tronculaire, plexique, radiculaire) s’explore par l’électroneuromyogramme ; une atteinte centrale par l’IRM.",
    CEN, saisie=unique("+Électroneuromyogramme", "Électroencéphalogramme", "IRM cérébrale", "Ponction lombaire")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("dms-e-esc1", "092-02", "complications", "Escarres : facteur aggravant", "single", 4,
    "Déficit moteur des membres inférieurs : facteur majorant le risque d’escarres ?",
    ["Troubles sensitifs"],
    ["Appui", "Immobilité", "Peau"],
    "Facteur",
    "Un déficit moteur d’un ou des deux membres inférieurs expose aux escarres (surtout si troubles sensitifs), à la maladie thromboembolique, aux troubles vésicosphinctériens, aux chutes et aux rétractions.",
    CEN, saisie=unique("+Troubles sensitifs", "Spasticité", "Âge jeune", "Hypertension")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("dms-n-bs1", "092-06", "signes", "Syndrome de Brown-Séquard", "single", 4,
    "Hémisection médullaire : atteinte thermoalgique ?",
    ["Côté opposé"],
    ["Spinothalamique", "Croisement"],
    "Côté",
    "Syndrome de Brown-Séquard (hémisection médullaire) : déficit moteur et proprioceptif du côté de la lésion, atteinte thermoalgique du côté opposé. Autres syndromes : compression médullaire, sclérose combinée de la moelle (B12 : cordons postérieurs et pyramidal), syndrome de la queue de cheval (périphérique).",
    CEN, saisie=unique("+Côté opposé", "Même côté", "Bilatérale", "Absente")))
C(Carte("dms-n-bs2", "092-06", "signes", "Sclérose combinée", "single", 5,
    "Ataxie proprioceptive et syndrome pyramidal, macrocytose : diagnostic ?",
    ["Sclérose combinée de la moelle"],
    ["B12", "Cordons postérieurs"],
    "Diagnostic",
    "La sclérose combinée de la moelle (carence en B12) associe atteinte des cordons postérieurs (ataxie proprioceptive) et du faisceau pyramidal.",
    CEN, saisie=unique("+Sclérose combinée de la moelle", "SLA", "Syringomyélie", "SEP")))
C(Carte("dms-n-bs3", "092-06", "signes", "Queue de cheval", "single", 4,
    "Syndrome de la queue de cheval : type d’atteinte ?",
    ["Périphérique"],
    ["Racines", "Selle"],
    "Type",
    "Le syndrome de la queue de cheval est une atteinte radiculaire (périphérique) : déficit flasque, aréflexie, anesthésie en selle, troubles sphinctériens.",
    CEN, saisie=unique("+Périphérique", "Centrale pyramidale", "Cérébelleuse", "Extrapyramidale")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("dmot-m-age1", "092-07", "etiologies", "Déficit moteur du sujet âgé", "multiple", 5,
    "Sujet âgé, faiblesse des membres : causes souvent intriquées ?",
    ["Lésions vasculaires multiples", "Canal lombaire étroit", "Myélopathie cervicarthrosique", "Sarcopénie"],
    ["Multifactoriel", "Gériatrique"],
    "Causes",
    "Chez le sujet âgé, un déficit moteur d’un ou plusieurs membres est souvent multifactoriel : lésions vasculaires cérébrales multiples (état lacunaire), myélopathie cervicarthrosique, canal lombaire étroit, neuropathie, sarcopénie, iatrogénie ; l’évaluation gériatrique globale est utile.",
    CEN, saisie=multiple("+Lésions vasculaires multiples", "+Canal lombaire étroit", "+Myélopathie cervicarthrosique", "+Sarcopénie", "Myasthénie néonatale", "Poliomyélite aiguë")))
C(Carte("dmot-m-alt1", "092-04", "signes", "Syndrome sensitif alterne", "single", 5,
    "Hypoesthésie thermoalgique de l’hémiface gauche et de l’hémicorps droit : lésion ?",
    ["Bulbe latéral gauche"],
    ["Wallenberg", "Alterne"],
    "Localisation",
    "Un syndrome sensitif alterne (hémiface d’un côté, hémicorps de l’autre) signe une lésion du tronc cérébral : infarctus latéral du bulbe (Wallenberg) homolatéral à l’atteinte faciale (noyau du V), le faisceau spinothalamique déjà croisé donnant l’atteinte controlatérale du corps ; syndrome de Claude Bernard-Horner homolatéral.",
    CEN, saisie=unique("+Bulbe latéral gauche", "Capsule interne droite", "Thalamus gauche", "Moelle cervicale droite")))
C(Carte("dmot-m-alt2", "092-04", "signes", "Wallenberg", "multiple", 5,
    "Syndrome de Wallenberg : signes homolatéraux ?",
    ["Claude Bernard-Horner", "Hypoesthésie de l’hémiface", "Syndrome cérébelleux"],
    ["Bulbe", "Vertébrale"],
    "Signes",
    "Wallenberg homolatéral : Claude Bernard-Horner, hypoesthésie thermoalgique de l’hémiface, syndrome cérébelleux, troubles de la déglutition (IX, X), vestibulaire ; controlatéral : hypoesthésie thermoalgique de l’hémicorps.",
    CEN, saisie=multiple("+Claude Bernard-Horner", "+Hypoesthésie de l’hémiface", "+Syndrome cérébelleux", "Hémiplégie homolatérale", "Aphasie")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("dms-c-loc1", "092-05", "signes", "Signes localisateurs", "match", 3,
    "Signe associé au déficit et localisation : appariez.",
    ["Appariement"],
    ["Topographie", "Neurologie"],
    "Localisation",
    "Hémianopsie latérale homonyme : voies optiques rétrochiasmatiques (hémisphère). Nerf crânien du côté opposé au déficit des membres : tronc cérébral. Syndrome lésionnel métamérique : moelle. Aphasie : hémisphère dominant.",
    CEN, saisie=appariement(("Hémianopsie latérale homonyme", "Voies rétrochiasmatiques"), ("Atteinte d’un nerf crânien controlatérale", "Tronc cérébral"), ("Syndrome lésionnel métamérique", "Moelle"), ("Aphasie", "Hémisphère dominant"))))
C(Carte("dms-c-loc3", "092-05", "signes", "Syndrome lésionnel médullaire", "unique", 3,
    "Syndrome lésionnel métamérique : signification ?",
    ["Niveau médullaire"],
    ["Moelle", "Segment"],
    "Localisation",
    "Un syndrome lésionnel métamérique (douleur radiculaire, amyotrophie, aréflexie segmentaire) localise une atteinte médullaire à ce niveau, au-dessus du syndrome sous-lésionnel.",
    CEN, saisie=unique("+Niveau médullaire", "Lésion corticale", "Lésion du plexus", "Atteinte musculaire")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("dms-q2-cpl1", "092-02", "complications", "Complications d’un déficit des membres inférieurs", "multiple", 2,
    "Paraplégie récente : complications à prévenir ?",
    ["Escarres", "Thrombose veineuse", "Attitudes vicieuses", "Rétention urinaire"],
    ["Paralysie", "Décubitus"],
    "Prévention",
    "Complications du décubitus : escarres (matelas adapté, changements de position), thrombose veineuse, pneumopathie, rétention urinaire, constipation ; attitudes vicieuses (rétractions), douleurs neuropathiques, perte d’autonomie, retentissement psychologique.",
    CEN, saisie=multiple("+Escarres", "+Thrombose veineuse", "+Attitudes vicieuses", "+Rétention urinaire", "Hypertension intracrânienne", "Polyglobulie")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("dms-u2-med1", "092-06", "signes", "Syndromes médullaires", "match", 3,
    "Associer chaque syndrome médullaire à son tableau.",
    ["Appariement"],
    ["Moelle", "Déficit"],
    "Topographie",
    "Hémisection médullaire (Brown-Séquard) : déficit moteur et proprioceptif homolatéral, thermo-algique controlatéral. Sclérose combinée de la moelle (carence en B12) : atteinte cordonale postérieure et du faisceau pyramidal. Compression médullaire : niveau sensitif, syndrome lésionnel et sous-lésionnel, troubles sphinctériens. Le syndrome de la queue de cheval est une atteinte radiculaire.",
    CEN, saisie=appariement(("Brown-Séquard", "Thermo-algique controlatéral"), ("Carence en B12", "Cordons postérieurs et pyramidal"), ("Syringomyélie", "Suspendu thermo-algique"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("dms-x2-alt1", "092-04", "signes", "Syndrome sensitif alterne", "unique", 3,
    "Hémiface d’un côté, corps de l’autre : lésion ?",
    ["Tronc cérébral"],
    ["Sensibilité", "Localisation"],
    "Alterne",
    "Un syndrome sensitif alterne (atteinte de l’hémiface d’un côté, du corps de l’autre) localise la lésion au tronc cérébral, du côté de l’atteinte faciale : noyau du V homolatéral, faisceau spinothalamique déjà croisé donnant l’atteinte controlatérale du corps. Exemple : syndrome de Wallenberg par dissection vertébrale.",
    CEN, saisie=unique("+Tronc cérébral", "Moelle cervicale haute", "Cortex pariétal", "Nerf trijumeau périphérique")))
C(Carte("dms-x2-age1", "092-07", "etiologies", "Déficit moteur multifactoriel du sujet âgé", "multiple", 2,
    "Déficit moteur du sujet âgé : facteurs souvent associés ?",
    ["État lacunaire", "Troubles hydroélectrolytiques", "Myélopathie cervicarthrosique"],
    ["Gériatrie", "Motricité"],
    "Multifactoriel",
    "Chez le sujet âgé, un déficit moteur d’un ou plusieurs membres est souvent multifactoriel : état lacunaire, myélopathie cervicarthrosique, neuropathie, sarcopénie, troubles hydroélectrolytiques, iatrogénie, dénutrition ; l’évaluation gériatrique globale est utile.",
    CEN, saisie=multiple("+État lacunaire", "+Troubles hydroélectrolytiques", "+Myélopathie cervicarthrosique", "Myasthénie néonatale", "Syndrome du canal carpien")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("dms-z2-cpl1", "092-02", "complications", "Prévention des complications d’une paraplégie", "multiple", 2,
    "Déficit moteur des membres inférieurs : mesures préventives ?",
    ["Matelas adapté", "Anticoagulation préventive", "Sondages intermittents"],
    ["Paraplégie", "Décubitus"],
    "Prévention",
    "Complications du décubitus et du déficit : thrombose veineuse, escarres, rétention urinaire, constipation, rétractions, douleurs neuropathiques, perte d’autonomie, chutes. Prévention : anticoagulation préventive, matelas adapté, retournements, sondages intermittents, kinésithérapie.",
    CEN, saisie=multiple("+Matelas adapté", "+Anticoagulation préventive", "+Sondages intermittents", "Sonde à demeure prolongée de routine", "Repos strict au lit")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("dms-d3-wall1", "092-04", "signes", "Syndrome sensitif alterne", "unique", 3,
    "Syndrome sensitif alterne : mécanisme de l’atteinte controlatérale du corps ?",
    ["Faisceau spinothalamique déjà croisé"],
    ["Tronc cérébral", "Sensibilité"],
    "Mécanisme",
    "Un syndrome sensitif alterne (atteinte de l’hémiface d’un côté et de l’hémicorps de l’autre) localise la lésion au tronc cérébral : racine descendante du V homolatéral à l’atteinte faciale, du côté de la lésion, et le faisceau spinothalamique déjà croisé donnant l’atteinte controlatérale du corps (syndrome de Wallenberg).",
    CEN, saisie=unique("+Faisceau spinothalamique déjà croisé", "Décussation des pyramides", "Atteinte du cortex pariétal", "Lésion du ganglion de Gasser dans le cavum de Meckel")))
C(Carte("dms-d3-ag1", "092-07", "etiologies", "Déficit du sujet âgé : multifactoriel", "multiple", 2,
    "Sujet âgé, faiblesse de plusieurs membres : causes souvent intriquées ?",
    ["État lacunaire", "Myélopathie cervicarthrosique", "Carence en B12"],
    ["Sujet âgé", "Faiblesse"],
    "Causes",
    "Chez le sujet âgé, un déficit moteur d’un ou plusieurs membres est souvent multifactoriel : état lacunaire, myélopathie cervicarthrosique, neuropathie, sarcopénie, carence en B12, iatrogénie (une cause médicamenteuse peut être corrigée), dénutrition ; l’évaluation gériatrique globale est utile.",
    CEN, saisie=multiple("+État lacunaire", "+Myélopathie cervicarthrosique", "+Carence en B12", "Sclérose en plaques débutante", "Myasthénie néonatale")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("dms-g3-vesi1", "092-02", "complications", "Paraplégie : vessie neurologique", "multiple", 3,
    "Atteinte médullaire : complications urinaires à prévenir ?",
    ["Rétention urinaire", "Infections urinaires récidivantes", "Lithiase urinaire"],
    ["Moelle", "Vessie"],
    "Pelvien",
    "Déficit moteur des membres inférieurs d’origine médullaire : complications : thrombose veineuse, escarres, rétractions et ostéomes, rétention urinaire puis vessie neurologique (infections, lithiases, reflux, insuffisance rénale), constipation, hyperréflexie autonome (lésion haute), dénutrition ; prévention : sondages intermittents, kinésithérapie, anticoagulation préventive.",
    CEN, saisie=multiple("+Rétention urinaire", "+Infections urinaires récidivantes", "+Lithiase urinaire", "Incontinence urinaire d’effort", "Polyurie osmotique")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("dms-j3-alt1", "092-04", "mecanismes", "Syndrome sensitif alterne", "truefalse", 3,
    "Syndrome sensitif alterne : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bulbe", "Sensibilité"],
    "Alterne",
    "Syndrome sensitif alterne (Wallenberg) : atteinte de l’hémiface du côté de la lésion (racine descendante du V homolatéral) et du corps de l’autre côté (faisceau spinothalamique déjà croisé) ; il localise au tronc cérébral ; associés : paralysie du voile et de la corde vocale, Claude Bernard-Horner homolatéral.",
    CEN, saisie=vrai_faux("V Hémiface atteinte du côté de la lésion | Hémiface atteinte du côté opposé", "V Localise la lésion au tronc cérébral | Localise la lésion au cortex", "F Horner controlatéral dans le Wallenberg | Horner homolatéral dans le Wallenberg")))
C(Carte("dms-j3-age1", "092-07", "etiologies", "Déficit moteur du sujet âgé", "truefalse", 2,
    "Déficit moteur chez le sujet âgé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Âgé", "Membres"],
    "Multifactoriel",
    "Chez le sujet âgé, un déficit moteur d’un ou plusieurs membres est souvent multifactoriel : lésions vasculaires cérébrales multiples, canal lombaire étroit, myélopathie cervicarthrosique, neuropathie, dénutrition et sarcopénie, médicaments ; une cause médicamenteuse peut être corrigée, même modeste ; l’évaluation gériatrique globale est utile.",
    CEN, saisie=vrai_faux("V Souvent multifactoriel | Cause unique en règle", "V Évaluation gériatrique utile | Évaluation gériatrique inutile", "F Dénutrition sans rôle | Dénutrition pouvant contribuer")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("dms-l3-cpl1", "092-02", "complications", "Déficit des membres inférieurs : complications", "multiple", 2,
    "Déficit moteur des membres inférieurs : complications ?",
    ["Escarres", "Embolie pulmonaire", "Troubles vésicosphinctériens"],
    ["Jambes", "Décubitus"],
    "Complications",
    "Complications d’un déficit moteur des membres inférieurs (médullaire en particulier) : complications du décubitus (escarres surtout si troubles sensitifs, thrombose veineuse et embolie pulmonaire, rétractions), troubles vésicosphinctériens, douleurs neuropathiques, chutes, perte d’autonomie ; prévention : changements de position, mobilisation, anticoagulation préventive.",
    CEN, saisie=multiple("+Escarres", "+Embolie pulmonaire", "+Troubles vésicosphinctériens", "Hypertension intracrânienne", "Cataracte")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("dms-o3-cpl1", "092-02", "complications", "Paraplégie : complications", "match", 2,
    "Associer chaque complication d’un déficit des membres inférieurs à sa prévention",
    ["Appariement"],
    ["Paraplégie", "Prévention"],
    "Complications",
    "Complications d’un déficit moteur des membres inférieurs d’origine médullaire : escarres (changements de position, matelas adapté), thrombose veineuse (anticoagulation préventive), vessie neurologique (sondages intermittents), constipation, attitudes vicieuses et rétractions (kinésithérapie, positionnement), spasticité, douleurs neuropathiques, perte d’autonomie, ostéoporose.",
    CEN, saisie=appariement(("Escarres", "Changements de position"), ("Thrombose veineuse", "Anticoagulation préventive"), ("Vessie neurologique", "Autosondages intermittents"), ("Attitudes vicieuses", "Kinésithérapie et positionnement"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("dms-q3-lt1", "092-02", "complications", "Paraplégie : complications au long cours", "multiple", 2,
    "Déficit médullaire des membres inférieurs : complications au long cours ?",
    ["Douleurs neuropathiques", "Spasticité", "Ostéoporose sous-lésionnelle", "Perte d’autonomie"],
    ["Moelle", "Jambes"],
    "Complications",
    "Complications d’un déficit moteur des membres inférieurs d’origine médullaire : complications du décubitus (escarres, thrombose veineuse), urinaires (rétention, infections, lithiase), digestives (constipation), spasticité, rétractions, ostéoporose sous-lésionnelle, douleurs neuropathiques, perte d’autonomie, dépression.",
    CEN, saisie=multiple("+Douleurs neuropathiques", "+Spasticité", "+Ostéoporose sous-lésionnelle", "+Perte d’autonomie", "Hyperthyroïdie", "Hypotension intracrânienne")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-092-01", "092-03", "biologie", "Déficit d’un membre", "unique", 5,
    "ENMG trop précoce après une lésion nerveuse : quel délai attendre pour la dénervation ?",
    ["3 semaines"],
    ["Fibrillations au repos", "Dégénérescence axonale"],
    "Échéance",
    "Les signes de dénervation active apparaissent 2 à 3 semaines après la lésion axonale.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+3 semaines", "24 heures", "3 mois", "1 an")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-092-02", "092-01", "signes", "Déficit moteur", "unique", 4,
    "Déficit proximal des membres, réflexes conservés, sans trouble sensitif : quel niveau ?",
    ["Muscle"],
    ["Signe du tabouret", "CPK"],
    "Sémiologie",
    "Syndrome myogène : proximal, symétrique, sans signe sensitif.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Muscle", "Corne antérieure", "Racine", "Capsule interne")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-092-03", "092-06", "signes", "Syndromes médullaires", "unique", 6,
    "Infarctus de l’artère spinale antérieure : quelle sensibilité est épargnée ?",
    ["Proprioceptive"],
    ["Cordons postérieurs", "Paraplégie brutale"],
    "Anatomie",
    "Moteur et thermoalgésique sont touchés ; tact fin et position restent intacts.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Proprioceptive", "Thermique", "Douloureuse", "Thermoalgésique")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-092-04", "092-01", "signes", "Déficit moteur", "unique", 6,
    "Faiblesse fluctuante, pire le soir, avec ptosis : où est la lésion ?",
    ["Jonction neuromusculaire"],
    ["Réflexes normaux", "Pas de trouble sensitif"],
    "Sémiologie",
    "C’est la myasthénie.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Jonction neuromusculaire", "Cortex moteur", "Racine", "Corne antérieure")))
C(Carte("v70-092-05", "092-03", "imagerie", "Déficit moteur", "unique", 7,
    "Déficit des quatre membres et cou douloureux : quelle imagerie ?",
    ["IRM cervicale"],
    ["Moelle haute", "Myélopathie ou trauma"],
    "Repère",
    "Le niveau à explorer se déduit du territoire atteint.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+IRM cervicale", "IRM lombaire", "Scanner thoracique", "IRM du bassin")))
C(Carte("v70-092-06", "092-05", "signes", "Signes localisateurs", "unique", 6,
    "Déficit droit et regard dévié vers la gauche : quelle lésion ?",
    ["Hémisphère gauche"],
    ["« Il regarde sa lésion »", "Déviation conjuguée"],
    "Sémiologie",
    "Dans le pont, les yeux regardent l’hémiplégie.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Hémisphère gauche", "Hémisphère droit", "Protubérance gauche", "Moelle cervicale")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-092-07", "092-03", "biologie", "Déficit moteur et sensitif", "unique", 7,
    "Neuropathie axonale : quel dosage nutritionnel prescrire en priorité ?",
    ["Vitamine B12"],
    ["Acide méthylmalonique si doute", "Homocystéine"],
    "Biologie",
    "Glycémie, fonction rénale, TSH et électrophorèse complètent.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Vitamine B12", "Vitamine D", "Vitamine C", "Vitamine K")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-092-08", "092-01", "signes", "Déficit moteur", "unique", 7,
    "Déficit distal des quatre membres, réflexes abolis : quel siège ?",
    ["Nerf périphérique"],
    ["Longueur-dépendant", "Paresthésies"],
    "Anatomie",
    "Polyneuropathie.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Nerf périphérique", "Cortex", "Moelle cervicale", "Tronc cérébral")))
C(Carte("v70-092-09", "092-01", "signes", "Déficit moteur", "unique", 7,
    "Tétraplégie avec face indemne : quel siège ?",
    ["Moelle cervicale"],
    ["Au-dessus de C5 : respiration menacée", "Sphincters"],
    "Anatomie",
    "Atteinte des bras et des jambes.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Moelle cervicale", "Protubérance", "Capsule interne", "Queue de cheval")))
C(Carte("v70-092-10", "092-05", "signes", "Déficit moteur", "unique", 7,
    "Paralysie du III et hémiplégie opposée : quel nom ?",
    ["Syndrome de Weber"],
    ["Mésencéphale", "Croisé"],
    "Sémiologie",
    "Atteinte alterne.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Syndrome de Weber", "Syndrome de Wallenberg", "Syndrome de Gerstmann", "Syndrome de Horner")))
C(Carte("v70-092-11", "092-06", "maladies", "Syndromes médullaires", "unique", 7,
    "Syndrome cordonal postérieur : quelle sensibilité disparaît ?",
    ["Vibratoire"],
    ["Diapason, sens de position", "Signe de Romberg"],
    "Diagnostic",
    "Tabès, carence en B12.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Vibratoire", "Thermique", "Douloureuse", "Viscérale")))
C(Carte("v70-092-12", "092-06", "maladies", "Syndromes médullaires", "unique", 7,
    "Atteinte de la corne antérieure : quel signe musculaire visible ?",
    ["Fasciculations"],
    ["Amyotrophie", "Réflexes abolis"],
    "Diagnostic",
    "Poliomyélite, SLA.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Fasciculations", "Tremblement", "Clonus", "Myotonie")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-092-13", "092-07", "signes", "Déficit moteur", "unique", 7,
    "Fasciculations, amyotrophie et réflexes vifs dans le même membre : quelle maladie ?",
    ["SLA"],
    ["Pas de trouble sensitif", "EMG"],
    "Sémiologie",
    "Premier et second motoneurones.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+SLA", "Myasthénie", "Polynévrite", "Dermatomyosite")))
C(Carte("v71-092-01", "092-06", "maladies", "Moitié de moelle", "unique", 6,
    "Quel syndrome résulte d’une section d’une moitié de la moelle ?",
    ["Brown-Séquard"],
    ["Force d’un côté, douleur de l’autre", "Coup de couteau"],
    "Syndrome",
    "Les fibres de la douleur croisent dans la moelle, les fibres motrices dans le bulbe.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Brown-Séquard", "Queue de cheval", "Wallenberg", "Millard-Gubler")))
C(Carte("v71-092-02", "092-06", "maladies", "Cordons et macrocytose", "unique", 6,
    "Quelle maladie de la moelle vient d’un manque de vitamine B12 ?",
    ["Sclérose combinée"],
    ["Ataxie, Babinski", "VGM haut"],
    "Maladie",
    "Le protoxyde d’azote récréatif en est une cause actuelle.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Sclérose combinée", "Sclérose en plaques", "Syringomyélie", "SLA")))
C(Carte("v71-092-03", "092-06", "signes", "Moelle sans artère", "unique", 8,
    "Infarctus antérieur de la moelle : quelle sensibilité reste intacte ?",
    ["Proprioceptive"],
    ["Cordons postérieurs", "Chirurgie de l’aorte"],
    "Sensibilité",
    "Le patient sent la position de son orteil mais pas la piqûre.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Proprioceptive", "Thermique", "Douloureuse", "Toutes disparaissent")))
C(Carte("v71-092-04", "092-06", "signes", "Diapason muet", "unique", 5,
    "Quel mode sensitif teste le diapason dans une atteinte des cordons postérieurs ?",
    ["Vibratoire"],
    ["Malléole", "Romberg"],
    "Sensibilité",
    "L’ataxie augmente les yeux fermés.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Vibratoire", "Thermique", "Douloureux", "Gustatif")))
C(Carte("v71-092-05", "092-06", "signes", "Racines du bas", "unique", 4,
    "Queue de cheval comprimée : quelle nature a le déficit ?",
    ["Périphérique"],
    ["Racines sous L2", "Réflexes abolis"],
    "Nature",
    "Troubles sphinctériens et anesthésie en selle : bloc en urgence.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Périphérique", "Central", "Cérébelleux", "Musculaire")))
C(Carte("v71-092-06", "092-06", "signes", "Muscles qui frémissent", "unique", 4,
    "Quel mouvement sous la peau trahit une souffrance de la corne antérieure ?",
    ["Fasciculations"],
    ["Amyotrophie", "SLA"],
    "Signe",
    "Isolées et sans déficit, elles sont le plus souvent bénignes.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Fasciculations", "Tremblement", "Myoclonies", "Dystonie")))
C(Carte("v71-092-07", "092-01", "signes", "Fatigue du soir", "unique", 4,
    "Où est la lésion d’une faiblesse qui varie au cours de la journée ?",
    ["Jonction neuromusculaire"],
    ["Ptosis, diplopie", "Repos qui améliore"],
    "Siège",
    "Myasthénie d’abord ; Lambert-Eaton et botulisme ensuite.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Jonction neuromusculaire", "Muscle", "Racine", "Cortex moteur")))
C(Carte("v71-092-08", "092-01", "signes", "Escalier et chignon", "unique", 4,
    "Quel siège évoque un déficit des épaules et hanches avec réflexes présents ?",
    ["Muscle"],
    ["CPK", "Signe du tabouret"],
    "Siège",
    "Pas de trouble de la sensibilité.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Muscle", "Nerf périphérique", "Moelle", "Racine")))
C(Carte("v71-092-09", "092-01", "signes", "Bouts des membres", "unique", 4,
    "Où est la lésion d’une faiblesse des pieds avec réflexes achilléens absents ?",
    ["Nerf périphérique"],
    ["Chaussettes et gants", "ENMG"],
    "Siège",
    "Alcool et diabète sont les causes les plus fréquentes.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Nerf périphérique", "Muscle", "Cortex", "Cervelet")))
C(Carte("v71-092-10", "092-03", "imagerie", "Une racine en cause", "unique", 3,
    "Douleur et faiblesse suivant une seule racine : quelle image demander ?",
    ["IRM rachidienne"],
    ["Hernie ou tumeur", "Urgente si déficit récent"],
    "Image",
    "Le scanner rend service si l’IRM est impossible.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+IRM rachidienne", "IRM cérébrale", "Échographie du nerf", "Radiographie du membre")))
C(Carte("v71-092-11", "092-03", "biologie", "Trouver où le nerf souffre", "unique", 3,
    "Atteinte d’un seul tronc nerveux : quel examen situe la lésion ?",
    ["Électroneuromyogramme"],
    ["Bloc de conduction", "Au coude ou au poignet"],
    "Examen",
    "L’échographie du nerf complète parfois.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Électroneuromyogramme", "Électroencéphalogramme", "Potentiels évoqués visuels", "Biopsie du muscle")))
C(Carte("v71-092-12", "092-03", "biologie", "Trop tôt pour conclure", "unique", 5,
    "Fibrillations à l’aiguille : combien de temps après la lésion apparaissent-elles ?",
    ["3 semaines"],
    ["Dégénérescence wallérienne", "Refaire l’examen"],
    "Délai",
    "La conduction distale disparaît, elle, en une dizaine de jours.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+3 semaines", "3 heures", "3 jours", "3 mois")))
C(Carte("v71-092-13", "092-03", "biologie", "Fourmis dans les pieds", "unique", 3,
    "Polyneuropathie longueur-dépendante : quelle carence dépister au laboratoire ?",
    ["Vitamine B12"],
    ["Metformine, alcool, végétalisme", "Avec glycémie et créatinine"],
    "Carence",
    "Le protoxyde d’azote l’inactive aussi.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Vitamine B12", "Vitamine C", "Vitamine K", "Vitamine D")))
C(Carte("v71-092-14", "092-06", "signes", "Brown-Séquard", "unique", 4,
    "Lésion d’une moitié de la moelle : de quel côté perd-on chaud et froid ?",
    ["Côté opposé"],
    ["Croisement spinothalamique", "Déficit moteur homolatéral"],
    "Côté",
    "La sensibilité profonde est touchée du côté de la lésion.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Côté opposé", "Même côté", "Des deux côtés", "Aucun côté")))
C(Carte("v71-092-15", "092-03", "imagerie", "Quadriparésie et nuque", "unique", 3,
    "Quadriparésie d’installation récente et mal de nuque : quelle image en urgence ?",
    ["IRM cervicale"],
    ["Moelle comprimée", "Collier si traumatisme"],
    "Image",
    "Une compression médullaire se traite en heures.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+IRM cervicale", "Radiographie lombaire", "Scanner abdominal", "Échographie des carotides")))
C(Carte("v71-092-16", "092-04", "mecanismes", "Croisée dès la moelle", "unique", 3,
    "Quel trajet explique une perte thermoalgique controlatérale dans une lésion bulbaire ?",
    ["Faisceau spinothalamique déjà croisé"],
    ["Décussation à l’étage médullaire", "Hémicorps opposé"],
    "Trajet",
    "La voie de la douleur change de côté dès son entrée médullaire.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Faisceau spinothalamique déjà croisé", "Cordons postérieurs non croisés", "Faisceau pyramidal décussé", "Nerf trijumeau périphérique")))
C(Carte("v71-092-17", "092-04", "imagerie", "Un visage et un corps en désaccord", "unique", 3,
    "Sensibilité douloureuse perdue à gauche au visage, à droite au corps : quel siège ?",
    ["Bulbe latéral"],
    ["Artère cérébelleuse postéro-inférieure", "Troubles de la déglutition"],
    "Siège",
    "C’est le syndrome de Wallenberg.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Bulbe latéral", "Thalamus droit", "Moelle cervicale", "Pont ventral")))
C(Carte("v71-092-18", "092-02", "complications", "Il ne sent pas qu’il a mal", "unique", 1,
    "Paraplégique alité : quel déficit associé augmente le plus le risque d’escarre ?",
    ["Troubles sensitifs"],
    ["Appui non ressenti", "Sacrum et talons"],
    "Déficit associé",
    "L’absence de douleur supprime les changements de position spontanés.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Troubles sensitifs", "Troubles du goût", "Troubles auditifs", "Troubles de la parole")))
C(Carte("v71-092-19", "092-05", "maladies", "Un pied du mésencéphale", "unique", 7,
    "Ptosis et mydriase à droite, hémiplégie à gauche : quel syndrome alterne ?",
    ["Un syndrome de Weber"],
    ["Pédoncule cérébral", "Tronc cérébral"],
    "Syndrome",
    "La lésion siège du côté du nerf crânien atteint.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Un syndrome de Weber", "Un syndrome de Wallenberg", "Un syndrome de Claude Bernard-Horner", "Un syndrome de Parinaud")))
C(Carte("v71-092-20", "092-05", "signes", "Face d’un côté, corps de l’autre", "unique", 5,
    "Syndrome alterne : quelle structure est lésée ?",
    ["Le tronc cérébral"],
    ["Nerf crânien du côté de la lésion", "Hémiplégie opposée"],
    "Structure",
    "Le niveau dépend du nerf crânien touché.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+Le tronc cérébral", "Le cortex moteur", "La moelle cervicale", "Le cervelet")))
C(Carte("v71-092-21", "092-01", "signes", "Le visage est épargné", "unique", 6,
    "Quatre membres paralysés, nerfs crâniens normaux : où est la lésion ?",
    ["La moelle cervicale"],
    ["Niveau sensitif au cou", "IRM en urgence"],
    "Lésion",
    "Au-dessus de C4, la respiration est menacée.",
    ("Collège des enseignants de neurologie (CEN) · Référentiel, item 92 Déficit moteur et/ou sensitif des membres", "https://www.cen-neurologie.fr"), saisie=unique("+La moelle cervicale", "La capsule interne", "Le tronc cérébral", "Le renflement lombaire")))
