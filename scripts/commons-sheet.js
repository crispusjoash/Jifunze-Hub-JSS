// Review helper: searches Commons for each query, keeps files with an acceptable free licence, saves small thumbnails and a JSON list
// (nothing is added to the app until chosen files are fetched with fetch-commons.js).  Usage: node scripts/commons-sheet.js <sheetname> "query 1" "query 2" ...
const fs = require('fs'), path = require('path');
const [name, ...queries] = process.argv.slice(2), dir = path.join(__dirname, '..', 'tools', 'sheets', name); fs.mkdirSync(dir, { recursive: true });
const UA = 'JifunzeHub-research/0.2 (education app; crispusjoash@gmail.com)', sleep = (ms) => new Promise((r) => setTimeout(r, ms)), clean = (s) => (s || '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
const api = async (p) => { for (let t = 1; t <= 5; t++) { const r = await fetch('https://commons.wikimedia.org/w/api.php?format=json&' + p, { headers: { 'User-Agent': UA } }); if (r.ok) return r.json(); await sleep(6000 * t); } throw new Error('api'); };
(async () => { const out = [];
  for (const q of queries) {
    const s = await api('action=query&list=search&srnamespace=6&srlimit=14&srsearch=' + encodeURIComponent(q + ' filetype:bitmap')); const titles = s.query.search.map((x) => x.title).join('|'); if (!titles) continue;
    const r = await api('action=query&prop=imageinfo&iiprop=extmetadata|size|url&iiurlwidth=260&titles=' + encodeURIComponent(titles)); let n = 0;
    for (const p of Object.values(r.query.pages)) { const i = p.imageinfo && p.imageinfo[0]; if (!i || n >= 6) continue; const m = i.extmetadata || {}, lic = clean(m.LicenseShortName && m.LicenseShortName.value);
      if (!/^(CC0|Public domain|CC BY( [0-9.]+)?$|CC BY [0-9.]+)/i.test(lic) || /SA|NC|ND/.test(lic) || i.width < 900 || /logo|map of|flag|diagram/i.test(p.title)) continue;
      const k = out.length, f = path.join(dir, k + '.jpg'); const b = Buffer.from(await (await fetch(i.thumburl, { headers: { 'User-Agent': UA } })).arrayBuffer()); fs.writeFileSync(f, b); await sleep(1200);
      out.push({ k, q, title: p.title.slice(5), lic, w: i.width, h: i.height }); n++; }
    await sleep(1500); }
  fs.writeFileSync(path.join(dir, 'list.json'), JSON.stringify(out, null, 1)); console.log(out.length, 'candidates'); })();
