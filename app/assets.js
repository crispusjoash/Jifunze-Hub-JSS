// Asset loader for generated artwork (art/web). Anything not listed here falls back to the drawn art in art.js.
// Add a character: art/web/characters/<key>.png (+ <key>-<pose>.png) and list it below. Scenes: art/web/scenes/<key>.jpg. Icons: art/web/icons/<file>.
const ART = (() => {
  const base = '../art/web/';
  const chars = { baraka: 'characters/baraka.png', zuri: 'characters/zuri.png', amani: 'characters/amani.png', owl: 'characters/owl.png' };
  const poses = { baraka: ['wave', 'point', 'think'], zuri: ['wave', 'point', 'think'], amani: ['wave', 'point', 'think'] };
  const scenes = { workshop: 'scenes/workshop.jpg', school: 'scenes/school.jpg', site: 'scenes/site.jpg', 'hazard-workshop': 'scenes/hazard-workshop.jpg' };
  const icons = { ladder: 'ladder.png', stepLadder: 'step-ladder.png', trestle: 'trestle.png', standStool: 'stand.png', mobileTower: 'mobile-platform.png', workbench: 'workbench.png', ramp: 'ramp.png' };
  const props = { stepladder: 'icons/step-ladder.png' };
  const files = [...Object.values(chars), ...Object.values(scenes), ...Object.values(props), ...Object.values(icons).map((f) => 'icons/' + f),
    ...Object.entries(poses).flatMap(([k, ps]) => ps.map((p) => `characters/${k}-${p}.png`))];
  const ready = Promise.all(files.map((f) => new Promise((res) => { const i = new Image(); i.onload = i.onerror = res; i.src = base + f; })));
  const hasPose = (k, p) => !!(poses[k] && poses[k].includes(p));
  return { ready, has: (k) => k in chars, hasPose, char: (k, pose) => base + (hasPose(k, pose) ? `characters/${k}-${pose}.png` : chars[k]),
    scene: (k) => (scenes[k] ? base + scenes[k] : null), prop: (k) => (props[k] ? base + props[k] : ''), icon: (k) => (icons[k] ? base + 'icons/' + icons[k] : null) };
})();
