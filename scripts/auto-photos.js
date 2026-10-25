// Picks and downloads one free-licence Wikimedia Commons photo per query in art/photo-plan.json (resumable, polite).
// Result: art/photo-map.json { "m11t1_0": { file, title, query } }, originals in art/sourced-bg/, licence entries in art/licence-log.json.
// Acceptable: CC0, public domain, CC BY (credit given on the Picture credits screen). Skips share-alike/non-commercial, tiny files, maps, logos and file types that are not photos.
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const R = path.join(__dirname, '..'), OUT = path.join(R, 'art', 'sourced-bg'), LOG = path.join(R, 'art', 'licence-log.json'), MAP = path.join(R, 'art', 'photo-map.json');
const UA = 'JifunzeHub-photos/0.3 (private educational project; crispusjoash@gmail.com)', sleep = (ms) => new Promise((r) => setTimeout(r, ms)), clean = (s) => (s || '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
const get = async (url, bin) => { for (let t = 1; t <= 6; t++) { try { const r = await fetch(url, { headers: { 'User-Agent': UA } }); if (r.ok) return bin ? Buffer.from(await r.arrayBuffer()) : r.json(); } catch (_) {} await sleep(7000 * t); } throw new Error('failed ' + url.slice(0, 90)); };
const BAD = /logo|map of|flag of|diagram|icon|screenshot|\.svg|\.tif|\.pdf|stamp|coat of arms|poster|cover|book|portrait of|memorial|disinterment|ceremony|wedding|sanborn|plate|engraving|drawing by|postcard|1[0-8]\d\d/i;
(async () => {
  fs.mkdirSync(OUT, { recursive: true }); const plan = JSON.parse(fs.readFileSync(path.join(R, 'art', 'photo-plan.json'), 'utf8')), map = fs.existsSync(MAP) ? JSON.parse(fs.readFileSync(MAP, 'utf8')) : {};
  let log = fs.existsSync(LOG) ? JSON.parse(fs.readFileSync(LOG, 'utf8').replace(/^﻿/, '')) : []; const used = new Set(Object.values(map).map((x) => x.title)); log.forEach((e) => used.add((e.title || '').replace(/^File:/, '')));
  for (const [topic, qs] of Object.entries(plan)) for (let qi = 0; qi < qs.length; qi++) {
    const key = `${topic}_${qi}`; if (map[key]) continue; const base = qs[qi], w = base.split(' ');
    const variants = [base, w.slice(0, 2).join(' '), w.slice(-2).join(' '), w[0] + ' Kenya', w[0] + ' Africa'].filter((v, i, a) => a.indexOf(v) === i);
    let done = false;
    for (const tier of [1, 2]) { for (const q of variants) { if (done) break;
      try {
        const s = await get('https://commons.wikimedia.org/w/api.php?format=json&action=query&list=search&srnamespace=6&srlimit=40&srsearch=' + encodeURIComponent(q + ' filetype:bitmap')); const titles = s.query.search.map((x) => x.title); if (!titles.length) continue;
        const r = await get('https://commons.wikimedia.org/w/api.php?format=json&action=query&prop=imageinfo&iiprop=url|size|sha1|extmetadata|mime&iiextmetadatafilter=LicenseShortName|LicenseUrl|Artist&titles=' + encodeURIComponent(titles.slice(0, 40).join('|')));
        const okLic = tier === 1 ? /^(CC0|Public domain|CC BY( [0-9.]+)?)$/i : /^(CC0|Public domain|CC BY( [0-9.]+)?|CC BY-SA( [0-9.]+)?)$/i;
        const cands = Object.values(r.query.pages).filter((p) => p.imageinfo).map((p) => ({ p, i: p.imageinfo[0], lic: clean(p.imageinfo[0].extmetadata.LicenseShortName && p.imageinfo[0].extmetadata.LicenseShortName.value) }))
          .filter((c) => okLic.test(c.lic) && /jpeg/.test(c.i.mime) && c.i.width >= 1100 && c.i.width / c.i.height >= 1.15 && c.i.size < 12e6 && !BAD.test(c.p.title) && !used.has(c.p.title.slice(5)))
          .sort((a, b) => titles.indexOf(a.p.title) - titles.indexOf(b.p.title));
        const c = cands[0]; if (!c) continue;
        const fn = key + '.jpg', dest = path.join(OUT, fn); let ok = false;
        for (let t = 1; t <= 3 && !ok; t++) { const buf = await get(c.i.url, true); ok = crypto.createHash('sha1').update(buf).digest('hex') === c.i.sha1; if (ok) fs.writeFileSync(dest, buf); await sleep(3500); }
        if (!ok) { console.log('SHAFAIL', key); continue; }
        const m = c.i.extmetadata; used.add(c.p.title.slice(5)); map[key] = { file: 'art/sourced-bg/' + fn, title: c.p.title.slice(5), query: q, lic: c.lic };
        log = log.filter((e) => e.file !== map[key].file); log.push({ file: 'art/sourced-bg/' + fn, title: c.p.title, source_page: 'https://commons.wikimedia.org/wiki/' + c.p.title.replace(/ /g, '_'), original_url: c.i.url, author: clean(m.Artist && m.Artist.value).slice(0, 160), license: c.lic, license_url: m.LicenseUrl && m.LicenseUrl.value, retrieved: new Date().toISOString().slice(0, 10), sha1_verified: true, credit_required: !/CC0|Public domain/i.test(c.lic) });
        fs.writeFileSync(MAP, JSON.stringify(map, null, 1)); fs.writeFileSync(LOG, JSON.stringify(log, null, 2)); console.log('ok', key, c.lic, '|', q, '|', c.p.title.slice(5, 60)); done = true;
      } catch (e) { console.log('ERR', key, e.message); }
      await sleep(1200); } if (done) break; }
    if (!done) console.log('MISS', key, base);
    await sleep(1500);
  }
  fs.writeFileSync(MAP, JSON.stringify(map, null, 1)); fs.writeFileSync(LOG, JSON.stringify(log, null, 2)); console.log('FINISHED', Object.keys(map).length);
})();
