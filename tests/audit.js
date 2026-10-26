// Layout audit: renders every lesson page of the loaded module directly (no gating) and reports pictures that overlap each other or sit outside the stage.
(async () => {
  const w = (ms) => new Promise((r) => setTimeout(r, ms)); window.ictlFast = true; ictl.courseMenu(); await w(800);
  [...document.querySelectorAll('.node:not(.locked)')][window.AU_S].click(); await w(800); [...document.querySelectorAll('.node:not(.locked)')][window.AU_M].click();
  for (let t = 0; t < 80 && !ictl.ctx.mod; t++) await w(100); await w(600); const mod = ictl.ctx.mod, res = [], api = { index: 0, unlock() {}, record() {} };
  for (const T of mod.topics) for (const it of T.items) { if (it.type !== 'lesson') continue; for (let pi = 0; pi < it.pages.length; pi++) { const p = it.pages[pi]; if (!kinds[p.type] || p.type === 'hotspot') continue;
    reset('audit'); try { kinds[p.type](p, view, api); } catch (e) { res.push(`${T.id}/${it.id}/${pi} ${p.type}: ERROR ${e.message}`); continue; }
    if (p.type === 'hub' && window.__hub) window.__hub.click(); if (p.type === 'story') { const nx = document.querySelector('#next'); }
    await w(p.type === 'hub' ? 900 : 700);
    const sc = view.querySelector('.scene'); if (!sc) continue; const R = sc.getBoundingClientRect(), k = R.width / 1014, bad = [];
    const pics = [...sc.querySelectorAll('img')].filter((i) => i.offsetParent && !i.classList.contains('person') && !i.closest('.wb-guide, .fsn-guide, .actor') && i.getBoundingClientRect().width > 12).map((i) => ({ i, r: i.getBoundingClientRect() }));
    pics.forEach(({ i, r }) => { if (r.left < R.left - 6 || r.right > R.right + 6 || r.top < R.top - 6 || r.bottom > R.bottom + 6) bad.push('OUT ' + i.src.split('/').pop()); });
    for (let a = 0; a < pics.length; a++) for (let b = a + 1; b < pics.length; b++) { const A = pics[a].r, B = pics[b].r, ox = Math.min(A.right, B.right) - Math.max(A.left, B.left), oy = Math.min(A.bottom, B.bottom) - Math.max(A.top, B.top); if (ox > 14 * k && oy > 14 * k && !pics[a].i.contains(pics[b].i) && !pics[b].i.contains(pics[a].i)) bad.push('HIT ' + pics[a].i.src.split('/').pop() + ' x ' + pics[b].i.src.split('/').pop()); }
    if (bad.length) res.push(`${T.id}/${it.id}/${pi} ${p.type} "${(p.title || '').slice(0, 24)}": ${[...new Set(bad)].join('; ')}`); } }
  return JSON.stringify(res.length ? res : ['no problems found'], null, 1);
})()
