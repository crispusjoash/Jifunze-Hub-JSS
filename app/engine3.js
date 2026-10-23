// engine3.js: drag-into-bins sort activity, label-reading question card, picture credits screen. Loaded after engine2.js.

// ---------- sort: drag each item into the right box (pointer drag, or click an item then a box)
kinds.sort = (p, v, api) => {
  const { a, pn } = activity(p, v, p.prompt, 'Drag each item into the right box (or click an item, then a box).');
  const bins = el('div', 'bins'), bank = el('div', 'sortbank'); let left = p.items.length, miss = 0, picked = null;
  const binEls = p.bins.map((b) => { const d = el('div', 'bin', `<div class="bhead">${b.icon ? icon(b.icon, 38) : ''}<b>${esc(b.label)}</b></div><div class="bitems"></div>`); d.dataset.k = b.id; bins.append(d); return d; });
  const drop = (chip, bin) => {
    if (chip.classList.contains('done')) return;
    if (bin.dataset.k === chip.dataset.bin) { chip.classList.add('done'); chip.classList.remove('pick'); bin.querySelector('.bitems').append(chip); picked = null; sfx.play('ok');
      if (--left === 0) { api.record(miss === 0); sfx.play('cheer'); confetti(v.querySelector('.scene')); cheer(a); api.unlock(); } }
    else { miss++; chip.classList.remove('pick'); picked = null; chip.classList.add('shake'); sfx.play('bad'); setTimeout(() => chip.classList.remove('shake'), 400); }
  };
  [...p.items.keys()].sort(() => Math.random() - 0.5).forEach((i) => { const it = p.items[i];
    const c = el('div', 'sitem', `${icon(it.icon, 54)}<span>${esc(it.label)}</span>`); c.dataset.bin = it.bin;
    c.onpointerdown = (e) => { if (c.classList.contains('done')) return; e.preventDefault(); const g = c.cloneNode(true); g.classList.add('ghost'); document.body.append(g); const x0 = e.clientX, y0 = e.clientY; let moved = false;
      const mv = (ev) => { g.style.left = ev.clientX + 'px'; g.style.top = ev.clientY + 'px'; if (Math.hypot(ev.clientX - x0, ev.clientY - y0) > 6) moved = true; binEls.forEach((b) => b.classList.remove('over')); const t = document.elementFromPoint(ev.clientX, ev.clientY), b = t && t.closest && t.closest('.bin'); if (b) b.classList.add('over'); };
      const up = (ev) => { removeEventListener('pointermove', mv); removeEventListener('pointerup', up); g.remove(); binEls.forEach((b) => b.classList.remove('over')); const t = document.elementFromPoint(ev.clientX, ev.clientY), b = t && t.closest && t.closest('.bin');
        if (moved && b) drop(c, b); else if (!moved) { bank.querySelectorAll('.sitem').forEach((x) => x.classList.remove('pick')); if (picked === c) picked = null; else { picked = c; c.classList.add('pick'); sfx.play('click'); } } };
      mv(e); addEventListener('pointermove', mv); addEventListener('pointerup', up); };
    bank.append(c); });
  binEls.forEach((b) => { b.onclick = (e) => { if (picked && !e.target.closest('.sitem')) drop(picked, b); }; });
  pn.append(bank, bins); return { gate: true };
};

// ---------- question label card (a safety label to read): q.label = { title, symbols:[icon keys], lines:[text] }
const _buildQuestion = buildQuestion;
window.buildQuestion = (q, label, o) => {
  const b = _buildQuestion(q, label, o);
  if (q.label) { const L = q.label; b.root.append(el('div', 'qlabel', `<div class="lhead">${esc(L.title)}</div><div class="lsym">${(L.symbols || []).map((s) => icon(s, 64)).join('')}</div><ul>${(L.lines || []).map((x) => `<li>${esc(x)}</li>`).join('')}</ul>`)); }
  return b;
};

// ---------- picture credits (from art/licence-log.json) with a link on the course menu
async function showCredits() {
  let rows = '';
  try { const log = await (await fetch('../art/licence-log.json')).json(); rows = log.map((e) => `<tr><td>${esc(e.file.split('/').pop())}</td><td>${esc(e.author || 'Unknown')}</td><td>${esc(e.license)}</td><td>${esc(e.source_page.replace('https://', ''))}</td></tr>`).join(''); } catch (_) { rows = '<tr><td colspan="4">Credits list unavailable.</td></tr>'; }
  overlay(`<h2>Picture credits</h2><p>Characters, scenes and most icons were created for ICT Learning with AI image tools and then edited.</p><p>The hazard pictograms, safety signs and photo below are public-domain files from Wikimedia Commons (the photo has been colour-graded and framed).</p><table class="lv" style="color:#FFF4DE"><tr><th>File</th><th>Author</th><th>Licence</th><th>Source</th></tr>${rows}</table>`);
}
const _courseMenu = courseMenu;
window.courseMenu = async function () { await _courseMenu(); addCreditsLink(); };
function addCreditsLink() { const m = view.querySelector('.map'); if (!m || m.querySelector('.credits-link')) return; const l = el('div', 'credits-link', 'Picture credits'); l.onclick = showCredits; m.append(l); }
addCreditsLink();
window.ictl.showCredits = showCredits;
window.ictl.courseMenu = window.courseMenu;
