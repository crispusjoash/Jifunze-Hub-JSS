(async () => {
  const w = (ms) => new Promise((r) => setTimeout(r, ms)); const q = (s) => document.querySelector(s), qa = (s) => [...document.querySelectorAll(s)];
  const out = []; const errs = []; window.addEventListener('error', (e) => errs.push(e.message));
  ictl.courseMenu(); await w(600); q('.node:not(.locked)').click(); await w(500); q('.node:not(.locked)').click(); await w(700);
  const mod = ictl.ctx.mod; localStorage.clear();
  const next = async () => { q('#next').click(); await w(120); };
  async function lesson(item) {
    const pages = item.pages; let guard = 0;
    for (let i = 0; i < pages.length; i++) {
      const p = pages[i];
      if (p.type === 'scene') { for (let k = 1; k < p.lines.length; k++) { if (q('#next').disabled) throw new Error('scene next locked'); await next(); } }
      if (p.type === 'cards') qa('.flip').forEach((f) => f.click());
      if (p.type === 'match') for (const c of qa('.cols > div:first-child .chip')) { c.click(); const pr = p.pairs.find((x) => x[0] === c.textContent); qa('.cols > div:last-child .chip').find((x) => x.textContent === pr[1]).click(); }
      if (p.type === 'order') for (const it of p.items) qa('.panel .chip').find((x) => x.textContent === it && !x.classList.contains('done')).click();
      if (p.type === 'hotspot') qa('.hot').forEach((h) => h.click());
      await w(80); if (q('#next').disabled) throw new Error('locked after activity on ' + p.type);
      await next();
    }
  }
  async function quiz(item, wrongOn) {
    await next(); // intro
    for (let i = 0; i < item.questions.length; i++) {
      const ques = item.questions[i], opts = qa('.opt');
      ques.options.forEach((o, k) => { const want = i === wrongOn ? !o.correct && k === ques.options.findIndex((x) => !x.correct) : o.correct; if (want) opts[k].click(); });
      q('.submit button').click(); await w(100); if (q('#next').disabled) throw new Error('quiz next locked'); await next();
    }
    const txt = q('.result').innerText; await next(); return txt.split('\n').slice(0, 2).join(' ');
  }
  const log = (n, r) => out.push([n, r]);
  for (const t of mod.topics) for (const it of t.items) {
    ictl.runItem(mod, t, it); await w(400);
    if (it.type === 'lesson') { await lesson(it); log(t.id + ':' + it.id, 'ok'); } else { const r = await quiz(it, t.id === 't1' ? 0 : -1); log(t.id + ':' + it.id, r); }
    if (!q('.map')) throw new Error('did not return to map after ' + it.id);
  }
  // game: round 1 solved, round 2 lost, rest solved
  ictl.runItem(mod, null, { type: 'game', title: 'Module game', rounds: mod.game.rounds }); await w(400);
  for (let r = 0; r < mod.game.rounds.length; r++) {
    const ans = mod.game.rounds[r].answer.toUpperCase();
    const keys = r === 1 ? 'QZXJWBMKF'.split('').filter((c) => !ans.includes(c)).slice(0, 6) : [...new Set(ans.split(''))];
    for (const ch of keys) qa('.key').find((k) => k.textContent === ch).click();
    await w(100); const fb = q('.gamefb').innerText.split('\n')[0]; log('game round ' + (r + 1), fb); q('.gamefb button').click(); await w(300);
  }
  const res = q('.result').innerText.split('\n').slice(0, 2).join(' '); log('game result', res); await next();
  // assessment: answer all correct except two
  ictl.runItem(mod, null, { type: 'assessment', title: 'Module assessment', ...mod.assessment }); await w(400); await next();
  for (let i = 0; i < mod.assessment.questions.length; i++) {
    const ques = mod.assessment.questions[i], opts = qa('.opt'); ques.options.forEach((o, k) => { const wrong = i === 1 || i === 6; if (wrong ? (!o.correct && k === ques.options.findIndex((x) => !x.correct)) : o.correct) opts[k].click(); });
    q('.submit button').click(); await w(100);
  }
  log('assessment', q('.result').innerText.replace(/\n+/g, ' | ').slice(0, 400)); await next();
  const done = qa('.leaf.done').length, leaves = qa('.leaf').length;
  return JSON.stringify({ out, done, leaves, errs, progress: JSON.parse(localStorage.getItem('progress')) }, null, 1);
})()
