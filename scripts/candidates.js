// For keys that need a better photo: collects up to 5 relevant, acceptably licensed Wikimedia Commons candidates per key (thumbnails only)
// and writes tools/cand/list.json + tools/cand/<n>.jpg.  Usage: node scripts/candidates.js art/redo.json    ({ "m11t1_2": ["query a", "query b"], ... })
// Relevance rule: at least one content word of the query must appear in the file title, description or categories.
const fs = require('fs'), path = require('path');
const R = path.join(__dirname, '..'), DIR = path.join(R, 'tools', 'cand'); fs.mkdirSync(DIR, { recursive: true });
const UA = 'JifunzeHub-photos/0.3 (private educational project; crispusjoash@gmail.com)', sleep = (ms) => new Promise((r) => setTimeout(r, ms)), clean = (s) => (s || '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
const get = async (url, bin) => { for (let t = 1; t <= 6; t++) { try { const r = await fetch(url, { headers: { 'User-Agent': UA } }); if (r.ok) return bin ? Buffer.from(await r.arrayBuffer()) : r.json(); } catch (_) {} await sleep(6000 * t); } throw new Error('failed'); };
const BAD = /logo|map of|flag of|diagram|icon|screenshot|stamp|coat of arms|poster|cover|book|portrait|memorial|ceremony|wedding|sanborn|plate|engraving|postcard|18\d\d|17\d\d|19[0-3]\d/i, STOP = new Set(['the', 'and', 'for', 'with', 'from', 'work', 'workers', 'worker', 'africa', 'kenya']);
(async () => {
  const redo = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); if (process.argv[3]) fs.rmSync(DIR, { recursive: true, force: true }), fs.mkdirSync(DIR, { recursive: true }), map = JSON.parse(fs.readFileSync(path.join(R, 'art', 'photo-map.json'), 'utf8')), used = new Set(Object.values(map).map((x) => x.title)); const out = []; let n = 0;
  for (const [key, qs] of Object.entries(redo)) {
    const seen = new Set(); let got = 0;
    for (const q of qs) { if (got >= 5) break;
      const words = q.toLowerCase().split(/\W+/).filter((w) => w.length > 2 && !STOP.has(w)); if (!words.length) words.push(...q.toLowerCase().split(/\W+/));
      try {
        const s = await get('https://commons.wikimedia.org/w/api.php?format=json&action=query&list=search&srnamespace=6&srlimit=40&srsearch=' + encodeURIComponent(q + ' filetype:bitmap')); const titles = s.query.search.map((x) => x.title); if (!titles.length) continue;
        const r = await get('https://commons.wikimedia.org/w/api.php?format=json&action=query&prop=imageinfo|categories&cllimit=20&iiprop=url|size|extmetadata|mime&iiurlwidth=220&iiextmetadatafilter=LicenseShortName|ImageDescription|Artist&titles=' + encodeURIComponent(titles.join('|')));
        const cs = Object.values(r.query.pages).filter((p) => p.imageinfo).map((p) => { const i = p.imageinfo[0], m = i.extmetadata || {}; return { p, i, lic: clean(m.LicenseShortName && m.LicenseShortName.value), txt: (p.title + ' ' + clean(m.ImageDescription && m.ImageDescription.value) + ' ' + (p.categories || []).map((c) => c.title).join(' ')).toLowerCase() }; })
          .filter((c) => /^(CC0|Public domain|CC BY( [0-9.]+)?|CC BY-SA( [0-9.]+)?)$/i.test(c.lic) && /jpeg/.test(c.i.mime) && c.i.width >= 1100 && c.i.width / c.i.height >= 1.15 && !BAD.test(c.p.title) && !used.has(c.p.title.slice(5)) && !seen.has(c.p.title) && words.some((w) => c.txt.includes(w)))
          .sort((a, b) => (/SA/.test(a.lic) ? 1 : 0) - (/SA/.test(b.lic) ? 1 : 0) || titles.indexOf(a.p.title) - titles.indexOf(b.p.title));
        for (const c of cs) { if (got >= 5) break; seen.add(c.p.title); const f = path.join(DIR, n + '.jpg'); fs.writeFileSync(f, await get(c.i.thumburl, true)); out.push({ n, key, q, title: c.p.title.slice(5), lic: c.lic }); n++; got++; await sleep(900); }
      } catch (e) { console.log('ERR', key, e.message); }
      await sleep(900); }
    console.log(key, got); }
  fs.writeFileSync(path.join(DIR, 'list.json'), JSON.stringify(out, null, 1)); console.log('DONE', out.length);
})();
