"""Item 10 · Approches transversales du corps."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SHS = ("Collège des enseignants de SHS en santé · Référentiel, item 10 Approches transversales du corps", "https://www.cdshs.fr")

LOT = Lot(items=[10], theme={10: "prevention"}, icone={10: "ethics"}, etiquette={10: "Le corps en médecine"})
C = LOT.cartes.append

C(Carte("corp-dimensions", "10-01", "sante-publique", "Dimensions humaines du corps", "multi", 2,
    "Dimensions sociales et culturelles du corps ?",
    ["Normes esthétiques"],
    ["Alimentation", "Normes sociales"],
    "Corps social",
    "Le corps n’est pas seulement biologique : il est façonné par l’alimentation (pratiques culturelles, religieuses, sociales), l’activité physique, le genre (normes de masculinité et de féminité, identité de genre), la procréation (contraception, assistance médicale à la procréation, grossesse), les normes esthétiques (minceur, jeunesse, chirurgie esthétique, stigmatisation de l’obésité), le travail et la classe sociale (usure des corps, inégalités d’espérance de vie). Ces normes influencent les comportements de santé et la relation de soin.",
    SHS, saisie=multiple("+Normes esthétiques", "+Pratiques alimentaires", "+Normes de genre", "Anatomie descriptive", "Indépendant de la culture")))
C(Carte("corp-stigmatisation", "10-01", "sante-publique", "Stigmatisation corporelle", "single", 3,
    "Effet de la stigmatisation du poids en consultation ?",
    ["Renoncement et retard aux soins"],
    ["Grossophobie", "Conséquences"],
    "Stigmate",
    "La stigmatisation liée au poids (grossophobie), y compris de la part des soignants (remarques, matériel inadapté, attribution de tout symptôme au poids), entraîne honte, évitement des consultations et des dépistages, retard diagnostique et moindre qualité des soins ; elle n’aide pas à perdre du poids. Attitude : matériel adapté, langage neutre, centrer la consultation sur la demande du patient.",
    SHS, saisie=unique("+Renoncement et retard aux soins", "Meilleure observance", "Perte de poids durable", "Confiance accrue")))
C(Carte("corp-maladie", "10-02", "sante-publique", "Expérience du corps malade", "multi", 3,
    "Impacts de la maladie sur l’expérience du corps ?",
    ["Altération de l’image du corps"],
    ["Estime de soi", "Identité"],
    "Image du corps",
    "La maladie (cancer, amputation, stomie, brûlure, maladie chronique visible, vieillissement, handicap) modifie l’image du corps et l’estime de soi, le sentiment d’identité, la sexualité et la vie relationnelle ; le corps devient objet de surveillance et de soins, parfois étranger. Soins de support : socio-esthétique, prothèses capillaires et mammaires, psychologue, sexologue, groupes de parole, réadaptation.",
    SHS, saisie=multiple("+Altération de l’image du corps", "+Baisse de l’estime de soi", "+Retentissement sur la sexualité", "Meilleure estime de soi", "Identité renforcée")))
C(Carte("corp-clinique", "10-03", "methodologie", "Le corps dans la pratique clinique", "multi", 2,
    "Respect du corps du patient lors de l’examen clinique ?",
    ["Expliquer et demander l’accord"],
    ["Intimité", "Accord"],
    "Examen respectueux",
    "L’examen clinique engage le corps et l’intimité : expliquer chaque geste et recueillir le consentement (en particulier pour les examens intimes, gynécologiques, rectaux, et sous anesthésie : pas d’examen pelvien sans consentement préalable), respecter la pudeur (déshabillage partiel, présence d’un tiers proposée), interrompre si le patient le demande. Le regard médical objective le corps (imagerie, biologie, données numériques) : veiller à ne pas réduire la personne à ses données, et protéger celles-ci (secret, RGPD).",
    SHS, saisie=multiple("+Expliquer chaque geste", "+Recueillir le consentement", "+Respecter la pudeur", "Examen intime sous anesthésie sans accord", "Déshabillage complet")))

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 20) ---
C(Carte("corp-l-dim1", "010-01", "sante-publique", "Dimensions humaines du corps", "truefalse", 3,
    "Corps et normes sociales : vrai ou faux ?",
    ["Évaluer"],
    ["Société", "Représentations"],
    "Dimensions",
    "Le corps n’est pas seulement biologique : alimentation, activité physique, genre, procréation (assistance médicale à la procréation) et normes esthétiques sont des dimensions sociales. Ces normes influencent les comportements de santé. La stigmatisation liée au poids existe y compris de la part des soignants (attribution de tout symptôme au poids, retard diagnostique).",
    SHS, saisie=vrai_faux("V Les normes influencent les comportements | Les normes sont sans effet sur la santé", "V Stigmatisation possible par les soignants | Stigmatisation limitée au grand public", "V Le corps a une dimension sociale | Le corps est un objet biologique et rien d’autre")))
C(Carte("corp-l-dim2", "010-01", "sante-publique", "Stigmatisation liée au poids", "multiple", 3,
    "Stigmatisation du poids en soins : conséquences ?",
    ["Retard diagnostique", "Renoncement aux soins", "Symptômes attribués au poids"],
    ["Obésité", "Soignants"],
    "Conséquences",
    "La stigmatisation liée au poids, y compris de la part des soignants, conduit à attribuer tout symptôme au poids, à un retard diagnostique, à un renoncement aux soins et à une moindre qualité de la relation ; elle aggrave les troubles du comportement alimentaire.",
    SHS, saisie=multiple("+Retard diagnostique", "+Renoncement aux soins", "+Symptômes attribués au poids", "Meilleure adhésion aux conseils", "Perte de poids durable")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("corp-a-ima1", "010-02", "methodologie", "Maladie et image du corps", "multiple", 3,
    "Maladie chronique visible : répercussions sur le corps vécu ?",
    ["Atteinte de l’estime de soi", "Corps objet de surveillance", "Atteinte de l’identité"],
    ["Image", "Relation"],
    "Expérience",
    "La maladie modifie l’expérience du corps : le corps devient objet de surveillance, l’image du corps et l’estime de soi sont atteintes (alopécie, stomie, amputation), avec répercussions sur le sentiment d’identité et les relations. Soins de support : socio-esthétique, prothèses capillaires, soutien psychologique.",
    SHS, saisie=multiple("+Atteinte de l’estime de soi", "+Corps objet de surveillance", "+Atteinte de l’identité", "Amélioration de l’image du corps", "Absence d’impact relationnel")))
C(Carte("corp-a-ima2", "010-02", "prises-en-charge", "Soins de support et corps", "multiple", 3,
    "Altération de l’image du corps : soins de support possibles ?",
    ["Socio-esthétique", "Prothèses capillaires", "Soutien psychologique"],
    ["Alopécie", "Cancer"],
    "Accompagnement",
    "Les soins de support aident à restaurer l’image du corps : socio-esthétique, prothèses capillaires (alopécie de chimiothérapie), soutien psychologique, activité physique adaptée.",
    SHS, saisie=multiple("+Socio-esthétique", "+Prothèses capillaires", "+Soutien psychologique", "Isolement en chambre", "Arrêt des traitements")))
C(Carte("corp-a-cli1", "010-03", "methodologie", "Corps et examen clinique", "truefalse", 2,
    "Corps dans la pratique clinique : vrai ou faux ?",
    ["Évaluer"],
    ["Pudeur", "Regard"],
    "Clinique",
    "L’examen clinique engage le corps du patient : le regard médical l’objective, il faut veiller à ne pas réduire la personne à ses données. Pour les examens intimes : consentement, explication, déshabillage partiel, présence d’un tiers proposée.",
    SHS, saisie=vrai_faux("V Tiers proposé pour un examen intime | Tiers interdit pendant un examen intime", "V Déshabillage partiel privilégié | Déshabillage complet de principe", "V Consentement avant l’examen | Examen sans explication préalable")))
