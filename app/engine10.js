// engine10.js: business-plan template page (kinds.template). The learner fills each section of a plan by choosing the sentence that belongs there.
(function () {
  // p = { title, goal, sections:[{name, hint, options:[..], answer:index}] }
  kinds.template = (p, v, api) => {
    const { a, pn } = activity(p, v, p.title, ''); a.remove(); pn.style.cssText = 'left:14px;top:10px;width:986px;max-height:487px;padding:8px 14px';
    pn.querySelector('p') && pn.querySelector('p').remove();
    const pick = p.sections.map(() => -1); let solved = false, tries = 0;
    pn.insertAdjacentHTML('beforeend', `<div class="vgoal">${p.goal}</div><div class="tgrid"></div><div class="tbar"><button class="bchk">Check my plan</button><div class="vmsg"></div></div>`);
    const grid = pn.querySelector('.tgrid'), msg = pn.querySelector('.vmsg');
    p.sections.forEach((s, si) => { const box = el('div', 'tsec', `<b>${esc(s.name)}</b><small>${esc(s.hint || '')}</small>`);
      s.options.forEach((o, oi) => { const c = el('button', 'topt', esc(o)); c.dataset.s = si; c.dataset.o = oi; c.onclick = () => { if (solved) return; pick[si] = oi; box.querySelectorAll('.topt').forEach((x) => x.classList.toggle('sel', x === c)); box.classList.remove('bad'); sfx.play('click'); }; box.append(c); });
      grid.append(box); });
    const check = () => { tries++; if (solved) return; const bad = p.sections.map((s, i) => pick[i] !== s.answer);
      grid.querySelectorAll('.tsec').forEach((b, i) => b.classList.toggle('bad', bad[i] && pick[i] >= 0));
      if (pick.some((x) => x < 0)) { msg.className = 'vmsg bad'; msg.textContent = 'Choose one sentence for every section first.'; sfx.play('bad'); return; }
      if (bad.some(Boolean)) { const s = p.sections[bad.indexOf(true)]; msg.className = 'vmsg bad'; msg.textContent = `Not quite. Look again at the "${s.name}" section: ${s.hint || 'which sentence fits best?'}`; sfx.play('bad'); return; }
      solved = true; msg.className = 'vmsg good'; msg.textContent = 'Well done! Every section of the plan is complete and fits the business.'; sfx.play('cheer'); confetti(pn.closest('.scene')); api.record(tries <= 2); api.unlock(); };
    pn.querySelector('.bchk').onclick = check;
    window.__tpl = { pick: (s, o) => grid.querySelector(`.topt[data-s="${s}"][data-o="${o}"]`).click(), check, get solved() { return solved; }, msg: () => msg.textContent };
    return { gate: true };
  };
})();

// Flow diagrams for explore pages: img.tool = bplan | taxcycle | finmap. Boxes are { k, t (lines), x, y, c } on the same 520 x 400 frame as engine9.
(function () {
  const W = 520, H = 400, S = '#24113D', f = (x, y) => ({ x: x / W, y: y / H });
  const box = (b, w = 140, h = 60) => `<rect x="${b.x - w / 2}" y="${b.y - h / 2}" width="${w}" height="${h}" rx="12" fill="${b.c || '#fff4de'}" stroke="${S}" stroke-width="3"/>` + b.t.map((l, i) => `<text class="dg-t" x="${b.x}" y="${b.y + 5 + (i - (b.t.length - 1) / 2) * 17}" text-anchor="middle" style="font-weight:700;font-size:14px">${l}</text>`).join('');
  const arrow = (a, b) => { const dx = b.x - a.x, dy = b.y - a.y, L = Math.hypot(dx, dy) || 1, ux = dx / L, uy = dy / L, t = (u, v) => Math.min(Math.abs(70 / (u || 1e-6)), Math.abs(34 / (v || 1e-6))) + 4, s1 = t(ux, uy), x1 = a.x + ux * s1, y1 = a.y + uy * s1, x2 = b.x - ux * s1, y2 = b.y - uy * s1;
    return `<line x1="${x1}" y1="${y1}" x2="${x2 - ux * 8}" y2="${y2 - uy * 8}" stroke="${S}" stroke-width="3.5" stroke-linecap="round"/><path d="M${x2},${y2} L${x2 - ux * 14 - uy * 8},${y2 - uy * 14 + ux * 8} L${x2 - ux * 14 + uy * 8},${y2 - uy * 14 - ux * 8} Z" fill="${S}"/>`; };
  const defs = '';
  const g = (boxes, links, title) => ({ g: defs + `<text class="dg-t" x="260" y="26" text-anchor="middle" style="font-weight:800;font-size:17px">${title}</text>` + links.map(([a, b]) => arrow(boxes[a], boxes[b])).join('') + Object.values(boxes).map((b) => box(b)).join(''), at: Object.fromEntries(Object.entries(boxes).map(([k, b]) => [k, f(b.x - 68, b.y - 36)])) });
  const flows = {
    bplan: () => g({ summary: { x: 100, y: 110, t: ['Executive', 'summary'], c: '#e8d9ff' }, desc: { x: 260, y: 110, t: ['Business', 'description'] }, market: { x: 420, y: 110, t: ['Market and', 'competitors'], c: '#e8d9ff' }, product: { x: 100, y: 240, t: ['Products and', 'services'] }, marketing: { x: 260, y: 240, t: ['Marketing', 'plan'], c: '#e8d9ff' }, finance: { x: 420, y: 240, t: ['Financial', 'projection'] } },
      [['summary', 'desc'], ['desc', 'market'], ['market', 'finance', 30], ['finance', 'marketing'], ['marketing', 'product']], 'Parts of a business plan'),
    taxcycle: () => g({ people: { x: 100, y: 120, t: ['Citizens and', 'businesses'], c: '#e8d9ff' }, kra: { x: 260, y: 92, t: ['Pay taxes to', 'KRA'] }, gov: { x: 420, y: 120, t: ['Government', 'budget'], c: '#e8d9ff' }, services: { x: 420, y: 270, t: ['Schools, roads,', 'hospitals'] }, benefit: { x: 100, y: 270, t: ['Better lives and', 'business'], c: '#e8d9ff' } },
      [['people', 'kra', -20], ['kra', 'gov', -20], ['gov', 'services'], ['services', 'benefit'], ['benefit', 'people']], 'Where taxes go'),
    finmap: () => g({ you: { x: 260, y: 200, t: ['The entrepreneur'], c: '#e8d9ff' }, bank: { x: 100, y: 90, t: ['Banks'] }, ins: { x: 420, y: 90, t: ['Insurance'] }, sacco: { x: 100, y: 310, t: ['SACCOs'] }, mfi: { x: 420, y: 310, t: ['Microfinance'] } },
      [['you', 'bank'], ['you', 'ins'], ['you', 'sacco'], ['you', 'mfi']], 'Financial institutions in Kenya') };
  const prev = kinds.explore;
  kinds.explore = (p, v, api) => { const I = p.img || {}; if (!I.tool || !flows[I.tool]) return prev(p, v, api); const d = flows[I.tool](), html = OB.svg(W, H, `<rect x="4" y="4" width="512" height="392" rx="12" fill="#fffaf0" stroke="${S}" stroke-width="3"/>` + d.g, 'big');
    return prev({ ...p, img: { html }, parts: p.parts.map((pt) => (pt.at ? { ...pt, x: d.at[pt.at].x, y: d.at[pt.at].y } : pt)) }, v, api); };
})();
