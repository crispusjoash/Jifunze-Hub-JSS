// Applies chosen candidates: node scripts/pick-photos.js m11t1_2=16 m11t2_0=6 ...   (candidate numbers from tools/cand/list.json)
// Downloads the full photo, verifies its SHA-1, replaces the key in art/photo-map.json and records the licence in art/licence-log.json.
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const R = path.join(__dirname, '..'), OUT = path.join(R, 'art', 'sourced-cut'), LOG = path.join(R, 'art', 'licence-log.json'), MAP = path.join(R, 'art', 'cut-map.json');
const UA = 'JifunzeHub-photos/0.3 (private educational project; crispusjoash@gmail.com)', sleep = (ms) => new Promise((r) => setTimeout(r, ms)), clean = (s) => (s || '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
const get = async (url, bin) => { for (let t = 1; t <= 6; t++) { try { const r = await fetch(url, { headers: { 'User-Agent': UA } }); if (r.ok) return bin ? Buffer.from(await r.arrayBuffer()) : r.json(); } catch (_) {} await sleep(7000 * t); } throw new Error('failed ' + url.slice(0, 80)); };
(async () => {
  fs.mkdirSync(OUT, { recursive: true }); const list = JSON.parse(fs.readFileSync(path.join(R, 'tools', 'cand', 'list.json'), 'utf8')), map = fs.existsSync(MAP) ? JSON.parse(fs.readFileSync(MAP, 'utf8')) : {}; let log = JSON.parse(fs.readFileSync(LOG, 'utf8').replace(/^﻿/, ''));
  for (const a of process.argv.slice(2)) {
    const [key, n] = a.split('='), c = list.find((x) => x.n === +n); if (!c) { console.log('NO CAND', a); continue; }
    const j = await get('https://commons.wikimedia.org/w/api.php?format=json&action=query&prop=imageinfo&iiprop=url|sha1|extmetadata&iiextmetadatafilter=LicenseShortName|LicenseUrl|Artist&titles=' + encodeURIComponent('File:' + c.title));
    const p = Object.values(j.query.pages)[0], i = p.imageinfo[0], m = i.extmetadata, lic = clean(m.LicenseShortName && m.LicenseShortName.value), fn = key + '.jpg', dest = path.join(OUT, fn); let ok = false;
    for (let t = 1; t <= 3 && !ok; t++) { const buf = await get(i.url, true); ok = crypto.createHash('sha1').update(buf).digest('hex') === i.sha1; if (ok) fs.writeFileSync(dest, buf); await sleep(3500); }
    if (!ok) { console.log('SHAFAIL', a); continue; }
    map[key] = { file: 'art/sourced-cut/' + fn, title: c.title, query: c.q, lic };
    log = log.filter((e) => e.file !== map[key].file); log.push({ file: 'art/sourced-cut/' + fn, title: p.title, source_page: 'https://commons.wikimedia.org/wiki/' + p.title.replace(/ /g, '_'), original_url: i.url, author: clean(m.Artist && m.Artist.value).slice(0, 160), license: lic, license_url: m.LicenseUrl && m.LicenseUrl.value, retrieved: new Date().toISOString().slice(0, 10), sha1_verified: true, credit_required: !/CC0|Public domain/i.test(lic) });
    fs.writeFileSync(MAP, JSON.stringify(map, null, 1)); fs.writeFileSync(LOG, JSON.stringify(log, null, 2)); console.log('ok', key, lic, c.title.slice(0, 50));
  }
  console.log('PICKED');
})();
