// Grade 7 Social Studies pictures (flat vector, same style as svg-pics-g8b.js): art/web/cut/x_<key>.png.  Usage: node scripts/svg-pics-g7-ss.js
const path = require('path');
const sharp = require(process.env.SHARP || 'E:/JifunzeHub/tools/svgr/node_modules/sharp');
const OUT = path.join(__dirname, '..', 'art', 'web', 'cut');
const K = '#2d3748', W = '#ffffff', BL = '#2b6cb0', LB = '#90cdf4', GR = '#38a169', LG = '#9ae6b4', OR = '#ed8936', YE = '#ecc94b', RD = '#e53e3e', PU = '#805ad5', BR = '#8b5a2b', TN = '#e8b88a', DT = '#a0663c', GY = '#a0aec0', DG = '#4a5568', SD = '#f6e0a8';
const svg = (b) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">${b}</svg>`;
const r = (x, y, w, h, f, rx = 0, s = K) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${f}" stroke="${s}" stroke-width="3"/>`;
const c = (x, y, rad, f, s = K) => `<circle cx="${x}" cy="${y}" r="${rad}" fill="${f}" stroke="${s}" stroke-width="3"/>`;
const e = (x, y, rx, ry, f, s = K, rot = 0) => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${f}" stroke="${s}" stroke-width="3" transform="rotate(${rot} ${x} ${y})"/>`;
const p = (d, f = 'none', s = K, sw = 3) => `<path d="${d}" fill="${f}" stroke="${s}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round"/>`;
const pg = (pts, f, s = K) => `<polygon points="${pts}" fill="${f}" stroke="${s}" stroke-width="3" stroke-linejoin="round"/>`;
const t = (x, y, str, sz = 24, f = K) => `<text x="${x}" y="${y}" font-size="${sz}" font-weight="bold" text-anchor="middle" fill="${f}" font-family="Arial">${str}</text>`;
const ln = (x1, y1, x2, y2, s = K, w = 3) => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${s}" stroke-width="${w}" stroke-linecap="round"/>`;
// a simple person: shirt, head, hair; s = scale
const per = (x, y, shirt = BL, skin = DT, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})">${p('M-16,44 L-16,6 Q0,-6 16,6 L16,44 Z', shirt)}${c(0, -10, 13, skin)}${p('M-13,-14 Q0,-30 13,-14', DG, DG, 4)}</g>`;
const AFR = 'M64,28 L104,24 L134,34 L158,40 L170,56 L186,66 L190,92 L176,106 L166,134 L150,158 L128,182 L108,184 L98,162 L90,136 L74,126 L52,120 L38,102 L28,82 L38,62 L52,44 Z';
const africa = (f = SD) => p(AFR, f, K);
const dot = (x, y, f = RD) => c(x, y, 7, f);
const star = (x, y, s, f = YE) => `<g transform="translate(${x} ${y}) scale(${s})">${pg('0,-12 3.5,-4 12,-3.5 5.5,2.5 7.5,11 0,6.5 -7.5,11 -5.5,2.5 -12,-3.5 -3.5,-4', f, OR)}</g>`;
const heart = (x, y, s, f = RD) => `<g transform="translate(${x} ${y}) scale(${s})">${p('M0,14 C-24,-2 -14,-22 0,-10 C14,-22 24,-2 0,14 Z', f, K)}</g>`;
const arrow = (x1, y1, x2, y2, col = K, w = 4) => { const a = Math.atan2(y2 - y1, x2 - x1), h = 9; return ln(x1, y1, x2, y2, col, w) + p(`M${x2 - h * Math.cos(a - 0.5)},${y2 - h * Math.sin(a - 0.5)} L${x2},${y2} L${x2 - h * Math.cos(a + 0.5)},${y2 - h * Math.sin(a + 0.5)}`, 'none', col, w); };
const face = (x, y, m, skin = TN, rad = 20) => `${c(x, y, rad, skin)}${c(x - 7, y - 4, 2, K)}${c(x + 7, y - 4, 2, K)}${m === 'happy' ? p(`M${x - 9},${y + 5} Q${x},${y + 16} ${x + 9},${y + 5}`, 'none', K, 3) : m === 'sad' ? p(`M${x - 9},${y + 11} Q${x},${y + 3} ${x + 9},${y + 11}`, 'none', K, 3) : m === 'angry' ? ln(x - 9, y + 9, x + 9, y + 9) + ln(x - 12, y - 11, x - 3, y - 7) + ln(x + 12, y - 11, x + 3, y - 7) : c(x, y + 9, 5, K, K)}`;
const sea = (y) => r(0, y, 200, 200 - y, '#63b3ed', 0, 'none');
const WORLD = `${p('M10,30 Q30,20 60,40 L70,70 L54,96 L44,80 L18,64 Z', SD)}${p('M80,40 L120,30 L140,50 L130,80 L100,76 Z', SD)}${p('M90,86 L130,90 L124,140 L104,150 L92,120 Z', '#f6d58c')}${p('M138,40 L190,42 L186,90 L150,84 Z', SD)}${p('M46,106 L74,114 L66,170 L48,160 Z', SD)}`;
const P = {
  // 1-1 Self-exploration
  ss_talents: svg(`${per(100, 112, PU, DT, 1.5)}${star(40, 40, 1.6)}${star(160, 46, 1.4, LG)}${t(36, 130, '♪', 30, BL)}${t(168, 130, '+', 30, GR)}${t(100, 24, '★ ★ ★', 20, OR)}`),
  ss_valuetree: svg(`${r(90, 110, 20, 70, BR, 3)}${c(100, 78, 54, LG, GR)}${[[78, 60], [112, 56], [100, 92], [72, 90], [128, 90]].map(([x, y]) => heart(x, y, 0.7)).join('')}${r(40, 178, 120, 10, GR, 3)}`),
  ss_emotions: svg(`${face(54, 54, 'happy', '#f6d776')}${face(146, 54, 'sad', '#9fd0f5')}${face(54, 142, 'angry', '#f59a8f')}${face(146, 142, 'scared', '#c9b4f0')}`),
  // 1-2 Entrepreneurial opportunities
  ss_stall: svg(`${pg('20,70 180,70 170,44 30,44', RD)}${pg('20,70 60,70 52,92 24,92', W)}${pg('60,70 100,70 100,92 52,92', RD)}${pg('100,70 140,70 148,92 100,92', W)}${pg('140,70 180,70 176,92 148,92', RD)}${r(30, 92, 4, 84, BR)}${r(166, 92, 4, 84, BR)}${r(26, 130, 148, 14, BR, 3)}${c(60, 120, 10, RD)}${c(84, 120, 10, OR)}${c(108, 120, 10, YE)}${c(132, 122, 10, LG, GR)}${per(100, 160, GR, DT, 0.6)}`),
  ss_bizplan: svg(`${r(40, 24, 120, 154, W, 8)}${t(100, 54, 'PLAN', 22, BL)}${[78, 102, 126, 150].map((y, i) => `${r(56, y - 10, 14, 14, i < 3 ? LG : W, 3, GR)}${ln(78, y - 3, 140, y - 3, GY, 5)}`).join('')}${c(158, 160, 22, YE, OR)}${t(158, 168, '$', 24, OR)}`),
  ss_startup: svg(`${r(70, 150, 60, 30, BR, 4)}${p('M100,150 V100', 'none', GR, 6)}${p('M100,120 Q70,116 66,92 Q96,92 100,120', LG, GR)}${p('M100,108 Q130,104 136,80 Q104,80 100,108', LG, GR)}${[[40, 60], [160, 60], [30, 120], [170, 130]].map(([x, y]) => c(x, y, 14, YE, OR) + t(x, y + 6, '$', 16, OR)).join('')}`),
  // 2-1 Human origin
  ss_mugumo: svg(`${p('M90,180 L86,110 Q80,90 60,84 M110,180 L114,110 Q120,90 142,84 M100,110 V70', 'none', BR, 10)}${c(60, 62, 34, LG, GR)}${c(100, 44, 38, LG, GR)}${c(142, 62, 34, LG, GR)}${per(44, 150, BL, DT, 0.8)}${per(158, 150, RD, DT, 0.8)}${p('M20,190 H180', 'none', BR, 6)}`),
  ss_creator: svg(`${c(100, 100, 42, BL, K)}${p('M62,90 Q80,70 104,84 Q120,96 110,112 Q90,100 70,120 Z', LG, GR)}${p('M120,76 Q140,90 132,112 Q120,100 112,96 Z', LG, GR)}${p('M20,40 Q50,10 90,48 L90,66 Q60,40 26,64 Z', W, GY)}${p('M180,40 Q150,10 110,48 L110,66 Q140,40 174,64 Z', W, GY)}${per(100, 160, PU, DT, 0.5)}`),
  ss_commonthemes: svg(`${c(76, 100, 56, 'rgba(66,153,225,0.45)', BL)}${c(124, 100, 56, 'rgba(236,201,75,0.5)', OR)}${t(46, 90, 'Traditional', 12)}${t(46, 106, 'stories', 12)}${t(154, 90, 'Religious', 12)}${t(154, 106, 'stories', 12)}${t(100, 96, 'Same', 12)}${t(100, 110, 'ideas', 12)}`),
  // 2-2 Early civilisation
  ss_nilepyramids: svg(`${sea(150)}${p('M0,160 Q40,148 80,160 T160,160 T220,156', 'none', BL, 5)}${pg('30,150 90,60 150,150', SD)}${pg('90,60 150,150 110,150', '#e6c476')}${pg('120,150 160,92 200,150', SD)}${pg('160,92 200,150 176,150', '#e6c476')}${c(170, 30, 16, YE, OR)}`),
  ss_greatzim: svg(`${r(10, 160, 180, 24, GY, 3)}${p('M14,160 Q14,70 60,64 Q106,58 110,160', '#cbd5e0', K)}${[80, 100, 120, 140].map((y) => ln(16, y, 108, y, DG, 2)).join('')}${pg('140,160 150,60 176,60 186,160', GY)}${[80, 100, 120, 140].map((y) => ln(143, y, 183, y, DG, 2)).join('')}`),
  ss_kongo: svg(`${c(100, 100, 60, LG, GR)}${per(100, 94, RD, DT, 1.1)}${p('M72,64 L86,38 L100,56 L114,38 L128,64 Z', YE, OR)}${c(48, 44, 10, OR, BR)}${c(152, 44, 10, OR, BR)}`),
  ss_kingdommap: svg(`${africa()}${dot(160, 58, RD)}${t(138, 52, 'Egypt', 11)}${dot(76, 128, BL)}${dot(150, 138, PU)}${t(70, 148, 'Kongo', 11)}${t(150, 158, 'Zimbabwe', 10)}`),
  ss_civgift: svg(`${r(30, 120, 140, 60, SD, 3)}${pg('30,120 100,80 170,120', '#e6c476')}${c(70, 54, 16, YE, OR)}${t(70, 60, '1', 18, OR)}${r(104, 36, 44, 36, W, 4)}${ln(112, 48, 140, 48, GY, 4)}${ln(112, 58, 140, 58, GY, 4)}${heart(100, 150, 1.1)}`),
  // 2-3 Slavery and servitude
  ss_chains: svg(`${[40, 70, 100, 130, 160].map((x, i) => e(x, 100, 22, 12, 'none', i % 2 ? GY : DG, 0).replace('stroke-width="3"', 'stroke-width="7"')).join('')}${per(100, 40, GR, DT, 0.7)}${r(60, 150, 80, 12, BR, 3)}`),
  ss_slaveroutes: svg(`${sea(120)}${p('M0,150 Q30,140 60,150 T120,150 T200,148', 'none', BL, 4)}${p('M0,100 L30,60 L90,50 L100,96 L80,130 L0,130 Z', SD)}${arrow(90, 130, 150, 100, RD, 5)}${arrow(110, 150, 180, 90, RD, 5)}${p('M140,100 L150,80 L170,76 L190,92 L186,110 L160,114 Z', GY)}${pg('120,164 160,164 152,178 128,178', BR)}${ln(140, 164, 140, 142, K, 3)}${pg('140,142 140,164 158,164', W)}`),
  ss_dignity: svg(`${per(50, 112, RD, DT, 1.1)}${per(100, 112, GR, TN, 1.1)}${per(150, 112, BL, '#7b4a2a', 1.1)}${p('M30,60 H170', 'none', PU, 5)}${heart(100, 36, 1.3)}${p('M40,184 H160', 'none', GY, 5)}`),
  // 2-4 Medium of trade
  ss_barter: svg(`${per(36, 110, BL, DT, 1.1)}${per(164, 110, GR, TN, 1.1)}${e(80, 170, 16, 10, YE, OR)}${e(100, 176, 16, 10, YE, OR)}${e(120, 170, 16, 10, YE, OR)}${arrow(70, 70, 130, 70, BL, 5)}${arrow(130, 90, 70, 90, GR, 5)}`),
  ss_cowrie: svg(`${[[60, 70, -30], [120, 62, 20], [88, 128, 8], [150, 124, -20], [40, 130, 30]].map(([x, y, a]) => `<g transform="rotate(${a} ${x} ${y})">${e(x, y, 28, 18, '#f7ecd2')}${ln(x - 18, y, x + 18, y)}</g>`).join('')}`),
  ss_moneyeffects: svg(`${r(20, 80, 160, 100, LG, 8, GR)}${c(100, 130, 28, W, GR)}${t(100, 140, 'KSh', 20, GR)}${arrow(30, 56, 70, 28, BL, 4)}${arrow(170, 56, 130, 28, GR, 4)}`),
  // 2-5 Diversity
  ss_diverse: svg(`${per(30, 120, RD, '#6b3f22', 0.95)}${per(70, 120, BL, DT, 0.95)}${per(110, 120, GR, TN, 0.95)}${per(150, 120, PU, '#f1c9a5', 0.95)}${p('M20,70 Q100,20 180,70', 'none', YE, 5)}${p('M20,78 Q100,28 180,78', 'none', RD, 5)}`),
  ss_talkcircle: svg(`${[[100, 36, RD], [158, 76, BL], [138, 150, GR], [62, 150, PU], [42, 76, OR]].map(([x, y, col]) => per(x, y, col, DT, 0.75)).join('')}${t(100, 110, '“ ”', 28, BL)}`),
  ss_traits: svg(`${ln(100, 40, 100, 170, DG, 5)}${p('M30,60 H170', 'none', DG, 5)}${p('M30,60 L16,100 H64 Z', LG, GR)}${p('M170,60 L156,100 H184 Z', '#fed7d7', RD)}${t(40, 128, 'Kind', 12, GR)}${t(166, 128, 'Rude', 12, RD)}${r(70, 170, 60, 10, BR, 3)}${heart(40, 86, 0.6)}`),
  // 2-6 Peaceful coexistence
  ss_peaceperson: svg(`${per(100, 120, GR, DT, 1.7)}${p('M70,40 Q100,10 130,40', 'none', LG, 6)}${heart(40, 54, 0.8)}${heart(162, 60, 0.8)}`),
  ss_unity: svg(`${[0, 72, 144, 216, 288].map((a, i) => { const x = 100 + 50 * Math.cos((a - 90) * Math.PI / 180), y = 100 + 50 * Math.sin((a - 90) * Math.PI / 180); return per(x, y - 8, [RD, BL, GR, PU, OR][i], DT, 0.6); }).join('')}${heart(100, 100, 1.2)}`),
  ss_mediation: svg(`${per(36, 110, RD, DT, 1.1)}${per(164, 110, BL, TN, 1.1)}${per(100, 124, GR, DT, 1.1)}${p('M62,68 L84,86 M138,68 L116,86', 'none', DG, 4)}${p('M20,184 H180', 'none', GY, 5)}${t(100, 46, '✔', 28, GR)}`),
  // 3-1 CSL
  ss_csl: svg(`${per(50, 106, GR, DT, 1.1)}${per(100, 106, BL, TN, 1.1)}${per(150, 106, RD, DT, 1.1)}${heart(100, 36, 1.6)}${p('M20,176 H180', 'none', BR, 6)}`),
  ss_cleanup: svg(`${per(60, 100, GR, DT, 1.3)}${ln(104, 60, 112, 170, BR, 7)}${p('M104,168 H140', 'none', BR, 7)}${r(136, 126, 40, 50, BL, 6)}${p('M30,184 H170', 'none', BR, 5)}`),
  ss_cslsteps: svg(`${[0, 1, 2, 3].map((i) => `${c(36 + i * 42, 150 - i * 30, 18, [LB, LG, YE, OR][i])}${t(36 + i * 42, 157 - i * 30, i + 1, 20)}${i < 3 ? arrow(50 + i * 42, 140 - i * 30, 62 + i * 42, 126 - i * 30, K, 3) : ''}`).join('')}${star(176, 36, 1.4)}`),
  // 4-1 Historical information
  ss_oldletter: svg(`${p('M26,40 Q20,20 40,24 H160 Q180,20 174,40 V156 Q180,176 160,172 H40 Q20,176 26,156 Z', '#f5e6c0', BR)}${[64, 84, 104, 124].map((y) => ln(52, y, 148, y - 2, '#a0763c', 4)).join('')}${c(150, 150, 14, RD, '#9b2c2c')}`),
  ss_museum: svg(`${pg('20,70 100,26 180,70', GY)}${r(24, 70, 152, 10, DG, 0)}${[40, 76, 112, 148].map((x) => r(x, 82, 16, 70, '#e2e8f0', 3)).join('')}${r(14, 152, 172, 14, GY, 0)}${r(8, 166, 184, 14, DG, 0)}`),
  ss_oraltradition: svg(`${per(60, 110, RD, '#6b3f22', 1.5)}${p('M104,40 H178 Q188,40 188,52 V76 Q188,88 178,88 H128 L108,104 V88 H104 Q94,88 94,76 V52 Q94,40 104,40', W, BL)}${[124, 140, 156].map((x) => c(x, 64, 4, BL, BL)).join('')}${p('M30,170 q30,10 60,0', 'none', BR, 5)}`),
  // 4-2 Agriculture
  ss_earlyfarmmap: svg(`${africa('#e8e0a8')}${p('M160,62 L156,104', 'none', BL, 6)}${dot(160, 66, GR)}${dot(166, 96, GR)}${dot(76, 96, GR)}${dot(150, 116, GR)}${t(132, 62, 'Nile', 10)}`),
  ss_cropsanimals: svg(`${r(14, 130, 172, 50, '#c69c6d', 6, BR)}${[34, 66, 98, 130].map((x) => `${p(`M${x},130 V84`, 'none', GR, 5)}${e(x, 78, 6, 14, YE, OR)}`).join('')}${e(160, 110, 18, 10, W, K)}${c(176, 104, 8, W, K)}${ln(150, 118, 150, 130)}${ln(168, 118, 168, 130)}`),
  ss_shaduf: svg(`${sea(150)}${p('M0,162 Q50,150 100,162 T200,160', 'none', BL, 5)}${r(60, 84, 10, 76, BR, 2)}${r(130, 84, 10, 76, BR, 2)}${ln(40, 90, 160, 70, BR, 8)}${p('M44,92 L44,118', 'none', K, 3)}${r(30, 118, 28, 22, '#c69c6d', 4, BR)}${c(162, 76, 14, GY)}`),
  // 4-3 Maps
  ss_latlong: svg(`${c(100, 100, 74, LB, BL)}${[-50, -24, 0, 24, 50].map((o) => `<ellipse cx="100" cy="100" rx="${Math.abs(o) + 1}" ry="74" fill="none" stroke="${BL}" stroke-width="2"/>`).join('')}${[-40, -20, 20, 40].map((y) => ln(100 - Math.sqrt(74 * 74 - y * y), 100 + y, 100 + Math.sqrt(74 * 74 - y * y), 100 + y, BL, 2)).join('')}${p('M26,100 H174', 'none', RD, 4)}${p('M100,26 V174', 'none', GR, 4)}${t(100, 16, 'N', 14)}`),
  ss_timezones: svg(`${c(100, 100, 70, LB, BL)}${[-60, -20, 20, 60].map((x) => ln(100 + x, 50, 100 + x, 150, BL, 2)).join('')}${r(44, 22, 40, 22, W, 6)}${t(64, 38, '6:00', 13)}${r(116, 22, 40, 22, W, 6)}${t(136, 38, '9:00', 13)}${r(30, 160, 50, 22, W, 6)}${t(55, 176, '12:00', 13)}${r(120, 160, 50, 22, W, 6)}${t(145, 176, '15:00', 13)}`),
  ss_africafeatures: svg(`${africa('#e8e0a8')}${p('M156,64 L152,104', 'none', BL, 5)}${pg('146,78 154,62 162,78', GY)}${pg('130,100 140,84 150,100', GY)}${e(124, 130, 14, 10, LB, BL)}${t(80, 80, 'Sahara', 12, OR)}${ln(30, 120, 180, 120, RD, 2)}${t(100, 112, 'Equator', 10, RD)}`),
  // 4-4 Earth and solar system
  ss_bigbang: svg(`${c(100, 100, 18, YE, OR)}${[[60, 50], [150, 56], [40, 120], [160, 140], [90, 172], [128, 22]].map(([x, y], i) => ln(100, 100, x, y, OR, 3) + c(x, y, 8 + (i % 3) * 3, [LB, LG, PU][i % 3])).join('')}`),
  ss_solarsystem: svg(`${c(24, 100, 22, YE, OR)}${[[62, 5, GY], [80, 7, OR], [100, 9, BL], [120, 6, RD], [142, 12, '#d69e2e'], [168, 9, LB]].map(([x, rr, col], i) => c(x, 100, rr, col)).join('')}${p('M92,97 q6,-6 10,2', LG, GR, 2)}${t(100, 164, 'Sun · Earth · planets', 12, DG)}`),
  ss_earthtilt: svg(`${c(100, 100, 56, BL)}${p('M62,80 Q82,64 100,76 Q112,92 94,108 Q74,98 62,80', LG, GR)}${p('M112,118 Q132,108 142,128 Q130,146 116,136 Z', LG, GR)}${ln(60, 160, 140, 40, DG, 4)}${p('M44,100 Q100,150 156,100', 'none', RD, 3)}`),
  // 4-5 Weather
  ss_weatherel: svg(`${c(58, 56, 22, YE, OR)}${p('M80,100 Q76,76 100,76 Q106,60 128,66 Q150,66 150,90 Q172,92 166,112 H84 Q70,112 80,100', W, GY)}${[100, 120, 140].map((x) => ln(x, 122, x - 6, 144, BL, 4)).join('')}${p('M20,170 Q50,160 80,170 T140,170', 'none', GY, 4)}${r(164, 126, 14, 48, W, 7)}${r(168, 150, 6, 22, RD, 3, RD)}${c(171, 182, 10, RD)}`),
  ss_weatherwear: svg(`${p('M30,80 Q100,0 170,80 Z', RD)}${ln(100, 40, 100, 150, K, 4)}${[50, 80, 120, 150].map((x) => ln(x, 100 + (x % 3) * 8, x - 5, 130 + (x % 3) * 8, BL, 4)).join('')}${per(100, 140, YE, DT, 0.55)}`),
  // 4-6 Fieldwork
  ss_datacollect: svg(`${r(26, 24, 88, 120, W, 6)}${[48, 72, 96, 120].map((y) => `${r(38, y - 10, 12, 12, W, 2)}${ln(58, y - 4, 100, y - 4, GY, 4)}`).join('')}${per(150, 124, GR, DT, 1.2)}${c(150, 60, 20, 'none', GY)}${ln(164, 74, 176, 88, GY, 5)}`),
  ss_datatable: svg(`${r(20, 30, 100, 120, W, 4)}${[60, 90, 120].map((y) => ln(20, y, 120, y, K, 2)).join('')}${ln(70, 30, 70, 150, K, 2)}${[54, 84, 114].map((y) => ln(30, y, 60, y, GY, 4) + ln(80, y, 110, y, GY, 4)).join('')}${r(134, 90, 16, 60, BL, 2)}${r(156, 60, 16, 90, GR, 2)}${r(178, 110, 14, 40, OR, 2)}${ln(130, 150, 196, 150, K, 3)}`),
  ss_fieldchallenge: svg(`${p('M0,150 Q60,110 100,140 T200,120 V200 H0 Z', LG, GR)}${p('M20,184 Q80,150 150,180', 'none', DT, 10)}${c(160, 40, 18, LB, BL)}${r(78, 60, 40, 34, W, 4)}${t(98, 86, '?', 26, RD)}${per(50, 120, BL, DT, 0.9)}`),
  // 5-1 Political development
  ss_scramble: svg(`${africa('#f5d58c')}${[[28, 52, RD], [30, 96, BL], [64, 150, GR], [168, 150, PU], [180, 60, OR], [170, 114, YE]].map(([x, y, col]) => `${ln(x, y, x + (x < 100 ? 20 : -20), y + 4, DG, 3)}${r(x - 10, y - 12, 20, 14, col, 2)}`).join('')}`),
  ss_berlin: svg(`${e(100, 130, 78, 28, '#8b5a2b', K)}${[30, 60, 92, 124, 156].map((x, i) => per(x + 8, 76, [RD, BL, GR, PU, OR][i], TN, 0.6)).join('')}${r(76, 112, 48, 18, SD, 2)}`),
  ss_partition: svg(`${africa('#f2e2b0')}${p('M60,40 V120 M30,80 H120 M120,40 V176 M120,110 H186 M90,140 H150', 'none', RD, 3)}${[[60, 60, BL], [150, 80, GR], [70, 110, PU], [140, 130, OR], [100, 60, YE]].map(([x, y, col]) => c(x, y, 9, col, K)).join('')}`),
  // 5-2 Constitution
  ss_constitution: svg(`${r(44, 24, 112, 150, '#2b6cb0', 8)}${r(56, 24, 12, 150, '#1a4a85', 0, '#1a4a85')}${c(112, 76, 22, W, K)}${star(112, 76, 1.2, YE)}${ln(78, 118, 142, 118, W, 4)}${ln(78, 136, 142, 136, W, 4)}${ln(78, 154, 124, 154, W, 4)}`),
  ss_protectconst: svg(`${p('M100,20 L168,44 V100 Q168,150 100,182 Q32,150 32,100 V44 Z', LB, BL)}${r(70, 66, 60, 74, '#2b6cb0', 5)}${ln(80, 90, 120, 90, W, 4)}${ln(80, 104, 120, 104, W, 4)}${ln(80, 118, 108, 118, W, 4)}`),
  ss_nationalvalues: svg(`${r(14, 60, 172, 24, '#1a202c', 0)}${r(14, 84, 172, 8, W, 0)}${r(14, 92, 172, 28, RD, 0)}${r(14, 120, 172, 8, W, 0)}${r(14, 128, 172, 24, GR, 0)}${e(100, 106, 16, 34, RD, W)}${heart(100, 106, 0.5, W)}${r(8, 40, 8, 150, BR, 2)}`),
  ss_citizenship: svg(`${per(100, 100, GR, DT, 1.6)}${r(60, 156, 80, 28, W, 4)}${t(100, 177, 'ID', 18, BL)}${star(40, 56, 1.2)}${star(164, 56, 1.2)}`),
  // 5-3 Human rights
  ss_rightsdoc: svg(`${r(40, 22, 120, 156, W, 6)}${t(100, 52, 'RIGHTS', 18, BL)}${[76, 98, 120].map((y) => ln(58, y, 142, y, GY, 5)).join('')}${heart(100, 152, 1)}`),
  ss_rightschar: svg(`${[[100, 34, 'Universal'], [40, 100, 'Equal'], [160, 100, 'Inherent'], [100, 168, 'Inalienable']].map(([x, y, s], i) => `${ln(100, 100, x, y, GY, 3)}${r(x - 40, y - 14, 80, 28, [LB, LG, YE, '#fbb6ce'][i], 14)}${t(x, y + 5, s, 12)}`).join('')}${c(100, 100, 18, W)}${heart(100, 98, 0.8)}`),
  ss_equity: svg(`${r(24, 150, 70, 12, BR, 2)}${r(106, 150, 70, 12, BR, 2)}${per(58, 100, RD, DT, 1)}${per(142, 90, BL, DT, 1.2)}${r(100, 164, 0, 0, W)}${t(100, 24, '=', 30)}`),
  // 5-4 Diasporas
  ss_diasporamap: svg(`${WORLD}${arrow(100, 118, 54, 88, RD, 4)}${arrow(108, 108, 160, 70, RD, 4)}${arrow(92, 130, 62, 140, RD, 4)}`),
  ss_diasporadots: svg(`${WORLD}${[[40, 54], [58, 82], [60, 138], [114, 46], [160, 60]].map(([x, y]) => c(x, y, 6, RD)).join('')}${c(106, 110, 7, GR)}`),
  ss_panafrican: svg(`${r(18, 50, 164, 28, RD, 0)}${r(18, 78, 164, 28, '#1a202c', 0)}${r(18, 106, 164, 28, GR, 0)}${ln(18, 50, 18, 176, BR, 6)}${star(100, 92, 1.6, YE)}`),
  // 5-5 Citizenship
  ss_interdep: svg(`${c(100, 100, 36, BL)}${p('M80,92 Q92,80 104,92 Q108,108 92,114 Q80,104 80,92', LG, GR)}${[[36, 40], [164, 40], [36, 150], [164, 150]].map(([x, y], i) => ln(100, 100, x, y, GY, 3) + per(x, y, [RD, GR, PU, OR][i], DT, 0.45)).join('')}`),
  ss_globalisation: svg(`${c(100, 100, 40, BL)}${p('M82,90 Q96,78 106,92 Q108,108 94,112 Q80,102 82,90', LG, GR)}${p('M30,110 A72,72 0 0 1 100,28', 'none', RD, 5)}${p('M170,90 A72,72 0 0 1 100,172', 'none', PU, 5)}${pg('104,16 120,28 102,40', RD)}${pg('96,184 80,172 98,160', PU)}${r(8,100,22,28,W,3)}${r(170,72,22,28,W,3)}`),
  ss_globalcitizen: svg(`${c(100, 70, 44, BL)}${p('M80,60 Q96,46 108,62 Q112,78 94,84 Q78,76 80,60', LG, GR)}${per(56, 150, GR, DT, 0.9)}${per(100, 150, RD, TN, 0.9)}${per(144, 150, PU, '#6b3f22', 0.9)}`),
};
(async () => {
  const bad = Object.entries(P).filter(([, s]) => /undefined|NaN/.test(s)).map(([k]) => k);
  if (bad.length) console.log('WARN bad svg: ' + bad.join(' '));
  for (const [k, s] of Object.entries(P)) await sharp(Buffer.from(s), { density: 300 }).resize(700, 700, { fit: 'contain', background: { r: 0, g: 0, b: 0, alpha: 0 } }).png().toFile(path.join(OUT, 'x_' + k + '.png'));
  console.log(Object.keys(P).length + ' pictures written');
})();
