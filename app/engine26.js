// engine26.js: the notes presentation kit, modelled on Fusion ICT's screen families (see FUSION-NOTES-STYLES.md).
//   npad      notepad + acting picture: one idea per screen in a notepad card; one big picture that highlights / rings what each sentence is about
//   reveal    key points revealed one at a time on the notepad, each lighting its own picture
//   explorer  guided click-to-explore: a cluster of pictures round a centre (items) or numbered points on one picture (points);
//             the next one is ringed red, seen ones go green, the info box updates, Next unlocks when all are seen
//   showme    watch a task: the steps play on the picture as numbered callouts
//   tryit     do the task: for each step click the right picture or point; Hint rings the answer
//   compare   two-part screen: side A, then side B, then the key difference
//   activity  "Your Activity Zone": an applied task with materials, numbered steps to tick off and a safety note
// Shared picture scene: items [{img, x, y, w, label}] in a 640x452 area (x, y, w in area pixels); a ring is {i, x, y, r} with x, y as fractions of item i.
(function () {
  const AW = 640, AH = 452, fast = () => !!window.ictlFast;
  // pictures: 'name' = cut-out photo; 'icon:key' / 'pic:key' = module icons and photos; 'char:name[:pose]' = guide character
  const imgSrc = (k) => { if (!k) return ''; const m = /^(icon|pic|char):(.+)$/.exec(k); if (!m) return ART.cut(k); if (m[1] === 'icon') return ART.icon(m[2]) || ART.pic(m[2]) || ''; if (m[1] === 'pic') return ART.pic(m[2]) || ART.icon(m[2]) || ''; const [c, pose] = m[2].split(':'); return ART.char(c, pose || 'wave'); };
  window.__imgSrc = imgSrc;
  const gloss = (html, mod) => {   // glossary words in notepad text: coloured and clickable, like Fusion's pink glossary links
    const g = (mod && mod.glossary) || []; let out = html;
    g.forEach((x) => { const term = x.term || x.word || x[0]; if (!term || out.includes('data-gl="' + term + '"')) return; const rx = new RegExp(`(^|[^\\w>])(${term.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}(?:s|es)?)(?![\\w<])`, 'i'); out = out.replace(rx, `$1<span class="gl" data-gl="${esc(term)}">$2</span>`); });
    return out;
  };
  const glossPop = (root, mod) => root.addEventListener('click', (e) => { const s = e.target.closest('.gl'); if (!s) return; const g = ((mod && mod.glossary) || []).find((x) => (x.term || x.word || x[0]) === s.dataset.gl); if (!g) return; root.querySelectorAll('.gl-pop').forEach((n) => n.remove()); const pop = el('div', 'gl-pop', `<b>${esc(s.dataset.gl)}</b>${esc(g.def || g.meaning || g[1] || '')}`); const r = s.getBoundingClientRect(), b = root.getBoundingClientRect(), k = b.width / root.offsetWidth; pop.style.left = Math.min((r.left - b.left) / k, root.offsetWidth - 280) + 'px'; pop.style.top = ((r.bottom - b.top) / k + 6) + 'px'; root.append(pop); setTimeout(() => pop.remove(), 5000); });
  const scene = (items, cls) => { const a = el('div', 'kp-area ' + (cls || '')); (items || []).forEach((it, i) => { const f = el('figure', 'kp-item', `<img src="${imgSrc(it.img)}" alt="" draggable="false">${it.label ? `<figcaption>${esc(it.label)}</figcaption>` : ''}<i class="kp-ring"></i><em class="kp-tag"></em>`); f.style.cssText = `left:${it.x}px;top:${it.y}px;width:${it.w}px`; f.dataset.i = i; if (/^char:/.test(it.img || '')) f.classList.add('is-char'); a.append(f); }); return a; };
  const light = (area, on) => area.querySelectorAll('.kp-item').forEach((f, i) => { const lit = !on || on.includes(i); f.classList.toggle('dim', !lit); f.classList.toggle('lit', !!on && lit); });
  const ring = (area, rg, tag) => { area.querySelectorAll('.kp-ring').forEach((n) => n.classList.remove('on')); area.querySelectorAll('.kp-tag').forEach((n) => n.classList.remove('on')); if (!rg) return; const f = area.querySelectorAll('.kp-item')[rg.i]; if (!f) return; const r = f.querySelector('.kp-ring'), t = f.querySelector('.kp-tag'); r.style.cssText = `left:${rg.x * 100}%;top:${rg.y * 100}%;width:${(rg.r || 30) * 2}px;height:${(rg.r || 30) * 2}px`; void r.offsetWidth; r.classList.add('on'); if (tag) { t.textContent = tag; t.style.cssText = `left:${rg.x * 100}%;top:calc(${rg.y * 100}% + ${(rg.r || 30) + 6}px)`; t.classList.add('on'); } };
  const pad0 = (title, cls) => el('div', 'kp-pad ' + (cls || ''), `<div class="kp-band"><span>${esc(title)}</span></div><div class="kp-body"></div><div class="kp-count"></div>`);
  // heading bar: up to three lines, the font shrinks until the whole title fits (never chopped)
  const fitBand = (np) => { const sp = np.querySelector('.kp-band span'); if (!sp) return; let fs = 17; const go = () => { sp.style.fontSize = 'calc(' + fs + 'px * var(--fs))'; while (fs > 10 && sp.scrollHeight > fs * 1.2 * 3 * (parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--fs')) || 1) + 2) { fs -= 1; sp.style.fontSize = 'calc(' + fs + 'px * var(--fs))'; } }; go(); requestAnimationFrame(go); };
  const pad = (title, cls) => { const np = pad0(title, cls); setTimeout(() => fitBand(np), 0); return np; };
  // pictures in the right panel: 1 to 4 pictures share the panel in a grid with gaps and a caption under each; the guide character is a small accent in the corner
  // worked-example panel (right side): the whole working at once, laid out and sized to fit without scrolling
  const workPanel = (w, imgSrc) => {
    const d = el('div', 'kp-work'); d.innerHTML = `<div class="kpw-head">${w.title || ''}</div>${w.diagram ? `<div class="kpw-dia"><img src="${imgSrc(w.diagram)}" alt=""></div>` : ''}<ol class="kpw-steps">${w.steps.map((st) => `<li><div class="m">${st.line}</div>${st.why ? `<div class="w">${st.why}</div>` : ''}</li>`).join('')}</ol><div class="kpw-ans"><b>${w.alabel || 'Answer'}</b>${w.answer}</div>`;
    const fit = () => { let fs = 22, dh = w.diagram ? 170 : 0; const img = d.querySelector('.kpw-dia img'); const set = () => { d.style.setProperty('--wf', fs + 'px'); if (img) img.style.maxHeight = dh + 'px'; };
      set(); while (d.scrollHeight > d.clientHeight + 1 && (fs > 11 || dh > 0)) { if (dh > 140) dh -= 10; else if (fs > 17) fs -= 1; else if (dh > 100) dh -= 10; else if (fs > 13) fs -= 1; else if (dh > 60) dh -= 10; else if (fs > 11) fs -= 1; else dh -= 10; set(); } };
    const sizeObserver=new ResizeObserver(fit);sizeObserver.observe(d);const removed=new MutationObserver(()=>{if(!d.isConnected){sizeObserver.disconnect();removed.disconnect();}});removed.observe(document.getElementById('view'),{childList:true});setTimeout(fit, 0); const im = d.querySelector('.kpw-dia img'); if (im && !im.complete) im.addEventListener('load', fit); requestAnimationFrame(() => requestAnimationFrame(fit)); return d;
  };
  const layoutPics = (area) => {
    const all = [...area.querySelectorAll('.kp-item')]; if (!all.length || area.classList.contains('manual')) return;
    const chars = all.filter((f) => f.classList.contains('is-char')); const pics = all.filter((f) => !chars.includes(f));
    const AW = area.offsetWidth || 640, AH = area.offsetHeight || 452, gap = 16; let top = pics.length && chars.length ? AH - 118 : AH; if (!pics.length) return;
    const n = Math.min(pics.length, 4), cols = n === 1 ? 1 : 2, rows = n <= 2 ? 1 : 2, H = (pics.length && chars.length ? top - gap : AH);
    const cw = (AW - gap * (cols - 1)) / cols, ch = (H - gap * (rows - 1)) / rows;
    pics.slice(0, 4).forEach((f, i) => { const r = Math.floor(i / cols), c = i % cols; const lastAlone = n === 3 && i === 2; const cx = lastAlone ? (AW - cw) / 2 : c * (cw + gap), cy = r * (ch + gap); const im = f.querySelector('img');
      const put = () => { const asp = (im.naturalWidth || 1) / (im.naturalHeight || 1), cap = f.querySelector('figcaption') ? 30 : 0; let w = Math.min(cw, (ch - cap) * asp); w = Math.max(60, w); f.style.width = w + 'px'; f.style.left = (cx + (cw - w) / 2) + 'px'; f.style.top = (cy + Math.max(0, (ch - cap - w / asp) / 2)) + 'px'; };
      put(); if (!im.complete) im.addEventListener('load', put); });
    chars.forEach((f) => { if (pics.length) { f.style.width = '96px'; f.style.left = (AW - 100) + 'px'; f.style.top = (AH - 118) + 'px'; } });
  };
  const strip = (sc, txt, ready) => { let b = sc.querySelector('.fsn-bar'); if (!b) { b = el('div', 'fsn-bar'); sc.append(b); } b.innerHTML = `<span>${txt}</span>`; b.classList.toggle('ready', !!ready); };
  const mod = () => (window.ictl && window.ictl.ctx && window.ictl.ctx.mod) || null;
  // too many points for the card: shrink the whole text block (fonts, bullets, gaps) until it fits its box, before it is typed in
  const fitText = (root) => {
    const c = root.closest('.kp-body') || root, t = root.closest('ul.kp-list') || root; t.style.zoom = ''; if (!c.clientHeight) return;   // a revealed point shrinks the whole list, so the points that follow fit too
    let z = 1; while (c.scrollHeight > c.clientHeight + 1 && z > 0.45) { z = Math.round((z - 0.04) * 100) / 100; t.style.zoom = z; }
  };
  window.ictlFitText = fitText;
  // typewriter: the text of an element is typed out character by character (bold and glossary words keep their markup), with a blinking cursor
  const typeIn = (root, cps = 60) => {
    if (window.ictlTypeset) window.ictlTypeset(root);
    fitText(root);
    // Notes are readable immediately; their entrance animation must not delay Next.
    if (window.ictl?.ctx?.subject?.id === 'math8' && root.closest('.scene.kit')) return { done: true, finish() {} };
    const nodes = []; const tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: (n) => (n.parentElement && n.parentElement.closest('.kp-prev')) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT }); while (tw.nextNode()) nodes.push(tw.currentNode);
    const full = nodes.map((n) => n.nodeValue), caret = el('span', 'kp-caret'), st = { done: false }; let i = 0, c = 0, timer = null;
    const finish = () => { clearTimeout(timer); nodes.forEach((n, j) => { n.nodeValue = full[j]; }); caret.remove(); st.done = true; };
    const tick = () => { while (i < nodes.length && c >= full[i].length) { i++; c = 0; } if (i >= nodes.length) return finish(); c = Math.min(full[i].length, c + 2); nodes[i].nodeValue = full[i].slice(0, c); nodes[i].parentNode.insertBefore(caret, nodes[i].nextSibling); timer = setTimeout(tick, 2000 / cps); };
    st.finish = finish; if (fast() || !nodes.length) { finish(); return st; } nodes.forEach((n) => { n.nodeValue = ''; }); nodes[0].parentNode.insertBefore(caret, nodes[0].nextSibling); timer = setTimeout(tick, 150); return st;
  };
  window.typeText = typeIn;
  // Scenario questions are ready to read as soon as the choices appear.
  const baseActivity = activity; activity = function (p, v, title, hint) { const r = baseActivity(p, v, title, hint); const prompt = r.pn.querySelector(':scope > .activity-prompt'); if (prompt && p.type !== 'scenario') typeIn(prompt, 70); return r; };
  const typer = () => { let t = null; return { go: (elm) => { if (t) t.finish(); t = elm ? typeIn(elm) : null; }, busy: () => !!t && !t.done, finish: () => { if (t) t.finish(); } }; };

  // ---------- npad: notepad + acting picture
  kinds.npad = (p, v, api) => {
    const sc = el('div', 'scene board kit reading-card'); v.append(sc); const S = p.steps, N = S.length; let k = 0;
    const np = pad(ictlLessonTitle(p.title), p.wide ? 'wk' : ''), area = scene(p.pics, p.wide ? 'wk' : ''); if (p.manual) area.classList.add('manual'); sc.append(np, area); layoutPics(area);
    const artResize = new ResizeObserver(() => layoutPics(area)); artResize.observe(area);
    const artDispose = new MutationObserver(() => { if (!sc.isConnected) { artResize.disconnect(); artDispose.disconnect(); } }); artDispose.observe(v, {childList:true});
    if (p.work) { area.remove(); sc.append(workPanel(p.work, imgSrc)); } glossPop(sc, mod());
    const body = np.querySelector('.kp-body'), cnt = np.querySelector('.kp-count'), ty = typer(), gimg = p.poses ? area.querySelector('.kp-item img') : null, gname = gimg ? p.pics[0].img.split(':')[1] : '';
    const draw = () => { const s = S[k]; if (gimg) gimg.src = imgSrc('char:' + gname + ':' + p.poses[k % p.poses.length]); if (s.pic) { const pim = area.querySelector('.kp-item:not(.is-char) img'); if (pim) pim.src = imgSrc(s.pic); } body.innerHTML = `<div class="kp-text">${gloss(s.t, mod())}</div>`; cnt.innerHTML = S.map((_, i) => `<i class="${i === k ? 'on' : i < k ? 'seen' : ''}"></i>`).join(''); light(area, s.on); ring(area, s.ring, s.tag); p.onCardDraw?.(area, k); if (!fast()) sfx.play('click');
      /* Revision text is immediate; long cards use the lesson arrows for continuation. */ strip(sc, 'Click on Next to continue.', k === N - 1); };
    draw(); window.__kit = { kind: 'npad', steps: N, get k() { return k; }, go(i) { if (i >= 0 && i < N && i !== k) { k = i; draw(); } } };
    return { advance: () => { if (ty.busy()) { ty.finish(); return true; } if (k < N - 1) { k++; draw(); return true; } return false; }, back: () => { if (k > 0) { k--; draw(); return true; } return false; } };
  };

  window.ictlPrimaryCardRenderer = kinds.npad;

  // ---------- reveal: points revealed one at a time, each with its own picture
  kinds.reveal = (p, v, api) => {
    const sc = el('div', 'scene board kit'); v.append(sc); const P = p.points, N = P.length; let k = 0;
    const np = pad(p.title, 'list'), plain = !P.some((x) => x.img), pics = plain ? [{ img: 'char:' + (p.guide || 'zuri') + ':point', x: 215, y: 4, w: 200 }] : P.map((x, i) => ({ img: x.img, label: x.label || '', ...(p.layout ? p.layout[i] : grid(i, N)) })), area = scene(pics, 'reveal'); sc.append(np, area); glossPop(sc, mod());
    const body = np.querySelector('.kp-body'); body.innerHTML = (p.lead ? `<div class="kp-lead">${p.lead}</div>` : '') + `<ul class="kp-list">${P.map((x) => `<li>${gloss(x.t, mod())}</li>`).join('')}</ul>`;
    const lis = [...body.querySelectorAll('li')], figs = [...area.querySelectorAll('.kp-item')], ty = typer();
    const draw = () => { lis.forEach((li, i) => { li.classList.toggle('on', i <= k); li.classList.toggle('cur', i === k); }); if (!plain) figs.forEach((f, i) => { f.classList.toggle('hide', i > k); f.classList.toggle('dim', i < k); f.classList.toggle('lit', i === k); }); np.querySelector('.kp-count').textContent = `${k + 1} of ${N}`; if (!fast()) sfx.play('click'); ty.go(lis[k]); strip(sc, 'Click on Next to continue.', k === N - 1); };
    draw(); window.__kit = { kind: 'reveal', steps: N, get k() { return k; } };
    return { advance: () => { if (ty.busy()) { ty.finish(); return true; } if (k < N - 1) { k++; draw(); return true; } return false; }, back: () => { if (k > 0) { ty.finish(); k--; draw(); return true; } return false; } };
  };
  function grid(i, n) { const cols = n <= 4 ? 2 : 3, rows = Math.ceil(n / cols), cw = AW / cols, ch = AH / rows, w = Math.min(cw - 30, ch * 1.25 - 40); return { x: (i % cols) * cw + (cw - w) / 2, y: Math.floor(i / cols) * ch + 10, w }; }

  // ---------- explorer: guided click-to-explore (cluster of pictures, or numbered points on one picture)
  kinds.explorer = (p, v, api) => {
    const sc = el('div', 'scene board kit explorer-page'); v.append(sc); const pts = !!p.points, L = pts ? p.points : p.items, N = L.length; let seen = new Set(), cur = 0, done = false;
    let area;
    if (pts) { area = scene([{ img: p.img, x: p.pic.x, y: p.pic.y, w: p.pic.w }], 'pts'); const f = area.querySelector('.kp-item'); L.forEach((q, i) => { const b = el('button', 'kp-pt', `${i + 1}`); b.style.cssText = `left:${q.x * 100}%;top:${q.y * 100}%`; b.dataset.i = i; f.append(b); }); }
    else if (p.centre.img.startsWith('char:')) {   // guide-centred clusters become a tidy grid (more pictures fit without overlapping)
      const cols = N <= 3 ? N : N <= 4 ? 2 : N <= 6 ? 3 : 4, rows = Math.ceil(N / cols), cw = AW / cols, chh = AH / rows;
      const items = L.map((q, i) => { const r = Math.floor(i / cols), inRow = r === rows - 1 ? N - r * cols : cols, c0 = i - r * cols, w = Math.min(170, cw - 36, (chh - 50) / (q.h || 1)); return { img: q.img, label: q.label, x: (AW - inRow * cw) / 2 + c0 * cw + (cw - w) / 2, y: r * chh + (chh - 30 - w * (q.h || 1)) / 2 + 8, w }; }); area = scene(items, 'cluster grid'); }
    else { const c = p.centre, cx = AW / 2, cy = AH / 2 - 4, mw = Math.max(...L.map((q) => q.w || 150)), mh = Math.max(...L.map((q) => (q.w || 150) * (q.h || 0.7))), rx = AW / 2 - mw / 2 - 16, ry = AH / 2 - mh / 2 - 44;   // items on an oval round the centre picture
      const ch0 = c.w * (c.h || 0.72), ch = Math.min(ch0, 2 * (ry - mh / 2) - 8), cw = c.w * ch / ch0;
      const items = [{ img: c.img, x: cx - cw / 2, y: cy - ch / 2, w: cw }].concat(L.map((q, i) => { const a = -Math.PI / 2 + (i * 2 * Math.PI) / N, w = q.w || 150; return { img: q.img, label: q.label, x: cx + Math.cos(a) * rx - w / 2, y: cy + Math.sin(a) * ry - w * (q.h || 0.7) / 2, w }; })); area = scene(items, 'cluster'); area.querySelector('.kp-item').classList.add('centre'); }
    const info = el('div', 'kp-info', `<div class="kp-band"><span>${esc(p.title)}</span></div><div class="kp-body">${p.intro || 'Click on each highlighted picture to find out more.'}</div>`); sc.append(area, info);
    const figures=[...area.querySelectorAll('.kp-item')],original=figures.map(f=>({f,x:parseFloat(f.style.left)||0,y:parseFloat(f.style.top)||0,w:parseFloat(f.style.width)||150}));
    const arrange=()=>{
      const width=area.clientWidth,height=area.clientHeight;if(!width||!height)return;
      if(area.classList.contains('grid')){
        const cols=N<=3?N:N<=4?2:N<=6?3:4,rows=Math.ceil(N/cols),cw=width/cols,ch=height/rows;
        figures.forEach((f,i)=>{const row=Math.floor(i/cols),count=Math.min(cols,N-row*cols),col=i-row*cols;f.style.left=((width-count*cw)/2+col*cw+8)+'px';f.style.top=(row*ch+10)+'px';f.style.width=(cw-16)+'px';f.style.height=(ch-20)+'px';});
      }else{const scale=Math.min(width/AW,height/AH),x=(width-AW*scale)/2,y=(height-AH*scale)/2;for(const o of original){o.f.style.left=(x+o.x*scale)+'px';o.f.style.top=(y+o.y*scale)+'px';o.f.style.width=o.w*scale+'px';}}
    };
    const explorerResize=new ResizeObserver(arrange);explorerResize.observe(area);arrange();
    const explorerRemoved=new MutationObserver(()=>{if(!sc.isConnected){explorerResize.disconnect();explorerRemoved.disconnect();}});explorerRemoved.observe(v,{childList:true});
    glossPop(sc, mod());
    const nodes = pts ? [...area.querySelectorAll('.kp-pt')] : [...area.querySelectorAll('.kp-item')].slice(area.classList.contains('grid') ? 0 : 1);
    const mark = () => nodes.forEach((n, i) => { n.classList.toggle('next', !done && i === cur); n.classList.toggle('seen', seen.has(i)); n.classList.toggle('fade', seen.size > 0 && i !== last && !(!done && i === cur)); });
    let last = -1; const ty = typer();
    const open = (i) => { if (i !== cur && !seen.has(i)) { sfx.play('bad'); return; } sfx.play('click'); seen.add(i); last = i; const q = L[i]; info.querySelector('.kp-body').innerHTML = `${q.label ? `<b class="kp-h">${esc(q.label)}</b>` : ''}<div class="kp-text">${gloss(q.text, mod())}</div>`; ty.go(info.querySelector('.kp-body .kp-text'));
      while (seen.has(cur) && cur < N) cur++; if (seen.size === N && !done) { done = true; api.record(true); api.unlock(); strip(sc, 'Click on Next to continue.', true); } else if (!done) strip(sc, 'Click on the next highlighted picture to see more.'); mark(); };
    nodes.forEach((n, i) => { n.onclick = () => open(i); }); strip(sc, 'Click on the highlighted picture to begin.'); mark(); ty.go(info.querySelector('.kp-body'));
    window.__kit = { kind: 'explorer', steps: N, open: (i) => open(i), get done() { return done; } };
    return { gate: true };
  };

  // ---------- showme: the steps of a task as numbered callouts on the picture
  kinds.showme = (p, v, api) => {
    const sc = el('div', 'scene board kit'); v.append(sc); const S = p.steps, N = S.length; let k = 0;
    const area = scene(p.pics, 'show'), call = el('div', 'kp-call'), head = el('div', 'kp-showhead', `<span class="kp-badge">Show me</span>${esc(p.title)}`); area.append(call); sc.append(head, area);
    const ty = typer();
    const draw = () => { const s = S[k]; light(area, s.on); ring(area, s.ring, s.tag); call.innerHTML = `<span class="n">Step ${k + 1} of ${N}</span><span class="kp-ct">${s.t}</span>`; call.className = 'kp-call on'; const at = s.at || [0.62, 0.7]; call.style.left = (at[0] * AW) + 'px'; call.style.top = (at[1] * AH) + 'px'; if (!fast()) sfx.play('click'); ty.go(call.querySelector('.kp-ct')); strip(sc, k < N - 1 ? 'Click on Next to see the next step.' : 'Click on Next to continue.', k === N - 1); };
    draw(); window.__kit = { kind: 'showme', steps: N, get k() { return k; } };
    return { advance: () => { if (ty.busy()) { ty.finish(); return true; } if (k < N - 1) { k++; draw(); return true; } return false; }, back: () => { if (k > 0) { k--; draw(); return true; } return false; } };
  };

  // ---------- tryit: for each step click the right picture; Hint rings it
  kinds.tryit = (p, v, api) => {
    const sc = el('div', 'scene board kit'); v.append(sc); const S = p.steps, N = S.length; let k = 0, done = false, wrong = 0;
    const area = scene(p.pics, 'try'), head = el('div', 'kp-showhead', `<span class="kp-badge try">Try it</span>${esc(p.title)}`), task = el('div', 'kp-task'), hint = el('button', 'kp-hint', 'Hint'); sc.append(head, area, task, hint);
    const figs = [...area.querySelectorAll('.kp-item')], ty = typer();
    const draw = () => { figs.forEach((f) => f.classList.remove('hinted', 'ok', 'bad')); if (done) return; task.innerHTML = `<span class="n">Step ${k + 1} of ${N}</span><span class="kp-ct">${S[k].q}</span>`; ty.go(task.querySelector('.kp-ct')); strip(sc, 'Click on the right picture.'); };
    const pick = (i) => { if (done) return; const s = S[k]; if (i === s.ans) { sfx.play('cheer'); figs[i].classList.remove('hinted'); figs[i].classList.add('ok'); task.innerHTML = `<span class="n">Step ${k + 1} of ${N}</span><b class="good">Correct!</b> ${s.why || ''}`; api.record(wrong === 0); wrong = 0;
        setTimeout(() => { k++; if (k >= N) { done = true; task.innerHTML = `<b class="good">Well done!</b> ${p.done || 'You did every step in the right order.'}`; strip(sc, 'Click on Next to continue.', true); api.unlock(); } else draw(); }, fast() ? 20 : 1400); }
      else { sfx.play('bad'); wrong++; figs[i].classList.add('bad'); setTimeout(() => figs[i].classList.remove('bad'), 700); if (wrong >= 2) figs[s.ans].classList.add('hinted'); } };
    figs.forEach((f, i) => { f.onclick = () => pick(i); }); hint.onclick = () => { if (done) return; sfx.play('click'); figs[S[k].ans].classList.add('hinted'); };
    draw(); window.__kit = { kind: 'tryit', steps: N, play: () => pick(S[k].ans), get done() { return done; } };
    return { gate: true };
  };

  // ---------- compare: side A, side B, then the key difference
  kinds.compare = (p, v, api) => {
    const sc = el('div', 'scene board kit'); v.append(sc); let k = 0; const N = p.summary ? 3 : 2;
    const side = (s, c) => `<div class="kp-side ${c}"><div class="kp-band"><span>${esc(s.title)}</span></div><div class="kp-sidepics">${s.pics.map((x) => `<figure><img src="${imgSrc(x.img)}" alt=""><figcaption>${esc(x.label || '')}</figcaption></figure>`).join('')}</div><ul>${s.points.map((t) => `<li>${gloss(t, mod())}</li>`).join('')}</ul></div>`;
    sc.innerHTML = `<div class="kp-cmphead">${esc(p.title)}</div><div class="kp-cmp">${side(p.a, 'a')}${side(p.b, 'b')}</div>${p.summary ? `<div class="kp-sum">${p.summary}</div>` : ''}`; glossPop(sc, mod());
    const A = sc.querySelector('.kp-side.a'), B = sc.querySelector('.kp-side.b'), U = sc.querySelector('.kp-sum'), ty = typer();
    const draw = () => { A.classList.toggle('on', k >= 0); B.classList.toggle('on', k >= 1); U && U.classList.toggle('on', k >= 2); if (!fast()) sfx.play('click'); ty.go([A.querySelector('ul'), B.querySelector('ul'), U][k]); strip(sc, 'Click on Next to continue.', k === N - 1); };
    draw(); window.__kit = { kind: 'compare', steps: N, get k() { return k; } };
    return { advance: () => { if (ty.busy()) { ty.finish(); return true; } if (k < N - 1) { k++; draw(); return true; } return false; }, back: () => { if (k > 0) { ty.finish(); k--; draw(); return true; } return false; } };
  };

  // ---------- opener: "What's happening now?" The guide stands in a sketch-burst scene with a speech bubble; one line per Next
  const burst = (w, h) => { const pts = [], n = 34; for (let i = 0; i < n; i++) { const a = (i / n) * Math.PI * 2, r = i % 2 ? 0.86 : 1 - ((i * 37) % 7) / 60; pts.push(`${(w / 2 + Math.cos(a) * r * w / 2).toFixed(1)},${(h / 2 + Math.sin(a) * r * h / 2).toFixed(1)}`); } return `<svg class="kp-burst" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}"><polygon points="${pts.join(' ')}" fill="#dcdce4"/><ellipse cx="${w / 2}" cy="${h * 0.86}" rx="${w * 0.42}" ry="${h * 0.1}" fill="#c9c9d4"/></svg>`; };
  kinds.opener = (p, v, api) => {
    const sc = el('div', 'scene board kit opener'); v.append(sc); const B = p.beats, N = B.length; let k = 0;
    sc.innerHTML = `<div class="kp-cmphead">${esc(p.title || "What's happening now?")}</div><div class="kp-scene">${burst(700, 420)}<div class="kp-props"></div><img class="kp-guide" src="${ART.has(p.guide) ? ART.char(p.guide, 'wave') : imgSrc(p.guide)}" alt="" draggable="false"></div><div class="kp-bub"><span></span></div>`;
    const props = sc.querySelector('.kp-props'), bub = sc.querySelector('.kp-bub'), ty = typer();
    const draw = () => { const b = B[k]; bub.querySelector('span').innerHTML = b.say; bub.classList.remove('on'); void bub.offsetWidth; bub.classList.add('on'); ty.go(bub.querySelector('span'));
      const pics = b.pics || []; props.innerHTML = pics.map((x, i) => `<figure style="--i:${i}"><img src="${imgSrc(x.img)}" alt=""><figcaption>${esc(x.label || '')}</figcaption></figure>`).join(''); if (!fast()) sfx.play('click'); strip(sc, 'Click on Next to continue.', k === N - 1); };
    draw(); window.__kit = { kind: 'opener', steps: N, get k() { return k; } };
    return { advance: () => { if (ty.busy()) { ty.finish(); return true; } if (k < N - 1) { k++; draw(); return true; } return false; }, back: () => { if (k > 0) { k--; draw(); return true; } return false; } };
  };

  // ---------- activity: Your Activity Zone
  kinds.activity = (p, v, api) => {
    const sc = el('div', 'scene board kit'); v.append(sc); let ticked = 0; const N = p.tasks.length;
    sc.innerHTML = `<div class="kp-act"><div class="kp-band"><span>Your Activity Zone</span></div><div class="kp-body"><h3>${esc(p.title)}</h3><p>${p.intro}</p><ol>${p.tasks.map((t, i) => `<li><label><input type="checkbox" data-i="${i}"><span>${t}</span></label></li>`).join('')}</ol>${p.safety ? `<div class="kp-safe"><b>Safety:</b> ${p.safety}</div>` : ''}</div></div>
      <div class="kp-mats">${p.materials && p.materials.length ? `<div class="kp-mh">You will need</div>${p.materials.map((m) => `<figure><img src="${imgSrc(m.img)}" alt=""><figcaption>${esc(m.label)}</figcaption></figure>`).join('')}` : `<figure class="kp-guidefig"><img src="${imgSrc('char:' + (p.guide || 'zuri') + ':point')}" alt=""></figure>`}</div>`;
    sc.querySelectorAll('input').forEach((c) => c.onchange = () => { sfx.play('click'); ticked = sc.querySelectorAll('input:checked').length; if (ticked === N) { api.record(true); api.unlock(); strip(sc, 'Click on Next to continue.', true); } else strip(sc, `Tick each step when you have done it (${ticked} of ${N}).`); });
    typeIn(sc.querySelector('.kp-act .kp-body'), 80); strip(sc, `Tick each step when you have done it (0 of ${N}).`); window.__kit = { kind: 'activity', tickAll: () => sc.querySelectorAll('input:not(:checked)').forEach((c) => c.click()) };
    return { gate: true };
  };
})();
