"""Item 39 · Assistance médicale à la procréation : principaux aspects biologiques, médicaux et éthiques."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("CNGOF · Référentiel de gynécologie-obstétrique, item 39 Assistance médicale à la procréation", "https://www.cngof.fr")
ABM = ("Agence de la biomédecine · Rapport médical et scientifique, assistance médicale à la procréation", "https://www.agence-biomedecine.fr")
LOI = ("Loi n° 2021-1017 du 2 août 2021 relative à la bioéthique", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[39], theme={39: "gyn"}, icone={39: "uterus"}, etiquette={39: "Assistance médicale à la procréation"})
C = LOT.cartes.append

C(Carte("ampx-definition", "39-01", "methodologie", "Définition de l’AMP", "single", 2,
    "Définition de l’assistance médicale à la procréation ?",
    ["Pratiques cliniques et biologiques de conception"],
    ["Gamètes", "In vitro"],
    "Définition légale",
    "L’AMP (Code de la santé publique) regroupe les pratiques cliniques et biologiques permettant la conception in vitro, la conservation des gamètes, des tissus germinaux et des embryons, le transfert d’embryons et l’insémination artificielle. Elle a pour objet de répondre à un projet parental. Elle est réalisée dans des centres autorisés, sous le contrôle de l’Agence de la biomédecine.",
    LOI, saisie=unique("+Techniques cliniques et biologiques", "Traitement de l’infertilité", "Chirurgie tubaire", "Adoption d’un enfant")))
C(Carte("ampx-preservation-def", "39-02", "prises-en-charge", "Préservation de la fertilité", "truefalse", 2,
    "Vrai ou faux sur la préservation de la fertilité ?",
    ["Conserver gamètes ou tissus germinaux avant un traitement"],
    ["Gonadotoxique", "Enfant"],
    "Avant le traitement",
    "La préservation de la fertilité consiste à conserver des gamètes (spermatozoïdes, ovocytes), des embryons ou des tissus germinaux (tissu ovarien, tissu testiculaire) avant un traitement ou une maladie susceptible d’altérer la fertilité, chez l’enfant, l’adolescent ou l’adulte, en vue d’une utilisation ultérieure pour un projet parental. Elle doit être proposée systématiquement avant tout traitement gonadotoxique (obligation légale d’information).",
    LOI, saisie=vrai_faux("V Elle doit être proposée avant un traitement gonadotoxique | Elle est proposée après le traitement gonadotoxique", "V Elle concerne aussi l’enfant | Elle est interdite chez l’enfant", "F Elle est réservée aux adultes mariés | Elle est proposée quel que soit le statut marital", "F Elle ne concerne que les spermatozoïdes | Elle concerne aussi les ovocytes et le tissu ovarien")))
C(Carte("ampx-techniques", "39-03", "prises-en-charge", "Techniques d’AMP", "match", 1,
    "Associez chaque technique d’AMP à sa définition.",
    ["ICSI → injection d’un spermatozoïde dans l’ovocyte"],
    ["IIU", "FIV"],
    "Techniques",
    "Insémination intra-utérine (IIU) : dépôt dans la cavité utérine de spermatozoïdes préparés (du conjoint ou d’un donneur), le plus souvent après stimulation ovarienne. Fécondation in vitro (FIV) conventionnelle : stimulation ovarienne, ponction des follicules, mise en contact des ovocytes et des spermatozoïdes au laboratoire, transfert d’embryon(s). FIV avec ICSI : micro-injection d’un spermatozoïde dans chaque ovocyte. Congélation des embryons surnuméraires et transfert ultérieur.",
    CNGOF, saisie=appariement(("Insémination intra-utérine", "Spermatozoïdes déposés dans l’utérus"), ("FIV conventionnelle", "Fécondation spontanée au laboratoire"), ("ICSI", "Micro-injection d’un spermatozoïde"))))
C(Carte("ampx-techniques-preservation", "39-04", "prises-en-charge", "Techniques de préservation selon l’âge", "sort", 2,
    "Technique de préservation possible avant ou après la puberté ?",
    ["Congélation de tissu testiculaire : avant"],
    ["Prépubère", "Pubère"],
    "Puberté",
    "Avant la puberté : congélation de tissu ovarien (fille) ou de tissu testiculaire (garçon), seules options, encore en partie expérimentales pour le testicule. Après la puberté : homme et adolescent, congélation de spermatozoïdes (recueil de sperme, simple, à faire avant le traitement) ; femme et adolescente, vitrification d’ovocytes matures après stimulation ovarienne (environ 2 semaines), ou d’embryons en couple, congélation de cortex ovarien, maturation in vitro ; transposition ovarienne avant radiothérapie pelvienne ; protection par agonistes de la GnRH discutée.",
    CNGOF, saisie=tri("Avant la puberté", "Après la puberté", a=["Congélation de tissu testiculaire", "Congélation de tissu ovarien"], b=["Congélation de spermatozoïdes", "Vitrification d’ovocytes"])))
C(Carte("ampx-frequence", "39-05", "sante-publique", "Fréquence du recours à l’AMP", "slider", 3,
    "Proportion approximative des enfants nés après AMP en France (en %) ?",
    ["4 %"],
    ["Naissances", "1 enfant sur 25"],
    "1 sur 25",
    "En France, environ 160 000 tentatives d’AMP sont réalisées chaque année, et environ 4 % des enfants (un sur 25 à 30) sont conçus par AMP, dont la majorité par FIV ou ICSI ; une faible part fait appel à un don de gamètes. Environ un couple sur six à huit consulte pour une infertilité.",
    ABM, saisie=curseur("Naissances", 4, 0, 20, 1, "%")))
C(Carte("ampx-etiologies", "39-06", "etiologies", "Causes d’infertilité menant à l’AMP", "sort", 1,
    "Cause d’infertilité féminine ou masculine ?",
    ["Oligo-asthéno-tératospermie : masculine"],
    ["Ovulation", "Spermogramme"],
    "Bilan du couple",
    "Infertilité : absence de grossesse après 12 mois de rapports réguliers sans contraception (6 mois après 35 ans). Causes féminines : troubles de l’ovulation (syndrome des ovaires polykystiques, insuffisance ovarienne prématurée, hyperprolactinémie), altération tubaire (séquelles d’infection à Chlamydia, endométriose, chirurgie), endométriose, diminution de la réserve ovarienne avec l’âge. Causes masculines : altérations du spermogramme (oligo-asthéno-tératospermie, azoospermie sécrétoire ou excrétoire). Causes mixtes et infertilité inexpliquée (environ 10 à 15 %).",
    CNGOF, saisie=tri("Féminine", "Masculine", a=["Syndrome des ovaires polykystiques", "Obstruction tubaire", "Insuffisance ovarienne prématurée"], b=["Oligo-asthéno-tératospermie", "Azoospermie", "Varicocèle avec altération du sperme"])))
C(Carte("ampx-iiu", "39-07", "prises-en-charge", "Indications de l’insémination", "multi", 2,
    "Indications d’une insémination intra-utérine ?",
    ["Infertilité inexpliquée"],
    ["Prérequis tubaire", "Col"],
    "Trompes perméables",
    "Indications de l’insémination intra-utérine avec sperme du conjoint : infertilité inexpliquée, altération modérée du spermogramme, anomalie de la glaire cervicale, troubles de l’ovulation après échec de la stimulation simple, troubles sexuels (impuissance, vaginisme). Condition indispensable : au moins une trompe perméable et un sperme suffisant après préparation. Insémination avec sperme de donneur : azoospermie, risque de transmission d’une maladie génétique, couple de femmes ou femme non en couple (loi 2021).",
    CNGOF, saisie=multiple("+Infertilité inexpliquée", "+Anomalie de la glaire cervicale", "+Altération modérée du sperme", "Obstruction des deux trompes", "Azoospermie avec sperme du conjoint")))
C(Carte("ampx-fiv", "39-08", "prises-en-charge", "Indications de la FIV et de l’ICSI", "sort", 2,
    "Indication préférentielle de FIV conventionnelle ou d’ICSI ?",
    ["Altération sévère du sperme : ICSI"],
    ["Trompes", "Spermogramme"],
    "Sperme",
    "FIV conventionnelle : obstruction ou altération tubaire bilatérale (indication historique), endométriose, échecs des inséminations, infertilité inexpliquée prolongée, âge avancé. FIV avec ICSI : altération sévère du sperme (oligo-asthéno-tératospermie sévère), spermatozoïdes prélevés chirurgicalement (azoospermie), échec de fécondation lors d’une FIV précédente, diagnostic préimplantatoire.",
    CNGOF, saisie=tri("FIV conventionnelle", "ICSI", a=["Obstruction tubaire bilatérale", "Endométriose"], b=["Oligo-asthéno-tératospermie sévère", "Spermatozoïdes prélevés chirurgicalement", "Échec de fécondation antérieur"])))
C(Carte("ampx-dons", "39-09", "prises-en-charge", "Indications des dons de gamètes et d’embryons", "match", 2,
    "Associez chaque don à son indication typique.",
    ["Don d’ovocytes → insuffisance ovarienne prématurée"],
    ["Azoospermie", "Accueil d’embryon"],
    "Dons",
    "Don de spermatozoïdes : azoospermie non accessible au prélèvement chirurgical, échec d’ICSI, risque de transmission d’une maladie génétique grave, couple de femmes ou femme seule. Don d’ovocytes : insuffisance ovarienne prématurée, ovaires absents ou détruits (chimiothérapie), échecs répétés liés à la qualité ovocytaire, risque génétique. Accueil d’embryon : double infertilité ou double risque génétique. Dons anonymes, gratuits ; depuis 2022, accès aux origines possible à la majorité de l’enfant (consentement du donneur à la communication de son identité).",
    LOI, saisie=appariement(("Don de spermatozoïdes", "Azoospermie sans spermatozoïde extractible"), ("Don d’ovocytes", "Insuffisance ovarienne prématurée"), ("Accueil d’embryon", "Double infertilité du couple"))))
C(Carte("ampx-preservation-indications", "39-10", "prises-en-charge", "Indications de la préservation de la fertilité", "multi", 1,
    "Indications de préservation de la fertilité ?",
    ["Chimiothérapie gonadotoxique"],
    ["Cancer", "Âge"],
    "Traitement toxique",
    "Indications : traitements gonadotoxiques (chimiothérapies alkylantes, radiothérapie pelvienne ou corporelle totale, greffe de cellules souches) pour un cancer ou une maladie non cancéreuse (lupus, drépanocytose avant greffe), chirurgie ovarienne itérative (endométriome), maladies génétiques à risque d’insuffisance ovarienne (syndrome de Turner, prémutation FMR1), transition de genre. Depuis la loi de 2021, autoconservation des ovocytes possible sans raison médicale (entre 29 et 37 ans), et des spermatozoïdes.",
    LOI, saisie=multiple("+Chimiothérapie gonadotoxique", "+Radiothérapie pelvienne", "+Chirurgie ovarienne itérative", "+Autoconservation sans raison médicale", "Contraception orale prolongée", "Acné sévère")))
C(Carte("ampx-bilan", "39-11", "biologie", "Bilan minimal avant AMP", "multi", 2,
    "Examens minimaux du couple avant une AMP ?",
    ["Spermogramme"],
    ["Infections", "AMH"],
    "Bilan du couple",
    "Bilan minimal : chez la femme, examen clinique, échographie pelvienne endovaginale avec compte des follicules antraux, bilan hormonal (FSH, œstradiol en début de cycle, AMH), exploration de la cavité et des trompes (hystérosalpingographie ou hystérosonographie), frottis à jour ; chez l’homme, spermogramme et spermocytogramme, spermoculture si besoin ; pour les deux, sérologies réglementaires (VIH, hépatites B et C, syphilis), rubéole et toxoplasmose chez la femme, groupe sanguin. Consultation préconceptionnelle (acide folique, vaccinations, arrêt du tabac).",
    CNGOF, saisie=multiple("+Spermogramme", "+Sérologies VIH, VHB, VHC, syphilis", "+Évaluation de la réserve ovarienne", "+Exploration tubaire", "Caryotype systématique des deux membres", "IRM cérébrale")))
C(Carte("ampx-reglementation", "39-12", "sante-publique", "Encadrement légal de l’AMP", "truefalse", 2,
    "Vrai ou faux sur l’encadrement légal de l’AMP en France ?",
    ["Ouverte aux couples de femmes et femmes seules"],
    ["Loi 2021", "Consentement"],
    "Loi de bioéthique",
    "Loi de bioéthique du 2 août 2021 : l’AMP est ouverte à tout couple formé d’un homme et d’une femme ou de deux femmes, et à toute femme non mariée, sans condition d’infertilité médicale. Conditions : consentement préalable du couple ou de la femme (devant notaire en cas de don), limites d’âge (prise en charge par l’assurance maladie jusqu’à 43 ans pour la femme qui porte l’enfant), centres autorisés, gestation pour autrui interdite, dons anonymes et gratuits, accès aux origines à la majorité. Prise en charge à 100 % (6 inséminations, 4 FIV).",
    LOI, saisie=vrai_faux("V Elle est ouverte aux couples de femmes | Elle est fermée aux couples de femmes", "V La gestation pour autrui reste interdite | La gestation pour autrui est autorisée", "F Une infertilité médicale est exigée depuis 2021 | Aucune infertilité médicale n’est exigée depuis 2021", "F Le don de gamètes est rémunéré | Le don de gamètes est gratuit")))
C(Carte("ampx-complications", "39-13", "complications", "Complications de l’AMP", "multi", 1,
    "Complications des techniques d’AMP ?",
    ["Syndrome d’hyperstimulation ovarienne"],
    ["Plusieurs embryons", "Geste invasif"],
    "Stimulation hormonale",
    "Complications : syndrome d’hyperstimulation ovarienne (augmentation du volume ovarien, ascite, épanchement pleural, hémoconcentration, insuffisance rénale fonctionnelle, thromboses ; prévention par déclenchement par agoniste de la GnRH et congélation de tous les embryons), grossesses multiples (prévenues par le transfert d’un seul embryon), complications de la ponction (hémorragie, infection), grossesse extra-utérine, torsion d’annexe, risques obstétricaux et périnataux un peu majorés. Retentissement psychologique.",
    CNGOF, saisie=multiple("+Syndrome d’hyperstimulation ovarienne", "+Grossesse multiple", "+Grossesse extra-utérine", "+Hémorragie après ponction", "Ménopause précoce", "Stérilité définitive constante")))
C(Carte("ampx-ancien", "39-12", "methodologie", "Accès à l’AMP : avant et après 2021", "sort", 3,
    "Règle d’avant la loi de bioéthique de 2021 ou règle actuelle ?",
    ["Infertilité pathologique exigée : avant"],
    ["Révision de la loi", "Projet parental"],
    "Loi 2021",
    "Avant 2021 : AMP réservée aux couples homme-femme, vivants, en âge de procréer, avec une infertilité médicalement diagnostiquée ou un risque de transmission d’une maladie grave ; don de gamètes strictement anonyme ; autoconservation des ovocytes sans raison médicale interdite (sauf donneuses). Depuis la loi du 2 août 2021 : AMP ouverte aux couples de femmes et aux femmes seules sans critère d’infertilité, accès aux origines à 18 ans pour les enfants nés d’un don (à partir de 2022), autoconservation des gamètes sans motif médical autorisée. Certains manuels anciens conservent la règle précédente.",
    LOI, saisie=tri("Avant 2021", "Actuelle", a=["Infertilité pathologique exigée", "Réservée aux couples homme-femme", "Anonymat absolu du donneur"], b=["Ouverte aux femmes seules", "Accès aux origines à la majorité", "Autoconservation sans motif médical"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "ampx-definition": "edn-039-01-v58",
    "ampx-preservation-def": "edn-039-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 18) ---
C(Carte("ampx-o-iiu1", "039-07", "prises-en-charge", "Insémination intra-utérine : conditions", "multiple", 3,
    "Insémination intra-utérine : conditions ?",
    ["Au moins une trompe perméable", "Sperme suffisant après préparation"],
    ["IIU", "Hystérosalpingographie"],
    "Indications",
    "IIU : au moins une trompe perméable, réserve ovarienne correcte, nombre suffisant de spermatozoïdes mobiles après préparation (≈ > 1 million) ; indications : infertilité inexpliquée, glaire hostile, altérations spermatiques modérées. Sinon FIV.",
    CNGOF, saisie=multiple("+Au moins une trompe perméable", "+Sperme suffisant après préparation", "Obstruction tubaire bilatérale", "Azoospermie sécrétoire", "Ménopause précoce")))
C(Carte("ampx-o-don1", "039-09", "etiologies", "Indications du don de gamètes", "multiple", 4,
    "Don de gamètes : indications ?",
    ["Azoospermie sans spermatozoïde extrait", "Insuffisance ovarienne", "Risque de transmission génétique grave"],
    ["Donneur", "Anonymat"],
    "Don",
    "Don de spermatozoïdes : azoospermie non accessible au prélèvement, risque génétique, couples de femmes et femmes seules (loi 2021). Don d’ovocytes : insuffisance ovarienne, risque génétique. Depuis 2022, accès aux origines possible à la majorité de l’enfant.",
    ABM, saisie=multiple("+Azoospermie sans spermatozoïde extrait", "+Insuffisance ovarienne", "+Risque de transmission génétique grave", "Infertilité de moins d’un an", "Endométriose minime")))
C(Carte("ampx-o-don2", "039-09", "sante-publique", "Accès aux origines", "unique", 4,
    "Enfant issu d’un don (loi 2021) : accès aux origines ?",
    ["À sa majorité, s’il le demande"],
    ["Bioéthique", "Donneur"],
    "Loi de bioéthique",
    "Depuis le 1er septembre 2022, tout donneur doit consentir à la transmission de son identité ; l’enfant majeur peut demander l’accès à ses données non identifiantes et à l’identité du donneur (commission CAPADD).",
    LOI, saisie=unique("+À sa majorité, s’il le demande", "Non, anonymat préservé", "Dès la naissance, par les parents", "À 16 ans, avec accord parental")))
C(Carte("ampx-o-pre1", "039-10", "etiologies", "Préservation de la fertilité", "multiple", 4,
    "Préservation de la fertilité à proposer avant ?",
    ["Chimiothérapie gonadotoxique", "Irradiation corporelle totale", "Greffe de cellules souches"],
    ["Ovocytes", "Spermatozoïdes"],
    "Indications",
    "À proposer avant tout traitement gonadotoxique (chimiothérapie alkylante, radiothérapie pelvienne, irradiation corporelle totale, greffe de cellules souches, y compris pour drépanocytose) et dans certaines situations (syndrome de Turner, chirurgie ovarienne itérative). Méthodes : congélation de sperme, d’ovocytes, de tissu ovarien ou testiculaire.",
    ABM, saisie=multiple("+Chimiothérapie gonadotoxique", "+Irradiation corporelle totale", "+Greffe de cellules souches", "Antibiothérapie prolongée", "Corticothérapie courte")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("ampx-i-def1", "039-01", "methodologie", "Définition de l’AMP", "truefalse", 3,
    "Assistance médicale à la procréation : vrai ou faux ?",
    ["Évaluer"],
    ["Biomédecine", "Projet parental"],
    "AMP",
    "L’AMP (Code de la santé publique) a pour objet de répondre à un projet parental ; elle regroupe les pratiques cliniques et biologiques (insémination, FIV, transfert d’embryons, conservation des gamètes et des tissus germinaux) ; réalisée dans des centres autorisés sous le contrôle de l’Agence de la biomédecine.",
    LOI, saisie=vrai_faux("V Répond à un projet parental | Répond à une demande d’un tiers", "V Centres autorisés | Cabinet libéral de ville", "V Contrôle de l’Agence de la biomédecine | Contrôle de l’ordre des avocats")))
C(Carte("ampx-i-def2", "039-01", "methodologie", "Activités de l’AMP", "multiple", 3,
    "AMP : activités incluses ?",
    ["Insémination artificielle", "Fécondation in vitro", "Conservation des gamètes", "Conservation des tissus germinaux"],
    ["Biologie", "Clinique"],
    "Activités",
    "L’AMP regroupe les pratiques cliniques et biologiques permettant la conception in vitro, la conservation des gamètes, des tissus germinaux et des embryons, le transfert d’embryons et l’insémination artificielle.",
    ABM, saisie=multiple("+Insémination artificielle", "+Fécondation in vitro", "+Conservation des gamètes", "+Conservation des tissus germinaux", "Gestation pour autrui", "Clonage reproductif")))
C(Carte("ampx-i-inf1", "039-06", "seuils", "Définition de l’infertilité", "unique", 3,
    "Infertilité : délai sans grossesse avant bilan après 35 ans ?",
    ["6 mois"],
    ["Rapports réguliers", "Âge"],
    "Délai",
    "Infertilité : absence de grossesse après 12 mois de rapports réguliers sans contraception ; bilan dès 6 mois après 35 ans. Causes féminines (troubles de l’ovulation, séquelles d’infection à Chlamydia, endométriose, diminution de la réserve ovarienne avec l’âge), masculines, mixtes ou inexpliquées.",
    CNGOF, saisie=unique("+6 mois", "1 mois", "24 mois", "5 ans")))
C(Carte("ampx-i-fiv1", "039-08", "prises-en-charge", "Indications de la FIV", "match", 4,
    "Situation et technique d’AMP : appariez.",
    ["Appariement"],
    ["Microinjection", "Trompes"],
    "Technique",
    "FIV : obstruction tubaire bilatérale (indication historique), endométriose, échecs des inséminations, infertilité inexpliquée prolongée. ICSI : altérations spermatiques sévères, azoospermie avec spermatozoïdes prélevés chirurgicalement. FIV avec diagnostic préimplantatoire : risque de maladie génétique grave.",
    CNGOF, saisie=appariement(("Obstruction tubaire bilatérale", "FIV"), ("Azoospermie avec prélèvement testiculaire", "ICSI"), ("Maladie génétique grave transmissible", "Diagnostic préimplantatoire"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("ampx-l-tec1", "039-03", "prises-en-charge", "FIV : étapes", "order", 3,
    "FIV : étapes ?",
    ["Stimulation ovarienne", "Ponction des follicules", "Mise en fécondation", "Transfert d’embryon"],
    ["AMP", "Laboratoire"],
    "Étapes",
    "FIV : stimulation ovarienne, déclenchement, ponction des follicules, mise en contact des ovocytes avec les spermatozoïdes (ou ICSI), culture, transfert d’embryon dans l’utérus ; congélation des embryons surnuméraires. Insémination intra-utérine : dépôt dans la cavité utérine de spermatozoïdes préparés, le plus souvent après stimulation ovarienne.",
    CNGOF, saisie=ordre("Stimulation ovarienne", "Ponction des follicules", "Mise en fécondation", "Transfert d’embryon")))
C(Carte("ampx-l-tec2", "039-03", "prises-en-charge", "Insémination intra-utérine", "unique", 3,
    "Insémination intra-utérine : principe ?",
    ["Spermatozoïdes préparés déposés dans l’utérus"],
    ["AMP", "Sperme"],
    "Principe",
    "L’insémination intra-utérine consiste à déposer dans la cavité utérine des spermatozoïdes préparés au laboratoire, le plus souvent après stimulation ovarienne ; la fécondation reste in vivo.",
    CNGOF, saisie=unique("+Spermatozoïdes préparés déposés dans l’utérus", "Fécondation au laboratoire", "Injection d’un spermatozoïde dans l’ovocyte", "Transfert d’un embryon congelé")))
C(Carte("ampx-l-pre1", "039-04", "prises-en-charge", "Préservation de la fertilité féminine", "match", 4,
    "Préservation de la fertilité, situation et technique : appariez.",
    ["Appariement"],
    ["Gonadotoxique", "Cancer"],
    "Techniques",
    "Femme pubère : vitrification d’ovocytes après stimulation (environ 2 semaines). Fille prépubère : congélation de tissu ovarien, seule option. Radiothérapie pelvienne : transposition ovarienne. Homme pubère : recueil de sperme ; garçon prépubère : tissu testiculaire (encore en partie expérimental). Protection par agonistes de la GnRH discutée.",
    ABM, saisie=appariement(("Femme pubère", "Vitrification d’ovocytes"), ("Fille prépubère", "Congélation de tissu ovarien"), ("Radiothérapie pelvienne", "Transposition ovarienne"), ("Homme pubère", "Recueil de sperme"))))
C(Carte("ampx-l-pre2", "039-04", "prises-en-charge", "Délai de stimulation", "unique", 4,
    "Vitrification ovocytaire avant chimiothérapie : délai nécessaire ?",
    ["≈ 2 semaines"],
    ["Gonadotoxique", "Stimulation"],
    "Délai",
    "La vitrification d’ovocytes nécessite une stimulation ovarienne d’environ 2 semaines (protocole possible à tout moment du cycle) avant le traitement gonadotoxique.",
    ABM, saisie=unique("+≈ 2 semaines", "≈ 2 jours", "≈ 3 mois", "≈ 6 mois")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("ampx-a-hso1", "039-13", "complications", "Hyperstimulation ovarienne", "multiple", 3,
    "Syndrome d’hyperstimulation ovarienne : signes ?",
    ["Augmentation du volume ovarien", "Ascite", "Épanchement pleural"],
    ["FIV", "Stimulation"],
    "Complication",
    "L’hyperstimulation ovarienne associe augmentation du volume ovarien, ascite, épanchement pleural, hémoconcentration, insuffisance rénale fonctionnelle et risque thrombotique. Prévention : déclenchement par agoniste de la GnRH, congélation de tous les embryons. Les grossesses multiples sont prévenues par le transfert d’un seul embryon.",
    CNGOF, saisie=multiple("+Augmentation du volume ovarien", "+Ascite", "+Épanchement pleural", "Hypothermie", "Bradycardie isolée")))
C(Carte("ampx-a-hso2", "039-13", "prises-en-charge", "Prévention des complications d’AMP", "match", 3,
    "Complication et prévention : appariez.",
    ["Appariement"],
    ["Stimulation", "FIV"],
    "Prévention",
    "Hyperstimulation : déclenchement par agoniste de la GnRH et congélation de tous les embryons. Grossesse multiple : transfert d’un seul embryon. Infection après ponction : asepsie et antibioprophylaxie selon le contexte.",
    CNGOF, saisie=appariement(("Hyperstimulation ovarienne", "Déclenchement par agoniste"), ("Grossesse multiple", "Transfert d’un embryon unique"), ("Hyperstimulation sévère", "Congélation des embryons"))))
C(Carte("ampx-a-hso3", "039-13", "complications", "Hyperstimulation : rein", "unique", 3,
    "Hyperstimulation ovarienne sévère : atteinte rénale ?",
    ["Insuffisance rénale fonctionnelle"],
    ["Hypovolémie", "Ascite"],
    "Rein",
    "La fuite capillaire (ascite, épanchements) crée une hypovolémie avec hémoconcentration et insuffisance rénale fonctionnelle, ainsi qu’un risque thrombotique.",
    CNGOF, saisie=unique("+Insuffisance rénale fonctionnelle", "Glomérulonéphrite rapidement progressive", "Nécrose papillaire", "Lithiase urique")))
C(Carte("ampx-a-bil1", "039-11", "biologie", "Bilan avant AMP", "multiple", 3,
    "Bilan minimal féminin avant AMP ?",
    ["Compte des follicules antraux", "AMH", "Sérologies infectieuses"],
    ["Réserve", "Couple"],
    "Bilan",
    "Bilan minimal : examen clinique, bilan hormonal (FSH, œstradiol en début de cycle, AMH), échographie pelvienne endovaginale avec compte des follicules antraux, perméabilité tubaire, sérologies réglementaires (VIH, VHB, VHC, syphilis) et toxoplasmose et rubéole chez la femme ; spermogramme chez l’homme.",
    ABM, saisie=multiple("+Compte des follicules antraux", "+AMH", "+Sérologies infectieuses", "Scanner cérébral", "Coloscopie")))
C(Carte("ampx-a-bil2", "039-11", "biologie", "Réserve ovarienne", "unique", 3,
    "Réserve ovarienne : moment du dosage de l’œstradiol ?",
    ["Début de cycle"],
    ["FSH", "Folliculaire"],
    "Hormones",
    "FSH et œstradiol se dosent en début de cycle (J2-J4) ; l’AMH peut se doser à tout moment ; le compte des follicules antraux se fait par échographie endovaginale.",
    ABM, saisie=unique("+Début de cycle", "Milieu de cycle", "Phase lutéale", "Après les règles suivantes")))
C(Carte("ampx-a-bil3", "039-11", "biologie", "Sérologies avant AMP", "truefalse", 3,
    "Bilan pré-AMP : vrai ou faux ?",
    ["Évaluer"],
    ["Couple", "Sécurité"],
    "Sérologies",
    "Les sérologies VIH, VHB, VHC et syphilis sont exigées chez les deux membres du couple ; toxoplasmose et rubéole sont vérifiées chez la femme.",
    ABM, saisie=vrai_faux("V Sérologie VIH chez les deux partenaires | Sérologie VIH chez la femme et pas chez l’homme", "V Toxoplasmose chez la femme | Toxoplasmose chez l’homme", "V Hépatite C dépistée | Hépatite C non recherchée")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("ampx-c-epi1", "039-05", "sante-publique", "AMP en chiffres", "truefalse", 3,
    "Assistance médicale à la procréation en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fertilité", "Naissances"],
    "Épidémiologie",
    "Environ 160 000 tentatives d’AMP par an, dont la majorité par FIV ; environ un enfant sur 25 à 30 en est issu ; une faible part fait appel à un don de gamètes ; environ un couple sur six à huit consulte pour une infertilité.",
    ABM, saisie=vrai_faux("V ≈ 1 naissance sur 25 à 30 | ≈ 1 naissance sur 300", "V Majorité des tentatives par FIV | Majorité des tentatives par don d’ovocytes", "V Un couple sur six à huit consulte | Un couple sur cent consulte")))
C(Carte("ampx-c-epi2", "039-05", "seuils", "Tentatives d’AMP", "unique", 3,
    "Tentatives d’AMP réalisées chaque année en France ?",
    ["≈ 160 000"],
    ["Fertilité", "Activité"],
    "Chiffre",
    "Environ 160 000 tentatives d’AMP sont réalisées chaque année en France ; environ un enfant sur 25 à 30 en est issu.",
    ABM, saisie=unique("+≈ 160 000", "≈ 1 600", "≈ 16 000", "≈ 1,6 million")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("ampx-y2-inf1", "039-06", "seuils", "Définition de l’infertilité", "unique", 1,
    "Infertilité : absence de grossesse après quelle durée ?",
    ["12 mois"],
    ["Couple", "Fertilité"],
    "Durée",
    "Infertilité : absence de grossesse après 12 mois de rapports réguliers sans contraception (6 mois si la femme a plus de 35 ans). Causes nécessitant l’AMP : séquelles tubaires (Chlamydia), altération du sperme, troubles de l’ovulation résistants, diminution de la réserve ovarienne avec l’âge, causes mixtes, infertilité inexpliquée.",
    CNGOF, saisie=unique("+12 mois", "1 mois", "36 mois", "6 semaines")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("ampx-e3-pres1", "039-10", "prises-en-charge", "Préservation de la fertilité : techniques", "match", 2,
    "Situation et technique de préservation : appariez.",
    ["Appariement"],
    ["Fertilité", "Cancer"],
    "Techniques",
    "Préservation de la fertilité avant un traitement gonadotoxique (chimiothérapie, radiothérapie pelvienne, chirurgie), ou pathologie menaçant la fertilité (endométriose, Turner) : homme pubère : congélation de spermatozoïdes ; garçon prépubère : tissu testiculaire ; femme : vitrification d’ovocytes après stimulation, congélation de tissu ovarien (fille prépubère ou urgence) ; information obligatoire (loi de bioéthique).",
    ABM, saisie=appariement(("Homme pubère", "Congélation de sperme"), ("Fille prépubère", "Tissu ovarien"), ("Femme adulte avec délai", "Vitrification d’ovocytes"), ("Garçon prépubère", "Tissu testiculaire"))))
C(Carte("ampx-e3-ind1", "039-06", "prises-en-charge", "AMP : indications", "match", 2,
    "Cause d’infertilité et technique d’AMP : appariez.",
    ["Appariement"],
    ["AMP", "Fertilité"],
    "Techniques",
    "Indications d’AMP : insémination intra-utérine (infertilité inexpliquée, altération modérée du sperme, trompes perméables), FIV classique (infertilité tubaire, endométriose), FIV-ICSI (altération sévère du sperme, échec de fécondation) ; bilan après 12 mois sans grossesse, 6 mois après 35 ans.",
    CNGOF, saisie=appariement(("Obstruction tubaire bilatérale", "FIV"), ("Oligospermie sévère", "ICSI"), ("Infertilité inexpliquée", "Insémination intra-utérine"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("ampx-k3-pres1", "039-10", "prises-en-charge", "Préservation de la fertilité : indications", "multiple", 2,
    "Préservation de la fertilité : indications ?",
    ["Chimiothérapie gonadotoxique", "Syndrome de Turner", "Transition de genre"],
    ["Fertilité", "Ovocytes"],
    "Préservation",
    "Indications : traitement gonadotoxique (chimiothérapie, radiothérapie) pour un cancer ou une maladie non cancéreuse, chirurgie ou pathologie menaçant la fertilité (endométriose), maladies génétiques à risque d’insuffisance ovarienne (syndrome de Turner, prémutation FMR1), transition de genre ; vitrification d’ovocytes après stimulation, congélation de sperme ou de tissu ; autoconservation des ovocytes possible sans raison médicale (loi 2021).",
    ABM, saisie=multiple("+Chimiothérapie gonadotoxique", "+Syndrome de Turner", "+Transition de genre", "Hypertension artérielle", "Asthme")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("ampx-n3-pres1", "039-10", "prises-en-charge", "Préservation de la fertilité", "multiple", 2,
    "Situations justifiant une préservation de la fertilité ?",
    ["Chimiothérapie gonadotoxique", "Prémutation FMR1", "Greffe de moelle pour drépanocytose", "Endométriose sévère"],
    ["Fertilité", "Gamètes"],
    "Indications",
    "Indications : traitement gonadotoxique (chimiothérapie, radiothérapie pelvienne) pour un cancer ou une maladie non cancéreuse (lupus, greffe de moelle y compris pour drépanocytose), maladies génétiques à risque d’insuffisance ovarienne (syndrome de Turner, prémutation FMR1), chirurgie ou pathologie menaçant la fertilité (endométriose sévère) ; techniques : autoconservation de sperme, vitrification d’ovocytes après stimulation, tissu ovarien ou testiculaire chez l’enfant ; depuis la loi de 2021, autoconservation des ovocytes possible sans raison médicale.",
    ABM, saisie=multiple("+Chimiothérapie gonadotoxique", "+Prémutation FMR1", "+Greffe de moelle pour drépanocytose", "+Endométriose sévère", "Contraception orale prolongée", "Hypothyroïdie substituée")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("ampx-u3-def1", "039-02", "prises-en-charge", "Préservation de la fertilité : principe", "unique", 2,
    "Préservation de la fertilité : en quoi consiste-t-elle ?",
    ["Conserver gamètes ou tissu germinal avant traitement"],
    ["Chimiothérapie", "Cancer"],
    "Principe",
    "Préservation de la fertilité : conservation de gamètes (spermatozoïdes, ovocytes), d’embryons ou de tissu germinal (ovarien, testiculaire) avant un traitement potentiellement stérilisant (chimiothérapie, radiothérapie, chirurgie) ou une pathologie altérant la fertilité ; à proposer à tout âge (enfant, adolescent, adulte) ; encadrée par le Code de la santé publique.",
    ABM, saisie=unique("+Conserver gamètes ou tissu germinal avant traitement", "Contre-indiquer tout traitement gonadotoxique", "Réaliser une FIV immédiate", "Prescrire une contraception prolongée sans autre mesure")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-039-01", "039-04", "medicaments", "Préservation de la fertilité", "unique", 7,
    "Homme de 24 ans avant chimiothérapie : quelle mesure en premier ?",
    ["Conserver du sperme"],
    ["CECOS", "Avant la première cure"],
    "Traitement",
    "Un recueil peut suffire.",
    ("Agence de la biomédecine · Rapport médical et scientifique, assistance médicale à la procréation", "https://www.agence-biomedecine.fr"), saisie=unique("+Conserver du sperme", "Biopsie du testicule", "Testostérone", "Aucune mesure")))
C(Carte("v70-039-02", "039-07", "sante-publique", "Assistance à la procréation", "unique", 7,
    "AMP : jusqu’à quel âge la femme peut-elle recevoir un transfert ?",
    ["45 ans"],
    ["Prélèvement d’ovocytes : jusqu’à 43", "Loi de 2021"],
    "Repère",
    "Homme : 60 ans.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 39 Assistance médicale à la procréation", "https://www.cngof.fr"), saisie=unique("+45 ans", "35 ans", "40 ans", "60 ans")))
C(Carte("v70-039-03", "039-08", "complications", "Assistance à la procréation", "unique", 7,
    "FIV : quelle complication grave du traitement par gonadotrophines ?",
    ["Hyperstimulation ovarienne"],
    ["Ascite, hémoconcentration", "Thromboses"],
    "Repère",
    "Arrêter le déclenchement.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 39 Assistance médicale à la procréation", "https://www.cngof.fr"), saisie=unique("+Hyperstimulation ovarienne", "Torsion du cordon", "Endométriose", "Salpingite")))
C(Carte("v70-039-04", "039-10", "sante-publique", "Préservation de la fertilité", "unique", 7,
    "Autoconservation d’ovocytes sans motif médical : à partir de quel âge ?",
    ["29 ans"],
    ["Jusqu’à 37 ans", "Loi de bioéthique 2021"],
    "Repère",
    "Hommes : 29 à 45 ans.",
    ("Agence de la biomédecine · Rapport médical et scientifique, assistance médicale à la procréation", "https://www.agence-biomedecine.fr"), saisie=unique("+29 ans", "18 ans", "40 ans", "50 ans")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-039-05", "039-11", "biologie", "Infertilité", "unique", 7,
    "Spermogramme : quelle concentration minimale normale par millilitre ?",
    ["≥ 15 à 16 millions"],
    ["Abstinence de 2 à 7 jours", "Contrôle à 3 mois"],
    "Seuil",
    "Mobilité progressive ≥ 30 %.",
    ("Agence de la biomédecine · Rapport médical et scientifique, assistance médicale à la procréation", "https://www.agence-biomedecine.fr"), saisie=unique("+≥ 15 à 16 millions", "≥ 1 million", "≥ 100 millions", "≥ 500 000")))
C(Carte("v70-039-06", "039-13", "complications", "AMP", "unique", 7,
    "Hyperstimulation ovarienne sévère : quelle prophylaxie ajouter ?",
    ["HBPM"],
    ["Hémoconcentration", "Thromboses parfois au cou"],
    "Complication",
    "Ascite : ponction échoguidée.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 39 Assistance médicale à la procréation", "https://www.cngof.fr"), saisie=unique("+HBPM", "Amoxicilline", "Corticoïdes", "Fer")))
C(Carte("v71-039-01", "039-13", "complications", "Hyperstimulation ovarienne", "unique", 7,
    "Hyperstimulation ovarienne sévère : quelle complication vasculaire prévenir ?",
    ["Thrombose"],
    ["Ascite et hémoconcentration", "Héparine préventive"],
    "Complication",
    "La fuite plasmatique concentre le sang : ascite, oligurie, hyperviscosité. L’héparine de bas poids moléculaire est prescrite à dose préventive.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 39 Assistance médicale à la procréation", "https://www.cngof.fr"), saisie=unique("+Thrombose", "Anévrisme", "Vascularite", "Dissection carotidienne")))
C(Carte("v71-039-02", "039-12", "seuils", "Âge et AMP", "unique", 8,
    "Assistance médicale à la procréation : jusqu’à quel anniversaire de la femme transférer un embryon ?",
    ["45e anniversaire"],
    ["Décret de 2021", "Prélèvement d’ovocytes avant 43 ans"],
    "Âge",
    "La ponction d’ovocytes est possible jusqu’à 43 ans, l’insémination et le transfert jusqu’à 45 ans. Pour l’autre membre du couple : 60 ans.",
    ("Loi n° 2021-1017 du 2 août 2021 relative à la bioéthique", "https://www.legifrance.gouv.fr"), saisie=unique("+45e anniversaire", "35e anniversaire", "40e anniversaire", "50e anniversaire")))
C(Carte("v71-039-03", "039-04", "seuils", "Une course contre la cure", "unique", 2,
    "Stimulation ovarienne en urgence avant une chimiothérapie : combien de temps prévoir ?",
    ["≈ 2 semaines"],
    ["Démarrage à tout moment du cycle", "Ponction"],
    "Délai",
    "Elle peut débuter à n’importe quel jour du cycle.",
    ("Agence de la biomédecine · Rapport médical et scientifique, assistance médicale à la procréation", "https://www.agence-biomedecine.fr"), saisie=unique("+≈ 2 semaines", "≈ 2 jours", "≈ 2 mois", "≈ 6 mois")))
C(Carte("v71-039-04", "039-04", "prises-en-charge", "Avant tout traitement toxique", "unique", 1,
    "Garçon pubère ou homme avant un traitement gonadotoxique : que proposer ?",
    ["Conserver du sperme"],
    ["CECOS", "Quelques jours suffisent"],
    "Mesure",
    "Le CECOS s’en charge en quelques jours.",
    ("Agence de la biomédecine · Rapport médical et scientifique, assistance médicale à la procréation", "https://www.agence-biomedecine.fr"), saisie=unique("+Conserver du sperme", "Dosage de la testostérone", "Congeler un fragment de rein", "Attendre la guérison")))
C(Carte("v71-039-05", "039-01", "sante-publique", "Du laboratoire au transfert", "unique", 2,
    "FIV, insémination, don d’ovocytes : comment la loi définit-elle ce qui les réunit ?",
    ["Techniques cliniques et biologiques"],
    ["Gamètes, embryons, conservation", "Centres autorisés"],
    "Définition",
    "Elles sont pratiquées dans des centres autorisés.",
    ("Loi n° 2021-1017 du 2 août 2021 relative à la bioéthique", "https://www.legifrance.gouv.fr"), saisie=unique("+Techniques cliniques et biologiques", "Traitements hormonaux seuls", "Conseils de fertilité", "Chirurgie des trompes")))
C(Carte("v71-039-06", "039-09", "sante-publique", "Le droit de savoir", "unique", 2,
    "Né d’un don de sperme en 2024 : à quel moment pourra-t-il connaître l’identité du donneur ?",
    ["À sa majorité, s’il le demande"],
    ["Consentement obligatoire du donneur", "Commission dédiée"],
    "Accès",
    "Le donneur doit y consentir avant le don.",
    ("Loi n° 2021-1017 du 2 août 2021 relative à la bioéthique", "https://www.legifrance.gouv.fr"), saisie=unique("+À sa majorité, s’il le demande", "À sa naissance, automatiquement", "À 12 ans, avec ses parents", "Après la mort du donneur")))
C(Carte("v71-039-07", "039-07", "seuils", "Un âge limite légal", "unique", 2,
    "Embryons congelés d’une femme de 44 ans : avant quel anniversaire doit-on les transférer ?",
    ["45 ans"],
    ["Décret de 2021", "Ponction d’ovocytes : 43 ans"],
    "Limite",
    "Pour la ponction d’ovocytes, la limite est de 43 ans.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 39 Assistance médicale à la procréation", "https://www.cngof.fr"), saisie=unique("+45 ans", "38 ans", "50 ans", "55 ans")))
C(Carte("v71-039-08", "039-10", "sante-publique", "Mettre du temps de côté", "unique", 2,
    "Loi de bioéthique de 2021 : âge minimal d’une femme pour congeler ses ovocytes ?",
    ["29 ans"],
    ["Sans indication médicale", "Jusqu’au trente-septième anniversaire"],
    "Âge",
    "La ponction est possible jusqu’au 37e anniversaire.",
    ("Agence de la biomédecine · Rapport médical et scientifique, assistance médicale à la procréation", "https://www.agence-biomedecine.fr"), saisie=unique("+29 ans", "18 ans", "25 ans", "35 ans")))
C(Carte("v71-039-09", "039-08", "complications", "Un ventre qui gonfle", "unique", 7,
    "Stimulation par FSH puis hCG : quel accident iatrogène redouter ?",
    ["Hyperstimulation ovarienne"],
    ["Ascite, hémoconcentration", "Risque thromboembolique"],
    "Accident",
    "Une ovaire polykystique y expose davantage.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 39 Assistance médicale à la procréation", "https://www.cngof.fr"), saisie=unique("+Hyperstimulation ovarienne", "Ménopause définitive", "Torsion tubaire bilatérale", "Goitre toxique")))
C(Carte("v71-039-10", "039-12", "seuils", "Un âge fixé par décret", "unique", 7,
    "Embryons congelés d’un couple : à partir de quand ne peut-on plus les transférer ?",
    ["Au 45e anniversaire de la femme"],
    ["Loi de 2021", "Ponction limitée plus tôt"],
    "Limite",
    "La ponction d’ovocytes s’arrête, elle, au 43e anniversaire.",
    ("Loi n° 2021-1017 du 2 août 2021 relative à la bioéthique", "https://www.legifrance.gouv.fr"), saisie=unique("+Au 45e anniversaire de la femme", "Au 40e anniversaire de la femme", "Au 50e anniversaire de la femme", "Au 60e anniversaire du père")))
