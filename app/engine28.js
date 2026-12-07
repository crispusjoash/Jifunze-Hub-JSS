// engine28.js: BOARD LESSONS. A tutor's blackboard that is written on while a caption explains it, like a short explainer video.
// The drawing runtime (stroked shapes, handwritten text, wobble that is identical on every frame, beats that fit the drawing to the
// words) follows haiderfarooq3/khan-explainer (MIT, see app/LICENSE-khan-explainer.txt); here it runs live in the page instead of
// rendering an MP4, and the beats are plain JSON written by scripts/mathboard.py.
//   { type:'board', title, beats:[ { say:'caption', clear?:true, dur?:seconds, ops:[ {o:'w', t:'x^2 + 3', x, y, s, c, k:'center'} ... ] } ] }
// ops: w write | ln line | ar arrow | ov oval | bx box | ck tick | pg polygon | ci circle | dt dot | arc | fr text with fractions | nl number line | ax axes | mat matrix | bar bars
// In the text of a write op:  x^2  x_1  x^{n+1}  \f{3|4} (a fraction).   Each op may carry wt: how much of the beat it takes (do not use w, which some ops use for their width).
(function () {
  const W = 1280, H = 640, FONT = '"Kalam","Chalkboard SE","Segoe Print","Microsoft YaHei","Noto Sans SC","PingFang SC",cursive';
  const C = { yellow: '#ffe066', blue: '#4fc3f7', orange: '#ffb74d', pink: '#f48fb1', green: '#81c784', red: '#ef5350', purple: '#b39ddb', white: '#f2f2f2', grey: '#9aa7a2' };
  const clamp = (v) => Math.max(0, Math.min(1, v));
  const col = (c) => C[c] || c || C.white;
  const words = (s) => String(s || '').replace(/<[^>]+>/g, ' ').split(/\s+/).filter(Boolean).length;
  const plainText = (s) => String(s || '').replace(/<[^>]+>/g, '').replace(/\^\{?([^}\s]*)\}?/g, ' to the power $1 ').replace(/\\f\{([^|]*)\|([^}]*)\}/g, ' $1 over $2 ').replace(/_/g, ' ');

  // ---- shapes: points for stroke(). Wobble uses sin, never random, so every frame redraws the identical line.
  function curve(a, b, ctrl, n = 40) {
    const m = ctrl || [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], pts = [], amp = Math.min(1.1, Math.hypot(b[0] - a[0], b[1] - a[1]) / 130);
    for (let i = 0; i <= n; i++) { const u = i / n, v = 1 - u, w = amp * Math.sin(u * 9); pts.push([v * v * a[0] + 2 * v * u * m[0] + u * u * b[0] + w, v * v * a[1] + 2 * v * u * m[1] + u * u * b[1] + w]); }
    return pts;
  }
  function oval(cx, cy, rx, ry) { const pts = []; for (let i = 0; i <= 80; i++) { const a = -Math.PI / 2 + (i / 80) * Math.PI * 2.08, k = 1 + 0.03 * Math.sin(a * 3 + cx) + 0.025 * (i / 80); pts.push([cx + Math.cos(a) * rx * k, cy + Math.sin(a) * ry * k]); } return pts; }
  const boxPts = (x, y, w, h) => [].concat(curve([x, y], [x + w, y + 2], null, 14), curve([x + w, y + 2], [x + w - 2, y + h], null, 10), curve([x + w - 2, y + h], [x + 1, y + h - 2], null, 14), curve([x + 1, y + h - 2], [x - 2, y - 5], null, 10));
  const polyPts = (P, close) => { const out = []; const n = P.length; for (let i = 0; i < (close ? n : n - 1); i++) out.push(...curve(P[i], P[(i + 1) % n], null, 18)); return out; };

  // 'im' op: a picture (a cut-out photo or icon, looked up by the notes kit's picture keys) fades in on the board; pictures are loaded before the lesson starts
  const PICS = {},imageListeners=new Set();
  const picture = (key) => { if (!(key in PICS)) { const keys=Object.keys(PICS); if(keys.length>=64) delete PICS[keys[0]]; const src = window.__imgSrc ? window.__imgSrc(key) : ''; if (!src) { PICS[key] = null; return null; } const im = new Image();im.addEventListener('load',()=>{for(const listener of imageListeners)listener();}); im.src = src; PICS[key] = im; } return PICS[key]; };
  const preload = (beats, ms = 2500) => { const ims = []; beats.forEach((b) => (b.ops || []).forEach((o) => { if (o.o === 'im') { const im = picture(o.src); if (im && !im.complete) ims.push(new Promise((r) => { im.addEventListener('load',r,{once:true});im.addEventListener('error',r,{once:true}); })); } })); return ims.length ? Promise.race([Promise.all(ims), new Promise((r) => setTimeout(r, ms))]) : Promise.resolve(); };
  function Board(g) {
    let pen = null;
    const stroke = (pts, p, o = {}) => { if (p <= 0 || !pts.length) return; const n = Math.max(2, Math.ceil(pts.length * p)); g.strokeStyle = col(o.c); g.lineWidth = o.width || 4.5; g.lineCap = g.lineJoin = 'round'; g.beginPath(); g.moveTo(...pts[0]); for (let i = 1; i < n; i++) g.lineTo(...pts[i]); g.stroke(); if (p < 1) pen = pts[n - 1]; };
    // text with ^ _ and \f{a|b}: parsed into runs, widths measured once, letters uncovered in order
    const parse = (str) => { str = window.ictlNorm ? window.ictlNorm(String(str)) : String(str); const out = []; let i = 0, cur = ''; const flush = () => { if (cur) { out.push({ t: cur, k: 'n' }); cur = ''; } };
      while (i < str.length) { const ch = str[i];
        if (ch === '\\' && str[i + 1] === 'f' && str[i + 2] === '{') { const e = str.indexOf('}', i), body = str.slice(i + 3, e).split('|'); flush(); out.push({ k: 'f', n: body[0], d: body[1] || '' }); i = e + 1; }
        else if ((ch === '^' || ch === '_') && i > 0 && /[A-Za-z0-9)\]}]/.test(str[i - 1]) && /[\dA-Za-z{−-]/.test(str[i + 1] || '') && str[i + 1] !== '_') { flush(); let body; if (str[i + 1] === '{') { const e = str.indexOf('}', i); body = str.slice(i + 2, e); i = e + 1; } else { body = str[i + 1] || ''; i += 2; } out.push({ t: body, k: ch === '^' ? 'sup' : 'sub' }); }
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
      case 'arc': { const pts = []; for (let i = 0; i <= 30; i++) { const a = op.a0 + (op.a1 - op.a0) * (i / 30); pts.push([op.x + Math.cos(a) * (op.rx || op.r), op.y + Math.sin(a) * (op.ry || op.r)]); } return stroke(pts, p, op); }
      case 'nl': return numline(op, p);
      case 'ax': return axes(op, p);
      case 'mat': return matrix(op, p);
      case 'bar': return bars(op, p);
      case 'im': { const im = picture(op.src); if (!im || !im.complete || !im.naturalWidth) return null; const r = Math.min(op.w / im.naturalWidth, op.h / im.naturalHeight), w = im.naturalWidth * r, h = im.naturalHeight * r; g.save(); g.globalAlpha = clamp(p * 1.6); g.drawImage(im, op.x + (op.w - w) / 2, op.y + (op.h - h) / 2 + (1 - clamp(p)) * 14, w, h); g.restore(); return null; }
      default: return null; } };
    return { run, get pen() { return pen; }, resetPen() { pen = null; } };
  }
  // Notes and revision figures use the exact same authored drawing operations.
  window.ictlBoardFigure = (ops) => {
    const raw=document.createElement('canvas');raw.width=1440;raw.height=620;
    const g=raw.getContext('2d'),drawing=Board(g);ops.forEach(op=>drawing.run(op,1));
    const pixels=g.getImageData(0,0,raw.width,raw.height).data;let left=raw.width,top=raw.height,right=0,bottom=0;
    for(let y=0;y<raw.height;y++)for(let x=0;x<raw.width;x++)if(pixels[(y*raw.width+x)*4+3]){left=Math.min(left,x);right=Math.max(right,x);top=Math.min(top,y);bottom=Math.max(bottom,y)}
    if(right<left)return '';
    const out=document.createElement('canvas');out.width=right-left+33;out.height=bottom-top+33;const c=out.getContext('2d');c.fillStyle='#12332d';c.fillRect(0,0,out.width,out.height);c.drawImage(raw,left,top,right-left+1,bottom-top+1,16,16,right-left+1,bottom-top+1);return out.toDataURL('image/png');
  };
  // A revision/notes frame must wait for the photographs it embeds.
  window.ictlBoardFigureReady=async ops=>{
    if(document.fonts?.load)await document.fonts.load('bold 30px Kalam').catch(()=>{});
    const refs=[...new Set(ops.filter(op=>op.o==='im').map(op=>op.src))];
    await Promise.all(refs.map(async ref=>{await new Promise((resolve,reject)=>{
      const im=picture(ref);if(!im){reject(new Error('Unresolved diagram picture: '+ref));return;}
      if(im.complete){im.naturalWidth?resolve():reject(new Error('Diagram picture failed: '+ref));return;}
      const timer=setTimeout(()=>{cleanup();reject(new Error('Diagram picture timed out: '+ref));},15000);
      const cleanup=()=>{clearTimeout(timer);im.removeEventListener('load',loaded);im.removeEventListener('error',failed);};
      const loaded=()=>{cleanup();resolve();},failed=()=>{cleanup();reject(new Error('Diagram picture failed: '+ref));};
      im.addEventListener('load',loaded,{once:true});im.addEventListener('error',failed,{once:true});
    });const im=picture(ref);if(im.decode)await im.decode();}));
    return window.ictlBoardFigure(ops);
  };
  // A cold canvas font is slow the first time each size is used, which made the first board stutter on older computers.
  // Warm every size the boards use once, in small chunks, as soon as the page has loaded.
  (function () {
    const sizes = [18, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 52, 54, 56, 58, 60, 62, 64, 66, 70, 80, 84, 96, 100], c2 = document.createElement('canvas').getContext('2d'); let i = 0;
    const step = () => { for (let n = 0; n < 3 && i < sizes.length; n++, i++) { c2.font = `bold ${sizes[i]}px ${FONT}`; c2.measureText('0123456789 abcdefghijklmnopqrstuvwxyz ABCDEFGHIJKLMNOPQRSTUVWXYZ −×÷°'); c2.fillText('Aa 123 −', 0, 20); } if (i < sizes.length) setTimeout(step, 40); };
    (document.fonts && document.fonts.load ? document.fonts.load('bold 30px Kalam') : Promise.resolve()).catch(() => {}).then(() => setTimeout(step, 300));
  })();
  const WT = { w: (o) => Math.max(1, String(o.t || '').length / 9), nl: (o) => 4 + (o.hops || []).length * 1.3, ax: (o) => 3 + ((o.pts || []).length + (o.ls || []).length) * 0.9, mat: (o) => 2 + o.rows.length * o.rows[0].length * 0.3, bar: (o) => 3 + o.vals.length * 0.4, pg: () => 1.4, ci: () => 1.2, im: () => 0.9 };
  const weight = (op) => op.wt || (WT[op.o] ? WT[op.o](op) : 1);

  // the explanation is written on the board too, in the strip at the bottom: words come from the caption text, <b> words in yellow
  const TX = 56, TY0 = 530, TLH = 33, TS = 28, TW = 1168, CAPTION_ROWS = 3;
  const captionText=s=>String(s||'').replace(/\^3√/g,'∛').replace(/\\f\{([^|}]*)\|([^}]*)\}/g,'($1/$2)');
  const layoutSay = (g, say, rows=CAPTION_ROWS, width=TW) => { const toks = []; let bold = false; captionText(say).replace(/<(\/?)(b|i)>|([^<]+)|</gi, (m, close, tag, text) => { if (tag) bold = !close; else (text??m).split(/(\s+)/).forEach((w) => { if (w) toks.push({ w, bold }); }); return ''; });
    g.font = `bold ${TS}px ${FONT}`;
    const pieces=t=>{if(g.measureText(t.w).width<=width)return[t];const glyphs=typeof Intl.Segmenter==='function'?[...new Intl.Segmenter(undefined,{granularity:'grapheme'}).segment(t.w)].map(s=>s.segment):Array.from(t.w),out=[];let word='';for(const glyph of glyphs){if(word&&g.measureText(word+glyph).width>width){out.push({...t,w:word});word='';}word+=glyph;}if(word)out.push({...t,w:word});return out;};
    const prepared=toks.flatMap(pieces).map((t,index)=>({...t,index,wd:g.measureText(t.w).width})),display=prepared.map(t=>t.w).join(''),ends=new Set(),sentenceCuts=[],clauseCuts=[];
    if(typeof Intl.Segmenter==='function')for(const s of new Intl.Segmenter(undefined,{granularity:'sentence'}).segment(display))ends.add(s.index+s.segment.length);
    let offset=0;prepared.forEach((t,i)=>{offset+=t.w.length;if(ends.has(offset)||(!ends.size&&/[.!?。！？]$/.test(t.w)))sentenceCuts.push(i+1);if(/;$/.test(t.w))clauseCuts.push(i+1);});
    const pages=[];
    for(let start=0;start<prepared.length;){
      const lines=[[]];let x=0,end=start;
      while(end<prepared.length){const t=prepared[end],space=/^\s+$/.test(t.w);if(!space&&x+t.wd>width&&x>0){if(lines.length>=rows)break;lines.push([]);x=0;}lines.at(-1).push({...t,x});if(!space||x>0)x+=t.wd;end++;}
      const cut=sentenceCuts.filter(i=>i>start&&i<=end).at(-1)||clauseCuts.filter(i=>i>start&&i<=end).at(-1)||end;
      const kept=lines.map(line=>line.filter(t=>t.index<cut)).filter(line=>line.length);pages.push({start,end:cut,lines:kept,n:kept.flat().reduce((n,t)=>n+(/^\s+$/.test(t.w)?0:t.w.length),0)});start=cut;
    }
    if(!pages.length)pages.push({start:0,end:0,lines:[[]],n:0});
    return {pages,rows,width,lines:pages.flatMap(page=>page.lines),n:pages.reduce((n,page)=>n+page.n,0)}; };
  const drawSay = (g, lay, p, page=0) => { const partPage=lay.pages[page],lines=partPage.lines;let left = Math.ceil(partPage.n*p);g.textBaseline = 'alphabetic'; g.textAlign = 'left'; g.font = `bold ${TS}px ${FONT}`; lines.forEach((ln, i) => { ln.forEach((t) => { if (left <= 0 || /^\s+$/.test(t.w)) return; const part = t.w.slice(0, left); g.fillStyle = t.bold ? C.yellow : '#dfe8e4'; g.fillText(part, TX + t.x, TY0 + i * TLH); left -= t.w.length; }); }); };
  window.ictlBoardCaptions={layout:layoutSay,rows:CAPTION_ROWS,width:TW,lastBaseline:TY0+(CAPTION_ROWS-1)*TLH};

  // Writing sound: a soft, clean "tick" (a short rounded pop, no noise) at a steady pace while the pen is moving, and silence when it stops.
  // It follows the app's sound button (sfx.muted); no audio files are used.
  const Chalk = (() => { let ac = null, out = null, last = null, lastTick = 0, n = 0;
    const init = () => { if (ac) return true; try { ac = new (window.AudioContext || window.webkitAudioContext)(); out = ac.createGain(); out.gain.value = 0.9; out.connect(ac.destination); return true; } catch (_) { ac = null; return false; } };
    const tick = (amp) => { const t0 = ac.currentTime, f = 1250 + Math.random() * 450, o1 = ac.createOscillator(), o2 = ac.createOscillator(), g = ac.createGain();
      o1.type = 'sine'; o1.frequency.setValueAtTime(f * 1.5, t0); o1.frequency.exponentialRampToValueAtTime(f, t0 + 0.02); o2.type = 'triangle'; o2.frequency.value = f * 2; const g2 = ac.createGain(); g2.gain.value = 0.25;
      g.gain.setValueAtTime(0.0001, t0); g.gain.linearRampToValueAtTime(amp, t0 + 0.003); g.gain.exponentialRampToValueAtTime(0.0001, t0 + 0.055); o1.connect(g); o2.connect(g2); g2.connect(g); g.connect(out); o1.start(t0); o2.start(t0); o1.stop(t0 + 0.07); o2.stop(t0 + 0.07); };
    return { pen(pt) { if (!pt) { last = null; return; } if (!init()) return; if (ac.state === 'suspended') ac.resume(); const prev = last; last = pt; if (!prev) return; if (Math.hypot(pt[0] - prev[0], pt[1] - prev[1]) < 0.8) return;   // the pen has not moved
      const now = ac.currentTime; if (now - lastTick < 0.075) return; lastTick = now; n++; tick(0.05 + (n % 3 === 0 ? 0.015 : 0)); },
      get on() { return last ? 1 : 0; } }; })();
  // playback speed: 1x is deliberately slow (about half the original pace); the learner can go from half of that up to twice
  const SPEEDS = [0.5, 0.75, 1, 1.25, 1.5, 2], BASE = 0.55;
  kinds.board = (p, v, api) => {
    let SCALE=Math.min(2,Math.max(1,window.devicePixelRatio||1));
    const sc = el('div', 'scene bd2'); v.append(sc); const cv = document.createElement('canvas'); cv.width = W * SCALE; cv.height = H * SCALE; sc.append(cv); const g = cv.getContext('2d'), B = Board(g), beats = p.beats, N = beats.length;
    let viewportW=W,viewportH=H,offsetX=0,offsetY=0,captionOffset=0;
    const off = document.createElement('canvas'); off.width = cv.width; off.height = cv.height; const og = off.getContext('2d'), OB = Board(og); let cacheK = -1, lay = null, layK = -1,captionPage=0,captionDescentK=-1,captionDescent=10;   // finished beats are drawn once into an offscreen board
    const ctl = el('div', 'vbar2 bd-ctrl', '<button class="vb-play" title="Pause / play (space)">⏸</button><button class="vb-re" title="Watch again from the start">↻</button><button class="vb-b5" title="Back 5 seconds">−5</button><button class="vb-f5" title="Forward 5 seconds">+5</button><button class="vb-sl" title="Slower">-</button><span class="vb-sp"></span><button class="vb-fa" title="Faster">+</button><div class="vb-track"><i></i></div><span class="vb-note"></span>'); sc.append(ctl);
    let playing = true, k = 0, t = 0, finished = false, lastDraw = 0, last = performance.now(), dead = false, dirty = true, si = Math.max(0, Math.min(SPEEDS.length - 1, store.get('boardSpeed', 2)));
    const dur = beats.map((b) => b.dur || Math.max(2.8, words(b.say) / 2.4 + 1.1, b.ops.reduce((a, o) => a + weight(o), 0) * 0.5)), fast = () => !!window.ictlFast, D = (i) => (fast() ? 0.05 : dur[i]);
    const guided=/\/grade[789]\//.test(window.ictl?.ctx?.subject?.base||'')&&!fast();
    const availableCaptionRows=()=>{const canvas=cv.getBoundingClientRect(),bar=ctl.getBoundingClientRect();if(!canvas.height||bar.top<=canvas.top)return CAPTION_ROWS;if(captionDescentK!==k){g.font=`bold ${TS}px ${FONT}`;const descent=g.measureText(captionText(guided?(beats[k].full||beats[k].say):beats[k].say)).actualBoundingBoxDescent;captionDescent=Number.isFinite(descent)?Math.max(0,descent):10;captionDescentK=k;}const limit=(bar.top-canvas.top)*viewportH/canvas.height-captionOffset-2;return Math.max(1,Math.min(CAPTION_ROWS,Math.floor((limit-TY0-captionDescent)/TLH)+1));};
    const ensureCaption=()=>{const rows=availableCaptionRows();if(layK!==k||lay?.rows!==rows||lay?.width!==viewportW-2*TX){const offset=layK===k?lay.pages[captionPage]?.start||0:0;lay=layoutSay(g,guided?(beats[k].full||beats[k].say):beats[k].say,rows,viewportW-2*TX);layK=k;captionPage=Math.max(0,lay.pages.findIndex(p=>p.start<=offset&&p.end>offset));}};
    const captionPages=()=>{ensureCaption();return lay.pages.length;};
    const nEl = ctl.querySelector('.vb-note'), pBtn = ctl.querySelector('.vb-play'), track = ctl.querySelector('.vb-track i'), spEl = ctl.querySelector('.vb-sp');
    nEl.style.whiteSpace='nowrap';
    if(guided){ctl.querySelector('.vb-b5').textContent='←';ctl.querySelector('.vb-b5').title='Previous step';ctl.querySelector('.vb-f5').textContent='→';ctl.querySelector('.vb-f5').title='Next step';sc.classList.add('bd-guided')}
    const showSpeed = () => { spEl.textContent = SPEEDS[si] + 'x'; ctl.querySelector('.vb-sl').disabled = si === 0; ctl.querySelector('.vb-fa').disabled = si === SPEEDS.length - 1; }; showSpeed();
    const paintBg = c2 => { const grad=c2.createLinearGradient(0,0,0,viewportH);grad.addColorStop(0,'#16302b');grad.addColorStop(1,'#0f211e');c2.fillStyle=grad;c2.fillRect(0,0,viewportW,viewportH);const line=498+captionOffset;c2.fillStyle='rgba(0,0,0,.22)';c2.fillRect(0,line,viewportW,viewportH-line);c2.strokeStyle='rgba(255,255,255,.18)';c2.lineWidth=2;c2.setLineDash([10,8]);c2.beginPath();c2.moveTo(40,line);c2.lineTo(viewportW-40,line);c2.stroke();c2.setLineDash([]); };
    // Fill the viewport, with one uniform coordinate scale for authored diagrams.
    const resizeBoard=()=>{const width=sc.clientWidth,height=sc.clientHeight;if(!width||!height)return;const unit=Math.min(width/W,height/H),nextW=Math.round(width/unit),nextH=Math.round(height/unit);const density=Math.min(2,Math.max(1,window.devicePixelRatio||1));if(nextW===viewportW&&nextH===viewportH&&SCALE===density&&cv.width===Math.round(nextW*density))return;SCALE=density;viewportW=nextW;viewportH=nextH;offsetX=(viewportW-W)/2;offsetY=(viewportH-H)/2;captionOffset=viewportH-H;cv.width=Math.round(viewportW*SCALE);cv.height=Math.round(viewportH*SCALE);off.width=Math.round(W*SCALE);off.height=Math.round(H*SCALE);cacheK=-1;captionDescentK=-1;dirty=true;};
    const imageReady=()=>{cacheK=-1;dirty=true;};imageListeners.add(imageReady);
    const boardResize=new ResizeObserver(resizeBoard);boardResize.observe(sc);addEventListener('resize',resizeBoard);resizeBoard();
    const runBeat = (b2, board, q, skipTmp) => { const ops = (b2.ops || []).filter((o) => !(skipTmp && o.tmp)), ws = ops.map(weight), tot = ws.reduce((a, c) => a + c, 0); let acc = 0; ops.forEach((op, j) => { const pj = clamp((q * tot - acc) / ws[j]); acc += ws[j]; if (pj > 0) board.run(op, pj); }); };
    const fromOf = (kk) => { let f = 0; for (let i = 0; i <= kk; i++) if (beats[i].clear) f = i; return f; };
    const rebuild = () => { og.setTransform(SCALE, 0, 0, SCALE, 0, 0); og.clearRect(0,0,W,H); for (let i = fromOf(k); i < k; i++) runBeat(beats[i], OB, 1, true); cacheK = k; };
    const draw = () => { g.setTransform(SCALE, 0, 0, SCALE, 0, 0); paintBg(g);g.setTransform(SCALE,0,0,SCALE,offsetX*SCALE,offsetY*SCALE);if (cacheK !== k) rebuild(); g.drawImage(off, 0, 0, W, H); B.resetPen();
      const q = clamp(t / Math.max(0.01, D(k) * 0.88)); runBeat(beats[k], B, q);
      ensureCaption();g.setTransform(SCALE,0,0,SCALE,0,captionOffset*SCALE);drawSay(g, lay, clamp(t / Math.max(0.01, D(k) * 0.85)),captionPage);cv.setAttribute('aria-label',lay.pages[captionPage].lines.flat().map(t=>t.w).join(''));
      if (B.pen && playing && !finished) { g.setTransform(SCALE,0,0,SCALE,offsetX*SCALE,offsetY*SCALE);g.fillStyle = 'rgba(255,255,255,.9)'; g.beginPath(); g.arc(B.pen[0] + 3, B.pen[1] + 3, 5, 0, 7); g.fill(); g.fillStyle = 'rgba(255,230,102,.35)'; g.beginPath(); g.arc(B.pen[0] + 3, B.pen[1] + 3, 11, 0, 7); g.fill(); }
      nEl.textContent = `${k + 1} / ${N}`+(guided&&captionPages()>1?` · Text ${captionPage+1} of ${captionPages()}`:''); const percent=Math.round(clamp(nowT()/total)*1000)/10;track.style.width=percent+'%';trackEl.setAttribute('aria-valuenow',percent); };
    const done = () => { if (finished) return; finished = true;setPlay(false); api.record(true); api.unlock(); sfx.play('cheer'); strip(sc, 'Click on Next to continue, or the replay button to watch again.', true); };
    const tick = (now) => { if (dead || !sc.isConnected) { boardResize.disconnect();imageListeners.delete(imageReady);removeEventListener('resize',resizeBoard);Chalk.pen(null); return; } const dt = Math.min(0.1, (now - last) / 1000); last = now;
      try {
        if (playing && !finished) { t += dt * (fast() ? 1 : BASE * SPEEDS[si]); dirty = true; if (t >= D(k)) { if(guided){t=D(k);setPlay(false);if(k===N-1&&captionPage===captionPages()-1)done()}else if (k < N - 1) { k++; t = 0; } else { t = D(k); done(); } } }
        if (dirty && (now - lastDraw >= 30 || !playing)) { const gap = (now - lastDraw) / 1000; draw(); dirty = false; lastDraw = now; Chalk.pen(playing && !finished && !fast() && !sfx.muted ? B.pen : null); }   // a soft tick only while the pen is moving
      } catch (e) { console.error('board', e); }   // one bad frame must never stop the lesson
      requestAnimationFrame(tick); };   // about 30 pictures a second is plenty for chalk and keeps older computers smooth
    // the timeline: drag the bar or click it to jump anywhere, and the two arrow buttons move 5 seconds (of what the learner sees at the current speed)
    const cum = []; dur.reduce((a, d, i) => { cum[i] = a; return a + d; }, 0); const total = dur.reduce((a, d) => a + d, 0), trackEl = ctl.querySelector('.vb-track');
    const seekTime = (T) => { T = clamp(T / total) * total; let i = N - 1; while (i > 0 && cum[i] > T) i--; k = i; t = Math.min(D(i), T - cum[i]);captionPage=0; if (!fast() ? T >= total - 0.01 : false) { t = D(k);if(!guided||captionPages()===1)done();else finished=false; } else if (finished) { finished = false; strip(sc, 'Watch the board.'); } dirty = true; draw(); };
    const nowT = () => cum[k] + Math.min(t, dur[k]), jump = (sec) => { seekTime(nowT() + sec * BASE * SPEEDS[si]); };
    ctl.querySelector('.vb-b5').onclick = () => { sfx.play('click'); if(guided)back();else{jump(-5);if(!finished)resume();} }; ctl.querySelector('.vb-f5').onclick = () => { sfx.play('click'); if(guided)advance();else{jump(5);if(!finished)resume();} };
    let drag = null; const at = (e) => { const r = trackEl.getBoundingClientRect(); return clamp((e.clientX - r.left) / Math.max(1, r.width)) * total; };
    trackEl.addEventListener('pointerdown', (e) => { e.preventDefault();if(e.button!==0&&e.pointerType==='mouse')return;trackEl.setPointerCapture(e.pointerId);drag={was:playing};setPlay(false);Chalk.pen(null);seekTime(at(e)); });
    trackEl.addEventListener('pointermove', (e) => { if (drag) seekTime(at(e)); });
    const endDrag = e => { if(!drag)return;const was=drag.was;drag=null;if(e.type==='pointercancel'||e.type==='lostpointercapture')setPlay(was&&!finished);else if(!finished)resume();else setPlay(false); };
    trackEl.addEventListener('pointerup', endDrag); trackEl.addEventListener('pointercancel', endDrag);trackEl.addEventListener('lostpointercapture',endDrag);
    const setPlay = on => { playing=!!on;pBtn.textContent=playing?'⏸':'▶';pBtn.title=playing?'Pause':'Play';pBtn.setAttribute('aria-label',pBtn.title);pBtn.setAttribute('aria-pressed',String(playing));last=performance.now();dirty=true; };
    const resume = () => { if(finished){k=0;t=0;captionPage=0;finished=false;strip(sc,'Watch the board.');}else if(t>=D(k)-.01)t=0;setPlay(true); };
    pBtn.onclick=()=>{sfx.play('click');if(playing)setPlay(false);else resume();};
    trackEl.tabIndex=0;trackEl.setAttribute('role','slider');trackEl.setAttribute('aria-label','Lesson playback position');trackEl.setAttribute('aria-valuemin','0');trackEl.setAttribute('aria-valuemax','100');
    trackEl.addEventListener('keydown',e=>{const key=e.key;if(!['ArrowLeft','ArrowRight','Home','End'].includes(key))return;e.preventDefault();seekTime(key==='Home'?0:key==='End'?total:nowT()+(key==='ArrowRight'?5:-5));if(!finished)resume();else setPlay(false);});
    setPlay(true);
    ctl.querySelector('.vb-re').onclick = () => { sfx.play('click'); k = 0; t = 0;captionPage=0; finished = false; setPlay(true); strip(sc, 'Watch the board.'); dirty = true; };
    const setSpeed = (d) => { si = Math.max(0, Math.min(SPEEDS.length - 1, si + d)); store.set('boardSpeed', si); showSpeed(); sfx.play('click'); };
    ctl.querySelector('.vb-sl').onclick = () => setSpeed(-1); ctl.querySelector('.vb-fa').onclick = () => setSpeed(1);
    const keyf = (e) => { if (!sc.isConnected) return removeEventListener('keydown', keyf); if (e.code === 'Space' && e.target === document.body) { e.preventDefault(); if(playing)setPlay(false);else resume(); } }; addEventListener('keydown', keyf);
    strip(sc, guided?'Use Next to build the explanation one step at a time.':'Watch the board. Next skips ahead; the arrow replays; + and - change the speed.');
    (document.fonts && document.fonts.load ? document.fonts.load('bold 30px Kalam') : Promise.resolve()).catch(() => {}).then(() => preload(beats)).then(() => { layK=-1;captionDescentK=-1;last = performance.now(); requestAnimationFrame(tick); });
    window.__board = { get chalk() { return Chalk.on; }, get dur() { return dur; }, get playing() { return playing; }, get t() { return t; }, get fin() { return finished; }, seek(i, f) { k = i; t = D(i) * f; captionPage=0;finished=false;setPlay(false); dirty = true; draw(); }, speed: (i) => { si = i; showSpeed(); }, steps: N, get k() { return k; }, get done() { return finished; }, run() { const lp = () => { if (finished || dead) return; if(guided&&t>=D(k))advance();if (!playing) setPlay(true); setTimeout(lp, 50); }; lp(); } };
    Object.defineProperties(window.__board,{captionPage:{get:()=>captionPage},captionPages:{get:captionPages},captionBounds:{get(){ensureCaption();const lines=lay.pages[captionPage].lines;g.font=`bold ${TS}px ${FONT}`;return {start:lay.pages[captionPage].start,end:lay.pages[captionPage].end,lastBaseline:TY0+captionOffset+(lines.length-1)*TLH,descent:g.measureText(lines.flat().map(t=>t.w).join('')).actualBoundingBoxDescent||0};}}});
    const advance = () => { if (finished && k >= N - 1 && t >= D(k)) return false; if (t < D(k) - 0.01) { t = D(k);if(guided)setPlay(false);dirty = true; return true; } if(guided&&captionPage<captionPages()-1){captionPage++;dirty=true;draw();return true;} if (k < N - 1) { k++; t = 0;if(guided)setPlay(true);dirty = true; return true; } done(); return false; };
    const back = () => {if(guided){ensureCaption();if(captionPage>0)captionPage--;else if(k>0){k--;captionPage=0;}finished=false;t=0;setPlay(true);draw();return true;}if(t>.4){t=0;finished=false;setPlay(true);return true;}if(k>0){k--;t=0;captionPage=0;finished=false;setPlay(true);return true;}return false;};
    return { gate: !guided, advance, back, destroy() { dead = true;boardResize.disconnect();imageListeners.delete(imageReady);removeEventListener('resize',resizeBoard); Chalk.pen(null); } };
  };
  // the small status helper used by the other kit pages
  const strip = (sc, t, ready) => { let b = sc.querySelector('.fsn-bar'); if (!b) { b = el('div', 'fsn-bar'); sc.append(b); } b.innerHTML = `<span>${t}</span>`; b.classList.toggle('ready', !!ready); };
})();
