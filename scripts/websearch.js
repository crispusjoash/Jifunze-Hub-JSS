// In-house helper: web image search (Bing, optional transparent filter) -> list of candidate pictures with thumbnails for review.
// Usage: node scripts/websearch.js <out-dir> <transparent:0|1> "key=query" "key=query" ...   Writes <out-dir>/list.json and <out-dir>/<n>.jpg thumbnails.
// Source URLs are kept in list.json so any picture can be replaced later.
const fs = require('fs'), path = require('path');
const [dir, tr, ...qs] = process.argv.slice(2); fs.mkdirSync(dir, { recursive: true });
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36', sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const dec = (s) => s.replace(/&quot;/g, '"').replace(/&amp;/g, '&').replace(/&#39;/g, "'");
(async () => {
  const out = []; let n = 0;
  for (const kq of qs) {
    const [key, q] = kq.split('=');
    const u = 'https://www.bing.com/images/search?q=' + encodeURIComponent(q) + (tr === '1' ? '&qft=+filterui:photo-transparent' : tr === 'g' ? '&qft=+filterui:photo-animatedgif' : '') + '&form=IRFLTR&first=1';
    try {
      const html = await (await fetch(u, { headers: { 'User-Agent': UA, 'Accept-Language': 'en' } })).text(); let got = 0;
      for (const m of html.matchAll(/ m="(\{.*?\})"/g)) {
        if (got >= 6) break; let j; try { j = JSON.parse(dec(m[1])); } catch (_) { continue; } if (!j.murl || !/\.(png|jpg|jpeg|gif)(\?|$)/i.test(j.murl)) continue;
        try { const r = await fetch(j.turl || j.murl, { headers: { 'User-Agent': UA } }); if (!r.ok) continue; fs.writeFileSync(path.join(dir, n + '.jpg'), Buffer.from(await r.arrayBuffer())); } catch (_) { continue; }
        out.push({ n, key, q, url: j.murl, page: j.purl, title: (j.t || '').slice(0, 60) }); n++; got++;
      }
      console.log(key, got);
    } catch (e) { console.log('ERR', key, e.message); }
    await sleep(1200);
  }
  fs.writeFileSync(path.join(dir, 'list.json'), JSON.stringify(out, null, 1)); console.log('DONE', out.length);
})();
