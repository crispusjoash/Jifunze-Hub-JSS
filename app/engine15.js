// engine15.js: Fusion-style lesson pages on a white stage: HUB explorer, guide-character STORY, and a workbench SIMULATION.
//  hub:   { type:'hub', title, centre:{img,label}, spokes:[{label, img, text, kids:[{img,label}]}] }  play buttons around a picture; each opens a branch of round badges; Next unlocks when all are visited.
//  story: { type:'story', guide:'g_boy', side:'left', title, beats:[{ say:'text', pics:[{img,label}] }], bullets:[..] }  a cut-out guide talks in speech bubbles while round badges build a timeline.
//  sim:   { type:'sim', title, steps:[{ q, choices:[{img,label,ok}], explain }] }  a workbench window: pick the right object, a red box confirms it, then the next step.
(function () {
  const BLUE = '#0b6fb8', ring = (src, size, extra = '') => `<div class="fb" style="width:${size}px;height:${size}px;${extra}"><img src="${ART.cut(src)}" alt="" draggable="false"></div>`;
  const badge = (it, size) => `<div class="fbw" style="width:${size}px">${ring(it.img, size)}${it.label ? `<div class="fbl">${esc(it.label)}</div>` : ''}</div>`;
  const white = () => el('div', 'scene fsn');
  const bar = (msg) => el('div', 'fsn-bar', `<span>${esc(msg)}</span>`);
  const guideImg = (g, h) => `<img class="fguide" src="${ART.cut(g)}" style="height:${h}px" alt="" draggable="false">`;

  // ---------------------------------------------------------------- HUB
  // Positions of every badge are computed first and pushed apart by a small collision resolver, so nothing overlaps; then branches are revealed one by one.
  kinds.hub = (p, v, api) => {
    const sc = white(); v.append(sc); const N = p.spokes.length, seen = new Set(); let done = false;
    sc.append(el('div', 'fsn-title', p.title)); const W = 1014, CX = 507, CY = 232, fast = () => !!window.ictlFast;
    const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); svg.setAttribute('class', 'fsn-lines'); svg.setAttribute('viewBox', '0 0 1014 507'); sc.append(svg);
    const note = el('div', 'fsn-note', ''), bottom = bar('Click each play button to explore. Every branch must be opened.');
    // --- layout
    const base = N <= 4 ? -90 + 180 / N : -90, boxes = [{ id: 'c', x: CX, y: CY, w: 170, h: 200, fixed: true }];
    const sp = p.spokes.map((s, i) => { const a = (base + i * 360 / N) * Math.PI / 180, u = [Math.cos(a), Math.sin(a)], px = CX + u[0] * (N <= 4 ? 250 : 320), py = CY + u[1] * (N <= 4 ? 140 : 160); const b = { id: 's' + i, x: px, y: py, w: 112, h: 118 }; boxes.push(b);
      const k = (s.kids || []).map((kid, j) => { const off = (j - ((s.kids || []).length - 1) / 2) * 118, kb = { id: `k${i}_${j}`, x: px + u[0] * 130 - u[1] * off, y: py + u[1] * 118 + u[0] * off, w: 108, h: 112, owner: i }; boxes.push(kb); return kb; }); return { s, a, b, k }; });
    for (let it = 0; it < 160; it++) { let moved = false;
      for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) { const A = boxes[i], B = boxes[j]; const ox = (A.w + B.w) / 2 + 6 - Math.abs(A.x - B.x), oy = (A.h + B.h) / 2 + 6 - Math.abs(A.y - B.y); if (ox <= 0 || oy <= 0) continue;
        const ax = A.fixed ? 0 : B.fixed ? 1 : 0.5, bx = 1 - ax, sx = A.x <= B.x ? -1 : 1, sy = A.y <= B.y ? -1 : 1; if (ox < oy) { A.x += sx * ox * ax; B.x -= sx * ox * bx; } else { A.y += sy * oy * ax; B.y -= sy * oy * bx; } moved = true; }
      boxes.forEach((b) => { if (b.fixed) return; b.x = Math.max(b.w / 2 + 8, Math.min(W - b.w / 2 - 8, b.x)); b.y = Math.max(92 + b.h / 2 - 20, Math.min(404 - b.h / 2 + 24, b.y)); }); if (!moved) break; }
    // --- draw
    const centre = el('div', 'fsn-centre', badge(p.centre, 150)); centre.style.left = CX + 'px'; centre.style.top = CY + 'px'; sc.append(centre); sc.append(note, bottom);
    const line = (x1, y1, x2, y2) => { const l = document.createElementNS('http://www.w3.org/2000/svg', 'line'); l.setAttribute('x1', x1); l.setAttribute('y1', y1); l.setAttribute('x2', x2); l.setAttribute('y2', y2); l.setAttribute('class', 'fsn-line'); l.style.setProperty('--len', Math.hypot(x2 - x1, y2 - y1)); svg.append(l); };
    sp.forEach(({ s, b, k }, i) => {
      const node = el('button', 'fsn-play', '<i>▶</i>'); node.style.left = b.x + 'px'; node.style.top = (b.y - 12) + 'px'; node.title = ''; sc.append(node);
      const lbl = el('div', 'fsn-spoke-label', esc(s.label)); lbl.style.left = b.x + 'px'; lbl.style.top = (b.y + 26) + 'px'; sc.append(lbl);
      node.onclick = () => { if (node.dataset.open) return; node.dataset.open = 1; sfx.play('click'); line(CX, CY, b.x, b.y - 12);
        const sb = el('div', 'fsn-spoke', badge({ img: s.img, label: '' }, 76)); sb.style.left = b.x + 'px'; sb.style.top = (b.y - 12) + 'px'; sc.append(sb); node.classList.add('gone'); lbl.classList.add('on');
        k.forEach((kb, j) => setTimeout(() => { line(b.x, b.y - 12, kb.x, kb.y - 12); const kk = el('div', 'fsn-kid', badge(s.kids[j], 70)); kk.style.left = kb.x + 'px'; kk.style.top = (kb.y - 12) + 'px'; sc.append(kk); sfx.play('click'); }, fast() ? 10 : 160 + j * 170));
        note.innerHTML = `<b>${esc(s.label)}</b> ${s.text || ''}`; note.classList.add('on'); seen.add(i);
        if (seen.size === N && !done) { done = true; setTimeout(() => { api.record(true); sfx.play('cheer'); bottom.innerHTML = '<span>Click on next to proceed</span>'; bottom.classList.add('ready'); api.unlock(); }, fast() ? 20 : 1000 + 170 * 3); } };
    });
    window.__hub = { click: () => [...sc.querySelectorAll('.fsn-play')].forEach((n) => n.click()), get done() { return done; } };
    return { gate: true };
  };

  // ---------------------------------------------------------------- STORY
  kinds.story = (p, v, api) => {
    const sc = white(); v.append(sc); const fast = () => !!window.ictlFast, left = (p.side || 'left') === 'left', B = p.beats.length;
    sc.append(el('div', 'fsn-title', p.title || ''));
    const g = el('div', 'fsn-guide ' + (left ? 'l' : 'r'), guideImg(p.guide, p.gh || 360)); sc.append(g);
    const bub = el('div', 'fsn-bubble ' + (left ? 'l' : 'r'), '<span></span>'); sc.append(bub);
    const stagePics = el('div', 'fsn-pics'); sc.append(stagePics); const bottom = bar(''); sc.append(bottom);
    const ctrl = el('div', 'vbar2 fsn-ctrl', '<button class="vb-play">⏸</button><button class="vb-re">↻</button><div class="vb-track"><i></i></div><span class="vb-note">Playing</span>'); sc.append(ctrl);
    const fill = ctrl.querySelector('.vb-track i'), pb = ctrl.querySelector('.vb-play'), note = ctrl.querySelector('.vb-note'); let k = -1, timer = null, paused = false, finished = false, sum = null;
    const say = (t) => { const s = bub.querySelector('span'); s.innerHTML = t; bub.classList.remove('on'); void bub.offsetWidth; bub.classList.add('on'); s.dataset.typed = ''; if (!fast()) quickType(s, 2.2); };
    const place = (pics) => { pics.forEach((it, i) => { const w = el('div', 'fsn-pic', badge(it, p.badge || 104)); stagePics.append(w); const n = stagePics.children.length; w.style.animationDelay = (fast() ? 0 : i * 0.35) + 's'; }); };
    const finish = () => { finished = true; clearTimeout(timer); pb.disabled = true; pb.textContent = '▶'; note.textContent = 'Done'; fill.style.width = '100%'; bottom.innerHTML = '<span>Click on next to proceed</span>'; bottom.classList.add('ready'); api.record(true); api.unlock();
      if (p.bullets) setTimeout(() => { if (sum) return; stagePics.classList.add('dim'); sum = el('div', 'card psummary dsum', `<div class="head"><i></i><i></i><i></i></div><div class="body"><h3>${p.title}</h3><ul>${p.bullets.map((b) => `<li>${b}</li>`).join('')}</ul></div>`); fitCls(sum, p.bullets.join(' ').length); sc.append(sum); }, fast() ? 30 : 1600); };
    const step = () => { if (paused || finished) return; k++; if (k >= B) return finish(); const bt = p.beats[k]; say(bt.say || ''); if (bt.pics) place(bt.pics); fill.style.width = Math.round((k + 1) / B * 100) + '%'; sfx.play('click'); timer = setTimeout(step, fast() ? 120 : 1800 + (bt.say || '').length * 42 + (bt.pics ? bt.pics.length * 350 : 0)); };
    const start = () => { clearTimeout(timer); k = -1; paused = false; finished = false; pb.disabled = false; pb.textContent = '⏸'; note.textContent = 'Playing'; stagePics.innerHTML = ''; stagePics.classList.remove('dim'); if (sum) { sum.remove(); sum = null; } bub.classList.remove('on'); bottom.classList.remove('ready'); bottom.innerHTML = '<span></span>'; timer = setTimeout(step, 500); };
    pb.onclick = () => { if (finished) return; paused = !paused; pb.textContent = paused ? '▶' : '⏸'; note.textContent = paused ? 'Paused' : 'Playing'; if (paused) clearTimeout(timer); else { k = Math.max(-1, k - 1); step(); } };
    ctrl.querySelector('.vb-re').onclick = start; start();
    return { advance: () => { if (!finished) { clearTimeout(timer); k = B - 1; p.beats.forEach((b, i) => { if (i > k - 0 && false) return; }); stagePics.innerHTML = ''; p.beats.forEach((b) => b.pics && place(b.pics)); say(p.beats[B - 1].say || ''); finish(); return true; } return false; } };
  };

  // ---------------------------------------------------------------- SIM (workbench)
  kinds.sim = (p, v, api) => {
    const sc = white(); v.append(sc); const S = p.steps.length; let k = 0, tries = 0, finished = false, locked = false;
    sc.append(el('div', 'fsn-title', p.title));
    const win = el('div', 'fsn-win', `<div class="fsn-wbar"><b>${esc(p.window || 'Workbench')}</b><span><i></i><i></i><i></i></span></div><div class="fsn-wbody"></div>`); sc.append(win);
    const body = win.querySelector('.fsn-wbody'), q = el('div', 'fsn-q', ''), shelf = el('div', 'fsn-shelf'), exp = el('div', 'fsn-explain', ''), nxt = el('button', 'fsn-next', 'Next step ▶'); body.append(q, shelf, exp, nxt);
    const bottom = bar('Choose the correct object to continue.'); sc.append(bottom); const dots = el('div', 'fsn-steps', p.steps.map(() => '<i></i>').join('')); sc.append(dots);
    const show = () => { locked = false; const s = p.steps[k]; q.innerHTML = `<span class="n">Step ${k + 1} of ${S}</span> ${s.q}`; exp.classList.remove('on'); nxt.classList.remove('on'); shelf.innerHTML = '';
      [...dots.children].forEach((d, i) => { d.classList.toggle('done', i < k); d.classList.toggle('cur', i === k); });
      s.choices.forEach((c) => { const b = el('button', 'fsn-choice', `${ring(c.img, 96)}<div class="fbl">${esc(c.label)}</div>`); b.onclick = () => { if (locked) return; sfx.play('click');
          if (c.ok) { locked = true; b.classList.add('right'); b.insertAdjacentHTML('beforeend', '<em class="tick">✔</em>'); exp.innerHTML = s.explain || ''; exp.classList.add('on'); sfx.play('cheer'); const last = k === S - 1; nxt.textContent = last ? 'Finish ✓' : 'Next step ▶'; nxt.classList.add('on'); }
          else { tries++; b.classList.add('wrong'); sfx.play('bad'); setTimeout(() => b.classList.remove('wrong'), 600); exp.innerHTML = c.msg || 'Not quite. Look at the job again and try another.'; exp.classList.add('on', 'bad'); setTimeout(() => exp.classList.remove('bad'), 1500); } }; shelf.append(b); }); };
    nxt.onclick = () => { if (k === S - 1) { if (!finished) { finished = true; nxt.classList.remove('on'); bottom.innerHTML = '<span>Click on next to proceed</span>'; bottom.classList.add('ready'); api.record(tries <= 2); [...dots.children].forEach((d) => d.classList.add('done')); api.unlock(); } return; } k++; show(); };
    window.__sim = { step: () => { const s = p.steps[k]; const i = s.choices.findIndex((c) => !c.ok), j = s.choices.findIndex((c) => c.ok); const bs = shelf.querySelectorAll('.fsn-choice'); if (i >= 0) bs[i].click(); bs[j].click(); nxt.click(); }, get done() { return finished; }, get steps() { return S; } };
    show(); return { gate: true };
  };
})();
