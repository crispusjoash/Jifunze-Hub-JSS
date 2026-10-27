// Finds one suitable free-licence photo on Wikimedia Commons for every picture in art/pic-plan.json that has not been fetched yet,
// downloads a 1000 px version to art/sourced-pics/<key>.jpg and records the source and licence in art/pic-sources.json and art/licence-log.json.
// Usage: node scripts/fetch-pics.js [key ...]      (no keys = everything missing)
const fs = require('fs'), path = require('path');
const R = path.join(__dirname, '..'), OUT = path.join(R, 'art', 'sourced-pics'), SRC = path.join(R, 'art', 'pic-sources.json'), LOG = path.join(R, 'art', 'licence-log.json');
const UA = 'JifunzeHub-pics/0.1 (private educational project; contact crispusjoash@gmail.com)';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms)), clean = (s) => (s || '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
const get = async (url, bin) => { for (let t = 1; t <= 6; t++) { const r = await fetch(url, { headers: { 'User-Agent': UA } }); if (r.ok) return bin ? Buffer.from(await r.arrayBuffer()) : r.json(); await sleep(1500 * t); } throw new Error('fetch failed ' + url); };
const OK = /^(CC0|Public domain|PD|CC BY(-SA)? [0-9.]+|CC BY(-SA)?|Attribution|GFDL)/i, BAD = /(diagram|svg|icon|logo|map of|drawing|illustration|sketch|clipart|stamp|poster|cartoon|\bpdf\b|screenshot)/i;
(async () => {
  fs.mkdirSync(OUT, { recursive: true }); const plan = JSON.parse(fs.readFileSync(path.join(R, 'art', 'pic-plan.json'), 'utf8')).pics;
  const src = fs.existsSync(SRC) ? JSON.parse(fs.readFileSync(SRC, 'utf8')) : {}, log = fs.existsSync(LOG) ? JSON.parse(fs.readFileSync(LOG, 'utf8').replace(/^﻿/, '')) : [];
  const keys = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(plan);
  for (const key of keys) {
    const dest = path.join(OUT, key + '.jpg'); if (fs.existsSync(dest) && src[key]) continue;
    const q = plan[key].q, skip = (src[key] && src[key].skip) || [];
    const url = 'https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrlimit=15&gsrsearch=' + encodeURIComponent('filetype:bitmap ' + q) + '&prop=imageinfo&iiprop=url|size|mime|extmetadata&iiextmetadatafilter=LicenseShortName|Artist|ObjectName&iiurlwidth=1000';
    const j = await get(url); const pages = Object.values((j.query && j.query.pages) || {}).sort((a, b) => a.index - b.index); let pick = null;
    for (const p of pages) {
      const ii = p.imageinfo && p.imageinfo[0]; if (!ii || !/jpeg|png/.test(ii.mime) || ii.width < 700 || ii.height < 500 || BAD.test(p.title) || skip.includes(p.title)) continue;
      const lic = clean(ii.extmetadata && ii.extmetadata.LicenseShortName && ii.extmetadata.LicenseShortName.value); if (!OK.test(lic)) continue; pick = { p, ii, lic }; break;
    }
    if (!pick) { console.log('NO MATCH', key, '|', q); continue; }
    const buf = await get(pick.ii.thumburl || pick.ii.url, true); fs.writeFileSync(dest, buf);
    const au = clean(pick.ii.extmetadata.Artist && pick.ii.extmetadata.Artist.value).slice(0, 120);
    src[key] = { title: pick.p.title, lic: pick.lic, author: au, page: 'https://commons.wikimedia.org/wiki/' + pick.p.title.replace(/ /g, '_'), query: q };
    const e = { file: 'art/sourced-pics/' + key + '.jpg', title: pick.p.title, source_page: src[key].page, original_url: pick.ii.url, author: au, license: pick.lic };
    const k = log.findIndex((x) => x.file === e.file); if (k >= 0) log[k] = e; else log.push(e);
    console.log('ok', key, '<-', pick.p.title.slice(0, 70), '|', pick.lic); await sleep(900);
  }
  fs.writeFileSync(SRC, JSON.stringify(src, null, 1)); fs.writeFileSync(LOG, JSON.stringify(log, null, 2));
})();
