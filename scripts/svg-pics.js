// Draws flat vector pictures (SVG) and rasterises them to transparent PNGs in art/web/cut/x_<key>.png, the same place the photo cut-outs go.
// Usage: node scripts/svg-pics.js     (needs sharp: E:\JifunzeHub\tools\svgr\node_modules)
const path = require('path'), fs = require('fs');
const sharp = require(process.env.SHARP || 'E:/JifunzeHub/tools/svgr/node_modules/sharp');
const OUT = path.join(__dirname, '..', 'art', 'web', 'cut');
const wrap = (b) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">${b}</svg>`;
const P = {
  handshake: wrap(`<polygon points="8,86 58,66 72,122 22,142" fill="#2b6cb0"/><polygon points="192,86 142,66 128,122 178,142" fill="#d69e2e"/>
    <path d="M58,76 L96,66 Q120,62 142,78 L146,118 Q120,140 96,136 L66,126 Z" fill="#e8b88a" stroke="#7a4b24" stroke-width="3"/>
    <path d="M84,96 L112,90 M88,108 L116,102 M92,120 L118,114" stroke="#7a4b24" stroke-width="3" stroke-linecap="round"/>`),
  gavel: wrap(`<rect x="20" y="168" width="120" height="14" rx="4" fill="#8b5a2b"/><rect x="30" y="156" width="100" height="14" rx="4" fill="#a26b34"/>
    <g transform="rotate(-35 100 70)"><rect x="52" y="38" width="96" height="46" rx="10" fill="#a26b34" stroke="#5b3a18" stroke-width="3"/><rect x="62" y="38" width="10" height="46" fill="#5b3a18"/><rect x="128" y="38" width="10" height="46" fill="#5b3a18"/>
    <rect x="94" y="84" width="12" height="96" rx="5" fill="#c58a45" stroke="#5b3a18" stroke-width="3"/></g>`),
  scales: wrap(`<rect x="94" y="30" width="12" height="140" fill="#b8860b"/><rect x="60" y="166" width="80" height="14" rx="5" fill="#8a6508"/><circle cx="100" cy="28" r="9" fill="#d4a017"/>
    <rect x="30" y="40" width="140" height="8" rx="4" fill="#d4a017"/>
    <path d="M40,48 L18,112 M40,48 L62,112 M160,48 L138,112 M160,48 L182,112" stroke="#8a6508" stroke-width="3" fill="none"/>
    <path d="M14,112 Q40,142 66,112 Z" fill="#d4a017" stroke="#8a6508" stroke-width="3"/><path d="M134,112 Q160,142 186,112 Z" fill="#d4a017" stroke="#8a6508" stroke-width="3"/>`),
  seedling: wrap(`<path d="M30,172 Q100,120 170,172 Z" fill="#7a4b24"/><path d="M100,150 Q98,110 100,70" stroke="#2f855a" stroke-width="8" fill="none" stroke-linecap="round"/>
    <path d="M100,98 Q60,96 46,60 Q86,58 100,98 Z" fill="#48bb78" stroke="#276749" stroke-width="3"/><path d="M100,76 Q140,74 156,36 Q112,34 100,76 Z" fill="#68d391" stroke="#276749" stroke-width="3"/>`),
  cross: wrap(`<rect x="86" y="14" width="28" height="172" rx="4" fill="#9c6b3a" stroke="#5b3a18" stroke-width="3"/><rect x="40" y="58" width="120" height="28" rx="4" fill="#9c6b3a" stroke="#5b3a18" stroke-width="3"/>
    <path d="M94,30 L94,176 M104,24 L104,170 M50,66 L150,66 M50,76 L150,76" stroke="#7a4b24" stroke-width="1.6" fill="none"/>`),
  envelope: wrap(`<rect x="20" y="48" width="160" height="108" rx="8" fill="#fffaf0" stroke="#7a6a50" stroke-width="3"/><path d="M20,56 L100,112 L180,56" stroke="#7a6a50" stroke-width="3" fill="none"/>
    <path d="M20,150 L78,98 M180,150 L122,98" stroke="#b8a888" stroke-width="2" fill="none"/><circle cx="150" cy="130" r="9" fill="#e53e3e"/>`),
  rings: wrap(`<circle cx="76" cy="110" r="46" fill="none" stroke="#d4a017" stroke-width="14"/><circle cx="76" cy="110" r="46" fill="none" stroke="#f6e05e" stroke-width="4"/>
    <circle cx="126" cy="110" r="46" fill="none" stroke="#c99a10" stroke-width="14"/><circle cx="126" cy="110" r="46" fill="none" stroke="#f6e05e" stroke-width="4"/>
    <polygon points="100,28 112,44 100,60 88,44" fill="#bee3f8" stroke="#2b6cb0" stroke-width="3"/>`),
  mosque: wrap(`<rect x="16" y="64" width="22" height="108" fill="#e2d6bd" stroke="#7a6a50" stroke-width="3"/><polygon points="16,64 27,36 38,64" fill="#38a169"/>
    <rect x="162" y="64" width="22" height="108" fill="#e2d6bd" stroke="#7a6a50" stroke-width="3"/><polygon points="162,64 173,36 184,64" fill="#38a169"/>
    <rect x="46" y="110" width="108" height="62" fill="#efe6d0" stroke="#7a6a50" stroke-width="3"/><path d="M58,110 Q100,26 142,110 Z" fill="#38a169" stroke="#276749" stroke-width="3"/>
    <path d="M100,50 L100,34" stroke="#d4a017" stroke-width="4"/><path d="M106,26 A9,9 0 1 1 96,30 A7,7 0 1 0 106,26 Z" fill="#d4a017"/>
    <path d="M88,172 L88,138 Q100,120 112,138 L112,172 Z" fill="#2c5282"/>`),
  openbook: wrap(`<path d="M100,60 Q60,40 14,52 L14,158 Q60,146 100,166 Z" fill="#fffaf0" stroke="#4a5568" stroke-width="3"/><path d="M100,60 Q140,40 186,52 L186,158 Q140,146 100,166 Z" fill="#fff5e0" stroke="#4a5568" stroke-width="3"/>
    <path d="M28,74 Q60,66 88,80 M28,92 Q60,84 88,98 M28,110 Q60,102 88,116 M112,80 Q140,66 172,74 M112,98 Q140,84 172,92 M112,116 Q140,102 172,110" stroke="#a0aec0" stroke-width="3" fill="none"/>
    <path d="M100,60 L100,166" stroke="#4a5568" stroke-width="3"/>`),
  fault: wrap(`<polygon points="10,70 70,70 100,120 130,120 160,70 190,70 190,170 10,170" fill="#c9a66b" stroke="#7a5a30" stroke-width="3"/><path d="M70,70 L100,120 M160,70 L130,120" stroke="#c53030" stroke-width="5"/>
    <path d="M10,100 L66,100 L92,150 L136,150 L164,100 L190,100" stroke="#a37e4a" stroke-width="3" fill="none"/><path d="M10,130 L60,130 L84,170 M190,130 L140,130 L116,170" stroke="#a37e4a" stroke-width="3" fill="none"/>
    <path d="M78,52 L78,100 M122,52 L122,100" stroke="#2b6cb0" stroke-width="3"/><text x="100" y="40" font-size="18" text-anchor="middle" fill="#2d3748" font-family="Arial">rift valley</text>`),
  lightbulb: wrap(`<path d="M100,20 Q50,24 50,76 Q50,104 74,126 L74,146 L126,146 L126,126 Q150,104 150,76 Q150,24 100,20 Z" fill="#faf089" stroke="#b7791f" stroke-width="4"/><rect x="76" y="148" width="48" height="12" rx="4" fill="#a0aec0"/><rect x="82" y="162" width="36" height="10" rx="4" fill="#718096"/>
    <path d="M84,84 L100,110 L116,84" stroke="#b7791f" stroke-width="4" fill="none"/>`),
  megaphone: wrap(`<path d="M30,96 L140,40 L140,160 L30,112 Z" fill="#ed8936" stroke="#9c4221" stroke-width="4"/><rect x="14" y="92" width="28" height="24" rx="6" fill="#4a5568"/><rect x="46" y="116" width="22" height="44" rx="6" fill="#4a5568"/>
    <path d="M156,70 Q176,100 156,130 M168,56 Q196,100 168,144" stroke="#9c4221" stroke-width="5" fill="none" stroke-linecap="round"/>`)
};
(async () => { for (const [k, svg] of Object.entries(P)) { await sharp(Buffer.from(svg), { density: 300 }).resize(700, 700, { fit: 'contain', background: { r: 0, g: 0, b: 0, alpha: 0 } }).png().toFile(path.join(OUT, 'x_' + k + '.png')); console.log('drew', k); } })();
