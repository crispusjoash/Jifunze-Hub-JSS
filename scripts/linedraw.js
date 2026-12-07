// Black-and-white line drawings learners can copy into their exercise books: art/web/cut/ld_<key>.png (+ ld_<key>_s1..sN how-to-draw steps, ld_<key>_sw Swahili labels)
// Usage: node scripts/linedraw.js [contact]      (needs sharp: E:\JifunzeHub\tools\svgr\node_modules)
// Each category file in scripts/linedraw/ exports a list of {key, title, sw?, rx, rx_sw?, draw(L, h)} where draw returns {layers:[svg...], labels:[svg...]} in a 400 x 300 box.
// Writes art/pic-plan-linedraw.json (keys, titles, regexes, step counts) that scripts/apply-linedraw.py reads.
const path = require('path'), fs = require('fs');
const sharp = require(process.env.SHARP || 'E:/JifunzeHub/tools/svgr/node_modules/sharp');
const OUT = path.join(__dirname, '..', 'art', 'web', 'cut'), PLAN = path.join(__dirname, '..', 'art', 'pic-plan-linedraw.json');
const SWD = require('./linedraw/sw.js');
const layout=require('./diagram-label-layout.cjs')();

// ---- helpers (all strokes black, 3 px, white fill)
const P = (d, f = '#fff', w = 3) => `<path d="${d}" fill="${f}" stroke="#000" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const O = (d, w = 3) => P(d, 'none', w);                       // open line (no fill)
const C = (x, y, r, f = '#fff', w = 3) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" stroke="#000" stroke-width="${w}"/>`;
const E = (x, y, rx, ry, f = '#fff', w = 3, rot = 0) => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${f}" stroke="#000" stroke-width="${w}"${rot ? ` transform="rotate(${rot} ${x} ${y})"` : ''}/>`;
const R = (x, y, w, h, rx = 0, f = '#fff', sw = 3) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${f}" stroke="#000" stroke-width="${sw}" stroke-linejoin="round"/>`;
const LN = (x1, y1, x2, y2, w = 3) => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="#000" stroke-width="${w}" stroke-linecap="round"/>`;
const PG = (pts, f = '#fff', w = 3) => `<polygon points="${pts}" fill="${f}" stroke="#000" stroke-width="${w}" stroke-linejoin="round"/>`;
const DASH = (d, w = 2) => `<path d="${d}" fill="none" stroke="#000" stroke-width="${w}" stroke-dasharray="7 6" stroke-linecap="round"/>`;
const textSvg = (x, y, s, a = 'middle', z = 15, b = true) => `<text x="${x}" y="${y}" font-size="${z}" font-weight="${b ? 'bold' : 'normal'}" text-anchor="${a}" fill="#000" font-family="Arial, Helvetica, sans-serif">${String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;')}</text>`;
const T=(x,y,s,a='middle',z=15,b=true)=>{layout.text(x,y,s,a,z,b);return textSvg(x,y,s,a,z,b)};
const ARR = (x1, y1, x2, y2, w = 2.5) => { const a = Math.atan2(y2 - y1, x2 - x1), h = 11, s = 0.45; return `${LN(x1, y1, x2, y2, w)}<polygon points="${x2},${y2} ${x2 - h * Math.cos(a - s)},${y2 - h * Math.sin(a - s)} ${x2 - h * Math.cos(a + s)},${y2 - h * Math.sin(a + s)}" fill="#000"/>`; };
// label: leader line from the part (px,py) to the text at (tx,ty); side 'r' puts the text to the right of tx, 'l' to the left
const LB=(px,py,tx,ty,text,side='r')=>layout.label(px,py,tx,ty,text,side);
const H = { P, O, C, E, R, LN, PG, DASH, T, ARR, LB };

const cats = fs.readdirSync(path.join(__dirname, 'linedraw')).filter((f) => /^c\d.*\.js$/.test(f)).sort().map((f) => require('./linedraw/' + f));
const ONLY = process.env.ONLY ? new Set(process.env.ONLY.split(',')) : null;      // ONLY=kenya_map,africa_map redraws just those (the plan file is then merged, not rewritten)
const all = [].concat(...cats.map((c) => c(H))).filter((d) => !ONLY || ONLY.has(d.key));
for(const d of all)for(const lang of d.sw?['en','sw']:['en']){layout.reset();d.draw(t=>lang==='sw'?(SWD[t]??t):t,H)}
layout.prepare();
const layoutReport=[];
const png = async (body, file, w = Number(process.env.LINEDRAW_WIDTH) || 900) => {
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 300" width="${w}" height="${Math.round(w * 300 / 600)}"><rect width="600" height="300" fill="#fff"/><g transform="translate(105 0)">${body}</g></svg>`;
  await sharp(Buffer.from(svg), { density: 96 }).png().toFile(path.join(OUT, file));
};
(async () => {
  const plan = ONLY ? JSON.parse(fs.readFileSync(PLAN, 'utf8')) : { drawings: {} }, seen = new Set(), sheet = [], miss = [];
  for (const d of all) {
    if (seen.has(d.key)) throw new Error('duplicate key ' + d.key); seen.add(d.key);
    const make = (lang) => { layout.reset();const missing = new Set(); const L = (t) => { if (lang !== 'sw') return t; if (SWD[t] === undefined) { missing.add(t); return t; } return SWD[t]; }; const r = d.draw(L, H),resolve=layout.resolve(textSvg,LN);r.layers=r.layers.map(resolve);r.labels=r.labels.map(resolve);layoutReport.push({key:d.key,lang,labels:layout.report});return { r, missing }; };
    const { r } = make('en'); const body = r.layers.join('') + r.labels.join('');
    await png(body, `ld_${d.key}.png`); sheet.push(`ld_${d.key}.png`);
    let steps = 0;
    if (r.layers.length >= 2) {
      steps = Math.min(4, r.layers.length); const per = r.layers.length / steps;
      for (let i = 1; i <= steps; i++) { const upto = Math.round(per * i); await png(r.layers.slice(0, upto).join('') + T(12, 24, `Step ${i}`, 'start', 18), `ld_${d.key}_s${i}.png`, 700); }
    }
    let sw = false;
    if (d.sw) { const { r: r2, missing } = make('sw'); if (missing.size) miss.push(d.key + ': ' + [...missing].join(', ')); else { await png(r2.layers.join('') + r2.labels.join(''), `ld_${d.key}_sw.png`); sw = true;
      if (steps) for (let i = 1; i <= steps; i++) { const upto = Math.round((r2.layers.length / steps) * i); await png(r2.layers.slice(0, upto).join('') + T(12, 24, `Hatua ${i}`, 'start', 18), `ld_${d.key}_s${i}_sw.png`, 700); } } }
    plan.drawings[d.key] = { title: d.title, sw_title: d.sw_title || null, rx: d.rx, rx_sw: d.rx_sw || null, steps, sw };
  }
  fs.writeFileSync(PLAN, JSON.stringify(plan, null, 1));
  const reportDir=path.join(__dirname,'../test_screenshots/line-labels');fs.mkdirSync(reportDir,{recursive:true});fs.writeFileSync(path.join(reportDir,'layout-report.json'),JSON.stringify(layoutReport,null,2));console.log('Label layouts:',layoutReport.length,'remaining overlaps:',layoutReport.flatMap(r=>r.labels).filter(r=>r.conflicts.length).length);
  console.log(all.length, 'drawings;', Object.values(plan.drawings).filter((x) => x.sw).length, 'with Swahili labels;', Object.values(plan.drawings).reduce((a, x) => a + (x.steps ? x.steps : 0), 0), 'step pictures');
  if (miss.length) console.log('Swahili words missing:\n' + miss.join('\n'));
  if (process.argv[2] === 'contact') {
    const cols = 5, w = 360, h = 208, rows = Math.ceil(sheet.length / cols);
    for (let part = 0; part * 20 < sheet.length; part++) {
      const chunk = sheet.slice(part * 20, part * 20 + 20), rr = Math.ceil(chunk.length / cols);
      const comps = await Promise.all(chunk.map(async (f, i) => ({ input: await sharp(path.join(OUT, f)).resize(w - 6, h - 6, { fit: 'contain', background: '#fff' }).extend({ top: 3, bottom: 3, left: 3, right: 3, background: '#bbb' }).toBuffer(), left: (i % cols) * w, top: Math.floor(i / cols) * h })));
      await sharp({ create: { width: cols * w, height: rr * h, channels: 3, background: '#888' } }).composite(comps).png().toFile(path.join(process.env.SHEETDIR || reportDir, `_sheet${part}.png`));
    }
  }
})();
