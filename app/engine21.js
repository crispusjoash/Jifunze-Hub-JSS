// engine21.js: flip cards, redone. A real cut-out picture from the internet on the front, the notes on the back. White board, no cartoon icons.
//  card = { front:'Hammer', back:'text', img:'hammer' }   (img = file in art/web/cut; or `icon` of an old card, mapped below)
(function () {
  const MAP = { hammer: 'hammer', mallet: 't_rubber', screwdriver: 'screwdriver', spanner: 'spanner', punch: 'punch', pliers: 'pliers', gClamp: 'clamp', tongs: 'tongs', clip: 'clip', benchVice: 'vice', toolbox: 'toolbox',
    log: 'log', planks: 'planks', woodChair: 'chair', compostHeap: 'compost', recycleBin: 'bins', plasticBottle: 'plastic-bottle', tinCan: 'tin-can', glassBottle: 'glass-bottle', woodScraps: 'plank', eWaste: 'e-waste', rubble: 'rubble', foodWaste: 'food-waste', paperWaste: 'paper-waste' };
  const have = new Set(); const probe = (n) => new Promise((res) => { if (have.has(n)) return res(true); const i = new Image(); i.onload = () => { have.add(n); res(true); }; i.onerror = () => res(false); i.src = ART.cut(n); });
  kinds.cards = (p, v, api) => {
    const sc = el('div', 'scene board cardsboard'); v.append(sc); const N = p.cards.length; let seen = 0;
    sc.append(el('div', 'cb-title', p.title), el('div', 'cb-hint', 'Click each card to turn it over.'));
    const bar = el('div', 'cb-bar', `<span class="discovered">Discovered 0 / ${N}</span><span class="stars">${'★'.repeat(N)}</span>`); sc.append(bar);
    const cols = N <= 4 ? N : N <= 6 ? 3 : 4, rows = Math.ceil(N / cols), gw = cols === 3 ? 292 : cols === 4 ? 224 : 232, gh = rows > 1 ? 168 : 250, grid = el('div', 'cb-grid'); grid.style.gridTemplateColumns = `repeat(${cols}, ${gw}px)`; grid.style.gridAutoRows = gh + 'px'; sc.append(grid);
    p.cards.forEach((c, k) => { const name = c.img || MAP[c.icon]; const pic = name ? ART.cut(name) : null; const ic = pic ? `<img src="${pic}" alt="" draggable="false" onerror="this.replaceWith(Object.assign(document.createElement('div'),{className:'cb-ph',innerHTML:icon('${c.icon || ''}',74)||'${esc(c.front[0])}'}))">` : `<div class="cb-ph">${icon(c.icon, 74) || esc(c.front[0])}</div>`;
      const f = el('div', 'cb-card', `<div class="in"><div class="face f"><div class="pic">${ic}</div><div class="nm">${c.front}</div><div class="hint">click to turn over</div></div><div class="face b"><div class="nm2">${c.front}</div><div class="tx">${c.back}</div></div></div>`); f.style.animationDelay = (k * 0.12) + 's';
      let once = false; f.onclick = () => { f.classList.toggle('on'); sfx.play('flip'); if (!once) { once = true; f.classList.add('seen'); seen++; if (window.typeText) window.typeText(f.querySelector('.tx')); bar.querySelector('.discovered').textContent = `Discovered ${seen} / ${N}`; bar.querySelector('.stars').innerHTML = `<span class="on">${'★'.repeat(seen)}</span>${'★'.repeat(N - seen)}`; if (seen === N) { sfx.play('cheer'); api.unlock(); sc.append(el('div', 'fsn-bar ready', '<span>Click on next to proceed</span>')); } } }; grid.append(f); });
    sc.append(el('div', 'fsn-bar', '<span>Turn over every card to continue.</span>')); window.__cards = { flipAll: () => grid.querySelectorAll('.cb-card').forEach((n) => n.click()), get n() { return N; } };
    return { gate: true };
  };
})();
