// Original SVG art library: people, backgrounds, props, owl. No external images.
const PAL = { dark: '#24113D', purple: '#5B2C8F', mid: '#8a5cc0', light: '#cdb6e8', amber: '#E8A42B', cream: '#FFF4DE' };

const PEOPLE = {
  baraka: { skin: '#7a4a2a', hair: '#161616', top: '#5B2C8F', bottom: '#2b2b4a', hairStyle: 'short', glasses: true },
  zuri: { skin: '#9b6035', hair: '#161616', top: '#E8A42B', bottom: '#3b3b66', hairStyle: 'bun' },
  amani: { skin: '#5e3a22', hair: '#2a2a2a', top: '#ffffff', bottom: '#24113D', hairStyle: 'short', tie: true },
  wanjiru: { skin: '#8a5530', hair: '#161616', top: '#cdb6e8', bottom: '#2b2b4a', hairStyle: 'afro' },
  otieno: { skin: '#6b4226', hair: '#161616', top: '#3f8f5a', bottom: '#2b2b4a', hairStyle: 'short' },
};

// pose: stand | wave | point | think | fall | climb
function personDrawn(who, pose = 'stand', h = 200) {
  const o = typeof who === 'string' ? PEOPLE[who] : who; const w = h * 0.5;
  const hair = o.hairStyle === 'afro' ? `<circle cx="50" cy="44" r="29" fill="${o.hair}"/>` : o.hairStyle === 'bun' ? `<circle cx="50" cy="20" r="9" fill="${o.hair}"/>` : '';
  const cap = `<path d="M28 44 Q28 20 50 20 Q72 20 72 44 Q62 32 50 32 Q38 32 28 44Z" fill="${o.hair}"/>`;
  const glasses = o.glasses ? `<g fill="none" stroke="#222" stroke-width="2"><circle cx="41" cy="50" r="7"/><circle cx="59" cy="50" r="7"/><path d="M48 50h4"/></g>` : '';
  const arm = (side, extra) => `<g class="arm ${side}" style="transform-origin:${side === 'r' ? '70px 92px' : '30px 92px'};${extra || ''}"><rect x="${side === 'r' ? 66 : 20}" y="88" width="14" height="52" rx="7" fill="${o.top}"/><circle cx="${side === 'r' ? 73 : 27}" cy="142" r="7.5" fill="${o.skin}"/></g>`;
  const rot = { stand: ['rotate(0)', 'rotate(0)'], wave: ['rotate(0)', 'rotate(-150deg)'], point: ['rotate(0)', 'rotate(-100deg)'], think: ['rotate(0)', 'rotate(-135deg)'], fall: ['rotate(-160deg)', 'rotate(160deg)'], climb: ['rotate(-40deg)', 'rotate(-60deg)'] }[pose] || ['', ''];
  const tilt = pose === 'fall' ? 'transform:rotate(-24deg);transform-origin:50px 200px;' : '';
  return `<svg class="person ${pose}" viewBox="0 0 100 220" width="${w}" height="${h}" style="overflow:visible">
  <g style="${tilt}">
  <ellipse cx="50" cy="216" rx="30" ry="5" fill="rgba(0,0,0,.18)"/>
  <rect x="33" y="140" width="15" height="68" rx="6" fill="${o.bottom}"/><rect x="52" y="140" width="15" height="68" rx="6" fill="${o.bottom}"/>
  <rect x="29" y="204" width="22" height="9" rx="4" fill="#222"/><rect x="49" y="204" width="22" height="9" rx="4" fill="#222"/>
  ${arm('l', 'transform:' + rot[0])}
  <path d="M26 88 Q26 82 40 82 L60 82 Q74 82 74 88 L72 146 L28 146Z" fill="${o.top}"/>
  ${o.tie ? `<path d="M50 84 L45 96 L50 128 L55 96Z" fill="${PAL.purple}"/>` : ''}
  ${arm('r', 'transform:' + rot[1])}
  <rect x="44" y="70" width="12" height="14" fill="${o.skin}"/>
  ${hair}<circle cx="50" cy="48" r="23" fill="${o.skin}"/>${o.hairStyle === 'afro' ? '' : cap}
  <circle class="eye" cx="41" cy="50" r="3" fill="#222"/><circle class="eye" cx="59" cy="50" r="3" fill="#222"/>${glasses}
  <path d="M41 62 Q50 70 59 62" fill="none" stroke="#3a1a10" stroke-width="2.5" stroke-linecap="round"/>
  </g></svg>`;
}

function owlDrawn(h = 150) {
  return `<svg class="owl" viewBox="0 0 120 130" height="${h}"><ellipse cx="60" cy="80" rx="42" ry="46" fill="${PAL.amber}"/><ellipse cx="60" cy="90" rx="26" ry="30" fill="${PAL.cream}"/>
  <circle cx="42" cy="58" r="15" fill="#fff" stroke="${PAL.dark}" stroke-width="3"/><circle cx="78" cy="58" r="15" fill="#fff" stroke="${PAL.dark}" stroke-width="3"/>
  <circle class="pupil" cx="44" cy="60" r="6" fill="${PAL.dark}"/><circle class="pupil" cx="76" cy="60" r="6" fill="${PAL.dark}"/><path d="M54 70 L66 70 L60 82Z" fill="${PAL.dark}"/>
  <path d="M22 40 L36 30 L38 46Z M98 40 L84 30 L82 46Z" fill="${PAL.dark}"/><path d="M16 80 Q4 96 20 112 Q26 96 22 82Z M104 80 Q116 96 100 112 Q94 96 98 82Z" fill="${PAL.purple}"/></svg>`;
}

// ---- props (all in 640x400 scene coordinates)
const ladder = (x, y, h, angle = 0, w = 46, rungs = 7) => {
  let r = ''; for (let i = 1; i <= rungs; i++) r += `<rect x="0" y="${(h / (rungs + 1)) * i - 3}" width="${w}" height="6" fill="#c98b3c"/>`;
  return `<g transform="translate(${x} ${y}) rotate(${angle} ${w / 2} ${h})"><rect x="-4" y="0" width="7" height="${h}" rx="3" fill="#a96d28"/><rect x="${w - 3}" y="0" width="7" height="${h}" rx="3" fill="#a96d28"/>${r}</g>`;
};
const stepLadder = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><path d="M0 120 L25 0 L40 0 L65 120" fill="none" stroke="#a96d28" stroke-width="7" stroke-linejoin="round"/><path d="M14 80 H51 M8 100 H57 M19 55 H46 M24 30 H41" stroke="#c98b3c" stroke-width="6"/><path d="M25 0 L60 110" stroke="#8c5a20" stroke-width="5"/></g>`;
const trestle = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><rect x="0" y="0" width="120" height="10" rx="3" fill="#b9854a"/><path d="M14 10 L0 70 M26 10 L40 70 M94 10 L80 70 M106 10 L120 70" stroke="#8c5a20" stroke-width="6" stroke-linecap="round"/></g>`;
const workbench = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><rect x="0" y="0" width="190" height="14" rx="3" fill="#b9854a"/><rect x="10" y="14" width="10" height="80" fill="#8c5a20"/><rect x="170" y="14" width="10" height="80" fill="#8c5a20"/><rect x="20" y="50" width="150" height="8" fill="#a06b30"/></g>`;
const ramp = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><path d="M0 70 L170 70 L170 10Z" fill="#b8b2a6"/><path d="M0 70 L170 10" stroke="#8e8878" stroke-width="5"/></g>`;
const standStool = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><rect x="0" y="0" width="70" height="10" rx="3" fill="#b9854a"/><path d="M8 10 L0 70 M62 10 L70 70" stroke="#8c5a20" stroke-width="6" stroke-linecap="round"/><rect x="6" y="40" width="58" height="5" fill="#a06b30"/></g>`;
const mobileTower = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><rect x="0" y="0" width="90" height="8" fill="#b9854a"/><path d="M8 8 V120 M82 8 V120 M8 50 H82 M8 90 H82 M8 8 L82 50 M8 50 L82 90" stroke="#6f6f7a" stroke-width="5" fill="none"/><circle cx="12" cy="128" r="9" fill="#333"/><circle cx="78" cy="128" r="9" fill="#333"/></g>`;
const toolbox = (x, y) => `<g transform="translate(${x} ${y})"><rect width="46" height="26" rx="4" fill="${PAL.purple}"/><rect x="14" y="-8" width="18" height="10" rx="3" fill="none" stroke="#333" stroke-width="4"/></g>`;
const hammer = (x, y, r = 0) => `<g transform="translate(${x} ${y}) rotate(${r})"><rect width="44" height="7" rx="3" fill="#a96d28"/><rect x="-6" y="-8" width="14" height="22" rx="3" fill="#777"/></g>`;
const crack = (x, y) => `<path d="M${x} ${y} l6 8 l-5 7 l7 9" stroke="#2a1a0a" stroke-width="2.5" fill="none"/>`;

const BG = {
  workshop: () => `<rect x="-80" width="800" height="400" fill="#efe6d6"/><rect x="-80" y="285" width="800" height="115" fill="#cfa87a"/><path d="M-80 285 H720" stroke="#b58e60" stroke-width="3"/>
    <rect x="40" y="40" width="130" height="110" rx="6" fill="#bfe2f5" stroke="#8c6b44" stroke-width="8"/><path d="M105 40 V150 M40 95 H170" stroke="#8c6b44" stroke-width="5"/>
    <rect x="240" y="55" width="360" height="12" fill="#8c6b44"/><rect x="250" y="25" width="26" height="30" fill="${PAL.purple}"/><rect x="290" y="30" width="22" height="25" fill="${PAL.amber}"/><rect x="330" y="20" width="30" height="35" fill="#6f8f6a"/>
    <rect x="240" y="130" width="360" height="10" fill="#8c6b44"/><circle cx="270" cy="108" r="16" fill="#777"/><rect x="320" y="85" width="12" height="45" fill="#a96d28"/><rect x="360" y="95" width="40" height="35" fill="#9aa"/>`,
  school: () => `<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ed3f0"/><stop offset="1" stop-color="#e8f6ff"/></linearGradient></defs><rect x="-80" width="800" height="400" fill="url(#sk)"/><circle cx="560" cy="60" r="30" fill="#ffd45e"/>
    <rect x="-80" y="320" width="800" height="80" fill="#7cb86a"/><rect x="60" y="120" width="360" height="200" fill="#e9d8c0"/><rect x="40" y="100" width="400" height="30" fill="${PAL.purple}"/>
    ${[0, 1, 2, 3].map((i) => `<rect x="${90 + i * 80}" y="160" width="50" height="60" fill="#bfe2f5" stroke="#8c6b44" stroke-width="5"/>`).join('')}<rect x="215" y="250" width="60" height="70" fill="#8c6b44"/>
    <rect x="500" y="200" width="16" height="120" fill="#7a5230"/><circle cx="508" cy="190" r="55" fill="#4d9a52"/>`,
  site: () => `<defs><linearGradient id="sk2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fc7ea"/><stop offset="1" stop-color="#eaf6ff"/></linearGradient></defs><rect x="-80" width="800" height="400" fill="url(#sk2)"/>
    <rect x="-80" y="330" width="800" height="70" fill="#b49a76"/><rect x="250" y="70" width="330" height="260" fill="#c9785c"/>${Array.from({ length: 9 }, (_, r) => `<path d="M250 ${70 + r * 29} H580" stroke="#a65f45" stroke-width="2"/>`).join('')}
    <rect x="390" y="190" width="50" height="60" fill="#bfe2f5" stroke="#8c6b44" stroke-width="5"/>`,
  hazard: () => `<rect x="-80" width="800" height="400" fill="#efe6d6"/><rect x="-80" y="285" width="800" height="115" fill="#cfa87a"/><path d="M-80 285 H720" stroke="#b58e60" stroke-width="3"/>
    <rect x="30" y="30" width="120" height="100" rx="6" fill="#bfe2f5" stroke="#8c6b44" stroke-width="8"/><path d="M90 30 V130 M30 80 H150" stroke="#8c6b44" stroke-width="5"/>
    <rect x="470" y="40" width="130" height="150" fill="#e0d4c0" stroke="#b8a888" stroke-width="3"/><path d="M470 110 H600" stroke="#b8a888" stroke-width="3"/>
    <ellipse cx="190" cy="360" rx="70" ry="16" fill="#8fc2e0" opacity=".8"/>${ladder(168, 90, 270, 14, 44, 8)}${crack(172, 205)}
    <rect x="228" y="100" width="46" height="9" fill="#b9854a"/>${toolbox(236, 82)}
    ${hammer(360, 345, -12)}<path d="M330 320 q40 -30 90 6 t90 -4" stroke="#222" stroke-width="5" fill="none"/>
    <rect x="460" y="300" width="70" height="55" fill="#c79a5b"/><rect x="480" y="262" width="60" height="45" fill="#d7ac6d"/>`,
};

function hubMonitor(title, sub) {
  return `<svg viewBox="0 0 260 190" width="260"><rect x="30" y="8" width="200" height="130" rx="10" fill="#cfcfd6" stroke="#9a9aa6" stroke-width="3"/><rect x="42" y="20" width="176" height="106" rx="6" fill="${PAL.dark}"/>
  <rect x="104" y="138" width="52" height="20" fill="#bbb"/><rect x="70" y="156" width="120" height="14" rx="6" fill="#ccc"/>
  <foreignObject x="46" y="26" width="168" height="96"><div xmlns="http://www.w3.org/1999/xhtml" style="color:#FFF4DE;font:700 15px/1.2 Segoe UI,sans-serif;text-align:center;height:96px;display:flex;flex-direction:column;align-items:center;justify-content:center">${title}<span style="font:500 11px Segoe UI;color:#E8A42B;margin-top:4px">${sub || ''}</span></div></foreignObject></svg>`;
}

function sceneSVG(bg, extra = '') { return `<svg class="scene-svg" viewBox="0 0 800 400" preserveAspectRatio="xMidYMid slice"><g transform="translate(80 0)">${BG[bg] ? BG[bg]() : ''}${extra}</g></svg>`; }
const su = (x, y) => ({ x: Math.round((x + 80) * 1.2675), y: Math.round(y * 1.2675) }); // scene units -> px in the 1014x507 view
const PROPS = { ladder, stepLadder, trestle, workbench, ramp, standStool, mobileTower, toolbox, hammer };

// ---- logo, icons, question pictures
function logoMark(size = 64) {
  return `<svg class="logo" viewBox="0 0 100 100" width="${size}" height="${size}"><defs><linearGradient id="lg1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6bd4a"/><stop offset="1" stop-color="#d98d12"/></linearGradient></defs>
  <rect x="4" y="4" width="92" height="92" rx="24" fill="url(#lg1)"/><rect x="18" y="20" width="64" height="44" rx="8" fill="#24113D"/><rect x="40" y="66" width="20" height="8" fill="#24113D"/><rect x="30" y="74" width="40" height="7" rx="3" fill="#24113D"/>
  <path d="M42 30 L42 54 L64 42Z" fill="#FFF4DE"/></svg>`;
}
const wordmark = (s = 28) => `<span class="wordmark" style="font-size:${s}px">${logoMark(s * 1.5)}<b>ICT</b> Learning</span>`;
const ICON_VB = { ladder: '-10 -6 66 162', stepLadder: '-6 -6 78 132', trestle: '-6 -6 132 88', workbench: '-6 -6 202 108', ramp: '-6 -4 184 82', standStool: '-6 -6 82 82', mobileTower: '-6 -6 102 146' };
const ICON_DRAW = { ladder: () => ladder(0, 0, 150, 0, 46, 6), stepLadder: () => stepLadder(0, 0, 1), trestle: () => trestle(0, 0, 1), workbench: () => workbench(0, 0, 1), ramp: () => ramp(0, 0, 1), standStool: () => standStool(0, 0, 1), mobileTower: () => mobileTower(0, 0, 1) };
function icon(k, size = 90) { const u = typeof ART !== 'undefined' && (ART.icon(k) || ART.pic(k)); if (u) return `<img src="${u}" style="width:${size}px;height:${size}px;object-fit:contain" alt="" draggable="false">`; return ICON_DRAW[k] ? `<svg viewBox="${ICON_VB[k]}" width="${size}" height="${size}">${ICON_DRAW[k]()}</svg>` : ''; }
function ladderAngle(deg, size = 150) {
  const a = (deg * Math.PI) / 180, L = 118, tx = 126, ty = 22, bx = tx - L * Math.sin(a), by = ty + L * Math.cos(a); let r = '';
  for (let i = 1; i <= 6; i++) { const t = i / 7, x = bx + (tx - bx) * t, y = by + (ty - by) * t; r += `<line x1="${x - 5}" y1="${y}" x2="${x + 5}" y2="${y}" stroke="#c98b3c" stroke-width="4"/>`; }
  return `<svg viewBox="0 0 160 150" width="${size}" height="${size}"><rect width="160" height="150" fill="#e9f3fb"/><rect x="128" y="0" width="32" height="140" fill="#c9785c"/><rect y="138" width="160" height="12" fill="#7cb86a"/>
  <line x1="${bx}" y1="${by}" x2="${tx}" y2="${ty}" stroke="#a96d28" stroke-width="7" stroke-linecap="round"/>${r}<line x1="${bx}" y1="${by + 10}" x2="${bx}" y2="138" stroke="none"/></svg>`;
}

// image-backed versions (generated artwork); characters without art fall back to the drawn versions above
function person(who, pose = 'stand', h = 200) {
  if (typeof who === 'string' && typeof ART !== 'undefined' && ART.has(who)) return `<img class="person art ${ART.hasPose(who, pose) ? 'posed' : pose}" src="${ART.char(who, pose)}" height="${h}" alt="" draggable="false">`;
  return personDrawn(who, pose, h);
}
function owl(h = 150) { return typeof ART !== 'undefined' && ART.has('owl') ? `<img class="owl art" src="${ART.char('owl')}" height="${h}" alt="" draggable="false">` : owlDrawn(h); }
BG.sitesvg = BG.site; // the drawn site scene is kept for the climbing game (ladder drawn into the scene)
