// engine28.js: BOARD LESSONS. A tutor's blackboard that is written on while a caption explains it, like a short explainer video.
// The drawing runtime (stroked shapes, handwritten text, wobble that is identical on every frame, beats that fit the drawing to the
// words) follows haiderfarooq3/khan-explainer (MIT, see app/LICENSE-khan-explainer.txt); here it runs live in the page instead of
// rendering an MP4, and the beats are plain JSON written by scripts/mathboard.py.
//   { type:'board', title, beats:[ { say:'caption', clear?:true, dur?:seconds, ops:[ {o:'w', t:'x^2 + 3', x, y, s, c, k:'center'} ... ] } ] }
// ops: w write | ln line | ar arrow | ov oval | bx box | ck tick | pg polygon | ci circle | dt dot | arc | fr text with fractions | nl number line | ax axes | mat matrix | bar bars
// In the text of a write op:  x^2  x_1  x^{n+1}  \f{3|4} (a fraction).   Each op may carry w: how much of the beat it takes.
(function () {
  const W = 1280, H = 640, SCALE = 1.2, FONT = '"Kalam","Chalkboard SE","Segoe Print",cursive';
  const C = { yellow: '#ffe066', blue: '#4fc3f7', orange: '#ffb74d', pink: '#f48fb1', green: '#81c784', red: '#ef5350', purple: '#b39ddb', white: '#f2f2f2', grey: '#9aa7a2' };
  const clamp = (v) => Math.max(0, Math.min(1, v));
  const col = (c) => C[c] || c || C.white;
  const words = (s) => String(s || '').replace(/<[^>]+>/g, ' ').split(/\s+/).filter(Boolean).length;
  const plainText = (s) => String(s || '').replace(/<[^>]+>/g, '').replace(/\^\{?([^}\s]*)\}?/g, ' to the power $1 ').replace(/\\f\{([^|]*)\|([^}]*)\}/g, ' $1 over $2 ').replace(/_/g, ' ');

  // ---- shapes: points for stroke(). Wobble uses sin, never random, so every frame redraws the identical line.
  function curve(a, b, ctrl, n = 40) {
    const m = ctrl || [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], pts = [], amp = Math.min(2, Math.hypot(b[0] - a[0], b[1] - a[1]) / 80);
    for (let i = 0; i <= n; i++) { const u = i / n, v = 1 - u, w = amp * Math.sin(u * 9); pts.push([v * v * a[0] + 2 * v * u * m[0] + u * u * b[0] + w, v * v * a[1] + 2 * v * u * m[1] + u * u * b[1] + w]); }
    return pts;
  }
  function oval(cx, cy, rx, ry) { const pts = []; for (let i = 0; i <= 80; i++) { const a = -Math.PI / 2 + (i / 80) * Math.PI * 2.08, k = 1 + 0.03 * Math.sin(a * 3 + cx) + 0.025 * (i / 80); pts.push([cx + Math.cos(a) * rx * k, cy + Math.sin(a) * ry * k]); } return pts; }
  const boxPts = (x, y, w, h) => [].concat(curve([x, y], [x + w, y + 2], null, 14), curve([x + w, y + 2], [x + w - 2, y + h], null, 10), curve([x + w - 2, y + h], [x + 1, y + h - 2], null, 14), curve([x + 1, y + h - 2], [x - 2, y - 5], null, 10));
  const polyPts = (P, close) => { const out = []; const n = P.length; for (let i = 0; i < (close ? n : n - 1); i++) out.push(...curve(P[i], P[(i + 1) % n], null, 18)); return out; };

  function Board(g) {
    let pen = null;
    const stroke = (pts, p, o = {}) => { if (p <= 0 || !pts.length) return; const n = Math.max(2, Math.ceil(pts.length * p)); g.strokeStyle = col(o.c); g.lineWidth = o.width || 4.5; g.lineCap = g.lineJoin = 'round'; g.beginPath(); g.moveTo(...pts[0]); for (let i = 1; i < n; i++) g.lineTo(...pts[i]); g.stroke(); if (p < 1) pen = pts[n - 1]; };
    // text with ^ _ and \f{a|b}: parsed into runs, widths measured once, letters uncovered in order
    const parse = (str) => { const out = []; let i = 0, cur = ''; const flush = () => { if (cur) { out.push({ t: cur, k: 'n' }); cur = ''; } };
      while (i < str.length) { const ch = str[i];
        if (ch === '\\' && str[i + 1] === 'f' && str[i + 2] === '{') { const e = str.indexOf('}', i), body = str.slice(i + 3, e).split('|'); flush(); out.push({ k: 'f', n: body[0], d: body[1] || '' }); i = e + 1; }
        else if (ch === '^' || ch === '_') { flush(); let body; if (str[i + 1] === '{') { const e = str.indexOf('}', i); body = str.slice(i + 2, e); i = e + 1; } else { body = str[i + 1] || ''; i += 2; } out.push({ t: body, k: ch === '^' ? 'sup' : 'sub' }); }
        else { cur += ch; i++; } }
      flush(); return out; };
    const write = (str, x, y, p, o = {}) => { if (p <= 0) return; const s = o.s || 40, runs = parse(String(str)), f = (sz, b) => `${b || 'bold'} ${sz}px ${FONT}`;
      const wid = runs.map((r) => { if (r.k === 'f') { g.font = f(s * 0.8); return Math.max(g.measureText(r.n).width, g.measureText(r.d).width) + 10; } g.font = f(r.k === 'n' ? s : s * 0.62); return g.measureText(r.t).width; });
      const total = wid.reduce((a, b) => a + b, 0), count = runs.reduce((a, r) => a + (r.k === 'f' ? r.n.length + r.d.length : r.t.length), 0); let left = Math.ceil(count * p), px = o.k === 'center' ? x - total / 2 : o.k === 'right' ? x - total : x;
      g.fillStyle = col(o.c); g.textAlign = 'left'; g.textBaseline = 'alphabetic';
      runs.forEach((r, i) => { if (left <= 0) return;
        if (r.k === 'f') { const fs = s * 0.8; g.font = f(fs); const wn = g.measureText(r.n).width, wd = g.measureText(r.d).width, cx = px + wid[i] / 2, nn = Math.min(left, r.n.length), nd = Math.min(Math.max(0, left - r.n.length), r.d.length);
          g.fillText(r.n.slice(0, nn), cx - wn / 2, y - s * 0.46); g.fillText(r.d.slice(0, nd), cx - wd / 2, y + s * 0.46); if (nn >= r.n.length) { g.strokeStyle = g.fillStyle; g.lineWidth = Math.max(2.5, s / 14); g.beginPath(); g.moveTo(px + 2, y - s * 0.28); g.lineTo(px + wid[i] - 2, y - s * 0.28); g.stroke(); } left -= r.n.length + r.d.length; }
        else { const sz = r.k === 'n' ? s : s * 0.62, dy = r.k === 'sup' ? -s * 0.4 : r.k === 'sub' ? s * 0.2 : 0; g.font = f(sz); const sub = r.t.slice(0, left); g.fillText(sub, px, y + dy); left -= r.t.length; if (left <= 0 && p < 1) pen = [px + g.measureText(sub).width, y + dy - sz * 0.3]; }
        px += wid[i]; });
      if (p < 1 && !pen) pen = [px, y - s * 0.3]; return total; };
    const dot = (x, y, r, p, o = {}) => { if (p <= 0) return; g.fillStyle = col(o.c); g.beginPath(); g.arc(x, y, r * (0.4 + 0.6 * clamp(p * 3)), 0, 7); g.fill(); };
    const arrowHead = (a, b, o) => { const ang = Math.atan2(b[1] - a[1], b[0] - a[0]); [2.6, -2.6].forEach((d) => stroke([b, [b[0] + Math.cos(ang + d) * 20, b[1] + Math.sin(ang + d) * 20]], 1, o)); };
    const arrow = (a, b, p, o = {}) => { const pts = curve(a, b, o.ctrl); stroke(pts, p, o); if (p >= 1) { const e = pts[40], q = pts[36]; arrowHead(q, e, o); } };
    const check = (x, y, p, o = {}) => { const s = o.s || 40, mid = [x + s * 0.3, y + s]; stroke(curve([x, y + s * 0.55], mid, null, 8).concat(curve(mid, [x + s, y], null, 14)), p, { c: 'green', width: 6, ...o }); };

    // number line: axis, ticks, labels, marked points, then each hop drawn in turn
    const numline = (d, p) => { const { x, y, w, min, max } = d, step = d.step || 1, lab = d.label || 1, n = Math.round((max - min) / step), X = (v) => x + ((v - min) / (max - min)) * w, hops = d.hops || [], marks = d.marks || [];
      stroke([[x - 14, y], [x + w + 14, y]], seg(p, 0, 0.16), { c: 'white', width: 4 }); if (p > 0.16) { arrowHead([x + w, y], [x + w + 14, y], { c: 'white' }); arrowHead([x, y], [x - 14, y], { c: 'white' }); }
      const tk = seg(p, 0.16, 0.34); for (let i = 0; i <= n; i++) { if (i / n > tk + 0.001) break; const v = min + i * step, h = v === 0 ? 14 : 9; stroke([[X(v), y - h], [X(v), y + h]], 1, { c: v === 0 ? 'yellow' : 'white', width: v === 0 ? 5 : 3 }); }
      const lb = seg(p, 0.3, 0.5); for (let i = 0; i <= n; i++) { const v = min + i * step; if (Math.round(v / step) % lab !== 0) continue; if (i / n > lb) break; write(String(v < 0 ? '−' + Math.abs(v) : v), X(v), y + 44, 1, { s: d.ls || 28, k: 'center', c: v === 0 ? 'yellow' : 'grey' }); }
      marks.forEach((m, i) => { const q = seg(p, 0.5 + i * 0.05, 0.56 + i * 0.05); dot(X(m.v), y, 10, q, { c: m.c || 'orange' }); if (m.t) write(m.t, X(m.v), y - (m.up || 34), q, { s: 28, k: 'center', c: m.c || 'orange' }); });
      const t0 = 0.58, per = (1 - t0) / Math.max(1, hops.length); hops.forEach((hh, i) => { const q = seg(p, t0 + i * per, t0 + (i + 1) * per), a = [X(hh.a), y], b = [X(hh.b), y], up = hh.dn ? 1 : -1, mx = (a[0] + b[0]) / 2, ht = Math.min(90, Math.abs(b[0] - a[0]) * 0.5 + 16);
        const pts = curve(a, b, [mx, y + up * ht * 1.7], 40); stroke(pts, seg(q, 0, 0.7), { c: hh.c || 'green', width: 5 }); if (q > 0.7) { arrowHead(pts[35], pts[40], { c: hh.c || 'green' }); } if (hh.t) write(hh.t, mx, y + up * (ht * 0.85 + 22), seg(q, 0.6, 1), { s: 30, k: 'center', c: hh.c || 'green' }); }); };
    // Cartesian axes with points and straight lines
    const axes = (d, p) => { const { x, y, w, h, xmin, xmax, ymin, ymax } = d, step = d.step || 1, X = (v) => x + ((v - xmin) / (xmax - xmin)) * w, Y = (v) => y + h - ((v - ymin) / (ymax - ymin)) * h, pts = d.pts || [], ls = d.ls || [];
      if (d.grid) { const q = seg(p, 0, 0.15); for (let v = Math.ceil(xmin); v <= xmax; v += step) stroke([[X(v), y], [X(v), y + h]], q, { c: 'rgba(255,255,255,.14)', width: 1.5 }); for (let v = Math.ceil(ymin); v <= ymax; v += step) stroke([[x, Y(v)], [x + w, Y(v)]], q, { c: 'rgba(255,255,255,.14)', width: 1.5 }); }
      stroke([[x, Y(0)], [x + w, Y(0)]], seg(p, 0.08, 0.28), { c: 'white', width: 3.5 }); stroke([[X(0), y + h], [X(0), y]], seg(p, 0.08, 0.28), { c: 'white', width: 3.5 });
      if (p > 0.28) { arrowHead([x + w - 10, Y(0)], [x + w, Y(0)], { c: 'white' }); arrowHead([X(0), y + 10], [X(0), y], { c: 'white' }); }
      const lq = seg(p, 0.25, 0.45); if (lq > 0 && !d.nolab) { for (let v = Math.ceil(xmin); v <= xmax; v += step) if (v && lq >= 1) write(String(v < 0 ? '−' + -v : v), X(v), Y(0) + 24, 1, { s: 18, k: 'center', c: 'grey' }); for (let v = Math.ceil(ymin); v <= ymax; v += step) if (v && lq >= 1) write(String(v < 0 ? '−' + -v : v), X(0) - 16, Y(v) + 6, 1, { s: 18, k: 'right', c: 'grey' }); write('x', x + w + 4, Y(0) + 30, lq, { s: 26, c: 'yellow' }); write('y', X(0) + 12, y + 8, lq, { s: 26, c: 'yellow' }); }
      const items = ls.length + pts.length, per = 0.55 / Math.max(1, items); let i = 0;
      ls.forEach((l) => { const q = seg(p, 0.45 + i * per, 0.45 + (i + 1) * per); stroke(curve([X(l.a[0]), Y(l.a[1])], [X(l.b[0]), Y(l.b[1])], null, 30), q, { c: l.c || 'blue', width: 5 }); if (l.t && q > 0.8) write(l.t, X(l.b[0]) + (l.dx || 8), Y(l.b[1]) + (l.dy || -8), seg(q, 0.8, 1), { s: 26, c: l.c || 'blue' }); i++; });
      pts.forEach((q0) => { const q = seg(p, 0.45 + i * per, 0.45 + (i + 1) * per); dot(X(q0.p[0]), Y(q0.p[1]), 8, q, { c: q0.c || 'orange' }); if (q0.t) write(q0.t, X(q0.p[0]) + (q0.dx || 12), Y(q0.p[1]) + (q0.dy || -12), seg(q, 0.5, 1), { s: 26, c: q0.c || 'orange' }); i++; }); };
    const matrix = (d, p) => { const rows = d.rows, s = d.s || 40, cw = d.cw || s * 1.6, rh = d.rh || s * 1.25, n = rows.length, m = rows[0].length, tw = m * cw, th = n * rh, x0 = d.k === 'center' ? d.x - tw / 2 : d.x, y0 = d.y - th / 2;
      const bq = seg(p, 0, 0.25); [[x0 - 14, 1], [x0 + tw + 14, -1]].forEach(([bx, dir]) => stroke([[bx + dir * 12, y0 - 6], [bx, y0 - 6], [bx, y0 + th + 2], [bx + dir * 12, y0 + th + 2]], bq, { c: d.c || 'white', width: 4 }));
      const cells = n * m; rows.forEach((r, i) => r.forEach((v, j) => { const q = seg(p, 0.25 + ((i * m + j) / cells) * 0.75, 0.25 + ((i * m + j + 1) / cells) * 0.75); write(String(v), x0 + j * cw + cw / 2, y0 + i * rh + rh * 0.72, q, { s, k: 'center', c: (d.hl && d.hl.some((h) => h[0] === i && h[1] === j)) ? 'orange' : d.c || 'white' }); })); return [x0, y0, tw, th]; };
    const bars = (d, p) => { const { x, y, w, h } = d, vals = d.vals, n = vals.length, mx = d.max || Math.max(...vals), bw = (w / n) * 0.6; stroke([[x, y], [x, y + h], [x + w, y + h]], seg(p, 0, 0.2), { c: 'white', width: 3.5 });
      vals.forEach((v, i) => { const q = seg(p, 0.2 + (i / n) * 0.8, 0.2 + ((i + 1) / n) * 0.8), bx = x + (i + 0.2) * (w / n) + 4, bh = (v / mx) * h * q; g.fillStyle = col((d.cols || [])[i] || d.c || 'blue'); g.globalAlpha = 0.85; g.fillRect(bx, y + h - bh, bw, bh); g.globalAlpha = 1; if (q >= 1) { write(String(d.labels ? d.labels[i] : i + 1), bx + bw / 2, y + h + 30, 1, { s: 22, k: 'center', c: 'grey' }); write(String(v), bx + bw / 2, y + h - bh - 8, 1, { s: 22, k: 'center', c: 'white' }); } }); };
    const seg = (p, a, b) => clamp((p - a) / (b - a));
    const run = (op, p) => { switch (op.o) {
      case 'w': return write(op.t, op.x, op.y, p, op);
      case 'ln': return stroke(curve(op.a, op.b, op.ctrl), p, op);
      case 'ar': return arrow(op.a, op.b, p, op);
      case 'ov': return stroke(oval(op.x, op.y, op.rx, op.ry), p, op);
      case 'bx': return stroke(boxPts(op.x, op.y, op.w, op.h), p, op);
      case 'ck': return check(op.x, op.y, p, op);
      case 'pg': { const P = op.pts, pts = polyPts(P, op.close !== false); if (op.fill && p >= 1) { g.fillStyle = op.fill; g.beginPath(); P.forEach((q, i) => (i ? g.lineTo(...q) : g.moveTo(...q))); g.closePath(); g.fill(); } return stroke(pts, p, op); }
      case 'ci': { const pts = oval(op.x, op.y, op.r, op.r); if (op.fill && p >= 1) { g.fillStyle = op.fill; g.beginPath(); g.arc(op.x, op.y, op.r, 0, 7); g.fill(); } return stroke(pts, p, op); }
      case 'dt': return dot(op.x, op.y, op.r || 8, p, op);
      case 'arc': { const pts = []; for (let i = 0; i <= 30; i++) { const a = op.a0 + (op.a1 - op.a0) * (i / 30); pts.push([op.x + Math.cos(a) * op.r, op.y + Math.sin(a) * op.r]); } return stroke(pts, p, op); }
      case 'nl': return numline(op, p);
      case 'ax': return axes(op, p);
      case 'mat': return matrix(op, p);
      case 'bar': return bars(op, p);
      default: return null; } };
    return { run, get pen() { return pen; }, resetPen() { pen = null; } };
  }
  const WT = { w: (o) => Math.max(1, String(o.t || '').length / 9), nl: (o) => 4 + (o.hops || []).length * 1.3, ax: (o) => 3 + ((o.pts || []).length + (o.ls || []).length) * 0.9, mat: (o) => 2 + o.rows.length * o.rows[0].length * 0.3, bar: (o) => 3 + o.vals.length * 0.4, pg: () => 1.4, ci: () => 1.2 };
  const weight = (op) => op.w || (WT[op.o] ? WT[op.o](op) : 1);

  // the first n visible characters of some html, with any open tags closed again
  const sliceHtml = (html, n) => { let out = '', seen = 0; const open = [], re = /(<[^>]+>)|([^<]+)/g; let m; while ((m = re.exec(html))) { if (m[1]) { out += m[1]; const tg = /^<\/?([a-z0-9]+)/i.exec(m[1]); if (tg) { if (m[1][1] === '/') open.pop(); else if (!/\/>$/.test(m[1])) open.push(tg[1]); } } else { const room = n - seen; if (room <= 0) break; out += m[2].slice(0, room); seen += Math.min(room, m[2].length); if (seen >= n) break; } } return out + open.reverse().map((x) => `</${x}>`).join(''); };
  kinds.board = (p, v, api) => {
    const sc = el('div', 'scene bd2'); v.append(sc); const cv = document.createElement('canvas'); cv.width = W * SCALE; cv.height = H * SCALE; sc.append(cv); const g = cv.getContext('2d'), B = Board(g), beats = p.beats, N = beats.length;
    const cap = el('div', 'bd-cap'), ctl = el('div', 'bd-ctl'); sc.append(cap, ctl);
    const speech = 'speechSynthesis' in window && !window.ictlFast; let capHtml = '', voice = speech && store.get('boardVoice', false), playing = true, k = 0, t = 0, finished = false, speaking = false, last = performance.now(), dead = false;
    const dur = beats.map((b) => b.dur || Math.max(2.6, words(b.say) / 2.5 + 0.9, b.ops.reduce((a, o) => a + weight(o), 0) * 0.5)), fast = () => !!window.ictlFast, D = (i) => (fast() ? 0.05 : dur[i]);
    ctl.innerHTML = `<span class="bd-n"></span><button class="bd-b bd-play" title="Pause or play (space)">Pause</button><button class="bd-b bd-rep" title="Watch again from the start">Replay</button>${speech ? '<button class="bd-b bd-vo" title="Read the explanation aloud">Voice</button>' : ''}`;
    const nEl = ctl.querySelector('.bd-n'), pBtn = ctl.querySelector('.bd-play'), vBtn = ctl.querySelector('.bd-vo');
    const sayNow = () => { if (!voice || !speech) return; try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(plainText(beats[k].say)); u.rate = 0.95; speaking = true; u.onend = u.onerror = () => { speaking = false; }; speechSynthesis.speak(u); } catch (_) { speaking = false; } };
    const showBeat = () => { nEl.textContent = `${k + 1} / ${N}`; sayNow(); };
    const draw = () => { g.setTransform(SCALE, 0, 0, SCALE, 0, 0); const grad = g.createLinearGradient(0, 0, 0, H); grad.addColorStop(0, '#16302b'); grad.addColorStop(1, '#0f211e'); g.fillStyle = grad; g.fillRect(0, 0, W, H); g.fillStyle = 'rgba(255,255,255,.025)'; g.fillRect(0, H - 70, W, 70);
      g.shadowColor = 'rgba(255,255,255,.22)'; g.shadowBlur = 2; B.resetPen(); let from = 0; for (let i = 0; i <= k; i++) if (beats[i].clear) from = i;
      for (let i = from; i <= k; i++) { const q = i < k ? 1 : clamp(t / Math.max(0.01, D(i) * 0.88)), ops = beats[i].ops || [], ws = ops.map(weight), tot = ws.reduce((a, b) => a + b, 0); let acc = 0; ops.forEach((op, j) => { const pj = clamp((q * tot - acc) / ws[j]); acc += ws[j]; if (pj > 0) B.run(op, pj); }); }
      g.shadowBlur = 0; if (B.pen && playing && !finished) { g.fillStyle = 'rgba(255,255,255,.9)'; g.beginPath(); g.arc(B.pen[0] + 3, B.pen[1] + 3, 5, 0, 7); g.fill(); g.fillStyle = 'rgba(255,230,102,.35)'; g.beginPath(); g.arc(B.pen[0] + 3, B.pen[1] + 3, 11, 0, 7); g.fill(); }
      const text = beats[k].say || '', plain = text.replace(/<[^>]+>/g, ''), shown = Math.ceil(plain.length * clamp(t / Math.max(0.01, D(k) * 0.8))); const html = sliceHtml(text, shown); if (html !== capHtml) { capHtml = html; cap.innerHTML = `<span>${html}</span>`; } };
    const done = () => { if (finished) return; finished = true; api.record(true); api.unlock(); sfx.play('cheer'); strip(sc, 'Click on Next to continue, or Replay to watch again.', true); };
    const tick = (now) => { if (dead || !sc.isConnected) return; const dt = Math.min(0.1, (now - last) / 1000); last = now;
      if (playing && !finished) { t += dt; if (t >= D(k)) { if (speaking && !fast()) t = D(k) - 0.001; else if (k < N - 1) { k++; t = 0; showBeat(); } else { t = D(k); done(); } } }
      draw(); requestAnimationFrame(tick); };
    const setPlay = (on) => { playing = on; pBtn.textContent = on ? 'Pause' : 'Play'; if (speech) { try { on ? speechSynthesis.resume() : speechSynthesis.pause(); } catch (_) {} } };
    pBtn.onclick = () => { sfx.play('click'); setPlay(!playing); };
    ctl.querySelector('.bd-rep').onclick = () => { sfx.play('click'); k = 0; t = 0; finished = false; setPlay(true); showBeat(); strip(sc, 'Watch the board.'); };
    if (vBtn) { vBtn.classList.toggle('on', !!voice); vBtn.onclick = () => { voice = !voice; store.set('boardVoice', voice); vBtn.classList.toggle('on', voice); if (voice) sayNow(); else try { speechSynthesis.cancel(); } catch (_) {} }; }
    const keyf = (e) => { if (!sc.isConnected) return removeEventListener('keydown', keyf); if (e.code === 'Space' && e.target === document.body) { e.preventDefault(); setPlay(!playing); } }; addEventListener('keydown', keyf);
    strip(sc, 'Watch the board. Next skips ahead; Replay watches again.');
    (document.fonts && document.fonts.load ? document.fonts.load(`bold 30px Kalam`) : Promise.resolve()).catch(() => {}).then(() => { showBeat(); last = performance.now(); requestAnimationFrame(tick); });
    window.__board = { seek(i, f) { k = i; t = D(i) * f; setPlay(false); showBeat(); }, steps: N, get k() { return k; }, get done() { return finished; }, run() { const lp = () => { if (finished || dead) return; if (!playing) setPlay(true); setTimeout(lp, 50); }; lp(); } };
    const advance = () => { if (finished && k >= N - 1 && t >= D(k)) return false; if (t < D(k) - 0.01) { t = D(k); return true; } if (k < N - 1) { k++; t = 0; showBeat(); return true; } done(); return false; };
    const back = () => { if (t > 0.4) { t = 0; return true; } if (k > 0) { k--; t = 0; finished = false; showBeat(); return true; } return false; };
    return { gate: true, advance, back, destroy() { dead = true; try { speechSynthesis.cancel(); } catch (_) {} } };
  };
  // the small status helper used by the other kit pages
  const strip = (sc, t, ready) => { let b = sc.querySelector('.fsn-bar'); if (!b) { b = el('div', 'fsn-bar'); sc.append(b); } b.innerHTML = `<span>${t}</span>`; b.classList.toggle('ready', !!ready); };
})();
