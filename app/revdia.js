// revdia.js: small SVG diagram maker for the revision notes.  window.revDia(spec) -> '<svg ...>' string.
// Types: flow, hub, tree, layers, cycle, oblique, logsec, stack, ladder, blocks, vplscreen, label
(function () {
  const C = { p: '#6a1fd0', b: '#0b6fb8', a: '#e8a42b', g: '#2e9e5b', r: '#c0392b', o: '#e8761e', t: '#13949b', k: '#8c5a20', ink: '#1d1330' };
  const PAL = [C.b, C.g, C.a, C.p, C.r, C.t, C.o, C.k];
  const col = (c, i) => C[c] || c || PAL[(i || 0) % PAL.length];
  const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const strip = (s) => String(s).replace(/<[^>]+>/g, '');
  const wrap = (s, n) => { const w = strip(s).split(/\s+/), L = []; let c = ''; w.forEach((x) => { if (c && (c + ' ' + x).length > n) { L.push(c); c = x; } else c = c ? c + ' ' + x : x; }); if (c) L.push(c); return L; };
  const FONT = 'font-family="Segoe UI,Arial,sans-serif"';
  const txt = (x, y, lines, o = {}) => { const fs = o.fs || 13, lh = fs * 1.28, y0 = y - (lines.length - 1) * lh / 2; return `<text x="${x}" y="${y0}" text-anchor="${o.anchor || 'middle'}" dominant-baseline="central" font-size="${fs}" font-weight="${o.w || 600}" fill="${o.fill || C.ink}" ${FONT}>${lines.map((l, i) => `<tspan x="${x}" dy="${i ? lh : 0}">${esc(l)}</tspan>`).join('')}</text>`; };
  const rect = (x, y, w, h, fill, stroke, r = 8, extra = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}" stroke="${stroke || 'none'}" stroke-width="2" ${extra}/>`;
  const tint = (c) => c + '22';
  const line = (x1, y1, x2, y2, c, o = {}) => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${c || '#555'}" stroke-width="${o.w || 2}" ${o.dash ? `stroke-dasharray="${o.dash}"` : ''} ${o.arrow ? 'marker-end="url(#rvah)"' : ''} stroke-linecap="round"/>`;
  const num = (x, y, n, c) => `<circle cx="${x}" cy="${y}" r="11" fill="${c}"/>` + txt(x, y + 0.5, [String(n)], { fs: 12, w: 800, fill: '#fff' });
  const svg = (H, inner, label) => `<svg class="rvd" viewBox="0 0 640 ${H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${esc(label || 'diagram')}"><defs><marker id="rvah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#555"/></marker></defs>${inner}</svg>`;
  const edge = (cx, cy, w, h, dx, dy) => { const n = Math.hypot(dx, dy) || 1, ux = dx / n, uy = dy / n, t = Math.min(ux ? (w / 2) / Math.abs(ux) : 1e9, uy ? (h / 2) / Math.abs(uy) : 1e9); return [cx + ux * t, cy + uy * t]; };

  const D = {};
  // ---- steps in order, wrapping onto rows
  D.flow = (s) => { const st = s.steps, n = st.length, cols = s.cols || (n <= 4 ? n : n <= 6 ? 3 : 4), gap = 30, w = Math.floor((620 - gap * (cols - 1)) / cols), mc = Math.floor((w - 16) / 6.9);
    const lines = st.map((x) => wrap(x, mc)), lh = 16, h = Math.max(...lines.map((l) => l.length)) * lh + 26, rows = Math.ceil(n / cols), vg = 34, H = rows * h + (rows - 1) * vg + 20; let o = '';
    const pos = st.map((_, i) => { const r = Math.floor(i / cols), c = i % cols; return [10 + c * (w + gap), 10 + r * (h + vg)]; });
    st.forEach((_, i) => { const [x, y] = pos[i], c = col(s.col, s.mix ? i : 0); o += rect(x, y, w, h, tint(c), c) + txt(x + w / 2, y + h / 2 + 2, lines[i], { fs: 13 }) + num(x + 2, y + 2, i + 1, c);
      if (i < n - 1) { const [nx, ny] = pos[i + 1]; if (ny === y) o += line(x + w + 2, y + h / 2, nx - 2, y + h / 2, '#555', { arrow: 1 }); else o += `<path d="M${x + w / 2},${y + h + 2} V${y + h + vg / 2} H${nx + w / 2} V${ny - 3}" fill="none" stroke="#555" stroke-width="2" marker-end="url(#rvah)"/>`; } });
    return svg(H, o, s.title); };

  // ---- one idea in the middle with the points around it
  D.hub = (s) => { const it = s.items, n = it.length, L = it.slice(0, Math.ceil(n / 2)), R = it.slice(Math.ceil(n / 2)), bw = 218, mc = Math.floor((bw - 16) / 6.9), lh = 16;
    const hh = (x) => wrap(x, mc).length * lh + 16, rowH = Math.max(...it.map(hh), 40) + 12, rows = L.length, H = rows * rowH + 20; let o = '';
    const cx = 320, cy = H / 2, cl = wrap(s.centre, 14);
    const place = (arr, left) => arr.forEach((t, i) => { const y = 10 + i * rowH + (rowH - 12) / 2, x = left ? 6 : 640 - bw - 6, c = col(s.col, s.mix === false ? 0 : i + (left ? 0 : L.length)), h = hh(t); const ex = left ? x + bw : x;
      o += line(ex, y, cx + (left ? -62 : 62), cy + (y - cy) * 0.25, c, { w: 2 }) + rect(x, y - h / 2, bw, h, tint(c), c) + txt(x + bw / 2, y + 1, wrap(t, mc), { fs: 13 }); });
    place(L, true); place(R, false);
    o += `<ellipse cx="${cx}" cy="${cy}" rx="78" ry="${Math.max(38, cl.length * 11 + 14)}" fill="${C.p}"/>` + txt(cx, cy + 1, cl, { fs: 15, w: 800, fill: '#fff' });
    return svg(H, o, s.centre); };

  // ---- a family tree: root, headed groups, items under each
  D.tree = (s) => { const g = s.groups, n = g.length, gap = 14, w = Math.floor((620 - gap * (n - 1)) / n), mc = Math.floor((w - 24) / 6.7), lh = 16, rootW = 250; let o = ''; const rootL = wrap(s.root, 34), rh = rootL.length * 17 + 18;
    const items = g.map((q) => (q.items || []).map((i) => wrap(i, mc))), hh = g.map((q) => wrap(q.h, Math.floor((w - 10) / 7.4)).length * 17 + 14), hhMax = Math.max(...hh);
    const bodyH = Math.max(...items.map((l) => l.reduce((a, b) => a + b.length * lh + 6, 8))), top = rh + 36, H = top + hhMax + bodyH + 20;
    o += rect(320 - rootW / 2, 8, rootW, rh, C.p, C.p) + txt(320, 8 + rh / 2 + 1, rootL, { fs: 15, w: 800, fill: '#fff' });
    g.forEach((q, i) => { const c = col(q.col, i), x = 10 + i * (w + gap), cx = x + w / 2; o += `<path d="M320,${8 + rh} V${8 + rh + 14} H${cx} V${top}" fill="none" stroke="#555" stroke-width="2"/>`;
      o += rect(x, top, w, hhMax, c, c) + txt(cx, top + hhMax / 2 + 1, wrap(q.h, Math.floor((w - 10) / 7.4)), { fs: 14, w: 800, fill: '#fff' }) + rect(x, top + hhMax - 4, w, bodyH + 4, tint(c), c, 6, 'style="paint-order:stroke"');
      let y = top + hhMax + 10; items[i].forEach((ln) => { o += `<circle cx="${x + 10}" cy="${y + 7}" r="3" fill="${c}"/>` + txt(x + 19, y + 8 + (ln.length - 1) * lh / 2, ln, { anchor: 'start', fs: 12.5, w: 500 }); y += ln.length * lh + 6; }); });
    return svg(H, o, s.root); };

  // ---- ranked layers (e.g. waste hierarchy), best first
  D.layers = (s) => { const L = s.layers, n = L.length, rowH = Math.max(58, ...L.map((l) => wrap(l.d || '', 56).length * 16 + 16)), top = 150, bot = 90, H = n * rowH + 14; let o = '';
    L.forEach((l, i) => { const c = col(l.col, i), y = 6 + i * rowH, t1 = top - (top - bot) * i / n, t2 = top - (top - bot) * (i + 1) / n, cx = 130; o += `<polygon points="${cx - t1},${y} ${cx + t1},${y} ${cx + t2},${y + rowH - 4} ${cx - t2},${y + rowH - 4}" fill="${c}"/>` + txt(cx, y + rowH / 2 - 2, [l.h], { fs: 15, w: 800, fill: '#fff' }) + line(cx + t2 + 8, y + rowH / 2 - 2, 290, y + rowH / 2 - 2, c, { w: 2, dash: '4 3' }) + txt(298, y + rowH / 2 - 2, wrap(l.d || '', 56), { anchor: 'start', fs: 13, w: 500 }); });
    if (s.top) o += txt(130, H - 2, [''], {}); return svg(H, o, 'ranked layers'); };

  // ---- things going round in a circle
  D.cycle = (s) => { const nd = s.nodes, n = nd.length, w = 170, mc = Math.floor((w - 14) / 6.9), lines = nd.map((t) => wrap(t, mc)), h = Math.max(...lines.map((l) => l.length)) * 16 + 18, rx = 205, ry = Math.max(100, (n > 4 ? 120 : 100)), H = 2 * ry + h + 24, cx = 320, cy = H / 2; let o = ''; const P = nd.map((_, i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / n; return [cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]; });
    nd.forEach((_, i) => { const [x, y] = P[i], [x2, y2] = P[(i + 1) % n], dx = x2 - x, dy = y2 - y, a = edge(x, y, w, h, dx, dy), b = edge(x2, y2, w, h, -dx, -dy); o += line(a[0], a[1], b[0] - Math.sign(b[0] - a[0]) * 3, b[1] - Math.sign(b[1] - a[1]) * 3, '#555', { arrow: 1 }); });
    nd.forEach((_, i) => { const [x, y] = P[i], c = col(s.col, i); o += rect(x - w / 2, y - h / 2, w, h, tint(c), c) + txt(x, y + 1, lines[i], { fs: 13 }); });
    if (s.centre) o += txt(cx, cy, wrap(s.centre, 18), { fs: 15, w: 800, fill: C.p });
    return svg(H, o, s.centre || 'cycle'); };

  // ---- cavalier and cabinet blocks side by side
  const obl = (x0, y0, w, h, d, ang, c) => { const a = ang * Math.PI / 180, ox = d * Math.cos(a), oy = -d * Math.sin(a); let o = '';
    o += `<polygon points="${x0},${y0} ${x0 + ox},${y0 + oy} ${x0 + w + ox},${y0 + oy} ${x0 + w},${y0}" fill="#cfe8fb" stroke="#1d1330" stroke-width="2"/>`;
    o += `<polygon points="${x0 + w},${y0} ${x0 + w + ox},${y0 + oy} ${x0 + w + ox},${y0 + h + oy} ${x0 + w},${y0 + h}" fill="#9fcdf0" stroke="#1d1330" stroke-width="2"/>`;
    o += `<rect x="${x0}" y="${y0}" width="${w}" height="${h}" fill="#fff6d8" stroke="#1d1330" stroke-width="2.5"/>`;
    o += line(x0, y0 + h, x0 + ox, y0 + h + oy, '#1d1330', { w: 1.5, dash: '5 4' }) + line(x0 + ox, y0 + h + oy, x0 + w + ox, y0 + h + oy, '#1d1330', { w: 1.5, dash: '5 4' }) + line(x0 + ox, y0 + oy, x0 + ox, y0 + h + oy, '#1d1330', { w: 1.5, dash: '5 4' });
    o += `<path d="M${x0 + w + 34},${y0} A34,34 0 0 0 ${x0 + w + 34 * Math.cos(a)},${y0 - 34 * Math.sin(a)}" fill="none" stroke="${c}" stroke-width="2"/>` + txt(x0 + w + 52, y0 - 8, [ang + '°'], { fs: 13, w: 800, fill: c });
    return [o, ox, oy]; };
  D.oblique = (s) => { const ang = s.angle || 45; let o = ''; const A = obl(40, 170, 120, 80, 100, ang, C.r), B = obl(360, 170, 120, 80, 50, ang, C.r); o += A[0] + B[0];
    o += txt(110, 22, ['Cavalier projection'], { fs: 16, w: 800, fill: C.b }) + txt(110, 42, ['receding lines drawn full length (1 : 1)'], { fs: 12.5, w: 500 }) + txt(430, 22, ['Cabinet projection'], { fs: 16, w: 800, fill: C.g }) + txt(430, 42, ['receding lines drawn half length (1 : 2)'], { fs: 12.5, w: 500 });
    o += txt(100, 272, ['front face: true shape and size'], { fs: 12.5, fill: C.ink }) + txt(420, 272, ['front face: true shape and size'], { fs: 12.5 });
    o += txt(240, 120, ['receding lines'], { fs: 12.5, fill: C.r, w: 700, anchor: 'start' }) + txt(530, 140, ['receding lines'], { fs: 12.5, fill: C.r, w: 700, anchor: 'start' });
    o += txt(320, 304, ['Hidden edges are dashed.  Visible edges are thick.  Both types keep the front face true shape.'], { fs: 12.5, w: 500 });
    return svg(318, o, 'cavalier and cabinet oblique projection'); };

  // ---- a log and two ways of sawing it
  D.logsec = () => { const circ = (cx, cy, r, f, st, sw) => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${f}" stroke="${st || 'none'}" stroke-width="${sw || 2}"/>`; let o = '';
    o += circ(130, 120, 92, '#6b4423') + circ(130, 120, 84, '#e9cf9c') + circ(130, 120, 56, '#b5763a') + [20, 32, 44].map((r) => `<circle cx="130" cy="120" r="${r}" fill="none" stroke="#8c5a20" stroke-width="1" stroke-dasharray="3 3"/>`).join('') + circ(130, 120, 6, '#4a2a10');
    const lab = (y, ex, ey, t) => line(ex, ey, 272, y, '#555', { w: 1.5 }) + txt(280, y, [t], { anchor: 'start', fs: 13, w: 600 });
    o += lab(34, 175, 50, 'Bark: protects the tree') + lab(72, 175, 88, 'Sapwood: pale, carries water') + lab(116, 160, 120, 'Heartwood: dark, strongest') + lab(160, 130, 120, 'Pith: soft centre') + lab(200, 112, 100, 'Annual rings: one for each year');
    o += txt(130, 232, ['Cross-section of a log'], { fs: 13, w: 800, fill: C.b });
    const cl = (id, cx, cy, r) => `<clipPath id="${id}"><circle cx="${cx}" cy="${cy}" r="${r}"/></clipPath>`;
    o += cl('rvc1', 170, 330, 62) + cl('rvc3', 470, 330, 62);
    o += circ(170, 330, 62, '#e9cf9c', '#6b4423', 4) + `<g clip-path="url(#rvc1)">${[-45, -22, 0, 22, 45].map((d) => line(170 + d, 260, 170 + d, 400, '#6b4423', { w: 2 })).join('')}</g>` + txt(170, 410, ['Through-and-through sawing'], { fs: 13, w: 800, fill: C.g }) + txt(170, 428, ['parallel cuts; quick; most timber'], { fs: 12, w: 500 });
    o += circ(470, 330, 62, '#e9cf9c', '#6b4423', 4) + `<g clip-path="url(#rvc3)">${line(408, 330, 532, 330, '#6b4423', { w: 2.5 })}${line(470, 268, 470, 392, '#6b4423', { w: 2.5 })}${[-32, -14].map((d) => line(408, 330 + d, 470, 330 + d, '#6b4423', { w: 1.5 }) + line(470, 330 - d, 532, 330 - d, '#6b4423', { w: 1.5 }) + line(470 + d, 330, 470 + d, 268, '#6b4423', { w: 1.5 }) + line(470 - d, 330, 470 - d, 392, '#6b4423', { w: 1.5 })).join('')}</g>` + txt(470, 410, ['Quarter sawing'], { fs: 13, w: 800, fill: C.a }) + txt(470, 428, ['cut in four, then sawn; steadier, more waste'], { fs: 12, w: 500 });
    return svg(442, o, 'log cross-section and sawing methods'); };

  // ---- a stack of timber drying in the air
  D.stack = () => { let o = ''; const X = 30, W = 270; o += rect(X - 20, 220, W + 40, 8, '#8a8a8a', '#666', 0);
    [0, 1].forEach((i) => { o += rect(X + 10 + i * (W - 70), 196, 50, 24, '#c9b9a3', '#8a7a62', 2); });
    for (let r = 0; r < 5; r++) { const y = 176 - r * 30; o += rect(X, y, W, 18, '#e9cf9c', '#8c5a20', 2); if (r < 4) [0, 1, 2].forEach((k) => { o += rect(X + 20 + k * (W - 60) / 2, y - 12, 20, 12, '#b5763a', '#8c5a20', 1); }); }
    o += `<polygon points="${X - 15},${34} ${X + W / 2},${10} ${X + W + 15},${34}" fill="#b0463a" stroke="#6e2a22" stroke-width="2"/>`;
    const lab = (y, ex, ey, t) => line(ex, ey, 330, y, '#555', { w: 1.5 }) + txt(338, y, wrap(t, 40), { anchor: 'start', fs: 13, w: 600 });
    o += lab(26, X + W - 20, 28, 'Roof or cover: keeps off rain and sun') + lab(92, X + W, 110, 'Planks laid in layers') + lab(140, X + W - 24, 150, 'Spacers (stickers): let air pass between the planks') + lab(206, X + W - 40, 208, 'Raised foundation: keeps the timber off the damp ground');
    return svg(244, o, 'air-seasoning stack'); };

  // ---- ladder against a wall
  D.ladder = () => { const gy = 236, sc = 46, wx = 470, top = gy - 4 * sc, fx = wx - sc; let o = '';
    o += rect(wx, 14, 40, gy - 14, '#d9cdb8', '#8a7a62', 0) + txt(wx + 20, 120, ['WALL'], { fs: 12, fill: '#6b5a40' }) + rect(20, gy, 600, 22, '#9bb98a', '#6f8f5e', 0) + txt(110, gy + 11, ['firm, level ground'], { fs: 12.5, w: 600, fill: '#27481a' });
    o += line(fx, gy, wx, top, '#7a4a1a', { w: 7 }) + line(fx + 10, gy, wx + 10, top, '#7a4a1a', { w: 5 }) + [0.2, 0.4, 0.6, 0.8].map((t) => line(fx + (wx - fx) * t + 2, gy + (top - gy) * t, fx + (wx - fx) * t + 12, gy + (top - gy) * t, '#7a4a1a', { w: 4 })).join('');
    o += line(fx, gy + 30, wx, gy + 30, C.r, { w: 2, arrow: 1 }) + line(wx, gy + 30, fx, gy + 30, C.r, { w: 2, arrow: 1 }) + txt((fx + wx) / 2, gy + 44, ['1 m out'], { fs: 13, w: 800, fill: C.r });
    o += line(wx + 56, gy, wx + 56, top, C.b, { w: 2, arrow: 1 }) + line(wx + 56, top, wx + 56, gy, C.b, { w: 2, arrow: 1 }) + txt(wx + 66, (gy + top) / 2, ['4 m up'], { fs: 13, w: 800, fill: C.b, anchor: 'start' });
    o += txt(20, 40, ['Safe angle'], { fs: 16, w: 800, fill: C.p, anchor: 'start' }) + txt(20, 64, ['For every 4 m of height,'], { fs: 14, w: 700, fill: C.p, anchor: 'start' }) + txt(20, 84, ['put the foot of the ladder'], { fs: 14, w: 700, fill: C.p, anchor: 'start' }) + txt(20, 104, ['1 m out from the wall.'], { fs: 14, w: 700, fill: C.p, anchor: 'start' });
    o += txt(20, 140, ['Too steep: it can tip backwards.'], { fs: 12.5, w: 500, anchor: 'start' }) + txt(20, 158, ['Too flat: the foot can slide out.'], { fs: 12.5, w: 500, anchor: 'start' });
    return svg(286, o, 'ladder at a safe angle'); };

  // ---- a stack of script blocks
  const BC = { hat: '#f5a623', motion: '#7b4fd0', looks: '#e8a42b', control: '#2e9e5b', sense: '#1f77d0', pen: '#13949b' };
  D.blocks = (s) => { const R = s.rows, rh = 36, W = R.map((r) => Math.max(210, r.t.length * 8 + 30)), end = Math.max(...R.map((r, i) => 20 + (r.i || 0) * 26 + W[i])) + 22; let o = '', y = 10; R.forEach((r, i) => { const x = 20 + (r.i || 0) * 26, c = BC[r.c] || r.c || '#555', w = W[i];
    o += rect(x, y, w, rh - 4, c, 'none', 8) + txt(x + 12, y + (rh - 4) / 2 + 1, [r.t], { anchor: 'start', fs: 14, w: 700, fill: '#fff' }); if (r.n) o += txt(end, y + (rh - 4) / 2 + 1, [r.n], { anchor: 'start', fs: 13, w: 500, fill: C.ink }); y += rh; });
    return svg(y + 8, o, s.title || 'script blocks'); };

  // ---- the screen of a visual programming tool
  D.vplscreen = () => { let o = ''; o += rect(10, 8, 620, 232, '#f7f9fc', '#9aa7b8', 8) + rect(10, 8, 620, 34, '#4c97ff', '#4c97ff', 8) + `<polygon points="40,16 40,34 56,25" fill="#2e9e5b"/><rect x="70" y="17" width="16" height="16" fill="#c0392b"/>`;
    ['#7b4fd0', '#e8a42b', '#2e9e5b', '#1f77d0', '#13949b'].forEach((c, i) => { o += `<circle cx="34" cy="${70 + i * 32}" r="10" fill="${c}"/>`; });
    o += rect(70, 54, 130, 178, '#eef3fb', '#c4d0e0', 4) + rect(210, 54, 260, 178, '#fff', '#c4d0e0', 4) + rect(480, 54, 140, 100, '#fff', '#9aa7b8', 4) + rect(480, 164, 140, 68, '#eef3fb', '#c4d0e0', 4);
    [['when flag clicked', '#f5a623', 0], ['ask "Is it wet?"', '#1f77d0', 1], ['if answer = yes', '#2e9e5b', 2], ['say "Dry the floor"', '#e8a42b', 3]].forEach((b, i) => { o += rect(224 + (i > 2 ? 14 : 0), 66 + i * 30, 160, 26, b[1], 'none', 6) + txt(232 + (i > 2 ? 14 : 0), 79 + i * 30, [b[0]], { anchor: 'start', fs: 12, w: 700, fill: '#fff' }); });
    o += `<circle cx="550" cy="104" r="18" fill="#f5a623"/><rect x="536" y="118" width="28" height="22" rx="4" fill="#f5a623"/>`;
    o += num(110, 25, 1, C.p) + num(48, 232, 2, C.p) + num(76, 60, 3, C.p) + num(216, 60, 4, C.p) + num(486, 60, 5, C.p) + num(486, 170, 6, C.p);
    return svg(250, o, 'visual programming screen'); };

  // ---- a safety label with numbered parts
  D.label = (s) => { const I = (k) => (window.__imgSrc ? window.__imgSrc('icon:' + k) : ''); let o = '';
    o += rect(14, 8, 300, 262, '#fff', '#1d1330', 6, 'stroke-width="3"') + rect(14, 8, 300, 40, C.r, C.r, 6) + txt(164, 28, ['DANGER'], { fs: 22, w: 900, fill: '#fff' });
    o += txt(164, 66, ['Drain cleaner (caustic soda)'], { fs: 14, w: 800 }) + `<image href="${I('ghs-acid')}" x="104" y="76" width="56" height="56"/><image href="${I('ghs-exclam')}" x="168" y="76" width="56" height="56"/>`;
    o += txt(164, 148, ['Causes severe skin burns and eye damage.'], { fs: 11.5, w: 600 }) + txt(164, 172, ['Wear gloves and goggles. Keep out of reach'], { fs: 11.5, w: 500 }) + txt(164, 187, ['of children. Do not mix with other cleaners.'], { fs: 11.5, w: 500 }) + txt(164, 211, ['If in eyes: rinse with water for several minutes.'], { fs: 11.5, w: 500 }) + txt(164, 226, ['If swallowed: do not induce vomiting; get help.'], { fs: 11.5, w: 500 }) + txt(164, 250, ['Store in a cool, dry place. Expiry: 12/2028'], { fs: 11.5, w: 500 });
    const n = [[1, 28, 'Signal word'], [2, 66, 'Name and contents'], [3, 104, 'Hazard symbols'], [4, 148, 'Hazard statement'], [5, 180, 'Precautions: what to wear and avoid'], [6, 218, 'First aid'], [7, 250, 'Storage, disposal and expiry date']];
    n.forEach((q, i) => { const y = 24 + i * 36; o += line(q[0] === 3 ? 224 : 300, q[1], 352, y, '#888', { w: 1.2, dash: '3 3' }) + num(364, y, q[0], C.p) + txt(382, y, wrap(q[2], 30), { anchor: 'start', fs: 13, w: 600 }); });
    return svg(280, o, 'parts of a safety label'); };

  // ---- a number line with marked points and hops
  D.numline = (s) => { const min = s.min, max = s.max, n = max - min, x0 = 40, w = 560, X = (v) => x0 + ((v - min) / n) * w, y = s.y || 120, lab = (v) => (v < 0 ? '−' + -v : String(v)); let o = '';
    o += line(x0 - 14, y, x0 + w + 14, y, '#333', { w: 1.6, arrow: 1 }) + line(x0 + w + 14, y, x0 - 14, y, '#333', { w: 1.6, arrow: 1 });
    for (let v = min; v <= max; v++) { o += line(X(v), y - (v === 0 ? 11 : 7), X(v), y + (v === 0 ? 11 : 7), v === 0 ? C.p : '#333', { w: v === 0 ? 3.5 : 2 }) + txt(X(v), y + 28, [lab(v)], { fs: 14, w: v === 0 ? 800 : 600, fill: v === 0 ? C.p : C.ink }); }
    (s.hops || []).forEach((h, i) => { const a = X(h.a), b = X(h.b), up = h.dn ? 1 : -1, mx = (a + b) / 2, ht = Math.min(60, Math.abs(b - a) * 0.5 + 14), c = col(h.c, i);
      o += `<path d="M${a},${y} Q${mx},${y + up * ht * 1.7} ${b},${y}" fill="none" stroke="${c}" stroke-width="2" marker-end="url(#rvah)"/>` + (h.t ? txt(mx, y + up * (ht * 0.85 + 14), [h.t], { fs: 14, w: 800, fill: c }) : ''); });
    (s.marks || []).forEach((m, i) => { const c = col(m.c, i + 2); o += `<circle cx="${X(m.v)}" cy="${y}" r="6" fill="${c}"/>` + (m.t ? txt(X(m.v), y - (m.up || 22), [m.t], { fs: 14, w: 800, fill: c }) : ''); });
    return svg(s.h || 190, o, 'number line'); };

  // ---- a free-form picture: polygons, lines, circles and labels in a 640 x h box
  D.shapes = (s) => { let o = ''; (s.items || []).forEach((q) => { const c = col(q.c, 0);
    if (q.k === 'poly') o += `<polygon points="${q.pts.map((p) => p.join(',')).join(' ')}" fill="${q.fill || 'none'}" stroke="${c}" stroke-width="${q.w || 2.5}" stroke-linejoin="round"/>`;
    else if (q.k === 'line') o += line(q.a[0], q.a[1], q.b[0], q.b[1], c, { w: q.w || 2.5, dash: q.dash });
    else if (q.k === 'arrow') o += line(q.a[0], q.a[1], q.b[0], q.b[1], c, { w: q.w || 2.5, arrow: 1 });
    else if (q.k === 'circle') o += `<circle cx="${q.x}" cy="${q.y}" r="${q.r}" fill="${q.fill || 'none'}" stroke="${c}" stroke-width="${q.w || 2.5}"/>`;
    else if (q.k === 'ell') o += `<ellipse cx="${q.x}" cy="${q.y}" rx="${q.rx}" ry="${q.ry}" fill="${q.fill || 'none'}" stroke="${c}" stroke-width="${q.w || 2.5}"/>`;
    else if (q.k === 'dot') o += `<circle cx="${q.x}" cy="${q.y}" r="${q.r || 4}" fill="${c}"/>`;
    else if (q.k === 'arc') o += `<path d="M${q.x + q.r * Math.cos(q.a0)},${q.y + q.r * Math.sin(q.a0)} A${q.r},${q.r} 0 ${Math.abs(q.a1 - q.a0) > Math.PI ? 1 : 0} 1 ${q.x + q.r * Math.cos(q.a1)},${q.y + q.r * Math.sin(q.a1)}" fill="none" stroke="${c}" stroke-width="${q.w || 2.5}"/>`;
    else if (q.k === 'text') o += txt(q.x, q.y, String(q.t).split('|'), { fs: q.fs || 14, w: q.b === false ? 500 : 700, fill: q.c ? c : C.ink, anchor: q.a || 'middle' }); });
    return svg(s.h || 260, o, s.title || 'diagram'); };
  // ---- a graph: axes, straight lines and points
  D.graph = (s) => { const x0 = 70, y0 = 14, w = 500, h = (s.h || 280) - 50, X = (v) => x0 + ((v - s.xmin) / (s.xmax - s.xmin)) * w, Y = (v) => y0 + h - ((v - s.ymin) / (s.ymax - s.ymin)) * h, st = s.step || 1; let o = '';
    for (let v = Math.ceil(s.xmin); v <= s.xmax; v += st) o += line(X(v), y0, X(v), y0 + h, '#d6dde6', { w: 1 }); for (let v = Math.ceil(s.ymin); v <= s.ymax; v += st) o += line(x0, Y(v), x0 + w, Y(v), '#d6dde6', { w: 1 });
    o += line(x0, Y(0), x0 + w + 10, Y(0), '#333', { w: 1.8, arrow: 1 }) + line(X(0), y0 + h, X(0), y0 - 8, '#333', { w: 1.8, arrow: 1 });
    for (let v = Math.ceil(s.xmin); v <= s.xmax; v += st) if (v) o += txt(X(v), Y(0) + 15, [(v < 0 ? '−' : '') + Math.abs(v)], { fs: 11, fill: '#555' });
    for (let v = Math.ceil(s.ymin); v <= s.ymax; v += st) if (v) o += txt(X(0) - 8, Y(v) + 1, [(v < 0 ? '−' : '') + Math.abs(v)], { fs: 11, fill: '#555', anchor: 'end' });
    o += txt(x0 + w + 16, Y(0) + 4, ['x'], { fs: 13, w: 800, fill: C.p }) + txt(X(0) + 12, y0 - 2, ['y'], { fs: 13, w: 800, fill: C.p });
    (s.lines || []).forEach((l, i) => { const c = col(l.c, i); o += line(X(l.a[0]), Y(l.a[1]), X(l.b[0]), Y(l.b[1]), c, { w: 3 }) + (l.t ? txt(X(l.b[0]) + (l.dx || 14), Y(l.b[1]) + (l.dy || -8), [l.t], { fs: 13, w: 800, fill: c, anchor: 'start' }) : ''); });
    (s.pts || []).forEach((p, i) => { const c = col(p.c, i + 2); o += `<circle cx="${X(p.p[0])}" cy="${Y(p.p[1])}" r="5" fill="${c}"/>` + (p.t ? txt(X(p.p[0]) + (p.dx || 10), Y(p.p[1]) + (p.dy || -10), [p.t], { fs: 13, w: 800, fill: c, anchor: 'start' }) : ''); });
    return svg(s.h || 280, o, 'graph'); };

  window.revDia = (s) => { try { return D[s.type] ? D[s.type](s) : ''; } catch (e) { console.error('revDia', s.type, e); return ''; } };
})();
