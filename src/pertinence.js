'use strict';

// Chance de tomber aux EDN, le même repère sur tout le site (demande de l’auteur, 2026-12-30) :
// cinq barres et un pourcentage, le détail au survol ou au toucher. Le pourcentage est la chance
// qu’au moins une question porte dessus à la prochaine session. Chiffres : data/pertinence.js,
// produit par tools/build_pertinence.js. Voir PASSATION.md, « Chance de tomber ».
//
//   pertinence.deItem(card.item)            un item du programme
//   pertinence.dePage('cours/nerfs.html')   un cours ou un mini-jeu
//   … , { court: true })                    les barres seules, là où la place manque
// Les cartes des menus et l’écran de départ des cours et des mini-jeux se complètent seuls.
const pertinence = (() => {
  // Au plus près de 5 : l’estimation ne vaut pas mieux.
  const enChiffres = (chance) => (chance > 0.95 ? '> 95 %' : Math.max(5, Math.round(chance * 20) * 5) + ' %');
  const barres = (chance) => Math.min(5, 1 + Math.floor(chance * 5));
  const enListe = (mots) => (mots.length > 1 ? mots.slice(0, -1).join(', ') + ' et ' + mots.at(-1) : mots[0]);
  const node = (tag, text, className) => {
    const n = document.createElement(tag);
    if (text !== undefined) n.textContent = text;
    if (className) n.className = className;
    return n;
  };

  // lignes : ce que dit la bulle, sous la chance.
  function creer(chance, lignes, { court = false } = {}) {
    const chip = node('span', undefined, 'pertinence');
    const jauge = node('i');
    for (let n = 1; n <= 5; n++) jauge.append(node('b', undefined, n <= barres(chance) ? 'on' : ''));
    chip.append(jauge);
    if (!court) chip.append(node('span', 'EDN ' + enChiffres(chance)));
    const phrase =
      chance >= 1 ? 'Tombe à chaque session' : `${enChiffres(chance).replace('> ', 'Plus de ')} de chances de tomber à la prochaine session`;
    chip.setAttribute('role', 'img');
    chip.setAttribute('aria-label', [phrase, ...lignes].join('. '));
    chip.detail = [phrase, ...lignes];
    return chip;
  }
  function deItem(item, options) {
    const connu = ednPertinence.items[item];
    if (!connu) return null;
    const [chance, vues] = connu;
    const lignes = [];
    const titre = options?.titre;
    if (titre) lignes.push(titre);
    if (chance < 1)
      lignes.push(
        vues.length === ednPertinence.sessions.length
          ? `Tombé à chaque session depuis ${ednPertinence.sessions[0]}`
          : vues.length
            ? `Tombé en ${enListe(vues)}`
            : `Pas tombé depuis ${ednPertinence.sessions[0]}`,
      );
    return creer(chance, lignes, options);
  }
  function dePage(page, options) {
    const connu = ednPertinence.jeux[page];
    if (!connu) return null;
    const [chance, questions, items] = connu;
    const n = Math.round(questions);
    const lignes = [
      n > 1 ? `Environ ${n} questions par session` : n === 1 ? 'Environ une question par session' : 'Moins d’une question par session',
    ];
    lignes.push(...items.map(([id, titre]) => `Item ${id} · ${titre}`));
    return creer(chance, lignes, options);
  }

  // ---------------------------------------------------------------- la bulle
  const bulle = node('div', undefined, 'pertinence-bulle');
  bulle.popover = 'manual';
  document.body.append(bulle);
  let montree = null;
  function montrer(chip) {
    montree = chip;
    const [phrase, ...lignes] = chip.detail;
    bulle.replaceChildren(node('strong', phrase), ...lignes.map((l) => node('span', l)), node('small', `Estimation d’après les sujets officiels ${ednPertinence.sessions[0]}-${ednPertinence.sessions.at(-1)}`));
    // Dans l’élément en plein écran, sinon elle resterait derrière.
    (document.fullscreenElement ?? document.body).append(bulle);
    bulle.showPopover();
    const r = chip.getBoundingClientRect(), b = bulle.getBoundingClientRect();
    const x = Math.max(8, Math.min(innerWidth - b.width - 8, r.left + r.width / 2 - b.width / 2));
    const y = r.top - b.height - 8 >= 8 ? r.top - b.height - 8 : Math.min(innerHeight - b.height - 8, r.bottom + 8);
    bulle.style.transform = `translate(${Math.round(x)}px, ${Math.round(y)}px)`;
  }
  function cacher() {
    if (!montree) return;
    montree = null;
    if (bulle.matches(':popover-open')) bulle.hidePopover();
  }
  const vise = (e) => (e.target instanceof Element ? e.target.closest('.pertinence') : null);
  addEventListener('pointerover', (e) => {
    if (e.pointerType !== 'mouse') return;
    const chip = vise(e);
    if (chip !== montree) chip ? montrer(chip) : cacher();
  });
  // Au doigt : toucher le repère montre la bulle, sans ouvrir la carte qui le porte.
  addEventListener(
    'click',
    (e) => {
      const chip = e.pointerType === 'touch' || e.pointerType === 'pen' ? vise(e) : null;
      if (!chip) {
        if (e.pointerType) cacher();
        return;
      }
      e.preventDefault();
      e.stopPropagation();
      if (chip === montree) cacher();
      else {
        cacher();
        montrer(chip);
      }
    },
    true,
  );
  addEventListener('scroll', cacher, true);
  addEventListener('keydown', cacher, true);
  document.addEventListener('fullscreenchange', cacher);
  // Le repère a disparu (question suivante, écran fermé) : sa bulle aussi.
  setInterval(() => montree && !montree.checkVisibility() && cacher(), 300);

  // ---------------------------------------------------------------- menus et écrans de départ
  for (const carte of document.querySelectorAll('a.carte[href]')) {
    const chip = dePage(carte.getAttribute('href'));
    if (chip) carte.querySelector('strong').after(chip);
  }
  const depart = document.querySelector('#accueil > strong');
  if (depart) {
    const [dossier, fichier] = location.pathname.split('/').slice(-2);
    const chip = dePage(`${dossier}/${fichier}${location.search}`) ?? dePage(`${dossier}/${fichier}`);
    if (chip) depart.after(chip);
  }
  return { deItem, dePage };
})();
