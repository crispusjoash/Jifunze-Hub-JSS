// Lists Wikimedia Commons candidates with licence info (read-only; nothing is downloaded). Usage: node scripts/search-commons.js "claw hammer" [n]
const q = process.argv[2], n = +process.argv[3] || 8;
const api = (p) => fetch('https://commons.wikimedia.org/w/api.php?format=json&origin=*&' + p, { headers: { 'User-Agent': 'JifunzeHub-research/0.1 (education app)' } }).then((r) => r.json());
(async () => {
  const s = await api('action=query&list=search&srnamespace=6&srlimit=' + n + '&srsearch=' + encodeURIComponent(q + ' filetype:bitmap'));
  const titles = s.query.search.map((x) => x.title).join('|'); if (!titles) return console.log('none');
  const r = await api('action=query&prop=imageinfo&iiprop=extmetadata|size|url&iiurlwidth=300&titles=' + encodeURIComponent(titles));
  for (const p of Object.values(r.query.pages)) { const i = p.imageinfo && p.imageinfo[0]; if (!i) continue; const m = i.extmetadata || {}; const clean = (x) => (x && x.value || '').replace(/<[^>]+>/g, '').slice(0, 50);
    console.log(`${p.title} | ${clean(m.LicenseShortName)} | ${clean(m.Artist)} | ${i.width}x${i.height}`); }
})();
