// Asset loader for generated and sourced artwork (art/web). Anything not listed falls back to the drawn art in art.js.
// Add a character: art/web/characters/<key>.png (+ <key>-<pose>.png) and list it below. Scenes: art/web/scenes/<key>.jpg. Icons: art/web/icons/<file>.
// Sourced (free-licence) pictures live in art/web/sourced and are credited in art/licence-log.json (shown on the Picture credits screen).
const ART = (() => {
  const base = '../art/web/';
  const chars = { baraka: 'characters/baraka.png', zuri: 'characters/zuri.png', amani: 'characters/amani.png', owl: 'characters/owl.png', 'baraka-ppe': 'characters/baraka-ppe.png', 'ladder-safe': 'characters/ladder-safe.png' };
  const poses = { baraka: ['wave', 'point', 'think'], zuri: ['wave', 'point', 'think'], amani: ['wave', 'point', 'think'] };
  const scenes = { workshop: 'scenes/workshop.jpg', school: 'scenes/school.jpg', site: 'scenes/site.jpg', 'hazard-workshop': 'scenes/hazard-workshop.jpg', 'store-room': 'scenes/store-room.jpg', 'talent-show': 'scenes/talent-show.jpg', 'career-fair': 'scenes/career-fair.jpg',
    'waste-compound': 'scenes/waste-compound.jpg', 'timber-yard': 'scenes/timber-yard.jpg', 'recycling-yard': 'scenes/recycling-yard.jpg', 'locality-problems': 'scenes/locality-problems.svg' };
  const icons = { ladder: 'ladder.png', stepLadder: 'step-ladder.png', trestle: 'trestle.png', standStool: 'stand.png', mobileTower: 'mobile-platform.png', workbench: 'workbench.png', ramp: 'ramp.png',
    bleach: 'bleach.png', paraffin: 'paraffin.png', pesticide: 'pesticide.png', battery: 'battery.png', petrol: 'petrol.png', ratPoison: 'rat-poison.png',
    tMusic: 'talent-music.png', tSport: 'talent-sport.png', tArt: 'talent-art.png', tCoding: 'talent-coding.png', tFarming: 'talent-farming.png', tSpeech: 'talent-speech.png',
    cMusician: 'career-musician.png', cAthlete: 'career-athlete.png', cDesigner: 'career-designer.png', cDeveloper: 'career-developer.png', cAgri: 'career-agri.png', cPresenter: 'career-presenter.png',
    plasticBottle: 'plastic-bottle.png', glassBottle: 'glass-bottle.png', tinCan: 'tin-can.png', woodScraps: 'wood-scraps.png', eWaste: 'e-waste.png', rubble: 'rubble.png', foodWaste: 'food-waste.png', paperWaste: 'paper-waste.png',
    log: 'log.png', planks: 'planks.png', woodChair: 'wood-chair.png', compostHeap: 'compost-heap.png', recycleBin: 'recycle-bin.png',
    pliers: 'pliers.svg', gClamp: 'g-clamp.svg', tongs: 'tongs.svg', clip: 'clip.svg', benchVice: 'bench-vice.svg', hammer: 'hammer.svg', screwdriver: 'screwdriver.svg', spanner: 'spanner.svg', punch: 'punch.svg', mallet: 'mallet.svg', toolbox: 'toolbox.svg' };
  const pics = { 'ghs-flame': 'sourced/GHS-pictogram-flamme.svg', 'ghs-acid': 'sourced/GHS-pictogram-acid.svg', 'ghs-skull': 'sourced/GHS-pictogram-skull.svg', 'ghs-exclam': 'sourced/GHS-pictogram-exclam.svg',
    'ghs-env': 'sourced/GHS-pictogram-pollu.svg', 'ghs-health': 'sourced/GHS-pictogram-silhouette.svg', 'ghs-oxid': 'sourced/GHS-pictogram-rondflam.svg', 'ghs-explosive': 'sourced/GHS-pictogram-explos.svg', 'ghs-gas': 'sourced/GHS-pictogram-bottle.svg',
    'ppe-eyes': 'sourced/ISO_7010_M004.svg', 'ppe-gloves': 'sourced/ISO_7010_M009.svg', 'ppe-shoes': 'sourced/ISO_7010_M008.svg', 'ppe-clothing': 'sourced/ISO_7010_M010.svg', 'ppe-mask': 'sourced/ISO_7010_M016.svg', 'lamp': 'photos/kerosene-lamp.png',
    'photo-kipchoge': 'photos/kipchoge.png', 'photo-tabichi': 'photos/tabichi.png', 'photo-farmer': 'photos/farmer-biogas.png', 'extinguisher-water': 'photos/extinguisher-water.png', 'extinguisher-co2': 'photos/extinguisher-co2.png',
    't-hammer': 'photos/t-hammer.png', 't-screwdriver': 'photos/t-screwdriver.png', 't-roof': 'photos/t-roof.png', 't-spanner': 'photos/t-spanner.png', 't-mallet': 'photos/t-mallet.png', 't-punch': 'photos/t-punch.png', 't-toolbox': 'photos/t-toolbox.png',
    'p-battery': 'photos/p-battery.png', 'p-bins': 'photos/p-bins.png', 'p-clamp': 'photos/p-clamp.png', 'p-clip': 'photos/p-clip.png', 'p-compost': 'photos/p-compost.png', 'p-compost4': 'photos/p-compost4.png', 'p-grain': 'photos/p-grain.png', 'p-log': 'photos/p-log.png', 'p-market': 'photos/p-market.png', 'p-planks': 'photos/p-planks.png', 'p-pliers': 'photos/p-pliers.png', 'p-shoerack': 'photos/p-shoerack.png', 'p-stepladder': 'photos/p-stepladder.png', 'p-stool': 'photos/p-stool.png', 'p-student': 'photos/p-student.png', 'p-tongs': 'photos/p-tongs.png', 'p-trash': 'photos/p-trash.png', 'p-vice': 'photos/p-vice.png' };
  const props = { stepladder: 'icons/step-ladder.png' };
  const files = [...Object.values(chars), ...Object.values(scenes), ...Object.values(props), ...Object.values(pics), ...Object.values(icons).map((f) => 'icons/' + f),
    ...Object.entries(poses).flatMap(([k, ps]) => ps.map((p) => `characters/${k}-${p}.png`))];
  const info = {}; fetch(base + 'photos/index.json').then((r) => r.json()).then((j) => Object.assign(info, j)).catch(() => {});
  const missing = new Set();
  const ready = Promise.all(files.map((f) => new Promise((res) => { const i = new Image(); i.onload = res; i.onerror = () => { missing.add(f); res(); }; i.src = base + f; }))).then(() => {
    for (const map of [scenes, icons, pics, props, chars]) for (const [k, f] of Object.entries(map)) if (missing.has(f) || missing.has('icons/' + f)) delete map[k];
  });
  const hasPose = (k, p) => !!(poses[k] && poses[k].includes(p));
  return { ready, has: (k) => k in chars, hasPose, char: (k, pose) => base + (hasPose(k, pose) ? `characters/${k}-${pose}.png` : chars[k]),
    scene: (k) => (/^ph-/.test(k) ? (k.slice(3) in info ? base + 'photos/bg-' + k.slice(3) + '.jpg' : null) : scenes[k] ? base + scenes[k] : null), cut: (k) => base + 'cut/' + k + '.png', credit: (k) => (/^ph-/.test(k) ? info[k.slice(3)] || '' : ''), prop: (k) => (props[k] ? base + props[k] : ''), icon: (k) => (icons[k] ? base + 'icons/' + icons[k] : null), pic: (k) => (pics[k] ? base + pics[k] : null) };
})();
