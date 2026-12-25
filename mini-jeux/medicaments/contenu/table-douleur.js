'use strict';

// La table de mixage, famille « Douleur et inflammation » (objectifs 330-01, 330-16 et 330-17) : le corps seulement.
// Même format que table-tension.js ; « mention », écrite sur la boîte, dit la durée quand elle change la réponse.
{
  const zones = {
    tete: ['Tête', 150, 33, -1, 22],
    oeil: ['Œil', 177, 76, 1, 66],
    visage: ['Visage', 119, 110, -1, 92],
    bronches: ['Poumons', 126, 176, -1, 156],
    coeur: ['Cœur', 176, 180, 1, 176],
    foie: ['Foie', 124, 222, -1, 208],
    estomac: ['Estomac', 176, 225, 1, 222],
    sang: ['Prise de sang', 63, 242, -1, 252],
    rein: ['Reins', 120, 268, -1, 296],
    ventre: ['Intestin', 166, 267, 1, 316],
    vessie: ['Vessie', 144, 311, -1, 340],
    peau: ['Peau', 238, 236, 1, 268],
    os: ['Os', 180, 346, 1, 364],
  };
  const possible = 'Possible aussi, mais ce n’est pas l’effet à trouver ici.',
    longCours = 'Pas en quelques jours : cet effet vient avec les mois.',
    debut = 'Vrai, mais dès les premiers jours. Cherche ce qui vient avec les mois.',
    tousOpioides = (nom) => ({
      ventre: `Vrai pour tous les opioïdes. Cherche ce qui est propre ${nom}.`,
      tete: `Vrai pour tous les opioïdes. Cherche ce qui est propre ${nom}.`,
      bronches: `Vrai pour tous les opioïdes. Cherche ce qui est propre ${nom}.`,
      oeil: `Vrai pour tous les opioïdes. Cherche ce qui est propre ${nom}.`,
      vessie: possible,
    });

  contenus.douleur = {
    matiere: 'rhumato',
    classes: {
      ains: [
        'AINS non sélectif',
        'un AINS non sélectif',
        'Ibuprofène',
        'Kétoprofène',
        'Flurbiprofène',
        'Naproxène',
      ],
      coxib: ['Coxib', 'un AINS sélectif de la COX‑2', 'Célécoxib', 'Étoricoxib'],
      corticoideDebut: [
        'Corticoïde, premiers jours',
        'un corticoïde',
        'Prednisone',
        'Prednisolone',
        'Méthylprednisolone',
        'Dexaméthasone',
        'Bétaméthasone',
      ],
      corticoideLong: [
        'Corticoïde, au long cours',
        'un corticoïde',
        'Prednisone',
        'Prednisolone',
        'Méthylprednisolone',
      ],
      paracetamol: ['Paracétamol', 'un antalgique non opioïde', 'Paracétamol'],
      nefopam: ['Néfopam', 'un antalgique non opioïde', 'Néfopam'],
      opioide: [
        'Opioïde',
        'un opioïde',
        'Morphine',
        'Oxycodone',
        'Fentanyl',
        'Codéine',
        'Hydromorphone',
        'Poudre d’opium',
      ],
      tramadol: ['Tramadol', 'un opioïde faible', 'Tramadol'],
      methadone: ['Méthadone', 'un opioïde fort', 'Méthadone'],
    },
    niveaux: [
      {
        cle: 'edn-sprint-mini-table-douleur',
        nom: 'Le corps',
        quoi: 'Touche le corps là où chaque médicament peut se faire sentir',
        question: 'où peut-il se faire sentir ?',
        depart:
          'Touche la zone de chaque effet indésirable à connaître. Un voyant sur la boîte par effet à trouver, avant le drop.',
        tempos: [126, 130, 134, 138],
        cibles: zones,
        cartes: [
          [
            'ains',
            { estomac: 'Ulcère, saignement', rein: 'Insuffisance rénale' },
            'Sans prostaglandines, l’estomac et le rein perdent leur protection.',
            {
              rares: {
                coeur: 'Il retient l’eau et le sel, vrai aussi. Cherche ses deux grands dangers.',
                bronches: 'Asthme chez certains, vrai aussi. Cherche ses deux grands dangers.',
                peau: possible,
                foie: possible,
                sang: possible,
              },
            },
          ],
          [
            'coxib',
            { coeur: 'Infarctus, AVC', rein: 'Insuffisance rénale' },
            'Moins d’ulcères, mais des artères qui se bouchent. Le rein n’est pas épargné.',
            {
              rares: {
                estomac: 'Moins qu’avec un AINS non sélectif. Cherche ses deux grands dangers.',
                peau: possible,
                foie: possible,
                sang: possible,
              },
            },
          ],
          [
            'corticoideDebut',
            { tete: 'Insomnie, excitation', sang: 'Glycémie qui monte' },
            'Une prise le matin, et la glycémie à surveiller en fin de journée.',
            {
              mention: '5 jours',
              rares: {
                os: longCours,
                oeil: longCours,
                visage: longCours,
                peau: longCours,
                coeur: possible,
              },
            },
          ],
          [
            'corticoideLong',
            {
              os: 'Ostéoporose',
              oeil: 'Cataracte, glaucome',
              visage: 'Visage arrondi',
              peau: 'Peau fine, vergetures',
            },
            'Calcium et vitamine D dès le début, puis on mesure la densité des os.',
            {
              mention: '6 mois',
              rares: { sang: debut, tete: debut, coeur: possible, bronches: possible },
            },
          ],
          [
            'paracetamol',
            { foie: 'Nécrose du foie' },
            'En surdosage : jamais plus de 4 g par jour. Antidote : la N‑acétylcystéine.',
            { rares: { sang: possible, peau: possible } },
          ],
          [
            'nefopam',
            {
              oeil: 'Glaucome aigu',
              vessie: 'Rétention d’urine',
              tete: 'Convulsions',
            },
            'Ces trois risques sont aussi ses trois contre-indications.',
            {
              rares: {
                coeur: 'Il accélère le cœur, vrai aussi. Cherche ses contre-indications.',
                peau: 'Il fait transpirer, vrai aussi. Cherche ses contre-indications.',
              },
            },
          ],
          [
            'opioide',
            {
              ventre: 'Constipation',
              tete: 'Somnolence',
              bronches: 'Respiration lente',
              oeil: 'Pupilles serrées',
            },
            'La constipation ne passe pas : un laxatif dès le premier jour.',
            {
              rares: {
                estomac: 'Nausées, vrai aussi, mais elles passent en une semaine environ.',
                vessie: possible,
                peau: possible,
              },
            },
          ],
          [
            'tramadol',
            { tete: 'Convulsions', sang: 'Hypoglycémie' },
            'Il freine aussi la recapture de la sérotonine : attention avec un antidépresseur.',
            { rares: tousOpioides('au tramadol') },
          ],
          [
            'methadone',
            { coeur: 'Torsades de pointes' },
            'Il allonge le QT : un ECG avant de commencer, puis à dose stable.',
            { rares: tousOpioides('à la méthadone') },
          ],
        ],
      },
    ],
    courants: { tete: possible, estomac: possible },
    morceaux: [
      // Le baume : un dub au ralenti, basse ronde et accords à contretemps, pour une douleur qui s’éloigne.
      {
        id: 'table-baume',
        key: 43,
        scale: [0, 2, 3, 5, 7, 9, 10],
        swing: 0.1,
        kick: 'x... .... x... ..x.',
        snare: '.... x... .... x...',
        hat: '..x. ..xx ..x. .xx.',
        bass: { synth: 'sub', pattern: '0--. 0.4. ..3- 2.0.' },
        arp: 'triangle',
        lead: 'pluck',
        bright: 4700,
        stabs: true,
        chords: [
          [0, 3, 0, 6],
          [3, 2, 6, 0],
        ],
        melodies: [
          '4--- ..2. 3-2- 0... 4--- ..6. 5-4- ....',
          '..4. 6.4. 7--- ..6. ..5. 4.2. 3--- 2---',
          '0--- 2.4. ..5. 4--- 7--- 6.5. 4.2. 0---',
        ],
      },
    ],
  };
}
