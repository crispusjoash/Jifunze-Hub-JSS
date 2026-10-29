// Render the small concept icons from editable SVG source to the transparent PNGs used by ART.cut().
const fs = require('fs');
const path = require('path');
const sharp = require(process.env.SHARP || 'E:/JifunzeHub/tools/svgr/node_modules/sharp');
const root = path.join(__dirname, '..');
const src = path.join(root, 'art', 'web', 'icons-src');
const out = path.join(root, 'art', 'web', 'cut');
(async () => {
  for (const key of ['heart', 'brain']) {
    const svg = fs.readFileSync(path.join(src, `${key}.svg`));
    await sharp(svg, { density: 144 }).resize(768, 768, { fit: 'contain' }).png().toFile(path.join(out, `x_${key}.png`));
  }
})();
