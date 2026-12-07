// engine6.js: oblique-projection teaching components (exact geometry, drawn in SVG).
//  - OB: geometry helper (front face true shape; depth along an oblique angle; cavalier = full depth, cabinet = half depth).
//  - kinds.drawsteps : animated, auto-playing "how to draw it" with pause/replay; everything listed at the end.
//  - kinds.oblique   : lab: change type (cavalier/cabinet), angle and depth and watch the drawing change.
//  - kinds.locate    : skills check: click where a corner of the back face goes (tolerance-checked).
//  - explore pages may use  img.block / img.gallery  (generated drawings) with parts anchored by name.
// Loaded after engine5.js.

const OB = (() => {
  const rad = (a) => (a * Math.PI) / 180;
  const off = (a, L) => ({ x: L * Math.cos(rad(a)), y: -L * Math.sin(rad(a)) });
  const shapes = {
    box: (x, y, w, h) => [[x, y + h], [x + w, y + h], [x + w, y], [x, y]],
    L: (x, y, w, h) => { const w1 = w * 0.42, h2 = h * 0.4; return [[x, y + h], [x + w, y + h], [x + w, y + h - h2], [x + w1, y + h - h2], [x + w1, y], [x, y]]; },
  };
  const centroid = (P) => ({ x: P.reduce((s, p) => s + p[0], 0) / P.length, y: P.reduce((s, p) => s + p[1], 0) / P.length });
  const len = (proj, d) => (proj === 'cabinet' ? d / 2 : d);
  function prism(front, o) {
    const n = front.length, c = centroid(front), fv = [];
    for (let i = 0; i < n; i++) { const p = front[i], q = front[(i + 1) % n]; let nx = q[1] - p[1], ny = -(q[0] - p[0]); if ((c.x - (p[0] + q[0]) / 2) * nx + (c.y - (p[1] + q[1]) / 2) * ny > 0) { nx = -nx; ny = -ny; } fv.push({ vis: nx * o.x + ny * o.y > 0, up: ny < 0 && Math.abs(ny) >= Math.abs(nx) }); }
    return { front, back: front.map((p) => [p[0] + o.x, p[1] + o.y]), fv, vv: front.map((_, i) => fv[i].vis || fv[(i - 1 + n) % n].vis), n, o };
  }
  const P = (a, b, cls, extra = '') => `<line class="${cls}" x1="${a[0].toFixed(1)}" y1="${a[1].toFixed(1)}" x2="${b[0].toFixed(1)}" y2="${b[1].toFixed(1)}" ${extra}/>`;
  const poly = (pts, cls) => `<polygon class="${cls}" points="${pts.map((p) => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')}"/>`;
  // complete static drawing as an SVG fragment
  function block(pr, { hidden = true } = {}) {
    let s = '';
    if (hidden) { for (let i = 0; i < pr.n; i++) { if (!pr.vv[i]) s += P(pr.front[i], pr.back[i], 'o-hid'); if (!pr.fv[i].vis) s += P(pr.back[i], pr.back[(i + 1) % pr.n], 'o-hid'); } }
    for (let i = 0; i < pr.n; i++) if (pr.fv[i].vis) { const q = (i + 1) % pr.n; s += poly([pr.front[i], pr.front[q], pr.back[q], pr.back[i]], pr.fv[i].up ? 'o-top' : 'o-side'); }
    s += poly(pr.front, 'o-front');
    for (let i = 0; i < pr.n; i++) { const q = (i + 1) % pr.n; s += P(pr.front[i], pr.front[q], 'o-vis'); if (pr.vv[i]) s += P(pr.front[i], pr.back[i], 'o-vis'); if (pr.fv[i].vis) s += P(pr.back[i], pr.back[q], 'o-vis'); }
    return s;
  }
  const svg = (w, h, inner, cls = '') => `<svg class="oblsvg ${cls}" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}">${inner}</svg>`;
  function thumb({ proj = 'cabinet', angle = 45, w = 70, h = 54, d = 56, size = 150, flat = false }) {
    const o = flat ? { x: 0, y: 0 } : off(angle, len(proj, d)), pr = prism(shapes.box(14, 62, w, h), o);
    return svg(150, 120, flat ? poly(pr.front, 'o-front') + P(pr.front[0], pr.front[1], 'o-vis') + P(pr.front[1], pr.front[2], 'o-vis') + P(pr.front[2], pr.front[3], 'o-vis') + P(pr.front[3], pr.front[0], 'o-vis') : block(pr), 't');
  }
  return { rad, off, shapes, prism, block, svg, thumb, len, P, poly, centroid };
})();

const angleMark = (C, a, r = 34) => { const e = OB.off(a, r), m = OB.off(a / 2, r + 16); return `<line class="o-ref" x1="${C[0]}" y1="${C[1]}" x2="${C[0] + r + 30}" y2="${C[1]}"/><path class="o-arc" d="M${C[0] + r},${C[1]} A${r},${r} 0 0 0 ${(C[0] + e.x).toFixed(1)},${(C[1] + e.y).toFixed(1)}"/><text class="o-txt" x="${(C[0] + m.x + 4).toFixed(1)}" y="${(C[1] + m.y + 4).toFixed(1)}">${a}°</text>`; };

// ---------- generated drawings for explore pages: img.block = {proj, angle, w, h, d}  img.gallery = true
function exploreHtml(img) {
  const anchors = {};
  if (img.block) {
    const b = img.block, W = 500, H = 380, x = 60, y = 170, o = OB.off(b.angle, OB.len(b.proj, b.d)), pr = OB.prism(OB.shapes.box(x, y, b.w, b.h), o), C = pr.front[2];
    const fx = (px, py) => [px / W, py / H];
    anchors.front = fx(x + b.w * 0.64, y + b.h * 0.7); anchors.top = fx(x + b.w * 0.3 + o.x / 2, y + o.y / 2 + 3); anchors.side = fx(x + b.w + o.x * 0.5, y + b.h * 0.5 + o.y * 0.5);
    anchors.receding = fx(C[0] + o.x * 0.5 - 8, C[1] + o.y * 0.5 - 4); anchors.angle = fx(C[0] + 92, C[1] + 6);
    anchors.back = fx(pr.back[3][0] + b.w * 0.8, pr.back[3][1] - 22); anchors.hidden = fx(pr.back[0][0] + 4, pr.back[0][1] - 2); anchors.depth = fx(x + b.w + o.x + 14, y + b.h + o.y / 2 + 24);
    const dim = `<line class="o-dim" x1="${x - 18}" y1="${y}" x2="${x - 18}" y2="${y + b.h}"/><line class="o-dim" x1="${x}" y1="${y + b.h + 20}" x2="${x + b.w}" y2="${y + b.h + 20}"/>`;
    return { html: OB.svg(W, H, OB.block(pr) + angleMark(C, b.angle) + dim, 'big'), anchors };
  }
  if (img.gallery) {
    const W = 520, H = 400; let s = ''; const it = [
      { n: 'Kitchen cabinet', x: 30, y: 60, w: 150, h: 78, d: 60, detail: (x, y, w, h) => `<rect class="o-det" x="${x + 8}" y="${y + 8}" width="${w / 2 - 12}" height="${h - 16}"/><rect class="o-det" x="${x + w / 2 + 4}" y="${y + 8}" width="${w / 2 - 12}" height="${h - 16}"/><circle class="o-knob" cx="${x + w / 2 - 12}" cy="${y + h / 2}" r="3"/><circle class="o-knob" cx="${x + w / 2 + 12}" cy="${y + h / 2}" r="3"/>` },
      { n: 'Wardrobe', x: 320, y: 40, w: 90, h: 130, d: 60, detail: (x, y, w, h) => `<line class="o-det" x1="${x + w / 2}" y1="${y + 6}" x2="${x + w / 2}" y2="${y + h - 6}"/><circle class="o-knob" cx="${x + w / 2 - 8}" cy="${y + h / 2}" r="3"/><circle class="o-knob" cx="${x + w / 2 + 8}" cy="${y + h / 2}" r="3"/>` },
      { n: 'Packing carton', x: 40, y: 250, w: 96, h: 96, d: 80, detail: (x, y, w) => `<line class="o-det" x1="${x}" y1="${y + 16}" x2="${x + w}" y2="${y + 16}"/>` },
      { n: 'Bookshelf', x: 270, y: 235, w: 130, h: 120, d: 60, detail: (x, y, w, h) => [1, 2, 3].map((k) => `<line class="o-det" x1="${x + 4}" y1="${y + (h * k) / 4}" x2="${x + w - 4}" y2="${y + (h * k) / 4}"/>`).join('') },
    ];
    it.forEach((g, k) => { const o = OB.off(45, g.d / 2), pr = OB.prism(OB.shapes.box(g.x, g.y, g.w, g.h), o); s += OB.block(pr) + g.detail(g.x, g.y, g.w, g.h) + `<text class="o-txt c" x="${g.x + g.w / 2}" y="${g.y + g.h + 20}">${g.n}</text>`; anchors['g' + k] = [(g.x + g.w / 2) / W, (g.y + g.h / 2) / H]; });
    return { html: OB.svg(W, H, s, 'big'), anchors };
  }
  if (img.geoset) {
    const W = 520, H = 400, tick = (x0, n, step, y0, long) => Array.from({ length: n }, (_, k) => `<line x1="${x0 + k * step}" y1="${y0}" x2="${x0 + k * step}" y2="${y0 + (k % 5 === 0 ? long : long * 0.55)}" stroke="#24113D" stroke-width="1.2"/>`).join('');
    let g = `<rect x="30" y="20" width="460" height="46" rx="5" fill="#bfe6f5" stroke="#24113D" stroke-width="2.5"/>${tick(40, 45, 10, 20, 16)}`;
    g += `<path fill="#c9efc9" stroke="#24113D" stroke-width="2.5" fill-rule="evenodd" d="M40,300 L230,300 L40,110 Z M62,280 L190,280 L62,152 Z"/>`;
    g += `<path fill="#ffd9a8" stroke="#24113D" stroke-width="2.5" fill-rule="evenodd" d="M280,300 L490,300 L280,179 Z M304,284 L440,284 L304,206 Z"/>`;
    const cx = 335, cy = 170, ticks = Array.from({ length: 19 }, (_, k) => { const a2 = Math.PI - (k * Math.PI) / 18, l = k % 3 === 0 ? 12 : 7; return `<line x1="${cx + 100 * Math.cos(a2)}" y1="${cy - 100 * Math.sin(a2)}" x2="${cx + (100 - l) * Math.cos(a2)}" y2="${cy - (100 - l) * Math.sin(a2)}" stroke="#24113D" stroke-width="1.3"/>`; }).join('');
    g += `<path d="M${cx - 100},${cy} A100,100 0 0 1 ${cx + 100},${cy} Z" fill="rgba(206,224,255,.8)" stroke="#24113D" stroke-width="2.5"/><path d="M${cx - 38},${cy} A38,38 0 0 1 ${cx + 38},${cy}" fill="none" stroke="#24113D" stroke-width="1.5"/>${ticks}`;
    g += `<rect x="30" y="345" width="190" height="24" fill="#f6c343" stroke="#24113D" stroke-width="2.5"/><rect x="30" y="345" width="14" height="24" fill="#9a9aa6" stroke="#24113D" stroke-width="2"/><polygon points="220,345 252,357 220,369" fill="#e0b07a" stroke="#24113D" stroke-width="2.5"/><polygon points="242,353 252,357 242,361" fill="#24113D"/>`;
    g += `<rect x="270" y="342" width="72" height="32" rx="6" fill="#7a45b8" stroke="#24113D" stroke-width="2.5"/><rect x="296" y="342" width="18" height="32" fill="#fff4de" stroke="#24113D" stroke-width="1.5"/>`;
    g += `<rect x="410" y="312" width="20" height="12" rx="3" fill="#9a9aa6" stroke="#24113D" stroke-width="2"/><circle cx="420" cy="334" r="9" fill="#cfcfd6" stroke="#24113D" stroke-width="2.5"/><line x1="420" y1="334" x2="388" y2="392" stroke="#24113D" stroke-width="6" stroke-linecap="round"/><line x1="420" y1="334" x2="456" y2="388" stroke="#24113D" stroke-width="6" stroke-linecap="round"/><line x1="388" y1="392" x2="386" y2="398" stroke="#24113D" stroke-width="3"/><polygon points="451,380 462,384 458,396 446,392" fill="#f6c343" stroke="#24113D" stroke-width="2"/>`;
    const f = (x, y) => [x / W, y / H];
    Object.assign(anchors, { ruler: f(260, 43), sq45: f(60, 250), sq3060: f(355, 272), protractor: f(335, 120), compass: f(422, 372), pencil: f(120, 357), eraser: f(306, 358) });
    return { html: OB.svg(W, H, g, 'big geo'), anchors };
  }
  return null;
}
const _explore = kinds.explore;
kinds.explore = (p, v, api) => {
  const I = p.img || {}; let q = p;
  if (I.block || I.gallery || I.geoset) { const g = exploreHtml(I); q = { ...p, img: { html: g.html }, parts: p.parts.map((pt) => (pt.at ? { ...pt, x: g.anchors[pt.at][0], y: g.anchors[pt.at][1] } : pt)) }; }
  return _explore(q, v, api);
};

// ---------- helpers for the step player
function buildSteps(p) {
  const W = 560, H = 420, w = p.w || 150, h = p.h || 110, d = p.d || 120, ang = p.angle || 45, proj = p.proj || 'cabinet', x = 70, y = p.shape === 'L' ? 210 : 190, L = OB.len(proj, d);
  const front = OB.shapes[p.shape || 'box'](x, y, w, h), o = OB.off(ang, L), pr = OB.prism(front, o), full = OB.off(ang, d + 30);
  const idx = [...Array(pr.n).keys()].filter((i) => pr.vv[i]);
  const g = (cls, inner) => `<g class="${cls}">${inner}</g>`;
  const S = [];
  S.push({ cap: p.captions?.[0] || 'Draw the front face. It is drawn true shape and true size, exactly as you see it from the front.', add: g('o-sg', OB.poly(front, 'o-con-front')), kind: 'lines' });
  S.push({ cap: p.captions?.[1] || `From each corner of the front face that has a face behind it, draw a thin light line at ${ang}° to the horizontal. These are the receding lines.`, add: g('o-sg', idx.map((i) => OB.P(front[i], [front[i][0] + full.x, front[i][1] + full.y], 'o-con')).join('') + angleMark(front[idx.find((i) => front[i][0] === Math.max(...front.map((f) => f[0])) && front[i][1] === Math.min(...front.map((f) => f[1])))] || front[idx[0]], ang)), kind: 'lines' });
  const tick = (i) => { const a = [front[i][0] + o.x, front[i][1] + o.y], n = OB.off(ang + 90, 7); return OB.P([a[0] - n.x, a[1] - n.y], [a[0] + n.x, a[1] + n.y], 'o-tick'); };
  S.push({ cap: p.captions?.[2] || (proj === 'cabinet' ? `Measure along each receding line. In cabinet projection the depth is drawn HALF its real size: ${d} becomes ${d / 2}. Mark the points with a short tick.` : `Measure along each receding line. In cavalier projection the depth is drawn FULL size: ${d} stays ${d}. Mark the points with a short tick.`), add: g('o-sg', idx.map(tick).join('')), kind: 'fade' });
  S.push({ cap: p.captions?.[3] || 'Join the marks with lines parallel to the edges of the front face. This draws the back edges of the block.', add: g('o-sg', pr.fv.map((f, i) => (f.vis ? OB.P(pr.back[i], pr.back[(i + 1) % pr.n], 'o-con2') : '')).join('')), kind: 'lines' });
  S.push({ cap: p.captions?.[4] || 'Go over the visible edges with a firm, dark line and rub out the construction lines. Hidden edges, if shown, are drawn dashed.', add: g('o-sg final', OB.block(pr, { hidden: p.shape !== 'L' })), kind: 'final' });
  S.push({ cap: p.captions?.[5] || `Finished: a ${proj} oblique drawing at ${ang}°. The front face keeps its true shape, and the depth is drawn along the receding lines.`, add: g('o-sg', angleMark(front[idx.find((i) => front[i][0] === Math.max(...front.map((f) => f[0])) && front[i][1] === Math.min(...front.map((f) => f[1])))] || front[idx[0]], ang)), kind: 'lines' });
  return { W, H, S };
}

kinds.drawsteps = (p, v, api) => {
  const { sc, a, pn } = activity(p, v, p.title, p.hint || (p.manual ? 'Build the drawing one step at a time. Use Next step or the arrow below.' : 'Watch the drawing being made, step by step. You can pause or replay.'));
  a.remove(); pn.style.cssText = 'left:20px;top:12px;width:974px;max-height:483px;padding:10px 14px';
  const { W, H, S } = buildSteps(p), N = S.length;
  const area = el('div', 'dsarea'), side = el('div', 'dsside', `<div class="dsnum"></div><div class="dscap"></div><div class="dsdots">${S.map(() => '<i></i>').join('')}</div><div class="vbar2"><button class="vb-play" title="Pause / play">⏸</button><button class="vb-re" title="Replay">↻</button><button class="vb-next" title="Next step">⏭</button><div class="vb-track"><i></i></div></div>`);
  area.innerHTML = OB.svg(W, H, '<defs></defs>', 'dsvg'); const wrap = el('div', 'dswrap'); wrap.append(area, side); pn.append(wrap); const svg = area.querySelector('svg'), cap = side.querySelector('.dscap'), num = side.querySelector('.dsnum'), dots = [...side.querySelectorAll('.dsdots i')], fill = side.querySelector('.vb-track i'), pb = side.querySelector('.vb-play');
  pn.querySelector('h2').style.marginBottom = '2px'; let i = -1, timer = null, paused = false, done = false;
  const draw = (k) => {
    const st = S[k], tmp = document.createElementNS('http://www.w3.org/2000/svg', 'g'); tmp.innerHTML = st.add; const grp = tmp.firstChild; svg.append(grp); grp.classList.add('new');
    if (st.kind === 'final') { svg.querySelectorAll('.o-con, .o-con2, .o-con-front, .o-tick').forEach((e) => e.classList.add('gone')); }
    grp.querySelectorAll('line, polygon, path').forEach((e) => { let L = 100; try { if (e.getTotalLength) L = e.getTotalLength(); } catch (err) { /* the page was left while it was drawing */ } e.style.strokeDasharray = L; e.style.strokeDashoffset = L; e.getBoundingClientRect(); e.style.transition = 'stroke-dashoffset .9s ease'; e.style.strokeDashoffset = 0; });
    setTimeout(() => grp.classList.remove('new'), 1400);
  };
  const show = (k) => { i = k; num.textContent = `Step ${k + 1} of ${N}`; cap.textContent = ''; const t = el('span', '', esc(S[k].cap)); cap.append(t); quickType(t, 2.6); dots.forEach((d, j) => { d.classList.toggle('on', j < k); d.classList.toggle('cur', j === k); }); fill.style.width = Math.round((k / N) * 100) + '%'; sfx.play('click'); draw(k); };
  const hold = (k) => 900 + S[k].cap.length * 38;
  const nextStep = () => { clearTimeout(timer); if (paused || done) return; if (i + 1 < N) { show(i + 1); timer = setTimeout(nextStep, hold(i)); } else finish(); };
  function finish() {
    done = true; clearTimeout(timer); fill.style.width = '100%'; dots.forEach((d) => d.classList.add('on')); dots.forEach((d) => d.classList.remove('cur')); pb.disabled = true; num.textContent = 'All the steps';
    cap.innerHTML = `<ol class="dsall">${S.map((s) => `<li>${esc(s.cap)}</li>`).join('')}</ol>`; sfx.play('cheer'); api.record(true); api.unlock();
  }
  pb.onclick = () => { if (done) return; if (!paused) { paused = true; clearTimeout(timer); pb.textContent = '▶'; } else { paused = false; pb.textContent = '⏸'; timer = setTimeout(nextStep, 300); } };
  side.querySelector('.vb-next').onclick = () => { paused = false; pb.textContent = '⏸'; nextStep(); };
  side.querySelector('.vb-re').onclick = () => { clearTimeout(timer); done = false; paused = false; i = -1; pb.disabled = false; pb.textContent = '⏸'; svg.querySelectorAll('g.o-sg').forEach((g) => g.remove()); svg.querySelectorAll('.gone').forEach((e) => e.classList.remove('gone')); dots.forEach((d) => d.classList.remove('on', 'cur')); timer = setTimeout(nextStep, 400); };
  if(p.manual){
    paused=true;pb.hidden=true;
    const one=()=>{clearTimeout(timer);if(done)return false;if(i+1<N){show(i+1);return true}finish();return true};
    side.querySelector('.vb-next').onclick=one;
    side.querySelector('.vb-re').onclick=()=>{clearTimeout(timer);done=false;i=-1;svg.querySelectorAll('g.o-sg').forEach(g=>g.remove());dots.forEach(d=>d.classList.remove('on','cur'));one()};
    one();
    return {gate:false,advance:one,back:()=>{if(i<=0)return true;const target=i-1;done=false;svg.querySelectorAll('g.o-sg').forEach(g=>g.remove());for(let j=0;j<=target;j++)draw(j);i=target;num.textContent=`Step ${i+1} of ${N}`;cap.textContent=S[i].cap;dots.forEach((d,j)=>{d.classList.toggle('on',j<i);d.classList.toggle('cur',j===i)});return true},destroy(){clearTimeout(timer)}};
  }
  timer = setTimeout(nextStep, 700);
  return { gate: true, advance: () => { if (!done) { clearTimeout(timer); while (i + 1 < N) { show(i + 1); } finish(); return true; } return false; } };
};

// ---------- lab: try cavalier / cabinet, angles and depth
kinds.oblique = (p, v, api) => {
  const { a, pn } = activity(p, v, p.title, p.hint || 'Change the type, angle and depth and watch the drawing. The front face never changes.');
  a.remove(); pn.style.cssText = 'left:20px;top:12px;width:974px;max-height:483px;padding:10px 14px';
  const st = { proj: 'cabinet', angle: 45, d: 100 }, seen = { types: new Set(['cabinet']), angles: new Set([45]) }; let un = false;
  const ctl = el('div', 'oblctl', `<div class="ogrp"><b>Projection</b><button data-k="proj" data-v="cavalier">Cavalier</button><button data-k="proj" data-v="cabinet" class="on">Cabinet</button></div><div class="ogrp"><b>Angle</b>${[30, 45, 60].map((n) => `<button data-k="angle" data-v="${n}" class="${n === 45 ? 'on' : ''}">${n}°</button>`).join('')}</div><div class="ogrp"><b>Depth</b><input type="range" min="60" max="140" step="10" value="100"><span class="ovalue">100</span></div><div class="oinfo"></div>`);
  const stage2 = el('div', 'obstage'); pn.append(ctl, stage2);
  const render = () => {
    const x = 90, y = 200, w = 150, h = 110, L = OB.len(st.proj, st.d), o = OB.off(st.angle, L), pr = OB.prism(OB.shapes.box(x, y, w, h), o), C = pr.front[2];
    stage2.innerHTML = OB.svg(560, 360, OB.block(pr) + angleMark(C, st.angle) + `<text class="o-txt lg" x="${x + w / 2 - 44}" y="${y + h / 2 + 5}">front face</text><text class="o-txt lg" x="${x + w + o.x + 10}" y="${y + o.y + 4}">receding lines</text>`, 'big');
    ctl.querySelector('.oinfo').innerHTML = `<b>${st.proj === 'cabinet' ? 'Cabinet' : 'Cavalier'} at ${st.angle}°</b><br>Real depth: ${st.d}. ${st.proj === 'cabinet' ? `Drawn <b>half</b> size: <b>${st.d / 2}</b>.` : `Drawn <b>full</b> size: <b>${st.d}</b>.`}<br>${st.proj === 'cabinet' ? 'Looks more natural.' : 'Looks stretched, but easy to measure.'}`;
  };
  ctl.onclick = (e) => { const b = e.target.closest('button'); if (!b) return; const k = b.dataset.k; st[k] = k === 'angle' ? +b.dataset.v : b.dataset.v; ctl.querySelectorAll(`button[data-k="${k}"]`).forEach((x) => x.classList.toggle('on', x === b)); (k === 'proj' ? seen.types : seen.angles).add(st[k]); sfx.play('click'); render(); if (!un && seen.types.size >= 2 && seen.angles.size >= 2) { un = true; api.record(true); sfx.play('cheer'); api.unlock(); } };
  ctl.querySelector('input').oninput = (e) => { st.d = +e.target.value; ctl.querySelector('.ovalue').textContent = st.d; render(); };
  render(); return { gate: true };
};

// ---------- skills check: click where the back corner goes
kinds.locate = (p, v, api) => {
  const { a, pn } = activity(p, v, p.title, p.hint || 'Each grid dot is 10 mm. Click where the corner of the block goes.');
  a.remove(); pn.style.cssText = 'left:20px;top:12px;width:974px;max-height:483px;padding:10px 14px';
  const R = p.rounds, N = R.length; let r = -1, tries = 0, misses = 0, fin = false;
  const info = el('div', 'locinfo'), stage2 = el('div', 'obstage'), fb = el('div', 'fb'), btn = el('button', 'btn', 'Next round'); btn.style.display = 'none'; pn.append(info, stage2, fb, btn);
  function round(k) {
    r = k; tries = 0; fb.textContent = ''; fb.className = 'fb'; btn.style.display = 'none'; const q = R[k];
    const x = 90, y = 190, L = OB.len(q.proj, q.d), o = OB.off(q.angle, L), front = OB.shapes.box(x, y, q.w, q.h), pr = OB.prism(front, o), target = [x + q.w + o.x, y + o.y];
    info.innerHTML = `<b>Round ${k + 1} of ${N}</b>: ${q.proj === 'cabinet' ? 'Cabinet' : 'Cavalier'} projection at ${q.angle}°, real depth ${q.d} mm. Receding line length = <b>${L} mm</b>. Click the end of the receding line from the <b>top right corner</b> of the front face.`;
    let dots = ''; for (let gx = 10; gx < 560; gx += 10) for (let gy = 10; gy < 360; gy += 10) dots += `<circle class="o-grid" cx="${gx}" cy="${gy}" r="${gx % 50 === 0 && gy % 50 === 0 ? 1.8 : 0.9}"/>`;
    stage2.innerHTML = OB.svg(560, 360, `${dots}${OB.poly(front, 'o-front')}${front.map((p, i) => OB.P(p, front[(i + 1) % 4], 'o-vis')).join('')}<circle class="o-start" cx="${x + q.w}" cy="${y}" r="5"/><g class="lg"></g>`, 'big loc');
    const svg = stage2.querySelector('svg'), lg = svg.querySelector('.lg');
    svg.onclick = (e) => {
      if (btn.style.display !== 'none') return; const pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY; const c = pt.matrixTransform(svg.getScreenCTM().inverse()), dist = Math.hypot(c.x - target[0], c.y - target[1]); tries++;
      if (dist <= 14) { done(true); } else { misses++; sfx.play('bad'); lg.innerHTML += `<circle class="o-miss" cx="${c.x.toFixed(1)}" cy="${c.y.toFixed(1)}" r="6"/>`;
        if (tries === 1) { fb.className = 'fb bad'; fb.textContent = `Not quite. Use the angle (${q.angle}° from the horizontal) and the length (${L} mm). A guide line is shown.`; lg.innerHTML += `<line class="o-guide" x1="${x + q.w}" y1="${y}" x2="${x + q.w + OB.off(q.angle, 120).x}" y2="${y + OB.off(q.angle, 120).y}"/>`; } else if (tries >= 2) { fb.className = 'fb bad'; fb.textContent = 'The correct corner is shown.'; done(false); } }
    };
    function done(ok) { svg.querySelector('.lg').innerHTML += ''; const g2 = svg.querySelector('.lg'); g2.innerHTML += `<g class="o-reveal">${OB.block(pr)}</g>`; if (ok) { fb.className = 'fb good'; fb.textContent = 'Correct! That is the end of the receding line, and the back corner of the block.'; sfx.play('ok'); } btn.textContent = k + 1 < N ? 'Next round' : 'Finish'; btn.style.display = ''; if (k + 1 === N) { api.record(misses === 0); if (!fin) { fin = true; sfx.play('cheer'); api.unlock(); } } }
  }
  btn.onclick = () => { if (r + 1 < N) round(r + 1); };
  round(0); return { gate: true };
};
