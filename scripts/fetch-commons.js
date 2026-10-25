// Downloads named Wikimedia Commons files politely (one at a time, retry on 429), verifies SHA-1, and appends to art/licence-log.json.
// Usage: node scripts/fetch-commons.js "Claw-hammer.jpg" "Centre Punch.jpg"
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const R = path.join(__dirname, '..'), OUT = path.join(R, 'art', 'sourced'), LOG = path.join(R, 'art', 'licence-log.json');
const UA = 'JifunzeHub-licence-check/0.2 (private educational project; contact crispusjoash@gmail.com)';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms)), clean = (s) => (s || '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
const get = async (url, bin) => { for (let t = 1; t <= 6; t++) { const r = await fetch(url, { headers: { 'User-Agent': UA } }); if (r.ok) return bin ? Buffer.from(await r.arrayBuffer()) : r.json(); await sleep(8000 * t); } throw new Error('failed ' + url); };
(async () => {
  fs.mkdirSync(OUT, { recursive: true }); const log = fs.existsSync(LOG) ? JSON.parse(fs.readFileSync(LOG, 'utf8').replace(/^﻿/, '')) : [];
  for (const name of process.argv.slice(2)) {
    const title = 'File:' + name, j = await get('https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=url|size|sha1|extmetadata&iiextmetadatafilter=LicenseShortName|LicenseUrl|Artist&titles=' + encodeURIComponent(title));
    const p = Object.values(j.query.pages)[0], ii = p.imageinfo && p.imageinfo[0]; if (!ii) { console.log('NOT FOUND', name); continue; }
    const fn = p.title.slice(5).replace(/ /g, '_').replace(/[\\/:*?"<>|]/g, '_').slice(0, 120), dest = path.join(OUT, fn); let ok = false;
    for (let t = 1; t <= 3 && !ok; t++) { const buf = await get(ii.url, true); ok = crypto.createHash('sha1').update(buf).digest('hex') === ii.sha1; if (ok) fs.writeFileSync(dest, buf); await sleep(4000); }
    if (!ok) { console.log('SHA FAIL', name); continue; }
    const m = ii.extmetadata, lic = clean(m.LicenseShortName && m.LicenseShortName.value);
    const e = { file: 'art/sourced/' + fn, title: p.title, source_page: 'https://commons.wikimedia.org/wiki/' + p.title.replace(/ /g, '_'), original_url: ii.url, author: clean(m.Artist && m.Artist.value), license: lic, license_url: m.LicenseUrl && m.LicenseUrl.value, retrieved: new Date().toISOString().slice(0, 10), sha1_verified: true, credit_required: !/CC0|Public domain/i.test(lic) };
    const k = log.findIndex((x) => x.file === e.file); if (k >= 0) log[k] = e; else log.push(e); console.log('ok', fn, lic);
  }
  fs.writeFileSync(LOG, JSON.stringify(log, null, 2));
})();
