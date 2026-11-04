// engine5.js: Fusion-style teaching.
//  - notes pages PLAY like a video: one point at a time as a large caption, then ALL the points appear together as a summary card.
//  - explore pages: a picture (character, object or scene) with numbered play buttons; click one and an arrow is drawn to that part
//    with what it does; when every part has been seen, everything is listed together.
// Loaded after engine4.js; replaces kinds.notes.

const fitCls = (card, chars) => { if (chars > 300) card.classList.add(chars > 520 ? 'tighter' : 'tight'); };

// ---------- presenter (notes)
kinds.notes = (p, v, api) => {
  const sc = stage(p); sc.classList.add('presenting'); v.append(sc);
  const a = actor(sc, p.char || 'zuri', 700, p.pose || 'wave', 260), N = p.bullets.length;
  const title = el('div', 'ptitle', p.title), cap = el('div', 'pcap'), dots = el('div', 'pdots', p.bullets.map(() => '<i></i>').join(''));
  const bar = el('div', 'vbar2 pbar', '<button class="vb-play" title="Pause / play">⏸</button><button class="vb-re" title="Replay">↻</button><div class="vb-track"><i></i></div><span class="vb-note">Playing</span>');
  sc.append(title, cap, dots, bar); a.classList.add('talking');
  const fill = bar.querySelector('.vb-track i'), pb = bar.querySelector('.vb-play'), note = bar.querySelector('.vb-note');
  let i = -1, timer = null, tp = null, paused = false, finished = false, summary = null;
  const stop = () => { clearTimeout(timer); if (tp) { tp.pause(); tp = null; } narr.stop(); };
  const prog = (f) => { fill.style.width = Math.round(f * 100) + '%'; };
  function summarise() {
    finished = true; stop(); cap.classList.remove('on'); title.classList.add('gone'); a.classList.remove('talking'); pb.textContent = '▶'; pb.disabled = true; prog(1); note.textContent = 'All the points';
    [...dots.children].forEach((d) => { d.classList.add('on'); d.classList.remove('cur'); });
    summary = el('div', 'card psummary', `<div class="head"><i></i><i></i><i></i></div><div class="body"><h3>${p.title}</h3><ul>${p.bullets.map((b) => `<li>${b}</li>`).join('')}</ul></div>`);
    fitCls(summary, p.bullets.join(' ').length + p.title.length); sc.append(summary);
    summary.querySelectorAll('li').forEach((li, k) => { li.style.opacity = 0; li.style.animation = `fadeup .4s ${0.15 + k * 0.12}s forwards`; });
  }
  function point(k) {
    if (finished) return; i = k; cap.className = `pcap v${k % 8} t${(k * 3 + 1) % 8}`; cap.dataset.n = k + 1; cap.innerHTML = `<div class="pnum">Point ${k + 1} of ${N}</div><div class="ptext">${p.bullets[k]}</div>`; cap.getBoundingClientRect(); cap.classList.add('on');
    [...dots.children].forEach((d, j) => { d.classList.toggle('on', j < k); d.classList.toggle('cur', j === k); }); prog(k / N); sfx.play('click');
    const txt = cap.querySelector('.ptext'), plain = txt.textContent;
    tp = textPlayer([{ el: txt }], { speed: 2.4, narrate: false, onDone: () => {
      let n = 0; const spoken = narr.has(plain) || window.__speakLog, need = narr.on && spoken ? 2 : 1;  // wait for the reading time, and for the voice when read-aloud is on
      const go = () => { if (++n < need || paused || finished) return; cap.classList.remove('on'); timer = setTimeout(() => { k + 1 < N ? point(k + 1) : summarise(); }, 420); };
      timer = setTimeout(go, 900 + plain.length * 32); if (narr.on && !narr.speak(plain, go)) go();
    } });
  }
  const start = () => { paused = false; finished = false; i = -1; stop(); if (summary) { summary.remove(); summary = null; } title.classList.remove('gone'); pb.disabled = false; pb.textContent = '⏸'; note.textContent = 'Playing'; a.classList.add('talking'); [...dots.children].forEach((d) => d.classList.remove('on', 'cur')); prog(0); timer = setTimeout(() => point(0), 700); };
  pb.onclick = () => { if (finished) return; if (!paused) { paused = true; clearTimeout(timer); tp && tp.pause(); narr.stop(); pb.textContent = '▶'; note.textContent = 'Paused'; a.classList.remove('talking'); } else { paused = false; pb.textContent = '⏸'; note.textContent = 'Playing'; a.classList.add('talking'); point(Math.max(0, i)); } };
  bar.querySelector('.vb-re').onclick = start;
  start();
  return { advance: () => { if (!finished) { summarise(); return true; } return false; } };
};

// ---------- explore: play buttons + arrows (Fusion-style "parts of ..." pages)
// p.img = { kind:'char'|'icon'|'scene'|'html', key, pose, html, h }  p.parts = [{ x, y, label, text }]  (x, y are fractions of the picture)
kinds.explore = (p, v, api) => {
  const sc = stage(p); sc.classList.add('exploring'); v.append(sc);
  const N = p.parts.length, seen = new Set(); let cur = -1, sumTimer = null, finished = false;
  const area = el('div', 'xarea'), wrap = el('div', 'xwrap'); sc.append(area); area.append(wrap);
  let media; const I = p.img || {};
  if (I.html) { media = el('div', 'xhtml', I.html.replace(/\{\{icon:([\w-]+):(\d+)\}\}/g, (m, k, n) => icon(k, +n))); }
  else { const url = I.kind === 'char' ? ART.char(I.key, I.pose) : I.kind === 'icon' ? ART.icon(I.key) : I.kind === 'pic' ? ART.pic(I.key) : ART.scene(I.key); media = el('img', 'ximg'); media.src = url || ''; media.draggable = false;
    const size = () => { const land = media.naturalWidth / (media.naturalHeight || 1) > 575 / 450; media.style.width = land ? '575px' : 'auto'; media.style.height = land ? 'auto' : (I.h || 450) + 'px'; }; media.onload = size; if (media.complete) size(); }
  wrap.append(media);
  const panel = el('div', 'xpanel', `<h2>${esc(p.title)}</h2><p class="xhint">${esc(p.hint || 'Click each play button to see what that part does.')}</p>${p.credit ? `<p class="xcredit">${esc(p.credit)}</p>` : ''}<div class="xcall"></div><div class="xchips"></div>`); sc.append(panel);
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); svg.setAttribute('class', 'xarrows'); svg.setAttribute('viewBox', '0 0 1014 507'); sc.append(svg);
  const call = panel.querySelector('.xcall'), chips = panel.querySelector('.xchips'), hots = [];
  quickType(panel.querySelector('h2'), 2.6);
  p.parts.forEach((pt, k) => { const b = el('button', 'xhot', `<span class="xn">${k + 1}</span><i>▶</i>`); b.style.left = pt.x * 100 + '%'; b.style.top = pt.y * 100 + '%'; b.title = ''; b.onclick = (e) => { e.stopPropagation(); select(k); }; wrap.append(b); hots.push(b);
    const c = el('span', 'xchip', String(k + 1)); chips.append(c); c.onclick = () => select(k); });
  const scale = () => sc.getBoundingClientRect().width / 1014;
  const centre = (node) => { const sr = sc.getBoundingClientRect(), r = node.getBoundingClientRect(), k = scale(); return { x: (r.left + r.width / 2 - sr.left) / k, y: (r.top + r.height / 2 - sr.top) / k }; };
  function arrow(k) {
    svg.innerHTML = ''; const to = centre(hots[k]), from = (() => { const sr = sc.getBoundingClientRect(), r = call.getBoundingClientRect(), s = scale(); return { x: (r.left - sr.left) / s - 4, y: (r.top - sr.top) / s + 26 }; })();
    const cx = (from.x + to.x) / 2, cy = from.y - Math.abs(from.x - to.x) * 0.08, dx = to.x - cx, dy = to.y - cy, d = Math.hypot(dx, dy) || 1, ex = to.x - (dx / d) * 24, ey = to.y - (dy / d) * 24, ang = Math.atan2(dy, dx) * 180 / Math.PI;
    const path = document.createElementNS('http://www.w3.org/2000/svg', 'path'); path.setAttribute('d', `M${from.x},${from.y} Q${cx},${cy} ${ex},${ey}`); path.setAttribute('class', 'xline'); svg.append(path);
    let len = 0; try { len = path.getTotalLength(); } catch (err) { /* the page was left while it was drawing */ } path.style.strokeDasharray = len; path.style.strokeDashoffset = len; path.getBoundingClientRect(); path.style.transition = 'stroke-dashoffset .7s ease'; path.style.strokeDashoffset = 0;
    const head = document.createElementNS('http://www.w3.org/2000/svg', 'polygon'); head.setAttribute('points', '0,0 -22,-9 -22,9'); head.setAttribute('class', 'xhead'); head.setAttribute('transform', `translate(${ex},${ey}) rotate(${ang})`); svg.append(head);
    const dot = document.createElementNS('http://www.w3.org/2000/svg', 'circle'); dot.setAttribute('cx', from.x); dot.setAttribute('cy', from.y); dot.setAttribute('r', 5); dot.setAttribute('class', 'xdot'); svg.append(dot);
  }
  function showSummary() {
    panel.classList.add('summary'); call.innerHTML = `<h3>Everything you found</h3><ol class="xsum">${p.parts.map((pt) => `<li><b>${pt.label}</b> ${pt.text}</li>`).join('')}</ol>`; svg.innerHTML = '';
    call.querySelectorAll('li').forEach((li, k) => { li.style.opacity = 0; li.style.animation = `fadeup .4s ${k * 0.15}s forwards`; });
  }
  function select(k) {
    clearTimeout(sumTimer); sfx.play('click'); panel.classList.remove('summary'); cur = k; seen.add(k); hots.forEach((h, j) => { h.classList.toggle('on', j === k); h.classList.toggle('done', seen.has(j)); }); [...chips.children].forEach((c, j) => { c.classList.toggle('on', j === k); c.classList.toggle('done', seen.has(j)); });
    const pt = p.parts[k]; call.innerHTML = `<h3><span class="xbadge">${k + 1}</span>${pt.label}</h3><div class="xtext">${pt.text}</div>`; quickType(call.querySelector('.xtext'), 2.2); setTimeout(() => arrow(k), 40); const say = `${pt.label}. ${call.querySelector('.xtext').textContent}`; if (narr.on) narr.speak(say, null);
    if (seen.size === N) { if (!finished) { finished = true; api.record(true); sfx.play('cheer'); api.unlock(); } sumTimer = setTimeout(() => { if (cur === k) showSummary(); }, narr.on && !window.ictlFast ? 9000 : 4200); }
  }
  return { gate: true };
};
