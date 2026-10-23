// Asset loader for generated artwork (art/web). Anything not listed here falls back to the drawn art in art.js.
// Add a character: put <key>.png in art/web/characters and list it below. Scenes: art/web/scenes/<key>.jpg.
const ART = (() => {
  const base = '../art/web/';
  const chars = { baraka: 'characters/baraka.png', zuri: 'characters/zuri.png', amani: 'characters/amani.png', owl: 'characters/owl.png' };
  const scenes = { workshop: 'scenes/workshop.jpg', school: 'scenes/school.jpg', site: 'scenes/site.jpg' };
  const props = { stepladder: 'props/test-ladder.png' };
  const ready = Promise.all([...Object.values(chars), ...Object.values(scenes), ...Object.values(props)].map((f) => new Promise((res) => { const i = new Image(); i.onload = i.onerror = res; i.src = base + f; })));
  return { ready, has: (k) => k in chars, char: (k) => base + chars[k], scene: (k) => (scenes[k] ? base + scenes[k] : null), prop: (k) => (props[k] ? base + props[k] : '') };
})();
