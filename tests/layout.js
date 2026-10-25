// Layout checker for directed scenes: plays a page to its end and reports elements that overlap each other, leave the stage or sit under the control bar.
(async () => {
  const w = (ms) => new Promise((r) => setTimeout(r, ms)); window.ictlFast = true; localStorage.clear(); ictl.courseMenu(); await w(800);
  [...document.querySelectorAll('.node:not(.locked)')][window.LAY_S].click(); await w(800); [...document.querySelectorAll('.node:not(.locked)')][window.LAY_M].click();
  for (let t = 0; t < 80 && !ictl.ctx.mod; t++) await w(100); await w(800); const m = ictl.ctx.mod, res = [];
  for (const T of m.topics) for (const it of T.items) { if (it.type !== 'lesson') continue; for (let pi = 0; pi < it.pages.length; pi++) { const p = it.pages[pi]; if (!p.beats) continue;
    ictl.runItem(m, T, it); await w(1200); const n = () => document.querySelector('#next').click(); for (let q = 0; q < pi * 2; q++) { n(); await w(450); }
    for (let k = 0; k < p.beats.length + 2; k++) await w(220); await w(900);
    const sc = [...document.querySelectorAll('.scene.directed')].pop(); if (!sc) { res.push(p.title + ': no scene'); continue; } const R = sc.getBoundingClientRect(), sf = R.width / 1014, bar = sc.querySelector('.sl-bar').getBoundingClientRect();
    const els = [...sc.querySelectorAll('.de.in')].map((e) => { const c = e.querySelector('.dc') || e.querySelector('span') || e; const r = c.getBoundingClientRect(); const t = e.className.match(/de-(\w+)/)[1]; return { t, r, label: ((e.textContent || '').trim() || (e.querySelector('img') ? 'img:' + e.querySelector('img').src.split('/').pop().replace('.png', '') : 'x')).slice(0, 24) }; }).filter((x) => x.t !== 'shape');
    const bad = []; els.forEach((a, i) => { const r = a.r; if (r.left < R.left - 2 || r.right > R.right + 2 || r.top < R.top - 2 || r.bottom > R.bottom + 2) bad.push('OUT ' + a.label); if (r.bottom > bar.top && r.left < bar.right && r.right > bar.left) bad.push('BAR ' + a.label);
      els.forEach((b, j) => { if (j <= i) return; const o = Math.min(r.right, b.r.right) - Math.max(r.left, b.r.left), v = Math.min(r.bottom, b.r.bottom) - Math.max(r.top, b.r.top); if (o > 14 * sf && v > 14 * sf) bad.push('HIT ' + a.label + ' x ' + b.label); }); });
    res.push(p.title.slice(0, 34) + ' | ' + (bad.length ? bad.join('; ') : 'ok')); } }
  return JSON.stringify(res, null, 1);
})()
