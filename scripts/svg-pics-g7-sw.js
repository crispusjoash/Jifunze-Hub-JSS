// Flat vector pictures for the Grade 7 Kiswahili language skills: art/web/cut/x_<key>.png.  Usage: node scripts/svg-pics-g7-sw.js
const path = require('path');
const sharp = require(process.env.SHARP || 'E:/JifunzeHub/tools/svgr/node_modules/sharp');
const OUT = path.join(__dirname, '..', 'art', 'web', 'cut');
const K = '#2d3748', W = '#ffffff', BL = '#2b6cb0', LB = '#90cdf4', GR = '#38a169', LG = '#9ae6b4', OR = '#ed8936', YE = '#ecc94b', RD = '#e53e3e', PU = '#805ad5', BR = '#8b5a2b', TN = '#e8b88a', GY = '#a0aec0', DG = '#4a5568';
const svg = (b) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">${b}</svg>`;
const r = (x, y, w, h, f, rx = 0, s = K) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${f}" stroke="${s}" stroke-width="3"/>`;
const c = (x, y, rad, f, s = K) => `<circle cx="${x}" cy="${y}" r="${rad}" fill="${f}" stroke="${s}" stroke-width="3"/>`;
const e = (x, y, rx, ry, f, s = K, rot = 0) => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${f}" stroke="${s}" stroke-width="3" transform="rotate(${rot} ${x} ${y})"/>`;
const p = (d, f = 'none', s = K, sw = 3) => `<path d="${d}" fill="${f}" stroke="${s}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round"/>`;
const pg = (pts, f, s = K) => `<polygon points="${pts}" fill="${f}" stroke="${s}" stroke-width="3" stroke-linejoin="round"/>`;
const t = (x, y, str, sz = 24, f = K) => `<text x="${x}" y="${y}" font-size="${sz}" font-weight="bold" text-anchor="middle" fill="${f}" font-family="Arial">${str}</text>`;
const ln = (x1, y1, x2, y2, s = K, w = 3) => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${s}" stroke-width="${w}" stroke-linecap="round"/>`;
const rad = (cx, cy, a, d) => [cx + d * Math.cos(a * Math.PI / 180), cy + d * Math.sin(a * Math.PI / 180)];
const face = (x, y, col = TN, hair = K) => `${c(x, y, 16, col)}${p(`M${x - 16},${y - 4} Q${x},${y - 28} ${x + 16},${y - 4} Q${x},${y - 12} ${x - 16},${y - 4} Z`, hair, hair)}${c(x - 6, y + 1, 2, K, K)}${c(x + 6, y + 1, 2, K, K)}${p(`M${x - 5},${y + 8} Q${x},${y + 12} ${x + 5},${y + 8}`, 'none', K, 2)}`;
const body = (x, y, col) => p(`M${x - 22},${y + 52} L${x - 22},${y + 16} Q${x},${y + 6} ${x + 22},${y + 16} L${x + 22},${y + 52} Z`, col);
const person = (x, y, col, skin = TN) => face(x, y, skin) + body(x, y + 16, col);
const lines = (x, y, w, n, gap = 14, col = GY) => Array.from({ length: n }).map((_, i) => ln(x, y + i * gap, x + w - (i % 3 === 2 ? 20 : 0), y + i * gap, col, 4)).join('');
const sparkle = (x, y) => pg(`${x},${y - 10} ${x + 3},${y - 3} ${x + 10},${y} ${x + 3},${y + 3} ${x},${y + 10} ${x - 3},${y + 3} ${x - 10},${y} ${x - 3},${y - 3}`, YE, OR);
const P = {
  kusikiliza: svg(`${person(70, 70, PU)}${e(96, 72, 6, 11, TN)}${[0, 1, 2].map((i) => p(`M${116 + i * 20},${50 - i * 4} Q${132 + i * 20},72 ${116 + i * 20},${94 + i * 4}`, 'none', BL, 5)).join('')}`),
  kuzungumza: svg(`${r(14, 30, 92, 54, W, 12, BL)}${pg('40,84 36,104 60,84', W, BL)}${lines(28, 48, 62, 2, 18)}${r(94, 106, 92, 54, '#fefcbf', 12, OR)}${pg('150,160 158,182 130,160', '#fefcbf', OR)}${lines(108, 124, 62, 2, 18)}`),
  kusoma: svg(`${p('M100,70 Q60,50 20,64 V152 Q60,138 100,158 Z', W)}${p('M100,70 Q140,50 180,64 V152 Q140,138 100,158 Z', '#f7fafc')}${[84, 100, 116].map((y) => p(`M32,${y} Q60,${y - 8} 90,${y + 6}`, 'none', GY, 3) + p(`M168,${y} Q140,${y - 8} 110,${y + 6}`, 'none', GY, 3)).join('')}${e(76, 34, 18, 11, W)}${c(76, 34, 6, BL, K)}${e(124, 34, 18, 11, W)}${c(124, 34, 6, BL, K)}`),
  kuandika: svg(`${r(24, 24, 112, 148, W, 4)}${lines(38, 50, 84, 6, 20)}${pg('150,36 176,62 104,140 78,150 88,124', YE, K)}${pg('78,150 88,124 104,140', TN)}`),
  barua: svg(`${r(24, 56, 152, 100, W, 6)}${p('M24,60 L100,118 L176,60', 'none', BL, 4)}${p('M24,152 L80,100 M176,152 L120,100', 'none', GY, 3)}${r(138, 66, 26, 22, '#fed7d7', 2, RD)}${c(151, 77, 5, RD, RD)}`),
  baruapepe: svg(`${r(30, 40, 140, 96, DG, 8)}${r(38, 48, 124, 80, '#e6fffa', 3, GY)}${r(10, 140, 180, 14, GY, 6)}${c(100, 88, 30, W, BL)}${t(100, 100, '@', 38, BL)}`),
  herufi: svg(`${r(16, 30, 56, 56, YE, 8, OR)}${t(44, 74, 'A', 44)}${r(78, 30, 56, 56, LB, 8)}${t(106, 74, 'b', 44)}${r(140, 30, 44, 56, LG, 8, GR)}${t(162, 74, 'c', 40)}${t(30, 160, '.', 60)}${t(64, 150, ',', 50)}${t(100, 150, '?', 50, RD)}${t(134, 150, '-', 50)}${t(170, 150, '()', 44, BL)}`),
  nomino: svg(`${r(14, 20, 84, 74, '#fefcbf', 8, OR)}${r(41, 54, 8, 30, BR, 2)}${c(46, 42, 16, GR)}${r(102, 20, 84, 74, '#e6fffa', 8, GR)}${e(144, 62, 24, 14, OR)}${c(166, 48, 10, OR)}${r(14, 104, 84, 74, '#fed7d7', 8, RD)}${pg('34,164 56,126 80,164', LG, GR)}${r(102, 104, 84, 74, '#e9d8fd', 8, PU)}${person(144, 128, BL).replace(/<path[^>]*\/>$/, '')}`),
  vitenzi: svg(`${c(70, 36, 16, TN)}${p('M70,54 L66,100 L40,130 M66,100 L94,124 L90,162 M68,66 L40,82 M72,66 L98,54', 'none', K, 8)}${p('M120,150 H184 M168,138 L184,150 L168,162', 'none', RD, 6)}${p('M20,176 H110', 'none', GY, 4)}`),
  wakati: svg(`${ln(20, 110, 176, 110, K, 6)}${pg('176,100 194,110 176,120', K)}${[[44, 'JANA', GY], [100, 'SASA', GR], [156, 'KESHO', BL]].map(([x, w, col]) => c(x, 110, 14, col) + t(x, 154, w, 16)).join('')}${c(100, 56, 14, YE, OR)}${p('M30,66 Q44,48 58,66', 'none', GY, 4)}${p('M146,62 Q156,44 168,60', 'none', BL, 4)}`),
  nyimbo: svg(`${e(60, 140, 22, 15, K, K, -20)}${r(78, 56, 4, 84, K, 0)}${e(130, 124, 22, 15, K, K, -20)}${r(148, 40, 4, 84, K, 0)}${p('M80,56 L150,40 V56 L80,72 Z', K, K)}${t(30, 70, '♪', 34, BL)}${t(176, 80, '♫', 30, PU)}${t(100, 24, '♪', 28, GR)}`),
  bembelezi: svg(`${p('M20,150 Q100,200 180,150 L170,124 H30 Z', BR)}${p('M30,124 Q100,100 170,124 Q100,140 30,124 Z', '#fbd38d', OR)}${c(100, 104, 18, TN)}${p('M82,102 Q100,80 118,102', K, K)}${c(94, 106, 2, K)}${c(106, 106, 2, K)}${t(150, 70, '♪', 34, PU)}${t(48, 66, '♫', 30, PU)}${ln(30, 44, 170, 44, BR, 5)}${ln(100, 44, 100, 80, GY, 3)}`),
  novela: svg(`${r(48, 24, 104, 152, PU, 8, '#44337a')}${r(48, 24, 14, 152, '#44337a', 0)}${r(70, 44, 72, 40, '#e9d8fd', 4)}${t(106, 70, 'NOVELA', 14)}${pg('80,150 106,110 132,150', YE, OR)}${c(106, 128, 5, W)}`),
  simulizi: svg(`${p('M80,162 Q100,100 120,162 Z', OR, RD)}${p('M92,162 Q100,130 108,162 Z', YE, YE)}${ln(66, 164, 134, 164, BR, 6)}${person(36, 70, GR)}${person(164, 70, BL, '#c68642')}${person(100, 20, RD, '#8d5524').replace(/<path[^>]*\/>$/, '')}`),
  wahusika: svg(`${person(46, 66, RD)}${person(100, 50, BL, '#c68642')}${person(154, 66, GR, '#8d5524')}${[46, 100, 154].map((x) => ln(x - 18, 150, x + 18, 150, GY, 4)).join('')}${t(100, 184, 'A  B  C', 18, PU)}`),
  ploti: svg(`${p('M16,150 L70,100 L100,52 L130,100 L184,150', 'none', K, 5)}${pg('100,38 108,58 92,58', YE, OR)}${ln(14, 150, 186, 150, GY, 2)}${c(16, 150, 6, GR)}${c(184, 150, 6, RD)}${t(34, 176, 'Mwanzo', 14)}${t(100, 176, 'Kilele', 14)}${t(168, 176, 'Mwisho', 14)}`),
  dhamira: svg(`${p('M100,20 Q50,24 50,84 Q50,110 76,124 V146 H124 V124 Q150,110 150,84 Q150,24 100,20 Z', '#fefcbf', OR)}${r(76, 150, 48, 10, GY, 3)}${r(82, 164, 36, 10, GY, 3)}${p('M100,120 V74 M84,84 Q100,64 116,84', 'none', OR, 5)}${[0, 1, 2, 3, 4].map((i) => { const a = rad(100, 80, -150 + i * 30, 70), b = rad(100, 80, -150 + i * 30, 84); return ln(a[0], a[1], b[0], b[1], OR, 4); }).join('')}`),
  ufupisho: svg(`${r(14, 24, 74, 150, W, 4)}${lines(24, 46, 54, 8, 16)}${p('M96,100 H128 M118,88 L130,100 L118,112', 'none', RD, 6)}${r(136, 70, 52, 60, '#fefcbf', 4)}${lines(144, 90, 36, 3, 14)}`),
  maelekezo: svg(`${r(30, 20, 140, 160, W, 8)}${[0, 1, 2].map((i) => c(56, 56 + i * 44, 14, [GR, YE, BL][i]) + t(56, 62 + i * 44, String(i + 1), 18, W) + ln(82, 56 + i * 44, 152, 56 + i * 44, GY, 5)).join('')}${p('M56,72 V84 M56,116 V128', 'none', DG, 3)}`),
  msamiati: svg(`${r(40, 24, 120, 152, BL, 8, '#2a4365')}${r(50, 34, 104, 132, W, 4)}${t(102, 66, 'A - Z', 22, BL)}${lines(62, 84, 80, 4, 18)}${c(138, 142, 22, 'none', RD)}${ln(152, 158, 178, 186, RD, 8)}`),
  maamkuzi: svg(`${person(46, 56, BL)}${person(154, 56, RD, '#8d5524')}${p('M62,112 Q100,124 138,112', 'none', TN, 12)}${c(100, 118, 12, TN)}${t(100, 28, 'Hujambo!', 18, GR)}${p('M76,36 Q100,46 124,36', 'none', GR, 3)}`),
  usemi: svg(`${r(16, 24, 112, 56, W, 12, BL)}${pg('40,80 36,100 62,80', W, BL)}${t(72, 66, '“ ”', 36)}${lines(70, 130, 110, 3, 20)}${person(36, 120, GR).replace(/<path[^>]*\/>$/, '')}`),
  sauti: svg(`${p('M20,84 Q100,40 180,84 Q180,150 100,160 Q20,150 20,84 Z', '#fed7d7', RD)}${p('M40,104 Q100,86 160,104', 'none', K, 4)}${p('M50,114 Q100,152 150,114 Q100,128 50,114 Z', W)}${e(100, 136, 24, 9, '#fc8181', RD)}${t(100, 34, '/dh/  /th/', 20, PU)}`),
  hotuba: svg(`${person(100, 40, PU)}${pg('52,126 148,126 138,184 62,184', BR)}${r(46, 118, 108, 12, '#c58a45', 3)}${r(94, 98, 12, 20, GY, 3)}${c(100, 94, 6, DG)}${p('M30,36 Q18,52 30,68 M170,36 Q182,52 170,68', 'none', BL, 5)}`),
  hoja: svg(`${person(40, 100, BL)}${person(160, 100, GR, '#8d5524')}${r(66, 20, 68, 44, '#fefcbf', 12, OR)}${t(100, 54, '?', 32, OR)}${r(66, 76, 68, 44, W, 12, BL)}${t(100, 108, '!', 32, BL)}`),
  ishara: svg(`${p('M62,176 L50,114 Q48,104 58,104 L70,120 V50 Q70,40 80,40 Q90,40 90,50 V94 V44 Q90,34 100,34 Q110,34 110,44 V94 V52 Q110,42 120,42 Q130,42 130,52 V98 V70 Q130,60 140,62 Q148,64 148,74 V124 Q148,160 124,176 Z', TN)}${p('M24,64 Q14,84 24,104 M176,64 Q186,84 176,104', 'none', BL, 5)}`),
  kanushaji: svg(`${r(20, 76, 160, 48, W, 10)}${t(100, 110, 'ha-ta-som-i', 24)}${c(100, 100, 74, 'none', RD).replace('stroke-width="3"', 'stroke-width="9"')}${p('M48,48 L152,152', 'none', RD, 9)}`),
  ukubwa: svg(`${c(66, 112, 56, LG, GR)}${c(158, 154, 20, LG, GR)}${t(66, 30, 'KUBWA', 20)}${t(158, 120, 'kidogo', 16)}${p('M66,36 V50', 'none', DG, 3)}`),
  vinyume: svg(`${r(14, 24, 80, 70, YE, 8, OR)}${t(54, 66, 'Mchana', 16)}${r(106, 24, 80, 70, DG, 8)}${t(146, 66, 'Usiku', 18, W)}${p('M94,60 H106', 'none', K, 3)}${c(54, 140, 24, W, GY)}${c(146, 140, 24, K)}${p('M84,140 H116 M104,130 L116,140 L104,150 M96,130 L84,140 L96,150', 'none', RD, 4)}${t(54, 190, 'jema', 16)}${t(146, 190, 'baya', 16)}`),
  sentensi: svg(`${r(8, 50, 58, 44, LB, 8)}${t(37, 78, 'Mtoto', 15)}${r(71, 50, 58, 44, LG, 8, GR)}${t(100, 78, 'anasoma', 13)}${r(134, 50, 58, 44, '#fefcbf', 8, OR)}${t(163, 78, 'kitabu', 15)}${ln(14, 124, 178, 124, K, 5)}${c(188, 124, 6, K)}${t(100, 170, 'Sentensi', 22, PU)}`),
  kisa: svg(`${r(24, 20, 152, 116, W, 6)}${r(34, 30, 132, 86, '#bee3f8', 2, BL)}${c(62, 52, 12, YE, OR)}${p('M34,116 L74,72 L104,102 L126,82 L166,116 Z', LG, GR)}${r(34, 144, 132, 34, W, 4)}${t(100, 168, 'ANWANI', 20, PU)}`),
  kidijitali: svg(`${r(18, 36, 108, 74, DG, 8)}${r(26, 44, 92, 58, LB, 3, BL)}${r(8, 112, 128, 10, GY, 5)}${r(120, 76, 60, 104, DG, 10)}${r(127, 88, 46, 76, '#e6fffa', 3, GY)}${c(150, 172, 4, GY, GY)}${p('M148,60 Q160,46 172,60 M142,50 Q160,28 178,50', 'none', GR, 4)}`),
  vihusishi: svg(`${r(10, 70, 58, 44, LB, 8)}${t(39, 98, 'chai', 16)}${r(132, 70, 58, 44, '#fefcbf', 8, OR)}${t(161, 98, 'mkate', 16)}${p('M68,92 H132', 'none', RD, 5)}${r(80, 76, 40, 32, W, 6, RD)}${t(100, 98, 'na', 18, RD)}${t(100, 156, 'wa  kwa  la', 20, PU)}${t(100, 40, 'kwa sababu', 18, GR)}`),
  kutabiri: svg(`${c(100, 84, 54, '#e9d8fd', PU)}${t(100, 106, '?', 56, PU)}${p('M52,150 Q100,126 148,150 L158,176 H42 Z', BR)}${sparkle(34, 40)}${sparkle(168, 48)}${sparkle(162, 16)}`),
  vidokezo: svg(`${r(40, 24, 120, 152, '#fefcbf', 6, OR)}${[0, 1, 2, 3].map((i) => c(62, 56 + i * 32, 6, RD, RD) + ln(80, 56 + i * 32, 144, 56 + i * 32, GY, 5)).join('')}${pg('150,16 178,44 122,100 104,106 108,88', BL, K)}`),
  insha: svg(`${r(30, 14, 140, 172, W, 6)}${t(100, 44, 'KICHWA', 18, PU)}${ln(50, 54, 150, 54, PU, 3)}${lines(46, 76, 108, 3, 12)}${lines(46, 124, 108, 4, 12)}`),
  mjadala: svg(`${r(24, 50, 152, 70, '#bee3f8', 12, BL)}${t(100, 96, 'Ndiyo  ⇄  Hapana', 17, BL)}${person(46, 132, RD).replace(/<path[^>]*\/>$/, '')}${person(154, 132, GR, '#8d5524').replace(/<path[^>]*\/>$/, '')}${ln(20, 36, 180, 36, BR, 6)}`),
  mawasiliano: svg(`${c(100, 100, 30, LB, BL)}${[0, 1, 2, 3, 4].map((i) => { const a = i * 72 - 90, q = rad(100, 100, a, 70), s = rad(100, 100, a, 30); return ln(s[0], s[1], q[0], q[1], GY, 4) + c(q[0], q[1], 14, [RD, YE, GR, PU, OR][i], K); }).join('')}`),
};
(async () => {
  for (const [k, s] of Object.entries(P)) await sharp(Buffer.from(s), { density: 300 }).resize(700, 700, { fit: 'contain', background: { r: 0, g: 0, b: 0, alpha: 0 } }).png().toFile(path.join(OUT, 'x_' + k + '.png'));
  console.log(Object.keys(P).length + ' pictures written');
})();
