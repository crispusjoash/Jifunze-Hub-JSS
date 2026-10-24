// engine8.js: three more drawn diagrams for explore pages (img.logcut, img.stack, img.layers). Loaded after engine7.js.

// temporary drawn stand-ins; real generated pictures (ART.icon) take priority automatically
ICON_VB.recycleBin = '0 0 120 140'; ICON_VB.compostHeap = '0 0 160 130';
ICON_DRAW.recycleBin = () => '<path d="M22,36 H98 L90,128 H30Z" fill="#1f77d0" stroke="#24113D" stroke-width="4" stroke-linejoin="round"/><rect x="14" y="20" width="92" height="18" rx="5" fill="#2f86e0" stroke="#24113D" stroke-width="4"/><rect x="48" y="10" width="24" height="10" rx="4" fill="#2f86e0" stroke="#24113D" stroke-width="3"/><path d="M60,58 L78,88 H42Z" fill="none" stroke="#7bd36a" stroke-width="6" stroke-linejoin="round"/><circle cx="36" cy="132" r="6" fill="#24113D"/><circle cx="84" cy="132" r="6" fill="#24113D"/>';
ICON_DRAW.compostHeap = () => '<rect x="12" y="76" width="136" height="48" rx="4" fill="#c98b3c" stroke="#24113D" stroke-width="4"/><line x1="12" y1="92" x2="148" y2="92" stroke="#24113D" stroke-width="3"/><line x1="12" y1="108" x2="148" y2="108" stroke="#24113D" stroke-width="3"/><path d="M24,78 Q50,22 80,36 Q112,16 138,78Z" fill="#5a3410" stroke="#24113D" stroke-width="4"/><ellipse cx="62" cy="58" rx="9" ry="5" fill="#e8a42b"/><ellipse cx="96" cy="50" rx="8" ry="5" fill="#7bd36a"/><path d="M118,70 q8,-16 18,-6 q-8,4 -18,6Z" fill="#2e9e5b" stroke="#24113D" stroke-width="2"/>';
(function () {
  const W = 520, H = 400, f = (x, y) => ({ x: x / W, y: y / H }), t = (x, y, s, cls = 'dg-t', extra = '') => `<text class="${cls}" x="${x}" y="${y}" ${extra}>${s}</text>`;

  function logcut() {
    const cx = 190, cy = 200, R = 150; let g = `<rect x="4" y="4" width="512" height="392" rx="12" fill="#fffaf0" stroke="#24113D" stroke-width="3"/>`;
    g += `<circle cx="${cx}" cy="${cy}" r="${R}" fill="#8c5a20" stroke="#24113D" stroke-width="3"/><circle cx="${cx}" cy="${cy}" r="${R - 12}" fill="#f1d9a8" stroke="#24113D" stroke-width="2"/><circle cx="${cx}" cy="${cy}" r="${R - 46}" fill="#c98b3c" stroke="#24113D" stroke-width="2"/>`;
    [28, 52, 76, 100].forEach((r) => { g += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="#7a4a14" stroke-width="1.6" opacity=".8"/>`; }); g += `<circle cx="${cx}" cy="${cy}" r="5" fill="#5a3410"/>`;
    [-90, -45, 0, 45, 90].forEach((dy) => { const dx = Math.sqrt(R * R - dy * dy); g += `<line x1="${cx - dx - 8}" y1="${cy + dy}" x2="${cx + dx + 8}" y2="${cy + dy}" stroke="#d6453d" stroke-width="3" stroke-dasharray="9 6"/>`; });
    g += `<path d="M300,170 L330,170 M300,200 L330,200 M300,230 L330,230" stroke="#24113D" stroke-width="2"/><polygon points="338,200 322,193 322,207" fill="#24113D"/>`;
    [[0, 'p'], [1, 'p'], [2, 'p'], [3, 'p'], [4, 'p']].forEach(([k]) => { g += `<rect x="360" y="${88 + k * 46}" width="140" height="${k === 0 || k === 4 ? 14 : 30}" rx="3" fill="${k === 0 || k === 4 ? '#8c5a20' : '#e1b36b'}" stroke="#24113D" stroke-width="2" transform="translate(0 ${k === 0 ? 0 : k === 4 ? 14 : 0})"/>`; });
    g += t(430, 372, 'sawn planks', 'dg-t c');
    const a = (deg, r) => f(cx + r * Math.cos((deg * Math.PI) / 180), cy + r * Math.sin((deg * Math.PI) / 180));
    return { html: OB.svg(W, H, g, 'big'), at: { bark: a(-135, R - 5), sap: a(-30, R - 28), heart: a(130, R - 70), rings: a(40, 64), pith: f(cx, cy), cuts: f(cx + R + 4, cy + 90), planks: f(430, 175), waste: f(430, 100) } };
  }

  function stack() {
    let g = `<rect x="4" y="4" width="512" height="392" rx="12" fill="#eaf6ff" stroke="#24113D" stroke-width="3"/><rect x="4" y="330" width="512" height="66" rx="12" fill="#b49a76"/><rect x="4" y="330" width="512" height="10" fill="#9c8561"/>`;
    [70, 238, 392].forEach((x) => { g += `<rect x="${x}" y="296" width="44" height="36" fill="#c9785c" stroke="#24113D" stroke-width="2"/><line x1="${x}" y1="308" x2="${x + 44}" y2="308" stroke="#a65f45"/><line x1="${x}" y1="320" x2="${x + 44}" y2="320" stroke="#a65f45"/>`; });
    for (let k = 0; k < 4; k++) { const y = 276 - 28 * k; g += `<rect x="60" y="${y}" width="400" height="20" rx="2" fill="#e1b36b" stroke="#24113D" stroke-width="2"/><rect x="60" y="${y}" width="9" height="20" fill="#d6453d" stroke="#24113D" stroke-width="1.5"/><rect x="451" y="${y}" width="9" height="20" fill="#d6453d" stroke="#24113D" stroke-width="1.5"/>`;
      if (k < 3) [76, 244, 398].forEach((x) => { g += `<rect x="${x}" y="${y - 8}" width="32" height="8" fill="#7a4a14" stroke="#24113D" stroke-width="1.5"/>`; }); }
    g += `<polygon points="40,160 480,148 480,162 40,174" fill="#8a8a96" stroke="#24113D" stroke-width="2.5"/><line x1="80" y1="174" x2="80" y2="188" stroke="#24113D" stroke-width="2.5"/><line x1="440" y1="162" x2="440" y2="178" stroke="#24113D" stroke-width="2.5"/>`;
    [[16, 230], [16, 262]].forEach(([x, y]) => { g += `<path d="M${x},${y} q14,-8 28,0 t28,0" fill="none" stroke="#1f77d0" stroke-width="3"/><polygon points="${x + 62},${y} ${x + 52},${y - 6} ${x + 52},${y + 6}" fill="#1f77d0"/>`; });
    g += t(466, 140, 'cover', 'dg-t') + t(70, 358, 'brick foundations', 'dg-t');
    return { html: OB.svg(W, H, g, 'big'), at: { foundation: f(92, 316), planks: f(270, 266), stickers: f(260, 250), endcoat: f(456, 230), roof: f(260, 156), air: f(46, 244), ground: f(300, 345), gap: f(430, 244) } };
  }

  function layers(img) {
    const items = img.layers, n = items.length, top = 40, hh = 62, cx = W / 2; let g = `<rect x="4" y="4" width="512" height="392" rx="12" fill="#fffaf0" stroke="#24113D" stroke-width="3"/>`; const at = {};
    items.forEach((it, i) => { const wTop = 420 - i * 62, wBot = 420 - (i + 1) * 62, y = top + i * (hh + 4); g += `<polygon points="${cx - wTop / 2},${y} ${cx + wTop / 2},${y} ${cx + wBot / 2},${y + hh} ${cx - wBot / 2},${y + hh}" fill="${it.color}" stroke="#24113D" stroke-width="2.5"/>`; g += t(cx, y + hh / 2 + 6, `${i + 1}. ${it.label}`, 'dg-w c'); at['l' + i] = f(cx + (wTop + wBot) / 4 + 20, y + hh / 2); });
    g += `<text class="dg-t" x="22" y="30">best choice</text><text class="dg-t" x="22" y="388">last choice</text>`;
    return { html: OB.svg(W, H, g, 'big'), at };
  }

  const prev = kinds.explore;
  kinds.explore = (p, v, api) => {
    const I = p.img || {}; const d = I.logcut ? logcut() : I.stack ? stack() : I.layers ? layers(I) : null;
    if (!d) return prev(p, v, api);
    return prev({ ...p, img: { html: d.html }, parts: p.parts.map((pt) => (pt.at ? { ...pt, x: d.at[pt.at].x, y: d.at[pt.at].y } : pt)) }, v, api);
  };
})();
