// Grade 7 Hindu Religious Education pictures: art/web/cut/x_<key>.png, transparent, flat style like svg-pics-g8.js.
// Usage: node scripts/svg-pics-g7-hre.js     (needs sharp: E:\JifunzeHub\tools\svgr\node_modules)
const path = require('path');
const sharp = require(process.env.SHARP || 'E:/JifunzeHub/tools/svgr/node_modules/sharp');
const OUT = path.join(__dirname, '..', 'art', 'web', 'cut');
const K = '#2d3748', W = '#ffffff', BL = '#2b6cb0', LB = '#90cdf4', GR = '#38a169', LG = '#9ae6b4', OR = '#ed8936', YE = '#ecc94b', RD = '#e53e3e', PU = '#805ad5', BR = '#8b5a2b', TN = '#e8b88a', GY = '#a0aec0', DG = '#4a5568', SF = '#f6ad55', CR = '#fff7e0';
const svg = (b) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">${b}</svg>`;
const r = (x, y, w, h, f, rx = 0, s = K) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${f}" stroke="${s}" stroke-width="3"/>`;
const c = (x, y, rad, f, s = K) => `<circle cx="${x}" cy="${y}" r="${rad}" fill="${f}" stroke="${s}" stroke-width="3"/>`;
const e = (x, y, rx, ry, f, s = K) => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${f}" stroke="${s}" stroke-width="3"/>`;
const p = (d, f = 'none', s = K, sw = 3) => `<path d="${d}" fill="${f}" stroke="${s}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round"/>`;
const pg = (pts, f, s = K) => `<polygon points="${pts}" fill="${f}" stroke="${s}" stroke-width="3" stroke-linejoin="round"/>`;
const ln = (x1, y1, x2, y2, s = K, w = 3) => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${s}" stroke-width="${w}" stroke-linecap="round"/>`;
const t = (x, y, str, sz = 24, f = K) => `<text x="${x}" y="${y}" font-size="${sz}" font-weight="bold" text-anchor="middle" fill="${f}" font-family="Arial">${str}</text>`;
const spokes = (cx, cy, r1, r2, n, col, w = 4) => Array.from({ length: n }, (_, i) => { const a = i * 2 * Math.PI / n; return ln(cx + r1 * Math.cos(a), cy + r1 * Math.sin(a), cx + r2 * Math.cos(a), cy + r2 * Math.sin(a), col, w); }).join('');
const seated = (x, y, col, sc = 1) => `<g transform="translate(${x} ${y}) scale(${sc})">${p('M-52,40 Q-60,60 -30,62 H30 Q60,60 52,40 Q30,26 0,34 Q-30,26 -52,40 Z', col)}${p('M-24,36 L-18,-14 Q0,-26 18,-14 L24,36 Z', col)}${p('M-22,0 Q-34,28 -8,38 M22,0 Q34,28 8,38', 'none', TN, 8)}${c(0, -32, 15, TN)}${p('M-15,-38 Q0,-56 15,-38', K, K)}</g>`;
const sitter = (x, y, col, sc) => `<g transform="translate(${x} ${y}) scale(${sc})">${c(0, -30, 14, TN)}${p('M-26,34 L-18,-10 Q0,-22 18,-10 L26,34 Z', col)}</g>`;
const P = {
  // Khanda: Sikh emblem (double-edged sword, circle, two curved swords)
  khanda: svg(`${c(100, 104, 50, 'none', BL).replace('stroke-width="3"', 'stroke-width="9"')}${p('M100,22 L112,56 V150 H88 V56 Z', GY)}${p('M80,176 Q40,150 52,90 M120,176 Q160,150 148,90', 'none', OR, 10)}${c(100, 104, 10, YE, OR)}`),
  // Ahimsa hand: open palm with a wheel, the Jain symbol of non-violence
  jainhand: svg(`${c(100, 100, 86, CR, OR)}${p('M72,162 V96 Q72,86 82,86 Q92,86 92,96 V60 Q92,50 102,50 Q112,50 112,60 V80 Q112,70 122,70 Q132,70 132,80 V100 Q132,90 140,92 Q146,94 146,104 V120 Q146,152 120,164 Q90,172 72,162 Z', TN)}${c(106, 128, 18, W, RD)}${spokes(106, 128, 4, 16, 8, RD, 2)}`),
  // Dharma wheel, Buddhist symbol
  dharmawheel: svg(`${c(100, 100, 66, YE, OR)}${c(100, 100, 50, CR, OR)}${spokes(100, 100, 14, 50, 8, OR, 6)}${c(100, 100, 14, OR)}${spokes(100, 100, 66, 84, 8, OR, 8)}`),
  meditator: svg(`${c(100, 100, 90, CR, CR)}${seated(100, 112, OR, 1.15)}${p('M70,34 Q100,10 130,34', 'none', YE, 5)}${p('M56,56 Q100,-4 144,56', 'none', YE, 3)}`),
  // Three gems for the Triple Gem: Buddha, Dhamma, Sangha
  triplegem: svg(`${pg('100,22 140,72 100,122 60,72', LB, BL)}${pg('50,104 90,154 50,194 10,154', LG, GR)}${pg('150,104 190,154 150,194 110,154', SF, OR)}${ln(60, 72, 140, 72, W, 2)}${ln(10, 154, 90, 154, W, 2)}${ln(110, 154, 190, 154, W, 2)}`),
  // Offerings: flowers, a candle and incense on a tray
  offerings: svg(`${e(100, 160, 86, 22, SF, BR)}${e(100, 152, 76, 16, '#fbd38d', BR)}${[[50, 146], [76, 142], [124, 142], [150, 146]].map(([x, y], i) => c(x, y, 10, i % 2 ? W : '#fc8181')).join('')}${r(94, 84, 12, 60, W, 3)}${p('M100,80 C112,66 110,54 100,42 C90,54 88,66 100,80 Z', YE, OR)}${ln(30, 140, 30, 60, BR, 3)}${p('M28,54 Q20,42 26,30 M34,50 Q42,38 34,26', 'none', GY, 3)}${ln(170, 140, 170, 60, BR, 3)}${p('M168,54 Q160,42 166,30 M174,50 Q182,38 174,26', 'none', GY, 3)}`),
  // Prayer beads (mala)
  mala: svg(`${Array.from({ length: 20 }, (_, i) => { const a = i * 2 * Math.PI / 20; return c(100 + 62 * Math.cos(a), 88 + 62 * Math.sin(a), 11, i % 5 === 0 ? RD : BR); }).join('')}${pg('92,152 108,152 114,162 100,172 86,162', YE, OR)}${ln(96, 172, 92, 196, RD, 4)}${ln(104, 172, 108, 196, RD, 4)}`),
  // Congregation sitting together (Satsang, Sangha, Sangat)
  sangat: svg(`${e(100, 164, 88, 18, '#fbd38d', BR)}${[[40, BL], [70, GR], [100, OR], [130, PU], [160, RD]].map(([x, col], i) => sitter(x, i === 2 ? 138 : 142, col, 0.7)).join('')}${c(100, 44, 18, YE, OR)}${spokes(100, 44, 22, 32, 8, OR, 3)}${p('M30,100 Q100,60 170,100', 'none', YE, 3)}`),
  // Holy book on a stand with a canopy
  granth: svg(`${pg('40,184 160,184 144,124 56,124', BR)}${r(52, 116, 96, 10, '#a26b34', 3)}${p('M100,108 Q60,88 38,102 V58 Q60,44 100,64 Q140,44 162,58 V102 Q140,88 100,108 Z', CR)}${ln(100, 64, 100, 108, K, 3)}${ln(50, 72, 90, 78, GY, 3)}${ln(50, 84, 90, 90, GY, 3)}${ln(110, 78, 150, 72, GY, 3)}${ln(110, 90, 150, 84, GY, 3)}${p('M62,24 H138 L130,40 H70 Z', YE, OR)}`),
  peacedove: svg(`${p('M30,110 Q60,60 110,80 Q130,50 160,62 Q148,70 150,84 Q170,84 178,100 Q156,100 150,112 Q130,150 80,150 Q40,150 30,110 Z', '#edf2f7')}${p('M96,88 Q70,40 40,44 Q60,76 84,98 Z', '#e2e8f0')}${c(150, 70, 3, K)}${pg('160,64 182,68 162,76', OR)}${p('M146,112 Q180,130 176,160 Q150,160 130,140', 'none', GR, 5)}${[[168, 146], [156, 160]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="10" ry="5" fill="${LG}" stroke="${GR}" stroke-width="2.5" transform="rotate(-30 ${x} ${y})"/>`).join('')}`),
  // Trident (trishul) with a lotus: Durga Pooja symbols, no image of the deity
  trishul: svg(`${ln(100, 70, 100, 184, BR, 8)}${p('M56,44 Q56,94 100,94 Q144,94 144,44', 'none', GY, 8)}${pg('100,10 112,50 100,70 88,50', GY)}${pg('56,22 66,52 52,52', GY)}${pg('144,22 148,52 134,52', GY)}${p('M74,150 Q100,126 126,150', 'none', RD, 5)}${p('M100,176 Q84,160 90,146 Q100,156 100,176 Q100,156 110,146 Q116,160 100,176 Z', '#fc8181', RD)}`),
  balancescale: svg(`${ln(100, 40, 100, 170, DG, 6)}${r(60, 170, 80, 12, DG, 4)}${ln(30, 56, 170, 56, DG, 6)}${c(100, 36, 8, YE, OR)}${p('M30,56 L12,112 M30,56 L48,112 M170,56 L152,112 M170,56 L188,112', 'none', K, 3)}${p('M8,112 Q30,140 52,112 Z', LB, BL)}${p('M148,112 Q170,140 192,112 Z', LG, GR)}${c(30, 102, 7, RD, RD)}${c(170, 102, 7, YE, OR)}`),
  // Three paths up one mountain: Bhakti, Jnana, Karma
  yogapaths: svg(`${pg('100,26 160,140 40,140', '#cbd5e0', DG)}${pg('100,26 118,62 82,62', W, W)}${p('M24,188 Q50,150 76,128 Q86,100 98,66', 'none', RD, 6)}${p('M100,188 V70', 'none', BL, 6)}${p('M176,188 Q150,150 126,128 Q114,100 102,66', 'none', GR, 6)}${pg('100,4 112,14 100,24 88,14', YE, OR)}${c(24, 188, 7, RD, RD)}${c(100, 188, 7, BL, BL)}${c(176, 188, 7, GR, GR)}`),
  // Symbols of the four faiths: Om, Khanda, Dharma wheel, Jain hand
  fourfaiths: svg(`${[[54, 54], [146, 54], [54, 146], [146, 146]].map(([x, y]) => c(x, y, 38, CR, OR)).join('')}${t(54, 70, '&#x950;', 44, OR)}${c(146, 54, 22, 'none', BL)}${p('M146,24 L152,40 V76 H140 V40 Z', GY)}${p('M130,80 Q124,60 130,46 M162,80 Q168,60 162,46', 'none', OR, 4)}${c(54, 146, 22, 'none', YE).replace('stroke-width="3"', 'stroke-width="5"')}${spokes(54, 146, 5, 22, 8, YE, 3)}${p('M134,166 V138 Q134,132 140,132 Q146,132 146,138 V128 Q146,122 152,122 Q158,122 158,128 V140 Q158,160 146,168 Q138,170 134,166 Z', TN)}`),
  cradle: svg(`${p('M24,110 H176 Q170,170 100,170 Q30,170 24,110 Z', '#fbd38d', BR)}${p('M24,110 Q40,52 100,52 Q160,52 176,110 Z', LB, BL)}${c(100, 98, 18, TN)}${p('M88,96 Q100,104 112,96', 'none', K, 3)}${p('M30,70 Q100,10 170,70', 'none', YE, 4)}${c(100, 36, 6, RD, RD)}${ln(24, 110, 16, 184, BR, 6)}${ln(176, 110, 184, 184, BR, 6)}`),
  heartcare: svg(`${p('M100,162 C28,114 28,52 70,46 C88,44 100,58 100,72 C100,58 112,44 130,46 C172,52 172,114 100,162 Z', RD)}${p('M20,150 Q50,120 84,138 L108,152 Q120,162 106,168 L82,166 L40,184', TN, K, 3)}${p('M180,150 Q150,120 116,138', TN, K, 3)}`),
};
(async () => {
  for (const [k, s] of Object.entries(P)) {
    await sharp(Buffer.from(s), { density: 300 }).resize(700, 700, { fit: 'contain', background: { r: 0, g: 0, b: 0, alpha: 0 } }).png().toFile(path.join(OUT, 'x_' + k + '.png'));
  }
  console.log(Object.keys(P).length + ' pictures written');
})();
